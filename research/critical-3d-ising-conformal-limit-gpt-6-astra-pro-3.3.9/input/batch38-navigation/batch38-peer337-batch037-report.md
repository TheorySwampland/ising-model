# Batch 037 — Renormalized wired boundary rates

Unit **Ising 3.3.7**. Scientific report dated **2026-10-13 UTC**.
Mathematical contributors: **/root** and **/root/peer032**.
One complete new independent noncontributor review: **/root/audit033**, **PASS**, no required mathematical revision.
The original three-dimensional critical nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. What this batch proves

The new object is [Renormalized wired boundary rates from field and susceptibility powers](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/renormalized-wired-boundary-rate.md), RWB1–37. It gives a conditional interface for the original physical Ising model:
\[
 M(u)\le C_m u^e,\qquad
 \chi(\beta_c-\delta)\le C_\chi\delta^{-s}
 \quad\Longrightarrow\quad
 m^+_{\Omega_R,\beta_c,0}(0)\le C R^{-p},
 \qquad p=\frac{e}{s(1-e)}.
\]
Here \(0<e<1\), \(s>0\), the first two inequalities hold near their indicated critical endpoints, and the conclusion holds for **every real \(R\ge1\)**. No Gaussian hypothesis enters this theorem.

Applying the interface to the powers already obtained conditionally in CWR021 yields
\[
 m^+_{\Omega_R,\beta_c,0}(0)
 \le C_\Delta R^{-p_\Delta},
 \qquad
 p_\Delta=\frac{14\Delta-9}{2(3-2\Delta)},
 \qquad \frac9{14}<\Delta<\frac34.
\]
The application assumes original H2, or directly its lattice envelope. It improves the old conditional wired power and removes its logarithmic loss. It does not prove H2 or place the actual exponent in this strict interval.

The proof uses the finite-boundary comparison and temperature/field interpolation of van Engelenburg–Garban–Panis–Severo, with a separately proved shell estimate and explicit general-exponent induction. Their high-dimensional correlation-length and one-arm estimates are not three-dimensional premises. This attribution is part of the result.

## 2. Physical law, field convention and hypotheses

Every original nearest-neighbor edge of \(\mathbb Z^3\) has exponent coefficient \(\beta\). For a finite volume \(\Lambda\), nonnegative edge vector \(J\), uniform field \(u\), and free or plus boundary \(\tau\), the exponent is
\[
 \sum_{\substack{xy\in E\\x,y\in\Lambda}}J_{xy}\sigma_x\sigma_y
 +\sum_{\substack{x\in\Lambda,y\notin\Lambda\\x\sim y}}
       J_{xy}\sigma_x\tau_y
 +u\sum_{x\in\Lambda}\sigma_x.
\]
Each unordered internal edge is counted once. The field \(u\) is dimensionless: a convention with physical field \(h\) has \(u=\beta h\). Differentiation with respect to \(u\) has no extra factor of \(\beta\).

Write \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\),
\(M_R^+(u)=\langle\sigma_0\rangle^+_{\Omega_R,\beta_c,u}\),
\(a_R=M_R^+(0)\), and
\(M(u)=\langle\sigma_0\rangle^{\mathrm f}_{\beta_c,u}\).
The zero-field original critical state is the one already fixed in this unit.
For the actual subcritical free state, let
\[
 G_\beta(x)=\langle\sigma_0\sigma_x\rangle^{\mathrm f}_{\beta,0},
 \qquad \chi(\beta)=\sum_xG_\beta(x).
\]

The general theorem assumes finite positive constants \(C_m,C_\chi,u_0,\delta_0\) for which
\[
 M(u)\le C_m u^e\ (0<u\le u_0),\qquad
 \chi(\beta_c-\delta)\le C_\chi\delta^{-s}\ (0<\delta\le\delta_0).
\]
Reducing \(\delta_0\) to at most \(\beta_c/2\) is harmless. These are assumptions about the actual original laws, rather than consequences of GKS alone.

No folded \(2\beta_c\) graph, selected current, obstacle prior, source renormalization, independent FK replacement or changed boundary state occurs in this theorem.

## 3. The finite comparison and the shell estimate

For \(S\ni0\), use the EGPS convention
\[
 \varphi_\beta(S)=
 \beta\sum_{\substack{x\in S,y\notin S\\x\sim y}}
       \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{S,\beta,0}.
\]
Its coefficient is **\(\beta\)**. It is not the \(\tanh\beta\) convention in the separate DCT sharpness criterion used within CWR.

The adopted interior instance of EGPS Lemma 2.10/Lemma 5.10 is the following. If \(S\subseteq\Omega_{m-1}\), all edges internal to \(\Omega_m\) have coefficient \(\beta>0\), other edges have nonnegative coefficients, and \(\Lambda\supseteq\Omega_{2m}\), then
\[
 0\le
 \langle\sigma_0\rangle^+_{\Lambda,J,u}
 -\langle\sigma_0\rangle^{\mathrm f}_{\Lambda,J,u}
 \le
 \varphi_\beta(S)
 \max_{y\in\partial^{\rm ext}S}
       \langle\sigma_y\rangle^+_{\Lambda,J,u}.
\]
The absorbed plus-boundary field is the actual
\(b_x=\sum_{y\notin\Lambda,y\sim x}J_{xy}\).
Every first-exit edge from this particular \(S\) lies within \(\Omega_m\), so its coefficient really is \(\beta\).

The finite backbone argument splits each ghost edge into its original field and the nonnegative boundary increment. A backbone reaching that increment must leave \(S\). Its first-exit edge contributes at most its actual coefficient; deletion and concatenation bound the prefix by the free zero-field correlation on \(S\), and the remaining sum by the finite plus magnetization at the exit vertex. This gives the displayed product with its original partition normalization. It does not replace FK by independent edges.

For an integer \(m\ge1\), nonnegativity and free-volume monotonicity give
\[
 \sum_{j=0}^{m-1}\varphi_\beta(\Omega_j)
 \le6\beta\sum_{|x|_\infty\le m-1}G_\beta(x)
 \le6\beta\chi(\beta).
\]
A fixed vertex can be an inside endpoint of an outgoing cube edge only for \(j=|x|_\infty\), with at most six outgoing edges there. The origin and the radius-zero cube are included.

Thus, for even \(n\), if \(12\beta_c\chi(\beta)/n\le\vartheta\), some \(S=\Omega_j\subseteq\Omega_{n/2-1}\) has \(\varphi_\beta(S)\le\vartheta\). This is the complete small-flux input. It uses the stated subcritical susceptibility bound and has no high-dimensional length premise.

## 4. Constants, interpolation and induction

Set
\[
 p=\frac{e}{s(1-e)},\qquad
 r=\frac1{s(1-e)}=p+\frac1s,\qquad er=p.
\]
Since \(M\le1\), the enlarged constant
\(\overline C_m=\max\{1,C_m,u_0^{-e}\}\)
gives \(M(u)\le\overline C_m u^e\) for every \(u>0\). Initial large fields therefore require no additional asymptotic.

Choose, in order,
\[
 \vartheta=2^{-p-2},\qquad
 D\ge\max\!\left\{1,
   (12\beta_c C_\chi/\vartheta)^{1/s}\right\},
 \qquad K=2^{p+1}\overline C_m.
\]
Choose a finite dyadic \(N_0\ge2\) with \(D N_0^{-1/s}\le\delta_0\), then choose \(A\) so that
\[
 K A^e\ge N_0^p,\qquad
 A^{1-e}\ge\frac{6DK2^p}{2^r-1}.
\]
Both requirements are possible. For each dyadic scale set \(u_n=A n^{-r}\). All \(n\le N_0\) are paid by \(M_n^+(u_n)\le1\). Only for \(n\ge2N_0\) use
\(\delta_n=D n^{-1/s}\) and \(\beta_n=\beta_c-\delta_n\).
They then lie in the stated subcritical range, with \(\beta_n\ge\beta_c/2\).

Suppose the induction bound \(M_m^+(u_m)\le K A^e m^{-p}\) is known for \(m=n/2\). Interpolate the coefficients of edges internal to \(\Omega_m\) from \(\beta_n\) to \(\beta_c\), while decreasing the uniform field from \(u_m\) to \(u_n\). Other bonds stay at \(\beta_c\). The outer plus field is fixed at \(\beta_c\deg_{\Omega_n^c}(x)\); no derivative of it is omitted.

Let \(\Gamma_{0x}\) denote the covariance in this finite interpolated plus law. GKS gives \(\Gamma_{0x}\ge0\), and finite GHS gives, also for repeated spin labels,
\[
 \operatorname{Cov}(\sigma_0,\sigma_x\sigma_y)
 \le \Gamma_{0x}m_y+\Gamma_{0y}m_x.
\]
For \(x\in\Omega_m\), the translated cube \(x+\Omega_m\) lies inside \(\Omega_n\). Field/bond monotonicity and the plus-domain comparison bound \(m_x\) by \(M_m^+(u_m)\).

The derivative consequently obeys
\[
 \frac{d}{dt}\langle\sigma_0\rangle_t
 \le
 \left[6\delta_n M_m^+(u_m)-(u_m-u_n)\right]
       \sum_{x\in\Omega_m}\Gamma_{0x}
 \le0.
\]
The negative field derivative initially sums over the full outer volume; only its nonpositive outside-inner contribution is discarded. Degree six counts incidences of the actually varied unordered edges.

The last sign follows from
\[
 \frac{u_m-u_n}{\delta_n}
   =\frac{A(2^r-1)}D n^{-p},
 \qquad
 6M_m^+(u_m)\le6K A^e2^p n^{-p},
\]
and the chosen lower bound on \(A^{1-e}\).

Decompose the critical plus magnetization at \(u_n\) into the interpolation difference, the inhomogeneous plus/free difference at \(u_m\), and the remaining finite free magnetization. The first is nonpositive. The shell-selected interior set bounds the second by \(\vartheta M_m^+(u_m)\). The third is at most \(M(u_m)\), after increasing bonds and taking the free exhaustion at this fixed positive field.

It follows that
\[
 M_n^+(u_n)
 \le 2^p(\vartheta K+\overline C_m)A^e n^{-p}
 =\frac34K A^e n^{-p}.
\]
Because \(2^p\vartheta=1/4\), this contraction works for every finite \(p>0\), with no hidden restriction \(p<2\).

Finally, for real \(R\ge1\), choose dyadic \(n\le R<2n\). Plus-domain monotonicity and field monotonicity give
\(a_R\le M_n^+(u_n)\le2^p K A^eR^{-p}\).
All constants are fixed before the scale is sent to infinity. The finite comparison, finite interpolation and fixed-field free exhaustion retain their indicated order.

## 5. The H2/CWR application and the remaining amplitude cost

At the original fixed normalization \(c>0\), H2 concerns
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \qquad
 \mu[\Phi_a(f)\Phi_a(g)]\longrightarrow
 Q(f,g)=\iint f(u)g(v)|u-v|^{-2\Delta}\,du\,dv
\]
for every real Schwartz pair and all real meshes \(a\downarrow0\). The stated original range is \(1/2<\Delta<1\). This report does not replace H2 by convergence on a chosen subsequence.

BS7–8/BS16 already convert this H2 into the original lattice envelope
\(G(x)\le C(1+|x|)^{-2\Delta}\).
For the strict subrange \(9/14<\Delta<3/4\), CWR021 Sections 4–5 then supply
\[
 s_\Delta=\frac{3-2\Delta}{2\Delta},
 \qquad
 e_\Delta=\frac{14\Delta-9}{18\Delta-9}.
\]
The reverse-integrated subcritical AF inequality, critical susceptibility divergence and the AF field criterion are paid in that existing CWR chain. They are not new high-dimensional inputs or unproved sign reversals inserted into this batch. One may instead assume the lattice envelope directly.

Substitution gives
\[
 p_\Delta=\frac{14\Delta-9}{2(3-2\Delta)},\qquad
 r_\Delta=\frac{18\Delta-9}{2(3-2\Delta)},\qquad
 0<p_\Delta<\frac12<\Delta.
\]
The old CWR bound was \(a_R\le C(\log R/R)^{e_\Delta/2}\). Here
\[
 \frac{p_\Delta}{e_\Delta/2}
 =\frac{18\Delta-9}{3-2\Delta}>1.
\]
Neither endpoint of the strict application interval is included. In particular this calculation supplies no positive wired exponent for \(\Delta\le9/14\).

For any application whose error has already been bounded by \(A_a a_{R(a)}\), the new sufficient bound is
\[
 A_a a_{R(a)}\le C A_a R(a)^{-p_\Delta}.
\]
If \(A_a=O(a^{-\Delta})\) and \(R(a)\ge a^{-b}\), this is \(O(a^{bp_\Delta-\Delta})\), which vanishes when \(b>\Delta/p_\Delta>1\). A lattice buffer of order \(a^{-1}\) remains unpaid.

This is substitution into a separately established amplitude estimate. It neither shows that a smaller-buffer error fails nor creates a nontrivial error for the old odd linear observable, whose deterministic-domain canonical free expectation was already identically zero.

## 6. Magnetic pressure: a valid conditional test and its unpaid premise

The original finite-plus GHS estimate keeps its actual nonzero initial mean:
\[
 M(u)\le M_R^+(u)
 \le a_R+
 u\sum_{x\in\Omega_R}
      \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{\Omega_R,\beta_c,0}
 \le a_R+C uR^{3-2\Delta}.
\]
Adding nonnegative fields decreases each covariance by GHS. Removing the absorbed plus field for that covariance comparison does not remove the initial mean \(a_R\).

Optimizing with the new wired bound only gives
\[
 M(u)\le C u^{p_\Delta/(3-2\Delta+p_\Delta)},\qquad
 \frac{p_\Delta}{3-2\Delta+p_\Delta}<e_\Delta.
\]
This feedback is weaker than the existing field power; it is not a bootstrap improvement.

The additional useful field hypothesis would be
\[
 M(u)\le C u^{q_*},\qquad q_*=\frac{\Delta}{3-\Delta}.
\]
Under that extra hypothesis, fix \(0\ne f\ge0\) smooth and compactly supported and fix \(t>0\). Put \(X_a=\Phi_a(f)\), \(S_a=\{x:f(ax)>0\}\), and \(b_a=c t\|f\|_\infty a^{3-\Delta}\). GKS comparison of nonnegative source fields, followed by integration of the finite log partition ratio, gives
\[
 \log\mu e^{tX_a}
 \le |S_a|\int_0^{b_a}M(v)\,dv
 \le C_f t^{1+q_*}.
\]
Indeed \(|S_a|\le C_fa^{-3}\) and \((3-\Delta)(1+q_*)=3\). Each fixed \(t\) eventually has \(b_a\) in the small-field interval. The source is finite at fixed mesh, so its zero-field free-volume passage is legitimate.

If the coordinate converged in law to a centered Gaussian \(Z\) of variance \(Q(f,f)>0\), Portmanteau for the nonnegative continuous function \(e^{tx}\) would give
\[
 \tfrac12Q(f,f)t^2
 \le\liminf_{a\downarrow0}\log\mu e^{tX_a}
 \le C_f t^{3/(3-\Delta)}.
\]
The same finite \(C_f\) works for every fixed \(t\). Since the right-hand power is below two, large fixed \(t\) would contradict this inequality. This implication needs no additional exponential uniform integrability, growing macroscopic box or plane-conditioning interchange.

The premise has not been proved. In the strict CWR window,
\[
 q_*-e_\Delta
 =\frac{(3-4\Delta)(9-8\Delta)}
        {(3-\Delta)(18\Delta-9)}>0,\qquad
 (3-\Delta)e_\Delta-\Delta<0.
\]
Using the available \(e_\Delta\) leaves a negative mesh power in this pressure upper bound. That failure concerns this sufficient estimate, rather than divergence of the true pressure or a no-go theorem for all possible methods.

## 7. Sources, actual reading and attribution

The full actor-specific ledger is in the [accepted handoff](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/renormalized-wired-boundary-rate.md) and [complete review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-renormalized-wired-boundary-rate.md). The following preserves the boundary between proof inputs, source calibration and reported readings.

- **EGPS:** [arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1), 27 October 2025. Peer032 actually read model 133–173, statements 174–225, general material 427–537, dimension/direction material 640–658, complete Section 3.2.2 at 722–802, and continuous backbone material 1411–1581 including the full adopted comparison proof. These are returned HTML text readings, not pixels or a byte identity for an entire PDF. The finite comparison and interpolation are credited to EGPS; the new shell estimate/general-power implementation and CWR application are the present contribution.
- **CWR021:** [conditional-wired-boundary-rate.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/conditional-wired-boundary-rate.md), blob **097f9a24c9ec119e6b1ad5bd47ffa8e131c5b3ec**, 31,283 B / 389 LF. Peer032 freshly read its whole main in 1–155 / 156–389. The fresh historical-review read was only 1–35; the actor's earlier genuine full author reading remains the actual 1–52 / 53–104 / 105–154 event at 2026-10-12 16:17:09 UTC. The existing acceptance was freshly read at handoff 141–161. None of these historical roles supplies RWB's new review.
- **BS010:** [boundary-screening.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/boundary-screening.md), blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, 28,267 B / 359 LF. Peer032 freshly read 1–180, including the complete needed H2-to-envelope proof through BS16. The unread remainder and old review are not claimed as fresh whole readings.
- **CGN scope calibration:** [arXiv:1205.6612 PDF](https://arxiv.org/pdf/1205.6612), accessed header v4, 17 June 2013. Peer032 actually read returned text 0–389, including finite GHS, Section 2's upper argument and Remark 2.3. Its planar RSW and two-dimensional exponent are not three-dimensional premises. Root separately reported its own 0–221 / 69–568 reading, including GHS193–223 and Section 2 at232–389, followed by the independent clock **00:20:54 UTC**; root did not claim the entire paper.
- **Ancestors and new reviewer:** AF and DCT enter through the specified complete CWR proof and its historical source payments. Audit033's new review records that actor's own actual AF, DCT, EGPS, CGN and BS primary ranges in its Section 2. Those readings are not reassigned to peer032 or root, and they create no new review votes for ancestors.

Root's own additional EGPS v1/v2 readings are separately reported in handoff Section 7. The adopted source is pinned to v1; the later version and its ranges are not byte-identified with v1. No screenshot/pixel claim, entire-paper audit, repository-wide priority assertion or failed-fetch substitute is used.

The separate thermal-score screen, reflection-cavity and partial-parity developments, new peer overlap intake, and later Panis mass screen are not premises or results of RWB037.

## 8. Frozen objects and the completed review process

| Object | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| Main, RWB1–37 | 21,464 / 390 | cee45a63fd50c8211a71ca3392b80b00a7e28c7d | 87c8e76aba44a28aa91ecf3d00b24a940676959093fa3aab34a856ac77c47c0c |
| Sole complete new review | 26,818 / 180 | c0abbfe98060433ce331293189eebc8793990baf | 41e8b5696312c93b89299b3da0cba769a4e1d32d50e5458b83ea125aa8710352 |
| Accepted handoff | 22,785 / 183 | 7b80d1511c2caa5f20165fdc8122cb956303af90 | f624fcbc8932857ef0043b4365fbbefdb85fd86bd68da6a2a0f613a087f81e91 |

The exact pre-review handoff remains the first **167 LF / 19,142 B**, blob **3875ec3cfaabe1983f5bfc42cb5ca0ac55e5ee20**, SHA256 **2c77697503a97c3221a09bf0082de5f288b60a18781af5a08fc76464e21b99e1**. The frozen main's historical “review pending” line and the prefix's pending statements retain their original time; the real completed review and acceptance are recorded separately.

Peer032's final author whole-main reading and metadata preceded the independent clock **00:13:55 UTC**. The whole pre-handoff reading in 1–100 / 101–167 and identity checks preceded **00:16:41 UTC**. Root reported its own whole main 1–200 / 201–390 and pre167 reading, followed by both metadata and the independent clock **00:19:11 UTC**.

Audit033 reviewed the full main and full pre-handoff, all nine main sections, RWB1–37 and every unnumbered proof, and the necessary sources at the stated ranges. The saved eleven-section review was actually read back in 1–95 / 96–180, followed by all three metadata and the independent clock **00:33:50 UTC**. Its verdict is complete **PASS**, with no required mathematical revision and no author revision round.

Root actually read the complete review 1–95 / 96–180, checked the unchanged three identities and obtained the independent clock **00:36:31 UTC**, then accepted the complete scoped PASS as coauthor. Peer032 separately actually read the complete review at those ranges, checked the same identities and obtained **00:37:22 UTC**, then explicitly accepted without reservation.

Only handoff Section 10, LF **168–183**, was appended. Peer032 actually read the entire append, verified the exact original prefix and all three final identities, then obtained the separate clock **00:38:33 UTC**. Audit033 performed the same bounded acceptance/prefix check at **00:38:59 UTC**, and root reported its actual full-append/prefix/identity check at **00:39:22 UTC**. These two checks are actual receipts, not additional mathematical votes.

All times in the preceding process record are **2026-10-13 UTC**. Root and audit033 events are accurately recorded from their messages; they are not relabeled as peer032's own reading. Root's later reading of this report and any batch publication are not pre-recorded here.

All mathematics was by hand. Python use was limited to document text and cryptographic identities through **uv run**. No frozen main/review, peer unit, shared rule, publication object or Forum entry was changed by this report's authoring.

The paid result is a stronger **conditional original wired upper bound**, with the full physical proof and its precise amplitude consequences. A positive normalized deletion-minus-rung-compensation response, the matching magnetic power \(q_*\), the original Gaussian exclusion, original H2 and actual exponent, full-real-mesh fixed-normalization Schwartz scaling, the complete OS requirements and full Möbius covariance remain **OPEN**.
