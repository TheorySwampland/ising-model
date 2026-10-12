"""Root-owned frozen-packet map v2: explicit path/absolute_path declaration support."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
def ident(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return dict(bytes=len(raw), LF=raw.count(b"\n"), CR=raw.count(b"\r"),
                final_LF=raw.endswith(b"\n"), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest())
def rows(obj):
    for key in ("bound_files", "bound_objects", "bindings", "files"):
        if isinstance(obj.get(key), list):
            return obj[key]
    raise ValueError("Inspect unsupported packet schema")
def resolve(folder, value):
    p = Path(value)
    p = p.resolve() if p.is_absolute() else (folder / p).resolve()
    assert p.is_relative_to(BASE) and p.is_file() and not p.is_symlink()
    return p
def exclusive(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        stream.write(text)

parser = argparse.ArgumentParser()
parser.add_argument("spec")
args = parser.parse_args()
specpath = Path(args.spec).resolve()
spec = json.loads(specpath.read_bytes())
out = specpath.parent
target = out / "original-binding-publication-map.json"
assert not target.exists()
native, bindings, counts = {}, [], []
for packet in spec["original_packets"]:
    folder = (BASE / packet["source_directory"]).resolve()
    freeze = folder / packet["freeze"]
    assert ident(freeze)["sha256"] == packet["expected_sha256"]
    obj = json.loads(freeze.read_bytes())
    members = rows(obj)
    assert len(members) == packet["bound_count"]
    residents = {freeze.resolve()}
    for position, item in enumerate(members):
        path_keys = [key for key in ("path", "absolute_path") if key in item]
        assert len(path_keys) == 1
        declared_path_key = path_keys[0]
        declared_path = item[declared_path_key]
        path = resolve(folder, declared_path)
        got = ident(path)
        expected = item.get("identity", item)
        assert all(k in expected and got[k] == expected[k] for k in KEYS)
        if path.is_relative_to(folder):
            residents.add(path)
        bindings.append(dict(packet=packet["label"], binding_index=position,
                             original_declared_path_key=declared_path_key,
                             original_declared_path=declared_path,
                             original_resolved_path=str(path), expected_identity=got,
                             original_scope={k: v for k, v in item.items()
                                             if k not in ("path", "absolute_path", "identity") + KEYS}))
    actual = {p.resolve() for p in folder.rglob("*") if p.is_file()}
    assert residents == actual and len(residents) == packet["resident_files"]
    for path in sorted(residents):
        assert str(path) not in native
        native[str(path)] = dict(
            unit_destination=spec["package"]+"/"+packet["label"]+"/"+str(path.relative_to(folder)),
            local_exact_target_evidence=str(path), source=str(path.relative_to(BASE)),
            expected_identity=ident(path), packet=packet["label"],
            reference_kind="this_batch_original_resident",
        )
    counts.append(dict(label=packet["label"], bindings=len(members), files=len(residents),
                       freeze_path=str(freeze), freeze_identity=ident(freeze)))
targets = dict(native)
copies = {}
for row in bindings:
    original = row["original_resolved_path"]
    if original in targets:
        continue
    path = Path(original)
    name = row["expected_identity"]["git_blob"]+"-"+path.name
    copied = out / "referenced-objects" / name
    data = path.read_bytes()
    copied.parent.mkdir(parents=True, exist_ok=True)
    if copied.exists():
        assert copied.read_bytes() == data
    else:
        with copied.open("xb") as stream:
            stream.write(data)
    assert ident(copied) == row["expected_identity"]
    destination = spec["package"]+"/referenced-objects/"+name
    record = dict(unit_destination=destination, local_exact_target_evidence=str(copied),
                  source=str(copied.relative_to(BASE)), expected_identity=ident(copied),
                  reference_kind="this_batch_exact_standalone_external",
                  mapping_basis="Whole direct object copied without rewriting; no claim of whole ancestor-set replay or new body reading.")
    targets[original] = record
    copies[destination] = record
mapped = []
for row in bindings:
    target_record = targets[row["original_resolved_path"]]
    assert ident(Path(target_record["local_exact_target_evidence"])) == row["expected_identity"]
    mapped.append({**row, **target_record})
extras = []
for record in list(native.values()) + list(copies.values()):
    extras.append(dict(source=record["source"], destination=record["unit_destination"],
                       expected=record["expected_identity"],
                       role=record["reference_kind"]+"; original scope and roles retained"))
result = dict(
    actor="/root", unit=spec["unit"], package=spec["package"],
    created_utc=datetime.now(timezone.utc).isoformat(),
    fixed_preparation_main=spec["fixed_main"], fixed_preparation_own_tree=spec["own_tree"],
    packet_counts=counts, original_binding_count=len(mapped),
    resident_original_count=len(native), external_original_path_count=len(targets)-len(native),
    standalone_external_files=len(copies), original_bindings=mapped,
    resident_objects=native, publication_extra_files=extras,
    all_identity_and_fileset_differences=0,
    strategy="Every original direct binding maps to an exact current-batch resident or standalone copied object; no current remote attachment is inferred from local bytes.",
    reading_scope="The received current source/role ledgers determine reading. Copying or hashing is not source adoption or proof review.",
    original_helpers="All received programs remain inert; only root-authored metadata is executed.",
    mathematical_programs=0, new_proofs=0, new_independent_votes=0, original_problem="OPEN",
)
exclusive(target, json.dumps(result, ensure_ascii=False, indent=2)+"\n")
print(json.dumps(dict(output=str(target), identity=ident(target), packet_counts=counts,
                      bindings=len(mapped), original_residents=len(native),
                      external_original_paths=len(targets)-len(native),
                      standalone_external_files=len(copies), extras=len(extras), differences=0)))
