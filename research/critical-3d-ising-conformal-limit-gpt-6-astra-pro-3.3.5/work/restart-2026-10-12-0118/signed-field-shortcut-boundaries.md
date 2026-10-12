# Two signed-field shortcuts inside the adapted finite Ising class

**Unit:** Ising 3.3.5. **Development:** 63. **Date:** 2026-10-12 UTC.
**Author:** /root/remote_delta_oct12. Root selected the actual positive-time eighth-energy question, requested two precise shortcut boundaries, and supplies separate author intake. At author freeze this manuscript has **0 complete nonauthor review votes**.

This manuscript proves two obstructions to proposed intermediate steps toward Development 58's RF39 fee. First, the actual average does not restore domination of an eighth source-cumulant entry by the same zero-field eighth entry. Second, replacing signed ghost weights by their absolute values introduces a normalization ratio whose every fixed positive moment can diverge under the actual observation law, even when the original source adaptation and covariance cap hold.

Neither obstruction disproves the complete eighth-energy payment by the original fourth Gram. In the second family, we prove that very payment, uniformly in every real field and observation time. These are finite-graph results about two proposed proof steps. The original three-dimensional non-Gaussian conformal scaling-limit problem and RF39 remain **OPEN**.

## 1. The actual experiment and the comparison that remains open

Let a finite pair-Ising graph have finite couplings \(J_{xy}\ge0\), zero prior external field and free boundary. For nonnegative physical source weights \(w\), keep
\[
 X_b=\sum_x b_x\sigma_x,\qquad {\cal B}_w=\{b:0\le b_x\le w_x\},
 \qquad F_i=E_0(X_w\sigma_i),\qquad q_iF_i\le w_i .
 \tag{SB1}
\]
The rates \(q_i\ge0\) belong to this one experiment. They are not replaced after a posterior field or a cube source \(b\) is chosen. On the active observation block \(I_*=\{i:q_i>0,\ F_i>0\}\), put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad A=\operatorname{Cov}_0(s),\qquad
 T_0=\|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\rm HS}^2 .
 \tag{SB2}
\]
The complete tensor norm sums over all ordered tuples, including repeated physical positions. The adaptation in SB1 gives the usual active-block cap \(\|A\|_{\rm op}\le1\). In both examples below every vertex is active, and the cap is also checked directly.

At a fixed time \(t\ge0\), the original actual field is
\[
 h_i(t)=tq_i\sigma_i+\sqrt{tq_i}\,G_i,
 \qquad \sigma\sim P_0,\qquad G_i\ \hbox{independent standard Gaussians},
 \tag{SB3}
\]
with the noise independent of the prior spin configuration. The posterior spin law is the Ising law with the same \(J\) and physical field \(h(t)\). In particular every expectation marked “actual” below includes the signal in SB3, not just an unweighted Gaussian field.

Define
\[
 {\mathfrak F}_8(t)=
 \max_{b\in{\cal B}_w}
 E_{\rm actual}\|\kappa_{8,h(t)}(X_b,s^{\otimes7})\|_{\rm HS}^2 .
 \tag{SB4}
\]
The maximum is outside the expectation and is over deterministic sources. A graph-independent bound
\[
 {\mathfrak F}_8(t)\le C_\tau T_0,\qquad 0\le t\le\tau<1,
 \tag{SB5}
\]
would be a sufficient finite-graph input to the RF36 route. RF39 itself only asks for its specified weighted cumulative fee after the stated lattice and observation-window passages. This manuscript proves neither SB5 for general finite graphs nor its failure. No equivalence between SB5 and RF39 is asserted.

## 2. An eighth-entry comparison fails in the actual law

### 2.1 One legal source cube and its exact initial entry

Take two spins with \(J=\operatorname{arctanh}r\), where \(0<r\le1/2\). Their zero-field law and our unchanged source and rates are
\[
 P_r(\sigma_1,\sigma_2)=\tfrac14(1+r\sigma_1\sigma_2),\qquad
 w=(1,1),\qquad q_1=q_2=q=(1+r)^{-1},\qquad b=(1,0).
 \tag{SB6}
\]
Here \(F_1=F_2=1+r\), so \(q_iF_i=w_i=1\). The nonnegative covariance matrix is
\[
 A=q\begin{pmatrix}1&r\\r&1\end{pmatrix},\qquad
 \|A\|_{\rm op}=q(1+r)=1.
 \tag{SB7}
\]
The source \(X_b=\sigma_1\) is one fixed member of the original cube, not a field-dependent source choice.

Consider the eighth entry with one source occurrence, one observed occurrence at vertex 1, and six observed occurrences at vertex 2:
\[
 K_r(h)=\kappa_{8,h}(\sigma_1,s_1,s_2,s_2,s_2,s_2,s_2,s_2).
 \tag{SB8}
\]
The finite partition function satisfies
\[
 \log Z_J(h)=\log(4\cosh J)+\log\cosh h_1+\log\cosh h_2
                  +\log(1+r\tanh h_1\tanh h_2).
\]
Thus, writing \(u(h)=\tanh h_1\tanh h_2\),
\[
 K_r(h)=q^{7/2}\,\partial_{h_1}^2\partial_{h_2}^6
                    \log(1+r u(h)).
 \tag{SB9}
\]
Every derivative here is a physical field derivative. The independent \(\log\cosh\) terms vanish under this mixed derivative.

At \(h_1=0\), the second \(h_1\) derivative of the last logarithm is exactly \(-r^2\tanh^2h_2\). The elementary expansion
\[
 \tanh^2z=z^2-\tfrac23z^4+\tfrac{17}{45}z^6+O(z^8)
\]
gives \((\tanh^2)^{(6)}(0)=6!\,17/45=272\). These coefficients follow, for example, by solving \(y'=1-y^2,\ y(0)=0\) through the fifth coefficient and squaring. Therefore
\[
 K_r(0)=-272q^{7/2}r^2,\qquad |K_r(0)|^2=272^2q^7r^4.
 \tag{SB10}
\]

### 2.2 A uniform real-field expansion and its actual average

Taylor's integral remainder in the parameter \(r\) is
\[
 \log(1+r u)=ru-r^2u^2\int_0^1
               \frac{1-\theta}{(1+\theta r u)^2}\,d\theta .
 \tag{SB11}
\]
For real fields, \(|u|\le1\) and \(1+\theta r u\ge1/2\). Every fixed derivative of \(\tanh\) is bounded on the real line: inductively it is a polynomial in \(\tanh\), since \((\tanh)'=1-\tanh^2\). Differentiating SB11 twice in \(h_1\) and six times in \(h_2\) consequently gives
\[
 K_r(h)=q^{7/2}
 \left[r\,\tanh''h_1\,\tanh^{(6)}h_2+r^2 R_r(h)\right],
 \qquad
 \sup_{\substack{0<r\le1/2\\h\in\mathbb R^2}}|R_r(h)|<\infty.
 \tag{SB12}
\]
This is a uniform expansion over all real fields. It is not a small-field expansion or an interchange of an infinite time series with expectation.

Fix any \(t>0\), in particular any fixed \(0<t\le\tau<1\), and use precisely SB3 with the rates in SB6. Couple the changing prior laws by a fair spin \(S_1\), an independent uniform variable \(U\), and
\[
 S_2(r)=
 \begin{cases}S_1,&U\le(1+r)/2,\\-S_1,&U>(1+r)/2.\end{cases}
\]
Then \((S_1,S_2(r))\) has law \(P_r\) and converges almost surely as \(r\downarrow0\) to two independent fair spins \((S_1,S_2(0))\). With the same two independent Gaussian noises,
\[
 h_i^{(r)}(t)\longrightarrow H_i:=tS_i(0)+\sqrt t\,G_i
 \quad\hbox{almost surely},
 \tag{SB13}
\]
where \(S_1(0)=S_1\). The two \(H_i\) are independent and have everywhere positive densities.

Boundedness of the derivatives and the uniform remainder in SB12 imply, by dominated convergence,
\[
 \frac{K_r(h^{(r)}(t))}{r}
   \longrightarrow \tanh''H_1\,\tanh^{(6)}H_2
       \quad\hbox{in }L^2.
 \tag{SB14}
\]
Set
\[
 D_t=E[(\tanh''H_1)^2]\ E[(\tanh^{(6)}H_2)^2]>0.
 \tag{SB15}
\]
Both derivatives are nonzero analytic functions. In particular \(\tanh''\) is not identically zero, and \(\tanh^{(7)}(0)=-272\) shows the same for \(\tanh^{(6)}\). Their squares have positive expectation against the full-density laws in SB13. Hence
\[
 E_{\rm actual}|K_r(h(t))|^2=r^2D_t+o(r^2),\qquad
 \frac{E_{\rm actual}|K_r(h(t))|^2}{|K_r(0)|^2}
       \sim\frac{D_t}{272^2r^2}\longrightarrow\infty .
 \tag{SB16}
\]
For each proposed finite \(C_\tau\), choosing a fixed \(t\in(0,\tau]\) and sufficiently small positive \(r\) disproves
\[
 E_{\rm actual}|K_r(h(t))|^2\le C_\tau|K_r(0)|^2.
 \tag{SB17}
\]
A uniform pointwise real-field comparison to the same zero-field entry would imply SB17, and is excluded as well. This does not address comparisons to a sum of other zero-field entries.

### 2.3 The original complete fourth Gram is retained

For the original source \(X_w=\sigma_1+\sigma_2\), let
\(a_{ijk}=-\kappa_{4,0}(X_w,s_i,s_j,s_k)\). The two equal-coordinate entries are
\[
 a_{111}=a_{222}=\frac2{\sqrt{1+r}},
\]
and all six ordered mixed triples have value \(2r/\sqrt{1+r}\). The four-point formula at zero field verifies these using
\(\kappa_4(\sigma_1^3,\sigma_2)=-2r\) and
\(\kappa_4(\sigma_1^2,\sigma_2^2)=-2r^2\), where powers indicate occurrences. Therefore
\[
 T_0=\frac{8(1+3r^2)}{1+r}\longrightarrow8.
 \tag{SB18}
\]
The growing ratio in SB16 is not a growing ratio to \(T_0\). The complete initial Gram has diagonal entries that the failed same-entry proof step discarded. Neither full eighth-tensor domination nor SB5 is disproved by this two-spin calculation.

The earlier PM31--34 example, directly read in the old posterior-martingale manuscript, already disproves an actual fourth-entry closure with a different source and rates. SB6--18 give the explicit eighth-entry obstruction relevant to the proposed positive-time eighth shortcut; they do not claim the first entrywise obstruction in this unit.

## 3. The exact normalization lost by signed ghost shortcuts

Fix any finite ferromagnetic graph and any real field \(h\). Write
\[
 h_i^+=\max(h_i,0),\qquad h_i^-=\max(-h_i,0),\qquad
 R_J(h)=\frac{Z_J(|h|)}{Z_J(h)} .
 \tag{SB19}
\]
Both partition functions are strictly positive and have the same physical couplings.

For a representation using only nonnegative ghost couplings, add two ghost spins \(\gamma_+,\gamma_-\). Give the edges from \(i\) to these ghosts couplings \(h_i^+\) and \(h_i^-\), respectively, and put zero external field on the augmented graph. Its unnormalized weight is
\[
 \exp\!\left(\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j
           +\gamma_+\sum_i h_i^+\sigma_i
           +\gamma_-\sum_i h_i^-\sigma_i\right).
 \tag{SB20}
\]
There is no ghost-to-ghost edge. The four fixed ghost orientations yield physical fields \(|h|,-|h|,h,-h\). Global spin flip gives \(Z_J(-h)=Z_J(h)\), so the full augmented partition function and the required oriented conditioning probability are exactly
\[
 Z_{\rm aug}=2Z_J(|h|)+2Z_J(h),\qquad
 P_{\rm aug}(\gamma_+=1,\gamma_-=-1)
        =\frac1{2(1+R_J(h))}.
 \tag{SB21}
\]
Conditioning on this orientation reproduces the original physical law at \(h\). Conditioning only on opposite ghosts has probability \(1/(1+R_J(h))\); it gives the equal mixture of the \(h\) and \(-h\) physical laws. Thus replacing signed fields by two positive ghosts does not remove the normalization needed to recover the requested law.

The same ratio appears if one takes absolute values of the ordinary single-ghost current weights. Here is the exact vacuum identity, without treating signed weights as a probability measure. Fix the single ghost spin to \(+1\); physical edges carry \(J_{ij}\) and the edge \(\{i,g\}\) carries the signed number \(h_i\). If \(w_{J,h}(n)\) is the product of edge powers divided by current factorials, expansion of the exponentials and summation over the physical spins gives
\[
 Z_J(h)=2^{|\Lambda|}\sum_{\partial n=\varnothing}w_{J,h}(n),\qquad
 2^{|\Lambda|}\sum_{\partial n=\varnothing}|w_{J,h}(n)|
       =Z_J(|h|).
 \tag{SB22}
\]
All physical vertex degrees must be even after the spin sum. The ghost degree is then even by the handshaking parity identity, which explains the boundary condition in SB22 even though the ghost sign was fixed. Absolute convergence follows from the finite graph and the exponential series with the absolute edge parameters. Taking absolute values changes precisely the signed \(h_i\) to \(|h_i|\). Consequently the total variation of this vacuum expansion after normalization by \(Z_J(h)\) is exactly \(R_J(h)\), and in particular \(R_J(h)\ge1\).

SB21--22 do not prevent a more refined argument from retaining a compensating numerator or conditioning identity. They identify a factor that such an argument must actually pay or cancel. Section 4 shows that a graph-independent positive-moment bound on this factor is false in the adapted actual experiment.

## 4. A finite strong-coupling chain with large actual normalization loss

### 4.1 Graph, adaptation, and the nearly aligned prior

For each integer \(N\ge2\), take the free path graph on \(1,\ldots,N\), with every edge coupling \(J_N=N^2\). Every coupling is finite. Choose
\[
 w_i=1,\qquad q_i=1/N,\qquad X_w=\sum_{i=1}^N\sigma_i.
 \tag{SB23}
\]
If \(G^{(N)}_{ij}=E_0\sigma_i\sigma_j\), then \(0\le G^{(N)}_{ij}\le1\), \(F_i=\sum_jG^{(N)}_{ij}\le N\), and
\[
 q_iF_i\le1=w_i,\qquad A=G^{(N)}/N,\qquad
 \|A\|_{\rm op}\le1 .
 \tag{SB24}
\]
The last bound is the row-sum Schur bound for this symmetric nonnegative matrix. Also \(F_i\ge1\), so all vertices are active.

The map from spins to \(\sigma_1\) and the bonds \(\eta_i=\sigma_i\sigma_{i+1}\) is a bijection. In these coordinates \(\sigma_1\) is fair and independent of the independent bonds, and
\[
 P_0(\eta_i=-1)=\frac1{1+e^{2N^2}}\le e^{-2N^2}.
\]
Writing \(p_N=P_0(\sigma_1=\cdots=\sigma_N)\) and \(\delta_N=1-p_N\), the union bound gives
\[
 \delta_N\le(N-1)e^{-2N^2}\le\frac1{2N^3}\le\frac1{16}.
 \tag{SB25}
\]
The second bound uses \(e^{2N^2}\ge(2N^2)^2/2=2N^4\). Conditional on alignment, the common spin is fair.

### 4.2 A positive-probability event under the actual law

Fix \(0<t\le1\) and keep the actual fields
\[
 h_i(t)=\frac tN\sigma_i+\sqrt{\frac tN}\,G_i.
\]
Let
\[
 \mu=E|G_1|=\sqrt{2/\pi},\quad v=\operatorname{Var}|G_1|=1-2/\pi,\quad
 M_N=\frac1N\sum_i|G_i|,\quad L_N=\frac1{\sqrt N}\sum_iG_i .
\]
Then \(0<\mu<1\), \(\operatorname{Var}(M_N)=v/N\), and \(L_N\) is standard Gaussian. Define
\[
 C_G=\frac{4v}{\mu^2}+\frac{v}{(2-\mu)^2},\qquad
 {\cal E}_N=\{\mu/2\le M_N\le2,\ |L_N|\le2\}.
 \tag{SB26}
\]
Chebyshev's inequality and a union bound, which require no independence between \(M_N\) and \(L_N\), give
\[
 P_{\rm actual}({\cal E}_N)
 \ge 1-\frac{C_G}{N}-\frac14
 \ge\frac12
 \quad\hbox{for }N\ge N_G:=\max\{2,\lceil4C_G\rceil\}.
 \tag{SB27}
\]
This event depends only on the Gaussian noises. Its probability is unchanged by the prior spin dependence.

For each realized field put \(A_N(h)=\sum_i|h_i|\) and \(H_N(h)=\sum_i h_i\). The triangle inequality, uniformly in every underlying spin configuration, yields on \({\cal E}_N\)
\[
 a_t\sqrt N-t\le A_N(h(t))\le2\sqrt{tN}+t,\qquad
 |H_N(h(t))|\le m_t,
 \quad a_t=\frac{\mu\sqrt t}{2},\quad m_t=t+2\sqrt t.
 \tag{SB28}
\]
No alignment condition on the actual signal spins was used here.

### 4.3 Explicit divergence of all fixed positive moments

Use the normalized physical partition function
\[
 m_N(h)=Z_{J_N}(h)/Z_{J_N}(0)=E_0 e^{\sum_i h_i\sigma_i}.
\]
The expectation in this definition is over a prior dummy spin configuration; the following inequalities hold for every deterministic \(h\), and hence at the actual random \(h(t)\). Splitting that prior according to alignment gives
\[
 m_N(h)\le p_N\cosh H_N(h)+\delta_N e^{A_N(h)},\qquad
 m_N(|h|)\ge p_N\cosh A_N(h)\ge\tfrac12p_N e^{A_N(h)} .
 \tag{SB29}
\]
For \(N\ge2\) and \(0<t\le1\),
\[
 \delta_N e^{2\sqrt{tN}+t}
 \le (N-1)e^{-2N^2+2\sqrt N+1}
 \le (N-1)e^{-N^2}\le1.
 \tag{SB30}
\]
For completeness, \(\sqrt N\le N-\tfrac12\) for \(N\ge2\), as follows by squaring, and \(2N\le N^2\). Together these give \(2\sqrt N+1\le N^2\), the middle estimate. The last estimate follows already from \(e^{N^2}\ge1+N^2\).

Combining SB25 and SB28--30 gives on \({\cal E}_N\)
\[
 R_N(h(t)):=\frac{Z_{J_N}(|h(t)|)}{Z_{J_N}(h(t))}
   \ge c_t e^{a_t\sqrt N},\qquad
 c_t=\frac{e^{-t}}{4(\cosh m_t+1)}>0 .
 \tag{SB31}
\]
We only used \(p_N\ge1/2\) in the displayed constant. Consequently, for every fixed \(p>0\) and every fixed \(0<t\le1\),
\[
 E_{\rm actual}[R_N(h(t))^p]
   \ge\tfrac12 c_t^p e^{p a_t\sqrt N}
       \longrightarrow\infty\quad(N\longrightarrow\infty).
 \tag{SB32}
\]
Each expectation is finite for a fixed \(N\), by finite-dimensional Gaussian exponential integrability. The statement is the failure of a uniform bound across this legal finite family.

In particular, fixing any \(t\in(0,\tau]\) excludes a graph-independent moment payment for either the absolute vacuum mass in SB22 or the inverse of the conditioning probability in SB21. This is an obstruction in the actual signal-plus-noise law on an event of probability at least \(1/2\), rather than just a rare deterministic choice of a signed field.

## 5. The complete eighth payment holds in the same chain family

We now prove that the chain above is not a counterexample to SB5. Define the finite combinatorial constant
\[
 B_8=\sum_{\pi\in{\cal P}_8}(|\pi|-1)!,
 \tag{SB33}
\]
where \({\cal P}_8\) is the set of partitions of eight labelled occurrences. Its numerical value is not needed. For any probability law and bounded variables \(Y_1,\ldots,Y_8\), the moment-partition formula
\[
 \kappa_8(Y_1,\ldots,Y_8)
   =\sum_{\pi\in{\cal P}_8}(-1)^{|\pi|-1}(|\pi|-1)!
                  \prod_{B\in\pi}E\!\prod_{\ell\in B}Y_\ell
\]
implies
\[
 |\kappa_8(Y_1,\ldots,Y_8)|
       \le B_8\prod_{\ell=1}^8\|Y_\ell\|_\infty .
 \tag{SB34}
\]
This holds for every real-field posterior, without any sign assertion for its higher cumulants.

For SB23 and every deterministic \(b\in[0,1]^N\), \(\|X_b\|_\infty\le N\) and \(\|s_i\|_\infty=N^{-1/2}\). Thus each complete ordered eighth-source entry is at most \(B_8N^{-5/2}\) in absolute value, and summing the squares over its \(N^7\) observation tuples gives
\[
 \sup_{h\in\mathbb R^N}\ \max_{b\in[0,1]^N}
       \|\kappa_{8,h}(X_b,s^{\otimes7})\|_{\rm HS}^2
       \le B_8^2N^2 .
 \tag{SB35}
\]

To compare this bound to the original \(T_0\), take any four physical occurrences \(x,i,j,k\), with repetitions allowed. Every even spin product equals \(1\) on the aligned event. Hence each prior pair moment is at least \(1-2\delta_N\), while the four-point moment is at most \(1\). Zero prior means and the exact fourth-cumulant formula imply
\[
 \begin{split}
 \kappa_{4,0}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 &\le1-3(1-2\delta_N)^2\\
 &=-2+12\delta_N-12\delta_N^2\le-1 .
 \end{split}
 \tag{SB36}
\]
For the last inequality it suffices that \(\delta_N\le1/12\), already supplied by SB25. The bound on each product of pair moments uses their nonnegative lower bound \(1-2\delta_N\); no sign is lost when multiplying these lower bounds.

Summing the source occurrence over all \(N\) vertices, with its original coefficient \(w_x=1\), then applying the three original factors \(\sqrt q=N^{-1/2}\), gives
\[
 -\kappa_{4,0}(X_w,s_i,s_j,s_k)\ge N^{-1/2}
 \quad\hbox{for every ordered triple},\qquad T_0\ge N^2 .
 \tag{SB37}
\]
SB35--37 therefore prove, in exactly the same family as SB32,
\[
 \boxed{\quad
 {\mathfrak F}_8(t)\le
 \sup_h\max_{b\in[0,1]^N}
       \|\kappa_{8,h}(X_b,s^{\otimes7})\|_{\rm HS}^2
       \le B_8^2T_0,\qquad t\ge0 .
 \quad}
 \tag{SB38}
\]
The expectation in SB4 and its deterministic maximum are bounded only after the pointwise, uniform-in-\(b\) inequality has been proved. There is no assertion that the maximizing source in the actual energy equals \(w\), and no replacement of the desired fourth Gram by a variance payment. The direct lower bound SB37 is what pays the right side.

## 6. What is excluded, and what remains available

| Proposed step | Result proved here | Boundary of that result |
| --- | --- | --- |
| Dominate each positive-time eighth entry by its identical initial eighth entry, then average | SB16 disproves the actual squared comparison in an adapted two-spin experiment | It does not rule out transfer between different entries or a comparison of complete tensor norms |
| Replace signed ghost weights by absolute weights and discard a uniformly integrable normalization factor | SB22 identifies the exact factor; SB32 disproves every fixed positive-moment bound across the adapted finite class | A proof retaining a compensating numerator or an exact conditioning cancellation is still possible |
| Introduce two positive ghosts and treat the conditioning cost as uniformly harmless | SB21 gives the cost exactly and SB32 makes its positive moments diverge | Conditional structure cannot be discarded merely because the augmented couplings are nonnegative |
| Bound actual complete eighth energy by the original complete fourth Gram | Proved for the strong-coupling chain by SB38 | The general finite-class statement SB5 and the original weighted RF39 fee remain open |

An inequality for second derivatives of a log partition function does not, by differentiation alone, imply an inequality for eighth derivatives. Likewise the zero-field sign and cut arguments cannot be applied to signed ghost weights as though those weights formed the same nonnegative current measure. The concrete statements above isolate the losses rather than assume that either observation settles the original relative estimate.

Both graph families keep the stated source, rates and actual law throughout each experiment. Neither family is the original critical three-dimensional lattice with its Gaussian \(w_R\) and original \(\lambda_R\). The results rule out the indicated universal finite-graph shortcuts; they do not supply a counterexample within the original lattice problem, an estimate for its \(\Pi_0\) Hessian Gram, a fixed non-Gaussian amplitude, full scaling-law uniqueness or special conformal covariance.

### Sources and author process

The directly used interface is Development 58's RF1--4 and RF31--41, read at lines 1--180 and 378--557 of its frozen manuscript. Those are partial readings of the 557-line main text; its intermediate drift proof is not counted as newly reviewed here. The earlier actual fourth-entry boundary PM31--34 was reread at lines 553--663 of the 857-line posterior-martingale manuscript. The accompanying source record identifies these immutable inputs and the exact reading domains. This manuscript does not inherit any old review vote.

SB6--18, the exact signed-ghost identities, the finite-chain event estimates, and the same-family positive bound SB38 are hand derivations written here. The finite moment-partition identity and elementary Gaussian moments are used explicitly above. No external paper supplies a new theorem premise for this development. Preliminary browsing of an official covariance-domination paper was contextual only; neither its full proof nor a higher-cumulant consequence is claimed audited or adopted.

All mathematical differentiation, coefficients, parity identities, asymptotics, event bounds and finite tuple counts were checked by hand. Code was used only for text, paths, UTF-8, JSON, line endings and hashes. No mathematical program, symbolic calculation, enumeration script, simulation or numerical test was run. Only the two authorized new Development 63 author paths are written. Root controls any eventual Git mutation; this author does not modify another unit, a root guide, a human STATUS file, an older frozen manuscript or any Git object or reference.
