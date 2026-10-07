# Targeted independent stress check: critical collision occupation

Ising 3.3.1. Reviewer: survey_stress, not an author of OC. This is the requested bounded check of the current experiment, sharper localization, fixed-source comparison and asymptotic scope; it supplements the separate full OC review. No repository file was changed and no numerical test was run.

**Pass on the requested risks; no correction requested.** The proof establishes a lower bound for the conditional occupation of the entire union component in the stated original self-source two-current experiment. With the free outer limit taken first, this occupation exceeds the ordinary bubble by a diverging factor. Its product-seed ceiling does not bound the true standardized fourth deficit, intersections, pivotal counts, or the ordinary-fold certificate.

## Frozen object and reading boundary

The complete author manuscript [critical-collision-occupation-budget.md](critical-collision-occupation-budget.md) was read: 12,855 bytes, SHA256 `7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9`, Git blob `c63824888ac55f4063728e43da1e10a592d3295f`. These identities were recomputed.

The canonical peer `work/current-localization.md` was read completely from `current-localization-173-source.md`: 12,496 bytes, SHA256 `1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243`, blob `6474e76899df1989d1ba200a30d3453a69f452e6`, at commit `1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a`. I rederived the source-set switch and parity argument needed for its sharper inequality. I did not claim a new full audit of its separate peer review or all historical dependencies.

I reopened PC2 in own `positive-source-clock-and-defect-adoption.md`, blob `3571a9631fc76917a80bf74ad92fb48e89237c91`, and the MS all-scale cube/exhaustion bounds, blob `7561d5417e1bf8fe1140139ada40ab6290694c3d`. Their inherited cone triangle inequality and actual infrared/susceptibility inputs retain their previous proof boundary. For method scope I also read the positive-packet budget and occupation sections of the cached peer `packet-amplification-budget.md`, blob `26ec1d30f2ff4909b7597374ba3ad48a12b0ace0`; none of that note's additional thermal or tree conclusions is needed to prove OC.

The [Duminil-Copin–Lis–Qian primary PDF](https://www.ihes.fr/~duminil/publi/2021XORII.pdf), Section 3.2, Lemma 3.3 and its proof, were opened directly. The source addition is restricted to the target set. The current-localization application uses the target {a,z} and the first-current source set a triangle z, which satisfies that requirement. Its same-graph cluster factorization and GKS argument uses no planar geometry or unrestricted double-current association.

## 1. What the current conditioning actually means

The endpoint probability in OC2 sums to one because its normalizer is exactly V_(n,R) squared. It samples two independent *pairs* with weights f_a f_b G_ab/V; it does not sample four independent site laws. Given those marks, the two currents have source sets ab and cd, each interpreted modulo two. No auxiliary vacuum currents are added, although a source set may itself be empty when marks coincide.

On E4 the statistic N_Omega counts every hub vertex in the union component of a. It includes the source arms and all other vertices in that component. It is not the overlap of the two individual source clusters or a count of pivotal sites. The physical marks remain present in E4 even when they cancel from the parity source sets.

The repeated-label convention is consistent with the exact fourth-current identity. For example, when all four labels equal x, E4 is certain, G_xx squared is one, and the pointwise deficit is K4(x,x,x,x)=2. More generally, counting occurrences in the component of a distinguished mark yields the same odd count 1 or 3 after parity cancellation; it does not erase coincident physical marks.

Consequently the normalizers are exactly

\[
 D_n=2V_n^2 Q_n(E_4),\qquad
 V_n^2E_{Q_n}[\mathbf1_{E_4}N_\Omega]
       =\sum_{z\in\Omega}\mathcal T_{n,z},
\]

and hence D_n C_n=2 sum_z T_(n,z), with no missing factor two. All conditioning events are positive for the stated nonzero finite source: diagonal source terms alone give D_n>0.

## 2. The sharper localization is applicable, including coincidences

The switch transfers bz on the all-connected event, changing (ab,cd) to (az,bcdz). In the new ensemble the first current connects a to z, or that connection is automatic if a=z. Thus the five-mark event reduces to the connection of the four physical marks b,c,d,z. The primary source-monotonicity input is applied only with target {a,z}. In both compared ensembles, even parity for the second current's source set bcdz makes the sum of the three marked connection indicators equal to 1+2 times that four-mark event. This remains true with repeated occurrences. There is no appeal to full positive association of currents.

After the exact four independently weighted source sums, the distinguished leg factors as F_n(z), while the remaining three source sums give L_n(z). Thus the first inequality is precisely

\[
 \mathcal T_{n,z}\ge\tfrac12F_n(z)L_n(z).
\]

The rooted GHS identity, with pinned and repeated cases treated in the canonical proof, gives L_n(z)>=2F_n(z)^3. This yields the weaker product seed but does not replace the sharper bound in the occupation argument. The latter retains the original fourth kernel, which is essential when the unknown deficit is divided out.

## 3. Fixed R exhaustion and cancellation of the scalar deficit

At each fixed R the source and hub sums are finite. Local moment convergence gives the limits of D_n, F_n and L_n, with D_R>0 from nonnegative fourth kernel and its diagonal value. Therefore

\[
 \liminf_n C_{n,R}\ge
      D_R^{-1}\sum_{z\in\Omega_R}F_R(z)L_R(z).
\]

This passage identifies no infinite-current connection event. It needs neither convergence of C_n nor monotonicity of the fourth cumulant in the volume.

Inside the fixed positive core, translation invariance gives F_R(z)>=m chi_(rR)>=c_f chi_R. The corresponding upper potential estimate and V_R comparable to R cubed times chi_R follow from fixed dilation and the fixed support/positive cube. These facts are invoked only in the limiting original state, not uniformly near finite free boundaries.

The chosen smooth h is fixed, nonzero, supported inside Omega after scaling, and satisfies h<=1 and h<=f. PC2 gives D(h_R)>=c_(f,h) D(f_R) on a common real-scale tail. This is a scalar positive-source cumulant comparison; the Gaussian profile in its proof never replaces the endpoint law Q_n. Positivity of the kernel then gives

\[
 \sum_{\Omega_R}F_RL_R
 \ge c_f\chi_R K_4(f_R,f_R,f_R,h_R)
 \ge c_f\chi_R D(h_R)
 \ge c'_f\chi_R D_R.
\]

Cancelling D_R>0 is valid even if D_R/V_R squared tends to zero. This proves the advertised liminf_n C_(n,R)>=c_f chi_R for every sufficiently large real R. Constants can depend on the original fixed f and its chosen core. The proof does not apply unchanged to four distinct fixed disjoint profiles lacking that common core.

## 4. Bubble comparison and the exact-divisor ceiling

The infrared bound gives an inner bubble at radius M bounded by C(1+M), and the outer part is at most (C/M) chi_(AR). Fixed-dilation comparison controls chi_(AR) by C_A chi_R. Choosing M comparable to sqrt(chi_R) proves B_(AR)<=C_A sqrt(chi_R). If M>AR, the exterior part is empty; this causes no gap. Critical susceptibility divergence then proves

\[
 \liminf_n C_{n,R}/\mathcal B_{AR}
       \ge c_{f,A}\sqrt{\chi_R}\longrightarrow\infty.
\]

The quantifier order is essential: first the free outer liminf at each fixed R, then R tends to infinity. This is an actual critical-model obstruction to a uniform bubble upper bound for this exact conditional union occupation. It is not a bubble obstruction for an intersection statistic or a different source conditioning.

Finally S_R<=C R cubed chi_R to the fourth, while liminf_n C_n>=c chi_R and V_R squared>=c R to the sixth chi_R squared. Hence the normalized **product-seed certificate** with the exact occupation divisor has outer limsup at most C chi_R/R cubed<=C/R. This controls 2S_n/(C_n V_R squared), which lies below D_n/V_R squared. An upper bound on this lower certificate is not an upper bound on D/V squared. It likewise supplies no upper bound on the sharper sum F L divided by the occupation, the exact localized occupation mass, or Gamma.

The positive-packet envelope uses unit source-tuple mass and, in its cited macro-scale formulation, disjoint fixed source profiles. OC neither silently applies that envelope to the self-source case nor removes a hub-sum divisor using it. Instead OC7 is the required exact occupation identity, and OC12 shows that even its true divisor is already too large for the particular product seed to yield a nonvanishing standardized certificate. This leaves stronger numerators, different conditional statistics, and the ordinary-fold route open.
