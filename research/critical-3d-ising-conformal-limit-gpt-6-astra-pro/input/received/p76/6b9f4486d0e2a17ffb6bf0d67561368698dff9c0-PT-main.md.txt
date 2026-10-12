# Joint mass and covariance trace moments under the original Gram law

**Unit:** Ising 3.3.5. **Date:** 2026-10-12 UTC.
**Mathematical authors:** /root and /root/review_current_occupation.
**Writing author:** /root/review_current_occupation.
**Status:** new finite analytical author manuscript; **zero independent
review votes**. The writer's earlier independent reviews of other
manuscripts do not constitute review of this new author work.
The original three-dimensional critical non-Gaussian conformal full
scaling-limit problem remains **OPEN**.

Keep the original initial Gram law \(\Pi_0\), the complete current
components \(C,D\), and the full source and rates of PG. Write
\[
 M_C=\operatorname{tr}B_C,\qquad
 \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2.
\]
For nonnegative integers \(p,m\), set \(n=p+2m\) and define
\[
 F_{0,0}=1,\qquad
 F_{p,m}=\frac{D_n\,p!\,m!}{(n-1)!(p+m)}
 \quad(n\ge1),\qquad
 D_n=2^{-n}d_n,\quad
 d_n=(-1)^n(\operatorname{sech}^4)^{(2n)}(0).                 \tag{PT1}
\]
Then, for all nonnegative integers \(p,m,u,v\),
\[
 \boxed{\quad
 E_{\Pi_0}[M_C^p\tau_C^m M_D^u\tau_D^v]
 \le F_{p,m}F_{u,v}.
 \quad}                                                       \tag{PT2}
\]
The unchanged Gram factor is paid once, through the exact tensor inner
product in §5. The components need not be independent under \(\Pi_0\).

There is also a simultaneous positive-polynomial estimate. Define
\(W_0(M,\tau)=1\) and, for \(n\ge1\),
\[
 W_n(M,\tau)=
 \sum_{\substack{p,m\ge0\\p+2m=n}}
 \frac{(n-1)!(p+m)}{p!\,m!}M^p\tau^m .
                                                                  \tag{PT3}
\]
Then
\[
 \boxed{\quad
 E_{\Pi_0}[W_n(M_C,\tau_C)W_r(M_D,\tau_D)]
 \le D_nD_r,\qquad n,r\ge0,\quad D_0=1 .
 \quad}                                                       \tag{PT4}
\]
In particular the first four retained polynomials are
\[
 M,\qquad M^2+\tau,\qquad
 M^3+4M\tau,\qquad M^4+9M^2\tau+6\tau^2,                     \tag{PT5}
\]
with marginal costs \(2,14,188,4016\), respectively.

The \(M\) and \(M^2\) results retain GM/HM priority.
More precisely, **DC5 already pays \(M^2+\tau\) and additional positive
matrix contractions at cost 14**, and DC6–7 already pay the first
trace moment and its combined total-mass consequence. No new low-order
priority is claimed for those results. The present extension extracts
all mixed powers and their simultaneous polynomials from PG's already
paid derivative, and proves original-Gram joint and exponential
consequences. [PG, PG21–27; HM, HM12–14; DC, DC4–7]

## 1. Original finite model and all degenerate channels

Use a finite loopless graph \(\Lambda\), finite pair couplings
\(J_e\ge0\), free boundary and zero external field. Keep
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad V=E_0X^2,\qquad
 q_i\ge0,\quad q_iF_i\le w_i .                                \tag{PT6}
\]
All weights and rates are finite. The original Gaussian-source choice
\(q_i=w_i/\lambda_R\) is covered when its actual adaptation in PT6
holds. The full source, original variance and actual observation
experiment are unchanged.

Weighted tensor indices and field derivatives run over
\(I_*=\{i:q_i>0,F_i>0\}\). Set
\[
 s_i=\sqrt{q_i}\sigma_i,\quad f_i=\sqrt{q_i}F_i>0,\quad
 A_{ij}=E_0s_is_j,\qquad \rho=\|A\|_{\rm op}\le1.
\]
This is PG/HM's source-active block, not an additional assumption on
unrelated blocks. The finite positive expansion gives \(G_{ij}>0\)
within each connected component of positive couplings; distinct
components are independent. A component with \(F_i=0\) has no positive
source coefficient. Its source cumulants and deletion-difference rows
vanish. Zero-rate rows vanish after weighting. A supported source-root
current component stays within a source-containing component, so its
full mass is its trace on \(I_*\). These facts justify the restriction
without deleting any positive Gram term. Adaptation gives \(Af\le f\);
the symmetric weighted Schur inequality gives \(\rho\le1\) on this
block, with no spectral cap claimed on unrelated source-free blocks.
[PG, §1; HM, §1]

Use normalized partitions \(Z_U(h)=2^{-|U|}\sum_{\sigma_U}
\exp(\sum_{e\subset U}J_e\sigma_e+\sum_{a\in U}h_a\sigma_a)\),
with \(Z_\varnothing=1\). If \(F_k>0\), retain
\[
 \alpha_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\quad
 Q_k(C)=\frac{\alpha_C^2}{F_k}\sum_xw_xW_{xk}(C),\quad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{\alpha_C}.
                                                                  \tag{PT7}
\]
Here \(W_{xk}(C)\) is the original complete union weight of two
integer currents with sources \((\{x\}\triangle\{k\},\varnothing)\),
with both marks retained and the union connected on \(C\).
All integer and positive even occupations remain; in particular
\(W_{kk}(\{k\})=1\). The full source mixture normalizes \(Q_k\).
Zero-correlation channels are retained with their zero unnormalized
weights, without dividing by \(G_{xk}\). [RP, §1; PG, PG6]

Extend complement observables by zero on deleted sites. At zero field
put
\[
 B_C=A-\widetilde A_{\Lambda\setminus C},\quad
 M_C=\sum_{i\in C}q_i=\operatorname{tr}_{I_*}B_C,\quad
 \tau_C=\sum_{a,b\in I_*}(B_C)_{ab}^2 .
                                                                  \tag{PT8}
\]
The symmetric matrix \(B_C\) is entrywise nonnegative; its diagonal is
\(q_i1_{\{i\in C\}}\). It is **not assumed positive semidefinite**.
Symmetry gives the trace-square equality defining \(\tau_C\).

Keep the one-source three-index tensor and its exact Gram law:
\[
 P_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
        =2f_kE_{Q_k}(B_C)_{ij},\quad T_0=\|P\|_{\rm HS}^2,
\]
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
                                                                  \tag{PT9}
\]
All observer sums are ordered and include diagonals and every physical
coincidence. If \(I_*\ne\varnothing\), then
\(P_{kkk}=2f_kq_k>0\) at an active root, and supported pairs have
\(g_k(C,D)\ge q_k^2>0\). Thus \(T_0>0\) and PT9 is a probability
law. If there is no active root, the source tensor vanishes and no
normalized \(\Pi_0\) or \(T_0\)-ratio is formed.
Bare \(Q_k\) remains meaningful when \(q_k=0,F_k>0\); it contributes
no active Gram root. We always use \(M^0=\tau^0=1\), including at zero.
[RP, RP1/RP3; PG, PG7–9]

## 2. Precisely reused PG derivative and sign inputs

For weighted coordinates \(z\), take physical fields
\(h_i=\sqrt{q_i}z_i\) on \(I_*\) and zero elsewhere, and let
\[
 \mathcal C(z)=\operatorname{Cov}_h(s),\quad
 r(z)=\operatorname{Cov}_h(X,s),\quad
 d_C(z)=\sqrt{D_q}(m_h-\widetilde m_h^C),
\]
\[
 H_C(z)=R_C(h)^2,\quad L_C(z)=M_C-\|d_C(z)\|^2,\quad
 \Delta=\sum_{a\in I_*}\partial_{z_a}^2.
\]
The old exact identity is
\[
 f_kE_{Q_k}[H_C(z)L_C(z)]=(\mathcal C(z)r(z))_k.
                                                                  \tag{PT10}
\]
The root factor \(f_k\), component law \(Q_k\), source and rates are
fixed at zero field and are not differentiated. [RP, RP8; PG, PG18]

For \(n\ge1\), PG defines
\[
 (\Gamma_n)_{kij}
 =(-1)^n\left.\partial_{z_i}\partial_{z_j}
       \Delta^{n-1}(\mathcal C(z)r(z))_k\right|_{0},
 \qquad
 \|\Gamma_n\|_{\rm HS}\le\frac{d_n}{2}\|P\|_{\rm HS}.          \tag{PT11}
\]
This is the weighted tensor: if
\(S_k(h)=\sum_aq_a\operatorname{Cov}_h(\sigma_k,\sigma_a)
\operatorname{Cov}_h(X,\sigma_a)\), then
\((\mathcal C r)_k=\sqrt{q_k}S_k\). There is no extra \(F_k\),
inverse rate or field derivative of the root weight.

We use precisely PG21–22 for the norm bound. Each even allocation of
the \(2n\) labelled derivatives between the two covariance factors is
a connected four-leaf network, with the full source once. PG's legal
cycle split preserves connectivity in every selected-anchor summand.
The final tree has one \(U_4\) core and three contractive observation
arms; its source arm is \((D_qG)^s w\le w\). The terminal one-spin
cost is \(K_2=2\), so each network costs \(\prod K/2\) in the original
\(P\) norm. The complete even allocations sum to
\(\frac12\sum_{a=0}^n\binom{2n}{2a}K_{a+1}K_{n-a+1}=d_n/2\).
These are existing PG results, read and checked for use here, not new
network or high-cumulant matching claims.

PG23 also gives the common-sign component expansion used below.
Writing \(\phi_C=\log R_C\), signed deletion tensors satisfy
\[
 \partial^{2a}\phi_C(0)=(-1)^aD_C^{(2a)},\quad
 \partial^{2a-1}(d_C)_u(0)=(-1)^{a-1}D_C^{(2a)}(u,\cdot),
 \qquad D_C^{(2a)}\ge0 .
\]
These all-order signs follow from the finite internally proved AM59
input used in PG10: integrate coupling monotonicity when all pins
survive, and use zero extension and the full sign when a pin is
deleted. Repeated pins, isolated retained spins and zero edges are
included. No unverified external auxiliary assertion is added.

The exponential partition formula for \(H_C=e^{2\phi_C}\) has common
sign \((-1)^a\) in total order \(2a\). For a positive even derivative
of \(L_C=M_C-\sum_ud_{C,u}^2\), the two odd allocations have the
same resulting sign \((-1)^b\) in order \(2b\); \(L_C(0)=M_C\ge0\).
Thus **every** labelled term of
\((-1)^n\partial_i\partial_j\Delta^{n-1}(H_CL_C)(0)\) is
nonnegative. In particular,
\[
 H_{ab}(0)=-2(B_C)_{ab},\qquad
 L_{ab}(0)=-2(B_C^2)_{ab},\qquad
 -\Delta L_C(0)=2\tau_C .                                    \tag{PT12}
\]
The last identity follows directly from
\(\partial_a(d_C)_u(0)=(B_C)_{ua}\) and \(d_C(0)=0\).
Neither it nor the termwise sign asserts a PSD deletion order.

## 3. The two disjoint labelled extraction paths

Fix \(n\ge1\), a supported \(C\), and a summand of \(\Delta^{n-1}\).
Let \(N=n-1\). The derivative occurrences are
\[
 i,\ j,\quad
 (\ell_1^{(1)},\ell_1^{(2)}),\ldots,
 (\ell_N^{(1)},\ell_N^{(2)}).
\]
Superscripts distinguish formal occurrences, whose two physical values
in each designated group are both \(\ell_a\). Groups themselves are
labelled \(1,\ldots,N\). Physical coincidences between different groups
or with \(i,j\) are allowed.

In both paths put the two designated observed occurrences \(i,j\)
together in one two-block of the \(H_C\) partition. This contributes
\(2B_{ij}\) after removing its sign. A remaining group used as a
single diagonal two-block contributes \(2M\) after its value is summed.
A pair of different groups may instead be connected by two cross
two-blocks. There are exactly two labelled cross matchings:
the first occurrence of one group may meet either occurrence of the
other, and the remaining edge is then fixed. Each matching contributes
\(4\sum_{a,b}B_{ab}^2=4\tau\); together they contribute \(8\tau\).
All these statements use the original ordered internal sums.

### 3.1. No derivatives on \(L_C\)

Suppose \(p\ge1\), \(m\ge0\) and \(p+2m=n\).
Use \(p-1\) single groups and \(m\) unordered pairs of groups.
The number of ways to choose these groups is
\[
 \frac{N!}{(p-1)!\,2^m m!}.
\]
The factor \(2^m\) divides interchange of the two original groups
inside each unordered pair; \(m!\) divides permutations of the pairs.
The \(2^m\) cross
matchings are still distinct partitions and contribute separately.
Including the observed block, the \(H\) partition has \(n\) blocks.

Multiplying the group contributions with \(L(0)=M\) gives exactly
\[
 \frac{N!}{(p-1)!\,2^m m!}\,
 (2B_{ij})(2M)^{p-1}(8\tau)^m M
 =\frac{2^n(n-1)!}{(p-1)!\,m!}\,M^p\tau^m B_{ij}.
                                                                  \tag{PT13}
\]
Empty products and \(0!=1\) cover \(n=1,p=1,m=0\).

### 3.2. One complete designated group on \(L_C\)

Suppose \(m\ge1\), \(p\ge0\) and \(p+2m=n\).
Choose one of the \(N\) complete designated diagonal groups as the
two derivative occurrences acting on \(L_C\). Its summed derivative
contributes \(2\tau\), by PT12. The observed \(i,j\) occurrences remain
on \(H_C\).

Among the remaining \(N-1\) groups, use \(p\) singles and \(m-1\)
unordered group pairs. There are
\((N-1)!/[p!\,2^{m-1}(m-1)!]\) group choices, with their cross
matchings as above. Therefore this disjoint family contributes
\[
 N\,\frac{(N-1)!}{p!\,2^{m-1}(m-1)!}\,
 (2B_{ij})(2M)^p(8\tau)^{m-1}(2\tau)
 =\frac{2^n(n-1)!}{p!\,(m-1)!}\,M^p\tau^m B_{ij}.             \tag{PT14}
\]
The smallest case \(p=0,m=1,n=2,N=1\) has one choice for \(L\)
and no remaining internal group on \(H\).

### 3.3. No overcount, including identical physical labels

A selected labelled term determines whether zero or two occurrences act
on \(L\). These two paths are disjoint. In the second path the designated
group on \(L\) is determined uniquely by that subset of occurrences;
there is no extra \(\binom{2n}{2}\) factor.

For either path, the remaining \(H\) two-block partition uniquely
identifies each single original group, each cross-linked pair of original
groups, and its one cross matching. Thus the combinatorial factors
count each chosen labelled partition once. At fixed \(n\), different
\((p,m)\) have different numbers of such singles and pairs, so their
selected term families are also disjoint.

This uniqueness concerns labelled occurrences, not numerical covariance
values. When two physical labels agree, different terms may evaluate to
the same product; the finite Leibniz and exponential formulas still count
them separately. The same holds for \(i=j\) and for complete coincidence
of all physical labels. A Laplacian power sums ordered group values and
does not identify the groups. No factorial is removed upon coincidence.

All unselected terms have the established sign. We may therefore add
PT13 and PT14, with an absent path assigned coefficient zero, and obtain
\[
 \begin{aligned}
 (-1)^n\partial_i\partial_j\Delta^{n-1}(H_CL_C)(0)
 &\ge K_{p,m}M_C^p\tau_C^m(B_C)_{ij},\\
 K_{p,m}
 &=\frac{2^n(n-1)!(p+m)}{p!\,m!}.
 \end{aligned}                                                 \tag{PT15}
\]
More strongly, the right side may be summed over all \(p+2m=n\):
\[
 (-1)^n\partial_i\partial_j\Delta^{n-1}(H_CL_C)(0)
 \ge 2^nW_n(M_C,\tau_C)(B_C)_{ij}.                            \tag{PT16}
\]
Partitions using higher cumulant blocks, longer cycles, or other
allocations to \(L\) are not claimed absent; they are positive terms
not retained in PT16.

## 4. Full tensor fees and coefficient checks

Define, for all \(p,m\ge0\),
\[
 (c_{p,m})_{kij}
 =2f_kE_{Q_k}[M_C^p\tau_C^m(B_C)_{ij}].                       \tag{PT17}
\]
Then \(c_{0,0}=P\). For \(n=p+2m\ge1\), differentiating PT10,
retaining PT15 and using the same fixed \(f_k\) gives
\[
 \Gamma_n\ge\frac{K_{p,m}}2c_{p,m}\ge0,\qquad
 \|c_{p,m}\|_{\rm HS}
 \le\frac{d_n}{K_{p,m}}\|P\|_{\rm HS}
 =F_{p,m}\|P\|_{\rm HS}.                                    \tag{PT18}
\]
The first comparison is entrywise; the norm comparison follows from
entrywise nonnegativity and PT11. For \((p,m)=(0,0)\) it follows
directly from \(c_{0,0}=P\), without defining \(\Gamma_0\) or an
inverse Laplacian.

Let \(c[W_n]=2fE_Q[W_n(M,\tau)B]\), interpreted with its full root
and observer indices. PT16 yields
\[
 \Gamma_n\ge2^{n-1}c[W_n],\qquad
 \|c[W_n]\|_{\rm HS}\le D_n\|P\|_{\rm HS},\qquad n\ge1.        \tag{PT19}
\]
The zero-order version is again \(c[W_0]=P\).

PG's scalar coefficients are
\(d_1=4,d_2=56,d_3=1504,d_4=64256\).
Substitution into the proven factors, by hand, gives:

| \(p,m\) | \(n\) | \(K_{p,m}\) | \(F_{p,m}=d_n/K_{p,m}\) |
|---|---:|---:|---:|
| \(1,0\) | 1 | 2 | 2 |
| \(2,0\) | 2 | 4 | 14 |
| \(0,1\) | 2 | 4 | 14 |
| \(3,0\) | 3 | 8 | 188 |
| \(1,1\) | 3 | 32 | 47 |
| \(4,0\) | 4 | 16 | 4016 |
| \(2,1\) | 4 | 144 | \(4016/9\) |
| \(0,2\) | 4 | 96 | \(2008/3\) |

For example the \(M\tau B_{ij}\) coefficient has 16 from PT13 and
16 from PT14. For \(\tau^2B_{ij}\), only PT14 is present and gives
96. Their simultaneous versions are PT5, not just separate marginal
inequalities. None of these constants is claimed sharp.

## 5. Exact original-Gram joint payment

Before its Gram weighting, the two components at a fixed root have law
\(Q_k\otimes Q_k\). Keeping that weight exactly once gives
\[
 \begin{aligned}
 E_{\Pi_0}[M_C^p\tau_C^mM_D^u\tau_D^v]
 &=\frac4{T_0}\sum_kf_k^2
 \left\langle
  E_{Q_k}[M_C^p\tau_C^mB_C],
  E_{Q_k}[M_D^u\tau_D^vB_D]\right\rangle_{\rm HS}\\
 &=\frac{\langle c_{p,m},c_{u,v}\rangle_{\rm HS}}{T_0}
 \le F_{p,m}F_{u,v}.
 \end{aligned}                                                 \tag{PT20}
\]
The sum is over all active roots. This is an exact finite identity
followed by Hilbert-space Cauchy–Schwarz and PT18. It retains both
complete components, \(g_k(C,D)\), the full source, all ordered labels,
and the original denominator \(\|P\|^2\). No component Jensen step or
change to a fixed-root conditional Gram law occurs. Zero exponents are
covered by \(c_{0,0}=P\).

Replacing \(c_{p,m}\) by \(c[W_n]\) and \(c_{u,v}\) by \(c[W_r]\)
in the same identity proves PT4. Nonnegative linear combinations of
the displayed polynomials are likewise paid by the corresponding linear
combinations of the \(D_n\), using the tensor triangle inequality.

## 6. Explicit one-third-power exponential trace moments

For \(m\ge1\), PT1 simplifies to
\[
 F_{0,m}
 =\frac{d_{2m}(m-1)!}{4^m(2m-1)!}
 =\frac{2\,(m!)\,d_{2m}}{4^m(2m)!}.                          \tag{PT21}
\]
The zero-order coefficient remains \(F_{0,0}=1\).

PG's positive scalar series is
\[
 \sum_{n\ge0}\frac{d_nr^{2n}}{(2n)!}=\sec^4 r,
 \qquad 0<r<\pi/2.
\]
Every term is nonnegative, so
\(d_{2m}\le(4m)!\sec^4(r)\,r^{-4m}\).
Also, exactly,
\[
 \frac{(4m)!\,m!}{(2m)!(3m)!}
 =\prod_{j=1}^{m}\frac{3m+j}{m+j}\le3^m .
\]
Consequently
\[
 F_{0,m}
 \le2\sec^4(r)
       \left(\frac{3}{4r^4}\right)^m(3m)!,
 \qquad m\ge1.                                               \tag{PT22}
\]
This bound follows from the proven coefficients, with no inferred
exponential moment from a merely qualitative factorial growth claim.

For \(x\ge0\), let
\[
 S_3(x)=\sum_{m=0}^{\infty}\frac{x^{3m}}{(3m)!}.
\]
The scalar roots-of-unity identity
\(3S_3(x)=e^x+2e^{-x/2}\cos(\sqrt3x/2)\) follows by grouping the
absolutely convergent exponential series. It is solely a scalar
identity. Since \(S_3(x)\ge1\),
\[
 e^x\le3S_3(x)+2\le5S_3(x).                                 \tag{PT23}
\]
Define
\[
 a_r(\eta)=\frac{3\eta^3}{4r^4},\qquad
 B_r(\eta)=1+2\sec^4(r)\frac{a_r(\eta)}{1-a_r(\eta)}
 \quad\text{when }\eta\ge0,\quad 0<r<\pi/2,\quad a_r(\eta)<1.
\]
Tonelli, PT20 and PT22 now give
\[
 E_{\Pi_0}S_3(\eta\tau_C^{1/3})\le B_r(\eta),\qquad
 \boxed{\quad
 E_{\Pi_0}e^{\eta\tau_C^{1/3}}\le5B_r(\eta).
 \quad}                                                       \tag{PT24}
\]
Every \(0\le\eta<\eta_*=(\pi^4/12)^{1/3}\) admits such an \(r\).
For \(\eta>0\), choose
\((3\eta^3/4)^{1/4}<r<\pi/2\); for \(\eta=0\), any allowed \(r\)
works. No endpoint or optimal-radius assertion is made.

More precisely, use the joint coefficient bound
\(E_{\Pi_0}\tau_C^m\tau_D^v\le F_{0,m}F_{0,v}\) term by term
in the nonnegative double \(S_3\) series. For separately admissible
\((r,\eta)\) and \((s,\zeta)\),
\[
 \boxed{\quad
 E_{\Pi_0}e^{\eta\tau_C^{1/3}+\zeta\tau_D^{1/3}}
 \le25B_r(\eta)B_s(\zeta).
 \quad}                                                       \tag{PT25}
\]
This factorization is a bound from PT20, not independence under \(\Pi_0\).
Since \(\tau_C^{1/3}=\|B_C\|_{\rm HS}^{2/3}\), PT24 is an
explicit stretched-exponential HS fee. For \(L>0\) and admissible
\(\eta>0\), it implies
\[
 \Pi_0(\tau_C\ge L)\le5B_r(\eta)e^{-\eta L^{1/3}},\qquad
 \Pi_0(\|B_C\|_{\rm HS}\ge L)
       \le5B_r(\eta)e^{-\eta L^{2/3}}.                        \tag{PT26}
\]

## 7. Joint mass/trace exponentials and uniform integrability

To give a fully explicit simultaneous positive-parameter domain, retain
PG29's old two-component square-root mass bound. Suppose
\[
 0\le\alpha,\beta<\frac{\pi}{2\sqrt2},\qquad
 0\le\eta,\zeta<\frac{\eta_*}{2},
\]
and choose \(r,s\in(0,\pi/2)\) with
\(a_r(2\eta)<1,\ a_s(2\zeta)<1\).
Cauchy–Schwarz under the actual unchanged \(\Pi_0\), applied to the
mass and trace exponential factors, gives
\[
 \begin{aligned}
 &E_{\Pi_0}\exp\{\alpha\sqrt{M_C}+\beta\sqrt{M_D}
                   +\eta\tau_C^{1/3}+\zeta\tau_D^{1/3}\}\\
 &\hspace{1em}\le
 10\,\sec^2(\sqrt2\alpha)\sec^2(\sqrt2\beta)
       \sqrt{B_r(2\eta)B_s(2\zeta)} .
 \end{aligned}                                                 \tag{PT27}
\]
Indeed the two squared-factor expectations cost respectively
\(4\sec^4(\sqrt2\alpha)\sec^4(\sqrt2\beta)\) and
\(25B_r(2\eta)B_s(2\zeta)\). This proves a specified nonempty
parameter range rather than an unspecified small-parameter assertion.
It is a sufficient range and is not claimed optimal.

All fixed nonnegative powers and their products are uniformly integrable
over the finite class PT6. For an entirely moment-based formulation, put
\(Z=M_C+\tau_C+M_D+\tau_D\) and, for integer \(N\ge0\), define
\[
 J_N^{\rm tr}
 =\sum_{\substack{a,b,c,d\ge0\\a+b+c+d=N}}
 \frac{N!}{a!\,b!\,c!\,d!}\,F_{a,b}F_{c,d}.
\]
The multinomial theorem and PT20 give \(E_{\Pi_0}Z^N\le J_N^{\rm tr}\).
For real \(R\ge0\), integer \(N>R\), and \(L>0\),
\[
 E_{\Pi_0}[Z^R1_{\{Z>L\}}]\le J_N^{\rm tr}L^{R-N}.            \tag{PT28}
\]
A fixed product of powers is dominated by the corresponding power of
\(Z\), so a strictly higher integer moment supplies its uniform
integrability as well. No limiting component law is constructed.

## 8. Priority, authorship and retained open questions

The precise local sources and their actual reading/identity boundaries
are in the companion source JSON.

- **RP:** root-pair-posterior-budget.md supplies the original complete
  current law, zero-field source tensor, Gram law and all-real-field
  component identity. These identities are unchanged.
- **HM:** gram-component-second-moment.md supplies the source-active
  reduction, old GM7 reproduction and complete fourth derivative with
  its \(28\|P\|\) source fee. The original first/cross/second mass
  moments remain prior results.
- **DC:** gram-deletion-covariance-fee.md, particularly DC4–7, explicitly
  retains \(M^2+\tau\) together with \(3MK_2+4K_3\) at cost 14.
  Its \(\tau\) first moment and combined total-mass/trace estimate
  are prior mathematics, not new PT claims.
- **PG:** original-gram-all-component-moments.md supplies PG10,
  PG18–23, the complete connected four-leaf source payment, and the
  old mass generating function. Its new independent review and real
  author acceptance retain their own historical scope.
- **AM59/OM:** AM59 supplies the finite all-order sign and monotonicity
  used by PG; the published statement priority remains as AM59 records.
  OM's earlier two-leaf method and selected-anchor recurrence retain
  their authorship. No new external-paper audit or old review vote is
  asserted here.

Root proposed the mixed trace tensor, the two labelled extraction paths,
their coefficients and simultaneous retention, including the \(14,47\)
and \(2008/3\) checks. Root also supplied the explicit scalar factorial
ratio and sparse-exponential bound in §6. The writing author independently
reconstructed the full group-counting and no-overcount proof, checked
all root weights and degeneracies, located the stronger existing DC
priority, and derived/wrote the complete original-Gram joint identities,
simultaneous polynomials, explicit combined parameter domain and uniform
integrability consequences. Both are mathematical authors of this new
work. Neither supplies an independent review vote for it.

These results concern the original **initial auxiliary** law \(\Pi_0\).
They do not pay RP5/HM15's actual positive-time common-output \(p_t^{-3}\)
factor and signed moving Hessian/score contraction. SAT's zero-background
single-clock estimate is a separate result and is not a premise or a
synchronous-clock corollary of this manuscript. Uniform positive linear
exponentials in \(M\) or \(\tau\), an actual complete-observation relative
posterior budget, an infinite nonlocal component-law passage and the
original full conformal scaling-limit goal remain OPEN.

All mathematics here is by finite differentiation, labelled counting,
finite sums and scalar positive-series arguments. No mathematical
program, enumeration, simulation or symbolic software is used.
Python through uv run is used only for file/JSON identity administration.
New writes are confined to occupation_research/pi_trace_moments/.
All frozen predecessors, other units and remote refs remain unchanged;
AGENTS2 is not read. The main/source/freeze trio requires a new complete
nonauthor review before mathematical adoption.

