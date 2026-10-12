# One strictly positive cross coefficient on the two-square theta core

Unit **Ising 3.3.6**. Author: **/root/peer_survey_early**. Development direction: **/root**. This is a bounded new author result, not a complete theta-core theorem or an independent review. All BG author/source freezes remain unchanged. The original conformal-limit problem remains **OPEN**.

## 1. Actual graph, original normalization and selected test

Use the vertex set \(S=\{u,v,a,b,c,d\}\) and seven edges
\[
 uv,\quad ua,\ ab,\ bv,\quad uc,\ cd,\ dv .
 \tag{TH1}
\]
The three internally disjoint terminal paths have lengths \(1,3,3\). It is exactly two adjacent unit lattice squares sharing \(uv\): for example take \(u=(0,0)\), \(v=(0,1)\), \(a=(-1,0)\), \(b=(-1,1)\), \(c=(1,0)\), \(d=(1,1)\). Every original edge has the same finite strength \(J\ge0\), and the finite original state \(\mu_J\) has zero field and free boundary.

Put
\[
 r=\tanh J,\qquad t=\tanh(2J)=\frac{2r}{1+r^2},
 \qquad z(x)=1+2x^4+x^6,\qquad
 {\cal Z}(J)=2^6(\cosh J)^7z(r).
 \tag{TH2}
\]
Here \({\cal Z}(J)\) is the full raw spin partition function, not a native or tilted normalizer. The actual pair law is \(P=\mu_J\otimes\mu_J\), with denominator \({\cal Z}(J)^2\). The four even-edge selections are empty, the two length-four cycles, and their length-six symmetric difference, proving the last equality in TH2 directly.

Let \(\eta_x=\sigma_x\sigma'_x\), \(D=\{\eta=-1\}\), and retain the actual native free-\(2J\) kernel
\[
 k_{ub}(D)=\mathbf1_{\{u,b\in D\}}
       \langle s_us_b\rangle^{\mathrm f}_{G[D],2J,0},
 \qquad K=k_{ub}(D)+k_{ub}(S\setminus D).
 \tag{TH3}
\]
Absent marks or marks in separate native components give zero. The roots \(u,b\) are **not adjacent**.

Choose distinct nonempty even subsets
\[
 A=\{v,b\},\qquad B=\{u,v\},\qquad
 Y=\chi_A(\sigma)\chi_B(\sigma')
   =\sigma_v\sigma_b\sigma'_u\sigma'_v
   =\eta_u\eta_v\,\sigma_u\sigma_b .
 \tag{TH4}
\]
We prove \(\operatorname{Cov}_{P}(K,Y)>0\) for \(0<J<\infty\), give its exact nonnegative decomposition and explicit original-law probabilities, and retain equality zero at \(J=0\). No other even-even test is inferred to have the same sign.

## 2. Exact conditional reduction and a useful threshold

The finite transformation \(q=(\sigma-\sigma')/2,\ t_{\rm spin}=(\sigma+\sigma')/2\) sends each pair exponent to \(2J\sum_e(q_xq_y+t_{{\rm spin},x}t_{{\rm spin},y})\). Conditional on \(D\), the two sign sectors are independent free zero-field native systems. Their means vanish. Therefore
\[
 E_P(\sigma_u\sigma_b\mid D)=K,\qquad
 E_PK=g_{ub},\qquad
 E_P(Y\mid D)=\eta_u\eta_v K,\qquad
 E_PY=g_{vb}g_{uv},
 \tag{TH5}
\]
where every \(g_{xy}=E_{\mu_J}\sigma_x\sigma_y\) is in the **original** free-\(J\) law. In particular
\(E_P(\eta_u\eta_v K)=g_{vb}g_{uv}\).
There is no change in the pair normalizer or in the conditional domain law.

For the deterministic number \(t^2\), TH5 gives the exact covariance identity
\[
 \boxed{\quad
 \operatorname{Cov}_{P}(K,Y)
 =E_P[\eta_u\eta_v K(K-t^2)]
       +(t^2-g_{ub})\,g_{vb}g_{uv}.
 \quad}
 \tag{TH6}
\]

The first integrand is pointwise nonnegative:
\[
 \eta_u\eta_v K(K-t^2)\ge0 .
 \tag{TH7}
\]
Indeed, if the root overlaps differ, \(K=0\). If \(\eta_u\eta_v=-1\) and the roots have the same overlap, the native root sector does not contain \(v\). Its only possible route from \(u\) to \(b\) is \(u-a-b\). When \(a\) belongs to that sector, the remaining \(c,d\) vertices form only a branch attached at \(u\); free zero-field branch summation has a partition factor independent of its attachment sign. Thus \(K=t^2\). When \(a\) is absent, \(b\) is isolated from \(u\), so \(K=0\). In either case the product in TH7 is zero.

If \(\eta_u\eta_v=+1\) and the roots have the same overlap, the native sector contains the two-edge path \(u-v-b\). Its actual two-point value is at least \(t^2\). This can be seen from finite native GKS; Section 4 also gives every possible value in this case explicitly and checks the inequality algebraically. TH7 therefore does not rely on any unproved ordering of the overlap law.

## 3. The complete original moments and a strictly positive rational lower bound

A direct high-temperature parity calculation with the original parameter \(r\) gives
\[
 g_{ub}=\frac{r^2(2+r^2+r^4)}{z(r)},\qquad
 g_{vb}=\frac{r(1+r^2+2r^4)}{z(r)},\qquad
 g_{uv}=\frac{r(1+2r^2+r^6)}{z(r)}.
 \tag{TH8}
\]
For \(uv\), odd terminal parity selects exactly one of the three terminal paths or all three, giving \(r+2r^3+r^7\). For \(ub\), parity at the two degree-two internal vertices on the relevant paths gives the four weights \(r^2,r^2,r^4,r^6\). For \(vb\), they are \(r,r^3,r^5,r^5\). Every numerator is divided by the same original \(z(r)\).

For more detail on the latter two calculations, let the selected \(ua\) and \(ab\) indicators both equal \(x\), let the three right-path edge indicators equal \(z_0\), and let the selected \(bv\) indicator equal \(1-x\). For source \(ub\), the shared-edge indicator is \(1-x+z_0\) modulo two; for source \(vb\), it is \(x+z_0\) modulo two. The two binary path choices give precisely the four weights just displayed. This is a complete analytic parity reduction on this fixed graph, not a parameter sample or a program.

Crucially the native threshold and original two-point function satisfy
\[
 \begin{split}
 t^2-g_{ub}
 &=\frac{r^2\{4z(r)-(1+r^2)^2(2+r^2+r^4)\}}
           {(1+r^2)^2z(r)}\\
 &=\frac{r^2(1-r^2)^3(2+r^2)}
           {(1+r^2)^2z(r)}\ge0 .
 \end{split}
 \tag{TH9}
\]
The factorization is exact:
\(4z(r)-(1+r^2)^2(2+r^2+r^4)
 =2-5r^2+3r^4+r^6-r^8=(1-r^2)^3(2+r^2)\).

Combining TH6–TH9 proves
\[
 \boxed{\quad
 \operatorname{Cov}_{P}(K,Y)\ge
 \frac{r^4(1-r^2)^3(2+r^2)
       (1+r^2+2r^4)(1+2r^2+r^6)}
      {(1+r^2)^2z(r)^3}>0,
 \qquad 0<J<\infty .
 \quad}
 \tag{TH10}
\]
The denominator \(z(r)^3\) arises from subtracting the product of the three original moments in a covariance; it does not replace the original pair probability normalizer. At \(J=0\), \(K=0\), so the covariance and the lower expression are both zero. No division by \(r\) or \(t\) has been made.

## 4. A full nonnegative decomposition into three native levels

For a nonempty vertex set \(V\), let \(I_V\) mean that all its overlaps are equal, in either color. Set
\[
 L=\{u,a,b,v\},\qquad
 M=\{u,b,v,c,d\},\qquad S=\{u,v,a,b,c,d\}.
 \tag{TH11}
\]
The events \(I_L\setminus I_S\), \(I_M\setminus I_S\), and \(I_S\) are disjoint, since \(I_L\cap I_M=I_S\).

The three nontrivial values of \(K\) relevant to the residual in TH6 are
\[
 \kappa_4=\frac{2t^2}{1+t^4},\qquad
 \kappa_5=\frac{t^2(1+t^2)}{1+t^4},\qquad
 \kappa_6=\frac{t^2(2+t^2+t^4)}{z(t)}.
 \tag{TH12}
\]
On \(I_L\setminus I_S\), the left square is complete in the root sector and the right path is incomplete, so all its remaining pieces are free leaves; the value is \(\kappa_4\). On \(I_M\setminus I_S\), \(a\) is absent from that sector, the right square is complete, and \(b\) is a leaf at \(v\); multiplying its edge correlation by the right-square terminal correlation gives \(\kappa_5\). On \(I_S\), the full native theta graph gives \(\kappa_6\), by TH8's same finite parity formula with parameter \(t\).

Outside these three events, a nonzero kernel with \(\eta_u\eta_v=+1\) is exactly the free two-edge path value \(t^2\), with only attached free leaves. With \(\eta_u\eta_v=-1\), Section 2 gives either zero or \(t^2\). These observations cover all overlap patterns needed in TH6.

Each native excess is nonnegative:
\[
 \kappa_4-t^2=\frac{t^2(1-t^4)}{1+t^4},\qquad
 \kappa_5-t^2=\frac{t^4(1-t^2)}{1+t^4},\qquad
 \kappa_6-t^2=\frac{t^2(1+t^2)(1-t^4)}{z(t)} .
 \tag{TH13}
\]
Writing \(p_4=P(I_L)\), \(p_5=P(I_M)\), \(p_6=P(I_S)\), the exact positive decomposition is therefore
\[
 \begin{split}
 \operatorname{Cov}_{P}(K,Y)
 &= (t^2-g_{ub})g_{vb}g_{uv}\\
 &\quad+\kappa_4(\kappa_4-t^2)(p_4-p_6)
       +\kappa_5(\kappa_5-t^2)(p_5-p_6)\\
 &\quad+\kappa_6(\kappa_6-t^2)p_6 .
 \end{split}
 \tag{TH14}
\]
The probability differences are nonnegative because the events are genuinely nested under the actual pair law. No arbitrary replacement of their values by independent moment parameters is allowed. All three probabilities are given explicitly next.

## 5. The three probabilities with the original-law normalizers

For every nonempty \(V\), zero-field spin-flip symmetry and replica independence give
\[
 P(I_V)=2\sum_{\sigma_V}\mu_J|_V(\sigma_V)^2.
 \tag{TH15}
\]
The two disjoint possibilities are identical and opposite replica restrictions on \(V\); they have equal probabilities. This is a collision probability in the actual original marginal.

Summing \(c,d\) from the original graph gives the unnormalized \(L\)-marginal weight
\[
 W_L=e^{J(\sigma_u\sigma_v+\sigma_u\sigma_a+
                   \sigma_a\sigma_b+\sigma_b\sigma_v)}
                     (1+r^3\sigma_u\sigma_v),
 \qquad
 \sum_{\sigma_L}W_L=2^4(\cosh J)^4z(r).
\]
The omitted factor \(2^2(\cosh J)^3\) is independent of the retained spins. Squaring \(W_L\), use
\((1+r^3\sigma_u\sigma_v)^2=1+r^6+2r^3\sigma_u\sigma_v\).
The free square at doubled parameter \(t\) has even-edge sum \(1+t^4\) and terminal numerator \(t+t^3\). TH15 yields
\[
 p_4=\frac{(1+r^2)^4}{8z(r)^2}
       \left[(1+r^6)(1+t^4)+2r^3(t+t^3)\right].
 \tag{TH16}
\]

Summing only \(a\) gives the unnormalized \(M\)-marginal
\[
 W_M=e^{J(\sigma_u\sigma_v+\sigma_b\sigma_v+
             \sigma_u\sigma_c+\sigma_c\sigma_d+\sigma_d\sigma_v)}
                       (1+r^2\sigma_u\sigma_b),
 \qquad
 \sum_{\sigma_M}W_M=2^5(\cosh J)^5z(r).
\]
The omitted factor is \(2(\cosh J)^2\). The five-edge base graph is the right square plus the leaf \(b\). Its native even-edge sum is \(1+t^4\) and its \(ub\) numerator is \(t^2+t^4\). Squaring the multiplier and applying TH15 gives
\[
 p_5=\frac{(1+r^2)^5}{16z(r)^2}
       \left[(1+r^4)(1+t^4)+2r^2(t^2+t^4)\right].
 \tag{TH17}
\]

For the entire core no spins are summed first:
\[
 p_6=\frac{2{\cal Z}(2J)}{{\cal Z}(J)^2}
     =\frac{(1+r^2)^7z(t)}{32z(r)^2}.
 \tag{TH18}
\]
All uses of \(\cosh(2J)/\cosh^2J=1+r^2\) have been retained. Equations TH16–TH18, TH8 and TH12 make TH14 a completely specified rational expression in the one physical parameter \(r\), with \(t=2r/(1+r^2)\). The nonnegative decomposition follows from the exact original events, not from a numerical comparison of those rational functions.

## 6. Two-site source coefficient and the remaining scope

For a nonnegative source supported on the two nonadjacent roots, \(X=w_u\sigma_u+w_b\sigma_b\), the actual native variance functional is
\(F=w_u^2k_{uu}+w_b^2k_{bb}+2w_uw_bk_{ub}\).
The even-even test Y is invariant under flipping either entire original replica. Replica symmetrization gives zero diagonal covariances and
\(\operatorname{Cov}(k_{ub},Y)=\operatorname{Cov}(K,Y)/2\).
Consequently
\[
 \operatorname{Cov}_{P}(F,Y)
       =w_uw_b\operatorname{Cov}_{P}(K,Y)\ge0,
 \tag{TH19}
\]
strict when \(w_u,w_b>0\) and \(0<J<\infty\).

This establishes one specific nonempty \(A\ne B\), nonadjacent-root coefficient in the actual free theta core. It does not establish property P for every root pair and every even-even test, and it does not sum the entire exterior multiplier. No arbitrary-exterior free-baseline theorem for this theta graph, intermediate-exterior monotonicity, critical infinite-pair coefficient, Gaussian retention estimate, Binder floor or conformal-limit statement follows from the selected coefficient alone.

All calculations use the original uniform \(J\) graph and native \(2J\) induced domains, with no numerical coupling choice. The proof is a direct finite duplication and high-temperature/series reduction; these are credited classical ingredients. The previously frozen BG articulation theorem is not used as a premise on this graph, because the two squares share an edge and fail its incidence-tree hypothesis. No unreviewed general-cycle or uncolored-blue candidate is adopted.

Root specified this first overlapping-cycle core and the bounded nonadjacent-root/distinct-even-test objective. This author derived the selected conditional identity, its native threshold factorization, the exact original moments and the explicit event probabilities. This is author development, not independent review. No mathematical program, symbolic checker, numerical enumeration, parameter scan, simulation or fit was run. Only this new theta-core-investigation directory is written; BG and all other frozen author/source/review objects, other units, repository and Forum are unchanged.
