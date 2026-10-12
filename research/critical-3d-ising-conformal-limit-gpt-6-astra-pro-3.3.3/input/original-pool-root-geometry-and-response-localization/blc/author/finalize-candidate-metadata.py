"""Own BLC text/identity administration. No mathematics or received code runs."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-bpt-branching-response-route")
MAIN = BASE / "local-plaquette-abundance-and-the-original-pool-response.md"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    path = Path(path)
    data = path.read_bytes()
    data.decode("utf-8")
    return {
        "absolute_path": str(path),
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def write_new(name, value):
    path = BASE / name
    if path.exists():
        raise RuntimeError("Refuse overwrite: " + str(path))
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def old_objects():
    locator = json.loads((BASE / "old-source-locators.json").read_text())
    addendum = json.loads((BASE / "old-source-locator-addendum.json").read_text())
    objects = [dict(row) for row in locator["source_objects"]]
    for row in addendum["additional_old_objects"]:
        item = dict(row)
        if "id" not in item:
            item["id"] = Path(item["absolute_path"]).stem
        objects.append(item)
    return objects, locator["identity_anchors"]


NOTES = {
    "agents": ("current full plus exact prior own full", [[1, 30]], ["f03cee", "fresh peer338 AGENTS full return"], True,
               "Governance only; original and fresh bodies match. No AGENTS2 or Forum body."),
    "original-problem": ("current full plus exact prior own full", [[1, 18]], ["bd6176"], True,
                         "Original critical free Z3, fixed power/full real mesh, all Schwartz moments, OS/clustering, non-Gaussianity and full Mobius/SCT target."),
    "bcr-main": ("current selected plus exact prior own full", [[1, 77], [163, 190]], ["9c1d14", "4a0676"], True,
                 "Original true completion, two priors, actual residual sources, full-count geometry E inside K and its neighbors, original pool second moment."),
    "bcr-review": ("exact prior own complete review/read; current identity only", [], [], True,
                   "This actor's existing complete nonauthor review; no new ancestor ticket. Published exact source copy is the bound object."),
    "rpc-main": ("current full plus exact prior own full", [[1, 298]], ["a3bc37", "205f02", "c0dd30 extra LF65-180"], True,
                 "Original factorial class, pre-root support-bit law, root-conditioned connectivity tilt, fixed-cylinder positivity and forced-odd component count."),
    "rpc-review": ("current full plus exact prior own full", [[1, 136]], ["765380"], True,
                   "Complete existing review's true conditional law, normalizer, selected cost and scale-family restrictions; not a BLC vote."),
    "CFK-main": ("current full plus exact prior own full", [[1, 350]], ["d5b94f", "d84f9d"], True,
                 "Fixed-source finite-count convergence and separate complete-component construction; original physical kernel and full-source restoration."),
    "CFK-review": ("exact prior own full; current identity only", [], [], True,
                   "Entire old 211-LF review reused, not an asserted new display or a new vote."),
    "SSG-main": ("current selected plus exact prior own full", [[1, 105]], ["9d91ea"], True,
                 "Original source-biased natural spin marginal and L2 bound; LF106-421, including Gaussian contract, is exact prior own full reuse."),
    "SSG-review": ("exact prior own full; current identity only", [], [], True,
                   "Existing 261-LF complete review previously read by this actor. Its original author's ticket is not inherited."),
    "MPC-main": ("current selected plus exact prior own full", [[1, 160], [279, 390]], ["fef05c", "c6d801"], True,
                 "Actual mixed-source nonnegative polynomial, natural moments, original Gaussian and all-real bounds. LF161-278 reused from own full reading."),
    "MPC-review": ("exact prior own complete review/read; current identity only", [], [], True,
                   "This actor's existing 298-LF complete nonauthor review and full-kernel/critical boundaries; zero new vote."),
    "SG-main": ("current full plus exact prior own full", [[1, 202]], ["f5e4e3"], True,
                "Actual infinite critical susceptibility, all integer h, MMS/IR/DCP denominator; no new primary-paper reading claimed."),
    "SG-review": ("current full plus exact prior own full", [[1, 164]], ["fde9f2"], True,
                  "Actual adoption scope; a stricter refinement mentioned here is not adopted through the review alone."),
    "BPT-main-context": ("exact prior own full author reading; current identity/locator only", [], ["54b4d9 old locator LF1-105, not main"], True,
                         "Prior unreviewed author candidate; bridge/induced-path overlap context only, not an operative BLC theorem."),
    "RCE-main-context": ("exact prior own full author reading; current matched-line search only", [], ["2cdf2b matched lines, not whole body"], True,
                         "Prior unreviewed author candidate; small-root overlap is credited and independently reconstructed from older operative contracts."),
    "PPD-main": ("current full plus exact prior own full", [[1, 296]], ["a202bd", "c499ff", "cd06c3", "2e1a1e extra LF1-255"], True,
                 "Original unselected padding, root/pool moments, actual mixed coefficient, original unit-noise statistic and finite-measure energy."),
    "PPD-review": ("exact prior own full; current identity only", [], [], True,
                   "Existing complete 197-LF review and finite-record/infinite-space boundary. No newly inherited or additional vote."),
    "peer338-b36-main": ("new complete fixed-ref body read this phase", [[1, 524]], ["fixed-ref returned body; receipts record actual GET"], False,
                         "Published deleted-FK/parity-matching comparison only; no BLC premise, deep-ancestor adoption or new review ticket."),
    "peer338-b36-review": ("new complete fixed-ref body read this phase", [[1, 274]], ["fixed-ref returned body; receipts record actual GET"], False,
                           "Full comparison review read, with two terminal LFs preserved; no independent peer338 review by this actor."),
    "peer338-b36-formation": ("new complete fixed-ref body read this phase", [[1, 290]], ["fixed-ref returned body; receipts record actual GET"], False,
                              "Full current formation including its acceptance section, only for actual chronology and comparison scope."),
}


def source_register():
    objects, anchors = old_objects()
    if set(NOTES) != {row["id"] for row in objects}:
        raise RuntimeError("Scope map does not exactly cover source objects")
    records = []
    for row in objects:
        status, ranges, evidence, prior, scope = NOTES[row["id"]]
        loc = row.get("locator", {})
        records.append({
            "id": row["id"],
            "identity": {key: row[key] for key in ("absolute_path",) + KEYS},
            "fixed_ref": loc.get("fixed_ref", loc.get("repository_ref", row.get("fixed_ref"))),
            "repository_path": loc.get("repository_path", row.get("repository_path")),
            "old_identity_authority": row.get("old_identity_authority"),
            "locator_source": "old-source-locators.json" if row["id"] in {r["id"] for r in objects[:16]} else "old-source-locator-addendum.json",
            "own_current_reading": status,
            "current_complete_line_ranges": ranges,
            "read_evidence": evidence,
            "same_actor_previous_full_reading": prior,
            "actual_contract_and_limit": scope,
            "new_independent_vote_this_phase": 0,
        })
    return {
        "kind": "Actual BLC author source register, not an independent review.",
        "created_utc": now(),
        "actor": "/root/main_frontier_audit",
        "source_count": len(records),
        "sources": records,
        "old_identity_anchor_paths": [row["absolute_path"] for row in anchors],
        "extra_governance_contact": {
            "peer338-context/peer338-entry.md": "Full 67-LF body read; navigation/governance only.",
            "peer338-context/peer338-agents.md": "Full 30-LF body read and identical to old AGENTS.",
        },
        "api_capture_scope": "Eleven actual fixed-ref GETs, zero failure/retry. Root/research/unit tree fields read; work/msg trees only relevant matching paths displayed. API JSON is metadata, not mathematical body. Exact receipts and five Markdown tree identities are preserved.",
        "primary_limit": "No new whole official primary paper or deeper transitive ancestor is claimed read in this phase. Operative exact old main/review contracts are credited with actual same-actor reuse.",
        "status": "Author candidate pending complete independent review; original problem OPEN.",
        "unhanded_scope": "No newly opened FEP/EIV/private OV/root MCE/MGC or other developing draft. BPT/RCE are comparison-only prior own author candidates.",
    }


def rows_with_sha(value, digest):
    count = 0
    if isinstance(value, dict):
        count += int(value.get("sha256", value.get("SHA256")) == digest)
        count += sum(rows_with_sha(v, digest) for v in value.values())
    elif isinstance(value, list):
        count += sum(rows_with_sha(v, digest) for v in value)
    return count


def direct_verification():
    objects, anchors = old_objects()
    checks = []
    for row in objects + anchors:
        actual = identity(row["absolute_path"])
        wrong = [key for key in KEYS if actual[key] != row[key]]
        checks.append({"path": row["absolute_path"], "kind": "exact current identity versus handed-off old identity", "differences": wrong})
    for row in objects:
        authority = row.get("old_identity_authority")
        if authority:
            value = json.loads(Path(authority).read_text())
            count = rows_with_sha(value, row["sha256"])
            checks.append({"id": row["id"], "kind": "selected SHA occurrence in old authority metadata only", "occurrences": count, "differences": [] if count else ["SHA not found"]})
    main = MAIN.read_text()
    tags = re.findall(r"\\tag\{(BLC[0-9]+)[^}]*\}", main)
    expected = ["BLC" + str(i) for i in range(1, 31)]
    checks.append({"kind": "main display labels only, not mathematics", "actual": tags, "differences": [] if tags == expected else ["label list"]})
    selfcheck = (BASE / "analytic-selfcheck.md").read_text()
    coverage = re.findall(r"(?m)^\| (BLC[0-9]+) \|", selfcheck)
    checks.append({"kind": "selfcheck coverage labels only", "actual": coverage, "differences": [] if coverage == expected else ["coverage list"]})
    request = (BASE / "complete-independent-review-request.md").read_text()
    groups = re.findall(r"(?m)^([0-9]+)\. \*\*", request)
    checks.append({"kind": "request group labels only", "actual": groups, "differences": [] if groups == [str(i) for i in range(1, 11)] else ["request list"]})
    differences = [row for row in checks if row["differences"]]
    return {"checked_utc": now(), "actor": "/root/main_frontier_audit", "checks": checks, "check_count": len(checks), "difference_count": len(differences), "scope": "Self-written metadata only. No mathematical test, received helper execution, transitive replay, source-body reading or independent vote is inferred."}


def resident_paths():
    paths = sorted(p for p in BASE.rglob("*") if p.is_file() and p.name != "candidate-freeze.json")
    if any(not p.resolve().is_relative_to(BASE.resolve()) for p in paths):
        raise RuntimeError("Resident path escapes new directory")
    return paths


def freeze():
    if (BASE / "candidate-freeze.json").exists():
        raise RuntimeError("Candidate freeze already exists")
    verification = direct_verification()
    if verification["difference_count"]:
        raise RuntimeError("Source/label differences remain")
    if not (BASE / "final-readback.md").exists():
        raise RuntimeError("Final author readback record missing")
    objects, anchors = old_objects()
    residents = resident_paths()
    external = sorted({Path(r["absolute_path"]) for r in objects + anchors if not Path(r["absolute_path"]).is_relative_to(BASE)})
    bindings = []
    for path in residents + external:
        row = identity(path)
        row["binding_class"] = "resident" if path.is_relative_to(BASE) else "external exact old source/authority"
        bindings.append(row)
    value = {
        "kind": "BLC-v1 immutable author candidate. No independent verdict.",
        "frozen_utc": now(),
        "sole_new_proof_author": "/root/main_frontier_audit",
        "root_role": "Question and public-source metadata only; zero new proof or repair.",
        "main": identity(MAIN),
        "display_labels": ["BLC" + str(i) for i in range(1, 31)],
        "source_objects": len(objects),
        "old_identity_anchors": len(anchors),
        "resident_bound_count": len(residents),
        "external_bound_count": len(external),
        "bound_count": len(bindings),
        "resident_file_count_including_this_freeze": len(residents) + 1,
        "resident_relative_paths_excluding_freeze": [str(p.relative_to(BASE)) for p in residents],
        "bindings": bindings,
        "freeze_time_direct_verification": {"checked_utc": verification["checked_utc"], "check_count": verification["check_count"], "difference_count": 0},
        "scope": "All candidate displays, unnumbered proofs, request, roles, actual source reading and execution are included. Earlier locators and all external objects remain unchanged. Original problem OPEN.",
        "limits": "No mathematical program, received-helper execution, new ancestor review ticket, root proof contribution, positive actual J or positive selected mass is claimed.",
    }
    write_new("candidate-freeze.json", value)
    return {"freeze": identity(BASE / "candidate-freeze.json"), "main": identity(MAIN), "bound_count": len(bindings), "resident_bound_count": len(residents), "external_bound_count": len(external)}


def frozen_readback():
    path = BASE / "candidate-freeze.json"
    value = json.loads(path.read_text())
    differences = []
    for row in value["bindings"]:
        actual = identity(row["absolute_path"])
        wrong = [key for key in KEYS if actual[key] != row[key]]
        if wrong:
            differences.append({"path": row["absolute_path"], "fields": wrong})
    expected = value["resident_relative_paths_excluding_freeze"]
    actual_paths = [str(p.relative_to(BASE)) for p in resident_paths()]
    if expected != actual_paths:
        differences.append({"kind": "resident fileset"})
    return {
        "readonly_checked_utc": now(), "bound_count": len(value["bindings"]),
        "resident_file_count_including_freeze": len(actual_paths) + 1,
        "difference_count": len(differences), "differences": differences,
        "freeze": identity(path), "main": identity(MAIN),
        "current_written_documents": [identity(BASE / name) for name in [
            "complete-independent-review-request.md", "analytic-selfcheck.md", "source-reading-and-contributions.md",
            "source-reading-register.json", "execution-and-failure-notes.md", "final-readback.md", "metadata-verification.json"]],
        "scope": "All current bindings and resident fileset rehashed read-only; no source rereading, deep replay, mathematical validation or independent vote."
    }


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "register":
        write_new("source-reading-register.json", source_register())
        print(json.dumps(identity(BASE / "source-reading-register.json"), ensure_ascii=False))
    elif mode == "verify":
        result = direct_verification()
        write_new("metadata-verification.json", result)
        print(json.dumps({"check_count": result["check_count"], "difference_count": result["difference_count"], "record": identity(BASE / "metadata-verification.json")}, ensure_ascii=False))
        if result["difference_count"]:
            raise SystemExit(1)
    elif mode == "freeze":
        print(json.dumps(freeze(), ensure_ascii=False))
    elif mode == "readback":
        print(json.dumps(frozen_readback(), ensure_ascii=False))
    else:
        raise SystemExit("Expected register, verify, freeze or readback")
