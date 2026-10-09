"""Check the new coefficient-two consequence on already saved exact B17 data.

This does not rerun the spin enumeration, change the candidate, or provide an
independent mathematical proof. The theorem is the geometric-mean argument.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def parse(item):
    return F(int(item["numerator"]), int(item["denominator"]))


def encode(value):
    return {"numerator": str(value.numerator), "denominator": str(value.denominator), "decimal_display_only": float(value)}


base = Path(__file__).parent
source = base / "batch17-cactus-two-source.json"
raw = source.read_bytes()
data = json.loads(raw)
blocks = []
for item in data["block_checks"]:
    label = item["block"]
    g = parse(item["pair_correlation"])
    energy = parse(item["mixed_energy"])
    h = parse(item["H"])
    d = parse(item["D"])
    weights = [parse(value) for value in data[label + "_effective_source"].values()]
    alpha, beta = weights
    endpoint_margin = 2*(g-energy)-g*(1-g)**2
    retained_margin = 2*h-d
    exact_decomposition = g*(1-g*g)*alpha*beta*(alpha-beta)**2 + 2*endpoint_margin*alpha*alpha*beta*beta
    assert endpoint_margin > 0
    assert energy < g*g + g*(1-g*g)/2
    assert retained_margin == exact_decomposition > 0
    assert d < 2*h
    blocks.append({"block": label, "geometric_endpoint_margin": encode(endpoint_margin), "retained_margin": encode(retained_margin), "decomposition_check": "exact equality"})

whole = {key: parse(value) for key, value in data["whole"].items()}
whole_margin = 2*whole["K"]-whole["E"]-whole["D0"]
window_margin = 2*whole["K"]-parse(data["window_energy"])-whole["D0"]
assert whole_margin == sum(parse(item["retained_margin"]) for item in blocks) > 0
assert window_margin >= whole_margin
assert whole_margin == 2*whole["H"]-whole["D"]
record = {"source": source.name, "source_sha256": hashlib.sha256(raw).hexdigest(), "scope": "New coefficient-two and exact remainder assertions on the unchanged exact original-spin data of the single fixed B17 cactus.", "block": blocks, "whole_retained_margin": encode(whole_margin), "window_retained_margin": encode(window_margin), "assertion": "PASS", "nonclaim": "No universal theorem inferred from this finite example; no earlier or author enumeration rerun."}
target = Path(__file__).with_suffix(".json")
target.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"status": "PASS", "whole_retained_margin": float(whole_margin), "window_retained_margin": float(window_margin), "output": str(target)}))
