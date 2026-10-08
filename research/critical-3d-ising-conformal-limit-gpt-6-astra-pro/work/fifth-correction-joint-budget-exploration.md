# A joint fifth-correction budget from the complete cubic gain

2026-10-08. Ising 3.3.1. Scratch research note by the geometry reader.
This is a proved reduction and an actual-model upper bound, not a uniform
fifth-degree theorem or a positive critical-amplitude theorem. Repository,
peer manuscripts and the frozen FS manuscript are unchanged.

The complete-mask cubic gain can control the fifth correction without
factoring correlated expectations. A finite synthesis-operator bound
costs only the square of the number of selected sites. An exact change
of the rational Bernoulli strength then recovers an explicit fifth power
of the original strength. The resulting spatial coefficient is not
uniform: it displays the remaining loss rather than disposing of it.

## 1. Exact object and the two conclusions

Fix the original zero-field spin law and a finite observed set B. All
projection spaces below are complete spaces of square-free monomials;
none is chosen after inspecting the target. Set M=|B| and

\[
 C_B=G_B-I,\qquad q=\max_{i\in B}\sum_{j\in B\setminus\{i\}}G_{ij}<1,
 \qquad R=1+q.
 \tag{CJ1}
\]

The finite lemma applies to any finite free zero-field ferromagnet with
finite couplings. Fixed finite observed marginals of its free-state
limits inherit it. Let X be an odd square-integrable target, and put

\[
 Z_{3,B}=(P_{3,B}-P_{1,B})X,\qquad
 \Delta_B=\|Z_{3,B}\|_2^2.
\]

Use precisely FS1--FS6: W_3 and W_5 are the spin-law Appell features,
S_3 is the complete cubic Gram after complete linear regression,
H_{35} is its cross Gram with the linearly regressed W_5 features, and
r_3 is the residual cubic response. Their exact correction vector is

\[
 h_{5,B}=H_{35}^{\mathsf T}S_3^{-1}r_3,
 \qquad h_{5,B}(S)=E[Z_{3,B}W_5(S)],\quad |S|=5.
 \tag{CJ2}
\]

Finite full support gives the required inverse. Equivalently, CJ2 can
be read through the orthogonal projection Z_3 without choosing a basis.
For M<5 the vector is empty and its squared norm is zero.

**Finite joint bound.** Under CJ1,

\[
 \boxed{\quad
 \|h_{5,B}\|_2^2\le K_q M^2\Delta_B,
 \qquad K_q=\frac{63}{4}(1+q)^5+25(1+q)^3q\le704.
 \quad}
 \tag{CJ3}
\]

This is an upper bound on the relevant cross synthesis operator. A
Schur *lower* bound has not been substituted for such an upper bound.

For the actual infinite critical model let g_N, W_N, lambda_N, V_f,
delta_f and the original Gaussian bulk mask be exactly UB1--UB3:

\[
 g_N(x)=e^{-|x|_2^2/(2N^2)},\quad W_N=\sum_xg_N(x),\quad
 \lambda_N=\sum_xg_N(x)G(x),\quad L_N=W_N/\lambda_N,
\]
\[
 P_\alpha(x\in B)=\frac{\alpha g_N(x)/\lambda_N}
                         {1+\alpha g_N(x)/\lambda_N}.
 \tag{CJ4}
\]

The target is either X_g or the same fixed nonzero nonnegative compact
smooth profile f allowed by UB, with X_f=sum_x f(x/N)sigma_x. V_f and
delta_f are the actual variance and Binder defect of that target. The
mask still uses g_N and lambda_N, also for compact f. Let good(B) be
the original infinite-covariance row event at the fixed q_0<1 of UB,
and define precisely the FS18 correction

\[
 \mathcal C^f_{5,N,\alpha}
 =E_\alpha[1_{\mathrm{good}(B)}\|h^f_{5,B}\|_2^2].
 \tag{CJ5}
\]

**Actual original-law consequence.** On the same strict susceptibility
record set as UB, for each fixed allowed f and all sufficiently large
record N, uniformly for 0<alpha<=alpha_0/2,

\[
 \boxed{\quad
 \frac{\mathcal C^f_{5,N,\alpha}}{\alpha^5V_f}
 \le C_f\left[
       L_N^2\delta_f^{8/13}+1+\alpha L_N
          +\left(\frac{W_N N}{\lambda_N^2}\right)^2
           \right].
 \quad}
 \tag{CJ6}
\]

Here alpha_0 is any fixed UB strength endpoint, decreased if desired.
There is no lower strength floor. No conclusion at every large real
scale or on a separately prescribed subsequence is asserted. Section 5
explains why CJ6 has not closed the uniform O(alpha^5 V_f) objective.

## 2. A finite synthesis estimate, including the factorials

For odd k let J_k map Euclidean coefficients on unordered distinct
k-subsets of B to the raw polynomial

\[
 J_k a=\sum_{|S|=k}a_S\sigma_S.
\]

The finite labelled recursion NK2 implies by induction the Wick moment
majorant

\[
 0\le E\prod_{i=1}^{2k}\sigma_{x_i}
 \le\sum_{\mathcal M\text{ perfect matching of the }2k\text{ labels}}
                    \prod_{ij\in\mathcal M}G(x_i,x_j).
 \tag{CJ7}
\]

Formal labels may repeat physical sites; this is exactly NK2's stated
convention. Adding its distinguished term gives the induction step.
No sign of a sixth or higher joint cumulant is used.

The raw Gram matrix of J_k has nonnegative entries. Fix its row S,
sum over unordered distinct T, then enlarge the sum to all ordered
k-tuples T, divided by k!. Fix one matching of the resulting 2k formal
labels. If it has a internal pairs among S, it also has a internal
pairs among T and k-2a cross pairs. Bound the fixed S-internal factors
by one. Sum each T-internal pair with
sum_{i,j in B}G_ij<=MR, and each cross pair with sum_j G_ij<=R.
The free T labels are disjoint as formal matching labels, so these
successive sums cost at most

\[
 (MR)^a R^{k-2a}=M^aR^{k-a}
 \le M^{\lfloor k/2\rfloor}R^k.
\]

There are (2k-1)!! matchings. The symmetric nonnegative Gram's operator
norm is at most its maximal row sum. Thus, for M>=k,

\[
 \|J_k\|_{\mathrm{op}}^2
 \le\frac{(2k-1)!!}{k!}M^{\lfloor k/2\rfloor}R^k;
 \qquad
 \|J_3\|_{\mathrm{op}}^2\le\frac52R^3M,\quad
 \|J_5\|_{\mathrm{op}}^2\le\frac{63}{8}R^5M^2.
 \tag{CJ8}
\]

The factors are 15/3! and 945/5!, respectively. No count treats an
unordered monomial as having k! independent coefficients.

Define the contraction from five-set coefficients to triple coefficients
by

\[
 (Aa)_T=\sum_{\substack{\{i,j\}\subset B\setminus T\\i\ne j}}
                 G_{ij}a_{T\cup\{i,j\}}.
\]

Here the pair is unordered. Put Q_2=sum_{i<j}G_ij^2. Since 0<=G_ij<=1,
Q_2<=Mq/2. Cauchy--Schwarz for each T followed by summation over T gives

\[
 \|Aa\|_2^2
 \le Q_2\sum_{|T|=3}\sum_{\{i,j\}\subset B\setminus T}
                    |a_{T\cup\{i,j\}}|^2
 =10Q_2\|a\|_2^2\le5Mq\|a\|_2^2.
 \tag{CJ9}
\]

Every five-set contains ten triples, accounting for the coefficient ten.

FS2 writes the W_5 synthesis operator exactly as

\[
 \mathcal W_5=J_5-J_3A+J_1D,
 \tag{CJ10}
\]

for a deterministic linear-coefficient operator D. D includes both the
two-pair contractions and the internal fourth-cumulant subtractions.
Its norm is irrelevant here: Z_3 is orthogonal to the complete linear
space, so J_1^*Z_3=0 exactly. Therefore CJ2 gives

\[
 h_{5,B}=(J_5-J_3A)^*Z_3.
\]

Using (u+v)^2<=2u^2+2v^2, CJ8 and CJ9 proves

\[
 \|h_{5,B}\|_2^2
 \le2\bigl(\|J_5\|_{\mathrm{op}}^2
            +\|J_3\|_{\mathrm{op}}^2\|A\|_{\mathrm{op}}^2\bigr)\Delta_B
 \le\left[\frac{63}{4}R^5+25R^3q\right]M^2\Delta_B.
\]

For q<1 the bracket is at most 504+200=704. This proves CJ3. The
entire complete-mask optimizer remains inside Delta_B; the argument
does not compare target-dependent projection increments by GKS.

## 3. Exact strength change retains all correlations

This step is a countable Bernoulli identity, not a spin comparison.
Let r_x>=0 have finite positive sum L. For independent bits with odds
alpha r_x, put Z(alpha)=prod_x(1+alpha r_x). The product is finite;
the selected set is finite almost surely. For every finite set B its
atom probability is

\[
 P_\alpha(B)=Z(\alpha)^{-1}\alpha^{|B|}\prod_{x\in B}r_x.
\]

Consequently, for any nonnegative measurable function F of the complete
mask and 0<alpha<beta,

\[
 E_\alpha F(B)
 =\frac{Z(\beta)}{Z(\alpha)}
       E_\beta\left[(\alpha/\beta)^{|B|}F(B)\right],\qquad
 \frac{Z(\beta)}{Z(\alpha)}\le e^{(\beta-\alpha)L}.
 \tag{CJ11}
\]

Tonelli over the countable collection of finite subsets proves the
identity directly. Zero r_x may be discarded. The partition-product
bound follows from log(1+beta r)-log(1+alpha r)<=(beta-alpha)r.

The application requires the original spin state, target, good-mask
threshold and Delta_B to stay fixed when alpha changes. They do: alpha
changes only the independent mask law. Goodness is not an independent
bit event, nor is Delta_B independent of the cardinality. CJ11 requires
neither assertion.

Put psi_5(x)=sup_{k>=5}k^2 x^k for 0<x<1. For k=j+5,
k^2<=25(j+1)^2 and
(j+1)x^(j/2)<=sum_{l=0}^j x^(l/2)<=1/(1-sqrt(x)). Hence

\[
 \psi_5(x)\le\frac{100x^5}{(1-x)^2}.
 \tag{CJ12}
\]

Combining the empty-vector observation for M<5, CJ3 and CJ11 gives the
following general, exact-law joint interface:

\[
 \begin{split}
 E_\alpha[1_{\mathrm{good}}\|h_{5,B}\|^2]
 &\le K_{q_0}e^{(\beta-\alpha)L}\psi_5(\alpha/\beta)
                          E_\beta[1_{\mathrm{good}}\Delta_B]\\
 &\le100K_{q_0}e^{(\beta-\alpha)L}
       \frac{\alpha^5}{\beta^3(\beta-\alpha)^2}
                          E_\beta[1_{\mathrm{good}}\Delta_B].
 \end{split}
 \tag{CJ13}
\]

All factors involving the original complete mask were kept together
before the deterministic cardinality supremum. This is not the product
of an expected cross-Gram norm and an expected cubic gain. It also
does not replace conditioning on a forced five-tuple by an unforced
optimizer or assume that cubic projection increments are monotone
when more sites are observed.

## 4. Compose with the actual Binder-sensitive cubic estimate

Take r_x=g_N(x)/lambda_N in CJ13, so L=L_N. The good-mask form UB11,
with the actual-target comparison UB8, is

\[
 E_\beta[1_{\mathrm{good}}\Delta_B^f]
 \le C_fV_f\beta^3\left[
 (1+\beta^2)\delta_f^{8/13}
       +\frac\beta L+\left(\frac N\lambda\right)^2\right],
 \quad N\in\mathcal R,\quad0<\beta\le\alpha_0.
 \tag{CJ14}
\]

The inside-feature collision has not been dropped; it is the last
term. The genuinely repeated outside regression index has one inclusion
probability and is the beta/L term. CJ14 is the good-event estimate,
so its use does not require paying UB12's separate bad-mask error.

More generally, any beta in (alpha,alpha_0] yields

\[
 \frac{\mathcal C^f_{5,N,\alpha}}{\alpha^5V_f}
 \le C_f\frac{e^{(\beta-\alpha)L}}{(\beta-\alpha)^2}
       \left[(1+\beta^2)\delta_f^{8/13}
                  +\frac\beta L+\left(\frac N\lambda\right)^2\right].
 \tag{CJ15}
\]

Since W~N^3 and lambda<=CN^2, L>=cN. Take N large enough that
1/L<=alpha_0/2, restrict the requested strength to 0<alpha<=alpha_0/2,
and set beta=alpha+1/L. Then beta is within the *proved* UB interval,
the exponential factor is at most e, and

\[
 \frac{e^{(\beta-\alpha)L}}{(\beta-\alpha)^2}\le eL^2,
 \qquad\beta L=1+\alpha L.
\]

Absorb 1+beta^2 in a fixed constant. This proves CJ6 with the exact
original source, mask, covariance and target variance. For alpha=0 the
mask is empty and the unnormalized correction is zero; no quotient
by alpha^5 is assigned at that endpoint.

The construction order remains the one in FS and UB. Start with fixed
finite observed sets and finite source cutoffs; take ordinary free-box
limits at those fixed objects. The original infinite-covariance good
rule dominates the finite-free rows. Remove the summable Gaussian
source cutoff at fixed N; compact f is already finitely supported.
The projection is a contraction, so its fixed-mask target limit is
valid. Finally couple increasing observation windows to the full mask.
It is finite almost surely, and their good events and complete feature
spaces eventually agree. CJ3 provides the integrable domination
704 M^2 V_f; indeed E M^2<infinity for this summable Bernoulli law.
CJ11 also holds directly in the resulting full-mask experiment. Only
after these limits is N taken on the record set, with any allowed
varying alpha. No finite-free-box susceptibility lower bound or
uniform convergence for growing prescribed masks was inserted.

## 5. The precise remaining endpoint

CJ6 improves the fixed-scale FS24 domination, which costs a fifth
cardinality moment and hence (alpha L)^5 V_f, to a genuine joint bound
with the actual cubic defect budget. It does not make the spatial
coefficient bounded. The only general imported estimates are
cN^(4/3)<=lambda<=CN^2 and W~N^3. They give no uniform control of
L^2 delta_f^(8/13), alpha L or WN/lambda^2.

For example, the three additional bounds
L^2 delta_f^(8/13)=O(1), alpha L=O(1), WN/lambda^2=O(1), if proved
on one chosen record branch, would make CJ6 an O(alpha^5 V_f)
correction estimate there. They are not asserted for the critical
model. In particular, just delta_f tending to zero with no rate does
not supply the first, and the known susceptibility lower bound does
not supply the third.

There is an explicit incompatibility between the *currently sufficient
proof regimes*, not a lower bound on the actual correction. The direct
six-point budget FS17 is O(alpha^5 V_f) under its sufficient condition
alpha>=c lambda^(-1/3), together with its other displayed sampling
conditions. In that regime our right-hand cost satisfies

\[
 \alpha L\ge c\frac{W}{\lambda^{4/3}}
             \ge c'N^{1/3}\longrightarrow\infty.
 \tag{CJ16}
\]

Thus those two sufficient arguments do not yet combine into a uniform
complete fifth-response bound, even if the Binder term is very small.
The divergence in CJ16 belongs to this upper-bound method; it is not
evidence that the actual C5, fifth response or full posterior diverges.

The two sources of lost information are visible. CJ3 uses a raw
synthesis norm after canceling the exact linear part; it has not
exploited all cancellations in the complete cross block H_35. CJ13
uses a worst-cardinality bound, so the genuine repeated-index terms
of the cubic estimate are amplified by the strength change. A sharper
joint cross-block budget may avoid either loss. A Schur lower bound,
an unforced cubic mean by itself, or an unproved monotonicity under
forced five-tuples does not establish that sharper statement.

No claim is made that 704, the M^2 power or the displayed spatial
losses are optimal for actual Ising laws. The finite five-leaf example
in FS remains only a nonzero-correction identity check, not a
counterexample to a uniform annealed inequality. No new numerical
search or old checker was run. Higher-cumulant joint sign claims,
Lee--Yang mixed-tensor inequalities and a sixth-cumulant same-source
interpolation are not premises here. All original O1--O5 remain open.

## 6. Exact reading and provenance boundary

1. Own `work/all-strength-original-target-cubic-budget.md`, current
   materialized author: 13,049 bytes / 323 lines; SHA256
   `526bec8f27432df98db39a2b66cd6152bcbe7bc10252ee598cfce38cb2a9e2e6`;
   Git blob `1f1121cf418ce6ef377819e167704ba225bd6c46`.
   The complete author was read. The composition uses precisely UB1--UB3,
   UB5, UB8, UB11 and the fixed-scale limit conventions of Section 5.
   This note is not a new independent audit of all historical inputs of UB.
2. Peer 3.3.3 `work/binder-sensitive-full-mask-cubic.md` at fixed commit
   `995e3259167d8cbda3e8b6b28ae0d73178d0737a`: blob
   `fe18197ec4188a365584950d4d4101d1eaa21055`, 20,540 bytes / 311 lines,
   SHA256 `87bed7a10439cc52be6fe743a9c71caaa49107313a3eb27f0ea75d17fc6050c1`.
   Its exact old bytes remain in `peer-read/ninth-995-peer-cache.json`.
   The complete author was read, including the same-source 8/13 argument,
   four-label square budget and every Bernoulli collision in BCU18--23.
   Current materialized author was then fully read: 20,903 bytes / 313
   lines, blob `706494dcd194dbb2ec16f751b160143dec847d57`, SHA256
   `a9c49eae6e4777678d9de919c28750bf69e79d3bfd3721835ef44e7599641b1a`.
   Exact comparison gives only the added FA continuation navigation
   paragraph; BCU1--24 mathematics is unchanged. That later FA theorem
   and its review were not newly read or used as an extra premise.
3. Frozen FS author `peer-read/fifth-residual-six-point-budget.md`:
   20,617 bytes / 347 lines, blob
   `b62514f71c2db74982970636fdd9c6e978971597`, SHA256
   `61e62357c2bef4891d7bd362a3dcf627abe66fd0b9e11c85540f4cb12c6450c0`.
   This reader previously performed the complete non-author FS1--24
   review, recorded separately in
   `peer-read/review-fifth-residual-six-point-budget.md`. FS2, FS6,
   FS18--20 and FS24 are the exact feature/correction inputs here.
4. Pinned peer NK cache `peer-read/d8e193-normal-ordered-kernel-notes.md`:
   21,442 bytes / 527 lines, blob
   `e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd`, SHA256
   `97d7b2febbdd6d31fa9669060573a44573bd4aa1bf7dcc559b03f9d814cd29d2`.
   The finite NK2 recursion and its repeated-formal-mark convention were
   directly reread, and the Wick induction and all matching counts in
   CJ7--CJ9 were reconstructed above. The prior current proof audit
   remains the source of NK2 itself; no new primary switching audit or
   adoption of NK's conditional planar power theorem is claimed.

The early reader separately checked the short constant/strength-tilt
calculation, including the need to leave room below the UB endpoint;
that was not a complete independent review of this new manuscript or
of the finite matching proof. The mathematical claims in this scratch
note are CJ3, CJ13 and the credited-input consequence CJ6. Their use in
a publication would require the usual separate non-author review.
