# Uniform positive-cone boundary screen

Written 2026-10-02. The [reflected-current screen](reflected-current-screen.md) has a uniform consequence: along a hypothetical white tangent, the fraction of variance predicted from a cube exterior tends to zero for every nonnegative linear target in a smaller cube, including scale-dependent weights. This is a bound on a cone of linear observables, not on maximal correlation over all observables.

The finite-size criticality criterion gives lower bounds for the same prediction, but the available estimates retain powers of the susceptibility. An exact boundary-innovation inequality removes the covariance cost of summing boundary spins; it still needs a lower comparison between the actual averaged response and the free-domain response. Even granting that comparison would leave a rate gap with the current screen. A current-clearing identity identifies a second version of the gap as a source-component mass weighted by a pivotal interface event.

No white-endpoint exclusion or absolute sharpness-flux contraction is proved. The prescribed state and ultimate problem remain those of [the entry](../ENTRY.md) and [the complete problem](../input/problem.md).

The later [actual-response theorem](actual-boundary-response.md) compares the averaged boundary slope with the true conditional covariance at the inward neighbor, optimizes all innovation coefficients using their entrywise nonnegative inverse covariance, and isolates the nonlinear regression residual. It also proves that no nonnegative bulk weight profile can make the existing six-reflection majorant certify the stated flux criterion. A sharper estimate of the actual predictor or response is still required.

## Uniform positive target

Work in the prescribed critical free state \(\mu\), and write

\[
G(z)=\mathbb E_\mu[\sigma_0\sigma_z],\qquad
q(n)=G(ne_1),\qquad
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
\delta_N=\frac{N^3q(N)}{\chi_N}.
\tag{1}
\]

Let \(I_N=\{x:|x|_\infty\le N\}\), \(D_N=\{x:|x|_\infty<2N\}\), and \(B_N=\partial_{\rm ext}D_N\). Take \(N\ge2\), arbitrary weights \(w_x\ge0\) supported in \(I_N\), and

\[
M=\sum_xw_x\sigma_x,\qquad W=\sum_xw_x,\qquad
S_M=\operatorname{Var}_\mu M,\qquad
P_M=\operatorname{Var}_\mu\bigl(\mathbb E_\mu[M\mid\sigma_{D_N^c}]\bigr).
\]

There is a model-dependent constant \(C\), independent of \(N\) and \(w\), such that

\[
\boxed{P_M\le C\delta_N S_M.}
\tag{2}
\]

The bound may be combined with \(P_M\le S_M\). For \(w\not\equiv0\), the denominator \(S_M\) is positive.

To prove (2), let \(T_N=\sum_{|z|_\infty\le3N}\sigma_z\). Every translated cube \(x+[-N,N]^3\), for \(x\in I_N\), is contained in the support of \(T_N\). Positivity and the [fixed-factor susceptibility comparison](susceptibility-bound.md#radial-sum-comparison) give

\[
\operatorname{Cov}_\mu(M,T_N)\ge\chi_N W,
\qquad
\operatorname{Var}_\mu T_N\le C N^3\chi_N.
\]

Cauchy–Schwarz therefore yields the uniform lower energy bound

\[
\boxed{S_M\ge c\frac{\chi_N}{N^3}W^2.}
\tag{3}
\]

Reflecting two points of \(I_N\) across any face plane \(x_i=\pm2N\) separates them by at least \(2N\) in that coordinate. The MMS upper bound gives \(G(x-\theta y)\le q(2N)\le q(N)\). The six-face screen thus gives

\[
P_M\le 2\sum_{i=1}^3\sum_{s=\pm2N}
\mathbb E_\mu[M\theta_{i,s}M]
\le12q(N)W^2.
\tag{4}
\]

Combining (3) and (4) proves (2). Neither step restricts how the nonnegative weights depend on \(N\).

There is a current version with an explicit volume convention. At fixed \(N,w\), take the common even tori of the [screen proof](reflected-current-screen.md#common-torus), and denote their current hitting mass by \(H_{M,L}(B_N)\). The same six reflection bounds imply

\[
\limsup_{L\to\infty}H_{M,L}(B_N)
\le12q(N)W^2\le C\delta_N S_M.
\tag{5}
\]

This statement uses a limsup of finite-graph masses. No infinite-current hitting law is identified. All constants are independent of the weights, so (2) and (5) are uniform over nonzero nonnegative targets after division by \(S_M\).

Along a hypothetical pure-contact covariance tangent, the [separated-point estimate](white-tangent-domain-transfer.md#vanishing-image-loss-along-a-white-tangent) gives \(\delta_N\to0\). Consequently

\[
\boxed{\sup_{\substack{w\ge0,\ w\not\equiv0\\\operatorname{supp}w\subset I_N}}
\frac{P_M}{S_M}\longrightarrow0.}
\tag{6}
\]

This includes targets concentrated on a few sites or oscillating in magnitude. It does not allow signed coefficients in this supremum.

## Exact finite-size criterion

The following comparison holds at any \(\beta>0\) in the infinite free state, with a finite cube \(D\), its external vertex boundary \(B\), and a nonnegative target \(M=\sum_{x\in D}w_x\sigma_x\). Let \(u_b\) be the unique inward neighbor of \(b\in B\), and put

\[
T_B=\sum_{b\in B}\sigma_b,\qquad W=\sum_xw_x,\qquad
\varphi_\beta(D;x)=\beta\sum_{b\in B}G_D^{\rm f}(x,u_b).
\tag{7}
\]

The sharpness functional is the one in the [archived Duminil-Copin–Panis source](../input/arxiv/2404.05700v2/source/mainv3.tex). At criticality it is at least one for every finite set containing its root. A value below one gives a finite-size contraction and finite susceptibility.

Attaching only the leaf \(b\) to the free graph \(D\) gives correlation \(\tanh\beta\,G_D^{\rm f}(x,u_b)\). GKS comparison with the full graph therefore implies

\[
\frac{\tanh\beta}{\beta}\sum_xw_x\varphi_\beta(D;x)
\le\operatorname{Cov}_\beta(M,T_B).
\]

Finite-cube DLR and projection onto \(\sigma_B\) give the exact chain

\[
\boxed{
\frac{\tanh\beta}{\beta}\sum_xw_x\varphi_\beta(D;x)
\le\operatorname{Cov}_\beta(M,T_B)
\le\sqrt{P_M(B)\operatorname{Var}_\beta T_B}.
}
\tag{8}
\]

In particular,

\[
P_M(B)\operatorname{Var}_\beta T_B
<\left(\frac{\tanh\beta}{\beta}\right)^2W^2
\tag{9}
\]

forces \(\varphi_\beta(D;x)<1\) for at least one positively weighted root. This is a sufficient criterion in terms of prediction under the actual boundary law; it makes no worst-boundary replacement.

For a cube of radius proportional to \(N\), define

\[
h_N=\sum_{k=0}^N(k+2)q(k).
\]

Each boundary covariance row is at most \(C h_N\). To check a face whose coordinate-plane distance from the row vertex is \(a\), its first nonempty \(\ell^\infty\) shell can contain \(O((a+1)^2)\) sites, while later shells contain \(O(k+1)\) sites. MMS therefore bounds its row sum by

\[
C\left[(a+1)^2q(a)+\sum_{a<k\le CN}(k+1)q(k)\right]
\le C' h_{\lfloor CN\rfloor}.
\]

The last step uses monotonicity to bound \((a+1)^2q(a)\) by a constant times \(h_a\). Fixed-factor comparison for \(h_N\), proved in the [annular refinement](annular-growth-refinement.md#a-necessary-white-noise-boundary-budget), absorbs the cube radius. Summing the six faces gives \(\operatorname{Var}T_B\le C N^2h_N\).

Take a fixed nonzero nonnegative smooth test \(f\) supported inside \([-1,1]^3\), and set

\[
b_N=(N^3\chi_N)^{-1/2},\qquad
M_N=b_N\sum_x f(x/N)\sigma_x.
\tag{10}
\]

Its total weight has order \(N^{3/2}/\sqrt{\chi_N}\). Equation (8) therefore forces at criticality

\[
\boxed{P_{M_N}(B_N)\ge c\frac{N}{\chi_Nh_N}.}
\tag{11}
\]

The screen gives only \(P_{M_N}\le C\delta_N\). White convergence implies \(\chi_Nh_N/N^2\to\infty\), so the scale on the right of (11) is \(o(N^{-1})\). Merely knowing that the prediction tends to zero does not meet criterion (9).

## Boundary innovation

A different lower bound removes the boundary covariance factor from (8). It applies to the actual marginal on any finite observed set \(B\) in the critical state. Write

\[
m(\sigma_B)=\mathbb E[M\mid\sigma_B],\qquad
\widehat m_b=\mathbb E[\sigma_b\mid\sigma_{B\setminus\{b\}}],\qquad
\xi_b=\sigma_b-\widehat m_b,\qquad v_b=1-\widehat m_b^2.
\tag{12}
\]

For a nonnegative spin target \(M\), the function \(m\) is increasing. Define its nonnegative slope in the boundary spin \(b\) by

\[
a_b(\eta)=\frac{m(\eta,b=+1)-m(\eta,b=-1)}2,
\qquad \eta\in\{-1,1\}^{B\setminus\{b\}},
\]

and put \(I_b=\mathbb E[a_bv_b]\), \(\bar v_b=\mathbb E v_b\). Conditional averaging gives

\[
\mathbb E[m\xi_b]=I_b,\qquad
\mathbb E\xi_b^2=\bar v_b.
\tag{13}
\]

Distinct boundary innovations have nonpositive covariance. Indeed, \(\mathbb E[\xi_b\sigma_c]=0\) when \(b\ne c\), so

\[
\operatorname{Cov}(\xi_b,\xi_c)
=-\mathbb E[\xi_b\widehat m_c]\le0.
\tag{14}
\]

For the sign, condition on all boundary spins except \(b\). The function \(\widehat m_c\) is increasing in \(\sigma_b\), by monotonicity of ferromagnetic conditional laws. The conditional expectation of its product with \(\xi_b\) is its nonnegative slope times \(v_b\).

The single-site conditional mean given all other lattice spins has absolute value at most \(\tanh(6\beta_c)\). Taking conditional expectations preserves this bound for \(\widehat m_b\). Thus, with \(\kappa=\operatorname{sech}^2(6\beta_c)>0\),

\[
\kappa\le v_b\le1.
\tag{15}
\]

Take \(Z=\sum_b(I_b/\bar v_b)\xi_b\) and \(Q=\sum_b I_b^2/\bar v_b\). All score coefficients are nonnegative. Equations (13)–(14) give \(\operatorname{Cov}(m,Z)=Q\) and \(\operatorname{Var}Z\le Q\). Cauchy–Schwarz gives \(Q^2\le P_M(B)Q\); the case \(Q=0\) is immediate. Consequently

\[
\boxed{
P_M(B)\ge\sum_b\frac{I_b^2}{\bar v_b}
\ge\operatorname{sech}^4(6\beta_c)\sum_b(\mathbb E a_b)^2.
}
\tag{16}
\]

The inequality involves averaged slopes under the actual boundary marginal. It does not replace them by the response with zero imposed field.

## Response scale

For a cube, the free-domain response appearing in the [boundary-response comparison](white-tangent-domain-transfer.md#an-explicit-closed-boundary-criterion) is

\[
R_b(w)=\tanh\beta_c\sum_xw_xG_D^{\rm f}(x,u_b).
\tag{17}
\]

The arbitrary-field Ding–Song–Sun inequality gives the upper bound \(a_b(\eta)\le R_b(w)\). A lower comparison such as

\[
\mathbb E a_b\ge c_0R_b(w)
\tag{18}
\]

with a scale-independent positive \(c_0\) is additional input, not a conclusion here. The same caution applies to a proposed lower comparison only after summing over \(b\).

Even grant such a summed lower comparison for the target (10). Criticality and (7) give \(\sum_bR_b(w)\ge(\tanh\beta_c/\beta_c)W\). Since \(|B_N|\le CN^2\), equation (16) and Cauchy–Schwarz would yield only

\[
P_{M_N}(B_N)\ge c\frac{W^2}{N^2}
\asymp\frac{N}{\chi_N}.
\tag{19}
\]

This hypothetical lower bound still tends to zero. More precisely, the ratio of the screen's numerical upper scale to the scale in (19) is

\[
\frac{\delta_N}{N/\chi_N}=N^2q(N)\longrightarrow\infty,
\tag{20}
\]

by the [strict pointwise lower bound](annular-growth-refinement.md). Thus the upper bound supplied by the screen cannot certify a contradiction with even this stronger response lower bound. Equation (20) compares bounds; it is not a claim that the actual prediction has that ratio.

## Linear operator limitation

Let \(I\) be a finite target set, let \(G_I\) be its spin covariance matrix, and let \(P_I(B)\) be the covariance matrix of its conditional means. The largest prediction ratio over all signed linear targets is the largest eigenvalue of the positive semidefinite matrix \(G_I^{-1/2}P_I(B)G_I^{-1/2}\). The positive-cone bound (6) does not directly bound that eigenvalue.

One possible sufficient extra statement is entrywise nonnegativity of \(A=G_I^{-1}P_I(B)\). Perron–Frobenius would then provide a nonnegative eigenvector for its largest eigenvalue, allowing (6) to control all linear targets. This sign statement is not assumed or proved for general target sets.

It does hold when \(|I|\le3\). For each \(i\in I\), global spin flip makes \(\mathbb E[\sigma_i\mid\sigma_{I\setminus\{i\}}]\) an odd function of at most two bits, hence exactly linear. The ordinary linear-regression residual at \(i\) is therefore the conditional innovation. For every increasing function \(F\), conditional FKG gives

\[
\operatorname{Cov}\!\left(\sigma_i-\mathbb E[\sigma_i\mid\sigma_{I\setminus\{i\}}],F\right)
=\mathbb E\operatorname{Cov}(\sigma_i,F\mid\sigma_{I\setminus\{i\}})\ge0.
\]

The regression coefficient formula, with \(F=\mathbb E[\sigma_j\mid\sigma_B]\), proves \(A_{ij}\ge0\) in this small-target case. The argument stops once three or more conditioning bits can carry nonlinear odd terms.

There is an exact algebraic reason to avoid a general assertion. If \(B=\{b\}\) with \(b\notin I\), and \(g=G_{Ib}\), then

\[
P_I(\{b\})=gg^{\mathsf T},\qquad
A=(G_I^{-1}g)g^{\mathsf T},\qquad
(G_{I\cup\{b\}}^{-1})_{Ib}
=-\frac{G_I^{-1}g}{1-g^{\mathsf T}G_I^{-1}g}.
\tag{21}
\]

For a connected positive-coupling finite graph, \(g>0\). Thus the proposed sign statement already includes the nonpositive off-diagonal precision question for general ferromagnetic Ising covariance matrices. Association alone has not established this step. Even a full linear bound would remain distinct from maximal correlation over nonlinear observables.

## Current interface

The critical flux can also be applied after clearing the observed current components. Work on a finite graph \(V\) that agrees with the lattice on a cube \(D\) and all its neighbors, at coupling \(\beta_c\). A sufficiently large even torus is allowed. Put \(B=V\setminus D\), sample two sourceless currents, and let \(R=V\setminus C^{00}(B)\). Thus \(R\subset D\). Use the current conventions of [the hitting identity](current-hit-prediction.md), including retained labels and unnormalized masses when a source correlation is zero.

For every finite set \(R\) containing \(x\), including a disconnected set, use the full lattice flux

\[
\varphi_c(R;x)=\beta_c
\sum_{\substack{u\in R,\ v\notin R\\u\sim v}}G_R^{\rm f}(x,u).
\]

Every such exit edge lies in \(V\) when \(R\subset D\). For an oriented edge \(u\sim v\), define \(E_{y,u\to v}\) under the source assignment \(yv,\varnothing\) as follows: the edge counts are \(n_1(uv)=1,n_2(uv)=0\); deleting that one unit leaves \(y,u\) in one component avoiding \(B\), while \(v\) is connected to \(B\). Denote the severed component of \(y\) by \(C_y^{-uv}\).

For \(x\in D\), exact component factorization gives

\[
\mathbb E^{00}_V[\mathbf1_{\{x\in R\}}\varphi_c(R;x)]
=\sum_{u\sim v}G_V(x,v)\,
\mathbb P_V^{xv,0}(E_{x,u\to v}).
\tag{22}
\]

To verify the identity, condition on all \(B\)-components and their internal current records. The remaining factor is \(Z_R^2\). Multiplication by \(G_R(x,u)\) changes it to \(Z_R^{xu}Z_R\). Inserting one first-current unit on a zero-current interface edge changes the sources from \(xu\) to \(xv\) and multiplies its weight by exactly \(\beta_c\), the coefficient in the flux. Deleting that unit is the inverse operation. Every term has the common denominator \(Z_V^2\). The retained label also covers \(x=u\).

Criticality gives \(\varphi_c(R;x)\ge1\) whenever \(x\in R\). Each event on the right hits \(B\), and each exit vertex has at most six incident edges. Therefore (22) gives only the absolute row bound

\[
1-H_{xx}(B)\le6\sum_{v\in D\cup\partial_{\rm ext}D}H_{xv}(B).
\tag{23}
\]

Weighting the critical flux retains more information. For \(w\ge0\) supported in \(D\), put \(F_R(x)=\sum_yw_yG_R(x,y)\). Singleton switching gives \(G_R(x,y)G_R(x,u)=G_R(y,u)\mathbb P_R^{yu,0}(x\in C_y)\). Sum over the marked vertex \(x\), then use the same edge insertion. The exact result is

\[
\begin{aligned}
\mathbb E_V^{00}\sum_{x\in R}w_xF_R(x)\varphi_c(R;x)
&=\sum_{y,v}w_yG_V(y,v)
\mathbb E_V^{yv,0}\!\left[
\sum_{u\sim v}\mathbf1_{E_{y,u\to v}}\,w(C_y^{-uv})\right]\\
&\ge \mathbb E_V^{00}\operatorname{Var}_R M
=\operatorname{Var}_V M-H_M(B).
\end{aligned}
\tag{24}
\]

The final equality is the [clearing identity](current-hit-prediction.md#clearing-the-observed-current-component). The susceptibility survives in (24) as the mass of the severed component weighted by a pivotal event; the exit label \(v\) remains unweighted. Neither feature can be replaced by an unconditional mean without another argument.

There is a precise but insufficient fourth-cumulant comparison. For any nonnegative spin sum \(T\), define \(L_T(C)=\operatorname{Var}_V T-\operatorname{Var}_{V\setminus C}T\), with weights restricted on the complement. The [source-component deletion identity](current-boundary-comparison.md#exact-deletion-identity), summed against the two weights of \(T\), gives

\[
G_V(y,v)\mathbb E_V^{yv,0}[L_T(C_y)]
=-\tfrac12\kappa_{4,V}(\sigma_y,\sigma_v,T,T).
\tag{25}
\]

Alternatively, differentiate the [signed-field component identity](current-hit-prediction.md#signed-field-component-identity) twice under a field coupled to \(T\). At zero field, first derivatives vanish by spin flip, and the second derivative of each squared partition ratio is \(-2L_T(C)\) times that ratio. This proves (25) including coincident labels such as \(y=v\).

For \(M=M_N\) in (10), choose a fixed smooth compactly supported nonnegative envelope \(g\), at least one on \([-3,3]^3\), with \(g\ge f\), and let \(T_N=b_N\sum_zg(z/N)\sigma_z\). Its covariance row sum \(F_T(z)=\operatorname{Cov}(\sigma_z,T_N)\) is at least \(c b_N\chi_N\) on the support of \(w\), after taking sufficiently large tori at this fixed \(N\). GKS comparison and the deleted endpoint terms give

\[
L_T(C)\ge\sum_{z\in C}t_zF_T(z)
\ge c b_N\chi_N w(C),\qquad t_z=b_Ng(z/N).
\tag{26}
\]

In (24), bound the severed mass by the full component mass, apply (26), and then drop the pivotal indicator. There are at most six edges per exit vertex. Since \(t_v\ge b_N\) on all possible exits, the nonnegativity of the negative four-spin cumulant and (25) give

\[
\operatorname{Var}_V M_N-H_{M_N}(B)
\le\frac{C}{b_N^2\chi_N}
[-\kappa_{4,V}(M_N,T_N,T_N,T_N)]
=C N^3[-\kappa_{4,V}(M_N,T_N,T_N,T_N)].
\tag{27}
\]

For the application, use the same tori as in (5), first exhaust at fixed \(N\), and then take the white sequence. For targets inside \(D_N\), one has \(H_M(V\setminus D_N)=H_M(B_N)\), since every nearest-neighbor current path exiting the cube first meets its external vertex boundary. The spin cumulants have finite-support limits, and the hitting mass is bounded by its torus limsup. The left side stays bounded below for nonzero \(f\), whereas white convergence makes the mixed defect \(o(1)\).

The loss is stronger than a missing rate. Since \(T_N\ge M_N\) coefficientwise, the entrywise Lebowitz sign and the [existing self-defect lower bound](current-visitation-identity.md#conditional-mass-and-event-rarity) give

\[
-\kappa_4(M_N,T_N,T_N,T_N)
\ge-\kappa_4(M_N)
\ge\frac{3(\operatorname{Var}M_N)^3}{2(\sum_xw_x)^2}
\ge c\frac{\chi_N}{N^3}
\tag{28}
\]

along the white sequence. Hence the numerical majorant in (27) is itself at least a constant times \(\chi_N\to\infty\). Dropping the pivotal indicator in this way necessarily gives a vacuous bound at these scales. This does not bound the original pivotal contribution from below or rule out an estimate retaining that event.

## Review

Three independent reviewers passed the complete written note, and the coordinating researchers also read and passed it. The checks covered uniformity in the positive weights, the averaged finite-size criterion, innovation covariance signs and constants, the limited matrix argument, both current interface identities, repeated labels, the exact \(N^3\) loss, and the order of limits. Review corrected the first-shell contribution in the boundary covariance estimate and made the arbitrary-set flux, compact envelope, and first-exit current equality explicit. Every local link target exists, and the equation labels and mathematical delimiters were checked. No finite computation is used as a substitute for a proof or as evidence for the unresolved matrix sign statement.
