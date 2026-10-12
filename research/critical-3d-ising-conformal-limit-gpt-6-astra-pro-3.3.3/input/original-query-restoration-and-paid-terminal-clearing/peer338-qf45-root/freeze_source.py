"""Root-owned QF45 exact-source metadata and freeze; no mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

D = Path("/workspace/scratch/028fc82c1e64/oct12-peer338-qf45-root-source-reception")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

sources = json.loads((D / "remote-sources.json").read_bytes())
checks = []
for row in sources["files"]:
    got = ident(D / row["path"])
    expected = dict(bytes=row["expected_bytes"], LF=row["expected_LF"],
                    CR=0, final_LF=True, git_blob=row["returned_git_blob"])
    if row["expected_sha256"] is not None:
        expected["sha256"] = row["expected_sha256"]
    assert all(got[k] == v for k, v in expected.items()), row["path"]
    checks.append(dict(path=row["path"], identity=got, differences=0))
expected_files = {"source-main.md", "source-review.md",
                  "source-formation-and-author-reception.md", "remote-sources.json",
                  "root-reception.md", "freeze_source.py"}
actual = {p.name for p in D.iterdir() if p.is_file()}
assert actual == expected_files
assert all(p.is_file() and not p.is_symlink() for p in D.iterdir())
members = [dict(path=str(D / name), identity=ident(D / name),
                role=("Exact received source body; no program execution"
                      if name.startswith("source-") else "Root source reception metadata"))
           for name in sorted(expected_files)]
out = dict(actor="/root", unit="Ising 3.3.3",
           frozen_utc=datetime.now(timezone.utc).isoformat(),
           fixed_source_ref=sources["fixed_ref"], bound_objects=members,
           exact_remote_source_checks=checks, all_differences=0,
           original_complete_review_votes=1, root_new_review_votes=0,
           source_reading_scope=sources["ancestor_note"],
           mathematical_programs=0, received_programs_executed=0,
           actual_file_count_including_freeze=len(members)+1,
           self_excluded=True, original_problem="OPEN")
target = D / "root-source-freeze.json"
with target.open("x", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps(dict(path=str(target), identity=ident(target),
                      members=len(members), actual_files=len(members)+1,
                      exact_source_files=len(checks), differences=0)))
