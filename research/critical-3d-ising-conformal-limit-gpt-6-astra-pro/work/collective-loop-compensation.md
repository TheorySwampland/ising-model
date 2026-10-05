# Collective loop compensation survives vanishing individual bonds

Research date: 2026-10-05. Starting remote main: `319286872059f471fe97a12c9c0845bc2f5ad6b1`. Original obligation investigated: O3, through the same-positive-source comparison between augmented current clusters and the physical fourth defect. The predecessor is read-only. No original CFT obligation is completed.

This is a loop-sensitive obstruction, not a new critical-Z3 lower bound. The preceding [source-averaged current note](source-averaged-current-transfer.md) proves `delta <= A <= (1+t_max) delta` on forests and keeps the general-graph correction explicit. The forest coefficient is false on general graphs. More strongly, a homogeneous complete-graph Ising family has `t_max -> 0` while `liminf(A-delta)>0`. Thus no all-graph bound `A <= [1+epsilon(t_max)] delta`, with epsilon(t)->0, is valid. This does NOT disprove an all-graph bound with a fixed larger constant, such as two.

The Curie--Weiss quartic fluctuation law is classical. It is reconstructed here only to establish the uniform induced-subgraph partition ratio needed for the current comparison. The new project deduction concerns the augmentation compensation, not the discovery of critical mean-field magnetization. Complete graphs have growing degree and a different geometry and coupling from the target nearest-neighbor critical Z3 model.

## 1. Exact finite quantities and the unchanged source average

On a finite zero-field pair ferromagnet H=(V,E), let w>=0 be nonzero, M=sum_x w_x sigma_x, v=E M^2, D=-kappa4(M), and delta=D/(2v^2). Choose the ordered endpoints (x,y) with probability w_x w_y G_xy/v, including repeated endpoints. Given them, take an independent sourced current n1 with boundary {x} triangle {y} and a sourceless current n2; C is the FULL union component of the marked x. Denote its law by Q_w. Take C1,C2 independently with this law and define

\[
 A=P(C_1\cap C_2\ne\varnothing).
 \tag{1}
\]

The same w is used in both endpoint pairs. There is no conditioning on four distinct endpoints, typical sets, or a selected pin pattern.

For a vertex subset S, let Z0(S)=2^(-|S|) Z_spin(S), W(S)=Z0(S)^2, and v(S)=E_S(sum_(x in S) w_x sigma_x)^2 in the FREE INDUCED model. Couplings inherited from H are unchanged after deletion. Let b_w(S) be the unnormalized weight of a connected, spanning sourced-plus-sourceless current pair on S, with the same endpoint weights. Then

\[
 W(S)v(S)=\sum_{\varnothing\ne T\subseteq S}b_w(T)W(S\setminus T),
 \quad Q_w(C=S)=\frac{b_w(S)W(V\setminus S)}{W(V)v(V)}.
 \tag{2}
\]

For disjoint S,T put

\[
 R(S,T)=\frac{W(V)W(V\setminus(S\cup T))}
 {W(V\setminus S)W(V\setminus T)}\ge1.
 \tag{3}
\]

Decomposing the marked component, and then the source-weighted induced-complement variance, yields

\[
 \boxed{A-\delta
 =E_{Q_w\otimes Q_w}[\mathbf1_{C_1\cap C_2=\varnothing}(R(C_1,C_2)-1)].}
 \tag{4}
\]

For clarity, this is the preceding note's exact identity, not a new theorem of this batch. Its original inputs are the finite switching and cluster factorization in Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.11), Lemma A.1 and (A.7). Positivity in (3) follows from induced-partition log-supermodularity using GKS. The present proof neither imports CJN coupling monotonicity nor passes (2) to an infinite subset sum.

The first- and second-visit inequalities in the same primary source, Proposition A.3, give

\[
 Q_w(i\in C)=F_i^2/v,\qquad
 Q_w(i,j\in C)\le2G_{ij}F_iF_j/v,
 \quad F_i=\sum_xw_xG_{ix}.
 \tag{5}
\]

These retain diagonal labels. Their proofs are finite switching/GKS, with no dimension-four limit input. They are the only current estimates needed below.

## 2. An exact finite counterexample to the forest coefficient

Take the complete graph on ten vertices, every edge having `t=tanh K=1/10`, and w_i=1 on EVERY vertex. Exact rational computation gives

\[
 \boxed{A-\frac{11}{10}\delta>\frac1{100}>0.}
 \tag{6}
\]

Thus the forest factor `1+t_max` already fails for one finite homogeneous model and the original same-source average. The certified checker also encloses delta and A respectively in `(5821/10000,5822/10000)` and `(6557/10000,6558/10000)`. These interval displays are not floating-point sign tests: each comparison is between exact rational numbers.

Here is the complete calculation algorithm, independent of spin-count sampling or current multiplicity truncation. For a complete graph on m vertices with one FIXED t=p/q in [0,1), put e_m=m(m-1)/2, and define integer weights

\[
 z_m=\sum_{j=0}^m {m\choose j}(q+p)^{e_m-j(m-j)}(q-p)^{j(m-j)},
\]
\[
 W_m=\frac{z_m^2}{4^m(q^2-p^2)^{e_m}},\quad
 v_m=\frac{\sum_j {m\choose j}(q+p)^{e_m-j(m-j)}(q-p)^{j(m-j)}(2j-m)^2}{z_m}.
 \tag{7}
\]

Set W_0=1, v_0=0, b_0=0, and recursively

\[
 b_m=W_mv_m-\sum_{j=1}^{m-1}{m\choose j}b_jW_{m-j},\qquad
 p_{n,j}:=Q_w(|C|=j)={n\choose j}\frac{b_jW_{n-j}}{W_nv_n}.
 \tag{8}
\]

Exchangeability makes the cluster uniform among j-subsets conditional on its size. Therefore

\[
 A_n=1-\sum_{j=1}^n\sum_{l=1}^{n-j}
 p_{n,j}p_{n,l}\frac{{n-j\choose l}}{{n\choose l}}.
 \tag{9}
\]

A separate fourth-moment sum with (2j-n)^4 computes delta_n. Equations (7)--(9) are exact and use the original coupling at all m; replacing t by 1/m during the induced-subgraph calculation is a different model and invalidates (4). The checker compares this size-only recursion with the full subset recursion and, for smaller complete graphs, an independent five-state current enumeration that sums all multiplicities.

## 3. A family in which small bonds do not make the compensation small

Let H_n be the complete graph on n vertices with dimensionless edge coupling K_n=1/n, zero field, free boundary, and w_i=1. Then

\[
 \mu_n(\sigma)\propto\exp\{(M_n^2-n)/(2n)\},\quad
 M_n=\sum_{i=1}^n\sigma_i,\quad
 t_{\max,n}=\tanh(1/n)\longrightarrow0.
 \tag{10}
\]

Write chi_n=E M_n^2/n for this graph's row susceptibility, NOT the spatial chi_N of the target lattice. Let Q_n, A_n and delta_n be (1)--(5) for this exact model.

**Theorem.** There is a constant c>0, independent of n, such that

\[
 \boxed{\liminf_{n\to\infty}(A_n-\delta_n)\ge c>0.}
 \tag{11}
\]

In particular `liminf A_n/delta_n >= 1+c`, since 0<delta_n<=1. Hence no function epsilon(t)->0 can make `A <= (1+epsilon(t_max)) delta` valid for every finite pair ferromagnet and positive source. The theorem is not an assertion that A_n/delta_n diverges. A fixed-factor reverse inequality remains undecided here.

### 3.1 The induced free partition functions at deletion scale sqrt(n)

Let Z_{0,n}(m) be the empty-source current partition function on an induced m-vertex complete graph, still with coupling 1/n. The elementary Gaussian integral gives EXACTLY

\[
 Z_{0,n}(m)=e^{-m/(2n)}\sqrt{\frac n{2\pi}}
 \int_{\mathbb R}e^{-nx^2/2}\cosh(x)^m\,dx.
 \tag{12}
\]

Define, for t>=0,

\[
 F(t)=\int_{\mathbb R}e^{-y^4/12-ty^2/2}\,dy>0.
 \tag{13}
\]

For every fixed finite B, uniformly over integers 0<=k<=B sqrt(n),

\[
 \boxed{Z_{0,n}(n-k)=
 \frac{e^{-1/2}}{\sqrt{2\pi}}n^{1/4}
 [F(k/\sqrt n)+o_B(1)].}
 \tag{14}
\]

Here is a dominated-convergence proof with the deletion parameter retained. Substitute x=n^(-1/4)y in (12). For bounded y and k/sqrt(n),

`-sqrt(n)y^2/2+(n-k)log cosh(n^(-1/4)y)`
`= -y^4/12 -(k/sqrt(n))y^2/2 + o_B(1)`.

There is c0>0 with x^2/2-log cosh(x)>=c0 x^4 on |x|<=1 and >=c0 x^2 on |x|>=1. The first follows from its Taylor expansion and positivity away from zero; the second from continuity, strict positivity and its limit ratio 1/2 at infinity. Since k>=0 only decreases the exponent, the rescaled integrand is bounded by `exp[-c0 min(y^4,y^2)]`, independently of n,k. This majorant is integrable with every polynomial weight. Uniform convergence on bounded y and a uniform integrable tail prove (14). No critical-coupling retuning after deletion has occurred.

For two disjoint sets of sizes k,l, equations (3) and (14) give uniformly on bounded k/sqrt(n),l/sqrt(n)

\[
 R_n(k,l)\longrightarrow
 \mathcal R(x,y):=
 \left[\frac{F(0)F(x+y)}{F(x)F(y)}\right]^2,
 \quad x=k/\sqrt n,\quad y=l/\sqrt n.
 \tag{15}
\]

The exponential prefactors in (12) cancel in this ratio exactly. Keeping the global n, not m, in the interaction is crucial to the quadratic term in (13).

### 3.2 The partition interaction is uniformly positive on a size window

Let psi(t)=log F(t) and let E_t denote the probability density proportional to the integrand in (13). Differentiation under the integrable density gives

\[
 \psi''(t)=\tfrac14\operatorname{Var}_t(y^2)>0.
 \tag{16}
\]

It is continuous and strictly positive on every compact interval. Hence

\[
 \log\mathcal R(x,y)
 =2\int_0^x\int_0^y\psi''(r+s)\,ds\,dr>0
 \quad(x,y>0).
 \tag{17}
\]

For any fixed 0<b<B, put m_B=min_(0<=t<=2B) psi''(t)>0. Then `mathcal R(x,y)>=exp(2 b^2 m_B)` on [b,B]^2. Uniformity in (15) implies, for all sufficiently large n and all corresponding integer k,l,

\[
 R_n(k,l)-1\ge r_0:=e^{b^2m_B}-1>0.
 \tag{18}
\]

This positive constant comes from a collective induced-partition response. It is not bounded by a factor that vanishes with one edge coupling.

### 3.3 The actual marked current clusters visit that window

The classical Curie--Weiss critical law gives

\[
 \frac{M_n}{n^{3/4}}\Longrightarrow\nu_0(dy)=F(0)^{-1}e^{-y^4/12}dy
 \quad\text{with every moment},\qquad
 \frac{\chi_n}{\sqrt n}\longrightarrow
 \mu_2:=\sqrt{12}\frac{\Gamma(3/4)}{\Gamma(1/4)}>0.
 \tag{19}
\]

This is an old result, e.g. Kirsch, arXiv:1909.05612v1, Theorem 5. It can also be verified directly from the SAME integral: introduce X conditional on sigma as N(M_n/n,1/n). Its marginal density is the normalized integrand of (12) at m=n. Thus n^(1/4)X has limit nu_0 by the majorant above, while `n^(1/4)X-M_n/n^(3/4)` has all absolute moments tending to zero (it is n^(-1/4) times a standard Gaussian). This proves the stated moment convergence without an external rate theorem. In particular E_nu0 y^4=3 by integration by parts, and delta_n converges to the usual quartic-law value `(3-3/mu_2^2)/2`; its numerical value is not needed for (11).

For w_i=1, F_i=chi_n and v=n chi_n. Summing (5), including its diagonal, gives for S_n=|C| under the ACTUAL Q_n,

\[
 ES_n=\chi_n,\qquad ES_n^2\le2\chi_n^2.
 \tag{20}
\]

Paley--Zygmund at chi_n/2 gives probability at least 1/8. Markov on the second moment gives `P(S_n>8 chi_n)<=1/32`. Consequently

\[
 P(\chi_n/2\le S_n\le8\chi_n)\ge3/32.
 \tag{21}
\]

For large n, this window is contained in [b sqrt(n),B sqrt(n)] with b=mu_2/4 and B=16mu_2. These are fixed positive constants. No limiting distribution of the entire current cluster has been assumed.

### 3.4 Disjointness still has positive conditional probability

Exchangeability makes C uniform conditional on its size. For two independent clusters of sizes k,l,

\[
 P(C_1\cap C_2=\varnothing\mid k,l)
 =\frac{{n-k\choose l}}{{n\choose l}}
 =\prod_{j=0}^{l-1}\left(1-\frac{k}{n-j}\right).
 \tag{22}
\]

On k,l<=B sqrt(n), for all sufficiently large n, each fraction is at most 1/2 and n-j>=n/2. The inequality log(1-z)>=-2z on [0,1/2] therefore gives

\[
 P(C_1\cap C_2=\varnothing\mid k,l)\ge e^{-4B^2}.
 \tag{23}
\]

Combining (4), independence of the two size variables, (18), (21), and (23) proves (11), for example with the explicit positive, intentionally unoptimized constant

\[
 \boxed{c=(3/32)^2 e^{-4B^2}(e^{b^2m_B}-1)>0.}
 \tag{24}
\]

Every factor is independent of n. No independence between spin coordinates or between current-visited vertices has been asserted. The only set independence is between the TWO originally independent Q_n samples.

## 4. What this changes for the original route

The forest coefficient depends on a single-edge number t_max. Equations (6) and (11) prove that this particular control cannot survive arbitrary overlapping cycles. This remains true even though every individual complete-graph coupling tends to zero and the source average is kept exactly as required. The row coupling budget `(n-1)/n` tends to one; the graph is NOT in a uniform small-Dobrushin regime. No claim is made about such a uniformly high-temperature regime.

This is not a counterexample to `A<=2delta`, or to some other fixed transfer constant, and does not prove that the augmented route fails in the target Z3 model. It also does not make delta_n vanish: the critical Curie--Weiss source itself has the non-Gaussian quartic limit. The point is the nonvanishing correction from loops, not hidden Gaussianity or a new critical lower bound.

For the actual cubic lattice, a valid reverse comparison must control the averaged induced-partition ratio in (4), or use a direct two-sourced-current argument. A term that is declared perturbative solely because each local t_e is small is insufficient in general. The original nearest-neighbor coupling is fixed, so the complete-graph family cannot be substituted for its geometry. The formal targets of fixed pure-power amplitude, unique full field limit and special conformal covariance are untouched.

## 5. Verification

The new checker uses exact integer binomial spin sums and rational connected-component recursion. It cross-checks the compressed size distribution against the full induced-subset algorithm and against the independently enumerated five parity/support states per edge on smaller graphs. Exact disjoint-subset counts, first/two-visit size moments, compensation identities, the ten-vertex strict counterexample and probability-window arithmetic are included. All finite current multiplicities are summed, not truncated. The asymptotic theorem uses the written dominated-convergence and positive-probability proof, not extrapolation of finite numerical ratios.

Exploratory floating complete-graph recursions lost positivity through subtractive cancellation at larger n; those outputs were discarded and are NOT certificates. The final checks use exact rational arithmetic. No independent-agent, proof-assistant, complete-checkout or literature-priority certification is claimed. The previous forest proof is restored as a distinct batch, without promoting its factor to looped graphs.
