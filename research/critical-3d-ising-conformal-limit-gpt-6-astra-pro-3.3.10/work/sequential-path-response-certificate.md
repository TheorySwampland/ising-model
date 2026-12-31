# Sequential path certificates for the actual retained response

Unit **Ising 3.3.10**, batch **43**. Formation contributors: **/root** and **/root/native_response_continuation**. **Adopted after one complete independent noncontributor review by /root/protected_patterns_continuation: scoped PASS, zero mathematical R1.** Both formation contributors actually received and accepted the entire frozen review and handoff; root also actually read the author's complete reception. These receptions add zero independent votes. The original all-real-mesh, fixed-pure-power non-Gaussian conformal-limit problem remains **OPEN**.

## Scope and outcome

The original model throughout the physical statements is the zero-field, unit-coupling nearest-neighbor Ising model on \(\mathbb Z^3\) at its own three-dimensional \(\beta_c\). For a deterministic retained set \(D\), keep the original source \(z=w\mathbf1_D\), where \(w\ge0\) is nonzero and summable. Every selected path has original NN edges, length at least two, and internal vertices in the deleted set. Its effective interaction below is obtained by exactly summing its source-free internal spins.

The main outcome is a measurable sequential certificate \(B_w(\mathcal O)\), evaluated on the actual graph after every preceding restored path, and a two-endpoint total-variation certificate \(T_w\) with \(T_w\le B_w\le2T_w\). Choosing path endpoints inside one original infinite retained component yields the pointwise bound by the true covariance loss of the source on the union of all original infinite components. The original retained source itself is never replaced in constructing the certificates. The ORM27 interface then gives
\[
 \frac{\mathcal I_w(u)}{V_w}
 \ge\frac{E B_w(\mathcal O^u)}{V_w}-\frac{2u}{\gamma}
 \ge\frac{E T_w(\mathcal O^u)}{V_w}-\frac{2u}{\gamma}.
\]
The sufficient positive all-real Gaussian limit of the final certificate remains unproved. A finite original-NN calibration, also extended to one infinite retained component with the original Gaussian, shows exactly why valid single-path estimates on one fixed base graph cannot simply be added.

## 1. Finite zero-field currents: a complete counting proof

Start with a finite graph H=(D,E_H), zero external field, and finite nonnegative dimensionless couplings K_e. The physical applications have K_e=beta_c on original nearest-neighbor edges and zero on omitted edges. Derived effective couplings later are exact marginals of such physical subgraphs. They are not an assumed comparison between different temperatures.

For an even set A of vertices let
\[
 W_H(A)=\sum_{\partial n=A}w_H(n),\qquad
 w_H(n)=\prod_{e\in E_H}\frac{K_e^{n_e}}{n_e!},\qquad
 Z_0=W_H(\varnothing)>0.                                      \tag{SPR1}
\]
Expanding each edge exponential and summing every spin proves
\[
 \langle\sigma_A\rangle_H=W_H(A)/Z_0.                          \tag{SPR2}
\]
Labels in a spin product are reduced modulo two. In particular a repeated label cancels; it is not treated as a second vertex in a boundary set. Write \(G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H\), with \(G_H(x,x)=1\), and \(G_H(r,s)=\sum_{x,y}r_xs_yG_H(x,y)\), \(V_H(r)=G_H(r,r)\). Sources on absent vertices are omitted, equivalently the correlation is extended by zero there. In \(G_E\), E denotes the full original lattice graph; \(V_w=G_E(w,w)\). Summable sources make these sums absolutely convergent because spin correlations have absolute value at most one.

Here is the needed switching rule, including its finite combinatorial proof. Fix a total integer current m and distinguish its m_e copies of every edge. Its support graph uses the entire vertex set D, including isolated vertices. Let c_A(m) be the number of subsets of these labelled copies whose odd-degree set is A. Grouping two currents by their total gives
\[
 \sum_{\substack{\partial n_1=A,\ \partial n_2=B\\n_1+n_2=m}}
 w_H(n_1)w_H(n_2)=w_H(m)c_A(m)
 \quad\hbox{if }\partial m=A\triangle B.                     \tag{SPR3}
\]
Indeed the coefficient for a prescribed n_1 is the product of binomial coefficients choosing its edge copies. A copy subset with boundary A exists if and only if every connected component of the support of m contains an even number of A-vertices. Necessity is the handshake lemma within each component. For sufficiency, pair the A-vertices inside each component, choose support paths for the pairs, and take the mod-two sum of one labelled copy of each path edge. If L is one such copy subset, symmetric difference with L is a bijection between boundary-empty and boundary-A copy subsets. Consequently
\[
 c_A(m)=c_\varnothing(m)\,
  1_{\{\text{each support component meets A evenly}\}}.        \tag{SPR4}
\]
Multiplying SPR4 by w_H(m) and summing proves the switching formula with an arbitrary nonnegative function of the total current. For a bounded multiplier the totals are finite; for an arbitrary nonnegative multiplier Tonelli gives the same identity in the extended sense. Edges with K_e=0 simply carry zero current and cause no exceptional normalization. In particular,
\[
 \begin{split}
 W_H(A)W_H(B)
 &=\sum_{\partial n_1=\varnothing,\ \partial n_2=A\triangle B}
 w_H(n_1)w_H(n_2)\,1_{\mathcal F_A(n_1+n_2)}\\
 &\le Z_0W_H(A\triangle B).
 \end{split}                                                 \tag{SPR5}
\]
This also proves the GKS covariance inequality used below. A normalized source-current law is introduced only when its own W_H(A) is positive; none of SPR1--SPR5 requires a probability with a zero denominator.

## 2. Four distinct marks and every repeated-label case

For four distinct marks x,y,a,b write Q={x,y,a,b}. On actual pairs of currents with boundaries empty and Q, give a pair mass w_H(n_1)w_H(n_2)/Z_0^2. This is a nonnegative finite measure of total mass <sigma_Q>_H, not a probability normalized by W_H(Q). Every component of the total-current support contains an even number of the four marks. Hence exactly four marked connectivity patterns are possible: all four connected, or the disjoint marked pairs xy|ab, xa|yb, xb|ya. Unmarked components are unrestricted.

Denote their respective masses by m_0,m_{xy|ab},m_{xa|yb},m_{xb|ya}. SPR4--SPR5 give
\[
 \begin{array}{ll}
 \langle\sigma_x\sigma_y\sigma_a\sigma_b\rangle_H
    =m_0+m_{xy|ab}+m_{xa|yb}+m_{xb|ya},&
 G_{xy}G_{ab}=m_0+m_{xy|ab},\\
 G_{xa}G_{yb}=m_0+m_{xa|yb},&
 G_{xb}G_{ya}=m_0+m_{xb|ya}.
 \end{array}                                                  \tag{SPR6}
\]
The second equation, for example, is switching with A={x,y}, B={a,b}; its feasibility indicator says exactly that x and y belong to one total-support component. Let \(U_{4,H}\) denote the four-spin moment minus all three displayed two-point products. Thus
\[
 \begin{split}
 C_H(x,y;a,b)
  &:=\operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_a\sigma_b)
    =m_{xa|yb}+m_{xb|ya},\\
 G_{xa}G_{yb}-G_{xb}G_{ya}
    &=m_{xa|yb}-m_{xb|ya},\\
 U_{4,H}(x,y,a,b)&=-2m_0.
 \end{split}                                                   \tag{SPR7}
\]
In particular the proposed lower bound is valid with constant one:
\[
 C_H(x,y;a,b)\ge
   |G_{xa}G_{yb}-G_{xb}G_{ya}|.                                \tag{SPR8}
\]
This uses the actual current weights on H. It neither identifies this auxiliary four-mark measure with the original NCO marked law nor replaces a true vacuum distribution by an independent surrogate.

Repeated labels require a separate check, because the preceding four-pattern partition assumed four distinct vertices. If x=y or a=b, one spin product is identically one and both sides of SPR8 vanish. Otherwise, any remaining repetition is across the two pairs. Up to exchanging x,y or a,b it is x=a, and
\[
 C_H(a,y;a,b)=G_{yb}-G_{ay}G_{ab}
            =G_{aa}G_{yb}-G_{ab}G_{ya}\ge0.                    \tag{SPR9}
\]
The inequality follows from SPR5 with source sets {a,y} and {a,b}. Exchanging one ordered pair changes only the determinant's sign. If also y=b, SPR9 becomes 1-G_{ab}^2 on both sides; if x=b,y=a the absolute determinant is the same. These cases exhaust all repetitions, including the one-vertex case already covered by x=y. Therefore SPR8 holds for all labels, without a distinctness qualification.

## 3. An original nearest-neighbor path produces an exact effective edge

Let H initially be the retained induced graph on a finite deterministic D. The argument in this section also holds for any physical NN subgraph on its current vertices, so it can be reused after earlier path restorations. Let
P=(a=v_0,v_1,...,v_l=b) be a simple original nearest-neighbor path of length l>=2, with distinct endpoints in D and all internal vertices outside D. In the comparison graph H[P], keep every original H edge and the l path edges, each at the original beta_c. Other edges incident to the internal path vertices are omitted. A larger original restored graph contains H[P], so GKS gives its two-point function at least that of H[P].

Set t=tanh(beta_c), tau=t^l. Summing only the free internal spins gives the exact factor
\[
 \sum_{\sigma_{v_1},...,\sigma_{v_{l-1}}}
    \prod_{i=1}^l e^{\beta_c\sigma_{v_{i-1}}\sigma_{v_i}}
 =2^{l-1}(\cosh\beta_c)^l(1+\tau\sigma_a\sigma_b).               \tag{SPR10}
\]
To check it directly, expand each factor into cosh(beta_c)(1+t sigma sigma): an even degree at every internal path vertex forces either no selected edge or the whole path. Thus the effective interaction is exactly atanh(tau), and the marginal density on the original retained spins is
\[
 \frac{d\langle\cdot\rangle_{H[P]}|_D}{d\langle\cdot\rangle_H}
       =\frac{1+\tau\sigma_a\sigma_b}{1+\tau G_H(a,b)}.           \tag{SPR11}
\]
No source is put on an internal path vertex. For any function F of the retained spins,
\[
 \langle F\rangle_{H[P]}-\langle F\rangle_H
   =\frac{\tau}{1+\tau G_H(a,b)}
      \operatorname{Cov}_H(F,\sigma_a\sigma_b).                \tag{SPR12}
\]
For a nonnegative source z supported on D, put M_z=sum_x z_x sigma_x and
\[
 {\cal D}_H(z;a,b)
   =\sum_{x,y\in D}z_xz_y
       |G_H(x,a)G_H(y,b)-G_H(x,b)G_H(y,a)|.                    \tag{SPR13}
\]
Applying SPR8 term by term gives
\[
 V_{H[P]}(z)-V_H(z)
 \ge \frac{\tau}{1+\tau G_H(a,b)}{\cal D}_H(z;a,b).              \tag{SPR14}
\]
The variance equals the second moment because the field is zero. The absolute value remains inside the x,y sum. Removing it would make the determinant sum vanish by antisymmetry, even for nonzero responses.

Suppose now that a,b lie in the same deterministic H component C. The path graph H[P] attaches only to C; it does not merge C with any other old component. Its spin marginal on every other component remains unchanged. Independence of distinct free components and spin-flip symmetry show that a variance response with source on the other old components is zero. More explicitly, a term with x or y outside C in SPR12 is zero unless both belong to C; if both belong to another component, independence gives zero covariance. The determinant also vanishes because G_H(x,a)=G_H(x,b)=0 outside C. This is a genuine response within one retained component.

## 4. Fixed finite paths, critical free limits, and summable sources

Fix an arbitrary infinite retained D, the finite path P, and first a finite-support source z on D. Take increasing finite free restrictions H_n of H containing the support and a,b, and include all of P in H_n[P] once n is large. SPR8 and SPR10--SPR14 hold in every finite graph. Every even spin product has a free-volume limit by GKS monotonicity and boundedness. Therefore its two- and four-point functions, SPR12, and SPR14 pass to the critical free limit. The denominators are at least one. This argument works whether the deterministic component of a,b is finite or infinite. If a finite-volume restriction temporarily disconnects them, the finite-graph formulas still hold; a fixed connecting path is eventually present when a,b are connected in H.

Comparison with the original full critical graph is also legitimate: each H_n[P] is a subgraph of a large finite original nearest-neighbor box, and finite GKS comparison passes to their free limits. At no stage is an infinite conditioned all-open FK law required.

Now let 0<=z belong to l1(D). Truncate only z, keeping the graph and path fixed. If W=||z||_1 and T is the discarded l1 mass, then pointwise
\[
 |M_z^2-M_{z_{\rm trunc}}^2|\le 2WT.
\]
The corresponding covariance with sigma_a sigma_b changes by at most 4WT. Since every two-point function lies in [0,1], the determinant sum changes by at most 4WT. Thus SPR12--SPR14 pass to the full source. All such limits are taken at each fixed physical w_R or fixed z before any R-limit. No diagonal choice of free volume depending on R is asserted. In particular the exact original full Gaussian w_R(x)=exp(-|x|^2/(2R^2)) is allowed for every real R>=1, with the explicit retained mask and the original variance normalization V_{w_R}.

## 5. Exact relation to the two endpoint response distributions

Let
\[
 F_a=\sum_x z_xG_H(x,a),\qquad F_b=\sum_xz_xG_H(x,b).
\]
If F_a F_b=0, then the nonnegative profiles show directly that D_H(z;a,b)=0. If F_a F_b>0, define actual normalized endpoint response distributions
\[
 \pi_a(x)=z_xG_H(x,a)/F_a,\qquad
 \pi_b(x)=z_xG_H(x,b)/F_b.                                    \tag{SPR15}
\]
These are auxiliary probabilities on source locations obtained from the displayed correlations. They are not a claimed marginal of an existing native current law. With TV(mu,nu)=(1/2)sum|mu-nu|, the exact identity is
\[
 {\cal D}_H(z;a,b)
   =2F_aF_b\,\operatorname{TV}(\pi_a\otimes\pi_b,
                               \pi_b\otimes\pi_a).            \tag{SPR16}
\]
Taking the first marginal proves the lower bound below. Inserting pi_b tensor pi_b, using the triangle inequality, and using the unit upper bound for total variation proves the upper bound:
\[
 \begin{split}
 v&:=\operatorname{TV}(\pi_a,\pi_b)
 \le\operatorname{TV}(\pi_a\otimes\pi_b,\pi_b\otimes\pi_a)
 \le\min(1,2v),\\
 2F_aF_bv&\le{\cal D}_H(z;a,b)\le2F_aF_b\min(1,2v).
 \end{split}                                                   \tag{SPR17}
\]
For example, for two-point probability spaces the first inequality can be equality. The lower bound is therefore a precise endpoint-profile separation interface, with no implicit inverse-covariance, random-walk representation, or critical-exponent assumption.

The remaining task is not to prove merely that v>0 on a fixed finite example. Both F_a F_b and the actual profile separation must accumulate on the original obstacle law, normalized by V_{w_R}, while the path-restoration graph changes after every restored path.

## 6. Several paths: the actual sequential graph is mandatory

Fix a finite ordered list P_1,...,P_m of such paths. Their internal vertex sets must be pairwise disjoint and outside the original retained D; their endpoints belong to D. The paths may share endpoints. Keep all H edges and only the displayed path edges; omit other edges incident to newly added internal vertices. Every retained and restored edge is still an original NN edge at beta_c. Write H_0=H and H_j=H_{j-1}[P_j]. Keep the source z on the original D, with zero source on every internal path vertex. With tau_j=t^{l_j}, telescoping SPR12 gives the exact equality and lower bound
\[
 \begin{split}
 V_{H_m}(z)-V_H(z)
 &=\sum_{j=1}^m
   \frac{\tau_j}{1+\tau_jG_{H_{j-1}}(a_j,b_j)}
    \operatorname{Cov}_{H_{j-1}}(M_z^2,\sigma_{a_j}\sigma_{b_j})\\
 &\ge {\cal E}_{\cal P}(H,z):=
  \sum_{j=1}^m
   \frac{\tau_j}{1+\tau_jG_{H_{j-1}}(a_j,b_j)}
      {\cal D}_{H_{j-1}}(z;a_j,b_j).
 \end{split}                                                   \tag{SPR18}
\]
The fixed-path and source passages in Section 4 apply successively to each of this finite number of terms. Equivalently one can integrate each previously added path into its exact effective edge before applying SPR8. The two versions have the same retained spin law. In particular every normalization and covariance in SPR18 belongs to H_{j-1}, not to the original H.

Let F_{a_j}^{j-1},F_{b_j}^{j-1},pi_{a_j}^{j-1},pi_{b_j}^{j-1} be the actual endpoint quantities of Section 5 computed on H_{j-1} with this same fixed z. Define
\[
 {\cal T}_{\cal P}(H,z)=
 \sum_{j=1}^m
 \frac{2\tau_j F_{a_j}^{j-1}F_{b_j}^{j-1}}
      {1+\tau_jG_{H_{j-1}}(a_j,b_j)}
 \operatorname{TV}(\pi_{a_j}^{j-1},\pi_{b_j}^{j-1}),             \tag{SPR19}
\]
with zero summand if the product F_aF_b is zero. The exact comparison, for every one list, is
\[
 {\cal T}_{\cal P}\le{\cal E}_{\cal P}\le2{\cal T}_{\cal P}.
                                                                    \tag{SPR20}
\]
The last inequality follows from the factor-two upper bound in SPR17, not from an ordering of endpoint correlations under further restoration. There is no claimed monotonicity of the determinant under adding edges.

## 7. Actual obstacle law, countable selection, and the unpaid macroscopic term

Let O be a deterministic obstacle in the original full lattice, D=O^c, H its induced retained graph, and z=w1_D for the original deterministic nonnegative nonzero l1 source w. This is exactly the original retained source. Define Adm_infty(O) to contain the empty list and all finite ordered path lists from Section 6 for which both endpoints of each path belong to the same **infinite component of the original H**. Different paths may belong to different original infinite components. No uniqueness assertion about infinite vacant components is used.

The comparison graph can only restore paths within such components. It never merges two distinct old components. Consequently all finite-component source terms, although still present in z, give zero contribution to every summand of SPR18. Every summand is therefore a true within-one-original-infinite-component response. The fact that a path's formerly absent internal vertices have been restored does not give them source weight.

Set
\[
 B_w(O)=\sup_{{\cal P}\in\operatorname{Adm}_\infty(O)}
             {\cal E}_{\cal P}(H,z),\qquad
 T_w(O)=\sup_{{\cal P}\in\operatorname{Adm}_\infty(O)}
             {\cal T}_{\cal P}(H,z).                          \tag{SPR21}
\]
There are countably many finite lattice paths and countably many finite lists. Whether a prescribed pair belongs to the same infinite retained component is measurable: connection is a countable union of finite-path events, and infinite membership is the intersection of connections outside successively larger boxes. A canonical free correlation on an obstacle-dependent graph is a limit of finite-graph functions of the obstacle. Summable source sums and the countable suprema preserve measurability. One can define each list score to be zero when ineligible, so no choice of an unmeasurable maximizer is required.

Write \(w_\infty=w\mathbf1_{\{x\text{ in an original infinite component of }D\}}\) and \(K_H(r)=G_E(r,r)-G_H(r,r)\). For each admissible finite list, every added internal vertex attaches to just one original infinite H component; pairwise disjoint interiors and the omission of extra incident edges prevent any merger between old components. Every original finite component therefore keeps its original free law. Different components have zero cross covariance by factorization and spin-flip symmetry both before and after restoration. The exact variance increase for the original retained source z is consequently equal to that for \(w_\infty\), although z itself remains unchanged in every certificate. GKS comparison with the full original graph gives
\[
 \begin{split}
 0\le T_w(O)\le B_w(O)&\le2T_w(O),\\
 B_w(O)&\le K_H(w_\infty)\le K_H(z)\\
       &\le V_w-G_H(z,z)\le V_w.
 \end{split}                                                   \tag{SPR22}
\]
The middle source inequality is entrywise GKS for \(G_E-G_H\) and nonnegative sources, not a Loewner ordering. The component argument and its fixed-source limit give this strengthening directly; they do not import a quantitative B41 theorem. In particular both suprema are integrable under the actual probe. Their expectation has its supremum inside; no supremum/expectation interchange is made.

Now sample O=O^u from the actual obstacle marginal in ORM1 and use the original variance V_w=G_E(w,w). ORM4, with gamma=k(0), gives
\[
 \frac{{\cal I}_w(u)}{V_w}
 \ge \frac{E B_w(O^u)}{V_w}-\frac{2u}{\gamma}
 \ge \frac{E T_w(O^u)}{V_w}-\frac{2u}{\gamma}.                  \tag{SPR23}
\]
For clarity, the pointwise inequality feeding ORM is
V_w-G_H(z,z)>=G_E(z,z)-G_H(z,z)>=B_w(O).
It does not use the quantitative B41 localization theorem, a cavity fee, a new law of currents, or a probability comparison with iid holes. B41 motivates selecting the infinite-component sector, but is not an additional premise of SPR23.

For the original full Gaussian w_R(x)=exp(-|x|^2/(2R^2)) and ordinary probe u_R=alpha/R, alpha>0 fixed, the precise remaining sufficient inequality is
\[
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
       \frac{E T_{w_R}(O^{\alpha/R})}{V_{w_R}}>0.               \tag{SPR24}
\]
The explicit unpaid summands are exactly those in SPR19, on the actual successively restored graphs and original retained source. SPR20--SPR22 make positivity of this normalized liminf equivalent to positivity for the determinant budget B, up to a factor two. SPR23 would then pay a positive retained-response mass because 2alpha/(gamma R) tends to zero. This condition has **not** been proved. It is not claimed necessary for a positive true response, since the determinant can discard equal positive masses in SPR7.

All physical free-volume and full-source passages precede this outer all-real R limit for each fixed R,u_R and finite path list. Defining a countable supremum of their already well-defined fixed-source values does not introduce a diagonal N(R) or an infinite sequence of unproved conditional limits. This manuscript does not infer the original conformal limit from the still-unpaid SPR24.

## 8. What the universally available endpoint terms can pay

In every physical finite subgraph of the original NN lattice at beta_c, conditioning on all spins other than sigma_a gives
\[
 |\langle\sigma_a\sigma_b\rangle|
 \le\tanh(6\beta_c)\quad(a\ne b).                              \tag{SPR25}
\]
The local conditional field has absolute value at most 6beta_c, and sigma_b is measurable with respect to the conditioned spins. Passing finite free volumes proves the same bound on every H_j. It is applied to the original path graph before integration; thus there is no unjustified degree bound for an auxiliary effective graph.

The two ordered source pairs (a,b),(b,a) in SPR13 alone yield
\[
 {\cal D}_{H_j}(z;a,b)
 \ge 2z_az_b(1-G_{H_j}(a,b)^2)
 \ge 2z_az_b\,\operatorname{sech}^2(6\beta_c).                 \tag{SPR26}
\]
For two-edge paths through occupied centers c with ports c-e,c+e in the same original infinite vacant component, all internal sets are distinct singleton centers. Hence any finite collection is admissible in every order. With
\[
 c_\beta=\frac{2t^2}{1+t^2}\operatorname{sech}^2(6\beta_c),
\]
SPR18 and SPR26 give the elementary certificate
\[
 B_w(O)\ge L_w(O):=
 c_\beta\sum_cw_{c-e}w_{c+e}
  1_{\{c\in O,\ c-e,c+e\text{ in one infinite component of }O^c\}}.
                                                                    \tag{SPR27}
\]
Infinite sums follow by finite partial collections and monotone convergence. Here \(V_w\ge\|w\|_2^2\), since the full covariance has diagonal one and nonnegative off-diagonal entries. Singleton avoidance and Cauchy--Schwarz therefore give
\[
 \frac{E L_w(O^u)}{V_w}
 \le c_\beta(1-e^{-u/\gamma})
          \frac{\sum_cw_{c-e}w_{c+e}}{V_w}
 \le c_\beta(1-e^{-u/\gamma})\frac{\|w\|_2^2}{V_w}
 \le c_\beta u/\gamma.                                       \tag{SPR28}
\]
For the original Gaussian the middle source sum is exactly
exp(-1/R^2)||w_R||_2^2. Thus this local certificate contributes only O_alpha(1/R) at alpha/R. SPR28 is an upper bound on this explicitly defined endpoint certificate L only. It is **not** an upper bound on B, T, the full four-point response or the physical covariance loss. This repeats the substantive small-local-floor limitation of LOR31, now seen directly from the four-point inequality.

## 9. Exact nearest-neighbor calibrations

### 9.1 The original Gaussian does not permit adding fixed-H path bounds

Take a=(0,0,0), c=(1,0,0), b=(2,0,0), and retain the three-point chain H=a--c--b. In addition to this chain let the original finite domain contain two paths
\[
 P_\pm=(a,(0,\pm1,0),(0,\pm2,0),(1,\pm2,0),
              (2,\pm2,0),(2,\pm1,0),b).
\]
The induced NN graph on this thirteen-vertex set has exactly these three internally disjoint paths and no other edge. The ten internal vertices of P_+ and P_- constitute the deleted set. Every existing edge has the same original beta_c. This is a genuine finite three-dimensional NN induced-domain example, not a changed-coupling toy graph.

Use the original Gaussian restricted to the retained set:
z_v=w_R(v)>0 for v=a,c,b, and zero on the ten deleted vertices. With t=tanh(beta_c), g=t^2, tau=t^6, the base-chain correlations are G_ac=G_cb=t, G_ab=g. Direct cancellation of repeated spins gives
\[
 C:=\operatorname{Cov}_H(M_z^2,\sigma_a\sigma_b)
  =2z_az_b(1-t^4)+2z_c(z_a+z_b)t(1-t^2)>0.                   \tag{SPR29}
\]
Every nonzero source pair uses at most three distinct marks together with a,b, so the repeated-label equalities in SPR9 show D_H(z;a,b)=C exactly.

Restoring either single path increases the retained-source variance by tau C/(1+g tau). Integrating both free paths gives the marginal factor
(1+tau sigma_a sigma_b)^2, and its effective parameter is 2tau/(1+tau^2). Thus the total increase is
\[
 V_{H[P_+,P_-]}(z)-V_H(z)
    =\frac{2\tau C}{1+\tau^2+2g\tau}
    <\frac{2\tau C}{1+g\tau}.                                \tag{SPR30}
\]
The right side is the sum of the two individually valid **base-H determinant** bounds. All inequalities are strict for the actual 0<tanh(beta_c)<1. This disproves direct addition of those base-H bounds, even with the prescribed Gaussian weights. Sequential SPR18 remains exact here, because the source support still has only three vertices after integrating any path.

This finite-domain calibration is not asserted to be the actual full-space interlacement law. Its conclusion is the failure of a proposed graphwise addition rule; no inference about the sign of the original macroscopic response is made.

### 9.2 Determinant zero can coexist with positive true covariance for another source

This separate calibration concerns an arbitrary nonnegative finite source, **not** the prescribed Gaussian. On the induced square a--x--b--y--a, with
a=(0,0,0), x=(1,0,0), b=(1,1,0), y=(0,1,0),
all edges again have original beta_c. The high-temperature parity expansion gives
\[
 G_{ax}=G_{xb}=G_{by}=G_{ya}
   =\frac{t(1+t^2)}{1+t^4},\qquad
 G_{ab}=G_{xy}=\langle\sigma_a\sigma_x\sigma_b\sigma_y\rangle
   =h:=\frac{2t^2}{1+t^4}\in(0,1).                            \tag{SPR31}
\]
For z=1_x+1_y, the two endpoint response profiles are identical. Hence D_H(z;a,b)=0 and their total variation is zero, while
\[
 \operatorname{Cov}_H(M_z^2,\sigma_a\sigma_b)=2h(1-h)>0.         \tag{SPR32}
\]
An original path through a finite removed set from a to b, for example
a,(0,0,1),(1,0,1),(1,1,1),b,
has a strictly positive true response by SPR12. Omit any extra incident edges for this path comparison; restoring them in the actual original induced domain only increases the two-point response. Thus a universal upper comparison of true response by this determinant certificate fails for general nonnegative sources. This is not a zero-certificate example for the full Gaussian: its positive weights at a,b would already contribute through SPR26. It is included to distinguish the actual covariance masses from their difference in SPR7.

### 9.3 The same strict failure inside one infinite retained component

Let the entire retained set now be
\[
 D=\{a,b\}\cup\{r_n=(1,0,n):n\ge0\},\qquad r_0=c.
\]
Its induced original NN graph is the three-point chain plus one infinite ray attached at c. Its only component is infinite. In the full ambient lattice take the obstacle to be \(\mathbb Z^3\setminus D\), and select exactly the same two finite paths \(P_+,P_-\). Their ten internal vertices are deleted, their endpoints are in that one infinite original component, and their interiors are disjoint. The induced graph after these ten vertices are restored has only the previously listed path edges and the ray edges: the first off-plane ray vertex is adjacent only to c among the thirteen finite-domain vertices. Thus it is the actual induced partial restoration, not merely a graph with additional incident edges discarded.

Keep exactly \(z=w_R\mathbf1_D\) for every fixed real \(R\ge1\). In particular
\[
 z_{r_n}=\exp(-(1+n^2)/(2R^2)),\qquad
 F_c^{\rm ray}:=\sum_{n\ge0}z_{r_n}t^n<\infty.
\]
The Gaussian series is summable at each fixed R; thus the entire source on this retained ray and a,b is in \(\ell^1\). The free tree correlations are \(G_H(r_n,c)=t^n\) and \(G_H(r_n,a)=G_H(r_n,b)=t^{n+1}\). These identities follow by summing a finite free tree edge by edge and passing increasing finite ray segments; no formula for the full lattice is inferred.

On a finite ray segment, conditioning on its spins makes a,b independent leaves with means \(t\sigma_c\), so \(E(\sigma_a\sigma_b\mid\text{ray})=t^2\). Consequently a pair of source sites both on the ray has zero covariance with \(\sigma_a\sigma_b\), as does its determinant because the two endpoint profiles agree there. A mixed source pair consisting of a or b and \(r_n\) has the repeated-label equality SPR9. Summing these identities, then taking the fixed-source ray cutoff with the explicit \(2\|z\|_1\|z_{\rm tail}\|_1\) second-moment bound from Section 4, proves
\[
 \operatorname{Cov}_H(M_z^2,\sigma_a\sigma_b)
 =\mathcal D_H(z;a,b)
 =2z_az_b(1-t^4)
   +2t(1-t^2)(z_a+z_b)F_c^{\rm ray}>0.                      \tag{SPR33}
\]
The covariance cutoff error is at most \(4\|z\|_1\|z_{\rm tail}\|_1\), so this conclusion does not rely on an unproved infinite conditioning construction. The denominator still uses \(G_H(a,b)=t^2\). Exact finite-path integration and the same summable-source passage give SPR30 unchanged, with C replaced by the positive SPR33 expression. Thus the strict failure of adding the two base-H estimates also occurs when their endpoints are in one infinite retained component and all retained source weights are the original Gaussian.

This is a deterministic obstacle calibration of the two specified partial restorations. Its obstacle is not asserted to have the ordinary-interlacement law; the calculation is not an upper bound or a counterexample for the full-space total covariance loss. It uses the original three-dimensional critical beta on the stated NN subgraph, not a two-dimensional critical coupling or a tree formula extrapolated to the full lattice.

## 10. Sources, actual reading depth, and freeze boundaries

1. **Primary current source.** Hugo Duminil-Copin, *Random currents expansion of the Ising model*, author PDF at https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf, also identified by the arXiv abstract as arXiv:1607.06933. In this B43 exploration the author actually read the PDF extraction ranges 0--420 and 334--766 (20-page document, 1,222 extraction lines), including the finite current setup, Lemma 3.1 at lines 542--550, source-current normalization at 568--575, and the GKS consequence at 594--612. The successful find display 895--953 included the four-point identity at 903--913. These are bounded actual reads, not a claim to have read the entire article. The PDF states the switching lemma but does not print a full proof there; Section 1 above supplies the complete labelled-copy proof independently. The author's PDF URL is not a version-pinned raw-byte identity. Attempts at https://arxiv.org/pdf/1607.06933v1 and https://arxiv.org/html/1607.06933v1 returned DisabledError and count as no reading or byte identity. No derived theorem is adopted merely from search metadata.

2. **ORM27, the actual response interface.** Immutable main:
https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md .
Its current exact body is 22,312 B / 255 LF, Git blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c, SHA256 a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137. The present author freshly read LF 1--90 in this B43 exploration, containing every ORM1--5 input used here, and checked the complete body's identity. The earlier B41 actual full 1--120 / 121--255 reading remains historical, not a new B43 whole-source claim. Its original ordinary Gaussian and V_w are unchanged in SPR23--SPR24.

3. **LOR31, calibration only.** The present author freshly read LF 1--158 of local-obstacle-response-floor.md; its checked canonical body is 32,107 B / 351 LF, Git blob 4b119c649a2a581c4566d3314da767842c053fee, SHA256 98aab7574a852fb7a37f18e0990fa6e0f220140c9a73096e0b3e1c756f740064. Its immutable URL is https://github.com/TheorySwampland/ising-model/blob/0acc2201db77f7135287e407847aa3467cb3b3fb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/local-obstacle-response-floor.md ; the pin was freshly read from the actual local publication-batch-31.json receipt, not independently re-fetched from GitHub in this task. The earlier sole complete independent LOR review remains a historical role, not a B43 vote. No LOR proof is needed as a hidden premise: SPR25--SPR28 are independently proved above. The comparison only records that a local O(u) floor remains insufficient.

4. **ICRL41 is motivation, not a premise of SPR23.** The present author's earlier complete 412 LF formation read and its exact initial 33,309 B body, blob 6548f485680fa5aeaf8215bbb64e254d4738d493, SHA256 b1d9ba67a021f97e97ebdd7c368538eec12978021379d74bbc1ddbca69e6a6aa, are recorded in that batch. The B41 sole review was received separately while this B43 formation was paused; it supplies no B43 independent vote. The algebra and measurability needed for SPR23 are explicit here and do not wait for a B41 publication fact.

5. **Role and source boundary.** Root and the present author are B43 formation contributors. The initial freeze counted no B43 independent review; the subsequent sole complete review and both actual contributor receptions are preserved in the batch records, with exactly one independent vote. B42 formation files were not read; the author had received a brief root status message mentioning a nonnegative-gap and h_L formation idea, did not use it here or in B41, and has no B42 independent-review role. Other units remain read-only, and no new peer result is silently adopted. All proofs and examples here are analytic, not computational experiments or numerical proof claims.

The complete mathematical text has now received its sole full independent review and both contributors' actual acceptance; only the three status paragraphs differ from the preserved initial freeze. It proves the explicit finite and fixed-source response interfaces and exposes a concrete false summation rule. It does not prove SPR24, a positive original Binder margin, a scaling-limit law, OS estimates or conformal covariance. The remaining two-endpoint potential separation and cumulative geometry are not paid by a critical-exponent guess, a source change, or an inverse-covariance M-matrix claim.


