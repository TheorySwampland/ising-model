# Independent review of the sharp eighth-cumulant relative energy

**Unit:** Ising 3.3.5. **Development reviewed:** 55. **Date:** 2026-10-11 UTC.
**Reviewer:** /root/cjn8_independent_review.
**Verdict:** **CONDITIONAL ALGEBRA PASS**, with H4Mon and H6Mon retained exactly as stated in the frozen main. No repair of the CJN proof chain, unconditional adoption of either monotonicity premise, or solution of the original conformal-limit problem is certified.

The reviewer read the entire frozen main and its entire source record, checked the finite tensor argument by hand, and found no mathematical revision required within the stated conditional scope. This is one complete nonauthor review of the new conditional package. The zero-field fourth operator frames separately pass without H4Mon or H6Mon. The original research target remains **OPEN**.

## 1. Frozen objects and reviewer independence

| Reviewed object | UTF8 bytes | LF / CR | SHA256 | Git blob identity |
| --- | ---: | ---: | --- | --- |
| [Main](eighth-cumulant-relative-energy.md) | 31109 | 480 / 0 | 86077b83acc72636c617bf993855e2fd5c57137d007f38defd653451faf1abfa | d0e502a747927894998b090389293c6e9e37f492 |
| [Author source record](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-11-2224/eighth-cumulant-relative-energy-source.json) | 12539 | 162 / 0 | cbab608d15cbbab81999f48abb24cf7d4ba85e642f98de1d14ee1701576b7942 | c1cbeb92d283e94f1c3c0361a65420896174099f |

These identities were measured locally, matched the parent handoff, and were checked again during review. The source record parsed as JSON. The reviewer did not modify either object.

The main's substantive authors are /root and /root/relative_flow_oct11. This reviewer supplied no pre-freeze derivation of the sharp eighth theorem. The reviewer did author the separate [CJN restricted-partition audit](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-11-2224/cjn-restricted-partition-audit.md), which concerns an external auxiliary proposition. That audit authorship is disclosed; it does not make this reviewer an author of the eighth-tensor argument. Root's handcheck of that audit is an author-side check. This review provides no independent vote on the reviewer's own audit.

The new verdict does not retroactively create full independent votes for SE50, RP, DE, FD, EB, FW54, or any other unit. Historical review records retain their historical scope. In particular the earlier SE review does not discharge the newly identified monotonicity-source issue.

## 2. Actual reading and premise boundary

The main was completely read in LF 1–160, 161–320, and 321–480, followed by a complete second read in LF 1–254 and 255–480. The author source record was completely read through LF 162 and read again. No returned body in these main/source readings was truncated.

The exact SE50 main, 27784 bytes / 421 LF, and its old independent review, 16903 bytes / 189 LF, had both been completely read by this reviewer in the present assignment. Their new exact-package copies were freshly checked against those same byte identities. The old source/freeze records were not read and receive no clearance here.

The following extra local readings were bounded checks of the interfaces used by the new manuscript:

| Source | Actual displayed LF domain | Use in this review |
| --- | --- | --- |
| [RP](../../work/peer_alb_upstream/root-pair-posterior-budget.md) | 1–200 of 266 | Original marked complete-component law, normalized partitions, zero-field root tensor and Gram normalization. |
| [DE](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md) | 226–255 of 371 | DE20 positive-spectral Gaussian convolution maximum and original-rate finite-domain comparison. |
| FD | 217–248 of 273 | FD22–23 all-real-scale calibration and genuine finite free-domain scope. |

The entire mathematical CJN v2 HTML body was read during the separate source-audit phase. Its printed Theorem 1 supplies the proposed statements of H4Mon and H6Mon, but the restricted auxiliary Proposition 2 obstruction prevents this reviewer from clearing that proof chain. The audit is limited to that auxiliary statement; the unrestricted signed sum in its example is positive. This review does not infer that Theorem 1 is false.

The new proof correctly retains both inputs, with finite zero-field ferromagnetic pair models, repeated physical pins, induced models and zero-coupling endpoints included. The isolated repeated-spin cumulants are handled by their actual identities. Remark 1's unqualified zero-coupling vanishing sentence is not used. The fixed-matching current representation, finite differentiation identities, and original source/rate calibration are the structural inputs checked below; mixed-field monotonicity is not assumed.

## 3. Full source, active coordinates, and Schur comparison

E8-2–8 retain every physical source coefficient, including unobserved sites. Coupling derivatives hold the outside source coefficients and rates fixed. This prevents an extra derivative of a rate normalization from entering the cuts.

If \(F_i=0\), the positive-coupling component of \(i\) has no positive source weight: correlations along a positive-coupling path are strictly positive and different components factor. A cumulant with one source \(X_\eta\), \(0\le\eta\le w\), and any slot in such a component vanishes by multilinearity and independence. A zero-rate slot vanishes by its scaling. Thus restricting the tensor sums to \(I_*\) removes only zero source coordinates; it does not change the observation experiment or remove an unobserved source term.

On \(I_*\), \(f>0\), \(A\ge0\) entrywise, and
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
 \le\alpha\sqrt{q_i}\sum_xG_{ix}w_x=\alpha f_i.
\]
The weighted Schur argument gives \(\rho\le\alpha\). Nonnegative physical fourth and sixth kernels give \(P(f)\le\alpha a\), \(Q(f)\le\alpha H\). Since \(A\) is entrywise nonnegative, iteration gives \(A^mf\le\alpha^mf\) and hence \(P(A^mf)\le\alpha^{m+1}a\). These are comparisons with the original upper source, not new source adaptations.

SE's sixth input is used with its retained H4Mon premise:
\[
 h^2\le(28\alpha^2+36\rho^2)T_0\le64\alpha^2T_0.
\]
No higher-order unconditional sign is silently imported.

## 4. The two fourth frames and auxiliary contractions

The two copies in E8-9 use different valid fixed matchings:
\[
 \sum_{bcd}P_{ibcd}P_{jbcd}
 \le4\sum_{bcd}A_{ib}A_{bd}A_{dc}A_{cj}
 =4(A^4)_{ij}.
\]
This is an entrywise Gram comparison. For a signed input vector, taking its absolute value before the entrywise comparison and then using \(\|A^4\|=\rho^4\) gives \(\|P_{1|3}\|\le2\rho^2\). It does not assert that the displayed entrywise inequality itself is a Loewner inequality.

For the balanced flattening, \(P_{ij,kl}\le2A_{ik}A_{jl}\). Absolute-value input and output vectors, followed by the operator bound for \(A\otimes A\), give \(\|P_{2|2}\|\le2\rho^2\). No PSD property of the balanced \(P\) matrix is needed. Both frame arguments use the zero-field fixed-matching current bound, including zero channels and repetitions; neither needs H4Mon or H6Mon.

E8-13 also checks directly:
\[
 v\le2A^2f\le2\alpha^2f,\qquad
 M_{eg}\le2\sum_{df}A_{df}A_{de}A_{fg}=2(A^3)_{eg},
\]
\[
 \langle v,p\rangle\le2\alpha^2\langle f,p\rangle
 =2\alpha^2\langle P(f),a\rangle\le2\alpha^3T_0,\qquad
 \|p\|^2\le4\rho^4T_0.
\]
There is no covariance trace or observation-count loss.

## 5. The mixed sixth fee

In E8-14–16, cutting \(Q_{abcdef}\) along \((c,f)\) produces exactly eight terms. Four covariance edges remain within one of the two triples of \(a\); their representative reduces to
\[
 \sum_{abcdef}a_{abc}a_{def}A_{ca}P_{fbde}
 =\langle v,p\rangle\le2\alpha^3T_0.
\]
The other four edges cross the triples. The representative with \(A_{fa}P_{cbde}\), using \(P_{cbde}\le2A_{cd}A_{be}\), is twice the quadratic contraction of \(a\) with a permuted \(A^{\otimes3}a\). Its absolute value is at most \(2\rho^3T_0\). Therefore
\[
 I_6\le8(\alpha^3+\rho^3)T_0\le16\alpha^3T_0.
\]
The four/four classification remains a classification of labelled terms when physical labels collide. This pays the specific mixed \(Q\)-with-two-\(a\) contraction, without assuming a pure sixth full-HS estimate.

## 6. Deletion sign and the full eighth sign

The component law in E8-17–20 is the original source-plus-vacuum law. It retains the complete union component of the marked root; the repeated endpoint \(x=k\) does not remove that mark. The normalized partition ratio and zero-extended complement coordinates agree with the SE/RP interface.

For six pins all surviving in \(C^c\), lower every coupling incident to \(C\) to zero while keeping the whole vertex set. H6Mon makes the full sixth cumulant at least its induced-complement value. If one pin is deleted, its complement argument is zero, and the old physical sixth sign supplies the same inequality. In particular, the cumulant of six copies of a deleted spin in the full model is not declared zero. Zero couplings are reached by finite analytic continuity and the appropriate right derivative. No self-loop coupling is introduced.

At zero field, the even derivatives of \(\log R_C^2\) are
\[
 -2B_C,\qquad 2D_C^{(4)},\qquad -2D_C^{(6)}.
\]
In six labelled derivatives of the exponential, the possible even block types are \(6\), \(2+4\), and \(2+2+2\). Their counts are \(1,15,15\), and their coefficients before changing the sign of \(\kappa_8\) are \(-2,-4,-8\). This gives E8-20 with all its positive coefficients. H4Mon and H6Mon, together with the old covariance comparison, make every displayed component entrywise nonnegative.

The same argument works first with a single physical source spin, without using source adaptation. A zero source-to-root correlation is an unnormalized zero current channel. This supplies the physical eighth sign needed for the whole source cube. No individual deletion matrix is asserted PSD.

## 7. The labelled eighth coupling cut

For distinct \(u,v\), differentiate
\[
 \partial_{J_{uv}}\log Z
 =\partial_u\partial_v\log Z+(\partial_u\log Z)(\partial_v\log Z)
\]
in six fixed labelled fields. Zero-field parity leaves twelve \(1+5\) terms and twenty \(3+3\) terms. H6Mon, extended to nonnegative linear observables by multilinearity, yields E8-21's inequality.

If \(u=v\), use \(\partial_u^2\log Z+(\partial_u\log Z)^2=1\); its six labelled derivatives give equality in the same cut. All other repetitions remain ordinary repeated derivatives. Adding a missing pair at zero coupling is allowed by the stated premise and finite analyticity.

With the physical source among the six remaining occurrences, the twelve terms split as two \(fQ\) terms and ten \(AH\) terms. Each of the twenty fourth-products has the source in exactly one factor. Multiplying by \(K\ge0\), summing all seven ordered observation labels and using their symmetry gives exactly
\[
 \|K\|^2\le2T_f+10T_A+20T_P.
\]
There is no missing factorial and no reduction to a repeated diagonal.

## 8. All three weighted recuts

### 8.1. Source-weighted recut

The source is expanded over every physical \(x\) before cutting along \((x,a)\). The source site carries \(w_x\), not an observation rate. The repeated case \(x=a\) uses the equality just checked.

After contraction against \(f_aQ_L\), the first six terms are \(\|Q(f)\|^2\); the next six are \(\langle H,Q(Af)\rangle\). Each is at most \(\alpha^2h^2\). The twenty fourth-products contract first to \(P(f)\), so each is at most \(\alpha I_6\). Thus
\[
 T_f\le12\alpha^2h^2+160\alpha(\alpha^3+\rho^3)T_0
 \le1088\alpha^4T_0.
\]

### 8.2. Covariance-weighted recut

Cut along the same \((a,b)\) that appears in the weight \(A_{ab}\). Both \(fQ\) terms become \(\langle H,Q(Af)\rangle\). In each of the ten \(AH\) terms the two covariance factors meet on a summed index and give \(A^2\) on one slot of \(H\), costing at most \(\rho^2h^2\).

For each of the twenty fourth-products,
\[
 Z_{cdefg}=\sum_{ab}A_{ab}a_{acd}P_{befg}
\]
is the composition of \(A\) on one input slot and \(P_{1|3}\) on that resulting slot. Hence \(\|Z\|\le2\rho^3\sqrt{T_0}\). All twenty contractions against \(H\) have the same bound by labelled symmetry. Therefore
\[
 T_A\le(2\alpha^2+10\rho^2)h^2+40\rho^3h\sqrt{T_0}
 \le1088\alpha^4T_0.
\]

### 8.3. Fourth-weighted recut: every network

Cut along \((d,e)\) inside \(P_{defg}\). The two \(fQ\) terms each cost \(\alpha I_6\).

Of the ten \(AH\) terms, six connect the covariance edge to one of \(a,b,c\). Each again uses \(P_{1|3}\) after \(A\), costing \(2\rho^3h\sqrt{T_0}\). The other four connect it to \(f\) or \(g\). Contracting those two legs of \(P\) gives \(M\le2A^3\). Cutting the remaining \(H\) along the two legs of that same \(A^3\) gives two \(P(A^3f)\) terms and six \(A^4\)-on-one-slot terms:
\[
 \sum_{abceg}a_{abc}H_{abceg}(A^3)_{eg}
 \le(2\alpha^4+6\rho^4)T_0.
\]
Each of the four internal terms therefore costs at most \((4\alpha^4+12\rho^4)T_0\).

The twenty fourth-products have exactly the following networks. The multiplicity includes the choice of which of \(d,e\) belongs to the source factor.

| Number \(r\) selected from \(a,b,c\) | Labelled multiplicity | Verified contraction | Bound for one term |
| ---: | ---: | --- | --- |
| 0 | 2 | \(\sum a_{abc}P_{defg}a_{dfg}P_{eabc}=\|p\|^2\) | \(4\rho^4T_0\) |
| 1 | 12 | \(\sum a_{abc}P_{defg}a_{daf}P_{ebcg}\) is \(\|a_{1\mid2}P_{2\mid2}\|_{\rm HS}^2\) | \(4\rho^4T_0\) |
| 2 | 6 | \(\sum a_{abc}P_{defg}a_{dab}P_{ecfg}=\operatorname{Tr}(RN)\) | \(4\rho^4T_0\) |

For \(r=1\), write the first matrix product as \(\sum_{bc}a_{abc}P_{bceg}\), square it, and rename the second pair of summed indices as \((d,f)\). This gives exactly the displayed network. For \(r=2\), \(R_{cd}=\sum_{ab}a_{abc}a_{abd}\) is PSD with trace \(T_0\), while \(N_{cd}=\sum_{efg}P_{cefg}P_{defg}\) is the genuine one-input Gram matrix, so \(0\preceq N\preceq4\rho^4I\). That Loewner bound concerns this Gram matrix alone.

Combining the two, ten, and twenty terms gives
\[
 T_P\le[32\alpha^4+16\alpha\rho^3+128\rho^4]T_0
       +12\rho^3h\sqrt{T_0}
 \le272\alpha^4T_0.
\]
All three fourth-product networks are needed. Neither frame was substituted for the other.

## 9. Constant, complete source cube, and zero cases

The unsimplified coefficient check gives
\[
 \|K\|^2\le(44\alpha^2+100\rho^2)h^2
 +640\rho^3h\sqrt{T_0}
 +[960\alpha^4+640\alpha\rho^3+2560\rho^4]T_0.
\]
Equivalently, the three simplified fees give
\[
 2\cdot1088+10\cdot1088+20\cdot272=18496=136^2.
\]
These simplifications were checked by hand.

For one spin, the repeated-site identity yields
\(\kappa_8=-2\cdot6\cdot16-20\cdot4=-272\).
With \(a=2wq^{3/2}\), \(K=272wq^{7/2}\), and \(\alpha=\rho=q\), the ratio is \(136^2q^4\). This verifies sharpness for the finite adapted class and supplies the obstruction to a smaller universal constant. It does not assert lattice saturation.

The physical eighth sign and source linearity give \(0\le K_\eta\le K_w\) for every deterministic \(0\le\eta\le w\), with all original rates and the original \(T_0\) retained. This is the full source cube; no adaptation to \(\eta\) is required.

An active coordinate has \(a_{iii}=2q_i^{3/2}F_i>0\), so \(T_0>0\) whenever \(I_*\) is nonempty. If \(I_*\) is empty all source tensors vanish. The unnormalized norm proof divides by none of \(T_0,V,q_i,\rho\).

## 10. Original initial Gram law and the coefficients 60 and 240

The old root identity \(a_k=2f_kE_{\mathbb Q_k}B_C\) gives
\[
 T_0=4\sum_k f_k^2 E_{\mathbb Q_k\otimes\mathbb Q_k}g(C,D),
\]
so E8-43 is the unchanged probability law. Both components contain \(k\), and \(B_C(k,k)=B_D(k,k)=q_k\) in the scaled coordinates. Thus \(g(C,D)\ge q_k^2>0\) on every active root.

The first of the 31 nonnegative tensors in E8-20 has square divided by \(T_0\) equal to \(E_{\Pi_0}(d_6/g)\). For a fixed \(2+4\) placement, its square has coefficient \(16f_k^2\) and inner product \(g\,d_4\); this is \(4E_{\Pi_0}d_4\) after normalization. For a fixed three-pair placement, the coefficient is \(64f_k^2\) and the inner product is \(g^3\); this is \(16E_{\Pi_0}g^2\).

There are fifteen placements of each latter type. Entrywise nonnegativity makes the squared norm of their sum at least the sum of all 31 individual squared norms, yielding exactly
\[
 E_{\Pi_0}(d_6/g)+60E_{\Pi_0}d_4+240E_{\Pi_0}g^2
 \le136^2\alpha^4.
\]
The expectation over each original component law is taken before squaring. Neither a rootwise Jensen replacement nor a different posterior component law is used. All statements in this section are finite; no infinite current law is obtained from this calculation.

## 11. Original fixed-real-scale tensor passage

DE20's Gaussian spectral argument gives \(F_{R,i}\le\lambda_R\) at each fixed real \(R\), since a positive covariance spectral measure multiplied by the nonnegative lattice-Gaussian Fourier transform remains positive. Thus \(G*w_R\) has its maximum at zero. Also \(1\le\lambda_R\le W_R<\infty\), and \(\sum_iq_{R,i}<\infty\).

In genuine finite free boxes, domain correlation comparison gives \(F_i^{(n)}\le F_{R,i}\). Consequently the original \(q_{R,i}=w_R(i)/\lambda_R\) satisfy the same \(\alpha=1\) adaptation in every box. The physical source includes every source site in that box, including unobserved ones.

For a fixed observation tuple, the moment-partition formula bounds each fixed-source-site cumulant by a finite order-dependent constant. The summable \(w_R\) therefore controls the whole source tail and permits passage to the full \(X_R\). For fourth squares, \(16W_R^2q_iq_jq_k\) is summable and gives \(T_0^{(n)}\to T_{4,R}\). Fatou applied to the nonnegative, zero-extended eighth squares then gives
\[
 T_{8,R}\le\liminf_n T_{8,R}^{(n)}
 \le136^2T_{4,R}.
\]
The same argument applies to each deterministic \(\eta\le w_R\), retaining the original right side. It needs both monotonicity premises for the finite models used in the passage.

This checks the complete ordered infinite tensor at each fixed real \(R\), including repeated pins. It does not claim a uniform-in-\(R\) convergence rate, interchange a time derivative with an infinite observation limit, or pass the finite Gram integral to an unconstructed countable component law.

## 12. Final scope and disposition

**Accepted conditionally:** E8-1, E8-39–42, the joint finite Gram fee E8-45, and the fixed-real-scale tensor conclusion E8-47, under the manuscript's explicit H4Mon and H6Mon and the stated finite-model scope. The two fourth operator frames E8-9–11 separately pass without either monotonicity premise.

**Still held:** unconditional adoption of H4Mon and H6Mon from the consulted CJN proof chain. The restricted auxiliary counterexample is not a counterexample to the main monotonicity theorem, and this review makes no claim that a repair is impossible.

**Still unproved by this development:** the original moving-source relative cumulative budget at a prescribed positive strength, the necessary mixed-posterior-field controls, an all-order estimate or Taylor convergence theorem, the macroscopic fourth amplitude, and the complete non-Gaussian conformal scaling-limit conjunction. The author's final limitations are consistent with the actual proof.

No mathematical revision to the frozen main or source is requested. Root may intake this as **one complete nonauthor conditional algebra PASS**, while retaining the external-source hold and the original problem's OPEN status.

All mathematics in this review was checked by hand. Programs were used only for text retrieval, UTF8/line counts, SHA256/Git-blob identities, path existence and JSON metadata. No mathematical program, enumeration, symbolic computation, simulation, numerical experiment or legacy mathematical test was run. The reviewer writes only this new review and its new source record; all author manuscripts, earlier frozen files, other units, instructions and Git references remain unchanged by this review.

