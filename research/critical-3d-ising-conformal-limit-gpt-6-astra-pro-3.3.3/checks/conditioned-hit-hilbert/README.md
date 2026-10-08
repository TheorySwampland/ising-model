# Exact four-cycle conditioned-hit diagnostic

Ising 3.3.3, batch 66. This directory preserves the exact author script and its frozen output, together with the independent reviewer's actual one-run receipt. The mathematical finite-model result and its restrictions are in [D](../../work/conditioned-hit-hilbert-and-disagreement.md) and its [complete independent review](../../work/review-conditioned-hit-hilbert-and-disagreement.md).

The diagnostic enumerates all 16 spin states of one four-cycle and uses exact rational arithmetic. It recovers the full connected-current coefficients by a partition-square recursion, with no occupation cutoff. There are exactly 16 parameter cases: target spin 0, hit set {1}, pin 2 outside that set, all edge tangents 1/2, pin field zero, and all signs of the other three field tangents at common magnitude 1/2 or 9/10. No case has a positive exterior-pin CL18 defect. This is an exact finite artifact check; it does not prove the general exterior-pin sign.

The author script is 4,320 bytes / 113 LF, SHA-256 `a14fa0f582a56fdd64ab5c784e0efb12772de1398fc8fa2d9501215c91bd0c80`. Its output is 6,658 bytes / 254 LF, SHA-256 `cfd767cdc081bdebea2e10991b6de07898b48112012640c0e4874886575c635b`. The independent reviewer ran one copied script and obtained byte-identical output; root inspected the whole script/output and performed no further run.

## Reproduction

The exact script writes `local-concavity-output.json` beside itself and contains no freeze guard. To preserve published artifacts, copy it to a new temporary directory before running. From the repository root:

```bash
D_DIAGNOSTIC_DIR=$(mktemp -d)
cp research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/checks/conditioned-hit-hilbert/check-local-concavity.py "$D_DIAGNOSTIC_DIR/"
uv run --no-project python -B "$D_DIAGNOSTIC_DIR/check-local-concavity.py"
sha256sum "$D_DIAGNOSTIC_DIR/local-concavity-output.json"
```

The expected SHA-256 is the output hash above. The script's mathematical content is unchanged from the reviewed frozen author copy. The [execution receipt](execution-receipt.json) records the independent reviewer's actual command, time, exit code, and equality check. The [source audit](../../input/conditioned-hit-hilbert-source-audit.md) distinguishes this finite diagnostic from the proof and the remaining infinite-model question.
