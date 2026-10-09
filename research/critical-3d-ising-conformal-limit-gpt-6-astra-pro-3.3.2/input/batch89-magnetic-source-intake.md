# Primary-source check: critical magnetic upper powers and the original Gaussian-source amplitude

Unit: Ising 3.3.2. Prepared by energy_bridge on 2026-10-09. Status: bounded source-level intake held only in memory; not a new theorem, an independent review vote, or a revision of frozen MGB. Repository reference checkpoint: 1b13e762a9e22e6ad3301324844fcd07a5fa73c1.

## 1. Result and conventions

The sources actually checked below did not supply an unconditional estimate \(m_c(h)\le K h^\alpha\), with any specified \(\alpha>0\), for the fixed nearest-neighbor model on \(\mathbb Z^3\). This is a bounded search result, not a proof that no such theorem exists. In particular, no general reflection-positive theorem \(\delta\le5\) was verified.

Throughout this note, \(h\) is dimensionless: the Gibbs exponent is \(\beta_c\sum_{\{x,y\}}\sigma_x\sigma_y+h\sum_x\sigma_x\). AF86, ADS, Hutchcroft and BCS use a physical field, denoted here by \(H\), with exponent \(\beta H\sum_x\sigma_x\); at this fixed critical point one substitutes \(H=h/\beta_c\). This changes fixed constants, not powers. The target is the homogeneous plus magnetization at \(\beta_c\), with the infinite-volume limit before \(h\downarrow0\). Positive-field free/plus/minus states on the amenable transitive lattice coincide; this does not justify identifying these states on arbitrary nonamenable graphs [R3, Remark 1.2].

## 2. The relevant AF86 theorem has an unpaid bubble hypothesis

Write \(t=\beta_c-\beta>0\) and \(B(t)=\sum_x G_{\beta_c-t,0}(0,x)^2\). AF86 assumes sharpness and the stated mean-field lower bound, valid for the nearest-neighbor model. Equations (1.8), (1.10) give, along rays \(t=a\beta H\), including \(a=0\):

| Bubble hypothesis near \(t=0\) | Magnetic upper bound |
| --- | --- |
| \(B(t)\le C\) | \(m\le C(\beta H)^{1/3}\) |
| \(B(t)\le C\lvert\log t\rvert^\omega\) | \(m\le C(\beta H)^{1/3}\lvert\log(\beta H)\rvert^\omega\) |
| \(B(t)\le Ct^{-\zeta}\), \(0\le\zeta<1/3\) | \(m\le C(\beta H)^{(1-3\zeta)/(3-3\zeta)}\) |

Constants are fixed for the model. Appendix A uses Gaussian domination, correlation positivity, a susceptibility differential inequality and a dispersion density bound. For nearest-neighbor \(d>2\), (1.13) gives bounded bubble for \(d>4\), logarithmic growth for \(d=4\), and \(\zeta=(4-d)/(d-2)\) for \(2<d<4\). At \(d=3\), \(\zeta=1\), outside the magnetic theorem's range.

Within Case 3 only, elementary algebra gives \((1-3\zeta)/(3-3\zeta)\ge1/5\) iff \(\zeta\le1/6\). This is a conditional deduction, not a general reflection-positive result or a necessary condition for every possible magnetic method [R1].

## 3. Other checked primary results do not remove this hypothesis

ADS proves critical continuity for nearest-neighbor \(d>2\), via Theorem 1.2 and Corollaries 1.4–1.5. Together with its positive-field-to-plus limit, this gives \(m_c(h)\to0\); the actual statement and inspected proof passages provide no explicit power modulus [R2].

Hutchcroft's Theorem 1.3 supplies a positive Hölder power for free/plus/minus magnetization, controlling both the field and the positive part of \(\beta-\beta_c\), on connected nonamenable transitive unimodular weighted graphs. Its graph hypothesis excludes \(\mathbb Z^3\). Theorem 1.10 instead needs exponential volume growth; the Section 5.5 extension requires stretched-exponential random-walk return decay. Neither applies to \(\mathbb Z^3\). The constants and exponent depend on the graph; this is not a universal \(1/5\) bound [R3].

Duminil-Copin–Panis prove divergence of the critical bubble in \(d=3,4\) (Theorem 1.8), which rules out AF86's bounded-bubble case for the original cubic model. Divergence alone does not exclude a logarithmic or slower power upper bound. Their three-dimensional Theorem 1.5 assumes that \(\eta\) exists; it then concludes \(\eta\le1/2\). This cannot be replaced by an unconditional \(G_c(x)\ge c|x|^{-3/2}\), or by a fixed amplitude at that power. Theorem 1.3 and equation (1.41) retain correlation sums or a truncated-bubble denominator. These are zero-field spatial statements, not the required positive-field magnetic upper power [R4].

The inspected higher-dimensional section of Camia–El Dakkak–Peccati is conditional on scaling-limit, scale-invariance and continuum-field asymptotic inputs. It does not establish the required original-lattice small-field bound [R5].

BCS is planar: Lemma 3.1 uses the two-dimensional CGN \(h^{1/15}\) theorem, with an explicit physical/dimensionless field conversion. Its higher-dimensional discussion expressly lists a critical magnetization upper bound and a near-critical susceptibility lower bound as additional inputs. Its dimension-independent moment identities do not themselves supply those inputs. Only this scope and the local magnetic passage are adopted; the full new paper was not independently reviewed [R6].

## 4. Exact consequence for the original-source sufficient condition

This section is algebra on the already retained MR interface, not hyperscaling. With the original \(w_R(x)=e^{-|x|^2/(2R^2)}\), write \(W_R=\sum_xw_R(x)\), \(C_R=\mathbb E(\sum_xw_R(x)\sigma_x)^2\), and
\[
Q_\alpha(R)=W_R C_R^{-(1+\alpha)/2}.
\]
MR5 retains, for all sufficiently large real \(R\), \(W_R\asymp R^3\), \(C_R\asymp R^3\chi(R)\), \(C_R\to\infty\), and \(C_R\le K_C R^5\). Therefore, for any fixed \(\alpha>0\),
\[
\sup_{R\ge R_0}Q_\alpha(R)<\infty
\quad\Longleftrightarrow\quad
C_R\ge cR^{6/(1+\alpha)}\quad(R\ge R_0),
\]
with fixed positive constants. Moreover,
\[
Q_\alpha(R)\ge c_\alpha R^{(1-5\alpha)/2}.
\]
Thus an upper power with \(0<\alpha<1/5\) cannot, by itself together with a bounded \(Q_\alpha\), satisfy the particular MR25 two-condition certificate: the second condition is impossible at that exponent. This does not rule out MGB2 itself; a loose magnetic upper bound need not describe the actual magnetization.

At \(\alpha=1/5\), the missing amplitude is exactly \(C_R\gtrsim R^5\), equivalently \(\chi(R)\gtrsim R^2\) using MR5. The infrared estimate retained in MR supplies the opposite bound \(C_R\lesssim R^5\). None of the checked sources above pays the required lower amplitude.

For clarity, if one did prove \(m_c(h)\le Kh^\alpha\), \(0<\alpha<1\), and \(Q_\alpha(R)\le B<\infty\), then
\[
\frac{W_Rm_c(u_0/\sqrt{C_R})}{u_0\sqrt{C_R}}
\le KB\,u_0^{\alpha-1}.
\]
One can choose a single \(u_0\ge2\) large enough to make this at most any chosen \(\theta\in(0,1)\). Afterwards \(u_0/\sqrt{C_R}\) lies in the small-field range for every sufficiently large real \(R\). The amplitude need only be finite; it need not initially be smaller than one. This is the already credited MR25-to-MR24 sufficient interface. The MGB2 target was supplied by root; this task did not read or independently review the frozen MGB manuscript.

## 5. Source identities and actual reading boundary

[R1] M. Aizenman and R. Fernández, On the Critical Behavior of the Magnetization in High-Dimensional Ising Models, J. Stat. Phys. 44 (1986), 393–454. Author PDF: https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf . Actual PDF-text ranges: extraction LF17–177, LF330–373, and LF1627–1755; especially printed pp. 395–397, equations (1.8)–(1.13), and Appendix A. No claim of a full 62-page proof review.

[R2] M. Aizenman, H. Duminil-Copin and V. Sidoravicius, Random Currents and Continuity of Ising Model's Spontaneous Magnetization, author PDF dated 2014-02-20 (CMP 334, 2015): https://www.unige.ch/~duminil/publi/Ising3d.pdf . Actual extraction reading: LF0–492; LF1269–1424; LF1483–1711, including all of Section 3.3. The gap LF1425–1482 and the rest of the paper are not credited as read here.

[R3] T. Hutchcroft, Continuity of the Ising phase transition on nonamenable groups, arXiv:2007.15625v1: https://arxiv.org/html/2007.15625v1 . Actual relevant HTML reading includes LF96–129, LF145–176, LF217–273 and LF1492–1506: definitions, Theorems 1.3–1.4, quantitative scope and Section 5.5. No full-proof review. A renderer date was not treated as a new version.

[R4] H. Duminil-Copin and C. Panis, New lower bounds for the (near) critical Ising and phi-four models' two-point functions, arXiv:2404.05700v2, 2025-01-10: https://arxiv.org/html/2404.05700v2 . Actual reading: complete introduction and applications, HTML LF33–254, including the short derivations there; additionally LF259–292. The full main proof of Theorem 1.2 is not claimed read in this task.

[R5] F. Camia, M. El Dakkak and G. Peccati, Power-law correction in the probability density function of the critical Ising magnetization, arXiv:2508.16142v1: https://arxiv.org/html/2508.16142v1 . Actual relevant reading: HTML LF306–376, including the whole higher-dimensional Section 6 (LF329–357). No full-paper review.

[R6] N. Borgnia, J.-H. Chung and J. Shapiro, Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model, arXiv:2609.25348v1, 2026-09-21: https://arxiv.org/html/2609.25348v1 . Actual relevant reading: HTML LF32–66, LF80–106, LF135–203, and the explicit higher-dimensional hypothesis at LF106. The original CGN paper was not freshly opened in this task, so its proof is not separately credited.

[MR] Unit 3.3.6, work/batch15-spatial-magnetic-response.md. Actual complete blob fetched, hash checked and all 398 LF read in this task: Git 656b67288e43c8fc86d6941276f735e669c8e25b; 24,531 bytes; SHA256 0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16. Relevant retained statements: MR5, MR6, MR23–MR25. Root confirmed the object is unchanged at the checkpoint above. LC was fetched and hash checked, but no new mathematical adoption from LC is needed here.

Read-scope correction: earlier internal progress credited AF86 screenshots as visually checked. That credit is withdrawn. This note credits actual PDF-text reading and screenshot requests only; it does not claim verification of a retained ImageContent payload. The correction changes no displayed mathematical conclusion.

The search was bounded to the named candidate theorems and targeted queries about rigorous critical magnetic powers, reflection positivity and quantitative continuity. Numerical bootstrap, Monte Carlo, hyperscaling assumptions and models on different graphs were not used as a proof for the original cubic model. No theorem of nonexistence, repository write, external object creation, or additional independent-review vote is asserted.

## Publication89 persistence and adoption note

The preceding 82-LF note is preserved verbatim from its author freeze at 2026-10-09 09:46:56 UTC. Its references to being held in memory describe that freeze-time state. Root subsequently read the complete note, checked its complete identity and restored the full earlier table-format version. The source index records those distinct histories. This source intake is not a new complete theorem review and does not revise the already frozen MGB proof. Actual repository publication and its readback are later separate operations.
