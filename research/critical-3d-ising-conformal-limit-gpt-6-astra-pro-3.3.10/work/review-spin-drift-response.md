# Nonauthor review of the reversible drift and changed-law information

Unit **Ising 3.3.10**, batch 09. Reviewer: root / Lacia.
Author reviewed: /root/spin_drift.
Initial reviewed main:
[spin-drift-response.md](spin-drift-response.md),
Git blob 882299c36e10d3a023dbb32e41ce72aedb07e348,
605 lines, 23185 bytes.

**Verdict: the complete SD1–SD37 mathematical chain passes.**
One time-version clarification was requested at SD17: the displayed
forward/reversed identity is used at deterministic, then rational
times; the path supremum follows by the cadlag version. This avoids
asserting simultaneous equality with incompatible left/right versions
at random jump instants. It does not change SD15 or its constant 10.
The author adopted it and read this review in full; final readback is
recorded in Section 7.

## 1. Actual scope and independence

The reviewer read the entire main, every proof and scope paragraph,
and independently reconstructed the rate classification, both
martingale identities, the changed-law conditional calculation,
Dirichlet comparison, actual-model entropy bound and finite-fiber
witness. SS1–SS38 and SS32a–b were fully read in this batch, as were
the full three required task/input documents. The unchanged SS
interfaces, rather than an assumed continuum field or deformed DLR
law, supply the local score.

Root's assignment suggested studying the signed/reversible split and
a quantitative changed-law criterion. The author independently
communicated the explicit path bound, information weight and
microscopic entropy obstruction before drafting. Root concurrently
develops the mesh-dependent auxiliary-parameter branch; it is not an
input to SD. This is a nonauthor analytic review with disclosed
candidate exchange, not a blind review. No old checker or numerical
test was rerun.

## 2. Sitewise classification and multiplier boundary

For a fixed off-site configuration, write
\(z_s=c(s)/(1-st)\). The equation
\(\rho c^x-c=q(s-t)\), with
\(\rho=(1-st)/(1+st)\), is exactly
\(z_{-s}-z_s=sq\).
Thus \(k=z_++z_-\) is off-site measurable and
\(z_s=(k-sq)/2\); positivity for both spins is equivalent to
\(k\ge|q|\). SD7 classifies the specified divergence at each site.
It correctly does not classify all generators with only the same
summed divergence.

For \(r=k(1-\sigma t)/2\), the original DLR ratio gives
\(\rho r^x=r\). The signed rate \(-a_x/2\) has divergence \(a_x\)
because \(\rho a_x^x=-a_x\). Hence the decomposition in SD8 has
the stated score, sign, and reversible piece.

For SD11, conditional centering gives
\(\mu[k(\sigma-t)G]=\frac12\mu[k(\sigma-t)(G-G^x)]\).
A flip changes each probe by \(-2b\sigma f_p(x)\).
The second factor therefore supplies the extra \(b\), and summing
the exact activity budget yields \(b^2a^{-4}\).
For a record, expand
\(HG-H^xG^x=(H-H^x)G+H^x(G-G^x)\).
This produces SD12 with precisely its displayed phase/cylinder
evaluation and factor \(-b/2\). Uniform boundedness of the record
does not remove its variation.

## 3. The entire reversible path and its constant

At each fixed mesh, condition on the common exterior of the finite
active set. The Gibbs weights are positive. Every generator in the
deterministic protocol has this same invariant reversible measure.
Starting from it keeps the marginal fixed even though the order of
the time-dependent generators need not commute.

Bayes' formula for a reversed short transition gives
\(\rho r_{T-u}^x=r_{T-u}\), so the reversed chain has the reversed
protocol. The predictable quadratic variation of each field
martingale is at most
\[
 V_a(f,T)=4b^2\int_0^T\sum_x\|k_{s,x}\|_\infty f_x^2\,ds.
\]
There is no field-moment hypothesis in this deterministic bound.

At each deterministic \(s\), the difference
\(\widehat M_T-\widehat M_{T-s}\) has endpoint part
\(U(X_0)-U(X_s)\) and drift part
\(-\int_0^sR_rU(X_r)dr\). Subtract it from \(M_s\).
The drift cancels and the difference is \(2(U(X_s)-U(X_0))\).
Use this first on the rational time set and the path versions as
specified in the requested clarification.

The elementary maximal inequality then gives
\[
 E\sup|\Delta U|^2
 \le\tfrac12 E\sup|M|^2+2E\sup|\widehat M|^2
 \le(2+8)V_a=10V_a.
\]
No spectral gap, irreducibility, mixing, or presumed original DLR
law after a nonreversible evolution was inserted.
For a different initial density, the full path density is exactly
\(g(X_0)\). Holder applied to the already controlled event proves
SD19, including its exponent \(1-1/p\).
The limitation to pure reversible blocks is essential and retained.

## 4. Changed-law information and square-root density

On an off-site fiber, the changed probabilities are \((1\pm u)/2\).
The coefficient of \(F^+-F^-\) in its reversible-generator
expectation is
\[
 \frac{k}{4}\{(1-u)(1+t)-(1+u)(1-t)\}
 =-\frac{k}{2}(u-t).
\]
This verifies SD21, including sign and factor, without substituting
the original DLR mean under the changed law. A bounded derivative
gives \(|F^+-F^-|\le2|b|\ell_x\).
Weighted Cauchy–Schwarz in space, then time, proves SD22–SD23.
Consequently \(b^2a^{-4}\int I_k ds\to0\) is precisely the stated
sufficient weak criterion. It neither bounds the random additive
functional nor licenses arbitrary path-dependent multipliers.

The normalization of the Dirichlet form in SD25 is correct.
Conditioning on the off-site coordinates gives
\[
 D_x=E_{\nu,\ne x}\frac{k}{4}(A-B)^2,\quad
 A=\sqrt{(1+u)(1-t)},\quad
 B=\sqrt{(1-u)(1+t)}.
\]
Since \(A^2-B^2=2(u-t)\), this is
\(E_{\nu,\ne x}[k(u-t)^2/(A+B)^2]\).
Cauchy–Schwarz gives \((A+B)^2\le4\), while
\((A+B)^2\ge2(1-ut)\ge2(1-t_*)\).
Thus
\(I_k/4\le D_k\le I_k/[2(1-t_*)]\), including \(u=\pm1\).
Zero-density fibers contribute zero and cause no division issue.

The universal bound \(I_k\le4\sum\|k_x\|_\infty\) only gives
\(CT|b|a^{-4}\) in SD23. The author correctly leaves the actual
time-dependent information estimate unproved.

## 5. Actual path entropy obstruction

The two processes start with the same full original law and leave
the same exterior fixed. Since \(c\le2r\), every permitted
\(c\)-jump is permitted by \(r\); both rates vanish when \(q=0\).
Conditional finite-chain path densities therefore give full-path
absolute continuity. Integrating over the common exterior yields
SD30 for the original infinite-volume path laws.

Where \(r>0\), the exact ratio is \(c/r=0\) or \(2\).
Its entropy cost per unit reference activity lies between
\(2\log2-1>0\) and 1. This validates both sides of SD31.

The lower activity uses a genuinely available original-model
coefficient: the only two-step path from \(x\) to \(x+2e_i\)
has intermediate point \(x+e_i\), so
\((KB)_{x,x+2e_i}=\beta M_{x,x+e_i}\).
The channel coefficient and all other terms of \(q_x\) are
independent of that distance-two spin. Original finite energy
therefore gives SD33 by
\(p_+|A+B|+p_-|A-B|\ge2p_*|B|\).
Conditioning at \(x\) separately gives SD34.
On a ball where a component of the fixed nonzero \(v\) is bounded
away from zero, the corrected edge weight is at least \(c/a\)
at at least \(ca^{-3}\) midpoints for every sufficiently small
real mesh. Thus the initial total \(r\)-activity is comparable
to \(a^{-4}\).

The radius-two lattice ball contains 25 sites.
A no-attempt event for all dominating clocks in that ball leaves
\(r_x\) unchanged even if surrounding spins move. This event is
independent of the initial configuration and has probability at
least \(e^{-Cs/a}\). With \(r_x\ge0\), it proves SD36 under the
actual nonreversible path measure.
Integrating gives \(ca^{-3}(1-e^{-CT/a})\); the upper bound is
\(CTa^{-4}\).
These are the full microscopic path entropies, not entropies of
the observed field path. The manuscript makes that distinction.

All lower constants use fixed-\(\lambda\) channel positivity.
They are not transported to root's separate varying-\(\lambda\)
family.

## 6. Finite-fiber witness and final boundary

For one fiber, \(L s=q+kt-(k+qt)s\). Solving the affine mean
equation proves SD37. The denominator is positive since
\(k\ge|q|>0\) and \(|t|<1\).
The first derivative at zero is \(q(1-t^2)\), independent of \(k\);
the second is \(-(k+qt)q(1-t^2)\), which depends on \(k\).
This establishes the exact scope of the witness without claiming
the full critical process is a two-state system.

The work pays a reversible path displacement and identifies a
specific unproved information budget for changed laws. It leaves
the signed drift, actual common nonzero stress amplitude, original
normalization and complete conformal scaling limit open.
The entropy obstruction is a valid failed-transfer record and is
not evidence against the original target.

## 7. Version readback

The author adopted the deterministic/rational-time clarification and
reported reading this entire review. The final main is Git blob
b95c8f52a2039c529de8d6640a6a106d7685f72f, 613 lines and 23689 bytes;
the final handoff is ffe71ee91c16294ea639c823646fd998bcb9f236.
Root read the complete corrected SD17 paragraph and its surrounding
martingale proof. The equation is used at deterministic times, hence
simultaneously at rational times, and the cadlag path supremum follows
by rational approximation. No equality at every random jump instant
is needed. All mathematical estimates remain unchanged.

Final verdict: PASS. The clarification is recorded rather than hidden
as a typographic change. No new critical-exponent, spectral, moment or path-law
premise was introduced; the limitations above remain in force.

