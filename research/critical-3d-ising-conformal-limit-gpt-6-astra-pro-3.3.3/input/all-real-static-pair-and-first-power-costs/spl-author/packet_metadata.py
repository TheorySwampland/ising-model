"""Own finite identity tool for SPL. No mathematical or received-code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path(__file__).resolve().parent
WORK = BASE.parent
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
MEMBERS = (
    "opening-and-formation.md",
    "formation-checkpoint-0040.md",
    "formation-checkpoint-0050.md",
    "all-real-static-pair-bounds-and-logarithmic-first-power-costs.md",
    "navigation/b37-report.md",
    "source-reading-and-contracts.md",
    "source-specification.json",
    "author-self-check.md",
    "complete-independent-review-request.md",
    "packet_metadata.py",
    "source-identities.json",
    "execution-and-final-readback.md",
)
FREEZE = "candidate-freeze.json"

def stamp():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    data = path.read_bytes()
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return {
        "bytes": len(data), "LF": data.count(b"\n"),
        "CR": data.count(b"\r"), "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(header + data).hexdigest(),
    }

def source_path(relative):
    path = (WORK / relative).resolve(strict=True)
    if WORK not in path.parents or not path.is_file():
        raise ValueError("Source must be one finite file within this workspace")
    return path

def compare(label, actual, expected, differences):
    if not set(expected).issubset(FIELDS):
        raise ValueError("Unknown metadata field")
    for key, value in expected.items():
        if actual[key] != value:
            differences.append({"object": label, "field": key,
                                "expected": value, "actual": actual[key]})
    return len(expected)

def inputs():
    spec = json.loads((BASE / "source-specification.json").read_text())
    if len(spec["sources"]) != 15 or len(spec["resident_navigation"]) != 1:
        raise ValueError("Unexpected bounded source inventory")
    rows, differences, counts = [], [], {"external": 0, "navigation": 0}
    for item in spec["sources"]:
        found = identity(source_path(item["path"]))
        counts["external"] += compare(item["path"], found,
                                      item["expected"], differences)
        rows.append({"kind": "external", "label": item["label"],
                     "path": item["path"], "identity": found})
    for item in spec["resident_navigation"]:
        path = BASE / item["path"]
        if path.resolve(strict=True) != path or not path.is_file():
            raise ValueError("Invalid resident navigation file")
        found = identity(path)
        counts["navigation"] += compare(item["path"], found,
                                        item["expected"], differences)
        rows.append({"kind": "navigation", "path": item["path"],
                     "identity": found})
    keys = [(row["kind"], row["path"]) for row in rows]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate bounded source entry")
    return spec, rows, differences, counts

def new_json(name, value):
    with (BASE / name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, indent=2, ensure_ascii=False) + "\n")

def inventory(expected):
    found = set()
    for path in BASE.rglob("*"):
        if path.is_symlink():
            raise ValueError("Symlink in candidate packet")
        if path.is_file():
            found.add(path.relative_to(BASE).as_posix())
    if found != set(expected):
        raise ValueError({"missing": sorted(set(expected) - found),
                          "extra": sorted(found - set(expected))})

def receipt_check(rows, differences):
    receipt = json.loads((BASE / "source-identities.json").read_text())
    previous = {(row["kind"], row["path"]): row["identity"]
                for row in receipt["bound_objects"]}
    current = {(row["kind"], row["path"]): row["identity"] for row in rows}
    if set(previous) != set(current):
        raise ValueError("Source receipt inventory changed")
    checked = 0
    for key in current:
        checked += compare(str(key), current[key], previous[key], differences)
    return checked

def require_clean(differences):
    if differences:
        raise ValueError({"differences": differences})

def run(mode):
    spec, rows, differences, counts = inputs()
    require_clean(differences)
    if mode == "receive":
        value = {
            "created_utc": stamp(), "actor": "/root/blc_adoption_recovery",
            "role": "SPL author source identity reception; no review vote",
            "external_objects": 15, "resident_navigation_objects": 1,
            "supplied_field_checks": counts, "differences": differences,
            "bound_objects": rows, "primary_web_source": spec["primary_web_source"],
            "limit": "Direct identities only; no ancestor inventory replay or proof execution.",
        }
        new_json("source-identities.json", value)
        print(json.dumps({"mode": mode, "created_utc": value["created_utc"],
                          "supplied_field_checks": counts, "differences": 0,
                          "receipt_identity": identity(BASE / "source-identities.json")}))
        return
    receipt_fields = receipt_check(rows, differences)
    require_clean(differences)
    if mode == "seal":
        inventory(MEMBERS)
        value = {
            "created_utc": stamp(), "actor": "/root/blc_adoption_recovery",
            "unit": "Ising 3.3.3", "candidate": "SPL-v1",
            "status": "Complete authored candidate awaiting whole nonauthor review",
            "independent_review_votes": 0,
            "resident_files_including_freeze": len(MEMBERS) + 1,
            "source_supplied_field_checks": counts,
            "source_receipt_identity_fields_checked": receipt_fields,
            "differences": 0,
            "bound_objects": [{"path": name, "identity": identity(BASE / name)}
                              for name in MEMBERS],
            "scope": "Original all-real pair and polylog first-power costs; uniform endpoint and original objective OPEN.",
            "execution": "Own fully read finite metadata only; received helpers inert; mathematics manual.",
        }
        new_json(FREEZE, value)
        print(json.dumps({"mode": mode, "created_utc": value["created_utc"],
                          "resident_files_including_freeze": len(MEMBERS) + 1,
                          "supplied_field_checks": counts,
                          "receipt_identity_fields": receipt_fields,
                          "differences": 0, "freeze_identity": identity(BASE / FREEZE)}))
        return
    if mode == "verify":
        inventory(MEMBERS + (FREEZE,))
        frozen = json.loads((BASE / FREEZE).read_text())
        if (frozen["resident_files_including_freeze"] != len(MEMBERS) + 1
                or {x["path"] for x in frozen["bound_objects"]} != set(MEMBERS)):
            raise ValueError("Invalid frozen member inventory")
        fields = 0
        for item in frozen["bound_objects"]:
            fields += compare(item["path"], identity(BASE / item["path"]),
                              item["identity"], differences)
        require_clean(differences)
        print(json.dumps({"mode": mode, "verified_utc": stamp(),
                          "resident_files_including_freeze": len(MEMBERS) + 1,
                          "member_identity_fields": fields,
                          "supplied_field_checks": counts,
                          "receipt_identity_fields": receipt_fields,
                          "differences": 0, "freeze_identity": identity(BASE / FREEZE)}))
        return
    raise ValueError("Mode must be receive, seal or verify")

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("receive", "seal", "verify"):
        raise SystemExit("Usage: packet_metadata.py receive|seal|verify")
    run(sys.argv[1])
