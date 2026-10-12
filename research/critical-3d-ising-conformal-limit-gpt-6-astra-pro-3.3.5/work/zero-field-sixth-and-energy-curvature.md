# Zero-field sixth tensor and initial posterior-energy curvature

2026-10-12 UTC. Independent scratch derivation by `survey_geometric` for Ising 3.3.5. This file is not a repository mutation or a reviewed publication. It uses the already explicit finite zero-field CJN fourth-cumulant coupling-monotonicity premise and the zero-field sixth sign. It proves no positive-time uniform remainder and no three-dimensional limit theorem.

## 1. Statement

Let a finite zero-field pair ferromagnetic Ising law be given, with finite couplings. Let

\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
 F_i=E[X\sigma_i],\quad V=EX^2,
\]

and fixed observation rates \(q_i\ge0\). Write \(s_i=\sqrt{q_i}\sigma_i\), and assume

\[
 q_iF_i\le\alpha w_i,
 \qquad A_{ij}=E[s_is_j],\quad \rho=\|A\|_{\rm op}.
 \tag{Z1}
\]

One may restrict all observed indices to the source-connected blocks; source-free independent blocks make no contribution to the source cumulants. Zero rates cause no division. Define the nonnegative arrays

\[
 f_i=E[Xs_i],\qquad
 a_{ijk}=-\kappa_{4,0}(X,s_i,s_j,s_k),\qquad
 P_{ijkl}=-\kappa_{4,0}(s_i,s_j,s_k,s_l),
\]

\[
 B_{abcde}=\kappa_{6,0}(X,s_a,s_b,s_c,s_d,s_e),
 \qquad T_0=\sum_{ijk}a_{ijk}^2.
 \tag{Z2}
\]

Every sum is over ordered physical indices, with every coincidence retained. The following dimension-independent bound holds:

\[
 \boxed{\quad
 \|B\|_{\rm HS}^2\le(28\alpha^2+36\rho^2)T_0.
 \quad}
 \tag{Z3}
\]

For the same actual Gaussian observation experiment
\(dO_i=s_i\,dt+dB_i\), with no modified rate or source, let

\[
 E_4(t)=E\|\kappa_{4,h(t)}(X,s,s,s)\|_{\rm HS}^2.
\]

Then its right derivatives at zero satisfy the exact prior PM slope bound and the new curvature bound

\[
 -2(\alpha+3\rho)T_0\le E_4'(0)\le0,
\]

\[
 \boxed{\quad
 0\le E_4''(0)
 \le(34\alpha^2+24\alpha\rho+90\rho^2)T_0.
 \quad}
 \tag{Z4}
\]

In the original normalization \(\alpha=1,\rho\le1\), Z3 and Z4 give respectively \(64T_0\) and \(148T_0\). Both numerical constants are attained by one independent spin with \(X=\sigma\) and \(q=1\), so neither can be reduced for this finite class.

## 2. Exact external premises and reading scope

The new zero-field bound uses two precise published statements:

1. Camia, Jiang and Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), equation (6), states the alternating zero-field even Ursell sign, including repeated labels; here only orders four and six are used. The article attributes this sign to Shlosman.
2. The same article's Theorem 1, equation (7), with \(k=2\), states \(\partial_{J_{uv}}\kappa_4\le0\) for finite zero-field pair ferromagnets, with repeated pins permitted. This is the same explicit external premise already adopted in own335 HM6. No positive-field coupling monotonicity is used.

The primary article's model, (6), and Theorem 1 at rendered lines 41–70 were independently read in this turn. Its complete combinatorial proof was not independently reaudited here. Its Remark 1 sentence asserting that every independent-spin cumulant vanishes is unnecessary and is not used: for six coincident independent spins the cumulant is 16. An existing peer warning about an auxiliary constrained-sign lemma does not, in that peer's own wording, assert a counterexample to the complete published theorem; any eventual change in the accepted premise must be propagated to Z3–Z4.

The curvature calculation uses the exact filtering cumulant flow in own335 `work/posterior-martingale-budget.md`, PM26–PM30, locally read, and the fixed-matching fourth inequality

\[
 0\le P_{ijkl}\le2A_{ik}A_{jl},
 \tag{Z5}
\]

already independently explained in own335 `work/gram-component-second-moment.md`, section 6, via the original source-plus-vacuum complete-root-component formula. No unobserved internal current branch vertex has been discarded in Z5: this is the already proved fixed-matching fourth bound, not a fictitious external-pin spanning-tree estimate.

The local input file contents read here have Git blob hashes:

| Input | Locally read content blob |
|---|---|
| `work/posterior-martingale-budget.md` | `139be4750b13cf02d13a017b5524f98f3ec6aa34` |
| `work/gram-component-second-moment.md` | `62d40b0fb9e688a1088861c6a9c3a39023459ce7` |
| `work/root-pair-posterior-budget.md` | `27a05bdaafafd6ee72c9e401e6d8c465f30edc1a` |

These are hashes of the actual local bytes, not substituted claims about a remote blob SHA. The own335 owner should use its retrieval manifest to attach the remote source identities if adopting this derivation. No excluded or unsaved development-50 material was read or used.

## 3. Source contractions paid by the same source

Define three-tensors

\[
 b_{ijk}=\sum_l f_lP_{lijk},\qquad
 b_{2,ijk}=\sum_l(Af)_lP_{lijk}.
\]

Because all displayed zero-field entries are nonnegative, the exact coefficient adaptation Z1 gives

\[
 Af\le\alpha f,
 \qquad 0\le b\le\alpha a,
 \qquad 0\le b_2\le\alpha b\le\alpha^2a.
 \tag{Z6}
\]

For example, \((Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j\le\alpha\sqrt{q_i}F_i\). Also \(b=-\kappa_4(\sum_lq_lF_l\sigma_l,s,s,s)\); the nonnegative coefficients \(q_lF_l\le\alpha w_l\) and the pure fourth sign prove the second comparison. Hence

\[
 \|b\|^2\le\alpha^2T_0,\qquad
 \langle a,b_2\rangle\le\alpha^2T_0.
 \tag{Z7}
\]

No source is changed in the target tensor or the experiment. These are auxiliary multilinear contractions of the original source.

## 4. The coupling derivative on a selected pair of occurrences

For four independently labelled odd linear spin variables \(Y_1,\ldots,Y_4\), differentiating the finite log partition function in a coupling gives, at zero field,

\[
 \partial_{J_{uv}}\kappa_4(Y_1,Y_2,Y_3,Y_4)
 =\kappa_6(Y_1,Y_2,Y_3,Y_4,\sigma_u,\sigma_v)
 +\sum_{r=1}^4\left[
 G(Y_r,u)\kappa_4(Y_{\widehat r},\sigma_v)
 +G(Y_r,v)\kappa_4(Y_{\widehat r},\sigma_u)
 \right].
 \tag{Z8}
\]

To see every term, use
\(\partial_J\log Z=\partial_u\partial_v\log Z+
(\partial_u\log Z)(\partial_v\log Z)\), and differentiate in the four labelled directions. At zero, the product retains exactly the eight \(1+3\) and \(3+1\) distributions. If the physical endpoints coincide, the left side is the derivative in the constant interaction \(\sigma_u^2\), hence zero; Z8 is then the repeated-spin identity and the needed inequality remains valid. If a distinct pair has no edge, add a zero-coupling edge and apply the right derivative in Theorem 1. Thus the following estimate is legal for every pair of labelled occurrences.

Apply the nonpositive derivative premise to the pair corresponding to observed slots \(a,b\). With the other four arguments \(X,s_c,s_d,s_e\), multiply by the endpoint weights. This gives

\[
 \begin{split}
 0\le B_{abcde}\le{}&f_aP_{bcde}+f_bP_{acde}\\
 &+\sum_{r\in\{c,d,e\}}
 \left[A_{ar}a_{b,\{c,d,e\}\setminus r}
       +A_{br}a_{a,\{c,d,e\}\setminus r}\right].
 \end{split}
 \tag{Z9}
\]

The notation keeps labelled occurrences: if, for instance, \(c=d\), both summands remain. Alternatively select the source occurrence and \(a\) as the coupled pair, by first expanding \(X=\sum_xw_x\sigma_x\) and then applying Z8 for each physical pair \((x,a)\). This gives

\[
 0\le B_{abcde}\le
 \sum_{r\in\{b,c,d,e\}}
 \left[f_rP_{a,\{b,c,d,e\}\setminus r}
       +A_{ar}a_{\{b,c,d,e\}\setminus r}\right].
 \tag{Z10}
\]

The same complete source appears on both sides. Zero rates and coincident source endpoints need no special limiting argument.

## 5. The second use of the derivative inequality eliminates the trace loss

Set

\[
 I_f=\sum_{abcde}B_{abcde}f_aP_{bcde},\qquad
 I_A=\sum_{abcde}B_{abcde}A_{ab}a_{cde},
\]

and

\[
 H_A=\sum_{bcde}(A^2)_{bc}a_{bde}a_{cde}
 \le\rho^2T_0.
 \tag{Z11}
\]

The last inequality is an operator-norm bound on one tensor leg. All summands are nonnegative. Multiply Z9 by \(B\) and sum. By the full observed-index symmetry,

\[
 \|B\|^2\le2I_f+6I_A.
 \tag{Z12}
\]

For \(I_f\), use Z10. Each of its four \(f_rP\) terms contracts to \(\|b\|^2\). Each of its four \(A_{ar}a\) terms contracts to \(\langle a,b_2\rangle\). Therefore

\[
 I_f\le4\|b\|^2+4\langle a,b_2\rangle.
 \tag{Z13}
\]

For \(I_A\), apply Z9 again, now selecting precisely the pair \((a,b)\) occurring in the prefactor \(A_{ab}\). The first two terms each give \(\langle a,b_2\rangle\). Each remaining covariance edge shares one endpoint with that prefactor. For instance its \(A_{ac}a_{bde}\) contribution is exactly

\[
 \sum_{abcde}A_{ab}A_{ac}a_{cde}a_{bde}
 =\sum_{bcde}(A^2)_{bc}a_{cde}a_{bde}=H_A.
\]

All six such terms are equal after relabelling. Thus

\[
 I_A\le2\langle a,b_2\rangle+6H_A.
 \tag{Z14}
\]

Combining Z12–Z14 gives the sharper contraction form

\[
 \boxed{\quad
 \|B\|^2\le
 8\|b\|^2+20\langle a,b_2\rangle+36H_A.
 \quad}
 \tag{Z15}
\]

Z7 and Z11 prove Z3. There is no factor \(\|A\|_{\rm HS}^2\): selecting the prefactor edge in the second inequality forces the two covariance edges to meet, producing \(A^2\) on one retained source-tensor leg instead of a detached covariance loop. This is the essential step.

## 6. Exact initial curvature of the actual observation energy

Use field coordinates \(z\), with physical field \(h_i=\sqrt{q_i}z_i\). The actual field process has generator

\[
 L=\tfrac12\Delta_z+m_s(z)\cdot\nabla_z.
\]

Let \(U=\kappa_4(X,s,s,s)\), \(K=\kappa_4(s,s,s,s)\), and use \(r,C,\Theta,T,W\) as in PM26–PM28. At zero,

\[
 U=-a,\quad K=-P,\quad r=f,\quad C=A,\quad
 W=\Theta=T=0.
\]

For a symmetric three-tensor define

\[
 S=A^{(1)}+A^{(2)}+A^{(3)},\qquad
 S_2=(A^2)^{(1)}+(A^2)^{(2)}+(A^2)^{(3)},
 \quad d=b+Sa.
\]

The exact cumulant flow gives

\[
 LU(0)=d,\qquad Lr(0)=-Af,\qquad LC(0)=-A^2,
\]

\[
 L(r\mathbin{\lrcorner}K)(0)=Sb+2b_2.
 \tag{Z16}
\]

For the last identity, the product rule has no gradient cross term because \(r,K\) are even functions of the full field. The \(Lr\) term gives \(b_2\), and the four legs in \(LK\) give \(Sb+b_2\).

The exact first-energy formula is

\[
 LE_\mathrm{point}
 =\|W\|^2-2\langle U,S_CU\rangle
 -2\langle U,r\mathbin{\lrcorner}K\rangle
 -6\sum_{ijk l}U_{ijk}\Theta_{il}T_{jkl},
 \tag{Z17}
\]

where \(E_\mathrm{point}=\|U\|^2\), and \(S_C\) denotes the sum of \(C\) on the three tensor legs. This is PM28 with its three identical leg terms grouped. It gives \(E_4'(0)=-2\langle a,Sa+b\rangle\).

Apply \(L\) once more at zero. For the first term, \(W(0)=0\), and \(\nabla W(0)=B\), so \(L\|W\|^2(0)=\|B\|^2\). The even factors in the second and third terms have zero gradients. In the last term, only the cross gradient of the two odd factors survives. Since \(\partial_m\Theta_{il}(0)=-a_{ilm}\) and \(\partial_mT_{jkl}(0)=-P_{jklm}\), put

\[
 H=\sum_{ijklm}a_{ijk}a_{ilm}P_{jklm}\ge0.
\]

One obtains the exact identity

\[
 \boxed{\begin{split}
 E_4''(0)={}&\|B\|^2+4\|Sa\|^2+8\langle b,Sa\rangle
 +2\|b\|^2\\
 &+2\langle a,S_2a\rangle+4\langle a,b_2\rangle+6H.
 \end{split}}
 \tag{Z18}
\]

For a direct check before collecting terms, the covariance-leg contribution is
\(4\langle d,Sa\rangle+2\langle a,S_2a\rangle\), the source-leg contribution is
\(2\langle d,b\rangle+2\langle a,Sb\rangle+4\langle a,b_2\rangle\), and the odd-factor contribution is \(6H\). Expanding \(d=b+Sa\) gives Z18. Every term in Z18 is nonnegative, proving its lower sign.

Using Z5 and nonnegative entries,

\[
 H\le2\sum_{ijklm}a_{ijk}a_{ilm}A_{jl}A_{km}
 \le2\rho^2T_0.
 \tag{Z19}
\]

The last step is the norm bound for \(A\otimes A\) on two tensor legs. It needs neither a trace bound nor positivity of a higher posterior cumulant. Also \(\|S\|\le3\rho\), \(\|S_2\|\le3\rho^2\). Hence, excluding \(\|B\|^2\), Z18 is at most

\[
 (54\rho^2+24\alpha\rho+6\alpha^2)T_0.
\]

Z3 now proves Z4.

## 7. Sharpness and exact limitations

For one spin, \(A=f=q=w=1\), \(a=P=2\), \(b=b_2=2\), \(B=16\), \(S=3\), and \(T_0=4\). Thus Z3 is equality: \(\|B\|^2=256=64T_0\). Z18 gives \(E_4''(0)=592=148T_0\). Directly, \(U(z)=d^4\log\cosh z/dz^4=-2+8z^2-(34/3)z^4+O(z^6)\), so \(U(z)^2=4-32z^2+(328/3)z^4+O(z^6)\). With \(L=\tfrac12\partial_z^2+\tanh z\,\partial_z\), this gives \(L(U^2)(0)=-32\) and \(L^2(U^2)(0)=592\), confirming all factors.

For each fixed finite graph, bounded spins and finite rates justify the right derivatives, so

\[
 E_4(t)=T_0-2\langle a,Sa+b\rangle t
 +\tfrac12E_4''(0)t^2+o_{\Lambda,J,w,q}(t^2).
\]

The error is not asserted uniform in source size or graph. In particular, Z4 does **not** imply \(E_4(t)\le T_0+74T_0t^2\) on a common interval, does not imply \(\sup_{0\le t\le\tau}|E_4''(t)|\le CV\), and does not prove the original PM22 relative cumulative upper. Arbitrary signed posterior fields remove the zero-field odd-tensor cancellations and the external monotonicity premise used by the proof.

The next concrete need is a uniform positive-time remainder on this same experiment. The sharp initial second derivative rules out any dimension loss at the first newly appearing sixth tensor and identifies the remaining issue as transport away from zero, rather than control of the initial sixth energy. A third-derivative or integral remainder estimate must retain the actual output law, the original source and rates, and its dependence on \(T_0\) or \(V\); no Taylor-radius claim has been supplied here.

## 8. The original source also pays the whole nonnegative source family's initial quantities

Let \(Y=\sum_xv_x\sigma_x\), where \(0\le v_x\le w_x\), and keep the original rates \(q\), original matrix \(A\), and original \(T_0=T_0(X)\). No adaptation assumption \(q_iE[Y\sigma_i]\le\alpha v_i\) is needed. For the arrays with source \(Y\), nonnegative zero-field entries give

\[
 0\le a(Y)\le a(X),\qquad 0\le f(Y)\le f(X),
\]

\[
 0\le b(Y)\le b(X)\le\alpha a(X),\qquad
 0\le b_2(Y)\le b_2(X)\le\alpha^2a(X).
\]

Consequently every estimate in Z15 and Z18 is paid by the corresponding bound using \(T_0(X)\). For the held-fixed source \(Y\),

\[
 \|\kappa_{6,0}(Y,s^5)\|^2
 \le(28\alpha^2+36\rho^2)T_0(X),
\]

\[
 0\le E_{4,Y}''(0)
 \le(34\alpha^2+24\alpha\rho+90\rho^2)T_0(X),
\]

and \(-2(\alpha+3\rho)T_0(X)\le E_{4,Y}'(0)\le0\). This includes each deterministic PM17 effective source when it is held fixed while differentiating observation time. It is a uniform statement about initial quantities over the source family; it gives no ordering of source energies at positive time and is not the total time derivative for a source that itself moves with observation time.
