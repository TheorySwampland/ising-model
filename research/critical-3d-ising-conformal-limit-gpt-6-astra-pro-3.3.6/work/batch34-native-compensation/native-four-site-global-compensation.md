# Actual native covariance: two-source parity compensation and the complete four-site theorem

**Unit:** Ising 3.3.6. **Developer:** /root/noncollision_response_review, under the research direction and scope checks of /root. **Date:** 2026-10-12 UTC. This is new author development with zero independent review votes. It is separate from this developer's earlier independent NV, KR, NPR and TI reviews and earlier CN authorship.

**Outcome.** Every finite free zero-field ferromagnetic Ising graph on at most four vertices has nonnegative actual native covariance between a pair kernel and every even-source kernel. The six possible original edge strengths are arbitrary finite nonnegative numbers. A universal exact two-source parity identity gives an explicit retained fraction of the original spin covariance. On four vertices its remaining conditional term has a nonnegative sign, because the relevant actual overlap posterior reduces to two native graphs ordered by addition of nonnegative interactions. A separate proposition transfers this result through the already proved TI elimination of decorations with at most three retained terminals. No small-coupling restriction or equality among strengths is used.

The unrestricted larger-graph sign remains open. This theorem does not assert full native-vector association, arbitrary-exterior comparison, a macroscopic response floor, or any critical conformal-limit conclusion. The original non-Gaussian full three-dimensional Ising CFT target remains **OPEN**.

## 1. Original law, native kernels and source credit

Let G=(V,E) be finite, with distinct endpoints on every edge, finite strengths J_e>=0, free boundary and zero field. Missing edges can be assigned strength zero. Use normalized counting:

\[
Z_G(J)=2^{-|V|}\sum_\sigma
 \exp\!\left(\sum_{e=ij}J_e\sigma_i\sigma_j\right),\qquad
g_A=\mathbb E_{\mu_J}\sigma_A,\qquad \sigma_\varnothing=1.
\tag{NG1}
\]

Repeated marks cancel by symmetric difference. Take two independent samples from this same original law, put eta= sigma sigma', and write rho_J for the overlap law. If A_eta={i:eta_i=+1}, the exact change of variables gives

\[
\rho_J(\eta)=\frac{2^{-|V|}
 Z_{G[A_\eta]}(2J)Z_{G[V\setminus A_\eta]}(2J)}{Z_G(J)^2},
\qquad
\nu_\eta=\mathcal L(\sigma\mid\eta).
\tag{NG2}
\]

The conditional law nu_eta is the product of the two free native sectors at strengths 2J. It includes every original edge with equal eta endpoints. For an even vertex set A,

\[
K_A(\eta)=\mathbb E_{\nu_\eta}\sigma_A,\qquad
0\leq K_A\leq1,\qquad
\mathbb E_{\rho_J}K_A=g_A,\qquad
K_A(-\eta)=K_A(\eta),\qquad
\eta_AK_A=K_A.
\tag{NG3}
\]

The last identity follows because an odd number of marks in either free sector makes its moment zero. Every allocation has positive mass at finite strengths. Empty sources give K_empty=1.

These are the actual-law definitions and finite identities of [NQ, NQ1–5](sources/NQ.md), with its complete [paired review](sources/NQR.md). Finite original GKS and finite native GKS are the named classical inputs. Their use below concerns finite zero-field ferromagnets at nonnegative pair strengths. No new primary-paper proof or reading of classical GKS is claimed.

The elementary character identity used next is already contained in [BG12](sources/BG.md), after conditional projection, and specializes to [NQ16](sources/NQ.md). BG13–18 and BG's explicit AD credit also supply the independent-edge/block baseline reconstructed in checkpoint 01. Those identities and the forest/Walsh baseline are not new results of this manuscript. The new stated scope is the simultaneous-parity compensation with its complete four-site closure.

## 2. A universal exact compensation identity

Let A,B be any even sets in a finite graph; they may overlap, coincide, or be empty. Set

\[
m=g_A,\qquad n=g_B,\qquad k=g_{A\triangle B},\qquad
D=k-mn\geq0,\qquad d=1+m^2+n^2+k^2.
\tag{NG4}
\]

Thus D is the covariance of the two original spin monomials. Define the actual event and conditional covariance

\[
E_{A,B}=\{\eta_A=+1,\ \eta_B=+1\},\qquad
\pi_{A,B}=\rho_J(E_{A,B})=\frac d4,\qquad
c^{++}_{A,B}=\operatorname{Cov}_{\rho_J}(K_A,K_B\mid E_{A,B}).
\tag{NG5}
\]

The event has mass at least 1/4, so this conditional covariance is always defined. If the two constraints coincide or one is automatic, NG5 still gives their actual intersection probability.

**Theorem 1 (two-source parity compensation).** On every such finite graph,

\[
\boxed{\quad
\operatorname{Cov}_{\rho_J}(K_A,K_B)
=\lambda_{A,B}D+\frac d4c^{++}_{A,B},
\qquad
\lambda_{A,B}=\frac{m^2+n^2}{1+m^2+n^2+k^2}.
\quad}
\tag{NG6}
\]

**Proof.** For any vertex set R, replica independence and conditional expectation give the credited identity

\[
\mathbb E(K_A\eta_R)
=\mathbb E(\sigma_A\sigma_R\sigma'_R)
=g_{A\triangle R}g_R.
\tag{NG7}
\]

Expanding 1_E=(1+eta_A)(1+eta_B)/4 and applying NG7 gives

\[
\mathbb E(K_A1_E)=\frac{m+nk}{2},\qquad
\mathbb E(K_B1_E)=\frac{n+mk}{2}.
\tag{NG8}
\]

For instance, the four terms in the first expansion are m, m, nk and nk. Independence similarly gives E eta_A=m^2, E eta_B=n^2, and E eta_(A triangle B)=k^2, proving the probability in NG5.

By NG3, K_AK_B is identically zero outside E. Hence

\[
\begin{aligned}
\mathbb E(K_AK_B)
&=\pi_{A,B}c^{++}_{A,B}
 +\frac{\mathbb E(K_A1_E)\mathbb E(K_B1_E)}{\pi_{A,B}},\\
\frac{(m+nk)(n+mk)}{d}-mn
&=\frac{(m^2+n^2)(k-mn)}{d}.
\end{aligned}
\tag{NG9}
\]

Subtracting mn proves NG6. No correlation or covariance is divided out. **End of proof.**

Equivalently, observing only the two parity variables (eta_A,eta_B) gives actual conditional means with covariance exactly lambda D. The average conditional covariance left after that observation is (d/4)c++. Only the ++ stratum contributes, since in every other stratum at least one full kernel is zero. This statement concerns a coarse observation of the original replicas, not a replacement overlap law.

The coefficient obeys

\[
\boxed{\quad
\max\!\left\{\frac{m^2}{1+m^2},\frac{n^2}{1+n^2}\right\}
\leq\lambda_{A,B}\leq\frac12.
\quad}
\tag{NG10}
\]

For the first lower bound, subtraction gives (n^2-m^2k^2)/[d(1+m^2)]>=0, since GKS applied to sigma_A and sigma_(A triangle B) gives n>=mk. The other bound is symmetric. For the upper bound, k>=mn gives
1+k^2-m^2-n^2 >= (1-m^2)(1-n^2)>=0. These inequalities include all zero and empty cases.

The one-source coefficient m^2/(1+m^2) is the earlier NQ18 compensation. NG10 compares coefficients; it does not claim that an unproved c++ has a sign. On a general graph the exact remaining requirement is

\[
c^{++}_{A,B}\geq-\frac{4(m^2+n^2)}{d^2}\,D.
\tag{NG11}
\]

An allocation FKG statement cannot simply be applied to arbitrary parity constraints and nonmonotone even kernels. The positive-semidefinite property of a covariance matrix supplies no entrywise sign for this remainder.

## 3. The full four-site posterior and its nonnegative increment

Now take V={1,2,3,4} and arbitrary finite J_ij>=0. Write Z_12(2J)=cosh(2J_12), and similarly for Z_34. Define

\[
a=\tanh(2J_{12}),\quad b=\tanh(2J_{34}),\quad
\mathbf v_0=(a,b,ab),\quad
\mathbf v_1=(g^{(2)}_{12},g^{(2)}_{34},g^{(2)}_{1234}),
\tag{NG12}
\]

where g_S^(2) is the original free G-moment evaluated at strengths 2J. The vector of native kernels is (K_12,K_34,K_1234).

Let E_0={eta_12=eta_34=+1}. This event consists of exactly four allocations. Global reversal pairs them into two orbits:

| Allocation orbit | Conditional native model | Native kernel vector |
|---|---|---|
| All four eta signs agree | Full G at strengths 2J | v_1 |
| The pair 12 has one color and the pair 34 the opposite color | Two free dimers at strengths 2J_12 and 2J_34 | v_0 |

This is the whole posterior, including zero-strength edges. By NG2 its two orbit masses are

\[
w_1=\frac{Z_G(2J)}{8Z_G(J)^2},\qquad
w_0=\frac{Z_{12}(2J)Z_{34}(2J)}{8Z_G(J)^2}.
\tag{NG13}
\]

Each orbit has two allocations, producing the factor 1/8 from 2 times 2^(-4). Thus

\[
q=\rho_J(\text{all four equal}\mid E_0)
=\frac{Z_G(2J)}{Z_G(2J)+Z_{12}(2J)Z_{34}(2J)}
\in(0,1).
\tag{NG14}
\]

No equality of these weights is assumed. They are the exact original-replica weights, while all three vector entries use the doubled native strengths.

Starting from the two dimers, add the four cross edges 13,14,23,24 at their nonnegative native strengths. GKS raises each of the three even moments. Therefore

\[
\boldsymbol\Delta=\mathbf v_1-\mathbf v_0\geq0
\quad\hbox{coordinatewise},\qquad
\operatorname{Cov}\bigl((K_{12},K_{34},K_{1234})\mid E_0\bigr)
=q(1-q)\boldsymbol\Delta\boldsymbol\Delta^{\mathsf T}.
\tag{NG15}
\]

The matrix in NG15 is a nonnegative rank-one Gram matrix, or zero. In particular it is completely positive. Its entrywise sign is proved by the common nonnegative vector increment, separately from its positive-semidefinite property. No assertion about association of a larger kernel vector is made.

For A=12,B=34, E_(A,B) is E_0. For A=12,B=1234 it is also E_0, since eta_1234=eta_12 eta_34. Put d_0=1+g_12^2+g_34^2+g_1234^2. Theorem 1 now gives the complete formulas

\[
\begin{aligned}
\operatorname{Cov}(K_{12},K_{34})
&=\frac{g_{12}^2+g_{34}^2}{d_0}
       (g_{1234}-g_{12}g_{34})
  +\frac{d_0}{4}q(1-q)\Delta_{12}\Delta_{34},\\
\operatorname{Cov}(K_{12},K_{1234})
&=\frac{g_{12}^2+g_{1234}^2}{d_0}
       (g_{34}-g_{12}g_{1234})
  +\frac{d_0}{4}q(1-q)\Delta_{12}\Delta_{1234}.
\end{aligned}
\tag{NG16}
\]

Every summand is nonnegative. Arbitrary overlapping cycles and all six arbitrary strengths in G are included. Relabeling vertices gives every disjoint-pair case and every pair-versus-four-point case.

## 4. Every pair-even case and the exact strictness criterion

**Theorem 2 (complete four-site covariance).** Let |V|<=4, T be a pair of distinct vertices, and S any even vertex set. Set m=g_T, n=g_S, k=g_(T triangle S), D=k-mn and lambda=(m^2+n^2)/(1+m^2+n^2+k^2). Then

\[
\boxed{\qquad
\lambda D\leq
\operatorname{Cov}_{\rho_J}(K_T,K_S)
\leq\frac12D.
\qquad}
\tag{NG17}
\]

Moreover,

\[
\operatorname{Cov}_{\rho_J}(K_T,K_S)>0
\quad\Longleftrightarrow\quad
g_Tg_S\bigl(g_{T\triangle S}-g_Tg_S\bigr)>0.
\tag{NG18}
\]

**Proof, with complete source classification.**

| S relative to T | Conditional term in Theorem 1 | Result |
|---|---|---|
| S empty | K_S=1, D=0 and c++=0 | Both bounds are zero. |
| S=T | c++ is the conditional variance of K_T on eta_T=+1 | It is nonnegative; lambda=m^2/(1+m^2), agreeing with NQ's own-parity identity. |
| S is another pair sharing one endpoint with T | E forces all three involved vertices to have the same color | Pin their common color by global reversal. If a fourth vertex exists, the only two possibilities remove or add that vertex to the common native sector. GKS raises both pair moments. With three vertices the kernels are constant on E. Thus c++>=0. This sign is already covered by the general common-root NQ theorem. |
| S is a disjoint pair | E is E_0 after relabeling | NG15–16 give c++>=0. |
| S consists of all four vertices | E is E_0 after relabeling | NG15–16 give c++>=0. |

There are no other even sources on at most four vertices. An isolated unused fourth vertex may be adjoined when convenient without changing any observable or normalization. Theorem 1 proves the lower bound in every row. The upper bound is precisely the independently established NQ12 half-ceiling, which applies to all even sources on all finite graphs.

If m,n,D are all positive, lambda>0 and NG17 gives strict positivity. If m=0 or n=0, the corresponding nonnegative kernel has zero mean and therefore vanishes at every allocation, since rho has full support. If D=0, the upper and lower bounds both vanish. These alternatives prove both directions of NG18. They include disconnected graphs, zero strengths, zero source moments, empty S and the repeated-pair case. No limit to infinite strength or zero-probability conditioning is used. **End of proof.**

As a finite consequence, all entries of the covariance matrix of even native kernels on four vertices are nonnegative: the remaining even-even case is the variance of K_1234, and constants contribute zero. This is an entrywise statement and does not establish association for arbitrary increasing functions or positivity of arbitrary higher products.

## 5. The actual whole covariance at HC's strict support-decrement point

[HC15–27](sources/HC.md), fully read with its [paired report](sources/HCR.md), concern a K4 whose native parameters are

\[
\tanh(2J_{12})=\tanh(2J_{34})=\frac12,\qquad
\tanh(2J_{13})=\tanh(2J_{14})=\tanh(2J_{23})=\tanh(2J_{24})
=\frac1{\sqrt2}.
\tag{NG19}
\]

HC correctly finds that a common support-coloring test falls from 61/80 to 58/80 when the positive-probability ordinary current support 12 is enlarged to 12,34. That is a conditional support comparison. Theorem 2 applies to its actual original free Ising law.

Here is a direct whole-law evaluation, retaining the original/native distinction. Write A=J_12=J_34, C=J_13=J_14=J_23=J_24, and L=5+sqrt(3). In the original spin coordinates r=sigma_1 sigma_2, s=sigma_3 sigma_4 and t=sigma_1 sigma_3, the energy is Ar+As+Ct(1+r)(1+s). Averaging t gives cosh(4C) for r=s=+1 and one otherwise. Thus

\[
Z_G(J)=\frac14\bigl(e^{2A}\cosh(4C)+2+e^{-2A}\bigr)
=\frac{L}{2\sqrt3},\qquad
g_{12}=g_{34}=\frac4L,\qquad
g_{1234}=\frac{5-\sqrt3}{L}.
\tag{NG20}
\]

We used e^(2A)=sqrt(3) and cosh(4C)=3, which follow from NG19. Applying the same formula at 2J gives Z_G(2J)=40/3, while Z_12(2J)Z_34(2J)=4/3. HC's native pair moments are g_12^(2)=g_34^(2)=19/20. Consequently

\[
q=\frac{10}{11},\quad
w_1=\frac{20}{L^2},\quad w_0=\frac{2}{L^2},\quad
D_{12,34}=\frac6{L^2},
\tag{NG21}
\]

and only these two orbits contribute to K_12 K_34. Therefore

\[
\begin{aligned}
\operatorname{Cov}_{\rho_J}(K_{12},K_{34})
&=\frac{20}{L^2}\left(\frac{19}{20}\right)^2
  +\frac{2}{L^2}\left(\frac12\right)^2-\frac{16}{L^2}\\
&=\boxed{\ \frac{51}{20(5+\sqrt3)^2}
          =\frac{17}{40}\operatorname{Cov}_{\mu_J}(\sigma_{12},\sigma_{34})
          >0.\ }
\end{aligned}
\tag{NG22}
\]

This exact positive value coexists with HC's negative support decrement. The current coupling and the support obstruction remain intact. No comparison of whole current laws, increasing-support theorem or new HJK primary reading is inferred.

## 6. A separate retained-terminal extension using the complete TI theorem

**Proposition 3.** Let a finite original ferromagnet have V=W disjoint union I, with |W|<=4. Suppose I is a union of disjoint decoration interiors I_alpha with no positive edge between different interiors, and every interior has at most three distinct neighbors in W. All marked sources below lie in W. Then NG17–18 hold for the **full original** native pair-even covariance on G, with m,n,k calculated under that same full original law.

**Proof.** The fully read [TI1–23](sources/TI.md), with its complete [paired review](sources/TIR.md), integrates each original decoration exactly. Its free zero-field boundary factor on at most three vertices has a finite nonnegative pair representation. Thus the actual retained spin marginal is a finite free zero-field ferromagnet bar_G on W, including any effective retained edges and their added strengths. The two retained replicas are independent copies of that actual marginal.

TI's full retained-vector theorem gives

\[
C_G^{\rm native}=C_{\bar G}^{\rm native}+R,\qquad R\ {\rm completely\ positive}.
\tag{NG23}
\]

In particular, every entry of R is nonnegative. The retained original moments m,n,k are identical before and after elimination. Theorem 2 therefore proves the lower bound lambda D for the full covariance. The original NQ half-ceiling proves the upper bound on the full graph. The zero-mean and zero-D arguments used in Theorem 2 give the same strictness equivalence. **End of proof.**

The hypothesis concerns the actual original marginal, with fixed retained marks and all ordinary edges between retained vertices included. Native kernels in the reduced model are recomputed from its original effective strengths, doubled once. The proposition does not replace that operation by eliminating an already doubled model. TI supplies the exact conditional expectation and covariance increment, with the actual nested marginals and source restrictions already verified in its complete proof.

In particular, any finite subdivision of K4 with internally disjoint edge paths and no extra edges between different interiors has this retained four-terminal conclusion. Each path interior has two retained terminals; its original effective strength is atanh(product of tanh(J_e) along the path), obtained by the finite path endpoint moment. This supplies a nonperturbative class with arbitrarily many interior vertices.

A concrete nearest-neighbor example uses the eight vertices of {0,1}^3 and all its twelve cube edges except 000–100 and 010–011. Give its ten present edges any common finite J>0. The retained vertices and the complete six paths are:

| Retained pair | Internal path vertices | Original effective strength |
|---|---|---|
| a=110, b=111 | None | J |
| b=111, c=101 | None | J |
| c=101, d=001 | None | J |
| a=110, c=101 | 100 | atanh(tanh(J)^2) |
| b=111, d=001 | 011 | atanh(tanh(J)^2) |
| a=110, d=001 | 010, 000 | atanh(tanh(J)^3) |

Every listed consecutive pair is a nearest-neighbor edge. The two omitted edges are exactly the cube edges that would connect different path interiors. Eliminating these three interiors gives a K4 with all six effective strengths positive. Removing a,b leaves c,d joined by their direct present edge, so the disjoint-pair separator hypothesis fails.

For completeness, positive original covariance of opposite pair monomials on this effective K4 can be checked directly. Let its cross strengths be x_13,x_14,x_23,x_24>0, and set U=x_13+x_14+x_23+x_24, V=x_13-x_14+x_23-x_24, W=x_13+x_14-x_23-x_24, X=x_13-x_14-x_23+x_24. In the original pair-product table, the relevant determinant is

\[
\cosh U\cosh X-\cosh V\cosh W
=\sinh(2x_{13})\sinh(2x_{24})
 +\sinh(2x_{14})\sinh(2x_{23})>0.
\tag{NG24}
\]

Indeed the table has weights exp(J_12 r+J_34 s) times the four displayed coshes, and its r,s covariance equals four times this determinant divided by the squared sum of the weights. The positive internal strengths also give positive pair means by GKS. Proposition 3 therefore gives strictly positive full native covariance between K_ab and K_cd for every finite J>0 in this specified ten-edge nearest-neighbor graph. No weak added-edge budget is used.

## 7. Boundaries, proof ancestry and review status

Theorem 1 is valid for the actual original free law on every finite graph, but leaves NG11 unpaid there. Theorem 2 closes that remainder on at most four vertices, and Proposition 3 uses only TI's explicitly stated retained-terminal hypothesis. An arbitrary larger four-terminal decoration does not satisfy that hypothesis by being assigned a four-vertex boundary. Its conditional covariance increment can be negative, as TI's actual four-leaf star proves. The star has zero full covariance for its two disjoint leaf pairs; it is not a counterexample to the general full-law conjecture.

This manuscript establishes native pair-versus-even covariance. It does not establish BG's stronger complete coefficient property for all two-replica even-character tests, arbitrary-exterior baseline comparison, association of every native kernel, or nonnegative products under every nonlinear increasing test. NG15 is a conditional three-coordinate Gram formula, and NG23 is the separately proved TI increment; neither is promoted to an unrestricted global association theorem.

The finite nearest-neighbor example has ten specified present edges and two absent edges. No statement is made for the full uniform cubic lattice, for an arbitrary full box at its critical strength, or for adding an unrestricted exterior to that example. The coefficients lambda and the strict covariances need not stay positive uniformly when separations or graph sizes grow. No infinite-volume, countable-window, macroscopic-mass, exponent, pure-power, full-mesh, OS or SCT passage is performed.

The complete source ledger records eight retained source bodies, exact hashes, actual personal reading ranges, prior roles, two fresh B32 GitHub responses for HC/HCR and two fresh B33 responses verifying the previously fully read TI/TIR bodies, together with the deeper primary-reading boundary. BG/NQ elementary identities and the forest baseline are credited, while HC's support obstruction and TI's full native refinement are retained at their proved scopes. No review label substitutes for a mathematical step.

Checkpoint 01 is preserved as the initial reconstructed baseline; checkpoint 02 records the nonperturbative four-site advance and its deduplication. Root supplied research direction, requested the nonperturbative focus and received the development checkpoints. Those are author-side activities, not an independent vote. A fresh nonauthor must review this entire final frozen manuscript, its actual source scope and all endpoint cases before an independent verdict is recorded.

All proofs and the displayed exact fractions were obtained by hand. Python was used only as uv run --no-project for text/file/JSON/byte metadata. No mathematical or symbolic program, numerical evaluation program, configuration enumeration program, parameter scan, simulation, CAS, Actions or received helper was executed. No AGENTS2 contents were read. Writes are confined to native-global-compensation-investigation/. All earlier author/review packets, other units, repository and Forum objects remain read-only. The original full non-Gaussian three-dimensional Ising CFT target remains **OPEN**.
