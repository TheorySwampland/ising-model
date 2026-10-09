# P28 audit: count filters obstruct the direct current gluing argument

Research date: 2026-10-09 UTC. Unit: Ising 3.3.1. Scratch audit only.

The question is whether reflection-matched original bulk sources give
a positive Gram representation after filtering their COMMON complete
current component by its plane contact count, or by a CB count bin
and high branch density. This note rules out the direct positive
gluing argument on half-current records. The obstruction is realized
by positive finite cylinders of the ORIGINAL full cubic critical
model, with the prescribed macroscopic source marks available.

It does NOT rule out positivity of the smaller crossed-endpoint
kernel after all records have been summed at each endpoint, and it
does not prove a lower bound on the fine-count KL. No original
entropy estimate is obtained or contradicted.

## 1. Exact interface, with its two different positivity questions

Keep fixed \(R,L\), the original critical free state, the same plane
patch \(\Pi=\{0\}\times[-LR,LR]^2\), and reflection
\(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\). In this audit assume the
already permitted reflection-matched case \(v_R=\theta u_R\).
The physical ordered source pair is still sampled with weights
\(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by one current of boundary
\(a\triangle b\) and an independent vacuum current.

The unresolved restricted endpoint question concerns the matrices
formed from
\[
 \mathsf K_{\mathcal I}(a,b)=
 \sum_{\substack{S\text{ complete connected support}\\
                   |S\cap\Pi|\in\mathcal I}}
 W_S(a,\theta b)e(S),\qquad a,b\text{ in the positive half-space},
 \tag{RG1}
\]
possibly with the additional dense indicator. In a finite outer
graph, \(e(S)=Z_{H\setminus S}^2/Z_H^2\); the original-state version
uses the corresponding actual complete-component weights.

A recordwise positive gluing formula would be a stronger statement:
after exposing two half-current records with compatible plane
parities, the count/dense multiplier would have to give a positive
kernel on those records. We exhibit negative quadratic forms for
this multiplier, with all gluing weights and exterior factors kept.
The passage from this recordwise statement to positivity or failure
of RG1 is not reversible. Endpoint aggregation can average over
the configurations responsible for the negative form.

## 2. Half-records with the same plane parity and prescribed footprints

Choose a positive bulk site \(a\) with \(u_R(a)>0\), and one plane
vertex \(z_0\in\Pi\). Let \(A\subset\Pi\) be any finite nonempty
footprint containing \(z_0\). Construct a finite half-current record
\(r_A\), using only edges in \(x_1\geq0\), as follows.

Choose a nearest-neighbor path \(\gamma\) from \(a\) to \(z_0\) which
stays strictly in \(x_1>0\) until its last vertex. Put first-current
count one on this path. For every \(z\in A\setminus\{z_0\}\), use
the normal edge from \(z\) to its lifted neighbor \(z+e_1\), with
first-current count two. Connect all these lifted vertices and
the original path by a finite connected graph lying strictly in
the positive half-space, with count two on its edges. Overlapping
prescriptions add their counts. Put the second current identically
zero in this finite record. All other plane-edge counts are zero.

Even additions do not change parity. Thus every \(r_A\) has the
SAME first-current boundary \(\{a,z_0\}\) in the closed half-space,
and the same empty second-current boundary. Its positive support
is connected and meets the plane in exactly \(A\). This construction
uses the original cubic nearest-neighbor edges and the original
finite positive coupling; no coupling or graph is changed.

For two footprints \(A,B\), glue \(r_A\) to the reflected record
\(\theta r_B\). At \(z_0\) the two odd incidences cancel modulo two;
all other plane incidences are even. The resulting original
first-current boundary is exactly \(\{a,\theta a\}\), and the
second current is sourceless. Both halves connect through \(z_0\),
so their common marked complete component, once isolated as below,
has plane count
\[
                 M(r_A,\theta r_B)=|A\cup B|.
 \tag{RG2}
\]
Parity compatibility has not been replaced by an unconstrained
set-union model: it is supplied by these actual integer-current
records with the same odd plane boundary \(\{z_0\}\).

## 3. Positive original-state cylinders and the common exterior factor

For a FINITE collection of these half-records, choose one finite
reflection-invariant cubic box \(K\) containing every used edge and
vertex. Specify all unused edges touching \(K\) to have count zero
in both currents, including every edge crossing its boundary.
Thus the marked component is exactly the glued finite support.
The unused vertices inside \(K\) have only zero current edges.
Currents outside \(K\) remain arbitrary and sourceless.

Write \(w_A>0\) for the product of the first- and second-current
weights on the positive-half edges in \(r_A\); all plane-edge
weights are one. Reflection preserves these weights. In a finite
free outer graph \(H\supset K\), the ORIGINAL source-averaged
probability of the cylinder with physical marks \(a,\theta a\)
and half-records \(r_A,\theta r_B\) is exactly
\[
 {u_R(a)^2\over C_{uv,H}}\,
 {Z_{H\setminus K}^2\over Z_H^2}\,w_Aw_B .
 \tag{RG3}
\]
The source-pair factor \(G_H(a,\theta a)\) cancels its own sourced
current normalizer. The common exterior factor in RG3 uses the
fixed enclosing box \(K\), not the varying marked support
\(S_{A,B}\). This is justified by the zero-count specification on
all other edges touching \(K\); it is not an omission of external
currents.

The cylinder probabilities have positive original-state limits.
Indeed \(Z_{H\setminus K}/Z_H\) is the expectation of the fixed local
spin observable
\(\exp[-\beta_c\sum_{e:\,e\cap K\ne\varnothing}\sigma_{e_-}\sigma_{e_+}]\).
It converges in the prescribed free-state limit and is bounded below
by \(\exp[-\beta_c|E_{\rm touch}(K)|]\). The finite source normalizer
\(C_{uv,H}\) converges to the positive original \(C_{uv}\).
Thus RG3 becomes \(c_{R,K}w_Aw_B\), with one common
\(c_{R,K}>0\). This proves positivity of every required finite
cylinder directly at fixed \(R,L,K\). No quantitative lower bound
uniform in \(R\) is asserted.

Equivalently one can use half-current test functions which select
these records, the physical mark \(a\), and the stated zero counts.
Shared plane zero-count indicators may be included in both
half-functions; their product is the same indicator. Integrating
the untouched exterior leaves the same factor \(c_{R,K}\).

## 4. The dense filter does not repair this recordwise obstruction

Add to every positive-half record the SAME sufficiently large full
nearest-neighbor cubical block strictly inside \(x_1>0\), joining it
to the original path by a finite positive-half corridor. Give its
edges and corridor even first-current counts. Add its reflection
on the other side. These even additions preserve the parity and
all plane footprints in Section 2.

For a block of side \(n\), at least \((n-2)^3\) vertices have induced
degree six. The total added support on that side has
\(n^3+O(n^2+n)\) vertices, plus a fixed finite number from the
previous records. At fixed \(R\) and the chosen finite footprint
collection, take \(n\) sufficiently large. The fraction of vertices
with induced degree at least three then tends to one, simultaneously
for every possible gluing. Since the fixed LB threshold
\(\epsilon_*\) is strictly less than one, all the glued marked
supports satisfy
\[
       B(S)>\epsilon_*(|S|-1).
 \tag{RG4}
\]
There is no spatial cutoff in that original dense condition.
The encompassing finite box \(K\) is enlarged accordingly before
taking the outer free-state limit. This modification changes only
the positive weights \(w_A\) and the common exterior factor.

The construction is a positive-cylinder argument, not a claim that
these dense records have appreciable probability at large \(R\).
They may be extremely rare. Their purpose is to test the sign
required by a direct gluing proof.

## 5. Explicit negative gluing kernels for count and bin filters

Take nested footprints \(D\subset D\cup\{z\}\), where
\(z_0\in D\), \(|D|=k-1\), \(k\geq2\), and \(z\notin D\).
For the exact count filter \(1_{\{M=k\}}\), RG2 gives the matrix
\[
 F_k=
 \begin{pmatrix}0&1\\1&1\end{pmatrix}.
 \tag{RG5}
\]
Its determinant is \(-1\), and the vector \((1,-1)\) has quadratic
form \(-1\). The actual gluing matrix is
\(c_{R,K}\operatorname{diag}(w_1,w_2)F_k
\operatorname{diag}(w_1,w_2)\), so it has the same negative direction
after scaling the test coefficients by \(1/w_i\).
All entries may also be multiplied by the original dense indicator,
which equals one on every constructed record by RG4.

The same two-record construction works for ANY count bin whose
smallest included integer is \(k\geq2\): the count \(k-1\) is
excluded and both other unions have included count \(k\). This
includes the overflow bin; it is not discarded or treated
differently.

For a first bin which contains the consecutive integers
\(1,\ldots,m\), with \(m\geq2\) and \(m+1\leq|\Pi|\), take
\(|D|=m-1\), \(z_0\in D\), and two distinct extra ports \(x,y\).
Use, in order, the three footprints
\(D\cup\{x\},D,D\cup\{y\}\). Then the filter matrix is
\[
 F_{\leq m}=
 \begin{pmatrix}
  1&1&0\\
  1&1&1\\
  0&1&1
 \end{pmatrix}.
 \tag{RG6}
\]
Its determinant is \(-1\), and \((1,-2,1)\) has quadratic form
\(-2\). The same diagonal-weight argument and dense construction
apply.

These constructions cover the nontrivial CB compact and overflow
bins at sufficiently late radii. To check the first-bin edge case,
HE10 gives \(a_R\leq C R^{-1/2}\), and HE14 gives
\(\log(1/\delta_R)\leq(3/2)\log R+C\). Hence
\(a_RN_R\to0\), so the first bin contains at least two integer
counts eventually. The positive masses of later CB bins guarantee
that this first bin ends strictly below \(|\Pi|\). Every later bin,
including overflow, has a smallest integer count at least two.
Only fixed \(R,L\) finite cylinder constructions are needed; no
uniform cylinder-probability limit is taken.

## 6. What has and has not been excluded

RG5--RG6 exclude a positive Gram factorization of these
count-filtered compatible HALF-RECORD gluing weights. They also
exhibit a negative quadratic form of the filtered original marked
current law for half-record-selecting test functions supported on
the displayed positive cylinders. Thus ordinary reflection
positivity cannot simply be invoked after filtering a common
complete component by count or by dense count bin.

The restricted endpoint matrix RG1 is a different object. Its test
vectors depend only on endpoints, not on which half-current record
has occurred. The signed half-record selectors used above are not
such vectors. Summing all other original configurations at each
endpoint can change the matrix, and no sign of that fully
aggregated matrix has been established here. In particular this
note is NOT a counterexample to endpoint-only positivity in the
original critical macroscopic source family.

No change of reference law occurs: \(q\), \(\mu_{\rm dense}\), all
CB bins and the weighted conditional fine-count KL remain exactly
the original objects. The construction supplies no estimate of that
KL, no uniform mass lower bound for the cylinders, and no claim
that the original entropy target is false. A proof using some
different endpoint-aggregated identity remains open.

The inherited inputs are the full-current component/source
normalizers of LM1/FC1--FC4, elementary even-count parity and
complete-component factorization, the original critical free-state
local passage, and the definitions of LB/CB. The finite gluing
construction and matrices RG5--RG6 are derived here. No new primary
paper audit, numerical enumeration, auxiliary graph family or
coupling modification has been used. This audit leaves P27's
frozen manuscript unchanged.
