# Virial source record

Inspected: 2026-10-09, Asia/Shanghai. Repository baseline: `b8490728fd7e6368fde0f9ba0a750b19ee18b92c`. All source claims below are limited to the indicated material actually read. Formula numbering is that of the cited arXiv version; PDF page numbers count the title page as one.

## Delamotte–Tissier–Wschebor

[Scale invariance implies conformal invariance for the three-dimensional Ising model, arXiv:1501.01776v4](https://arxiv.org/abs/1501.01776v4), revised 2016-01-27; [PDF](https://arxiv.org/pdf/1501.01776v4), [HTML](https://arxiv.org/html/1501.01776v4).

Actually read: §§III–V, Eqs. (6)–(20), and §VI, especially Eqs. (24), (33)–(44). Section III separates its RG discussion from construction of a continuum limit. The special-conformal functional is an integrated vector eigenperturbation of eigenvalue \(-1\) at the assumed fixed point; a usable eigenoperator space is therefore an input. Equation (24) additionally assumes proportional long-distance correlations for discretizations agreeing on smooth fields. Equations (36)–(37) give a scalar bound; the derivative gain for split vectors in (40)–(41) is transferred through that matching assumption. The strict exclusion after (44) also uses positivity of \(\eta\) for a unitary interacting continuum theory. The new finite-star proof does not import the matching or fixed-point assumptions.

The HTML renderer displayed a generated 2026 date; the arXiv submission history and version identifier, not that renderer date, fix the source version.

## Meneses et al.

[A structural test for the conformal invariance of the critical 3d Ising model, arXiv:1802.02319v5](https://arxiv.org/abs/1802.02319v5), dated 2021-01-16; [PDF](https://arxiv.org/pdf/1802.02319v5). The versioned endpoint did not load in the search interface. The [unversioned PDF](https://arxiv.org/pdf/1802.02319) did load, and its first page explicitly identifies `arXiv:1802.02319v5 [hep-th] 16 Jan 2021`; this is the text inspected.

Actually read: Eq. (1.5); §2.2, Eq. (2.1); §2.3, Eqs. (2.2)–(2.3) and the nonzero-overlap assumption; §4's numerical interpretation; Appendix A.1's final paragraph on redundant operators; Appendix B, Eqs. (B.1)–(B.7); relevant portions of Appendix C.1; the note added on PDF p. 13. The probe assumes nonzero overlap. One-direction integration retains spin-two divergences. Appendix B proves non-total-derivative status, with a hard-spin reduction matching our Eq. (4.2). Equation (1.5) and Appendix A.1 already distinguish continuum EOM residuals from physical local operators; root and this subagent both inspected those passages. The new hard-spin DLR identity is a separate calculation. Numerical evidence and assumed matching are not used as rigorous input.

## Pinned peer record

[Unit 3.3.3 virial audit](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/virial-source-audit.md) was read in full. Its translation-orbit proof and tetrahedral witness are rederived where used. The present quotient is strictly different: it adds the single-site DLR residual with explicit contacts. No claim in that peer note is treated as a substitute for an unread primary source.

[Unit 3.3.5 Ward bridge](https://github.com/TheorySwampland/ising-model/blob/b8490728fd7e6368fde0f9ba0a750b19ee18b92c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md) was consulted as context for the distinction between raw stress fluctuations, separated matrix elements, and contact renormalization. Its specific theorems are not needed in the proof of the new finite-star result.

The native unit's recent Euclidean-invariant tangent-field work was identified by the root as internal repository work, not a newly found external theorem. This subtask did not audit or adopt it. The spin estimate and moment hypotheses in the new theorem remain explicit until an applicable proof is connected to them.

## Proof provenance

The six-multiplet classification, conditional matrix, and derivative-plus-contact identities are new finite-spin calculations in this batch. Their derivation uses the exact nearest-neighbor Ising conditional law and Walsh algebra. The mixed-insertion theorem combines these identities with the standard four-spin Lebowitz bound, summation by parts, and the displayed finite-product conditional expansion. Its strict spin-decay and moment assumptions are not claimed as new Ising estimates.
