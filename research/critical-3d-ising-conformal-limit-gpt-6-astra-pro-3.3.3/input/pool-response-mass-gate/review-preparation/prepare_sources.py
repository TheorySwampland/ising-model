"""Own metadata only: verify old freezes, copy a named old-source subset, record reading scope.

This program performs no mathematical computation and imports no received helper.
All writes are confined to this new preparation directory. Old objects remain read-only.
"""
from pathlib import Path
import collections
import datetime
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route")
DEST = BASE / "mgc-review-preparation"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }

def put_json(path, body):
    assert not path.exists(), str(path)
    path.write_text(json.dumps(body, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

checks = [
    ("MCE own complete review", BASE / "mce-review/review-freeze.json", 63,
     "8ae2245503578a83cae17af0d1c8b7455edfea45b36b23517b0a70d6ec962259"),
    ("PPD own complete review", BASE / "ppd-review/review-freeze.json", 74,
     "f319eb7c27e230637e725b731011b8f632e4814703a25fa85f5513246c2598fd"),
    ("PPD own independent old-source preparation", BASE / "ppd-review-preparation/preparation-freeze.json", 159,
     "68f1609cf1d1964e1a7b4e7977ba817bd6481db60bf7e4aa22c6bfd03a363bd0"),
]
verified = []
for label, path, count, expected_sha in checks:
    meta = ident(path)
    assert meta["sha256"] == expected_sha, label
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data["bound_files"]
    assert len(rows) == count, (label, len(rows), count)
    for row in rows:
        target = Path(row["path"])
        if not target.is_absolute():
            target = path.parent / target
        assert target.resolve().is_relative_to(BASE), str(target)
        actual = ident(target)
        assert all(actual[k] == row[k] for k in KEYS), (label, str(target), actual, row)
    verified.append({"name": label, "original_manifest": str(path), **meta,
                     "bound_files_checked": count, "differences": 0})

old_ppd_sources = json.loads((BASE / "ppd-review/received/ppd-source-manifest.json").read_text(encoding="utf-8"))
locator_by_copy = {x["copied_path"]: x for x in old_ppd_sources["sources"]}
items = []

def add(destination, relative_origin, earlier, current=None, role=None):
    items.append((destination, relative_origin, earlier, current or [], role))

for label, directory, main, roles, request, execution, author_freeze in [
    ("mce", "mce-review", "current-certificate-exponential-tail-and-density-cost.md",
     "source-reading-and-contributions.md", "complete-independent-review-request.md",
     "execution-and-contact.md", "candidate-freeze.json"),
    ("ppd", "ppd-review", "genuine-padding-pool-mass-and-response-certificate-decay.md",
     "ppd-source-reading-and-contributions.md", "ppd-complete-independent-review-request.md",
     "contact-and-execution.md", "ppd-freeze.json"),
]:
    prior = f"Same reader's earlier complete {label.upper()} exact-object nonauthor review; main, all proofs/formulas, full request and role records personally read. This preparation adds no review vote."
    author = "/root sole MCE new-proof author" if label == "mce" else "/root/selected_spin_route sole PPD new-proof author; root coordinator only"
    add(f"sources/{label}-main.md", f"{directory}/received/{main}", prior,
        [[1, 140], [141, 220], [221, 307]] if label == "mce" else [], author)
    add(f"sources/{label}-roles.md", f"{directory}/received/{roles}", prior,
        [[1, 44]] if label == "mce" else [[1, 46]], author)
    add(f"sources/{label}-request.md", f"{directory}/received/{request}", prior, role=author)
    add(f"sources/{label}-review.md", f"{directory}/complete-independent-review.md", prior,
        role="This reader's existing single scoped nonauthor review, not a new vote on MGC.")
    add(f"sources/{label}-review-source-scope.md", f"{directory}/source-reading-and-scope.md", prior,
        [[1, 86]] if label == "mce" else [])
    add(f"sources/{label}-review-execution.md", f"{directory}/{execution}", prior)
    add(f"sources/{label}-review-final-readback.md", f"{directory}/final-readback.md", prior)
    add(f"provenance/{label}-author-freeze.json", f"{directory}/received/{author_freeze}",
        "Exact historical author manifest previously received/read by this reader; original nested paths and pending stage are preserved.")
    add(f"provenance/{label}-review-freeze.json", f"{directory}/review-freeze.json",
        "Exact historical own review manifest; its original entire binding list is freshly rehashed here, not a new semantic read of all old bodies.",
        [[1, 135]] if label == "mce" else [[1, 90], [93, 140]])

for name in [
    "mpc-main.md", "mpc-review.md", "mpc-roles.md",
    "ssg-main.md", "ssg-review.md", "ssg-roles.md",
    "cms-main.md", "cms-review.md", "SP.md", "SP-review.md",
    "gm-main.md", "gm-review.md", "cfk-main.md", "cfk-review.md",
    "npf-main.md", "npf-review.md", "sg-main.md", "sg-review.md",
    "lh-main.md", "lh-review.md", "root-agents.md", "own-problem.md",
]:
    earlier = "Same reader's prior complete body reading at the immutable PPD/MCE/SSG/CMS preparation or review stage; fresh byte identity only unless current ranges are stated."
    if name.startswith("mpc"):
        earlier = "Same reader personally fully read MPC main390, roles55 and complete main_frontier_audit review298 (with full relevant coverage/source/execution) in MCE preparation; reused in PPD. No MPC vote by this reader."
    if name.startswith("ssg"):
        earlier = "Same reader's complete SSG nonauthor review and subsequent old-source preparations; selected_spin_route remains sole SSG proof author, root coordination is not proof authorship."
    if name.startswith("cms"):
        earlier = "Same reader's complete CMS nonauthor review; root and selected_spin_route have separately disclosed CMS proof contributions, not retroactive SSG authorship."
    if name in ("SP.md", "SP-review.md", "gm-main.md", "gm-review.md", "npf-main.md", "npf-review.md"):
        earlier = "Same reader's complete old source and complete review reading, with complete PPD-preparation/review rereading as recorded in those immutable personal records."
    current = {"mpc-roles.md": [[1, 55]], "root-agents.md": [[1, 30]], "own-problem.md": [[1, 18]]}.get(name, [])
    add(f"sources/{name}", f"ppd-review/received/sources/{name}", earlier, current)

for name in ("qac-main.md", "qac-review.md"):
    add(f"sources/{name}", f"mce-review/received/sources/{name}",
        "Same reader's complete QAC main170 and actual complete review225 in TPG source intake and MCE preparation; no QAC vote by this reader. Only scalar nonnegative-source moment contract retained.")
add("provenance/ppd-preparation-freeze.json", "ppd-review-preparation/preparation-freeze.json",
    "Prior personal independent preparation; fresh rehash of all159 original bindings, not a new whole-body reread.")
add("provenance/ppd-source-manifest.json", "ppd-review/received/ppd-source-manifest.json",
    "Old PPD author source locator metadata; whole earlier read in this reader's PPD review. Author reading statements are not adopted as this reader's reading.",
    [[1, 70]])

records = []
for destination, relative_origin, earlier, ranges, role in items:
    source = BASE / relative_origin
    target = DEST / destination
    assert source.resolve().is_relative_to(BASE), str(source)
    assert not target.exists(), str(target)
    raw = source.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    meta = ident(target)
    assert meta == ident(source), str(source)
    ranges_full = bool(ranges) and ranges[0][0] == 1 and ranges[-1][1] == meta["LF"] and all(ranges[i][1] + 1 == ranges[i+1][0] for i in range(len(ranges)-1))
    is_manifest = destination.startswith("provenance/")
    category = "current_complete_semantic_reread" if ranges_full and not is_manifest else (
        "manifest_identity_reference" if is_manifest else "prior_own_complete_reused_exact_bytes")
    locator = locator_by_copy.get("sources/" + Path(relative_origin).name, {})
    if not relative_origin.startswith("ppd-review/received/sources/"):
        locator = {}
    records.append({
        "retained_path": destination, "original_readonly_path": str(source), **meta,
        "reading_category": category, "actual_current_displayed_LF_ranges": ranges,
        "earlier_same_reader_scope": earlier, "role_note": role,
        "fixed_repository_locator": {k: locator[k] for k in (
            "repository_path", "repository_ref", "original_fixed_url"
        ) if k in locator},
        "locator_rule": "Fixed identity reused from previously independently matched old source; no new GET. Nested old metadata is preserved history, not new candidate contact.",
        "received_helper_executed_or_imported": False,
    })

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt = {
    "phase": "Independent MGC old-source preparation only",
    "reader": "/root/source_response_route", "recorded_utc": now,
    "initial_phase_clock_utc": "2026-10-12 03:47:47 UTC",
    "directory_absence_checked_before_creation": True,
    "old_freeze_reverification": verified, "total_old_bindings_rechecked": sum(x["bound_files_checked"] for x in verified),
    "differences": 0, "source_copies": len(records),
    "own_uv_metadata_invocations_so_far": 1, "mathematical_programs": False,
    "received_helper_execution_or_import": False, "new_primary_or_remote_GETs": 0,
    "remote_writes": 0, "old_objects_modified": False,
    "new_MGC_body_formula_roles_request_contact": False,
    "root_mass_gate_or_selected_LPO_RPF_IRM_J_opened": False,
}
scope = {
    "kind": "Independent old-source preparation before formal MGC candidate delivery",
    "reader": "/root/source_response_route", "recorded_utc": now,
    "source_subset_only": True, "retained_file_count": len(records),
    "distinct_byte_object_count": len({x["sha256"] for x in records}),
    "reading_categories": dict(collections.Counter(x["reading_category"] for x in records)),
    "records": records,
    "scope_rules": [
        "All reused semantic reading belongs to this same live reader at recorded earlier stages; no inherited actor identity or new ancestor vote.",
        "MCE main307 current full reread is1–140,141–220,221–307; the initial clipped141–307 attempt is not counted.",
        "PPD whole main296 and report197 were personally reviewed immediately before this phase; current reuse is not a fresh whole reread.",
        "PPD review PASS with0 mandatory/blocker/repair and nonblocking N1 was delivered. Root now receiving; no author acceptance or later publication is claimed here.",
        "PPD formation-time FCC pending and MCE formation-time MPC pending statements remain historical; later actual source review uptake is separate.",
        "No new MGC candidate body/formula/role/request or root mass-gate, selected LPO/RPF/IRM-J draft has been opened.",
        "No new mathematical deduction, repair, novelty claim, review verdict or vote on MGC is made by this preparation.",
        "No new primary full-text or GET. Prior Newman/DCP/DSS exact limited direct reading does not become a full-paper or theorem-proof reading.",
        "SWQ/SCPP/RP direct-source unread scope stays as frozen in earlier preparation; titles and others' complete readings are not personal source adoption.",
    ],
    "original_problem": "OPEN",
}
put_json(DEST / "intake-and-integrity.json", receipt)
put_json(DEST / "source-scope.json", scope)
print(json.dumps({"recorded_utc": now, "old_binding_counts": [x["bound_files_checked"] for x in verified],
                  "differences": 0, "retained": len(records), "reading_categories": scope["reading_categories"],
                  "source_scope_identity": ident(DEST / "source-scope.json")}, ensure_ascii=False))
