# Even response handoff

Full theorem and proof: [work/even-response-bound.md](../work/even-response-bound.md). No commits were made.

* For signed or weakened zero-field couplings \(|\kappa_e|\le\beta_c\), even boundary observables admit a common law whenever the dominating wired boundary cluster reaches at most one support vertex. Their boundary oscillation is therefore bounded by \(\operatorname{osc}(F)\phi^{\mathrm w}(|A\cap C|\ge2)\).
* Conditioning outside two separated regions makes their spin interiors independent. Applying Cauchy–Schwarz to the two bounded conditional expectations gives \(|\operatorname{Cov}(F,G)|\le\operatorname{osc}(F)\operatorname{osc}(G)q_Fq_G/4\). This avoids any signed-current positivity assumption.
* In particular, \(|\operatorname{Cov}(\sigma_e,\sigma_f)|\le m_c(r)^2\) for endpoint-set distance at least \(2r+2\). The even two-endpoint boundary event is bounded by one magnetization, yielding constant one.
* For the existing lattice vector, \(0\le C(n)\le(s/q)^2m_c(\lfloor(n-2)/2\rfloor)^2\le M^2m_c(\lfloor(n-2)/2\rfloor)^2\), \(n\ge2\). This improves its previous \(8M^2m_c(r)\) control. The positive spectral measure has the corresponding endpoint bound (12).
* The exact separated flip response improves to \(|\mathcal M(D,E)|\le4\kappa_D\kappa_E m_c(r)^2\) at separation \(2r+2\), uniformly over interpolation couplings and admissible finite-volume collars.

The reviewer `graphical_estimate/even_fk_audit` independently checked the common quotient law, conditional factorization, all displayed response constants, and the sharp limitation: for adjacent endpoints, \(\tanh\beta_c\,m_U^+(x)\le\phi^{\mathrm w}(x,y\in C)\le m_U^+(x)\). Thus two contacts can use the same distant arm; obtaining a fourth power by calling this event “two-arm” would be invalid.

The fresh primary-source check [arXiv:2510.23423v2, §1.1.2](https://arxiv.org/html/2510.23423v2#S1.SS1.SSS2) explicitly leaves polynomial upper bounds for three-dimensional critical one-arm probabilities open. Its ferromagnetic energy mixing Lemma 3.3 is not an arbitrary-signed-kernel theorem. The new product bound still lacks a polynomial rate and does not establish a displacement limit or a bulk non-Gaussian discriminator.
