# Zero geometry handoff and peer review

Ising 3.3.9, batch 04. Author: `zero_geometry`. Date: 2026-10-09, Asia/Shanghai. Read-only checkpoint: `3a3508a4335e81173eb42b3517cce6b2e4fddad2`.

The root `AGENTS.md`, own `ENTRY.md`, `input/problem.md`, and `input/README.md` were read in full. `AGENTS2.md` was not read. No peer file, old proof, branch, forum or remote reference was modified. The new manuscript is [zero-geometry.md](../work/zero-geometry.md).

## 1. Main finite interface

For the actual zero-field physical FK law of a finite free source, retaining any edge-measurable collection of clusters gives a genuine martingale projection. If \(X\) is the original variance-one source and \(Z\) the retained signed-cluster sum,
\[
 E[X\mid Z]=Z,\qquad r=E(X-Z)^2
   =E\sum_{\text{discarded }C}a_C^2.
\]
The manuscript proves
\[
 |\varphi_X(t)-E\prod_{\text{retained }C}\cos(t a_C)|\le t^2r/2,
 \qquad |Ee^{zX}-Ee^{zZ}|\le|z|\sqrt r\,e^{(\operatorname{Re}z)^2},
\]
and applies the already reviewed stop-loss proof to obtain
\(0\le EX^4-EZ^4\le\Psi(r)\).

For the largest cluster, the auxiliary transform is \(E\cos(t A)\) and \(r=1-EA^2\). Combining with batch-03 boundary error \(\delta\) yields the same-box sufficient sign condition
\[
 E\cos(t A)+t^2(\delta+r/2)<0.
\]
The full retained-cluster version and the fourth certificate are ZG9–ZG10. No Lee–Yang property is asserted for the auxiliary projected observable. The cluster selection must be independent of its colors, conditional on the physical graph.

## 2. Necessary mass and sufficient phase payment

The direct physical FK cosine product yields, for \(0<\alpha<\pi/2\),
\[
 \varphi_X(t)\ge e^{-c_\alpha t^2}-2P(A>\alpha/|t|),
 \qquad c_\alpha=-\log(\cos\alpha)/\alpha^2.
\]
Thus a zero at \(t\le T\) forces
\(P(A>\alpha/T)\ge e^{-c_\alpha T^2}/2\).
This is necessary only. A separate phase-band condition, ZG15–ZG17, pays the favorable negative product, the nonnegative small-phase product, and all exceptional configurations with their actual probabilities. No positive difference is proved for the original critical cubes.

## 3. Exact connected-path calibration

For source \(\sigma_0+\sigma_\ell\) on a connected nearest-neighbor path at any fixed \(J>0\), set \(c=(\tanh J)^\ell\). Direct bond independence gives
\[
 V=2(1+c),\quad
 \varphi(t)=(1-c)/2+(1+c)\cos(2t/\sqrt V)/2.
\]
Its first normalized zero tends to \(\pi/\sqrt2\), its fourth deficit tends to one, and every finite zero is simple, but its global negative depth is exactly \(c\to0\). Adding weight \(\ell^{-2}\) at every interior vertex retains the same compact entire limit with strictly positive source weights everywhere. This is an exact finite-graph obstruction to deriving a uniform negative margin from bounded simple zeros. It is not a cubic critical-source counterexample.

This sharpens the earlier two-independent-spin even-zero warning by preserving connectedness and fixed positive nearest-neighbor coupling throughout. The baseline already proves actual connected positive-source simplicity with support-dependent constants; that is credited and is not claimed anew.

## 4. Exact overlap: Ising 3.3.7 Gaussian FK compensation

During this investigation the same near-critical Curie–Weiss family was independently found. Root immediately identified its exact overlap with peer commit `7748a22fddd5b49ce5d45ba91031aa1125e97a49`, and further development as a new counterexample was stopped. The following complete pinned texts were then read:

| File | Git blob | Review scope |
| --- | --- | --- |
| Ising 3.3.7 `work/mean-field-cancellation.md` | `e31e8b8ca5eae064d11e44ce64a80f9ff09e2184` | Complete binomial proof; Gaussian domination, Riemann mesh, quartic correction and actual variance renormalization checked. |
| Ising 3.3.7 `work/cluster-stein.md` | `7719d98be73535d7c7c001197adbba883947cdf3` | Complete text read; finite FK identities and Gaussian compensation C17–C26 independently reconstructed. The heat-bath endpoint S42 and infinite FK completion are not adopted premises. |
| Baseline `work/local-lee-yang-response.md` | `bc0b49c9bae37464bab9ce40a2b45bfe0979f885` | Complete text read; multiaffine Rayleigh reduction, edge insertion algebra, pinned-amplitude erasure and resulting source-dependent simplicity constants checked. |

All three pins are at checkpoint `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. No peer modification was made.

The adopted Curie–Weiss regime has \(J_n=(1-n^{-\gamma})/n\), \(1/3<\gamma<1/2\). Its normalized magnetization Gaussianizes, while largest physical FK mass tends to \(|Z_0|\), \(E\sum a_C^4\to3\), and \(\operatorname{Var}\sum a_C^2\to2\). Thus it exactly saturates the fourth compensation cost and rules out a graph-uniform positive Binder consequence from macroscopic physical FK mass.

### Independent reconstruction details

The scaled Hubbard integral ZG19 proves locally uniform convergence of the actual normalized entire MGF, with dominating integrand \(e^{-v^2/2+T|v|+T^2/2}\). This supplies zero escape directly, without using the conclusion \(K_n\to0\) as a premise. The same argument works for general \(\epsilon_n\downarrow0\) with \(n\epsilon_n^2\to\infty\) and \(n\epsilon_n^3\to0\); this modest scope extension is not a new obstruction mechanism.

The peer's ER input is Ding–Kim–Lubetzky–Peres 0906.1839v2, via young-giant contiguity. The present review independently obtains exactly the needed giant-size statement from the simpler primary Bollobás–Riordan 1207.6209v1, Theorem 1. Its complete eight-page proof was read. The hypotheses \(\eta\to0\), \(N\eta^3\to\infty\) are verified uniformly on every magnetization band \(a\le |M|/\sqrt V\le b\). Uniformity follows by deterministic-sequence contradiction, not by an unstated uniform version of the theorem.

After \(L^+_n/\sqrt V-|X_n|\to0\), the exact identity \(E Q_n=1\), conditional Jensen \(EQ_n^k\le EX_n^{2k}\), and the Gaussian moment bound make the unselected squared mass vanish in every fixed \(L^r\). This step pays all remaining components; no minority-graph theorem or moment transfer through contiguity is needed. The adopted finite compensation conclusion passes this independent review. No correction was found.

The current branch did not rerun the peer's passed exact checks; the remaining issue was its asymptotic proof/source transfer, which was reviewed analytically instead.

## 5. Source record

1. **Bollobás–Riordan**, *A simple branching process approach to the phase transition in \(G_{n,p}\)*, arXiv:1207.6209v1, dated 26 July 2012. Retrieved as `https://arxiv.org/pdf/1207.6209`, tool reference `turn161view0`. All 397 extracted lines / eight pages read, including Lemmas 2–5 and the Theorem 1 sprinkling proof. Adopted only the weakly supercritical giant size in ZG21–ZG22.
2. **Jiang–Newman**, *Thermodynamic limit of the first Lee–Yang zero*, arXiv:2210.03602v2, dated 19 October 2022. Retrieved as `https://arxiv.org/pdf/2210.03602`, tool reference `turn139view0`. Model, Theorem 1 and Proposition 2 through equations (25)–(32) inspected. The susceptibility-to-zero bound remains unnormalized and supplies no amplitude; this repeats the already recorded limitation, not a new accepted theorem. Higher-Ursell coupling monotonicity is not adopted.
3. **Hou–Jiang–Newman**, *Motion of Lee–Yang zeros*, arXiv:2208.00917v1, dated 1 August 2022, retrieved as `https://arxiv.org/pdf/2208.00917`, tool references `turn139view1`, `turn144view0`, `turn144view1`; title/author/version checked at `turn170view0`. Proposition 1 and its reference to Nishimori–Griffiths were inspected. The original cited proof was not available through the attempted DOI/publisher retrieval; no unverified weighted extension is used.
4. **Nishimori–Griffiths**, *Structure and motion of the Lee–Yang zeros*, J. Math. Phys. 24 (1983), 2637–2647, DOI `10.1063/1.525638`. The DOI and direct publisher page returned Internal Error (`turn147view1`, `turn148view0`). Nishimori's author bibliography confirmed the citation (`turn147view0`, `turn148view1`) but supplied only the DOI. Search also surfaced an erratum reference, so a full original-paper adoption would need that checked as well. This theorem is not a premise of the accepted finite interface or path calculation.
5. Broad primary-domain searches for current 3D critical FK/Lee–Yang input found numerical/bootstrap material or irrelevant results, not an adopted original-model positive amplitude. This is a bounded search outcome, not a theorem-nonexistence claim. The old Newman/Shlosman retrieval failures were not repeated.

The new written proof files owned by this branch are this handoff, the linked manuscript, and the supplementary [work/zero-boundary-transfer.md](../work/zero-boundary-transfer.md). The supplementary polynomial Binder-boundary corollary credits root for the derivation and zero_geometry for the explicit constant check and complete write-up; root's subsequent check is a collaborator review, not an independent review of root's own derivation. No numerical calculation is necessary for the stated elementary projection and path identities. The finite tests from older batches were not repeated.

## 6. Remaining obligation

The retained-cluster cosine transform or fourth moment must be controlled in actual growing finite free critical cubes, with its discarded-variance cost and the existing same-box boundary cost paid simultaneously. Merely locating some finite zero, observing a large FK cluster, or applying thermodynamic pinching remains insufficient. No scale-uniform positive amplitude or full conformal-limit claim is made.
