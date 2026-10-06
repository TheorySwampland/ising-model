# Remote deletion and the total variation of the complete first-exit record

Research date: 2026-10-06 UTC. Author: root, unit 3.3.2; the one-sided probability comparison in §4 was suggested and independently checked by amplitude_batch15, and its algebra was also checked by radial_batch15 before this manuscript was written. This is a separate native-model deduction from the fully written first-exit factorization and finite-deletion potential bound. Its full independent review is recorded separately. The fixed pure-power, full non-Gaussian conformal-limit problem remains open.

## 1. Result and precise state

Throughout, \(G(x-y)=\langle\sigma_x\sigma_y\rangle_{\beta_c}^{\mathrm f}\) is the prescribed zero-field, infinite-volume free, nearest-neighbor Ising covariance on \(\mathbb Z^3\). Put \(J=\beta_c\). Let \(\mu_{x\infty}\) be the ordinary single-current local IIC constructed at this same critical coupling. For a finite edge set \(K\), write

\[
D_K=\{n_e=0\text{ for every }e\in K\},\qquad
d_K=\mu_\varnothing(D_K)>0,\qquad
a_K(x)=\frac{\mu_{x\infty}(D_K)}{d_K}.
\tag{RV1}
\]

The finite-deletion manuscripts prove that

\[
a_K(x)=\lim_{|z|\to\infty}\frac{G^K(x,z)}{G(x-z)}\in[0,1],
\qquad a_\varnothing(x)=1,
\tag{RV2}
\]

where \(G^K\) is the fixed free-state limit after setting just the edges in \(K\) to zero. No separate IIC existence theorem for an inhomogeneous lattice is required. The conditional law in the present result is precisely \(\mu_{x\infty}(\cdot\mid D_K)\), whenever \(a_K(x)>0\).

Let \(S\ni x\) be a finite vertex set. Explore the same deterministic first-exit odd trail as in PF8--PF13: at its current endpoint, test edges in a fixed order, traverse the first unexplored odd edge, and remove traversed and tested-even edges from further exploration. Stop at the first endpoint outside \(S\). A trail may revisit vertices but not edges. The prefix \(\eta\) records its traversed trail and every tested edge. Its tested set is \(L_\eta\subset E(S)\cup\partial_E S\), and its last endpoint is \(v_\eta\). Let \(\mathcal D(S,x)\) be the finite family of these possible prefixes.

Suppose

\[
K\cap\big(E(S)\cup\partial_E S\big)=\varnothing,
\qquad a_K(x)>0.
\tag{RV3}
\]

Thus old deletion does not alter which local edges are inspected or the combinatorial prefix family. Write \(p\) and \(p^K\) for the prefix laws under \(\mu_{x\infty}\) and \(\mu_{x\infty}(\cdot\mid D_K)\), respectively. The following more precise potential bound implies the distance estimate:

\[
\boxed{
\begin{aligned}
\|p^K-p\|_{\rm TV}
&\le \sum_{\eta\in\mathcal D(S,x)} r_\eta
       \big[a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)\big]\\
&\le J\sum_{\eta}r_\eta
       \sum_{\{u,v\}\in K}
       \big[G(v_\eta-u)+G(v_\eta-v)\big].
\end{aligned}}
\tag{RV4}
\]

Here \(r_\eta=P_\eta d_{L_\eta}\) is the native, unnormalized prefix weight. In particular, if every possible last endpoint is at infinity distance at least \(R\ge0\) from every endpoint of \(K\), then

\[
\boxed{
\|p^K-p\|_{\rm TV}
\le\min\left\{1,
\frac{2JC_{\rm IR}|K|\,\Psi(S,x)}{1+R}\right\},
\qquad \Psi(S,x)=\sum_\eta r_\eta.
}
\tag{RV5}
\]

The norm is the probability convention \(\|p-q\|_{\rm TV}=\frac12\sum_\eta|p_\eta-q_\eta|\). It is not divided by the probability of any favorable event. The bound also holds, with the same total variation and no larger constant, for the record enlarged by the exact integer current counts on every tested edge; see §5. It is not a comparison of all current counts in the observation box.

For the translated cube \(S=x+\Lambda_\rho\), \(\rho\) a nonnegative integer, the native prefix-flux estimate gives \(\Psi(S,x)\le C(1+\rho)\). If the distance from \(x\) to every endpoint of \(K\) is at least \(R_0\), with \(R_0\ge2(\rho+1)\), then

\[
\boxed{
\|p^K-p\|_{\rm TV}
\le\min\left\{1,C\frac{|K|(1+\rho)}{1+R_0}\right\}.
}
\tag{RV6}
\]

All constants depend only on the fixed native coupling and the native infrared bound. The family of finite deleted sets may vary in this inequality: each IIC-conditioned finite-prefix law is first defined at fixed parameters, and the resulting uniform inequality is then applied to a sequence of parameters.

## 2. Inputs and why the two laws have their exact normalizers

For a prefix \(\eta\), let \(T_\eta\) be its traversed edges and put

\[
P_\eta=(\sinh J)^{|T_\eta|}
        (\cosh J)^{|L_\eta\setminus T_\eta|},
\qquad r_\eta=P_\eta d_{L_\eta}>0.
\tag{RV7}
\]

Summation over every allowed integer multiplicity on a tested edge gives the displayed hyperbolic factor. The parity boundary of the traversed trail is \(\{x,v_\eta\}\), including repeated intermediate vertices. The residual current therefore has sources \(\{v_\eta,z\}\) in the graph with \(L_\eta\) deleted. In a finite free graph containing all sets and a target \(z\notin S\), this is an exact positive partition-sum identity. First take free-volume limits with target and finite sets fixed; only then send the target to infinity. The fixed-root covariance ratio tends to one, and the finite prefix family permits termwise passage. This proves PF6, translated to \(x\):

\[
p_\eta=r_\eta a_{L_\eta}(v_\eta),\qquad \sum_\eta p_\eta=1.
\tag{RV8}
\]

The same factorization in the \(K\)-deleted graph uses the identical local prefix family by RV3 and gives PF30--PF31:

\[
r^K_\eta=P_\eta\frac{d_{K\cup L_\eta}}{d_K},\qquad
p^K_\eta=r^K_\eta\frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)},
\qquad \sum_\eta p^K_\eta=1.
\tag{RV9}
\]

The positive denominator condition in RV3 is exactly the one needed for conditioning the ordinary local IIC. At finite target, conditioning on \(D_K\) is the current in the deleted graph, and the positive limiting cylinder probability justifies the same interpretation after passage. The proof never replaces a deleted continuation by the undeleted two-point function.

The second input is DP5, valid for any finite edge sets \(B\subset C\):

\[
0\le a_B(y)-a_C(y)
\le J\sum_{\{u,v\}\in C\setminus B}[G(y-u)+G(y-v)].
\tag{RV10}
\]

Its proof differentiates finite-volume two-point functions in one nonnegative edge coupling, bounds the derivative by the two crossed products in the fourth-point Lebowitz inequality, dominates each by the original free covariance by GKS, and integrates the edge deletion. Free exhaustion is taken before the far target limit. It is uniform in the already deleted background \(B\); no division by \(a_B\) occurs. The native infrared estimate is \(G(y)\le C_{\rm IR}/(1+\|y\|_\infty)\).

For completeness, the cubic flux bound used in RV6 needs only the established injection \(\Psi(S,x)\le\varphi(S,x)\), where

\[
\varphi(S,x)=\tanh J\sum_{\substack{uv\in\partial_E S\\u\in S}}G^S(x,u).
\tag{RV11}
\]

For \(S=x+\Lambda_\rho\), there are \(6(2\rho+1)^2\) cut edges and every inner endpoint has infinity distance \(\rho\) from \(x\). Finite-volume GKS and the native infrared bound give \(G^S(x,u)\le G(x-u)\le C_{\rm IR}/(1+\rho)\). Thus \(\Psi(S,x)\le C(1+\rho)\), including \(\rho=0\). The injection and its parity-exploration proof are PF14--PF15; the present argument requires no assumption about a critical exponent.

## 3. The vacuum quotient has the favorable sign

For disjoint finite edge sets \(K,L\),

\[
q(K,L):=\frac{d_{K\cup L}}{d_Kd_L}\ge1.
\tag{RV12}
\]

This is a partition identity with a proof by GKS, not an assumed monotonicity for decreasing spin exponentials. Work first on a genuine finite free graph \(\Gamma\). Retain all other couplings and give edges in \(K\) coupling \(s\), edges in \(L\) coupling \(t\), where \(0\le s,t\le J\). Let \(F_\Gamma(s,t)=\log Z_{0,\Gamma}(s,t)\). The current partition differs from the spin partition only by a constant vertex factor. Therefore

\[
\partial_s\partial_tF_\Gamma(s,t)
=\sum_{e=uv\in K}\sum_{f=ab\in L}
\operatorname{Cov}_{s,t}(\sigma_u\sigma_v,\sigma_a\sigma_b)\ge0
\tag{RV13}
\]

by the second GKS inequality at nonnegative couplings. Edges may share endpoints; the same inequality still applies. Integrate RV13 over the square \([0,J]^2\). The four corner values give

\[
0\le F_\Gamma(0,0)+F_\Gamma(J,J)
       -F_\Gamma(0,J)-F_\Gamma(J,0)
=\log\frac{d_{K\cup L,\Gamma}}{d_{K,\Gamma}d_{L,\Gamma}}.
\tag{RV14}
\]

For each fixed finite deleted set, \(d_{B,\Gamma}\) is a bounded local spin expectation and converges to \(d_B\), with \(d_B\ge e^{-J|B|}>0\). Pass to the free-state limit in RV14 to obtain RV12. No infinite-volume mixed derivative is used.

## 4. One-sided comparison removes the small denominators

Combining RV7, RV9, and RV12 gives

\[
p^K_\eta
=r_\eta q(K,L_\eta)
  \frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)}
\ge r_\eta a_{K\cup L_\eta}(v_\eta),
\tag{RV15}
\]

because \(q\ge1\) and \(0<a_K(x)\le1\). Meanwhile RV8 gives \(p_\eta=r_\eta a_{L_\eta}(v_\eta)\). Hence

\[
(p_\eta-p^K_\eta)_+
\le r_\eta\big[a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)\big].
\tag{RV16}
\]

The bracket is nonnegative by RV10. Both laws have total mass exactly one, so

\[
\|p^K-p\|_{\rm TV}
=\sum_\eta(p_\eta-p^K_\eta)_+.
\tag{RV17}
\]

Summing RV16 and applying RV10 with \(B=L_\eta\), \(C=K\cup L_\eta\) proves RV4. The infrared bound proves RV5. Each cubic exit endpoint satisfies \(\|v_\eta-x\|_\infty=\rho+1\), so its distance to \(K\) is at least \(R_0-\rho-1\ge R_0/2\). Using the cubic flux bound then proves RV6.

The proof uses only a signed loss before taking its positive part. It requires neither a lower bound for any branch amplitude \(a_{L_\eta}(v_\eta)\), an estimate of \(q-1\), nor a uniform lower bound for \(a_K(x)\). The condition \(a_K(x)>0\) remains necessary to define the conditional probability. The potential bound also supplies an easy sufficient condition:

\[
2JC_{\rm IR}|K|/(1+d(x,K))<1
\quad\Longrightarrow\quad a_K(x)>0.
\tag{RV18}
\]

More generally, DP proves positivity if and only if \(x\) lies in an infinite deterministic component of \(\mathbb Z^3\setminus K\).

## 5. All revealed integer counts have the same bound

Enlarge the prefix record by the actual current multiplicities \(\mathbf n=(n_e)_{e\in L_\eta}\) on tested edges. For fixed \(\eta\), the values on \(T_\eta\) must be odd positive integers; on \(L_\eta\setminus T_\eta\) they must be even nonnegative integers. The finite positive partition factorization shows that, under either law, their conditional probability is the identical kernel

\[
\kappa_\eta(\mathbf n)
=\frac1{P_\eta}\prod_{e\in L_\eta}\frac{J^{n_e}}{n_e!}
\,1_{\{\mathbf n\text{ has the prescribed parities}\}},
\qquad \sum_{\mathbf n}\kappa_\eta(\mathbf n)=1.
\tag{RV19}
\]

Only these parities determine the remaining source boundary and the exploration rule. All dependence on the residual graph and on \(K\) lies in RV8--RV9. The finite-current argument can first fix each multiplicity tuple; after the same fixed limits, the hyperbolic sums and positivity give RV19. Thus the two complete revealed-record laws are \(p_\eta\kappa_\eta\) and \(p^K_\eta\kappa_\eta\), and

\[
\frac12\sum_\eta\sum_{\mathbf n}
|p^K_\eta\kappa_\eta(\mathbf n)-p_\eta\kappa_\eta(\mathbf n)|
=\|p^K-p\|_{\rm TV}.
\tag{RV20}
\]

This equality retains every explored count with no cutoff. It does not append untested edges or the exterior current: their conditional kernels need not agree. The theorem does not give joint independence from an exterior record.

## 6. Separated-scale consequence and the remaining history obstruction

If the old set has at most \(C(n+1)^3\) edges and its distance from the new root is at least \(R\ge2(\rho+1)\), RV6 gives

\[
\|p^K-p\|_{\rm TV}
\le\min\left\{1,C\frac{(n+1)^3(\rho+1)}{1+R}\right\}.
\tag{RV21}
\]

For \(n\le R^\delta\), \(\rho\le R^\eta\), with \(\delta\ge0\), \(0\le\eta<1\), and \(3\delta+\eta<1\), the right side is \(O(R^{3\delta+\eta-1})\), and is integrable in \(dR/R\). If only the bound on \(|K|\) and this separation are specified, the same scale condition makes RV18 valid for all large \(R\), so positivity need not be an extra asymptotic hypothesis. This is a bound for the stated remote-zero-conditioned IIC law at each scale, not a convergence theorem for the critical field.

The full accumulated history of a first-exit exploration includes its most recent traversed edge incident to the current root. Its distance from that root is zero. Consequently RV21 cannot be applied to that whole history. Nor does conditioning on a remote subset alone describe the law after retaining an arbitrary additional nearby history.

The exact obstruction can be written without an informal independence claim. Let \(B\) be a finite retained background deletion, let \(K\) be disjoint from \(B\) and remote from all edges inspected in \(S\), and assume \(a_B(x)>0\) and \(a_{B\cup K}(x)>0\). Explore in the graph with \(B\) absent; write \(L_\eta\), disjoint from \(B\), for the newly tested set. Already absent edges receive no new hyperbolic factor. Put

\[
r^B_\eta=P_\eta d_{B\cup L_\eta}/d_B.
\]

The same mixed-coupling proof in the graph with \(B\) absent gives

\[
q_B(K,L_\eta)
=\frac{d_{B\cup K\cup L_\eta}d_B}
       {d_{B\cup K}d_{B\cup L_\eta}}\ge1.
\]

Using \(a_{B\cup K}(x)\le a_B(x)\) in the one-sided argument yields the valid background comparison

\[
\boxed{
\|p^{B\cup K}-p^B\|_{\rm TV}
\le\frac1{a_B(x)}\sum_\eta r^B_\eta
\big[a_{B\cup L_\eta}(v_\eta)
     -a_{B\cup K\cup L_\eta}(v_\eta)\big].
}
\tag{RV22}
\]

RV10 bounds the numerator additively by a remote potential. It does not cancel \(a_B(x)\). A quantitative estimate for this normalized loss with a growing retained history would be new information. No uniform estimate for RV22 is assumed here. The result therefore establishes a useful remote-history comparison while preserving the part of the full-history problem that it does not solve.

Neither a scalar Cauchy estimate for \(\int(k_R-\kappa_0)\,dR/R\), nor uniqueness of the complete field law, nor a nonzero limiting fourth cumulant, nor conformal covariance follows from RV6 alone. Comparable-scale and joint-current estimates remain open.

## 7. Provenance and verification scope

The complete first-exit manuscript is the staged `batch15-amplitude-first-exit-flux.md`, 24,538 bytes, SHA256 `4190d50403616063c2a45bc2816fdaeb56f40dd59e05658a01e5a977cdb2a694`, Git blob `a357ff0c805537def97466337fc055883bb03897`. The complete potential manuscript is `batch15-amplitude-deletion-potential.md`, 10,782 bytes, SHA256 `8d3489fab7bfffcc6313d95dc3fb762f7979541d9ecc43f947b6d2aa01166ded`, Git blob `b1637ba8ca7d3910f3b9879e1c89f98625366a9e`. Both were fully read and their needed proofs independently reconstructed by root before use. The full combined radial review is preserved separately, and the canonical source ledger maps these staging names to repository files.

The primary local-IIC input is Romain Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), definitions in §2.1 and the complete §3.1 proof. The root fresh read covered those definitions, the statement and dimension restrictions of Theorem 2.4, and §3.1; it did not reconstruct all of §5 in this manuscript. The finite-coupling inequalities have their exact source and degeneracy checks in the fully read potential manuscript, using Aizenman--Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the finite switching and fourth Ursell formulas in §§3.1–3.2. Only the finite ferromagnetic identities and the stated native infrared/fixed-shift inputs are used. No quantitative mixing rate or higher-dimensional limiting conclusion is imported.

The initial root proposal separately controlled the vacuum quotient and introduced a needless extra term. Amplitude's observation RV15--RV17 removes that term by comparing only the positive loss of two exactly normalized laws. Radial independently checked this algebra before manuscript freeze. The present proof also supplies the common revealed-count kernel and the explicit retained-background limitation RV22. No mathematical executable, simulation, finite-current enumeration, or numerical estimate was used. File hashing and source matching are metadata checks only.
