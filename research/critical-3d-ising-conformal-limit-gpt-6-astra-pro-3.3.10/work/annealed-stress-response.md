# 正最近邻耦合的有限随机化，精确实现同一 raw 应力倾斜

Unit **Ising 3.3.10**, batch 10. Author: **/root (Lacia)**.
Date: 2026-10-09. Fixed read baseline:
**a5e4a5118f81f0ed28e674a1a84bed1549aa22c9**.

**Status:** AS1--AS33 and the entire manuscript passed the
[full nonauthor review](review-annealed-stress-response.md) by
/root/bond_ward. Root read the complete 341-line review and its
independent reconstructions. Two source-label corrections were made
and exactly read back; no formula or mathematical estimate changed.
The corrected reviewed body was de9e8458e4474b2b1e783eb9bc68107f4551fad9;
this final update records only the review status and provenance.
No common nonzero Ward amplitude, field scaling limit, or finite
conformal covariance is asserted.

## 1. Result and the physical law being represented

Let \(\mu=\mu^f_{\beta_c}\) be the original zero-field, unit-NN Ising
state, and write \(\beta=\beta_c>0\). At every real mesh \(a>0\), use
exactly the tensor in CW1 and WM9:
\[
\begin{split}
 Q^0_{ii}(x)&=\frac{\beta}{2}
       (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
 Q^0_{ij}(x+(e_i+e_j)/2)&=\frac{\beta}{2}
       (\sigma_{x+e_i}\sigma_{x+e_j}
                    -\sigma_x\sigma_{x+e_i+e_j}),\quad i<j .
\end{split}
\tag{AS1}
\]
The finite coefficient array \(E\) has diagonal trace zero at every
vertex. The contraction is
\[
 T_a^0(E)=\sum_x\sum_i E_{ii}(ax)Q^0_{ii}(x)
 +2\sum_x\sum_{i<j}E_{ij}(a(x+(e_i+e_j)/2))
                      Q^0_{ij}(x+(e_i+e_j)/2).
\tag{AS2}
\]
There is **no \(a^3\)** in AS2. The argument allows arbitrary real finite
arrays, so sampled smooth strains and the original/corrected SCT shell
arrays are included without replacing their centers.

We construct a finite auxiliary coupling experiment whose spin marginal
is exactly
\[
 \mu_{a,s}^{E}(d\sigma)
   =\frac{e^{sT_a^0(E)(\sigma)}}{\mu(e^{sT_a^0(E)})}\,
       \mu(d\sigma).
\tag{AS3}
\]
For each fixed auxiliary outcome, the spin interaction remains on the
original NN edges, with every coupling in
\[
                   [\,\beta/2,\,3\beta/2\,].
\tag{AS4}
\]
The allowed interval is \(|s|\max_b|w_b|\le\delta_\beta\), where the
weights \(w_b\) are the actual stress coefficients defined below and
\[
 t=\beta/16,\qquad \kappa=\tanh t,\qquad
                    \delta_\beta=\kappa^2/8 .
\tag{AS5}
\]
It is independent of the number of active blocks and of \(a\). This
finite, positive-coupling realization is the new conclusion. No field
moment assumption, critical exponent, or continuum regularity is used.

The experiment is **annealed**: the coupling variables and spins have
one normalized joint Gibbs law. It is not an average of normalized
spin laws with an unchanged, externally fixed coupling distribution.
At \(s=0\) the spin marginal is exactly \(\mu\). Individual conditional
coupling configurations are not claimed to be critical or to have the
same scaling limit. At \(s\ne0\), AS3 is an auxiliary response family,
not a replacement for the original model in the problem.

## 2. The exact two-valued noise transform

For a finite block of \(m\) distinct NN edges let
\(\tau_j=\sigma_{e_j^-}\sigma_{e_j^+}\), and let
\(\varepsilon_1,\ldots,\varepsilon_m\) be independent uniform signs.
For every subset \(A\subset[m]\),
\[
 2^{-m}\sum_{\varepsilon}
 \varepsilon_A\exp\!\left(t\sum_{j=1}^m\varepsilon_j\tau_j\right)
       =(\cosh t)^m\kappa^{|A|}\tau_A .
\tag{AS6}
\]
Here empty products equal one. This is a product of the elementary
identities
\(\frac12\sum_{\varepsilon=\pm1}e^{t\varepsilon\tau}=\cosh t\)
and
\(\frac12\sum_{\varepsilon=\pm1}\varepsilon e^{t\varepsilon\tau}
 =\tau\sinh t\).
It holds for every spin configuration; no probabilistic inequality is
being applied to the bond products.

Consequently, for every multilinear polynomial \(P(\tau)\), replace
each coefficient of \(\tau_A\) by the coefficient of
\(\kappa^{-|A|}\varepsilon_A\). The resulting polynomial
\(\mathcal N_\kappa^{-1}P\) satisfies
\[
 E_{\varepsilon}\!\left[
       \frac{e^{t\varepsilon\cdot\tau}}{(\cosh t)^m}
       \mathcal N_\kappa^{-1}P(\varepsilon)\right]=P(\tau).
\tag{AS7}
\]
This inverse is unique on the full bond cube because all
\(\kappa^{|A|}\) are nonzero. Our blocks are trees, so every assignment
of their \(m\) bond signs is attained by a spin configuration; uniqueness
therefore also holds for the actual blocks used below.

## 3. Two actual tensor blocks and positive finite weights

### 3.1 Vertex diagonal differences

For \(i=1,2\), at vertex \(x\), put
\[
 A=\sigma_{x-e_3}\sigma_{x+e_3},\quad
 B=\sigma_{x-e_i}\sigma_{x+e_i},\quad
 q_{x,i}^{\mathrm d}=(A-B)/2 .
\tag{AS8}
\]
Use the four NN edges joining \(x\) to
\(x-e_3,x+e_3,x-e_i,x+e_i\), in that order. Then
\(A=\tau_1\tau_2\), \(B=\tau_3\tau_4\), and
\[
       Q^0_{ii}(x)-Q^0_{33}(x)=\beta q_{x,i}^{\mathrm d}.
\tag{AS9}
\]
All four endpoints are distinct. The block is the actual four-arm
tree through \(x\), and its physical center is \(ax\).

### 3.2 Plaquette off-diagonal entries

For \(i<j\), label the actual plaquette vertices
\(u=x,\ v=x+e_i,\ w=x+e_j,\ z=x+e_i+e_j\).
Use the three edges
\[
       e_1=uv,\qquad e_2=uw,\qquad e_3=vz .
\tag{AS10}
\]
Set
\[
 A=\sigma_v\sigma_w=\tau_1\tau_2,\quad
 B=\sigma_u\sigma_z=\tau_1\tau_3,\quad
 q_{x,ij}^{\mathrm o}=(A-B)/2 .
\tag{AS11}
\]
Thus \(AB=\tau_2\tau_3\) and
\(Q^0_{ij}=\beta q_{x,ij}^{\mathrm o}\). The center remains
\(a(x+(e_i+e_j)/2)\). The missing fourth edge of the plaquette still
has its original coupling; no physical edge is deleted.

Both kinds have \(q=(A-B)/2\in\{-1,0,1\}\) and
\(q^2=(1-AB)/2\). Hence the finite identity
\[
 e^{hq}
  =\frac{1+\cosh h}{2}
       +\frac{\sinh h}{2}(A-B)
       -\frac{\cosh h-1}{2}AB
\tag{AS12}
\]
holds without a Taylor remainder.

Let \(\ell=4\) for a diagonal block and \(\ell=2\) for a plaquette
block. Write \(A_\varepsilon,B_\varepsilon\) for the two respective
quadratic sign monomials, and
\(C_\varepsilon=A_\varepsilon B_\varepsilon\) reduced using
\(\varepsilon_j^2=1\). Define
\[
 L_h^{(\ell)}(\varepsilon)
 =\frac{1+\cosh h}{2}
 +\frac{\sinh h}{2\kappa^2}(A_\varepsilon-B_\varepsilon)
 -\frac{\cosh h-1}{2\kappa^\ell}C_\varepsilon .
\tag{AS13}
\]
AS6 and AS12 give exactly
\[
 E_\varepsilon\!\left[
     \frac{e^{t\varepsilon\cdot\tau}}{(\cosh t)^m}
                    L_h^{(\ell)}(\varepsilon)\right]=e^{hq}.
\tag{AS14}
\]
The extra \(\cosh h-1\) terms are required finite-parameter terms.
For the diagonal block, omitting the degree-four noise monomial
cannot give AS14 for \(h\ne0\), by uniqueness in AS7.
This is a statement about this exact noise transform, not about every
possible representation of the same spin response.

### 3.3 A uniform positivity interval

For \(|h|\le\delta_\beta=\kappa^2/8<1\), elementary calculus gives
\(|\sinh h|\le2|h|\) and \(0\le\cosh h-1\le h^2\). Since
\(\ell\le4\) and \(0<\kappa<1\),
\[
 \begin{split}
 |L_h^{(\ell)}-1|
 &\le\frac{|\sinh h|}{\kappa^2}
       +\frac{\cosh h-1}{2}(1+\kappa^{-\ell})\\
 &\le\frac14+\frac{\kappa^4+1}{128}
                <\frac{17}{64}<\frac12 .
 \end{split}
\tag{AS15}
\]
In particular \(1/2<L_h^{(\ell)}<3/2\).
There are no signed prior probabilities.

The uniform-sign mean is
\[
               M_h=E_\varepsilon L_h^{(\ell)}
                    =(1+\cosh h)/2 .
\tag{AS16}
\]
Thus \(L_h^{(\ell)}/M_h\) is a genuine strictly positive probability
density relative to uniform signs. Each individual sign remains
uniform: AS13 contains only even monomials, and multiplying it by one
sign leaves nonconstant monomials. This holds for each sign separately,
not just for the average of the block signs.

## 4. Finite overlap and positive physical couplings

Use two diagonal blocks \(b=(x,i,\mathrm d)\), \(i=1,2\), and three
plaquette blocks \(b=(x,ij,\mathrm o)\), \(i<j\), retaining only nonzero
weights. Assign
\[
 w_{x,i}^{\mathrm d}=\beta E_{ii}(ax),\qquad
 w_{x,ij}^{\mathrm o}
       =2\beta E_{ij}(a(x+(e_i+e_j)/2)).
\tag{AS17}
\]
Pointwise diagonal trace zero and AS9 give
\[
                         T_a^0(E)=\sum_b w_bq_b .
\tag{AS18}
\]
No diagonal scalar or off-diagonal factor of two has been lost.

For every block use a distinct copy of all its noise signs, even when
two blocks contain the same physical edge. The number \(D_e\) of block
copies using a fixed physical edge satisfies
\[
                         D_e\le8 .
\tag{AS19}
\]
Here is an explicit count for the specified trees. An edge in direction
1 or 2 belongs to at most two diagonal blocks, one at each endpoint;
an edge in direction 3 belongs to at most four diagonal blocks, because
both diagonal differences use direction 3. In an \(i<j\) plaquette
tree, a direction \(i\) edge is used once per such pair, whereas a
direction \(j\) edge can be either \(uw\) or \(vz\), and is used at
most twice. The respective off-diagonal counts for directions
1,2,3 are \(2,3,4\). The total bounds are \(4,5,8\).
Deleting inactive blocks only decreases these counts. This count is
local, independent of support size and mesh.

At any noise outcome define the actual NN coupling
\[
             J_e(\varepsilon)
                 =\beta+t\sum_{b:e\in b}\varepsilon_{b,e}.
\tag{AS20}
\]
With \(t=\beta/16\), AS19 proves AS4. All other edges retain coupling
\(\beta\). No long edge, imaginary coupling, or negative interaction
is used in a conditional spin experiment.

## 5. The joint law and its exact spin marginal

Let \(\mathcal B\) be the finite active block set and \(m_b\) its
block sizes. Define a joint measure by the density
\[
 \begin{split}
 \Pi_{a,s}(d\sigma,d\varepsilon)
  =\frac{\mu(d\sigma)}{\mathcal Z_{a,s}}
       \prod_{b\in\mathcal B}
   \left[
      2^{-m_b}\,
      \frac{\exp(t\sum_{e\in b}\varepsilon_{b,e}\tau_e)}
                         {(\cosh t)^{m_b}}
      L^{(\ell_b)}_{s w_b}(\varepsilon_b)
   \right].
 \end{split}
\tag{AS21}
\]
Assume \(|s|\max_b|w_b|\le\delta_\beta\). This density is positive.
At each fixed \(a\) it is finite and integrable, because there are
finitely many bounded terms. Integrating the block noises independently
at fixed \(\sigma\), even when their physical edges overlap, gives
\[
           \mathcal Z_{a,s}=\mu(e^{sT_a^0(E)}),
       \qquad \Pi_{a,s}|_\sigma=\mu_{a,s}^{E}.
\tag{AS22}
\]
This proves the claimed representation.

The construction can first be made in a finite free box containing
all the blocks and their edges. At a fixed \(a\), the perturbation is
a bounded function of finitely many spins. The defining free-state
limit therefore passes through numerator and denominator, whose
denominator is strictly positive. The same argument constructs the
conditional free state with couplings AS20; no uniqueness theorem
for arbitrary disordered infinite-volume states is invoked.

For precision about the word annealed, let \(\pi_{a,s}\) be the product
noise prior with block densities \(L_{s w_b}^{(\ell_b)}/M_{s w_b}\).
For a fixed noise outcome put
\[
 Z_\mu(\varepsilon)
    =\mu\exp\!\left(t\sum_{b,e\in b}
                         \varepsilon_{b,e}\tau_e\right).
\tag{AS23}
\]
Then the actual noise marginal in the joint law is proportional to
\(\pi_{a,s}(d\varepsilon)Z_\mu(\varepsilon)\). Conditional on that
outcome, the spin law is
\[
 \frac{\exp(t\sum_{b,e\in b}\varepsilon_{b,e}\tau_e)}
                                      {Z_\mu(\varepsilon)}\,\mu .
\tag{AS24}
\]
The product of those two laws yields AS21 after normalization. Replacing
the noise marginal by \(\pi_{a,s}\) in AS24 is a different experiment
and does not have the asserted spin marginal.

Although the prior correlations between edges change with \(s\), every
single physical edge has exactly the same prior coupling distribution
at all allowed \(s\). Indeed, each of its block signs remains uniform
by AS16 and copies from different blocks are independent in the
product prior. Consequently the prior law of
\(\beta+t\sum_{k=1}^{D_e}\varepsilon_k\), its mean \(\beta\), and all
its one-edge moments stay unchanged. The spin marginal changes through
correlations between those coupling variables. This statement concerns
the specified prior, not the partition-function-biased noise marginal.

## 6. Exact response, source insertions, and unchanged Ward obligation

For every bounded spin observable \(F\), and at a fixed \(a\),
\[
 \frac{d}{ds}\mu_{a,s}^{E}(F)
          =\operatorname{Cov}_{\mu_{a,s}^{E}}
                          (T_a^0(E),F).
\tag{AS25}
\]
The same identity holds for fixed products of
\(\Phi_a(f)=b_a\sum_xf(ax)\sigma_x\) with Schwartz \(f\), since their
fixed-\(a\) sums have deterministic absolute bounds. No uniform moment
or derivative passage in \(a\) is inferred from that elementary fact.

Cubic symmetry of the original free state gives \(\mu q_b=0\) for
every block. Hence \(\mu T_a^0(E)=0\), and for any such source product
\[
       \left.\frac{d}{ds}\mu_{a,s}^{E}(F)\right|_{s=0}
                            =\mu[T_a^0(E)F].
\tag{AS26}
\]
In particular, with the WM same-mesh M0 premise, AS26 and the already
proved WM17--WM20 identity and estimate identify the two-leg response as
\[
 \left.\frac{d}{ds}
       \mu_{a,s}^{E}[\Phi_a(f)\Phi_a(g)]\right|_{s=0}
  =\langle E,\mathfrak C_a(f,g)\rangle_a
       +O(\mathfrak M^2a^5/b_a^2)
\tag{AS27}
\]
for fixed common compact bounded arrays \(E\). This is an exact
positive-NN operational realization of that angular response; AS27
does not supply a new bound on its same-block term.

For \(E=\mathcal C(v)\), the original outstanding requirement remains
\[
 \begin{split}
 Z_T\,\mu\!\left[T_a^0(\mathcal C(v))
                    \prod_{j=1}^n\Phi_a(f_j)\right]
 +\sum_{j=1}^n\mu\!\left[
       \Phi_a(L_v^\Delta f_j)\prod_{k\ne j}\Phi_a(f_k)\right]
                                     \longrightarrow0
 \end{split}
\tag{AS28}
\]
with one common finite nonzero \(Z_T\), on the required meshes and for
all specified tests. In field-theory language, AS21 supplies a finite
microscopic source for the same tensor; it does not establish its
renormalized translation or Weyl normalization. A coordinate pullback
of the spin sources is not part of AS21.

For a fixed compact \(v\), \(\max|w_b|\le C_{\beta,v}\), so AS21 gives
one interval independent of \(a\). For the original/corrected SCT
shell of fixed radius \(R\), the known coefficient bound is
\(\max|w_b|\le C\beta|p|R\) for \(a\le R/100\). Thus this construction
has an interval of size at least \(c_{\beta,\chi}/(|p|R)\), uniformly
in those meshes. It does not give a radius-independent interval for
the cutoff SCT vector field, and does not interchange the mesh and
shell-radius limits. The signed same-block shell estimate remains.

## 7. The auxiliary score keeps an extensive conditional contact

The representation does not make the tensor response small through
an auxiliary fluctuation argument. The exact score shows why.
At \(s=0\), AS21 has spin marginal \(\mu\); given the spins, every
noise sign, including distinct copies on the same edge, is independent,
with
\[
  \Pi_{a,0}(\varepsilon_{b,e}=\eta\mid\sigma)
              =\frac{e^{t\eta\tau_e}}{2\cosh t},
       \qquad E[\varepsilon_{b,e}\mid\sigma]=\kappa\tau_e .
\tag{AS29}
\]
Put \(q_b^\varepsilon=(A_{\varepsilon_b}
                                  -B_{\varepsilon_b})/2\).
Differentiating the normalized joint density and using \(\mu T=0\),
\[
 \mathcal S_a(\varepsilon)
   :=\left.\partial_s\log\Pi_{a,s}\right|_{s=0}
        =\sum_b w_b\kappa^{-2}q_b^\varepsilon,\qquad
               E[\mathcal S_a\mid\sigma]=T_a^0(E).
\tag{AS30}
\]
The innovation \(\mathcal S_a-T_a^0(E)\) has exactly zero pairing with
every integrable spin observable, with no mesh error.

For a diagonal block the four noise signs are independent conditionally,
and direct squaring gives
\[
 \operatorname{Var}(\kappa^{-2}q_b^\varepsilon\mid\sigma)
                        =\frac{\kappa^{-4}-1}{2}.
\tag{AS31}
\]
For a plaquette block, write \(P=\tau_2\tau_3=AB\in\{\pm1\}\).
The two quadratic noise monomials share \(\varepsilon_1\), so
\[
 \begin{split}
 \operatorname{Var}(\kappa^{-2}q_b^\varepsilon\mid\sigma)
 &=\frac{1-\kappa^2P}{2\kappa^4}-\frac{1-P}{2}\\
 &\ge\frac{1-\kappa^2}{2\kappa^4}>0 .
 \end{split}
\tag{AS32}
\]
Conditional independence of different blocks makes all conditional
cross-covariances vanish, even for shared physical edges. The total
variance decomposition is therefore
\[
 \begin{split}
 \operatorname{Var}_{\Pi_{a,0}}(\mathcal S_a)
 &=\operatorname{Var}_\mu(T_a^0(E))
       +\sum_b w_b^2 E_\mu
           \operatorname{Var}(\kappa^{-2}q_b^\varepsilon\mid\sigma)\\
 &\ge\operatorname{Var}_\mu(T_a^0(E))
             +\frac{1-\kappa^2}{2\kappa^4}\sum_b w_b^2 .
 \end{split}
\tag{AS33}
\]
For a fixed nonzero continuous compact tracefree tensor,
the last sum has order \(a^{-3}\) as \(a\to0\). It uses the ordinary
Riemann sum of the nonzero squared coefficients in AS17; no Ising
scaling assumption enters. If a tensor array varies arbitrarily with
mesh, AS33 retains the displayed actual sum instead.

This is a lower bound on the auxiliary joint Fisher information.
It is not a lower bound on a macroscopic field response or a proof
that a finite field transformation differs from a conformal map.
Data processing only bounds the spin Fisher information above by
the joint Fisher information. It does not transfer the strictly
positive conditional contact to the spin field.

## 8. What failed, what changed, and the next estimate

An initial construction averaged two correlated edge kicks to obtain
an exact factor \(1+r q\), with \(r=\tanh^2t\).
Multiplying many such factors gives a deterministic logarithmic error
of order \(\sum_b r_b^2\). For a dense fixed physical profile that
cost grows like \(a^{-3}\); simply repeating smaller kicks also permits
the accumulated coupling on a shared edge to cross zero. That route
does not produce a mesh-uniform finite positive-coupling flow.

AS13 replaces that approximation by the finite inverse noise transform,
and AS19 uses finitely many local copies per edge. The exact
\(\cosh h-1\) terms pay the nonlinear correction locally. The result
therefore realizes AS3 without either error or growing congestion.
It does not use a new high-temperature phase, weak-disorder
approximation, or a guessed continuum stress action.

Three later estimates remain distinct:

1. Estimate the original signed angular current/parity response in
   AS27 and obtain the common amplitude in AS28.
2. Compare the finite source family AS3 to a genuine coordinate
   deformation, or otherwise prove the Ward hierarchy under the
   original state. Positive NN realizability alone makes no such
   identification.
3. Pay the same-block signed SCT shell with the mesh-first, radius-second
   order. Positivity of the individual conditional couplings cannot
   delete the signed angular subtraction or the noise
   partition-function bias.

In particular, one cannot apply the original critical M0 budget
uniformly to every conditional model in AS24 merely because all
couplings are positive. The allowed interval AS4 includes noncritical
couplings. Nor does a mixture of ferromagnetic conditional laws
automatically inherit every nonlinear connected-cumulant inequality.

The fixed pure-power normalization, all-real-mesh uniqueness, all
Schwartz mixed moments, non-Gaussianity, scalar OS including clustering,
smooth separated kernels and the complete finite-admissible Möbius
group remain the target of the original problem.

## 9. Provenance and audit scope

- Fully reread the required ENTRY, input/problem and input/README and
  AGENTS at the fixed batch-10 baseline; AGENTS2 was not read.
- AS1--AS2 and the geometric coefficient conventions are the owned
  CW1--CW5 and WM definitions, not a substitute tensor. Root read
  CW's opening through CW7 in this batch and reuses the previously
  fully reviewed proof; no claim of a new full rereview is made.
- The owned WM same-mesh box lemma and angular/Wick split are used
  only in AS27, with their stated M0 and sufficiently-small-original-mesh
  scope. The representation AS6--AS26 and score AS29--AS33 do not
  depend on them.
- The simultaneous BW author reported the exact deterministic NN
  Hessian/four-quadrant representation. This prompted a complementary
  positive annealed construction here. BW's derivation is not used
  as a premise for AS6--AS33; the distinction and possible edge
  congestion failure were discussed before writing this proof.
- A literature screen opened M. F. Thorpe and D. Beeman,
  *Thermodynamics of an Ising model with random exchange interactions*,
  Phys. Rev. B **14** (1976), 188,
  DOI [10.1103/PhysRevB.14.188](https://doi.org/10.1103/PhysRevB.14.188).
  Only publisher metadata and abstract were read; the article body
  was access-restricted. The general idea of annealed random
  interactions is classical and is not claimed as new. No theorem
  from that unread body is used.
- AS6 is proved from the two-value identity here. All stated positivity,
  local inverse weights, overlap counts, physical-law normalization
  and Fisher terms are explicit derivations for the actual AS1 tensor.
  No Monte Carlo or finite numerical experiment is used as a proof.
