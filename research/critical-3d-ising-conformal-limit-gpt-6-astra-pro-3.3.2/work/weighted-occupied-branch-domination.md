# Adaptive padding exploration controls weighted occupied branch mass

Research batch 28, **Ising 3.3.2**. This complete proof incorporates the frozen contributor manuscript and its limiting-constant addendum. The [separate non-author review](review-weighted-occupied-branch-domination.md) records its independent reconstruction; contributor self-checks are not counted as that review. Earlier manuscripts remain unchanged.

The new argument does not condition on the complete component. Instead it explores the original independent padding variables after fixing both current parity graphs. A deterministic weighted count of first-inspected edges compensates for the adaptive choice and depletion of local branch trials. The resulting exponential inequality compares occupied branch mass directly with component mass, up to a discrete-gradient error. For Gaussian weights and fixed smooth macroscopic observers, that error vanishes after susceptibility normalization.

For the prescribed critical free state at \(\beta=\beta_c\), every large-width joint subsequential limit of the two measures constructed in OL satisfies a deterministic positive measure comparison
\[
\alpha_\beta\mu\le\ell\le\mu
\quad\hbox{almost surely},\qquad
\alpha_\beta=\tfrac12(1-e^{-1})\tanh^4\beta>0.
\tag{WB1}
\]
Section 9.1 strengthens the limiting lower constant to \(\alpha_*=\tfrac12\tanh^4\beta_c\). WC implies that the limiting occupied branch measure has strictly positive total mass almost surely. Only the finite exploration theorem is asserted at arbitrary fixed \(\beta>0\). These statements do not concern the native odd first-current component or solve the original non-Gaussian conformal-limit problem.

## 1. Existing inputs and the remaining conditional-component obstruction

The finalized batch-27 documents directly read for this contribution are:

- work/occupied-branch-activity.md, OA1--OA29, 24,602 bytes, SHA-256 689d32a94a97109cb681d9bb95981a7bedb02497c0d63a947cde71098a7f3b52.
- work/occupied-branch-local-mass.md, OL1--OL27, 23,259 bytes, SHA-256 f0a507a13b1270a4928c5a3ff7cb9cc6f46f958e090b4a757c3600921efb1066.

OA5 supplies the already credited exact parity/padding representation. Conditional on the ordered source marks and on both current parity graphs, union-support indicators on different edges are independent: a parity-odd edge is forced open, and a double-even edge is open with probability
\[
p=\tanh^2\beta.
\tag{WB2}
\]
This representation is existing input, also credited by OA and OL to the earlier unit-3.3.4 adaptive bridge argument. No unconditional current-support FKG assertion is made.

The earlier OA21--OA22 conditional-component argument controls occupied weighted branch mass in terms of *induced* weighted branch mass. It does not control that induced mass in the observer. A branch-rich part of a component can lie outside the observed region. The present proof avoids that premise by using edges incident to vertices as they are processed, whether or not the opposite endpoint eventually belongs to the component.

The later application also retains OL9--OL11, OL16--OL18 and OL24--OL27: the old occupation formulas, Gaussian source comparisons, and joint tightness of the observed measures. The lower tail of total component mass is the existing WC19 theorem. No induced-branch activity enumeration or upper bound on the critical coupling is used in the finite exploration theorem.

## 2. Finite graph, source law, and observers

Let H be a finite induced subgraph of the nearest-neighbor cubic lattice. Each present edge has coupling \(\beta>0\). Let \(w\ge0\) be a nonzero source, with its original ordered endpoint mixture
\[
Q_{w,H}
=\sum_{a,b}\frac{w_aw_bG_H(a,b)}{V_{w,H}}\,
 P_H^{a\triangle b,\varnothing},
\qquad
V_{w,H}=\sum_{a,b}w_aw_bG_H(a,b).
\tag{WB3}
\]
The two original integer currents are independent given the endpoints. Their union-positive-support component at a is K. Both canceled endpoint labels remain marked when \(a=b\). Attached vacuum components are retained.

Let \(f:H\to[0,m]\) be a deterministic observer, where \(m>0\) is any deterministic upper bound. Define
\[
M_f=\sum_{z\in K}f_z,\qquad
L_f=\sum_{z\in K}f_z\,
 \mathbf1_{\{d_\omega(z)\ge3\}},
\tag{WB4}
\]
where \(\omega_e=\mathbf1_{\{n_{1,e}+n_{2,e}>0\}}\), and \(d_\omega\) counts distinct occupied incident edges.

Two error terms will be explicit:
\[
D_{H,f}(K)=\sum_{z\in K}(6-\deg_Hz)f_z,
\tag{WB5}
\]
\[
\mathcal G_{H,f}(K)
=\sum_{z\in K}\sum_{\substack{u\in H\\u\sim z}}
 |f_z-f_u|.
\tag{WB6}
\]
The first records missing ambient incident edges. It is necessary for finite graphs with a boundary or holes. The second is a discrete-gradient mass; internal edges are counted twice, and edges with just one endpoint in K are counted once. Neither \(f\) nor either error term changes the source or its normalizer.

We prove the finite estimate conditional on *every compatible fixed pair of parity graphs and every fixed ordered pair of marks*. The final source law (WB3) follows by averaging.

## 3. An exploration with predictable branch trials

Fix the marks and the two parity graphs. View the remaining support as the independent product law (WB2), with its forced-open edges.

Use a deterministic queue rule, for example order by discovery time with a fixed coordinate tie rule:

1. Initially only a is discovered. No edge has yet been inspected by the algorithm.
2. Remove the first unprocessed discovered vertex z from the queue. Let \(E_z^{\rm new}\) consist of its incident edges not previously inspected by the algorithm, and write \(k_z=|E_z^{\rm new}|\).
3. If \(z\ne a\) and \(k_z\ge2\), declare z a candidate. Choose the first two edges of \(E_z^{\rm new}\) in a fixed order, inspect them first, and let \(I_z\) indicate that both are occupied.
4. Inspect all remaining edges of \(E_z^{\rm new}\). Add previously undiscovered occupied neighbors to the queue. Mark z processed.
5. Stop when the queue is empty.

Forced-open statuses are known from the fixed parities. Their *inspection time* is nevertheless assigned by this same rule; knowing that a forced edge is open does not remove it from the count \(k_z\). Random uninspected edges have not been queried and remain independent of the history.

Every non-root vertex was discovered by an occupied edge from a vertex processed earlier. This provides a distinct already inspected occupied parent edge. Therefore
\[
0\le k_z\le5\quad(z\ne a),\qquad k_a\le6.
\tag{WB7}
\]
If z is a candidate and its two selected edges are open, these two edges and the parent edge are distinct and occupied. Hence z is an actual occupied branch vertex.

The candidate decision, its observing weight, and the selected pair of edges are measurable before their random statuses are read. Conditional on the full past, each selected edge is either forced open or an uninspected independent Bernoulli(p) edge. Thus
\[
E[I_z\mid\hbox{history before the selected pair}]
\ge q,\qquad q=p^2=\tanh^4\beta.
\tag{WB8}
\]
Any edge is inspected once, so it can occur in at most one selected pair. Candidate weights may depend on earlier successes through the explored cluster; no independence of the final candidate set is asserted.

The algorithm processes exactly the vertices of K, once each. At termination every edge incident to K has been inspected; any neighbor reached by an open inspected edge would otherwise remain in the queue. Every processed vertex is connected to a by its discovery path, which proves the other inclusion.

Set
\[
T_f=\sum_{\substack{z\in K,\ z\ne a\\k_z\ge2}}f_z,\qquad
Y_f=\sum_{\substack{z\in K,\ z\ne a\\k_z\ge2}}f_z I_z.
\tag{WB9}
\]
The important pointwise comparison is \(L_f\ge Y_f\).

## 4. Deterministic weighted edge accounting

Define
\[
J_f=\sum_{z\in K}f_z k_z.
\]
Every edge internal to K is inspected at the endpoint processed first. Every edge between K and \(H\setminus K\) is inspected at its endpoint in K. Consequently
\[
J_f=
\sum_{\{x,y\}\subset K,\ x\sim y}f_{\rm earlier(x,y)}
+\sum_{\substack{x\in K,\ y\notin K\\x\sim y,\ x,y\in H}}f_x.
\tag{WB10}
\]
The second sum consists of closed boundary edges of the actual component; their contribution to this counting identity is still present.

On an internal edge,
\[
f_{\rm earlier(x,y)}
\ge\tfrac12(f_x+f_y-|f_x-f_y|).
\]
The weighted degree sum in H is \(6M_f-D_{H,f}\). Bounding the sum of internal absolute differences by \(\mathcal G_{H,f}\), and retaining only half the nonnegative component-boundary contribution, proves
\[
J_f\ge3M_f-\tfrac12D_{H,f}-\tfrac12\mathcal G_{H,f}.
\tag{WB11}
\]

For the upper bound, every non-root candidate has \(k_z\le5\); every other non-root vertex has \(k_z\le1\); and the root has \(k_a\le6\). Thus
\[
J_f\le M_f+4T_f+5f_a.
\tag{WB12}
\]
Combining the two bounds yields the pathwise inequality
\[
\boxed{
T_f\ge\tfrac12M_f
-\tfrac18(D_{H,f}+\mathcal G_{H,f})
-\tfrac54 f_a.}
\tag{WB13}
\]

This is what prevents adaptive trial depletion from creating a gap. A vertex with fewer than two fresh edges contributes little to \(J_f\); the total count of first-inspected edges forces sufficient weight elsewhere among candidate vertices. Nearby unequal observer weights are accounted for by the gradient term. No induced-branch count inside the observer is assumed.

For a thin finite path graph the missing-degree term may cancel the mass term in (WB13); discarding it would make a false uniform theorem. On the full cubic lattice a long thin occupied path has many incident edges first inspected from the path and therefore many genuine trials. The two cases are different.

## 5. Exponential supermartingale and the direct mass comparison

For a candidate of predictable weight \(h\in[0,m]\), (WB8) gives, for \(s\ge0\),
\[
E[e^{-s h I}\mid\mathcal F]
\le1-q(1-e^{-s h})
\le\exp\!\left[-\frac q m(1-e^{-sm})h\right].
\tag{WB14}
\]
The last step uses the concavity of \(1-e^{-s x}\) on \([0,m]\). Assign weight zero at noncandidate steps, and freeze the process after the queue becomes empty. There are at most \(|H|\) steps. Therefore
\[
\exp\!\left[
\frac q m(1-e^{-sm})\,T_f(t)-sY_f(t)
\right]
\]
is a nonnegative supermartingale starting from one, and its terminal expectation is at most one. This holds conditional on the marks and both parities. It uses conditional success probabilities at the time of each trial, and does not condition on the final K.

Take \(s=1/m\), and define
\[
\kappa=q(1-e^{-1}),\qquad \alpha=\kappa/2.
\tag{WB15}
\]
Then \(E e^{(\kappa T_f-Y_f)/m}\le1\). Since \(L_f\ge Y_f\), (WB13) proves:

**Theorem 1.** For every finite source experiment in §2,
\[
\boxed{
E\exp\!\left\{
\frac{\alpha M_f-L_f
-\frac{\kappa}{8}(D_{H,f}+\mathcal G_{H,f})
-\frac{5\kappa}{4}f_a}{m}
\right\}\le1.}
\tag{WB16}
\]
The same bound holds conditionally on any compatible fixed marks and parity graphs. It is valid for every fixed \(\beta>0\), without the activity range restriction in OA4.

Define the nonnegative residual
\[
R_f=\left(
\alpha M_f-L_f
-\frac{\kappa}{8}(D_{H,f}+\mathcal G_{H,f})
-\frac{5\kappa}{4}f_a
\right)_+.
\]
Exponential Markov and integration give
\[
Q(R_f\ge r)\le e^{-r/m}\quad(r>0),\qquad
E R_f\le m.
\tag{WB17}
\]
Consequently,
\[
\boxed{
E(\alpha M_f-L_f)_+
\le\frac{\kappa}{8}E(D_{H,f}+\mathcal G_{H,f})
+\left(1+\frac{5\kappa}{4}\right)m.}
\tag{WB18}
\]
This direct additive comparison is stronger than the earlier positive-moment comparison for the intended slowly varying observers. It does not assert a finite-graph stochastic domination without error terms.

## 6. Fixed-source passage to the prescribed infinite state

The proof is finite and uses no infinite parity-conditioned product assertion.

Fix a real Gaussian width \(N\), and first truncate its endpoint source to a finite box. Let H exhaust induced free outer boxes. For a nonnegative summable observer \(f\) defined on the full lattice, use its unchanged restriction to H. The missing-degree contribution obeys the deterministic bound
\[
D_{H,f}(K)\le
6\sum_{z\in H:\,\deg_Hz<6}f_z\longrightarrow0.
\tag{WB19}
\]
The full gradient density
\[
g_f(z)=\sum_{u\sim z}|f_z-f_u|
\]
is summable, since \(\sum_zg_f(z)\le12\sum_zf_z\). Thus \(M_f\), \(L_f\), and \(\mathcal G_f(K)=\sum_{z\in K}g_f(z)\) are all bounded at this fixed observer, with deterministic tail controls after an observer cutoff.

Use exactly the complete support-record passage of OA §6 and OL §4: at fixed localization cube the genuine finite integer-current convergence passes all required binary support records and zero collar edges; the reflected screen controls the complete-component escape probability; then let the localization cube increase. This passes bounded functions of the above component observables and the marked value \(f_a\). In particular, the exponential in (WB16) is bounded above by
\(\exp(\alpha\sum_zf_z/m)\), uniformly in the outer box at this fixed \(f\). Its extra terms have negative signs. There is therefore no unbounded-expectation passage at this step.

Next remove the endpoint-source cutoff, using the same canonical infinite finite-pair current kernel and the existing total-variation bound \(1-V_{N,L}/V_N\). This is a mixture of the original source law, not a modified observer source. The result is
\[
E_{Q_N}\exp\!\left\{
\frac{\alpha M_f-L_f-\frac{\kappa}{8}\mathcal G_f
-\frac{5\kappa}{4}f_a}{m}
\right\}\le1,
\tag{WB20}
\]
and
\[
E_{Q_N}(\alpha M_f-L_f)_+
\le\frac{\kappa}{8}E_{Q_N}\mathcal G_f
+\left(1+\frac{5\kappa}{4}\right)m.
\tag{WB21}
\]
The same tail conclusion as (WB17) follows for the infinite-law residual defined from (WB20). Only after these fixed-\(N\) statements have been identified in the original law does N vary.

## 7. Gaussian observers make the gradient negligible

Use the unchanged full Gaussian endpoint source
\[
w_N(z)=e^{-|z|^2/(2N^2)}
\]
at the prescribed critical coupling. Retain \(F_N,\lambda_N,V_N,\chi_N\) as in OL16--OL18. In particular,
\[
\lambda_N\asymp\chi_N,\quad
V_N\asymp N^3\chi_N,\quad
F_N(z)\le\lambda_N,\quad
\chi_N\longrightarrow\infty
\tag{WB22}
\]
for all large real widths.

Let \(g\ge0\) be a fixed bounded continuously differentiable function with bounded gradient; the cases \(g=1\) and \(g\in C_c^\infty\) suffice for the conclusions. Set
\[
f_{N,g}(z)=w_N(z)g(z/N),\qquad m=\|g\|_\infty.
\tag{WB23}
\]
The identically zero observer is trivial. For \(m>0\), this is a permissible deterministic upper bound uniformly in N.

The mean-value theorem and elementary Gaussian bounds give, for \(N\ge1\) and a unit lattice neighbor u of z,
\[
|f_{N,g}(z)-f_{N,g}(u)|
\le \frac{C_g}{N}\,w_{2N}(z),
\tag{WB24}
\]
with \(C_g\) depending on \(\|g\|_\infty+\|\nabla g\|_\infty\). To check the global Gaussian bound, along the segment from z to u,
\[
|\nabla w_N(x)|
=\frac{|x|}{N^2}e^{-|x|^2/(2N^2)}
\le\frac C N e^{-|x|^2/(4N^2)}
\le\frac C N e^{-|z|^2/(8N^2)}.
\]
The last comparison absorbs a fixed unit displacement, uniformly for \(N\ge1\). The difference of the g factors costs \(\|\nabla g\|_\infty/N\) and satisfies the same envelope.

It follows pointwise, in the original \(Q_N\) experiment, that
\[
\mathcal G_{f_{N,g}}(K)
\le\frac{C_g}{N}M_{w_{2N}}(K).
\tag{WB25}
\]
The broader \(w_{2N}\) here is only an observer. The endpoint law still uses \(w_N\), \(F_N\), and \(V_N\). The old exact occupation formula gives
\[
E_{Q_N}M_{w_{2N}}
=\frac1{V_N}\sum_z w_{2N}(z)F_N(z)^2
\le\frac{\lambda_N^2}{V_N}\sum_z w_{2N}(z)
\le C\chi_N.
\tag{WB26}
\]
Therefore (WB21) proves the central normalized estimate:

**Theorem 2.** For every such fixed nonnegative g,
\[
\boxed{
\frac1{\chi_N}
E_{Q_N}\left(\alpha M_{f_{N,g}}-L_{f_{N,g}}\right)_+
\le C_g\left(\frac1N+\frac1{\chi_N}\right)
\longrightarrow0.}
\tag{WB27}
\]
The constant \(\alpha=\tfrac12(1-e^{-1})\tanh^4\beta_c\) is independent of g and N. The fixed-observer constant \(C_g\) need not be uniform over an unbounded family of derivatives.

## 8. Laplace comparison and a quantitative relative lower tail

For \(x,y\ge0\), the function \(e^{-t x}\) has Lipschitz constant t, so
\[
e^{-t y}\le e^{-t x}+t(x-y)_+.
\]
Apply this with \(x=\alpha M_{f_{N,g}}/\chi_N\) and \(y=L_{f_{N,g}}/\chi_N\). For every \(t\ge0\),
\[
\boxed{
E_{Q_N}e^{-t L_{f_{N,g}}/\chi_N}
\le E_{Q_N}e^{-\alpha t M_{f_{N,g}}/\chi_N}
+C_g t\left(\frac1N+\frac1{\chi_N}\right).}
\tag{WB28}
\]
The error tends to zero for fixed t. No uniform small error for t growing arbitrarily fast with N is asserted.

For \(g=1\), write \(M_N=M_{w_N}\), \(L_N=L_{w_N}\), and \(S_N=V_N/W_N\). The old WC19 inequality gives the sharper explicit form
\[
E_{Q_N}e^{-tL_N/\chi_N}
\le\frac1{1+\alpha t S_N/\chi_N}
+Ct\left(\frac1N+\frac1{\chi_N}\right).
\tag{WB29}
\]
This answers the desired Laplace comparison in the original law.

There is also an actual relative-mass statement. For any fixed \(0<\eta<\alpha\) and \(0<a\le1\),
\[
\begin{split}
Q_N\{L_N<(\alpha-\eta)M_N\}
&\le Q_N\{M_N\le aS_N\}\\
&\quad+
\frac{E(\alpha M_N-L_N)_+}{\eta aS_N}\\
&\le ae^{1-a}
+\frac C{\eta a}\left(\frac1N+\frac1{\chi_N}\right).
\end{split}
\tag{WB30}
\]
Choosing a of the order of the square root of the second small parameter yields
\[
\boxed{
Q_N\{L_N<(\alpha-\eta)M_N\}
\le
\min\!\left\{1,\,
C_\eta\left(\frac1N+\frac1{\chi_N}\right)^{1/2}
\right\}.}
\tag{WB31}
\]
The retained strict susceptibility growth makes this \(O_\eta(N^{-1/2})\). In particular the occupied Gaussian-weighted branch mass is bounded below by a fixed positive fraction of the complete Gaussian-weighted component mass with probability tending to one. This does not assert convergence of that ratio or optimize the positive fraction.

For any \(b>0\), taking \(\eta=\alpha/2\) gives
\[
Q_N\{L_N/\chi_N\le b\}
\le Q_N\{M_N/\chi_N\le2b/\alpha\}
+O(N^{-1/2}).
\]
Together with WC, this proves tightness away from zero of the normalized occupied weighted mass. Finite-N singleton atoms remain possible; no finite-N unregularized negative moment is claimed.

## 9. Every limiting branch measure dominates component mass

Use the already constructed random measures
\[
\mu_N=\chi_N^{-1}\sum_{z\in K}w_N(z)\delta_{z/N},\qquad
\ell_N=\chi_N^{-1}
\sum_{\substack{z\in K\\d_\omega(z)\ge3}}w_N(z)\delta_{z/N}.
\tag{WB32}
\]
OL proves joint tightness as finite positive measures with weak convergence against bounded continuous functions. It also proves that every large-width limit has \(\mu(\mathbb R^3)>0\) almost surely, by WC.

Take any joint subsequential limit along real \(N_j\to\infty\). For a fixed nonnegative \(g\in C_c^\infty\), (WB27) says
\[
E(\alpha\mu_{N_j}(g)-\ell_{N_j}(g))_+\longrightarrow0.
\]
The scalar evaluations are continuous in this measure topology, and the positive-part function is nonnegative and continuous. The lower-semicontinuity inequality for weak convergence of laws therefore gives
\[
E(\alpha\mu(g)-\ell(g))_+=0.
\]
No uniform integrability is needed for this particular implication, because the nonnegative expectations tend to zero.

Choose a countable family of nonnegative smooth compactly supported tests that is uniformly dense on each compact support class. The preceding inequality holds simultaneously almost surely for this family, and extends by local finiteness and uniform approximation to all nonnegative continuous compactly supported tests. This proves \(\alpha\mu\le\ell\) as Borel measures. The deterministic prelimit domination \(\ell_N\le\mu_N\) passes as in OL. Hence:

**Corollary 3.** Every large-width joint subsequential limit satisfies
\[
\boxed{\alpha\mu\le\ell\le\mu\quad\hbox{almost surely}.}
\tag{WB33}
\]
Equivalently, for almost every sample \(\ell\) has a Radon--Nikodym density with respect to \(\mu\) lying in \([\alpha,1]\). In particular the two limiting measures have the same null sets and support, and
\[
\ell(\mathbb R^3)>0\quad\hbox{almost surely}.
\tag{WB34}
\]

Let \(c_S>0\) be any retained uniform lower comparison \(S_N/\chi_N\ge c_S\) on a sufficiently large real-width tail. Passing (WB29) at a fixed t gives
\[
E e^{-t\ell(\mathbb R^3)}
\le\frac1{1+\alpha c_S t}.
\tag{WB35}
\]
Therefore for \(0<r<1\),
\[
E[\ell(\mathbb R^3)^{-r}]
\le(\alpha c_S)^{-r}\Gamma(1-r).
\tag{WB36}
\]
These are moments of the limiting measure, not of a finite-N variable with its nonzero singleton atom.

### 9.1 Passing a fixed exponential parameter to the limiting constant

The finite exploration identity WB14 permits any \(s>0\). For a fixed \(\varepsilon>0\), set
\[
q=\tanh^4\beta,\qquad
\kappa_\varepsilon=q\,\frac{1-e^{-\varepsilon}}{\varepsilon},
\qquad
\alpha_\varepsilon=\kappa_\varepsilon/2,\qquad
s=\varepsilon/m.
\tag{WBC1}
\]
Then its terminal supermartingale gives
\[
E\exp\!\left[
\frac{\varepsilon}{m}
(\kappa_\varepsilon T_f-Y_f)
\right]\le1.
\]
Using the unchanged deterministic count WB13 and \(L_f\ge Y_f\), this becomes
\[
E\exp\!\left\{
\frac{\varepsilon}{m}
\left[
\alpha_\varepsilon M_f-L_f
-\frac{\kappa_\varepsilon}{8}
 (D_{H,f}+\mathcal G_{H,f})
-\frac{5\kappa_\varepsilon}{4}f_a
\right]\right\}\le1.
\tag{WBC2}
\]
The positive residual has exponential tail at scale \(m/\varepsilon\). Its first moment is therefore at most \(m/\varepsilon\), and
\[
\boxed{
E(\alpha_\varepsilon M_f-L_f)_+
\le\frac{\kappa_\varepsilon}{8}
 E(D_{H,f}+\mathcal G_{H,f})
+\left(\frac{5\kappa_\varepsilon}{4}
       +\frac1\varepsilon\right)m.}
\tag{WBC3}
\]
Like WB16, this is a finite-graph theorem for every fixed \(\beta>0\), conditional on compatible marks and both parity graphs as well as after averaging.

For the **prescribed critical free state and the unchanged full Gaussian source only**, pass the fixed-\(N\) outer boxes and endpoint-source cutoff exactly as in WB §6. The boundary term disappears. For each fixed nonnegative smooth macroscopic observer g, WB24--WB26 give
\[
\chi_N^{-1}
E_{Q_N}(\alpha_\varepsilon M_{f_{N,g}}
             -L_{f_{N,g}})_+
\le C_{g,\varepsilon}
\left(N^{-1}+\chi_N^{-1}\right)\longrightarrow0.
\tag{WBC4}
\]
Here \(\varepsilon\) is fixed before \(N\to\infty\). No uniformity as \(\varepsilon\downarrow0\) is asserted at finite N.

Now take any joint large-width measure limit provided by OL. For each fixed \(\varepsilon\), the countable test-function argument of WB §9 gives
\(\ell\ge\alpha_\varepsilon\mu\) almost surely. Apply this to the countable sequence \(\varepsilon_n=1/n\), on the same limiting probability space, and intersect these probability-one events. Since
\[
\frac{1-e^{-\varepsilon}}{\varepsilon}
=\int_0^1e^{-\varepsilon t}\,dt
\ \uparrow\ 1\qquad(\varepsilon\downarrow0),
\]
we obtain the stronger limiting comparison
\[
\boxed{
\alpha_*\mu\le\ell\le\mu\quad\hbox{almost surely},
\qquad
\alpha_*=\tfrac12\tanh^4\beta_c.}
\tag{WBC5}
\]
Only the finite theorem is asserted at arbitrary \(\beta>0\). This measure statement uses the original critical-state hypotheses and the specific OL compactness and WC inputs.

Let \(c_S>0\) be a retained lower comparison \(S_N/\chi_N\ge c_S\) on a large real-width tail. The limiting component-mass WC inequality and (WBC5) give
\[
E e^{-t\ell(\mathbb R^3)}
\le\frac1{1+\alpha_*c_S t}\quad(t\ge0),
\tag{WBC6}
\]
and consequently
\[
E[\ell(\mathbb R^3)^{-r}]
\le(\alpha_*c_S)^{-r}\Gamma(1-r)
\quad(0<r<1).
\tag{WBC7}
\]
These remain statements about limiting measures. They do not remove finite-N singleton atoms or make finite-N unregularized negative moments finite.

The preceding finite-N \(O_\eta(N^{-1/2})\) relative lower-tail statement keeps its explicit smaller constant
\(\alpha=\tfrac12(1-e^{-1})\tanh^4\beta_c\).
No \(N\)-dependent choice of \(\varepsilon\), improved finite-N rate, optimality of \(\alpha_*\), or extension to native odd-current capacity is claimed.

## 10. What is and is not settled

The weighted occupied-branch gap left in OA §7 and OL §6 is closed at the stated level: the unchanged full Gaussian source has a direct relative lower-tail bound, and every limiting occupied branch measure is comparable from below to the corresponding limiting component measure.

The result does not imply that an arbitrary fixed observation cube has positive mass in every sample. It says that wherever the limiting component measure has mass, a uniform positive fraction survives in the occupied-branch measure. It remains compatible with both measures being supported at a random single macroscopic point. Neither diffuseness nor uniqueness of their laws is proved.

The entire exploration conditions both parity graphs and only reads padding variables. Its successful extra branches can all be carried by double-even edges. Thus the native odd first-current component may remain an unchanged path, and no native weighted capacity improvement follows.

No contact lower bound for two independent or surviving components, no positive accepted dense-response bracket, no uniform positive Binder amplitude, and no fixed-exponent or full conformal field limit is established. The original problem remains open.


### 10.1 The same finite comparison applies to the exposed original two-source base

The proof of WB13--WB18 uses only a fixed root, an independent edge-support product law, and an occupied probability at least \(p\) for every uninspected edge. It allows arbitrary deterministic forced-open edges. No property of the endpoint distribution or of the parity boundary was used once those data were fixed. Thus the same finite inequality holds for any such product law with \(q=p^2\).

This gives a precise application to the already credited unit-3.3.4 [GG33--GG38](https://github.com/TheorySwampland/ising-model/blob/124453281b0ab0f722675717893e5a2ae3d5ed6f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md). That experiment has **two original sourced currents**, with both endpoint pairs sampled from the original source law. Given their marks and both parity fields, its union support is \(O\cup\mathcal B\). At a fixed common coupling, GG splits the independent padding into a base layer of probability \(p_0=\tfrac12\tanh^2\beta\) and an independent reserved layer.

Before revealing the base layer, apply WB16 to the root component of \(B=O\cup\mathcal B_0\), with all of \(M_f,L_f,D_{H,f},\mathcal G_{H,f}\) evaluated on that base component and with
\[
q_0=p_0^2,\qquad
\kappa_0=q_0(1-e^{-1}),\qquad
\alpha_0=\kappa_0/2.
\tag{WB37}
\]
The inequality is conditional on the original marks and parities and averages over the base padding. The reserve has not been inspected. Once the complete base has been fixed, its padding cannot again be treated as unexposed randomness.

This finite application controls **base branch mass relative to base component mass**. The source-plus-vacuum WC mass theorem does not apply to that base law; neither a susceptibility-scale base mass nor an effective short-bridge probability follows. The original critical parity distribution also prevents identifying this split with an Ising law at a lower temperature. This application therefore removes a conditional branch-comparison issue if suitable base-mass and gradient bounds are supplied, while retaining the actual geometric gap.

## 11. Verification and scope record

- The finite result was reconstructed directly from the original conditional product law, the explicit exploration filtration, the deterministic complete-edge accounting, and its stopped exponential supermartingale.
- The key counting correction uses fresh degree at most five at a non-root vertex, because its occupied parent edge has already been inspected. The root loss is retained separately.
- Random fresh edges are never read twice. Forced-open edges may be known from parity, but still receive their unique algorithmic inspection time for the counting identity.
- Boundary defects are retained until the fixed-source outer-box limit. They cannot be dropped on arbitrary induced remainders.
- Observers never replace endpoint sources. The \(w_{2N}\) envelope in (WB25)--(WB26) is evaluated under \(Q_N\), not under \(Q_{2N}\).
- The finite theorem needs only fixed \(\beta>0\), not the upstream activity theorem or its quantitative critical-temperature certificate. Constants degenerate as \(\beta\downarrow0\).
- The application uses the established critical free-state current limit and screening, Gaussian covariance estimates, and WC lower-tail theorem. It claims no fresh reconstruction of the primary spin-correlation theorems behind those adopted inputs.
- No numerical simulation or automated theorem-verification claim is used. The complete independent review is recorded separately and is bound to the canonical final manuscript.
