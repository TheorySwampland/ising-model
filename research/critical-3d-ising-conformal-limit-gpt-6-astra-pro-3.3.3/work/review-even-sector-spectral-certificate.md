# Independent review of the actual even-sector spectral certificate

Adoption note by root: the complete frozen review below is retained. The adopted main only updates status, the source display label and companion links. The [original transfer](../checks/even-sector/exact_wick_reflection.py), [original exact certificate](../checks/even-sector/wick_reflection_certificate.json), [independent half transfer](../checks/even-sector/independent_half_transfer.py) and [its certificate](../checks/even-sector/independent_half_transfer_certificate.json) are included as portable repository files. The independent script changes only companion paths and input-hash metadata; its mathematical algorithm and all eight compared exact quantities are unchanged. The historical frozen hashes below still identify the reviewed scratch objects.

Date: 2026-10-07. Reviewer: Ising 3.3.3 independent audit branch. This review was requested by root and is confined to scratch. No author file, peer file, frozen repository manuscript, index, or forum entry was changed.

**Verdict: PASS within the author's expressly separated scopes. No mathematical revision is required.** The actual-model assertions are the construction and estimates of two inverse spectral vectors and a conditional finite-source implication. The existence premise ES25/ES30 remains unproved. The finite counterexample disproves the sharp coefficient-one directional Wick reflection comparison; it does not disprove a critical-model estimate, a comparison with an arbitrary larger constant, or the source approximation premise.

The entire frozen author manuscript, its Python program, and its JSON output were read. The proof was independently recalculated, including the actual source geometry, parity quotient, inverse domains, distinction between normal and joint spectral conditions, susceptibility-dependent coefficient budget, and real-scale packet count. A separate exact program, using four-layer conditional half sums and a central-plane gluing identity, reproduced every required integer and rational value of the finite counterexample.

## 1. Frozen objects and source reading boundary

The reviewed author directory is
`/workspace/scratch/321656ef29d0/audit-native/even-sector-probe/`.

| Object | Bytes / lines | SHA-256 | Git object hash |
|---|---:|---|---|
| `even-sector-spectral-certificate.md` | 24,988 / 373 | `4995c1baad26560c5c90667d8bf29f68d0bd4ac48bd14b0666721a202c36f55c` | `242c5416c5b8fb75018ec1a7a67d8f4d62f28390` |
| `exact_wick_reflection.py` | 3,372 / 86 | `ea496a7669d4f1183155ae328339f42a6868dc1ff014ba4734c41c15faca8655` | `ab249c59c7e0df557c3efbfc4efab6edc40ae42f` |
| `wick_reflection_certificate.json` | 1,790 / 18 | `856baa3df1b3d90b41b1892b6064b7e0afbbf3a7e1a2e06adae9000c0f9544aa` | `053e331a09f4bbed8285302d0cd9a26bfa5c066d` |

The necessary source copies in `audit-native/latest52/` were matched to their Git blobs using complete file bytes:

* `bond-source-limit.md`, 24,317 bytes / 551 lines, blob `b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277`, SHA-256 `0a792c7fe54ed2f75b515f3917754717a01aae55e85dc3414cdc422e8c00b6fc`, at `52d694c8b02206c991d8d7483f129b8eeddcbb41`. Read definitions and inputs B1–B5, the actual source-conversion proof through the first part of §4, and the complete positive-gap reflection/spectral argument B23–B23a. The outgoing derivative and covariance-rate results are not needed to justify ES.
* `bond-reflection-new.md`, 33,370 bytes / 462 lines, blob `9250bef99e6f643d1383f02c151a04bd655f815d`, SHA-256 `a71f8af95ebb457348f2d9bff40bb510a11b5832a2875343ca983351a43052e6`, at the same pin. Read §§1–5 and the start of §6; the adopted content is the complete native transfer and joint-measure construction in §2.1, and the full smooth-source spectral mass criterion and converse in §2.3. Its later contact-limit history is not a new ES dependency.
* `hq-audit.md`, 25,324 bytes / 480 lines, blob `a23aaaf5cb9f570ecd89b10fbfd34eeb1c19eab7`, SHA-256 `bb2e69a020560617d26c16f142e53ff745313c81c7663bd9d7c56e22467b19da`, at the same pin. Read all 480 lines. Rechecked the full HQ reconstruction and exact contact cancellation, not merely its PASS label. Its Hessian-orthogonal source constructions and comparison fields are not required here.
* `dirichlet-fusion-transfer.md`, 21,903 bytes / 547 lines, blob `a51e8ffcc5823000693a74635c7f653fd8845463`, SHA-256 `0a1f6ffc4fa3f5ffe87b028b6a232f26907ad0e55bed68496005f783a363c71a`, at `ebb004c0d9f62e2e27cd89c79249941493201241`. Read all 547 lines and reconstructed DF1–DF29. Its formerly additional HQ hypothesis is exactly the all-finite-source bilinear bound now proved in the fixed source above.
* `unit2-hq-midpoint.md`, 45,052 bytes / 775 lines, blob `577686c156996263c9573fa4ab720585d3c9f46c`, SHA-256 `c0cccf5825cbadf2d35e4aec576e2db401a769a6afb985088cfffd48d9d6c2b1`. The author records this object at `db4d44703309c9d88a38273b44e4dd55c9b21060`; it is the same object independently fetched in the preceding fixed-`8f1c8991...` audit. In this task, reread the complete elementary susceptibility proof (64) and MMS point bound (65), including the precise averaging radius. No new assumption about a covariance exponent is introduced.
* Own frozen `work/block-normalized-contact-noise.md`, blob `b763c0fb03a74d37efa377ed6abba899c8b4c798`, is a retained previously independently audited result. Its probability-law independence claim is used only to state the limitation in ES §1; it is not an input to either inverse spectral construction.

**Source-name correction for later adoption.** The fifth row of the frozen author's source table labels `research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md` as `3.3.2`. That directory is **Unit 2**, distinct from the separate `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2` unit. The actual path, commit, and blob in the table are correct. Root has specified that later adoption will change only that display label to `Unit 2`; the frozen candidate remains unchanged. This is a provenance-name correction and has no mathematical effect.

The underlying unit-2 HQ proof and source-convention supplement were already independently audited in this branch at their fixed objects. This task additionally reads the complete 3.3.4 reconstruction and the full DF transmission proof. It does not claim a new audit of every historical primary source, all later subsections of `bond-source-limit.md`, or every file cited by these sources. The actual native transfer, infrared/MMS, and Lebowitz inputs retain their established model scope.

## 2. The source really belongs to one native even Hilbert space

The OS algebra consists of complete finite cylinder functions whose primitive spins lie in \(t\ge1\), with site reflection \(\theta(t,z)=(-t,z)\). The seed
\[
q=(K_1-K_2)(1,0,0)
\]
uses only four tangential nearest-neighbor bonds in the plane \(t=1\). In the B1 convention each has coefficient \(+1/2\) or \(-1/2\). There is no normal bond with an endpoint inadvertently on or across the reflecting plane. Because \((e_1-e_2)^{\mathsf T}P=(e_1-e_2)^{\mathsf T}\), this is exactly \((Q_1-Q_2)(1,0,0)\). Its mean vanishes by the planar coordinate exchange.

Normal translation on complete cylinder vectors is symmetric in the reflection form. Repeated OS Cauchy–Schwarz and the uniform ordinary \(L^2\) bound on every translate imply that it preserves null vectors and extends to a contraction \(T\). Positivity follows from native link-plane RP: reflecting \(TF\) through \(t=1/2\) produces \(\theta F\), so
\[
\langle F,TF\rangle_\theta
=E[(\theta_{1/2}\overline{TF})TF]\ge0.
\]
Thus \(0\le T\le I\). Tangential translations are unitaries with inverses, commute with \(T\), and commute with one another. All joint spectral operations in ES use these operators in this **single** coordinate-normal OS space; no operators from different reflection quotients are multiplied.

Global spin flip acts linearly on complex cylinder functions, preserves the reflection form, and is an isometric involution. It therefore passes through the null quotient to a self-adjoint unitary \(J\). Since it commutes with translations, it commutes with \(T,U_1,U_2\) and their bounded joint spectral functions. The seed is even. For an odd vector \(s\),
\[
\langle q,\psi(T,U)s\rangle_\theta
=\langle Jq,J\psi(T,U)s\rangle_\theta
=-\langle q,\psi(T,U)s\rangle_\theta=0.
\]
Continuity gives the same statement for closures. Unbounded inverse operations are later obtained by limits of bounded spectral cutoffs, so their resulting vectors also remain even.

This is an exact native spin-flip statement. It does not identify a complete even-sector spectrum with a Gaussian or local continuum field. Nor does the independent contact factor in an existing joint scaling law identify an unbounded OS inverse vector as a random variable in that law. ES correctly keeps that normalization and topology distinction explicit.

## 3. The joint inverse primitive, ES6–ES12

The commuting operators give the positive bounded operator
\[
\mathcal D^2=(I-T)^2+4I-U_1-U_1^*-U_2-U_2^*.
\]
Its spectral variable is
\[
\rho^2=(1-e^{-E})^2
+4\sin^2(p_1/2)+4\sin^2(p_2/2).
\]
For sufficiently small \(\rho\), \(E\) must be small, \(p\) is near zero in its principal torus representative, and \(\rho\asymp\max(E,|p|)\). The \(E=\infty\), or \(T=0\), eigenspace has \(\rho\ge1\) and creates no low-frequency issue.

The fixed actual B23a estimate therefore gives
\(F_q(r)=\mu_q\{\rho\le r\}\le Cr^5\). It excludes a \(\rho=0\) atom. Stieltjes integration by parts, with the zero endpoint controlled by \(s^{-4}F_q(s)\le Cs\to0\), yields
\[
\int_{0<\rho\le r}\rho^{-4}\,d\mu_q
=r^{-4}F_q(r)+4\int_0^r s^{-5}F_q(s)\,ds
\le5Cr.
\]
The part outside a fixed small ball is bounded by a constant times the finite seed mass. Thus \(\mathcal D^{-2}q\) is a genuine Hilbert-space vector; it lies in the orthogonal complement of \(\ker\mathcal D\), is even, and is a solution of \(\mathcal D^2a_{\rm joint}=q\). It is not asserted to be a local spin observable.

The measure transformation is exactly
\(d\mu_{a_{\rm joint}}=\rho^{-4}d\mu_q\). If \(F_q(r)\le Cr^6\), the same formula gives
\(F_{a_{\rm joint}}(r)\le3Cr^2\). Conversely,
\[
F_q(r)=\int_{\rho\le r}\rho^4\,d\mu_{a_{\rm joint}}
\le r^4F_{a_{\rm joint}}(r).
\]
Hence the equivalence ES12 has the stated exponents and correct direction.

The raw smooth-source criterion in the source is also applicable to this seed. With a fixed positive physical time gap, the transform of a smooth sampled source is bounded by
\(C_MN^3e^{-cNE}(1+N|p|)^{-M}\). A joint sixth-power small-ball bound then gives squared OS norm \(O(1)\). Conversely, for one fixed nonzero nonnegative profile, phases stay in an acute sector and the Riemann sum has size at least \(cN^3\) on a small joint rectangle. An all-scale \(O(1)\) norm bounds its spectral mass by \(CN^{-6}\), hence gives the small-ball condition. The seed measure remains fixed through this argument.

ES is therefore a correct reformulation of the remaining spectral improvement: fifth power for \(q\) becomes first power for its joint inverse primitive, while the desired sixth power becomes second power. Parity has not supplied that extra power.

## 4. The normal primitive and its distinct spectral marginal, ES13–ES19

The symmetric stencil transforms under normal coordinate reflection without an anchor shift. Therefore
\[
\|T^nq\|_\theta^2
=\operatorname{Cov}\bigl(q(-n-1,0),q(n+1,0)\bigr).
\]
The anchors are separated by \(2n+2\), and every stencil spin remains on its proper side. The actual B5 \(Q\)-\(Q\) bound applies to the finite sum of component covariances and gives
\(\|T^nq\|_\theta^2\le C(n+1)^{-5}\). For the finitely many small separations, bounded spins absorb the constants. Positivity of the resulting norm is native RP; individual component covariances need not have a common sign.

It follows directly that
\[
\sum_{n\ge0}(n+1)\|T^nq\|_\theta
\le C\sum_{n\ge0}(n+1)^{-3/2}<\infty.
\]
Thus the series \(a=\sum_{n\ge0}(n+1)T^nq\) converges absolutely in OS norm. Each summand is an actual finite even centered-bond source. The tail is \(O((M+1)^{-1/2})\). Also
\[
\|T^Ra\|_\theta
\le C\sum_{n\ge0}(n+1)(R+n+1)^{-5/2}
\le C(R+1)^{-1/2},
\]
by splitting the sum at \(n=R\).

The exact partial-sum identity is
\[
(I-T)^2a_M
=q-(M+2)T^{M+1}q+(M+1)T^{M+2}q.
\]
Both remainder terms are \(O(M^{-3/2})\) in norm, so \((I-T)^2a=q\).

For the normal measure \(\nu_q\) in \(r=1-\lambda\), choose \(n\asymp\varepsilon^{-1}\). The factor \((1-r)^{2n}\) is bounded below by a positive absolute constant on \(r\le\varepsilon\le1/2\); ES13 gives
\(\nu_q([0,\varepsilon])\le C\varepsilon^5\). This excludes a \(T=1\) atom at every tangential momentum, a stronger statement than excluding the single joint origin. Spectral cutoff convergence then identifies the series with \((I-T)^{-2}q\), and
\(d\nu_a=r^{-4}d\nu_q\).

Exactly as in §3,
\[
\nu_q([0,\varepsilon])=O(\varepsilon^6)
\Longleftrightarrow
\nu_a([0,\varepsilon])=O(\varepsilon^2).
\]
The latter is equivalent to \(\|T^Ra\|_\theta=O(R^{-1})\): the forward implication follows by bounding the Laplace-type integral of \((1-r)^{2R}\) using the quadratic mass bound, giving squared norm \(O(R^{-2})\); the reverse follows by retaining \(r\le\varepsilon\) and choosing \(R=\lfloor\varepsilon^{-1}\rfloor\). The atom at \(\lambda=0\) is irrelevant for large positive \(R\), and bounded scales are absorbed.

This controls the **normal marginal over all tangential momenta**. Since \(\rho\ge1-\lambda\), it implies the joint sixth-power condition, but a joint small-ball estimate does not conversely control that full marginal. ES correctly does not identify the two primitives or claim the two sixth-power requirements equivalent.

## 5. Actual DF input and the mixed bound, ES20–ES21

The imported B5 conclusions are about actual nearest-neighbor spin products, not formally differentiated separated scalar Schwinger kernels. Their dependency chain was read in full.

The HQ proof supplies an all-finite-source ordinary bilinear Dirichlet remainder. For symmetric \(K\), native reflections only permute components and anchors, with no outgoing-stencil shift. Hence the contact term is exactly zero at strict reflected separation, giving
\(\|Q(h)\|_\theta^2\le C\mathcal E(h)\).
In each of three separately constructed native reflection spaces, pure normal differences gain \(R^{-m}\) by positive transfer. Cutoff multiplication is performed **after** the ordinary filter \((R^{-2}+L)^{-1/2}\), so the actual source inserted in an OS form remains finite and geometrically separated. The cutoff derivative \(R^{-1}\) cancels the filter norm \(O(R)\). These facts give ordinary operator estimates for the filtered kernels.

Only after leaving the OS spaces are the three ordinary scalar Fourier filters combined. The mixed point-test numerator has an additional \(R^{-2}+\lambda_L(p)\), and its three-dimensional integral needs \(2s>2m+5\); the proof uses \(s\ge m+3\), so no divergent \(s=2\) shortcut is present. The two-ended estimate gives \(R^{-5}\), while a centered nearest-neighbor bond at the other end has OS cost \(CR^{-1}\) by Lebowitz and the infrared bound, giving the mixed \(R^{-7/2}\). Any single distant nearest-neighbor bond automatically satisfies the common separation geometry; arbitrary independently placed two-spin endpoints were not substituted for it.

For any positive-half bond \(b_e\), the reflected \(T^nq\) has time \(-n-1\), whereas every endpoint of \(T^Rb_e\) has time at least \(R+1\). The anchor distance is at least \(R+n+c\). B5 constants are uniform in anchors and there are only finitely many bond directions, hence
\[
|\langle a,T^Rb_e\rangle_\theta|
\le C\sum_{n\ge0}(n+1)(R+n+1)^{-7/2}
\le C(R+1)^{-3/2},
\]
uniformly over the original positive-half location of \(e\). Absolute convergence permits the scalar pairing to pass through the OS-convergent series. For a finite real bond source this becomes
\[
|\langle a,T^Rb\rangle_\theta|
\le C\|c\|_{\ell^1}(R+1)^{-3/2}.
\]

The coefficient norm is essential. Pointwise tests against every fixed bond, or density of their finite linear span, give no uniform bound for the growing coefficients required to approximate \(a\) at scale \(R\). ES21 is not an operator-norm estimate for \(T^Ra\), and the author correctly does not use it as one.

## 6. The susceptibility coefficient certificate, ES22–ES31

The actual MMS point ordering gives, for fixed \(\delta>0\),
\[
\sup_{|z|_\infty\ge\delta R}G(z)\le C_\delta\chi_R/R^3.
\]
Indeed take a box of radius
\(\lfloor\min(\delta/4,1/2)R\rfloor\); every point \(u\) there satisfies \(3|u|_\infty\le|z|_\infty\), and the box contains at least \(c_\delta R^3\) sites for large \(R\). MMS gives \(G(u)\ge G(z)\); summing and bounding by \(\chi_R\) proves the estimate. This is valid at arbitrary larger separations and needs no \(G(z)\sim|z|^{-p}\) assumption.

Suppose ES25 holds with one constant for every sufficiently large integer \(R\). Every endpoint of a reflected \(T^Rb_e\) lies at time at most \(-R-1\), whereas every endpoint of \(T^Rb_f\) lies at time at least \(R+1\). Each cross spin distance in the two Lebowitz products is therefore at least \(2R+2\). Centering removes the internal product term. For a finite signed coefficient array,
\[
\begin{aligned}
0\le\|T^Rb_R\|_\theta^2
&\le \sum_{e,f}|c_{R,e}c_{R,f}|
  \bigl[G(\theta e^- -f^-)G(\theta e^+-f^+)
       +G(\theta e^- -f^+)G(\theta e^+-f^-)\bigr]\\
&\le C(\chi_R/R^3)^2\left(\sum_e|c_{R,e}|\right)^2
\le C R^{-2}.
\end{aligned}
\]
The displayed geometric distances refer to the translated endpoints. The inequality uses absolute coefficients; it does **not** claim a signed Wick domination. Contraction of \(T\) then gives
\[
\|T^Ra\|_\theta
\le\|a-b_R\|_\theta+\|T^Rb_R\|_\theta\le C/R.
\]
Thus the susceptibility budget \(R^2/\chi_R\) is exactly sufficient. There is no missing factor of \(R\), source-volume factor, or normalization switch.

With \(m=\lfloor R/2\rfloor\), bounded functional calculus gives
\[
\|T^Rq\|_\theta
=\|(I-T)^2T^{R-m}T^ma\|_\theta
\le\sup_\lambda(1-\lambda)^2\lambda^{R-m}\,\|T^ma\|_\theta
\le CR^{-3}.
\]
For a compact smooth profile supported in \(t>\delta\), each nonzero packet term \(T^{t-1}U_zq\) has \(t-1\ge\delta N/2\) for large real \(N\). Its norm is \(O(N^{-3})\); its coefficient absolute sum is \(O_h(N^3)\). The triangle inequality therefore proves the raw packet norm \(O_h(1)\), and its square is \(O_h(1)\) as stated. Integer \(R\) control suffices for all real mesh parameters \(N\), since the packet translations themselves are integer.

The finite-Gram alternative ES30 has \(M_R=\lceil R^2\rceil\), so the existing tail bound gives
\(\|a-a_{M_R}\|\le C/R\). Combining this with
\(\|a_{M_R}-b_R\|^2\le C_*/R^2\) implies ES25 with a changed constant. Every entry in that quadratic form is a true centered reflected four-spin covariance in the fixed state. The family is finite at each \(R\), but no uniform verification in \(R\) is claimed.

The explicit coefficient count is exact: \(q\) consists of four distinct tangential edges of coefficient magnitude \(1/2\), and different normal translates lie in distinct time planes. Thus
\[
\sum_e|c_e(a_M)|=2\sum_{n=0}^M(n+1)=(M+1)(M+2).
\]
The available truncation error requires \(M\asymp R^2\) for an \(O(R^{-1})\) upper bound, giving cost \(O(R^4)\), while ES25 permits only \(O(R^2/\chi_R)\). This mismatch is a limitation of the available construction, not a lower bound on the actual truncation error or all possible approximants.

The stronger uniform \(\ell^1\) approximation premise discussed afterward is also correctly conditional. Passing a fixed \(T^R\) through an OS-norm approximation with bounded coefficient masses would give \(\|T^Ra\|\le C\chi_R/R^3\). If an extra pointwise power \(p>1\) were supplied, the same bound becomes \(CR^{-p}\), and packet norms become \(O(N^{1-p})\) after the two normal differences. None of those additional premises is asserted to hold.

## 7. Exact finite counterexample, ES32–ES40

### 7.1 Geometry, parity, and the Gaussian benchmark

The graph has nine time planes, each a free \(3\times3\) grid. Thus it has \(9\cdot9=81\) vertices and \(9\cdot12+8\cdot9=180\) nearest-neighbor edges. Every edge has \(\beta=\frac12\log5>0\). Reflection \(t\mapsto8-t\) fixes the middle plane \(t=4\). Given the nine spins in that plane, the two halves are independent and their conditional measures are reflections of one another. Hence every strict positive-half cylinder \(F\) satisfies the native site RP identity
\[
E[(\theta\overline F)F]
=E\bigl|E[F\mid\sigma|_{t=4}]\bigr|^2\ge0.
\]
All primitive spins in \(X_8\) are at time \(8\), four layers from this plane.

Planar coordinate exchange fixes \(S_t\) and negates \(A_t\) and \(X_t=S_tA_t\), so
\(EX_t=E(S_0A_8)=E(A_0S_8)=E(S_tA_t)=0\).
The source is even under simultaneous spin flip and is exactly twice the symmetric tangential bond difference at its anchor; the direction means cancel by the same symmetry.

The spin covariance matrix is positive definite because every spin configuration has positive probability and a nonzero linear spin polynomial cannot vanish on all sign configurations. A centered Gaussian vector with that covariance therefore exists. Wick expansion, with the displayed zero mixed covariances and zero internal means, gives exactly
\[
W_\theta(X)=E(S_0S_8)\,E(A_0A_8).
\]
Thus the benchmark is the centered Gaussian model with the **same actual finite spin covariance**, not a separately chosen continuum or lattice GFF. The finite Ising linear reflection block is PSD, which also supplies the usual Gaussian polynomial reflection positivity, although only the explicit fourth-moment formula is required for the counterexample.

### 7.2 Author transfer checked and an independent algorithm run

For an edge, \(e^{\beta\sigma_u\sigma_v}=e^{-\beta}5^{1_{\{\sigma_u=\sigma_v\}}}\). The common factor \(e^{-180\beta}\) cancels, so planar and cross-plane weights are exactly the integer expressions ES37. The author's initial row \(w(s)f(s)\), eight updates multiplying by the cross matrix and the next planar weight, and final contraction against \(f\), count each of nine planar and eight transverse edge layers exactly once. Its bit-pair update is the tensor product of nine identical positive matrices \(\begin{pmatrix}5&1\\1&5\end{pmatrix}\), with no truncation or floating arithmetic.

I did not rerun the author's script in place, because its main function writes its JSON beside the source. Instead I wrote and ran
`audit-old/even-sector-review/independent_half_transfer.py`.
This uses a separately constructed list of the 12 planar edges and direct cross entries
\(V(s,t)=5^{9-\operatorname{popcount}(s\mathbin{\mathrm{xor}}t)}\).
It performs four dense Hamming-distance transfers for each observable. The middle-plane weight is omitted from the fourth update, giving the conditional half numerator \(L_f(s_4)\). The full quantities are then computed by the exact gluing formula
\[
Z=\sum_{s_4}w(s_4)L_1(s_4)^2,\qquad
N_f=\sum_{s_4}w(s_4)L_f(s_4)^2,\quad f=S,A,X.
\]
This is a four-step central-plane reconstruction, rather than a copy of the author's eight-step tensor transform. Mixed and mean numerators are the corresponding cross products and vanish as exact integers.

The command
`uv run --offline python audit-old/even-sector-review/independent_half_transfer.py`
finished with exit code zero. It independently reproduced the common divisor, the four reduced unnormalized values, the positive difference numerator, and both rational reflection norms, and asserted equality with the frozen author JSON. The certificate retains no floating-point inference.

The positive reduced numerator is
\[
\begin{split}
N_XZ-N_SN_A={}&
113426674381952906147813063821647518715427965261756370123182050831681370608057589308316382992090614770379083787022052203038024265689179687500000000000000000000000\\
&>0.
\end{split}
\]
Both \(N_S,N_A>0\), so
\[
E(X_0X_8)>E(S_0S_8)E(A_0A_8)>0
\]
holds exactly. The small relative excess in the author's optional decimal is not a rounding artifact.

The independent artifacts are:

| Object | Bytes / lines | SHA-256 | Git object hash |
|---|---:|---|---|
| `independent_half_transfer.py` | 3,865 / 94 | `fe87de21f2061ef8b1897436e514ec14597e836f83b1b6c9cbd6cf9e410735e6` | `430d91c7e45f5c840d4ca54d6a743a47458e80b7` |
| `independent_half_transfer_certificate.json` | 1,900 / 21 | `fd793cc5606cd510258a3cd5a063a630e2a8272304fb3d000ab48bad5481f44b` | `9a03fb4ec9dbbb29f855107ab678cf67d03d28e3` |

### 7.3 Exactly what this counterexample refutes

The example retains actual bounded Ising spins, an even directional nearest-neighbor product stencil, homogeneous ferromagnetic couplings, a strictly separated native site reflection, and the same-spin-covariance Gaussian benchmark. Those properties alone do not imply the coefficient-one inequality ES32. Applying entrywise Lebowitz upper bounds after taking a signed directional difference would be an invalid step, and this example demonstrates the failure within actual finite Ising laws.

The graph is a finite free box at a specified coupling. It is not a translation-invariant infinite critical state; its normal extent also differs from its planar extents. The proof does not claim the full original critical geometry or every cubic symmetry of an infinite state. It does not rule out a larger comparison constant, an improved critical spectral exponent using new critical information, or ES25. Its exact finite transfer is a proof of one finite counterexample, not numerical evidence for or against the full critical theorem.

## 8. Final adoption boundary

The actual results that may be adopted from this candidate are:

1. the even-sector orthogonality and two well-defined inverse second-order spectral vectors;
2. their first-power spectral mass bounds and the exact equivalent formulations of the missing second-power improvement;
3. the normal series, its tail and translated-norm estimates, and its uniform mixed pairing estimate against specified finite bond sources;
4. the implication from the explicitly unproved susceptibility-budget approximation ES25, or its finite-Gram sufficient version ES30, to normal sixth-power decay and all-real-scale bounded raw reflection packets;
5. the exact finite Ising counterexample to the sharp signed Wick reflection comparison.

The manuscript supplies no actual solution to ES25 or ES30, no joint or normal sixth-power estimate, no nonzero separated tensor response, and no new full-lattice non-Gaussianity or SG4b result. It does not identify an OS inverse vector with an independent Gaussian contact variable. A source upper bound would still need the response and continuum interfaces before it could advance the special-conformal construction.

All of these limitations are already explicitly stated in the frozen author text. The review found no necessary mathematical correction.
