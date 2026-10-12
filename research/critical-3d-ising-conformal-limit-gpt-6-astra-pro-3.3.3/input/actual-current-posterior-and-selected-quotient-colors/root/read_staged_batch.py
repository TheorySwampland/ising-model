"""Root-owned batched staged UTF-8 transport, derived only from root's prior helper."""
from pathlib import Path
import argparse
import hashlib
import json

p = argparse.ArgumentParser()
p.add_argument("manifest")
p.add_argument("--start", type=int, required=True)
p.add_argument("--count", type=int, default=12)
args = p.parse_args()
assert args.start >= 0 and 1 <= args.count <= 12
m = json.loads(Path(args.manifest).read_bytes())
unique = {}
for row in m["files"]:
    unique.setdefault(row["git_blob"], row)
tasks = []
cache = {}
for sha, row in sorted(unique.items()):
    data = Path(row["local_stage"]).read_bytes()
    s = data.decode("utf-8")
    assert hashlib.sha256(data).hexdigest() == row["sha256"]
    assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == sha
    cache[sha] = s
    parts = (len(s)+11999)//12000
    tasks.extend((sha, part, parts) for part in range(parts))
assert args.start < len(tasks)
out = []
for sha, part, parts in tasks[args.start:args.start+args.count]:
    out.append(dict(blob=sha, part=part, parts=parts,
                    text=cache[sha][part*12000:(part+1)*12000]))
print(json.dumps(dict(start=args.start, count=len(out), total_parts=len(tasks), pieces=out),
                 ensure_ascii=False))
