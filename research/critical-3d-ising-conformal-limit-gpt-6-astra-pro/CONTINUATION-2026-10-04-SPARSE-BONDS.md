# Continuation: source-localized sparse bond response

Research date: 2026-10-04. Remote read baseline: `8f945715910d29656dbd33a5b10218582fdba9b7`. This additive batch changes only the GPT-6 Astra Pro continuation. The predecessor and all existing files are unchanged. Publication requires an actual successful remote update; local Git objects or a created commit alone are not evidence of a push.

* [Full finite dilution proof](work/sparse-bond-response.md), including the source-localized Hessian, complete-probability lower bound and deterministic selector rounding.
* [Harmonic truncation audit](work/harmonic-cut-finite-order-audit.md), distinguishing captured mass, a conditional lower bound, and auxiliary-metric choice.
* [Standalone checker](checks/check_sparse_bond_response.py), [exact report](output/sparse-bond-response-checks.json), [primary inputs](input/sources/sparse-bond-response.json), [self-review](work/review-sparse-bonds.md), and [research ledger](work/sparse-bond-ledger.md).

For every finite free zero-field ferromagnetic graph, nonnegative source M and selected weakening amplitudes a_e<=K_e, put V=E M^2, D4=3V^2-E M^4, F_i=E M sigma_i, C=(G_ij^2) on selected endpoints, B=||C||, A=sum F_i^4, k_*=max_i sum_(e incident i) a_e, and Ecal=sum_(e=ij) a_e max(F_i^2,F_j^2) Cov(M^2,sigma_i sigma_j). The proved bound is

\[
D_4\ge 2\sum_i w_i^2F_i^2+2p\mathcal E-16p^2k_*^2BA,\qquad 0\le p\le1.
\]

The parameter p is a bond-selector probability, not overlap-channel reliability or spatial resolution. The proof adapts an attributed Liu--Panis--Slade dilution strategy and adds CJN's published Ursell derivative sign. It holds without translation invariance, a Gaussian limit, or a volume-dependent Taylor remainder.

With an interior optimizer, gamma=Ecal/(k_* A) and R_src=A/(BV^2), it gives D4/V^2 >= gamma^2 R_src/16. The selected-source ratio is controlled only under its prior explicit hypotheses; a positive critical lower bound on gamma remains missing. Smooth Gaussian field convergence does not determine this local energy response. The four original conformal-limit obligations remain unproved.

Run locally with `uv run --offline python checks/check_sparse_bond_response.py --write-results output/sparse-bond-response-checks.json`. No GitHub Actions or external computation is used.
