# B13 complete nonparticipant review: two-terminal elimination and energy insertion

Reviewer: Batch 13 spatial contributor. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Verdict: PASS, in the finite-graph and common-observation scope stated.** The entire [two-terminal manuscript](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md), Sections 1–8 and TP1–TP28, was read and independently reconstructed. The frozen file has 20,435 bytes and SHA256 22b5fe857aa35153d000355507bd58bf3945f6fbe0bdbc0f9dc368a71aa7873b. Direct byte hashing agrees with the assigned freeze. No mathematical correction or manuscript change is required.

## 1. Independence and exact dependency

The reviewer did not participate in developing the two-terminal result, receive a proposed derivation before its freeze, or contribute a coefficient bound. The coordinator assigned the completed frozen manuscript after announcing that it would require a separate review. The review below starts from its finite spin measure.

The [one-terminal AP manuscript](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-thermal-articulation-reduction.md), all AP1–AP17 and all eight sections, was read in full, together with [its entire nonparticipant review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch12-thermal-articulation-review.md). Their respective SHA256 identifiers are 5d2b3efb82dc659bc4df19c637c3b1fa03275abae60af03b68bb9f812c3744ac and 7b2537bc497c814d2959d35d6da4405f1b7a92bc43229cff386afe64105ae821. Those old source projections remain retained inputs; this reading does not create a second independent review of AP.

The [Gaussian-allocation manuscript](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), including GA1–GA29 and its scope/history, was also fully read. Its present SHA256 is 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c. The definitions used here are the actual source \(m,d\) (the old GA notation uses \(r\) for \(d\)), the Gaussian posterior with its common partition function, and the centered kernels GA11. The original physical Gaussian deficit inequality is the retained GA9 statement. No K64 certificate or old checker was rerun.

The precise classical GHS statement was read directly in [Dembo–Montanari, arXiv:0804.4726v3, Section 3](https://arxiv.org/html/0804.4726v3#S3): its finite model (16) allows vertex-dependent nonnegative fields, and Theorem 3.2, (17), permits three vertices that need not be distinct. The theorem is used as a credited classical correlation inequality. The original GHS publisher proof was not independently read in this review. The heterogeneous extension required by TP is supplied by the manuscript and checked separately below; none of the source paper's tree-limit results is imported.

## 2. Branch trace, terminal law, and conditional moment

Take one complementary component \(B\) with distinct retained terminals \(a,b\). The auxiliary branch contains exactly the internal \(B\) interactions and the interactions from \(B\) to its two terminals. In particular, it excludes an already existing edge \(ab\) in the retained graph. This convention is necessary: including such an edge would count it again when the traced branch interaction is added in TP5.

The two pinned branch partition values are positive. Global spin flip identifies the \(++\) and \(--\) values, and identifies the \(+-\) and \(-+\) values. Their ratio is \(e^{2j_B}\). The free fair-terminal marginal then gives \(\tanh j_B=g_B\), hence precisely \(j_B=\operatorname{atanh}g_B\). GKS gives \(g_B\ge0\). Full finite spin support gives \(g_B<1\), so every inverse in TP3 and TP4 is defined. Every removed component can be summed independently once the retained spin configuration is fixed. Products of their factors therefore add their \(j_B\)'s to the original retained couplings, proving TP4–TP5 for repeated terminal pairs as well as for one branch.

Under the branch law,
\[
P_B(\sigma_a=s,\sigma_b=t)=\frac{1+gst}{4}.
\]
An odd function on these two signs has form \(\eta_a s+\eta_b t\), and an even one has form \(u_0+u_1st\). Multiplication by \(s,t\), and respectively by \(1,st\), yields the two linear systems
\[
f_a=\eta_a+g\eta_b,\quad f_b=g\eta_a+\eta_b,
\]
\[
c_B=u_0+gu_1,\quad h_B=gu_0+u_1.
\]
Inverting them gives exactly TP3. Squaring the conditional mean subtracts the constant \(\eta_a^2+\eta_b^2\) and the product coefficient \(2\eta_a\eta_b\), proving TP6.

These conditional functions are unaffected by the rest of the retained graph. At fixed \(s,t\), that graph's Boltzmann weight is constant in the spins being integrated. Thus the auxiliary terminal probabilities identify the coefficients even when the actual retained marginal has a different terminal correlation.

The signs also have the required direction. GKS on \(\sigma_x\sigma_a\) and \(\sigma_a\sigma_b\) gives \(G_B(x,b)\ge gG_B(x,a)\); reversing \(a,b\) gives the other inequality. Summing the nonnegative source weights proves both \(\eta\)'s nonnegative. Expanding \(X_B^2\) as the full ordered sum of \(w_xw_y\sigma_x\sigma_y\), GKS gives \(\operatorname{Cov}_B(X_B^2,\sigma_a\sigma_b)\ge0\). This proves \(u_1\ge0\), with repeated source labels contributing their valid constant terms. Finally the two conditional variances are \(\nu_0+\nu_1\) and \(\nu_0-\nu_1\), so \(\nu_0\ge|\nu_1|\).

One-terminal components reduce to the completely checked AP law, and a detached component has zero conditional mean by spin flip and constant source variance. No attachment weight is included twice.

## 3. The heterogeneous GHS use and both sides of TP8

The finite GHS theorem stated by Dembo–Montanari uses a common edge strength, so its extension to the heterogeneous graph must be justified. The manuscript's construction does so explicitly.

Given \(b>0\), choose \(\beta_b\) with \(\operatorname{atanh}(\tanh^2\beta_b)=b\). For a new zero-field spin \(z\),
\[
\sum_{z=\pm1}e^{\beta_b z(s_i+s_j)}
=2\cosh^2\beta_b\,[1+\tanh^2\beta_b\,s_is_j].
\]
Its positive constant factor does not depend on the retained spins, and the effective coupling is exactly \(b\). Replacing a target edge \(ij\) by \(\lfloor J_{ij}/b\rfloor\) internally disjoint two-edge paths therefore gives the original finite-spin marginal with coupling \(\lfloor J_{ij}/b\rfloor b\). Every edge of the expanded finite graph has the same strength; every original field is retained; new spins have zero field. The expanded graph may have high degree, which is allowed in the cited finite GHS statement.

The resulting couplings converge entrywise to the finitely many target couplings as \(b\downarrow0\). Every original finite-spin moment, and hence every third cumulant of original spins, is continuous in these finite couplings. Passing the nonpositive GHS third cumulants proves exactly the heterogeneous version needed in TP. No infinite-graph limit or uniform degree theorem is involved.

After the positive pin \(\sigma_a=1\), the remaining graph has nonnegative fields equal to the nonnegative incident couplings from \(a\), in addition to any already nonnegative fields. Thus GHS applies. It can be implemented by deleting \(a\) and adding these fields, or by a positive field limit. With \(B=\sigma_b\), one has \(EB=g\), and
\[
E(X_B\mid B)=\eta_a+\eta_bB,\qquad
EX_B=\eta_a+\eta_bg.
\]
The conditional centered second moment is therefore the TP9 expression. Directly,
\[
\operatorname{Cov}((B-g)^2,B)
=\operatorname{Cov}(1-2gB+g^2,B)
=-2g(1-g^2).
\]
Also
\[
\kappa_3(X_B,X_B,B)
=\operatorname{Cov}((X_B-EX_B)^2,B).
\]
Together these give TP10 with the exact factor \(1-g^2\). GHS is summed with the two original nonnegative source weights, including coincident indices, so it yields
\(\nu_1\le2g\eta_b^2\). Pinning \(b\) instead yields \(\nu_1\le2g\eta_a^2\).

The lower bound is independently \(u_1\ge0\), namely
\(\nu_1\ge-2\eta_a\eta_b\). Since \(0\le g<1\) and the \(\eta\)'s are nonnegative, the final upper comparison by \(2\eta_a\eta_b\) is valid. Thus all of TP8 is established. The proof does not claim \(\nu_1\le0\) and does not apply GHS to a mixed-sign pin or to an allocation product observable.

## 4. The effective quadratic source and its positive coefficients

Conditioning on the full retained spin configuration makes all distinct removed components independent. The conditional source means add to \(X_*\), and their conditional variances add without a covariance term. This proves TP12, with the generated pair-energy term retained. Taking its expectation gives \(E_HQ_H=C\), while the law of total variance gives \(C_*\le C\). The original source response to every retained spin equals the response of \(X_*\), proving TP13.

For a fixed unordered pair \(a,b\), define
\(S_{ab}=\sum_{B:\partial_HB=\{a,b\}}\eta_{B,a}\eta_{B,b}\).
All effective weights are sums of nonnegative terms, so
\[
S_{ab}\le
\left(\sum_{B:\partial_HB=\{a,b\}}\eta_{B,a}\right)
\left(\sum_{B:\partial_HB=\{a,b\}}\eta_{B,b}\right)
\le v_av_b.
\]
TP8 consequently yields
\[
2v_av_b-2S_{ab}\le\Lambda_{ab}
\le2v_av_b+2S_{ab},
\]
which is precisely the coefficient range in TP15. Diagonal spin squares and all \(\nu_{B,0}\) are constants, so centering at the **original** \(C\) leaves exactly the displayed centered pair sum.

Each covariance \(\operatorname{Cov}_H(\sigma_a\sigma_b,\sigma_T)\) is nonnegative by GKS in the actual effective pair ferromagnet. Multiplying the coefficient inequality by those covariances and summing proves TP16. For odd \(T\), both sides vanish by spin flip; for empty \(T\), both vanish by centering. There is no pointwise ordering between the centered source functions and no implied Loewner comparison.

## 5. Actual allocation, the common denominator, and all finite times

The retained spin marginal has already been identified exactly. Two independent original replicas therefore restrict to two independent copies of that same effective law before conditioning on their allocation. Since \(q_H\) is part of the full allocation, the tower property allows \(m\) and \(d\) to be projected directly from \(X^2/C\) and \(XX'/C\).

For the even source, TP12 centered at \(C\) gives the \(\alpha(m_*-1)\) term and exactly the centered energy insertion in TP18. For the odd source, the two removed-replica systems are independent conditional on their two retained spin configurations, giving conditional product mean \(X_*X_*'\). This proves both parts of TP19. The replicas are not asserted independent after conditioning only on \(q_H\).

Under any common Markov kernel of \(q_H\), the extra observation has the specified conditional independence, so conditional expectation proves TP20. The base output law agrees exactly because the retained allocation law agrees exactly. At a deterministic Gaussian field \(h\), the weight \(e^{h\cdot Z}\) is measurable with respect to \(q_H\). Thus the original and retained partition functions coincide, and the projected numerator decomposes over that **same positive denominator**. This proves the fieldwise statement for arbitrary field signs, with no separate numerator or reciprocal-density estimate.

At a fixed output, centering any source is a linear operation. The posterior covariance of \(Z\), its posterior mean, and every other multiplier appearing in GA11 coincide in the two base experiments. Substituting the fieldwise centered-source identity into GA11 therefore proves both kernel equalities in TP21. Finite-state posterior expressions are continuous in the field, so the same versions apply simultaneously at finite Gaussian times. These are exact linear identities and make no positive-time square-norm comparison.

Before normalizing, the original and effective \(F_i\)'s agree, while their variance denominators are \(C\) and \(C_*\). Hence \(s_i=\alpha s_{*,i}\). The observed \(G_{ij}\)'s and the prescribed strengths are identical, proving both \(M=M_*\) and \(A=\alpha^2A_*\). No observation strength or source profile was optimized again.

Expanding the squared centered even projection and the squared odd projection proves TP23, including the negative cross term and negative energy-square term. The original Gaussian inequality \(\delta\ge\delta_Y\) is correctly kept separate. There is no assertion of its analogue for every arbitrary Markov observation.

If \(C_*=0\), full finite spin support implies \(X_*\) is identically zero, hence all \(v_a=0\). Their constituent nonnegative \(\eta\)'s vanish, and TP8 forces every \(\nu_1=0\). TP12 is then constant. Direct projection gives all the stated zero-source equalities without dividing by \(C_*\). This covers detached original source components and empty or zero-strength observation sets.

## 6. Every allocation character and the initial Hessian

For \(T\subset H\), replica independence gives \(Eq_T=G_T^2\). Conditioning the source square on the retained spins yields
\[
E[(m-1)q_T]
=\frac{G_T}{C}
\left(E_H[Q_H\sigma_T]-CG_T\right)
=\frac{G_T}{C}\operatorname{Cov}_H(Q_H,\sigma_T).
\]
This confirms the first line of TP24. Since \(G_T\ge0\), TP16 and \(\alpha=C_*/C\) give the second line with factor \(2\alpha\). Repeated formal observation labels reduce by \(q_i^2=1\), as stated.

At zero field, \(Eq_i=0\) by the individual zero-field replica symmetry. Therefore GA11 reduces to
\[
H^m_{ij}(0)=u_iu_jE[(m-1)q_iq_j].
\]
Nonnegative \(u\)'s and TP24 give the asserted nonnegative entrywise comparison. Its diagonal is zero because \(q_i^2=1\) and the source is centered. Squaring each entry and summing gives TP25 with factor \(4\alpha^2\). Neither covariance-operator ordering nor a new universal improvement over GA18 has been inferred.

The stopping point in Section 6 is correct. Coefficientwise ordering of the zero-field moment numerators does not order a squared centered numerator after division by a random common output density. Exact linearity of the energy decomposition also does not eliminate its cross term. The manuscript explicitly leaves the all-time variance and squared-Hessian estimates unproved.

## 7. The three-spin path and the unresolved stronger sign

For the path \(a-z-b\), ordinary tree correlations give
\(f_a=t_1\), \(f_b=t_2\), and \(g=t_1t_2\). Since \(X_B=\sigma_z\), one has \(c_B=1\), \(h_B=g\), \(u_0=1\), \(u_1=0\). Substitution in TP3 gives exactly TP26, with both \(\eta\)'s strictly positive.

For the retained two-spin allocation, writing \(\tau_i=q_i\sigma_i\), the conditional single-replica weight is
\[
\exp\{j_B\sigma_a\sigma_b(1+q_aq_b)\}.
\]
When \(q_aq_b=-1\) its energy vanishes, and when \(q_aq_b=1\) its edge coupling is \(2j_B\). This proves TP27. Both allocation products have positive probability because \(0<g<1\). Thus \(m_*\) is nonconstant, while the original \(X^2=1\) makes \(m\) identically one. The energy coefficient \(-2\eta_a\eta_b\) cancels the effective centered square exactly. This disproves the extension of the AP affine identity with that term omitted; it does not disprove an upper bound for the original even variance.

For TP28, the identities
\[
f_a=\eta_a+g\eta_b,\quad f_b=\eta_b+g\eta_a
\]
give
\[
2f_af_b-2gC_{\rm lin}
=2(1-g^2)\eta_a\eta_b.
\]
Combining this with the definition of \(U_4\) and \(\nu_1\) proves the exact displayed formula. In particular the zero-field sign \(U_4\le0\) leaves a positive \(2gC_{\rm lin}\) term and does not establish the stronger sign.

The stated scope of [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, was checked directly together with the finite model and the surrounding boundary-condition discussion. It bounds a field covariance by its zero-field comparison; it does not order the two nonzero pinned conditions used in the open candidate. That result is not a premise of TP1–TP28.

The new discovery script and its saved JSON were read, without rerunning them. The design uses seed 1336, five interior sizes from two through six, 200 trials each, nonnegative integer source weights, and rational hyperbolic-tangent edge parameters. It excludes an edge between the two pinned terminals, uses the correctly normalized weight product \(\prod_e(1+t_e\sigma_i\sigma_j)\), and would enter exact arithmetic only if the floating difference exceeded its discovery threshold. The saved maximum difference 5.684341886080802e-14 is below that threshold, with 1000 recorded trials and no exact witness. These files document an unsuccessful discovery attempt; they certify no general sign and support no step in the proof.

## 8. Accepted theorem and boundary

Accepted: the exact finite two-terminal trace; nonnegative effective linear source; the generated conditional energy insertion; both bounds in TP8; the positive quadratic coefficient comparison with no number-of-components loss; every common-channel and fieldwise source identity; unchanged operator constraint and exact \(A\) scaling; every zero-field allocation-character comparison; the initial Hessian comparison; all zero-source conventions; and the exact path cancellation and algebraic form of the stronger open sign.

The hypotheses allow arbitrary cycles, heterogeneous finite nonnegative couplings, multiple attachments through the same two vertices, and any retained finite graph. A component attached through three or more retained vertices is outside the proof. The full critical cubic exterior has not been reduced to this class. No infinite-volume theorem, uniform positive-time \(A\)-budget, critical non-Gaussian lower bound, pure-power normalization, full scaling limit, or OS/Möbius package is obtained.

This is one complete nonparticipant review of the frozen mathematical manuscript. It does not count retained AP or GA review histories again, and it makes no stronger claim about the exploratory sign than the manuscript does. No old file or frozen proof was edited.

