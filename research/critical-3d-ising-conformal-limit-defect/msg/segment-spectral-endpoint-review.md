# Actual segment spectral endpoint review

Research date: 2026-10-08. The complete [canonical endpoint theorem](../work/segment-spectral-endpoint.md) and its [source derivation](cylinder-spectral-transfer.md), all equations (1)–(10), were independently read. The mathematical review passes without a correction. The canonical copy preserves the source proof and adjusts its links and status prose appropriately.

## Input and measure

Equations (1)–(3) use the already established probability measure \(\nu\) on \((0,1]\) for the actual canonical segment-shift moments. This is the uncentered segment insertion measure. It is distinct from the centered bond-energy spectral measure and from the physical vector spectral measure.

The constants agree with the cited inputs: \(b=8\beta_c^2K_{\rm IR}^2>0\), the periodic shape lower bound is \(H_N\ge e^{-2b}N^{-b}\), and its equation (22) gives \(-\log(H_{N+1}/H_N)\le b/N\) for \(N\ge1\). These earlier results were used as inputs; their proofs were not rerun.

## Tilt and cutoff

The measure \(\nu_N=\lambda^N\nu/H_N\) in (6) is normalized and positive, because its normalizer is the positive \(N\)-th moment. Its mean gap is exactly \(1-H_{N+1}/H_N\). The ratio estimate and \(1-e^{-x}\le x\) give (7) with coefficient \(b/N\).

For every \(0<\varepsilon\le1\), the choice \(N=\lceil2b/\varepsilon\rceil\) is an integer at least one and satisfies \(N\varepsilon\ge2b\). Markov's inequality therefore puts at least half the tilted mass in \([1-\varepsilon,1]\), as in (8). This remains valid when \(2b/\varepsilon<1\); no assumption that \(N\) is large is implicit.

On the target interval, \(\lambda^N\le1\). Consequently the original mass is at least \(H_N\) times the tilted mass, not the reverse inequality. The ceiling bound

\[
N\le2b/\varepsilon+1\le(2b+1)/\varepsilon
\]

then gives exactly

\[
\nu([1-\varepsilon,1])
\ge\frac{e^{-2b}}{2(2b+1)^b}\varepsilon^b.
\]

Thus equations (4)–(8), including the constant \(c_b\) and the endpoint \(\varepsilon=1\), are correct. The ratio bound is what removes a logarithmic cutoff loss that a single polynomial moment lower bound would not by itself remove.

## Transfer energy and inverse moment

The pushforward under \(E=-\log\lambda\) is defined on \([0,\infty)\), because the adopted measure has no support at \(\lambda=0\). Its possible atom at \(E=0\) corresponds to a possible atom of \(\nu\) at one. The event \(E\le\varepsilon\) is exactly \(\lambda\ge e^{-\varepsilon}\). Applying (5) at the interval size \(1-e^{-\varepsilon}\), and using \(1-e^{-\varepsilon}\ge\varepsilon/2\) for \(0<\varepsilon\le1\), proves (9) with coefficient \(2^{-b}c_b\).

For the first inverse moment in (10), Tonelli's formula applied to \(X=1-\lambda\) gives the lower bound

\[
\alpha\int_0^1
\varepsilon^{-\alpha-1}\mathbb P(X\le\varepsilon)\,d\varepsilon.
\]

The possible additive constant in the full layer-cake identity is irrelevant for this lower bound. Inserting (5) gives a multiple of \(\int_0^1\varepsilon^{b-\alpha-1}\,d\varepsilon\), which diverges for every \(\alpha\ge b\), including logarithmic divergence at equality. Closed instead of open distribution intervals does not change the integral. The same argument using (9), restricted to transfer energies at most one, proves the second inverse-moment divergence. An atom at the endpoint causes divergence immediately and is explicitly allowed.

## Scope

The conclusion is a quantitative lower mass bound for the actual infinite-width segment spectrum, not merely for a limiting cylinder proxy. No width/length interchange, passage of a finite-cylinder top atom, or growing-observation identification appears in the proof. The cylinder result is motivation only.

The stated exclusions are correct: the theorem neither proves an atom at one nor a positive limiting \(H_N\), determines a sharp exponent, or transfers the inverse-moment divergence to the native vector or centered energy spectral measure. In particular, \(\alpha\ge b\) must not be replaced by a fixed inverse-gap order unless it actually satisfies that inequality.

All ten equations, their constants, normalization, endpoint cases, and links pass. Only this independent review file was created. No earlier proof check, numerical scan, canonical edit, navigation edit, or commit was performed.
