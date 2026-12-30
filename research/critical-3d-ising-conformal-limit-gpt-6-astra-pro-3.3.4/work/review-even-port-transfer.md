# Independent review of the two-near-port current and heat interface

Date: 2026-10-07, batch 8. Reviewer: root, independently of the packet-transfer author. **Verdict: the actual-model deductions and the explicitly restricted matrix calibration pass.** The complete manuscript was read, and the new source weights, finite-window limits, heat estimates, and scale obstruction were recomputed. This is not a proof of the conditional intersection lower bound.

The reviewed manuscript, before the review-status edit, has 30,515 bytes, SHA256
\(\texttt{67f484346ae7be469b479bebb7f069b35533887a4877b7afce1f101ba11987e9}\)
and Git blob
\(\texttt{bac72c4747d49e8fac0f09f5f17c647d922dccf2}\).
These identify the text read, not mathematical evidence.

## 1. Imported current theorem and its actual scope

The author read the four source manuscripts/reviews in the table of
[even-port-transfer.md, §1](even-port-transfer.md) completely at
[ebb004c0d9f62e2e27cd89c79249941493201241](https://github.com/TheorySwampland/ising-model/tree/ebb004c0d9f62e2e27cd89c79249941493201241).
For this non-author review, the complete regular-guard manuscript (GS1–GS21)
was additionally read from that fixed revision, including its source-count,
last-regular-radius, local-window, and ordered-limit calculations.
Its already established historical current lemmas remain imported inputs.
The new interface needs only the single far-port case \(k=1\); it does not
depend on independently rederiving the entire growing-cardinality theorem.

The guard's lower envelope \(g_*(H)\ge cH^{-5/3}\) is used at the selected
regular radius. The computation \(C/[Sg_*(H)^2]\le CH^{10/3}/S\) is correct.
Its exterior root exponent is \(\nu<1/5\), the derived odd-source transport
exponent is \(a<1/30\), and the local observation exponent is \(d<1/90\).
These are three different theorems, with different geometry. No arbitrary
deleted domain or common two-near-root odd-source theorem is inserted.
The relative \(\Omega\) error also keeps its distinction from an absolute
error when \(\Omega\) can grow with \(k\).

The input \(\chi_N\ge cN^{4/3}\) is credited to the peer's stated actual-model
susceptibility input. The new estimates have separate forms using only
\(\chi_D/\chi_N\), so adopting an optional power specialization does not
silently change the theorem's base assumptions.

## 2. Switching preserves the original four source marks

For a finite free graph and \(F_xF_y>0\),
\[
 -\kappa_4(M,M,\sigma_x,\sigma_y)
 =\sum_{a,b}w_aw_b Q(a,x,b,y).
\]
Marked four-point switching, with repeated marks retained, gives
\[
 Q(a,x,b,y)=2G_{ax}G_{by}
   \mathbb P^{ax,by}(x\leftrightarrow y).
\]
Division by the displayed original normalizer proves (2.4) with
\(\pi_x(a)=w_aG_{ax}/F_x\) and independent pair currents.
Zero pair partitions have zero mixture mass and are explicitly omitted.
In particular, the two currents do not each acquire a further vacuum.
The cases \(x=y\) and \(a=x\) are correctly interpreted with marked vertices
and parity source sets, not by deleting a coincident mark from the event.

Multiplying (2.4) by
\(\nu(x)\nu(y)=w_xF_xw_yF_y/V^2\) and summing shows why the exact
spin identity
\[
 \delta=\sum_{x,y}\nu(x)\nu(y)R_{xy}
\]
has no missing factor of two. Both \(\pi_x\) and \(\nu\) are probability
weights, but they select different objects. No post-deletion source
normalization is used.

The infinite-volume statement is deliberately one sided for cylinder
connections. At fixed finite source and finite observation edge set, local
current convergence passes the cylinder probability, whereas full
finite-volume connectivity dominates it. The spin expression passes
directly through its finite collection of moments. This proves (2.5)
without identifying a nonlocal connection event through weak convergence.
Increasing the observation box preserves a lower bound, not an unproved
equality. Every witness used later is of this permissible kind.

## 3. Heat averaging and the second-moment certificate

Substitution of the response decomposition into the covariance loss gives
\[
 \mathscr C_N(t)=\operatorname{Tr}(A_NP_{N,t})
 =b_N(t)-\mathcal F_N(t)/2.
\]
Hilbert–Schmidt Cauchy–Schwarz and the actual purity bound yield
\(\delta_N\ge c_Rt^{3/2}\mathscr C_N(t)^2\).
This calculation uses the finite physical box for the heat trace; it is not
a heat trace on all of \(\mathbb Z^3\).

Under the explicitly normalized positive heat/source law, \(I_N>0\)
implies a union connection: concatenate the first component path to a
witness vertex with the reversed second component path. This sufficient
event need not represent every way in which the two total-current roots
connect. Cauchy–Schwarz therefore gives exactly
\[
 \mathscr C_N(t)\ge b_N(t)
       \frac{(\mathbb E I_N)^2}{\mathbb E I_N^2}.
\]
The first moment must be positive; a separate size lower bound for it is
unnecessary when its second-moment ratio is controlled. A conditional
good sector of probability \(\rho\) contributes at least \(\rho/K\).
The constants and the square in (3.6) follow from \(b_N(t_0)\ge1/2\).

For the cutoff variant, the independently reviewed
[deletion-clock-bridge.md, §§6–7](deletion-clock-bridge.md)
provides the stronger entrywise estimate
\[
 h_{N,\chi}(t)\le Ct^{-3/2}\delta_N.
\]
The same finite-window argument consequently gives (3.9), with the
second-moment ratio to the first power. The cutoff is in a fixed positive
source plateau, and both far-mark distributions remain the original
\(\pi_x,\pi_y\). The text does not apply this entrywise domination where
the uncut source could be arbitrarily small.

All-scale positive lower bounds imply that every corresponding block
variance tangent is non-Gaussian. An unbounded subsequence gives that
conclusion only on that subsequence. Neither form, by itself, specifies
the original fixed power normalization or the full conformal limit.

## 4. Endpoint truncation and local IIC mixing

The near-endpoint mass is exactly
\[
 \varepsilon_N(D)=
 \frac{\sum_{\|a-x\|_\infty\le D}w_xw_aG_{ax}}{V_N}.
\]
Boundedness and \(O(N^3)\) support of the source bound the numerator by
\(C_gN^3\chi_{\lceil D\rceil}\); the previously proved variance comparison
supplies the denominator \(V_N\ge c_gN^3\chi_N\).
For a single heat leg,
\[
 V_N^{-1}\langle u q_D,P_{N,t}u\rangle
 \le V_N^{-1}\|u q_D\|_2\|u\|_2
 \le\sqrt{\varepsilon_N(D)}.
\]
This uses \(0\le q_D\le1\), not a uniform lower bound for \(F_x\).
The loss of two legs is at most twice the stated square root.

For roots \(\|x-y\|_\infty\le s\le D^d\), good marks lie outside the common
box \(\Lambda_D(x)\). A forbidden mark for the second root is covered by
\(\Lambda_{2D}(y)\), since \(s\le D\). Product TV costs at most \(2e_d(D)\);
the bad mixture mass is at most \(q_D(x)+q_{2D}(y)\).
The elementary inequality
\[
 m[j_s-2e_d(D)]\ge j_s-2e_d(D)-(1-m)
\]
for \(0\le j_s\le1\) proves (5.3), with zero truncation if the event lower
bound is negative. It entails no conditioning factor \(1/m\).
Multiplication by positive heat weights proves (5.5).

Inside the positive plateau, the finite-cube susceptibility comparison
gives \(F_x\ge c\chi_N\) uniformly. Thus
\(q_D(x)\le C\chi_{\lceil D\rceil}/\chi_N\), and the same mixture argument
applies to every event of the two local integer-current observations.
This proves the product-law TV bound (5.7), and multiplication gives the
sector-weighted error in (5.8). After conditioning on that sector, the
law error is still small; the sector's unconditional mass is a separate
question.

The specialization \(D=N^b\), \(b<2/3\), correctly gives an accessible
window exponent \(bd<1/135\), an annealed bad-mark error of order
\(N^{b-2/3}\), and a plateau TV error of order
\((\log N)^{-1/2}+N^{2b-4/3}+D^{-c_d}\).
Integer rounding of auxiliary radii does not alter these bounds.

## 5. The physical-scale obstruction is quantitative

The heat kernel is at most \(C(N^2t)^{-3/2}\), also at small \(N^2t\)
after enlarging \(C\). For every displacement \(z\),
\(\sum_xu_xu_{x+z}\le V_N\). Counting \(O((s+1)^3)\) displacements gives
\[
 B_{N,t}(s)\le C\min\{1,(s+1)^3/(N^3t^{3/2})\}.
\]
This uses no pointwise estimate for the source profile. It also applies
after inserting \(0\le\chi\le1\). Thus every \(o(N)\) root window has
vanishing weight at each fixed physical \(t>0\), even if the local
connection probability equals one. Setting
\(t_N\asymp(s_N/N)^2\) loses the factor
\(t_N^{3/2}\asymp(s_N/N)^3\) in either available defect certificate.
This is a limitation of the current estimates, not a theorem forbidding
an additional effective multiscale argument.

The separate source-normalization calculation is also exact:
\[
 \sum_{x,y}\nu(x)\nu(y)\frac{V_N}{F_xF_y}
 =\frac{(\sum_xw_x)^2}{V_N}\ge c_gN.
\]
Hence a mere \(e_NV_N\) upper error on the even covariance becomes an
uncontrolled \(e_N\) times this multiplier when only \(e_N=O(1/\log N)\)
is known. This observation does not rule out sharper cancellations.

## 6. Matrix calibration: the scope repair is necessary and present

The Gaussian radial kernel in §7 is PSD and has entries in \([0,1]\).
With the auxiliary \(G=I\), the manuscript correctly checks
\(\widetilde A\succeq0\), trace one, the displayed entrywise bounds on
\(\widetilde L\), the algebraic response decomposition,
\(I-\widetilde L\succeq0\), and
\(\operatorname{Tr}\widetilde A^2\le\widetilde\delta\).
Gaussian summation yields
\(\widetilde\delta\le C((\ell_N+1)/N)^3\); meanwhile local responses vanish
uniformly on windows \(s_N=o(\ell_N)\).

The review requested an explicit scope repair, which is incorporated in
the reviewed text:
\[
 (I-\widetilde L)_{xy}=-\widetilde L_{xy}<0\quad(x\ne y)
\]
on positive source sites. Thus this matrix is **not** an actual annealed
remainder covariance, whose entries are nonnegative. Nor has the
fourth-moment compatibility of \(\widetilde C\) with \(G=I\) been proved.
The calibration disproves an implication using only the listed matrix,
purity, and Gram properties. It does not disprove an implication using
the full actual deletion structure or the specified Ising model.

The earlier chain comparison concerns independently augmented source
clusters and is also kept within its stated auxiliary-model scope.
Neither calibration supplies an actual-model counterexample or an
unaugmented-current intersection estimate.

## 7. Approval boundary

The original-source even-port interface, the actual local IIC transfer,
the linear localized witness criterion, and the vanishing heat-sector
bound are approved with the displayed inputs. No finite numerical test is
needed to replace these exact calculations; such a test would not prove
the required infinite-volume lower bound.

The outstanding useful input is a nonvanishing connection event under a
fixed physical heat/source coupling, or a different estimate giving
\(\inf_N h_{N,\chi}(t_0)>0\). The current local theorem does not supply it.
This approval leaves the original research problem **UNSOLVED**.
