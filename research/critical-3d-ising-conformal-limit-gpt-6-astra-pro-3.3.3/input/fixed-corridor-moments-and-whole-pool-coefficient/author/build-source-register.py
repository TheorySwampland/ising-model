"""Self-authored text/identity administration only. No mathematical evaluation."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

base = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
root = base / "post-qsr-original-pool-response-route"
for name in ["source-register.json", "old-source-locators.json", "source-identity-verification.json"]:
    assert not (root / name).exists(), name

def read(p):
    return json.loads(Path(p).read_text())

def identity(p):
    raw = Path(p).read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

authority_names = {
    "ACW": "next-original-p-response-frontier/acw-freeze.json",
    "RPF-prep": "rpf-review-preparation/freeze.json",
    "RPF-review": "rpf-review/review-freeze.json",
    "WPV-review": "wpv-review/review-freeze.json",
    "peer-intake": "post-lts-peer-response-intake/intake-freeze.json",
}
authorities = {}
for key, rel in authority_names.items():
    path = base / rel
    obj = read(path)
    entries = obj.get("bound_objects", obj.get("bound_files"))
    assert isinstance(entries, list), key
    index = {}
    for member in entries:
        p = Path(member["path"])
        p = p if p.is_absolute() else path.parent / p
        index[str(p)] = member
    authorities[key] = {"path": str(path), "identity": identity(path), "members": index}

records = []
checks = []
def add(label, p, authority, expected, locator, requirement, current, evidence, role="Old-source reader; zero new review votes"):
    p = Path(p)
    actual = identity(p)
    member = authorities[authority]["members"].get(str(p))
    assert member is not None, (label, "not a direct old member", str(p))
    for source, values in [("old direct member", member), ("old source record", expected)]:
        for field in ["bytes", "LF", "sha256", "git_blob"]:
            if field in values:
                assert actual[field] == values[field], (label, source, field)
    checks.append({"id": label, "path": str(p), "direct_authority": authority,
                   "actual_identity": actual, "matched": True})
    records.append({
        "id": label, "absolute_path": str(p), "identity": actual,
        "old_identity_authority": authorities[authority]["path"],
        "locator": locator, "old_contract_reading_requirement": requirement,
        "same_actor_prior_complete_body": True, "prior_own_reading_evidence": evidence,
        "current_reread_scope": current, "current_first_personal_read": False,
        "role": role, "new_review_votes": 0, "deeper_readings_or_checks_inherited": False,
    })

acw_locator_path = base / "next-original-p-response-frontier/old-source-preparation-locators.json"
acw = read(acw_locator_path)["mathematical_objects"]
acw_scopes = {
    "original-p-two-source-gaussian-root-moments.md":
        ("OPRM-main", "Full original-P law, general envelope theorem, all proofs and strict endpoints.", "Full 1–372 LF reread in this phase."),
    "review-original-p-two-source-gaussian-root-moments.md":
        ("OPRM-review", "Entire corresponding review, including normalization, critical passage, all scope and source roles.", "Full 1–211 LF reread in this phase."),
    "susceptibility-growth-and-completed-clock-powers.md":
        ("GRC-main", "Full body; homogeneous comparisons, annular/axial proof, original-prior likelihood integration, and exact record-family limits.", "Full 1–369 LF reread in this phase; last 257–369 returned in chunk 136a51."),
    "review-susceptibility-growth-and-completed-clock-powers.md":
        ("GRC-review", "Entire review; keep its adopted axial primary contract distinct from the recipient's own direct paper reading.", "Full 1–137 LF reread in this phase."),
    "conditional-root-moments-and-pool-response-gates.md":
        ("RGT-main", "Entire original law, conditional-root hypotheses, genuine pool padding and response-gate proofs; keep all density/family conditions.", "Full 1–280 LF reread; indirect old MGC discussion only, no MGC body read."),
    "review-conditional-root-moments-and-pool-response-gates.md":
        ("RGT-review", "Entire matching review and source/limit boundaries.", "Exact own earlier full reading reused; no new full reread."),
    "original-p-moments-and-actual-attachment-response-tails.md":
        ("PRT-main", "Entire actual-P attachment and pool-response tail proof, including its costs and scale-family assumptions.", "Current 1–90 LF selected reread; own prior full 182 LF reused."),
    "review-original-p-moments-and-actual-attachment-response-tails.md":
        ("PRT-review", "Entire matching review and actual-law/cost boundaries.", "Exact own earlier full 146 LF reused; no new full reread."),
}
for old in acw:
    name = Path(old["absolute_path"]).name
    if name in acw_scopes:
        label, req, current = acw_scopes[name]
        add(label, old["absolute_path"], "ACW", old,
            {"repository_full_name": old["repository_full_name"], "fixed_ref": old["fixed_ref"],
             "repository_path": old["repository_path"], "git_blob": old["git_blob"]},
            req, current, str(base / "next-original-p-response-frontier/source-reading-and-contributions.md"))

prep_coverage_path = base / "rpf-review-preparation/source-reading-coverage.json"
prep = read(prep_coverage_path)["records"]
prep_selected = {
    "IRM-main": ("Full unchanged corridor, original two priors, input envelope, bounded-sector and whole-prior retained completion contracts.", "Full 1–198 LF reread."),
    "IRM-review": ("Entire matching review and exact bounded-sector/whole-prior distinction.", "Full 1–95 LF reread."),
    "LH-main": ("Entire actual minimum-hit lift, original loss, no-hit budget, normalized prefix kernel and original future.", "Current 70–145 LF; exact own prior full 209 LF reused."),
    "LH-review": ("Entire corresponding review, including all conditioning and original-law scope.", "Exact own prior full 83 LF reused."),
    "PPD-main": ("Entire actual parity record, genuine queried padding, full original-kernel positivity and critical passage.", "Current 12–110 LF plus targeted rg previews; exact own prior full 296 LF reused."),
    "PPD-complete-review": ("Entire complete PPD review, including the finite-record and infinite-sample-space scope distinction.", "Exact own prior full 197 LF reused; first receipt was after LPO freeze and before RPF preparation."),
    "MPC-main": ("Entire actual physical-kernel positivity, original pool and complete critical passage; preserve same observer and original priors.", "Exact own prior full 390 LF reused."),
    "MPC-review": ("Entire original complete nonauthor review and actual critical/observer boundaries.", "Exact own prior full own MPC review reused."),
    "CFK-main": ("Entire original colored-FK kernel, physical marginals, source bias and finite/critical contracts.", "Exact own prior full 350 LF reused."),
    "CFK-review": ("Entire corresponding review at its actual 211-LF identity.", "Exact own prior full 211 LF reused."),
    "SSG-main": ("Entire original physical conditional law, both genuine residual sources, fixed Gaussian profile and actual observation field.", "Exact own prior full 421 LF reused."),
    "SSG-review": ("Entire corresponding complete nonauthor review, including density/observer/limit scope.", "Exact own prior full 261 LF reused."),
    "original-problem": ("Read the full original question and its actual target, not only the latest research summary.", "Exact own prior full question reading reused."),
}
for old in prep:
    if old["id"] in prep_selected:
        req, current = prep_selected[old["id"]]
        add(old["id"], base / "rpf-review-preparation" / old["retained_copy"],
            "RPF-prep", old, old.get("locator", {}),
            req, current, str(prep_coverage_path),
            "Own old complete MPC nonauthor reviewer; no new vote" if old["id"] == "MPC-review" else "Old-source reader; zero new review votes")

for authority, pair in [
    ("RPF-review", [
        ("RPF-main", "rpf-review/received-rpf/root-fusion-and-parity-measurable-irm-pool-response.md",
         "Full original completed selectors, parity measurability, root fusion and same-pool coefficient contracts.",
         "Current 1–135 LF reread; exact own prior full 294 LF reused."),
        ("RPF-own-review", "rpf-review/complete-independent-review.md",
         "Entire matching complete review and its actual law, conditioning and scope requirements.",
         "Exact own earlier complete 200-LF review reused.")]),
    ("WPV-review", [
        ("WPV-main", "wpv-review/received-wpv/whole-pool-response-and-colored-fk-variance.md",
         "Full four-sign expansion, original full-field source bias, factorial moments, colored variance and bounded-selector coefficient proof.",
         "Current 1–330 LF covered by rereads; exact own prior full 393 LF reused."),
        ("WPV-own-review", "wpv-review/complete-independent-review.md",
         "Entire matching complete review and its full-field versus smaller-field, density, normalization and nonconclusion boundaries.",
         "Exact own previous complete WPV review reused.")])
]:
    for label, rel, req, current in pair:
        p = base / rel
        expected = authorities[authority]["members"][str(p)]
        add(label, p, authority, expected,
            {"kind": "exact old local frozen object", "repository_ref": None,
             "remote_reading_claim": "No new repository GET; identity uses the named prior same-actor freeze."},
            req, current, authorities[authority]["path"],
            "Own old complete nonauthor reviewer of this manuscript; current use is author source reuse, not a new review")

peer_path = base / "post-lts-peer-response-intake/source-reading-coverage.json"
for old in read(peer_path)["current_remote_source_records"]:
    if old["label"] in ["qsr-main", "qsr-review", "bco-main", "bco-review", "agents"]:
        label = old["label"]
        requirements = {
            "qsr-main": "Entire fixed-pool self-response proof, original law, permitted selectors, finite-scale and limiting scope.",
            "qsr-review": "Entire matching review and positive finite-scale versus positive limiting response distinction.",
            "bco-main": "Entire source contract; especially section 8's explicit attribution and multipoint color-count boundaries.",
            "bco-review": "Entire corresponding review and actual geometry/color-cost requirements.",
            "agents": "Root governance only; do not read AGENTS2 or Forum bodies.",
        }
        current = {"qsr-main": "Full 1–258 LF reread.",
                   "bco-main": "Current 240–328 LF reread; own prior full 328 LF reused.",
                   "qsr-review": "Own prior full 142 LF reused.",
                   "bco-review": "Own prior full 163 LF reused.",
                   "agents": "Own preceding phase full 30 LF reused."}[label]
        add(label, old["local_path"], "peer-intake", old["identity"],
            {"repository_full_name": "TheorySwampland/ising-model", "fixed_ref": old["fixed_ref"],
             "repository_path": old["repository_path"], "git_blob": old["identity"]["git_blob"]},
            requirements[label], current, str(peer_path))

assert len(records) == 30, len(records)
authority_projection = [{"id": k, "absolute_path": v["path"], "identity": v["identity"]}
                        for k, v in authorities.items()]
register = {
    "kind": "CMU author exact old-source use and same-actor reading register",
    "actor": "/root/main_frontier_audit",
    "compiled_utc": datetime.now(timezone.utc).isoformat(),
    "source_records": records, "direct_old_authorities": authority_projection,
    "current_remote_GET": 0, "current_primary_GET": 0, "new_ancestor_votes": 0,
    "deeper_ancestor_binding_sets_rechecked": False,
    "primary_boundary": "GRC's fully read repository proof and adopted axial contract used; no fresh whole ADC/DCP primary reading.",
}
pure = {
    "kind": "Pure old-source locators for independent preparation; contains no candidate formula, proof summary or predicted verdict",
    "source_objects": [{
        "id": r["id"], "absolute_path": r["absolute_path"], **r["identity"],
        "locator": r["locator"], "old_identity_authority": r["old_identity_authority"],
        "reading_requirement": r["old_contract_reading_requirement"] +
            " Reuse only the recipient's own exact complete prior reading; otherwise read the whole body. Do not inherit any other actor's reading or vote."
    } for r in records],
    "old_authority_objects": authority_projection,
    "no_candidate_formula_or_proof": True,
    "no_received_helper_execution_authorized": True,
}
for name, obj in [
    ("source-register.json", register), ("old-source-locators.json", pure),
    ("source-identity-verification.json", {
        "checked_utc": datetime.now(timezone.utc).isoformat(),
        "kind": "Actual direct identity and old-member checks only",
        "source_objects": checks, "old_authorities": authority_projection,
        "differences": 0, "whole_old_transitive_sets_checked": False,
        "source_body_semantic_reading_not_inferred_from_hash": True,
    })
]:
    (root / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"records": len(records), "old_authorities": len(authorities), "differences": 0,
                  "locator": identity(root / "old-source-locators.json")}, ensure_ascii=False))
