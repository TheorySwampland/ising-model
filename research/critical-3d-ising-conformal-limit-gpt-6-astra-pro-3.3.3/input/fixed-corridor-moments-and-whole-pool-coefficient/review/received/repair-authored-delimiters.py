"""Repair only this author's unfrozen Markdown transport delimiters; no mathematics."""
from pathlib import Path
import json
from datetime import datetime, timezone

root = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-qsr-original-pool-response-route")
path = root / "fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md"
assert not (root / "candidate-freeze.json").exists()
original = path.read_text()
out = []
display = False
repairs = []
for lineno, line in enumerate(original.splitlines(keepends=True), 1):
    stripped = line.strip()
    if stripped == r"\[":
        display = True
        out.append(line)
        continue
    if stripped == r"\]":
        display = False
        out.append(line)
        continue
    if display:
        out.append(line)
        continue
    at = 0
    revised = ""
    while at < len(line):
        if line[at] != "(":
            revised += line[at]
            at += 1
            continue
        end, depth = at + 1, 1
        while end < len(line) and depth:
            if line[end] == "(":
                depth += 1
            elif line[end] == ")":
                depth -= 1
            end += 1
        assert depth == 0, (lineno, line)
        body = line[at + 1:end - 1]
        if body.endswith("\\"):
            body = body[:-1]
        revised += "$" + body + "$"
        repairs.append({"line": lineno, "old": line[at:end], "new": "$" + body + "$"})
        at = end
    out.append(revised)
revised = "".join(out)
literal = [
    (r"\mathcal H_{,2^{\gamma-3/2}H_D,\gamma}", r"\mathcal H_{2^{\gamma-3/2}H_D,\gamma}"),
    (r"p_{\rm D}^{,p}", r"p_{\rm D}^{p}"),
    (r"G_{ax}^{,t}G_{by}^{,t}", r"G_{ax}^{t}G_{by}^{t}"),
]
for old, new in literal:
    assert revised.count(old) == 1, old
    revised = revised.replace(old, new)
path.write_text(revised)
(root / "prefreeze-delimiter-repair.json").write_text(json.dumps({
    "utc": datetime.now(timezone.utc).isoformat(),
    "actor": "/root/main_frontier_audit",
    "kind": "unfrozen authored Markdown transport repair only",
    "cause": "Non-raw JavaScript string consumed inline delimiter and thin-space backslashes.",
    "inline_pairs": repairs,
    "literal_display_spacing_repairs": [{"old": a, "new": b} for a, b in literal],
    "math_evaluation": False,
    "old_objects_changed": False,
}, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"inline_pairs": len(repairs), "literal_repairs": len(literal), "LF": revised.count("\n")}))
