# Complete independent review of the spin-lifted prefix budget

Unit **Ising 3.3.8**, batch 19. Date: 2026-10-12 UTC.
Reviewer: **/root/audit_response**.
Mathematical author of the reviewed manuscript: **/root/audit_scale**.

**Decision: PASS for the complete frozen manuscript, SL1--SL29, with
its stated original-law, nonnegative-source, fixed-source and fair-scan
hypotheses. Mandatory mathematical corrections: zero.**

The accepted result bounds the original probability of an early
high-variance prefix and the entire expected future outside response
after that early crossing. It is an absolute bound in the original
history, seed and FK law. It does not provide a linear bound for the
first \(m\) response terms, a positive outside-response amplitude, a
fixed pure-power normalizer, or the original conformal scaling limit.

## 1. Frozen identity, complete reading and independence

The reviewed object is
[spin-lifted-prefix-budget-batch-19.md](../work/spin-lifted-prefix-budget-batch-19.md):

- 707 LF / 31,296 bytes;
- SHA256 643f1323f8c5e0401879d0a300feea87eab5b1696d88c7b679536c5a1b199e7a;
- all sections 0--9, the opening theorem and SL1--SL29 read
  continuously in full, including the complete source and authorship
  section; the filtration, stopping, outside-law and Gaussian passages
  were then reread during independent recomputation.

The reviewer did not help form SL's Edwards--Sokal realization,
projection argument or stopped future-response deduction. The author's
request for this complete review followed the final freeze, while
root's stream was unavailable. Root had selected the direction but is
not a mathematical coauthor of SL according to its formation record.
The present verdict is the reviewer's own full nonauthor verdict.
It is not a vote by the author or by root.

The reviewer's earlier complete PT16, RT17 and PB18 reviews identify
usable frozen ancestors. They do not automatically certify SL.
This review independently checks the new connection between the
spin record and the original FK record and every subsequent use of it.
No new SL proof step was supplied to the author before freeze.

The frozen main file was not modified. All writing for this review
is in this unit's message directory. No other unit was modified,
no AGENTS2 workflow was used, and no commit or forum action was taken.

## 2. Accepted statement and exact cost

Keep the original zero-field source
\(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), with
\[
 V=\mu X^2>0,\qquad F(z)=\mu(\sigma_zX),\qquad
 F_{\max}=\sup_zF(z),\qquad n_{\mathrm{eff}}=V/F_{\max}^2 .
\]
These are properties of the original spin law, not of a conditional
quotient graph. Since \(F(z)^2\le V\) by covariance Cauchy--Schwarz,
\(n_{\mathrm{eff}}\ge1\). A nonzero nonnegative source makes
\(F_{\max}>0\); no zero denominator is hidden in SL1.

For every fixed finite \(K\), independent selection seed and integer
\(m\ge0\), let \(\mathscr F_j\) be the actual outside FK record after
\(j\) bits. Let \(T_j\) contain the original endpoints of all those
queries, including closed queries, with repetitions removed. Put
\[
 D_j=s^{-1}\sum_{z\in T_j}F(z)^2,\qquad
 \tau_R=\inf\{j:B_j>RV\},\quad
 B_j=E_\varphi[S\mid\mathscr F_j],\quad R>1.
\]
For the original critical unit-NN law,
\(s=\operatorname{sech}^2(6\beta_c)>0\).
The reviewed proof establishes
\[
 \begin{split}
 P_\varphi(\tau_R\le m)
 &\le\frac{E_\varphi D_{\tau_R\wedge m}}{(R-1)V}
 \le\frac{2m}{s(R-1)n_{\mathrm{eff}}},\\
 E_\psi\!\left[1_{\{\tau_R\le m\}}
                    \sum_{j\ge\tau_R}q_j\right]
 &\le\frac{R}{R-1}E_\varphi D_{\tau_R\wedge m}
 \le\frac{2Rm}{s(R-1)n_{\mathrm{eff}}}V .
 \end{split}
\]
The second expression is defined to be zero off the indicated event.
Its sum includes the current stage \(\tau_R\).
Probability is also at most one, and the second quantity is also
bounded by the full fixed-\(K\) outside budget \(R_K\le V\).
These additional bounds are preserved in SL19 and SL23.

The cost may be smaller than its count bound because an endpoint is
reused or its original response \(F(z)\) is small. It is not the square
of a sum over open endpoints, which is PB18's different cost. No
probability factor attached to an actual queried prefix has been
discarded.

## 3. Actual pinning and the binary observation identity

SL4 uses the original finite graph's incident coupling sum. Parallel
copies contribute to that sum; loops contribute only a constant to
the spin energy and are correctly excluded. For unit NN couplings at
criticality, the sum is \(6\beta_c\). The couplings already include
inverse temperature, consistently with \(p_e=1-e^{-2J_e}\).

For any actual finite pin record, the conditional covariance bound in
CR2 applies with its observed signs. Pin-to-unpinned interactions
remain in the conditional model as signed fields. Passing to the
remaining graph and then comparing its zero-field correlations to
the original ones preserves the correct reference \(G(x,y)\).
Pinned coordinates have zero conditional covariance. FKG gives the
nonnegative lower sign.

Because \(w_x\ge0\), summing this entrywise bound gives
\(\operatorname{Var}(X\mid\text{pins})\le V\) and
\(0\le\operatorname{Cov}(X,\sigma_z\mid\text{pins})\le F(z)\).
This calculation does not assert a matrix order for signed vectors.
For an unpinned site, the conditional mean given its full complement
has absolute value at most \(\tanh b\). Taking conditional expectation
with respect to the smaller pin record preserves that bound.
Consequently its conditional variance is at least \(s\).
This uses the original graph's degree bound and never the degree of
a contracted FK quotient.

For a fresh binary observation \(Y=\sigma_z\) with conditional mean
\(a\), the centered functions of \(Y\) form a one-dimensional space.
Thus the conditional-mean increment for \(X\) is
\[
 \frac{\operatorname{Cov}(X,Y\mid\mathscr H)}
            {1-a^2}(Y-a).
\]
Its conditional square is the covariance square divided by \(1-a^2\),
and hence at most \(F(z)^2/s\). The factors in SL6 are correct.
There is no extra factor two or four from changing between spins and
Bernoulli indicators. Reobserving a recorded site gives zero increment
and requires no division by its now-zero variance.

## 4. The joint law has the original FK marginal

The finite-graph verification in SL7 is exact. For a closed edge with
equal endpoint spins, its spin weight \(e^{J_e}\) times closed
probability \(e^{-2J_e}\) equals \(e^{-J_e}\). For unequal spins, the
closed probability is one and the spin weight is again \(e^{-J_e}\).
For an open edge, the weight is \(p_e e^{J_e}\) times the equality
indicator. Factoring a constant \(\prod_e e^{J_e}\) leaves the usual
FK product of \(p_e\) and \(1-p_e\), while summing the allowed cluster
signs gives \(2^{k(\omega)}\).

Conditionally on the edge configuration, the free cluster signs are
independent symmetric signs. Therefore
\[
 E[X^2\mid\omega]
 =\sum_C\left(\sum_{x\in C}w_x\right)^2=S(\omega).
\]
The equality \(E_\varphi S=V\) follows. A loop puts no restriction on
spin signs and has its independent Bernoulli edge bit, as stated.
Neither a source-square bias nor a magnetic tilt has entered this law.

The adaptive outside record is a function of the seed and the edge
configuration. Consequently \(E[X^2\mid\mathscr F_j]
=E_\varphi[S\mid\mathscr F_j]\). This equality is about the source
second moment on the original joint law. It does not identify \(X\)
with a new source colored according to the \(K\)-deleted model.

## 5. Why the enlarged record is an actual spin observation record

The entire independent family of uniforms is included in
\(\mathscr H_0\), but is absent from the original FK record
\(\mathscr F_0\). This distinction is indispensable.
The original scan's next edge is a function only of its initial data,
selection seed, previous labels and previous edge bits.

At a fixed uniform realization and seed, fix any feasible finite
enhanced record. Induct on its edge stages. Its already observed
endpoint spins determine each earlier edge bit through SL7.
Those edge bits determine the next selected label. Consequently
specifying the selected labels adds no condition on an unseen spin.
Conversely, every spin configuration with the recorded actual pin
values produces the same enhanced prefix. Its spin posterior is
therefore exactly the original spin law conditioned on those pins.

This argument also explains why revealing the uniforms at the start
is harmless for the enhanced observer: before any spin observations
they are independent of \(X\), and after fixing them they merely
specify the observer's parameter-independent algorithm.
They would not be harmless if silently added to the filtration in
an FK conditional-kernel formula. SL does not do so.

Caching uses original vertex labels. Both endpoints are exposed even
when their edge turns out closed. A repeated endpoint, a loop or a
halting stage produces only the stated number of fresh observations.
Thus \(\mathscr F_j\subset\mathscr H_j\) on the same probability space,
and both records are increasing filtrations.

## 6. Grouping the two observations and projecting the square

Let \(M_j=E[X\mid\mathscr H_j]\). Independence of the initial data
and uniforms, together with zero-field spin flip, gives \(M_0=0\).
For one selected edge, insert a substage after its first fresh
endpoint. The two endpoint labels are already determined before
either spin is read. Their martingale increments are orthogonal
conditionally on \(\mathscr H_j\).

Apply SL6 at the first substage, then at the second under its actual
updated pin record, and take the conditional expectation of the
second bound back to \(\mathscr H_j\). This yields
\[
 E[M_{j+1}^2-M_j^2\mid\mathscr H_j]
 =E[(M_{j+1}-M_j)^2\mid\mathscr H_j]
 \le s^{-1}\!\!\sum_{z\in
       \{e_{j+1}^-,e_{j+1}^+\}\setminus T_j}F(z)^2.
\]
The cross term with \(M_j\) vanishes by the martingale property.
The cross term between the two subincrements vanishes by conditioning
on the intermediate record. There is no assumption that the two
endpoint spins are independent.

The next edge and the old endpoint set are already
\(\mathscr F_j\)-measurable. Hence the right side is exactly the
predictable increment \(D_{j+1}-D_j\). Adding the edge bit afterward
provides no further information to \(\mathscr H\).

For \(C_j^{\mathrm s}=E[M_j^2\mid\mathscr F_j]\), the explicit nested
tower calculation gives
\[
 E[C_{j+1}^{\mathrm s}\mid\mathscr F_j]-C_j^{\mathrm s}
 =E[M_{j+1}^2-M_j^2\mid\mathscr F_j].
\]
Conditioning the preceding inequality again proves both signs in
SL13. In particular \(C^{\mathrm s}\) is nonnegative and a
submartingale, and \(C^{\mathrm s}-D\) is a supermartingale.
This is not an unsupported assertion about optional projection.

The conditional variance bound from Section 3 gives
\(E[X^2\mid\mathscr H_j]\le V+M_j^2\). Its projection to
\(\mathscr F_j\), using SL9, proves \(B_j\le V+C_j^{\mathrm s}\).
The superscripted process is distinct from PT's gap \(Q_j-A_j\).

For every bounded \(\mathscr F\)-stopping time \(\zeta\), summing the
supermartingale increments with predictable multipliers
\(1_{\{\zeta>j\}}\) gives \(E C_\zeta^{\mathrm s}\le E D_\zeta\).
At deterministic \(m\) this also proves SL16.
Since \(E_\varphi B_m=V\), the positive and negative deviations of
\(B_m-V\) have equal expectation; SL14 therefore proves both parts
of SL17. No expectation bound for a running maximum is inferred.

## 7. The exact stopped index and early-crossing probability

The first crossing \(\tau_R\) is an original-\(\mathscr F\) stopping
time because \(B_j\) is \(\mathscr F_j\)-measurable. On
\(A=\{\tau_R\le m\}\), SL14 gives
\(C_{\tau_R}^{\mathrm s}>(R-1)V\).
Use \(\zeta=\tau_R\wedge m\), which is bounded, rather than applying
an unverified optional-stopping limit to \(\tau_R\).
Since \(C_\zeta^{\mathrm s}\ge0\),
\[
 E[1_A C_{\tau_R}^{\mathrm s}]
 \le E C_{\tau_R\wedge m}^{\mathrm s}
 \le E D_{\tau_R\wedge m}.
\]
This proves SL19 with its displayed \(R-1\) denominator.
Monotonicity of the endpoint set gives \(D_{\tau_R\wedge m}\le D_m\),
and \(|T_m|\le2m\) supplies the count version.

The crossing index is consistent throughout. A crossing at \(j\)
is created by edge query \(j\), selected at stage \(j-1\).
Its endpoints are already included in \(D_j\). The stopped cost
does not discard that observation. By contrast the inclusive future
response starting at stage \(j\) begins with the next response \(q_j\),
which is the response removed by stopping at that prefix.
There is no shift of one in SL19 or SL22.

For \(m=0\), the crossing event is empty because \(B_0=V\).
For \(R=1\), these divided estimates are not asserted.
Strictness of the crossing definition permits the weak upper bounds
written in the statement without any boundary-atom assumption.

## 8. The future identity is used in the original filtration only

The lower law is the fresh \(K\)-deleted law \(\varphi^-\).
The upper law \(\psi\) is the outside marginal of the original FK
sample, and its prefix probabilities determine every average.
The conditional lower observable is the clipped mass square \(S^-\).
These are the PT laws, with no recoloring of the auxiliary original
spin sample into the lower law.

For a fixed actual prefix, write \(r_j,s_j\) for the lower and upper
conditional open probabilities. The upper conditional mean increment
of the lower conditional expectation is
\[
 (s_j-r_j)(U_{j,1}-U_{j,0})=q_j\ge0 .
\]
The sign is a sign of conditional drift; the realized lower
martingale increment need not be nonnegative. For homogeneous
couplings, substituting
\(r_j=p(1+G_j^-)/2\),
\(s_j=p(1+G_j^+)/2\) and
\(d_j=r_j(U_{j,1}-U_{j,0})\) gives precisely SL20's
\((G_j^+-G_j^-)d_j/(1+G_j^-)\).

PT13 gives, in the original filtration,
\[
 E_\psi\!\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
 =Q_j^--A_j^-=\mathcal C_j^K,\qquad
 0\le\mathcal C_j^K\le B_j.
\]
The current term \(k=j\) is essential. Multiply this identity by
\(1_{\{\tau_R=j\}}\) and sum over \(0\le j\le m\).
All events are measurable in the conditioning field, and all future
responses are nonnegative. This proves the equality at the start
of SL22.

The functions \(B_j\), \(\mathcal C_j^K\) and the crossing event
depend only on the outside record; their upper expectations agree
under \(\psi\) and the full \(\varphi\) marginal. SL14 and the two
stopped bounds then give
\[
 E_\varphi[1_A B_{\tau_R}]
 \le V P_\varphi(A)+E[1_A C_{\tau_R}^{\mathrm s}]
 \le\left(\frac1{R-1}+1\right)E D_{\tau_R\wedge m}.
\]
Thus the coefficient is \(R/(R-1)\), including payment of the
constant \(V\) part. No expectation conditioned on the uniforms or
on \(\mathscr H_j\) is substituted in the PT identity.

The argument controls all future responses on early-crossing paths.
It does not compare \(A_j^-\) to \(V_K+C_j^{\mathrm s}\), and it
does not bound \(\sum_{j<m}q_j\) by a linear endpoint count.
The explicit exclusion of that extra conclusion is mathematically
necessary and accurately stated.

## 9. Original history and seed averaging

SL24 is the ordered source-pair law
\(w_xw_yG(x,y)\pi_{x\to y}(h)/V\).
Every zero query belongs to \(K_h\); a diagonal pair has the empty
history; pairs of zero weight need no conditional terminal law.
The subsequent spin/FK sample is fresh and independent of this
history. The selection seed has its independent law \(\rho\).

Replacing the last factor of
\(\nu(dh)\rho(d\theta)\varphi(d\omega)\) by the joint
spin/uniform realization and then forgetting that realization
returns the same measure. In particular this construction does not
give the \(S/V\)-biased FK completion used for a different purpose
in the original history decomposition.

Given \(h,\theta\), a compatible prefix probability is the product
of its actual upper \(s_i\) or \(1-s_i\) factors, with the selected
labels determined by the preceding bits. Multiplying that product
by \(q_j\) retains the correct predictable response weight.
The fixed-\(K,\theta\) statements have uniform final constants,
so averaging their unnormalized quantities gives SL26.
The cost itself is averaged under exactly the same original law.

There is no historywise or seedwise Palm normalization.
If a later relative statement divides by the total response
\(\mathcal R>0\), its bound still contains \(V/\mathcal R\).
If \(\mathcal R=0\), nonnegativity makes the excluded response
mean zero; a normalized response probability is not defined.
SL26 handles both branches without inventing an amplitude floor.

## 10. Infinite state, source limits and fairness

The finite pin comparison passes first with a fixed finite pin
event and finite source support. Original free boxes converge to
the specified critical free state, and finite energy makes every
fixed pin atom strictly positive. Conditional expectations therefore
converge as ratios. The actual signed pin fields are retained during
this passage. For a fixed summable source, bounded-spin tail
estimates then remove the finite support restriction.

On the countable product \(\mu_c\otimes\mathrm{Unif}^E\), every
finite edge event produced by SL7 depends on finitely many spins
and uniforms. Free-box convergence identifies those finite
dimensional marginals with the original free FK law. The previously
established critical finite-cluster and conditional-coloring passage
in MH/PT supplies SL8 in this state. It is retained as that source
input, with no new infinite-cluster assertion in SL.

If \(W=\sum_xw_x\), then \(|X|\le W\) and \(S\le W^2\).
For a source truncation with discarded mass \(\varepsilon\),
the spin-square and cluster-square errors are bounded by
\(2W\varepsilon\). Thus their conditional expectations pass at each
fixed record without requiring a scale-uniform bound on \(W_N\).
At a fixed horizon there are at most \(2m\) pins, even though the
independent seed contains countably many uniforms. Disintegrating
that seed and applying the finite-record argument gives the same
conditional pin law for almost every seed value. All stopped
variables in SL12--SL19 are integrable at this fixed source.

For the complete future, first fix \(K\) and the selection seed.
Fairness may be interpreted under the original upper outside law:
each outside edge is eventually read almost surely. The fixed-\(K\)
density equivalence in PT14 has a bounded density in both directions,
so this almost-sure property transfers to the lower law.
Hence the completed record generates all outside bits modulo null
sets in both laws.

The lower martingale \(A_j^-\) converges to \(S^-\) in lower
\(L^1\). The bounded density, used only at this fixed \(K\), transfers
that convergence to upper \(L^1\). The upper martingale \(Q_j^-\)
has the same limit in upper \(L^1\). Conditional finite telescopes
therefore converge to SL21. The future sums are nonnegative, so
their restriction to each \(\{\tau_R=j\}\) also passes monotonically.
This is the same justified fairness extension recorded in the
complete PB18 review; no uniform-in-\(K\) density constant is needed.

Finally \(K_h\) is finite almost surely under the original proper
history law. Prove the statement for each fixed \(h\) and almost
every selection seed, then average by Tonelli. No moment of
\(|K_H|\), mean completed scan length, or source/box/history joint
limit is used. The uniforms stay outside the FK conditioning
filtration throughout this limit.

## 11. All real Gaussian scales and the effective scale bound

SL27 uses the exact PB18 Gaussian
\(g_N(x)=e^{-|x|^2/N^2}\), \(w_N=g_N/A_N\), at every real \(N\ge4\).
It has variance one by definition of \(A_N\). This is the existing
scalar research normalization, with no identification with a fixed
power \(cN^\alpha\).

The adopted HC13 input is a density for the full actual critical
covariance, with no omitted atom, and its infrared upper bound.
With the PB Fourier convention,
\[
 \widehat g_N(k)=\pi^{3/2}N^3
       \sum_{\ell\in\mathbb Z^3}e^{-N^2|k+2\pi\ell|^2/4}\ge0 .
\]
Therefore \(g_N*G_c\) has a nonnegative spectral measure.
The absolute value of its Fourier integral is bounded by its value
at zero; real-space positivity supplies the lower sign.
This proves \(F_{\max,N}=\Gamma_N/A_N\), not merely an inequality.

Completing the square gives the displayed convolution identity.
The shifted coordinate box \(|x_i-z_i/2|\le N/2\) contains at least
\((N-1)^3\) lattice points, each contributing at least \(e^{-3/2}\).
Also \(e^{-|z|^2/(2N^2)}\ge g_N(z)\). Thus one may take
\(c_0=e^{-3/2}(3/4)^3\) for all real \(N\ge4\), and positivity of
\(G_c\) yields \(A_N^2\ge c_0N^3\Gamma_N\).

For the alias estimate, on the principal cube each coordinate
satisfies both
\(|k_i+2\pi\ell_i|\ge|k_i|\) and
\(|k_i+2\pi\ell_i|\ge\pi|\ell_i|\).
Their squared bounds give
\[
 |k+2\pi\ell|^2\ge
       \tfrac12(|k|^2+\pi^2|\ell|^2).
\]
Summing the nonnegative alias factors, uniformly for \(N\ge4\),
gives \(\widehat g_N(k)\le CN^3e^{-N^2|k|^2/8}\).
Together with \(\mathcal E(k)\ge4|k|^2/\pi^2\), the infrared bound
reduces \(\Gamma_N\) to a three-dimensional radial integral of
order \(N^3\cdot N^{-1}=N^2\). Hence
\[
 n_{\mathrm{eff},N}=A_N^2/\Gamma_N^2
       \ge cN^3/\Gamma_N\ge c'N .
\]
All alias, shifted-box and integral estimates are uniform over real
scales, not only integer scales. No pointwise spatial power law,
critical exponent or reverse comparability is inferred.

Apply the fixed-source result at each real \(N\), then let \(N\)
increase. For every fixed \(R>1\), an integer sequence
\(m_N=o(n_{\mathrm{eff},N})\) makes both bounds in SL29 vanish.
The sufficient condition \(m_N=o(N)\) follows from the proved lower
bound on \(n_{\mathrm{eff},N}\). It does not require differentiation
of the normalizer or of a rounded scale.

## 12. Sources, exact read scope and external verification

The frozen predecessors and read scopes used in this review are:

| Source | Identity and actual scope | Role |
|---|---|---|
| CR08 main | 688 LF / 29,349 bytes; SHA256 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b; Git blob eac5731fcb202449c40567d92f5c63c61cf6dfb1. Its CR1--CR15 passage was read in PB18 and reread as needed here, continuously covering LF 1--260 across those reads. | Actual arbitrary-sign pin comparison, finite energy and exact binary score increments. CR's other reconstruction and scale conclusions are not SL premises. |
| CR08 complete nonauthor review | Read all 289 LF / 16,298 bytes in this review. SHA256 f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f; Git blob 7848229f62b5ce264f88ea64b69c49f6167654e7. Fetched read-only through GitHub plugin at ca654c912fd184e6dacb18fa0ef2a2eeaf971501; local identity matches. | Confirms the exact signed-pin and actual-observer source boundary; no new complete CR vote is supplied. |
| PT16 main and complete review | Main 512 LF / 23,260 bytes, SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621. Review SHA256 07a21139a824291c7b8d38bf38dfbe4c8adeb40bbbb8228f2645cfad15587f0c. The present reviewer previously read and reviewed the complete main; PT8--PT15 and their surrounding proof were reread here. The published object at ca654c912fd184e6dacb18fa0ef2a2eeaf971501 was already plugin-verified. | Exact lower/upper conditional laws, inclusive future budget and fixed-\(K\) infinite-source passage. |
| PB18 main and complete review | Main 746 LF / 32,492 bytes, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406. Complete review 477 LF / 24,453 bytes, SHA256 a6ef50bf2d47cbd108d242024f3897509118a49fbc5a10943516fd294bf53766. The present reviewer independently reviewed the whole main immediately before SL; the Gaussian and infinite-state passages were reread here. | Frozen all-real Gaussian convention, distinct quadratic prefix theorem and fixed-\(K\) fairness clarification. PB's authors' checks are not extra independent votes. |
| HC13 main | SHA256 aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df. Complete reading in the earlier AX review and fresh LF 19--106 reading in PB18. | Full critical density and infrared bound retained through PB26. This review does not newly certify the whole native-momentum ancestry. |
| MH history manuscript and complete review | Main SHA256 9cfd7015ea8631f0ff6c7232e0bfb1664b5821ce2f7641fd27d6bc7f39a94df7, 914 LF; review SHA256 84365f582abea49537cf8af343f127c3e135272075bc95da6f322a6e8e8def4d, 709 LF. Both completely read for PT16 at pin 2a9b9ecdc6beac08f1381fe39676c4357a057a30. | Original prior, upper outside marginal, fixed-\(K\) density, critical coloring and source-tail source statements, as recorded in the PT interface review. |
| RT17 main and complete review | Main SHA256 dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552; review SHA256 4519dc81da6b2fd447f04436c8a93f0e066a306698c995b83c9b9e9b21974486. The present reviewer previously reviewed the complete final object. | Only the stated distinction between absolute first-cut error and the separately normalized stopped second-cut law is used. |

The external theorem was checked independently in
[Ding--Song--Sun, arXiv:2107.09243](https://arxiv.org/pdf/2107.09243).
The retrieved 13-page PDF identifies version 3, 28 March 2022.
This review read model (1.1), the boundary-field interpretation,
Theorem 1.1, Corollary 1.3, Remark 1.4 and both Section 3 deductions
of that corollary. Corollary 1.3 permits arbitrary signed fields;
Remark 1.4 explicitly rules out the stronger general monotonicity
along a signed-field ray. The two-parameter induction behind
Theorem 1.1 remains cited theorem input. No high-temperature mixing
corollary is applied at criticality.

This external verification used the PDF's extracted mathematical
text. No new screenshot or visual inspection is claimed by this
reviewer. Repository-source retrieval and this primary-paper read
are source checks, not mathematical programs or extra review votes.

## 13. What the pass does and does not settle

SL gives a genuine new uniform statement about the actual critical
FK experiment: an early large posterior second moment has a small
probability and carries a small expected future outside budget when
its queried original response-square cost is small. The all-real
Gaussian specialization pays the sufficient scale \(m_N=o(N)\).
It applies with the original history and independent-seed law.

The statement does not improve PB18's bound for the entire first
\(m\) response terms to a linear one. Contributions while \(B_j\le RV\)
are not part of the excluded event. The auxiliary upper-spin law
does not become the lower conditional coloring law.
There is no positive lower bound on the outside mean
\(\mathcal R_N\); fragmentation could still account for a separate
total-loss lower bound. A conditional assumption
\(\mathcal R_N\ge\delta>0\) would convert the absolute \(o(1)\) error
to a relative one, but SL does not prove that assumption.
RT's separately stopped response normalization does not remove
this missing denominator.

Fixed pure-power normalization, a unique full-sequence field law,
a positive non-Gaussian witness and the required conformal covariance
remain open. This review grants no larger conclusion than SL1--SL29.

**New mathematical programs executed: zero. Numerical checks: zero.
Old mathematical checker reruns: zero.**
Only analytic recomputation, read-only source retrieval, text reads,
and file identity/count commands were used. No Python program, source
mutation, commit, forum action or new review delegate was used for SL.

**Final complete verdict: PASS, bound to the exact main-file SHA256
in Section 1; no mandatory mathematical revision requested.**
