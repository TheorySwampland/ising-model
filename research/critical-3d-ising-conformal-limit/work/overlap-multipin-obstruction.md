# Obstruction to the overlap pin comparison

Written 2026-10-02. The several-pin four-current comparison proposed in [the positive pin-current note](overlap-pin-current.md#the-failed-comparison-for-several-pins) is false on a finite homogeneous nearest-neighbor graph. A square with a three-edge pendant path, two pins, and a nonnegative probe gives an exact rational counterexample. The coupling is specified explicitly and is not identified with the critical coupling of the infinite cubic lattice.

A separate homogeneous-path calculation rules out bounding the even source information by a universal constant times the sum of its two-pin values. This failure persists after Bernoulli averaging at densities comparable to the inverse bubble sum. Neither result disproves the weaker additive response bound with coefficient six, a suitable absolute bound on the even information, or an estimate restricted to the actual critical free-box sequence. No Gaussian endpoint is excluded or established.

The subsequent [path information theorem](overlap-path-information.md) proves the weaker absolute bound on every finite free path, with arbitrary nonnegative couplings and a universal constant on each fixed inverse-bubble window. It also covers single-vertex attachments and transfers to full sitewise Gaussian observation on that spine. Thus the path counterexample below separates exact-pair domination from an absolute diagram estimate; it is not an obstruction to the latter. The general lattice estimate remains open.

## The proposed comparison

Use a finite zero-field free Ising graph with finite nonnegative couplings, independent replicas \(\sigma,\sigma'\), nonnegative weights \(w_x\), and

\[
\rho_x=\sigma_x\sigma'_x,\qquad T_x=\frac{1+\rho_x}{2},\qquad
M=\sum_xw_x\sigma_x,\qquad
A=\frac{(M+M')^2}{4},\quad B=\frac{(M-M')^2}{4}.
\]

Write \(G(x,y)=\mathbb E[\sigma_x\sigma_y]\) and assume \(F_z>0\). For \(z\notin S\), the exact reveal increment and its initial value are

\[
\begin{aligned}
d_z(S)&=\mathbb E\left[
\frac{\operatorname{Cov}(A,T_z\mid\rho_S)
[-\operatorname{Cov}(B,T_z\mid\rho_S)]}
{\operatorname{Var}(T_z\mid\rho_S)}\right],\\
F_z&=\mathbb E[M\sigma_z],\qquad d_z(\varnothing)=\frac14F_z^4.
\end{aligned}
\tag{1}
\]

All pin signs are averaged with their actual probabilities. Conditional overlap FKG makes (1) nonnegative; it does not give the proposed lower comparison below.

At root \(z\), choose an endpoint \(x\) with probability \(w_xG(x,z)/F_z\), omitting zero-probability endpoints, sample independent currents with sources \((xz,\varnothing)\), and retain the root component of their union. A repeated endpoint \(x=z\) means two sourceless currents with the component of that marked root retained. Denote four independent copies by \(\mathcal A_z^1,\ldots,\mathcal A_z^4\), and set

\[
\mathcal I_z=\bigcup_{1\le i<j\le4}
\mathcal A_z^i\cap\mathcal A_z^j.
\tag{2}
\]

Since \(z\notin S\), excluding \(z\) from this union would not change the event considered here. The proposed several-pin extension was

\[
d_z(S)\ \stackrel{?}{\ge}\
\frac14F_z^4\,\mathbb P(S\cap\mathcal I_z=\varnothing).
\tag{3}
\]

The one-pin theorem remains valid. The failure below uses exactly two pins and the same unconditioned, independently sampled sourced-current clusters as in (3).

## A homogeneous nearest-neighbor counterexample

Take the induced lattice graph whose vertices have the following coordinates in the plane \(x_3=0\):

| Vertex | First two coordinates |
| --- | --- |
| \(0\) | \((0,0)\) |
| \(1\) | \((1,0)\) |
| \(2\) | \((0,1)\) |
| \(3\) | \((0,4)\) |
| \(4\) | \((1,1)\) |
| \(5\) | \((0,2)\) |
| \(6\) | \((0,3)\) |

Its edge set, common coupling, root, pin set, and probe are

\[
\begin{gathered}
E=\{01,14,42,20,25,56,63\},\qquad
K=\frac12\log\frac{14}{9},\qquad \tanh K=\frac5{23},\\
z=3,\qquad S=\{0,1\},\qquad
M=500\sigma_1+2\sigma_2+\sigma_3.
\end{gathered}
\tag{4}
\]

Every coupling is positive and equal. The graph is a square joined to the root by a path of length three, with no other nearest-neighbor edges between the listed vertices. The pin at vertex \(0\) has zero probe weight, which is allowed.

Exact rational evaluation gives

\[
F_3=\frac{2567835661}{1706214911},
\tag{5}
\]

and the strict rational brackets

\[
\boxed{
\frac{6121059}{10^7}
<
\frac{d_3(\{0,1\})}{F_3^4/4}
<
\frac{6121060}{10^7}
<
\frac{6121146}{10^7}
<
\mathbb P(\{0,1\}\cap\mathcal I_3=\varnothing)
<
\frac{6121147}{10^7}.
}
\tag{6}
\]

Thus (3) fails. In decimal form, only for orientation, the compared quantities are approximately \(0.6121059692650218\) and \(0.6121146339083295\). The certificate uses the rational inequalities (6), not rounded arithmetic.

Here is a complete finite formula for each side, implemented in [the exact checker](overlap-multipin-check.py). After canceling edge constants, the one-replica spin probability is

\[
\mu(s)=\frac1Z
\prod_{\{x,y\}\in E}
\left(\frac9{14}\right)^{\mathbf1_{\{s_x\ne s_y\}}},
\qquad s\in\{-1,1\}^7.
\tag{7}
\]

For \(\eta\in\{-1,1\}^{\{0,1\}}\) and \(\varepsilon\in\{-1,1\}\), sum the two-replica law to obtain

\[
p_{\eta,\varepsilon}
=\mathbb P(\rho_S=\eta,\rho_3=\varepsilon),\qquad
a_{\eta,\varepsilon}
=\mathbb E[A\mathbf1_{\{\rho_S=\eta,\rho_3=\varepsilon\}}],
\qquad
b_{\eta,\varepsilon}
=\mathbb E[B\mathbf1_{\{\rho_S=\eta,\rho_3=\varepsilon\}}].
\]

Binary conditional regression gives exactly

\[
d_3(S)=
\sum_\eta
\frac{p_{\eta,+}p_{\eta,-}}{p_{\eta,+}+p_{\eta,-}}
\left(\frac{a_{\eta,+}}{p_{\eta,+}}-\frac{a_{\eta,-}}{p_{\eta,-}}\right)
\left(\frac{b_{\eta,-}}{p_{\eta,-}}-\frac{b_{\eta,+}}{p_{\eta,+}}\right).
\tag{8}
\]

All denominators are positive. Equation (8) includes the mixed-sign pin patterns; it does not impose plus pins or replace the posterior by an unweighted geometry.

There is an independent one-replica check of every numerator in (8). For a subset \(T\subset\{0,1,3\}\), put \(m_j(T)=\mathbb E[M^j\sigma_T]\), \(j=0,1,2\). Replica independence gives

\[
\begin{aligned}
\mathbb E\rho_T&=m_0(T)^2,\\
\mathbb E[A\rho_T]&=\frac12\bigl[m_2(T)m_0(T)+m_1(T)^2\bigr],\\
\mathbb E[B\rho_T]&=\frac12\bigl[m_2(T)m_0(T)-m_1(T)^2\bigr].
\end{aligned}
\tag{9}
\]

Fourier inversion on these three observed bits reproduces all the direct two-replica sums. This checks (8) by a different computation.

For the current side, sum each edge's count into three states: zero, positive even, or odd. With \(q=e^{2K}=14/9\), their unnormalized weights are

\[
1,\qquad \cosh(2K)-1=\frac{q+q^{-1}}2-1,\qquad
\sinh(2K)=\frac{q-q^{-1}}2.
\tag{10}
\]

The support is determined by the nonzero states, and the source boundary by the odd states. Multiply the product of (10) by \(2^{k}\), where \(k\) counts all support components, including isolated vertices. Restrict to boundary \(xz\) and retain the component of \(z\). This is precisely the positive total-current law proved in [the pin-current construction](overlap-pin-current.md#positive-current-law-with-prescribed-colors), with no multiplicity cutoff. There are only \(3^7\) states. Its source-\(xz\) normalizer divided by the empty-source normalizer equals \(G(x,z)\); the checker verifies all seven ratios against (7).

Mix the endpoints with probabilities \(w_xG(x,z)/F_z\). If \(h_\varnothing,h_0,h_1,h_{01}\) are the probabilities that one root component meets the two pins in the indicated subset, the exact four-copy avoidance probability is

\[
\boxed{
P_{\mathrm{avoid}}
=h_\varnothing^4
+4h_\varnothing^3(h_0+h_1+h_{01})
+12h_\varnothing^2h_0h_1.
}
\tag{11}
\]

The three terms respectively allow zero, one, or two nonempty pin intersections; two nonempty intersections must be the disjoint singletons. The checker also obtains (11) by four independent disjoint-mask convolutions.

Equations (7)–(11) determine both rational quantities in (6). The checker verifies the lattice embedding, both evaluations of (8), every current normalizer, the four-copy probability, and the strict rational bounds. It uses only Python's exact Fraction arithmetic. Run it from the repository root with:

    uv run python research/critical-3d-ising-conformal-limit/work/overlap-multipin-check.py

The weaker candidate

\[
d_z(S)\ \stackrel{?}{\ge}\
\frac14F_z^4
\left[1-6\sum_{u\in S}
\left(\frac{G(z,u)F_u}{F_z}\right)^2\right]
\tag{12}
\]

is not contradicted by (4). Its right side divided by \(F_3^4/4\) is approximately \(0.19022967993691114\), and the checker verifies the positive exact difference from \(d_3(S)\). A failure of the stronger avoidance comparison does not imply a failure of its proposed additive consequence.

## Even source information on a path

The exact source-information identity suggests another possible approach. Let \(V_M=\mathbb EM^2>0\), and define

\[
\Lambda_S
=\frac{q_S^0(\rho_S)}{p_S(\rho_S)}
=\frac{\mathbb E[M^2\mid\rho_S]}{V_M},
\qquad
I_M(S)=\mathbb E(\Lambda_S-1)^2
=\chi^2(q_S^0\Vert p_S).
\tag{13}
\]

Here \(p_S\) is the original pin-pattern law and \(q_S^0\) is the color-averaged source experiment from [the exact information balance](overlap-pin-current.md#exact-information-balance). In particular \(I_M(S)=0\) when \(S\) contains at most one site. For two distinct sites, expanding the two overlap bits gives

\[
\boxed{
I_M(\{u,v\})
=\frac{G(u,v)^2
\operatorname{Cov}(M^2,\sigma_u\sigma_v)^2}
{V_M^2[1-G(u,v)^4]}.
}
\tag{14}
\]

One cannot bound (13), uniformly in the graph and pin set, by a constant times the sum of (14).

To prove this, take the free homogeneous path on vertices \(0,\ldots,L\), \(L\ge1\), at any fixed \(K>0\). Set

\[
t=\tanh K,\qquad \theta=t^2,\qquad
M=\sigma_0+\sigma_L,\qquad
a_L=\frac{t^{2L}}{(1+t^L)^2}.
\tag{15}
\]

The original edge spin products are independent with mean \(t\). Hence the overlap is a binary symmetric chain with independent edge products of mean \(\theta\).

Conditioning on every overlap color leaves independent active Ising systems at coupling \(2K\) on monochromatic components. The two path endpoints belong to the same component only when every overlap color agrees. Therefore

\[
\mathbb E[\sigma_0\sigma_L\mid\rho]
=[\tanh(2K)]^L\,
\mathbf1_{\{\rho_0=\cdots=\rho_L\}}.
\tag{16}
\]

For a nonempty pin set \(S=\{r_1<\cdots<r_k\}\), define

\[
P_S=\prod_{i=1}^{k-1}
\frac{1+\theta^{r_{i+1}-r_i}}2.
\]

This is the probability that all pinned overlap colors agree. The empty product for \(k=1\) equals one. Conditional on such agreement, (16) and the Markov chain law give

\[
\mathbb E[\sigma_0\sigma_L\mid\rho_S]
=\frac{t^L}{P_S}\,
\mathbf1_{\{\text{all pinned colors agree}\}}.
\]

Since \(V_M=2(1+t^L)\), taking the variance in (13) proves the exact formula

\[
\boxed{
I_M(S)
=a_L\left[
\prod_{i=1}^{k-1}
\frac2{1+\theta^{r_{i+1}-r_i}}-1\right]
\qquad(k\ge1).
}
\tag{17}
\]

For \(S=\varnothing\), the information is zero. In particular,

\[
I_M(\{u,v\})
=a_L\,\frac{1-\theta^{|u-v|}}{1+\theta^{|u-v|}}
\le a_L.
\tag{18}
\]

Taking every path vertex as a pin and putting \(r=2/(1+\theta)>1\), equations (17)–(18) give

\[
\frac{I_M(\{0,\ldots,L\})}
{\sum_{0\le u<v\le L}I_M(\{u,v\})}
\ge\frac{2(r^L-1)}{L(L+1)}
\longrightarrow\infty.
\tag{19}
\]

This is a homogeneous nearest-neighbor counterexample at every fixed positive coupling, including \(K=\beta_c\). It concerns free path domains, not the critical infinite-lattice state.

## Bernoulli pins at inverse-bubble density

The same obstruction survives the independent random pinning used by the response route. Let \(S_s\) be a Bernoulli-\(s\) subset of all \(n=L+1\) vertices. Each gap factor in (17) is at least \(r\). Averaging over the binomial number of pins, including the zero-pin case separately, gives

\[
\boxed{
\mathbb E I_M(S_s)
\ge a_L\left[
\frac{(1+s(r-1))^n}{r}
+\left(1-\frac1r\right)(1-s)^n-1
\right].
}
\tag{20}
\]

On the other hand,

\[
\mathbb E\sum_{\{u,v\}\subset S_s}I_M(\{u,v\})
=s^2\sum_{u<v}I_M(\{u,v\})
\le a_Ls^2\frac{n(n-1)}2.
\tag{21}
\]

For every fixed \(s>0\), the ratio of the left side of (20) to the left side of (21) is unbounded as \(L\to\infty\).

The bubble row sum of this graph obeys

\[
\mathcal B_L
=\max_z\sum_{u=0}^L G(z,u)^2
\le\frac{1+\theta}{1-\theta}.
\tag{22}
\]

For any fixed \(0<\alpha<1\), choose \(s=\alpha(1-\theta)/(1+\theta)\). Then \(s\mathcal B_L\le\alpha\), uniformly in \(L\), and the unbounded ratio still follows. In fact \(\mathcal B_L\to(1+\theta)/(1-\theta)\), so this is a density comparable to the inverse bubble, rather than an increasingly smaller window. Consequently no universal constant can establish

\[
\mathbb E I_M(S_s)\le
C s^2\sum_{u<v}I_M(\{u,v\})
\]

even on all homogeneous free nearest-neighbor paths at these densities. The small factor \(a_L\) cancels in this ratio; the conclusion is a failure of the proposed comparison, not a macroscopic information lower bound.

## What remains possible

The path calculation does not disprove an absolute diagram bound with fixed constants \(C<\infty\) and \(\alpha>0\), uniform in both the scale and the allowed pin density, such as

\[
\boxed{
V_M^2\,\mathbb E I_M(S_s)
\ \stackrel{?}{\le}\
C s^2\mathcal B_D R_D(0),
\qquad
R_D(0)=\frac14\sum_{z\in D}F_z^4,
\qquad s\mathcal B_D\le\alpha.
}
\tag{23}
\]

The right side in (23) uses the positive two-point profiles, which can be much larger than the exact two-pin source information. On the endpoint probe of a long path, the latter carries the exponentially small factor \(a_L\). Equations (19)–(21) therefore cannot be used to negate (23).

For the broad fixed probes and macroscopic pin boxes of the selected Coulomb sequence, \(\mathcal B_D\) and \(R_D(0)\) both have order \(\chi_N^2/N^3\), while \(V_M\) stays bounded away from zero and infinity. A bound (23) with constants independent of the selected scale would imply even source information of order \(O(\tau^2)\) at pin density \(s_N=\tau N^3/\chi_N^2\). The [hidden even-information theorem](replica-overlap-channel.md#the-hidden-even-source-statistic) instead requires a positive lower bound of order \(\tau\) for fixed sufficiently small \(\tau\). Thus (23), restricted to that actual-model setting, would exclude the branch. It is not proved here.

Likewise, (12), or a suitable averaged substitute at inverse-bubble density, remains a possible response target. The example (4) refutes a universal finite-graph proof of the stronger comparison (3); it does not refute the version restricted to actual critical free boxes or its infinite-volume passage. The coupling in (4) is illustrative, and no identification with \(\beta_c\) or transfer from the small domain to the full model is made.

## Review

Two independent complete written reviews passed all 23 equations and the entire permanent checker, and the research lead read and passed both files. Both reviewers executed the checker. Independent derivations also reproduced the counterexample through one-replica Fourier inversion and through a separate five-state two-current enumeration, including the marked empty-source root. Reviews checked the homogeneous induced-lattice embedding, both conditional-regression factors, every current normalizer, the rational brackets, the exact path and Bernoulli formulas, and the distinction between failed pair-information domination and the unresolved absolute bound (23). The checker passes all displayed rational comparisons. No numerical nonfailure search is used as evidence for an unresolved inequality.
