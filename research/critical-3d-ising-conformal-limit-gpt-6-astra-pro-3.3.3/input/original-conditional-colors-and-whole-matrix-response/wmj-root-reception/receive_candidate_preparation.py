"""Root-authored finite file/JSON identity reception only; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
OUT = BASE / "oct12-whole-matrix-root-intake"
ALIASES = {"bytes": "bytes", "lf": "LF", "LF": "LF", "cr": "CR", "CR": "CR",
           "final_lf": "final_LF", "final_LF": "final_LF", "sha256": "sha256", "git_blob": "git_blob"}
rows = []

def local(value, parent=BASE):
    p = Path(value)
    p = (p if p.is_absolute() else parent / p).resolve()
    if not p.is_relative_to(BASE) or not p.is_file() or p.is_symlink():
        raise ValueError("Not an ordinary workspace file: " + str(p))
    return p

def identity(p):
    b = p.read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode("ascii") + b"\0" + b).hexdigest()}

def compare(label, p, declaration):
    expected = {}
    for key, value in declaration.items():
        if key in ALIASES:
            canonical = ALIASES[key]
            if canonical in expected and expected[canonical] != value:
                raise ValueError("Conflicting identity aliases: " + label)
            expected[canonical] = value
    if not {"bytes", "LF", "CR", "sha256", "git_blob"}.issubset(expected):
        raise ValueError("Missing declared identity field: " + label)
    actual = identity(p)
    differences = {k: {"expected": v, "actual": actual[k]} for k, v in expected.items() if actual[k] != v}
    rows.append({"label": label, "path": str(p), "declared_fields": list(expected),
                 "expected": expected, "actual": actual, "differences": differences,
                 "separately_measured_final_LF": actual["final_LF"] if "final_LF" not in expected else None})

def read_json(p):
    return json.loads(p.read_bytes().decode("utf-8"))

def pin(label, p, sha):
    actual = identity(p)
    rows.append({"label": label, "path": str(p), "expected_sha256": sha, "actual": actual,
                 "differences": {} if actual["sha256"] == sha else {"sha256": actual["sha256"]}})

def fileset(label, directory, expected):
    actual = sorted(str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file())
    rows.append({"label": label, "expected": sorted(expected), "actual": actual,
                 "differences": {} if actual == sorted(expected) else {"file_set": True}})

candidate_dir = BASE / "oct12-query-restoration-positive-floor"
candidate_path = local("wmj-freeze.json", candidate_dir)
pin("WMJ external freeze", candidate_path, "ae344e44656f3d416536705d634d2e7d255c76affe6325c4d6f22ff269c50a82")
candidate = read_json(candidate_path)
candidate_members = []
for n, item in enumerate(candidate["members"]):
    p = local(item["path"])
    if not p.is_relative_to(candidate_dir):
        raise ValueError("WMJ resident path outside its packet")
    compare("WMJ member " + str(n), p, item)
    candidate_members.append(str(p.relative_to(candidate_dir)))
for n, item in enumerate(candidate["source_rechecks"]):
    compare("WMJ direct source " + str(n), local(item["expected"]["path"]), item["expected"])
fileset("WMJ exact packet", candidate_dir, candidate_members + ["wmj-freeze.json"])

prep_dir = BASE / "oct12-whole-matrix-review-preparation"
prep_path = local("preparation-freeze.json", prep_dir)
pin("WMJ old-preparation external freeze", prep_path, "af7d08d69890fa2d77eadc0aed87b53702ca9446b4917b70eb29a8442b56574f")
prep = read_json(prep_path)
for n, item in enumerate(prep["members"]):
    compare("WMJ preparation member " + str(n), local(item["relative_path"], prep_dir), item["identity"])
fileset("WMJ old-preparation exact packet", prep_dir,
        [x["relative_path"] for x in prep["members"]] + ["preparation-freeze.json"])
register = read_json(local("source-register.json", prep_dir))
for item in register["sources"]:
    compare("WMJ preparation original " + item["id"], local(item["original_path"]), item["identity"])
    compare("WMJ preparation retained " + item["id"], local(item["retained_path"], prep_dir), item["identity"])
metadata = read_json(local("metadata-binding-extract.json", prep_dir))
for item in metadata["objects"]:
    p = local(item["original_path"])
    compare("WMJ preparation metadata " + item["id"], p, item["identity"])
    doc = read_json(p)
    for binding in item["selected_bindings"]:
        selected = doc
        for key in binding["pointer"].strip("/").split("/"):
            key = key.replace("~1", "/").replace("~0", "~")
            selected = selected[int(key)] if isinstance(selected, list) else selected[key]
        rows.append({"label": item["id"] + binding["pointer"], "path": str(p),
                     "expected": binding["exact_value"], "actual": selected,
                     "differences": {} if selected == binding["exact_value"] else {"binding": True}})

display_dir = BASE / "oct12-whole-matrix-review-preparation-display-note"
display_path = local("display-identity.json", display_dir)
pin("WMJ separate display identity", display_path, "5c256c07055136d2cb0b52f456700e565487cef6f3851dae31165cb57be800ad")
display = read_json(display_path)
for item in display["members_before_identity"]:
    compare("WMJ display member " + item["path"], local(item["path"], display_dir), item["identity"])
original = local(display["original_path"])
readable = local(display["readable_path"])
compare("WMJ display original", original, display["original_identity"])
compare("WMJ display readable", readable, display["readable_identity"])
literal_ok = original.read_bytes().count(b"\r") == 1 and original.read_bytes().replace(b"\r", b"\\r") == readable.read_bytes()
rows.append({"label": "WMJ display exact one-CR literal replacement", "differences": {} if literal_ok else {"literal_change": True}})
fileset("WMJ display exact packet", display_dir,
        [x["path"] for x in display["members_before_identity"]] + ["display-identity.json"])

failures = [x for x in rows if x["differences"]]
report = {"actor": "/root", "role": "integration and direct reception; zero independent review votes",
          "unit": "Ising 3.3.3", "created_utc": datetime.now(timezone.utc).isoformat(),
          "scope": "Exact native WMJ, old preparation, selected original metadata bindings and separate literal display repair",
          "received_helpers_executed_imported_or_adapted": 0, "mathematical_programs": 0,
          "checked_count": len(rows), "difference_count": len(failures), "checks": rows}
if failures:
    raise ValueError(json.dumps(failures, ensure_ascii=False))
out = OUT / "candidate-preparation-and-display-direct-reception.json"
if out.exists():
    raise FileExistsError(str(out))
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(out), "identity": identity(out), "checks": len(rows), "differences": 0}, ensure_ascii=False))
