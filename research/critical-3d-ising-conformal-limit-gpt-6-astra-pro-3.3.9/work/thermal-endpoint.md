# Thermal endpoint from the critical susceptibility window

Date: 2026-10-12 UTC. Ising 3.3.9, batch 14. Author: root (Lacia). The three governing unit files and the current repository guide were read in full. The complete original problem remains open.

The [thermal mass input](thermal-mass-input.md) controls the lower edge of the actual subcritical transfer spectrum. This note upgrades its already proved finite-scale estimate to the **whole susceptibility-weighted spectral probability and the actual spatial endpoint law**. The estimate has no critical power-law or Gaussian-limit premise. Strict improvements at a specified thermal scale retain their explicit critical susceptibility premise.

The new peer [susceptibility escape note](https://github.com/TheorySwampland/ising-model/blob/e7ac6a699f3cf6bf3d5c5ded392327cae8baad10/research/critical-3d-ising-conformal-limit-3/work/native-spectral-response.md) prompted this question. Its unconditional square-root-scale conclusion uses its longer plane-to-bulk, Coulomb-residue and positive-amplitude thermal-window chain. That entire chain is not a premise here. The quantitative theorem below uses the independently reviewed [TMI16 and TMI14](thermal-mass-input.md), with their original-model hypotheses, and a direct positive-kernel argument.

## 1. Model and finite-scale statement

At zero magnetic field let
\[
G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta^{\mathrm f},
\qquad
\chi_\beta=\sum_{x\in\mathbb Z^3}G_\beta(x),
\qquad
\varepsilon=\beta_c-\beta,
\]
for the original unit-coupling nearest-neighbor model. Throughout
\[
\beta_c/2\le\beta<\beta_c,\quad N\ge1\ \hbox{real},\qquad
\chi_N^c=\sum_{|x|_\infty\le N}G_{\beta_c}(x),\qquad
\lambda_N=2(1-\cos(1/N)).
\tag{TE1}
\]
The spatial cutoff takes its integer part; the argument in \(\lambda_N\) retains the real scale. There is a model constant \(C_*\) from TMI16 such that
\[
S_\beta(\lambda_N)\le C_*\chi_N^c,\qquad
\chi_\beta^{-1}\le6\varepsilon,
\qquad
a_{\beta,N}:=6C_*\varepsilon\chi_N^c.
\tag{TE2}
\]
Here \(S_\beta(2(1-\cos k))=g_\beta(k,0,0)\) is the actual, absolutely convergent subcritical Fourier axis value. The coefficient six uses one copy of every undirected bond in the Hamiltonian exponent \(\beta\sum_{\{x,y\}}\sigma_x\sigma_y\).

Let the actual susceptibility endpoint be
\[
\mathbb P_\beta(X_\beta=x)=G_\beta(x)/\chi_\beta.
\tag{TE3}
\]
This is a probability on the original lattice. It is not a probability sampled from a deformed magnetic or Gaussian law.

**Theorem.** There is an actual susceptibility-weighted spectral probability \(\pi_\beta\) on \((0,\infty]\), defined in Section 2, such that, for every \(c>0\),
\[
\boxed{\quad
\pi_\beta([c\lambda_N,\infty])
\le(1+c^{-1})\,a_{\beta,N}.
\quad}
\tag{TE4}
\]
Bounds above one may of course be replaced by one. For every \(R\ge0\), every coordinate \(j=1,2,3\), and \(L=\lfloor R\rfloor\),
\[
\boxed{\quad
\mathbb P_\beta(|(X_\beta)_j|\le R)
\le
\left[
\left(1+\frac{(2L+1)^2\lambda_N}{4}\right)
a_{\beta,N}
\right]^{1/2}.
\quad}
\tag{TE5}
\]
All constants and all limits refer to the original homogeneous subcritical family.

A useful quantitative consequence has a fixed positive probability. Whenever \(a_{\beta,N}\le1/256\), put
\[
R_{\beta,N}=\frac{N}{16\sqrt{a_{\beta,N}}}.
\]
Then
\[
\boxed{\quad
\mathbb P_\beta\!\left(
\min_{j=1,2,3}|(X_\beta)_j|>R_{\beta,N}
\right)\ge\frac58.
\quad}
\tag{TE6}
\]
Thus a positive fraction of the complete susceptibility endpoint law, in every coordinate simultaneously, reaches the same enhanced length \(N/\sqrt{\varepsilon\chi_N^c}\) that previously bounded only the exponential correlation length. No assertion about an atom at the bottom of the spectrum is needed.

## 2. Actual spectral probability and its atom at infinity

The positive-transfer construction in [TMI8–TMI11](thermal-mass-input.md#2-positive-transfer-with-the-correct-total-mass), with the exact equal-layer covariance as total mass, gives
\[
c_\beta(n):=\sum_{z\in\mathbb Z^2}G_\beta(n,z)
=\int_{[0,1)}r^{|n|}\,\mu_\beta(dr),
\tag{TE7}
\]
at each fixed subcritical \(\beta\). In fact the support lies below \(e^{-m_\beta}<1\). This support improvement is available but is not used in the probability estimates below. Subcritical summability justifies all sums, including \(n=0\).

Set \(b_\beta=\mu_\beta\{0\}\). For \(r>0\) let
\[
t=\frac{(1-r)^2}{r},
\qquad
\nu_\beta=\hbox{pushforward of }
\frac{1-r^2}{r}\,\mu_\beta(dr).
\]
Then
\[
S_\beta(\lambda)=b_\beta+\int_{(0,\infty)}
\frac{\nu_\beta(dt)}{t+\lambda},
\qquad
\chi_\beta=b_\beta+\int\frac{\nu_\beta(dt)}{t}.
\tag{TE8}
\]
No unweighted finite-mass claim about \(\nu_\beta\) is necessary.

Define
\[
\boxed{\quad
\pi_\beta(dt)=
\frac{\nu_\beta(dt)}{t\chi_\beta}
+\frac{b_\beta}{\chi_\beta}\delta_\infty(dt).
\quad}
\tag{TE9}
\]
At infinity take \(t/(t+\lambda)=1\). Equation (TE8) proves that this is a probability and that
\[
\frac{S_\beta(\lambda)}{\chi_\beta}
=\int_{(0,\infty]}\frac{t}{t+\lambda}\,\pi_\beta(dt).
\tag{TE10}
\]
The atom at infinity records the zero-step transfer contribution. Dropping it would change both the normalization and the spatial law at coordinate zero.

Combining (TE2) and (TE10) at \(\lambda_N\) yields
\[
0\le
\int\frac{t}{t+\lambda_N}\,\pi_\beta(dt)
\le a_{\beta,N}.
\tag{TE11}
\]
For \(t\ge c\lambda_N\), the integrand is at least \(c/(c+1)\). This proves (TE4), including the possible atom at infinity. No nearcritical uniform pole residue or differentiability of a moving pole has entered.

More generally, if \(a_{\beta,N}<q<1\), then
\[
\boxed{\quad
\pi_\beta\!\left(
\left[\frac{a_{\beta,N}\lambda_N}{q-a_{\beta,N}},\infty\right]
\right)\le q.
\quad}
\tag{TE12}
\]
Indeed substitute \(c=a_{\beta,N}/(q-a_{\beta,N})\) in (TE4). This places any fixed fraction \(1-q\) of the susceptibility weight below a multiple of \(a_{\beta,N}\lambda_N\). It does not give a lower bound on where that weight lies, or identify a unique rescaled spectral profile.

## 3. Coordinate endpoint as a mixture of geometric laws

The same probability has a direct spatial interpretation. Before pushing forward in (TE9), its weight at \(r\in(0,1)\) is
\[
\frac{1+r}{1-r}\frac{\mu_\beta(dr)}{\chi_\beta}.
\]
Given this \(r\), the coordinate endpoint has the normalized two-sided geometric law
\[
p_r(n)=\frac{1-r}{1+r}r^{|n|},\qquad n\in\mathbb Z.
\tag{TE13}
\]
At \(r=0\), take \(p_0=\delta_0\). Summing (TE7) over transverse sites and dividing by \(\chi_\beta\) shows that this mixture is exactly the marginal law of \((X_\beta)_1\). Cubic symmetry gives the same representation for each coordinate. No independence between the three coordinates is claimed.

For \(L\ge0\) integer, the conditional probability of the interval \([-L,L]\) is
\[
H_L(t)
=\frac{1-r}{1+r}\left(1+2\sum_{n=1}^Lr^n\right)
=1-\frac{2r^{L+1}}{1+r}.
\tag{TE14}
\]
At \(t=\infty\), set \(H_L=1\). Since
\[
\frac{1-r}{1+r}=\sqrt{\frac{t}{t+4}},
\]
one has
\[
0\le H_L(t)\le
\min\left\{1,\frac{2L+1}{2}\sqrt t\right\}.
\tag{TE15}
\]
The bound also has its limiting interpretation at infinity.

For \(A\ge0,\lambda>0,t>0\), the elementary inequality
\[
\min\{1,A^2t\}
\le(1+A^2\lambda)\frac{t}{t+\lambda}
\tag{TE16}
\]
follows by splitting at \(A^2t=1\). In the first case the difference after clearing denominators is proportional to \(1-A^2t\); in the second the right side is at least one. It also holds at infinity. Taking \(A=(2L+1)/2\), Cauchy–Schwarz for the probability \(\pi_\beta\) gives
\[
\begin{aligned}
\mathbb P_\beta(|(X_\beta)_j|\le R)^2
&=\left(\int H_L(t)\,\pi_\beta(dt)\right)^2\\
&\le\int H_L(t)^2\,\pi_\beta(dt)\\
&\le\left(1+\frac{(2L+1)^2\lambda_N}{4}\right)
\int\frac{t}{t+\lambda_N}\,\pi_\beta(dt).
\end{aligned}
\tag{TE17}
\]
Equation (TE11) proves (TE5). The argument pays the mixture normalization before using Cauchy–Schwarz.

To prove (TE6), the stated smallness gives \(R_{\beta,N}\ge N\ge1\). Using \(\lambda_N\le N^{-2}\) and \(L\le R_{\beta,N}\),
\[
1+\frac{(2L+1)^2\lambda_N}{4}
\le1+\left(\frac{R_{\beta,N}}N+\frac12\right)^2
\le\frac{13}{4}\left(\frac{R_{\beta,N}}N\right)^2.
\]
Each coordinate slab therefore has probability at most
\[
\frac{\sqrt{13}}{32}<\frac18.
\]
A union bound over three coordinate slabs proves (TE6). The exterior event concerns the actual joint endpoint law, despite the separate one-coordinate representations.

For comparison, positivity and GKS alone give the stronger small-box estimate
\[
\mathbb P_\beta(|X_\beta|_\infty\le R)
\le\frac{\chi_R^c}{\chi_\beta}
\le6\varepsilon\chi_R^c.
\tag{TE18}
\]
It has a different geometry: (TE5) sums over the entire transverse plane and still excludes a narrow slab. The extra spectral step is needed for that statement, not for the elementary finite-box estimate.

## 4. Moment and quantile length

For \(p>0\) and \(q\in(0,1)\), define
\[
\xi_p(\beta)=
\left(\frac1{\chi_\beta}\sum_x|x|_2^pG_\beta(x)\right)^{1/p},
\qquad
\ell_q(\beta)=\inf\left\{R\ge0:
\sum_{|x|_2\le R}G_\beta(x)\ge q\chi_\beta\right\}.
\tag{TE19}
\]
Subcritical exponential decay makes each moment finite and the quantile finite. There is no requirement that \(p\) be an integer or at least one.

Equation (TE6) gives, when \(a_{\beta,N}\le1/256\),
\[
\boxed{\quad
\xi_p(\beta)\ge
\left(\frac58\right)^{1/p}\frac{N}{16\sqrt{a_{\beta,N}}}.
\quad}
\tag{TE20}
\]
The same bound holds with \(|x_j|\) in the moment definition, since the event in (TE6) forces every coordinate to exceed the stated radius.

A direct quantile estimate holds at every fixed \(q\). If \(a_{\beta,N}\le q^2/16\), let \(R=qN/(4\sqrt{a_{\beta,N}})\ge N\). Equation (TE5) and the preceding elementary bound give
\[
\mathbb P_\beta(|X_\beta|_2\le R)
\le\mathbb P_\beta(|(X_\beta)_1|\le R)
\le\frac{\sqrt{13}}8q<q.
\]
Therefore
\[
\boxed{\quad
\ell_q(\beta)\ge
\frac{qN}{4\sqrt{a_{\beta,N}}}
\quad(a_{\beta,N}\le q^2/16).
\quad}
\tag{TE21}
\]
The non-strict lower bound avoids any irrelevant convention about a lattice jump at the quantile radius.

For any real scales \(N_\beta\ge1\) satisfying
\[
(\beta_c-\beta)\chi_{N_\beta}^c\longrightarrow0,
\]
(TE4)–(TE5), or the quantitative estimates above, imply
\[
\frac{t}{\lambda_{N_\beta}}\longrightarrow0
\quad\hbox{in }\pi_\beta\hbox{-probability},
\qquad
\frac{\min_j|(X_\beta)_j|}{N_\beta}\longrightarrow\infty
\quad\hbox{in probability},
\]
\[
\frac{\xi_p(\beta)}{N_\beta}\longrightarrow\infty,
\qquad
\frac{\ell_q(\beta)}{N_\beta}\longrightarrow\infty.
\tag{TE22}
\]
For the spatial probability statement apply (TE5) with \(R=\rho N_\beta\), for each fixed \(\rho>0\), and take a union bound. The moment and quantile estimates apply eventually for every fixed \(p,q\). These are statements about the whole susceptibility weight, not just about the slowest mode.

## 5. What remains conditional at the square-root scale

If the additional critical assertion
\[
\chi_N^c=o(N^2)
\tag{TE23}
\]
holds, set \(N_\beta=\varepsilon^{-1/2}\). Then \(a_{\beta,N_\beta}\to0\) and (TE22) gives
\[
t/\varepsilon\to0\ \hbox{in }\pi_\beta\hbox{-probability},\qquad
\sqrt\varepsilon\,\min_j|(X_\beta)_j|\to\infty
\ \hbox{in probability},
\]
\[
\sqrt\varepsilon\,\xi_p(\beta)\to\infty,\qquad
\sqrt\varepsilon\,\ell_q(\beta)\to\infty.
\tag{TE24}
\]
Here \(\lambda_{\varepsilon^{-1/2}}/\varepsilon\to1\). The hypothesis (TE23) is not proved in this note.

If instead \(\chi_N^c\le B N^s\) eventually for some \(s>0\), choose
\[
N=(\eta/(6C_*B\varepsilon))^{1/s},
\]
where \(\eta>0\) is a sufficiently small fixed constant. Then \(a_{\beta,N}\le\eta\). Choosing \(\eta\le1/256\) for moments, or \(\eta\le q^2/16\) for a given quantile, yields
\[
\xi_p(\beta)\ge c_{B,s,p}\varepsilon^{-1/s},
\qquad
\ell_q(\beta)\ge c_{B,s,q}\varepsilon^{-1/s}.
\tag{TE25}
\]
Equation (TE12) likewise puts any prescribed fraction of \(\pi_\beta\) below a constant multiple of \(\varepsilon^{2/s}\). This extends the exponential-length consequence of TMI6 to every positive moment and every fixed positive susceptibility quantile. It does not establish a thermal exponent limit.

In particular the bounded pure-power second moment of one fixed nonzero \(f\in C_c^\infty\), \(f\ge0\), in the original normalization \(cN^{\Delta-3}\sum_xf(x/N)\sigma_x\) implies
\(\chi_N^c\le B N^{3-2\Delta}\) by [TMI23](thermal-mass-input.md#7-the-exact-fixed-probe-implication-for-the-original-problem). Hence every candidate solution of the full target with \(\Delta\in(1/2,1)\) must satisfy (TE25) with \(s=3-2\Delta\). This is a necessary condition on that candidate, not a proof of its bounded second moment or its existence.

## 6. Magnetic interpretation and the missing positive amplitude

The window \(\varepsilon\chi_N^c\ll1\) now has a probability meaning: the full subcritical susceptibility is mainly carried by endpoints well outside a scale \(N\) and by correspondingly soft spectral weight. It does not mean that the subcritical zero-field susceptibility is comparable to the critical truncated susceptibility. In fact the already proved inequality gives
\[
\frac{\chi_\beta}{\chi_N^c}
\ge\frac1{6\varepsilon\chi_N^c}\longrightarrow\infty
\quad\hbox{if }\varepsilon\chi_N^c\to0.
\tag{TE26}
\]
This observation is relevant to the [nearcritical magnetic comparison](magnetic-upper-input.md): replacing its required positive-field response by the zero-field linear susceptibility moves in the wrong quantitative direction. A useful transfer needs an independent nonlinear suppression at the actual positive field. Neither spectral escape nor a long two-point endpoint itself supplies that suppression.

Likewise (TE6) does not lower-bound the chance of additional odd sources in a critical magnetic current component. Its law is the original subcritical two-point endpoint law, with normalization \(\chi_\beta\). The fixed critical probe uses its own variance and a different marked-current law. Equating them would discard the source, temperature and normalization differences.

There is no regular variation premise in (TE4)–(TE22), and no uniform pole-residue premise anywhere. There is also no positive original fourth-defect lower bound, no Lee–Yang zero at a uniformly bounded normalized location, no fixed critical exponent or amplitude, and no proof of the complete field or conformal target.

## 7. Source and verification boundary

The adopted analytic input is the already complete and designated-reviewed [TMI proof](thermal-mass-input.md) and its [review](thermal-mass-input-review.md). Root reread both complete files in this batch. Their finite-cylinder construction, fixed-subcritical plane passage, GKS/Lebowitz coefficient six and positive Gaussian-window axis comparison are the inherited common input; they are not counted as new independent physical evidence.

That construction derives from the Ising parts of [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), as detailed in TMI and its primary-source review. The present proof retains the actual equal-layer covariance and the possible \(r=0\) atom. It does not reuse the unused total-mass bound printed as ADC (A.21).

Root read the peer's entire new native-spectral-response note and current README at the fixed intake commit. Its explicit whole-weight/endpoint question is credited above. Root did not complete a new audit of the longer inherited Coulomb, Gaussian-rigidity and homogeneous-window chain, so its unconditional combined strict-amplitude conclusion is not adopted. This distinction is not a refutation of that conclusion.

The new steps are the finite-scale spectral probability bound, the normalized geometric-mixture kernel estimate, the quantitative positive-probability coordinate escape, and the associated moment/quantile estimates. They were derived analytically. No mathematical program, simulation, finite-Ising enumeration or old numerical checker was run. Metadata checks and file identity checks carry no mathematical evidentiary weight.

