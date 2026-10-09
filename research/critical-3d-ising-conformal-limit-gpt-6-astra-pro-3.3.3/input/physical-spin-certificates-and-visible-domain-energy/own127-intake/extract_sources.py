from pathlib import Path
import hashlib,json
B=Path("/workspace/scratch/028fc82c1e64")
O=B/"own127-proper-q-overlap-intake"
S=B/"minimal-source-hit-and-late-chi-lift-preparation-parent.json"
snapshot=json.loads(S.read_text())
ref="c32d247a473ce3c0b93639282cd39a6ce75cb67a"
tree="41597f6773c4cdf7d1bc1ece895295b11558c2b2"
assert snapshot["head"]==snapshot["commit"]["sha"]==ref
assert snapshot["commit"]["tree"]["sha"]==snapshot["tree"]["sha"]==tree
assert snapshot["tree"]["truncated"] is False
leaves={x["path"]:x for x in snapshot["tree"]["tree"] if x["type"]=="blob"}
def ident(raw):
 return dict(bytes=len(raw),LF=raw.count(b"\n"),CR=raw.count(b"\r"),sha256=hashlib.sha256(raw).hexdigest(),git_blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest())
names=["main.md","review.md","report.md","source-identities.json","author-main.md","author-metadata.json","review-metadata.json","postfreeze-card.json","publication.json"]
records=[]
for i,name in enumerate(names):
 packet=json.loads((O/"acquisition"/f"return-{i}.json").read_text())
 assert packet["ref"]==ref and not packet["result"].get("isError",False)
 response=packet["result"]["structuredContent"]
 raw=response["content"].encode("utf-8")
 pin=ident(raw); leaf=leaves[packet["path"]]
 assert pin["git_blob"]==response["sha"]==leaf["sha"]
 assert pin["bytes"]==leaf["size"]
 dest=O/"sources"/name
 prior=ident(dest.read_bytes()) if dest.exists() else None
 dest.write_bytes(raw)
 records.append(dict(local=f"sources/{name}",path=packet["path"],ref=ref,tree_leaf=leaf,identity=pin,initial_text_materialization=prior))
canonical=(O/"sources/main.md").read_bytes()
native=(O/"sources/author-main.md").read_bytes()
assert canonical.endswith(native)
prefix=canonical[:-len(native)]
assert prefix.endswith(b"\n\n") and canonical==prefix+native
(O/"source-bindings.json").write_text(json.dumps(dict(snapshot=str(S),snapshot_identity=ident(S.read_bytes()),head=ref,tree=tree,acquisition="Nine independent fixed-ref GETs; no new whole-tree GET. Original root snapshot reused read-only.",sources=records,canonical_map=dict(prefix=prefix.decode(),prefix_identity=ident(prefix),suffix_byte_exact=True),review_map="Canonical review body and native-review tree leaf have identical Git blob; native review path was not fetched separately."),ensure_ascii=False,indent=2)+"\n")
peer=[x for x in snapshot["tree"]["tree"] if x["type"]=="blob" and x["path"].startswith("research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/") and ("batch43" in x["path"] or "batch-43" in x["path"])]
(O/"peer334-b43-path-navigation.json").write_text(json.dumps(dict(ref=ref,tree=tree,scope="Path/identity only; no body read or theorem adopted",leaves=peer),ensure_ascii=False,indent=2)+"\n")
print(json.dumps(dict(sources=[dict(name=x["local"],**x["identity"]) for x in records],prefix=prefix.decode()),ensure_ascii=False,indent=2))
