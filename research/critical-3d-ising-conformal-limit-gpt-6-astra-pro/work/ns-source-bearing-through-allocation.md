# P49 follow-up: source-bearing through components and the original generating current

Ising 3.3.1, 2026-10-09 UTC. Unreviewed author exploration by root and p42_active_response, following frozen SFT. This is a separate scratch note; it changes no frozen target, canonical object, peer file, source rule or stopping time. The equations below are not a new registered or independently reviewed claim.

**Outcome.** A total-current allocation can return one explicitly defined part of SFT's source-bearing through event to a component of the original generating currents, with all queried integer counts and the actual second current preserved. It requires an auxiliary \(X\)-current and the exact connection normalizer
\[
c_k=\frac{s'_k\,G_{H_k}(x,y)}{s_k}
    =R_k\kappa_kG_0(x,y)^2\in(0,1].
\]
Only the \(c_k\)-weighted completed subfee is paid by the existing original-current neighbourhood bound. The unweighted subfee retains an inverse \(c_k\), and the complementary allocation part remains. No vanishing upper bound for SFT's \(\mathcal R_R^S\), the whole through gap, or \(J_0\) is obtained.

## 1. Fixed actual prefix; every queried count is kept

Use SFT's original experiment, old logarithmic radius \(L=L_\delta\), original selected event \(\mathcal E_{R,k}\), and \(\mathsf{Far}_{k,L}\). At a supported selected nonbridge prefix \(k<\nu\), fix the physical marks and **both colours' actual integer counts on every queried edge** \(F_k\). Let
\[
H=G\setminus F_k,\quad S=S_{1,k},\quad S_2=S_{2,k},
\quad X=x\triangle y,\quad \mathcal B=S\triangle X,
\quad s=g_H(S),\ s'=g_H(\mathcal B),\ s_2=g_H(S_2),\ g=G_H(x,y).
\]
All four correlations are positive on this region. The sources of the genuine original remaining currents are \((S,S_2)\). Conditional on the entire fixed integer prefix their law is
\[
\mathsf P_k=P_H^S\otimes P_H^{S_2}.
\tag{1}
\]
Finite factorial factorization proves (1); the fixed queried-count factors cancel from this conditional law. The adaptive next edge is fixed by the legal observed prefix. Magnitudes conditional on each parity are source independent. Therefore augmenting the parity filtration with those already queried magnitudes leaves the original likelihood ratio, common density \(L_k\), and original-heavy parity unchanged. None of the operations below touches an edge of \(F_k\).

If \(q_i\) denotes the fixed integer current of colour \(i\) on \(F_k\), SG2 gives \(\partial(q_1\oplus n_1)=a\triangle b\) and \(\partial(q_2\oplus n_2)=\varnothing\). These are exactly the original complete source constraints. Only \(n_1,n_2\) are pasted to the actual queried counts; no supplementary or SFT test current is pasted into the physical experiment.

Retain the genuine auxiliary SFT law
\[
(\widehat n,b_0)\sim P_H^{\mathcal B}\otimes P_H^\varnothing.
\]
Here \(b_0\) is the original **auxiliary** vacuum current defining SFT's score; it is not the actual second current. Write \(\mathsf D=\{x\not\leftrightarrow y\}\) for global disconnection in \(\widehat n+b_0\). The graph throughout this note is \(H\), not SHR's post-query graph \(H\setminus e_k\).

Let \(\mathsf T\) be SFT's exterior-through event, and let \(\mathsf E_0\) mean that a complete component of \(\widehat n+b_0\) touches both balls and avoids every vertex of \(\mathcal B\). The exact remaining event and its score are
\[
\mathsf E_S=\mathsf D\cap\mathsf T\cap\mathsf E_0^c,
\qquad
a_{S,k}=P_H^{\mathcal B,\varnothing}(\mathsf E_S).
\tag{2}
\]
This is SFT7's full exterior marginal and four-interior-kernel integral. Working with its assembled full auxiliary pair does not change that marginal, its four local partition factors or its source normalization.

## 2. Why direct allocation on the disconnected auxiliary pair fails

For a total integer current \(N\), let \(F_A(N)\) mean that \(A\) meets each complete positive-support component in an even number of vertices, including isolated vertices. Distinguishable-copy allocation with first source \(A\) is possible precisely on \(F_A(N)\).

The total current \(\widehat n+b_0\) has boundary \(\mathcal B=S\triangle X\). Its every complete component contains an even number of \(\mathcal B\)-sources. Consequently
\[
F_S(\widehat n+b_0)
\quad\Longleftrightarrow\quad
x\leftrightarrow y\text{ in }\widehat n+b_0.
\tag{3}
\]
On \(\mathsf D\), \(F_S\) is therefore false. Directly reallocating this same total current from \((\mathcal B,\varnothing)\) to \((S,X)\) cannot carry the remaining event. In particular, the fact that a through component contains some vertices of \(S\) does not establish a legal original-current allocation. Changing to \((S,S_2)\) additionally changes the total boundary unless the actual \(S_2=X\); no such equality is assumed.

Equation (3) is the usual source-feasibility parity test already underlying CE's switching identity, not a new obstruction theorem.

## 3. A normalized supplementary-current allocation

Introduce, only in this fixed-prefix auxiliary identity, an independent current
\[
m^X\sim P_H^X.
\]
It does not become part of the original physical experiment, and is not asserted to be the restriction of one fixed global auxiliary current shared by every query. Also retain an independent actual-second-current variable \(n_2\sim P_H^{S_2}\). In the forward construction the four variables are
\[
\widehat n\sim P_H^{\mathcal B},\quad
b_0\sim P_H^\varnothing,\quad
m^X\sim P_H^X,\quad
n_2\sim P_H^{S_2},
\]
independent conditional on the fixed original prefix. The event \(\mathsf E_S\) uses only \(\widehat n+b_0\).

Put \(N=\widehat n+m^X\). Its boundary is \(S\), and \(x,y\) are connected in its support because the \(X\)-current alone connects them. Distribute the distinguishable copies of \(N\) with first boundary \(S\); call the result \((n_1,m^0)\), with sources \((S,\varnothing)\). At fixed finite \(N\), the distribution of \(n_1\) is proportional to
\[
\mathbf1_{\{\partial n_1=S,\ 0\le n_1\le N\}}
       \prod_e {N_e\choose (n_1)_e}.
\]
The source-independent allocation count on each feasible component gives, as laws of the **total** current,
\[
d\mathsf{Law}_{P_H^{\mathcal B,X}}(N)
 =
 \frac{s}{s'g}\,
 \mathbf1_{\{x\leftrightarrow y\text{ in }N\}}\,
 d\mathsf{Law}_{P_H^{S,\varnothing}}(N).
\tag{4}
\]
Indeed the partition products are \((Z_H^\varnothing)^2s'g\) and \((Z_H^\varnothing)^2s\), and the feasibility condition for splitting a total with boundary \(S\) into \((\mathcal B,X)\) is exactly that the targets are connected. Thus
\[
c_k:=P_H^{S,\varnothing}(x\leftrightarrow y)
     =\frac{s'g}{s},\qquad 0<c_k\le1.
\tag{5}
\]
The upper bound also follows from GKS, \(s'g\le s\). It is not a lower bound for \(c_k\).

Under the forward construction the reallocated pair \((n_1,m^0)\) has \(P_H^{S,\varnothing}\) conditioned on its total connecting \(x,y\). The actual \(n_2\) is independent of this reallocation and keeps source \(S_2\); the original SFT vacuum \(b_0\) also remains independent. Conditional on \(N\), the reverse allocation of \(\widehat n\) with boundary \(\mathcal B\) is its normalized copy-allocation kernel, denoted \(\mathcal A_{\mathcal B}(N,d\widehat n)\). In the constructed coupling the forward and reverse allocations can be independent given \(N\).

This does not reset the actual second colour to vacuum. The two vacuum variables in the reverse formula below have distinct roles: \(m^0\) is the partner in (4), and \(b_0\) is SFT's unchanged auxiliary vacuum. Neither is substituted for \(n_2\).

## 4. A definite subevent really attaches to the original complete \(K\)

On \(\mathsf E_S\), choose the first pair \((u_*,v_*)\) in a fixed ordering of \(\partial Q_x\times\partial Q_y\) that lies in one exterior positive-support component. Let \(C_*\) be its complete component in \(\widehat n+b_0\). Since \(\mathsf E_0\) fails, \(C_*\) meets \(\mathcal B\). Its \(\mathcal B\)-source count is positive and even; \(\mathsf D\) prevents it containing both targets. Hence \(C_*\cap S\ne\varnothing\). Choose \(z_*\) as the first element of this finite set in a fixed ordering. All choices are functions of the complete auxiliary pair and original marks, with no new experimental stopping or sampling rule.

In the reallocated pair, impose the additional event
\[
z_*\leftrightarrow u_*
       \quad\text{in the actual remaining union }n_1+n_2.
\tag{6}
\]
Unlike a path in \(\widehat n+b_0\), this path uses the true residual sources \((S,S_2)\). Append the fixed original integer counts on \(F_k\) to \(n_1,n_2\). SG's queried odd genealogy connects \(z_*\in S\) to an original physical root. Therefore (6) puts \(u_*\in Q_x\) in the original complete generating component \(K\). If the roots are distinct they lie in the same complete original component by source parity; the repeated-root case has no charged query. Extra even positive queried counts are also kept and can only add support.

It is essential that (6) is an additional event of this coupling. The original auxiliary source hit does not imply it, and no uniformly positive probability of (6) is proved.

## 5. The heavy answer and the exact completed measures

For \(v_k>0\), let \(\eta_*=\mathbf1_{\{\mathfrak d_k<0\}}\) be the original-heavy first parity in SG's sign convention, and let
\[
p_* =P_H^S(n_1(e_k)\bmod2=\eta_*)>0.
\]
The second answer law is common, including its integer magnitudes. OC10 gives the pointwise original answered decrement
\[
h_k=\mathbf1_{\{k<\nu,\mathcal E_{R,k}\}}
       \frac{L_kv_k}{p_*}\,
       \mathbf1_{\{n_1(e_k)\bmod2=\eta_*\}}.
\tag{7}
\]
The variables in (7) are the actual original currents. When \(v_k=0\), set the following scores to zero; no heavy conditional law is then used. Nonseparating forced answers have zero weight, and the separating answer excluded by \(T\) is never inserted.

For an actual residual pair \(n_1,n_2\), define
\[
\begin{aligned}
j_k(n_1,n_2)
={}&E_{m^0,b_0\sim P_H^{\varnothing,\varnothing}}
 \left[
 \mathbf1_{\{x\leftrightarrow y\text{ in }N=n_1+m^0\}}
 \int\mathcal A_{\mathcal B}(N,d\widehat n)\,
       \mathbf1_{\mathsf E_S(\widehat n,b_0)}
       \mathbf1_{\{z_*(\widehat n,b_0)\leftrightarrow u_*(\widehat n,b_0)
                         \text{ in }n_1+n_2\}}
 \right].
\end{aligned}
\tag{8}
\]
Off the connection event, the inner integral is set to zero before evaluating an infeasible reverse allocation. No conditional law on a null allocation class is assigned. Equation (6) proves \(0\le j_k\le\mathbf1_{\mathsf{Bad}_L}\) on the full original sample, where CGN uses \(\mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\}\).

Let \(a_{\mathrm{rec},k}\) be the forward-coupling probability of \(\mathsf E_S\), (6), and an original-heavy parity of the reallocated \(n_1\). By (4), exactly
\[
0\le a_{\mathrm{rec},k}\le a_{S,k},\qquad
c_ka_{\mathrm{rec},k}
 =E_{\mathsf P_k}
       [\mathbf1_{\{n_1(e_k)\bmod2=\eta_*\}}j_k(n_1,n_2)].
\tag{9}
\]
This is a bounded predictable score after the whole auxiliary expectation is taken. The indicator inside that expectation is not an actual future answer of the original experiment.

Now use the original completed functional \(\mathcal H_{\mathrm{Far}}(f)=E_P\sum_k h_k\mathbf1_{\mathsf{Far}_{k,L}}f_k\). Conditioning the left side below only for the predictable score, and then using (7) to return to the actual answer, gives
\[
\begin{aligned}
\mathcal H_{\mathrm{Far}}(c\,a_{\mathrm{rec}})
 &=E_P\sum_k h_k\mathbf1_{\mathsf{Far}_{k,L}}p_*j_k,\\
\mathcal H_{\mathrm{Far}}(a_{\mathrm{rec}})
 &=E_P\sum_k h_k\mathbf1_{\mathsf{Far}_{k,L}}
                         \frac{p_*}{c_k}j_k.
\end{aligned}
\tag{10}
\]
For example, conditionally on a prefix both sides of the first line equal
\(L_kv_kE_{\mathsf P_k}[\mathbf1_{\eta_*}j_k]\), with the original predictable masks. Thus \(L_kv_k\) has not been inserted into an arbitrary future event. The \(p_*\) is necessary; it comes from the actual original-heavy completion, not an independently sampled answer.

Because \(p_*\le1\) and \(j_k\le\mathbf1_{\mathsf{Bad}_L}\), CGN4–7 on the original full-current space now give
\[
0\le\mathcal H_{\mathrm{Far}}(c\,a_{\mathrm{rec}})
 \le E_P\!\left[(\sum_kh_k)\mathbf1_{\mathsf{Bad}_L}\right]
 \le\Lambda\,b_R(L)
 \le16(2L_\delta+3)^3\delta_R^{1-\theta}=o(1).
\tag{11}
\]
Only this weighted subfee has received a payment. It uses no IP-H. Equation (10)'s second line retains the inverse \(c_k\), and no comparison of that line with (11) is obtained.

## 6. Full original coefficients and the precise stopping point

Let \(\mathfrak d_k\), \(W_4\), \(n_k\) and \(\zeta_{F_k+e_k}\) be SFT16's unchanged quantities. The scores use the past counts only through their parities; all magnitudes are retained when identifying the actual full \(K\). Summing those queried magnitudes under their true conditional law returns the exact original parity-prefix coefficient
\[
\begin{aligned}
\mathcal H_{\mathrm{Far}}(a_{\mathrm{rec}})
={}&
\sum_{k,\beta_k,x,y}
 W_4G_0t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
 \mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L}\}}
 L_k\frac{s_2}{s'}|\mathfrak d_k|
 \frac{s}{s'g}\,
 E_{\mathsf P_k}[\mathbf1_{\eta_*}j_k]\\
={}&
\sum_{k,\beta_k,x,y}
 W_4t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
 \mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L}\}}
 L_k\frac{G_0s\,s_2}{(s')^2g}|\mathfrak d_k|
 E_{\mathsf P_k}[\mathbf1_{\eta_*}j_k].
\end{aligned}
\tag{12}
\]
The original \(s_2/s'\) survives, as does the supplementary conditional normalizer \(s/(s'g)\). In particular, the vacuum \(b_0\) in (8) has not removed the actual \(S_2\). The four original Gaussian weights remain.

Here \(\kappa_k=g/G_0\), so the actual CR range gives \(c_k=R_k\kappa_kG_0^2\). On selected prefixes \(c_k\le\Lambda G_0^2<\delta_R^{2\alpha}\) when \(\alpha>0\). This upper bound illustrates that the normalization may be small; it supplies no usable uniform lower bound. The proof needs only \(c_k>0\), not any new source-threshold split.

The remaining SFT fee has the exact nonnegative split
\[
\mathcal R_R^S
 =\mathcal H_{\mathrm{Far}}(a_{\mathrm{rec}})
  +\mathcal H_{\mathrm{Far}}(a_S-a_{\mathrm{rec}}).
\]
The first term is the inverse-\(c_k\) expression in (10)/(12). The second contains the allocation outcomes that do not give the selected actual attachment and heavy answer. Neither term is shown to vanish, and no positive fraction of the original fee is asserted to lie in the paid weighted part. This is the stopping point of this bounded attempt.

## 7. Critical construction, full marks and attribution

The allocation derivation is first finite, with all factorial normalizers and source feasibility retained. In the actual critical \(H\), SG/KS construct each fixed finite-source current law. Every two-current union with those fixed finite sources has finite components almost surely. Thus the conditional distinguishable-copy allocation is the product of its finite-component kernels. To pass (4), include a fixed cylinder test of the total current and the complete target components in the finite-root data. Their countable probabilities converge in total variation, and \(s,s',g\) converge at the fixed deleted prefix. The finite identity then holds on total-current cylinder tests and extends to an equality of measures. The joint allocation coupling can therefore be constructed directly in the actual critical laws. Global \(\mathsf E_S\), selected-component and actual-\(K\) indicators are evaluated in this already constructed coupling; no global event is inferred from bare cylinder convergence. No finiteness of the union of all four auxiliary/original currents is used.

All source sets and queried edges are fixed finite sets in this passage. No uniform control for arbitrary far sources or large allocation components is claimed. The resulting \(a_{\mathrm{rec}}\le a_S\le1\) is a genuine fixed-prefix probability. Nonnegative sums and the original \(E\sum h\le3\) make the completed expressions finite. Full four Gaussian marks can be restored at fixed \(R\) using SFT's initial envelope \(P_{\mathrm{marks}}\xi=W_4g_G(a\triangle b\triangle X)\le W_4\), without recomputing the original strict thresholds or query process. Only afterwards is the old positive-deficit limit considered in (11).

RI's earlier original-current reinsertion was fully reread for scope: it uses a globally sampled \(A_0\triangle X\) current, a matching condition and a different common-kernel correction. Those corrections are not imported or discarded here. The present supplementary \(X\)-current lives only in a fixed-prefix auxiliary identity. B's separate P49 post-answer allocation uses the query-root source \(\partial e\triangle X\) and its own inverse feasibility normalizer; it is neither read as a new premise nor duplicated here.

Root requested the exact source-bearing-through return to original \(K\), and required all integer counts, the actual second source, original heavy completion and normalizers. This author derived (3)–(12) and the explicit attachment subevent. These are author calculations, not an independent review. The only paid upper is the \(c\)-weighted subfee in (11); there is no new same-law unweighted payment, positive capture result or O1–O5 closure.

