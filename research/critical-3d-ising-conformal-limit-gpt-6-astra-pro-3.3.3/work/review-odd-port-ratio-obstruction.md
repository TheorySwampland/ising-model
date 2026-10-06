# Independent review of the odd-port ratio obstruction

Reviewed 2026-10-06. This review checks the final proof, the exact enumeration code, its retained output, and the cited switching and qualitative continuity inputs. The result passes within its stated scope. No correction to the reviewed files is required.

## 1. Files and reproducibility

The reviewed files are:

| File | SHA256 |
|---|---|
| [odd-port-ratio-obstruction.md](odd-port-ratio-obstruction.md) | `810128f17a591ed7295174881a737b9dcf8aa6305e7412f729d5748c86502c6f` |
| [check_odd_port_ratio_counterexamples.py](../code/check_odd_port_ratio_counterexamples.py) | `40acd31ddde41901ad1a905909ece1e167b07f64fa7137fe438a4adcd6fe5f56` |
| [odd-port-ratio-counterexamples.json](../output/odd-port-ratio-counterexamples.json) | `e1bb2539a75ba2d3273685c67c80ab59b08b7ffd31ec1c2948d0028ee99f547a` |

The checker was independently rerun once, with output directed to a scratch replay file rather than overwriting the retained report:

```sh
uv run --offline python code/check_odd_port_ratio_counterexamples.py \
  --output /workspace/scratch/ec6c005c637a/odd-port-ratio-review-replay.json
```

The replay completed successfully. A byte comparison with the retained JSON passed, and both files have the output hash above. All inequalities and identities used for acceptance are evaluated with exact rational arithmetic. Floating-point values are used only to display the size of the second violation.

This is a finite algebra check. It is not a computation of a homogeneous critical-lattice limit.

## 2. The counterexamples have the claimed hypotheses and force

In both fixtures the external field is zero, the graph is finite and connected, and every coupling satisfies \(J_e>0\). The rational input is \(q_e=e^{J_e}>1\), so each spin configuration has the exact positive weight
\[
\prod_e q_e^{\sigma_{e^-}\sigma_{e^+}}.
\]
The moved vertices are distinct from the odd port set and are joined by a positive-coupling edge.

For the five-vertex fixture, direct enumeration of all \(32\) configurations gives
\[
\frac{f_u}{f_v}=\frac{4811}{4945},
\qquad
\left(\frac{G_{up}}{G_{vp}}\right)_{p\in P}
=\left(\frac{5773}{5315},\frac{25769}{26215},
\frac{1063}{1061}\right).
\]
The first ratio is strictly smaller than each of the three pair ratios. Therefore it violates the lower side of the convex-envelope candidate (O1). The independent binary high-temperature expansion checks all \(16\) even source correlations on this seven-edge graph. Its edge parameter
\[
\tanh J_e=\frac{q_e^2-1}{q_e^2+1}
\]
and its parity boundary calculation are correct.

The first fixture is not presented as a violation of (O3). That claim uses the separate six-vertex complete-graph fixture. Its \(64\) configurations give the exact strict inequality
\[
|f_u-f_v|>500\sum_{p\in P}|G_{up}-G_{vp}|h_p.
\]
Furthermore \(f_u<f_v\), while \(G_{up}>G_{vp}\) for every port. Thus the proposed absolute-difference inequality and a sign implication from these pair differences both fail on a ferromagnet satisfying the announced finite hypotheses.

The code represents sources as sets. That is sufficient for these fixtures: every source list passed to the correlation routine consists of distinct labels, and \(u,v\notin P\). No repeated-site spin identity is silently being tested by set conversion. All fixture labels are consecutive integers, as required by the spin-indexing implementation.

These graphs are nonuniform and are not nearest-neighbor cubic-lattice graphs. “Adjacent” means adjacent in the displayed finite graph. The examples refute general ferromagnetic implications with the asserted constants; they do not refute a model-specific critical estimate, a comparison with additional terms, or every possible comparison constant. The proof and JSON retain these limitations.

## 3. Switching interpretation and normalization

Set \(B=\{x\}\cup P\), with \(|P|=k\) odd. The proof in [multiple-remote-source-records.md](multiple-remote-source-records.md), equations (2)–(3), switches \(x,p\) between currents with sources \((\varnothing,B)\). It yields
\[
Q^{\varnothing,B}(x\leftrightarrow p)
=\frac{G_{xp}g_{B\setminus\{x,p\}}}{g_B}
=\frac{G_{xp}h_p}{f_x}=\omega_p(x).
\]
All denominators are positive on the finite connected positive-coupling graph. In particular \(0<\omega_p(x)\le1\). Equivalently, the upper bound follows from GKS applied to the two even spin products.

Every total-current connected component contains an even number of vertices of \(B\). The component of \(x\) therefore contains an odd positive number \(K_x\) of ports. Consequently
\[
\Omega_x=\sum_{p\in P}\omega_p(x)=E[K_x],
\qquad 1\le\Omega_x\le k.
\]
The weights \(\omega_p\) are connection probabilities, not a probability distribution on the ports. This is precisely the distinction needed by the failed convex-envelope inference.

The recursive pairing bound follows by covering the certain event that \(x\) is connected to at least one other source. It gives \(f_x\le\sum_pG_{xp}h_p\). Dividing by the opposite correlation gives the upper bound in (O7); exchanging \(u,v\) and taking reciprocals gives its lower bound with the displayed normalization.

For (O8), direct substitution gives
\[
\sum_p\frac{\omega_p(v)}{\Omega_v}\frac{G_{up}}{G_{vp}}
=\frac{\sum_pG_{up}h_p}{f_v\Omega_v}
=\frac{f_u\Omega_u}{f_v\Omega_v}.
\]
Thus multiplying by \(\Omega_v/\Omega_u\) gives exactly \(f_u/f_v\). The bracket alone is a convex combination, but the extra multiplicity factor need not be one.

The additive defect is exactly
\[
D_x=f_x(\Omega_x-1)=\sum_pG_{xp}h_p-f_x.
\]
Subtracting its two definitions gives (O10) with the minus sign before \(D_u-D_v\). For three ports the standard convention
\[
U_4(x,a,b,c)=g_{xabc}
-G_{xa}G_{bc}-G_{xb}G_{ac}-G_{xc}G_{ab}
\]
gives \(D_x=-U_4(x,a,b,c)\), with no factor \(1/2\). For one port \(D_x=0\). For more ports the formula is the displayed recursive-pairing defect and is not identified with a single higher cumulant.

The cited infinite-volume extension is scoped to each finite source set. Its source-cluster switching interpretation uses the finite-source no-infinite-component input and finite-cluster passage retained in the multiple-source note; it is not inferred merely from weak convergence of local current counts.

## 4. Critical bounds and the three-port continuity check

The already reviewed adaptive spectral theorem gives a relative one-step pair bound uniformly over port positions at distance at least \(m\), for every fixed \(0<\kappa<1/3\). Applying
\[
|G_{up}-G_{vp}|\le\varepsilon_mG_{vp}
\]
to (O10), then using \(\sum_pG_{vp}h_p/f_v=\Omega_v\le k\), gives (O12) exactly.

For (O13), the normalized weights are \(\omega_p(v)/\Omega_v\). Their sum is one, so the bracket in (O8) lies in \([1-\varepsilon_m,1+\varepsilon_m]\). If \(\varepsilon_m\le1/2\), its logarithm has absolute value at most \(2\varepsilon_m\). There is no missing factor \(k\) in this bound. The remaining logarithm is the absolute logarithm of \(\Omega_v/\Omega_u\).

For three ports, [annealed-domain-mixing.md](annealed-domain-mixing.md), equation (11), uses
\[
p_{xa;bc}=-\frac{U_4(x,a,b,c)}{2G_{xa}G_{bc}},
\qquad 0\le p_{xa;bc}\le1.
\]
Hence \(D_x=2G_{xa}G_{bc}p_{xa;bc}\). Splitting its difference as
\[
D_u-D_v
=2G_{bc}\big[(G_{ua}-G_{va})p_{ua;bc}
+G_{va}(p_{ua;bc}-p_{va;bc})\big]
\]
and using \(f_v\ge G_{va}G_{bc}\) gives
\[
\frac{|D_u-D_v|}{f_v}
\le2\varepsilon_m+2|p_{ua;bc}-p_{va;bc}|.
\]
This verifies both factors of two in (O14).

The qualitative application is also correctly scoped. The annealed note's §4b, following (U7), explicitly removes the earlier comparable-distance restriction: for a fixed local source window, each of the other three distinct sources may leave every fixed box at an arbitrary rate. Its proof first chooses the exterior mixing window for a fixed tolerance, then sends the remote-source distance to infinity, then sends the tolerance to zero. Combining that established result with (O12) and (O14) does give qualitative continuity of the three-port correlation ratio.

It does not give a quantitative rate for the last channel difference. The law defining \(\Omega_x\) has a source at the observation point \(x\), so a theorem requiring all sources to be remote from the observation window cannot be applied to that law. Nor do \(1\le\Omega_x\le k\) or the finite examples determine a modulus of \(\Omega_u-\Omega_v\).

## 5. Outcome

The exact finite counterexamples, the replacement identities, and the stated critical consequences pass this independent review. The contribution isolates a necessary multiplicity or signed pairing-defect term in the proposed shortcut. It retains the previously proved qualitative four-point continuity and establishes no additional odd-source rate, first-order signed cancellation, conformal Ward identity, or scaling-limit existence.
