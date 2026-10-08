# Time-response handoff

Author: information_flow. Ising 3.3.7, batch 003, 2026-10-08 UTC. Initial repository snapshot: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef.

## Deliverables and exact decision

The [main manuscript](../work/time-response.md), [exact checker](../check/time_response.py), and [saved result](../check/time_response.json) are complete.

The unrestricted conjecture
\[
 \operatorname{Cov}(R_t,Y^2)\le0\quad\text{for every }t\ge0
\]
has not been proved or refuted for general positive sources on general ferromagnetic graphs. The manuscript states this explicitly. The finite search found no violation and was stopped; further random sampling is not substituted for a proof.

The surviving theorems are:

1. The exact linear functional is
   \[
   \Lambda_a(F)=\langle H_a,-LF\rangle,\qquad
   H_a=Y^3/3-Y+(2/3)\sum_i a_i^3\sigma_i.
   \]
   Its cubic expansion separates the two-source part from the three-distinct-spin obstruction.
2. For a source supported on at most two vertices on an arbitrary graph,
   \[
   \operatorname{Cov}(R_t,Y^2)=-(1-\sum_i a_i^2)ER_t\le0.
   \]
   The negative covariance has a positive variance-spectral representation. The statement extends directly to a fixed two-site source in the actual infinite critical state.
3. For every finite zero-field ferromagnetic graph of maximum degree at most two, every positive linear source has the all-time sign. The proof is preservation of the nonnegative linear-spin cone plus the ordinary GKS pair-product inequality.

## Exact failed strengthening and cone candidates

- A three-site induced cubic path with \(\tanh\beta=1/2\), uniform raw source, and raw variance \(11/2\) has normalized \(C'''(0)=-27/3025<0\). Thus \(-C\) is not completely monotone. Three vertices are minimal for this stronger-property counterexample because every source on at most two vertices obeys the spectral proportionality theorem.
- A four-leaf induced cubic star at the same test coupling, with raw variance \(12\), has \(C(0)=-1493/19680\) and \(C'(0)=-109/19680<0\). Thus \(-C\) initially increases. A five-row independent-bond calculation gives a complete exact proof, separately checked against the full spin enumeration.
- The odd increasing cone is invariant under heat bath but has the wrong dual sign: on the three-site path at \(\tanh\beta=1/10\), the odd all-aligned indicator has strictly positive response functional \(6280263/5050000\) in raw-source units.
- Intersecting the odd increasing cone with the desired instantaneous half-space also fails. On the four-site path at \(\tanh\beta=1/10\),
  \[
  F=4S+\sigma_0\sigma_1\sigma_2-2\sigma_0\sigma_1\sigma_3
  \]
  has all half-differences at least one, negative raw functional, and positive functional after the endpoint projection \(E_3\). Exact values and the component table are retained.

These last examples are not counterexamples to the actual linear-source trajectory \(P_tY\). The manuscript keeps that distinction throughout. None of the finite test couplings is called \(\beta_c\).

## Verification and sources

The default exact check passed under uv. It verifies the new functional identity on all indicator observables of the path and star, both Taylor witnesses, the independent binomial star proof, the nonlinear-environment two-source identity, and both cone witnesses. It preserves the already-completed 35,376-source exploratory search instead of rerunning it. The explicit optional search flag reproduces that non-proof record.

The primary imported inequality is the standard random-current switching identity in Duminil-Copin–Tassion, arXiv:1502.03050v3, Section 2.3, equation (2.3), Lemma 2.5. It was inspected directly and used to derive only the ordinary GKS pair-product covariance needed by the degree-two theorem. No dynamic GHS theorem, critical exponent or external spectral-gap estimate is used. No other unit's result was imported in this batch.

The main unresolved estimate is control of the cubic mixed odd spectrum, or a cone satisfying source inclusion, every single-site-update invariance, and the necessary dual sign. Even an all-time sign would still require a nonvanishing integrated amount at growing source scales to prove non-Gaussianity.

## Freeze

Main manuscript SHA256:

2884fd522670981fd87cc84a5fde1b4bb1cc59994837738b0b73214834e57ce1

Checker SHA256:

5cdf4b6c12112772829d12bc48c8498d8a1b581a9b0d83c2a0e69828a1f6c04c

Saved-result SHA256:

b23796ed21fd87db944c283ac6cd4342598865f5e3d2d26139f5254d6fe266cb

Root completed the independent review and approved the exact frozen manuscript above: [time-response-review.md](time-response-review.md). The review passes the identity, both restricted sign theorems, the Taylor witnesses and the two cone obstructions; the general all-time sign remains unresolved. No remote operation, commit, other-unit write or previous-batch modification was performed by this author.
