# Read-only review of the late finite augmentation obstructions

Research date: 2026-10-06. Reviewer: the independent Ising 3.3.2 law branch. This is the requested last, bounded checkpoint at repository commit **24a0185f8b342206a27ef52c0f932224f965604f**. The four specified 3.3.3 files were read completely and checked analytically. No checker, graph enumeration, symbolic algebra program, current cutoff, or numerical experiment was executed. No canonical file or peer unit was changed, and no later commit was followed.

**Verdict.** Both finite counterexample theorems and both accompanying reviews are mathematically correct in their stated ranges. In particular, the second family matches all three *root-to-designated-port* two-point ratios exactly, while retaining unequal four-source normalizers. It does not match the roots' correlations with every exterior vertex, does not keep the absolute port correlations fixed along the family, and does not identify the complete two-point matrix of different models. The constructions do not invalidate TA35 or VC13 of this unit. The reasons are checked below from the complete TA and VC proofs, including the separate native profile argument needed by TA35.

The four frozen inputs, exact retrievals, local byte identifiers, and comparison-file reading depths are recorded in the companion manifest, batch12-law-late-obstruction-inputs.json. This review does not assess the separate new odd-source mixing or folded-current files appearing in the same commit; a commit message is not a substitute for reading those proofs.

## 1. Exact inputs and reading depth

The source directory is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/ at the pinned commit above.

| Input | Complete content read | Bytes | Git blob |
| --- | --- | ---: | --- |
| augmentation-only-modulus-obstruction.md | Sections 1–8, equations (1)–(32), all scope paragraphs | 20545 | 563ca6fea6a3210c27046f6663061fc871c09d9d |
| review-augmentation-only-modulus-obstruction.md | Sections 1–9, R1–R13, entire conclusion | 21568 | 3e4da68f8e8b5bf558e3e88a7606cb53037772a6 |
| two-point-and-augmentation-obstruction.md | Sections 1–9, equations (1)–(43), all scope paragraphs | 26105 | da5ff901cd8113f3b72fd2f47a194feedb1fe96d |
| review-two-point-and-augmentation-obstruction.md | Sections 1–9, R1–R36, including the strict-gain and direct-current proofs | 31716 | 79f79d02a80bda46f9834d3e11512036f0f4f580 |

Each file was fetched once by the requested blob and again by its complete path at the pinned commit. The two UTF-8 texts agree exactly. The retained local copies reproduce the Git blob identity by SHA1 of the exact Git header and file bytes. Both author-file byte/SHA256 identifiers quoted by the peer reviews agree with these objects.

For the local impact check I read the entire frozen full-taylor-vacuum-response.md (TA1–TA44, all eight sections) and entire vacuum-count-response.md (VC1–VC13, including the limit and relative-remainder sections). Their local canonical copies have identical bytes to the frozen scratch originals. I additionally read Sections 1–5 of review-positive-tilt-profile-batch11.md through TR14, including the full translation-interpolation proof of TR11, and Sections 1–4 of positive-tilt-source-multiplicity.md through PT16, including its two-selected-label proof. These last two are targeted proof reads, not a new full-file review of their remaining sections.

The primary finite convention was reopened in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 3.1](https://arxiv.org/html/1912.07973v4#S3.SS1): definitions (3.1)–(3.5) and Lemma 3.3, (3.6), including arbitrary overlapping source sets and total-current test functions. That section states the switching identity. The finite uses below can also be verified by the labelled-edge argument in Section 2. No infinite-volume footnote or dimension-four theorem is an input to these counterexamples.

## 2. Source orientation and the complete finite switch

Use dimensionless couplings \(J_e>0\), complete integer weights
\[
w(n)=\prod_e J_e^{n_e}/n_e!,\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=Z_A/Z_0,\qquad \mu_A=w/Z_A.
\]
The usual unnormalized spin partition is \(2^{|V|}Z_0\); it is not the denominator \(Z_0\) in these current laws. Every source ratio in the four notes has the current normalization correct.

For a fixed total integer current \(N\), temporarily distinguish its \(N(e)\) copies of each edge. Choosing the first color's copies gives the binomial multiplicity
\(\prod_e\binom{N(e)}{n_1(e)}\), and
\(w(n_1)w(N-n_1)=w(N)\prod_e\binom{N(e)}{n_1(e)}\).
Subsets with any realizable boundary form a translate of the even-subgraph vector space over \(\mathbb F_2\), hence have the same number. A boundary is realizable exactly when every connected component of the total support contains an even number of its prescribed boundary vertices. Recoloring along a path gives the equivalent pair-switch proof. Multiplying by any nonnegative total-current function and summing proves the finite switching identity; signed bounded functions follow by subtraction. This derivation retains all integer counts, all overlaps, and the two current normalizers.

Let \(P=\{a,b,c\}\), \(A_x=\{x\}\cup P\), \(f_x=g_{A_x}\), and
\(Q_x=\mu_0\otimes\mu_{A_x}\). Write \(K_x=|P\cap C_x|\).
Each component contains an even number of total sources. The root component therefore has either one or three ports, so
\[
K_x-1=2\,\mathbf1_{\{\text{all four sources in }A_x\text{ are connected}\}}.
\tag{L1}
\]
For \(g=G_{uw}\), pair switching gives
\[
q_u=Q_u(u\leftrightarrow w)=g f_w/f_u,\qquad
q_w=g f_u/f_w,\qquad q_uq_w=g^2.
\tag{L2}
\]
More precisely, the total-current law of \(Q_u\), conditioned on \(u\leftrightarrow w\), is the total law of
\(\mu_{A_w}\otimes\mu_{\{u,w\}}\). This uses only total observables; it is not equality of differently ordered coloured-current laws.

Consequently, with the peer's cross-root convention
\[
\alpha_u=E_{\mu_{A_w}\otimes\mu_{\{u,w\}}}K_w-E_{Q_w}K_w,
\]
and with \(\alpha_w\) reversed, the exact identities are
\[
\frac{\delta_u}{q_u}=\Omega_w-\Omega_u+\alpha_u,\qquad
\frac{\delta_w}{q_w}=\Omega_u-\Omega_w+\alpha_w,
\quad \Omega_x=E_{Q_x}K_x.
\tag{L3}
\]
The same-root \(K_x-1\) in \(\delta_x\) differs from \(K_x\) only by a constant.

The finite component-record proof of TA3–TA5 applies here directly. For a port component \(S\) avoiding \(u,w\), adding the pair in the formerly vacuum color multiplies its probability by
\(G_{uw}(G\setminus S)/g\). The other current's inside and outside factors are identical and cancel, even when it has sources inside \(S\). The ratio lies in \([0,1]\) by finite GKS. The pair current makes the two roots connected. Taking complements gives
\[
\alpha_u=E_{Q_w}M_u+
\sum_{p\in P}\sum_{\substack{S\ni p\\ S\cap\{u,w\}=\varnothing}}
Q_w(C_p=S)\left[1-\frac{G_{uw}(G\setminus S)}g\right]\ge0.
\tag{L4}
\]
Thus the nonnegative gains and the sum identity in L3 are fully compatible with either individual covariance being negative. No double-current FKG or unproved association is needed.

## 3. First family: five-cycle parity and all four normalizers

Take the cycle \(u-w-a-b-c-u\) with tanh parameters \(x,y,z,r,s\) respectively. Write \(T=xyrzs\) and \(C=\prod_e\cosh J_e\). The two allowed parity joins for each source set give
\[
Z_0=C(1+T),\quad Z_{A_u}=C(xyr+zs),\quad
Z_{A_w}=C(yr+xzs),\quad Z_{uw}=C(x+yrzs).
\tag{L5}
\]
Checking the boundary of each displayed join establishes these formulas before any limiting operation.

Conditional on the two parity patterns, an edge odd in at least one color is present surely. An edge even in both colors is present with probability
\[
1-(\cosh J_e)^{-2}=\tanh^2 J_e,
\tag{L6}
\]
independently across edges. This sums all positive even counts and is not a parity-support replacement.

For \(Q_u\), put \(\lambda=xyr,\ \nu=zs\).
The unnormalized all-source connection numerator, divided by \(C^2\), is
\[
\lambda(z^2+s^2-z^2s^2)
+\nu[r^2+(1-r^2)x^2y^2]+T(\lambda+\nu).
\]
The final term is the full-vacuum parity sector. As \(T=\lambda\nu\), its terms cancel the two negative cross terms, leaving
\[
xyr(z^2+s^2)+zs(r^2+x^2y^2).
\]
The source denominator is \((1+T)(xyr+zs)\), exactly as in the author. The event that all four sources connect while \(w\) remains separate occurs only in the empty-vacuum, \(\{ab,cu\}\)-source sector; its probability numerator is
\(zs\,r^2(1-x^2)(1-y^2)\).
This verifies both \(p_u\) and \(j_u\) in author (9).

The root reversal has parameter map
\((x,y,z,r,s)\mapsto(x,s,r,z,y)\).
It gives exactly the two reverse-source formulas, including their different denominator and the missing-connection numerator
\(yr\,z^2(1-x^2)(1-s^2)\).
With \(U=j_u/q_u,\ V=j_w/q_w\), L1–L3 then give
\[
\alpha_u=2(U-p_w),\quad \alpha_w=2(V-p_u),\quad
\delta_u/q_u=2(U-p_u),\quad\delta_w/q_w=2(V-p_w).
\tag{L7}
\]
The opposite-root unconditioned probability in each augmentation gain is essential and correct in both files.

In the balanced family \(x=r=t,\ y=h,\ z=s=\sqrt h\), the source moments are
\[
f_u=\frac{(1+t^2)h}{1+t^2h^2},\qquad
f_w=\frac{2th}{1+t^2h^2}.
\]
They both vanish linearly, while their ratio remains nondegenerate. Substitution in the just-checked complete formulas gives author (12)–(13). Subtracting the probabilities in L7 gives the exact gain numerators
\[
\begin{aligned}
\alpha_u&=
\frac{(1-t^2)h(1-h^2)[1+(1-t^2)h]}
{(1+h^2)(1+t^2h^2)},\\
\alpha_w&=
\frac{2(1-t^2)h^2[(2-t^2)-2t^2h+t^2h^2]}
{(1+t^2)(1+h^2)(1+t^2h^2)}.
\end{aligned}
\tag{L8}
\]
The second bracket is \(2(1-t^2)+t^2(1-h)^2>0\). This independently confirms both positive orders and the absence of a sign error in the reverse experiment.

Taking the finite rational limits gives
\[
\alpha_u,\alpha_w\longrightarrow0,\quad
\delta_u/q_u\longrightarrow-\frac{t^2(1-t^2)}{1+t^2},\quad
q_u\longrightarrow\frac{2t^2}{1+t^2},\quad
q_w\longrightarrow\frac{1+t^2}{2}.
\tag{L9}
\]
At \(t=1/2\), these give the author's \(-3/20\) normalized and \(-3/50\) raw covariance. The limiting source laws are never defined at \(h=0\); only probabilities at \(h>0\) are taken to a limit. Neither covariance defect arises from a vanishing \(q_x\).

## 4. Two-terminal replacement, fixed parameters, and the first family's scope

A finite network \(B\) may be replaced by an edge only under the stated hypotheses: it meets the remainder at exactly two retained terminals, has no other retained mark, and has no internal source in either color. Conditional on outside counts, one color's inside boundary is either empty or the terminal pair. Its two complete weights are \(Z_0(B)\) and \(t_BZ_0(B)\), \(t_B=G_B(u,w)\). The effective edge has the same ratio and a sector-independent multiplicative factor. These factors cancel from every normalized retained source law and spin ratio.

For two colors, a sourced terminal sector forces connection. If both sectors are vacuum, switching gives terminal connection probability \(t_B^2\), which equals the effective edge's even-even connection probability L6. Since there is no third attachment or retained internal mark, this binary connection kernel determines the network's effect on the entire retained connectivity partition. It preserves all four experiments used by L3. It does not preserve internal integer counts or arbitrary internal observations.

For any fixed
\[
0<t_0<g_*<1,
\tag{L10}
\]
the first construction sets \(r=g_*\), complementary path parameter \(R=g_*h^2\), and
\[
x(h)=\frac{g_*-R}{1-g_*R}.
\]
For small \(h>0\), \(t_0<x(h)<g_*<1\), and the full root correlation is exactly
\((x+R)/(1+xR)=g_*\).
An actual edge with parameter \(t_0\), in parallel with a new three-edge path of parameter product
\[
\tau(h)=\frac{x(h)-t_0}{1-t_0x(h)}\in(0,1),
\]
has effective parameter \(x(h)\). The unreduced graph is simple and all couplings are positive finite.

The regularized cycle probabilities have denominators bounded away from zero after the common source factor \(h\) is cancelled. For general \(x,r\) their limits are
\[
p_u,V\to\frac{r^2}{1+xr},\qquad p_w,U\to\frac{xr^2}{x+r}.
\]
Thus the fixed-\(g\) limit is exactly L9 with \(t=g_*\). The parameter range L10 is material: the construction does not claim the boundary case \(g_*=t_0\), or zero or infinite coupling.

The self-review's positivity conclusion is also consistent with this varying effective edge. For example, direct subtraction of its regularized expressions gives, for arbitrary \(x,r,h\in(0,1)\),
\[
\alpha_w=
\frac{2(1-x^2)h^2\left[(x+r)(1-r^2)+xr^2(1-h)^2\right]}
{(1+xr)(x+rh^2)(1+xrh^2)}>0.
\tag{L11}
\]
Together with the leading positive \(\alpha_u\) term near \(x=r=g_*\), the modulus is approached through positive gain parameters. This observation verifies the peer review; the author only needs vanishing nonnegative gains.

The separate homogeneous construction is also valid. The induced perimeter of \([0,L+1]\times[0,L]\) has arc lengths \(1,2L,L,1,L\) in the stated marked order. Series reduction gives \(x=r=t,\ y=t^{2L},\ z=s=t^L\). The three perpendicular pendant columns have directions and lengths \(+z,L;\ -z,2L;\ +z,3L\). The adjacent \(b,c\) columns have no common nonzero height, hence no extra rungs; the other column is at least \(L\) away. There are no omitted induced edges. All endpoint separations are at least \(L\).

Each pendant endpoint source forces the source color to be odd along the entire path. Its endpoint is surely attached to its foot; the complete sinh/cosh factors cancel from the normalized core laws. This preserves the root and port connection observables while changing their graph distances.

This homogeneous realization works for any fixed positive finite \(J\), including the actual cubic critical coupling, but has only \(G_{uw}\to\tanh J\), not \(G_{uw}\) fixed at every \(L\). The exact-\(g\) realization uses nonuniform auxiliary couplings. Neither file conflates these two results.

The first family's failure of the native pair-ratio input is explicit:
\[
\frac{G_{wa}}{G_{ua}}=\frac{1+t^2}{2t}>1,\qquad
\frac{G_{wb}}{G_{ub}}\to t,\qquad
\frac{G_{wc}}{G_{uc}}\to t.
\tag{L12}
\]
Pendant factors cancel from these ratios. The thin induced domains do not exhaust the full lattice, and adding all missing lattice edges changes the source-conditioned law. No covariance monotonicity under that addition has been supplied or used.

## 5. Second family: exact pair matching and exact four-source mismatch

For \(r,t\in(0,1)\), put
\[
a=1+2r^2,\quad d=1+3r^2y^2,\quad
\ell=1+(2+r^2)y^2,\quad
x(y)=\frac{y(a+r^2y^2)}{r\ell}.
\tag{L13}
\]
The interval \(0<y<r/(2a)\) ensures \(0<x<1/2\); the second factor in
\(x=(ay/r)(a+r^2y^2)/(a\ell)\) lies in \((0,1]\).

The six vertices are \(u,w,v,a,b,c\); in formulas here the scalar \(a=1+2r^2\) is distinguished from the port named \(a\) by context. The exact edge parameters are \(uw:t,\ uv:x,\ vp:r,\ wp:y\) for \(p\in P\). This is the simple \(K_{2,4}\) core described in the author.

On the five-vertex graph with hubs \(v,w\) and three ports, tracing one unmarked port gives
\(U=1+ry\,\sigma_v\sigma_w\), and tracing a marked port gives
\(M=r\sigma_v+y\sigma_w\).
Uniform averaging of the hubs has denominator \(d=\langle U^3\rangle_0\). The complete numerators are
\[
\begin{array}{c|c}
\text{moment}&\text{numerator}\\ \hline
G_{wv}=m&(3ry+r^3y^3)\\
G_{vp}=c_v&r\ell\\
G_{wp}=c_w&y(a+r^2y^2)\\
g_{vabc}=F_v&r(r^2+3y^2)\\
g_{wabc}=F_w&y(3r^2+y^2)\\
G_{pp'}=h_0&r^2+y^2+2r^2y^2\\
g_{vwpp'}=j_0&ry(2+r^2+y^2)
\end{array}
\tag{L14}
\]
where every row is divided by \(d\). Expansion of \(MU^2\), \(M^3\), and \(M^2U\) verifies all seven rows. In particular the spectator moments, which enter the source ratio, are not omitted.

After attaching pendant \(u\) and before restoring \(uw\), one has
\(G_{up}=xc_v,\ G_{wp}=c_w,\ R=G_{uw}=xm\).
The choice L13 is exactly \(x=c_w/c_v\).
Insertion of the root edge multiplies the spin density by \(1+t\sigma_u\sigma_w\), with normalization \(1+tR\). Therefore
\[
G_{up}=G_{wp}=\frac{(1+t)c_w}{1+tR}
\quad\text{for every }p\in P,
\tag{L15}
\]
\[
g=\frac{t+R}{1+tR},\quad
f_u=\frac{xF_v+tF_w}{1+tR},\quad
f_w=\frac{F_w+txF_v}{1+tR},\quad
h_p=\frac{h_0+txj_0}{1+tR}.
\tag{L16}
\]
These identities hold for every admissible \(y\) and every \(t\), not just to first order.

The complete vacuum current partition is
\(\prod_e\cosh J_e\,d(1+tR)\);
each source partition is that value multiplied by its moment in L16. All denominators are positive.

The polynomial numerator of the source difference factors exactly as
\[
xF_v-F_w
=-\frac{2y(1-r^2)(r^2-y^2)(1-y^2)}{d\ell}<0.
\tag{L17}
\]
For example its coefficients as a polynomial in \(y^2\), after removing \(y/(d\ell)\), are
\(-2r^2(1-r^2)\), \(2(1-r^2)(1+r^2)\), and \(-2(1-r^2)\).
Thus \(f_u<f_w\), despite L15.

For three distinct ports the switch L2 at each selected port gives
\[
S_x:=\sum_{p\in P}G_{xp}g_{P\setminus p}=f_x\Omega_x.
\tag{L18}
\]
All terms match, so \(S_u=S_w=S>0\), while
\(\Omega_u-\Omega_w=S(f_w-f_u)/(f_uf_w)>0\).
The exact expansions retain
\[
\begin{aligned}
R&=3ay^2+O(y^4),&
G_{up}=G_{wp}&=a(1+t)y+O(y^3),\\
h_p&=r^2+O(y^2),&
f_u&=r^2(a+3t)y+O(y^3),\\
&& f_w&=r^2(3+ta)y+O(y^3).
\end{aligned}
\tag{L19}
\]
Both source denominators vanish to first order; replacing either with an order-one quantity would give a false current estimate. Dividing only after retaining these coefficients gives
\[
\frac{f_w}{f_u}\to\frac{3+ta}{a+3t}>1,\qquad
\Omega_u-\Omega_w\to
c(t,r):=\frac{6a(1-r^2)(1-t^2)}{(a+3t)(3+ta)}>0.
\tag{L20}
\]
This verifies the claimed finite source-normalization obstruction.

## 6. Both gains are \(O(y^2)\), and the review's strict lower bounds hold

The finite component decomposition L4 gives the window bound
\[
0\le\alpha_u\le E_{Q_w}M_W^{w,P}+2b_W,
\quad
b_W=1-\frac{G_{uw}(G[W])}{g},
\tag{L21}
\]
and its reverse. A component avoiding \(W\) has loss at most \(b_W\).
The expected number of ports in such components is
\(3-E\widehat K_W\le2\), because \(K_w\ge1\).
Components meeting \(W\) but not either root are counted by
\(M_W-M_u\); this absorbs the first \(M_u\) term in L4 exactly once.
This proves the factor two and confirms that no remote-port assumption belongs to the finite inequality.

For \(W=\{u,w\}\),
\[
b_W=\frac{(1-t^2)R}{t+R}=O(y^2).
\]
The four cut edges are \(uv,wa,wb,wc\), with total coupling \(J_{\rm cut}=O(y)\).
Under either \(Q_x\), there is exactly one source inside \(W\), hence the total integer cut count is odd. If a nonroot port component also meets \(W\), the root component and that different component each require a distinct positive cut edge. The total cut count is at least two and odd, so at least three.

After dropping source restrictions, the full two-color tail weight is at most
\[
\exp\!\left(2\sum_{\rm strong}J_e\right)
\sum_{j\ge3}\frac{(2J_{\rm cut})^j}{j!}=O(y^3).
\tag{L22}
\]
The factor two sums both colors. The actual law's denominator is
\[
Z_0Z_{A_x}=Z_0^2f_x=c_xy+O(y^3),\qquad c_x>0.
\]
Thus the probability of that tail, and the expected nonroot port count, are \(O(y^2)\). This is an estimate of the complete integer-current law, not a cutoff definition of a new law. L21 proves the claimed two gain upper bounds.

The source-excluding alternative bound also has the correct normalization. Summing the twice-switched inequality over the three unordered port pairs gives
\[
E_{Q_w}M_u\le
2\sum_{\{p,p'\}\subset P}
\frac{G_{up}G_{up'}G_{w p''}}{f_w}=O(y^2),
\tag{L23}
\]
where \(p''\) is the remaining port. It is the distinct-index proof PT13 specialized to distinct sites, with the factor two from the two orderings. The excluded root \(u\) is not in \(A_w\), as required.

The self-review additionally proves strict orders by actual finite configurations. With vacuum current zero, use sourced counts
\[
\begin{array}{c|c|c}
\text{base law}&\text{nonzero counts}&\text{two components}\\ \hline
Q_u&uv=va=wb=wc=1&\{u,v,a\},\ \{w,b,c\}\\
Q_w&wa=1,\ uv=2,\ vb=vc=1&\{w,a\},\ \{u,v,b,c\}.
\end{array}
\]
Their boundaries are precisely \(A_u,A_w\), respectively.
Each has nonroot port count two and positive weight of order \(y^3\):
\(J_xJ_rJ_y^2\) and \(J_yJ_x^2J_r^2/2\).
Division by the just-checked order-\(y\) denominators, followed by L4, proves
\[
\alpha_u,\alpha_w=\Theta(y^2)>0.
\tag{L24}
\]
No equality case at an undefined zero-source law is used.

## 7. Independent check of the two-channel current limit

The peer review gives a second proof of the limiting covariance directly from the current law. Its channel computation is correct.

Put \(\varepsilon=ay/r\) and \(b=r/a\).
The cut-count bound gives \(L_{\rm cut}=1\) with probability
\(1-O(\varepsilon^2)\).
The vacuum color has even cut parity by itself, so the unique weak unit lies in the sourced color. Conditional on its location, all remaining strong-edge counts are still summed completely.

After removing the common double-current factor
\([(\cosh J_t)(\cosh J_r)^3]^2\), the four channel weights are
\[
\begin{array}{c|cc}
&uv\text{ channel}&\text{one of three }wp\text{ channels}\\ \hline
Q_u&J_{uv}r^3&3tJ_{wp}r^2\\
Q_w&tJ_{uv}r^3&3J_{wp}r^2 .
\end{array}
\]
Since \(J_{uv}=\varepsilon+O(\varepsilon^3)\) and
\(J_{wp}=b\varepsilon+O(\varepsilon^3)\), their limiting probabilities are
\[
Q_u:\left(\frac a{a+3t},\frac{3t}{a+3t}\right),\qquad
Q_w:\left(\frac{ta}{3+ta},\frac3{3+ta}\right).
\tag{L25}
\]
The omitted event is a bounded-observable error \(O(\varepsilon^2)\).

In the center channel all three star spokes are sourced, so \(K=3\).
In a leaf channel the attachment spoke is even in both colors; L6 gives
\(K=1+2\,\mathrm{Ber}(r^2)\), whose mean is \(a\).
For the root connection \(I\), the channel means are \((t^2,1)\) under \(Q_u\), and \((1,t^2)\) under \(Q_w\).
When both observables fluctuate they use different strong edges and are independent. Thus only the covariance between channel means contributes. It gives
\[
\begin{aligned}
q_u&\to t\frac{3+ta}{a+3t},&
q_w&\to t\frac{a+3t}{3+ta},\\
\delta_u&\to-\frac{6at(1-r^2)(1-t^2)}{(a+3t)^2},&
\delta_w&\to\frac{6at(1-r^2)(1-t^2)}{(3+ta)^2}.
\end{aligned}
\tag{L26}
\]
Both limiting probabilities lie in \((0,1)\); the numerators of their distances from one are respectively \(a(1-t^2)\) and \(3(1-t^2)\). Dividing L26 gives \(-c(t,r)\) and \(c(t,r)\), agreeing with L3, L20, and L24.

At \(t=r=1/2\), this independently gives
\(\Omega_u\to9/4,\ \Omega_w\to9/5,\ q_u\to5/8,\ q_w\to2/5\),
and raw covariances \(-9/32,\ 9/50\).
The normalized limits are \(-9/20,\ 9/20\). The source weight \(t\) appears in the correct channel in both orientations.

## 8. Exact fixed-root parameters, remote ports, and what is matched

In the second family \(R=xm\) is computed with \(uw\) absent, and L15 holds for every root-edge parameter. Therefore one can set
\[
t_{\rm eff}(y)=\frac{g_*-R(y)}{1-g_*R(y)}
=g_*+O(y^2)
\]
for fixed \(0<t_0<g_*<1\), and implement this effective edge by an actual edge \(t_0\) plus a three-edge path of product
\((t_{\rm eff}-t_0)/(1-t_0t_{\rm eff})\).
For small \(y>0\), all path parameters lie strictly between zero and one and approach positive finite values. The two-terminal proof in Section 4 preserves every spin and retained-current observable in L15–L26. Thus \(g\equiv g_*\), the actual edge remains \(t_0\), and \(c(t,r)\) becomes \(c(g_*,r)>0\) without disturbing the exact port matching.

The direct window check also works: enlarge \(W\) by the two new internal path vertices. Then its free root correlation is \(t_{\rm eff}\), the weak cut is unchanged, and \(b_W=1-t_{\rm eff}/g_*=O(y^2)\). The source normalizer still has a positive linear coefficient and all strong couplings stay bounded. The strict lower bounds transfer by retained connectivity, without claiming that the replacement preserves the count of an individual physical edge.

Pendant paths multiply \(G_{xp}\) by \(\rho_p\), \(f_x\) by
\(\prod_p\rho_p\), and each term of \(S_x\) by that same product.
Consequently every port ratio, \(S_w/S_u\), both multiplicities, both gains, both \(q\)'s and both \(\delta\)'s are unchanged. Complete current path factors cancel before any estimate, so their increasing lengths do not enlarge the core constants. Only graph distance, not induced homogeneous cubic geometry, is asserted for this exactly matched family.

The finite theorem therefore refutes a modulus whose arguments are just
\((\alpha_u,\alpha_w,e_{\rm pair})\), or the complete vector of these three designated-port ratios, with constants depending on the fixed \(g_*,t_0,k=3\).
It also refutes a modulus using \(S_w/S_u-1\), since that ratio is exactly one.

Three restrictions on the phrase “all matched two-point” must be retained:

1. It means all three designated ports \(p\in P\) in the *same* graph. It is not equality of two full two-point matrices, nor equality of the roots' correlations with all exterior spins.
2. The common values \(G_{up}=G_{wp}\) are of order \(y\) on the core and change along the family. A modulus permitted to depend separately on their absolute values or on the source normalizers is outside the refuted statement.
3. \(k=3\), \(r\), \(g_*\), and \(t_0\) are fixed. No statement about all \(k\), about \(g_*=t_0\), or about a uniform strictly positive lower bound on every edge coupling is established.

There is an explicit check of the first restriction. The hidden center \(v\) is not matched. Restoring \(uw\) gives
\[
G_{uv}-G_{wv}=\frac{(1-t)(x-m)}{1+tR},
\]
and L13–L14 imply
\[
x-m=
\frac{y(1-r^2)(1-r^2y^2)^2}{r\ell d}>0.
\tag{L27}
\]
To verify the factorization, the numerator before its common denominator is
\((a+r^2y^2)d-r^2(3+r^2y^2)\ell
=(1-r^2)(1-r^2y^2)^2\).
This mismatch survives the fixed-root-parameter replacement. It pinpoints an unobserved exterior channel and prevents promotion of L15 to a stronger all-vertex hypothesis.

## 9. The higher odd response and the actual-lattice boundary

On the isolated three-leaf star, let
\[
\phi=\sigma_v-\frac r{1+2r^2}(\sigma_a+\sigma_b+\sigma_c).
\]
Conditioning on \(\sigma_v\) makes the leaves independent and gives
\[
E(\phi\sigma_p)=0,\quad
E(\phi\sigma_a\sigma_b\sigma_c)
=-\frac{2r^3(1-r^2)}{1+2r^2},\quad
E\phi^2=\frac{1-r^2}{1+2r^2}>0.
\tag{L28}
\]
The first-order cross interaction is
\(\varepsilon[\sigma_u\sigma_v+(r/(1+2r^2))\sigma_w\sum_p\sigma_p]\).
At zero, the root pair and star are independent and symmetric; the normalization derivative is zero. Therefore, for every odd exterior observable \(O\),
\[
\left.\partial_\varepsilon
(\langle\sigma_uO\rangle-\langle\sigma_wO\rangle)\right|_0
=(1-t)E(\phi O).
\]
This checks the sign and the factor in author (43). The signed \(\phi\) is a response difference, not a negative interaction. Exact matching removes higher-order errors for the three individual port probes but leaves the odd product response after four-source normalization.

The first construction supplies a homogeneous thin cubic domain and fails the pair-ratio hypothesis. The second repairs those three ratios using weak adjustable channels on a finite core but is not a homogeneous cubic exhaustion. These are different achievements.

Neither can be transferred by simply adding missing lattice edges: the source partitions, conditional channel weights, root correlation and total-connection covariance change. No sign or monotonicity which preserves this obstruction under that operation is proved. Thus the finite results are a precise obstruction to a proposed scalar-input argument, not a counterexample to the critical free state on the complete lattice or to its scaling-limit objective. The additional odd-source mixing files at this pinned commit lie outside this review's assigned source set.

## 10. Why TA35 is unchanged

TA35 is about the covariance of the **complete positive Gaussian Taylor joint law**, not the covariance of one fixed three-port source experiment. Under TA14, the ordered list weight at root \(u\) is
\[
\frac{z^m\prod_j f_N(p_j)\,
g_{\{u\}\triangle\operatorname{par}P}}{m!\,H_u(z)}
\quad(m\text{ odd}),
\qquad
H_u=E[\sigma_u\sinh(zY_N)].
\tag{L29}
\]
All odd lengths, repeated labels, and labels inside the window are retained.
Multiplying the fixed-list switch by this exact weight changes the conditional list law from the \(u\)-law to the \(v\)-law. It gives TA32–TA33:
\[
\bar q_u=gH_v/H_u,\qquad
\bar\delta_u/\bar q_u
=\Omega_v(z)-\Omega_u(z)+\bar\alpha_{u\leftarrow v}.
\tag{L30}
\]
Averaging fixed-list normalized covariances with unchanged list weights would be incorrect; TA does not do that.

TA29 controls the second term by complete Taylor cancellation and the native window comparison:
\[
0\le\bar\alpha_{u\leftarrow v}
\le z^2[C\mathfrak e_N(R)+e^{z^2/2}b_R].
\]
To control the first term, TA34 separately uses TR11:
\[
|\Omega_v(z)-\Omega_u(z)|\le C_{A,Z}z^2/N.
\tag{L31}
\]
It does not infer L31 from \(\bar\alpha\), from the two-point ratios of a fixed source list, or from positivity of either total-connection covariance.

The checked proof of L31 requires the following actual-model structure. Integer translation of the full lattice moves the observed root into the complete translated Gaussian field. The covariance under a nonnegative field obeys the entrywise inequalities
\(0\le C_h\le G\) and \(0\le G-C_h\le m(h)m(h)\).
For \(g_s=(1-s)f_N+sT_df_N\), positivity is preserved, its zero-field covariance norm is at most one, and the Gaussian difference has the envelope
\(|T_df_N-f_N|\le C|d|N^{-1}b_Nw_{2N}\).
The linear profile is bounded below on the macroscopic root window, and its Gaussian convolutions have the stated matching upper bounds.

Writing \(\rho_s=m_{s,u}/(z\ell_{s,u})\) gives exactly
\[
\rho_s'=
\frac{\sum_x\delta f_x(C_{zg_s}(u,x)-G(u-x))
+(1-\rho_s)\sum_x\delta f_xG(u-x)}
{\ell_{s,u}}.
\]
The first term is at most
\(z^2\langle|\delta f|,Gg_s\rangle\le Cz^2|d|/N\).
The second uses \(1-\rho_s\le z^2/2\) and the relative linear-profile bound. Since \(\rho_s\ge e^{-Z^2/2}\), inversion gives L31 for \(|d|=1\).
The derivation uses entrywise absolute bounds followed by the legitimate zero-field covariance Cauchy–Schwarz inequality; it does not turn an entrywise rank-one inequality into a matrix inequality.

That argument is unavailable on the finite inhomogeneous star-channel graphs: there is no root-translation invariance and no complete translated smooth source in L15. The hidden-center mismatch L27 makes the limited port-probe hypothesis especially explicit.

Combining L30–L31 with TA29 gives exactly
\[
|\bar\delta_u|/\bar q_u
\le C_{A,Z}z^2[N^{-1}+\mathfrak e_N(R)+b_R],
\]
so TA35 retains its proof. The new finite examples strengthen the motivation for keeping TA34 as a separate input; they do not remove it.

The limitations of TA35 also remain exactly as stated: \(b_R\to0\) has no proved integrable rate in this argument, and a macroscopic displacement uses order \(N\) local steps. The estimate does not establish a scale contraction, full-sequence law, or fixed pure-power amplitude.

## 11. Why VC13 is unchanged

VC13 concerns the **difference** of two vacuum responses of the even surplus measure. It is not a bound on the total-connection covariance \(\delta_x\), nor on either vacuum response separately.

The complete finite count identity is
\[
E_Q[n_0(e)F]=Jg\,E_{Q^+}F
\tag{L32}
\]
for an integrable total-connectivity observable \(F\).
Subtract one edge unit from the vacuum current; the new current has sources at its endpoints and already connects them, so restoring the unit changes no total component partition. The identity retains its factor \(Jg\). For signed \(F\), VC correctly requires the count-weighted absolute integrability, equivalently integrability on the augmented side.

For endpoint-rooted label counts, combining L32 with TA9 yields
\[
\operatorname{Cov}(n_0(e)-J\Psi_e^0,L_v)
=Jt\,E M_u,\qquad
\operatorname{Cov}(n_0(e),L_v)=Jg\,\alpha.
\tag{L33}
\]
The vacuum score and count have conditional means \(g\) and \(Jg\) independent of the source list. Thus averaging L33 gives genuine full-mixture covariances. No such constant conditional-mean claim is made for the root-connection indicator.

The selected-label Palm identity for the even surplus retains its mass
\(\pi_x=zf_N(x)m_x(z)\), and gives the exact positive remainder
\[
\mathfrak c^i(x)-J\zeta^i(x)
=Jt\,\pi_x E_{\mathcal Q_x^z}M_{x+e_i}\ge0.
\tag{L34}
\]
The twice-selected distinct-label proof PT13–PT16 cancels the entire remaining odd \(H_x\) series before taking a bound. Hence
\(E M_{x+e_i}\le z^2\ell_{x+e_i}^2\).
The native Gaussian convolution estimate and \(\pi_x\le z^2\mu_N(x)\) imply VC8:
\[
\|\mathfrak c^i-J\zeta^i\|_{1+q_N}
\le Cz^4\chi_N/N^3\le Cz^4/N.
\tag{L35}
\]

VC13 then uses the separately retained native Binder estimate
\(N^{3/4}\log(2+N)B_N\to\infty\), and the exact same-scale surplus comparison
\[
\frac{z^4B_N}{6(1+z^2/2)}
\le\mathscr D_N(z)\le\frac{z^4B_N}{6}.
\]
The immediate consequence is
\[
\sup_{0<z\le Z}
\frac{\|\mathfrak c^i-J\zeta^i\|_{1+q_N}}{\mathscr D_N(z)}
\le C_ZN^{-1/4}\log(2+N),
\]
which is integrable against \(dN/N\). This impact check verifies the algebra and identifies exactly which earlier Binder/surplus inputs VC13 uses; it is not a second full re-audit of those older theorems.

Neither new finite family disputes L32–L35. In fact, L4 and the local vacuum-score identity show directly that vanishing gains can coexist with vanishing vacuum count and parity covariances and a nonvanishing signed root-connection covariance. That is precisely the distinction already present in TA and VC. Replacement of a two-terminal network does not preserve its physical count law, but L32–L33 apply afresh to the actual selected physical edge, so no count-law preservation is required.

The existing limitations remain: relative integrability of \(\mathfrak c^i-J\zeta^i\) says nothing about relative integrability of either term, and neither is identified with the scale derivative
\(-\nu_{N,z}(q_N-k_N)\).
The fixed-amplitude primitive remains separate as well.

## 12. Accepted conclusions and provenance boundary

The accepted statements can be kept distinct in the following table.

| Statement | Scope verified here |
| --- | --- |
| Small nonnegative augmentation gains do not force small negative normalized rooted covariance | Finite positive-coupling ferromagnets; fixed \(g_*,t_0,k=3\) with \(0<t_0<g_*<1\) |
| The same gain-only obstruction occurs with homogeneous coupling and distant ports | Explicit thin induced cubic subgraphs; \(g\to\tanh J\), not exact fixed \(g\) |
| Exact equality of every designated root-to-port ratio does not repair the scalar modulus | Three-port finite star-channel family; even \(S_u=S_w\); four-source normalizers remain unequal |
| Both gains in the exactly matched family are strictly \(\Theta(y^2)\) | Correct strengthening in its complete peer review, preserved by the exact replacements |
| Every exterior-root correlation or a complete two-point matrix is matched | Not claimed; explicit center mismatch L27 rules out that enlargement |
| TA35 and VC13 require revision | No: their complete-mixture/profile and vacuum-remainder arguments remain valid |
| These finite constructions decide the specified full critical scaling-limit problem | No such implication is established |

The proof checks retained all source factors, the cross-root augmentation indices, every positive even current count, source partitions vanishing along positive-parameter families, complete two-terminal attachment assumptions, and both types of graph-distance extension. No author amendment is required in the four reviewed files.

The conclusion has no hidden reliance on a numerical fixture, a blanket matrix sign, scalar Lee–Yang polarization, or the previously identified auxiliary restriction issue in the CJN source paper. No new higher-point sign theorem is used. Only the four pinned peer objects and the explicitly scoped local comparison proofs are reviewed here.

