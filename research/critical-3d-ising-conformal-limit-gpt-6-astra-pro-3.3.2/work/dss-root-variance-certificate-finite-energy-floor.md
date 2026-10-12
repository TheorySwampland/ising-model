# The DSS root-variance certificate and its actual finite-energy floor

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier,
2026-10-12 UTC. This is an analytic successor investigation, not an
independent review of CP, LR or DY. Those frozen candidates are unchanged.
The original non-Gaussian conformal-scaling-limit problem remains open.

The correlation comparison below is an explicit consequence of the
published Ding--Song--Sun theorem and, more directly, of the conditional
identity in their equation (3.2). No new correlation-inequality priority
is claimed. The deductions concern the exact original Gaussian-field
susceptibility row. They identify a finite-energy obstruction to making
one particular upper certificate small; they are not a lower bound on
that response row or a counterexample to a uniform inverse-loss bound.

## 1. The full variance factor in the published comparison

Let \(H\) be a finite Ising graph with finite nonnegative pair couplings,
zero-field correlations \(G_H(a,b)\), and an arbitrary finite real field
\(h\). Write \(m_a(h)=E_{H,h}\sigma_a\). For \(a\ne b\), set
\[
 p_\pm=P_{H,h}(\sigma_a=\pm1),\qquad
 m_b^\pm=E_{H,h}[\sigma_b\mid\sigma_a=\pm1].
\]
Both probabilities are positive. The exact binary conditioning identity is
\[
 \operatorname{Cov}_{H,h}(\sigma_a,\sigma_b)
 =2p_+p_-(m_b^+-m_b^-)
 =\frac{1-m_a(h)^2}{2}(m_b^+-m_b^-).
 \tag{RV1}
\]
It follows by inserting
\(m_b=p_+m_b^++p_-m_b^-\) and \(m_a=p_+-p_-\).
The two conditional means do not depend on the original field \(h_a\).

Ding--Song--Sun, Theorem 1.1, applied with a boundary consisting of \(a\),
gives
\[
 0\le m_b^+-m_b^-\le
 E_{H,0}[\sigma_b\mid\sigma_a=+1]
 -E_{H,0}[\sigma_b\mid\sigma_a=-1]
 =2G_H(a,b).
\]
The first inequality is finite FKG. The last equality uses zero-field
spin-flip symmetry and the actual conditional probabilities \(1/2\).
Consequently
\[
 \boxed{\quad
 0\le\operatorname{Cov}_{H,h}(\sigma_a,\sigma_b)
 \le G_H(a,b)\,[1-m_a(h)^2].
 \quad}
 \tag{RV2}
\]
For \(a=b\), RV2 is equality because \(G_H(a,a)=1\). A disconnected pair
has zero covariance by factorization, consistently with RV2.
Interchanging \(a,b\) also permits the smaller of the two variance
factors. No monotonicity along an arbitrary signed field ray is used.

This keeps a factor which can be discarded to obtain the usual
\(\operatorname{Cov}_h\le G_0\). It is already present in the proof of
DSS Corollary 1.3, equation (3.2); RV1--RV2 do not strengthen that theorem.

## 2. The exact original localized-field row

Retain the full Gaussian and the original magnetic normalization:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 C_R=E_{\beta_c}\Big(\sum_xw_R(x)\sigma_x\Big)^2,\quad
 \lambda_R=C_R/W_R,
\]
\[
 R\ge1,\qquad s>0,\qquad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),\qquad
 D=\frac{\chi_\beta}{\lambda_R}.
 \tag{RV3}
\]
All fields, current laws and hole quantities are at this fixed actual
subcritical \(\beta\). For every finite \(u\ge0\), define
\[
 b^{(u)}_x=\frac{u}{\sqrt{C_R}}w_R(x),\qquad
 m_0(u)=E_{\beta,b^{(u)}}\sigma_0,\qquad
 S_{\mathrm{loc}}(u)=\frac1{\lambda_R}
   \sum_y\operatorname{Cov}_{\beta,b^{(u)}}(\sigma_0,\sigma_y).
 \tag{RV4}
\]
This is the unweighted \(y\) susceptibility row at the actual
inhomogeneous Gaussian field. It is neither
\(\sum_yw_R(y)\operatorname{Cov}(\sigma_0,\sigma_y)/\lambda_R\)
nor the integrated homogeneous-field response \(q_R(s,u)\).

Applying RV2 on finite free containing graphs and then passing gives
\[
 \boxed{\quad 0\le S_{\mathrm{loc}}(u)
              \le D\,[1-m_0(u)^2].\quad}
 \tag{RV5}
\]
Here the passage is literal. The source \(b^{(u)}\) is summable at every
fixed \(R,u\), and the bounded spin exponential passes by the deterministic
source tail and local free-state convergence. Therefore the local
magnetizations and covariances converge. Finite GKS bounds each finite
zero-field \(G_H(0,y)\) by \(G_\beta(0,y)\); fixed strictly subcritical
susceptibility makes this an absolutely summable majorant for the
whole \(y\) row. This proves RV5 without differentiating any infinite
partition quotient or taking a uniform growing-field limit.

In the original finite measure
\[
 \nu(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(C_0^{12}),\qquad \nu(1)=D,
 \tag{RV6}
\]
EFNR identifies \(S_{\mathrm{loc}}(u)=\nu(\mathcal R_{b^{(u)}}^2)\).
The current component is the complete positive-count union component;
positive even counts and the physical root at \(y=0\) remain. The ratio
is the full zero-field-normalized Laplace ratio on its actual induced
complement. RV5 changes neither that law nor that denominator.

## 3. Finite energy fixes the size of this variance integral

The nearest-neighbor cubic lattice has at most six neighbors at the root.
On each finite free graph containing \(0\), the actual positive field
satisfies
\[
 \tanh b_0\le m_0(b)\le\tanh(b_0+6\beta).
 \tag{RV7}
\]
For the lower bound, compare the positive-field magnetization with the
independent-spin model by finite nonnegative-field GKS, restoring the
nonnegative couplings. For the upper bound, condition on all spins
except the root:
\[
 E[\sigma_0\mid\sigma_{x\ne0}]
 =\tanh\Big(b_0+\beta\sum_{x:x\sim0,\ x\in H}\sigma_x\Big)
 \le\tanh(b_0+6\beta).
\]
Take expectations. Both inequalities survive the fixed-source free limit.
All quantities in RV7 are nonnegative, so squaring preserves their order.

Since \(w_R(0)=1\), put \(t=u/\sqrt{C_R}\) and \(B=6\beta\).
The resulting actual variance bounds are
\[
 \operatorname{sech}^2(t+B)\le1-m_0(u)^2
                            \le\operatorname{sech}^2t.
 \tag{RV8}
\]
In particular its integral is finite, and elementary integration yields
\[
 \boxed{\quad
 \sqrt{C_R}(1-\tanh(6\beta))
 \le I_{\mathrm{var}}:=\int_0^\infty[1-m_0(u)^2]\,du
 \le\sqrt{C_R}.
 \quad}
 \tag{RV9}
\]
Thus the integral of this particular upper certificate,
\(D I_{\mathrm{var}}\), is between two fixed positive multiples of
\(D\sqrt{C_R}\), uniformly for all the permitted \(0<\beta<\beta_c\);
the lower multiple can be chosen \(1-\tanh(6\beta_c)>0\).

RV9 is a statement about the certificate. It does not imply
\(\int S_{\mathrm{loc}}\ge D\sqrt{C_R}(1-\tanh(6\beta))\);
RV5 points in the opposite direction for such an inference.
The ordinary root-cosh bound already gives the upper side
\(\int S_{\mathrm{loc}}\le D\sqrt{C_R}\). Retaining the actual root
magnetization in RV5 can improve a numerical value, but its integral
cannot by itself remove this scale factor.

## 4. The accepted CP small-loss use has a corresponding positive floor

This section uses the [separately accepted CP scalar comparison](clock-positive-integral-scalar-deletion-bound.md)
at its unchanged full-source scope.
It does not provide an independent vote for CP. Its body at formation is
\(\mathtt{d672225695cf09bb814de8f6e96ecfd10dbc0a0b}\), with SHA-256
\(\mathtt{348d1db2ce2f2d7b89e2bc8a03998af8d8b78c45cc0f703500d27983943c6d62}\).
Nothing in RV1--RV9 requires CP.

For the exact original loss \(r=\Delta_{C_0^{12}}(w_R)/C_R\),
one has \(C_R^{-1}\le r\le1\). CP proves at every finite \(u\ge0\)
\[
 \nu(e^{-u^2r})\le S_{\mathrm{loc}}(u).
\]
Its combination with RV5 gives the explicit upper certificate
\[
 \nu(r\le\eta)\le
 \mathscr U(\eta):=
 D\inf_{u\ge0}e^{\eta u^2}[1-m_0(u)^2]\le D
 \qquad(\eta>0).
 \tag{RV10}
\]
The last inequality follows by the allowed choice \(u=0\), when \(m_0=0\).
Every choice in the infimum is finite; no infinite field is inserted
into a fixed-parameter statement.

The actual finite-energy lower bound in RV8 places a floor on this
certificate. For \(t\ge0\),
\(\cosh(t+B)\le e^t\cosh B\). Hence
\[
 e^{\eta u^2}[1-m_0(u)^2]
 \ge \operatorname{sech}^2B\,e^{\eta C_Rt^2-2t}
 \ge \operatorname{sech}^2B\,e^{-1/(\eta C_R)}.
\]
The last exponent is the exact minimum of the real quadratic in
\(t\ge0\), attained at \(t=1/(\eta C_R)\). Therefore
\[
 \boxed{\quad
 \mathscr U(\eta)\ge
 D\,\operatorname{sech}^2(6\beta)\,e^{-1/(\eta C_R)}
 \ge e^{-1}\operatorname{sech}^2(6\beta_c)\,D
 \quad\text{when }\eta\ge C_R^{-1}.
 \quad}
 \tag{RV11}
\]
Thus throughout the threshold range not excluded by \(r\ge C_R^{-1}\),
optimizing this single-site-variance certificate over the entire
Gaussian field amplitude still leaves a fixed positive fraction of
the true total mass \(D\). Dividing the entire bound by \(D\) yields
the corresponding statement about its probability-row certificate.
The total mass cannot be dropped.

This is not a lower bound on \(\nu(r\le\eta)\). It rules out one specified
way of making its upper certificate vanish. At \(\eta<C_R^{-1}\), the
actual event is empty and RV11's last uniform lower constant is not
asserted.

## 5. Sources, actual reading and remaining work

The primary source is Jian Ding, Jian Song and Rongfeng Sun,
[A New Correlation Inequality for Ising Models with External Fields,
arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3).
For this investigation the exact PDF was downloaded, rendered and
actually visually read in full, pages 1--13, including the complete
Section 2 induction and Lemma 2.1, both Corollary 1.3 proofs, the
strong-spatial-mixing proof and Appendix A. That reading was complete
before 2026-10-12 14:33:49 UTC.
The local raw PDF is 250,590 bytes, SHA-256
\(\mathtt{576cd74f199f60ca643d40d18b7e3fc60726f608c43726fe40413e1acf7708be}\).
The paper's signed-ray monotonicity counterexamples are retained as
a scope boundary. Its Section 3 equation (3.2), not a guessed stochastic
ordering of sourced and vacuum currents, supplies RV1--RV2.

The complete fixed original-law inputs EFNR, M and D were fully read
from their immutable bodies at
\(\mathtt{388e0d5856a451fe6857237ffcade012a7a1a895}\).
Their respective blobs are
\(\mathtt{33db3c7b16e49cdc48149081f70bf2f6e1fd7d93}\),
\(\mathtt{5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df}\), and
\(\mathtt{a7ce6bd19d29859b790f7ce2e1350d34bf918acb}\).
D4--D5 already use the independent-vertex cosh factor.
The complete WR body at
\(\mathtt{33001d7c06465afb1673ad18b630f437c10499d0}\), blob
\(\mathtt{70c36f1b5b7bdc8be324fc0d98b77baa1ed9fd60}\), was fully read;
it already uses finite-energy bounds at the root for its distinct
actual-current counterexamples. No priority for finite energy,
root-cosh suppression, or the published DSS theorem is claimed.

The new deduction recorded here is their precise scope in the true
localized Gaussian susceptibility row: RV9 and RV11 show why the
retained single-spin variance does not by itself pay an improved
scale integral or vanishing small-loss certificate. Bounds using an
actual collective regional response, or additional complete-component
geometry, remain possible routes and are not refuted here.
No bound for the original joint cardinality/loss remainder or uniform
inverse-loss upper moment has been obtained.

No mathematical numerical program, simulation, graph scan or symbolic
calculation was executed. The only programs downloaded, rendered,
searched or identified source documents. The [complete independent review](review-dss-root-variance-certificate-finite-energy-floor.md)
and actual author acceptance are preserved; no original Binder floor,
non-Gaussianity, fixed pure power, full-mesh uniqueness or conformal
covariance conclusion is asserted.
