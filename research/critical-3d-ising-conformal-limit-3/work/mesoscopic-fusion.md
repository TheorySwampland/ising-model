# Mesoscopic fusion and the cost of a replica perturbation

Written 2026-10-12, continuing from `aec4f3aa`. The unit entry was reread in full. The underlying law throughout the main result is the prescribed fixed critical free Ising state, with two independent copies. This note does not replace it by a block model or a varying-coupling example.

Conditional on the proposed spin scaling limit being Gaussian, positive point-split probes do recover a nonzero mesoscopic mixed response along a diagonal sequence. Thus the microscopic energy matching assumption in [Clock anisotropy](clock-anisotropy.md) can be avoided for these different probes. The same calculation determines their Fisher information: after normalizing the response to order one, the information diverges as the fusion scale shrinks. A separate exact argument proves asymptotic singularity under every fixed positive macroscopic replica tilt, already before fusion. Neither statement bounds the original fourth deficit from below.

The finite replica tangent used below is the elementary factorization in [Clock anisotropy, (13)–(15)](clock-anisotropy.md). The single-pair quadratic response and depleted-background deletion budget are already in [Clock response and deletion comparison, (12)–(18)](../../critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md). They are credited below, not presented as new transfer inequalities.

## Gaussian branch and positive pair probe

Assume, solely for this conditional investigation, that

\[
\Phi_N(f)=cN^{\Delta-3}\sum_{u\in\mathbb Z^3}f(u/N)\sigma_u
\]

converges in law in \(\mathcal S'\), with every fixed joint spin moment, to a centered Gaussian field of covariance

\[
C(x-y)=|x-y|^{-p},\qquad p=2\Delta,\qquad \tfrac12<\Delta<1.
\tag{1}
\]

The nominally relevant interval is \(\Delta<3/4\). All formulas below hold on the larger interval in (1), but only in that smaller interval does the unnormalized response grow as a positive power of \(N\).

Choose nonzero nonnegative \(f,b\in C_c^\infty(\mathbb R^3)\), and an even nonnegative \(\rho\in C_c^\infty(B(0,1/10))\) with integral one. Write \(X_N=\Phi_N(f)\). For \(\eta>0\), define

\[
h_{\eta,x}^{\pm}(y)=\eta^{-3}\rho((y-x\mp\eta e_1)/\eta).
\tag{2}
\]

The two supports are separated by a positive multiple of \(\eta\). At a lattice center \(x=k/N\), the common normalization

\[
d_{N,\eta}=N^{-3}\sum_u h_{\eta,k/N}^{+}(u/N)
=N^{-3}\sum_u h_{\eta,k/N}^{-}(u/N)
\]

is independent of \(k\), and tends to one as \(N\eta\to\infty\). For sufficiently large \(N\eta\), set

\[
B_{N,\eta,k}^{\pm}
=\frac{\sum_u h_{\eta,k/N}^{\pm}(u/N)\sigma_u}{N^3d_{N,\eta}},
\qquad P_{N,\eta,k}=B_{N,\eta,k}^{+}B_{N,\eta,k}^{-}.
\tag{3}
\]

Thus \(P_k\) is a positive weighted average of actual pair products \(\sigma_u\sigma_v\), each of separation comparable to \(r=N\eta\). Its pair weights have total mass one, and \(|P_k|\le1\). The two endpoints never coincide. Translations of each normalized endpoint kernel sum to one, so the total weighted endpoint load of the family \(\{b(k/N)P_k\}_k\) is at most \(2\|b\|_\infty\). The later information divergence does not result from unbounded endpoint multiplicity.

Let \(m_k=\mathbb EP_k\), keep this centering at the original law, and form the two-replica perturbation

\[
S_{N,\eta}=\sum_k b(k/N)
(P_k^\sigma-m_k)(P_k^\tau-m_k),
\qquad
H_{N,\eta}=c^4d_{N,\eta}^4N^{4\Delta-3}S_{N,\eta}.
\tag{4}
\]

All sums have finite support at fixed \(N,\eta\). The perturbation is a bounded local change of the original infinite state at that fixed scale, so its normalized tilted law

\[
\frac{d\nu_{N,\eta,u}}{d\mu^{\otimes2}}
=\frac{e^{uH_{N,\eta}}}{\mathbb Ee^{uH_{N,\eta}}}
\tag{5}
\]

is well-defined for every real \(u\). It is a new replica interaction; no claim identifies it with a change of the original nearest-neighbor pair couplings.

## Exact response and information

Write

\[
Y_{N,\eta,x}^{\pm}=\Phi_N(h_{\eta,x}^{\pm}),\qquad
E_{N,\eta,x}=Y_{N,\eta,x}^{+}Y_{N,\eta,x}^{-}
-\mathbb E[Y_{N,\eta,x}^{+}Y_{N,\eta,x}^{-}].
\]

Equation (3) gives the exact lattice identity

\[
H_{N,\eta}=N^{-3}\sum_kb(k/N)
E_{N,\eta,k/N}^{\sigma}E_{N,\eta,k/N}^{\tau}.
\tag{6}
\]

Let \(Z_N=e^{-i\pi/4}(X_N^\sigma+iX_N^\tau)/\sqrt2\), and put \(Q_N(u)=\mathbb E_{\nu_{N,\eta,u}}\operatorname{Re}Z_N^4\). At zero tilt, \(Q_N(0)=-\kappa_4(X_N)/2\). Replica independence gives

\[
\boxed{
L_{N,\eta}:=Q_N'(0)
=\frac32N^{-3}\sum_k b(k/N)
\operatorname{Cov}(X_N^2,Y_{N,\eta,k/N}^{+}Y_{N,\eta,k/N}^{-})^2.}
\tag{7}
\]

Every one-replica expectation has zero first derivative at \(u=0\). In particular the first derivative of \(\mathbb E|Z_N|^2\) vanishes; normalizing (7) by that variance squared does not add a first-order term.

The exact Fisher information at the original law is

\[
\boxed{
F_{N,\eta}:=\operatorname{Var}H_{N,\eta}
=N^{-6}\sum_{k,\ell}b(k/N)b(\ell/N)
\operatorname{Cov}(E_{N,\eta,k/N},E_{N,\eta,\ell/N})^2.}
\tag{8}
\]

The square arises because the replicas are independent. If \(\mathcal D_{N,\eta}(u)=D(\nu_{N,\eta,u}\Vert\mu^{\otimes2})\), finite-scale differentiation gives

\[
\mathcal D_{N,\eta}(0)=\mathcal D_{N,\eta}'(0)=0,
\qquad \mathcal D_{N,\eta}''(0)=F_{N,\eta}.
\tag{9}
\]

Equation (9) specifies an infinitesimal information cost. It does not give a uniform quadratic approximation for finite \(u\).

## Ordered Gaussian limit

First keep \(\eta>0\) fixed and send \(N\to\infty\). Set

\[
a_\eta^{\pm}(x)=C(f,h_{\eta,x}^{\pm}),
\qquad
\mathcal E_{i,\eta}(x)=\Phi_i(h_{\eta,x}^{+})\Phi_i(h_{\eta,x}^{-})
-C(h_{\eta,x}^{+},h_{\eta,x}^{-}),
\]

where \(\Phi_1,\Phi_2\) are independent copies of the hypothetical Gaussian limit. Define

\[
I_\eta=\int b(x)\mathcal E_{1,\eta}(x)\mathcal E_{2,\eta}(x)\,dx.
\tag{10}
\]

Then the assumed fixed-test convergence implies

\[
\begin{aligned}
H_{N,\eta}&\Longrightarrow I_\eta,\\
L_{N,\eta}&\longrightarrow L_\eta
=6\int b(x)[a_\eta^{+}(x)a_\eta^{-}(x)]^2\,dx,\\
F_{N,\eta}&\longrightarrow F_\eta
=\int b(x)b(y)\mathcal K_\eta(x-y)^2\,dx\,dy,
\end{aligned}
\tag{11}
\]

with convergence of each fixed moment in the first line. The Gaussian covariance kernel in the last line is

\[
\mathcal K_\eta(x-y)
=C(h_{\eta,x}^{+},h_{\eta,y}^{+})C(h_{\eta,x}^{-},h_{\eta,y}^{-})
+C(h_{\eta,x}^{+},h_{\eta,y}^{-})C(h_{\eta,x}^{-},h_{\eta,y}^{+}).
\tag{12}
\]

Here is a fixed-test justification of the spatial passage, without assuming convergence of moving microscopic probes. On any compact center set and at fixed \(\eta\), all sampled kernels, their center derivatives, and their absolute values are dominated by fixed positive smooth compact envelopes. Nonnegative even Ising correlations bound each fixed even moment for a signed dominated test by the corresponding envelope moment. The hypothesis in (1) bounds those moments uniformly in \(N\). The mean-value theorem and Hölder consequently give uniform \(L^q\) Lipschitz bounds for the smoothed fields, their centered quadratic products, and the replica products in (6), for every fixed finite \(q\). Approximate the center integral by a fixed finite Riemann sum. Joint moment convergence applies to that sum; the uniform Lipschitz bound pays the approximation error before its mesh is sent to zero. The same argument treats (7)–(8), and the lattice Riemann sum in (6). Thus only fixed smooth observations are used before \(\eta\) is varied.

## Fusion asymptotic and a mesoscopic diagonal

Let

\[
K=|\cdot|^{-p}*\rho*\widetilde\rho,
\qquad
k(v)=K(v)^2+K(v+2e_1)K(v-2e_1),
\qquad
A_\rho=\int_{\mathbb R^3}k(v)^2\,dv.
\tag{13}
\]

The kernel \(K\) is bounded near every finite point, and \(K(v)=O(|v|^{-p})\) at infinity. Therefore \(0<A_\rho<\infty\), because \(4p>3\). Scaling (12) gives

\[
\mathcal K_\eta(h)=\eta^{-2p}k(h/\eta).
\tag{14}
\]

Writing \(h_f=C*f\), continuity of this convolution and dominated convergence yield the sharp ordered asymptotics

\[
\boxed{
\begin{aligned}
L_\eta&\longrightarrow L_0
=6\int b(x)h_f(x)^4\,dx>0,\\
F_\eta&\sim A_\rho\,\eta^{3-4p}\int b(x)^2\,dx
=A_\rho\,\eta^{3-8\Delta}\int b(x)^2\,dx.
\end{aligned}}
\tag{15}
\]

For the second line, change variables \(y=x-\eta v\) in (11). The remaining factor \(\int b(x)b(x-\eta v)dx\) tends to \(\int b^2\), is bounded by \(\|b\|_2^2\), and is integrated against \(k(v)^2\). This proves the displayed constant, rather than only a power estimate.

Now choose any deterministic sequence \(\eta_j\downarrow0\). By (11), choose increasing thresholds \(N_j\), large enough that \(N_j\eta_j\ge j\), such that for all \(N\ge N_j\) the error in \(L_{N,\eta_j}\) is at most \(1/j\), the relative error in \(F_{N,\eta_j}\) is at most \(1/j\), and \(|d_{N,\eta_j}-1|\le1/j\). Use \(\eta_N=\eta_j\) for \(N_j\le N<N_{j+1}\). Then

\[
r_N=N\eta_N\longrightarrow\infty,\qquad r_N/N\longrightarrow0,
\tag{16}
\]

and (15) holds along the actual original-lattice probes with \(L_{N,\eta_N}\to L_0\) and \(F_{N,\eta_N}/F_{\eta_N}\to1\). This is the promised mesoscopic fusion statement. It uses the fixed critical state throughout and changes only the deterministic probes.

Equivalently, in terms of the bounded pair averages in (3),

\[
\sum_k b(k/N)\operatorname{Cov}(X_N^2,P_{N,\eta_N,k})^2
\sim\frac{2L_0}{3c^4}N^{3-4\Delta},
\tag{17}
\]

while

\[
\operatorname{Var}S_{N,\eta_N}
\sim c^{-8}A_\rho\!\left(\int b^2\right)
N^3r_N^{3-8\Delta}.
\tag{18}
\]

The factors \(d_{N,\eta_N}\to1\) were used in (17)–(18).

The infinitesimal response per Fisher cost therefore obeys

\[
\boxed{
\frac{L_{N,\eta_N}^2}{F_{N,\eta_N}}
\sim\frac{L_0^2}{A_\rho\int b^2}\,
\eta_N^{8\Delta-3}\longrightarrow0.}
\tag{19}
\]

In particular, for any further strengths \(u_N\) with bounded quadratic Fisher proxy \(u_N^2F_{N,\eta_N}\), the linearized angular gain \(u_NL_{N,\eta_N}\) tends to zero. Conversely, an order-one linearized gain has divergent quadratic Fisher proxy. This statement does not replace the actual finite-strength entropy in (9) by its quadratic term.

Bare diagonal convergence supplies no prescribed polynomial upper bound on \(r_N\), and no uniform perturbation radius. Such rates would be additional information.

## Positive quartic tilt is singular before fusion

There is a stronger, separate obstruction to positive fixed-strength transfer. For every fixed \(\eta>0\),

\[
\boxed{\mathbb Ee^{uI_\eta}=\infty\qquad\text{for every }u>0.}
\tag{20}
\]

To prove this, regress each Gaussian replica on its \(f\)-smearing. Let \(v=C(f,f)>0\), \(T_i=\Phi_i(f)/\sqrt v\), and write

\[
\Phi_i(h_{\eta,x}^{\pm})
=T_i\,a_\eta^{\pm}(x)/\sqrt v+R_{i,\eta}^{\pm}(x).
\]

The \(T_i\) are independent standard Gaussians, independent of the residual Gaussian fields. At fixed \(\eta\), these residual fields are smooth and bounded on the support of \(b\), almost surely. Conditional on them, \(I_\eta\) is a polynomial in \(T_1,T_2\) with leading degree-four term

\[
\frac1{v^2}\left(\int b(x)[a_\eta^{+}(x)a_\eta^{-}(x)]^2dx\right)T_1^2T_2^2.
\tag{21}
\]

Its coefficient is strictly positive, and every other term has total degree at most three. On \(T_1=t\), \(T_2\in[t,t+1]\), for sufficiently large \(t\), the positive quartic term dominates the lower terms and the Gaussian quadratic density. Integrating over this strip diverges. This holds for almost every residual realization and proves (20).

Consequently, the fixed-\(\eta\) original-lattice normalizers in (5) satisfy

\[
Z_{N,\eta}(u):=\mathbb Ee^{uH_{N,\eta}}\longrightarrow\infty
\qquad(u>0),
\tag{22}
\]

by convergence in law in (11), tested against the bounded continuous functions \(\min(e^{ut},M)\), and then \(M\uparrow\infty\). Tightness of \(H_{N,\eta}\) under the original law gives the exact total-variation conclusion

\[
\boxed{\|\nu_{N,\eta,u}-\mu^{\otimes2}\|_{\rm TV}\longrightarrow1.}
\tag{23}
\]

Indeed, for \(A_M=\{|H_{N,\eta}|\le M\}\), the original probability is uniformly close to one when \(M\) is large, whereas

\[
\nu_{N,\eta,u}(A_M)\le e^{uM}/Z_{N,\eta}(u)\longrightarrow0.
\]

First let \(N\to\infty\), then \(M\to\infty\). In this paragraph total variation is normalized to lie in \([0,1]\).

There is also full-field non-tightness at this same fixed \(\eta\). Let \(\mathscr K\subset\mathcal S'\times\mathcal S'\) be compact. Its coordinate projections are pointwise bounded families of continuous linear functionals on the barrelled Schwartz space, hence equicontinuous by uniform boundedness. The test family \(\{h_{\eta,x}^{\pm}:x\in\operatorname{supp}b\}\) is compact in \(\mathcal S\). Consequently both smoothed fields are bounded uniformly over \(\mathscr K\) and all these tests. The original deterministic centering moments in (6) are uniformly bounded in \(N\) by the fixed-\(\eta\) envelope argument following (12). Since \(N^{-3}\sum_kb(k/N)\) is bounded, (6) gives \(|H_{N,\eta}|\le C_{\mathscr K,\eta}\) whenever \((\Phi_N^\sigma,\Phi_N^\tau)\in\mathscr K\). Therefore

\[
\boxed{
\nu_{N,\eta,u}\{(\Phi_N^\sigma,\Phi_N^\tau)\in\mathscr K\}
\le\frac{e^{uC_{\mathscr K,\eta}}}{Z_{N,\eta}(u)}
\longrightarrow0
\qquad(\eta>0,\ u>0).}
\tag{23a}
\]

Thus the tilted pair of rescaled fields escapes every compact set and is not tight at the original normalization. The argument works for compact sets in either the weak or strong dual topology on \(\mathcal S'\). Its compact-set bound depends on \(\eta\); no analogous full-field escape statement is inferred here for a shrinking-separation diagonal.

The diagonal thresholds in (16) may additionally be enlarged so that (23) holds along that same mesoscopic diagonal for one prescribed positive \(u\), or for a countable specified list of positive strengths. This is an existence statement about a chosen diagonal; no uniformity for arbitrary rates of \(\eta_N\downarrow0\) is inferred.

Divergent Fisher information in (15) and actual singularity in (23) are distinct facts. For example, a fixed Gaussian scalar record gives \((X_1^2-1)(X_2^2-1)\) finite variance at zero tilt but already has an infinite positive exponential moment for every positive strength. Finite Fisher information alone therefore would not repair this positive quartic tilt.

## Original pair transfer and its limitation

For one actual pair \(e=uv\), let \(m_e=\mathbb E\sigma_u\sigma_v\), \(V=\mathbb EX^2\), \(D=-\kappa_4(X)\), and \(A_e=\partial_{J_e}V\). The existing binary-tilt quadratic identity implies

\[
\partial_{J_e}^2D+2m_e\partial_{J_e}D=6A_e^2.
\tag{24}
\]

This directly identifies the centered replica tangent with curvature in a genuine pair-coupling direction. For completeness, \(V''=-2m_eV'\), and the same formula holds for the derivative of \(\mathbb EX^4\); differentiating \(D=3V^2-\mathbb EX^4\) gives (24).

The credited [deletion budget](../../critical-3d-ising-conformal-limit-defect/work/clock-response-comparison.md#deletion-response) transfers squared responses of existing positive bonds to \(D\), but measures each response in its successive depleted background. Mesoscopic pairs in (3) are new interaction pairs. Their Gaussian-branch response in (17) is measured in the unmodified original law. Neither replacing the bonds by these pairs nor replacing depleted responses by original responses is authorized by that budget.

There is an exact further obstruction to using a uniform negative centered replica tilt to obtain an endpoint floor. It holds for one pair in the actual fixed critical state, without any Gaussian assumption. Put \(g=G(u,v)\in[0,1)\), \(a=\sigma_u\sigma_v\), \(a'=\tau_u\tau_v\), and tilt the replica law by \(e^{-s(a-g)(a'-g)}\). Since \(a,a'\) are independent signs of mean \(g\), direct summation gives

\[
\mathbb E_s[aa']\ge0
\quad\Longleftrightarrow\quad
\log\cosh(2\operatorname{atanh}g+2sg)\ge2s.
\tag{25}
\]

For \(0<g<1\), the left side minus the right side is strictly decreasing in \(s\), from \(\log[(1+g^2)/(1-g^2)]\) to minus infinity. Its unique zero satisfies

\[
\frac12\log\frac{1+g^2}{1-g^2}
\le s_*(g)\le
\frac1{2(1-g)}\log\frac{1+g^2}{1-g^2},
\qquad s_*(g)\sim g^2\quad(g\downarrow0).
\tag{26}
\]

These inequalities follow by bounding the derivative between \(-2\) and \(-2(1-g)\). At \(g=0\), the moment is negative for every \(s>0\). Because \(aa'=z_u^2z_v^2\) is itself a charge-four clock moment, no argument preserving all nonnegative charge-four moments can use a pair-independent negative interval as \(g\to0\). Equation (25) concerns the single-pair deformation; it is not a claimed sign formula for simultaneous overlapping pair deformations.

## Research boundary

The conditional matching problem is solved here for a specific family of positive mesoscopic pair averages, with all limits and normalizations retained. This is stronger than merely positing a local-energy matching coefficient. The result does not identify the microscopic nearest-neighbor energy field with the Gaussian square, an identification not expected automatically in the interacting model.

The unproved conversion is a model-specific mechanism that turns these original-law mesoscopic responses into a positive original fourth deficit while controlling the actual change of law. Endpoint load, the finite first derivative, the nominally relevant power in (17), and a quadratic Fisher expansion do not perform that conversion. The explicit cost (19), positive-tilt singularity (23), and single-pair sign threshold (26) delimit three concrete proposed transfers without refuting the original scaling-limit problem.

The coordinating research agent requested the mesoscopic continuation and emphasized the distinction between Fisher cost and finite-strength entropy. The delegated clock Ward probe derived (25)–(26). No varying-coupling comparison model is used in the conclusions above. No independent review or literature-wide novelty claim is made.
