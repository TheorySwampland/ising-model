# Odd boundary ports: two false shortcuts and a weighted replacement

Written 2026-10-06. This tests whether the proved two-point relative regularity can be transferred directly to a multipoint correlation with one moved source and a fixed odd set of remote boundary ports. Two tempting inequalities fail on explicit finite nonuniform ferromagnets, including adjacent moved vertices. A correct replacement retains a bounded current-cluster multiplicity. The response of that multiplicity is an additional quantity to estimate.

These are not counterexamples on the homogeneous critical cubic lattice. They rule out the proposed inequalities as general consequences of ferromagnetism alone. They do not rule out other valid inequalities, or estimates using additional critical lattice information.

## 1. Exact adjacent counterexample to the convex-envelope claim

Let \(P\) be odd, \(u,v\notin P\), and write \(g_A=\langle\sigma_A\rangle\), \(G_{ab}=g_{\{a,b\}}\). The proposed bound is

\[
\min_{p\in P}\frac{G_{up}}{G_{vp}}
\ \le\ \frac{g_{\{u\}\cup P}}{g_{\{v\}\cup P}}
\ \le\ \max_{p\in P}\frac{G_{up}}{G_{vp}}.
\tag{O1-false}
\]

Take five vertices \(0,1,2,3,4\), zero field, and the following positive edge couplings:

| Edge | \(e^{J_e}\) |
|---|---:|
| \(01\) | \(3\) |
| \(12\) | \(3/2\) |
| \(23\) | \(2\) |
| \(34\) | \(2\) |
| \(40\) | \(3\) |
| \(02\) | \(3/2\) |
| \(13\) | \(3/2\) |

Move the source from \(u=1\) to its neighbor \(v=3\), and take \(P=\{0,2,4\}\). Exact enumeration of all \(32\) spin configurations gives

\[
\frac{g_{1024}}{g_{3024}}=\frac{4811}{4945},
\qquad
\left(\frac{G_{10}}{G_{30}},\frac{G_{12}}{G_{32}},
\frac{G_{14}}{G_{34}}\right)
=
\left(\frac{5773}{5315},\frac{25769}{26215},
\frac{1063}{1061}\right).
\tag{O2}
\]

The multipoint ratio is strictly below all three pair ratios. An independent binary high-temperature expansion verifies every even correlation used in this example.

## 2. Absolute differences do not repair the missing normalization

The superficially weaker candidate

\[
|g_{\{u\}\cup P}-g_{\{v\}\cup P}|
\le
\sum_{p\in P}|G_{up}-G_{vp}|g_{P\setminus\{p\}}
\tag{O3-false}
\]

also fails. A second exact fixture uses six vertices, all \(15\) edges, \(u=0\), \(v=1\), and \(P=\{2,3,4\}\). Its rational \(e^{J_e}>1\) are retained in [the executable checker](../code/check_odd_port_ratio_counterexamples.py) and [exact output](../output/odd-port-ratio-counterexamples.json). All \(64\) spin weights are rational; no floating-point tolerance enters any assertion.

In this fixture the left side of (O3-false) is approximately \(0.00101991046\), while its right side is approximately \(0.00000202229\). The checker verifies the exact strict inequality

\[
|g_{\{u\}\cup P}-g_{\{v\}\cup P}|
>
500\sum_{p\in P}|G_{up}-G_{vp}|g_{P\setminus\{p\}}.
\tag{O4}
\]

Moreover every \(G_{up}>G_{vp}\), while \(g_{\{u\}\cup P}<g_{\{v\}\cup P}\). Thus even the sign of the multipoint response is not determined by those three pair responses on general finite ferromagnets. This example does not establish that every possible comparison with other constants or additional terms fails.

## 3. A correct weighted formula and its measurable remainder

Return to any finite connected zero-field ferromagnet with positive couplings. Set \(k=|P|\), \(f_x=g_{\{x\}\cup P}\), and \(h_p=g_{P\setminus\{p\}}\). For \(x\notin P\), define

\[
\omega_p(x)=\frac{G_{xp}h_p}{f_x},
\qquad
\Omega_x=\sum_{p\in P}\omega_p(x).
\tag{O5}
\]

The switching proof given in [the multiple-source note](multiple-remote-source-records.md), equations (2)–(3), applies with \(B=\{x\}\cup P\). It gives

\[
\omega_p(x)
=Q^{\varnothing,\{x\}\cup P}(x\leftrightarrow p)
\in(0,1],
\qquad
\Omega_x=E^{\varnothing,\{x\}\cup P}[K_x]\in[1,k],
\tag{O6}
\]

where \(K_x\) is the number of \(P\)-sources in the total-current component of \(x\). This number is odd and at least one. The upper bound \(\omega_p(x)\le1\) also follows from GKS. Thus these weights are positive but need not sum to one.

Pairing and GKS supply the valid bounds

\[
\boxed{
\left[\sum_{p\in P}\omega_p(u)\frac{G_{vp}}{G_{up}}\right]^{-1}
\le \frac{f_u}{f_v}
\le
\sum_{p\in P}\omega_p(v)\frac{G_{up}}{G_{vp}}.
}
\tag{O7}
\]

For example, the upper bound is just
\(f_u\le\sum_pG_{up}h_p\), divided by \(f_v\); exchange \(u,v\) for the lower bound. More informatively, normalizing by the actual total weight gives the exact factorization

\[
\boxed{
\frac{f_u}{f_v}
=
\left[
\sum_{p\in P}
\frac{\omega_p(v)}{\Omega_v}\frac{G_{up}}{G_{vp}}
\right]
\frac{\Omega_v}{\Omega_u}.
}
\tag{O8}
\]

The bracket is a true convex combination of pair ratios. The second factor, absent from (O1-false), is the ratio of the expected numbers of remote sources in the distinguished union component. Formula (O8) follows directly from
\(\sum_pG_{xp}h_p=f_x\Omega_x\), and is checked exactly on both fixtures.

One can instead retain an additive nonnegative pairing defect:

\[
D_x=\sum_{p\in P}G_{xp}h_p-f_x
=f_x(\Omega_x-1)\ge0.
\tag{O9}
\]

Then the full signed identity is

\[
\boxed{
f_u-f_v
=\sum_{p\in P}(G_{up}-G_{vp})h_p-(D_u-D_v).
}
\tag{O10}
\]

For three ports, \(D_x=-U_4(x,P)\), with the standard truncated four-point convention. For one port, \(\Omega_x=1\) and \(D_x=0\), recovering the ordinary two-point ratio exactly. For larger odd sets, \(D_x\) is the recursive-pairing defect, not a claim about a single cumulant.

## 4. What the actual critical two-point theorem supplies

The preceding identities and switching interpretations pass to the prescribed critical free laws with each finite \(P\), using the finite-source infinite-volume inputs already proved in the multiple-source note. In the homogeneous critical nearest-neighbor model on \(\mathbb Z^3\), let \(u,v\) be neighbors and all ports be at distance at least \(m\) from them. [Adaptive spectral regularity](adaptive-spectral-regularity.md) gives, for every fixed \(0<\kappa<1/3\),

\[
\varepsilon_m:=
\max_{p\in P}
\left|\frac{G_{up}}{G_{vp}}-1\right|
\le C_\kappa m^{-\kappa}.
\tag{O11}
\]

The constant is uniform in the finite port positions. From (O10) one obtains the rigorous but incomplete estimate

\[
\boxed{
\left|\frac{f_u}{f_v}-1\right|
\le k\varepsilon_m+\frac{|D_u-D_v|}{f_v}.
}
\tag{O12}
\]

Equivalently, when \(\varepsilon_m\le1/2\), (O8) gives

\[
\left|\log\frac{f_u}{f_v}\right|
\le 2\varepsilon_m+
\left|\log\frac{\Omega_v}{\Omega_u}\right|.
\tag{O13}
\]

These bounds separate the controlled pair response from the remaining signed change of the source-component multiplicity. The available estimate \(1\le\Omega_x\le k\) is not a modulus for \(\Omega_u-\Omega_v\). In the law defining \(\Omega_x\), the distinguished point \(x\) is itself a source, so the even-remote-source comparison to a vacuum observation window cannot be applied there. For three ports the missing term is precisely a four-point truncated response, rather than a quantity already covered by the two-point theorem.

This does not reopen the qualitative fixed-source-move result already obtained for four points. If \(P=\{a,b,c\}\), the switching representation gives

\[
D_x=2G_{xa}G_{bc}\,p_{xa;bc}.
\]

Using \(f_v\ge G_{va}G_{bc}\) and \(0\le p\le1\), one has

\[
\frac{|D_u-D_v|}{f_v}
\le 2\varepsilon_m+
2|p_{ua;bc}-p_{va;bc}|.
\tag{O14}
\]

For fixed local \(u,v\) and the other three sources escaping, the [annealed note](annealed-domain-mixing.md) already proves that the last difference tends to zero using Panis's qualitative mixing modulus. Thus the three-port ratio has qualitative zeroth-order continuity in that geometry. Formula (O14) gives no new rate for the last term.

The exponent \(\kappa<1/3\) controls the pair terms in (O12)–(O14), but the present formulas do not promote it to the missing quantitative odd-source modulus or to signed weak Ward cancellation. Controlling the remaining signed variation remains a possible research route; the finite counterchecks require that any proposed extension account for this multiplicity or impose additional model-specific information. No exterior odd-source mixing rate or conformal Ward identity follows from the formulas here.
