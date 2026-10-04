# Sparse spin transcripts: entropy control without a second-moment threshold

Research date: 2026-10-05. Read starting main: `f8fa935a6020d731028fbc52f68a5f2f5d40e48d`. Original obligation investigated: O3, by distinguishing a native observation-law bound from a Gaussian-branch posterior theorem. The two already restored series-parallel and field-envelope batches are preserved and registered separately. The predecessor is read-only. None of O1--O5 is completed.

The deterministic all-phase modulus comparison was tested again but not proved or refuted. The finite numerical searches are exploratory, not evidence for an unrestricted inequality. Rather than promote their absence of counterexamples, this note returns to the full-transcript likelihood in [bulk-pin-posterior-chaos.md](bulk-pin-posterior-chaos.md). It removes the *entropy/uniform-integrability* obstruction at large finite observation strength. It does not remove the strength restriction from that paper's full posterior theorem.

The key finite statement is a relative-entropy upper bound by the sum of squared **off-diagonal** spin correlations. It holds for the complete observed record on any finite zero-field pair ferromagnet and passes to finite marginals of the specified critical free state. A dilute refinement has the Gaussian quadratic coefficient. Neither assertion presupposes a Gaussian spin law. The essential external input is DSS **Theorem 1.1**, not merely its covariance corollary. Its sequential revelation consequence was already proved in the predecessor's `work/boundary-reveal-bound.md`; that step is reconstructed below and is not claimed as new.

## 1. Exact experiment and finite entropy theorem

Let mu be the zero-field Ising law on a finite graph, with finite nonnegative pair couplings, and let G_ij=E_mu sigma_i sigma_j. For a finite candidate observation set D, choose a mask B independently of all spins. The mask coordinates need not yet be independent. The complete transcript is T=(B,(sigma_i:B_i=1)). Let P be its true law and Q the law with exactly the same mask distribution, but independent fair signs on the selected sites. Write H(P|Q)=E_P log(dP/dQ), with natural logarithms, and TV=(1/2)||P-Q||_1.

For a deterministic selected set S, Q is uniform on {+,-}^S and

\[
 L_S(s)=2^{|S|}\mu(\sigma_S=s),\qquad E_Q L_S=1.
 \tag{1}
\]

Every local pattern has positive probability at finite couplings. Disconnected graphs and empty sets are allowed. The following estimates use the original full graph's G, not a new free model on S:

\[
 \boxed{H(P_S|Q_S)\le (\log2)\sum_{\{i,j\}\subset S}G_{ij}^2.}
 \tag{2}
\]

Consequently, for a general independent-of-spins mask,

\[
 \boxed{H(P|Q)\le(\log2)\sum_{i<j}P(B_i=B_j=1)G_{ij}^2.}
 \tag{3}
\]

The order i<j is any fixed enumeration of D. Under independent Bernoulli coordinates with probabilities p_i, the right side is (log2) E_2, where

\[
 E_2=\sum_{i<j}p_i p_jG_{ij}^2.
 \tag{4}
\]

There is no term p_i G_ii^2: a single observed zero-field spin is already fair and carries no record-law entropy relative to Q. An internally dependent mask must retain its pair inclusion probabilities in (3).

### Reconstruction of the revelation input

Fix a target i not in a deterministically ordered set A. Its Doob martingale M_k=E[sigma_i|the first k spins in A] starts at zero. Given a preceding pattern, the unobserved graph has the same internal ferromagnetic couplings and possibly mixed-sign fields induced by that pattern. On revealing j, put

\[
 a=\tfrac12(E[\sigma_i\mid\mathrm{past},\sigma_j=+]
             -E[\sigma_i\mid\mathrm{past},\sigma_j=-]).
\]

FKG gives a>=0. DSS Theorem 1.1, with the varying field infinite at j, bounds a by the zero-field free correlation on the graph with previous observed vertices deleted. GKS bounds the latter by G_ij. Thus, exactly,

\[
 \Delta M_k=a(\sigma_j-E[\sigma_j\mid\mathrm{past}]),
 \quad 0\le a\le G_{ij}.
 \tag{5}
\]

Orthogonality of martingale increments yields, with m_i(A)=E[sigma_i|sigma_A],

\[
 E m_i(A)^2\le v_i(A):=\sum_{j\in A}G_{ij}^2.
 \tag{6}
\]

The actual conditional increment has mean zero and range of length 2a. Its log moment generating function has second derivative at most a^2 (the variance of a two-point variable at distance 2a), so integration gives the conditional bound exp(t^2 a^2/2). Iteration proves E exp(t m_i(A))<=exp(t^2 v_i(A)/2). Chernoff followed by integrating the tail gives

\[
 E m_i(A)^4\le16v_i(A)^2.                                \tag{7}
\]

For v_i(A)=0 these statements have the direct zero interpretation. The field in (5) is only a proof device after conditioning. No arbitrary-field upper bound on the variance of an entire nonlinear predictor is assumed.

### Entropy chain rule and a dilute refinement

The entropy cost of a binary spin with conditional mean m, relative to a fair sign, is

\[
 d(m)=\frac{1+m}{2}\log(1+m)+\frac{1-m}{2}\log(1-m)
     =\sum_{k\ge1}\frac{m^{2k}}{(2k)(2k-1)}.
\]

The endpoint values are defined by continuity. Since the coefficients sum to log2,

\[
 0\le d(m)\le(\log2)m^2,\qquad
 d(m)\le\tfrac12m^2+c_4m^4,\quad c_4=\log2-\tfrac12.
 \tag{8}
\]

Order S and apply the entropy chain rule H(P_S|Q_S)=sum_i E d(m_i(previous sites)). Equations (6) and (8) prove (2); mask conditioning proves (3). The coefficient log2 is optimal for this all-graph bound: on one edge H=d(t), G_12=t=tanh K, and d(t)/t^2 tends to log2 as t tends to one through finite couplings.

For independent Bernoulli coordinates define

\[
 R_4=\sum_i p_i\left[
        \left(\sum_{j<i}p_jG_{ij}^2\right)^2
        +\sum_{j<i}p_j(1-p_j)G_{ij}^4\right].
 \tag{9}
\]

Averaging v_i(B intersect previous sites)^2 uses independence of the mask bits, not independence of the spins. Equations (7)--(8) give the stronger finite bound

\[
 \boxed{H(P|Q)\le\min\{(\log2)E_2,\ \tfrac12E_2+16c_4R_4\}.}
 \tag{10}
\]

In particular let eta=max_i sum_(j!=i) p_jG_ij^2 and E_4=sum_(i<j) p_i p_jG_ij^4. Then R_4<=eta E_2+E_4. Hence bounded E_2, eta->0 and E_4->0 imply H(P|Q)<=E_2/2+o(1). This refinement is not claimed sharp away from that dilute regime.

## 2. A native all-scale critical observation budget

All preceding statements pass to finite marginals of the specified infinite-volume critical FREE state. First hold the finite candidate set and mask law fixed and exhaust by finite free boxes. Local probabilities and G entries converge; finite energy keeps the finitely many pattern probabilities positive. Relative entropy on this finite alphabet is continuous. Only after this passage may D and the mask density grow or vary with the source scale. No infinite-current law or Gibbs-state change is used.

Take D_N=[-N,N]^3 intersect Z^3, n_N=|D_N|, and define the **bubble sum**

\[
 \mathcal B_N=\sum_{|z|_\infty\le2N}G(0,z)^2\ge1.
\]

This is distinct from chi_N=sum_(|z|<=N)G(0,z). Translation invariance gives sum_(i<j in D_N)G_ij^2<=n_N mathcal B_N/2. At any fixed alpha>0, set

\[
 p_N=\min\{1,\ \alpha/\sqrt{n_N\mathcal B_N}\}.
\]

For every N, the complete actual transcript satisfies

\[
 \boxed{H(P_N|Q_N)\le\tfrac12(\log2)\alpha^2.}           \tag{11}
\]

Thus a dimensionless observation-law entropy budget is obtained at **every critical scale**, without a critical exponent, a covariance tangent, or small fourth defect. For large N the minimum is unnecessary. The established three-dimensional infrared bound gives mathcal B_N<=C N, so the expected number of observations is alpha sqrt(n_N/mathcal B_N), at least of order N and at most of order N^(3/2). This is a sparse but increasing set. The choice is existential in terms of the actual correlation function; no algorithm for exactly evaluating beta_c or mathcal B_N is supplied.

For likelihood L_N=dP_N/dQ_N, x log x>=-1/e implies

\[
 \boxed{E_{Q_N}[L_N\mathbf1_{L_N>R}]
        \le\frac{H(P_N|Q_N)+1/e}{\log R}\quad(R>1).}      \tag{12}
\]

Consequently (11) proves uniform integrability under the changing reference laws. More generally bounded E_2 is enough. The binary-event entropy inequality also gives

\[
 P_N(A)\le\frac{H(P_N|Q_N)+\log2}{\log(1/Q_N(A))}
 \quad(0<Q_N(A)<1).                                     \tag{13}
\]

Thus Q_N(A_N)->0 implies P_N(A_N)->0: this is the indicated ONE-WAY contiguity. Reverse contiguity is not asserted. At alpha_N->0, (11) and Pinsker imply TV(P_N,Q_N)->0. At a fixed alpha, neither product convergence nor vanishing entropy follows.

## 3. The p chi scale under an explicit Hilbert--Schmidt premise

For comparison with the restored bulk-posterior theorem, assume on an enclosing fixed cube E containing [-3,3]^3 that the normalized step kernels

\[
 k_N(x,y)=\frac{N^3}{\chi_N}G(\lfloor Nx\rfloor,\lfloor Ny\rfloor)
\]

converge strongly in L2(E times E) to a kernel C(x-y). Diagonal grid cells are included. This is an ADDITIONAL premise on the chosen sequence. Let D=(-1,1)^3 and K_D be the integral operator with kernel C restricted to D. It is positive and Hilbert--Schmidt, by covariance positivity and norm convergence. Choose independent uniform-density masks with p_N chi_N->alpha in (0,infinity).

Strong L2 convergence gives

\[
 \chi_N^{-2}\sum_{i,j\in D_N}G_{ij}^2\longrightarrow
 \|K_D\|_{\mathcal S_2}^2.
 \tag{14}
\]

Moving cube faces by one grid layer is harmless by uniform integrability of k_N^2. The diagonal-cell union has continuum volume O(N^-3), so its contribution n_N/chi_N^2 tends to zero by that same uniform integrability. Consequently E_2 -> (alpha^2/2)||K_D||_S2^2.

The larger cube E supplies a row bound without pointwise convergence assumptions. Every displacement of a pair in D_N occurs for at least c N^3 ordered pairs inside the larger grid cube. Hence

\[
 \max_{i\in D_N}\sum_{j\in D_N}G_{ij}^2
 \le C\chi_N^2/N^3.
\]

The critical infrared bound chi_N<=C N^2 now gives eta<=C p_N chi_N^2/N^3->0. To verify E_4->0, split pairs at |i-j|<=epsilon N. The near part of chi_N^(-2)sum G_ij^4 is at most that of sum G_ij^2, and becomes arbitrarily small by (14) and uniform integrability near the continuum diagonal. In the far part, the infrared bound makes G_ij^2<=C/(epsilon N)^2, so multiplication by the bounded squared-kernel sum makes that part tend to zero. Thus (10) proves

\[
 \boxed{\limsup_N H(P_N|Q_N)
        \le\frac{\alpha^2}{4}\|K_D\|_{\mathcal S_2}^2
        \quad\hbox{for every finite alpha}.}              \tag{15}
\]

No condition alpha||K_D||<1 and no Gaussian higher-moment assumption occurs in (15). Unlike a theorem about the prescribed full scaling limit, it is still conditional on the displayed strong L2 covariance premise. The unconditional statement is (11), at its explicitly different bubble-based density.

## 4. A Gaussian-branch entropy bracket and a real second-moment obstruction

Add, only in this section, Gaussian finite-dimensional convergence for the susceptibility-normalized spin probes on D with covariance K_D. This is the type of branch premise in the previous posterior theorem, not a newly constructed critical branch. For a smooth g on D define a linear statistic of the native transcript by

\[
 Z_N(g)=(p_N N^3)^{-1/2}\sum_{i\in D_N}B_i\sigma_i g(i/N).
\]

Under Q_N its finite vectors tend to white noise, since p_N N^3->infinity. Under P_N decompose B_i=p_N+(B_i-p_N): the first term is sqrt(p_N chi_N) times the spin probe, and the second obeys a conditional triangular-array CLT with deterministic covariance (1-p_N)N^-3 sum g h. Its maximal coefficient tends to zero. Its conditional characteristic functions converge uniformly in the spin configuration, so its limiting white noise is independent of the Gaussian spin-probe limit. Hence the limiting transcript vectors have covariance I+alpha K_D. This linear-statistic argument works at every finite alpha; it does not prove full posterior convergence.

Relative entropy decreases under taking a statistic and is lower semicontinuous for a pair of weakly convergent finite-dimensional laws. The latter follows from the bounded-continuous variational formula E_P f-log E_Q e^f. Apply these facts to finitely many smooth approximations of eigenvectors of K_D and then increase their number. If lambda_j are its nonnegative eigenvalues, one obtains

\[
 \boxed{\frac12\sum_j[\alpha\lambda_j-\log(1+\alpha\lambda_j)]
       \le\liminf_N H(P_N|Q_N)
       \le\limsup_N H(P_N|Q_N)
       \le\frac{\alpha^2}{4}\sum_j\lambda_j^2.}            \tag{16}
\]

The left side is -(1/2)log det_2(I+alpha K_D). This regularized determinant is defined by the convergent series shown; no finite trace of K_D is assumed. Each scalar summand follows from the Gaussian density formula. The gap between the two displayed endpoints is at most (alpha^3/6)sum lambda_j^3, by integrating x^2/(1+x)<=x^2. In particular the leading small-alpha entropy coefficient is determined by the covariance. The two limits at fixed alpha need not be equal on the basis of these bounds.

A one-mode Gaussian example explains precisely what has improved. Relative to Q=N(0,1), let P=N(0,1+t), t>=0. Then

\[
 L(z)=(1+t)^{-1/2}\exp\{t z^2/[2(1+t)]\},\qquad
 H(P|Q)=\tfrac12[t-\log(1+t)]<\infty.
\]

But E_Q L^2=(1-t^2)^(-1/2) for t<1 and is infinite for t>=1. Thus an L2 likelihood threshold can fail in an entirely regular Gaussian experiment. Entropy control removes the missing uniform-integrability assertion, not the all-degree L2 estimate itself.

## 5. The posterior and phase gaps are not silently closed

Uniform likelihood integrability alone does not prove that fine transcript information is exhausted by finitely many limiting statistics. For a transparent non-Ising example, let z be uniform on [0,2pi], x in {+,-}, and define joint density (1+x epsilon sin(nz))/(4pi), with 0<epsilon<1. The z marginal is exactly uniform, so its record-law entropy relative to uniform is zero. The joint pair (x,z) converges weakly to independent fair x and uniform z, by oscillatory integration. Nevertheless E[x|z]=epsilon sin(nz) and E|E[x|z]|^2=epsilon^2/2 at every n. This example is not a ferromagnetic model and not a counterexample to the previous conditional Ising posterior theorem. It forbids inferring posterior sufficiency from (12) and weak convergence alone.

Accordingly (16) does not extend the existing full Ising posterior theorem beyond alpha||K_D||<1, does not identify the rare all-plus transcript with a typical one, and does not produce a positive fourth defect. The deterministic all-phase modulus comparison also remains unproved; independent sign averaging and unsuccessful numerical searches do not settle it. No new phase inequality is registered from this investigation.

The next useful step in the information route would control the conditional entropy left after the limiting Gaussian statistics, or produce a native response incompatible with (16). Repeating entropy constants or larger finite transcript tests does not address that step. The independent original normalization/conformal obligations remain open.

## Verification and source boundary

[The checker](../checks/check_sparse_transcript_entropy.py) uses integer Gibbs sums, rational conditional probabilities and certified rational intervals for logarithms. It tests full deterministic and independently masked records, entropy chain identities, conditional influence and martingale bounds, the off-diagonal budget and its dilute refinement. It includes a dependent-mask negative control, near-sharp one-edge calibration, the Gaussian second-moment threshold algebra, and finite spectral entropy inequalities. It neither simulates beta_c nor certifies an infinite limiting field.

The [source record](../input/sources/sparse-transcript-entropy.json) distinguishes the established DSS boundary-influence theorem from the new deductions and the predecessor revelation proof. General results rely on the written argument and these declared inputs. No independent-agent, proof-assistant, complete-history or literature-priority certification is claimed.
