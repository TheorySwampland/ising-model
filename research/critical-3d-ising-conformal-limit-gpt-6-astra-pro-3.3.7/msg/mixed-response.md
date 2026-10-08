# Mixed response handoff

**Unit:** Ising 3.3.7.  
**Batch:** 004.  
**Author:** mixed_response.  
**Status:** root completed an independent mathematical review (PASS); no unproved critical lower bound is asserted.

## File

- Main proof: [mixed-response](../work/mixed-response.md), SHA256 **590c71df8b985acc80e5f1bc19c362cb4da370976462505150851e186cbe9fc0**.
- Exact checker: [mixed_response.py](../check/mixed_response.py), SHA256 **329942d3c33925c162202ba555b42177a086ddf305e2765a9eb601a4e0c25468**.
- Saved output: [mixed_response.json](../check/mixed_response.json), SHA256 **bc3fc671a4972eadcc016a47676dc98a28081aa6551ea8af30b160fd462d0b54**.

The optional exploratory archive is [mixed_response_probe.json](../check/mixed_response_probe.json), SHA256 **37be478d3ee810477f9e098e1a6f37b48539f2939ddc63787797e1ec31812c8d**, with three portable scripts linked inside it. Their original loop and random-draw order are preserved.

Only these new proof/check/archive files and this handoff were written in the research unit. No other unit, index, report, manifest, old manuscript, remote tree or branch was changed. The three required input files were read completely at the start.

Root's mathematical PASS covered the initial manuscript hash 5ba719eff36f97df7eabebaaefa2cffdf606e44768a5ec05dc82fa85ac4299ac. The final manuscript changes only its status, spells out the deterministic interval in Proposition 1, and links the preserved exploratory archive. No displayed mathematical formula or proof step changed.

## Main proposition

For every actual positive variance-one Ising source, including each fixed nonnegative \(\ell^1\) source in the original infinite critical state, define
\[
 m(h,t)=\frac{\langle e^{hY},P_tY\rangle}{Ee^{hY}},
 \quad \rho(t)=\langle Y,P_tY\rangle,\quad p(t)=1-\rho(t).
\]
The initial law carries the dimensionless summable magnetic field \(h a_i\). After preparation the field is removed and \(P_t\) is the original zero-field heat-bath semigroup.

For all \(0<h\le1\), all \(t\ge0\),
\[
 \frac{D}{6(1+h^2/2)}-2\sqrt{p(t)}
 \le \frac{h\rho(t)-m(h,t)}{h^3}
 \le \frac D6+2\sqrt{p(t)}.
\]
Thus the unit-strength finite pulse has
\[
 D/9-2\sqrt p\le\rho-m(1,t)\le D/6+2\sqrt p.
\]
This has no fixed Taylor remainder. Whenever an actual-model scale estimate gives \(p_N(t_N)\to0\), a persistent fourth deficit is quantitatively equivalent to a persistent gap in this finite-pulse observable. Neither gap has been proved here.

### Proof point to review

1. The static part is the direct canonical-product identity
   \[
   [h-Z'(h)/Z(h)]/h^3
    =\frac12\sum_jq_j^2/(1+q_jh^2/2).
   \]
   The inherited zero weights obey \(q_j\le1\), \(D=3\sum q_j^2\).
2. Set \(g_h(y)=\sinh(hy)/Z(h)-hy\). The dynamic difference is
   \[
   h^3[A_h(t)-A_h(0)]
      =\langle g_h(Y),(I-P_t)Y\rangle.
   \]
   Spectral positivity gives \(\|(I-P_t)Y\|_2\le\sqrt p\).
3. The positive power series of \([\sinh(hY)-hY]^2\) is dominated termwise by Gaussian moments. This gives the exact explicit \(c(h)\) in MR29, with \(c(h)\le2\) for \(0<h\le1\). No Gaussian approximation to the source is involved.

## Exact time-chord interface

The strengthened identity is
\[
 E_{\overline{\mathbb Q}}[
       F'(Y^\star)\mathbf1_{\{\mathcal T>t\}}]
 =\langle P_tY,F(Y)\rangle.
\]
The proof first integrates \(s\in[t,T]\) by the closed Dirichlet form, and only then sends \(T\to\infty\). For a fixed source, the derivative of \(F\) is bounded on the deterministic source interval. Absolute domination is
\(\operatorname{Lip}(F)\rho(t)\). This applies to \(F=e^{h\,\cdot}\), since every fixed \(\ell^1\) source is bounded, before taking any growing-source limit.

Consequently
\[
 m(h,t)=\frac h{Z(h)}
       E_{\overline{\mathbb Q}}[e^{hY^\star}\mathbf1_{\{\mathcal T>t\}}],
\]
and the normalized relaxation is exactly the survival function under the positive tilt \(e^{hY^\star}/Ee^{hY^\star}\). The symmetric chord has
\[
 E(Y^\star)^{2k}=EY^{2k+2}/(2k+1)\le(2k-1)!!.
\]
Thus the pulse-clock early probability is at most \(e^{h^2}\sqrt p\).

The tilt is on the chord \(Y^\star\), not the endpoint \(\widetilde Y\). Reversibility of the marked flip is retained under the time restriction. It gives
\[
 K(t)=\langle Y^3-3Y,P_tY\rangle=3I(t)-2b(t),
\]
where \(I(t)=E_{\mathbb Q}[(\widetilde Y^2-1)\mathbf1_{\mathcal T>t}]\) and
\[
 b(t)=E_{\mathbb Q}[a_I^2\mathbf1_{\mathcal T>t}]
 =\sum_i a_i^3\langle\sigma_i,P_tY\rangle
 \le\|a\|_\infty^2\rho(t).
\]
Also \(0\le b(0)-b(t)\le\|a\|_\infty^2p(t)\).

The secondary cubic dictionary is
\[
 |m(h,t)-h\rho(t)-h^3K(t)/6|\le |h|^5
 \quad(|h|\le1),\qquad
 |K(t)+D|\le3\sqrt{2p(t)}.
\]
It is not needed for the stronger fixed-field certificate.

## Space-time obstruction

The equilibrium two-time law \(\mu(\sigma)P_t(\sigma,\tau)\) of the induced three-site cubic path fails the FKG lattice condition for all sufficiently small positive \(t\), for every \(J>0\).

For the four pairs with old center \(+\), new center \(-\), and unchanged leaves \((u,v)\), the leading joint weight is
\[
 \frac{t}{2Z_{\rm spin}\cosh J(u+v)}.
\]
The ratio of aligned to mixed products tends to \(\operatorname{sech}^2(2J)<1\). At \(\tanh J=1/2\) the lattice determinant begins at \(-9t^2/6400\). A fourth-order rational exponential approximation with norm tail bound certifies a negative determinant at \(t=1/100\), with rational interval rendered as
\[
 [-1.3647403224545116,-1.3646954369828865]\times10^{-7}.
\]
This precludes a literal ferromagnetic Ising realization, including finite hidden ferromagnetic marginals in the ordinary coordinate order. It does not preclude weaker association, prove a positive dynamic \(U_4\), or refute \(C(t)\le0\). The same path is already in the approved degree-two \(C(t)\le0\) theorem.

## Validation

The checker was run once with uv. It passed:

- 32 rational chord identities across two weighted graphs, generator order zero through three and chord powers zero, two, four and six;
- 184 reversible endpoint/diagonal checks, including a zero source coefficient;
- one finite-time FKG determinant interval certificate.

The checker imports only the approved finite-model functions from time_response.py. It does not rerun that file's previous certificates or scans.

Stopped exploratory scans are fully separated from the theorem. They sampled the new mixed \(U_4\) tensor and prescribed update-word version, with no positive value at the stated tolerances. A local conditional-variance covariance probe also found no sign violation. Seeds, graph families, counts, parameter distributions and grids are in the JSON; no continuation or default replay is proposed. The actual scripts were copied from their scratch files, with only path portability edits and an optional-use docstring. The archive records original and copied SHA256 hashes, and transcribes the observed final counts and maximum values. Original stdout was observed in tool output but not written to a log file; no byte-for-byte stdout archive is claimed. These numerical absences did not furnish a theorem and were not used by the pulse proof. No scan or default checker was rerun during archival.

## Source

Own approved dependencies:

- semigroup-stein.md, S12–S18 and Section 5;
- zero-spectrum.md, canonical product (3), deficit identity (4), and its fixed-source infinite-state passage;
- response-scales.md, RS1–RS5, for the already approved record-scale application;
- time-response.md, for distinguishing the earlier pointwise covariance question and its degree-two theorem.

New primary-source reads:

- Fortuin–Kasteleyn–Ginibre (1971), Proposition 1, equation (2.1), its proof and distinction from weaker association, and the Section 3 pair-interaction condition. Tool references **turn124view0**, **turn131view0**; [PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf).
- Ruozzi, arXiv:1202.6035v2, Theorem 3.1 and Lemma 3.2, for the four-functions marginal closure. Tool references **turn124view1**, **turn125view0**, **turn125view1**; [PDF](https://arxiv.org/pdf/1202.6035).

Shirai (2010), DOI 10.3792/pjaa.86.33, appeared as a literature warning about dynamic coupling monotonicity from all-plus initialization. Only its abstract/source metadata were inspected; no result from it is used by the proof.

The root's new scale-density theorem can be inserted anywhere the condition \(p_N(t_N)\to0\) is verified. This note deliberately leaves that interface in general form until the scale statement and its review are final.
