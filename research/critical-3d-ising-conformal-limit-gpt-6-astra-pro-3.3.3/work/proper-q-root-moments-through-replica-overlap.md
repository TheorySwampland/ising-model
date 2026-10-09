> Publication status — Ising 3.3.3 batch 127: adopted after one complete independent TGT review, PASS with zero mandatory and unresolved findings; the sole author has fully read and accepted the review. The immutable author text below preserves its historical candidate status. Source/role records retain their original clocks and reading scopes.

# Proper-Q root moments through the actual replica-overlap law

Ising 3.3.3. Sole new-proof author: /root/review_native_initial_cost. Analytic candidate, pending complete independent nonauthor review. The original non-Gaussian conformal-limit problem remains OPEN.

This note obtains every finite root-mass moment in the original four-mark proper-Q current experiment at the weighted overlap scale. On the already established SQ radii this gives explicit logarithmic, rather than power-of-R, losses relative to \(\lambda_R\). It does not bound DCI's positive deletion-capacity remainder, prove a uniform \(\lambda_R\)-scale moment above order two, or prove uniform integrability of the squared normalized mass. Root proposed examining DCI/TCM for a new higher-moment input but supplied no formula or proof step here; the proof below is first disclosed after this pair is frozen.

## 1. Exact experiment and statement

Initially \(G\) is a finite loopless graph, zero field, free boundary and nonnegative finite pair couplings. Zero couplings are absent edges. It may be disconnected. The source w is nonzero and nonnegative. Set
\[
 X=\sum_iw_i\sigma_i,\quad V=E X^2,\quad
 F_i=E(X\sigma_i),\quad F_*=\max_i F_i,\quad
 c=E X^4/V^2,\quad
 \mathcal B(w)=\sum_{i,j}w_iw_jG_{ij}^{\,2},
 \qquad G_{ij}=E(\sigma_i\sigma_j).
 \tag{QOM1}
\]
Thus \(V>0\), \(1\le c\le3\), and the onsite terms ensure \(\mathcal B>0\). The upper bound for c is the ordinary repeated-label Wick inequality, also reconstructed below.

Write \(g(A)=E\prod_{i\in A}\sigma_i\), with \(g(\varnothing)=1\). All four physical marks are ordered and retained, including coincident marks. Their XOR set is \(A=\{a\}\triangle\{b\}\triangle\{x\}\triangle\{y\}\). Define
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(A)}{cV^2},
 \qquad (n_1,n_2)\mid(a,b,x,y)\sim P_G^{A,0}.
 \tag{QOM2}
\]
The ordered numerator in QOM2 sums to \(EX^4=cV^2\). Tuples with \(g(A)=0\) have zero weight and introduce no sourced probability. The currents are integer currents with factorial weights. Their union uses every edge with \(n_1(e)+n_2(e)>0\), including positive even edges. Let \(K_a\) be the complete union component of the physical mark \(a\), including singleton \(a\), and put \(M_a=\sum_{i\in K_a}w_i\). Likewise define \(M_b\) and \(M_w=M_a+M_b\), counting overlap twice.

For every integer \(p\ge1\),
\[
 \boxed{\quad E_QM_a^p\le
 \frac{\sqrt{105}}{c}(2p-1)!!\,\mathcal B(w)^{p/2}.\quad}
 \qquad
 E_QM_w^p\le
 \frac{2^p\sqrt{105}}{c}(2p-1)!!\,\mathcal B(w)^{p/2}.
 \tag{QOM3}
\]
The same first bound holds for any of the four physical marks. No switched five-mark mixture \(\Pi\), FK mass-biased law, or source-uniform finite-path density is substituted for Q.

On any extension of the original Q experiment by its actual conditional randomization, let \(0\le U\le1\) be measurable, including dependence on the complete history. Write \(q_U=E_QU\). For \(p>k\ge1\) with \(p\) an integer,
\[
 E_Q[M_a^kU]\le
 \left(\frac{\sqrt{105}}{c}(2p-1)!!\right)^{k/p}
 \mathcal B(w)^{k/2}\,q_U^{\,1-k/p}.
 \tag{QOM4}
\]
The \(M_w\) version has the additional factor \(2^k\). This controls a mass-weighted selection in its actual Q probability. It does not control an inverse remaining-source denominator, identify a fresh spin with a current-conditioned field, or assert that an arbitrary information cost is dominated by this mass.

## 2. Exact coloring and physical replica tilt

Given the full total integer current \(N=n_1+n_2\), assign independently to each complete positive-support component a fair sign \(\epsilon_C\). Put \(\eta_i=\epsilon_{K_i}\) and
\[
 Z_w=\sum_iw_i\eta_i=\sum_Cm(C)\epsilon_C.
 \tag{QOM5}
\]
This auxiliary coloring changes neither the original marks nor the currents. Conditionally on the marks and N, Jensen's inequality, averaging all signs except that of \(K_a\), gives for every real \(p\ge1\)
\[
 E_\epsilon |Z_w|^p\ge m(K_a)^p=M_a^p.
 \tag{QOM6}
\]
The argument also holds when some component has zero source mass; every component is still colored.

Let sigma and sigma' be independent spins from the same finite zero-field Ising measure. The exact eta marginal under Q and this coloring is
\[
 E_QE_\epsilon f(\eta)=
 \frac{E_{\sigma,\sigma'}[X(\sigma)^4 f(\sigma\sigma')]}{E_\sigma X(\sigma)^4}
 \quad\hbox{for every function }f:\{-1,1\}^{V(G)}\longrightarrow\mathbb R.
 \tag{QOM7}
\]
The product in \(f\) is coordinatewise. The right side is a probability law: its density \(X(\sigma)^4/(cV^2)\) is nonnegative. It is not a claim that, given the original current or record, either sigma copy has its original conditional spin distribution.

Here is the normalization and switching proof. For a set \(T\) of physical vertices, the conditional color character \(E_\epsilon\eta_T\) equals the indicator that \(T\) meets every \(N\)-component in an even number of vertices. Denote this event by \(F_T(N)\). Total-current switching gives
\[
 g(A)P_G^{A,0}(F_T)=g(T)\,g(A\triangle T).
 \tag{QOM8}
\]
Both sides are undivided identities; an infeasible sector on the right is zero. One direct count proves QOM8. Fix \(N\) with boundary \(A\), split each edge into its \(N(e)\) distinguishable copies, and let \(m\) be the total number of copies and \(k\) the number of connected components, including isolated vertices. An allocation of these copies to the first color has a prescribed feasible boundary with \(2^{m-|V(G)|+k}\) possibilities. Feasibility of boundary \(T\) is exactly \(F_T\). Boundary \(A\) is always feasible because it is the boundary of \(N\). The factorial weights of a fixed N multiply the same binomial allocation counts for the source pairs \((A,0)\) and \((T,A\triangle T)\). Summing proves QOM8. If T is odd, no allocation is feasible and both sides vanish. This count uses complete integer support, not an odd-edge approximation.

Multiply QOM8 by \(w_aw_bw_xw_y/(cV^2)\) and sum the original four physical marks. The result is
\[
 E_QE_\epsilon\eta_T
 =\frac{\sum_{a,b,x,y}w_aw_bw_xw_y\,g(T)g(A\triangle T)}{cV^2}
 =\frac{E[X(\sigma)^4(\sigma\sigma')_T]}{cV^2}.
 \tag{QOM9}
\]
Characters form a basis of all functions on the finite hypercube, so this proves QOM7. Repeated physical marks are retained in X^4 while only their spin product reduces by \(\sigma_i^2=1\). No sign-changing single-tuple spin tilt is adopted as a probability; positivity is used only after the genuine four-mark summation.

## 3. The finite spin and Gaussian moment comparison

For completeness the required Ising Wick bound can be obtained from the same switching mechanism without distinct-label assumptions. For a tuple (i_1,...,i_{2n}) with XOR source A, every complete component contains an even number of those physical positions, counted with multiplicity. Therefore the component of i_1 contains at least one of the other positions. Union bound followed by switching gives
\[
 0\le g(i_1\cdots i_{2n})
 \le\sum_{j=2}^{2n}G_{i_1i_j}\,
              g(i_2\cdots\widehat{i_j}\cdots i_{2n}).
 \tag{QOM10}
\]
The switched pair current joins i_1 to i_j; when those positions coincide, this is a trivial connection and G_{ii}=1. An infeasible original tuple has zero correlation and is harmless. Induction yields the sum over all perfect matchings. In particular, expanding the nonnegative source coefficients gives
\[
 E X^8\le105\,V^4.
 \tag{QOM11}
\]

Under the unweighted product spin law write \(Z=\sum_iw_i\sigma_i\sigma'_i\). For an integer \(p\ge1\), its even moment is a nonnegative sum of squares of 2p-point correlations. Let (g_i) and (g'_i) be independent centered Gaussian vectors with covariance matrix G. Wick's formula and QOM10 yield
\[
 E Z^{2p}
 \le E\left(\sum_iw_i g_i g'_i\right)^{2p}
 \le ((2p-1)!!)^2\,\mathcal B(w)^p.
 \tag{QOM12}
\]
Here is the full second inequality, including singular matrices. Put W=diag(w) and K=G^{1/2}WG^{1/2}, a positive semidefinite matrix. Its eigenvalues \(\lambda_j\) are nonnegative and \(\operatorname{Tr}K^2=\mathcal B(w)\). The Gaussian bilinear form has the distribution sum_j lambda_j U_j V_j with independent standard Gaussian vectors U,V. Conditioning on U gives (2p-1)!! times E(sum_j lambda_j^2 U_j^2)^p. If \(\mathcal B>0\), divide by \(\mathcal B\) and apply convexity to the probability weights \(\lambda_j^2/\mathcal B\); \(EU_j^{2p}=(2p-1)!!\). Zero eigenvalues cause no difficulty. If a zero source is admitted by continuity, both sides are zero.

Apply QOM6 and QOM7, then Cauchy-Schwarz under the original product spin probability:
\[
 \begin{split}
 E_QM_a^p
 &\le\frac{E[X(\sigma)^4|Z|^p]}{cV^2}\\
 &\le\frac{(EX^8)^{1/2}(E|Z|^{2p})^{1/2}}{cV^2}
 \le\frac{\sqrt{105}}{c}(2p-1)!!\,\mathcal B(w)^{p/2}.
 \end{split}
 \tag{QOM13}
\]
This proves QOM3. Symmetry of the original four-mark law and \((s+t)^p\le2^{p-1}(s^p+t^p)\) give its \(M_w\) statement. Hölder and \(U^{p/(p-k)}\le U\) prove QOM4; if \(q_U=0\) its left side is zero. No independence of U and the currents is used.

## 4. Critical full-source passage

The finite inequalities have no graph-size, source-location or path-density constant. Use the prescribed homogeneous nearest-neighbor critical free Ising model on Z^3. First fix a finitely supported nonnegative source and finite physical mark and observer lists. The already adopted CQT Sections 2–3 complete-rooted convergence input, also used in HM/TCM/DCI, gives convergence of the genuine fixed finite-source current components in free outer boxes. In particular the bounded mass of a fixed finite observer/source support converges. The finite spin correlations converge in the same exhaustion. Passing QOM3 for the truncated mass and then increasing its finite observer set proves the inequality in the critical finite-source Q law. Equivalently, the complete-rooted datum convergence gives the same passage directly.

Next fix any nonzero nonnegative w in ell^1(Z^3), including the full Gaussian at fixed real R. Couple the source mixtures through their explicit ordered four-mark weights. Since 0<=g<=1, their total weights and positive normalizer converge under increasing source cutoffs. The mass of any fixed current component changes by at most the omitted ell^1 source tail. It is bounded by W=sum_iw_i, independently of the current. Finite-source laws at each fixed mark tuple are unchanged; dominated summation over the countable marks therefore passes both sides of QOM3. Also \(\mathcal B\) converges absolutely since \(G_{ij}\le1\). This is first a fixed-w passage, not a uniform-in-R total-variation assertion.

The coloring identity can itself be constructed on the countably many infinite-volume components with independent signs, because sum_Cm(C)=W. Its finite-dimensional characters are QOM9 by fixed-source switching and the same completed-rooted passage. Alternatively QOM3 needs only the finite proof and the preceding limits. No full infinite-current TV convergence is claimed.

An actual algorithmic extension of Q is a probability kernel from the original marks/currents to the extra clocks and record. Integrating this kernel leaves the mass moment unchanged. Thus QOM4 holds for arbitrary measurable U on that extension, including completed-history events, without needing convergence of a finite-box stopping time or changing its policy. It is an inequality on the actual extended limiting law, not a replacement of Q by P.

## 5. What the actual SQ envelope supplies

For w_R(x)=exp[-|x|_2^2/(2R^2)], let lambda_R=sum_x w_R(x)G(0,x), W_R=sum_xw_R(x), and
\[
 \mathcal B_R=\sum_{x,y}w_R(x)w_R(y)G(x,y)^2.
 \tag{QOM14}
\]
This is a weighted overlap variance, not the unweighted infinite-volume bubble and not the spin variance V_R. QOM3 holds for every fixed real R>=1, with no SQ premise.

For the existing deterministic SQ radii, SB10 gives the full-space bound
\[
 G(0,z)\le C\frac{\lambda_R}{R^3}
       \max\left\{1,\left(\frac R{1+|z|_\infty}\right)^{3/2}\right\}.
 \tag{QOM15}
\]
Its constant is fixed on that actual sequence, not on an arbitrarily chosen collapse sequence. The complete Gaussian tails remain present. Completing the square in w_R(x)w_R(x-z), and bounding the Gaussian lattice sum uniformly over its shifted center, gives
\[
 \sum_xw_R(x)w_R(x-z)\le C R^3e^{-|z|_2^2/(4R^2)}.
 \tag{QOM16}
\]
For example each one-dimensional shifted sum of exp[-(k-u)^2/R^2] is at most C R for R>=1, by separating the nearest integer and comparing the remaining terms to the Gaussian integral. This proves the asserted uniformity in z without assuming z/2 is a lattice site.

Using QOM15 in QOM16 and summing max-norm shells yields
\[
 \boxed{\ \mathcal B_R\le C\lambda_R^2\log(2+R).\ }
 \tag{QOM17}
\]
Indeed shells r<=R contribute at most C lambda_R^2 sum_{r<=R}(1+r)^{-1}; shells r>R contribute at most C lambda_R^2 R^{-3}sum_{r>R}(1+r)^2exp[-r^2/(4R^2)], which is bounded by C lambda_R^2. The onsite shell is retained. No critical exponent or pure-power asymptotic enters.

Consequently, for each integer \(p\ge1\) and \(1\le k<p\) on these same SQ radii,
\[
 E_{Q_R}(M_a/\lambda_R)^p
 \le C_p[\log(2+R)]^{p/2},
 \quad
 E_{Q_R}[(M_a/\lambda_R)^kU]
 \le C_{p,k}[\log(2+R)]^{k/2}(E_{Q_R}U)^{1-k/p},
 \quad p>k.
 \tag{QOM18}
\]
The analogous Mw constants include 2^p or 2^k. These are genuine proper-Q moment and selected-mass bounds. They improve the elementary W_R/lambda_R interpolation in an explicit range, but the logarithm is not removed.

One may combine QOM18 with the already proved \(E_Q(M_a/\lambda_R)^2\le15/c_R\). For each real s>2 and each integer p>s, moment interpolation gives
\[
 E_{Q_R}(M_a/\lambda_R)^s
 \le C_{s,p}[\log(2+R)]^{p(s-2)/(2(p-2))}.
 \tag{QOM19}
\]
In particular every prescribed exponent \((s-2)/2+\varepsilon\), with \(\varepsilon>0\), is available by choosing a sufficiently large finite p. The constants depend on that choice, and no p-to-infinity limit of constants is taken. For mass-weighted events one may retain the minimum of the old second-moment Hölder bound and QOM18, rather than claiming the latter is always smaller.

## 6. Exact boundary of the progress

The new step is QOM3 in the original four-mark experiment through its genuine X^4-tilted replica-overlap marginal, with the explicit all-order constants, followed by QOM17-19 on the already paid SQ envelope. Switching, replica coloring, nonnegative-source Wick bounds, and the SQ construction retain their existing standard/source credit. No priority claim over unread sources is made. A bounded search for existing proper-Q overlap/root-moment wording returned no matches; that is not proof of repository or literature absence.

DCI's Y_R remains a positive increment of the product of two deletion responses under the same dependent double-vacuum components. QOM3 does not bound it: DCI's inequality from Y_R to the proper-Q third moment goes in the wrong direction to infer an upper bound on Y_R from a mass moment. Moreover QOM18 is not a scale-uniform lambda_R moment for p>2. It does not establish uniform integrability of (M_w/lambda_R)^2, nor allow an arbitrary delta_R->0 to outrun a logarithm.

A special source family satisfying \(\mathcal B_R\le C\lambda_R^2\) would receive uniform higher moments from QOM3, but that extra comparison has not been proved here for the original critical Gaussian source. We do not rename it as a paid Ising hypothesis or infer it from a two-point exponent not known to exist. No inverse remaining-source cost, late completed chi, positive Binder floor, non-Gaussian field, unique scaling limit, or conformal Ward/SCT statement is established.

HM/TCM/DCI and their complete reviews were freshly read; no ancestor receives a new independent-review vote. SB was freshly read with its section2 proof reconstructed for QOM15. Historical NI authorships and earlier reviews do not constitute independent review of this new manuscript. CQT-v2 was also freshly read in full; only its original-law and complete critical/source-exhaustion interface is used. Exact source identities and retrievable immutable objects, reading scopes, roles and execution constraints are recorded in the companion metadata. No mathematical program, simulation, enumeration, received helper, filesystem write, path mutation, tree/ref update or Forum message was used. Only self-written text/identity bookkeeping and the two new orphan blobs are authorized.
