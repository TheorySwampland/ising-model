# Integer-count caps have a paid error in the original plane fine-count KL

Ising 3.3.1. Author: /root/peer_audit_a. 2026-10-12 UTC.
This is a new author candidate, pending complete independent noncontributor review.
The author also wrote the earlier RL bounded-attempt record. Its earlier independent review is an adopted-input review, not a vote on this successor. Root assigned the original challenger and its boundaries, and received a progress description; it supplied no new formula, proof or repair for this text.

**Result.** The actual bulk integer-cap kernel retained in RL10 can be removed at a uniformly paid cost when its cap is the same integer N as its spatial box. For every spatial cutoff N≥R, the original, unnormalized, within-bin fine-count KL changes by at most a quantity tending to zero faster than every inverse power of R. The reference remains the full unconditioned plane law. This removes the integer-magnitude part of RL's cutoff; it does not bound the spatial/support-source remainder, prove the full fine-count target, or close any O1–O5.

## 1. Original quantities and the statement

Keep the original critical nearest-neighbor free Ising model on Z³, its finite positive edge coupling β=β_c, the original opposite bulk profiles u_R,v_R, and each fixed integer L≥8. Use the exact plane patch Π, source p=1_Π, source normalizers C_uv and V_p, rate a_R, and CB selected-radii convention. Let

\[
 K_\Pi=|\Pi|,\qquad
 q_k=Q_p(M=k),\qquad
 \mu_k=Q_{uv}(M=k,\mathsf D),\qquad
 M=|\mathcal C\cap\Pi|,\quad 1\le k\le K_\Pi .
 \tag{IC1}
\]

Here \(\mathsf D=\{B(\mathcal C)>\varepsilon_*(|\mathcal C|-1)\}\) is the original LB dense-support condition; its degrees are those of the induced cubic graph. The reference q is a probability under the original plane-sourced-plus-vacuum law, including every ordered diagonal mark. The numerator is a positive-contact submeasure, of mass at most one. The zero-contact bulk mass is not added to q.

Let \(\mathcal B_R\) be exactly CB's compact-bin partition and its entire overflow bin. The argument below also works for any fixed partition of this finite count alphabet. Write \(q_B=\sum_{k\in B}q_k\), and for a submeasure α set

\[
 \mathcal R(\alpha)=
 \sum_{B:\alpha_B>0}\sum_{k\in B:\alpha_k>0}
 \alpha_k\log\frac{\alpha_k/\alpha_B}{q_k/q_B}.
 \tag{IC2}
\]

Zero-mass terms mean zero. RL5 supplies q_k>0 for every count. In particular every nonempty bin has q_B>0. The factors α_B are kept: IC2 is not the entropy of a renormalized dense law.

For integers N≥1 and m≥2, put \(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\). Define, in the same original bulk two-current experiment,

\[
 \begin{split}
 F_N&=\{\mathcal C\subset\Lambda_N\},\\
 T_m&=\{n_i(e)\le m\text{ for both }i=1,2
                   \text{ and every }e\in E(\mathcal C)\},\\
 \mu_N^{\rm sp}(k)&=Q_{uv}(M=k,\mathsf D,F_N),\\
 \mu_N^{[m]}(k)&=Q_{uv}(M=k,\mathsf D,F_N,T_m).
 \end{split}
 \tag{IC3}
\]

E(S) denotes all induced internal nearest-neighbor edges. Zero internal counts satisfy the cap. The full zero-count edge boundary of the complete component remains part of both experiments. For m=N≥2, \(\mu_N^{[N]}\) is precisely RL's \(\mu^N\). No cutoff is applied to q.

Define

\[
 \epsilon_m=\min\left\{1,
 \frac{e^\beta}{\cosh\beta-1}\frac{\beta^{m+1}}{(m+1)!}
 \right\},\qquad
 d_N=6(2N+1)^3,\qquad
 \rho_{N,m}=\min\{1,d_N\epsilon_m\}.
 \tag{IC4}
\]

These constants are independent of all source marks and of the outer Gibbs volume. Let
\(c_{\rm ref}=12\beta+\log_+(2/\beta^2)\) and
\(A_{R,L}=c_{\rm ref}K_\Pi+\log V_p\), as in RL5–6.
For \(0\le\rho_{N,m}\le1/2\), the claimed same-reference inequality is

\[
 \boxed{\quad
 \mathcal R(\mu_N^{[m]})-h(\rho_{N,m})
 \le\mathcal R(\mu_N^{\rm sp})
 \le\mathcal R(\mu_N^{[m]})+A_{R,L}\rho_{N,m},
 \quad}
 \tag{IC5}
\]

where \(h(x)=-x\log x-(1-x)\log(1-x)\), with h(0)=h(1)=0.
In particular, for every sufficiently large original radius R at fixed L,

\[
 \boxed{\quad
 \sup_{\substack{N\in\mathbb N\\N\ge\max(2,\lceil R\rceil)}}
 \left|\mathcal R(\mu_N^{[N]})-\mathcal R(\mu_N^{\rm sp})\right|
 \le C_L R^2e^{-R\log R/4}\longrightarrow0 .
 \quad}
 \tag{IC6}
\]

The restriction N≥R concerns the spatial record cutoff, not the outer Gibbs volume. No quantitative spatial-tail estimate is assumed in IC5 or IC6.

## 2. The exact integer-magnitude kernel

Start with a genuine finite free outer graph H containing the relevant sources and collars. For each actual current and edge, record one of the following three states:

\[
 \begin{array}{c|c|c}
 \eta & \text{allowed integer counts}&Z_\eta\\ \hline
 0&\{0\}&1\\
 1&\{1,3,5,\ldots\}&\sinh\beta\\
 2&\{2,4,6,\ldots\}&\cosh\beta-1 .
 \end{array}
 \tag{IC7}
\]

Each current's source boundary depends only on the states η=1.
Whether an edge is occupied by the union depends only on whether its two states are both zero. Thus both source boundaries, the complete union component, its full zero boundary, M and the dense condition are all determined by the two state configurations and the physical marks.

Fix a compatible pair of state configurations and the marked source pair. Since the original weight is the product of \(\beta^{n_i(e)}/n_i(e)!\), the remaining integer magnitudes have exactly the product probability kernel

\[
 \mathsf K_\beta(dn\mid\eta)
 =\prod_{i,e}
 \left[\frac{\beta^{n_i(e)}}{n_i(e)!\,Z_{\eta_i(e)}}
       1_{\{n_i(e)\in\mathrm{class}(\eta_i(e))\}}\right].
 \tag{IC8}
\]

For η=0 the displayed factor is the point mass at zero.
There is no assertion that the states themselves are independent, or that their distribution agrees for bulk and plane sources. Only this conditional magnitude kernel is source independent. Repeated source marks still specify a physical root even when the parity boundary is empty.

This factorization also holds within the connected-spanning internal activity of a fixed complete support S: source constraints and connected spanning support impose only restrictions on the finite state configurations, not on magnitudes inside a state. Fixed exterior vacuum currents and their normalizers do not alter IC8. Summing the original nonnegative marked-source coefficients therefore preserves every ensuing bound.

The three weights in IC7 are old current sums: SR §2, including its exact five-state table, already records them. Neither this elementary compression nor source/current parity is claimed new. No serial refinement, graph change or added physical vertex is performed here.

## 3. A uniform bound for the actual bulk cap probability

For either positive state in IC7,

\[
\Pr_{\mathsf K_\beta}(n>m\mid\eta)
\le\min\left\{1,\frac{1}{\cosh\beta-1}
          \sum_{r\ge m+1}\frac{\beta^r}{r!}\right\}
\le\min\left\{1,\frac{e^\beta}{\cosh\beta-1}
             \frac{\beta^{m+1}}{(m+1)!}\right\}
=\epsilon_m .
 \tag{IC9}
\]

The middle estimate follows from \((m+1+j)!\ge(m+1)!\,j!\), then summing \(\beta^j/j!\). The zero state has no tail. Positive-even states require the denominator coshβ−1; using coshβ here would incorrectly include an absent zero edge.

Let A_uv(S) be the unchanged bulk connected-spanning internal activity of LB22, with all original marked-source coefficients. Let A_uv^[m] (S) impose the two caps in IC3 on those same allocations. Conditional on any compatible finite state configuration, a union bound on the two currents' internal edges gives a cap-failure probability at most \(2|E(S)|\epsilon_m\). This bound survives the original, generally source-dependent, mixture of those configurations. Since \(|E(S)|\le3|S|\), for S⊂Λ_N,

\[
 (1-\rho_{N,m})A_{uv}(S)
 \le A_{uv}^{[m]}(S)\le A_{uv}(S).
 \tag{IC10}
\]

Both sides vanish if the bulk activity is zero. On its positive-activity sector the exact conditional bulk success probability is \(A_{uv}^{[m]}(S)/A_{uv}(S)\), so IC10 controls precisely RL8's kernel. It does not replace that kernel by the plane-source conditional cap probability. The two state priors may differ even though IC8 is common.

## 4. Keep the actual normalizers and pass only fixed quantities

For a finite free H containing the full collar of S, the exact component formulas are

\[
 Q_{uv,H}(\mathcal C=S)=
 \frac{A_{uv}(S)}{C_{uv,H}}\frac{Z_{H\setminus S}^2}{Z_H^2},
 \qquad
 Q_{p,H}(\mathcal C=S)=
 \frac{A_p(S)}{V_{p,H}}\frac{Z_{H\setminus S}^2}{Z_H^2}.
 \tag{IC11}
\]

These are the normalized-spin / vacuum-current conventions of LB22 and RL9. The capped bulk formula replaces only A_uv(S) by A_uv^[m] (S). All external currents remain arbitrary vacuum currents, with the same exterior ratio. The bulk source normalizer C_uv,H and the full ordered plane normalizer V_p,H are not identified or suppressed.

At fixed R,L,N,m there are finitely many S⊂Λ_N. Their internal activities are finite convergent current sums. Apply IC10 termwise in IC11, then take the original free outer-volume limit for these fixed supports and source normalizers. This uses the already adopted complete-component passage; it does not divide infinite partition functions or take an entropy limit of growing outer volumes.

Writing \(L_{uv}(S)=(V_p/C_{uv})A_{uv}(S)/A_p(S)\) on supports meeting the plane, the resulting exact count densities are

\[
 \begin{split}
 \ell_N^{\rm sp}(k)
 &=E_{Q_p}[1_{\mathsf D}1_{\{S\subset\Lambda_N\}}L_{uv}(S)\mid M=k],\\
 \ell_N^{[m]}(k)
 &=E_{Q_p}\!\left[
 1_{\mathsf D}1_{\{S\subset\Lambda_N\}}
 \frac{V_p}{C_{uv}}\frac{A_{uv}^{[m]}(S)}{A_p(S)}
 \,\middle|\,M=k\right],\\
 (1-\rho_{N,m})\mu_N^{\rm sp}(k)
 &\le\mu_N^{[m]}(k)\le\mu_N^{\rm sp}(k).
 \end{split}
 \tag{IC12}
\]

A_p(S)>0 on a connected plane-contact support by the original diagonal-mark even-tree contribution. Zero bulk activities contribute zero. Every conditional expectation in IC12 is under the unchanged unconditioned Q_p. Conditioning on M only displays its density; it does not define a replacement reference.

## 5. Pay the original fine-count entropy cost

The already reviewed every-count floor RL5 and the elementary variance bounds give

\[
 q_k\ge V_p^{-1}e^{-c_{\rm ref}k},\qquad
 K_\Pi\le V_p\le K_\Pi^2,\qquad
 0\le\log(q_B/q_k)\le A_{R,L}=O_L(R^2).
 \tag{IC13}
\]

This is not a new count local limit theorem. It applies to the full unconditioned q, including thin diagonal records, even though the numerator has the dense filter.

Let \(s=\sum_k\mu_N^{\rm sp}(k)\le1\),
\(\zeta=\mu_N^{\rm sp}-\mu_N^{[m]}\), and \(\varepsilon=\sum_k\zeta_k\).
IC12 gives \(0\le\varepsilon\le\rho_{N,m}s\).
The exact submeasure mixture identity from RL11–14, with the same reference in every term, reads

\[
 \mathcal R(\mu_N^{\rm sp})
 =\mathcal R(\mu_N^{[m]})+\mathcal R(\zeta)-\mathcal I,
 \qquad
 0\le\mathcal I\le s\,h(\varepsilon/s).
 \tag{IC14}
\]

For s=0 all quantities are zero. For s>0, I is the sum over bins of the two component-to-mixture relative entropies, with their original bin masses. This is a weighted conditional mutual information, not a renormalization of the claimed numerator.

The nonpositive term \(\sum_{B,k}\zeta_k\log(\zeta_k/\zeta_B)\), together with IC13, gives

\[
 0\le\mathcal R(\zeta)
 \le\sum_{B,k}\zeta_k\log(q_B/q_k)
 \le A_{R,L}\varepsilon\le A_{R,L}\rho_{N,m}.
 \tag{IC15}
\]

For ρ≤1/2, h is increasing on [0,ρ], so \(s h(\varepsilon/s)\le h(\rho)\). Inserting these two bounds in IC14 proves both directions of IC5. In particular no monotonicity of the fine-count KL under numerator restriction is assumed. Every compact bin and the entire overflow bin occurs in IC14–15.

## 6. The diagonal cap has a uniform, already paid error

Put m=N. The elementary factorial bound \(n!\ge(n/e)^n\) gives

\[
 \rho_{N,N}
 \le 6(2N+1)^3
      \frac{e^\beta}{\cosh\beta-1}
      \left(\frac{e\beta}{N+1}\right)^{N+1}
 \le e^{-N\log N/4}
 \quad\text{for all sufficiently large }N.
 \tag{IC16}
\]

For completeness, \(e\beta/(N+1)\le N^{-1/2}\) eventually. The logarithm of the preceding polynomial prefactor is O_β(log N), which is at most \(N\log N/4\) after increasing this fixed threshold. This proves the last inequality without a numerical value of β_c. The factorial bound follows, for example, by integrating the increasing function log x in the sum of log j.

At large R, every N≥ceil R is beyond that threshold and \(\rho_{N,N}\le t_R=e^{-R\log R/4}<1/2\). Since
\(h(t)\le t\log(1/t)+t\), monotonicity yields
\(h(\rho_{N,N})\le t_R(1+R\log R/4)\).
Together with \(A_{R,L}\le C_LR^2\), IC5 proves IC6, uniformly over all such N.

This uniformity does not require an upper bound on N(R,L). Consequently, for any deterministic choice N(R,L)≥max(2,ceil R) inside the already constructed original state and along any stipulated collapse branch \(J_R=\log(1/\delta_R)\to\infty\),

\[
 \mathcal R(\mu_{N(R,L)}^{[N(R,L)]})=o(J_R)
 \quad\Longleftrightarrow\quad
 \mathcal R(\mu_{N(R,L)}^{\rm sp})=o(J_R).
 \tag{IC17}
\]

The stronger assertion here is the absolute o(1) error IC6. RL's qualitative localization equivalence itself is old and is not relabeled as this theorem.

## 7. The exact unpaid remainder, and the original order of limits

The cap-free, spatially restricted remainder is still

\[
 \mathcal N^{\rm sp}_{R,L,N}
 =\sum_B\sum_{k\in B}\mu_N^{\rm sp}(k)
      \log\frac{\ell_N^{\rm sp}(k)}{\ell_N^{\rm sp}(B)},
 \qquad
 \ell_N^{\rm sp}(B)=\mu_N^{\rm sp}(B)/q_B.
 \tag{IC18}
\]

It equals \(\mathcal R(\mu_N^{\rm sp})\). IC12 retains the full actual source-activity ratio A_uv/A_p. Neither its variation inside a count bin nor the spatial support tail \(\mathcal C\not\subset\Lambda_N\) has been bounded by a new quantitative estimate. The selected choice of N that localizes the full μ still uses the earlier qualitative complete-component finiteness and RL's weighted tail allowance.

Thus the integer-magnitude factor in RL10 is no longer an additional asymptotic fee: it has the explicit original-law bound IC6. The nonlocal support and source comparison in IC18 remains. No assertion \(\mathcal N^{\rm sp}_{R,L,N}=o(J_R)\), lower or upper bound resolving it, new original response, or O1–O5 completion follows.

All finite current identities are first proved in original free outer boxes at fixed R,L,N,m with full collars. Their original-state passage is taken first. Only in that state is the deterministic spatial cutoff N selected or allowed to vary with R; IC6 is then an inequality between quantities in the same constructed law. The selected R limit follows at fixed L, and L→infinity remains last. The proof never takes L=L(R), never conditions q on dense or cutoff success, and never substitutes an h-dependent fresh outside FK experiment or a K-deleted reference.

## 8. Actual sources, overlap and execution scope

The accompanying author-source-ledger.json identifies every actual byte string, fixed ref, LF range and source use. CB, C, SM and RG were read in full in this continuation. LB was read in its original-law/activity and fixed-support passage ranges; its distant primary critical-temperature and graph-count ancestry is not re-certified. The earlier RL body (403 LF) and its complete independent review (324 LF) were both reread in full. SR (198 LF) was read in full, but only its exact edge-state sums are adopted here.

SR already sums unbounded current magnitudes inside parity/support classes. RL already keeps the correct bulk cap kernel and proves the reference floor and mixture localization identity. SM keeps the actual count-conditioned source density and exposes the common-support source-move obstruction; RG prevents an invalid count-filtered half-record Gram argument. The new bounded deduction is IC10–IC17: a uniform factorial-tail payment for that actual bulk cap and its transfer to the original unnormalized fine-count KL, independent of the spatial cutoff's eventual growth. No priority claim beyond this bounded source comparison is made.

The completed NG intake was only background location; its different outside law and reference are not mathematical inputs. No unfinished boundary-integration or geometry candidate was read. No numerical program, simulation, count enumeration, CAS, proof checker or received mathematical script was run. Python was used only through uv run --offline for document and source-byte bookkeeping. All new files are confined to this new author scratch directory. Every predecessor, peer unit, old freeze and Forum record remains unmodified. This author text does not assert receipt of an independent review or publication before those events occur.
