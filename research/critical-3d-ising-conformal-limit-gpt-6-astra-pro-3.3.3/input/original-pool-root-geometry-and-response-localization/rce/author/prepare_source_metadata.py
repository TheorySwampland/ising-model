from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
OUT = ROOT / "post-cmu-positive-pool-response-route"
assert (OUT / "opening-contact.json").is_file()
assert not (OUT / "candidate-freeze.json").exists()
CMU_LOC = ROOT / "post-qsr-original-pool-response-route/old-source-locators.json"
PEER_COV = ROOT / "post-lts-peer-response-intake/source-reading-coverage.json"
PREP_COV = ROOT / "rpf-review-preparation/source-reading-coverage.json"

def identity(path):
    body = path.read_bytes()
    body.decode("utf-8")
    return {
        "bytes": len(body), "LF": body.count(b"\n"), "CR": body.count(b"\r"),
        "final_LF": body.endswith(b"\n"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest(),
    }

def walk(value, location="$"):
    if isinstance(value, dict):
        yield location, value
        for key, child in value.items():
            yield from walk(child, location + "." + key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, location + "[" + str(index) + "]")

def member(authority, target, actual):
    data = json.loads(authority.read_text())
    matches = []
    for location, record in walk(data):
        if not any(term in location.lower() for term in ("bound", "binding")):
            continue
        for key in ("path", "absolute_path", "relative_path", "file"):
            value = record.get(key)
            if not isinstance(value, str):
                continue
            candidate = Path(value)
            if not candidate.is_absolute():
                candidate = authority.parent / candidate
            if candidate.resolve() != target.resolve():
                continue
            expected = record.get("identity", record)
            if not isinstance(expected, dict) or "sha256" not in expected:
                continue
            differences = {k: [expected[k], actual[k]] for k in actual if k in expected and expected[k] != actual[k]}
            if differences:
                raise RuntimeError({"authority": str(authority), "path": str(target), "differences": differences})
            matches.append(location)
    if not matches:
        raise RuntimeError({"no_explicit_bound_member": str(target), "authority": str(authority)})
    return matches

anchor_specs = {
    "peer-intake": ("post-lts-peer-response-intake/intake-freeze.json", "a54dcfee6a4690bd238cc7a990c306c06d64e20f487c7b5f108746e1f2a9a042"),
    "RPF-preparation": ("rpf-review-preparation/freeze.json", "edaa10f4b23540192a1d6827608b1ae543a0442c735762e48fcb0b8ea6ddf32c"),
    "RPF-review": ("rpf-review/review-freeze.json", "787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32"),
    "WPV-review": ("wpv-review/review-freeze.json", "8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d"),
    "PCR-review": ("pcr-review/review-freeze.json", "c4c6452b1ce5f565124fcebef498855b29536934c94db4097b99a6554bdf69b8"),
}
old_locator = json.loads(CMU_LOC.read_text())
old_records = {record["id"]: record for record in old_locator["source_objects"]}
peer_records = {record["label"]: record for record in json.loads(PEER_COV.read_text())["current_remote_source_records"]}

specs = [
    ("agents", "governance", "Entire repository exploration instructions.", "a2a5d8; 5e9570", "full current reread"),
    ("original-problem", "governance", "Entire original problem and exact target, rather than a surrogate task.", "a2a5d8", "full current reread"),
    ("IRM-main", "direct", "Full original law, fixed corridor, retained selectors, limits and hypothesis boundaries.", "8ad0a3", "full current reread"),
    ("IRM-review", "review", "Entire matching IRM review, including actual conditional hypotheses and original source limits.", "Own exact previous complete source reading; RPF preparation.", "same-actor full reading reused"),
    ("RPF-main", "direct", "Entire actual parity/fusion, original selectors, real completion and kernel contracts.", "aeec5d", "full current reread"),
    ("RPF-own-review", "review", "Entire matching review and all scope restrictions.", "Own immutable complete RPF review authored and fully read.", "same-actor full reading reused"),
    ("WPV-main", "direct", "Entire four-sign formula, full-field moments, source bias, original coefficient and all limits.", "ec606c:1-215; e0789e:216-393; targeted 347ddd:61-250", "full current reread"),
    ("WPV-own-review", "review", "Entire matching review, source roles and all sign, measure and scope boundaries.", "Own immutable complete WPV review authored and fully read.", "same-actor full reading reused"),
    ("bcr-main", "direct", "Entire full-root count disintegration, true exterior joint kernel, completed pool geometry and original-scale contracts.", "cfd638:1-69; c470d4:70-240; 189446:241-365; targeted fea2da and 4f4654", "full current reread"),
    ("bcr-review", "review", "Entire exact matching BCR review and its original-law, critical passage and role boundaries.", "c64354", "full current reread"),
    ("rpc-main", "direct", "Entire actual internal parity reference law, connected conditional weighting, support, fees and exterior integral.", "0bb32d:1-190; 8eaead:191-298; targeted 6241ce:121-298", "full current reread"),
    ("rpc-review", "review", "Entire matching RPC review, including all conditional normalizers, cost and scale-family restrictions.", "b67777", "full current reread"),
    ("bco-main", "direct", "Entire original exterior joint color law, conditional odds, graph cut budget and response scope.", "7566d5:1-206; 261ff3:207-307; 8d1cd1:308-328", "full current reread"),
    ("bco-review", "review", "Entire corresponding review and all coefficient, cut, source and infinite-volume limits.", "e59e88", "full current reread"),
    ("qsr-main", "overlap context", "Entire actual finite-scale root self-response and its original support, mass and normalization conditions.", "09ab23", "full current reread"),
    ("qsr-review", "review", "Entire matching review, especially finite-scale positivity and scale-family nonconclusions.", "41fe9e", "full current reread"),
    ("PCR-main", "direct", "Entire original-law mixed positivity, collision decomposition, parity comparison, denominator and critical limits.", "8a004e:1-175 with 319-token display clip; f6b482:55-100 recovery; 1f0998:176-310; ebb745:1-104 reread", "full current reread with recorded recovery"),
    ("PCR-own-review", "review", "Entire matching full PCR review, all collision/condition/normalizer and role boundaries.", "Own immutable complete PCR review authored and fully read.", "same-actor full reading reused"),
    ("CFK-main", "source contract", "Entire current-to-colored-graph-to-spin kernel and complete-component critical/free-source construction.", "Own exact complete source reading in earlier preparations and reviews; RPF preparation preserves it.", "same-actor full reading reused"),
    ("CFK-review", "review", "Entire exact matching CFK review, actual length 211 LF, with all joint-kernel and critical limits.", "Own exact earlier full 211-LF reading; no inherited reviewer's primary reading.", "same-actor full reading reused"),
    ("SSG-main", "source contract", "Entire original physical kernel, source/profile normalization and observation contracts.", "Own complete 421-LF main reading before QAC/ACM and subsequent source reuse.", "same-actor full reading reused"),
    ("SSG-review", "review", "Entire matching 261-LF SSG independent review and all scope boundaries.", "Own complete formal 261-LF intake during QAC/ACM stage; later exact reuse.", "same-actor full reading reused"),
    ("GM-main", "source contract", "Full old manuscript and its original homogeneous Gaussian convolution contract; do not transfer its separate IIC/product conclusions to another law.", "82bdf2", "full current reread"),
    ("GM-review", "review", "Entire matching review and actual original-Gaussian versus IIC and deleted-domain limits.", "Own previous complete 114-LF reading, preserved in RPF preparation.", "same-actor full reading reused"),
    ("SP-main", "source contract", "Entire ordinary completion, parity record, positive core and real pool geometry contracts.", "Own previous full 278-LF reading, preserved in RPF preparation.", "same-actor full reading reused"),
    ("SP-review", "review", "Entire exact matching review and record/integer/critical passage boundaries.", "Own previous full 239-LF reading, preserved in RPF preparation.", "same-actor full reading reused"),
]

def object_record(label):
    if label in old_records:
        old = old_records[label]
        return Path(old["absolute_path"]), Path(old["old_identity_authority"]), old.get("locator", {"kind": "Exact immutable local source member"}), old
    if label in peer_records:
        old = peer_records[label]
        locator = {"repository_full_name": "TheorySwampland/ising-model", "fixed_ref": old["fixed_ref"],
                   "repository_path": old["repository_path"], "git_blob": old["identity"]["git_blob"]}
        return Path(old["local_path"]), ROOT / anchor_specs["peer-intake"][0], locator, old["identity"]
    if label in ("PCR-main", "PCR-own-review"):
        path = ROOT / ("pcr-review/received-candidate/original-unit-pool-collisions-and-two-surviving-responses.md" if label == "PCR-main" else "pcr-review/complete-independent-review.md")
        authority = ROOT / anchor_specs["PCR-review"][0]
        return path, authority, {"kind": "Exact immutable local member", "authority": str(authority), "current_remote_GET": 0}, None
    if label in ("GM-main", "GM-review", "SP-main", "SP-review"):
        path = ROOT / "rpf-review-preparation/sources" / (label + ".md")
        authority = ROOT / anchor_specs["RPF-preparation"][0]
        return path, authority, {"kind": "Exact immutable local member", "authority": str(authority), "current_remote_GET": 0}, None
    raise RuntimeError(label)

now = datetime.now(timezone.utc).isoformat()
anchors = []
for label, (relative, expected_sha) in anchor_specs.items():
    path = ROOT / relative
    got = identity(path)
    assert got["sha256"] == expected_sha, (label, got["sha256"], expected_sha)
    anchors.append({"id": label, "absolute_path": str(path), **got, "verification": "Exact previously recorded anchor identity; deep descendant set not replayed."})
assert identity(CMU_LOC)["sha256"] == "23f6eb123634ed8f8f61afdf892513e1a7a058cf36b857697cb39b6903648996"

records, locators, joins = [], [], []
for label, role, scope, reads, mode in specs:
    path, authority, locator, expected = object_record(label)
    got = identity(path)
    if expected:
        assert all(got[k] == expected[k] for k in got if k in expected), label
    matches = member(authority, path, got)
    joins.append({"id": label, "path": str(path), "authority": str(authority), "explicit_member_locations": matches, "differences": 0})
    locators.append({"id": label, "absolute_path": str(path), **got, "locator": locator,
                     "old_identity_authority": str(authority),
                     "reading_requirement": scope + " Reuse only the recipient's own exact complete reading; otherwise read the full body. No other actor's reading or vote is inherited."})
    records.append({"id": label, "absolute_path": str(path), "identity": got, "role": role, "actual_reading_mode": mode,
                    "actual_reading_evidence": reads, "full_body_scope": "All " + str(got["LF"]) + " LF; no unread remainder.",
                    "adopted_scope_or_boundary": scope, "old_identity_authority": str(authority), "locator": locator,
                    "current_remote_GET": 0, "new_review_votes": 0, "other_actor_reading_inherited": False})

provenance_inputs = []
for path, authority in ((PEER_COV, ROOT / anchor_specs["peer-intake"][0]), (PREP_COV, ROOT / anchor_specs["RPF-preparation"][0])):
    got = identity(path)
    provenance_inputs.append({"path": str(path), "identity": got, "authority": str(authority),
                              "selected_member_locations": member(authority, path, got),
                              "scope": "Own old evidence, structurally consulted; not claimed as a fresh full semantic JSON reread."})

context_path = ROOT / "next-actual-geometry-variance-gap/local-thermal-scores-and-the-original-colored-variance-gap.md"
context = {"title": "Additional actual contact, excluded from proof premises", "compiled_utc": now,
           "objects": [{"id": "LTS-own-main", "path": str(context_path), "identity": identity(context_path),
                        "actual_reading": "Full current reread in eb58da; previously own sole-authored and frozen manuscript.",
                        "scope": "Contextual deduplication only; thermal-score/coin-noise results are not RCE premises.", "new_review_votes": 0}],
           "CMU": "Previously sole-authored and frozen; current opening verified its freeze identity. No CMU mathematical premise adopted.",
           "unhanded_current_manuscripts_read": [], "indirect_mentions": "Old published sources mention other work; that is text contact, not manuscript access."}

outputs = {
    "old-source-locators.json": {"kind": "Pure old-source locators for independent preparation; no new candidate formula, proof summary or predicted verdict",
                                 "source_objects": locators, "old_identity_anchors": anchors},
    "source-reading-register.json": {"kind": "RCE actual source reading, scope and same-actor reuse", "actor": "/root/main_frontier_audit",
                                      "compiled_utc": now, "source_records": records, "own_prior_evidence": provenance_inputs,
                                      "current_remote_GET": 0, "new_review_votes": 0, "deep_ancestor_checks_inherited": False},
    "source-identity-verification.json": {"verified_utc": now, "source_count": len(records), "anchor_count": len(anchors),
                                          "source_joins": joins, "anchors": anchors, "own_provenance_inputs": provenance_inputs,
                                          "input_locator": {"path": str(CMU_LOC), "identity": identity(CMU_LOC), "scope": "Metadata locator reuse only; no CMU proof adopted."},
                                          "differences": 0, "deep_descendant_sets_replayed": False},
    "additional-context.json": context,
}
for name in outputs:
    assert not (OUT / name).exists(), name
for name, content in outputs.items():
    (OUT / name).write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"written_utc": now, "sources": len(records), "anchors": len(anchors), "differences": 0,
                  "outputs": {name: identity(OUT / name) for name in outputs}}, ensure_ascii=False, indent=2))
