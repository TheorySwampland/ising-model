"""Author-written byte/JSON metadata only. No mathematical computation."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
LOCATOR = HERE / "old-source-locators.json"
OUTPUTS = [HERE / "source-scope.json", HERE / "source-intake-verification.json"]
if any(p.exists() for p in OUTPUTS):
    raise SystemExit("Refusing to overwrite an existing source inventory.")

def identity(path):
    p = Path(path)
    b = p.read_bytes()
    b.decode("utf-8")
    return {
        "path": str(p),
        "bytes": len(b),
        "LF": b.count(b"\n"),
        "CR": b.count(b"\r"),
        "final_LF": b.endswith(b"\n"),
        "sha256": hashlib.sha256(b).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest(),
    }

def matches(actual, expected):
    return all(actual[k] == expected[k] for k in
               ("path", "bytes", "LF", "CR", "sha256", "git_blob"))

def pointer(obj, p):
    for k in p.strip("/").split("/"):
        obj = obj[int(k)] if isinstance(obj, list) else obj[k]
    return obj

def digest_json(obj):
    return hashlib.sha256(json.dumps(
        obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    ).encode()).hexdigest()

locator_bytes = LOCATOR.read_bytes()
assert hashlib.sha256(locator_bytes).hexdigest() == "424566e0031c20a44bf71d9b09a29f43c1b016af6fe667a1c4346ff48cd095c0"
locator = json.loads(locator_bytes)
anchor_scope = Path(locator["anchors"][0]["path"])
anchor_freeze = Path(locator["anchors"][1]["path"])
old_scope = json.loads(anchor_scope.read_text())
old_freeze = json.loads(anchor_freeze.read_text())
member_map = {r["path"]: (i, r) for i, r in enumerate(old_freeze["bound_files"])}
anchors = [identity(x["path"]) for x in locator["anchors"]]
assert all(matches(a, e) for a, e in zip(anchors, locator["anchors"]))

use = {
    "p64-main": "LQP7,10-11,15: relative physical phases and separate legitimate upper enlargements; preserve original observer and complete critical construction. The new use of unbounded pre-color j is proved in this manuscript.",
    "p64-review": "Complete existing QPE review and source/role/limit boundaries; not an independent LQP vote.",
    "p64-source": "Exact prior authorship, formulation, source identities and source-use limits.",
    "p64-adoption": "Existing post-review adoption and actual peer role boundaries; no new vote.",
    "p64-report": "Prior publication and source/observer/strength/scale limits.",
    "P62 main": "LQP1,6-9,17 and critical passage: original posterior expansion before pointwise B, source-biased complete-field moments, original physical exponential budget and same-observer energy.",
    "P62 complete review": "Complete prior OPP review, including all limits and the actual peer_audit_c role; not an LQP vote.",
    "P62 frozen source": "Precise peer331 root/Lacia, peer_audit_b and peer_audit_c roles and prior source scope.",
    "P62 report and adoption": "Original publication/adoption history; preserve source-role discrepancy with old ENTRY navigation.",
    "CFK main": "Original full integer-current to q/augmentation/physical-spin probability kernel, complete hidden-mark source marginal, fixed-mark and complete-component critical construction.",
    "CFK complete review": "Previously read full CFK review and its actual scope; no inherited new review or deep execution.",
    "PPD main": "LQP20-22,29: genuine original parity-conditioned integer padding, untranslated fixed-source GM average, all-real original K2 budget and exact unselected conditioning field.",
    "PPD own review": "Own earlier complete nonauthor PPD review is preserved; it is an old source role, not independent review of this new argument.",
    "WPV main": "LQP5-6,12-14: complete augmented-component source bias, factorial budget, colored variance identities and original physical profile.",
    "WPV complete review": "Existing complete WPV review and source/critical limitations; not a new LQP vote.",
    "ACW main": "LQP12-14,26-34: explicit old cutoff; exact admitted attachment Lq/cap norm costs; directly stated OPRM/GRC/ICT/PRT original-P moment and same-record-family contracts.",
    "ACW own review": "Own earlier complete ACW review and direct source limitations; no fresh exhaustive review of every ancestor or LQP vote.",
    "SSG main": "LQP3,8,10 and critical passage: original selected physical kernel, binary Gaussian posterior, fixed unit-noise profile and complete limiting construction.",
    "SSG complete review": "Own prior complete SSG review, with its accurate historical author distinction; no current vote.",
}
current_full = {"p64-main": 274, "P62 main": 322, "ACW main": 310}
current_targeted = {
    "p64-main": [[1, 160]],
    "P62 main": [[125, 230]],
    "PPD main": [[28, 60], [150, 179]],
}
records = []
checks = []
for obj in locator["objects"]:
    label = obj["label"]
    actual = identity(obj["identity"]["path"])
    prior = pointer(old_scope, obj["anchor_pointer"])
    member_index, member = member_map[actual["path"]]
    check = {
        "label": label,
        "path": actual["path"],
        "locator_identity_equal": matches(actual, obj["identity"]),
        "own_prior_scope_identity_equal": matches(actual, prior["identity"]),
        "old_freeze_member_index": member_index,
        "old_direct_member_identity_equal": matches(actual, member),
    }
    assert all(check[k] for k in (
        "locator_identity_equal", "own_prior_scope_identity_equal",
        "old_direct_member_identity_equal"))
    assert obj["own_prior_full_reading"] is True
    records.append({
        "label": label,
        "identity": actual,
        "personal_anchor_path": str(anchor_scope),
        "personal_anchor_pointer": obj["anchor_pointer"],
        "personal_anchor_record_sha256": digest_json(prior),
        "prior_record_projection_without_identity": {
            k: val for k, val in prior.items() if k != "identity"
        },
        "own_prior_complete_reading": True,
        "current_author_full_reread": (
            [[1, current_full[label]]] if label in current_full else []
        ),
        "current_additional_targeted_read": current_targeted.get(label, []),
        "current_navigation": (
            "Additional keyword rg matched-line navigation was read; it is not counted as a second full main reading."
            if label == "PPD main" else ""
        ),
        "current_use": use[label],
        "new_LQP_independent_votes": 0,
        "direct_identity_check": check,
    })
    checks.append(check)

provenance_names = [
    "published-p64-p65-and-the-lq-prediction-interface.md",
    "execution-and-contact.md",
    "final-readback.md",
]
provenance = []
for name in provenance_names:
    actual = identity(anchor_scope.parent / name)
    index, member = member_map[actual["path"]]
    assert matches(actual, member)
    provenance.append({
        "identity": actual,
        "own_prior_reading": "Complete at the prior P64/P65 intake. This new stage reuses that actual personal history; no new continuous full reread is claimed.",
        "old_direct_member_index": index,
        "old_direct_member_identity_equal": True,
        "use": "Formation timing, bounded dedup, exact source-reading and execution boundaries; not a new mathematical premise.",
    })

now = datetime.now(timezone.utc).isoformat()
source_scope = {
    "kind": "LQP author source scope; old complete reading plus actual current rereads",
    "actor": "/root/source_response_route",
    "created_utc": now,
    "source_locator": identity(LOCATOR),
    "source_checkpoint_fixed_ref": old_freeze["fixed_main"],
    "old_source_anchors": anchors,
    "source_records": records,
    "source_record_count": len(records),
    "old_provenance_records": provenance,
    "reading_counts": {
        "direct_old_objects_personally_complete": len(records),
        "current_author_full_reread_bodies": len(current_full),
        "additional_targeted_PPD_read": current_targeted["PPD main"],
        "old_provenance_bodies_complete_at_old_stage_only": len(provenance),
    },
    "new_primary_or_GETs": 0,
    "role_rule": "This is the new author's source preparation and self-check, not independent review. Prior authors and old reviewers retain their roles. Parent root supplied the question and source coordination, no new formula or proof.",
    "dedup_and_nonuse": [
        "The prior P64/P65 intake personally read the published full mains and reviews. Its reports and selected formation projections are bounded context, not exhaustive repository novelty proof.",
        "P63/P65 and their route summaries are context only. Their unreturned embedded MP/RL/AR bodies are not adopted.",
        "OPRM/GRC/ICT/PRT/GM/SP and other deeper contracts enter only at the explicitly stated direct ACW/PPD/CFK/SSG/WPV scope unless earlier actual reading is separately identified; no ancestor reading or execution is inherited.",
        "No unhanded PGR/LTS/root OV/new MCE/MGC/RG or other new candidate is opened or adopted in this author route.",
        "Current root AGENTS instruction reading was already completed in the preceding immutable stage; AGENTS2 and Forum were not opened.",
    ],
    "contact_rule": "Own informal Hölder/source-cutoff thinking began during the preceding P64/P65 source reading and is disclosed in that old freeze. This is not claimed as zero proof thought before source preparation.",
    "execution": {
        "current_UV_metadata_runs_through_this_source_inventory": 2,
        "mathematical_programs": 0,
        "received_helper_execution_import_source": 0,
        "old_or_peer_writes": 0,
        "remote_writes": 0,
    },
}
verification = {
    "checked_utc": now,
    "actor": "/root/source_response_route",
    "self_written_metadata_only": True,
    "immutable_locator_SHA256": hashlib.sha256(locator_bytes).hexdigest(),
    "source_identity_scope_member_checks": checks,
    "source_identity_count": len(checks),
    "anchor_count": len(anchors),
    "provenance_direct_member_count": len(provenance),
    "differences": 0,
    "old_reading_scope_record_comparison": "Exact identity and canonical record digests; not a repeat of all nested older freezes.",
    "scope_notice": "The actual prior P64/P65 final-readback member is 15 LF by EOF, as its own unchanged freeze records. All current identities use actual bytes rather than conversational line-count recollection.",
    "current_metadata_UV_run": 2,
    "mathematical_programs": 0,
}
for path, body in zip(OUTPUTS, [source_scope, verification]):
    path.write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n")
assert LOCATOR.read_bytes() == locator_bytes
print(json.dumps({
    "written": [identity(p) for p in OUTPUTS],
    "direct_sources": len(records),
    "anchors": len(anchors),
    "provenance": len(provenance),
    "differences": 0,
    "locator_unchanged": True,
}, ensure_ascii=False))
