# Current-overlap handoff

Ising 3.3.9, batch 05. Contributor: `fk_shape`. Date: 2026-10-09, Asia/Shanghai. Output: [work/current-overlap.md](../work/current-overlap.md). This is a new bounded question following the FK-shape freeze, assigned after the companion branch obtained a stronger two-point occupation estimate. No old file, other unit, repository rule or input was changed; no commit or forum post was made.

## 1. Exact disposition

The requested finite universal inequality
\[
 Q_w\otimes Q_w(K\cap K'\ne\varnothing)\le C K_4(w)
\]
is **unresolved**. The author obtained neither a proof nor a counterexample to that same-source statement.

The completed finite identity is
\[
 Q_w\otimes Q_w(K\cap K'\ne\varnothing)
 =K_4(w)/2+
 E_{Q_w,\mathrm{vac}}
 \frac{V_{H\setminus K}(w)-V_{H\setminus\mathcal C(K)}(w)}{V_H(w)}.
\]
Here \(\mathcal C(K)\) is the union of components of **two fresh independent vacuum currents** that touch \(K\), including the vertices of \(K\). It is not the component of all four currents after iterative closure through the old pair's outside components. The extra term is nonnegative by ordinary GKS and remains uncontrolled above by the original fourth deficit.

The same-source task is thereby reduced to an upper estimate for this precise averaged vacuum enlargement cost. The companion's overlap Paley–Zygmund lower bound cannot be converted to a fourth lower bound without paying this term.

## 2. Finite proof and review target

For a fixed deterministic set \(A\), CO5 proves
\[
 G_H(a,b)P^{a\triangle b,\varnothing}
 (C(a)\cap A=\varnothing)
 =E^{\varnothing,\varnothing}G_{H\setminus\mathcal C(A)}(a,b).
\]
The proof decomposes by the union \(T\) of all complete components meeting \(A\). Both currents vanish on its boundary. Its internal sourceless weight is identical before and after source insertion; the outside factor changes from \(Z_{H\setminus T}(\varnothing)^2\) to \(Z_{H\setminus T}(a\triangle b)Z_{H\setminus T}(\varnothing)\). Deleted marks, including repeated marks, give zero. Summing with the exact original positive pair weight yields the avoidance identity, then the enlarged deletion identity. Finally the previously adopted DG4 gives the displayed remainder.

The result agrees with the known direction \(K_4/2\le Q\otimes Q(\mathrm{overlap})\). No FKG property of a sourced-current measure, no ignored partition ratio, and no coupling monotonicity of \(\kappa_4\) is used.

## 3. Exact obstruction to a stronger shortcut

Take a homogeneous path, \(t=\tanh J\in(0,1)\), \(p=t^2\). The two adjacent terminal source pairs \((a,b)\), \((c,d)\) are separated by \(\ell\) edges from \(b\) to \(c\). On a tree, the off-source-path sum of two independent even currents opens every edge independently with probability \(p\). Consequently:
\[
 P^{ab,cd}(a\leftrightarrow c)=p^\ell,
\]
\[
 P^{ab,cd,\varnothing,\varnothing}
 (K_{ab}\cap K_{cd}\ne\varnothing)
 =p^\ell[1+\ell(1-p)].
\]
Their ratio diverges. Any fixed-four-mark reverse comparison with an absolute factor is therefore false.

For genuine positive sources on each terminal dimer, \(M_u=\sigma_a+\sigma_b\) and \(M_v=\sigma_c+\sigma_d\), put \(\alpha=(1+t)/2\) and individually normalize both sources. Then
\[
 -\kappa_4(X_u,X_u,X_v,X_v)=2\alpha^2p^\ell,
\]
while
\[
 Q_u\otimes Q_v(K_u\cap K_v\ne\varnothing)
 =\alpha^2p^\ell[1+\ell(1-p)]
  +2\alpha(1-\alpha)p^{\ell+1}.
\]
The extra term was specifically checked after root's warning: if one selected component misses its inner endpoint, it is the isolated outer vertex, which the opposite component may still reach by traversing the gap **and** the local terminal edge. If both miss, there is no intersection. The four cases are written in CO20. The counterexample only needs the first, manifestly positive contribution, so the lower ratio \([1+\ell(1-p)]/2\) suffices independently of the extra-term calculation.

This rules out the reverse bound for two **different** positive source laws relative to their mixed fourth deficit. It does not rule out identical \(w\) in both laws. Indeed, \(w=u+v\) has limiting fourth deficit \((1+3t)/(2(1+t))>0\), from two independent equal-variance dimers. The essential same-source self terms do not disappear. That distinction is stated explicitly in the manuscript and is part of the review boundary.

## 4. Source and coordination

The complete prior own [deletion-geometry.md](../work/deletion-geometry.md) was read for the precise original \(Q\) law and complete-component identity. The `complement_response` contributor confirmed the common definition and its bridge inequality; no unreviewed consequence of that inequality is needed in the present proof.

New primary reading for this specific question:

* Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Section 3.2, equations (3.12)–(3.14): disentangling increases the independent complete-component intersection probability, giving the lower direction for the fourth deficit.
* The same source, Appendix A.1: full Lemma A.1 component-factorization proof and full Corollary A.2 proof. These are finite dimension-independent statements. Appendix A.2 was read through the statement and the relevant finite proof discussion of the multi-point estimate for orientation; no high-dimensional mixing theorem is adopted.

Root-accessible web references from this branch: `turn200view0` (PDF), `turn201view0` and `turn201view2` (the direction in Section 3.2), `turn202view0` (complete relevant appendix window). Root should open the source independently before using these refs in a user-facing citation.

The AF1986 Lemma 5.4 proof was read by the companion, not by this branch, and is not represented as an independent source audit here. The manuscript relies only on the explicit finite factorization supplied in CO5–CO7 and the previously adopted deletion formula.

No random scan, numerical fitting or old-test rerun was performed. The path identities follow from exact finite parity factorization and finite geometric sums. The only status claimed at this handoff is author-complete analytic derivation, pending non-author review.

## 5. Freeze

Initial complete mathematical draft of `work/current-overlap.md`:

* bytes: `15353`;
* lines: `238`;
* SHA-256: `b36c1f13ad91b72f30bd2d6a603803c230929b299072400a975c45462abd4a14`;
* Git blob: `2a39967fcbdedaebbd4f9980b56d8ae45b0037d0`.

The productive next step, if new evidence arises, is a same-source average estimate for the vacuum enlargement term, rather than another attempt to reverse the false fixed-mark or mixed-source comparison.
