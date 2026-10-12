# Replication, worst source directions, and the moving Gram source operator

2026-10-12 UTC. Ising 3.3.5 author candidate by /root/review_sixth_curvature. This is separate from the frozen AN note and the earlier Z review. No frozen manuscript or repository path is changed. A separate independent nonauthor review is required before adoption.

## 1. What is proved, and what is still undecided

The source-metric operator in AM26 is a legitimate sufficient interface, but a graph-independent positive-time operator moment bound for it is exactly as strong as a deterministic bound over **all real fields**. This follows from independent finite-block replication and the full support of every actual Gaussian output law. The normalization in AM26 does not suppress a bad block when an operator norm chooses the worst source direction.

In particular, there is **no graph-independent modulus tending to zero with time** for any positive moment of
\(\|\mathcal A_t-\mathcal A_0\|_{\rm op}\), even for independent unbiased spins with the exact rate calibration \(q=w/\max F\), \(qF=w\), and \(\rho=1\).

This does not disprove the bounded-moment interface actually sufficient in AM29. A uniform constant is compatible with the obstruction. For independent spins the exact bound is \(4/3\), at every field and every time, so that class does satisfy the bounded interface.

The same example also gives a constructive distinction. Its actual source-defect direction, averaged in the complete tensor norm, obeys the sharper graph-independent estimate

\[
E\frac{\|(U_{h(t)}-U_0)d(t)\|_2^2}{Z_0}
\le1680\,t^4.
\tag{GO1}
\]

Thus the worst-direction operator fails to be uniformly close to its initial value while its application to the actual correlated defect remains small. No failure of the original \(T_0\) relative upper follows. Section 7 records an exact alternative Gram-pair interface that preserves replication averaging, without claiming that its missing moving kernel has been paid in interacting models.

The unresolved question is whether the interacting class admits a finite universal all-real-field constant for this normalized operator, or a counterexample with unbounded real-field operator norm. The results here do not settle that question.

## 2. The unchanged source metric

Take the finite zero-field ferromagnet and original nonnegative source/rates of AM:

\[
X=\sum_iw_i\sigma_i,\quad F=Gw,\quad a_i=q_iF_i,\quad
q_iF_i\le w_i,\quad \rho=\|\sqrt QG\sqrt Q\|_{\rm op}\le1.
\]

Let \(I=\{i:q_i>0\}\) be the active observation set. Every real field mentioned below is a vector on \(\mathbb R^I\), extended by exactly zero on unobserved sites. Gaussian full support is invoked only on \(I\); it supplies no arbitrary field at a zero-rate hidden site.

Define \(U_h\) as the full source-column map on all physical sites, retaining every ordered observer triple in \(I^3\):

\[
(U_h b)_{jkl}
=-\sqrt{q_jq_kq_l}\,
\kappa_{4,h}\!\left(\sum_i b_i\sigma_i,\sigma_j,\sigma_k,\sigma_l\right).
\]

The normalized operator alone has source domain \(S=\{i:a_i>0\}\), exactly as in AM section 7. Write \(U_{h,S}\) for this column restriction. No term is removed from the original full \(X\), from \(F\), or from a full-source expression \(U_hw\); the vectors \(a,d\) themselves have support in \(S\). Use

\[
H=U_0^{\mathsf T}U_0,\quad Z_0=a^{\mathsf T}Ha>0,\quad
\nu_i=\frac{a_i(Ha)_i}{Z_0}.
\tag{GO2}
\]

On \(S\), the actual source covariance and defect are
\(c_i(t)=\operatorname{Cov}_{h(t)}(X,\sigma_i)\),
\(\ell_i(t)=1-c_i(t)/F_i\), and \(d_i(t)=a_i\ell_i(t)\).
Set \(d_i=0\) outside \(S\). All these use the unchanged full \(X\).

The zero-field fourth-Ursell sign makes \(U_0\) entrywise nonnegative, hence \(H\) entrywise nonnegative. On each retained column the ordered \(iii\) coefficient of source \(\sigma_i\) is \(2q_i^{3/2}>0\). Thus \(\nu_i>0\), and \(\sum_i\nu_i=1\).

With all displayed diagonal entries indexed by \(S\), AM26 is exactly

\[
\mathcal A(h)=Z_0^{-1/2}U_{h,S}
  \operatorname{diag}\!\left(\frac{a_i}{\sqrt{\nu_i}}\right)
=U_{h,S}\,\operatorname{diag}\!\sqrt{\frac{a_i}{(Ha)_i}}.
\tag{GO3}
\]

The cancellation in the second expression is useful. Its initial operator norm is one, by the weighted-row identity in AM27. Set

\[
k_M(h)=\|\mathcal A_M(h)-\mathcal A_M(0)\|_{\rm op},
\qquad K_{M,t}=k_M(h(t)).
\tag{GO4}
\]

Here \(M\) labels the entire finite model, source, and original rates. For each fixed model, \(k_M\) is continuous in its active real fields and bounded: finite-order cumulants of bounded spins are uniformly bounded in the field, and the diagonal normalization in GO3 is finite and fixed.

No new source is separately adapted in these definitions. The zero-energy case \(Z_0=0\) is excluded from these normalized operators, as it is in AM section 7.

## 3. Replicating complete finite experiments gives a direct sum

Fix one admissible model \(M\), and form \(N\) independent copies. The original source in the product model is the sum of the full original sources in all copies, with unchanged coefficients \(w\) in each copy. The observation rates in every copy are the original \(q\), and the Gaussian channels are independent between copies.

The model stays zero-field and ferromagnetic. Its source covariance vector is the repeated vector \(F\): cross-copy terms vanish by independence and zero means. Hence its adaptation is unchanged and its covariance operator norm is \(\rho\). Its positive source/rate vectors are complete repeated vectors, not a selected copy substituted for the full source.

At any actual or deterministic collection of fields, the posterior still factors by copies. A source-column cumulant vanishes unless its source and all three observer occurrences lie in that same copy. Thus, with zero rows for mixed-copy observer triples retained,

\[
U_h^{(N)}=\bigoplus_{b=1}^{N}U_{h^{(b)}},
\quad H^{(N)}=\bigoplus_{b=1}^{N}H,\quad
Z_0^{(N)}=NZ_0,\quad
\nu_{b,i}^{(N)}=\nu_i/N.
\tag{GO5}
\]

The rows suppressed by the direct-sum notation are exactly zero and form an orthogonal zero subspace; no nonzero ordered tensor entry is omitted. Substituting GO5 into AM26, the factor \(N^{-1/2}\) from \(Z_0^{(N)}\) cancels the factor \(N^{1/2}\) from \(\nu_{b,i}^{-1/2}\). Consequently,

\[
\boxed{\quad
\mathcal A^{(N)}(h)
=\bigoplus_{b=1}^{N}\mathcal A(h^{(b)}),\qquad
K_{M^{(N)},t}=\max_{1\le b\le N}K_{M,t}^{(b)}.
\quad}
\tag{GO6}
\]

Under the actual product output law, the last variables are independent copies with the one-block actual distribution.

This maximum is specific to the operator norm. For example, the full original-source energy and its initial normalization instead satisfy

\[
E\|U_h^{(N)}w^{(N)}\|^2
=N E\|U_h w\|^2,\qquad
\|U_0^{(N)}w^{(N)}\|^2=N\|U_0w\|^2.
\tag{GO7}
\]

Their ratio is unchanged by replication. The operator can choose a source direction concentrated in the most atypical block; the fixed full-source ratio in GO7 averages those blocks.

## 4. Positive-time uniform operator moments equal an all-field supremum

Let \(\mathscr C\) be any class of the admissible finite experiments that is closed under the replication just described. Define, as extended nonnegative numbers,

\[
\mathfrak B=\sup_{M\in\mathscr C}\sup_{h\in\mathbb R^{I_M}}k_M(h),
\qquad
\mathfrak C_p(t)=\sup_{M\in\mathscr C}E K_{M,t}^{\,p}.
\]

Then for every \(t>0\) and every \(p>0\),

\[
\boxed{\qquad \mathfrak C_p(t)=\mathfrak B^p.\qquad}
\tag{GO8}
\]

To prove this, fix \(M\). On its active coordinates the actual field law is the finite Gaussian mixture

\[
h_i(t)=tq_i\sigma_i+\sqrt{tq_i}\,Z_i.
\]

Every \(q_i\) in this space is positive. Each component has strictly positive density on all of \(\mathbb R^{I_M}\), so the mixture has full support. By continuity of \(k_M\), its essential supremum under this actual law equals its supremum over all real fields, say \(b_M\).

The maximum of \(N\) independent copies of \(K_{M,t}\) increases almost surely to \(b_M\). For each \(r<b_M\), the probability that all \(N\) copies are at most \(r\) is \((P(K_{M,t}\le r))^N\), which tends to zero; a countable increasing sequence of such \(r\)'s proves the assertion. Since \(b_M<\infty\), bounded or monotone convergence gives

\[
\lim_{N\to\infty}E K_{M^{(N)},t}^{\,p}=b_M^p.
\]

Closure under replication gives \(\mathfrak C_p(t)\ge b_M^p\), and then the supremum over \(M\) gives the lower bound in GO8. The upper bound is immediate from the definition of \(\mathfrak B\). The proof also covers \(\mathfrak B=\infty\).

Thus a finite universal moment bound at even one fixed \(t>0\) would prove a universal deterministic all-field bound. Conversely, such a deterministic bound would prove all the moment bounds at every time. Rare-field probabilities at a small positive time cannot improve this particular graph-uniform interface.

For the class defined solely by the adaptation inequalities, a related homogeneity is instructive. Replacing all rates by \(cq\), \(c>0\), while comparing the deterministic maps at the same physical field \(h\), gives

\[
a\mapsto ca,\quad U_h\mapsto c^{3/2}U_h,\quad H\mapsto c^3H,
\quad Z_0\mapsto c^5Z_0,\quad \nu\mapsto\nu,\quad
\mathcal A(h)\mapsto\mathcal A(h).
\tag{GO9}
\]

With strictly positive source weights, sufficiently small \(c\) enforces both rate/covariance caps for any fixed positive rate shape. This invariance is a statement about the deterministic all-field problem. It does not identify the observation distribution at unchanged time after the rates are scaled, and it does not preserve an externally fixed exact normalizer if that normalizer is required independently.

The class with the exact algebraic calibration \(q=w/\max F\) is itself closed under identical-block replication, so GO8 also applies within that class, without using GO9.

## 5. Independent spins disprove every vanishing uniform modulus

Take \(n\) independent unbiased spins, \(w_i=q_i=1\). Then \(F_i=a_i=1\), \(qF=w\), \(\rho=1\), \(Z_0=4n\), and \(\nu_i=1/n\). This is also the exact calibration \(q=w/\max F\).

All mixed-site cumulants vanish even after observation. Put

\[
m_i(t)=\tanh(t\sigma_i+\sqrt t\,Z_i),\qquad
\ell_i(t)=m_i(t)^2,
\]

and define \(g(m)=-2+8m^2-6m^4\). The only nonzero entry of the \(i\)-th normalized operator column is at the ordered triple \(iii\):

\[
\mathcal A_t e_i=-\tfrac12g(m_i)e_{iii},\qquad
\mathcal A_0e_i=e_{iii}.
\]

Therefore

\[
\boxed{\quad
K_t=\max_{1\le i\le n}\{4\ell_i-3\ell_i^2\},\qquad
0\le K_t\le4/3.
\quad}
\tag{GO10}
\]

The quadratic \(4x-3x^2\) attains \(4/3\) at \(x=2/3\). At every \(t>0\), the independent actual fields have full support, so \(\ell_i\) has positive probability in every neighborhood of \(2/3\). Hence for all \(p>0\),

\[
\lim_{n\to\infty}E K_t^p=(4/3)^p.
\tag{GO11}
\]

For any proposed graph-independent bound \(E K_t^p\le\omega_p(t)\), valid over a positive interval and all these finite models, GO11 forces \(\omega_p(t)\ge(4/3)^p\) at every \(t>0\). In particular \(\omega_p(t)\) cannot tend to zero as \(t\downarrow0\).

This phenomenon is not an assertion that any one fixed finite model has a discontinuity at zero. For fixed \(n\), \(K_t\to0\) in every finite moment, and more precisely

\[
\lim_{t\downarrow0}\frac{E K_t^p}{t^p}
=4^p E\left(\max_{1\le i\le n}Z_i^2\right)^p.
\tag{GO12}
\]

Use the same underlying spins and normals, \(\ell_i/t\to Z_i^2\), and
\(\ell_i/t\le(|Z_i|+1)^2\) for \(t\le1\), to justify dominated convergence. The growing maximum in GO12 explains which source-space operation obstructs a uniform vanishing estimate.

The vanishing-modulus obstruction persists if finite graphs are required to be connected but arbitrarily small positive pair couplings are permitted. For a fixed \(n\), connect these spins in a path with coupling \(\eta>0\), keep \(w_i=1\), and take \(q_i=1/\lambda_\eta\), where \(\lambda_\eta=\max_i(G_\eta w)_i\). As \(\eta\downarrow0\), these models and rates converge to the independent model. Their finite posterior cumulants, source metric, and actual-output operator moments converge as well: Gaussian mixtures can be coupled through finitely many spin states and common noises, while all normalization denominators stay positive and bounded away from zero for this fixed \(n\). Uniform finite-spin cumulant bounds provide domination. First choose \(n\) in GO11 and then small positive \(\eta\). Thus connectedness alone does not restore a graph-independent vanishing modulus. This observation does not impose the original fixed critical coupling, cubic free-box geometry, or Gaussian source profile.

## 6. The actual defect direction remains small in the same example

More generally, take independent unbiased spins with arbitrary nonnegative source coefficients and active rates satisfying \(0<q_i\le1\). Here \(F_i=w_i\), so \(a_i=q_iw_i\). Direct computation gives

\[
Z_0=4\sum_i w_i^2q_i^5,\qquad
\nu_i=\frac{4w_i^2q_i^5}{Z_0},\qquad
\mathcal A_t e_i=-\tfrac12g(m_i)e_{iii}.
\tag{GO13}
\]

The exact covariance defect is \(d_i=a_i\ell_i\), and
\(\xi_i=\sqrt{\nu_i}\ell_i\). Therefore AM28's actual moving remainder has the exact complete norm

\[
\frac{\|(U_h-U_0)d\|^2}{Z_0}
=\|(\mathcal A_t-\mathcal A_0)\xi\|^2
=\sum_i\nu_i\,\ell_i^4(4-3\ell_i)^2
\le16\sum_i\nu_i\ell_i^4.
\tag{GO14}
\]

This sum is an average under the fixed original Gram marginal. It is not the maximum in GO10, and it retains the correlation of the operator and its actual source direction.

For completeness, the required scalar moment bound can be derived directly, without assuming the full AM theorem. In the actual single-spin channel at rate \(q_i\), its posterior mean satisfies
\(dm_i=\sqrt{q_i}(1-m_i^2)dW_i\). For \(\ell_i=m_i^2\), Itô's formula gives

\[
\frac d{dt}E\ell_i^k
=k(2k-1)q_i E[\ell_i^{k-1}(1-\ell_i)^2]
\le k(2k-1)q_i E\ell_i^{k-1}.
\]

Induction and integration yield

\[
E\ell_i(t)^k\le(2k-1)!!(q_it)^k.
\tag{GO15}
\]

All coefficients are bounded on the spin posterior's compact mean interval, so the Itô expectation step is justified. With \(k=4\), GO14 proves

\[
E\frac{\|(U_h-U_0)d\|^2}{Z_0}
\le1680\,t^4\sum_i\nu_iq_i^4\le1680\,t^4,
\]

as asserted in GO1. For integer \(p\ge1\), the same Jensen argument gives

\[
E\left(\frac{\|(U_h-U_0)d\|^2}{Z_0}\right)^p
\le16^p(8p-1)!!\,t^{4p}\sum_i\nu_iq_i^{4p}
\le16^p(8p-1)!!\,t^{4p}.
\tag{GO16}
\]

When all \(q_i=1\), the leading constant \(1680\) in GO1 is exact:
for any finite number of independent spins and any fixed positive source weights,
the expectation in GO14 divided by \(t^4\) tends to
\(16EZ^8=1680\). The same dominated-convergence bound used for GO12 proves this assertion.

For comparison, the fixed source direction itself satisfies

\[
E\frac{\|(U_h-U_0)a\|^2}{Z_0}
=E\sum_i\nu_i(4\ell_i-3\ell_i^2)^2\le48t^2,
\quad
\|U_h a\|^2\le Z_0.
\tag{GO17}
\]

The last inequality is pointwise, since \(|g(m)|\le2\). Thus the independent example has a strong relative energy upper while its graph-uniform operator increment does not vanish at small times. It is a counterexample to a proposed operator modulus, not to the original average-energy goal.

## 7. A Gram-pair remainder that preserves replication averaging

There is an exact alternative way to display the still-unpaid moving factor. Let
\(B_t=U_{h(t)}-U_0\), and set

\[
\gamma_{ij}=\frac{a_iH_{ij}a_j}{Z_0},\qquad
\mathcal R_t(i,j)=\frac{\langle B_te_i,B_te_j\rangle}{H_{ij}}
\quad\hbox{when }H_{ij}>0.
\tag{GO18}
\]

Here \(\gamma\) is the same symmetric probability array already underlying AM14. If \(H_{ij}=0\), set \(\mathcal R_t(i,j)=0\). This convention does not discard a moving term in the present finite ferromagnetic setting. Indeed, for retained \(i,j\),

\[
H_{ij}\ge4q_i^3G_{ij},
\]

by the \(iii\) observer row and the repeated-spin identity. If the two sites lie in the same positive-coupling connected component, a positive path term in the zero-field high-temperature expansion gives \(G_{ij}>0\). Otherwise they lie in independent components, and their posterior tensor columns, and their differences \(B_te_i,B_te_j\), have disjoint observer support at every real field. The moving inner product is then zero.

The actual complete source-defect remainder is consequently

\[
\frac{\|B_td(t)\|^2}{Z_0}
=\sum_{ij}\gamma_{ij}\ell_i(t)\ell_j(t)\mathcal R_t(i,j).
\tag{GO19}
\]

It is nonnegative as a whole; no sign is asserted for its individual moving Gram entries. Suppose the already stated scalar AM moment bound
\(E\ell_i^{2p}\le z_{2p}(t)\) is available, with integer \(p\ge2\) and \(p'=p/(p-1)\). Hölder on the product of the actual output probability and the deterministic probability array \(\gamma\), followed by Cauchy–Schwarz in the two defects, gives

\[
\boxed{\quad
E\|B_td(t)\|^2
\le Z_0\,z_{2p}(t)^{1/p}
\left(E\sum_{ij}\gamma_{ij}|\mathcal R_t(i,j)|^{p'}\right)^{1/p'}.
\quad}
\tag{GO20}
\]

This is a reduction, not payment of its final factor in interacting models. It does not assume independence of either defects or moving Gram entries.

Under the replication in section 3, the array \(\gamma\) is copied in block-diagonal form and divided by \(N\), while each nonzero \(\mathcal R_t\) is the corresponding block quantity. Consequently

\[
E\sum\gamma^{(N)}|\mathcal R_t^{(N)}|^{p'}
=E\sum\gamma|\mathcal R_t|^{p'}.
\tag{GO21}
\]

This interface retains an average instead of the maximum in GO6. It is not asserted to be universally implied by, or to imply, the operator-moment condition: the individual denominator \(H_{ij}\) can create a different difficulty when nonzero overlaps are small. The exact fact proved is its invariance under independent replication. In the independent-spin example \(\mathcal R_t(i,i)=(4\ell_i-3\ell_i^2)^2\), so GO15 supplies its small-time moments directly and the complete action bound GO1 is already paid.

## 8. Source, exploration, and adoption boundary

The complete source file all-moment-source-defect-v2.md by /root/advance_relative_transport was personally read, with particular attention to sections 3 and 7 and AM12–14, AM26–30. The exact local object has SHA-256 2fd52f50591b9e64fcabafb83b2929035ad5566b6f55907a48ed8eb9bfaade2d, 22,801 bytes / 359 LF. Its source/observation definitions and Gram metric are used here. GO20 explicitly retains the scalar-moment premise; the independent-spin results prove their own scalar bound in GO15. This note supplies no independent review vote for AM or its fixed-scale infinite-record passage.

The general zero-field fourth-sign input has the same primary scope as in the preceding Z review: Camia–Jiang–Newman, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), equation (6), for finite pair ferromagnets with repeated physical labels. Its statement was personally checked in that review; its complete published combinatorial ancestry is not newly re-audited here. The replication and independent-spin calculations are elementary finite cumulant, Gaussian-mixture, and operator identities. No current deletion kernel or positive-field coupling-monotonicity theorem is inserted.

An exploratory finite numerical search in operator_probe.py examined real-field operator increments on 160 small interacting models (2–5 spins) with varied source/rate shapes. It did not find an increment above \(4/3\) among its sampled fields. That is not a theorem, a certificate, or a determination of the all-field supremum in GO8, and none of the displayed proofs depends on the search. In particular, the absence of a found larger value does not justify claiming a universal \(4/3\), \(2\), or any finite constant for general interacting models.

This note does not repeat the previously recorded zero Taylor-radius obstruction. Its obstruction is the positive-time maximum over independently replicated physical source blocks under the actual output law. It does not transfer that artificial replication to the prescribed critical cubic-lattice Gaussian source. The general bounded-operator question, the averaged moving Gram kernel in GO20, the original fixed-small-time relative upper, and the original conformal scaling-limit problem remain unresolved.
