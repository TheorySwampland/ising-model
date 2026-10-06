# What the bridge bound changes in Panis's annulus argument

Written 2026-10-06. This is a targeted check of whether the uniform bridge estimate and the exterior-cluster exchange in [the annealed note](annealed-domain-mixing.md) make Panis's first-current source-change mixing quantitative. The exchange controls complete rooted single-current records, including nonlocal events, and gives a direct annulus comparison that avoids the random deleted-backbone graph. It does not, through this comparison, remove the qualitative vacuum annulus input. The completed annealed proof, checker, and output are unchanged.

**Subsequent sharpening, 2026-10-06.** [Adaptive spectral regularity](adaptive-spectral-regularity.md), with [independent review](review-adaptive-spectral-regularity.md), allows every fixed \(0<\kappa<1/3\) in place of the convenient exponent used below. In particular the inner-ball comparison holds for \(r=\lfloor m^\alpha\rfloor\) with any fixed \(0<\alpha<1/6\). The root-record coupling and the separate vacuum crossing term keep exactly the scope established here; no quantitative exterior odd-source mixing is inferred.

## 1. The actual event and probability law

The primary source is [Panis, arXiv:2406.15243v1, §5](https://arxiv.org/html/2406.15243v1#S5), especially Definition 5.5 and equations (5.11)–(5.27). With \(n\le m\le M\le N\), the switched currents have laws \(\mu^{x_i u_i}\) and \(\mu^{u_i y_i}\), where \(x_i\) is near the origin, \(u_i\) lies in an intermediate annulus, and \(y_i\) is far away.

The event \(F_i\) in (5.12) is a crossing of \(\operatorname{Ann}(n,m)\) by **any** component of the second current. It is not restricted to the component containing \(u_i,y_i\). After removing the backbone, the term in (5.18) is an average of

\[
\mu^{\varnothing}_{\overline\gamma^{\,c},\beta}
  (\partial\Lambda_n\longleftrightarrow\partial\Lambda_r).
\tag{1}
\]

Equations (5.19)–(5.21) dominate (1) by a homogeneous critical FK annulus event and then use Theorem 5.1, absence of an infinite FK cluster, with \(n\) fixed before \(r\) grows. Thus the remaining term concerns a sourceless current on a backbone-dependent deleted-edge graph. Figure 4 explicitly includes a string of loops when the backbone itself stays away.

## 2. Complete rooted records and the direct annulus comparison

All statements from here using the exponent \(1/191\) concern exactly the homogeneous critical free state on \(\mathbb Z^3\). They are not asserted uniformly on Panis's near-critical interval.

For a finite vertex set \(S\), let \(\mathcal R_S(n)\) be the complete record of all support components of a single current \(n\) that intersect \(S\): their vertex sets, their internal integer edge counts, and the zero crossing edges. This is a measurable random rooted record. Under the specified critical laws these components are almost surely finite.

**Theorem.** Let \(u\ne y\) and \(Q=\mu_\varnothing\otimes\mu_{uy}\), with \(C_u\) its distinguished union component. Then

\[
\boxed{
\left\|
\mathcal L_{\mu_{uy}}(\mathcal R_S)
-\mathcal L_{\mu_\varnothing}(\mathcal R_S)
\right\|_{\rm TV}
\le Q(C_u\cap S\ne\varnothing)
\le\sum_{z\in S}\frac{G(z-u)G(z-y)}{G(u-y)}.
}
\tag{R1}
\]

In particular its right side is at most \(C|S|\ell^{-1/191}\), where \(\ell=\operatorname{dist}_\infty(S,\{u,y\})\ge1\). The finite-graph inequality also holds before imposing the homogeneous critical assumptions.

**Proof.** Use the exterior-exchange coupling from Theorem 4 of the annealed note: \(n_0\) has vacuum law and \(\widetilde n_{uy}\) has source law. Both currents have zero count on every edge crossing \(C_u\), and they agree on every edge outside it. If \(C_u\cap S=\varnothing\), a path from \(S\) in either current cannot enter \(C_u\). Thus every component rooted in \(S\) lies outside \(C_u\), and its vertex set and all its counts agree in the two currents, including its incident zero edges. Their complete records coincide. The coupling inequality proves the first bound, and a union bound with rooted switching proves the second. The prescribed infinite joint exchange law was already proved by fixed-component cylinder passage; no new continuity assertion about a nonlocal record map is needed.

This controls every event determined by the complete rooted single-current record, uniformly over its spatial reach. It does not compare the entire configurations: the far-source parity makes \(\mu_{uy}\) and \(\mu_\varnothing\) globally singular. It also does not compare an arbitrary connection after adding another independent current. That additional current can cross the boundary of \(C_u\), whose crossing edges were zero only in the two coupled currents. Therefore (R1) does not itself couple the global four-source union connection from the conformal problem.

Write

\[
\mathcal A(n,r)=
\{\partial\Lambda_n
\longleftrightarrow\partial\Lambda_r
\text{ by current edges inside }\Lambda_r\},
\qquad
v_0(n,r)=\mu_\varnothing(\mathcal A(n,r)).
\]

The event is determined by the finite edge set \(E(\Lambda_r)\). Allowing a path anywhere in the lattice gives the same event: stop that path at its first hit of \(\partial\Lambda_r\).

Taking \(S=\partial\Lambda_n\) in (R1) gives, for every outer radius \(R>n\) and \(\|u\|_\infty,\|y\|_\infty\ge m>n\),

\[
\boxed{
\left|
\mu_{uy}(\mathcal A(n,R))-v_0(n,R)
\right|
\le C n^2(m-n)^{-1/191}.
}
\tag{R2}
\]

The bound is uniform in \(R\), since the whole rooted record determines the crossing event for every radius. In particular the event \(F_i\) of Panis (5.12), with \(R=m\), satisfies the sharpest replacement supplied by this coupling:

\[
\boxed{
\mu_{uy}(\mathcal A(n,m))
\le v_0(n,m)+C n^2(m-n)^{-1/191}.
}
\tag{R3}
\]

The source correction is quantitative; the vacuum crossing probability retains its unspecified decay.

### 2b. A separate comparison on an entire growing observation ball

For general observables of every edge in a ball, rather than observables of complete components rooted in its smaller interior, the original local comparison remains useful:

\[
\left\|\mu_{uy}|_{E(\Lambda_r)}
-\mu_\varnothing|_{E(\Lambda_r)}\right\|_{\rm TV}
\le Cr^2(m-r)^{-1/191},
\qquad n<r<m.
\tag{R4}
\]

Indeed agreement holds when \(C_u\) avoids the whole ball, and a first entry into it hits \(\partial\Lambda_r\). This is a statement about all edge events in the ball, with a larger support cost than (R2).

Let \(1\le n<r<m\) and \(\|u\|_\infty,\|y\|_\infty\ge m\), with \(u\ne y\). Then

\[
\boxed{
\mu_{\{u,y\}}(\mathcal A(n,m))
\le v_0(n,r)+C r^2(m-r)^{-1/191}.
}
\tag{2}
\]

**Proof.** The first-hit observation gives \(\mathcal A(n,m)\subset\mathcal A(n,r)\). Under the exterior-exchange coupling of Theorem 4 in the annealed note, couple a vacuum current \(n_0\) to a current \(\widetilde n_{uy}\) with sources \(u,y\). They agree on \(E(\Lambda_r)\) whenever the reference union component \(C_u\), sampled under \(\mu_\varnothing\otimes\mu_{uy}\), avoids \(\Lambda_r\). Therefore

\[
\mu_{uy}(\mathcal A(n,m))
\le v_0(n,r)+
Q^{\varnothing,uy}(C_u\cap\Lambda_r\ne\varnothing).
\]

Since \(u\) lies outside \(\Lambda_r\), a first entry into this box hits its inner vertex boundary. The rooted switching identity and the proved uniform bridge bound give

\[
\begin{aligned}
Q^{\varnothing,uy}(C_u\cap\Lambda_r\ne\varnothing)
&\le
\sum_{z\in\partial\Lambda_r}
\frac{G(z-u)G(z-y)}{G(u-y)}\\
&\le C|\partial\Lambda_r|(m-r)^{-1/191}
\le Cr^2(m-r)^{-1/191}.
\end{aligned}
\]

This proves (2) for full current counts and includes every crossing component. No backbone restriction, regular-scale requirement on \(u\), or conditional current law on a random graph is used.

For fixed \(n\), the established domination by critical FK implies \(v_0(n,r)\to0\). Formula (2) consequently reproduces the qualitative conclusion by first choosing \(r\), then choosing \(m\). For example one may take \(r=\lfloor m^\alpha\rfloor\), \(0<\alpha<1/382\), to make the explicit second term tend to zero. This gives no quantitative rate for the first term. In the regular-source geometry used by Panis, his backbone error \(Cr^2/m\) is stronger than the explicit error in (2); the advantage of (2) is its directness and source-position uniformity, not an improved exponent. The rooted-record argument (R3) removes this intermediate radius altogether.

## 3. Why the vacuum term cannot be dropped

The bridge observable

\[
q(z;u,y)=Q^{\varnothing,uy}(z\in C_u)
=\frac{G(z-u)G(z-y)}{G(u-y)}
\]

only records the distinguished source component. Vacuum loops are unchanged by exchanging currents outside it. The exchange makes their contribution explicit rather than bounding it by a source-component probability.

There is an exact countercheck in the actual critical law. For fixed \(n<r\), choose a simple finite lattice path \(\gamma\) from \(\partial\Lambda_n\) to \(\partial\Lambda_r\), contained in \(\Lambda_r\), and let \(K=V(\gamma)\). Require current count two on every edge of \(\gamma\) and zero on every other edge incident to \(K\). This is a sourceless local configuration. Its probability is

\[
\delta_K\left(\frac{\beta_c^2}{2}\right)^{|\gamma|}>0,
\qquad
\delta_K=\mu_\varnothing
  (n_e=0\text{ on every edge incident to }K)>0.
\tag{3}
\]

The finite identity follows by separating the exterior partition function; its infinite passage is the fixed-hole identity already justified in §3 and §5 of the annealed note. This event implies \(\mathcal A(n,r)\), so \(v_0(n,r)>0\).

The rooted-record theorem, or the earlier local total variation theorem, now gives, as both \(u,y\) leave every fixed box,

\[
\mu_{uy}(\mathcal A(n,r))\longrightarrow v_0(n,r)>0,
\qquad
Q^{\varnothing,uy}(C_u\cap\Lambda_r\ne\varnothing)\longrightarrow0.
\tag{4}
\]

Hence the full fixed-annulus crossing probability cannot be replaced by a constant times that reference source-hit probability. This is a countercheck to the proposed event substitution, not a lower bound preventing decay when \(r\) itself grows.

An elementary two-point estimate does not close the remaining gap either. Add an independent vacuum current, use switching, and then take a union bound:

\[
\begin{aligned}
v_0(n,r)
&\le
Q^{\varnothing,\varnothing}
 (\partial\Lambda_n\longleftrightarrow\partial\Lambda_r)\\
&\le
\sum_{\substack{z\in\partial\Lambda_n\\w\in\partial\Lambda_r}}
G(z-w)^2
\le C\frac{n^2r^2}{(r-n)^2}.
\end{aligned}
\tag{5}
\]

The critical infrared bound used in the last line does not make (5) vanish at fixed \(n\) as \(r\to\infty\). The new \(q\)-bound concerns a different ensemble. For a bounded function \(H\) of the union current, switching gives exactly

\[
E^{\varnothing,\varnothing}
 [H(n_1+n_2)\mathbf1_{\{z\leftrightarrow w\}}]
=G(z-w)^2 E^{zw,zw}[H(n_1+n_2)].
\tag{6}
\]

Thus marking a vacuum connection produces two currents each with the same pair of sources. It does not produce the \((\varnothing,uy)\) bridge ensemble with two remote sources that is controlled by Theorem 3.

Nor can one apply the homogeneous bound inside (1) without a new argument. The finite algebraic coupling remains valid on a deleted graph, but its bound contains that graph's ratio \(G^{\rm del}_{zu}G^{\rm del}_{zy}/G^{\rm del}_{uy}\). GKS reduces both numerator and denominator and does not control their ratio. On a path graph, a vertex between the two sources has ratio one, irrespective of its distance from them.

## 4. The other annulus and the exterior observation

The first-current source-change estimate in Panis (2.10) compares laws on **all** edges exterior to \(\Lambda_N\). The observation may include the far source \(y\). It is not a fixed source-free observation window. In particular, if all edges incident to \(y\) are observed, the current with sources \(x,y\) and the vacuum have opposite parity there, so their observed laws have total variation one. A triangle comparison of each with the vacuum cannot prove the desired comparison between \(xy\) and \(x'y\).

Panis also controls the outer crossing \(H_i\) in (5.11), including source-free components. At criticality his conditioned-FK argument in (5.25) at least gives

\[
\mu_{xu}(\mathcal A(M,N))
\le
\frac{\phi_{\beta_c}
(\partial\Lambda_M\leftrightarrow\partial\Lambda_N)}
{G(x-u)}
\le C M^2\,
\phi_{\beta_c}
(\partial\Lambda_M\leftrightarrow\partial\Lambda_N),
\tag{7}
\]

for \(x,u\in\Lambda_M\), \(M\ge1\), using the established critical lower two-point bound. This improves the displayed denominator control when restricting to exactly \(\beta_c\), but still leaves a qualitative FK annulus term. The sourceless cases (5.23) and (5.26) leave the same type of term.

Finally, the regular-scale concentration error (5.7) is \(C/\sqrt{|\mathfrak K|}\), where the scale count is logarithmic. Even a quantitative annulus replacement would have to be combined with this scale selection and the source-weight comparisons (5.33), (5.37); it would not by itself give a pointwise first-order conformal estimate.

## 5. What is and is not established

Equation (R1) proves quantitative comparison of complete rooted single-current records, including all radii at once. Its consequence (R3) replaces the inner crossing estimate at criticality with a measurable vacuum remainder and an explicit source correction; (R4) separately controls an entire growing observation ball. Equations (3)–(6) identify why the vacuum remainder cannot be erased by the new bridge result. They do not prove a general impossibility of deriving stronger mixing from further identities.

The present inputs do not provide a quantitative decay of the remaining vacuum or FK annulus crossing probability, or a signed identity that makes its contribution cancel in the source-change comparison. Consequently this targeted adaptation does not yield a quantitative first-current exterior mixing modulus. It also leaves open a weak conformal route based on a more precise signed conservation law, which need not require pointwise \(o(1/L)\) source differences.
