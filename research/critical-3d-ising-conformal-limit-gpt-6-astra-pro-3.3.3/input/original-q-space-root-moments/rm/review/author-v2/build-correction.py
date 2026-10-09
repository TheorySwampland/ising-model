"""Version-only metadata operation; preserves the entire frozen RM v1 packet."""
from pathlib import Path
import json,hashlib,difflib
P=Path(__file__).resolve().parent
OLD=P.parent/"proper-q-root-moment-followup"
def ident(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def writej(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
assert not (P/"freeze.json").exists(),"Never rewrite frozen correction"
oldfreeze=json.loads((OLD/"freeze.json").read_bytes())
for row in oldfreeze["objects"]:
    got=ident((OLD/row["path"]).read_bytes())
    assert all(got[k]==row[k] for k in got),row["path"]
assert ident((OLD/"freeze.json").read_bytes())["sha256"]=="9e162e5f5d447217d64c3a2510dcf8d26c04a6b0f61d01f209e62ee5365e5eb7"
name="proper-q-root-mass-second-moment.md"
old=(OLD/name).read_text()
replacements=[
 ("Ising 3.3.3; RM-v1;","Ising 3.3.3; RM-v2;"),
 (r"Put \(\delta_R=3-c_R=-\kappa_4(X_R)/V_R^2\). PCC18, with its CT/XC ancestry, supplies the actual complete four-source finite-measure bound",
  r"Put \(\delta_R=3-c_R=-\kappa_4(X_R)/V_R^2\). PCC2 instead writes \(\delta_R^{\rm PCC}=(3-c_R)/2=\delta_R/2\). PCC18, with its CT/XC ancestry, gives the following complete four-source finite-measure bound after the explicit relaxation \(\delta_R^{\rm PCC}\le\delta_R\)"),
 (r"It keeps the all-four collision mass \(\delta_R\).",
  r"The actual all-four collision mass in PCC is \(\delta_R^{\rm PCC}=\delta_R/2\); RM18 and the later RM22–24 deliberately retain the looser budget \(\delta_R\). The two deficit conventions are not identified."),
]
new=old
for a,b in replacements:
    assert new.count(a)==1,a
    new=new.replace(a,b)
(P/name).write_text(new)
diff="".join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
                               fromfile="RM-v1/"+name,tofile="RM-v2/"+name))
(P/"v1-to-v2.diff").write_text(diff)
correction=dict(schema="RM-v2-deficit-normalization-correction",author="/root/new_unit_intake",
    raised_by="/root/foundation_audit during independent full review",
    old_packet=str(OLD),old_freeze=ident((OLD/"freeze.json").read_bytes()),
    old_main=ident((OLD/name).read_bytes()),new_main=ident((P/name).read_bytes()),
    scope="Header version plus two prose replacements identifying PCC deficit=(3-c_R)/2 and RM deficit=3-c_R. All numbered displays RM1–24 and all other bytes unchanged.",
    formulas_changed=False,
    mathematical_status="All displayed inequalities are unchanged, because the RM collision budget was already a valid weaker upper bound. The source-normalization attribution is corrected, not waived.",
    historical_intake_clarification="The retained v1 own110-intake/intake.md uses delta_R for the inherited PCC collision term; there it denotes PCC's (3-c_R)/2. It must not be interpreted as identifying that quantity with the RM main's 3-c_R. This sidecar is the adoption mapping; the historical intake and all 42 v1 objects remain unchanged.",
    review_status="Requires continuation and completion of the whole independent RM review; this correction alone is not PASS.",
    old_packet_unchanged=True,old_packet_files=42,old_bound_files_verified=41,
    mathematical_programs=0,metadata_successful_invocations=1,
    command="uv run --no-project python proper-q-root-moment-followup-v2/build-correction.py")
writej(P/"correction.json",correction)
# Recheck the old archive after all new-file writes.
for row in oldfreeze["objects"]:
    assert ident((OLD/row["path"]).read_bytes())["sha256"]==row["sha256"]
objects=[dict(path=str(f.relative_to(P)),**ident(f.read_bytes()))
         for f in sorted(P.rglob("*")) if f.is_file() and f.name!="freeze.json"]
freeze=dict(schema="RM-v2-author-freeze",author="/root/new_unit_intake",
    status="AUTHOR_FROZEN_REQUIRES_CONTINUED_COMPLETE_NONAUTHOR_REVIEW",
    old_v1_freeze_sha256=correction["old_freeze"]["sha256"],
    main=dict(path=name,**ident((P/name).read_bytes())),
    bound_count=len(objects),packet_count=len(objects)+1,mathematical_programs=0,
    metadata_successful_invocations=1,objects=objects)
writej(P/"freeze.json",freeze)
print(json.dumps(dict(main=freeze["main"],freeze=ident((P/"freeze.json").read_bytes()),
                     packet_count=len(objects)+1,bound_count=len(objects),
                     old_v1_all_42_unchanged=True,mathematical_programs=0)))
