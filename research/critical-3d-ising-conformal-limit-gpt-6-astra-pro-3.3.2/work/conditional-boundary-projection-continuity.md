# Conditional projections and the boundary-limit passage

2026-10-07 UTC. Unit **Ising 3.3.2**, research batch 25. The statements below reconstruct two published sources, prove an elementary conditional-projection interface and an actual weak-score bound, and identify the remaining actual-model hypotheses. They do not establish the boundary Markov property of a scaling limit. No historical novelty is asserted for the Hilbert-space or smoothing lemmas. The complete non-author root reconstruction is in [the review](review-conditional-boundary-projection-continuity.md).

## 1. Exact source scope and checks

The source snapshot is **047b2744f581ba861fe41424c559588792a20d72**. Exact identities, immutable URLs and reader-specific scopes are retained in the [source index](../input/batch25-source-index.json). The following complete published files were read, including their adoption paragraphs, and their Git blob identities were recomputed from the exact UTF-8 bytes.

| Path below `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/` | Bytes | Lines | Git blob | SHA256 |
| --- | ---: | ---: | --- | --- |
| bounded-lipschitz-posterior-pruning.md | 14411 | 207 | 62bc3cac670f491badd8eb0ee1c277a9f7852b0b | 2be60ad1f5bf5edbfd6737e88580278b368d453928e02a6bcf51adb588631305 |
| spectral-posterior-corollary.md | 10673 | 141 | 29f9828ea94edb05a3bc69d2be0b2a3d9fcd03c2 | 131b217d0bd79b3b5180092f986765dfcfb1dad0fcc275be15a7de8493f63ed7 |

The shorter source identities in the adoption paragraphs refer explicitly to their earlier frozen author texts, not these full published files. There is no identity conflict.

All BL1–BL16 and PS1–PS15 were reconstructed. The finite normalized pin inequality and CR inputs are inherited from the already audited source chain; this note does not claim a fresh full reading of DSS or all SL/CR/SO proofs. A bounded local search of our own Markdown work found the existing projection-norm discussion in `input/batch24-late-fourth-attempt-intake.md` §5 and the previously known smoothing-score interface. Those discussions are credited; the present note makes the additional conditional-limit criterion and its pruning decomposition explicit.

No mathematical repair of BL or PS was found. In particular:

* BL3 couples the spins in their ferromagnetic order before taking absolute source coefficients. It allows mixed common pins and signed linear target coordinates.
* For spin-independent original mask B and deterministic retained mask T(B), conditioning additionally on B does not change the spin conditional law given `(T, sigma_T)`. The martingale comparison uses the original independent-mask law; it does not pretend that the retained indicators are independent.
* The rank-one estimate in BL5 is genuine covariance Cauchy–Schwarz. BL13 uses a finite uniform net before taking the random supremum. It therefore proves more than individual posterior-test convergence, while retaining a fixed compact target metric.
* BL's fixed polynomial posterior claim follows by clipping on a fixed compact cube, the positive coefficient envelope moment bounds, and conditional-expectation contraction. It is not a raw polynomial-degree approximation to the observation posterior.
* PS8 contains two separate upper bounds, with the correct directions. PS11 uses a quadratic-form estimate at the absolute vector rather than an entrywise-to-Loewner claim. PS15 uses the absolute coefficient envelope, not the signed target variance.

## 2. An exact criterion for conditional-projection continuity

Let `(A_n,Z_n)` converge jointly in law to `(A,Z)` on fixed Polish spaces. Let `F_n` be a sigma-field for which `Z_n` is measurable. Fix a real bounded continuous function f on the state space of A, and write

\[
m_n=E[f(A_n)\mid\mathcal F_n],\qquad
m(Z)=E[f(A)\mid Z],\qquad e=E[m(Z)^2].
\tag{CP1}
\]

No common probability space across n is assumed. Bounded continuous functions of Z are dense in `L²(Law Z)`: one may first approximate indicators in measure by continuous functions using regularity of the probability measure, then approximate bounded simple functions. Approximants to m can be clipped to the interval `[-||f||_infinity,||f||_infinity]`.

For every bounded continuous h on the state space of Z,

\[
E|m_n-h(Z_n)|^2
=E[m_n^2]-2E[f(A_n)h(Z_n)]+E[h(Z_n)^2].
\tag{CP2}
\]

The last two terms converge by joint weak convergence. Nonnegativity, followed by the supremum over h of `2E[mh]-E[h²]`, proves the automatic lower bound

\[
\liminf_n E[m_n^2]\ge e.
\tag{CP3}
\]

Define the finite nonnegative excess

\[
\Delta_f=\limsup_n E[m_n^2]-e\ge0.
\tag{CP4}
\]

Equation CP2 gives the exact variational identity

\[
\inf_{h\in C_b} \limsup_n E|m_n-h(Z_n)|^2=\Delta_f.
\tag{CP5}
\]

Thus the single additional upper bound

\[
\boxed{\limsup_n E|E[f(A_n)\mid\mathcal F_n]|^2
\le E|E[f(A)\mid Z]|^2}
\tag{CP6}
\]

is necessary and sufficient for approximation of the full conditional projection by fixed continuous functions of the declared limiting-boundary coordinates in the sense of CP5. For every sequence \(h_j\in C_b\) of bounded continuous functions, clipped to \([-\|f\|_\infty,\|f\|_\infty]\), that converges to m in \(L^2(\operatorname{Law}Z)\), CP6 gives

\[
\lim_{j\to\infty}\limsup_n E|m_n-h_j(Z_n)|^2=0.
\tag{CP7}
\]

This is a precise no-loss condition on conditional projections. It is a sufficient condition for the conditional Markov passage below; it is not asserted necessary for conditional independence itself, since information concerning A but irrelevant to D could be lost without destroying that independence.

### One side suffices for the Markov passage

Suppose `(A_n,D_n,Z_n)` converges jointly to `(A,D,Z)`, with all state spaces fixed Polish, and `A_n` and `D_n` are conditionally independent given `F_n`. If CP6 holds for f in a bounded continuous multiplicative class containing constants and generating the Borel sigma-field of A, then

\[
A\ \perp\ D\mid Z.
\tag{CP8}
\]

Indeed, for bounded continuous g and h on the D and Z spaces, conditional independence and `Z_n` measurability give

\[
E[f(A_n)g(D_n)h(Z_n)]
=E[m_n g(D_n)h(Z_n)].
\]

Replacing `m_n` by `h_j(Z_n)` costs at most `||g||_infinity ||h||_infinity` times the square root of CP7's error. At fixed j, weak convergence passes the resulting bounded continuous product. Then `j→infinity` yields

\[
E[f(A)g(D)h(Z)]=E[m(Z)g(D)h(Z)].
\]

The bounded monotone-class theorem extends the identity to the required measurable tests. No convergence of D's conditional projection is needed. This is useful because a one-sided boundary estimate would suffice, although it is presently unproved for the proposed actual Ising boundary.

## 3. What BL does and does not transfer

Work on the same n-dependent probability space with nested record sigma-fields

\[
\mathcal Z_n\subset\mathcal T_n\subset\mathcal B_n
\subset\mathcal F_n.
\tag{CP9}
\]

Here `F_n` would be a complete separating lattice boundary, `B_n` the original sparse reveal record, `T_n` its deterministic pruning, and `Z_n` any chosen function of the retained record. These inclusions require an actual construction; no continuum trace is presumed. Independent mask randomness can be added to the complete boundary sigma-field without spoiling its finite Markov property.

For any square-integrable target U, nested orthogonal projections give exactly

\[
\begin{split}
\|P_{\mathcal F_n}U-P_{\mathcal Z_n}U\|_2^2
={}&\|P_{\mathcal F_n}U-P_{\mathcal B_n}U\|_2^2\\
&+\|P_{\mathcal B_n}U-P_{\mathcal T_n}U\|_2^2
+\|P_{\mathcal T_n}U-P_{\mathcal Z_n}U\|_2^2.
\end{split}
\tag{CP10}
\]

In BL's actual critical setup, for `U=Phi(X_1,...,X_m)` and the stated absolute coefficient envelope `Z_env=sum l_k X_k^abs`, only the middle term has the proved bound

\[
\|P_{\mathcal B_n}U-P_{\mathcal T_n}U\|_2^2
\le C_\rho\alpha^2\varepsilon_n\operatorname{Var}(Z_{\rm env}).
\tag{CP11}
\]

Equivalently, the two posterior energies for B and T differ by that exact squared norm. Therefore CP6 for the original sparse record is equivalent to CP6 for the retained record whenever the right side tends to zero. This is a proved transfer of the missing criterion, not a proof that either record satisfies it.

BL's full conditional-law metric yields the same conclusion for every bounded continuous test of its fixed declared compact observable, by uniform approximation with Lipschitz functions. It also shows that any joint subsequential limit of the two random posterior measures has the same posterior measure in both coordinates. It does not show that this limiting random measure is a function of Z alone.

Both other terms in CP10 remain distinct. In particular, the finite domain Markov property applies to F, not to an arbitrary sparse reveal B. The pruning theorem's small fixed alpha regime does not provide recovery of the complete boundary posterior from B. Nor has it identified T's posterior with a finite family of continuum boundary observations. Setting `B=the whole microscopic boundary` is outside BL's calibrated row-margin regime.

## 4. A finite noisy-record route that is continuous under weak limits

There is a rigorous way to supply the otherwise missing continuity for a fixed finite coarsening. Suppose `(A_n,Z_n^{(k)})` converges jointly to `(A,Z^{(k)})`, with the latter coordinate in `R^k`. For fixed `epsilon>0`, add an independent standard Gaussian vector and set

\[
Y_{n,k,\epsilon}=Z_n^{(k)}+\epsilon\eta,
\qquad Y_{k,\epsilon}=Z^{(k)}+\epsilon\eta.
\]

For bounded continuous f,

\[
E|E[f(A_n)\mid Y_{n,k,\epsilon}]|^2
\longrightarrow E|E[f(A)\mid Y_{k,\epsilon}]|^2.
\tag{CP12}
\]

Here is a direct denominator-sensitive proof. If `phi_epsilon` is the Gaussian density, define

\[
p_n(y)=E[\phi_\epsilon(y-Z_n^{(k)})],\qquad
a_n(y)=E[f(A_n)\phi_\epsilon(y-Z_n^{(k)})].
\]

Both converge locally uniformly: weak convergence gives pointwise convergence, and the Gaussian kernel has uniformly bounded derivatives. The limiting p is strictly positive everywhere, hence bounded below on each compact set. The energy is `integral a_n(y)^2/p_n(y) dy`. Local convergence follows, while `a_n²/p_n≤||f||_infinity² p_n` and tightness of the noisy coordinate laws control the tails. This proves CP12 without unproved uniform inverse-density bounds on the whole space.

Now suppose the candidate Z is countably coordinatized, its sigma-field generated by the increasing finite vectors `Z^{(k)}`. Assume each `Z_n^{(k)}` is measurable in `F_n`, with the finite-coordinate joint convergence just stated, and these are the corresponding compatible coordinates of `Z_n`. Add independent noise to the full record sigma-field, so that `P_{F_n}f(A_n)` is unchanged but the noisy coarsening is measurable in the enlarged full record. Define the nonnegative residual

\[
R_{n,k,\epsilon}(f)
=E|P_{\mathcal F_n}f(A_n)
      -E[f(A_n)\mid Y_{n,k,\epsilon}]|^2.
\tag{CP13}
\]

The following explicit sufficient condition gives CP6:

\[
\boxed{\lim_{k\to\infty}\lim_{\epsilon\downarrow0}
\limsup_{n\to\infty}R_{n,k,\epsilon}(f)=0.}
\tag{CP14}
\]

For completeness, the limits after `limsup_n` are well defined in this order: by CP12 and orthogonality that quantity equals `limsup_n E[m_n²]` minus the fixed limiting noisy posterior energy. For fixed k, that energy tends to `E|E[f(A)|Z^{(k)}]|²` as epsilon decreases to zero. The upper bound is conditional-expectation contraction through the Markov chain `f(A) -> Z^{(k)} -> Y`; the matching lower bound is CP3 applied as epsilon tends to zero. The increasing finite-coordinate conditional expectations converge in L² by the martingale projection theorem. Consequently CP14 is, under these assumptions, equivalent to CP6.

This equivalence is an exact interface, not an additional actual-lattice estimate. BL can bound the B-to-T part of CP13 uniformly over the fixed noisy coarsening, since adding independent noise does not change either posterior. It does not bound the T-to-noisy-coordinate residual. Nor may k grow or epsilon vanish before passing n without a new uniform estimate.

## 5. A genuine but weak-strength consequence of PS

PS does supply one concrete finite-model noisy-score approximation for a positive spin-linear target X. Retain its exact deterministic score `T_u`, score energy q, and full posterior energy P. For an independent standard Gaussian eta, let `Y=T_u+epsilon eta`. Since

\[
E[XT_u]=E[T_u^2]=q,
\]

the linear trial `qY/(q+epsilon²)` gives

\[
E|E[X\mid Y]|^2\ge\frac{q^2}{q+\epsilon^2}.
\]

Adding the independent noise to the original record leaves its X-posterior unchanged. Hence the exact nested-projection identity and PS13 imply

\[
\begin{split}
E|M_B-E[X\mid T_u+\epsilon\eta]|^2
&=P-E|E[X\mid T_u+\epsilon\eta]|^2\\
&\le P-q+\frac{q\epsilon^2}{q+\epsilon^2}\\
&\le\frac{\alpha^2}{1+\alpha}\operatorname{Var}(X)+\epsilon^2.
\end{split}
\tag{CP15}
\]

This estimate concerns the original reveal law and its own exact score, with no replacement by the matched Gaussian experiment's nonlinear posterior. It is valid also for q=0 with the evident conventions. At fixed N the stated infinite-volume passage in PS applies to the original Gaussian source without changing its normalization.

CP15 is insufficient for CP14 in the desired boundary regime. At a fixed positive alpha its first error term does not vanish with n; the score is target-dependent and its continuum law/representation remains to be identified. Taking alpha to zero does make this error vanish, but PS12 also gives `P≤alpha Var(X)`, so the sparse record becomes asymptotically uninformative about the normalized linear target. It does not then recover a nontrivial complete boundary projection.

BL6 similarly bounds the variance of each bounded Lipschitz target posterior by `alpha Var(Z_env)`; finite nets give collapse to the unconditional declared target law when alpha tends to zero. This is compatible with loss of the full separating-boundary information. A spin-linear score estimate alone does not provide CP6 for a determining class of nonlinear target functions.

## 6. The Gaussian diagnostic in the exact criterion

Let X,U,V be independent standard Gaussians; put `A=X+U`, `D=X+V`, and `Z_n=a_n X`, with `a_n>0` tending to zero. Let `F_n=sigma(X)`. Then `A` and `D` are conditionally independent given `F_n=sigma(Z_n)`, while `(A,D,Z_n)` converges to `(A,D,0)`.

Use the bounded one-Lipschitz test `f(a)=sin(a)`. Its full conditional projection and energy are

\[
m_n=e^{-1/2}\sin X,\qquad
E[m_n^2]=\frac{e^{-1}(1-e^{-2})}{2}>0.
\tag{CP16}
\]

The limiting conditional projection given zero is `E sin A=0`. Thus CP6 fails by exactly the positive constant in CP16. There is no difficulty with unbounded target moments or an undefined boundary trace in this example.

Even exact preservation of the full conditional target law under a record change would not repair this: take original and retained records identical. Their BL discrepancy is zero, but their shared posterior still depends on the disappearing coordinate `Z_n/a_n=X`. The limit retains a random posterior kernel conditional on Z=0 rather than the unconditional kernel. This is an abstract diagnostic about the logical content of conditional-law preservation; it does not construct an Ising counterexample to BL, PS, or the intended Markov limit.

For the noisy intermediate record `a_n X+epsilon eta`, fixed epsilon followed by `n→infinity` loses X. Therefore the residual in CP13 has the same nonzero limit. Taking epsilon much smaller than `a_n` first would retain X, illustrating precisely why the order in CP14 is substantive.

## 7. Research conclusion and first missing estimate

BL genuinely upgrades pruning from individual posterior means to the complete conditional law of a declared observable. It makes the CP6 criterion interchangeable between the two sparse records. PS supplies CP15 for their original deterministic linear score. Neither estimate removes the latent boundary information responsible for the weak-limit diagnostic.

The most concrete remaining condition is a one-sided uniform finite-observation approximation such as CP14, with the complete separating boundary on the left and declared continuum boundary tests on the right. Its squared error contains a full-boundary-to-sparse-record term and a retained-record-to-finite-noisy-tests term. The middle pruning term is now controlled by BL; the other two are not.

Even if a separate argument supplied all-strength sparse recovery, the next unproved inequality would be, for each bounded Lipschitz target test f,

\[
\lim_{k\to\infty}\lim_{\epsilon\downarrow0}\limsup_n
\left(
 E|E[f(A_n)\mid\mathcal T_n]|^2
 -E|E[f(A_n)\mid Z_n^{(k)}+\epsilon\eta]|^2
\right)=0.
\tag{CP17}
\]

Here the noisy coordinate must be a function of the retained record and independent noise. The displayed difference is then nonnegative. It cannot be bounded by BL's deletion error merely by renaming the retained record as a continuum boundary. No proof of CP17, no positive fourth-defect lower bound, and no full scaling or conformal-limit conclusion is obtained in this note.

## Publication scope

The author froze the complete scratch proof at 16,818 bytes, SHA256 881378902b18d8b03a3a766e4c6985e0bf4825909053d09fc94837dc886966b9. Root read and independently reconstructed CP1–CP17 and both complete BL/PS sources. A separate [complete peer review](review-conditional-boundary-projection-peer.md) required the explicit bounded-continuous decoder class before CP7; that repair is incorporated. Publication also changes the title and locating/source prose and adds this paragraph. Every other mathematical paragraph from section 2 through section 7 is unchanged. The source index separately records the narrower readings of other concurrent sources. Original fourth-amplitude positivity, fixed-power normalization, full-field uniqueness, signed scale drift and the complete conformal/OS statement remain open.
