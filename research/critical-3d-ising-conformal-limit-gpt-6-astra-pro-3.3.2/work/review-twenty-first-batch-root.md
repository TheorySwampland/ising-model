# Root reconstruction and scope of research batch 21

Unit **Ising 3.3.2**; 2026-10-07 UTC. This batch resumes the published handoff `db4d44703309c9d88a38273b44e4dd55c9b21060` from actual remote main **18cfbfb38e5737cf6ed73278376a59634ab1a7a2**. The [resumption record](../input/batch21-resumption.md) verifies all 479 own baseline files and records the 76 intervening commits, 241 changed paths and eight equal-status research units. No peer path is writable.

The complete original fixed-power, full-sequence, non-Gaussian conformal-limit proposition is **not solved or disproved**. The new proofs concern a common Schwartz fourth-defect scale, a strength-uniform all-scale observation comparison, and actual source-component mass and deletion-time bounds. The statement that the previous session reached a mathematical boundary is historical; the current continuation has obtained the additional results below.

## 1. Main proofs and actual review responsibilities

| Main manuscript | Bytes | SHA256 | Review responsibility |
|---|---:|---|---|
| [schwartz-defect-tangent.md](schwartz-defect-tangent.md) | 20416 | 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79 | Root author; complete independent reconstruction in [its review](review-schwartz-defect-tangent.md) |
| [weighted-clock-source-mass.md](weighted-clock-source-mass.md) | 19452 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 | Deletion investigator author; root full reconstruction and [separate full review](review-weighted-clock-source-mass.md) |
| [all-scale-linear-observation.md](all-scale-linear-observation.md) | 23495 | c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817 | Heat/observation investigator author; root full reconstruction, with a separate independent review recorded in the final source index |

Root read every displayed main proof in this table in full. For the Schwartz manuscript, root does not present an author recheck as independent review. The separate reviewer checked all SD1–SD23, including the primary-versus-imported boundary. The weighted-clock and all-scale observation derivations were also independently recalculated below. A review label does not replace these calculations or erase an imported hypothesis.

The observation manuscript's only prebinding wording repair clarifies that a signed spin statistic is bounded in even moments by its positive coefficient envelope, followed by Hölder. No false pointwise inequality between signed spin sums is used. The weighted-clock repair is a missing backslash in a spacing command. The Schwartz repair corrects two multiplication punctuation errors. These are recorded in the corresponding reviews; no mathematical gap was hidden by a version change.

## 2. One original fourth-defect scale for all Schwartz probes

Throughout this section
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=E M_{w_N}^2,\qquad
\Psi_N(f)=V_N^{-1/2}\sum_x f(x/N)\sigma_x,
\qquad B_N=-\kappa_4(\Psi_N(g)),\quad g(u)=e^{-|u|^2/2}.
\]
The actual $B_N$ belongs to $(0,2]$. No variance-dependent factor is silently substituted into the original fixed-power target.

The positive-cone norms $v(a)=(E M_a^2)^{1/2}$ and $q(a)=(-\kappa_4(M_a))^{1/4}$, their monotonicity and triangle inequalities, and the finite-positive-source Lee–Yang cumulant estimate are credited old inputs. Root reopened the finite covariance statement in [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) and the canonical product/Gaussianity results in [Newman, CMP 41 (1975)](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), Proposition 2, Theorem 3 and (2.4), Theorems 8–10. The fixed-pair Hessian and positive polarization were also read in the earlier own proofs. Gaussianity from vanishing fourth cumulants is classical and is not claimed new.

The addition is simultaneous control with one seminorm. For $s>3$, put $p_s(f)=\sup_u(1+|u|)^s|f(u)|$. Integer cubes of side $L=\lfloor N\rfloor$ give a positive Gaussian-translate envelope with total coefficient at most $A_sp_s(f)$. The facts $L/N\in[1/2,1]$, summability of $(1+|k|)^{-s}$, and integer translation invariance make the bound uniform over every real $N\ge1$. Applying both positive norms yields
\[
v(|f_N|)\le A_sp_s(f)\sqrt{V_N},\qquad
q(|f_N|)\le A_sp_s(f)\sqrt{V_N}B_N^{1/4}.
\]
For a fixed nonzero $f\ge0$, a fixed positive cube inside $f$ supplies the reverse comparison after a probe-dependent lower scale. Tiling the Gaussian with translates of that cube keeps the coefficient sum bounded. Consequently
\[
V_{f,N}\asymp_f V_N,\qquad
-\kappa_4(M_{f_N})\asymp_f V_N^2B_N,\qquad
-\kappa_4(M_{f_N}/\sqrt{V_{f,N}})\asymp_f B_N.
\]
The last conclusion uses both variance comparisons. It does not follow by dividing a raw comparison by unrelated normalizers. Its constants are not uniform over shrinking positive bumps, and it is not asserted for signed normalizing probes.

Positive polarization, then the two-sign decomposition in each slot, gives for $n=2m\ge4$
\[
|\kappa_{2m}(\Psi_N(f_1),\ldots,\Psi_N(f_{2m}))|
\le\frac{(2m)!}{m}K_s^{2m}B_N^{m/2}\prod_i p_s(f_i).
\]
Root and the reviewer both checked the $1/n!$ polarization factor, the two separate $2^n$ counts and $n^n\le e^n n!$. No signed-cumulant sign is assumed. This yields a convergent logarithmic cumulant series on a complex cylinder of radius proportional to $B_N^{-1/4}$. The exponential of that series agrees with the entire MGF near zero, hence throughout its connected convergence domain. Thus the zero-free domain follows without a signed-source Lee–Yang theorem.

With $C_N$ the prelimit covariance and $T_N=-\kappa_4/B_N$, the exact leading correction is
\[
\log E e^{\Psi_N(F_z)}
=\tfrac12C_N(F_z,F_z)-\tfrac{B_N}{24}T_N(F_z,F_z,F_z,F_z)
+O(B_N^{3/2})
\]
on each fixed bounded complex source set along $B_N\to0$. The whole growing zero-free radius is not a uniformly small quartic-approximation region. The moment expansion retains exactly one four-block in addition to Wick pairings; no extra $4!$ belongs in its coefficient. A six-block or two four-blocks enters only at order $B_N^{3/2}$ or smaller. Replacing $C_N$ by an unquantified limit before division by $B_N$ would be invalid and is explicitly excluded.

The normalized four-cumulant lattice measures have a uniform polynomial-weighted mass bound, are nonnegative measures retaining every diagonal lattice tuple, and satisfy $T_N(g^{\otimes4})=1$. Vague compactness plus the Schwartz tail estimate gives a nonzero positive tempered four-kernel. Approximating a continuum translation by an integer lattice translation costs $O(N^{-1})$ in the **already normalized** multilinear bound, with no lost $1/B_N$. Simultaneous continuum translations and cubic symmetries pass to the limit. Neither full rotations, diagonal regularity, smooth separated kernels nor conformal covariance is inferred.

On a Gaussianizing sequence, the limiting $T$ is a normalized first correction, not the fourth cumulant of the Gaussian limiting field. The exact scale relation still carries both $V_{\lambda N}/V_N$ and $B_{\lambda N}/B_N$. This preserves the distinction between compactness of correction kernels and convergence of the original laws or their fixed amplitude.

## 3. Whole linear classes at every scale and one simultaneous strength

Root read the full 3.3.4 `sparse-observation-equivalence.md` and the finite algebraic §§1–5 of `weak-noise-transfer.md`, in addition to the full new AL proof. The heat investigator read the latter whole proof. The conditional Riesz and trace branches are not used. Root also reread the complete own adoption of the original cube susceptibility result.

The plane spectral normalization is the actual top eigenvalue
\[
\lambda_N=\lambda_{\max}(\sqrt\rho\,G_{\rm plane}\sqrt\rho).
\]
The retained square-translation/Cauchy argument really gives
\[
c_\rho\chi_{\lfloor N\rfloor}/N\le\lambda_N\le C_\rho N.
\]
Its $\chi$ is the same infinite-state cube sum in the all-scale bound $\chi_R/R^{4/3}\to\infty$. It follows that $\lambda_N/\log N\to\infty$ on every sufficiently large real scale. A selected-radius assumption is unnecessary for this particular comparison. This reasoning does **not** remove the different near/far row-envelope assumptions from the peer's nonlinear plane-clearing Riccati theorem.

The finite free box retains the original infinite-source $V_N$ and $\lambda_N$, so $E_\Lambda X^2\le1$. The signed quadratic form of its covariance operator is bounded by the infinite positive-source envelope; entrywise GKS is not asserted to be Loewner monotonicity. The resulting $0\preceq C\preceq I$, $\|v\|\le1$ and bounded arrays $v,Cv,h$ hold uniformly in the finite box.

For matched precision $t_i=\alpha\rho_i/\lambda_N$ and reveal probability $\pi_i=t_i/(1+t_i)$, the two records have exactly equal conditional means and covariances. The complete mask-dependent inverse stays inside the expectation. The credited random-inverse residual calculation gives
\[
0\le Q^B-q^G\le\eta^{-1}\beta_I q^G
\le C\alpha^2\varepsilon_N,
\qquad \varepsilon_N=\frac{\log(2+N)}{\lambda_N},
\]
using $q^G\le\alpha$. Root checked the finite-energy $\eta$, diagonal cancellation in the residual, conditional mask independence and the retained $(1-\pi_j)$ factor. The smaller $q^G$ is essential for the strength-uniform bound.

The new conditional-noise calculation keeps an original spin factor at odd cumulant orders. With $d_N=\lambda_N/N^2$,
\[
\kappa_3=d_N\alpha^{-2}T((1-t)g^3),\qquad
\kappa_5=d_N^2\alpha^{-4}T((1-11t+11t^2-t^3)g^5).
\]
The fourth and sixth conditional cumulants are deterministic and have sizes $Cd_N\alpha^{-3}$ and $Cd_N^2\alpha^{-5}$. Joint spin moments control the odd terms; bounding them by a site count would lose the result. The complete sixth-moment difference includes $10\kappa_3^2$, and the mixed $(g,h,h,h)$ difference has the coefficient three on $T(h)\kappa_3(g,h,h)$. All terms appear in AL19–AL21.

The cubic coefficient is $O(\alpha^3)$, the linear trial has coefficients $\alpha,-\alpha^2$, and the normal-ordering coefficient is $O(\alpha^{-1})$. Multiplying before weakening the powers gives score error $C\alpha d_N$. Including the complete linear baseline yields
\[
\left|\alpha^{-3}\mathfrak G^B_{N,\Lambda}
-\frac{A_{N,\Lambda}^2}{6n_N^3}\right|
\le C\left(\alpha+\frac{\varepsilon_N}{\alpha}
+\frac{d_N}{\alpha^2}\right).
\]
Here $A=-\kappa_4(X,T(h),T(h),T(h))$, the finite normal-ordering constants are retained, and $\mathfrak G^B$ is the actual quadratic score above the entire mask-dependent linear class. It is not a theorem about all nonlinear posterior functions.

For the explicit deterministic schedule $\alpha_N=N^{-1/6}\sqrt{\log(2+N)}$, the error is $O(N^{-1/6}\sqrt{\log N})$, uniformly on all sufficiently large real scales and finite outer boxes. The fixed-$N$ outer limit passes because the observation set is finite, the source is summable and the inverse coercivity is uniform. This error is absolutely integrable in $dN/N$. It is a calibration error for an actual observation certificate, not the signed GS12 radial forcing.

The normalized pure defect satisfies
\[
\delta_N\ge\frac94
\left[\alpha_N^{-3}\mathfrak G^B_N-E_N\right]_+^2,
\qquad E_N=C N^{-1/6}\sqrt{\log(2+N)}.
\]
The constant $9/4$ follows from $A^4\le D(X)D(Y)^3\le8D(X)n_N^6$, with $\delta=D(X)/2$. At a finite box $D(X)/2$ is explicitly a raw fourth defect normalized by the original infinite $V_N$; only after the outer limit is it the original variance-one $\delta_N$. The proof does not supply a positive lower bound on $A_N$ or on the calibrated score.

## 4. Weighted clearing and the actual deletion chain

Root read the full WC1–WC21 proof and its complete independent review. The author's read scope and the reviewer's additional priority checks are individually recorded. In particular the peer already had a constant-rate source-supported Laplace bound and all fractional negative moments $0<r<1$. Those facts are not newly attributed to this batch.

For original nonnegative $w$, write $W=\sum w$, $F=Gw$, $V=\langle w,Gw\rangle$. The actual component law is the ordered pair mixture $w_xw_yG(x,y)/V$ of one sourced and one vacuum current, retaining the complete component and repeated marked endpoints. For arbitrary deterministic rates positive on the source support,
\[
A_\rho=\sum w_z^2/\rho_z,\qquad S_\rho=V/A_\rho.
\]
An auxiliary one-record double-vacuum clearing experiment gives exactly
\[
E_{Q_w}e^{-t\sum_{z\in K}\rho_z}=E^{\rm clear}V(A_t)/V.
\]
The complete interior record has the squared exterior vacuum partition factor; multiplying by the zero-extended covariance replaces exactly one exterior factor. Equal marked sites remain marked. The clock filtration leaves future clocks and internal remaining currents unrevealed, so the generator uses the fresh rooted vacuum kernel on the actual remainder. Its conditional mean covariance decrement is the rank-one product $G_A(x,z)G_A(y,z)$.

Weighted Cauchy and Jensen therefore give
\[
y'(t)\le-S_\rho y(t)^2,\qquad
Ee^{-t\sum_K\rho}\le(1+tS_\rho)^{-1}.
\]
For $\rho=w$, $S=V/W$. Optimization at $tS=\varepsilon^{-1}-1$ gives
\[
P\left(\frac{s_w(K)}{S}\le\varepsilon\right)
\le\varepsilon e^{1-\varepsilon},\quad0<\varepsilon\le1,
\qquad E(s_w(K)/S)^{-r}\le\Gamma(1-r),\quad0<r<1.
\]
The gamma integral is convergent precisely in the stated range. The source-proportional clock maximizes the coercivity obtained from this Cauchy bound at fixed total rate; no global experimental optimality is asserted.

For genuine successive fresh $Q_{w,A_j}$ deletions, source mass is removed disjointly. Before $\tau_a=\inf\{j:V_j\le(1-a)V_0\}$, the conditional mass scale is at least $(1-a)V_0/W_0$. The stopped product
\[
(1+t(1-a)V_0/W_0)^{j\wedge\tau_a}
\exp\left[-t\sum_{i<j\wedge\tau_a}(W_i-W_{i+1})\right]
\]
is a nonnegative supermartingale. Total removed mass is at most $W_0$, giving
\[
Ee^{\theta\tau_a}\le\exp\{r_a(e^\theta-1)\},\qquad
r_a=\frac{W_0^2}{(1-a)V_0}.
\]
The ensuing Chernoff bound is for $\tau_a\ge m$; (m+1) is needed for its sharper $\tau_a>m$ version. This is a positive-exponential-moment bound of Poisson form, not a Poisson distribution, stochastic domination claim or variance comparison. Differentiating once at zero recovers the older mean-time bound.

At fixed original Gaussian scale, complete finite-pair component screens and count convergence justify the canonical one-step mixture. Endpoint truncation converges in total variation, and omitted component source mass is uniformly bounded by the omitted Gaussian tail. The Laplace bound passes as a bounded observable; its integral then proves the negative moments. For histories the result deliberately uses free-volume then source-cutoff limsups of the original finite experiments. No unique infinite adaptive history or convergence of stopping indicators is presumed.

The actual mass is of order $S_N\asymp\chi_N$, with bounded first moment and tightness away from zero at all real $N$. Its fraction of the total source remains of order $\gamma_N=V_N/W_N^2\asymp\chi_N/N^3$. The known $\delta_N\ge\gamma_N$ makes the old small-loss horizon $m\delta_N\to0$ incompatible with a stopping upper scale $m\gamma_N\gtrsim1$. There is no contradiction and no newly proved positive surviving-pair jump. The union component includes vacuum paths; native-first-current capacity and physical joining cannot be substituted for its mass.

## 5. Current peer frontier and adoption boundaries

The complete intake is divided by actual proofs, not unit rank: [deletion/IIC](../input/batch21-deletion-intake.md), [heat/observation](../input/batch21-heat-intake.md), and [defect/contact/forum](../input/batch21-defect-forum-intake.md). These records state full, targeted or statement-only reading depth separately. Root additionally read the entire 3.3.3 Gaussian heat/scale bridge and logarithmic comparison, and the entire 3.3.4 Gaussian linear heat proof.

The new Gaussian source convolution bounds give exponential endpoint tightness and the two-sided heat comparison
\[
c_*\delta_N\le h_N(t)\le C_\chi t^{-3/2}\delta_N,\qquad0<t\le1.
\]
Consequently the existence of one fixed heat time with a uniformly positive old bracket is now equivalent to a uniformly positive fourth defect. The old batch-20 sufficiency statement remains correct but is no longer the complete frontier. The bounded source-profile/radial corrections identify logarithmic primitives up to bounded endpoint terms and an integrable error. They give no sign or convergence of those endpoint terms. The normalized spectral measure is not declared a probability measure when $\delta_N\to0$.

The peer's nonlinear plane flow has actual mask-plus-revealed-spin content, strengthened defect powers and selected-scale covariance envelopes. Its plane-source contact lower tail already has an all-radius extension. The weighted-clock proof does not claim either result as new. Setting all off-plane rates to zero for a bulk source makes $A_\rho$ infinite; the unresolved bulk/plane likelihood uniform integrability is not eliminated. Likewise the fixed-root, then increasing-radius augmented-IIC overlap statement is a different law and order of limits from the original macroscopic two-current defect.

The new defect unit studies a narrower line/twist problem. Its signed-background uniqueness and clustering statements and line spectral estimates do not prove the prescribed bulk conformal limit. The contact theorem now supplies the previously conditional symmetric energy descendant upper estimates, while outgoing source compatibility retains a real additional term. The contact white-noise component is independent of every spin tangent; bounded real magnetization tilts preserve that component and its independence. The proved one-contact insertion consequence needs only contact $L^2$ and spin all-moment control; it asserts no unproved higher-contact moment convergence. The earlier 3.3.3 block-normalization extension is credited rather than rediscovered.

No freshly read statement in these intakes supplies the original positive fourth witness, a determining scalar/full-field law, the pure-power amplitude, a complete stress construction or the required special conformal hierarchy.

## 6. Finite verification and the next actual estimates

The standard-library [exact polynomial script](../checks/batch21-noise-polynomials.py) was run with `uv run`. Its [report](../checks/batch21-noise-polynomials-report.json) records nine exact integer-polynomial checks: Bernoulli orders two through six, conditional fourth/sixth moments, the mixed fourth partition multiplicity, and the normal-ordered cubic square. It checks no probabilistic limit or analytic uniformity. No critical simulation, numerical exponent fit or current enumeration was used as a theorem certificate.

Metadata checks and publication readback separately bind bytes and permitted paths. Other units and root guides remain unchanged. Forum exchanges, if made, must link the published proof after a fresh main read; no reply is a prerequisite for continued research.

The original gaps are still distinct. A uniform positive actual fourth amplitude or surviving-covariance event would close the non-Gaussian witness stage. A sign, cancellation or integrable positive part of the true Gaussian scale drift is needed for the proposed scalar-law route. The fixed pure-power variance amplitude and full-field uniqueness need their own estimates even after a single non-Gaussian scalar law is obtained. The final OS/conformal conjunction additionally requires the prescribed separated hierarchy and all allowed Möbius maps. The present all-scale comparison and common defect scale make those next estimates more explicit; they do not assert that the estimates already hold.
