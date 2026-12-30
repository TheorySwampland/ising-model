# Endpoint information, complete-component entropy, and the finite-history scale

Date: 2026-10-08, batch 11. Author: entropy11. **Status: complete proof candidate; independent review pending.** The prescribed non-Gaussian conformal-limit problem remains open.

The accepted original-source history has substantially less information in its endpoint projection than in its complete components. This note proves the precise decomposition for every finite horizon and for the positive uncrowded ghost ensemble. It also gives two genuine finite Ising calibrations: fixed-coupling dimers show why a small cumulative variance loss does not enlarge the information horizon beyond order \(\delta^{-1/2}\); uniform-critical induced cubic subgraphs show why the finite history identities and a good plane-source Laplace bound cannot alone control bulk count entropy.

The two-step complete-component TV and logarithmic interaction identities are already proved by unit 3.3.5, PR13–PR20, and are credited below. The new statements here retain arbitrary finite \(m\), the full ordered endpoint disintegration, the exact Poissonized law, and the two calibrations. No smallness of the actual critical complete-component interaction is proved.

## 1. Read boundary and the two different entropy questions

At the fixed checkpoint [047b2744f581ba861fe41424c559588792a20d72](https://github.com/TheorySwampland/ising-model/tree/047b2744f581ba861fe41424c559588792a20d72), the following four unit-3.3.1 proof/review pairs were read in full; each exact scratch copy was checked against its Git blob and byte count.

| Manuscript | Git blob | Bytes |
| --- | --- | ---: |
| [horizon-entropy-clearing-criterion.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/horizon-entropy-clearing-criterion.md) | fdd4af53822352f0f48a36c21ba772cb2671ea10 | 22490 |
| [Its review](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-horizon-entropy-clearing-criterion.md) | 6f1877d37a2a7672d452ce4cf033cd403da5bd8c | 13297 |
| [component-likelihood-low-moment-budget.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/component-likelihood-low-moment-budget.md) | 3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555 | 12944 |
| [Its review](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-component-likelihood-low-moment-budget.md) | c550680d3faf8a1e74b17a7d049ee5f605e4648b | 9696 |
| [contact-count-entropy-reduction.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/contact-count-entropy-reduction.md) | 8379eadfc3330b215ed8f063ff2614a8b74eef64 | 12555 |
| [Its review](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-contact-count-entropy-reduction.md) | 627fc86d95754e9500fb8b491d7337d2f5ac95c8 | 8937 |
| [connected-support-separator-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/connected-support-separator-obstruction.md) | e2218f4c065c20de88f7dc87c649df3b79135197 | 16394 |
| [Its review](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-connected-support-separator-obstruction.md) | 60fd27f8bbaa3f5db1430fb3594f46b18c08a69d | 11060 |

The entropy cutoff, tree formulas, crossing-even-current factor, count projection, and cyclic-support algebra were reconstructed at their stated scope. Their historical native inequalities, primary critical-temperature certificate, and all-space path-budget theorem remain explicitly attributed inputs; the latter's complete separate proof and checker were not newly audited here. The low-branching continuation was not used in this proof.

HE uses the original opposite macroscopic smooth sources \(u_R,v_R\), original clock rate, selected radii and a fixed enlarged plane patch. Its unproved condition is
\[
H_{\rm support}(R,L)=o(\log(1/\delta_R)).
\]
C1–C16 improve that sufficient condition to the finite **contact-count** entropy \(H_{\rm count}\), retaining the original plane reference law. The all-space induced-path contribution can be omitted at the logarithmic scale, through the separately credited IP theorem. None of these papers proves the remaining entropy rate. Their count density compares **two differently sourced one-component laws**, whereas the information below compares **one source's interacting history with its own independent component replicas**. These are different likelihood ratios.

Unit 3.3.5 [positive-response-transfer.md](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/positive-response-transfer.md), blob bcdc72a3b4762271836c7ef14b58d8e946608803, and its [review](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-positive-response-transfer.md), blob 3be44c15c0f1943236e6e3c92f16b37048408d38, were read for PR1–PR20 and their complete finite-law review, with §7's plane discussion read as a stated interface. Their Gaussian heat and IIC chains are not newly certified here. In particular, the exact two-step TV and conditional-disjoint KL formulas below are not claimed as new.

Own [GI](green-interaction-transfer.md) and [its review](review-green-interaction-transfer.md), [AT](augmentation-transfer.md) and [its review](review-augmentation-transfer.md), and PB3–PB18 with the corresponding [review](review-plane-clearing-bridge.md) supply the finite source, accepted history and clearing identities. The necessary algebra is reproduced below. The original problem and ENTRY were read first.

## 2. Arbitrary finite history and its exact density

Let \(H\) be a finite free zero-field ferromagnetic graph, with finite nonnegative couplings and one fixed nonzero source \(w\ge0\). On each induced remainder keep exactly \(w|_D\). Write
\[
V=E_HM_w^2,\qquad \delta=-\kappa_{4,H}(M_w)/(2V^2),
\quad p_H(a,b)=w_aw_bG_H(a,b)/V.
\tag{CE1}
\]
Ordered repeated endpoints retain their marks. Let \(Q_H\) be the law of the complete sourced-plus-vacuum component together with this ordered pair. Components below may be recorded just by their vertex supports: every raw internal integer-current multiplicity is summed exactly, and the exterior weight remains \(Z(H\setminus K)^2\). Retaining those internal multiplicities as extra marks gives the same density formulas.

Draw the actual history \(K_i\sim Q_{D_{i-1}}\), \(D_i=D_{i-1}\setminus K_i\), with cemetery records after source extinction. Define
\[
v_i=V_{D_i}/V,\quad
A_m=\prod_{i=1}^{m-1}v_i,\quad
\Sigma_m=A_m\mathsf P_m,\quad T_m=\Sigma_m(1),\quad
\mu_m=Q_H^{\otimes m}.
\tag{CE2}
\]
The empty products give \(A_0=A_1=1\). On the pairwise-disjoint, noncemetery event \(\mathcal D_m\), AT17 gives
\[
\Sigma_m=\mathbf1_{\mathcal D_m}W_m^2\mu_m,\qquad
W_m=\frac{Z(H)^{m-1}Z(D_m)}
             {\prod_{i=1}^mZ(H\setminus K_i)}\ge1,
\quad
1-T_m\le {m\choose2}\delta.
\tag{CE3}
\]
There is no terminal \(v_m\) in \(A_m\). A \(\mu_m\)-positive disjoint record has positive source mass at every required transition, so \(A_m>0\) there. Its actual density is \(W_m^2/A_m\ge1\). Off \(\mathcal D_m\), \(\mu_m\) can have overlapping components, whereas the actual law can only have cemetery records.

Set \(h_m=1-\mu_m(\mathcal D_m)\). The negative part of \(\mathsf P_m-\mu_m\) is exactly \(\mu_m|_{\mathcal D_m^c}\). Therefore
\[
\boxed{\|\mathsf P_m-\mu_m\|_{\rm TV}=h_m.}
\tag{CE4}
\]
When \(T_m>0\), put \(S_m=\Sigma_m/T_m\). Its density relative to \(\mu_m\) is \(W_m^2/T_m\ge1\) on \(\mathcal D_m\) and zero elsewhere, so also
\[
\boxed{\|S_m-\mu_m\|_{\rm TV}=h_m,\qquad
       \|\mathsf P_m-S_m\|_{\rm TV}\le1-T_m.}
\tag{CE5}
\]
These extend PR13 and PR19 from two steps, using the already proved arbitrary-history identity CE3. If \(T_m=0\), no \(S_m\) is defined. Positivity and finite \(W_m\) then imply \(\mu_m(\mathcal D_m)=0\), so CE4 gives distance one.

Every \(\mu_m\)-positive noncemetery disjoint record has positive probability under all three measures, and every noncemetery actual record is \(\mu_m\)-positive. Thus \(S_m\) and \(\mu_m(\cdot\mid\mathcal D_m)\) are mutually absolutely continuous when \(T_m>0\). In contrast, \(\mu_m\not\ll S_m\) whenever \(h_m>0\). The actual law can additionally put positive cemetery mass outside \(\mu_m\)'s support. Forward finite KL statements must not be reversed across either support loss.

## 3. What endpoint information removes, and what it leaves

Let \(e=((a_i,b_i))_{i\le m}\) be the full ordered endpoint record and \(p_m=p_H^{\otimes m}\). The endpoint marginal \(\eta_m\) of \(\Sigma_m\) satisfies GI21–GI22:
\[
\eta_m=f_m p_m,\qquad 0\le f_m\le1,\qquad
\int f_m\,dp_m=T_m.
\tag{CE6}
\]
For a \(p_m\)-positive endpoint sequence, its density is
\[
f_m(e)=E_{\rm successive\ fixed\ pairs}
   \prod_{i=1}^m\frac{G_{D_{i-1}}(a_i,b_i)}{G_H(a_i,b_i)}.
\tag{CE7}
\]
Every numerator is evaluated in the actual remainder and is zero when a mark is removed. Source normalizers cancel because of \(A_m\). This proves the bound by one without interpreting \(m\ge3\) as independent physical currents avoiding each other.

Assume \(T_m>0\), and let \(s_m=\eta_m/T_m\) be the endpoint law under \(S_m\). Define
\[
J_m=E_{S_m}\log W_m,\qquad
B_m=E_{s_m}[-\log f_m(e)].
\tag{CE8}
\]
The expectation uses only \(f_m>0\), so no \(0\log0\) ambiguity occurs. Finite \(H,m\) give finite support/endpoint alphabets and finite quantities. If internal current multiplicities are additionally retained, the density still depends only on these finite alphabets, so the same information is finite. Direct substitution yields
\[
\boxed{
D(S_m\Vert\mu_m)=2J_m-\log T_m,\qquad
D(s_m\Vert p_m)=-\log T_m-B_m.}
\tag{CE9}
\]
Consequently
\[
0\le B_m\le-\log T_m,\qquad
\boxed{D(s_m\Vert p_m)\le-\log T_m.}
\tag{CE10}
\]
The same density bound gives \(D_q(s_m\Vert p_m)\le-\log T_m\) for every Rényi order \(1<q\le\infty\). In particular the endpoint KL is \(O(m^2\delta)\) whenever \(m^2\delta\to0\).

Disintegrate both complete laws over their endpoints. The reference conditional law is the product of the original fixed-pair augmented-component kernels. Define
\[
\mathcal I_m=
E_{e\sim s_m}D\bigl(S_m(dK_1\cdots dK_m\mid e)
             \Vert\mu_m(dK_1\cdots dK_m\mid e)\bigr).
\]
The exact conditional density is
\[
\frac{dS_m(\cdot\mid e)}{d\mu_m(\cdot\mid e)}
   =\mathbf1_{\mathcal D_m}\frac{W_m^2}{f_m(e)}.
\]
The KL chain rule therefore becomes
\[
\boxed{
\mathcal I_m=2J_m+B_m,\qquad
2J_m\le\mathcal I_m\le2J_m-\log T_m.}
\tag{CE11}
\]
This is the main information separation. On the small-defect finite-history scale, the entire endpoint error can vanish while the **conditional complete-component information** still contains \(2J_m\). No estimate of \(J_m\) follows from endpoint domination.

For any measurable projection of the endpoint record, data processing preserves CE10. The number of contacts of a complete component with a plane is not such a projection. The two source laws in HE/C are not the disintegrations in CE11 either.

There is also an exact interaction budget relative to independent disjoint histories:
\[
2J_m=
D\bigl(S_m\Vert\mu_m(\cdot\mid\mathcal D_m)\bigr)
+\log\frac{T_m}{1-h_m}.
\tag{CE12}
\]
Thus \(2J_m\ge\log[T_m/(1-h_m)]\). This is the arbitrary-\(m\) version of PR15, with normalized \(J_m\). It is not a new reverse augmentation theorem. If \(T_m\to1\) and \(h_m\to1\), the actual accepted interaction necessarily diverges; proving either premise at a useful moving spatial scale remains a separate problem.

## 4. Poissonized uncrowded histories: an information statement for a real ghost experiment

Use the GI ghost experiment on this same finite \(H,w\): ghost edge \(xg\) has coupling \(hw_x\), there are two zero-source currents, and every complete internal component is retained after removing the ghost. Set \(t=Vh^2\), and
\[
P_H(z)=\sum_{m\ge0}\frac{(Vz)^m}{m!}T_m,\qquad
q(t)=e^{-t}P_H(t/V).
\tag{CE13}
\]
The positivity and pairing bounds in GI imply
\[
1\ge q(t)\ge1-\tfrac12\delta t^2,\qquad q(t)>0.
\tag{CE14}
\]
The last positivity follows already from the \(m=0\) term.

Condition the actual ghost experiment on having no component with four or more ghost legs. Uniformly order its two-leg components and retain each ordered source pair using the GI color/factorial convention. The law \(\mathcal S_t\) of their count, complete components and endpoints is exactly
\[
\mathcal S_t|_{\{m\}}
=\frac{t^m}{m!\,P_H(t/V)}\Sigma_m.
\tag{CE15}
\]
This follows from the positive component expansion; all remaining zero-leg components have been summed in their complete exterior partition. The source marks are not assigned to an independent geometric component after sampling.

Let \(\mathcal M_t\) be a Poisson count of mean \(t\), followed by independent original \(Q_H\) component records. On its count-\(m\) sector,
\[
\frac{d\mathcal S_t}{d\mathcal M_t}
=\mathbf1_{\mathcal D_m}\frac{W_m^2}{q(t)}.
\tag{CE16}
\]
Write \(\mathcal E_t\) and \(\mathcal P_t\) for the corresponding endpoint/count projections; \(\mathcal P_t\) is marked Poisson with marks \(p_H\). Then
\[
\frac{d\mathcal E_t}{d\mathcal P_t}(m,e)=\frac{f_m(e)}{q(t)}.
\]
As before, defining \(\mathcal J_t=E_{\mathcal S_t}\log W_m\) and
\(\mathcal B_t=E_{\mathcal E_t}[-\log f_m]\), one gets
\[
\boxed{
\begin{aligned}
D(\mathcal S_t\Vert\mathcal M_t)&=2\mathcal J_t-\log q(t),\\
D(\mathcal E_t\Vert\mathcal P_t)&=-\log q(t)-\mathcal B_t
                                  \le-\log q(t),\\
E_{\mathcal E_t}D(\hbox{conditional components}\Vert
                      \hbox{original independent fixed-pair kernels})
 &=2\mathcal J_t+\mathcal B_t,\\
0\le\mathcal B_t&\le-\log q(t).
\end{aligned}}
\tag{CE17}
\]
Although the reference count is unbounded, the finite graph permits only finitely many uncrowded marked components, so no limiting entropy exchange is needed. At \(t=0\), both records are empty and every displayed information is zero.

For \(\delta t^2/2<1\),
\[
D(\mathcal E_t\Vert\mathcal P_t)
 \le-\log(1-\delta t^2/2).
\tag{CE18}
\]
In particular this endpoint/count KL tends to zero for any finite-graph sequence with \(\delta t^2\to0\). The complete conditional geometry still contains \(\mathcal J_t\).

Conditioning on no crowding is essential to the KL statement. Sending crowding to a cemetery gives the unconditional GI28a TV comparison, but its forward KL relative to a marked Poisson law with no cemetery is infinite whenever crowding has positive probability. No reverse absolute continuity is asserted. CE17 concerns complete component records only after the explicitly specified conditioning.

## 5. Fixed-coupling dimers calibrate the information horizon

Take \(n\) mutually nonadjacent dimers, each with one edge of the same fixed coupling \(k>0\), and \(w=1\) on all \(2n\) vertices. They can be embedded as an induced cubic subgraph; \(k=\beta_c\) is allowed. Put
\[
s=\tanh k,\quad v=2(1+s),\quad b=1-s^2,\quad
d=\frac{1+3s}{2(1+s)},\quad c=\frac b{v^2}
       =\frac{1-s}{4(1+s)}.
\]
Independence of the spin blocks gives
\[
V=nv,\qquad \delta=d/n,\qquad
P_H(z)=(1+vz+bz^2)^n.
\tag{CE19}
\]
For one dimer, the source-component probabilities are
\(Q(\{1\})=Q(\{2\})=(1-s)/2\), \(Q(\{1,2\})=s\).
Its two-singleton accepted sector has coefficient \(b\), agreeing with
\(V^2T_2/2\). This independently derives CE19.

Consider the normalized accepted law at fixed \(1\le m\le n\). Let \(R_2\) count dimers occupied by two selected singleton components. Its unnormalized mass at \(r\) is
\[
\frac{n!}{r!\,(m-2r)!\,(n-m+r)!}\,b^rv^{m-2r},
\quad 0\le r\le\lfloor m/2\rfloor.
\tag{CE20}
\]
The global ordering factor is common to all \(r\). Each doubly occupied dimer contributes \(\cosh k\) to \(W_m\); every other block contributes one. Thus \(J_m=(\log\cosh k)E_{S_m}R_2\).

The ratio of consecutive CE20 weights gives the exact identity
\[
E R_2
=c\,E\frac{(m-2R_2)(m-2R_2-1)}
                  {n-m+R_2+1}.
\]
Bounding the denominator below by \(n-m+1\) gives an upper bound. For a lower bound use the denominator at most \(n+1\) and
\[
(m-2r)(m-2r-1)
=m(m-1)-(4m-2)r+4r^2\ge m(m-1)-(4m-2)r.
\]
It follows that
\[
\boxed{
\frac{c\,m(m-1)}{n+1+c(4m-2)}
\le E_{S_m}R_2
\le\frac{c\,m(m-1)}{n-m+1}.}
\tag{CE21}
\]
Consequently for \(m\to\infty\), \(m=o(n)\),
\[
J_m\sim c(\log\cosh k)\frac{m^2}{n}.
\tag{CE22}
\]
If \(m=\lfloor n^\gamma\rfloor\), \(1/2<\gamma<1\), then \(J_m\to\infty\), and CE11 forces the conditional geometry KL to diverge. Yet **every** actual or accepted history of length \(m\) loses at most \(m/n\) of the initial source variance: one step can affect only one dimer and remove at most its variance \(v\). Thus its cumulative variance loss tends to zero pathwise.

For completeness, the independent disjoint probability has the exact coefficient expression
\[
\mu_m(\mathcal D_m)
=\frac{m!}{n^m}\operatorname{coeff}_{x^m}(1+x+a x^2)^n,\qquad
a=\frac{(1-s)^2}{4}<\frac12.
\tag{CE23}
\]
Indeed the one-component mass per chosen block is one, while its two distinct disjoint singleton components give the unordered product \(a\). Evaluating the positive polynomial at \(x=m/n\), and using Stirling's upper bound, gives
\[
\log\mu_m(\mathcal D_m)
\le O(\log m)-(\tfrac12-a)\frac{m^2}{n}
                   +O(m^3/n^2).
\]
For the above powers \(\gamma\), this tends to \(-\infty\). CE4–CE5 then give full-component TV tending to one, despite the vanishing pathwise fractional variance loss.

The Poissonized version is equally explicit:
\[
q(t)=e^{-t}(1+vz+bz^2)^n,\quad z=t/(nv),\qquad
\mathcal J_t
=n\frac{bz^2}{1+vz+bz^2}\log\cosh k.
\tag{CE24}
\]
For \(t\to\infty\), \(t=o(n)\),
\[
-\log q(t)\sim\frac{\delta t^2}{2},\qquad
\mathcal J_t\sim c(\log\cosh k)\frac{t^2}{n}.
\tag{CE25}
\]
Here \(1/2-c=d/2\) gives the first constant exactly. The scale \(\delta^{-1/2}\) in CE10 and CE18 therefore has a genuine finite-model calibration. These examples rule out extending its information control to the whole range \(m\delta\to0\) merely from small cumulative loss. They do not prove a sharp critical spatial horizon for the prescribed full lattice and Gaussian source.

## 6. A real uniform-critical graph obstruction to a source-free entropy upgrade

The next calibration concerns the other entropy: the bulk-versus-plane **count** density in HE/C. It replaces the abstract scalar example by genuine integer-current experiments, while keeping the geometric scope deliberately explicit.

We need only the following already proved original-state spatial input: there are finite planar square patches \(\Pi_R^0\) for which
\[
\frac{V_\infty(1_{\Pi_R^0})}{|\Pi_R^0|}\longrightarrow\infty
\quad\hbox{along an unbounded sequence.}
\tag{CE26}
\]
For instance, the inspected HE10 and HE13 give
\(V_\infty(1_{\Pi_R^0})\ge cR^{5/2}\), with \(|\Pi_R^0|\asymp R^2\), on their selected radii. Equivalently, the translation/Cauchy–Schwarz argument in own SO12–SO13 bounds the plane variance below by \(cR\chi_R\); divergence of \(\chi_R/R\) is enough. No new proof of the upstream selector is claimed here.

At each fixed \(R\), genuine finite free boxes exhaust the prescribed state, so one can choose a finite cube \(B_R\supset\Pi_R^0\) with
\[
V_{B_R}(1_{\Pi_R^0})\ge
\tfrac12V_\infty(1_{\Pi_R^0}).
\]
The outer cube can be much larger than the observed patch. No lower bound in the first finite cube of size \(R\) is assumed.

For each \(n\), take the disjoint induced union of such a cube \(B_n\) and \(n\) three-vertex paths
\[
a_i\;-\;z_i\;-\;b_i.
\]
All edges have the same coupling \(\beta_c\). Place each path in the normal direction to the common plane \(x_1=0\), with \(z_i\) on that plane and \(a_i,b_i\) reflected in it. The paths can be placed sufficiently far from one another and from the cube so that the full union is an induced cubic subgraph, with degree at most six.

Let
\[
u=\sum_i1_{\{a_i\}},\quad v=\sum_i1_{\{b_i\}},\quad
w=u+v,\quad
\Pi=\Pi_{R_n}^0\cup\{z_1,\ldots,z_n\},\quad p=1_\Pi.
\]
The cube carries no \(w\)-source. Its spins and currents are independent of every source path. With \(g=\tanh^2\beta_c\), exact tree/spin algebra gives
\[
C_{uv}=ng,\qquad V_w=2n(1+g),\qquad
\boxed{\delta_w=\frac{1+3g}{2(1+g)}\,\frac1n.}
\tag{CE27}
\]
The mixed source law \(Q_{uv}\) chooses a path uniformly; its sourced current is odd on both path edges. Its complete component is exactly that three-vertex path, so
\[
\boxed{|C\cap\Pi|=1\quad Q_{uv}\hbox{-almost surely}.}
\tag{CE28}
\]
In particular there is no zero-contact mass.

Let \(K=|\Pi|=|\Pi_{R_n}^0|+n\), and
\[
V_p=V_{B_n}(1_{\Pi_{R_n}^0})+n,\qquad a_n=K/V_p.
\tag{CE29}
\]
Use this one original rate throughout each finite experiment; it is not recomputed after deletion. By CE26, choose \(R_n\) and then its outer free cube so that \(a_n\le e^{-n}\).

For any finite ferromagnetic graph and any indicator source \(p=1_\Pi\), the finite plane-source estimate at this rate is
\[
E_{Q_p}e^{-ta_n|C\cap\Pi|}\le\frac1{1+t}.
\tag{CE30}
\]
Here the word plane is dispensable for the finite inequality. For clarity, use the rooted double-vacuum query process, with rate \(a_n\) at every surviving queried site. Its exact one-root loss is
\[
E_{\rm vac}\{V_A(p)-V_{A\setminus C_z}(p)\}
   =F_{p,A}(z)^2.
\]
The finite complete-record clearing identity gives the left side of CE30 as \(y(t)=E V_{A_t}(p)/V_p\). One can check this directly from PB7: for any component test \(g\), the one-query expectation of \(V_D E_{Q_D}g\) is \(V_AE_{Q_A}[\mathbf1_{\{z\notin C\}}g(C)]\). For \(g_t(C)=e^{-ta_n|C\cap\Pi|}\), its finite query generator therefore equals its \(t\)-derivative, with initial condition \(V_A\). Uniqueness of the finite-state semigroup equation proves the claimed Laplace identity. Cauchy–Schwarz over at most \(K\) queried sites yields
\[
-y'(t)=\frac{a_n}{V_p}E\sum_{z\in\Pi\cap A_t}F_{p,A_t}(z)^2
\ge\frac{a_nV_p}{K}y(t)^2=y(t)^2,\qquad y(0)=1.
\]
Solving this scalar differential inequality proves CE30. This is the inherited finite Riccati argument, reconstructed with the original normalizer; no current support FKG or translation property of the punctured graph is used.

Write \(q_k=Q_p(|C\cap\Pi|=k)\). Taking \(t=1/a_n\) in CE30 gives
\[
q_1e^{-1}\le E_{Q_p}e^{-|C\cap\Pi|}
\le\frac{a_n}{1+a_n},\qquad
q_1\le ea_n.
\]
Also \(q_1>0\), since the path plane-source sectors have total mass \(n/V_p>0\) and always exactly one queried contact. Thus the actual count density and entropy are
\[
\ell_{\rm count}(k)=\frac{\mathbf1_{\{k=1\}}}{q_1},
\qquad
\boxed{H_{\rm count}=\log(1/q_1)\ge n-1.}
\tag{CE31}
\]
Meanwhile \(\log(1/\delta_w)=\log n+O(1)\). At the HE power
\(T_n=\delta_w^{-1/336}\), the same actual bulk current law has
\[
\boxed{
E_{Q_{uv}}e^{-T_na_n|C\cap\Pi|}
=e^{-T_na_n}\longrightarrow1,}
\tag{CE32}
\]
whereas the plane law's Laplace transform tends to zero by CE30.

All GI finite identities and CE3–CE18 remain valid for the same \(H_n,w\); for example the accepted \(w\)-endpoint KL tends to zero for every \(m_n=o(\sqrt n)\). The one-component count entropy can nevertheless grow faster than \(\log(1/\delta_w)\). Both statements use true finite current measures with full exterior weights.

**Scope.** This is a family of finite induced subgraphs with holes and disconnected components, a large zero-source observation block, and \(n\)-dependent microscopic source locations. The observation set is a planar patch together with separate path midpoints. It is not the prescribed full translation-invariant critical lattice, not a fixed macroscopic smooth-source family, and not the complete positive Gaussian source. The calibration refutes an implication based only on uniform critical coupling, finite current/clearing identities, small source deficit and the plane-source Laplace bound. It does not refute the geometry-specific entropy conjecture of HE/C. The deliberately unmatched source and observation scales identify exactly which extra geometric information is missing.

## 7. Limits, verification and the next usable input

For the prescribed complete Gaussian \(w_N(x)=e^{-|x|^2/(2N^2)}\), the finite identities CE3–CE18 can be used in every free outer box with this source restricted to it. Fix real \(N\), a finite \(m\) or finite \(t\), then exhaust the boxes. The spin-defined \(V_{N,H},\delta_{N,H}\) and original endpoint law converge. When \(1-\binom m2\delta_N>0\), the finite endpoint information bound has the unambiguous consequence
\[
\limsup_{H\uparrow\mathbb Z^3}
D(s_{m,N,H}\Vert p_{N,H}^{\otimes m})
\le-\log\!\left(1-\binom m2\delta_N\right).
\tag{CE33}
\]
The same statement for the conditioned ghost endpoint/count law uses
\(-\log(1-\delta_Nt^2/2)\) whenever \(\delta_Nt^2/2<1\). These are inequalities between finite-law entropies with their own convergent original normalizers, not an assertion that the whole accepted support law or its entropy has a unique infinite-volume limit. A separately chosen finite growing horizon at each \(N\) is allowed only after its outer exhaustion. No infinite partition quotient \(W_m\) is defined.

The [new exact checker](../check/component_entropy_transfer.py) and its [result](../check/component-entropy-transfer-result.json) check finite full marked laws, cemetery histories, all three RN factorizations in CE3/CE9/CE11, endpoint domination and exact full TV on several small graphs through three steps. Rational edge activities sum every current multiplicity analytically. The checker verifies logarithmic identities through their exact positive density factorizations; it does not use floating-point logarithms as proof. Separate coefficient calculations check the dimer polynomial and CE20–CE24. It neither computes \(\beta_c\) nor simulates the growing critical cube construction.

The two useful unresolved inputs are now separate and measurable:

1. Under the **actual normalized accepted \(w\)-history**, bound \(J_m=E\log W_m\) at a useful original moving spatial scale. Endpoint information does not pay this conditional geometric cost.
2. Under the **different bulk and plane source laws**, control the contact-count likelihood at the established clearing horizon, using the prescribed common source/observation geometry. The finite critical counterexample in §6 shows why this needs more than the listed general identities.

The dimer example also prevents replacing the required interaction estimate by small cumulative variance loss. The arbitrary-history and ghost information formulas expose the costs; neither proves that they are small or that an original normalized connected four-point amplitude stays positive. Fixed-power normalization, full all-real-mesh convergence, non-Gaussianity and special conformal covariance remain open.
