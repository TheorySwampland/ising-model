# Source-preserving currents for the angular fusion response

**Unit:** Ising 3.3.10.  
**Batch:** 10, 2026-10-09.  
**Author:** /root/fusion_current.  
**Read baseline:** a5e4a5118f81f0ed28e674a1a84bed1549aa22c9.  
**Status:** CF1–CF30 and the full manuscript passed
[nonauthor review](review-current-fusion-response.md) by
/root/sct_center. The subsequent exterior-parity consequence of CF16
and the general-even-source clarification passed the separate
supplemental review. The author read the complete review and its
supplement in full. No mathematical correction was required;
all critical hypotheses below remain explicit.

## 0. What is new, and what remains open

This note keeps the actual raw tensor of
[WM9–WM10](ward-matching-response.md), including its vertex and
plaquette centers. Its connected two-leg response has an exact expression
under one common pair of current laws with sources
$(\varnothing,\{y,z\})$. A microscopic change of fusion direction does
not require rotating the external sources or changing the Gibbs state.
The expression has two terms: a signed occupation covariance and a
signed difference of joint two-edge deletion events. The latter can
occur only when both total edge counts equal one. Omitting the former
is not justified by this localization.

A separate, exact projection of the full tensor insertion onto
high-temperature edge parities is bounded. In the shear component it
is a difference of the two diagonal boundary-parity events in the
actual plaquette. Equal-coupling removal of those four plaquette bonds
is scalar for shear, whereas removal of four corresponding star bonds
in a diagonal contrast has a nontrivial two-dimensional mixing matrix.
These are finite local identities, not a construction of a common
macroscopic Ward coefficient.

Finally, under the same-mesh bump premise WM2, all contributions for
which an external leg equals an endpoint of its actual fused spin pair
have raw angular pairing $O(a^2+b_a^2a^{-1})$. For the requested pure
power this is $O(a^2)$. The remaining current estimate is stated in
Section 7. No critical exponent, bump bound, Ward identity or SCT shell
limit is assumed proved.

## 1. Finite graph convention and repeated labels

First work in a finite connected free-boundary NN box $\Lambda$
containing every edge and label in use. Every present bond has
coupling $\beta>0$. Let

\[
 w(n)=\prod_{e\in E_\Lambda}\frac{\beta^{n_e}}{n_e!},
 \qquad Z_A=\sum_{\partial n=A}w(n),\qquad
 \mathbb P^A(n)=\frac{w(n)\mathbf1_{\{\partial n=A\}}}{Z_A}.
 \tag{CF1}
\]

The source of a list of spin labels is its parity set; repeated
vertices are removed in pairs. The spin partition function is
$2^{|\Lambda|}Z_\varnothing$, and
$\langle\sigma_A\rangle=Z_A/Z_\varnothing$.
Write $\mathbb P^{A,B}=\mathbb P^A\otimes\mathbb P^B$.
Connectivity includes the length-zero path from a vertex to itself.

The classical finite switching identity used below can be proved by
fixing the total current $N=n+m$, labeling its edge copies, and
recoloring one deterministically selected path. Its weight is unchanged
because the binomial coloring multiplicities recover $w(n)w(m)$.
This changes both source sets by the endpoints of the path. The same
argument was written in full in [M11](moment-transfer.md).
It works with any function of $N$ that is unchanged by recoloring.

For four labels $r,s,y,z$, let $A$ be their parity set and let
$\mathcal H$ mean that all four labels lie in one component of the
total current. The familiar formula, with repeated labels included, is

\[
 u_4(r,s,y,z)
 =-\frac{2}{Z_\varnothing^2}
   \sum_{\partial n=A,\ \partial m=\varnothing}
          w(n)w(m)\mathbf1_{\mathcal H}.
 \tag{CF2}
\]

Here is a direct verification of the repeated-label point. Each of the
three products of two spin correlations can be switched to
$(A,\varnothing)$ with respectively the indicators
$\mathbf1_{r\leftrightarrow s}$,
$\mathbf1_{r\leftrightarrow y}$,
$\mathbf1_{r\leftrightarrow z}$. When the two selected labels coincide,
the indicator is one and the switching operation is the identity.
Every component of $N$ contains an even number of the four labels,
counted with multiplicity, because $\partial N=A$. The component of
$r$ therefore contains either two or four labels, counted with
multiplicity. The sum of these three indicators is respectively one
or three. Thus one minus that sum is $-2\mathbf1_{\mathcal H}$.
This proves CF2 without assuming distinct external labels.

Recolor a path between $y,z$ on $\mathcal H$, with the identity operation
when $y=z$. This gives the equally useful form

\[
 -\tfrac12u_4(r,s,y,z)
 =\frac{1}{Z_\varnothing^2}
   \sum_{\partial n=\{r,s\},\ \partial m=B}
             w(n)w(m)\mathbf1_{\mathcal H},
 \qquad B=\{y,z\}_{\mathrm{parity}},
 \tag{CF3}
\]

where below $r\ne s$. The first current connects $r,s$ and the second
connects $y,z$ when these are distinct. Consequently the event in CF3
can be written simply as $r\leftrightarrow y$ in $n+m$.
In particular, all permutations of the labels give

\[
 0\le -u_4(r,s,y,z)
       \le 2G_\Lambda(r,y)G_\Lambda(s,z).
 \tag{CF4}
\]

These standard switching statements are not claimed as new.
The current formula in [S1, §2.2, (2.11)] fixes their literature
provenance. All combinatorics needed here, including collisions, have
been supplied above.

## 2. Two-edge insertion with fixed external sources

Let $\gamma=(r,h,s)$ be an actual NN path of length two, with distinct
edges $e=\{r,h\}$ and $f=\{h,s\}$. In this section $(n,m)$ has the
**fixed** source law $\mathbb P^{\varnothing,B}$, with $B$ as in CF3.
Define

\[
 W_\gamma(n)=\frac{n_en_f}{\beta^2},\qquad
 H_\gamma(n,m)=
  \mathbf1_{\{r\leftrightarrow y\text{ in }n-\mathbf1_\gamma+m\}}
       \quad\hbox{when }n_e,n_f\ge1.
 \tag{CF5}
\]

Set $W_\gamma H_\gamma=0$ when either count is zero. Then

\[
 \boxed{\quad
 -\tfrac12u_4(r,s,y,z)
      =G_\Lambda(y,z)
             \mathbb E^{\varnothing,B}[W_\gamma H_\gamma].
 \quad}
 \tag{CF6}
\]

Indeed, the change of variable $n'=n-\mathbf1_\gamma$ is a bijection
from the currents in the support of $W_\gamma$ to currents with
source $\{r,s\}$, and
$w(n)n_en_f/\beta^2=w(n')$. Its normalizing factor is
$Z_\varnothing Z_B/Z_\varnothing^2=G_\Lambda(y,z)$.
No coupling is changed, and no external source is moved. A different
fusion pair is represented by a different marked local path under the
same base law.

### The occupation term and the exact joint cut

Choose an anchor $b$ at any of the three vertices of $\gamma$ and put
$H_b(N)=\mathbf1_{\{b\leftrightarrow y\text{ in }N\}}$, $N=n+m$.
On $W_\gamma>0$, the three path vertices are connected in $N$.
Define

\[
 D_\gamma(n,m)
  =\mathbf1_{\{n_e,n_f\ge1\}}
       \bigl(H_b(N)-H_\gamma(n,m)\bigr)\in\{0,1\}.
 \tag{CF7}
\]

The first current $n-\mathbf1_\gamma$ has source $\{r,s\}$, so it
connects $r$ to $s$ in the finite box. If either total count
$N_e$ or $N_f$ is at least two, at least one of the two path edges
remains after subtraction. That remaining edge connects the middle
vertex $h$ to the already connected endpoints in
$n-\mathbf1_\gamma+m$. Restoring either marked edge then joins
vertices which are already in the same component. It cannot change
any connectivity. We have proved

\[
 D_\gamma\ne0
 \ \Longrightarrow\
 N_e=N_f=1,\quad n_e=n_f=1,\quad m_e=m_f=0.
 \tag{CF8}
\]

Thus this is a **joint** two-edge cut, not an ordinary single-edge
pivotal event. On its support the factorial insertion equals
$1/\beta^2$. The exact formula becomes

\[
 \boxed{\quad
 -\tfrac12u_4(r,s,y,z)
  =\frac{G_\Lambda(y,z)}{\beta^2}
       \left\{
        \mathbb E^{\varnothing,B}[n_en_f H_b(N)]
                       -\mathbb P^{\varnothing,B}(D_\gamma=1)
       \right\}.
 \quad}
 \tag{CF9}
\]

The first term is generally present. Its angular difference is a
signed occupation response to the remote connection event. Localizing
the second term by CF8 does not estimate or delete the first one.

### Keeping the actual tensor centers

At the diagonal vertex $x$, use
$\gamma_i=(x-e_i,x,x+e_i)$ and the common anchor $x$. Put

\[
 A_i(x;y,z)=
  \mathbb E^{\varnothing,B}
      [n_{\{x-e_i,x\}}n_{\{x,x+e_i\}}H_x(N)]
      -\mathbb P^{\varnothing,B}(D_{\gamma_i}=1).
 \tag{CF10}
\]

At a plaquette with vertices $0=x$, $1=x+e_i$, $2=x+e_j$,
$3=x+e_i+e_j$, name its four edges

\[
 a=\{0,1\},\quad b=\{0,2\},\quad
 c=\{1,3\},\quad d=\{2,3\}.
 \tag{CF11}
\]

Use the two paths $(1,0,2)$ and $(0,1,3)$, so both contain the
common anchor $0$ and the common edge $a$. Define

\[
 \begin{split}
 A_-(x;y,z)-A_+(x;y,z)
  ={}&\mathbb E^{\varnothing,B}
           [n_a(n_b-n_c)H_0(N)]\\
    &-\mathbb P^{\varnothing,B}(D_{(1,0,2)}=1)
       +\mathbb P^{\varnothing,B}(D_{(0,1,3)}=1).
 \end{split}
 \tag{CF12}
\]

Let $\mathfrak C_a$ be exactly WM16. Substituting CF9 gives

\[
 \begin{split}
 \mathfrak C_{ii,a}(ax;f,g)
  &=\frac{b_a^2}{\beta}\sum_{y,z}
       G(y-z)f(ay)g(az)
           \left(A_i(x;y,z)-\frac13\sum_k A_k(x;y,z)\right),\\
 \mathfrak C_{ij,a}(a(x+(e_i+e_j)/2);f,g)
  &=-\frac{b_a^2}{\beta}\sum_{y,z}
       G(y-z)f(ay)g(az)
                 \bigl(A_-(x;y,z)-A_+(x;y,z)\bigr),\quad i<j.
 \end{split}
 \tag{CF13}
\]

In CF13 the expectation differences mean their finite-box limits
specified in Section 6. There is no extra $a^3$. Contraction retains
the factor two for $i<j$. The minus sign in the second line follows
from the actual order $\sigma_1\sigma_2-\sigma_0\sigma_3$.
The diagonal trace subtraction is at $x$ before any sum. Even the
microscopic anchor used for the off-diagonal current expression has
not been confused with the physical plaquette midpoint.

## 3. A bounded parity formula for the full tensor response

There is another useful common-source representation, without a
connection indicator. Given the full current parity
$\eta_e=n_e\bmod2$, the edge counts are independent Poisson weights
conditioned on their parity. Consequently

\[
 \mathbb E^B[n_e\mid\eta]
    =\beta t_{\eta_e},\qquad
 t_0=\tanh\beta,\quad t_1=\coth\beta.
 \tag{CF14}
\]

The parity law itself is
$\mathbb P^B_{\mathrm{HT}}(\eta)\propto
 \mathbf1_{\{\partial\eta=B\}}\prod_e(\tanh\beta)^{\eta_e}$.
For distinct path edges, the same change of variable as above gives

\[
 \langle\sigma_r\sigma_s\sigma_B\rangle
   =G_B\,\mathbb E^B[n_en_f/\beta^2]
   =G_B\,\mathbb E^B_{\mathrm{HT}}[t_{\eta_e}t_{\eta_f}],
 \qquad G_B=\langle\sigma_B\rangle.
 \tag{CF15}
\]

Average the two length-two paths for each plaquette diagonal before
projecting. The resulting bounded shear observable is

\[
 \begin{split}
 P_{ij}(\eta)
   &=\frac{\beta}{4}
        (t_{\eta_a}-t_{\eta_d})(t_{\eta_b}-t_{\eta_c})\\
   &=\kappa_\beta
       \left(
        \mathbf1_{\{\partial(\eta|_\square)=\{1,2\}\}}
        -\mathbf1_{\{\partial(\eta|_\square)=\{0,3\}\}}
       \right),\\
 \kappa_\beta&=\frac{\beta}{4}(\coth\beta-\tanh\beta)^2 .
 \end{split}
 \tag{CF16}
\]

To check the second line, the product
$(\eta_a-\eta_d)(\eta_b-\eta_c)$ is nonzero exactly when both
opposite-edge parities differ. If its sign is positive, the two
odd-degree vertices of the four-edge subgraph are $1,2$; if negative,
they are $0,3$. In all other internal boundary-parity patterns it
vanishes. This reasoning does not require the physical external
source set to avoid the plaquette. When it does avoid the plaquette,
these same parities are the odd attachment parities contributed by
the exterior edges. With an external source at a corner its parity
must also be included; it must not silently be regarded as an
ordinary exterior attachment.

In fact CF16 is determined by the exterior parity and the physical
source set. If $V_\square=\{0,1,2,3\}$ and
$\eta_{\mathrm{out}}$ is the parity on every edge outside the four
plaquette edges, the source constraint gives exactly
\[
 \partial(\eta|_\square)
    =(B\cap V_\square)\triangle
          (\partial\eta_{\mathrm{out}}\cap V_\square).
\]
Once this exterior data is fixed, the two internal parity
configurations differ by toggling the whole four-edge cycle. They
give the same CF16 value: both factors
$(\eta_a-\eta_d)$ and $(\eta_b-\eta_c)$ change sign. Thus even
complete mixing of the internal cycle parity cannot reduce this
observable's response while the exterior attachment law stays
fixed. What still needs control is the signed source-dependent
exterior parity bias, including the displayed corner-source XOR.
This is a deterministic consequence of CF16, not a mixing theorem.

For the diagonal part define

\[
 P_{ii}(\eta;x)
  =-\frac{\beta}{2}\left[
      t_{\eta_{\{x-e_i,x\}}}t_{\eta_{\{x,x+e_i\}}}
        -\frac13\sum_k
           t_{\eta_{\{x-e_k,x\}}}t_{\eta_{\{x,x+e_k\}}}
                     \right].
 \tag{CF17}
\]

For every even spin monomial, including repeated labels,

\[
 \boxed{\quad
 \langle T_a^0(E)\sigma_B\rangle
   =G_B\,
       \mathbb E^B_{\mathrm{HT}}[\langle E,P(\eta)\rangle_a].
 \quad}
 \tag{CF18}
\]

For an odd monomial both sides of the physical response are zero by
spin reversal, and no odd-source current probability is introduced.
All entries of $P$ are bounded by constants depending only on
$\beta$. The two paths used for CF16 have their original endpoints
and the same physical center. This is an exact representation of the
**full** tensor response; subtracting the Wick part to isolate CF13
still uses WM17. It does not say that the connection-dependent term
in CF9 can be projected using CF14 alone: connectivity also depends
on whether an even count is zero.

For nonnegative $f,g$, the second-moment weighting
$b_a^2G(y-z)f(ay)g(az)$ may be normalized to a mixture of these
source laws when its total mass is nonzero. Thus shear tests the
signed bias between two actual plaquette attachment patterns under
that mixture. Neither event is deleted by symmetry with fixed
arbitrary external probes.

## 4. Equal-coupling bond removal: scalar shear and diagonal mixing

The parity formula has a simple spin-side counterpart. It also
shows why a scalar simplification of shear cannot automatically be
used for the entire tensor.

### Four bonds of one plaquette

Use the plaquette labels in CF11 and put

\[
 D=\sigma_1\sigma_2-\sigma_0\sigma_3,\qquad
 H_\square=(\sigma_0+\sigma_3)(\sigma_1+\sigma_2)
     =\sum_{e\in\square}\sigma_e .
 \tag{CF19}
\]

Here $\sigma_{\{u,v\}}=\sigma_u\sigma_v$. Pointwise,
$D H_\square=0$: if $D\ne0$, one opposite spin pair agrees and the
other disagrees, so one of the two factors in $H_\square$ is zero.
Therefore

\[
 D e^{tH_\square}=D\qquad(t\in\mathbb R).
 \tag{CF20}
\]

Let $\nu_0$ be the same model with these four bonds removed, and
restore them at equal coupling $t$. In a finite box or its prescribed
free limit,
$d\nu_t=e^{tH_\square}d\nu_0/\nu_0(e^{tH_\square})$.
For every bounded spin observable $F$, without a support restriction,

\[
 \boxed{\quad
 \nu_t[D F]
     =\frac{\nu_0[D F]}{\nu_0(e^{tH_\square})}.
 \quad}
 \tag{CF21}
\]

At $t=\beta$ this is the actual shear insertion times the constant
$\beta/2$. The factor is the exact local partition-function ratio.
The exterior still has the original NN couplings. For $t\ge0$ its
denominator is at least one by the positive high-temperature
expansion of the added bonds and at most $e^{4t}$ pointwise.
The ratio therefore lies in $[e^{-4t},1]$.
Translation and cubic symmetry give the same limiting scalar for
congruent plaquettes in the original infinite free state.

CF21 changes four equal bonds only. It does not remove those bonds
without the factor, remove a macroscopic family of plaquettes, or
compare the resulting field laws under simultaneous extensive
deletion. It is not a Ward amplitude calculation.

### Four bonds in two axes of a star

At $x$, write
$p_i=\sigma_{x-e_i}\sigma_{x+e_i}$,
$p_j=\sigma_{x-e_j}\sigma_{x+e_j}$, and define

\[
 \begin{split}
 D_{ij}&=p_i-p_j,\\
 H_{ij}&=\sigma_x(
       \sigma_{x-e_i}+\sigma_{x+e_i}
       +\sigma_{x-e_j}+\sigma_{x+e_j}),\\
 R_{ij}&=\tfrac12D_{ij}H_{ij}.
 \end{split}
 \tag{CF22}
\]

When $D_{ij}\ne0$, exactly one of the two opposite neighbor pairs
agrees. Their total neighbor sum is then $+2$ or $-2$, so
$D_{ij}H_{ij}^2=4D_{ij}$ pointwise. It follows that

\[
 \begin{pmatrix}D_{ij}\\R_{ij}\end{pmatrix}e^{tH_{ij}}
  =
 \begin{pmatrix}\cosh(2t)&\sinh(2t)\\
                 \sinh(2t)&\cosh(2t)\end{pmatrix}
 \begin{pmatrix}D_{ij}\\R_{ij}\end{pmatrix}.
 \tag{CF23}
\]

Remove these four star bonds, retaining all other bonds, to obtain
$\nu_0^{ij}$, and restore their common coupling $t$. For every
bounded $F$, CF23 gives the exact expectation identity

\[
 \begin{pmatrix}\nu_t^{ij}(D_{ij}F)\\
                 \nu_t^{ij}(R_{ij}F)\end{pmatrix}
 =\frac1{\nu_0^{ij}(e^{tH_{ij}})}
 \begin{pmatrix}\cosh(2t)&\sinh(2t)\\
                 \sinh(2t)&\cosh(2t)\end{pmatrix}
 \begin{pmatrix}\nu_0^{ij}(D_{ij}F)\\
                 \nu_0^{ij}(R_{ij}F)\end{pmatrix}.
 \tag{CF24}
\]

The actual tensor difference is $Q^0_{ii}-Q^0_{jj}
=-\beta D_{ij}/2$. The companion $R_{ij}$ is a genuine local
two-/four-spin polynomial. It is not a scalar multiple of $D_{ij}$:
on configurations with $D_{ij}\ne0$, changing $\sigma_x$ leaves
$D_{ij}$ fixed and changes the sign of $R_{ij}$. Both signs have
positive conditional Gibbs probability at every finite $\beta$.
Thus the scalar rule CF21 does not extend to this diagonal channel
by local algebra. Whether the two operators share a macroscopic
projection is a separate unresolved mixing estimate.

## 5. The exact endpoint-collision channel is paid

Return to the infinite state and the same-mesh assumption WM2. Let
$F_f=F_{a,f}$ be the smooth convolution of WM6. For each actual pair
$r\ne s$, define only the following part of WM13:

\[
 C_a^{\mathrm{end}}(r,s;f,g)
   =b_a^2
      \sum_{\substack{y,z:\\y\in\{r,s\}\ {\rm or}\ z\in\{r,s\}}}
              u_4(r,s,y,z)f(ay)g(az).
 \tag{CF25}
\]

The superscript refers to equality with a stress endpoint. It does
not include every collision $y=z$ away from those endpoints, and
it does not remove an entire microscopic neighborhood.
Repeated-spin algebra, also visible because the connecting event
in CF3 is then forced, gives
$u_4(r,s,r,z)=-2G(s-r)G(z-r)$.
Inclusion-exclusion of the two endpoint conditions yields the full
formula

\[
 \begin{split}
 C_a^{\mathrm{end}}(r,s;f,g)
   ={}&-2b_a G(s-r)\,[J_a(ar)+J_a(as)]\\
     &+2b_a^2G(s-r)
             [f(ar)g(ar)+f(as)g(as)]\\
     &+2b_a^2G(s-r)^2
             [f(ar)g(as)+f(as)g(ar)],\\
 J_a(z)&=f(z)F_g(z)+g(z)F_f(z).
 \end{split}
 \tag{CF26}
\]

The second and third lines restore the double-counted cases in
which both external indices are endpoints. In particular their
coefficient and sign must be retained.

Apply the same linear angular operations as WM16 to CF26, obtaining
$\mathfrak C_a^{\mathrm{end}}$. At a diagonal center all compared
$G(s-r)$ equal $G(2e_1)$ by cubic symmetry. At a plaquette center
the two compared values equal $G(e_i-e_j)=G(e_i+e_j)$.
Each bracket in CF26 is an even smooth function of its relative
half-displacement at its actual midpoint. WM7 gives
$\|J_a\|_{C_b^2}\le C_{f,g}\mathfrak M a^3/|b_a|$.
Taylor's integral formula therefore gives, componentwise,

\[
 |\mathfrak C_{ij,a}^{\mathrm{end}}|
      \le C_{\beta,f,g}
                \left(\mathfrak M a^5+b_a^2a^2\right).
 \tag{CF27}
\]

For any uniformly bounded coefficient array $E^a$ on a common
physical compact set, tracefree at every diagonal vertex,

\[
 \boxed{\quad
 |\langle E^a,\mathfrak C_a^{\mathrm{end}}\rangle_a|
   \le C_{E,\beta,f,g}
          \left(\mathfrak M a^2+b_a^2a^{-1}\right).
 \quad}
 \tag{CF28}
\]

There are $O(a^{-3})$ actual component centers, and no Riemann
volume is built into the raw pairing. For
$b_a=c a^{3-\Delta}$, $1/2<\Delta<1$, the second term is
$c^2a^{5-2\Delta}=o(a^2)$. The estimate holds on exactly the
original meshes carrying WM2 and is uniform on bounded Schwartz
families. An arbitrary nonzero positive bump is transferred to
WM2 only on the sufficiently small original meshes authorized by
M18; no intermediate mesh is inferred.

This is a new estimate for the connected endpoint-collision terms.
It is separate from the already-paid Wick contribution WM1.
In the separated annulus witness WM25 the endpoint-collision
channel is already absent by support, so CF28 is not additional
evidence for that witness's unknown Ward amplitude.

## 6. Infinite volume, finite source truncations, and no hidden limits

All current identities were first proved in finite free boxes.
For fixed $r,s,y,z$, the spin cumulants converge to the prescribed
infinite-volume ones. The source correlation $G_\Lambda(y,z)$
has a positive lower bound independent of sufficiently large boxes:
in the high-temperature expansion, toggling a fixed finite path
from $y$ to $z$ changes its weight by a factor at least
$(\tanh\beta)^{|\gamma|}$. This gives
$G_\Lambda(y,z)\ge(\tanh\beta)^{|\gamma|}$.
When $y=z$, it equals one.
For a general fixed even source set $B$, the same argument toggles
the symmetric difference of finitely many pairing paths, so it also
gives a box-independent positive lower bound for $G_B$ in CF18.

Thus the entire normalized expectations in CF6 and the differences
in CF9 have finite limits directly from their spin-side identities.
CF13 uses these **limits of the complete expressions**. We do not
separately assert convergence of its occupation and joint-cut
pieces, interchange a signed subtraction with two uncontrolled
infinite-volume limits, or identify a nonlocal connection-event
limit with an event under a weak limiting current law.
Those stronger statements would require additional continuity
input. The infinite-volume current-continuity discussion in S1
was read but is not adopted as such an input here.

The local parity formula has no such nonlocal-event problem.
For a finite edge set $K$ and a prescribed parity pattern $k$ on it,
its finite-box probability under source $B$ equals a product of
$\sinh\beta,\cosh\beta$ factors times
$Z^{\Lambda\setminus K}_{B\triangle\partial k}/Z^\Lambda_B$.
Writing the ratio on the spin side replaces the finitely many
bonds in $K$ by the bounded factor
$e^{-\beta\sum_{e\in K}\sigma_e}$. Both numerator and denominator
therefore converge in the prescribed free-state limit, and the
denominator stays positive by the fixed-path argument. All finite
parity-cylinder probabilities have unique limits; they are
consistent probabilities. CF18 consequently has an ordinary
local-parity infinite-volume interpretation if desired.

Likewise the finitely deleted spin measures in CF21 and CF24 are
defined in the limit by the bounded positive local RN density
relative to the original state; their normalizers are bounded away
from zero. This proves those identities for the exact original
state without choosing a different thermodynamic state.

At each fixed mesh, all spin sums against Schwartz functions are
absolutely convergent. One may first restrict external labels to a
finite set, take the box limit, and then remove that restriction.
For example $|u_4|\le4$ is already enough for this fixed-mesh
step. The current form is defined by the corresponding complete
spin expression before removing the source truncation. No estimate
here interchanges the thermodynamic limit with $a\downarrow0$.

## 7. The remaining signed estimate and failed shortcuts

Let $\mathcal A$ be the original mesh set carrying WM2 and set
$\mathfrak C^{\mathrm{free}}_a
=\mathfrak C_a-\mathfrak C_a^{\mathrm{end}}$.
The name here means external indices free of exact stress-endpoint
collisions; it does not describe a Gaussian field or a new state.
WM1 and CF28 give, for the target pure power,

\[
 \mu[T_a^0(\mathcal C(v))\Phi_a(f)\Phi_a(g)]
   =\langle\mathcal C(v),\mathfrak C^{\mathrm{free}}_a\rangle_a
        +O(a^{2\Delta-1}+a^2).
 \tag{CF29}
\]

The right side has the exact common-source current formula CF13,
with the specified endpoint terms removed using CF26. The next
actual estimate is that **one fixed finite nonzero** $Z_T$ should
satisfy

\[
 \begin{split}
 Z_T\langle\mathcal C(v),\mathfrak C^{\mathrm{free}}_a(f,g)\rangle_a
 &+\mu[\Phi_a(L_v^\Delta f)\Phi_a(g)]\\
 &+\mu[\Phi_a(f)\Phi_a(L_v^\Delta g)]
                      \longrightarrow0 ,
 \end{split}
 \tag{CF30}
\]

for every required $v,f,g$ on the same meshes. Unlike an arbitrary
four-point kernel, CF13 identifies its microscopic input as a
specific signed occupation/attachment bias and joint cut under
the original zero-field current weights. It does not supply the
critical summability or its coefficient.

Several limits to this reduction are concrete:

1. **An unsigned current bound loses the necessary cancellation.**
   CF4 with WM7 gives only
   $|C_a(r,s;f,g)|\le C\mathfrak M^2a^6/b_a^2
   =O(a^{2\Delta})$ for fixed sources. The raw sum then allows
   $O(a^{2\Delta-3})$. The missing angular gain is the same one
   identified in WM28–WM31, not a consequence of the local parity
   bound.
2. **Joint cuts alone are not the CF13 kernel.**
   The occupation term in CF9 is explicit and survives on
   configurations where no marked deletion changes connectivity.
   A simple positive-probability finite-current sector makes this
   visible. Keep all four plaquette counts at least two, impose
   outside first-current odd attachments at $1,2$ and no other
   plaquette attachments, and let the second current connect an
   external source to $0$. Both marked deletions leave every
   plaquette edge occupied, so both $D_\gamma$ vanish. The two
   allowed internal parity patterns have
   $\eta_a=\eta_b=t$, $\eta_c=\eta_d=1-t$.
   Conditional on this sector the two patterns have equal weights.
   With
   \[
    m_E=\frac{\beta\sinh\beta}{\cosh\beta-1},\qquad
    m_O=\frac{\beta(\cosh\beta-1)}{\sinh\beta-\beta},
   \]
   the conditional expectation of
   $n_a(n_b-n_c)H_0$ is
   $(m_E-m_O)^2/2>0$.
   Here the even counts start at two and the odd counts at three.
   The strict inequality follows from
   $\beta\sinh\beta>2(\cosh\beta-1)$ for $\beta>0$.
   The attachments can be realized by an actual exterior NN path
   from $1$ to $2$ through the third coordinate direction, and a
   second-current NN path from $-\!e_k$ through $0$ to $-\!e_i$;
   all other exterior counts can be zero in a containing finite
   box. This is a sector witness against simply dropping the
   displayed term, not a proof that no more elaborate globally
   integrated pivotal representation can exist. Other sectors
   may cancel it.
3. **Bounded parity does not mean small angular bias.**
   The two indicators in CF16 have opposite signs and retain the
   actual exterior parity law. Replacing them by their sum,
   or by an unconditional common probability, erases the response
   one is trying to estimate.
4. **Shear bond removal is not full-tensor scalar renormalization.**
   CF24 contains the independent diagonal companion $R_{ij}$.
   Nor can the scalar factor in CF21 be freely accumulated over
   an extensive family of overlapping plaquettes.
5. **The new collision estimate has its stated set only.**
   It does not remove generic $y=z$ terms, nearby distinct
   labels, or the full same-block cumulant. At a nonvertex
   plaquette midpoint no spin has been invented.
6. **No target conclusion follows just from this reduction.**
   In particular the WM25 conditional nonzero fusion witness is
   not a proof of non-Gaussianity for a fixed Schwartz limiting
   field. The all-real-mesh limit, moment convergence, scalar OS
   axioms, common Ward coefficient and signed SCT shell remain
   open.

## 8. Source and collaboration record

The author read in full the repository AGENTS.md, the owned
ENTRY.md, input/problem.md, input/README.md,
[ward-matching-response.md](ward-matching-response.md), and
[moment-transfer.md](moment-transfer.md) at the stated baseline.
AGENTS2.md and other units were not read or modified.
WM2, WM7, WM16–WM17 and WM1 are adopted in exactly their displayed
scopes; M18 is used only for the sufficiently-small-mesh bump
qualification. The collision estimate, marked two-edge formulas,
parity tensor and local bond-removal/mixing identities are derived
in this note.

[S1] M. Aizenman and H. Duminil-Copin,
*Marginal triviality of the scaling limits of critical 4D Ising and
$\phi_4^4$ models*, author PDF dated **18 June 2020**,
https://www.ihes.fr/~duminil/publi/20194dising.pdf .
The cover/version and all of §§2.1–2.2 were read, including the
finite switching statement (2.6), the representation (2.11), and
the infinite-volume continuity qualification. Only the classical
finite-current formula is used for provenance, and it is rederived
here with repeated labels. No four-dimensional decay estimate,
improved tree diagram, infinite-volume event-continuity theorem
or continuum-field claim from that paper is used as an input.
Other returned search snippets were only candidate screening.

Root was informed of the current/parity route during its
development, then of CF20 and the diagonal mixing before the
draft. Root confirmed that the concurrent bond branch investigates
different edge-Hessian/finite-quadrant questions and assigned
these exact equal-coupling deletion statements to this note.
The completed review is nonauthor review after that explicit
coordination and is not described as blind. The original frozen
draft 06da7ab7a1aa498aaa8625c0aec8a932894e20ba was reviewed in full.
The separately reviewed two additions gave
8cb1c9a2799844a8ea762208a072e321bb967d4e; only status and
review-provenance text changed after that supplemental approval.
No old checker was rerun and no numerical evidence is used.
