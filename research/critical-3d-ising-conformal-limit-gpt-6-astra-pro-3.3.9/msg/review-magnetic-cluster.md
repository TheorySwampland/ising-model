# Independent review of the magnetic cluster note

Date: 2026-10-09, Asia/Shanghai. Reviewer: ghost_response.
Reviewed [work/magnetic-cluster.md](../work/magnetic-cluster.md) in full.
This is a finite-algebra and source-hypothesis review, independent of its author.
No previous checker was rerun and no new empirical critical input was introduced.

## Verdict

The finite formulas MC3--MC26 and the stated finite-source free-exhaustion passage are correct under the declared hypotheses: finite ferromagnetic pair-Ising graph, finite nonnegative source, free physical FK boundary, and real field \(h\ge0\). In particular the actual physical-cluster tilt, the additional response variance, both displayed upper mass bounds, the entropy subtraction, and the raw-pair probability direction are retained correctly.

No positive three-dimensional non-Gaussian amplitude follows. The note itself preserves that limit. The finite source-mass upper tail does not establish a lower mass quantile, and the explicit compensation in MC18--MC19 cannot be dropped.

## Actual field law and response

For a physical cluster of source mass \(a\), the sum of ghost-edge weights is
\[
2e^{-2ha}+(1-e^{-2ha})=2e^{-ha}\cosh(ha).
\]
The first term is the no-attachment sector, where the cluster retains two spin choices; the second is the sector with at least one ghost edge, where its sign is fixed. The product of the exponential factors depends only on the total source weight, so normalization gives exactly MC4, with denominator the original spin MGF \(L(h)\). Attachment probability is
\[
(1-e^{-2ha})/(1+e^{-2ha})=\tanh(ha),
\]
and distinct physical clusters have conditionally independent attachment sectors.

After averaging the independent conditional signs, the conditional mean is
\(F_h=\sum_CW_C\tanh(hW_C)\), and the conditional variance is
\(\sum_CW_C^2\operatorname{sech}^2(hW_C)\).
The law of total variance directly proves MC7, including
\(\operatorname{Var}_{\phi_h}F_h\). Alternatively differentiating MC4 gives
\(\partial_h\log(d\phi_h/d\phi_0)=F_h-m(h)\), which adds the same variance term when differentiating \(E_{\phi_h}F_h\). No frozen-law derivative can give the full susceptibility.

The stated domination proof also has the right cross-configuration direction. If a tested edge's endpoints are connected in the lower zero-field configuration, they remain connected in any larger configuration and the opening odds coincide. If they are disconnected below, the upper configuration either connects them already, giving the larger ordinary odds, or still disconnects them, in which case its odds are multiplied by
\(1+\tanh(ha)\tanh(hb)\ge1\).
This validates the ordered heat-bath argument without requiring an unstated general monotonicity theorem for arbitrary cluster weights.
The merging inequality for \(F_h\) is valid because \(\tanh\) is increasing and \(a,b\ge0\). Thus MC9 points in the lower, not the upper, response direction.

## Upper source-mass estimate

At zero field, independent fair cluster signs give
\(E(M^2\mid\omega)=S_2\). Applying Jensen to the nonnegative random variable \(M^2\), with power \(k\ge1\), gives
\(S_2^k\le E(M^{2k}\mid\omega)\). The original Ising moment domination then proves MC12. The series
\(\sum_{k\ge0}(2k-1)!!\lambda^k/k!=(1-2\lambda)^{-1/2}\)
has the declared radius \(\lambda<1/2\); its nonnegative coefficients justify the interchange.

For MC13 choose one cluster attaining the maximum. Its factor obeys
\(e^{sa}\le2\cosh(sa)\); all other \(\cosh\) factors are at least one.
This gives the pointwise product bound and then the sub-Gaussian MGF. Optimizing exponential Markov at \(s=r\) yields the stated tail.

For MC14, use
\[
e^{sa}\cosh(ta)\le2\cosh((s+t)a)
\]
on the selected maximum cluster and increase the field in the remaining nonnegative-mass factors. The denominator remains the actual \(L(t/\sqrt V)\), and
\(L(t/\sqrt V)\ge1+t^2/2\) is the symmetric second-moment lower bound.
At \(s=r-t>0\), the Markov exponent is
\((t+s)^2/2-sr=-r^2/2+tr\), confirming MC15.
These are upper controls, and neither Jensen nor this tail calculation supplies the missing positive lower cluster mass.

## Entropy and fourth-order subtraction

Writing \(Y_h=\sum_C\log\cosh(hW_C)\), MC4 gives
\[
D_{\mathrm{KL}}(\phi_0\Vert\phi_h)=\log L(h)-E_{\phi_0}Y_h.
\]
Using \(E_{\phi_0}S_2=V\) proves MC18 exactly. The inequality
\(0\le\mathcal H_h\le E\mathcal A_h\) has the displayed direction because the original Ising pressure is bounded above by \(Vh^2/2\).

For independent fair conditional signs,
\[
E(M^4\mid\omega)=
\sum_CW_C^4+6\sum_{C<D}W_C^2W_D^2
=3S_2^2-2S_4.
\]
Averaging gives MC19, including the negative
\(3\operatorname{Var}(S_2)\).
At finite graph size, \(Y_h=h^2S_2/2-h^4S_4/12+O(h^6)\) and
\(\log Ee^{Y_h}-EY_h=\tfrac12\operatorname{Var}(Y_h)+O(h^6)\).
Therefore the entropy coefficient is \(h^4\operatorname{Var}(S_2)/8\), as stated. None of these finite Taylor remainders is used uniformly in the source scale.

## Raw-pair normalization

The switching convention in MC21 includes repeated marks:
for \(x=y\), the source current is vacuum but its marked vertex remains part of the event. Summing over the actual raw pair weight gives \(p_h=m(h)^2/R(h)\), with \(R=\chi+m^2\).
Since \(0\le\chi\le V\), the map \(m^2\mapsto m^2/(V+m^2)\) is increasing, and the Lee--Yang lower response proves MC23. At \(t=1\) the constant is \(1/(1+16/9)=9/25\).
The argument does not use the zero-field mark law.

For the independent-spin calibration,
\(R=n[1+(n-1)\tanh^2h]\).
The diagonal mass of \(\pi_h\) is
\(1/[1+(n-1)\tanh^2h]\), and \(\pi_0\) has only diagonal mass. The lost diagonal mass equals the acquired off-diagonal mass, proving MC26 with the convention \(\|\cdot\|_{\rm TV}=\sup_A|\mu(A)-\nu(A)|\). The stated normalized limits and the absence of an original-mark conclusion from that example are correct.

The stronger original-source squared-deletion identity from Ising 3.3.4 is correctly attributed. Its component is sourced-plus-vacuum; it must not be identified with the physical FK component from MC2.

## Finite-source exhaustion

For each fixed real source scale, take nested outer free graphs containing the complete finite source support. Increasing free FK graphs admit a monotone edge coupling: first regard new vertices as isolated and all new edges as zero-coupling, then increase those edges. A pair-connectivity indicator between two fixed source sites is monotone. The induced partition of the finite support therefore stabilizes almost surely, since it has only finitely many pairs that can change.

All the displayed physical cluster masses depend only on that finite partition; clusters carrying no source have zero mass and neutral \(\cosh\) factor. At fixed source, the total source weight bounds every displayed mass, pressure factor and its derivatives. Since \(V_H\to V_N>0\), also \(h_H=t/\sqrt{V_H}\to t/\sqrt{V_N}\), with a common bound for large outer graphs. Bounded convergence therefore passes the tilted partition, its normalized law, its finite entropy and the response formulas through exhaustion.

This argument does not require a separate claim about assigning independent signs to arbitrary infinite FK clusters, a proof that all such clusters are finite, or an interchange of mesh scale with thermodynamic volume. The resulting spin identities refer to the actual free infinite state and its finite-support magnetic tilt.

## Primary-source scope

The review reopened Camia--Jiang--Newman,
[arXiv:1709.00582v2](https://arxiv.org/html/1709.00582v2),
dated 7 February 2019:

* the complete Appendix, including the general finite graph with arbitrary nonnegative field profile and Propositions A--B;
* the complete proofs of Propositions 1--2 in Section 3.1, to follow the appendix's Edwards--Sokal reference;
* Propositions 5--6 and their complete proofs, and the full proof of Theorem 3, to check the source-mass MGF method and its separate planar inputs.

The arbitrary-graph appendix directly covers MC4--MC5. The displayed finite normalized mass proof was also reconstructed above, so its constants do not depend on importing the paper's planar \(15/8\), \(16/15\), or \(1/8\) powers.

Ott's exact current definitions, switching statement and truncated-pair deduction were separately reopened in this reviewer's ghost-response work, at arXiv:1810.06869v2, Sections 2.2--2.4. Its needed special switching is also proved there by a finite colored-fiber bijection.

The review did not re-audit the other unit's colored FK completion or its higher-order claims, because they are not premises of MC19. No model, boundary condition, source sign or limiting quantifier was changed during this check.

