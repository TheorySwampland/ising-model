# An isolated original-RI trajectory carrying variance-scale actual-domain leading mass

Status: new formation candidate; no independent review or publication is claimed. Unit: Ising 3.3.10. Intended own-unit path: work/isolated-ri-trajectory-leading-witness.md. Original non-Gaussian conformal scaling-limit problem remains OPEN.

This note pays a positive-probability geometric event beyond the B51 union-of-trajectories event: exactly one fresh original-RI trajectory hits the original scale box, and that complete trajectory carries a fixed positive fraction of the original Gaussian variance in the actual pre-increment pair-leading mark. It also gives an exact one-trajectory integral lower interface for full loss. It does not lower-bound the thermal covariance by the pair-leading mark, and it does not pay the subsequent within-trajectory graph-update loss.

## 1. Fixed objects and the received B51 theorem

Keep the original nearest-neighbor zero-field Ising model on E=Z^3 at beta=beta_c. For every real R, retain the complete Gaussian w_R(x)=exp(-|x|^2/(2R^2)) and the original variance

\[
 V_R=\sum_{x,y\in E}w_R(x)w_R(y)G_E(x,y)>0.
\]

For an actual retained induced domain D, use free finite-volume limits for G_D and set

\[
 V_D=\sum_{x,y\in D}w_R(x)w_R(y)G_D(x,y),\quad
 L_D=V_R-V_D,\quad
 f_D(v)=1_D(v)\sum_{x\in D}w_R(x)G_D(v,x).
 \tag{T1}
\]

No domain is replaced by a pristine graph. These sums are finite since 0<=G_D<=1 and the complete Gaussian is summable. Write chi_R=sum_x w_R(x)G_E(0,x), t=tanh(beta_c), and fix theta>0. Use the B51 constants

\[
 \begin{split}
 a&=e^{-3/2},\qquad c=3/4,\qquad
 C_w=(1+\sqrt{2\pi})^3,\qquad C_g=3\pi/16,\qquad \gamma=g(0),\\
 \epsilon_0&=\frac{a^2}{8C_w},\qquad
 B_\theta=1+\frac{8C_g}{\theta c^{1/3}}+\frac{2\gamma}{\theta c},\\
 R_0&=\max(2,\theta/\gamma,48/a^2),\qquad
 k_\theta=\frac{\theta c a^4}{768\gamma C_w},\qquad
 p_0=\frac1{4B_\theta}.
 \end{split}
 \tag{T2}
\]

Here g is the Green function of the original continuous-time nearest-neighbor walk with jump rate one per directed edge. This means g=g_discrete/6 and cap_g=6 cap_discrete; the original RI level parameter below is in this convention.

Let the entire past sigma-field F_past determine D. All assertions conditional on F_past below concern a fresh ordinary RI increment I of level u=theta/R, independent of that entire sigma-field. In particular, they are not assertions about a site queried adaptively after other information from the same increment.

Put Lambda_R=J_floor(R), where J_n={x:|x|_infinity<=n}, and define the finite set

\[
 A_D=\{v\in D\cap\Lambda_R:f_D(v)\ge a\chi_R/2\}.
\]

On L_D<=epsilon_0 V_R, B51 proves |A_D|>=cR^3. For real R>=R_0, every v in A_D has a retained neighbor. Choose one, b_v, by a fixed deterministic ordering of the six directions. Let

\[
 z^{(v)}_x=w_R(x)1_{D\setminus\{v\}}(x),\qquad
 F_D^{(v)}(x)=\sum_{y\in D}G_D(x,y)z^{(v)}_y,
\]
\[
 h_D(v)=1_{A_D}(v)\,w_R(v)F_D^{(v)}(v)F_D^{(v)}(b_v),
 \qquad S_D(I)=\sum_{v\in I}h_D(v).
 \tag{T3}
\]

Set h_D=0 away from A_D. Every factor in this mark is evaluated on D before the fresh increment. The chosen neighbor need not belong to Lambda_R, to A_D, or to the same trajectory as v. The present conclusion concerns the marked vertex v and does not assert such additional neighbor occupancy.

The precise received input is B51's base manuscript P6-P10 and susceptibility addendum A4-A8:

\[
 {\mathbb P}\big(S_D(I)\ge k_\theta V_R\mid F_{\rm past}\big)\ge p_0
 \quad\hbox{on }\{L_D\le\epsilon_0V_R\},\quad R\ge R_0.
 \tag{T4}
\]

This is an already proved conditional leading-mass event. Its scale conversion uses chi_R>=aR/(12t); no guessed critical exponent is imported here. The two precise B51 input blobs are 4d6940956d47ea2f268d013ed212f0f681ff8cd0 (200 LF) and ceadd048ba99cc054510062b102eef4d54467f93 (118 LF). This note uses their mathematical statements, without presuming a publication commit.

## 2. A box-hit Poisson count with an explicit uniform mean bound

Let W^* denote the space of original doubly infinite transient nearest-neighbor trajectories modulo time shift, and let nu be the RI trajectory intensity in the g normalization. The defining Poisson construction gives

\[
 \nu(W_K^*)=\operatorname{cap}_g(K),\qquad
 M_R:=\#\{\hbox{fresh trajectories entering }\Lambda_R\}
 \sim {\rm Poisson}(\lambda_R),\quad
 \lambda_R=u\,\operatorname{cap}_g(\Lambda_R).
 \tag{T5}
\]

The count is of whole trajectories, including repeated excursions, not of visits, excursions, or distinct vertices. Its law is unchanged upon conditioning on F_past.

For clarity, a test function gives the required upper capacity bound without any asymptotic capacity estimate. Let n=floor(R)>=1, and on Z^3 define q_n(x)=1 if |x|_infinity<=n, q_n(x)=2-|x|_infinity/n if n<|x|_infinity<2n, and q_n(x)=0 otherwise. In the present normalization the Dirichlet energy is

\[
 \mathcal E(q,q)=\sum_{\{x,y\}:x\sim y}(q(x)-q(y))^2,
\]

with each unoriented edge counted once. For any probability mu supported on J_n, Fourier Cauchy-Schwarz for the symbol ell(k)=2 sum_{j=1}^3(1-cos k_j) gives

\[
 1=\langle q_n,\mu\rangle
 \le\left(\mathcal E(q_n,q_n)
             \sum_{x,y}\mu(x)g(x-y)\mu(y)\right)^{1/2}.
\]

All integrations are legitimate: q_n and mu have finite support, and 1/ell is integrable in dimension three. Taking the infimum of the Green energy over such probability measures, then its reciprocal, proves cap_g(J_n)<=E(q_n,q_n). This is the usual capacity duality argument, written to fix the factor-six convention.

There are exactly 6(2k+1)^2 edges from J_k to its complement with the other endpoint in J_{k+1}. Only shells k=n,...,2n-1 contribute, each with squared increment 1/n^2. Therefore

\[
 \operatorname{cap}_g(J_n)
 \le\frac6{n^2}\sum_{k=n}^{2n-1}(2k+1)^2
 =56n-\frac2n\le56R.
\]

Consequently

\[
 0<\lambda_R\le\lambda_*:=56\theta.
 \tag{T6}
\]

The constant is deliberately coarse; the result needs only an explicit bound independent of R and D.

## 3. A finite-intensity Poisson extraction lemma

Let a Poisson process on a measurable type space have finite intensity measure m and total mass lambda<=lambda_*. Each type xi has a nonnegative mark X(xi). Let S be a nonnegative statistic of the process satisfying S<=sum_i X(xi_i). Suppose A>0 and P(S>=A)>=p>0. If 0<r<1, define the successful type set T={xi:X(xi)>=rA} and mu=m(T). Then

\[
 p\le \int\min(X/A,1)\,dm\le r\lambda+\mu.
 \tag{T7}
\]

Indeed, samplewise,

\[
 1_{\{S\ge A\}}\le\min(S/A,1)
 \le\min\big(\sum_iX(\xi_i)/A,1\big)
 \le\sum_i\min(X(\xi_i)/A,1).
\]

Expectation and the elementary Campbell formula yield the first integral inequality. Split the integral over T and its complement; the integrand is at most 1 on T and at most r on its complement. This proves (T7), with no boundedness or second-moment assumption on X.

If r=p/(2lambda_*)<1, (T7) gives mu>=p/2. Independent Poisson thinning then gives the exact identity and bound

\[
 {\mathbb P}(\hbox{exactly one point, and it belongs to }T)
 =e^{-\lambda}\mu\ge e^{-\lambda_*}p/2.
 \tag{T8}
\]

No event requiring an artificially large deterministic finite number of trajectories is used. The event and the successful threshold are chosen after the quantitative lower probability p and upper mean lambda_* have been fixed. This lemma is elementary Poisson calculus; its application to the actual-domain mark and explicit B51 scale is the new step.

## 4. The isolated original-RI trajectory theorem

Conditional on F_past, D and h_D are fixed. For a complete trajectory omega^* in W^*_{Lambda_R}, define its mark by distinct visited vertices:

\[
 X_D(\omega^*)=
 \sum_{v\in A_D\cap{\rm range}(\omega^*)}h_D(v).
 \tag{T9}
\]

This is a finite measurable sum. Revisits within one trajectory do not multiply a vertex's mark. Summing across different trajectories can overcount a vertex, which has precisely the useful direction

\[
 S_D(I)\le\sum_{i=1}^{M_R}X_D(\omega_i^*).
 \tag{T10}
\]

Trajectories not entering Lambda_R have zero mark. Apply (T7)-(T8) to the restriction of the original RI Poisson process to W^*_{Lambda_R}, with A=k_theta V_R and p=p_0. Define

\[
 r_\theta=\frac{p_0}{2\lambda_*}
           =\frac1{448\theta B_\theta},\qquad
 \kappa_\theta=r_\theta k_\theta
           =\frac{c a^4}{344064\gamma C_wB_\theta},
\]
\[
 T_D=\{\omega^*\in W^*_{\Lambda_R}:X_D(\omega^*)\ge
                     \kappa_\theta V_R\},\qquad
 \mu_D=u\nu(T_D).
 \tag{T11}
\]

These constants are positive and r_theta<1: theta B_theta>=8C_g/c^(1/3)>1. On the small-loss event (T4) and (T7) give

\[
 \mu_D\ge p_0/2=\frac1{8B_\theta}.
 \tag{T12}
\]

Let E_iso be the event that exactly one fresh trajectory enters Lambda_R and that trajectory lies in T_D. Then, for every real R>=R_0 and every actual past D with L_D<=epsilon_0V_R,

\[
 {\mathbb P}(E_{\rm iso}\mid F_{\rm past})
 =e^{-\lambda_R}\mu_D
 \ge\delta_\theta:=\frac{e^{-56\theta}}{8B_\theta}>0.
 \tag{T13}
\]

On E_iso the unique entering whole trajectory omega^* satisfies X_D(omega^*)>=kappa_theta V_R, and no other fresh trajectory enters Lambda_R. In fact S_D(I)=X_D(omega^*) there, because h_D is supported in that box. This proves a positive-probability single-trajectory version of the original-variance-scale leading event.

The unique trajectory can leave the box and re-enter it many times. Its finite trace in Lambda_R need not be a connected set inside that box. We do not replace it by a killed walk, by a single excursion, by an independently prescribed path, or by independent site insertions. The result allows the full original RI trajectory law. Other fresh trajectories that avoid Lambda_R are still present outside it.

## 5. An exact single-trajectory integral for actual full loss

Define the finite trace and its actual-domain deletion increment by

\[
 K_R(\omega^*)={\rm range}(\omega^*)\cap\Lambda_R,\qquad
 J_R(D,\omega^*)=V_D-V_{D\setminus K_R(\omega^*)}.
 \tag{T14}
\]

Here every V uses the same complete Gaussian restricted only to the displayed actual domain. In particular J_R includes both correlation change and the source coefficients removed by deleting K_R. It is a nonnegative full-loss increment, not a retained-source thermal response. It satisfies 0<=J_R<=V_D<=V_R.

On E_iso, K_R is a subset of the fresh occupied set I. Thus D\I is contained in D\K_R and domain monotonicity gives the pathwise inequality

\[
 V_D-V_{D\setminus I}\ge J_R(D,\omega^*).
 \tag{T15}
\]

This step remains true with all outside-box trajectories present. It uses monotonicity only for full restricted Gaussian variance. It asserts no monotonicity of retained-response differences under arbitrary background deletion.

Since the outside-box-avoiding Poisson process is unrestricted and independent of the hitting-box process, ordinary one-point Poisson integration gives the exact conditional identity

\[
 {\mathbb E}[1_{E_{\rm iso}}J_R(D,\omega^*)\mid F_{\rm past}]
 =e^{-\lambda_R}u\int_{T_D}J_R(D,\omega^*)\,\nu(d\omega^*).
 \tag{T16}
\]

The integrand is bounded and the integration set has finite nu-measure, so this formula has no integrability gap. The random variable on the left is defined as zero off E_iso. Formula (T16) retains the actual pre-increment domain and the entire original trajectory law while reducing the tested finite deletion to a single trajectory's trace.

For completeness, this gives a rigorous sufficient interface in the original two-increment construction. Take theta=alpha/2, independent I_1 and I_2 of level theta/R, D=E\I_1, and D_fin=E\(I_1 union I_2). Define the original endpoint-source loss and retained response by

\[
 Q_{\rm fin}=V_R-
 \sum_{x,y\in D_{\rm fin}}w_R(x)w_R(y)G_E(x,y),\qquad
 d_{\rm fin}=\sum_{x,y\in D_{\rm fin}}
 w_R(x)w_R(y)[G_E(x,y)-G_{D_{\rm fin}}(x,y)].
\]

Thus V_R-V_{D_fin}=Q_fin+d_fin exactly. If p_R=1-exp[-alpha/(gamma R)], the original one-point RI formula and a union bound on removed endpoints give

\[
 0\le{\mathbb E}Q_{\rm fin}\le2p_R V_R.
 \tag{T17}
\]

Let H={L_D<=epsilon_0V_R}. Full-loss monotonicity on H^c, (T15) on H, and (T16) yield

\[
 \frac{{\mathbb E}d_{\rm fin}}{V_R}
 \ge \epsilon_0{\mathbb P}(H^c)
 +{\mathbb E}\!\left[
  1_H e^{-\lambda_R}\frac{u}{V_R}
     \int_{T_D}J_R(D,\omega^*)\,\nu(d\omega^*)\right]
 -2p_R.
 \tag{T18}
\]

This is an exact-law lower interface with the existing vanishing endpoint fee. No lower bound of positive order for its integral term is proved here. Although T_D has intensity bounded below by (T12), a positive lower bound for J_R on that type set does not follow from its definition. Replacing J_R by X_D in (T18) would require an additional theorem.

## 6. What is new, what remains unpaid, and overlap control

The paid statement is (T13): the B51 variance-scale pre-increment mass can be localized to one complete original-RI trajectory, with no other fresh box-hitting trajectories, at a uniform positive conditional probability. The constants kappa_theta and delta_theta are explicit for every fixed theta>0. All R>=R_0 are real; the box radius floor(R) causes no subsequence restriction. The statistical isolation costs e^(-56theta), not an exponentially small factor in R.

The exact full-loss interface (T18) removes interference by other box-hitting trajectories from the candidate witness. It does not remove two remaining mathematical barriers: the pair-leading product can be cancelled by the connected four-point correction in the thermal covariance, and deleting even a single whole trajectory changes the graph and the adapted source along its trace. No comparison J_R>=const*X_D or a positive conditional average version is established.

The main overlap checks were performed by actually reading the following whole own-unit objects:

- B43 work/sequential-path-response-certificate.md, blob efab297d9a311f35c404aa830e2c81bc13b57b37, 377 LF. Its SPR18-SPR24 use selected finite nearest-neighbor restoration paths, exact successive graphs, and current/determinant/total-variation response certificates. Their positive macro budget remains a sufficient unpaid condition. They do not already prove (T13) for one original-RI trajectory. The trace in (T14) is not silently identified with one of those selected paths.
- B37 work/conditional-wiring-cavity-bound.md, blob 771c76d6a98d8cf99730c0db1e72f7b01924a608, 455 LF. Its actual-domain conditional FK repair bounds and source fee remain available tools. No pair-wiring or monotone-cluster-coupling identity is advertised here as a new result.
- The ladder obstruction blob b3837b09e032d1e09e440a463f844052d983225c, 206 LF, concerns a uniform comparison for arbitrary sources. Its obstruction is not promoted to a failure of the complete original Gaussian or of the original non-Gaussian target.
- B47 work/boundary-bfs-critical-thermal.md, frozen blob 64bab32332888b7395332d18c03a7eac872ca520, was personally fully received earlier. Its finite exact-cylinder/BFS event interface does not by itself pay (T13).

None of these overlap objects is a new premise for the elementary Poisson extraction. The substantive mathematical inputs are the original RI construction, the capacity normalization, standard ferromagnetic domain monotonicity, and the two B51 statements identified in Section 1. The scale and mark are not replaced by a finite-source calibration.

## 7. Formation and source-reading record

Formation writer: /root/batch44_author_recovery. Root suggested isolating a successful trajectory from the B51 event and stressed the distinction between whole trajectories, box traces, outside-box clouds, full-loss monotonicity, and retained-response comparison. This is formation-side collaboration; root and writer claim zero independent votes for this new note. The writer's earlier independent B51 reviews do not constitute an independent review of this new formation.

Actual writer reading used here:

- B51 base 200 LF: whole read at 2026-10-13 04:04:57 UTC; addendum 118 LF: whole read at 04:11:04 UTC. Their proofs were separately reconstructed in the writer's earlier frozen B51 review and addendum; no new independent vote is counted here.
- B43 35563 characters / 377 LF: complete ranges [0,14000), [14000,28000), [28000,35563) read at 04:26:03, 04:26:09, 04:26:13 UTC respectively.
- B37 43409 characters / 455 LF: complete ranges [0,14000), [14000,29000), [29000,43409) read at 04:22:03, 04:22:07, 04:22:11 UTC respectively.
- Ladder 14100 characters / 206 LF: whole read at 04:22:13 UTC. B47 frozen main was fully received earlier in this agent's recovery/documentation role; no new whole read is claimed for it in this formation.
- A.-S. Sznitman, Vacant set of random interlacements and percolation, arXiv:0704.2560v3, https://arxiv.org/pdf/0704.2560: personally read focused retrieved text on the Poisson construction (L70-L102), avoidance/capacity (L200-L219), Green/equilibrium normalization (L476-L511), weighted-network normalization (L1261-L1292), and one/two-point capacities (L1351-L1412), completed by 04:06:32 UTC in the B51 review. This is bounded primary reading, not a whole-paper read. The displayed normalization interfaces identify the standard discrete-time versus unit-conductance factor six; Section 2 above reconstructs the specific capacity upper bound needed here.
- H. Duminil-Copin and V. Tassion, arXiv:1502.03050v3, https://arxiv.org/pdf/1502.03050: earlier bounded primary reading in the B51 addendum review covered setup L0-L86, the critical finite-size discussion L565-L717, and the operative Lemma 2.7/iteration L1446-L1608, completed by 04:11:35 UTC. This note imports only the already proved B51 scale consequence, and does not claim a new proof of sharpness or a new whole-paper read.

No source author's claimed primary reading is inherited as this writer's reading. No external KS theorem or arbitrary-graph KS extension is used. No previous frozen mathematical object, review, navigation file, other unit, remote branch, or Forum post is modified by this formation. Independent review, root final reception, and publication of this candidate are all pending actual completion.
