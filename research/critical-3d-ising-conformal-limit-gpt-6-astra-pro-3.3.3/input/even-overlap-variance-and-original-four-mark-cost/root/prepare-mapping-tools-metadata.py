"""Adapt only root's own previously read metadata tools to EIV; no received code."""
from pathlib import Path
import hashlib
import json

base = Path("/workspace/scratch/028fc82c1e64/oct11-root-continuation")


def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


discovery = (base / "discover_wpv_mapping_metadata.py").read_text()
discovery = discovery.replace("WPV", "EIV").replace("wpv", "eiv")
discovery = replace_once(discovery, "assert len(bindings) == 263", "assert len(bindings) == 304")
discovery = replace_once(discovery,
    "for relative in (\n    'oct11-root-continuation/bfv-root-intake/",
    "for relative in (\n    'oct11-root-continuation/wpv-root-intake/original-binding-publication-map.json',\n    'oct11-root-continuation/bfv-root-intake/")
discovery = replace_once(discovery,
    "for relative in ('oct12-bfv-publication-v1/staging-manifest.json',",
    "for relative in ('oct12-wpv-publication-v1/staging-manifest.json',\n                 'oct12-bfv-publication-v1/staging-manifest.json',")
mapper = (base / "wpv-root-intake/prepare-binding-map.py").read_text()
mapper = mapper.replace("WPV", "EIV").replace("wpv", "eiv")
mapper = replace_once(mapper,
    "assert proposal['current_old_leaf_count_checked'] == 86",
    "assert proposal['current_old_leaf_count_checked'] == proposal['old_candidate_count']")
mapper = replace_once(mapper,
    "if group['label'] in ('preparation', 'review', 'author-acceptance'):",
    "if group['label'] in ('author', 'preparation', 'review', 'author-acceptance'):")
mapper = replace_once(mapper,
    "assert len(result_rows) == 263 and len(extras) == 68 and len(externals) == 89",
    "assert len(result_rows) == 304 and len(extras) == 177 and len(externals) == proposal['unique_external_paths']")
mapper = replace_once(mapper,
    "assert sum('external copy' in r['disposition'] for r in externals.values()) == 3",
    "assert sum('external copy' in r['disposition'] for r in externals.values()) == proposal['new_copy_count']")
mapper = replace_once(mapper,
    "'BFV/BCR exact original-path maps and BFV/BCR/FNC fixed-commit staging evidence, with 86 exact current owned leaf identities checked'",
    "'WPV/BFV/BCR exact original-path maps and WPV/BFV/BCR/FNC fixed-commit staging evidence; all nominated current owned leaves checked as recorded in preparation'")
outputs = []
for path, body in [
    (base / "discover_eiv_mapping_metadata.py", discovery),
    (base / "eiv-root-intake/prepare-binding-map.py", mapper),
]:
    assert not path.exists(), path
    data = body.encode()
    path.write_bytes(data)
    outputs.append(dict(path=str(path), bytes=len(data), LF=data.count(b"\n"),
                        sha256=hashlib.sha256(data).hexdigest(),
                        git_blob=hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()))
print(json.dumps(outputs, indent=2))
