# Actual odd magnetic sources, Lee–Yang counts and a Poisson-pair comparison

**Unit Ising 3.3.9; batch 12. Author: root / Lacia. Date: 2026-10-09 UTC.**
Author manuscript; a complete nonauthor review is required before acceptance.

This note keeps the actual field-dependent normalization and the ghost-edge marginal of a real sourceless Ising current. It proves a quadratic-cost removal of repeated ghost occupation, a Lee–Yang factorization for the remaining odd-source count, and a comparison of its complete spatial point process with a Poisson process of correlated pairs. The latter comparison costs the original magnetic pressure deficit, hence the original fourth defect. It is a reduction with an independently vanishing microscopic error; it does not supply a positive fourth amplitude.

The Poisson pairs below are a comparison distribution built from the same zero-field two-point function. They are not independently sampled physical current paths. The independent Bernoulli representation concerns a count, not the spatial locations or physical edges. Neither replacement is made inside a connectivity event without a further argument.

## 1. Actual finite law and normalization

Let H be a finite free pair-Ising graph, with finite couplings J_e≥0 and zero external field. Put
\[
 G_H(A)=E_{H,0}\prod_{x\in A}\sigma_x,\qquad
 G_H(\varnothing)=1,\qquad G_{xy}=E_{H,0}\sigma_x\sigma_y.
 \tag{OSG1}
\]
Odd-set moments vanish. An ordered list of repeated labels always means the spin product with its actual multiplicities, equivalently its parity-reduced set. All even moments are nonnegative by GKS.

Choose a deterministic nonnegative vector a, and set
\[
 X=\sum_xa_x\sigma_x,\quad v=E_0X^2,\quad
 D=3v^2-E_0X^4,\quad L(t)=E_0e^{tX},\quad
 p(t)=\log L(t),\quad b_x=t a_x,\quad
 q(b)=\sum_xb_x^2,\qquad t\ge0 .
 \tag{OSG2}
\]
The denominator used in a may be the original infinite-source variance; v need not equal one. A zero vector is allowed, with all ensuing laws concentrated at zero. For a nonzero vector, v>0.

Fields b_x are the coefficients in the Gibbs exponent, without another factor of β. Add one ghost vertex g and edges xg of coupling b_x. Sample the **sourceless current** on this enlarged finite graph; its weight is the product of J_e^{n_e}/n_e! and b_x^{n_{xg}}/n_{xg}!. Write
\[
 n_x=n_{xg},\quad \eta=\sum_x n_x\delta_x,\quad
 A(n)=\{x:n_x\text{ is odd}\},\quad
 \eta^{\rm o}=\sum_{x\in A(n)}\delta_x,\quad J=|\eta| .
\]
The ghost parity makes J even. Summing its physical-edge current exactly gives
\[
 \boxed{\quad
 {\mathbb Q}_b(n)=
 \frac{G_H(A(n))}{L(t)}\prod_x\frac{b_x^{n_x}}{n_x!}.
 \quad} \tag{OSG3}
\]
Indeed the physical boundary is A(n); its partition divided by the zero-source physical partition is G_H(A(n)). Summation over every n is E_0exp(Σb_xσ_x)=L(t). Thus this is an actual ghost marginal, not a new magnetic Gibbs law or a changed source prior.

Set u_x=tanh b_x, C(b)=∏_x cosh b_x, and
\[
 \Xi_H(u)=\sum_{\substack{A\subset H\\ |A|\ {\rm even}}}
                    G_H(A)\prod_{x\in A}u_x .
\]
Then
\[
 L(t)=C(b)\Xi_H(u),\qquad
 \boxed{\quad
 {\mathbb P}_b^{\rm o}(A)=
 \frac{G_H(A)\prod_{x\in A}u_x}{\Xi_H(u)} .
 \quad} \tag{OSG4}
\]
Conditionally on A, the n_x are independent Poisson series conditioned on their specified even or odd parity; the Poisson exponential factors cancel from those conditional series. This conditional independence is not independence of the odd set A.

## 2. Repeated occupation has an exact quadratic budget

For the actual marginal OSG3 and every x,
\[
 E_{\mathbb Q_b}(n_x)_2=b_x^2,\qquad
 E_{\mathbb Q_b}n_x=b_x E_{H,b}\sigma_x ,
 \qquad (m)_2=m(m-1).
 \tag{OSG5}
\]
These follow by differentiating the actual normalizer twice or once: ∂_{b_x}² E_0e^{Σbσ}=E_0e^{Σbσ}, since σ_x²=1. At b_x=0 both statements hold directly.

Let R_b be the event that some n_x≥2. On its complement η=η^o. Since 1_{\{n_x≥2\}}≤(n_x)_2/2 and n_x−(n_x mod 2)≤(n_x)_2,
\[
 \boxed{\quad
 {\mathbb Q}_b(R_b)\le q(b)/2,\quad
 E_{\mathbb Q_b}(J-|\eta^{\rm o}|)\le q(b),\quad
 d_{\rm TV}({\cal L}(\eta),{\cal L}(\eta^{\rm o}))\le q(b)/2 .
 \quad} \tag{OSG6}
\]
Total variation means sup over events, or one half of the L¹ density distance. The coupling is the parity map of the already sampled current. There is no outer-volume factor and no replacement of q by ||b||₁.

There is also a useful complex generating-functional estimate. If |z_x|≤R with R≥1, then
\[
 \left|
 E\prod_xz_x^{n_x}-E\prod_xz_x^{1_{\{x\in A\}}}
 \right|
 \le R^2q(b)\frac{L(Rt)}{L(t)}
 \le R^2q(b)e^{R^2vt^2/2}.
 \tag{OSG7}
\]
To prove the first bound, the difference vanishes off R_b and has modulus at most 2R^J on R_b. The exact differentiated identity is
E[(n_x)_2R^J]=R²b_x²L(Rt)/L(t); use the union bound as in OSG6. The final inequality is the old positive-source Gaussian domination and L(t)≥1.

The polynomial with constant term one,
\[
 P_b(z)=\Xi_H(z\,\tanh b),
\]
therefore satisfies
\[
 \boxed{\quad
 \sup_{|z|\le R}|P_b(z)-L(tz)|
 \le (R^2+\tfrac12)q(b)e^{R^2vt^2/2},\qquad R\ge1 .
 \quad} \tag{OSG8}
\]
Here E z^J=L(tz)/L(t), E z^{|\eta^o|}=P_b(z)/P_b(1), and P_b(1)=L(t)/C(b). Multiply OSG7 by L(t)/C(b), and use
0≤1−C(b)^{-1}≤log C(b)≤q(b)/2 together with |L(tz)|≤L(Rt).
This is a comparison of entire functions at the same actual field and source.

For each fixed k and T, Cauchy's estimate for the two count generating functions on |z|≤2 gives
\[
 \sup_{0\le t\le T}
 |EJ^k-E|\eta^{\rm o}|^k|\le C_{k,T,v_*}\,q(b)
 \quad\text{whenever }v\le v_* .
 \tag{OSG9}
\]
For factorial moments, differentiate at z=1 in its radius-one disk and use OSG7; ordinary moments are finite sums of factorial moments. Uniform count moments follow from E r^J=L(rt)/L(t)≤exp(r²vt²/2), r≥1. Thus OSG9 also controls the difference of the two count variances. It is not obtained from TV alone for an unbounded count.

## 3. The actual odd-source count has a Lee–Yang factorization

For any finite nonnegative u, the even polynomial
\[
 P_u(z)=E_0\prod_x(1+z u_x\sigma_x)=\Xi_H(zu)
\]
has only imaginary zeros. This is an elementary Cayley consequence of the classical **multivariate** Lee–Yang theorem, not a new Lee–Yang theorem.

For strictly positive u_x and Re z>0, put
r_x=(1−z u_x)/(1+z u_x). Then |r_x|<1 and 1+z u_x≠0. The polynomial identity
\[
 P_u(z)=\frac{\prod_x(1+z u_x)}{Z_H(0)}
 \sum_\sigma e^{\sum_eJ_e\sigma_{e_-}\sigma_{e_+}}
                       \prod_{\{x:\sigma_x=-1\}}r_x
 \tag{OSG10}
\]
reduces nonvanishing to the Lee–Yang polydisk property. A vanishing r_x pins that spin to +; integrating those pins leaves a ferromagnetic graph and adds nonnegative real fields to the remaining strictly positive-real-part fields, so those exceptional points also do not vanish. Equivalently the usual polydisk theorem already includes zero activities. Zero u_x are obtained by strictly positive approximation and the one-variable Hurwitz theorem; P_u(0)=1 excludes an identically zero limit. Global spin flip makes P_u even, so the left half-plane follows as well.

Write its factorization, including possible degree zero, as
\[
 P_u(z)=\prod_{\ell=1}^{m}(1+\gamma_\ell z^2),
 \quad \gamma_\ell>0,\quad m\le \lfloor|\{u_x>0\}|/2\rfloor .
\]
At u=tanh b this proves the exact marginal statement
\[
 \boxed{\quad
 K^{\rm o}:=|A|/2\ \buildrel d\over=\ 
 \sum_{\ell=1}^{m}{\rm Bernoulli}
            \left(\frac{\gamma_\ell}{1+\gamma_\ell}\right)
 \quad} \tag{OSG11}
\]
with independent Bernoulli variables on a comparison space. It follows simply by factoring
E s^{K^o}=P_u(√s)/P_u(1); this is a polynomial in s and requires no choice of square-root branch. In particular
\[
 0\le E K^{\rm o}-\operatorname{Var}K^{\rm o}
 =\sum_\ell\left(\frac{\gamma_\ell}{1+\gamma_\ell}\right)^2 .
 \tag{OSG12}
\]
Neither the individual odd-source indicators nor their positions are asserted independent or negatively associated. For two coupled spins the only nonempty odd set contains both vertices, which already shows the distinction.

The required primary contract is the usual finite ferromagnetic multivariate Lee–Yang theorem. It is explicitly stated in Barry Simon, arXiv:2111.00650v1, §3 equations (3.1)–(3.4), the spin-one-half discussion and Theorem 3.1, crediting Lee–Yang, Newman and Lieb–Sokal. The sign of the field in that paper is immaterial here by simultaneous spin flip; its ordered-pair interaction convention is matched by J_{xy}/2. This unit already used the same multivariate contract in FS7–FS9. Root freshly read the model and theorem range and supplied OSG10's application; a new full proof of the classic Lee–Yang theorem is not claimed.

## 4. The original zero spectrum counts all insertions

The retained bounded-source Lee–Yang product is
\[
 L(z)=\prod_j(1+\lambda_j z^2),\quad
 \lambda_j>0,\quad \sum_j\lambda_j=v/2,\quad
 D=12\sum_j\lambda_j^2 .
 \tag{OSG13}
\]
At a fixed bounded source there is no quadratic Gaussian exponential; all zeros are counted with multiplicity. This is the already proved MS10.8 contract, with the actual denominator v retained.

The full insertion count K=J/2 has generating function L(t√s)/L(t). Therefore
\[
 K\ \buildrel d\over=\
 \sum_j {\rm Bernoulli}(p_j(t)),\qquad
 p_j(t)=\frac{t^2\lambda_j}{1+t^2\lambda_j}.
 \tag{OSG14}
\]
The sum of the Bernoulli means is finite, at most vt²/2. Infinite products and the almost surely finite sum are thus legitimate. This is another count representation, not an independent spatial-source representation. The γ zeros of OSG11 and λ zeros of OSG13 are different finite-scale objects.

Directly,
\[
 E K=\tfrac12t p'(t),\quad
 \operatorname{Var}K=\tfrac14[t p'(t)+t^2p''(t)],\quad
 E K-\operatorname{Var}K
 =\sum_jp_j(t)^2 ,
\]
\[
 \frac{t^4D}{12(1+vt^2/2)^2}
 \le E K-\operatorname{Var}K
 \le \frac{t^4D}{12}.
 \tag{OSG15}
\]
Use λ_j≤v/2 for the lower bound. Combining OSG9 and OSG15 proves, uniformly on bounded t intervals and bounded v,
\[
 \left|E K^{\rm o}-\operatorname{Var}K^{\rm o}
                    -\sum_jp_j(t)^2\right|\le C_T q(b).
 \tag{OSG16}
\]
Thus a positive uniform sub-Poisson dispersion of the **actual odd pair count**, exceeding its paid quadratic error, would be a fourth-amplitude certificate. OSG12 alone gives no such lower bound.

## 5. A full spatial Poisson-pair reference

For every even ordered label list, including repetitions, let
\[
 W(x_1,\ldots,x_{2k})
 =\sum_{\mathcal P\ {\rm pairing}}\prod_{\{i,j\}\in\mathcal P}G_{x_ix_j}
\]
be its Wick moment. The old zero-field pairing inequality gives
\[
 0\le E_0(\sigma_{x_1}\cdots\sigma_{x_{2k}})
                       \le W(x_1,\ldots,x_{2k}).
 \tag{OSG17}
\]
For distinct labels, apply SR7–SR8 to the first label and induct on k. For repeated labels, remove one equal pair: the Ising product is unchanged, and the Wick sum contains the corresponding G_{xx}=1 term times the smaller Wick sum, with all other terms nonnegative. This proves the repeated-label version without deleting its mass. The underlying pairing inequality is classical two-current switching, already proved and reviewed in this unit; it is not a positive-field connected-moment inequality.

Set
\[
 \Lambda_b=\tfrac12\sum_{x,y}b_xb_yG_{xy}=vt^2/2.
\]
When Λ_b>0, sample a Poisson number of ordered pairs with mean Λ_b, each pair independently distributed as
\[
 \pi_b(x,y)=\frac{b_xb_yG_{xy}}{2\Lambda_b}.
\]
Let η^G put one point at each endpoint of every sampled pair; repeated endpoints are retained. Denote its law by P_b^G. Its generating functional is
\[
 E_{P_b^G}\prod_x z_x^{\eta^G(x)}
 =\exp\!\left[\tfrac12\sum_{x,y}b_xb_yG_{xy}
                                         (z_xz_y-1)\right].
 \tag{OSG18}
\]
Thus its mass at a multiset n is
e^{-Λ_b} W(n)∏_x b_x^{n_x}/n_x!, by expansion of the Gaussian quadratic exponential. W(n) is the Wick moment with those multiplicities. This verifies the orientation and the factor 1/2, including loops x=y.

Let
\[
 \Delta_b=\Lambda_b-\log L(t)\ge0.
\]
At any point with W(n)>0 the actual-to-reference density is
\[
 \frac{d\mathbb Q_b}{dP_b^G}(n)
 = e^{\Delta_b}
       \frac{G_H(A(n))}{W(n)}
 \le e^{\Delta_b}.
 \tag{OSG19}
\]
If W(n)=0, OSG17 also gives zero actual mass there. The quotient in OSG19 lies between zero and one before the exponential factor. Its P_b^G mean is e^{-Δ_b}. Hence P_b^G is the mixture of Q_b with mass e^{-Δ_b} and a residual probability. Equivalently, acceptance with that quotient produces exactly Q_b.

This proves the quantitative spatial statements
\[
 \boxed{\quad
 d_{\rm TV}(\mathbb Q_b,P_b^G)\le1-e^{-\Delta_b},\qquad
 H(\mathbb Q_b\mid P_b^G)\le\Delta_b .
 \quad} \tag{OSG20}
\]
The entropy inequality follows by integrating log(dQ/dP)≤Δ_b under Q; its negative part is integrable since r log r is bounded below and the density has a finite upper bound. The reverse entropy is not asserted finite.

Let \mathsf p be the parity map on point measures. Data processing also gives the exact bound
\[
 H({\mathbb P}_b^{\rm o}\mid \mathsf p_*P_b^G)\le\Delta_b .
 \tag{OSG21}
\]
This comparison uses the parity of a Poisson-pair process. It does not silently replace that parity law by independent sites.

For the complete unprojected Poisson-pair measure, the natural actual coupling OSG6 gives
\[
 \boxed{\quad
 d_{\rm TV}({\mathbb P}_b^{\rm o},P_b^G)
 \le1-e^{-\Delta_b}+q(b)/2
 \le\Delta_b+q(b)/2 .
 \quad} \tag{OSG22}
\]
Both distributions are here viewed on the same space of finite integer-valued point measures. The odd law is supported on simple even sets; the reference can have repeated points. No comparison of physical current edges is a consequence of this bound.

## 6. A two-sided fourth-defect interface and the empty event

The old zero product gives a useful two-sided version of the pressure-deficit budget:
\[
 \boxed{\quad
 \frac{t^4D}{24(1+vt^2/2)}
 \le\Delta_b\le\frac{t^4D}{24}.
 \quad} \tag{OSG23}
\]
For u≥0,
u²/[2(1+u)]≤u−log(1+u)≤u²/2; integrate s/(1+s) on [0,u].
Sum this with u=t²λ_j and use λ_j≤v/2.

Empty configurations have exact probabilities
\[
 Q_b(\eta=0)=L(t)^{-1},\quad
 P_b^{\rm o}(A=\varnothing)=C(b)/L(t),\quad
 P_b^G(\eta^G=0)=e^{-\Lambda_b}.
 \tag{OSG24}
\]
Since C(b)≥1,
\[
 d_{\rm TV}({\mathbb P}_b^{\rm o},P_b^G)
 \ge e^{-\Lambda_b}(e^{\Delta_b}-1)
 \ge
 \frac{e^{-vt^2/2}t^4D}{24(1+vt^2/2)}.
 \tag{OSG25}
\]
This lower bound also holds for the **count alone**:
\[
 \boxed{\quad
 \frac{e^{-vt^2/2}t^4D}{24(1+vt^2/2)}
 \le d_{\rm TV}({\cal L}(K^{\rm o}),{\rm Poisson}(vt^2/2))
 \le \frac{t^4D}{24}+\frac{q(b)}2 .
 \quad} \tag{OSG26}
\]
The upper bound is OSG22 after applying the total-count map. The lower bound is its empty event. No subtraction of q is needed in the lower bound, because parity erasure increases the empty probability.

At v=1, one fixed t>0 and q(b)→0, the following are therefore equivalent along any specified scale family: D→0; convergence of the complete actual odd-source point process in TV to its scale-dependent Poisson-pair reference; and convergence of K^o in TV to Poisson(t²/2). This is quantitative at every finite scale. It selects neither a limiting two-point kernel nor a limiting Ising field.

For example, a measured or proved event difference at least ε in the actual odd-source process and its same-scale reference would yield
D≥24(ε−q/2)_+/t⁴.
The independent remaining task is to prove such a difference. The fact that the odd count is a sum of Bernoulli variables is not that difference: a sequence of many small Bernoulli probabilities can converge to Poisson.

## 7. Actual source-pair activity and spatial intensity

The full insertion ensemble has an exact useful conditional sector:
\[
 Q_b(J=2)=\frac{vt^2}{2L(t)}
                    \ge\frac{vt^2}{2}e^{-vt^2/2}.
 \tag{OSG27}
\]
When v>0 and t>0, condition on J=2 and randomly order the two labels, including a double occurrence. Their law is exactly
\[
 \pi_a(x,y)=a_xa_yG_{xy}/v .
 \tag{OSG28}
\]
Conditionally on those labels, the already sampled physical current has its original boundary {x}△{y}. This follows directly from OSG3 before summing its physical current. In particular OSG28 is the original two-point source prior, not a new uniform root law. Its diagonal mass is Σa_x²/v. The probability of the event J=2 is uniformly positive at fixed t>0 and 0<v_-≤v≤v_+<∞; this pays source activity, not four-current collision or a Binder amplitude.

More generally, for each fixed integer k≥1, v>0 and t>0,
\[
 Q_b(J=2k)=\frac{t^{2k}E_0X^{2k}}{(2k)!\,L(t)}
 \ge \frac{(vt^2)^k}{(2k)!}\,e^{-vt^2/2}.
 \tag{OSG28a}
\]
The lower bound uses Jensen for (X²)^k. Conditional on that count, uniformly ordering all occurrences gives the exact source-list probability
\[
 \frac{\prod_{i=1}^{2k}a_{x_i}\,
          E_0\prod_{i=1}^{2k}\sigma_{x_i}}{E_0X^{2k}},
 \tag{OSG28b}
\]
and the physical current has the original zero-field boundary equal to the parity of the list.

This also yields a complete marked-current comparison for the **odd** sector, in the finite graph. Put E={J=2k} and F={|A|=2k}. Their symmetric difference is contained in R_b; off R_b both point records and the already sampled physical current agree. Append a common uniform ordering of the occurrences there. Each event-restricted law differs by at most Q_b(R_b) on any event, and their masses differ by at most the same quantity. Upon normalization,
\[
 P_b^{\rm o}(|A|=2k)\ge Q_b(J=2k)-q(b)/2,\qquad
 d_{\rm TV}(\mathcal L(\text{ordered odd list, physical current}\mid F),
              \mathcal L(\text{OSG28b list, original current}))
       \le \frac{q(b)}{Q_b(J=2k)}
 \tag{OSG28c}
\]
whenever F has positive probability. Conditional on its odd set, the physical current is exactly the zero-field current with that boundary: the ghost parity weights in OSG4 depend on A but not on its internal edge counts. Thus the first law in OSG28c is the actual field experiment, while the second uses the original moment-weighted source list. For k=1 this is OSG28's two-point prior. No independent vacuum color has been added. For fixed k≥1, t>0 and 0<v_-≤v≤v_+<∞, the positive lower bound in OSG28a and a vanishing q pay this full marked-current comparison uniformly in the finite outer graph. If v=0 or t=0, only the unconditional formulas apply; no conditioning on a zero-probability positive-count sector is intended. This still does not supply an intersection probability between different sampled currents.

GHS applied to the actual positive-field spin measure gives
\[
 0\le E_{H,b}\sigma_x
 =\int_0^1\sum_y b_y
       \operatorname{Cov}_{H,sb}(\sigma_x,\sigma_y)\,ds
 \le \sum_y b_yG_{xy}.
\]
Consequently, for any deterministic set B,
\[
 E_{\mathbb P_b^{\rm o}}|A\cap B|
 \le E_{\mathbb Q_b}\eta(B)
 \le\sum_{x\in B,y} b_xb_yG_{xy},\qquad
 E|A|\le E J\le vt^2 .
 \tag{OSG29}
\]
For v>0, writing π_a^{(1)}(x)=a_xΣ_ya_yG_{xy}/v makes the last spatial bound vt²π_a^{(1)}(B). This controls the true odd-source intensity without treating different marks as independent. Count exponential moments are uniformly bounded at bounded t by the bound following OSG9.

## 8. Original critical scales and limit order

Fix one nonzero f≥0 in C_c^∞(R³), with its full source w_{N,x}=f(x/N), for every sufficiently large **real** N. In the prescribed infinite critical free state put
\[
 V_N=E_0(\sum_xw_{N,x}\sigma_x)^2,\quad
 a_{N,x}=w_{N,x}/\sqrt{V_N},\quad n=\lceil N\rceil,\quad
 \chi_n=\sum_{|z|_\infty\le n}G(z).
\]
The retained, already reviewed original-model inputs CS20–CS22 give
\[
 V_N\asymp_f N^3\chi_n,\quad \chi_n\longrightarrow\infty,\quad
 \sup_x\sum_yw_{N,y}G(x-y)\le C_f\chi_n .
\]
Thus
\[
 \boxed{\quad
 q(b_N)=t^2\sum_xw_{N,x}^2/V_N\le C_ft^2/\chi_n,\qquad
 \pi_{a_N}^{(1)}(x)\le C_fN^{-3}w_{N,x}.
 \quad} \tag{OSG30}
\]
The parity coupling is therefore uniform for 0≤t≤T_N whenever T_N²=o(χ_n), with no dependence on outer volume. It preserves the full spatial record at cost O_f(T_N²/χ_n). For a fixed complex disk |z|≤R, OSG8 tends to zero uniformly over 0≤t≤T_N if T_N²=o(log χ_n). These are different windows; the probability coupling is not promoted to a large-complex-field relative estimate.

The unconditionally vanishing part of OSG22 is exactly C_ft²/χ_n. The rest is D_Nt⁴/24, with
D_N=3−E_0(\sum w_Nσ/\sqrt{V_N})^4.
No positive lower bound or convergence for D_N has been proved. If independent evidence establishes D_NT_N⁴→0, the full Poisson-pair comparison holds throughout any window satisfying also T_N²/χ_n→0. This is a conditional consequence, not a Gaussianity assertion.

The intensity bound OSG29–OSG30 gives E|A|≤t² and a uniform source-scale spatial density budget. Fixed t therefore produces a tight finite number of actual odd source points. OSG27 retains positive two-insertion activity, and the OSG28 diagonal sector tends to zero at rate O_f(χ_n^{-1}). Neither statement bounds the macroscopic meeting of the resulting physical current paths.

Every finite statement also holds in an arbitrary actual finite free subgraph H with 0≤J_e≤β_c and source w_N|_H, keeping the **same** denominator √V_N. Then v_H≤1 and q_H≤C_ft²/χ_n. There is no assertion that v_H is bounded below unless a genuine retained-variance hypothesis supplies it. Comparisons with Poisson(v_Ht²/2), and the exact H two-point pair reference, keep that v_H.

For the original infinite state, first hold N, source and t fixed and exhaust genuine finite free boxes. All finite-source spin moments converge; their field transforms converge locally uniformly by boundedness. The count probabilities in OSG3 converge termwise and their total masses are one. On the countable finite-source multiset space this implies TV convergence (or use finite-count tails bounded by E r^J). The same argument applies to the parity law and the finite pair reference. This constructs their actual limiting marginals and passes all displayed bounds involving these count/source marginals and spin moments before N varies. No full infinite ghost-current disintegration is assumed merely from convergence of this marginal. In particular the full physical-current comparison OSG28c remains a finite-graph theorem here, uniformly applicable to arbitrary finite outer graphs; it is not promoted to an infinite-current statement.

The finite and infinite-state formulas extend to a fixed nonnegative ℓ¹ source by truncating that source after the fixed-source free-volume passage. The magnetic exponential and ∏(1+z u_xσ_x) converge uniformly on every complex disk by their deterministic ℓ¹ tails. Their count measures converge on the countable space of finite multisets; the total expected count is finite. The odd-source generating function is then entire of exponential type at most Σu_x, with imaginary zeros and constant term one, so its paired product has no quadratic factor. OSG11 becomes a countable summable Bernoulli representation, or the zero count if that entire function is constant. The probability, entropy and complex bounds for these source/count marginals remain valid; this tail passage likewise makes no new claim about full infinite physical-current laws. The original-scale estimate OSG30 above is asserted for the displayed compact probe; an extension of that scale estimate requires the corresponding independently paid source-tail and variance comparisons.

## 9. Dependencies, stopped shortcuts and remaining task

The Gaussian/Wick inequality is the old zero-field SR7–SR8 contract, with the repeated-label induction made explicit here. The bounded-source product and its v normalization are MS10.8; the one-sided pressure bound in OSG23 was already used in source-audit equation (8). The Cayley step uses classical multivariate Lee–Yang, with its exact source contract identified in §3. Their classical content is credited rather than claimed as a new theorem.

The present proof does not use the unfinished new two-current spatial-response manuscript. Its author independently identified conditional parity-Poisson structure; coordination reserved its two-current covariance kernel for that author and the count/point-process route here for root. OSG3–OSG30 were derived here directly from the one-current normalizer, the old pairing bound and Lee–Yang.

Root also fully read 3.3.8's fixed-count query-zero-batch-09 main. Its statistic is an importance sampler of an unchanged spin configuration; its Jensen polynomial and Poissonization failure concern that observation channel. The current η here is instead the actual ghost-count marginal of a magnetic current. None of that peer's sampling or root-metric theorem is a premise of this proof. The 3.3.3 IIC meeting manuscripts and 3.3.8 microscopic path-entropy theorem screened this batch do not provide a missing scale or amplitude premise here.

Three tempting conclusions have been excluded by the displayed formulas.

1. A finite expected number of odd points does not make their spatial law independent. The pair reference contains the exact original G, and any remaining dependence is charged through Δ_b.
2. A Poisson-binomial count does not give a non-Poisson lower margin. Such a margin is quantitatively another form of the missing original fourth amplitude after the independent O(χ_n^{-1}) error is removed.
3. The removal of even/repeated occupation is specific to the original diffuse critical normalization. For independent uncoupled spins the odd set of a sourceless current is identically empty while a normalized sum of many spins can Gaussianize; in that example Σa_x²=1, so q(b)=t² does not vanish. It cannot be used as a counterexample to OSG30 or as a critical-amplitude argument.

No new mathematical program, simulation, symbolic enumeration or old checker rerun was used. Exact source and manuscript identities, primary retrieval successes/failures and actual reading scopes are recorded in the handoff.

The full original problem remains OPEN: these scalar and source-point-process theorems establish neither one fixed pure power nor all-real-mesh field convergence, all real Schwartz mixed moments, a positive non-Gaussian witness, complete OS/clustering, smooth separated kernels or full finite-image Möbius covariance.
