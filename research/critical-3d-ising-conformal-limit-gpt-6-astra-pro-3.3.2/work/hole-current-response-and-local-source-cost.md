# Full-source hole-current response and the source cost of local cut certificates

**Ising 3.3.2. Formation coauthors: `/root` and
`/root/inverse_loss_frontier`; writer: `/root/inverse_loss_frontier`.
Complete independent review, actual author acceptance and subsequent
verification are preserved in the [MN review reader](review-hole-current-response-and-local-source-cost.md). The original critical
non-Gaussian conformal-limit problem remains OPEN.**

We express MP's actual joint response numerator using a finite port
mixture of genuine sourced-plus-vacuum currents inside the true hole.
The full-source four-point identity is a rearrangement of the earlier
EFNR/ND deletion identity, not a new switching theorem. Its useful
interface here preserves both complete hole potentials and the exact
new, nested prior. A direct component proof exposes every normalizer.

Zero-current cut events give explicit response lower bounds, including
a uniformly positive local factor when one endpoint is isolated. They
also expose the source mass and boundary cost of that operation. We
prove that, within PH's single squared-correlation denominator, uniformly
bounded source-mass cut scores cannot yield a bounded inverse upper
certificate on the original row. This is a limitation of that specified
certificate. It is not a lower bound on the true inverse loss and does
not exclude the complete nested response or stronger normalizer bounds.

## 1. Finite model, labelled marks and the actual MP numerator

Let H be a finite graph without self-loops, with one finite coupling
\(J_e\ge0\) per unordered edge, zero field and free boundary. For an
induced subgraph U and a parity source A, define
\[
 \omega_U(n)=\prod_{e\subset U}\frac{J_e^{n_e}}{n_e!},\qquad
 \mathcal Z_U^A=\sum_{\partial n=A}\omega_U(n),\qquad
 G_U(A)=\frac{\mathcal Z_U^A}{\mathcal Z_U^\varnothing}.
 \tag{MN1}
\]
Counts are nonnegative integers. A zero coupling forces its count to
zero. Empty-graph vacuum partitions are one. The vacuum partition in
MN1 equals the normalized spin partition
\(2^{-|U|}\sum_\sigma\exp(\sum_{e\subset U}J_e\sigma_{e_-}\sigma_{e_+})\).
There is no missing factor for an isolated spin. A list of marks means
the symmetric difference of its singleton sets only after the labelled
positions have been specified. Positive even counts are never removed.

When \(\mathcal Z_U^A>0\), \(P_U^{A,\varnothing}\) denotes independent
currents of sources A and empty, with denominator
\(\mathcal Z_U^A\mathcal Z_U^\varnothing\). At a zero source partition
the corresponding unnormalized sums are zero; no conditional law is
assigned. Complete components use the positive support of the integer
sum and include isolated physical vertices.

Fix a nonempty S, its full induced complement D, a nonnegative source
f, and distinct actual cut edges \(e_i=p_i a_i\), with \(p_i\in S\),
\(a_i\in D\), \(1\le i\le m\). Physical endpoints may repeat. Let
\(0\le q_i\le\tanh J_{e_i}\). Write
\[
 X_U=\sum_{x\in U}f_x\sigma_x,\qquad
 F_U(a;f)=\sum_{x\in U}f_xG_U(a,x),
 \qquad
 N_2(q;f)=\sum_{i<j}q_iq_jG_S(p_i,p_j)
           \operatorname{Cov}_D(X_D^2,\sigma_{a_i}\sigma_{a_j}).
 \tag{MN2}
\]
Every source sum is ordered. The same source is literally restricted
after deletion. Write \(d_{H,S}\) for MP's surviving-pair variance
change, T for its ordered touch contribution, and
\(\Delta=V_H(f)-V_D(f1_D)=T+d_{H,S}\).

MP's finite comparison comes from the true density
\(M_t/E_DM_t\), where
\(M_t=E_S\prod_i(1+t_i\sigma_{p_i}\sigma_{a_i})\).
Its denominator is shared by every numerator term. Nothing below
replaces that denominator, or adds separate response comparisons before
paying it. Pairs with \(a_i=a_j\) contribute zero to MN2.

## 2. An unnormalized switching formula covering all coincidences

For every a,b,u,v in D,
\[
 \operatorname{Cov}_D(\sigma_u\sigma_v,\sigma_a\sigma_b)
 =\frac1{(\mathcal Z_D^\varnothing)^2}
 \sum_{\substack{\partial n_1=u\triangle v\triangle a\triangle b\\
                  \partial n_2=\varnothing}}
       \omega_D(n_1)\omega_D(n_2)
       1_{\{a\nleftrightarrow b\text{ in }n_1+n_2\}}.
 \tag{MN3}
\]
Here and below a displayed vertex in a symmetric difference means its
singleton set. The expression uses the complete actual vacuum partition
squared, not a four-source partition set equal to one.

For a self-contained proof, fix the total integer current N and give
each of its edge occurrences a separate label. Splitting those labels
between two colours with a prescribed boundary for the second colour
has a solution exactly when every component of N contains an even
number of that boundary's source marks. Whenever a solution exists,
translation by one fixed admissible edge subset bijects the colourings
with second boundary empty and with that prescribed boundary. The
first boundary is then determined by \(\partial N\). The number of
colourings of given edge-count splits is the product of their binomial
coefficients. Multiplying by \(\omega_D(N)\) recovers precisely
\(\omega_D(n_1)\omega_D(n_2)\), including all factorials.

Apply this to transfer \(a\triangle b\). The even-component condition
is \(a\leftrightarrow b\) when they differ, and is automatic when they
coincide. Summing N gives
\(\mathcal Z_D^{u\triangle v}\mathcal Z_D^{a\triangle b}\)
as the connected part of
\(\mathcal Z_D^{u\triangle v\triangle a\triangle b}
  \mathcal Z_D^\varnothing\).
Subtracting and dividing by the stated denominator proves MN3.

If a=b, disconnection is impossible and the covariance is zero. If u=v
and a differs from b, the total boundary is \(a\triangle b\), which
forces their connection; the covariance is again zero. The cases u=a,
v=b, and all other collisions follow from the same parity statement.
In particular u=a,v=b uses two vacuum currents and gives
\(1-G_D(a,b)^2\). No source occurrence or physical root is discarded.

## 3. Exact complete-component disintegration and the nested prior

Assume a differs from b. For K containing a and u define the internal
two-current activity
\[
 c_K^{a,u}=
 \sum_{\substack{\partial n_1=a\triangle u,\ \partial n_2=\varnothing\\
       C_a(n_1+n_2)=K\ \text{on the full induced graph }K}}
                   \omega_K(n_1)\omega_K(n_2),
 \qquad \Xi_K^a(f)=\sum_{u\in K}f_uc_K^{a,u}.
 \tag{MN4}
\]
The internal union must connect all of K. Its singleton activity is
one when K={a},u=a. An impossible source or connectivity constraint
has activity zero. Let L=D\K. Requiring the entire a-component to be
K fixes every actual cut-edge count to zero in both currents. Thus
\[
 G_D(a,u)P_D^{a\triangle u,\varnothing}(C_a=K)
 =\frac{c_K^{a,u}(\mathcal Z_L^\varnothing)^2}
        {(\mathcal Z_D^\varnothing)^2},
 \qquad (u\in K).
 \tag{MN5}
\]
This is an equality of unnormalized channel masses. The left side is
zero by that interpretation at a zero channel. For u outside K it is
zero by component parity, so that case is not added to the right side.
There is no cut-edge cosh factor: zero integer count has weight one.

On the disconnection event in MN3, take its unique complete a-component
K. It contains a and excludes b. Component parity forces exactly one
of the two labelled occurrences u,v into K. This assertion includes
u=a or v=b; if u=v it is impossible. Suppose u is in K and v outside.
The inside sources are \(a\triangle u\) and empty, and the outside
sources are \(b\triangle v\) and empty. The two orientations of the
ordered source pair have equal weight. Summing them and all K gives
\[
 \operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b)
 =\frac{2}{(\mathcal Z_D^\varnothing)^2}
    \sum_{\substack{K\ni a\\b\notin K}}
      \Xi_K^a(f)(\mathcal Z_{D\setminus K}^\varnothing)^2
                    F_{D\setminus K}(b;f).
 \tag{MN6}
\]
These complete-component events are disjoint. Their internal and
external factors concern disjoint edge sets, so their multiplication
introduces no allocation multiplicity beyond the already stated factor
two. Extra components with no source marks are unrestricted outside K.

If \(F_D(a;f)>0\), define the genuine internal root prior
\[
 Q^D_{a,f}
 =\frac1{F_D(a;f)}\sum_u f_uG_D(a,u)
                         P_D^{a\triangle u,\varnothing}.
 \tag{MN7}
\]
The sampled endpoint u is retained as part of the record. Each positive
channel has its own source partition. When u=a the channel is double
vacuum with physical root a. Equation MN5 identifies its complete
component law, and MN6 becomes the exact surviving-potential identity
\[
 \boxed{\quad
 \operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b)
 =2F_D(a;f)E_{Q^D_{a,f}}
       [1_{\{b\notin K\}}F_{D\setminus K}(b;f)].
 \quad}
 \tag{MN8}
\]
If \(F_D(b;f)>0\), put
\[
 R_{a,b}(K;f)=
   \frac{1_{\{b\notin K\}}F_{D\setminus K}(b;f)}{F_D(b;f)}
       \in[0,1].
 \tag{MN9}
\]
The range follows from ordinary GKS induced-domain comparison and
source restriction, not a positive-semidefinite order for hole losses.
In this case MN8 is \(2F_D(a;f)F_D(b;f)E_{Q^D_{a,f}}R_{a,b}\).
Symmetry of the covariance gives the equal reverse-root expectation
\(E_{Q^D_{b,f}}R_{b,a}\).

If \(F_D(a;f)=0\), every nonnegative mass in MN5 after multiplication
by f_u is zero; therefore MN6 is zero. The same conclusion holds if
\(F_D(b;f)=0\) by symmetry. No internal probability or division is
defined in these cases. If a=b the covariance and the surviving event
are both zero, treated directly rather than by the parity proof above.

### Exact relationship to the earlier deletion identity

[ND19](https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/source-averaged-component-deletion-loss.md), credited there to EFNR and the earlier NW interface, gives for
fixed a,u and a nonnegative test source h the already accepted identity
\(G_D(a,u)E\Delta_K(h)=-\kappa_4(a,u,X_h,X_h)/2\).
Take the coefficient of the product of the two nonnegative variables
in \(h=t\delta_b+s\delta_v\). This is equality of finite quadratic
polynomials, so coefficient extraction requires no sign inference.
It yields
\[
 G_D(a,u)E_{P_D^{a\triangle u,\varnothing}}
 [G_D(b,v)-1_{\{b,v\notin K\}}G_{D\setminus K}(b,v)]
       =-\tfrac12\kappa_{4,D}(a,u,b,v).
 \tag{MN10}
\]
Sum u,v with weights f_uf_v and use
\(\operatorname{Cov}(X_D^2,\sigma_a\sigma_b)
 =2F_D(a)F_D(b)+\kappa_4(a,b,X_D,X_D)\).
This recovers MN8. Hence MN8 is an old four-point deletion identity
written in a useful asymmetric full-source prior. MN3–6 give its direct
normalizer proof here; no new four-point or higher-cumulant theorem is
claimed. In particular MN9 is not automatically bounded below.

## 4. Exact zero-cut contributions and their source cost

Fix a deterministic K containing a and excluding b, with L=D\K.
Instead of requiring that K be the entire component, require only
that both currents have zero count on every actual K–L edge. This is
a subevent of MN3's disconnection. The same source-parity calculation,
now without an internal connectivity requirement, gives its exact
contribution to the covariance and hence
\[
 \boxed{\quad
 \operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b)
 \ge\ell_K(a,b;f):=2\theta_K^2F_K(a;f)F_L(b;f),\qquad
 \theta_K=\frac{\mathcal Z_K^\varnothing\mathcal Z_L^\varnothing}
                  {\mathcal Z_D^\varnothing}.
 \quad}
 \tag{MN11}
\]
Indeed each inside source sum is
\((\mathcal Z_K^\varnothing)^2F_K(a;f)\), and the outside sum is
\((\mathcal Z_L^\varnothing)^2F_L(b;f)\); division is by the full
\((\mathcal Z_D^\varnothing)^2\). This proves both the square and the
factor two. It is a contribution of an actual event, not an uncancelled
Wick product in place of the true fourth-order response.

Let \(B_K=\sum_{e\in\delta_D K}J_e\). Normalized spin partitions give
\(\theta_K^{-1}=E_{K\otimes L}e^{\sum_{e\in\delta_DK}J_e\sigma_{e_-}\sigma_{e_+}}\).
The exponential is at most \(e^{B_K}\). In its cosh/tanh expansion,
every remaining expectation factors into two nonnegative spin moments;
its empty coefficient is one. Consequently
\[
 e^{-2B_K}\le\theta_K^2\le
             \prod_{e\in\delta_DK}\operatorname{sech}^2J_e\le1.
 \tag{MN12}
\]
For homogeneous positive coupling, the upper bound is
\(\operatorname{sech}(\beta)^{2|\delta_DK|}\). The boundary penalty
therefore cannot be replaced by a positive region-independent constant
while allowing an unbounded number of boundary edges at fixed beta.
Different zero-cut events can overlap, so MN11 bounds may not simply
be added over K. MN6 is the separate disjoint decomposition.

For K={a} write \(\theta_a=\mathcal Z_{D\setminus\{a\}}^\varnothing/
\mathcal Z_D^\varnothing\). In MN3 with u=a,v=x differing from a,
the total source is \(b\triangle x\); a can be isolated in both
currents. Its exact contribution is
\[
 \operatorname{Cov}_D(\sigma_a\sigma_x,\sigma_a\sigma_b)
       \ge\theta_a^2G_{D\setminus\{a\}}(b,x),\qquad a\ne b,
 \quad x\ne a.
 \tag{MN13}
\]
This includes x=b, with a genuine double-vacuum source. The normalized
spin sum over a gives the sharper local estimate
\[
 \theta_a^{-1}
 =E_{D\setminus\{a\}}\cosh
                \left(\sum_{v:\,av\in E(D)}J_{av}\sigma_v\right)
 \le\cosh\left(\sum_{v:\,av\in E(D)}J_{av}\right).
 \tag{MN14}
\]
This finite-energy mechanism was already used in [WR26–27](https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-root-deletion-kernel-obstructions.md) for an
original double-vacuum singleton. Here its source cancellation in
MN13 is explicit and leaves the true punctured-hole two-point function.
In the cubic model a cut endpoint has at most five hole neighbours,
so \(\theta_a^2\ge\operatorname{sech}^2(5\beta_c)>0\) below criticality.

Both oriented singleton bounds from MN11 are valid, so define
\[
 \ell_{\rm star}(a,b;f)
 =\max\{2f_a\theta_a^2F_{D\setminus\{a\}}(b;f),
         2f_b\theta_b^2F_{D\setminus\{b\}}(a;f)\}
 \le\operatorname{Cov}_D(X_D^2,\sigma_a\sigma_b).
 \tag{MN15}
\]
Set this score to zero when a=b. Either orientation or their average
is also allowed. Their sum is not asserted to be a lower bound: their
ordered source rows overlap at (a,b) and (b,a). Nor is the punctured
potential replaced by F_D. Vertex deletion can disconnect source marks.

## 5. Exact port weighting retains the complete source amplitude

For the finite MP ports set
\[
 \mathcal A_2(S;f,q)=
 2\sum_{\substack{i<j\\a_i\ne a_j}}
       q_iq_jG_S(p_i,p_j)F_D(a_i;f)F_D(a_j;f).
 \tag{MN16}
\]
If this is positive, choose the pair i<j with probability
\(2q_iq_jG_S(p_i,p_j)F_D(a_i;f)F_D(a_j;f)/\mathcal A_2\),
then sample the genuine prior
\(Q^D_{a_i,f}\) in MN7. All zero summands are omitted. Let
\(\Pi_{S,f,q}\) be this joint pair/endpoint/current law and let
\(R=R_{a_i,a_j}(K;f)\). Equation MN8 gives exactly
\[
 \boxed{\qquad
 N_2(q;f)=\mathcal A_2(S;f,q)E_{\Pi_{S,f,q}}R,
 \qquad 0\le R\le1.
 \qquad}
 \tag{MN17}
\]
For clarity, its finite joint density at a positive pair channel is
\[
 \Pi(i,j,u,n_1,n_2)=
 \frac{2q_iq_jG_S(p_i,p_j)F_D(a_j;f)f_u}
      {\mathcal A_2(\mathcal Z_D^\varnothing)^2}
 \omega_D(n_1)\omega_D(n_2)
 1_{\{\partial n_1=a_i\triangle u,\ \partial n_2=\varnothing\}}.
\]
The actual pair-source partition cancels only after multiplication by
its correlation-weighted endpoint probability. Neither the original
internal D couplings nor their vacuum partition change with q.
If \(\mathcal A_2=0\), N2 is zero and no Pi is defined. Reversing the
root orientation of any chosen pair leaves its normalized mean unchanged.
The full amplitude \(F_D(a_i)F_D(a_j)\) remains. There is no coordinate
coefficient f_a lost from MN17; the difficulty is now the actual nested
surviving fraction, not an assumed lower bound for it.

For \(0<\tau\le1\), write
\(p_\tau(S;f,q)=\Pi_{S,f,q}(R\ge\tau)\) on positive-amplitude sets
and define the product \(\mathcal A_2p_\tau\) as zero elsewhere. Then
\[
 N_2(q;f)\ge\tau\mathcal A_2(S;f,q)p_\tau(S;f,q).
 \tag{MN18}
\]
This is a conditional probability at each deterministic S. Once S is
drawn from the original ambient Q, Pi is an additional, S-dependent
hole experiment. It is never identified with Q. Averaging it over a
different distribution of S would not pay an original-Q small-value
probability for N2. These are fresh auxiliary hole currents, not a
claim that the restrictions of the two ambient currents to the outside
of their complete component have acquired the new pair sources.

## 6. Fixed holes, actual internal currents and full summable sources

Now fix \(0<\beta<\beta_c\) in the cubic model, a finite S, and
\(D=\mathbb Z^3\setminus S\) with its prescribed free induced law.
Let \(g(x)=G_\beta(0,x)\) and \(\chi=\sum_xg(x)<\infty\).
Take genuine free boxes \(D_\Lambda=\Lambda\setminus S\) and a fixed
nonnegative \(f\in\ell^1\), with \(W_f=\sum_xf_x\).

Here is the internal current passage, rather than an identification of
formal infinite partition sums. For a fixed finite edge set E0, counts
\(m=(m_e)\) on it and a positive finite source channel A, current
expansion gives on every finite containing graph U
\[
 P_U^A(n_{E0}=m)=
 \frac{\prod_{e\in E0}J_e^{m_e}/m_e!}{G_U(A)}
 E_U\left[\sigma_{A\triangle\partial m}
            e^{-\sum_{e\in E0}J_e\sigma_{e_-}\sigma_{e_+}}\right].
 \tag{MN19}
\]
This is ND20's local count construction. For a fixed a,u joined by a
positive-coupling path in D, a fixed path contained in large boxes gives
\(G_{D_\Lambda}(a,u)\ge\alpha>0\) by GKS, with alpha the product of
its positive tanh couplings. For u=a take alpha=1. MN19 is bounded by
\(\alpha^{-1}e^{\sum_{E0}J_e}\prod_{E0}J_e^{m_e}/m_e!\), a summable
function of m. Local free-spin convergence therefore gives total
variation on every finite integer-count vector. These consistent
cylinders define the genuine infinite pair and vacuum currents.
If no such path exists, the source channel is zero in every box and in
the limit and is omitted. The construction retains positive even counts.

The same colouring proof as for MN3 gives the exact finite one-visit
identity
\[
 G_U(a,u)P_U^{a\triangle u,\varnothing}(v\in K)
               =G_U(a,v)G_U(v,u).
 \tag{MN20}
\]
It includes the vacuum endpoint u=a. Approximation of connections by
finite paths first gives the upper inequality in the infinite law.
The right side is bounded by g(v-a), whose sum is finite. Thus the
limiting K is finite almost surely, with
\(E|K|\le\chi/G_D(a,u)\). For any specified finite K, its complete
component event requires connectivity inside K and zero integer counts
on its finite edge boundary, so its probability converges by local count
total variation. The limiting probabilities on the countable space of
finite components sum to one. Restricting to finitely many atoms then
proves complete-component total variation and upgrades MN20 to equality.

At positive \(F_D(a;f)\), the endpoint weights
\(f_uG_{D_\Lambda}(a,u)/F_{D_\Lambda}(a;f)\) converge in total variation
to MN7, by the summable majorant f_u and convergence of their positive
normalizer. A finite endpoint restriction followed by the preceding
component argument proves joint total variation of the retained endpoint
and complete component in MN7. It does not need a uniform lower bound
on G_D(a,u) as u varies.

For a fixed finite K the genuine free potentials on
\(D_\Lambda\setminus K\) converge to those on \(D\setminus K\).
Truncating f by a tail of mass epsilon changes any such potential by at
most epsilon and a covariance with X_D squared by at most
\(4W_f\,\text{epsilon}\). The observable in MN8 is bounded by W_f.
Finite-component restriction and total variation therefore pass MN8
with the entire fixed source. MN9, MN16 and MN17 pass whenever their
normalizers are positive. At a zero normalizer the zero covariance
statement follows from the finite nonnegative sums and their moment
limits, without defining a degenerate probability.

For a fixed finite auxiliary cut region K, its exact ratio is defined
in infinite volume by the bounded local expectation
\[
 \theta_K=E_D\exp\left(-\sum_{e\in\delta_DK}
                                  J_e\sigma_{e_-}\sigma_{e_+}\right).
 \tag{MN21}
\]
It is the limit of the finite ratio in MN11. Thus MN11–15 and MN12's
two-sided cost also pass. No infinite partition function is used. This
allows any fixed finite K, including disconnected regions, but asserts
no uniform limit or positive uniform cut cost for growing K.

For the original random S below, S is finite almost surely; its port
list is finite and MN8–18 hold for each of its actual induced holes.
All scores and conditional probability functions are measurable on that
countable set of finite S. These are fixed-parameter facts, established
before any R-dependent scaling. No growing-hole tightness is inferred.

## 7. The one-square-cost comparison and the original small-loss interface

For the finite ports define exactly the index-zero matrices and cost
\[
 (A_0)_{ij}=1_{i\ne j}\sqrt{q_iq_j}G_S(p_i,p_j),\qquad
 (B_0)_{ij}=1_{i\ne j}\sqrt{q_iq_j}G_D(a_i,a_j),\qquad
 E_\partial=\tfrac12(\|A_0\|_F^2+\|B_0\|_F^2).
 \tag{MN22}
\]
Only the index diagonal is removed. Physical coincidences persist.
PH11's candidate score is
\(e^{-1/2}N_2/(1+2E_\partial)\). We record the needed proof from the
already accepted [MP loop theorem](https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/multiport-wick-loop-normalizer-and-response.md), so no PH review verdict is presumed.
Entrywise positivity and Frobenius Cauchy–Schwarz give, for k>=1,
\[
 0\le\operatorname{Tr}((A_0B_0)^k)
 \le\|A_0\|_F\|B_0\|_F
       (\|A_0\|_{\rm op}\|B_0\|_{\rm op})^{k-1}
 \le E_\partial^k.
\]
Set \(t=(1+2E_\partial)^{-1}\) and reduce the actual comparison
transmissions to \(\sqrt t\,q_i\). The spectral radius is at most
\(tE_\partial<1\), and its MP loop sum is at most
\(tE_\partial/[2(1-tE_\partial)]<1/2\) when the cost is positive.
If it is zero the loop sum vanishes. MP's shared-denominator theorem
therefore gives
\[
 d_{H,S}(f)\ge c_\partial(S;f,q):=
       \frac{e^{-1/2}N_2(q;f)}{1+2E_\partial},\qquad
 \Delta\ge T+c_\partial.
 \tag{MN23}
\]
The finite Frobenius argument and choice of reduction are credited to
the PH formation by root and geometry_bridge. They are not new claims
of this manuscript. The proof above only invokes MP's accepted complete
loop comparison. PH's additional original cost-moment theorem is not a
premise of the results below while PH's own acceptance remains separate.

For each pair choose a nonnegative \(\ell_{ij}\) bounded by its true
covariance, and set it to zero for coincident exterior endpoints. Put
\[
 N_\ell=\sum_{i<j}q_iq_jG_S(p_i,p_j)\ell_{ij},\qquad
 h_\ell=\frac{e^{-1/2}N_\ell}{1+2E_\partial}\le d_{H,S}(f).
 \tag{MN24}
\]
This includes MN15, chosen MN11 regions, their per-pair maxima and
convex combinations. It does not authorize adding overlapping event
scores. Fixed finite-hole and source limits pass MN22–24 directly.

Now retain the original full Gaussian and critical normalizers
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 C=E_{\beta_c}^{\rm f}X_w^2,\quad\lambda=C/W,\quad
 \beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c),\quad R\ge1,\quad s>0,
\]
\[
 \nu=\lambda^{-1}\sum_yG_\beta(0,y)P^{\varnothing,0\triangle y},
 \qquad D_\chi=\chi/\lambda,\qquad Q=\nu/D_\chi,
 \qquad r_S=\Delta_S(w)/C.
 \tag{MN25}
\]
S is the complete positive-count component of physical zero. At y=0
both currents are vacuum; the root stays present. All surviving spin
edges and the full w remain. The loss is at this beta; only C is
critical. No endpoint factor w_y is inserted. The auxiliary internal
Pi in MN17 is conditional on this S and does not change MN25.

Take the full original cut with q_i=tanh beta in MN16–23. For any
eta>=0, the actual pointwise implication is
\[
 \{r_S\le\eta\}\subset
 \{T_S\le\eta C,\quad
   \tau\mathcal A_2p_\tau
      \le e^{1/2}(1+2E_\partial)(\eta C-T_S)\}.
 \tag{MN26}
\]
The amplitude-zero convention is the one in MN18. For any L>=0,
\[
 Q(r_S\le\eta)\le Q(E_\partial>L)
 +Q\{T_S\le\eta C,\quad
        \tau\mathcal A_2p_\tau
          \le e^{1/2}(1+2L)(\eta C-T_S)\}.
 \tag{MN27}
\]
Bad cost uses a strict threshold; the retained small-loss event uses
closed thresholds and keeps equality atoms. No independence of these
quantities is assumed. Original nu masses are the displayed probabilities
times their true D_chi. This rewrites the unresolved original numerator
event as an explicit nested surviving-potential event. It does not bound
that probability or its required bottom-tail integral.

## 8. A rigorous source-budget obstruction for this specific certificate

Set \(F_x=\sum_uw_uG_\beta(x,u)\) in the full lattice. The accepted
ORX3 proof gives \(0\le F_x\le F_0\) for every real R>0. It uses the
nonnegative Fourier transforms of the summable covariance and the full
discrete Gaussian; it assumes no radial monotonicity and no Fourier
positivity on a hole. Thus every true induced-hole potential is at most
F0 and \(F_0\le\chi\).

For MN15, \(w_a\le1\) and \(\theta_a\le1\) give
\(0\le\ell_{\rm star}\le2F_0\). More generally a chosen MN11 region
with \(\sum_{u\in K}w_u\le k_R\) has
\(F_K(a;w)\le k_R\), hence \(\ell_K\le2k_RF_0\).
Per-pair maxima or convex combinations of such regions retain this
same ceiling. Reversing orientation is allowed if the corresponding
anchoring region satisfies the same source-mass budget. A bound on its
cardinality by k_R suffices, but the asserted condition is its actual
source mass.

We prove the following general algebraic bound. If all chosen pair
scores in MN24 satisfy \(0\le\ell_{ij}\le2k_RF_0\), then, writing
\(a=\|A_0\|_F\) and \(q_{\max}=\max_iq_i\),
\[
 \begin{split}
 N_\ell&\le k_RF_0\sum_{i\ne j}q_iq_jG_S(p_i,p_j)\\
 &\le k_Rq_{\max}F_0\sqrt{m(m-1)}\,a
 \le k_Rq_{\max}F_0m a,\\
 h_\ell&\le e^{-1/2}k_Rq_{\max}F_0m\frac{a}{1+a^2}
       \le\tfrac12e^{-1/2}k_Rq_{\max}F_0m
       \le3e^{-1/2}k_RF_0|S|.
 \end{split}
 \tag{MN28}
\]
For the second inequality,
\(q_iq_jG_S=\sqrt{q_iq_j}(A_0)_{ij}\le q_{\max}(A_0)_{ij}\),
and Cauchy–Schwarz sums its m(m-1) entries. The denominator satisfies
\(1+2E_\partial\ge1+a^2\); also \(a/(1+a^2)\le1/2\).
Finally a cubic cut has at most six incidences per S vertex and
\(q_{\max}\le1\). Empty and one-edge lists have zero numerator and
are handled directly, without a maximum over an empty transmission list.

The bound is uniform over every admissible q and allowed choice of
scores. Hence it also bounds their supremum whenever used as a
measurable score on the countable set of finite S. That supremum still
lies below the true d, since each constituent does. This does not assert
uniform finite-volume convergence for a supremum over growing cut
regions. For the finite singleton choices and compact transmission box,
coefficient convergence at fixed S is uniform and does pass the maximum.

The exact original one-visit law, already EFNR18/WR18/ORX5, is
\[
 Q(x\in S)=g(x),\qquad E_Q|S|=\chi,
 \qquad E_QT_S\le2F_0^2.
 \tag{MN29}
\]
Indeed finite switching gives the undivided visit mass
\(G_H(0,x)G_H(x,y)\); after its fixed-subcritical component limit,
summing the actual endpoint row yields \(\chi g(x)\).
In a finite box the probability is instead
\(G_H(0,x)\chi_H(x)/\chi_H(0)\); distinct finite-root susceptibilities
are not identified. Tonelli gives the stated mean. The touch obeys
\(T_S=2\sum_{x\in S}w_xF_x-\sum_{x,z\in S}w_xw_zG(x,z)\).
Using the visit identity and \(F_x\le F_0\) proves its last bound.

More generally let a nonnegative score h obey
\(h_S\le A_RF_0|S|\), with deterministic \(A_R\ge0\). Its inverse
expression is well-defined since \(T_S\ge1\). Jensen and MN29 give
\[
 \mathcal B_h:=\nu\sqrt{\frac C{T_S+h_S}}
 \ge\frac{D_\chi\sqrt C}{\sqrt{2F_0^2+A_RF_0\chi}}
 \ge\frac{D_\chi\sqrt C}{\sqrt{(2+A_R)F_0\chi}}.
 \tag{MN30}
\]
This argument needs no assumption that h is a valid loss lower bound.
If it is one, then separately \(\mathcal J:=\nu\sqrt{C/\Delta_S}\le
\mathcal B_h\). The lower bound on B_h cannot be reversed into a lower
bound on J.

Use the accepted all-real-scale facts in ORX8 and ORX Section 7,
\(D_\chi\ge1/s\), \(\lambda_R\le L R^2\) with a fixed finite L,
and the complete Gaussian comparison in SX20–24,
\(F_0\le2^{3/2}\lambda_R\). These retain the same subcritical beta
and critical lambda. Also \(W_R\ge e^{-3/2}R^3\), by restricting to
the integer cube of coordinate absolute values at most floor(R).
Squaring MN30 and using \(C=W\lambda\) gives
\[
 \boxed{\quad
 \mathcal B_h^2\ge
  \frac{\chi W}{(2+A_R)F_0\lambda}
  \ge\frac{W}{2^{3/2}s(2+A_R)\lambda}
  \ge\frac{e^{-3/2}}{2^{3/2}Ls}\frac R{2+A_R}.
 \quad}
 \tag{MN31}
\]
The step \(\chi\ge\lambda/s\) uses the actual row mass; setting that
mass to one would give a different argument. The fixed constant L is
the retained accepted scale bound, not a new critical exponent claim.

For the singleton construction, or its supremum over admissible q,
MN28 permits \(A_R=3e^{-1/2}\). Its B therefore grows at least as a
positive fixed-s constant times sqrt(R). For chosen cut-region scores
of source mass at most k_R, it permits \(A_R=3e^{-1/2}k_R\).
If any such expression is bounded by a fixed M on an admissible tail,
MN31 forces
\[
 2+3e^{-1/2}k_R\ge
       \frac{e^{-3/2}}{2^{3/2}LsM^2}R.
 \tag{MN32}
\]
Thus bounded source budgets cannot make this particular certificate
bounded. This necessity is neither sufficient nor a statement about all
research routes. Even a growing budget must still pay MN12's true cut
cost and the original event probabilities.

For the unoptimized singleton score at fixed R,s, the original finite
row also converges: at fixed finite S all port potentials and ratios
converge by Section 6, and so do the finite maximum and T. The inverse
integrand is bounded by sqrt(C), and the endpoint majorant is
\(\sqrt C\,G_\beta(0,y)/\lambda\). Complete-component total variation
and summation therefore pass this actual nu row. For the compact
transmission supremum, the fixed-S uniform coefficient argument above
gives the same passage. No moment-uniformity assumption on moving S
is inferred merely from MN29.

## 9. Direct credit, formation roles and precise remaining scope

The current-component factorization, source cancellation and four-spin
identities are credited to the already accepted EFNR/ND interfaces.
The writer newly read ND's entire 533-LF published body for the exact
deduplication in MN10. Its native/bare source-average theorem is not
used as an original-Q response lower-tail result. WR's whole 452-LF
published body was newly read, repairing the one displayed gap at
WR30–32; WR26–27 already contain the double-vacuum star finite-energy
bound. This manuscript does not rebrand it as a new singleton theorem.

The writer newly read the entire unchanged MP author body, 373 LF,
and retains the earlier actual complete MP independent review,
author acceptance and reviewer verification at their exact identities.
MP's complete common-denominator loop comparison is the direct input
to MN23, not a source-independent sum of port bounds. MP130 publication
is a fact reported by root and bound by its receipt, not a new remote
read by this writer. The older all-order Wick/clock proofs are not
claimed newly read or independently reviewed during this continuation.

PH's whole 579-LF main, full 438-LF source record, 123-LF formation
ledger, author freeze and actual freeze readback were personally read
before this work. Its formation roles and still separate review status
are retained. MN22–23 reprove the needed finite consequence from MP
and credit PH. No prospective PH verdict or adoption of PH's other
cost-moment claims is inserted. The complete SX339, ORX283 and LNR197
bodies were newly read for the actual Gaussian, row and scale boundaries.
Their prior accepted contracts retain their completed roles; their
ancestor references do not become new personal whole-source readings.

A bounded own-unit/intake text search for isolation, zero stars and
related covariance expressions was used only to locate direct matches.
The broad first search was clipped; no claim of a complete search-output
reading or repository-wide priority rests on it. The actual relevant
whole bodies just listed were then read. There was no new primary-paper
import or recursive ancestor audit. Exact paths, hashes and reading
intervals are supplied by the [companion source record](../input/batch132-source-index.json)
and [formation ledger](../input/batch132-source-index.json).

Root proposed the a-star source-cancellation route, the one-square-cost
anchored-score ceiling and its original-row Jensen chain, and the nested
surviving-potential expression. The writer independently derived the
general zero-cut event contribution, its two-sided boundary cost, the
complete-component activity expansion, bounded-source-region extension,
and the full fixed-hole/source passage; the two actors' component
factorization observations overlapped during formation. The writer
identified the exact ND19 deduplication and verified the proposed
constants and scope. Both are formation authors, with zero independent
review votes on this manuscript.

The bounded-certificate obstruction is restricted to the single
\(1+2E_\partial\) denominator and the specified per-pair source budget.
It does not cover MP's sharper actual loop cost, PH's stronger two-norm
cost, arbitrary collections of correctly paid disjoint components, or
all local-response arguments. It does not exclude a growing certificate
that could be useful at some separately controlled growing magnetic
amplitude. No relation between a critical defect and R is proved here.

The full-amplitude MN17 route remains available, but its nested
surviving fraction and the necessary original-Q joint probability in
MN27 remain unpaid. No inverse small-loss integral, uniform actual J
upper bound, joint magnetic remainder, Binder floor, fixed pure power,
unique full real-mesh non-Gaussian field law or conformal hierarchy is
proved. The previously paid conditional field-law-to-required-Schwartz-
moments implication remains paid and is not reopened.

Formation writing was confined to `intake/multiport_numerator_frontier/`.
No MP, PH, other frozen object, other unit, navigation, Forum or remote
object is modified. No mathematical program, numerical scan, simulation,
current/graph enumeration, CAS or formal checker is used. Code concerns
documents, JSON, byte identities and timestamps only. AGENTS.md was
personally read; AGENTS2.md was not opened. The complete nonforming
review, actual author acceptance and verification are preserved in the linked MN review reader.
