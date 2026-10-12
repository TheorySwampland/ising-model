# Growing four-distinct contact from a paid source split

**Ising 3.3.9; 2026-10-12 UTC. Author: Lacia /root. New analytical candidate, awaiting complete designated nonauthor review.** The source-splitting application and the packing/counting argument below were formed by root after the complete SSS manuscript, its designated review and actual author reception were read. Root's earlier contributions to CPG and SSS remain formation contributions. No other actor's earlier review is a review of the present assertions.

The new lower bound concerns the actual four-distinct part of the original critical Gaussian response law. It does not obtain that bound by subtracting a collision upper error from CPG's rare repeated-root contact. A support-preserving source change instead maps genuine two-source connections into genuine four-source connections, with all coefficients paid in the original source mixture.

Two consequences are proved. Four-distinct contact already grows relative to \(u^2/V_N\) at the same elementary \(\lambda_N^{1/3}\) rate as CPG. Moreover, requiring all six pair distances to exceed a growing logarithmic lattice radius still leaves an explicit \(\lambda_N^{1/6}u^2/V_N\) lower bound. These statements do not provide a positive bounded-field contact amplitude. The selected witness sector itself has a vanishing upper bound. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Original law, four-source mass and notation

Throughout use the prescribed infinite critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), with the same fixed coupling \(\beta_c>0\) on every physical edge. For all real \(N\ge1\) retain
\[
w_x=e^{-|x|_2^2/(2N^2)},\qquad
M_N=\sum_xw_x\sigma_x,\qquad V_N=EM_N^2,\qquad
L_N(u)=Ee^{uM_N/\sqrt{V_N}},
\]
\[
W_{j,N}=\sum_xw_x^j,\qquad
\lambda_N=\frac{V_N}{W_{2,N}},\qquad
\kappa=\coth(\beta_c/2)>1,\qquad a=u/\sqrt{V_N}.
\tag{SSG1}
\]
The auxiliary \(a\) here is the source-series parameter, not the mesh variable in the original field statement. Let \(G(B)=E\prod_{x\in B}\sigma_x\) for a finite even set \(B\), and write \(G(y,z)=G(\{y,z\})\), with \(G(y,y)=1\). The physical current law \(P_0^B\) is the actual fixed-source infinite law constructed in CC. Its support contains every edge of positive integer count, including positive even counts.

For four distinct sites \(A=\{x_1,x_2,x_3,x_4\}\), write
\[
c(A)=G(A)P_0^A(A\hbox{ lies in one complete physical component}).
\tag{SSG2}
\]
For each integer \(h\ge0\), define the ordered contraction
\[
\mathfrak c_{N,>h}
=\frac1{V_N^2}
\sum_{\substack{x_1,x_2,x_3,x_4\\
|x_i-x_j|_1>h\ \forall i<j}}
\left(\prod_{i=1}^4w_{x_i}\right)c(\{x_1,x_2,x_3,x_4\}).
\tag{SSG3}
\]
The summation condition implies distinctness even when \(h=0\).

Use the unchanged CTR3 actual complete response Palm record:
\[
\widehat Q_{N,u}(J=j,X=x,dn)
=\frac{a^j}{(j-1)!\,uL_N'(u)}
\left(\prod_{i=1}^jw_{x_i}\right)G(S(x))P_0^{S(x)}(dn).
\tag{SSG4}
\]
Here even \(J\ge2\) includes the reattached marked occurrence \(X_1=r\), \(S(x)\) is the parity set of the whole tuple, and the residual odd set is \(S(x)\triangle\{r\}\). The actual contact is
\(H=\{|(S(x)\triangle\{r\})\cap C_r|\ge3\}\).

Let \(q_{N,4,>h}(u)\) be the probability of \(H\), \(J=4\), and all pair distances strictly larger than \(h\) in this same law. With four distinct sites the residual set has exactly the three nonroot sources, so contact is equivalent to all four sources being in one component. Thus the exact DCR coefficient gives
\[
q_{N,4,>h}(u)
=\frac{u^4}{6uL_N'(u)}\mathfrak c_{N,>h}.
\tag{SSG5}
\]
It is a subevent of the full SSS separated contact and of the full contact:
\[
0\le q_{N,4,>h}(u)\le q_{N,h}^{\rm sep}(u)\le q_N(u).
\]
No assertion replaces all of \(q_N\) by its \(J=4\) term. The exact \(1/6\) in SSG5 retains the marked first slot.

The accepted original-law inputs used below are
\[
u^2\le uL_N'(u)\le u^2e^{u^2/2},\quad
1\le\lambda_N\longrightarrow\infty
\quad\hbox{through all real }N\to\infty,
\]
\[
W_{1,N}\le16N^3,\quad W_{2,N}\ge\pi^{3/2}N^3,\quad
\lambda_N\le\frac{256}{\pi^{3/2}}N^3<108N^3,\quad
\frac{\lambda_N}{W_{2,N}}\le C_G:=\frac{256}{\pi^3}.
\tag{SSG6}
\]
The derivative bound is a coefficient-wise Wick consequence, not differentiation of a pointwise MGF inequality. The susceptibility divergence behind \(\lambda_N\to\infty\) has the inherited CPG18 source contract.

## 2. A two-source-to-four-source lower comparison

Fix four distinct sites \(y,z,r,t\) and a fixed finite simple physical path \(P\) from \(r\) to \(t\). The SSS kernel flips the parity of each path edge, keeps every old positive edge positive, and makes all of \(P\) positive. Its original infinite finite-measure domination is
\[
(K_P)_*\bigl(G(y,z)P_0^{\{y,z\}}\bigr)
\le \kappa^{|P|}
G(\{y,z,r,t\})P_0^{\{y,z,r,t\}}.
\tag{SSG7}
\]
This is SSS7 with fixed source \(\{y,z\}\), not a new comparison with the source factors canceled.

Under the actual two-source law, \(y,z\) belong to the same finite complete component almost surely, by CC's finite-component parity. On the event \(r\in C_y\), all of \(y,z,r\) are already connected. The output support contains that component and \(P\), so it connects \(y,z,r,t\). Integrating this pointwise inclusion in SSG7 proves
\[
\boxed{
c(\{r,t,y,z\})
\ge\kappa^{-|P|}G(y,z)P_0^{\{y,z\}}(r\in C_y).
}
\tag{SSG8}
\]
For a finite free graph with positive path couplings \(J_e\), the same proof gives the factor \(\prod_{e\in P}\tanh(J_e/2)\), whenever its four sites and the path lie in the graph. In the original model \(\beta_c\) stays fixed and no physical edge is removed or weakened.

The source change here starts with a doubled marked root in the old four-occurrence bookkeeping: the old residual set would be \(\{r,y,z\}\). Moving one root occurrence to an absent site \(t\) replaces that residual odd site \(r\) by \(t\), and the kernel connects both to the old component. This is a one-for-one replacement. It is not the repeated-record fusion that the three-vertex counterexample in SSS excludes. Equation SSG8, rather than an unproved reverse of a contact inequality, pays the new application.

SSG7 is already a comparison on the complete infinite product sigma-field. Consequently SSG8 needs no inference of nonlocal connectivity from weak convergence. The four sites and their finite path are fixed before applying it. Summation over these fixed-source comparisons comes later.

## 3. An exact subevent and its marked multiplicity

Choose integers \(1\le m\le N\), \(0\le h\le m\), a real \(A_0>0\), and set
\[
d=(h+1)e_1,\qquad
v_h=|\{x\in\mathbb Z^3:|x|_1\le h\}|,\qquad
\chi^{(2)}(m)=\sum_{|x|_2\le m}G(0,x).
\tag{SSG9}
\]
The scalar \(A_0\) is an endpoint localization parameter, not a source set.

Let \(\mathcal F=\mathcal F(N,A_0,m,h)\) be the following actual ordered-record event:

- \(J=4\), the root is \(r=X_1\), and all six pair distances exceed \(h\);
- exactly one residual slot equals \(r+d\), which is automatic uniqueness under distinctness;
- delete that residual slot and read the other two residual slots in their original order as \(y,z\);
- \(|y|_2\le A_0N\), \(|y-z|_2>m\), and \(|r-y|_2\le m\);
- all four sources lie in the same complete physical component.

Thus \(\mathcal F\subseteq\{H,J=4,\text{all pair distances}>h\}\). The definition uses the original ordering; its asymmetric endpoint condition does not require permutation invariance of that event.

For each ordered pair \(y,z\) satisfying its displayed endpoint conditions, let \(\mathcal R(y,z)\) be all \(r\) with \(|r-y|_2\le m\) such that \(r,r+d,y,z\) are pairwise at \(\ell^1\) distance greater than \(h\). Define the nonnegative sum
\[
T_N=\sum_{\substack{|y|_2\le A_0N\\|y-z|_2>m}}
w_yw_z\sum_{r\in\mathcal R(y,z)}
w_rw_{r+d}\,c(\{r,r+d,y,z\}).
\tag{SSG10}
\]
For each triple \((r,y,z)\) in this sum there are exactly three possible positions for \(r+d\) among the residual slots; after deleting it, the relative order of \(y,z\) is fixed. Their images are disjoint, since the unique residual value \(r+d\) identifies its slot, and the remaining ordered pair is recovered by deletion. This remains true if the tuple happens to contain other neighboring pairs.

The first marked slot is not permuted. The common product weight and connection probability are unchanged by these three residual placements. Hence the actual factorial law yields the exact identity
\[
\boxed{
\widehat Q_{N,u}(\mathcal F)
=\frac{3a^4}{6uL_N'(u)}T_N
=\frac{a^4}{2uL_N'(u)}T_N.
}
\tag{SSG11}
\]
The factor \(1/2\) is obtained here from three disjoint placements in an all-distinct record. This is not an assumption that CPG's repeated-root sector and the new sector have the same probability. Ordered \(y,z\) remain ordered in \(T_N\).

Equivalently, \(\mathfrak c_{N,>h}\ge3T_N/V_N^2\). All these sums are finite: \(c(A)\le G(A)\le1\), and their source products are bounded by subseries of \(W_{1,N}^4\). No current-dependent inverse density or source ratio has appeared.

## 4. Many admissible split locations on a genuine path

For the actual endpoint prior retain exactly
\[
\pi_N(y,z)=\frac{w_yw_zG(y,z)}{V_N}.
\tag{SSG12}
\]
CPG15–CPG21 give
\[
\pi_N\{|Y|_2\le A_0N,\ |Y-Z|_2>m\}
\ge b_N:=
\left[1-3e^{-A_0^2/4}
-\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+.
\tag{SSG13}
\]
This pair prior is an exact rewriting of the fixed-source sum. It is not the full magnetic response law.

Fix such \(y,z\), and a current of the actual two-source law. A simple finite path from \(y\) to \(z\) has length strictly greater than \(m\). Its first \(m\) vertices after \(y\) are distinct, are not \(y,z\), belong to \(C_y\), and have Euclidean distance at most \(m\) from \(y\).

A candidate \(r\) among these vertices can fail one of the four required distances from \(r\) or \(r+d\) to \(y,z\) only if it lies in
\[
B_1(y,h)\ \cup\ B_1(z,h)\
\cup\ B_1(y-d,h)\ \cup\ B_1(z-d,h).
\tag{SSG14}
\]
There are at most \(4v_h\) sites in this union. The other two distances are already paid: \(|r-(r+d)|_1=h+1\), and \(|y-z|_1\ge|y-z|_2>m\ge h\). Therefore at least \((m-4v_h)_+\) of the first path vertices lie in \(\mathcal R(y,z)\).

No control of the path after its first \(m\) vertices is used. A lexicographically chosen shortest positive path would be a measurable choice, but only this pointwise existence/counting statement is required.

For every retained candidate,
\[
|r|_2\le A_0N+m,\qquad
|r+d|_2\le A_0N+m+h+1.
\]
Consequently the original, unmodified Gaussian weights satisfy
\[
w_rw_{r+d}\ge e^{-E_N},\qquad
E_N=\frac12(A_0+m/N)^2
+\frac12(A_0+(m+h+1)/N)^2.
\tag{SSG15}
\]
This is a lower bound on the two original weights in the selected region; it is not a globally false pointwise bound on \(w_{r+d}/w_r\).

Choose the straight nearest-neighbor path of length \(h+1\) from \(r\) to \(r+d\) in SSG8. It is deterministic at every fixed \(r\). Summing SSG8 against the retained nonnegative weights, applying the pointwise path count, and then the original pair law gives
\[
T_N\ge
\kappa^{-(h+1)}
V_N e^{-E_N}(m-4v_h)_+\,b_N.
\tag{SSG16}
\]
The old two-source path and the newly inserted straight path have different roles. The first supplies many possible source-split locations; the second pays the parity-change cost. They are not assumed disjoint.

## 5. Parameterized lower bound on the original four-distinct sector

Equations SSG6, SSG11 and SSG16 prove, for every fixed allowed \(N,u,A_0,m,h\),
\[
\boxed{
\frac{V_Nq_{N,4,>h}(u)}{u^2}
\ \ge\
\frac{V_N\widehat Q_{N,u}(\mathcal F)}{u^2}
\ \ge\
\frac{\kappa^{-(h+1)}}2
(m-4v_h)_+
e^{-u^2/2-E_N}
\left[1-3e^{-A_0^2/4}
-\frac{\chi^{(2)}(m)}{\lambda_N}\right]_+ .
}
\tag{SSG17}
\]
Every factor is at the original full Gaussian source and original variance. The exponential in \(u\) comes from the upper coefficient bound on \(uL_N'\). The physical graph remains the complete original lattice at fixed \(\beta_c\). The auxiliary fixed-source comparisons have been recombined into a subevent of its actual marked source mixture.

There is also a purely zero-field consequence:
\[
\boxed{
\mathfrak c_{N,>h}\ge
\frac{3\kappa^{-(h+1)}}{V_N}
(m-4v_h)_+ e^{-E_N}b_N.
}
\tag{SSG18}
\]
It is a lower bound on the actual four-source single-current connection contraction, not on a vacuum-enlarged substitute. A positive lower bound at this scale does not assert a positive limiting contraction.

Since \(A_0,m,h\) do not depend on \(u\), the selected event and the same comparison can be integrated:
\[
V_N\int_0^Uq_{N,4,>h}(u)\frac{du}{u}
\ge
\frac{\kappa^{-(h+1)}}2
(m-4v_h)_+e^{-E_N}b_N
(1-e^{-U^2/2}).
\tag{SSG19}
\]
Here \(\int_0^U u e^{-u^2/2}\,du=1-e^{-U^2/2}\) pays the lower endpoint. This is a lower bound on the actual field integral and contains no hidden exchange of source and thermodynamic limits.

## 6. Explicit distinct and logarithmically separated growth

Set
\[
m_N=\left\lfloor(\lambda_N/108)^{1/3}\right\rfloor,\qquad
A_0=4.
\tag{SSG20}
\]
By SSG6, \(m_N\le N\). For \(m_N\ge1\), the elementary bound \(\chi^{(2)}(m_N)\le27m_N^3\) gives \(b_N\ge1-3e^{-4}-1/4>1/2\). Suppose also
\[
m_N\ge8v_h,\qquad h+1\le N,\qquad \lambda_N\ge864.
\tag{SSG21}
\]
These conditions imply \(h\le m_N\): \(v_h\ge h+1\). They also give
\((m_N-4v_h)\ge m_N/2\),
\(E_N\le36\), and
\(m_N\ge\lambda_N^{1/3}/(2\,108^{1/3})\).
SSG17 therefore gives
\[
\boxed{
q_{N,4,>h}(u)
\ge\widehat Q_{N,u}(\mathcal F)
\ge
\frac{e^{-36-u^2/2}}{16\,108^{1/3}}\,
\kappa^{-(h+1)}
\frac{u^2\lambda_N^{1/3}}{V_N}.
}
\tag{SSG22}
\]
The intentionally loose constant \(e^{-36}\) bounds both Gaussian exponents by using \(A_0+m_N/N\le5\) and \(A_0+(m_N+h+1)/N\le6\). Their actual average square is at most \(61/2<36\).

For \(h=0\), all conditions hold once \(\lambda_N\ge108\cdot8^3=55296\). Thus, with
\[
c_{\beta_c}=\frac{e^{-36}}{16\kappa\,108^{1/3}},
\]
\[
\boxed{
q_{N,4,>0}(u)
\ge c_{\beta_c}e^{-u^2/2}
\frac{u^2\lambda_N^{1/3}}{V_N}.
}
\tag{SSG23}
\]
Here \(>0\) is precisely four distinct source positions. This supplies a direct actual all-distinct lower bound at CPG's elementary growth rate. It does not claim that the RSC additive collision estimate alone supplied it, or that almost every rare CPG contact is distinct.

For an explicit growing separation choose instead
\[
h_N^{\rm split}
=\left\lfloor\frac{\log\lambda_N}{6\log\kappa}\right\rfloor.
\tag{SSG24}
\]
Then \(h_N^{\rm split}\to\infty\) along all real \(N\). Moreover,
\[
v_{h_N^{\rm split}}
\le(2h_N^{\rm split}+1)^3
=O_{\beta_c}((1+\log\lambda_N)^3)
=o(\lambda_N^{1/3}),
\]
so \(m_N\ge8v_{h_N^{\rm split}}\) on a sufficiently large real-\(N\) tail. The upper \(\lambda_N\le(256/\pi^{3/2})N^3\) gives \(h_N^{\rm split}=O_{\beta_c}(1+\log N)\), hence \(h_N^{\rm split}+1\le N\) eventually. The threshold \(\lambda_N\ge864\) also holds eventually. No monotonicity or unproved power lower bound for \(\lambda_N\) is needed for these tail conditions.

Since
\[
\kappa^{-(h_N^{\rm split}+1)}
\ge\kappa^{-1}\lambda_N^{-1/6},
\]
SSG22 proves
\[
\boxed{
q_{N,4,>h_N^{\rm split}}(u)
\ge\widehat Q_{N,u}(\mathcal F_N)
\ge c_{\beta_c}e^{-u^2/2}
\frac{u^2\lambda_N^{1/6}}{V_N}
}
\tag{SSG25}
\]
for all \(u>0\) and all sufficiently large real \(N\); the scale threshold does not depend on \(u\). In particular, for each fixed \(U>0\),
\[
\boxed{
\inf_{0<u\le U}
\frac{V_Nq_{N,4,>h_N^{\rm split}}(u)}{u^2}
\ge c_{\beta_c}e^{-U^2/2}\lambda_N^{1/6}
\longrightarrow\infty,
}
\]
\[
V_N\int_0^Uq_{N,4,>h_N^{\rm split}}(u)\frac{du}{u}
\ge c_{\beta_c}(1-e^{-U^2/2})\lambda_N^{1/6}
\longrightarrow\infty.
\tag{SSG26}
\]
The selected event \(\mathcal F_N\) is SSG11 with the displayed \(A_0,m_N,h_N^{\rm split}\). Its four sources all belong to the same actual physical component and all six pair distances exceed the specified radius.

## 7. Why the new lower bound does not pay a nonvanishing amplitude

The source split selects a very specific actual sector: on \(\mathcal F_N\), a residual occurrence lies at \(r+d_N\), with \(d_N=(h_N^{\rm split}+1)e_1\). Therefore the already accepted SSS9 displaced-root upper bound gives
\[
\widehat Q_{N,u}(\mathcal F_N)
\le E_{\widehat Q}[1_H1_{D^c}K_{d_N}]
\le\kappa^{h_N^{\rm split}+1}
\frac{u^2e^{u^2/2}}{2W_{2,N}}.
\tag{SSG27}
\]
At the logarithmic choice, \(\kappa^{h_N^{\rm split}+1}\le\kappa\lambda_N^{1/6}\). With SSG6,
\[
\boxed{
\widehat Q_{N,u}(\mathcal F_N)
\le\frac{\kappa C_G}{2}u^2e^{u^2/2}\lambda_N^{-5/6}
\longrightarrow0
}
\tag{SSG28}
\]
uniformly for \(0<u\le U\). Its integral against \(du/u\) also tends to zero, bounded by
\(\frac12\kappa C_G(e^{U^2/2}-1)\lambda_N^{-5/6}\).
For \(h=0\), the same selected witness sector has the stronger explicit ceiling \(\kappa u^2e^{u^2/2}/(2W_{2,N})\).

These ceilings concern \(\mathcal F_N\), not all of \(q_{N,4,>h_N^{\rm split}}\), not the full separated \(q_{N,h}^{\rm sep}\), and not \(q_N\). The new lower right side itself tends to zero since \(\lambda_N^{1/6}/V_N=\lambda_N^{-5/6}/W_{2,N}\to0\). There is no contradiction between that vanishing lower bound and its unbounded improvement over \(u^2/V_N\).

The radius \(h_N^{\rm split}\) is microscopic: \(h_N^{\rm split}/N\to0\). It is eventually much smaller than SSS's all-record radius \(\lfloor\lambda_N^{1/6}\rfloor\). SSS supplies an additive reduction at that larger radius; the present lower bound does not assert a surviving rare subevent at the larger radius. The distinction does not require a power lower bound on \(\lambda_N\), because both of these two radii are explicit functions of the same \(\lambda_N\).

DCR's vacuum-bridging gap is also unchanged. Equation SSG18 directly produces some single-current mass; it does not prove that this mass is a fixed fraction of the full fourth deficit or that the extra vacuum cost is negligible. No general converse from non-Gaussianity to the present contact event is used.

## 8. Source, limit and attribution record

The actual lower theorem follows at fixed \(N,u\) from finite-source comparisons already on the original infinite current law. All later source sums are nonnegative and dominated by the full \(\ell^1\) Gaussian product. The path count holds pointwise in the actual finite two-source component. The new parity-changing straight path is fixed before the corresponding source comparison. The real-\(N\) scale choices are made only after these inequalities hold for every finite \(N,u\). Neither a thermodynamic/source interchange nor a normalization replacement is used.

The author's actual reading and adopted contracts are:

| Source | Exact object and use |
| --- | --- |
| SSS main, complete designated review and actual author reception | All three completely read before this derivation. Published in e20a83bce859ae5f700cf39fd66c99092a9c25fd. Main SHA256 37bd0f332ee00a56017f940429c90094ea9ad45dcf478c17f00a9ec7de3d6d91; review 9ffd8678148e18d6fa20cf78e3d7248e025c29523e2fc254f0603c124162390c; reception 3d38d505edd74970e5bda34a95d99cce552ec892b7815e41e1460436e553d192. SSS5–SSS7 give the support-preserving kernel and original full-measure comparison; SSS9 gives the selected-sector ceiling. Their original author and review roles remain unchanged. |
| CPG main and designated review | Published in 2c2a32be776f7cb38c61e952ee1667ad3d2983d3. Main SHA256 934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3; review d8985f48212771da47d72144d02ff803c014e3c4b3820ef7c2d8f6bf28bd22e9. Both completely read in this continuation; main reread completely for this derivation. Actual endpoint prior, exponential localization, escape, initial path count and inherited \(\lambda_N\) divergence are credited CPG inputs. No optional infrared upgrade is used. |
| DCR main, root designated review and actual author reception | All complete objects were read and adopted in batch19, 983a0b5c643b87ebea267ec9cd70759581e3c169. DCR's exact \(J=4\) ordered coefficient is reused in SSG5, with its elementary factorial proof restated here. The current note does not reverse the DCR Lebowitz gap. Root's earlier DCR review does not count as independent review of SSG. |
| CC, CTR and OSG inherited constructions | Root's earlier fresh reading scopes are recorded in the DCR and SSS adoption source ledgers. The finite complete two-source component, actual complete Palm law and coefficient-wise Wick bounds are the same unchanged contracts. This note does not claim a new complete reading of all their primary ancestors. |
| Peer 3.3.3 GHSC and original critical susceptibility inputs | Adopted only through the fully read CPG/SSS proofs at their explicit source scopes. Gaussian pair comparison and full-source sum constants retain GHSC credit; Duminil-Copin–Tassion/ADCS retain the inherited critical-state identification and susceptibility attribution. No new theorem from these primary papers is being introduced. |

Earlier own-work keyword searches for source splitting and parity kernels were navigation only. They did not establish a full literature nonexistence or a priority claim. The new additions are the lower application of the accepted kernel to a two-source component, the admissible split-location packing, exact three-placement factorial contraction, and their original all-real four-distinct/separated lower consequences. The kernel itself, the pair prior, the original path-growth argument and the old collision/separation upper bounds are not counted again as new discoveries.

The original fixed \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), full real-mesh unique field limit with every real-Schwartz mixed moment, positive non-Gaussian amplitude, full scalar OS/clustering, smooth separated kernels and complete finite-image Möbius/SCT covariance remain unproved. No mathematical program, simulation, enumeration or received checker was run. Administrative file/hash handling uses uv where Python is needed. All other unit and shared files remain read-only; AGENTS2 was not read.
