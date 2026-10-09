from pathlib import Path
import hashlib
import json
import shutil

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "visible-double-spin-geometry-continuation-review"

def identity(path):
    raw = path.read_bytes()
    return dict(bytes=len(raw), LF=raw.count(b"\n"), CR=raw.count(b"\r"),
                sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest())

def verify(folder, expected_sha, expected_count):
    manifest = folder / "freeze.json"
    assert identity(manifest)["sha256"] == expected_sha, str(manifest)
    record = json.loads(manifest.read_text())
    entries = record["objects"]
    assert len(entries) == expected_count - 1
    actual = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
    assert actual == sorted([entry["path"] for entry in entries] + ["freeze.json"])
    for entry in entries:
        got = identity(folder / entry["path"])
        for key in got:
            if key in entry:
                assert got[key] == entry[key], (folder, entry["path"], key)
    return dict(original=str(folder), count=len(actual), bound=len(entries), freeze=identity(manifest))

def write(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

assert not (OUT / "freeze.json").exists()
checked = []
for folder, digest, count, target in [
    ("visible-double-spin-geometry-frontier", "b689b34f756cdf5987ac7a870e9bfc06f84ed9a85dc786f00481ec443a243eee", 23, "author"),
    ("visible-double-spin-geometry-review/source-preparation", "7fdef6dd909b4568d94e70b8b8727995e3c7a5ab55faa6363f7b5c4d6ae86a6e", 15, "independent-source-preparation"),
    ("physical-spin-experiment-frontier-followup-v2", "2ba6d5bb3be61a8c374cc2438242ee85c3be14c4b0999e90dbc15370bdd666d0", 6, None),
    ("physical-spin-experiment-frontier-review-v2-continuation", "2ce4b34ba81f44a9634c3122651426613df4f8d0e8c64087bce8cd8d4a14ac1f", 13, None),
]:
    source = BASE / folder
    checked.append(verify(source, digest, count))
    if target:
        shutil.copytree(source, OUT / target)
        for path in source.rglob("*"):
            if path.is_file():
                assert path.read_bytes() == (OUT / target / path.relative_to(source)).read_bytes()

later = OUT / "later-pse-v2-binding"
later.mkdir()
for source, dest in [
    ("physical-spin-experiment-frontier-followup-v2/visible-domain-energy-and-source-biased-simulation.md", "PSE-v2.md"),
    ("physical-spin-experiment-frontier-followup-v2/freeze.json", "PSE-v2-freeze.json"),
    ("physical-spin-experiment-frontier-review-v2-continuation/review-pse-v2-scope-continuation.md", "PSE-v2-review-continuation.md"),
    ("physical-spin-experiment-frontier-review-v2-continuation/freeze.json", "PSE-v2-review-freeze.json"),
]:
    shutil.copyfile(BASE / source, later / dest)
    assert (BASE / source).read_bytes() == (later / dest).read_bytes()

cache = BASE / "visible-double-spin-geometry-review-primary-cache"
primary = {
    "external_full_returns_in_packet": False,
    "fresh_formal_review_calls": 3,
    "fresh_formal_review_queries": 0,
    "fresh_formal_review_opens": 3,
    "fresh_formal_review_finds": 1,
    "visual_images_received": 0,
    "sources": [
        dict(url="https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf",
             version="CMP121(1989)501-505", role="sole external theorem premise",
             scope="Earlier independent preparation: actual parsed0-166 read; adopted75-117; no visual reading; some OCR formulas lose glyphs.",
             cache=str(cache / "return-1.json"), identity=identity(cache / "return-1.json")),
        dict(url="https://arxiv.org/html/2306.06220v2", version="v2", role="definition/scope only",
             scope="Retained prior independent PSE reading52-152, especially79-90; no new review call."),
        dict(url="https://arxiv.org/html/2511.05748v1", version="v1 URL; no silent banner/date repair",
             role="definition/scope only", scope="Fresh actual renderer75-130; equations9/12; no figures or whole paper.",
             cache=str(cache / "review-2511.json"), identity=identity(cache / "review-2511.json")),
        dict(url="https://arxiv.org/html/2609.01362v1", version="v1", role="definition/scope only",
             scope="First open/find navigation only; second actual display340,347-550; adopted fresh391-522 representation and Ising example, not full paper/sharpness proof.",
             caches=[dict(path=str(cache / n), **identity(cache / n)) for n in ["review-2609.json", "review-2609-2.json"]]),
    ],
}
write("primary-reading.json", primary)
write("execution-and-reading.json", {
    "reviewer": "transport_review",
    "new_full_VDG_reviews": 1,
    "new_ancestor_review_votes": 0,
    "mathematics_programs": 0,
    "received_helper_executions": 0,
    "new_repository_GETs": 0,
    "repository_or_remote_mutations": 0,
    "successful_self_written_uv_metadata_runs_this_formal_review": 1,
    "failed_mathematics_runs": 0,
    "formal_review_nonmathematical_failures": [
        "A cat command also requested nonexistent analytic-self-check.md after reading the actual complete author-history note; exit1. No such source adopted or executed.",
        "First attempted review apply_patch was rejected by JavaScript parsing before the tool call or any file creation, due to unescaped literal Markdown backticks. Retried successfully."
    ],
    "formal_review_complete_candidate_LF": 92,
    "formal_review_complete_candidate_reread_LF": 92,
    "request_complete": True,
    "author_history_primary_adoption_freeze_fields_read": True,
    "independent_preparation_source_LF": dict(total=764, fresh=175, disjoint_retained=589),
    "separate_PSE_v2_continuation_reading": "Complete133LF; separate same-PSE-vote continuation; not additional VDG ancestor fresh count.",
    "source_scope": "Independent prep exactly retained; GN/WS old PSE applicable scope retained, no fresh reread; H archived identity only, not newly adopted.",
    "fresh_primary_calls_formal_review": 3,
    "independent_preparation_primary_calls": 1,
    "visual_inspection": False,
    "forum_or_AGENTS2_read": False,
})
write("evidence.json", {
    "verified_original_packets": checked,
    "exact_author_and_independent_preparation_copies": True,
    "later_PSE_v2_selected_bindings": [dict(path=p.relative_to(OUT).as_posix(), **identity(p)) for p in sorted(later.iterdir())],
    "original_author_objects_modified": False,
    "original_independent_preparation_modified": False,
    "PSE_v2_is_separate_scope_continuation_no_new_vote": True,
    "author_helper_files_archived_not_executed": True,
    "metadata_not_mathematical_test": True,
})
objects = [dict(path=p.relative_to(OUT).as_posix(), **identity(p)) for p in sorted(OUT.rglob("*")) if p.is_file()]
write("freeze.json", dict(reviewer="transport_review", verdict="PASS", mandatory_corrections=0,
    scope="Complete VDG1-8/all92LF/prose/limits/nine requests; one new independent VDG review, zero ancestor votes",
    mathematics_programs=0, received_helper_executions=0, objects=objects))
for entry in objects:
    assert identity(OUT / entry["path"]) == {key: entry[key] for key in identity(OUT / entry["path"])}
print(json.dumps({
    "files": len(objects)+1, "bound": len(objects),
    "review": identity(OUT / "review-critical-visible-domains-and-geometric-energy.md"),
    "freeze": identity(OUT / "freeze.json"),
}, ensure_ascii=False, indent=2))
