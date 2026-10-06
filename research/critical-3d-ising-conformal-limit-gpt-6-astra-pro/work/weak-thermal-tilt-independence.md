# Finite thermal-tilt stability and independence of bare energy in a vanishing-defect limit

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. Its energy exponential estimates and FK curvature facts have separate valid arguments. A narrower predecessor Coulomb/Holder route already proves an analogous conditional independence statement; it has not been fully re-audited here. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`ENERGY_INDEPENDENCE`).

Research date: 2026-10-04. The preceding thermal-curvature result gives a zero-conditional-mean conclusion, which does not imply independence. Here a finite interval of genuine thermal perturbations and uniform exponential integrability supply that missing implication. Every scaling premise is explicit. No positive critical fourth defect, energy scaling dimension, or conformal limit is proved.

## 1. Finite notation and inputs

Use a finite free zero-field pair-ferromagnetic Ising graph H, a nonnegative source w, M=sum_i w_i sigma_i, V=E M^2, and D4=3V^2-E M^4. The source and an arbitrary positive normalization chi remain FIXED under all coupling changes. Select a nonempty edge set E_* with endpoints D, maximum selected degree d_*, and K_e>=k_->0 on E_*. Couplings outside E_* can be zero. Put

\[
 F_i=E[M\sigma_i],\quad f_-:=\min_D F_i>0,\quad f_+:=\max_D F_i,
 \quad R_G=\max_{i\in D}\sum_{j\in D}G_{ij},
\]
\[
 B=\|(G_{ij}^2)_{D\times D}\|_{op},\quad A=\sum_{i\in D}F_i^4.
 \tag{1}
\]

For deterministic 0<=b_e<=b_* on E_* (b_*>0), define

\[
 E_b=\chi^{-1}\sum_{e=ij\in E_*}b_e(\sigma_i\sigma_j-G_{ij}),
 \qquad K_e(t)=K_e-tb_e/\chi.
 \tag{2}
\]

The law with density exp(-t E_b)/E exp(-t E_b) is EXACTLY the Ising law at K(t). Original centering only changes its normalizer. Vertices and source weights are not deleted, and t is neither an observation reliability nor a random bond-selector probability.

The previously proved sparse-bond inequality is used in its full finite form: for any weakening amplitudes a_e<=K_e and k=max_i sum_(e incident i) a_e,

\[
 D4\ge 2p\mathcal A-16p^2k^2BA\quad(0\le p\le1),
 \qquad \mathcal A=\sum_{e=ij}a_e\max(F_i^2,F_j^2)Q_e,
 \quad Q_e=\operatorname{Cov}(M^2,\sigma_i\sigma_j).
 \tag{3}
\]

Its nonnegative isolated-source term is only discarded here. The full proof in `sparse-bond-response.md` adapts Liu--Panis--Slade Appendix B and explicitly uses Camia--Jiang--Newman, Theorem 1 (7), for the sign of the Ursell derivative. CJN also gives D4(K')<=D4(K) whenever 0<=K'<=K for this fixed positive source. This is RAW defect monotonicity, not normalized-defect monotonicity. Finite GKS, the fourth-Ursell sign and indexed Wick domination are the other inputs. The finite Wick-deficit bound is (6.44) of Aizenman--Duminil-Copin, not their four-dimensional limit theorem.

A useful endpoint-safe consequence of (3) is

\[
 \boxed{\mathcal A\le D4+4k\sqrt{BAD4}.}                  \tag{4}
\]

Indeed, if the unconstrained quadratic optimizer lies in [0,1], its value gives the square-root term alone. Otherwise \mathcal A>16k^2BA, and p=1 gives D4>\mathcal A. Thus (4) needs no assumption that the optimizer is interior.

## 2. A finite interval, not just the derivative at zero

Choose a_0=k_-/4 and let

\[
 t_*:=\min\left\{{\chi k_-\over2b_*},
                 {\chi f_-\over2d_*b_*R_G f_+}\right\},
\]
\[
 C_H:={4b_*\over a_0\chi f_-^2}
          \left[D4+4a_0d_*\sqrt{BAD4}\right].              \tag{5}
\]

**Theorem 1.** For 0<=t<=t_*, every selected potential satisfies F_i(t)>=f_-/2, and

\[
 \boxed{0\le V(0)-V(t)\le t C_H.}                       \tag{6}
\]

These are all-finite-graph estimates; no Gaussian or continuum hypothesis enters.

**Proof.** Correlations and positive source potentials decrease as the couplings decrease. The four-point bound gives, at every weakened coupling,

\[
 0\le\operatorname{Cov}(M\sigma_i,\sigma_j\sigma_k)
        \le F_jG_{ik}+F_kG_{ij}.
\]

Every selected vertex has at most d_* incident selected edges. Hence

\[
 0\le-F_i'(t)
 \le\chi^{-1}d_*b_*R_G f_+.
 \tag{7}
\]

All quantities on the right are ORIGINAL ones, by entrywise GKS. Integrating (7) proves the lower potential bound throughout the stated interval. The first constraint on t_* keeps K_e(t)>=k_-/2, so constant amplitude a_0 remains admissible in (3). At time t, D4(t)<=D4, B(t)<=B and A(t)<=A. The operator comparison for B follows from entrywise nonnegative symmetric matrices, using |x| in their quadratic forms; it is not a Loewner claim about G-G(t).

Apply (4) at time t. Since \mathcal A(t)>=a_0 f_-^2 sum_(E_*) Q_e(t)/4, it follows that

\[
 -V'(t)=\chi^{-1}\sum b_eQ_e(t)\le C_H.
\]

Integrating proves (6). This bootstraps the sparse-response estimate on a fixed interval without assuming that the lower source potential survives the perturbation. QED.

The source-specific FK martingale in `thermal-curvature-kernel.md` consequently gives

\[
 |E_t\varphi(M)-E_0\varphi(M)|
       \le\tfrac12\|\varphi''\|_\infty\,t C_H.             \tag{8}
\]

For a SIGNED source h with |h_i|<=c w_i there is a different bound, with no signed-source martingale. The indexed Wick-deficit estimate, summed with absolute coefficients, gives at either coupling

\[
 |E e^{iuM_h}-e^{-u^2V_h/2}|
       \le {c^4u^4D4\over16}e^{c^2Vu^2/2}.
\]

Its Taylor coefficient is (3/2) binom(2n,4)(2n-5)!!/(2n)!=1/[16*2^(n-2)*(n-2)!]. Raw defect monotonicity makes the same upper bound valid at K(t). Also entrywise positivity gives |V_h(0)-V_h(t)|<=c^2[V(0)-V(t)]. Therefore

\[
 \boxed{|E_t e^{iuM_h}-E_0 e^{iuM_h}|
 \le {c^2u^2\over2}tC_H+
          {c^4u^4D4\over8}e^{c^2Vu^2/2}.}                \tag{9}
\]

This handles any fixed finite vector of probes by taking their linear combination. It does not require Gaussian convergence as an input and does not provide total-variation control of the microscopic spin law.

## 3. Two-sided exponential energy control

Write Gamma=(G_ij) on D. Let J be the symmetric matrix with J_ij=b_ij/(2chi) on selected edges and zero otherwise, so Q_b=sigma^T J sigma and E_b=Q_b-tr(Gamma J). Define

\[
 T=\Gamma^{1/2}J\Gamma^{1/2},\quad
 \Lambda=\|T\|_{op},\quad H_2=\operatorname{tr}(T^2).
 \tag{10}
\]

T need not be positive semidefinite; J is entrywise nonnegative but generally indefinite. The quantities can be bounded using only the original two-point function:

\[
 \Lambda\le {d_*b_*R_G\over2\chi},\qquad
 H_2\le {d_*^2b_*^2\over4\chi^2}\sum_{i,j\in D}G_{ij}^2.
 \tag{11}
\]

For the second bound, diagonalize Gamma and use 2lambda_i lambda_j<=lambda_i^2+lambda_j^2 in tr(Gamma J Gamma J), then sum each row of the squared entries of the conjugated J. No commutation between J and Gamma is assumed.

**Lemma 2.** For 0<=s<(2Lambda)^(-1), with the evident convention at Lambda=0,

\[
 \boxed{E_0 e^{sE_b}
 \le e^{-s\operatorname{tr}T}\det(I-2sT)^{-1/2}
 \le\exp\left\{{s^2H_2\over1-2s\Lambda}\right\}.}        \tag{12}
\]

For every t>=0 for which K(t)>=0,

\[
 \boxed{1\le E_0e^{-tE_b}\le e^{t^2H_2}.}                \tag{13}
\]

**Proof.** Every coefficient in Q_b^n as a sum of spin products is nonnegative. The finite indexed Wick inequality, INCLUDING repeated indices, bounds E_Ising Q_b^n by E_Gaussian (Z^T J Z)^n for Z with covariance Gamma. Summing the power series for s>=0 is justified by Gaussian absolute exponential integrability when 2sLambda<1. Gaussian integration yields the first bound in (12). Expand the logarithm after canceling its linear term; |tr(T^k)|<=Lambda^(k-2)H_2 and 2^(k-1)/k<=2^(k-2) give the second bound. This is a determinant of a finite matrix, not an unregularized continuum determinant.

For (13), put l(t)=log E_0 exp(-t E_b). Original centering gives l(0)=l'(0)=0, and l''(t)=Var_t Q_b. The four-point inequality gives Var_t Q_b<=2tr(Gamma_t J Gamma_t J)<=2H_2; the last inequality is entrywise because Gamma_t<=Gamma and J>=0 entrywise. Double integration proves the upper bound. Jensen gives the lower bound. QED.

This also proves Var(E_b)<=2H_2. For finitely many SIGNED bounded profiles, split each into its positive and negative parts and use Holder. Their joint exponential moment exists uniformly on a small two-sided real neighborhood whenever the bounds in (11) are uniform and there is a common ferromagnetic weakening interval. The latter is guaranteed eventually by (15). One must not apply the raw nonnegative-coefficient argument directly to a signed J: on one edge of correlation 1/2, Q=-sigma_0 sigma_1 has third moment -1/2, while its Gaussian counterpart has third moment -21/4, in the wrong order.

Combining (9) and (13) proves the quantitative mixed-transform estimate

\[
 \boxed{|E_0[e^{-tE_b}e^{iuM_h}]
            -E_0e^{-tE_b}\,E_0e^{iuM_h}|
 \le e^{t^2H_2}\left[{c^2u^2\over2}tC_H+
          {c^4u^4D4\over8}e^{c^2Vu^2/2}\right],}
 \tag{14}
\]

for 0<=t<=t_*. For positive scalar sources the second term can be omitted using (8). This is finite Laplace/Fourier factorization control, not a formal derivative identity.

## 4. Scale hypotheses and uniform interval

For a sequence of finite outer free graphs in Z^3, set w_(N,i)=(N^3 chi_N)^(-1/2)f(i/N), with fixed nonnegative smooth compact f. Select actual bonds E_N in a fixed compact region where f is positive, with degree bounded by d_*, endpoint set D_N, and all selected K_e>=k_->0. Keep chi_N fixed under each perturbation. Assume constants independent of N such that

\[
 V_N\le v_+,\quad |D_N|\le c_DN^3,\quad \chi_N\to\infty,
 \quad m_N:=\chi_N^2/N^3\ge m_->0,
\]
\[
 u_-\sqrt{\chi_N/N^3}\le F_{N,i}\le
 u_+\sqrt{\chi_N/N^3}\quad(i\in D_N),
\]
\[
 R_{G,N}\le c_\chi\chi_N,\qquad B_N\le c_Bm_N.           \tag{15}
\]

These are EXPLICIT selected-scale hypotheses, not assertions about every critical scale. The row bound is an extra input written explicitly here; the earlier integrable short-distance envelope on a fixed compact enlargement implies it. The same envelope and source plateau/potential assumptions may supply the other bounds on the previously described candidate scales. This note does not prove the strict susceptibility-growth premise or identify a critical exponent.

For 0<=b_(N,e)<=b_* uniformly, (5) now gives constants t_0,C>0 independent of N and the profile such that, eventually,

\[
 t_*\ge t_0,
 \quad C_{H_N}\le C(\sqrt{D4_N}+D4_N/m_N)
                       \le C'\sqrt{D4_N}.
 \tag{16}
\]

Indeed A_N<=c_Du_+^4m_N and chi_N f_(N,-)^2>=u_-^2m_N. The last inequality uses D4_N<=2v_+^2 and m_N>=m_-. Also (11) makes Lambda_N and H_(2,N) uniformly bounded. Thus (14) tends to zero on an interval independent of N whenever D4_N->0. This gives finite-thermal-interval control, not merely the original thermal derivative at zero.

## 5. Full independence, not just zero conditional mean

**Theorem 3.** Assume (15) and D4_N->0. Take any joint subsequential limit of a tight local spin field (with probes dominated by the reference f) and finitely many deterministic bounded local energy profiles E_N(b^1),...,E_N(b^r). Then the ENTIRE limiting energy vector is independent of the limiting local spin field. Signed profiles are allowed. No separate Gaussian spin hypothesis is needed for this independence deduction; the usual finite Wick-deficit bound already makes each convergent dominated probe vector Gaussian. Existence, uniqueness and nondegeneracy of a full field limit are not supplied here.

**Proof.** First assume every b^j>=0. Uniform bounds (11)--(13) give tightness and a common exponential moment on a two-sided neighborhood of zero. For a vector t with all t_j>0 and sum_j t_j<t_0, write its perturbation as (sum t_j) times the bounded convex-combination profile. Apply (14) to any finite real combination of spin probes. Uniform second exponential moments on a smaller neighborhood permit passage through the joint weak limit. For the limiting vector E and spin probes X this gives

\[
 E[e^{-t\cdot E}e^{iu\cdot X}]
          =E e^{-t\cdot E}\,E e^{iu\cdot X}.              \tag{17}
\]

To justify that an OPEN CONE of Laplace parameters suffices, fix u and define the finite complex measure eta(de)=[E(e^{iu.X}|E=e)-E e^{iu.X}]P_E(de). Tilt it by an interior t^*. The two-sided exponential neighborhood of eta implies that its Laplace transform is analytic on a tube containing t^*. It vanishes on a real neighborhood there by (17); iterated one-variable analytic uniqueness and Fourier uniqueness make the tilted measure zero, hence eta=0. This proves independence of E and each finite spin vector, without assuming analyticity of an energy characteristic function on the whole complex plane. A countable determining family of local tests proves independence from the entire local field sigma-field. For signed b^j, apply this argument jointly to all positive and negative parts, then take linear combinations. QED.

Consequently every square-integrable function of the bare-energy vector is asymptotically independent of every square-integrable function of the limiting spin field whenever the corresponding moments pass to the limit. All fixed mixed moments do pass for the finite energy/probe families, by Holder, the uniform energy exponential moment and the Ising pairing bounds for dominated sources. This genuinely strengthens the restored conditional-mean theorem. A variable such as Z Phi(h), with an independent fair sign Z, has zero conditional mean given Phi but is excluded by the NEW independence conclusion because its conditional second moment depends on Phi.

If the separate local-energy distributional tightness argument from `microscopic-energy-and-wick-square.md` is imposed, apply the result to countable energy tests too: every joint local field subsequential limit has independent spin and energy sigma-fields. This still permits the energy field to vanish, or to retain an unidentified independent field; no nonzero energy limit or energy Gaussianity is asserted.

## 6. Actual weak thermal changes and what would contradict the candidate

For a fixed signed bounded profile b_N, the two-sided exponential bound supplies a uniform eta>0. If a local spin sequence converges under the above small-defect premises, then for |s|<eta the reweighted law

\[
 {e^{sE_N(b_N)}\over E e^{sE_N(b_N)}}\,dP_{K_N}
        =dP_{K_N+s b_N/\chi_N}
 \tag{18}
\]

has the SAME limiting local spin law and all its fixed dominated smooth moments. Tightness under the changed law follows from Holder and a uniform L^p bound on its density for some p>1. Along any joint energy/spin subsequence, Theorem 3 makes the limiting reweighting act only on energy, so the spin marginal is unchanged; Jensen bounds the centered normalizer below by one. This argument requires a uniform exponential moment and does not infer tilted convergence from weak convergence alone.

For a nonnegative b_N and WEAKENING K_N-tb_N/chi_N, the same qualitative assertion holds for EVERY fixed t>=0. To see this, use (13) at a larger exponent such as 2t, valid eventually because chi_N->infinity and the selected couplings are bounded below. It supplies uniform integrability beyond the small interval used to establish independence. There is no claim of a quantitative O(sqrt(D4_N)) rate at arbitrary t, no uniformity as t grows with N, and no assertion for arbitrarily large positive strengthening parameters. Local perturbations are not uniform-temperature changes of the whole infinite lattice.

At the candidate Coulomb covariance C(x)=c/|x|, a Gaussian quadratic perturbation by the mesoscopic Wick square instead changes the source covariance: at its origin the derivative is 2 integral g(C*f)^2 for nonzero g>=0. Therefore the fixed-normalization microscopic bond score cannot implement that nontrivial continuum mass perturbation under the present vanishing-defect hypotheses. Establishing an independently nontrivial response at the scale 1/chi_N would exclude those premises. Such a response is NOT proved here. A growing energy renormalization, a different thermal scale, or an independent limiting energy sector remains logically possible. This result is neither a proof of a Gaussian branch nor a contradiction to the actual 3D critical model.

The original non-Gaussian pure-power unique conformal-limit conjunction, and the earlier parity-core/contact and deleted-boundary routes, remain unresolved and unchanged.

## 7. Verification and attribution

The checker separately enumerates finite spin laws, simultaneous rational coupling changes, original/deformed source responses, raw energy moments and Gaussian Wick moments. Exponentials in finite Gibbs-tilt tests are enclosed by exact rational Taylor intervals with a proved remainder, not accepted at a floating tolerance. The determinant check uses exact rational elimination, no square-root or eigenvalue rounding. It verifies the finite-potential bootstrap, the endpoint-safe sparse inversion, and signed-probe Wick coefficients. Limit independence relies on the analytic proof and explicit hypotheses, not finite experiments.

Primary dependencies are CJN (arXiv:2207.12247v2, Theorem 1 (7)), ADC (arXiv:1912.07973v4, finite inequality (6.44)), and the already documented finite sparse-bond derivation inspired by LPS Appendix B (arXiv:2405.17353v2). Standard finite Gaussian integration and Fourier/Laplace uniqueness are derived or explained above. No new general Gaussian integration theorem, independent-agent review, proof-assistant certification, or literature-wide novelty is claimed. All computations run locally with uv; the predecessor is read-only.
