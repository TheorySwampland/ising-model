# Exterior sources after exposing a restricted mixed-current component

Research date: 2026-10-06. Inspected publication baseline: `4f7591a97d75f42cfaecf7561740dfea227d8fd7`. Original obligation investigated: O3, through the actual mixed-domain contact problem. This is a finite exact disintegration and a counterexample to a proposed free-exterior replacement. It does not prove or refute the desired mixed-current triangle inequality, and it gives no growing-scale positive fourth defect.

The second unit's mixed-current contact note already warns that complete-component source subadditivity cannot automatically be applied to components restricted to a smaller domain. This note makes that warning explicit: the exterior is a positive mixture of currents with induced sources on the omitted vertices, and the exact total-variation error of replacing it by a sourceless exterior is the mass of the nonempty source sectors. A four-cycle gives a nonzero closed-form witness. Nonempty source sectors also certify actual contact with the omitted set.

[Exact checker](../checks/check_restricted_boundary_sources.py) | [Report](../output/restricted-boundary-source-checks.json) | [Sources and scope](../input/sources/restricted-component-boundary-sources.json)

## 1. Fixed finite experiment

Let H be a finite graph with finite nonnegative pair couplings K_e, and let D be an induced vertex subset. Choose independent sourceless currents n on D and m on H, with weights

\[
 w_U(j)=\prod_{e\in E(U)}\frac{K_e^{j_e}}{j_e!},
 \qquad Z_U(B)=\sum_{\partial j=B}w_U(j),\qquad Z_U=Z_U(\varnothing).
 \tag{1}
\]

Write Z_U(B)=0 if the source set B is infeasible or is not contained in U. These are current partitions, with the empty-graph partition equal to one. All sums are absolutely convergent. Fix u in D and let C_u be its component using only edges of (n+m)|_D. A connection through O=H minus D is not permitted in the definition of C_u.

For S subset D containing u, write E_S={C_u=S}, U=D minus S, and T=H minus S. On E_S, BOTH current counts vanish on edges between S and U. However m may have positive counts on the crossing set F=E(S,O). Those counts are the source of the distinction from complete-component factorization.

For A subset S define the connected internal pair weight

\[
 J_S(A)=\sum_{\substack{\partial n_S=\varnothing,\ \partial m_S=A\\
                 \operatorname{supp}(n_S+m_S)\text{ connected on }S}}
                   w_S(n_S)w_S(m_S).
 \tag{2}
\]

A one-vertex component is connected. Thus (2) includes isolated marked roots. It vanishes for infeasible A. For a crossing current g on F let A(g) be its odd-incidence set in S and B(g) its odd-incidence set in O, and put w_F(g)=product_(e in F) K_e^(g_e)/g_e!.

## 2. Exact source-mixture formula

For every S with P(E_S)>0 and every crossing current g, direct factorization gives

\[
 \boxed{
 P(E_S,\ m|_F=g)
 =\frac{w_F(g)J_S(A(g))Z_U Z_T(B(g))}{Z_D Z_H}.
 }
 \tag{3}
\]

To prove this, the first current splits into n_S and an unrestricted sourceless n_U, since its S-to-U counts are zero and it has no edges to O. The second splits into m_S, g, and m_T. Its global zero boundary forces partial m_S=A(g) and partial m_T=B(g). Conversely any such three pieces, with the internal union connected on S, give precisely E_S. Every forced-zero edge has weight one. Summing the remaining independent pieces proves (3), including zero couplings and disconnected graphs.

Conditional on E_S and any g of positive conditional weight, n_U is an ordinary sourceless current on U, m_T is a current on T with sources B(g), and these exterior currents are independent. The first exterior remains independent even after g is integrated out.

Define the nonnegative coefficients

\[
 R_S(B)=\sum_{g:\ B(g)=B}w_F(g)J_S(A(g)),\qquad
 W_S=\sum_{B\subset O}R_S(B)Z_T(B).
 \tag{4}
\]

Equation (3) gives P(E_S)=Z_U W_S/(Z_D Z_H), so W_S>0 on the stated conditioning event. Define

\[
 \lambda_S(B)=\frac{R_S(B)Z_T(B)}{W_S}.
 \tag{5}
\]

The coefficients form a probability distribution. Terms with Z_T(B)=0 have zero weight and require no conditional current law. If P_T^B denotes the correctly normalized source-B current measure on T, then

\[
 \boxed{
 \mathcal L(n|_U,m|_T\mid E_S)
 =P_U^{\varnothing}\otimes
          \left(\sum_{B:\ Z_T(B)>0}\lambda_S(B)P_T^B\right).
 }
 \tag{6}
\]

Every possible B lies in O, not in U, and has even cardinality when its weight is positive. No Ising spin field, wiring, or altered coupling has been substituted for this mixture. The boundary-source law depends on the exposed S through both factors in (5).

## 3. An exact measure of the failed replacement

Current laws with different parity boundaries have disjoint supports. In particular, the B=empty sector in (6) is exactly lambda_S(empty) times the free sourceless law on T. With total variation defined by sup_A |P(A)-Q(A)|, it follows that

\[
 \boxed{
 \left\|\mathcal L(m|_T\mid E_S)-P_T^{\varnothing}\right\|_{\rm TV}
 =1-\lambda_S(\varnothing)
 =P(\partial(m|_T)\ne\varnothing\mid E_S).
 }
 \tag{7}
\]

The same equality holds for the joint exterior in (6) compared with P_U^empty tensor P_T^empty. It is not merely an upper estimate. For any fixed exterior observable 0<=F<=1 the error of the replacement is at most the right side of (7), but no scale-small estimate for it follows from the factorization.

There are valid special cases. If D=H, then O and F are empty and the usual sourceless exterior is recovered. More generally, if O has at most one vertex, every nonempty B has odd cardinality and zero partition function. Thus (7) is zero. Nontrivial exterior-source sectors require at least two omitted vertices. A positive lower bound on a root or source spin covariance does not remove those sectors when two or more omitted vertices are present.

## 4. A four-cycle counterexample at every positive finite coupling

Let H be the four-cycle with edges 01,12,23,30 and common K>0, let D={0,1}, and take u=0. Set t=tanh K, so 0<t<1. Consider S=D, namely the event that n_01+m_01>0. The sourceless current n on the one-edge domain has even multiplicity. The parity of m on H is either empty or the full cycle, with probabilities 1/(1+t^4) and t^4/(1+t^4).

Given empty parity, the independent even counts n_01 and m_01 both vanish with probability sech(K)^2=1-t^2. Full-cycle parity forces S=D. Hence

\[
 P(E_D)=1-\frac{1-t^2}{1+t^4}
        =\frac{t^2(1+t^2)}{1+t^4}.
 \tag{8}
\]

The remaining graph T has the single edge 23. Its count is odd exactly in the full-cycle parity sector, so

\[
 \boxed{
 P(m_{23}\text{ odd}\mid E_D)
 =\frac{t^2}{1+t^2}>0,
 \qquad
 \left\|\mathcal L(m_{23}\mid E_D)-P_{\{2,3\}}^{\varnothing}\right\|_{\rm TV}
 =\frac{t^2}{1+t^2}.
 }
 \tag{9}
\]

A sourceless current on edge 23 is always even. Thus replacing the actual exterior by such a law is false, not simply unproved. At t=3/5 the conditional odd probability and exact TV are 9/34, and P(E_D)=153/353. All couplings are finite. The square embeds in the cubic lattice, but its free Gibbs law is not the marginal of the full infinite critical lattice. This is not a counterexample to the mixed triangle inequality or to the original critical scaling target.

## 5. The nonempty-source sectors certify contact

The missing mass in (7) has a geometric meaning. Let A_u be the event that u connects to O in the FULL support of n+m, allowing the H-current's edges outside D. If partial(m|_T) is nonempty on E_S, then B(g) is nonempty. Some crossing edge of g is odd and hence positive. Its S endpoint connects to u by the defining restricted component S. Therefore

\[
 \{\partial(m|_{H\setminus C_u})\ne\varnothing\}\subset A_u.
\]

Averaging (7) over the actual component law yields the exact finite certificate

\[
 \boxed{
 P(A_u)\ge
 \sum_{S\subset D:\ u\in S}P(E_S)\,[1-\lambda_S(\varnothing)].
 }
 \tag{10}
\]

In the conditional native-decoration setting, O is the already exposed native component, and the remaining pair of currents has precisely the mixed law of Section 1. Equation (10) then lower-bounds actual attachment to that component. It does not yield a lower bound on the right side, and it must not be substituted directly for native two-component meeting. Even-source sectors may also attach through positive even crossing counts, so the certificate is sufficient, not necessary for contact.

Thus the induced-source terms have two distinct roles: they are the exact error in a proposed free-exterior simplification, and their nonempty sectors already count toward the contact being studied. Either controlling or exploiting them requires their actual weights (5); declaring them absent is not a permissible shortcut.

## 6. Verification, provenance and remaining task

The checker independently computes current partitions by finite spin sums and enumerates each current edge in three states: zero, positive even, odd. Their weights are 1, cosh K-1, sinh K, which sum every integer multiplicity without truncation. Rational Pythagorean choices of tanh K and sech K make all arithmetic exact. Direct joint-current enumeration is compared with (3)--(6) at every exterior state, and (7) is checked by the full absolute-difference sum. The one-omitted-vertex and whole-domain cases test the vanishing-source guards. The contact inclusion and averaged certificate (10) are checked separately.

Six finite models provide 1,710 untruncated current-pair states, 283 full exterior-state identities and 22 feasible component/source signatures. The four-cycle formula is also checked at three distinct finite rational couplings. The two runs have byte-identical reports. General claims rest on the factorization proof, not on the number of examples. Review is self-review plus exact independent finite oracles; it is not independent-agent or formal certification.

This note refines a limitation already named in the second unit's `mixed-current-contact.md` and the pro `mixed-rooted-contact-resolvent.md`; no literature-wide priority is claimed. It does not establish the desired bound P(x,y in C_u)<=2G_H(u,x)G_H(u,y)G_H(x,y). A source-sector argument with the actual conditional weights is still needed to obtain that or another useful joint-contact estimate. No infinite-volume or growing-source passage, positive critical fourth defect, pure-power limit, or conformal covariance is inferred here. The original O1--O5 remain open.
