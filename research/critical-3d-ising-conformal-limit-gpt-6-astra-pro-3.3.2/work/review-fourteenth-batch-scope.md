# Fourteenth batch scope: complete sources, critical annuli and the surviving signed primitive

Research date: 2026-10-06. Independent unit 3.3.2. This is the root investigator's mathematical scope review for the fourteenth natural research batch. All seven main author manuscripts were read completely, including the final changes recorded in their reviews. The original fixed-power, full-sequence non-Gaussian conformal-limit proposition remains open.

## 1. The unchanged target and the status of this batch

The [fixed target](../input/problem.md) concerns one prescribed model: the infinite-volume critical free, zero-field, unit-coupling nearest-neighbor Ising state on \(\mathbb Z^3\). It asks for one exponent \(\Delta_\sigma\in(1/2,1)\) and one constant \(c>0\) such that
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
converges for every real mesh \(a\downarrow0\), without extraction, in the strong Schwartz dual, with all real Schwartz mixed moments. Non-Gaussianity, the complete scalar OS conjunction, smooth separated correlations, the exact two-point normalization, and all permitted Möbius maps are further obligations.

This batch proves actual-model constraints on the Gaussian variance and complete source laws. Its main new probabilistic theorem is a quantitative local current limit for the entire odd Taylor source at bounded positive tilt, on windows growing as \(N^\delta\) for every \(\delta<1/3\). A second new statement removes the near part of the actual surplus radial flow with an absolutely summable error while keeping its original mass. These statements address genuine previously missing estimates. Neither supplies the surviving signed radial primitive or a unique continuum spin field.

The mathematical input checkpoint was 9996b6f663059cc14f1e9d1d6adf0dee2839449c. All 203 existing own-unit file identities agreed with the prior published own content at 838bf2522e1695c77efdb9f81b54dd37334822e6. A bounded later proof screen at ebfb540c78310f8b4ed4da2ea20fb96508fa8633 supplied separately audited pair-IIC and pin-flux manuscripts from peer unit 3.3.3. The final bounded mathematical screen at 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61 records the independent critical-annulus overlap and the corrected odd-source annular deficit, with their complete adoption audits and the further consequences described in Section 8. All 203 own-unit entries were still unchanged there. Every peer remains an equal-status read-only source. Publication uses a newly checked remote parent and preserves unrelated paths.

## 2. The actual variance has a nonlinear past-record constraint

Use one fixed native covariance \(G\), and define
\[
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad
V_N=\left\langle\left(\sum_xe^{-|x|^2/(2N^2)}\sigma_x\right)^2\right\rangle .
\]
The previously proved uniform Gaussian square completion gives
\[
V_N=\pi^{3/2}N^3H_N[1+O(e^{-cN^2})].
\]
For fixed \(a>1\), set
\[
\mathcal M_a(N)=\max_{1\le R\le N}\frac{H_R}{R^a}.
\]
The [past-record proof](gaussian-amplitude-record.md) and its [independent review](review-gaussian-amplitude-record.md) establish
\[
\boxed{H_N^{2a-1}\mathcal M_a(N)\ge c_aN^{2a}.}
\tag{BS1}
\]
The proof keeps the nonlinear cutoff \(\min(1,Du^a)\) in the exact Gaussian radius-memory integral, where \(D=N^a\mathcal M_a(N)/H_N\). Replacing that cutoff by a linear bound would lose the power \(D^{1/a}\) that gives (BS1). The short-width part \(uN<1\) is bounded separately.

At \(a=3/2\), \(y_N=H_N/N^{3/2}\) obeys
\[
y_N^2\max_{1\le R\le N}y_R\ge c.
\]
A small present amplitude must be accompanied by a sufficiently large past record. The manuscript also locates every maximizing radius and derives
\[
\frac2{\alpha_-}+\frac1{\alpha_+}\le2,\qquad
\alpha_\pm=\liminf/\limsup_{N\to\infty}\frac{\log H_N}{\log N}.
\]
Its fixed-head argument shows that, for \(1<a\le2\), the additional assumption \(H_N=o(N^a)\) implies
\[
H_N/N^{2a/(2a-1)}\longrightarrow\infty.
\]
The \(a=2\) special consequence already retained in the earlier susceptibility proof is credited as such. No exponent limit, regular variation or finite nonzero amplitude is inferred from these inequalities.

The [Green localization proof](green-localization-critical-flux.md), with [complete independent review](review-green-localization-critical-flux.md), tests whether the earlier covariance comparison can be supplied with its natural finite-volume Green family. For a positive mixture of killed massive nearest-neighbor resolvents,
\[
\sum_{\partial_E\Lambda_n}C_*^{\Lambda_n}(0,u)
\le\frac{15}{2}\frac{H_*(n)}{n^2}.
\tag{BS2}
\]
The finite native critical Ising flux is at least \(1/\tanh\beta_c\). Consequently any corresponding domination loses at least a constant times \(n^2/H_*(n)\); it cannot have a uniform constant when \(H_*=o(n^2)\). Fixed finite diagonal normalization does not remove this loss. The Neumann alternative has a distinct zero-mode and limit-order obstruction, with the one-vertex exception stated explicitly.

This is a precise obstruction to that chosen Green localization. It is neither a critical Ising counterexample nor an assertion that every native covariance argument must fail. The genuine finite-volume Gibbs compatibility remains information beyond the previously extracted bulk covariance conditions.

## 3. A critical regular-annulus theorem with the correct moving-radius quantifier

The [critical regular-annulus proof](critical-regular-annulus.md), and its [complete independent review](review-critical-regular-annulus.md), combine the retained native lower growth \(\chi_R\ge cR^{4/3}\) with a single all-ratio sliding inequality
\[
\frac{\chi_T}{T^2}\le C_{\rm sl}\frac{\chi_R}{R^2}\qquad(T\ge R\ge1).
\]
For every fixed \(\gamma>3/2\), there are constants \(c_\gamma,C_\gamma,N_\gamma>0\) such that, whenever \(Q\ge N_\gamma\) and \(1\le r\le Q^{1/\gamma}\), at least
\[
c_\gamma\log(Q/r)
\]
dyadic radii in \([r,Q/2]\) satisfy the four common ordinary critical regularity properties. Any fixed separation factor can also be imposed with only a constant-factor loss in this count.

The proof is explicit. With
\[
a_\gamma=\frac{4\gamma/3-2}{\gamma-1}>0,
\]
the native lower and upper susceptibility bounds give \(\chi_Q/\chi_r\ge c(Q/r)^{a_\gamma}\). In a multiplicative block decomposition, a bad block grows by less than two and any block grows by at most one fixed number. Taking the block ratio sufficiently large forces a logarithmic number of good blocks. Both moving endpoints lose only constants. The size condition \(Q\ge N_\gamma\) absorbs those losses uniformly because \(\log(Q/r)\ge(1-1/\gamma)\log Q\).

At each good scale the proof supplies annular comparability, a relative gradient estimate, shell susceptibility growth and a fixed exterior covariance drop. The gradient is reconstructed from the positive quadratic transverse transfer form \(q(k)+G((k,b))\); no positive spectral measure for an off-axis entry alone is assumed. An enlarged annulus and a separate short-path/long-distance argument handle floors and the central hole. The exterior drop holds at every farther point, without an artificial outer cutoff.

For a selected regular radius \(R\), write \(g_R=G(Re_1)\). Its susceptibility denominator satisfies
\[
g_R\asymp\chi_R/R^3,\qquad
\boxed{\frac{\chi_N/N^3}{g_R}\le C_\gamma R/N\quad(R\le N).}
\tag{BS3}
\]
This is the decisive cancellation for the full-source argument. An additive ordinary-leg perturbation of order \(\chi_N/N^3\) becomes a relative perturbation of order \(R/N\), using the actual annular denominator.

The primary general regular-scale theorem has \(\gamma>2\). The new \(\gamma>3/2\) statement is proved here using the stronger retained critical susceptibility input. It is not attributed to the primary theorem and makes no endpoint or near-critical assertion.

## 4. The entire odd Taylor source has a quantitative local current limit

Set
\[
f_N=V_N^{-1/2}e^{-|x|^2/(2N^2)},\quad
Y_N=f_N\cdot\sigma,\quad
M_N(z)=\langle\cosh(zY_N)\rangle,\quad
\mathcal H_{N,x}(z)=\langle\sigma_x\sinh(zY_N)\rangle .
\]
The complete odd source assigns an ordered list \(P=(p_1,\ldots,p_m)\), \(m\) odd, and a current the mass
\[
\frac{z^m\prod_i f_N(p_i)\,g_{\{x\}\triangle A(P)}}
{m!\,\mathcal H_{N,x}(z)}
\,d\mu_{\{x\}\triangle A(P)}.
\tag{BS4}
\]
Here \(A(P)\) reduces parity, while the occurrence list and its factorial retain every repetition. Denote the first-current marginal by \(\mathsf Q_{N,x}^z\).

The [full ghost-annulus proof](full-taylor-ghost-annulus.md), its [complete independent review](review-full-taylor-ghost-annulus.md), and the separate [finite field-removal reconstruction](review-ghost-field-removal.md) establish
\[
\boxed{
\sup_{\substack{\|x\|_\infty\le AN,\ 0<z\le Z\\1\le n\le N^\delta}}
\operatorname{TV}\!\left(
\mathsf Q_{N,x}^z|_{E(x+\Lambda_n)},
\mu_{x\infty}|_{E(x+\Lambda_n)}
\right)
\le C_{A,Z,\delta}(\log N)^{-1/2},
\quad 0<\delta<1/3 .
}
\tag{BS5}
\]
Every observed edge retains its complete integer count. This is uniform at fixed bounded positive tilt, and an independent ordinary vacuum current may be attached on both sides.

The proof has four indispensable ingredients.

* Add a ghost vertex with couplings \(zf_N(y)\). Its pair source \(\{x,g\}\) represents all odd Taylor orders exactly, with raw partition \(\mathcal H_{N,x}\). A full augmented vacuum is an auxiliary current only.
* A restricted labeled-strand switch compares the augmented pair to a mixture of annular pair sources. A finite two-hit inequality and the true \(\mathcal H_v/\mathcal H_x\) ratios control the second moment under one finite law. Equations (BS3) and the Gaussian source profile make its extra error \(O(M/N)\).
* For an ordinary even source set \(A\), a second finite switch exchanges all ghost strands between \(\mu_A^h\otimes\mu_\varnothing\) and \(\mu_A\otimes\mu_\varnothing^h\). The switched subset has empty boundary and avoids the observed ordinary edges. The exact mass ratio is \(g_AM/\langle\sigma_A\cosh(zY_N)\rangle\). Boundary entry and direct ghost entry are estimated separately; neither ghost edges nor even multiplicities are discarded.
* The resulting ordinary annular mixture is compared to the established critical IIC using the completely audited fixed-family estimate from the peer pair-source proof. This takes an auxiliary endpoint to infinity with the annuli held fixed. It imposes no additional relation between that auxiliary endpoint and the Gaussian width \(N\).

Together these give the finite-window bound
\[
C\left[L^{-1/2}+\sqrt{M/N}+n^2/r\right].
\tag{BS6}
\]
For any \(\delta<1/3\), choose \(\gamma>3/2\), \(2\delta<\alpha\), and \(\gamma\alpha<\beta<1\), and put \(r=N^\alpha\), \(M=N^\beta\). The critical abundance theorem gives \(L\ge c\log N\), while the other two errors decay as powers.

The limit order is part of the theorem. Finite ordinary volume is exhausted with the source cutoff fixed; the cutoff is then removed with the original \(V_N^{-1/2}\); only afterward are the complete Gaussian profile estimates applied. The variance estimate is an iterated upper limit of finite variances, not an unproved identity for a global connectivity observable at infinity. Local full-count convergence follows from the source-independent conditional count kernel at fixed edge parities. No infinite-strand involution or unrestricted connectivity-event limit is assumed.

The original peer pair theorem at ebfb540c retains its own \(\delta<1/12\) scope; the separately audited later critical-annulus upgrade at 8c2ad838 gives the peer pair range \(\delta<1/9\), as recorded in Section 8. Equation (BS5) is a new proof for the complete Taylor marginal. It bypasses the older joint inner/exterior modulus for this marginal; it does not establish a rate for that stronger joint modulus.

## 5. Polynomial densities now yield two-sided local divergence convergence

The separately frozen [complete polynomial-density proof](full-taylor-polynomial-density.md), its [independent review](review-full-taylor-polynomial-density.md), and the [finite-cube adoption audit](review-finite-cube-source-adoption.md) establish an explicit likelihood bound.

For a local cube of radius \(R\le bN^{1/36}\), remove the subprobability in which any odd-source occurrence lies within distance \(d\ge R\) of the root. Keep the original denominator in the remaining local law \(q^{\rm far}\). Relative to the local IIC law \(\pi\),
\[
c_ZR^{-35}\rho_{\rm lin}\le
F=\frac{dq^{\rm far}}{d\pi}\le C_{A,Z,b}R^{35},
\]
where \(\rho_{\rm lin}\) is the retained linear-source mass ratio and tends to one when \(d=R\) grows logarithmically.

The exponent 35 is obtained from the actual finite-cube polynomial lower bound and a coefficientwise full Taylor partial-pairing sum. The lower inequality uses reverse Simon–Lieb with its original bulk denominator. All factorials and boundary products remain present, along with the exact exterior-source numerator and the original full-source normalizer.

Put \(p=q^{\rm far}(1)\), \(\Delta=1-p\), \(\widetilde q=q^{\rm far}+\Delta\pi\), and \(q^{\rm cond}=q^{\rm far}/p\). Combining (BS5) with the two density bounds gives, for
\[
R=\max\{1,\lfloor(\log N)^\zeta\rfloor\},\qquad 0<\zeta<1/70,
\]
\[
\begin{aligned}
&\chi^2(\widetilde q\Vert\pi)+\chi^2(\pi\Vert\widetilde q)
+\chi^2(q^{\rm cond}\Vert\pi)+\chi^2(\pi\Vert q^{\rm cond})\\
&\hspace{2em}\le C(\log N)^{35\zeta-1/2}+o(1)\longrightarrow0.
\end{aligned}
\tag{BS7}
\]
Both relative-entropy orientations also tend to zero. The reverse divergence costs one inverse lower-density factor, not the product of both density constants.

This is an unconditional fixed-positive-tilt conclusion for these repaired or far-conditioned local laws. The earlier density manuscript's abstract growing-window modulus condition remains a valid historical conditional statement; the new ghost argument supplies a different route to (BS7). The actual unconditioned law has a positive finite-\(N\) parity-singular component from the one-label list at the root. Only its TV convergence is asserted.

## 6. Actual surplus sources: isolation and exact radial mass cancellation

The even surplus law \(\mathcal R_{N,z}\) retains an ordered even list, both complete currents and the actual selected index \(I\), with weight \(c_I-2\) and denominator
\[
W_f(z)=M_f(z)D_f(z),\qquad
D_f(z)=z^2v_f-zM_f'(z)/M_f(z).
\]
It is different from the odd law (BS4). The variance \(v_f\) must be retained when the source is widened.

The [complete separation proof](complete-source-separation.md) and its [independent review](review-complete-source-separation.md) distinguish all close pairs from close pairs containing the actual selected occurrence. With \(L_b^I=\sum_{j\ne I}b(p_I,p_j)\), \(\ell=Gf\), and
\[
C_b(f)=\sum_{x,y}b(x,y)f_xf_y\ell_x\ell_y,
\]
the decisive positive-coefficient bound is
\[
W_fE_{\mathcal R_{f,z}}L_b^I\le z^4M_fC_b(f).
\tag{BS8}
\]
There is no covariance-decoration term for the selected occurrence. For all pairs that term survives as \(z^2A_bW_f\), with no inverse-Binder cost, and the remaining coefficient is \(z^4(4+z^2v_f)M_fC_b\).

After the full order/cloud exponential weight, these inequalities give normalized bad-event bounds which are logarithmically integrable for all-pair radii \(N^\alpha\), \(\alpha<2/3\), and selected-occurrence radii \(N^\alpha\), \(\alpha<3/4\). The endpoint logarithmic and adaptive versions are proved separately. Conditioning retains the actual selected index and both biased current colors.

The [marked local proof](marked-source-local-comparison.md) and its [complete independent review](review-marked-source-local-comparison.md) also give a one-sided density bound \(CR^{35}/B_N\) against an explicitly chosen Gaussian-root/vacuum/IIC reference. The nonlocal surplus weight is bounded before any current factorization. The reference is not the actual selected-root marginal, and a normalized local mixing conclusion for the surplus law is not inferred.

For the original radial flow, keep the unnormalized numerator in (BS8). With \(g=V_N^{-1/2}w_{\sqrt2N}\), \(s=e^\theta z\), and \(Q_N=\sum_i|p_i|^2/N^2\), exact cancellation gives
\[
\boxed{
D_f(z)E_{\mathcal R_{N,z}}\!\left[e^{\theta m+Q_N/4}L_b^I\right]
\le \frac{s^4M_g(s)}{M_f(z)}C_b(g).
}
\tag{BS9}
\]
No upper or lower Binder estimate is used. For the distance-\(d\) indicator kernel, \(C_b(g)\le C(1+d)^3/N^3\). The native radial identity therefore becomes
\[
\begin{aligned}
\partial_{\log N}\log M_N(z)
&=-D_f(z)E_{\mathcal R_{N,z}}\!\left[
\left(\frac{|p_I|^2}{N^2}-k_N\right)
\mathbf1_{\{L_d^I=0\}}\right]+e_{N,z},\\
|e_{N,z}|&\le C_Zz^4(1+d)^3/N^3,
\qquad k_N=\tfrac12\partial_{\log N}\log V_N .
\end{aligned}
\tag{BS10}
\]
This error is absolutely integrable in \(dN/N\) for \(d=N^\alpha\), every \(\alpha<1\), or \(d=N/\log(2+N)^\gamma\), every \(\gamma>1/3\). The far term remains a subprobability with the original mass. In this enlarged range its event probability need not tend to one, and it must not be renormalized. No moving-event derivative is taken.

The same raw cancellation makes every selected interaction \((1+\|p_I-p_j\|_\infty)^{-p}\), \(p>0\), logarithmically integrable after multiplication by \(D_f(z)\). Its unmultiplied analogue retains the sufficient threshold \(p>3/4\).

## 7. The two surviving primitives and the genuine boundary

A fixed finite nonzero Gaussian variance amplitude requires a finite real limit, for one suitable \(\kappa=3-\Delta_\sigma\), of
\[
\int_{N_0}^{N}(k_R-\kappa)\,\frac{dR}{R}
=\frac12\log\frac{V_N/N^{2\kappa}}{V_{N_0}/N_0^{2\kappa}}.
\tag{BS11}
\]
Past records, recurrence density and logarithmic exponent inequalities do not give this Cauchy property. Even convergence of \(k_N\) without an integrable centered primitive would be insufficient for the required constant amplitude.

For the variance-normalized Gaussian observable, the exact complete-source center decomposition gives
\[
\partial_{\log N}\log M_N(z)
=-D_f(z)\,[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N+\epsilon_N(z)],
\]
where \(\mathfrak a_N=E_{\mathcal R}(1/m)\), \(\mathfrak j_N\ge0\), and \(\epsilon_N\) has an exponentially integrable bound. The outstanding signed primitive is
\[
\int D_f(z)\,[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N]\,\frac{dN}{N}.
\tag{BS12}
\]
Equation (BS10) removes a specified part with a summable error; it does not control the remaining far expectation.

The displayed local TV majorant \((\log N)^{-1/2}\) is not integrable in \(dN/N\). This observation concerns the available bound, not a claimed divergence of the actual error. Local density convergence also provides no macroscopic signed centering. The exact boundary-score formula requires control of its first spatial order; a qualitative or logarithmic \(L^2\) improvement cannot simply be multiplied by \(N\). The surplus bias remains nonlocal and cannot be replaced by the odd-source product reference.

Even a successful proof of (BS12) for every fixed Gaussian tilt would concern a specified family of one-observable MGFs. Full joint-field uniqueness still requires control of the full test-source family and its mixed laws. A persistent non-Gaussian anchor, the fixed-power field, OS clustering and regularity in the final conjunction, and the complete Möbius hierarchy remain separate obligations.

The next useful estimate must therefore control (BS11) or the signed far term in (BS10)/(BS12), with its actual source normalizer and limiting quantifiers. A bound on a different nonnegative finite operator, a slower local modulus, or another compactness restatement does not close either primitive.

## 8. What the late source audits add

The [pair-IIC adoption audit](review-growing-window-pair-iic-adoption.md) checks the full author and peer-review texts, finite two-color exchange, single-law two-hit calculation, endpoint escape and the fixed-family comparison used in (BS6). It preserves the published peer's exact parameter range. The primary two-hit proof is used on arbitrary finite ferromagnetic graphs; no geometric regularity is assigned to a ghost graph.

The [local pin-flux audit](review-local-pin-flux-adoption.md) reconstructs the singleton transport, repeated-port treatment, finite-field covariance restriction with both ghost colors zero, one-vertex detours, and the Perron comparison. The corrected finite-cube operator
\[
\widetilde T=C(A-D_s),\qquad
s_y=\sum_{x\sim y}C_{xy},
\]
has spectral radius between fixed positive multiples of that of \(CA\). The local pinning subtraction therefore does not improve the radius power of that global positive-norm bound. Its exact signed cumulant remainder is retained.

That operator differentiates finite-box bond coupling. The original flow differentiates an infinite-space source width at fixed \(\beta_c\). No exact source-normalized bridge identifies the surviving radial expectation with the operator remainder. The audit expressly leaves open other tests of the full remainder; it rules out only the specified simplification.

The final [concurrent critical-annulus audit](review-concurrent-critical-annulus.md) reads the peer author and review at 8c2ad838 completely. The peer independently supplies the same critical abundance range \(\gamma>3/2\), using the same retained lower susceptibility input and a different complete counting argument. Its pair-source theorem then permits every window exponent \(\delta<1/9\); the earlier pair divergence exponent is unchanged. This agreement carries no priority claim and does not replace the frozen own proof of (BS3). A specified far pair endpoint and the fully summed Gaussian Taylor source in (BS4) have different quantifiers.

The [complete odd-source deficit audit](review-concurrent-odd-source-deficit.md), with a separate [independent reconstruction](review-concurrent-odd-source-consequence.md), checks the peer's full author and review proofs and retains the source-bearing component correction in the finite two-hit inequality. Its additional Proposition 1 exposes the entire source-cardinality dependence and retains the actual susceptibility:
\[
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le\mathcal D_P+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}\frac{M^3D^{-\kappa}}{\chi_ML^2},
\qquad 0<\kappa<1/3.
\]
Here \(P\) is a distinct odd set of \(k\) ports outside distance \(D\), \(M\) is the outer radius of a fixed separated regular-annulus family of size \(L\), and \(C_\kappa MD^{-\kappa}\) is sufficiently small. The Gaussian source width \(N\) is a separate parameter. The nonnegative \(\mathcal D_P\) is the explicit weighted positive part of the source-specific reciprocal annular means; it is not discarded. The \(Ck/L\) bound follows by summing the two symmetric same-annulus main terms before estimating. The correction uses the inner-radius orientation and the all-ratio estimate \(1/g_j\le CR_jM^2/\chi_M\).

Proposition 2 then averages every odd Taylor order with the original \(H_{N,u}(z)\) denominator. Its polynomial source factors have bounded complete-order moments. Every list with a nearby occurrence, including nearby repeated labels that cancel from parity, remains in the bad subprobability. Only the separated lists use the fixed-port theorem, with one common annular family. The resulting averaged positive deficit remains explicit; smoothness of the already summed \(H\)-profile gives no upper bound on that nonlinear average. This does not provide a second proof of (BS5).

The same audit's exact finite identity AD41 preserves both inner count arrays and the original total, and isolates the branch covariance between a centered local test and a statistic of that total. Independent branch colors do not make a statistic reading both colors independent of the local test. No decay of this covariance, or of the selected-surplus far expectation in (BS10), is asserted. The ghost switch may move the original sourced color's individual ghost counts; its local theorem does not preserve the original marked surplus list by implication.

All newly used peer proofs have their exact commit, Git blob, byte length and SHA-256 in the accompanying source records. The source branch read both complete odd-source peer files; the additional amplitude review independently read the peer author and the complete own audit, while recording only a partial read of that peer review. Root read both complete own audits and the complete additional reconstruction. Primary reading scopes and retained dependencies are distinguished. A source being fetched or a title being found is never recorded as a complete proof read.

## 9. Review corrections and verification boundary

The independent reviews include the substantive safeguards that matter for these conclusions: occurrence indices before parity reduction; the true widened variance; the original \(H\), \(M\), \(D\) and \(W\) normalizers; the surplus weight before factorization; the finite-cap reflection geometry; the reverse Simon–Lieb direction; the correct conditional mass; and the finite-volume/source-cutoff limit order.

Developmental corrections are retained openly. The amplitude manuscript restored the coefficient two in the reciprocal-exponent displays RE26 and RE27, and the addition sign before the fixed-head term in the tail-envelope inequality RE29. The full-density interface exposes dependence on the inherited relative-gradient parameter. The marked repair formula restores its addition sign, and conditioned entropy retains \(\log(K/p)\) unless its bad-event mass tends to zero. The Dirichlet manuscript states the singleton exception. The ghost manuscript explicitly uses finite variance upper limits and the two successive approximation steps. Review-only rendering defects were corrected and their final fingerprints updated. None is silently hidden by overwriting an accepted historical proof.

No mathematical executable, source-order truncation experiment, critical simulation or numerical scaling test was used in this batch. The proofs and independent analytical reconstructions are the mathematical evidence. This report has its own [independent scope acceptance](review-fourteenth-batch-report.md), including the final source-screen additions. The [batch manifest](../input/fourteenth-batch-sources.json) and byte report record artifact identity, actual reading scope and publication preservation; they do not certify an infinite-volume theorem.

The batch ends at a specific mathematical limitation: the two centered signed primitives above have no Cauchy estimate. The strongest new quantitative local theorem, its repaired divergence consequence and the exact radial truncation are preserved with complete proofs and reviews. The original proposition is not claimed solved.
