# Full matching reflection after exact singleton transport: the remaining finite coefficients

Date: 2026-10-06. Status: the exact singleton transport argument was independently checked in the reflected-multipoint subtask. This note records what it does and does not yield for a mirror with several matching bridges. **The full reflected weighted pairing inequality is not proved or refuted here.** No new Ising-graph enumeration is used.

## 1. Setup and the newly verified input

Let a finite zero-field ferromagnet consist of two identical halves exchanged by an involution \(\theta\), with arbitrary nonnegative couplings inside each half and matching couplings \(K_v\ge0\) between \(v\) and \(\theta v\). Write \(u'=\theta u\), and let \(u\) and every port in the odd set \(P\) belong to the same strict half, with \(u\notin P\). Put

\[
f_x=g_{\{x\}\cup P},\qquad
h_p=g_{P\setminus\{p\}},\qquad
D(x;P)=\sum_{p\in P}G_{xp}h_p-f_x.
\tag{1}
\]

The new exact input is

\[
D(u;P)\ge G_{uw}D(w;P)
\tag{2}
\]

on any finite zero-field ferromagnet, with \(u,w,P\) disjoint. Its native proof adds the source pair \(uw\) to the second current while including both added sources in the target \(\{u,w\}\). The stronger identity retains positive root-avoidance and nonroot multiplicity terms. The current author is recording that proof separately in [exact-singleton-product-transport.md](exact-singleton-product-transport.md).

The source overlap between the fixed first source set \(wP\) and the added pair \(uw\) is legitimate. For a recorded port component \(S\) avoiding \(u,w\), the first current's internal sources \((wP)\cap S\) can be nonempty, but its constrained internal and external factors are identical in the two laws. The second current is vacuum inside \(S\) in both laws. Their probability ratio is exactly \(G_{uw}^{G\setminus S}/G_{uw}^{G}\le1\), by GKS. The switching sources are \((0,uP)\leftrightarrow(uw,wP)\), and the added pair forces \(u\leftrightarrow w\). These facts account for every source and normalizer in (2).

The underlying selected source monotonicity agrees with Duminil-Copin–Lis–Qian, [*Conformal invariance of double random currents II: tightness and properties in the discrete*](https://www.unige.ch/~duminil/publi/2021XORII.pdf), §3.2, Lemma 3.3, printed p. 17. The proof here uses the explicit finite component factorization, not a source-support stochastic ordering.

The full matching-reflection target is stronger in a different respect:

\[
\mathcal W
=D(u;P)-D(u';P)
=\sum_{p\in P}(G_{up}-G_{u'p})h_p-(f_u-f_{u'})
\stackrel{?}{\ge}0.
\tag{3}
\]

Putting \(w=u'\) in (2) gives the coefficient \(G_{uu'}\), which is strictly smaller than one at finite couplings. Subtracting two inequalities of type (2), or replacing this coefficient by one, is not justified.

For a single matching bridge between otherwise independent halves, the exact bridge-addition calculation instead reduces (3) to

\[
D_L(u;P)-tG^L_{uv}D_L(v;P),
\qquad t=\tanh K_v.
\]

This is nonnegative by (2) and \(D_L(u;P)\ge0\). Thus the earlier single-bridge question is closed by the new input. The calculation below concerns the remaining bridges.

## 2. Exact addition of one more matching bridge

Start from any already coupled mirror and add a coupling increment \(J\ge0\) on

\[
b=\{v,\theta v\},\qquad t=\tanh J,\qquad c=g_b,\qquad z=1+tc.
\]

All unadorned moments below belong to the base mirror. For every spin set \(S\), the updated moment is exactly

\[
g_S(t)=\frac{g_S+t\,g_{S\triangle b}}{z}.
\tag{4}
\]

This formula includes collisions between the bridge ends and other marks through symmetric difference. Define

\[
\begin{aligned}
d_p&=G_{up}-G_{u'p},&
d_p^b&=g_{\{u,p\}\triangle b}-g_{\{u',p\}\triangle b},\\
F&=f_u-f_{u'},&
F^b&=g_{(\{u\}\cup P)\triangle b}-g_{(\{u'\}\cup P)\triangle b},\\
&&h_p^b&=g_{(P\setminus\{p\})\triangle b}.
\end{aligned}
\tag{5}
\]

Substitution into (3) gives a quadratic polynomial with its full normalization:

\[
\boxed{
z^2\mathcal W(t)=A+tB+t^2C,
}
\tag{6}
\]

where

\[
\begin{aligned}
A&=\sum_p d_ph_p-F=\mathcal W(0),\\
B&=\sum_p(d_p^b h_p+d_p h_p^b)-F^b-cF,\\
C&=\sum_p d_p^b h_p^b-cF^b.
\end{aligned}
\tag{7}
\]

Indeed, the pairing term is the product of two updated correlations, while the updated \(F\) has only one denominator. Its numerator must therefore be multiplied by \(z\); this produces exactly \(-cF\) in \(B\) and \(-cF^b\) in \(C\). No differentiation or approximation is used.

An induction hypothesis on the number of bridges supplies only \(A\ge0\). The ordinary exact transport theorem (2) does not supply the required signs of \(B\) and \(C\). In particular, the sets shifted by \(b\) generally contain the opposite-half point \(\theta v\), so they do not satisfy the same-side port geometry in (3). Treating them as another instance of the reflected induction hypothesis would change that hypothesis.

Nonnegative \(B,C\) would be sufficient, but is not necessary. An exact scalar form of the remaining bridge condition is

\[
A\ge0,\qquad A+B+C\ge0,
\tag{8}
\]

together with

\[
4AC\ge B^2
\quad\text{if }C>0\text{ and }-2C<B<0.
\tag{9}
\]

These are precisely the conditions that \(A+tB+t^2C\ge0\) on \(0\le t\le1\): in the exceptional case its minimum is at \(-B/(2C)\); otherwise it is at an endpoint. The value \(t=1\) is the continuous infinite-coupling limit of this single increment. Equations (8)–(9) isolate the finite algebra that a multiple-bridge argument must control; they are not asserted to follow from the known input.

### The root matching bridge is a valid special case

If \(b=\{u,u'\}\), spin cancellation gives \(d_p^b=-d_p\) and \(F^b=-F\), so

\[
d_p(t)=\frac{1-t}{z}d_p,\qquad
F(t)=\frac{1-t}{z}F.
\]

GKS gives \(h_p^b\ge c h_p\), hence \(h_p(t)\ge h_p\). Since the same-side reflected two-point sign gives \(d_p\ge0\),

\[
\mathcal W(t)
=\frac{1-t}{z}
\left[\sum_p d_p h_p(t)-F\right]
\ge\frac{1-t}{z}\mathcal W(0).
\tag{10}
\]

Thus a root bridge can be added last without spoiling an already established reflected inequality. This exact cancellation does not hold for an arbitrary spectator bridge.

## 3. What two-pin conditioning really gives

There is an exact conditional restatement of (3). Put \(c_u=G_{uu'}<1\), and let \(\langle\cdot\rangle_{+-}\) denote conditioning on \(\sigma_u=+1,\sigma_{u'}=-1\). Zero-field spin-flip symmetry gives

\[
\mathbb P(\sigma_u=+1,\sigma_{u'}=-1)
=\mathbb P(\sigma_u=-1,\sigma_{u'}=+1)
=\frac{1-c_u}{4}.
\]

For every odd spin product \(\sigma_S\),

\[
\langle(\sigma_u-\sigma_{u'})\sigma_S\rangle
=(1-c_u)\langle\sigma_S\rangle_{+-}.
\tag{11}
\]

The two equal-spin events contribute zero, and global spin flip equates the two remaining contributions. Therefore (3) is equivalent to

\[
\boxed{
\langle\sigma_P\rangle_{+-}
\stackrel{?}{\le}
\sum_{p\in P}\langle\sigma_p\rangle_{+-}\,
\langle\sigma_{P\setminus\{p\}}\rangle.
}
\tag{12}
\]

The last expectation on the right is the unconditioned mirror correlation. It is not the two-pin conditional correlation.

After the two pins are removed, the field on a remaining vertex \(x\) is \(J_{ux}-J_{u'x}\), in addition to any preexisting field. In the present zero-field mirror it has antisymmetric signs across the reflection. In particular, the plus-half and minus-half neighbor fields have opposite signs. The newly proved positive-field singleton–product theorem cannot be inserted into this conditional state while omitting its nonnegative-field hypothesis. Nor would replacing the last unconditioned moment in (12) by a conditional moment be an identity.

This restatement identifies a possible useful extension: a reflected two-pin moment inequality with its unconditioned spectator correlations. That extension still needs a proof.

## 4. The folded three-port remainder remains explicit

For \(P=\{a,b,c\}\), put

\[
\eta_x=\frac{\sigma_x-\sigma_{\theta x}}2,\qquad
\tau_x=\frac{\sigma_x+\sigma_{\theta x}}2.
\]

Under the matching mirror, global exchange of the two halves and global spin flip make the relevant odd-sector means and mixed two-point functions vanish. Expanding the four-spin products gives the exact identity

\[
\boxed{
\mathcal W
=-2\kappa_4(\eta_u,\eta_a,\eta_b,\eta_c)
-2\sum_{p\in P}
\operatorname{Cov}(\eta_u\eta_p,\tau_q\tau_r),
\qquad \{q,r\}=P\setminus\{p\}.
}
\tag{13}
\]

To check the factors, \(G_{up}-G_{u'p}=2\langle\eta_u\eta_p\rangle\), while

\[
f_u-f_{u'}
=2\sum_p\langle\eta_u\eta_p\tau_q\tau_r\rangle
+2\langle\eta_u\eta_a\eta_b\eta_c\rangle.
\]

The three pair products in the fourth cumulant are precisely the remaining \(\eta\)-sector terms.

The Lebowitz support-FKG mechanism already audited in [reflected-multipoint-response.md](reflected-multipoint-response.md) gives each mixed covariance in (13) a nonpositive sign. It does not require or imply that the marginal \(\eta\)-field is an ordinary Ising model. Its fourth cumulant can be positive because the random occupation support contributes a mixture term. The exact missing estimate is still

\[
\kappa_4(\eta_u,\eta_a,\eta_b,\eta_c)
\le-\sum_{p\in P}
\operatorname{Cov}(\eta_u\eta_p,\tau_q\tau_r).
\tag{14}
\]

The new source-augmentation argument proves the ordinary Ising positive-field statement. It has not, by itself, supplied (14) for this rotated mixture. Substituting an ordinary Ising cumulant sign for the left side would ignore the occupation law.

## 5. Present consequence for the lattice task

The new exact source theorem closes the one-matching-bridge transport criterion and its arbitrary nonnegative-field ghost formulation. It is strictly more informative than the earlier error bound at that step. Equations (6)–(9), (12), and (14) identify the remaining problem for a complete matching mirror in three equivalent useful forms: a bridge-increment quadratic, a conditional antisymmetric-field product response, and a folded mixed-sector compensation at three ports.

No zero-error full-mirror conclusion is adopted from these reductions. In particular, the reflected one-sided transfer of the actual critical two-point \(m^{-\kappa}\) relative response to every separated odd multipoint function still requires an additional full-mirror estimate or another local response argument. These calculations neither obstruct such an estimate nor establish the special-conformal cancellation needed for the intended continuum limit.
