# Renormalized wired boundary rates from field and susceptibility powers

Unit **Ising 3.3.7**, batch **037**, 2026-10-13 UTC. Author candidate **v1**.
Mathematical contributors: **/root** and **/root/peer032**. A complete new noncontributor review is **pending**.
The original three-dimensional critical nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. The result and the original model

This manuscript applies the finite-boundary comparison and temperature/field renormalization of **van Engelenburg–Garban–Panis–Severo (EGPS)** to general power bounds on the original susceptibility and full-space magnetization. A shell sum supplies the required small-boundary-flux set; no high-dimensional correlation-length estimate is imported. With the two already proved conditional powers in **CWR021**, the resulting wired exponent is strictly larger than CWR's exponent, and its logarithmic loss disappears. The exponent is still too small to pay a fixed macroscopic buffer or the magnetic-pressure obstruction described in Section 8.

All graphs and fields in the proof are physical. Every original nearest-neighbor bond of \(\mathbb Z^3\) has exponent coefficient \(\beta\). For a finite vertex set \(\Lambda\), nonnegative bond coefficients \(J\), field \(u\ge0\), and boundary condition \(\tau\in\{0,+1\}\), the exponent is
\[
 \sum_{\substack{xy\in E\\x,y\in\Lambda}}J_{xy}\sigma_x\sigma_y
 +\sum_{\substack{x\in\Lambda,\ y\notin\Lambda\\x\sim y}}
       J_{xy}\sigma_x\tau_y
 +u\sum_{x\in\Lambda}\sigma_x .
 \tag{RWB1}
\]
Each unordered internal edge occurs once. The field \(u\) is the coefficient in this exponent; if a physical-field convention writes \(\beta h\), then \(u=\beta h\). The derivative with respect to \(u\) has no extra factor of \(\beta\). No folded \(2\beta_c\) graph, deleted graph, selected-current prior or new source normalization is used.

For real \(R\ge0\), write \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\). Let \(M_R^+(u)=\langle\sigma_0\rangle^+_{\Omega_R,\beta_c,u}\), \(a_R=M_R^+(0)\), and let \(M(u)=\langle\sigma_0\rangle_{\beta_c,u}^{\mathrm f}\) be the canonical infinite free magnetization. The original critical zero-field state is the one already fixed in this unit. For \(\beta<\beta_c\), put \(G_\beta(x)=\langle\sigma_0\sigma_x\rangle_{\beta,0}^{\mathrm f}\) and \(\chi(\beta)=\sum_xG_\beta(x)\).

## 2. A general conditional exponent interface

Assume that for some \(0<e<1\), \(s>0\), and positive finite \(C_m,C_\chi,u_0,\delta_0\),
\[
 M(u)\le C_m u^e\quad(0<u\le u_0),\qquad
 \chi(\beta_c-\delta)\le C_\chi\delta^{-s}
       \quad(0<\delta\le\delta_0).
 \tag{RWB2}
\]
Decrease \(\delta_0\), if necessary, so that \(\delta_0\le\beta_c/2\). The susceptibility bound concerns the actual subcritical infinite free state. These two inequalities are hypotheses of the general theorem, not conclusions drawn from GKS alone.

Define
\[
 p=\frac{e}{s(1-e)},\qquad
 r=\frac1{s(1-e)}=p+\frac1s,\qquad er=p.
 \tag{RWB3}
\]

**Theorem RWB-A.** Under RWB2 there is a finite constant \(C\), depending only on the stated inputs and the original model, such that
\[
 \boxed{\quad a_R\le C R^{-p}\qquad\text{for every real }R\ge1.\quad}
 \tag{RWB4}
\]
There is no restriction \(p<2\) in this general statement. The contraction constant below is chosen in terms of \(p\), so its dyadic factor is controlled even for large \(p\). No Gaussian hypothesis enters.

## 3. The precise finite-boundary input

For a finite \(S\ni0\), define the EGPS version of the boundary flux
\[
 \varphi_\beta(S)=
 \beta\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
           \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{S,\beta,0}.
 \tag{RWB5}
\]
Its coefficient is \(\beta\), not \(\tanh\beta\). This convention is kept throughout the proof.

We use the following interior instance of **EGPS Lemma 2.10**, restated and proved as Lemma 5.10. Suppose \(m\ge1\), \(S\subseteq\Omega_{m-1}\) contains 0, \(J_e=\beta>0\) on every internal edge of \(\Omega_m\), all other \(J_e\ge0\), \(\Lambda\supseteq\Omega_{2m}\) is finite, and \(u\ge0\). Then
\[
 0\le
 \langle\sigma_0\rangle^+_{\Lambda,J,u}
 -\langle\sigma_0\rangle^{\mathrm f}_{\Lambda,J,u}
 \le
 \varphi_\beta(S)
       \max_{x\in\partial^{\rm ext}S}
                  \langle\sigma_x\rangle^+_{\Lambda,J,u}.
 \tag{RWB6}
\]
The actual exterior field for the plus law is
\(b_x=\sum_{y\notin\Lambda,\ y\sim x}J_{xy}\).
It is not an unweighted neighbor count. Every edge crossing this particular \(S\) has both endpoints in \(\Omega_m\), and therefore coefficient \(\beta\).

Here is the source proof mechanism at precisely this scope. In the finite random-current backbone expansion, compare fields \(u\) and \(u+b\) by splitting each ghost edge into its original field and its nonnegative increment. Domain monotonicity of the fixed-backbone weight bounds the magnetization difference by the total weight of backbones ending at the ghost through a boundary-field increment. Such a path must first leave \(S\) through an edge \(xy\), \(x\in S,y\notin S\). Factor its prefix, this edge and its remaining backbone. The edge weight is at most \(J_{xy}=\beta\); deleting edges outside \(S\), including its ghost edges, bounds the sum of prefixes by the zero-field free \(\langle\sigma_0\sigma_x\rangle_{S,\beta,0}^{\mathrm f}\). The remaining backbone sum is at most the original finite plus magnetization at \(y\), by positive-coupling monotonicity. Summing the exit edges proves RWB6.

Thus this is the general finite inhomogeneous statement of the primary lemma, with its actual boundary coefficients restored explicitly. The source's homogeneous \(\beta\) shorthand in its proof does not change the exterior coefficients in RWB1. Its backbone weights, deletion/concatenation properties, and ghost-field comparison are supplied by EGPS Section 5.2, especially (5.12), (5.15)–(5.17) and Lemma 5.8. We do not assert that RWB6 follows from a product or independent FK law. The high-dimensional Lemma 2.15 and Theorem 2.21 of that paper are not premises here.

## 4. A small flux set from the actual susceptibility

Let \(m\ge1\) be an integer and \(\beta<\beta_c\) have finite susceptibility. Free-domain monotonicity and nonnegativity give
\[
 \begin{split}
 \sum_{j=0}^{m-1}\varphi_\beta(\Omega_j)
 &\le 6\beta\sum_{|x|_\infty\le m-1}G_\beta(x)
 \le 6\beta\chi(\beta),\\
 \min_{0\le j<m}\varphi_\beta(\Omega_j)
 &\le \frac{6\beta\chi(\beta)}m .
 \end{split}
 \tag{RWB7}
\]
Indeed a fixed vertex \(x\) can occur in an outgoing boundary edge of \(\Omega_j\) only at \(j=|x|_\infty\). At that radius it has at most six outgoing neighbors. This also includes \(x=0,j=0\). There is no independence assumption or continuum approximation in this shell sum.

Consequently, for an even integer \(n\), if
\[
 \frac{12\beta_c\chi(\beta)}n\le\vartheta,
 \tag{RWB8}
\]
some \(S=\Omega_j\subseteq\Omega_{n/2-1}\) has \(\varphi_\beta(S)\le\vartheta\). This is the entire replacement for EGPS's dimension-specific correlation-length input.

## 5. Constants, field extension and the induction base

First extend the field bound to every \(u\ge0\). Since \(M(u)\le1\), enlarging its constant to
\[
 \overline C_m=\max\{1,C_m,u_0^{-e}\}
 \quad\text{gives}\quad M(u)\le\overline C_m u^e\quad(u>0).
 \tag{RWB9}
\]
This also explains why large initial dyadic fields cause no difficulty.

Fix, in this order,
\[
 \vartheta=2^{-p-2},\qquad
 D\ge\max\left\{1,
       \left(\frac{12\beta_cC_\chi}{\vartheta}\right)^{1/s}\right\},
 \qquad K=2^{p+1}\overline C_m .
 \tag{RWB10}
\]
Choose a dyadic integer \(N_0=2^{k_0}\ge2\) large enough that
\(D N_0^{-1/s}\le\delta_0\).
For dyadic \(n\ge2N_0\), and only where it is needed, set
\[
 \delta_n=D n^{-1/s},\qquad \beta_n=\beta_c-\delta_n.
 \quad\text{Then}\quad
 \beta_n\in[\beta_c/2,\beta_c),\qquad
 \chi(\beta_n)\le C_\chi D^{-s}n .
 \tag{RWB11}
\]
RWB7–10 produce \(S_n\subseteq\Omega_{n/2-1}\) with
\(\varphi_{\beta_n}(S_n)\le\vartheta\).
No negative or nonphysical value of \(\beta_n\) is used at a small radius.

For all dyadic \(n\ge1\), put
\[
 u_n=A n^{-r},
 \tag{RWB12}
\]
where \(A\ge1\) is chosen once, sufficiently large that
\[
 K A^e\ge N_0^p,\qquad
 A^{1-e}\ge
       \frac{6D K 2^p}{\,2^r-1\,}.
 \tag{RWB13}
\]
Such a finite \(A\) exists because \(e>0\), \(1-e>0\) and \(r>0\). Constants may depend on \(e,s\) and the original bounds; no uniformity as \(e\downarrow0\) or \(e\uparrow1\) is asserted.

The induction assertion is
\[
 M_n^+(u_n)\le K A^e n^{-p}.
 \tag{RWB14}
\]
For every dyadic \(1\le n\le N_0\),
\[
 M_n^+(u_n)\le1\le K A^e n^{-p}.
 \tag{RWB15}
\]
This is the complete base case, independent of any temperature shift at these radii.

## 6. The finite temperature/field interpolation and closure

Assume RWB14 holds at \(m=n/2\), with \(n\ge2N_0\) dyadic. Let \(J^{(n)}\) equal \(\beta_n\) on \(E(\Omega_m)\) and \(\beta_c\) on every other physical bond. In particular the bonds crossing the inner box and the boundary bonds of \(\Omega_n\) retain \(\beta_c\).

For \(t\in[0,\delta_n]\), interpolate only the internal inner-box bonds and the uniform field:
\[
 J_e(t)=
 \begin{cases}\beta_n+t,&e\in E(\Omega_m),\\
 \beta_c,&e\notin E(\Omega_m),\end{cases}
 \qquad
 u(t)=u_m-t\,\frac{u_m-u_n}{\delta_n}.
 \tag{RWB16}
\]
In the finite plus law on \(\Omega_n\), the absorbed boundary field remains
\(\beta_c\deg_{\Omega_n^c}(x)\), independent of \(t\).
Write \(m_x(t)=\langle\sigma_x\rangle_t\) and
\(\Gamma_{0x}(t)=\operatorname{Cov}_t(\sigma_0,\sigma_x)\ge0\). Direct differentiation of the normalized finite Gibbs law gives
\[
 \frac{d}{dt}m_0(t)=
 \sum_{xy\in E(\Omega_m)}
       \operatorname{Cov}_t(\sigma_0,\sigma_x\sigma_y)
 -\frac{u_m-u_n}{\delta_n}
       \sum_{x\in\Omega_n}\Gamma_{0x}(t).
 \tag{RWB17}
\]
There is no differentiated bond across the inner-box boundary, and no derivative of the outer plus-boundary field.

GHS, with all fields and couplings nonnegative, gives
\[
 \operatorname{Cov}_t(\sigma_0,\sigma_x\sigma_y)
 \le \Gamma_{0x}(t)m_y(t)+\Gamma_{0y}(t)m_x(t).
 \tag{RWB18}
\]
Repeated occurrences of a spin, including \(x=0\) or \(y=0\), are included in this inequality. Monotonicity in field and couplings, followed by plus-domain monotonicity, yields for \(x\in\Omega_m\)
\[
 m_x(t)\le
 \langle\sigma_x\rangle^+_{\Omega_n,\beta_c,u_m}
 \le M_m^+(u_m).
 \tag{RWB19}
\]
The last comparison uses \(x+\Omega_m\subseteq\Omega_n\). There is no assumption of translation invariance of the inhomogeneous finite state.

Each vertex of \(E(\Omega_m)\) has degree at most six. Combining RWB17–19, and retaining the nonpositive contribution from \(\Omega_n\setminus\Omega_m\) before dropping it, gives
\[
 \frac{d}{dt}m_0(t)\le
 \left(6M_m^+(u_m)-\frac{u_m-u_n}{\delta_n}\right)
       \sum_{x\in\Omega_m}\Gamma_{0x}(t).
 \tag{RWB20}
\]
The factor six counts incidences of unordered internal bonds; it is not a doubled Hamiltonian coefficient. The interpolation is decreasing because
\[
 \frac{u_m-u_n}{\delta_n}
  =\frac{A(2^r-1)}D\,n^{-p}
  \ge6K A^e2^p n^{-p}
  \ge6M_m^+(u_m).
 \tag{RWB21}
\]
The equality uses \(r-1/s=p\), the first inequality is RWB13, and the second is precisely the induction hypothesis.

Decompose the target into three actual finite-state quantities:
\[
 \begin{split}
 M_n^+(u_n)
 &=\big(M_n^+(u_n)
       -\langle\sigma_0\rangle^+_{\Omega_n,J^{(n)},u_m}\big)\\
 &\quad+\big(\langle\sigma_0\rangle^+_{\Omega_n,J^{(n)},u_m}
       -\langle\sigma_0\rangle^{\mathrm f}_{\Omega_n,J^{(n)},u_m}\big)
       +\langle\sigma_0\rangle^{\mathrm f}_{\Omega_n,J^{(n)},u_m}\\
 &=:{\rm I}+{\rm II}+{\rm III}.
 \end{split}
 \tag{RWB22}
\]
RWB20–21 prove \({\rm I}\le0\). Apply RWB6 to \(S_n\):
\[
 {\rm II}\le\vartheta
       \max_{x\in\partial^{\rm ext}S_n}
          \langle\sigma_x\rangle^+_{\Omega_n,J^{(n)},u_m}
 \le\vartheta M_m^+(u_m).
 \tag{RWB23}
\]
Here \(\partial^{\rm ext}S_n\subseteq\Omega_m\), all bonds crossing \(S_n\) have coefficient \(\beta_n\), and the last comparison is the same one as RWB19. Free-domain and bond monotonicity give
\[
 {\rm III}\le M(u_m)\le\overline C_m u_m^e.
 \tag{RWB24}
\]
Taking an increasing free exhaustion in this last comparison is legitimate at the fixed positive field \(u_m\); no radius/field limit is interchanged.

The induction now closes:
\[
 \begin{split}
 M_n^+(u_n)
 &\le\big(\vartheta K+\overline C_m\big)A^e m^{-p}\\
 &=2^p\big(\vartheta K+\overline C_m\big)A^e n^{-p}
 =\frac34 K A^e n^{-p}
 \le K A^e n^{-p}.
 \end{split}
 \tag{RWB25}
\]
Indeed \(2^p\vartheta=1/4\) and \(2^p\overline C_m=K/2\). This proves RWB14 at every dyadic radius. For any real \(R\ge1\), choose dyadic \(n\le R<2n\). Then
\[
 a_R\le a_n\le M_n^+(u_n)
      \le K A^e n^{-p}
      \le2^p K A^e R^{-p}.
 \tag{RWB26}
\]
The graph of a real-radius box is its lattice intersection, so this also pays noninteger radii. Theorem RWB-A is proved.

## 7. The original H2/CWR application and its improvement

Let H2 be exactly the original covariance hypothesis, with fixed \(c>0\), \(1/2<\Delta<1\), and the following limit for every pair of real Schwartz test functions \(f,g\), along all real meshes \(a\downarrow0\):
\[
 \Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 \mu[\Phi_a(f)\Phi_a(g)]
 \longrightarrow
 Q(f,g)=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy .
 \tag{RWB27}
\]
BS7–8 and BS16 already prove from this H2 the all-direction pointwise limit and envelope
\(G(x)\le C(1+|x|)^{-2\Delta}\).
Those are inherited results. H2 is not established in this manuscript.

For
\(\boxed{\,9/14<\Delta<3/4\,}\),
CWR021 Sections 4–5, applied to this envelope, give the original-model bounds RWB2 with
\[
 s_\Delta=\frac{3-2\Delta}{2\Delta},
 \qquad
 e_\Delta=\frac{14\Delta-9}{18\Delta-9}\in(0,1/3).
 \tag{RWB28}
\]
CWR's susceptibility bound is on the subcritical side, with its AF reverse integration already paid there; its field exponent is for the same dimensionless \(u\) used here. We do not reassign those derivations to EGPS or call the original magnetization hypothesis unconditional. Alternatively, one may assume the envelope directly instead of H2.

**Corollary RWB-B.** At the stated conditional scope, Theorem RWB-A yields, for all real \(R\ge1\),
\[
 \boxed{\quad
 a_R\le C_\Delta R^{-p_\Delta},
 \qquad
 p_\Delta=\frac{14\Delta-9}{2(3-2\Delta)},
 \qquad
 r_\Delta=\frac{18\Delta-9}{2(3-2\Delta)} .
 \quad}
 \tag{RWB29}
\]
The algebra follows from \(1-e_\Delta=4\Delta/(18\Delta-9)\). The old CWR bound was \(a_R\le C(\log R/R)^{e_\Delta/2}\) at large \(R\). Here
\[
 p_\Delta>\frac{e_\Delta}{2},\qquad
 \frac{p_\Delta}{e_\Delta/2}
   =\frac{18\Delta-9}{3-2\Delta}>1,\qquad
 0<p_\Delta<\frac12<\Delta .
 \tag{RWB30}
\]
Thus both the power and the absence of a logarithmic loss are improvements of that conditional wired bound. The strict interval is essential: this calculation gives no positive exponent for \(\Delta\le9/14\), and does not include \(\Delta=3/4\). No claim is made that the actual exponent lies in the interval.

For an application that has already bounded its error by \(A_a a_{R(a)}\), this changes its sufficient cost to
\[
 A_a a_{R(a)}\le C A_a R(a)^{-p_\Delta};
 \quad A_a\le C a^{-\Delta},\ R(a)\ge a^{-b}
 \ \Longrightarrow\
 A_a a_{R(a)}\le C a^{b p_\Delta-\Delta}.
 \tag{RWB31}
\]
It vanishes if \(b>\Delta/p_\Delta>1\). This is only substitution into an already paid amplitude estimate. It does not prove a new nontrivial error for a particular odd linear observable, and failure of this sufficient bound does not prove failure of its actual error. A buffer of lattice order \(a^{-1}\) is still unpaid.

## 8. Why this does not yet pay the magnetic-pressure obstruction

The finite GHS bound can be proved without changing the original state. Absorb the actual plus boundary of \(\Omega_R\) into nonnegative fields \(b_x=\beta_c\deg_{\Omega_R^c}(x)\). Along a uniform field increment,
\(\partial_uM_R^+(u)=\sum_x\operatorname{Cov}_{b+u}(\sigma_0,\sigma_x)\).
GHS makes each covariance nonincreasing as nonnegative fields are added, so the envelope and free-domain monotonicity give
\[
 M(u)\le M_R^+(u)
 \le a_R+u\sum_{x\in\Omega_R}
                 \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{\Omega_R,\beta_c,0}
 \le a_R+C u R^{3-2\Delta},\qquad R\ge1.
 \tag{RWB32}
\]
The first inequality is the plus-boundary upper comparison for the original infinite state. The finite initial mean is \(a_R\), not zero. This is the same boundary issue made explicit by CGN's two-dimensional upper proof and its Remark 2.3; its planar RSW input is not available as an input here.

Write \(d_\Delta=3-2\Delta\). Substituting the improved RWB29 and choosing an integer \(R\asymp u^{-1/(d_\Delta+p_\Delta)}\) gives only
\[
 M(u)\le C u^{\,p_\Delta/(d_\Delta+p_\Delta)},\qquad
 \frac{p_\Delta}{d_\Delta+p_\Delta}<e_\Delta .
 \tag{RWB33}
\]
For the last inequality use \(p_\Delta=e_\Delta/[s_\Delta(1-e_\Delta)]\) and \(s_\Delta d_\Delta=d_\Delta^2/(2\Delta)>1\). Thus this feedback does not improve the existing full-space field exponent.

For clarity, the desired extra hypothesis would be
\[
 M(u)\le C u^{q_*}\quad(0<u\le u_*),\qquad
 q_*=\frac{\Delta}{3-\Delta}.
 \tag{RWB34}
\]
It would indeed rule out a nondegenerate Gaussian bulk coordinate at the prescribed normalization. Fix nonzero \(f\ge0\) in \(C_c^\infty\), \(t>0\), \(X_a=\Phi_a(f)\), \(S_a=\{x:f(ax)>0\}\), and \(b_a=c t\|f\|_\infty a^{3-\Delta}\). In a finite free box containing \(S_a\), increase nonnegative source fields first to \(b_a\mathbf1_{S_a}\). Differentiating the log partition ratio along \(v\mathbf1_{S_a}\), every spin mean is bounded by the infinite original homogeneous \(M(v)\), by GKS and free exhaustion. At each fixed \(a,t\), the source is finite, so the zero-field free-volume limit passes its bounded exponential. Therefore
\[
 \log\mu e^{tX_a}
 \le |S_a|\int_0^{b_a}M(v)\,dv
 \le C_f t^{\,1+q_*},
 \qquad\text{for all sufficiently small }a.
 \tag{RWB35}
\]
Here \(|S_a|\le C_fa^{-3}\) and
\((3-\Delta)(1+q_*)=3\) cancel the mesh powers exactly. The upper-field constant is needed only at small \(b_a\), which holds for each fixed \(t\).

If \(X_a\) converged in law to a centered Gaussian \(Z\) of variance \(Q(f,f)>0\), the nonnegative continuous function \(e^{tx}\) and Portmanteau would give
\[
 \frac12Q(f,f)t^2
 =\log E e^{tZ}
 \le\liminf_{a\downarrow0}\log\mu e^{tX_a}
 \le C_f t^{\,3/(3-\Delta)} .
 \tag{RWB36}
\]
One-sided transfer needs no additional exponential uniform integrability. Since \(3/(3-\Delta)<2\), choosing a large but fixed \(t\) contradicts RWB36. There is no growing macroscopic box or plane-conditioning limit in this implication.

The extra field bound RWB34 is not proved by RWB-A or RWB-B. In the strict CWR window,
\[
 q_*-e_\Delta
 =\frac{(3-4\Delta)(9-8\Delta)}
        {(3-\Delta)(18\Delta-9)}>0,\qquad
 (3-\Delta)e_\Delta-\Delta
 =-\frac{(3-4\Delta)(9-8\Delta)}{18\Delta-9}<0 .
 \tag{RWB37}
\]
Using \(e_\Delta\) in RWB35 therefore leaves a divergent mesh factor. The stronger wired bound is a usable conditional boundary improvement, not a proof of this pressure obstruction or of the original non-Gaussianity.

## 9. Sources, novelty and the remaining target

- **EGPS**, [One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1): the dimension-independent finite Lemma 2.10/Lemma 5.10, its backbone proof and the temperature/field interpolation in Section 3.2.2 are the source of the method. We cite this fixed version, not a claim about the latest version. We replace its high-dimensional small-flux input by the proof in Section 4, allow arbitrary \(e,s\) through the explicit contraction choice, and apply it to the existing CWR powers. The full-space mean-field **lower** bound or high-dimensional **upper** bound in EGPS is not used as a three-dimensional input.
- **CWR021**, [conditional-wired-boundary-rate.md](conditional-wired-boundary-rate.md), Sections 4–5: the original subcritical susceptibility and critical-field powers, at exactly \(9/14<\Delta<3/4\). Its complete original review and real author acceptance retain their own historical scopes; they do not supply this manuscript's pending new review.
- **BS010**, [boundary-screening.md](boundary-screening.md), Sections 2–4, especially BS7–8 and BS16: original full-real-mesh H2 implies the lattice envelope. No new proof of H2, scaling-law existence, or exponent identification is claimed.
- **CGN**, [The Ising magnetization exponent on \(\mathbb Z^2\) is \(1/15\), arXiv:1205.6612](https://arxiv.org/pdf/1205.6612), the accessed PDF marked v4: its complete Section 2 upper argument identifies the additional plus-block/RSW input in two dimensions and warns against a false zero initial mean. It is scope calibration, not a three-dimensional theorem premise.

All new mathematics here was derived by hand. The companion handoff records exact source versions, actor-specific reading ranges, document identities and the pending review state. There is no repository-wide priority claim.

No actual critical exponent, original H2 convergence, field-bound RWB34, positive normalized deletion-minus-compensation response, or Gaussian exclusion is proved. Fixed normalization, all-real-mesh full Schwartz convergence, the complete OS requirements and full Möbius covariance remain parts of the **OPEN** original problem. The separate exact reflection-cavity observation and any partial-parity extension of FRC035 are not premises or results of this manuscript.
