# Relative two-terminal source mixtures and the remaining small-source occupation

2026-10-09 UTC. Ising 3.3.4. Author: audit_native. **Author-frozen analytic candidate; complete nonauthor review remains separate.** This continuation changes no frozen manuscript, peer file, query policy, or physical current law.

The exact second-colour Hellinger account also pays a nonnegative endpoint mixture of that colour's actual source. A genuine two-terminal branch produces this mixture even when the query region has a common nonempty source in both colours. The coefficient is the same fixed $K_t=4t^{-3}$ as EA, with no detour, source-odds, or late-likelihood cutoff. An explicit legal finite prefix of the original cubic NS process realizes the new geometric certificate outside HG/EA's certificates and TK's vacuum-root certificate. Its probability is positive at each fixed source scale; no uniform frequency or positive retained macroscopic information mass is inferred from this example.

The final small-source localization is a direct combination of peer SFN's already proved source-feasibility-weighted budget with the existing RA lower bound and the new paid certificate. The SFN source minor is not a new result here. The residual small-source occupation still has no upper budget.

## 1. Actual laws and the local relative mixture

Retain the exact laws, labels, deterministic orders and common stopping conventions of AF/RA/EA. The original generating experiment μ uses a sourced first current with physical pair $(a,b)$ and an independent vacuum second current. Its marked law P adds an independent target pair with probability $\pi(x,y)=w_xw_yG_G(x,y)/V$, where $V=\sum w_xw_yG_G(x,y)$. The proper first-colour comparison Q₁ has initial χ₄/c, $c=3-2\delta$, and actual first source $ab\triangle xy$; the proper second-colour comparison P₂ has the unchanged initial π⊗π and actual second source xy. Every law follows the original nominal synchronous query rule. T stops normally or before the first queried deletion separating x,y. The response-selected K/m law is different and is not used as Q₁.

At a retained nonbridge query $e=uv$, let C be its actual connected component, $D=C-e$, and $S_j=S_{j,k}\cap C$ the two actual nominal residual sources restricted to C. Both are feasible even finite sets. Set $b_0=G_G(x,y)>0$; both targets are in C. Other components' source factors cancel separately in each colour's kernels and response ratio. With source products always reduced modulo two, write
\[
a_j=g_D(S_j),\quad b_j=g_D(S_j\triangle uv),\quad
a'_j=g_D(S_j\triangle xy),\quad b'_j=g_D(S_j\triangle uv\triangle xy),
\]
\[
N_j=a_j+tb_j,\quad N'_j=a'_j+tb'_j,\qquad
p_j=\frac{tb_j}{N_j},\quad q_j=\frac{tb'_j}{N'_j},\quad r_j=\frac{N'_j}{N_j}.
\tag{BT1}
\]
All four correlations are positive on a finite connected positive graph. The fixed-prefix critical version follows below. The queried tangent t may be used locally; the accumulated theorem uses the same fixed $t\in(0,1)$ on every counted edge, in particular the actual critical cubic tangent.

Suppose there are numbers $A,B\ge0$, $A+B>0$, independent of the following four choices of F, such that
\[
g_D(S_1\triangle F)=A g_D(S_2\triangle F)
              +B g_D(S_2\triangle uv\triangle F),
\qquad F\in\{\varnothing,uv,xy,uv\triangle xy\}.
\tag{BT2}
\]
This is an exact relative moment identity on the actual deleted graph. It is not a replacement current law or an approximation of endpoint odds. Section 3 gives a directly checkable geometric sufficient condition. The two colours may share arbitrarily many root sources. The coefficients need not sum to one, and may depend on the prefix; their normalization must therefore be treated explicitly.

The unnormalized even/odd vectors obey
\[
x=(a_2,tb_2)^T,\quad x'=(a'_2,tb'_2)^T,\qquad
(a_1,tb_1)^T=Lx,\quad(a'_1,tb'_1)^T=Lx',
\]
\[
L=\begin{pmatrix}A&B/t\\tB&A\end{pmatrix},\quad
c_0=A+tB,\quad c_1=A+B/t,\quad
L=K\operatorname{diag}(c_0,c_1).
\tag{BT3}
\]
Here K is a nonnegative matrix with each column summing to one. Both column sums are positive, including A=0 or B=0, and
\[
1\le c_1/c_0\le t^{-2}.
\tag{BT4}
\]
The upper inequality is $t^2A+tB\le A+tB$. No condition number of L is needed; L may be singular at A=B.

## 2. Normalization and weighted Hellinger comparison

For probability vectors P,Q on two states, let

$h^2(P,Q)=\sum_i(\sqrt{P_i}-\sqrt{Q_i})^2$, the unhalved squared Hellinger distance. Multiplication by L followed by normalization consists of tilting by the column sums and then applying the fixed Markov matrix K. If $\Phi_c(P)_i=c_iP_i/\sum c_jP_j$, then
\[
\frac{LP}{\mathbf1^TLP}=K\Phi_c(P).
\tag{BT5}
\]
The square-root vectors for the tilt are the normalized images under $\operatorname{diag}(\sqrt{c_0},\sqrt{c_1})$. For any invertible matrix M and unit vectors z,z', adding and subtracting $Mz'/\|Mz\|$ gives
\[
\left\|\frac{Mz}{\|Mz\|}-\frac{Mz'}{\|Mz'\|}\right\|
\le2\frac{\|M\|}{s_{\min}(M)}\|z-z'\|.
\tag{BT6}
\]
This is EA7's elementary normalization bound. By BT4 its squared multiplier here is at most $4t^{-2}$. Markov contraction follows directly from Cauchy–Schwarz:

$\sqrt{(KP)_i(KQ)_i}\ge\sum_jK_{ij}\sqrt{P_jQ_j}$; sum in i and use $h^2=2-2\sum\sqrt{P_iQ_i}$. Thus, with $h_j^2=h^2(\operatorname{Ber}p_j,\operatorname{Ber}q_j)$,
\[
h_1^2\le4t^{-2}h_2^2.
\tag{BT7}
\]
This is a one-way comparison; a singular mixture need not admit the reverse bound that was available in EA's pure coordinate swap.

Let $P=x/N_2$ and $Q=x'/N'_2$. The response ratios retain their mass normalization:
\[
\frac{r_1}{r_2}=\frac{c_0Q_0+c_1Q_1}{c_0P_0+c_1P_1}
\in[t^2,t^{-2}].
\tag{BT8}
\]
Combining BT7–8 gives the pointwise, genuinely weighted inequality
\[
\boxed{\quad \sqrt{r_1/b_0}\,h_1^2
 \le K_t\sqrt{r_2/b_0}\,h_2^2,\qquad K_t=4t^{-3}.\quad}
\tag{BT9}
\]
The same initial $b_0$ occurs on both sides. No outside-source normalizer, inverse source correlation or mixture mass has been discarded. Repeated targets give identical base and changed vectors and zero cost. The vector proof also covers zero coordinates when both total vectors are positive; no undefined target kernel is introduced at zero total mass. The positive feasible sector already suffices for the actual nonbridge application.

## 3. A genuine two-terminal branch with common nonempty root sources

Here is a sufficient certificate for BT2. Partition the actual edges of C into a root O and a branch B, with vertex intersection exactly $\{u,v\}$, no cross-edge between their exclusive vertices, e in O, and both targets in O. Require B to be connected and to exclude e. The root need not remain connected after deletion of e. Assume
\[
S_2\cap(V(B)\setminus\{u,v\})=\varnothing,\qquad
(S_1\triangle S_2)\cap(V(O)\setminus\{u,v\})=\varnothing.
\tag{BT10}
\]
There may be any common source in O, including at either target. Define the source difference in the branch, with port membership assigned once, by
\[
R=(S_1\triangle S_2)\cap(V(B)\setminus\{u,v\}),\quad
K_0=(S_1\triangle S_2)\cap\{u,v\},\quad T_B=R\triangle K_0.
\tag{BT11}
\]
The total difference is even, so $T_B$ is even. Sources at the ports are not duplicated. Write $\gamma_B=G_B(u,v)<1$. The conditional branch product under its free zero-field Gibbs law is an even function of the two boundary signs, hence
\[
E_B[\sigma_{T_B}\mid\sigma_u,\sigma_v]
 =A+B\sigma_u\sigma_v,
\]
\[
A=\frac{g_B(T_B)-\gamma_Bg_B(T_B\triangle uv)}{1-\gamma_B^2},\qquad
B=\frac{g_B(T_B\triangle uv)-\gamma_Bg_B(T_B)}{1-\gamma_B^2}.
\tag{BT12}
\]
Two unconditional GKS inequalities give A,B≥0. This is the previously known source-aware two-terminal positivity mechanism, not a new GKS inequality. Since B is connected, $g_B(T_B)>0$, and A+B>0. Empty R, either port membership, and $T_B=\varnothing$ are included. No assertion of pointwise positivity for a general conditional spin product is used as an input.

The conditional branch distribution given all root spins depends only on $\sigma_u,\sigma_v$ and equals the one just used in BT12. Under BT10, $\sigma_{S_1}=\sigma_{S_2}\sigma_{T_B}$, while $S_2$ and each target/endpoint monomial in BT2 are root-measurable. Taking conditional expectation on D and multiplying by those root monomials proves BT2 with the same A,B for all four F. There is no integration of a charged second-colour interior: BT10 expressly excludes it. If that interior contains second-colour sources, the ratio of two conditional polynomials need not be a nonnegative affine function of $\sigma_u\sigma_v$, and this theorem makes no claim for it. Targets in the branch interior likewise lie outside the certificate.

The geometry is an existing decomposition of the residual graph; it deletes no extra edge and attaches no independent probe. In a connected locally finite graph, deleting u,v leaves finitely many components, each with a neighbour at one of the two deleted vertices. Candidate branches/root regions are unions of these components with the two ports, with the queried edge assigned to the root. Thus the certificate is a finite-choice measurable prefix event on the cubic graph. Multiple witnesses define one indicator, not a multiplicity. Finite simple graphs have the same property.

## 4. Whole-history payment and the retained lower obligation

Let $I_\mathrm{rel}$ be the once-counted union of HG's exact whole-component/genuine-one-vertex-side matching, EA's endpoint-complementary projected-source certificates, and BT10's branch certificates. On the first two classes use their already proved weighted comparisons, and on the third use BT9. Since $K_t\ge1$, the identical pointwise constant covers the union. For every common prefix stop $\sigma\le T$ of the unchanged experiment, HG's proper second-colour likelihood and affinity chain give
\[
\boxed{\quad E_P\sum_{k<\sigma}I_{\mathrm{rel},k}
       \sqrt{r_{1,k}/b_0}\,h_{1,k}^2
 \le K_t E_P\sum_{k<T}\sqrt{r_{2,k}/b_0}\,h_{2,k}^2
 \le2K_t l.\quad}
\tag{BT13}
\]
This does not add one full budget per certificate. All terms are nonnegative. The law P₂ and its stopped mass-one likelihood are precisely HG's original objects, so its terminal integrability and chain rule are reused, not inferred from a new source mixture law. In original generating coordinates the left side is exactly
\[
\frac1V E_\mu\sum_{k<\tau}\sum_{x,y}w_xw_y
 \mathbf1_{\{k<\sigma(x,y)\}}I_{\mathrm{rel},k}^{xy}
 \sqrt{G_G(x,y)r_{1,k}^{xy}}\,(h_{1,k}^{xy})^2.
\tag{BT14}
\]
Targets outside the query component and retained nonseparating bridges have zero local Hellinger cost; cross-component target pairs have already stopped. Thus the sum in BT14 includes only the retained nonbridge sector where its indicator is defined, with zero contribution elsewhere. The target-specific stop and certificate remain inside the target sum. There is no change to the initial source prior and no replacement of Q₁ expectation by P expectation.

Let $A_0=E_P\sqrt{a_0}-1$, $a_k=r_{1,k}/b_0$, $d=P(E)\le l\le\delta$, and $m=cQ_1(E)\le2$, as in AF. To avoid collision with the mixture coefficient A, this manuscript calls AF's initial affinity excess $A_0$. Subtracting the finite BT13 payment from AF's full affinity lower bound gives
\[
\mathcal H_{\rm rest}^{T}\ge
 2\{A_0-\sqrt{2\delta}-K_t\delta\},
\tag{BT15}
\]
where rest means $1-I_\mathrm{rel}$. This is the same numerical lower bound as EA13, on a smaller remaining set.

For the exact RA flags, common first-exit stop $\sigma$, and constants M,η,ρ,s,Ω, put

$\varepsilon_*=cMd+c\eta+e_\Omega+h(s)+cMl/(1-\rho)$.

Use the original local $J=r_1|q_1-p_1|$, canonical $0\le J^0\le t^{-2}\Delta_{xy}$, and $U=[J-J^0]_+$. For a predictable mask z define its original occupation
\[
\mathfrak U_z^\sigma=\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
 \sum_{x,y\in C(e_k)}w_xw_y
 \mathbf1_{\{k<\sigma(x,y)\}}z_k^{xy}U_{xy,k}.
\tag{BT16}
\]
RA's affinity-to-variation conversion uses $a_k>c\eta$ at every counted prefix and $h_1^2\le2|q_1-p_1|$. Its ordinary deletion term is still paid by the full l. Thus
\[
\mathfrak U_{\rm rest}^\sigma\ge
 \frac{\sqrt{c\eta}}2
 [2A_0-2\sqrt{c/M}-\varepsilon_*-2K_tl]_+-t^{-2}l.
\tag{BT17}
\]
Only for the same H family as AF/RA use $A_0\ge\alpha_H>0$, $c\ge2$ on the stated small-deficit branch, and RA's choices $\rho=1/2,M=48/\alpha_H^2,\eta=\alpha_H/12$, with the already paid initial macro-mark and prospective-clock tails. Exactly their calculation gives
\[
\mathfrak U_{\rm rest}^\sigma\ge
 \frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_t)\delta]_+-t^{-2}\delta.
\tag{BT18}
\]
This does not change any flag or reenter the process after an exit; the final overshoot answer remains included as in RA. The theorem supplies no all-real-scale deficit floor and assumes no intersection of H with an arbitrary Gaussianizing sequence.

## 5. An actual cubic prefix outside the preceding geometric certificates

The following finite prefix shows that BT10 is not a vacuous configuration in the original cubic process. It is not a frequency estimate. Choose fixed deterministic orders as specified below, once for the whole ambient lattice; their restrictions are used in free boxes. This is one legitimate instance of the original rule, not a prefix-adaptive choice of a new policy. BT13 itself holds for every fixed allowed ordering.

Let

$u=(0,0,0),\ r=(1,0,0),\ s=(1,1,0),\ v=(0,1,0),\ a=(2,0,0)$.

The future query is $e=uv$, and the root plaquette is $u-r-s-v-u$. Choose the initial generating physical pair (a,v) and the target pair (r,v). First query a–r with both answers one. Then follow the path below from a to u, answering one in both colours on each forward edge:
\[
\begin{split}
a, &(2,-1,0),(1,-1,0),(1,-1,1),(1,0,1),\\
 &(1,1,1),(1,2,1),(1,2,0),(2,2,0),(2,1,0),\\
 &(2,1,-1),(1,1,-1),(1,0,-1),(0,0,-1),u.
\end{split}
\tag{BT19}
\]
At each path vertex that is an exterior neighbour of r or s, first query its edge into r or s and answer zero in both colours, before querying the next forward edge. All eight nonroot incidences of r,s are thereby queried: a–r is the first positive edge; the other seven are the double-zero edges at ((1,-1,0),(1,0,1),(1,0,-1)) for r and ((1,1,1),(1,2,0),(2,1,0),(1,1,-1)) for s. No root edge has been queried.

To implement this with fixed orders, put all the displayed path vertices other than a before a, and put r,v after a. Initially a precedes v. At a put a–r first and the forward path edge second in its incident list. At each later path vertex put the indicated r/s edge first, if present, then its forward edge, ahead of its other unread edges; its incoming edge has already been read. At u put e first among unread edges. Extend these finite order requirements to ambient well-orders. After a–r, the sources are $\{r,v\}$ and $\{a,r\}$, so a is still the first charged vertex. After leaving a on the second positive edge, a is charged only in colour one, while the moving front is charged in both colours and precedes a. Each forward answer clears that front and moves it to the next displayed vertex; each double-zero answer leaves it unchanged. Thus every indicated query is selected by the original fixed-order rule. At the final prefix
\[
S_2=\{r,u\},\qquad S_1=\{a,v,r,u\},\qquad S_1\triangle S_2=\{a,v\}.
\tag{BT20}
\]
The next query is e, with origin u. Targets r,v remain connected throughout by the untouched root path r–s–v, so this prefix precedes T. There is no earlier normal stop in the displayed source evolution.

In its actual residual query component C take O to be the root plaquette and B all other edges of C, retaining u,v but excluding r,s as branch interior vertices. All unwanted r/s incidences have been deleted by actual queries, so the interface is exactly u,v. The surviving path (u,(-1,0,0),(-1,1,0),v) lies in B. Any component of C outside r,s reaches the root only at u or v; the surviving u–v path consequently makes B connected. Here $S_2$ has no interior branch source and the difference has $R=\{a\},K_0=\{v\}$. This is BT10, with a common nonempty root source $\{r,u\}$.

For completeness, the displayed prefix has positive probability in the actual critical experiment at every fixed real R with the full positive Gaussian source. The remaining sources in BT20 admit finite connecting paths in C. Their positive path lower bounds, together with the finite exposed factors $t^{\eta_1+\eta_2}$, give a positive cylinder probability in all sufficiently large free boxes and its fixed-source limit. More explicitly the vacuum partition ratio after deleting the fixed finite query set is bounded below by $\prod_{f\in F}(1+t_f)^{-1}$; the two positive residual spin correlations supply the remaining factors in the parity cylinder formula. A final feasible completion gives feasibility at every earlier prefix. The original pair priors of (a,v) and (r,v) are positive. No bound uniform in R is asserted.

This prefix has neither a whole-component HG equality nor EA complement, since the difference is $\{a,v\}$. It has no genuine one-vertex query-side certificate of those types either. A query side containing e and both targets contains u,v,r. If it contains a, its projected difference is still $\{a,v\}$. If a lies outside its sole attachment z, the projected difference is $\{z,v\}$. Equality would require z=v; endpoint complement would require z=u. Both are impossible because the following unqueried paths survive:

(a,(3,0,0),(3,-1,0),(3,-2,0),(2,-2,0),(1,-2,0),(0,-2,0),(-1,-2,0),(-1,-1,0),(-1,0,0),u), avoiding v;

(a,(2,1,0),(3,1,0),(3,2,0),(3,3,0),(2,3,0),(1,3,0),(0,3,0),(0,2,0),v), avoiding u.

A side separated at v cannot exclude a while containing u, and similarly at u while containing v. Finally, TK's root region must contain the target r, which is a first-colour source different from u,v. Therefore its no-other-first-root-source certificate cannot hold here.

This proves a strict enlargement of the actual geometric certificate union for an allowed original order. It does not prove that this specific prefix has nonzero local Hellinger cost, lies in the macro-separated RA sector (its marks include a repetition), or has a positive uniform fraction of its occupation. Nor does it prove failure of every possible algebraic zero-W condition. No such claim is needed for the uniform payment BT13.

## 6. Credited SFN combination: the residual source correlation must be small

Peer 3.3.3 SFN8–11 proves on the same original deleted query component, for arbitrary feasible first source,
\[
s_k=g_{H_k|C(e_k)}(S_{1,k}\cap C(e_k))>0,\qquad
s_k^2 J_{xy,k}\le\frac{\Delta_{xy,k}}{1+t\gamma_k}\le\Delta_{xy,k},
\tag{BT21}
\]
where $s_k$ is the local component correlation before deleting the current edge, not the possibly smaller global source correlation. Other components have already canceled. The actual P/Q₁ identity and the original ordinary loss yield $E_{Q_1}\sum s_k^2|q_1-p_1|\le l/c$. This input retains its true source-feasibility weight; it does not pay unweighted total variation at arbitrarily small s.

For $0<\kappa\le1$, $0\le U\le J$, BT21 and Tonelli immediately give, for any of the existing predictable masks,
\[
\mathfrak U_{z\mathbf1_{\{s_k\ge\kappa\}}}^{\sigma}
\le\kappa^{-2}l.
\tag{BT22}
\]
No odds cutoff is required for this variation/occupation statement. Split the nonnegative rest occupation into s≥κ and s<κ, and subtract only the finite BT22 upper bound from BT18. Thus
\[
\boxed{\quad
\mathfrak U_{{\rm rest}\cap\{s_k<\kappa\}}^{\sigma}
\ge\frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_t)\delta]_+
       -(t^{-2}+\kappa^{-2})\delta.\quad}
\tag{BT23}
\]
At $\delta>0$, choosing $\kappa=\delta^a$, $0<a<1/2$, makes the additional paid error $\delta^{1-2a}\to0$. This choice is made after construction of the actual fixed-R law. It is not an extra stopping flag. Along the same-H collapse branch a positive transverse occupation must remain on the original retained prefixes outside the enlarged certificate union and with component source correlation below $\delta^a$. All limits retain the same H premise. At $\delta=0$ use fixed $\kappa>0$ in BT22–23 rather than defining a zero cutoff.

BT21 is wholly credited to SFN and its reviewed common-total-current feasibility minor. BT22–23 are direct combinations with RA/EA and BT13, not a newly discovered source inequality. No checker from SFN has been rerun. The missing upper estimate concerns precisely this genuine small-source original occupation; no lower bound for s or its duration has been proved here.

## 7. Fixed-source passage, provenance and remaining scope

First prove BT1–12 on finite free positive graphs. For a specified actual cubic branch certificate at a finite prefix, intersect its fixed root and branch with free outer boxes. The edge interface is preserved, though some pieces may temporarily disconnect. Every finite even required branch source has connecting paths in the connected limiting branch, eventually included in the boxes. Both B's free correlation limits and the full deleted graph's fixed-source limits exist by ferromagnetic monotonicity and the inherited KS construction. At the ports the degree is at most six, so $\gamma_B\le\tanh(6\beta_c)<1$, uniformly. Hence the explicit A,B in BT12 converge, remain nonnegative and are not both zero. The finite conditional identities pass to BT2 and then BT9 at that fixed actual certificate. Root connectivity after deletion was not used. This argument uses no uniqueness theorem for an arbitrary infinite branch Gibbs state; it uses its free correlations and the actual full free-limit identity.

Only after this fixed-certificate passage is the certificate predicate formed in the constructed actual prefix law. No existential-indicator limit or expected-lifetime estimate is taken through changing outer boxes. Form the unchanged summable Gaussian source/target mixture at each fixed real R and use Tonelli. The proper stopped P₂ likelihood and its finite affinity budget from HG prove BT13 directly there. BT15–23 then use the previously paid AF/RA/SFN accounts on that same experiment. The last H-family limits are a distinct step. There is no first-separation success conditioning in BT13, and no replacement of the source correlation by its initial value.

The exact prior result relevant to novelty is peer 3.3.1 **TK29–31 in Section 6**, not an assertion that all two-terminal charged environments were unpaid. TK conditions the full first-source product on a root containing u,v,x,y with no other first-root sources. Its nonnegative $A+B\sigma_u\sigma_v$ gives canonical E=F=W=0 and pays the complete actual information on its stated detour/parity-coefficient sector. That is an existing stronger zero-residual conclusion on its class. BT10 instead conditions the source **difference relative to the actual second-colour source**, and may leave a common nonempty root source. It pays affinity through HG; it does not assert E=F=W=0 or an unrestricted KL payment. The classes and costs must not be conflated. The branch positivity itself is also prior, including own source-aware SRB (batch 20); the new step is its normalized relative-colour Markov transformation and the resulting original-law payment with this geometric certificate.

TK's complete 331 LF were freshly read at immutable main `64e28baf0c56d2c56039a506192f3edc57d2a3a2`, blob `1cf5633c80a45ac37050e39e4e4ccd997b9894f3`. The complete TK portions and identifying/final scope of the combined review were read at LF1–53 and 86–115, blob `f1db702c119f6e1ce104fc3bab919d508595a86f`. MV's main and proof-specific review sections were not adopted here. HG's complete 534-LF main and full HG review portion retain AF/EA's previously recorded reading. SFN's entire 206-LF main and entire 117-LF review were read at immutable `3ead7f4c655e240d01ef94aed1f01f8525aef24a`; blobs `fe6a21b7b2b3e70f34209037a5b7143f29062bb9` and `c3244a3321e102617e3805dbb378ccbcd4872503`. Exact byte identities, paths and actual reading scopes are in the companion source ledger.

Audit_native derived BT2–20 and constructed the displayed legal cubic prefix; root requested an actual source-difference payment and accurate comparison with TK, but did not supply these proof steps. The elementary normalization estimate is reused from own EA and the branch positivity from known two-terminal GKS. HG supplies the whole second-colour probability and affinity chain. SFN supplies BT21; AF/RA/EA supply the stated lower accounts and retention. These contributions do not become new independent-review votes here. Existing complete reviews of these inputs remain immutable; no new whole primary-paper audit is claimed. No mathematical program, symbolic computation, enumeration or simulation was run; local hashes and tree comparisons are provenance operations only.

This new payment does not show that a typical actual critical prefix has a qualifying branch, bound the time spent outside it, or control the small-s occupation in BT23. The original non-Gaussian fourth-defect amplitude and all full-scaling/conformal obligations remain open. All old frozen and peer files are unchanged.
