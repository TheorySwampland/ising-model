> Publication status — Ising 3.3.3 batch 130: CMT adopted unchanged after one complete independent nonauthor review, with zero mandatory or unresolved findings, and the sole root author's full review acceptance. The immutable author's pending-review text below is retained verbatim; the review's specific prior-background exposure and all predecessor credit remain explicit.

# All-order proper-Q root moments from separated cycles

Ising 3.3.3. Sole new-proof author: /root. Author candidate, pending complete independent nonauthor review after immutable pair freeze. The original non-Gaussian conformal-limit problem remains OPEN.

The earlier 3.3.4 RUI theorem already proves squared-root-mass uniform integrability and every fixed moment between two and three on one fixed H family, in the original proper four-mark law. That result is an input and predecessor, not an unpaid target here. This note extends the same-root separation method to any odd number of observers. It retains the even alternating cycles of the two ordinary Wick pairings, controls each cycle with the truncated matrix's operator norm, and absorbs exactly repeated observers before taking expectations. The resulting assertion is every fixed finite root-mass moment on the same fixed H family. It does not extend that family to arbitrary real scales or identify any new exploration law.

## 1. The original objects and precise statement

All infinite-volume expectations are in the prescribed homogeneous critical free zero-field nearest-neighbor Ising state on Z^3. For each fixed real R>=1 retain the complete Gaussian source and its original normalizers:
\[
 w_z=e^{-|z|_2^2/(2R^2)},\quad X=\sum_z w_z\sigma_z,\quad
 G_{uv}=E\sigma_u\sigma_v,\quad F_u=\sum_vw_vG_{uv},\quad
 \lambda=F_0,\quad V=EX^2,\quad c=EX^4/V^2\in[1,3].
 \tag{CMT1}
\]
The inherited Gaussian row comparison gives F_u<=lambda, V comparable to R^3 lambda, and W=sum_z w_z comparable to R^3. Also lambda>=w_0G_00=1. The bound w_z<=1 will be used explicitly, on the original lattice and source.

Draw the same ordered four physical marks and exactly two integer currents:
\[
 Q_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}
                       {cV^2},\qquad
 (n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,\varnothing}.
 \tag{CMT2}
\]
Here g(B)=E product_(z in B) sigma_z for a finite parity set B. All physical occurrences, including coincident marks, remain in this probability. XOR is used only for current boundaries. Complete components K_z use every edge with positive total integer count, including positive even counts and singleton roots. Put M_z=sum_(u in K_z)w_u for a sampled physical root z, M_w=M_a+M_b, and Z_a=M_a/lambda, Z_w=M_w/lambda. The same component is counted twice in M_w when appropriate. No switched five-mark, pair-pair, FK or extra-vacuum law is substituted.

Fix one finite A>0. Work on exactly the inherited maximal family
\[
 \mathcal H_A=\{R\ge1:\ 
 G(d)\le
 \begin{cases}
 A\lambda_R R^{-3/2}(1+|d|_\infty)^{-3/2},& |d|_\infty\le R,\\
 A\lambda_R R^{-3},& |d|_\infty>R
 \end{cases}
 \text{ for every }d\in\mathbb Z^3\}.
 \tag{CMT3}
\]
Constants may depend on this fixed A, the fixed model and a stated moment order. They never use a radius-dependent A_R. Assertions about every R in an empty family are vacuous. SB/IM place the already existing SQ list, after its fixed initial segment, inside one such fixed family; no intersection with an independently specified collapse sequence is inferred.

**Theorem.** For every fixed odd integer n>=3 there is C_(A,n)<infinity such that, for all R in H_A and all L>=1,
\[
 E_{Q_R}[Z_a^2\mathbf1_{\{Z_a>L\}}]
 +E_{Q_R}[Z_w^2\mathbf1_{\{Z_w>L\}}]
 \le C_{A,n}\frac{[\log(eL)]^{(n-1)/2}}{L^{\,n-2}}.
 \tag{CMT4}
\]
Consequently, for every one fixed real p>=1,
\[
 \sup_{R\in\mathcal H_A} E_{Q_R} Z_w^p \le C_{A,p}<\infty .
 \tag{CMT5}
\]
The constants are not uniform as p tends to infinity. No essential-supremum or linear-in-deficit endpoint follows. The complete four-root union has the same all-fixed-order conclusion by domination by the sum of its four physical root masses.

## 2. The inherited two-visit estimate and off-diagonal close pairs

The previously proved RM10, used by RUI in precisely this law, is
\[
 Q_R\{u,v\in K_a\}
 \le \frac{9F_uF_vG_{uv}}{cV}
       +\frac{6F_u^2F_v^2}{cV^2}.
 \tag{CMT6}
\]
It includes u=v and all observer/source coincidences. Its ordinary weighted consequence is E_Q Z_a^2<=15/c and E_Q Z_w^2<=60/c, at every real scale. These are credited inputs, not consequences inferred from a different source mixture.

Fix 0<epsilon<=1 and r=epsilon R. Separate exact repetition from genuinely distinct near observers:
\[
 D_a=\sum_{u\in K_a}w_u^2\le M_a,\qquad
 P_\epsilon^\circ=\sum_{u,v}w_uw_v
 \mathbf1_{\{u,v\in K_a\}}\mathbf1_{\{0<|u-v|_\infty\le r\}}.
 \tag{CMT7}
\]
The deterministic D_a<=M_a uses w<=1. It will be absorbed pathwise; it is not estimated by an averaged lattice-diagonal error.

For completeness, the Gaussian convolution is
\[
 S_R(d)=\sum_u w_uw_{u-d}
 =e^{-|d|_2^2/(4R^2)}\sum_u e^{-|u-d/2|_2^2/R^2},
 \quad c_0R^3e^{-|d|_2^2/(4R^2)}
 \le S_R(d)\le C_0R^3e^{-|d|_2^2/(4R^2)} .
 \tag{CMT8}
\]
The one-dimensional shifted Gaussian sum bounds are uniform in its real center and real R>=1; their products give this statement. Together with F<=lambda they give the previously stated V comparable to R^3 lambda. For r>=1, the H envelope and lattice shells imply
sum_(0<|d|_infinity<=r) G(d)<=C_A lambda R^(-3/2)r^(3/2) and the number of such d is at most Cr^3. For r<1 both distinct-position sums are empty. Summing CMT6, using CMT8 and V>=cR^3lambda, therefore gives at every r=epsilon R
\[
 E_QP_\epsilon^\circ
 \le C_A\lambda^2(\epsilon^{3/2}+\epsilon^3)
 \le C_A'\lambda^2\epsilon^{3/2}.
 \tag{CMT9}
\]
For r<1 the left side is zero. There is no residual R^(-3/2) term in CMT9 because the exact diagonal was retained separately in CMT7.

We also use RUI17's truncated bubble, whose short proof fixes the scale convention:
\[
 B_R^{>r}:=\sum_{u,v:\ |u-v|_\infty>r}w_uw_vG_{uv}^2
 \le C_A\lambda^2[1+\log(1/\epsilon)].
 \tag{CMT10}
\]
Indeed inside R, CMT8 and the squared H bound leave the shell sum of (1+|d|_infinity)^(-3) over r<|d|<=R. If r>=1 this is O(1+log(R/r)); if r<1 the diagonal is excluded and it is O(1+log R)<=O(1+log(1/epsilon)). Outside R the complete Gaussian tail contributes O_A(lambda^2). This does not bound the full bubble uniformly.

## 3. Arbitrarily many separated observers in the same root component

Let n>=3 be odd and define the nonnegative separated occupation polynomial
\[
 S_\epsilon^{(n)}
 =\sum_{u_1,\ldots,u_n}\left(\prod_{j=1}^nw_{u_j}\right)
 \mathbf1_{\{u_1,\ldots,u_n\in K_a\}}
 \mathbf1_{\{|u_i-u_j|_\infty>r\ \text{for every }i<j\}}.
 \tag{CMT11}
\]
Only observer-observer separation is imposed. The four original marks are not restricted or conditioned, and an observer may coincide with an original mark.

Condition on the complete total-current components and give them independent fair colors eta. The color expectation of eta_a prod_j eta_(u_j) is the componentwise even-parity indicator, hence is either zero or one. When all observers are in K_a it equals one, because n+1 is even. Thus this color expectation dominates the occupation indicator in CMT11.

The inherited undivided switching identity, valid also for infeasible sectors on a finite graph, is g(A)P^(A,0)(every component is B-even)=g(B)g(A triangle B). Use A=(a,b,x,y) and B=(a,u_1,...,u_n), and then sum the original four marks. The separated indicator depends only on physical positions and is unchanged. Consequently
\[
 \begin{split}
 cV^2 E_Q S_\epsilon^{(n)}
 \le \sum_{a,b,x,y,u_1,\ldots,u_n}
 w_aw_bw_xw_y\left(\prod_jw_{u_j}\right)
 \mathbf1_{\rm sep}\,
 g(b\triangle x\triangle y\triangle u_1\triangle\cdots\triangle u_n)
 g(a\triangle u_1\triangle\cdots\triangle u_n).
 \end{split}
 \tag{CMT12}
\]
The parity cancellation of a in the first factor does not remove w_a. CMT12 keeps the original cV^2 normalizer and every repeated physical source label. It is not a conditional spin-law assertion.

Apply ordinary repeated-label Wick domination to the two nonnegative spin factors of orders n+3 and n+1. There are (n+2)!! n!! formal pairing products. The ordinary inequality at every finite even order is the one reconstructed in QOM; no high-order defect bound with an actual Ising spectator is used.

In the union of these two formal matchings the four positions a,b,x,y have degree one, while every observer position has degree two, with one edge of each matching. Therefore every product consists of exactly two open paths joining the four degree-one positions and some alternating even cycles supported entirely on observer positions. Formal parallel edges form a cycle of length two. There are no odd cycles. Repeated physical positions are allowed in the original independent sums; this classification is on formal positions and does not identify their indices.

## 4. Each separated even cycle costs only a truncated bubble

For a finite observer index set I define the real symmetric, entrywise nonnegative matrix
\[
 (T_{r,I})_{uv}=\sqrt{w_u}\,G_{uv}\sqrt{w_v}\,
               \mathbf1_{\{|u-v|_\infty>r\}},\qquad u,v\in I.
 \tag{CMT13}
\]
It need not be positive semidefinite. With v_u=sqrt(w_u)>0, its weighted row satisfies (T_(r,I)v)_u<=lambda v_u. For any real vector z, 2|z_uz_v|<=(v_v/v_u)z_u^2+(v_u/v_v)z_v^2. Summing against its nonnegative entries gives |z^T T_(r,I)z|<=lambda sum_u z_u^2. Hence
\[
 \|T_{r,I}\|_{\rm op}\le\lambda,\qquad
 \operatorname{Tr}T_{r,I}^{\,2m}
 \le\lambda^{2m-2}\operatorname{Tr}T_{r,I}^2
 \le\lambda^{2m-2}B_R^{>r},\qquad m\ge1.
 \tag{CMT14}
\]
The middle step applies the real spectral theorem to even powers: each real eigenvalue obeys |t|<=lambda. It does not require T_(r,I)>=0 as a quadratic form. This distinction matters because the separation mask need not preserve positive semidefiniteness.

A cycle of length 2m has one w for each formal vertex and one G for each edge. If the full separated indicator is relaxed to retain only the adjacent-observer separation along that cycle, its sum is exactly Tr T_(r,I)^(2m). Different nonadjacent formal vertices may then take the same physical value; this only adds nonnegative terms. Taking I upwards to the lattice is legitimate by nonnegative summation. CMT14 gives its full sum at most lambda^(2m-2) B_R^(>r), including the doubled-edge cycle.

For an open path with k internal observer positions, remove all separation restrictions. Its full sum P_k satisfies
\[
 P_0=V,\qquad P_k\le\lambda^k V.
 \tag{CMT15}
\]
Successive endpoint summation uses F_u<=lambda. This is CRB's open-path contraction. Each formal position has its own source weight; coincidences in their independent physical sums require no diagonal correction.

Suppose a pairing product has j cycles of lengths 2m_1,...,2m_j. The remaining observers lie in its two open paths. Remove intercomponent separation restrictions and keep only each cycle's adjacent separation. The resulting nonnegative sum factors over the formal components, and CMT14–15 bound it by
V^2 lambda^n (B_R^(>r)/lambda^2)^j.
Since n is odd, at least one observer lies in an open path, so 0<=j<=(n-1)/2. Summing the finite set of pairings, using c>=1 and CMT10, proves
\[
 E_Q S_\epsilon^{(n)}
 \le C_{A,n}\lambda^n[1+\log(1/\epsilon)]^{(n-1)/2}.
 \tag{CMT16}
\]
The even-cycle operator estimate is used before sending the separation cutoff to zero. The full untruncated bubble never has to be paid uniformly.

## 5. Exact repetitions are absorbed before the tail limit

Let N_n=binom(n,2). On each fixed current realization, an ordered observer n-tuple is either separated or has at least one pair of equal or distinct-near positions. Summing the remaining n-2 observers in that same component gives the deterministic inequality
\[
 M_a^n\le S_\epsilon^{(n)}
       +N_n M_a^{n-2}(P_\epsilon^\circ+D_a)
 \le S_\epsilon^{(n)}
       +N_n M_a^{n-2}P_\epsilon^\circ
       +N_n M_a^{n-1}.
 \tag{CMT17}
\]
This includes all repetitions, singleton roots and arbitrarily far original marks. It uses no factorization of the random close-pair mass from M_a.

On M_a>L lambda, with L>=2N_n and lambda>=1, the last term is at most M_a^n/2. Absorb it, divide by the positive M_a^(n-2), and use the threshold only in the separated term. CMT9 and CMT16 yield
\[
 E_Q[Z_a^2\mathbf1_{\{Z_a>L\}}]
 \le C_{A,n}\left\{
 \frac{[1+\log(1/\epsilon)]^{(n-1)/2}}{L^{n-2}}
                  +\epsilon^{3/2}\right\}.
 \tag{CMT18}
\]
If M_a=0 it is never in this tail. For all smaller positive L>=1, the old second moment provides a uniform bound; only a constant depending on n is needed to cover that bounded interval.

Choose
\[
 \epsilon=L^{-2(n-2)/3},\qquad
 \epsilon^{3/2}=L^{-(n-2)},\qquad
 1+\log(1/\epsilon)=1+\tfrac23(n-2)\log L.
 \tag{CMT19}
\]
This belongs to (0,1] for L>=1 and needs no relation between R and L. In particular when epsilon R<1, all distinct-near pairs are absent and CMT9 is still valid. CMT18–19 prove the single-root part of CMT4. Absorbing the exact diagonal, instead of keeping an averaged R^(-3/2) error, is what avoids a large-R/small-R restriction at this step.

For nonnegative s,t, the deterministic bound
\[
 (s+t)^2\mathbf1_{\{s+t>L\}}
 \le4s^2\mathbf1_{\{s>L/2\}}
       +4t^2\mathbf1_{\{t>L/2\}}
 \tag{CMT20}
\]
and ordered-root symmetry give the double-root tail for L>=2. For 1<=L<2 use E Z_w^2<=60. This proves CMT4 completely, including shared components. For any p>2, Tonelli gives
\[
 E Z_w^p=(p-2)\int_0^\infty
 t^{p-3}E[Z_w^2\mathbf1_{\{Z_w>t\}}]\,dt.
 \tag{CMT21}
\]
Choose one odd integer n>p in CMT4. Above one the integrand is bounded by a constant times t^(p-n-1)[log(et)]^((n-1)/2), which is integrable; below one the old second moment suffices. Orders 1<=p<=2 follow from that same second moment. This proves CMT5 without assuming the moment before applying Tonelli. All choices of n and constants are fixed before varying R.

## 6. Genuine critical limits and useful same-law consequences

The algebra underlying CMT6 and CMT12 is finite free-graph switching with factorial integer weights and ordinary Wick domination. For its infinite use fix finitely many physical source and observer positions first. The adopted FE/CQT complete marked integer-record limit transfers their component partition and the added independent fair-color kernel in free outer boxes. Infeasible finite sectors are treated by the undivided formula; positive even edges and canceled physical marks remain in the records.

Then fix R and remove the finite source and observer cutoffs. The original source mixture converges with its true four-mark normalizer; M_a, M_w and every absolute colored source sum are bounded by fixed multiples of W_R. The unnormalized expression CMT12 has the summable product majorant W_R^(n+4). Complete components at the fixed physical marks are finite almost surely, and the same true conditional current laws are used under the changing summable source prior. These facts justify the bounded/Tonelli passages exactly as in QOM, CRB and CQT. No fixed-path tilt constant is averaged over moving marks, and no full unrooted infinite-current TV is claimed.

Only after this construction do the homogeneous Gaussian row and H_A estimates vary R. The finite matrices in Section4 are cutoffs of the already constructed original critical covariance; all their row and trace bounds use that fixed R's full lambda and truncated bubble. No original H envelope is imposed on a random deleted graph. The tail cutoff is a deterministic estimate on the actual limiting law, not a uniform outer-box approximation assertion.

For CQT's unchanged proper-Q nominal exploration and its true common stop, let z_j be the queried origin and let
\[
 \mathcal A_T=\sum_{j<T}w_R(z_j).
 \quad\text{Then}\quad
 \mathcal A_T\le6(M_a+M_b),\qquad
 \sup_{R\in\mathcal H_A} E_Q(\mathcal A_T/\lambda_R)^p<\infty
 \quad\text{for every fixed }p\ge1.
 \tag{CMT22}
\]
The pathwise bound is the existing rooted-origin containment: each origin lies in K_a union K_b and each vertex has at most six incident queries. The separating answer remains excluded. This is the Gaussian weighted clock under that actual Q record. It is not a bound for its unweighted number of queries, and not a change to P completion.

More generally attach any genuine conditional extension to the same original Q record. For a measurable 0<=U<=1, q=E_QU, any s>0 and any fixed 0<alpha<1, CMT5 and Holder give
\[
 E_Q[Z_w^s U]\le C_{A,s,\alpha}\,q^{\,1-\alpha}.
 \tag{CMT23}
\]
Choose a fixed moment order p>max(s,1) with s/p<=alpha; Holder gives q^(1-s/p), which is at most q^(1-alpha) for 0<=q<=1. At q=0 both sides are zero. This is a bounded-variable estimate, not a declaration that an arbitrary history cost lies in [0,1].

Set delta_R=(3V_R^2-EX_R^4)/(2V_R^2), so 0<=delta_R<=1 and c_R=3-2delta_R. For either CQT's actual finite queried-edge deletion J=H_T or its complete four-root vertex deletion J=Z^3\K_*, the original ordinary loss ell_J=1-V_w(J)/V satisfies 0<=ell_J<=1 and
E_Q ell_J<=min{1,3(2delta_R-delta_R^2)/(3-2delta_R)}<=6delta_R.
Thus for every fixed s>0 and alpha in (0,1),
\[
 E_Q[Z_w^s\ell_J]\le C_{A,s,\alpha}\delta_R^{\,1-\alpha},
 \qquad R\in\mathcal H_A .
 \tag{CMT24}
\]
At delta_R=0 interpret the expression continuously. This extends the already paid RUI subcubic bounded-event interface to all fixed root powers and every exponent strictly below one; it does not claim the endpoint C delta_R.

For s=2, use CQT's existing source-adapted fresh-spin kernel after drawing the actual record. Conditional on it the upper marginal is the original spin law and the lower is the genuine free law on J, with exact source cost V ell_J. Therefore
\[
 E\!\left[Z_w^2
       \left|\frac{X(\sigma)-X(\tau_J)}{\sqrt V}\right|^2\right]
 =E_Q[Z_w^2\ell_J]\le C_{A,\alpha}\delta_R^{\,1-\alpha}.
 \tag{CMT25}
\]
One common coupling also bounds every fixed deterministic signed probe |h_z|<=B w_R(z), with the additional factor B^2. No supremum over probes is inside expectation, and no current-conditioned original spin is identified with this fresh upper marginal.

## 7. Credit, what changed, and the remaining original goal

RM owns the actual proper-Q two-visit bound and all-real second moment. CRB owns the rooted color contraction, formal two-open-path/even-cycle structure in the cubic case, and its explicit 36+9 static-bubble estimate. RUI owns the same-root close-pair/separated-triple method, fixed-H square uniform integrability and all 2<p<3 moments. Its exact source law and all already paid scope are retained. QOM supplies the actual four-mark color law, ordinary all-order Wick comparison and summable-source passage; its authorship and review do not become reviews of this note.

Reading NI's frozen QBT candidate made the operator scale in the overlap calculation salient. The Schur and real-spectral arguments for the separation-masked matrix are fully proved here; QBT is credited as formation context, not as an unreviewed premise or as an assertion that this masked matrix is positive semidefinite. This note's general separated-cycle contraction and pathwise diagonal absorption were formed independently by root after reading those frozen/published inputs. No reviewer received or supplied these new steps before this note's pair freeze. Earlier root CQT authorship remains disclosed; its true terminal record and fresh-spin kernel are inherited, not proved anew.

The new content is CMT14–19 for arbitrary fixed odd n, the all-fixed-order conclusion CMT5, and the explicitly stated stronger same-Q mass/weighted-clock/terminal contracts. It does not prove uniform boundedness of the full static bubble, a scale-uniform essential supremum, or a moment bound with one constant for all p. It does not assert that every real R is in a common H_A, that any independently hypothesized collapsing sequence intersects one, or that such a sequence exists.

The inverse remaining-source factors, actual completed P/Q history comparison, a mixing estimate on a lambda_R-sized window, positive native capture, a positive Binder floor, fixed-power full-real-mesh unique field and full non-Gaussian conformal/OS hierarchy remain separate obligations. Root-mass moments do not reverse DCI's Y inequality. Auxiliary component colors, original spin replicas, fresh source-adapted spins and actual NS observations retain their distinct roles.

All reasoning is written analysis. No mathematical program, enumeration, simulation, symbolic tool, received helper, shell or filesystem command was executed. Only root's own text/hash/Git administration is used for freezing this new own-unit packet; every earlier object, peer path and current repository ref remains unchanged by the freeze itself.
