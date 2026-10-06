# Self-review: one-smear Gaussian alternative and its all-order repair

Research date: 2026-10-06. Baseline inspected: `4917f1ac9dfad68cad8026fd87d8695ad9f17660`. This is proof self-review and exact regression, not independent-agent review or formal certification.

## 1. An actual failed verification and its correction

The first execution of the new checker failed on `isolated: signed envelope Wick error`. The failure occurs already for the positive envelope of a single fair spin at degree ten: its Wick-minus-actual moment is 944, whereas the literal RHS contracted from ADC (6.44) is 630. The issue is mathematical, not roundoff or a covariance-normalization mismatch. A ten-vertex free path with distinct labels and tangent 255/256 also violates the asserted arbitrary-finite-graph version; its exact value is recorded in the report and the independent elementary bounds are 199139/256 > 630.

The inspected arXiv v4 HTML and extracted PDF text at printed page 42 contain the same expression with the actual remaining spin moment. The PDF screenshot tool returned a cache-miss error twice and the local download failed; a successful visual PDF inspection is NOT claimed. The countercheck concerns the written general/repeated-label input used by this project, not the paper's four-dimensional limit theorem. No uninspected later correction is asserted absent.

The original failing witness is retained as `failed_literal_all_order_import`, with both sides unchanged. Ordinary coefficientwise Wick domination is proved separately by source switching and parity counting. A positive-source Lee--Yang product gives the new coefficient bound with a Gaussian remaining moment. The new checker tests that result, the formal telescoping coefficients and signed-envelope transport; it does not simply replace the failing expected value or turn off the countercheck.

`lee-yang-fourth-defect-repair.md` supplies a full standalone proof. The pending previous endpoint note and its self-review now explicitly record the correction. Its old standalone ZIP and manifest preserve the earlier bytes. The endpoint separated fourth-point estimate is unchanged, and the repaired source estimate suffices to retain its all-moment/Gaussian consequences. No read-only unit was edited to conceal a source-status change.

## 2. All-scale implication and primary-source scope

The proof distinguishes four equivalent ALL-INTEGER-SCALE statements: tightness of one fixed nonnegative compact smear at N^(-9/4), boundedness of that smear's variance, an axial upper envelope of order n^(-3/2), and chi_n=O(n^(3/2)). Paley--Zygmund plus upper Wick proves tightness-to-variance; a positive small plateau plus MMS proves the axial envelope. The upper envelope and exact shell size give the reverse implications. The positive plateau may be translated, and no source is assumed positive at every site.

DCP Theorem 1.3 (1.13) is applied at the prescribed beta_c, where its own Definition 1.1 states L(beta_c)=infinity. In d=3 both denominator terms are O(n^(3/2)) under the upper envelope. The explicit constant check gives 216+9=225 times the upper-envelope constant. MMS then transports the resulting axial lower bound to all directions. No Gaussian scaling, reflection-invariant continuum limit, exact axial amplitude or critical exponent is assumed to make this step.

One selected sequence of bounded endpoint variances is insufficient for this argument: it would not supply the global upper envelope in the denominator. The note makes no liminf or eventual-divergence conclusion. Its non-Gaussian necessary condition is unboundedness / infinite limsup of the normalized susceptibility and axial two-point function.

## 3. Schwartz estimates and the repaired entire transform

The polynomial auxiliary envelope h_m=(1+|x|_infinity)^(-m), m>3, is summable on the lattice at each N although it is not itself Schwartz. The convolution estimate separates source tails, points close to the evaluation site, and the rest. It proves F_N(u)<=C N^(3/2)(1+|u|/N)^(-3/2), so sum F_N^4=O(N^9). Absolute source summability permits finite-source truncation at every fixed N; moment estimates pass by domination and positive four-point sums by monotone convergence.

The separated fourth-point theorem is used only when all four labels are separated. A tuple with a close pair is controlled by the other pairing and costs O(N^6 l^3); l=floor(sqrt N) gives normalized O(N^(-3/2)), including repetitions. No short-distance asymptotic or contact exclusion is assumed. The repair, not literal ADC (6.44), converts the positive-envelope fourth defect into every fixed signed Schwartz mixed-moment error.

The entire-transform coefficient is d/24. It follows coefficientwise from exp(rz^2)-(1+rz^2) <= (r^2 z^4/2) exp(rz^2), telescoping positive products and sum r^2=d/12. The positive fourth Taylor coefficient shows this constant is sharp in that scalar source inequality. All complex z are allowed at each fixed scale by absolute convergence, and the final upper bound is uniform only on bounded z and bounded seminorm test sets. Its Gaussian comparison uses the same scale's covariance C_N, not an assumed limit.

## 4. Field-space quantifiers

The covariance bound by a continuous Schwartz seminorm makes characteristic functionals equicontinuous. BDW Lemma 5.2 applies to tightness in the strong dual; its Levy theorem applies when the covariance actually converges. These are general probability-space inputs, not an Ising uniqueness theorem. Uniform higher moments give uniform integrability along a field-law subsequence, making the limiting covariance and all mixed Schwartz moments identifiable.

For a general normalization b_j, write b_j sum sigma f = (b_j N_j^(9/4))X_(N_j). Tightness of one positive smear, Paley--Zygmund and the lower endpoint variance bound force that scalar factor to be bounded. The repaired Wick errors therefore still vanish under every convergent such normalization. A zero limit is allowed in this corollary. For the endpoint-normalized family itself, the fixed positive plateau variance stays bounded below, so its Gaussian subsequential limits are nonzero.

These conclusions do not fix the covariance. The continuum log-periodic positive massive-free-field mixture explicitly illustrates the distinction. Its spectral density and reflection quadratic form are positive, its spatial kernel has a two-sided endpoint envelope, and its log-periodic amplitude yields different integer-scale subsequences. It is not a lattice Ising law. The Gamma identity is used only to show its oscillation is nonzero.

## 5. Executed checks and remaining uncertainty

The original endpoint check was replayed from the pinned supplied source and matched its original JSON byte-for-byte. The new checker ran successfully after the mathematical repair. It retains 350 independently enumerated spin configurations across eight models, 2,740 ordinary labelled Wick comparisons, 1,856 signed mixed-source coefficient checks, 52 formal Lee--Yang product inequalities, 79 exact resummation coefficients, 2,000 shell/floor checks and 768 positive spectral Gram forms. The two counterexamples to the literal all-order import remain exact assertions in that successful run. A second execution and compilation are recorded in the publication manifest.

These calculations neither establish the all-scale hypothesis for the actual critical model nor independently certify the multiscale endpoint proof. The latter's constrained switch, weighted bad-event removal, inner/outer measurability, product rectangle argument and deterministic-union source monotonicity were read again; its exact finite regressions were repeated. The reviewed dependency is the separated four-point conclusion, with the newly repaired all-order inference kept separate. Further independent analytic review would add a different kind of evidence.

The source frontier and live second-unit updates do not provide a positive original critical fourth defect. The current mixed-current contact result still requires a lower bound for a random deleted-domain potential. The present batch supplies a stronger endpoint Gaussian alternative and fixes an inherited all-order dependency, not the solution of the non-Gaussian CFT problem.

## 6. Repository boundary

The GitHub tool set was rediscovered and live main read successfully. No cache-clear/reconnect action or Git write action was exposed; the plugin remains installed. A direct ordinary Git attempt failed at local DNS. No cache clearing, connection reset, remote commit or push is claimed. The final live commit, local export commits, modified bytes and patch checks are recorded in the manifest. Only pro-unit paths are included. A full checkout and repository consistency run remain unavailable, and the central registry/status/catalogue were not represented as regenerated.

Before export, main advanced to `f07f62a288540b765f99ea7da088bd83cee9e577`. The compact comparison from the inspected baseline contains only changes in the read-only second unit. Its new axial logarithmic-growth theorem was read at statement and native-input level: N^2 g(N)/log N tends to infinity, which is compatible with both endpoint r^(-3/2) and the strict target interval. It does not establish the all-scale upper envelope assumed here. The complete new parallel proofs were not recertified by this limited inspection. No pro dependency changed.
