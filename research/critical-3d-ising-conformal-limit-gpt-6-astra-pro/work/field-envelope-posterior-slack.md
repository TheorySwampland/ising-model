# Field envelopes, arbitrary pin patterns, and nonlinear posterior slack

Research date: 2026-10-05. Read starting remote main: `b92730d18d55ffd4b03a183ccee25a901d0653c6`. Original obligations investigated: O1/O2 through the arbitrary-support phase comparison, and O3 through the full microscopic posterior. The preceding series-parallel batch is pending publication and is kept as a separate, byte-preserved patch. The predecessor remains read-only. No original obligation is discharged.

This note removes graph and support-size restrictions for a REAL-field covariance comparison and an independently SIGN-AVERAGED phase comparison. It does not prove the deterministic characteristic-modulus order needed by the growing-source Lee--Yang route. A consequence for arbitrary many prescribed spin observations bounds the entire nonlinear posterior-mean advantage by an all-plus Schur slack; an exact path example shows that this slack supplies no reverse lower bound. These are finite-model deductions and their fixed-support critical-state consequences, not a new scaling limit or a positive limiting fourth defect.

## 1. Two ghosts encode an arbitrary magnetic envelope

On any finite graph use finite pair couplings K_ij>=0 and dimensionless external field h, with Gibbs factor exp(sum K_ij sigma_i sigma_j+sum h_i sigma_i). Denote its connected covariance by C_h. Let H be a finite real vector satisfying H_i>=|h_i| at every site. Then

\[
 \boxed{C_H\preceq C_h.}                                  \tag{1}
\]

The matrix order tests EVERY signed linear probe. Neither connectedness nor a bound on the number of sites, nonzero fields, or graph cycles is required. In particular C_|h|<=C_h; this is not the generally false assertion C_h<=C_0 for signed h in Loewner order.

The input is Ding--Song--Sun (DSS), arXiv:2107.09243v3, Corollary 1.3 (1.4): each connected spin covariance at any signed real field is bounded by its zero-field value. A scalar covariance as a function of all fields consequently has negative-semidefinite Hessian at zero. Thus on a zero-field pair ferromagnet,

\[
 T_{ij}=-\kappa_4(\sigma_x,\sigma_y,\sigma_i,\sigma_j)
 \succeq0                                                  \tag{2}
\]

for each fixed spin pair x,y. This is a Hessian deduction, not a claim that entrywise DSS domination itself is Loewner domination. The prior [two-terminal note](two-terminal-four-phase-response.md) already derived the corresponding two-pin order. Its short calculation is reconstructed here because the two-ghost encoding changes the support quantifier.

Add two new spins x,y with a positive finite direct coupling, say tanh K_xy=1/3, and couplings

\[
 a_i=(H_i+h_i)/2\quad\hbox{from x to i},\qquad
 b_i=(H_i-h_i)/2\quad\hbox{from y to i}.                    \tag{3}
\]

All are nonnegative. There are no site fields in this enlarged graph. Conditional on x=y=+ it gives exactly field H on the original graph; conditional on x=+,y=- it gives exactly h. The direct ghost edge contributes only a constant within either normalized sector. It ensures 0<g:=E sigma_x sigma_y<1 even in degenerate disconnected examples; finite energy supplies the strict upper inequality.

Let I be the original sites, p_i=E sigma_x sigma_i, q_i=E sigma_y sigma_i in the enlarged zero-field graph. Repeated-label cumulants give the terminal block 2g[[1,g],[g,1]] and columns T_Ix=2gp, T_Iy=2gq. Its Schur complement is

\[
 S=T_{II}-\frac{2g}{1-g^2}
 (pp^T+qq^T-gpq^T-gqp^T)\succeq0.                         \tag{4}
\]

The conditional means are (p+q)/(1+g) and (p-q)/(1-g). Writing r_ij=E sigma_i sigma_j and d_ij=E sigma_x sigma_y sigma_i sigma_j, their raw second moments are (r+d)/(1+g) and (r-d)/(1-g), respectively. Subtracting their respective mean products gives exactly

\[
 C_h-C_H=C^{+-}-C^{++}=2S/(1-g^2),                         \tag{5}
\]

proving (1). This proof uses the established DSS input, not coupling monotonicity of fourth cumulants. It does not use a covariance inverse on the infinite lattice. Sources and scope are recorded in [the source file](../input/sources/field-envelope-posterior-slack.json).

## 2. All-plus minimizes covariance among arbitrary many pin patterns

Start now in a nonnegative background q>=0. Fix a finite set S of spins and any pattern eta in {+,-}^S. On R=V\S its conditional field and its all-plus envelope are

\[
 h_i^\eta=q_i+\sum_{s\in S}K_{is}\eta_s,\qquad
 H_i=q_i+\sum_{s\in S}K_{is},\qquad |h_i^\eta|\le H_i.
\]

Internal edges of S and fields there contribute only sector constants. Apply (1) on R to obtain

\[
 \boxed{C_{R\mid S+}\preceq C_{R\mid S\eta}
        \quad\hbox{for every eta}.}                       \tag{6}
\]

Every sector has positive probability at finite couplings and finite initial fields. No restriction on |S| is present. Principal restriction permits any observed target set I disjoint from S. This is an all-plus lower covariance bound, not a total order between arbitrary two patterns, and not the earlier Gaussian-Schur upper bound for every pattern. It is not free vertex deletion: the boundary fields in (6) are retained.

There is an exact full-posterior consequence. Work under the original q state and let Gamma be its connected covariance on I union S. Put mu_I=E sigma_I, mu_S=E sigma_S, and

\[
 m(\sigma_S)=E[\sigma_I\mid\sigma_S],\quad
 \widehat m=\mu_I+\Gamma_{IS}\Gamma_{SS}^{-1}(\sigma_S-\mu_S),
\]
\[
 L=\Gamma_{IS}\Gamma_{SS}^{-1}\Gamma_{SI},\quad
 P=\operatorname{Cov}(m),\quad
 R=P-L,\quad \mathcal S=\Gamma_{II}-L-C_{I\mid S+}.
\]

The inverse is of a FINITE positive definite marginal covariance. For an empty observation set use L=0 and C_(I|S+)=Gamma_II. Linear regression orthogonality and total covariance give

\[
 R=E[(m-\widehat m)(m-\widehat m)^T]\succeq0,
 \qquad P=\Gamma_{II}-E C_{I\mid S\eta}.
\]

Equation (6) therefore proves the full matrix sandwich

\[
 \boxed{0\preceq R\preceq\mathcal S,\qquad
 \mathcal S-R=E C_{I\mid S\eta}-C_{I\mid S+}\succeq0.}    \tag{7}
\]

This controls ALL nonlinear functions of the complete observed spin vector, through its true conditional mean. No truncation of the record, approximate Gaussian law or small density assumption is used. It also rederives C_(I|S+)<=Gamma_II-L without importing the previous Schur-pinning proof. The posterior is weighted by actual pattern probabilities, not the uniform pattern law.

For a real linear target X=w^T(sigma_I-mu_I) with V=w^T Gamma_II w>0,

\[
 \boxed{E|E[X\mid\sigma_S]-w^T(\widehat m-\mu_I)|^2
        =w^TRw\le w^T\mathcal S w.}                      \tag{8}
\]

Thus the criterion

\[
 w_N^T\mathcal S_N w_N/V_N\longrightarrow0               \tag{8a}
\]

is sufficient for asymptotic linear sufficiency of the entire prescribed observation set, whatever its cardinality. No such vanishing slack has been proved for the actual critical model. This criterion controls posterior means only; no concentration of the conditional variance or Gaussian shape of the posterior is asserted. For a mask chosen INDEPENDENTLY of the spins, (7)--(8) hold for each mask and can then be averaged. Adaptive spin-dependent selection requires its likelihood and is not covered by that averaging.

## 3. Spin-product comparison and arbitrary-support averaged phases

A separate, elementary consequence of the same two-ghost encoding uses only zero-field GKS. For every subset A of the original sites,

\[
 \boxed{|E_h\sigma_A|\le E_H\sigma_A,\qquad
        \sigma_A=\prod_{i\in A}\sigma_i.}                 \tag{9}
\]

For completeness its normalization and signs can be seen directly. If |A| is even, let r=E sigma_A and d=E sigma_x sigma_y sigma_A in the enlarged zero-field graph. Then

\[
 (E_H\sigma_A)^2-(E_h\sigma_A)^2
 =\frac{4(d-gr)(r-gd)}{(1-g^2)^2}\ge0,                    \tag{10}
\]

since GKS gives d>=gr and r>=gd by using overlapping spin products. Also E_H sigma_A=(r+d)/(1+g)>=0. If |A| is odd, set p=E sigma_x sigma_A and q'=E sigma_y sigma_A. The corresponding formula is

\[
 (E_H\sigma_A)^2-(E_h\sigma_A)^2
 =\frac{4(p-gq')(q'-gp)}{(1-g^2)^2}\ge0.                 \tag{11}
\]

GKS gives both factor signs and (p+q')/(1+g)>=0. Empty A gives equality, and repeated labels are reduced modulo two. No literature-priority claim for this spin-product inequality or the ghost device is made.

Fix any finite phase support D and arbitrary real theta_i. Let epsilon_i be INDEPENDENT fair signs, independent of the Ising spins, and write phi_h(theta)=E_h exp(i sum_D theta_i sigma_i). Expanding each spin exponential and using Walsh orthogonality over epsilon gives

\[
 E_\epsilon|\phi_h(\epsilon\theta)|^2
 =\sum_{A\subset D}(E_h\sigma_A)^2
       \prod_{i\in A}\sin^2\theta_i\prod_{j\in D\setminus A}\cos^2\theta_j.
\]

Subtracting and applying (9) proves

\[
 \boxed{E_\epsilon|\phi_H(\epsilon\theta)|^2
          \ge E_\epsilon|\phi_h(\epsilon\theta)|^2.}       \tag{12}
\]

There is no small-angle restriction, no support-size factor and no graph decomposition assumption. Cosine-zero phases are included directly. At theta_i=pi/4 the sum equals sum_s mu_h(sigma_D=s)^2 by the Walsh Parseval formula; (12) then orders the collision probabilities of these finite marginals.

For the original zero-field model and two pinned terminals x,y, their remaining fields H_i=K_xi+K_yi and h_i=K_xi-K_yi satisfy the envelope. Equation (12) proves the SIGN-AVERAGED version of the unrestricted two-terminal modulus question, on the entire graph and with arbitrarily many phased sites. Via the exact identity J_xy=(1-g^2)^2/4*(|phi_++|^2-|phi_+-|^2), it also proves E_epsilon J_xy(epsilon theta)>=0, with terminal phases irrelevant by their rotation identity.

This does NOT order the moduli at a prescribed theta. Independence of the phase signs removes off-diagonal Walsh interference terms whose individual signs are not controlled. A single common sign only complex-conjugates phi and performs no such removal. In particular (12) says nothing by itself about the positive geometric source at its actual Lee--Yang zeros, the centered motion of those zeros, or a summable normalization error. The deterministic series-parallel result remains a different theorem with a graph restriction.

## 4. Exact domain guards and the missing direction

On the three-site path with tanh K=1/2, observe its two endpoints and target the middle spin. Its conditional mean is (2/5)(sigma_0+sigma_2), hence already linear and R=0. Its zero-field Gaussian-Schur residual variance is 3/5, while its all-plus conditional variance is 9/25. Therefore

\[
 \mathcal S=6/25>0\quad\hbox{but}\quad R=0.              \tag{13}
\]

The opposite pattern has middle variance 1, larger than the Schur residual. Thus positive all-plus Schur slack is NOT a lower certificate for nonlinear prediction, and no per-pattern Gaussian-Schur upper bound follows. The asymmetry of (7) is essential for O3: large response in a special conditional sector can coexist with no extra nonlinear information in typical complete records.

For a nonzero nonlinear example, take a four-spin star with tanh K=1/2 on each edge, observe its three leaves, and target its center. Exact conditioning gives P=29/56, L=1/2, R=1/56 and mathcal S=71/196. Thus the error in (7) can genuinely be positive; it is not identically eliminated by the comparison.

The covariance order (1) concerns linear probes, not variances of arbitrary nonlinear increasing functions. On one edge with tanh K=1/3, take h=0 and equal H with tanh H=1/3. For A=1_{sigma_0=sigma_1=+}, P_0(A)=1/3 and P_H(A)=4/7, so

\[
 \operatorname{Var}_H A=12/49>2/9=\operatorname{Var}_0 A. \tag{14}
\]

Nor can C_h<=C_0 be added to (1): the prior edge example with tanh K=1/2, tanh h=(1/2,-1/2) gives Var_h(sigma_0-sigma_1)=54/49>1. These are genuine finite pair-Ising guards, not counterexamples to (1) or to the original critical CFT target.

## 5. The precise infinite-state and research scope

For the specified infinite critical free state, first keep every finite target, observed set, field support and pattern fixed, and exhaust by free boxes. All required finite marginals converge. Finite external fields reweight a bounded local observable with a positive denominator. Prescribed pins have positive probability by finite energy; their conditional marginals therefore converge as well. Finite marginal covariance matrices remain positive definite before pinning, since every local spin assignment has positive probability. Hence the finite inverses, all pattern probabilities and every term in (1), (6)--(12) pass to this state. Unobserved lattice sites are retained, not replaced by a smaller free-box model.

Only after this passage may the finite sets, sources and fields vary with N. The inequalities then apply at every N without a cardinality limitation. For finite-support nonnegative background q the reference means its local tilt of the specified free state; no uniqueness claim for a different infinite-field Gibbs state is needed. A target overlapping the observed set can be reduced by subtracting its already observed linear part; the written formulas use disjoint I,S to keep the inverses transparent.

The all-graph envelope and averaged phase results remove two auxiliary restrictions, but neither supplies the original deterministic phase inequality or a vanishing full-posterior slack at critical source scales. In particular the positive Schur variance response already registered does not contradict a Gaussian candidate: (13) rules out reversing the available implication. No positive scale-uniform fourth defect, pure-power amplitude, unique field law or special conformal covariance follows here. After this bounded transfer result, further progress needs native control of mathcal S or of the deterministic interference/centered flux, not more pinning constants or more small-graph checks.

## 6. Verification boundary

The [checker](../checks/check_field_envelope.py) independently builds integer spin sums, rational ghost conditional laws and finite covariance matrices. It tests (4)--(5), field envelopes, every pattern of selected many-site pin sets, regression orthogonality and both matrix differences in (7), spin-product gaps and independently sign-averaged characteristic sums. It also checks the collision formula and the exact guards. Universal claims rest on the written proof plus the declared DSS and GKS inputs; finite tests alone do not establish them.

The source theorem was checked in its primary version and the required Schur calculation was reconstructed. Self-review distinguishes central and raw moments, real and imaginary fields, independent sign averaging and fixed phases, full posterior and linear readouts, local tilt and deletion, and finite-support exhaustion from an unproved scale estimate. No independent-agent, proof-assistant, complete-history or literature-priority certification is claimed. The previous pending evidence is retained separately rather than being silently described as published.
