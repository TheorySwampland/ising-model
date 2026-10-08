# Concentrated reflected-source transport obstruction

Research date: 2026-10-08. This note strengthens the earlier [finite-energy reflected-source obstruction](finite-energy-half-source-obstruction.md) by retaining extensive source variance, a uniform Gaussian source concentration bound, every matching susceptibility moment with the required dependence on the moment order, and the corresponding conditional-exponential variance estimate. Despite these additional inputs, fixed-strength transport of the conditional susceptibility to the opposite observed endpoint fails by a diverging factor. The reverse endpoint entropy also exceeds a logarithmic budget.

The model is finite, positive, and reflection symmetric, with two genuinely conditionally independent source halves and uniformly bounded observed-spin conditional odds. It is not a nearest-neighbor cubic Ising model. In particular, no critically dominated spatial covariance estimate for arbitrary independent physical coupling profiles is asserted. The result isolates what the scalar concentration and matching-law inputs leave unresolved; it does not contradict the actual cubic-lattice target.

## Statement

There is a sequence of positive finite reflected-source models, indexed by sufficiently large integers \(n\) divisible by four, with size parameters

\[
a=2\log n,\qquad w=a^{-2},\qquad M=\lceil a^3n\rceil,
\tag{1}
\]

full source \(B=H_-+H_+\), actual tilted laws \(\Pi_\theta\propto e^{\theta B}\Pi_0\), observed laws \(P_\theta=\Pi_\theta|_X\), and conditional susceptibilities

\[
U_\theta(X)=\operatorname{Var}_{\Pi_\theta}(B\mid X),
\qquad V_\theta=\operatorname{Var}_{\Pi_\theta}B.
\tag{2}
\]

Universal constants \(c,C>0\), independent of \(n,\theta,p\), have the following properties.

* For \(0\le\theta\le1\), \(|B|\le4M\), \(cM\le V_\theta\le6M\), and

\[
\Pi_\theta\exp\!\left(\frac{(B-\Pi_\theta B)^2}{24M}\right)\le\sqrt2.
\tag{3}
\]

The source log partition function has \(\sup_{\theta\in\mathbb R}|\partial_\theta^3\log\Pi_0e^{\theta B}|\le CM\). Thus the scalar variance and third-response bounds are extensive, and (3) is stronger than a Gaussian bound with denominator \(CM\log M\).

* Every matching susceptibility moment obeys

\[
\boxed{\quad
\|U_\theta-V_\theta\|_{L^p(P_\theta)}
\le12p^2a^{2-2/p},\qquad p\ge2,\quad0\le\theta\le1.
\quad}
\tag{4}
\]

In particular this is stronger than \(Cp^2M^{1-1/p}(1+\log M)^{3/p}\). The same comparison holds for conditioning on any subset of the observed spins, with constant \(28\) instead of \(12\). A normalized conditional-half exponential moment has variance \(O(M^{-1})\), uniformly on every fixed real parameter interval.

* All observed one-site conditional probabilities lie in \([1/4,3/4]\), even after specifying both hidden halves and all other observed spins. Each \(P_\theta\) is invariant under global observed-spin reversal. Writing \(F(s,t)=\log\Pi_0e^{sH_-+tH_+}\), its mixed covariance and matching Fisher information satisfy

\[
0\le F_{st}(s,t)\le1,\qquad I(P_\theta)\le4,
\qquad 0\le s,t,\theta\le1.
\tag{5}
\]

The exact reflected affinity and outgoing mixed-law Rényi identities also hold, with

\[
-2\log\mathcal A(P_s,P_t)
=D_2(Q_{s,t}\Vert P_s)
=D_2(Q_{s,t}\Vert P_t)
\le |t-s|^2,
\tag{6}
\]

where \(Q_{s,t}\) is the actual observed law of the source \(sH_-+tH_+\).

* There are amplitudes \(u_n\to1/2\), with \(0<u_n<1\), such that

\[
\boxed{\quad
P_0\frac{U_{u_n}}{V_{u_n}}
\ge c\frac{\sqrt n}{a^3}\longrightarrow\infty,
\qquad
D(P_0\Vert P_{u_n})\ge c\frac n{a^2}-C.
\quad}
\tag{7}
\]

The susceptibility and its denominator in (7) retain their defining \(u_n\)-law. In particular, \(P_0|U_{u_n}/V_{u_n}-1|\to\infty\), despite (3)–(6). The entropy lower bound has order \(M/(\log M)^5\), so it exceeds \(C\log M\) for every fixed \(C\).

## Model

Let \(X\in\{-1,1\}^n\), and define

\[
q_0(x)=2^{-n},\qquad
q_\pm(x)=\prod_{i=1}^n\frac{1\pm x_i/2}{2},
\qquad q_1=\tfrac12(q_++q_-).
\tag{8}
\]

One hidden half contains an activity state \(y\in\{\star\}\sqcup\{0,1\}^n\) and \(M\) independent fair signs \(\eta_1,\ldots,\eta_M\). Put \(\varepsilon=1/n\) and

\[
r(b)=\varepsilon^{\sum b_i}(1-\varepsilon)^{n-\sum b_i},
\qquad
v(x,b)=\sqrt{q_0(x)}r(b),
\qquad v(x,\star)=\sqrt w\sqrt{q_1(x)},
\]

\[
S(b)=a\sum_i b_i,\qquad S(\star)=0,
\qquad H(y,\eta)=S(y)+\sum_{j=1}^M\eta_j.
\tag{9}
\]

The baseline weight of \((x,y_-,\eta_-,y_+,\eta_+)\) is proportional to \(v(x,y_-)v(x,y_+)2^{-2M}\). The halves are independent given \(X\), and exchanging them is a reflection. All weights are strictly positive. Since \(0\le S\le an\) and \(an\le M\), the total source satisfies \(|B|\le2an+2M\le4M\).

Define

\[
f(\theta)=n\log\left(1-\frac1n+\frac{e^{a\theta}}n\right),
\qquad A_\theta=e^{f(\theta)},
\qquad g_\theta(x)=A_\theta\sqrt{q_0(x)}+\sqrt w\sqrt{q_1(x)}.
\tag{10}
\]

Summing a tilted half gives \((\cosh\theta)^M g_\theta(x)\). The fair-sign factors therefore cancel from every observed law. With

\[
\kappa=\sum_x\sqrt{q_0(x)q_1(x)},\quad b=\sqrt w\kappa,\quad
Z(s,t)=A_sA_t+b(A_s+A_t)+w,
\]

\[
P_\theta(x)=\frac{g_\theta(x)^2}{Z(\theta,\theta)},\qquad
Q_{s,t}(x)=\frac{g_s(x)g_t(x)}{Z(s,t)},
\]

\[
F(s,t)=M\log\cosh s+M\log\cosh t
+\log Z(s,t)-\log Z(0,0).
\tag{11}
\]

Thus these are fixed-source exponential tilts of an actual joint model, rather than an arbitrary interpolation between observed measures. Given the hidden activity states, the observed law is proportional to \(q_0\), \(q_1\), or \(\sqrt{q_0q_1}\). Their one-site odds all belong to \([1/3,3]\). The independent signs do not affect this fact, and averaging preserves the corresponding probability interval \([1/4,3/4]\) under partial conditioning. Both \(q_0\) and \(q_1\), hence every joint weight as a function of \(X\), are invariant under global observed-spin reversal.

## Source concentration

The elementary derivative identities give

\[
0\le f''\le\frac{a^2n}4,\qquad |f'''|\le af'',
\]

\[
\theta\ge0:\quad f\ge0,\quad f'\le a(f+1),\quad f''\le af';
\qquad
\theta<0:\quad A_\theta\ge\frac14,\quad 0\le f'\le2a.
\tag{12}
\]

For the positive-parameter inequality, put \(z=(e^{a\theta}-1)/n\ge0\), and use \(z/(1+z)\le\log(1+z)\). For the negative-parameter inequality, the binomial factor is at least \(1-1/n\), and \((1-1/n)^n\ge1/4\) for \(n\ge2\).

Write \(L(\theta)=\log Z(\theta,\theta)\). At a fixed \(\theta\), let \(K\in\{0,1,2\}\) have weights \(w,2bA_\theta,A_\theta^2\), respectively. Differentiation through this three-state representation gives

\[
L''=f''\mathbb EK+(f')^2\operatorname{Var}K.
\tag{13}
\]

For \(\theta\ge0\),

\[
\operatorname{Var}K\le\mathbb E(2-K)^2
\le2be^{-f}+4we^{-2f}.
\tag{14}
\]

Since \(b,w\le1\), \(\sup_{v\ge0}(v+1)^2e^{-v}\le4\), and \(\sup_{v\ge0}(v+1)^2e^{-2v}=1\), equations (12)–(14) imply \(L''\le a^2(n/2+12)\le4a^2n\) for \(n\ge4\). For \(\theta<0\), use \(\operatorname{Var}K\le1\), \(f'\le2a\), and (12) to obtain the same bound. Consequently the full source log partition function \(\Lambda(\theta)=F(\theta,\theta)\) obeys

\[
0\le\Lambda''(\theta)\le4a^2n+2M\le6M,
\qquad\theta\in\mathbb R.
\tag{15}
\]

Taylor's formula with integral remainder proves, at every real baseline \(\theta\),

\[
\log\Pi_\theta e^{t(B-\Pi_\theta B)}
\le3Mt^2,\qquad t\in\mathbb R.
\tag{16}
\]

Integrate (16) against a standard Gaussian variable after substituting \(t=G/\sqrt{12M}\). The Gaussian identity \(\mathbb E_Ge^{Gx/\sqrt{12M}}=e^{x^2/(24M)}\) yields (3). Meanwhile, the independent tilted signs contribute \(2M\operatorname{sech}^2\theta\) to the full source variance. Therefore

\[
2M\operatorname{sech}^2(1)\le V_\theta\le6M,
\qquad0\le\theta\le1.
\tag{17}
\]

For the third derivative, differentiation of (13) gives

\[
L'''=f'''\mathbb EK
+3f'f''\operatorname{Var}K
+(f')^3\mathbb E(K-\mathbb EK)^3.
\tag{18}
\]

The absolute third central moment in the last term is at most \(2\operatorname{Var}K\). For \(\theta\ge0\), apply (12), (14), and the boundedness of \((v+1)^j e^{-v}\) for \(j=2,3\) to obtain \(|L'''|\le Ca^3n\). For \(\theta<0\), use \(f'\le2a\), \(f''\le a^2n/4\), and \(|f'''|\le a^3n/4\). This gives the same bound. The independent-sign term has absolute third derivative at most \(4M\). Since \(a^3n\le M\), the asserted extensive third-response bound follows.

## Mixed covariance and conditional exponential moment

The independent-sign contributions to (11) are separable in \(s,t\), so their mixed derivative vanishes. Direct differentiation gives

\[
F_{st}(s,t)
=\frac{w(1-\kappa^2)A_s'A_t'}{Z(s,t)^2}
\le w[f'(s)e^{-f(s)}][f'(t)e^{-f(t)}].
\tag{19}
\]

For nonnegative arguments, (12) and \((v+1)e^{-v}\le1\) bound each bracket by \(a\). For negative arguments, (12) bounds each by \(8a\). Thus

\[
0\le F_{st}\le1\quad\hbox{on }[0,1]^2,
\qquad0\le F_{st}\le64\quad\hbox{on }\mathbb R^2.
\tag{20}
\]

The exact reflected score calculation gives \(I(P_\theta)=4F_{st}(\theta,\theta)\). Also \(\mathcal A(P_s,P_t)=Z(s,t)/\sqrt{Z(s,s)Z(t,t)}\). Integrating (20) over the parameter square gives \(-2\log\mathcal A\le|t-s|^2\). Finally, squaring the mixed density and dividing by an endpoint yields \(\sum_xQ_{s,t}(x)^2/P_s(x)=Z(s,s)Z(t,t)/Z(s,t)^2\), and likewise for \(P_t\). This proves (5)–(6).

For completeness, the stronger real mixed bound preserves the conditional-exponential input used in the actual higher-moment route. The diagonal derivative \(\partial_s^2\log Z(s,t)\) is

\[
R_s f''(s)+R_s(1-R_s)f'(s)^2,
\quad
R_s=\frac{A_s(A_t+b)}{Z(s,t)}.
\tag{21}
\]

Since \(A_t\ge1/4\) for every real \(t\), for \(s\ge0\) one has \(1-R_s\le(b+4w)e^{-f(s)}\). Equation (12) therefore bounds (21) by \(Ca^2n\). For \(s<0\), \(f'\le2a\) gives the same bound. Including the sign variance, each diagonal Hessian entry of \(F\) is at most \(CM\), uniformly on \(\mathbb R^2\). Together with (20), this bounds the Hessian operator norm by \(CM\).

At baseline \(\Pi_\theta\), put \(Y_\pm=(H_\pm-\Pi_\theta H_\pm)/\sqrt M\), and write \(\Gamma(s,t)=\log\Pi_\theta e^{sY_-+tY_+}\). The Hessian bound and centering give \(\Gamma(s,t)\le C(s^2+t^2)\), while (20) gives \(|\Gamma_{st}|\le64/M\). Conditional independence and reflection imply, for \(W_s=\Pi_\theta(e^{sY_+}\mid X)\),

\[
0\le\Delta(s):=\Gamma(s,s)-2\Gamma(s,0)\le\frac{64s^2}{M},
\]

\[
\operatorname{Var}_{P_\theta}W_s
=e^{\Gamma(s,s)}(1-e^{-\Delta(s)})
\le e^{Cs^2}\frac{64s^2}{M}.
\tag{22}
\]

This bound holds for every real \(\theta,s\); in particular its constant is uniform on every fixed interval of normalized exponential parameters.

## Matching susceptibility

Let

\[
r_\theta(x)=\frac{A_\theta\sqrt{q_0(x)}}{g_\theta(x)},
\qquad z_\theta(x)=1-r_\theta(x),
\qquad h_\theta(x)=\partial_\theta^2\log g_\theta(x).
\]

Conditioning a single half on \(X=x\), its active state has probability \(r_\theta(x)\). The conditional mean and variance of its activity source are \(r_\theta f'\) and

\[
h_\theta=r_\theta f''+r_\theta(1-r_\theta)(f')^2.
\tag{23}
\]

Conditional independence, followed by total variance, now gives

\[
U_\theta=2M\operatorname{sech}^2\theta+2h_\theta,
\]

\[
V_\theta=2M\operatorname{sech}^2\theta
+2P_\theta h_\theta+4(f')^2\operatorname{Var}_{P_\theta}z_\theta.
\tag{24}
\]

For every real \(p\ge2\), the cancellation \(g_\theta^2z_\theta^p=wq_1z_\theta^{p-2}\) yields the useful exact bound

\[
P_\theta z_\theta^p\le\frac w{Z(\theta,\theta)}\le we^{-2f(\theta)}.
\tag{25}
\]

Furthermore, \(|h_\theta-f''|\le[f''+(f')^2]z_\theta\). Hence (24)–(25) imply

\[
\|U_\theta-V_\theta\|_p
\le4[f''+(f')^2]w^{1/p}e^{-2f/p}
+4(f')^2we^{-2f}.
\tag{26}
\]

For \(\theta\ge0\), apply (12), \(w=a^{-2}\), and
\(\sup_{v\ge0}(v+1)^2e^{-2v/p}\le p^2\).
The first term is at most \(8p^2a^{2-2/p}\), and the second is at most four. This proves (4).

The observed full-source score is \(\ell_\theta=\Pi_\theta(B\mid X)-\Pi_\theta B=2f'(r_\theta-P_\theta r_\theta)\). Equation (25) similarly gives

\[
\|\ell_\theta\|_{2p}^2
\le16(f')^2w^{1/p}e^{-2f/p}
\le16p^2a^{2-2/p}.
\tag{27}
\]

For an observed sub-sigma-field \(\mathscr D\subseteq\sigma(X)\), the exact tower identity is
\(\operatorname{Var}(B\mid\mathscr D)=\Pi_\theta(U_\theta\mid\mathscr D)+\operatorname{Var}(\ell_\theta\mid\mathscr D)\).
Conditional contraction, (4), and (27) prove the constant-\(28\) version claimed after (4). Finally \(M\ge a^2\) implies \(a^{2-2/p}\le M^{1-1/p}\), making the comparison with the stated higher-moment scale explicit.

## Opposite-endpoint failure

Let \(T(x)\) count the plus spins, and choose the binomial mode class \(C_n=\{T=3n/4\}\). On this class the pointwise likelihood ratio is constant:

\[
\frac{q_1(x)}{q_0(x)}
=\frac12e^{n\delta}(1+3^{-n/2}),
\qquad
\delta=\frac34\log3-\log2>0.
\tag{28}
\]

Define \(u_n\) by the exact equation

\[
f(u_n)=h_n:=\frac{n\delta}{2}-\log a
-\frac12\log2+\frac12\log(1+3^{-n/2}).
\tag{29}
\]

For sufficiently large \(n\), \(h_n>0\), and strict monotonicity gives a unique positive solution. Solving explicitly gives

\[
u_n=\frac{\log n+\log(e^{h_n/n}-1+1/n)}{2\log n}
\longrightarrow\frac12,
\]

\[
\frac{f'(u_n)}{an}
=1-(1-1/n)e^{-h_n/n}
\longrightarrow\rho:=1-e^{-\delta/2}>0.
\tag{30}
\]

Thus \(0<u_n<1\) and \(f'(u_n)\ge\rho an/2\) for all sufficiently large \(n\). Equations (28)–(29) make the two summands of \(g_{u_n}(x)\) equal on \(C_n\), so \(r_{u_n}=z_{u_n}=1/2\) there. By (23)–(24),

\[
U_{u_n}(x)\ge\tfrac12 f'(u_n)^2
\ge\frac{\rho^2a^2n^2}{8},\qquad x\in C_n.
\tag{31}
\]

An elementary atom bound suffices. Under \(q_+\), \(T\) is binomial with mean \(3n/4\), variance \(3n/16\), and mode \(3n/4\). Chebyshev gives mass at least \(13/16\) to \(|T-3n/4|<\sqrt n\), an interval containing at most \(3\sqrt n\) integers. Its largest atom is the mode, so \(q_+(C_n)\ge1/(4\sqrt n)\). Since \(Z(0,0)=1+2b+w\le4\),

\[
q_1(C_n)\ge\frac1{8\sqrt n},\qquad
P_0(C_n)\ge\frac{wq_1(C_n)}4
\ge\frac1{32a^2\sqrt n}.
\tag{32}
\]

Combining (17), (31), and (32), and using \(M\le2a^3n\), gives the explicit lower bound

\[
\boxed{\quad
P_0\frac{U_{u_n}}{V_{u_n}}
\ge\frac{\rho^2n^{3/2}}{1536M}
\ge\frac{\rho^2\sqrt n}{3072a^3}.
\quad}
\tag{33}
\]

This tends to infinity. In particular \(P_0|U_{u_n}/V_{u_n}-1|\ge P_0(U_{u_n}/V_{u_n})-1\to\infty\). Jensen also makes every fixed higher absolute moment diverge.

The endpoint locations can be made exactly independent of \(n\). Replace each half-source by \(\widetilde H_\pm=u_nH_\pm\), so that \(\widetilde P_t=P_{u_nt}\) for \(0\le t\le1\). Then \(\widetilde U_t=u_n^2U_{u_nt}\) and \(\widetilde V_t=u_n^2V_{u_nt}\), leaving their ratio unchanged. Since eventually \(1/4\le u_n\le1\), all concentration, matching-moment, source-size, mixed-covariance, and third-response bounds above persist with universal constants, as does \(\widetilde V_t\asymp M\). The divergence in (33) is therefore an exactly fixed endpoint comparison \(\widetilde P_0(\widetilde U_1/\widetilde V_1)\to\infty\).

For entropy, use the event \(E_n=\{|T-n/2|\ge n/8\}\). The elementary Bernoulli exponential bound gives \(q_0(E_n)\le2e^{-n/32}\) and \(q_1(E_n)\ge1-e^{-n/32}\). Thus \(P_0(E_n)\ge w/8\) for \(n\ge64\). Since \(h_n/n\to\delta/2\), eventually \(h_n\ge\delta n/4\). Put \(\gamma=\min\{1/32,\delta/4\}>0\). Expanding \(g_{u_n}^2\), using \(Z(u_n,u_n)\ge e^{2h_n}\), and bounding each remaining component event probability by one gives

\[
P_{u_n}(E_n)
\le q_0(E_n)+we^{-2h_n}+2\sqrt w\kappa e^{-h_n}
\le5e^{-\gamma n}.
\]

\[
D(P_0\Vert P_{u_n})
\ge\frac{1}{8a^2}(\gamma n-\log5)-\log2.
\tag{34}
\]

The last step is binary data processing and the bound of binary entropy by \(\log2\). It proves the second assertion of (7). Since \(a=2\log n\), \(M\asymp n(\log n)^3\), and \(\log M\asymp\log n\), this lower bound is of order \(M/(\log M)^5\). The reflected square-root midpoint also obeys the exact identity \(D(P_0\Vert Q_{0,u_n})=\tfrac12D(P_0\Vert P_{u_n})+\log\mathcal A(P_0,P_{u_n})\); by (6), this reverse mixed entropy diverges as well.

## Scope

The independent fair sources add an extensive variance and strong full-source concentration, while canceling from the observed endpoint laws. The inactive posterior is negligible under its matching endpoint except on a very rare class. Changing to \(P_0\) gives that class enough mass to expose a conditional susceptibility of order \(a^2n^2\). Equations (25)–(27) quantify why all matching moments can remain small despite this opposite-law failure.

This retains the real two-half source algebra, a global scalar curvature bound, an extensive scalar third-response bound, the normalized conditional-exponential variance input, every matching \(p\)-moment with a uniform \(p^2\) factor, finite observed-spin energy, spin-flip symmetry, bounded total source, and extensive variance. It refutes an argument for fixed-strength endpoint transport that uses only those ingredients. The actual spatial signed-covariance control for arbitrary physical profiles, or a direct estimate after pinning, remains an additional possible input. The hidden activity coefficients grow as \(\log n\), and the joint model is not a cubic finite-range realization. No obstruction to a proof using that missing physical structure is claimed.

The [independent actual-file review](concentrated-half-source-obstruction-review.md) reconstructed every equation (1)–(34), the exact fixed-endpoint rescaling, and the scope statements, and passed without correction. The source author and coordinating lattice-response author separately read and reconstructed the complete source; the source author also read the complete written review. This remains a supporting source note; no canonical or navigation file or commit has been changed.
