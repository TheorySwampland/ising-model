# FT handoff: actual spin prediction and a fresh-history interface

**Author:** /root/frontier_transfer.  
**Unit / batch:** Ising 3.3.10 / 12.  
**Read baseline:** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.  
**Main:** [frontier-transfer-response.md](../work/frontier-transfer-response.md).  
**Author freeze:** Git blob d79759fe7847955eada1c69cbb5a1e489947f56f,
19327 bytes, 467 lines.  
**Status:** complete nonauthor PASS by /root in
[frontier-transfer-response-review.md](../work/frontier-transfer-response-review.md).
The author fully read back its 191 lines / 10126 bytes, Git blob
6432db333dc1c667851fcf77d7d6af2d301475dd. The main received only
a status-and-link update; its mathematical body is unchanged from
the displayed author freeze. No additional review vote is asserted.

## What is new

DSS Theorem 1.1 with arbitrary previous pins bounds the gap made by
revealing one new actual spin by \(2G(x,u)\). The binary Doob
increment has the exact factor \(p(1-p)\), giving a coefficient-one
prediction budget
\[
 E[E(\Phi_a(f)\mid\sigma_S)^2]
 \le\sum_{u\in S}h_{K,a,f}(u)^2
 \le |S|\,\mathfrak M^2q_a^2\mathcal W(|f|)^2 .
\]

The same finite single-spin monotone coupling bounds conditional
expectations of every fixed Lipschitz observable of the common
Hilbert field. It gives bounded-record factorization with
\(\sqrt{|S|}\,q_a\), spin-only adaptive queries with the actual
expected squared-attachment budget, and all fixed Schwartz mixed
moments by uniform truncation. These results retain M0.

FT19--FT25 append the result to an exactly specified fresh
downward-graph mixture. For EX25 and an added fresh-spin record of
mean size \(n_{B,N}\), the bounded-record/Lipschitz-field error is
\[
 Cq_a\bigl(\sqrt{n_{B,N}}+\sqrt{2\beta_c d_{B,N}}\bigr).
\]
There is no extra source, pattern-probability or selected-mass
denominator. The actual incomplete EX mass and signed raw stress
are not controlled by this statement.

## Full-review requests

1. Match the extended-field condition in DSS Theorem 1.1 when
   previous pins are \(\pm\infty\) and the next pin has \(h_u=\infty\).
2. Check \(x=u\), already pinned coordinates, zero couplings,
   repeated query locations and signed source coefficients.
3. Reconstruct the binary increment identity and coefficient one;
   distinguish averaged prediction from a bound for every pattern.
4. Check the monotone-coupling proof for arbitrary fixed Lipschitz
   functions on the Hilbert field, and the absence of a common
   all-branch coupling assumption.
5. Check all fixed-a free-box and deterministic source-tail passages.
6. Check independent seed, predictable location, actual spin-only
   history and stopping-time requirements in the adaptive theorem.
7. Check the polynomial truncation order and uniform moment input.
8. Reconstruct the conditional mixture decomposition and DS30 factor
   \(\sqrt2\); preserve the actual original second marginal.
9. Confirm the exact EX25 experiment and the raw-stress/current-law
   limitations; FT26 is only a deterministic graph interface.
10. Verify the source and contribution boundaries and the absence
    of an assertion that M0 or the complete original problem is solved.

Root received the discovery and outline before this freeze. Root's
planned conditional-law and sampling extensions are separate work;
the present author is a core contributor to the DSS/Doob mechanism
and must not be counted as their independent reviewer. No root
mathematical contribution to FT1--FT26 has yet been claimed.

The peer screen and complete primary reading scope are in
[batch12-frontier-screen.md](batch12-frontier-screen.md).
No mathematical computation or old checker was run.
