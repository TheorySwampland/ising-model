"""Root-owned PLB assembly: exact relative/absolute bindings, metadata only.
Derived from the unchanged earlier root helper; no received code is imported.
"""

import argparse
import hashlib
import json
from pathlib import Path


def ident(data):
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def checked_relative(value):
    p = Path(value)
    if p.is_absolute() or not p.parts or ".." in p.parts:
        raise ValueError("Unsafe relative path: " + value)
    return p


def freeze_rows(record):
    if isinstance(record.get("bound_objects"), list):
        return record["bound_objects"]
    if "files" in record:
        return record["files"]
    if "bound_files" in record:
        return record["bound_files"]
    if all(k in record for k in ("sources", "preparation", "acquisition", "metadata_program")):
        rows = [{**r, "path": "sources/" + r["path"]} for r in record["sources"]]
        rows += [{"path": name, **record[key]} for key, name in (
            ("preparation", "preparation.md"), ("acquisition", "source-acquisition.json"),
            ("metadata_program", "freeze_preparation.py"))]
        return rows
    raise ValueError("Inspect unsupported freeze schema first")



def relative_bound_path(row, base):
    """Resolve a declared original binding without altering its frozen bytes."""
    raw = Path(row.get("path", row.get("relative_path", "")))
    if raw.is_absolute():
        raw = raw.resolve().relative_to(base.resolve())
    return checked_relative(str(raw))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("config")
    args = p.parse_args()
    config_path = Path(args.config).resolve()
    config = json.loads(config_path.read_bytes())
    root = Path(config["workspace"]).resolve()
    output = root / checked_relative(config["output_directory"])
    unit = checked_relative(config["unit_prefix"])
    if not output.resolve().is_relative_to(root):
        raise ValueError("Output escapes current workspace")
    plan = {}
    groups = []

    def add(source, destination, role, expected=None):
        source = Path(source)
        if source.is_symlink() or not source.resolve().is_relative_to(root):
            raise ValueError("Source outside owned workspace or symlink")
        destination = checked_relative(str(destination))
        data = source.read_bytes()
        actual = ident(data)
        if expected:
            mismatch = {k: (expected[k], v) for k, v in actual.items()
                        if k in expected and expected[k] != v}
            if mismatch:
                raise ValueError(json.dumps({"source": str(source), "mismatch": mismatch}))
        key = destination.as_posix()
        if key in plan and plan[key]["git_blob"] != actual["git_blob"]:
            raise ValueError("Conflicting planned body: " + key)
        row = {"path": (unit / destination).as_posix(),
               "unit_path": key, "source": str(source.resolve()),
               "local_stage": str((output / unit / destination).resolve()),
               "mode": "100644", "type": "blob", "role": role, **actual}
        plan[key] = row
        return data

    for group in config["frozen_groups"]:
        base = root / checked_relative(group["source_directory"])
        frozen = checked_relative(group["freeze"])
        manifest_path = base / frozen
        manifest_bytes = manifest_path.read_bytes()
        if hashlib.sha256(manifest_bytes).hexdigest() != group["expected_sha256"]:
            raise ValueError("Freeze itself changed: " + str(manifest_path))
        record = json.loads(manifest_bytes)
        destination = checked_relative(group["destination"])
        rows = freeze_rows(record)
        for row in rows:
            relative = relative_bound_path(row, base)
            add(base / relative, destination / relative, group["role"], row.get("identity", row))
        add(manifest_path, destination / frozen, group["role"] + ": freeze")
        groups.append({"role": group["role"], "source_directory": str(base),
                       "destination": str(destination), "bound_files": len(rows),
                       "freeze": ident(manifest_bytes)})

    for entry in config["extra_files"]:
        add(root / checked_relative(entry["source"]), checked_relative(entry["destination"]),
            entry["role"], entry.get("expected"))

    for row in plan.values():
        target = Path(row["local_stage"])
        data = Path(row["source"]).read_bytes()
        if ident(data)["sha256"] != row["sha256"]:
            raise ValueError("Source changed during assembly: " + row["source"])
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and target.read_bytes() != data:
            raise ValueError("Refusing to overwrite differing staged bytes: " + str(target))
        if not target.exists():
            target.write_bytes(data)
        if target.is_symlink() or target.read_bytes() != data:
            raise ValueError("Staging mismatch: " + str(target))

    rows = [plan[key] for key in sorted(plan)]
    result = {
        "unit": "Ising 3.3.3", "batch": config["batch"],
        "unit_prefix": str(unit), "assembly_config": str(config_path),
        "assembly_config_identity": ident(config_path.read_bytes()),
        "original_problem": "OPEN", "remote_mutation_by_this_program": False,
        "mathematical_program": False, "frozen_groups": groups,
        "file_count": len(rows), "unique_blob_count": len({r["git_blob"] for r in rows}),
        "total_bytes": sum(r["bytes"] for r in rows), "files": rows,
    }
    manifest = output / "staging-manifest.json"
    serialized = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode()
    if manifest.exists() and manifest.read_bytes() != serialized:
        raise ValueError("Refusing to replace differing staging manifest")
    if not manifest.exists():
        manifest.write_bytes(serialized)
    print(json.dumps({"manifest": str(manifest), "identity": ident(serialized),
                      "file_count": result["file_count"],
                      "unique_blob_count": result["unique_blob_count"],
                      "total_bytes": result["total_bytes"],
                      "frozen_groups": [{"role": g["role"], "bound_files": g["bound_files"]}
                                        for g in groups]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
