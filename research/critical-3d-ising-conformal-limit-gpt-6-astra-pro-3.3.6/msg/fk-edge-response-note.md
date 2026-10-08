# FK edge-response handoff

Unit: Ising 3.3.6. New development by the endpoint-bridge contributor; the energy contributor's [complete nonparticipant review](fk-edge-response-review.md) passed (ER1)–(ER22), including the actual critical and fixed summable-source scope. Main proof: [fk-edge-response.md](../work/fk-edge-response.md).

For the actual original marked pair-current/vacuum-current source, after hiding marks and augmenting to FK, the full density is \(\rho=U/C\), where \(U=\sum_DW_D^2\). After conditioning the complete allocation \(q\), the actual edge density is \(U/C_q=\rho/m\), not \(U/C\).

For any legal adaptive FK history at fixed \(q\), delete its closed pins, contract its open pins and aggregate the original nonnegative source weights. The resulting base law is a genuine free quotient Ising ferromagnet at \(L_e=2J_e\). With \(M\) its smeared spin and \(C_h=\langle M^2\rangle_h\), the exact next-edge bias is
\[
b_e-a_e=\frac{p_e}{2C_h}\operatorname{Cov}_h(M^2,s_us_v)\ge0,
\qquad p_e=1-e^{-4J_e}.
\]
The sign follows from quotient GKS. The proof does not apply FK FKG to a source tilt. It includes both child normalizers, the full-rest charge formula, and a legal source entropy chain whose average cost is at most \(\log(2-\delta)-D(m\mu\Vert\mu)\).

This positive response does not pay the original physical loss. Given complete \(q\), the two color-domain FK laws factor at every legal pinned prefix. A queried edge changes only one of the two forced-sign predictors; its physical cross increment is exactly zero. In the reverse order, uncoloured-geometry queries have equal predictors and nonpositive physical increments, totaling \(-\operatorname{Var}\rho\). Subsequent color queries total \(\delta+\operatorname{Var}\rho\). A two-vertex actual Ising example has a strictly positive source opening bias and a strictly negative geometry-first physical contribution.

The critical scope is proved explicitly: extend the previously reviewed finite boundary-cluster coupling to arbitrary finite edge cylinders, test against allocation cylinders, first take the outer free-box limit and then the inner-box limit using actual typed-FK nonpercolation. This identifies \(\mathcal B_c(\Omega\mid q)\) with the free agreement-domain FK limit for \(\mu\)-almost every \(q\). Finite pin conditioning then justifies the actual critical quotient formulas. Fixed nonnegative summable sources follow through the original common-background truncation, with no scale-uniform tail claim. In infinite volume, complete-allocation-first is an initial conditional sigma-field, not a claim that an infinite scan ends at finite time.

The new result supplies exact response and normalization, and closes two direct reveal-order proposals as non-Gaussian bridges. It does not prove a positive macroscopic fourth-deficit amplitude, a common-mode variance bound proportional to \(\delta\), or sign control for arbitrary mixed allocation/edge histories. No numerical test was needed.

The initial mathematical freeze was SHA-256 2a59d641e30cc65487a13bfcca2d03fd792759f320a5639dac2d59eab4be800e. The only requested amendment explicitly omits conditional current laws for zero-probability source pairs; the reviewer verified the clarified mathematical freeze 17c1b7d33db103f5415c369a4727251a4816d7a507e9b24958fdce3cce133ca7. Equations and proofs were unchanged.

Parallel-development disclosure: the query contributor's [fourth-geometry manuscript](../work/fk-fourth-geometry.md), mathematical freeze ba51db997a3e01aac685328df4f37085cabd308bfe070385fee7317f9d56178f, independently contains the same actual full-allocation kernel identification and the same two reveal-order boundaries. These overlaps, (FG16)–(FG19)/(ER19)–(ER21) and (FG20)–(FG24)/(ER13)–(ER17), are each counted once. Neither manuscript used the other's proof as a premise, and the overlap is not a nonparticipant review. The separately developed (ER3)–(ER10) prefix-normalized quotient-GKS response and information budget remain the distinctive edge-response contribution.
