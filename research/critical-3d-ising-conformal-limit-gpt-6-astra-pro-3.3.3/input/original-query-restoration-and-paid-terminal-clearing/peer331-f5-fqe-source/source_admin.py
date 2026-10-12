"""Own byte/source administration only. Never execute received source content."""
import hashlib
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(data):
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                final_LF=data.endswith(b"\n"), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest())

def write_new(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")

def reuse():
    spec = json.loads((ROOT / "metadata/reuse-spec.json").read_text())
    oldroot = Path(spec["old_root"]).resolve()
    records = []
    checks = []
    trees = {}
    for item in spec["metadata"]:
        source = Path(item["path"]).resolve()
        assert source.is_relative_to(oldroot)
        data = source.read_bytes()
        actual = ident(data)
        assert actual == item["identity"], item["id"]
        if item["id"].endswith("tree"):
            tree = json.loads(data)
            assert tree["truncated"] is False
            trees[item["id"]] = tree
        records.append(dict(id=item["id"], mode="read-only external metadata",
                            path=str(source), identity=actual))
        checks.append(item["id"] + ": exact six-field identity")
    oldcommit = json.loads(Path(next(x for x in spec["metadata"] if x["id"] == "commit")["path"]).read_bytes())
    fresh = json.loads((ROOT / "metadata/fresh-commit.json").read_text())
    assert oldcommit == fresh
    assert fresh["sha"] == spec["fixed_commit"]
    assert fresh["tree"]["sha"] == trees["root-tree"]["sha"]
    checks.append("fresh fixed commit equals old capture as a JSON value; root tree agrees")
    for item in spec["objects"]:
        source = Path(item["path"]).resolve()
        assert source.is_relative_to(oldroot)
        data = source.read_bytes()
        actual = ident(data)
        assert actual == item["identity"], item["id"]
        for step in item["tree_chain"]:
            tree = trees[step["tree_id"]]
            assert tree["sha"] == step["tree_sha"]
            hits = [x for x in tree["tree"] if x["path"] == step["component"]]
            assert len(hits) == 1
            assert hits[0]["sha"] == step["sha"] and hits[0]["type"] == step["type"]
        assert item["tree_chain"][-1]["sha"] == actual["git_blob"]
        target = ROOT / "sources" / (item["id"] + ".md")
        with target.open("xb") as stream:
            stream.write(data)
        assert target.read_bytes() == data
        records.append(dict(id=item["id"], mode="exact local source capture reused; no read inheritance",
                            path=str(target), old_path=str(source), identity=actual,
                            repository_path=item["transport"]["repository_path"],
                            fixed_commit=spec["fixed_commit"], tree_chain=item["tree_chain"]))
        checks.append(item["id"] + ": exact six-field identity, fixed tree chain, copied bytes")
    for item in json.loads((ROOT / "metadata/fresh-sources.json").read_text()):
        source = ROOT / item["relative_path"]
        actual = ident(source.read_bytes())
        assert actual["git_blob"] == item["returned_blob"]
        hits = [x for x in trees["work-tree"]["tree"] if x["path"] == Path(item["repository_path"]).name]
        assert len(hits) == 1 and hits[0]["sha"] == actual["git_blob"]
        records.append(dict(**item, path=str(source), identity=actual, mode="current complete fixed-ref GET"))
        checks.append(item["id"] + ": returned fixed-ref blob, fixed work leaf, actual bytes")
    result = dict(actor="/root/p70_source_recovery", created_utc=datetime.now(timezone.utc).isoformat(),
                  fixed_commit=spec["fixed_commit"], source_records=records,
                  checks=checks, difference_count=0, differences=[],
                  scope="Only metadata and byte transport; no proof, reading or review certification.")
    write_new(ROOT / "metadata/source-identity-verification.json", result)
    print(json.dumps(dict(checks=len(checks), records=len(records), differences=0,
                          created_utc=result["created_utc"]), ensure_ascii=False))

def inspect():
    path = Path(sys.argv[2]).resolve()
    value = json.loads(path.read_bytes())
    for pointer in sys.argv[3:]:
        current = value
        for key in pointer.split("/"):
            current = current[int(key)] if isinstance(current, list) else current[key]
        print(json.dumps(dict(pointer=pointer, value=current), ensure_ascii=False, indent=2))
    if len(sys.argv) == 3:
        def shape(value):
            if isinstance(value, dict):
                return {key: dict(type=type(item).__name__, length=len(item) if hasattr(item, "__len__") else None)
                        for key, item in value.items()}
            return dict(type=type(value).__name__, length=len(value) if hasattr(value, "__len__") else None)
        print(json.dumps(shape(value), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    if sys.argv[1] == "reuse":
        reuse()
    elif sys.argv[1] == "inspect":
        inspect()
    else:
        raise ValueError("unknown administrative mode")
