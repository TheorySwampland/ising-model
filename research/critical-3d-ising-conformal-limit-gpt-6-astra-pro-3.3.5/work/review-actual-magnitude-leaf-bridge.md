# Complete independent review of ALB-author-v1

Ising 3.3.5. Reviewer: `/root/review_sixth_curvature`. Review date: 2026-10-12 UTC.

**Verdict: PASS for the exact finite identities, original physical current/Gram lift, and all-time scalar bounds stated in ALB-author-v1. No mandatory mathematical correction is required. This is one complete independent nonauthor review covering all ALB1–ALB39 and all unnumbered assertions in the frozen manuscript. It is not a vote proving the original posterior upper bound or the original conformal scaling-limit problem.**

The scope qualification in §10 below is nonblocking: the posterior and annealed constructions can coincide in special cases, including one replica. Their generally different normalizations, rather than universal inequality of the laws in every model, are what ALB19–ALB20 establish. The author explicitly confirmed this interpretation during review without changing any frozen bytes.

## 1. Independence, instructions, and frozen identity

Root assigned this complete review after the manuscript had been frozen. I did not derive, write, or edit ALB. Before review, my exchanges with its author concerned task allocation and notification that an amplitude/sign bridge was being developed; I supplied no mathematical author contribution to that bridge. My authorship of earlier AN/GO and of the separate TG candidate and four-cycle checkpoint does not make me an ALB author. None of those manuscripts is a premise of this review.

Root's directions about retaining denominators, physical observer indices, and scalar bounds are identified in the source record as author-side directions. They are not an independent review vote. The author's own readback is also not a vote. This document supplies precisely one new full review of ALB; it supplies no extra vote for RP, AC, MT, TG, CHD, CHU, or any prior publication batch.

I freshly read the complete local root `AGENTS.md`, 818 B / 31 LF, SHA256 `146f5a47e93f9dd0211e0f20a4b670cbebf694ac12c00a6583cb0f1156fcb333`. I did not read `AGENTS2.md`. The ALB review writes only this new scratch file. No author manuscript, source/freeze file, repository path, other unit, or remote ref is changed. Python was used via `uv run` only for byte/identity accounting, not mathematical verification.

The three requested frozen objects were checked before their contents were adopted:

| Object in `actual_average_research/` | Bytes / LF | SHA256 | Git blob SHA1 |
|---|---:|---|---|
| `actual-magnitude-leaf-bridge.md` | 28,662 / 493 | `b4400e54db9bed08ecfa766231e6488c273d8264ae899311c7a035834e33d169` | `3f4efc6588e650fe86d9045d9a61c4f114cc09f0` |
| `actual-magnitude-leaf-bridge-source.json` | 7,748 / 102 | `b6ac8740a644a776c0bbc6a9e7d960c1366cb8b6ec204e81d200fc1187f75350` | `897d202ad84e33dad6a9a5cbc6e8096fca91869f` |
| `actual-magnitude-leaf-bridge-author-freeze.json` | 4,570 / 73 | `b07690397780beea493c6596b76a37e4f645e9a084100b713524eb85eeb97383` | `d659854dddb910a59b575caa239c620f43ccba40` |

The SHA256, bytes, LF counts, and Git identities matched root's handoff and the author's freeze. Complete manuscript, source, and freeze contents were read, not just their summary or selected formulas. Final protected-file rechecking and this review's full actual readback are reported with the final handoff; this document does not embed a self-referential hash.

## 2. Actual source intake and original problem

These are the actual personally read inputs for this review. A combined source display truncated part of AC; I then read the entire AC file separately in an untruncated output. RP and MT were completely visible in the first source display. No unread truncated middle is counted as read.

| Input | Actual complete reading in this review | Actual SHA256 |
|---|---|---|
| Own `work/root-pair-posterior-budget.md` (RP) | All 267 LF / 15,924 B | `1db743cfe0728db9cf90b8f0cd2cf3f209285f8293bb4f354144a8b7dfab4522` |
| Scratch `actual-pair-score-contraction-v2.md` (AC v2) | All 431 LF / 21,578 B, separately recovered after the combined truncation | `4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030` |
| Own `work/multilayer-fourth-tensor-transport.md` (MT) | All 292 LF / 15,033 B | `4e492bacbab180f1de52b67533ce031530cca14e4f37f42333ddf28383c8c695` |
| Own `input/problem.md` | All 20 LF / 2,305 B | `8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f` |

The original problem file requires the full, non-subsequential distributional and moment scaling limit of the prescribed critical nearest-neighbor free state on the three-dimensional lattice, an exponent in \((1/2,1)\), non-Gaussianity, the stated Osterwalder–Schrader properties, the normalized two-point function, and Möbius covariance on its stated domain. None is proved by the finite bridge under review. I read this local complete formulation for scope; I did not newly revalidate its upstream provenance or promote any finite channel identity to a scaling theorem.

For canonical/cache accounting I parsed the retained `batch42/baseline.json` metadata at commit `3ae914283f6720581d07a0b283e8fe022e4ff2f6`. This is a stated earlier reference snapshot, not a claim about latest remote main. The metadata file is 217,786 B / 5,394 LF, SHA256 `a77155d59a5bda085b3eb650608cbcb18bb2b7924ab8be5c812cd244d615085a`. Parsing its tree metadata does not mean reading all referenced manuscripts.

- RP's actual cache is canonical **plus exactly one terminal LF**. Its actual Git blob is `27a05bdaafafd6ee72c9e401e6d8c465f30edc1a`. Removing the final LF gives 15,923 B, SHA256 `58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf`, and canonical Git blob `016dbf0d0bddadbda6910aa0f24852657732f497`, matching that snapshot. The body was not silently trimmed.
- AC v2 is byte-identical to canonical `work/actual-pair-score-contraction-v2.md`, Git blob `2f6aa32af5e703565a1f52d4289a52457f8b2341`, 21,578 B.
- MT is already byte-identical to its canonical blob `2578ae28c5e3e250e328d7aafb9c942dac0d03fa`, 15,033 B. It must **not** be treated as another +1 LF cache.

The mathematical adoption is limited. RP supplies the original complete-component definition, its finite polarized covariance/Hessian identity, and its positive original Gram normalization. AC1–AC6 provide the same physical observer convention and exact actual pair mass; ALB does not use AC's Poincare, resolvent, curvature, or Bochner bounds. MT4 identifies the comparison coupling scale \(tq_i\); no MT transport inequality is applied to an actual posterior law. Although I read the rest of these inputs, that does not create a fresh independent review of their entire ancestry. In particular, the NW/NL ancestors of RP were not newly read in this review.

ALB's new arguments require no new external theorem: their proofs are finite Gaussian algebra, Bayes' formula, even-current parity, and elementary scalar inequalities. I did not adopt a new DSS or CJN theorem, an external correction, or the unreviewed TG/four-cycle claims as an ALB premise. The inherited zero-field covariance/domain comparisons in RP are used in their existing finite scope.

## 3. ALB1–ALB8: the actual experiment, amplitudes, and signs

ALB1 retains \(X=\sum_{x\in\Lambda}w_x\sigma_x\) over **all physical source vertices**, including source vertices with zero observation rate. It does not replace this by a source summed only over \(I\). The observer set \(I=\{q_i>0\}\) omits only tensor slots carrying a zero factor \(\sqrt{q_i}\). The source condition \(q_iF_i\le w_i\) and the separately stated \(\rho\le1\) are kept. With possible zero source weights, ALB does not incorrectly divide by them to derive the operator assumption. Its finite identities need neither assumption; ALB38 later uses both exactly as stated.

ALB2 is the original physical field. From
\(O_i=t\sqrt{q_i}\sigma_i+\sqrt t Z_i\), multiplying by \(\sqrt{q_i}\) gives
\(h_i=tq_i\sigma_i+\sqrt{tq_i}Z_i\). Thus \(v_i=tq_i\), the field has conditional variance \(v_i\), and no factor of \(t\) or \(\sqrt t\) is missing.

For one positive-rate coordinate the conditional field density is
\[
 \varphi_v(h-vs)
 =(2\pi v)^{-1/2}\exp[-h^2/(2v)-v/2+hs],\qquad s=\pm1.
\]
Adding its values at \(h=a\) and \(h=-a\) gives ALB3. It is independent of \(s\). Since the noises are conditionally independent given the complete spin configuration, their amplitude densities multiply and are the same for **every** configuration. This proves the stronger joint independence in ALB4, including all correlations within the physical Ising sample; marginal spin independence is not required.

Dividing the density at \(h=ae\) by the sum of its values at \(\pm a\) gives
\(e^{aes}/(2\cosh a)\), proving ALB5. This division also proves conditional independence of the signs given both \(a\) and the physical sample. Multiplication by \(\mu_\Lambda\) gives ALB6.

The normalized zero-field partition of the augmented graph is
\(Z_\Lambda(0)\prod_i\cosh a_i\). With the normalized-spin-count convention, its spin probability is exactly
\(\mu_\Lambda(\sigma)\prod_i e^{a_i\varepsilon_i\sigma_i}/(2\cosh a_i)\).
This verifies the claimed leaf interpretation with no missing powers of two. Summing each unconditioned leaf preserves the physical spin marginal, every physical source weight, and every physical correlation.

The identity
\[
 1+\theta_i\varepsilon_i\sigma_i
 =e^{a_i\varepsilon_i\sigma_i}/\cosh a_i
\]
proves ALB7 and the following displayed formula for \(\zeta_U\), including deletion of the fields on vertices absent from \(U\). At every finite amplitude, \(0\le\theta_i<1\), so all factors and every \(P_U\) are strictly positive. Summing the physical spins gives ALB8, and averaging each sign independently in the polynomial gives its exact total mass one.

The unnumbered sign-moment formula also follows directly: conditional on \(a,\sigma\), \(E[\varepsilon_i]=\theta_i\sigma_i\), and distinct sign coordinates are conditionally independent. Averaging the resulting product over the original physical law gives the stated moment. Thus the signs are generally dependent under their actual marginal law; no uniform sign replacement occurs.

The conventions for \(q_i=0\) and \(t=0\) are legitimate and necessary. The density formula ALB3 is used only when \(v>0\). A zero-rate physical field is exactly zero. Its optional fair auxiliary sign is explicitly a new variable, not the sign of zero. At zero time all amplitudes and \(\theta_i\) vanish, the channel polynomial is one, and the posterior is the prior. Removing pure-noise zero-rate observation coordinates does not alter any displayed function of the physical field or any posterior tensor.

## 4. ALB9–ALB18: all original pair and Gram normalizers

ALB9 is exactly RP's source-plus-vacuum **complete union component** law. The sum over the source endpoint is the original full nonnegative source sum. Both physical endpoints are marked even when their parity sources cancel. For a repeated endpoint the singleton current weight remains one. The exterior normalized partition is squared; it is not a single-current cluster coefficient.

For a given component,
\[
 R_C=\left(\prod_{i\in I\cap C}\operatorname{sech}a_i\right)\frac{P_C}{P}.
\]
Squaring gives ALB10. Squaring again for the other component and multiplying by the **one** actual conditional sign density \(2^{-m}P\) gives
\[
 2^{-m}b_Cb_D\,P_C^2P_D^2/P^3,
\]
not an inverse second or fourth power. Replacing each polynomial by its \(\zeta\) formula gives the second line of ALB11 with exactly one factor \((\prod_i\cosh a_i)^{-1}\). All deleted-domain factors are present. This agrees with RP4–RP5 and AC4 after the deterministic change of observation coordinate.

ALB12 is the conditional integral of this positive pair kernel; its second integral is the total mass \(\mathfrak Z_{C,D}(t)\). ALB13 is disintegration with the displayed normalized conditional sign law. ALB14 follows by dividing the full positive pair-weighted measure by its **total** mass. In particular, the amplitude density under that normalized pair measure is \(N_{C,D}(a)\gamma_t/\mathfrak Z_{C,D}\), which is not discarded before applying later scalar estimates. Positivity holds also for coincident components and repeated roots. At time zero, \(P=P_C=P_D=b_C=b_D=1\), so both masses equal one.

For ALB15 I independently differentiated the original finite ratio. Writing \(\delta_C=m-\widetilde m_C\),
\[
 \partial_{h_i}\log R_C=-\delta_{C,i},\qquad
 \partial_{h_j}\delta_{C,i}
 =\operatorname{Cov}_h(\sigma_i,\sigma_j)
    -\widetilde{\operatorname{Cov}}_{C^c,h}(\sigma_i,\sigma_j).
\]
It follows that
\[
 \partial_{h_i}\partial_{h_j}R_C^2
 =-2R_C^2\left[
   \operatorname{Cov}_h-\widetilde{\operatorname{Cov}}_{C^c,h}
                  -2\delta_C\delta_C^{\mathsf T}\right]_{ij}.
\]
Multiplying the two differentiated slots by their \(\sqrt q\) factors gives exactly ALB15's \(H_C\), with its sign and coefficient two. At zero field all means vanish and \(H_C(0)=B_C\). Neither the moving covariance difference nor the initial \(B_C\) is promoted to a positive-semidefinite matrix order.

RP's polarized covariance identity then gives, on every active root,
\[
 \kappa_{4,h}(X,s_k,s_i,s_j)
   =-2f_k E_{Q_k}[R_C^2(H_C)_{ij}].
\]
At zero field, squaring the **mean** yields
\[
 T_0=4\sum_k f_k^2
      E_{Q_k\otimes Q_k}\langle B_C,B_D\rangle_{\rm HS}.
\]
The deletion matrices are entrywise nonnegative at zero field. As every component contains its marked root, their \((k,k)\) entries are \(q_k\), giving \(g_k(C,D)\ge q_k^2>0\). This verifies ALB16's positive probability normalization and its allowed division by \(g_k\). With an active root, \(T_0>0\); with none, the original unnormalized tensor channels vanish by the inherited nonnegative current identity, and no normalized ratio is formed.

Every observer sum in this calculation is ordered and retains repeated physical labels. There is no missing multiplicity factor and no replacement of the squared component mean by a component second moment. In particular, source/root coincidence is already covered by the marked vacuum channel.

ALB17 is the definition of the original likelihood-only Gram mass with ALB12 inserted. For ALB18, expand the tensor square first, introduce ALB16, and then use ALB11. The factor \(g_k\) in \(\Pi_0\) cancels the displayed denominator, restoring \(4f_k^2/T_0\) times the two original component sums and the single actual output integral. The inner product of moving \(H_C,H_D\) can be signed, exactly as stated. No positivity of this moving contraction, no new source Gram measure, and no independent output factorization is assumed.

The finite integrability assertion is sufficient in all applications. In fact, one can also verify that fixed-component weighting preserves integrability of a general integrable \(H(h)\): conditional summation of spins in \(C\) gives
\[
 Z_\Lambda(h)\ge Z_{C^c}(h)Z_C(0)\ge Z_{C^c}(h).
\]
Here \(Z_C(v)\ge Z_C(0)\) for all real \(v\) follows from the zero-field spin-flip symmetry and Jensen, and \(Z_C(0)\ge1\) from Jensen under independent uniform spins. Hence \(R_C(h)\le Z_\Lambda(0)/Z_{C^c}(0)\), a finite **graph-dependent** bound. The manuscript's exponential-growth and Gaussian-tail argument also suffices for its bounded means, covariances, and finite matrix contractions. This finite bound is not a uniform-in-volume payment of the pair kernel.

## 5. ALB19–ALB20: posterior products versus annealed numerators

For fixed \(a\), Bayes' formula gives the posterior density \(\mu L_\theta/P\). Multiplying \(r\) conditional posterior expectations and integrating the one actual sign law contributes \(P\times P^{-r}=P^{1-r}\). This proves ALB19 for every integer \(r\ge1\). The joint law interpretation follows by leaving the replicas unsummed; summing them back gives
\(2^{-m}\sum_\varepsilon P^{1-r}P^r=1\).

In exponential notation each factor \(L\) contributes \((\prod_i\cosh a_i)^{-1}\), while \(P^{1-r}\) contributes the compensating power. The net factor is exactly one inverse product of coshes times \(\zeta_\Lambda^{1-r}\), as displayed. In particular, the four-replica expression retains its third inverse power.

ALB20 instead removes that sign-dependent inverse factor **by definition of a different auxiliary construction**, and then records its exact normalizer:
\[
 E_{\mu^{\otimes r}}\mathcal A_r(a)
    =2^{-m}\sum_\varepsilon P(\varepsilon;\theta)^r.
\]
Normalizing before or after amplitude averaging produces the respective density factors
\(Z_{{\rm ann},r}(a)^{-1}\) or
\((\int\gamma_t Z_{{\rm ann},r})^{-1}\), and those operations generally differ. Neither scalar can generally replace the sign-dependent factor in ALB19. All three constructions are explicitly specified, and no scalar normalizer is removed.

The special-case caveat in §10 is the only wording qualification here. It does not change either exact identity, their normalization, or any later estimate.

## 6. ALB21–ALB25: exact unconditioned physical current and Gram lift

ALB21 follows by summing all free leaf spins under the normalized partition convention. For every physical source channel the first current has parity source \(\{x\}\triangle\{k\}\), and the second has empty parity source. A leaf has degree one and is never a source. Its incident multiplicity must therefore be even **in each current separately**. Its parity contribution to the physical endpoint is also even, leaving exactly the original physical source constraints.

Consequently a current's edge weight factors into its original physical weight and a product of independent even leaf weights. Their sum is \(\cosh a_i\), and the normalized distribution is ALB22. At \(a_i=0\), the zero multiplicity has probability one. For one component's two currents, the probability that both leaf multiplicities vanish is \(\cosh(a_i)^{-2}\); its complement is \(\theta_i^2\), proving ALB23.

The factorization is independent of the physical source endpoint, including a repeated one. Thus it persists through the original full-source mixture with weights \(w_xG_{xk}/F_k\). The physical root component has precisely the original \(Q_k\), while independent Bernoulli occupancies attach leaves only to physical vertices already in that component. This proves ALB24. No leaf can join two distinct physical components or erase the marked root.

The normalized factors \(\cosh(a_i)^2\) cancel in the original two-current normalization. This is an exact cancellation inside the zero-field current law, not removal of the actual deleted-output likelihood ratio.

For the Gram statement, delete the complete extended component \(\widehat C\). Every surviving physical vertex retains only pendant leaves, and summing them contributes a constant independent of its spin. A surviving leaf with deleted parent is isolated; its normalized spin sum is also constant. The remaining physical marginal is therefore exactly the original zero-field Ising law on \(\Lambda\setminus C\). Extending its covariance by zero on the deleted physical vertices gives the original \(B_C\), independently of which particular leaves were included.

The full physical marginal is unchanged as well, so the physical source \(X\), \(F_k\), \(f_k\), every physical cumulant in \(T_0\), and each \(g_k(C,D)\) are unchanged. The Gram weighting therefore does not bias the auxiliary leaf occupancies at fixed physical \((k,C,D,a)\). This proves ALB25 exactly.

At the pair level there are two independent **double-current component constructions** conditional on their shared amplitude vector; equivalently, four individual currents supply the two independent leaf-occupancy vectors in ALB25. This is consistent with the two currents used to derive each Bernoulli parameter in ALB23. It does not replace that parameter by a single-current occupancy.

Crucially, all these currents are unconditioned zero-field currents. Conditioning the leaf spins to their observed signs gives the actual posterior and reintroduces ALB10–ALB19. The manuscript explicitly refuses to identify the physical projection of \(\widehat\Pi_{0,a}\) with an actual posterior component law. No source or observer weight is placed on the new leaves, and no covariance involving a newly observed leaf is added to the tensor norm. Zero-source physical vertices and zero-rate vertices therefore remain within the declared scope.

## 7. ALB26–ALB32: complete all-time scalar calculation

ALB26 uses an independent fair scalar spin only to describe the common one-coordinate channel. The even functions \(\tanh^2\) and \(\tanh^4\) have the same expectations under \(vS+\sqrt v Z\), under \(N(v,v)\), and under its absolute value. Since the actual magnitude law at every physical site was already proved independent of the entire Ising sample, these scalar functions apply to each site of any graph without assuming independent physical spins.

The fair-channel likelihood ratio gives \(E[S\mid H]=\tanh H=u\). Relative to the even unconditional density of \(H\), its conditional density given \(S=1\) is multiplied by \(1+u\). Both sides of ALB27 then reduce to the same even integral, since the terms with an odd power of \(u\) integrate to zero. Thus ALB27 holds for every stated bounded function \(\psi(u^2)\).

For ALB28, differentiation of \(E f(v+\sqrt v Z)\) on any interval bounded away from zero gives
\(E f'(H)+E[Zf'(H)]/(2\sqrt v)\). Gaussian integration by parts converts the latter term to \(\tfrac12E f''(H)\). The bounded derivatives used in ALB justify these operations. There is no separate factor from the spin mixture, because the relevant functions are even and the calculation uses the conditional \(+\) Gaussian throughout.

For \(f=u^2\), I obtain exactly
\[
 f'=2u(1-u^2),\qquad
 f''=2(1-u^2)(1-3u^2).
\]
Using ALB27 with \(\psi=1-u^2\), their drift-plus-half-diffusion expectation becomes
\[
 2E[u^2(1-u^2)]+E[(1-u^2)(1-3u^2)]
 =E(1-u^2)^2.
\]
This proves ALB29, including its normalization. Bounded convergence gives \(p(0)=0\). The inequality \(p'\le1-p\), integrated from positive \(\epsilon\) and then passed to \(\epsilon\downarrow0\), yields \(p(v)\le1-e^{-v}\) for every finite \(v\ge0\).

For the nontrivial middle comparison in ALB30, with \(b=e^{-v}\),
\[
 \tanh v-(1-e^{-v})=\frac{b(1-b)^2}{1+b^2}\ge0.
\]
Also \(\tanh v\le v\) follows by integrating its derivative bound. Thus the entire global chain ALB30 is correct. Since \(p(v)\le\tanh v<1\) at finite positive \(v\), monotonicity of \(\operatorname{arctanh}\) proves ALB31. For positive \(v\), the channel has nonzero continuous amplitude and hence \(p(v)>0\); at zero the bound holds with equality.

For \(f=u^4\), direct derivatives are
\[
 f'=4u^3(1-u^2),\qquad
 f''=12u^2-32u^4+20u^6.
\]
ALB27 applied to \(u^3(1-u^2)\) gives
\[
 p_2'=4E[u^4(1-u^2)]
         +E[6u^2-16u^4+10u^6]
      =6E[u^2(1-u^2)^2].
\]
Consequently \(p_2'\le6p\le6v\). Integrating with \(p_2(0)=0\) gives \(p_2\le3v^2\) for all \(v\), not just near zero. The other two bounds in ALB32 are respectively Jensen's inequality for the bounded variable \(u^2\) and the pointwise inequality \(u^4\le u^2\). Thus
\(p(v)^2\le p_2(v)\le\min\{p(v),3v^2\}\)
is correct globally.

No Taylor expansion or claim of a positive Taylor radius enters these estimates. The end-point limits are handled by bounded convergence and integrated differential inequalities, so no unproved analytic extension through zero is used.

## 8. ALB33–ALB39: shared amplitudes, the bilayer, and its full mass

For one lifted double-current component, its conditional physical law is the same \(Q_k\) for every \(a\). Mixing with the actual product amplitude law therefore leaves the physical component independent of the amplitudes. Independently mixing each leaf-edge Bernoulli parameter \(\theta_i^2\) gives ALB33 with parameter \(p(v_i)\le tq_i\). This concerns the unmasked auxiliary indicators; the manuscript does not infer independence of final leaf memberships after the random component mask is applied.

For the Gram pair, conditional on one shared \(a_i\), the two occupancy indicators are independent Bernoulli variables of parameter \(\theta_i^2\). Therefore their unconditional joint probabilities are
\[
 \Pr(1,1)=E\theta_i^4=p_{2,i},\quad
 \Pr(1,0)=\Pr(0,1)=p_i-p_{2,i},\quad
 \Pr(0,0)=E(1-\theta_i^2)^2=1-2p_i+p_{2,i}.
\]
This reconstructs all four entries of ALB34, including their nonnegativity and total mass one. Product amplitudes and conditional product leaf variables give independence across sites and independence from the physical \((k,C,D)\). The same-site covariance is \(p_{2,i}-p_i^2\), strictly positive when \(v_i>0\), because \(\theta_i^2\) is then nonconstant. Hence the author's warning against replacing \(p_{2,i}\) by \(p_i^2\) is substantive and correct. Restricting to \(i\in C\) and \(i\in D\) is kept separate throughout.

For the different auxiliary object \(\mathcal A_2\), averaging the common sign at one site kills the odd terms and leaves \(1+\theta_i^2\sigma_i^1\sigma_i^2\). The independent actual amplitude product law then gives ALB35 **pointwise in the replica configurations**. This does not assume those configurations were actual posterior replicas; it is the explicitly defined unnormalized numerator.

The elementary identity
\[
 1+p_i\tau_i=\operatorname{sech}j_i\,e^{j_i\tau_i},
 \quad\tau_i=\pm1,\quad j_i=\operatorname{arctanh}p_i,
\]
and ALB31 prove ALB36, with \(0\le j_i\le v_i=tq_i\) at every finite time. Normalizing this numerator against \(\mu_\Lambda^{\otimes2}\) gives exactly the stated zero-field bilayer. The prefactor \(\prod_i\operatorname{sech}j_i\) is retained before normalization.

Expanding the product in ALB35 gives
\[
 E_{\mu^{\otimes2}}\prod_i(1+p_i\sigma_i^1\sigma_i^2)
 =\sum_{D\subset I}\left(E_0\prod_{i\in D}\sigma_i\right)^2
                         \prod_{i\in D}p_i,
\]
which is all of ALB37. The equality with the exponential expression includes the same product of seches. Every term is nonnegative, and the empty subset is one. For two zero-field spins with correlation \(g>0\), singleton moments vanish and the sole nonempty contribution is \(g^2p(v_1)p(v_2)\), proving the displayed example. Independent copies of the whole physical block multiply this exact normalizer. At positive rates and time this gives the claimed exponential-in-block-count factor. The example diagnoses a possible bulk normalization loss; it is not a counterexample to an actual posterior tensor upper bound.

For ALB38, \(p_i,j_i\le tq_i\) and \(F_i\ge0\) give both source-row inequalities by multiplication with the **original** \(F_i\). Entrywise,
\[
 0\le\sqrt{P_*}G\sqrt{P_*}\le t\sqrt QG\sqrt Q=tA,
\]
and likewise for \(J_*\). These matrices are symmetric covariance congruences with nonnegative entries. For any real vector, replacing it by its absolute value and then applying the norm bound on \(A\) gives both operator estimates. This is not a positive-semidefinite deletion comparison. Zero rates have already been omitted from the observer matrix and make \(p_i=j_i=0\) if included by zero extension.

The claimed contact with MT is exactly accurate: MT4 with two copies uses vertical couplings \(tq_i\), while ALB creates \(j_i\le tq_i\). ALB does not invoke MT6, change the physical observer weights to \(j_i/t\), replace \(F\) by a bilayer source response, or claim monotonicity of a fourth tensor under increasing the vertical couplings. The fact that MT's general setup has strictly positive source weights creates no hidden gap here, because no MT theorem is being applied to ALB's broader nonnegative-source setup.

Finally, for four replicas the common-sign sum leaves the terms of degrees zero, two, and four in \(\theta\). Averaging the amplitude therefore gives exactly
\[
 1+p(v)\sum_{\alpha<\beta}\sigma^\alpha\sigma^\beta
    +p_2(v)\sigma^1\sigma^2\sigma^3\sigma^4,
\]
which is ALB39 with all six pairs \(\alpha<\beta\) included once. This is not a square of the two-copy coefficient and is not identified with the actual pair kernel. The latter still contains the deleted-copy numerators and \(P^{-3}\).

## 9. Exhaustive equation and prose coverage

| Frozen statement range | Independent reconstruction in this review | Result |
|---|---|---|
| ALB1–ALB2 and finite setup | Full source, physical slots, separate operator assumption, exact Gaussian field scaling | PASS |
| ALB3–ALB8 and following unnumbered moments/zero cases | Folded Gaussian density, joint magnitude independence, conditional signs, normalized leaf law, polynomial, sign moments, zero rate/time | PASS |
| ALB9–ALB14 | Original complete current law, squared exterior quotient, one actual sign draw, inverse third power, conditional and total pair normalizers, tilted amplitude marginal | PASS |
| ALB15–ALB18 and integrability paragraph | Hessian sign/factors, zero extension, original positive Gram law, ordered full tensor, exact moving-kernel average, finite integrability | PASS |
| ALB19–ALB20 and exponential/mixture formulas | Conditional replicas, retained inverse factor, exact auxiliary normalizer, order of amplitude normalization | PASS with §10's nonblocking generality qualification |
| ALB21–ALB25 and physical deletion argument | Partition factors, even leaf multiplicities in each current, complete components, repeated root, original source/Gram projection, physical observer restriction | PASS |
| ALB26–ALB32 and all displayed derivative/elementary calculations | Scalar Bayes identity, Gaussian generator, global \(p\), \(\operatorname{arctanh}p\), and fourth-moment bounds | PASS |
| ALB33–ALB34 and independence/strictness prose | Original physical independence, shared-amplitude joint table, masked versus unmasked variables | PASS |
| ALB35–ALB38 and examples/MT scope | Unnormalized bilayer conversion, exact partition, independent-block normalization growth, original source/operator bounds, no MT posterior transfer | PASS |
| ALB39 and final adoption boundaries | Four-copy local factor, all retained denominators, moving-Hessian and original-goal gaps | PASS |

This table is an index to the preceding complete arguments; it is not a substitute for checking them. The review covers the full frozen text, not just the listed equation labels.

## 10. Nonblocking clarification and exact unproved boundary

In §4 the wording “a different joint replica law” and “does not recover” describes the generally different constructions, not a universal theorem that their laws differ for every parameter choice. In particular:

- For \(r=1\), the factor \(P^{1-r}\) is one and \(Z_{{\rm ann},1}=1\); the two constructions agree.
- If \(P\) is constant in the signs, its sign-average normalization forces \(P\equiv1\). Then the two constructions also agree at that fixed amplitude for every \(r\). Examples include zero amplitudes and independent observed fair spins.

These exceptions follow immediately from the exact ALB19–ALB20 formulas and do not alter any subsequent calculation. I notified the author; the author confirmed that the intended statement is general noninterchangeability and explicitly accepted these exceptions. No frozen byte changed and no new mathematical premise or correction version was introduced. The review does not adopt a claim of universal inequivalence.

No other necessary mathematical correction was found. In particular, the following costs remain unpaid exactly as the manuscript states:

- The amplitude estimates are under the actual **unweighted** product amplitude law \(\gamma_t\). Under a normalized fixed pair law they require the nonproduct density factor in ALB14.
- The original pair keeps \(P_C^2P_D^2/P^3\), \(b_Cb_D\), its exterior fields, conditional mass \(N_{C,D}(a)\), and total mass \(\mathfrak Z_{C,D}(t)\).
- The auxiliary unconditioned leaf-current/Gram lift is not the conditioned common-sign posterior law.
- The deterministic bilayer belongs to the explicitly unnormalized numerator after its own normalization; \(\overline Z_{{\rm ann},2}\) is not bounded independently of graph size by this argument.
- The original moving \(H_C(h)\) is not replaced by \(B_C\); the general original \(\mathcal L(t)\), actual deletion fees, and complete fourth-tensor relative upper bound are not paid.
- No infinite-record or infinite-volume passage, no uniformity in the original spatial scale, and no scale-window exchange is proved here. The earlier results mentioned in the last paragraph are not withdrawn, re-proved, or assigned a new review vote.

All new verification was analytic. I ran no mathematical numerical experiment, symbolic enumeration, simulation, or implementation-mirroring test. File metadata and protected-byte checks are provenance checks only. The independent review is complete; its exact final file identity is supplied after whole-file actual readback, with the ALB frozen objects rechecked unchanged.
