# Independent review of remote-deletion first-exit variation

Research date: 2026-10-06 UTC. Reviewer: radial_batch15, unit 3.3.2. Status: the complete frozen root manuscript, RV1--RV22 and all seven sections, was read and its proof independently reconstructed. The stated theorem is accepted within its explicit scope; no mathematical correction is requested. The original fixed-power, all-real-mesh non-Gaussian conformal-field target remains open.

This is an independent reconstruction of a shared research argument, not a blind review. Amplitude proposed the one-sided loss comparison, and radial checked that comparison before root wrote the frozen manuscript. This review additionally checks the complete finite-current normalization, the full tested-count kernel, the separated-scale statement, and the retained-background calculation. Its conclusions do not rely on an acceptance label attached to an input.

## 1. Exact reviewed objects and adopted inputs

The final reviewed author object is [batch15-root-remote-deletion-prefix-variation.md](sandbox:/workspace/scratch/721cd34a7607/batch15-root-remote-deletion-prefix-variation.md): 16,035 bytes, 267 lines, SHA256 2d4e6f1e946026e78b33ff948919145cf045d2e37a2854fdcf368744f5edc098, computed Git blob 7f1639bf6042ef778dae2f49feba84d2c0587901. The byte count and SHA256 agree with root's declared final freeze. This is a new staged manuscript, not a source asserted to exist at the earlier repository checkpoint.

The initial reviewed freeze was 15,937 bytes, SHA256 45f0e3b7ea84c612e37d83f0ad19a84341089f09ff4a04182a507b2641f71f7d, Git blob 8ccbf4349cadc367489635ac9567fa50f37424cf. After the full review, root incorporated the explicit absent-background interpretation from §7 below and corrected the ADC source-section address from §3.1 to §§3.1–3.2. Both final paragraphs were read. Reversing exactly these two prose changes reproduces the initial byte count and SHA256, verifying that no other text or equation changed. The final verdict therefore covers the complete final freeze as well as the initially reconstructed proof.

The complete prerequisite manuscripts were already fully read and independently reconstructed by this reviewer in [batch15-radial-review-first-exit-hardy-potential.md](sandbox:/workspace/scratch/721cd34a7607/batch15-radial-review-first-exit-hardy-potential.md), 27,237 bytes, SHA256 afe0dbf3e3b8c0cbc67e34f296b6cdbc96df9cb4b4705872f3d55dfcb870683e, Git blob a9524f1810c0980ef9ba7b4d9cf376cc03e4daf9. The two inputs needed here are:

| Input | Exact frozen identity | Adopted content |
|---|---|---|
| First-exit proof, PF | 24,538 bytes; SHA256 4190d50403616063c2a45bc2816fdaeb56f40dd59e05658a01e5a977cdb2a694; blob a357ff0c805537def97466337fc055883bb03897 | Finite deterministic prefix family; complete hyperbolic count sums; unchanged deleted-graph continuation; prefix-weight bound by native cut flux; fixed-deletion IIC interpretation; exact history normalization. |
| Deletion-potential proof, DP | 10,782 bytes; SHA256 8d3489fab7bfffcc6313d95dc3fb762f7979541d9ecc43f947b6d2aa01166ded; blob b1637ba8ca7d3910f3b9879e1c89f98625366a9e | Finite-coupling interpolation and the uniform additive potential DP5; free-volume then far-target passage; bounds \(0\le a_K\le1\); positivity exactly on an infinite deterministic component. |

The files are [batch15-amplitude-first-exit-flux.md](sandbox:/workspace/scratch/721cd34a7607/batch15-amplitude-first-exit-flux.md) and [batch15-amplitude-deletion-potential.md](sandbox:/workspace/scratch/721cd34a7607/batch15-amplitude-deletion-potential.md). Their identities and complete read scopes are also recorded in the radial source ledger. Underlying checkpoint sources remain fixed at 6a427f00b537682e2eef2cadf3c0a1dd7f38467f; this review does not expand to a later repository state.

No Hardy upper estimate, critical exponent, quantitative IIC mixing rate, or conformal-limit assertion is adopted. The Hardy audit in the combined review supplies no missing upper or signed estimate for this theorem.

## 2. Reconstruction of both probability normalizers

Use the author's genuine critical three-dimensional nearest-neighbor model, with \(J=\beta_c\). For a finite free graph \(\Gamma\), let \(Z_{A,\Gamma}\) be the integer-current partition sum with source boundary \(A\). Pair-source notation is interpreted modulo two: coincident endpoints give the empty boundary and \(G(y,y)=1\). Write superscript \(K\) for removal of the edge set \(K\), and put

\[
d_{K,\Gamma}=\frac{Z_{\varnothing,\Gamma}^{K}}
                   {Z_{\varnothing,\Gamma}}.
\tag{RR1}
\]

Fix \(S,x,K,z\) first, with \(x\in S\), \(z\notin S\), and \(K\) disjoint from every internal or crossing edge of \(S\). The finite graph must contain the whole local inspection region. The deterministic exploration deletes each tested edge from future use, whether it is traversed odd or tested even. Its traversed trail may repeat vertices, but cannot repeat an edge. At any current endpoint in \(S\), the untested parity boundary contains that endpoint and \(z\), so there is an untested odd edge to continue along. Consequently the exploration must exit \(S\) after finitely many tests. Because the inspection region has finitely many edges, the family of possible parity-prefix records is finite. This does not impose a bound on any current multiplicity.

For one prefix \(\eta\), let \(T_\eta\) be the traversed edges, \(L_\eta\) all tested edges, and \(v_\eta\) its first endpoint outside \(S\). The tested odd trail has boundary \(\{x,v_\eta\}\): intermediate repeated vertices cancel modulo two. The tested even edges add no boundary. Summing all prescribed multiplicities therefore yields exactly

\[
P_\eta=(\sinh J)^{|T_\eta|}
       (\cosh J)^{|L_\eta\setminus T_\eta|},
\qquad
\mu^{xz}_{\Gamma}(\eta)
=\frac{P_\eta Z^{L_\eta}_{\{v_\eta,z\},\Gamma}}
       {Z_{\{x,z\},\Gamma}}
=P_\eta d_{L_\eta,\Gamma}
  \frac{G_\Gamma^{L_\eta}(v_\eta,z)}{G_\Gamma(x,z)}.
\tag{RR2}
\]

In particular, the continuation is the two-point function in the actually deleted graph. It cannot be replaced by the undeleted covariance inside this equality.

The same factorization with the additional event \(D_K\), followed by division by its exact probability, gives

\[
\mu^{xz}_{\Gamma}(\eta\mid D_K)
=\frac{P_\eta Z^{K\cup L_\eta}_{\{v_\eta,z\},\Gamma}}
       {Z^{K}_{\{x,z\},\Gamma}}
=P_\eta\frac{d_{K\cup L_\eta,\Gamma}}{d_{K,\Gamma}}
  \frac{G_\Gamma^{K\cup L_\eta}(v_\eta,z)}
       {G_\Gamma^{K}(x,z)}.
\tag{RR3}
\]

This is applied when the source denominator is positive. Alternatively its undivided form holds first, and admissible exhaustions and sufficiently distant targets can then be chosen. The assumed positive limiting amplitude \(a_K(x)>0\) makes the limiting conditional event nonzero. No division in a zero-source sector is required.

Take free exhaustion at fixed \(K,S,x,z,\eta\), and subsequently let the target tend to infinity. The fixed-shift ratio \(G(v_\eta-z)/G(x-z)\) tends to one. The definitions of the amplitudes and the ordinary local IIC then give

\[
p_\eta=r_\eta a_{L_\eta}(v_\eta),\qquad
p^K_\eta=r^K_\eta
 \frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)},
\quad
r_\eta=P_\eta d_{L_\eta},\quad
r^K_\eta=P_\eta\frac{d_{K\cup L_\eta}}{d_K}.
\tag{RR4}
\]

These are RV8--RV9, with no missing vacuum or source factor. Each finite-target law sums to one over the same finite family, so both limiting laws sum to one. Some branches may have zero limiting amplitude for a general finite set \(S\); that causes no problem in RR4 and never requires a reciprocal branch amplitude.

The condition \(K\cap(E(S)\cup\partial_E S)=\varnothing\) is substantial. It ensures that the same local edges, with their original coupling \(J\), are available to both explorations. A comparison with an old deletion that removes a tested edge is not supplied by RR2--RR4 in this form.

## 3. The favorable vacuum quotient follows from finite GKS

For disjoint finite sets \(K,L\), RR4 involves

\[
q(K,L)=\frac{d_{K\cup L}}{d_Kd_L}.
\tag{RR5}
\]

The sign \(q\ge1\) in RV12 is correct. To reconstruct it, place coupling \(s\) on all edges of \(K\), coupling \(t\) on all edges of \(L\), and retain the other couplings. The logarithm \(F_\Gamma(s,t)\) of the finite vacuum current partition differs from the logarithm of the spin partition by a parameter-independent vertex factor. Thus

\[
\partial_s\partial_t F_\Gamma(s,t)
=\sum_{e=uv\in K}\sum_{f=ab\in L}
 \operatorname{Cov}_{s,t}(\sigma_u\sigma_v,\sigma_a\sigma_b)
\ge0.
\tag{RR6}
\]

This is the second GKS inequality at nonnegative couplings. Shared endpoints are allowed: repeated spins are reduced modulo two, and the same inequality applies. Integrating over \([0,J]^2\) gives

\[
F_\Gamma(0,0)+F_\Gamma(J,J)
-F_\Gamma(0,J)-F_\Gamma(J,0)
=\log\frac{d_{K\cup L,\Gamma}}
               {d_{K,\Gamma}d_{L,\Gamma}}\ge0.
\tag{RR7}
\]

The sign of each of the four terms matches the definition RR1. For each fixed deleted set, \(d_{K,\Gamma}\) is the finite-volume spin expectation of \(\exp[-J\sum_{e\in K}\sigma_e]\). This is bounded and local, and it is at least \(e^{-J|K|}>0\). Passing to the specified free-state limit therefore proves RR5 with \(q\ge1\).

This proof uses no FKG assertion for integer-current zero events and no assumed positive association of the decreasing spin exponentials. It also does not differentiate an infinite-volume state. The favorable quotient is obtained directly from the finite ferromagnetic spin partition.

## 4. The one-sided loss is sufficient for total variation

Substitution of RR5 into RR4 gives the exact representation

\[
p^K_\eta=r_\eta q(K,L_\eta)
  \frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)}
\ge r_\eta a_{K\cup L_\eta}(v_\eta).
\tag{RR8}
\]

Both inequalities used here have the favorable direction: \(q\ge1\), and \(0<a_K(x)\le1\). Consequently

\[
(p_\eta-p^K_\eta)_+
\le r_\eta\big[
a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)\big].
\tag{RR9}
\]

The bracket is nonnegative by covariance monotonicity, or directly by DP5. Since both laws have total mass one,

\[
\|p^K-p\|_{\rm TV}
=\sum_\eta(p_\eta-p^K_\eta)_+
\le\sum_\eta r_\eta
 \big[a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)\big].
\tag{RR10}
\]

Thus the proof does not need two-sided estimates on \(q-1\), a lower bound on the amplitude of any exit branch, or a uniform lower bound on \(a_K(x)\). The last quantity must be positive to define conditioning, but its reciprocal is absent from the final estimate. The convention for total variation is the probability convention with the factor \(1/2\) in the full absolute sum; there is no lost factor of two in RR10.

For clarity, the particular DP input used in RR10 is

\[
0\le a_B(y)-a_C(y)
\le J\sum_{\{u,v\}\in C\setminus B}
 [G(y-u)+G(y-v)],\qquad B\subset C.
\tag{RR11}
\]

The earlier full review reconstructed its finite proof: the derivative of a two-point function in one coupling is a four-spin covariance. GKS makes it nonnegative, and the finite fourth-Ursell/Lebowitz inequality bounds it by the two crossed products of two-point functions. GKS then bounds those factors by the original covariance. Integrate the finitely many changed couplings, take free exhaustion at fixed roots and finite sets, and only then take the distant-target ratio. This gives RR11 uniformly in the already deleted background \(B\), with coefficient \(J\) and no amplitude denominator.

Applying RR11 to \(B=L_\eta\), \(C=K\cup L_\eta\) proves both lines of RV4. No cancellation of individual positive continuation losses is claimed; the useful cancellation is the exact identity of the total masses in RR10.

## 5. The full tested integer record has exactly the same distance

The enlargement in RV19--RV20 is valid. For fixed \(\eta\), let \(\mathbf n=(n_e)_{e\in L_\eta}\). Traversed edges have positive odd counts, and the other tested edges have nonnegative even counts. Changing these counts while preserving their parities changes neither the deterministic exploration record nor the residual source boundary.

Before any limit, the factor depending on \(\mathbf n\) in the current partition is therefore precisely

\[
w_\eta(\mathbf n)=
\prod_{e\in L_\eta}\frac{J^{n_e}}{n_e!}
1_{\{\mathbf n\text{ has the prescribed parities}\}}.
\tag{RR12}
\]

All other factors are independent of \(\mathbf n\). The complete, untruncated sum of RR12 is \(P_\eta\). Hence the two limiting laws admit the same probability kernel

\[
\kappa_\eta(\mathbf n)=w_\eta(\mathbf n)/P_\eta,
\qquad
\sum_{\mathbf n}\kappa_\eta(\mathbf n)=1,
\tag{RR13}
\]

and their joint masses are \(p_\eta\kappa_\eta(\mathbf n)\) and \(p^K_\eta\kappa_\eta(\mathbf n)\). On a zero-probability prefix the same formula may simply be chosen as the conditional kernel; it changes neither measure. Summing the absolute difference over the disjoint fibers indexed by \(\eta\) gives

\[
\frac12\sum_\eta\sum_{\mathbf n}
|p^K_\eta-p_\eta|\,\kappa_\eta(\mathbf n)
=\frac12\sum_\eta|p^K_\eta-p_\eta|.
\tag{RR14}
\]

This is equality, not just contraction under a common kernel, because the enlarged record still retains \(\eta\). The sum over all multiplicities is justified by the explicit hyperbolic normalization and positivity, with no current-count cutoff or tightness assumption beyond the stated ordinary local IIC construction.

The common kernel stops at the tested edges. On untested local edges or on an exterior current record, the continuation partitions depend on \(K\) and can change the conditional kernel. RV20 therefore proves exactly the claimed tested-count extension, and does not prove total variation comparison of all currents in a box or joint independence from the exterior.

## 6. Geometry, positivity, and the separated-scale statement

If every exit endpoint \(v_\eta\) is at infinity distance at least \(R\) from every endpoint of \(K\), the original infrared bound in RR11 gives

\[
\|p^K-p\|_{\rm TV}
\le \min\left\{1,\,
\frac{2JC_{\rm IR}|K|}{1+R}\sum_\eta r_\eta\right\}.
\tag{RR15}
\]

The sum here is the unnormalized native prefix mass \(\Psi(S,x)\). It has not been replaced by a probability or by one. The independently audited unused-edge injection in PF bounds it by

\[
\Psi(S,x)\le \varphi(S,x)
=\tanh J\sum_{\substack{uv\in\partial_E S\\u\in S}}G^S(x,u).
\tag{RR16}
\]

For \(S=x+\Lambda_\rho\), the cut contains \(6(2\rho+1)^2\) edges, and each inner endpoint has infinity distance \(\rho\) from \(x\). GKS and the original infrared bound give \(G^S(x,u)\le C_{\rm IR}/(1+\rho)\), so RR16 is at most \(C(1+\rho)\), including \(\rho=0\). If every endpoint of \(K\) is at distance at least \(R_0\ge2(\rho+1)\) from \(x\), every exit endpoint is at distance at least \(R_0-\rho-1\ge R_0/2\) from those endpoints. These calculations prove RV5--RV6 with uniform constants.

Remote geometry alone does not define the conditional law for every finite deletion. The hypothesis \(a_K(x)>0\) is retained. It follows, for example, from

\[
1-a_K(x)\le
\frac{2JC_{\rm IR}|K|}{1+d(x,K)}<1.
\tag{RR17}
\]

More generally, the reviewed DP positivity proof says that this amplitude is positive exactly when \(x\) belongs to an infinite component of the lattice with \(K\) removed. No positive uniform lower bound is assumed for arbitrary such \(K\).

If \(|K|\le C(n+1)^3\), \(n\le R^\delta\), \(\rho\le R^\eta\), \(0\le\delta\), \(0\le\eta<1\), and \(3\delta+\eta<1\), RR15--RR16 give the claimed deterministic bound

\[
\|p^K-p\|_{\rm TV}
=O(R^{3\delta+\eta-1}),\qquad
\int_{R_*}^{\infty}R^{3\delta+\eta-1}\,\frac{dR}{R}<\infty.
\tag{RR18}
\]

The separation \(R\ge2(\rho+1)\) holds on the large-scale tail. The same conditions imply \(3\delta<1\), so RR17 also makes \(a_K(x)>0\) on that tail when positivity was not separately specified. The geometric separation then excludes overlap with any potentially inspected edge.

This is integrability of the displayed bound for the defined family of conditioned IIC prefix laws. It is not yet a coupling or Cauchy theorem for an exploration carrying a random complete history, nor an integrability statement for the original signed field-response observable.

## 7. Exact retained-background calculation

The retained-background statement RV22 is also correct. The initial wording “explore while ignoring \(B\)” was read, as in the finite history factorization, as exploration in the graph with \(B\) absent. Root incorporated this review precision into the final author paragraph: the graph has \(B\) absent, the newly tested set \(L_\eta\) is disjoint from \(B\), and already absent edges receive no new hyperbolic factor. The following reconstruction uses exactly that now-explicit convention.

Take \(K\) disjoint from \(B\) and from the local inspection region, with \(a_B(x)>0\) and \(a_{B\cup K}(x)>0\). The two conditional laws now have exact masses

\[
\begin{aligned}
p^B_\eta
&=r^B_\eta\frac{a_{B\cup L_\eta}(v_\eta)}{a_B(x)},\\
p^{B\cup K}_\eta
&=r^B_\eta\,q_B(K,L_\eta)\,
 \frac{a_{B\cup K\cup L_\eta}(v_\eta)}
      {a_{B\cup K}(x)},\\
r^B_\eta&=P_\eta\frac{d_{B\cup L_\eta}}{d_B},\qquad
q_B(K,L_\eta)=
\frac{d_{B\cup K\cup L_\eta}d_B}
     {d_{B\cup K}d_{B\cup L_\eta}}\ge1.
\end{aligned}
\tag{RR19}
\]

The proof of \(q_B\ge1\) is exactly RR6--RR7 on the finite graph with \(B\) removed, followed by the same fixed-local limits. Disconnected finite graphs cause no vacuum normalization problem.

Deletion monotonicity gives \(a_{B\cup K}(x)\le a_B(x)\). Therefore

\[
p^{B\cup K}_\eta
\ge \frac{r^B_\eta}{a_B(x)}
       a_{B\cup K\cup L_\eta}(v_\eta),
\]

and equality of the two total masses yields

\[
\|p^{B\cup K}-p^B\|_{\rm TV}
\le \frac1{a_B(x)}
\sum_\eta r^B_\eta
\big[a_{B\cup L_\eta}(v_\eta)
     -a_{B\cup K\cup L_\eta}(v_\eta)\big].
\tag{RR20}
\]

The denominator is \(a_B(x)\), exactly as in RV22. There is no residual \(a_{B\cup K}(x)^{-1}\), but there is also no argument here that removes \(a_B(x)^{-1}\). The additive bound RR11 controls the numerator uniformly in \(B\); that alone does not control the normalized expression for a growing nearby history.

The distinction from RV4 is mathematical: with no retained background, the base amplitude is exactly \(a_\varnothing(x)=1\). With arbitrary retained \(B\), it need not be close to one. RV22 identifies what remains in this proof; it is not an impossibility theorem for every possible stronger history estimate.

A full accumulated first-exit history contains the most recent traversed edge incident to the current root, so its endpoint distance from that root is zero. The remote hypothesis cannot be applied to that full set. Conditioning only on a distant subset also does not preserve the law obtained by conditioning on both that subset and an arbitrary nearby history. The manuscript states both limitations explicitly.

## 8. Limit order and primary reading boundary

The argument is valid in the following order. Fix the finite deletion sets, observation set, root, and finite target. Prove all partition identities and inequalities on genuine finite free graphs, retaining exact normalizers. Take free-volume limits with these parameters fixed. Then take the target to infinity using the ordinary critical local IIC and fixed-shift covariance ratio. The prefix family is finite, and the exact tested-count kernel is a normalized countable kernel, so the passages above account for all probability mass. Only after those fixed-parameter laws and bounds are established may the parameters vary with the separated scale \(R\).

No convergence of arbitrary nonlocal tests is inferred from weak convergence. The first-exit parity record is measurable in a fixed finite set of edges; exact tested integer counts are handled by RR12--RR14. The exterior continuation enters through its exact partition ratio, not through a purported common exterior law.

The relevant primary sources are Romain Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), current definitions in §2.1 and the complete local-IIC construction in §3.1, and Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), finite current switching and the fourth-Ursell/Lebowitz identity in §§3.1–3.2; the fourth-Ursell formula is in §3.2. Those declared sections were fully read during this branch's prerequisite review, with the complete local-IIC proof and the finite four-point derivative bound reconstructed there. The source ledger records the additional primary sections read for other parts of the batch. This review does not claim a fresh full-paper audit, a higher-dimensional IIC conclusion, or a quantitative rate from a merely qualitative theorem.

The original critical-model and fixed-shift/infrared inputs remain the prescribed native inputs; the potential proof does not assert that they hold for an arbitrary auxiliary family. No mathematical executable, count truncation, finite-current enumeration, simulation, or numerical estimate was used. Byte and hash checks are document metadata checks only.

## 9. Review conclusion and target boundary

RV1--RV22 are accepted in the final author freeze, which incorporates the tested-edge precision described in §7. The new quantitative result is a uniform remote-zero-deletion comparison of ordinary critical IIC first-exit records, including every tested integer multiplicity:

\[
\|p^K-p\|_{\rm TV}
\le C\,|K|\,(1+\rho)/(1+R_0)
\]

under the stated positivity and disjoint-inspection hypotheses, capped by one. The underlying potential-weighted bound RV4 is more precise. The scale condition \(3\delta+\eta<1\) gives an integrable bound, and the retained-background version preserves the exact factor \(1/a_B(x)\).

These conclusions do not establish a uniform comparison after arbitrary accumulated history, joint-current mixing, the signed radial Palm covariance estimate, a Cauchy primitive for the amplitude response, uniqueness of the full field limit, a nonzero limiting fourth cumulant, or conformal covariance. Those are unproved by this manuscript, and the fixed-power, all-real-mesh original target remains open.
