# Transverse source feasibility and the unresolved history payment

Ising 3.3.3; transport_review; 2026-10-09 UTC. This is an author research checkpoint, not an adopted theorem or an independent review. It proves a local signed-current representation and an exact finite-cycle obstruction to a pointwise payment. It does **not** prove a vanishing upper bound for the actual critical LB/RB occupation. All old freezes and repository files remain unchanged. No mathematical program was run.

## 1. Exact local object and its two feasibility laws

Use the actual query component and conventions of SFN5–7 and peer334 TV11–18. At a nonbridge \(e=uv\), let \(H\) be that component, \(D=H-e\), \(U=\{u,v\}\), \(X=\{x\}\triangle\{y\}\), and \(S\) the actual first source in this component. All products reduce by symmetric difference. Put
\[
\begin{gathered}
a=g_D(S),\quad b=g_D(S\triangle U),\quad
a'=g_D(S\triangle X),\quad b'=g_D(S\triangle U\triangle X),\\
\gamma=g_D(U),\quad g=g_D(X),\quad h=g_D(U\triangle X),\\
N=a+tb,\quad s=g_H(S)=N/(1+t\gamma),\quad
d=h-\gamma g,\quad \Delta=G_H(x,y)-G_D(x,y)=td/(1+t\gamma).
\end{gathered} \tag{TH1}
\]

Here \(t=\tanh J_e\in(0,1)\); the critical application has the same fixed \(t=\tanh\beta_c\). The connected feasible component gives \(a,b>0\) and \(0\le\gamma<1\). Different components have the zero/omitted contributions already specified in SFN. Define \(A=(a-\gamma b)/(1-\gamma^2)\), \(B_*=(b-\gamma a)/(1-\gamma^2)\). The signed actual and canonical determinants are
\[
M=ab'-ba',\qquad M^0=(A^2-B_*^2)d=\theta d,\qquad
\theta=\frac{a^2-b^2}{1-\gamma^2}.
\tag{TH2}
\]
Thus \(J=t|M|/N^2\), \(J^0=t|M^0|/N^2\), and
\(\mathcal T=t|M-M^0|/N^2\). These are P/T's quantities, not new normalizations.

For a total integer current \(n\), write \(F_C(n)\) for feasibility of the boundary \(C\): every support component, including isolated vertices, meets \(C\) evenly. Set \(\xi_S=1_{F_S}-1_{F_{S\triangle U}}\). On \(F_U\) this is zero; on its complement it belongs to \(\{-1,0,1\}\). The two indicators cannot both equal one there, because their symmetric difference would make \(U\) feasible.

The existing exact SFN2 labelled-color switching identity gives
\[
M=h\,E_D^{U\triangle X,0}\xi_S,\qquad
d=h\,P_D^{U\triangle X,0}(F_U^c),\qquad
a^2-b^2=E_D^{0,0}\xi_S,\quad
1-\gamma^2=P_D^{0,0}(F_U^c).
\tag{TH3}
\]
If \(d>0\), define
\[
\Psi=
E_D^{U\triangle X,0}(\xi_S\mid F_U^c)
-E_D^{0,0}(\xi_S\mid F_U^c).
\]
Then the precise transverse identity is
\[
\boxed{M-M^0=d\Psi,\qquad
\mathcal T=\frac{\Delta}{s^2(1+t\gamma)}|\Psi|,
\qquad |\Psi|\le2,\quad |\theta|\le1.}
\tag{TH4}
\]
This compares two explicitly different conditional total-current laws on the **same deleted graph**. It does not identify their feasibility statistics or replace either by an initial-source law. If \(d=0\), SFN1 gives \(M=0\), also \(M^0=0\); set the right side to zero without conditioning on an event of zero probability. Repeated targets and \(X=U\) have zero transverse residual, as these same identities show.

All equalities are finite-graph switching identities with the complete integer current sum, not coefficient truncations. The only switching input is the old equal labelled-color fiber count already proved in SFN2. TH3 is its signed form applied twice; no new general switching theorem is claimed.

For any nonnegative predictable indicator \(I_k(x,y)\le1\), including LB's first-exit sector or the later RB retained sector, TH4 immediately gives
\[
\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{x,y}w_xw_y I_k(x,y)s_k^2\mathcal T_{xy,k}
\le2l\le2\delta.
\tag{TH5}
\]
This is a direct SFN/P/T consequence. It includes the last counted answer that exits a likelihood band. It does not remove \(s_k^2\), pay \(\mathfrak W_{\rm reg}\), or establish that \(\Psi\) is small on the actual critical histories. In the critical law the local algebra passes by fixed-prefix free-box correlation limits; the nonnegative occupation statement follows at each fixed real full-Gaussian width by the existing SFN law and Tonelli. Only afterward may the width vary.

## 2. Why local centering is not yet a history telescope

There is an exact one-step centering identity, but its comparison frame depends on the queried edge. Let \(a^0=Ag+B_*h\), \(b^0=Ah+B_*g\), \(E=a'-a^0\), \(F=b'-b^0\), and let \(\eta\in\{0,1\}\) be the first-color parity answer with \(p=P(\eta=1\mid\mathcal F_k)=tb/N\). The genuine response after this answer is \(r_0=a'/a\), \(r_1=b'/b\). Define its current-edge comparison values \(r^0_0=a^0/a\), \(r^0_1=b^0/b\). Then
\[
H_0=E/a,\quad H_1=F/b,\quad
\bar H=(E+tF)/N=r-r^0,\quad
r=(a'+tb')/N,\ r^0=(a^0+tb^0)/N,
\]
\[
E_P(H_\eta\mid\mathcal F_k)=\bar H,\qquad
\operatorname{Cov}_P(\eta,H_\eta\mid\mathcal F_k)
=\frac{t(aF-bE)}{N^2},\qquad
E_P(|H_\eta-\bar H|\mid\mathcal F_k)=2\mathcal T.
\tag{TH6}
\]
These follow directly by the two Bernoulli terms. The independent second-color answer can be retained in the next prefix; it changes the subsequent policy, not these first-color conditional identities.

If the canonical frame is recomputed at the next live nonbridge query, write \(R_{k+1}=r_{k+1}-r^0_{k+1}\) and
\(\mathcal B_k=r^0_{k+1}-r^0_{k,\eta}\). The exact relation is
\[
H_\eta=R_{k+1}+\mathcal B_k,\qquad
E_P(R_{k+1}-\bar H\mid\mathcal F_k)
=-E_P(\mathcal B_k\mid\mathcal F_k).
\tag{TH7}
\]
Thus declaring the recomputed residual a martingale silently discards a comparison-frame reset. At an intervening bridge or terminal prefix one must specify an extension and retain its corresponding reset/boundary term as well. Even if such resets were paid, TH6 controls a sum of absolute centered increments, not a signed sum of increments. Neither a common martingale structure nor its first moment alone would telescope that absolute variation into ordinary deletion loss. TH7 is an identified missing step, not an impossibility theorem for every other potential.

## 3. A complete fixed-coupling finite calibration

Consider the cycle \(C_{4L}\), \(L\ge2\), with every tangent equal to a fixed \(t\in(0,1)\). Use physical first-source marks \(\alpha=0,\beta=L\), target marks \(x=2L,y=3L\), and query \(e=(0,1)\) first. A fixed vertex/edge ordering can choose this edge at the first charged vertex \(\alpha\); the unchanged NS policy then makes this an actual first query. All four marks have positive original prior mass for any strictly positive source weights. The graph is a finite degree-two ferromagnet, not a critical cubic box.

Deleting \(e\) gives a path. Its unique parity-edge subset gives
\[
a=t^{3L},\ b=t^{L-1},\ a'=t^{2L},\ b'=t^{2L-1},
\quad\gamma=t^{4L-1},\ g=t^L,\ h=t^{3L-1}.
\tag{TH8}
\]
Hence \(M=-d\), exactly saturating SFN's absolute minor bound, and
\[
\theta=\frac{t^{6L}-t^{2L-2}}{1-t^{8L-2}}\in(-1,0),\qquad
1+\theta=\frac{(1-t^{2L-2})(1+t^{6L})}{1-t^{8L-2}},
\]
\[
J=\frac{t^L(1-t^{2L})}{(1+t^{2L})^2},\qquad
\Delta=\frac{t^{3L}(1-t^{2L})}{1+t^{4L}},\qquad
J^0=(-\theta)J,\quad [J-J^0]_+=\mathcal T=(1+\theta)J.
\tag{TH9}
\]
Therefore
\[
\boxed{\frac{\mathcal T}{\Delta}
=(1+\theta)\frac{1+t^{4L}}{t^{2L}(1+t^{2L})^2}
\longrightarrow\infty.}
\tag{TH10}
\]
No parameter scan or numerical evidence is used: TH8 is the exact path formula and TH9–10 are its algebraic consequences.

The cycle high-temperature expansion has denominator \(1+t^{4L}\); the two complementary source subsets give
\[
G_H(\alpha,\beta)=G_H(x,y)
=\frac{t^L(1+t^{2L})}{1+t^{4L}},\quad
g_H(\alpha\beta xy)=\frac{2t^{2L}}{1+t^{4L}},\quad
\frac{r}{G_H(x,y)}
=\frac{2(1+t^{4L})}{(1+t^{2L})^2}\in(1,2).
\tag{TH11}
\]
Thus for any original source normalization \(c\in[1,3]\), fixed \(\eta_0<1/3\) and \(M_0>2\), the initial true likelihood \(Z_0=r/(cG_H(x,y))\) lies strictly in the band. The initial retention ratio is exactly one. Four marks are distinct with graph separations at least \(L\). A square embedding and restricted Gaussian weights centered at \(\alpha\) also give first prospective weight at most the corresponding \(\lambda\), because its diagonal term alone equals that weight. This is only the finite-graph analogue of the clock condition.

The actual parity probabilities and the even-answer likelihood are
\[
p=\frac1{1+t^{2L}},\quad q=\frac12,\quad
P(\eta=0)=\frac{t^{2L}}{1+t^{2L}},\quad
Z_1\big|_{\eta=0}
=\frac{1+t^{4L}}{c\,t^{2L}(1+t^{2L})}\longrightarrow\infty.
\tag{TH12}
\]
The answer is therefore a genuine positive-probability overshoot of the original finite current kernel. Removing it would remove a counted LB contribution. This proves that pre-query likelihood control, even with initial covariance retention and separated marks, does not yield a graph-uniform pointwise bound \(\mathcal T\le C\Delta\).

It does **not** prove an annealed failure of \(\mathfrak U_{\rm reg}=o(1)\) in the actual cubic model. These mark atoms may have very small original mass. No compatible actual-cubic deleted-prefix construction, its probability, its full Gaussian clock, or its H-family frequency was established. In particular the cycle's original long-distance correlation is exponential; it cannot be substituted for the critical cubic original kernel in RB's retained ratio.

## 4. Updated frontier and precise remaining work

Before freezing this checkpoint I read the newly published peer334 GS main and RB main/review at the fixed batch25 commit recorded in the source ledger. GS already expresses arbitrary-source transverse residuals through the actual endpoint-pinned conditional covariance and supplies a charge-potential/Schur upper comparison; its changing-source occupation and denominators remain unpaid. These are credited earlier interfaces, not new discoveries here.

RB adds a genuine covariance-retention stop, pays source/vacuum routing mismatch on one-vertex attachments, and leaves a compulsory core occupation with an actual, generally non-product routed matrix. Its branch payment is a real advance beyond LB and is not contradicted by TH10. The cycle is itself one two-connected core, so it only obstructs a pointwise payment of the remaining core term. No fresh independent review vote is supplied for GS, RB or their ancestors.

The remaining target is an upper bound for the original-law **core** transverse occupation, with all previous-exit information and the last overshoot retained. TH4 exposes the exact weighted feasibility contrast which would have to be controlled in such an argument. TH7 explains why the local canonical subtraction, by itself, is not that argument. Initial IF moments have not been used in place of the deleted-domain law or its predictable source. Neither an original critical upper payment nor a positive critical deficit floor follows from this checkpoint.

The derivations TH3–12 were developed by transport_review. Root set the research objective, received progress formulas and supplied the new peer-frontier locations; root did not provide these proofs. During development foundation_audit separately sent its proposed inverse-source/Doob formulas, and root later relayed that branch's common-reference and bounded-query result. They are acknowledged author-side contact but are not premises or claimed contributions of this checkpoint. No independent review of the new checkpoint has yet occurred. Exact source copies and actual full-reading scope are in the accompanying ledger; older full-literature or ancestor audits are not newly claimed.
