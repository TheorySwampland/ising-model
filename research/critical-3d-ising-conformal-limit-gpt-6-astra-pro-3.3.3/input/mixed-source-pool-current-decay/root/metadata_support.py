"""Root-owned byte metadata and publication export; no mathematical checks."""

import argparse
import hashlib
import json
from pathlib import Path


def fingerprint(path):
    data = path.read_bytes()
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser()
    subs = parser.add_subparsers(dest="action", required=True)
    stat = subs.add_parser("stat")
    stat.add_argument("paths", nargs="+")
    frozen = subs.add_parser("verify-freeze")
    frozen.add_argument("directory")
    frozen.add_argument("freeze")
    export = subs.add_parser("export-text")
    export.add_argument("path")
    export.add_argument("offset", type=int)
    export.add_argument("count", type=int)
    args = parser.parse_args()
    if args.action == "stat":
        result = [{"path": name, **fingerprint(Path(name))} for name in args.paths]
    elif args.action == "verify-freeze":
        directory = Path(args.directory).resolve()
        frozen_path = directory / args.freeze
        record = json.loads(frozen_path.read_text(encoding="utf-8"))
        if "files" in record:
            rows = record["files"]
        elif "bound_files" in record:
            rows = record["bound_files"]
        elif all(key in record for key in ("sources", "preparation", "acquisition", "metadata_program")):
            rows = [{**row, "path": "sources/" + row["path"]} for row in record["sources"]]
            rows += [{"path": name, **record[key]} for key, name in (
                ("preparation", "preparation.md"),
                ("acquisition", "source-acquisition.json"),
                ("metadata_program", "freeze_preparation.py"),
            )]
        else:
            raise ValueError("Unrecognized freeze schema; inspect before adapting")
        checked = []
        for row in rows:
            relative = row.get("path", row.get("relative_path"))
            if not relative:
                raise ValueError("Frozen row has no relative path")
            path = directory / relative
            if not path.resolve().is_relative_to(directory) or path.is_symlink():
                raise ValueError("Unsafe frozen path: " + relative)
            actual = fingerprint(path)
            mismatches = {key: {"expected": row[key], "actual": actual[key]}
                          for key in actual if key in row and row[key] != actual[key]}
            if not any(key in row for key in ("sha256", "git_blob")):
                raise ValueError("Frozen row has no digest: " + relative)
            if mismatches:
                raise ValueError(json.dumps({"path": relative, "mismatches": mismatches}))
            checked.append(relative)
        result = {"freeze_path": str(frozen_path), "freeze": fingerprint(frozen_path),
                  "checked_files": len(checked), "mismatches": 0,
                  "scope": "Only declared frozen files; extra files are not asserted frozen."}
    else:
        path = Path(args.path)
        content = path.read_bytes().decode("utf-8")
        if args.offset < 0 or not 1 <= args.count <= 24000:
            raise ValueError("Invalid bounded text chunk")
        result = {"path": str(path), "offset": args.offset, "length": len(content),
                  "content": content[args.offset:args.offset + args.count],
                  "identity": fingerprint(path)}
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
