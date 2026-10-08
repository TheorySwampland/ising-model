# Logarithmic endpoint cost for periodic shape changes

Research date: 2026-10-08. The general normalized signed energy comparison gives a quantitative interaction estimate before separate positive patch costs are summed. For a finite bond pattern repeated along any nonzero lattice translation, its length-\(N\) insertion has a well-defined pressure and differs from \(N\) times that pressure by at most \(O(\log N)\). This includes full-strength sign flips and generic rational directions.

For the actual one-step translation of a straight twist segment, the already proved pressure is zero. The result therefore gives the new unconditional bound

\[
\boxed{\quad
0\le-\log H_N
\le8\beta_c^2K_{\rm IR}^2
\left(\sum_{r=1}^N\frac1r+1\right),
\qquad N\ge1.
\quad}
\tag{1}
\]

In particular,

\[
H_N\ge
e^{-16\beta_c^2K_{\rm IR}^2}
N^{-8\beta_c^2K_{\rm IR}^2}.
\tag{2}
\]

These are actual bare finite-displacement ratios. They do not assume an infinitesimal source or prove a positive limiting overlap.

## Periodic packet and comparison kernel

Let \(v\in\mathbb Z^3\setminus\{0\}\), and let \(\kappa\) be a deterministic zero-field coupling field satisfying

\[
|\kappa_e|\le\beta_c,\qquad
\kappa_{e+v}=\kappa_e.
\]

Its canonical state is periodic under translation by \(v\), by the established signed uniqueness theorem. Let \(E_0\) be a finite set of nearest-neighbor edges containing at most one representative of each translation orbit \(e+\mathbb Zv\). Thus the sets \(E_i=E_0+iv\) are pairwise disjoint as edge sets.

Choose real increments \(\delta_e\), \(e\in E_0\), such that

\[
|\kappa_e+\delta_e|\le\beta_c.
\tag{3}
\]

Translate these increments to each packet. For a finite \(I\subset\mathbb Z\), define

\[
\Phi(I)=
\log\mu_\kappa
\exp\left[
\sum_{i\in I}\sum_{e=xy\in E_0}
\delta_e\,\sigma_{x+iv}\sigma_{y+iv}
\right],
\qquad
\Phi_N=\Phi(\{1,\ldots,N\}),
\quad\Phi_0=0.
\tag{4}
\]

The case \(\delta_e=-2\kappa_e\) is a literal sign flip. Put \(B_0=\sum_{e\in E_0}|\delta_e|\). The bounded local insertion gives

\[
|\Phi(I)|\le B_0|I|.
\tag{5}
\]

For \(r\in\mathbb Z\), define the nonnegative kernel

\[
\begin{aligned}
A(r)=\sum_{\substack{e=xy\in E_0\\ f=uw\in E_0}}
|\delta_e\delta_f|
\Big[
&G_c(u+rv-x)G_c(w+rv-y)\\
&+G_c(w+rv-x)G_c(u+rv-y)
\Big].
\end{aligned}
\tag{6}
\]

It is even in \(r\), by exchanging \(e,f\), translation invariance, and \(G_c(x)=G_c(-x)\). It uses the full positive critical propagator.

For this fixed finite packet,

\[
A(r)\le\frac{\mathcal B}{(1+|r|)^2}
\tag{7}
\]

with a finite explicit constant. For example, if \(D_0\) is the \(\ell^\infty\) diameter of the endpoint set of \(E_0\) and \(a_v=\|v\|_\infty\), one may take

\[
\mathcal B=
2B_0^2
\left[1+\frac{D_0+K_{\rm IR}}{a_v}\right]^2.
\tag{8}
\]

Indeed endpoint distances are at least \(|r|a_v-D_0\). Combining \(G_c\le1\) with the infrared estimate shows that each propagator in (6) is at most \([1+(D_0+K_{\rm IR})/a_v]/(1+|r|)\). In particular \(\sum_{r\ge1}A(r)<\infty\).

## Joint finite changes and separated intervals

For disjoint finite index sets \(I,J\), use the two-parameter coupling field

\[
\kappa(s,t)=\kappa+s\delta_I+t\delta_J,
\qquad 0\le s,t\le1.
\tag{9}
\]

The packet edge sets are disjoint, so every coupling in (9) stays in \([-\beta_c,\beta_c]\) by (3). Its four endpoints are the four intended physical coupling fields. The normalized [signed energy product theorem](signed-energy-product.md) and the exact mixed-derivative identity give

\[
\boxed{\quad
|\Phi(I\cup J)-\Phi(I)-\Phi(J)|
\le\sum_{i\in I}\sum_{j\in J}A(j-i).
\quad}
\tag{10}
\]

Prove this first in finite free boxes by integrating the covariance over \([0,1]^2\). Then pass the fixed finite changes to the canonical state. Local convergence and bounded convergence suffice. There is no partition-ratio denominator loss. This step does not require periodicity of the background; periodicity is used subsequently to identify translates of \(\Phi_N\).

For intervals of lengths \(N,M\) with \(g\ge0\) unused packet positions between them, (7) gives the explicit estimate

\[
\boxed{\quad
|\Phi(I\cup J)-\Phi(I)-\Phi(J)|
\le\mathcal B
\log\left[
1+\frac{NM}{(g+1)(g+N+M+1)}
\right].
\quad}
\tag{11}
\]

To check the indexing, write the separation as \(r=g+i+j-1\), \(1\le i\le N\), \(1\le j\le M\). Convexity of \(s\mapsto s^{-2}\) gives

\[
\frac1{(g+i+j)^2}
\le
\int_{i-1/2}^{i+1/2}
\int_{j-1/2}^{j+1/2}
\frac{dx\,dy}{(g+x+y)^2}.
\]

Summing and integrating gives the logarithm in (11). For adjacent intervals \(g=0\), its growth is at most \(\mathcal B\log(1+\min\{N,M\})\). For a gap much larger than both blocks, it is at most \(\mathcal B NM/(g+1)^2\).

## Pressure and its finite-size error

Keep the exact kernel and define

\[
Q_N=\sum_{r=1}^\infty\min\{N,r\}A(r).
\tag{12}
\]

Then

\[
\boxed{\quad
p=\lim_{N\to\infty}\frac{\Phi_N}{N}
\ \hbox{exists},\qquad
|\Phi_N-Np|\le Q_N
\le\mathcal B\log(N+1).
\quad}
\tag{13}
\]

The last inequality follows by sending the longer block length to infinity in the kernel sum used for (11). The existence and exact error bound require only summability of \(A\), not its particular inverse-square upper bound.

**Proof.** For adjacent intervals of lengths \(M,N\), the number of pairs at separation \(r\) is at most \(\min\{M,N,r\}\). Equation (10) and periodicity yield

\[
|\Phi_{M+N}-\Phi_M-\Phi_N|
\le Q_{\min\{M,N\}}.
\tag{14}
\]

Append length-\(N\) blocks successively. For every \(k\ge1\),

\[
|\Phi_{kN}-k\Phi_N|\le(k-1)Q_N.
\tag{15}
\]

For a remaining block of length \(r<N\), use (14) and \(|\Phi_r|\le rB_0\) from (5). For fixed \(N\), these remainder terms vanish after division by a length tending to infinity. It follows that

\[
\frac{\Phi_N-Q_N}{N}
\le\liminf_{L\to\infty}\frac{\Phi_L}{L}
\le\limsup_{L\to\infty}\frac{\Phi_L}{L}
\le\frac{\Phi_N+Q_N}{N}.
\tag{16}
\]

Since \(A\) is summable,

\[
\frac{Q_N}{N}
=\sum_{r\ge1}\min\{1,r/N\}A(r)\longrightarrow0
\]

by dominated convergence. Letting \(N\to\infty\) in (16) proves existence of \(p\). Keeping \(N\) fixed in the same inequality proves the exact error bound in (13). \(\square\)

If the packet increment is multiplied by \(t\in[0,1]\), the comparison kernel is multiplied by \(t^2\). Thus the finite-size estimate is uniform along this admissible softening:

\[
|\Phi_N(t)-Np(t)|\le t^2Q_N.
\tag{17}
\]

This is a finite-block estimate. Regularity of \(p(t)\) is treated separately in [softened-pressure-regularity.md](softened-pressure-regularity.md); no such regularity is needed in the proof above.

The [dilute kink normalization](dilute-kink-normalization.md) uses this packet error together with an exact two-block transfer comparison. It gives a sine-product dilution bound, a logarithmic periodic upper cost, and canonical pressure and finite-insertion limits after the actual isolated-excursion self-costs are subtracted.

## Actual straight-line displacement

Use the geometry and normalization of [line-shift.md](line-shift.md):

\[
e(k)=\{(1,0,k),(1,1,k)\},\qquad
Q(k)=e^{2\beta\sigma_{(1,0,k)}\sigma_{(1,1,k)}},
\qquad
H_N=\mu_\eta\prod_{k=1}^NQ(k).
\]

The original coupling on these bonds is \(-\beta\); the increment \(2\beta\) restores it to \(+\beta\). This moves the corresponding finite segment of the straight twist by one lattice spacing and creates two endpoint bends. It is an actual finite shape change.

The earlier line-shift theorem proves \(0<H_N\le1\) and

\[
\lim_{N\to\infty}N^{-1}\log H_N=0.
\tag{18}
\]

For this one-bond packet, (6) becomes

\[
A(r)=4\beta^2
\left[G_c(0,0,r)^2+G_c(0,1,r)^2\right]
\le\frac{b}{r^2},
\qquad
b=8\beta^2K_{\rm IR}^2.
\tag{19}
\]

Apply (13) with the zero pressure (18):

\[
0\le-\log H_N
\le Q_N
\le b\left[
\sum_{r=1}^N\frac1r
+N\sum_{r>N}\frac1{r^2}
\right]
\le b\left[\sum_{r=1}^N\frac1r+1\right].
\tag{20}
\]

This proves (1) and (2) without using the newer pressure differentiability theorem.

There is a direct independent check using the exact endpoint geometry. In the background whose sites \(1,\ldots,N\) are already shifted, flip \(e(0)\) and \(e(N+1)\) to extend the two endpoints. Their mixed logarithmic response is

\[
\mathcal E_N=
\log\frac{H_{N+2}H_N}{H_{N+1}^2}.
\]

The same admissible two-parameter interpolation gives

\[
0<\mathcal E_N
\le4\beta^2
\left[G_c(0,0,N+1)^2+G_c(0,1,N+1)^2\right]
\le\frac{b}{(N+1)^2}.
\tag{21}
\]

Its positivity, and the limit \(r_N:=H_{N+1}/H_N\to1\), were already established in the line-shift theorem. Hence

\[
-\log r_N
=\sum_{k=N}^\infty\mathcal E_k
\le\frac bN,\qquad N\ge1,
\tag{22}
\]

and summing these tails, including \(N=0\) through the convergent exact series, reproduces (20). Thus the two full-strength endpoint extensions have an inverse-square interaction bound and an inverse-distance cumulative tail.

The polynomial lower bound does not imply an atom at \(1\) in the segment-shift spectral measure, a nonzero limiting \(H_N\), or an asymptotic power law. The measure here remains distinct from the vector spectral measure.

## Generic rational ribbons of fixed width

The packet theorem also applies to closed loops built by repeating an arbitrary finite ribbon cell, including generic directions.

Let \(B\) be a finite dual plaquette chain and \(v\ne0\). Define the repeated sheet

\[
B_N=\bigoplus_{j=0}^{N-1}(B+jv).
\tag{23}
\]

A finite translation-orbit normal form writes

\[
B=D\oplus C\oplus(C+v),
\tag{24}
\]

where \(D\) contains at most one plaquette from every \(v\)-translation orbit, and \(C\) is finite. To prove this, choose one representative in each of the finitely many relevant orbits and encode its coefficients by a finite Laurent polynomial \(b(z)\) over \(\mathbb F_2\). Then \(b(z)+b(1)\) is divisible by \(1+z\). Its quotient supplies \(C\), and the parity \(b(1)\) supplies \(D\).

Summing (24) telescopically gives

\[
B_N=D_N\oplus C\oplus(C+Nv),
\qquad
D_N=\bigoplus_{j=0}^{N-1}(D+jv).
\tag{25}
\]

The finite endpoint correction has at most \(2|C|\) plaquettes. Disorder composition and the elementary flip bound therefore imply

\[
|F(\partial B_N)-F(\partial D_N)|
\le4\beta_c|C|.
\tag{26}
\]

The primal edges crossing \(D\) form a packet with disjoint translates. In the unfrustrated critical background its full-flip pressure is nonpositive. Put \(\tau_B=-p\ge0\). Equations (13) and (26) give the actual ribbon asymptotic

\[
\boxed{\quad
|F(\partial B_N)-N\tau_B|
\le Q_N+4\beta_c|C|
=O_B(\log(N+1)).
\quad}
\tag{27}
\]

All quantities refer to the original nearest-neighbor cubic model. A different finite sheet for the same ribbon-cell boundary gives the same repeated-loop free energy by gauge invariance.

For the packet itself, disorder composition also makes its cost subadditive in \(N\). Hence \(\tau_B=\inf_N F(\partial D_N)/N\), and the finite-size remainder is nonnegative:

\[
0\le F(\partial D_N)-N\tau_B\le Q_N.
\tag{27a}
\]

The bounded endpoint correction in (26) is the only qualification needed when returning to \(B_N\).

For an explicit generic example, let \(W=XY^2Z^3\), \(v=(1,2,3)\), and fix an integer width \(M\ge1\). A vertical curtain of \(3M\) plaquettes spans the cell commutator \([W,Z^M]\). It consists of the rectangles obtained by extending the one \(X\)-step and two \(Y\)-steps of \(W\) through height \(M\); its \(Z\)-steps require no plaquettes. Distinct translates by \(v\) have disjoint plaquette sets. Their sum has boundary

\[
\gamma_{N,M}=[W^N,Z^M].
\]

Thus there is a genuine generic-direction strip tension \(\tau_M\ge0\) such that

\[
F(\gamma_{N,M})=N\tau_M+O_M(\log(N+1)).
\tag{28}
\]

For this disjoint-packet example the sharper form is \(0\le F(\gamma_{N,M})-N\tau_M\le Q_{N,M}\), with \(Q_{N,M}\) defined by its actual \(3M\)-bond kernel.

The earlier global bounds also locate its width dependence:

\[
\frac{\kappa(\beta_c)}2\le\tau_M
\le C\log^2(2+M),
\qquad
\kappa(\beta)=
\log\frac{1+\tanh^4\beta}{1-\tanh^4\beta}.
\tag{29}
\]

For the lower bound, each of the \(N\) half-integer \(x\)-slices contains two distinct edges of \(\gamma_{N,M}\), so its supported length is at least \(2N\); apply the [cycle-toggle bound](graphical-estimate.md) and divide by \(N\). For the upper bound, subadditivity gives \(\tau_M\le F(\gamma_{M,M})/M\), and the [general nonplanar bound](nonplanar-loop-bound.md) applies to a loop of length at most \(14M\). These width bounds use previously established estimates. The new information here is the logarithmic finite-length remainder in (28).

The constants depend on the fixed ribbon cell and width. Equation (28) does not permit setting \(M=N\) while retaining a uniform logarithmic remainder, and does not remove the extra logarithm from the general square-sized oblique-loop upper bound. It supplies controlled subextensive endpoint cost in a geometry where summing positive patch bounds would discard the interaction information used in (10).

## Review

The subsequent [growing-ribbon theorem](growing-ribbon-response.md) controls a width change without substituting a growing width into the fixed-width remainder above. It proves \(|\Delta_M^2F_{N,M}|\le C\min\{N/(M+1),N^2/(M+1)^2\}\), \(|\Delta_MF_{N,M}|=O(\sqrt N\log N)\) at bounded aspect ratio, and \(|\Delta\tau_M|=O(\log M/\sqrt M)\to0\). The absolute loop bound and \(O(\log^2M)\) tension upper bound remain unchanged.

The further [rational-line continuation](../msg/ribbon-mixed-response.md) proves zero translation pressure and two-sided polynomial finite-deformation ratios for arbitrary rational periodic lines. It also identifies a convergent microscopic word counterterm from the two isolated boundary pressures, with error \(O(m_c(cM-O(1))+M^{-1})\). The axial inequality \(H_N\le1\) and its spectral representation are not inferred in those generic directions.

The research lead read the complete note and independently reconstructed the explicit kernel constant, gapped interval integral, exact \(Q_N\) error, pressure limit, direct endpoint argument, orbit normal form, endpoint correction, and the generic \(3M\)-plaquette curtain. A separate pressure investigator checked the approximate-additivity limit, the bounded-source remainder needed in (16), and the gapped integral. The review record is [oblique-interaction-response.md](../msg/oblique-interaction-response.md). The analytic input is the already independently audited general signed energy comparison.
