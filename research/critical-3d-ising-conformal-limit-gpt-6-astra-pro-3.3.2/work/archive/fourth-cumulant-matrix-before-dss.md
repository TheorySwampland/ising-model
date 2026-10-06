# A fourth-cumulant matrix: exact pinning reduction and a tree Gram formula

Date: 2026-10-06. This is a finite-graph checkpoint for a possible strengthening of the signed-gradient four-point estimate. The universal positive-semidefinite assertion considered below remains unproved here. The note gives two complete structural results and identifies the precise gap in a natural replica argument. No numerical search is used as proof.

## 1. The candidate assertion

Let \(H=(V,E)\) be a finite zero-field Ising ferromagnet with finite nonnegative pair couplings \(J_{ij}\). Write

\[
G_{ij}=\langle\sigma_i\sigma_j\rangle,\qquad G_{ijab}=\langle\sigma_i\sigma_j\sigma_a\sigma_b\rangle,
\]

\[
U_4(i,j,a,b)=G_{ijab}-G_{ij}G_{ab}-G_{ia}G_{jb}-G_{ib}G_{ja},\qquad D^{ab}_{ij}=-U_4(i,j,a,b).
\tag{1.1}
\]

Repeated labels retain their spin algebra. The question is whether

\[
D^{ab}\succeq0\qquad\text{for every finite ferromagnet and every fixed pair }a,b.
\tag{1.2}
\]

Ordinary entrywise four-point inequalities give \(D^{ab}_{ij}\ge0\), but do not prove (1.2). Were (1.2) available, contraction in the two marked indices against any nonnegative weights would preserve positive semidefiniteness. In the Gaussian heat-flow notation of the companion note, it would give \(\operatorname{Cov}(K_N,Y_N^2)\le0\) after the justified finite-volume and source limits. Even that conclusion would only give \(\dot B_N\le4c_NB_N+O(e^{-cN})\); it would not establish Binder monotonicity or full-sequence convergence.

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

The universal finite-graph assertion (1.2) is equivalent to the following strong field comparison:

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

Thus an entrywise correlation domination theorem for arbitrary external fields cannot be silently substituted for the candidate matrix result. The candidate would prove the full quadratic-form comparison (3.1), including all signed test vectors, not merely an entrywise statement at zero field. No theorem supplying (3.1) is adopted in this checkpoint.

## 4. A complete Gram formula on a tree

The candidate is true on every finite tree. Zero couplings may first be removed, reducing to the component of \(a,b\). For distinct connected marks let \(P\) be the unique path from \(a\) to \(b\), and let \(\pi(i)\in P\) be the vertex at which the path from \(i\) first meets \(P\). Define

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

On a general graph the complement of a chosen \(a\)-to-\(b\) path can meet that path at several vertices. Its conditional means can then be nonlinear functions of several path spins. The one-root linear transfer used in (4.1)--(4.4) is no longer available. A proof for arbitrary graphs would need to retain these terms or produce a different Gram representation.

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

Thus a naive stochastic-domain comparison loses a necessary covariance contribution. This explicitly identifies a failed proof step, not a counterexample to (1.2) or (3.1). The special weights in the replica mixture might still produce the desired matrix inequality, but a further argument is required; none is supplied here.

## 6. Status and consequence for the current research

The results established here are the rank-one repeated-mark case, the exact Schur-complement/pinning equivalence, the universal equivalence with (3.1), and the tree Gram formula. The general finite-graph PSD assertion remains open in this checkpoint, and no signed-gradient covariance sign is added to the frozen Gaussian heat-flow proof.

The new heat-flow identities and their averaged negative response remain valid without this candidate strengthening. Resolving the matrix problem could provide an additional one-sided bound, but would still leave the scale-normalized Binder flow and higher energy transforms unclosed. No finite random search, entrywise GHS statement, or unproved extension of the tree conditional-mean formula is used as a proof of the original critical Ising scaling-limit problem.
