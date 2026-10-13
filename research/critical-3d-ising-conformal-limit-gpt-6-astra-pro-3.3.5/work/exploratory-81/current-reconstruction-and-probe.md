# Working checkpoint: finite current reconstruction and actual fixed-mark probes

**Unit:** Ising 3.3.5. **Author:** /root. **Date:** 2026-10-13 UTC.
This is a research working record, not a frozen or independently accepted theorem.
The reconstruction below is hand derived from the already accepted polarized
current identity. The two numerical experiments use floating-point spin sums;
their negative searches are not proofs of a universal inequality.
Neither is an input to EB80. The critical 3D original problem remains OPEN.

## 1. An explicit triangular reconstruction

Let V be a finite simple zero-field ferromagnetic graph with finite couplings J,
and X=sum_x w_x sigma_x, w>=0. In this note ONLY, use the unnormalized spin sum

\[
 Z_U(J,h)=\sum_{\sigma\in\{-1,1\}^U}
  \exp\{\sum_{xy\subset U}J_{xy}\sigma_x\sigma_y+\sum_{x\in U}h_x\sigma_x\},
 \qquad Z_\varnothing=1.
\]

Write G_U(J) for the zero-field covariance, zero-extended outside U, and
F_k=(G_V(J)w)_k. Let Q_k(C) be the original full-source source-plus-vacuum
complete occupied vertex-component law, including coincident source endpoints.
No parity-only replacement is made. Assume F_k>0 for normalized Q_k.
The accepted BSR/FC polarized identity is

\[
 \operatorname{Cov}_h(X,\sigma_k)
   =F_k\sum_{C\ni k}Q_k(C)
       \left(\frac{Z_{V\setminus C}(J,h)/Z_{V\setminus C}(J,0)}
                    {Z_V(J,h)/Z_V(J,0)}\right)^2.
 \tag{R1}
\]

Define the nonnegative raw coefficients

\[
 b_k(C)=F_k Q_k(C)\frac{Z_V(J,0)^2}{Z_{V\setminus C}(J,0)^2}.
 \tag{R2}
\]

Then for every T containing k,

\[
 2 Z_T(2J,0)(G_T(2J)w)_k
   =\sum_{C:\,k\in C\subseteq T} b_k(C)Z_{T\setminus C}(2J,0).
 \tag{R3}
\]

Since Z_empty=1, this is a triangular recursion for b_k(T), in increasing
cardinality, and R2 recovers the complete original Q. Thus finite spin sums at
J and 2J suffice; no truncation of unbounded integer-current multiplicities is
needed. It does not identify individual edge currents. If F_k=0, retain raw
zero coefficients rather than dividing by F_k.

### Hand verification of the factors

Multiply R1 by Z_V(J,h)^2. Its left side is
N(h)=Z_V Z_{X sigma_k}-Z_X Z_{sigma_k}. Introduce two spin copies sigma,tau:

\[
 N(h)=\frac12\sum_{\sigma,\tau}e^{E_J(\sigma)+E_J(\tau)+h\cdot(\sigma+\tau)}
             (X(\sigma)-X(\tau))(\sigma_k-\tau_k).
\]

Put S=V\T and x_i=e^{h_i}. The coefficient of the Laurent monomial
prod_{i in S} x_i^2 with exponent zero on T forces both spins to be +1 on S
and opposite on T. Cross-boundary energies cancel; internal T energies double.
The source factor becomes 2 sum_{x in T} w_x sigma_x sigma_k. The coefficient
therefore equals
2 exp(2 sum_{e subset S} J_e) Z_T(2J,0)(G_T(2J)w)_k.

On the right of R1, the same monomial occurs in Z_{V\C}(J,h)^2 precisely
when C subset T. Its coefficient is
exp(2 sum_{e subset S}J_e) Z_{T\C}(2J,0). Cancel the common strictly positive
factor to obtain R3. This includes T=V, T={k}, zero couplings and repeated
physical source endpoints. As a simple factor check, b_k({k})=4w_k;
on one edge with source concentrated at k it gives
Q_k({k})=sech(J)^2, the exact probability that both vacuum currents have
empty support on that edge.

This is an explicit computational use of the accepted covariance identity
and the Laurent coefficient method used in ZS79, not a claim of priority for
general doubled-coupling current correspondences. The accepted older TMC
record already discusses that broader counting background.

## 2. What was actually tested

The proposed local necessary condition for an actual fixed mark is

\[
 M_{kij}=E_{Q_k}[B_C(i,j)B_C]\succeq0,
 \qquad B_C=G_V(J)-G_{V\setminus C}(J).
 \tag{R4}
\]

This follows from a zero-field maximum of the actual marked likelihood
sum, but is not known here for arbitrary finite graphs. Each matrix B_C may
be indefinite. Entrywise positivity alone does not prove R4.

All numerical sources were strictly positive. Set q_i=w_i/(G_Vw)_i;
then qF=w exactly and the model is within the original finite adapted class.
Writing D=diag(sqrt(q)), the observed fixed-mark matrix is
sqrt(q_i q_j) D M_{kij} D. Its PSD sign is therefore equivalent to R4.
For a field comparison the same fixed q and root factor cancel in

\[
 \frac{E_{Q_k}[B_C(i,j)R_C(h)^2]}{E_{Q_k}B_C(i,j)}.
 \tag{R5}
\]

Every tested real h can be written h=sqrt(q) z because q is strictly positive.
No posterior-dependent rates or alternate root weights are used. These finite
sources are not claimed to equal the original critical-lattice Gaussian source.

### Local test

`explore.py`, seed 33580, tested 240 connected six-vertex cycle-plus-chord
models, with the exact sampling recipe in the saved script. All six roots
and all 21 unordered matrix entries were included; symmetry accounts for
the reversed ordered entries. This amounts to 30,240 symmetric matrices.
One third of the sources were one at a selected root and 0.002 elsewhere;
the remainder had positive log-uniform sampled weights.

No negative local eigenvalue was found. The smallest ratio of the computed
minimum eigenvalue to the computed trace was 1.7061818803248579e-6.
The largest Q normalization error was 1.5543122344752192e-15; the most
negative computed probability was -4.246818871636075e-17. An independently
evaluated spin covariance at one sampled real field per model agreed with
R1 to at most 1.2545520178264269e-14 in absolute error.

### Field test

`global_field_probe.py`, seed 33581, tested 120 connected seven-vertex
cycle-plus-chord models at 25 fields each: Gaussian mixed-sign fields at
five scales and opposing-field pairs with small remaining fields. All roots
and marks were computed; ratios with initial mark at most 1e-10 were excluded
from the reported maximum. Source sampling is recorded exactly in the script.

No violation of R5<=1 was found in these 3,000 sampled model-field pairs.
The largest reported ratio was 0.9999905981216312. The largest Q mass error
was 1.9984014443252818e-15; the smallest computed Q was -7.277563741058165e-17.
The complete data for the extremal sampled case are in the separate result
JSON, including J, w, h and the ordered root/mark indices.

## 3. Evidential limits and next use

All current coefficients are obtained by finite spin enumeration, but the
stored implementation and experiments use NumPy float64. They are not exact
arithmetic certificates, and neither the sampling nor its error indicators
cover untested couplings, sources, fields, graph sizes or small excluded marks.
The tiny negative reconstructed probabilities are reported rather than clipped.
No certified counterexample or general PSD/global-maximum theorem follows.

The practical result is a reproducible diagnostic for the actual mark, retaining
the original complete current law, with a separate hand derivation of its
reconstruction. A future apparent violation should be recomputed in certified
or exact arithmetic and then independently checked. A general positive result
would need a proof, plausibly a current-switching square representation.
This checkpoint does not pay the original positive-time HS fee, the nonlinear
budget, any continuum passage, or the critical 3D conformal scaling-limit goal.
