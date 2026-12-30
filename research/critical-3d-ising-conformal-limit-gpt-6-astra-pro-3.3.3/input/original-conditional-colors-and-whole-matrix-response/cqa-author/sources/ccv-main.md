# Uniform capture by the actual colored-FK fragments

Research date: 2026-10-06. Inspected main: `b9f89a746ec93a45897366370e86a1d2cbf63a2c`. Original obligations addressed: the growing-source approximation step used in O2/O3. The full CFT proposition and every original O1–O5 conjunction remain unresolved.

This note proves the previously missing uniform growing-source capture estimate for fragments of the ACTUAL two-replica colored-FK geometry. The new bridge is a source-tilted coupling: the odd graph of the original sourced current is contained in the colored bond configuration conditioned to connect the marked pair. It turns a missed colored connection into a native current escape. The preceding native localization theorem then supplies a uniform O(1/L) error in a buffer of radius LN, without a plus-boundary one-arm upper bound or an assumed critical exponent.

The current-to-FK sprinkling lemma is standard, not a new representation claimed here. Its version with sources appears explicitly before the proof of Lemma 21 in Duminil-Copin–Garban–Tassion, *Long-Range Order for Critical Book-Ising and Book-Percolation*, and the sourceless construction is due to Lupu–Werner. It is proved below to fix every normalization. The combination with replica overlap and original-source averaging is also derived rather than inferred from an analogy. No literature-wide priority claim is made.

[Source record](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/current-colored-variance-capture.json) | [Proof self-review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-current-colored-capture.md) | [Exact finite checker](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_current_colored_capture.py) | [Report](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/current-colored-capture-checks.json)

## 1. Finite model, geometry, and the actual capture budget

Let H=(V,E) be a finite loopless graph with finite pair couplings K_e>=0, zero field, and free boundary. Parallel edges may be treated as distinct. Put

\[
 Z_K(A)=\sum_{\partial n=A}w_K(n),\qquad
 w_K(n)=\prod_{e\in E}\frac{K_e^{n_e}}{n_e!},\qquad Z=Z_K(\varnothing).
 \tag{1}
\]

These are CURRENT partitions, so the spin partition is 2^{|V|}Z. For formal marks a,b put A={a} triangle {b} and g_ab=Z_K(A)/Z. A repeated mark a=b gives A=empty but the marked vertex is retained.

Draw independent original spin replicas sigma,tau. Their overlap is q_x=sigma_x tau_x. Given the spins, a colored bond e=uv may be open only when sigma_u=sigma_v AND tau_u=tau_v; an eligible edge is independently open with probability

\[
 p_e^{\rm col}=1-e^{-4K_e}.
 \tag{2}
\]

Write P_col for the joint law of q and the uncolored union omega. Every open component has one q-color. Conditional on q, omega is free FK-Ising at coupling 2K on the graph H_q of equal-q edges. Conditional on q,omega, the sigma component signs are independent fair signs and tau=q sigma. This is the finite Ising specialization of double cluster swapping. In particular

\[
 P_{\rm col}(a\leftrightarrow b\text{ in }\omega)=g_{ab}.
 \tag{3}
\]

Fix a nonzero source w>=0, let M=sum_x w_x sigma_x, and v=E M^2>0. For a deterministic queried edge set F, retain all vertices as possible singleton fragments and use the components of omega intersection F. Set

\[
 Q_F=\sum_{D\text{ component of }\omega\cap F}
             \left(\sum_{x\in D}w_x\right)^2,
 \qquad \varepsilon_F=1-\frac{E_{\rm col}Q_F}{v}.
 \tag{4}
\]

For an induced buffer B containing the source, use F=E(B); exterior singleton vertices then have zero source mass. The expectation in (4) is under the original H geometry. It is NOT the expectation of a fresh free model on B.

Define the probability law on marked colored configurations

\[
 \overline P_w(a,b,q,\omega)
 =\frac{w_aw_b}{v}\,
       \mathbf1_{\{a\leftrightarrow b\text{ in }\omega\}}
       P_{\rm col}(q,\omega).
 \tag{5}
\]

Equation (3) proves normalization. Its endpoint marginal is w_aw_b g_ab/v. Its UNMARKED geometry marginal is S(omega)/v times P_col, where S=sum_full_components (source mass)^2. Thus the relevant geometry is quadratic-source-size-biased. Replacing it by the original unweighted geometry would be wrong. Pairs with g_ab=0 have zero raw weight and need no conditional law.

## 2. The standard single-current sprinkling lemma, including sources

On any finite graph with couplings J_e>=0, draw a current n with source set A whenever Z_J(A)>0. Independently add Bernoulli edges with probabilities 1-e^{-J_e}, and let omega be their union with supp(n). Then

\[
 \mathcal L(\omega)
 =\phi_{J}^{\rm f}(\,\cdot\mid\mathcal F_A),
 \tag{6}
\]

where phi_J^f is FK-Ising with edge parameters 1-e^{-2J_e}, and F_A says that every open component contains an even number of A-vertices. For A={a} triangle {b}, this is precisely a connected to b, with a=a always connected to itself.

Here is an exact finite proof. Fix the open set omega. A closed edge has n_e=0 and no Bernoulli edge, contributing e^{-J_e}. On an open edge, the summed contribution at even n_e is

\[
 (1-e^{-J_e})+(\cosh J_e-1)=\sinh J_e,
\]

and the contribution at odd n_e is also sinh J_e. The number of parity subsets of omega with boundary A is

\[
 2^{|\omega|-|V|+k(\omega)}\mathbf1_{\mathcal F_A},
\]

by the rank of the graph incidence map over F_2. Isolated vertices are counted in k. Hence the unnormalized omega weight is

\[
 2^{k(\omega)-|V|}\mathbf1_{\mathcal F_A}
       \prod_{e\in\omega}2\sinh J_e
       \prod_{e\notin\omega}e^{-J_e}.
 \tag{7}
\]

After removing the common factor 2^{-|V|}exp(sum_e J_e), this is the FK weight with p_e=1-e^{-2J_e}, restricted to F_A. This proves (6). Zero couplings follow directly by deleting their forced-zero edges. No truncation of current multiplicities is used.

## 3. Source-tilted current/overlap/colored coupling

**Theorem 1.** For fixed a,b with g_ab>0, there is a coupling of two independent ORIGINAL currents n_1,n_2 with boundaries A={a} triangle {b}, empty, and a colored configuration with law P_col(. | a connected to b), such that

\[
 \eta_1:=\{e:n_1(e)\text{ is odd}\}
 \ \subseteq\ \operatorname{supp}(n_1+n_2)
 \ \subseteq\ \omega.
 \tag{8}
\]

To construct it, first sample n_1,n_2 with their stated independent laws. Give each component of their total support an independent uniform sign q. Then add independent Bernoulli edges with probability 1-e^{-2K_e} ONLY between vertices of the same q-sign. Keep every edge of the total support. The resulting q,omega has the claimed conditional colored law.

**Proof of the marginals.** Let n=n_1+n_2. Distinguish its m=sum_e n_e links. Its boundary is A. The number of red/blue link allocations with red boundary A and blue boundary empty is

\[
 2^{m-|V|+k(n)}.
\]

Feasibility holds because every component of a graph has an even number of odd-degree vertices. Assigning all links red is also a direct witness here. Multiplying each allocation by w_K(n) and summing the binomial coefficients reconstructs exactly w_K(n_1)w_K(n_2). Thus the total-current marginal is

\[
 P(n)=\frac{2^{k(n)-|V|}w_{2K}(n)}{Z_K(A)Z},
 \qquad \partial n=A.
 \tag{9}
\]

Uniform independent q-signs on its k(n) components cancel the factor 2^{k(n)}, giving

\[
 P(n,q)=\frac{2^{-|V|}w_{2K}(n)}{Z_K(A)Z}
            \mathbf1_{\{\operatorname{supp}n\subset E(H_q)\}}.
 \tag{10}
\]

In particular, conditionally on q, n is ONE current at coupling 2K on H_q, with sources A. Write Z_{q,2K}(A) for that current partition. Independently, changing variables tau=q sigma in the original spin-pair sum gives

\[
 P_{\rm col}(q)=\frac{2^{-|V|}Z_{q,2K}(\varnothing)}{Z^2},
 \quad
 P_{\rm col}(a\leftrightarrow b\mid q)
       =\frac{Z_{q,2K}(A)}{Z_{q,2K}(\varnothing)}.
 \tag{11}
\]

The second quotient is zero when the source parity is infeasible in H_q. Summing (10) over n therefore gives precisely

\[
 P(q)=\frac{2^{-|V|}Z_{q,2K}(A)}{Z_K(A)Z}
     =P_{\rm col}(q\mid a\leftrightarrow b).
 \tag{12}
\]

Now apply (6) conditionally on q with J=2K, on H_q. The sprinkling probability is 1-e^{-2K}, whereas the resulting FK bond parameter is 1-e^{-4K}. The conditional FK law is the one conditioned on connecting a,b. Together with (12) this proves the complete q,omega marginal, and (8) follows from the construction. Repeated a=b requires no connection conditioning, while its label remains present. QED.

Averaging Theorem 1 with the endpoint marginal w_aw_b g_ab/v gives a coupling whose colored marginal is (5) and whose n_1 odd graph has EXACTLY the original native source law Q_w. The auxiliary sourceless current does not change this n_1 marginal. In particular a,b are joined in eta_1 when distinct, and the retained marked component is C_{eta_1}(a). For a=b the marked singleton convention again applies.

## 4. Missed colored connections are bounded by native escapes

By the definition of a fragment quadratic mass and because internal connectivity implies full connectivity,

\[
 \varepsilon_F
 =\overline P_w(a\not\leftrightarrow b\text{ in }\omega\cap F).
 \tag{13}
\]

Every eta_1 path using only F is also an omega path using only F. The coupling therefore proves the finite inequality

\[
 \boxed{\quad
 0\le\varepsilon_F
 \le Q_w(a\not\leftrightarrow b\text{ in }\eta_1\cap F).
 \quad}
 \tag{14}
\]

If F=E(B) and B contains the source, the entire marked eta_1 component being contained in B is sufficient for its source endpoints to connect inside B. Thus

\[
 \boxed{\quad
 0\le1-\frac{E_{\rm col}Q_B}{v}
 \le Q_w(C_{\eta_1}(a)\not\subset B).
 \quad}
 \tag{15}
\]

No plus-boundary mean, domain uniqueness, monotonicity of the uncolored bond law, or comparison with a free-buffer variance was used. In particular the graph-uniform conjecture E_col Q_B >= v_B^f is neither proved nor needed: the previous native TV theorem gives 1-v_B^f/v <= the SAME escape bound, which does not order its two left sides.

The complete colored cluster need not remain inside B. A large branch of that cluster can leave the buffer without damaging the internally certified source connection. The proof controls missing connection mass; it does not replace that event by a colored-cluster containment estimate. This distinction is essential.

For an independent random query graph, one may condition on the graph and average (14). Nothing here licenses a query graph selected from the native or colored sample by an arbitrary adaptive rule: a joint coupling of the original query protocol would have to be checked separately. Deterministic induced buffers suffice for the critical conclusion.

## 5. Uniform actual critical-lattice capture

Use the prescribed zero-field infinite-volume free critical Ising state on Z^3. Draw two independent spin replicas in that state and conditional independent bonds by (2) on every lattice edge. This directly defines its actual infinite colored geometry without an assertion about all Gibbs states on random doubled domains.

Let Lambda_N={x:|x|_infinity<=N}, D_R={x:|x|_infinity<R}, with integers R>=2N>=2. Let w>=0 be nonzero with support in Lambda_N, and let v=E_mu M_w^2. Define Q_R from the actual bonds with both endpoints in D_R. The native localization theorem, equations (17)–(21), proves

\[
 e_{N,R}(w):=Q_w(C_{\eta_1}(a)\not\subset D_R)
 \le\min\{1,A N/(R-N)\},\qquad A=324000K^2,
 \tag{16}
\]

where K>=1 satisfies chi_s <= K(s/r)^2 chi_r. Its inputs are the reconstructed reflected-current screen on common tori, critical Gibbs uniqueness, MMS, and the d>2 sliding-scale infrared theorem. No anomalous exponent or bubble lower bound enters (16).

To pass (15), apply it in larger genuine outer free boxes, at fixed N,R,w. The source variance converges by finite-spin convergence. The internal colored fragment observable depends on only finitely many original spins and edge uniforms, so its expectation also converges. The native escape event is a cylinder event: it is witnessed by the first visit to the boundary, using only edges in the closed radius-R cube. Its convergence to Q_w follows from the local parity formula already proved in the localization note. Therefore (15) passes without interchanging the outer-volume and growing-source limits.

Combining with (16) proves the main conclusion:

\[
 \boxed{\quad
 0\le\varepsilon_{N,R}(w)
 :=1-\frac{E Q_R}{v}
 \le e_{N,R}(w)
 \le\min\{1,A N/(R-N)\}.
 \quad}
 \tag{17}
\]

In particular, for R=LN and integer L>=2, put rho_L=min{1,A/(L-1)}. Then

\[
 \boxed{\quad
 \lim_{L\to\infty}\sup_{N\ge1}
 \sup_{\substack{w\ge0,\ w\not\equiv0\\\operatorname{supp}w\subset\Lambda_N}}
 \varepsilon_{N,LN}(w)=0.
 \quad}
 \tag{18}
\]

This is the actual colored-fragment growing-source estimate left missing in the earlier capture/transport notes. It requires neither bounded source coefficients nor diffuse source support. The nonnegative-source requirement cannot be dropped from its probability representation. The constant A is symbolic, not a numerically evaluated practical buffer radius.

There is a useful noncircular infinite-volume check. At fixed source, Q_R increases to the full cluster quadratic mass. Equation (17) and monotone convergence show that its mean is v. Taking a source on two fixed vertices recovers P_col(a connected to b)=G_mu(a,b). Thus this infinite-volume connectivity identity need not be imported in order to prove (17); only its finite version (3) was used. No finiteness claim for every entire colored cluster is inferred from this argument.

## 6. The finite-geometry fourth-defect and field approximations now have their missing input

Let Q_{R,+},Q_{R,-} be the observed fragment quadratic masses of the two overlap colors, so Q_R=Q_{R,+}+Q_{R,-}, and retain the ORIGINAL v. Set

\[
 \delta_w=\frac{3v^2-E M_w^4}{2v^2},\qquad
 U_{N,L}=1-\frac{4E[Q_{LN,+}Q_{LN,-}]}{v^2}.
 \tag{19}
\]

The finite geometry bracket in `fk-fragment-variance-brackets.md` gives, with its nondecreasing modulus

\[
 \Psi(e)=\inf_{k\ge2}[(2k-1)!!e^{k-2}]^{1/(k-1)},\qquad\Psi(0)=0,
\]

\[
 \boxed{\quad
 \max\{0,U_{N,L}-4\Psi(\rho_L)\}\le\delta_w\le U_{N,L}\le1.
 \quad}
 \tag{20}
\]

For clarity, this inherited bound is a finite coloring calculation: conditional on the complete geometry, put S_+,S_- for full component masses, S=S_++S_-, Q=Q_R and T=S-Q. Then E S=v, delta=1-4E S_+S_-/v^2, and 0<=S_+S_--Q_+Q_-<=ST. Jensen and positive-source Wick domination give E(S/v)^k<=(2k-1)!!. Holder gives E(ST)/v^2 <= Psi(E T/v). This proves (20) with epsilon before substituting (17). The modulus is nondecreasing because each function in its infimum is, and Psi(e)=O(e[1+log(1/e)]). Consequently

\[
 0\le U_{N,L}-\delta_w
 \le4\Psi(\rho_L)=O((1+\log L)/L)
 \tag{21}
\]

uniformly in N and w. These endpoints are exact expectations, not confidence intervals from one sample. A fixed positive lower bound on U larger than the displayed error would prove a positive fourth defect. No such independent lower bound is established here.

The [fragment transport theorem](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fragment-field-transport.md), reconstructed there from source-biased inheritance, now applies without an unproved capture hypothesis. Give the observed fragments independent new fair sigma signs and put tauhat=q sigmahat on each fragment. For each h with |h_x|<=w_x, one common coupling satisfies

\[
 E\left|\frac{M_h(\sigma)-M_h(\widehat\sigma)}{\sqrt v}\right|^2
 \le\rho_L,
 \qquad
 E\left|\frac{M_h(\tau)-M_h(\widehat\tau)}{\sqrt v}\right|^2
 \le\rho_L.
 \tag{22}
\]

For k fixed dominated probes, each assigned to either replica, the squared Euclidean W2 error is at most k rho_L. For compactly weighted fields on a fixed torus, the same argument summed over Fourier modes gives mean-square H^{-s} error O(rho_L) for s>3/2. Every fixed even degree 2k has normalized mixed-moment error

\[
 O_k\big(\rho_L[1+\log(1/\rho_L)]^{k-1}\big)
 =O_k\big(L^{-1}(1+\log L)^{k-1}\big).
 \tag{23}
\]

These are statements for the independent recoloring of ACTUAL restricted colored fragments. Such a reconstructed pair is not a free Ising pair and need not have independent replicas at finite L. The original pair law is recovered in the ordered approximation, not assumed for the reconstruction.

The infinite-state versions of (20)–(23) can also be obtained directly from finite outer boxes at fixed N,L,w. Both source laws and observed fragment kernels are finite-dimensional at that stage. Their couplings have compact finite-state marginals, and the finite moment inequalities pass to the limit. Thus neither (20) nor the field transport here needs a stronger global conditional Gibbs-uniqueness assertion for random overlap domains.

Revealing a buffer uses finitely many vertex/bond variables, of order (LN)^3. This is a revelation count from an already sampled joint state, not an efficient sampler or a running-time estimate for integration against the critical law.

## 7. Assessment against the original obstruction

The previous batch established genuine free-box spin and native-component localization while leaving ACTUAL colored-fragment capture open. The present coupling closes that specific distinction: (18) is the required unconditional growing-source capture, and (20)–(23) install it in the existing defect and field criteria.

The stronger finite-graph comparison E Q_B >= v_B^f remains unproved, as does bounded r^3 m_r^2/chi_r for the plus boundary. Neither is needed for this capture result. The preselected low-cycle-rank obstruction is compatible with (18): the full cubic buffer is a highly cyclic query graph. No claim about adapting an arbitrary exploration protocol follows from the deterministic-buffer theorem.

The next substantive O3 estimate is a positive original critical deficit: either a lower bound for native meeting in a fixed large free box that beats its localization error, or a lower bound for the actual geometric U_{N,L} that beats 4 Psi(rho_L). Their errors are now controlled; the positive signal is still missing. Further coupling identities alone cannot replace that critical estimate.

O1 (fixed pure power), O2 (unique full field limit), O3 (non-Gaussianity), O4 (the complete OS assertion for the specified final field), and O5 (the full conformal hierarchy) are not marked completed. This note supplies an approximation theorem for the exact critical lattice, not a construction of the required CFT.

## 8. Verification and publication boundary

The checker independently enumerates the original spin-pair/Bernoulli law and the two-current/color/sprinkling law. Current multiplicities are summed exactly in five edge states: absent even-even of weight 1; present even-even and odd-odd, each of weight t^2/(1-t^2); odd-even and even-odd, each t/(1-t^2). These reproduce the infinite integer sums, rather than imposing a cutoff. Every comparison uses rational tangents and exact fractions.

It checks the complete endpoint/overlap/bond marginal, the original single-parity marginal, edgewise inclusion, every queried edge set in its finite models, induced buffers containing the source, and the inherited defect brackets. Negative controls reject unrestricted sprinkling across unequal overlap colors, using 1-exp(-4K) in place of the required 1-exp(-2K) sprinkling, and omission of the quadratic-source size bias. General-source, all-graph and growing-critical-scale statements rest on the written argument, not the finite test count. Review is explicit proof self-review, not an independent-agent or proof-assistant certification.

The current environment still cannot resolve github.com for ordinary Git. Publication therefore uses a non-forced Git data update after rechecking the remote parent. The local working copy contains the actual files needed for this batch but not the full repository. The repository-wide consistency checker has not been weakened, replaced by an inventory fallback, or claimed to pass; generated central views have not been regenerated in this partial checkout. Only the pro unit's new proof, source record, review, checker, and report are included in this batch.
