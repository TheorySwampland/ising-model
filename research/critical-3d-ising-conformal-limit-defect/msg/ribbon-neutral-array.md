# A finite binding pressure for an infinite neutral ribbon array

Research date: 2026-10-08. This note constructs an actual many-defect interaction observable. For sufficiently separated periodic line pairs, the total pressure minus the sum of the individual pair tensions has a finite, exhaustion-independent limit. The error from remote pairs is summable, with an explicit geometric example. A separate argument identifies the effect on any fixed finite group of pairs with a pressure in the canonical infinite signed background.

The result does not bound the absolute tension of one increasingly wide ribbon. It uses the normalized signed energy comparison jointly before adding positive costs. No spatial derivative of that comparison kernel or higher-cumulant bound is assumed.

## Physical array and pressure

Fix a nearest-neighbor word \(P\) from \(0\) to \(v\ne0\). For each index \(i\), choose a displacement \(u_i\), a finite endpoint connector \(U_i\), and a finite dual plaquette chain \(A_i\) with

\[
\partial A_i
=P\oplus(P+u_i)\oplus U_i\oplus(U_i+v).
\tag{1}
\]

The bilateral repetition of \(A_i\) therefore inserts two periodic twist lines, at \(0\) and \(u_i\). Their pair is neutral over \(\mathbb F_2\). The single-pair pressure is the already defined

\[
t_i=T_P(u_i)\ge0.
\]

Normalize each finite cell along \(v\):

\[
A_i=D_i\oplus E_i\oplus(E_i+v),
\tag{2}
\]

where \(D_i\) contains at most one face from each \(v\)-translation orbit. Representatives may be chosen from \(A_i\). Put \(b_i=|D_i|\), and let \(R_i\) bound the sup-norm radius of the primal endpoint set crossing \(A_i\). Thus it also bounds the endpoints crossing \(D_i\). A cell with \(b_i=0\) has zero pressure and can be omitted from all pressure formulas.

Place the pairs at lattice translations \(a_i\), and write

\[
\delta_{ij}=\operatorname{dist}_{\ell^\infty}(a_j-a_i,\mathbb Rv).
\]

Assume the complete periodic tracks are locally finite and have the collar separation

\[
\delta_{ij}\ge2(R_i+R_j)+2\qquad(i\ne j).
\tag{3}
\]

In particular the complete primal source tracks are disjoint, even after arbitrary integer longitudinal shifts. The geometric array below satisfies all these conditions.

For a finite set \(I\) of indices, let

\[
\mathcal T(I)
=\lim_{N\to\infty}\frac1N
F\!\left(\partial\bigoplus_{i\in I}\bigoplus_{k=0}^{N-1}
(A_i+a_i+kv)\right).
\tag{4}
\]

Replacing the cells in (4) by \(D_i\) changes the finite free energy by at most \(4\beta_c\sum_{i\in I}|E_i|\), so it leaves the pressure unchanged. Their union is a finite packet with disjoint translates. Hence the pressure theorem applies, and \(\mathcal T(I)\) is finite and nonnegative. It is the cost of the actual union of line-pair fluxes, independently of the auxiliary endpoint connectors. Translation invariance gives \(\mathcal T(\{i\})=t_i\).

Define the finite binding pressure

\[
\mathcal B(I)=\sum_{i\in I}t_i-\mathcal T(I).
\tag{5}
\]

## Uniform interaction kernel

Let \(\mathscr D_i\) be the primal bonds crossing \(D_i\). Define the exact nonnegative kernel

\[
\begin{aligned}
K_{ij}=4\beta_c^2
\sum_{\substack{e=xy\in\mathscr D_i\\f=zw\in\mathscr D_j}}
\sum_{r\in\mathbb Z}\Big[
&G_c(z+a_j+rv-x-a_i)\,
G_c(w+a_j+rv-y-a_i)\\
&+G_c(w+a_j+rv-x-a_i)\,
G_c(z+a_j+rv-y-a_i)
\Big].
\end{aligned}
\tag{6}
\]

It is symmetric in \(i,j\). The index \(r\) is a relative longitudinal period. The [phase-uniform line sum](ribbon-transverse-curvature.md), with the collar (3), gives

\[
\boxed{\quad
K_{ij}\le
\frac{C_*b_i b_j}{1+\delta_{ij}},
\qquad C_*=2560\beta_c^2K_{\rm IR}^2.
\quad}
\tag{7}
\]

For clarity, an endpoint difference is \(a_j-a_i+rv+\xi\), where \(\|\xi\|_\infty\le R_i+R_j\). Its norm is at least half of \(\|a_j-a_i+rv\|_\infty\), and is nonzero by (3). The two propagator products, the source factors \((2\beta_c)^2\), and the uniform sum

\[
\sum_{r\in\mathbb Z}
(1+\|a_j-a_i+rv\|_\infty)^{-2}
\le\frac{20}{1+\delta_{ij}}
\]

give (7), with the same deliberately generous factor \(128\times20\). No infrared value at the origin is used.

For disjoint finite groups \(I,J\), interpolate the two complete finite-length flip masks independently in the homogeneous critical background. Their supports are disjoint by (3); every intermediate coupling remains in \([-\beta_c,\beta_c]\). The exact mixed logarithm and the signed energy product theorem give, after division by \(N\) and the pressure limit,

\[
\big|\mathcal T(I\cup J)-\mathcal T(I)-\mathcal T(J)\big|
\le\sum_{i\in I}\sum_{j\in J}K_{ij}.
\tag{8}
\]

At finite length, the longitudinal pair count is \((N-|r|)_+\); divided by \(N\), it is at most one. This justifies the entire line sum in (6). Endpoint normal-form corrections are removed at fixed finite \(I,J\) before taking the pressure; no estimate uniform in the number of clusters is required for those corrections.

Disorder composition additionally fixes the sign:

\[
\boxed{\quad
0\le\mathcal T(I)+\mathcal T(J)-\mathcal T(I\cup J)
\le\sum_{i\in I,j\in J}K_{ij}.
\quad}
\tag{9}
\]

The lower bound is a statement about the whole physical disorder insertions. It does not assert that energy covariances in intervening signed backgrounds are nonnegative.

## Infinite binding counterterm

Taking \(J=\{j\}\) in (9) proves

\[
\boxed{\quad
0\le\mathcal B(I\cup\{j\})-\mathcal B(I)
\le\sum_{i\in I}K_{ij}.
\quad}
\tag{10}
\]

Thus the total binding pressure is monotone under inclusion of clusters. Assume

\[
\mathscr K:=\sum_{i<j}K_{ij}<\infty.
\tag{11}
\]

Adding clusters one at a time and using (10) yields

\[
0\le\mathcal B(I)\le\sum_{\substack{i<j\\i,j\in I}}K_{ij}\le\mathscr K.
\]

Consequently the directed limit over finite index sets exists:

\[
\boxed{\quad
\mathcal B_\infty=\lim_{I\uparrow\mathbb N}\mathcal B(I)
\in[0,\mathscr K].
\quad}
\tag{12}
\]

It is independent of the increasing exhaustion and its order. For every finite \(I\), the precise tail estimate is

\[
\boxed{\quad
0\le\mathcal B_\infty-\mathcal B(I)
\le\sum_{\substack{i<j\\\{i,j\}\not\subset I}}K_{ij}.
\quad}
\tag{13}
\]

Indeed, for any larger finite set, (10) bounds the increase by the old-new and new-new pair sums; then take the directed limit.

Equivalently,

\[
\mathcal T(I)-\sum_{i\in I}T_P(u_i)\longrightarrow-\mathcal B_\infty.
\tag{14}
\]

This is a renormalized interaction pressure. The sum of the individual tensions may diverge. No finite absolute partition ratio or absolute pressure for the entire infinite array is asserted by (14).

## Commuting the two renormalized limits

There is a uniform finite-length version. For the normalized cells, write

\[
f_N(I)=F\!\left(\partial\bigoplus_{i\in I}\bigoplus_{k=0}^{N-1}
(D_i+a_i+kv)\right),
\qquad
\mathcal B_N(I)=\sum_{i\in I}f_N(\{i\})-f_N(I).
\]

The same finite comparison used for (8) has longitudinal pair count \((N-|r|)_+\le N\). Thus the inclusion increment of \(\mathcal B_N\) is nonnegative and bounded by \(N\) times the right side of (10). At every fixed \(N\), the directed limit \(\mathcal B_N(\infty)\) consequently exists. This notation denotes a numerical limit of renormalized finite-ratio logarithms, not a partition ratio for an infinite insertion. It satisfies

\[
\boxed{\quad
0\le\frac{\mathcal B_N(\infty)-\mathcal B_N(I)}N
\le\sum_{\substack{i<j\\\{i,j\}\not\subset I}}K_{ij}.
\quad}
\tag{14a}
\]

The tail bound is uniform in the finite length. At fixed finite \(I\), pressure convergence gives \(\mathcal B_N(I)/N\to\mathcal B(I)\). First choose \(I\) to make the tail in (14a) small, then take \(N\to\infty\). This proves

\[
\boxed{\quad
\lim_{N\to\infty}\frac{\mathcal B_N(\infty)}N
=\mathcal B_\infty.
\quad}
\tag{14b}
\]

The same conclusion holds along any simultaneous sequence \(N\to\infty\), \(I_N\uparrow\mathbb N\), with \(\mathcal B_N(I_N)/N\) in place of the left side. Thus the number-of-pairs and longitudinal limits commute for this renormalized quantity. This follows from a uniform tail estimate, not from a formal interchange of infinite partition functions.

For the original finite cells \(A_i\), rather than their normalized representatives, the same conclusion holds under the sufficient stronger condition

\[
\sum_{i<j}\frac{|A_i||A_j|}{1+\delta_{ij}}<\infty.
\tag{14c}
\]

Use their unreduced translates in the positive comparison sum. The finite-length tail estimate then uses the raw face counts; its fixed-finite-set pressure limit is still \(\mathcal B(I)\) by (2). Condition (14c) is automatic for the identical geometric array below. Without it, (14a)–(14b) are asserted for the normalized finite packets, while the pressure statements (12)–(14) still concern the original physical line pairs.

## Canonical infinite-background interface

The conclusion also has an interpretation in the actual infinite signed model. For any index set \(J\), let \(\kappa_J\) flip all bonds in the bilateral periodic tracks

\[
\bigcup_{j\in J}\bigcup_{k\in\mathbb Z}
(\mathscr D_j+a_j+kv).
\]

The hypotheses make this a locally finite, periodic, critically dominated coupling field. Its canonical Gibbs state exists and is unique by the established signed theorem. The bilateral normal form in (2) telescopes exactly, so these are the original neutral-pair fluxes; no endpoint corrections remain in the infinite tracks.

Fix a finite group \(A\), disjoint from \(J\). Let \(p_{A\mid J}\) be the pressure of flipping the \(A\)-packet in this background. The source bonds are initially positive because the tracks are disjoint. Its pressure exists by the periodic packet theorem. Define its insertion cost per period by

\[
\mathcal C_A(J)=-p_{A\mid J}.
\tag{15}
\]

For finite \(J\), the actual pressure identity is

\[
\boxed{\quad
\mathcal C_A(J)=\mathcal T(A\cup J)-\mathcal T(J).
\quad}
\tag{16}
\]

The sign is important: the logarithmic insertion pressure is the old cost minus the new cost. To justify (16), begin with the finite-length \(J\)-insertion in the homogeneous state and soften the \(A\)-packet. Its derivative is the average of the local source expectations. Periods far from the two ends converge to the fully periodic \(J\)-background with the same softening. The established interior pressure identity, followed by integration, proves (16). It does not identify a finite-ribbon state with an infinite-background state before taking the pressure limit.

For finite disjoint \(A,I,J\), the same normalized comparison in the signed background of \(I\) gives

\[
\boxed{\quad
|\mathcal C_A(I\cup J)-\mathcal C_A(I)|
\le\sum_{i\in A,j\in J}K_{ij}.
\quad}
\tag{17}
\]

The comparison is uniform in the background \(I\). A sign for this conditional change is neither required nor claimed.

For an infinite external set \(J\), suppose only that the cross sum \(\sum_{i\in A,j\in J}K_{ij}\) is finite; the full pair sum (11) is not needed for this part. Equation (17) gives a quantitative Cauchy limit along finite exhaustions. This limit equals the insertion pressure in the canonical field \(\kappa_J\). One way to check the identification is to use the uniform packet error

\[
|\Phi_N^{J_0}-Np_{A\mid J_0}|\le Q_N^A,
\qquad Q_N^A=O_A(\log(N+1)),
\]

whose constant is independent of the signed external background \(J_0\). At fixed \(N\), local canonical continuity sends the bounded finite insertion from \(J_0\uparrow J\) to \(J\). The pressure difference is then at most \(2Q_N^A/N\) in the limit; send \(N\to\infty\). This argument avoids any interchange of an uncontrolled infinite partition function.

In particular,

\[
\boxed{\quad
\mathcal C_A(J)
=\lim_{J_0\uparrow J}
[\mathcal T(A\cup J_0)-\mathcal T(J_0)],
\quad}
\tag{18}
\]

and (9) gives the physical binding correction

\[
\boxed{\quad
0\le\mathcal T(A)-\mathcal C_A(J)
\le\sum_{i\in A,j\in J}K_{ij}.
\quad}
\tag{19}
\]

Here \(\mathcal T(A)\) already includes binding among the members of \(A\), so (19) measures only their interaction with the external set. Relative to the sum of their individual tensions, the reduction is instead

\[
\sum_{i\in A}t_i-\mathcal C_A(J)
=\mathcal B(A)+[\mathcal T(A)-\mathcal C_A(J)].
\]

For every finite \(J_0\subset J\), its tail error obeys

\[
|\mathcal C_A(J)-\mathcal C_A(J_0)|
\le\sum_{i\in A,j\in J\setminus J_0}K_{ij}.
\tag{20}
\]

The insertion cost \(\mathcal C_A(J)\) itself may have either sign in a signed background. It is its reduction from the isolated cost \(\mathcal T(A)\) that is nonnegative in (19). That correction need not be monotone under arbitrary changes of the external set; the absolute tail estimate (20) is the statement proved here.

## A geometric array

Take identical nonempty normalized dipole packets, with \(b_i=b\) and a common endpoint radius \(R_0\). Fix \(w\) independent of \(v\), choose an integer \(L\ge1\), and place them at

\[
a_j=L2^j w,\qquad j=0,1,2,\ldots.
\]

Put

\[
s=L\delta_v(w),\qquad
K_0=C_*b^2,
\]

and choose \(s\ge4R_0+2\). The collar and local-finiteness conditions hold. For \(0\le i<j\),

\[
\delta_{ij}=s(2^j-2^i)\ge s2^{j-1},
\qquad
K_{ij}\le\frac{2K_0}{s2^j}.
\tag{21}
\]

Since \(\sum_{j\ge1}j2^{-j}=2\),

\[
\boxed{\quad
0\le\mathcal B_\infty\le\frac{4K_0}{s}.
\quad}
\tag{22}
\]

For \(I_n=\{0,\ldots,n-1\}\), the exact geometric tail calculation gives

\[
\boxed{\quad
0\le\mathcal B_\infty-\mathcal B(I_n)
\le\frac{4K_0(n+1)}{s2^n}.
\quad}
\tag{23}
\]

The addition correction of the \(j\)-th full-strength dipole, after subtracting its individual tension, is at most \(2K_0j/(s2^j)\). These corrections are absolutely summable.

As another physical interpretation, place one identical probe dipole at the origin and regard the entire geometric array as its external background. Its canonical insertion cost satisfies

\[
0\le T_P(u)-\mathcal C_{\{\mathrm{probe}\}}(\mathbb N)
\le\frac{2K_0}{s},
\tag{24}
\]

and omitting the external indices \(j\ge n\) changes that cost by at most \(2K_0/(s2^n)\). There are infinitely many full sign-flip tracks, not softened amplitudes. Their distant effect on this actual pressure is nevertheless summable.

Two arrays that agree on \(I_n\) and both satisfy the same geometric tail bounds have binding limits differing by at most the sum of their bounds in (23). Thus remote full-strength rearrangements are harmless at the stated summable scale; no continuity of an unnormalized infinite product has been assumed.

## Scope

This produces a finite interaction counterterm for an infinite dilute set of neutral periodic defect pairs and identifies finite-cluster insertion costs in the corresponding canonical infinite background. The construction is invariant under exhaustion order and has explicit tail estimates.

The summable quantities are remote-cluster binding and insertion corrections. They are not a claimed spatial derivative of the two-line tension. The result does not establish \(T_P(d)=O(\log\delta_v(d))\), bounded large-angle anisotropy, a summable force for a single pair whose separation grows one lattice step at a time, or a bulk conformal limit. It is a many-defect interaction estimate that remains valid when the absolute single-pair problem is left open.

## Review

The full note, including the finite-length and simultaneous-limit statements (14a)–(14c), passed the [independent actual-file review](ribbon-neutral-array-review.md). The review checked the signed conditional pressure identity, the isolated-cluster baseline, normal-form and raw-cell tails, canonical infinite-background identification, and geometric constants. A separate bounded constants audit and the research coordinator's full reconstruction also passed.
