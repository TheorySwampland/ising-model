# Microscopic insertion: conditional field coupling and the centered even channel

**Unit:** Ising 3.3.10.  
**Batch:** 11, 2026-10-09.  
**Author:** /root/micro_insertion.  
**Read baseline:** 3f4424e14234e47fa5fc8c49252d5959a7e515cd.  
**Status:** MI1--MI37 and the complete manuscript passed
[full nonauthor review](microscopic-insertion-response-review.md)
by **/root/sct_kernel**, with no mathematical revision.
The reviewed freeze was Git blob
**8e1a1b3d2e26ff08acb59f3f2774b0b30c66a7f4** (796 lines).
The author read back the complete 321-line review, Git blob
**3e1877f0634c9813115523e762b9c6461e9ddf49**, before this
status-and-provenance-only update.

The previous DS theorem compares entire normalized fields, but a
microscopic shear or diagonal companion is not a uniformly continuous
function of those fields in the fixed negative Sobolev topology.
This note supplies a different argument which retains the local
record. It has two distinct conclusions.

First, arbitrary pinning on a finite set has a whole-field
Wasserstein-1 cost bounded by one-spin attachments. This gives a
coupling of the actual record and field to the product of their
actual marginals. It does not require a lower bound for the
probability of the particular record in the estimate.

Second, a centered spin-even local insertion against every fixed
even-degree field polynomial has a two-attachment bound. A finite
current allocation identity removes the disconnected product before
the pairing inequality is used. This distinction is essential:
ordinary pairing of an uncentered local observable would leave its
vacuum coefficient. Both the actual shear D and the independent
diagonal companion R satisfy the result.

For a fixed microscopic record the rates in the target normalization
are respectively O(a^Delta) and O(a^(2 Delta)). Neither rate pays a
raw volume sum over O(a^-3) insertions. The actual local mean must
also be retained under a nonsymmetric changed law.

## 1. Original mesh, downward state and attachment budget

Use the original critical free state mu=mu_beta^f, beta=beta_c>0,
and precisely the single-bump assumption WM2 on its original mesh set:

\[
 \Phi_a(f)=b_a\sum_x\sigma_x f(ax),\quad b_a\ne0,\qquad
 \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]\le\mathfrak M<\infty,
 \quad \rho\ge0,\quad \rho\ge1\text{ on }[-2,2]^3 .
 \tag{MI1}
\]

Here rho is one fixed real Schwartz function and
\(\mathcal A\subset(0,1/4]\) may be sparse. An arbitrary fixed
nonzero nonnegative bump transfers to this form only on the
sufficiently small original meshes allowed by M18.
No mesh is rescaled or inserted.

At each mesh allow a deterministic coupling field K satisfying

\[
 0\le K_e\le\beta,\qquad K_e=\beta
       \text{ outside a finite edge set},\qquad
 q_a=\frac{a^3}{|b_a|}.
 \tag{MI2}
\]

Its state mu_K is the specified free outer-box limit, equivalently
the finite positive-density change of mu. Zero couplings are
allowed. No translation invariance is attributed to mu_K.
DS5--DS8 and WM5 give, with \(G_K(u,x)=\mu_K(\sigma_u\sigma_x)\),

\[
 \begin{split}
 0\le G_K(u,x)&\le G(x-u),\\
 A_{K,a}(u;f):=|b_a|\sum_xG_K(u,x)|f(ax)|
       &\le\mathfrak M q_a\,\mathcal W(|f|),\\
 A_{K,a}(u;f)&\le\sqrt{\mathfrak M}\,\mathcal W(|f|),\\
 |\mu_K[\Phi_a(|f|)\Phi_a(|g|)]|
       &\le\mathfrak M\mathcal W(|f|)\mathcal W(|g|).
 \end{split}
 \tag{MI3}
\]

As before, \(\mathcal W(h)=\sum_{k\in\mathbb Z^3}
\sup_{z\in k+[0,1)^3}|h(z)|\).
The third line is Cauchy--Schwarz and the variance bound.
Absolute-value envelopes denote actual absolutely convergent
spin sums, not an enlarged test class for the eventual distribution.
All fixed ordinary field moments are bounded by M13--M15 with
\(G_K\le G\). These facts hold uniformly in the number and location
of the downward defects.

Let \(\mathbb H\) be the fixed weighted Sobolev Hilbert space DS24,
with an integer \(m_0>3\):

\[
 \|f\|_{\mathbb H}^2
 =\sum_{|\alpha|\le2}\int(1+|z|^2)^{m_0}
                            |\partial^\alpha f(z)|^2\,dz .
 \tag{MI4}
\]

DS25--DS26 give a fixed envelope
\(\|\delta_z\|_{\mathbb H^*}\le
\rho_{\mathbb H}(z)=C_{m_0}(1+|z|^2)^{-m_0/2}\),
\(\mathcal W(\rho_{\mathbb H})<\infty\), and the uniformly
absolutely convergent map
\(\Phi_a(\sigma)=b_a\sum_x\sigma_x\delta_{ax}\in\mathbb H^*\).
The inclusion \(\mathbb H^*\to\mathcal S'\) is continuous, including
the strong Schwartz-dual topology.

For a finite set S of actual lattice vertices define the more precise
attachment cost

\[
 \begin{split}
 \mathcal I_{K,a}(S;h)
 &=|b_a|\sum_x |h(ax)|
          \min\left\{1,\sum_{z\in S}G_K(x,z)\right\}\\
 &\le |S|\mathfrak M q_a\,\mathcal W(|h|).
 \end{split}
 \tag{MI5}
\]

S may depend on a and need not have bounded diameter. The constant in
MI5 does not involve a pattern probability. The more precise first
line can be used when attachments from different marked points overlap.

## 2. Finite pinning: a coefficient-one magnetic bound

First work on a finite free NN graph, with any finite nonnegative
couplings. Let \(\nu\) denote its zero-field Ising law, and let
\(\nu^{S,+}\) and \(\nu^{S,-}\) condition all spins in S to plus and
minus respectively. Every finite spin pattern has positive
probability at finite couplings.

For \(x\notin S\), expand the exact all-plus indicator:

\[
 m^{S,+}(x):=\nu^{S,+}(\sigma_x)
 =\frac{\sum_{\substack{A\subset S\\|A|\ {\rm odd}}}
                        \nu(\sigma_x\sigma_A)}
        {\sum_{\substack{A\subset S\\|A|\ {\rm even}}}
                        \nu(\sigma_A)} .
 \tag{MI6}
\]

Every summand in the denominator is nonnegative, and the empty
summand is one. Apply the first-spin current recursion M12 to each
term in the numerator:

\[
 \nu(\sigma_x\sigma_A)
       \le\sum_{z\in A}G_\nu(x,z)\nu(\sigma_{A\setminus\{z\}}).
 \tag{MI7}
\]

For a fixed z, the remaining sum over even subsets of
\(S\setminus\{z\}\) is a sub-sum of the positive denominator in MI6.
Consequently

\[
 0\le m^{S,+}(x)
       \le\min\left\{1,\sum_{z\in S}G_\nu(x,z)\right\},
 \qquad
 \nu^{S,-}(\sigma_x)=-m^{S,+}(x).
 \tag{MI8}
\]

At \(x\in S\), the same conclusion holds because the left side
equals one and \(G_\nu(x,x)=1\). Thus MI8 holds everywhere.
This proof has no factor \(1/\nu(\sigma_S=+)\) in its final bound
and no exponential factor in \(|S|\).

For completeness, arbitrary pinning configurations can be coupled
between the two extremal ones without importing an infinite-volume
comparison theorem. At a vertex outside S the finite heat-bath
plus probability is

\[
 p_x(\sigma)=
       \frac{1+\tanh(\sum_{y\sim x}K_{xy}\sigma_y)}2 .
 \tag{MI9}
\]

It is increasing in every neighbor because \(K_{xy}\ge0\).
For each \(\eta\in\{\pm1\}^S\), run a copy with S fixed to eta,
using common update vertices and common uniform numbers, and
initially bracket every copy by the all-minus and all-plus copies.
The bracket persists. The finite chains have unique stationary
laws because all update probabilities lie strictly between zero
and one. A subsequential stationary limit of their common coupling
therefore gives every correct pinned marginal and the pointwise
order

\[
 \sigma^{S,-}\le\sigma^{S,\eta}\le\sigma^{S,+}.
 \qquad
 E|\sigma_x^{S,\eta}-\sigma_x^{S,\eta'}|
       \le 2m^{S,+}(x).
 \tag{MI10}
\]

Only finitely many copies are used for each finite S.
There is no mixing-rate assertion. Zero coupling causes no problem
for these heat-bath probabilities or for the current recursion.

## 3. The record can be retained while the field is decorrelated

Apply MI8--MI10 in free boxes for K from MI2. The triangle
inequality for the actual point-evaluation vectors gives, for any
two pinning patterns,

\[
 E\|\Phi_a(\sigma^{S,\eta})-
                  \Phi_a(\sigma^{S,\eta'})\|_{\mathbb H^*}
       \le 2\mathcal I_{K,a}(S;\rho_{\mathbb H}).
 \tag{MI11}
\]

Mix the second pattern according to its actual unconditioned
distribution. Its spin marginal is then exactly mu_K.
Thus each conditional field law has

\[
 \boxed{\quad
 W_1\!\left(
   \operatorname{Law}_{\mu_K(\,\cdot\,\mid\sigma_S=\eta)}\Phi_a,
   \operatorname{Law}_{\mu_K}\Phi_a;\mathbb H^*\right)
 \le 2\mathcal I_{K,a}(S;\rho_{\mathbb H})
 \le2|S|\mathfrak M\mathcal W(\rho_{\mathbb H})q_a .
 \quad}
 \tag{MI12}
\]

The infinite-volume interpretation is the actual conditional
probability in the prescribed state. At fixed mesh, all sets used
here are finite. The single-spin conditional probabilities obey
\(p_\beta\le p_x\le1-p_\beta\), where
\(p_\beta=(1+e^{12\beta})^{-1}>0\).
Sequential conditioning therefore bounds every S pattern below by
\(p_\beta^{|S|}\), uniformly in the containing free boxes.
This lower bound justifies convergence of each conditional marginal;
it was not used to obtain the numerical cost in MI12.

Take a compact-product subsequential limit of the finite-box
couplings at this fixed mesh. The marginals converge to the
prescribed conditional and unconditional states. The deterministic
\(\mathbb H^*\) tails from MI4 pass the norm difference and the
weighted spin sums through this limit. Therefore MI12 does not
require an infinite-volume heat-bath mixing theorem or an
identification of infinite FK clusters.

There is a useful joint formulation. For each pattern eta choose
the conditional coupling just constructed. Draw eta with its actual
law, and in that coupling call the two field coordinates X and Y.
Then

\[
 (\eta,X)\ \stackrel{\rm law}{=}\
       (\sigma_S,\Phi_a)\text{ under }\mu_K,\qquad
 (\eta,Y)\ \stackrel{\rm law}{=}\
       \operatorname{Law}_{\mu_K}(\sigma_S)
          \otimes\operatorname{Law}_{\mu_K}(\Phi_a),
 \quad E\|X-Y\|_{\mathbb H^*}\le2\mathcal I_{K,a}.
 \tag{MI13}
\]

The second marginal is a product because the conditional law of Y
is the same original field law for every eta. The record coordinate
is identical in the coupling; it has not been replaced by a record
with different microscopic probabilities.

In particular, for any measurable \(\Psi(\eta,u)\) uniformly
Lipschitz in the field coordinate with constant L,

\[
 \left|
  E_{\mu_K}\Psi(\sigma_S,\Phi_a)
   -\sum_\eta\mu_K(\sigma_S=\eta)
                         E_{\mu_K}\Psi(\eta,\Phi_a)
 \right|
       \le2L\mathcal I_{K,a}(S;\rho_{\mathbb H}).
 \tag{MI14}
\]

The expectations exist for bounded Psi or for linear Hilbert
growth. In particular, a bounded S-measurable record h and a
Lipschitz field functional F satisfy

\[
 |\operatorname{Cov}_{\mu_K}(h,F(\Phi_a))|
 \le2\|h\|_\infty\operatorname{Lip}(F)
                          \mathcal I_{K,a}(S;\rho_{\mathbb H}).
 \tag{MI15}
\]

An arbitrary nonnegative normalized S-measurable density r gives
another genuine conditional-mixture state \(d\nu=r\,d\mu_K\).
This includes an arbitrarily large local potential and hard
conditioning on any nonempty S-event. Averaging MI12 gives

\[
 W_1(\operatorname{Law}_{\nu}\Phi_a,
                  \operatorname{Law}_{\mu_K}\Phi_a;\mathbb H^*)
 \le2\mathcal I_{K,a}(S;\rho_{\mathbb H}).
 \tag{MI16}
\]

Neither \(\|r\|_\infty\) nor its normalization probability appears
in MI16. This does not assert that the microscopic tilted state is
close in total variation. Under the target power,
\(|S_a|a^\Delta\to0\) is a simple sufficient condition for this
whole-field comparison. A fixed-size local record has rate
O(a^Delta), uniformly in its position and in the downward K.

## 4. A finite current allocation removes the vacuum coefficient

The following finite identity is classical switching, supplied with
its complete combinatorial argument to fix the scope. It is used
only in finite graphs before taking limits of spin expectations.
Write \(w(n)=\prod_eK_e^{n_e}/n_e!\) and
\(Z_A=\sum_{\partial n=A}w(n)\). Define \(\mathcal F_B(N)\) to mean
that every component of the total multigraph N contains an even
number of vertices of B. This is equivalent to the existence of
a subgraph of its labeled edge copies with boundary B: pair the
marked vertices inside each component and toggle paths.

For any vertex sets A,B,

\[
 Z_AZ_B
 =\sum_{\partial n=A\triangle B,\ \partial m=\varnothing}
           w(n)w(m)\mathbf1_{\mathcal F_B(n+m)} .
 \tag{MI17}
\]

To verify this, fix the total current N and label every edge copy.
Coloring its copies red or blue is a binary vector. The map taking
this vector to the red boundary is linear over the two-element
field. For every attainable boundary the fiber has the same size,
because it is a coset of the kernel. A boundary is attainable
exactly when it has even cardinality in every component.
The boundary \(A\triangle B=\partial N\) is always attainable
(take all copies). Boundary A is attainable exactly when B is,
because their symmetric difference is \(\partial N\).
All individual colorings have the same total-current weight, and
their binomial multiplicities recover \(w(n)w(m)\).
This proves MI17, including zero couplings and overlaps of A,B.
No division by a possibly zero source partition function is used.

Let A have even cardinality, and let the external list
\(\mathbf y=(y_1,\ldots,y_n)\) have even length. Let B be its
parity set and \(C=A\triangle B\). Subtract MI17 from
\(Z_CZ_\varnothing\). The result is the exact nonnegative covariance

\[
 \operatorname{Cov}_\nu(\sigma_A,\sigma_{\mathbf y})
  =\frac1{Z_\varnothing^2}
       \sum_{\partial n=C,\ \partial m=\varnothing}
             w(n)w(m)\mathbf1_{\mathcal F_B(n+m)^c}.
 \tag{MI18}
\]

On failure of \(\mathcal F_B\), a component has an odd number of B
vertices. It also has an odd number of A vertices, because its
intersection with \(\partial N=C\) is even by the handshake lemma.
Therefore it contains a connected pair \(u\in A,v\in B\).
They may coincide, in which case the length-zero connection is
permitted. A union bound and the two-source switching identity M11
give the useful upper bound

\[
 \begin{split}
 0\le\operatorname{Cov}_\nu(\sigma_A,\sigma_{\mathbf y})
 \le\sum_{u\in A}\sum_{j=1}^n
      G_\nu(u,y_j)\,
      \nu\!\left(
        \sigma_{A\setminus\{u\}}
                    \prod_{\ell\ne j}\sigma_{y_\ell}\right).
 \end{split}
 \tag{MI19}
\]

For \(u=y_j\), the switched source set is unchanged and
\(G_\nu(u,u)=1\), so the summand is interpreted by the identical
two-label cancellation. When external labels repeat, the union
over the parity set B is only enlarged by summing the whole list.
Thus no distinctness condition on the field source positions is
needed. In particular exact stress-endpoint collisions are included.

The first factor in each MI19 summand is one cross attachment.
There remain an odd number of local labels and an odd number of
external labels. Every ordinary pairing of those remaining labels
therefore contains at least one more local--external pair.
This is the second attachment used below. No generalized bound on
a high connected cumulant is being assumed.

## 5. All fixed local polynomial insertions

Let \(k=|A|\ge2\) be even and \(n\ge2\) even. Insert the finite
pairing bound M13 into MI19, expand the actual field sums, and
take absolute source weights. Select one additional cross pair
in each residual pairing, for example the first in a fixed order.
Pay both selected attachments using the second line of MI3.
Pay any additional local--external pair by the third line of MI3;
pay an external--external pair by its last line, and a local
pair by \(G_K\le1\).
Each external leg is used once. Counting the first cross pair
and the remaining pairings proves

\[
 \boxed{\quad
 \left|\operatorname{Cov}_{\mu_K}
      \left(\sigma_A,\prod_{j=1}^n\Phi_a(f_j)\right)\right|
 \le k n(k+n-3)!!\,
       \mathfrak M^{(n+2)/2}q_a^2
                         \prod_{j=1}^n\mathcal W(|f_j|).
 \quad}
 \tag{MI20}
\]

For odd n and even k the covariance is exactly zero.
If k and n are both odd, ordinary pairing of all k+n labels
already has at least one cross pair. Paying that one sharply
and the rest as above gives

\[
 \left|\mu_K\left(\sigma_A\prod_{j=1}^n\Phi_a(f_j)\right)\right|
 \le (k+n-1)!!\,
       \mathfrak M^{(n+1)/2}q_a
                         \prod_{j=1}^n\mathcal W(|f_j|).
 \tag{MI21}
\]

The mean of an odd local monomial is zero. Opposite parity gives
zero. These statements remain valid with coincident local and
external positions, because the proofs use labeled pairings.

Every function h on the finite record S has its exact uniform
Walsh expansion

\[
 h(\sigma_S)=\sum_{A\subset S}\widehat h(A)\sigma_A,\qquad
 \widehat h(A)=2^{-|S|}\sum_{\eta\in\{\pm1\}^S}h(\eta)\eta_A,
 \qquad
 \sum_A|\widehat h(A)|\le2^{|S|/2}\|h\|_\infty .
 \tag{MI22}
\]

This is an algebraic expansion under uniform counting measure;
no independence of the actual Ising record is posited.
For spin-even h only even A occur. The constant term drops from
the covariance. Therefore for fixed \(|S|\le s\), all fixed even
degrees \(n\ge2\), and arbitrary bounded spin-even h,

\[
 \boxed{\quad
 \mu_K\!\left[h\prod_{j=1}^n\Phi_a(f_j)\right]
 =\mu_K(h)\,\mu_K\!\left[\prod_{j=1}^n\Phi_a(f_j)\right]
  +O_{s,n}\!\left(
   \|h\|_\infty\mathfrak M^{(n+2)/2}q_a^2
                         \prod_j\mathcal W(|f_j|)\right).
 \quad}
 \tag{MI23}
\]

One can retain the exact sum of MI20 constants weighted by
\(|\widehat h(A)|\) instead of the displayed uniform constant.
For an arbitrary h and odd n, only its odd part contributes and
MI21 gives the analogous one-attachment rate.
All constants are uniform in the locations of S and the downward
defect field K. They are not claimed uniform in growing Walsh degree.

Every step so far is first finite-volume and finite-source.
The finite free-box limits of the spin correlations, and the
deterministic absolute Schwartz tails at each fixed a, justify the
displayed infinite-volume formulas. The moment and attachment
bounds in the containing free boxes are dominated by those in the
original infinite state. Thus the bounds survive the limit without
assuming convergence of a nonlocal current event or exchanging a
thermodynamic limit with a mesh limit.

## 6. The even characteristic insertion can also be summed

This section sums only the just-proved local-record estimates.
It is not a characteristic expansion of a raw stress sum with
uniform degree constants.

For one real f and t put

\[
 z=\tfrac12 t^2\mathfrak M\mathcal W(|f|)^2.
 \tag{MI24}
\]

For a local monomial of degree \(k=2\ell\ge2\), MI20 with
\(n=2m\) and
\((2m-1)!!/(2m)!=1/(2^m m!)\) imply

\[
 \left|\operatorname{Cov}_{\mu_K}
       (\sigma_A,e^{it\Phi_a(f)})\right|
 \le\mathfrak M q_a^2 e^z P_\ell(z),
 \quad
 P_\ell(z)=e^{-z}\sum_{m\ge1}
       4\ell m
       \prod_{j=0}^{\ell-2}(2m+2j+1)\,\frac{z^m}{m!}.
 \tag{MI25}
\]

The empty product for ell=1 equals one.
The sum is an exponential times a polynomial because its
coefficient is a polynomial in m with zero constant term.
In particular

\[
                   P_1(z)=4z,\qquad
                   P_2(z)=16z^2+24z.
 \tag{MI26}
\]

The series converges absolutely at every fixed z. The original
pairing bound gives exponential moments of the real field, so
the characteristic Taylor expansion and covariance subtraction
are justified. At fixed mesh they also follow directly from the
deterministic boundedness of a Schwartz spin sum.

For arbitrary even h, sum MI25 with the coefficients in MI22.
It follows that

\[
 |\operatorname{Cov}_{\mu_K}(h,e^{it\Phi_a(f)})|
 \le\mathfrak M q_a^2 e^z
         \sum_{\substack{A\subset S\\|A|\ge2\ {\rm even}}}
                    |\widehat h(A)|P_{|A|/2}(z).
 \tag{MI27}
\]

Fixed joint characteristics are covered by replacing \(tf\)
with a fixed real linear combination of the source functions.
This estimate is for the full physical expectation, with the
actual local vacuum coefficient subtracted.

## 7. The actual shear and its diagonal companion

Use exactly the plaquette and star variables CF19 and CF22,
with no additional mesh factor. At the plaquette
\(0=x,\ 1=x+e_i,\ 2=x+e_j,\ 3=x+e_i+e_j\),

\[
                  D=\sigma_1\sigma_2-\sigma_0\sigma_3,
                  \qquad Q^0_{ij}=\tfrac{\beta}{2}D.
 \tag{MI28}
\]

For the diagonal star put
\(s_i^\pm=\sigma_{x\pm e_i}\),
\(p_i=s_i^-s_i^+\), and similarly for j. Then

\[
 \begin{split}
 D_{ij}&=p_i-p_j,\qquad
 Q^0_{ii}-Q^0_{jj}=-\tfrac{\beta}{2}D_{ij},\\
 R_{ij}
 &=\frac{\sigma_x}{2}\left[
   s_i^-+s_i^+-s_j^--s_j^+
   +p_i(s_j^-+s_j^+)-p_j(s_i^-+s_i^+)\right].
 \end{split}
 \tag{MI29}
\]

The second line is the complete expansion of
\(R_{ij}=D_{ij}H_{ij}/2\). It has four degree-two terms and four
degree-four terms, each with coefficient of magnitude one half.
It is spin-even, has support five, and obeys \(|R_{ij}|\le2\).
It remains an independent microscopic record; the present
estimate does not identify it with D.

For either D or \(D_{ij}\), MI27 gives

\[
 |\operatorname{Cov}_{\mu_K}(D,e^{it\Phi_a(f)})|
           \le8\mathfrak M q_a^2 z e^z .
 \tag{MI30}
\]

For the true companion it gives

\[
 |\operatorname{Cov}_{\mu_K}(R_{ij},e^{it\Phi_a(f)})|
           \le\mathfrak M q_a^2(32z^2+56z)e^z .
 \tag{MI31}
\]

The fixed-polynomial version for all three records is MI23.
For a general downward K their actual means need not vanish.
For the original state, and for the specific four-bond deletions
in CF21 and CF24, the corresponding reflection or interchange of
axes makes all these means zero. Thus those particular uncentered
insertions themselves are O(q_a^2), including the companion.

The exact CF restoration rule remains unchanged:
\(D e^{tH_\square}=D\) is scalar for shear, whereas the pair
\((D_{ij},R_{ij})\) mixes by the hyperbolic matrix in CF23.
MI30--MI31 do not compute their relative macroscopic projections
or a common nonzero stress amplitude.

## 8. Comparing actual changed laws and local reweighting

Let K,L both obey MI2, possibly with different finite defect sets.
For a fixed even record h and fixed even-degree product F_a,
subtract MI23 in the two actual laws:

\[
 \begin{split}
 \mu_K(hF_a)-\mu_L(hF_a)
  ={}&[\mu_K(h)-\mu_L(h)]\,\mu_L(F_a)\\
     &+\mu_K(h)[\mu_K(F_a)-\mu_L(F_a)]
       +O_{s,n,\mathbf f,\mathfrak M}
                         (\|h\|_\infty q_a^2).
 \end{split}
 \tag{MI32}
\]

The first term is a genuine microscopic mean difference.
The second can be paid by DS for the actual field laws.
For example if
\(d_K=\sum_e(\beta-K_e)\), \(d_L=\sum_e(\beta-L_e)\),
DS23 and the triangle inequality through the original state give

\[
 |\mu_K(F_a)-\mu_L(F_a)|
       \le C_{n,\mathbf f,\mathfrak M}
                             (\sqrt{d_K}+\sqrt{d_L})q_a .
 \tag{MI33}
\]

For two field legs, DS9 instead gives
\(2\|K-L\|_1\mathfrak M^2q_a^2
\mathcal W(|f|)\mathcal W(|g|)\).
There is no dose factor in the separate bound

\[
 |\mu_K[(h-\mu_Kh)F_a]-
                 \mu_L[(h-\mu_Lh)F_a]|
       \le C_{s,n,\mathbf f,\mathfrak M}\|h\|_\infty q_a^2 .
 \tag{MI34}
\]

This is a centered weak comparison, not a coupling which preserves
every microscopic record across two different Gibbs states.

The local mean cannot be silently discarded even for a fixed-size
defect in the actual NN model. Isolate the plaquette vertex 0 by
deleting its six incident bonds, retaining all other original
bonds. Then
\(\mu_K(\sigma_0\sigma_3)=0\), while the retained path
\(1\!-\!3\!-\!2\) and pair monotonicity give

\[
                  \mu_K(D)\ge(\tanh\beta)^2>0,
                  \qquad \mu(D)=0.
 \tag{MI35}
\]

The two-edge path correlation equals \((\tanh\beta)^2\) by its
finite high-temperature expansion. This is a concrete original
graph witness to the mean term in MI32. It is not an obstruction
to convergence of the normalized field laws.

Finally let r be any nonnegative normalized S-density. The finite
energy argument from Section 3 gives
\(\|r\|_\infty\le p_\beta^{-|S|}\), independently of how large
the underlying local potential is: each record value satisfies
\(\mu_K(\eta)r(\eta)\le1\).
If r is spin-even and \(|S|\le s\), MI23 gives

\[
 \left|E_{r\mu_K}\prod_{j=1}^n\Phi_a(f_j)
              -E_{\mu_K}\prod_{j=1}^n\Phi_a(f_j)\right|
       \le C_{s,n,\mathbf f,\mathfrak M,\beta}q_a^2
       \quad(n\ge2\text{ even}),
 \tag{MI36}
\]

and both odd moments vanish. MI27 gives the corresponding
characteristic estimate with a constant depending on s,beta and
the fixed sources. The local potential may include interactions
which are not ferromagnetic; the proof uses its exact finite
density over the ferromagnetic base, rather than pretending that
the reweighted state itself obeys correlation domination.
For a general, non-even r the odd moments have the MI21 rate q_a,
with the same finite-support qualification.

## 9. Scaling implication and the remaining Ward estimate

For \(b_a=ca^{3-\Delta}\), \(1/2<\Delta<1\), one has
\(q_a=c^{-1}a^\Delta\). MI12--MI16 imply that any fixed finite
record, or a growing record satisfying \(|S_a|a^\Delta\to0\),
has asymptotically independent whole-field law in the specified
joint-coupling sense. If its own marginal and the field law
converge along a common mesh sequence, the joint limit is their
product. This is conditional on MI1 and the asserted marginal
convergences; no unique limiting original field is constructed.

For fixed s and fixed degree, MI23 and MI27 give the stronger
O(a^(2 Delta)) centered even-record rate. In particular all fixed
mixed moments under a fixed-support even local reweighting have
the same limits as in the base state whenever those limits exist.
The stronger exponent is a parity/attachment conclusion for these
observables. It is not a total-variation rate for the field law.

At each stress center the actual record has bounded support, but
the raw stress sum has O(a^-3) centers. Taking absolute values in
MI23 only yields

\[
 \sum_{\text{centers}}|E_a|\,|\operatorname{Cov}_{\mu_K}
                        (h_{\text{center}},F_a)|
       \le C a^{-3}q_a^2
       =C a^{2\Delta-3}.
 \tag{MI37}
\]

This is not a vanishing bound in the target exponent interval.
The same applies to a fixed macroscopic SCT shell before taking
its outer radius to infinity. The angular signed cancellation,
the linked source contact, and a single nonzero Ward coefficient
therefore remain separate unproved estimates.

The following attempted shortcuts have precise limits:

1. A field-distance estimate by itself does not control a
   microscopic insertion. MI12 uses actual pinning and monotone
   spin coupling; MI23 uses a separate finite current identity.
2. Resampling the signs of FK clusters touching S does not by
   itself make a general multi-spin record independent of the
   field. Its conditional expectation can still depend on the
   FK geometry. The pinning mixture in MI13 supplies the correct
   unconditional field marginal for every record.
3. Ordinary pairing before subtracting the local mean leaves
   a zero-cross-pair contribution for an even record. MI18
   removes that product first; only then are two attachments forced.
4. The actual local means can change by order one under finitely
   many deletions, as MI35 shows. Centering is with the mean in
   the law currently used.
5. A graph or source weight selected by a current history is not
   automatically an S-measurable spin density over a downward
   free state. MI16 or MI36 is usable only after that exact
   conditional-law relation has been proved.
6. The record growth cost in MI12 is linear in its size, whereas
   the polynomial constants also grow with Walsh degree. No
   extension to the complete odd sublattice record is asserted.

## 10. Source and collaboration record

The repository AGENTS.md and the owned ENTRY.md, input/problem.md,
and input/README.md were read in full at the stated baseline.
AGENTS2.md was not read. All new writing is confined to this unit;
other units and shared rules were not modified.

Adopted source and actual reading scope:

| Source | Baseline Git blob | Read and used scope |
|---|---|---|
| deletion-stability-response.md | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Full manuscript, DS1--DS35; original-mesh domination, field moment budget, fixed Hilbert envelope and fixed-mesh limit are used |
| current-fusion-response.md | bd902462ce68d91e63f4829f3084a753d159d99c | Full manuscript, CF1--CF30; actual D,R and their precise local restoration laws are used |
| moment-transfer.md | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | Full manuscript; M10--M15 finite currents, repeated-label recursion/pairing and absolute tails, plus M18's small-mesh qualification |
| ward-matching-response.md | e1ae97ef5265ca174a2da040232b3f767c233050 | Full Section 1, WM2--WM8; same-mesh attachment budget. Other sections were searched by heading/keyword only, not newly audited |
| metric-field-response.md | 213ddc8b5eb45e221fd80f66b72fd02bd4433c45 | Opening and Section 1 through MF5, and complete Section 6; comparison of scope only, no further theorem is adopted |

The initial filename and text screen also covered local prediction,
metric-source, retained-record and response files inside the owned
unit. It found earlier conditional-innovation statements and
microscopic information retention. Those are not the present
finite-record pinning/independence theorem. A screen is not a
full reading of those manuscripts and supplies no extra premise.

[S1] M. Aizenman and H. Duminil-Copin,
*Marginal triviality of the scaling limits of critical 4D Ising and
phi4 models*, author PDF dated **18 June 2020**,
https://www.ihes.fr/~duminil/publi/20194dising.pdf .
The cover and all of Sections 2.1--2.2 were read directly.
The classical finite switching statement (2.6) and source
allocation ratio (2.7) are the provenance for MI17--MI18.
The finite labeled-copy proof is supplied in Section 4.
No four-dimensional decay, continuum triviality result, or
infinite-volume current-event continuity theorem is adopted.

Root was informed of the pinning route and then of the
two-attachment centered channel before the draft. The source-exterior
branch was assigned the distinct problem of conditional current
weights, and root is investigating upward-coupling comparison.
There is no source-exterior or upward-coupling result assumed here.
The completed nonauthor review independently reconstructed the
full argument after that coordination. It is not described as
blind collaboration.

No old checker was run, and no numerical evidence is used.
The new assertions are the pinning/record coupling, its original
mesh budget, the centered even-record diagram estimate and its
characteristic sum, and their stated actual-record consequences.
