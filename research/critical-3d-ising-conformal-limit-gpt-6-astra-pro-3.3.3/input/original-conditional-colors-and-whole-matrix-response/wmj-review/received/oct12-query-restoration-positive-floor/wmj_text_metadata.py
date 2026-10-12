"""WMJ author's metadata only: exact text identities and immutable inventory."""

from pathlib import Path
import datetime
import hashlib
import json
import sys


packet = Path(__file__).resolve().parent
workspace = packet.parent


def identify(path):
    data = path.read_bytes()
    data.decode("utf-8", errors="strict")
    header = ("blob " + str(len(data)) + "\0").encode("ascii")
    return {
        "path": str(path.relative_to(workspace)),
        "bytes": len(data),
        "lf": data.count(b"\n"),
        "cr": data.count(b"\r"),
        "final_lf": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(header + data).hexdigest(),
    }


def save_new(name, value):
    with (packet / name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def source_capture():
    spec = json.loads((packet / "source-spec.json").read_text(encoding="utf-8"))
    rows = []
    checks = []
    for source in spec["sources"]:
        actual = identify(workspace / source["path"])
        rows.append({"source": source, "actual": actual})
        for expected_key, actual_key in [
            ("expected_sha256", "sha256"),
            ("expected_lf", "lf"),
        ]:
            expected = source[expected_key]
            if expected is not None:
                checks.append({
                    "source_id": source["id"],
                    "field": actual_key,
                    "expected": expected,
                    "actual": actual[actual_key],
                    "ok": expected == actual[actual_key],
                })
        if "remote" in source:
            expected = source["remote"]["returned_blob"]
            checks.append({
                "source_id": source["id"],
                "field": "fixed_remote_blob",
                "expected": expected,
                "actual": actual["git_blob"],
                "ok": expected == actual["git_blob"],
            })
    failed = [row for row in checks if not row["ok"]]
    result = {
        "packet": "WMJ-v1",
        "author": "/root/positive_response_recovery",
        "captured_utc": now(),
        "method": "Own fully read text metadata script; no mathematical evaluation.",
        "source_spec_identity": identify(packet / "source-spec.json"),
        "sources": rows,
        "checks": checks,
        "check_count": len(checks),
        "difference_count": len(failed),
    }
    if failed:
        print(json.dumps({"differences": failed}, ensure_ascii=False))
        raise SystemExit("Source identity mismatch; no source receipt written.")
    save_new("source-identities.json", result)
    print(json.dumps({
        "phase": "sources",
        "sources": len(rows),
        "checks": len(checks),
        "differences": len(failed),
        "receipt": identify(packet / "source-identities.json"),
    }, ensure_ascii=False))


def freeze():
    receipt_path = packet / "source-identities.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    checked = []
    for row in receipt["sources"]:
        actual = identify(workspace / row["source"]["path"])
        checked.append({
            "source_id": row["source"]["id"],
            "expected": row["actual"],
            "actual": actual,
            "ok": actual == row["actual"],
        })
    spec_actual = identify(packet / "source-spec.json")
    checked.append({
        "source_id": "source-spec",
        "expected": receipt["source_spec_identity"],
        "actual": spec_actual,
        "ok": spec_actual == receipt["source_spec_identity"],
    })
    failed = [row for row in checked if not row["ok"]]
    if failed:
        print(json.dumps({"differences": failed}, ensure_ascii=False))
        raise SystemExit("Changed source; freeze not written.")
    files = sorted(path for path in packet.rglob("*") if path.is_file())
    if any(path.name == "wmj-freeze.json" for path in files):
        raise SystemExit("Freeze already exists; no overwriting allowed.")
    identities = [identify(path) for path in files]
    freeze_value = {
        "packet": "Ising 3.3.3 WMJ-v1",
        "status": "Author frozen; requires complete nonauthor review; positive floor OPEN.",
        "author": "/root/positive_response_recovery",
        "frozen_utc": now(),
        "members": identities,
        "member_count_excluding_freeze": len(identities),
        "resident_count_including_freeze": len(identities) + 1,
        "source_rechecks": checked,
        "check_count": len(checked),
        "difference_count": len(failed),
    }
    save_new("wmj-freeze.json", freeze_value)
    print(json.dumps({
        "phase": "freeze",
        "members": len(identities),
        "source_rechecks": len(checked),
        "differences": len(failed),
        "freeze": identify(packet / "wmj-freeze.json"),
    }, ensure_ascii=False))


if len(sys.argv) != 2 or sys.argv[1] not in {"sources", "freeze"}:
    raise SystemExit("Use the metadata-only phase sources or freeze.")
if sys.argv[1] == "sources":
    source_capture()
else:
    freeze()
