from pathlib import Path
import hashlib
import json
import difflib
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
DEST = BASE / "target-growth-review/source-preparation"
assert not (DEST / "freeze.json").exists(), "Immutable once frozen"

def identity(b):
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n")

# Independently written metadata only; no Ising observable is evaluated.
specs = [
 ("SO", "original-q-spatial-occupation-followup/gaussian-spatial-tails-of-original-query-occupation.md",
  "original-q-spatial-occupation-followup/freeze.json", "gaussian-spatial-tails-of-original-query-occupation.md", 166, "fresh complete", "8ac0493f6c0da85e5ab58a0887d407af0acb327b662cb6660bb17034c5a3a55c"),
 ("SO-review", "proper-q-spatial-tail-continuation-review/review-gaussian-spatial-tails-of-original-query-occupation.md",
  "proper-q-spatial-tail-continuation-review/freeze.json", "review-gaussian-spatial-tails-of-original-query-occupation.md", 148, "fresh complete; preparer was reviewer", "d1530a75270ca84b8347df42662ee3b66577f4caa60548fef54a3578722406f1"),
 ("OQ", "core-tail-followup/original-query-occupation-and-polynomial-core-cost.md",
  "core-tail-followup/freeze.json", "original-query-occupation-and-polynomial-core-cost.md", 192, "fresh complete; preparer was author", "9635c93c3c9b855ee8ef9eb42ad56d8fd0046ffec8933602226b1cce67744d6e"),
 ("OQ-review", "original-q-occupation-continuation-review/review-original-query-occupation-and-polynomial-core-cost.md",
  "original-q-occupation-continuation-review/freeze.json", "review-original-query-occupation-and-polynomial-core-cost.md", 165, "fresh complete", "a190b1dfb4bcb4c0cf1f3733f400d9a9667a66a8417b8d4d6dc1b528fe0b4e5c"),
 ("FF", "finite-fault-correlation-followup/relative-finite-fault-correlations-and-core-kl.md",
  "finite-fault-correlation-followup/freeze.json", "relative-finite-fault-correlations-and-core-kl.md", 230, "fresh complete; preparer was author", "8d548b5e6bb0aa969b2471f4d0aff567e3184197d9783e3879e9a1c41f93bd18"),
 ("FF-review", "finite-fault-correlation-continuation-review/review-relative-finite-fault-correlations-and-core-kl.md",
  "finite-fault-correlation-continuation-review/freeze.json", "review-relative-finite-fault-correlations-and-core-kl.md", 145, "fresh complete", "df31d9a593d71181a7382e8f911686ce984b014a642d6f38d897e6d14267033c"),
 ("GI", "finite-fault-correlation-followup/sources/GI.md",
  "finite-fault-correlation-followup/freeze.json", "sources/GI.md", 303, "fresh complete", "4f08f8279f0ff05c446938100d8e76bb2c983dea4b176ccaebc4435939086fb0"),
 ("GI-review", "finite-fault-correlation-followup/sources/GI-review.md",
  "finite-fault-correlation-followup/freeze.json", "sources/GI-review.md", 132, "fresh complete; combined GI/TP review; TP main not fresh", "feebb5814704a96bb9f1ad4d1930e2cd41650b37d225e18ef5c2e8f1ae7be3dc"),
 ("RM-v2", "proper-q-root-moment-followup-v2/proper-q-root-mass-second-moment.md",
  "proper-q-root-moment-followup-v2/freeze.json", "proper-q-root-mass-second-moment.md", 267, "fresh complete", "152a10a98c0687b4d6c574cc85c0c031ebe3b23e2df31206dd8c6a5977007b92"),
 ("RM-review", "proper-q-root-moment-continuation-review/review-proper-q-root-mass-second-moment.md",
  "proper-q-root-moment-continuation-review/freeze.json", "review-proper-q-root-mass-second-moment.md", 126, "fresh complete; final v2 PASS0 with one resolved attribution correction", "ab3632aea9930ee06e36fe0acf2be6696e03246937e3e5193c5e9c5cbaed60ce"),
 ("CP", "history-compensator-partition-followup/target-core-partition-and-reciprocal-history.md",
  "history-compensator-partition-followup/freeze.json", "target-core-partition-and-reciprocal-history.md", 271, "retained prior complete; locator disambiguation only here", None),
 ("CP-review", "history-compensator-partition-review/review-target-core-partition-and-reciprocal-history.md",
  "history-compensator-partition-review/freeze.json", "review-target-core-partition-and-reciprocal-history.md", 182, "retained prior complete; no fresh read here", None),
]
records, freeze_sources, verified_originals = [], {}, {}
for label, source, freeze, entry, lf, scope, expected in specs:
    data = (BASE/source).read_bytes()
    meta = identity(data)
    assert meta["LF"] == lf, (label, meta)
    if expected:
        assert meta["sha256"] == expected, (label, meta)
    fb = (BASE/freeze).read_bytes()
    fj = json.loads(fb)
    matches = [v for v in fj.get("objects", fj.get("files", [])) if v["path"] == entry]
    assert len(matches) == 1, (label, entry)
    for key in ("bytes", "sha256", "git_blob"):
        bound_value = matches[0].get(key, matches[0].get("blob") if key == "git_blob" else None)
        assert meta[key] == bound_value, (label, key)
    out = DEST/"sources"/(label+".md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    verified_originals[source] = meta
    freeze_sources[freeze] = fb
    records.append(dict(label=label, local_original=str(BASE/source),
                        packet_path=str(out.relative_to(DEST)), reading_scope=scope,
                        source_freeze=str(BASE/freeze), selected_freeze_entry=entry, **meta))

v1_path = "proper-q-root-moment-followup/proper-q-root-mass-second-moment.md"
v1 = (BASE/v1_path).read_bytes()
v2 = (DEST/"sources/RM-v2.md").read_bytes()
diff_path = BASE/"proper-q-root-moment-followup-v2/v1-to-v2.diff"
actual_diff = "".join(difflib.unified_diff(
    v1.decode().splitlines(keepends=True), v2.decode().splitlines(keepends=True),
    fromfile="RM-v1/proper-q-root-mass-second-moment.md",
    tofile="RM-v2/proper-q-root-mass-second-moment.md")).encode()
assert actual_diff == diff_path.read_bytes()
correction = json.loads((BASE/"proper-q-root-moment-followup-v2/correction.json").read_bytes())
assert identity(v1) == correction["old_main"]
assert identity(v2) == correction["new_main"]
(DEST/"sources/RM-v1-identity-and-diff-only.md").write_bytes(v1)
verified_originals[v1_path] = identity(v1)
for name in ("correction.json", "v1-to-v2.diff"):
    src = BASE/"proper-q-root-moment-followup-v2"/name
    out = DEST/"bindings"/("RM-"+name)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(src.read_bytes())
freeze_sources["proper-q-root-moment-followup/freeze.json"] = (BASE/"proper-q-root-moment-followup/freeze.json").read_bytes()
binding_records = []
for src, data in freeze_sources.items():
    name = src.replace("/", "__")
    out = DEST/"bindings"/name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    binding_records.append(dict(local_original=str(BASE/src), packet_path=str(out.relative_to(DEST)), **identity(data)))

# Preserve exact old source provenance for GI's fixed publication identity.
old_ff_ledger = json.loads((BASE/"finite-fault-correlation-followup/sources-and-scope.json").read_bytes())
gi_provenance = dict(
    remote_ref=old_ff_ledger["remote_ref"], remote_true_tree=old_ff_ledger["remote_true_tree"],
    source_records=[x for x in old_ff_ledger["source_records"] if x["label"] in ("GI", "GI-review")],
    reading_scope_note="Retained provenance only; its old author reading labels are not this preparation's reading labels.",
    new_remote_GETs=0)
write_json(DEST/"bindings/GI-old-fixed-provenance.json", gi_provenance)
write_json(DEST/"source-identities-and-reading.json", dict(
    schema="target-growth-independent-source-identities",
    fresh_complete_source_LF=sum(x["LF"] for x in records if x["reading_scope"].startswith("fresh")),
    retained_complete_source_LF=453,
    records=records,
    v1_identity_only=dict(local_original=str(BASE/v1_path), **identity(v1)),
    original_freezes=binding_records,
    selected_binding_only=True,
    all_ancestor_files_recursively_revalidated=False,
    candidate_read=False))
write_json(DEST/"execution-and-role-ledger.json", dict(
    preparer="/root/transport_review",
    role="independent old-source preparation only",
    prior_roles=["OQ/FF/KR/RH/AH author", "SO complete reviewer"],
    candidate_main_read=False, candidate_formula_received=False,
    candidate_proof_contribution=False,
    root_navigation_correction="Exact target-core-partition-and-reciprocal-history title is CP; intended GI is P32 ns-covariance-guarded-information-bound. Root confirmed message mislabel.",
    mathematical_programs=0, received_helpers_executed=0,
    new_review_votes=0, remote_MUTATIONS=0, new_remote_repository_GETs=0,
    web_tool_calls=3,
    web_commands=["initial open official arXiv", "open40", "find Theorem1.4", "find (1.7)", "open45", "click internal Simon ref"],
    metadata_successful_invocations=2, metadata_failed_invocations=1,
    metadata_history=[
        "First assemble invocation failed on CP freeze's files key rather than objects; no freeze generated and no old object changed.",
        "Independent inline uv Python schema-only inspection succeeded; no mathematical quantities evaluated.",
        "Second assemble invocation handles original files/blob schema explicitly and seals this packet."
    ],
    command="uv run --no-project python target-growth-review/source-preparation/assemble-preparation.py",
    exact_RM_diff_verified=True, old_files_modified=False))

# Verify every used old original still has the same bytes immediately before sealing.
for rel, meta in verified_originals.items():
    assert identity((BASE/rel).read_bytes()) == meta, rel
for rel, b in freeze_sources.items():
    assert (BASE/rel).read_bytes() == b, rel
for p in DEST.rglob("*"):
    if p.is_file() and p.suffix in (".md", ".json", ".py"):
        data=p.read_bytes()
        assert b"\r" not in data and b"\x08" not in data, p
objects = [dict(path=str(p.relative_to(DEST)), **identity(p.read_bytes()))
           for p in sorted(DEST.rglob("*")) if p.is_file() and p.name != "freeze.json"]
main_name = "source-preparation.md"
freeze = dict(schema="target-growth-independent-source-preparation-freeze-v1",
              created_utc=datetime.now(timezone.utc).isoformat(),
              unit="Ising 3.3.3", preparer="/root/transport_review",
              status="SOURCE_PREPARATION_ONLY_NO_CANDIDATE_VERDICT",
              main=dict(path=main_name, **identity((DEST/main_name).read_bytes())),
              fresh_complete_source_LF=1874, retained_complete_source_LF=453,
              candidate_read=False, new_review_votes=0, mathematical_programs=0,
              received_helpers_executed=0, bound_count=len(objects),
              packet_count=len(objects)+1, objects=objects)
write_json(DEST/"freeze.json", freeze)
print(json.dumps(dict(directory=str(DEST), main=freeze["main"],
    freeze=identity((DEST/"freeze.json").read_bytes()),
    packet_count=len(objects)+1, bound_count=len(objects)), ensure_ascii=False, indent=2))
