# Repeated-slot deletion covariance and the cubic-six bound with two observed sites

Ising 3.3.5, natural research batch 62 candidate, 2026-10-13 UTC.
Short name: **RSC2**, to distinguish this note from earlier reviewer identities.
Mathematical formation: /root/resume_cdf_reception and /root.
This is an author candidate. It has **zero new independent review votes**.
The original three-dimensional critical non-Gaussian conformal full
scaling-limit problem and its actual positive-time budget remain **OPEN**.

## 1. Statements and the unchanged finite experiment

Let the physical graph be finite and loopless, with finite pair couplings
\(J_e\ge0\), zero external field and free boundary conditions. Keep the
original full nonnegative source and observation rates
\[
 X=\sum_x w_x\sigma_x,\qquad w_x\ge0,\qquad
 G_{uv}=E_0(\sigma_u\sigma_v),\qquad F=Gw,\qquad q_v\ge0.
 \tag{RS1}
\]
All rates are finite. The final probability bound assumes the unchanged
adaptation \(q_vF_v\le w_v\). The algebra preceding that bound does not.
No extra spectral cap is imposed on an unobserved or source-free part
of the graph. There is no restriction on the number or topology of
vertices with observation rate zero.

For the original source-plus-vacuum two-current component law \(Q_k\)
of CDF, use the same unweighted deletion matrix and weighted traces:
\[
 T^C=\widetilde G^{\Lambda\setminus C},\qquad
 \beta^C=G-T^C,\qquad A=\sqrt{D_q}G\sqrt{D_q},\qquad
 B_C=\sqrt{D_q}\beta^C\sqrt{D_q},
\]
\[
 M_C=\operatorname{tr}B_C=\sum_{v\in C}q_v,\qquad
 \tau_C=\operatorname{tr}(B_C^2),\qquad J_C=\operatorname{tr}(AB_C^2).
 \tag{RS2}
\]
The notation \(J_C\) is a trace, not an edge coupling. At zero field,
\(0\le T^C_{uv}\le G_{uv}\); \(B_C\) is entrywise nonnegative.
No positive-semidefinite order for \(B_C\) is used.

The first result is an exact nonnegative decomposition for a repeated
source pair. Fix distinct physical sites \(i,j\), put \(r=G_{ij}\), and
let \(D\sim Q_{ii}\). Define
\[
 \mu_k=E_{Q_{ii}}T^D_{kj}=G_{kj}-rG_{ki},\qquad
 L_{ij}(k,x)=G_{kx}E_{Q_{kx}}
       \bigl[(\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}}\bigr],
 \tag{RS3}
\]
with the last expression interpreted as an unnormalized zero term if
\(G_{kx}=0\). Then \(0\le r<1\), \(\mu_k\ge0\), and
\[
 \boxed{\quad
 (1-r^2)\operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})
       =r^2\mu_k\mu_x+L_{ij}(k,x)\ge0.
 \quad}
 \tag{RS4}
\]
This holds for every original pair \(k,x\), including all physical
coincidences with each other and with \(i,j\).

In addition, with \(E=\{j\notin D\}\), the same kernel obeys
\[
 \boxed{\quad
 L_{ij}=(1-r^2)^2
       \operatorname{Cov}_{Q_{ii}(\cdot\mid E)}
                 \bigl((T^D_{kj})_{k\in\Lambda}\bigr).
 \quad}
 \tag{RS5}
\]
Thus \(L_{ij}\) is PSD and entrywise nonnegative. This is a statement
about the pairwise covariances of the displayed same-column deletion
correlations, including after conditioning on \(E\). It does not assert
positive association for all increasing functions of the component law.

The second result concerns an arbitrary original full source \(w\)
and at most two positive observation rates. For every \(F_k>0\),
\[
 \boxed{\quad
 |\{v:q_v>0\}|\le2,\quad qF\le w
 \quad\Longrightarrow\quad
 E_{Q_k}[M_C^3+3M_C\tau_C+2J_C]
       \le \frac{6[(GD_q)^3F]_k}{F_k}\le6.
 \quad}
 \tag{RS6}
\]
The root may be unobserved: \(q_k=0\) is allowed. The entire physical
graph, all original source endpoints, and all unobserved latent vertices
remain in the original current experiment. This gives a general-graph
upper bound for the specified observation class; no sharpness claim
for its bare third moment is made.

## 2. The precise current law and previously proved inputs

Use the normalized finite spin partition \(Z_U(0)\). For an integer
current \(n\), its weight is \(\omega(n)=\prod_eJ_e^{n_e}/n_e!\).
The pair-current component coefficient \(W_{uv}(C)\) sums two internal
currents on \(C\), with parity sources
\((\{u\}\triangle\{v\},\varnothing)\), whose full union is connected
and contains the two physically marked endpoints. Every positive even
current count is retained. In particular the canceled parity source
when \(u=v\) leaves its marked root, and \(W_{uu}(\{u\})=1\).

To avoid division on zero channels, define the raw expectation
\[
 \widehat E_{uv} f
   =\sum_C W_{uv}(C)\frac{Z_{\Lambda\setminus C}(0)^2}{Z_\Lambda(0)^2}
         f(C).
 \tag{RS7}
\]
Its total mass is \(G_{uv}\). If that mass is positive it equals
\(G_{uv}E_{Q_{uv}}f\); if it is zero it is the zero measure.
In particular \(Q_{ii}\) is always a probability, since \(G_{ii}=1\).
For \(F_k>0\), the unchanged full-source mixture is
\[
 F_kE_{Q_k}f=\sum_xw_x\widehat E_{kx}f.
 \tag{RS8}
\]
Zero-extension makes \(T^D_{kj}=0\) whenever \(k\) or \(j\) is deleted,
even when the physical labels coincide.

The only mathematical predecessor package used here is the frozen CDF
main, source, author freeze, complete MM review, and actual coauthor
reception. Its companion source record gives their exact saved identities
and the actual reading boundary. The older RP/OC3 identities retain their
authorship through the explicit CDF statements used below:

1. CDF CF11 gives \(\widehat E_{kx}\mathbf1_{\{v\in C\}}
   =G_{kv}G_{xv}\) and
   \(G_{uv}E_{Q_{uv}}\beta^D_{ab}
   =-\kappa_4(u,v,a,b)/2\), with raw zero-channel interpretation.
2. CDF CF14, specialized to \(a=b=i,c=j\), gives
   \[
   \widehat E_{kx}[\chi_i\chi_j+(\beta^C_{ij})^2]
     =r(G_{kj}G_{xi}+G_{xj}G_{ki}),
   \qquad \chi_v=\mathbf1_{\{v\in C\}}.
   \tag{RS9}
   \]
   The repeated-spin identity is
   \(-\kappa_4(k,i,i,j)/2=G_{ki}G_{ij}\); it keeps all labelled
   multiplicities when further physical labels coincide.
3. CDF CF18, under the same specialization, gives
   \[
   \operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})
      =\widehat E_{kx}(\beta^C_{ij})^2-r^2G_{ki}G_{xi}.
   \tag{RS10}
   \]
4. CDF CF19--CF21 give the general matrix defect and the exact retained
   cubic identity recalled in Sections 5 and 6. Those equalities precede
   adaptation; their fixed-root probability bounds do not precede it.

These identities use the same two original currents, including repeated
marks and raw zero terms. This note introduces no extra vacuum current,
first-hit independence, forest substitution, or sign assumption for a
higher cumulant. CDF's existing independent vote establishes its own
review status and supplies no new RSC2 review vote.

## 3. Exact repeated-slot compensation

First, \(r<1\) for distinct sites is automatic under the finite model.
Every spin configuration has strictly positive Gibbs weight, so
\(\Pr(\sigma_i\ne\sigma_j)>0\) and
\(G_{ij}=1-2\Pr(\sigma_i\ne\sigma_j)<1\).
The zero-field ferromagnetic correlations give \(r\ge0\).
There is no uniform lower bound required for \(1-r^2\).

By CDF CF11 with the repeated marked pair \(i,i\),
\[
 E_{Q_{ii}}\beta^D_{kj}=G_{ik}G_{ij}=rG_{ki}.
\]
Subtract from \(G_{kj}\) to obtain the mean in RS3. Its nonnegativity
also follows directly because \(T^D_{kj}\ge0\) for every \(D\).

For the following calculation fix arbitrary \(k,x\), and abbreviate
\[
 a=G_{ki},\quad b=G_{xi},\quad c=G_{kj},\quad d=G_{xj},\quad
 Q=\widehat E_{kx}(\beta^C_{ij})^2,\quad
 H=\widehat E_{kx}(\chi_i\chi_j),\quad L=L_{ij}(k,x).
\]
Here \(Q\) is a scalar raw moment in this paragraph, not a component
probability law. RS9 says \(Q+H=r(cb+da)\).
The one-point hit identities say
\(\widehat E_{kx}\chi_i=ab\) and
\(\widehat E_{kx}\chi_j=cd\).

On each original component, if \(i\) or \(j\) is deleted then
\(T^C_{ij}=0\) and \(\beta^C_{ij}=r\). If both are retained,
the remaining square is kept exactly. Thus the pointwise identity is
\[
 (\beta^C_{ij})^2
 =r^2(\chi_i+\chi_j-\chi_i\chi_j)
       +(\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}}.
 \tag{RS11}
\]
In particular the last term is nonnegative, even if deleting other
vertices changes the retained \(i,j\) covariance substantially.
No pointwise bound on that change is needed.

Take the raw expectation in RS11 and eliminate \(H\) using RS9:
\[
 Q=r^2(ab+cd-H)+L
   =r^2[ab+cd-r(cb+da)+Q]+L.
\]
Consequently
\[
 (1-r^2)(Q-r^2ab)
   =r^2[cd-r(cb+da)+r^2ab]+L
   =r^2(c-ra)(d-rb)+L.
 \tag{RS12}
\]
Apply RS10 and \(\mu_k=c-ra,\mu_x=d-rb\) to obtain RS4.
The proof never divides by \(G_{kx}\), so a zero channel stays a
raw zero channel throughout this calculation.

All degenerate cases are explicit. If \(i=j\), the random column
\(T^D_{ki}\) vanishes under \(Q_{ii}\); its covariance is zero and
RS4 is not formed with a zero denominator. If \(i\ne j\) and
\(r=0\), then \(0\le T^C_{ij}\le G_{ij}=0\), so \(L_{ij}=0\)
and RS4 gives zero covariance. The cases \(k=x\), \(k=i\),
\(x=i\), \(k=j\), or \(x=j\) use the same identities with their
physical marks retained. For example a row with \(k=i\) is zero;
no repeated label is replaced by a new physical vertex.

## 4. Conditional covariance and the symmetric square kernel

Under \(D\sim Q_{ii}\), the old one-point hit formula gives
\[
 \Pr(j\in D)=r^2,\qquad p:=\Pr(E)=1-r^2>0,
 \qquad E=\{j\notin D\}.
 \tag{RS13}
\]
Set \(Y=(T^D_{kj})_{k\in\Lambda}\). This finite real vector vanishes
on \(E^c\), and \(E Y=\mu\), so \(E[Y\mid E]=\mu/p\).
The elementary covariance decomposition is
\[
 p\operatorname{Cov}(Y)-r^2\mu\mu^{\mathsf T}
  =p E(YY^{\mathsf T})-\mu\mu^{\mathsf T}
  =p^2\operatorname{Cov}(Y\mid E).
 \tag{RS14}
\]
The first equality uses \(p+r^2=1\), and the second uses that
\(Y=0\) on \(E^c\). Entry by entry, RS4 identifies the left
side with \(L_{ij}\), proving RS5.

A covariance matrix is PSD. The original raw-square expression
RS3 also gives \(L_{ij}(k,x)\ge0\) for every entry. In particular
the conditional covariances in RS5 are entrywise nonnegative.
The same conclusions hold for the unconditional covariances in
RS4, since \(\mu\ge0\).

The defining raw expression is unchanged on interchanging \(i,j\):
\(\beta^C_{ij}=\beta^C_{ji}\) and the avoidance event is the same.
Therefore \(L_{ij}=L_{ji}\). Writing
\(\nu_k=G_{ki}-rG_{kj}=E_{Q_{jj}}T^D_{ki}\ge0\), the other repeated
pair satisfies
\[
 \operatorname{Cov}_{Q_{jj}}(T^D_{ki},T^D_{xi})
     =\frac{r^2\nu_k\nu_x+L_{ij}(k,x)}{1-r^2}.
 \tag{RS15}
\]
All statements in this section concern the specified columns and
conditioning events. No FKG assertion for the full original current
support, no arbitrary deletion-mark association, and no signed-field
extension are inferred.

## 5. The complete ordered-slot contraction with two positive rates

Recall the CDF defect for arbitrary finite \(q\ge0\):
\[
 \mathcal K_{kx}(q)=
 \sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
       \operatorname{Cov}_{D\sim Q_{ab}}(T^D_{kc},T^D_{xc}).
 \tag{RS16}
\]
Raw zero terms are understood. This is a sum over all ordered
physical slots, with every coincidence retained. CDF proves that
\(\mathcal K\) is PSD for arbitrary \(q\); it does not prove its
entries nonnegative for arbitrary \(q\).

Suppose now that the positive rates are confined to distinct sites
\(i,j\). Terms with a zero-rate slot vanish with their original
multiplier. If all three slots coincide, \(c\) is a marked endpoint
of \(D\), so both deleted-correlation variables are identically zero.
If exactly two slots coincide, only the repeated source pair survives:

| Ordered slots \((a,b,c)\) | Contribution before its rate multiplier |
|---|---|
| \((i,i,j)\) | \(\operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})\). |
| \((i,j,i)\), \((j,i,i)\) | Zero, because the retained physical source mark \(c=i\) belongs to \(D\). |
| \((j,j,i)\) | \(\operatorname{Cov}_{Q_{jj}}(T^D_{ki},T^D_{xi})\). |
| \((j,i,j)\), \((i,j,j)\) | Zero, because the physical source mark \(c=j\) belongs to \(D\). |

The factors \(G_{ii}^2\) and \(G_{jj}^2\) are one. In particular
there is one coefficient \(q_i^2q_j\), not three such coefficients,
and one coefficient \(q_iq_j^2\). No physical coincidence changes
the number of ordered slots in the original sum.
Thus RS4 and RS15 give the exact matrix decomposition
\[
 \boxed{\quad
 \mathcal K(q)
 =\frac{q_iq_j}{1-r^2}
    \left\{r^2\bigl[q_i\mu\mu^{\mathsf T}
                     +q_j\nu\nu^{\mathsf T}\bigr]
                  +(q_i+q_j)L_{ij}\right\}.
 \quad}
 \tag{RS17}
\]
Every entry on the right is nonnegative; every displayed matrix
is also PSD. If there is at most one positive rate, all potentially
nonzero triples have the same physical site, and \(\mathcal K(q)=0\).
This also covers a one-vertex physical graph without selecting an
artificial second observation site.

The expression RS17 is valid before imposing \(qF\le w\).
For an arbitrary original full \(w\ge0\), it follows that
\((\mathcal K(q)w)_k\ge0\) for every physical root. Source endpoints
outside \(\{i,j\}\) remain in this matrix-vector product.

For a more explicit full-source form, define
\(\mu_X=\sum_xw_x\mu_x=F_j-rF_i\ge0\) and
\(\nu_X=\sum_xw_x\nu_x=F_i-rF_j\ge0\).
For \(F_k>0\), RS8 gives
\[
 \boxed{\quad
 (\mathcal K(q)w)_k
 =\frac{q_iq_j}{1-r^2}
   \left\{r^2[q_i\mu_k\mu_X+q_j\nu_k\nu_X]
       +(q_i+q_j)F_kE_{Q_k}
         [ (\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}} ]\right\}
 \ge0.
 \quad}
 \tag{RS18}
\]
This formula keeps the square on components avoiding both observed
sites. Discarding those components at the start would lose the exact
compensation that proves the general-graph result.

## 6. The original fixed-root retained cubic bound

CDF CF4/CF5, equivalently CF21 applied to the original full source,
give the exact identity
\[
 F_k E_{Q_k}[M_C^3+3M_C\tau_C+2J_C]
      =6[(GD_q)^3F]_k-4(\mathcal K(q)w)_k.
 \tag{RS19}
\]
Its algebra is valid for arbitrary finite nonnegative rates, and all
fixed-root expressions are formed only when \(F_k>0\).
Use the entrywise nonnegative defect from RS17 or RS18 to get the
first inequality of RS6. Now, and only now, apply the original
adaptation and nonnegative matrix iteration:
\[
 GD_qF\le Gw=F,
 \qquad (GD_q)^3F\le F.
 \tag{RS20}
\]
This proves the second inequality of RS6. Since \(M_C,\tau_C,J_C\)
are nonnegative, it also proves \(E_{Q_k}M_C^3\le6\) on this class.
The trace \(J_C\) is nonnegative by its explicit ordered sum of
nonnegative entries, with no PSD order for \(B_C\).

There is no division by \(q_k\), \(q_i\), \(q_j\), or by a
source-free \(F_v\). In a coupling component disjoint from the
root, deleting the root component leaves all its covariances
unchanged, so rates there contribute zero to RS2. These rates
remain part of the original graph and adaptation statement.
If all rates are zero, the retained cubic is zero. If \(F_k=0\),
the normalized \(Q_k\) is not formed; the raw identities remain.

The factor \((1-r^2)^{-1}\) is used only in an exact finite
identity and a sign argument. No uniform bound on that factor
is assumed or required for the constant-six conclusion.
All couplings may vary throughout the stated finite class.

## 7. Novelty boundary, remaining task, and formation record

The original integer-current law and one-point hit identities are
older RP results, explicitly supplied in CDF CF8--CF11. The local
repeated derivative and disjoint-component covariance defects
are CDF CF14/CF18. The retained cubic identity has still earlier
DE/OC3 priority; CDF supplies its precise matrix reformulation.
Their proofs and votes remain attributed to those earlier files.

The new step here is RS11--RS12: retaining the complement square
and eliminating the joint hit gives the nonnegative repeated-pair
covariance formula. RS14 then identifies that same square kernel
with a conditional covariance. The complete ordered-slot reduction
and RS17--RS20 pay the original fixed-root retained cubic for at
most two positive observation rates on any finite physical graph.

CDF already proves the fixed-root retained bound on finite forests
with arbitrary finite observation support, and its different
full-source averaged bound on general finite graphs. Those
results are not claimed anew. Its WPT lower family uses a growing
number of positive observation rates and supplies no bare-six
sharpness for the observation class in RS6. No optimal bare
constant is claimed here.

With three or more positive rates, fully distinct observation
triples remain in RS16. Their completely symmetrized aggregate
sign is not paid by RS4. The CDF \(K_{2,3}\) example still only
makes a specified individual covariance summand negative and
does not determine the sign of \(\mathcal K(q)\) entry by entry
or of \(\mathcal K(q)w\) for general rates.

The original three-dimensional Gaussian-source observation has
its own full rates. This note does not delete those rates or
replace that experiment by two observed sites. It supplies no
new estimate under the original double-component Gram law
\(\Pi_0\), no common-output inverse density estimate, and no
moving Hessian/score payment. The original actual positive-time
relative fourth-tensor budget and full conformal scaling-limit
goal remain **OPEN**.

/root/resume_cdf_reception derived the exact repeated-slot
compensation, its conditional covariance form, and the complete
two-observation matrix and fixed-root consequences. Root selected
the aggregate repeated-slot direction after CDF, hand-checked
the elimination and conditional covariance identities, and
required this finite result to be saved before pursuing the
unpaid fully distinct triples. These are author-side formation
and checks, adding zero independent review votes. The new
collaborator is not the previous CO or MM agent.

No mathematical program, enumeration, simulation, CAS, floating
check or old mathematical test is used in this proof. Any Python
is run through uv solely for administrative bytes, hashes, JSON
bindings, LF counters, and text or path checks. AGENTS2 is not
read. The old frozen CDF files and other units are unchanged.

This main and its source require actual complete readback before
the new author freeze is formed. The exact frozen three-file
RSC2 package then requires a new complete nonauthor review and
actual author reception. No CDF or other historical vote is
transferred to this candidate, and no future review, acceptance,
commit or raw readback is pre-recorded as complete.
