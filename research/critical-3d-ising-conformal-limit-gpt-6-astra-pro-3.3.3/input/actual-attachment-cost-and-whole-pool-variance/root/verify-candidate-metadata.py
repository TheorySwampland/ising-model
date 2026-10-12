"""Root-owned direct identity and document metadata; no mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

W = Path("/workspace/scratch/028fc82c1e64")
OUT = W / "oct11-root-continuation"


def identity_bytes(data):
    data.decode("utf-8")
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                final_LF=data.endswith(b"\n"), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest())


def identity(path):
    return identity_bytes(Path(path).read_bytes())


def read(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))


def check(path, expected):
    actual = identity(path)
    compared = []
    for key, value in actual.items():
        bound_key = key if key in expected else {"LF": "lf", "CR": "cr"}.get(key, key)
        if bound_key in expected:
            assert value == expected[bound_key], (str(path), bound_key)
            compared.append(bound_key)
    assert "sha256" in compared or "git_blob" in compared, str(path)
    return actual


def absolute(base, path):
    p = Path(path)
    return p if p.is_absolute() else base / p


specs = [
    ("acw", W / "oct11-main-frontier-audit/next-original-p-response-frontier",
     "acw-freeze.json", "c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3", 34, 28,
     "actual-attachment-cost-and-whole-pool-variance.md", 27),
    ("gcv", W / "oct11-selected-spin-route/next-even-variance-actual-selector",
     "gcv-freeze.json", "f9158946ffa6c761921ca0bdaef31a95b37d03459cc162a423adf075c332ba47", 50, 23,
     "curie-weiss-gaussian-field-and-colored-variance-gap.md", 22),
]
outputs = []
for tag, directory, freeze_name, freeze_sha, count, file_count, main_name, tag_count in specs:
    freeze_path = directory / freeze_name
    freeze_identity = check(freeze_path, {"sha256": freeze_sha})
    manifest = read(freeze_path)
    rows = manifest["bound_objects"]
    assert len(rows) == count == manifest["bound_count"]
    direct = []
    residents = {freeze_path}
    for row in rows:
        p = absolute(directory, row["path"])
        actual = check(p, row)
        if p.is_relative_to(directory):
            residents.add(p)
        direct.append(dict(path=str(p), identity=actual, differences=0))
    found = {p for p in directory.rglob("*") if p.is_file()}
    assert residents == found and len(found) == file_count
    text_main = (directory / main_name).read_text()
    main_tags = re.findall(r"\\tag\{" + tag.upper() + r"([0-9]+)\}", text_main)
    assert main_tags == [str(k) for k in range(1, tag_count + 1)]
    request = (directory / "complete-independent-review-request.md").read_text()
    requests = re.findall(r"^([0-9]+)\. \*\*", request, flags=re.M)
    assert requests == [str(k) for k in range(1, 11)]
    relations = []
    if tag == "acw":
        acquisition = read(directory / "provenance/fixed-tree-and-source-acquisition.json")
        extra = read(directory / "provenance/additional-source-acquisition.json")
        assert len(acquisition["sources"]) == 4 and len(extra["records"]) == 6
        for row in acquisition["sources"]:
            p = directory / row["body_saved_as"]
            a = check(p, {"git_blob": row["returned_sha"]})
            assert a["git_blob"] == row["fixed_work_leaf"]["sha"]
            assert a["LF"] == row["server_body_LF"]
            relations.append(dict(kind="saved source equals recorded returned and work-leaf blob",
                                  path=str(p), request=row["request"], identity=a, differences=0))
        for row in extra["records"]:
            a = check(row["saved_path"], {"git_blob": row["returned_sha"]})
            relations.append(dict(kind="saved source equals recorded returned blob",
                                  path=row["saved_path"], request=row["request"], identity=a, differences=0))
        pre = read(directory / "prefreeze-verification.json")
        index = {x["path"]: x["identity"] for x in direct}
        assert len(pre["direct_identity_checks"]) == 18
        for row in pre["direct_identity_checks"]:
            a = check(row["path"], index[row["path"]])
            relations.append(dict(kind="author prefreeze selected leaf freshly checked by root",
                                  path=row["path"], identity=a, differences=0))
        details = dict(recorded_acquisition_source_blob_relations=10,
                       prefreeze_selected_leaf_relations=18, new_root_repository_GETs=0,
                       author_GETs_not_inherited=True)
    else:
        source_ids = read(directory / "source-identities.json")
        source_verification = read(directory / "packet-source-verification.json")
        assert len(source_verification["direct_members"]) == 22
        assert len(source_ids["copies"]) == 10
        authorities = {}
        for row in source_verification["freeze_identities"]:
            p = Path(row["path"])
            a = check(p, row)
            authorities[str(p)] = read(p)
            relations.append(dict(kind="old freeze identity only", path=str(p), identity=a, differences=0))
        assert len(authorities) == 6
        for row in source_verification["direct_members"]:
            p = Path(row["path"])
            a = check(p, row)
            fp = Path(row["authority_freeze"])
            old = authorities[str(fp)]
            old_rows = old["bound"] if "bound" in old else old["bound_objects"]
            matching = [x for x in old_rows if absolute(fp.parent, x["path"]) == p]
            assert len(matching) == 1, str(p)
            check(p, matching[0])
            relations.append(dict(kind="specific old member and original path freshly checked",
                                  path=str(p), authority_freeze=str(fp), original_member=matching[0]["path"],
                                  identity=a, differences=0))
        for row in source_ids["copies"]:
            source = Path(row["original_path"])
            target = directory / row["copy_path"]
            check(source, row)
            a = check(target, row)
            assert source.read_bytes() == target.read_bytes()
            relations.append(dict(kind="exact original and current copy", original=str(source),
                                  copy=str(target), identity=a, differences=0))
        details = dict(old_freeze_identities=6, selected_old_frozen_members=22, original_copy_pairs=10,
                       old_full_descendant_traversals=0, new_root_repository_GETs=0,
                       author_GETs_and_primary_reading_not_inherited=True)
    result = dict(kind="Root actual candidate metadata intake", actor="/root", tag=tag.upper(),
                  completed_utc=datetime.now(timezone.utc).isoformat(), freeze_path=str(freeze_path),
                  freeze_identity=freeze_identity, direct_binding_count=count,
                  resident_files_including_freeze=file_count, direct_bindings=direct,
                  textual_main_tags=[tag.upper() + k for k in main_tags], request_groups=10,
                  direct_relations=relations, relation_summary=details, differences=0,
                  mathematical_programs=0, received_helper_execution_import_source=0,
                  inherited_reading_or_verification_identity=False, new_review_votes=0)
    out = OUT / (tag + "-root-intake")
    target = out / "candidate-verification.json"
    helper_copy = out / "verify-candidate-metadata.py"
    assert not target.exists() and not helper_copy.exists()
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    helper_copy.write_bytes(Path(__file__).read_bytes())
    outputs.append(dict(path=str(target), identity=identity(target), direct_bindings=count,
                        resident_files=file_count, relations=details, differences=0))
print(json.dumps(outputs, ensure_ascii=False, indent=2))
