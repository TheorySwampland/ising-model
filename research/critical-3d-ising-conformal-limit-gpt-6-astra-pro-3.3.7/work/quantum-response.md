# Quantum slow modes and the actual positive-source response

Ising 3.3.7, batch 003. Starting snapshot: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. The candidate was formed independently from the frustration-free representation of heat-bath dynamics, before the peer comparison below. The unit entry and complete inputs were read earlier in this session. Other units are read only.

## Result and research decision

There are three different statements to keep separate.

1. A finite-volume spectral gap can be small.
2. A given source can have a nonzero projection onto the slowest eigenfunction.
3. A prescribed family of sources can carry a uniformly positive amount of variance at slow rates.

For the actual finite ferromagnetic Ising heat-bath chain, connected positive couplings imply statement 2 for every nonzero nonnegative linear spin source. The proof below identifies a simple, strictly increasing, odd gap eigenfunction and its positive source coefficients. This supplies an exact asymptotic decay rate for the response law of this unit.

Statement 3 does not follow. A free induced cubic box with a straight pendant path, with every edge at the same coupling, has an exact attenuation formula for the low-rate spectral coefficients of the endpoint spin. At the original three-dimensional critical coupling, the box forces the full gap to zero while the endpoint response mass at that relaxation time can vanish exponentially in the path length. This is an original-interaction finite-geometry witness, not a replacement for the prescribed infinite full-lattice source.

The independent polynomial-filter candidate was found to overlap the stronger existing proof in unit 2. Its actual-state susceptibility bound is therefore inherited with explicit credit and checked hypotheses. The genuinely additional derivations recorded here are the marked-operator proof of strict gap overlap and the pendant-path spectral attenuation, with no claim of literature-wide priority for monotone eigenfunction methods.

## 1. The inspected quantum theorem and its exact scope

The primary source is [Masaoka–Soejima–Watanabe, DOI 10.1007/s10955-025-03456-3](https://link.springer.com/article/10.1007/s10955-025-03456-3), checked against [arXiv:2502.09908v2](https://arxiv.org/pdf/2502.09908). Theorem 1 concerns nearest-neighbor zero-field Ising on odd-side periodic tori, rate-one heat-bath updates, \(d\ge2\), and finite \(\beta\ge\beta_c\):

\[
 0<\lambda_L\le C_d(\log L/L)^2.
 \tag{QR1}
\]

The interpretation \(z\ge2\) assumes existence of the stated finite-size exponent. Sections 2–3 and Appendices B, E, F were inspected: a Simon–Lieb shell lower bound is combined with frustration-free projection filtering and a correlation upper bound. The theorem is about the global gap, not a source spectral weight.

There is a repairable coloring issue: the declared odd torus is not bipartite, but the substitution preceding equation (33) uses two colors. Three colors suffice for a Cartesian product of odd cycles; alternatively use the degree-plus-one bound. Retaining the corresponding color factor in Appendix F preserves (QR1) with a changed dimension-dependent constant. The printed explicit prefactor is not imported here.

For completeness, the three-color repair is elementary. Color an odd cycle by alternating 0 and 1 except at its last vertex, which receives 2. In \(d\) dimensions use the sum of the coordinate colors modulo 3. Changing one coordinate along an edge changes this sum by a nonzero residue. With three layers the exponent in the source's general bound loses a factor two compared with the claimed two-layer substitution; its logarithmic-square order is unchanged.

The clock convention agrees exactly with this unit. On \(L^2(\mu)\), each conditional expectation \(E_i\) is an orthogonal projection and

\[
 H=-L=\sum_i(I-E_i)\ge0,\qquad (I-E_i)1=0.
 \tag{QR2}
\]

Multiplication by \(\sqrt\mu\) is a unitary map to ordinary counting-measure coordinates. It turns (QR2) into a local positive Hamiltonian with common zero-energy vector \(\sqrt\mu\); it changes neither eigenvalues nor source spectral measures. This finite identity introduces no quantum or conformal hypothesis about the spin field.

## 2. An inherited observable bound that really applies to this unit

After the candidate was formed, the pinned repository comparison identified
[unit 2, dynamic-block-corrector.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md),
blob ac8e8df0931bf1ad1326946cf841ab0552e9ba9e. Its setup and complete proofs through equations (3)–(20) were read and checked, including the infinite-state interpretation. The companion
[dynamic-response-memory.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-response-memory.md),
blob 6ac6117cb43dbc3637a1bb3e3aea6eb516b7e73e, was read in full for its stated response and Gaussian-memory scope.

Here is the exact inherited interface, without adopting a power law. All quantities are in the prescribed infinite critical free state. Define

\[
 G(x)=E[\sigma_0\sigma_x],\qquad
 \chi_m=\sum_{|x|_\infty\le m}G(x),\qquad
 F_h=\sum_xh_x\sigma_x.
\]

Let \(E\) condition on all odd spins and \(O\) on all even spins. Conditional independence within one parity gives effective finite products of single-site conditional expectations on every cylinder. With \(P=OE\) and \(B=P^*P=EOE\), the checked energy identity is

\[
 \mathcal E(BF,BF)\le36\langle F,B(1-B)F\rangle.
 \tag{QR3}
\]

The proof telescopes squared losses of orthogonal projections; a changed even site can affect only six odd conditional gradients, and each odd site has at most six such neighbors. Thus the coefficient is \(6^2\). No global gap is used.

The peer constructs a positive self-adjoint contraction \(T_m\), symmetric between the two parity orders, using

\[
 R_m(s)=\left[\frac{U_{m-1}(\sqrt{s})}{m}\right]^2,\qquad
 Q_m(s)=sR_m(s).
\]

This is a polynomial construction: the square removes the parity of \(U_{m-1}\). Its coordinate support grows by at most \(3m\), and it fixes covariance pairings between individual spins separated by more than \(3m\). The two distinct block localizations in the checked proof then give

\[
 \|(I-T_m)F_h\|_2^2\le C\chi_m\|h\|_2^2,\qquad
 \mathcal E(T_mF_h,T_mF_h)
 \le C\frac{\chi_m}{m^2}\|h\|_2^2.
 \tag{QR4}
\]

The first localization uses positivity of \(I-T_m\), covariance cancellation at separated blocks, and a bounded number of neighboring blocks. The second uses disjoint coordinate supports to make Dirichlet cross terms vanish. Statistical independence of separate spatial blocks is not assumed. The constants depend only on the fixed three-dimensional support geometry; they are independent of \(h,m,t\). No estimate of \(\chi_m\) is hidden in them.

In particular, the result already controls an observable, not merely the smallest eigenvalue:

\[
 \langle F_h,(I-P_t)F_h\rangle
 \le C\chi_m(1+t/m^2)\|h\|_2^2.
 \tag{QR5}
\]

The distinction between \(B=EOE\), a discrete projection filter, and the continuous-time semigroup \(P_t=e^{tL}\) is essential. The finite support statement belongs to the former.

For this unit's variance-one nonnegative source \(Y=\sum_xa_x\sigma_x\), the already proved identity
\(\mathbb Q_f(\mathcal T>t)=\langle Y,P_tY\rangle\) converts (QR5) into

\[
 \boxed{
 \mathbb Q_f(\mathcal T\le t)
 \le \min\left\{
 t\|a\|_2^2,\,
 C\chi_{\lceil\sqrt{1+t}\rceil}\|a\|_2^2
 \right\}.
 }
 \tag{QR6}
\]

This deduction is an application of the peer theorem, not a new polynomial-filter result. For the Gaussian coefficients already fixed in this unit,

\[
 a_{N,x}=\frac{e^{-|x|^2/(2N^2)}}{\sqrt{V_N}},
 \qquad
 V_N=E\left(\sum_xe^{-|x|^2/(2N^2)}\sigma_x\right)^2,
\]

the previously proved \(\|a_N\|_2^2\le C/\chi_{\lfloor N\rfloor}\) gives

\[
 \mathbb Q_{f_N}(\mathcal T\le t)
 \le C\,\frac{\chi_{\lceil\sqrt{1+t}\rceil}}
                 {\chi_{\lfloor N\rfloor}}.
 \tag{QR7}
\]

The passage from finitely supported \(h\) to these sources is legitimate: \(a_N\in\ell^1\), so finite support truncations converge uniformly as functions of the spins, hence in \(L^2(\mu)\). The contraction \(P_t\) preserves the required \(L^2\) convergence, and their \(\ell^2\) norms converge. Fix \(m,t,N\) during this passage. No growing free-box dynamics, boundary limit, or uniform mixing assertion is inserted.

A power envelope with exponent \(p>1\) is an additional hypothesis in the peer's stronger power-form bounds. Equation (QR7) itself makes no such hypothesis. Root's separate response-scales work studies what can be extracted from this susceptibility ratio; it is not duplicated here.

## 3. Strict source overlap on every connected finite graph

Consider a finite zero-field Ising graph. All couplings are finite and nonnegative, and the graph formed by the strictly positive couplings is connected. Let

\[
 \lambda_1=\min\bigl(\operatorname{spec}(-L)\setminus\{0\}\bigr).
\]

**Proposition 1.** The eigenvalue \(\lambda_1\) is simple. Its normalized eigenfunction can be chosen so that

\[
 E\psi=0,\qquad E\psi^2=1,\qquad
 \delta_i\psi(\eta)>0
 \quad\text{at every marked configuration}.
 \tag{QR8}
\]

It is odd under global spin flip and invariant under every graph automorphism preserving the couplings. In particular,

\[
 b_i:=E[\sigma_i\psi]
 =\frac1{\lambda_1}E[(1-m_i^2)\delta_i\psi]>0.
 \tag{QR9}
\]

Thus every nonzero \(a_i\ge0\), normalized by \(E(\sum_i a_i\sigma_i)^2=1\), has

\[
 \alpha_a:=E[Y\psi]=\sum_i a_i b_i>0.
 \tag{QR10}
\]

**Proof.** Use the exact marked operator from
[configuration-potential.md](configuration-potential.md), equations (CP4)–(CP6). Its definition is recalled to make the irreducibility step explicit. A marked state \((j,\eta)\) specifies every spin except \(j\). For \(i\ne j\), average the two conditional means at \(i\) obtained by filling \(j\) with plus and minus:

\[
 \bar m_{ij}=\frac{m_i(\eta^{j,+})+m_i(\eta^{j,-})}{2},\qquad
 a_{ij}=\frac{m_i(\eta^{j,+})-m_i(\eta^{j,-})}{2}.
\]

Let \(\bar E_{ij}\) resample \(i\) with mean \(\bar m_{ij}\). Let \(T_j u_i\) change the mark from \(j\) to \(i\), deleting the old spin at \(i\) and filling the previously missing spin \(j\) with a fair sign. Then

\[
 (\mathcal A u)_j
 =\sum_{i\ne j}(\bar E_{ij}u_j-u_j)-u_j
   +\sum_{i\ne j}a_{ij}T_j u_i,\qquad
 \delta L=\mathcal A\delta.
 \tag{QR11}
\]

The different symbol \(\mathcal A\) distinguishes the marked operator from the parity filter in the previous section. The finite two-spin expansion proving (QR11) was independently checked in batch 002.

All off-diagonal entries of \(\mathcal A\) are nonnegative. At fixed mark \(j\), every unmarked spin can be changed with positive rate because \(|\bar m_{ij}|<1\). If \(J_{ij}>0\), then \(a_{ij}>0\) for every environment, so the mark can move along that edge. Connectivity consequently makes \(\mathcal A\) an irreducible Metzler matrix. For one vertex the same assertions are immediate from \(\mathcal A=-1\).

Let \(s\) be its spectral bound. Finite-dimensional Perron–Frobenius theory gives strictly positive left and right eigenvectors at \(s\), with algebraic multiplicity one. Every nonconstant scalar eigenfunction \(f\) has \(\delta f\ne0\), so (QR11) implies \(s\ge-\lambda_1\).

Conversely set \(M=\sum_i\sigma_i\). Since \(\delta M=\mathbf1\),

\[
 e^{t\mathcal A}\mathbf1=\delta P_tM.
 \tag{QR12}
\]

The original reversible scalar chain gives
\(\|P_tM\|_2\le e^{-\lambda_1t}\|M\|_2\).
The derivative map between these finite-dimensional spaces is bounded. Pairing (QR12) with a positive left Perron vector therefore gives \(s\le-\lambda_1\), because its pairing with \(\mathbf1\) is nonzero. Thus

\[
 s=-\lambda_1.
 \tag{QR13}
\]

The scalar spectral limit \(e^{\lambda_1t}P_tM\) is the projection of \(M\) onto the gap eigenspace. Its derivative is a positive multiple of the strictly positive right Perron vector, by (QR12) and Perron–Frobenius convergence. This limit is nonzero and yields (QR8) after normalization.

The derivative map is injective on centered scalar functions. Thus the gap eigenspace injects into the one-dimensional Perron eigenspace of \(\mathcal A\), proving simplicity.

The function \(M\) is odd and \(P_t\) preserves spin-flip parity, so \(\psi\) is odd. A coupling-preserving graph automorphism sends \(\psi\) to a normalized eigenfunction with strictly positive derivatives. Simplicity makes it either \(\psi\) or \(-\psi\); positivity excludes the latter. Finally the binary Dirichlet identity gives

\[
 \lambda_1 E[\sigma_i\psi]
 =\mathcal E(\sigma_i,\psi)
 =E[(1-m_i^2)\delta_i\psi]>0.
\]

This proves (QR9)–(QR10). \(\square\)

If the coupling-preserving automorphism group is vertex-transitive, all \(b_i\) equal one positive number \(b\). For an unnormalized source \(F=\sum_iw_i\sigma_i\),

\[
 \alpha_F
 =\frac{b\sum_iw_i}{\sqrt{\operatorname{Var}(F)}}.
 \tag{QR14}
\]

There is no volume-uniform lower bound on \(b\) in this argument.

### Consequence for the selected time

Let \(\nu_Y\) be the probability spectral measure of \(Y\) for \(H=-L\). The exact response law is

\[
 \mathbb Q_f(\mathcal T>t)
 =\int e^{-t\lambda}\nu_Y(d\lambda).
\]

Proposition 1 identifies its first spectral atom:

\[
 \nu_Y(\{\lambda_1\})=\alpha_a^2>0,\qquad
 \mathbb Q_f(\mathcal T>t)\ge\alpha_a^2e^{-\lambda_1t},
\]

\[
 \lim_{t\to\infty}e^{\lambda_1t}\mathbb Q_f(\mathcal T>t)
 =\alpha_a^2,\qquad
 \lim_{t\to\infty}-t^{-1}\log\mathbb Q_f(\mathcal T>t)=\lambda_1.
 \tag{QR15}
\]

These are fixed finite-graph statements. They justify a gap asymptotic for the positive sources considered here. An arbitrary observable can be orthogonal to this odd eigenfunction; for example, every centered even observable is.

The qualitative monotone-eigenfunction principle predates this work. After forming the proof, primary-source comparison found [Nacu, arXiv:math/0305056, Section 2, Lemmas 3–4](https://arxiv.org/pdf/math/0305056), attributed there to Y. Peres: an increasing gap eigenfunction exists, and a strictly increasing eigenfunction belongs to the gap. Both proofs were read. [Salez, arXiv:2305.04688, Corollaries 1–2](https://arxiv.org/pdf/2305.04688), was checked for the more general monotone-chain version. The present purpose is to supply the explicit marked-space strictness, simplicity and positive-source coefficient needed for (QR15), not to claim a new monotonicity principle.

## 4. An exact homogeneous Ising attenuation law

Let \(B\) be any finite graph with distinguished vertex \(0\). Attach a simple path
\(0,1,\ldots,n\), with no other edges incident to \(1,\ldots,n\). All path edges have the same finite coupling \(\beta>0\); the couplings inside \(B\) may also all equal \(\beta\). Use free boundary conditions and zero field.

Write

\[
 u=\tanh\beta,\qquad
 \gamma=\tanh(2\beta)=\frac{2u}{1+u^2}.
\]

Choose a cutoff \(0<\omega<1-\gamma\), and define

\[
 q(\omega)=
 \frac{1-\omega-\sqrt{(1-\omega)^2-\gamma^2}}{\gamma}
 \in(u,1).
 \tag{QR16}
\]

**Proposition 2.** For the variance-one endpoint source \(Y=\sigma_n\),

\[
 \boxed{
 \nu_{\sigma_n}((0,\omega])\le q(\omega)^{2n},
 \qquad
 \mathbb Q_n(\mathcal T>t)
 \le q(\omega)^{2n}+e^{-\omega t}.
 }
 \tag{QR17}
\]

The inequalities hold uniformly over the attached graph \(B\), with no assumption on its spectral gap.

**Proof.** The degree-two and degree-one heat-bath identities are exact:

\[
 L\sigma_i=-\sigma_i+\frac{\gamma}{2}
                 (\sigma_{i-1}+\sigma_{i+1})\quad(1\le i<n),
\qquad
 L\sigma_n=-\sigma_n+u\sigma_{n-1}.
 \tag{QR18}
\]

For any normalized eigenfunction with \(-L\psi=\lambda\psi\), put
\(b_i=E[\sigma_i\psi]\). Reversibility gives

\[
 (1-\lambda)b_i=\frac{\gamma}{2}(b_{i-1}+b_{i+1}),
 \qquad
 (1-\lambda)b_n=u b_{n-1}.
 \tag{QR19}
\]

Suppose \(0\le\lambda\le\omega\). Set \(s=1-\lambda>\gamma\), and

\[
 q=q(\lambda)=\frac{s-\sqrt{s^2-\gamma^2}}{\gamma},\qquad
 \kappa=\frac{s-u/q}{s-uq}.
 \tag{QR20}
\]

Then \(u\le q<1\). At \(\lambda=0\), \(q=u\) and \(\kappa=0\). For positive \(\lambda\), \(q>u\), and the identity
\(sq=\frac{\gamma}{2}(1+q^2)\), together with
\(u=\frac{\gamma}{2}(1+u^2)\), shows \(s-u/q>0\).
Also \(s-u/q<s-uq\), and \(s-uq>0\). Hence \(0\le\kappa<1\).

Solving the interior recurrence gives \(b_i=Aq^i+Bq^{-i}\). Crucially, the actual degree-one endpoint condition in (QR19) gives

\[
 B=-\kappa q^{2n}A.
\]

Thus, after imposing the value \(b_0\),

\[
 \boxed{
 b_n=r_n(\lambda)b_0,\qquad
 r_n(\lambda)
 =q(\lambda)^n\,\frac{1-\kappa}{1-\kappa q(\lambda)^{2n}},
 \qquad
 0<r_n(\lambda)\le q(\lambda)^n\le q(\omega)^n.
 }
 \tag{QR21}
\]

For \(n=1\), this formula reduces to \(b_1=u b_0/s\), so it also includes the case with no interior degree-two equation. At zero rate it reduces to \(r_n(0)=u^n\). The denominator is strictly positive; in particular \(b_0=0\) forces every path coefficient to vanish.

Take an orthonormal eigenbasis of the full finite Ising chain and sum the squared coefficient inequality over eigenvalues in \((0,\omega]\). Parseval gives

\[
 \nu_{\sigma_n}((0,\omega])
 \le q(\omega)^{2n}
       \sum_{\lambda_k\le\omega}|E[\sigma_0\psi_k]|^2
 \le q(\omega)^{2n}E[\sigma_0^2]
 =q(\omega)^{2n}.
\]

The constant eigenfunction has zero spin coefficient by symmetry. Splitting the Laplace transform at \(\omega\) proves the time bound in (QR17). \(\square\)

## 5. The witness occurs at the original critical coupling

For integers \(R,n\ge1\), take the induced nearest-neighbor vertex set

\[
 B_R=\{-2R,\ldots,0\}\times\{-R,\ldots,R\}^2,\qquad
 \Gamma_{R,n}=B_R\cup\{(j,0,0):1\le j\le n\}.
 \tag{QR22}
\]

Every included lattice edge has coupling exactly \(\beta_c\), with free boundary conditions and no external field. This is a finite connected induced cubic graph. The path meets the box only at \(0=(0,0,0)\); its tip is \((n,0,0)\).

Summing over the \(n\) path spins with \(\sigma_0\) fixed gives
\((2\cosh\beta_c)^n\), independent of \(\sigma_0\). Therefore the marginal on \(B_R\) is **exactly** the original free-box measure. For \(M_{B_R}=\sum_{x\in B_R}\sigma_x\), the Rayleigh bound gives

\[
 \lambda_1(\Gamma_{R,n})
 \le\frac{\mathcal E_{\Gamma_{R,n}}(M_{B_R},M_{B_R})}
           {\operatorname{Var}_{\Gamma_{R,n}}(M_{B_R})}
 \le\frac{|B_R|}
           {\operatorname{Var}^{\mathrm f}_{B_R}(M_{B_R})}.
 \tag{QR23}
\]

Indeed the only nonzero discrete derivatives of this source are one at the sites of \(B_R\), and \(v_x\le1\). This uses no monotonicity of spectral gaps under addition of edges.

The coordinator's companion [response-scales.md](response-scales.md), (RS11)–(RS12), supplies a quantitative finite-box strengthening. The input is the critical finite-set inequality \(\varphi_{\beta_c}(S)\ge1\) from [Duminil-Copin–Tassion, Section 2.2 preceding Proposition 2.2](https://arxiv.org/pdf/1502.03050). Write \(u_c=\tanh\beta_c\). For the centered free cube \(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\), apply that criterion to every nested cube \(\Lambda_s\), \(1\le s\le r\). A crossing-edge endpoint belongs to the shell of radius \(s\) and is counted at most six times. Griffiths volume monotonicity then gives

\[
 \sum_{|x|_\infty=s}
  \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{\Lambda_r}
 \ge \frac1{6u_c},
 \qquad
 \chi^{\mathrm f}_{\Lambda_r}(0)\ge1+\frac r{6u_c}.
 \tag{QR24a}
\]

This passage stays within finite free volumes. It does not replace the free state by a plus or periodic susceptibility.

At least \(|B_R|/8\) sites of \(B_R\) admit a translated free cube of radius \(\lfloor R/2\rfloor\) inside \(B_R\). Their covariance row sums are bounded below by (QR24a), again by Griffiths monotonicity. For \(R\ge2\), \(\lfloor R/2\rfloor\ge R/3\), so

\[
 \frac{\operatorname{Var}^{\mathrm f}_{B_R}(M_{B_R})}{|B_R|}
 \ge\frac{R}{144u_c},
 \qquad
 \boxed{\sup_{n\ge1}\lambda_1(\Gamma_{R,n})
 \le\frac{144u_c}{R}\longrightarrow0.}
 \tag{QR24}
\]

Fix, for example,
\(\omega=\frac12[1-\tanh(2\beta_c)]>0\).
For any \(n_R\to\infty\), the exact endpoint bound yields

\[
 \boxed{
 \mathbb Q_{\mathrm{tip},R,n_R}
       \left(\mathcal T>\lambda_1(\Gamma_{R,n_R})^{-1}\right)
 \le q(\omega)^{2n_R}
       +\exp\!\left[-\frac{\omega}{\lambda_1(\Gamma_{R,n_R})}\right]
 \le q(\omega)^{2n_R}+\exp\!\left[-\frac{\omega R}{144u_c}\right]
 \longrightarrow0.
 }
 \tag{QR25}
\]

Choosing \(n_R=R\) makes this upper bound exponentially small in \(R\). Yet Proposition 1 gives a strictly positive gap atom at every finite \(R,n_R\). Once the gap is below \(\omega\), that atom is at most \(q(\omega)^{2n_R}\). Thus nonzero overlap and uniform spectral mass are genuinely different even for homogeneous original Ising interactions at the true critical coupling.

The example can use coefficients strictly positive at every vertex if desired. Let \(N=|\Gamma_{R,n}|\), set \(\varepsilon=q(\omega)^n/N\), and normalize

\[
 F=\sigma_n+\varepsilon\sum_{x\in\Gamma_{R,n}}\sigma_x.
\]

Its variance is at least one by ferromagnetic covariance positivity, and
\(\|\sum_x\sigma_x\|_2\le N\). The norm of its projection onto \((0,\omega]\), after variance normalization, is therefore at most \(2q(\omega)^n\). The spectral mass is at most \(4q(\omega)^{2n}\). The vanishing conclusion of (QR25) still holds, with its first term replaced by \(4q(\omega)^{2n_R}\). These sources are concentrated near the tip and are not the Gaussian bulk probes of the original unit.

The scope is strict: the shaped graphs do not form the prescribed full-lattice state with its growing bulk source. Equations (QR17) and (QR25) disprove a source-independent inference from a global gap bound across finite Ising geometries. They do not disprove uniform slow mass for the actual full-lattice Gaussian probe, nor the requested static conformal limit.

## 6. Checks and continuation

The [checker](../check/quantum_response.py), run with the unit's uv convention, writes
[quantum_response.json](../check/quantum_response.json). It passed:

- 144 exact rational endpoint/interior recurrence checks, including \(r_n(0)=u^n\);
- numerical principal-mode checks on the actual induced three-leaf star and eight-vertex cube, including strict positivity of every marked derivative, oddness, simplicity and (QR9);
- numerical low-spectrum checks on the actual induced cube with pendant lengths 1, 2 and 3, including the true degree-one endpoint equation, the complete low-rate mass below the selected cutoff, and the exact static box-marginal identity.

The numerical test \(u=3/4\) for the pendant graphs gives low-rate endpoint masses approximately \(0.5538182\), \(0.3126624\), \(0.1766851\), below the respective rigorous bounds \(0.6652830\), \(0.4426014\), \(0.2944552\). These temperatures are test parameters, not estimates of \(\beta_c\). The analytic proofs establish the full parameter ranges; diagonalization is only corroboration.

The marked-space result makes it legitimate to use the finite gap as the eventual exponential rate for a positive source, with its source coefficient displayed. The pendant calculation shows why that coefficient cannot be discarded in a growing-volume claim. The inherited block correction supplies actual source information beyond the bare energy estimate, and its susceptibility ratio is the useful continuation for the prescribed bulk probes. None of these time estimates alone controls the sign of the nonlocal covariance \(\operatorname{Cov}(T_f,Y^2)\) required by the fourth-deficit route.
