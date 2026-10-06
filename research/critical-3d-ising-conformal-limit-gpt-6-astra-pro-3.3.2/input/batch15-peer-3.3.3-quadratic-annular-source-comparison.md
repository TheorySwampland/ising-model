# A quadratic annular comparison for moving one current source

Written 2026-10-06. This note proves an annular comparison for the exterior of a single current in the actual critical nearest-neighbour Ising model on \(\mathbb Z^3\). A quadratic correction replaces the square-root concentration loss in the first-moment annular argument by \(C/|\mathcal K|\). The outer error remains a finite-source current escape probability, with its full prefactor retained. Consequently the result does not provide a power rate in the observation radius or a first-order conformal estimate.

The finite component-record and coloured-switching steps below were discussed with the root agent and the source-multiplicity agent. Both independently checked those steps and the cancellation in the normalized chain weights before this draft was written. This is the author proof, not an independent review. No numerical enumeration or mathematical checker was run.

## 1. Statement and notation

Write \(G_{ab}=\langle \sigma_a\sigma_b\rangle_{\beta_c}\), and let \(\mu_{ab}\) and \(\mu_0\) be the infinite-volume free currents with sources \(\{a,b\}\) and no sources. Set \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\), and let \(\mathcal E_N=\mathbb E\setminus E(\Lambda_N)\). Thus the observed exterior includes edges crossing the boundary of \(\Lambda_N\). Proving the result for this exterior also proves it for edges with both endpoints outside the box.

Fix \(x,x'\in\Lambda_n\), \(p\notin\Lambda_N\), and

\[
m\ge 2dn,\qquad M\ge 2m,\qquad N\ge 2dM,\qquad d=3.
\tag{1}
\]

Choose \(L\) regular dyadic radii

\[
m\le R_1<\cdots<R_L\le M/2,\qquad
R_{k+1}\ge C_0R_k,
\tag{2}
\]

where \(C_0\) is larger than the geometric constants and the constant in regularity property P4. These are selected-order indices: \(k+1\) means the next retained radius, not the next dyadic radius.

For the common far source \(p\), use the same admissible sets for both near roots:

\[
\mathcal A_k=\left\{z\in\operatorname{Ann}(R_k,2R_k):
G_{yp}\le \left(1+C_{\rm reg}\frac{|y-z|}{|p|}\right)G_{zp}
\ \text{for every }y\in\Lambda_{R_k/d}\right\}.
\tag{3}
\]

These are Panis's sets in (5.3). All norms below may be taken to be the maximum norm, with dimensional constants adjusted. Define

\[
a_{x,p}(z)=\frac{G_{xz}G_{zp}}{G_{xp}},\qquad
A_x(k)=\sum_{z\in\mathcal A_k}a_{x,p}(z),\qquad
S_x(k)=G_{xp}A_x(k).
\tag{4}
\]

For later use, put

\[
g_*(M)=\min_{\substack{a,b\in\Lambda_M\\a\ne b}}G_{ab}>0,\qquad
\rho_M(N)=\max_{\substack{a,b\in\Lambda_M\\a\ne b}}
\mu_{ab}\big(C_a\not\subset\Lambda_N\big).
\tag{5}
\]

Here \(C_a\) is the component in the single current. The event in (5) is a cylinder event: a first exit from \(\Lambda_N\) is witnessed inside \(\Lambda_{N+1}\).

**Theorem.** There is a constant depending only on the regular-scale constants and the dimension such that

\[
\left\|\mu_{xp}|_{\mathcal E_N}-\mu_{x'p}|_{\mathcal E_N}\right\|_{\rm TV}
\le C\left[
\frac{|x-x'|}{m}+\frac1L+
\frac{\rho_M(N)}{g_*(M)}
\right].
\tag{6}
\]

The convention is \(\|\mu-\nu\|_{\rm TV}=\sup_{0\le F\le1}|\mu(F)-\nu(F)|\). The same right-hand side is uniform over the far source \(p\notin\Lambda_N\).

Moreover, if

\[
\pi_{\rm FK}(M,N)
=\phi_{\beta_c}\big(\Lambda_M\leftrightarrow\Lambda_N^c\big),
\]

then

\[
\rho_M(N)\le \frac{\pi_{\rm FK}(M,N)}{g_*(M)}.
\tag{7}
\]

In particular \(\rho_M(N)\to0\) for each fixed \(M\). Equation (6) retains the stronger current tail; (7) is an optional, weaker replacement.

The primary inputs are [Panis, arXiv:2406.15243v1, §5](https://arxiv.org/html/2406.15243v1#S5), and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition 6.6 and Appendix A.1–A.2](https://arxiv.org/html/1912.07973v4). Panis supplies the critical three-dimensional regular-scale setup. The component-record comparison and its unconditional two-source gain already appear in ADC, Lemma A.1 and (A.13). The two-point connectivity identities and upper bound used for the diagonal moment are (A.10)–(A.11). The gain with an arbitrary bounded observable of the retained colour and the two successive exterior switches are proved here.

## 2. A conditional source-pair gain with the retained colour fixed

Sections 2–4 concern a finite connected ferromagnetic graph \(\Gamma\), with zero field. All displayed source partition functions are positive. Marker sets are fixed, while correlations, their normalizers, and the maximum single-current tail \(\rho_M(N)\) in those sections are computed in \(\Gamma\). Superscripts \(\Gamma\) are suppressed except where a deletion is involved. Section 7 explains their passage to the quantities in the theorem. Write

\[
Z_A=\sum_{\partial n=A}w(n),\qquad
G_{ab}=\frac{Z_{\{a,b\}}}{Z_0},\qquad
Q^{A,B}=\mu_A\otimes\mu_B.
\]

Correlations on a vertex-deleted graph are assigned the value zero when a required source vertex has been deleted. This convention represents the absence of a compatible current; it never divides by a deleted-graph partition function that is zero.

Let \(x,z,p,z'\) be distinct. Retain a first current \(m\) with sources \(zp\), and compare a second current with sources \(xz\) to a vacuum second current. For \(0\le F(m)\le1\), set

\[
J_{x,z,p,z'}(F)
=Q^{zp,xz}\!\left[F(m)\mathbf1_{\{z\leftrightarrow z'\}}\right]
-Q^{zp,0}\!\left[F(m)\mathbf1_{\{z\leftrightarrow z'\}}\right].
\tag{8}
\]

All connectivity in this section refers to the union of the two colours. Then

\[
0\le J_{x,z,p,z'}(F)\le J_{x,z,p,z'}(1)
\le \frac{G_{xz'}G_{zz'}}{G_{xz}}-G_{zz'}^2
\le \frac{G_{xz'}G_{zz'}}{G_{xz}}.
\tag{9}
\]

Here is a full record proof, including the component containing \(x\). Fix \(m\). If the component \(C_{z'}=T\) avoids both \(x\) and \(z\), all crossing values of \(m\) must vanish. The second colour inside \(T\) is vacuum in both laws. Factoring its outside partition function gives

\[
\mathbb P_{\mu_{xz}}(C_{z'}=T\mid m)
=\mathbb P_{\mu_0}(C_{z'}=T\mid m)
\frac{G_{xz}^{\,\Gamma\setminus T}}{G_{xz}^{\,\Gamma}}.
\tag{10}
\]

If \(x\in T\) but \(z\notin T\), the augmented probability is zero: a closed component cannot have exactly one source of the second colour. Define the ratio in (10) to be zero in that case. If a crossing value of \(m\) is positive, both record probabilities are zero.

The pair \(xz\) forces \(x\leftrightarrow z\) in the augmented law. Thus the increase in \(z\)-hit probability equals the increase in hit probability of the target \(\{x,z\}\), plus the vacuum-law probability of hitting \(x\) while avoiding \(z\). Equivalently, its conditional value is

\[
j(m)=
\sum_{\substack{T\ni z'\\z\notin T}}
\mathbb P_{\mu_0}(C_{z'}=T\mid m)
\left(1-\frac{G_{xz}^{\,\Gamma\setminus T}}{G_{xz}^{\,\Gamma}}\right)
\ge0.
\tag{11}
\]

GKS gives the sign of every summand. The records containing \(x\) contribute their full probability in (11); they have not been discarded. Hence \(J(F)=\mu_{zp}[Fj]\) lies between zero and \(J(1)\).

Under \(Q^{zp,0}\), a record avoiding \(z\) also avoids \(p\). Its ratio to the double-vacuum record is

\[
Q^{zp,0}(C_{z'}=T)
=Q^{0,0}(C_{z'}=T)
\frac{G_{zp}^{\,\Gamma\setminus T}}{G_{zp}^{\,\Gamma}}
\le Q^{0,0}(C_{z'}=T).
\tag{12}
\]

Replacing this ratio by one in the nonnegative sum (11) bounds \(J(1)\) by

\[
Q^{0,xz}(z'\leftrightarrow z)-Q^{0,0}(z'\leftrightarrow z)
=\frac{G_{xz'}G_{zz'}}{G_{xz}}-G_{zz'}^2.
\tag{13}
\]

The last equality is ordinary switching. This is precisely the unconditional gain in ADC (A.13), with the vertices relabelled. The argument above also preserves any \(F\) of the complete first colour. It is a component-record statement, not an FKG assertion about currents.

## 3. An exterior switch for a coloured observable

Continue on \(\Gamma\), and choose a set of observed edges \(\mathcal E\). Let

\[
Q=\mu_{xp}\otimes\mu_0,\qquad
Q'=\mu_{xz}\otimes\mu_{zp},\qquad
a=\frac{Z_{xz}Z_{zp}}{Z_{xp}Z_0}=a_{x,p}(z).
\]

For the total current \(N=n_1+n_2\), define

\[
\mathcal G_z(N)=
\left\{\exists k\le N:\ \partial k=\{z,p\},\
k_e=N_e\text{ for every }e\in\mathcal E\right\}.
\tag{14}
\]

Let \(H(N)\ge0\), and let \(0\le F\le1\) depend only on the first colour on \(\mathcal E\). The exact finite identity is

\[
Q\!\left[
\mathbf1_{\{x\leftrightarrow z\}}H(N)F(n_1)\mathbf1_{\mathcal G_z}
\right]
=a\,Q'\!\left[
H(N)F(n_2)\mathbf1_{\mathcal G_z}
\right].
\tag{15}
\]

To prove (15), fix a total multigraph with its strands labelled. On \(\mathcal G_z\), choose a feasible strand subset solely from this labelled total, independently of its colouring. Toggle the colours of those strands. Their boundary \(zp\) changes the colour sources from \((xp,0)\) to \((xz,zp)\). Every observed strand is toggled, so the old first-colour count on each observed edge equals the new second-colour count. This preserves the displayed coloured observable. All total-current events remain fixed. The factorial weights are exactly the counts of the colour assignments, and the ratio of their source normalizers is \(a\). Also, \(\mathcal G_z\) itself implies \(x\leftrightarrow z\): the complement \(N-k\) has boundary \(xz\).

Removing \(\mathcal G_z\) gives

\[
\left|
Q[\mathbf1_{\{x\leftrightarrow z\}}HF(n_1)]
-aQ'[HF(n_2)]
\right|
\le aQ'[H\mathbf1_{\mathcal G_z^c}].
\tag{16}
\]

Indeed, ordinary switching without \(F\) gives this same upper bound for each of the two nonnegative omitted terms. Their difference pays the bound once.

Take \(\mathcal E=E(\Gamma)\setminus E(\Lambda_N)\), with \(x,z\in\Lambda_M\subset\Lambda_N\). Under \(Q'\), if the source component of the \(xz\) colour stays in \(\Lambda_N\), construct \(k\) as follows: take the whole \(zp\) colour, and add every component of the \(xz\) colour that touches an observed edge. Every added component is sourceless, so \(\partial k=zp\), and all observed strands are included. This construction does not require components of different colours to be disjoint. Therefore

\[
Q'(\mathcal G_z^c)
\le \mu_{xz}(C_x\not\subset\Lambda_N).
\tag{17}
\]

Unlike the inner-and-outer switching event in Panis Definition 5.5, (14) imposes no zero condition in the inner box. Such a condition is unnecessary for a purely exterior observation. The identity does not replace \(F(n_1)\) by a function of the total current; it transfers \(F\) to the other colour by the toggle.

## 4. The exact ordered double insertion

For \(k<l\), choose \(z\in\mathcal A_k\), \(z'\in\mathcal A_l\). Under \(Q_x=\mu_{xp}\otimes\mu_0\), write \(I_z=\mathbf1_{\{x\leftrightarrow z\}}\). Apply (16) with \(H=I_{z'}\). In the split law \(x\leftrightarrow z\) is forced, so this \(H\) is also \(\mathbf1_{\{z\leftrightarrow z'\}}\). Next apply (8) while retaining the \(zp\) colour. Finally apply (16) a second time to \(\mu_{zp}\otimes\mu_0\), inserting \(z'\).

These three steps give an exact decomposition

\[
\begin{aligned}
Q_x[I_zI_{z'}F(n_1)]
={}&
\frac{G_{xz}G_{zz'}G_{z'p}}{G_{xp}}\mu_{z'p}(F)
+a_{x,p}(z)J_{x,z,p,z'}(F)\\
&+\varepsilon_1+a_{x,p}(z)\varepsilon_2,
\end{aligned}
\tag{18}
\]

where

\[
\begin{aligned}
|\varepsilon_1|
&\le a_{x,p}(z)\,
Q^{xz,zp}\!\left[
\mathbf1_{\{z\leftrightarrow z'\}}\mathbf1_{\mathcal G_z^c}
\right]
\le a_{x,p}(z)\rho_M(N),\\
|\varepsilon_2|
&\le a_{z,p}(z')\,\rho_M(N).
\end{aligned}
\tag{19}
\]

The probe-hit indicator in the first line is retained until the final inequality. The full source factor in (18) is

\[
a_{x,p}(z)a_{z,p}(z')
=\frac{G_{xz}G_{zz'}G_{z'p}}{G_{xp}}.
\tag{20}
\]

For \(F=1\), both remainders are exactly zero by ordinary switching, without restricting to \(\mathcal G_z\). Thus the chain term is a genuine lower bound on the ordered two-hit moment, and its excess is the nonnegative quantity \(a_{x,p}(z)J(1)\).

Define

\[
U_{x,k}=\frac1{A_x(k)}\sum_{z\in\mathcal A_k}I_z,\qquad
U_x=\frac1L\sum_{k=1}^LU_{x,k},\qquad
B_x=\max_k\frac{|\mathcal A_k|}{A_x(k)}.
\tag{21}
\]

Ordinary switching gives \(Q_xU_x=1\). The single-marker mixture is

\[
\Pi_x^{(1)}
=\frac1L\sum_{k,z\in\mathcal A_k}
\frac{a_{x,p}(z)}{A_x(k)}\,\mu_{zp}.
\tag{22}
\]

Its weights sum to one, and (16) gives

\[
|Q_x[U_xF]-\Pi_x^{(1)}(F)|\le \rho_M(N).
\tag{23}
\]

Let the unnormalized ordered-chain measure be

\[
\mathcal C_x
=\frac2{L^2}\sum_{\substack{k<l\\z\in\mathcal A_k,\ z'\in\mathcal A_l}}
\frac{G_{xz}G_{zz'}G_{z'p}}
{G_{xp}A_x(k)A_x(l)}\,\mu_{z'p},
\qquad c_x=\mathcal C_x(1).
\tag{24}
\]

Also put

\[
d_x=\frac1{L^2}\sum_k Q_x[U_{x,k}^2],\qquad
\eta_x=\frac2{L^2}\sum_{\substack{k<l\\z,z'}}
\frac{a_{x,p}(z)J_{x,z,p,z'}(1)}
{A_x(k)A_x(l)}.
\tag{25}
\]

Equations (18)–(20) imply the exact mass identity and the exterior estimate

\[
Q_x[U_x^2]=c_x+d_x+\eta_x,
\tag{26}
\]

\[
|Q_x[U_x^2F]-\mathcal C_x(F)|
\le d_x+\eta_x+(B_x+c_x)\rho_M(N).
\tag{27}
\]

The coefficient \(B_x\) is necessary in this estimate: summing the first error in (19) over the second marker produces \(|\mathcal A_l|/A_x(l)\). It has not been absorbed into a dimension-only constant.

## 5. The regular-scale budgets

Set \(g_k=G_{0,R_ke_1}\). Regularity gives

\[
G_{xz}\asymp g_k,\qquad
G_{xz'}\asymp G_{zz'}\asymp g_l\quad(k<l),\qquad
A_x(l)\ge c\sum_{z'\in\mathcal A_l}G_{xz'}.
\tag{28}
\]

The last inequality follows from (3) and (1); it requires only a lower bound on \(G_{z'p}/G_{xp}\). No unproved upper bound on that ratio is used.

Applying (9) and then (28) yields, for every \(k<l\),

\[
\begin{aligned}
\frac1{A_x(k)A_x(l)}
\sum_{z,z'}a_{x,p}(z)J_{x,z,p,z'}(1)
&\le
\frac1{A_x(k)A_x(l)}
\sum_{z,z'}a_{x,p}(z)
\frac{G_{xz'}G_{zz'}}{G_{xz}}\\
&\le C\,\frac{g_l}{g_k}.
\end{aligned}
\tag{29}
\]

P4 must be used in increasing selected-scale order. With \(C_0\) as in (2), it gives

\[
g_{k+1}\le \tfrac12g_k,\qquad
\sum_{k<l}\frac{g_l}{g_k}\le
\sum_{k<l}2^{-(l-k)}\le L.
\tag{30}
\]

Consequently \(\eta_x\le C/L\). The closest retained scales \(l=k+1\) are included in this sum; there are only \(L-1\) such terms. Insufficiently separated dyadic scales are removed when selecting (2), at a fixed loss in the scale count.

For completeness, the same-scale bound is

\[
Q_x[U_{x,k}^2]\le C.
\tag{31}
\]

This is the diagonal calculation in ADC (6.29)–(6.30). It can also be read directly from its finite-graph two-chain bound (A.11): order a pair \(z,z'\) so that \(G_{zp}\le G_{z'p}\). The two-hit probability is at most \(C G_{zz'}a_{x,p}(z')\), using P1 for \(G_{xz}/G_{xz'}\). The admissible set contains a sector with \(cR_k^d\) vertices, as in ADC Remark 6.5 and (6.17). P1 and P3 give \(\chi_{4R_k}\le CR_k^d g_k\), while (28) gives \(A_x(k)\ge cR_k^dg_k\). Summing first over \(z\), then over \(z'\), proves (31). Repeated markers \(z=z'\) are included in this same-scale budget. Thus \(d_x\le C/L\).

The standard concentration bound is also available as Panis Lemma 5.4:

\[
\sigma_x^2:=Q_x[(U_x-1)^2]\le C/L.
\tag{32}
\]

One may verify the required upper bound using only the preceding finite calculations. The chain coefficient for a fixed \(k<l\), divided by \(a_{x,p}(z)a_{x,p}(z')\), is

\[
\frac{G_{xp}}{G_{zp}}\frac{G_{zz'}}{G_{xz'}}
\le 1+C\frac{R_k}{R_l},
\tag{33}
\]

by (3) for the inner marker and P2 for the outer regular annulus. Equations (29), (31), \(Q_xU_x=1\), and the geometric sums of \(R_k/R_l\) and \(g_l/g_k\) give (32). This proof uses neither higher moments nor independence of the two marker hits.

From (26),

\[
|c_x-1|\le \sigma_x^2+d_x+\eta_x\le C/L.
\tag{34}
\]

For \(L\) above a fixed threshold, \(c_x\ge1/2\). Define the probability measure

\[
\Pi_x^{(2)}=\mathcal C_x/c_x.
\tag{35}
\]

Small \(L\) causes no problem for (6), since total variation is at most one and the constant multiplying \(1/L\) can cover those cases.

## 6. The quadratic correction and comparison of both roots

Use the signed correction \(V_x=2U_x-U_x^2\). The exact identity

\[
\mu_{xp}(F)-Q_x[V_xF]
=Q_x[(U_x-1)^2F]
\tag{36}
\]

has absolute value at most \(\sigma_x^2\) for \(0\le F\le1\). The correction need not be nonnegative. We use it only as a signed measure identity.

Combining (23), (27), (34), and (36) gives

\[
\left|\mu_{xp}(F)
-\big(2\Pi_x^{(1)}(F)-\Pi_x^{(2)}(F)\big)\right|
\le
2(\sigma_x^2+d_x+\eta_x)
+(2+B_x+c_x)\rho_M(N).
\tag{37}
\]

In particular the concentration contribution is \(C/L\), with no square root.

It remains to compare the two mixtures, using their common marker sets and common constituent laws. P2 gives

\[
\frac{G_{x'z}}{G_{xz}}=1+O\!\left(\frac{|x-x'|}{m}\right)
\tag{38}
\]

uniformly over every retained marker. If this error is not small, (6) is already trivial after increasing \(C\). Otherwise the same relative bound holds for \(S_{x'}(k)/S_x(k)\).

The weights in \(\Pi_x^{(1)}\) are \(G_{xz}G_{zp}/(LS_x(k))\), so (38) controls their ratios directly. The raw chain weight in (24), however, is

\[
W_x(k,z;l,z')
=\frac2{L^2}
\frac{G_{xp}G_{xz}G_{zz'}G_{z'p}}
{S_x(k)S_x(l)}.
\tag{39}
\]

Therefore

\[
\frac{W_{x'}(k,z;l,z')}{W_x(k,z;l,z')}
=\frac{G_{x'p}}{G_{xp}}
\left(1+O\!\left(\frac{|x-x'|}{m}\right)\right).
\tag{40}
\]

The factor \(G_{x'p}/G_{xp}\) is common to every chain index. Summing (40) gives the same factor in \(c_{x'}/c_x\), so it cancels when the chain weights are normalized by their own masses. Hence

\[
\|\Pi_x^{(1)}-\Pi_{x'}^{(1)}\|_{\rm TV}
+\|\Pi_x^{(2)}-\Pi_{x'}^{(2)}\|_{\rm TV}
\le C\frac{|x-x'|}{m}.
\tag{41}
\]

These are comparisons of mixtures with identical constituent current laws. A separate estimate of the far-source ratio is unnecessary.

Finally, (3) implies

\[
B_x\le \frac{C}{g_*(M)}
\tag{42}
\]

uniformly in \(p\), and the same holds for \(x'\). Apply (37) at both roots, use (31)–(34), (41)–(42), and take the supremum over exterior \(F\). This gives (6).

## 7. Passage from finite graphs to the critical free state

All switches, component factorizations, and identities (8)–(27), (34), and (36) are finite-graph statements. They do not assert an infinite-strand bijection.

For fixed \(x,x',p,m,M,N\), fix the sets (3) using the critical infinite-volume correlations and exhaust \(\mathbb Z^3\) by finite free boxes. In each box use its own correlations in the normalizers (4), (21), and (24), keeping the chosen marker sets unchanged. Their positive denominators and all chain coefficients converge.

The needed moment bounds survive as upper limits without assuming convergence of any global two-current connectivity event. For the diagonal, first bound each finite two-hit probability by ADC's finite-graph (A.11), then take the limit of the finite collection of spin coefficients and perform the calculation for (31). For the ordered off-diagonal terms, use the exact finite identity (18) at \(F=1\), the finite bound (9), and then take the limits of those coefficients. Equations (29) and (33) give the required upper limit of the second moment. The first moment is exactly one in every finite box. This proves the upper-limit versions of (31)–(34) needed in (37).

Now take \(F\) to depend on finitely many exterior edges. Its expectation under each fixed-source single-current law converges. The tails in (17) are fixed-window cylinder events, so they also converge, uniformly over the finite set of pairs in \(\Lambda_M\). Consequently the finite version of (37) passes to the critical free state. The mixtures have finitely many marker indices. Comparing their limiting weights gives (41), and the bound is independent of which exterior cylinder function was chosen.

The finite-coordinate exterior sigma-algebras increase to the full exterior sigma-algebra. Approximating a bounded exterior observable by its conditional expectations under the sum of the two measures extends the uniform bound to all \(0\le F\le1\). Thus (6) is a total-variation statement for the full exterior current counts.

For (7), use [Panis Proposition 2.5](https://arxiv.org/html/2406.15243v1#S2.SS2): a single \(ab\)-current support is dominated by critical FK conditioned on \(a\leftrightarrow b\). Therefore

\[
\mu_{ab}(C_a\not\subset\Lambda_N)
\le
\phi_{\beta_c}(a\leftrightarrow\Lambda_N^c\mid a\leftrightarrow b)
\le \frac{\pi_{\rm FK}(M,N)}{G_{ab}}.
\tag{43}
\]

This uses domination, not equality of current and FK crossing probabilities. Absence of an infinite critical FK cluster, Panis Theorem 5.1, gives (7) and its fixed-\(M\) limit. No finiteness statement for arbitrary three-current unions is used anywhere.

## 8. What improves, and what remains quantitative

For each fixed \(\gamma>2\), Panis Theorem 5.3 supplies \(c_\gamma\log(M/m)\) regular scales when, for example, \(M/2\ge m^\gamma\). Retaining a fixed multiplicative separation loses only a constant factor. Consequently (6) yields the explicit intermediate-scale form

\[
\left\|\mu_{xp}|_{\mathcal E_N}-\mu_{x'p}|_{\mathcal E_N}\right\|_{\rm TV}
\le C_\gamma\left[
\frac{|x-x'|}{m}
+\frac1{\log(M/m)}
+\frac{\rho_M(N)}{g_*(M)}
\right].
\tag{44}
\]

The improvement established here is the inverse scale count in the annular contribution. It comes from the exact quadratic identity (36), the positive and summable retained-colour gain, and normalization of the ordered-chain mixture. The normalizations in (39)–(40) are necessary for the common far-source factor to cancel.

The observation radius \(N\) must still be chosen after controlling the outer term for the chosen \(M\). The present proof only gives its domination by \(\pi_{\rm FK}(M,N)/g_*(M)^2\), with no asserted decay rate as \(M\) and \(N\) grow together. Moreover, the number of available dyadic scales is at most logarithmic in the outer radius. Even a separately controlled outer term would not turn the displayed \(1/L\) contribution into the mesh-size first-order estimate. Equation (44) can refine the two-source input in the existing odd-source mixture theorem, but does not by itself establish that further conclusion.

### Reading and attribution record

The author read Panis v1 §5 in full, including the regular-scale definition, admissible sets, concentration lemma, switching event, outer crossing argument, and source-weight comparisons; Proposition 2.5 was separately checked. ADC v4 Proposition 6.6, its complete same-scale and ordered-scale proof, and Appendix A.1–A.2 were read directly. The use of P1–P4 follows Panis's numbering: P3 is the susceptibility growth condition and P4 is the factor-two decrease at sufficiently separated radii. This avoids importing the different numbering or informal scale indexing in an intermediate ADC display.

The unconditional upper gain in (13), the finite two-hit upper bound, regular scales, and the variance estimate are established source results. The substantive addition in this note is their retained-colour use in the finite identity (18), followed by the normalized quadratic exterior comparison. No claim of global bibliographic novelty is made.
