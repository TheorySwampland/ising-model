# Qualification of the Ursell monotonicity source

Research date: 2026-10-08. This is a bounded independent audit prompted by the [peer source frontier](../../critical-3d-ising-conformal-limit-2/msg/source-frontier.md) and its [explicit counterexample](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/cjn-restricted-colouring-counterexample.md). No enumeration was rerun.

## Result

The counterexample does contradict the displayed auxiliary assertion in [Camia–Jiang–Newman, arXiv:2207.12247v2, Proposition 2, equation (43)](https://arxiv.org/pdf/2207.12247v2#page=8). It does not contradict the unrestricted coefficient assertion (42), the stated coupling-monotonicity Theorem 1, or the ordinary alternating sign of the fourth Ursell function.

Accordingly, this unit records Theorem 1 as the paper's stated ferromagnetic monotonicity result, with its statement and hypotheses checked. The examined proof is not adopted as a verified premise. A valid repair or a separate proof would be needed before importing that monotonicity. None of the unit's signed-energy results or normalized interfaces uses it.

The subsequent [clock comparison](../work/signed-energy-product.md) supplies such an independent proof for the **fourth** Ursell function, including its normalized signed comparison and ferromagnetic coupling monotonicity. It does not repair the disputed auxiliary assertion or establish the paper's general-order theorem by that argument.

## Exact hand check

Take \(k=2\), source labels \(A=\{u,x,y,z\}\), and distinguished interaction edge \(uv\), with \(v\notin A\). The underlying graph includes \(uv\), but its current multiplicity is zero. The current multigraph has the seven distinct edges

\[
ua,av,ub,bv,ux,uy,vz.
\]

Its boundary is \(\{v,x,y,z\}=A\triangle\{u,v\}\). Impose the two restrictions that \(ua\) and \(ux\) have different colors, and that \(ub\) and \(uy\) have different colors. Neither restriction involves a direct \(uv\) edge or a self-loop, so the displayed exclusions in (43) are satisfied.

There are three ordered current colors. Parity at each unmarked degree-two vertex \(a,b\) forces the whole path \(uav\), and respectively \(ubv\), to have one color. Write \(P\) for their combined four-edge set.

For one source block, the required \(u\)-to-\(v\) disconnection excludes path colors 1 and 2. Thus the unique record is

\[
\Gamma_1=\{ux,uy,vz\},\qquad
\Gamma_2=\varnothing,\qquad
\Gamma_3=P.
\]

Its prescribed boundaries are correct, both restrictions hold, and its weight is \(+1\).

For two source blocks, the disconnection condition excludes path colors 2 and 3, so both paths have color 1. Parity at \(v\) forces \(vz\) to have color 2; hence the distinguished pair \(Q\) contains \(z\). The only three records are:

| Distinguished pair \(Q\) | \(\Gamma_1\) | \(\Gamma_2\) | Failed restriction |
| --- | --- | --- | --- |
| \(\{y,z\}\) | \(P\cup\{ux\}\) | \(\{uy,vz\}\) | \(ua,ux\) |
| \(\{x,z\}\) | \(P\cup\{uy\}\) | \(\{ux,vz\}\) | \(ub,uy\) |
| \(\{u,z\}\) | \(P\cup\{ux,uy\}\) | \(\{vz\}\) | Both |

The third color is empty in each row. All three records have weight \(-1\), and none survives the restrictions. This exhausts the possibilities without a computational search. Therefore

\[
R_{\rm restricted}=1,
\qquad (-1)^{k-1}R_{\rm restricted}=-1<0,
\]

whereas the unrestricted value is \(1-1-1-1=-2\), with the required unrestricted sign.

## Proof scope

The primary partition definition and Proposition 2 were inspected directly. The source's own Remark 3 supplies the related obstruction with direct parallel \(uv\) edges; subdividing both of those edges once gives the admissible restrictions checked above. In the restricted induction around (55)–(56), contracting a monochromatic degree-two path can recreate a forbidden direct \(uv\) restriction. Thus the auxiliary class is not closed under the displayed reduction.

This identifies a defect in that auxiliary assertion and its use in the examined proof. It does not establish that the main monotonicity statement is false. The earlier phrase “verified theorem” in the four-replica interface was too broad for a statement-and-scope check and has been corrected. The source-independent FK expansion, fourth-Ursell identity, coefficient-two implication, and normalized phase criterion remain unchanged.
