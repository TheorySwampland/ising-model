# Independent review of the complete continuous noisy cubic Gram

Date: 2026-10-07. Reviewer: current-mixing branch, Ising 3.3.3.
This is a non-author review requested by the main investigator.
The complete 349-line author manuscript was read, its formulas were
recomputed, and the relevant frozen source interfaces were read
directly. No author file, source file, peer unit or index was edited.

## 1. Frozen target and verdict

Reviewed manuscript:
[continuous-noisy-cubic-gram.md](../audit-old/continuous-cubic-gram/continuous-noisy-cubic-gram.md).

| Identity | Value |
|---|---|
| Author path | audit-old/continuous-cubic-gram/continuous-noisy-cubic-gram.md |
| Bytes / lines | 21,630 / 349 |
| SHA-256 | f7880241e53b89351763ccfcad054452b3b3237a76139c1a348ef5c001b58f09 |
| Git blob | 984a565aac3834876b6fb47a9b4e3b1df9c80203 |
| Scope read and checked | CG1–CG25 and all seven sections |

**Accepted as stated. No required mathematical or scope correction
was found.** The principal new result is the full continuous
coercivity
\[
 \Gamma\ge\operatorname{diag}(\alpha I,\alpha^3I/6)
 \quad\text{on }H\oplus\operatorname{Sym}^3H,
 \tag{RCG1}
\]
under the displayed actual trace moment/operator premises and
independent Gaussian observation noise. It is a continuous theorem
at fixed positive intensity. It does not itself prove convergence
of a microscopic optimal cubic predictor or the complete posterior.

The author correctly treats the same-law trace densities and their
kernel identification as inputs, rather than defining a new trace
law from separated kernels. The intended Ising application retains
the explicit \((P)+(R)\), selected actual-law subsequence and
\(1<p<3/2\) qualifications. No strict fourth amplitude or
non-Gaussian conclusion is inferred from RCG1.

## 2. Spaces, the selected law and the observation normalization

The actual finite measure is \(d\mu=\rho(x)\,dx\), and
\[
 H=L^2(\mu;\mathbb R),\qquad H_3=\operatorname{Sym}^3H.
\]
The norm on \(H_3\) uses the complete ordered product measure, with
no hidden \(1/6\). The trial feature itself has that factor:
\(Q(h)=:A^{\otimes3}:_V(h)/6\).
I checked CG1–CG5 against SL12–SL14. The noisy record there is
\[
 Z_\alpha(f)=T(f)+\alpha^{-1/2}W(f),
 \qquad T(f)=\tau(\rho f).
\]
Therefore the author's
\[
 A=\alpha Z_\alpha=\alpha T+\sqrt\alpha W,\qquad
 V=\alpha I+\alpha^2C
 \tag{RCG2}
\]
has the correct intensity in both summands. There is no extra
\(\rho\) multiplication inside the isonormal covariance:
\(E[W(f)W(k)]=\langle f,k\rangle_H\).

This avoids the unnecessary and possibly undefined notation of a
delta kernel divided by a profile that can vanish. Equivalence
classes are consistently taken modulo \(\mu\)-null sets.

The assumed covariance density is nonnegative and bounded by a
locally integrable planar power with exponent \(p<2\). On the
fixed observation window,
\[
 \sup_x\int |x-y|^{-p}\rho(y)\,dy<\infty.
 \tag{RCG3}
\]
The symmetric Schur bound therefore makes \(C\) bounded on \(H\).
Its positivity and self-adjointness follow from its identification
as the covariance of the actual \(T\). The proof does not require
\(C\) to be Hilbert–Schmidt; that stronger assertion generally fails
in the intended \(p>1\) range. Thus extending \(T\) linearly in
\(L^2\) is justified without assuming continuity of raw cubic
products on arbitrary Hilbert tensors.

The source's density argument in Section 6 is valid even where
\(\rho=0\): first truncate an \(L^2(\mu)\) representative to a
bounded one on a finite box, then approximate it in ordinary
Lebesgue \(L^2\), using the bounded density to dominate the
\(L^2(\mu)\) error. Symmetrized finite tensor products of this
dense smooth core are dense in \(H_3\).

## 3. Cumulant operators and the exact cubic coefficients

I checked each of the three partitions of the fourth/sixth
cumulant kernels in CG6. Under the stated same-law density input,
\[
 u_4\in L^2(\mu^4),\qquad u_6\in L^2(\mu^6)
 \tag{RCG4}
\]
gives the claimed Hilbert–Schmidt bounds for \(U_{1,3}\),
\(U_{2,2}\) and \(U_{3,3}\), with restriction to symmetric
subspaces only decreasing norms.

The alternative bound in CG8–CG9 is also correct. The two
finite-current cross-pairing inequalities give
\[
 |u_4(x_1,x_2,y_1,y_2)|
 \le2\min\{g(x_1,y_1)g(x_2,y_2),
            g(x_1,y_2)g(x_2,y_1)\}
 \le (C\otimes C)_{\rm direct}
       +(C\otimes C)_{\rm swapped}
 \tag{RCG5}
\]
as nonnegative kernels. For arbitrary signed \(k\), apply this
pointwise domination to \(|k|\) and then take its Hilbert norm.
It yields \(\|U_{2,2}\|\le2\|C\|^2\). No entrywise comparison
has been asserted to imply a positive quadratic-form ordering.
Each covariance factor uses a separate tensor coordinate, so
there is no unbounded within-source contraction in RCG5.

I recomputed the moment algebra on a finite family of core tests,
without assuming that \(T\) is Gaussian. Both \(T\) and \(A\)
are centered and spin-flip symmetric. Independence of \(T,W\)
and the vanishing of higher Gaussian cumulants give
\[
 \kappa_4(A)=\alpha^4\kappa_4(T),\qquad
 \kappa_6(A)=\alpha^6\kappa_6(T).
 \tag{RCG6}
\]
In \(E[:A_1A_2A_3:_V:A_4A_5A_6:_V]\):

- The Gaussian pairing part has six completely crossing pairings.
  The nine pairings with one internal pair in each triple cancel.
- The fourth-times-second part initially has fifteen choices of
  the second pair. The six internal choices cancel, leaving nine
  crossing second pairs.
- The connected sixth cumulant remains once.

This reproduces TC19 directly on the finite continuous test family.
For symmetric tensors, the six first terms become the same
bilinear form and the nine second terms also become the same
bilinear form under separate input/output permutations.
Dividing by \(6^2\) therefore gives exactly
\[
 D_3=\frac16 V^{\otimes3}\big|_{H_3}
       +\frac{\alpha^4}{4}
             S_3(V\otimes U_{2,2})S_3\big|_{H_3}
       +\frac{\alpha^6}{36}U_{3,3}.
 \tag{RCG7}
\]
The factors \(6/36\), \(9/36\) and \(1/36\) in CG11 are all
correct. The \(V\) in the middle term includes its identity
operator, but acts on a coordinate disjoint from those in
\(U_{2,2}\). It does not evaluate a singular fourth kernel on a
white-noise diagonal.

Similarly \(E[A(g):A^{\otimes3}:_V(h)]\) has its three complete
covariance pairings canceled, yielding
\[
 K=\frac{\alpha^4}{6}U_{1,3}.
 \tag{RCG8}
\]
This is consistent with both directions of the separately derived
finite KQ mean: its linear row mass is \(\alpha\), its cubic row
mass is \(\alpha^3/6\), and its action coefficients are respectively
\(\alpha^3/6\) and \(\alpha\). This consistency is a normalization
check, not a dependency of the continuous proof on KQ.

## 4. Bounded completion is proved before arbitrary coefficients are used

Taking operator norms in RCG7 proves the author's finite constant
\[
 M_3=\tfrac16\|V\|^3+
       \tfrac{\alpha^4}{4}\|V\|\|U_{2,2}\|+
       \tfrac{\alpha^6}{36}\|U_{3,3}\|.
 \tag{RCG9}
\]
Individual cumulant terms need not be positive, but their sum is
the actual covariance on the finite core. Hence
\(E|Q(h)|^2\le M_3\|h\|^2\) gives a unique bounded map from
\(H_3\) into \(L^2\) by Hilbert completion.
This construction does not insert an arbitrary \(L^2\) kernel
into a raw distribution product. It first constructs finite
normal-ordered polynomials, proves their norm bound, and then
extends the map.

With this completion, finite-core formulas extend to
\(Q^*Q=D_3\), the cross operator in RCG8, and
\[
 \mathcal F(g,h)=A(g)+Q(h),\qquad
 \mathcal F^*\mathcal F=
 \begin{pmatrix}V&K\\K^*&D_3\end{pmatrix}.
 \tag{RCG10}
\]
All assertions in CG10–CG14 are therefore statements about bounded
operators on their specified spaces.

The author's weaker-hypothesis discussion is legitimate. If
\(C,U_{2,2},U_{3,3}\) are merely bounded and their finite-core
moment identities hold, RCG9 still constructs \(Q\), and
Cauchy–Schwarz then bounds the cross form by
\(\|V\|^{1/2}M_3^{1/2}\). One need not additionally assume that
the fourth kernel is Hilbert–Schmidt for that abstract conclusion.
The possible continuous range \(p<5/3\) under the stated stronger
same-law kernel inputs is not presented as an extension of the
microscopic quadrature range. That scope distinction is explicit.

## 5. Independent-noise projection and full coercivity

The crucial calculation in CG15–CG18 was checked directly.
Let \(C_{ij}=E T_iT_j\), \(I_{ij}=E W_iW_j\), and condition on
the entire independent Gaussian field. Since the first and third
trace moments vanish,
\[
 E_T[A_1A_2A_3\mid W]
 =\alpha^{3/2}W_1W_2W_3
     +\alpha^{5/2}(C_{12}W_3+C_{13}W_2+C_{23}W_1).
 \tag{RCG11}
\]
The complete-covariance subtraction contributes
\(\sqrt\alpha(\alpha I_{ij}+\alpha^2C_{ij})W_k\).
Consequently all \(\alpha^{5/2}C_{ij}W_k\) terms cancel and
\[
 P_W[:A_1A_2A_3:_V]
  =\alpha^{3/2}
       (W_1W_2W_3-I_{12}W_3-I_{13}W_2-I_{23}W_1).
 \tag{RCG12}
\]
The finite Gaussian pairing calculation leaves only the six
crossing pairings in the covariance of the expression on the
right, and none in its covariance with a linear \(W\). Thus
\[
 E I_3(h)I_3(k)=6\langle h,k\rangle,\qquad
 E W(g)I_3(h)=0.
 \tag{RCG13}
\]
This proves, first on the core and then by contraction and
completion,
\[
 P_W\mathcal F(g,h)=
       \sqrt\alpha W(g)+\frac{\alpha^{3/2}}6I_3(h).
 \tag{RCG14}
\]
The projector need not be an estimator observable from \(A\).
For a Hilbert lower bound it is legitimate to project onto any
sub-sigma-field of the constructed joint probability space.
Here the source supplies that probability space and the independent
noise; no unseen microscopic noise representation is presumed.

Orthogonality of the first and third noise chaoses gives
\[
 \|P_W\mathcal F(g,h)\|_2^2
    =\alpha\|g\|^2+\alpha^3\|h\|^2/6.
 \tag{RCG15}
\]
This proves CG19 and the exact operator decomposition CG20, since
\[
 \mathcal F^*\mathcal F
   =\mathcal F^*P_W\mathcal F+
      \mathcal F^*(I-P_W)\mathcal F .
 \tag{RCG16}
\]
There is no estimate of a potentially large cross block in this
argument; the complete lower bound follows from an exact
projection identity.

The degree restriction and covariance convention matter. Using
only \(\alpha^2C\) for normal ordering would retain a first-noise
chaos inside the cubic feature. The warning about degree five is
also correct: for a single unit noise variable,
\[
 E_T[:A^5:_V\mid W]
   =\alpha^{5/2}:W^5:
       +5\alpha^{9/2}\kappa_4(T)\,W .
 \tag{RCG17}
\]
This direct scalar expansion verifies why the same diagonal
first/third-noise argument was not claimed at all degrees.

## 6. Full inverse, closed prediction space and target formula

For fixed \(\alpha>0\), CG19 implies
\(\Gamma\ge\min(\alpha,\alpha^3/6)I\). A bounded self-adjoint
operator with this lower bound has closed range and trivial
kernel; its range has zero orthogonal complement, so it is
onto. Thus the full inverse really exists on the Hilbert direct
sum, and the variational formula gives
\[
 \langle r,\Gamma^{-1}r\rangle
 \le\alpha^{-1}\|r_1\|^2+6\alpha^{-3}\|r_3\|^2,\qquad
 \|\Gamma^{-1}\|\le\max(\alpha^{-1},6\alpha^{-3}).
 \tag{RCG18}
\]
This is not a finite-dimensional argument silently extended to an
infinite Hilbert space.

Minimizing the full quadratic form over its linear coefficient
is justified by \(V\ge\alpha I\), yielding
\[
 S=D_3-K^*V^{-1}K\ge\alpha^3I/6.
 \tag{RCG19}
\]
CG23 does not discard the actual cross block or replace the linear
covariance by that of pure white noise.

The map \(\mathcal F\) is bounded below and therefore has closed
image. The dense smooth finite tensor core has the same image
closure, and on each finite test family raw cubics differ from the
complete-covariance normal-ordered ones only by linear terms.
Hence the closed image is exactly the closure of the prescribed
finite smooth-test odd degree-one/three polynomials in \(A\).
It does not define a bounded raw cubic integral on all of \(H_3\).

For any same-space \(X\in L^2\), the vector
\(b=\mathcal F^*X\) is well defined. Its feature-space projection
has coefficients \(\Gamma^{-1}b\) and squared norm
\(\langle b,\Gamma^{-1}b\rangle\). Block elimination then proves
CG24 exactly:
\[
 \langle b,\Gamma^{-1}b\rangle-\langle b_1,V^{-1}b_1\rangle
 =\langle b_3-K^*V^{-1}b_1,\,
          S^{-1}(b_3-K^*V^{-1}b_1)\rangle.
 \tag{RCG20}
\]
This identifies a positive improvement only if the displayed
residual is nonzero. The author does not assert such a nonzero
residual for an actual critical Ising law.

Finally, CG25 has the correct normalization: the original
probabilities and \(q_a=a^{p/2}/c\) give linear coefficient mass
\(\alpha\int g^2\,d\mu\) and unordered cubic coefficient mass
\(\alpha^3\int h^2\,d\mu^3/6\). For bounded smooth coefficients,
the distinct-triple omission is an ordinary vanishing cell-volume
diagonal. This check neither handles overlapping Gram entries nor
replaces the required source and action estimates.

## 7. Direct source checks and limitations retained

The following exact source hashes were checked or had already
been checked in the immediate companion reviews; the indicated
sections were read directly for this review.

| Source | SHA-256 | Directly checked use |
|---|---|---|
| Own work/sparse-plane-linear-observation.md | 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19 | SL8–SL15: actual \((P)+(R)\) normalization, original mask and noise independent of the whole selected joint law |
| Own work/cubic-boundary-extension.md | e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411 | CP3 and surrounding same-law trace paragraphs; free volume first and constant conversion of fixed-power/normalized-block tangents |
| Own work/analytic-four-point-shape.md | 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39 | AS16 and its scope: original cell point kernels on every separated compact set along the already selected law sequence |
| Frozen normal-ordered-kernel-notes.md | 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51 | NK23–NK25: actual four/six kernel bounds and signed operator distinction; same-law density identification remains an input here |
| Frozen top-degree-coercivity.md | 946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e | TC17–TC19 finite cumulant algebra, independently rederived for CG; finite Ising coercivity is not used for the new noise lower bound |

The older analytic and rotational proof chain was not independently
reproved from its original beginnings in this review. It is
correctly referenced as an existing source interface, and CG's
operator theorem states its own required moment/density premises.
In particular a weak moment limit alone is not being promoted here
to a strong same-law kernel limit.

The accepted result fixes the actual continuous law, profile,
window and intensity. It respects the order in which the original
free outer boxes are exhausted before selecting the field/trace
subsequence. It does not exchange a microscopic inverse, a mask
limit or an optimization with these passages. The inverse bound is
not uniform as \(\alpha\downarrow0\). No complete likelihood,
all-degree approximation, boundary sufficiency, non-Gaussian
amplitude, uniqueness or conformal transformation law is proved by
this continuous Gram result.

The full author manuscript remains unchanged at the hash above.


## Publication adoption record

The root read all 349 author lines and all 368 lines of this complete non-author review. The [adopted source](continuous-noisy-cubic-gram.md) changes only its opening review status and appends a publication/source-location note. All preceding review bytes are preserved, including the exact frozen author and source identities. The full noisy continuous Gram, its independent-noise lower bound, inverse, closed feature image and source Schur formula retain their original explicit same-law hypotheses.
