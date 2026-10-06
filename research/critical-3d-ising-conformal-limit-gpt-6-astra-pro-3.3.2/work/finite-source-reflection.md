# Finite-source reflection and a sharper native old-core bound

Research date: 2026-10-06 UTC. Author: interaction_batch16, unit 3.3.2. Source checkpoint supplied by root: `ddff5bbf64b1068af6b1abfe727342a64bf02927`; own preceding publication: `bfe620bfd789c0d0b9aac7b5f316db4e8df96658`. This independent supplement is staged outside the repository. The previously reviewed RD and NH manuscripts are unchanged. The original fixed-power, full-sequence non-Gaussian conformal-limit problem remains open.

## 1. Result

The old-core theorem NH6 admits a stronger coefficient. Its original parity-transport proof pays `2^m t^(-3n)(3n+2m+1)`. Applying the reflected-current involution directly to its finite auxiliary source sets removes the path-length cost and retains the core expansion weights.

Use exactly the native model, sampled first-exit history, count-dependent erasing rules and complete future revealed-record laws of NH1–NH4. In particular `K_0 subset E(Lambda_n)` is deterministic, `m=|K_0|>=1`, `R>n>=1`, `K_delta subset H_delta intersect K_0`, and `B_delta=H_delta minus K_delta`. Let `t=tanh J`, `J=beta_c`, and fix the native infrared constant by

\[
G(x)\le C_{\rm IR}/(1+\|x\|_\infty).
\]

Then the same actual mean future-record TV satisfies

\[
\boxed{
\mathcal E(R;K_0,K_\bullet)
\le \min\left\{1,
\frac{12m(J+2)C_{\rm IR}}{1+2R-n}
\left[(1+t)^m+2mt(1+t)^{m-1}\right]\right\}.
}
\tag{FS1}
\]

There is no exponential or linear path-length factor in `n`. Since `R>n`, the denominator is at least `R+2`. Thus sparse deterministic cores with `m=O(log R)` are controlled regardless of how widely their edges are spread inside `Lambda_n`, with the explicit growth condition in section 6. Arbitrarily growing recent deletions remain retained in the same original past law. The exponential cost in `m` has been reduced, not removed.

The new comparison is for the future revealed backbone and the counts it tests. It adds no untested current field to that record. It also keeps the sampled past fixed as the outer marginal, as in the original NH theorem.

## 2. A general finite-source reflected identity

Let `H={x_i=h}` be a vertex coordinate plane, let `theta` be its reflection, and let `Omega` be a finite free nearest-neighbor graph invariant under `theta`. Assume mirrored edge couplings agree and are nonnegative. Let `x` lie strictly on one side of the plane, call that side left, and put `b=theta x`. Let `A` be any even source set lying entirely strictly on the left. It need not contain `x`.

As in VC33, split physical edges into strict-left incident edges, strict-right incident edges, and plane edges. No nearest-neighbor edge joins a strict-left vertex directly to a strict-right vertex because the plane passes through lattice vertices. Keep the plane current `c` separately and fold the two half-currents onto the left half-space including the plane:

\[
M=n_-+\theta n_+.
\]

The exact finite identity is

\[
\boxed{
Z_\Omega^A[x\leftrightarrow H\text{ in }M]
=Z_\Omega^{A\triangle\{x,b\}}.
}
\tag{FS2}
\]

Here is the complete combinatorial reason. Fix all plane counts and folded counts. Label the folded strands, and color each left or reflected-right. For a folded physical edge with `M_e` strands and left count `a_e`, the current factorial identity is

\[
\frac{J_e^{a_e}}{a_e!}\frac{J_e^{M_e-a_e}}{(M_e-a_e)!}
=\frac{J_e^{M_e}}{M_e!}\binom{M_e}{a_e}.
\]

Hence every labeled assignment at fixed `c,M` has one common weight. If the folded graph connects `x` to the plane, choose a deterministic simple strand path to its first plane vertex, reading only the labeled folded graph. Exchange the two colors on that path. Interior off-plane vertices have two parity changes in each color. At `x`, both colors have one parity change, which unfolds to source toggles at `x` and `b`. At the plane endpoint the original total degree is unchanged, and all plane-edge counts remain unchanged. This is a weight-preserving involution from source set `A` to source set `A triangle {x,b}`, with the folded-hit event retained.

On the transformed side, `b` is the unique source strictly right of the plane. All other sources are strictly left. In any finite positive-support component, the number of sources is even. The component of `b` must therefore connect to some left source. Its path to that source hits the plane, and the right-hand portion reflected back gives a folded path from `x` to the plane. The folded-hit event is thus automatic for every transformed current. Equivalently, if the folded component of `x` misses the plane, its right-color restriction would be a finite graph with exactly one odd vertex, which is impossible. Summing all labeled assignments and all nonnegative integer counts proves FS2.

The first equality with the event retained is Duminil-Copin–Panis Lemma 2.3. The automatic transformed hit uses the strictly-left source hypothesis and proves the displayed specialization without dropping any other sources. No half-current independence is assumed. The argument still applies when `x` was not an original source, since then the transformed left source set simply gains `x`.

## 3. Native finite-source arms by one distant source pairing

Return to the homogeneous critical free state in dimension three. Let `A subset Lambda_n` be a fixed finite even source set and take an integer `R>n`. Write `g_A=<sigma_A>`, and let `mu^A` be the fixed-source free current measure. For each face let `b_(i,epsilon)=2 epsilon R e_i` be the reflection of the origin in that face plane.

Define the corresponding original first-face-hit event using a positive path entirely in `Lambda_R`, stopped at its first cube-boundary hit. This is a finite-edge cylinder. Its path lies in the original half-current up to its first plane hit and hence in the folded graph. For one face, apply FS2 in a symmetric finite exhaustion containing the fixed cube and all sources, divide by the vacuum partition function, and pass only this cylinder to the free limit. Carry this out separately for each face and sum after reaching the common infinite-volume law. It yields

\[
g_A\mu^A(0\leftrightarrow\partial\Lambda_R\text{ in positive support})
\le\sum_{i=1}^3\sum_{\epsilon=\pm1}
g_{A\triangle\{0,b_{i,\epsilon}\}}.
\tag{FS3}
\]

The reflected plane event itself was not passed through weak convergence. There is no need for one finite graph symmetric about two distinct parallel planes.

For completeness, the finite spin-correlation pairing upper bound needed next is

\[
g_{U\cup\{b\}}
\le\sum_{v\in U}G(b,v)\,g_{U\setminus\{v\}},
\qquad |U|\text{ odd},\quad b\notin U.
\tag{FS4}
\]

To prove it, place a current with sources `U union {b}` together with a vacuum current on the same finite graph. Their total component containing `b` has an even number of sources, so it contains at least one `v` in `U`. Sum that connection indicator over `v`. Switching `b,v` from the sourced current to the vacuum current turns its unnormalized mass into `G(b,v) g_(U minus {v})`. The source current itself already forces connectivity of `b,v` on the switched side, so no further indicator remains there. This gives FS4. Its finite fixed-source free limit follows term by term. The auxiliary two-current identity here is only a proof of a finite correlation inequality; the arm event in FS3 still belongs to one current.

Set `U=A triangle {0}`. It is odd, entirely inside `Lambda_n`, and excludes every `b_(i,epsilon)`. Equations FS3–FS4 therefore give the sharper source-sensitive form

\[
g_A\mu^A(0\leftrightarrow\partial\Lambda_R\text{ in positive support})
\le\sum_{i,\epsilon}\sum_{v\in A\triangle\{0\}}
G(b_{i,\epsilon}-v)\,
g_{(A\triangle\{0\})\setminus\{v\}}.
\tag{FS5}
\]

Since the even correlations in the last factor lie in `[0,1]` and `||b_(i,epsilon)-v||_infinity >=2R-n`, the native infrared bound implies

\[
\boxed{
g_A\mu^A(0\leftrightarrow\partial\Lambda_R\text{ in positive support})
\le\frac{6C_{\rm IR}|A\triangle\{0\}|}{1+2R-n}.
}
\tag{FS6}
\]

This inequality keeps the original source weight `g_A`; it does not divide by a possibly small source correlation. All parameters are fixed during each finite-volume passage. The resulting explicit inequality can then be used for changing source sets and radii.

## 4. Insert the exact auxiliary source set from native history

The independently reviewed NH12–NH18 reduce the actual history-averaged future-record comparison to

\[
\begin{aligned}
\mathcal E(R;K_0,K_\bullet)
&\le (J+2)\sum_{uv\in K_0}[S_u(R)+S_v(R)],\\
S_u(R)&\le\sum_{F\subset K_0}t^{|F|}g_{A(u,F)}
\mu^{A(u,F)}(0\leftrightarrow\Lambda_R^c\text{ in odd support}),\\
A(u,F)&=\{0\}\triangle\{u\}\triangle\partial F.
\end{aligned}
\tag{FS7}
\]

Those are actual positive partition identities and bounds. They preserve the exact original history normalizer before removing the nearby-history amplitude. The auxiliary source set is fixed by `u,F,K_0`, not by the exit point. Its root can have even parity and its source set can be empty; neither possibility is omitted.

Odd exit implies positive first hit of `partial Lambda_R`. For `A=A(u,F)`, the local odd source set in FS5 is

\[
U(u,F)=A(u,F)\triangle\{0\}=\{u\}\triangle\partial F,
\qquad |U(u,F)|\le1+2|F|.
\]

Applying FS6 in FS7 and retaining the original expansion factor `t^(|F|)` gives

\[
\begin{aligned}
S_u(R)
&\le\frac{6C_{\rm IR}}{1+2R-n}
\sum_{F\subset K_0}t^{|F|}(1+2|F|)\\
&=\frac{6C_{\rm IR}}{1+2R-n}
\left[(1+t)^m+2mt(1+t)^{m-1}\right].
\end{aligned}
\tag{FS8}
\]

The last equality is the binomial identity and its first derivative. The `2m` endpoint occurrences in FS7 prove FS1.

The same bound holds for erasing rules depending on exact past tested counts. NH24 refines the first-exit events by those counts, at fixed `F`; they remain disjoint, and their exact positive sums still give FS7. There is no additional count-tail cost. Since both compared laws have the same actual past marginal, their joint past-and-future TV is the integral of the conditional future TV in FS1. Thus every bounded test of the sampled past and the future revealed record has the corresponding bound. No claim is made for an appended unrevealed current exterior.

## 5. What is gained, and what normalization is still missing

Compared with the valid original NH proof, FS1 removes the `t^(-3n)` cost and the factor linear in `n`, and replaces `2^m` by the smaller `(1+t)^m` with an explicit polynomial prefactor. It requires no deterministic source-transport path. The full source-sensitive expression FS5 could be retained instead of bounding its local even correlations by one.

There is still a volume-exponential cost. The restored-edge expansion before NH15 has a denominator

\[
\sum_{F\subset K_\delta}t^{|F|}g^{H_\delta}_{\partial F}.
\]

The NH proof bounds it below by one to obtain a common positive sum over fixed source sets. This denominator depends on the entire actual deletion history and on the particular erased subset. It cannot be pulled outside the history sum as a fixed normalization by the identities proved here. Retaining it and the local correlations in FS5 may improve the estimate, but no such cancellation is established in this supplement. The remaining exponential is a limitation of this bound, not a claimed lower bound on the actual forgetting error.

## 6. Explicit growing-core consequences

For fixed `m`, FS1 is `O(1/R)` uniformly for all deterministic cores of that cardinality inside any `Lambda_n` with `n<R`, including `n=n(R)`. For varying `m`, its coefficient is at most

\[
C_J C_{\rm IR}\,m(m+1)(1+t)^m/R.
\]

Consequently `m<=c log R` gives a power-small, logarithmically integrable bound whenever

\[
c\log(1+t)<1,
\]

with any exponent `0<epsilon<1-c log(1+t)` after the polynomial factor is absorbed for large `R`. More generally the exact sufficient condition is the logarithm of the coefficient in FS1 being at most `(1-epsilon) log R-O(1)`.

For the complete old cube, `m<=6n(2n+1)^2`, so `n<=c(log R)^(1/3)` is allowed with

\[
24\log(1+t)c^3<1,
\qquad 0<\epsilon<1-24\log(1+t)c^3.
\tag{FS9}
\]

This improves the earlier sufficient leading coefficient `24 log 2`. All lower-order terms are `o(log R)` under this condition. No estimate for a core whose cardinality is a positive power of `R` follows from FS1. The primitive needed for fixed pure-power Gaussian normalization, and the full limiting field requirements, remain open.

## 7. Source and review boundary

This supplement was found after the complete independent review of the following frozen manuscripts. Their bytes remain unchanged:

* `batch16-amplitude-relative-deletion-potential.md`: SHA256 `1930996e76665ca5108f12bfebf2c05fdaa8dc32041071f1f5a070218c1e0568`, 16,763 bytes; all RD1–RD21 and prose read and reconstructed where used.
* `batch16-amplitude-native-history-forgetting.md`: SHA256 `0869b7876ddd42be48a3d9e7dffd61e5a7a96c208d320550d01c653baae0178c`, 23,020 bytes; all NH1–NH28 and prose read, including fixed-source concatenation, exact-count rules and retained-law limitations.
* The detailed independent review is `batch16-interaction-review-native-history-forgetting.md`, SHA256 `2c89ad5088e98a45e386920e727e34298fdfba1949204303a97105fd1ee67e60`.

The primary reflected-current material is [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), the full folded-edge definitions, Lemma 2.3 and its complete proof, and Lemma 2.4 and its complete proof. These were read directly in the current batch. FS2 checks the general strictly-left source hypothesis, including sources not containing the algorithm root, and reconstructs the finite weight-preserving map. The pointwise native infrared statement is the paper's equation (1.6), retained as a published input. No global infinite folded-event equality is adopted.

The finite switching and fourth-Ursell material in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), sections 3.1–3.2 through (3.14), was read in full for the local identities used in this batch. FS4 reconstructs its one-source-pair upper bound on a finite graph. It does not invoke a quantitative two-current connectivity theorem. Fixed-source free-current passage and the IIC assumptions used in FS7 retain the exact proof boundary recorded in the independent RD/NH review.

The initial finite-source reflection improvement was proposed by this author after completing that review. Root and amplitude independently identified that the switched sector has a unique right source, making the transformed plane hit automatic and upgrading the finite relation to the exact equality FS2. Their check is recorded as collaboration; the complete proof is retained above. Independent final review of this new supplement is still required before repository incorporation. No mathematical executable, simulation, current-count cutoff, or scaling fit was run. Byte hashing is metadata only.
