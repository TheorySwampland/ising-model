# A negative positive-energy layer at an odd source cut

Research date: 2026-10-09. Unit: Ising 3.3.6.

A complete cut separating one source from three does not make the original source insertion positive after conditioning on physical energy. On a free induced cubic graph with a four-cycle core and four source arms, the cut avoids every source and has exactly the one-versus-three partition. At complete parity plus and cut energy \(E_B=4>0\),

\[
\boxed{\mathbb E(X\mid p,E_B=4)=-\frac H6\tanh(2K)<0.}
\]

Here \(K>0\) is the unchanged coupling of the two interior core edges, and \(H>0\) is the explicitly retained arm factor. Every baseline physical coupling may be set to \(\beta_c\); no numerical value of \(\beta_c\) is used. The negative result also survives conditioning on the absolute energy \( |E_B|=4\).

The whole positive Gram source amplitude remains positive. Its positivity comes from an exact compensation between the layers of energies 4 and 8. The full layer table and its microscopic derivation are given below. This is a finite-model boundary for a pointwise energy-reconstruction bridge, not a counterexample to the full infinite-lattice CFT problem.

## Frozen relation and new question

The frozen predecessor is Defect Ultra at commit 11f4cb071a9f4fc96087f31676fd34b64c152979.

* The [original positive parity construction](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/charged-cut-parity-response.md) defines the normalized two-clock insertion \(X\), the positive source kernel \(P=\mathbb E(X\mid p)\), and the positive lift with density \(P/c\). Its binary cut-spin-flip identity already records the underlying odd-cut symmetry.
* The [tree source factorization](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-source-remainder-sign.md), blob cc53d068390aac8bd5435b6be2c2c47e86894e3c, equations (S4)–(S6), already treats every edge charge, including the odd charges 1 and 3. It is credited below and is not a new result of this note.
* The same frozen file's four-cycle theorem concerns the mean higher-replica remainder, source parity law, and Walsh coefficient. It does not condition that insertion on the energy of a source-excluding one-versus-three cut.
* The [physical energy-record theorem](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-energy-record-reconstruction.md) reconstructs the positive physical source lift exactly when complete parity and the actual cooling energy are recorded. It retains the parameter-dependent source kernel.

The earlier [energy bridge boundary](energy-bridge.md) uses a two-versus-two central cut. This note instead imposes the original collar's source partition and finds a stronger energy-layer obstruction on the shortest possible cubic loop core. Its main new content is the positive-energy negative layer, complete weighted layer table, and resulting conditional-amplitude formula.

## Original insertion and complete cut

On a finite free zero-field ferromagnet take four independent physical replicas, and set

\[
p_x=\prod_{\alpha=1}^4\sigma_x^{(\alpha)},\qquad
z_x=\frac{e^{-i\pi/4}}{\sqrt2}
(\sigma_x^{(1)}+i\sigma_x^{(2)}),\qquad
z'_x=\frac{e^{-i\pi/4}}{\sqrt2}
(\sigma_x^{(3)}+i\sigma_x^{(4)}).
\]

For four distinct source vertices \(x_0,x_1,x_2,x_3\), use the unchanged normalized insertion

\[
X=\frac12\operatorname{Re}\left(
\prod_{i=0}^3z_{x_i}+\prod_{i=0}^3z'_{x_i}\right),
\qquad
P(p)=\mathbb E_{\mathbb V}(X\mid p),\qquad
c=\mathbb E_{\mathbb V}X.
\tag{O1}
\]

With arbitrary fixed source weights \(w_i>0\), \(A=\prod_iw_i\), and \(M_i=w_i\sigma_{x_i}\), the original physical normalization is

\[
c=\frac{-\operatorname{cum}(M_0,M_1,M_2,M_3)}{2A},\qquad
\nu(d\sigma)=\frac{P(p)}c\,\mathbb V(d\sigma).
\tag{O2}
\]

The weights cancel from \(X\) only through this original normalization. They are never changed with a coupling.

Let \(U\) contain source 0 and none of the other three, and let \(B=\partial_GU\) be its *complete physical edge cut*. Give all edges of \(B\) a common coupling \(j\), retaining every outside coupling. Its physical energy is

\[
E_B=\sum_{e=xy\in B}\sum_{\alpha=1}^4
\sigma_x^{(\alpha)}\sigma_y^{(\alpha)}.
\tag{O3}
\]

Flipping all four replica spins in \(U\) preserves complete parity, changes \(E_B\) to \(-E_B\), and changes \(X\) to \(-X\). At zero cut coupling this map preserves the vacuum weight.

For a fixed complete parity, write

\[
\rho_p(e)=\mathbb V_0(E_B=e\mid p),\qquad
\zeta_p(e)=\mathbb E_{\mathbb V_0}
[X\mathbf1_{\{E_B=e\}}\mid p].
\]

The exact odd-cut relation is

\[
\rho_p(-e)=\rho_p(e),\qquad
\zeta_p(-e)=-\zeta_p(e),\qquad
\zeta_p(0)=0.
\tag{O4}
\]

Thus the zero-cut conditional amplitudes are

\[
b_p(j)=\mathbb E_{\mathbb V_0}(e^{jE_B}\mid p)
=\rho_p(0)+2\sum_{e>0}\rho_p(e)\cosh(je),
\]

\[
a_p(j)=\mathbb E_{\mathbb V_0}(Xe^{jE_B}\mid p)
=2\sum_{e>0}\zeta_p(e)\sinh(je),\qquad
P_j(p)=a_p(j)/b_p(j).
\tag{O5}
\]

This uses only the zero-cut *vacuum*; no normalized source law is asserted at \(j=0\), where the one-versus-three source mean vanishes. The conditional insertion at a fixed energy is \(\zeta_p(e)/\rho_p(e)\) and is independent of \(j\). The signs of its positive-energy values are not determined by (O4).

The same spin flip applies to independently summed nonnegative source profiles whenever the first full support lies inside \(U\) and the other three lie outside. For the original critical model at a fixed scale, the identities pass through finite free exhaustion using the bounded finite-cut tilt. This structural oddness is a consequence of the already known cut symmetry, rather than the new counterexample.

## The single-edge odd tree calibration

For a four-replica bond \(b=(b^{(1)},\ldots,b^{(4)})\), its parity \(q=\prod_\alpha b^{(\alpha)}\), and \(t_j=\tanh j\), the frozen odd-charge factor is

\[
g_j(q)=\frac{t_j+qt_j^3}{1+qt_j^4}.
\tag{O6}
\]

Attach one source arm to the left endpoint of one cut edge and three source arms to the right endpoint, with all four sources distinct. After conditioning on the full parity and integrating the arms, their positive factors have product \(H_p>0\). The remaining clock product has odd charge across the cut. Since a clock phase satisfies \(z^3=\overline z\),

\[
\boxed{\mathbb E(X\mid p,E_B)=H_pE_B/4.}
\tag{O7}
\]

Indeed, before averaging the central bond, the mean of the two clock cosines is exactly \(\sum_\alpha b^{(\alpha)}/4\). Its conditional parity mean is \(H_pg_j(q)\), as already contained in the frozen tree theorem.

Positive-energy layers are nonnegative in this one-edge calibration, while negative-energy layers are negative. At a zero-cut reference, the corresponding source amplitude divided by \(H_p\) is \(\sinh(4j)/4\) for \(q=+\), and \(\sinh(2j)/2\) for \(q=-\). These functions have strictly concave logarithms for \(j>0\). The new cyclic example shows that the positive-energy statement in (O7) also fails once one loop is present.

## Induced cubic graph and source-excluding one-versus-three cut

Let the core be the coordinate square

\[
v_0=(0,0,0),\quad v_1=(1,0,0),\quad
v_2=(1,1,0),\quad v_3=(0,1,0).
\]

For any integer \(L\ge1\), attach four disjoint straight arms:

\[
\begin{aligned}
A_0&=\{(-r,0,0):1\le r\le L\},&
A_1&=\{(1,-r,0):1\le r\le L\},\\
A_2&=\{(1+r,1,0):1\le r\le L\},&
A_3&=\{(0,1+r,0):1\le r\le L\}.
\end{aligned}
\tag{O8}
\]

Each arm is joined to its matching \(v_i\), and its far endpoint is source \(x_i\). The vertex set in (O8), together with the square, induces exactly the four cycle edges and the four arm paths in \(\mathbb Z^3\): different arms stay outside different sides of the square, and their nearest points have Manhattan distance at least two. No additional nearest-neighbor bond joins distinct arms or an arm to an unintended core vertex. For \(L=1\), this graph has eight vertices and eight edges. Its core is the shortest loop permitted by the bipartite cubic lattice; no absolute minimum-vertex claim among all possible source decorations is needed.

Set

\[
U=\{v_0\}\cup A_0,\qquad
B=\partial_GU=\{v_0v_1,v_0v_3\}.
\tag{O9}
\]

This is a complete one-versus-three source cut. Neither endpoint of either cut edge is a source. Every source is at graph distance at least \(L\) from its endpoint set; the four source separations are of order \(L\) when \(L\) grows.

Give the two cut edges common coupling \(j>0\), the two interior edges \(v_1v_2,v_2v_3\) common coupling \(K>0\), and every arm edge coupling \(\kappa>0\). The desired homogeneous critical baseline is

\[
j=K=\kappa=\beta_c.
\]

Only \(j\) changes along a cooling path \(j=J-u\); \(K,\kappa\), the arms, sources, weights, and cut remain fixed. Taking \(J=K=\kappa=\beta_c\) and \(0\le u\le\beta_c/2\) keeps every nonzero physical coupling in the same critically bounded interval used by the original construction.

Now condition on complete parity \(p_x=+1\) at every graph vertex. This event has positive probability in the finite graph. Along every arm the conditional first clock character has mean \(g_\kappa(+)\), independently of the parent spin, so the exact positive arm factor is

\[
\boxed{
H=g_\kappa(+)^{4L}
=\left[\frac{\sinh(4\kappa)}{\cosh(4\kappa)+3}\right]^{4L}>0.
}
\tag{O10}
\]

The raw core law conditioned on parity plus is unchanged by integrating these pendant paths: their conditional bond partition factors do not depend on the core spin. The original four-source insertion becomes \(H X_{\rm core}\), with one source at each core vertex in (O1). This is a conditional integration, not a replacement of the actual physical source law by a signed density.

## Complete weighted energy table

Individual global replica flips preserve the four-source clock insertion. With parity plus, a parity-preserving set of those flips fixes the four spins at \(v_0\) to \(+1\). Its common root factor cancels from every conditional expectation. Write the remaining four-spin vectors as

\[
s_1,s_2,s_3\in\mathcal S_+,\qquad
\mathcal S_+=\{s\in\{-1,1\}^4:\prod_\alpha s^{(\alpha)}=+1\}.
\]

There are \(8^3=512\) core configurations. Define

\[
E_B=\sum_\alpha(s_1^{(\alpha)}+s_3^{(\alpha)}),\qquad
E_{\rm int}=\sum_\alpha s_2^{(\alpha)}
(s_1^{(\alpha)}+s_3^{(\alpha)}).
\]

For \(e\in\{-8,-4,0,4,8\}\), use the unnormalized *conditional core layer* weights

\[
D_e(K)=\sum_{\substack{s_1,s_2,s_3\in\mathcal S_+\\E_B=e}}
e^{KE_{\rm int}},\qquad
N_e(K)=\sum_{\substack{s_1,s_2,s_3\in\mathcal S_+\\E_B=e}}
X_{\rm core}\,e^{KE_{\rm int}}.
\tag{O11}
\]

The notation \(D_e\) in (O11) is a layer partition weight, not the physical fourth deficit in (O2). The factors \(e^{je}\) are intentionally outside the table because energy conditioning makes them constant.

The entire table is

| Energy \(e\) | \(D_e(K)\) | \(N_e(K)\) |
| --- | --- | --- |
| \(8\) | \(2\cosh(8K)+6\) | \(2\sinh(8K)\) |
| \(4\) | \(48[\cosh(4K)+1]\) | \(-8\sinh(4K)\) |
| \(0\) | \(12\cosh(8K)+96\cosh(4K)+196\) | \(0\) |
| \(-4\) | \(48[\cosh(4K)+1]\) | \(8\sinh(4K)\) |
| \(-8\) | \(2\cosh(8K)+6\) | \(-2\sinh(8K)\) |

Every \(D_e\) is strictly positive. The actual conditional energy probabilities and insertion means are

\[
\boxed{
\mathbb V_{j,K,\kappa}(E_B=e\mid p=+)
=\frac{D_e(K)e^{je}}{\mathcal W(j,K)},\qquad
\mathbb E(X\mid p=+,E_B=e)=H\frac{N_e(K)}{D_e(K)},
}
\tag{O12}
\]

where \(\mathcal W(j,K)=\sum_eD_e(K)e^{je}>0\). In particular,

\[
\boxed{
\begin{aligned}
\mathbb E(X\mid p=+,E_B=4)&=-\frac H6\tanh(2K)<0,\\
\mathbb E(X\mid p=+,E_B=8)&=
H\frac{\sinh(8K)}{\cosh(8K)+3}>0.
\end{aligned}
}
\tag{O13}
\]

The negative and zero layers follow from oddness. These equalities hold for every \(j,K,\kappa>0\), including the homogeneous baseline \(j=K=\kappa=\beta_c\).

## Microscopic derivation of the table

For any \(s\in\mathcal S_+\), its coordinate sum is \(4,0,-4\), with multiplicities \(1,6,1\).

### Energy 8

Here \(s_1=s_3=(+,+,+,+)\). The remaining vector \(s_2\) has four fields \(2K\) and parity plus, so its partition function is

\[
D_8=e^{8K}+6+e^{-8K}.
\]

The core insertion is \(\sum_\alpha s_2^{(\alpha)}/4\). Summing it gives \(N_8=e^{8K}-e^{-8K}=2\sinh(8K)\).

### Energy 4

One of \(s_1,s_3\) is all plus; the other has exactly two plus entries and two minus entries. There are two choices of the endpoint and six choices of its positive coordinate set \(I\), \(|I|=2\). In either orientation, \(s_2\) has field \(2K\) on \(I\) and zero field on its complement.

After imposing parity plus on \(s_2\), either choice of its two active coordinates has exactly two compatible configurations of the two inactive coordinates. Therefore its partition function is

\[
2[2\cosh(2K)]^2=8\cosh^2(2K).
\]

Its active coordinate means are \(T=\tanh(2K)\), and its inactive coordinate means are zero. All six choices of \(I\) have the same partition weight.

Take the orientation in which \(s_1\) is all plus and call the other vector \(s_3=v\). Direct multiplication of the clock phases gives

\[
X_{\rm core}=\frac14[
s_2^{(1)}v^{(2)}+s_2^{(2)}v^{(1)}
+s_2^{(3)}v^{(4)}+s_2^{(4)}v^{(3)}].
\]

If \(I=\{1,2\}\) or \(\{3,4\}\), the conditional expectation is \(T/2\). In each of the four choices containing one coordinate from each clock pair, it is \(-T/2\). Averaging these equally weighted choices gives

\[
\frac{2(T/2)+4(-T/2)}6=-T/6.
\]

The other orientation gives the same answer by the square reflection interchanging \(v_1\) and \(v_3\). Hence

\[
D_4=12\cdot8\cosh^2(2K)=48[\cosh(4K)+1],
\]

\[
N_4=-\frac16\tanh(2K)\,D_4=-8\sinh(4K).
\]

This proves the negative *positive*-energy layer directly, without a numerical sign test.

### Energy zero and negative energy

For \(E_B=0\), there are two possibilities.

* The endpoint vectors are all plus and all minus, in either order. These two choices each give zero interior field and partition weight 8.
* Both endpoint vectors have coordinate sum zero. Among their 36 ordered pairs, six are equal and give partition \(2\cosh(8K)+6\); six are opposite and give partition 8; the remaining 24 have two active fields of magnitude \(2K\) and two zero fields, giving partition \(8\cosh^2(2K)\).

Thus

\[
D_0=6[2\cosh(8K)+6]+8\cdot8+
24\cdot8\cosh^2(2K)
=12\cosh(8K)+96\cosh(4K)+196.
\]

The root-fixed involution
\((s_1,s_2,s_3)\mapsto(-s_1,-s_2,-s_3)\)
preserves interior energy and parity, sends \(E_B\) to \(-E_B\), and sends \(X_{\rm core}\) to \(-X_{\rm core}\). It gives \(N_0=0\), \(D_{-e}=D_e\), and \(N_{-e}=-N_e\), completing the table. At \(K=0\), its total partition count is \(2\cdot8+2\cdot96+304=512\), as it must be.

## Exact positive source compensation

Set \(C=\cosh(4K)\) and \(c_j=\cosh(4j)\). Summing the table gives

\[
\mathcal W(j,K)
=16[C^2c_j^2+C^2+c_j^2+6Cc_j+6C+6c_j+11].
\tag{O14}
\]

The unnormalized core source amplitude is

\[
\begin{aligned}
\mathcal A(j,K)
&=\sum_eN_e(K)e^{je}\\
&=4\sinh(8K)\sinh(8j)
-16\sinh(4K)\sinh(4j)\\
&=16\sinh(4K)\sinh(4j)[Cc_j-1]>0.
\end{aligned}
\tag{O15}
\]

Consequently the exact original conditional Gram kernel is

\[
\boxed{P_j(p=+)=H\mathcal A(j,K)/\mathcal W(j,K)>0.}
\tag{O16}
\]

The negative layer in (O13) is therefore on the positive support of the original source law. Its conditional probability is positive under both the vacuum and the original positive lift (O2). It cannot be removed by a zero-source-support convention.

The paired energy-8 contribution to \(\mathcal A\) is positive and the paired energy-4 contribution is negative. Their exact relative size is

\[
\frac{16\sinh(4K)\sinh(4j)}
{4\sinh(8K)\sinh(8j)}
=\frac1{\cosh(4K)\cosh(4j)}<1.
\tag{O17}
\]

Thus the positive kernel is an explicit difference of nonzero energy contributions, with retained fraction \(1-1/(Cc_j)\). This is a finite-cycle compensation identity, not a uniform estimate for the original large collar.

Even discarding the energy sign does not restore pointwise positivity. Because the two energy-4 layers have equal \(D_e\) and opposite \(N_e\), their actual \(j>0\) weights give

\[
\boxed{
\mathbb E(X\mid p=+,|E_B|=4)
=-\frac H6\tanh(2K)\tanh(4j)<0.
}
\tag{O18}
\]

The one-edge odd tree's sign-aligned formula (O7) cannot be extended to this single-cycle graph.

## Physical energy Laplace obstruction at the critical baseline

Fix a cut baseline \(J>0\) and cool \(j=J-u\), keeping \(K,\kappa\) fixed. For the actual baseline conditional vacuum,

\[
a_u(p=+)
=\mathbb E_{\mathbb V_{J,K,\kappa}}
[Xe^{-uE_B}\mid p=+]
=H\frac{\mathcal A(J-u,K)}{\mathcal W(J,K)}.
\tag{O19}
\]

This is the original unnormalized source conditional amplitude. It is not the normalized positive lift and is not its partition function. All physical and conditional denominators are retained.

Differentiating the common cut parameter \(j\), which changes *both* cut couplings together, gives

\[
\partial_j\log\mathcal A(j,K)
=4\coth(4j)+\frac{4C\sinh(4j)}{Cc_j-1}.
\]

At the homogeneous point \(j=K=J\),

\[
\boxed{\partial_j\log\mathcal A(J,J)=8\coth(4J)>8=\max E_B.}
\tag{O20}
\]

The unnormalized source score exceeds the whole physical cut-energy range. Its exact logarithmic curvature, with \(K\) held fixed, is

\[
\boxed{
\partial_j^2\log\mathcal A(j,K)
=-16\frac{(C-1)^2+C(c_j-1)^2(c_j+2)}
{(c_j^2-1)(Cc_j-1)^2}<0.
}
\tag{O21}
\]

For verification, before factorization the numerator divided by 16 is
\(-1/(c_j^2-1)+C(C-c_j)/(Cc_j-1)^2\); collecting terms gives (O21). Both cooling differentiation twice and differentiation in \(j\) twice have the same sign.

A parameter-independent positive energy measure with finite Laplace transform on an open interval has logarithmic second derivative equal to an energy variance. Equation (O21) excludes such a representation of (O19) on every nonempty open cooling interval in \(0<j<\infty\). Affine changes of the log amplitude, including deterministic energy shifts, do not repair this negative curvature.

Set \(J=K=\kappa=\beta_c\). Equations (O13), (O18), (O20), and (O21) remain strict without any numerical estimate of \(\beta_c\). Exact reconstruction of the positive lift from \((p,E_B)\) remains valid, since the cooling factor is constant on each observed fiber. It does not turn the signed conditional insertion into a positive physical-energy density.

## Credited positive odd-moment consequence

There is nevertheless a different positive structure. It is a direct corollary of the frozen Gram expansion, not a new repair of the physical-energy representation.

In a finite graph with the complete one-versus-three cut, the parity-fiber Gram kernel has

\[
K_j(a,b)=K_{\rm out}(a,b)
\prod_{e\in B}\exp[4j\chi_e(a)\chi_e(b)].
\]

The outside kernel is positive semidefinite for the retained nonnegative couplings. Expanding each cut factor in powers of \(j\), every coefficient of its source quadratic form is a sum of nonnegative terms

\[
\frac{4^{|\mathbf n|}}{\prod_en_e!}
\left\langle C_q\prod_e\chi_e^{n_e},
K_{\rm out}\,
C_q\prod_e\chi_e^{n_e}\right\rangle\ge0.
\]

The original nonnegative independent source mixture preserves the inequality. The odd-cut symmetry (O4) removes every even coefficient. Dividing by the positive zero-cut vacuum parity normalizer therefore gives

\[
\boxed{
\mathbb E_{\mathbb V_0}(XE_B^{2m+1}\mid p)\ge0,\qquad
\mathbb E_{\mathbb V_0}(XE_B^{2m}\mid p)=0
\quad(m\ge0).
}
\tag{O22}
\]

For a fixed original lattice scale and finite complete cut, the same conclusion passes to the critically dominated infinite vacuum by testing against nonnegative finite parity cylinders, using bounded local moments, and then a monotone-class argument. The source law is not normalized at zero cut coupling. This passage uses the same bounded finite-cut vacuum construction already credited above.

The square table is consistent with (O22). Its amplitude can be written

\[
\mathcal A(j,K)
=8\sinh(4K)\,[C\sinh(8j)-2\sinh(4j)].
\]

The coefficient of \(j^{2m+1}\) is

\[
\frac{8\sinh(4K)}{(2m+1)!}
\left[C\,8^{2m+1}-2\,4^{2m+1}\right]>0.
\]

Positive odd Taylor moments thus coexist with a negative positive-energy layer and strictly concave physical-energy log amplitude. A positive law on integer Gram or current counts uses a different counting variable; the present counterexample does not negate such a law or its log-coupling convexity. Any improved bridge using that law must still control its actual physical vacuum subtraction.

## Scope and consequence for the original problem

This result now retains the qualitative cut partition that was absent from the earlier two-versus-two example: the complete cut is one-versus-three, excludes every source vertex, has fixed positive weights, and can be at distance \(L\) from all four sources with mutual source separation of order \(L\). Every nonzero baseline coupling is exactly \(\beta_c\), and the graph is an induced cubic subgraph with no high-degree or triangular interaction.

It still omits essential hypotheses of the original complete problem:

* The graph is finite and has deleted ambient cubic bonds. It is not the full homogeneous critical Gibbs state.
* The sources are four point insertions rather than the prescribed independent smooth source sums.
* The cut has two physical edges. It is not the original \(O(R^3)\) thick collar.
* Conditioning on all-plus parity is an exact positive-probability finite event. No positive limiting original-source frequency of a corresponding event is established.

Accordingly this is a counterexample to a general *pointwise* source-energy positivity bridge, including positivity after a positive-energy restriction or absolute-energy folding. It is not a negative mean-kernel theorem for the original critical source, an entropy bound for that source, or a disproof of its non-Gaussian conformal limit.

The exact comparison (O17) is useful as a test for further proposals: a valid mechanism must preserve the signed competition between energy layers or pass to another genuinely positive representation with its complete normalization. Exact energy reconstruction alone supplies neither comparison.

## Verification and review

The [dedicated exact check](../check/odd_cut_energy_exact.py) evaluates the original clock insertion directly from all \(16^3=4096\) four-replica core configurations with the root fixed. It checks all eight relative parity sectors for the cut-flip symmetry, then checks every Laurent coefficient of the complete all-plus table (O11), including its 512 raw states. It also verifies the full bivariate Laurent identity (O15) and the stated induced cubic embedding and one-versus-three cut for arm lengths 1 through 8. The analytic coordinate argument above proves the embedding for all \(L\); the finite checks do not substitute for that proof.

At the readable exact calibration \(\tanh K=1/5\), the checked conditional insertion divided by \(H\) is \(-5/78\) at energy 4 and \(6305/14593\) at energy 8. These are checks of formulas valid for all positive \(K\), not estimates of the critical coupling.

Run from this unit:

    uv run --no-project python check/odd_cut_energy_exact.py

The program uses only standard-library integer and rational arithmetic. Its direct complex products have integer real parts in \(\{-4,0,4\}\); they are converted to exact integers before weighting. The full energy-layer derivation above is independent of that enumeration. The program passed in this branch.

These are development checks. The complete [nonparticipant review](../msg/odd-cut-energy-review.md) passed: the reviewer independently reconstructed the original insertion and arm factor, all energy layers and their orbit counts, the physical conditional normalizers, the source support, the logarithmic curvature, and the credited odd-moment passage. No old review, old cycle calculation, or rerun of the development enumeration was counted as that independent review.

