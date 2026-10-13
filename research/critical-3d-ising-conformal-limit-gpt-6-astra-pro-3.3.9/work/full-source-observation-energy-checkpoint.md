# Full-source observation energy: bounded analytic checkpoint

Ising 3.3.9; /root/repeated_sector_bounds; 2026-10-13 UTC.
Status: a privately formed bounded route check, now recorded for exact scope. Zero new adopted theorem, zero review vote, no closure of the original fourth-tensor budget.
Root supplied the remaining actual-observation target after SCT reception, not formulas or a repair. No future reviewer has been selected; no other branch's forming proof was read or consulted.
This file does not modify SCT, ROT, TCI, RNI, MOP or their frozen chains. The elementary source-response calculation below is not asserted novel or promoted into a publication candidate.

## 1. Exact original variables

Keep SCT1–5's original finite free zero-field Ising ferromagnet, finite couplings, full nonnegative X=sum_x w_x sigma_x, adapted q>=0, observed I={q_i>0}, s_i=sqrt(q_i)sigma_i, and explicit whole-observed-space cap ||A||=rho<=1.
Unobserved source terms remain in X. The actual observation is O_t=t s+B_t and its actual innovation is W_t. At h_i=sqrt(q_i)O_i(t), set
\[
 \xi=E_hX,\quad v=\operatorname{Var}_h(X),\quad
 r_i=\operatorname{Cov}_h(X,s_i),\quad
 C_{ij}=\operatorname{Cov}_h(s_i,s_j),
\]
\[
 H_{ij}=\kappa_{3,h}(X,s_i,s_j),\quad
 K_{ijl}=\kappa_{3,h}(s_i,s_j,s_l),\quad
 Q_{ijl}=\kappa_{4,h}(X,s_i,s_j,s_l).
 \tag{E1}
\]
Here Q is a tensor symbol in this checkpoint, not the original component probability Q_k. The desired moving tensor is -Q and has the same squared norm.
Use V=E_0 X^2 and f_i=r_i(0)=sqrt(q_i)F_i. Zero-field spin flip gives xi(0)=0 and H(0)=0.
The full initial denominator remains
\[
 T_0=\sum_{ijl}|Q_{ijl}(0)|^2
 =4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2 .
 \tag{E2}
\]
It is not replaced by V, ||f||² or a diagonal source budget. With no active root, retain the old raw-zero convention.

## 2. Source-response dynamics and lower-order actual energy

Posterior expectations of fixed finite spin observables are martingales. Expanding covariance and central third cumulant under that rule gives
\[
 d\xi=r\cdot dW,\qquad
 dr_i=\sum_l H_{il}\,dW_l-(Cr)_i\,dt ,
 \tag{E3}
\]
\[
 dH_{ij}=\sum_l Q_{ijl}\,dW_l
 -\left[(CH+HC)_{ij}+\sum_l K_{ijl}r_l\right]dt .
 \tag{E4}
\]
One can verify the drift in E4 by expanding the three centered factors: the three pairings between one covariance and the remaining third cumulant are respectively CH, HC and the displayed K contraction with r. The last term is not a multiple of H in general.
Every source sum is performed before forming r, H and Q, so all cross-source terms are retained. All observation sums are ordered and include repetitions.
For each fixed finite model all the relevant cumulants and coefficients are bounded over real h; on every finite time interval the stochastic integrals have zero expectation. The bound used for this justification is not a common dimension-independent budget.

The usual conditional-variance identity and the first two equations give
\[
 E\int_0^T\|r_t\|^2dt=V-Ev_T ,
\]
\[
 E\int_0^T\|H_t\|_{\rm HS}^2dt
 =E\|r_T\|^2-\|f\|^2+2E\int_0^T r_t^{\mathsf T}C_t r_t\,dt .
 \tag{E5}
\]
These are exact actual-law identities, not frozen-current Jensen bounds.
The covariance block of (X,s) is PSD. Since 0<=C<=rho Id, Cauchy–Schwarz for that block gives ||r||²<=rho v.
Consequently the right side of E5 is bounded by
\[
 2\rho V-\rho Ev_T-\|f\|^2\le2\rho V-\|f\|^2 .
 \tag{E6}
\]
Separately, the inherited all-real entrywise comparison gives 0<=r_i<=f_i. It makes the terminal difference in E5 nonpositive and yields
\[
 E\int_0^T\|H_t\|^2dt
 \le2\rho E\int_0^T\|r_t\|^2dt
 \le2\rho\min\{T\|f\|^2,V\}.
 \tag{E7}
\]
These are elementary lower-order actual-energy bounds. They are stated here as part of the route calculation, with no claim to have exhaustively located all prior occurrences.
In a fixed finite model, the entire observed spin pattern is asymptotically learned since O_t/t tends to s. Bounded conditional expectations then give r_t->0 and H_t->0. In particular E5 has a legitimate nonnegative limit for its H² integral. No infinite graph or scale limit is involved.

## 3. The fourth-tensor step and the exact remaining term

Applying Ito to the complete H norm in E4 gives
\[
 \frac d{dt}E\|H_t\|^2
 =E\|Q_t\|^2
 -4E\,\operatorname{tr}(H_t C_t H_t)
 -2E\sum_{ijl}H_{ij,t}K_{ijl,t}r_{l,t}.
 \tag{E8}
\]
Thus, for every finite T,
\[
 \begin{split}
 E\int_0^T\|Q_t\|^2dt
 ={}&E\|H_T\|^2
 +4E\int_0^T\operatorname{tr}(H_tC_tH_t)\,dt\\
 &+2E\int_0^T\langle H_t,K_t[r_t]\rangle_{\rm HS}\,dt .
 \end{split}
 \tag{E9}
\]
The terminal H(0) term is zero by spin flip. No sign is assigned to the final integral.
The middle term is nonnegative and at most 4rho times the lower-order E5 integral. E6/E7 therefore give absolute source-variance costs for this particular part.
Those costs divided by T0 still contain V/T0 or ||f||²/T0. This checkpoint supplies no scale-uniform control of either ratio, and it does not claim they are required obstructions to the actual budget.

When every source site is observed, put theta_i=w_i/sqrt(q_i). Then r=C theta and H=K[theta], so the remaining contraction reads
\[
 \langle K[\theta],K[C\theta]\rangle
 =\theta^{\mathsf T}(K^*K)\,C\theta .
 \tag{E10}
\]
Both K^*K and C are PSD, but they need not commute. Separate PSD statements therefore do not bound this scalar above by rho ||K[theta]||², and do not give its sign.
There is no claim here that a genuine finite Ising counterexample to such an averaged inequality has been constructed. E10 only identifies the missing algebraic justification.
With unobserved source sites, E9 remains valid directly and no theta at a zero-rate site is introduced.
A Cauchy–Schwarz/Young estimate would insert the further actual fee E integral ||K[r]||²; that fee is not E5, not a prior-current moment, and is not paid by changing its name.
Nor does pointwise comparison 0<=C_ij<=A_ij by itself compare K, H or Q to their zero-field values.

## 4. Original-law and sector boundaries

By the unchanged RP identity, -Q_k=2f_k E_{Q_k}[R_C² H_C], with the old moving record H_C; this H_C is different from the source third-cumulant H in E1.
Squaring those original component means preserves the original Pi0 with once g/full T0 and the same common-output inverse p_t^-3. E9 uses the same actual observation, so there is no substitute law or source sampling.
E9 retains the full tensor. One may mask out ROT's repeated-observation sector and SCT's source-collision sector only with their exact disjoint/overlapping rules; this checkpoint has not paid the remaining four-distinct source sum or its signed cross.
No new positive-time M1 estimate, full signed cumulative estimate, positive retained fraction, infinite-law passage or original conformal-limit result follows.

## 5. Actual source reading and formation boundary

The following are this phase's actual read depths, beyond separately preserved historical author/source readings:
- SCT main1–170, return895fd3: exact experiment, tensor normalization and row calculation.
- MOP main50–155, return2656e6: original moving root operator and the actual scope of its spectral bound.
- RP main175–210, returnd6b874: scalar root cancellation; it was not multiplied by a matrix mark.
- RNI main35–160, return2af901: actual root response, bounded drift and logarithmic curvature, not a new full tensor theorem.
- Bounded text navigation over the named frozen SCT/RP/MOP/RSM/VMA/RNI/TSD/CGMI bodies, returns08176f and7fec8b. This is not a full read of those bodies.
A filename-only query6d5e84 located possible old source-response files; their semantic bodies were not opened by that query.
The basic filtering covariance dynamics have earlier RDE/TSD/SCT provenance. The present source contraction is a direct manual calculation; no worldwide or whole-repository novelty assertion is made.
No new external theorem was adopted in this checkpoint. The old DSS all-real covariance comparison remains at its already recorded finite scope; no fresh whole-paper review is claimed.
The peer batch70/71 publication notice arrived during formation. Root stated it would handle navigation; neither those new proof bodies nor root's forming source notes are used here.
No other author's forming proof or review was opened, and no forming equations were sent to a potential reviewer or the independent source-split route.
Only self-written text/identity administration is used. No mathematical program, simulation, enumeration, CAS, received checker or AGENTS2 reading occurs.

## 6. Honest bounded-stage outcome

The calculation isolates a genuine complete actual energy hierarchy, but the lower-order payment and E9 do not yet improve the original relative fourth-tensor bound.
This checkpoint is therefore not offered as a new paid theorem or submitted for a complete mathematical review. It records the exact unsuccessful closure point so that the same lower-order calculation is not repeatedly promoted as a solution.
A useful next inequality would have to control the complete E9 terminal and signed contraction relative to T0, or exploit their cancellation before bounding them. Merely imposing that remaining inequality is not a result.
All older frozen objects remain byte-identical. A companion administrative freeze binds this text and the exact existing source identities; it is not a review ticket or parent adoption.

