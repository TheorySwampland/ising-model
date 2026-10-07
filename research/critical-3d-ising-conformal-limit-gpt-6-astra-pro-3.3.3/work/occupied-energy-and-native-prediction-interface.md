# Fixed-source intake: weighted occupied domination and native prediction

Publication note, Ising 3.3.3 batch 40: this complete frozen text is adopted with the [combined source audit](../input/sq-energy-source-audit.md). The intake below retains its historical no-write record and exact earlier source pins. Its scratch cache names identify the original read-only acquisition; the [publication manifest](../input/sq-energy-source-manifest.json) binds them. Propositions A–B are adopted after the [coordinating review](review-square-root-geometry-and-cubic.md).

Read-only follow-up to the frozen OE review, 2026-10-07 UTC. The four new main objects were fetched through the GitHub plugin at **7a89aed09edef496e26dbd331c6c40e4c0036704**, the mathematical commit preceding the reported b9d27e43ef76af11e94510a562fdfc328906085d head. No moving branch was used. Each local copy reproduces the returned Git blob exactly. This note does not change either frozen OE file, the frozen OE review, any unit file, or a remote ref.

**Decision:** the new weighted theorem supplies a genuine stronger occupied-measure input, already belonging to Ising 3.3.2. The native prediction theorem supplies a stronger sufficient amplitude criterion and a sharper finite two-hub upper kernel. Neither supplies the missing positive native prediction energy or a positive original fourth amplitude. Combining weighted domination with OE is useful, with the attribution and scale limitations below.

## 1. Exact objects and reading

The common repository directory of the four main objects is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/.

| Object | Bytes / lines | SHA-256 | Git blob |
|---|---:|---|---|
| weighted-occupied-branch-domination.md, WB | 28495 / 546 | 3a4e2fd22d41f6480f75c1de4f8a6fb31b9d67b296f2cb888ec1a3cbf63af455 | eceef2ccac6342183095c8312586b92c7fc0f007 |
| review-weighted-occupied-branch-domination.md | 32737 / 359 | a04592ed6e2c0dffe753893c33977134588ecdd463d2c098b9035a6c2d4e202e | 9a0bdd7aadab1e6a66e734a8b6f1cf0e529c4f76 |
| native-prediction-hit-kernel.md, NP | 33729 / 532 | 3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70 | fe778f350455c9d04d3357d7e81571d00ab7e121 |
| review-native-prediction-hit-kernel.md | 25106 / 278 | 7a2de9fb2c47840144cc3e680d700ee3ed0341625dbfd4d196e9053d4caf00ff | 0487dcd3619dda5047e12446958ced8483bcabc9 |

All four complete texts were read, including WB37, WBC1–7, NP1–30, their limiting sections, source records and review addenda. The proofs below were reconstructed rather than inferred from their pass labels. The historical NP15 terminology request is resolved in the canonical object: \(B_w\) is the positive standardized fourth **deficit**, or negative standardized fourth cumulant.

Additional sources were freshly fetched at NP's own fixed checkpoint **140d7bffe8643d9d196b846f1ed2aa037e2b5c74**. Their exact byte manifests and source copies are in dependency-identities.json and dependencies/. The main four-object manifest is source-identities.json and its copies are in sources/.

| Dependency and repository path | Git blob | Direct read/use in this intake |
|---|---|---|
| plain unit work/current-hit-prediction.md, HP | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Complete 474 lines. Reconstructed finite signed-field identity, variance remainder, singleton switch and clearing rank-one decomposition. Later Hellinger/exhaustion/reflected discussion was read; the separate reflected-screen proof was not freshly audited here. |
| defect unit work/two-hub-cluster-gluing.md, GL | 77f60338e5e28e35a74628681d620c0b589a8603 | Complete 314 lines. Reconstructed both partition-ratio directions, source-path remainder, six-assignment count and scale limitations. |
| defect unit msg/two-hub-switching.md, TH | f6c6461992c7fa0b0bf0948ddb46eef246accdb2 | Complete 241 lines. Reconstructed partition multiplicities and complete-response algebra. Its separate sixth-cumulant sign theorem is not needed or newly certified here. |
| Ising 3.3.2 work/selected-vacuum-swap.md, SV | a7b873611d51d627c1dc21c48bd053c1ac6be80e | Complete §9, lines 377–398, plus SV11 and its scope, lines 110–130. Recomputed finite parity tilt and qualitative fixed-source localization. Earlier swap/selection results and their complete primary chain are not freshly audited. |
| Ising 3.3.4 work/ghost-critical-geometry.md, GG | 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b | Complete §§6–7, lines 315–398. Recomputed original two-sourced-current padding/base-reserve law; did not certify preceding ghost/Palm derivations. |
| Unit 2 msg/native-augmented-collision.md, NA | 2054dd3117b45bc616415c53e01df5fb7f92c416 | Exact same 17077-byte object already fetched at 23d8f4e for the immediately preceding OE review. Its finite equations (1)–(11), including partition insertion and both record densities, were directly reconstructed there and checked against NP here. Later conditional pure-power applications are not inputs. |

Here “plain unit” means research/critical-3d-ising-conformal-limit, “defect unit” means research/critical-3d-ising-conformal-limit-defect, and the numbered GPT units have their actual full directory suffixes. The own OE review also directly read complete OA, OL, WC and their stated reviews at exact blobs 2cf90ce0…, d6afc6ee…, 00033e30…. WB retains these same bytes. Their full read limits, SQ/Hardy-growth history and the newly fetched native capacity source are recorded in ../occupied-energy-review/review-record-scale-occupied-energy.md; this intake does not silently broaden those earlier primary-source audits.

## 2. The WB finite proof is valid without final-component conditioning

Fix the marks and both current parities on an induced finite cubic graph. A parity-odd edge is forced occupied; a double-even edge is independently occupied with probability \(p=\tanh^2\beta\). This is the existing parity/count representation, valid whether the two current sources are pair/vacuum or two fixed pairs. It is not unconditional current-support FKG.

The queue algorithm assigns a first inspection to every edge incident to its eventual root component. Every nonroot processed vertex has a distinct occupied parent edge already inspected; its fresh degree is at most five. A candidate has at least two fresh edges and predictable observer weight \(f_z\). Its selected pair succeeds with conditional probability at least \(q=p^2\). All later candidate choices may be adaptive. The proof never conditions on the final component or claims independence of the resulting candidate set.

For \(J_f=\sum_{z\in K} f_z k_z\), complete-edge accounting gives
\[
3M_f-\tfrac12(D_{H,f}+\mathcal G_{H,f})
 \le J_f\le M_f+4T_f+5f_a.
\tag{IW1}
\]
Closed component-boundary edges still contribute to first inspection. For an internal edge, its earlier-end weight is at least half the two-end sum minus half the absolute difference. The graph-boundary deficit is retained. Consequently
\[
T_f\ge\tfrac12M_f-\tfrac18(D_{H,f}+\mathcal G_{H,f})-\tfrac54 f_a.
\tag{IW2}
\]
Thin induced graphs cannot be treated as full cubic graphs after dropping \(D\); WB does not do so.

For predictable \(h\in[0,m]\), the chord inequality gives
\[
E[e^{-shI}\mid\mathcal F]\le
 \exp[-q(1-e^{-sm})h/m].
\]
Freezing after at most \(|H|\) steps makes the displayed exponential a genuine finite-horizon supermartingale. With \(s=\varepsilon/m\) and
\(\kappa_\varepsilon=q(1-e^{-\varepsilon})/\varepsilon\), \(\alpha_\varepsilon=\kappa_\varepsilon/2\), it follows that
\[
E(\alpha_\varepsilon M_f-L_f)_+
\le \tfrac{\kappa_\varepsilon}{8}E(D_{H,f}+\mathcal G_{H,f})
 +(\tfrac54\kappa_\varepsilon+\varepsilon^{-1})m.
\tag{IW3}
\]
The positive residual has tail scale \(m/\varepsilon\); its exponential moment is not incorrectly asserted to be at most one. Every constant and sign in WB13–18 and WBC1–3 agrees with this reconstruction.

At fixed source scale, the summable observer, its full gradient density and the exponential are deterministically bounded. Missing ambient degrees vanish under outer exhaustion. On a fixed observer region its collar eventually lies inside the box, while outside that region both finite and infinite gradient tails are bounded by the same summable deterministic tail. Complete occupied support records, rather than just vertex sets, pass branch indicators. Endpoint cutoff removal uses the original mixture error \(1-V_{N,L}/V_N\). No infinite parity conditioning or scale-uniform outer threshold is needed.

Under the original Gaussian endpoint law, \(f_z=w_N(z)g(z/N)\) obeys \(|f_z-f_u|\le C_gN^{-1}w_{2N}(z)\). The broader Gaussian is only an observer:
\[
E_{Q_N}M_{w_{2N}}
 =V_N^{-1}\sum_z w_{2N}(z)F_N(z)^2
 \le C\chi_N.
\]
For each fixed \(\varepsilon>0\), (IW3) therefore gives
\[
E(\alpha_\varepsilon\mu_N(g)-\ell_N(g))_+
 \le C_{g,\varepsilon}(N^{-1}+\chi_N^{-1})\longrightarrow0.
\tag{IW4}
\]
This is an all-real-width statement at the prescribed critical free state. The finite theorem alone holds for arbitrary fixed positive coupling.

For any one joint limit, nonnegative-function Portmanteau and a countable nonnegative smooth determining family pass (IW4) without uniform integrability. Only after taking that limit use the countable parameters \(\varepsilon=1/n\). Hence the already published WB conclusion is
\[
\boxed{\alpha_*\mu\le\ell\le\mu\quad\text{a.s.},
 \qquad \alpha_*=\tfrac12\tanh^4\beta_c.}
\tag{IW5}
\]
The smaller \(\alpha=(1-e^{-1})\alpha_*\) remains in its finite-width \(O_\eta(N^{-1/2})\) relative-tail statement; no zero-cost choice \(\varepsilon=\varepsilon_N\downarrow0\) was made. WC then gives \(\ell(\mathbb R^3)>0\) a.s. and
\[
E[\ell(\mathbb R^3)^{-r}]
 \le(\alpha_*c_S)^{-r}\Gamma(1-r),\qquad 0<r<1.
\tag{IW6}
\]
These negative moments concern limits, not finite-width variables that can have zero branch mass.

WB37 is also valid as a finite theorem on the original two-sourced-current base with padding \(p_0=p/2\). The reserve probability \(p/(2-p)\) gives the original padding law exactly. All quantities must be base quantities and the theorem averages before base exposure. Neither WC source mass nor a lower-temperature Ising law is available for this base. Thus WB37 does not supply the missing short-bridge geometry.

## 3. Exact coverage and a combined OE consequence

WB already covers the stronger limiting occupied comparison, equal null sets/support and almost-sure nonzero occupied total mass. These cannot be presented as new OE achievements. Its finite comparison also supplies a quantitative relative-mass result absent from the older OA/OL input. The weaker OE local positive-probability conclusion remains correct, and its direct finite star argument remains a separate elementary proof.

WB does not prove diffuseness, Riesz energy, or Hausdorff dimension; its own comparison alone is explicitly compatible with a random atom. OE contributes the actual SQ record-scale bounds
\[
E I_s(\mu)\le C_s,\qquad
E I_s(\ell)\le C_s,\qquad 0<s<3/2
\tag{IW7}
\]
and the associated spatial small-diagonal control. These estimates are only on the deterministic SQ sequence and its subsequential measure limits. An arbitrary all-real-width WB tangent is not thereby an OE tangent.

**Proposition A (direct combined corollary, with separate source credit).** On every joint measure limit taken along the OE SQ sequence, (IW5)–(IW7) hold simultaneously. Both measures have strictly positive total mass almost surely, have identical null sets and support, have finite \(s\)-energy for every \(s<3/2\), and charge no Borel set of Hausdorff dimension below \(3/2\). In particular their supports have dimension at least \(3/2\) almost surely. This last statement is now nonvacuous for the occupied measure because WB, rather than OE alone, supplies its almost-sure nonzero mass.

Here is the complete measure-theoretic deduction. For the prescribed limit, continuity of total mass passes WC's bounded Laplace functional, so \(E e^{-t\mu(\mathbb R^3)}\le(1+c_St)^{-1}\). Sending \(t\to\infty\) proves \(P\{\mu(\mathbb R^3)=0\}=0\). On the one probability-one event where the measure inequalities hold for all Borel sets, \(\alpha_*\mu(A)\le\ell(A)\le\mu(A)\) proves equality of null sets. A point is outside the support precisely when one of its neighborhoods has zero mass; this proves equality of supports. The same inequalities give almost-sure strictly positive \(\ell\) total mass.

Intersect the finite-energy events for a countable rational sequence cofinal below \(3/2\). For any other \(0<s<3/2\), choose a larger such \(t\); the bound \(|x-y|^{-s}\le1+|x-y|^{-t}\) gives finite \(s\)-energy on the same sample. Fix either measure \(\nu\) on this event and write \(U_s(x)=\int |x-y|^{-s}\nu(dy)\). Finiteness of \(I_s(\nu)=\int U_s\,d\nu\) makes \(U_s\) finite \(\nu\)-almost everywhere. If a Borel \(A\) has positive \(\nu\)-mass, some \(E=A\cap\{U_s\le M\}\) has positive mass. For any covering set of diameter \(d>0\) meeting \(E\), choose \(x\) in the intersection; that set lies in the closed ball \(\overline B(x,d)\), and \(\nu(E\cap\overline B(x,d))\le M d^s\). Summing over a countable cover gives positive \(s\)-Hausdorff content of \(E\), hence \(\dim_H A\ge s\). Applying this for the cofinal rational sequence proves \(\dim_H A\ge3/2\) for every positively charged Borel set on this one sample. Finite energy also excludes atoms. Applying the result to the support, which has full and strictly positive mass, gives the stated support dimension. This argument does not take \(s=3/2\), or claim that every deterministic open set has positive mass on every sample.

For precision, (IW5) also implies \(\alpha_*^2 I_s(\mu)\le I_s(\ell)\le I_s(\mu)\) by product-measure ordering of the nonnegative kernels. It supplies no improvement of the strict endpoint. The regularized critical energy bound available from OE is still only \(O(1+\log N)\).

There is a modest useful normalized consequence of the same inputs. For \(\nu=\mu\) or \(\ell\), let \(\widehat\nu=\nu/\nu(\mathbb R^3)\). For fixed \(s<3/2\) and \(0<r<1/3\), Hölder gives
\[
E[I_s(\widehat\nu)^r]
 =E[I_s(\nu)^r\,\nu(\mathbb R^3)^{-2r}]
 \le (E I_s(\nu))^r
      \bigl(E\nu(\mathbb R^3)^{-2r/(1-r)}\bigr)^{1-r}<\infty.
\tag{IW8}
\]
Here \(2r/(1-r)<1\), so WC/WB supplies exactly the required negative moment; no independence is used. Constants can be uniform over these limit laws. This is a direct combination recorded here, not a new current comparison and not an endpoint-energy claim. It does not establish uniform integrability of the unnormalized energy random variables in the OE prelimit.

None of (IW5)–(IW8) turns the positive-union component into the first current's odd component. Successful WB branches can consist entirely of double-even padding edges. Neither dimension \(3/2\) nor smooth positive intensity forces two independent random components to meet; the parallel random-plane example in the frozen OE review remains a valid logical warning.

## 4. NP's native prediction interface and its stronger capacity constant

I independently reconstructed the HP finite identity used by NP. With observed set \(T\), interior \(I\), and arbitrary induced boundary field \(h\), switching with a ghost, retaining the fixed-total signs, gives
\[
Z_I(h)^2\operatorname{Cov}_h(\sigma_a,\sigma_b)
 =\sum_{C\subset I:\,a,b\in C}W_{ab}(C)Z_{I\setminus C}(h)^2.
\tag{IN1}
\]
Absolute convergence justifies signed ghost weights algebraically; no signed-current probability is used. The factor is one, including \(a=b\). Under the true boundary marginal, \(r_C=Z_{I\setminus C}(h)/Z_I(h)\) has mean \(Z_{V\setminus C}/Z_V\). Thus \(P_{ab}(T)=H_{ab}(T)-S_{ab}(T)\) with an entrywise nonnegative partition-ratio variance remainder. If either endpoint is observed the remainder is empty. This supplies \(v^{\mathsf T}P(T)v\le v^{\mathsf T}H(T)v\) for \(v\ge0\), not for arbitrary signed target weights.

Separately, two-vacuum component clearing gives
\[
H(T)=G-EG_{\mathrm{remainder}}
     =E\sum_j u_ju_j^{\mathsf T},\quad
0\preceq H(T)\preceq G,\quad H_{ta}(T)=G_{ta}.
\tag{IN2}
\]
Each singleton loss has \(u(a)=G_D(a,t)\) in its actual free remainder. Iterated conditioning proves the telescope without current-component association. The boundary rows and positivity imply the Schur inequality
\[
H(T)\succeq G_{\cdot T}G_T^{-1}G_{T\cdot}.
\]
Finite energy makes the finite matrix \(G_T\) strictly positive. The signed linear test coefficients are legitimate auxiliary optimizers, distinct from the nonnegative source weights defining current laws.

For every fixed deterministic \(T\), compute linear projection energy \(\mathcal L_v(T)\) and full spin posterior energy \(\mathcal P_v(T)\) under the original spin law. Then evaluate those deterministic set functions at the independently sampled native odd component \(S\). This is not conditioning the spin law on current information. NP correctly proves
\[
0\le
\mathfrak L_{w,v}:=\frac{E_{\mathrm{native},w}\mathcal L_v(S)}{V_v}
\le
\mathfrak P_{w,v}:=\frac{E_{\mathrm{native},w}\mathcal P_v(S)}{V_v}
\le\theta^{\mathrm{native,aug}}_{w,v}
\le2\delta_{w,v}-\delta_{w,v}^2.
\tag{IN3}
\]
The last step is the already credited NA comparison with one native and one independent full-domain augmented component. Its inside-record densities are \((1-\ell)a^2\) and \((1-\ell)ab\), \(0<a\le b\le1\). Cauchy–Schwarz yields the upper direction; \(\ell=1\) is a separate cemetery case. Two augmented components cannot replace the native first factor.

Inverting (IN3) gives
\[
\delta_{w,v}\ge1-\sqrt{1-\mathfrak P_{w,v}}
 \ge\tfrac12\mathfrak P_{w,v}\ge\tfrac12\mathfrak L_{w,v}.
\tag{IN4}
\]
For equal sources the standardized deficit is \(B_w=2\delta_{w,w}\), so \(B_w\ge\mathfrak P_{w,w}\ge\mathfrak L_{w,w}\). NP16's further mean-deleted-variance refinement follows by weighted Cauchy–Schwarz in NA; its full-source extension is not automatically added beyond the manuscript's explicitly passed NP1/14/15.

**Proposition B (published NP interface applied to the OE native gate).** For comparison with OE19, write
\[
\operatorname{Cap}_+(S;F,G)
 =\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset S}}
   \frac{(F\cdot b)^2}{b^{\mathsf T}Gb},
 \qquad c=E_{\mathrm{native}}\operatorname{Cap}_+(S;F,G)/V.
\]
Empty-set capacity is zero. The signed Schur supremum contains this positive cone, so \(0\le c\le\mathfrak L\le1\). A genuine stronger replacement for the old finite capacity inequality is therefore
\[
\boxed{\delta\ge1-\sqrt{1-c}\ge c/2.}
\tag{IN5}
\]
OE used \(c/4\), coming from the looser two-hit second moment followed by NA. The improvement and signed/full-posterior enlargements belong to NP's published interface; they do not invalidate OE's conservative bound.

If the hypothetical native event in OE19 has probability \(a>0\), supports a probability vector in the fixed macroscopic core, and has uniformly bounded regularized \(3/2\)-energy, OE18 still gives \(\operatorname{Cap}_+\ge c_0V\) there. Now (IN5) gives \(\delta\ge1-\sqrt{1-a c_0}\ge a c_0/2\). The two missing premises remain exactly native membership and critical-order energy. No WB consequence supplies either. A large augmented occupied mass cannot be substituted in this criterion.

## 5. Full two-hub audit and its limitation

For two distinct observed sites \(z,x\), odd spin-flip functions of their two bits are linear. With \(g=G_{zx}<1\), their covariance inverse therefore computes the full posterior exactly. Inclusion–exclusion of singleton hits gives
\[
\mathcal K_{ab}(z,x)=\mathscr B_{ab}(z,x)-S_{ab}(\{z,x\}),\qquad
\mathscr B_{ab}
=\frac{g(G_{az}G_{bx}+G_{ax}G_{bz})
 -g^2(G_{az}G_{bz}+G_{ax}G_{bx})}{1-g^2}.
\tag{IN6}
\]
The remainder is entrywise nonnegative; in this two-observation case it is also PSD because posterior and linear projection coincide and (IN2) applies. This PSD assertion is not extended to general \(T\). The new kernel itself need not be PSD.

Subtracting (IN6) from the older one-sided source-path upper bound gives
\[
L^z_{ab}-\mathscr B_{ab}
 =\frac{g^2}{1-g^2}
 (G_{ax}-gG_{az})(G_{bx}-gG_{bz})\ge0
\]
by GKS, and swapping the hubs gives the maximum subtraction. Comparing GL19a also gives NP23's exact source-loss decomposition into this rank-one product plus the posterior remainder. Direct smearing yields NP24 and its bound \(2g/(1+g)\) after division by positive \(F_zF_x\). Distinct \(g=0\), zero source correlations, repeated endpoints and \(z=x\) all have the stated unnormalized/singleton definitions; the \(g=1\) quotient is never used. The four-leaf-star example and its strictly positive difference were independently substituted and agree.

GL's two exact factorizations were directly checked. Removing one source component decreases the surviving source correlations, so the source-restriction ratio is at most one. Gluing two disjoint independent complete component records introduces instead
\[
\left[\frac{Z_VZ_{V\setminus(S\cup T)}}{Z_{V\setminus S}Z_{V\setminus T}}\right]^2\ge1.
\]
The latter follows from GKS II between the two disjoint coupling groups and restoration of direct cross edges. It does not reverse the former ratio. The independent intersection union bound and the seed cap then give NP26. The pointwise nonnegative hierarchy \(\mathcal K\le\mathscr B\le L\) justifies replacing both kernel factors and then the minimum; no PSD of \(\mathscr B\) is needed.

TH's component-parity count gives
\[
2(T_{zw}+D_{zw}+H_{zw})
 =\sum FF+g^2Q_C+g\,\partial_{J_{zw}}Q_C.
\]
The six oriented seed masses sum to half of the three \(\sum XX\) terms. Solving for \(2T\) and using the capped \(H\) lower bound proves NP28 with all its signs: the complete bond response, negative \(\sum XX-\sum FF\), prediction cap, and \(-2D\). Repeated marked occurrences do not change the parity count. For equal hubs, the singleton kernel and its diagonal pivot term preserve the cancellation rather than dropping the diagonal. The common four-source component has raw mass \(Q_C/2\), so NP29's conditional occupation normalization is \(Q_C^{-1}\sum 2T\,u_zu_w\), valid only when \(Q_C>0\).

This is an actual finite upper-kernel improvement. The retained pivot tail is still \(O(|x|^{-4})\), and no critical-scale gain or positive \(Q_C\) amplitude follows. I did not use TH's optional \(U_6\ge0\) input or certify an unsupplied strict lower bound for the posterior remainder.

## 6. Limit order and final adoption boundary

NP's limiting argument is adequate in its stated order. Fixed finite observed \(T\) has strictly positive spin-pattern probabilities by finite energy, so both its finite covariance inverse and full posterior are continuous under free-box exhaustion. Native localization retains first-current zero/positive-even/odd states, not merely union support.

The explicitly read SV34 construction starts from a vacuum, tilts by the finite-local bounded density \(t^{|F|-2|\eta\cap F|}/g_A\), toggles parity and resamples only the finite path-set counts. The bound \(g_A\ge t^{|F|}>0\) is fixed-source. Two-vacuum finiteness from the retained SV11 screen survives the bounded tilt and finite edge modification. Applying the construction to both vacuum colors gives two fixed sourced currents when needed. No growing-source uniform arm estimate is claimed.

At a fixed localization cube there are finitely many possible native sets, and their energy bounds are all at most \(V_v\). This supplies uniformity for averaging before the cube grows. Local integer-current convergence plus complete-component localization passes the distinct terminal masses \(T,D,H\), not only their sum. Fixed-source pivot sums pass by the summable \(O(|x|^{-4})\) envelope. The response passes through its finite spin-insertion expression, without differentiating an infinite-volume limit.

After the outer-volume passage, ordered source cutoff error is exactly \(1-V_{w^{(R)}}/V_w\) in the unchanged finite-pair kernel. For the target cutoff, either projection is an \(L^2\) contraction, and the square roots of its energies differ by at most \(\|v-v^{(R)}\|_1\), uniformly over every finite observed set. Only after these fixed-scale constructions does the macroscopic scale vary. This proves the claimed full summable-source NP1/14/15 scope and leaves the native law unchanged.

There is no mandatory mathematical correction to the four new canonical objects within the reconstructed claims. Their review labels were not premises. No old field-limit, activity enumeration, sixth-sign, reflected-screen or ghost/Palm proof outside the stated read scope was newly certified. No simulation was needed; byte hashing only binds the read objects.

The frozen OE review remains correct for its earlier fixed sources. A new adoption may cite WB for occupied measure comparability/nonzero mass, retain OE for record-scale strict-subcritical energy and diffuseness, and cite NP for the improved native prediction/capacity criterion. It must still leave the original fixed-power/full-limit, strictly positive non-Gaussian amplitude, and special conformal transformation obligations open.

