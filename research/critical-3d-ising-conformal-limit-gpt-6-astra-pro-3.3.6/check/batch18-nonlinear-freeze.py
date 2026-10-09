"""Authenticate read sources and freeze the new B18 nonlinear manuscript.

This program performs no mathematical theorem test or numerical experiment.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


UNIT = Path(__file__).resolve().parents[1]
REPO = UNIT.parents[1]
SCRATCH = REPO.parent
MAIN = UNIT / "work/batch18-nonlinear-domain-response.md"
DEVELOPMENT = UNIT / "msg/batch18-nonlinear-development.md"
SOURCE = UNIT / "input/batch18-nonlinear-source.json"
REPORT = UNIT / "check/batch18-nonlinear-authentication.json"
FREEZE = UNIT / "input/batch18-nonlinear-author-freeze.json"
PRIMARY = SCRATCH / "batch18-nonlinear-primary-reader.json"
SCRIPT = Path(__file__).resolve()


def ident(path: Path, include_text: bool = False) -> dict:
    body = path.read_bytes()
    result = {
        "path": str(path.relative_to(REPO)) if path.is_relative_to(REPO) else str(path),
        "utf8_bytes": len(body),
        "lf": body.count(b"\n"),
        "cr": body.count(b"\r"),
        "terminal_lf": body.endswith(b"\n"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(body)).encode("ascii") + b"\0" + body
        ).hexdigest(),
    }
    text = body.decode("utf-8")
    if include_text:
        result["text"] = text
    return result


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


local_paths = [
    REPO / "AGENTS.md",
    UNIT / "ENTRY.md",
    UNIT / "input/problem.md",
    UNIT / "input/README.md",
    UNIT / "work/batch17-boundary-certificate-cost.md",
    UNIT / "msg/batch17-review-boundary-certificate.md",
    UNIT / "work/batch16-magnetic-crossover-boundary.md",
    UNIT / "msg/batch16-review-magnetic-crossover.md",
    UNIT / "work/batch15-spatial-magnetic-response.md",
    UNIT / "msg/batch15-spatial-magnetic-response-review.md",
    UNIT / "work/batch13-spatial-current-domain.md",
    UNIT / "msg/batch13-spatial-current-domain-review.md",
]
expected_main_sha256 = {
    "batch17-boundary-certificate-cost.md": "a4d89c40b2f0ba345e7528a24b472c9a66f68573db533a368afb5b0730612983",
    "batch16-magnetic-crossover-boundary.md": "dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3",
    "batch15-spatial-magnetic-response.md": "0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16",
    "batch13-spatial-current-domain.md": "3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1",
}
local_sources = []
for path in local_paths:
    obj = ident(path, include_text=True)
    obj["semantic_read_scope"] = "Complete current local UTF-8 body."
    if path.name in expected_main_sha256:
        assert obj["sha256"] == expected_main_sha256[path.name], path.name
        obj["designated_review_main_binding_matches"] = True
    local_sources.append(obj)

primary = ident(PRIMARY)
primary["semantic_read_scope"] = (
    "Reader's displayed lines 0 through 454: model and field conventions, "
    "Theorem 1.2, Corollaries 1.4–1.5, and nearest-neighbor application. "
    "The complete 33-page proof was not read for this branch."
)
primary["url"] = "https://www.unige.ch/~duminil/publi/Ising3d.pdf"
primary["tool_ref"] = "turn309view0"
primary["identity_scope"] = (
    "Exact serialized tool receipt saved in scratch, not the original full PDF."
)
primary["status"] = "Successful single primary open; selected statement-and-scope adoption."

read_history = [
    {
        "operation": "Root AGENTS read",
        "shell_result": "7d324f",
        "scope": "Complete; AGENTS2 not read.",
    },
    {
        "operation": "Five independent required reads in one display",
        "shell_results": ["e498ca", "5c2389", "6c0b6e", "3aacdf"],
        "scope": (
            "ENTRY, problem and input README complete. Combined display truncated "
            "during BC bodies; BC main/review not counted complete from this display. "
            "The review result identifier was not separately visible."
        ),
        "display_failure": True,
        "shell_failures": 0,
    },
    {
        "operation": "Separate BC main and separate BC review",
        "shell_results": ["14593b", "335b0e"],
        "scope": "Both complete; all BC1–BC35 and complete review read.",
    },
    {
        "operation": "MC main plus filename routing",
        "shell_results": ["4d7a5f", "b9ca74"],
        "scope": "MC main complete; rg result routes filenames only.",
    },
    {
        "operation": "MC review, MR main and MR review combined",
        "shell_results": ["ac6758", "0060ce"],
        "scope": (
            "MC review complete. MR main display truncated and MR review item omitted; "
            "neither MR body counted complete here. Omitted result identifier unavailable."
        ),
        "display_failure": True,
        "shell_failures": 0,
    },
    {
        "operation": "Separate MR main and review recovery",
        "shell_results": ["ebd63e", "da2999"],
        "scope": "Both complete; all MR1–MR25 and full review read.",
    },
    {
        "operation": "Separate SD main and review",
        "shell_results": ["a43b95", "253164"],
        "scope": "Both complete; all SD1–SD35 and full review read.",
    },
    {
        "operation": "New-main formatting inspection and uv version",
        "shell_results": ["9fe599", "fa9940"],
        "scope": (
            "Partial structural read of the newly authored main, not an independent review. "
            "Three qquad escaping defects and fixed-domain remainder notation corrected before freeze."
        ),
    },
]

source_record = {
    "title": "B18 nonlinear branch source and execution record",
    "author": "/root/b18_nonlinear",
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "coordinator_supplied_frozen_main": "21ef5526a928359cec59b66170d99004c56966b8",
    "coordinator_supplied_latest_published_unit": "21277f0b6d197d5035ccc7b6703dc06f89cfd48e",
    "remote_verification_scope": (
        "No new remote tree fetch by this author. Local mirror supplied by coordinator; "
        "actual local bytes authenticated below."
    ),
    "read_history": read_history,
    "local_sources": local_sources,
    "fresh_primary": primary,
    "peer_adoption": (
        "No fresh peer-unit theorem adopted. Prior MC/BC attribution and their "
        "historical peer version qualifications are retained through complete local bodies."
    ),
    "formation_communications": [
        (
            "Author reported C_S <= lambda_R W_S and C_S - B_L(S) <= C_R - B_L, "
            "the r^{-3} profile, and the extension to actual realized coefficients before root input."
        ),
        (
            "Author then reported H elasticity 3+y, Gaussian near-retention interpolation, "
            "same-current optimized comparison, and full nonlinear recovery before root suggestion."
        ),
        (
            "Root independently suggested full-source nonlinear recovery and incorrectly extrapolated "
            "the completed-box limit to ordinary M_S for arbitrary S."
        ),
        (
            "Author immediately distinguished completed boxes, whose limit is the full-lattice "
            "response tilted by h X_S with variance tilde C_S, from native S boxes whose limit is M_S."
        ),
        (
            "Root agreed to retain the distinction, recognized the author's earlier full-source "
            "discovery, and assigned future independent review to three_source. "
            "These communications are formation, not independent review."
        ),
    ],
    "execution_census_through_author_freeze": {
        "functions_exec_invocations_including_this_freeze": 17,
        "exec_command_invocations_including_this_freeze": 20,
        "exec_command_read_routing_format_or_version": 19,
        "python_structural_authentication_archive_freeze_runs": 1,
        "apply_patch_invocations": 4,
        "clock_reads": 1,
        "primary_web_opens": 1,
        "display_truncation_events_recovered": 2,
        "failed_shell_commands": 0,
        "failed_primary_retrievals": 0,
        "mathematical_checker_runs": 0,
        "symbolic_algebra_runs": 0,
        "graph_enumerations": 0,
        "parameter_scans": 0,
        "numerical_quadratures": 0,
        "stochastic_simulations": 0,
        "old_mathematical_tests_rerun": 0,
    },
    "freeze_command": (
        "uv run --no-project python "
        "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/"
        "check/batch18-nonlinear-freeze.py"
    ),
}
write_json(SOURCE, source_record)

main_text = MAIN.read_text(encoding="utf-8")
tags = [int(x) for x in re.findall(r"\\tag\{NR(\d+)\}", main_text)]
assert tags == list(range(1, 42)), tags
assert re.search(r"(?<!\\)qquad", main_text) is None
assert not any(ord(c) < 32 and c not in "\n\t" for c in main_text)
for path in [MAIN, DEVELOPMENT, SOURCE, SCRIPT]:
    obj = ident(path)
    assert obj["cr"] == 0 and obj["terminal_lf"], path

report = {
    "status": "STRUCTURAL_AUTHENTICATION_COMPLETE",
    "mathematical_review": "Not performed by this program.",
    "new_main_equation_tags": tags,
    "complete_local_bodies_authenticated": len(local_sources),
    "four_prior_main_review_bindings_match": True,
    "read_truncations_recorded_and_recovered": 2,
    "python_execution_number": 1,
    "objects": [ident(path) for path in [MAIN, DEVELOPMENT, SOURCE, SCRIPT]],
}
write_json(REPORT, report)

freeze = {
    "title": "B18 nonlinear author freeze",
    "author": "/root/b18_nonlinear",
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "status": "Complete author manuscript; awaiting separate complete nonparticipant review.",
    "original_problem_status": "OPEN",
    "review_independence_boundary": (
        "Root supplied nonlinear formation messages and is not an independent reviewer of this object. "
        "No designated nonparticipant review is asserted by this freeze."
    ),
    "main": ident(MAIN, include_text=True),
    "development": ident(DEVELOPMENT, include_text=True),
    "supporting_objects": [ident(path) for path in [SOURCE, SCRIPT, REPORT]],
    "scope": (
        "All NR1–NR41, every proof and unnumbered consequence, original full Gaussian/source variance, "
        "all real R, ordinary finite-domain spins, original one-vacuum-current S_n, "
        "completed/native nonlinear distinction, and all stated limitations."
    ),
    "execution_census": source_record["execution_census_through_author_freeze"],
}
write_json(FREEZE, freeze)
print(json.dumps({
    "status": "AUTHOR_FREEZE_WRITTEN",
    "main": ident(MAIN),
    "development": ident(DEVELOPMENT),
    "source": ident(SOURCE),
    "authentication": ident(REPORT),
    "script": ident(SCRIPT),
    "freeze": ident(FREEZE),
    "mathematical_checker_runs": 0,
    "python_execution_number": 1,
}, ensure_ascii=False, indent=2))
