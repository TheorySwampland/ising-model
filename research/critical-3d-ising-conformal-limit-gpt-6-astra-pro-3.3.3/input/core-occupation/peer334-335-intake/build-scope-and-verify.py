from pathlib import Path
import json,hashlib
p=Path("/workspace/scratch/028fc82c1e64/history-next-peer-intake")
m=p/"intake.md"
m.write_text(m.read_text().replace(chr(92)+chr(96),chr(96)))
ids=json.loads((p/"source-identities.json").read_text())
audit="sources/peer335/batch24-source-binding-audit.json"
entries=[]
for x in ids:
    q=p/x["path"]; b=q.read_bytes()
    assert len(b)==x["bytes"] and b.count(b"\n")==x["LF"] and b.count(b"\r")==x["CR"]
    assert hashlib.sha256(b).hexdigest()==x["sha256"]
    assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==x["blob"]
    if x["path"]==audit:
        s={"status":"selected-fields semantic read; complete structural JSON parse", "range":"top-level schema and the exact content archived in binding-audit-selected-fields.json", "not_claimed":"full 5152 LF semantic reading or fresh checks of all old bodies/links"}
    elif "/context/" not in x["path"]:
        s={"status":"fresh complete semantic reading","LF_range":[1,x["LF"]]}
    elif x["path"].endswith("RH.md"):
        s={"status":"fresh complete interface reading; not independent review", "LF_range":[1,x["LF"]],"role":"not a RH author; foundation_audit independently reviewing"}
    else:
        role={"DH.md":"previous full nonauthor review by this agent; no new vote","HC.md":"authored by this agent; no self-review","CP.md":"authored by this agent; frozen before this peer intake, no self-review"}[q.name]
        s={"status":"retained complete prior reading, not counted fresh","LF_range":[1,x["LF"]],"role":role}
    entries.append({"path":x["path"],"blob":x["blob"],"sha256":x["sha256"],**s})
freshpeer=sum(x["LF"] for x in ids if "/context/" not in x["path"] and x["path"]!=audit)
assert freshpeer==4791
scope={
"fixed_ref":"1234c931550c853691e306f335d25ef4360f3d4b",
"true_tree":"21388647015c1a4a3ca0147616c6c7c677d0d123",
"purpose":"post-freeze read-only source intake; no new mathematical review vote",
"complete_fresh_peer_files":17,"complete_fresh_peer_LF":freshpeer,
"complete_fresh_context_LF":232,"complete_fresh_total_LF":freshpeer+232,
"retained_context_LF":745,"selected_audit_total_LF_not_counted_full":5152,
"mathematical_programs":0,"new_independent_review_votes":0,
"entries":entries,
"display_gap_repairs":[
{"path":"sources/peer334/unmatched-source-affinity-batch26.md","repair":"tail LF260-284 and separately LF270-279; other ranges already read"},
{"path":"sources/peer334/review-uniform-coupling-occupation-obstruction-batch26.md","repair":"LF60-105 and LF103-125"},
{"path":"sources/peer335/review-batch-24.md","repair":"LF92-123"}
],
"commit_metadata_reading":"Initial combined commit output was truncated and is not treated as proof reading. Full chosen proof/source files were separately obtained and read. True tree fetched and parsed; no claim of tree-hash reconstruction.",
"not_freshly_read":[
"AF v1 body: version mapping read from complete version record and review, not independently byte-diff executed.",
"peer335 old SF base (888 LF): selective dependency reported by DC/main/review, not freshly read here.",
"peer335 batch24-source.json (11398 LF): not obtained/read here.",
"External primary DCP paper and full older N/HG/KS/SL/SPC/CV/SB/TE/FD chains: no fresh full reading inherited from another author's or reviewer's statements.",
"Current own100 mathematical bodies: commit metadata only in this intake; RH's use of PFT remains its stated dependency.",
"Unselected navigation/source-manifest leaves: leaf identities inspected where recorded, no body reading claimed."
],
"frozen_context_boundary":"No modification of CP/DH/HC/RH or other frozen packets. Peer bodies first semantically taken in after CP author freeze in this session. This does not make a global priority claim.",
"copy_semantics":"All 22 sources are exact bytes with verified git blob and SHA256. Read scope is distinct from stored byte scope."
}
(p/"read-scope.json").write_text(json.dumps(scope,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"sources_checked":len(ids),"fresh_peer_LF":freshpeer,"fresh_RH_LF":232,"retained_LF":745,"mathematical_programs":0},ensure_ascii=False))

