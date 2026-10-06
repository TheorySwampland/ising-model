# The complete-source Gaussian center identity

Research date: 2026-10-06. Author: radial branch of Ising 3.3.2 batch 13. Read checkpoint: `e9edc94d1622c33f8b807ad1bb9c20044298184e`. This is a new scratch manuscript; no repository source or peer unit is changed.

The state is the prescribed infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). Every source label retains its multiplicity. Every scale is a real number. The conclusions below are unconditional in this actual state. The finite source-order theorem only requires the ordinary positive-source Ising current ensemble and its scalar Lee–Yang product.

The new result has two parts. First, the **total list length under the actual surplus-weighted ensemble** has an exact scalar canonical mixture, and is stochastically dominated by four mandatory labels plus twice a Poisson variable. The bound is relative to the surplus mass itself and has no inverse Binder factor. Second, conditioning a complete list on its relative positions separates its common lattice translation as an exact discrete Gaussian. This gives a complete-source center identity for the original signed radial flow and a positive lower bound for its selected-label radius, uniform on bounded positive tilt intervals. The fourth-label endpoint of the radius bound is already known; the new statements keep the entire Taylor ensemble and its exact normalizer.

## 1. The actual surplus probability

Use

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad V_N=E(w_N\cdot\sigma)^2,\qquad f_N=V_N^{-1/2}w_N,\qquad Y_N=f_N\cdot\sigma,
\]
\[
M_N(z)=Ee^{zY_N},\qquad B_N=3-EY_N^4>0,\qquad q_N(x)=|x|^2/N^2,\qquad k_N=\tfrac12\partial_{\log N}\log V_N.
\tag{SW1}
\]

For an even ordered list \(P=(p_1,\ldots,p_m)\), let \(A(P)=\triangle_i\{p_i\}\), and give the list mass

\[
\frac{z^m\prod_i f_N(p_i)\,g_{A(P)}}{m!M_N(z)}.
\]

Conditionally on the list, the currents are \(\mu_0\otimes\mu_{A(P)}\). If \(c_i\) is the number of source occurrences in the total-current component of \(p_i\), the surplus is \(S=\sum_i(c_i-2)\ge0\). Components carry an even number of labels, and selected components have at least two labels. All source sets in the current laws are reduced modulo two; the original list is never reduced. In particular a fourfold repeated source has surplus eight.

The retained complete ordered-pair switching proof gives

\[
D_N(z):=E S=z^2-zM_N'(z)/M_N(z)>0,
\]
\[
d\mathcal R_{N,z}(P,n_0,n_1,i)=\frac{c_i-2}{D_N(z)}\,d\mathcal E_{N,z}(P,n_0,n_1),\qquad 1\le i\le m.
\tag{SW2}
\]

The second formula includes counting measure in the selected index. Let \(I\) denote this selected index and let \(\mathfrak q_N(z)=E_{\mathcal R_{N,z}}q_N(p_I)\). The exact native scale equation is

\[
\partial_{\log N}\log M_N(z)=-D_N(z)[\mathfrak q_N(z)-k_N].
\tag{SW3}
\]

This source law has positive mass only at even \(m\ge4\). It is neither the original even list distribution nor the odd rooted Palm list distribution. The proof below applies specifically to \(\mathcal R_{N,z}\).

All infinite-volume statements in SW2 were established in the retained even-surplus proof by passing finite free boxes for each fixed list, then controlling the complete Taylor and spatial source tails at fixed real \(N,z\). This manuscript uses that already constructed infinite-state ensemble. It does not translate configurations inside a finite free box, or presume a new limit theorem uniform in growing source order.

## 2. Exact source-order generating function

Suppress \(N\) temporarily, keep its source fixed, and set

\[
W(z)=M(z)D(z)=z^2M(z)-zM'(z).
\tag{SW4}
\]

Its Taylor coefficients are nonnegative: by SW2 they are the unnormalized list/current weights multiplied by \(S\). The coefficients below order four vanish. Consequently, for every real \(s\ge0\),

\[
\boxed{E_{\mathcal R_z}s^m=\frac{W(sz)}{W(z)}.}
\tag{SW5}
\]

The equality follows simply by multiplying each complete ordered-list coefficient by \(s^m\). No current law or source normalizer is changed separately. Absolute convergence follows from pairing, or from the scalar expression below.

The retained scalar canonical product has the form

\[
M(z)=e^{\gamma z^2/2}\prod_{j\ge1}(1+p_jz^2/2),\qquad p_j\ge0,\quad \gamma+\sum_jp_j=1.
\tag{SW6}
\]

Zero parameters are omitted. At the actual fixed source, \(B=3\sum_jp_j^2>0\), so at least one parameter remains. Allowing a canonical Gaussian coefficient makes the argument valid on the retained canonical closure as well; it is not an assertion of an independent Gaussian summand in the spin observable. Comparing the variance and differentiating the product give

\[
D(z)=\frac{z^4}{2}\sum_j\frac{p_j^2}{1+p_jz^2/2},\qquad
W(z)=\frac{z^4}{2}e^{\gamma z^2/2}\sum_jp_j^2\prod_{k\ne j}(1+p_kz^2/2).
\tag{SW7}
\]

The sums converge locally uniformly: \(\sum_jp_j\le1\), \(\sum_jp_j^2<\infty\), and each product is bounded by an exponential on every compact complex disk. Thus the differentiated formula and coefficient comparison are legitimate with all canonical indices retained.

### The source-order mixture

Put \(\lambda=z^2/2\), \(u_j=p_j\lambda\), and choose a scalar canonical index \(J\) with probabilities

\[
\omega_j(z)=\frac{p_j^2/(1+u_j)}{\sum_kp_k^2/(1+u_k)}.
\tag{SW8}
\]

Conditionally on \(J=j\), take independent variables

\[
P_0\sim\operatorname{Pois}(\gamma\lambda),\qquad
B_k\sim\operatorname{Bernoulli}\!\left(\frac{u_k}{1+u_k}\right)\quad(k\ne j).
\]

The sum of the Bernoulli variables is almost surely finite because its expected value is at most \(\lambda\sum_kp_k\). Dividing SW7 at \(sz\) by SW7 at \(z\) proves

\[
\boxed{m\ \stackrel{d}{=}\ 4+2P_0+2\sum_{k\ne J}B_k.}
\tag{SW9}
\]

For a direct check, the conditional probability generating function on the right is

\[
s^4e^{\gamma\lambda(s^2-1)}\prod_{k\ne j}\frac{1+u_ks^2}{1+u_k}.
\]

Weighting this by SW8 gives exactly SW5. This auxiliary mixture describes the **single integer \(m\)** under the physical surplus ensemble. It does not identify \(J\) with a physical current component, assign independent distributions to source positions, or decouple distinct current components.

## 3. Binder-uniform domination and an inverse-order bound

For each \(k\ne j\), let \(Q_k\) be independent Poisson variables with means \(\log(1+u_k)\), and realize \(B_k=\mathbf1_{\{Q_k\ge1\}}\). This has precisely the Bernoulli probability in SW9. Their total Poisson mean, including \(P_0\), is

\[
\gamma\lambda+\sum_{k\ne j}\log(1+u_k)
\le\gamma\lambda+\sum_{k\ne j}u_k\le\lambda.
\]

The countable independent sum is well defined because this mean is finite. Add an independent Poisson variable with the missing nonnegative mean. The resulting variable has law \(\operatorname{Pois}(\lambda)\), for every value of \(j\). Therefore the mixture also gives

\[
\boxed{m\ \le_{\rm st}\ 4+2\operatorname{Pois}(z^2/2).}
\tag{SW10}
\]

In particular, for every fixed \(Z<\infty\), \(a>0\), and integer \(r\ge0\),

\[
\sup_{N\ge1,\ 0<z\le Z}E_{\mathcal R_{N,z}}e^{a m}<\infty,\qquad
\sup_{N\ge1,\ 0<z\le Z}E_{\mathcal R_{N,z}}m^r<\infty.
\tag{SW11}
\]

For example,

\[
P_{\mathcal R_{N,z}}(m>K)\le
\exp\{4a+(Z^2/2)(e^{2a}-1)-aK\}.
\tag{SW12}
\]

No \(B_N^{-1}\) occurs in these normalized estimates. In contrast, bounding \(S\) by \(m^2\) before dividing by \(D_N\) would unnecessarily lose that factor.

The exact mean formula and its immediate upper bound are

\[
E_{\mathcal R_z}m=z\frac{W'(z)}{W(z)}=z\frac{D'(z)}{D(z)}+z\frac{M'(z)}{M(z)}\le4+z^2.
\tag{SW13}
\]

Here \(zD'/D\le4\), directly from SW7, while \(zM'/M=z^2-D\le z^2\). SW10 supplies the same upper bound independently.

The inverse order also has an exact scalar formula:

\[
\mathfrak a_N(z):=E_{\mathcal R_{N,z}}\frac1m
=\frac1{W_N(z)}\int_0^z\frac{W_N(s)}s\,ds.
\tag{SW14}
\]

The integrand is \(O(s^3)\) at zero. This identity follows by integrating each nonnegative Taylor coefficient. By SW10 and the decreasing function \(m\mapsto1/m\),

\[
\boxed{
\frac14\ge\mathfrak a_N(z)\ge h(z):=
\frac{\lambda-1+e^{-\lambda}}{2\lambda^2}
=\frac{z^2-2+2e^{-z^2/2}}{z^4}>0,\qquad \lambda=z^2/2.
}
\tag{SW15}
\]

At \(z=0\), define \(h(0)=1/4\). The expectation on the comparison Poisson law is evaluated by

\[
E\frac1{4+2\operatorname{Pois}(\lambda)}
=\frac12\int_0^1u e^{\lambda(u-1)}\,du
=\frac{\lambda-1+e^{-\lambda}}{2\lambda^2}.
\]

Jensen also gives the simpler lower bound \(\mathfrak a_N(z)\ge1/(4+z^2)\); SW15 is stronger. Its small-tilt expansion is \(h(z)=1/4-z^2/24+O(z^4)\).

## 4. Complete-list common translation

First integrate out the currents without discarding their effect. For an even list define the nonnegative coefficient

\[
K_{m,i}(P)=g_{A(P)}E_{\mu_0\otimes\mu_{A(P)}}(c_i-2)\ge0.
\tag{SW16}
\]

It is invariant under a common integer translation of all marks, because the actual critical free state and its retained current law are translation invariant. Alternatively the ordinary switching identity gives the exact spin expression

\[
K_{m,i}(P)=\sum_{j\ne i}G(p_i-p_j)g_{A(P)\triangle\{p_i\}\triangle\{p_j\}}-g_{A(P)},
\]

whose translation invariance is immediate. The current representation supplies its nonnegative sign. Distinct indices may have the same site in this formula.

The list/index marginal of \(\mathcal R_{N,z}\) is therefore proportional to

\[
\frac{z^m b_N^m}{m!}K_{m,i}(P)
\exp\!\left[-\frac1{2N^2}\sum_{j=1}^m|p_j|^2\right].
\tag{SW17}
\]

Write \(r_1=0\), \(r_j=p_j-p_1\), \(\bar r=m^{-1}\sum_jr_j\), and \(x=p_1\). Then

\[
\sum_j|x+r_j|^2=m|x+\bar r|^2+\sum_j|r_j-\bar r|^2.
\]

Condition on \((m,(r_j)_j,i)\), omitting zero-weight conditions. Every factor outside the first term on the right is fixed, including the full current coefficient. Thus the conditional law of \(C=x+\bar r\) is exactly

\[
P(C=y)=\frac{e^{-|y|^2/(2s)}}{\Theta_s(\bar r)},\quad
y\in\mathbb Z^3+\bar r,\qquad s=N^2/m,
\quad\Theta_s(a)=\sum_{x\in\mathbb Z^3}e^{-|x+a|^2/(2s)}.
\tag{SW18}
\]

Only the **whole list** is translated. A separate translation of one physical current component is not justified by this argument and is not performed.

Let \(c_s(a)=E C\) and \(v_s(a)=E|C-c_s(a)|^2\) in SW18. Since \(p_i=C+r_i-\bar r\), conditional variance decomposition gives exactly

\[
E\!\left[q_N(p_i)\mid m,r,i\right]
=\frac{v_{N^2/m}(\bar r)}{N^2}
+\frac{|r_i-\bar r+c_{N^2/m}(\bar r)|^2}{N^2}.
\tag{SW19}
\]

The second term is nonnegative; the discrete mean is retained. No cross term is simply declared zero at a fixed lattice phase.

## 5. Uniform discrete Gaussian variance control

For \(s\ge1\), the exact Poisson formula is

\[
\Theta_s(a)=(2\pi s)^{3/2}
\sum_{k\in\mathbb Z^3}e^{-2\pi^2s|k|^2}e^{2\pi i k\cdot a}.
\tag{SW20}
\]

The nonzero-mode sum and each fixed derivative in \(a\) are bounded by \(C e^{-cs}\), uniformly in the phase. Differentiating the original positive sum gives

\[
c_s(a)=-s\nabla_a\log\Theta_s(a),\qquad
\operatorname{Cov}(C)=sI+s^2\nabla_a^2\log\Theta_s(a).
\]

Consequently

\[
\boxed{|v_s(a)-3s|\le Cs^2e^{-cs}\quad(s\ge1),\qquad
0\le v_s(a)\le C(1+s)\quad(s>0).}
\tag{SW21}
\]

For completeness, the second estimate for \(s\le1\) follows without a small denominator loss. Factor the three coordinates and reduce each phase to \([-1/2,1/2]\). Divide a one-dimensional numerator by the weight of the site \(a\). For an integer \(k\), the relative weight is
\(e^{-(k^2+2ka)/(2s)}\le e^{-(k^2-|k|)/(2s)}\).
For \(|k|\ge2\) this is bounded by \(e^{-(k^2-|k|)/2}\), and the three terms \(k=0,\pm1\) have uniformly bounded squared positions. This bounds the second moment uniformly. The \(s\ge1\) case follows from the first estimate. All differentiations in SW20 are absolutely convergent, with the zeroth mode retained.

For \(N\ge8\), split the actual surplus distribution at \(m\le N\). On this event \(s=N^2/m\ge N\), so SW21 gives

\[
\left|\frac{v_{N^2/m}(\bar r)}{N^2}-\frac3m\right|
\le C\frac{N^2}{m^2}e^{-cN^2/m}\le C e^{-c'N}.
\]

On \(m>N\), SW21 gives the deterministic upper bound

\[
\left|\frac{v_{N^2/m}(\bar r)}{N^2}-\frac3m\right|
\le C(N^{-2}+m^{-1})\le C/N.
\]

Apply the Binder-uniform tail SW12 with, for example, \(a=1\). The result is

\[
\boxed{
\left|E_{\mathcal R_{N,z}}
\frac{v_{N^2/m}(\bar r)}{N^2}-3\mathfrak a_N(z)\right|
\le C_Ze^{-cN}\qquad(N\ge8,\ 0<z\le Z).
}
\tag{SW22}
\]

The constant does not depend on \(B_N\). No native lower bound for \(B_N\), regular-variation premise, or critical exponent is used to remove a denominator in this step.

## 6. The complete-source center identity and radial lower bound

Define the actual nonnegative internal-radius observable

\[
\mathfrak j_N(z):=
E_{\mathcal R_{N,z}}
\frac{|r_I-\bar r+c_{N^2/m}(\bar r)|^2}{N^2}\ge0.
\tag{SW23}
\]

This expectation is finite. Indeed SW19 is a nonnegative conditional decomposition, and the original \(\mathfrak q_N(z)\) is finite by the retained positive marked Gaussian moment identity. The variance term is finite by SW21. Taking expectations in SW19 and using SW22 proves

\[
\boxed{
\mathfrak q_N(z)=3\mathfrak a_N(z)+\mathfrak j_N(z)+\epsilon_N^{\rm cen}(z),\qquad
|\epsilon_N^{\rm cen}(z)|\le C_Ze^{-cN}.
}
\tag{SW24}
\]

Here \(\mathfrak a_N\) is the exact one-dimensional scalar integral in SW14, whereas \(\mathfrak j_N\) retains the full relative source geometry and its actual surplus weighting. Combining SW15 and SW24 gives the unconditional all-scale-tail bound

\[
\boxed{
\mathfrak q_N(z)\ge3h(z)-C_Ze^{-cN}
\ge\frac3{4+z^2}-C_Ze^{-cN},\qquad 0<z\le Z.
}
\tag{SW25}
\]

The zero-tilt extension has \(m=4\) and gives \(\mathfrak q_N(0)\ge3/4-O(e^{-cN^2})\), agreeing with the already retained four-label common-center theorem. This endpoint is credited to that earlier proof; it is not counted as a new bound.

The original signed radial equation now has the center decomposition

\[
\boxed{
\partial_{\log N}\log M_N(z)
=D_N(z)[k_N-3\mathfrak a_N(z)-\mathfrak j_N(z)]
-D_N(z)\epsilon_N^{\rm cen}(z).
}
\tag{SW26}
\]

Since \(D_N(z)\le z^4B_N/6\), its last term is bounded by
\(C_Zz^4B_Ne^{-cN}\). This equation retains the variance centering and uses no sum over neighboring roots. It is an exact identity with the explicitly bounded common-center remainder, not a continuum translation-invariance assumption at finite \(N\).

### Consequence for the actual tilted gradient energy

The retained variance-centered heat identity gives

\[
\mathfrak q_N(z)=3-\frac{z^2\mathcal L_N(z)}{D_N(z)}
-\frac{\varepsilon_N^{\rm heat}(z)}{D_N(z)},\qquad
|\varepsilon_N^{\rm heat}(z)|\le C_Zz^4e^{-cN}.
\]

Therefore SW25 yields

\[
\boxed{
0\le\frac{z^2\mathcal L_N(z)}{D_N(z)}
\le3-3h(z)+C_Ze^{-cN}+C_Ze^{-cN}/B_N.
}
\tag{SW27}
\]

Only for the heat-error term in this displayed consequence, use the retained actual Binder lower bound \(N^{3/4}\log(2+N)B_N\to\infty\) to absorb its polynomial reciprocal into a smaller exponential. Then the total remainder is \(C_Ze^{-c'N}\), uniformly for \(0<z\le Z\). SW10–SW26 do not require that lower bound. Since \(h(0)=1/4\), the zero-tilt energy endpoint is the already known \(d_N/B_N\le3/4+o(1)\).

## 7. Weighted source-order truncation without a Binder loss

The domination in SW10 is for list length. It does not automatically control a radial observable conditioned on a large list length. The following additional argument supplies the weighted conclusion.

For every fixed nonnegative integer \(r\), the retained positive-source fourth-root convolution bound gives a constant \(C_r\) and a positive envelope

\[
u_{r,N}=C_r b_Nw_{\sqrt2N}\ge(1+q_N)^r f_N,\qquad
-\kappa_4(u_{r,N}\cdot\sigma)\le C_r'B_N.
\tag{SW28}
\]

The pointwise domination follows by maximizing \((1+s)^re^{-s/4}\). The relative fourth-defect bound follows from the already proved lattice Gaussian convolution comparison and positive-source fourth-root monotonicity; all sources use the same \(b_N\).

The retained positive-field covariance loss \(L_f(t)=G-C_{tf_N}\) has nonnegative entries and satisfies the positive-field Loewner order. For \(a=(1+q_N)^r\),

\[
\nu_{N,z}(a)
=z\int_0^z(af_N)^T L_f(t)f_N\,dt
\le z\int_0^z u_{r,N}^T L_{u_{r,N}}(t)u_{r,N}\,dt
\le C_r z^4B_N.
\tag{SW29}
\]

The first comparison uses entrywise nonnegativity to replace both vectors by \(u_{r,N}\); only then is Loewner order applied. The last bound is the scalar Lee–Yang variance-loss inequality with the unnormalized source \(u_{r,N}\). This is the same fully proved argument as the retained weighted surplus comparison, with a general fixed radial power.

Since \(D_N(z)\ge z^4B_N/[6(1+z^2/2)]\),

\[
\sup_{N\ge1,\ 0<z\le Z}
E_{\mathcal R_{N,z}}(1+q_N(p_I))^r\le C_{r,Z}.
\tag{SW30}
\]

Combining SW30 with the exact source-order tail by Cauchy–Schwarz gives

\[
\boxed{
E_{\mathcal R_{N,z}}
[(1+q_N(p_I))^r\mathbf1_{\{m>K\}}]
\le C_{r,Z,a}e^{-aK/2}.
}
\tag{SW31}
\]

All constants are independent of \(N,z,B_N\) in the stated range. Polynomial factors in \(m\) may also be included by Hölder's inequality and SW11. This is a truncation statement for the surplus law and its selected location; it is not a uniform theorem about arbitrary fixed source sets or arbitrary odd-root conditioning.

## 8. What remains in the signed primitive

The exact new decomposition isolates

\[
\int^\infty D_N(z)
[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N]\,\frac{dN}{N}.
\tag{SW32}
\]

For a countable positive determining sequence of \(z\)'s approaching zero, convergence of these signed integrals is equivalent to the retained scalar full-sequence criterion, because the difference from SW3 is absolutely integrable by SW24. The scalar source-order part \(\mathfrak a_N(z)\) is now exactly specified by \(M_N,D_N\), and the common lattice translation contributes only the quantified error. The surviving \(\mathfrak j_N(z)\) is a nonnegative internal relative-radius expectation in the genuine surplus ensemble.

The new lower bound does not order \(3\mathfrak a_N+\mathfrak j_N\) against \(k_N\), prove convergence of that signed primitive, or relate it to the previously bounded vacuum responses \(\zeta_N^i,\mathfrak c_N^i\). Their current colour and local-edge roles remain different from the full relative-source geometry in SW23. The fixed pure-power amplitude, a persistent non-Gaussian Binder anchor, the full joint field law, and the OS/Möbius requirements remain open.

## 9. Proof and read record

* `work/even-taylor-surplus-radial-flow.md` was read completely, including ES2–ES8, the fixed-list and weighted-tail limit passage, ES13–ES20, and ES24–ES29. Its full independent `work/review-even-taylor-surplus.md` was read. SW2–SW3 use exactly its physical current law and normalization.
* `work/positive-tilt-radial-response.md` was read completely. Its variance centering and its scalar determining-family criterion are retained; no statement for a full joint field is inferred from one Gaussian marginal.
* `work/direct-component-vacuum-response.md` and the full `work/review-direct-component-response.md` were read. Their Binder-relative local integrability is not substituted for the radial primitive in SW32.
* `work/lee-yang-coordinates.md`, Sections 1–2, was reread through the paired product, canonical closure, uniform product-tail bound, and scalar moment formula. The actual fixed Gaussian product is also explicitly retained in ES24 and its full review. SW7–SW15 are new elementary deductions from this product and the already proved positive complete-source coefficients.
* `work/gaussian-law-flow-gradient-energy.md` was read completely. Its continuous-center normalization, periodicity, variance cancellation, and sign conventions give the heat identity used only after SW26.
* `work/uniform-real-tilt-cumulant-control.md`, its common-center calculation UD4–UD7, was read to check the already established four-label endpoint. That endpoint is preserved and credited.
* `work/surplus-four-point-weighted-comparison.md` was read completely. Its positive covariance-loss proof and exact common Gaussian envelope justify the elementary fixed-power extension SW28–SW31.

The discrete Gaussian calculation, the canonical source-order mixture, its stochastic domination, and the complete-list conditional translation argument are proved in full above. No numerical experiment or new external asymptotic theorem is used. No fresh complete audit of the primary critical-current existence theorem is claimed.
