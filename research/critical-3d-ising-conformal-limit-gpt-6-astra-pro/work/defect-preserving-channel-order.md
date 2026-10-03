# Direct channel order for the fourth-defect information contrast

Research date: 2026-10-03. Read baseline: `1a30029050db5831c5200b34fb7ec8aedd4dd3f2`. The common-posterior Bochner identity leaves an unresolved covariance/gradient form. This note takes a complementary route: retain the difference of odd and even source information instead of bounding the two separately. Conditional FKG gives a sign for its local gain, so scalar channel comparisons can be applied to the DIFFERENCE itself. An integrated-in-strength comparison then avoids an assumed continuity modulus for growing-volume information curves. No critical non-Gaussian limit is proved here.

## 1. The source contrast and its exact range

Work on a finite zero-field ferromagnetic Ising graph with free boundary and finite nonnegative pair couplings. Take independent matched replicas sigma,sigma', a finitely supported nonnegative source w, and

\[
 M=\sum_xw_x\sigma_x,\quad M'=\sum_xw_x\sigma'_x,\quad
 X_i=\sigma_i\sigma'_i,\quad V=\mathbb EM^2>0,\quad
 D_4=3V^2-\mathbb EM^4.
\]

Let Y be independent coordinate observations of X on a selected set D. Every coordinate channel depends on the replicas only through its own X_i. Define

\[
 I_e(Y)=\operatorname{Var}\mathbb E[M^2\mid Y],\quad
 I_o(Y)=\operatorname{Var}\mathbb E[MM'\mid Y],\quad
 \Delta(Y)=I_o(Y)-I_e(Y).
 \tag{1}
\]

The contrast Delta is not a variance; information inequalities for its two terms cannot in general be subtracted. The source sign and the coordinate-channel restriction below are essential.

Put A_+=(M+M')^2/4 and A_-=(M-M')^2/4. Conditional on the COMPLETE overlap configuration, the unprimed spins in its plus and minus sets are independent Ising models with couplings 2K. Thus Cov(A_+,A_-|X)=0. If U is the plus set, then

\[
 a(U):=\mathbb E[A_+\mid X]
   =\Big\langle\Big(\sum_{i\in U}w_i\sigma_i\Big)^2\Big\rangle_{U,2K},
 \qquad b(U):=\mathbb E[A_-\mid X]=a_{V(\mathcal G)\setminus U}.
 \tag{2}
\]

Finite GKS implies that a is increasing in U and b is decreasing. The overlap law is log-supermodular. For completeness its weight is Z_{2K}(U)Z_{2K}(U^c). The ratio Z(S union {v})/Z(S) is

\[
 2\prod_{i\in S}\cosh(2K_{iv})
 \sum_{\substack{T\subset S\\|T|\text{ even}}}
    \Big(\prod_{i\in T}\tanh(2K_{iv})\Big)\langle\sigma_T\rangle_{S,2K}.
\]

All terms are nonnegative, and GKS increases the old terms on enlarging S; new terms and cosh factors are also nonnegative. This proves log-supermodularity of Z(S), hence that of the full overlap law. Conditioning on observations on a subset still uses this full law. Multiplication by arbitrary nonnegative one-coordinate likelihoods preserves the lattice condition. Zero likelihoods are handled by coordinate restrictions or limits.

Replica exchange gives E[A_+|Y]=(e+o)/2 and E[A_-|Y]=(e-o)/2, where e=E[M^2|Y] and o=E[MM'|Y]. A direct expansion and total covariance give

\[
 \operatorname{Cov}(A_+,A_-)=-D_4/8,\qquad
 \boxed{\Delta(Y)=D_4/2+4\mathbb E\operatorname{Cov}(A_+,A_-\mid Y).}
 \tag{3}
\]

The last conditional covariance is the covariance of a(X) and b(X) under the posterior overlap law and is nonpositive by FKG. Section 2 proves Delta(Y)>=0. Consequently

\[
 \boxed{0\le\Delta(Y)\le D_4/2\le V^2.}
 \tag{4}
\]

The final inequality uses E M^4 >= V^2. If every graph vertex is observed perfectly, equality Delta=D_4/2 holds by Cov(A_+,A_-|X)=0. For a proper observed marginal, perfect observation need not attain it. Empty observation gives Delta=0.

The model-specific inputs are finite GKS and FKG. The conditional color argument was rechecked rather than importing a continuum statement from the predecessor. The same local-gain argument below applies more generally to a log-supermodular sign law and targets with respectively increasing and decreasing conditional means.

## 2. Positive exact local gain: a stronger conclusion than separate information order

Fix a coordinate i and let O contain every other observation, with its actual marginal law unchanged. Conditional on O, write

\[
 m=\mathbb E[X_i\mid O],\quad
 c_e=\operatorname{Cov}(M^2,X_i\mid O),\quad
 c_o=\operatorname{Cov}(MM',X_i\mid O).
\]

From (2) and posterior FKG,

\[
 \alpha_i=\operatorname{Cov}(A_+,X_i\mid O)\ge0,\quad
 \beta_i=\operatorname{Cov}(A_-,X_i\mid O)\le0,
\]

\[
 c_e=\alpha_i+\beta_i,\quad c_o=\alpha_i-\beta_i,\quad
 \boxed{W_i:=c_o^2-c_e^2=-4\alpha_i\beta_i\ge0.}
 \tag{5}
\]

This sign is preserved after any collection of independent coordinate observations. It need not survive replacing those observations by a coupled block readout.

For a binary-input symmetric-output channel at i, let nu=(k_++k_-)/2 be its fair-input output law and delta=(k_+-k_-)/(k_++k_-) its signed likelihood statistic. Under nu, delta has a symmetric law. Binary regression and pairing its two signs show that the conditional increase of I_H is Cov(H,X_i|O)^2 F(m^2), with

\[
 F(u)=\mathbb E_\nu\frac{\delta^2}{1-u\delta^2}.
\]

Subtracting the TWO EXACT gain identities, using (5), proves

\[
 \boxed{\Delta(O,Y_i)-\Delta(O)
       =\mathbb E_O[W_i F(m^2)]\ge0.}
 \tag{6}
\]

Deterministic conditional inputs have c_e=c_o=0 and contribute zero. No target information is supplied by independent channel flags alone. Iterating (6) from empty observation proves the lower bound in (4).

A binary symmetric channel of squared reliability q_i has delta^2=q_i. Fixing the other channels, its dependence is therefore exactly

\[
 \Delta(q_i)=\Delta(0)+
 \mathbb E_O\frac{q_iW_i}{1-q_i m^2}.
 \tag{7}
\]

For every k>=1 and 0<=q_i<1,

\[
 \boxed{\partial_{q_i}^{\,k}\Delta
 =k!\mathbb E_O\frac{W_i m^{2k-2}}{(1-q_i m^2)^{k+1}}\ge0.}
 \tag{8}
\]

The coefficient for k=1 uses m^0=1, including m=0. Every coordinate is monotone and convex with the others fixed; all its higher same-coordinate derivatives are nonnegative. This does NOT give a sign for derivatives along a simultaneous multi-coordinate ray.

## 3. Direct full Gaussian/binary comparison for Delta

For any symmetric-output coordinate channel, define

\[
 r_- =\mathbb E_\nu\delta^2,\qquad
 J=\mathbb E_\nu\frac{\delta^2}{1-\delta^2},\qquad
 r_+=J/(1+J),
 \tag{9}
\]

with r_+=1 if J is infinite. The scalar gain obeys

\[
 \frac{r_-}{1-u r_-}\le F(u)\le\frac{r_+}{1-u r_+},\quad 0\le u<1.
 \tag{10}
\]

Here is the short proof fixing the applicable order. If R(u)=F(u)/(1+uF(u)), then

\[
 R'(u)=\frac{\operatorname{Var}_\nu[\delta^2/(1-u\delta^2)]}
                    {(1+uF(u))^2}\ge0.
\]

Its endpoint values are (9). Inverting the increasing map r -> r/(1-ur) yields (10). These endpoints are the sharp scalar all-prior explained-variance comparators; no additional optimality assertion is made for the restricted fixed Ising source family.

Because W_i>=0, (10) can be multiplied by W_i and averaged in (6). Replace channels one coordinate at a time. The distribution of the other outputs stays unchanged, their posterior retains the FKG sign (5), and the same argument remains valid at every replacement. Hence

\[
 \boxed{\Delta(\otimes_i\mathsf B_{r_{-,i}})
 \le\Delta(\otimes_i\mathsf E_i)
 \le\Delta(\otimes_i\mathsf B_{r_{+,i}}).}
 \tag{11}
\]

Here B_r means squared reliability r, not bit-flip probability. This is a theorem about the contrast ITSELF. It is not a subtraction of previously established individual channel inequalities, and it does not claim a Blackwell degradation of the continuous output.

For Y_i=sqrt(s_i)X_i+Z_i, delta_i(y)=tanh(sqrt(s_i)y), and elementary Gaussian integration gives

\[
 q_-(s)=\mathbb E\tanh^2(s+\sqrt{s}Z),\qquad
 J_s=(e^{4s}-1)/4,\qquad
 q_+(s)=\frac{e^{4s}-1}{e^{4s}+3}.
\]

For example J_s=E_{nu_s}sinh^2(sqrt(s)Y) follows from the Gaussian exponential moment. Inserting these in (11) proves the exact all-coordinate bracket for the fourth-defect contrast. There is no graph-size factor, discarded output tail, source projection or small-s assumption. Arbitrary observation marginals and source sites outside them are allowed.

The elementary parameter bounds that will be used next are

\[
 q_-(s)\ge s/(1+s),\qquad q_+(s)\le s/(1-3s)\quad(0\le s<1/4).
 \tag{12}
\]

The first is scalar linear regression for a fair sign through Gaussian noise. For the second use e^{4s}<=1/(1-4s) in the increasing expression for q_+. They were also established in the earlier bracketing note, which now gains the direct-contrast application.

## 4. A finite-system response calculation and an explicit regularity guard

Let F_i=E[M sigma_i], C_ij=G(i,j)^2, and d_ij=Cov(M^2,X_iX_j)=G(i,j)Cov(M^2,sigma_i sigma_j). For one observed site, Delta(q_i)=q_i F_i^4 exactly.

For two sites i,j the complete expression is

\[
 \boxed{\Delta_{ij}(q_i,q_j)=
 \frac{q_iF_i^4+q_jF_j^4-q_iq_j(2C_{ij}F_i^2F_j^2+d_{ij}^2)}
 {1-q_iq_jC_{ij}^2}.}
 \tag{13}
\]

This follows by the two-sign Fourier density 1+sqrt(q_iq_j)C_ij u_i u_j; the odd target numerator is sqrt(q_i)F_i^2u_i+sqrt(q_j)F_j^2u_j, and the centered even numerator is sqrt(q_iq_j)d_ij u_i u_j.

For a fixed finite system, take q_i=lambda a_i with a_i>=0, and set

\[
 \mathcal A_a=\sum_i a_iF_i^4,\quad
 \Lambda_a=\|\operatorname{diag}(\sqrt a)C\operatorname{diag}(\sqrt a)\|,
\]

\[
 S_a=\sum_{i<j}a_i a_j(2C_{ij}F_i^2F_j^2+d_{ij}^2).
\]

Analyticity of the finite channel law near zero and invariance under each reliability sign change give

\[
 \boxed{\Delta(\lambda a)=\lambda\mathcal A_a-\lambda^2 S_a+O_{\mathcal G,w,a}(\lambda^3),
 \qquad 0\le S_a\le3\Lambda_a\mathcal A_a.}
 \tag{14}
\]

Each mixed coefficient of order two is determined by (13). Same-coordinate quadratic coefficients vanish since the one-site expression is linear. The finite four-spin GKS/Wick bound gives 0<=d_ij<=2G_ij F_iF_j. Thus S_a<=6 sum_{i<j}a_i a_j C_ij F_i^2F_j^2 <=3 z^T C_a z <=3 Lambda_a A_a, with z_i=sqrt(a_i)F_i^2. The diagonal contributions are not subtracted incorrectly or assigned extra observed points. This uses only the finite four-point inequality, not a claimed sign for a higher Ursell coupling derivative.

No bound uniform in volume on the O(lambda^3) term is established. In particular (14) is NOT the all-q lower bound Delta>=lambda A_a-3lambda^2 Lambda_a A_a. Same-coordinate positivity in (8) cannot justify such a conclusion by taking a simultaneous third derivative: already on a single Ising edge with tanh K=4/5 and M=sigma_1+sigma_2,

\[
 \Delta(q,q)=\frac{162q(1328q-2025)}{25(16q-25)(16q+25)},\qquad
 \left.\frac{d^3}{dq^3}\Delta(q,q)\right|_{q=4/5}
 =-\frac{90003762560000}{72704331095067}<0.
 \tag{15}
\]

This guard is at strong signal and does not refute a small-qB estimate. It refutes the unrestricted simultaneous-third-derivative sign. For the two-site expression, the exact remainder beyond its quadratic numerator is nonnegative on the physical strength interval because Delta>=0 and the denominator lies in (0,1]; that special fact is not asserted on general graphs.

## 5. Integrated scale matching without an information continuity hypothesis

Let B=||C|| on a nonempty observed set, and define normalized strength curves

\[
 F_B(\alpha)=\Delta(\mathsf B_{\alpha/B}^{\otimes D})/V^2,\qquad
 G_B(\alpha)=\Delta(\sqrt{\alpha/B}X+Z)/V^2.
 \tag{16}
\]

They are nondecreasing and between zero and d=D_4/(2V^2)<=1. For F_B monotonicity follows from (7); Gaussian monotonicity follows either from the exact arbitrary-prior gain and scalar Gaussian degradation, applied with (5), or from the same coordinate replacement argument. Let 0<T<B/6. By (11)--(12), for 0<=alpha<=T,

\[
 F_B\!\left(\frac{B\alpha}{B+\alpha}\right)
 \le G_B(\alpha)\le
 F_B\!\left(\frac{B\alpha}{B-3\alpha}\right).
 \tag{17}
\]

Put delta_-=T^2/(B+T) and delta_+=3T^2/(B-3T). Each argument on the left or right differs from alpha by at most delta_- or delta_+, respectively. Monotonicity therefore bounds

\[
 |G_B(\alpha)-F_B(\alpha)|
 \le F_B(\alpha+\delta_+)-F_B((\alpha-\delta_-)_+).
\]

For any nondecreasing function in [0,d], integrating a translation difference on [0,T] costs at most its translation length times d. Extend F_B as zero to negative arguments; this agrees with F_B(0)=0. All positive arguments here are below B, so the binary experiment stays well defined. This proves

\[
 \boxed{\int_0^T|G_B(\alpha)-F_B(\alpha)|\,d\alpha
 \le(\delta_-+\delta_+)\frac{D_4}{2V^2}
 \le\frac{7T^2}{B}\frac{D_4}{2V^2}\le\frac{7T^2}{B}.}
 \tag{18}
\]

This is a genuine discrepancy estimate for the contrast curves, averaged in strength. It does not assume equicontinuity, a limiting curve, or an upper bound on any strength derivative. It is not a pointwise error estimate; sharp moving transitions need not obey one.

For any sequence with B_N -> infinity, bounded monotone curves have a Helly subsequence on every compact strength interval. A diagonal selection gives one nondecreasing limit at its continuity points. Equation (17), or (18) plus monotonicity, makes the Gaussian and binary subsequences have the SAME limit at every such point and in local L1. There can be at most countably many discontinuities. This establishes subsequential compactness/equivalence of these scalar information curves, not convergence or uniqueness of the field theory.

The previously checked critical bubble theorem and the finite-window Rayleigh count prove B_N>=c sqrt(log N) for FULL cubic observation windows in the specified INFINITE critical free state. Hence (18) applies there and gives an O_T((log N)^(-1/2)) integrated discrepancy for arbitrary nonzero finitely supported nonnegative sources, which may vary with N. It does not identify a finite free cube with an infinite-state marginal. Passing the finite-graph identities to a fixed finite marginal uses finite spin moments and bounded sources; no continuum CFT input is used.

An averaged-in-strength non-Gaussianity target is consequently sufficient: for fixed T, a lower bound liminf integral_0^T F_{B_N}(alpha) d alpha >=c>0 implies

\[
 \liminf_N D_{4,N}/V_N^2\ge2c/T>0,
 \tag{19}
\]

and the same conclusion follows from the Gaussian curve by (18). Such a positive area lower bound is NOT proved. In the homogeneous ray, put A=sum_i F_i^4. Then (14) gives F'_B(0)=r=A/(BV^2) and -6r<=F''_B(0)<=0; these initial jets alone do not supply (19). For example delta arctan(alpha/delta) has derivative one and second derivative zero at zero yet its entire bounded-interval area vanishes as delta ->0. This is only a logical guard, not an Ising example.

## 6. Evidence and remaining work

The [source record](../input/sources/defect-channel-order.json) identifies the finite correlation inequalities and the checked critical bubble input.

The standalone checker separately computes original spin/replica moments, complete BMS output tables, and punctured scalar gains. It verifies direct contrast bracketing, all conditional W_i signs, same-coordinate derivatives through order four, origin coefficients, exact two-site derivatives, and the integrated shift algebra on discontinuous step functions. It includes zero couplings, source-bearing hidden sites, disconnected components, edge-sharing squares and cubic-cell marginals. No Gaussian quadrature or rounded eigenvalue is an acceptance test. The Gaussian constants and all-size integrated estimate follow from the analytic proofs above.

The common-posterior operator problem remains available. This note does not bound its critical gradient-weighted covariance term. It instead proves that a direct positive contrast or area estimate can be transferred between complete Gaussian and binary experiments without first bounding even source information or postulating continuity of an information curve. The relevant positive-area bound, full field existence/uniqueness, pure-power normalization and special conformal covariance all remain unresolved in this unit.

Evidence is a written proof, self-review and reproducible exact local checks; no independent-agent, proof-assistant or literature-wide novelty claim is made. Only the continuation unit is modified.
