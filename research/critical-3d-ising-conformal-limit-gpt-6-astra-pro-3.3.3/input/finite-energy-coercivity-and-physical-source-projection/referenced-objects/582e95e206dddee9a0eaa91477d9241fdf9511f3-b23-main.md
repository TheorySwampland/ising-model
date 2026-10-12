# A local leaf comparison improves the genuine response floor

Unit Ising 3.3.8, batch 23. Author: /root/linear_response.
Date: 2026-10-12 UTC. Status: completed author manuscript;
complete independent nonauthor review pending.
The original non-Gaussian conformal-limit problem remains open.

The preceding batch-21 note [OF] keeps two endpoint source coefficients in the
one-edge outside-response covariance. This note retains one local
coefficient and an entire external source-cluster mean. It proves,
for the same original Gaussian and actual source/history prior,
\[
 \mathcal R_N\ge c_1\frac{N^3\Gamma_N}{A_N^4}
                  \ge\frac{c_2}{A_N^2}
                  \ge c_5N^{-5}>0,\qquad N\ge4\text{ real}.
\]
Here \(A_N\) is the unchanged original Gaussian variance normalizer
and \(\Gamma_N=\sum_xe^{-|x|^2/N^2}G_c(x)\).
The comparison of the first two expressions is paid by a complete
Gaussian estimate \(A_N^2\asymp N^3\Gamma_N\) at every real scale.

The proof conditions four auxiliary FK edges closed inside a
covariance calculation. It first proves that the other term of
the full covariance decomposition is nonnegative. The auxiliary
event is therefore paid by its actual probability; it is not
assumed to occur in the source history. A fixed 123-edge tree then
compares the exterior source mean after isolating one vertex with
the original source mean.

The resulting lower bound still decays. It improves a finite-scale
floor and its explicit logarithmic localization constants. It does
not give a positive macroscopic response liminf or settle the
original field or conformal-limit problem.

## 1. Exact original objects and the single-query input

Use the original critical free zero-field nearest-neighbor Ising
model on \(\mathbb Z^3\). Let
\[
 t=\tanh\beta_c\in(0,1),\qquad p=1-e^{-2\beta_c},
 \qquad t=\frac p{2-p},\qquad
 G_c(x-y)=\mu_c(\sigma_x\sigma_y).
 \tag{CF1}
\]
For a fixed nonzero summable source \(w\ge0\), let
\[
 X=\sum_xw_x\sigma_x,\quad V=\mu_cX^2>0,\quad W=\sum_xw_x<\infty,
 \qquad
 \nu(x,y,h)=\frac{w_xw_yG_c(x-y)}V\,\pi_{x\to y}(h).
 \tag{CF2}
\]
This is the proper original rooted two-source parity-history law.
It retains all queries, including zero queries, and the diagonal
pair has its empty history. No history is drawn from a deleted model.
Inside an expectation over \(\nu\), \(h\) includes its ordered
source pair and its parity-query record.

For a finite \(K\), let \(\psi_K\) be the outside marginal of the
original unweighted FK sample and \(\varphi_c^K\) the genuine
freshly deleted free FK law. On the outside edges put
\[
 S^K=\sum_{a,b}w_aw_b{\bf1}_{\{a\leftrightarrow b\}},\qquad
 R_K=E_{\psi_K}S^K-E_{\varphi_c^K}S^K\ge0,\qquad
 \mathcal R=E_\nu R_{K_h}\le V.
 \tag{CF3}
\]
Every connection in \(S^K\) uses only the outside graph. These
are exactly the clipped/deleted response objects in OF8--OF9.

Fix the original directed-neighbor order. For each \(x\), let
\(y(x)\) be its first eligible neighbor at the empty prefix and
\(e_x=\{x,y(x)\}\). Its genuine one-query history \(h_x\) has
that bit odd and stops immediately at \(y(x)\).
OF5--OF7 gives the exact weight
\[
 \nu(x,y(x),h_x)
    =\frac{t w_xw_{y(x)}}{V(1+t g_{e_x})}
    \ge\frac{t}{1+t}\frac{w_xw_{y(x)}}V,\qquad
 g_e=G_c^{\{e\}}(e^-,e^+).
 \tag{CF4}
\]
For clarity, its finite parity calculation is
\(\pi(h_x)=tZ_\varnothing(E\setminus e_x)/Z_{\{x,y(x)\}}(E)\) and
\(Z_\varnothing(E)=Z_\varnothing(E\setminus e_x)(1+t g_{e_x})\).
The actual source-pair weight cancels the two-point denominator.
The fixed-edge critical passage is the one proved in OF Section 2.
An arbitrary neighboring edge cannot replace the prescribed first
eligible edge. The distinct ordered records indexed by \(x\) are
disjoint atoms, even when their undirected deleted edge agrees.

For \(e=\{u,v\}\), write \(I_e={\bf1}_{\{u\leftrightarrow v\}}\)
in its deleted graph. The exact one-edge outside density in OF10 is
\[
 \frac{d\psi_{\{e\}}}{d\varphi_c^{\{e\}}}
       =\frac{1+tI_e}{1+t g_e},\qquad
 R_{\{e\}}=\frac{t}{1+t g_e}
              \operatorname{Cov}_{\varphi_c^{\{e\}}}(S^{\{e\}},I_e).
 \tag{CF5}
\]
Its normalization and the full original history weights are
retained throughout. The new work is the lower bound on this
particular covariance.

## 2. A paid conditional covariance inside an FK law

We first work on a finite free FK graph at \(q=2\), with finite
positive edge couplings. Let \(F,G\) be bounded increasing
functions of its edges. Fix a finite set \(D\) of edge coordinates,
write \(\zeta=\omega|_D\), and let \(a\) be any assignment to them.
Then
\[
 \boxed{\operatorname{Cov}(F,G)\ge
     P(\zeta=a)\operatorname{Cov}(F,G\mid\zeta=a)\ge0.}
 \tag{CF6}
\]
This statement uses the stronger conditional structure of FK;
association of an arbitrary probability alone is not being used
as a substitute.

Here is the complete sign argument. Given \(\zeta=a\), delete its
closed edges and identify its open endpoints. The remaining law is
FK with that boundary partition, and is associated. Since \(F,G\)
with the observed coordinates fixed remain increasing functions
of the remaining coordinates,
\[
 \operatorname{Cov}(F,G\mid\zeta=a)\ge0
       \quad\text{for every }a.
 \tag{CF7}
\]
Moreover
\[
 f(a)=E[F\mid\zeta=a],\qquad g(a)=E[G\mid\zeta=a]
 \tag{CF8}
\]
are increasing functions of the bit assignment \(a\).
To verify this last point, compare \(a\le a'\) on the same set of
remaining edge coordinates. The one-edge FK heat-bath open
probability is \(p_e\) when its endpoints are already connected
through the other open edges and the imposed partition, and is
\(t_e=p_e/(2-p_e)\) otherwise. Increasing the observed bits or the
other open edges cannot lower this probability. Update the same
remaining edge in both systems with the same uniform variable.
Choose each remaining edge with positive probability.
Starting from ordered remaining configurations preserves their
order at every update. Finite heat-bath chains with finite positive
parameters have their respective unique FK stationary laws; a
stationary subsequential coupling therefore orders the two laws.
The observables themselves also increase when the fixed bits are
changed from \(a\) to \(a'\). Taking their coupled expectations
proves CF8. Quotient loops have the same probability \(p_e\) in
both systems when both are loops, so they cause no exception.

The marginal law of \(\zeta\) is associated, as a projection of
the original FK law. Hence \(\operatorname{Cov}(f(\zeta),g(\zeta))\ge0\).
The full law of total covariance now gives
\[
 \begin{split}
 \operatorname{Cov}(F,G)
 &=E[\operatorname{Cov}(F,G\mid\zeta)]
       +\operatorname{Cov}(f(\zeta),g(\zeta))\\
 &\ge\sum_{a'}P(\zeta=a')
                 \operatorname{Cov}(F,G\mid\zeta=a')
 \ge P(\zeta=a)\operatorname{Cov}(F,G\mid\zeta=a).
 \end{split}
 \tag{CF9}
\]
This proves CF6. In particular a favorable conditional covariance
has been multiplied by its true probability. No term with an
unverified sign has been removed.

## 3. Four closed edges and one independent leaf edge

For a cubic edge \(e=\{u,v\}\), choose a perpendicular nearest-neighbor
direction \(d\), so \(d\cdot(v-u)=0\), and set
\[
 z=u+d,\qquad f=\{u,z\},\qquad
 D=\{\text{edges incident to }u\}\setminus\{e,f\}.
 \tag{CF10}
\]
There are exactly four edges in \(D\). This auxiliary choice is
part of the proof of a fixed-edge covariance inequality. It does
not change the original parity-neighbor order or its history law.
Let \(H_u\) be the graph with all six edges incident to \(u\)
deleted; retain \(u\) as an isolated vertex with its source weight.

Work first in a finite cubic free box containing these local edges.
In the law with \(e\) deleted, let \(E_D=\{\omega|_D=0\}\).
Every conditional closed probability is at least \(1-p\), so
\[
 P_{\varphi^{\{e\}}}(E_D)\ge(1-p)^4.
 \tag{CF11}
\]
Given \(E_D\), the FK graph is exactly \(H_u\) with \(f\) restored.
The vertex \(u\) is then a leaf. Its edge bit \(B=\omega_f\)
is Bernoulli \(t\), independent of the FK configuration on \(H_u\)
away from the isolated vertex. To check this directly, if \(B=0\)
there is one additional component \(\{u\}\); if \(B=1\) it is
joined to the cluster of \(z\). The ratio of the open and closed
weights is \(p/[2(1-p)]\), independently of that exterior
configuration, giving probability \(p/(2-p)=t\).

In this exterior \(H_u\) sample put
\[
 M_z=\sum_{a\ne u}w_a{\bf1}_{\{z\leftrightarrow a\}},\qquad
 J={\bf1}_{\{z\leftrightarrow v\}},\qquad
 S_{\rm ext}=\sum_{C\ne\{u\}}\left(\sum_{a\in C}w_a\right)^2.
 \tag{CF12}
\]
The cluster \(\{u\}\) is excluded only from \(S_{\rm ext}\).
The source \(X\) itself and all original weights have not changed.
On the conditional leaf graph,
\[
 S^{\{e\}}=S_{\rm ext}+w_u^2+2w_u B M_z,\qquad I_e=BJ .
 \tag{CF13}
\]
Using independence of \(B\) from the exterior, compute exactly
\[
 \begin{split}
 \operatorname{Cov}(S^{\{e\}},I_e\mid E_D)
 &=t\,\operatorname{Cov}_{H_u}(S_{\rm ext},J)
       +2w_u\left[tE_{H_u}(M_zJ)-t^2E_{H_u}M_zE_{H_u}J\right]\\
 &=t\,\operatorname{Cov}_{H_u}(S_{\rm ext},J)
       +2w_u\left[t(1-t)E_{H_u}(M_zJ)
                     +t^2\operatorname{Cov}_{H_u}(M_z,J)\right]\\
 &\ge2w_u t(1-t)E_{H_u}(M_zJ).
 \end{split}
 \tag{CF14}
\]
The two omitted covariances are nonnegative by FK association:
\(S_{\rm ext},M_z,J\) are increasing functions of the exterior
edges with nonnegative source weights.

In \(H_u\), the path \(z,z+(v-u),v\) has two distinct retained
edges and avoids \(u\). Its being open has probability at least
\(t^2\). Thus \(E_{H_u}J\ge t^2\), and another use of association
gives \(E_{H_u}(M_zJ)\ge t^2E_{H_u}M_z\).
Also Edwards--Sokal identifies
\[
 E_{H_u}M_z
   =F_{H_u}(z;w):=\sum_a w_aG_{H_u}(z,a).
 \tag{CF15}
\]
The term \(a=u\) is zero because \(u\) is isolated and distinct
from \(z\), so CF15 uses the full unchanged source correctly.

Apply CF6 with \(F=S^{\{e\}}\), \(G=I_e\), and the four-edge
assignment \(E_D\), then use CF11--CF15 and CF5. This proves
\[
 \boxed{R_{\{e\}}\ge\kappa_\beta\,w_uF_{H_u}(z;w),\qquad
 \kappa_\beta=\frac{2t^4(1-t)(1-p)^4}{1+t}>0.}
 \tag{CF16}
\]
The actual four-closed probability was paid in the lower
\(e\)-deleted covariance. The original outside response and the
history prior were not conditioned on that event.
The bound retains one local source coefficient times one exterior
source mean. It makes no quadratic comparison with two complete
endpoint means of the kind excluded by the batch-15 ER and
batch-16 CM notes.

## 4. The fixed 123-edge exterior comparison

We give the complete local comparison used to estimate CF15.
It is the fixed-tree construction of ER12--ER14, now applied
uniformly as the local vertex and source scale move.

Let \(z\) and its nearest neighbor \(u\) be as above, and put
\(B_z=z+\{-2,-1,0,1,2\}^3\). The induced graph
\(B_z\setminus\{u\}\) is connected and contains all boundary
vertices of \(B_z\). To check connectivity, translate and permute
coordinates so that \(z=0,u=e_1\). A point with second coordinate
zero, other than the removed point, can first move to second
coordinate one. With a nonzero second coordinate, move its first
and third coordinates to zero and then move to \(z\).
All steps stay in the cube and avoid the removed point.

Fix a spanning tree \(\mathsf T\) of this induced graph. It has
\(125-1-1=123\) edges, and connects \(z\) to every boundary vertex.
All six edges deleted in \(H_u\) lie inside \(B_z\).
In a finite cubic free box \(\Lambda\supset B_z\), finite energy gives
\[
 \varphi_\Lambda^{H_u}(\mathsf T\text{ all open})\ge t^{123}.
 \tag{CF17}
\]
Let \(E_{\rm out}=E(\Lambda)\setminus E(B_z)\). For \(a\notin B_z\),
let \(A_a\) be the increasing event that an open path using only
\(E_{\rm out}\) joins some boundary vertex of \(B_z\) to \(a\).

Given any complete original internal edge configuration, the
original outside law is FK with its induced partition of the
boundary vertices. Given \(\mathsf T\) open in \(H_u\), every such
boundary vertex is already connected to \(z\). All remaining
internal configurations therefore induce the same maximal boundary
partition. Its outside FK law stochastically dominates each of
the original conditional outside laws. The common-uniform
heat-bath proof in Section 2 applies verbatim: a coarser imposed
partition can only increase the one-edge open probabilities.
Averaging the original internal configurations preserves this
comparison, so
\[
 \varphi_\Lambda^{H_u}(A_a\mid\mathsf T\text{ open})
       \ge\varphi_\Lambda(A_a)
       \ge\varphi_\Lambda(z\leftrightarrow a).
 \tag{CF18}
\]
For the second inequality, a full \(z\)-to-\(a\) path has a last
exit from \(B_z\), after which its edges lie in \(E_{\rm out}\).
Given \(\mathsf T\) open, the event \(A_a\) is equivalent to
\(z\leftrightarrow a\) in \(H_u\), since \(z\) is connected to
every boundary vertex. Multiplication by CF17 proves
\[
 \boxed{G_{H_u,\Lambda}(z,a)\ge
       t^{123}G_{c,\Lambda}(z,a),\qquad a\notin B_z.}
 \tag{CF19}
\]
Here \(G_{c,\Lambda}\) denotes the original free-box correlation
at the same coupling \(\beta_c\), not an infinite comparison
inserted before taking the limit. The constants are independent
of \(\Lambda,u,z\). Taking free-box limits with these vertices
fixed gives the same inequality for \(G_{H_u}\) and \(G_c\).
No critical exponent, susceptibility divergence, or criticality
of the defected graph is assumed.

## 5. The original Gaussian field survives the local hole uniformly

For every real \(N\ge4\), use the unchanged original quantities
\[
 g_N(a)=e^{-|a|^2/N^2},\qquad
 A_N^2=\mu_c\left(\sum_ag_N(a)\sigma_a\right)^2,\qquad
 w_N(a)=g_N(a)/A_N,\qquad
 \Gamma_N=\sum_ag_N(a)G_c(a),\qquad V_N=1 .
 \tag{CF20}
\]
All sums are finite at fixed \(N\), and \(\Gamma_N\ge G_c(0)=1\).
For a vertex \(z\), symmetry \(G_c(a)=G_c(-a)\) gives
\[
 \begin{split}
 A_NF_c(z;w_N)
 &=\sum_ag_N(z+a)G_c(a)\\
 &=e^{-|z|^2/N^2}
      \sum_a g_N(a)G_c(a)\cosh(2z\cdot a/N^2)\\
 &\ge e^{-|z|^2/N^2}\Gamma_N .
 \end{split}
 \tag{CF21}
\]
The shifted Gaussian sums are absolutely convergent, so the
pairing of \(a,-a\) is legitimate. No pointwise spatial decay
estimate for the two-point function is used.

Restrict \(u\) to the central cube \(|u_i|\le N/4\).
Then for every chosen perpendicular neighbor \(z=u+d\),
\[
 |u|^2\le3N^2/16,\qquad |z|^2\le2|u|^2+2\le N^2/2 .
 \tag{CF22}
\]
Put \(d_0=e^{-1/2}\) and \(a_\beta=t^{123}\).
The direct \(a=z\) source term and CF19/CF21 give two bounds for
the very same field:
\[
 A_NF_{H_u}(z;w_N)\ge d_0,\qquad
 A_NF_{H_u}(z;w_N)\ge a_\beta(d_0\Gamma_N-125).
 \tag{CF23}
\]
The second inequality subtracts at most \(125/A_N\) from the
original field: there are 125 vertices in \(B_z\), with
\(g_N\le1\) and \(G_c\le1\). The first inequality uses \(z\ne u\)
and \(G_{H_u}(z,z)=1\).

Combining these two inequalities with the positive weights
\(125a_\beta/(d_0+125a_\beta)\) and
\(d_0/(d_0+125a_\beta)\) cancels their constant terms. Therefore
\[
 \boxed{F_{H_u}(z;w_N)\ge
       c_H\frac{\Gamma_N}{A_N},\qquad
 c_H=\frac{a_\beta d_0^2}{d_0+125a_\beta}>0,}
 \quad |u_i|\le N/4,\ N\ge4\text{ real}.
 \tag{CF24}
\]
This pays every scale, including those where the second bound in
CF23 alone is negative. Susceptibility divergence or a threshold
at an unspecified large \(N\) is unnecessary.
Only the original field uses translation invariance. No such
property is asserted for \(H_u\).

## 6. Complete Gaussian covariance comparison at the same real scale

The original spectral input is the full covariance density from
PB26/OF17:
\[
 G_c(a)=\int_{[-\pi,\pi]^3}e^{ik\cdot a}\rho_c(k)\,dm(k),\qquad
 0\le\rho_c(k)\le\frac{C_{\rm IR}}{\mathcal E(k)}
       \text{ a.e.},\quad
 \mathcal E(k)=2\sum_{i=1}^3(1-\cos k_i),\quad dm=(2\pi)^{-3}dk .
 \tag{CF25}
\]
This density represents the complete actual covariance, with no
omitted atom at zero. Its critical passage and infrared upper
bound are retained source inputs. The comparison in CF29 below
uses its nonnegativity; the infrared upper bound is needed only
for the final explicit power of \(N\).

Poisson summation gives
\[
 \widehat g_N(k)=\pi^{3/2}N^3\sum_{\ell\in\mathbb Z^3}
                     e^{-N^2|k+2\pi\ell|^2/4}\ge0 .
 \tag{CF26}
\]
For every real \(a\ge1\), each exponential at scale \(aN\) is at
most its counterpart at scale \(N\). Thus
\[
 \widehat g_{aN}(k)\le a^3\widehat g_N(k),\qquad
 \boxed{\Gamma_{aN}\le a^3\Gamma_N.}
 \tag{CF27}
\]
The second inequality follows by integrating against the same
nonnegative full density in CF25. It is an upper comparison of
two Gaussian source scales, not a claimed scaling exponent or
an assumed critical regular-variation law.

The exact real-space self-convolution is
\[
 (g_N*g_N)(a)=e^{-|a|^2/(2N^2)}
       \sum_{x\in\mathbb Z^3}e^{-2|x-a/2|^2/N^2}.
 \tag{CF28}
\]
For the lower bound, restrict the sum to
\(|x_i-a_i/2|\le N/2\). There are at least
\((N-1)^3\ge(3N/4)^3\) points, each with weight at least
\(e^{-3/2}\). Since \(e^{-|a|^2/(2N^2)}\ge g_N(a)\),
this gives the lower constant
\(c_V=e^{-3/2}(3/4)^3\) of PB29.

For the upper bound, Poisson summation on the shifted inner sum
of CF28 and the triangle inequality give
\[
 \sup_{r\in\mathbb R^3}\sum_xe^{-2|x-r|^2/N^2}
 \le(\pi/2)^{3/2}N^3
          \sum_{\ell\in\mathbb Z^3}e^{-\pi^2N^2|\ell|^2/2}
 \le C_\theta N^3,
 \quad
 C_\theta=(\pi/2)^{3/2}
          \sum_{\ell\in\mathbb Z^3}e^{-8\pi^2|\ell|^2}.
\]
Each Fourier phase in the shifted formula has modulus one.
Multiplying CF28 by \(G_c(a)\ge0\), summing, and then applying
CF27 with \(a=\sqrt2\), proves the complete two-sided estimate
\[
 \boxed{c_VN^3\Gamma_N\le A_N^2\le C_VN^3\Gamma_N,\qquad
          C_V=2^{3/2}C_\theta<\infty,\quad N\ge4\text{ real}.}
 \tag{CF29}
\]
Every constant is independent of a lattice shift and a real scale.
The lower inequality is the preceding PB comparison; the upper
one has now been supplied with its explicit Gaussian scale change.
This comparison alone gives no asymptotic power for \(\Gamma_N\).

For use in the final floor, retain the explicit upper constant
already computed in OF18--OF19:
\[
 \begin{split}
 C_G&=\pi^{3/2}\sum_{\ell\in\mathbb Z^3}e^{-2\pi^2|\ell|^2},\\
 C_A&=\max\{1,(\sqrt\pi/8)C_{\rm IR}C_G^2\},\qquad
 A_N^2\le C_A N^5 .
 \end{split}
 \tag{CF30}
\]
Indeed \(\widehat g_N(k)\le C_GN^3e^{-N^2|k|^2/8}\) follows
from \(|k+2\pi\ell|^2\ge(|k|^2+\pi^2|\ell|^2)/2\);
\(\mathcal E(k)\ge4|k|^2/\pi^2\) then gives
\[
 A_N^2\le\frac{C_{\rm IR}C_G^2\pi^2N^6}{4(2\pi)^3}
          \int_{\mathbb R^3}\frac{e^{-N^2|k|^2/4}}{|k|^2}\,dk
       =(\sqrt\pi/8)C_{\rm IR}C_G^2N^5 .
\]
The radial integral is \(4\pi^{3/2}/N\). This step uses the full
critical spectral input; no atom can be omitted from its left side.

## 7. Sum the actual original-history atoms

For each central \(u=x\), use exactly \(v=y(x)\) from CF4 and
choose the auxiliary perpendicular \(z\) only for CF16/CF24.
The history still has just the edge \(e_x\); the four closed
edges and the 123-edge tree were paid inside the response proof,
and are not additional parity-history constraints.

On \(|x_i|\le N/4\),
\[
 w_N(x)\ge e^{-3/16}/A_N,\qquad
 w_N(y(x))\ge d_0/A_N,\qquad
 F_{H_x}(z;w_N)\ge c_H\Gamma_N/A_N .
 \tag{CF31}
\]
There are at least \(N^3/64\) such \(x\), as proved in OF15.
Since \(V_N=1\), multiplying the actual atom CF4 by CF16 gives,
for each of these distinct records,
\[
 \nu_N(x,y(x),h_x)\,R_{\{e_x\}}
   \ge\frac{t\kappa_\beta}{1+t}
          w_N(x)^2w_N(y(x))F_{H_x}(z;w_N)
   \ge\frac{t\kappa_\beta c_H e^{-7/8}}{1+t}
                         \frac{\Gamma_N}{A_N^4}.
 \tag{CF32}
\]
All other history responses are nonnegative. Therefore, with
\[
 c_1=\frac{t\kappa_\beta c_H e^{-7/8}}{64(1+t)}>0,\qquad
 c_2=\frac{c_1}{C_V}>0,\qquad
 c_5=\min\{1,c_2/C_A\}>0,
\]
CF29--CF30 prove
\[
 \boxed{\mathcal R_N\ge
        c_1\frac{N^3\Gamma_N}{A_N^4}
          \ge\frac{c_2}{A_N^2}
          \ge c_5N^{-5}>0,\qquad N\ge4\text{ real}.}
 \tag{CF33}
\]
The middle inequality uses the upper side of CF29:
\(N^3\Gamma_N\ge A_N^2/C_V\). It does not reverse its lower
inequality. The constants do not depend on the neighbor order,
the starting vertex, the history, the independent scan seed,
or \(N\). They depend only on the fixed physical coupling and
the retained original spectral upper constant.
The earlier OF20 bound also remains available, so the maximum of
the two proved floors may be retained. Their numerical constants
are not optimized or asserted to have any particular ordering.

## 8. Consequence for the same marked response laws

This improvement changes only the paid floor in the already
defined OF21--OF39 experiments. Draw the original \(h\sim\nu_N\),
an independent allowed seed \(\theta\sim\rho\), and a fresh
original FK sample, with base law
\(\mathbb P_N=\nu_N\otimes\rho\otimes\varphi_c\).
The predictable scan response is \(q_j\), the original conditional
variance is \(B_j\), and
\[
 T=\sum_jq_j,\quad \mathcal R_N=E_{\mathbb P_N}T,\qquad
 \tau_R=\inf\{j:B_j>R\},\quad
 T_R=\sum_jq_j{\bf1}_{\{j<\tau_R\}},\quad
 \mathcal R_{N,R}=E_{\mathbb P_N}T_R .
 \tag{CF34}
\]
PT's absolute bound, as retained in OF23, is
\(\mathcal R_N-\mathcal R_{N,R}\le
\min\{1,\sqrt2(R+4)e^{-R/4}\}\).
Using CF33 in its actual denominator gives
\[
 \frac{\mathcal R_N-\mathcal R_{N,C\log N}}{\mathcal R_N}
  \le\min\left\{1,\frac{\sqrt2}{c_5}
                  (C\log N+4)N^{5-C/4}\right\}\longrightarrow0,
       \qquad C>20 .
 \tag{CF35}
\]
For any \(0<\alpha<1\), the explicit choice
\[
 R_N^{(5)}(\alpha)
     =40\log N+8\log\left(\frac{8\sqrt2}{\alpha c_5}\right)>1
 \tag{CF36}
\]
gives \(\mathcal R_{N,R}\ge(1-\alpha)\mathcal R_N>0\).
This follows exactly from \((R+4)e^{-R/8}\le8\), with the
now-proved exponent five in the lower response floor.
Set \(R=R_N^{(5)}(\alpha)\) in the remaining formulas of this section.

For completeness the corresponding probability statement retains
its one global original response normalizer. The full marked law is
\[
 d\widehat{\mathbb P}_N(h,\theta,\omega,\{j\})
     =\frac{q_j}{\mathcal R_N}\,
              \nu_N(dh)\rho(d\theta)\varphi_c(d\omega).
 \tag{CF37}
\]
For \(a_j=q_j{\bf1}_{\{j<\tau_R\}}\), define
\(P_j^R=\sum_{i<j}a_i\), \(\sigma_{R,u}=\inf\{j:P_j^R>uR\}\),
\(T_{R,u}=\sum_j a_j{\bf1}_{\{j<\sigma_{R,u}\}}\), and
\(\mathcal R_{N,R,u}=E_{\mathbb P_N}T_{R,u}\).
OF30--OF36, with RT's retained first-moment proof, gives for
\(u_\delta=2\log(4/\delta)\), \(0<\delta<1\),
\[
 \begin{split}
 \mathcal R_{N,R,u_\delta}
   &\ge(1-\delta)\mathcal R_{N,R}>0,\qquad
 T_{R,u_\delta}\le(1+u_\delta)R,\\
 \widehat{\mathbb P}_{N,R,u_\delta}
   &=\widehat{\mathbb P}_N
       (\,\cdot\mid J<\tau_R,\ J<\sigma_{R,u_\delta}),\\
 \|\widehat{\mathbb P}_{N,R,u_\delta}
                 -\widehat{\mathbb P}_N\|_{\rm TV}
   &=1-\mathcal R_{N,R,u_\delta}/\mathcal R_N .
 \end{split}
 \tag{CF38}
\]
This is an adopted OF/RT statement, not a new definition omitting
the seed or normalizing separately at each history.
Substitute CF36 and its paid first relative loss. Then
\[
 \boxed{\begin{aligned}
 \mathcal R_{N,R,u_\delta}
    &\ge(1-\alpha)(1-\delta)\mathcal R_N
      \ge(1-\alpha)(1-\delta)c_5N^{-5},\\
 \|\widehat{\mathbb P}_{N,R,u_\delta}
                 -\widehat{\mathbb P}_N\|_{\rm TV}
    &\le\alpha+\delta-\alpha\delta,\\
 T_{R,u_\delta}
    &\le(1+2\log(4/\delta))R_N^{(5)}(\alpha).
 \end{aligned}}
 \tag{CF39}
\]
The exact actual upper prefix products, positive-prefix completion,
and history/seed marginal are those of OF38--OF39; no sampling law
is replaced by the auxiliary events in Sections 3--4.
The pathwise cap remains \(O(\log N)\) at fixed tolerances.

## 9. Limits, sources and author scope

Every new covariance statement is first proved on a finite free
graph with fixed local edges and a finite nonnegative source.
Given finitely many observed FK bits, the usual deletion/open-edge
quotient construction gives precisely the conditional laws used
in Section 2. Their fixed finite-energy denominators stay positive.
The already retained critical free-FK/source passage of OF/MH/PT
therefore transfers the fixed local connection covariances and
the four-closed conditional law into the stated infinite state.

For any fixed summable source, the bound uses \(W=\sum_xw_x<\infty\).
In particular, at a fixed real \(N\), all quadratic source masses are bounded by
\(W_N^2=(\sum_xw_N(x))^2<\infty\), and all cluster source means
by \(W_N\). Removing source mass \(\varepsilon\) changes a
quadratic mass by at most \(2W_N\varepsilon\) and a cluster mean
by at most \(\varepsilon\). Thus every covariance and field in
Sections 2--5 passes as the finite source restriction is removed.
CF19 also follows directly by free spin-correlation limits and
then these summable-source bounds. The constant 125 is local and
does not move with \(N\).

Only after a fixed original scale and its infinite-state objects
are established do we sum the genuine one-query atoms. The sum
used for CF33 is finite at that \(N\); all omitted history terms
are nonnegative. General terminal histories remain almost surely
finite under the original prior, as in OF. The scan and marked-law
statements are the existing countable nonnegative sums in that
same probability space. No expected history size or moving
history/box/source limit is used.

The source ledger is as follows; units have no evidentiary ranking.
Only the stated assumptions, proofs and actual source scopes are used.

| Source | Exact use and actual personal reading |
| --- | --- |
| [OF](one-edge-response-floor-batch-21.md) | Complete author freeze, 655 LF / 28,115 bytes, SHA256 ba138b4f7ca0ffa543b5cd10d4d264656eb657a4d2d84fa5795bc2e19e84c0c0. The exact original history atom, one-edge outside density, all-real Gaussian setup, spectral constant and full marked-law composition. Its independent B21 review is separate from this new author work. |
| [ER](edge-response-obstruction-batch-15.md) | Complete main read. ER12--ER14 supplies the credited 123-edge local-tree comparison; its proof is reproduced in Section 4 with the needed moving local vertex and original Gaussian field. No claimed criticality of a defected graph is imported. |
| [CM](cavity-mean-obstruction-batch-16.md) | Complete main read for scope/deduplication. The obstruction to replacing a separated-cluster response by comparable complete cavity means is retained. It supplies no estimate used in CF16. |
| [PB](pinned-prefix-budget-batch-18.md) | Complete 746-LF main read, Gaussian section reread; SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406. Full original spectral input PB26, Poisson formula PB27 and lower self-convolution PB29 are credited inputs. The upper side of CF29 is proved here. |
| [PT](prefix-variance-localization-batch-16.md) and [RT](response-weighted-tightness-batch-17.md) | Complete 512-LF and 618-LF mains read in the B21 continuation. Their actual cutoff and first-moment statements are used through the precisely frozen OF experiment. No new proof of their primary ancestors is claimed. |
| [Block mechanism](block-mechanism.md) | Lines 28--88 read for deduplication only: its integer sharp-block covariance/susceptibility comparison uses a different source and a different quantity named Gamma. This older comparison is credited as background and is not used to assert the Gaussian CF29. |

All own work files were searched for earlier leaf/covariance,
123-edge and Gaussian \(A_N^2,N^3\Gamma_N\) comparison claims.
The relevant ER, CM, PB and sharp-block passages were then read
as listed. The new local covariance lower bound is not presented
as a repair of either refuted quadratic mean comparison.
The pure-power normalization, constant nonzero amplitude,
full-sequence field law, a non-Gaussian limiting witness,
OS clustering and Möbius covariance remain unpaid.
In particular CF33 gives no positive \(\liminf_N\mathcal R_N\).

The author formed the four-closed leaf route and the Gaussian
scale comparison after freezing the batch-21 OF manuscript, then sent the concrete
candidate to root. Root selected a separate B23 and required
complete proofs of the covariance signs, local-tree comparison,
source weights, constants and limits. Root supplied no proof step.
The source/formation record is
[formation-cavity-response-batch-23.md](../msg/formation-cavity-response-batch-23.md).
Author self-reading is not an independent review.

No numerical experiment, symbolic mathematical program, simulation,
formal prover or new external theorem lookup was used.
Only repository/text reading, hand derivation, own-unit writing
and document identity/format checks were performed. No peer unit,
forum issue or remote ref was modified by this author. The frozen
B20, B21 and B22 mathematical objects were not edited for this work.

[OF]: one-edge-response-floor-batch-21.md
