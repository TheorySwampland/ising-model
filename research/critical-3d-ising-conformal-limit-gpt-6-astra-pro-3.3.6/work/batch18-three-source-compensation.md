# B18: three-source compensation from positive pair charges

Unit: **Ising 3.3.6**. Author: **/root/b18_three_source**. Date: **2026-10-09 UTC**. Status: complete author manuscript, to be frozen with its sources and executions before complete nonauthor review. Earlier manuscripts remain unchanged.

Two different positive results are established. Every nonnegative source on at most three positions in a finite free zero-field pair ferromagnet with M-matrix overlap precision satisfies

\[
 \boxed{\mathcal E_I+\frac43D_0\le\frac73K.}
 \tag{TS1}
\]

There is also a genuine three-position class with the stronger coefficient two. If the three positive weights satisfy

\[
 w_cG_{ca}\ge\frac45w_a
 \quad\text{for all distinct source positions }c,a,
 \tag{TS2}
\]

then \(\mathcal E_I+D_0\le2K\). In particular, three equal weights satisfy this conclusion if their three pair correlations are at least \(4/5\). Observers are unrestricted, and no equality between complementary arc transmissions is assumed.

On a cactus, each statement applies to the **actual effective source** on each cycle block and passes through the exact CC residual assembly. Thus TS1 holds with arbitrarily many cycles whenever each actual effective cycle source has at most three positions. The coefficient-two result holds when every three-position effective cycle source satisfies TS2 and all remaining cycle sources have at most two positions. The two-cycle example below has six original source positions, twelve observed vertices, and strictly positive original weights, including both bridge endpoints.

For \(m\ge2\) positive source positions in any finite free zero-field pair ferromagnet satisfying the same physical M-matrix hypothesis, the same argument gives the support-dependent sufficient coefficient

\[
 \boxed{\lambda_m=\frac{m+4}{3},\qquad
 \mathcal E_I+(\lambda_m-1)D_0\le\lambda_mK.}
 \tag{TS3}
\]

This is not a coefficient uniform in the number of source positions. Neither \(7/3\) nor the threshold \(4/5\) is claimed optimal. The coefficient-two question for **all** three-position cycle sources remains open. B16's actual 256-position counterexample remains valid. These finite results do not settle the prescribed critical cubic-lattice scaling-limit proposition.

## 1. Original law and accepted inputs

Let \(H\) be a finite free zero-field Ising model with finite nonnegative pair couplings. Its source and raw quantities are

\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 C=EX^2,\quad F_i=E(X\sigma_i),\quad p_i=F_i^2,
\]
\[
 G_{ij}=E(\sigma_i\sigma_j),\quad c_{ij}=G_{ij}^2,
 \quad Q=c^{-1},\quad
 K=\frac{3C^2-EX^4}{2},
\]
\[
 D_0=\sum_iw_iF_i^3,\qquad
 \mathcal E=p^TQp,\qquad
 \mathcal D=\mathcal E-D_0,\quad
 \mathcal H=K-D_0.
 \tag{TS4}
\]

All responses use the entire original source. For a window \(I\), define \(\mathcal E_I=p_I^Tc_I^{-1}p_I\); the empty window has value zero. Full finite spin support gives full overlap support for two independent original replicas, hence every nonempty overlap covariance is SPD. Zero source is allowed in raw statements; normalization is used only for \(C>0\).

The matrix hypothesis in Sections 2–4 is

\[
 Q_{ij}\le0\qquad(i\ne j).
 \tag{TS5}
\]

The complete CQ proof and review establish TS5 on finite cacti. For another finite ferromagnet it is an explicit assumption. No TS5 assertion is made for the full critical cubic graph.

The complete B17 CM manuscript and review were read first. Their endpoint bound is the input used below. The complete CQ, CC, CB, and CF manuscripts and their complete designated reviews were then read. CQ supplies the physical precision sign and window optimization statements; CC supplies actual block sources, matching counterterms, and the finite heterogeneous GHS input specified in Section 3; CB supplies the established observer/source distinction and finite refinement boundary; CF supplies the genuine unrestricted-source failure. The new proof does not replay their numerical programs, use their source-free refinement limit as a new model, or claim a fresh primary-paper audit.

## 2. Remove the endpoint part of each geometric-mean charge

For two distinct source positions \(a,b\), put

\[
 g_{ab}=G_{ab},\qquad
 z^{ab}_i=G_{ia}G_{ib},\qquad
 \rho^{ab}=Qz^{ab}-\frac{g_{ab}}2(e_a+e_b).
 \tag{TS6}
\]

The accepted CM6–CM8 endpoint calculation gives

\[
 \boxed{\rho^{ab}\ge0.}
 \tag{TS7}
\]

To specify precisely the retained input, with \(A_{ij}=-Q_{ij}\ge0\), the two columns of \(Qc=I\) give the nonnegative sums \(Q_{ii}G_{ia}^2-\mathbf1_{i=a}\) and \(Q_{ii}G_{ib}^2-\mathbf1_{i=b}\). Weighted Cauchy–Schwarz bounds their geometric-mean sum. Away from the two endpoints this proves \((Qz^{ab})_i\ge0\). At \(a\) it gives

\[
 (Qz^{ab})_a\ge
 g_{ab}\{Q_{aa}-\sqrt{Q_{aa}(Q_{aa}-1)}\}\ge g_{ab}/2,
\]

and likewise at \(b\). No response ratio or inverse correlation is needed. This is exactly the earlier endpoint result, now with its guaranteed endpoint contribution explicitly removed. If \(g_{ab}=0\), the earlier argument gives \(z^{ab}=0\), hence \(\rho^{ab}=0\).

For any vertex \(c\), define a nonnegative moment of this reduced charge:

\[
 \begin{aligned}
 M_{ab,c}
 &:=(\rho^{ab})^Tc_{\cdot c}\\
 &=G_{ca}G_{cb}
   -\frac{g_{ab}}2(G_{ca}^2+G_{cb}^2)\ge0.
 \end{aligned}
 \tag{TS8}
\]

The equality follows from \(Qc_{\cdot c}=e_c\), symmetry of \(Q\), and TS6. The inequality follows from TS7 and \(c\ge0\). At either endpoint,

\[
 M_{ab,a}=M_{ab,b}
 =\frac12g_{ab}(1-g_{ab}^2).
 \tag{TS9}
\]

Let \(S=\{a:w_a>0\}\), and write \(m=|S|\). Expanding \(p=(Gw)^{\circ2}\), applying TS6, and collecting the endpoint terms gives the exact full-source identity

\[
 \boxed{Qp=w\circ F+
       2\sum_{\{a,b\}\subset S}w_aw_b\rho^{ab}.}
 \tag{TS10}
\]

Here \(w\circ F\) is zero off source positions. Its coordinate at \(a\) is \(w_a^2+\sum_{b\ne a}w_aw_bG_{ab}=w_aF_a\), which checks the endpoint multiplicity. Consequently

\[
 \boxed{\mathcal D
 =2\sum_{\{a,b\}\subset S}w_aw_b
        \sum_i\rho^{ab}_i
           \left(\sum_{c\in S}w_cG_{ic}\right)^2.}
 \tag{TS11}
\]

This is an exact positive decomposition of the actual precision residual. It is not a decomposition into independently prescribed block sources.

## 3. The fourth deficit with at most three distinct source labels

For each pair \(\{a,b\}\subset S\), use the coefficients

\[
 s_c^{ab}=\begin{cases}1,&c=a\text{ or }c=b,\\3,&c\in S\setminus\{a,b\}.
 \end{cases}
\]

Let \(\mathcal H_{\le3}\) denote the sum of terms in the quartic polynomial \(\mathcal H(w)\) involving at most three distinct source positions. The following is an exact identity:

\[
 \boxed{\mathcal H_{\le3}
 =2\sum_{\{a,b\}\subset S}w_aw_b
          \sum_{c\in S}s_c^{ab}w_c^2M_{ab,c}.}
 \tag{TS12}
\]

It follows directly from the original spin moments, including repeated labels. A single-position fourth power has zero coefficient in \(\mathcal H\). For a pair with correlation \(g\), the coefficients of \(w_a^3w_b\) and \(w_aw_b^3\) are \(g(1-g^2)\), and that of \(w_a^2w_b^2\) is zero, as in CM13–CM15. These are precisely TS9's contributions to TS12.

For three distinct positions, write \(x=G_{ab}\), \(y=G_{ac}\), \(z=G_{bc}\). The coefficient of \(w_a^2w_bw_c\) in \(K\) is \(12xy\). Indeed the corresponding coefficient in \(C^2\) is \(4z+8xy\), while in \(EX^4\) it is \(12z\), because \(\sigma_a^2=1\). Its coefficient in \(D_0\) is \(6xy+3z(x^2+y^2)\). Thus its coefficient in \(\mathcal H\) is

\[
 6xy-3z(x^2+y^2)=6M_{bc,a}.
 \tag{TS13}
\]

This is exactly the term in TS12 from pair \(\{b,c\}\) and its third label \(a\). Every monomial involving at most three distinct positions has now been accounted for. The factor three in \(s_c^{ab}\) is the exact physical multiplicity, not a parameter inserted to make an inequality work.

If \(m\le3\), then \(\mathcal H=\mathcal H_{\le3}\). In particular \(\mathcal H\ge0\) in the matrix class of TS5 without a further GHS premise.

For an arbitrary source, write \(\mathcal H_4=\mathcal H-\mathcal H_{\le3}\). The spin-flip pinned identity used in CC3 and CM25 gives

\[
 \mathcal H_4=-\frac12
 \sum_{\substack{i,a,b,c\in S\\\text{all four distinct}}}
 w_iw_aw_bw_c\,
 \kappa^{i+}_3(\sigma_a,\sigma_b,\sigma_c)\ge0.
 \tag{TS14}
\]

This is an ordered sum in the three unpinned occurrences. Its sign on an arbitrary finite pair ferromagnet follows from the precise finite GHS input already used and reviewed in CC: in a finite pair ferromagnet with nonnegative fields and arbitrary finite nonnegative couplings, each third spin cumulant is nonpositive, with repeated labels permitted. Conditioning on \(\sigma_i=+1\) removes that spin and adds only nonnegative fields to its neighbors; the source term at the pinned spin is constant. Thus every third cumulant occurring in TS14 is nonpositive separately. This uses the pointwise GHS statement, not an invalid inference that the nonnegativity of the whole source polynomial forces its coefficients nonnegative. The heterogeneous reduction and exact finite theorem are specified in CC Section 1 and its complete review Section 2; no new reading of the original GHS proof is claimed here.

On a positive cycle, the same sign follows without a GHS input from the fully proved kernel CM24. In cyclic order after the pin, with consecutive arc products \(A,B,C',D\),

\[
 -\kappa^{i+}_3(\sigma_a,\sigma_b,\sigma_c)
 =\frac{2BC'(AB+C'D)(1-A^2)(1-D^2)}
        {(1+ABC'D)^3}\ge0.
\]

Thus TS14 uses the same original law and source and keeps the pinned operation only as an identity for its moments. It does not replace the source law in TS4. The arbitrary-\(m\) finite-ferromagnet conclusion uses the accepted GHS input beyond the matrix calculation; the at-most-three-position conclusion needs no GHS input. For a non-Ising square-kernel matrix satisfying the algebraic hypotheses, \(\mathcal H_4\ge0\) would still be an additional premise.

## 4. An exact compensated remainder

For positive numbers \(s_c\), arbitrary real \(f_c\), and \(L_s=\sum_c1/s_c\), the elementary identity

\[
 L_s\sum_cs_cf_c^2-\left(\sum_cf_c\right)^2
 =\sum_{\{c,d\}}\frac{(s_cf_c-s_df_d)^2}{s_cs_d}
 \tag{TS15}
\]

follows by expanding both sides. For \(s_c=s_c^{ab}\),

\[
 L_s=2+\frac{m-2}{3}=\lambda_m.
\]

Apply TS15 with \(f_c=w_cG_{ic}\), multiply by \(2w_aw_b\rho_i^{ab}\), and sum over \(i\) and unordered source pairs. TS8, TS11, and TS12 give the complete remainder

\[
 \boxed{\begin{aligned}
 \lambda_m\mathcal H-\mathcal D
 ={}&\lambda_m\mathcal H_4\\
 &+2\sum_{\{a,b\}\subset S}w_aw_b
      \sum_i\rho_i^{ab}
      \sum_{\{c,d\}\subset S}
       \frac{(s_c^{ab}w_cG_{ic}
             -s_d^{ab}w_dG_{id})^2}
            {s_c^{ab}s_d^{ab}}.
 \end{aligned}}
 \tag{TS16}
\]

The convention is \(\mathcal H_4=0\) for \(m\le3\). All terms on the right are nonnegative for those sources under TS5, and for arbitrary \(m\) in the stated finite-ferromagnet matrix class by TS14. This proves TS1 and TS3 on the full vertex set. It explicitly pays the mixed monomials through squares of source contributions; it does not assert the impossible coefficientwise comparison described in CM Section 6.2.

For a nonempty proper window, partition \(c\) into \(I,J\) and put \(S_J=c_J-c_{JI}c_I^{-1}c_{IJ}>0\). Completing the inverse quadratic form gives

\[
 \mathcal E=\mathcal E_I+
 (p_J-c_{JI}c_I^{-1}p_I)^TS_J^{-1}
 (p_J-c_{JI}c_I^{-1}p_I)\ge\mathcal E_I.
 \tag{TS17}
\]

Thus every raw bound passes to arbitrary windows with the same \(D_0,K,C\). The full and empty windows use the direct conventions. A one-position source gives \(p=w_a^2c_{\cdot a}\), so \(\mathcal E=D_0=K=w_a^4\); zero source vanishes. With two positions, \(\lambda_2=2\), so this construction recovers the accepted CM bound rather than claiming it as a new theorem.

For three positions, TS16 gives \((7/3)\mathcal H-\mathcal D\ge0\) on every graph satisfying TS5. This is a sufficient coefficient, not an optimum. The underlying scalar inequality TS15 has its stated sharp constant for unrestricted three real inputs, but simultaneous attainment in the actual Ising charge terms is not established. No physical sharpness inference is made from that scalar fact.

## 5. A coefficient-two class with three actual source positions

Suppose now \(S=\{a,b,c\}\), with all three weights positive. For each observer coordinate \(i\), write \(f_d=w_dG_{id}\). Directly replacing \(\lambda_3\) by 2 in the left side of TS15 gives

\[
 2(f_a^2+f_b^2+3f_c^2)-(f_a+f_b+f_c)^2
 =(f_a-f_b)^2+f_c\{5f_c-2(f_a+f_b)\}.
 \tag{TS18}
\]

Consequently, if for every vertex \(i\) and every choice of the third source label \(c\),

\[
 \boxed{w_cG_{ic}\ge\frac25(w_aG_{ia}+w_bG_{ib}),}
 \tag{TS19}
\]

then the same charge summation gives \(2\mathcal H-\mathcal D\ge0\), hence \(\mathcal E_I+D_0\le2K\). An exact remainder is the right side of TS11 with its square replaced by the nonnegative expression in TS18. More explicitly it is \(2\sum_{\{a,b\}}w_aw_b\sum_i\rho_i^{ab}[(f_a-f_b)^2+f_c\{5f_c-2(f_a+f_b)\}]\). This condition concerns contributions from the three actual source weights to the full response, not independently specified response values.

There is a convenient sufficient test involving source positions only. Under TS5,

\[
 \boxed{G_{ic}\ge G_{ia}G_{ac}\quad\text{for all }i,a,c.}
 \tag{TS20}
\]

Here is a matrix proof, so no further correlation-inequality theorem is needed. Remove the coordinate \(a\). The covariance Schur complement \(c_{V\setminus a}-c_{\cdot a}c_{a\cdot}\) is the inverse of the principal matrix \(Q_{V\setminus a,V\setminus a}\). An SPD matrix with nonpositive off-diagonal entries has an entrywise nonnegative inverse: choose a scalar above its largest eigenvalue and use the convergent nonnegative Neumann series. Thus \(c_{ic}-c_{ia}c_{ac}\ge0\) when \(i,c\ne a\). All entries of \(G\) are nonnegative, so taking square roots proves TS20. Repeated-coordinate cases are direct equalities or the bound \(G_{ij}\le1\).

Apply TS20 in the form \(G_{ic}\ge G_{ca}G_{ia}\). Under TS2,

\[
 w_cG_{ic}\ge\frac45w_aG_{ia},\qquad
 w_cG_{ic}\ge\frac45w_bG_{ib}.
\]

Averaging proves TS19. Therefore TS2 is sufficient for the coefficient-two conclusion on every window. For equal positive weights, it reduces to \(\min\{G_{ab},G_{ac},G_{bc}\}\ge4/5\). The numerical threshold is sufficient and not claimed necessary or sharp. Neither TS19 nor TS2 is asserted for all three-position sources.

## 6. Actual cactus assembly and normalization

On a finite cactus, delete the edges of a cycle block \(B\). The component attached to its vertex \(i\) is \(T_i^B\), including \(i\). Its actual effective coefficient is

\[
 v_i^B=\sum_{x\in T_i^B}w_xG_H(i,x)\ge0.
 \tag{TS21}
\]

This is the accepted CC source projection. Each exterior component has a spin-flip-invariant partition factor at its single attachment sign, and its conditional source mean is proportional to that sign. The marginal on \(B\) is its isolated cycle law, and its source with weights \(v_i^B\) gives exactly the original response \(F_i\) on \(B\). Its full source law and variance need not equal those of \(X\).

The complete CC result gives

\[
 \mathcal D=\sum_B\mathcal D_B,\qquad
 \mathcal H=\sum_B\mathcal H_B.
 \tag{TS22}
\]

Both sums include bridge blocks. The raw quantities \(\mathcal E,K,D_0\) each have the same subtraction \(\sum_i(d_i-1)F_i^4\); in particular \(\sum_{B\ni i}v_i^B=w_i+(d_i-1)F_i\). The subtractions cancel in TS22. No independently selected block response is glued.

Bridge blocks have \(\mathcal D_B\le2\mathcal H_B\) and \(\mathcal H_B\ge0\), by the accepted CC edge remainder. A cycle with zero or one effective source has zero residual. A cycle with at most three effective source positions obeys \(\mathcal D_B\le(7/3)\mathcal H_B\). Summing TS22 and then using TS17 proves TS1 on every cactus with that effective-source condition, independently of its number of cycles, original source positions, or observers.

More generally, if the effective support sizes are at most \(M\ge2\), TS3 gives the common coefficient \((M+4)/3\). If each cycle has at most two effective source positions or has exactly three satisfying the ordered test TS2 in its isolated block law, every block has coefficient two, and

\[
 \boxed{\mathcal E_I+D_0\le2K}
 \tag{TS23}
\]

holds on the actual cactus. Source-free components contribute zero. An isolated vertex has \(K=\mathcal E=D_0=w_i^4\). Disconnected components add in raw variables before normalization.

For a nonzero original source, divide by its one original \(C^2\), and put \(\delta=K/C^2\). The accepted CQ charge theorem identifies the window energy with the signed linear, nonnegative linear, admissible diagonal, and obstacle optima. Every common sufficient coefficient \(\lambda\) above therefore yields

\[
 \boxed{\mathcal O(c_I,p_I/C)=\mathcal E_I/C^2
 \le\lambda\delta-(\lambda-1)D_0/C^2.}
 \tag{TS24}
\]

The retained term uses the original complete source. It is not truncated to the observer window or divided by a block variance.

## 7. Two fixed original-law certificates

The first exact program was executed after TS16 with \(m=3\) had been derived, before the coefficient-two class of Section 5 was established. It checks unequal effective weights on two five-cycles sharing vertex 0. The ordered tangents are

\[
 (0,1,2,3,4,0):\ (2/3,1/2,3/5,2/5,3/4),
\]
\[
 (0,5,6,7,8,0):\ (3/7,4/5,2/3,1/3,1/2),
\]

and the original weights are \(w_0=1,w_1=2,w_3=1,w_6=3,w_8=2\), with all others zero. The actual effective support is \(\{0,1,3\}\) on the left and \(\{0,6,8\}\) on the right. The program enumerates all 512 original states and the 32 states of each isolated block, using \(\prod_e(1+t_e\sigma_u\sigma_v)\) as the positive unnormalized original law. It checks TS8, TS10–TS13, every summand of TS15–TS16, the three matching articulation subtractions, and a window \(\{2,4,5,7\}\) omitting every original source position.

Its exact full sufficient-coefficient remainder is positive, approximately 177.35410670447658; the window remainder is approximately 849.0812808207058. The two blocks' required residual ratios are approximately 1.6476287118196649 and 1.769847354589119. Their coefficient-two remainders are also positive. This example is not a coefficient-two counterexample and supplies no optimality claim. It checks the unequal-weight three-source identity that TS2 does not automatically cover.

The second example checks the additional risk in the stronger result: actual compatibility of two three-source blocks with positive original weights. Take two six-cycles, all tangents \(t=4/5\), with source positions \(\{0,2,4\}\) and \(\{6,8,10\}\), and connect vertices 0 and 6 by one bridge of tangent \(r=1/4\). In each isolated cycle the three source-pair correlations are

\[
 g=\frac{t^2+t^4}{1+t^6}
   =\frac{16400}{19721}>\frac45.
\]

Put original weight 1 at \(2,4,8,10\), original weight

\[
 s=\frac{1-2rg}{1+r}
  =\frac{4-2g}{5}
  =\frac{46084}{98605}>0
\]

at both 0 and 6, and zero at the other six vertices. Let \(u=s+2g>0\). The actual fold from the other cycle into its attachment is \(ru\), so

\[
 \boxed{s+ru=1.}
 \tag{TS25}
\]

Thus each cycle's effective source is exactly three equal weights 1. The bridge's two effective weights are \(u,u\). This calculation includes the original positive attachment weights and does not impose incompatible constant responses on directly glued cycles. Each cycle satisfies TS2. Every original vertex is observed in the full certificate, so there are six marked vertices on each active cycle; the older source-plus-observer three-port representation does not supply this example.

The new second program enumerates the 4096 original twelve-spin states, each 64-state cycle, and the four-state bridge. It checks the actual source fold, all matching responses and counterterms, TS18–TS19 at every block vertex, and the positive edge remainder. Its exact values have decimal displays

\[
 2K-\mathcal E-D_0\simeq6.2956726030438395,
\]
\[
 2K_B-\mathcal E_B-D_{0,B}\simeq0.5911288653647949
 \quad\text{on each cycle},
\]
\[
 2K_{\rm bridge}-\mathcal E_{\rm bridge}-D_{0,\rm bridge}
 \simeq5.11341487231425.
\]

Their sum is the full remainder exactly. The source-free observation window \(\{1,3,5,7,9,11\}\) has retained remainder approximately 17.19834371754338. All signs and identities are decided by rational arithmetic; no decimal is a proof input.

The two executed programs, their complete JSON outputs, and their first-invocation logs are saved under `check/batch18-three-source-*`. The second program imports the first program's fraction and enumeration helpers but does not invoke its nine-spin main. There were exactly two successful mathematical executions, each on its first invocation. No earlier checker, graph scan, symbolic parameter campaign, numerical optimizer, or continuum approximation was executed. The [execution history](../input/batch18-three-source-execution-history.json) preserves commands, identities, complete standard output, success status, and the exact original-law scopes.

## 8. What remains unresolved and why the weaker constant was retained

The general three-position coefficient-two question has not been settled. To isolate the missing part, with source weights \(\alpha,\beta,\gamma\) at \(a,b,c\), correlations \(x=G_{ab},y=G_{ac},z=G_{bc}\), and \(Z_{ab}=G_{\cdot a}G_{\cdot b}\), the coefficient of \(\alpha^2\beta\gamma\) in the retained quartic \(2K-\mathcal E-D_0\) is

\[
 14xy-3z(x^2+y^2)-8\langle Z_{ab},Z_{ac}\rangle_Q.
 \tag{TS26}
\]

The two-position parts have the accepted nonnegative CM remainders after cross-monomial compensation. The three mixed terms need not be paid one by one. The new TS16 sums their compensation with the exact multiplicity in TS13, giving \(7/3\). The extra response condition TS19 makes the coefficient-two summation nonnegative, but is only sufficient. For three positions without that condition, the exact residual at coefficient two is still the sum displayed after TS19, and its summands need not have a fixed sign. No sign of their full weighted sum is claimed.

The formal scalar reason that the direct proof stops at \(7/3\) is visible without a scan. For \(s=(1,1,3)\), TS15 has constant \(7/3\); at \(f=(1,1,1/3)\) equality holds, while the coefficient-two version TS18 is negative. These unrestricted scalar inputs are not asserted to realize simultaneous physical Ising responses and charges. This is a failure of that pointwise proof route outside TS19, not a physical counterexample.

The arbitrary-source TS3 likewise keeps an explicit dependence on support count. It does not provide the uniform compensated constant left open after CF, and its cactus corollary requires a common bound on the actual effective cycle supports. B16's 256-position physical failure is untouched. No new source or observer condition is silently transferred from the represented CT classes.

## 9. Source, contribution, and exact adoption boundary

The complete root AGENTS.md, own ENTRY.md, input/problem.md, and input/README.md were read; AGENTS2.md was not read. The complete CM main and review and the complete CQ, CC, CB, and CF source pairs were read from their actual local bytes. An initially truncated CM aggregate was recovered by complete adjoining line displays; a later CQ aggregate lost its end/beginning boundary, which was separately recovered. No hidden part of a truncated display is counted as read. The [source index](../input/batch18-three-source-source-index.json) embeds all fourteen complete governing/dependency bodies, their byte counts, LF counts, SHA-256 and Git-blob identities, actual reading ranges, and exact uses.

The parent supplied the current unit publication `21277f0b6d197d5035ccc7b6703dc06f89cfd48e` and root's frozen repository intake `21ef5526a928359cec59b66170d99004c56966b8`. This branch used the read-only local mirror and performed no separate remote fetch or publication. The exact local source bytes, rather than an inferred branch tip, are archived. Complete ancestor reading is not a new independent review vote on those ancestors.

Root assigned the actual multi-source compensation problem and supplied no charge decomposition, coefficient, response condition, source weights, or new model. TS8–TS26, initially with the arbitrary-support conclusion restricted to cycles or the explicit premise \(\mathcal H_4\ge0\), were derived in this branch before being reported. After that complete first draft and both exact computations, but before the author freeze, root observed that the already accepted pointwise GHS input pays \(\mathcal H_4\ge0\) in the general finite-ferromagnet matrix class. Section 3 checks that proposed extension against the complete CC source and review and credits it here as root's formation input. Root therefore does not count as a nonparticipant reviewer of this manuscript. The reduced charge itself is explicitly built from CM's already proved endpoint bound. No independent novelty is claimed for that bound, the weighted square identity, the M-matrix Schur argument, the GHS sign, or the inherited CC assembly.

Only new `batch18-three-source-*` files in this unit and temporary scratch records were written. No old proof, governing instruction, navigation file, other unit, or remote state was changed. The complete manuscript and companion identities are bound by [the author freeze](../input/batch18-three-source-author-freeze.json). A distinct nonparticipating author must review the complete frozen manuscript, including the support-dependent and sufficient-condition claims, before adoption.

In field-theory terms, the new decomposition pays the precision excess of the squared source response with a retained local source insertion and the original connected fourth response. It controls actual sources with three effective positions on a loop and gives one stronger balanced class. It neither proves an unrestricted many-loop estimate on the cubic graph nor identifies a positive critical fourth amplitude. The prescribed critical free state, fixed pure-power normalization, full mesh convergence, all Schwartz mixed moments, non-Gaussianity, complete OS axioms, clustering, and full admissible Möbius covariance remain open.
