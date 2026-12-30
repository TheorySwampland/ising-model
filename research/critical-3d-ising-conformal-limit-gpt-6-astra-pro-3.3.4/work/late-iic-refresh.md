# Fixed targets after a growing-source mixture: a late IIC refresh

**Review status:** the new original-source deductions I4–I6 passed [independent non-author review](review-late-iic-refresh.md). The review required and verified the explicit \(R\to\infty\) condition for a joint choice of growing scales.

Date: 2026-10-07, batch 8. Author: root. This note records a complete
reading of a new peer result and derives its original-source finite-list
interface. The object is one sourced current plus one vacuum. The
two-unaugmented-current heat intersection in
[even-port-transfer.md](even-port-transfer.md) remains a different,
unresolved input.

## 1. Fixed sources, actual law, and reading depth

The following two manuscripts were read completely through the GitHub
plugin at fixed commit
[db4d44703309c9d88a38273b44e4dd55c9b21060](https://github.com/TheorySwampland/ising-model/tree/db4d44703309c9d88a38273b44e4dd55c9b21060):

| Unit 3.3.1, plain GPT-6 Astra Pro path | Git blob | Read scope |
| --- | --- | --- |
| [iic-fixed-target-localization.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/iic-fixed-target-localization.md) | 10affdedc74ddf3e680fca4ba5daa7f7bd809f10 | Complete §§1–8, IF1–IF17; local switching and ordered limits recomputed |
| [review-iic-fixed-target-localization.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-iic-fixed-target-localization.md) | 2c39a508a32d96a183a3a12bdb2e6c288d1ed8ad | Complete review, source and dimensional distinctions included |

The primary statements in [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1)
were additionally opened: Proposition 2.5, Theorem 3.1, Theorem 5.1,
Definition 5.2 P2, and Theorem 5.3. They give the current/FK coupling,
the all-manner local current IIC limit in \(d\ge3\), critical FK
nonpercolation, and arbitrarily remote regular annuli. Those established
theorems are imported, not newly proved here. Proposition 3.2(ii), (3.10),
has a stated \(d\ge4\) hypothesis; its following \(d=3\) discussion has an
extra decay hypothesis. The peer's new short-source localization, rather
than a silent change of that published hypothesis, is what supplies the
present three-dimensional fixed-target passage.

For fixed distinct \(x,y\), let \(A_R^{xy}\) be total-current connection
inside a finite box containing the two vertices, and
\[
 e_{xy}(R)=\mu_{xy}(C_x\not\subset\Lambda_R).
\]
The component in this definition belongs to one **short pair current**.
Its escape is a finite-edge event. In finite free boxes, switching gives
\[
 Q^{xp,0}(A_R^{xy})=
 \frac{G(x,y)G(y,p)}{G(x,p)}Q^{xy,yp}(A_R^{xy}).
 \tag{I1}
\]
All normalizers here are first interpreted in the same finite free box.
A short-current path is a sufficient witness on the switched side.
The current/FK coupling and critical nonpercolation make its escape tend
to zero uniformly in the outer free box; the remote mark \(p\) does not
occur in that tail. Passing the fixed cylinder to the actual state and
then increasing \(R\) proves the finite-partner global identity and the
uniform localization error in IF3.

For the IIC value, first send \(p\) to infinity on regular annuli, with
the observation box fixed. P2 makes \(G(y,p)/G(x,p)\to1\) on this one
sequence. Theorem 3.1 identifies the same local IIC law for every manner
of escape. Increasing the observation radius afterward yields
\[
 Q^{x\infty,0}(x\leftrightarrow y)=G(x,y),\qquad
 Q^{x\infty,0}(A^{xy}\setminus A_R^{xy})
 \le G(x,y)e_{xy}(R).
 \tag{I2}
\]
This reconstructs the qualitative proof without passing a global
connection through local weak convergence.

The optional peer rate
\[
 G(x,y)e_{xy}(R)\le C/R
 \tag{I3}
\]
uses its previously proved finite native reflected-current inequality.
The six-face passage and the infrared last step in IF14–IF17 were
recomputed, but that older reflected theorem is credited as an input;
this note does not represent the complete historical reflection proof
as newly re-audited. The qualitative deductions below do not need I3.

## 2. A fixed target list at a moving source root

Use the compact positive source of
[even-port-transfer.md, §§2, 5.1](even-port-transfer.md):
\[
 w_{N,a}=g(a/N)^2,\quad
 F_{N,x}=\sum_aw_{N,a}G(a,x),\quad
 \pi_{N,x}(a)=w_{N,a}G(a,x)/F_{N,x}.
\]
Let \(x=x_N\) range over the support of a fixed smooth cutoff inside
a positive plateau of \(g\). Define the original mixture
\[
 \mathcal B_{N,x}=\sum_a\pi_{N,x}(a)\mu_{ax}.
\]
After sampling its one current, add one independent vacuum current.
For a **fixed** finite set \(Z\subset\mathbb Z^3\setminus\{0\}\), let
\(B_Z\) be the vector recording whether the root \(x\) is connected to
each \(x+z\), \(z\in Z\), anywhere in that two-current union.
Let \(B_Z^\infty\) denote the corresponding vector under the translated
one-IIC-plus-vacuum law.

For fixed \(0<d<1/90\), large \(D\), and \(R\le D^d\) containing \(Z\),
the following estimate holds uniformly over those moving plateau roots:
\[
 \begin{split}
 \operatorname{TV}(\mathcal L(B_Z),\mathcal L(B_Z^\infty))
 \le{}& e_d(D)+C_{g,\chi}\frac{\chi_{\lceil D\rceil}}{\chi_N}\\
 &+\sum_{z\in Z}(1+G(0,z))e_{0z}(R).
 \end{split}
 \tag{I4}
\]
Here the boxes in \(e_{0z}(R)\) are centered at zero and then translated
to the actual root. The local \(e_d(D)\) is the \(k=1\) integer-current
TV error already checked in even-port-transfer, §1.

**Proof.** Split the original positive mixture into marks in
\(\Lambda_D(x)\) and marks outside. The first group has mass
\(q_D(x)\le C\chi_D/\chi_N\). It costs at most this mass in total
variation, independent of how many coordinates the vector has.
On the remaining mixture every finite partner is remote from all
fixed targets. The peer's IF3 and a union bound give a common error
\(\sum_ze_{0z}(R)\) when the global vector is replaced by its within-box
vector. The IIC version costs \(\sum_zG(0,z)e_{0z}(R)\), by I2.
For the two local vectors, the single-current TV estimate survives the
addition of the same independent vacuum law and application of the
measurable vector map. It is at most \(e_d(D)\), uniformly over the good
partners and hence over their mixture. The triangle inequality proves
I4. Conditioning the good marks is only an intermediate comparison;
the actual law and its \(F_{N,x}\) denominator remain the original ones.
\(\square\)

First fixing \(R\), letting \(N\to\infty\) with \(D=N^b\), \(0<b<2/3\),
and then increasing \(R\), proves global finite-list TV convergence,
uniformly over the moving plateau roots. For this choice the endpoint
loss tends to zero by the credited inputs
\(\chi_D\le CD^2\) and \(\chi_N\ge cN^{4/3}\).
Alternatively, any joint choices with
\(D\to\infty\), \(R\to\infty\), \(R\le D^d\), and
\(\chi_D/\chi_N\to0\) suffice.
There is no assumption of a critical pure power.

Using the optional rate I3 and \(R=\lfloor D^d\rfloor\), one obtains the
more explicit, fixed-\(Z\) estimate
\[
 \operatorname{TV}(\mathcal L(B_Z),\mathcal L(B_Z^\infty))
 \le C_{g,\chi,Z,d,b}
 [(\log N)^{-1/2}+N^{2b-4/3}+N^{-bd}+N^{-bc_d}].
 \tag{I5}
\]
The constants depend on the fixed targets through positive
\(G(0,z)\). No target-uniform bound as \(Z\) grows is asserted.

## 3. Exact original-source one-visit formula

The same local switching argument, followed by the short-source limit,
gives for the finite-partner law
\[
 Q^{ax,0}(x\leftrightarrow y)
 =\frac{G(x,y)G(a,y)}{G(a,x)}.
\]
The coincident case \(a=y\) has value one because the short pair current
connects its sources almost surely. For \(a=x\), switching two vacua to
two \(xy\) currents gives \(G(x,y)^2\); the same short-current localization
justifies the infinite-volume passage. The case \(x=y\) is the constant
one. Thus repeated marks do not create omitted positive mixture mass.
Summing with the original \(\pi_{N,x}\) proves
\[
 \boxed{\quad
 (\mathcal B_{N,x}\otimes\mu_\varnothing)
      (x\leftrightarrow y)
 =G(x,y)\frac{F_{N,y}}{F_{N,x}}.
 \quad}
 \tag{I6}
\]
For fixed \(y=x+z\), I4 also shows that this number tends to \(G(0,z)\)
uniformly over the allowed moving roots. Therefore
\(F_{N,x+z}/F_{N,x}\to1\) there. This is an immediate source-mixture
corollary, not a new attribution for the finite one-visit identity.

## 4. What this closes and what it leaves open

The peer theorem supplies a useful genuine global-event localization for
one IIC plus one vacuum, without an assumed two-point power law.
I4 transfers a fixed finite list of those global target events through
the actual growing-source mixture and allows its root to move in a
positive source core. This removes an otherwise unnecessary locality
qualification for that particular augmented finite-list experiment.

It does not replace either unaugmented pair current in
even-port-transfer (2.4) by a separately augmented current. Nor does
fixed-\(Z\) convergence estimate two IIC intersections at root distance
of order \(N\), or a number of targets growing with \(N\).
The explicit near-root heat-sector bound
\(B_{N,t}(s)\le C(s+1)^3/(N^3t^{3/2})\) still applies.
No positive fixed physical heat trace, fourth-defect lower bound,
one-endedness theorem, or conformal scaling limit is inferred.
