# Native moment vectors under exact two-terminal refinement

**Unit Ising 3.3.6. Author manuscript NV v1, 2026-10-12 UTC.** Developers: **/root/native_covariance_development and /root**, with the bounded author-side checking contribution recorded in Section 10. This manuscript is separate from every frozen TT, TG, HC, NQ and B32 intake object. It requires a fresh complete nonauthor review. The original critical three-dimensional non-Gaussian conformal-limit target remains **OPEN**.

## Outcome and precise scope

Revealing the interior overlaps of a finite two-terminal attachment increases the covariance of any two even native moments whose marks stay in the retained graph. The two models have exactly the same original spin marginal there. Their native covariance-matrix difference is an explicit finite sum of Gram matrices formed from entrywise nonnegative vectors. The same comparison holds for every product of a finite list of these kernels.

The positive semidefinite part alone is the usual conditional-expectation identity. The additional result is the nonnegative common affine direction on each retained-overlap fiber, including the proof that unequal terminal colors leave every local native moment unchanged. This supplies entrywise covariance monotonicity, a completely positive matrix remainder, a normalized positive formula and a higher-product comparison.

Exact repeated compression then transfers a separately proved retained-graph baseline to graphs with arbitrary finite two-terminal interiors. Combining the accepted complete cycle theorem CM with BG's articulation closure gives nonnegative covariance between every retained pair kernel and every even retained-set kernel when the fully compressed graph is a cactus. The full graph may have arbitrarily many overlapping cycles. Section 9 gives a strictly positive disjoint-pair family in which neither pair is a separator for the other.

The comparison does not assume or prove a general even-set versus even-set baseline. It gives no theorem for all pairs in decoration interiors, no general association statement, no all-pair theorem on every generalized theta, and no macroscopic retained mass or critical floor.

## 1. Original finite laws and all even native moments

Let G_i=(V_i,E_i), i=1,2, be finite graphs with exactly two common vertices

\[
V_1\cap V_2=T=\{u,v\},\qquad u\ne v.
\]

Their assigned edge sets are disjoint and their union G has no other edges. Every original strength J_e is finite and nonnegative. Parallel interactions may be aggregated. An edge directly joining u,v is assigned once to one piece. Extra components, zero couplings and isolated vertices are allowed. All Ising laws in this manuscript are free and zero field:

\[
\mu_H(\sigma)=Z_H^{-1}
 \exp\!\left(\sum_{xy\in E(H)}J_{xy}\sigma_x\sigma_y\right),
\qquad
Z_H=\sum_{\sigma\in\{-1,1\}^{V(H)}}
 \exp\!\left(\sum_{xy}J_{xy}\sigma_x\sigma_y\right).
\tag{NV1}
\]

The partition function convention is the unnormalized spin sum in NV1. For S a vertex set, put sigma_S=product of sigma_x over S, with sigma_empty=1. Repeated labels are first reduced modulo two. A repeated pair aa denotes the constant spin product one.

Under two independent original replicas on H, let eta_x=sigma_x sigma'_x. For every even set S define

\[
K_S^H(\eta)=E_{\mu_H^{\otimes2}}[\sigma_S\mid\eta].
\tag{NV2}
\]

The map sigma to (sigma,eta sigma) is bijective at a fixed eta. Its conditional exponent is sum_xy J_xy sigma_x sigma_y(1+eta_x eta_y). Thus K_S^H is the ordinary even spin moment in the finite free zero-field graph retaining only equal-overlap edges, at strengths 2J. Equivalently it is the product of the corresponding moments in the two induced color sectors. A sector with an odd number of marks has zero moment. Finite GKS gives 0<=K_S^H<=1, and K_empty^H=1. For a distinct pair it is the usual symmetrized native two-point kernel; K_aa=1.

These kernels are determined by each model's own original couplings and their doubling. Integrating an exterior in the original law and then doubling its effective coupling is not the same operation as keeping the original retained native functional fixed.

## 2. Exact original compression and a common probability space

Write

\[
h_i=E_{\mu_{G_i}}\sigma_u\sigma_v,\qquad
Q_i=1+h_i^2,\qquad d=1+h_1h_2.
\]

Original finite GKS gives h_i>=0. Every finite-strength spin configuration has positive probability, so both terminal products have positive probability and h_i<1. Global spin flip gives the fixed-terminal partition factors

\[
Z_i(s_u,s_v)=\frac{Z_i}{4}(1+h_i s_us_v),
\qquad
Z_G=\frac{Z_1Z_2}{4}d,
\qquad
h:=E_{\mu_G}\sigma_u\sigma_v=\frac{h_1+h_2}{d}.
\tag{NV3}
\]

Consequently the exact original marginal on V_1 is the free Ising law of bar G_1, obtained from G_1 by adding original terminal strength

\[
L=\operatorname{arctanh}h_2,\qquad
m=\tanh(2L)=\frac{2h_2}{1+h_2^2}.
\tag{NV4}
\]

If an original terminal edge already lies in G_1, its strength is increased by L. All couplings remain finite and nonnegative. The factor h_2 is the original multiplier parameter; m is the doubled compressed native parameter.

Use the actual full pair law on G as the common probability space and set xi=eta restricted to V_1. For every even S subset V_1 write

\[
K_S=K_S^G(\eta),\qquad
\overline K_S=K_S^{\overline G_1}(\xi)
            =E_G[\sigma_S\mid\xi]
            =E_G[K_S\mid\xi].
\tag{NV5}
\]

The equality with the compressed kernel follows because each original marginal on V_1 is exactly mu_barG1 and the two replicas remain independent after restriction. In particular

\[
E_G K_S=E_G\overline K_S=g_G(S)=g_{\overline G_1}(S).
\]

All compressed means and products of compressed kernels can be computed under the full G law or under the compressed pair law with identical results. No new overlap prior or approximate predictor is introduced.

Finally let

\[
\kappa_S(\xi)=E_{\mu_{G_1}^{\otimes2}}[\sigma_S\mid\eta^1=\xi],
\qquad k=\kappa_T.
\tag{NV6}
\]

These isolated local native moments are computed in G_1 before the effective edge is added. They are not the functions bar K_S.

## 3. The conditional vector depends on one nonnegative affine coordinate

### 3.1 Unequal terminal colors

Suppose xi_u differs from xi_v. Fix an arbitrary full exterior overlap pattern compatible with xi. In each native color sector, the exterior meets the retained native graph at at most one terminal. With that terminal spin fixed, the attached exterior partition sum is independent of its sign: simultaneous spin flip of the exterior component and its fixed terminal gives a bijection of the two sums with unchanged energy. Exterior components not meeting that terminal are free detached factors.

Summing each such component therefore leaves precisely the isolated local native law on V_1. This proves, for every local even S and every compatible full overlap,

\[
K_S=\kappa_S(\xi)=\overline K_S
\quad\hbox{on }\{\xi_u\ne\xi_v\}.
\tag{NV7}
\]

The compressed effective edge also disappears in this overlap sector. This proof concerns the entire local law, so it covers every local even product, its parity-zero cases and simultaneous lists of products. The earlier terminal-row proof could disregard this sector because K_T vanished; that observation alone would not establish NV7 for the vector.

### 3.2 Equal terminal colors

Suppose xi_u=xi_v. Let z=k_2(eta^2) be the isolated native terminal correlation of G_2 in its full overlap pattern. The exterior native fixed-terminal sum is a constant times 1+z sigma_u sigma_v. Its other color sector contributes only a free factor. Thus

\[
K_T=\frac{k+z}{1+kz},\qquad
K_S=\frac{\kappa_S+z\kappa_{S\triangle T}}{1+kz}.
\tag{NV8}
\]

The local native graph has finite strengths and full spin support, so 0<=k<1. Define

\[
c_S=\frac{\kappa_S-k\kappa_{S\triangle T}}{1-k^2},
\qquad
b_S=\frac{\kappa_{S\triangle T}-k\kappa_S}{1-k^2}.
\tag{NV9}
\]

Direct substitution in NV8 gives K_S=c_S+b_S K_T. Both numerators in NV9 have actual native GKS signs:

\[
\begin{aligned}
(1-k^2)b_S
 &=\operatorname{Cov}_{\kappa_\xi}(\sigma_T,\sigma_S)\ge0,\\
(1-k^2)c_S
 &=\operatorname{Cov}_{\kappa_\xi}
              (\sigma_T,\sigma_{S\triangle T})\ge0.
\end{aligned}
\tag{NV10}
\]

Here kappa_xi denotes the isolated local conditional native spin law, not a covariance of overlap functions. Symmetric differences handle source-terminal collisions exactly. The law may be disconnected; GKS still applies. No quantity which may vanish is divided out.

The conditional mean of sigma_S in that law given sigma_T=+1 is c_S+b_S. It has absolute value at most one, while NV10 makes it nonnegative. Therefore 0<=c_S,b_S and c_S+b_S<=1. The empty set has c_empty=1,b_empty=0; T has c_T=0,b_T=1.

Taking the actual conditional expectation in NV5 gives

\[
K_S=c_S+b_SK_T,\qquad
\overline K_S=c_S+b_S\overline K_T
 =\frac{\kappa_S+m\kappa_{S\triangle T}}{1+km},
\qquad
\overline K_T=\frac{k+m}{1+km}.
\tag{NV11}
\]

The intercept and slope are both nonnegative on the contributing sector. In TT's general two-replica test sigma_A sigma'_B they carry the additional common sign eta_B; that signed object is absent from NV11.

## 4. Exact covariance matrix: nonnegative entries and a finite positive Gram sum

Choose any finite list S_1,...,S_n of even subsets of V_1, allowing repetition and the empty set. Let K and bar K be their native vectors. The means match by NV5, and the conditional-expectation residual is orthogonal to every xi-measurable function. Thus

\[
\begin{aligned}
\mathcal R
&:=\operatorname{Cov}_G(K)
    -\operatorname{Cov}_{\overline G_1}(\overline K)\\
&=E_G[(K-\overline K)(K-\overline K)^{\mathsf T}]\\
&=\boxed{\ 
 E_G\!\left[
 {\bf1}_{\{\xi_u=\xi_v\}}
 \operatorname{Var}_G(K_T\mid\xi)\,
 b(\xi)b(\xi)^{\mathsf T}
 \right].\ }
\end{aligned}
\tag{NV12}
\]

The second equality is the general conditional-expectation identity. The last equality uses NV7 and NV11. In particular it contains no omitted covariance-of-means term: that term is exactly the compressed model's covariance on the first line.

For each retained overlap xi of equal terminal color, set

\[
v(\xi)=
\sqrt{P_G(\xi)\operatorname{Var}_G(K_T\mid\xi)}\,b(\xi);
\]

set v(xi)=0 on unequal colors. There are finitely many such xi and every vector is entrywise nonnegative. Hence

\[
\mathcal R=\sum_\xi v(\xi)v(\xi)^{\mathsf T}.
\tag{NV13}
\]

This is complete positivity in the finite-matrix sense of an explicit Gram decomposition by nonnegative vectors. It implies that every entry of R is nonnegative and that R is positive semidefinite. The conditional covariance has rank at most one; the averaged matrix need not have rank one.

The PSD statement alone would be automatic for any vector of conditional expectations. Its complete-positive structure and entrywise signs are stronger facts supplied by the two-terminal native GKS geometry. They do not assert a sign for the compressed covariance itself.

For example, since every b_S lies in [0,1],

\[
0\le \mathcal R_{S,R}
 \le\sqrt{\mathcal R_{S,S}\mathcal R_{R,R}}
 \le \mathcal R_{T,T}.
\tag{NV14}
\]

The middle inequality is the ordinary Cauchy–Schwarz inequality in the finite Gram representation. The final bound follows from b_S,b_R<=1 in NV12. It bounds an information remainder in the stated finite models; it is not a scale-uniform critical estimate.

## 5. The exact original normalizer and finite strictness

The matrix formula can be written entirely with the two isolated original pinned laws. In G_i let

\[
\lambda_i=\operatorname{Law}_{\mu_{G_i}^{\otimes2}}
      (\eta^i\mid\eta_u=\eta_v=+1),\qquad
m_i=E_{\lambda_i}k_i=\frac{2h_i}{Q_i}.
\tag{NV15}
\]

Indeed E k_i=h_i, P(eta_u=eta_v)=Q_i/2, the unequal-color kernel is zero, and global reversal of the second replica makes the two equal-color contributions identical. In this notation m_2=m.

For a fixed overlap the unnormalized weight is its complete native spin partition sum. Multiplying the two pieces' native fixed-terminal factors and summing the four terminal spin assignments gives the additional factor (1+kz)/4. After normalization on positive equal terminal overlaps,

\[
d\lambda_G=\frac{1+kz}{1+m_1m}\,d\lambda_1d\lambda_2,
\qquad
dP_G(\eta^2\mid\xi)=
 \frac{1+kz}{1+km}\,d\lambda_2 .
\tag{NV16}
\]

All detached component factors remain inside their respective native partitions. The product lambda_1 lambda_2 by itself is not the full conditional law. The negative equal-color sector is the globally reversed pushforward and contributes identically, because every local native moment and slope is invariant under reversing all overlap signs.

With f(k,z)=(k+z)/(1+kz), direct subtraction gives

\[
f(k,z)-f(k,m)=
 \frac{(1-k^2)(z-m)}{(1+kz)(1+km)}.
\]

Squaring and integrating against the actual second density in NV16 gives

\[
I(k):=E_{\lambda_2}\frac{(z-m)^2}{1+kz},
\qquad
V(k):=\operatorname{Var}_G(K_T\mid\xi)
 =\frac{(1-k^2)^2}{(1+km)^3}I(k).
\tag{NV17}
\]

This is a variance under the full posterior law. It is not the isolated lambda_2 variance.

Let delta_S=kappa_{S triangle T}-k kappa_S. Since h=(h_1+h_2)/d,

\[
\frac{P_G(\eta_u=\eta_v)}{1+m_1m}
=\frac{(1+h^2)/2}{1+m_1m}
=\frac{Q_1Q_2}{2d^2}.
\tag{NV18}
\]

The retained-overlap marginal on a fixed equal-color sector has density (1+km)/(1+m_1m_2) relative to lambda_1. Insert this density, b_S b_R=delta_S delta_R/(1-k^2)^2 and NV17 into NV12. Both factors 1-k^2 cancel. The exact result is

\[
\boxed{\ 
\mathcal R_{S,R}
=\frac{Q_1Q_2}{2d^2}
 E_{\lambda_1}\!\left[
 \frac{\delta_S\delta_R}{(1+km)^2}
 E_{\lambda_2}\frac{(z-m)^2}{1+kz}
 \right]\ge0.
}
\tag{NV19}
\]

For S=T, delta_T=1-k^2, so this reduces exactly to the previously paid TT empty-second-test terminal row, also stated in TG. That row is not claimed again as a new theorem.

Let v_2=Var_lambda2(z). Since 0<=z<1 and 0<=k<1,

\[
\frac{v_2}{1+k}\le I(k)\le v_2.
\tag{NV20}
\]

Substitution in NV19 gives an explicit lower and upper bound with the same nonnegative delta product and original normalizer. For a list of sets these replacements bound the matrix in the stronger sense that each of the two differences is again a sum of nonnegative Gram matrices: the only replaced scalar is I(k).

At finite strengths the prefactor in NV17 is strictly positive and every retained-overlap pattern has positive lambda_1 mass. It follows that

\[
\mathcal R_{S,R}>0
\quad\Longleftrightarrow\quad
v_2>0\ \hbox{and some }\xi\hbox{ with }\xi_u=\xi_v=+1
\hbox{ has }\delta_S(\xi)\delta_R(\xi)>0.
\tag{NV21}
\]

This is an exact finite criterion, not a uniform lower bound. If the exterior native terminal kernel is constant under lambda_2, every remainder is zero. A single exterior edge has this property. If h_2=0, then m=0 and the nonnegative z has zero lambda_2 mean, hence z=0 almost surely; this includes disconnected terminal exteriors. Extra detached components cause no exception.

## 6. Every product of a finite list of local native moments

Fix a list S_1,...,S_n of even local sets. On an equal-color fiber define

\[
P_\xi(t)=\prod_{\ell=1}^n(c_{S_\ell}+b_{S_\ell}t)
       =\sum_{r=0}^n a_r(\xi)t^r,\qquad
a_r(\xi)=
\sum_{\substack{I\subseteq\{1,\ldots,n\}\\|I|=r}}
 \prod_{\ell\in I}b_{S_\ell}
 \prod_{\ell\notin I}c_{S_\ell}\ge0.
\tag{NV22}
\]

The list positions are distinct even when some sets repeat. Empty products have value one. The powers t^r are convex on [0,1] for r>=2; the constant and linear powers have zero conditional Jensen gap. NV7 handles unequal colors exactly. Therefore

\[
\begin{aligned}
&E_G\!\left[\prod_{\ell=1}^n K_{S_\ell}\mid\xi\right]
 -\prod_{\ell=1}^n\overline K_{S_\ell}\\
&\qquad=
 {\bf1}_{\{\xi_u=\xi_v\}}
 \sum_{r=2}^n a_r(\xi)
 \left\{
 E_G[K_T^r\mid\xi]-(\overline K_T)^r
 \right\}\ge0.
\end{aligned}
\tag{NV23}
\]

After averaging, the first product moment in the full graph dominates the corresponding compressed-model product moment. The original means agree, so n=2 also recovers the entrywise covariance comparison. By linearity the conclusion holds for every finite polynomial with nonnegative coefficients in the local native vector, including powers of repeated coordinates. The cases n=0,1 are equalities.

This does not prove association. Although all local coordinates on an equal-color fiber are increasing affine functions of one scalar, the conditional expectation of an arbitrary increasing function of the vector need not be that function evaluated at the compressed vector. A product/Jensen comparison and unconditional association have different required statements.

## 7. Exact iteration over separate two-terminal attachments

Let W be a fixed finite retained vertex set. Give W an original zero-field graph G_0. Attach finitely many graphs D_1,...,D_M with the following precise structure:

- Each D_j meets W in exactly two distinct vertices T_j={u_j,v_j}.
- Every other vertex of D_j lies outside W. Those interior vertex sets are pairwise disjoint.
- Edges are assigned disjointly to G_0 and the D_j, with no additional edges between interiors or to W. A direct terminal edge belongs to one assigned piece.
- Every strength is finite and nonnegative. Different attachments may share terminals or the same terminal pair. Their internal graphs may be disconnected or contain arbitrarily many overlapping cycles.

The attachments are structurally separate; they are not claimed to have independent overlap laws under the full glued measure. Conditional on retained physical spins, their partition sums factor. Define

\[
q_j=E_{\mu_{D_j}}\sigma_{u_j}\sigma_{v_j},
\qquad L_j=\operatorname{arctanh}q_j.
\]

After summing all interiors, the exact original marginal on W is the free zero-field model bar G with strengths

\[
\overline J_{xy}
=J^0_{xy}+\sum_{\{j:T_j=\{x,y\}\}}L_j.
\tag{NV24}
\]

Couplings on a common physical pair add. Each q_j is less than one by finite full support, so every added strength is finite. If an attachment has no interior and consists of one edge, its compression changes no overlap sigma-algebra and gives zero remainder.

There is one direct-edge convention to settle before iteration. A previously added effective terminal edge might have the same endpoints as an original direct edge of a later attachment. To retain the literal disjoint-physical-edge hypothesis at every step, first transfer every attachment's direct terminal strength a_j into G_0, and let D_j^- be that attachment with its direct terminal edge deleted. This is only a reassignment of the same original interaction, so the full Hamiltonian does not change. Exact reweighting by that direct edge gives

\[
h_{D_j}=
\frac{\tanh a_j+h_{D_j^-}}{1+\tanh a_j\,h_{D_j^-}},
\qquad
\operatorname{arctanh}h_{D_j}
=a_j+\operatorname{arctanh}h_{D_j^-}.
\]

Thus the final compressed strength NV24 is unchanged. In the iteration below use these reassigned retained and attachment pieces. Every remaining attachment has no direct terminal edge, whereas original and previously effective terminal strengths lie in the retained piece and are aggregated there. An attachment consisting only of its transferred edge becomes an empty-edge two-terminal piece and has zero remainder. This removes any double-assignment issue without enlarging TT's stated graph convention.

To justify iteration, compress the attachments in a fixed order. Let H_j be the actual graph after j compressions, with all already added effective edges retained and all other original attachment edges intact. For the next compression, the retained piece is H_j with the next attachment's interior and assigned edges removed. Every effective edge from a previous step belongs to this retained piece. Thus its intersection with the next attachment is exactly T_{j+1}, and Sections 1–6 apply in the **actual free original H_j law**.

The original H_j law is also the full original H_0 marginal on its remaining vertices, by successive exact summation. On the original full pair probability space, for every even S subset W,

\[
K_S^{H_j}
=E_{H_0}[\sigma_S\mid\mathcal F_j],
\qquad
\mathcal F_j=\sigma(\eta_x:x\in V(H_j)),
\qquad
\mathcal F_{j+1}\subseteq\mathcal F_j.
\tag{NV25}
\]

There is no arbitrary intermediate tilt whose required native coefficients have been assumed. Every intermediate model and its doubled couplings are explicitly identified by its original marginal.

For any finite list of even subsets of W, telescope NV12:

\[
\begin{aligned}
\operatorname{Cov}_{H_0}(K)
-\operatorname{Cov}_{\overline G}(\overline K)
&=\sum_{j=0}^{M-1}\mathcal R^{(j)},\\
\mathcal R^{(j)}
&=E_{H_j}\!\left[
 {\bf1}_{\{\eta_{u_{j+1}}=\eta_{v_{j+1}}\}}
 V_j\,b_j b_j^{\mathsf T}
 \right].
\end{aligned}
\tag{NV26}
\]

Each term uses that step's isolated retained-piece slopes and actual posterior variance. Every term is completely positive. The total matrix and its original/compressed covariance interpretation are independent of the chosen order, although individual summands may depend on it. Applying NV23 at each step likewise telescopes all finite-list product comparisons.

The marks must stay in W at every step. A claim about kernels using deleted interior marks would require a different retained set and a new valid decomposition.

## 8. A retained-cactus covariance theorem

Recall the accepted coefficient property of a finite original graph B:

\[
\operatorname{Cov}_{\mu_B^{\otimes2}}
 \bigl(K_{ab}^B,\sigma_A\sigma'_C\bigr)\ge0
\quad\hbox{for every pair }a,b
\hbox{ and even }A,C\subseteq V(B).
\tag{NV27}
\]

This is BG's native pair-kernel coefficient property. It is not the raw edge-derivative property denoted P in a different unit's scalar-deletion work.

CM proves NV27 on every finite simple cycle with arbitrary finite nonnegative original strengths and their prescribed doubling. A single edge has
K_ab=tanh(2J_ab)(1+eta_a eta_b)/2; original GKS and replica independence pay its NV27, while a singleton is constant. BG-B proves abstract closure under one-vertex block gluing. Its proof uses exact independent original relative-spin block coordinates, multiplication of even block characters, pointwise native pair factorization along the incidence path, and nonnegative numerical expectations; it does not multiply an inequality by a signed character. Disconnected components are handled by their actual even/odd character parity.

Therefore every finite cactus assembled from arbitrary-strength edges and simple cycles has NV27. This uses CM's complete cycle theorem as the block input to BG's abstract closure. BG's earlier uniform-square-only example does not restrict that closure; no new square theorem or infinite GS corollary is needed here.

Take C empty and A=S in NV27. Since K_ab is overlap-measurable, conditional expectation gives
E[K_ab sigma_S]=E[K_ab K_S]. Their means also agree. Thus on every such cactus,

\[
\operatorname{Cov}_{\overline G}
   (\overline K_{ab},\overline K_S)\ge0,
\qquad a,b\in W,\quad S\subseteq W,\quad |S|\ {\rm even}.
\tag{NV28}
\]

If the fully compressed graph in Section 7 is a cactus, combine NV26 and NV28 to obtain the following theorem.

**Theorem NV-Retained.** Under the finite attachment hypotheses of Section 7, suppose that after aggregating parallel strengths and omitting zero interactions the exact compressed interaction graph on W is a cactus. For every retained pair a,b and every even S subset W,

\[
\boxed{\ 
\operatorname{Cov}_{H_0}(K_{ab},K_S)
=\operatorname{Cov}_{\overline G}
    (\overline K_{ab},\overline K_S)
 +\sum_j\mathcal R^{(j)}_{ab,S}
\ge \sum_j\mathcal R^{(j)}_{ab,S}\ge0.
}
\tag{NV29}
\]

Omitting a zero interaction changes neither the original law nor its native kernels. Diagonal pairs and the empty source give constant kernels and zero covariance. A fixed compressed graph satisfying NV27 by another independently proved mechanism could replace the cactus hypothesis; this theorem does not assert such a property for an arbitrary graph.

The result concerns the full actual native kernel in H_0, including native paths through the decorations, compared with bar G's own native kernel. This differs from the older exterior-baseline theorem for a fixed retained native functional. General original marginal compression across more than two attachment vertices could create higher interactions and is outside the present proof.

## 9. A strict disjoint nonseparator family beyond cacti

Take the retained original graph G_1 to be the four-vertex path u-a-b-v, with all three strengths strictly positive and finite. Let G_2 be a complete graph on the terminals u,v and at least one additional vertex, with all its strengths strictly positive and finite. It shares only u,v with G_1. Its direct u-v edge is assigned to G_2, so the pieces have no common edge.

The compressed retained graph is the four-cycle consisting of the path and its positive effective original u-v edge. The full graph already has overlapping cycles when G_2 has one interior vertex, and its number of interior vertices can be arbitrarily large. Use the disjoint local pairs

\[
S=\{u,a\},\qquad R=\{b,v\}.
\]

Removing S from the full graph leaves b and v connected by their existing edge. Removing R leaves u and a connected by their existing edge. Neither orientation satisfies the earlier pair-separator criterion, and the two pairs have no common root. Neither tested pair is the designated attachment pair T={u,v}.

On the local all-positive overlap pattern, let
t_1=tanh(2J_ua), t_2=tanh(2J_ab), t_3=tanh(2J_bv), all in (0,1). The local native graph is a free path, so its pair moments are the corresponding edge products. Since k=t_1t_2t_3,

\[
\delta_S=t_2t_3(1-t_1^2)>0,\qquad
\delta_R=t_1t_2(1-t_3^2)>0.
\tag{NV30}
\]

This local overlap pattern has positive lambda_1 probability. The exterior lambda_2 law also has positive probability for both of the following patterns, because the original finite pair has full support. When both terminal overlaps are positive and every interior overlap is negative, the native terminal sector is just the direct u-v edge, so z=tanh(2J_uv). When every exterior overlap is positive, it is the whole G_2 at native strengths 2J.

The latter terminal correlation is strictly greater. Remove the direct terminal edge from that native graph. It still contains a positive two-edge path u-w-v. Native GKS bounds its terminal correlation r below by the positive product along that path. Restoring the direct edge yields
z=(tanh(2J_uv)+r)/(1+tanh(2J_uv)r); its difference from tanh(2J_uv) is r[1-tanh(2J_uv)^2]/[1+tanh(2J_uv)r]>0. Thus Var_lambda2(z)>0.

The strict criterion NV21 and the nonnegative compressed cactus baseline now give

\[
\operatorname{Cov}_{G}(K_{ua},K_{bv})
\ge\mathcal R_{S,R}>0.
\tag{NV31}
\]

This is an analytic finite positive-covariance family for disjoint nonseparating pairs in graphs with arbitrarily complicated finite two-terminal interiors. It neither supplies a counterexample to the unpaid general sign nor proves that sign on arbitrary graphs. No embedding of these complete-graph interiors into a nearest-neighbor cubic lattice is asserted. No lattice-critical coupling or macroscopic normalization is claimed for this family.

## 10. Sources, development roles and final boundary

The six exact source bodies are retained byte for byte in sources/, with original canonical paths, pins, Git blobs, SHA-256, byte/LF counts and actual reading modes in canonical-source-index.json and the source-reading ledger.

- **TT/TTR**, B31 commit 6e8d611d948f763d39df4cc336813ea020f6e668: the full 246-LF finite two-terminal main and full 412-LF nonauthor report were personally reread. TT supplies the exact original marginal compression, actual nonproduct overlap density, finite native affine formulas and signed terminal-row increment. Both nonnegative native intercept and slope are already present in T9. The empty-second-test terminal row is already paid.
- **CM/CMR**, B30 commit 9d1170af23bfab7dde9eedc45d29d91cbf337d49: the full 678-LF cycle main and full 277-LF nonauthor report were personally reread. CM50 supplies the complete finite pair-kernel even-even coefficient property on arbitrary inhomogeneous cycles, including zero strengths.
- **BG/BGR**, the same B31 commit: the full 365-LF articulation main and full 202-LF report were freshly fetched and personally read. BG-B supplies abstract finite articulation closure. Its source-specific square application and GS-dependent infinite native-loss corollary are not premises of this finite theorem.

TT/CM/BG were authored by peer_survey_early with root's disclosed contributions. Their complete paired reports record the separate source reviewers and previous roles. Those older votes are not votes on NV. This manuscript adopts the exact finite source conclusions after reading their full proofs and paired reports; it does not claim a fresh full primary-paper or recursive ancestor audit. Standard finite GKS is used at its displayed nonnegative-coupling, free zero-field hypotheses. Finite duplication, terminal partition summation and all new normalization formulas are proved here.

Root supplied the proposed full-vector extension, the two GKS signs, covariance and product directions, and the retained-cactus route. The present author checked the unequal-color whole-law cancellation, the normalized complete-positive matrix formula, strictness and repeated exact-marginal construction, and developed the explicit disjoint nonseparator family. The bounded vector_formation_check was asked after checkpoint 01 to inspect the unequal-color argument, iteration and the example as author-side checking. It read only all 218 LF of that checkpoint and no source body; it verified those three assigned arguments and recommended clarifying the direct-edge convention in repeated compression. The explicit reassignment and hyperbolic addition identity in Section 7 adopt that development-side clarification. Its complete delivered analysis and exact scope are preserved separately. It did not inspect the complete final NV main or supply a whole review, and contributes no independent vote.

The first checkpoint is preserved unchanged with its literal development status and source identities. The full manuscript is a separate author object. Earlier TG makes the terminal-row covariance consequence and generalized-theta designated-terminal sign explicit, with retained path remainders; it is development context, not an independent vote on NV. No TG byte or pending review was changed to incorporate this continuation.

The covariance increment between full and compressed native vectors, higher products and retained-skeleton consequence are the new statements. The vector PSD identity alone is generic; the terminal-row case is already TT. The finite graph/source restriction remains operative through every comparison. Arbitrary even-even native baseline positivity, association of the full native vector, all theta pair-pair positivity, arbitrary nonseparating graph sign, original critical native retention, a Binder floor and the full non-Gaussian conformal scaling limit remain outside the result.

All mathematics in this manuscript is hand analytic. No mathematical/numerical/symbolic program, enumeration, parameter search, simulation, CAS, checker replay, received script or Actions job was used. Python was restricted to uv run --no-project text/file/JSON/byte/hash handling. Only terminal-native-vector-development/ was written for this work; all prior freezes, sources, other units, shared files, repository and Forum remain unchanged. A complete fresh nonauthor review and actual author reception are required before any new theorem-adoption claim.
