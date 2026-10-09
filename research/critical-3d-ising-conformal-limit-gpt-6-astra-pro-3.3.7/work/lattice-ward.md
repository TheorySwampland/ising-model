# Lattice Ward insertion and a local divergence obstruction

Unit: Ising 3.3.7. Batch: 005. Author: lattice_ward.

Status: PASS after [nonauthor review by effective_memory](../msg/lattice-ward-review.md). The original non-Gaussian conformal-limit problem remains open.

## 1. Scope and outcome

The new connection is between a conditional statistical score, the translation quotient of the Boolean local-function algebra, and the contact term of a translation Ward identity. State-dependent conclusions concern the exact zero-field, unit-coupling nearest-neighbor critical free state on \(\mathbb Z^3\). The algebraic obstruction holds at every \(0<\beta<\infty\).

A conditional score gives the exact spatial-difference contact. However, no nonzero affine finite linear displacement multiplier makes this score a pointwise divergence of any translation-covariant finite-range current, even an arbitrary nonlinear one. This does not exclude a stress tensor conserved modulo contact fields or a renormalized continuum tensor.

For the score \(\rho_j\) below, set
\[
 Q_{a,j}(g)=a^{-1}\sum_xg(ax)\rho_j(x).
 \tag{LW1}
\]
For \(F\in C_b^2(\mathbb R^n)\), real Schwartz \(g,f_k\), fixed \(c>0\), and every \(1/2<\Delta<1\), the exact target spin field obeys
\[
 E[Q_{a,j}(g)F(\Phi_a(f_1),\ldots,\Phi_a(f_n))]
 =
 -\sum_k E[\Phi_a(D_j^a(gf_k))\,\partial_kF(\Phi_a(f_1),\ldots,\Phi_a(f_n))]
 +O(a^{2-2\Delta}),
 \tag{LW2}
\]
where \(D_j^ah(u)=[h(u+ae_j)-h(u-ae_j)]/(2a)\). No scaling-limit assumption is used.

The same insertion has a divergent Gaussian contact sector: \(a^{5/2}Q_{a,j}(g)\) converges to a nondegenerate Gaussian for nonzero \(g\). Thus \(Q_{a,j}(g)\) itself is not tight. Correct contact action alone does not provide a random stress divergence.

## 2. Exact contact score

Write
\[
 N_x=\{x\pm e_1,x\pm e_2,x\pm e_3\},\quad
 m_x=\tanh\!\left(\beta\sum_{y\in N_x}\sigma_y\right),\quad
 v_x=1-m_x^2,\quad f_x=\sigma_x-m_x,
\]
and \(v_*=\operatorname{sech}^2(6\beta)>0\). For
\(\delta_xF=[F(\sigma^{x,+})-F(\sigma^{x,-})]/2\), the conditional two-point Gibbs law gives
\[
 E[f_xF]=E[v_x\delta_xF].
 \tag{LW3}
\]
The identity may be multiplied by any bounded function independent of \(\sigma_x\). Define
\[
 s_x=\frac{f_x}{v_x}=\frac{\sigma_x}{1+\sigma_xm_x},\qquad
 A_j(x)=\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\qquad
 \rho_j(x)=s_xA_j(x).
 \tag{LW4}
\]
Then
\[
 \boxed{E[\rho_j(x)F]=E[A_j(x)\delta_xF].}
 \tag{LW5}
\]
This is an identity in the infinite Gibbs state, first for bounded local \(F\) and then whenever the conditional-expectation formula is integrable. In particular \(E\rho_j=0\), and \(\rho_j(x)\) is orthogonal to every observable measurable without \(\sigma_x\).

For pairwise distinct \(x_1,\ldots,x_n\),
\[
 E\!\left[\rho_j(x)\prod_{k=1}^n\sigma_{x_k}\right]
 =
 \sum_{\ell=1}^n{\bf1}_{x=x_\ell}
 E\!\left[
 \frac{\sigma_{x_\ell+e_j}-\sigma_{x_\ell-e_j}}2
 \prod_{k\ne\ell}\sigma_{x_k}
 \right].
 \tag{LW6}
\]
A shifted spin can meet another insertion; the formula uses \(\sigma_y^2=1\) at these lattice contacts. The uncorrected force \(f_xA_j(x)\) produces \(v_xA_j(x)\) on the right; dividing by \(v_x\) removes this extra local insertion.

## 3. Local functions modulo spatial divergence

Every real local function has a unique finite Walsh expansion
\[
 q(\sigma)=\sum_{B\Subset\mathbb Z^3}q_B\sigma_B,\qquad
 \sigma_B=\prod_{x\in B}\sigma_x,\quad\sigma_\varnothing=1.
\]
Let \(\tau_z\sigma_B=\sigma_{B+z}\). The space of local divergences is
\[
 \mathcal D=\left\{\sum_{i=1}^3(\tau_{e_i}-I)J_i:
                  J_i\text{ depends on finitely many spins}\right\}.
 \tag{LW7}
\]

**Lemma 1 (orbit criterion).** A local \(q\) belongs to \(\mathcal D\) if and only if, for every translation orbit \(\mathcal O\) of finite sets including the empty orbit,
\[
 \sum_{B\in\mathcal O}q_B=0.
 \tag{LW8}
\]

**Proof.** Every coordinate difference has zero orbit sum. Conversely, choose a representative \(B_{\mathcal O}\) in each occupied orbit. An orbit sum satisfying LW8 equals
\(\sum_{B\in\mathcal O}q_B(\sigma_B-\sigma_{B_{\mathcal O}})\).
If \(B=B_{\mathcal O}+z\), a finite nearest-neighbor path from \(0\) to \(z\) writes \(\tau_z-I\) as a sum of translates of coordinate differences, including negative steps. Summing the finitely many paths gives finite-range currents. \(\square\)

This algebraic quotient differs from the quotient by fields with zero correlations against distant insertions.

Put \(S_x=\{x\}\cup N_x\), the closed seven-point star. For distinct centers,
\[
 |S_x\cap S_y|\le2.
 \tag{LW9}
\]
At \(\ell^1\) distance one the intersection is \(\{x,y\}\); at distance two it has one or two intermediate sites; at larger distance it is empty. The open stars satisfy the same bound.

## 4. No affine displacement solves the pointwise Noether equation

**Theorem 2.** For \(0<\beta<\infty\) and any finite affine multiplier
\(A=b+\sum_{z\in K}c_z\sigma_z\),
\[
 s_0A\in\mathcal D\quad\Longleftrightarrow\quad A=0.
 \tag{LW10}
\]
In particular there are no finite-range local currents of any degree satisfying
\[
 \rho_j(0)=\sum_i(\tau_{e_i}-I)J_{ij}
 \quad\text{pointwise}.
 \tag{LW11}
\]

**Proof.** Set \(N=N_0\), \(S=\{0\}\cup N\), \(C=\cosh(2\beta)\), and \(t=\tanh(2\beta)\in(0,1)\). The exact expansion is
\[
 s_0=\frac{\sigma_0}{2}
       +\frac{\sigma_0}{2}e^{-2\beta\sigma_0\sum_{u\in N}\sigma_u}
     =\frac{\sigma_0}{2}
       +\frac{C^6}{2}\sum_{B\subset N}
             (-t)^{|B|}\sigma_0^{|B|+1}\sigma_B.
 \tag{LW12}
\]
The degree-seven coefficient on \(S\) is \(k_6=C^6t^6/2>0\). Degree-five coefficients are \(k_4=C^6t^4/2\) on \(\{0\}\cup B\) for \(|B|=4\), and \(-k_5=-C^6t^5/2\) on \(B\subset N\) with \(|B|=5\).

The odd and even parts of \(s_0A\) separately obey LW8. The odd part is \(b s_0\). The degree-seven support is a closed star with unique center by LW9, so its orbit sum \(b k_6\) forces \(b=0\).

If \(z\notin S\), the degree-eight coefficient on \(S\cup\{z\}\) is \(k_6c_z\). Two seven-point stars inside an eight-point set would share at least six points, impossible by LW9. Thus the containing star, its center, and its exceptional point are unique; no other translate cancels this coefficient. Consequently \(c_z=0\) outside \(S\).

Let \(B_*=\sum_{u\in N}c_u\). The degree-six coefficients on \(N\) and \(S\setminus\{u\}\), respectively, are
\[
 k_6c_0-k_5B_*=k_5(tc_0-B_*),
 \tag{LW13}
\]
\[
 k_6c_u+k_4(B_*-c_u)-k_5c_0
   =k_4[(t^2-1)c_u+B_*-tc_0].
 \tag{LW14}
\]
These exhaust degree six. Each support consists of six sites of a closed star. Coincident translates would force the containing stars to share six sites, hence have the same center; then the actual supports coincide. Therefore each displayed coefficient is its orbit sum. LW13 gives \(B_*=tc_0\); LW14 gives \((t^2-1)c_u=0\). All \(c_u\) vanish since \(t<1\), followed by \(c_0=0\). The converse is immediate. \(\square\)

Every function of finitely many Ising spins is a Walsh polynomial. Allowing arbitrary nonlinear descriptions of the current does not enlarge the class. Finite energy also turns an almost-sure identity between fixed local functions into a pointwise identity, since every finite spin pattern has positive probability.

### A periodic three-spin witness

On a periodic cubic torus of side \(L\ge6\), take plus spins except at \(e_1,e_2,-e_2\). For centers with \(A_1\ne0\), all central spins are plus. Their signed multiplicities for the transverse sum \(S_\perp=0,2,4\) are \(-1,2,-1\). The longitudinal spins sum to zero at these centers. Hence
\[
 \sum_x\rho_1(x)
 =-1+\frac2{1+\tanh2\beta}
        -\frac1{1+\tanh4\beta}
 =-\frac12(1-e^{-4\beta})^2<0.
 \tag{LW15}
\]
Every periodic sum of a divergence is zero. For a candidate of larger fixed range, take a larger torus; the same local witness persists. This separately proves the obstruction for \(\rho_1\).

## 5. A strictly positive contact spectrum

Since \(\rho_k(y)\) depends only on \(S_y\), LW5 gives
\[
 E[\rho_j(x)\rho_k(y)]=0\quad\text{when }|x-y|_1>1.
 \tag{LW16}
\]
This is finite-range covariance, not independence. Conditional variance gives
\[
 E\rho_j(x)^2=E[A_j(x)^2/v_x]\le v_*^{-1}.
 \tag{LW17}
\]
For finite real \(h\), therefore,
\[
 E\left(\sum_xh_x\rho_j(x)\right)^2\le7v_*^{-1}\sum_xh_x^2.
 \tag{LW18}
\]

**Theorem 3.** In any nearest-neighbor cubic Ising Gibbs state at finite positive \(\beta\),
\[
 \operatorname{Var}\!\left(\sum_xh_x\rho_j(x)\right)
 \ge\kappa_\rho\sum_xh_x^2,\qquad
 \kappa_\rho=\frac{\sinh^8(2\beta)}{16}v_*^5>0.
 \tag{LW19}
\]

**Proof.** Write \(u=\sigma_{x+e_j}\), \(w=\sigma_{x-e_j}\), and \(R_x=N_x\setminus\{x\pm e_j\}\). If \(u-w\ne0\), then \(u+w=0\), so
\[
 \rho_j(x)=\frac{u-w}{2}\left[
 \sigma_x\cosh^2\!\left(\beta\sum_{z\in R_x}\sigma_z\right)
 -\frac12\sinh\!\left(2\beta\sum_{z\in R_x}\sigma_z\right)
 \right].
 \tag{LW20}
\]
The degree-four coefficient of the cosine-square factor is
\[
 b_4=\tfrac12\sinh^4(2\beta).
 \tag{LW21}
\]
This follows by expanding \((1+\cosh(2\beta\sum_{R_x}\sigma))/2\).

Condition on all odd spins. The even spins are conditionally independent with means \(m_e\), variances \(v_e\ge v_*\), and orthogonal centered products \(\prod_{e\in B}(\sigma_e-m_e)\). At an odd center \(x\), the two degree-five supports in LW20 are \(R_x\cup\{x+e_j\}\) and \(R_x\cup\{x-e_j\}\), with coefficients \(+h_x\sigma_xb_4/2\) and \(-h_x\sigma_xb_4/2\). Centering individual spins preserves these highest-degree coefficients. The hyperbolic-sine term has degree at most four.

No other odd center has either five-point support, because two open stars share at most two sites. A contribution centered at an even site is at most linear in even spins after conditioning. Conditional Bessel therefore gives the lower bound
\[
 \frac{b_4^2}{2}v_*^5\sum_{x\ {\rm odd}}h_x^2
\]
for the unconditional variance. Conditioning on even spins gives the same bound with even-site sum. The variance exceeds both bounds and hence their average, \(b_4^2v_*^5\sum h_x^2/4=\kappa_\rho\sum h_x^2\). \(\square\)

In the critical free state set
\(\Lambda_{jk}=\sum_{|z|_1\le1}E[\rho_j(0)\rho_k(z)]\).
Axis reflections kill off-diagonal entries, and coordinate permutations equate diagonal entries. Thus
\[
 \Lambda_{jk}=\lambda_\rho\delta_{jk},\qquad
 \kappa_\rho\le\lambda_\rho\le7v_*^{-1}.
 \tag{LW22}
\]
Apply LW18--LW19 to large-box indicators and divide by volume to obtain these bounds. The boundary-pair fraction vanishes. This is a positive contact spectrum, not a stress-tensor spectrum.

## 6. Contact scaling and slow-source independence

This section gives a direct conditional-centering proof for the Ward field. General conditional-centering CLTs have statistical antecedents described below. The independently developed effective_memory manuscript is not used as an unreviewed axiom.

The already audited critical uniqueness/tail input is [semigroup-stein.md](semigroup-stein.md), Section 5. It implies covariance decay for bounded local functions: reverse martingale convergence of \(E[B\mid\text{outside a growing box}]\) to \(EB\), followed by Cauchy--Schwarz against any distant local translate, proves this decay uniformly over those translates. No rate is used.

If \(B_x=\tau_xB\) is bounded local, \(\sum_x|w_{a,x}|\le C\), and \(\sup_x|w_{a,x}|\to0\), then
\[
 \left\|\sum_xw_{a,x}(B_x-EB_x)\right\|_2\to0.
 \tag{LW23}
\]
Indeed the covariance sum at distance at most \(R\) is bounded by \(C_R\sup|w|\sum|w|\). The remaining sum is bounded by \((\sum|w|)^2\sup_{|z|>R}|\operatorname{Cov}(B_0,B_z)|\). Send \(a\to0\), then \(R\to\infty\). A finite collection of local functions obeys the same conclusion.

For deterministic real \(\ell^1\) sources \(h^j\), put
\[
 X_h=\sum_{x,j}h_x^j\rho_j(x),\quad b_x=\sum_j|h_x^j|,
 \quad M_\beta=(1-\tanh6\beta)^{-1}.
\]
Since \(|\rho_j|\le M_\beta\) and it is supported on a star,
\[
 |\delta_xX_h|\le M_\beta\sum_{y\in S_x}b_y,\qquad
 E[X_hF]=\sum_{x,j}h_x^jE[A_j(x)\delta_xF].
 \tag{LW24}
\]
For \(\varphi\in C_b^2(\mathbb R)\), the chord between the two values of \(X_h\) yields
\[
 |\delta_x\varphi(X_h)-\varphi'(X_h)\delta_xX_h|
 \le\|\varphi''\|_\infty|\delta_xX_h|^2.
\]
Consequently
\[
 |E[X_h\varphi(X_h)]-E[\Gamma_h\varphi'(X_h)]|
 \le C_\beta\|\varphi''\|_\infty\|b\|_\infty\|b\|_2^2,
 \quad
 \Gamma_h=\sum_{x,y,j,k}h_x^jh_y^kA_j(x)\delta_x\rho_k(y).
 \tag{LW25}
\]
Only \(y\in S_x\) contribute, and \(E\Gamma_h=EX_h^2\). If \(\|b\|_2\) is bounded and \(\|b\|_\infty\to0\), each coefficient family \(h_x^jh_{x+z}^k\) has bounded absolute sum and vanishing maximum. Its accompanying observable is bounded and local. Thus LW23 gives
\[
 \|\Gamma_h-EX_h^2\|_2\to0.
 \tag{LW26}
\]
Using \(\varphi(u)=e^{isu}\), LW25--LW26 give the Gaussian characteristic-function differential equation whenever \(EX_h^2\to V\). Integration from \(s=0\) proves convergence to \(N(0,V)\) along the whole source sequence.

For uniform moment control, group the sum as
\[
 X_h=\sum_x f_x K_x,\qquad
 K_x=\sum_jh_x^jA_j(x)/v_x,\quad |K_x|\le b_x/v_*.
\]
The coefficient \(K_x\) depends only on the opposite parity. Conditional on all odd spins, the even-center summands are independent and centered; each has conditional interval length \(2|K_x|\). The elementary Hoeffding bound gives
\[
 E[e^{tX_{\rm even}}\mid\sigma_{\rm odd}]
 \le\exp\left(\frac{t^2}{2v_*^2}\sum_{x\ {\rm even}}b_x^2\right).
\]
The odd-center sum has the analogous bound. Unconditional Cauchy--Schwarz with \(2t\) yields
\[
 Ee^{tX_h}\le \exp\left(t^2v_*^{-2}\|b\|_2^2\right)
 \qquad(t\in\mathbb R).
 \tag{LW27}
\]
For completeness, the bounded centered-variable exponential estimate follows by convexly majorizing the exponential by its endpoint chord and maximizing the resulting two-point mean-zero expression; its logarithm has second derivative at most one quarter of the squared interval length. Integration twice from zero proves the stated bound. This parity simplification was suggested by root after the author's independent chord proof. At a fixed \(\ell^1\) source all spin sums converge uniformly, justifying finite-support approximation.

For \(h_x^j=a^{3/2}g_j(ax)\) with fixed real Schwartz \(g_j\), finite-range covariance and ordinary Riemann sums imply
\[
 X_h\Longrightarrow
 N\!\left(0,\lambda_\rho\sum_j\int_{\mathbb R^3}g_j(u)^2\,du\right).
 \tag{LW28}
\]
This holds for the full real mesh \(a\downarrow0\). Linear combinations give joint convergence for every finite family of tests and components. LW27 gives convergence of all mixed moments. The limit is three independent white-noise components of intensity \(\lambda_\rho\). The statement here is about all finite families of Schwartz tests of the auxiliary field, not convergence of the spin field or identification of its exponent.

Now let \(Y_a^\ell=\sum_xd_{a,x}^\ell\sigma_x\), for finitely many \(\ell^1\) sources with \(\|d_a^\ell\|_2\to0\). For any Ward source family as above with variance limit \(V\),
\[
 E e^{isX_h+i\sum_\ell t_\ell Y_a^\ell}
 -e^{-Vs^2/2} E e^{i\sum_\ell t_\ell Y_a^\ell}\to0.
 \tag{LW29}
\]
Marginal convergence of \(Y_a\) is not assumed.

To prove it, apply LW24 to the joint exponential. Write \(d_a=\sum_\ell t_\ell d_a^\ell\). Its linear cross term has absolute value at most \(\|b\|_2\|d_a\|_2\). Its chord remainder is at most a locally uniform constant in \(s,t\) times
\[
 \|b\|_\infty(\|b\|_2^2+\|d_a\|_2^2+\|b\|_2\|d_a\|_2),
\]
by LW24 and the seven-point adjacency norm. The remaining term is \(sE[\Gamma_h e^{isX_h+it\cdot Y_a}]\). Replacing \(\Gamma_h\) by \(V\) via LW26 and integrating the first-order differential equation from \(s=0\) proves LW29. Thus any joint limiting spin vector is independent of the Ward white noise. If spin moments are uniformly integrable to every order, Hölder and LW27 give factorization of all joint mixed moments.

For the target deterministic source,
\[
 \|c\,a^{3-\Delta}f(a\cdot)\|_2^2=O(a^{3-2\Delta})\to0
 \quad\text{for }\Delta<3/2.
 \tag{LW30}
\]
This is a source-energy estimate, not a bound on the variance of \(\Phi_a(f)\).

## 7. Translation action and the Boolean remainder

Let \(U=(\Phi_a(f_1),\ldots,\Phi_a(f_n))\) and
\(d_{x,k}=c a^{3-\Delta}f_k(ax)\). The two endpoint vectors at site \(x\) differ by \(2d_x\). For either realized endpoint the chord formula gives
\[
 \delta_xF(U)=\sum_kd_{x,k}\partial_kF(U)+R_x,\qquad
 |R_x|\le\|D^2F\|_\infty|d_x|^2.
 \tag{LW31}
\]
Multiply LW5 by \(a^{-1}g(ax)\) and sum. The error is at most
\[
 \|D^2F\|_\infty c^2a^{5-2\Delta}
       \sum_x|g(ax)|\sum_kf_k(ax)^2
 \le C_{g,f,c}\|D^2F\|_\infty a^{2-2\Delta}.
 \tag{LW32}
\]
The Riemann-sum bound holds uniformly for real \(0<a\le1\), by Schwartz decay. For the leading term, exact summation by parts gives
\[
 a^{-1}\sum_xg(ax)d_{x,k}A_j(x)
       =-\Phi_a(D_j^a(gf_k)).
 \tag{LW33}
\]
Each fixed-mesh sum is absolutely convergent. These equations prove LW2.

The derivative is the scalar pullback action of the local spatial displacement \(g e_j\). It is not a conformal-primary transformation law: no term identifying the anomalous dimension, no trace improvement, and no dilation or special-conformal Ward identity has been derived. If a spin limit permits passage of these cylinder expressions, the right side supplies the translation contact action. The explicit Boolean error vanishes exactly under the question's upper restriction \(\Delta<1\).

On the other hand \(a^{5/2}Q_{a,j}(g)=a^{3/2}\sum_xg(ax)\rho_j(x)\). By LW22 and LW28, for \(g\ne0\),
\[
 a^{5/2}Q_{a,j}(g)\Longrightarrow
 N(0,\lambda_\rho\|g\|_{L^2}^2),\qquad
 \operatorname{Var}Q_{a,j}(g)\sim
       \lambda_\rho a^{-5}\|g\|_{L^2}^2.
 \tag{LW34}
\]
For fixed \(M<\infty\), \(\Pr(|Q_{a,j}(g)|\le M)\to0\): for any \(\varepsilon>0\), eventually \(Ma^{5/2}<\varepsilon\), and the limsup is at most the Gaussian probability of \([-\varepsilon,\varepsilon]\), then tends to zero with \(\varepsilon\). Non-tightness follows from the CLT, not from divergent variance alone.

The large contact sector is independent of every tight limiting target spin vector by LW29--LW30. Its size supplies no positive lower bound on a spin fourth cumulant.

## 8. Failure record and remaining bridge

### No infinitesimal Boolean derivation

A real derivation \(D\) on the local spin algebra satisfies
\(0=D(\sigma_x^2)=2\sigma_xD\sigma_x\), hence \(D\sigma_x=0\) for every \(x\), and \(D=0\). Finite spin permutations yield genuine change-of-variables identities, but not a nonzero infinitesimal Leibniz derivation. LW31 keeps the discrete defect explicitly and LW32 controls it at the target normalization.

### The first uncorrected candidate

The initially explored \(r_j=f_xA_j\) obeys \(E[r_jF]=E[v_xA_j\delta_xF]\). It has an extra contact coefficient. With the four transverse neighbors \(R_x\),
\[
 m_xA_j(x)=A_j(x)\left[
 a_1\sum_{z\in R_x}\sigma_z+
 a_3\sum_{\substack{B\subset R_x\\|B|=3}}\sigma_B\right],\qquad
 a_3=\frac{\tanh4\beta-2\tanh2\beta}{8}
 =-\frac{\tanh^3(2\beta)}{4(1+\tanh^2(2\beta))}<0.
 \tag{LW35}
\]
The quartic supports have unique star center and nonzero orbit sums, so this candidate is also not a finite local divergence. The three-spin witness gives \(\sum_xr_1(x)=8a_3\).

This uncorrected obstruction is dimension-sensitive. In two dimensions there are only two transverse neighbors; the cubic term is absent and \(f_xA_j\) is a quadratic divergence by Lemma 1. In
\((\sigma_{e_j}-\sigma_{-e_j})(\sigma_{e_i}+\sigma_{-e_i})\),
the pair \(\{e_i,e_j\}\) is a translate of \(\{-e_i,-e_j\}\), and \(\{-e_i,e_j\}\) a translate of \(\{e_i,-e_j\}\). They cancel orbitwise. This observation concerns the uncorrected force, not the three-dimensional corrected score in Theorem 2.

### What the obstruction does and does not say

The Ward score is zero in the quotient by distant-correlation null fields. In that quotient it also equals the divergence of the zero current; distant conservation alone cannot identify the correct contact or stress normalization. The pointwise obstruction is not a no-stress-tensor theorem.

A conformal proof still needs a renormalized local tensor with tight mixed distributions and the translation contacts, restoration of rotations beyond cubic symmetry, a trace/improvement argument controlling the virial contribution, and enough regularity to integrate the resulting identities to all permitted Möbius maps. No fixed spin normalization, non-Gaussianity, spin limit, smooth off-diagonal kernel, or special-conformal covariance has been proved here.

## 9. Source and verification record

The new results above are proved from finite-spin algebra, the exact Gibbs specification, and the previously audited critical tail input. Primary-source comparison followed independent formation of the candidate.

1. [semigroup-stein.md](semigroup-stein.md), Section 5, and the self-averaging paragraph after SB23 in [spectral-bridge.md](spectral-bridge.md): exact critical uniqueness/tail consequence. The original source is Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3, as previously audited there. No heat-bath spectral inverse or gap enters.
2. Clément Hongler, Kalle Kytölä, Fredrik Viklund, [Conformal Field Theory at the Lattice Level: Discrete Complex Analysis and Virasoro Structure](https://acris.aalto.fi/ws/portalfiles/portal/89404517/Conformal_Field_Theory_at_the_Lattice_Level.pdf), Communications in Mathematical Physics (2022), DOI 10.1007/s00220-022-04475-x. Read Definition 3.1, Remark 3.2, Definition 3.3 and adjacent discussion, printed pp. 16--17, and the introductory null-field explanation. Their quotient clarified the scope distinction; no planar Virasoro theorem is transferred.
3. Francis Comets and Martin Janžura, [A central limit theorem for conditionally centred random fields with an application to Markov fields](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/central-limit-theorem-for-conditionally-centred-random-fields-with-an-application-to-markov-fields/E4570FD184935C673179BA6CA2A20621), Journal of Applied Probability 35 (1998), 608--621. Read publisher abstract and metadata only. It describes a conditional-centering CLT including phase transitions; the unavailable full proof is not adopted.
4. Nabarun Deb, [Pivotal CLTs for Pseudolikelihood via Conditional Centering in Dependent Random Fields](https://arxiv.org/html/2510.04972v1), arXiv:2510.04972v1, 6 October 2025. Read abstract, Section 1 through the explanation of Theorems 2.1--2.2, and the Comets--Janžura bibliography entry. This is statistical provenance; its general-network theorem and proof are not used.
5. Daniel Dantchev and Michael Krech, [The critical Casimir force and its fluctuations in lattice spin models: exact and Monte Carlo results](https://arxiv.org/pdf/cond-mat/0402238), arXiv:cond-mat/0402238v1. Read Section II through equations 2.1--2.15 and scope discussion. Their anisotropy/correlation-length construction has periodic-slab and scaling inputs; it does not establish LW11 or the requested rigorous continuum tensor. No numerical evidence or correlation-length scaling assumption is adopted.

The focused [exact checker](../check/lattice_ward.py) and its [saved output](../check/lattice_ward.json) passed once. They verify 384 seven-spin score evaluations, 1,152 direction/transverse reductions, exact full rank 26 of the translation-orbit matrix for the affine source basis on the radius-two \(\ell^1\) ball, the three-spin periodic witness at three rational values of \(\tanh\beta\) and two torus sizes, and the two-dimensional uncorrected-force orbit cancellation. The finite rank sample is a calibration, not a replacement for Theorem 2. There is no numerical critical exponent, no \(\beta_c\) estimate, and no repeated large sign search.

