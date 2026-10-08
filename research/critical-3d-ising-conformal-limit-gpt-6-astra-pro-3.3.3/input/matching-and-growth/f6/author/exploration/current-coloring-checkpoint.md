# Fixed-total three-current checkpoint for the six-point candidate

2026-10-08 UTC. Author-side exploration by transport_review. This follows the earlier `four-point-status.md`; its statements that zero mathematical programs had been run describe its earlier checkpoint. **This later checkpoint has one actual mathematical program execution**, the single fixed K3,3 coefficient probe recorded below. That execution changes none of the SP/T3 frozen objects or their historical zero-program records.

Let S be six distinct formal source vertices and M0 a chosen perfect matching. Write Z_A for the factorial-current partition sum with boundary A; the spin correlation is Z_A/Z_0. The unproved general candidate is

\[
 U_6(S)\le 2\sum_{M\cap M_0=\varnothing}
                 \prod_{e\in M}G_e.
\tag{CC1?}
\]

The right side contains eight matchings. A larger graph-independent constant would also serve the stated source-budget route. No general graph proof or physical counterexample is supplied here. Nonnegative smearing of the two source positions remains part of the intended application; zero couplings and repeated formal labels cannot be dropped from a final proof.

For a fixed total integer multigraph N with boundary S, distinguish all edge copies and allocate each copy one of three current colors. Define A as the number of colorings with boundaries (S,empty,empty); B_e as the count with (e,S minus e,empty); and C_M as the count with the three pairs of M assigned to the three colors in a fixed order. Color permutations show that the canonical ordering in C_M does not affect its value. Factorial-current expansion then gives the exact coefficient

\[
 [N]\,Z_0^3U_6=A-\sum_{|e|=2}B_e+2\sum_M C_M=:R_N.
\tag{CC2}
\]

Here [N] denotes the coefficient after dividing out the common positive monomial weight product J_e^{N_e}/N_e!. Parallel copies are counted separately. For a general graph, self-loops contribute no boundary and must be included consistently in every sector. The present finite probe has neither parallel copies nor self-loops.

Consequently the fixed-reference coefficient sought by a coefficientwise proof is

\[
 [N]\,Z_0^3(2D_{M_0}-U_6)
 =\sum_e B_e-A-2\sum_{M:\,M\cap M_0\ne\varnothing}C_M.
\tag{CC3}
\]

This is a stronger route than the physical inequality: failure of CC3's sign on one N would not by itself give a negative fully summed physical expression.

Equivalently classify all colorings with disjoint source boundaries by block sizes 6, 4+2 and 2+2+2. Their total counts are N6=3A, N42=6 sum B_e, and N222,bad=6 sum_bad C_M. Thus the precise proposed coloring inequality is

\[
 N_{42}\stackrel{?}{\ge}2N_6+2N_{222,\mathrm{bad}}.
\tag{CC4?}
\]

An unsupported assertion that the total multigraph is connected does not prove this inequality. Switching must preserve the selected two-color total on which its path depends; connectivity that uses all three colors cannot silently be substituted. Likewise, arbitrary-color-constraint induction cannot be used without proving its preserved constraint class. These are relevant boundaries from the prior TC restricted-switch and CJN audits.

## One targeted exact coefficient probe

The preserved code `check_k33_current_coefficient.py` constructs only K3,3 on vertices 0,…,5, with parts {0,1,2} and {3,4,5}, all nine total edge multiplicities equal to one. All six vertices have odd total degree and are precisely the six source vertices. It enumerates the 3^9=19,683 assignments of those nine edge copies to three colors. It rejects overlapping source boundaries, then classifies the remaining assignments by their exact boundary partition. Divisibility checks recover A, every B_e and every C_M from permutation-symmetric counts. The fifteen possible reference matchings are not fifteen physical graphs or coupling samples.

The execution was

```
uv run python sparse-revelation-fourth-order/check_k33_current_coefficient.py
```

It exited successfully and printed exactly

```
{"colorings_enumerated": 19683, "sixth_cumulant_coefficient_R": 292, "minimum_residual_coefficient": 52}
```

The full output is `k33-current-coefficient-report.json`. There are 4,413 valid disjoint-boundary assignments and 15,270 rejected assignments. A=31, sum B_e=393 and sum C_M=327, giving R_N=292. The fifteen CC3 residual coefficients are 52 for the six cross-bipartition reference matchings and 60 for the other nine. This checks CC3 only for this one nine-edge total monomial. It is neither a complete K3,3 Ising-law verification nor a general multigraph proof. No independent replay has occurred in this branch.

The earlier homogeneous-C6 argument in `four-point-status.md` is analytic and still concerns a different logical point: it disproves a uniform comparison between the old NK single-forbidden-edge majorant and the desired eight-term sum. It does not disprove CC1. new_unit_intake independently supplied additional source-level polynomial calibrations and is developing the six-leaf tree proof; those computations belong to that author's own execution ledger, not to this one run. Discussions between the two agents are author-side contributions, with no independent-review vote.

Current open task: prove CC3/CC4 with correct coloring multiplicities and switching events, find a genuine physical CC1 obstruction, or obtain a weaker direct original-source positive-thermal-response bound. A numerical or coefficient calibration alone establishes none of those alternatives.
