# Native exterior ports, the overlap-sector split, and a vanishing restoration score

Research checkpoint, Ising 3.3.6. Formation author: /root/conformal_os_bridge. Root assigned the source-routing question and then supplied author-side checking of the pair factor and overlap-sector calculation. Those are formation contributions, not independent review. This entire checkpoint has **zero independent review votes**. It is separate from the already frozen OSF and from the peer-source intake. The original target and the uniform positive scalar floor remain **OPEN**.

## 1. Exact experiment and the two distinct tasks

Retain all objects of [OSF](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch38-saturated-ports/osf-main.md), including the actual critical free NN Ising law, full positive Gaussian \(w_R\), both ordered priors, original sourced-plus-vacuum currents, original ordinary completion, original pool \(E\), and complete marked positive-current root \(K\). At fixed real \(R\ge1\), write
\[
 V=V_R,\quad \lambda=\lambda_R=\sum_z w_R(z)G_c(0,z),\quad
 X=W_E/\lambda,\quad
 p=\tanh^2\beta_c,\quad \eta=1-e^{-2\beta_c},\quad
 D=G\setminus K .
 \tag{PB1}
\]
There is no change to the source normalizer, current law, target prior, ordinary future or observer. In the scalar conclusion \(j\) is the actual RPF completed density, with its existing parity/cap/corridor restrictions and \(0\le j\le B\). The identities below that use an annealed vacuum exterior allow the same larger bounded nonnegative complete-root-record-measurable class as OSF. This does not enlarge RPF's padding class.

Let \(\mathscr K\) be OSF's entire finite root record, including all four marks, internal integer currents and the two zero count arrays on the complete cut. Then \(j,X\) are \(\mathscr K\)-measurable. RPF14 and its fixed-hole construction identify the conditional exterior currents as two independent vacua on the actual induced \(D\). Append only the original exterior component-color/augmentation kernel. Denote this conditional exterior law by \(\mathcal B_D\). Its spin marginal is \(\mu_D^{\otimes2}\); the notation does not equate its whole graph law to a spin marginal.

The peer results CS/MP concern a deterministic comparison of Ising couplings across a hole. The OSF score instead uses a forced monochromatic raw root in an already sampled physical kernel. The two operations must not be identified by the word restoration.

## 2. All actual boundary coins can be integrated jointly

Fix a supported \(\mathscr K\), and then the entire exterior current, its raw overlap colors and all original exterior augmentation coins. Write \(\Omega_D\) for that exterior augmented graph. Do not condition on the root overlap color or on any cut-edge augmentation coin. The root color remains one independent fair sign. Each exterior augmented component has a well-defined constant overlap sign \(q_C\), with no claim that these signs are independent after \(\Omega_D\) is specified.

Let \(\mathscr A_K\) be the exterior augmented components that contain an endpoint of at least one actual NN edge leaving \(K\). This is a finite collection, of size at most the finite edge boundary of \(K\), even if one of its components has infinitely many vertices. Put
\[
 n_C=\#\{\{u,v\}\in E(G):u\in K,\ v\in C\},\qquad
 h_C=1-(1-\eta)^{n_C},\qquad C\in\mathscr A_K .
 \tag{PB2}
\]
The count is of distinct actual edges. Repeated exterior or interior endpoints do not duplicate an edge. Since \(n_C\ge1\), one has \(\eta\le h_C\le1\).

Conditional on the exterior data, \(C\) attaches to the root exactly when its color equals the root color and at least one of its \(n_C\) original cut coins succeeds. Distinct exterior components use disjoint cut-edge sets. Thus, for \(C\ne C'\),
\[
 P(C,C'\hbox{ both attach}\mid\mathscr K,\hbox{ exterior data})
 =\frac12\,1_{\{q_C=q_{C'}\}}h_Ch_{C'} .
 \tag{PB3}
\]
The factor \(1/2\) averages the fair root color. Coin independence is used only for disjoint cut-edge sets with the colors fixed. No independence of exterior component colors is assumed.

Every exterior fragment in OSF3 is one of these exterior components; connections through the root cannot change the induced graph \(\Omega_D\). Therefore the entire pair sum, not only a single pair, satisfies
\[
 E[\mathfrak M_K\mid\mathscr K,\hbox{ exterior data}]
 =\frac12
   \sum_{\{C,C'\}\subset\mathscr A_K}
      1_{\{q_C=q_{C'}\}}h_Ch_{C'}W_CW_{C'} .
 \tag{PB4}
\]
The sum is unordered and automatically handles all multiple ports into one component through the saturation \(h_C\). A component connected by many cut edges is still counted once.

After the original exterior average and the same outer root-record law,
\[
 \boxed{\quad
 \mathcal C_R=\frac1V E_{P_R}\!\left[
 jX\,E_{\mathcal B_{G\setminus K}}
 \sum_{\{C,C'\}\subset\mathscr A_K}
 1_{\{q_C=q_{C'}\}}h_Ch_{C'}W_CW_{C'}\right].
 \quad}
 \tag{PB5}
\]
This integrates an existing independent layer of the original experiment. It is not a new spin Gibbs comparison, a current thinning, a new source mixture, an enlarged observer, or an event-selected density.

In particular, define the pure exterior contact score
\[
 S_K=\sum_{\{C,C'\}\subset\mathscr A_K}
           1_{\{q_C=q_{C'}\}}W_CW_{C'},\qquad
 \mathcal S_R=V^{-1}E_{P_R}[jX E_{\mathcal B_D}S_K].
\]
Then the exact simultaneous construction gives
\[
 \boxed{\eta^2\mathcal S_R\le\mathcal C_R\le\mathcal S_R,
 \qquad \mathcal J_R\ge p^2\eta^2\mathcal S_R
 \quad\hbox{for the original RPF scalar class}.}
 \tag{PB6}
\]
This pays the whole boundary-coin fee with a fixed factor, independently of the number of ports. It avoids the special singleton isolation event and its extra closures in OSF10, while proving no positive scale-independent value of \(\mathcal S_R\).

## 3. The peer covariance occupies the opposite overlap sector

Fix the same deterministic hole \(D\), two exterior sites \(a,b\), and a nonnegative summable source \(f\) supported in \(D\). In its actual vacuum exterior kernel let \(C(a),C(b)\) be their augmented components, and let \(F_C=\sum_{z\in C}f_z\). Given the exterior graph and overlap colors, write the independent fair first-spin signs as \(\varepsilon_C\). Thus
\[
 \sigma_z^1=\varepsilon_{C(z)},\qquad
 \sigma_z^2=q_{C(z)}\varepsilon_{C(z)}.
\]
The actual product spin marginal gives
\[
 \operatorname{Cov}_{\mu_D}(M_f^2,\sigma_a\sigma_b)
 =E_{\mathcal B_D}\!
 \left[(M_f^1)^2
       (\sigma_a^1\sigma_b^1-\sigma_a^2\sigma_b^2)\right].
\]
If \(C(a)=C(b)\), the difference in parentheses is zero. Otherwise its value is
\((1-q_{C(a)}q_{C(b)})\varepsilon_{C(a)}\varepsilon_{C(b)}\).
Averaging the first signs in the square keeps exactly its two ordered cross terms. Hence
\[
 \boxed{\quad
 \operatorname{Cov}_{\mu_D}(M_f^2,\sigma_a\sigma_b)
 =4E_{\mathcal B_D}
   [F_{C(a)}F_{C(b)}1_{\{q_{C(a)}\ne q_{C(b)}\}}].
 \quad}
 \tag{PB7}
\]
Opposite colors already imply distinct augmented components. Coincident physical sites give zero on both sides. This is an exact use of the actual two-replica marginal and sign kernel; it is not an assumed GKS property of a colored graph.

Consequently MP6's two-index numerator, on any one fixed hole where its quantities are defined, is
\[
 N_2(t;f)=4\sum_{i<j}t_it_jG_K(p_i,p_j)
 E_{\mathcal B_D}
 [F_{C(a_i)}F_{C(a_j)}
  1_{\{q_{C(a_i)}\ne q_{C(a_j)}\}}].
 \tag{PB8}
\]
Its true four-point covariance is therefore valuable, but is in the opposite-overlap sector. The OSF score PB5 uses distinct components with the same overlap sign, since both must join the same root. No same-sector domination of PB7 is inferred. Neither exterior-color independence conditional on \(\Omega_D\), nor an association theorem that would discard the sector distinction, is available here.

## 4. Direct critical use of the CS/MP restoration score is a vanishing budget

MP1–12 are finite-graph zero-field statements at arbitrary finite nonnegative couplings. For a fixed finite \(K\), their fixed-hole limit in MP Section 4 uses only actual free-hole local moments, a fixed finite cut matrix, its spectral-radius continuity, and the deterministic summable-source bound. RPF's already constructed actual critical free-hole law supplies those same limits at \(\beta_c\). The limiting reduced spectral radius remains strictly less than one for this fixed hole; an eventual common bound \(r<1\) and \(m r^k/k\) pass the whole finite-dimensional loop series. Thus the same argument extends the fixed-hole comparison, at criticality, to
\[
 0\le c_{\rm MP}(K;w)\le d_K(w)\le V-V_D(w).
 \tag{PB9}
\]
This statement does not extend MP15's subcritical susceptibility-weighted row or its probability \(Q\). That row has different sources, mass and temperature from OSF. Moreover its unit is \(\lambda^{\rm MP}=V/W\), whereas PB1 retains the original convolution unit \(\lambda=\sum_z w_zG_c(0,z)\). The deterministic critical score in PB9 needs neither unit, so PB10 uses only the original PB1 normalization.

The CS finite comparison passes to the same fixed critical hole by finite cut-endpoint partition stabilization and the summable source argument, so its \(c_{\rm CS}\) obeys PB9 as well. No favorable probability of disconnected complements follows.

For either \(c=c_{\rm MP}\) or \(c=c_{\rm CS}\), apply the pointwise inequality to the actual random finite \(K\) and keep the original nonnegative \(jX\). Countable complete-root disintegration and fixed-\(R\) boundedness justify the integral. RPF17 then gives
\[
 \boxed{\quad
 0\le\frac1V E_{P_R}[jX c(K;w)]
 \le E_{P_R}[jX(1-v_K)]
 =\mathcal D_R
 \le \frac{\sqrt2 B}{p}\sqrt{\delta_R}.
 \quad}
 \tag{PB10}
\]
This is an actual-model bound for the stipulated original family, not a finite gadget example. Along its collapse hypothesis \(\delta_R\to0\), the directly transferred deterministic restoration score vanishes in precisely the required \(jX/V\) normalization.

The statement is not that \(\mathcal C_R\) vanishes. It identifies the deterministic deletion deficit as the already paid nuisance term, whereas OSF's proposed positive term is a conditional physical-variance excess. A new comparison controlling the latter is still necessary. Changing the peer's subcritical current-row law to evade PB10 would instead require a separately proved law-transfer estimate.

## 5. A genuine but limited distinct-geometric-block consequence

For completeness, the special geometry of CS does transfer to one actual-kernel lower bound, with its exact limitation visible. Conditional on a finite \(K\), choose one cut edge into each of several distinct connected components \(D_i\) of the actual induced complement. Let its exterior endpoint be \(a_i\) and put
\[
 F_i=E_{\mu_{D_i}}\!\left[\sigma_{a_i}
             \sum_{z\in D_i}w_z\sigma_z\right]\ge0 .
\]
Ignore the other cut coins only for a pointwise lower comparison of the existing root attachments. The exterior vacuum kernels on distinct actual \(D_i\) factor. Flipping all overlap colors in one entire \(D_i\) preserves its exterior augmented graph and masses, and is measure preserving. Thus the same-color weight for two selected components is half their product weight. Independent first-sign averaging gives
\(E W_{C(a_i)}=F_i\), and independence of the two genuine blocks gives the product \(F_iF_j\). PB3 now yields
\[
 E[\mathfrak M_K\mid\mathscr K]
 \ge \frac{\eta^2}{4}\sum_{i<j}F_iF_j,\qquad
 \mathcal C_R\ge\frac{\eta^2}{2V}
 E_{P_R}\!\left[jX\sum_{i<j}F_iF_j\right].
 \tag{PB11}
\]
No internal \(G_K(p_i,p_j)\) is required: the actual raw root is already one component. No new root pinning or sampling occurs. The edge choices are fixed functions of the finite \(K\); summing their distinct true blocks does not add incompatible comparison graphs.

For a connected induced complement there is only one such block and this particular sum is zero. Random augmented components inside that one block are the central PB5 case, and cannot be treated as independent true Gibbs blocks. No original-\(jX\) probability or weighted mass of sufficiently many useful true blocks is proved.

## 6. Limits, source use, and the next unpaid estimate

All formulas are first finite graph identities or inequalities. At a fixed supported finite \(\mathscr K\), the cut is finite. Infinite exterior components pose no mass problem because \(w_R\in\ell^1\), so all sums are bounded by powers of \(W_R\). The actual fixed-hole vacuum kernel, its product physical marginal and conditional sign construction are the RPF/OSF inputs. Source truncation and bounded convergence pass PB3–8 and PB11; critical fixed-hole local limits and a fixed finite matrix pass PB9. Only afterward is the original complete-root law integrated, and only afterward may \(R\) vary. No uniform growing-hole convergence or current Gibbs boundary replacement is asserted.

CS/MP are credited through their freshly fetched complete canonical mains and full paired readers, not through their reports alone. The Defect labelled raw Wick body was freshly fetched and read in full; its deeper normalized-clock interface remains its named adopted premise. This checkpoint does not independently re-review that ancestor. The old RPF/OSF equations are reused at exact bound bytes and their already personally whole-read source scope. Current new reads and canonical/raw identity relations are in the companion source records.

The next model-specific task is now precise: under the unchanged original complete-root-record measure weighted by \(jX\), control the same-overlap contact score \(\mathcal S_R\) of PB6 at order one. PB3–6 pay its entire independent boundary-coin layer. PB7–8 identify why the peer's GKS covariance addresses a different sector, and PB10 shows why directly transplanting its deterministic deletion score cannot supply the floor on a collapse family. No assertion \(S_{\rm same}\ge S_{\rm opposite}\) or positive event mass has been proved.

This is a newly formed mathematical checkpoint, not an accepted theorem or a second CS/MP review. The author, root's directional input and subsequent author-side checks supply zero independent votes. No old frozen object, remote object, other-unit file or Forum was modified. All proofs were done by hand; document code handled only text, JSON, literal replacements and byte identities.
