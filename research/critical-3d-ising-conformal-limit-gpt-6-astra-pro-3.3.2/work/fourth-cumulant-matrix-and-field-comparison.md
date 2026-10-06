# A positive-semidefinite fourth-cumulant matrix from arbitrary-field domination

Date: 2026-10-06. This note proves the finite-graph fourth-cumulant matrix assertion by differentiating the arbitrary-field covariance domination of Ding–Song–Sun, then establishes its pinning equivalent, a quantitative Schur bound, and positive-source Minkowski contraction. These are deductions from the cited theorem, not an independent replacement for its correlation-inequality proof. No numerical search is used as proof.

This is an explicit late correction of the unpublished scratch checkpoint `batch10-law-flow-matrix-fourth-cumulant-checkpoint.md`, whose preserved SHA256 is `bb70d245c7e3fdfb5383aabde8fb65df0473e9e72497508a80a2411ab15f6b97`. That checkpoint correctly derived the Schur equivalence, tree Gram formula, and failed replica-domain step, but incorrectly left the universal matrix assertion without an available proof. The missing observation is to differentiate the scalar covariance inequality in an arbitrary signed external-field direction. This note supersedes that status claim and preserves the valid algebra below.

## 1. The theorem and its source

Let \(H=(V,E)\) be a finite zero-field Ising ferromagnet with finite nonnegative pair couplings \(J_{ij}\). Write

\[
G_{ij}=\langle\sigma_i\sigma_j\rangle,\qquad G_{ijab}=\langle\sigma_i\sigma_j\sigma_a\sigma_b\rangle,
\]

\[
U_4(i,j,a,b)=G_{ijab}-G_{ij}G_{ab}-G_{ia}G_{jb}-G_{ib}G_{ja},\qquad D^{ab}_{ij}=-U_4(i,j,a,b).
\tag{1.1}
\]

Repeated labels retain their spin algebra. The assertion, proved below, is

\[
D^{ab}\succeq0\qquad\text{for every finite ferromagnet and every fixed pair }a,b.
\tag{1.2}
\]

The source is Jian Ding, Jian Song, and Rongfeng Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), 28 March 2022. Corollary 1.3, equation (1.4), applies to any finite graph, nonnegative finite pair couplings, arbitrary real site fields, and any two marked vertices, including repeated marks. It says

\[
\operatorname{Cov}_{h}(\sigma_a,\sigma_b)\le G_{ab}\qquad(h\in\mathbb R^V).
\tag{1.4}
\]

The arbitrary signs of \(h\) are essential. No monotonicity along a signed field ray is assumed.

**Proof of (1.2).** Fix any signed real vector \(r\), and let \(L(h)=\log Z(h)\), where the external-field term in the Hamiltonian is \(\sum_i h_i\sigma_i\). The finite partition function is positive and real analytic on real fields. Thus

\[
F_r(t):=\operatorname{Cov}_{tr}(\sigma_a,\sigma_b)=\partial_{h_a}\partial_{h_b}L(tr),\qquad F_r(t)\le F_r(0).
\tag{1.5}
\]

An analytic real function attaining a maximum at zero has nonpositive second derivative there. Commuting derivatives of \(L\) gives

\[
F_r''(0)=\kappa_4\left(\sigma_a,\sigma_b,\sum_i r_i\sigma_i,\sum_j r_j\sigma_j\right)=-r^{\mathsf T}D^{ab}r\le0.
\tag{1.6}
\]

This proves (1.2) for every signed \(r\). Repeated spin labels are ordinary repeated derivatives and retain their spin algebra; no distinctness assumption entered. The proof differentiates a scalar inequality in the external-field variables. It does not promote an entrywise ordering of two matrices to a Loewner ordering.

**Source proof audit.** Theorem 1.1 permits arbitrary signed background field and nonnegative symmetric increments. Its Section 2 proof inducts on vertex count and number of positive increments. Pinning removes a vertex; setting an increment to zero handles the other induction step. FKG gives nonnegative conditioning coefficients. Lemma 2.1 reduces the required mixture bound to two rational inequalities after the tanh substitution; their common solution follows from \((a+b)d+(2+a-b)d^2\ge0\) after symmetry makes \(a+b,d\ge0\). Both coefficients' bounds are then valid together. Section 3 obtains Corollary 1.3 by dividing the Theorem 1.1 inequality for increment \(\varepsilon\delta_b\) by \(2\varepsilon\) and letting \(\varepsilon\downarrow0\). I read these complete arguments, including Lemma 2.1. Only finite real fields are needed here; the paper's extensions to infinite fields and Griffiths–Simon variables are not used.

Contraction in the two marked indices against nonnegative weights preserves positive semidefiniteness. The companion signed-energy addendum applies this to Gaussian sources and proves the corresponding infinite-volume limits. Binder monotonicity and full-sequence convergence do not follow from this sign alone.

The repeated-mark case is elementary:

\[
\boxed{D^{aa}=2G_{\cdot a}G_{\cdot a}^{\mathsf T}\succeq0.}
\tag{1.3}
\]

If \(a,b\) lie in distinct positive-coupling components, the zero-field measure factors and every cumulant in (1.1) is zero, so \(D^{ab}=0\). The nontrivial case is \(a\ne b\) in one component. Then \(g:=G_{ab}\) lies strictly between zero and one, by ferromagnetic positivity and strict positivity of every finite spin configuration.

## 2. Exact Schur complement: opposite pins versus aligned pins

Put \(W=V\setminus\{a,b\}\), and define vectors \(u_i=G_{ia}\), \(v_i=G_{ib}\) on \(W\). Let \(C^+\) be the covariance matrix on \(W\) conditioned on \(\sigma_a=\sigma_b=+1\), and let \(C^-\) be the covariance matrix conditioned on \(\sigma_a=+1,\sigma_b=-1\).

Spin-flip symmetry and \(\mathbb P(\sigma_a=\sigma_b=+1)=(1+g)/4\) give

\[
\begin{aligned}
\langle\sigma_i\rangle_+&=\frac{u_i+v_i}{1+g},&
\langle\sigma_i\sigma_j\rangle_+&=\frac{G_{ij}+G_{ijab}}{1+g},\\
\langle\sigma_i\rangle_-&=\frac{u_i-v_i}{1-g},&
\langle\sigma_i\sigma_j\rangle_-&=\frac{G_{ij}-G_{ijab}}{1-g}.
\end{aligned}
\tag{2.1}
\]

For example, multiply the relevant observable by \((1+\sigma_a)(1\pm\sigma_b)/4\), then use vanishing of every odd spin moment. This proves (2.1), including \(i=j\).

Repeated-index algebra in (1.1) gives

\[
D^{ab}_{\{a,b\},\{a,b\}}=2g\begin{pmatrix}1&g\\g&1\end{pmatrix},\qquad D^{ab}_{W,\{a,b\}}=2g\begin{pmatrix}u&v\end{pmatrix}.
\tag{2.2}
\]

The first matrix is positive definite. Its Schur complement is

\[
\begin{aligned}
\mathscr S_{ij}
&=D^{ab}_{ij}-\frac{2g}{1-g^2}\bigl(u_iu_j+v_iv_j-g(u_iv_j+v_iu_j)\bigr)\\
&=\frac{1-g^2}{2}(C^-_{ij}-C^+_{ij}).
\end{aligned}
\tag{2.3}
\]

For the second equality, use \(D^{ab}_{ij}=gG_{ij}+u_iv_j+v_iu_j-G_{ijab}\), and substitute (2.1) into the conditional covariances. The coefficient of \(u_iu_j+v_iv_j\) is \(-2g/(1-g^2)\); the coefficient of \(u_iv_j+v_iu_j\) is \((1+g^2)/(1-g^2)\) on both sides. Thus no inequality has entered this calculation.

The Schur complement criterion now proves the exact equivalence

\[
\boxed{D^{ab}\succeq0\quad\Longleftrightarrow\quad C^-\succeq C^+.}
\tag{2.4}
\]

After deleting the two pinned vertices, the remaining graph still has ferromagnetic pair couplings and its two external fields are

\[
h_i^-=J_{ia}-J_{ib},\qquad h_i^+=J_{ia}+J_{ib}\ge|h_i^-|.
\tag{2.5}
\]

The edge \(ab\), if present, contributes only a constant in each conditioned measure and does not affect these conditional covariances.

## 3. Universal equivalence with an absolute-field Loewner comparison

The now-proved universal finite-graph assertion (1.2) is equivalent to, and therefore proves, the following field comparison:

\[
\boxed{\operatorname{Cov}_{h}(\sigma)\succeq\operatorname{Cov}_{H}(\sigma)\quad\text{whenever }H_i\ge|h_i|\text{ for every }i.}
\tag{3.1}
\]

Here the underlying finite graph has arbitrary fixed ferromagnetic pair couplings; \(h\) may have mixed signs. Covariances include their actual field-dependent means.

If (3.1) holds, apply it to the two fields in (2.5), then use (2.4). This proves (1.2), together with the already settled repeated and disconnected cases.

Conversely, suppose (1.2) holds universally. For any fixed graph and any finite fields \(H_i\ge|h_i|\), adjoin two new vertices \(a,b\) and couplings

\[
J_{ia}=\frac{H_i+h_i}{2}\ge0,\qquad J_{ib}=\frac{H_i-h_i}{2}\ge0.
\tag{3.2}
\]

Add a fixed positive finite edge \(J_{ab}>0\), ensuring \(0<G_{ab}<1\) regardless of which of the other new couplings vanish. The enlarged graph has zero external field. Under its aligned pins the original vertices have field \(H\), while under opposite pins they have field \(h\). Equations (1.2) and (2.4) prove (3.1).

The Hessian step (1.5)--(1.6), followed by the augmented-graph argument, proves the full quadratic-form comparison (3.1), including all signed test vectors. For \(0\le h\le H\), covariance decreases in Loewner order. For a mixed-sign \(h\), (3.1) compares it to a field \(H\ge|h|\); it does not assert \(\operatorname{Cov}_0\succeq\operatorname{Cov}_h\) for an arbitrary mixed-sign field. That latter claim is neither required nor inferred. The source's warning that signed-ray entrywise covariance need not be monotone is compatible with the maximum-at-zero proof above.

## 4. A complete Gram formula on a tree

On every finite tree, the theorem has the following explicit Gram formula. Zero couplings may first be removed, reducing to the component of \(a,b\). For distinct connected marks let \(P\) be the unique path from \(a\) to \(b\), and let \(\pi(i)\in P\) be the vertex at which the path from \(i\) first meets \(P\). Define

\[
H_{i,u}=\mathbf1_{\{u=\pi(i)\}}G_{iu}\qquad(i\in V,\ u\in P).
\tag{4.1}
\]

Then

\[
\boxed{D^{ab}=2G_{ab}\,H G_{P,P}H^{\mathsf T}\succeq0.}
\tag{4.2}
\]

Every factor on the right is explicit in the actual finite-tree covariance. Its positive semidefiniteness follows because \(G_{P,P}\) is a covariance matrix.

Here is a full proof of the identity. Root the tree and write \(\eta_e=\sigma_x\sigma_y\) on each edge. In the zero-field tree measure, the root spin is uniform and the edge variables are independent, with \(\mathbb E\eta_e=\tanh J_e\). Therefore

\[
G_{ij}=\prod_{e\in[i,j]}\tanh J_e.
\tag{4.3}
\]

Conditional on the path spins, a branch attached at \(u\) has conditional mean \(\mathbb E[\sigma_i\mid\sigma_P]=G_{iu}\sigma_u\). Distinct attached branches are independent given \(\sigma_P\).

First suppose \(\pi(i)=\pi(j)=u\). Whether the two vertices belong to the same off-path branch or to different branches, \(\mathbb E[\sigma_i\sigma_j\mid\sigma_P]\) is independent of the value of \(\sigma_u\): simultaneously flipping all spins in the attached component and its root leaves the conditional pair product unchanged. This conditional expectation is therefore the constant \(G_{ij}\). It follows that \(G_{ijab}=G_{ij}G_{ab}\), while (4.3) gives \(G_{ia}=G_{iu}G_{ua}\), \(G_{ib}=G_{iu}G_{ub}\), and \(G_{ua}G_{ub}=G_{ab}\). Inserting these facts into (1.1) yields

\[
D^{ab}_{ij}=2G_{ab}G_{iu}G_{ju},
\]

which is the \((i,j)\) entry of (4.2), since \(G_{uu}=1\). This also includes repeated labels and vertices lying directly on \(P\).

Next suppose \(\pi(i)=u\ne v=\pi(j)\), with the path order \(a,u,v,b\), allowing \(u=a\) or \(v=b\). Set \(A=G_{iu}\), \(B=G_{jv}\), \(r=G_{au}\), \(s=G_{uv}\), and \(t=G_{vb}\). Tree independence gives

\[
G_{ab}=rst,\quad G_{ij}=ABs,\quad G_{ijab}=ABrt,
\]

\[
G_{ia}G_{jb}+G_{ib}G_{ja}=ABrt(1+s^2).
\tag{4.4}
\]

The four-point formula follows by writing the path spins as products of independent edge variables: every edge between \(u,v\) appears twice and cancels, leaving precisely the two outer path segments. Thus (1.1) gives

\[
D^{ab}_{ij}=ABrt\,s^2+ABrt(1+s^2)-ABrt=2G_{ab}ABs,
\]

again exactly (4.2). Reversing the order of \(u,v\) gives the symmetric case. This finishes the tree proof.

On a general graph the complement of a chosen \(a\)-to-\(b\) path can meet that path at several vertices. Its conditional means can then be nonlinear functions of several path spins. The one-root linear transfer used in (4.1)--(4.4) is no longer available. Thus this particular tree proof does not extend directly. The argument in Section 1 proves the general theorem without extending the tree representation.

## 5. Why a direct replica-domain argument has an actual gap

Let \(\sigma,\tau\) be two independent Ising configurations on a fixed graph with external field \(h\), and put

\[
s_i=(\sigma_i+\tau_i)/2,\qquad t_i=(\sigma_i-\tau_i)/2.
\]

At each site exactly one of \(s_i,t_i\) is nonzero and has value \(\pm1\). Let \(A=\{i:s_i\ne0\}\) be the agreement set, and \(D=V\setminus A\). The doubled energy is exactly

\[
2\sum_{ij}J_{ij}(s_is_j+t_it_j)+2\sum_i h_is_i.
\tag{5.1}
\]

Conditional on \(A\), the \(s\)-spins and \(t\)-spins are independent Ising models on their induced graphs; the former have fields \(2h\), and the latter have zero field. Consequently

\[
\mathbb P_h(A)\propto Z_A(2J,2h)Z_{V\setminus A}(2J,0),\qquad \operatorname{Cov}_h(\sigma)=2\mathbb E_h[G_{V\setminus A}^{(2J)}],
\tag{5.2}
\]

where each induced-graph covariance is extended by zero outside its vertex set. The covariance formula also follows directly from \(\operatorname{Cov}_h(\sigma_i,\sigma_j)=\tfrac12\mathbb E[(\sigma_i-\tau_i)(\sigma_j-\tau_j)]\).

The mixture in (5.2) is an average of positive-semidefinite matrices. However, domination or inclusion of the agreement sets would not by itself prove a Loewner comparison of these averages: the integrand is not Loewner monotone in its domain. A two-vertex graph with correlation \(r=\tanh(2J)>0\) already gives

\[
G_{\{1,2\}}^{(2J)}-G_{\{2\}}^{(2J)}=
\begin{pmatrix}1&r\\r&0\end{pmatrix},\qquad \det=-r^2<0.
\tag{5.3}
\]

Thus a naive stochastic-domain comparison loses a necessary covariance contribution. This explicitly identifies a failed proof step, not a counterexample to (1.2) or (3.1). The theorem in Section 1 settles the matrix inequality by a different argument; (5.3) remains a precise reason why the naive domain-inclusion proof is insufficient.

## 6. A quantitative projection lower bound

Let \(Z=\sum_i r_i\sigma_i\), with arbitrary signed \(r\), and put \(s_a=\operatorname{Cov}_0(Z,\sigma_a)\). For distinct connected \(a,b\), positive semidefiniteness allows orthogonal projection onto the two marked coordinates in the Gram space of \(D^{ab}\). Equivalently, minimize \((r-q)^{\mathsf T}D^{ab}(r-q)\) over vectors \(q\) supported on \(\{a,b\}\). Equations (2.2) and \((D^{ab}r)_{\{a,b\}}=2g(s_a,s_b)^{\mathsf T}\) give

\[
-\kappa_4(Z,Z,\sigma_a,\sigma_b)\ge\frac{2g}{1-g^2}(s_a^2+s_b^2-2g s_as_b)\ge g(s_a^2+s_b^2).
\tag{6.1}
\]

Indeed \(s_a^2+s_b^2-2g s_as_b\ge(1-g)(s_a^2+s_b^2)\), and \(2/(1+g)\ge1\). For repeated marks, the last bound is the equality \(-\kappa_4(Z,Z,\sigma_a,\sigma_a)=2s_a^2\). For disconnected marks both sides of that last bound are zero.

For any nonnegative vector \(f\), let \(Y=\sum_a f_a\sigma_a\). Summing the last bound in (6.1) with coefficients \(f_af_b\) proves

\[
\boxed{-\kappa_4(Z,Z,Y,Y)\ge2\sum_a f_a(Gf)_a\operatorname{Cov}_0(Z,\sigma_a)^2.}
\tag{6.2}
\]

All terms on the right are actual two-point quantities and are nonnegative. This is stronger than the sign alone. It does not, without further estimates on its right side, give a scale-independent lower bound for a normalized critical four-point quantity.

## 7. Convexity of the fourth defect and positive-source Minkowski

For a nonnegative source \(f\), define

\[
\mathcal F(f)=-\kappa_4(f\cdot\sigma,f\cdot\sigma,f\cdot\sigma,f\cdot\sigma),\qquad Q(f)=\mathcal F(f)^{1/4}.
\tag{7.1}
\]

The polynomial \(\mathcal F\) is four-homogeneous. For any signed direction \(r\) and nonnegative base source \(f\),

\[
D^2\mathcal F(f)[r,r]=-12\kappa_4(r\cdot\sigma,r\cdot\sigma,f\cdot\sigma,f\cdot\sigma)\ge0.
\tag{7.2}
\]

The inequality follows by contracting (1.2) with \(f_af_b\). Hence \(\mathcal F\) is convex on the nonnegative cone. The same contraction with \(r=f\) gives \(\mathcal F\ge0\). In fact the diagonal marked pairs alone give

\[
\mathcal F(f)\ge2\sum_a f_a^2(Gf)_a^2\ge2\sum_a f_a^4,
\tag{7.3}
\]

so \(Q(f)>0\) for every nonzero nonnegative source.

The fourth root of a general convex function need not be convex. Here homogeneity supplies the missing argument. Put \(A=Q(f)\), \(B=Q(g)\). For nonzero nonnegative \(f,g\), convexity of the unit sublevel set gives

\[
\mathcal F\left(\frac{f+g}{A+B}\right)
=\mathcal F\left(\frac{A}{A+B}\frac fA+\frac{B}{A+B}\frac gB\right)\le1.
\]

Homogeneity and the zero-source cases yield

\[
\boxed{Q(f+g)\le Q(f)+Q(g)\qquad(f,g\ge0).}
\tag{7.4}
\]

Thus \(Q\) is convex and one-homogeneous on the positive cone. No claim that it is a norm on signed sources is made.

In an infinite-volume translation-invariant zero-field free state, these assertions extend to nonnegative \(\ell^1\) sources and signed \(\ell^1\) directions by finite-volume and source truncation: all linear spin sums are bounded by their \(\ell^1\) norms, and the moments through degree four converge by dominated convergence. If \(p\) is a probability mass function on integer translations, Minkowski and translation invariance give

\[
Q(p*f)\le\sum_z p_z Q(f(\cdot-z))=Q(f),\qquad \mathcal F(p*f)\le\mathcal F(f).
\tag{7.5}
\]

For infinitely supported \(p\), first truncate to a finite probability mixture and then use \(\ell^1\) continuity. In particular a lattice heat semigroup contracts the raw fourth defect exactly. Gaussian continuum-center averaging is addressed separately in the signed-energy addendum; it must not be confused with the fourth cumulant of a mixture over those centers.

## 8. Current status

The finite-graph PSD assertion is proved, as are the absolute-field Loewner comparison, the quantitative bound (6.2), and positive-source Minkowski/convolution contraction. The tree and replica calculations are retained as complete structural checks. This theorem corrects the earlier checkpoint's missing-PSD status.

The accompanying signed-energy addendum establishes the actual Gaussian-source consequences and supersedes only the sign-status sentences in the two frozen law-flow drafts. It does not alter their proofs or hashes. The additional one-sided inequalities do not provide a closed scale-normalized marginal flow, a positive limiting Binder defect, a fixed pure-power normalization, or full-sequence convergence. The original three-dimensional critical Ising conformal-limit problem remains open in this research unit.
