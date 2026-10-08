# Physical source experiments and information lost between terminal grids

Unit **Ising 3.3.8**, batch 04. Research date: 2026-10-08 UTC.

## 1. Result and the four parameters

This note works on the configuration space of the prescribed critical free,
zero-field, nearest-neighbor Ising state \(\mu_0\) on \(\mathbb Z^3\).
It compares two genuine source tilts of that same state and their observations
on different terminal grids. The new quantitative statement is an entropy
loss / innovation-variance identity with a cubic error controlled by the
largest cell. It applies, in particular, when the two source profiles are
the actual normalized profiles at physical scales \(L\) and \(L'\).

Four parameters must remain distinct: \(L,L'\) are physical observation
scales, \(r,s\) are grid spacings, \(\theta\) is magnetic source strength,
and \(u\in[0,1]\) below interpolates between two specified source fields.
There is no heat-bath update clock in the proof. The source tilts are used as
statistical experiments; they do not replace the unperturbed state in the
original scaling-limit problem.

For deterministic real \(\ell^1\) fields \(b,c\), put
\[
 F_b=\sum_xb_x\sigma_x,\quad
 \mu_b=\frac{e^{F_b}}{\mathbb E_0e^{F_b}}\mu_0,\quad
 \nu=\mu_c,\quad w=c-b,\quad W=F_w.                  \tag{SS1}
\]
All these measures live on the same spin space and are mutually equivalent.
Let \(\mu_{b,r},\nu_r\) denote their marginals on the actual grid
\(\mathcal F_r\), and define
\[
 I_r(\nu\Vert\mu_b)=D(\nu_r\Vert\mu_{b,r}),\qquad
 \mathcal L_{r,s}=I_r-I_s\ge0\quad(r\mid s).            \tag{SS2}
\]
The sign is exact data processing under the coarser observation. It does not
refer to increasing \(L\). Define under the **final** tilted law \(\nu\)
\[
 B_{r,s}^{\nu}(W)
 =\mathbb E_\nu\operatorname{Var}_\nu
       (\mathbb E_\nu[W\mid\mathcal F_r]\mid\mathcal F_s)\ge0.
                                                               \tag{SS3}
\]
For a grid spacing \(j\ge2\), let
\[
 a_{j,C}(w)=\chi_j\sum_{x\in C}w_x^2,\quad
 A_j(w)=\sum_Ca_{j,C}(w),\quad
 S_j(w)=\sum_Ca_{j,C}(w)^{3/2},                         \tag{SS4}
\]
where \(C=jz+\{1,\ldots,j-1\}^3\) and \(\chi_j\) is the original
zero-field truncated susceptibility. At \(j=1\), use the full spin
sigma-field and set \(A_1=S_1=0\).

The main estimate is
\[
 \boxed{
 \left|\mathcal L_{r,s}
       -\tfrac12 B_{r,s}^{\nu}(W)\right|
 \le\tfrac23\{S_r(w)+S_s(w)\}
 \le\tfrac43 S_s(w),\qquad r\mid s.}                 \tag{SS5}
\]
In addition,
\[
 0\le\mathcal L_{r,s}\le\tfrac12A_s(w),\qquad
 0\le B_{r,s}^{\nu}(W)\le A_s(w).                     \tag{SS6}
\]
Neither inequality requires nonnegative source coefficients. The baseline
field \(b\) can be arbitrarily signed and large; it does not enter the
constants. There is no replacement of the expectation under \(\nu\) by an
expectation under \(\mu_b\) or \(\mu_0\).

The estimates have a direct physical-scale application. Fix a compact ratio
interval \([R,BR]\), \(B>1\), with \(R\) sufficiently large, a signed real Schwartz probe \(f\), and the
same original reference normalizer \(\Gamma_L\) as in earlier batches. Set
\[
 b_x=\theta\Gamma_L^{-1}f(x/L),\quad
 c_x=\theta\Gamma_{L'}^{-1}f(x/L'),\quad
 \delta=\log(L'/L),\qquad L,L'\in[R,BR].              \tag{SS7}
\]
For \(r\mid s\le\lfloor R\rfloor\), the error in (SS5) is at most
\[
 \boxed{C_{f,\psi,B}|\theta|^3|\delta|^3
     q_{R,s}^{3/2}(s/R)^{3/2},\qquad
 q_{R,s}=\chi_s/\chi_{\lfloor R\rfloor}.}              \tag{SS8}
\]
The entropy loss itself is at most
\(C_{f,\psi,B}\theta^2\delta^2q_{R,s}\).
This compares actual source experiments at two physical scales through two
different terminal grid observations. It is not the relative entropy between
the unperturbed field pushforward laws at those meshes.

## 2. Why the tilted baseline still has the needed cell control

Conditional on \(\mathcal F_j\), the original state has independent finite
cell interiors with the actual boundary-induced fields. Tilting by
\(e^{F_b}\) adds the field \(b_x\) inside each cell and a grid-measurable
factor on the grid. Hence conditional cell independence is preserved under
\(\mu_b\). Further tilting by \(e^{uW}\) adds \(uw_x\). At every real
\(u\), this is again the same finite pair-Ising cell with a real field;
there is no altered coupling or temperature.

The adopted input is the source-audited arbitrary-real-field covariance
bound used in [cell-gaussianization.md](cell-gaussianization.md), (CG6):
\[
 0\le\operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
 \le G_C^{\mathrm f,0}(x,y)\le G(x-y),\qquad
 \sup_x\sum_{y\in C}\operatorname{Cov}_{C,h}(\sigma_x,\sigma_y)
 \le\chi_j.                                           \tag{SS9}
\]
Its primary source is Ding--Song--Sun,
[arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3),
with conditional FKG and zero-field volume monotonicity. No new global
covariance inequality in the tilted infinite-volume state is needed.

For a centered cell source with coefficients \(w\), Schur's inequality
gives variance proxy \(a_{j,C}(w)\) at **every** additional real tilt.
The already proved all-real argument therefore gives, for
\[
 K_j(u)=\log\mathbb E_b[e^{uW}\mid\mathcal F_j],
\]
\[
 0\le K_j''(u)\le A_j(w),\qquad
 |K_j'''(u)|\le4S_j(w),\qquad u\in\mathbb R.           \tag{SS10}
\]
Here the third derivative is summed over cells; the observed grid
contribution is linear in \(u\). The constant four follows from tilted
variance at most \(a\), centered fourth moment at most \(16a^2\), and
Cauchy--Schwarz for the third cumulant. This is the existing all-real
pressure input, now applied at a general baseline rather than renamed as a
new theorem.

For the \(\ell^1\) passage, \(F_b,F_c,W\) are bounded spin observables and
their coefficient truncations converge uniformly. On each compact real
\(u\)-interval, the exponential densities and all needed derivatives are
uniformly dominated. Finite cell-union tilts factor exactly; their limits
give the same conditional product law. Moreover \(A_j,S_j<\infty\), so the
cell derivative bounds are summable. This proves (SS10) and all subsequent
entropy identities for the infinite spin state. The grid can have infinitely
many sites: the densities are Radon--Nikodym derivatives on its sigma-field,
not densities against a nonexistent uniform measure on infinite spin strings.

## 3. Exact entropy identities and the endpoint expansion

Let \(\Psi=\log\mathbb E_b e^W\). The grid likelihood ratio is exactly
\[
 \frac{d\nu_j}{d\mu_{b,j}}=e^{K_j(1)-\Psi}.            \tag{SS11}
\]
The unobserved information is
\[
 H_j:=D(\nu\Vert\mu_b)-I_j
 =\mathbb E_\nu[W-K_j(1)]
 =\mathbb E_\nu[K_j'(1)-K_j(1)]\ge0.                 \tag{SS12}
\]
The last equality uses the genuine final conditional law:
\(K_j'(1)=\mathbb E_\nu[W\mid\mathcal F_j]\).
The nonnegative quantity is the averaged relative entropy of the final
conditional cell law against the baseline conditional cell law.

Since \(K_j(0)=0\), elementary integration gives
\[
 K_j'(1)-K_j(1)=\int_0^1uK_j''(u)\,du.                \tag{SS13}
\]
Expanding around the **final** source \(u=1\), rather than around zero,
and using (SS10), yields
\[
 \left|K_j'(1)-K_j(1)-\tfrac12K_j''(1)\right|
 \le4S_j\int_0^1u(1-u)\,du=\tfrac23S_j.              \tag{SS14}
\]
Also (SS10), (SS13) give \(0\le H_j\le A_j/2\) without any cubic error.

Under \(\nu\),
\(K_j''(1)=\operatorname{Var}_\nu(W\mid\mathcal F_j)\).
Conditional total variance consequently gives
\[
 \begin{split}
 &\mathbb E_\nu[K_s''(1)-K_r''(1)]\\
 &\qquad=\mathbb E_\nu\operatorname{Var}_\nu
       (\mathbb E_\nu[W\mid\mathcal F_r]\mid\mathcal F_s)
       =B_{r,s}^{\nu}(W).                             \tag{SS15}
 \end{split}
\]
The expectation is essential: no positive-semidefinite sign is assigned to
the difference of two realized conditional variance matrices. Subtracting
(SS12)--(SS14) at the two grids proves the first inequality in (SS5), since
\(\mathcal L_{r,s}=H_s-H_r\). Data processing gives its nonnegative sign.
It is at most \(H_s\), proving (SS6); its variance counterpart follows from
(SS15) and \(K_s''(1)\le A_s\).

If \(r\mid s\), every fine cell belongs to a coarse interior. For each
coarse cell,
\[
 \sum_{C_r\subset C_s}a_{r,C_r}(w)
 \le(\chi_r/\chi_s)a_{s,C_s}(w)\le a_{s,C_s}(w).
\]
Nonnegativity and \(\sum a^{3/2}\le(\sum a)^{3/2}\) imply
\(S_r(w)\le S_s(w)\). This proves the last inequality in (SS5), including
the zero-budget convention for the full observation.

For an arbitrary finite divisibility chain with fixed endpoints, both
entropy losses and final-law innovation variances telescope:
\[
 \sum_i\mathcal L_{r_i,r_{i+1}}=\mathcal L_{r_0,r_J},
 \qquad
 \sum_iB_{r_i,r_{i+1}}^{\nu}(W)=B_{r_0,r_J}^{\nu}(W).
                                                               \tag{SS16}
\]
Apply (SS5) directly to the endpoints. Summing separate absolute error
bounds is unnecessary and would create an artificial factor in the number
of levels. This comparison changes the terminal sigma-field itself; it is
not merely the deletion of intermediate levels from one fixed-terminal
Gaussian construction.

## 4. Physical-scale coefficient budget

The earlier [physical-scale path corollary](cell-scale-path-corollary.md)
proved uniform source-jet bounds for the actual normalizer. Write
\(\mathsf Af=-x\cdot\nabla f\) and
\(h_L=\partial_{\log L}\log\Gamma_L\). On every fixed ratio interval,
\[
 \partial_{\log L}\{\Gamma_L^{-1}f(x/L)\}
 =\Gamma_L^{-1}\{\mathsf Af(x/L)-h_Lf(x/L)\},
 \qquad |h_L|\le C_\psi.                              \tag{SS17}
\]
This uses smooth sampled sources and their original covariance envelope,
not differentiability of \(\chi_{\lfloor L\rfloor}\). The grid spacings
are fixed while differentiating.

Integrate (SS17) from \(\log L\) to \(\log L'\). Fixed-factor bounds on
\(\Gamma_L/\Gamma_R\) and Schwartz decay give a fixed rapidly decaying
envelope \(H(x/R)\) such that
\[
 |w_x|\le C_{f,\psi,B}|\theta|\,|\delta|\,
                     \Gamma_R^{-1}H(x/R).             \tag{SS18}
\]
The lattice square sum of this envelope is at most \(CR^3\), and its
square sum in any \(s\)-cell is at most \(Cs^3\). Using
\(\Gamma_R^2\asymp R^3\chi_{\lfloor R\rfloor}\),
\[
 \begin{split}
 A_s(w)&\le C\theta^2\delta^2q_{R,s},\\
 \sup_Ca_{s,C}(w)&\le C\theta^2\delta^2q_{R,s}(s/R)^3,\\
 S_s(w)&\le A_s\sqrt{\sup_Ca_{s,C}}
       \le C|\theta|^3|\delta|^3q_{R,s}^{3/2}(s/R)^{3/2}.
 \end{split}                                                   \tag{SS19}
\]
These constants are uniform even as \(\delta\to0\); an unrecorded
constant depending on the separation of the physical scales would destroy
the claimed cubic remainder. Equations (SS5), (SS6), and (SS19) prove (SS8)
and the quadratic upper budget. The estimates hold at all real physical
scales in the interval and every real magnetic strength \(\theta\).

If desired the two magnetic strengths may differ. Apply the same argument
to \(w_x=\theta'\Gamma_{L'}^{-1}f(x/L')-
\theta\Gamma_L^{-1}f(x/L)\); the source distance in (SS18)--(SS19) becomes
\(|\theta'-\theta|+|\theta|\,|\log(L'/L)|\), up to a fixed-interval
constant. This is a source interpolation statement, not a flow in grid
spacing.

## 5. The physical Fisher metric and an explicit recovery kernel

Let \(X_\tau=X_{e^\tau}(f)\), \(Y_\tau=\partial_\tau X_\tau\), and
\(\mu_\tau^\theta\propto e^{\theta X_\tau}\mu_0\).
For fixed \(\tau,\theta\), the score of this physical-scale experiment is
\(\theta(Y_\tau-\mathbb E_{\mu_\tau^\theta}Y_\tau)\).
Its score after observing grid \(j\) is its conditional expectation under
that same tilted law. Thus the observed physical Fisher information is
\[
 J_j^{\mathrm{phys}}(\tau,\theta)
 =\theta^2\operatorname{Var}_{\mu_\tau^\theta}
         (\mathbb E_{\mu_\tau^\theta}[Y_\tau\mid\mathcal F_j]).
                                                               \tag{SS20}
\]
For nested grids,
\[
 J_r^{\mathrm{phys}}-J_s^{\mathrm{phys}}
 =\theta^2\mathbb E_{\mu_\tau^\theta}
   \operatorname{Var}_{\mu_\tau^\theta}
     (\mathbb E_{\mu_\tau^\theta}[Y_\tau\mid\mathcal F_r]
                                          \mid\mathcal F_s)\ge0.
                                                               \tag{SS21}
\]
This is the local physical-parameter meaning of (SS5). With
\(\nu=\mu_{\tau+\delta}^\theta\) and baseline \(\mu_\tau^\theta\),
\(W=\delta\theta Y_\tau+O(\delta^2)\) as a bounded spin observable.
At a fixed physical scale, the source coefficients and their first two jets
are absolutely summable. The measures, their conditional likelihoods, and
the relevant second moments therefore vary continuously. Dividing (SS5)
by \(\delta^2\) and taking \(\delta\to0\) gives
\[
 \mathcal L_{r,s}
 =\tfrac12\delta^2
       (J_r^{\mathrm{phys}}-J_s^{\mathrm{phys}})+o(\delta^2).
                                                               \tag{SS22}
\]
Equations (SS5), (SS19) provide a uniform finite-displacement refinement in
terms of the final-law innovation of the actual source difference. They do
not replace that difference by its first jet with a uniform cubic error
unless the additional second-jet terms are also retained.

There is also a concrete interpretation of the residual information in
(SS12). Given the observed final grid law \(\nu_j\), reconstruct the
unobserved cells using their **baseline** conditional law under \(\mu_b\).
The reconstructed spin measure has density
\[
 \frac{d\widetilde\nu_j}{d\mu_b}=e^{K_j(1)-\Psi}.
\]
Its grid law is exactly \(\nu_j\), and
\[
 D(\nu\Vert\widetilde\nu_j)=H_j
 =\tfrac12\mathbb E_\nu\operatorname{Var}_\nu(W\mid\mathcal F_j)
       +O(S_j(w)),\qquad 0\le H_j\le A_j(w)/2.        \tag{SS23}
\]
This is an actual-spin reconstruction kernel, not a replacement by a
continuous Gaussian density. Pinsker's inequality gives
\(\|\nu-\widetilde\nu_j\|_{\mathrm{TV}}\le\sqrt{A_j(w)}/2\).
In the physical application this is at most
\(C|\theta|\,|\delta|\sqrt{q_{R,j}}\). It is small for nearby physical
experiments, or if the conditional susceptibility ratio is small; it need
not tend to zero for a fixed physical ratio in a susceptibility plateau.

## 6. Why information loss is not a physical-scale Lyapunov function

Data processing in (SS2) fixes the two experiments and coarsens their
observation. It gives no sign for changing either experiment along a physical
dilation. One can see the precise obstruction without another finite-source
scan. Let
\[
 \mathscr I_j(\tau)
 =D((\mu_\tau^\theta)_j\Vert(\mu_0)_j),\qquad
 K_j^0(\theta;\tau)
 =\log\mathbb E_0[e^{\theta X_\tau}\mid\mathcal F_j].
\]
Differentiating the actual grid likelihood gives exactly
\[
 \partial_\tau\mathscr I_j
 =\theta\operatorname{Cov}_{\mu_\tau^\theta}
                   (Y_\tau,K_j^0(\theta;\tau)).       \tag{SS24}
\]
In this differentiation,
\(\partial_\tau K_j^0
 =\theta\mathbb E_{\mu_\tau^\theta}[Y_\tau\mid\mathcal F_j]\);
its mean cancels the derivative of the global normalization. Therefore the
physical derivative of the grid information difference is
\[
 \partial_\tau(\mathscr I_r-\mathscr I_s)
 =\theta\operatorname{Cov}_{\mu_\tau^\theta}
             (Y_\tau,K_r^0-K_s^0).                    \tag{SS25}
\]
The source jet \(Y_\tau\) includes both a dilation derivative and the
normalizer derivative in (SS17); it is generally signed, even for a
nonnegative original probe. Neither FKG nor the signed-field Schur bound
assigns a sign to (SS25). A positive value of \(\mathscr I_r-\mathscr I_s\)
at every scale does not make this derivative nonpositive.

For the full experiment the corresponding identity is
\[
 \partial_\tau D(\mu_\tau^\theta\Vert\mu_0)
 =\theta^2\operatorname{Cov}_{\mu_\tau^\theta}(X_\tau,Y_\tau).
                                                               \tag{SS26}
\]
For the variance-one reference, the covariance at \(\theta=0\) is zero
because the variance is constant. Its behavior at nonzero source is a
nonlinear response question. The new grid information identity does not
settle it. Known two-source normalization calculations are not rerun or
recounted here as new evidence.

Finally, the laws in (SS1), (SS7) are on one fixed spin space. Relative
entropy between the unperturbed whole distribution-valued fields at two
distinct lattice meshes has a different support problem and may be
infinite. No data-processing argument identifies that quantity with the
finite source-experiment entropy proved here. The second-order information
metric in (SS22) likewise has no preferred physical time direction and
does not by itself imply contraction of the unperturbed field laws.

## 7. Provenance, verification, and the remaining native estimate

The complete `ENTRY.md`, `input/problem.md`, and `input/README.md` were read
again for this batch. The baseline is the published batch-03 research commit
`08c9a2bfb9d68af4985323a87780c2e4225a1098`, with receipt commit
`23cf3b66896c773409f5ac27b44a15b72c34f3d8`. Old proofs are unchanged.

At refreshed remote snapshot `3a3508a4335e81173eb42b3517cce6b2e4fddad2`,
the following read-only peer intake was used to check parameter overlap:

- Unit 3.3.7 `work/time-response.md`, blob
  `65cc432384cde02f50873fb02577a2cf6032a698`, read in full. Its sign regimes
  and obstructions concern the genuine rate-one single-site heat-bath
  response and cross-spectral weights. No sign theorem from it is imported
  for physical dilation or for (SS25).
- Unit 3.3.7 `work/response-scales.md`, blob
  `034fb46044e175d1402120f592871a060bcfe86d`, read in full. Its actual-state
  susceptibility-ratio estimate and record-scale deduction concern selected
  heat-bath response time. They do not compare the terminal-grid source
  experiments of (SS2), nor imply an integrable physical response here.
- Unit 3.3.7 `work/quantum-response.md`, blob
  `e49cd3d4ec37be6002a952e34b1be82026d21642`, inspected for its stated gap /
  source-weight scope and relation to the preceding susceptibility estimate.
  It distinguishes nonzero finite-graph gap overlap from uniform growing-
  source spectral mass. No theorem or proof dependency from it is adopted.

The new argument is the final-endpoint expansion (SS14), the actual-law
entropy and Fisher bridge (SS5), and its physical-profile budget (SS19).
The arbitrary-field cell bound and normalizer source jets are inherited,
already reviewed inputs. The targeted finite calibration
[`check_scale_source_information.py`](../check/check_scale_source_information.py)
checks the change-of-baseline likelihood, entropy chain rule and final-law
innovation covariance with a signed increment source. Its
[saved result](../check/scale-source-information-result.json) records **249
exact assertions passed**, using rational probabilities and exact rational
linear combinations of prime logarithms for the entropies. Three separate
floating readouts also calibrate the cubic bound and are labeled as such;
they are not included in that exact count. This is not an infinite-volume or
critical asymptotic test.

What is still needed is a native bound on the signed covariance (SS25), or
another estimate linking the retained source experiment to physical-scale
contraction. The present positive information loss controls what observation
coarsening discards, and quantifies it even when the total retained variance
is order one. It does not force that variance to concentrate, eliminate a
slow normalizing factor, select a unique limit, or establish non-Gaussianity,
OS reconstruction or Möbius covariance. The full original problem remains
open.
