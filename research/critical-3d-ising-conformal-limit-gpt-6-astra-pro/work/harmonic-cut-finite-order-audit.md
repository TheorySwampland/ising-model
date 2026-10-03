# What a finite harmonic-cut truncation does, and does not, control

Research date: 2026-10-04. Baseline: `8f945715910d29656dbd33a5b10218582fdba9b7`. The preceding harmonic-cut identity remains valid. This note checks uniformity before attempting to infer a critical estimate from finite examples. It distinguishes unnormalized captured mass from the REARRANGED lower bound; confusing them gives an incorrect obstruction.

## 1. Parallel interfaces lose captured mass, but not the normalized lower bound

Contract a frozen base to two terminal cores joined by m optional parallel edges, all with fixed probability p in (0,1). The harmonic voltage is zero on one core and one on the other for every connected support, regardless of the positive auxiliary resistances. If K edges are open, its full level interval has cut order K. Hence

\[
 \theta_m=1-(1-p)^m,\qquad
 E[1_{dis}W_k]=\binom{m}{k}p^k(1-p)^{m-k}.
 \tag{1}
\]

For every fixed J, the sum of (1) for 1<=k<=J tends to zero while theta_m tends to one. Thus finite cut order does not capture a uniform fraction of the connected probability mass. This already occurs as an admissible parity-conditioned experiment in a bounded-degree cubic-lattice subgraph: take two adjacent even-sided square grid layers, force one Hamiltonian cycle covering each layer in one parity subgraph, take the other parity subgraph empty, and use repeated marked pairs in the two layers. The m=n^2 vertical bonds are the parallel optional edges after contraction. Extra intralayer bonds become loops and do not matter. At any fixed positive finite Ising coupling this base has positive probability, but its probability is NOT bounded below as n grows; no claim about a full critical source average follows.

Crucially, this is NOT a failure of the rearranged probability lower bound. With s=p/(1-p),

\[
 c_J=E[W_{\le J}\mid dis]=\sum_{k=1}^J\binom{m}{k}s^k,
 \qquad \frac{c_1}{1+c_1}=\frac{ms}{1+ms}\longrightarrow1.
 \tag{2}
\]

The denominator 1-theta_m is exponentially small. A vanishing UNNORMALIZED truncated mass cannot be cited as evidence that (2) is small. The previous all-order identity and its lower comparators are not retracted.

## 2. A metric-sensitive example where the actual truncated bound does vanish

Add a single optional gate between a new terminal A and the first parallel-bank core; keep the other terminal at the second core. Let the gate open with fixed probability q in (0,1), each bank edge with p, bank resistances be one, and gate resistance be r_m=m^(-2). The metric is deterministic before any support is sampled, so it is permitted by the existing theorem.

Let K have the Binomial(m,p) distribution. Connection probability is

\[
 \theta_m=q\,P(K\ge1)\longrightarrow q\in(0,1).
\]

On connection with K=k, the gate is a bridge with voltage interval

\[
 \frac{r_m}{r_m+1/k}=\frac{k}{m^2+k},
\]

and the parallel bank has a single k-edge interval of length m^2/(m^2+k). Therefore the unnormalized captured mass through fixed order J>=1 is

\[
 U_{J,m}=q\,E\left[1_{K\ge1}\frac{K}{m^2+K}
      +1_{1\le K\le J}\frac{m^2}{m^2+K}\right].
 \tag{3}
\]

It obeys

\[
 0\le U_{J,m}\le q/m+q\,P(1\le K\le J)\longrightarrow0.
\]

Here 1-theta_m is bounded below by 1-q, so c_J=U_(J,m)/(1-theta_m) and c_J/(1+c_J) BOTH tend to zero. The full all-order identity still equals theta_m. The same two-layer construction with a leaf gate embeds this conditional experiment in the cubic lattice with bounded degree and a fixed physical coupling. Only the AUXILIARY gate resistance changes with m.

This example establishes sensitivity to the chosen auxiliary metric, not failure for every metric. In fact with gate resistance ONE its bridge interval is k/(1+k), so the first-order captured mass tends to q and the first-order rearranged bound becomes sharp in the limit. It would be incorrect to turn (3) into an impossibility theorem for optimized harmonic contact, or a counterexample to the critical Ising conjecture.

## 3. Consequence for the present research choice

A useful harmonic route still needs a source-averaged lower bound on an explicitly chosen contact functional with an explicitly chosen base-measurable metric. Small-graph positive cut orders alone supply no uniformity. The parallel example also warns against auditing only captured mass: the disconnected normalization is essential.

The accompanying `sparse-bond-response.md` develops a parallel, attributed dilution route. Its quadratic remainder is bounded at every finite probability, rather than controlled by a cut-order truncation. That route has its own unresolved premise: the original local energy response must not vanish in the critical source/bubble normalization. Neither route has established the conformal-limit target.

The checker verifies (1)--(3) by exact binomial sums, including a rational m-dependent resistance. The all-m limits above follow from the written estimates, not numerical extrapolation. These examples are conditional network/parity experiments, not full source-averaged Ising counterexamples.
