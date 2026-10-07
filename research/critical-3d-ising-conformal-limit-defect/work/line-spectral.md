# Longitudinal spectral measure of the straight twist

Research date: 2026-10-08. This is a fixed-mesh theorem for the infinite straight defect specified below. It uses the unique critical signed Gibbs state and clustering proved, from the cited literature, in [thermodynamic-limit.md](thermodynamic-limit.md). It does not assume a conformal defect, a continuum displacement operator, or a spectral gap.

## Model and statement

Write lattice sites as \((x,y,z)\). Put \(\eta_e=-1\) precisely on the transverse bonds

\[
\{(x,0,z),(x,1,z)\},\qquad x\ge1,\ z\in\mathbb Z,
\tag{1}
\]

and \(\eta_e=1\) on every other nearest-neighbor bond. The frustrated plaquettes form the straight dual line \(x=y=1/2\), parallel to the \(z\)-axis. In particular, every bond parallel to \(z\) has positive coupling, and the entire sign pattern is independent of \(z\).

Let \(\mu_\eta\) be the unique zero-field Gibbs state for couplings \(\beta_c\eta_e\) supplied by the thermodynamic note. It is invariant under longitudinal translations and under both longitudinal site and bond reflections, since these preserve the specification and uniqueness identifies the transformed state.

Let \(F\) be any bounded real observable depending on a fixed finite subset \(A\) of the slice \(z=0\), and let \(F_n\) be its translate to \(z=n\). Write

\[
\overline F=F-\mu_\eta(F),\qquad
C_F(n)=\mu_\eta(\overline F_0\overline F_n),\quad n\ge0.
\tag{2}
\]

**Theorem.** There is a unique finite positive Borel measure \(\rho_F\) on \([0,1]\) such that

\[
\boxed{C_F(n)=\int_{[0,1]}\lambda^n\,d\rho_F(\lambda),\qquad n=0,1,\ldots.}
\tag{3}
\]

Here \(\lambda^0=1\), including at \(\lambda=0\). Its total mass is \(\operatorname{Var}_{\mu_\eta}F\), and

\[
\rho_F(\{1\})=0.
\tag{4}
\]

The state is reflection positive with respect to the two longitudinal reflections. For a standard two-component real vector of slice observables transforming covariantly under the transverse gauge-compensated \(D_4\) action, the matrix spectral measure is proportional to the identity, as made precise below.

The subsequent [local inverse-transfer estimate](vector-energy-bound.md) additionally proves \(\rho_F(\{0\})=0\) for these fixed finite-support slice observables. The compactness proof below alone permits such an atom; its exclusion uses that extra local estimate. The separate [critical covariance comparison](critical-modulus.md) supplies \(C_F(n)=O(n^{-1})\) and quantitative small-energy upper bounds.

For the specific straight-line vector, the further [spatial-folding result](replica-localization.md) improves this to \(O(n^{-2})\), finite susceptibility, and inverse-gap moments below order two. It is a model-specific strengthening, not an assertion of inverse-square decay for every local slice observable.

The positivity is in this particular longitudinal channel. No corresponding conclusion for an arbitrarily bent line, a tilted reflection plane, or a general signed background follows from this argument. A general observable occupying several \(z\)-slices is also outside the direct statement (3), because overlapping translates need not have this moment representation starting at \(n=0\).

## Transfer operator on a transverse strip

Let \(W\subset\mathbb Z^2\) be finite. Use the induced transverse edges in \(W\), with free transverse boundary, and let a slice configuration be \(s\in\{-1,1\}^W\). At inverse temperature \(\beta=\beta_c>0\), set

\[
D_W(s)=\exp\left(\beta\sum_{\substack{e=\{u,v\}\\u,v\in W}}
\eta_e s_us_v\right),\qquad
B_W(s,t)=\exp\left(\beta\sum_{u\in W}s_ut_u\right),
\tag{5}
\]

\[
T_W=D_W^{1/2}B_WD_W^{1/2}.
\tag{6}
\]

Here \(D_W\) means the diagonal matrix with entries \(D_W(s)>0\). Its transverse couplings may be frustrated. The longitudinal kernel is the tensor product

\[
B_W=\bigotimes_{u\in W}
\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix}.
\tag{7}
\]

Each factor has strictly positive eigenvalues \(2\cosh\beta\) and \(2\sinh\beta\). Hence \(B_W\), and by congruence \(T_W\), are real symmetric positive definite. In addition every entry of \(T_W\) is strictly positive. The finite-dimensional Perron–Frobenius theorem gives a simple largest eigenvalue \(\Lambda_W>0\) with a strictly positive normalized eigenvector \(\psi_W\), chosen with \(\sum_s\psi_W(s)^2=1\). All other eigenvalues lie strictly between \(0\) and \(\Lambda_W\).

Define the self-adjoint contraction

\[
P_W=\Lambda_W^{-1}T_W,\qquad 0<P_W\le I.
\tag{8}
\]

This is not the stochastic transition matrix. The latter is

\[
K_W(s,t)=\frac{T_W(s,t)\psi_W(t)}
{\Lambda_W\psi_W(s)},\qquad
\pi_W(s)=\psi_W(s)^2.
\tag{9}
\]

The eigenvector equation shows that \(K_W\) is stochastic. Symmetry of \(T_W\) gives detailed balance with \(\pi_W\). The unitary map \(f\mapsto \psi_W f\) from \(L^2(\pi_W)\) to Euclidean slice space conjugates \(K_W\) to \(P_W\).

## Removal of the free end

On the finite free cylinder \(W\times\{-L,\ldots,L\}\), the spin weight is

\[
\prod_{z=-L}^{L}D_W(s_z)
\prod_{z=-L}^{L-1}B_W(s_z,s_{z+1}).
\tag{10}
\]

With the end vector \(v_W(s)=D_W(s)^{1/2}\), its partition function is

\[
Z_{W,L}=\langle v_W,T_W^{2L}v_W\rangle.
\tag{11}
\]

At each fixed \(W\),

\[
\Lambda_W^{-k}T_W^k\longrightarrow
|\psi_W\rangle\langle\psi_W|
\quad\text{in matrix norm as }k\to\infty.
\tag{12}
\]

The overlap \(\langle v_W,\psi_W\rangle\) is positive. Inserting a fixed finite block of slice configurations in (11), applying (12) on its two sides, and cancelling the common end factor shows that its limiting law is

\[
\mu_W(s_a,\ldots,s_b)
=\psi_W(s_a)\psi_W(s_b)
\prod_{z=a}^{b-1}\frac{T_W(s_z,s_{z+1})}{\Lambda_W}.
\tag{13}
\]

The formula includes \(a=b\), for which the empty product gives \(\pi_W(s_a)\). It is exactly the stationary reversible Markov law (9). Thus the free ends disappear without selecting a phase on the infinite strip.

As a local limit of free cylinders, \(\mu_W\) satisfies the Ising DLR equations for the graph \(W\times\mathbb Z\). This also follows directly from (13): conditioning a finite block on its adjacent slices gives the product of the original transverse and longitudinal Gibbs factors. Consistency of the finite Ising specification then gives the conditional law on any subset of that block.

For a slice observable \(F\) whose support lies in \(W\), put \(m_W=\mu_W(F)\) and

\[
f_W(s)=(F(s)-m_W)\psi_W(s).
\tag{14}
\]

Then \(\langle\psi_W,f_W\rangle=0\), and the Markov representation gives, for every \(n\ge0\),

\[
C_{F,W}(n)=\operatorname{Cov}_{\mu_W}(F_0,F_n)
=\langle f_W,P_W^nf_W\rangle
=\int_{[0,1]}\lambda^n\,d\rho_{F,W}(\lambda).
\tag{15}
\]

The finite spectral measure is \(\rho_{F,W}(E)=\langle f_W,\mathbf1_E(P_W)f_W\rangle\). It has no atom at \(1\), because the eigenspace there is spanned by \(\psi_W\), and no atom at \(0\), because \(P_W>0\). The first property does not automatically persist under the width limit; that will require clustering.

No estimate uniform in \(W\) is used in removing the ends. In particular, (12) is not being asserted with a uniform spectral gap.

## Passage to infinite transverse width

Choose finite transverse sets \(W_j\) exhausting \(\mathbb Z^2\). Extend each strip measure by fixed spins outside \(W_j\times\mathbb Z\), solely to regard it as a probability measure on the same compact spin product space. This extension adds no exterior information about the strip spins. For a fixed finite three-dimensional region \(U\), eventually every transverse projection of \(U\cup\partial U\) lies in \(W_j\). Its conditional kernel under the extended strip law is then exactly the full signed Ising kernel on \(U\).

Every subsequential local limit is therefore DLR for the full background (1): multiply the strip DLR relation by any local exterior observable and pass to the local limit, using the finite range and boundedness of the kernel. The thermodynamic uniqueness theorem identifies every such subsequential limit with \(\mu_\eta\). Compactness consequently gives the full local convergence

\[
\mu_{W_j}\longrightarrow\mu_\eta.
\tag{16}
\]

This proves that removing the free ends first and then increasing the width gives the prescribed infinite state. Independently, the exhaustion result of the thermodynamic note identifies any jointly exhausting free boxes with the same state. No uniform Perron convergence or unproved interchange of limits is needed.

For the fixed observable \(F\), local convergence implies \(m_{W_j}\to\mu_\eta(F)\) and

\[
C_{F,W_j}(n)\longrightarrow C_F(n)
\quad\text{for every fixed integer }n\ge0.
\tag{17}
\]

The centering in (14) must use \(m_{W_j}\), rather than the infinite-volume mean, when constructing the finite measure with no top-eigenvector component.

The masses of \(\rho_{F,W_j}\) equal \(\operatorname{Var}_{\mu_{W_j}}F\le\|F\|_\infty^2\). Positive measures with uniformly bounded mass on the compact interval \([0,1]\) have weakly convergent subsequences. Every such limit has the moments (17). If two finite measures on \([0,1]\) have all the same moments, they agree on every polynomial and hence every continuous function by uniform polynomial approximation; they are equal. Thus the spectral limit is unique, the entire sequence \(\rho_{F,W_j}\) converges weakly, and (3) follows.

The compactness argument alone allows an atom at \(0\) after taking this limit. Strict positivity of every finite transfer matrix does not imply a uniform positive lower spectral bound. For the local observables considered here, the later inverse-transfer estimate cited after the theorem excludes that atom by a separate argument.

## Reflection positivity

Let \(\theta_0(x,y,z)=(x,y,-z)\) and \(\theta_{1/2}(x,y,z)=(x,y,1-z)\). For a possibly complex observable \(H\), write \(\Theta H=\overline{H\circ\theta}\).

First work on a finite cylinder symmetric about the relevant reflection plane. For bond reflection \(\theta_{1/2}\), split the cylinder into the two halves \(z\le0\) and \(z\ge1\). Their only connecting interactions are the positive longitudinal bonds. Summing all spins in the positive half except its boundary slice, with an insertion of \(H\), gives a complex vector \(h(s)\). The identical reflected transverse weights and the cross-plane kernel yield

\[
\mu_{W,L}((\Theta H)H)
=\frac1{Z_{W,L}}\sum_{s,t}\overline{h(s)}B_W(s,t)h(t)\ge0
\tag{18}
\]

for \(H\) supported in the positive half. Here the cylinder and partition function have the corresponding symmetric even number of slices; their precise endpoint label does not affect the displayed factorization. The inequality is exactly the positive definiteness in (7), not a ferromagnetic inequality for the transverse signed model.

For site reflection \(\theta_0\), condition on the shared slice \(z=0\). The two open halves are conditionally independent and have reflected weights. Even when \(H\) depends on the shared slice, the resulting expression is a positive weighted sum of squared moduli of half-cylinder sums:

\[
\mu_{W,L}((\Theta H)H)
=\frac1{Z_{W,L}}\sum_sD_W(s)\,|h_0(s)|^2\ge0.
\tag{19}
\]

One may first remove the ends as above and then increase \(W\). Every bounded local half-space observable is eventually present, so local convergence passes both inequalities to \(\mu_\eta\).

The result extends to every \(L^2(\mu_\eta)\) observable measurable in the respective closed positive half-space. Indeed, conditional expectations \(H_k\) on increasing finite sets of half-space spins converge to \(H\) in \(L^2\). Reflection invariance makes \(\Theta\) an isometry, so

\[
\left|\mu_\eta((\Theta H)H)-\mu_\eta((\Theta H_k)H_k)\right|
\le(\|H\|_2+\|H_k\|_2)\|H-H_k\|_2\longrightarrow0.
\tag{20}
\]

This establishes longitudinal reflection positivity as a state property, beyond the two-point consequence (3).

## Spectral consequence

Write \(\Delta C(n)=C(n+1)-C(n)\). Formula (3) gives the complete monotonicity inequalities

\[
\boxed{(-1)^k\Delta^kC_F(n)
=\int_{[0,1]}\lambda^n(1-\lambda)^k\,d\rho_F(\lambda)\ge0}
\quad(n,k\ge0).
\tag{21}
\]

In particular \(C_F(n)\ge0\) and the sequence is decreasing. Cauchy–Schwarz in the spectral measure gives log convexity,

\[
C_F(n+1)^2\le C_F(n)C_F(n+2),\qquad n\ge0.
\tag{22}
\]

For any finitely many real numbers \(a_i\), there are also the two Hankel positivity conditions

\[
\sum_{i,j}a_ia_jC_F(i+j)
=\int\left(\sum_i a_i\lambda^i\right)^2d\rho_F\ge0,
\qquad
\sum_{i,j}a_ia_jC_F(i+j+1)\ge0.
\tag{23}
\]

These inequalities are non-strict. They place useful consistency constraints on a proposed lattice displacement channel without assigning it a scaling dimension.

The clustering bound in the thermodynamic note applies to \(F_0,F_n\). Since their supports have distance at least \(n\), for every integer \(0\le r<n\),

\[
0\le C_F(n)
\le2\|F\|_\infty^2|A|\,m^+_{B_r(0)}(0).
\tag{24}
\]

Choosing \(r=\lfloor n/2\rfloor\) and using vanishing critical magnetization gives \(C_F(n)\to0\). Dominated convergence in (3) then proves

\[
\lim_{n\to\infty}C_F(n)=\rho_F(\{1\})=0,
\tag{25}
\]

which establishes (4). The point \(1\) may still belong to the topological support of the measure. Thus (25) asserts absence of a stationary centered component, not a positive mass gap.

Equivalently, push the restriction of \(\rho_F\) to \((0,1]\) forward by \(E=-\log\lambda\). The resulting finite measure \(\nu_F\) on \([0,\infty)\) satisfies

\[
C_F(n)=\rho_F(\{0\})\mathbf1_{\{n=0\}}
+\int_{[0,\infty)}e^{-En}\,d\nu_F(E),\qquad
\nu_F(\{0\})=0.
\tag{26}
\]

In this general representation a spectral atom at \(\lambda=0\) would be a zero-separation contact contribution; the later local inverse estimate makes this term zero for the present finite-support observables. Neither the density of \(\nu_F\) near \(E=0\) nor a power law follows from the representation alone.

## Vector channel

Let \(F=(F_1,\ldots,F_p)\) be bounded real observables on one fixed slice, each centered in \(\mu_\eta\). There is a unique symmetric positive semidefinite matrix-valued measure \(\rho=(\rho_{ij})\) on \([0,1]\) such that

\[
C_{ij}(n):=\mu_\eta(F_{i,0}F_{j,n})
=\int_{[0,1]}\lambda^n\,d\rho_{ij}(\lambda).
\tag{27}
\]

For a direct construction at finite width, center each component at its strip mean and set

\[
\rho_{ij,W}(E)=
\langle f_{i,W},\mathbf1_E(P_W)f_{j,W}\rangle.
\tag{28}
\]

For every vector \(a\), the contraction \(a^T\rho_W(E)a\) is a positive scalar spectral measure. Apply the scalar limit proof to every linear combination of components. Polarization, equivalently

\[
\rho_{ij}=\tfrac14\left(\rho_{F_i+F_j}-\rho_{F_i-F_j}\right),
\tag{29}
\]

then gives (27), with positive semidefiniteness on every Borel set. The spectral measure for \(F_i\pm F_j\) is constructed using its own mean as before; since the infinite components are centered, no additional infinite-volume correction appears. Uniqueness follows entry by entry from the moment argument. Clustering yields \(\rho(\{1\})=0\).

Suppose now \(p=2\), and the geometric construction supplies measure-preserving transverse symmetries \(G\) with

\[
F\circ G=R_GF,\qquad R_G\in D_4\subset O(2),
\tag{30}
\]

where \(R_G\) is the standard real vector representation and \(G\) acts identically on every longitudinal slice. These transformations may combine a transverse lattice symmetry with the spin gauge change needed to restore the chosen branch sheet. The thermodynamic note supplies gauge covariance and uniqueness; the verification that a particular observable obeys (30) belongs to its geometric definition.

Invariance and (30) give \(C(n)=R_GC(n)R_G^T\) at every \(n\). Moment uniqueness consequently gives

\[
\rho(E)=R_G\rho(E)R_G^T
\quad\text{for every Borel }E.
\tag{31}
\]

A real symmetric \(2\times2\) matrix invariant under the quarter-turn has equal diagonal entries and zero off-diagonal entry. Hence

\[
\boxed{\rho_{ij}(E)=\delta_{ij}\rho_{\mathrm{vec}}(E),\qquad
C_{ij}(n)=\delta_{ij}\int_{[0,1]}\lambda^n\,d\rho_{\mathrm{vec}}(\lambda).}
\tag{32}
\]

If the original vector is uncentered, its mean is already zero under (30), since a quarter-turn fixes no nonzero vector. No symmetry of the finite transverse approximants is needed; the argument uses the uniquely identified infinite state.

## Scope and dependency

The result uses [thermodynamic-limit.md](thermodynamic-limit.md), specifically uniqueness, exhaustion convergence, the uniform clustering estimate, and gauge covariance. That dependency was present as an uncommitted unit file while this note was written, at repository HEAD 220b5e1a1840366cc043966e098aa6dd82dd1632, and is now pinned in the foundational batch `9a788db`. Its source review is recorded in [thermodynamic-boundary-review.md](../msg/thermodynamic-boundary-review.md). No new external CFT or spectral assertion is required: all transfer, compactness, moment, and reflection arguments are given above.

The new control is a positive spectral measure for a specific lattice channel in a frustrated critical state. This restores positivity along the straight line without claiming general ferromagnetic positivity. It gives neither a continuum stress tensor nor the putative displacement dimension \(2\). The same type of positive spectral representation also occurs in free theories, so it is not a non-Gaussianity witness.

An independent reviewer checked the transfer positivity, the fixed-width removal of free ends, the DLR identification of the width limit, the moment-measure passage, both reflection planes, complete monotonicity, clustering at the spectral endpoint, and the conditional matrix symmetry argument. The review emphasized the single-slice restriction, width-dependent centering, the possible \(\lambda=0\) atom, and the distinction between absence of an atom at \(1\) and a spectral gap; those qualifications are included in the statement and proof. A subsequent review of the written proof confirmed the free-end and reflection weights and led to specifying fixed exterior spins in the compactness argument, so the extension cannot reveal extra strip information.
