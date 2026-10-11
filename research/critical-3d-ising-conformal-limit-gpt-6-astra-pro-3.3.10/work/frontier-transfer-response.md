# Actual spin records: a squared attachment budget and free-history transfer

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11 UTC.  
**Author:** /root/frontier_transfer.  
**Read baseline:** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.  
**Status:** FT1--FT26 and the complete manuscript passed
[full nonauthor review](frontier-transfer-response-review.md) by /root.
The reviewed author freeze is Git blob
d79759fe7847955eada1c69cbb5a1e489947f56f, 19327 bytes, 467 lines.
The author read back the complete review, Git blob
6432db333dc1c667851fcf77d7d6af2d301475dd, 10126 bytes, 191 lines.
No mathematical correction was required; only this status and review
link were updated. The mathematical body below remains unchanged.

The new input is the finite-graph boundary-influence theorem of
Ding, Song and Sun (DSS). Its use is stronger than using their
truncated two-point corollary alone: changing a single pinned spin
has influence at most twice the original zero-field correlation,
uniformly in every previously revealed, mixed-sign pinning pattern.
An exact binary Doob increment then costs the *square* of one
attachment. The resulting prediction energy is linear in the number
of actual observed spins.

The record here consists of actual spins sampled under the specified
free Ising state, possibly queried adaptively using earlier spin
answers. A current history is not such a record merely because it
selects a finite vertex set. A separate theorem below applies to the
precisely defined fresh free-spin experiment of EX25. Neither theorem
identifies that experiment with the signed source-inserted spin law.

## 1. Finite graph and the primary boundary inequality

Let \(\nu\) be the zero-field Ising probability on a finite graph
\(V\), with finite nonnegative pair couplings \(K\). Write
\(G_\nu(x,u)=\nu(\sigma_x\sigma_u)\), including \(G_\nu(u,u)=1\).
No translation invariance, lower coupling bound, or high-temperature
assumption is made.

For a finite set \(B\subset V\), a pattern \(\eta\in\{\pm1\}^B\),
and \(u\notin B\), let \(\nu^{\eta,u+}\) and \(\nu^{\eta,u-}\)
be the two pinned laws. DSS, Theorem 1.1, gives
\[
 0\le
 \nu^{\eta,u+}(\sigma_x)-\nu^{\eta,u-}(\sigma_x)
 \le 2G_\nu(x,u),\qquad x\in V.
 \tag{FT1}
\]

Here is the complete matching of assumptions. In DSS's notation take
\(g_v=\eta_v\infty\) on \(B\), \(g_v=0\) elsewhere, and
\(h_u=\infty\), \(h_v=0\) for \(v\ne u\).
Their condition \(\min\{|g_v|,h_v\}<\infty\) holds at every vertex
because \(u\notin B\). Their right side has only the pin at \(u\);
zero-field spin-flip symmetry identifies it with \(2G_\nu(x,u)\).
The lower inequality is finite ferromagnetic monotonicity, or the
common heat-bath construction of MI9. At \(x\in B\) the difference
is zero; at \(x=u\) it is exactly two. Infinite external fields are
explicitly allowed in DSS and can also be obtained by finite-field
limits. We do not assume monotonicity along a mixed-sign field ray.

For real coefficients \(c_x\), set
\[
 X_c=\sum_{x\in V}c_x\sigma_x,\qquad
 h_c(u)=\sum_{x\in V}|c_x|G_\nu(x,u).
 \tag{FT2}
\]
Consequently
\[
 \left|\nu^{\eta,u+}(X_c)-\nu^{\eta,u-}(X_c)\right|
 \le2h_c(u).
 \tag{FT3}
\]
The coefficients may have arbitrary signs, and may be nonzero at
the pinned vertices.

There is also a Hilbert-valued version. Let \(v_x\) be vectors in
a real separable Hilbert space \(\mathbb E\), put
\(X=\sum_xv_x\sigma_x\), and choose deterministic \(r_x\ge\|v_x\|\).
For a real \(L\)-Lipschitz function \(F:\mathbb E\to\mathbb R\),
the monotone coupling of the two pinned laws gives
\[
 \left|\nu^{\eta,u+}[F(X)]-\nu^{\eta,u-}[F(X)]\right|
 \le2Lh_r(u),\qquad h_r(u)=\sum_x r_xG_\nu(x,u).
 \tag{FT4}
\]
Indeed the common finite heat-bath coupling has
\(\sigma^+\ge\sigma^-\) coordinatewise. The triangle inequality,
followed by FT1, bounds the expected norm difference by
\(\sum_xr_xE(\sigma_x^+-\sigma_x^-)\le2h_r(u)\).
Only a coupling of this one pair of pinned laws is needed at each
binary branch. No consistency of couplings across branches is used.

## 2. The binary martingale identity

Fix an ordering \(S=\{u_1,\ldots,u_n\}\) of distinct actual vertices,
and let \(\mathcal F_i=\sigma(\sigma_{u_1},\ldots,\sigma_{u_i})\).
For a real square-integrable spin observable \(Y\), set
\[
 M_i=\nu[Y\mid\mathcal F_i],\quad M_0=\nu Y,\quad
 p_i=\nu(\sigma_{u_i}=1\mid\mathcal F_{i-1}),\quad
 d_i=M_i^+-M_i^-.
 \tag{FT5}
\]
Here \(M_i^\pm\) are the conditional means with the next spin
fixed to the indicated sign and with the same earlier pattern.
Every pattern has positive probability at finite couplings. The
exact increment and its conditional square are
\[
 M_i-M_{i-1}
 =d_i\bigl(\mathbf1_{\{\sigma_{u_i}=1\}}-p_i\bigr),\qquad
 \nu[(M_i-M_{i-1})^2\mid\mathcal F_{i-1}]
 =p_i(1-p_i)d_i^2 .
 \tag{FT6}
\]
The martingale differences are orthogonal in \(L^2(\nu)\).
Applying FT3 and \(p_i(1-p_i)\le1/4\) therefore proves
\[
 \boxed{\quad
 \nu\!\left[\nu(X_c\mid\sigma_S)^2\right]
 \le\sum_{u\in S}h_c(u)^2 .
 \quad}
 \tag{FT7}
\]
The zero-field mean of \(X_c\) is zero. For the Lipschitz observable
in FT4, the corresponding assertion is
\[
 \boxed{\quad
 \operatorname{Var}_\nu\!\left(\nu[F(X)\mid\sigma_S]\right)
 \le L^2\sum_{u\in S}h_r(u)^2 .
 \quad}
 \tag{FT8}
\]
One may cap either right side by the variance of the unconditioned
observable. These are averaged prediction estimates. They do not
bound the mean under every particular pinning pattern by the square
root of the displayed sum.

The coefficient one does not require a finite-energy denominator.
Using only the weaker bound on truncated covariance and then dividing
by a conditional spin variance would lose precisely this feature.
For independent spins and \(S\) containing the support of \(c\),
FT7 is an equality, so a universal smaller coefficient is impossible.

For every \(\sigma_S\)-measurable \(Z\in L^2(\nu)\), conditional
expectation and Cauchy--Schwarz give
\[
 \left|\nu[ZF(X)]-\nu Z\,\nu F(X)\right|
 \le L\sqrt{\operatorname{Var}_\nu Z}
             \left(\sum_{u\in S}h_r(u)^2\right)^{1/2}.
 \tag{FT9}
\]
For \(|Z|\le C_Z\), the variance factor is at most \(C_Z\).
This controls each deterministic Lipschitz field observable, uniformly
over bounded records. It is not an expectation of a supremum over
record-dependent Lipschitz tests, and is not a whole conditional-law
Wasserstein estimate.

## 3. The original critical mesh and downward states

Retain exactly MI1--MI4 and DS1: on the original mesh set
\(\mathcal A\subset(0,1/4]\), \(b_a\ne0\), and one fixed positive
Schwartz bump has second moment bounded by \(\mathfrak M\).
The actual couplings obey \(0\le K_e\le\beta_c\) and differ from
\(\beta_c\) on finitely many edges at each mesh. Write
\[
 q_a=\frac{a^3}{|b_a|},\qquad
 h_{K,a,f}(u)=|b_a|\sum_xG_K(x,u)|f(ax)|,\qquad
 C_f=\mathfrak M\mathcal W(|f|).
 \tag{FT10}
\]
The already proved original-mesh attachment estimate gives
\(h_{K,a,f}(u)\le C_fq_a\), uniformly in \(K,u\).
Let \(\mathbb H^*\) and \(\rho_{\mathbb H}\) be the fixed space
and point-evaluation envelope of MI4 and DS24--DS30. Put
\[
 C_{\mathbb H}=\mathfrak M\mathcal W(\rho_{\mathbb H}),\qquad
 h_{K,a,\mathbb H}(u)
 =|b_a|\sum_xG_K(x,u)\rho_{\mathbb H}(ax)
 \le C_{\mathbb H}q_a .
 \tag{FT11}
\]
For every deterministic finite \(S_a\subset\mathbb Z^3\),
\[
 \boxed{\quad
 \mu_K\!\left[
   \mu_K(\Phi_a(f)\mid\sigma_{S_a})^2\right]
 \le\sum_{u\in S_a}h_{K,a,f}(u)^2
 \le C_f^2q_a^2|S_a|.
 \quad}
 \tag{FT12}
\]
For every fixed real Lipschitz \(F:\mathbb H^*\to\mathbb R\),
\[
 \operatorname{Var}_{\mu_K}
   \!\left(\mu_K[F(\Phi_a)\mid\sigma_{S_a}]\right)
 \le\operatorname{Lip}(F)^2 C_{\mathbb H}^2q_a^2|S_a|.
 \tag{FT13}
\]
The locations and diameter of \(S_a\) are unrestricted.
In the target pure power, \(q_a=c^{-1}a^\Delta\). In particular,
if \(|S_a|=O(a^{-1})\), FT12 gives prediction energy
\(O(a^{2\Delta-1})\), and FT9 gives bounded-record/Lipschitz-field
factorization error \(O(a^{\Delta-1/2})\).
This improves the growing-record consequence of MI12, whose
per-pattern whole-field \(W_1\) bound is linear in \(|S_a|\);
the two assertions concern different metrics and neither replaces
the other's quantifiers.

Here are the infinite-volume and source-tail details. First apply
FT1--FT9 in finite free boxes containing \(S_a\), with source sums
restricted to the box. The downward free-box correlations are
bounded by the original infinite \(G\), so FT10--FT11 bound the
right sides uniformly. Every fixed finite pinning pattern has a
strictly positive probability in the limiting finite-energy state.
Thus its finite-dimensional conditional expectations converge.
At fixed \(a\), Schwartz coefficients are absolutely summable, and
\(\sum_x|b_a|\rho_{\mathbb H}(ax)<\infty\). Truncating these sums
therefore has a deterministic norm error uniform over all spin
configurations. The finite pattern space and this deterministic
tail bound pass the conditional means, their squares, and Lipschitz
observables to the free limit. Uniform-in-mesh square integrability
of the Hilbert field is the separate DS28 assertion. No growing
record or mesh limit is exchanged with the initial outer-box limit.

## 4. Adaptive queries of the actual spin configuration

The same proof allows a spin-only adaptive query policy. Sample an
independent seed \(U\), let \(u_i\) be a measurable function of that
seed and the previous queried vertices and their actual spin values,
and stop at a stopping time \(T\). Previously queried vertices may
be skipped; querying one again supplies zero new information.
The policy has no observations of unrevealed spins, currents, or a
configuration-dependent random environment in its initial seed.

At every finite transcript, conditioning on the seed and that
transcript imposes exactly the recorded pins. The predictable
choice of the next vertex carries no additional spin information.
Consequently FT6 applies conditionally at each step. For
\(Y=F(\Phi_a)\) and the filtration of this experiment, the stopped
martingale has bracket bounded by
\[
 \sum_{i\le T\wedge n}
 E[(M_i-M_{i-1})^2\mid\mathcal F_{i-1}]
 \le\operatorname{Lip}(F)^2
          \sum_{i\le T\wedge n}h_{K,a,\mathbb H}(u_i)^2 .
 \tag{FT14}
\]
If \(T<\infty\) almost surely, \(L^2\) martingale convergence and
monotone convergence of the nonnegative budget give
\[
 \operatorname{Var}\!\left(E[Y\mid\mathcal R_T]\right)
 \le\operatorname{Lip}(F)^2
      E\sum_{i\le T}h_{K,a,\mathbb H}(u_i)^2
 \le\operatorname{Lip}(F)^2 C_{\mathbb H}^2q_a^2 ET .
 \tag{FT15}
\]
\(\mathcal R_T\) includes the independent seed, the stopping time,
query locations, and all actual answers. The same formula with
\(h_{K,a,f}\) holds for \(Y=\Phi_a(f)\).
If \(ET=\infty\), the final cardinality bound may be useless, while
the more precise expected squared-attachment budget can remain
finite. An infinite nonterminating record can also be treated by
the increasing-filtration \(L^2\) limit when that precise budget
is finite; no such budget for an actual current exploration is
asserted.

For finite \(ET\), Doob's \(L^2\) inequality additionally gives
\[
 E\sup_{i\ge0}|M_{T\wedge i}-M_0|^2
 \le4\operatorname{Lip}(F)^2C_{\mathbb H}^2q_a^2 ET .
 \tag{FT16}
\]
This bound includes the information in the stopping decision itself.
It cannot be applied to a set selected by inspecting unobserved spins.

## 5. Fixed Schwartz polynomials and retained records

Under the same original M0, all fixed moments of every finite
Schwartz field vector are uniformly bounded under every downward
\(\mu_K\), by MI3 and the finite current pairing bound.
Suppose \(q_a^2|S_a|\to0\), or use the expected query budget in
FT15. If \(|Z_a|\le1\) is measurable with respect to the respective
actual spin record, then for every fixed finite Schwartz family,
\[
 \mu_K\!\left[Z_a\prod_{j=1}^m\Phi_a(f_j)\right]
 -\mu_K(Z_a)\,
        \mu_K\!\left[\prod_{j=1}^m\Phi_a(f_j)\right]
 \longrightarrow0 .
 \tag{FT17}
\]
To prove this without treating a polynomial as globally Lipschitz,
put \(P(x)=\prod_jx_j\) and take a smooth cutoff
\(\chi_R(x)\) equal to one on \(\|x\|\le R\) and zero on
\(\|x\|\ge2R\). For each fixed \(R\), \(P\chi_R\) is a
globally Lipschitz function of the finite vector, hence of the
fixed Hilbert field because each \(f_j\in\mathbb H\).
FT9 or FT15 pays its covariance. Higher uniform moments give
\[
 \sup_{a,K}E_{\mu_K}
    |P(\Phi_a(\mathbf f))|
       \mathbf1_{\{\|\Phi_a(\mathbf f)\|>R\}}
 \longrightarrow0 \quad(R\to\infty).
 \tag{FT18}
\]
For example Cauchy--Schwarz, a bounded \(2m\)-moment of the
vector, and an additional positive tail moment suffice. Since
\(|Z_a|\le1\), the total covariance tail is at most twice FT18.
First take the mesh limit for fixed \(R\), then increase \(R\).
No uniform rate in the polynomial degree is asserted.

This is valid for odd as well as even records. It does not improve
MI's sharper \(O(q_a^2)\) estimate for a fixed even local record
against a fixed even polynomial. Its purpose is to allow an
unbounded number of recorded spins with a controlled total budget.

## 6. A conditional fresh-history theorem

Let \(\Gamma_a\) have any finite or countable probability law.
For each value \(\gamma\), specify a downward coupling field
\(K^\gamma\) with finite dose \(D^\gamma\), and a finite set
\(S^\gamma\) of \(N^\gamma\) vertices. The experiment is exactly
\[
 \Gamma_a\ \hbox{first};\qquad
 \sigma\mid\Gamma_a=\gamma\sim\mu_{K^\gamma};\qquad
 \mathcal R_a=(\Gamma_a,\sigma_{S^{\Gamma_a}}).
 \tag{FT19}
\]
The graph and observed set are chosen before this fresh spin
sampling. Let \(Z_a\) be any bounded real function of \(\mathcal R_a\).
For every fixed real Lipschitz \(F:\mathbb H^*\to\mathbb R\),
\[
 \boxed{\quad
 \begin{aligned}
 &\left|E[Z_a F(\Phi_a(\sigma))]
                    -E Z_a\,\mu[F(\Phi_a)]\right|\\
 &\quad\le
 \|Z_a\|_\infty\operatorname{Lip}(F) C_{\mathbb H}q_a
       \left(E\sqrt{N^{\Gamma_a}}
                      +\sqrt2\,E\sqrt{D^{\Gamma_a}}\right).
 \end{aligned}
 \quad}
 \tag{FT20}
\]
To check the law and constants, decompose the left expression
before taking absolute values as
\[
 E_\Gamma\operatorname{Cov}_{\mu_{K^\Gamma}}
                    (Z_a,F(\Phi_a))
 +E_\Gamma\!\left[
      E(Z_a\mid\Gamma)
       \{\mu_{K^\Gamma}F(\Phi_a)-\mu F(\Phi_a)\}\right].
 \tag{FT21}
\]
The first term is paid by FT9, conditionally on the displayed
fresh graph. The second term is paid by DS30 and
\(W_1\le W_2\), with the unchanged original \(\mu\) in every
second marginal. This proves FT20 without any likelihood,
selected-mass, or source-probability denominator.

For a scalar linear field the conditional free means vanish, so
the stronger direct prediction statement is
\[
 E\!\left[E(\Phi_a(f)\mid\mathcal R_a)^2\right]
 \le C_f^2q_a^2 EN^{\Gamma_a}.
 \tag{FT22}
\]
If \(q_a^2E(N^{\Gamma_a}+D^{\Gamma_a})\to0\), FT20 and
the same uniform polynomial truncation prove
\[
 E\!\left[Z_a\prod_j\Phi_a(f_j;\sigma)\right]
 -E Z_a\,\mu\!\left[\prod_j\Phi_a(f_j)\right]\to0 .
 \tag{FT23}
\]
All mixtures have the uniform moment bound because every
conditional covariance is dominated by the original \(G\).
No uniform bound on the maximum realized graph dose or number
of pins is required; finite expected budgets suffice.

## 7. The exact EX25 consequence and the unpaid Ward sum

Apply FT19 only to the experiment already defined in EX25:
\(\Gamma=h\in\mathcal H_N\) with probability \(\pi_B(h)\),
or the explicit fallback \(*\) with probability \(q_{B,N}\).
Its conditional free state is \(\mu_{K_h}\), or \(\mu\) at
the fallback. Thus
\[
 ED^\Gamma=\beta_c d_{B,N},\qquad
 d_{B,N}=\sum_{h\in\mathcal H_N}\pi_B(h)|K_h|.
 \tag{FT24}
\]
Choose any finite actual-spin record \(S^h\) after the history
and before the fresh draw, with \(S^*=\varnothing\), and put
\(n_{B,N}=\sum_h\pi_B(h)|S^h|\). Then FT20 becomes
\[
 \left|E[Z_aF(\Phi_a)]-E Z_a\,\mu F(\Phi_a)\right|
 \le\|Z_a\|_\infty\operatorname{Lip}(F)C_{\mathbb H}q_a
       \left(\sqrt{n_{B,N}}+\sqrt{2\beta_c d_{B,N}}\right).
 \tag{FT25}
\]
The endpoint set of all queried edges, for example, has
\(|S^h|\le2|K_h|\). A fixed-radius lattice neighborhood has
\(|S^h|\le C_r|K_h|\); this is a deterministic bounded-degree
count. For these choices, an expected \(O(a^{-1})\) query count
therefore permits the entire bounded history and this added
actual fresh-spin record in every fixed Lipschitz-field test,
with error \(O(a^{\Delta-1/2})\) under the target power and M0.

This says nothing new about \(q_{B,N}\), completion length under
the actual source weight, or the equality of this fresh spin
experiment with any existing physical replica. In particular
EX27 still excludes representing all signed \(\sigma_B\)
insertions by a positive spin law for nonempty even \(B\).
The stress record of EX14 has finite local coefficients, but
its raw macroscopic sum can have supremum norm \(O(a^{-3})\).
Inserting that norm into FT25 does not yield a vanishing Ward
or SCT response. The theorem pays bounded records and fixed
continuous field probes; the signed raw tensor still needs its
own cancellation estimate.

For the earlier-graph quantity considered in the screened CC
manuscript of unit 3.3.3, one can at least state the following
deterministic interface without adopting CC's random-history
bounds. On any downward graph \(H\), for a fixed nonzero
nonnegative source \(w\) and finite observed set \(S\),
\[
 \frac{E_H[E_H(M_w\mid\sigma_S)^2]}{V}
 \le \frac1V\sum_{u\in S}
       \left(\sum_xw_xG_H(x,u)\right)^2,\qquad V>0 .
 \tag{FT26}
\]
Here \(V\) is whatever unchanged normalization that experiment
has actually specified. This follows directly from FT7 with
the source left unnormalized. Averaging FT26 requires the
corresponding actual squared-attachment budget; it supplies no
such budget for CC's original completed weights and does not
identify their physical-spin posterior.

## 8. Sources, role and limits

The adopted external input is J. Ding, J. Song and R. Sun,
*A new correlation inequality for Ising models with external fields*,
arXiv:2107.09243v3, 28 March 2022, Theorem 1.1, equation (1.3):
https://arxiv.org/pdf/2107.09243v3 .
The author read the finite graph and extended-field definitions,
the whole theorem statement, the complete Section 2 proof including
Lemma 2.1, and Corollary 1.3 with its proof in Section 3. The direct
single-pinned-spin use of Theorem 1.1, rather than only Corollary 1.3,
is the adopted scope. No RFIM, critical spatial-mixing, relaxation
rate, Griffiths--Simon extension or near-critical limit from this
paper is used.

The author read MI1--MI12, DS1--DS8 and the full DS24--DS30 Hilbert
interface, plus EX23--EX28 and their source-law discussion. These
are previously reviewed inputs, not new independent reviews by
this author. FT1--FT26 are derived here from those inputs and
elementary conditional-expectation identities. The original M0
premise, the finite downward free-state specification and the
exact fresh experiment are retained in every application.

The peer screen in the companion message motivated the question;
none of the displayed peer completion or thermal theorems is
adopted as an unverified premise. The newer thermal mass statement
does not itself supply the critical pure-power bump bound needed
here. Root was informed of the DSS route and its initial proof
outline before this manuscript; no root derivation or extra
mathematical review is credited without actual work.

No mathematical enumeration, simulation, old-checker replay or
received-helper execution was performed. A local filename guess
for the earlier deletion theorem failed; the correct actual path
was located with a bounded file-name search. No previous file or
other unit was modified. The exact original non-Gaussian conformal
scaling-limit problem remains OPEN.
