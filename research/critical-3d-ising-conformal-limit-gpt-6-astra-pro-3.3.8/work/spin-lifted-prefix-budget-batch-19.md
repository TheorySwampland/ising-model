# Spin observations bound early variance excursions of the actual FK prefix

Unit: **Ising 3.3.8**. Batch 19. Date: 2026-10-12 UTC.
Mathematical author: **/root/audit_scale**.
Status: complete author proof; independent review is pending.

## 0. The new bound and the object it controls

An actual FK edge query can be implemented on the original Ising
configuration by revealing its two endpoint spins and using an independent
uniform random variable. The original FK observer sees only its requested
edge bit. The larger spin record is used to prove an inequality and is
then forgotten.

Write \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), for the original source, and
\[
 V=\mu X^2>0,\qquad F(u)=\mu(\sigma_uX),\qquad
 F_{\max}=\sup_uF(u),\qquad n_{\mathrm{eff}}=V/F_{\max}^2.
 \tag{SL1}
\]
For the original critical unit-NN state on \(\mathbb Z^3\), put
\(s=\operatorname{sech}^2(6\beta_c)>0\). After \(j\) actual adaptive FK
observations, let \(B_j=E_\varphi[S\mid\mathscr F_j]\) be the original
posterior cluster-mass square of PT. Let \(T_j\) be the set of all original
endpoints queried through stage \(j\), including endpoints of closed
edges, and define the cost
\[
 D_j=\frac1s\sum_{z\in T_j}F(z)^2
       \le\frac{2j}{s}F_{\max}^2.
 \tag{SL2}
\]
Repeated endpoints are charged only once. For \(R>1\), let
\(\tau_R=\inf\{j\ge0:B_j>RV\}\), with infinity if the set is empty.

For every integer \(m\ge0\), the proved estimates are
\[
 \begin{split}
 P_\varphi(\tau_R\le m)
 &\le\frac{E_\varphi D_{\tau_R\wedge m}}{(R-1)V}
 \le\frac{2m}{s(R-1)n_{\mathrm{eff}}},\\
 E_\psi\!\left[
  1_{\{\tau_R\le m\}}\sum_{j\ge\tau_R}q_j\right]
 &\le\frac{R}{R-1}E_\varphi D_{\tau_R\wedge m}
 \le\frac{2Rm}{s(R-1)n_{\mathrm{eff}}}V .
 \end{split}
 \tag{SL3}
\]
Here \(K\) is fixed first, \(\psi\) is the true upper outside marginal,
and \(q_j\) is precisely the MH/PT predictable outside response. The sum
in the second line contains the current stage \(\tau_R\) and every
future stage. It is taken to be zero on \(\{\tau_R>m\}\).

The expectation of the cost retains the actual adaptive prefix
distribution. The estimates are uniform in \(K\), so the original
history and independent-seed average is taken afterward without a new
normalizer. For the actual normalized Gaussian source,
\(n_{\mathrm{eff},N}=A_N^2/\Gamma_N^2\ge cN\) for every real \(N\ge4\).
Thus, for fixed \(R>1\), both quantities in SL3 vanish when
\(m_N=o(n_{\mathrm{eff},N})\); the condition \(m_N=o(N)\) is sufficient.

This is a probability and expected-response estimate for *early
high-variance excursions*. It does not give a linear estimate for
\(E\sum_{j<m}q_j\). The latter quantity also receives contributions from
prefixes with \(B_j\le RV\), and this proof does not control those
contributions by SL2. PB18's statewise bound
\(B_j/V\le1+4j^2/n_{\mathrm{eff}}\) remains a distinct statement.

## 1. The exact original pin inequalities being used

First work on a finite free zero-field ferromagnetic graph \((U,E)\)
with finite couplings \(J_e>0\). Parallel copies are permitted; loops
have constant spin weight. Suppose
\[
 b=\max_{x\in U}\sum_{\substack{e\ni x\\e\text{ not a loop}}}J_e<\infty,
 \qquad s=\operatorname{sech}^2b.
 \tag{SL4}
\]
At least one source weight is positive. All vertex labels and weights
remain those of this original graph. On the actual critical unit-NN
lattice, \(b=6\beta_c\), giving the constant already stated.

We use the following previously proved original-spin input, CR2, CR5
and CR14--CR15. For any finite set \(A\) of actually observed spins and
any compatible sign assignment \(\eta\in\{-1,+1\}^A\), write
\(\mu^{A,\eta}=\mu(\,\cdot\mid\sigma_A=\eta)\). Then
\[
 \begin{split}
 0&\le \operatorname{Cov}_{\mu^{A,\eta}}(\sigma_x,\sigma_y)
                          \le G(x,y):=\mu(\sigma_x\sigma_y),\\
 \operatorname{Var}_{\mu^{A,\eta}}(X)&\le V,\qquad
 0\le\operatorname{Cov}_{\mu^{A,\eta}}(X,\sigma_z)\le F(z),\\
 \operatorname{Var}_{\mu^{A,\eta}}(\sigma_z)&\ge s
                       \quad(z\notin A).
 \end{split}
 \tag{SL5}
\]
Covariance with an already pinned coordinate is zero. The source
inequalities sum the entrywise bounds with nonnegative weights;
a covariance-matrix order for arbitrary signed vectors is not used.

The sign condition on the pins is essential to the source identification:
here the pins may have *arbitrary mixed signs*. The finite-graph
Ding--Song--Sun covariance theorem bounds covariance in arbitrary
external fields by zero-field covariance. After fixing the actual
spins in \(A\), retain every interaction from a pin to an unpinned
neighbor as its induced signed field. Apply that theorem on the
remaining graph, and compare its zero-field covariance to the original
one by ferromagnetic domain monotonicity. FKG supplies the lower sign.
This is the CR2 proof, not an application of positive-field GHS to
mixed fields.

The last line of SL5 has an elementary separate proof. Given the full
complement of an unpinned site \(z\), its mean is the hyperbolic tangent
of a field of magnitude at most \(b\). Averaging that mean over the
smaller actual pin record keeps its absolute value at most \(\tanh b\).
Thus \(1-(\mu^{A,\eta}\sigma_z)^2\ge\operatorname{sech}^2b\).
This is a single-site variance lower bound; it is not a block
susceptibility lower bound.

For later use, if \(\mathcal H\) is such an actual pin record, and a
fresh site \(z\) is selected from it, put
\(M=E[X\mid\mathcal H]\) and \(a=E[\sigma_z\mid\mathcal H]\).
Exact regression on a binary variable gives
\[
 \begin{split}
 E[X\mid\mathcal H,\sigma_z]-M
 &=\frac{\operatorname{Cov}(X,\sigma_z\mid\mathcal H)}{1-a^2}
                  (\sigma_z-a),\\
 E\!\left[(E[X\mid\mathcal H,\sigma_z]-M)^2\mid\mathcal H\right]
 &=\frac{\operatorname{Cov}(X,\sigma_z\mid\mathcal H)^2}{1-a^2}
 \le\frac{F(z)^2}{s}.
 \end{split}
 \tag{SL6}
\]
The regression identity follows because every centered function of a
nondegenerate binary spin is a multiple of \(\sigma_z-a\); pairing
with that spin identifies the multiple. A repeated query has zero
increment and is not charged. This restates exactly the CR response
budget in the present zero-source positive-direction notation.

## 2. An Edwards--Sokal realization of the same adaptive FK experiment

Fix all initial data, including \(K\), and the selection seed
\(\theta\), independently of the new original Ising/FK sample.
Let \((U_e)_{e\in E}\) be independent uniform variables on \([0,1]\),
independent of \(\sigma\sim\mu\), and set
\[
 p_e=1-e^{-2J_e},\qquad
 \omega_e=1_{\{U_e\le p_e\}}\,1_{\{\sigma_{e^-}=\sigma_{e^+}\}} .
 \tag{SL7}
\]
The marginal law of \(\omega\) is exactly the original free FK law
\(\varphi\) with cluster weight two.
An expectation denoted \(E\) below refers to this joint realization
with the initial data fixed, unless its marginal law is specified.

For completeness, condition the finite joint spin/edge law on \(\omega\).
For a closed edge, multiplying the spin weight by its conditional
closed probability gives \(e^{-J_e}\), whether its spins agree or
disagree. For an open edge the weight is
\(p_e e^{J_e}1_{\{\sigma_{e^-}=\sigma_{e^+}\}}\).
Consequently spins are constant on open clusters, and their cluster
signs are independent and symmetric. Summing these signs yields the
factor \(2^{k(\omega)}\) and the usual FK weight
\(\prod_ep_e^{\omega_e}(1-p_e)^{1-\omega_e}\), up to a fixed constant.
A loop has \(\omega_e=1_{\{U_e\le p_e\}}\) and no constraint on signs.

Write
\[
 S(\omega)=\sum_C\left(\sum_{x\in C}w_x\right)^2 .
\]
The coloring just proved gives
\[
 E[X^2\mid\omega]=S(\omega),\qquad E_\varphi S=V.
 \tag{SL8}
\]
The original FK scan observes one not-yet-observed edge bit at each
stage. Its next edge is a function only of the initial data, \(\theta\)
and its previous labels and bits. The scan need not see any individual
spin or any uniform variable. Its sigma-field after \(j\) bits is
\(\mathscr F_j\). In particular,
\[
 B_j=E_\varphi[S\mid\mathscr F_j]
     =E[X^2\mid\mathscr F_j]
 \tag{SL9}
\]
on the joint realization SL7. The first equality remains the definition
of the actual FK posterior. The second follows by the tower property.
In a finite graph, after every eligible edge is read, pad the record
by halting stages with no new bits, endpoint costs or responses.
This defines the processes for every integer stage \(j\).

To obtain a larger record, expose the two original endpoint spins of
each selected edge, caching every previously exposed endpoint.
For the proof only, include the entire independent family \((U_e)\)
in this larger record from the beginning. Define
\[
 \mathscr H_j=\sigma\!\left(
       \text{initial data},\theta,(U_e)_{e\in E},
       \text{selected labels through }j,\ 
       (\sigma_z)_{z\in T_j}\right).
 \tag{SL10}
\]
Then \(\mathscr F_j\subset\mathscr H_j\) and both filtrations increase.
The actual FK observer has not been given the uniforms: they occur
only in \(\mathscr H_j\), not in \(\mathscr F_j\).

At a fixed uniform realization and seed, every feasible enhanced
finite record constrains the spin configuration only by the actual
values \(\sigma_{T_j}\). Once these pins are fixed, all old FK bits
are determined by SL7, and the adaptive edge labels are determined
by their preceding FK bits. Thus the labels add no unseen-spin
condition. It follows that the spin posterior given
\(\mathscr H_j\) is exactly \(\mu^{T_j,\sigma_{T_j}}\).
In particular SL5 applies to it, for arbitrary observed signs.

The full independent uniform family can be viewed as part of the
auxiliary spin observer's seed. It is not part of the original
FK/history seed when computing an FK conditional kernel. At no point
do we apply the MH/PT future identity after conditioning on
\(\mathscr H_j\) or on those uniforms.

## 3. The squared-spin projection and its predictable cost

Let
\[
 M_j=E[X\mid\mathscr H_j],\qquad
 C_j^{\mathrm s}=E[M_j^2\mid\mathscr F_j].
 \tag{SL11}
\]
The superscript distinguishes this auxiliary spin quantity from PT's
different gap \(Q_j-A_j\). Because the initial data and all uniforms
are independent of the zero-field spin source, \(M_0=0\) and
\(C_0^{\mathrm s}=0\).

The process \(M_j\) is a bounded martingale. Subdivide each edge stage
into its at most two fresh spin observations. Both endpoints of the
selected edge are already known as labels before these observations,
so each selected site is predictable in the enhanced filtration.
Previously exposed endpoints give no change. Applying SL6 to the
fresh sites, using orthogonality of their martingale increments,
and then grouping the two observations back into one edge stage gives
\[
 0\le E[M_{j+1}^2-M_j^2\mid\mathscr H_j]
 \le D_{j+1}-D_j
 =\frac1s\sum_{z\in\{e_{j+1}^-,e_{j+1}^+\}\setminus T_j}F(z)^2 .
 \tag{SL12}
\]
A set sum counts coincident endpoints once. The right side is already
\(\mathscr F_j\)-measurable: the next selected edge and the old
endpoint set are known then. The edge bit revealed after these spins
is a function of the enhanced record, so it gives no further change
to its source posterior.

The tower property now proves both signs of the projected drift:
\[
 \begin{split}
 0\le E[C_{j+1}^{\mathrm s}-C_j^{\mathrm s}\mid\mathscr F_j]
 &=E[M_{j+1}^2-M_j^2\mid\mathscr F_j]\\
 &\le D_{j+1}-D_j .
 \end{split}
 \tag{SL13}
\]
Thus \(C_j^{\mathrm s}\) is a nonnegative submartingale, while
\(C_j^{\mathrm s}-D_j\) is a supermartingale. We do not presume that
an optional projection preserves a property without checking its
nested-filtration identity; SL13 supplies that check explicitly.

By the actual-pin variance bound in SL5,
\[
 E[X^2\mid\mathscr H_j]
 =\operatorname{Var}(X\mid\mathscr H_j)+M_j^2
 \le V+M_j^2 .
\]
Conditioning again only on \(\mathscr F_j\), and using SL9, gives
\[
 \boxed{\quad B_j\le V+C_j^{\mathrm s}.\quad}
 \tag{SL14}
\]
This comparison is on the unchanged original upper joint law.
It does not describe the lower model's posterior mean or colors.

For any bounded \(\mathscr F\)-stopping time \(\zeta\), the
supermartingale in SL13 and its zero initial value give
\[
 E C_\zeta^{\mathrm s}\le E D_\zeta .
 \tag{SL15}
\]
This can be verified without a stopping theorem by summing
\(1_{\{\zeta>j\}}(C_{j+1}^{\mathrm s}-C_j^{\mathrm s}
                 -(D_{j+1}-D_j))\)
over the finitely many possible \(j\), conditioning each term on
\(\mathscr F_j\). Every multiplier is measurable there.
The source is bounded at fixed volume or fixed summable source,
so all these finite stopped expectations are integrable.

In particular
\[
 E M_m^2=E C_m^{\mathrm s}
       \le\frac1s E\sum_{z\in T_m}F(z)^2
       \le\frac{2m}{s}F_{\max}^2.
 \tag{SL16}
\]
The endpoint set includes every queried edge, whether open or closed.
Keeping only the open endpoints in this sum is not justified by this
spin realization. It is a different cost from PB18's square of the
sum over opened endpoints.

One immediate consequence also records how the original posterior
second moment itself stays close to its initial value at fixed time:
\[
 E_\varphi[(B_m-V)_+]\le E D_m,\qquad
 E_\varphi|B_m-V|\le2E D_m.
 \tag{SL17}
\]
Indeed \(E_\varphi B_m=V\), and SL14 bounds its positive part. No
uniform bound for \(E\sup_{j\le m}|B_j-V|\) is inferred by integrating
a weak maximal tail.

## 4. Early crossings have a response-square budget

Fix \(R>1\), \(m\ge0\), and abbreviate
\[
 A_{R,m}=\{\tau_R\le m\},\qquad
 e_{R,m}=E_\varphi D_{\tau_R\wedge m}.
 \tag{SL18}
\]
The time \(\tau_R\) is determined by the original FK record
\(\mathscr F\). On \(A_{R,m}\), SL14 implies
\(C_{\tau_R}^{\mathrm s}>(R-1)V\). Nonnegativity and SL15 yield
\[
 \begin{split}
 E[1_{A_{R,m}}C_{\tau_R}^{\mathrm s}]
 &\le E C_{\tau_R\wedge m}^{\mathrm s}
 \le E D_{\tau_R\wedge m}=e_{R,m},\\
 P_\varphi(A_{R,m})
 &\le\frac{e_{R,m}}{(R-1)V}
 \le\frac{E_\varphi D_m}{(R-1)V}
 \le\frac{2m}{s(R-1)n_{\mathrm{eff}}}.
 \end{split}
 \tag{SL19}
\]
The probability is also at most one. The stopped cost includes the
endpoint spins used by the observation which creates the first
crossing; its stage is not discarded.

When \(m=0\), \(B_0=V\), so \(A_{R,0}\) is empty and all these costs
are zero. The displayed estimates use \(R>1\); no division by
\(R-1\) or nontrivial conclusion at \(R=1\) is claimed.

The statewise PB18 bound can exclude some much earlier crossings
altogether. SL19 has a different force: even at lengths between
orders \(\sqrt{n_{\mathrm{eff}}}\) and \(n_{\mathrm{eff}}\), an
early crossing has small original probability if the stated
response-square cost is small.

## 5. The entire future feedback after an early crossing

We now use the precise MH/PT outside experiment. Fix a finite
\(K\subset E\), let \(F=E\setminus K\), and set
\[
 \varphi^-=\varphi^K,\qquad
 \psi=\operatorname{Law}_\varphi(\omega|_F).
\]
Let \(S^-\) be the cluster-mass square after \(K\) is clipped.
At stage \(j\) of the actual outside scan, define
\[
 A_j^-=E_{\varphi^-}[S^-\mid\mathscr F_j],\qquad
 Q_j^-=E_\psi[S^-\mid\mathscr F_j],\qquad
 \mathcal C_j^K=Q_j^--A_j^-.
\]
The finite-dimensional conditional graphs contract the same
observed open edges, delete the same observed closed edges, and
delete \(K\) only in the lower model. Their original source weights
add when vertices are identified. The upper prefix is sampled
under \(\psi\), not under the freshly deleted law.

For the next edge, let \(r_j,s_j\) be its lower and upper conditional
open probabilities, and let
\(U_{j,b}=E_{\varphi^-}[S^-\mid\mathscr F_j,\omega_{e_{j+1}}=b]\).
The actual predictable response is
\[
 q_j=(s_j-r_j)(U_{j,1}-U_{j,0})\ge0.
 \tag{SL20}
\]
For homogeneous coupling it equals
\((G_j^+-G_j^-)\,d_j/(1+G_j^-)\), with
\(d_j=r_j(U_{j,1}-U_{j,0})\). These are the original MH/PT kernels,
not kernels conditioned on the larger spin record.

The already proved inclusive future identity is
\[
 E_\psi\!\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
   =\mathcal C_j^K,\qquad
 0\le\mathcal C_j^K\le B_j.
 \tag{SL21}
\]
In a finite graph it follows by telescoping the upper conditional
drift of the lower martingale through the completed scan. On the
infinite lattice its fixed-\(K\), fair-scan version is the PT
input described in Section 7 below. The term \(k=j\) is included.

We apply SL21 only in the original FK filtration. Since
\(\{\tau_R=j\}\in\mathscr F_j\), summing over \(0\le j\le m\)
and conditioning at that stage gives
\[
 \begin{split}
 \mathcal L_{K,R,m}
 &:=E_\psi\!\left[
        1_{A_{R,m}}\sum_{k\ge\tau_R}q_k\right]\\
 &=E_\psi[1_{A_{R,m}}\mathcal C_{\tau_R}^K]
 \le E_\varphi[1_{A_{R,m}}B_{\tau_R}]\\
 &\le V P_\varphi(A_{R,m})
          +E[1_{A_{R,m}}C_{\tau_R}^{\mathrm s}]\\
 &\le\frac{R}{R-1}e_{R,m}.
 \end{split}
 \tag{SL22}
\]
All quantities that use only the outside edges have the same
expectation under \(\psi\) and the full \(\varphi\) marginal.
The last line combines both bounds in SL19, paying for the unit
\(V\) part of \(B_{\tau_R}\) as well as its excess.

Since the full outside budget is
\(R_K=E_\psi\sum_{j\ge0}q_j\le V\), SL22 also gives
\[
 \boxed{\quad
 0\le\mathcal L_{K,R,m}
 \le\min\!\left\{R_K,\frac{R}{R-1}E_\varphi D_{\tau_R\wedge m}\right\}
 \le\frac{2Rm}{s(R-1)n_{\mathrm{eff}}}V .
 \quad}
 \tag{SL23}
\]
This bound controls *all* future response carried by paths which
first exceed \(RV\) by time \(m\), not merely the response of the
crossing edge or the response before time \(m\).

The argument has not bounded the lower conditional source variance
by \(V_K+C_j^{\mathrm s}\). Its lower conditional colors have a
different law from the upper spins in SL7. Such a replacement would
be an extra unproved theorem. Accordingly SL23 is not a linear bound
on the total initial response \(\sum_{j<m}q_j\).

## 6. Original history, seed and prefix weights

The original ordered source pair and terminal parity history have
exact probability
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h).
 \tag{SL24}
\]
In integrals written \(\nu(dh)\), the symbol \(h\) abbreviates that
full ordered-pair and terminal-history record.
Every original zero query remains in \(K_h\), and the diagonal
pair has the empty history. Pairs of zero weight need no
conditional terminal law. The FK configuration is sampled
independently afterward. The independent selection seed has law
\(\rho\). Thus the original probability is
\(\nu(dh)\rho(d\theta)\varphi(d\omega)\).

The spin realization replaces its last factor, for the proof, by
\(\mu(d\sigma)\prod_e dU_e\) and the deterministic map SL7.
Forgetting those auxiliary data returns exactly the same
\(\varphi(d\omega)\). It does not introduce the \(S/V\)-biased
FK completion, a field tilt, or a change to \(\nu\).

For fixed \(h,\theta\), a compatible length-\(j\) FK prefix
\(\pi_j\) has its actual conditional probability
\[
 \psi_h(\pi_j\mid\theta)=
 \prod_{i=0}^{j-1}s_i(\pi_i)^{b_{i+1}}
                       (1-s_i(\pi_i))^{1-b_{i+1}} .
 \tag{SL25}
\]
The labels are selected from the preceding actual bits.
Any response contribution still has weight
\(\nu(dh)\rho(d\theta)\psi_h(\pi_j\mid\theta)q_j(\pi_j)\).
Averaging the fixed-\(K,\theta\) inequalities gives
\[
 \begin{split}
 P_{\nu\otimes\rho\otimes\varphi}(\tau_R\le m)
 &\le
 \frac{E_{\nu\otimes\rho\otimes\varphi}D_{\tau_R\wedge m}}
             {(R-1)V}
 \le\frac{2m}{s(R-1)n_{\mathrm{eff}}},\\
 \mathcal L_{R,m}
 &:=E_{\nu\otimes\rho\otimes\varphi}
       \left[1_{\{\tau_R\le m\}}\sum_{j\ge\tau_R}q_j\right]\\
 &\le\frac{R}{R-1}
           E_{\nu\otimes\rho\otimes\varphi}D_{\tau_R\wedge m}
 \le\frac{2Rm}{s(R-1)n_{\mathrm{eff}}}V .
 \end{split}
 \tag{SL26}
\]
The cost itself is measured under these same probabilities.
It can be smaller than its deterministic count bound when the
selected endpoints have small original \(F\) or are reused.

The averages are of unnormalized quantities. No separate
historywise or seedwise normalization is taken. If one later
divides by the total original outside mean \(\mathcal R>0\), the
relative estimate retains its factor \(V/\mathcal R\).
When \(\mathcal R=0\), every nonnegative response term has zero
mean, so the response inequality in SL26 has zero left side;
no normalized response probability is defined in that case.

## 7. Genuine infinite state, all-real Gaussian normalization and limits

For the original critical state, \(\mu=\mu_{\beta_c}^{\mathrm f}\),
let \(w\ge0\) be any fixed summable source with \(V>0\).
The field \(X\) is bounded by \(W=\sum_xw_x<\infty\).
CR2--CR5 give SL5 for its actual finite pin records:
first pass free boxes with fixed finite pins, whose probabilities
stay positive by finite energy, and then remove finite source
truncations using uniform bounded-spin sums. Crossing interactions
at pins remain signed fields throughout this passage. No Gaussian
domination for an arbitrary mixed wired graph is invoked.

Construct \(\mu\otimes\mathrm{Unif}^{E(\mathbb Z^3)}\) directly and
use SL7. Its finite-dimensional limits are those of the ordinary
free Edwards--Sokal coupling, so the edge marginal is the original
free critical FK law. The finite-cluster statement and the
conditional coloring passage already established in MH/PT give
SL8 for the infinite law. Source truncations pass by bounded
convergence: \(|X-X_{\mathrm{trunc}}|\) is bounded by the discarded
source mass, and every FK cluster-mass square is at most \(W^2\).

At fixed \(K,h,\theta\) and fixed \(m\), at most \(2m\) original
spins enter the enhanced record even though the full independent
uniform seed is countable. For almost every uniform realization,
each feasible enhanced prefix still specifies only finitely many
actual spins. Thus the conditional-pin argument and SL6 apply
directly in this infinite probability space. The variables
\(M_j^2,C_j^{\mathrm s},B_j\) are bounded by \(W^2\), while
\(D_j\le2jF_{\max}^2/s\). All finite telescopes and stopped
expectations in SL12--SL19 are therefore genuine integrable
expectations at this fixed source.

For the complete future in SL21--SL23, fix \(K\) first and require
a predictable fair outside scan: for almost every fixed independent
selection seed, every outside edge is eventually observed almost
surely. The PT proof constructs both conditional laws on each
finite actual prefix, proves the lower/upper finite-\(K\) density
equivalence, and then completes the scan inside the infinite state.
Its lower martingale converges to \(S^-\) in lower \(L^1\); the
fixed-\(K\) bounded density gives upper \(L^1\) convergence.
The inclusive conditional future identity follows there.
Its density constant is used only at that fixed \(K\), never in
the outer history average. Summing nonnegative future responses
uses monotone convergence, including on \(\{\tau_R=j\}\).

Finally each terminal \(K_h\) is finite under the proper original
countable law. Apply the just-proved statements for fixed \(h\)
and almost every \(\theta\), then average using Tonelli.
This proves SL26 without any moment of \(|K_H|\), any finite
expectation of the completed scan length, or an interchange of
a moving source/history/box limit. The added uniforms are not
conditioned upon when the original FK future identity is used.

For the same all-real Gaussian source as PB18, put
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\mu\!\left(\sum_xg_N(x)\sigma_x\right)^2,\quad
 w_N(x)=g_N(x)/A_N,\quad
 \Gamma_N=\sum_xg_N(x)G_c(x),\quad N\ge4.
 \tag{SL27}
\]
The original variance is exactly one. PB25--PB31 give, for every
real \(N\ge4\),
\[
 F_{\max,N}=\Gamma_N/A_N,\qquad
 n_{\mathrm{eff},N}=A_N^2/\Gamma_N^2
      \ge cN^3/\Gamma_N\ge c' N.
 \tag{SL28}
\]
Here is the normalization mechanism and its adopted analytic
input, so that no new power law is hidden in this use.
The full actual critical covariance has the HC13 density
\(\rho_c(k)\ge0\), with
\(\rho_c(k)\le C/[2\sum_i(1-\cos k_i)]\), and no omitted atom.
Poisson summation gives
\[
 \widehat g_N(k)=\pi^{3/2}N^3
   \sum_{\ell\in\mathbb Z^3}e^{-N^2|k+2\pi\ell|^2/4}\ge0.
\]
Consequently the convolution \(g_N*G_c\) has nonnegative spectral
density and is maximized at zero. This gives the first equality
in SL28. Also
\[
 (g_N*g_N)(z)
 =e^{-|z|^2/(2N^2)}
   \sum_xe^{-2|x-z/2|^2/N^2}\ge cN^3g_N(z)
\]
uniformly for real \(N\ge4\): the shifted coordinate box of side
\(N\) contains at least \((N-1)^3\) lattice points, each giving
a factor at least \(e^{-3/2}\).
Summing with \(G_c(z)\ge0\) proves \(A_N^2\ge cN^3\Gamma_N\).
Finally the nonnegative Poisson sum is at most
\(CN^3e^{-N^2|k|^2/8}\) on the principal cube, and the infrared
integral is bounded by
\(CN^3\int e^{-N^2|k|^2/8}|k|^{-2}dk\le C'N^2\).
Thus \(\Gamma_N\le C'N^2\), completing SL28.
Only the already adopted actual spectral representation and
infrared upper bound enter this calculation.

Applying SL26 at each such fixed \(N\), then letting real
\(N\to\infty\), proves
\[
 \begin{split}
 P(\tau_R\le m_N)&\le
      \frac{2m_N}{s(R-1)n_{\mathrm{eff},N}},\\
 \mathcal L_{R,m_N}&\le
      \frac{2R m_N}{s(R-1)n_{\mathrm{eff},N}}.
 \end{split}
 \tag{SL29}
\]
For every fixed \(R>1\), both right sides tend to zero whenever
\(m_N=o(n_{\mathrm{eff},N})\). In particular \(m_N=o(N)\) suffices.
There is no new derivative in \(N\), integer-only subsequence,
asymptotic critical exponent, or comparability assertion for
\(n_{\mathrm{eff},N}\) beyond SL28.

## 8. What remains unresolved

The new estimate discards, with an absolute budget tending to zero,
the entire future feedback after a variance excursion which occurred
within too small a response-square observation budget. It concerns
the original FK observation law and the original history prior.

It neither proves that a positive outside response exists nor
localizes all positive response at bounded observation depth.
In particular a large contribution while \(B_j\le RV\) is not
excluded. Its first \(m\) terms still have only PB18's proved
quadratic bound in the present argument. The original variance of
the enhanced upper spin source cannot be substituted for that
of a lower conditional source with different colors.

The cost \(D_j\) charges squared *original* response fields at the
observed original endpoints. It is not electrical conductance,
a product of unverified cavity means, the source mass of an
artificial configuration, or the probability of prescribing one
deleted graph. No fixed positive \(\nu\)-mass on a chosen graph
has been assumed.

For a separately assumed \(\mathcal R_N\ge\delta>0\), SL29 would
make the excluded future response \(o(1)\), hence \(o(\mathcal R_N)\).
Without such a premise, its relative error still has the actual
response mean in its denominator. RT17's amplitude-free second
cutoff has a different, explicitly stopped response law; it does
not remove this denominator here.

The pure-power normalization, full-sequence scaling-limit law,
positive non-Gaussian witness and finite-image conformal
covariance required by the original problem remain unproved.

## 9. Sources, read scope and authorship

The native spin-query covariance and martingale mechanism are the
existing CR08 result. The new step is to realize the unchanged FK
observer by an enhanced original-spin observer, project its squared
posterior mean back to the actual FK filtration, and combine that
projection with PT's inclusive future response identity.
Neither Edwards--Sokal coloring nor binary regression is claimed
as a new general method.

| Source | Exact identity and actual reading | Use and boundary |
|---|---|---|
| CR08, work/capacity-record-batch-08.md | SHA256 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b; continuously reread lines 1--260 | CR2 arbitrary-sign original pin covariance, CR5 single-site finite energy, and CR14--CR15 actual spin-query martingale. CR's separate reconstruction and source-scale conclusions are not needed. |
| CR08 complete nonauthor review, msg/review-capacity-record-batch-08.md | 289 LF / 16,298 bytes; SHA256 f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f; read in full | Confirms the exact frozen source and its mixed-pin, actual-observer and source-theorem boundaries. This read does not supply a new CR review vote. |
| PT16, work/prefix-variance-localization-batch-16.md | Frozen SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621; full manuscript previously authored | Original \(\nu\otimes\varphi\) law, genuine outside kernels, inclusive future identity, and fixed-\(K\) infinite fair-scan passage. |
| PT16 complete nonauthor review, msg/review-prefix-variance-localization-batch-16.md | 380 LF / 18,486 bytes; SHA256 07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c; read and accepted in full | Exact scope of the adopted conditional future, including its current term and the genuine infinite-source limit. |
| PB18, work/pinned-prefix-budget-batch-18.md | Frozen 746 LF / 32,492 bytes; SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406; full manuscript jointly authored and read back | Its statewise bound is distinguished from SL19; PB25--PB31 fix the all-real original Gaussian normalization and identify the HC13 spectral input. PB18's separate independent-review process is not replaced by this manuscript. |
| HC13, work/homogeneous-cooling-window-batch-13.md | SHA256 aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df; lines 19--106 read in B18 | HC1 and the upper part of HC3 for the full actual critical covariance density, traced there to unit 3's native-momentum-response.md (6)--(18) at f6a7a55ef8675b83486f9123b1b1ed530279616f. This batch does not claim a new complete audit of that ancestry. |

The external source for the signed-field covariance theorem is
Ding--Song--Sun, *A new correlation inequality for Ising models with
external fields*, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243).
The retrieved header identifies version 3, 28 March 2022.
This batch read model (1.1), the boundary-field interpretation,
Theorem 1.1, Corollary 1.3 and Remark 1.4, and both Section 3
deductions of Corollary 1.3. The displayed PDF page containing
the model and Corollary 1.3 was also read. The full induction
proving Theorem 1.1 remains cited theorem input. Its
high-temperature mixing corollaries are not used at criticality.
In particular no monotonicity along arbitrary signed field rays
is inferred; the paper explicitly distinguishes that false
stronger property.

The source comparisons with RT17 use only its already frozen
relative-cutoff conclusion, SHA256
dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552,
whose complete independent review was read and accepted before
this batch. No RT formula is changed or newly certified here.
Peer units remain read-only, and no unrelated unit's status is
used as a mathematical premise.

This batch's concrete spin realization, projection argument,
stopped response-square estimate and early-crossing future-budget
deduction were formed by /root/audit_scale after PB18 froze.
Root selected this direction for completion after receiving the
candidate; root did not supply its derivation or a proof change.
The author may check and accept a later review but cannot add
an independent review vote. A complete nonauthor review must
cover SL1--SL29, both filtrations and their exact marginal laws,
the signed-pin input, both stopped bounds, all infinite limits,
and every unproved-amplitude/source boundary.

