# Full Taylor augmentation and a vacuum parity response

Research date: 2026-10-06. This note belongs to the independent Ising 3.3.2 unit. The prescribed state throughout the native conclusion is the free-box critical nearest-neighbor Ising state on the complete lattice Z³. The real observation width is N, and the field parameter z is positive unless an even extension is stated.

The new finite identity is a sign theorem for the parity score in the vacuum current, with the observed root at an endpoint of the scored edge. It permits a complete odd Taylor average of the peer window theorem, including every repeated label and labels inside the window. The resulting actual-model estimate controls each of the two full-mixture rooted connection covariances. A Palm identity then transfers the vacuum response to the positive even-source surplus measure, with its radial weight retained.

The equal-status 3.3.3 inputs were read at commit 9de5395011351a5f67d1cea4f147eb008cc90358. The deterministic-window proof has blob 1efb621ca0784cdb0f973642da39c394a940b3ff, and its independent review has blob be9d5bce092d8c96bcbdbf94d308259eab38b40f. Their fixed-list window split and exterior minorization are inputs; the complete Taylor normalization, local-score sign identity, signed radial mark bound, individual mixture covariance estimate, and even-surplus Palm response below are derived here. The separate source audit records every file and primary-source reading depth.

## 1. A component comparison with arbitrary marked labels

Start on a finite connected graph with positive finite couplings. Let

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_T=\sum_{\partial n=T}w(n),\qquad
g_T=Z_T/Z_0,\qquad \mu_T=w/Z_T.
\tag{TA1}
\]

Fix an edge e={u,v}, and set

\[
B=\{u,v\},\qquad t=\tanh J_e,\qquad
g=g_B=G_{uv}\ge t>0.
\]

The last inequality follows by GKS after deleting every edge except e. Let T be any admissible even source set. The first law is

\[
Q=\mu_0\otimes\mu_T,
\]

and its augmentation replaces the first color:

\[
Q^+=\mu_B\otimes\mu_T.
\]

No condition requires T to avoid u or v. For an ordered marked list p_1,...,p_k, repetitions allowed, and real coefficients a_j, write

\[
L_v^a=\sum_j a_j\mathbf1_{\{p_j\in C_v\}},\qquad
M_u^a=\sum_j a_j\mathbf1_{\{p_j\in C_u,\ v\notin C_u\}},
\qquad
\alpha^a=E_{Q^+}L_v^a-E_Q L_v^a.
\tag{TA2}
\]

Every component refers to the positive support of the total of the two actual integer currents.

For a possible record C_{p_j}=S that avoids B, the component factorization gives

\[
Q^+(C_{p_j}=S)
=Q(C_{p_j}=S)\frac{G_{uv}(G\setminus S)}g.
\tag{TA3}
\]

Here the current with sources T can have nonempty sources inside S. Its constrained inside factor and its complete outside partition function are identical in the two laws. The crossing currents are zero. The second comparison factor is therefore exactly the displayed vacuum-to-B correlation ratio. If an internal or outside source partition vanishes, the unnormalized factorization gives the equality without division by that record probability.

Define

\[
\Gamma_j=\sum_{\substack{S\ni p_j\\S\cap B=\varnothing}}
Q(C_{p_j}=S)
\left(1-\frac{G_{uv}(G\setminus S)}g\right)\ge0.
\tag{TA4}
\]

In the augmented law, the B-current connects u and v. Consequently L_v^a there counts precisely the labels that hit B. Under Q the same B-hit count is L_v^a+M_u^a. Summing the complements of the miss records (TA3) proves

\[
\boxed{\alpha^a=E_QM_u^a+\sum_j a_j\Gamma_j.}
\tag{TA5}
\]

For a_j≥0, both terms are nonnegative. A marked label at u contributes through M_u^a and has no miss record in (TA4). A label at v is always in the root component. Repeated labels are separate terms throughout.

Let W contain u and v. It may contain marked labels. Set

\[
b_W=1-\frac{G_{uv}(W,\mathrm{free})}g,
\qquad
\widehat L_W^a=\sum_j a_j\mathbf1_{\{p_j\leftrightarrow W\}},
\]

where W is wired after deleting only its internal edges; labels in W are included by a length-zero path. Write M_W^a for the weighted labels in non-v components meeting W. Then

\[
\widehat L_W^a=L_v^a+M_W^a.
\tag{TA6}
\]

The first-entry path makes the wired variable measurable in the exterior current together with the label list. Put

\[
V_W^a=\sum_j a_j\sum_{\substack{S\ni p_j\\S\cap W=\varnothing}}
Q(C_{p_j}=S)
\left(1-\frac{G_{uv}(G\setminus S)}g\right).
\]

A deleted record avoiding W leaves its induced graph intact. GKS bounds its bracket by b_W. Splitting the other records according to whether they meet W gives

\[
|\alpha^a-V_W^a|\le E_QM_W^{|a|},
\qquad
|V_W^a|
\le b_W E_Q\sum_j |a_j|\mathbf1_{\{p_j\not\leftrightarrow W\}}.
\tag{TA7}
\]

To check the first bound, the nonroot components meeting W and containing u supply M_u, while those avoiding both roots supply the remaining component sum in (TA5). These two sets of ports partition M_W. No second copy of M_u is needed. For unit weights this recovers the peer's compensated window estimate with coefficient k-E\widehat K_W.

## 2. The exact local vacuum-score sign

Define the score in the vacuum color,

\[
\Psi_e^0=t^{\,1-2(n_0(e)\bmod2)}.
\tag{TA8}
\]

Conditional on all counts away from e, its old parity fixes the even or odd normalizer cosh J_e or sinh J_e. Multiplication by \(\Psi_e^0\) exchanges these normalizers. After tilting Q by \(\Psi_e^0/g\), resample n_0(e) from the complete opposite-parity Poisson-weight distribution, retaining the other color. The output law is exactly Q^+, and E_Q\Psi_e^0=g. All positive even counts are retained.

There is a pointwise connectivity fact for this kernel. If the old vacuum count on e is odd, the edge lies in the even-degree finite graph of odd vacuum edges. It therefore has an alternative odd-edge path between u and v. Resampling that edge to a possibly zero even count cannot change any total-current connection. If the old count is positive and even, its odd replacement remains positive. The only possible change of the connectivity partition is addition of e when its old vacuum count is zero.

If u and v were already connected in the old total support, adding e changes no component. Otherwise both old colors have count zero on e, the old score is t, and the new odd count joins precisely their two components. The increment of L_v^a is then M_u^a. Thus the kernel's expected increment under the tilted old law is exactly

\[
E_{\text{tilted old}}(L_v^{a,\mathrm{new}}-L_v^{a,\mathrm{old}})
=\frac tg E_QM_u^a.
\]

Combining this with the tilting covariance and (TA5) gives

\[
\boxed{
\operatorname{Cov}_Q(\Psi_e^0,L_v^a)
=g\alpha^a-tE_QM_u^a
=(g-t)E_QM_u^a+g\sum_j a_j\Gamma_j.
}
\tag{TA9}
\]

In particular,

\[
\boxed{\operatorname{Cov}_Q(\Psi_e^0,L_v^a)\ge0
\quad\text{if every }a_j\ge0.}
\tag{TA10}
\]

This holds for an arbitrary independent current with the even source set T. The root v must be an endpoint of e. This is a selected vacuum-score statement; no association of the complete double-current law is claimed. In particular it places no sign on the covariance of L_v with the total-current event u↔v, which can be negative.

The positive coefficients in the last expression in (TA9) also imply, for signed a,

\[
\begin{aligned}
|\operatorname{Cov}_Q(\Psi_e^0,L_v^a)|
&\le\operatorname{Cov}_Q(\Psi_e^0,L_v^{|a|})\\
&\le g\alpha^{|a|}\\
&\le g\left[
E_QM_W^{|a|}
+b_W E_Q\sum_j |a_j|\mathbf1_{\{p_j\not\leftrightarrow W\}}
\right].
\end{aligned}
\tag{TA11}
\]

The last bound uses (TA7) with nonnegative marks. The theorem does not require W to avoid the labels.

For comparison, the known exterior minorization has the same normalization but no root observation. On a fixed exterior current m outside E(W), with even inside boundary T_m, the ratio of its B-source and vacuum atom weights is governed by

\[
Z_{B\triangle T_m}(W)Z_0(W)
\ge Z_B(W)Z_{T_m}(W).
\]

This is finite spin GKS, including overlapping source sets. It proves

\[
\mu_B|_{\mathrm{ext}(W)}
\ge(1-b_W)\mu_0|_{\mathrm{ext}(W)}.
\tag{TA12}
\]

The new term \((g-t)EM_u\) in (TA9) records the exact root-level correction between an exterior hit observable and the root's own label count.

## 3. Whole positive odd Taylor averaging

Let f≥0 be a nonzero finite source with

\[
Y=f\cdot\sigma,\qquad EY^2=1,\qquad
\ell_x=(Gf)_x,\quad
M(z)=Ee^{zY},\quad
H_x(z)=E[\sigma_x\sinh(zY)],\quad
m_x(z)=H_x(z)/M(z).
\tag{TA13}
\]

At a root v, the joint law \(\mathcal Q_v^z\) first chooses an odd ordered list of length m with probability

\[
\frac{z^m\prod_{j=1}^m f_{p_j}\,
g_{\{v\}\triangle\operatorname{par}(p_1,\ldots,p_m)}}
{m!H_v(z)},
\tag{TA14}
\]

then draws the two currents with sources \(0\) and
\(\{v\}\triangle\operatorname{par}(p_1,\ldots,p_m)\).
The vacuum current is independent of the entire list/sourced-current pair. Labels are not restricted to distinct sites or to the exterior of W.

The retained switching proof gives

\[
\Omega_v(z)=E_{\mathcal Q_v^z}K_v
=\frac{z\ell_v}{m_v(z)},\qquad
1\le\Omega_v(z)\le e^{z^2/2}.
\tag{TA15}
\]

Every root component contains an odd number K_v≥1 of labels. At m=1 the sole label is connected to v and hence to W.

The marked pairing estimate

\[
E[\sigma_vY^{2n+1}]\le(2n+1)!!\,\ell_v
\]

and H_v(z)≥z\ell_v give the useful factorial budget

\[
\begin{aligned}
E_{\mathcal Q_v^z}(m-1)
&\le\frac{z\ell_v}{H_v(z)}
\sum_{n\ge0}\frac{2n}{n!}\left(\frac{z^2}{2}\right)^n\\
&\le z^2e^{z^2/2}.
\end{aligned}
\tag{TA16}
\]

In particular \(E(m-\widehat K_W)\le z^2e^{z^2/2}\). Averaging (TA5) and (TA7) uses the same root-v list law before and after vacuum augmentation. Denote its augmentation gain by \(\bar\alpha_{u\leftarrow v}\). The complete result is

\[
\boxed{
0\le\bar\alpha_{u\leftarrow v}
\le E_{\mathcal Q_v^z}M_W+
z^2e^{z^2/2}b_W,
}
\tag{TA17}
\]

\[
\boxed{
0\le\operatorname{Cov}_{\mathcal Q_v^z}(\Psi_e^0,K_v)
\le g\left(E_{\mathcal Q_v^z}M_W+
z^2e^{z^2/2}b_W\right).
}
\tag{TA18}
\]

Because the conditional expectation of the vacuum score is always g, averaging its fixed-list covariance does give the displayed covariance of the joint law. The rooted connection covariance in Section 5 has a different normalization and requires a separate calculation.

The nonroot estimate retains the exact rare marked normalizer. For any real site mark a and the selected-label observable M_W^{|a|}, the twice-switched bound of the retained Taylor proof yields

\[
\boxed{
E_{\mathcal Q_v^z}M_W^{|a|}
\le z^2\left[
\sum_{x\in\partial_{\mathrm{in}}W}(G(|a|f))_x\ell_x
+\sum_{x\in W}|a(x)|f_x\ell_x
\right].
}
\tag{TA19}
\]

For clarity, after selecting two distinct label indices, the marked selected label contributes \((G(|a|f))_x\), the second contributes \(\ell_x\), and removing the two indices leaves the exact odd Taylor series H_v(z). It cancels the denominator in (TA14) before any lower bound for H_v is inserted. The factorial cancellation is m(m-1)/m!=1/(m-2)!. When the selected first label is fixed at x, its factor becomes |a(x)|f_x and gives the second term. Nonroot components meeting W through several boundary vertices are bounded by a union over first-entry vertices, not counted as independent components. The length-zero internal-label term is retained.

## 4. Signed radial marks

The fixed-list sign theorem can be used with a signed spatial mark only after taking its absolute value in the positive kernel. To bound the remaining outside-label mass, write

\[
L_a(v)=(G(|a|f))_v,\qquad
C_a=f^TG(|a|f).
\]

Selecting one marked label and pairing the two distinguished variables \(\sigma_v\) and \((|a|f)\cdot\sigma\) gives, for n≥0,

\[
E[\sigma_v((|a|f)\cdot\sigma)Y^{2n}]
\le(2n-1)!!\,[L_a(v)+2n\,\ell_v C_a].
\tag{TA20}
\]

For n=0 the right side is L_a(v). The first pairing type joins the two distinguished variables; the second joins each to one of the 2n copies of Y. Their multiplicities are respectively (2n-1)!! and 2n(2n-1)!!, so no lost factorial or extra variance occurs.

At list length m=1 no label misses W. Summing (TA20) only over m≥3 therefore gives

\[
\begin{aligned}
E_{\mathcal Q_v^z}\!\left[
\mathbf1_{\{m\ge3\}}\sum_j|a(p_j)|
\right]
&\le
\frac{L_a(v)}{\ell_v}(e^{z^2/2}-1)
+z^2 C_a e^{z^2/2}\\
&=:T_{v,a}(z).
\end{aligned}
\tag{TA21}
\]

It follows from (TA7) and (TA11) that

\[
\boxed{
|\bar\alpha_{u\leftarrow v}^{\,a}|
\le E_{\mathcal Q_v^z}M_W^{|a|}+b_WT_{v,a}(z),
\qquad
|\operatorname{Cov}_{\mathcal Q_v^z}(\Psi_e^0,L_v^a)|
\le g\left[E_{\mathcal Q_v^z}M_W^{|a|}+b_WT_{v,a}(z)\right].
}
\tag{TA22}
\]

Here \(\bar\alpha^a\) is the difference of the two expectations of \(L_v^a\), with identical root-v source-list weights. The mean of a signed L_v^a need not be nonnegative.

For the native Gaussian source, use

\[
f_N(x)=b_Ne^{-|x|^2/(2N^2)},\quad
b_N=V_N^{-1/2},\quad
q_N(x)=|x|^2/N^2,\quad
k_N=\mu_N(q_N)\in[0,3],\quad
\mu_N(x)=f_N(x)(Gf_N)_x.
\tag{TA23}
\]

The retained complete Gaussian convolution and positive spectral argument give

\[
V_N\asymp N^3\chi_{\lfloor N\rfloor},\qquad
\sup_x(Gf_N)_x\le Cb_N\chi_{\lfloor N\rfloor},
\qquad
(Gf_N)_v\ge c_A b_N\chi_{\lfloor N\rfloor}
\quad(|v|\le AN).
\tag{TA24}
\]

A larger positive Gaussian dominates \(|q_N-k_N|f_N\) and \((1+q_N)f_N\). Its convolution has the same upper bound in (TA24), up to a constant, and its covariance with f_N is bounded. Thus for either a_N=q_N-k_N or a_N=1+q_N,

\[
L_{a_N}(v)/\ell_v+C_{a_N}\le C_A
\quad(|v|\le AN),
\qquad T_{v,a_N}(z)\le C_{A,Z}z^2
\quad(0<z\le Z).
\tag{TA25}
\]

Let W=\Lambda_R(v), R≥2, so it contains the adjacent u. Write

\[
\mathfrak e_N(R)
=\frac{R^2\chi_{\lfloor N\rfloor}}{N^3}
+\frac{R^3}{N^3}.
\tag{TA26}
\]

The boundary and volume cardinalities, together with (TA19) and (TA24), give

\[
E M_W\le Cz^2\mathfrak e_N(R),\qquad
E M_W^{|a_N|}\le Cz^2\mathfrak e_N(R).
\tag{TA27}
\]

The first estimate is uniform in every root position. The marked convolution upper bound and the supremum of \(|a_N|f_N/b_N\) also make the second local-error estimate uniform in the root position; the root restriction in (TA25) is needed only for its whole-list radial-mark budget.

In the complete infinite critical lattice, translation and coordinate symmetries give a common fixed-neighbor deficit

\[
b_R=1-
\frac{G_{0,e_1}(\Lambda_R,\beta_c,\mathrm{free})}
{G_{0,e_1}(\mathbb Z^3,\beta_c)}
\downarrow0.
\tag{TA28}
\]

Take the translated window with its root at v and the appropriate coordinate orientation. Consequently

\[
0\le\bar\alpha_{u\leftarrow v}
\le z^2[C\mathfrak e_N(R)+e^{z^2/2}b_R],
\tag{TA29}
\]

and the same right side multiplied by g bounds the nonnegative vacuum covariance. For the centered radial mark, (TA22) gives its signed absolute bound

\[
|\bar\alpha_{u\leftarrow v}^{\,q_N-k_N}|
+g^{-1}|\operatorname{Cov}(\Psi_e^0,L_v^{q_N-k_N})|
\le C_{A,Z}z^2[\mathfrak e_N(R)+b_R].
\tag{TA30}
\]

This signed statement is not a radial ordering theorem.

## 5. The individual rooted connection covariance of the complete mixture

Let

\[
I_{uv}=\mathbf1_{\{u\leftrightarrow v\}},\quad
\bar q_u(z)=E_{\mathcal Q_u^z}I_{uv},\quad
\bar\delta_u(z)=\operatorname{Cov}_{\mathcal Q_u^z}(K_u-1,I_{uv}).
\tag{TA31}
\]

At a fixed list P, ordinary total-current switching gives

\[
Q^{0,\{u\}\triangle\operatorname{par}P}(I_{uv})
=g\,\frac{g_{\{v\}\triangle\operatorname{par}P}}
{g_{\{u\}\triangle\operatorname{par}P}}.
\]

Multiply this identity by the exact list weight (TA14) before summing. It yields

\[
\boxed{
\bar q_u(z)=g\,\frac{H_v(z)}{H_u(z)}
=g\,\frac{m_v(z)}{m_u(z)},\qquad
g^2\le\bar q_u(z)\le1,\qquad
\bar q_u(z)\bar q_v(z)=g^2.
}
\tag{TA32}
\]

The lower bound follows from GKS \(H_v\ge gH_u\); the upper bound follows from the probability representation. No rare root normalizer is discarded.

More precisely, conditional on I_{uv}, the source-list weights become

\[
\frac{z^m\prod_j f_{p_j}g_{\{v\}\triangle\operatorname{par}P}}
{m!H_v(z)}.
\]

Conditional total-current switching then gives the law with first sources B and second sources \(\{v\}\triangle\operatorname{par}P\). This is exactly the augmented root-v mixture used in (TA29). In that law u and v are connected, so the two root label counts agree. Therefore

\[
\boxed{
\frac{\bar\delta_u(z)}{\bar q_u(z)}
=\Omega_v(z)-\Omega_u(z)+\bar\alpha_{u\leftarrow v}(z).
}
\tag{TA33}
\]

This is the covariance of the full joint law. It is not obtained by averaging the fixed-list normalized covariances under an unchanged list distribution.

For native Gaussian f_N, the retained real-field profile proof gives

\[
|\Omega_v(z)-\Omega_u(z)|
\le C_{A,Z}z^2/N
\quad(|u|,|v|\le AN,\ |u-v|=1,\ 0<z\le Z)
\tag{TA34}
\]

for all sufficiently large real N. Combining it with (TA29) proves the individual estimate

\[
\boxed{
\frac{|\bar\delta_u(z)|}{\bar q_u(z)}
\le C_{A,Z}z^2
\left[N^{-1}+\mathfrak e_N(R)+b_R\right].
}
\tag{TA35}
\]

The corresponding bound for v holds on the same scales. The exact sum retains its sign:

\[
\frac{\bar\delta_u}{\bar q_u}+
\frac{\bar\delta_v}{\bar q_v}
=\bar\alpha_{u\leftarrow v}+\bar\alpha_{v\leftarrow u}\ge0.
\tag{TA36}
\]

The infrared bound \(\chi_{\lfloor N\rfloor}\le CN^2\) permits

\[
R(N)=\max\{2,\lfloor N^\alpha\rfloor\},\qquad0<\alpha<1/2.
\]

Then \(\mathfrak e_N(R)\le C(N^{2\alpha-1}+N^{3\alpha-3})\), so (TA35) is o(z²), uniformly for 0<z≤Z and the displayed macroscopic root window. The quantitative power terms are integrable in dN/N. No integrability or polynomial rate for b_R has been established. Multiplying this local estimate by N therefore supplies no controlled macroscopic transport argument.

The finite negative covariance examples in the peer source audit remain compatible with this theorem. Their domains are thin cycles with attached paths, while (TA34), (TA24), and (TA28) here refer to the complete critical lattice. No sign for \(\bar\delta_u\) was used.

## 6. A positive vacuum response of the even-source surplus measure

Use the complete even-source joint law \(\mathcal E_N^z\): an even ordered list of length m has weight

\[
\frac{z^m\prod_jf_N(p_j)g_{\operatorname{par}P}}{m!M_N(z)},
\tag{TA37}
\]

and currents have sources \(0,\operatorname{par}P\). A total-current component contains an even label count c_C. Define the nonnegative random location measure

\[
\mathscr S_x=
\sum_{j:p_j=x}(c_{C_{p_j}}-2)\ge0.
\tag{TA38}
\]

The two-label component has zero contribution. Its expectation is the retained surplus measure

\[
\nu_{N,z}(x)=E_{\mathcal E_N^z}\mathscr S_x
=z^2\mu_N(x)(1-\rho_{N,z}(x)),\qquad
\rho_{N,z}(x)=\frac{m_x(z)}{z\ell_x}.
\tag{TA39}
\]

Removing one chosen occurrence at x from the even ordered list leaves the exact odd root-x list law. Its current source set is unchanged, since adding the root mark x restores the removed parity. The remaining root component has K_x=c_C-1. The factorial cancellation is m/m!=1/(m-1)!, and the resulting Palm mass is

\[
\pi_x(z)=z f_N(x)H_x(z)/M_N(z)
=z f_N(x)m_x(z).
\tag{TA40}
\]

For a fixed edge e_x={x,x+e_i}, the score is in the same independent vacuum color in both laws. Hence

\[
E_{\mathcal E_N^z}[\Psi_{e_x}^0\mathscr S_x]
=\pi_x(z) E_{\mathcal Q_x^z}[\Psi_{e_x}^0(K_x-1)],
\]

and both score means equal the fixed-neighbor g. We obtain the exact Palm covariance identity

\[
\boxed{
\zeta_{N,z}^{\,i}(x)
:=\operatorname{Cov}_{\mathcal E_N^z}(\Psi_{e_x}^0,\mathscr S_x)
=\pi_x(z)\operatorname{Cov}_{\mathcal Q_x^z}(\Psi_{e_x}^0,K_x)
\ge0.
}
\tag{TA41}
\]

Thus a local vacuum parity score placed at the surplus location has a nonnegative response. The scored edge depends on x; this is not being identified with the covariance of one fixed edge score and the total surplus.

Put

\[
A_N(R,z)=C\mathfrak e_N(R)+e^{z^2/2}b_R.
\]

The root-uniform unweighted bound (TA29), together with \(m_x(z)\le z\ell_x\), gives

\[
0\le\zeta_{N,z}^{\,i}(x)
\le g z^4\mu_N(x)A_N(R,z).
\tag{TA42}
\]

Since \(\mu_N(1)=1\) and \(\mu_N(q_N)=k_N\le3\),

\[
\boxed{
\|\zeta_{N,z}^{\,i}\|_{1+q_N}
:=\sum_x(1+q_N(x))|\zeta_{N,z}^{\,i}(x)|
\le4g z^4 A_N(R,z).
}
\tag{TA43}
\]

The choice R=N^α above proves

\[
\sup_{0<z\le Z}z^{-4}
\|\zeta_{N,z}^{\,i}\|_{1+q_N}\longrightarrow0.
\tag{TA44}
\]

The same bound controls the centered radial weight q_N-k_N by \(|q_N-k_N|\le3(1+q_N)\). This is an absolute weighted estimate. Dividing by the surplus mass \(\mathscr D_N(z)\asymp_Z z^4B_N\) introduces \(A_N(R,z)/B_N\), which has not been shown to vanish or be integrable. The estimate does not supply a persistent non-Gaussian B_N or the signed integral required for the native scale flow.

## 7. Critical passage and count control

All finite component and parity arguments precede the infinite-volume limit. The current inputs are the retained fixed-finite-source weak convergence and absence of infinite marked double-current paths for the prescribed critical free state. The relevant primary locations were reopened: Aizenman–Duminil-Copin 1912.07973v4, Sections 3.1–3.2 and the latter's footnote 3; Panis 2406.15243v1, Section 2.1 and its finite-even-source weak-limit statement. Their general finite switching normalization was checked directly. No increasing-source theorem is imported.

For a fixed finite list and fixed finite set of marked vertices, the current component records localize with arbitrarily high probability to finitely many finite records. Current cylinder convergence then passes each record probability. Deleted-domain correlations are defined by monotone free exhaustion on the graph with that finite record removed. Their limits preserve (TA3) and the positive sums. In the augmented law one can also use its exact conditional total law in (TA32), whose denominator is at least g². This avoids any unproved statement about arbitrary unions of three currents.

For the complete odd mixture, first hold f finitely supported and fix a Taylor order cutoff. There are then only finitely many lists, so the fixed-list passage applies. The retained marked pairing estimate bounds all moments of the list count on bounded z intervals; in particular its second moment is bounded by \(e^{z^2/2}(1+4z^2+z^4)\). It gives uniform integrability of K and all unweighted counts used above. Weighted radial counts with fixed finite support are bounded by a constant times the list length.

Next, at fixed N and in the fixed infinite-volume state, remove the spatial source cutoff. The Gaussian source and its polynomially weighted versions are in ℓ¹. Their spin sums converge uniformly, the full Taylor coefficient measures are positive, and their normalizers converge to positive H_x(z) and M_N(z). The ordered-list laws converge in total variation. Weighted coefficient budgets are controlled by (TA20)–(TA21) and by the twice-switched marked bound (TA19); Gaussian location tails tend to zero in their convolution and covariance terms. Thus a polynomial mark can be truncated before the list cutoff is removed, with a uniform integrability estimate retaining its absolute value.

The even ensemble and its Palm identity can first be treated at finite cutoffs. The fourth moment of the even list count controls the surplus, which is at most m²; weighted location tails are bounded by the selected-label or selected-pair pairing budgets. Equivalently, (TA40) and \(m_x\le z\ell_x\), followed by (TA18), give the summable nonnegative upper bound in (TA42). These limits retain zero-length paths, repeated labels, the marked source occurrence used in the Palm map, and the original normalizers.

Only after these passages is N allowed to increase through all real values. The estimates do not exchange the Taylor order limit with an unproved source-uniform current theorem.

## 8. Check and remaining estimate

The exact scalar checker supplied with this note uses three fixed five-cycle fixtures. It analytically integrates all integer counts into their parity weights and then uses the exact even-even total-support probability t_e². It checks (TA5), (TA9), the positive vacuum covariance, and the negative total-current rooted covariance on the same heterogeneous fixture. A repeated-root-label fixture keeps the boundary set fixed while changing the marked count. There is no count cutoff or randomized graph search. The mathematical proof is the component and edge-resampling argument above; a finite fixture is not an infinite-volume test.

The result now separates three facts with their actual laws:

* The local vacuum parity score has a proved nonnegative covariance with a nonnegative label count rooted at its endpoint.
* Each rooted total-connection covariance of the complete positive Gaussian Taylor mixture tends to zero at the explicit bound (TA35), despite the lack of a general finite-current sign.
* The local vacuum response of the even surplus location measure tends to zero with the full radial weight, as an absolute measure estimate (TA43).

The macroscopic scale equation remains

\[
\partial_{\log N}\log M_N(z)
=-\nu_{N,z}(q_N-k_N).
\]

The signed quantity on its right is not the vacuum-response measure \(\zeta_{N,z}^{\,i}\). Its integrability, and the independent primitive controlling the fixed pure-power variance amplitude, are still open. A bound for b_R, an estimate after division by B_N, or an additional signed radial cancellation would each require further proof; none is inferred from the local response theorem.

