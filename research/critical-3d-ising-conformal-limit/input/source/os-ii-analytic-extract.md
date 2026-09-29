# OS II analytic source extraction

**Artifact type:** compact record of indexed primary-page text, with short exact spans and explanatory paraphrase; not a downloaded PDF or a complete transcription.

* Source: K. Osterwalder and R. Schrader, *Axioms for Euclidean Green's Functions II*, Communications in Mathematical Physics 42 (1975), 281–305, DOI 10.1007/BF01608978.
* Primary endpoint: [Project Euclid PDF](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms-for-Euclidean-Greens-functions-II-with-an-Appendix-by/cmp/1103899050.pdf).
* Retrieval date: 2026-09-29.
* Retrieval method: web.run search-index text attributed to that PDF endpoint, using response_length set to long.
* Delivery limitation: direct PDF requests returned firewall HTML. No PDF hash or visual verification is available. Indexed equations can lose symbols.

## Page evidence

| Printed page | Exact short span | Content verified from surrounding indexed text |
| --- | --- | --- |
| 288 | “Real Analyticity” | Theorem 4.1, assertion \(A_0\), supplies holomorphic functions near the positive-time difference domain. Its equation (4.4) identifies the distributions, but parts of that equation were dropped by indexing. |
| 289 | “E0, E1 (invariance) and E2 (positivity)” | Section V specifies the analytic argument's assumptions. The paragraph before Theorem 4.3 reserves the stronger linear-growth assumption for \(TE_r\). Axiom labels here normalize OCR's misreading of \(E\). |
| 291 | “analytic continuation” | Equation (5.4) continues one time variable using the positive self-adjoint semigroup; the proof then uses Euclidean covariance. |
| 292 | “defines the distribution” | The paragraph after (5.8), before Lemma 5.1, explicitly identifies the analytic function's real restriction with the original difference-variable distribution. The preceding paragraph applies Malgrange–Zerner. |

These four page observations support the analytic-input step of [the regularity reduction](../../work/os-regularity-reduction.md). The adaptation to dimension three, chart cover, and gluing are derived there.

## Retrieval query

The following four queries in one search batch returned p. 288 reproducibly:

    site:projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms "Theorem 4.1"
    site:projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms "Theorem 4.2"
    site:projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms "real analytic"
    site:projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms "288"

Successful queries in further batches included:

    "Axioms for Euclidean Green's Functions II" "analytic continuation"
    site:projecteuclid.org/journals/communications-in-mathematical-physics/volume-42/issue-3/Axioms "291"
    site:projecteuclid.org "Schrader" "292" "tube"

The results were inspected independently by the formulation-audit agent and its primary-source reviewer. Search retrieval remains an external dependency; this record preserves the checked proposition and limitations without presenting a new source edition.
