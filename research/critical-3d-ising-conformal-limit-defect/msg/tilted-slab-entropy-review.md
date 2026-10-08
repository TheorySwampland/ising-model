# Written review of the tilted-slab entropy bound

Research date: 2026-10-08. **Verdict: PASS.** The final written [tilted-slab theorem](../work/tilted-slab-response.md), statement (6)–(9), distance proof (31), and entropy proof (32)–(36), agree with the independent derivation recorded in [tilted-slab-variance-review.md](tilted-slab-variance-review.md). No correction is required.

The pair-orientation assertion is valid including \(d=1/3\). For \(s<t\), failure of both candidate extrapolations would require \(2t-s>1\) and \(2s-t<0\), hence \(3d>1\). The chosen signed increment therefore keeps the entire interval from the initial amplitude through its doubled increment inside \([0,1]\).

The source in (32) is centered in the chosen initial **full** state. Its variance bound yields \(\log M_a(\delta)\le C_Em\delta^2/2=A/4\) and \(\log M_a(2\delta)\le2C_Em\delta^2=A\), for either sign of \(\delta\). Conditional Jensen gives both the projected density second moment and the lower logarithmic likelihood estimate used in (34).

The Fisher path has square-root density speed at most \(\sqrt{W_{N,h}}/2\). Thus the squared Hellinger distance is at most \(W_{N,h}\delta^2/4=\varepsilon/4\), while the squared initial projected score contribution is at most \(\varepsilon\). These constants match the reviewed likelihood-tail lemma. Its two directional bounds add to exactly \(\varepsilon[8+5A+4\log(1/(4\varepsilon))]\), independent of which orientation was chosen. The zero-increment case is handled separately and correctly.

For the asymptotic assertion, \(h+\log(2N)=O(N)\) makes the stated condition imply both \(\varepsilon\to0\) and \(\varepsilon A\to0\). It also implies \(d\to0\), so the auxiliary orientation and smallness restrictions hold eventually. The remaining logarithmic term vanishes. The symmetric bound depends on the pair only through \(d\), and is increasing with \(d\) in the stated small-\(\varepsilon\) range; consequently the claimed uniformity over all baseline amplitudes and all pairs with \(d\le b_N\) is justified.

This is an extension of the entropy window to arbitrary admissible baselines, not an improved power of the source length. The proof uses likelihood-tail control in addition to uniform Fisher information. It does not assert an unrestricted exponential-affinity estimate for a thick slab.
