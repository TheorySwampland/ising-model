"""Root-authored explicit frozen JSON/path mapping, byte identities and UTF-8 copies.

Version four adds explicit document/row/path-base selectors and preserves five-field
declarations without calling a measured final LF an original declared field.
No proof, mathematical experiment, received-helper import, or network operation.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
ALIASES = {"bytes": "bytes", "LF": "LF", "lf": "LF", "CR": "CR", "cr": "CR",
           "final_LF": "final_LF", "final_lf": "final_LF", "sha256": "sha256", "git_blob": "git_blob"}
REQUIRED = {"bytes", "LF", "CR", "sha256", "git_blob"}

def ident_bytes(data):
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()}

def ident(path):
    return ident_bytes(path.read_bytes())

def pointer(document, value):
    if value == "":
        return document
    assert value.startswith("/")
    result = document
    for key in value[1:].split("/"):
        key = key.replace("~1", "/").replace("~0", "~")
        result = result[int(key)] if isinstance(result, list) else result[key]
    return result

def local(value, parent):
    raw = Path(value)
    assert not raw.is_symlink()
    path = (raw if raw.is_absolute() else parent / raw).resolve()
    assert path.is_relative_to(BASE) and path.is_file() and not path.is_symlink(), str(path)
    return path

def declaration(source):
    result = {}
    original_fields = {}
    for key, value in source.items():
        if key in ALIASES:
            canonical = ALIASES[key]
            assert canonical not in result or result[canonical] == value
            result[canonical] = value
            original_fields[key] = value
    assert REQUIRED <= set(result), "Missing one of five required native identity fields"
    return result, original_fields

def match(path, expected):
    actual = ident(path)
    assert all(actual[k] == value for k, value in expected.items()), str(path)
    return actual

def new_file(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert not path.is_symlink() and path.read_bytes() == data, str(path)
    else:
        with path.open("xb") as stream:
            stream.write(data)

def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

parser = argparse.ArgumentParser()
parser.add_argument("specification")
args = parser.parse_args()
spec_path = local(args.specification, BASE)
DEST = spec_path.parent
spec = json.loads(spec_path.read_bytes())
PACKAGE = spec["package"]
assert PACKAGE.startswith("input/") and ".." not in Path(PACKAGE).parts
limit = spec["maximum_object_fragment_bytes"]
assert isinstance(limit, int) and 10000 <= limit <= 400000
map_path = DEST / "original-binding-publication-map.json"
assert not map_path.exists(), "A completed publication map is immutable"
objects, bindings, packet_records = {}, [], []

for packet in spec["original_packets"]:
    folder = (BASE / packet["source_directory"]).resolve()
    assert folder.is_relative_to(BASE) and folder.is_dir()
    freeze = local(packet["freeze"], folder)
    freeze_id = ident(freeze)
    assert freeze_id["sha256"] == packet["expected_sha256"]
    residents = {freeze}
    sources_used = []
    packet_bindings = []
    for source in packet["binding_sources"]:
        document_path = local(source["document"], folder)
        document = json.loads(document_path.read_bytes())
        selected = pointer(document, source["array_pointer"])
        mode = source.get("mode", "array")
        rows = [selected] if mode == "single" else selected
        assert isinstance(rows, list)
        path_parent = BASE if source["path_base"] == "workspace" else folder
        assert source["path_base"] in ("workspace", "packet")
        row_records = []
        for index, row in enumerate(rows):
            selected_row = pointer(row, source.get("row_pointer", ""))
            identity_source = pointer(selected_row, source.get("identity_pointer", ""))
            expected, native_fields = declaration(identity_source)
            path_value = pointer(selected_row, source["path_pointer"])
            path = local(path_value, path_parent)
            actual = match(path, expected)
            if path.is_relative_to(folder):
                residents.add(path)
            record = {"packet": packet["label"], "original_document": str(document_path),
                      "original_array_pointer": source["array_pointer"], "mode": mode,
                      "original_index": index, "original_row": row,
                      "row_pointer": source.get("row_pointer", ""),
                      "identity_pointer": source.get("identity_pointer", ""),
                      "path_pointer": source["path_pointer"], "path_base": source["path_base"],
                      "native_declared_identity_fields": native_fields,
                      "normalized_declared_identity": expected, "actual_measured_identity": actual,
                      "separately_measured_not_native_final_LF": actual["final_LF"] if "final_LF" not in expected else None,
                      "original_resolved_path": str(path), "differences": 0}
            packet_bindings.append(record)
            row_records.append(index)
        sources_used.append({"document": str(document_path), "document_identity": ident(document_path),
                             "array_pointer": source["array_pointer"], "mode": mode, "rows": len(row_records)})
    assert len(packet_bindings) == packet["bound_count"], packet["label"]
    found = list(folder.rglob("*"))
    assert not any(p.is_symlink() for p in found)
    actual_files = {p.resolve() for p in found if p.is_file()}
    assert residents == actual_files and len(residents) == packet["resident_files"], packet["label"]
    for source in sources_used:
        assert Path(source["document"]) in residents, "A binding document is not a packet resident"
    for path in sorted(residents):
        key = str(path)
        assert key not in objects, "One resident file belongs to two frozen packets"
        objects[key] = {"original_path": key, "identity": ident(path), "origin": "original_resident",
                        "packet": packet["label"],
                        "logical_destination": PACKAGE + "/" + packet["label"] + "/" + path.relative_to(folder).as_posix()}
    bindings.extend(packet_bindings)
    packet_records.append({"label": packet["label"], "freeze_path": str(freeze), "freeze_identity": freeze_id,
                           "binding_sources": sources_used, "binding_count": len(packet_bindings),
                           "resident_files": len(residents)})

resident_count = len(objects)
for binding in bindings:
    key = binding["original_resolved_path"]
    if key not in objects:
        path = Path(key)
        actual = ident(path)
        objects[key] = {"original_path": key, "identity": actual, "origin": "direct_external_object",
                        "logical_destination": PACKAGE + "/referenced-objects/" + actual["git_blob"] + "-" + path.name}
extras = {}

def remember(path, destination, role):
    actual = ident(path)
    row = {"source": path.relative_to(BASE).as_posix(), "destination": destination,
           "expected": actual, "role": role}
    if destination in extras:
        assert extras[destination]["expected"] == actual
    else:
        extras[destination] = row
    return row

def attach(path, destination):
    data = path.read_bytes()
    whole = ident_bytes(data)
    if len(data) <= limit:
        copy = DEST / "exact-objects" / (whole["git_blob"] + "-" + path.name)
        new_file(copy, data)
        remember(copy, destination, "Complete exact original bytes; no role, reading or status rewrite")
        return {"kind": "exact_complete_utf8_object", "destination": destination, "identity": whole}
    directory = DEST / "fragmented-objects" / whole["git_blob"]
    public_directory = PACKAGE + "/exact-utf8-fragments/" + whole["git_blob"]
    pieces, start = [], 0
    while start < len(data):
        end = min(start + limit, len(data))
        while True:
            try:
                data[start:end].decode("utf-8")
                break
            except UnicodeDecodeError as error:
                assert error.reason == "unexpected end of data" and end > start
                end -= 1
        name = "part-" + str(len(pieces) + 1).zfill(4) + ".txt"
        part = directory / name
        new_file(part, data[start:end])
        row = remember(part, public_directory + "/" + name, "Ordered exact UTF-8 bytes; concatenate without separators")
        pieces.append({"file": name, "destination": row["destination"], "byte_start": start,
                       "byte_end_exclusive": end, "identity": row["expected"]})
        start = end
    assert b"".join((directory / row["file"]).read_bytes() for row in pieces) == data
    index = {"original_identity": whole, "fragments": pieces, "semantic_rewrite": False,
             "reconstruction": "Concatenate raw UTF-8 fragment bytes in listed order, with no separator."}
    index_path = directory / "index.json"
    new_file(index_path, json_bytes(index))
    remember(index_path, public_directory + "/index.json", "Whole identity and exact fragment reconstruction")
    return {"kind": "exact_ordered_utf8_fragments", "original_logical_destination_not_created": destination,
            "reconstruction_index": public_directory + "/index.json",
            "identity": whole, "fragment_count": len(pieces)}

for key in sorted(objects):
    item = objects[key]
    path = Path(key)
    assert ident(path) == item["identity"]
    item["publication_target"] = attach(path, item["logical_destination"])
for binding in bindings:
    key = binding["original_resolved_path"]
    binding["object_key"] = key
    assert all(objects[key]["identity"][k] == value
               for k, value in binding["normalized_declared_identity"].items())

result = {"actor": "/root", "unit": spec["unit"], "package": PACKAGE,
          "created_utc": datetime.now(timezone.utc).isoformat(),
          "fixed_preparation_main": spec["fixed_main"], "fixed_preparation_own_tree": spec["own_tree"],
          "packet_counts": packet_records, "original_binding_count": len(bindings),
          "resident_original_count": resident_count, "external_original_path_count": len(objects) - resident_count,
          "original_bindings": bindings, "original_object_registry": objects, "original_objects": len(objects),
          "fragmented_original_objects": sum(x["publication_target"]["kind"] == "exact_ordered_utf8_fragments" for x in objects.values()),
          "publication_extra_files": [extras[k] for k in sorted(extras)], "all_identity_and_fileset_differences": 0,
          "identity_policy": "Compare every natively declared identity field; retain five-field declarations as five and record measured final LF separately.",
          "source_depth": "Only the explicitly selected direct arrays are traversed. Exact external freezes do not claim their transitive descendants were read or rechecked.",
          "reading_scope": "Byte preservation and JSON mapping create no semantic reading, proof repair, author role or independent vote.",
          "original_helpers": "Received code stays inert. Only root-owned fully read finite metadata executes.",
          "mathematical_programs": 0, "new_proofs": 0, "new_independent_votes": 0, "original_problem": "OPEN"}
new_file(map_path, json_bytes(result))
before = set(extras)
map_target = attach(map_path, PACKAGE + "/publication-metadata/original-binding-publication-map.json")
attachment = {"map_identity": ident(map_path), "map_target": map_target,
              "files": [extras[k] for k in sorted(set(extras) - before)], "self_excluded": True}
attachment_path = DEST / "publication-map-attachment.json"
new_file(attachment_path, json_bytes(attachment))
print(json.dumps({"map": str(map_path), "identity": ident(map_path), "map_attachment": str(attachment_path),
                  "packets": packet_records, "bindings": len(bindings), "resident_originals": resident_count,
                  "external_original_paths": len(objects) - resident_count, "original_objects": len(objects),
                  "fragmented_original_objects": result["fragmented_original_objects"],
                  "original_publication_leaves": len(result["publication_extra_files"]),
                  "map_publication_leaves": len(attachment["files"]), "differences": 0}))
