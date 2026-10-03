# An annealed pairing of the independent field with its source-current charge

Research date: 2026-10-03. Read baseline: `e6f928606433b02049b3e206b21fd8870a512697`. The preceding field-transport theorem rightly leaves a singular pairing problem. This note resolves the INDEPENDENT, undeleted side of that problem: a freshly sampled original field can be integrated against the independently sampled current occupation charge, with uniformly removable microscopic smoothing. On a Gaussian Coulomb candidate its limit is an explicitly nondegenerate conditional Gaussian variable. This is an integrated charge pairing, not a construction of all point values or of the full restriction of the field to a fractal set.

The companion `deleted-charge-trace-boundary-layer.md` treats the genuine deleted field. Independence is essential below and is never assigned to a source-biased original replica.

## 1. Setting and separate hypotheses

Let H_N be finite free, zero-field ferromagnetic nearest-neighbor graphs in Z^3, with the prescribed critical coupling on retained edges. An outer graph may be much larger than the observed region. Let chi_N>0, let f be one fixed nonnegative smooth compact source, and put

\[
 a_N=(N^3\chi_N)^{-1/2},\qquad
 M_N=a_N\sum_i f(i/N)\sigma_i,\qquad
 V_N=E M_N^2,\qquad F_{N,i}=E[M_N\sigma_i].
 \tag{1}
\]

Take a bounded Jordan observation region D compactly contained in an open set U on which f has a strictly positive lower bound. All smoothing below stays in U. There is a fixed larger compact region E. Cells B_i=i/N+[0,1/N)^3 meeting the construction lie inside E, after an immaterial fixed margin. The source may extend outside D. Suppose, for one fixed 3/2<a<2 and b=3-a in (1,3/2),

\[
 h_N(x,y)={N^3\over\chi_N}G_N(i,j)
 \le K|x-y|^{-b},\qquad x\in B_i,\ y\in B_j,\ x\ne y,
 \tag{2}
\]

on a compact neighborhood of all tested points. The entire diagonal cells are included. Also assume 0<v_-<=V_N<=v_+ and uniformly bounded source potentials

\[
 u_N(x)={1\over\chi_N}\sum_jG_N(i,j)f(j/N),\quad x\in B_i.
 \tag{3}
\]

The previous selected-scale construction supplies these estimates only under its explicit growth assumptions. This note does NOT prove that growth premise, a pure-power normalization, or a critical field limit.

When a tangent is identified below, assume separately that h_N(x,y) tends locally uniformly off the diagonal to a continuous positive covariance C(x-y), that u_N tends uniformly on D to u_f=C*f, and V_N tends to v_f=integral f u_f>0. The actual microscopic model is not identified with a free box bounded by D. Finite outer boxes may be chosen diagonally after the finite observation/source scale is fixed.

Choose a marked source-current component S_N by Q_N: ordered endpoints x,y have weight w_x w_y G_N(x,y)/V_N, w_i=a_N f(i/N), and their component is formed from an xy-sourced current plus an independent sourceless current. Repeated endpoints cancel as parity sources but remain marked. Define its cell-spread charge

\[
 \mu_N(dx)=\rho_N(x)dx,
 \qquad\rho_N(x)={N^3\over\chi_N}
       1_{\{i\in S_N\cap D_N\}}\quad(x\in B_i),
 \qquad Z_N=\mu_N(E)={|S_N\cap D_N|\over\chi_N}.
 \tag{4}
\]

Now sample an original Ising field INDEPENDENTLY of this complete current geometry. Its step density on the needed region is

\[
 \Psi_N(x)={N^{3/2}\over\sqrt{\chi_N}}\sigma_i,\qquad x\in B_i.
 \tag{5}
\]

A fixed smooth cutoff equal to one on U may be used outside it. Covariances on U have kernel h_N. This construction is the upper marginal of the source-martingale deletion coupling, but the present theorem needs only its product joint law.

## 2. Charge moments, with the ultraviolet diagonal retained

The finite two-visit switching inequality, Proposition A.3 (A.10)--(A.11) of Aizenman--Duminil-Copin, arXiv:1912.07973v4, gives

\[
 Q_N(i\in S_N)=F_{N,i}^2/V_N,\qquad
 Q_N(i,j\in S_N)\le2G_N(i,j)F_{N,i}F_{N,j}/V_N.
 \tag{6}
\]

Consequently, including two points in the SAME cell,

\[
 E\rho_N(x)=u_N(x)^2/V_N,\qquad
 E[\rho_N(x)\rho_N(y)]\le{2\over V_N}u_N(x)h_N(x,y)u_N(y)
 \le C_0|x-y|^{-b}.
 \tag{7}
\]

Occupation moments stronger than the second moment will justify uniform integrability and a later loss-weighted bound. Here is the needed finite argument, already present in the predecessor's `current-source-occupation.md`, with the source and normalizations checked again.

On any finite graph let a nonnegative weight h mark the occupied mass H_S=sum_(i in S) h_i. Write A_h=sum_i h_i F_i^2 and B_h=sum_ij h_i h_j G_ij^2. Color the marked source component plus and all other union components fairly. The overlap statistic sum h_i X_i is H_S plus a conditionally symmetric remainder. For odd k=2m+1, expansion of its power and the positive source-color identity give

\[
 E_Q H_S^k\le{1\over V}E\left[MM'\left(\sum_i h_i\sigma_i\sigma'_i\right)^k\right]
 \le{(k!!)^2\over V} A_h B_h^m.
 \tag{8}
\]

For the second inequality expand the k indices. The spin moment E[M product sigma] is bounded by its k!! nonnegative Wick pairings. Square that sum and use Cauchy--Schwarz; summing each squared pairing gives A_h B_h^m. All repeated indices remain. This uses the finite Ising pairing inequality, not the four-dimensional limiting theorem in the reference. Cauchy--Schwarz in the original replicas also gives A_h/V<=sqrt(B_h).

In the current application take h_i=1_D(i)/chi_N. Then

\[
 B_h={1\over\chi_N^2}\sum_{i,j\in D_N}G_N(i,j)^2
     =\iint_{D_N^{\rm cells}\times D_N^{\rm cells}}h_N(x,y)^2\,dxdy\le B_*<\infty,
 \tag{9}
\]

because 2b<3. Summing (8) as a positive sinh series gives

\[
 E_Q\sinh(tZ_N)\le t\sqrt{B_*}(1-t^2B_*)^{-3/2},\qquad t^2B_*<1.
 \tag{10}
\]

Indeed (k!!)^2/k!=(2m+1)binom(2m,m)/4^m. Since exp(x)<=1+2sinh(x) for x>=0, there are fixed t_0,C_1>0 with

\[
 \boxed{\sup_N E_Q e^{t_0Z_N}\le C_1.}
 \tag{11}
\]

This is attributed reuse of the occupation estimate, not a claim of first discovery. It provides all fixed mass moments and their uniform integrability.

The measure laws mu_N are tight on the fixed compact E. Along every weak-law subsequence mu_N=>mu, (7), (11), and a diagonal cutoff give

\[
 E\mu(dx)={u_f(x)^2\over v_f}1_D(x)dx,
\]

\[
 E[\mu(dx)\mu(dy)]\le{2\over v_f}u_f(x)C(x-y)u_f(y)1_D(x)1_D(y)dxdy.
 \tag{12}
\]

For the first relation and weak convergence of second-moment measures, (11) supplies uniform integrability. For the inequality first test away from the diagonal; (7) bounds its mass near the diagonal by C r^(3-b), excluding a residual diagonal atom. The boundary of D has zero mean mass. This uses neither a whole-cluster limit nor an infinite-current construction.

## 3. Uniform removal of smoothing on the independent side

Fix a nonnegative, even, smooth unit-integral mollifier varphi supported in the unit ball, and varphi_epsilon(x)=epsilon^(-3)varphi(x/epsilon). Define

\[
 T_N=\int\Psi_N(x)\,d\mu_N(x)
 ={N^{3/2}\over\chi_N^{3/2}}\sum_{i\in S_N\cap D_N}\sigma_i,
 \qquad
 T_N^{\varepsilon}=\langle\Psi_N,\varphi_\varepsilon*\mu_N\rangle.
 \tag{13}
\]

The prefactor in the unregularized sum is material. At each finite mesh both objects are ordinary random variables. Independence gives the EXACT conditional variance

\[
 E[T_N^2\mid\mu_N]=\iint h_N(x,y)d\mu_N(x)d\mu_N(y).
 \tag{14}
\]

The singular part is uniformly integrable in the following quantitative sense:

\[
 \boxed{E\iint_{|x-y|<r}h_N(x,y)d\mu_N(x)d\mu_N(y)
       \le C r^{3-2b}=C r^{2a-3}.}
 \tag{15}
\]

It is simply (2) multiplied by (7) and integrated. In particular sup_N E T_N^2<infinity. This is not an estimate for a field dependent on its own charge.

**Theorem 1 (independent charge pairing).** Under the off-diagonal tangent assumptions in Section 1,

\[
 \boxed{\lim_{\varepsilon\downarrow0}\limsup_{N\to\infty}
 E|T_N-T_N^\varepsilon|^2=0.}
 \tag{16}
\]

In fact E|T_N-T_N^(epsilon_N)|^2 tends to zero for EVERY deterministic epsilon_N=>0, with no required relation to the lattice spacing.

**Proof.** Expand the error covariance into h_N and its one- and two-coordinate convolutions. Condition on mu_N and use independence. For shifts z,w within epsilon of zero, the potentially singular integrand is bounded by

\[
 C|x-y|^{-b}|x-y+z-w|^{-b}.
\]

On |x-y|<r, with epsilon<r/4, Cauchy--Schwarz and radial rearrangement of the integral of |x|^(-2b) over a ball give

\[
 \sup_{|z|,|w|\le r/4}
 \int_{|t|<r}|t|^{-b}|t+z-w|^{-b}dt\le C r^{3-2b}.
 \tag{17}
\]

All four error terms therefore have this near-diagonal bound, uniformly in N and shifts, including shifts below mesh size. On |x-y|>=r the shifted arguments remain separated. Locally uniform convergence h_N=>C and uniform continuity of C on that compact separated set make the covariance difference uniformly small as first N grows and then epsilon decreases. The charge second-moment mass is bounded by (11). Fix r, take the indicated limits, and then r=>0. The same proof with epsilon_N=>0 proves the last assertion. No unproved lattice gradient estimate on a deleted graph is used. QED.

Assume additionally that the original fields have an identified local distributional limit Phi. The covariance envelope upgrades this to H^(-s) convergence locally for s>(3-a)/2 whenever needed: choose a slightly smaller admissible s', use the positive Bessel kernel for a uniform H^(-s') second moment, and use the compact embedding into H^(-s). Along a subsequence with mu_N=>mu, independence gives the product limit (Phi,mu).

For fixed epsilon the test varphi_epsilon*mu varies continuously in every smooth-test seminorm under weak convergence of finite measures on E. Thus T_N^epsilon converges jointly. Equation (16) identifies an L2 extension

\[
 T=\Phi(\mu):=L^2\!\!\lim_{\varepsilon\downarrow0}
                  \Phi(\varphi_\varepsilon*\mu),
 \qquad
 (\Psi_N,\mu_N,T_N)\Longrightarrow(\Phi,\mu,T).
 \tag{18}
\]

Here L2 refers to the INDEPENDENT product probability law of Phi and mu; no continuous deterministic bilinear map on two negative Sobolev spaces is asserted. The same limit holds for T_N^(epsilon_N) with arbitrary epsilon_N=>0.

Second moments converge too. Fixed-epsilon trace variables have uniformly bounded fourth moments: conditional Ising Wick bounds their fourth moment by three times the squared conditional variance, which is at most C_epsilon Z_N^4 after source domination. Equation (11) makes this integrable uniformly. Approximation (16) then supplies uniform integrability of T_N^2 and passes second moments. Equivalently, truncate the covariance kernel and use (12),(15). In particular

\[
 \boxed{ET^2=E\iint C(x-y)d\mu(x)d\mu(y)<\infty.}
 \tag{19}
\]

Nothing here declares the actual critical tangent Gaussian. Gaussianity is only added in the next section.

## 4. Coulomb specialization: a nonzero Gaussian mixture and a trace regularity rate

If Phi is centered Gaussian with covariance C(x)=c/|x|, c>0, then conditionally on mu

\[
 \boxed{E[e^{itT}\mid\mu]=
 \exp\left[-{t^2\over2}\iint{c\over|x-y|}d\mu(x)d\mu(y)\right].}
 \tag{20}
\]

The energy is finite almost surely by (12). Conditional laws need not have a fixed variance, so T is a Gaussian VARIANCE MIXTURE, not necessarily an ordinary Gaussian variable. It is nonzero with positive probability whenever mu is nonzero with positive probability.

There is a useful additional rate for a RADIAL mollifier. Newton's shell formula gives C*varphi_epsilon=C outside the epsilon ball and 0<=C*varphi_epsilon<=C everywhere. The same is true for the radial convolution varphi_epsilon*varphi_epsilon, with support radius 2epsilon. Consequently

\[
 C-2C*\varphi_\varepsilon+C*\varphi_\varepsilon*\varphi_\varepsilon
\]

vanishes outside radius 2epsilon and has absolute value at most 4C inside. Multiply by (12), whose density is bounded by a constant times 1/|x-y|, and integrate. This proves

\[
 \boxed{E|\Phi(\mu)-\Phi(\varphi_\varepsilon*\mu)|^2\le C\varepsilon,\qquad
 0\le E I_C(\mu)-E I_C(\varphi_\varepsilon*\mu)\le C\varepsilon.}
 \tag{21}
\]

The variance difference follows from 0<=C-C*varphi_epsilon*varphi_epsilon<=C with the same compact support. These bounds also control the subsequential limits of the corresponding finite independent smoothing quantities. It is an annealed mean-square rate, not a pathwise trace theorem or a rate in the lattice-to-tangent convergence.

For an explicit nondegeneracy check take the REFERENCE source f_0=1_(unit ball), D the unit ball. Its Coulomb potential and variance are

\[
 u_{f_0}(r)=2\pi c(1-r^2/3),\qquad v_{f_0}=32\pi^2c/15.
\]

Thus the mean charge has radial density

\[
 \bar\rho(r)={u_{f_0}(r)^2\over v_{f_0}}
 ={15c\over8}(1-r^2/3)^2\,1_{r<1},
 \qquad\bar\mu(D)={34\pi c\over21}.
 \tag{22}
\]

The Coulomb energy is a PSD quadratic form (for example by its positive Gaussian-kernel integral representation). Jensen, first with mollified charges and then by the established energy limits, implies ET^2>=I_C(E mu). Shell integration gives

\[
 \boxed{I_C(\bar\mu)=32\pi^2c\int_0^1r\bar\rho(r)
               \left[\int_0^r t^2\bar\rho(t)dt\right]dr
       ={89560\over27027}\pi^2c^3>3\pi^2c^3.}
 \tag{23}
\]

This exact rational coefficient is independently checked by polynomial integration. The sharp source f_0 is only a reference calculation. Convolve it with one fixed sufficiently narrow nonnegative radial smooth mollifier. The resulting f is positive on a neighborhood of the closed observation ball. Its potential converges uniformly to u_(f_0) as the smoothing width is reduced, its variance converges, and its mean-charge energy converges by local integrability of 1/|x-y|. Therefore a SINGLE fixed smooth source retains

\[
 ET^2\ge I_C(u_f^2/v_f\,1_D dx)>3\pi^2c^3.
 \tag{24}
\]

The smoothing width is chosen before the lattice limit. It may simultaneously preserve the earlier ball-source ratio greater than one half. No singular moving source is introduced.

## 5. Scope and evidence

The source-current moment inputs and the lattice/tangent hypotheses have been kept separate. The fresh original field is independent of the complete chosen current sample. The theorem does NOT put this charge into the dual of the field's Sobolev space by fiat, and it does NOT prove uniform smoothing of the genuine deleted field. The latter is exactly where the companion obtains a noncommuting-limit consequence under a vanishing-defect hypothesis.

The standalone checker independently enumerates spin laws, complete support/parity source-current laws, independent field-charge moments, and freshly sampled induced-graph laws. It checks the occupation moment bridge through orders one, three and five, finite smoothing identities and scalar optimal-transport consequences of the source coupling. Singular continuum integrals are not approximated by a diagonal grid value. The all-size and limit statements rest on the proof above. No independent-agent, proof-assistant or literature-wide novelty claim is made.
