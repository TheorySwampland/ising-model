# Independent current overlap and the vacuum enlargement cost

Ising 3.3.9, batch 05. Author branch: `fk_shape`, after the FK-shape draft freeze. Date: 2026-10-09, Asia/Shanghai. The complete original input and root repository guide were already read for this batch. This note is a bounded investigation of a new question raised by the companion current two-point estimate. It does not modify the previous current manuscript or assert that the original non-Gaussian conformal-limit problem is solved.

## 1. Question and result

Let \(Q_w\) be the original source-plus-vacuum current experiment of [deletion-geometry.md](deletion-geometry.md), DG3–DG4. For two independent complete components \(K,K'\) from this **same** positive-source law, the proposed missing comparison is
\[
 I_w:=Q_w\otimes Q_w(K\cap K'\ne\varnothing)
 \stackrel{?}{\le} C K_4(w)
\tag{CO1}
\]
with an absolute constant for finite zero-field ferromagnets and nonnegative sources.

No proof or counterexample to CO1 is obtained here. The retained finite identity locates its precise additional term. Independently sample two sourceless currents, and let \(\mathcal C(A)\) be the union of all their complete components that meet a set \(A\). Then
\[
\boxed{
 I_w=\frac{K_4(w)}2+
 E_{Q_w,\,\mathrm{vac}}
 \frac{V_{H\setminus K}(w)-V_{H\setminus\mathcal C(K)}(w)}{V_H(w)}.
}
\tag{CO2}
\]
The second term is nonnegative by GKS. It is the extra deletion cost caused by an independent vacuum enlargement of the original component. Thus an overlap lower bound, including one proved by a second moment argument, is not by itself a fourth-amplitude lower bound.

There is also an exact obstruction to an apparently simpler proof of CO1. On a fixed-coupling long path, the reverse comparison for **fixed four source marks** fails by a factor \(1+\ell(1-\tanh^2J)\). The same failure persists for two distinct positive two-point source laws, relative to their mixed fourth cumulant. These are finite counterexamples to stronger intermediate comparisons. They do not refute CO1, because the same-source average retains additional same-side fourth deficits.

## 2. Convention and a finite avoidance identity

Take a finite graph \(H\), zero field, finite \(J_e\ge0\), and free spin measure. Put
\[
 G_H(a,b)=E_H\sigma_a\sigma_b,
 \quad M_w=\sum_aw_a\sigma_a,
 \quad V=E_H M_w^2>0,
 \quad w_a\ge0,
 \quad K_4=3-E_HM_w^4/V^2.
\tag{CO3}
\]
For any deleted vertex set \(A\), \(V_{H\setminus A}(w)\) uses the restricted original source on the graph with all vertices in \(A\) and incident edges removed. Define \(G_{H\setminus A}(a,b)=0\) if either marked vertex is deleted, including when \(a=b\) is deleted. This convention prevents lost diagonal terms.

The law \(Q_w\) selects ordered marks with probability
\[
 \pi_w(a,b)=w_aw_bG_H(a,b)/V,
\]
then samples independent currents with sources \((a\triangle b,\varnothing)\) on the same graph. The component \(K\) is the complete positive component of the retained vertex \(a\) in their sum. If \(a=b\), the source set is empty but the physical mark remains. A zero source partition contributes zero before normalization.

Let \(m_1,m_2\) instead be independent sourceless currents on \(H\). For a deterministic \(A\subseteq H\), define
\[
 \mathcal C(A)=\bigcup_{z\in A}C_{m_1+m_2}(z).
\tag{CO4}
\]
Isolated vertices are components, so \(A\subseteq\mathcal C(A)\). This is one enlargement by the **new vacuum pair**. It is not an iterative closure using the old currents outside their selected component, and is not asserted to equal the component of the sum of all four currents.

The exact avoidance identity is
\[
\boxed{
 G_H(a,b)P_H^{a\triangle b,\varnothing}
       (C_{n_1+n_2}(a)\cap A=\varnothing)
 =E_H^{\varnothing,\varnothing}
       G_{H\setminus\mathcal C(A)}(a,b).
}
\tag{CO5}
\]

### Complete component-factorization proof

Write
\(Z_H(B)=\sum_{\partial n=B}\prod_e J_e^{n_e}/n_e!\), so \(G_H(a,b)=Z_H(a\triangle b)/Z_H(\varnothing)\). Fix a possible value \(T\supseteq A\) of \(\mathcal C(A)\). All boundary-crossing current counts are zero. Inside \(T\), both currents have empty sources and every component of their sum must meet \(A\); let \(c_A(T)\) be the sum of these internal pairs' weights. Outside \(T\), no connectivity constraint remains.

In the vacuum pair, therefore,
\[
 P^{\varnothing,\varnothing}(\mathcal C(A)=T)
 =\frac{c_A(T)Z_{H\setminus T}(\varnothing)^2}
        {Z_H(\varnothing)^2}.
\tag{CO6}
\]
In the sourced pair, the selected marked component avoids \(A\) precisely when its two retained marks lie outside the union of components touching \(A\). The two marks are connected by their sourced current when distinct; when equal the retained vertex gives the same avoidance condition. For a value \(T\) avoiding both marks, the internal weight is still \(c_A(T)\), while the exterior weight becomes
\(Z_{H\setminus T}(a\triangle b)Z_{H\setminus T}(\varnothing)\).
Multiplying the sourced probability by \(G_H(a,b)\) changes its denominator to \(Z_H(\varnothing)^2\). Comparing with CO6 gives the summand
\(P^{\varnothing,\varnothing}(\mathcal C(A)=T)G_{H\setminus T}(a,b)\).
Summing over \(T\) proves CO5. Deleted marks contribute zero under the convention preceding CO4. The same unnormalized proof applies if \(G_H(a,b)=0\).

This factorization is the finite mechanism behind Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Appendix A.1, Lemma A.1. Its complete statement and proof, and the proof of Corollary A.2, were read for this question. No FKG property of a sourced-current measure is used; that appendix explicitly distinguishes the available component factorization from an FKG claim.

Multiplying CO5 by \(w_aw_b/V\) and summing the original ordered marks gives
\[
\boxed{
 Q_w(K\cap A=\varnothing)
 =E_{\mathrm{vac}}\frac{V_{H\setminus\mathcal C(A)}(w)}V.
}
\tag{CO7}
\]
In particular, since \(\mathcal C(A)\supseteq A\),
\[
 Q_w(K\cap A\ne\varnothing)
 \ge\frac{V-V_{H\setminus A}(w)}V.
\tag{CO8}
\]
This is the lower direction already compatible with the fixed-set obstruction. Nothing in the factorization reverses this inequality.

## 3. The averaged gap is an explicit vacuum enlargement term

Now let \(A=K\) be an independent draw from \(Q_w\). Conditional on that draw, apply CO7 to the second independent \(Q_w\) component. This proves
\[
 I_w=E_{Q_w,\,\mathrm{vac}}
       \frac{V-V_{H\setminus\mathcal C(K)}(w)}V.
\tag{CO9}
\]
The already adopted complete-component deletion formula DG4 states
\[
 E_{Q_w}\frac{V-V_{H\setminus K}(w)}V=K_4/2.
\tag{CO10}
\]
Subtracting CO10 from CO9 proves CO2. In particular,
\[
\boxed{K_4/2\le I_w.}
\tag{CO11}
\]
The same direction appears in the cited primary paper's Section 3.2, equations (3.13)–(3.14), through its disentangling comparison. That result is not a converse. The complete relevant passage was read together with its Appendix A.1 proof.

Writing the nonnegative extra term in CO2 as \(R_w\), the proposed CO1 is exactly the additional statement
\[
 R_w\le(C-1/2)K_4.
\tag{CO12}
\]
Thus a proof must exploit some further property of the **averaged original** component to control deletion after vacuum enlargement. Ordinary free-volume covariance monotonicity supplies the sign of \(R_w\), not its required upper bound. The fixed-set predictor comparison in the preceding batch has the wrong direction as well.

No spin-law limit is taken in CO2. For an original fixed smooth source at any real \(N\), it applies in every finite genuine enclosing free graph. The scalar variance and fourth deficit have the prescribed fixed-source outer limits, but a separate assertion about the nonlocal component/enlargement law is not inferred from their convergence. In particular the identity is not used to exchange the source-scale and outer-volume limits.

## 4. A long-path obstruction before source averaging

Fix \(J>0\), and write \(t=\tanh J\in(0,1)\), \(p=t^2\). Take the homogeneous free path with vertices
\(0,1,\ldots,\ell+2\), where \(\ell\ge1\), and put
\[
 a=0,\quad b=1,\quad c=\ell+1,\quad d=\ell+2.
\tag{CO13}
\]
The gap from \(b\) to \(c\) has exactly \(\ell\) edges. All four physical marks are distinct.

On a tree, prescribed source parity fixes the odd-edge set uniquely. Given those parities, current counts on different edges are independent. An edge outside the forced source path has even current count, whose zero-count probability is \(1/\cosh J\). In a sum of two independent even currents, the edge is therefore occupied with probability
\[
 1-\operatorname{sech}^2J=t^2=p.
\tag{CO14}
\]

For two currents with sources \((ab,cd)\), the two terminal edges are forced occupied. Their source components connect in the sum exactly when all \(\ell\) gap edges are occupied. Hence
\[
 P^{ab,cd}(a\leftrightarrow c)=p^\ell,
 \qquad
 -\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 =2t^2p^\ell.
\tag{CO15}
\]
The cumulant can also be checked directly: the independent tree bond variables give the four-spin expectation \(t^2\), and the two cross Wick pairings each give \(t^{2\ell+2}\).

Next add a distinct independent vacuum current to each of these sourced currents, forming independently distributed complete components
\(K_{ab}=C_{n_1+n_3}(a)\) and \(K_{cd}=C_{n_2+n_4}(c)\).
Starting at \(b\), the first component occupies an initial run of gap edges; starting at \(c\), the second occupies a terminal run. Their run lengths are independent geometric runs with success probability \(p\), truncated at \(\ell\). They intersect exactly when the run lengths sum to at least \(\ell\). If the first run has length \(k<\ell\), its probability is \((1-p)p^k\), and the second needs at least \(\ell-k\) successes. The first run covers the whole gap with probability \(p^\ell\). Therefore
\[
\boxed{
 P^{ab,cd,\varnothing,\varnothing}(K_{ab}\cap K_{cd}\ne\varnothing)
 =p^\ell[1+\ell(1-p)].
}
\tag{CO16}
\]
The ratio of CO16 to the two-sourced-current probability in CO15 is
\[
 1+\ell(1-p)\longrightarrow\infty.
\tag{CO17}
\]
Consequently there is no absolute reverse comparison for every fixed quadruple of physical marks at the original coupling. The elementary strategy of recoloring a path from an enlarged component intersection into a connection in two sourced currents must pay a factor that is not uniformly bounded in this example. This is not a defect of the ordinary switching lemma; the two events have genuinely different weights.

The path can be embedded in \(\mathbb Z^3\), and one may choose \(J=\beta_c\). It still has only the path edges and is not the actual three-dimensional free cube. It is a finite obstruction to a universal intermediate comparison, not a counterexample to the original scaling-limit problem.

## 5. Distinct positive sources retain the obstruction

On the same path, take two nonnegative two-site source vectors, with raw sources
\[
 M_u=\sigma_a+\sigma_b,\qquad
 M_v=\sigma_c+\sigma_d,
 \qquad
 X_u=M_u/\sqrt{2(1+t)},\quad
 X_v=M_v/\sqrt{2(1+t)}.
\tag{CO18}
\]
Integrating a free zero-field tail leaves each terminal dimer unchanged, so both raw variances equal \(2(1+t)\). Put \(\alpha=(1+t)/2\). Direct tree correlations give
\[
 E X_uX_v=\alpha t^\ell.
\]
The squared raw sources depend only on their respective terminal bond variables, which are independent. Thus \(E X_u^2X_v^2=1\), and
\[
\boxed{
 -\kappa_4(X_u,X_u,X_v,X_v)=2\alpha^2p^\ell.
}
\tag{CO19}
\]

Under \(Q_u\), the left component contains its inner endpoint \(b\) with probability
\(F_b(u)^2/V_u=(1+t)/2=\alpha\), by DG1. If it does not contain \(b\), it is the isolated marked component \(\{a\}\). The analogous statement holds for \(Q_v\) at the right inner endpoint \(c\). All gap edge variables remain independent of these terminal-dimer events, by the tree parity factorization.

If both inner endpoints are in their respective components, CO16 applies. If the left component misses \(b\) and the right one contains \(c\), the right component must traverse the gap and the left terminal edge to reach \(a\), with probability \(p^{\ell+1}\). There is a symmetric second contribution. If both miss their inner endpoints, the two isolated outer vertices do not intersect. These four cases give the exact formula
\[
\boxed{
 Q_u\otimes Q_v(K_u\cap K_v\ne\varnothing)
 =\alpha^2p^\ell[1+\ell(1-p)]
  +2\alpha(1-\alpha)p^{\ell+1}.
}
\tag{CO20}
\]
In particular, even retaining only the first event yields
\[
\boxed{
 \frac{Q_u\otimes Q_v(K_u\cap K_v\ne\varnothing)}
      {-\kappa_4(X_u,X_u,X_v,X_v)}
 \ge\frac{1+\ell(1-p)}2\longrightarrow\infty.
}
\tag{CO21}
\]
This strictly excludes a universal mixed-source reverse comparison. Both source vectors are nonnegative, and the field and coupling conventions are the actual finite Ising ones.

### Why this does not answer the same-source question

CO1 uses identical laws \(Q_w\otimes Q_w\), whereas CO21 uses two different source vectors on separated ends. Taking \(w=u+v\) introduces same-side mark configurations and their fourth deficits. Indeed, as \(\ell\to\infty\) the two terminal dimers become independent, and the normalized fourth deficit of their sum tends to
\[
 \frac{1+3t}{2(1+t)}>0.
\tag{CO22}
\]
For one dimer, \(E(\sigma_a+\sigma_b)^4=8(1+t)\), so its normalized deficit is \((1+3t)/(1+t)\); the sum of two independent equal-variance copies has half that value. The path construction therefore does not make the same-source right side vanish. It is not represented as a counterexample to CO1.

The self terms retained by a positive same-source average might compensate the nonuniform fixed-mark factor. A proof exploiting such compensation, or a different exact family disproving it, remains to be found. No fourth-cumulant coupling monotonicity or sourced-current FKG statement is inserted to supply that missing step.

## 6. Source and verification boundary

The complete [deletion-geometry.md](deletion-geometry.md) was read for this task. The original \(Q_w\) normalization, retained diagonal marks, and DG4 deletion identity are unchanged. The companion `complement_response` branch supplied its newly reconstructed AF Lemma 5.4 bridge estimate and precise law; that estimate motivated the overlap question but is not a premise of CO2–CO22. This note does not claim to have completed a second independent reading of the AF paper.

The new primary-source check was Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and phi-four models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4): Section 3.2 through (3.14), Appendix A.1 including Lemma A.1 and Corollary A.2, and the beginning of Appendix A.2 identifying the multi-point estimate. The dimension-independent finite factorization and disentangling direction are the adopted parts. No dimension-four mixing or triviality theorem is transferred to the target dimension. The explicit proof CO6 supplies the required finite set version and all deleted-mark conventions.

All path calculations are analytic consequences of independent edge parities on a tree. No random numerical scan, fitted estimate, or repeated old test was performed. The requested same-source reverse bound remains unresolved; the retained output is the exact enlargement identity, its nonnegative remainder, and two rigorous exclusions of stronger proposed shortcuts. Non-author review is pending at the author draft freeze.
