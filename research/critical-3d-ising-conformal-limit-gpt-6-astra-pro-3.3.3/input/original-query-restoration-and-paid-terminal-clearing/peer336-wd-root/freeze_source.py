"""Root-owned WD source identities and freeze; no received code execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

D = Path("/workspace/scratch/028fc82c1e64/oct12-peer336-wd-root-source-intake")

def ident(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

source = json.loads((D / "remote-sources.json").read_bytes())
checks = []
for row in source["files"]:
    got = ident(D / row["path"])
    expected = dict(bytes=row["expected_bytes"], LF=row["expected_LF"], CR=0,
                    final_LF=True, git_blob=row["returned_git_blob"])
    if row["expected_sha256"] is not None:
        expected["sha256"] = row["expected_sha256"]
    assert all(got[k] == value for k, value in expected.items()), row["path"]
    checks.append(dict(path=row["path"], identity=got, differences=0))
received = json.loads((D / "source-author-acceptance-identity.json").read_bytes())
for local, original in (
    ("source-main.md", "whole-pool-weak-dose-investigation/actual-whole-pool-weak-dose-coefficient.md"),
    ("source-review.md", "whole-pool-weak-dose-review/independent-review.md"),
    ("source-writing-author-acceptance.md", "whole-pool-weak-dose-investigation/author-review-acceptance.md"),
):
    found = [r for r in received["bound_current_objects"] if r["path"] == original]
    assert len(found) == 1
    got = ident(D / local)
    assert all(got[k] == found[0][k] for k in ("bytes", "LF", "CR", "sha256", "git_blob"))
expected_files = {r["path"] for r in source["files"]}
expected_files.update({"remote-sources.json", "root-reception.md", "freeze_source.py"})
assert {p.name for p in D.iterdir() if p.is_file()} == expected_files
assert all(p.is_file() and not p.is_symlink() for p in D.iterdir())
members = [dict(path=str(D / name), identity=ident(D / name))
           for name in sorted(expected_files)]
out = dict(actor="/root", unit="Ising 3.3.3",
           frozen_utc=datetime.now(timezone.utc).isoformat(),
           fixed_source_ref=source["fixed_ref"], bound_objects=members,
           source_checks=checks, selected_author_identity_bindings=3,
           all_differences=0, source_original_whole_votes=1, root_new_votes=0,
           reading_scope=source, received_programs_executed=0,
           mathematical_programs=0, self_excluded=True,
           actual_files_including_freeze=len(members)+1, original_problem="OPEN")
target = D / "root-source-freeze.json"
with target.open("x", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps(dict(path=str(target), identity=ident(target),
                      members=len(members), source_files=len(checks),
                      actual_files=len(members)+1, differences=0)))
