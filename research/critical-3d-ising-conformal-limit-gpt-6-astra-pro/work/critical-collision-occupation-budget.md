# Actual collision occupation exceeds the ordinary bubble

Research date: 2026-10-08 (Asia/Shanghai). Unit: Ising 3.3.1.

For every fixed nonzero nonnegative compact smooth source, the
collision component in the original two-current experiment has
conditional occupation of order at least \(\chi_R\) in a suitably
chosen source-scale cube. Its ordinary two-point bubble is at most
\(C\sqrt{\chi_R}\). This disproves a uniform bubble upper bound for
this particular conditional union-component occupation in the actual
critical model, with the free outer limit taken first.

It also gives a method ceiling: the localized product seed, even
divided by its exact conditional occupation, yields a standardized
fourth-deficit certificate at most \(C\chi_R/R^3\le C/R\).
This does not upper-bound the true fourth deficit, the ordinary-fold
connector certificate, a current intersection count, or a pivotal count.
The sharper shifted-fourth-deficit localization is essential to the
occupation lower bound.

## 1. Original model, sources and finite experiments

Work in the critical free zero-field nearest-neighbor Ising model
on \(\mathbb Z^3\). Fix \(f\in C_c^\infty(\mathbb R^3)\),
\(f\ge0\), \(f\not\equiv0\), and let \(f_R(x)=f(x/R)\)
at real scale \(R\). In the prescribed infinite state write

\[
 G(x)=E\sigma_0\sigma_x,\quad
 M_R=\sum_xf_R(x)\sigma_x,\quad
 V_R=EM_R^2,\quad D_R=-\kappa_4(M_R).
 \tag{OC1}
\]

Keep this original variance throughout. For all sufficiently large
\(R\), \(V_R>0\), \(D_R>0\). In fact the nonnegative four-point
kernel and its diagonal value \(K_4(x,x,x,x)=2\) give
\(D_R\ge2\sum_x f_R(x)^4>0\). No positive lower bound on
\(D_R/V_R^2\) is assumed.

At each fixed \(R\), take genuine symmetric free boxes
\(\Lambda_n=\{-n,\ldots,n+1\}^3\) containing the full source
support and the finite hub window specified below. Write
\(G_n,V_{n,R},D_{n,R}\) for their corresponding spin quantities.
Let \(Q_{n,R}\) first choose the four ordered source labels with mass

\[
 Q_{n,R}(a,b,c,d)
 =\frac{f_R(a)f_R(b)f_R(c)f_R(d)G_n(a,b)G_n(c,d)}
 {V_{n,R}^2},
 \tag{OC2}
\]

and then choose two independent currents with sources
\(a\mathbin\triangle b\) and \(c\mathbin\triangle d\).
This is an actual source-weighted two-current experiment.
The source labels are independently summed; their joint sampling
mass is not a product of four independently normalized site laws.
Repeated labels remain physical marks even when they cancel from
the source sets.

Let \(E_4\) be the event that all four marked physical locations
belong to one component of the union of the two currents. For a
finite hub set \(\Omega_R\), put

\[
 N_{\Omega_R}
 =\sum_{z\in\Omega_R}
       \mathbf1_{\{z\leftrightarrow a\ {\rm in}\ n_1+n_2\}},
 \qquad
 C_{n,R}=E_{Q_{n,R}}[N_{\Omega_R}\mid E_4].
 \tag{OC3}
\]

This counts vertices in the entire union component, including
its source arms. It does not count only intersections of the
two individual source components or only pivotal vertices.

## 2. Exact occupation identity and the sharper peer seed

Define the original finite spin responses

\[
 F_{n,R}(z)=E_n[M_R\sigma_z],\qquad
 L_{n,R}(z)=-\kappa_{4,n}(M_R,M_R,M_R,\sigma_z)\ge0.
 \tag{OC4}
\]

Let \(\mathcal T_{n,R,z}\) be the four independently summed
source mass of the event that \(a,b,c,d,z\) are all connected:

\[
 \mathcal T_{n,R,z}
 =\sum_{a,b,c,d} f_R(a)f_R(b)f_R(c)f_R(d)
   G_n(a,b)G_n(c,d)
   P_n^{ab,cd}(a,b,c,d,z\ {\rm connected}).
 \tag{OC5}
\]

The arbitrary-label finite localization theorem of the defect
unit, at commit 1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a,
gives

\[
 \boxed{\quad
 \mathcal T_{n,R,z}
 \ge \tfrac12 F_{n,R}(z)L_{n,R}(z)
 \ge F_{n,R}(z)^4 .\quad}
 \tag{OC6}
\]

The stronger middle expression retains the fourth kernel.
It must not be replaced by the product lower bound when deriving
the occupation lower bound below.

The usual four-point switching identity, including repeated
marks, gives
\(D_{n,R}=2V_{n,R}^2Q_{n,R}(E_4)\).
From OC2–OC5, exactly

\[
 \boxed{\quad
 D_{n,R}C_{n,R}
   =2\sum_{z\in\Omega_R}\mathcal T_{n,R,z}
   \ge\sum_{z\in\Omega_R}F_{n,R}(z)L_{n,R}(z)
   \ge2S_{n,R},\quad}
 \tag{OC7}
\]

where \(S_{n,R}=\sum_{z\in\Omega_R}F_{n,R}(z)^4\).
This displays every probability normalizer and factor two.
In the chosen nonempty positive-core window, \(S_{n,R}>0\),
so \(C_{n,R}>0\) in all containing boxes.

## 3. A positive-core window and fixed-source comparisons

Choose \(z_0\in\mathbb R^3\), \(r>0\), \(m>0\) such that

\[
 f(x)\ge m\quad\hbox{on }z_0+[-4r,4r]^3.
\]

Such a cube exists by continuity and strict positivity somewhere.
Fix

\[
 \Omega_R=(Rz_0+[-rR,rR]^3)\cap\mathbb Z^3,
 \qquad
 \chi_s=\sum_{\|x\|_\infty\le s}G(x).
 \tag{OC8}
\]

Pick one nonzero smooth \(h\), supported strictly inside
\(z_0+(-r,r)^3\), with \(0\le h\le\min(f,1)\).
These choices depend on the fixed profile, never on the
outer volume or a sampled source/current.

The already proved all-scale cube comparison MS6–MS8 gives
\(\chi_{cR}\asymp_c\chi_R\) for every fixed \(c>0\), and
\(V_R\asymp_f R^3\chi_R\), on every sufficiently large real
scale. In the infinite original state, for \(z\in\Omega_R\),
the \(rR\)-ball around \(z\) remains in the positive cube, so

\[
 F_R(z)=E[M_R\sigma_z]\ge m\chi_{rR}\ge c_f\chi_R.
\]

The fixed support of \(f\) is contained in an \(O(R)\)-ball
around each such \(z\), giving the matching upper estimate.
Thus

\[
 c_f\chi_R\le F_R(z)\le C_f\chi_R\quad(z\in\Omega_R),
 \qquad
 V_R\asymp_f R^3\chi_R,\quad |\Omega_R|\le C_fR^3.
 \tag{OC9}
\]

Translation invariance and the susceptibility comparison are
used only after the free-box limit. No such lower potential
estimate is asserted uniformly near a finite free boundary.

We also need the previously proved scalar comparison of
positive source fourth deficits, retaining their common
original Ising law. Let \(g(x)=e^{-|x|^2/2}\). Since
\(f\le A_fg\) for some fixed finite \(A_f\), pointwise
\(K_4\ge0\) gives \(D(f_R)\le A_f^4D(g_R)\).
The existing PC2 unnormalized fourth-root comparison for
the fixed nonzero \(h\) gives
\(D(g_R)\le L_h^4D(h_R)\) on a common real tail.
Consequently

\[
 D(h_R)\ge c_{f,h}D(f_R).
 \tag{OC10}
\]

This is a comparison of scalar spin cumulants only. It does
not replace the source law OC2 by a Gaussian-source law or
an \(h\)-source current experiment.

## 4. Actual conditional occupation is at least susceptibility

Fix \(R\). All source and hub sums are finite. Convergence of
local spin moments gives
\(D_{n,R}\to D_R>0\), \(F_{n,R}(z)\to F_R(z)\),
and \(L_{n,R}(z)\to L_R(z)\) for every \(z\in\Omega_R\).
Hence OC7 implies

\[
 \liminf_{n\to\infty}C_{n,R}
 \ge
 \frac{\sum_{z\in\Omega_R}F_R(z)L_R(z)}{D_R}.
 \tag{OC11}
\]

No nonlocal current event is identified with an infinite-volume
event in this passage. The right side involves only spin moments.

By OC9, \(h_R\le1\), and its support in \(\Omega_R\),

\[
 \begin{split}
 \sum_{z\in\Omega_R}F_R(z)L_R(z)
 &\ge c_f\chi_R\sum_z h_R(z)L_R(z)\\
 &=c_f\chi_R\,K_4(f_R,f_R,f_R,h_R)\\
 &\ge c_f\chi_R\,D(h_R)
 \ge c'_f\chi_R D_R .
 \end{split}
\]

The third step uses \(f_R\ge h_R\) in three of the four
nonnegative source sums; OC10 gives the last step.
Therefore

\[
 \boxed{\quad
 \liminf_{n\to\infty}C_{n,R}\ge c_f\chi_R
 \quad\hbox{for every sufficiently large real }R.\quad}
 \tag{OC12}
\]

Neither a Binder lower bound nor a pure-power susceptibility
estimate has been used.

## 5. The ordinary bubble is smaller in the actual critical model

For every fixed \(A>0\), define the ordinary two-point bubble

\[
 \mathcal B_{AR}=\sum_{\|x\|_\infty\le AR}G(x)^2.
\]

The actual critical infrared bound
\(G(x)\le K/(1+\|x\|_\infty)\), with \(G(0)=1\),
implies \(\mathcal B_M\le C(1+M)\).
For any \(M\ge1\), split the bubble inside and outside \(M\).
Outside, \(G(x)^2\le (C/M)G(x)\). The fixed-dilation
susceptibility comparison then yields

\[
 \mathcal B_{AR}
 \le C(1+M)+\frac{C}{M}\chi_{AR}
 \le C_A\left(M+\frac{\chi_R}{M}\right).
 \tag{OC13}
\]

Take \(M=\max\{1,\lfloor\sqrt{\chi_R}\rfloor\}\).
There is no need for \(M\le AR\); if the splitting ball
is larger, the exterior term is empty and the same upper
bound still holds. Since \(\chi_R\ge1\),

\[
 \boxed{\quad
 \mathcal B_{AR}\le C_A\sqrt{\chi_R},\qquad
 \liminf_{n\to\infty}\frac{C_{n,R}}{\mathcal B_{AR}}
 \ge c_{f,A}\sqrt{\chi_R}\longrightarrow\infty.
 \quad}
 \tag{OC14}
\]

The final limit uses the established critical susceptibility
divergence, as retained in MS. In particular there is no
fixed constant upper bound for this conditional union
occupation by the ordinary bubble, compatible with the
stated outer-limit order. This is a conclusion about the
actual critical cubic model and the original fixed smooth
self-source experiment, not a decorated-graph calibration.

The hub window is chosen in a positive core of one fixed
profile. The theorem does not assert the same statement
for four distinct fixed disjoint source profiles, or for
a different conditioned current statistic.

## 6. A ceiling even with the exact occupation divisor

By OC7, \(2S_{n,R}/C_{n,R}\) is a valid lower certificate
for \(D_{n,R}\). At fixed \(R\), \(S_{n,R}\to S_R\).
OC9 gives \(S_R\le C_fR^3\chi_R^4\). Combining this with
OC12 and \(V_R^2\ge c_fR^6\chi_R^2\) proves

\[
 \boxed{\quad
 0\le
 \limsup_{n\to\infty}
 \frac{2S_{n,R}}{C_{n,R}V_R^2}
 \le C_f\frac{\chi_R}{R^3}
 \le\frac{C_f}{R}\longrightarrow0.
 \quad}
 \tag{OC15}
\]

The last step is the actual three-dimensional infrared
bound \(\chi_R\le CR^2\). Replacing \(V_R\) by \(V_{n,R}\)
inside the finite certificate gives the same outer limsup,
by fixed-\(R\) moment convergence and its eventual positive
lower bound.

Any valid occupation upper estimate \(U_{n,R}\ge C_{n,R}\)
would yield the weaker product-seed certificate
\(2S_{n,R}/(U_{n,R}V_R^2)\). Thus improving the occupation
upper estimate alone cannot turn this particular product
seed into a nonvanishing standardized certificate.
The actual localized occupation mass can be strictly
larger than the product seed; OC15 gives no upper bound
on that mass or on the true \(D_R/V_R^2\).

All conclusions are invariant under a common deterministic
positive scalar multiplying \(f_R\): the source experiment
OC2 and occupation do not change, and the displayed
standardized certificate is unchanged. This observation
does not determine the original problem's pure power
or normalization constant.

## 7. Sources, review scope and remaining research

The new proof combines these specifically retained inputs:

- The defect unit's complete current-localization.md at
  1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a, Git blob
  6474e76899df1989d1ba200a30d3453a69f452e6. Its arbitrary-label
  sharper bound, independent source smearing and occupation
  normalization were read and reconstructed directly.
  The separate current-localization-proof-review.md was read;
  its detailed review covers distinct marks, while the canonical
  repeated-mark argument is separately checked here.
- For the needed source-monotonicity step, the original
  Duminil-Copin–Lis–Qian paper, Section 3.2, Lemma 3.3,
  printed page 17, was reopened directly at
  https://www.ihes.fr/~duminil/publi/2021XORII.pdf .
  It requires the added first-source set to lie in the target
  set. The canonical proof uses \(A=az\subseteq\{a,z\}\),
  exactly within that scope. Its same-graph proof uses
  cluster factorization and GKS. No unrestricted double-current
  association is imported.
- Own ordinary-fold-mesoscopic-source-separation.md,
  Git blob 7561d5417e1bf8fe1140139ada40ab6290694c3d,
  supplies MS6–MS8 and the retained actual infrared and
  susceptibility inputs. Own positive-source-clock-and-defect-adoption.md,
  Git blob 3571a9631fc76917a80bf74ad92fb48e89237c91,
  supplies PC2. Both are available at the preceding own
  publication 2031bf161d8620f4025ae10eba535b5b85d5a195.
  Their historical primary audits are not recertified wholesale.

For repeated marks, source sets are interpreted modulo two
while connection events keep all physical marks. The peer's
parity count uses occurrences in both ensembles, and its
rooted GHS step handles pinned or coincident entries explicitly.
These details are necessary for OC6 with four identical
source profiles. The finite spin/current normalizers in
OC2 and OC7 remain unchanged.

The new conclusions are the positive-core conditional
occupation lower bound, its divergence relative to the
ordinary bubble, and the exact-divisor product-seed ceiling.
They do not close the original non-Gaussian conformal-limit
problem. Stronger current partition estimates, intersection
or pivotal statistics, and the ordinary-fold conditional
connector route remain distinct possibilities requiring
their own valid comparison. No identity here upper-bounds
\(\Gamma_R\) or its conditional-resampling version.
Original O1–O5 remain open.
