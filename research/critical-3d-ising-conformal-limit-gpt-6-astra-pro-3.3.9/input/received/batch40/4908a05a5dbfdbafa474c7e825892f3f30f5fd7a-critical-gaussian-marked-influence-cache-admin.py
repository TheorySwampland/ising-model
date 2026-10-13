"""Text/identity administration only; no mathematical calculation."""
import sys
import json
import pathlib
import hashlib

out = pathlib.Path("/workspace/scratch/8adc72944d9b/critical-gaussian-marked-influence-reference-e65a905a")
out.mkdir(exist_ok=True)

def ident(b):
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "NUL": b.count(b"\0"), "finalLF": b.endswith(b"\n"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

rows = []
for x in json.load(sys.stdin):
    b = x.pop("content").encode()
    canonical = False
    for candidate in (b, b + b"\n"):
        if ident(candidate)["git_blob"] == x.get("remote_git_blob"):
            b = candidate
            canonical = True
            break
    f = out / x["name"]
    with f.open("xb") as stream:
        stream.write(b)
    rows.append({**x, "local_path": str(f), "whole_git_blob_matched": canonical,
                 "local_identity": ident(b)})
with (out / "source-ledger.jsonl").open("a") as stream:
    for row in rows:
        stream.write(json.dumps(row, ensure_ascii=False) + "\n")
print(json.dumps([{"name": x["name"], "bytes": x["local_identity"]["bytes"],
                   "LF": x["local_identity"]["LF"], "whole_git_blob_matched": x["whole_git_blob_matched"]}
                  for x in rows], ensure_ascii=False))
