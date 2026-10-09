# Vacuum set-connection bounds for the actual FK completion density

2026-10-09 UTC. Ising 3.3.2. Authors: root and batch85_current_core. This is a complete author manuscript prepared for a new complete nonauthor review. Fixed source checkpoint: 1b13e762a9e22e6ad3301324844fcd07a5fa73c1. The later exact ABP objects adopted below are distinguished from that checkpoint. The original critical three-dimensional non-Gaussian full conformal scaling-limit problem remains open. The canonical links the [complete nonauthor review](review-vacuum-set-connection-completion-bound.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Result and scope

ABP identifies the original FK root-set completion density by a parity event under one vacuum current on the full outer graph and a second vacuum current on the actual induced complement of the root set. This manuscript bounds that same density below by a set-disconnection probability for two independent full-domain vacuum currents. The change of the second current's domain is justified for the particular event by increasing couplings internal to its endpoint sets. No stochastic domination of current counts is used.

The finite coupling-monotonicity principle is already in Duminil-Copin--Lis--Qian (DCLQ), Lemma 3.2. We reconstruct the internal-endpoint-set special case with its full component expansion and then apply it to the exact ABP/FBR law. The application consists of the parity-failure inclusion, the one-neighborhood completion of the second current, retention of the direct-edge factor, and a fixed-window passage to the original mass-biased FK law. The monotonicity principle itself is not a new result.

The outcome is an actual lower bound for the unpaid Laplace factor. It supplies a sufficient geometric interface, not the required scale-uniform estimate for that interface. In particular, neither a positive mass of separated root sets nor a positive annular double-vacuum nonconnection probability at fixed outer ratio is proved here. The ABP obstruction first moment is not paid.

## 2. Finite current normalization and the adopted completion identity

Let H be a finite undirected loopless simple graph. Every edge e has a finite coupling j_e>=0, and all spin laws have zero field and free boundary conditions. For an induced vertex set B, put
\[
 w_{j,B}(n)=\prod_{e\in E(B)}\frac{j_e^{n_e}}{n_e!},
 \qquad
 Z_{j,B}=\sum_{\partial n=\varnothing}w_{j,B}(n)
       =2^{-|B|}\sum_{\sigma\in\{-1,1\}^{B}}
          \exp\!\left(\sum_{e\in E(B)}j_e\sigma_{e_-}\sigma_{e_+}\right),
 \qquad
 {\bf P}_{j,B}^{\varnothing}(n)
       =\frac{w_{j,B}(n){\bf1}_{\{\partial n=\varnothing\}}}{Z_{j,B}} .
 \tag{VCB1}
\]
Here the source set consists of vertices of odd current degree. At zero coupling the factor is one for n_e=0 and zero otherwise. An empty graph and isolated vertices have normalized partition factor one. There is no Poisson exponential factor in w.

If \(\widehat j_e=j_e{\bf1}_{\{e\in E(B)\}}\) on the common vertex set H, then
\[
 Z_{\widehat j,H}=Z_{j,B},
 \qquad
 {\bf P}_{\widehat j,H}^{\varnothing}
   ={\bf P}_{j,B}^{\varnothing}
       \text{ extended by zero on }E(H)\setminus E(B).
 \tag{VCB2}
\]
Indeed the isolated spin sum contributes \(2^{|H\setminus B|}\), exactly canceled by the normalization in VCB1. This is an identity at zero couplings, not a coupling between the original positive-coupling currents on different domains.

Fix \(K\subseteq A\subseteq H\), set \(S=A\setminus K\), \(D=H\setminus A\), and sample the actual independent pair
\[
 \mu_{A,K}^{H}
    ={\bf P}_{j,H}^{\varnothing}\otimes{\bf P}_{j,S}^{\varnothing},
 \qquad
 M=n^{(1)}+n^{(2)} .
 \tag{VCB3}
\]
The second current is extended by zero as in VCB2. Connectivity always refers to the occupied support of M, while all parity tests use current multiplicities. All components include isolated vertices.

The ABP3 event \(\mathcal E_{A,K}\) requires no current count on any K--D edge, and even total current count from every component C of M[S] to D. ABP4 and the actual FBR5 completion formula give
\[
 p_A^H(K)=\mu_{A,K}^{H}(\mathcal E_{A,K})
      =\frac{Z_{j,A}Z_{j,H\setminus K}}{Z_{j,H}Z_{j,S}},
 \qquad
 e^{-L_A^H(K)}=e^{-d_A^H(K)}p_A^H(K),
 \qquad
 d_A^H(K)=\sum_{e\in E(K,D)}j_e .
 \tag{VCB4}
\]
The probability identity holds for every K subset A. For its FK interpretation fix a root o in A, use cluster weight 2 and edge parameters \(p_e=1-e^{-2j_e}\), and restrict K to the positive support of that actual free FK root-set law. The cost \(L_A^H(K)\) is the one already defined by FBR, not an assigned new cost. In an ordinary unnormalized spin partition ratio, the vertex powers cancel because \(|A|+|H\setminus K|=|H|+|S|\).

We adopt VCB4 from the exact ABP raw, whose full factorial/affine counting proof was read. We do not invoke an equal-domain switching identity on the unequal-domain pair without its forced colors. The finite ferromagnetic GKS inequalities will also be used in their standard stated scope; no other current-monotonicity input is assumed.

## 3. Parity failure forces a full-support connection

For disjoint vertex sets X,Y write \(M(X,Y)=\sum_{e\in E(X,Y)}M_e\). Each vertex has even M-degree. If C is a component of M[S], no occupied edge joins C to \(S\setminus C\), and summing degrees over C gives
\[
 M(C,K)+M(C,D)
   \equiv\sum_{x\in C}\deg_M(x)\equiv0\pmod2.
 \tag{VCB5}
\]
Internal edges are counted twice. Thus an odd D-incidence forces an odd K-incidence. Both are then positive, and the connected component C has occupied edges to K and D. A positive count on a direct K--D edge also makes a K--D connection. Consequently
\[
 \mathcal E_{A,K}^{\,c}
       \subseteq\{K\longleftrightarrow D\text{ in }M\},
 \qquad
 1-p_A^H(K)\le
       \mu_{A,K}^{H}(K\longleftrightarrow D).
 \tag{VCB6}
\]
This is a one-way inclusion: connections with even incidence need not violate the parity test. It is not an identification of the obstruction count with a connection indicator.

The inclusion is a deterministic assertion for the same current pair as VCB3. Its proof uses only the finitely many degrees incident to S, the components inside S, and the crossing counts. It remains valid in a locally defined infinite vacuum current, since the even-degree constraints at these fixed vertices survive the local limit. A path from K to the complement of finite A can also be tested up to its first exit from A.

## 4. Internal-set monotonicity: full component expansion

We prove the precise finite lemma needed to change the second current's domain.

**Lemma.** On a fixed finite graph H, let \(n^{(1)},n^{(2)}\) be independent vacuum currents with arbitrary finite nonnegative coupling vectors \(j^{(1)},j^{(2)}\), including zeros. For fixed vertex sets \(U,V\subseteq H\), the probability that U is connected to V in \(n^{(1)}+n^{(2)}\) is nondecreasing in any coupling of either current on an edge with both endpoints in U, or with both endpoints in V.

A path of length zero counts as a connection. Thus if U and V intersect, the connection probability is one. If either set is empty it is zero. These cases are constant under all changes. We can therefore prove the nontrivial case with nonempty disjoint U,V.

Write \(Z_{i,B}=Z_{j^{(i)},B}\). Let \(\mathcal C\) be the union of all complete occupied components of \(n^{(1)}+n^{(2)}\) which meet V. On the event of no U--V connection it satisfies \(V\subseteq\mathcal C\subseteq H\setminus U\). For a fixed such vertex set C, define
\[
 A_C=
 \sum_{\substack{\partial m_1=\partial m_2=\varnothing\\
                  m_1,m_2\ \text{on }E(C)}}
 w_{j^{(1)},C}(m_1)w_{j^{(2)},C}(m_2)\,
 {\bf1}_{\{\text{every component of }m_1+m_2
                      \text{ on }C\text{ meets }V\}} .
 \tag{VCB7}
\]
The event \(\mathcal C=C\) forces every cut count between C and \(H\setminus C\) to be zero in both currents. Conversely, that zero-cut condition, the event in VCB7, and arbitrary vacuum currents on the induced complement give exactly \(\mathcal C=C\). In particular, both individual source constraints decouple at the cut. Nonnegative current summation factors to
\[
 {\bf P}_{j^{(1)},H}^{\varnothing}\otimes
 {\bf P}_{j^{(2)},H}^{\varnothing}(\mathcal C=C)
   = A_C\,\frac{Z_{1,H\setminus C}Z_{2,H\setminus C}}
                    {Z_{1,H}Z_{2,H}},
 \qquad
 {\bf P}(U\not\longleftrightarrow V)
   =\sum_{V\subseteq C\subseteq H\setminus U}
       A_C\,\frac{Z_{1,H\setminus C}Z_{2,H\setminus C}}
                    {Z_{1,H}Z_{2,H}} .
 \tag{VCB8}
\]
No probability of a partially explored component is used. The complete union of all components touching the endpoint set is essential. Isolated vertices in C must themselves meet V; the indicator in VCB7 imposes exactly that requirement. There are only finitely many C, and every current sum is finite in value because it is bounded by its corresponding finite vacuum partition product.

Now vary only \(j^{(2)}_e\) on an edge e with both endpoints in U. Such an edge is inside \(H\setminus C\) for every C in VCB8. Its coupling is absent from \(A_C\), and differentiation of the positive partition ratio gives
\[
 \frac{\partial}{\partial j^{(2)}_e}
        \log\frac{Z_{2,H\setminus C}}{Z_{2,H}}
     =\langle\sigma_{e_-}\sigma_{e_+}\rangle_{j^{(2)},H\setminus C}
       -\langle\sigma_{e_-}\sigma_{e_+}\rangle_{j^{(2)},H}
     \le0 .
 \tag{VCB9}
\]
To see the last inequality with the actual normalization, extend the induced complement law to H with all couplings incident to C set to zero, as in VCB2. Increase those deleted couplings to their actual values. Each derivative of the e-correlation is the covariance of two spin products and is nonnegative by finite ferromagnetic GKS. This proves the indicated free-domain comparison. All vertex powers are independent of the varied coupling, and VCB2 identifies the normalized complement partition exactly.

The factor \(Z_{1,H\setminus C}/Z_{1,H}\) is fixed. Hence each nonnegative summand of VCB8 is nonincreasing, even when \(A_C=0\); no division by \(A_C\) is made. Their finite sum is nonincreasing. Exchanging the two replicas handles an edge of the first current. For an edge with both endpoints in V, repeat the same complete-component expansion with U and V interchanged. This proves the lemma.

At an initial coupling zero, all finite spin partition functions are analytic and strictly positive, and the comparison extends by continuity or by integrating the right derivative. The statement concerns the displayed event probability. It does not supply a common probability space with ordered individual counts, ordered supports, or a general monotonicity theorem for increasing current events.

This is the internal-U/internal-V special case of DCLQ Lemma 3.2. That primary lemma allows the more general condition that an edge is shielded from the opposite endpoint set by one of the sets. The narrower proof above is sufficient here and keeps every partition and zero-coupling endpoint explicit.

## 5. Completing the second domain inside the endpoint sets

For a vertex set X let \(N_H[X]\) be its closed graph neighborhood, using the fixed structural edge set of H even when a coupling happens to be zero. Put
\[
 U=N_H[K],\qquad V=N_H[D],\qquad
 q_A^H(K)=
  ({\bf P}_{j,H}^{\varnothing}\otimes{\bf P}_{j,H}^{\varnothing})
                  (U\not\longleftrightarrow V).
 \tag{VCB10}
\]
If U and V intersect, \(q_A^H(K)=0\), and all lower bounds by q below are immediate. Suppose that they are disjoint.

Hold the first full-H vacuum current fixed in law. Represent the second S-current on the common graph H with couplings \(j_e{\bf1}_{\{e\in E(S)\}}\). Every edge missing from E(S) has an endpoint in \(H\setminus S=K\cup D\). If it has an endpoint in K, both endpoints lie in U. Otherwise it has an endpoint in D, and both endpoints lie in V. Thus every coupling to be added is internal to U or internal to V. The endpoint sets remain fixed throughout the interpolation.

Increase these finitely many missing second-current couplings, one edge at a time, from zero to the actual j_e. The lemma applies at every stage with the first current unchanged. Together with VCB6 and the deterministic inclusion of the endpoint sets, it gives
\[
 \begin{aligned}
 1-p_A^H(K)
  &\le ({\bf P}_{j,H}^{\varnothing}\otimes{\bf P}_{j,S}^{\varnothing})
                    (K\longleftrightarrow D)\\
  &\le ({\bf P}_{j,H}^{\varnothing}\otimes{\bf P}_{j,S}^{\varnothing})
                    (U\longleftrightarrow V)\\
  &\le ({\bf P}_{j,H}^{\varnothing}\otimes{\bf P}_{j,H}^{\varnothing})
                    (U\longleftrightarrow V)
    =1-q_A^H(K).
 \end{aligned}
 \tag{VCB11}
\]
If U and V intersect, the last bound holds as well because its right side is one. This proves \(p_A^H(K)\ge q_A^H(K)\) for all K,A,H.

The direct-edge exponential in VCB4 has not been removed by monotonicity. Instead observe that when U and V are disjoint, no structural K--D edge exists, so \(d_A^H(K)=0\). In the other case q is zero. Applying these two cases to VCB4 proves
\[
 \boxed{\quad e^{-L_A^H(K)}\ge q_A^H(K)\quad}
 \tag{VCB12}
\]
on the positive FK root-set support. Without this disjointness argument, the intermediate conclusion would only be \(e^{-L_A^H(K)}\ge e^{-d_A^H(K)}q_A^H(K)\). In particular, no positive direct-edge cost has silently been discarded.

The original H-plus-S experiment and the H-plus-H experiment are different laws. VCB11 compares their indicated probabilities; it is not a samplewise inclusion under an unproved coupling between their current configurations.

## 6. Original critical lattice law and a fixed-window limit

Now use precisely the critical zero-field nearest-neighbor Ising free state on \(\mathbb Z^3\), with coupling \(\beta_c\). For real r>=0 set \(B_r=\{x\in\mathbb Z^3:|x|_\infty\le\lfloor r\rfloor\}\). Fix real T with \(t=\lfloor T\rfloor\ge2\), fix a positive-support free FK root set K in \(A=B_T=B_t\), and first let H increase through genuine free outer cubes containing \(B_{t+1}\). There is no growing-window limit in this step.

For these H, write \(K^+=N_{\mathbb Z^3}[K]\). The endpoint sets in VCB10 satisfy
\[
 U=K^+,\qquad
 V=N_H[H\setminus B_t]=H\setminus B_{t-1}.
 \tag{VCB13}
\]
Their intersection is empty exactly when \(K\subseteq B_{t-2}\). Otherwise q is identically zero. In the disjoint case, a path from U to V can be stopped the first time it leaves \(B_{t-1}\). That first-exit path uses only edges in \(E(B_t)\). Conversely any such path in this fixed finite edge set proves the connection. This identifies the full-set connection event with a finite-coordinate event, not just an approximation to it.

For completeness, the ABP8 local-current convergence argument uses, for every fixed finite edge set F and \(z_e\in[0,1]\),
\[
 {\bf E}_{j,H}^{\varnothing}\prod_{e\in F}z_e^{n_e}
  =\left\langle
     \exp\!\left(\sum_{e\in F}\beta_c(z_e-1)
                         \sigma_{e_-}\sigma_{e_+}\right)
    \right\rangle_H,
 \qquad
 {\bf E}_{j,H}^{\varnothing}\sum_{e\in F}n_e
       =\sum_{e\in F}\beta_c\langle\sigma_{e_-}\sigma_{e_+}\rangle_H
       \le\beta_c|F|.
 \tag{VCB14}
\]
The established free spin limit gives convergence of the bounded local observable on the right. The first-moment bound gives tightness on the countable state space \(\mathbb N^F\). Uniqueness of the multivariate probability-generating function identifies every subsequential law. Pointwise convergence on a common finite set of count vectors of arbitrarily high probability then gives total variation convergence. These finite-dimensional laws are consistent and define the original local vacuum current law \({\bf P}_\infty^\varnothing\).

For two independent full-H vacua, total variation convergence on F holds for the product as well; the product distance is at most the sum of the two marginal distances. Apply it with \(F=E(B_t)\) and the first-exit description above. We obtain
\[
 q_T(K):=
 ({\bf P}_\infty^\varnothing\otimes{\bf P}_\infty^\varnothing)
 \bigl(K^+\not\longleftrightarrow
                  \mathbb Z^3\setminus B_{t-1}\bigr)
       =\lim_{H\uparrow\mathbb Z^3}q_{B_T}^H(K).
 \tag{VCB15}
\]
The two infinite currents here are genuinely independent full-domain vacua at the original coupling. Intersecting endpoint sets still give q=0 by the length-zero convention. No statement about continuity of a general unbounded-component event is needed. No absence of infinite double-current components is assumed or proved.

The actual completion ratio has already been passed to this same fixed-window free limit in FBR19--21 and ABP9. In particular,
\[
 e^{-L_T(K)}
   =e^{-\beta_c N_T(K)}
     ({\bf P}_\infty^\varnothing\otimes
      {\bf P}_{B_T\setminus K}^\varnothing)(\mathcal E_{B_T,K}),
 \qquad
 \boxed{\quad e^{-L_T(K)}\ge q_T(K).\quad}
 \tag{VCB16}
\]
Here \(N_T(K)=|E(K,\mathbb Z^3\setminus B_T)|\) is the full-lattice direct-edge count of NBB6. This is the original L_T, obtained as a probability-ratio limit, not an infinite partition quotient. First fix T,K and take H to infinity; only afterwards may the source radius vary.

The lower bound is positive at a fixed T for every K contained in \(B_{t-2}\). For example, forcing both currents to have zero count on \(\partial_E B_{t-1}\) suffices for VCB15. The single-current partition-ratio bound in ABP7 applies to this fixed cut and passes by local convergence, giving
\[
 q_T(K)\ge
    \exp\!\left(-2\beta_c|\partial_E B_{t-1}|\right)
    =\exp\!\left(-12\beta_c(2t-1)^2\right)
       \quad(K\subseteq B_{t-2}).
 \tag{VCB17}
\]
The six faces each contribute \((2t-1)^2\) outward edges. This is only a surface-sized estimate. Its explicit dependence on t prevents it from supplying the fixed-ratio positive constant sought below.

## 7. Averaging under the unchanged root-mass law

Let \(\phi\) be the original infinite critical free FK-Ising law and \(\phi_T^{\rm f}\) the actual free FK law on the complete induced cube B_T. The physical parameter is \(p=1-e^{-2\beta_c}\), \(q=2\). Denote their root clusters by \(K_\infty(0)\) and \(K_T(0)\), respectively. For real \(1\le R\le T\) with \(\lfloor T\rfloor\ge2\), put
\[
 \begin{aligned}
 W_R(K)&=|K\cap B_R|,&
 \chi_R&=E_\phi W_R(K_\infty(0)),&
 \chi_{R,T}^{\rm f}&=E_{\phi_T^{\rm f}}W_R(K_T(0)),\\
 d\nu_R&=\frac{W_R(K_\infty(0))}{\chi_R}\,d\phi,&
 d\nu_{R,T}^{\rm f}&=
       \frac{W_R(K_T(0))}{\chi_{R,T}^{\rm f}}\,d\phi_T^{\rm f},&
 \delta_{R,T}&=1-\frac{\chi_{R,T}^{\rm f}}{\chi_R}.
 \end{aligned}
 \tag{VCB18}
\]
The weights are hard-box root masses. They are neither Gaussian source weights nor squared cluster masses. The root is included, so both masses and both denominators are positive. Free-domain GKS gives \(\chi_{R,T}^{\rm f}\le\chi_R\), and \(\chi_{R,T}^{\rm f}\ge1\), whence \(0\le\delta_{R,T}<1\). We use the same symbols for the induced distributions on root vertex sets.

Define the comparison average
\[
 Q_{R,T}=E_{\nu_{R,T}^{\rm f}}q_T(K),\qquad
 \Lambda_{R,T}=E_{\nu_{R,T}^{\rm f}}e^{-L_T(K)}.
 \tag{VCB19}
\]
One valid realization of Q first draws K from this exact mass-biased free-box law and then draws two independent full infinite vacuum currents, also independent of K. The original conditional second current on \(B_T\setminus K\) has not been identified with this newly specified comparison experiment. Its original law was retained through VCB16, and only that proved pointwise inequality is now averaged. There are finitely many possible K for a fixed T, so no unproved passage through a varying conditional domain is required.

Combining VCB16 with the already proved exact FBR26 identity gives
\[
 \boxed{\quad
 \Lambda_{R,T}\ge Q_{R,T},\qquad
 \nu_R(K_\infty(0)\subseteq B_T)
      =(1-\delta_{R,T})\Lambda_{R,T}
      \ge(1-\delta_{R,T})Q_{R,T}.
 \quad}
 \tag{VCB20}
\]
The law on the left is the original infinite root-mass law. FBR24 supplies the all-real-radius estimate \(\delta_{R,T}\le C_B R/T\) for \(R\ge1,\ T\ge16R\), with its inherited fixed constant. Choose once and for all \(c\ge\max(16,2C_B)\), and set \(T=cR\). Then \(1-\delta_{R,T}\ge1/2\).

Consequently, on any expressly specified family of these original scales, a new estimate \(Q_{R,cR}\ge q_0>0\) would imply
\[
 \nu_R(K_\infty(0)\subseteq B_{cR})\ge q_0/2,\qquad
 \nu_{R,cR}^{\rm f}
       \bigl(L_{cR}(K)\le\log(2/q_0)\bigr)
             \ge \frac{q_0}{2-q_0}.
 \tag{VCB21}
\]
Here \(q_0\le1\). For the second bound put \(Y=e^{-L}\in[0,1]\). If \(a={\bf P}(Y\ge q_0/2)\), then \(E Y\le a+(1-a)q_0/2\), while \(E Y\ge q_0\). Solving gives the displayed fraction. This bounded-variable step is the elementary transfer already used in ABP23 and FBR27, not an additional geometric estimate.

The lower bound on Q is a remaining hypothesis, not a consequence of the small susceptibility deficit. Its law, weight, cutoff and order of limits have now been made explicit by the new comparison. No bound uniform in an increasing \(c=c_R\) is claimed.

## 8. A deterministic annulus interface and its two unpaid inputs

Let s>=0 be real, \(b=\lfloor s\rfloor\), \(t=\lfloor T\rfloor\), and require \(b+1\le t-1\). Define
\[
 a(s,T)=
 ({\bf P}_\infty^\varnothing\otimes{\bf P}_\infty^\varnothing)
   \bigl(B_{b+1}\not\longleftrightarrow
                       \mathbb Z^3\setminus B_{t-1}\bigr).
 \tag{VCB22}
\]
This is again a fixed finite-coordinate event for each s,T, determined by first exit from \(B_{t-1}\). If \(K\subseteq B_s\), then \(K^+\subseteq B_{b+1}\). Disconnection of the larger deterministic starting set implies disconnection of \(K^+\). Thus
\[
 q_T(K)\ge a(s,T)\quad(K\subseteq B_s),\qquad
 Q_{R,T}\ge \nu_{R,T}^{\rm f}(K_T(0)\subseteq B_s)\,a(s,T).
 \tag{VCB23}
\]
This uses a set inclusion in the same full double-vacuum law. It is not a monotonicity assertion about an annulus graph, and neither current has been replaced by a free current on an annulus.

For fixed c as above, choose deterministic \(s_R\) with \(\lfloor s_R\rfloor+1\le\lfloor cR\rfloor-1\) on the scale family under consideration. For example, a fixed \(s_R=\alpha R\), \(0<\alpha<c\), satisfies the clearance condition once \((c-\alpha)R\ge2\). Suppose, as two separate new hypotheses, that
\[
 \nu_{R,cR}^{\rm f}(K_T(0)\subseteq B_{s_R})\ge p_0>0,
 \qquad
 a(s_R,cR)\ge a_0>0
 \tag{VCB24}
\]
uniformly on that family. VCB16 and VCB23 give the direct conclusions
\[
 \nu_R(K_\infty(0)\subseteq B_{cR})\ge p_0a_0/2,\qquad
 \nu_{R,cR}^{\rm f}\bigl(L_{cR}(K)\le\log(1/a_0)\bigr)\ge p_0.
 \tag{VCB25}
\]
The second assertion follows pointwise on the separated-root sector; it does not require a new quantile argument.

Neither inequality in VCB24 is proved here. The first is a statement about the complete root set in the original mass-biased free cube. It is not supplied by a statement about its mean mass, by ordinary unweighted FK confinement, or by the FBR susceptibility deficit alone. The second is a three-dimensional moving-annulus estimate for two full critical vacuum currents. The primary two-dimensional results surrounding DCLQ Lemma 3.2 do not provide that estimate.

All rounding is explicit. An all-real conclusion needs VCB24 on all sufficiently large real R; a conclusion on an existing selected scale family needs it on that same family. No new family is silently intersected with a previously paid one. Choosing a very large T separately for each fixed R is not a substitute for a bound with this single fixed c.

The interface is stronger in one elementary respect than \(N_T(K)=0\): the latter only forces \(K\subseteq B_{t-1}\), while q_T is zero unless \(K\subseteq B_{t-2}\). VCB24 additionally asks for macroscopic separation if \(s_R=\alpha R\) with \(\alpha<c\). No mass estimate for either stronger separated sector is inferred from the zero-direct-edge condition.

## 9. What this does and does not pay for ABP

Let \(\mathcal B_{A,K}\) be the exact ABP21 obstruction count, under the original H-plus-S law or its fixed-window infinite limit. ABP21 also shows that it vanishes on \(\mathcal E_{A,K}\) and is bounded by \(v_A=\max(1,|A|/2)\). Hence the present comparison gives at most the following immediate first-moment bound:
\[
 E_{\mu_{A,K}^{H}}\mathcal B_{A,K}
       \le v_A\,\mu_{A,K}^{H}(\mathcal E_{A,K}^{\,c})
       \le v_A(1-q_A^H(K)),
 \qquad
 E_{{\bf P}_\infty^\varnothing\otimes{\bf P}_{B_T\setminus K}^\varnothing}
       \mathcal B_{B_T,K}
       \le \max(1,(2t+1)^3/2)\,(1-q_T(K)).
 \tag{VCB26}
\]
The bound uses \(|S|\le|A|\); when S is empty there is no odd-component count. The current laws in the expectations have not changed. At \(T=cR\), a fixed positive lower bound for q strictly below one does not pay the ABP22 first-moment threshold through this volume-sized upper bound. We do not claim a sharper first-moment estimate from this argument.

Instead VCB12 and VCB16 bypass that sufficient first-moment criterion by bounding the success probability and the actual completion density directly. This retains the parity/cancellation structure until the exact event inclusion, rather than replacing the mixed cumulant by the already failed original-G product budget. No upper or lower divergence statement about L is inferred from that failed majorant.

The constructive gain is the paid one-sided transition from the unequal-domain conditional pair to a full-domain set-disconnection kernel. The unresolved quantitative object is Q in VCB19, or the stronger pair of hypotheses in VCB24, at one fixed outer ratio under the original mass bias. No original NS record, raw-spin information budget, positive critical Binder amplitude, full-mesh uniqueness, pure-power normalization, non-Gaussian mixed-moment convergence or complete OS/Möbius conjunction is proved by this manuscript.

## 10. Exact adopted sources and read scopes

The mathematical source registry below records actual full-body retrieval and reading, not inferred status labels. Repository paths in this section are relative to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. All units have equal standing; imported statements are used only with their hypotheses, proofs and source identities.

| Source | Actual Git blob | Bytes / LF | SHA256 |
|---|---|---:|---|
| FBR, work/fk-root-mass-boundary-remainder.md | b2aac4ce2837e5819dd7662f3d374d09bf049031 | 28997 / 312 | d08944e048a64f07944d00151f54e509876eb9f8b26e609b2a7a0ede1bbfef73 |
| NBB, work/fk-cut-edge-response-and-boundary-density.md | a7c5b53b65038c8622b00f07b9a0700e39e3014c | 24590 / 372 | 9464b2d7fe8583b778f666c44702a3164507057cbd5b587d1d7526a25c801cf9 |
| ABP author raw | 7dc42fbd170bbd29cb6958fd9e6102e7e1b057e1 | 38534 / 408 | 1d4789ee50fbfba1b3654d8b2f26b151fc0bb3d8d0dce91495abdf523b6d5a6e |
| ABP canonical | 7f303d950f1ecd71fd5c98deed030c4b63536941 | 39505 / 408 | 9e22b26e28081d05a5680e74f33a6f65eb5afec4d4a32093dc93426ba787dbfd |
| ABP complete final nonauthor review | 1303afe15d7273e1197b728ab8da628c3087cd3c | 32360 / 196 | 3880613d39e36f38ab9eb986531657b3bb32a3fac6b9228e5174f9b32133e0b9 |
| ABP reversible navigation map | 1b8bc9a2f4bc8fc3a53306589aeb79287267fa9c | 6392 / 101 | e3e247f358b94de098eed9869d9e1a4049db0bdeecaf3cb37b9aba548ea9d3da |

FBR was read completely, LF1--312. Its adopted statements are the actual finite completion density FBR5, the fixed-domain free limit FBR19--21, the all-real susceptibility deficit FBR24, the exact two root-mass laws FBR25, and the confined-mass identity FBR26. FBR27's elementary bounded-cost implication is credited where used. FBR24 retains its attribution to the actual BS reflected-image/susceptibility argument in Ising 3.3.9; this manuscript does not claim a new reading or independent proof of that ancestor.

NBB was read completely, LF1--372. Its original full-cube law, positive root-set support and full-lattice boundary conventions NBB1--6 are retained. Its failure of the cut-edge original-G majorant is a scope boundary, not a premise used to estimate Q. The NBB selected-scale lower bounds are not imported into the present all-real conditional statements.

ABP raw was read completely, LF1--408, including its finite factorial proof, the local-current limit, the original mass bias and the limits of its first-moment criterion. The adopted mathematical statements are ABP3--9 and ABP19--24, with ABP21 used in Section 9. ABP's distinct-edge covariance formulas and analytic examples were read but are not additional premises of the present proof.

The exact canonical, final review and map in the table were fetched whole. At 2026-10-09 09:50:54 UTC, full forward and inverse application of the map was verified: only raw LF3 and LF408 are changed, by appending history/navigation, and all 29 mathematical displays are byte-identical. Both complete changed lines were read. The mathematical read scope remains the entire 408-LF raw; this equivalence check is not a second mathematical review. The entire 196-LF final review and entire 101-LF map were also read. Its prior source-review vote is not a VCB review vote.

At that intake, ABP was adopted through these actual immutable objects. Its designated canonical and review paths are work/actual-boundary-parity-completion.md and work/review-actual-boundary-parity-completion.md. The parent's subsequent publication of those exact bytes to paths, a tree, a commit and a ref is a separate operation, not asserted here. The source checkpoint named in the header does not falsely claim to contain these later ABP objects.

The primary adopted monotonicity source is Duminil-Copin, Lis and Qian, Conformal invariance of double random currents II: tightness and properties in the discrete, author PDF dated 23 November 2021: https://www.ihes.fr/~duminil/publi/2021XORII.pdf . The direct read covers the general nonnegative-coupling setup and Lemma 3.2 statement at PDF text LF1090--1123 and its complete proof LF1151--1231. The finite component/partition-ratio principle is explicitly credited to that lemma. The internal-set version above is independently reconstructed with a direct GKS derivative. No planar crossing, RSW, source-adjunction or annular mixing estimate is imported. This is not a claim to have read the whole 53-page paper.

A preliminary limited lookup of Klausen, On monotonicity and couplings of random currents and the loop-O(1)-model, ALEA 19 (2022), 151--161, https://alea.impa.br/articles/v19/19-07.pdf , read its title/definitions LF0--101 and discussion LF397--468. No lemma from that paper is adopted. A bounded indexed repository search for the DCLQ filename, its coupling-monotonicity heading and vacuum thickening returned no hits; this does not certify absence of overlap or global novelty. The positive attribution to DCLQ is unchanged.

Root AGENTS.md was read in full, LF1--30: actual blob a25aef365903faa0f4faed1f8b6255385620b25d, 997 B /30 LF, SHA256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92. No AGENTS2 file was read. No other unit was modified. No mathematical simulation, numerical fit, finite-current enumeration, symbolic checker or proof program was run; only source reading and text/identity operations were used.

## 11. Author scope and preservation boundary

Root supplied the proposed parity-failure-to-connection direction and the original-law requirements. batch85_current_core independently verified that inclusion, constructed the internal-neighborhood completion of the second vacuum law, reconstructed its finite component proof, and identified the prior DCLQ principle. Both are authors. The complete reading of ABP and its existing review supplies source checking, not independent review of VCB.

The author self-check verifies VCB1--VCB26 with the stated vacuum normalizers, zero endpoints, complete touched-component expansion, disjoint/overlapping endpoint cases, actual direct-edge factor, first-exit finite coordinates, fixed-window limit order and original root-mass denominator. The only quantitative source estimate used in the consequences is the already paid FBR24 deficit. The new lower bounds VCB24 remain hypotheses.

This raw and a separate complete serialized backup will be frozen before any separately authorized immutable-object save. No VCB save attempt, path, tree, commit, ref or Forum action has occurred. A subsequent complete nonauthor review and canonical binding must be separate acts; coauthor checks do not supply an independent vote.

Author freeze: 2026-10-09 09:59:33 UTC. The complete preceding 376-LF author body, all 26 displays VCB1--VCB26 and the exact source registry were reread and checked in full before this freeze. A complete independent serialized backup is retained. Pre-freeze clarifications were made in the raw draft and retained with its earlier complete body and reversible replacement history; no mathematical display changed. This full raw is frozen for complete nonauthor review. No external VCB save attempt has occurred. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d and fully read back at 2026-10-09 10:04:20 UTC. Its separately actual complete raw-review prefix is 20f3486a43c8a706f018a2864477ac462c9b4484, 23605 B /154 literal LF, SHA-256 231cdc1358b8a67ea1510760976d8e823fd43beff9ddbd43632040865b8ead6b, read back at 2026-10-09 10:16:01 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
