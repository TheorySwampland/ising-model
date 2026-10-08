# A signed first-layer raising bound and the polynomial-tilt boundary

2026-10-08. Ising 3.3.1. Scratch derivation by the early-unit reader.
This note combines the fourth-order signed comparison at fixed commit
96a3713d1d218cd7ff91208f6275fdaed3a4d859 with the raw-flag identities at
8d3a8337624aac39e876634ecfea377698860c4a. It gives a new finite
first-layer bound for signed pair-Ising marginals and, through reciprocal
duality, a near-top-layer bound for fully observed pair models.
It also gives exact finite witnesses against a polynomial-tilt
shortcut. It does not prove a general third-layer, all-pinning, or fifth
regression-correction bound.

## 1. Model, raw flag, and two inherited inputs

Let \(V\) be a finite vertex set. On the same pair graph let \(\kappa\)
be finite real couplings and \(J_e\ge|\kappa_e|\) finite nonnegative
couplings. Both Ising laws have zero external field. Fix a nonempty
observed subset \(B\subseteq V\). All raw spaces below are in the actual
observed marginal \(\nu_\kappa\):
\[
 V_i=\operatorname{span}\{\sigma_S:S\subseteq B,\ |S|\le i\},\qquad
 E_i=V_i\ominus V_{i-1}.
 \tag{SR1}
\]
Write \(P_i\) for the orthogonal projection onto \(E_i\), let
\(M_vf=\sigma_vf\), and define
\[
 C_v=\sum_iP_iM_vP_{i-1},\qquad
 K_{uv}=[C_u^*,C_v],\qquad u,v\in B.
 \tag{SR2}
\]
The zero-field spin flip of the ambient model passes to this marginal.
Consequently its preservation blocks vanish and \(K_{uv}=K_{vu}\) is
self-adjoint. Full support makes the observed Gram
\(G^\kappa=(\mathbb E_\kappa\sigma_i\sigma_j)_{i,j\in B}\) positive
definite. \(G^J\) denotes the observed principal block of the comparison
model's covariance.

The new clock theorem, including repeated labels, supplies
\[
 |\kappa_{4,\kappa}(i,j,u,v)|
 \le D^J_{uv}(i,j),\qquad
 D^J_{uv}(i,j):=-\kappa_{4,J}(i,j,u,v).
 \tag{SR3}
\]
For fixed distinct \(u,v\), the earlier paired-defect contraction gives
\[
 0\preceq D^J_{uv}\preceq 2G^J_{uv}G^J.
 \tag{SR4}
\]
These are principal-block restrictions of ambient statements; hidden
vertices are permitted. Entrywise nonnegativity of \(D^J_{uv}\) is the
zero-field ferromagnetic fourth-sign inequality, and is also contained
in (SR3) with \(\kappa=J\). The PSD assertion in (SR4) has its separate
credited DSS/current-deletion proof. We do not infer it for the signed
model.

The source pins are, respectively, defect-unit
work/signed-energy-product.md, equation (16), and unit 3.3.3
work/paired-defect-contraction.md, Theorem 1, equation (3).
The raw identities used below are RY21 and RY26–RY28 of that unit's
work/raising-reordering-reduction.md.

## 2. First-layer theorem for a signed observed marginal

Assume only on the observed comparison block that
\[
 q=\max_{i\in B}\sum_{\substack{j\in B\\j\ne i}}G^J_{ij}<1.
 \tag{SR5}
\]
No covariance row restriction is imposed on unobserved vertices.
Then for distinct \(u,v\in B\),
\[
 \boxed{\quad
 \|K_{uv}|_{E_1(\nu_\kappa)}\|
 \le c_qG^J_{uv},\qquad
 c_q=1+\frac{2(1+q)}{1-q}=\frac{3+q}{1-q}.
 \quad}
 \tag{SR6}
\]
The conclusion concerns the actual signed marginal and its own
\(L^2\) norm.

First use repeated labels in (SR3):
\[
 \kappa_{4,\kappa}(i,i,i,j)=-2G^\kappa_{ij},\qquad
 \kappa_{4,J}(i,i,i,j)=-2G^J_{ij}.
\]
Thus
\[
 |G^\kappa_{ij}|\le G^J_{ij},\quad
 G^\kappa\succeq(1-q)I,\quad
 G^J\preceq(1+q)I.
 \tag{SR7}
\]
The last two statements follow from the absolute off-diagonal row
bound and \(G_{ii}=1\). They do not assert \(G^\kappa\preceq G^J\).

Every \(h\in E_1(\nu_\kappa)\) is uniquely \(h=a\cdot\sigma\), with
arbitrary real \(a\). Put
\(H^\kappa_{uv}(i,j)=\kappa_{4,\kappa}(i,j,u,v)\).
Entrywise comparison, nonnegativity, and (SR4) give
\[
 \begin{split}
 |a^{\mathsf T}H^\kappa_{uv}a|
 &\le |a|^{\mathsf T}D^J_{uv}|a|\\
 &\le 2G^J_{uv}|a|^{\mathsf T}G^J|a|\\
 &\le2G^J_{uv}\frac{1+q}{1-q}
                 a^{\mathsf T}G^\kappa a.
 \end{split}
 \tag{SR8}
\]
No positive semidefinite assertion about \(H^\kappa_{uv}\) was used.
The RY21 calculation uses full support and spin flip, not
ferromagnetism, so it applies here:
\[
 \langle h,K_{uv}h\rangle_\kappa
 =G^\kappa_{uv}\|h\|_\kappa^2+
              a^{\mathsf T}H^\kappa_{uv}a.
 \tag{SR9}
\]
Equations (SR7)–(SR9), and self-adjointness, prove (SR6).
If \(G^J_{uv}=0\), (SR3) gives a zero cumulant slice and (SR7) gives
\(G^\kappa_{uv}=0\), so the same proof includes this boundary.

More generally, without (SR5), the proof yields
\[
 \|K_{uv}|_{E_1(\nu_\kappa)}\|
 \le G^J_{uv}
 \left(1+\frac{2\|G^J\|_{\mathrm{op}}}
                 {\lambda_{\min}(G^\kappa)}\right).
 \tag{SR10}
\]
This finite condition-number bound is not uniform in a growing system.
In (SR10), \(|G^\kappa_{uv}|\le G^J_{uv}\) still follows from the
repeated-label comparison without a row assumption.

For the mixed-block frame hypothesis RY8, (SR6) gives the actual
first-layer bound \(L_1\le c_q q\). Indeed,
\[
 \sum_{u\ne v}\langle h_u,K_{uv}h_v\rangle
 \le c_q\sum_{u\ne v}G^J_{uv}\|h_u\|\|h_v\|
 \le c_qq\sum_u\|h_u\|^2.
 \tag{SR11}
\]
Also \(L_0\le q\). These estimates hold for the signed law itself;
they are not the stronger old \(L_1\le q\) theorem available for a
ferromagnetic marginal.

There is a fixed-observed-set passage relevant to critical masks.
If finite ambient comparisons obey \(G^J_{ij}\le G^{\mathrm{ref}}_{ij}\)
on a fixed finite \(B\), with the latter observed row at most \(q<1\),
then (SR6) holds uniformly with \(G^{\mathrm{ref}}_{uv}\) on the right.
Along any local weak subsequence of the zero-field signed laws, the
two- and four-spin moments converge. The signed observed Gram retains
its lower bound \(1-q\), so the finite first-layer operator formula
passes to the limit. In particular this applies to finite critical
positive free reference boxes and any fixed observed set whose
infinite critical covariance row is below one, with arbitrary signed
couplings dominated in magnitude by the critical ones. This is an
unpinned first-layer conclusion. It neither exchanges a growing
observed set with an outer-volume limit nor realizes the reciprocal
of the original observation marginal.

## 3. Reciprocal consequence and its scope restriction

Now require \(B=V\), so all vertices of a zero-field pair model are
observed, and put \(n=|V|\). For
\(\nu_\kappa(\sigma)\propto\exp(\sum_e\kappa_e\sigma_e)\), its reciprocal
law is exactly
\[
 \nu_\kappa^\dagger(\sigma)
 =\frac{\nu_\kappa(\sigma)^{-1}}
        {\sum_\tau\nu_\kappa(\tau)^{-1}}
 =\nu_{-\kappa}(\sigma).
 \tag{SR12}
\]
The RY unitary maps \(E_i(\nu_\kappa)\) to
\(E_{n-i}(\nu_{-\kappa})\) and conjugates \(K_{uv}\) to
\(-K_{vu}^\dagger\). Since \(|-\kappa|\le J\), (SR6) therefore gives
\[
 \boxed{\quad
 \|K_{uv}|_{E_{n-1}(\nu_\kappa)}\|
 \le c_qG^J_{uv},\qquad L_{n-1}\le c_qq.
 \quad}
 \tag{SR13}
\]
Here (SR5) is required on the full comparison graph. In particular,
for a fully observed zero-field ferromagnet with \(n=4\) and comparison
row \(q<1\), the third layer has this bound; for \(q\le1/2\), \(c_q\le7\).
This is a genuine new consequence of the signed comparison, but is
not an all-dimension \(E_3\) theorem.

The reciprocal of an observed marginal need not be a pair-Ising law.
Consequently (SR13) does not follow for a many-site critical observation
marginal from its small observed covariance row alone. It would require
an additional signed-pair realization of the reciprocal whose positive
comparison model has the required observed Gram control. Neither such
a realization nor such control is supplied here.

## 4. Exact third-layer witnesses against polynomial tilting

The field-Hessian identity HF6 contains both a weighted moment and the
response of the minimizing lower coefficients. New zero-field
energy-covariance comparisons cannot be applied after silently changing
the measure to \(p^2\nu/\mathbb E p^2\).

For a first exact calibration, take four independent symmetric spins
and \(0<a<1\), and let
\[
 p=\sigma_1\sigma_2\sigma_3+
             a\sigma_1\sigma_2\sigma_4\in E_3.
\]
Then
\[
 \frac{p^2}{\mathbb E p^2}
 =1+c\,\sigma_3\sigma_4,\qquad c=\frac{2a}{1+a^2}.
 \tag{SR14}
\]
The tilted law is itself a pair ferromagnet with a new interaction
\(\operatorname{arctanh}(c)\) between 3 and 4. The original comparison
couplings are all zero and do not dominate this new interaction.
Moreover, the original raw operators have \(K_{34}=0\). Explicitly,
\[
 \mathbb E[p^2\sigma_3\sigma_4]=2a,\qquad
 C_3^*p=\sigma_1\sigma_2,\qquad
 C_4^*p=a\sigma_1\sigma_2,
\]
so HF6 subtracts exactly \(2a\) and gives \(F_{34}(0)=0\).
Retaining only the tilted covariance loses the exact cancellation.

A second witness shows that the tilted law can leave the pair class
altogether. Take five independent symmetric spins and
\[
 p=\sigma_1\sigma_2\sigma_3+
                 a\sigma_1\sigma_4\sigma_5\in E_3.
\]
Writing \(\mu_p=p^2\nu/\mathbb E p^2\), one has
\[
 \frac{d\mu_p}{d\nu}=1+c\,\sigma_2\sigma_3\sigma_4\sigma_5,\qquad
 \operatorname{Cov}_{\mu_p}(\sigma_2\sigma_3,\sigma_4\sigma_5)=c>0.
 \tag{SR15}
\]
The tilted law has full support and all its off-diagonal two-point
correlations vanish. Its log-density is a constant plus
\(\operatorname{arctanh}(c)\sigma_2\sigma_3\sigma_4\sigma_5\), so by the
unique Fourier expansion on the discrete cube it is not a pair-Ising
law on these five vertices. Applying the signed energy theorem with
the original positive comparison graph \(J=0\) would incorrectly give
\(c\le0\), because both crossing products in that theorem vanish.
This is an exact failure of that proposed change-of-measure argument,
already for an actual original independent ferromagnet with row zero.
It does not exclude representations with additional signed hidden
variables and a different, uncontrolled comparison graph.

Both witnesses concern the invalid intermediate comparison, not a
counterexample to an actual raising bound: for independent spins
\[
 C_v\sigma_S=\mathbf1_{\{v\notin S\}}\sigma_{S\cup\{v\}},
 \qquad
 C_v^*\sigma_S=\mathbf1_{\{v\in S\}}\sigma_{S\setminus\{v\}},
\]
so \(K_{uv}=0\) for \(u\ne v\) on every layer.

## 5. Pins, the fifth correction, and what remains unproved

Pinning a zero-field pair ferromagnet produces fields on the remaining
vertices, usually breaks spin flip, and leaves nonzero preservation
blocks. The HF normalized Hessian is then
\[
 N_{uv}=
 \left\langle p,\left\{
 K_{uv}+(B_u-m_uI)(B_v-m_vI)-G_h(u,v)I
 \right\}p\right\rangle .
 \tag{SR16}
\]
Neither (SR9) nor a spin-flip simplification of this formula can be
inserted unchanged. Even the fourth sign in a field fails: a single
spin of mean \(m\) has
\[
 -\kappa_4(\sigma)=2(1-m^2)(1-3m^2),
 \tag{SR17}
\]
which is negative when \(m^2>1/3\). Such a law is obtained by pinning
one endpoint of an ordinary ferromagnetic edge to \(+1\).

The zero-field ghost representation does not fix the degree
issue. With fields \(h_i\), introduce \(\tau_0\) and pair couplings
\(h_i\tau_0\tau_i\), and represent the physical spin as
\(\sigma_i=\tau_0\tau_i\). A physical spin monomial on \(S\) becomes
\(\tau_0^{|S|}\tau_S\), so the raw flags and their multiplication blocks
are not the raw flags of the \(\tau_i\) variables used in (SR1).
A physical third-degree odd polynomial lifts to degree four. The
ghost also changes the comparison graph. A new flagged estimate would
be needed.

For FS/CJ, return to the original zero-field ferromagnetic law and an
odd square-integrable target \(X\), with the complete observed spaces
on \(B\). The unresolved correction is precisely
\[
 h_{5,B}=H_{35}^{\mathsf T}S_3^{-1}r_3,\qquad
 \|h_{5,B}\|_2^2\le
 \left\|S_3^{-1/2}H_{35}\right\|_{\mathrm{op}}^2
                  \|P_{E_3}X\|_2^2 .
 \tag{SR18}
\]
Here \(H_{35}\) is the complete cubic/fifth cross Gram after complete
linear regression in the original law. FS gives
\(H_{35}=K_{35}-L_3^{\mathsf T}G_B^{-1}L_5\); the unregressed
Appell cross Gram contains eighth cumulants, sixth-times-second terms,
fourth-times-fourth terms, and fourth-times-two-pair terms.
Pointwise fourth comparison is not an estimate of all these terms or
their projection cancellations.

The present positive theorem controls \(E_1\) for signed observed
marginals and \(E_{n-1}\) only where reciprocity preserves a pair
representation. It supplies neither a uniform all-pinning
\(L_3\), nor (SR18) with a coefficient independent of \(|B|\).
The particular \(n=4\), \(E_3\) corollary has no five-site feature at all.
Thus it cannot remove the \(M^2\) in the established CJ bound
\[
 \|h_{5,B}\|_2^2
 \le\left\{\frac{63}{4}(1+q)^5+25(1+q)^3q\right\}M^2\Delta_B.
 \tag{SR19}
\]
The \(M^2\) cost is not proved necessary. The independent-spin examples
above have zero correction, so they would be especially unsuitable as
purported lower bounds on that cost.

## 6. Provenance and reading boundary

The clock author and its complete review were previously read in full
and their finite clock algebra independently reconstructed in the fixed
96 intake; the present task reread the theorem and fourth-order
consequence. The RY, HF and paired-defect authors were read in full for
this task. The CJ author was read in full, and the relevant FS
definitions and correction sections were read back; the author of this
note also authored FS. This is therefore an author derivation, not an
independent review of FS or of the present note.

Exact source paths, commits and byte identities are in the adjacent
JSON. The inherited DSS/current-deletion input retains its existing
primary-source audit; no new primary-source audit, numerical
enumeration, critical limit, or current-law replacement is asserted.
The original positive non-Gaussian amplitude and O1–O5 remain open.
