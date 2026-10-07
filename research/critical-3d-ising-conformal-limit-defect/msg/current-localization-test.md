# Localized current test

Research date: 2026-10-08. The localized inequality tested here was subsequently proved by switching, source monotonicity, a parity identity, and pinned-spin GHS; see [the canonical proof](../work/current-localization.md). The exact finite checks below supplement that proof and are not used by it. No counterexample appeared in the bounded search.

## Tested statement

For a finite zero-field Ising ferromagnet with nonnegative couplings, let \(a,b,c,d,z\) be distinct, with \(G_{ab}G_{cd}>0\). Under two independent currents with source sets \(\{a,b\}\) and \(\{c,d\}\), define

\[
E_z=\{a,b,c,d,z\text{ belong to one component of }n_1+n_2\}.
\]

The tested inequality is

\[
\boxed{\mathbf P^{ab,cd}(E_z)\ge
\frac{G_{az}G_{bz}G_{cz}G_{dz}}{G_{ab}G_{cd}}.}
\tag{1}
\]

The earlier one-pivot allocation bound replaces \(E_z\) by the event that the four sources are connected, without requiring that component to contain \(z\). The new proof establishes the additional localization in (1).

## Exact arithmetic

The authoritative [checker](../work/current-localization-check.py) and [result](../work/current-localization-check.json) use no floating-point comparison. Write \(e^{K_e}=P_e/Q_e>1\), with positive integers \(P_e,Q_e\). After multiplication by \(D_e=2P_eQ_e\), the current-edge categories have integer weights

\[
\begin{array}{c|ccc}
\text{category}&0&\text{positive even}&\text{odd}\\\hline
\text{weight}&2P_eQ_e&(P_e-Q_e)^2&P_e^2-Q_e^2.
\end{array}
\tag{2}
\]

Only odd edges contribute to the source boundary; both positive categories contribute to connectivity. Summing categories produces the exact current-support distribution for every source set. A subset-zeta transform computes the union distribution of two supports by OR convolution. This uses \(3^{|E|}\) one-current category configurations and \(O(|E|2^{|E|})\) work for each pairing, instead of enumerating \(9^{|E|}\) current pairs.

Let \(L=\prod_eD_e\), let \(\widehat Z_S=LZ_S\) be the scaled current partition sums, and let \(\widehat W=L^2W\) be the scaled unnormalized weight of \(E_z\) with sources \(ab,cd\). Since \(G_{ij}=Z_{ij}/Z_\varnothing\), (1) is exactly

\[
\boxed{\widehat W\,\widehat Z_\varnothing^2
\ge\widehat Z_{az}\widehat Z_{bz}
\widehat Z_{cz}\widehat Z_{dz}.}
\tag{3}
\]

The code also verifies nonnegativity of every computed union weight and that those weights sum to \(\widehat Z_{ab}\widehat Z_{cd}\). On five vertices, \(E_z\) is full union connectivity. On six vertices, the extra unmarked vertex may lie outside the marked component; the checker imposes only the stated five-terminal event.

## Recorded scope

The completed primary run checked:

* All \(728\) connected labelled simple graphs on five vertices, with \(4\) through \(10\) edges, at each uniform value \(e^K\in\{6/5,3/2,2,5\}\): \(2,912\) models.
* \(1,000\) seeded heterogeneous five-vertex models, with the edge parameters drawn from \(\{101/100,6/5,3/2,2,3,5,20\}\).
* \(500\) seeded heterogeneous connected six-vertex models with \(6\) through \(10\) edges, using the same parameter set and one unmarked vertex.

Every model was tested for all five choices of \(z\) among the marked vertices and all three source pairings. The total is **\(4,412\) models and \(66,180\) inequalities, with no negative exact difference**. The smallest ratio was exactly one, attained by a star. The random seed is \(81723\). The recorded invocation is

```text
uv run research/critical-3d-ising-conformal-limit-defect/work/current-localization-check.py --max-edges 10 --random-cases 1000 --internal-cases 500
```

The tested script SHA-256 is `b7479e6ed5acb596304d4da944e2f2a001ec3e501ba6a9fc3216787aedd17e4d`; it is also recorded in the result JSON. The completed execution used terminal session `82143` and returned exit code zero. These counts describe only the stated finite parameter choices and samples, not all positive couplings on those graphs.

An [independent audit](current-localization-audit.md) derives the partitions by integer spin summation and reconstructs the marked connectivity event by component recursion. This is independent of the categorical-current enumeration and OR convolution. It confirms the normalization and supplies its own separately stated exact finite checks.

## Proof status

Ordinary switching identifies the right side of (1) with

\[
\mathbf P^{ab,\varnothing;cd,\varnothing}
\bigl(z\in\mathcal C_{n_1+n_2}(a)
\cap\mathcal C_{n_3+n_4}(c)\bigr).
\tag{4}
\]

Equation (1) therefore compares a localized two-current event with a four-current event. A direct color switch preserves the total union, but it need not preserve connectivity in the two retained colors; that observation alone does not prove the comparison. General positive association of double-current events is not assumed.

The [proof handoff](current-localization-proof.md) points to the complete argument for (1). Its key additional step applies source monotonicity to three single-vertex connection events and uses parity to turn their sum into the probability that all four relevant sources belong to the pivot component. The localized theorem is an actual finite-model result. Turning its weighted occupation lower bound into a nonvanishing fourth-cumulant bound still requires an upper estimate on the conditional occupation of a collision cluster. No bulk non-Gaussianity is claimed.
