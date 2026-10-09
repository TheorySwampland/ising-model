> Publication status — Ising 3.3.3 batch 129: QBT-v2 adopted after one complete independent root review and the sole author's full review acceptance. One v1 A1 source/scope correction is resolved, with zero unresolved findings or mathematical repairs. The immutable v2 text below preserves its historical pending-review status; both v1 originals and the exact seven-part inverse amendment remain archived.

# Operator-sensitive proper-Q root tails and loss-weighted terminal transport

Ising 3.3.3. Sole new-proof author: /root/review_native_initial_cost (NI). Author candidate v2, pending completion of the same independent nonauthor review. The original non-Gaussian conformal-limit problem remains OPEN. Root requested a bounded improvement of QOM but supplied no formula, proof step or mathematical repair. After v1's complete pair freeze, root's review identified one necessary published-scope/credit correction A1 concerning Ising 3.3.4 B42 RUI. This v2 changes only the explanatory scope and attribution; QBT1–19 and their mathematical proofs remain unchanged. Both v1 objects remain immutable.

QOM's actual replica-color law permits a sharper use of the Gaussian bilinear comparison than its trace-only moment bound. Retaining the operator norm gives a two-regime tail for the original proper-Q root mass. Its application here is an explicit B,f bound on root-mass-squared times the actual terminal ordinary variance loss. Independently published RUI5–6 already prove square uniform integrability and all fixed 2<p<3 moments on each fixed H_A, without a deficit-collapse assumption. The existing SQ lies in one such fixed H_A by SB6–12 and IM-H. Thus the rate below is only this spectral method's quantitative sufficient contract, not the first payment of SQ square UI or basic terminal weighted-L2 vanishing.

## 1. Finite objects and the original law

Let G be the spin covariance matrix of a finite loopless free zero-field ferromagnetic Ising graph with finite nonnegative pair couplings; zero couplings are absent. Disconnected graphs are allowed. Let w be a nonzero nonnegative source. Define
\[
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad
 F_i=\sum_jG_{ij}w_j,\quad f=\max_iF_i,\quad
 c=EX^4/V^2,\quad B=\sum_{i,j}w_iw_jG_{ij}^2 .
 \tag{QBT1}
\]
The onsite terms imply V,f,B>0, and 1<=c<=3.

Use exactly the original four-mark proper-Q law:
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}
                  {cV^2},\qquad
 (n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,\varnothing}.
 \tag{QBT2}
\]
All marks are ordered physical occurrences, including repetitions. Only parity boundaries are reduced by XOR. A sector with zero g has zero prior weight and is not divided by. The union component K_a uses every edge of positive total integer current, including positive even edges and singleton roots. Write M_a=sum_(i in K_a)w_i and similarly for the other physical roots. Put M_w=M_a+M_b; overlap is counted twice. No five-mark switched law, FK law, independent extra current or resampled source is introduced.

Let
\[
 K=G^{1/2}\operatorname{diag}(w)G^{1/2}.
 \tag{QBT3}
\]
It is positive semidefinite, including when G is singular. Its nonzero eigenvalues are those of S=diag(sqrt(w))Gdiag(sqrt(w)), its squared Hilbert–Schmidt norm is B, and
\[
 \|K\|_{\rm op}\le f,\qquad \operatorname{Tr}K^2=B.
 \tag{QBT4}
\]
To check the first bound, restrict S to positive source coordinates and use the strictly positive vector v_i=sqrt(w_i). Then (Sv)_i=sqrt(w_i)F_i<=f v_i. The symmetric nonnegative-entry Schur bound gives ||S||op<=f. Coordinates of zero weight and zero eigenvalues contribute nothing. No inverse covariance or M-matrix assertion is used.

## 2. A spectral exponential bound in the genuine replica-color law

Color each complete total-current component with an independent fair sign epsilon_C and set eta_i=epsilon_(K_i), Z_w=sum_iw_i eta_i. QOM's exact identity is
\[
 E_QE_\epsilon h(\eta)
 =\frac{E_{\sigma,\sigma'}[X(\sigma)^4h(\sigma\sigma')]}{cV^2},
 \tag{QBT5}
\]
where sigma,sigma' are independent spins of the original finite model and the product is coordinatewise. This is an equality only after the full original four-mark summation. Its nonnegative X^4 tilt is a genuine probability; it does not identify either spin copy with a field conditioned on the sampled current record.

For clarity the identity's mechanism is unchanged: condition on the complete total integer current N, color its support components, and test a physical character eta_A. The color expectation is the indicator that A has even parity in every component. The distinguishable-copy allocation count gives g(S)P^(S,0)(that event)=g(A)g(S triangle A). Summing the four ordered marks with the original w coefficients gives X^4 on the first spin copy. Characters span the finite spin functions. Isolated components, canceled marks and factorial current weights are retained exactly as in QOM.

For t>=0, conditional Jensen over all colors except that of K_a gives
\[
 \cosh(tM_a)\le E_\epsilon\cosh(tZ_w).
 \tag{QBT6}
\]
This remains true if some components have zero w mass. It is a statement about the auxiliary component colors, not a new conditional spin law.

Under the unweighted product spin law put Z=sum_i w_i sigma_i sigma'_i. Let g,g' be independent centered Gaussian vectors of covariance G. The repeated-label Ising Wick majorant from QOM gives, for every integer n>=0,
\[
 E Z^{2n}\le E\Big(\sum_iw_i g_i g'_i\Big)^{2n}.
 \tag{QBT7}
\]
Indeed both expansions have nonnegative w coefficients; each Ising 2n-point correlation is nonnegative and at most its Wick pairing sum, and the product spin expectation is its square. No inequality for arbitrary signed spin coefficients is asserted.

The Gaussian bilinear form has the law sum_j kappa_j U_jV_j with independent standard Gaussian vectors. Conditioning first on U and integrating V, then integrating the independent U coordinates, gives
\[
 E\cosh(sZ)\le
 \prod_j(1-s^2\kappa_j^2)^{-1/2}
 =\det(I-s^2K^2)^{-1/2},\qquad 0<=s<1/f.
 \tag{QBT8}
\]
The first inequality follows by the nonnegative even-power series and QBT7. The determinant identity is a finite Gaussian integral, valid with zero eigenvalues and singular covariance. Its domain is guaranteed by QBT4. This is the classical Gaussian bilinear calculation, not a new Gaussian theorem.

By QBT5–6, Cauchy–Schwarz, EX^8<=105V^4, and cosh(tZ)^2<=cosh(2tZ),
\[
 E_Q\cosh(tM_a)
 \le\frac{\sqrt{105}}c\det(I-4t^2K^2)^{-1/4}
 \le\frac{\sqrt{105}}c
       \exp\!\left\{\frac{t^2B}{1-4t^2f^2}\right\},
 \qquad 0<=t<1/(2f).
 \tag{QBT9}
\]
The last inequality uses -log(1-u)<=u/(1-u_max) termwise. All sums are finite here. In particular, the denominator contains the actual spectral scale f, not sqrt(B). Since exp(tM)<=2cosh(tM), for 0<=t<=1/(4f),
\[
 E_Qe^{tM_a}\le \frac{2\sqrt{105}}c e^{2t^2B}
 \le21e^{2t^2B}.
 \tag{QBT10}
\]
The factor 21 is intentional; this is not a centered moment-generating bound with value one at zero.

## 3. Two-regime tails and loss-weighted squares

Apply exponential Markov with t=min{u/(4B),1/(4f)}. If u<=B/f, its exponent is at most -u^2/(8B). If u>=B/f, it is at most -u/(8f). Therefore, for every u>=0,
\[
 Q(M_a>=u)\le
 \min\left\{1,\ 21\exp\!\left[-\frac18
                  \min\!\left\{\frac{u^2}{B},\frac uf\right\}\right]\right\}.
 \tag{QBT11}
\]
This is an upper tail at two different scales. It does not itself make M_a/f uniformly square integrable when B/f^2 grows.

For example, integrating this tail yields, for every real p>=1,
\[
 E_QM_a^p
 \le21\left[(8B)^{p/2}\Gamma(p/2+1)
                 +(8f)^p\Gamma(p+1)\right].
 \tag{QBT12}
\]
Here exp[-min(A,B)] is bounded by exp(-A)+exp(-B), followed by the two elementary tail integrals. This retains the sqrt(pB)+pf moment structure rather than QOM's coarser p sqrt(B) structure. The old uniform second-moment bound may still be smaller at p=2; no old estimate is withdrawn.

Extend the original Q sample by any of its actual conditional clocks/randomness. For any measurable 0<=U<=1 on that complete extension let q=E_QU. If q>0 set L_q=log(21/q). Then
\[
 \boxed{\quad
 E_Q[M_a^2U]\le512q\,[B L_q+f^2 L_q^2].
 \quad}
 \tag{QBT13}
\]
For q=0 the left side is zero and the right side is defined by its continuous value zero. No independence, predictability or finite horizon is required for U. This assertion does not say that an arbitrary cost is such a U.

Here are explicit constants. Layer cake and 0<=U<=1 give E[M_a^2U]<=int_0^infty 2u min{q,Q(M_a>u)}du. Put a=sqrt(8BL_q)+8fL_q. The integral up to a is at most q a^2<=q(16BL_q+128f^2L_q^2). By QBT11 the rest is at most
8Bq+16fq(a+8f).
The mixed term obeys 16f sqrt(8BL_q)<=8BL_q+64f^2. Since L_q>=log21>1, the total is at most q(32BL_q+448f^2L_q^2), hence QBT13. These inequalities include the q=1 endpoint.

The same bound applies to every physical root. Since (M_a+M_b)^2<=2M_a^2+2M_b^2, the right side for M_w is multiplied by four. For the mass of the union of all four marked components, domination by their fourfold sum and Cauchy–Schwarz multiply it by at most sixteen. Coincident roots do not change these estimates.

This is sharper than applying only QOM4 with one fixed higher moment. Its B term has one logarithm of 1/q rather than the squared logarithm resulting from a trace-only exponential scale. It is not a claim that every possible use or optimization of previous source results has been exhausted.

## 4. Genuine critical and full-source passage

The finite proof uses no graph-size, path-density, minimum positive weight or source-location constant. For the prescribed critical nearest-neighbor free model on Z³ first fix a finite nonnegative source and finite physical mark and observer sets. Use the already adopted CQT/FE complete marked integer-component limit in free outer boxes. At fixed source, the mass is bounded by W=sum_iw_i. The finite inequalities, the color identity if needed, and the spin moments consequently pass by the complete-record convergence and bounded convergence. Observer exhaustion then recovers the mass of the complete component.

For any fixed nonzero w>=0 in ell^1, the original four-mark source mixture converges in total variation as source cutoffs increase, with the unchanged conditional currents at each physical tuple. The mass of any fixed component changes by at most the omitted ell^1 tail. It remains at most W. Moreover B converges absolutely, and f is the supremum of the increasing rows, so the finite-source suprema converge to f. Thus QBT10–13 pass at every fixed full source. Alternatively their scalar right sides may first use the full B and f as upper bounds. There is no need to assume a bounded inverse source density or to average fixed-path constants.

One can use QBT11 with strict events and then continuity, or directly pass the exponential bound QBT10 and rederive the tail. This avoids an atom-boundary mistake in event convergence. All finite p moments at fixed w are bounded deterministically by W^p; no growing-R dominated convergence is hidden in this passage.

The resulting inequalities hold on the actual limiting proper-Q law and any chosen extension by its real conditional record kernel. No finite-box stopping-time convergence is required merely to apply QBT13 on that law. The specific terminal application below uses CQT's already established full terminal record. The proof does not assert total variation convergence of entire infinite unrooted currents.

## 5. The original Gaussian source and an actual terminal cost

Now take the complete w_R(z)=exp[-|z|^2/(2R^2)] at every fixed real R>=1. Keep lambda_R=F_R(0) and V_R unchanged. The established original Gaussian row identity gives f=lambda_R. Write
\[
 b_R=\frac{B_R}{\lambda_R^2}.
 \tag{QBT14}
\]
This b_R is a weighted overlap ratio, not an unweighted bubble, not the Binder defect, and not a newly chosen scale. On the original SQ radii, QOM17 gives b_R<=C log(2+R).

Use CQT's proper-Q nominal NS rule with its exact T: nominal completion or the prefix immediately before the target-separating query, whose answer is excluded. Let F_T be its actual queried edge set, H_T the corresponding genuine free deleted graph, and K_* the complete union of marked positive-current components. Both deletions are finite almost surely. With the original source coefficients and original V_R, put ell_J=1-V_w(J)/V_R for either J=H_T or the zero-extended vertex deletion Z³\K_*. CQT proves
\[
 0<=\ell_J<=1,\qquad
 E_Q\ell_J<=\epsilon_R,\qquad
 \epsilon_R=\min\{1,3(2\delta_R-\delta_R^2)/(3-2\delta_R)\}.
 \tag{QBT15}
\]
Here delta_R=(3V_R^2-EX_R^4)/(2V_R^2), c_R=3-2delta_R. In particular this is the proper-Q terminal ordinary loss, not a completed P response, and not a lower bound on either loss or delta.

For epsilon_R>0 put L_R=log(21/epsilon_R). The functions q log(21/q) and q log^2(21/q) increase on 0<q<=1, so QBT13 with U=ell_J gives the genuine weighted-cost bound
\[
 \boxed{\quad
 E_{Q_R}\!\left[(M_a/\lambda_R)^2\ell_J\right]
 \le512\epsilon_R\,[b_RL_R+L_R^2].
 \quad}
 \tag{QBT16}
\]
The M_w version has factor four. If epsilon_R=0, both sides are zero. This uses the same root/current/mark/terminal sample throughout. It does not replace the actual source law by its replica marginal after conditioning on the record.

There is also an exact transport interpretation using CQT's source-adapted fresh-spin kernel. Draw the actual complete Q record first, then couple a fresh original spin sigma with a fresh genuine free spin tau_J on its actual deletion. Conditional on that record, E[(X(sigma)-X(tau_J))^2]=V_R ell_J; the upper marginal is the original spin law independent of the record. Hence
\[
 E\!\left[(M_a/\lambda_R)^2
       \left|\frac{X(\sigma)-X(\tau_J)}{\sqrt{V_R}}\right|^2\right]
 =E_Q[(M_a/\lambda_R)^2\ell_J].
 \tag{QBT17}
\]
For each deterministic signed probe |h_z|<=A w_R(z), the analogous left side with X replaced by M_h is at most A² times QBT16. One common CQT coupling serves all these dominated probes. No supremum over probes is placed inside an expectation. The lower field remains a fresh free sample and is not an original spin already conditioned on the current.

On the same SQ sequence, the right side of QBT16 is at most
\[
 C\,\delta_R\left[
    \log(2+R)\log(21/\delta_R)+\log^2(21/\delta_R)\right].
 \tag{QBT18}
\]
For small positive delta, epsilon_R is comparable to delta_R; for the remaining compact delta interval the constant can be enlarged. Therefore these actual root-weighted terminal transport errors vanish along any separately specified SQ branch satisfying
\[
 \delta_R\longrightarrow0,\qquad
 \delta_R\log(2+R)\log(21/\delta_R)\longrightarrow0.
 \tag{QBT19}
\]
The second term in QBT18 then vanishes automatically. This is a quantitative sufficient regime for an already specified actual cost, not a construction of such a branch.

To distinguish the gain from the earlier fixed-p QOM estimate alone, the numerical rate delta_R=[log(2+R)]^{-1}[log log(e^e+R)]^{-2} satisfies the rate in QBT19, while delta_R^{1-2/p}log(2+R) diverges for every fixed p>2. This compares those two sufficient rate contracts, not the actual Ising deficit and not RUI's stronger SQ moment theorem. The finite and fixed-source inequalities require no such rate or unproved critical exponent. Only the stated spectral-method consequence QBT19 uses its explicit rate hypothesis.

For the same original Q_R records on the existing SQ, RUI5–6 and its RUI23 small-event interface already control square-mass selections uniformly. In particular, with the genuine bounded loss in QBT15, they give the basic weighted-L2 vanishing whenever delta_R tends to zero on that SQ, without the additional rate in QBT19. This is the published RUI uniform-moment/UI consequence combined with the existing CQT loss cap, not a new theorem here. RUI needs one fixed H_A constant; it supplies no claim that every real scale or an arbitrary independently chosen collapse sequence belongs to that family.

## 6. What remains unpaid

The argument keeps the spectral operator scale in the genuine QOM overlap calculation. It yields an explicit finite-graph and each-real-R tail shape and loss-weighted bound, but its own estimate still pays B_R/lambda_R². The available bound for that static quantity on SQ is logarithmic. QBT11 alone therefore does not prove square UI; this limitation of the spectral estimate must not be stated as an unpaid SQ property. Published RUI has already paid square UI and every fixed 2<p<3 moment on each fixed H_A, including the existing SQ, without a delta-collapse premise. It does not pay the endpoint uniform third moment or extend that theorem to arbitrary real scales without H_A. QBT19 is sufficient for this particular explicit spectral bound, neither necessary for SQ terminal vanishing nor an extra requirement on the RUI theorem.

Neither a proper-Q mass moment nor QBT16 bounds DCI's positive capacity increment Y_R in the reverse direction. DCI's inequality remains one-way. No inverse remaining-source moment, P/Q completion exchange, later completed chi bound, current-conditioned spin identification, positive native odd certificate or positive Binder floor follows here.

QOM owns the actual X^4-tilted color identity and its moment comparison; standard switching, Wick bounds and Gaussian bilinear integration retain their source credit. The step here keeps both ||K||op and Tr K² in that same original law and integrates its tail against the genuine bounded terminal loss. CRB supplies the independently published rooted-color cubic contraction and 36+9 diagrams; RUI supplies the close-pair/separated-triple argument, quantitative square tail, subcubic moments and fixed-H_A UI, with their original Ising 3.3.4 authors and reviewers. CQT owns the real terminal deletion and its fresh-spin kernel; QVL/FE/OQ/MC credit remains inherited through its explicit source chain. SB/IM supply the Gaussian row/SQ calibration. These are use/scope readings, with zero new independent ancestor reviews.

Before v1, two bounded repository searches for proper-Q root Bernstein/exponential-overlap wording returned no results. They did not locate RUI and were not an exhaustive priority certification. The own ENTRY reading was limited to the explicitly selected root-mass/current paragraphs. For A1 the author actually read RUI244, its full review99, CRB224 and its full review119, and re-read the relevant SB/IM calibration passages. The amendment ledger fixes those exact objects and the post-v1 reading history, without backdating them into v1 or inheriting another reader's primary/source depth.

Root received no new formula or proof before the original v1 pair freeze and is this manuscript's independent reviewer, with its historical CQT authorship disclosed. A1 is root's post-freeze published-scope/credit correction, not a new mathematical proof contribution; it is recorded as one required clarification rather than a second review. The author's previous QOM authorship and CQT review are not independent review of this new QBT manuscript. No mathematical program, enumeration, simulation, received helper, shell or filesystem was used. Only self-written text/identity bookkeeping and two own-unit orphan blobs are authorized. All old objects and all paths, trees, refs and Forum remain unchanged.
