# Forest original Gram exponential: additional author checkpoint

2026-10-12 UTC. Sole current author: /root/source_split_review. UNFROZEN / UNREVIEWED. New independent work after frozen DHT and after complete PT intake; no reviewer designated. Do not treat as an adopted theorem.

The earlier forest-original-occupation-checkpoint.md contains the root chain proof. This note records the additional original-Gram and actual-output argument before writing a complete candidate. All mathematics is analytic. The original general cyclic-graph linear-exponential problem remains OPEN.

## Root chain inequality

On a finite forest, source+vacuum parity gives the forced source path and independent off-path edge presence theta_e^2. For fixed endpoint x and labelled visits i_1,...,i_n, the event weight times G_kx is the product theta along [k,x] once and along the other edges of the minimal hull twice. An Euler trail of that doubled hull yields an ordering of the labelled visits whose correlation-chain product dominates this weight. Sum all n! orders.

Thus with Q=diag(q), full F=Gw and qF<=w,
\[
 E_{Q_k} M^n\le n![(GQ)^nF]_k/F_k\le n!,
 \qquad E_{Q_k}e^{\lambda M}\le(1-\lambda)^{-1},\quad0\le\lambda<1.
\]
All physical F_k>0 roots, q_k=0, repeated endpoints, repeated observation labels and source-free blocks remain covered. No cumulant sign premise is needed. Old WPT gives sharp root suprema and failure at lambda>=1; its path is not reconstructed as new.

## An extra fixed pin, and the old forest median matrix

For any physical v in the root tree, the exact one-pin formula is
\[
 Q_k(v\in C)=G_{kv}F_v/F_k.
\]
For every n>=0, apply the (n+1)-visit chain bound with n q-labelled visits and the distinguished fixed occurrence v. Group permutations by the number a of q occurrences preceding v:
\[
 E_{Q_k}[M^n1_{\{v\in C\}}]
 \le\frac{n!}{F_k}\sum_{a+b=n}
 [(GQ)^aG]_{kv}\,[(GQ)^bF]_v.                 \tag{C1}
\]
The extra fixed pin has no q_v factor. Physical coincidences do not merge occurrences.

For any supported connected root component C and i,j in the same tree, v=med(k,i,j) is the projection of k onto [i,j]. The old GL tree formula and connectedness give
\[
 B_C(i,j)=\sqrt{q_iq_j}G_{ij}1_{\{v\in C\}}.
\]
The old TP10 initial median tensor is equivalently
\[
 P_{kij}=2\sqrt{q_kq_iq_j}G_{ij}G_{kv}F_v.
\]
A gate v may have q_v=0; it remains a physical vertex and F_v>0 on a contributing channel.

For any other root ell and any fixed v in [i,j], inclusion
\(\{v\in C_\ell\}\subset\{C_\ell\cap[i,j]\ne\varnothing\}\)
gives the useful comparison
\[
 P_{\ell ij}\ge2\sqrt{q_\ell q_iq_j}G_{ij}G_{\ell v}F_v. \tag{C2}
\]
If ell lies in a source-free/disconnected block, both relevant sides are zero; no undefined Q_ell is used.

## Actual source-tensor moments

Define c_n=2f E_Q[M^nB], with all original k,i,j indices. Combine C1, adaptation \((GQ)^bF\le F\), and C2. The matrix A=sqrtQ G sqrtQ acts only on the tensor's root index. For n>=0:
\[
 0\le c_n\le n!\sum_{a=0}^{n}A^aP
 \quad\hbox{entrywise},\qquad
 \|c_n\|_{\rm HS}\le(n+1)!\|P\|_{\rm HS}.        \tag{C3}
\]
For a=0, the gate identity makes the source comparison exact. For a>=1, expand A^aP and apply C2 at its last root; every original internal rate occurs once. There is no change to F, source weights, q or T0.

Therefore the exact original once-g law gives
\[
 E_{\Pi_0}M_C^nM_D^m
 =\langle c_n,c_m\rangle/T_0
 \le(n+1)!(m+1)! .                            \tag{C4}
\]
Nonnegative series yield, for 0<=lambda,mu<1,
\[
 E_{\Pi_0}e^{\lambda M_C+\mu M_D}
 \le(1-\lambda)^{-2}(1-\mu)^{-2}.              \tag{C5}
\]
The zero-order case c_0=P and E_Pi1=1 is separate and exact. No fixed-root normalized Gram theorem is inferred. Initial M+tau general moments from PT/DHT are neither needed nor re-counted.

## Actual common output via old GL domination

GL18/20 are old forest results: Q weighted by R_C(h)^2 is dominated on every nonnegative inclusion-increasing mark at every real field; g Phi must be separately increasing for the original Gram consequence. For Phi=exp(lambda M_C+mu M_D), this condition holds. Consequently
\[
 E_{\Pi_0}E_{P_t}
 [R_C(h)^2R_D(h)^2 e^{\lambda M_C+\mu M_D}]
 \le(1-\lambda)^{-2}(1-\mu)^{-2},             \tag{C6}
\]
for every finite t>=0 on the same original observation space, uniformly over finite adapted forests. This is a new weighted positive-linear-mass consequence of old GL; old GL's L<=1 and TP's actual fourth-tensor bound remain prior.

GL3 retains the essential discount:
\[
 R_C(h(t,y))=e^{-tM_C/2}\,p^0_{C,t}(y)/p_t(y).
\]
Thus with 0<=t+lambda<1 and 0<=t+mu<1,
\[
 E_{\Pi_0}\int
 e^{\lambda M_C+\mu M_D}
 \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}\,dy
 \le(1-t-\lambda)^{-2}(1-t-\mu)^{-2}.          \tag{C7}
\]
All deleted coordinates remain pure-noise coordinates in the common output space. The denominator power is -3, not a substituted independent-output law. At lambda=mu=0 this is a fixed positive raw-density window 0<=t<1. No sharpness or t=1 failure claim for the Gram law is made.

The subprobability measure Pi0 P_t R_C^2R_D^2 has exponential tails for W=M_C+M_D and all fixed-power UI, uniformly over the forest class and all finite times, by C6. This is actual likelihood-weighted UI, beyond merely initial Pi moments. It does not alone control the signed moving Hessian divided by g, and does not extend to cyclic graphs or the original cubic lattice.

## A rejected proof shortcut

An earlier attempted conditional representation correctly changes the endpoint weights after conditioning v in C to w_x G_vx/F_v, but the proposed inequality M_C<=M_{C_v}+q([k,v]) is false in general: forcing the path [k,v] in an entire bond configuration can also expose off-path clusters attached to newly reached path vertices. That shortcut is discarded. C1-C3 above instead keep every labelled visit and the full source-chain sums; they do not use the failed mass inequality or assume independent newly exposed pieces under conditioning.

## Source status and isolation

Fresh complete GL main reading in this continuation:1-180,181-330. Earlier in the same post-DHT phase it was also read1-220,221-330; full review was read separately. Fresh full TP main:1-210,211-to-end; it supplies exact prior median/path-source statements and all-real tree regression, not a new all-order current budget. PT seven-carrier postfreeze intake is already independently frozen and root-adopted; it contains only initial general-graph stretched exponentials, not C5/C6. OT remains a different susceptibility endpoint row.

This checkpoint is not sent to a prospective reviewer during formation. The parent has received only the forest-scope status, not these formulas or proof. A complete candidate must spell out the original support/current contract, Euler-trail selection, fixed-pin factor, zero cases, root-index operator argument, all-real GL proof attribution, actual density identity, nonnegative summation and UI, then receive whole self-reading and a new freeze before any review designation.

