# Independent review of the exact two-point and augmentation obstruction

Written 2026-10-06 by the source-multiplicity branch. This is a complete read-only mathematical review of [two-point-and-augmentation-obstruction.md](two-point-and-augmentation-obstruction.md), including its source laws, finite partition functions, asymptotic normalizers, fixed-root-parameter extension, and remote-port extension. The reviewed author file is fixed by the following byte-level identifiers.

| Item | Frozen value |
| --- | --- |
| Bytes | 26105 |
| Lines | 599 |
| SHA256 | 8ee6b709376df8e964c5b402e01e3b367b2c2ee78c56fb3901bc7c7ab65f45a5 |
| Git blob identifier | da5ff901cd8113f3b72fd2f47a194feedb1fe96d |

**Verdict: accepted as stated, with no author revision required.** On finite positive-coupling ferromagnets, exact equality of the two root-to-port correlations for every port and vanishing of both pair-augmentation gains do not imply continuity of the root multiplicity. This remains true with the full root correlation and the coupling of the actual root edge fixed. The result has the finite-graph scope stated by the author. It does not contradict a conclusion for the specified infinite critical lattice that uses additional spatial information about source-conditioned currents.

The review below independently reconstructs the spin formulas and gives a second calculation of the limiting multiplicities and covariances directly from the complete current law. It also records a small strengthening: both augmentation gains are strictly positive and of order \(y^2\), so the counterexample approaches the proposed modulus origin through positive gain parameters. That strengthening does not require any change to the author theorem.

No graph enumeration, symbolic algebra program, mathematical checker, or current-count cutoff was executed for this review. Local computation was limited to reading the files and calculating their byte-level identifiers. The earlier collaboration that led to the star construction is disclosed in the author note; agreement with that collaboration is not used as a substitute for the derivations below.

## 1. Source conventions and the quantities being compared

The author uses dimensionless positive edge couplings and complete integer weights

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A=\sum_{\partial n=A}w(n),
\qquad
\mu_A(n)=\frac{w(n)\mathbf1_{\{\partial n=A\}}}{Z_A}.
\tag{R1}
\]

The current vacuum partition \(Z_0\) differs from the usual unnormalized spin partition by the factor \(2^{-|V|}\). This distinction is handled correctly in the author’s equations (9) and (13). The ratio \(g_A=Z_A/Z_0\) is the normalized spin moment.

For \(P=\{a,b,c\}\), \(A_x=\{x,a,b,c\}\), and \(Q_x=\mu_0\otimes\mu_{A_x}\), the component count

\[
K_x=|P\cap C_x|
\]

is defined using positive support of the full sum of the two integer currents. Every component of that sum contains an even number of its total sources. The component containing \(x\) therefore contains either one or three ports. In particular, \(1\le K_x\le3\), and no division by a zero root multiplicity is involved.

For each \(p\in P\), switching the pair \(\{x,p\}\) between the currents gives

\[
Q_x(x\leftrightarrow p)
=\frac{G_{xp}g_{P\setminus p}}{f_x},
\qquad
f_x=g_{A_x}.
\tag{R2}
\]

The required connection is forced on the side containing a current with those two sources. Summing (R2) proves \(S_x=f_x\Omega_x\). This explains why equality of all two-point terms, and thus of \(S_u,S_w\), need not imply equality of \(\Omega_u,\Omega_w\): the two source normalizers remain present.

The direction of the augmentation indices is also correct. The gain \(\alpha_u\) compares \(Q_w\) with \(\widetilde Q_w=\mu_{A_w}\otimes\mu_{\{u,w\}}\), and \(\alpha_w\) compares \(Q_u\) with \(\widetilde Q_u\). For total-current observables, the exact switch identifies

\[
\mathcal L_{\widetilde Q_w}(N)
=\mathcal L_{Q_u}(N\mid u\leftrightarrow w),
\qquad
q_u=Q_u(u\leftrightarrow w)=g\,\frac{f_w}{f_u},
\tag{R3}
\]

and similarly after interchanging the roots. When the ordered colors are exchanged in deriving (R3), the count \(K\) and the connection event are unchanged because they depend only on the total current. No equality of differently ordered colored laws is needed.

On the event in (R3), \(K_u=K_w\). Therefore the author’s identity

\[
\frac{\delta_u}{q_u}
=\Omega_w-\Omega_u+\alpha_u,
\qquad
\delta_u=\operatorname{Cov}_{Q_u}(K_u-1,\mathbf1_{\{u\leftrightarrow w\}})
\tag{R4}
\]

has the correct direction and normalization. The additive constant in \(K_u-1\) does not change its covariance.

For the primary convention, I independently reopened [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 3.1](https://arxiv.org/html/1912.07973v4#S3.SS1). Equations (3.2)–(3.5) give the weights, the factor \(2^{|V|}\), and the spin/current ratio. Lemma 3.3, equation (3.6), allows arbitrary source sets \(A,B\), including overlapping sets, and total-current test functions. Those finite statements match (R1)–(R3). No infinite-volume footnote or dimension-four conclusion from that paper is used here.

## 2. Independent trace of all seven finite spin moments

Write

\[
\mathfrak a=1+2r^2,\qquad
d=1+3r^2y^2,\qquad
\ell=1+(2+r^2)y^2.
\]

In the author’s orientation, \(u\) is attached weakly to the center \(v\), while \(w\) is attached weakly to each leaf. The graph on \(w,v,a,b,c\) has parameters \(r\) on \(vp\) and \(y\) on \(wp\). Averaging a leaf spin against its uniform measure, without an insertion, gives

\[
U=1+ry\,\sigma_v\sigma_w,
\]

and averaging it with an insertion gives

\[
M=r\sigma_v+y\sigma_w.
\]

Average the remaining two hub spins under their uniform product measure. The denominator is

\[
\langle U^3\rangle_0=1+3r^2y^2=d.
\]

The numerator calculations are as follows. Each row includes the full contribution of all three leaves.

| Observable on the five-vertex graph | Hub average for its numerator | Result |
| --- | --- | --- |
| \(\sigma_v\sigma_w\) | \(\langle\sigma_v\sigma_w U^3\rangle_0\) | \(3ry+r^3y^3\) |
| \(\sigma_v\sigma_p\) | \(\langle\sigma_v MU^2\rangle_0\) | \(r[1+(2+r^2)y^2]\) |
| \(\sigma_w\sigma_p\) | \(\langle\sigma_w MU^2\rangle_0\) | \(y[1+2r^2+r^2y^2]\) |
| \(\sigma_v\sigma_a\sigma_b\sigma_c\) | \(\langle\sigma_v M^3\rangle_0\) | \(r(r^2+3y^2)\) |
| \(\sigma_w\sigma_a\sigma_b\sigma_c\) | \(\langle\sigma_w M^3\rangle_0\) | \(y(3r^2+y^2)\) |
| \(\sigma_s\sigma_{s'}\) | \(\langle M^2U\rangle_0\) | \(r^2+y^2+2r^2y^2\) |
| \(\sigma_v\sigma_w\sigma_s\sigma_{s'}\) | \(\langle\sigma_v\sigma_w M^2U\rangle_0\) | \(ry(2+r^2+y^2)\) |

Dividing each result by \(d\) verifies all seven formulas in the author’s equation (9), including the two spectator moments. For the last two rows, one may check directly that \(M^2=r^2+y^2+2ry\,\sigma_v\sigma_w\); this fixes both the cross coefficient in \(h_0\) and the coefficient in \(j_0\).

The vacuum current partition is

\[
Z_0(H_y)=\left(\prod_{e\in E(H_y)}\cosh J_e\right)d,
\tag{R5}
\]

because normalized uniform spin summation produces exactly the current vacuum partition. No extra spin multiplicity factor belongs in (R5).

The proposed matching parameter is admissible on the whole specified interval. Factor it as

\[
x(y)=
\left(\frac{\mathfrak a y}{r}\right)
\left(\frac{\mathfrak a+r^2y^2}
{\mathfrak a[1+(2+r^2)y^2]}\right).
\tag{R6}
\]

The second factor lies in \((0,1]\), since \(r^2\le\mathfrak a(2+r^2)\). Hence \(0<y<r/(2\mathfrak a)\) gives \(0<x(y)<1/2<1\). All couplings \(\operatorname{arctanh}x,\operatorname{arctanh}y,\operatorname{arctanh}r,\operatorname{arctanh}t\) are positive and finite.

After adding the pendant vertex \(u\), its spin can be traced independently. Thus \(G_{up}^0=xc_v\), \(G_{wp}^0=c_w\), and \(R=G_{uw}^0=xm\). The choice \(x=c_w/c_v\) makes the first two correlations equal exactly.

Restoring \(uw\) multiplies the spin density by \(1+t\sigma_u\sigma_w\), followed by division by \(1+tR\). This yields

\[
G_{up}=G_{wp}=\frac{(1+t)c_w}{1+tR},
\]

\[
f_u=\frac{xF_v+tF_w}{1+tR},
\qquad
f_w=\frac{F_w+txF_v}{1+tR},
\qquad
h=\frac{h_0+txj_0}{1+tR}.
\tag{R7}
\]

It also gives \(g=(t+R)/(1+tR)\). These formulas verify the author’s equations (11)–(12) without truncating in \(y\). The full current vacuum partition has the common factor

\[
Z_0(G_y)=
\left(\prod_{e\in E(G_y)}\cosh J_e\right)d(1+tR).
\tag{R8}
\]

The expressions in (R7) are rational in the displayed edge parameters. The cosh prefactor in (R8) is positive analytic near \(y=0\), and need not be rational. The author explicitly preserves this distinction.

## 3. Source discrepancy and asymptotic division

Set \(Y=y^2\). The polynomial appearing in the difference \(xF_v-F_w\) has coefficients

\[
\begin{array}{c|c}
\text{power of }Y&\text{coefficient}\\ \hline
0&-2r^2(1-r^2)\\
1&2(1-r^2)(1+r^2)\\
2&-2(1-r^2)
\end{array}
\]

and therefore factors as

\[
-2(1-r^2)(r^2-Y)(1-Y).
\]

This independently verifies the author’s exact factorization

\[
xF_v-F_w
=-\frac{2y(1-r^2)(r^2-y^2)(1-y^2)}{d\ell}.
\tag{R9}
\]

The chosen interval has \(y<r<1\), so this difference is strictly negative. Since the root-edge insertion multiplies this difference by \((1-t)/(1+tR)\), the source moment \(f_u\) is strictly smaller than \(f_w\) for every permitted positive \(y\).

All spectator moments are positive and are the same on the two sides. Consequently \(S_u=S_w=S>0\), and

\[
\Omega_u-\Omega_w
=\frac{S(f_w-f_u)}{f_uf_w}>0.
\tag{R10}
\]

The leading source coefficients must be kept before taking the limit. Expanding the exact formulas at their positive denominators gives

\[
R=3\mathfrak a y^2+O(y^4),
\qquad
G_{up}=G_{wp}=\mathfrak a(1+t)y+O(y^3),
\]

\[
h=r^2+O(y^2),
\quad
f_u=r^2(\mathfrak a+3t)y+O(y^3),
\quad
f_w=r^2(3+t\mathfrak a)y+O(y^3).
\tag{R11}
\]

Both source normalizers are positive of order \(y\). In particular, they cannot be replaced by an order-one denominator in any current estimate. Equations (R10)–(R11) imply

\[
\Omega_u\longrightarrow
\frac{3\mathfrak a(1+t)}{\mathfrak a+3t},
\qquad
\Omega_w\longrightarrow
\frac{3\mathfrak a(1+t)}{3+t\mathfrak a},
\tag{R12}
\]

\[
c(t,r)=\lim(\Omega_u-\Omega_w)
=\frac{6\mathfrak a(1-r^2)(1-t^2)}
{(\mathfrak a+3t)(3+t\mathfrak a)}>0.
\tag{R13}
\]

These are limits of finite probability laws defined for every \(y>0\). No source law is assigned to the disconnected limiting graph at \(y=0\).

## 4. The augmentation bound retains the complete two-current denominator

I checked the finite window input in [deterministic-window-augmentation-modulus.md](deterministic-window-augmentation-modulus.md), Section 2, against its use here. Its hypotheses require a finite window containing the roots and avoiding the ports. They do not require distant ports. Under \(Q_w\), write \(M_W=\sum_{p\in P}\mathbf1_{\{w\notin C_p,\ C_p\cap W\ne\varnothing\}}\), \(M_u=\sum_{p\in P}\mathbf1_{\{w\notin C_p,\ u\in C_p\}}\), and \(\widehat K_W=K_w+M_W\); the reversed-root definitions are analogous.

The exact component-record decomposition is

\[
\alpha_u=E_{Q_w}M_u+
\sum_{p\in P}
\sum_{\substack{S\ni p\\S\cap\{u,w\}=\varnothing}}
Q_w(C_p=S)
\left[1-\frac{G_{uw}(G\setminus S)}{g}\right].
\tag{R14}
\]

The fixed source current has sources \(A_w\); those sources are allowed to occur inside \(S\). The earlier component lemma does not delete them from a connection law without a weight. Instead, its inside and outside fixed-source factors are identical under the two experiments and cancel in the ratio. The condition on \(S\) excludes only the added pair \(u,w\). Thus the overlap between \(A_w\) and the added pair at \(w\) is harmless.

For components avoiding \(W\), the surviving graph contains \(G[W]\). Finite correlation monotonicity gives a loss at most

\[
b_W=1-\frac{G_{uw}(G[W])}{g}.
\]

Their total port probability is \(3-E\widehat K_W\le2\). Components meeting \(W\) while avoiding both roots have total port count \(M_W-M_u\), configuration by configuration. Their loss is at most one. Adding the first term of (R14) therefore proves

\[
0\le\alpha_u\le E_{Q_w}M_W^{w,P}+2b_W,
\qquad
0\le\alpha_w\le E_{Q_u}M_W^{u,P}+2b_W.
\tag{R15}
\]

This is the same absorption and the same factor two used by the author. It does not invoke FKG for the support of a double current or suppress any source-bearing current.

For \(W=\{u,w\}\), \(G_{uw}(G[W])=t\), and the exact difference is

\[
b_W
=\frac{(1-t^2)R}{t+R}
=O(y^2).
\tag{R16}
\]

The cut is precisely \(\{uv,wa,wb,wc\}\), with complement \(\{v,a,b,c\}\). Under either \(Q_x\), exactly one source lies in \(W\). Hence the sum \(L_{\rm cut}\) of the counts of both colors across this cut is odd.

If \(M_W^{x,P}>0\), the root component contains at least one port and uses a positive cut edge. A different port component meets \(W\) and uses another positive cut edge. The two edges are different because the two components are disjoint. Thus \(L_{\rm cut}\ge2\), and its odd parity improves this to \(L_{\rm cut}\ge3\). This reasoning counts actual integer multiplicity and includes positive even counts.

Let \(J_{\rm cut}\) be the sum of the four weak couplings. It is \(O(y)\). Summing over all strong-edge counts in both colors and then all weak-edge counts, while dropping the source restrictions, bounds the unnormalized event weight by

\[
\exp\!\left(2\sum_{\rm strong}J_e\right)
\sum_{j\ge3}\frac{(2J_{\rm cut})^j}{j!}
=O(y^3).
\tag{R17}
\]

The factor two in the series is necessary and correct: the multinomial sum ranges over the weak edge in each of the two colors. The entire exponential tail is retained.

The actual normalizer of \(Q_x\) is

\[
Z_0Z_{A_x}=Z_0^2 f_x=c_x y+O(y^3),
\qquad c_x>0.
\tag{R18}
\]

The vacuum factor has a positive finite limit by (R8), and (R11) supplies the positive linear source coefficient. Dividing (R17) by (R18) gives

\[
Q_x(L_{\rm cut}\ge3)=O(y^2),
\qquad
E M_W^{x,P}\le3Q_x(L_{\rm cut}\ge3)=O(y^2).
\tag{R19}
\]

Together with (R15)–(R16), this proves both augmentation estimates. The proof uses no sign assumption for the coefficients of the rational matching function. It needs only positive actual couplings, their \(O(y)\) size across the cut, and the explicit positive source normalizers.

The second estimate in the author’s Section 4.3 is independently consistent with this argument. In the [root-excluding switching bound](source-multiplicity-response.md), take root \(w\) and excluded vertex \(u\notin A_w\). For an unordered pair \(\{s,s'\}\subset P\), the remaining source set is \(\{w,p\}\), so the term is

\[
2\frac{G_{us}G_{us'}G_{wp}}{f_w}=O(y^2).
\tag{R20}
\]

The factor two, the unordered-pair convention, and the denominator \(f_w\) are all retained. There are three such pairs. The reversed estimate has the same valid source exclusion.

### 4.1 Both augmentation gains are strictly of order \(y^2\)

The root suggested checking strict positivity along the sequence used against a prospective modulus. The following two complete integer-current configurations give that verification directly. Set the vacuum current identically zero and all unlisted counts in the source current to zero.

| Base law and record | Nonzero source-current counts | Source set | Port count outside the root component |
| --- | --- | --- | --- |
| \(Q_u\), for \(M_w\) | \(uv=va=wb=wc=1\) | \(\{u,a,b,c\}\) | \(M_w=2\) |
| \(Q_w\), for \(M_u\) | \(wa=1,\ uv=2,\ vb=vc=1\) | \(\{w,a,b,c\}\) | \(M_u=2\) |

In the first row, the two relevant components are \(\{u,v,a\}\) and \(\{w,b,c\}\). In the second, they are \(\{w,a\}\) and \(\{u,v,b,c\}\). The count two on \(uv\) in the second row makes \(u\) and \(v\) even without removing that positive edge from the support.

Write \(J_x=\operatorname{arctanh}x(y)\), \(J_y=\operatorname{arctanh}y\), and \(J_r=\operatorname{arctanh}r\). The first configuration has weight \(J_xJ_rJ_y^2\), and the second has weight \(J_yJ_x^2J_r^2/2\). Each is strictly positive of order \(y^3\). Since \(\alpha_w\ge E_{Q_u}M_w\) and \(\alpha_u\ge E_{Q_w}M_u\), (R18) gives

\[
\alpha_w\ge
\frac{2J_xJ_rJ_y^2}{Z_0Z_{A_u}}
\ge c_w' y^2,
\qquad
\alpha_u\ge
\frac{J_yJ_x^2J_r^2}{Z_0Z_{A_w}}
\ge c_u' y^2
\tag{R21}
\]

for sufficiently small positive \(y\). Combining with the upper estimates proves \(\alpha_u,\alpha_w=\Theta(y^2)>0\). The constants depend on the fixed core parameters. The exact replacements reviewed below preserve this conclusion.

## 5. An independent calculation from the complete current law

The author obtains the limiting covariance from spin identities and the augmentation estimate. A direct current calculation confirms its magnitude and sign without that inference.

Put

\[
\varepsilon=\frac{\mathfrak a y}{r},
\qquad
b=\frac{r}{\mathfrak a}.
\]

Then

\[
J_{uv}=\varepsilon+O(\varepsilon^3),
\qquad
J_{wp}=b\varepsilon+O(\varepsilon^3).
\tag{R22}
\]

The total weak-cut count is odd, and (R19) proves that \(L_{\rm cut}=1\) has probability \(1-O(\varepsilon^2)\). A vacuum current has even cut parity by itself. Consequently the unique weak unit on this event is in the sourced color. All other weak counts in both colors are zero. This is an exactly specified event in the full law, not a replacement of that law by a truncated series.

There are two types of attachment. The single weak unit may lie on the center edge \(uv\), or on one of the three leaf edges \(wp\). After fixing which occurs, the remaining strong graph consists of the root edge and the three-leaf star. All strong-edge integer counts are still summed completely.

For the isolated root edge, the two terminal sectors have partition weights \(Z_{\rm root}\) and \(tZ_{\rm root}\), where \(J_t=\operatorname{arctanh}t\) and \(Z_{\rm root}=\cosh J_t\). For the star, the vacuum partition is \(Z_{\rm star}=(\cosh J_r)^3\), its sources \(vabc\) have weight \(r^3Z_{\rm star}\), and its sources \(P\setminus p\) have weight \(r^2Z_{\rm star}\). Dividing all the unnormalized double-current weights by the common positive factor \((Z_{\rm root}Z_{\rm star})^2\) gives:

| Law | Attachment of the single weak unit | Source sector in the root pair | Source sector in the star | Total relative weight |
| --- | --- | --- | --- | --- |
| \(Q_u\) | \(uv\) | vacuum | \(vabc\) | \(J_{uv}r^3\) |
| \(Q_u\) | one of \(wp\) | \(uw\) | \(P\setminus p\) | \(3tJ_{wp}r^2\) |
| \(Q_w\) | \(uv\) | \(uw\) | \(vabc\) | \(tJ_{uv}r^3\) |
| \(Q_w\) | one of \(wp\) | vacuum | \(P\setminus p\) | \(3J_{wp}r^2\) |

The factor three in the leaf rows counts the three choices of port. This table includes the correct source weight \(t\) for each row in which the source current joins the roots. It gives the following limiting mixture probabilities:

\[
\begin{array}{c|cc}
&\text{center}&\text{leaf}\\ \hline
Q_u&
\displaystyle\frac{\mathfrak a}{\mathfrak a+3t}&
\displaystyle\frac{3t}{\mathfrak a+3t}\\[4pt]
Q_w&
\displaystyle\frac{t\mathfrak a}{3+t\mathfrak a}&
\displaystyle\frac{3}{3+t\mathfrak a}
\end{array}
\tag{R23}
\]

Their error is \(O(\varepsilon^2)\): the ratio of the two weak couplings has that error by (R22), and the omitted full-law event has that probability by (R19).

To calculate connectivity conditional on a channel, use the complete parity-conditioned edge laws on these two trees. If an edge is odd in either color, it is surely open in the union. If it is even in both colors, its union is open with probability

\[
1-\frac{1}{\cosh^2J_e}=\tanh^2J_e.
\tag{R24}
\]

Within fixed parity sectors the edge counts on each tree are independent. This is an exact tree factorization, and no association property for a general double current is invoked.

In a center channel, all three star spokes are odd in the source current. Hence \(K=3\). In a leaf channel, the two spokes to the other ports are odd, while the spoke to the attachment leaf is even in both colors. Thus

\[
K=1+2B_r,\qquad B_r\sim\operatorname{Bernoulli}(r^2),
\qquad E K=\mathfrak a.
\tag{R25}
\]

Let \(I=\mathbf1_{\{u\leftrightarrow w\}}\). Under \(Q_u\), its mean is \(t^2\) in the center channel and one in the leaf channel. Under \(Q_w\), these means are one and \(t^2\). In the only channel in which both \(K\) and \(I\) vary, their randomness uses different strong edges and is independent. In the other channels one of them is constant. Therefore their conditional covariance in each channel is zero.

Combining (R23)–(R25) gives again (R12), together with

\[
q_u\longrightarrow
t\frac{3+t\mathfrak a}{\mathfrak a+3t},
\qquad
q_w\longrightarrow
t\frac{\mathfrak a+3t}{3+t\mathfrak a}.
\tag{R26}
\]

Both limits lie strictly between zero and one. Their distances from one have numerators \(\mathfrak a(1-t^2)\) and \(3(1-t^2)\), respectively.

Only covariance between the two channel means remains. The elementary two-component mixture formula now gives

\[
\delta_u\longrightarrow
-\frac{6\mathfrak a t(1-r^2)(1-t^2)}
{(\mathfrak a+3t)^2},
\qquad
\delta_w\longrightarrow
\frac{6\mathfrak a t(1-r^2)(1-t^2)}
{(3+t\mathfrak a)^2}.
\tag{R27}
\]

Division by (R26) yields precisely

\[
\frac{\delta_u}{q_u}\longrightarrow-c(t,r),
\qquad
\frac{\delta_w}{q_w}\longrightarrow c(t,r).
\tag{R28}
\]

All observables used here are bounded, so the probability error \(O(\varepsilon^2)\) controls their full-law expectation errors. There is no limiting exchange involving an unbounded current count.

For \(t=r=1/2\), \(\mathfrak a=3/2\). The two channel weights in \(Q_u\) are \(1/2,1/2\), and those in \(Q_w\) are \(1/5,4/5\). Their two conditional multiplicity means are \(3,3/2\). This gives

\[
\Omega_u\to\frac94,\quad
\Omega_w\to\frac95,\quad
q_u\to\frac58,\quad
q_w\to\frac25,\quad
\delta_u\to-\frac9{32},\quad
\delta_w\to\frac9{50}.
\tag{R29}
\]

The normalized limits are \(-9/20\) and \(9/20\), as claimed by the author. These rational values were obtained by the displayed channel calculation, not by running an enumerator or a scalar checker.

## 6. Fixing \(g\) and the actual root-edge coupling

The spin matching was proved for every root-edge parameter \(t\), while \(R=xm\) is computed after that edge is deleted. This separation is exactly what permits the fixed-parameter extension.

Fix \(0<t_0<g_*<1\) and take

\[
t_{\rm eff}(y)=\frac{g_*-R(y)}{1-g_*R(y)}.
\tag{R30}
\]

Since \(R=O(y^2)>0\),

\[
t_{\rm eff}
=g_*-\frac{(1-g_*^2)R}{1-g_*R}
=g_*+O(y^2).
\]

For sufficiently small \(y>0\), it lies in \((t_0,1)\), and substitution in \((t+R)/(1+tR)\) gives \(g_*\) exactly. No approximate pinning of \(g\) is used.

The desired effective edge can be implemented by the actual edge of parameter \(t_0\), in parallel with a three-edge path of effective parameter

\[
\tau=\frac{t_{\rm eff}-t_0}{1-t_0t_{\rm eff}}\in(0,1).
\tag{R31}
\]

Giving each of the three path edges parameter \(\tau^{1/3}\) realizes that value. The auxiliary parameters converge to positive values less than one, so their couplings remain bounded and finite. The expanded graph is simple and has eight vertices.

The required two-terminal replacement preserves more than the retained spin partition ratios. Condition the exterior counts of each current outside a network attached only at \(u,w\). With no internal sources, the network’s terminal boundary is either empty or \(\{u,w\}\) for each color. Its two sector weights are \(Z_0(B)\) and \(Z_{uw}(B)=t_BZ_0(B)\). The effective edge has the same ratio, with a sector-independent multiplicative factor \(Z_0(B)/\cosh J_{\rm eff}\). Those factors cancel separately in each normalized source law.

Conditional on the two terminal sectors, a sourced color forces a path between the terminals. If both sectors are vacuum, switching on the network itself gives

\[
Q_B^{0,0}(u\leftrightarrow w)
=\frac{Z_{uw}(B)^2}{Z_0(B)^2}=t_B^2.
\tag{R32}
\]

This agrees with (R24) for the effective edge. A network with only two external attachments can change the connectivity partition of retained vertices only by joining those two attachments. Hence this conditional binary kernel, together with the sector weights, preserves that entire retained connectivity partition. It is not asserted to preserve the full internal count law.

This argument covers all four source experiments, including the two augmented laws with overlapping source sets. The network interior has no sources in any of them, and overlaps at a terminal are handled separately by the two color sectors. Thus \(\Omega,\alpha,q,\delta\), as well as the spin moments, agree with their effective-edge values.

Alternatively, the upper augmentation estimate can be verified in the expanded graph with \(W=\{u,w,z_1,z_2\}\). Its inside correlation is \(t_{\rm eff}\), so \(b_W=1-t_{\rm eff}/g_*=O(y^2)\). Its weak cut still consists of exactly the four original weak edges. The parity and complete-tail proof in Section 4 applies unchanged because the source normalizer remains positive of order \(y\) and all strong couplings stay bounded.

Consequently the limiting difference is \(c(g_*,r)>0\), with \(g\equiv g_*\), actual root-edge parameter \(t_0\), and three ports fixed. The strict lower bounds in (R21) transfer through the same exact replacement. The obstruction therefore cannot be avoided by allowing the constants of a putative modulus to depend on \(g,t_0,k\). A fixed choice of \(r\) already supplies a counterexample sequence for every permitted pair \(t_0,g_*\).

## 7. Remote ports and the precise normalization that is preserved

The pendant extension is valid for arbitrary positive finite path couplings. For a path with one endpoint source and no internal source, the parity of every edge is odd in the color containing that source. In the other color every edge is even. These parity constraints are forced on the path; their complete weights factor as products of sinh and cosh.

After the path counts are summed, the core current in the sourced color has exactly the source at the path’s foot, and the other core current has its old sources. The path factors multiply the unnormalized partitions, and cancel after normalization. Thus the normalized core law is unchanged in each of the four experiments. The author’s frozen text states this correctly and does not claim that raw \(Z_A\) or raw current weights remain unchanged.

Every such path is present in the total support because one color is odd throughout. Its endpoint therefore belongs to the same retained component as its foot. Since each path has only one core attachment, it creates no new connection between different core components. All root and port component counts, and all root-connection events, are preserved exactly.

The corresponding spin trace multiplies each occurrence of the new endpoint by

\[
\rho_p=\prod_{e\text{ on its path}}\tanh J_e.
\]

The formulas

\[
G'_{xp}=\rho_pG_{xp},
\qquad
f'_x=\left(\prod_{p\in P}\rho_p\right)f_x,
\qquad
S'_x=\left(\prod_{p\in P}\rho_p\right)S_x
\tag{R33}
\]

verify the same preservation of the normalized quantities. Different path lengths do not need to be equal. Each individual root-to-port equality remains exact.

Letting all path lengths tend to infinity makes both root-to-port and distinct-port graph distances tend to infinity. The error constants do not grow with path length because the argument uses exact cancellation to reduce to the fixed core. Applying the crude strong-edge exponential estimate to the entire growing graph instead would give a needless and potentially unbounded constant; the author does not do this.

This extension concerns graph distance on the constructed graphs. It does not produce an induced homogeneous cubic graph, an exhaustion of \(\mathbb Z^3\), or the prescribed infinite critical free state.

## 8. The higher odd response and the missing information

On the isolated three-leaf star, set

\[
\phi=\sigma_v-\frac{r}{\mathfrak a}
(\sigma_a+\sigma_b+\sigma_c).
\]

Conditioning on \(\sigma_v\) makes the three leaves independent, with conditional mean \(r\sigma_v\). The elementary moments are

\[
E(\sigma_v\sigma_p)=r,\qquad
E(\sigma_p\sigma_{p'})=r^2,\qquad
E(\sigma_v\sigma_a\sigma_b\sigma_c)=r^3.
\]

They give

\[
E(\phi\sigma_p)=0,\qquad
E(\phi\sigma_a\sigma_b\sigma_c)
=-\frac{2r^3(1-r^2)}{\mathfrak a},
\qquad
E\phi^2=\frac{1-r^2}{\mathfrak a}>0.
\tag{R34}
\]

For example, the last equality is

\[
1-\frac{6r^2}{\mathfrak a}
+\frac{r^2}{\mathfrak a^2}(3+6r^2)
=1-\frac{3r^2}{\mathfrak a}.
\]

The first-order cross interaction is

\[
\varepsilon\left[
\sigma_u\sigma_v+
\frac{r}{\mathfrak a}\sigma_w
(\sigma_a+\sigma_b+\sigma_c)
\right].
\]

At zero, the root pair and the star are independent. Each block is spin-flip symmetric, and the derivative of the normalizing denominator for this cross interaction is zero. For an odd star observable \(O\), differentiation therefore gives

\[
\left.\frac{d}{d\varepsilon}
\left(\langle\sigma_uO\rangle-\langle\sigma_wO\rangle\right)
\right|_{\varepsilon=0}
=(1-t)E(\phi O).
\tag{R35}
\]

This independently verifies the author’s equation (43), including its sign and factor \(1-t\). The exact matching function removes the higher-order single-port discrepancy as well; it does not remove the nonzero three-port coefficient in (R34).

The two channels have positive couplings throughout. The signed observable \(\phi\) arises only when comparing their responses; no negative coupling is hidden in the construction. The current mixture in Section 5 gives a second description of the same missing information: conditioning on three ports changes the channel weights by a nonvanishing amount even when the individual two-point probes agree.

## 9. Quantifiers, conclusion, and review boundary

The accepted finite statement has the following precise content. For every fixed \(r\in(0,1)\) and \(0<t_0<g_*<1\), there is a positive-parameter family on a fixed simple core, optionally with arbitrarily long pendant port paths, such that

\[
G_{uw}=g_*,
\qquad
\tanh J_{uw}=t_0,
\qquad
G_{up}=G_{wp}>0\quad(p\in P),
\qquad
S_u=S_w,
\]

\[
\alpha_u,\alpha_w=\Theta(y^2)>0,
\qquad
\Omega_u-\Omega_w\longrightarrow c(g_*,r)>0,
\qquad
\frac{\delta_u}{q_u}\longrightarrow-c(g_*,r).
\tag{R36}
\]

The \(\Theta(y^2)\) lower bound is the optional strengthening established in Section 4.1 of this review; the author’s stated upper bound is sufficient for its theorem.

Thus no modulus tending to zero with \((\alpha_u,\alpha_w,e_{\rm pair})\), with constants depending only on those fixed root parameters and the fixed port number, can control the negative normalized covariance or the absolute multiplicity difference on all finite ferromagnets. Giving the proposed modulus the full vector of three pair ratios, or the ratio \(S_w/S_u\), does not help: these inputs are all exact equalities here. The conditioning probabilities stay bounded away from zero, so the obstruction is not caused by division by a vanishing \(q_u\).

The finite construction has weak local couplings tending to zero and separately adjustable attachment channels. It does not reproduce the fixed-coupling bulk environment of the original problem. Consequently it does not rule out a result using stronger spatial mixing of the source-conditioned laws, exterior events, or higher odd observables. In particular, the review makes no claim that an additional actual-lattice mixing theorem can be replaced by the scalar data refuted here.

The author’s final distinctions are appropriate: complete finite formulas versus a singular source law at zero, normalized core laws versus raw partitions, fixed two-terminal connectivity versus full internal counts, graph-distance separation versus the actual cubic bulk, and covariance cancellation versus a bound on either sign. The earlier frozen source, transport, window, and cycle files were not modified. The author file requires no change.
