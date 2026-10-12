"""Self-written UTF-8 identity/document metadata; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

ROOT = Path("/workspace/scratch/028fc82c1e64")
AUTHOR = ROOT / "oct11-selected-spin-route"
HERE = AUTHOR / "next-even-variance-actual-selector"
FREEZE = HERE / "gcv-freeze.json"

def stamp():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def compare(path, expected, lower=False):
    actual = identity(path)
    for key, value in actual.items():
        expected_key = {"LF": "lf", "CR": "cr"}.get(key, key) if lower else key
        if lower and key == "final_LF":
            continue
        assert expected[expected_key] == value, (str(path), expected_key)
    return actual

def old_objects():
    evidence = json.loads((HERE / "source-identities.json").read_text())
    authorities = {}
    for row in evidence["freeze_identity_checks"]:
        p = Path(row["path"])
        compare(p, row)
        authorities[row["label"]] = (p, json.loads(p.read_text()))

    def member(label, p):
        freeze_path, manifest = authorities[label]
        rows = manifest["bound"] if label == "EIV" else manifest["bound_objects"]
        matched = []
        for row in rows:
            q = Path(row["path"])
            if not q.is_absolute():
                q = freeze_path.parent / q
            if q.resolve() == p.resolve():
                matched.append(row)
        assert len(matched) == 1, (label, str(p), "unique frozen member")
        result = compare(p, matched[0], lower=(label == "EIV"))
        return {"authority": label, "authority_freeze": str(freeze_path),
                "path": str(p), **result, "differences": []}

    direct = []
    for row in evidence["copies"] + evidence["investigated_not_new_math_premises"]:
        p = Path(row["original_path"])
        checked = member(row["authority"], p)
        compare(p, row)
        if "copy_path" in row:
            compare(HERE / row["copy_path"], row)
            assert (HERE / row["copy_path"]).read_bytes() == p.read_bytes()
        direct.append(checked)

    extras = [
        ("WPV", AUTHOR / "next-whole-pool-colored-variance/source-manifest.json"),
        ("WPV", AUTHOR / "next-whole-pool-colored-variance/source-reading-and-contributions.md"),
        ("WPV", AUTHOR / "next-whole-pool-colored-variance/execution-record.md"),
        ("BFV-acceptance", AUTHOR / "bfv-review-author-acceptance/selected-author-acceptance.md"),
        ("BFV-acceptance", AUTHOR / "bfv-review-author-acceptance/author-reading-and-execution.md"),
        ("WPV-acceptance", AUTHOR / "wpv-review-author-acceptance/selected-author-acceptance.md"),
        ("WPV-acceptance", AUTHOR / "wpv-review-author-acceptance/author-reading-and-execution.md"),
        ("WPV-acceptance", ROOT / "oct11-main-frontier-audit/wpv-review/complete-independent-review.md"),
    ]
    extra_rows = [member(label, path) for label, path in extras]
    return evidence, direct, extra_rows

def stage():
    assert not FREEZE.exists()
    for name in ("old-source-locators.json", "packet-source-verification.json"):
        assert not (HERE / name).exists(), (name, "do not overwrite")
    evidence, direct, extras = old_objects()
    wpv_manifest = json.loads((AUTHOR / "next-whole-pool-colored-variance/source-manifest.json").read_text())
    wpv_rows = {row["copied_path"]: row for row in wpv_manifest["records"]}
    source_rows = []
    for row in evidence["copies"]:
        name = row["copy_path"].split("/")[-1]
        if name in ("root-agents.md", "own-problem.md"):
            continue
        source_rows.append({
            "label": name,
            "absolute_readonly_path": row["original_path"],
            "identity": identity(Path(row["original_path"])),
            "authority_freeze": row["authority_freeze"],
            "inherited_repository_locators": wpv_rows.get(row["copy_path"], {}).get("inherited_fixed_source_locators", []),
            "reading_requirement": "Read the entire mathematical body or complete review through its actual EOF; do not inherit another reader's preparation or vote.",
        })
    for label, p in (
        ("wpv-main", AUTHOR / "next-whole-pool-colored-variance/whole-pool-response-and-colored-fk-variance.md"),
        ("wpv-review", ROOT / "oct11-main-frontier-audit/wpv-review/complete-independent-review.md"),
    ):
        source_rows.append({
            "label": label,
            "absolute_readonly_path": str(p),
            "identity": identity(p),
            "reading_requirement": "Earlier background object: reuse a personally completed reading only for this exact identity; otherwise read the complete body and review.",
        })
    locator = {
        "kind": "Pure existing-source locators for independent preparation",
        "created_utc": stamp(),
        "candidate_formulas_or_proof_summaries": False,
        "expected_candidate_verdict": None,
        "new_repository_GET": False,
        "objects": source_rows,
        "primary": {
            "authors": "Asaf Nachmias and Yuval Peres",
            "arxiv_id": "math/0610466",
            "successful_actual_URL": "https://arxiv.org/pdf/math/0610466",
            "observed_internal_identifier": "arXiv:math/0610466v2 [math.PR], 11 Jan 2007",
            "separate_displayed_date": "September 17, 2018",
            "version_history_inferred": False,
            "versioned_HTML_attempt": {"URL": "https://arxiv.org/html/math/0610466v2", "result": "DisabledError"},
            "versioned_PDF_attempt": {"URL": "https://arxiv.org/pdf/math/0610466v2", "result": "DisabledError"},
            "local_pdf_hash_or_successful_version_pinned_GET_claimed": False,
            "reading_requirement": "Read the entire returned primary body and the complete Theorem 2 proof in Section 4, including all its stated assumptions and supporting lemmas; record actual version observations and access limitations.",
            "actual_returned_scope": "14 pages, parsed lines 0-1004",
            "screenshots": "Two requests returned text placeholders, not image content; no visual reading claimed.",
        },
        "governing": [
            {"absolute_readonly_path": row["original_path"], "identity": identity(Path(row["original_path"])),
             "reading_requirement": "Read the complete governing/problem object."}
            for row in evidence["copies"] if row["copy_path"].split("/")[-1] in ("root-agents.md", "own-problem.md")
        ],
        "no_candidate_body_disclosure": True,
        "old_helpers": "Do not execute, source or import received helpers.",
    }
    report = {
        "kind": "Fresh author metadata source verification",
        "executed_utc": stamp(),
        "actor": "/root/selected_spin_route",
        "direct_member_count": len(direct) + len(extras),
        "direct_members": direct + extras,
        "source_copy_count": len(evidence["copies"]),
        "freeze_identity_count": len(evidence["freeze_identity_checks"]),
        "freeze_identities": evidence["freeze_identity_checks"],
        "differences": 0,
        "old_full_descendant_traversals": 0,
        "received_helpers_run_import_source": 0,
        "mathematical_programs": 0,
    }
    (HERE / "old-source-locators.json").write_text(json.dumps(locator, indent=2, ensure_ascii=False) + "\n")
    (HERE / "packet-source-verification.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"stage": "complete", "direct_members": report["direct_member_count"],
                      "copies": report["source_copy_count"], "freeze_ids": report["freeze_identity_count"],
                      "differences": 0, "utc": report["executed_utc"]}))

def freeze():
    assert not FREEZE.exists(), "Never change an existing freeze"
    evidence, direct, extras = old_objects()
    assert (HERE / "author-readback.md").exists()
    main = (HERE / "curie-weiss-gaussian-field-and-colored-variance-gap.md").read_text()
    tags = re.findall(r"\\tag\{GCV([0-9]+)\}", main)
    assert tags == [str(k) for k in range(1, 23)], ("document tags", tags)
    requests = re.findall(r"^([0-9]+)\. \*\*", (HERE / "complete-independent-review-request.md").read_text(), flags=re.M)
    assert requests == [str(k) for k in range(1, 11)], ("request labels", requests)
    residents = sorted(p for p in HERE.rglob("*") if p.is_file())
    bound = [{"path": str(p.relative_to(HERE)), "residency": "resident", **identity(p)} for p in residents]
    external = {row["path"] for row in direct + extras}
    external.update(row["path"] for row in evidence["freeze_identity_checks"])
    bound.extend({"path": p, "residency": "external", **identity(Path(p))} for p in sorted(external))
    manifest = {
        "candidate": "GCV-v1",
        "frozen_utc": stamp(),
        "proof_author": "/root/selected_spin_route",
        "root_role": "coordination and prospective publisher; no new GCV proof step or independent vote",
        "independent_verdict": None, "independent_votes": 0,
        "main_tags": ["GCV" + tag for tag in tags],
        "complete_review_request_groups": len(requests),
        "EIV_review_formally_offered_but_unopened_at_this_freeze": True,
        "OV_MCE_MGC_RG_bodies_unopened": True,
        "source_copies_freshly_reverified": len(evidence["copies"]),
        "direct_old_members_freshly_reverified": len(direct) + len(extras),
        "old_freeze_identities_freshly_reverified": len(evidence["freeze_identity_checks"]),
        "old_full_manifests_reverified": False,
        "bound_count": len(bound),
        "resident_bound_count": len(residents),
        "external_bound_count": len(external),
        "resident_files_including_freeze": sorted([str(p.relative_to(HERE)) for p in residents] + [FREEZE.name]),
        "bound_objects": bound,
        "original_problem": "OPEN",
        "mathematical_programs": 0, "received_helpers_run_import_source": 0,
        "remote_or_peer_writes": 0,
    }
    FREEZE.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"stage": "frozen", "freeze": identity(FREEZE),
                      "bound_count": len(bound), "resident_files": len(residents) + 1,
                      "utc": manifest["frozen_utc"]}))

def verify():
    manifest = json.loads(FREEZE.read_text())
    for row in manifest["bound_objects"]:
        p = Path(row["path"])
        if not p.is_absolute():
            p = HERE / p
        compare(p, row)
    found = sorted(str(p.relative_to(HERE)) for p in HERE.rglob("*") if p.is_file())
    assert found == manifest["resident_files_including_freeze"], "exact resident file set"
    print(json.dumps({"stage": "post-freeze read-only verification",
                      "utc": stamp(), "bound": len(manifest["bound_objects"]),
                      "resident_files": len(found), "differences": 0,
                      "freeze": identity(FREEZE)}))

if __name__ == "__main__":
    action = sys.argv[1]
    {"stage": stage, "freeze": freeze, "verify": verify}[action]()
