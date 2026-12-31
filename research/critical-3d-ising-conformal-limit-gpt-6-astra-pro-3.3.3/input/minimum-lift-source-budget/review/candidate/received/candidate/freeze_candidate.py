"""Self-written metadata seal for MSB-v1; does not test mathematical claims."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

root = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route")
candidate = root / "candidate"
output = candidate / "candidate-freeze.json"
assert not output.exists(), "Never overwrite a frozen candidate."

def identity(path):
    data = path.read_bytes()
    return {
        "path": str(path.relative_to(root)),
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(data)).encode("ascii") + b"\0" + data
        ).hexdigest(),
    }

preparation = root / "preparation-freeze.json"
preparation_id = identity(preparation)
assert preparation_id["sha256"] == (
    "9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc"
)
old = json.loads(preparation.read_text(encoding="utf-8"))
for declared in old["files"]:
    path = root / declared["path"]
    actual = identity(path)
    for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
        assert actual[key] == declared[key], (declared["path"], key)

received = root / "post-preparation/root-four-cycle-prediction-contrast.md"
received_id = identity(received)
assert received_id["bytes"] == 4655
assert received_id["LF"] == 78
assert received_id["sha256"] == (
    "2385602b98b775429a0eae023372a91bc158933aa10858839c938e713965ed5c"
)
assert received_id["git_blob"] == "337a2f5b02f5288314b7ff70580b3524fdc96f50"

paths = [
    "candidate/minimum-lift-source-budget-and-response-denominator.md",
    "candidate/contribution-and-execution.md",
    "candidate/complete-review-request.md",
    "candidate/repair_draft_tex_bytes.py",
    "candidate/draft-format-repair.json",
    "candidate/freeze_candidate.py",
    "post-preparation/received-history.md",
    "post-preparation/root-four-cycle-prediction-contrast.md",
]
for relative in paths:
    data = (root / relative).read_bytes()
    data.decode("utf-8")
    assert all(byte >= 32 or byte == 10 for byte in data), relative

main = root / paths[0]
main_text = main.read_text(encoding="utf-8")
request = (candidate / "complete-review-request.md").read_text(encoding="utf-8")
assert len(re.findall(r"(?m)^## \d+\.", main_text)) == 10
assert re.findall(r"(?m)^(\d+)\. \*\*", request) == [str(x) for x in range(1, 11)]
assert "\\!left" not in main_text
assert "Original research objective: **OPEN**." in main_text

manifest = {
    "kind": "frozen complete author candidate and full ten-item review request",
    "candidate": "MSB-v1",
    "author": "/root/source_response_route",
    "review_status": "FULL INDEPENDENT NONAUTHOR REVIEW PENDING",
    "original_problem_status": "OPEN",
    "frozen_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    "repository": "TheorySwampland/ising-model",
    "old_source_commit": "10ca00b79a25321da9d5e850f9a72963e11e7dde",
    "preparation": {
        **preparation_id,
        "all_bound_files_reverified_unchanged": len(old["files"]),
        "source_objects": 25,
    },
    "post_preparation_new_source": {
        **received_id,
        "read_scope": "complete 78-LF root-authored finite calibration",
        "review_vote": False,
    },
    "execution": {
        "mathematical_programs": 0,
        "received_helpers_executed": 0,
        "python_rule": "All Python invoked via uv run.",
        "self_written_python": [
            "old-source preparation metadata seal",
            "one exact pre-freeze TeX byte repair",
            "this candidate metadata seal",
        ],
        "remote_mutations": 0,
        "external_messages": 0,
        "sole_remote_publisher": "/root",
        "mathematical_validation": "analytic author checks only; independent review pending",
    },
    "files": [identity(root / relative) for relative in paths],
}
output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "candidate": identity(main),
    "manifest": identity(output),
    "new_bound_files": len(paths),
    "preparation_bound_files_reverified": len(old["files"]),
    "received_root_proof": received_id,
    "review_status": manifest["review_status"],
}, ensure_ascii=False, indent=2))
