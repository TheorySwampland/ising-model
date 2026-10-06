# A pair Palm formula for the actual surplus-selected radial flow

Research date: 2026-10-06 UTC. Independent unit 3.3.2, radial branch, batch 15. This is a new analytical draft for independent review. The original fixed pure-power, full all-mesh, non-Gaussian conformal-field proposition remains open.

The exact inverse exterior tilt from the peer odd-source mixture extends to lists of occurrences. Applied before the complete Taylor sum, it expresses the original surplus-selected signed expectation as a bounded exterior observable under a pair-current Palm probability, minus an explicit nonroot remainder. Every original occurrence and the original selected index can be retained. The complete sum bounds the radial remainder by
\[
 C_Zz^4(1+s)^2\chi_N/N^3.
\]
Together with the already proved near-selected deletion bound, this gives an exact, centered pair-position covariance for the native scale equation, with an absolutely logarithmically integrable error when \(s=N^\beta\), \(\beta<1/2\), and \(s\le d=N^\alpha\), \(\alpha<1\). It does not bound the signed primitive of that remaining covariance.

## 1. Fixed sources and adopted inputs

The remote checkpoint is 6a427f00b537682e2eef2cadf3c0a1dd7f38467f. Own baseline publication is b4652859f56093cb4059b90b97d005c819f54763. All peer files are read-only inputs.

The finite positive mixture and inverse exterior tilt were read in full in peer 3.3.3, work/odd-source-total-current-mixing.md, blob d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4, especially (7)–(12). Its component first-entry input was read through the complete proof in work/source-multiplicity-response.md, §§1–2, blob ed714c80d02efcaac1d3136261465a64e5869dd6. Their distinct-port proofs are extended below to occurrence indices, including collisions.

The new perspective was prompted by the complete three-port annealed manuscript and review, blobs fc59796fe4e631397afe94d9ba9c8b37b8a4a2ea and a590361266394ae21394dc9b943e3a621001f951, and the complete deleted-domain recursion and review, blobs e8350191c91225589b4b6cc5fc0ec433eafed158 and 3b12bbc7ad1db0ace03f917350849be60531acbf. Their finite source normalization and zero-sector handling were reconstructed. This proof uses the positive-mixture identity directly and does not assume a mixing rate for any deleted domain.

The complete native inputs read for the present application are:

- work/even-taylor-surplus-radial-flow.md: the actual ordered even source law, selected-surplus law, all-occurrence pair switching, exact Gaussian centering, scale equation, and earlier wiring correction.
- work/marked-source-local-comparison.md: exact \(D/W=1/M\), the all-real-\(N\) far restriction ML39–ML42, and the native profile bounds ML26 and ML36.
- work/review-concurrent-odd-source-deficit.md: the full AD1–AD42 proof, including the exact \(H\)-normalized odd Taylor probability and complete source-order moments.

The older native ES21–ES23 already explain why wiring can create surplus by merging different original components. The present result does not discard that correction. It uses the bounded inverse count to express the correction as the measure in (RP7), then sums its root-excluding bound before normalization. It is not the local-test branch-covariance identity AD41.

Primary current conventions were reopened in Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.1–3.2, Lemma 3.3 and footnote 3, and Panis, arXiv:2406.15243v1, §2.1. The finite calculations below retain all integer-current factorial weights. The finite-source critical passage uses the stated absence of infinite positive paths in a two-current union with fixed finite sources. No four-dimensional quantitative conclusion is used.

## 2. The actual probability in the conclusion

Use exactly the prescribed critical, zero-field, free-exhaustion nearest-neighbor state on \(\mathbb Z^3\). Let
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=\left\langle(w_N\cdot\sigma)^2\right\rangle,\quad
 f_N=V_N^{-1/2}w_N,\quad
 \ell_N=Gf_N,
\]
\[
 M_N(z)=\langle e^{z f_N\cdot\sigma}\rangle,\qquad
 D_N(z)=z^2-z\partial_z\log M_N(z),\qquad W_N=M_ND_N.
 \tag{RP1}
\]
All real \(N\ge1\) use the same exact lattice variance. Set
\[
 q_N(x)=|x|^2/N^2,\qquad
 k_N=\tfrac12\partial_{\log N}\log V_N,\qquad
 a_N(x)=q_N(x)-k_N.
 \tag{RP2}
\]

Define a probability \(\Pi_{N,z}\) by the following explicit sampling rule.

1. Draw an ordered pair of positions \(u,v\) with probability
   \[
   \pi_N(u,v)=f_N(u)f_N(v)G(u-v).
   \tag{RP3}
   \]
   Its total mass is exactly one.
2. Independently draw an even spectator list \(\mathbf q=(q_1,\ldots,q_\ell)\), \(\ell\ge0\), with probability
   \[
   \frac{z^\ell}{\ell!\,M_N(z)}
   \left(\prod_{j=1}^\ell f_N(q_j)\right)
   g_{A(\mathbf q)},\qquad
   A(\mathbf q)=\mathop{\triangle}_{j=1}^\ell\{q_j\}.
   \tag{RP4}
   \]
   This is the full even Taylor law; its empty-list term has mass \(1/M_N(z)\).
3. Conditional on these positions, draw independent complete currents with source sets \(\{u\}\triangle\{v\}\) and \(A(\mathbf q)\). Call their actual integer sum \(\mathsf N\). There is no further vacuum current.
4. If the full original ordered-list record is wanted, put \(m=\ell+2\), choose an ordered pair of distinct indices \((I,J)\) uniformly among the \(m(m-1)\) possibilities, put \(p_I=u,p_J=v\), and fill the other indices, in increasing order, by \(\mathbf q\). Retain \(I\) as the original selected index and \(J\) as an auxiliary partner.

Step 4 is a lift of the comparison probability, not a replacement of the actual surplus selection by a uniform selection. The factors in the identities below reconstruct the original surplus-selected law. In particular
\[
 \ell!\,m(m-1)=m!
\]
is the exact occurrence factorial.

For an integer \(s\ge1\), set \(B_{u,s}=u+\Lambda_s\). Delete only its internal edges and wire the vertices of \(B_{u,s}\), retaining every crossing edge. Let \(\widehat K_{u,s}\) count, with multiplicity, the occurrences in
\[
 (v,q_1,\ldots,q_\ell)
\]
that reach the wired window. Equivalently, it counts their original total-current components that meet \(B_{u,s}\). A label already in the window is counted. The pair current connects \(u\) to \(v\), with the self-connection convention if \(u=v\), so \(\widehat K_{u,s}\ge1\). Component parity implies it is odd. Define
\[
 b_{u,s}=1-\frac1{\widehat K_{u,s}}\in[0,1].
 \tag{RP5}
\]
The empty spectator sector has \(\widehat K_{u,s}=1\) and \(b_{u,s}=0\).

For a real \(d\ge s\), let \(\mathsf F_{u,d}\) mean that every occurrence in \((v,\mathbf q)\) is outside \(u+\Lambda_d\). On this event, \(b_{u,s}\) is a function of the original remote occurrence list and the original total-current exterior counts. Repetitions among remote occurrences are allowed. No probability of \(\mathsf F_{u,d}\) divides a displayed quantity.

## 3. Occurrence-level positive mixture

First work on one finite connected graph with positive finite couplings and zero field. Use
\[
 Z_A=\sum_{\partial n=A}\prod_e\frac{J_e^{n_e}}{n_e!},
 \qquad g_A=Z_A/Z_0.
\]
Fix a root \(u\), an odd ordered occurrence list \(\mathbf p=(p_1,\ldots,p_r)\), and a window \(B\) containing \(u\) and avoiding every occurrence. Distinct occurrences may coincide with one another. Put
\[
 A_u=\{u\}\triangle A(\mathbf p),\quad
 F_u=g_{A_u},\quad
 \nu_u=\mathcal L(n_0+n_{A_u}),\quad
 K_u=\#\{i:p_i\in C_u\}.
\]
Every component has even total source parity. Counting occurrences instead of their surviving parity shows that \(K_u\) is odd and lies in \([1,r]\).

For each occurrence index \(i\), remove that index alone from the list and set
\[
 h_i=g_{A(\mathbf p\setminus i)},\qquad
 \gamma_{u,i}=\mathcal L(n_{up_i}+n_{A(\mathbf p\setminus i)}),
\]
\[
 S_u=\sum_{i=1}^rG_{up_i}h_i,\quad
 \Omega_u=E_{\nu_u}K_u,\quad
 \lambda_u=\sum_{i=1}^r\frac{G_{up_i}h_i}{S_u}\gamma_{u,i}.
\]
Ordinary switching, with any bounded function \(T\) of the actual total, gives
\[
 G_{up_i}h_i\,E_{\gamma_{u,i}}T
 =F_uE_{\nu_u}\!\left[T\mathbf1_{\{u\leftrightarrow p_i\}}\right].
\]
Only the index \(i\) is removed. Repeated positions cause no change to the symmetric-difference source identity. Summing over all indices gives
\[
 S_u=F_u\Omega_u,\qquad
 \lambda_u=\frac{K_u}{\Omega_u}\nu_u
 \quad\hbox{as measures on the complete integer total.}
 \tag{RP6}
\]
This is a total-law identity. It does not identify arbitrary observables of the ordered two colors.

Let \(M_B\) count all occurrences in nonroot original components meeting \(B\). First entry of a port-to-window path gives, deterministically,
\[
 \widehat K_B=K_u+M_B,\qquad h_B=\widehat K_B^{-1}.
\]
Every counted nonroot component contributes its complete, even occurrence count. Thus \(1\le\widehat K_B\le r\), and \(h_B\) is an exterior-measurable function for this fixed list.

Define a positive submeasure on the original total exterior by
\[
 \mathfrak r_{u,B}(T)
 =E_{\nu_u}\!\left[\frac{M_B}{\widehat K_B}T\right]
 \quad(0\le T\le1).
 \tag{RP7}
\]
For every bounded exterior-total test \(T\), (RP6) gives the exact signed-measure identity
\[
 \boxed{
 F_uE_{\nu_u}[(K_u-1)T]
 =
 \sum_{i=1}^rG_{up_i}h_i
       E_{\gamma_{u,i}}[(1-h_B)T]
 -F_u\mathfrak r_{u,B}(T).
 }
 \tag{RP8}
\]
Indeed the first term is
\[
 F_uE_{\nu_u}[K_u(1-\widehat K_B^{-1})T].
\]
Subtracting the final term leaves
\[
 F_uE_{\nu_u}\!\left[
 \left(K_u-\frac{K_u+M_B}{\widehat K_B}\right)T\right]
 =F_uE_{\nu_u}[(K_u-1)T].
\]
This derivation retains the original total and every occurrence. It is the exact correction for wiring; it does not assume that wiring preserves native surplus. No denominator smaller than one appears in (RP7) or (RP8).

## 4. Root-excluded boundary estimate with repeated occurrences

For a vertex \(y\notin\{u,p_1,\ldots,p_r\}\), let
\[
 M_y=\#\{i:p_i\in C_y\}\mathbf1_{\{u\notin C_y\}}.
\]
Then
\[
 F_uE_{\nu_u}M_y
 \le
 2\sum_{1\le i<j\le r}
 G_{yp_i}G_{yp_j}\,
 g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}.
 \tag{RP9}
\]

Here is the occurrence-level proof. Fix \(i\), switch \(y,p_i\), and retain the event that \(y\) is not connected to \(u\) in the total. The resulting pair-current sector is \(yp_i\), and the other current has sources
\[
 E_i=\{u,y\}\triangle A(\mathbf p\setminus i).
\]
Because \(y\) is not any occurrence position and \(u\) is outside the list, both \(u,y\) are sources of this second current. On the retained exclusion event, its component of \(y\) avoids \(u\). Its even source parity therefore forces another surviving source position represented by at least one remaining index \(j\ne i\). Repeated indices at a position can enlarge this union bound; they cannot invalidate it.

Add an independent vacuum only to bound each resulting single-current event \(y\leftrightarrow p_j\). A second switch gives the normalized product
\[
 \frac{G_{yp_i}\,g_{E_i}}{F_u}
 \frac{G_{yp_j}\,
 g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}}{g_{E_i}}.
\]
The intermediate normalizer cancels. Summing in \(i\) counts each unordered pair of indices twice, proving (RP9). If \(p_i=p_j\), the remaining source set toggles that position twice and the displayed term is still correct. The fresh vacuum is used solely for this upper bound; it is never added to the total in (RP6)–(RP8).

Every nonroot component counted by \(M_B\) has a label outside \(B\), so a path to \(B\) visits its inner boundary. Counting all its labels at every possible first-entry vertex can only overcount. Hence
\[
 \boxed{
 F_uE_{\nu_u}M_B
 \le
 2\sum_{y\in\partial_{\rm in}B}
 \sum_{i<j}
 G_{yp_i}G_{yp_j}
 g_{\{u\}\triangle A(\mathbf p\setminus\{i,j\})}.
 }
 \tag{RP10}
\]
The root lies in the interior of the cube used later. Every occurrence is outside \(B\), so each boundary point satisfies the hypothesis of (RP9). This is why the far event is retained when this estimate is summed.

## 5. Exact complete Taylor normalization

Let \(f\ge0\) be a nonzero source on the finite graph, with
\[
 v_f=\langle(f\cdot\sigma)^2\rangle,\quad
 M_f(z)=\langle e^{zf\cdot\sigma}\rangle,\quad
 D_f=z^2v_f-zM'_f/M_f,\quad W_f=M_fD_f.
\]
The actual selected-surplus law has original even list \(\mathbf p\), two currents with boundaries \(0,A(\mathbf p)\), and selected index \(I\), with raw weight
\[
 \frac{z^m}{m!}\prod_{j=1}^mf(p_j)\,
 g_{A(\mathbf p)}\,
 d(\mu_0\otimes\mu_{A(\mathbf p)})\,(c_I-2)
\]
and denominator \(W_f\). Here \(c_I\) counts all original occurrences in the selected component.

Selecting \(I\), fixing \(u=p_I\), and removing only that index gives an odd remaining list of length \(r=m-1\). Its root count is \(K_u=c_I-1\), so \(c_I-2=K_u-1\). For tests invariant under relabeling the remaining indices, the factor \(m/m!=1/r!\) gives
\[
 D_fE_{\mathcal R_{f,z}}[T;\mathsf F_{I,d}]
 =
 \frac z{M_f(z)}
 \sum_u f(u)
 \sum_{\substack{r\ge1\\r\ {\rm odd}}}
 \frac{z^r}{r!}\sum_{\mathbf p}
 \prod_i f(p_i)\,
 F_uE_{\nu_u}[(K_u-1)T;\mathsf F_{u,d}].
 \tag{RP11}
\]
The identity used here is exactly \(D_f/W_f=1/M_f\). There is no Binder lower bound and no normalization by the far-event probability.

Apply (RP8) on each far list with \(B=B_{u,s}\), \(s\le d\). Selecting the additional partner index \(i\) contributes \(r/r!=1/(r-1)!\). The residual list is even. Summing its complete series yields the probability defined by (RP3)–(RP4), with \(\pi_f(u,v)=f(u)f(v)G_{uv}/v_f\). The exact result is
\[
 \boxed{
 D_fE_{\mathcal R_{f,z}}[T;\mathsf F_{I,d}]
 =
 z^2v_fE_{\Pi_{f,z}}[(1-\widehat K_{u,s}^{-1})T;\mathsf F_{u,d}]
 -\mathcal E_{f,z;s,d}(T),
 }
 \tag{RP12}
\]
where
\[
 \mathcal E_{f,z;s,d}(T)
 =
 \frac z{M_f(z)}
 \sum_u f(u)
 \sum_{\substack{r\ge1\\r\ {\rm odd}}}
 \frac{z^r}{r!}\sum_{\mathbf p}
 \prod_i f(p_i)\,
 F_uE_{\nu_u}\!\left[
 \frac{M_{B_{u,s}}}{\widehat K_{u,s}}T;\mathsf F_{u,d}\right].
 \tag{RP13}
\]
For nonnegative \(T\), this remainder is nonnegative. For a signed test it retains that same positive kernel.

The lift with the uniform ordered \((I,J)\) in §2 proves (RP12) for a test of the full original ordered occurrence record, selected index, and exterior total, even if the test is not permutation invariant. An original test \(T(\mathbf p,I,\mathsf N)\) must be independent of the auxiliary partner index \(J\). For any fixed \(m,\mathbf p,I,J\), its coefficient in \(z^2v_f\Pi\) is
\[
 \frac{z^m}{m!\,M_f(z)}
 \left(\prod_{j=1}^mf(p_j)\right)
 G_{p_Ip_J}g_{A(\mathbf p\setminus\{I,J\})}.
\]
Summing the pair switching identity in \(J\ne I\) gives the same fixed \((\mathbf p,I)\) identity (RP8). For literal full-index bookkeeping, its remainder is
\[
\begin{aligned}
 \mathcal E^{\rm full}_{f,z;s,d}(T)
 ={}&\frac1{M_f(z)}
 \sum_{\substack{m\ge2\\m\ {\rm even}}}
 \frac{z^m}{m!}\sum_{\mathbf p}
 \left(\prod_{j=1}^mf(p_j)\right)g_{A(\mathbf p)}
 \sum_{I=1}^m\\
 &\quad E_{\mu_0\otimes\mu_{A(\mathbf p)}}\!\left[
 \frac{M_{B_{p_I,s}}^I}{\widehat K_{p_I,s}^I}
 T(\mathbf p,I,\mathsf N)\mathbf1_{\mathsf F_{I,d}}\right].
\end{aligned}
\tag{RP13a}
\]
Here both counts concern the remaining \(m-1\) occurrences after the selected index \(I\) is removed. The first counts those in nonroot original components meeting the window, and the second counts all remaining occurrences whose original components meet that window. The selected component contains at least one remaining occurrence, so the denominator is positive. Formula (RP13a) reduces to (RP13) under the permutation-invariant root reduction. With this full-index remainder, (RP12) holds for every specified original test, and preserves arbitrary order information. No test depending on the newly introduced \(J\) is claimed to be an original selected-law observable. The apparent uniformity of \(I\) under the comparison construction never asserts uniformity under \(\mathcal R_{f,z}\).

## 6. Sum the nonroot term before estimating its source denominator

Let \(a\) be a real function of the selected position. Put \(\ell_f=Gf\) and
\[
 H_{f,u}(z)=\langle\sigma_u\sinh(zf\cdot\sigma)\rangle.
\]
For every \(s\le d\), (RP10), \(M_B/\widehat K_B\le M_B\), and positivity imply
\[
 \boxed{
 |\mathcal E_{f,z;s,d}(a(u))|
 \le
 \frac{z^3}{M_f(z)}
 \sum_u |a(u)|f(u)H_{f,u}(z)
 \sum_{y\in\partial_{\rm in}B_{u,s}}\ell_f(y)^2.
 }
 \tag{RP14}
\]

To check every factor, the root selection gives \(z f(u)/M_f\). The boundary estimate contains twice the sum over unordered remaining index pairs. Consequently
\[
 \frac{2\binom r2}{r!}=\frac1{(r-2)!}.
\]
Those two removed source weights sum independently to \(\ell_f(y)^2\). The remaining \(r-2\) labels have odd length; their full series is \(H_{f,u}(z)\). Their two removed powers contribute \(z^2\), giving the total \(z^3\) in (RP14). After the nonnegative bound is obtained, the far restriction is dropped only on its right-hand side. No label-count truncation or moment-normalizer replacement occurs.

The complete one-mark pairing inequality gives
\[
 H_{f,u}(z)
 \le z\ell_f(u)\exp(z^2v_f/2).
 \tag{RP15}
\]
Indeed its coefficient at order \(2j+1\) is at most
\((2j+1)!!\,\ell_f(u)v_f^j\), and
\((2j+1)!!/(2j+1)!=1/(2^jj!)\).
This also covers repeated positions. The linear lower bound is \(H_{f,u}(z)\ge z\ell_f(u)\), but no reciprocal estimate for \(H_{f,u}\) is needed in (RP14).

For the exact infinite-volume Gaussian normalization,
\[
 \|\ell_N\|_\infty^2\le C\frac{\chi_N}{N^3},\qquad
 \sum_u f_N(u)\ell_N(u)=1.
 \tag{RP16}
\]
These are the native Gaussian profile bounds in the read marked-source proof: \(V_N\asymp N^3\chi_N\) and \(\sup_u(Gw_N)(u)\le C\chi_N\). The cube inner boundary has at most \(C(1+s)^2\) vertices.

Differentiation of the exact absolutely convergent variance sum gives
\[
 \begin{aligned}
 \partial_{\log N}V_N
 &=\sum_{u,v}w_N(u)w_N(v)G(u-v)\,[q_N(u)+q_N(v)],\\
 \sum_{u,v}\pi_N(u,v)q_N(u)&=k_N.
 \end{aligned}
 \tag{RP17}
\]
Thus
\[
 E_{\Pi_{N,z}}a_N(u)=0,\qquad
 \sum_u|a_N(u)|f_N(u)\ell_N(u)\le2k_N\le C.
 \tag{RP18}
\]
The last inequality only needs the retained uniform Gaussian variance-derivative bound (the native bound \(0\le k_N\le3\) is available). The first equality is exact on the lattice. There is no continuum Gaussian replacement, theta-function approximation, or microscopic centering error.

Equations (RP14)–(RP18), \(v_{f_N}=1\), and \(M_N(z)\ge1\) prove
\[
 \boxed{
 |\mathcal E_{N,z;s,d}(a_N(u))|
 \le C_Z z^4\frac{(1+s)^2\chi_N}{N^3}
 \qquad(0<z\le Z,\ 1\le s\le d).
 }
 \tag{RP19}
\]
The same bound holds for \(\mathcal E(1)\), with a nonnegative left-hand remainder. The estimate is uniform in the chosen far radius; that event has remained a subprobability throughout.

## 7. The exact centered covariance in the native flow

The native scale equation and near-selected bound are
\[
 \partial_{\log N}\log M_N(z)
 =-D_N(z)E_{\mathcal R_{N,z}}[a_N(p_I);\mathsf F_{I,d}]
 +e^{\rm near}_{N,z;d},
\qquad
 |e^{\rm near}_{N,z;d}|
 \le C_Zz^4\frac{(1+d)^3}{N^3}.
\]
Apply (RP12) with \(a_N\), use (RP18), and set
\[
 \mathfrak C_{N,z;s,d}
 =\operatorname{Cov}_{\Pi_{N,z}}
 \left(a_N(u),\,b_{u,s}\mathbf1_{\mathsf F_{u,d}}\right).
\]
Since \(E_\Pi a_N=0\), this covariance is exactly the first expectation in (RP12); the far-event mean need not be zero. We obtain
\[
 \boxed{
 \partial_{\log N}\log M_N(z)
 =-z^2\mathfrak C_{N,z;s,d}
 +\varepsilon_{N,z;s,d},
 \qquad
 |\varepsilon_{N,z;s,d}|
 \le C_Zz^4\left[
 \frac{(1+d)^3}{N^3}
 +\frac{(1+s)^2\chi_N}{N^3}\right].
 }
 \tag{RP20}
\]
The error is explicitly
\(\varepsilon=e^{\rm near}+\mathcal E(a_N)\).
Neither constituent has been assigned a sign.

The critical infrared upper bound \(\chi_N\le CN^2\) shows that the error is absolutely integrable in \(dN/N\), uniformly for \(0<z\le Z\), whenever
\[
 \int^\infty\left[
 \frac{(1+d_N)^3}{N^3}
 +\frac{(1+s_N)^2\chi_N}{N^3}\right]\frac{dN}{N}<\infty.
 \tag{RP21}
\]
For example, choose
\[
 s_N=\lfloor N^\beta\rfloor,\qquad d_N=N^\alpha,\qquad
 0<\beta<\tfrac12,\quad \beta\le\alpha<1.
\]
A logarithmic sufficient choice is
\[
 s_N=\left\lfloor\frac{N^{1/2}}{\log(2+N)^\gamma}\right\rfloor,\quad
 d_N=\frac{N}{\log(2+N)^\delta},\quad
 \gamma>\tfrac12,\quad\delta>\tfrac13,
\]
after taking \(s_N\ge1\) and ensuring \(s_N\le d_N\) on the tail. The actual susceptibility in (RP21) can allow other choices, but no improved upper exponent is assumed.

For each fixed \(z>0\) and each choice satisfying (RP21), convergence of \(\log M_N(z)\) is equivalent to existence of a finite real limit of
\[
 \int_{N_0}^N\mathfrak C_{R,z;s_R,d_R}\,\frac{dR}{R}.
 \tag{RP22}
\]
This follows by integrating (RP20); no differentiation of either moving window event is taken. Absolute integrability of this covariance would be sufficient, but is not proved.

As a normalization check, take \(a=1\) in (RP12). It gives
\[
 D_N(z)P_{\mathcal R_{N,z}}(\mathsf F_{I,d})
 =z^2E_{\Pi_{N,z}}[b_{u,s};\mathsf F_{u,d}]
 -\mathcal E_{N,z;s,d}(1).
\]
The remainder is nonnegative. The pair comparison observable vanishes in the zero-spectator sector, so its first possible contribution is order \(z^4\) after the external \(z^2\). This agrees with the original surplus series. It does not prove a scale-uniform Binder lower bound.

## 8. Order of limits and integrability of the records

Every finite calculation is first made on one finite connected free graph, with complete integer counts and a finitely supported source. The source variance is \(v_f\), not silently one, so the factor \(v_f\) in (RP12) is essential.

For the prescribed model at a fixed real \(N,z,s,d\), retain the original coefficient \(V_N^{-1/2}\) and truncate \(f_N\) to a finite support. Take free-box volume exhaustion first with that source cutoff fixed. All finite source partitions converge to their strictly positive fixed-source spin limits. For a fixed source list, each component meeting its finitely many labels is almost surely finite under the two-current laws used here. Recording those components as fixed finite vertex sets gives cylinder events, including their zero crossing counts. Their limiting record masses sum to one. Finite-family truncation therefore proves convergence of bounded functions of the complete marked component record, and hence of \(K,\widehat K,M_B\) at each fixed list. The same argument works for the two pair-branch source sets.

For an additional test of the original exterior integer total, first take a cylinder test and combine it with those finite marked-component truncations. This passes the identities to cylinder tests at the fixed list and window. All the resulting positive measures have finite mass, since the source-order counts are bounded at a fixed list. Uniqueness of finite measures on the cylinder sigma algebra, followed by the monotone-class theorem, extends their equality to every bounded exterior-total test in the limiting laws. Component-record convergence alone is not asserted to imply finite-volume convergence of an arbitrary nonlocal exterior-total test.

Only then remove the finite source cutoff, still using the original \(V_N^{-1/2}\). The positive even and odd Taylor masses converge coefficientwise, their normalizers converge, and the limiting total masses agree with the full \(M_N\) and \(H_{N,u}\). Standard pairing gives finite moments of every fixed source-order power on bounded tilt intervals. At finite cutoff \(v_f\le1\); the uniform factorial majorants therefore apply before the cutoff is removed. In the complete pair construction the pair position law converges by its positive mass convergence, while the independent even spectator law has the same factorial tail bound.

Bounded \(b\) needs no uniform-in-source-cardinality current theorem. For the unbounded radial test, first truncate \(|a_N|\). The positive pair-switching formula bounds the root-position tail by
\[
 z^2\sum_{u,v}|a_N(u)|\mathbf1_{\{|u|>A\}}
       f_N(u)f_N(v)G(u-v),
\]
times a bounded complete even-series factor when needed. Gaussian summability makes this tend to zero. The original nonnegative selected weight is bounded by the connected-partner count; the same pairing bound handles its radial and order tails. For the nonroot correction, (RP14) is a finite positive majorant, and (RP15)–(RP18) give its integrability. These facts justify all signed sums by absolute majorants.

Centering is asserted only for the final full-source probability (RP3), with the exact \(V_N\) and exact derivative \(k_N\). At a source cutoff or a finite graph one keeps its actual variance and does not declare \(E_\Pi a_N=0\). The exact equality (RP17) is imposed after the stated limits. Thus no cutoff variance or theta alias has been absorbed into the final error.

All parameters \(N,z,s,d\) are fixed during these constructions. Only afterwards are the scale choices in (RP21) varied. The proof needs no growing-source no-infinite-component assertion, no infinite-strand switch, and no weak-continuity claim for a nonlocal event without the finite-component truncation.

## 9. What remains, and why a local marginal theorem does not close it

The residual quantity in (RP20) is now a covariance under one fully specified probability. Its first factor is centered under the exact linear pair position law. Its second factor is bounded, uses the actual even Taylor spectator law with denominator \(M_N(z)\), retains every occurrence, and reads the original total outside the selected root window on the far event. The selected-surplus law has not been replaced by an unweighted random mark.

A local current limit is not a bound for this covariance. The first factor depends on the macroscopic root position. The second depends on the root through its translated window, the moved pair-current source, and the relative positions of all spectator occurrences. Conditional independence of the pair and spectator currents at fixed sources does not make these two random variables independent.

A pair-current interior/exterior mixing theorem can control a covariance of a local current test with an exterior total test after integrating the common spectator. It does not directly control the source-position covariance in (RP20). Likewise, fixed-box root transport gives no estimate on the cumulative macroscopic position variation. Local slow variation is consistent with a nonconstant profile on the scale \(N\).

The boundedness and positive sign of \(b\) give no sign to its covariance with \(a_N\). The construction has not shown that \(b\) is monotone in the root radius. Its probability law also changes with \(N\), so no martingale or positive-operator contraction is supplied by (RP20). The precise next mathematical input is a signed Cauchy estimate for (RP22), or an integrable upper bound for its absolute value.

Even that input for this one Gaussian MGF family would not establish the full mixed-test field law. The separate fixed pure-power amplitude primitive, existence of the exponent in the required interval, persistent non-Gaussianity, scalar OS axioms for the final field, and smooth separated Möbius covariance remain unresolved.

## 10. Verification and collaboration

The identities were derived analytically from complete finite sums. No mathematical program, current-count truncation, graph enumeration, simulation, or numerical critical extrapolation was run. Source byte checks are metadata only. Only new scratch drafts and source copies were written; canonical research files and peer units were not changed.

Root requested a concrete all-order Palm route retaining the original \(H\) or \(W\) normalization, then requested this frozen full proof after the pair-position covariance and its nonroot error were reported. The radial branch derived (RP6)–(RP22). The peer inverse tilt and the earlier native even-source, centering, and near-selected deletion results retain their attribution above. Root completely read the initial freeze and reconstructed RP6–RP20, then requested the full-index remainder RP13a and the explicit restriction on the auxiliary partner index. The interaction branch independently checked the revised occurrence lift, both root-excluded switches with collisions, and the exact all-order normalization; it requested the cylinder-test and monotone-class precision now explicit in §8. Its separate written review is pending. These checks are independent mathematical reconstructions within the same research collaboration, not external certification.
