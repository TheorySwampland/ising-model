# Complete physical-quotient budgets beyond the original NDT schedule

Unit Ising 3.3.3. Author: new_unit_intake. Date: 2026-10-09 UTC. **Author candidate requiring a new complete nonauthor review.** This is a budget corollary of the separately reviewed PB and FQP theorems. PB's plane bubble, NCS's coefficient summation and FQP's all-moment posterior bridge are inputs, not new results or additional review votes here. The author wrote PB and the earlier GP/MQ/PTA ancestors and independently reviewed NCS; the author did not contribute to FQP. Root selected this follow-up and supplied no derivation below. Root authored FQP and is the prospective reviewer of this new corollary; that ancestor role must remain disclosed.

The resulting sufficient budget is the full vanishing domain of the already paid PB13 envelope, rather than only PB15's convenient small-o condition. It gives complete posterior, original source-law total variation and specified binary-source information estimates. The fixed endpoint retains every power and logarithm. This is not a sharpness claim for the actual posterior outside that envelope.

## 1. The unchanged physical experiment and the precise scale quantifier

Use the actual zero-field nearest-neighbor cubic critical free state, its independent replica, and the complete original Gaussian source
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X=\sum_xw_R(x)\sigma_x,\quad
X'=\sum_xw_R(x)\tau_x,\quad V=EX^2,\quad
F_R(x)=EX\sigma_x,\quad \lambda_R=F_R(0).
\]
For the original allocation field \(q=\sigma\tau\), retain
\[
d=E(XX'/V\mid q),\qquad m=E(X^2/V\mid q).
\tag{BQ1}
\]
The scalar budget parameter \(q_R\) below is distinct from this allocation field. At each R there is an arbitrary finite ordered list of integer plane heights \(s_j\), possibly repeated, with strengths \(\alpha_j\ge0\). The list length may grow without a separate bound. Each copied coordinate \(i=(j,u)\), \(u\in\mathbb Z^2\), has its own independent original pair of Gaussian noises and
\[
\rho_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R,\quad
\zeta_R(u)=e^{-|u|_2^2/(2R^2)},\quad S_2=\sum_j\alpha_j^2,
\]
\[
Y_i=\sqrt{\rho_i}\sigma_{(s_j,u)}+N_i,\quad
Y'_i=\sqrt{\rho_i}\tau_{(s_j,u)}+N'_i,\quad
Z_i=(|Y_i|,|Y'_i|,\operatorname{sgn}Y_i\operatorname{sgn}Y'_i).
\tag{BQ2}
\]
The physical output \(M\) contains the entire countable collection \((Z_i)_i\) and the original independent height metadata. Thus it keeps all continuous magnitudes; it is not a finite-degree or sign-only observer. Write \(\mathcal Z=\sigma(M)\),
\(d_Z=E(d\mid\mathcal Z)\), \(m_Z=E(m\mid\mathcal Z)\), and
\(J_o=Ed_Z^2,\ J_e=E(m_Z-1)^2\). Strength budgets in the theorem are deterministic at each R. Height laws may depend on R, provided the heights are independent of the latent fields and original noises. No source-dependent or observed-value-dependent selection of heights is admitted.

Here \(\Lambda_R\) is the actual complete-Gaussian plane covariance norm. Retain PB's parameters
\[
L_R=\lambda_R/R^{3/2},\quad \ell_R=\log(2+L_R),\quad
\mathfrak b_R=R\ell_R/L_R^2,\quad
q_R=S_2/(\sqrt R L_R),\quad x_R=\mathfrak b_Rq_R^2
       =S_2^2\ell_R/L_R^4.
\tag{BQ3}
\]
All asymptotic assertions using these spatial estimates are along **the same existing SQ list**. QT1 fixes integer \(R=\lfloor n/16\rfloor\) from its previously selected n. We take no additional subsequence and do not assert a theorem for all real radii or a cofinal-all-real property of that list. On its tail PB2/14 give
\(c\le L_R\le C\sqrt R,\ c\log R\le\mathfrak b_R\le CR\), and
\(\Lambda_R\asymp\sqrt R L_R\). In particular \(\mathfrak b_R\to\infty\).

## 2. The exact inherited interface and a general quantitative bound

Fix constants \(C_0,C_1,c_0>0\) from PB13, enlarging \(C_1\) to at least one and decreasing \(c_0\) to at most one. Once \(q_R\le c_0\) and \(\max_j\alpha_j/\Lambda_R\le1/\sqrt2\), PB gives
\[
N_o\le U_o:=C_1q_R e^{C_0x_R},\qquad
N_e\le U_e:=C_1q_R^2e^{C_0x_R}=q_RU_o.
\tag{BQ4}
\]
These are the actual magnitude-averaged copied-coordinate numerators of FQP10:
\[
N_h=\sum_{S\text{ finite}}\bar e_S[E(hq_{x_S})]^2,\qquad
\bar e_i=E\theta_i^2=b(\rho_i)^2,\qquad h=d,\ m-1 .
\]
At fixed magnitudes the conditional channel has its original fluctuating biases \(\theta_i\). Equation BQ4 uses independent actual magnitude averaging only after the finite Parseval identity; it does not replace those conditional channels pointwise by their mean reliability.

For \(u>0\) put \(\psi(u)=\sqrt u(1+\log_+(1/u))\), and \(\psi(0)=0\). FQP11 and its elementary source norms give
\[
J_o\le\min\{1,1000\psi(N_o)\},\qquad
J_e\le\min\{2,1000\psi(N_e)\}.
\tag{BQ5}
\]
On \(0<u<e^{-1}\), \(\psi'(u)=(\log(1/u)-1)/(2\sqrt u)>0\). Consequently, whenever the corresponding \(U_h\le e^{-1}\),
\[
J_o\le1000\psi(U_o),\qquad J_e\le1000\psi(U_e).
\tag{BQ6}
\]
At zero the same assertion follows from FQP. For a larger envelope one may always retain \(J_o\le1,J_e\le2\); no global monotonicity of \(\psi\) is asserted.

Thus the most general simultaneous vanishing condition supplied by this particular PB13 envelope is
\[
\boxed{\quad U_o=C_1q_Re^{C_0\mathfrak b_Rq_R^2}\longrightarrow0.\quad}
\tag{BQ7}
\]
For \(q_R>0\) this is equivalently
\[
\log(1/q_R)-C_0\mathfrak b_Rq_R^2\longrightarrow+\infty,
\quad\text{or}\quad
2C_0x_R+\log x_R-\log\mathfrak b_R\longrightarrow-\infty.
\tag{BQ8}
\]
The equivalences apply on the nonzero-budget radii; zero-budget radii have both energies exactly zero. If only finitely many budgets are nonzero, the conclusion is immediate. BQ7 forces \(q_R\to0\) since \(C_1\ge1\). It therefore automatically pays both eventual PB premises, because
\[
\max_j\alpha_j^2/\Lambda_R^2
 \le C S_2/(R L_R^2)
 =Cq_R/(\sqrt R L_R)\longrightarrow0.
\tag{BQ9}
\]
Also \(U_e=q_RU_o\le U_o\) eventually. Hence BQ6 proves \(J_o,J_e\to0\).

The term “most general” in BQ7 means precisely the vanishing domain of the fixed upper envelope in BQ4. Neither its failure nor a nonvanishing upper envelope implies that the actual \(N_h\) or \(J_h\) fails to vanish. Actual operator data in PB5 can be sharper; no necessary physical threshold is claimed.

For a useful explicit general rate, let \(D_R=\log(1/U_o)\). Under BQ7 and at nonzero-budget radii, eventually \(D_R\ge1\), and BQ6 reads
\[
J_o\le1000 e^{-D_R/2}(1+D_R),\qquad
J_e\le1000\sqrt{q_R}\,e^{-D_R/2}
       (1+D_R+\log(1/q_R)).
\tag{BQ10}
\]
The even bound is also at most \(1000\psi(U_o)\) by the same small-envelope monotonicity. This observation handles arbitrarily tiny \(q_R\): it is false in general that \(\log(1/q_R)=O(\log\mathfrak b_R)\). No such replacement is made.

## 3. Original source-law distances and the specified binary label

FQP12 applies the identical original physical kernel to the two original allocation-source densities \(m\pm d\), giving \(P_M^\pm\). Let \(P_M\) be the original output and \(\overline P_M=(P_M^++P_M^-)/2\). On the complete output,
\[
\frac{dP_M^\pm}{dP_M}=m_Z\pm d_Z,\qquad
\frac{d\overline P_M}{dP_M}=m_Z .
\tag{BQ11}
\]
No heights are reweighted: each conditional source law still has total mass one for each independent ordered height list. FQP13 therefore yields the quantitative bounds
\[
\operatorname{TV}(\overline P_M,P_M)\le\tfrac12\sqrt{J_e},\quad
\operatorname{TV}(P_M^\pm,P_M)\le\tfrac12(\sqrt{J_o}+\sqrt{J_e}),\quad
\operatorname{TV}(P_M^+,P_M^-)\le\sqrt{J_o}.
\tag{BQ12}
\]
Equations BQ6 or BQ10 inserted here are the general-budget rates, including the precise factors inherited from TV being half the \(L^1\) density difference.

Define \(B=\pm1\) with equal probabilities, conditional allocation law \((m+Bd)\mu\), and then the same original channel. FQP14, in natural logarithms, gives
\[
I(B;M)\le\Theta_M:=
E_{\overline P_M}(E[B\mid M])^2
=E_{P_M}\frac{d_Z^2}{m_Z}
\le2(J_o+J_e)
\le2000\{\psi(U_o)+\psi(U_e)\}.
\tag{BQ13}
\]
The last inequality is for eventual small envelopes. The zero-density convention is \(d_Z^2/m_Z=0\) at \(m_Z=0\), where \(|d_Z|\le m_Z\) forces \(d_Z=0\). This B is the specified source-mixture label, not an identification with \(\operatorname{sgn}X\) or a current connectivity bit. All displayed TV bounds and the information bound persist under arbitrary measurable processing of M. Under BQ7 every quantity in BQ12–13 vanishes.

## 4. Fixed endpoint budget: all powers and logarithms retained

Fix a constant \(\vartheta\) with
\[
0<\vartheta<\frac1{2C_0},\qquad
x_R\le\vartheta\log\mathfrak b_R,
\quad\text{equivalently}\quad
S_2\le\sqrt\vartheta\,L_R^2
          \sqrt{\frac{\log\mathfrak b_R}{\ell_R}} .
\tag{BQ14}
\]
Put \(\eta=C_0\vartheta\in(0,1/2)\). PB17 bounds the numerators by deterministic eventual-small envelopes
\[
U_o\le C_\vartheta(\log\mathfrak b_R)^{1/2}
           \mathfrak b_R^{-1/2+\eta},\qquad
U_e\le C_\vartheta\log\mathfrak b_R\,
           \mathfrak b_R^{-1+\eta}.
\tag{BQ15}
\]
Using BQ6 on these envelopes, rather than replacing the logarithm of an unknown actual numerator, proves:

| Quantity | Bound up to a constant depending on the fixed \(\vartheta\) and the inherited constants |
|---|---|
| \(J_o\) | \((\log\mathfrak b_R)^{5/4}\mathfrak b_R^{-1/4+\eta/2}\) |
| \(J_e\) | \((\log\mathfrak b_R)^{3/2}\mathfrak b_R^{-1/2+\eta/2}\) |
| \(\operatorname{TV}(\overline P_M,P_M)\) | \((\log\mathfrak b_R)^{3/4}\mathfrak b_R^{-1/4+\eta/4}\) |
| \(\operatorname{TV}(P_M^\pm,P_M)\) and \(\operatorname{TV}(P_M^+,P_M^-)\) | \((\log\mathfrak b_R)^{5/8}\mathfrak b_R^{-1/8+\eta/4}\) |
| \(\Theta_M\) and \(I(B;M)\) | \((\log\mathfrak b_R)^{5/4}\mathfrak b_R^{-1/4+\eta/2}\) |

These are BQ16. For completeness, if \(v=C(\log b)^s b^{-a}\) with fixed \(a>0\), then \(v\to0\) and
\(\psi(v)\le C'(\log b)^{s/2+1}b^{-a/2}\).
Apply this with \((s,a)=(1/2,1/2-\eta)\) and \((1,1-\eta)\). The even-energy envelope divided by the odd-energy envelope is \(O((\log b)^{1/4}b^{-1/4})\to0\); hence the odd term controls the stated signed-law and information sums. All exponents remain strictly positive decay exponents because \(\eta<1/2\). This argument never assumes \(q_R\) is bounded below or comparable to its allowed maximum.

The convenient strict-interior condition
\[
x_R=o(\log\mathfrak b_R),\qquad
S_2=o\!\left(L_R^2
       \sqrt{\frac{\log\mathfrak b_R}{\ell_R}}\right)
\tag{BQ17}
\]
gives, by PB16 and the same small-envelope monotonicity,
\[
J_o\le\mathfrak b_R^{-1/4+o(1)},\quad
J_e\le\mathfrak b_R^{-1/2+o(1)},\quad
\operatorname{TV}(\overline P_M,P_M)
 \le\mathfrak b_R^{-1/4+o(1)},
\]
\[
\operatorname{TV}(P_M^\pm,P_M),\quad
\operatorname{TV}(P_M^+,P_M^-)
 \le\mathfrak b_R^{-1/8+o(1)},\qquad
\Theta_M,\ I(B;M)\le\mathfrak b_R^{-1/4+o(1)}.
\tag{BQ18}
\]
Here logarithms are absorbed into \(\mathfrak b_R^{o(1)}\), using \(\mathfrak b_R\to\infty\), not silently into a power of R. In particular when \(\mathfrak b_R\) is only of order \(\log R\), these are logarithmic-in-R rates.

The following rows are conditional parameter interpretations, not proved asymptotics of the actual critical state:

| Actual parameter case, if it holds on SQ | Strict-interior sufficient budget | \(\mathfrak b_R\) order | \(J_o\) and signed-source TV rates from BQ18 |
|---|---|---|---|
| \(L_R\asymp1\) | \(S_2=o(\sqrt{\log R})\) | \(R\) | \(R^{-1/4+o(1)};\ R^{-1/8+o(1)}\) |
| \(L_R\asymp R^\gamma,\ 0<\gamma<1/2\) fixed | \(S_2=o(L_R^2)\) | \(R^{1-2\gamma}\log R\) | \(R^{-(1-2\gamma)/4+o(1)};\ R^{-(1-2\gamma)/8+o(1)}\) |
| \(L_R\asymp\sqrt R\) | \(S_2=o(R\sqrt{\log\log R/\log R})\) | \(\log R\) | \((\log R)^{-1/4+o(1)};\ (\log R)^{-1/8+o(1)}\) |

These are BQ19. More budget can be admitted when the actual L is larger, but the uniform rate expressed solely through its allowed \(\mathfrak b_R\) can then be slower. No tradeoff here proves an actual critical exponent.

## 5. What happens at the formal endpoint coefficient

The general condition BQ8 also makes the logarithmic correction at coefficient \(1/(2C_0)\) explicit. Suppose \(\omega_R\to\infty\) and, at nonzero-budget radii,
\[
0\le x_R\le
 \frac{\log\mathfrak b_R-\log\log\mathfrak b_R-\omega_R}{2C_0},
\tag{BQ20}
\]
with nonnegative right-hand side. For large b the right-hand side is at most \(\log b/(2C_0)\); substituting its exponential part into BQ4 gives
\[
U_o\le \frac{C_1}{\sqrt{2C_0}}e^{-\omega_R/2}\longrightarrow0.
\tag{BQ21}
\]
Thus the complete posterior and every source-law bound above still vanish, even though \(x_R/\log\mathfrak b_R\) can approach \(1/(2C_0)\). For example BQ6 on this last envelope gives
\(J_o\le C(1+\omega_R)e^{-\omega_R/4}\).
The same bound suffices for \(J_e\), since \(U_e\le U_o\) eventually; BQ12–13 then give the corresponding square-root TV and same-order information bounds. The restriction that BQ20 have nonnegative right-hand side is only to describe a nonzero allowed budget; a zero budget always has zero energies.

The correction is a feature of the envelope and cannot be dropped at this coefficient. Indeed, if for a fixed real c one takes the numerical budget parameter
\[
x_R=\frac{\log\mathfrak b_R-\log\log\mathfrak b_R+c}{2C_0},
\]
then direct substitution, with \(q_R^2=x_R/\mathfrak b_R\), yields
\[
U_o^2\longrightarrow \frac{C_1^2}{2C_0}e^c>0.
\tag{BQ22}
\]
At \(x_R=\log\mathfrak b_R/(2C_0)\), it instead equals
\(U_o^2=C_1^2\log\mathfrak b_R/(2C_0)\).
These two calculations are statements about the given numerical upper bound. Neither is a counterexample for the actual model. BQ8, not a bare condition on the determinant exponent alone, is the exact envelope test.

## 6. Complete-output passage, original schedule and remaining limits

No new limit interchange is required. PB was proved by applying the finite NCS theorem, taking the original free-state/fixed-source passage, and then exhausting the copied observers with nonnegative numerator sums. FQP establishes the complete actual output bridge by retaining all magnitudes and exhausting finite sign sets in an \(L^2\) conditional-expectation martingale. The complete original source and plane normalization remain fixed during the fixed-R passage. Those inherited theorems concern the same numerators. This corollary substitutes their already established uniform bounds and only afterward varies R along the unchanged SQ. The fixed-R moment/channel bridge is not itself a claim that QT's spatial input holds at all real radii.

Uniformity over arbitrary ordered height lists, repeated planes, distant heights and all copied sites is inherited from PB and FQP. Conditioning on an original independent height list leaves the same latent/source law and variance. Average the deterministic uniform estimates afterward; there is no extra count-of-planes factor or selection by source marks. All continuous magnitudes remain in M, including during the infinite-sign limit.

The original fixed-strength NDT schedule \(S_2^2=O_\alpha(\log\log R)\) obeys BQ17 for every allowed L. To check the quantifier without imposing a power law, note that \(\ell_R/L_R^4\) is bounded on \(L_R\ge c\). If \(L_R\le R^{1/4}\), then \(\log\mathfrak b_R\ge c\log R\), so
\(S_2^2\ell_R/(L_R^4\log\mathfrak b_R)=o(1)\).
If \(L_R>R^{1/4}\), then \(\ell_R/L_R^4\le C\log R/R\), while \(\log\mathfrak b_R\ge c\log\log R\); the same ratio is at most \(C_\alpha\log R/R=o(1)\). FQP's already proved stronger R-based rates for that original small schedule remain available. BQ18 is a general-budget uniform alternative, not a replacement that revokes a sharper prior rate.

The inherited conditional allocation relation \(0\le J_o-J_e\le\delta\) remains in force; the retained quotient deficit tends to zero under BQ7. This supplies no positive lower bound for the original fourth deficit. M discards the two separate Gaussian sign orientations while keeping their product; bounds on M do not upper-bound information in the raw \((Y,Y')\) record. Nor is the physical quotient channel the original arbitrary normalized WA BSC. PB19–23 already identify why the spin-determinant domain does not pay a fixed-strength WA source-ball experiment. This corollary neither proves WA0's \(Kt^2A\) estimate nor refutes it.

All mechanisms retain their owners: PB's two-dimensional mixed-envelope application is based on peer335 IB's earlier minimum-envelope crossover; NCS owns coefficient-cap summation using DL's Gaussian comparison; PAI, QT and PC own the physical kernel and same-SQ calibration; PTA owns the actual/reference and complete-observer numerator interface; FQP owns the all-moment bridge and source-label consequences. The new content is their general-budget application BQ7–22 with explicit fixed-endpoint exponents and the logarithmic endpoint margin. No proof of non-Gaussian positive amplitude, all-real-mesh uniqueness, full conformal covariance or the original joint problem is claimed. The original goal remains open.

The four complete primary/review sources are bound byte for byte with their freeze records. QT is additionally copied for exact scale context; this task freshly reads QT1–111 only and does not claim a new full ancestor audit. The role/read/execution ledger records the full scopes and the root's explicit confirmation of this scale boundary. There were zero mathematical programs, symbolic checkers, scans or test replays. Only source copying and byte/hash/freeze metadata use Python through uv. No old frozen object or repository file is modified.

