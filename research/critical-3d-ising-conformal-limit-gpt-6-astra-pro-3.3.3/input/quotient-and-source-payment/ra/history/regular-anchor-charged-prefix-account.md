# Regular-anchor source-active NS prefixes: a partial payment and the remaining squared-minor account

Ising 3.3.3. Author: foundation_audit, 2026-10-08 UTC. Scratch continuation after the complete peer334 batch22 intake. This manuscript preserves the original source law, Gaussian source and stopping filtration. It is an author result awaiting a separate complete nonauthor review. No existing unit or frozen object is changed. The original non-Gaussian conformal-limit problem remains open.

The substantive paid statement below is restricted: N22's regular-anchor vacuum budget extends to a queried component whose first-color residual source is either empty or precisely the queried edge's endpoints. Other components may retain arbitrary feasible sources. The general locally charged sector remains unpaid. The rest of this note records the exact original-law quadratic quantity and a target-posterior decomposition explaining why an aggregate source-height estimate alone would not pay it. The one-bond identities and the vacuum-sector mechanism are credited to N13–19, rather than claimed as new mechanisms.

## 1. Laws, filtration and local sources

Start on a finite connected free zero-field Ising graph with uniform finite coupling J>0 and t=tanh J. Retain an arbitrary nonzero nonnegative source w after all edge deletions. Write V=E X_w^2, delta=−kappa_4(X_w)/(2V^2), c=3−2delta. The original NS law mu first samples the ordered physical pair (a,b) with probability w_a w_b G_G(a,b)/V, then independent currents with boundaries (a triangle b, empty). Both parities are queried on the edge selected by the fixed original NS rule. The residual sources S_1,S_2 are updated by symmetric difference with the endpoints of each odd answer. Stop only when both vanish, at tau. Complete integer-current multiplicities are marginalized, not changed.

This is the one-pair specialization of NS4–6 and SP2. A query chosen because one color is charged may create two new residual charges in the other color. In particular neither color may be treated as permanently vacuum, and S_1 need not remain a two-point set. Feasibility means even source parity in every component of the actual remaining graph.

Use precisely N22's two probability laws. P augments mu by an independent ordered target pair (x,y) from the same original pair prior. Q samples the four physical marks with density

\[
 Q_0(a,b,x,y)=\frac{w_aw_bw_xw_y g_G(a\triangle b\triangle x\triangle y)}{cV^2}
 \tag{RA1}
\]

and uses changed first-current boundary a triangle b triangle x triangle y, second boundary empty, but the unchanged nominal NS query policy. Both laws stop normally or just before the first query whose deletion separates x,y. This common stop is T. The four marks, actual parity prefix and stop flags are retained. Q here is N22's complete common-stop probability; it is not IP6's response law conditioned on first separation.

At an original feasible prefix beta_k let H=H_k, S=S_{1,k}, and e=uv be the next queried edge. At a nonbridge let H'=H−e, gamma=G_{H'}(u,v)>0. Call C_e the connected component of H containing e; it is also a component of H'. The regular-anchor condition is gamma>=eta, for one fixed 0<eta<1. It refers to the actual graph after deleting e, not the undeleted lattice.

For a feasible target pair in one H-component put

\[
 r_{xy}=\frac{g_H(S\triangle x\triangle y)}{g_H(S)},\qquad
 p=P(\eta_1(e)=1\mid\beta_k),\qquad
 q_{xy}=Q(\eta_1(e)=1\mid\beta_k,x,y).
 \tag{RA2}
\]

Different-component target pairs have zero shifted partition weight and are omitted; no sourced conditional probability is assigned to them. Repeated x=y have r=1 and q=p. Repeated generating a=b have tau=0. All physical repetitions keep their original weights.

## 2. Exact regular-anchor quadratic account

In finite volume use parity partitions on H' and abbreviate

\[
 A=\mathcal Z_S(H'),\quad B=\mathcal Z_{S\triangle\partial e}(H'),\quad
 A'=\mathcal Z_{S\triangle x\triangle y}(H'),\quad
 B'=\mathcal Z_{S\triangle\partial e\triangle x\triangle y}(H').
\]

They are positive on the nonbridge feasible sector. N7 gives p=tB/(A+tB), q=tB'/(A'+tB'), r=(A'+tB')/(A+tB), and hence

\[
 r(q-p)^2=\frac{t^2(AB'-BA')^2}{(A+tB)^3(A'+tB')}.
 \tag{RA3}
\]

GKS, applied in both source orders, gives gamma<=B/A<=gamma^{-1}, and the same for B'/A'. Thus on the regular sector p,q lie in [epsilon,1−epsilon], where epsilon=t eta/(1+t eta). Put d_eta=epsilon(1−epsilon)=t eta/(1+t eta)^2. The elementary Bernoulli bounds imply

\[
 2(q-p)^2\le D(\operatorname{Ber}q\Vert\operatorname{Ber}p)
 \le (q-p)^2/d_\eta.
 \tag{RA4}
\]

For any predictable condition I_k on the original prefix, define the nonnegative original-law account

\[
 \mathcal J_\eta(I)=\frac1V E_\mu\sum_{k<\tau}
 1_{I_k,\ e_k\text{ nonbridge},\ \gamma_k\ge\eta}
 \sum_{x,y}w_xw_y r_k^{xy}(q_{xy,k}-p_k)^2.
 \tag{RA5}
\]

Exact N1 prefix cancellation, including its factor c, yields

\[
 \frac{2}{c}\mathcal J_\eta(I)
 \le E_Q\sum_{k<T}1_{I_k,\ e_k\text{ nonbridge},\ \gamma_k\ge\eta}
       D(\operatorname{Ber}q_{xy,k}\Vert\operatorname{Ber}p_k)
 \le\frac{\mathcal J_\eta(I)}{c d_\eta}.
 \tag{RA6}
\]

To justify the cancellation, a target pair connected in H_k has never been separated earlier. At a nonbridge it is not separated by the next query either. N1's density r/(c G_G(x,y)) cancels exactly the independent original target prior w_xw_y G_G(x,y)/V. The second-color kernel cancels. Tonelli applies to all nonnegative terms. No target-dependent terminal restriction is inserted into a one-step conditional divergence.

There is still a denominator after multiplying by the genuine prefix probability. If n(beta)=sum of the two exposed parity counts and U=S_{2,k}, one target term in RA5 is

\[
 \frac{w_aw_bw_xw_y t^{n(\beta)+2}\mathcal Z_U(H)}
      {V^2\mathcal Z_0(G)^2}
 \frac{(AB'-BA')^2}{(A+tB)^2(A'+tB')}.
 \tag{RA7}
\]

This uses the exact RHC12 prefix law. The two remaining powers of the original first-source partition and one shifted-source partition cannot be deleted by the first-moment cancellation. Summing over a,b while dropping the set of histories legal for that pair would change the original NS policy.

## 3. Paid queries: the local source is empty or exactly the queried edge

Let L_k mean

\[
 S_{1,k}\cap C_{e_k}\in\{\varnothing,\partial e_k\}.
 \tag{RA8}
\]

Other remaining components may have arbitrary feasible first- and second-color source sets. This is a predictable condition on the actual prefix.

**Partial payment.** On the original critical lattice at every fixed real full-Gaussian width, and in every finite model above,

\[
 E_Q\sum_{k<T}1_{L_k,\ e_k\text{ nonbridge},\ \gamma_k\ge\eta}
 D(\operatorname{Ber}q_{xy,k}\Vert\operatorname{Ber}p_k)
 \le\frac{2t^{-2}}c\log(1/\eta)\,l
 \le\frac{2t^{-2}}c\log(1/\eta)\,\delta,
 \quad l=E_\mu\left(1-\frac{V_{H_\tau}(w)}V\right).
 \tag{RA9}
\]

Here t=tanh beta_c is fixed in the critical statement. More explicitly, write K_0 and K_e for the same Q-average restricted respectively to S_1 intersect C_e empty and S_1 intersect C_e equal to the queried edge's endpoints. Then

\[
 K_0\le\frac2c\log(1/\eta)l\le\frac2c\log(1/\eta)\delta,
 \qquad
 K_e\le\frac{2t^{-2}}c\log(1/\eta)l\le\frac{2t^{-2}}c\log(1/\eta)\delta.
 \tag{RA9a}
\]

The first recovers the N18 constant on a larger componentwise sector. RA9 is the sharper combined accounting obtained without adding these two bounds.

Proof. Factor source correlations over the components of H. A feasible target pair outside C_e has q=p: its insertion changes none of the queried component's parity factors. If x,y are in C_e, all exterior source factors cancel in r,p,q. Thus it is enough to compute inside C_e; the ordinary decrement Delta_k=V_H(w)−V_{H'}(w) is exactly its within-C_e target sum.

Put g=G_{H'}(x,y), h=g_{H'}(x triangle y triangle u triangle v). GKS gives gamma g<=h<=g/gamma, including all coincidences. If the local source is empty, N13–16 apply without change:

\[
 r(q-p)=\frac{G_H(x,y)-g}{1+t\gamma},\qquad q\ge p.
 \tag{RA10}
\]

If instead the local source is precisely uv, the two kernels and response are

\[
 p=\frac{t}{\gamma+t},\qquad q=\frac{tg}{h+tg},\qquad
 r=\frac{h+tg}{\gamma+t},\qquad
 r(p-q)=\frac{1+t\gamma}{(\gamma+t)^2}[G_H(x,y)-g].
 \tag{RA11}
\]

Now p>=q and
0<=logit(p)−logit(q)=log[h/(gamma g)]<=2 log(1/gamma).
The coefficient in RA11 equals
1/[(1+t gamma)G_H(u,v)^2]<=t^{-2}, because G_H(u,v)>=(t).
Use D(q||p)<=D(q||p)+D(p||q)=(p−q)(logit p−logit q), then sum the original nonnegative w_xw_y. Both local-source cases give

\[
 \sum_{x,y}w_xw_y r_{xy}D(q_{xy}\Vert p)
 \le2t^{-2}\log(1/\eta)\,\Delta_k.
 \tag{RA12}
\]

Multiply by the exact prefix density as in RA6. The original pathwise identity sum_{k<tau} Delta_k=V−V_{H_tau}(w), and SP9's unchanged-law l<=delta, prove RA9. The union in RA8 does not require adding two copies of the loss budget: the pointwise bound RA12 holds for each query in that union.

This is a componentwise consequence of N13–19. In particular the edge-source calculation is the inverse-source mechanism of N19 with the source pair fixed at the queried edge, whose undeleted correlation has the lower bound t. It is not a general removal of the inverse residual-source denominator.

## 4. Which original squared-minor estimate remains open

For the regular sector not paid by RA9, the exact remaining condition is

\[
 I_k^*=\{S_{1,k}\cap C_{e_k}\notin\{\varnothing,\partial e_k\}\}.
 \tag{RA13}
\]

A bound sup_R J_eta(I*)<infinity on the stated critical scale family would pay its regular-anchor entropy, by RA6. An O(delta_R) bound would be stronger. Neither is proved here. All nonbridge queries with gamma<eta remain outside RA9 as well. No assertion that either remaining sector is rare under the changed or original source law is made. A surviving three-edge plaquette detour suffices for gamma>=t^3, but does not supply the source condition RA8.

The ordinary deletion budget has no source-inserted denominators, whereas RA7 does. GKS supplies compact conditional probabilities on the regular sector, but that only proves the equivalence RA6. Query clocks have their original weighted scale and do not turn a bounded per-query cost into a scale-independent total. Initial source-prior moments do not control a later likelihood martingale from above. These are exact limitations, not counterexamples to the actual critical estimate. No old finite counterfixture is rerun.

## 5. The missing target-dispersion term

At a nonbridge prefix put R_S=sum_{x,y}w_xw_y r_{xy}=V z and

\[
 \nu_\beta(x,y)=w_xw_y r_{xy}/R_S,\qquad
 \bar q=E_{\nu_\beta}q_{xy}.
 \tag{RA14}
\]

The sum is positive because diagonal targets contribute sum_x w_x^2. This is an actual posterior: under Q, conditional on the generating marks and the surviving target-blind parity prefix at this nonbridge, the target pair has law nu_beta. The target-blind live-prefix submeasure has density z/c relative to the corresponding original mu prefix. This submeasure assertion is not a claim that z/c is a normalized probability martingale; mass can leave at bridge stop flags.

The following two exact mixture identities keep the original target distribution:

\[
 \begin{split}
 \sum_{x,y}w_xw_y r_{xy}(q_{xy}-p)^2
 &=R_S\{(\bar q-p)^2+\operatorname{Var}_{\nu_\beta}(q_{xy})\},\\
 \sum_{x,y}w_xw_y r_{xy}D(\operatorname{Ber}q_{xy}\Vert\operatorname{Ber}p)
 &=R_S\{D(\operatorname{Ber}\bar q\Vert\operatorname{Ber}p)
           +I_{\nu_\beta}((x,y);\eta_1(e))\}.
 \end{split}
 \tag{RA15}
\]

The first is the variance identity; the second follows by expanding the logarithms and adding/subtracting log of the mixture answer probability. The second-color answer is independent of the target given this prefix and carries no extra term. These elementary identities are not a new source-comparison theorem.

In particular Jensen gives a lower bound by the aggregate response contribution, not an upper bound on the full cost. A proof controlling z or the single mixture kernel bar q would still have to bound the nonnegative target-dispersion/information term in RA15.

For completeness, retain every bridge stop flag while hiding the target pair from the output. The ordinary information chain rule under the single genuine Q law shows

\[
 E_Q\sum_{k<T,\ e_k\text{ nonbridge}}
 I_{\nu_{\beta_k}}((x,y);\eta_1(e_k))
 \le H_Q((x,y)\mid(a,b)).
 \tag{RA16}
\]

Indeed a continued bridge has the same forced parity answer for all surviving targets; a separating bridge reveals a target-dependent stop flag, whose conditional information is nonnegative. Nonbridge stop flags are constant at a live prefix. Summing the nonnegative answer and flag informations gives the information of the entire target-blind common-stop output. It is at most the initial conditional target entropy. The generating marks are conditioned on throughout. RA1 gives Q{(x,y)}<=W^2 w_xw_y/(cV^2), where W=sum_z w_z. At fixed Gaussian R this is a finite constant times a summable Gaussian on ordered pairs, which also makes the target entropy finite. Thus the countable information chain rule is legitimate by increasing prefixes. No scale-uniform bound on this entropy, or on the left side of RA16, is proved by this observation. Discarding the flags would give the wrong intermediate posterior.

## 6. A finite-graph comparison with the old height cost

This paragraph is a finite-graph identity only; its unrestricted infinite-time entropy passage is not claimed. Let a_k=L_{1,k}/V be the credited SE/RHC extinction loss and v=V_{H_tau}(w)/V. At a nonbridge, z is a true one-step martingale and its two possible new values satisfy
bar q/p=z_odd/z and (1−bar q)/(1−p)=z_even/z. At a bridge both original colors have forced bits and z_next=z−a. Finite telescoping gives

\[
 E_\mu\sum_{k<\tau,\ e_k\text{ nonbridge}}z_kD(\operatorname{Ber}\bar q_k\Vert\operatorname{Ber}p_k)
 =E[v\log v]-E[z_0\log z_0]
  +E_\mu\sum_{k<\tau,\ e_k\text{ bridge}}
       [z_k\log z_k-(z_k-a_k)\log(z_k-a_k)].
 \tag{RA17}
\]

Here 0 log0=0. Since 0<=v<=1, z log z>=−1/e, EA<=2 for A=sum a, and the bracket is at most a(1+log_+ z), this implies

\[
 E_\mu\sum_{\mathrm{nonbridge}}z_kD(\bar q_k\Vert p_k)
 \le2+1/e+E_\mu\sum_k a_k\log_+z_k.
 \tag{RA18}
\]

The last term is a height-weighted original extinction cost of the same kind left unpaid by RHC7–13. This comparison pays neither it nor RA15's dispersion. RHC's fixed-R no-loss theorem gives L1 control in the query index, not uniform integrability of z log z. An infinite-volume use of RA17 therefore requires its own entropy-tail justification. The nonnegative local identities RA3–16 and the paid RA9 do not rely on that unproved passage.

## 7. Critical passage, provenance and outcome

For RA3–16 first use the already constructed original critical fixed-source laws from NS/SP/SE/KS as adopted in N22. At any finite actual prefix the source sets and deleted edges are finite, correlations factor over the actual remaining components, and all feasible ratios are positive. Every needed connection has a finite path witness. One-bond identities and GKS pass through genuine free outer boxes. At fixed real R the full Gaussian is summable; nonnegative target and query sums use Tonelli. RA12 is majorized by the already paid total ordinary variance decrement. This proves RA9 directly in the actual fixed-R full-Gaussian law without a finite mean query count or scale-uniform source tilt. RA15 is finite or countable probability disintegration in that same law; RA16 uses finite initial target entropy and increasing histories. No infinite partition sum is assigned a value.

The original NS body was read completely to verify the actual policy and source evolution. IP was read completely to distinguish its first-separation-conditioned response law from N22's complete common-stop Q. N22 and its full nonauthor review were completely read in the immediately preceding frozen intake; N22 was reread for this derivation. SP was reread completely, SE through the actual source recurrences and bridge balances, and RHC through its height/prefix mechanism with its existing cycle scope. Exact source identities and bounded read ranges are in the companion ledger. No fresh full primary-paper audit, mathematical program, scan or extra independent-review vote is claimed.

Root requested the actual source-active regular-anchor attempt and received the formulas as progress reports. The local-component and queried-edge-source calculation, the quadratic account and the disintegration above were supplied by foundation_audit. N22, IP, NS, SP, SE and RHC retain their existing authorship. A later check of this whole frozen manuscript must be a separate review; neither its drafting nor the earlier peer intake supplies such a vote.

Outcome: the two local-source classes in RA8 have a genuine O(delta) cost in the actual full-Gaussian NS experiment. The remaining locally charged squared-minor account RA5/RA13, weak anchors, positive non-Gaussian amplitude and all conformal-limit obligations remain open. This attempt does not declare an aggregate-height or finite abstract-variable bound to be the missing critical payment.
