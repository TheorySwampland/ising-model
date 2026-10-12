# Ordinary spin potentials on the actual current support: a valid source bound with an unaffordable cost

Ising 3.3.1. Author: /root/peer_audit_c. 2026-10-12 UTC.
New author candidate; complete independent noncontributor review has not yet been requested. Root assigned the original plane challenger only. It supplied no formula, parameter choice, proof or repair for this candidate. Earlier authorship and reviews remain separate.

**Outcome.** A positive-edge refinement of the actual two-current component admits an exact ordinary-spin representation. It gives a source-activity upper bound using inverse plane potentials on that same positive-edge graph. This could have paid PS16 through a same-reference entropy bound. It does not: under the original bulk law, the sum of these ordinary-spin potentials is exponentially small, and the resulting positive logarithmic budget is at least order R on every retained sector of nonvanishing original mass. This includes the original PS polynomial-box dense sector for sufficiently large fixed L.

The result concerns an explicitly specified attempted upper bound. It gives no lower bound for the actual fine-count KL, no decay of the original current connection, and no solution of O1–O5. Every original source, exterior factor, integer occupation, second current, count and overflow bin is retained.

## 1. Original target and the edge refinement

Use PS1–4, at the original selected integer radius R, fixed integer L at least 8 and sufficiently large R. The original critical coupling is beta, with t=tanh(beta). The fixed nonzero nonnegative smooth bulk profiles are supported in the blocks centered at plus and minus 3 e_1 with half-width 1. The sampled sources are u_R and v_R. Write

\[
 \Pi=\{0\}\times[-LR,LR]^2,\quad p=1_\Pi,\quad
 C_{uv}=E M_{u_R}M_{v_R},\quad V_p=E M_p^2,\quad
 s_u=\sum_xu_R(x),\quad s_v=\sum_xv_R(x).
 \tag{SV1}
\]

All lattice intersections and selected scales have the PS convention. Under Q_uv, the ordered marks (a,b) have weight u_R(a)v_R(b)G(a,b)/C_uv, followed by the original independent full currents of boundaries (a triangle b, empty). Q_p retains its original ordered plane pairs, including diagonal marked roots, and its own normalizer V_p.

Let S be the complete component of the first mark in the positive support of n_1+n_2. Its entire zero edge boundary is retained. Refine S by

\[
 F=\{e\in E(S):n_1(e)+n_2(e)>0\}.
 \tag{SV2}
\]

The finite graph (S,F) is connected, but F need not contain every induced edge of S. This is a common refinement of the two original component laws; no first-current parity or integer record is identified between the two source laws. All integer magnitudes are summed exactly.

For P=S intersect Pi and M=|P|, keep

\[
 q_k=Q_p(M=k),\qquad
 \mu_N(k)=Q_{uv}(M=k,\mathsf D,S\subset\Lambda_N),\qquad
 m_N=\sum_{k\ge1}\mu_N(k)\le1 .
 \tag{SV3}
\]

Here D is the original induced-graph dense test. It is not a condition on degrees in F. The bins are exactly PS3/CB, including the full overflow bin, and the reference remains the unconditioned q. Denote the original weighted within-bin KL of mu_N by R(mu_N). PS proves that, for its deterministic N_R comparable to R^4, the original target is equivalent to R(mu_N_R)=o(J_R), where J_R=log(1/delta_R), at each fixed L. The equivalence itself is not an entropy payment.

## 2. Exact ordinary-spin representation on the occupied edges

For fixed connected (S,F), let W_F(a,b) be the unnormalized two-current activity with those marked sources and with positive union exactly F. Put T=partial F, the set of vertices of odd degree in the simple edge set F. In this section only, g_F(A) denotes the ordinary zero-field free Ising correlation E_F sigma_A on vertex set S with precisely the edges F, all at coupling beta. This is an analytic finite-graph device, not a replacement for either original current law.

The connected color count CS5–6, with all integer occupations summed, gives

\[
 W_F(a,b)
 =2^{1-|S|}
   \sum_{\substack{\eta\subset F\\\partial\eta=a\triangle b}}
       O^{|\eta|}E^{|F|-|\eta|},
 \qquad E=\cosh(2\beta)-1,\quad O=\sinh(2\beta).
 \tag{SV4}
\]

Here eta is the odd total-current edge set; positive even edges have weight E, and odd edges weight O. Complementing eta inside F gives boundary T triangle a triangle b and E/O=t. If Z_F is the normalized ordinary spin partition function, its high-temperature expansion therefore yields

\[
 \boxed{\quad
 W_F(a,b)=c_F\,g_F(T\triangle a\triangle b),\qquad
 c_F=2^{1-|S|}(2\sinh\beta)^{|F|}Z_F>0 .
 \quad}
 \tag{SV5}
\]

Indeed the high-temperature polynomial for boundary A is Z_F g_F(A)/cosh(beta)^{|F|}, and O/cosh(beta)=2sinh(beta). This proves every factor in SV5, including repeated labels and the singleton convention. On a connected positive-coupling F, all correlations of even vertex sets are strictly positive, as one T-join in the finite high-temperature expansion shows.

Define A_uv(F) and A_p(F) by the original ordered source sums of W_F. In a genuine finite free outer graph H containing the full collar of S, their exact probabilities are

\[
 Q_{uv,H}(S,F)=\frac{A_{uv}(F)}{C_{uv,H}}
                    \frac{Z_{H\setminus S}^{\,2}}{Z_H^2},
 \qquad
 Q_{p,H}(S,F)=\frac{A_p(F)}{V_{p,H}}
                    \frac{Z_{H\setminus S}^{\,2}}{Z_H^2}.
 \tag{SV6}
\]

Both exterior currents remain arbitrary vacuum currents with the original exterior weight. The zero occupations on E(S) minus F and the crossing boundary are part of the event. Passing each fixed record first gives the same refined original-state law. Summing over F recovers precisely PVC54–55 and PS15–16; no infinite partition functions are divided.

## 3. A source comparison without a bare inverse parity insertion

We use the standard ordinary-spin GKS inequality g_F(A triangle B) >= g_F(A)g_F(B). Its needed finite proof follows directly from the same allocation count. For a fixed total multigraph with source boundary A triangle B, the number of labelled-copy allocations to prescribed first boundary A is either zero or
2^{number of copies minus |S| plus number of components}, according as each component meets A evenly or not. The first boundary A triangle B is always feasible. Summing the same nonnegative factorial weights proves Z_A Z_B <= Z_(A triangle B) Z_empty. Division by Z_empty squared gives the stated inequality. Isolated vertices and overlapping source labels are included.

For any a,b,z,z' in S, apply it first with A=T triangle a triangle b and B=a triangle b triangle z triangle z', and then to the two pairs (a,z),(b,z'). The result is

\[
 g_F(T\triangle z\triangle z')
 \ge g_F(T\triangle a\triangle b)\,
             g_F(a\triangle b\triangle z\triangle z')
 \ge g_F(T\triangle a\triangle b)\,G_F(a,z)G_F(b,z'),
 \tag{SV7}
\]

where G_F(x,y)=g_F(x triangle y). This remains valid with every possible repeated label.

On positive plane contact define

\[
 H_x(F)=\sum_{z\in P}G_F(x,z)>0,\qquad
 U_F=\sum_{x\in S}\frac{u_R(x)}{H_x(F)},\qquad
 V_F=\sum_{x\in S}\frac{v_R(x)}{H_x(F)}.
 \tag{SV8}
\]

Summing SV7 over every ordered plane pair gives A_p(F) >= W_F(a,b)H_a(F)H_b(F). Summing the resulting upper bound over the bulk coefficients proves

\[
 \boxed{\quad
 L_F:=\frac{V_p}{C_{uv}}\frac{A_{uv}(F)}{A_p(F)}
 \le B_R(F):=\frac{V_p}{C_{uv}}U_FV_F .
 \quad}
 \tag{SV9}
\]

This is valid on every finite connected positive-edge graph, including cyclic graphs. It is not the false factor-two comparison between four connected activities. It also does not pay the reciprocal g_F(T) separately: source-free pendant factors common to numerator and denominator must not be manufactured into a new fee.

The corresponding same-reference entropy estimate is

\[
 \boxed{\quad
 \mathcal R(\mu_N)\le \mathcal C_{R,L,N}+\frac1e,\qquad
 \mathcal C_{R,L,N}
 =E_{Q_{uv}}\!\left[
  1_{\{M>0\}}1_{\mathsf D}1_{\{S\subset\Lambda_N\}}
                \log_+B_R(F)\right].
 \quad}
 \tag{SV10}
\]

To prove this, the refined density of the numerator relative to the original Q_p is 1_D 1_(S subset Lambda_N) L_F. Conditional expectation at M=k recovers the exact PS16 density. Conditional Jensen for phi(x)=x log_+x gives its count positive entropy at most the original numerator integral of log_+L_F, hence at most C_(R,L,N) by SV9. The finite-alphabet chain rule gives R(mu_N) as signed count entropy minus signed bin entropy; the latter is at least -1/e because the reference bin masses sum to one. This proves SV10, with the original submeasure weights and every overflow count. No conditioning or truncation of q is involved.

At each fixed finite N the bound is finite: there are finitely many (S,F), and each H_x on its connected graph is positive. The original exterior weights have not been approximated by a free box of radius N.

## 4. The ordinary-spin plane potentials are exponentially small in the original law

The next estimate applies to all actual components, not just path or low-branch supports. Put

\[
 \rho=\frac{169}{250}<1,\qquad
 A_R=\{x:u_R(x)+v_R(x)>0\},\qquad
 \mathcal H_R(S,F)=\sum_{x\in A_R\cap S}H_x(F),
 \tag{SV11}
\]

with H_x=0 when P is empty. The inherited IP15 input is beta_c<13/50, at unit unordered-edge coupling. Thus

\[
             10\beta\tanh\beta<10(13/50)^2=\rho .
 \tag{SV12}
\]

No decimal critical-temperature estimate or new numerical certificate is used.

**Claim.** At the original selected scales and fixed L,

\[
 \boxed{\quad
 E_{Q_{uv}}\mathcal H_R
       \le C R^{9/2}\rho^{2R},\qquad
 Q_{uv}(\mathcal H_R>\rho^R)
       \le C R^{9/2}\rho^R .
 \quad}
 \tag{SV13}
\]

The constants may depend on the fixed profiles and coupling. In particular the proof does not use a lower-tail or density assumption on the current count.

Here is the full current estimate behind this claim. In a finite original H, let D_0 be any set of d distinct edges and write N_e=n_1(e)+n_2(e) for the two full currents. Expanding the product chooses a first-current edge subset J of D_0. Shifting each chosen edge count down by one in its chosen current, with its factorial weight, gives exactly

\[
\begin{split}
 Q_{uv,H}(N_e>0\text{ for all }e\in D_0)
 &\le E_{Q_{uv,H}}\prod_{e\in D_0}N_e\\
 &=\frac{\beta^d}{C_{uv,H}}
   \sum_{a,b}u_R(a)v_R(b)
   \sum_{J\subset D_0}
       g_H(a\triangle b\triangle\partial J)\,
       g_H(\partial(D_0\setminus J))\\
 &\le \frac{s_us_v}{C_{uv,H}}(2\beta)^d .
\end{split}
 \tag{SV14}
\]

The g_H here are ordinary multispin correlations in the full original H. Each lies in [0,1]. The actual endpoint factor G_H(a,b) cancels exactly once against the conditional first-current normalizer; the second vacuum denominator remains in the second correlation. Both source boundaries and all integer occupations are included in the identity. Edge distinctness, which will hold for a self-avoiding path, is essential for this displayed first-factorial-moment formula.

At fixed R and D_0, pass only the bounded occupation event through the existing original current-coordinate limit, and pass C_uv,H to C_uv. We do not pass the unbounded product of counts through a weak limit. Consequently

\[
 Q_{uv}(N_e>0\text{ for all }e\in D_0)
       \le \frac{s_us_v}{C_{uv}}(2\beta)^{|D_0|}.
 \tag{SV15}
\]

For each realized finite F, the ordinary high-temperature expansion gives
G_F(x,z) <= sum_(gamma:x to z in F, self-avoiding) t^{|gamma|}. To check the inequality at any positive beta, every edge set with boundary x triangle z contains such a path. Removing the path leaves a disjoint even edge set; its positive sum is bounded above by the full even partition polynomial. Summing over paths can overcount and therefore has the indicated direction. No subcriticality of the deterministic full cubic graph is assumed.

A path from A_R to the plane has length at least 2R. There are at most 6 times 5^{d-1} length-d self-avoiding paths from a specified starting vertex, even after allowing every endpoint in space. For each such path, membership in the root component F implies that all its full total-current edge counts are positive. Dropping the root-component requirement is only an upper enlargement, to which SV15 applies. Tonelli in the already constructed original state therefore gives

\[
\begin{split}
 E_{Q_{uv}}\mathcal H_R
 &\le \frac65 |A_R|\frac{s_us_v}{C_{uv}}
              \sum_{d\ge2R}(10\beta t)^d\\
 &\le C R^{9/2}\rho^{2R}.
\end{split}
 \tag{SV16}
\]

There is no additional plane-cardinality factor: each path already has its endpoint, and allowing all endpoints only enlarges the sum. The fixed smooth profiles give |A_R|<=CR^3 and s_u,s_v<=CR^3; the inherited original selected-source bound is C_uv>=cR^{9/2}. These give the R^{9/2} prefactor. The strict gap in SV12 sums the series. Markov's inequality proves the second SV13 assertion.

## 5. The proposed logarithmic budget is large on actual retained mass

Small sampled profile coefficients must not be silently bounded below. Define instead

\[
 U_0(S)=\sum_{x\in S}u_R(x),\qquad
 V_0(S)=\sum_{x\in S}v_R(x).
 \tag{SV17}
\]

The actual ordered endpoints belong to their complete component. Hence U_0(S)V_0(S) >= u_R(a)v_R(b) in the original experiment. Its endpoint distribution and G(a,b)<=1 imply, for every epsilon>0,

\[
\begin{split}
 Q_{uv}(U_0(S)V_0(S)<\epsilon)
 &\le\frac1{C_{uv}}
       \sum_{a,b:\,u_R(a)v_R(b)<\epsilon}
                      u_R(a)v_R(b)G(a,b)\\
 &\le C R^{3/2}\epsilon .
\end{split}
 \tag{SV18}
\]

The last inequality uses at most CR^6 nonzero source pairs and C_uv>=cR^{9/2}. It remains valid for profiles which vanish to high order at their support boundary.

Take epsilon=rho^{R/2}, and combine SV13 and SV18. Outside an event of probability at most

\[
 e_R=C\left(R^{9/2}\rho^R+R^{3/2}\rho^{R/2}\right)\longrightarrow0,
 \tag{SV19}
\]

we have H_R<=rho^R and U_0V_0>=rho^{R/2}. On positive contact all relevant H_x are strictly positive and at most H_R. Therefore

\[
 B_R(F)\ge
 \frac{V_p}{C_{uv}}\frac{U_0(S)V_0(S)}{\mathcal H_R^2}
 \ge c_LR^{-4}\rho^{-3R/2}.
 \tag{SV20}
\]

For the last bound, V_p>=|Pi|>=c_LR^2 by diagonal terms and GKS, while C_uv<=s_us_v<=CR^6. These are the original normalizers. Let lambda=log(1/rho)>0. For all sufficiently large R at this fixed L, the last member of SV20 is at least exp(lambda R). Since the original numerator gate is bounded by one, its mass in the exceptional event is at most e_R, regardless of the correlation of that event with density, count or spatial success. Thus

\[
 \boxed{\quad
 \mathcal C_{R,L,N}\ge
       \lambda R\,(m_N-e_R)_+ .
 \quad}
 \tag{SV21}
\]

This bound is valid for every finite N. No event has been made typical by changing the numerator or conditioning the reference.

For the actual PS cutoff N_R, the old bulk localization gives Q_uv(M=0)<=C/L, LB21a gives Q_uv(D^c)->0, and PS11 gives Q_uv(S not subset Lambda_N_R)<=CR^{-3}. Consequently

\[
 \liminf_{R\to\infty}m_{N_R}\ge1-C/L,\qquad
 \liminf_{R\to\infty}\frac{\mathcal C_{R,L,N_R}}R
       \ge\lambda(1-C/L)_+ .
 \tag{SV22}
\]

All these limits run along the original selected scales. For any sufficiently large fixed L, the right side is positive. There is no L(R). On a stipulated collapse branch, the already recorded HE/SM bound
J_R<=3 log R/2+C shows that this particular budget is not o(J_R); indeed its ratio to J_R diverges for those fixed L.

## 6. Precise failure boundary and possible compensation

SV9–10 constitute a valid attempted source-activity/entropy estimate, and SV13 and SV21–22 determine its actual cost. Its failure is not inferred from a rare tree atom, a generic finite counterexample, the number of capped records, or an unproved positive macroscopic event. The low-potential probability estimate holds in the original bulk mixture on all complete supports. The final retained mass statement uses exactly the already proved PS/LB localization and dense-complement results.

There are two essential distinctions. First, the secondary spins with covariance G_F have their own coupling beta on the realized positive edges. The actual current component still connects its bulk endpoints. Exponential smallness of G_F across that connected graph says nothing contrary about that current connection, and does not identify G_F with the original G or any original deleted-domain physical observer.

Second, SV21 is a lower bound on an upper-bound budget, not on R(mu_N). Source activities can have compensating factors, and averaging them over fixed counts before taking the logarithm can lose substantial information. The positive logarithmic majorant SV10 does not retain that compensation. A proposed comparison of bin-normalized potentials, or a cancellation of its order-R term between count and bin averages, would itself require a new estimate under the same original q and mu_N. None is established here. PS16 therefore remains the exact unpaid interface.

An earlier exploratory bound separated a bare reciprocal g_F(T). It was discarded before this manuscript because common source-free pendant factors can cancel exactly; their size would create an artificial obstruction. SV7–9 compare the source insertions directly and avoid that error. The actual small-potential estimate, not the discarded parity-factor budget, supports the present outcome.

The spatial record cutoff is used only after the original critical state has been constructed at each fixed R,L. Every finite-volume current identity and each fixed occupation cylinder first passes with its own source normalizer. The path sum in SV16 is then a nonnegative countable sum inside that original law. The selected-radius limit follows at fixed L, and L can be taken large only afterward. No growing outer-volume entropy limit, cap-kernel substitution, whole-overflow omission or new all-real-radius claim is used.

## 7. Sources, overlap and roles

The accompanying author-source-ledger.json records exact objects, fixed repository refs, fresh full or partial readings, and the completed PS reception chain. The operative imports are the PS original target and polynomial cutoff; PVC53–55 and its complete corresponding review for the original component law and fixed-source passage; CS5–6 and its complete review for the connected allocation convention; IP1/IP15 and the complete IP proof and review for the original source normalization and beta_c<13/50; LB21a and its complete proof and review for the dense-complement probability; and CB's finite-alphabet entropy identity. SM supplies the existing sublogarithmic target and selected lower bound on delta_R.

LM's full tree comparison and review, SM's full source-move audit, and RL's full original proof and review were read for de-duplication and law boundaries. They do not already pay the present original count variation. IP/LB count actual induced path or low-branch support families; the paths in SV16 instead expand a secondary spin correlation on every actual positive-edge component, with the original full-current edge-event probabilities retained. No actual component is restricted to a path.

A bounded title/text search also led to a full reading of the old loop-corrected binary-gap note. Its overlap-spin law, transformed couplings and global loop factor are different objects. It is not a premise here and no independent review for it is invented. The source ledger does not claim a repository-wide priority audit, a fresh primary FSS reading, or a rerun of IP's exact certificate. The already reviewed rational critical-coupling input is adopted at its recorded scope.

Only this new scratch candidate and its own bookkeeping are written. Root gave the research scope only; no other agent contributed the new derivation. The author's old FCB/BCV authorship and earlier independent reviews, including IC/LGR, remain their own history and confer no vote on this candidate. No new or unfinished b candidate, other unfrozen work or AGENTS2 was read. Published canonical and peer sources were read only in the ledger's actual ranges; none was modified. Forum was not accessed, and no received script or mathematical program was executed. Python is used only through uv run --offline for text, byte, path, hash and clock bookkeeping.
