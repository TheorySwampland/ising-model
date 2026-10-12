"""PLB exact mappings and additive navigation, preserving original frozen bytes.
Absolute bindings are resolved only within their declared original group directory.
"""

import argparse
import hashlib
import json
from pathlib import Path

from assemble_batch import checked_relative, freeze_rows, ident, relative_bound_path


def save_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise ValueError("Refuse to overwrite different prepared bytes: " + str(path))
    if not path.exists():
        path.write_bytes(data)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("seed")
    args = parser.parse_args()
    seed_path = Path(args.seed).resolve()
    seed = json.loads(seed_path.read_bytes())
    root = Path(seed["workspace"]).resolve()
    unit = checked_relative(seed["unit_prefix"])
    generated = root / checked_relative(seed["generated_directory"])
    unique = {}
    native_memberships = []
    group_records = []
    extras = []

    def actual(source):
        source = Path(source)
        if source.is_symlink() or not source.resolve().is_relative_to(root):
            raise ValueError("Source outside workspace")
        return ident(source.read_bytes())

    def remember(source, destination, role, expected=None):
        source = root / checked_relative(source)
        destination = checked_relative(destination).as_posix()
        identity = actual(source)
        if expected:
            for key, value in identity.items():
                if key in expected and expected[key] != value:
                    raise ValueError("Expected identity mismatch: " + destination + " " + key)
        if destination in unique and unique[destination]["git_blob"] != identity["git_blob"]:
            raise ValueError("Different bodies at common destination: " + destination)
        unique[destination] = {
            "path": destination, "source": source.relative_to(root).as_posix(),
            "role": role, **identity,
        }
        return identity

    for group in seed["frozen_groups"]:
        base = checked_relative(group["source_directory"])
        fr = checked_relative(group["freeze"])
        source = root / base / fr
        identity = actual(source)
        if identity["sha256"] != group["expected_sha256"]:
            raise ValueError("Frozen manifest changed: " + str(source))
        record = json.loads(source.read_bytes())
        rows = freeze_rows(record)
        destination = checked_relative(group["destination"])
        for row in rows:
            rel = relative_bound_path(row, root / base)
            got = remember((base / rel).as_posix(), (destination / rel).as_posix(),
                           group["role"], row.get("identity", row))
            native_memberships.append({
                "native_base": str(base), "relative_path": str(rel),
                "original_frozen_binding_path": row.get("path", row.get("relative_path")),
                "destination": (destination / rel).as_posix(), **got,
            })
        remember((base / fr).as_posix(), (destination / fr).as_posix(),
                 group["role"] + ": freeze", identity)
        native_memberships.append({
            "native_base": str(base), "relative_path": str(fr),
            "destination": (destination / fr).as_posix(), **identity,
        })
        group_records.append({**group, "bound_files": len(rows), "freeze_identity": identity})
    native_unique_count = len(unique)

    def extra(source, destination, role, expected=None):
        identity = remember(source, destination, role, expected)
        extras.append({"source": source, "destination": destination, "role": role,
                       "expected": identity})

    for row in seed["extra_files"]:
        extra(row["source"], row["destination"], row["role"], row.get("expected"))

    navigation = []
    for row in seed["navigation"]:
        base = root / checked_relative(row["baseline_source"])
        before = base.read_bytes()
        before_id = actual(base)
        if before_id["git_blob"] != row["expected_baseline_blob"]:
            raise ValueError("Changed navigation baseline: " + row["destination"])
        anchor = row["anchor"].encode()
        insertion = row["insertion"].encode()
        if before.count(anchor) != 1 or not insertion:
            raise ValueError("Nonunique navigation anchor")
        after = before.replace(anchor, insertion + anchor, 1)
        if after.count(insertion) != 1 or after.replace(insertion, b"", 1) != before:
            raise ValueError("Navigation insertion is not exactly reversible")
        output = generated / "navigation" / checked_relative(row["destination"])
        save_new(output, after)
        extra(output.relative_to(root).as_posix(), row["destination"],
              "Exact reversible additive navigation")
        navigation.append({
            "path": row["destination"], "before": before_id, "after": actual(output),
            "anchor": row["anchor"], "insertion_bytes": len(insertion),
            "exact_single_removal_restores_original_bytes": True,
        })

    manifest = {
        "unit": "Ising 3.3.3", "batch": seed["batch"],
        "original_problem": "OPEN",
        "fixed_research_commit": seed["fixed_research_commit"],
        "current_preparation_note": seed.get("current_preparation_note"),
        "roles_and_adoption": seed["roles_and_adoption"],
        "native_groups": group_records,
        "native_memberships_including_shared_paths": native_memberships,
        "native_unique_destination_count": native_unique_count,
        "native_membership_count": len(native_memberships),
        "declared_files_before_manifest_itself": [unique[p] for p in sorted(unique)],
        "navigation": navigation,
        "self_excluded": True,
        "scope": "Metadata/identity mappings only; no extension of actual source reading or review votes.",
        "publication": "Pending actual newest root-tree and nonforce expected-parent operations; no success pre-recorded.",
    }
    manifest_path = generated / "source-manifest.json"
    save_new(manifest_path, (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode())
    extra(manifest_path.relative_to(root).as_posix(), seed["remote_source_manifest"],
          "Exact source and publication mapping manifest")
    config = {
        "workspace": str(root), "output_directory": seed["output_directory"],
        "unit_prefix": str(unit), "batch": seed["batch"],
        "frozen_groups": seed["frozen_groups"], "extra_files": extras,
    }
    config_path = generated / "assembly-config.json"
    save_new(config_path, (json.dumps(config, ensure_ascii=False, indent=2) + "\n").encode())
    print(json.dumps({
        "assembly_config": str(config_path), "source_manifest": str(manifest_path),
        "native_memberships": len(native_memberships), "native_unique_files": native_unique_count,
        "declared_unique_paths": len(unique), "navigation_paths": len(navigation),
        "all_inserts_reversible": True, "remote_mutations": 0, "mathematical_program": False,
    }))


if __name__ == "__main__":
    main()
