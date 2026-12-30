# Actual occupied branches: conditional parity concentration and exponential activity

Research batch 27, **Ising 3.3.2**, from the verified 551-file own baseline at remote main 124453281b0ab0f722675717893e5a2ae3d5ed6f. The branch-path contributor proved the conditional product-law concentration. Root reconstructed it, combined it with constant-rate WC clocks to obtain exponential occupied-branch activity, and proved the internal-record accepted-budget extension in §8. The two-visit auditor supplied the improvement from conditioning one complete current to conditioning both current parities. The [input audit](occupied-branch-input-audit.md) records that contribution; a [separate complete non-author review](review-occupied-source-components.md) checks this manuscript and the [localized mass companion](occupied-branch-local-mass.md). Other units remain read-only.

This is the proof, not its own independent review. All statements below concern the complete positive-support component of a sourced current plus a vacuum current. They make no assertion about branching of the first current's native odd-edge component.

## 1. Read inputs and notation

The following existing own documents were read for the displayed inputs:

- work/weighted-clock-source-mass.md, especially WC1--WC9 and its fixed-source/full-source limit passage: the general deterministic-rate Laplace inequality is an existing theorem.
- work/native-path-capacity-anchor.md, §§1--4: the augmented one-/two-visit formula, and the different native-component record required by the physical capacity lower bound, are existing inputs. No new two-visit estimate is claimed here.
- work/source-component-branch-count.md, BN1--BN26: its adopted induced-branch activity estimate, subsequent elementary implications and complete-component limit method are existing inputs. This contribution does not claim to have independently re-proved the underlying peer's activity enumeration.

Let H be a finite induced subgraph of the cubic lattice, with one fixed coupling \(\beta>0\). Let \(w\ge0\) be nonzero. Retain exactly the original ordered endpoint mixture
\[
Q_{w,H}
=\sum_{a,b\in H}\frac{w_aw_bG_H(a,b)}{V}
 P_H^{a\triangle b,\varnothing},\qquad
V=\sum_{a,b}w_aw_bG_H(a,b).
\tag{OA1}
\]
The two currents \(n_1,n_2\) are independent conditional on the ordered marks. Their complete union-positive-support component at the marked a is K, including attached vacuum pieces. When \(a=b\), the marked vertex remains and both boundaries are empty.

Define three different quantities:
\[
n=|K|,\qquad
b=\#\{z\in K:\deg_{H[K]}z\ge3\},\qquad
\widehat b=\#\{z\in K:
 \deg_{\operatorname{supp}(n_1+n_2)}z\ge3\}.
\tag{OA2}
\]
Thus \(0\le\widehat b\le b\). The second graph is the actual occupied union graph, so its degree counts distinct occupied edges, not current multiplicity. Neither b nor \(\widehat b\) counts branches of the native odd first-current component.

Write
\[
e_w=\frac{\sum_z w_z^2}{V},\qquad
m=\max_z w_z,\quad W=\sum_z w_z,\quad
\mathsf S=\frac{V}{mW}.
\tag{OA3}
\]
Then \(e_w\mathsf S\le1\). The quantitative activity input adopted by BN is, for fixed constants \(\varepsilon,c_0,C_0>0\),
\[
E_Q[e^{c_0 n};\,b\le\varepsilon n]\le C_0e_w.
\tag{OA4}
\]
For the currently adopted theorem this applies when \(0<\tanh\beta\le13/50\). The adopted upstream result is [unit 3.3.5, AI2 and AI11–AI29](https://github.com/TheorySwampland/ising-model/blob/1ceed41df13de010e0050c2f52e16c7a84474de0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/accepted-interaction-response.md), Git blob a47a6371f109c67a4e20d37ed7e4e600166f5905. Its complete proof was reconstructed in batch 26; this batch retains that adoption. The critical applicability uses the same retained IP certificate \(\beta_c<13/50\), not a numerical temperature estimate. The new conditional comparison itself does not require this upper bound on \(\beta\).

## 2. Exact conditional product law

Condition on the ordered marks and on both complete parity fields
\(\pi_i(e)=n_i(e)\bmod2\). Given a compatible parity configuration, the integer values on different edges and in the two currents are independent. Indeed, the parity configuration already determines the boundary constraint, and the remaining current weight is the product of \(\beta^{n_i(e)}/n_i(e)!\) with each edge restricted to its prescribed parity.

If either parity at e is odd, the union edge is occupied deterministically. If both parities are even, its conditional probability of being empty is
\[
\left(\frac{1}{\cosh\beta}\right)^2,
\]
because each even-truncated edge count has zero probability \(1/\cosh\beta\). Hence the remaining union-edge indicators are independent Bernoulli variables with parameter
\[
p=1-\operatorname{sech}^2\beta=\tanh^2\beta,
\qquad \theta=p^3=\tanh^6\beta>0.
\tag{OA5}
\]
This strengthens the \(1-\operatorname{sech}\beta\) parameter obtained if one instead fixes the entire first current. The same exact parity/padding representation already appears in [unit 3.3.4, GG33–GG37](https://github.com/TheorySwampland/ising-model/blob/124453281b0ab0f722675717893e5a2ae3d5ed6f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md), for two original sourced currents and an adaptive bridge application. Root read that complete finite bridge section and the following limiting/scope section after the initial derivation. We credit this existing representation; the new use here is conditioning the complete augmented component and combining branch concentration with the old activity and clock bounds. The proof uses conditional independence of edge indicators; it does not assert FKG for the unconditioned random-current law.

Now also condition on \(K=S\), for a finite set S having positive conditional probability. Every edge crossing from S to its complement must be empty. Thus a fixed-open parity edge on that boundary would make the fiber impossible, and is automatically excluded in a compatible fiber. The boundary Bernoulli variables are forced to zero.

Inside S, the only extra event is that the union of the fixed-open edges and the internal Bernoulli edges connects every vertex of S to its marked a. Denote this event by \(C_S\). It is increasing in the independent internal Bernoulli variables. Outside variables are unrestricted, and boundary variables are independent of the internal variables before this conditioning. Therefore the conditional internal law is exactly
\[
\text{internal product law conditioned on }C_S.
\tag{OA6}
\]
Product Harris gives stochastic domination of the original internal product law: for every bounded increasing internal function \(\Phi\),
\[
E[\Phi\mid C_S]\ge E\Phi.
\tag{OA7}
\]
The corresponding inequality is reversed for bounded decreasing functions. This just uses
\(\operatorname{Cov}(\Phi,1_{C_S})\ge0\) in a product measure. Source sampling, boundary cancellation and outside partition sums do not introduce an additional internal factor after the stated conditioning.

## 3. Internal stars and the two-color estimates

For every induced branch vertex \(z\in S\), choose deterministically three of its incident internal edges; for example use the first three in a fixed coordinate ordering. Let \(I_z\) indicate that all three chosen edges are occupied. Then
\[
T=\sum_{z:\deg_{H[S]}z\ge3}I_z\le\widehat b.
\tag{OA8}
\]
Under the internal product law each \(I_z\) has success probability at least \(\theta\). Color vertices by the parity of the sum of their coordinates. The edge sets of stars centered at distinct vertices of the same color are disjoint. They may share a neighboring vertex, which causes no dependence between independent edge variables. Thus each color class consists of independent indicators.

### 3.1 A conditional binomial lower comparison

Choose the color having more induced branch vertices, using a deterministic tie rule. It contains \(j\ge\lceil b/2\rceil\) centers. Its independent star indicators dominate independent Bernoulli variables of parameter \(\theta\). Since the full occupied branch count dominates their sum, and conditioning on \(C_S\) only raises increasing functions, we have
\[
\widehat b\ \text{conditionally stochastically dominates}\
\operatorname{Binomial}(\lceil b/2\rceil,\theta).
\tag{OA9}
\]
This holds after fixing both parities, marks and S. Since its right side depends on S only through b, it also holds after averaging the parity and endpoint data conditional on \(K=S\).

### 3.2 A sharper Laplace comparison using both colors

Using all centers avoids a factor two in the small-parameter Laplace scale. For \(s\ge0\), first apply OA7 to the decreasing function \(e^{-sT}\), and then Cauchy--Schwarz to the two color sums. The independent product within each color gives
\[
\begin{split}
E[e^{-s\widehat b}\mid \text{marks, parities},K=S]
&\le E_{\rm prod}e^{-sT}\\
&\le
\left(E_{\rm prod}e^{-2sT_{\rm even}}\,
      E_{\rm prod}e^{-2sT_{\rm odd}}\right)^{1/2}\\
&\le[1-\theta(1-e^{-2s})]^{b/2}\\
&\le \exp[-\tfrac{\theta}{2}(1-e^{-2s})b].
\end{split}
\tag{OA10}
\]
No independence between the two color sums is used. This is a Laplace comparison, not a claimed stochastic domination by twice a binomial variable.

Since \(1-e^{-2s}\ge2s-2s^2\), exponential Markov and the choice \(s=\eta/2\) imply, for \(0<\eta<1\),
\[
Q\{\widehat b\le(1-\eta)\theta b
 \mid\text{marks, parities},K=S\}
\le e^{-\eta^2\theta b/4}.
\tag{OA11}
\]
For b=0 the right side is one and the assertion remains valid. In particular,
\[
Q\{\widehat b\le\theta b/2\mid K=S\}
\le e^{-\theta b/16}.
\tag{OA12}
\]
One also has \(E[\widehat b\mid K=S]\ge\theta b\) by the individual star lower bounds.

## 4. Constant-rate WC closes exponential low-branch activity

This is the root's combination of the preceding conditional bound with the existing general-rate WC theorem. In WC3 take \(\rho_z=1\) at every vertex of H. Its quantities are then
\[
A_\rho=\sum_z w_z^2,\qquad S_\rho=1/e_w,\qquad
R_\rho(K)=|K|=n.
\]
Thus WC5 gives the exact useful bound
\[
E_Qe^{-u n}\le\frac{e_w}{e_w+u}\quad(u\ge0).
\tag{OA13}
\]
This does not require the observing source to be constant, nor does it change the source mixture.

Set
\[
\varepsilon_{\rm occ}=\frac{\theta\varepsilon}{2},
\qquad
c_{\rm occ}=\min\{c_0,\theta\varepsilon/32\},\qquad
\mathcal A_{\rm occ}=\{\widehat b\le\varepsilon_{\rm occ}n\}.
\tag{OA14}
\]
On the induced low-branch event \(\mathcal A_{\rm ind}=\{b\le\varepsilon n\}\), OA4 bounds
\(E[e^{c_{\rm occ}n};\mathcal A_{\rm ind}]\le C_0e_w\).

On its complement, \(b>\varepsilon n\), membership in \(\mathcal A_{\rm occ}\) implies \(\widehat b<\theta b/2\). Conditional on S, OA12 therefore bounds its probability by
\[
e^{-\theta b/16}\le e^{-\theta\varepsilon n/16}.
\]
Multiplying by \(e^{c_{\rm occ}n}\), averaging S, and using OA13 at \(u=\theta\varepsilon/32\), gives
\[
\begin{split}
E[e^{c_{\rm occ}n};\mathcal A_{\rm occ}\cap\mathcal A_{\rm ind}^c]
&\le E e^{-\theta\varepsilon n/32}\\
&\le \frac{e_w}{e_w+\theta\varepsilon/32}
\le\frac{32}{\theta\varepsilon}e_w.
\end{split}
\]
Consequently the following actual occupied-branch activity estimate is proved:
\[
\boxed{
E_Q[e^{c_{\rm occ}|K|};
 \widehat b\le\varepsilon_{\rm occ}|K|]
\le C_{\rm occ}e_w,\qquad
C_{\rm occ}=C_0+\frac{32}{\theta\varepsilon}.
}
\tag{OA15}
\]
It is uniform over finite H and original sources w at a fixed \(\beta>0\) satisfying the adopted activity range. It is also uniform on any compact coupling interval bounded away from zero within that range. No constant uniform as \(\beta\downarrow0\) is asserted.

This is stronger than a positive-probability bound. It upgrades the old exponential exception class from induced ambient branching to actual occupied union branching. It does not use the augmented two-visit inequality; that older inequality remains useful for the separate weighted local positive-probability argument.

## 5. Consequences and their exact extent

Equation OA15 has exactly the form of the old BN input, with \((b,\varepsilon,c_0,C_0)\) replaced by \((\widehat b,\varepsilon_{\rm occ},c_{\rm occ},C_{\rm occ})\). On \(\mathcal A_{\rm occ}^c\),
\[
\widehat b>\varepsilon_{\rm occ}|K|
\ge(\varepsilon_{\rm occ}/m)\sum_{z\in K}w_z.
\]
Thus the existing BN elementary arguments, now applied to OA15 and the same WC source-mass law, give:
\[
Q\{\widehat b\le\varepsilon_{\rm occ}a\mathsf S\}
\le ae^{1-a}+Ce_w,\qquad 0<a\le1,
\tag{OA16}
\]
\[
E_Qe^{-t\widehat b/(\varepsilon_{\rm occ}\mathsf S)}
\le\frac1{1+t}
+Ce_w\min\{1,t/\mathsf S\},\qquad t\ge0.
\tag{OA17}
\]
Here and below C may depend on the fixed critical coupling and the adopted activity constants.

The same regularization by one is necessary. A singleton has \(\widehat b=0\), and the exact singleton formula retained in BN17 gives
\[
c_*e_w\le Q(|K|=1)
\le Q(\widehat b=0)
\le Q(\mathcal A_{\rm occ})\le Ce_w.
\tag{OA18}
\]
Therefore all unregularized negative moments of \(\widehat b\) are infinite. For \(0<r<1\), repeating the nonnegative gamma-integral proof gives
\[
E\left(\frac{\varepsilon_{\rm occ}\mathsf S}{1+\widehat b}\right)^r
\le\Gamma(1-r)+Ce_w(\varepsilon_{\rm occ}\mathsf S)^r.
\tag{OA19}
\]
For \(\mathsf S\ge1\), the corresponding first regularized reciprocal moment is at most \(C\log(2+\mathsf S)\); every fixed \(r>1\) is at most \(C_r\mathsf S^{r-1}\). The latter is also a lower order bound in the Gaussian application because of the singleton atom and \(e_N\mathsf S_N\to2^{-3/2}\). The r=1 endpoint is not settled by these estimates.

For the canonical full Gaussian source at \(\beta_c\), the retained comparisons give
\(\mathsf S_N\asymp\chi_N\), \(e_N\asymp1/\mathsf S_N\), and \(e_N=o(N^{-4/3})\), for all large real N. Thus OA16 gives
\[
\lim_{a\downarrow0}\limsup_{N\to\infty}
 Q_N\{\widehat b/\mathsf S_N\le a\}=0.
\tag{OA20}
\]
Equivalently, each confidence tolerance has its own positive fraction. A single positive fraction with probability tending to one is not asserted.

The global actual occupied count has infinite mean at every fixed real \(N\ge1\). One route is \(E[\widehat b\mid K]\ge\theta b\) together with the established BN26. Another route uses the unconditional fixed ambient-star lower bound at every vertex and the already established critical bubble occupation identity. Either route concerns extended expectations. Almost sure finiteness of K is consistent with this statement.

## 6. Finite-volume passage needs support records

No global parity-conditioned statement in infinite volume is required. Prove OA15 first in finite true free graphs and pass this final nonnegative bound.

Fix N and a finite source cutoff. The already adopted reflected screen gives a uniform small escape probability outside a sufficiently large localization cube, after the outer graph is sufficiently large. Within a fixed cube there are only finitely many records consisting of a component vertex set S and its binary internal union-edge support. The event of any such exact complete support record additionally forces all crossing collar edges to be zero; it is therefore a cylinder event in finitely many current counts. Established finite-pair current convergence passes each such event.

Summing over the finite family inside the localization cube, then bounding the escape tails, gives total-variation convergence of the complete binary support records. This refinement is necessary because the vertex set alone does not determine \(\widehat b\). The local input is convergence of the genuine finite integer-current law, not a parity-only model. No new integer-count tail estimate is needed once one observes only finitely many binary supports. For every fixed finite S, the bounded quantities \(\widehat b1_{\{K=S\}}\) and its conditional Laplace tests also pass in these finite support records. Their inequalities, summed over the countable finite S after passage, justify the conditional and extended-mean consequences in the actual infinite law.

Pass first a bounded truncation of \(e^{c_{\rm occ}|K|}1_{\mathcal A_{\rm occ}}\), and then use monotone convergence. Next remove the finite source cutoff at this fixed N. The endpoint mixtures converge in total variation with error
\(1-V_{N,L}/V_N\), and they use the same infinite finite-pair current kernel. Thus complete support observables inherit this bound. The deterministic e-parameters converge.

Only after this fixed-N construction should N vary. The moment and tail statements above can then be derived in the actual infinite law from the passed activity estimate and existing WC, rather than passing moving thresholds or unbounded moments directly through local weak limits.

## 7. Weighted variant and unresolved spatial/native gaps

The conditional star proof also has a weighted version. For a deterministic observing weight \(f_z\ge0\) with \(f_z\le m_f<\infty\), put
\[
B_f(S)=\sum_{z\in S:\deg_{H[S]}z\ge3}f_z,\qquad
L_f=\sum_{z\in K:\deg_{\operatorname{supp}(n_1+n_2)}z\ge3}f_z.
\]
The two-color Cauchy--Schwarz proof gives, on each compatible fiber,
\[
E[e^{-sL_f}\mid K=S,\text{marks, parities}]
\le \prod_{z\in S:\deg_{H[S]}z\ge3}
 [1-\theta(1-e^{-2sf_z})]^{1/2}
\le
\exp\!\left[-\frac{\theta}{2m_f}
 (1-e^{-2sm_f})B_f(S)\right].
\tag{OA21}
\]
For \(m_f>0\), the final inequality is the chord bound for the concave function \(1-e^{-2sx}\) on \([0,m_f]\). The case \(m_f=0\) is trivial. For \(0<\eta<1\), Chernoff consequently gives
\[
Q\{L_f\le(1-\eta)\theta B_f(S)\mid K=S,\text{marks, parities}\}
\le
\exp[-\eta^2\theta B_f(S)/(4m_f)].
\tag{OA22}
\]
This transfers an available *induced weighted branch mass* lower bound to an occupied weighted mass bound. The global activity theorem controls the total count, and does not itself supply such a lower bound in every prescribed macroscopic window. Branch-rich parts of a connected graph may lie far outside the observer's region. Therefore this calculation alone does not upgrade the separate local weighted positive-probability result to local high-confidence tightness away from zero.

The distinction from native odd branching is particularly sharp here. Both parity graphs are held fixed throughout the conditional concentration argument. Every probabilistic branch improvement can occur solely by opening edges whose two currents are even. In particular, the first current's native odd component can remain a path on that entire fiber. The new result provides no lower bound on the native weighted Green capacity required by the physical collision inequality in the old native-path-capacity note.

Likewise, a one-component occupied-branch estimate gives no contact count for two independently sampled or surviving components, and no upper bound for the accepted partition-interaction budget of two dense components. The required positive pair response, positive Binder amplitude, fixed power normalization, unique full-mesh field law and full conformal/OS conjunction remain unresolved.


## 8. The accepted interaction budget keeps the occupied internal record

The activity event now depends on occupied edges inside K, whereas the old induced event depended only on its vertex set. Its use in an accepted pair budget therefore needs the actual internal-record identity. This section proves that identity before making the replacement.

Let \(Z_A\) be the sourceless current partition function on the induced graph A, equivalently the spin partition divided by \(2^{|A|}\). For an admissible complete component record
\(\mathfrak r=(a,b,K,n_1|_{E(K)},n_2|_{E(K)})\), put
\[
\operatorname{wt}(\mathfrak r)
=\prod_{e\in E(K)}\frac{\beta^{n_{1,e}+n_{2,e}}}{n_{1,e}!n_{2,e}!},
\qquad D=H\setminus K.
\]
The union support connects all K to a, the internal boundaries are \(a\triangle b,\varnothing\), and the crossing counts are zero. Both marks belong to K; canceled marks remain. Source sampling cancels its two-source current normalizer, and the two exterior currents are sourceless. Hence the exact record mass is
\[
Q_{w,H}(\mathfrak r)
=\frac{w_aw_b\,\operatorname{wt}(\mathfrak r)\,Z_D^2}
       {V_HZ_H^2}.
\tag{OA23}
\]

In the genuine two-step deletion law \(\mathsf P_2\), draw this record, then draw \(\mathfrak s=(c,d,L,\ldots)\) under \(Q_{w,D}\), with unchanged source coefficients on D. A remainder with \(V_D=0\) uses a cemetery record. Define the actual accepted subprobability
\[
d\mu=\frac{V_D}{V_H}\,d\mathsf P_2.
\]
It assigns zero mass to the cemetery case. For two nonempty records, let \(E=H\setminus(K\cup L)\). Multiplying the two versions of OA23 gives
\[
\mu(\mathfrak r,\mathfrak s)
=\frac{w_aw_bw_cw_d\,
 \operatorname{wt}(\mathfrak r)\operatorname{wt}(\mathfrak s)\,Z_E^2}
 {V_H^2Z_H^2}.
\tag{OA24}
\]
This is symmetric under exchanging the complete records, including their marks and internal occupied edges. Consequently both marginals satisfy
\[
\mu(d\mathfrak r)
=Q_{w,H}(d\mathfrak r)\frac{V_{H\setminus K}}{V_H}
\le Q_{w,H}(d\mathfrak r).
\tag{OA25}
\]
The inequality follows from the ferromagnetic covariance comparison for the restricted, unchanged source. It does not use current-support FKG.

To identify the peer's original accepted law, let \(P=Q_{w,H}\otimes Q_{w,H}\) be the independent full-record law and put, on disjoint K,L,
\[
W_H(K,L)=
\frac{Z_HZ_{H\setminus(K\cup L)}}
     {Z_{H\setminus K}Z_{H\setminus L}}.
\]
Equations OA23–OA24 give exactly
\[
d\mu=1_{\{K\cap L=\varnothing\}}W_H(K,L)^2\,dP.
\tag{OA26}
\]
Thus this is the source-averaged instance of AI1. The acceptance factor has been retained, even when it exceeds one pointwise as a density relative to P.

Write \(\mathcal E_{\rm occ}\) for the event that at least one record belongs to \(\mathcal A_{\rm occ}\). For \(\mathsf P_2\), include the cemetery case in this event. OA15 implies
\[
Q(\mathcal A_{\rm occ})
+E_Q[|K|;\mathcal A_{\rm occ}]\le C e_w.
\]
The independent union bound, OA25, and the retained deterministic AI6 comparison
\(0\le\log W_H(K,L)\le6\beta\min\{|K|,|L|\}\)
therefore prove
\[
\boxed{\quad
P(\mathcal E_{\rm occ})+\mu(\mathcal E_{\rm occ})
+\int_{\mathcal E_{\rm occ}}\log W_H\,d\mu
\le C e_w .
\quad}
\tag{OA27}
\]
For the integral, use pointwise
\(\min\{|K|,|L|\}1_{\mathcal E_{\rm occ}}
\le |K|1_{\mathcal A_{\rm occ}(K)}
   +|L|1_{\mathcal A_{\rm occ}(L)}\),
then the two actual record marginals. These steps apply to the occupied-edge event without replacing its record by an induced graph or a newly sampled source.

Write \(X_w=\sum_z w_z\sigma_z\) for the spin magnetization in the following formula; it is distinct from the component mass \(M_f(K)\) in the local companion. The retained exact one-step mean loss says
\[
\|\mathsf P_2-\mu\|
=1-\mu(1)
=\delta_H,\qquad
\delta_H=\frac{3V_H^2-\langle X_w^4\rangle_H}{2V_H^2}.
\]
Here the norm is the total mass of the nonnegative measure \(\mathsf P_2-\mu\). Therefore
\[
\mathsf P_2(\mathcal E_{\rm occ})\le\delta_H+C e_w.
\tag{OA28}
\]
The additional physical deficit cannot be dropped from this unweighted two-step statement.

For the peer's root-pair experiment with
\(\rho(x,y)\le D_\rho\nu(x)\nu(y)\),
where \(\nu(x)=w_xF_x/V_H\), the nonnegative root-conditional kernels give OA27 with the factor \(D_\rho\), just as in AI33. This comparison is made before sampling the original partner and current records. Under a heat-root comparison its prescribed \(t^{-3/2}/b_N(t)\) factor likewise remains; no uniform bound for a varying factor is supplied here.

All these statements are finite-graph statements before any limit. At fixed real N, truncate the original Gaussian source to \(\Lambda_L\), then exhaust free outer boxes H. The constants in OA27 do not depend on either cutoff, while \(e_{N,L,H}\to e_{N,L}\to e_N\). Thus, for example,
\[
\limsup_{L\to\infty}\limsup_{H\uparrow\mathbb Z^3}
\left[
P_{N,L,H}(\mathcal E_{\rm occ})
+\mu_{N,L,H}(\mathcal E_{\rm occ})
+\int_{\mathcal E_{\rm occ}}\log W_H\,d\mu_{N,L,H}
\right]
\le C e_N=o(N^{-4/3}).
\tag{OA29}
\]
The rate is asserted only after the fixed-N limit order, with bounded root-comparison factors if such factors are used. The analogous OA28 limit retains \(\delta_N\), since the original Gaussian spin moments converge in this order. No new infinite adaptive deletion history is being identified.

This enlarges the available geometric description of the uncontrolled remainder: it may be restricted to records whose actual occupied union has positive branch density. It still does not bound contacts or the partition compensation between two such records. In particular no uniform positivity of the actual dense-response bracket, of \(\delta_N\), or of the original Binder amplitude is established.
