"""Self-written, one-use pre-freeze text repair; no mathematical calculation."""
from pathlib import Path
import hashlib
import json

root = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route")
candidate = root / "candidate"
assert not (candidate / "candidate-freeze.json").exists()
target = candidate / "minimum-lift-source-budget-and-response-denominator.md"
report = candidate / "draft-format-repair.json"
assert not report.exists()
before = target.read_bytes()
data = before
repairs = [
    (b"\rm", b"\\rm", 2, "two escaped rm commands became literal carriage returns"),
    (b"\\!left[", b"\\!\\left[", 1, "restore one missing TeX left-command backslash"),
]
record = []
for old, new, expected, description in repairs:
    actual = data.count(old)
    assert actual == expected, (description, actual, expected)
    data = data.replace(old, new)
    record.append({"description": description, "count": actual})
assert all(byte >= 32 or byte == 10 for byte in data)
target.write_bytes(data)
result = {
    "kind": "self-written exact draft text-byte repair before candidate freeze",
    "mathematical_program": False,
    "target": target.name,
    "before_sha256": hashlib.sha256(before).hexdigest(),
    "after_sha256": hashlib.sha256(data).hexdigest(),
    "repairs": record,
    "CR_after": data.count(b"\r"),
}
report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(result, ensure_ascii=False))
