# A fixed-matching sixth-Ursell bound and the initial fourth observation budget

Ising 3.3.3. Author-side continuation, 2026-10-08 UTC. Developer: transport_review. Submitted for complete nonauthor review; no review verdict is asserted here. The three-replica Fourier mechanism is classical Sylvester, reconstructed in peer 3.3.6's SI intake. The new application here is the eight-transversal average and its original-source contraction. The thermal decomposition, chain budget and Gaussian derivative interface are the already published peer TD and CH results. No claim of first use of the replica mechanism is made.

For every finite zero-field pair ferromagnet and every fixed perfect matching of six formal positions, this note proves

\[
0\le U_6(x_1,\ldots,x_6)
\le\frac94\sum_{M\cap M_0=\varnothing}\prod_{ab\in M}G_{x_ax_b}.
\tag{F1}
\]

The sum contains eight matchings. All physical labels may repeat. Applying this upper bound before contracting two original nonnegative source legs supplies an alternative route to the positive thermal-response budget isolated in peer TD20. Before this manuscript's freeze, a fresh main-branch intake found peer 3.3.1's P26 clock-based composition already asserting the stronger initial tensor constants 2304 and 2496, with its complete nonauthor review. That input and the independent pairing argument here are distinguished in Section 7; no first closure of the initial-tensor target is claimed. In the original notation defined below, the consequences of the present pairing proof are

\[
R_+\le\frac94 S,\qquad |L|\le\frac{13}4 S,
\qquad \|L\|_{\rm HS}^2\le6084A,
\qquad V_m''''(0)\le6276A.
\tag{F2}
\]

These are initial zero-field bounds, including the specified critical free state with a fixed complete summable Gaussian source and a finite observation set. They do not bound a positive-time remainder or establish a uniform interval for the even-posterior estimate. Section 5.1 records a further bounded composition discovered during the current-source check: the already proved defect-unit fourth-clock comparison supplies thermal monotonicity, and the standard four-point minimum bound then sharpens the general matching constant to 2. That sharp corollary depends on the credited clock theorem; the three-charge proof of 9/4 above it is independent of that theorem.

## 1. Formal positions and the finite original law

Let the finite spin law be proportional to
\(\exp(\sum_{xy}J_{xy}\sigma_x\sigma_y)\), with free spins, no external field and \(J_{xy}\ge0\). The sum may omit zero edges; disconnected graphs are allowed. Parallel interactions can be combined. A self-loop is a constant energy and cancels from normalized moments. Write \(G_A=E\prod_{a\in A}\sigma_{x_a}\), where A is a subset of formal positions, and abbreviate \(G_{ab}=G_{\{a,b\}}\). A product at a repeated physical site has its ordinary spin meaning, but the six-position cumulant and all its formal partitions are retained.

For \(S_0=\{1,\ldots,6\}\), set
\[
Q=G_{S_0},\qquad B_e=G_eG_{S_0\setminus e},\qquad
C_M=\prod_{e\in M}G_e.
\]
Here \(B_e\) is a moment product, not a coupling, Brownian motion or matrix. Zero field gives the exact cumulant formula
\[
U_6=Q-\sum_{|e|=2}B_e+2\sum_M C_M.
\tag{F3}
\]
There are fifteen position pairs and fifteen perfect matchings. Fix one matching \(M_0\). Any other matching either shares exactly one pair with \(M_0\), or shares none: sharing two forces equality. Put
\[
C_0=C_{M_0},\quad
C_b=\sum_{M\ne M_0,\ M\cap M_0\ne\varnothing}C_M,\quad
D=\sum_{M\cap M_0=\varnothing}C_M.
\tag{F4}
\]
The latter two sums have six and eight terms respectively. These are combinatorial multiplicities of labelled positions, including when their physical sites coincide.

## 2. The inherited replica sign mechanism, with the required charges

Take three independent copies of the single-spin law, numbered 0,1,2. Let \(\zeta=e^{i\pi/3}\), and define the classical odd Fourier modes
\[
t_x^\alpha=\sum_{r=0}^2\zeta^{\alpha r}\sigma_x^{(r)},
\qquad \alpha=1,3,5.
\tag{F5}
\]
This is precisely SI2; \(t^5=\overline{t^1}\) and \(t^3\) is real. The orthogonality identity SI5 is
\[
\sum_{r=0}^2\sigma_x^{(r)}\sigma_y^{(r)}
=\frac13(t_x^1t_y^5+t_x^3t_y^3+t_x^5t_y^1).
\tag{F6}
\]

For completeness, the local uniform trace used in SI7–SI11 admits the following exact scalar expression. With nonnegative integers p,q,r and \(p+r>0\),
\[
E_0[(t^1)^p(t^3)^q(t^5)^r]
=(-1)^q\frac34\,2^{p+r}
\mathbf1_{\{p-r+3q=0\ ({\rm mod}\ 6)\}}.
\tag{F7}
\]
If \(p=r=0\), the expectation is zero for odd q and \((3+3^q)/4\) for even q, including q=0. To verify the entire formula, the eight local replica states consist of two states with \((t^1,t^3,t^5)=(0,\pm3,0)\), and six states indexed by \(k=0,\ldots,5\), with
\[
(t^1,t^3,t^5)=(2\zeta^k,(-1)^{k+1},2\zeta^{-k}).
\]
Summing the sixth roots of unity gives (F7). Thus the local trace is real with sign \((-1)^q\) whenever it is nonzero. This is an explicit evaluation of the existing SI local-sign mechanism, not a new sign principle.

For a three-element set B of formal positions, put charge 3 at B and charge 1 at its complement. Expanding the exponential interaction with (F6), every term factors into local traces of the form (F7). The source factors contribute exactly three charge-3 occurrences, and each charge-3 edge term adds two more. Therefore the product of all nonzero local trace signs is negative. All scalar expansion coefficients are nonnegative. Absolute convergence follows from finiteness of the spin system and boundedness of all Fourier modes. Consequently
\[
I_B:=-\frac13 E_{\mu^{\otimes3}}
\left[\prod_{a\in B}t_{x_a}^3
      \prod_{a\notin B}t_{x_a}^1\right]\ge0.
\tag{F8}
\]
More precisely \(Z(J)^3I_B\) has nonnegative coupling Taylor coefficients, where \(Z(J)=\sum_\sigma e^{\sum J_{xy}\sigma_x\sigma_y}>0\) is the ordinary single-copy Gibbs partition function. Thus division by the actual Gibbs denominator preserves the inequality. At colliding physical labels, factors simply accumulate in the same local trace. The global count of charge-3 factors is unchanged, so (F8) directly includes all repeated labels. There is no need for a clone construction or a limit of strong couplings.

The same argument with six charge-1 source factors has an even total number of charge-3 factors and proves \(U_6\ge0\), using the inherited identity SI4, \(U_6=E\prod t^1/3\). This is the classical sixth-Ursell sign, credited to Sylvester and the peer intake; only the differently charged use (F8) is needed for the new upper bound.

## 3. Exact polynomial of a three-three charge split

Expand the six factors in (F8) by their replica labels. A surviving replica block has an even number of formal positions, since every replica has global spin-flip symmetry. Thus only block sizes 6, 4+2 and 2+2+2 survive. The total source charge is 12. Summing the replica coefficients gives the following table before the factor \(-1/3\):

| Source partition | Condition | Coefficient |
|---|---|---:|
| All six in one replica | Always | 3 |
| Pair e and its four-position complement | \(e\subset B\) | 6 |
| Pair e and its four-position complement | Otherwise | −3 |
| Three pairs of M | Every pair joins B to its complement | 6 |
| Three pairs of M | Otherwise | −3 |

For the second and third rows, the coefficient is
\(\sum_{r\ne s}\zeta^{r\alpha_e+s(12-\alpha_e)}\).
It equals 6 when the pair charge is 0 modulo 6 and −3 otherwise; a pair has charge 0 precisely when both its positions lie in B. For the last two rows, all cross-pair charges equal 4, giving six equal contributions 1. A noncross matching has pair charges 6,2,4, giving the permanent of the three cube-root phases, equal to −3. These computations count the six assignments to three distinct replicas. They remain formal-position computations at repeated sites.

Let \(\mathcal C(B)\) denote matchings all of whose edges cross the split \(B|B^c\). The table gives the exact identity
\[
I_B=-Q+\sum_e B_e-3\sum_{e\subset B}B_e
       +\sum_M C_M-3\sum_{M\in\mathcal C(B)}C_M\ge0.
\tag{F9}
\]

Now restrict B to the eight transversals that choose exactly one endpoint of each pair in \(M_0\), and average (F9). A reference pair is never contained in B. A nonreference pair has probability 1/4 to be contained in B. The probability that a matching crosses \(B|B^c\) is 1 for \(M_0\), 1/2 for each of the six other matchings sharing a reference edge, and 1/4 for each of the eight avoiding matchings. Indeed the union with \(M_0\), with common edges doubled, has respectively three, two or one alternating cycles. Each cycle has two colorings; divide their \(2^k\) choices by the eight transversals. Hence
\[
\overline I=-Q+\sum_{e\in M_0}B_e
 +\frac14\sum_{e\notin M_0}B_e
 -2C_0-\frac12 C_b+\frac14D\ge0.
\tag{F10}
\]

For every nonreference pair e joining two reference pairs, the untouched third reference pair f and the pair g of the two remaining positions determine the unique bad nonreference matching \(\{e,f,g\}\). GKS gives
\(G_{S_0\setminus e}\ge G_fG_g\), including overlapping physical labels, and \(G_e\ge0\). Summing over the twelve nonreference pairs counts every such bad matching twice:
\[
\sum_{e\notin M_0}B_e\ge2C_b.
\tag{F11}
\]
Finally (F3), (F10) and (F11) yield
\[
\begin{aligned}
U_6
&\le-\frac34\sum_{e\notin M_0}B_e
       +\frac32C_b+\frac94D\\
&\le\frac94D.
\end{aligned}
\tag{F12}
\]
This proves (F1). There is no division by a correlation, a source mass, or a coupling. Zero couplings and vanishing correlations are therefore included. The proof uses valid replica coefficient signs and GKS, not an unsupported switch along a path using all three current colors. The unproved coefficientwise constant-2 route in the earlier current-coloring checkpoint is not a premise.

## 4. Contracting the two original source positions

Keep the original nonnegative source \(X=\sum_xw_x\sigma_x\), nonzero, with
\[
C=V=EX^2>0,\quad F_i=EX\sigma_i,\quad s_i=F_i^2/C.
\tag{F13}
\]
Let \(\sigma,\tau\) be two independent original replicas, \(q=\sigma\tau\), and \(m=E(X^2/C\mid q)\). The exchange of these two replicas gives the equivalent symmetric-source definition used in peer CH. On a finite observation set I take deterministic \(u_i\ge0\), set \(Z_i=u_iq_i\), and impose
\[
c_{ij}=G_{ij}^2,\qquad M=D_ucD_u,\qquad0\preceq M\preceq I,
\qquad A=\sum_{i\in I}u_i^2s_i^2.
\tag{F14}
\]
The letter I in the matrix inequality means the identity operator; the same letter denotes the observation set elsewhere. No normalization of the source or covariance is changed.

For four formal observation positions \(J=(i,j,k,l)\), apply (F12) with reference matching \(\{(a,b),(i,j),(k,l)\}\), and then sum source positions a,b with weights \(w_aw_b\). Every avoiding matching joins one source position to one member p of \(\{i,j\}\), the other to one member q of \(\{k,l\}\), and joins the remaining partners \(p',q'\). The two source assignments give
\[
0\le U_6(X,X,\sigma_J)
\le\frac92\sum_{p\in\{i,j\},\ q\in\{k,l\}}
       F_pF_qG_{p'q'}.
\tag{F15}
\]
All eight formal matching terms have been retained. In particular no source-source factor C remains on the right. Separate nonnegative smearing of the source legs is performed only after the fixed-matching inequality.

Recall the exact peer TD7–TD8 decomposition of the actual connected tensor:
\[
\begin{aligned}
L_J&=\operatorname{cum}(m,Z_i,Z_j,Z_k,Z_l)=P_J+R_J,\\
P_J&=u_J\sum_{ab\subset J}e_{ab}G_{cd}
                  (G_J-G_{ab}G_{cd}),\\
R_J&=\frac{u_JG_J}{C}D_XU_4(J),\qquad
e_{ab}=\operatorname{Cov}(X^2,\sigma_a\sigma_b)/C.
\end{aligned}
\tag{F16}
\]
The sum has six formal position pairs and cd is the complement; \(u_J=u_iu_ju_ku_l\). The derivative denotes the bounded tilt \(e^{\lambda X^2}\) at zero, with baseline C fixed. Peer TD14, the product-cumulant identity, is
\[
D_XU_4(J)=U_6(X,X,\sigma_J)
       +2\sum_{a\in J}F_aU_4(X,\sigma_{J\setminus a}).
\tag{F17}
\]
The second term is nonpositive by the four-spin inequality and nonnegative source weights. Thus \((D_XU_4)_+\le U_6(X,X,\sigma_J)\).

Define the peer TD9 chains, with all 24 formal orientations:
\[
T_{ijkl}=u_iu_ju_ku_l\sqrt{s_i s_l}G_{ij}G_{jk}G_{kl},
\qquad S_J=\sum_{\pi\in\mathfrak S_4}T_{J_\pi}.
\tag{F18}
\]
Since \(G_J\le G_{ij}G_{kl}+G_{ik}G_{jl}+G_{il}G_{jk}\) and the sixth cumulant is nonnegative, multiply that Wick bound by the latter and apply (F15) separately for each of the three chosen Wick pairings. The result is
\[
(R_J)_+\le\frac92u_J
\sum_{\{ij|kl\}}\ 
\sum_{p\in\{i,j\},\ q\in\{k,l\}}
\sqrt{s_ps_q}\,G_{pp'}G_{p'q'}G_{q'q}
=\frac94 S_J.
\tag{F19}
\]
The first sum runs over three unordered pairings. Its four inner choices give the twelve unoriented Hamiltonian paths of four formal positions; S contains both orientations. This explains both the factor 9/2 before the twelve paths and the final 9/4. Repeated physical labels preserve these formal multiplicities.

## 5. What the new positive-part bound pays

The independently reviewed peer TD inputs are
\[
0\le P_J\le S_J,\qquad -R_J\le2S_J,\qquad
\|S\|_{\rm HS}\le24\sqrt A.
\tag{F20}
\]
The last identity follows from \(\|T\|^2=x^TM^3x\le A\), \(x_i=u_is_i\), and the 24-term triangle inequality. The first uses GKS and the four-spin Lebowitz bound; the second uses classical S6 and the four-spin current bound. These mechanisms and constants are inherited, not new conclusions about their provenance.

If \(R_J\ge0\), (F19) gives \(0\le L_J=P_J+R_J\le(13/4)S_J\). If \(R_J<0\), write \(N_J=-R_J\); then \(0\le N_J\le2S_J\) and \(0\le P_J\le S_J\), so \(|L_J|=|P_J-N_J|\le2S_J\). Hence
\[
\|R_+\|_{\rm HS}^2\le2916A,\qquad
|L_J|\le\frac{13}4S_J,\qquad
\boxed{\|L\|_{\rm HS}^2\le6084A.}
\tag{F21}
\]
The constants are \((9/4)^2\cdot24^2=2916\) and \((13/4)^2\cdot24^2=6084\). These are full tensor norms, including every repeated observation index. A=0 is included without division.

For the actual Gaussian observations \(dO_i=Z_i\,dt+dB_i\), define
\(V_m(t)=\operatorname{Var}(E[m\mid O(t)])\). The normalized posterior is the true source ratio \(E[m e^{h\cdot Z}]/E[e^{h\cdot Z}]\); its denominator is retained in peer CH's cumulant hierarchy. The independently reviewed CH14 gives
\[
V_m''''(0)\le\|L\|_{\rm HS}^2+192A\le6276A.
\tag{F22}
\]
Thus the initial fourth Taylor coefficient is at most \(6276A/24\). This is an upper bound on the derivative, not a bound on its absolute value or a Taylor remainder. CH's initial cubic term and the actual normalizer remain intact. The general positive-time posterior is not a zero-field pair ferromagnet, so (F1) cannot be applied to it without a new argument.

### 5.1. The sharper matching corollary of the already proved clock comparison

The prefreeze current-source intake described below supplied a separate stronger premise. The complete defect-unit `signed-energy-product.md`, equations (2)–(16), proves the normalized comparison
\[
|U_{4,K}(i,j,k,l)|\le-U_{4,J}(i,j,k,l),\qquad J\ge|K|,
\tag{F23}
\]
including repeated arguments. This author read and checked the full finite-group proof: the matched-parity cover has two preimages per vertex; the cosine sum/difference products become parity-class squares; inversion kills the odd-difference terms; expansion in the nonnegative coefficients J+K and J−K retains the strictly positive mixed clock partition denominator; the two-Ising clock bijection has interaction factor two and charge-four expectation \(-U_4/2\). This is the existing clock theorem, not a new monotonicity proof. It is also the exact input used by peer QL4.

For fixed formal source positions a,b and four remaining positions \(J=(i,j,k,l)\), differentiate U4 in the normalized tilt \(e^{h\sigma_a\sigma_b}\). If a and b are physically distinct, (F23) gives the right derivative at zero at most zero; a missing edge is allowed to start at coupling zero. If their physical sites coincide, the tilt is constant and the derivative is zero. The formal product-cumulant identity, obtained before identifying sites, gives
\[
0\ge\left.\frac d{dh}U_{4,h}(J)\right|_{h=0}
=U_6(a,b,J)+\sum_{p\in J}
 \left[G_{ap}U_4(b,J\setminus p)
       +G_{bp}U_4(a,J\setminus p)\right].
\tag{F24}
\]
There are eight product terms, with coefficient one. This is the two separately labelled source-leg version of the inherited TD14 identity; its validity does not require distinct physical labels.

Fix \(M_0=\{ab,ij,kl\}\). For p in one of the observation pairs, let p′ denote its partner and let q,q′ be the opposite pair. The standard four-point bound, including all repeated patterns, gives both
\(-U_4(b,p',q,q')\le2G_{bq}G_{p'q'}\) and
\(-U_4(b,p',q,q')\le2G_{bq'}G_{p'q}\).
Average these two bounds. Do the same with a in place of b. Multiplication by the nonnegative first pair factors in (F24) yields sixteen formal products. Each avoiding matching occurs exactly twice, according to whether its source-a edge or its source-b edge was selected as the first pair. Thus
\[
\boxed{\quad U_6(x_1,\ldots,x_6)
\le 2\sum_{M\cap M_0=\varnothing}C_M.\quad}
\tag{F25}
\]
No comparison between the old twelve-term single-forbidden-edge majorant and the eight-term sum is used. The failed majorant comparison in the earlier cycle checkpoint is compatible with (F25). Likewise (F25) does not claim nonnegativity of every constant-2 fixed-total-current coefficient: the unresolved coefficientwise route was stronger than the physical inequality proved here.

The constant 2 cannot be lowered in this general statement with repeated formal labels: for one Rademacher spin repeated six times, \(U_6=16\), all eight matching products equal one, and equality holds. The repeated cumulant is the sixth cumulant of that spin, not its first or second moment. This sharpness calculation is analytic, not a new program execution.

The clock premise already gives \(R\le0\) for the nonnegative rank-one source direction, so its strongest immediate initial-tensor application is the published QL bound \(|L|\le2S\), \(\|L\|^2\le2304A\), \(V_m''''(0)\le2496A\). Substituting the new sharp matching corollary into the weaker 9/4 argument is unnecessary for those constants. The increments are kept separate: (F8)–(F12) give a self-contained three-charge alternative, while (F24)–(F25) are an explicit fixed-matching organization of an already available clock input.

## 6. Critical free state, complete Gaussian source, and remaining gap

First fix finite source support, six labels where needed, finite observation set I and admissible strengths for the limiting critical free-state correlation. Pass through increasing finite zero-field free boxes at the actual fixed critical coupling. The moments converge locally. Entrywise \(0\le G_\Lambda\le G\) gives entrywise \(0\le M_\Lambda\le M\). Since these matrices are symmetric and entrywise nonnegative, for each real v,
\(v^TM_\Lambda v\le |v|^TM|v|\le\|v\|^2\).
Each \(M_\Lambda\) is already a covariance matrix. Thus the same fixed strengths remain admissible, without asserting a false Loewner comparison between the two covariance matrices. C stays positive and all finite moment formulas, source contractions and tensor inequalities pass to the actual critical free state.

At that state, next fix any nonnegative summable source w and truncate it. The spin sums converge uniformly with error at most the omitted \(\ell^1\) tail. Consequently C, all finitely observed F values, two-source cumulants, L,P,R,S and A converge, while C stays bounded away from zero. This restores the complete source. In particular one may fix R and use the complete Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) before considering a sequence of R or observation windows. No uniform restoration rate is invoked. At the fixed complete source and finite window, the actual bounded source observable makes the inherited Gaussian derivatives well defined. Equivalently the initial tensors are their finite moment formulas.

The constants in (F21)–(F22) do not depend on the graph, source size, observation size or critical scale. This does not justify exchanging an increasing window with a positive-time expansion: the next remainder is still experiment dependent. The sparse-erasure fourth coefficient also contains a Gram projection correction beyond this initial connected Gaussian tensor, as recorded in the earlier four-point checkpoint. No control of that correction, no summable hierarchy and no fixed positive interval \(V_m(t)\le Kt^2A\) are claimed here. The original three-dimensional non-Gaussian conformal scaling-limit problem remains unresolved.

## 7. Attribution and execution scope

The primary mechanism is Sylvester's three-replica odd Fourier representation and local charge sign; the exact peer SI source and full review are retained. This author read those complete peer texts, and does not claim an independent full reading of Sylvester's PDF. The argument above is self-contained for the additional charged inequality it uses. The published peer CH and TD manuscripts and their reviews were read completely and captured at fixed commit `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. The larger constant in (F21) is an alternative pairing-based estimate for their initial tensor target, not a claim that the older snapshot describes the latest frontier.

The prefreeze current-source check uses fixed commit `ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a`. The complete peer 3.3.1 `initial-allocation-source-tensor.md` (QL1–QL12), its complete P26 review, and the complete defect-unit clock main proof were read. The clock proof (2)–(16) was reconstructed for its use in (F23)–(F25); its later signed-state/current corollaries were read but are not adopted here. Its separate review was not read in this task. QL supplies M4 through that normalized fourth-clock comparison and then composes the same TD/CH algebra to obtain 2304A and 2496A. The stronger published composition is credited as such; it is not a premise of (F1)–(F22). The CJN restricted auxiliary-lemma obstruction does not refute the unrestricted theorem or the separate clock argument.

At the same fixed main commit, the complete peer 3.3.6 `batch10-positive-thermal-response.md` (PT1–PT26) was read. Its actual-response upper bound has an extra \(\operatorname{Tr}M^2\) term; its connected spectator example disproves an \(A\)-budget only for its specified intermediate single-leg upper tensor. Its signed flattening example refutes a Gram shortcut. Neither is an actual response or fixed critical-model counterexample. The present eight-matching bound is different from that single-leg majorant and retains two source-ended chains. No independent review of the new PT or QL manuscripts is being counted by this source-comparison task.

The general-graph (9/4) argument, source contraction and the subsequent clock-based fixed-matching organization (F24)–(F25) were developed by transport_review. Root assigned the direction, received formula announcements and supplied the new published-source paths for the prefreeze check, but supplied no step of these pairing deductions before freeze. new_unit_intake separately developed a stronger constant-2 result on finite trees, including an any-eight-matchings conclusion; author-side discussion and that tree result are not premises or independent review votes here. The tree theorem's any-eight formulation is distinct from the general fixed-reference assertion (F25). No global novelty claim beyond the checked source scope is made.

No mathematical program was run to derive or verify (F1)–(F25). The earlier F6 current-coloring exploratory branch has exactly one preserved execution: all 3^9 edge-copy colorings of one fixed nine-edge K3,3 total multigraph. Its code, full output and ledger are retained with their original frozen bytes in the exploration archive. That one coefficient calibration is neither a full physical-model check nor evidence for the general proof above. Identity hashing, copying and line counts are not mathematical tests. All earlier SP/T3 zero-program records remain unchanged historical facts.
