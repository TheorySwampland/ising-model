# Time-resolved Ising response: restricted signs and exact cone obstructions

Ising 3.3.7, batch 003. Author: information_flow. Date: 2026-10-08 UTC. Initial repository snapshot: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. The original full critical scaling-limit target is unchanged.

## 1. Outcome and scope

For the positive variance-one source \(Y=\sum_i a_i\sigma_i\), define the actual rate-one heat-bath response
\[
 R_t=\sum_i a_i(1-\sigma_i m_i)\delta_iP_tY,\qquad
 C_a(t)=\operatorname{Cov}_\mu(R_t,Y^2).
 \tag{TR1}
\]
The desired all-time inequality \(C_a(t)\le0\) is **not proved or disproved here for general sources on general ferromagnetic graphs**, including the prescribed critical cubic state. A finite exploratory search found no counterexample and is not evidence of a theorem.

The retained results are more specific.

- The all-time sign holds on every finite zero-field ferromagnetic graph of maximum degree at most two, with arbitrary nonnegative source coefficients and arbitrary finite couplings.
- On an arbitrary ferromagnetic graph, a source supported on at most two sites has an exact proportionality between \(-C_a(t)\) and the positive variance spectral density. This applies directly to a fixed two-site source in the specified infinite critical state.
- The stronger conjecture that \(-C_a(t)\) is completely monotone is false on a three-site induced cubic path. This is a smallest-vertex counterexample to that stronger conjecture.
- A five-site induced cubic star has \(C_a'(0)<0\). Thus even monotone decay of \(-C_a(t)\) is unavailable in general.
- Attractiveness alone, and attractiveness supplemented by the desired instantaneous half-space constraint, do not provide an invariant cone proof. Explicit positive-coupling path examples exhibit both failures.

All counterexamples concern the stated stronger properties or candidate cones. None is presented as a positive value of \(C_a(t)\) on the actual orbit \(P_tY\). Their couplings are exact test parameters, not estimates of \(\beta_c\).

## 2. Exact mixed-spectrum interface

First work on a finite graph with finite \(J_{ij}\ge0\), zero external field and free spin law. Use
\[
 m_i=\tanh\Big(\sum_jJ_{ij}\sigma_j\Big),\quad
 v_i=1-m_i^2,\quad
 LF=\sum_i\frac{1-\sigma_i m_i}{2}[F(\sigma^i)-F(\sigma)],
 \quad
 \delta_iF=\frac{F(i+)-F(i-)}2.
\]
The source is nonzero and standardized so that \(EY=0\), \(EY^2=1\). Let
\[
 \mathscr R_a(F)=\sum_i a_i(1-\sigma_i m_i)\delta_iF,\qquad
 \Lambda_a(F)=\operatorname{Cov}(\mathscr R_a(F),Y^2).
\]
This is a linear functional of \(F\). The previously proved source law gives \(R_t=\mathscr R_a(P_tY)\) and \(ER_t=-\rho_a'(t)\), where \(\rho_a(t)=\langle Y,P_tY\rangle\).

**Proposition 1.** For every observable \(F\),
\[
 \boxed{\quad
 \Lambda_a(F)=\langle H_a,-LF\rangle_\mu,\qquad
 H_a=\frac{Y^3}{3}-Y+\frac23\sum_i a_i^3\sigma_i
 =\Big(\sum_i a_i^2-1\Big)Y
    +2\sum_{i<j<k}a_i a_j a_k\sigma_i\sigma_j\sigma_k.
 \quad}
 \tag{TR2}
\]
Consequently
\[
 C_a(t)=\langle H_a,(-L)e^{tL}Y\rangle,\qquad
 C_a^{(k)}(0)=\Lambda_a(L^kY).
 \tag{TR3}
\]

**Proof.** Write \(Y=B_i+a_i\sigma_i\), with \(B_i\) independent of \(\sigma_i\). Conditional averaging gives
\[
 E[\mathscr R_a(F)Y^2]
 =\sum_i a_iE[v_i\delta_iF(B_i^2+a_i^2)].
\]
Also \(\delta_i(Y^3)=3a_iB_i^2+a_i^3\). The conditional-variance Dirichlet identity therefore gives
\[
 3E[\mathscr R_a(F)Y^2]
 =\langle Y^3,-LF\rangle+2\sum_i a_i^3\langle\sigma_i,-LF\rangle.
\]
Since \(E\mathscr R_a(F)=\langle Y,-LF\rangle\) and \(EY^2=1\), this proves the first identity. In expanding \(Y^3\), the repeated-index linear contribution is
\(3(\sum_i a_i^2)Y-2\sum_i a_i^3\sigma_i\). It cancels the final correction and gives the second expression for \(H_a\). Equation (TR3) follows by the finite semigroup. \(\square\)

In particular,
\[
 R_0=\sum_i a_i^2(1-\sigma_i m_i),\qquad
 C_a(0)=-\sum_i a_i^2\operatorname{Cov}(\sigma_i m_i,Y^2).
 \tag{TR4}
\]
No unrestricted sign for the covariances on the right is asserted.

If \(\Pi_\lambda\) are the spectral projections of \(-L\), then
\[
 C_a(t)=\sum_{\lambda>0}\lambda e^{-\lambda t}
               \langle H_a,\Pi_\lambda Y\rangle.
 \tag{TR5}
\]
These are cross-spectral coefficients. Positivity of the ordinary variance measure \(\langle Y,\Pi_\lambda Y\rangle\) does not give their signs. Integrating (TR3) recovers the previous fourth-deficit identity, but pointwise-in-time information would be stronger. The results below address that additional information.

## 3. Two genuine all-time sign regimes

### 3.1 At most two source sites, with no degree restriction

**Proposition 2.** If at most two \(a_i\)'s are nonzero, put \(A_2=\sum_i a_i^2\). Then
\[
 \boxed{\quad C_a(t)=-(1-A_2)ER_t\le0.\quad}
 \tag{TR6}
\]
Moreover \(-C_a(t)\) is completely monotone:
\[
 -C_a(t)=(1-A_2)\int_{(0,\infty)}\lambda e^{-\lambda t}\,d\zeta_Y(\lambda).
 \tag{TR7}
\]

**Proof.** The three-distinct-index term in (TR2) is absent, so \(H_a=(A_2-1)Y\). Ferromagnetism and nonnegative coefficients give
\[
 1-A_2=2a_pa_qG(p,q)\ge0
\]
for a two-site source; the value is zero for one site. The variance spectral theorem proves (TR6)–(TR7). In a finite system differentiation of each exponential proves complete monotonicity. The same integral is completely monotone on positive times in the infinite-state spectral formulation. \(\square\)

For a fixed two-site source in the specified infinite critical free state, the construction of [semigroup-stein](semigroup-stein.md), Section 5, applies directly. The source and the polynomial \(H_a=(A_2-1)Y\) are in the generator domain, and the conditional Dirichlet calculation above is finite. Thus (TR6)–(TR7) require no infinite-volume Poisson inverse. This assertion concerns fixed support; it does not control a growing Schwartz source.

### 3.2 Maximum graph degree two, with no source-size restriction

**Proposition 3.** On a finite graph of maximum degree at most two,
\[
 C_a(t)\le0\qquad(t\ge0)
 \tag{TR8}
\]
for every nonnegative source.

**Proof.** Each conditional mean is a nonnegative linear combination of neighboring spins. At degree two, with couplings \(J,K\ge0\),
\[
 \tanh(J\sigma_u+K\sigma_v)=c_u\sigma_u+c_v\sigma_v,
\quad
 c_u=\frac{\tanh(J+K)+\tanh(J-K)}2\ge0,
\quad
 c_v=\frac{\tanh(J+K)-\tanh(J-K)}2\ge0.
 \tag{TR9}
\]
At a degree-one endpoint the coefficient is \(\tanh J\), not \(\tfrac12\tanh(2J)\). Isolated vertices have zero conditional mean.

The cone of nonnegative linear combinations of individual spins is therefore preserved by every conditional heat-bath projection \(E_i\), and hence by \(P_t\). Write
\[
 P_tY=\sum_i b_i(t)\sigma_i,\qquad b_i(t)\ge0.
\]
The half-differences are the deterministic coefficients \(b_i(t)\), so
\[
 C_a(t)
 =-\sum_i a_i b_i(t)\operatorname{Cov}(\sigma_i m_i,Y^2)\le0.
 \tag{TR10}
\]
Indeed, \(\sigma_i m_i\) is a nonnegative linear combination of spin pairs, and \(Y^2\) is a constant plus a nonnegative linear combination of spin pairs. Their covariance is nonnegative by GKS. \(\square\)

Only the ordinary pair-product GKS inequality enters this proof. To make its exact use explicit, for current partition sums \(Z_A\), put \(A=\{u,v\}\mathbin\triangle\{j,k\}\). The standard switching identity gives
\[
 Z_{\{u,v\}}Z_{\{j,k\}}
 =\sum_{\partial n_1=A,\ \partial n_2=\varnothing}
       w(n_1)w(n_2)\mathbf1_{\{u\leftrightarrow v\}}
 \le Z_AZ_\varnothing.
 \tag{TR11}
\]
After division by \(Z_\varnothing^2\), this is the required covariance inequality. Constant-pair cases are immediate. This is an inherited correlation inequality, not a new dynamic GHS theorem.

The maximum-degree assumption has real content. For a homogeneous three-leaf star,
\[
 E_0\sigma_0
 =c(\sigma_1+\sigma_2+\sigma_3)+d\,\sigma_1\sigma_2\sigma_3,
\qquad
 d=\frac{\tanh(3\beta)-3\tanh\beta}{4}<0
 \quad(\beta>0).
 \tag{TR12}
\]
Thus even a single heat-bath update leaves the positive linear-spin cone. This does not prove failure of (TR8) on the star.

## 4. Completely monotone response covariance already fails on a path

Take the induced three-site path \(0\!-\!1\!-\!2\), with homogeneous coupling
\(\theta=\tanh\beta=1/2\). Set \(S=\sigma_0+\sigma_1+\sigma_2\). Then
\[
 V=ES^2=3+4\theta+2\theta^2=\frac{11}{2},\qquad Y=S/\sqrt V.
\]
For the unnormalized semigroup,
\[
 P_tS=b_e(t)(\sigma_0+\sigma_2)+b_m(t)\sigma_1,\qquad
 \binom{b_e'}{b_m'}
 =
 K\binom{b_e}{b_m},\quad
 K=\begin{pmatrix}-1&2/5\\1&-1\end{pmatrix},
 \quad b_e(0)=b_m(0)=1.
 \tag{TR13}
\]
Let \(W=\sigma_1(\sigma_0+\sigma_2)\). The two bond variables are independent with mean \(\theta\), so
\[
 \operatorname{Cov}(W,S^2)=4(1-\theta^2)(1+\theta)=\frac92.
\]
Consequently the fully standardized covariance is
\[
 C_a(t)=-\frac{18}{121}
             \left(\frac12b_e(t)+\frac25b_m(t)\right).
 \tag{TR14}
\]
The first four derivatives at zero are exactly
\[
 C_a(0)=-\frac{81}{605},\qquad
 C_a'(0)=\frac{27}{605},\qquad
 C_a''(0)=-\frac{27}{3025},\qquad
 \boxed{C_a'''(0)=-\frac{27}{3025}<0.}
 \tag{TR15}
\]
For example \(K^3(1,1)^{\mathsf T}=(-21/25,6/5)^{\mathsf T}\), which proves the last fraction directly from (TR14).

If \(f=-C_a\) were completely monotone, then \(f'''\le0\), equivalently \(C_a'''\ge0\), including the finite right derivative at zero. Equation (TR15) contradicts this. Equivalently, the finite signed measure in (TR5) cannot have all coefficients nonpositive. There is cancellation between odd spectral modes even in this solvable path model.

The actual covariance nevertheless satisfies \(C_a(t)\le0\) at every time by Proposition 3. Graphs with at most two vertices have sources supported on at most two sites and obey Proposition 2. Therefore three vertices are minimal for this particular complete-monotonicity obstruction. Neither loops nor three-dimensional geometry are necessary for it.

## 5. A cubic four-leaf star makes the deficit density initially grow

Take the induced star with center \(0\) and leaves \(e_1,-e_1,e_2,e_3\). All four edges have \(\theta=\tanh\beta=1/2\). This is an actual finite nearest-neighbor cubic subgraph with free boundary. Put \(S=\sum_{i=0}^4\sigma_i\). Then
\[
 V=ES^2=5+8\theta+12\theta^2=12,\qquad Y=S/\sqrt{12}.
\]
Write \(\epsilon_i=\sigma_0\sigma_i\). These four bond variables are independent, with \(P(\epsilon_i=+1)=3/4\). Let \(K=\sum_i\epsilon_i\). With
\[
 T(k)=\tanh(\beta k),\qquad
 A(k)=\frac{T(k+1)-T(k-1)}2,
\]
the unnormalized response and its first derivative are
\[
 \begin{aligned}
 R_0^{\rm raw}&=5-\theta K-T(K),\\
 (R^{\rm raw})'_0
 &=(4\theta-1)(1-T(K))-4+\theta K\\
 &\quad+\frac{4+K}{2}(1-\theta)A(K-1)
       +\frac{4-K}{2}(1+\theta)A(K+1).
 \end{aligned}
 \tag{TR16}
\]
To check the derivative, \(LS=\sigma_0[-(1+K)+T(K)+4\theta]\), so its center half-difference is \(4\theta-1\), and its \(i\)-th leaf half-difference is \(A(K-\epsilon_i)-1\).

Every number needed for the covariance is in the following five-row table.

| \(K\) | Probability | \(S^2=(1+K)^2\) | \(R_0^{\rm raw}\) | \((R^{\rm raw})'_0\) |
| --- | --- | --- | --- | --- |
| \(-4\) | \(1/256\) | \(9\) | \(327/41\) | \(-717/205\) |
| \(-2\) | \(3/64\) | \(1\) | \(34/5\) | \(-278/205\) |
| \(0\) | \(27/128\) | \(1\) | \(5\) | \(-7/5\) |
| \(2\) | \(27/64\) | \(9\) | \(16/5\) | \(-424/205\) |
| \(4\) | \(81/256\) | \(25\) | \(83/41\) | \(-9/5\) |

Taking covariance with \(S^2\) and dividing by \(V^2=144\) gives
\[
 \boxed{\quad
 C_a(0)=-\frac{1493}{19680},\qquad
 C_a'(0)=-\frac{109}{19680}<0.
 \quad}
 \tag{TR17}
\]
Thus \(-C_a(t)\) initially increases. A positive-measure Laplace representation would force it to decrease, so that stronger route fails even at the first derivative here. The coupling is \(\beta=\operatorname{arctanh}(1/2)\); no assertion is made that (TR17) holds at the original \(\beta_c\).

## 6. What an invariant-cone proof would actually need

For fixed finite \(\mu,a\), an adequate sufficient condition is a closed convex cone \(\mathcal K\) of odd observables satisfying
\[
 Y\in\mathcal K,\qquad E_i\mathcal K\subset\mathcal K\ \text{for every }i,
 \qquad \Lambda_a(F)\le0\ \text{for every }F\in\mathcal K.
 \tag{TR18}
\]
Indeed, with \(n\) the number of graph vertices, \(Q=n^{-1}\sum_iE_i\) preserves the cone, and
\[
 P_t=e^{-nt}\sum_{k\ge0}\frac{(nt)^k}{k!}Q^k
\]
does also. The final dual-cone condition would give \(\Lambda_a(P_tY)\le0\). This separates a checkable single-update invariance condition from a sign condition; it does not presume the desired semigroup conclusion.

The positive linear-spin cone establishes (TR18) in Proposition 3. Its failure at degree three is (TR12). Two plausible enlargements also have exact failures.

### 6.1 The odd increasing cone has the wrong dual sign

For the following cone tests use raw source \(S=\sum_i\sigma_i\), variance \(V\), and
\[
 \Lambda^{\rm raw}(F)
 =\operatorname{Cov}\left(\sum_i(1-\sigma_i m_i)\delta_iF,S^2\right).
 \tag{TR19}
\]
Replacing \(S,F\) by \(S/\sqrt V,F/\sqrt V\) multiplies (TR19) by \(V^{-2}>0\). Thus every sign statement below is unchanged by full source normalization.

On a homogeneous three-site path, let
\[
 F=\mathbf1_{\{\sigma\equiv+\}}-\mathbf1_{\{\sigma\equiv-\}}
   =\frac{\sigma_0+\sigma_1+\sigma_2+\sigma_0\sigma_1\sigma_2}{4}.
\]
This is odd and increasing. A direct bond-variable calculation gives
\[
 \Lambda^{\rm raw}(F)
 =\frac{(1-\theta^2)(1+\theta)}
        {2(1+\theta^2)}
       (1-2\theta-\theta^2)(2\theta^2-\theta+3).
 \tag{TR20}
\]
For completeness, the bond variables \(\epsilon_1=\sigma_0\sigma_1\), \(\epsilon_2=\sigma_1\sigma_2\) are independent with mean \(\theta\). Put \(W=\epsilon_1+\epsilon_2\), \(P=\epsilon_1\epsilon_2\), \(\gamma=2\theta/(1+\theta^2)\). Then
\[
 \mathscr R_{\rm raw}(F)=\tfrac14[3+(1-\theta-\gamma)W+(1-2\theta)P],
 \quad S^2=3+2W+2P.
\]
The identities \(\operatorname{Var}W=2(1-\theta^2)\), \(\operatorname{Cov}(W,P)=2\theta(1-\theta^2)\), and \(\operatorname{Var}P=1-\theta^4\) prove (TR20).

It is positive for \(0\le\theta<\sqrt2-1\). In particular the strictly positive coupling \(\theta=1/10\) has
\[
 V=\frac{171}{50},\qquad
 \Lambda^{\rm raw}(F)=\frac{6280263}{5050000}>0.
 \tag{TR21}
\]
Attractiveness preserves the odd increasing cone, but this cone does not satisfy the final condition of (TR18). The test \(F\) is not asserted to equal \(P_tY\).

### 6.2 Appending the desired half-space constraint destroys invariance

On the four-site induced path \(0-1-2-3\), again take \(\theta=1/10\), and put
\[
 F=4S+\sigma_0\sigma_1\sigma_2-2\sigma_0\sigma_1\sigma_3.
 \tag{TR22}
\]
It is odd and all its half-differences are at least one. Since site \(3\) is an endpoint,
\[
 E_3F=4[\sigma_0+\sigma_1+(1+\theta)\sigma_2]
           +(1-2\theta)\sigma_0\sigma_1\sigma_2.
 \tag{TR23}
\]
For this source \(V=2321/500\). The individual functional values are
\[
\begin{array}{c|c}
 \text{observable}&\Lambda^{\rm raw}(\text{observable})\\ \hline
 \sigma_0,\ \sigma_3&-10989/50000\\
 \sigma_1,\ \sigma_2&-5742/12625\\
 \sigma_0\sigma_1\sigma_2&311631111/50500000\\
 \sigma_0\sigma_1\sigma_3&3353880321/505000000 .
\end{array}
 \tag{TR24}
\]
These are obtained by independent bond variables with plus probability \(11/20\), or by summing the sixteen spin weights proportional to \((11/9)^{\#\text{aligned edges}}\). This specifies the full finite calculation without an approximation. Linearity, (TR22) and (TR23) give
\[
 \boxed{\quad
 \Lambda^{\rm raw}(F)=-\frac{1579200183}{126250000}<0,\qquad
 \Lambda^{\rm raw}(E_3F)=\frac{14972661}{63125000}>0.
 \quad}
 \tag{TR25}
\]
Thus the closed cone of odd increasing observables satisfying the desired instantaneous inequality is not preserved by individual heat-bath updates. It cannot serve as \(\mathcal K\) in (TR18).

Again this is a cone-closure counterexample, not a counterexample along the orbit of the linear source. The path's actual orbit lies in the smaller positive linear-spin cone and satisfies \(C_a(t)\le0\).

## 7. Verification, sources and remaining estimate

The [exact checker](../check/time_response.py) was run with uv. Its [saved result](../check/time_response.json) records:

- the functional identity (TR2) tested on every indicator observable of the three-site path and four-leaf star;
- direct rational heat-bath Taylor derivatives, using \(\exp(2\beta)=3\);
- the independent five-row star calculation;
- the two-source proportionality on a nonlinear four-leaf-star environment;
- both strictly positive-coupling cone witnesses, with exact conditional probabilities and half-differences.

The initial spectral exploration covered 35,376 model/source combinations on three- and four-leaf stars, a square with a leaf, a \(2\times3\) ladder, and \(K_4\), at 101 sampled times. Couplings and source weights were nonnegative; some source coefficients were zero. No value above \(10^{-8}\) was found. The exploration neither covers all times nor proves an inequality. It was stopped once exact restricted results and stronger-property obstructions were available. The default checker preserves that completed search record and does not repeat it; an explicit search option is provided for reproduction.

The derivations were formed independently before source comparison. No result from another unit was imported in this batch. The own-unit [semigroup-stein manuscript](semigroup-stein.md), approved in batch 002, supplies the normalization, time law and the infinite-critical-state heat-bath construction. The present calculation does not rename those as new.

The primary correlation input is the standard switching identity in Duminil-Copin–Tassion, [arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050), Section 2.3, equation (2.3), Lemma 2.5, directly inspected for (TR11). That paper credits Aizenman's original switching lemma. Only its finite nonnegative-current identity is needed here. No dynamic GHS theorem, fast-mixing estimate or critical exponent is imported. A targeted literature search produced no additional theorem used in this proof; this is not a claim that the time-dependent question is new or unresolved throughout the literature.

For the full source problem, (TR2) isolates the remaining issue: the three-distinct-spin part of \(H_a\) must be controlled against the odd modes of \((-L)P_tY\), or an adequate invariant cone must satisfy all three conditions in (TR18). The exact examples rule out replacing this by positivity of the ordinary variance spectral measure, complete monotonicity of the deficit density, or the bare attractive-function cone.

Even a proof of \(C_a(t)\le0\) for all times would only eliminate cancellation between time intervals. To prove the original non-Gaussian limit, one would still need a uniform positive amount of negative covariance integrated over the relevant long-time range for a growing source, with its original normalization. No such lower bound is established here. Pure-power normalization, all-mesh convergence, all Schwartz mixed moments, full OS reconstruction and full Möbius covariance remain unproved.
