"""Root metadata transport: exact UTF-8 fragments, no received program execution."""
from pathlib import Path
import hashlib
import json
D = Path("/workspace/scratch/028fc82c1e64/oct12-geo-publication-recovery")
p = D / "original-binding-publication-map.json"
raw = p.read_bytes()
raw.decode("utf-8")
def ident(b):
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
parts = []
offset = 0
while offset < len(raw):
    end = min(offset + 400000, len(raw))
    while True:
        try:
            raw[offset:end].decode("utf-8")
            break
        except UnicodeDecodeError:
            end -= 1
    b = raw[offset:end]
    name = "original-binding-publication-map.part-%03d.txt" % (len(parts)+1)
    with (D / name).open("xb") as out:
        out.write(b)
    parts.append(dict(file=name, start_byte=offset, end_byte_exclusive=end, identity=ident(b)))
    offset = end
assert b"".join((D / row["file"]).read_bytes() for row in parts) == raw
index = dict(kind="Exact ordered UTF-8 fragments of the complete root binding map",
             original_file=p.name, original_identity=ident(raw), fragments=parts,
             reconstruction="Concatenate all fragment bytes in listed order, without inserted separators.",
             reason="Keep each published metadata leaf below400000 bytes while preserving the full original map exactly.",
             original_bindings=720, original_residents=265, standalone_external_files=82,
             received_sources_modified=0, mathematical_programs=0, original_problem="OPEN")
q = D / "original-binding-publication-map-index.json"
with q.open("x", encoding="utf-8") as out:
    json.dump(index, out, ensure_ascii=False, indent=2)
    out.write("\n")
print(json.dumps(dict(index=str(q), identity=ident(q.read_bytes()), fragments=parts, differences=0)))
