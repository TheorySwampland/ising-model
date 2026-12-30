# The leaf-source moment threshold: exact phases and joint limits

Unit: Ising 3.3.6. Research date: 2026-10-09.

This is a development companion to [the actual tree-source theorem](query-even-mode.md). Its binary recurrences and asymptotics were independently reconstructed from the original spin-edge law by the energy-bridge contributor, then compared with the query-bridge contributor's development. These are development contributions to one research result, not two nonparticipant reviews.

## Result

For the free full binary tree of depth \(h\), give each leaf weight one and each internal vertex weight zero. All physical edges have a fixed coupling \(J>0\), and \(t=\tanh J\). Use the actual two-replica complete-allocation source \(f_h\), its common even mode \(m_h\), and its original physical fourth deficit \(\delta_h\).

Set

\[
s=t^2,\qquad s_c=\frac1{2\sqrt2},\qquad
t_c=2^{-3/4}.
\]

The following exact limit exists for every fixed \(0<t<1\):

\[
\mathcal R(s)
=\lim_{h\to\infty}
\frac{\operatorname{Var}(f_h)}{\delta_h}.
\]

It is

\[
\boxed{
\mathcal R(s)=
\begin{cases}
\displaystyle
1+
\frac{4s^2(3+6s+s^2-50s^3+16s^4)}
{(1+3s-2s^2)(1+s-8s^2)(1+2s-7s^2)},
&0<s<s_c,\\[1.2em]
\displaystyle\frac{32\sqrt2-33}{3},
&s=s_c,\\[0.8em]
\displaystyle
1+\frac{4(1-s)(4s^2+7s-1)}
{3s^2(4s+3)},
&s_c<s<1.
\end{cases}}
\tag{A1}
\]

The function is continuous, strictly increasing below \(s_c\), and strictly decreasing above it. Thus

\[
\boxed{
\sup_{0<t<1}\lim_{h\to\infty}
\frac{\operatorname{Var}(f_h)}{\delta_h}
=
\frac{32\sqrt2-33}{3}
=4.084944665313014\ldots .
}
\tag{A2}
\]

This yields a stronger necessary lower value for any comparison constant claimed for every finite free ferromagnet and every nonnegative source. It does not prove that the displayed value bounds all finite depths, all trees, or all such sources.

The cancellation at the threshold is uniform. If \(h\to\infty\) and \(t_h\to t_c\), in any manner, then

\[
\boxed{
\frac{\operatorname{Var}(f_h)}{\delta_h}
\longrightarrow
\frac{32\sqrt2-33}{3}.
}
\tag{A3}
\]

In particular there is no unbounded finite-depth spike from approaching this moment threshold.

For a full \(b\)-ary tree, \(b\ge2\), at its corresponding moment threshold \(t=b^{-3/4}\), let

\[
y=\sqrt b,\qquad
A=y^2+y+1,\quad B=y^2+y-1,\quad C=y^2+3y+1.
\]

Then

\[
\boxed{
\lim_{h\to\infty}
\frac{\operatorname{Var}(f_h)}{\delta_h}
=
1+4\frac{A+2(y+1)^2B}{B^2C}.
}
\tag{A4}
\]

These threshold values decrease strictly with \(b\), and tend to one as \(b\to\infty\). Increasing regular branching at this particular threshold does not produce an unbounded comparison ratio.

All these statements concern actual finite tree Ising laws. Their moment threshold is not a claim about a thermodynamic transition in the full critical cubic model.

## 1. Physical normalization and the independent-edge construction

For the original spin sum

\[
X_h=\sum_{x\text{ leaf}}\sigma_x,\qquad
C_h=\mathbb EX_h^2,
\]

take an independent replica \(Y_h\), and write

\[
P_h=\frac{X_h+Y_h}{2},\qquad
Q_h=\frac{X_h-Y_h}{2},\qquad
q_x=\sigma_x\tau_x.
\]

The unchanged allocation densities and their even part are

\[
f_h=\frac{2\mathbb E(P_h^2\mid q)}{C_h},
\qquad
g_h=\frac{2\mathbb E(Q_h^2\mid q)}{C_h},
\qquad
m_h=\frac{f_h+g_h}{2}.
\tag{A5}
\]

All original ordered source pairs, including repeated labels, are retained. In particular,

\[
\delta_h
=\frac{3C_h^2-\mathbb EX_h^4}{2C_h^2},
\qquad
\operatorname{Var}(f_h)
=\delta_h+2\operatorname{Var}(m_h).
\tag{A6}
\]

The last equality follows directly in a finite tree: conditional on the complete allocation, the plus and minus spin systems are independent; independent-replica expansion gives
\(\mathbb E(P_h^2Q_h^2)=(\mathbb EX_h^4-C_h^2)/8\); and global color interchange makes the common even and odd parts orthogonal. It is the original same-source identity, not an alternative tree normalization.

In one replica, the root sign and all physical edge signs are independent. The root is fair and each edge sign has mean \(t\). Therefore the overlap-edge variables

\[
\kappa_e=q_xq_y
\]

are independent, with plus probability

\[
p=\frac{1+s}{2}.
\]

Conditional on complete \(q\), an edge has coupling \(2J\) if \(\kappa_e=+1\), and zero otherwise. Set

\[
I_e=\mathbf1_{\{\kappa_e=+1\}},\qquad
z_e=\frac{t}{p}I_e,\qquad
v=\mathbb Ez_e^2=\frac{2s}{1+s}.
\tag{A7}
\]

Thus \(\mathbb Ez_e=t\). These are precisely the independent variables induced by the physical pair-Ising allocation.

Let \(o\) be the root, and define

\[
R_h=\sum_{x\text{ leaf}}\prod_{e\in P_{ox}}z_e,
\qquad
M_h=\sum_{x,y\text{ leaves}}\prod_{e\in P_{xy}}z_e.
\tag{A8}
\]

The conditional same-color correlation along a path is its product of \(z_e\)'s. Consequently \(M_h=C_hm_h\). Write

\[
r_h=\mathbb ER_h,\quad
H_h=\mathbb ER_h^2,\quad
L_h=\operatorname{Cov}(M_h,R_h),\quad
V_h=\operatorname{Var}(M_h).
\]

Independently, let \(Z_h\) be the original leaf spin sum conditional on root spin plus. Its even moments are the original free spin moments. Define

\[
U_h=3r_hC_h-\mathbb EZ_h^3,\qquad
K_h=3C_h^2-\mathbb EZ_h^4.
\tag{A9}
\]

The root-to-leaf mean satisfies \(\mathbb EZ_h=r_h\). Hence

\[
\boxed{
\delta_h=\frac{K_h}{2C_h^2},\qquad
\operatorname{Var}(m_h)=\frac{V_h}{C_h^2},\qquad
\frac{\operatorname{Var}(f_h)}{\delta_h}=1+\frac{4V_h}{K_h}.
}
\tag{A10}
\]

The cancellation of \(C_h^2\) in the last ratio is exact at every finite depth.

## 2. Binary centered recurrences, rederived

Let unprimed variables refer to depth \(h\) and primed variables to depth \(h+1\). At depth zero the source is a single spin:

\[
r_0=C_0=H_0=1,\qquad U_0=K_0=2,\qquad L_0=V_0=0.
\]

For the two independent child branches, put \(B_i=z_iR_h^{(i)}\). Then

\[
R'=B_1+B_2,\qquad
M'=M_h^{(1)}+M_h^{(2)}+2B_1B_2.
\]

Here

\[
\mathbb EB_i=tr,\qquad
D:=\operatorname{Var}(B_i)=vH-sr^2,\qquad
\operatorname{Cov}(M_h^{(i)},B_i)=tL.
\]

Expanding these independent branch expressions gives

\[
\begin{aligned}
r'&=2tr,&
C'&=2C+2sr^2,&
H'&=2vH+2sr^2,\\
L'&=2tL+4trD,&
V'&=2V+8srL+8sr^2D+4D^2.
\end{aligned}
\tag{A11}
\]

For example, the covariance of \(2B_1B_2\) with \(B_1+B_2\) is \(4trD\). Its variance is \(8sr^2D+4D^2\), and twice its covariance with the two \(M_i\)'s is \(8srL\).

For the original spin sum, \(Z'=\theta_1Z_h^{(1)}+\theta_2Z_h^{(2)}\), where the independent physical edge signs have mean \(t\). Its third and fourth moments are

\[
\mathbb E(Z')^3
=2t\mathbb EZ_h^3+6trC,
\]

\[
\mathbb E(Z')^4
=2\mathbb EZ_h^4+8sr\mathbb EZ_h^3+6C^2.
\]

Inserting (A9) yields the positive recurrences

\[
\boxed{
U'=2tU+12t^3r^3,\qquad
K'=2K+8srU+12s^2r^4.
}
\tag{A12}
\]

These derivations independently reproduce the binary specialization of the companion manuscript's general-tree recursion.

## 3. Exact auxiliary solutions

Use the notation

\[
\lambda=2t,\quad q=4s=\lambda^2,\quad
\xi=\frac{4s}{1+s}=2v,\quad
\gamma=\frac{q^2}{2}=8s^2,\quad
e_s=\frac{1-s}{1+s}.
\tag{A13}
\]

The symbol \(q\) without a vertex subscript in this section is the scalar \(4s\), not the overlap field \(q_x\). Define the finite geometric polynomial

\[
S_h(z)=\sum_{j=0}^{h-1}z^j,\qquad S_0(z)=0.
\]

Its use includes \(q=1\) and \(\xi=1\) without a division by zero.

The recurrences have the exact solutions

\[
\boxed{
\begin{aligned}
r_h&=\lambda^h,\\
C_h&=2^h[1+sS_h(2s)],\\
H_h&=\frac{1+s}{2s}q^h-\frac{1-s}{2s}\xi^h,\\
D_h&=(1-s)q^h-e_s\xi^h,\\
U_h&=\lambda^h[2+6sS_h(q)],\\
L_h&=2\lambda^h[(1-s)S_h(q)-e_sS_h(\xi)].
\end{aligned}}
\tag{A14}
\]

For \(H_h\), solve its linear recurrence with forcing \(2sq^h\); the homogeneous factor is \(\xi<q\). Multiplication by \(v\), followed by subtraction of \(sr_h^2\), gives \(D_h\). For \(U_h\) and \(L_h\), dividing by \(r_h\) turns (A11)–(A12) into

\[
\frac{U_{h+1}}{r_{h+1}}-\frac{U_h}{r_h}=6sq^h,
\qquad
\frac{L_{h+1}}{r_{h+1}}-\frac{L_h}{r_h}=2D_h.
\]

This proves all of (A14).

The relevant competition in (A12) and the \(V\) recurrence is between the homogeneous factor \(2^h\) and the forcing \(r_h^4=q^{2h}\). Their relative factor is \(\gamma\), rather than \(q\) or the two-point factor \(2s\).

## 4. Below the moment threshold

Assume \(0<s<s_c\), so \(\gamma<1\) and \(2s<1\). All normalized forcing sums in the \(K,V\) recurrences converge absolutely. The elementary identity

\[
\sum_{h\ge0}x^hS_h(z)
=\frac{x}{(1-x)(1-xz)}
\tag{A15}
\]

holds whenever the displayed series converge, including \(z=1\).

For \(K\), (A12), (A14), and division by \(2^{h+1}\) give

\[
\begin{aligned}
k_-(s):=\lim_{h\to\infty}\frac{K_h}{2^h}
&=2+4s\sum_{j\ge0}(2s)^j[2+6sS_j(4s)]
+6s^2\sum_{j\ge0}(8s^2)^j\\
&=\boxed{\frac{2(1-s)(1+3s-2s^2)}
{(1-2s)(1-8s^2)}}.
\end{aligned}
\tag{A16}
\]

For \(V\), the three forcing terms yield

\[
v_-(s)
=4s\sum_{j\ge0}\frac{r_jL_j}{2^j}
+4s\sum_{j\ge0}\frac{r_j^2D_j}{2^j}
+2\sum_{j\ge0}\frac{D_j^2}{2^j}.
\]

Use (A14) and apply (A15) to the geometric factors \(2s\), \(8s^2\), \(8s^2/(1+s)\), and \(8s^2/(1+s)^2\). After collecting equal denominators,

\[
\boxed{
\begin{aligned}
v_-(s):=\lim_{h\to\infty}\frac{V_h}{2^h}
={}&\frac{2(1-s)(6s^2-s+1)}
{(1-2s)(1-8s^2)}\\
&-\frac{4(1-s)(4s^2-2s+1)}
{(1-2s)(1+s-8s^2)}
+\frac{2(1-s)^2}{1+2s-7s^2}.
\end{aligned}}
\tag{A17}
\]

The original nonnegative forcing sum shows \(v_-(s)>0\) for \(s>0\); its collected expression need not be treated as a signed probabilistic representation.

Both physical amplitudes follow with

\[
c(s)=\frac{1-s}{1-2s}:
\qquad
\delta_h\sim\frac{k_-(s)}{2c(s)^2}2^{-h},
\qquad
\operatorname{Var}(m_h)\sim\frac{v_-(s)}{c(s)^2}2^{-h}.
\tag{A18}
\]

The apparently singular common moment factor cancels from their ratio. Exact rational simplification gives

\[
\frac{v_-(s)}{k_-(s)}
=
\frac{s^2(3+6s+s^2-50s^3+16s^4)}
{(1+3s-2s^2)(1+s-8s^2)(1+2s-7s^2)}.
\tag{A19}
\]

This proves the first case of (A1), including the internal resonances \(q=1\) and \(\xi=1\). The three remaining denominator factors are strictly positive up to \(s=s_c\).

## 5. At and above the moment threshold

Suppose \(s>s_c\). Then \(q>1\), and (A14) gives

\[
\frac{D_h}{r_h^2}\longrightarrow1-s,\qquad
\frac{U_h}{r_h^3}\longrightarrow\frac{6s}{4s-1},
\qquad
\frac{L_h}{r_h^3}\longrightarrow\frac{2(1-s)}{4s-1}.
\tag{A20}
\]

The normalized \(K,V\) forcing constants consequently are

\[
\boxed{
A_K(s)=\frac{12s^2(4s+3)}{4s-1},\qquad
A_V(s)=\frac{4(1-s)(4s^2+7s-1)}{4s-1}.
}
\tag{A21}
\]

Since the recurrence factor after division by \(r_{h+1}^4\) is \(2/q^2=1/\gamma<1\),

\[
\boxed{
\frac{K_h}{r_h^4}\longrightarrow
\frac{A_K(s)}{16s^2-2},\qquad
\frac{V_h}{r_h^4}\longrightarrow
\frac{A_V(s)}{16s^2-2}.
}
\tag{A22}
\]

This proves the upper case of (A1). It does not require \(2s<1\), because the physical \(C_h^2\) cancels exactly in (A10).

For individual physical amplitudes, keep the exact \(C_h\) in (A14). When \(s_c<s<1/2\), put \(c=(1-s)/(1-2s)\); then

\[
\delta_h\sim\frac{A_K(s)}{2(16s^2-2)c^2}(4s^2)^h,
\qquad
\operatorname{Var}(m_h)\sim
\frac{A_V(s)}{(16s^2-2)c^2}(4s^2)^h.
\tag{A23}
\]

Both tend to zero. At \(s=1/2\),

\[
\delta_h\sim15h^{-2},\qquad
\operatorname{Var}(m_h)\sim14h^{-2}.
\]

For \(s>1/2\), \(C_h\sim[s/(2s-1)]q^h\), so (A22) instead gives positive limiting values for both amplitudes. These remain auxiliary ordered leaf-source facts; no critical-lattice interpretation is made.

At \(s=s_c\), \(q^2=2\). The normalized forcing in (A21) converges, so Cesàro summation of the recurrence gives

\[
\frac{K_h}{h2^h}\longrightarrow\frac{A_K(s_c)}2,
\qquad
\frac{V_h}{h2^h}\longrightarrow\frac{A_V(s_c)}2.
\]

Writing \(u=\sqrt2\), the exact constants are

\[
\boxed{
\frac{C_h}{2^h}\longrightarrow\frac{3+u}{2},\qquad
\frac{K_h}{h2^h}\longrightarrow\frac{15+12u}{4},\qquad
\frac{V_h}{h2^h}\longrightarrow\frac{19+4u}{4}.
}
\tag{A24}
\]

Therefore

\[
\boxed{
\delta_h\sim\frac{3+6\sqrt2}{14}\frac{h}{2^h},
\qquad
\operatorname{Var}(m_h)\sim
\frac{23-10\sqrt2}{7}\frac{h}{2^h}.
}
\tag{A25}
\]

Taking their exact ratio gives the middle case of (A1). In particular the improved necessary constant is achieved as a limiting ratio while the actual fourth deficit still tends to zero.

## 6. Maximum of the fixed-parameter limits

Write the ratio in (A19) as \(P(s)/D(s)\), with

\[
P(s)=s^2(3+6s+s^2-50s^3+16s^4),
\]

\[
D(s)=(1+3s-2s^2)(1+s-8s^2)(1+2s-7s^2).
\]

Exact differentiation gives

\[
\mathcal R'(s)=\frac{8s\,Q(s)}{D(s)^2}
\quad(0<s<s_c),
\]

where

\[
Q(s)=3+18s+38s^2-32s^3-597s^4-346s^5
+2596s^6-1056s^7+320s^8-1088s^9.
\tag{A26}
\]

Here is a finite rational positivity certificate, instead of a numerical derivative plot. In the Bernstein basis on \(0\le s\le3/8\),

\[
Q(3x/8)
=\sum_{k=0}^9b_k\binom9k x^k(1-x)^{9-k},
\]

with the exact coefficients

\[
\begin{aligned}
(b_0,\ldots,b_9)=\bigg(&
3,\frac{15}{4},\frac{595}{128},\frac{5085}{896},
\frac{385155}{57344},\frac{1730557}{229376},\\
&\frac{14465499}{1835008},\frac{123339}{16384},
\frac{1705937}{262144},\frac{10733397}{2097152}
\bigg).
\end{aligned}
\tag{A27}
\]

Every coefficient is positive, and expansion reproduces (A26). Thus \(Q(s)>0\) on this interval, which contains \([0,s_c]\).

Above \(s_c\), direct differentiation of the upper expression in (A1) gives

\[
\mathcal R'(s)
=-\frac{8(32s^2+6s-3)}{3s^3(4s+3)^2}<0.
\tag{A28}
\]

Indeed \(32s^2\ge4\) there. Both one-sided formulas tend to the value in (A24), either directly or by retaining the leading pole coefficients in (A16)–(A17). This proves continuity, monotonicity, and (A2).

For any proposed universal \(K<(32\sqrt2-33)/3\), fix \(t=t_c\). Equation (A24) and positivity of \(K_h\) then give a sufficiently deep finite binary tree with \(\operatorname{Var}(f_h)>K\delta_h\). No numerical choice of \(t_c\), limiting infinite-tree state, or change of source law is needed for that finite counterexample argument.

## 7. Joint approach to the threshold

The fixed-parameter formulas alone would not rule out a finite-depth spike for a depth-dependent coupling. The exact auxiliary solutions do.

Work on the compact scalar interval

\[
\frac7{20}\le s\le\frac9{25},
\]

which contains \(s_c\). On it, \(q>1\), \(\xi>1\), and

\[
q^{-1}\le\frac57<\rho:=\frac{20}{27},
\qquad
\frac{\xi}{q}=\frac1{1+s}\le\rho.
\]

The denominators \(q-1,\xi-1\) stay strictly positive. Equations (A14) therefore imply, uniformly on this interval,

\[
\frac{U_h}{r_h^3}=\frac{6s}{4s-1}+O(\rho^h),\quad
\frac{L_h}{r_h^3}=\frac{2(1-s)}{4s-1}+O(\rho^h),\quad
\frac{D_h}{r_h^2}=1-s+O(\rho^h).
\]

In particular the two normalized forcing terms are

\[
A_K(s)+O(\rho^h),\qquad A_V(s)+O(\rho^h).
\]

On the same interval,

\[
\gamma\le\frac{648}{625},\qquad
\gamma\rho\le\frac{96}{125}<1.
\tag{A29}
\]

Sum the \(K,V\) recurrences after dividing by \(2^{h+1}\). The geometric errors sum uniformly, giving

\[
\boxed{
\frac{K_h}{2^h}
=\frac{A_K(s)}2S_h(\gamma)+O(1),\qquad
\frac{V_h}{2^h}
=\frac{A_V(s)}2S_h(\gamma)+O(1).
}
\tag{A30}
\]

The constants in both errors are independent of \(h,s\) on the displayed interval. The initial \(K_0=2\) is included in the bounded term.

Now let \(s_h\to s_c\), \(h\to\infty\). Then \(S_h(\gamma_h)\to\infty\): for any fixed integer \(m\), its first \(m\) summands tend to one and are present for all sufficiently large \(h\). Divide the two equations in (A30), use continuity and positivity of \(A_K,A_V\), and obtain (A3).

Thus the common singular growth cancels even in an arbitrary joint approach. It was not legitimate to infer a diverging physical ratio from a factor \((\gamma-1)^{-1}\) seen in either separate amplitude.

## 8. General branching at the threshold

The independent-branch expansion leading to (A11)–(A12) gives, for \(b\) children,

\[
\begin{aligned}
r'&=btr,&
H'&=bvH+b(b-1)sr^2,\\
U'&=btU+2b(b^2-1)t^3r^3,&
L'&=btL+2b(b-1)trD,\\
K'&=bK+4b(b-1)srU
+2b(b-1)(b^2+b-3)s^2r^4,\\
V'&=bV+4b(b-1)srL
+4b(b-1)^2sr^2D+2b(b-1)D^2.
\end{aligned}
\tag{A31}
\]

Here \(D=vH-sr^2\), and the depth-zero values are unchanged. The companion manuscript records the full independent-branch derivation and the separate physical fourth-moment expansion; both development contributors checked these coefficients.

At \(s=b^{-3/2}\), one has \(r_h^4=b^h\). The normalized auxiliary moments are affine contractions with limiting constants

\[
d_*=\frac{bs(1-s)}{b(1+s)-2},\qquad
u_*=\frac{2(b^2-1)s}{b^2s-1},\qquad
\ell_*=\frac{2(b-1)d_*}{b^2s-1}.
\tag{A32}
\]

Let

\[
\begin{aligned}
N_K&=4b(b-1)su_*+
2b(b-1)(b^2+b-3)s^2,\\
N_V&=4b(b-1)s\ell_*+
4b(b-1)^2sd_*+2b(b-1)d_*^2.
\end{aligned}
\]

Exactly as at the binary threshold,

\[
\frac{K_h}{hb^h}\longrightarrow\frac{N_K}{b},
\qquad
\frac{V_h}{hb^h}\longrightarrow\frac{N_V}{b}.
\tag{A33}
\]

Also \(C_h/b^h\to(1-s)/(1-bs)>0\), so both original physical amplitudes are of order \(hb^{-h}\) and tend to zero.

To simplify the ratio, put \(y=\sqrt b\) and use the \(A,B,C\) of (A4). Substitution into (A32) gives

\[
d_*=\frac{A}{y^3B},\qquad
u_*=\frac{2(y+1)(y^2+1)}{y^3},\qquad
\ell_*=\frac{2(y+1)A}{y^3B}.
\]

The two forcing constants then factor as

\[
N_K=\frac{2(y^2-1)AC}{y^4},\qquad
N_V=\frac{2(y^2-1)A}{y^4B^2}
[A+2(y+1)^2B].
\]

Their ratio proves (A4).

The dependence on branching is also controlled analytically. Decompose

\[
\frac{N_V}{N_K}
=\frac{A/B}{BC}
+2\frac{(y+1)^2/B}{C}.
\]

For \(y>1\), \(B,C\) are positive and strictly increasing. The first numerator \(A/B=1+2/B\) is decreasing. For the second,

\[
\frac{d}{dy}\frac{(y+1)^2}{B}
=-\frac{(y+1)(y+3)}{B^2}<0.
\]

Thus both positive summands decrease. Expansion at large \(y\) gives \(1+4N_V/N_K=1+8/b+O(b^{-3/2})\).

For the branching numbers compatible with a maximum graph degree at most six, the threshold calibrations are:

| Branches \(b\) | Maximum degree | Threshold \(t=b^{-3/4}\) | Limiting ratio |
| --- | --- | --- | --- |
| 2 | 3 | \(2^{-3/4}\) | \((32\sqrt2-33)/3=4.0849446653\ldots\) |
| 3 | 4 | \(3^{-3/4}\) | \(2.9188645551\ldots\) |
| 4 | 5 | \(4^{-3/4}\) | \(663/275=2.4109090909\ldots\) |
| 5 | 6 | \(5^{-3/4}\) | \(2.1237958336\ldots\) |

The decimals are evaluations of the exact radical formula (A4), not separate numerical evidence.

## 9. Verification, scope, and failure record

The dedicated [exact check](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/tree_threshold_exact.py) uses only standard-library integer and rational arithmetic. It checks:

* The finite closed formulas (A14) at eight rational values of \(s\), through depth 24, including both internal geometric resonances.
* The cancellation (A19) by exact polynomial cross multiplication.
* Both derivative identities and the complete positive Bernstein expansion (A27).
* All binary critical constants in the exact number field \(\mathbb Q(\sqrt2)\).
* The general-branching substitution and factorization (A4) as a rational-function identity in \(y\).
* The strict uniform geometric margin (A29).

Its [saved output](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/tree_threshold_exact.json) records PASS. The finite recurrences were already derived from the actual spin law; this algebra check verifies the new closed formulas and positivity certificate. It is a development check, not a nonparticipant review. The separate development checks of the companion manuscript independently compare its general recurrence with physical spin enumeration.

The conclusions retain the actual source and both physical pair normalizers. They remain restricted to finite free regular trees and boundary leaf weights. Arbitrarily deep regular trees do not embed as unit-edge cubic subgraphs: their exponential volume inside root distance \(h\) exceeds the size of a cubic ball. A maximum degree of at most six is necessary for a cubic embedding but is not sufficient. No deleted-edge tree calculation is identified with the full homogeneous critical lattice.

The threshold calculations do not exclude every finite universal comparison constant. They prove the necessary lower value (A2), and they close a specific proposed route to an unbounded ratio: neither a joint binary approach to \(\gamma=1\) nor increasing regular branching at its analogous threshold causes divergence. The supremum in (A2) is explicitly over fixed-parameter long-tree limits. No upper bound with that constant is asserted for finite depths or arbitrary source geometries.

The original three-dimensional critical non-Gaussian conformal-limit problem remains open. A successful source-variance comparison for that target must use its actual geometry and source allocation, beyond the tree information ceilings and moment recurrences examined here.

## Review status

The complete [nonparticipant review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/tree-threshold-appendix-review.md) passed. The reviewer independently reconstructed the two subthreshold sums and their cancellation, the critical constants, both monotonicity arguments, the uniform joint-limit estimate, and the general-branching factorization; the Bernstein coefficients were additionally checked by a separate exact polynomial conversion. The development check was not rerun as a substitute for review. The binary development was independent of the numerical guide and then checked against the query-bridge development; that joint work remains recorded as one development effort.

