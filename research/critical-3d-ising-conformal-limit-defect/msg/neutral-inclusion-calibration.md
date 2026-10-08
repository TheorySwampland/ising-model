# Conditional neutral inclusion in the square calibration

Research date: 2026-10-08. The induced cubic family in [neutral-root-conditioning-obstruction.md](neutral-root-conditioning-obstruction.md) does not give a counterexample to conditional neutral inclusion, occupation, or radius comparison. On this family, the neutral vertex set at the distinguished root is stochastically dominated by the vacuum residue root component, both when conditioning that the root belongs to the charged skeleton and when conditioning that it belongs to the terminal block core. This is an exact theorem for that family, not a general conditional-domination theorem.

The complete-record obstruction remains valid. Its zero-edge constraints exclude vacuum configurations that contribute to the inclusion event considered here.

## Fixed graph and parameter

Retain exactly the four source positions, unit weights, and fixed smooth-profile realization of the linked construction. Its core is the square with opposite hubs

\[
x=(0,0,0),\qquad y=(1,1,0),
\]

and the other two vertices

\[
a=(1,0,0),\qquad b=(0,1,0).
\]

One fixed source leaf is attached at \(x\), and three fixed source leaves are attached at \(y\). The old square and the four source-leaf edges have tangent \(t\in(0,1)\). Put

\[
w=t^2,\qquad c=t^4.
\tag{1}
\]

The two added source-free paths run between \(a\) and \(b\), with disjoint interiors, and have effective tangent products \(u,v\in(0,1)\). Their degree-two interiors contract exactly in the residue expansion, preserving all occupied connectivity among the retained vertices. Let \(B\) be the union of their vertices with \(a\) removed, so \(b\in B\).

The formulas below hold for arbitrary positive \(u,v<1\) on this contracted graph. In the original induced cubic family, every present edge has the same coupling \(\beta=\beta_c\), the two path lengths are \(4L+2\) and \(2L+2\), and

\[
u=t^{4L+2},\qquad v=t^{2L+2},\qquad |B|=6L+3.
\tag{2}
\]

No source location, weight, or profile changes with \(L\).

For the algebra write

\[
\alpha=1+uv,\qquad \zeta=u+v,\qquad
h=1+w^2,\qquad g=\frac{2w}{h},
\]
\[
\mathcal H=h\alpha+2w\zeta=h(\alpha+g\zeta),
\qquad M=2uv+u^2v^2=\alpha^2-1.
\tag{3}
\]

Here \(h>1\), \(0<g\le1\), and all normalizers used below are positive.

## Charged root normalizer

After contracting the two old length-two paths from \(a\) to \(b\), the vacuum Ising parity polynomial is the even-subset polynomial of four parallel path weights \(w,w,u,v\):

\[
\mathcal H
=1+w^2+2w(u+v)+uv+w^2uv.
\tag{4}
\]

Consequently the vacuum residue normalizer is \(\Psi_0=\mathcal H^2\).

For the spin correlation between \(x\) and \(y\), odd parity at each hub selects one of its two old incident square edges. The two choices using the same intermediate vertex require an even subset of the added paths; the other two choices require an odd subset. Thus the Ising source numerator is

\[
2w(1+uv)+2w(u+v)=2w(1+u)(1+v).
\]

The one-plus-three arrangement of the four source leaves gives \(Q=2cG(x,y)\): the four-spin moment is \(cG(x,y)\), and each of the three pair products has that same value. Since \(Q=2\mathcal A/\Psi_0\), the full charged residue numerator, with its common leaf factor removed, is

\[
A_{\rm ch}=\frac{\mathcal A}{c}
=2w(1+u)(1+v)\mathcal H
=2w(\alpha+\zeta)\mathcal H.
\tag{5}
\]

Let \(K_{\rm sk}\) be the charged skeleton and \(C_{\rm term}\) its terminal block core, as defined in the linked construction. Write

\[
\mathscr O_a^{\rm sk}=\{a\in K_{\rm sk}\},\qquad
\mathscr O_a^{\rm core}=\{a\in C_{\rm term}\}.
\]

If \(a\notin K_{\rm sk}\), every old square edge incident to \(a\) and both added paths have zero residue. The source flow then uses the old path through \(b\), contributing weight \(w\). Hence the charged numerator restricted to \(\mathscr O_a^{\rm sk}\), with the leaf factor removed, is \(wD_{\rm sk}\), where

\[
D_{\rm sk}=2(\alpha+\zeta)\mathcal H-1.
\tag{6}
\]

The root is outside the terminal core precisely when its two old incident square edges have zero residue. Indeed, if both are active they give a simple source-to-source path through \(a\); if exactly one is active, zero divergence at \(a\) forces an active added path to \(b\), again giving such a source path. When both old edges are zero, the source flow uses \(xby\), and the two added paths form an unrestricted neutral two-path cycle attached at \(b\). Its vacuum normalizer is \((1+uv)^2=\alpha^2\). Thus the core-restricted numerator is \(wD_{\rm core}\), where

\[
D_{\rm core}=2(\alpha+\zeta)\mathcal H-\alpha^2,
\qquad D_{\rm sk}=D_{\rm core}+M.
\tag{7}
\]

This calculation distinguishes the two root events; their conditional laws are not identified.

## The neutral set has two possible values

Let \(\mathcal N_a\) be the source-free neutral vertex set attached at \(a\), as in [neutral-branch-domination.md](neutral-branch-domination.md). On this graph,

\[
\mathcal N_a\in\{\varnothing,B\}.
\tag{8}
\]

To verify this, an active added path connects all its internal vertices to \(b\) after \(a\) is removed. A neutral component containing any such vertex must therefore contain \(b\). Both old edges \(bx,by\) must then be zero, because \(x\) and \(y\) are connected to their forced source leaves. Conservation at \(b\) forces both added paths to be active with opposite residues. Conversely, those conditions give exactly the neutral branch \(B\). Components using an old edge from \(a\) contain an original source and cannot be neutral.

The three allowed active residue pairs on the two added paths are \((1,3)\), \((3,1)\), and \((2,2)\). Their total weight is \(M=2uv+u^2v^2\). The surviving source flow uses the old path \(xay\), with weight \(w\). Thus the charged numerator of \(\{\mathcal N_a=B\}\) is \(cwM\). This event forces both root events above, so

\[
\boxed{
p_{\rm core}:=\rho(\mathcal N_a=B\mid\mathscr O_a^{\rm core})
=\frac{M}{D_{\rm core}},
\qquad
p_{\rm sk}:=\rho(\mathcal N_a=B\mid\mathscr O_a^{\rm sk})
=\frac{M}{D_{\rm sk}}
\le p_{\rm core}.
}
\tag{9}
\]

## Vacuum inclusion numerator

Let \(C_a^0\) be the vacuum nonzero-residue component of \(a\). Every interior vertex of an added path has degree two, so

\[
\{B\subseteq C_a^0\}
=\{\text{both added paths carry nonzero residue}\}.
\tag{10}
\]

When the added paths inject net residue \(q\) between \(a,b\), the old square must carry the opposite residue. Its two equal path weights \(w,w\) give the normalizers

\[
Z_0=h^2,\qquad Z_1=Z_3=2wh,\qquad Z_2=4w^2.
\tag{11}
\]

Enumerating the nine pairs of nonzero added-path residues gives the inclusion numerator:

| Added-path residue pair | Total path weight | Old-square factor |
| --- | --- | --- |
| \((1,3),(3,1),(2,2)\) | \(M\) | \(Z_0\) |
| \((1,1),(3,3)\) | \(2uv\) | \(Z_2\) |
| \((1,2),(3,2),(2,1),(2,3)\) | \(2uv(u+v)\) | \(Z_1=Z_3\) |

Therefore

\[
Z_B=Mh^2+8uvw^2+4uv\zeta wh,
\qquad
q_B:=\nu^0(B\subseteq C_a^0)=\frac{Z_B}{\mathcal H^2}.
\tag{12}
\]

The vacuum inclusion event permits nonzero old-square connections and net residues \(1,2,3\) from the added paths. Those configurations were excluded by the complete neutral record that fixed \(bx,by\) to zero.

## Exact conditional domination on this family

The denominator comparison is a polynomial identity with nonnegative coefficients:

\[
\begin{aligned}
D_{\rm core}-\frac{\mathcal H^2}{h^2}
={}&2w^2\alpha^2
+2[h+g(h-1)]\alpha\zeta\\
&+g(2h-g)\zeta^2\ge0.
\end{aligned}
\tag{13}
\]

It follows by substituting \(\mathcal H=h(\alpha+g\zeta)\) into (7). Every displayed coefficient is nonnegative because \(h\ge1\) and \(0<g\le1\). Since \(Z_B\ge Mh^2\), equations (9), (12), and (13) give

\[
\boxed{
p_{\rm sk}\le p_{\rm core}
\le\frac{Mh^2}{\mathcal H^2}
\le q_B.
}
\tag{14}
\]

This proves more than the inclusion bound for \(B\). Under either root conditioning, the neutral set is the Bernoulli random set taking values \(\varnothing,B\). Sample the vacuum root component first. On \(\{B\subseteq C_a^0\}\), retain \(B\) with independent probability \(p_{\diamond}/q_B\), and otherwise take the empty set, where \(\diamond\in\{\mathrm{sk},\mathrm{core}\}\). Equation (14) makes this a valid coupling, and its neutral set is contained in \(C_a^0\setminus\{a\}\). Consequently, on this graph family,

\[
\boxed{
\mathcal L_\rho(\mathcal N_a\mid\mathscr O_a^{\diamond})
\preceq\mathcal L_{\nu^0}(C_a^0\setminus\{a\}),
\qquad \diamond\in\{\mathrm{sk},\mathrm{core}\},
}
\tag{15}
\]

where \(\preceq\) denotes stochastic domination for inclusion of vertex sets. Thus every conditional finite-set inclusion probability, nonnegative weighted occupation moment, and increasing radius event obeys the corresponding vacuum bound in this calibration. If either added tangent is zero, the neutral set is empty and the comparison extends directly.

## Long-path limit and scope

As \(u,v\downarrow0\) with \(w\) fixed,

\[
p_{\diamond}\sim\frac{2uv}{1+2w^2},
\qquad
q_B\sim2uv\left(1+\frac{4w^2}{(1+w^2)^2}\right).
\]

The limiting conditional-to-vacuum inclusion ratio is therefore

\[
\boxed{
\lim\frac{p_{\diamond}}{q_B}
=\frac1{(1+2w^2)(1+g^2)}<1,
\qquad g=G_{G_0}(a,b)=\frac{2w}{1+w^2}.
}
\tag{16}
\]

This confirms the proposed limiting calculation, with no requirement on the relative rates at which \(u\) and \(v\) vanish.

For the uniform cubic family, \(\mathcal H/h=\alpha+g\zeta\ge1\), so (13) also gives \(D_{\rm core}\ge1\). Hence

\[
p_{\diamond}\le M\le3uv=3t^{6L+4},
\]
\[
\mathbb E_\rho\bigl[|\mathcal N_a|^m\mid\mathscr O_a^{\diamond}\bigr]
\le3(6L+3)^m t^{6L+4},\qquad m\ge1.
\tag{17}
\]

The source profiles remain fixed in this limit. The only neutral lobe in the calibration has radius \(L+1\) about \(a\), while its conditional occurrence probability decays exponentially in \(L\).

The complete-record comparison from the earlier note and the inclusion comparison here concern different events and are consistent. This calculation shows that the earlier family cannot refute conditional inclusion, occupation, or radius control. It does not prove (15) for general critical configurations or for arbitrary adaptive terminal cores. No numerical scan, changed source profile, or historical-novelty claim is used.
