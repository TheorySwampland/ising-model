# The exponential-moment threshold of an original weighted current component on fixed-coupling paths

Ising 3.3.9, 2026-10-12 UTC. Mathematical author: /root/source_split_review. This is a new finite author candidate in scratch, pending a designated nonauthor review. The author's earlier SSG/TPA review role does not make this new manuscript an independent review.

## 1. Meaning and exact scope

The weighted size of an actual source-plus-vacuum current component can have an exponential tail on its original scale even when every edge coupling stays fixed. The family below satisfies every finite ALB source and rate assumption, including the exact equalities
\[
q_iF_i=w_i,\qquad \|\sqrt QG\sqrt Q\|_{\mathrm{op}}=1.
\]
Its unrescaled occupation \(S(C)=\sum_{i\in C}q_i\), under the original rooted law \(Q_0\), converges to a mean-one exponential random variable. For each fixed edge parameter \(t\in(0,1)\), the exact finite family obeys
\[
\begin{aligned}
E_{Q_0}e^{\lambda S}&\longrightarrow\frac1{1-\lambda}
&&(\lambda<1),\\
E_{Q_0}e^S&=\log(N+1)+O_t(1),\\
E_{Q_0}e^{\lambda S}&\asymp_{t,\lambda}(N+1)^{\lambda-1}
&&(\lambda>1),\\
E_{Q_0}S^m&\longrightarrow m!
&&(\text{each fixed integer }m\ge0).
\end{aligned}
\tag{WPT1}
\]
All laws, estimates, and the uniform integrability needed for these limits are proved below. The parameter \(N\) counts edges in a finite path. It is not the all-real spatial scale in the original three-dimensional problem.

Consequently, any proposed uniform exponential-moment bound over **all** ALB-admissible finite graphs, sources, rates, and active roots must use a parameter strictly below one. There is no such uniform bound at any \(\lambda\ge1\). If a uniform bound exists at \(0<\lambda<1\), its constant must be at least \((1-\lambda)^{-1}\); a universal upper bound for the \(m\)-th moment must have constant at least \(m!\).

These are a threshold obstruction and lower bounds on possible universal constants. This manuscript does **not** prove a universal \(m!\) upper bound or decide whether any fixed \(0<\lambda<1\) admits a uniform bound on the full finite-graph class. The fixed-path upper estimate used for uniform integrability has a constant depending on the fixed \(t\).

The object is ALB9's full physical \(Q_k\), without a likelihood or Gram tilt. In particular, no assertion about \(E_{\Pi_0}\mathfrak Z_{C,D}\), its shared-sign denominator, or its moving Hessian is deduced from WPT1. A rooted statement need not survive weighting roots and component pairs by the original Gram factor. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 2. A finite family satisfying every original condition

Fix once and for all
\[
0<t<1,\qquad J=\operatorname{arctanh}t,\qquad
p=t^2,\qquad c=\frac1{1-p}.
\tag{WPT2}
\]
For each integer \(N\ge1\), use the free zero-field Ising path with vertices \(0,1,\ldots,N\), coupling \(J\) on each edge \(\{i-1,i\}\), and no other edges. The finite couplings do not change with \(N\).

With the original physical spins, choose the full source
\[
X_N=\sum_{i=0}^Nw_i\sigma_i,\qquad
w_i=t^{N-i}>0,
\qquad G_{ij}=E_0\sigma_i\sigma_j=t^{|i-j|}.
\tag{WPT3}
\]
The correlation formula follows directly from the independent path bond variables \(\sigma_{i-1}\sigma_i\), whose mean is \(t\), and the independent fair initial spin. Every \(w_i\) is at most one; there is no diverging individual source weight hidden in this choice.

Set
\[
a_i=\sum_{d=0}^ip^d=\frac{1-p^{i+1}}{1-p},
\qquad d_i=N-i+a_i.
\]
Splitting the source sum into \(x\le i\) and \(x>i\) gives exactly
\[
F_i=(Gw)_i
=t^{N-i}\left[\sum_{d=0}^ip^d+(N-i)\right]
=w_i d_i.
\tag{WPT4}
\]
Indeed, the summand for \(x\le i\) is \(t^{N-i}p^{i-x}\), whereas every summand for \(x>i\) is \(t^{N-i}\). There are exactly \(N-i\) terms of the latter type. Define the rates, on all the same physical sites, by
\[
q_i=\frac{w_i}{F_i}=\frac1{d_i},
\qquad Q=\operatorname{diag}(q_0,\ldots,q_N).
\tag{WPT5}
\]
Thus \(q_i>0\), \(q_iF_i=w_i\) at every site, and \(q_i\le1\) because \(a_i\ge1\). No source weight or rate is changed after defining this family.

The required operator bound also holds exactly. Put
\[
A=\sqrt QG\sqrt Q,\qquad u=\sqrt QF.
\]
All coordinates of \(u\) are positive, and
\[
Au=\sqrt QGQF=\sqrt QGw=\sqrt QF=u.
\tag{WPT6}
\]
To check the upper norm bound without a hidden row-sum assumption, let \(z\) be any real vector. Symmetry and nonnegative entries of \(A\), followed by the elementary inequality
\[
2|z_i z_j|
\le z_i^2\frac{u_j}{u_i}+z_j^2\frac{u_i}{u_j},
\]
give
\[
\begin{aligned}
|z^{\mathsf T}Az|
&\le\sum_{i,j}A_{ij}|z_i z_j|\\
&\le \sum_i z_i^2\,\frac{\sum_jA_{ij}u_j}{u_i}
=\sum_i z_i^2.
\end{aligned}
\]
Thus the norm of the real symmetric matrix \(A\) is at most one. WPT6 supplies an eigenvalue equal to one, proving
\[
\boxed{\|A\|_{\mathrm{op}}=1.}
\tag{WPT7}
\]
The matrix is also a covariance congruence and hence positive semidefinite, as required for the original observer covariance; this does not assert a positive-semidefinite order for any deletion matrix.

The retained root is \(k=0\). It is active in ALB's sense:
\[
F_0=(N+1)t^N>0,\qquad q_0=\frac1{N+1}>0,
\qquad \sqrt{q_0}F_0>0.
\]
The fact that these quantities may become small with \(N\) does not remove this root from a statement quantified uniformly over all active finite roots.

For an entirely explicit fixed-coupling specialization one may take \(t=1/2\). Then \(J=\operatorname{arctanh}(1/2)\), \(p=1/4\), \(c=4/3\), and every \(w_i,q_i,G_{ij}\) in WPT3–WPT5 is rational. The argument uses the whole fixed interval \(0<t<1\), rather than a weak-coupling or strong-coupling endpoint limit.

## 3. The actual complete rooted component law

We now sample exactly the original ALB9 law \(Q_0\). First select the physical source endpoint \(x\) with probability \(w_xG_{x0}/F_0\). Then take independent currents on the same path with source sets \((\{x\}\triangle\{0\},\varnothing)\), using the individual integer-current weight \(\prod_eJ^{n_e}/n_e!\). The selected set is the **complete positive component** of the retained root \(0\) in their sum.

There is a uniform source prior:
\[
\boxed{\Pr\{X_{\mathrm{end}}=x\}
=\frac{t^{N-x}t^x}{(N+1)t^N}
=\frac1{N+1},\qquad 0\le x\le N.}
\tag{WPT8}
\]
The notation \(X_{\mathrm{end}}\) denotes an endpoint label, distinct from the spin source \(X_N\). The event \(X_{\mathrm{end}}=0\) has probability \(1/(N+1)\). In that event both parity source sets are empty, but the physical root \(0\) remains. It is not dropped from the experiment.

On a finite tree, the source parity determines the parity of each edge uniquely. This follows by summing the vertex parity constraint on either component obtained after cutting that edge. Given these edge parities, the integer counts are independent across edges, because the current weight is a product and there are no remaining parity constraints.

Conditional on \(X_{\mathrm{end}}=x\), every edge on \(0,\ldots,x\) has odd first-current count and is therefore occupied in the union. The second current is even on every edge. Beyond \(x\), both counts are even. For an individual even current edge,
\[
\Pr(n_e=0\mid n_e\text{ even})=\frac1{\cosh J}.
\]
The two even currents are independent, so their union occupies such an edge with probability
\[
1-\cosh(J)^{-2}=\tanh^2J=p.
\tag{WPT9}
\]
These outside-edge occupancies are independent across edges, conditional on the source endpoint. Thus the union component is an initial interval
\[
C=\{0,1,\ldots,L_N\},
\qquad
L_N\ \overset{\mathrm{law}}=\ \min(N,X_{\mathrm{end}}+R),
\tag{WPT10}
\]
where \(R\) is independent of the uniform \(X_{\mathrm{end}}\) and
\(\Pr(R=r)=(1-p)p^r\), \(r=0,1,\ldots\). This geometric variable is an auxiliary description of the exact finite distribution; it does not introduce physical edges beyond the finite path.

In particular, the law includes the vacuum enlargement beyond the forced source path. It is not the law of the source path alone or of a first-current component. Summing the possible endpoints gives
\[
\boxed{
\begin{aligned}
\Pr(L_N=\ell)&=\frac{1-p^{\ell+1}}{N+1},
&&0\le\ell<N,\\
\Pr(L_N=N)&=\frac{a_N}{N+1}.
\end{aligned}}
\tag{WPT11}
\]
For \(\ell<N\), the sum is
\((N+1)^{-1}(1-p)\sum_{x=0}^{\ell}p^{\ell-x}\).
For \(\ell=N\), it is
\((N+1)^{-1}\sum_{x=0}^Np^{N-x}\).
These calculations establish the two formulas and their total normalization directly.

The corresponding survival law is
\[
\boxed{\Pr(L_N\ge i)=\frac{N-i+a_i}{N+1}=\frac{d_i}{N+1},
\qquad 0\le i\le N.}
\tag{WPT12}
\]
It also follows by summing the source endpoints \(x\ge i\), which reach \(i\) automatically, and the endpoints \(x<i\), which need \(i-x\) occupied even-current edges.

## 4. Harmonic occupation bounds and the already known low moments

Write the deterministic occupation of the initial interval through \(\ell\) as
\[
s_N(\ell)=\sum_{i=0}^{\ell}\frac1{N-i+a_i},
\qquad S_N=S(C)=s_N(L_N).
\tag{WPT13}
\]
This is the original sum of the original rates; no additional normalization of \(S_N\) is made.

Since \(1\le a_i\le c\), putting \(r=N-\ell\) gives
\[
\sum_{j=r}^{N}\frac1{j+c}
\le s_N(N-r)
\le\sum_{j=r}^{N}\frac1{j+1}
=H_{N+1}-H_r,
\qquad 0\le r\le N,
\tag{WPT14}
\]
where \(H_0=0\). For \(r\ge1\), the usual integral comparisons for a decreasing reciprocal function imply
\[
\boxed{
\log\frac{N+1+c}{r+c}
\le s_N(N-r)
\le\log\frac{N+1}{r}.}
\tag{WPT15}
\]
For \(r=0\), we retain the separate bounds
\[
\boxed{
\log\frac{N+1+c}{c}
\le s_N(N)
\le H_{N+1}
\le1+\log(N+1).}
\tag{WPT16}
\]
The lower integral in WPT15–WPT16 is over \([r,N+1]\) for \(1/(x+c)\). The upper integral in WPT15 is over \([r,N+1]\) for \(1/x\). The latter is only used for \(r\ge1\); no singular endpoint is concealed.

For comparison with the adopted DG5/CR4 consequences, the finite path law gives
\[
E S_N
=\sum_{i=0}^N\frac1{d_i}\frac{d_i}{N+1}=1.
\tag{WPT17}
\]
Likewise, keeping every repeated index in the square and using WPT12,
\[
\begin{aligned}
E S_N^2
&=\frac1{N+1}\left[\sum_{i=0}^Nq_i+
                   2\sum_{i=0}^N(N-i)q_i\right]\\
&=2-\frac1{N+1}\sum_{i=0}^N(2a_i-1)q_i.
\end{aligned}
\tag{WPT18}
\]
Consequently \(E S_N^2<2\), and
\[
0<2-E S_N^2
\le\frac{(2c-1)H_{N+1}}{N+1}\longrightarrow0.
\]
The universal first and second upper bounds \(1,2\) are not claimed as new results here. DG5 gives the rooted one-point formula \(Q_k(i\in C)=G_{ki}F_i/F_k\), and the complete finite CR4 argument gives the two rooted chain terms before averaging both source endpoints. Summing them with \(q_iF_i\le w_i\) yields the known upper bounds. WPT17–WPT18 verify the exact finite example and show that those constants cannot be improved.

An inadmissible total-rate shortcut would erase the example: WPT16 shows that
\(\sum_{i=0}^Nq_i=s_N(N)\) grows like \(\log(N+1)\), while WPT7 remains exactly one.

## 5. Convergence of the unrescaled occupation

To prove the limit directly, let \(U\) be uniform on \([0,1)\) and let the almost surely finite geometric \(R\) of WPT10 be independent of it. On this common auxiliary probability space set
\[
X_{\mathrm{end},N}=\lfloor(N+1)U\rfloor,\qquad
L_N=\min(N,X_{\mathrm{end},N}+R).
\tag{WPT19}
\]
For every \(N\), this is exactly the law in WPT8–WPT10. Almost surely \(U<1\) and \(R<\infty\), so
\[
\frac{L_N}{N}\longrightarrow U,\qquad
\frac{N-L_N}{N}\longrightarrow1-U>0.
\]
In particular, \(N-L_N\ge1\) eventually, almost surely. Apply both sides of WPT15 to this random \(r=N-L_N\). Their limits coincide, and therefore
\[
\boxed{S_N\longrightarrow Y:=-\log(1-U)
\quad\text{almost surely in this coupling}.}
\tag{WPT20}
\]
For \(y\ge0\), \(\Pr(Y>y)=e^{-y}\). Thus \(Y\) has the mean-one exponential law and \(S_N\) converges to that law under its original finite current distribution. This coupling proves convergence of real random variables; it is not a claim that the finite current configurations themselves have an infinite-volume coupling or limit.

## 6. Actual uniform integrability and all fixed moments

Fix \(0<\theta<1\) and write \(M_N(\theta)=E e^{\theta S_N}\). In WPT11, put \(r=N-\ell\). For \(1\le r\le N\) the mass is at most \(1/(N+1)\), while the terminal atom has mass at most \(c/(N+1)\). WPT15–WPT16 give the finite estimate
\[
\begin{aligned}
M_N(\theta)
&\le (N+1)^{\theta-1}\sum_{r=1}^{N}r^{-\theta}
     +ce^\theta(N+1)^{\theta-1}\\
&\le\frac1{1-\theta}+ce^\theta=:K_{t,\theta}<\infty,
\qquad N\ge1.
\end{aligned}
\tag{WPT21}
\]
For the second line, use
\(\sum_{r=1}^Nr^{-\theta}\le\int_0^Nx^{-\theta}\,dx
=N^{1-\theta}/(1-\theta)\).
This integral is finite precisely because \(\theta<1\). All constants in WPT21 are independent of \(N\), with the fixed edge parameter recorded through \(c=(1-t^2)^{-1}\).

This bound pays the relevant uniform integrability rather than inferring it from convergence in distribution. For each fixed real \(m>0\),
\[
\sup_N E\left[S_N^m\mathbf1_{\{S_N>B\}}\right]
\le K_{t,\theta}\sup_{x>B}\bigl(x^m e^{-\theta x}\bigr)
\longrightarrow0\qquad(B\to\infty).
\]
Consequently WPT20 and truncation of the continuous function \(x^m\) yield
\[
\boxed{
E S_N^m\longrightarrow E Y^m
=\int_0^\infty x^m e^{-x}\,dx
=\Gamma(m+1).}
\tag{WPT22}
\]
For positive integers \(m\), integration by parts gives \(m!\); for \(m=0\), both moments are identically one.

For an exponential moment at \(0<\lambda<1\), choose \(\theta\) strictly between \(\lambda\) and one. Then
\[
\sup_NE\left[e^{\lambda S_N}\mathbf1_{\{S_N>B\}}\right]
\le e^{-(\theta-\lambda)B}K_{t,\theta}\longrightarrow0.
\]
Together with WPT20 this proves
\[
\boxed{
M_N(\lambda)\longrightarrow E e^{\lambda Y}
=\frac1{1-\lambda},\qquad 0<\lambda<1.}
\tag{WPT23}
\]
For \(\lambda\le0\), the function \(e^{\lambda x}\) is bounded on \(x\ge0\), so the same limiting formula follows directly, with \(M_N(0)=1\). No differentiation of an MGF inequality, exchange of an unbounded Taylor series, or formal inference of higher moments from weak convergence is used.

## 7. The exact divergence threshold

### The endpoint \(\lambda=1\)

WPT11 and the upper sides of WPT15–WPT16 give
\[
M_N(1)\le H_N+ce\le\log(N+1)+1+ce.
\tag{WPT24}
\]
For a matching logarithmic lower bound, retain only the \(r\ge1\) terms and use the lower side of WPT15:
\[
M_N(1)\ge
\frac{N+1+c}{N+1}\sum_{r=1}^{N}
       \frac{1-p^{N-r+1}}{r+c}.
\]
The sum is nonnegative and the prefactor is at least one. Moreover,
\[
\sum_{r=1}^N\frac1{r+c}
\ge\log\frac{N+1+c}{1+c},\qquad
\sum_{r=1}^N\frac{p^{N-r+1}}{r+c}
\le\frac1{1+c}\sum_{j=1}^{N}p^j
\le\frac{cp}{1+c}.
\]
It follows that
\[
\boxed{
\log\frac{N+1+c}{1+c}-\frac{cp}{1+c}
\le M_N(1)
\le\log(N+1)+1+ce.}
\tag{WPT25}
\]
In particular,
\[
\boxed{M_N(1)=\log(N+1)+O_t(1),\qquad
\frac{M_N(1)}{\log(N+1)}\longrightarrow1.}
\tag{WPT26}
\]
This proves divergence at the endpoint by finite estimates. Weak convergence to an exponential law alone would not establish this quantitative statement.

### Every \(\lambda>1\)

The terminal atom already supplies a power lower bound. Since \(a_N\ge1\), WPT11 and WPT16 imply
\[
M_N(\lambda)
\ge\frac1{N+1}\left(\frac{N+1+c}{c}\right)^\lambda
\ge c^{-\lambda}(N+1)^{\lambda-1}.
\]
The corresponding finite upper estimate is
\[
\begin{aligned}
M_N(\lambda)
&\le(N+1)^{\lambda-1}
\left[\sum_{r=1}^{N}r^{-\lambda}+ce^\lambda\right]\\
&\le(N+1)^{\lambda-1}
\left[1+\frac1{\lambda-1}+ce^\lambda\right].
\end{aligned}
\]
Here \(\sum_{r=1}^{N}r^{-\lambda}\le1+\int_1^\infty x^{-\lambda}dx\). Thus
\[
\boxed{
c^{-\lambda}(N+1)^{\lambda-1}
\le M_N(\lambda)
\le\left[1+\frac1{\lambda-1}+ce^\lambda\right]
(N+1)^{\lambda-1},\qquad\lambda>1.}
\tag{WPT27}
\]
Every expectation remains finite for each finite \(N\). The failure is exactly failure of a uniform constant as the finite graph, original source, and adapted rates vary through this family.

## 8. What this excludes on the full finite-graph class

Let \(\mathcal A\) be the class of finite loopless zero-field pair ferromagnets, nonnegative full sources, rates satisfying \(q_iF_i\le w_i\), and active physical roots, with the additional original bound \(\|\sqrt QG\sqrt Q\|_{\mathrm{op}}\le1\). The law at every element of this class is the complete ALB9 source-plus-vacuum law. Fixing even the single value \(t=1/2\), WPT3–WPT7 place every member of the path family in \(\mathcal A\). WPT25 and WPT27 prove
\[
\boxed{
\sup_{\mathcal A}E_{Q_k}e^{\lambda S(C)}=\infty
\quad\text{for every }\lambda\ge1.}
\tag{WPT28}
\]
For the range which is not excluded, WPT22–WPT23 imply the necessary lower bounds
\[
\boxed{
\sup_{\mathcal A}E_{Q_k}S(C)^m\ge\Gamma(m+1)
\quad(m>0),\qquad
\sup_{\mathcal A}E_{Q_k}e^{\lambda S(C)}
\ge\frac1{1-\lambda}
\quad(0<\lambda<1).}
\tag{WPT29}
\]
These inequalities do not assert that the displayed suprema in WPT29 are finite or equal to the right sides.

The sharpness terminology in this note refers to the exponent-one obstruction supplied by an exact family and to these necessary lower constants. A universal subunit-parameter exponential upper bound has not been proved. In particular, the observation that all moments of the example approach \(m!\) does not validate the unproved general multi-point Hamiltonian-chain estimate discussed in the source record below.

## 9. Actual source reading, formation, and program scope

### Read sources and limited adoption

The following immutable ALB reference copies in peer_alb_reference/ were freshly read in their entirety before use. Main outputs covered LF 1–180, 181–360, and 361–493; review outputs covered LF 1–110, 111–210, and 211–297; the 58-LF acceptance was one complete output. None of these displays had an unread truncated middle.

| Object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| actual-magnitude-leaf-bridge.md | 28,662 / 493 | b4400e54db9bed08ecfa766231e6488c273d8264ae899311c7a035834e33d169 | 3f4efc6588e650fe86d9045d9a61c4f114cc09f0 |
| review-actual-magnitude-leaf-bridge.md | 32,903 / 297 | ad49bd29128c0070c8503e32da5e28fd0f1272ffbfb34557450d5cd1373d48f0 | d5297b8af1d29678f74aa3f7d76c14fdbf9846ad |
| batch46-alb-author-acceptance.md | 10,434 / 58 | 32a808246e34e52f23d325a8c6c74bd8968b1512e8504643a619835cde6b98cd | cde7a61ce498c955576af8161b2184b99620b412 |

ALB's mathematical author is /root/advance_actual_average; its designated nonauthor reviewer is /root/review_sixth_curvature, followed by that author's actual acceptance. This manuscript adopts the exact original finite model and complete rooted component contract of ALB1/ALB9. It does not import an ALB posterior-pair estimate, an unproved annealed normalization bound, or an unread RP/AC ancestor as a new proof premise. ALB's other identities were fully read for scope, but are not needed for the finite path proof.

Own accepted material was checked to avoid presenting an existing occupation estimate as new:

| Own work object | Actual reading in this task | SHA256 / Git blob |
|---|---|---|
| deletion-geometry.md | Sections 1–2, including all of DG5's finite coloring proof, plus section 8; displayed LF 1–119 and 376–414 | fe1b25afb57a59fbc2b7762742fbbfd199d15e9a566b7ecc82315dd887cb2c7b / 6588e76bc55a0061e3d1ac96c1085ee57b11a698 |
| complement-response.md | Entire finite-law and CR4 component reconstruction, followed by the arbitrary-weight second moment and CR8–CR9; displayed LF 1–215 | 6dbc7c9566b781ab212a49726c0a44774075c33ec5a6392989eac793523f32f0 / e2b41cef0960af10d93c5560c8de8d2f83509f8d |
| current-overlap.md | Complete 238-LF manuscript | b36c1f13ad91b72f30bd2d6a603803c230929b299072400a975c45462abd4a14 / 2a39967fcbdedaebbd4f9980b56d8ae45b0037d0 |

The own one- and two-point estimates are credited in section 4, rather than counted as new general bounds. The path parity argument and the complete interval law are supplied independently in section 3. Earlier broad searches of work filenames and text are navigation only; some of those search outputs were truncated and are not represented as complete readings.

A fresh primary-source browser check read the discussion of Proposition A.3 and the complete Appendix A.2 text in Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), printed pages 50–51. Its A.10/A.11 state the one-point identity and two-point chain bound; the subsequent discussion explicitly leaves the higher-step extension beyond that proof. This is a limitation and research-direction record, not a new theorem premise of WPT1–WPT29. The new web searches were not an exhaustive literature review, and no unread search hit is adopted.

### True formation identity

Root /root assigned the original \(Q_k\) occupation question, fixed its allowed assumptions, and requested a frozen exact-path candidate after receiving this author's mathematical synopsis. Root did not supply the path source profile, the component law, the harmonic estimates, or any proof step. Root's later request to verify finite conditions and actual uniform integrability is an audit-scope request after formation, not mathematical authorship.

The path construction and WPT1–WPT29 were formed by /root/source_split_review. No subordinate agent participated in this construction. The earlier tpa_algebra_check helper belongs to the completed TPA review only. A separate colleague /root/repeated_sector_bounds sent an evolving per-pair likelihood-mass obstruction for coordination; that law and those calculations are not used in this manuscript. Root later sent a pointer to a different unit's current-certificate exponential-tail work for future exploration. That file has not been opened or adopted before this candidate's freeze.

This author read the applicable repository AGENTS, own ENTRY, and original problem/input instructions earlier in the same continuing task; the accepted repository AGENTS blob was 0f0b092d419aeb62b1cccce22a8c66929b38e05a. AGENTS2.md was not read. The present work writes only new scratch files. No frozen source, prior candidate/review/reception, own snapshot, sibling unit, or remote object is changed.

### Exploratory computation, with no proof role

Before deriving the path family, the author wrote and ran weighted_occupation_probe.py through uv. It deterministically enumerated the 1,024 simple graphs on five labeled vertices with every present edge having \(\tanh J=0.4\), four strictly positive source profiles, and all five roots: 20,480 rooted source cases. The program resummed the current components through induced spin partition functions and complete-component subtraction; it did not truncate current counts or sample currents. Floating arithmetic was used only for navigation, and no strict inequality or uniform theorem in this manuscript is certified by that scan.

The largest recorded test values came from paths and suggested examining longer paths with inhomogeneous source weights. Every subsequently claimed result here has the complete analytic proof above, independent of the floating output. The scan was not rerun as a publication gate or described as an independent proof. No Monte Carlo simulation, critical exponent fit, numerical \(\beta_c\), received program, or external implementation was executed. Administrative identity checks also used uv. The present research task explicitly allows necessary mathematical programs; it does not create or cite a general repository prohibition.

## 10. Remaining boundary

The theorem supplies an exact obstruction at every exponential parameter \(\lambda\ge1\), together with the unrescaled exponential limiting law and the necessary \(m!\) moment constants. Existence of a uniform exponential moment at any fixed \(0<\lambda<1\), or a different useful uniform higher-tail theorem on all admissible finite graphs, remains open here.

No total-rate assumption, first-current substitution, changed source pairing, FK replacement, current-support FKG, or deletion-matrix positive-semidefinite order enters the proof. All sources, rates, physical indices, and the complete component are retained at each finite \(N\).

The path family lies within the finite ferromagnetic class in the local question. It is not the prescribed critical three-dimensional free cube with its fixed smooth source and pure-power scaling normalization. No positive non-Gaussian amplitude, general original Gram payment, posterior fourth-tensor upper estimate, full real-mesh field or moment limit, OS/clustering completion, separated smooth kernel, or Möbius/SCT covariance is established or contradicted by this example.

At author freeze, this manuscript has zero new independent review votes. A later complete nonauthor review and actual author reception must bind its exact frozen bytes; neither this source record nor the author's analytic checks substitutes for that process.
