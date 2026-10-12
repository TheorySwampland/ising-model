# Poisson-window smoothness for ordinary vacant percolation

Unit **Ising 3.3.10**, batch **39 / PWS39**, 2026-10-12 UTC. **Mathematical adoption complete: one full independent noncontributor review, scoped PASS with zero mathematical R1.** Formation contributors are **/root** and **/root/batch24_integration**; the latter wrote this manuscript. The sole reviewer is **/root/protected_patterns_continuation**. The writing author actually received the whole review and handoff by 22:54:39 UTC; root did so by 22:57:02 UTC and received the complete author receipt. Section 8 records the initial formation history; the writer later read B38 documents in a separate documentation role, without making a B38 theorem a PWS premise. Only this paragraph and the initial-freeze status paragraph are updated. Contributor reception and integration add zero independent votes. B39 publication awaits the actual remote write and readback. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Model, question and exact input

The object of this manuscript is the dependence on intensity of one scalar ordinary random-interlacement probability on \(\mathbb Z^3\). The established small-level finite-cluster tail is an explicit input. The remaining finite-Poisson and interpolation arguments are proved below. No Ising comparison, strict single-trajectory coefficient or result of prospective B38 is a premise.

Let \(G_{\mathrm{SRW}}\) denote the discrete-time nearest-neighbor simple-random-walk Green function. Native continuous time has rate one on each of the six incident edges, hence total jump rate six, and

\[
g(x,y)=\frac16G_{\mathrm{SRW}}(x,y),\qquad
\operatorname{cap}_g(K)=6\operatorname{cap}_{\mathrm{SRW}}(K),
\qquad \gamma=g(0,0)>0.
\tag{PWS1}
\]

Write \(W^*\) for transient doubly infinite nearest-neighbor trajectories modulo time shift and \(W_K^*\) for trajectories visiting a finite set \(K\). In the standard ordinary construction the trajectory measure satisfies \(\nu_{\mathrm{SRW}}(W_K^*)=\operatorname{cap}_{\mathrm{SRW}}(K)\). Use \(\nu_g=6\nu_{\mathrm{SRW}}\) and the Poisson point process on \(W^*\times[0,\infty)\) with product intensity \(\nu_g(dw^*)\,dt\). Its occupied range up to label \(u\) is \(\mathcal O^u\), and its vacant set is \(\mathcal V^u=\mathbb Z^3\setminus\mathcal O^u\). Thus native level \(u\) is standard level \(6u\), and

\[
P(K\cap\mathcal O^u=\varnothing)=e^{-u\operatorname{cap}_g(K)}
\quad(K\subset\mathbb Z^3\text{ finite},\ u\ge0).
\tag{PWS2}
\]

The complete range of a trajectory, including every return to a window, is used. One Poisson atom is one whole trajectory, not one visited vertex or one excursion.

For integer \(L\ge1\), let \(Q_L=\{x:|x|_\infty\le L\}\), with internal vertex boundary \(\partial_{\mathrm{int}}Q_L\). Let \(C^u(0)\) be the vacant connected component of the origin, and take it to be empty when the origin is occupied. Define

\[
q(u)=P(0\text{ belongs to no infinite component of }\mathcal V^u),
\qquad
q_L(u)=P(0\not\longleftrightarrow\partial_{\mathrm{int}}Q_L
\text{ in }\mathcal V^u\cap Q_L).
\tag{PWS3}
\]

Occupation of the origin counts as failure in both probabilities. The event for \(q_L\) is measurable with respect to the trace in \(Q_L\): in a finite graph it is determined by finitely many vertex-occupation indicators and finitely many possible simple paths. Moreover, any full-lattice path first reaching the internal boundary has its initial segment inside \(Q_L\), so the displayed local event agrees with full-lattice failure to reach that boundary.

The primary input is **Drewitz–Ráth–Sapozhnikov [DRS], Corollary 1.2**, in dimension three and at the small standard levels supplied by their Theorem 1.1. There is a fixed standard \(u_1>0\) and positive constants uniform for \(0\le v\le u_1\) in the stretched-exponential tail of the diameter of a finite vacant origin component. Set \(b=u_1/6\). Since an infinite component reaches every box boundary and a finite component fails to reach all sufficiently distant boundaries, \(q_L(u)\uparrow q(u)\). More precisely,

\[
\begin{aligned}
q(u)-q_L(u)
&=P(C^u(0)\text{ is finite and reaches }\partial_{\mathrm{int}}Q_L),\\
0\le q(u)-q_L(u)&\le A e^{-aL^\eta},
\qquad 0\le u\le b,\quad L\ge1,
\end{aligned}
\tag{PWS4}
\]

for fixed \(A,a,\eta>0\). The event on the first line forces sup-norm diameter at least \(L\); it excludes an occupied origin. At zero both failure probabilities vanish. The constant interval in (PWS4), including zero, is essential; a separate pointwise-in-level bound would not suffice for the proof as stated.

We also record the needed window-mass estimate. Let \(e_K\) denote the standard SRW equilibrium measure. The lower Green bound and last-exit identity in [DRS, (2.5) and (2.8)] imply, at \(0\in Q_L\),

\[
1=\sum_{y\in Q_L}G_{\mathrm{SRW}}(0,y)e_{Q_L}(y)
\ge\frac{c_*}{1+L}\operatorname{cap}_{\mathrm{SRW}}(Q_L),
\qquad
c_L:=\nu_g(W^*_{Q_L})=\operatorname{cap}_g(Q_L)\le A_0L.
\tag{PWS5}
\]

Here \(G_{\mathrm{SRW}}(0,y)\ge c_*/(1+|y|_\infty)\), and \(A_0\) absorbs the factor six and \(1+L\le2L\). The equality between trajectory mass and capacity follows from the equilibrium entrance measure in the definition of \(\nu\). This uses no exact Green asymptotic and no additional capacity comparison.

## 2. Result and meaning of the endpoint

**Theorem.** Under the actual ordinary model and the established uniform small-level input just stated,

\[
q\in C^\infty([0,b)),\qquad
\sup_{0\le u\le b_0}|q^{(k)}(u)-q_L^{(k)}(u)|
\le A_{k,b_0}e^{-a_{k,b_0}L^\eta}
\tag{PWS6}
\]

for every integer \(k\ge0\), every \(0<b_0<b\), and every integer \(L\ge1\), with finite positive constants depending on the fixed order and interval, not on \(u,L\). Order zero means the functions themselves. The notation \(C^\infty([0,b))\) means smoothness in the interior and continuous, compatible derivatives of every order from the right at zero. It asserts no probability law at a negative intensity.

In particular, with \(q^{(j)}(0)\) these actual right derivatives, every fixed \(m\ge1\) admits the finite expansion

\[
q(u)=\sum_{j=1}^m\frac{q^{(j)}(0)}{j!}u^j+O_{m,b_0}(u^{m+1}),
\qquad 0\le u\le b_0.
\tag{PWS7}
\]

The implied bound is uniform on the displayed interval. The coefficients are limits of explicit finite-window signed add-one integrals, identified in Section 6. No unrestricted product-trajectory integral or infinite Taylor series is asserted.

## 3. A finite-activity Poisson derivative lemma

Let \(\mu\) be a finite measure on a measurable space \(E\), with mass \(c>0\). Let \(F\) be a measurable function into \([0,1]\) of a finite point measure, and let \(\Xi_u\) be a Poisson process of intensity \(u\mu\). Given a count \(n\), its atoms are independent with law \(\mu/c\), independent of \(u\). For these atoms \(T_i\), put

\[
a_n=E F\!\left(\sum_{i=1}^n\delta_{T_i}\right),\qquad
p(u)=E F(\Xi_u)=e^{-cu}\sum_{n\ge0}a_n\frac{(cu)^n}{n!},
\qquad 0\le a_n\le1.
\tag{PWS8}
\]

The series multiplied by \(e^{-cu}\) defines an entire scalar function of complex \(u\). Indeed its power series and all fixed differentiated series converge absolutely and locally uniformly, since the coefficients are bounded and have a factorial denominator. Differentiation once replaces \(a_n\) with \(c(a_{n+1}-a_n)\); iteration gives

\[
p^{(m)}(u)=c^m e^{-cu}\sum_{n\ge0}(\Delta^m a)_n\frac{(cu)^n}{n!},
\qquad (\Delta a)_n=a_{n+1}-a_n,
\qquad m\ge0.
\tag{PWS9}
\]

The binomial formula bounds \(|(\Delta^m a)_n|\) by \(2^m\). For real \(u\ge0\), the factors \(e^{-cu}(cu)^n/n!\) are a probability mass function, including its degenerate value at zero. Hence

\[
\sup_{u\ge0}|p^{(m)}(u)|\le(2c)^m\quad(m\ge1),
\qquad 0\le p(u)\le1.
\tag{PWS10}
\]

For \(c=0\), the process is empty and all positive-order derivatives vanish. This proof introduces no factor \(u^{-1}\), so there is no singular endpoint exception.

Apply this lemma to \(\mu_L=\nu_g|_{W^*_{Q_L}}\), and let \(F_L\) test the finite trace failure event in (PWS3). The trajectory region has finite mass \(c_L\). Trajectories outside it avoid every vertex of the event's window. Consequently the expectation in (PWS8) is exactly \(q_L\), without changing the obstacle law or dropping any return to the box. The normalized atom law \(\mu_L/c_L\) does not depend on \(u\), since the underlying labeled-trajectory intensity is a product. By (PWS5), for some fixed \(B>0\),

\[
\sup_{u\ge0}|q_L^{(m)}(u)|\le(BL)^m,
\qquad m\ge1,\quad L\ge1.
\tag{PWS11}
\]

## 4. One-sided finite differences and the derivative increments

Fix \(k\ge1\), \(0<b_0<b\), and \(f\in C^{k+1}([0,b])\), with \(\|f\|_\infty\le\epsilon\) and \(\|f^{(k+1)}\|_\infty\le M\) on the full interval. If \(h>0\) and \(kh\le b-b_0\), repeated use of the fundamental theorem of calculus gives

\[
\Delta_h^k f(v)=\int_{[0,h]^k}f^{(k)}(v+s_1+\cdots+s_k)\,ds_1\cdots ds_k,
\qquad 0\le v\le b_0.
\tag{PWS12}
\]

The alternating sum on the left has modulus at most \(2^k\epsilon\). Each integrand differs from \(f^{(k)}(v)\) by at most \(khM\). Subtracting \(h^kf^{(k)}(v)\) and dividing by \(h^k\) proves

\[
\sup_{0\le v\le b_0}|f^{(k)}(v)|
\le2^k\epsilon h^{-k}+khM.
\tag{PWS13}
\]

Only forward increments are used, all inside \([0,b]\); thus the estimate includes \(v=0\). The coarser coefficient \(k\), instead of the available \(k/2\), is sufficient.

Set \(f=q_{2L}-q_L\). Window monotonicity and (PWS4), together with (PWS11), give the valid choices

\[
\epsilon=Ae^{-aL^\eta},\qquad M=2(2BL)^{k+1}.
\tag{PWS14}
\]

Choose

\[
h_L=L^{-1}e^{-aL^\eta/(k+1)}.
\tag{PWS15}
\]

For each fixed \(k,b_0\), the constraint \(kh_L\le b-b_0\) holds for all sufficiently large integer \(L\). Substitution into (PWS13) gives

\[
\begin{aligned}
\sup_{0\le u\le b_0}|q_{2L}^{(k)}(u)-q_L^{(k)}(u)|
&\le C_kL^ke^{-aL^\eta/(k+1)},\\
C_k&=2^kA+2k(2B)^{k+1}.
\end{aligned}
\tag{PWS16}
\]

There is no loss of a uniform level interval when \(u\) approaches zero. For \(k=0\), (PWS4) itself bounds the difference of the functions. The finitely many excluded small radii will be absorbed after identifying the derivative limits.

## 5. Uniform derivative limits and every integer radius

For each fixed order \(k\), the bound (PWS16) is summable along \(L=2^j\). The finite-window derivatives therefore converge uniformly on \([0,b_0]\) to a continuous function \(g_k\). For \(k=0\), (PWS4) identifies \(g_0=q\). For any \(x,y\in[0,b_0]\), pass to the limit in the finite-window fundamental-theorem identity to obtain

\[
\begin{aligned}
q_{2^j}^{(k)}(y)-q_{2^j}^{(k)}(x)
&=\int_x^y q_{2^j}^{(k+1)}(s)\,ds,\\
g_k(y)-g_k(x)&=\int_x^y g_{k+1}(s)\,ds.
\end{aligned}
\tag{PWS17}
\]

Uniform convergence justifies the second line. Hence \(g_{k+1}\) is the derivative of \(g_k\) in the interior and its compatible continuous right derivative at zero. Choosing any larger compact initial interval \([0,b_1]\) with \(b_0<b_1<b\) gives the same derivatives by uniqueness; consequently the arbitrary upper point \(b_0\) presents no endpoint ambiguity. This proves the smoothness assertion of (PWS6).

To prove the quantitative approximation at an arbitrary integer radius \(L\), apply the same construction to the sequence \(2^jL\). Its order-zero limit is still \(q\), and the fundamental-theorem argument identifies all its derivative limits with those already obtained. Telescoping (PWS16) yields the sum of \((2^jL)^ke^{-a_*(2^jL)^\eta}\), where \(a_*=a/(k+1)\). The factor \(t^k\) is at most a fixed constant times \(e^{(a_*/2)t^\eta}\) for \(t\ge1\). For \(L\ge1\), the remaining sum satisfies

\[
\sum_{j\ge0}e^{-(a_*/2)(2^jL)^\eta}
\le e^{-(a_*/4)L^\eta}\sum_{j\ge0}e^{-(a_*/4)2^{j\eta}}
=C_{k,a,\eta}e^{-(a_*/4)L^\eta},\qquad C_{k,a,\eta}<\infty.
\tag{PWS18}
\]

The inequality follows by splitting the exponent into two halves, using \(2^{j\eta}\ge1\) in the first and \(L^\eta\ge1\) in the second. The scalar series is finite because \(2^{j\eta}\) grows geometrically. We have proved, for sufficiently large \(L\),

\[
\sup_{0\le u\le b_0}|q^{(k)}(u)-q_L^{(k)}(u)|
\le A'_{k,b_0}e^{-a'_{k,b_0}L^\eta}.
\tag{PWS19}
\]

Continuity of \(q^{(k)}\) on the compact interval and (PWS11) control each of the finitely many remaining windows. Increasing \(A'_{k,b_0}\) proves (PWS6) for every integer \(L\ge1\). Order zero was already covered by (PWS4). This completes the theorem's derivative estimate without interchanging a random supremum with an expectation.

## 6. Finite signed coefficient integrals and uniform finite Taylor remainders

With \(a_{L,n}\) defined by (PWS8) for the actual measure \(\mu_L\) and indicator \(F_L\), evaluation of (PWS9) at zero gives

\[
q_L^{(m)}(0)=c_L^m\sum_{j=0}^m(-1)^{m-j}\binom mj a_{L,j},
\qquad m\ge1.
\tag{PWS20}
\]

Equivalently,

\[
q_L^{(m)}(0)=\int\sum_{S\subseteq\{1,\ldots,m\}}(-1)^{m-|S|}
F_L\!\left(\sum_{i\in S}\delta_{w_i^*}\right)
\prod_{i=1}^m\mu_L(dw_i^*).
\tag{PWS21}
\]

The measure is a finite product measure. Integrating the unused coordinates for each subset \(S\), and summing the \(\binom m{|S|}\) equal terms, proves equality with (PWS20). Thus these are genuine finite signed add-one integrals, with no hidden infinite-volume integrability assumption. By (PWS6),

\[
q^{(m)}(0)=\lim_{L\to\infty}q_L^{(m)}(0),\qquad
|q^{(m)}(0)-q_L^{(m)}(0)|\le A_{m,b_0}e^{-a_{m,b_0}L^\eta}.
\tag{PWS22}
\]

Neither the product measure in (PWS21) nor its indicator is replaced with an unrestricted infinite-window object. Convergence of the signed finite integrals alone does not establish absolute integrability against \(\nu_g^{\otimes m}\).

Since \(q(0)=0\) and the derivatives identified above are compatible at zero, the usual integral remainder follows by repeated integration of (PWS17). For every fixed \(m\ge1\) and \(0\le u\le b_0\),

\[
\begin{aligned}
q(u)&=\sum_{j=1}^m\frac{q^{(j)}(0)}{j!}u^j+
\frac1{m!}\int_0^u (u-t)^m q^{(m+1)}(t)\,dt,\\
\left|q(u)-\sum_{j=1}^m\frac{q^{(j)}(0)}{j!}u^j\right|
&\le\frac{u^{m+1}}{(m+1)!}\sup_{0\le t\le b_0}|q^{(m+1)}(t)|.
\end{aligned}
\tag{PWS23}
\]

This proves (PWS7), including a uniform finite bound for the entire displayed low-level interval. Combining the finitely many coefficient errors in (PWS22) with (PWS23) also gives

\[
\left|q(u)-\sum_{j=1}^m\frac{q_L^{(j)}(0)}{j!}u^j\right|
\le T_{m,b_0}u^{m+1}+D_{m,b_0}e^{-d_{m,b_0}L^\eta},
\quad 0\le u\le b_0,\quad L\ge1,
\tag{PWS24}
\]

with finite positive constants. Indeed choose the smallest of the finitely many positive coefficient exponents and bound \(u^j\) by \(b_0^j\). This is a finite-order approximation only.

For fixed \(\alpha>0\), substitution of the native level \(u=\alpha/R\) in (PWS23) is legitimate for every sufficiently large real \(R\). In particular,

\[
q(\alpha/R)=\sum_{j=1}^m\frac{q^{(j)}(0)\alpha^j}{j!R^j}
+O_{m,b_0,\alpha}(R^{-(m+1)}).
\tag{PWS25}
\]

There is no restriction to a subsequence of real \(R\), and the derivative/window assertions above still use integer \(L\) exactly as stated.

## 7. The ordinary finite-cavity probability

The singleton equilibrium identity gives \(\operatorname{cap}_g\{0\}=1/\gamma\). By (PWS2) the occupied-origin probability is \(1-e^{-u/\gamma}\). This event is contained in the failure event defining \(q\). Therefore the probability of a vacant but finite origin component is

\[
f(u):=P(0\in\mathcal V^u,\ C^u(0)\text{ finite})
=q(u)-[1-e^{-u/\gamma}].
\tag{PWS26}
\]

The explicit singleton term is entire. Hence \(f\) has the same compatible right smoothness and finite-order Taylor property on \([0,b)\), with

\[
f^{(j)}(0)=q^{(j)}(0)-(-1)^{j+1}\gamma^{-j},\qquad j\ge1.
\tag{PWS27}
\]

The present argument does not evaluate these coefficients, prove a strictly positive first cavity coefficient, or assert signs for the higher derivatives. Those questions require additional information.

## 8. Source depth, formation history and unpaid interfaces

[DRS] A. Drewitz, B. Ráth and A. Sapozhnikov, *Local percolative properties of the vacant set of random interlacements with small intensity*, [arXiv:1206.6635v3](https://arxiv.org/pdf/1206.6635). The operative primary inputs are its uniform small-level Corollary 1.2, the level range of Theorem 1.1, the norm/box/boundary conventions, the Green/equilibrium facts (2.5)–(2.8), and the trajectory/Poisson definitions (2.10)–(2.14). Their model hypotheses have been checked. This manuscript does not claim to re-prove the entire percolation renormalization argument or the full original construction of the trajectory measure.

Root proposed the finite-window derivative/interpolation route in the complete 108-LF scratch `batch39-root-poisson-window-smoothness-formation.md`. The writing author actually read that proposal and reconstructed the proof in the complete 175-LF `batch39-poisson-smoothness-formation-check.md`, with its separate 105-LF reading handoff. For this work the writing author's newly displayed and read DRS ranges were tool LF0–417 and266–783, with union LF0–783; the operative portions were91–165 and279–531. The later displayed lines and a bounded bibliographic search supply no further premise. Primary reading is recorded at its actual statement/definition depth, not promoted to an unperformed full-proof audit. Root's own primary read depth remains attributed to root and is not inherited by the writer. The exact scratch/source identities are in `batch39-pws-source-record.json`.

All mathematical claims adopted into this candidate are stated and proved above, except the explicitly attributed established primary inputs. The scratch proposal's references to a separately forming B38 result are not adopted here. The writing author has not read a B38 candidate, review or source record. No prior Ising estimate or peer theorem is needed to infer (PWS6)–(PWS27).

At the initial freeze there was no received B39 independent review and no B39 publication. That historical state remains in the exact original source and freeze records. The complete 299 LF candidate has since received the sole scoped PASS with zero mathematical R1, and both formation authors have actually received the complete review and handoff. This status-only adoption and the opening paragraph invert exactly to the initial mathematical freeze. No mathematical formula or operative proof changed. The separately recorded navigation and documentation integration add no review vote and modify no other unit. Publication awaits the actual remote write and readback. All calculations are analytic; no numerical experiment, enumeration, CAS or proof-assistant test is used as mathematical evidence.

The result concerns intensity dependence of an ordinary percolation probability. It proves no analyticity or convergence of the infinite Taylor series, no estimate uniform in derivative order, no unrestricted multiple-trajectory absolute-integrability theorem, no fractional-obstacle extension, no statement at a critical percolation level, and no differentiability of an Ising response or limiting field. No literature-priority claim is made. In the original research program the conditional FK budget, positive macroscopic retained response, native variance amplitude and the full non-Gaussian conformal scaling limit remain unpaid. The original problem remains **OPEN**.
