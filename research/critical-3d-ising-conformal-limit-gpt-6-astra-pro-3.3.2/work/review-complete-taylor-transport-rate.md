# Independent review: the complete Taylor transport rate

Research batch 20, 2026-10-07. Unit: Ising 3.3.2. The reviewer is separate from the author. The complete new argument TR1–TR27 was reconstructed independently, including the finite-source inequalities being summed, before using the relevant portions of the peer reviews as a check. This is a mathematical and source-scope review; no numerical spin, current or theorem-checking test was run.

## 1. Frozen object and reading boundary

The reviewed publication object is work/complete-taylor-transport-rate.md, with the following exact content:

| Identifier | Value |
|---|---|
| Bytes | 21586 |
| SHA-256 | fb2c1ebc71b274c5140fd0b49bc3d4801e73ced38834d1c98619d2aff99baee7 |
| Git blob | 5ac2721da7c37f4943043550b0624a666334870a |
| Reviewed equations | TR1–TR27, all sections |

The two new Ising 3.3.3 main sources, fixed at commit 36721ad31a54f84965e18069de05c8c2c9e664d6, were read in full. Every stated new cardinality factor and guard exponent used by TR5–TR7 was independently reconstructed:

| Source under the 3.3.3 unit | Git blob | Reading and reconstruction |
|---|---|---|
| work/logarithmic-source-cardinality.md | b964a223878dfb7cbfdf886f0ae898a0207956e2 | Full main proof LC1–LC34; exact inverse tilt, two root directions, same-annulus source count, nonroot two-hit correction and finite-source passages |
| work/regular-guard-source-windows.md | 0a78185182e39d8e0bbeea1e4ed5b1bf2ae7a799 | Full main proof GS1–GS20; terminal guard selection and GS13–GS14 for every finite odd source cardinality |
| work/review-logarithmic-source-cardinality.md | 2899cb244ad849fb8f9b360c732cece419cb7719 | Directed reading of §5: fixed-source free-volume passage, complete counts and order of quantifiers |
| work/review-regular-guard-source-windows.md | 62d2f092637604570045670f553ce24e27678a08 | Directed reading of §§5–7 and §§9–10: real radii, both source directions, marked records, common thresholds and scope |

The peer reviews' verdicts are not assumptions in this review. The former CT1–CT7 qualitative transport proof and the PT original positive-Taylor source identities were fully reviewed during batch 19; that earlier work is retained with its provenance. The present review is not a new full audit of all ancestral quadratic, reflection, abundance or critical-continuity proofs. It checks the new derivations against their already audited input statements and follows the two new peer main proofs fully. Unit labels give none of these sources a privileged status.

**Verdict:** no mathematical defect was found in the frozen TR1–TR27 statement within these stated actual-lattice premises. The complete source sum and its normalizers are retained. The result is an explicit logarithmic transport theorem for the indicated original joint record. It does not establish the missing macroscopic even response, signed scale primitive, HI43 or full limiting field law.

## 2. The finite-source inequality has the required quantifiers

The critical point for an unrestricted Taylor sum is stronger than a theorem for a selected sequence \(k_R=o(\log R)\). TR5 and TR6 must hold for every finite odd \(k\), with one lower scale threshold independent of \(k\). The new peer proofs do provide this.

For the original fixed-source total law \(\nu_x\), the pair-plus-unchanged-spectator mixture has density \(K_x/\Omega_x\), with \(1\le K_x,\Omega_x\le k\). The common wired inverse observable is \(h_W=1/\widehat K_W\in[1/k,1]\). Its exact expectation is
\[
\lambda_x(h_W)=\frac{1-e_x}{\Omega_x},
\qquad
e_x=E_{\nu_x}\frac{M_W^x}{\widehat K_W}.
\]
Subtracting at the two roots, with \(R=\Omega_v/\Omega_u\), gives
\[
R-1=\Omega_v[\lambda_u(h_W)-\lambda_v(h_W)]+Re_u-e_v.
\]
The positive part costs \((k-1)D_W+ke_u\). Reversing the roots uses the reversed pair weights; either their TV difference or the uniform pair modulus bounds it without another factor of \(k\). The two reciprocal one-sided bounds imply \(|R-1|\le B_k\) even when \(B_k\ge1\). For the spin ratio, the only required small denominator is the pair-ratio error \(1-\eta\), where \(\eta\le CR^{a-\kappa}<1/4\). Its threshold depends on the fixed exponents, not on \(k\).

The marked record has a different source count:
\[
\operatorname{TV}_{\rm marked}
\le 2(\beta_u+\beta_v)+kD_W.
\]
The nonroot port-pair event costs \(Ck^2s^2R^{-\kappa}\). It is multiplied by another \(k\) in the relative multiplicity calculation, but not in the displayed marked-record bound. This verifies the \(k^3\) remainder in TR5 and the \(k^2\) remainder in TR6. The inverse-tilt and TV estimates permit a large right side; none imposes a hidden \(k\)-dependent scale threshold.

The reviewer also checked the local annular source accounting in the new LC proof. The same-annulus sum is symmetrized before estimating its source coefficients, giving \(Ck/L\). The different source-component correction retains \(k\binom{k}{2}\). The normalized marker mixture is compared to the original pair mixture at the original outer scale. These facts prevent a lost source factor from being hidden in the companion theorem.

For fixed finite sources, the original current normalizers are retained during volume exhaustion. Finite closed marked-component records include zero counts on crossing edges; the existing critical finite-component input allows the identities to pass to the complete total-current sigma algebra. Complete local integer counts use the common parity-conditioned Poisson kernel. A common quantitative bound for each already constructed finite-source infinite-volume law is sufficient here. No uniform rate of volume convergence in \(k\), and no current with an infinite source set, is required.

## 3. The terminal regular guard and the window capacity

The guard improvement retains both short-source denominators:
\[
\frac{\rho_H(S)}{g_*(H)}
\le \frac{C}{Sg_*(H)^2}.
\]
At a selected regular radius \(R_*\), the susceptibility lower bound and regular annulus properties give \(G(R_*e_1)\ge cR_*^{-5/3}\). With \(H=R_*/8\), MMS compares every pair in the short cube, since its \(\ell^1\) distance is at most \(6H<R_*\). Therefore \(g_*(H)\ge cH^{-5/3}\) at that selected guard. It is not asserted at every radius.

For \(\nu<1/5\), choose \(\nu<d\), \(\gamma_e>3/2\), and \(\gamma_ed<e<3/10\). A sufficiently separated regular family between \(S^d\) and \(S^e\) has order \(\log S\) members. Its final member supplies the guard; the preceding members remain inside the original admissible marker sectors. Removing one member does not change the logarithmic number of annuli. The error is
\[
S^{\nu-d}+\frac1{\log S}+S^{10e/3-1}
=O_\nu((\log S)^{-1}).
\]
The chosen guard need not be comparable to the largest allowed radius. All that is needed is its lower separation from the inner scale and its upper bound by the allowed outer scale. The construction is made for each sufficiently large \(S\), and hence is not a subsequence statement.

Taking \(s=R^b\), \(a<\nu b\), \(b<\kappa/2\), \(\nu<1/5\) and \(\kappa<1/3\) gives every \(a<1/30\). The polynomial remainder can be taken with
\[
0<c_a\le \min(\kappa-a,\kappa-2b).
\]
These parameter choices precede \(k\). They verify TR5–TR7, including real-radius rounding.

## 4. The full original list law and the common good event

TR9 uses the actual Gaussian weights divided by the actual \(V_N^{1/2}\), and the exact odd normalizer \(H_u(z)\). Repeated occurrence labels remain different indices, even when their spin factors cancel by parity. On each list, the current has its actual finite parity source and an independent vacuum. The countable positive mixture is well defined.

The one-root Wick bound and \(H_u(z)\ge z(Gf_N)_u\) give
\[
Q_u(m=2\ell+1)\le \frac{(z^2/2)^\ell}{\ell!}.
\]
Its unnormalized majorant is sufficient for every polynomial moment. I checked the displayed first three moments directly: using \((2\ell+1)^j\) and the Poisson factorial moments gives exactly \(1+2q\), \(1+8q+4q^2\), and \(1+26q+36q^2+8q^3\), each multiplied by \(e^q\). The bound is uniform down to \(z\downarrow0\); the proof never divides by a fixed positive lower bound on \(z\).

If spatial truncations are used, \(V_N^{-1/2}\) stays fixed. The intermediate variance is at most one, so the same majorant remains valid. The construction first uses the established finite-source free-state law and then sums its countable list weights. It does not claim a ghost-current equality or exchange an unproved infinite-source limit.

The good event removes only near occurrences and repeats. It does not restrict \(m\). Deleting a repeated pair from an ordered Taylor term leaves the same spin correlation and produces the exact identity
\[
E_{Q_u}\sum_{i<j}{\bf1}_{p_i=p_j}
=\frac{z^2}{2}\sum_x f_N(x)^2.
\]
The original near-root Wick calculation gives \(C_{A,Z}(R^2/\chi_N+R^3/N^3)\). The volume term has no extra susceptibility denominator. Combining the actual \(\chi_N\ge cN^{4/3}\) with \(R=N^r\), \(r<2/3\), gives precisely TR14. Both roots have the same good event and its bad mass tends to zero uniformly over the stated compact source region.

On a good list, its \(m\) ports are distinct and outside the same exclusion cube, so TR5 and TR6 apply with \(k=m\), however large this finite integer is. The abstract root mark and the occurrence indices provide one common record space. On the complement, repeated and near-root labels are restored in the final law.

## 5. Averaging before normalization closes the unrestricted sum

The exact density between the two conditioned list laws is
\[
\frac{dP_v}{dP_u}=\frac{\rho}{E_{P_u}\rho},
\qquad \rho=\frac{g_{vP}}{g_{uP}}.
\]
This follows by retaining the two original \(H\) factors and the two good-event probabilities until normalization. It is not obtained by cancelling \(H_u,H_v\) in the unconditioned laws.

Since \(Q_u(\mathcal G)\ge1/2\) eventually, every conditioned polynomial moment is at most twice its original moment. Hence
\[
\delta_u=E_{P_u}|\rho-1|
\le C\big[(\log R)^{-1}+R^{-c_a}\big].
\]
Only after this complete sum is performed is \(N\) chosen so that \(\delta_u\le1/2\). This implies \(E_{P_u}\rho\ge1-\delta_u\), followed by
\[
\operatorname{TV}(P_u,P_v)\le \frac{\delta_u}{1-\delta_u}.
\]
No uniform pointwise closeness for unbounded \(m\) is used.

The conditional joint-kernel error has moments \(m\) and \(m^2\); its average therefore has the same rate. Countable-mixture TV costs the list error plus the averaged kernel error. Restoring the two bad masses adds TR14. This proves TR19 for the full, unconditioned original record, including all Taylor orders and the original complete indexed partition. It also verifies TR20 without a hidden diagonal cutoff.

The admissible product \(ra\), with \(r<2/3\), \(a<1/30\), has supremum \(1/45\). Thus every fixed \(0<\zeta<1/45\) is covered. The explicit TR21 choices satisfy
\[
ra=\frac{31}{1600}>\frac1{52},\qquad
\nu b=\frac{1599}{50000}>\frac{31}{1000},\qquad
\frac{\kappa}{2}=\frac{33}{200}>\frac{41}{250}.
\]
Furthermore \(\kappa-2b=1/500\), \(rc_a=1/800\), \(rb=41/400\), and the slowest bad-mass power is \(4/3-2r=1/12\). Therefore TR22 has exactly the stated feasible \(N^{-1/800}\) remainder and buffer \(N^{41/400}\). No optimality is inferred.

## 6. Weighted multiplicity and the preserved local score

On every original list, \(1\le K\le m\), including repeated marks. In a conditional record, the same \(K\) observable has range contained in \([0,m]\), so its expectation difference is bounded by \(m\) times TV under the convention in TR17. The kernel term uses moments through \(m^3\).

For the list tilt, a conditional expectation bounded by \(m\) gives
\[
\left|E_{P_u}\frac{\rho}{\bar\rho}F-E_{P_u}F\right|
\le
\frac{E_{P_u}[m|\rho-1|]+\delta_u E_{P_u}m}{1-\delta_u}.
\]
Moments through \(m^4\) suffice. On a bad set, Cauchy–Schwarz gives \(E[m;\mathcal G^c]\le M_2^{1/2}Q(\mathcal G^c)^{1/2}\). The good-mass normalization correction is \(O(Q(\mathcal G^c))\), which is smaller. These bounds verify TR24 and TR25. Since \(\Omega\ge1\), the map \(1-\Omega^{-1}\) has Lipschitz constant one.

The wired count \(\widehat K_W\le m\) is indeed a common function of the ordered labels and the exterior total counts. The exact PT parity-resampling RN identity can therefore be tested against it; bounded preserved-label/exterior observables are also admissible. The restriction in TR26 is necessary: the original full partition need not be preserved by the local edge resampling. The manuscript states that restriction explicitly and does not convert the full-record TV theorem into an arbitrary local-score joint-law theorem.

The old Gaussian positive-field scalar profile bound is separately stronger for \(\Omega\) itself. The author correctly attributes that bound as old and identifies the new content as the full-record rate and its compatible weighted observables.

## 7. Scope for the original problem

The new result removes the former unspecified Taylor-cutoff modulus and enlarges the admissible root window. It retains the actual spin model, the complete Gaussian source weights, the variance and odd normalizers, and the full original indexed source partition.

It supplies no macroscopic cancellation in TR27. Directly chaining \(O(N^{1-\zeta})\) local windows with the proved \(C/\log N\) error does not even produce a vanishing bound. Nor is \(1/\log N\) integrable against \(dN/N\). These are limitations of the displayed estimate, not lower bounds on the true transport and not impossibility results for other arguments.

HI43 additionally concerns a retained first-color exterior, several target components, their joint deleted domains and a centered signed fourth remainder before the prescribed free-exhaustion upper limit. TR19 observes exterior total counts and one original marked partition. The manuscript neither identifies these different records nor declares their separate marginals independent. Its one inverse logarithm does not become a second inverse logarithm under the polynomial Taylor sum.

The frozen scope statements therefore match the proof: non-Gaussianity at all scales, the original pure-power normalization, unique full-mesh field convergence and the full conformal/OS conjunction remain unproved by this batch.
