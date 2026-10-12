"""Root-owned explicit frozen-array mapping and exact UTF-8 fragmentation.

This only preserves text, identities and declarations. It runs no received code,
does not infer proof reading, and never rewrites an original frozen packet.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
LOW = ("bytes", "lf", "cr", "final_lf", "sha256", "git_blob")


def identity_bytes(data):
    data.decode("utf-8")
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                final_LF=data.endswith(b"\n"),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest())


def identity(path):
    return identity_bytes(path.read_bytes())


def expected_identity(row):
    source = row.get("identity", row)
    upper = all(k in source for k in KEYS)
    lower = all(k in source for k in LOW)
    assert upper or lower, "Six explicitly declared identity fields required"
    normalized = {k: source[k] for k in KEYS} if upper else dict(zip(KEYS, (source[k] for k in LOW)))
    if upper and lower:
        assert normalized == dict(zip(KEYS, (source[k] for k in LOW)))
    return normalized


def resolve(folder, value):
    assert isinstance(value, str) and value
    raw = Path(value)
    assert not raw.is_symlink()
    path = raw.resolve() if raw.is_absolute() else (folder / raw).resolve()
    assert path.is_relative_to(BASE) and path.is_file() and not path.is_symlink()
    return path


def row_path(folder, row):
    declared = {k: row[k] for k in ("path", "relative_path", "absolute_path") if k in row}
    assert declared, "Explicit original path declaration required"
    paths = {resolve(folder, value) for value in declared.values()}
    assert len(paths) == 1, "Multiple original path declarations disagree"
    return next(iter(paths)), declared


def save_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.is_file() and not path.is_symlink() and path.read_bytes() == data
    else:
        with path.open("xb") as stream:
            stream.write(data)


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2)+"\n").encode()


parser = argparse.ArgumentParser()
parser.add_argument("spec")
args = parser.parse_args()
spec_path = Path(args.spec).resolve()
assert spec_path.is_relative_to(BASE)
D = spec_path.parent
spec = json.loads(spec_path.read_bytes())
P = spec["package"]
assert not Path(P).is_absolute() and ".." not in Path(P).parts
limit = spec["maximum_object_fragment_bytes"]
assert isinstance(limit, int) and 10000 <= limit <= 400000
target_map = D / "original-binding-publication-map.json"
assert not target_map.exists(), "A completed mapping is immutable"
objects, bindings, packets, remote_checks = {}, [], [], []

for packet in spec["original_packets"]:
    folder = (BASE / packet["source_directory"]).resolve()
    assert folder.is_relative_to(BASE) and folder.is_dir()
    freeze = resolve(folder, packet["freeze"])
    freeze_identity = identity(freeze)
    assert freeze_identity["sha256"] == packet["expected_sha256"]
    original = json.loads(freeze.read_bytes())
    residents = {freeze}
    count = 0
    for array in packet["binding_arrays"]:
        assert isinstance(original[array], list)
        for index, row in enumerate(original[array]):
            path, declarations = row_path(folder, row)
            got = identity(path)
            assert got == expected_identity(row), str(path)
            if path.is_relative_to(folder):
                residents.add(path)
            bindings.append(dict(packet=packet["label"], original_array=array,
                                 original_index=index, original_declaration=row,
                                 original_path_declarations=declarations,
                                 original_resolved_path=str(path)))
            count += 1
    assert count == packet["bound_count"]
    for array in packet.get("additional_remote_check_arrays", []):
        assert isinstance(original[array], list)
        for index, row in enumerate(original[array]):
            path, declarations = row_path(folder, row)
            got = identity(path)
            assert got == expected_identity(row)
            assert got["git_blob"] == row["expected_git_blob"]
            assert path in residents
            remote_checks.append(dict(packet=packet["label"], original_array=array,
                                      original_index=index, original_declaration=row,
                                      original_resolved_path=str(path), differences=0))
    found = list(folder.rglob("*"))
    assert not any(p.is_symlink() for p in found)
    actual = {p.resolve() for p in found if p.is_file()}
    assert residents == actual and len(residents) == packet["resident_files"]
    for path in sorted(residents):
        assert str(path) not in objects, "A resident belongs to more than one original packet"
        objects[str(path)] = dict(
            original_path=str(path), identity=identity(path), origin="original_resident",
            packet=packet["label"],
            logical_destination=P+"/"+packet["label"]+"/"+path.relative_to(folder).as_posix())
    packets.append(dict(label=packet["label"], binding_arrays=packet["binding_arrays"],
                        binding_count=count, resident_files=len(residents),
                        freeze_path=str(freeze), freeze_identity=freeze_identity))

resident_count = len(objects)
for row in bindings:
    key = row["original_resolved_path"]
    if key not in objects:
        path = Path(key)
        got = identity(path)
        name = got["git_blob"]+"-"+path.name
        objects[key] = dict(original_path=key, identity=got, origin="direct_external_object",
                            logical_destination=P+"/referenced-objects/"+name)

extras = {}


def remember(path, destination, role):
    got = identity(path)
    record = dict(source=path.relative_to(BASE).as_posix(), destination=destination,
                  expected=got, role=role)
    if destination in extras:
        assert extras[destination]["expected"] == got
    else:
        extras[destination] = record
    return record


def attachment(path, destination):
    data = path.read_bytes()
    whole = identity_bytes(data)
    if len(data) <= limit:
        copied = D / "exact-objects" / (whole["git_blob"]+"-"+path.name)
        save_new(copied, data)
        remember(copied, destination, "Exact complete original object; roles and reading scope unchanged")
        return dict(kind="exact_complete_utf8_object", destination=destination, identity=whole)
    folder = D / "fragmented-objects" / whole["git_blob"]
    public_folder = P+"/exact-utf8-fragments/"+whole["git_blob"]
    pieces, offset = [], 0
    while offset < len(data):
        end = min(offset+limit, len(data))
        while True:
            try:
                data[offset:end].decode("utf-8")
                break
            except UnicodeDecodeError as error:
                assert error.reason == "unexpected end of data" and end > offset
                end -= 1
        name = "part-"+str(len(pieces)+1).zfill(4)+".txt"
        piece = folder / name
        save_new(piece, data[offset:end])
        record = remember(piece, public_folder+"/"+name,
                          "Exact ordered UTF-8 byte fragment; concatenate without separators")
        pieces.append(dict(file=name, destination=record["destination"],
                           byte_start=offset, byte_end_exclusive=end, identity=record["expected"]))
        offset = end
    assert b"".join((folder / r["file"]).read_bytes() for r in pieces) == data
    index = dict(original_identity=whole,
                 reconstruction="Concatenate the listed raw UTF-8 fragment bytes in order without separators.",
                 fragments=pieces, semantic_rewrite=False)
    index_path = folder / "index.json"
    save_new(index_path, json_bytes(index))
    remember(index_path, public_folder+"/index.json",
             "Whole-object identity and exact UTF-8 reconstruction index")
    return dict(kind="exact_ordered_utf8_fragments",
                original_logical_destination_not_created=destination,
                reconstruction_index=public_folder+"/index.json", identity=whole,
                fragment_count=len(pieces))


for key in sorted(objects):
    record = objects[key]
    path = Path(key)
    assert identity(path) == record["identity"]
    record["publication_target"] = attachment(path, record["logical_destination"])
for row in bindings:
    row["object_key"] = row["original_resolved_path"]
    assert objects[row["object_key"]]["identity"] == expected_identity(row["original_declaration"])

result = dict(
    actor="/root", unit=spec["unit"], package=P,
    created_utc=datetime.now(timezone.utc).isoformat(),
    fixed_preparation_main=spec["fixed_main"],
    fixed_preparation_own_tree=spec["own_tree"],
    packet_counts=packets, original_binding_count=len(bindings),
    resident_original_count=resident_count,
    external_original_path_count=len(objects)-resident_count,
    original_bindings=bindings, original_object_registry=objects,
    additional_fixed_identity_checks=remote_checks,
    original_objects=len(objects),
    fragmented_original_objects=sum(r["publication_target"]["kind"] == "exact_ordered_utf8_fragments"
                                    for r in objects.values()),
    publication_extra_files=[extras[k] for k in sorted(extras)],
    all_identity_and_fileset_differences=0,
    strategy="Each original direct object is a complete exact leaf or has exact ordered UTF-8 fragments and its own reconstruction index. A fragmented logical path is explicitly not claimed to exist.",
    reading_scope="Copying, fragmentation and hashes preserve evidence; they do not add source reading, ancestor coverage, proof repairs or independent votes.",
    original_helpers="All received programs remain inert; only root-owned fully read metadata is executed.",
    mathematical_programs=0, new_proofs=0, new_independent_votes=0, original_problem="OPEN")
save_new(target_map, json_bytes(result))
before = set(extras)
map_target = attachment(target_map, P+"/publication-metadata/original-binding-publication-map.json")
map_attachment = dict(map_identity=identity(target_map), map_target=map_target,
                      files=[extras[k] for k in sorted(set(extras)-before)],
                      self_excluded=True)
attachment_path = D / "publication-map-attachment.json"
save_new(attachment_path, json_bytes(map_attachment))
print(json.dumps(dict(map=str(target_map), identity=identity(target_map),
                      map_attachment=str(attachment_path),
                      packet_counts=packets, bindings=len(bindings),
                      resident_originals=resident_count,
                      external_original_paths=len(objects)-resident_count,
                      original_objects=len(objects),
                      fragmented_original_objects=result["fragmented_original_objects"],
                      original_publication_leaves=len(result["publication_extra_files"]),
                      map_publication_leaves=len(map_attachment["files"]), differences=0)))
