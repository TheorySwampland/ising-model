from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
OUT = BASE / "post-bpt-branching-response-route"
TARGET = OUT / "old-source-locators.json"
CHECK = OUT / "old-source-locator-verification.json"
if TARGET.exists() or CHECK.exists():
    raise SystemExit("Refusing to overwrite an existing locator or verification.")

def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {
        "absolute_path": str(path),
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def read_data(relative):
    return json.loads((BASE / relative).read_text())

prior_bpt = read_data("post-rce-parity-connectivity-response-route/old-source-locators.json")
prior_rce = read_data("post-cmu-positive-pool-response-route/old-source-locators.json")
entries = []
checks = []
for prior, selected in [
    (prior_bpt, ["agents", "original-problem", "bcr-main", "bcr-review", "rpc-main", "rpc-review"]),
    (prior_rce, ["CFK-main", "CFK-review", "SSG-main", "SSG-review"]),
]:
    source_by_id = {item["id"]: item for item in prior["source_objects"]}
    for source_id in selected:
        item = dict(source_by_id[source_id])
        now = identity(item["absolute_path"])
        for key in ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob"):
            if now[key] != item[key]:
                raise SystemExit(f"Old identity mismatch: {source_id} {key}")
        item["role_in_this_phase"] = "Old governance or mathematical source; exact same-actor prior full reading may be reused. No new review vote."
        entries.append(item)
        checks.append({"id": source_id, "comparison": "current bytes against prior exact locator", "result": "match"})

specs = [
    ("MPC-main", "rpf-review-preparation/sources/MPC-main.md",
     "9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7",
     "rpf-review-preparation/freeze.json", None, None,
     "Entire manuscript, especially the actual completed-record measure, unchanged physical kernel, nonnegative mixed source polynomial, natural physical-spin density and moments, and exact critical all-real Gaussian and susceptibility scope.",
     "Old mathematical source. This actor was its complete nonauthor reviewer; that earlier vote is not a vote on any later manuscript."),
    ("MPC-review", "rpf-review-preparation/sources/MPC-review.md",
     "7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9",
     "rpf-review-preparation/freeze.json", None, None,
     "Entire exact matching complete MPC review, including full-component passage, source normalizations, natural-density constants, observer fields and all-real scope.",
     "This actor's own earlier full independent review; reuse is reading reuse, not a second vote."),
    ("SG-main", "mpc-review/received-bound/17-original-susceptibility-bound.md",
     None, "mpc-review/review-freeze.json",
     "f6a7a55ef8675b83486f9123b1b1ed530279616f",
     "research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md",
     "Entire old main, with adoption limited to its stated critical infinite-free-state bound and proof. Read its exact MMS, infrared and Duminil-Copin–Panis primary locators and distinguish critical all-integer scope from the near-critical extension and scalar comparison family.",
     "Old published source, actually fully reread this phase. No new susceptibility theorem or new primary-paper audit is claimed."),
    ("SG-review", "mpc-review/received-bound/18-peer332-review-susceptibility-growth-adoption.md",
     None, "mpc-review/review-freeze.json",
     "f6a7a55ef8675b83486f9123b1b1ed530279616f",
     "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md",
     "Entire adoption review. Its separately reviewed strict-refinement main is not supplied or adopted through this review alone. Preserve exact primary and all-real scope.",
     "Old published review, actually fully reread this phase. Its author's deeper primary reading and review vote are not inherited."),
    ("BPT-main-context", "post-rce-parity-connectivity-response-route/bridge-conditioning-and-exponential-tails-of-original-path-roots.md",
     "28d02076cbe0e32aaccfeef87c8d0be01bc3703fa4bc21dc804597b68b695b75",
     "post-rce-parity-connectivity-response-route/candidate-freeze.json", None, None,
     "Entire earlier immutable author manuscript for exact overlap, assumptions and limitations. Treat it as an unreviewed author candidate at this locator's handoff; do not infer a review verdict. It is background for scope comparison, not an independently reviewed premise.",
     "Same actor's earlier sole-author candidate. No independent review has been received by this actor."),
    ("RCE-main-context", "post-cmu-positive-pool-response-route/root-cardinality-and-exponential-fee-response-obstructions.md",
     "62cce17b104853339b9d007e6c985bf3ecfe6cdbfd029bfe4a78f84fd34bbd15",
     "post-cmu-positive-pool-response-route/candidate-freeze.json", None, None,
     "Entire earlier immutable author manuscript for overlap and boundary comparison only. Its then-pending independent review is not assumed to exist or have been received. Do not use this locator to upgrade its status.",
     "Same actor's earlier sole-author candidate. No later review is backfilled into its formation or this locator."),
]

for source_id, relative, expected, authority, ref, repo_path, requirement, role in specs:
    item = identity(BASE / relative)
    if expected is not None and item["sha256"] != expected:
        raise SystemExit(f"Old candidate/source SHA mismatch: {source_id}")
    if source_id == "SG-main" and item["git_blob"] != "4e52753101323f8d104c95965d2e9829aebdff97":
        raise SystemExit("SG main blob mismatch")
    if source_id == "SG-review" and item["git_blob"] != "22771a99697143861cf82558d14db4f56ecc305f":
        raise SystemExit("SG review blob mismatch")
    item = {"id": source_id, **item}
    item["locator"] = {
        "repository_full_name": "TheorySwampland/ising-model",
        "fixed_ref": ref,
        "repository_path": repo_path,
        "git_blob": item["git_blob"],
        "provenance": "Exact old local frozen object independently byte-checked now. Non-null repository locators are explicitly stated in the old MPC manuscript; no fresh remote GET this phase.",
    }
    item["old_identity_authority"] = str(BASE / authority)
    item["reading_requirement"] = requirement + " Reuse only the recipient's own precise full reading; otherwise read the complete body."
    item["role_in_this_phase"] = role
    entries.append(item)
    checks.append({"id": source_id, "comparison": "current bytes and stated old SHA/blob where supplied", "result": "match"})

def all_dicts(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from all_dicts(child)
    elif isinstance(value, list):
        for child in value:
            yield from all_dicts(child)

authorities = sorted({item["old_identity_authority"] for item in entries})
anchors = []
for path in authorities:
    record = identity(path)
    record["role"] = "Old identity authority only. No helper execution, transitive source reading or deeper verification is inherited."
    data = json.loads(Path(path).read_text())
    dictionaries = list(all_dicts(data))
    joins = []
    for item in entries:
        if item["old_identity_authority"] != path:
            continue
        matches = [row for row in dictionaries if row.get("sha256") == item["sha256"]]
        if not matches:
            raise SystemExit(f"No old-authority SHA member for {item['id']}")
        joins.append({
            "id": item["id"],
            "sha256": item["sha256"],
            "matching_metadata_rows": len(matches),
            "result": "exact SHA member found; no external path dereferenced by this search",
        })
    record["selected_direct_members"] = joins
    anchors.append(record)

locator = {
    "kind": "Pure old-source locator; no new candidate formula, proof, result, review request or proposed verdict.",
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "actor": "/root/main_frontier_audit",
    "source_objects": entries,
    "identity_anchors": anchors,
    "scope": "Only these old exact bodies and their stated contracts are handed off. Earlier source/review/candidate roles remain distinct; the original problem remains open.",
    "history": "BPT and RCE are prior immutable author candidates, not independent review votes. The present phase's new mathematics is not contained in this locator.",
    "access": "All listed old objects are read-only. Received helpers must not be executed, imported, sourced or adapted. No unhanded new directory is authorized.",
}
TARGET.write_text(json.dumps(locator, ensure_ascii=False, indent=2) + "\n")
verification = {
    "checked_utc": datetime.now(timezone.utc).isoformat(),
    "actor": "/root/main_frontier_audit",
    "source_checks": checks,
    "source_objects": len(entries),
    "old_identity_anchors": len(anchors),
    "direct_selected_memberships": sum(len(item["selected_direct_members"]) for item in anchors),
    "differences": [],
    "limits": "Metadata and exact direct member identities only. No mathematical program, received helper, source-paper claim, remote GET, deep ancestor replay or additional vote.",
    "locator_identity": identity(TARGET),
}
CHECK.write_text(json.dumps(verification, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"locator": identity(TARGET), "verification": identity(CHECK), "sources": len(entries), "anchors": len(anchors), "differences": []}, indent=2))
