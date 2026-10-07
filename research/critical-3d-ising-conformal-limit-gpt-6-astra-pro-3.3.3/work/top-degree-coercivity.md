# A uniform finite Ising lower bound for the cubic Schur complement

2026-10-07, Ising 3.3.3. TC1–TC19 have passed a
[complete non-author review](review-top-degree-coercivity.md).
This finite-model result supplies the highest-degree stability input
for sparse cubic prediction; the complete projection limit remains open.
The companion [actual critical-plane result RG](critical-plane-raw-gram.md)
tests the stronger raw Gram claim in the prescribed three-dimensional model.

## 1. Statement and the distinction from a full Gram lower bound

Let \(H\) be a finite graph of maximum degree at most \(D\). Its Ising
couplings satisfy \(0\le J_e\le J_*\), there is no external field, and
the boundary is free. Let \(B\subset V(H)\) be any deterministic
observed set. For real coefficients consider the canonical multilinear
polynomial
\[
 P(\sigma)=P_{\le2}(\sigma_B)+
       \sum_{\substack{S\subset B\\|S|=3}}b_S\sigma_S,\qquad
 \sigma_S=\prod_{i\in S}\sigma_i.
 \tag{TC1}
\]
The lower polynomial is arbitrary and has degree at most two. In
particular, the intended odd case has \(P_{\le2}=\sum_i a_i\sigma_i\).
Repeated spin labels have already been reduced using \(\sigma_i^2=1\).

For every \(\theta\in(0,1)\), put
\[
 \gamma=e^{-6DJ_*},\qquad
 c_3=\gamma^3\theta^3(1-\theta)^{3D}>0.
 \tag{TC2}
\]
Then
\[
 \boxed{\quad E_H P^2\ge
        c_3\sum_{\substack{S\subset B\\|S|=3}}b_S^2.\quad}
 \tag{TC3}
\]
The constant is independent of \(H,B\), their sizes, the locations or
mutual adjacency of the triples, and the coefficients of \(P_{\le2}\).
For the actual nearest-neighbor critical boxes one may take
\(D=6,J_*=\beta_c,\theta=1/2\), giving the explicit sufficient constant
\[
 c_3=2^{-21}e^{-108\beta_c}.
 \tag{TC4}
\]
No sharpness of this small constant is intended.

For each fixed finite observed set and fixed coefficients, free-box
exhaustion passes TC3 to the prescribed infinite critical free state:
only finitely many spin moments occur, and the same constant holds
in every outer box. In the sparse observation application this
passage is made at each fixed mesh before the observed set grows.

TC3 remains true after taking the infimum over all lower-degree
coefficients. It does **not** give a uniform lower bound by the sum
of squares of both the cubic and the linear coefficients. Section 5
provides an exact fixed-coupling counterexample to that stronger claim.

## 2. A small conditional block: the highest-degree quotient

First fix a subset \(I\subset B\) whose induced connected components
\(C_1,\ldots,C_m\) all have size at most three. Condition on every spin
outside \(I\). There are no edges between two different \(C_j\), so
their conditional laws are independent.

For a component \(C\) of size \(s\le3\), the conditional density
relative to its uniform spin law \(\nu_C\) is proportional to
\[
 \exp\!\left(\sum_{ij\in E(C)}J_{ij}\sigma_i\sigma_j+
                   \sum_{i\in C}h_i\sigma_i\right),
 \qquad h_i=\sum_{\substack{j\notin I\\j\sim i}}J_{ij}\sigma_j.
\]
The absolute value of the exponent is at most \(sDJ_*\):
every internal or incident exterior edge is counted no more than
in the degree sum \(sD\). Consequently its normalized conditional
density satisfies
\[
 \frac{d\mu_C^{\mathrm{out}}}{d\nu_C}
 \ge e^{-2sDJ_*}\ge\gamma
 \quad\text{for every exterior spin configuration}.
 \tag{TC5}
\]
This bound is uniform even though the conditional fields have mixed
signs. It uses their finite bound, rather than a ferromagnetic
correlation inequality at those fields.

Let \(V_{C,r}\) be the span of the Walsh monomials of degrees at most
\(r\), in \(L^2(\mu_C^{\mathrm{out}})\). Put
\[
 W_{C,0}=V_{C,0},\qquad
 W_{C,r}=V_{C,r}\ominus V_{C,r-1}\quad(1\le r\le |C|).
\]
All conditional atoms are positive, so these spaces have their usual
dimensions. For \(|A|=r\), let \(q_{C,A}\) be the orthogonal projection
of \(\sigma_A\) onto \(W_{C,r}\).

For any real coefficients \((d_A)_{|A|=r}\), the distance to the
lower-degree space satisfies
\[
\begin{split}
 \left\|\sum_{|A|=r}d_Aq_{C,A}\right\|_{\mu_C^{\mathrm{out}}}^2
 &=\inf_{\ell\in V_{C,r-1}}
       \left\|\sum_{|A|=r}d_A\sigma_A+\ell\right\|_{\mu_C^{\mathrm{out}}}^2\\
 &\ge\gamma\inf_{\ell\in V_{C,r-1}}
       \left\|\sum_{|A|=r}d_A\sigma_A+\ell\right\|_{\nu_C}^2\\
 &=\gamma\sum_{|A|=r}d_A^2.
\end{split}
\tag{TC6}
\]
The last equality is uniform-law Walsh orthogonality. Therefore the
Gram matrix of the degree-\(r\) quotient vectors is at least
\(\gamma I\). A constant block factor has norm one.

## 3. Tensor projection and the random block cover

For the fixed \(I\) and fixed exterior, the conditional Hilbert space
is the tensor product of the block spaces. For each allocation
\(\mathbf r=(r_1,\ldots,r_m)\), with
\(0\le r_j\le|C_j|\) and \(\sum_jr_j=3\), consider
\[
 W_{\mathbf r}=\bigotimes_{j=1}^m W_{C_j,r_j}.
 \tag{TC7}
\]
Distinct allocations give orthogonal subspaces: if two allocations
differ, at least one block has orthogonal different-degree factors.

Every monomial of total degree less than three in the spins of \(I\)
has zero projection onto every \(W_{\mathbf r}\). Conditioning the
original TC1 on exterior spins turns each monomial involving any
exterior variable into such a lower-inside-degree monomial.
Its resulting coefficient can depend on the exterior configuration,
but the orthogonality still eliminates it.

The only surviving terms come from triples \(S\subset I\). Their
coefficients remain exactly the deterministic \(b_S\). A triple with
block counts \(s_j=|S\cap C_j|\) contributes only to
\(\mathbf r=\mathbf s\): projection onto a block degree \(r_j>s_j\)
is zero, and equality of both total degrees forces every count to
match. Its projected vector is
\[
 \bigotimes_{j:s_j>0}q_{C_j,S\cap C_j},
\]
with constant factors on all other blocks.

For a fixed allocation the Gram matrix is a tensor product of the
local quotient Gram matrices from TC6. There are at most three
occupied blocks, so it is bounded below by \(\gamma^3 I\). Summing
the orthogonal allocations and using that an orthogonal projection
cannot increase a norm gives, for every exterior configuration,
\[
 E_H[P^2\mid \sigma_{V(H)\setminus I}]
 \ge \gamma^3
       \sum_{\substack{S\subset I\\|S|=3}}b_S^2.
 \tag{TC8}
\]
This is a bound for the whole polynomial, allowing cancellations by
all lower terms. It does not discard those terms by a positivity
assumption on their coefficients.

Now choose each vertex of \(B\) independently with probability
\(\theta\), using an auxiliary random set independent of all spins.
Let \(I\) consist of the selected connected components having at most
three vertices; discard every larger selected component. This \(I\)
has the required block structure.

For any fixed triple \(S\subset B\), the event
\[
 \{\text{all three vertices of }S\text{ are selected, and every
 neighbor of }S\text{ in }B\setminus S\text{ is unselected}\}
 \tag{TC9}
\]
ensures \(S\subset I\). Each selected component touching \(S\) is
then contained in \(S\), whether the three vertices are mutually
adjacent, partly adjacent, or widely separated. The event has
probability
\[
 \theta^3(1-\theta)^{|N_B(S)\setminus S|}
 \ge\theta^3(1-\theta)^{3D}.
 \tag{TC10}
\]
Average TC8 first over the actual spin exterior and then over this
auxiliary selection. The left side remains \(E_H P^2\); TC10 gives
exactly TC3.

If the observed set \(B\) is itself an independent random mask and
the polynomial coefficients depend on \(B\), apply TC3 conditionally
on that complete mask and then average. The coefficients must not
depend additionally on the inside spin values: such dependence
would not be the stated fixed-degree polynomial class. The auxiliary
block selection is separate from the actual observation experiment.

## 4. Exact cubic Schur consequence

Return to the odd polynomial space generated by the linear features
\(\sigma_i\), \(i\in B\), and the cubic features \(T_S=\sigma_S\),
\(|S|=3\). Write their zero-field Gram matrix as
\[
 \begin{pmatrix}G_B&K_B\\K_B^T&H_B\end{pmatrix},\qquad
 (K_B)_{i,S}=E_H[\sigma_i\sigma_S].
 \tag{TC11}
\]
The finite Ising law has full support, so \(G_B\) is invertible.
In the actual nearest-neighbor boxes its inverse also has the
uniform bound from LP10 and SM11.

For any cubic coefficient vector \(b\), completing the square over
all linear coefficients gives
\[
 b^T\mathsf S_B b
 :=b^T(H_B-K_B^TG_B^{-1}K_B)b
 =\inf_a E_H(a^T\sigma_B+b^TT)^2
 \ge c_3\|b\|^2.
 \tag{TC12}
\]
Thus the complete cubic Schur complement, after eliminating the
entire observed linear space, is uniformly positive. This includes
triples with nearest-neighbor sites and does not presume a separated
macroscopic support.

For a centered target \(X\), let
\[
 F_B=E[X\sigma_B],\qquad A_B=E[XT],\qquad
 d_B=A_B-K_B^TG_B^{-1}F_B.
\]
Its complete odd degree-at-most-three projection energy is exactly
\[
 \mathcal Q_{\le3,B}
 =F_B^TG_B^{-1}F_B+d_B^T\mathsf S_B^{-1}d_B.
 \tag{TC13}
\]
Given cubic trial coefficients \(t\), use the linear adjustment
\[
 P_t=t^TT+\sigma_B^TG_B^{-1}(F_B-K_Bt).
\]
Then its gap from the full cubic optimum is
\[
\begin{split}
 \mathcal Q_{\le3,B}-[2E(XP_t)-E P_t^2]
 &=(d_B-\mathsf S_Bt)^T\mathsf S_B^{-1}
                         (d_B-\mathsf S_Bt)\\
 &\le c_3^{-1}\|d_B-\mathsf S_Bt\|^2.
\end{split}
\tag{TC14}
\]
This is the exact finite residual interface available for a possible
sparse quadrature argument. The linear adjustment depends on the
whole mask and on the actual fourth moments in \(K_B\); it has not
yet been identified with a fixed continuum predictor.

## 5. Why full raw Gram coercivity is false

Take the free path on vertices \(0,1,\ldots,2m\), with every edge
coupling equal to the same fixed \(K>0\), and let \(t=\tanh K\).
The change of variables from spins to
\(\sigma_0\) and edge bonds
\(\tau_j=\sigma_{j-1}\sigma_j\) shows that the \(\tau_j\) are
independent with mean \(t\), independently of the fair \(\sigma_0\).

For the canonical odd degree-three polynomial
\[
 P_m=\sigma_0\left(\frac1m\sum_{j=1}^m\tau_{2j}-t\right)
 =\frac1m\sum_{j=1}^m\sigma_0\sigma_{2j-1}\sigma_{2j}
       -t\sigma_0,
 \tag{TC15}
\]
all cubic labels are distinct, and
\[
 E P_m^2=\frac{1-t^2}{m},\qquad
 \sum_i a_i^2=t^2,\qquad
 \sum_{|S|=3}b_S^2=\frac1m.
 \tag{TC16}
\]
The norm tends to zero while its linear coefficient norm stays
positive. Hence no graph-size-independent lower bound by
\(\sum_i a_i^2+\sum_Sb_S^2\) can hold, even on connected
degree-two graphs with one fixed positive coupling.

TC3 is consistent with this example: it only controls the top
coefficient norm after allowing lower-degree cancellation.
The free path is not a marginal of the full three-dimensional
critical model. Its purpose is to reject an invalid general finite
Gram step, not to furnish a critical scaling counterexample.

## 6. Exact normal ordering and the remaining passage

For three distinct observed vertices set
\[
 \zeta_{ijk}
 =\sigma_i\sigma_j\sigma_k
  -G_{ij}\sigma_k-G_{ik}\sigma_j-G_{jk}\sigma_i.
 \tag{TC17}
\]
This changes the cubic feature only by a linear feature, so it
leaves the cubic Schur complement and the fully eliminated residual
in TC12–14 unchanged. It does not make the cubic orthogonal to the
linear space. The exact cross terms are
\[
 E[X\zeta_{ijk}]=\kappa_4(X,\sigma_i,\sigma_j,\sigma_k),\qquad
 E[\sigma_\ell\zeta_{ijk}]
    =\kappa_4(\sigma_\ell,\sigma_i,\sigma_j,\sigma_k).
 \tag{TC18}
\]
Here \(X\) may be a linear bulk spin source; all four variables are
centered in the original zero-field law.

For two labelled triples \(A,B\), the exact cumulant expansion is
\[
 E[\zeta_A\zeta_B]
 =\sum_{\pi:A\leftrightarrow B}
        \prod_{\{i,j\}\in\pi}G_{ij}
  +\sum_{i\in A,\ j\in B}
        G_{ij}\,U_4(A\setminus i,B\setminus j)
  +U_6(A,B).
 \tag{TC19}
\]
The first sum has six bijective cross pairings. All within-triple
two-point contractions cancel algebraically. Repeated labels between
the two triples are retained in the cumulant identities.
Indeed the nine Gaussian pairings with one pair inside each triple
cancel between the two subtractions and their added product; the
six all-cross pairings remain. In the fourth-times-second cumulant
part, the six choices of an internal second pair cancel, leaving
the nine cross-pair choices. The connected sixth cumulant remains.

TC19 is a signed kernel identity. An entrywise Wick bound for the
six-point moment is not a positive-semidefinite operator upper
bound on this kernel for arbitrary signed cubic source tensors.
In particular, let \(\mathcal H=L^2(\rho(z)\,dz)\), with a fixed
nonzero smooth nonnegative observation profile. For the continuum
plane covariance \(C\) with kernel \(|z-y|^{-p}\), \(p>1\), raw
internal contraction by that kernel is unbounded on
\(\mathcal H^{\otimes2}\). To see this concretely, choose a small
disc on which \(\rho\) is bounded below. Truncate the kernel there
to \(\varepsilon<|z-y|<r_0\) and normalize it to have unit
\(\mathcal H^{\otimes2}\) norm. Its contraction with the untruncated
kernel equals the norm before normalization, which diverges since
\(\int_\varepsilon^{r_0}r^{1-2p}\,dr\to\infty\).
Smooth annular cutoffs give the same conclusion with smooth test
kernels; at every fixed positive cutoff their singular support is
excluded. One cannot
use the unnormal-ordered sixth moment as a bounded Gram operator
on \(\mathcal H^{\otimes3}\) without additional cancellation.

The further requirements for a complete sparse cubic limit are now
precise: control the normal-ordered connected kernels in TC18–19,
the mask coincidences and near coincidences in their random
quadratures, and the entire linear Schur correction in TC14.
Only after those steps could one approximate the appropriate
continuous degree-three normal equation. TC3 by itself supplies
none of these kernel limits and does not identify the complete
nonlinear posterior.

## 7. Proof dependencies and verification scope

The main finite theorem TC3 uses only the Gibbs conditional law at
bounded degree and bounded finite coupling, uniform-law Walsh
orthogonality, finite-dimensional Hilbert-space projection, and an
independent Bernoulli block cover. The existing LP10/SM11 covariance
bound is mentioned only for the linear inverse in the actual cubic
Schur application, not used to prove TC3.

The normal-ordering identities TC17–19 follow by expanding the
definition of a cumulant and hold in every centered spin-flip law.
They contain no assertion about the sign of \(U_6\) and no
unproved covariance comparison.

The preliminary independent checks were followed by a complete
non-author review of the frozen candidate. The accompanying review
records its exact identity, independently reconstructs TC1–TC19 and
identifies the status-only edits made on adoption. The root also read
the complete candidate and review before adopting this result.
No numerical checks, review label, or proposed continuum theorem
is a proof dependency.
