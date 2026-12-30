# A joint multiport response with an alternating-loop normalizer bound

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier.
2026-10-12 UTC. Complete independent review and actual author reception are
preserved in the [MP review reader](review-multiport-wick-loop-normalizer-and-response.md). Root supplied the original gap and scope, not this
cut expansion, pairing-cycle construction or proof.

We give a true surviving-pair deletion-loss lower bound for many retained
cut edges, including several edges entering the same actual complement
component. Its numerator is a jointly weighted sum of actual hole
responses. Its cost controls the complete actual cut normalizer by a
positive alternating-loop series. No separate port inequalities are
added without paying their common denominator.

The finite comparison and fixed finite-hole, full summable-source passage
are proved below. The last specialization preserves the original current
row. A scale-adequate original probability bound for the loop cost and
the summed response is still missing.

## 1. The exact normalized finite comparison

Let H be a finite zero-field ferromagnetic Ising graph with finite
nonnegative pair couplings. Fix a nonempty deterministic S and the full
induced complement D. Select distinct actual cut edges
\(e_i=p_i a_i\), \(p_i\in S\), \(a_i\in D\), for \(1\le i\le m\).
Individual endpoints may repeat. Each actual edge is listed only once.
Choose \(0\le K_i\le J_{e_i}\), put \(t_i=\tanh K_i\), retain all internal
couplings in S and D, retain these reduced cut couplings and remove the
other cut couplings. Denote the resulting comparison graph by \(H_t\).

All internal expectations below are in the actual free zero-field
laws \(\mu_S,\mu_D\). Use normalized spin partition sums
\(Z_U=2^{-|U|}\sum_\sigma\exp(\sum_{e\subset U}J_e\sigma_{e_-}\sigma_{e_+})\).
Define the positive finite function and its actual denominator
\[
 M_t(\sigma_D)=E_S\prod_{i=1}^m
       (1+t_i\sigma_{p_i}\sigma_{a_i}),\qquad
 \mathfrak D(t)=E_D M_t.
 \tag{MP1}
\]
The identity \(e^{K_i\sigma_{p_i}\sigma_{a_i}}
=\cosh K_i(1+t_i\sigma_{p_i}\sigma_{a_i})\) gives
\[
 \frac{Z_{H_t}}{Z_SZ_D}
   =\left(\prod_i\cosh K_i\right)\mathfrak D(t),
 \qquad
 \frac{d(\mu_{H_t}|_D)}{d\mu_D}
   =\frac{M_t}{\mathfrak D(t)}.
 \tag{MP2}
\]
Every factor in MP1 is strictly positive. The cosh factors have cancelled
from the density, whereas \(\mathfrak D(t)\) has not.

For \(f\ge0\), let \(X_D=\sum_{x\in D}f_x\sigma_x\) and define the true
surviving-pair loss
\[
 d_{H,S}(f)=
 \sum_{u,v\in D}f_uf_v\{G_H(u,v)-G_D(u,v)\}.
 \tag{MP3}
\]
Also let \(T_{H,S}(f)\) be the ordered sum of
\(f_uf_vG_H(u,v)\) over pairs with at least one endpoint in S, and put
\(\Delta_{H,S}(f)=V_H(f)-V_D(f1_D)\). Splitting the ordered second
moment gives the exact identity \(\Delta_{H,S}=T_{H,S}+d_{H,S}\).
The density in MP2 is globally spin-flip invariant. Consequently its
second-moment difference is a variance difference. GKS on every
nonnegative source term, restoring the original cut couplings, gives
\[
 d_{H,S}(f)\ \ge\
 \frac{\operatorname{Cov}_D(X_D^2,M_t)}{\mathfrak D(t)}.
 \tag{MP4}
\]
This does not presume that the marginal law on S remains unchanged.
Given the S spins, distinct actual D components remain conditionally
independent, but their individual normalizers can depend on those spins.
MP1--4 retain that dependence by performing the complete S expectation.

For a subset I of the cut-edge index set write \(t_I=\prod_{i\in I}t_i\),
and let \(G_S(p_I)\) and \(G_D(a_I)\) be the actual expectations of
the labelled spin products. Repetitions reduce physically after the product is
formed. Odd \(|I|\) vanish by global spin flip. Thus
\[
 \begin{split}
 M_t&=\sum_{|I|\ {\rm even}}t_I G_S(p_I)\sigma_{a_I},\\
 \mathfrak D(t)&=\sum_{|I|\ {\rm even}}
              t_I G_S(p_I)G_D(a_I),\\
 \operatorname{Cov}_D(X_D^2,M_t)
   &=\sum_{|I|\ {\rm even}}t_I G_S(p_I)
                  \operatorname{Cov}_D(X_D^2,\sigma_{a_I}).
 \end{split}
 \tag{MP5}
\]
All denominator terms are nonnegative and the empty term is one.
Every covariance in the last line is nonnegative: expand \(X_D^2\)
as the ordered sum with coefficients \(f_uf_v\ge0\), then apply ordinary
GKS to the two spin products. This remains true for repeated marks.
The empty covariance is zero. We may therefore retain all two-index
terms together, defining
\[
 N_2(t;f)=\sum_{i<j}t_it_jG_S(p_i,p_j)
       \operatorname{Cov}_D(X_D^2,\sigma_{a_i}\sigma_{a_j})\ge0,
 \qquad
 d_{H,S}(f)\ge\frac{N_2(t;f)}{\mathfrak D(t)}.
 \tag{MP6}
\]
If \(a_i=a_j\), the corresponding covariance is exactly zero. No
division by a possibly zero two-point source correlation occurs.

## 2. A complete normalizer bound from two labelled pairings

The fixed-coupling raw Wick inequality is used in its actual labelled
form: for every even list of observed positions in a finite zero-field
ferromagnet, including repetitions, its spin moment is at most the sum
of products of its pair correlations over perfect matchings. The
Defect source stated in Section 6 proves this as part of its stronger
normalized moment-increment theorem. No general higher-Ursell
monotonicity or Gaussian approximation is used.

Define symmetric, entrywise nonnegative matrices on the cut-edge
indices, with the index diagonal explicitly removed:
\[
 A_{ij}=
 \begin{cases}\sqrt{t_it_j}\,G_S(p_i,p_j),&i\ne j,\\0,&i=j,\end{cases}
 \qquad
 B_{ij}=
 \begin{cases}\sqrt{t_it_j}\,G_D(a_i,a_j),&i\ne j,\\0,&i=j.\end{cases}
 \tag{MP7}
\]
These are not claimed to be positive semidefinite. Removing the index
diagonal does not remove physically repeated marks at distinct indices.
Let \(P=AB\), let \(\zeta\) be its spectral radius, and, if \(\zeta<1\), put
\[
 \mathscr L(A,B)=\frac12\sum_{k\ge1}\frac{\operatorname{Tr}(P^k)}k.
 \tag{MP8}
\]
Entrywise nonnegativity makes every trace nonnegative. In finite
dimension the trace is the sum of the powers of all eigenvalues,
including their multiplicities, even for a nondiagonalizable matrix.
Hence \(0\le\operatorname{Tr}(P^k)\le m\zeta^k\), so MP8 converges.
We claim
\[
 1\le\mathfrak D(t)\le e^{\mathscr L(A,B)}
        =\det(I-AB)^{-1/2}\qquad(\zeta<1).
 \tag{MP9}
\]
The determinant equality uses the positive real square root. To see its
meaning without a positivity claim for A or B, all real eigenvalues of
P have absolute value less than one and every nonreal eigenvalue has its
conjugate. Thus \(\det(I-P)>0\), and the absolutely convergent scalar
logarithm expansion, summed over the finite spectrum, gives MP9's
equality.

Here is the complete pairing argument for its inequality. Apply raw
Wick domination separately to \(G_S(p_I)\) and \(G_D(a_I)\) in MP5.
A summand now specifies two coloured perfect matchings on the same
even index set I. Their union decomposes uniquely into vertex-disjoint
alternating cycles. A shared matching pair is a two-index cycle with
one edge of each colour. Every longer component has even length and
alternates the S and D colours. All weights are nonnegative.

Let a cycle be specified by its even index set and the two matchings
whose union is connected. Its weight is the product of the corresponding
A and B entries; each index occurs twice in the square-root factors,
so this is exactly its original \(t_I\) times its two pairing products.
The full double-Wick sum is precisely the sum of the products of these
weights over all vertex-disjoint collections of such cycles.

There are finitely many simple coloured cycles. If their weights are
\(w_c\), the last sum is at most
\(\prod_c(1+w_c)\le\exp(\sum_c w_c)\): the product additionally allows
overlapping cycles. A cycle with \(2k\) distinct indices contributes
exactly \(2k\) copies of its weight to \(\operatorname{Tr}((AB)^k)\).
Indeed choose the starting index in \(2k\) ways; its first edge must
have colour S, which fixes the orientation. This also gives two copies
for a two-index cycle. All other trace walks have nonnegative weight.
It follows that \(\sum_c w_c\le\mathscr L(A,B)\). This proves MP9,
without extending an actual spin law to Gaussian spins.

Combining MP6 and MP9 proves the joint finite comparison
\[
 \boxed{\qquad
 d_{H,S}(f)\ge e^{-\mathscr L(A,B)}N_2(t;f)\ge0
 \qquad(\zeta<1).
 \qquad}
 \tag{MP10}
\]
Its numerator can include many ports in the same D component. The
sum is valid because it came from one exact positive expansion before
the common normalizer was bounded.

Two checks delimit the estimate. For two selected edges, if
\(x=t_1t_2G_S(p_1,p_2)G_D(a_1,a_2)\), then
\(\mathfrak D=1+x\), whereas \(e^{\mathscr L}=1/(1-x)\).
Thus MP10 is weaker than the exact two-edge denominator but has the
right direction. If all selected exterior endpoints belong to
different D components, B is zero and \(\mathscr L=0\). Terms of
order at least four in MP5's covariance vanish, because \(X_D^2\)
can cover at most two of those components. MP10 then recovers the
joint distinct-component comparison directly from this proof.

## 3. A comparison that is admissible for every finite hole

The spectral condition is paid by reducing only the comparison cut
couplings, never the original model. Choose any base transmissions
\(0\le q_i\le\tanh J_{e_i}\), form \(A_0,B_0\) by MP7 with q, and let
\(\zeta_0\) be the spectral radius of \(A_0B_0\). Set
\[
 \gamma=(1+\zeta_0)^{-1/2},\qquad
 t_i=\gamma q_i,\qquad
 \mathscr L_\gamma=\frac12\sum_{k\ge1}
       \frac{\gamma^{2k}\operatorname{Tr}((A_0B_0)^k)}k.
 \tag{MP11}
\]
Then \(0<\gamma\le1\) and
\(\gamma^2\zeta_0=\zeta_0/(1+\zeta_0)<1\). The genuine reduced couplings
are \(\operatorname{arctanh}(\gamma q_i)\le J_{e_i}\). Define
\[
 c_{\rm loop}(S;f)
   =\gamma^2e^{-\mathscr L_\gamma}N_2(q;f).
 \qquad
 0\le c_{\rm loop}(S;f)\le d_{H,S}(f).
 \tag{MP12}
\]
Empty index matrices have spectral radius, loop series and numerator
zero, with \(\gamma=1\). Zero base transmissions and all coincidences
are therefore included. For any other scalar \(a\in[0,1]\) with
\(a^2\zeta_0<1\), the same proof gives the possibly stronger lower score
\(a^2e^{-\mathscr L(aA_0,aB_0)}N_2(q;f)\); MP11 is simply one explicit
choice which requires no optimization or existence premise.

## 4. Fixed finite-hole passage with a full summable source

Now let the original model be the cubic lattice at a fixed
\(0<\beta<\beta_c\), and fix a finite S. Use its complete cut-edge list
and the base transmissions \(q_i=\tanh\beta\). All these finitely many
edges are present in every sufficiently large containing free box.
Keep every internal edge in S and in the actual induced complement D.
The construction above does not cut D into independent artificial pieces.

For a fixed nonnegative \(f\in\ell^1\), free-hole local convergence and
the deterministic bound \(|X_D|\le\|f\|_1\) pass all required moments
and covariances by finite-source approximation. Every entry of \(B_0\)
converges, while \(A_0\) is fixed. Finite-matrix spectral-radius
continuity gives convergence of \(\zeta_0\) and \(\gamma\).
The reduced spectral radii converge to a number strictly below one,
so they are eventually bounded by a common \(r<1\) for this fixed S.
The trace bound \(m r^k\) then supplies a summable majorant for the
whole loop series. In particular \(\mathscr L_\gamma\), \(N_2(q;f)\),
and \(c_{\rm loop}\) converge to their actual infinite-hole values.

Passing the finite GKS comparison proves
\[
 0\le c_{\rm loop}(S;f)\le d_S(f),\qquad
 \Delta_S(f)\ge T_S(f)+c_{\rm loop}(S;f).
 \tag{MP13}
\]
This argument keeps S fixed. No bound on its size, spectral cost,
source covariance or convergence rate uniform over growing holes is
inferred from the pointwise limiting argument.

## 5. The unchanged original row and the remaining joint event

Fix the admissible original real \(R\ge1\) and \(s>0\), with
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_x w_x,\quad
 C=E_{\beta_c}^{\rm f}X_w^2,\quad \lambda=C/W,\quad
 \beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c).
 \tag{MP14}
\]
Let S be the complete positive union component of the physical root
in the two factorial currents of sources empty and \(0\triangle y\).
Each source channel has its own actual partition denominator. Retain
positive even counts; \(y=0\) is double vacuum with the physical root.
Use exactly
\[
 \nu=\lambda^{-1}\sum_yG_\beta(0,y)P^{\varnothing,0\triangle y},
 \qquad D_\chi=\chi_\beta/\lambda,\qquad Q=\nu/D_\chi,\qquad
 \mathcal J=\nu\bigl((\Delta_S(w)/C)^{-1/2}\bigr).
 \tag{MP15}
\]
The comparison transmissions of MP11 do not change any of these laws.
The complete Gaussian and the critical normalizer C remain present.
Finite vertex sets form a countable space; the spectral prescription
defines a measurable score on its actual finite components.
MP13 gives
\[
 \mathcal J\le\mathcal B_{\rm loop}:=
 \nu\left(\sqrt{\frac C{T_S(w)+c_{\rm loop}(S;w)}}\right).
 \tag{MP16}
\]
The physical-root diagonal gives \(T_S(w)\ge1\), so the inverse
observable is bounded by \(\sqrt C\) at these fixed parameters.
For each fixed finite S, the finite-box score and touch converge by
Section 4. EFNR20's complete-component total variation, first for
each fixed endpoint y and then with the summable majorant
\(\sqrt C\,G_\beta(0,y)/\lambda\), passes the entire actual finite row
to MP16. This is not a limit of differently weighted endpoint laws.

There is also a precise necessary response condition on an actual
small-loss event. Write \(r_S=\Delta_S(w)/C\) and use the same
\(\gamma(S),\mathscr L_\gamma(S),N_2(q;w)\) as in MP11--12. Then
\[
 \{r_S\le\eta\}\subset
 \left\{T_S\le\eta C,\quad
 N_2(q;w)\le\gamma^{-2}e^{\mathscr L_\gamma}(\eta C-T_S)\right\}.
 \tag{MP17}
\]
For constants \(L\ge0\) and \(a\in(0,1]\), the corresponding original
probability upper bound is
\[
 \begin{split}
 Q(r_S\le\eta)\le{}&
 Q(\mathscr L_\gamma>L)+Q(\gamma^2<a)\\
 &+Q\left(T_S\le\eta C,\
 N_2(q;w)\le a^{-1}e^L(\eta C-T_S)\right).
 \end{split}
 \tag{MP18}
\]
This follows by a union bound and the actual pointwise inequality,
including equality atoms. It is not an estimate for the three terms
on the right. Neither their scale behavior nor an adequate integral
over the bottom small-loss range is proved here.

## 6. Source use, bounded comparison and remaining scope

The complete finite marginal formula in [OC45--46](https://github.com/TheorySwampland/ising-model/blob/b8cbfc36d31b0a551570f10b459fee0027ed3ecc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-current-energy-capacity-and-hitting-windows.md) was newly read for
this follow-up and is credited as the direct full-hole response
interface. MP1--6 rederive it for reduced cut couplings, preserving
the actual denominator. OC's capacity/hitting statements are not
premises here. The original [OR exact two-edge expansion](../input/batch130-source-index.json) and the
separate [CS distinct-component construction](../input/batch130-source-index.json) are related formation,
not proof substitutes; MP1--13 are proved directly above.

For the only all-order input, the complete 305-LF Defect
[wick-increment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) raw body was read, including its
labelled repeated-mark formulation, normalized clock recursion and
all source qualifications. Its exact source pin is
070dcdf05c3784093e896738009e50a0c6670f56, Git blob
8adf595f9eb316e9908855e0260afdfddfed08c1. This proof uses only its
fixed-coupling raw Wick upper bound, not a derivative of that bound.
The author's earlier complete [LR/DY reception](https://github.com/TheorySwampland/ising-model/blob/7d3df475116897a20783ffd56bc66ad8f9196a53/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-loss-relative-and-dyadic-full-source-laplace-comparisons.md), newly reread as a
whole 120-LF record, retains the actual adopted clock/Wick scope.
The deeper normalized-clock premise remains a named retained
interface; no new whole ancestor review is invented.

[EFNR](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md)'s true source conventions, fixed-subcritical component theorem,
free-hole passage and actual reception retain the exact previously
read source identities in the OR/ORX ledgers. No fresh whole EFNR
review or primary-paper reading is claimed for this follow-up.
Ordinary finite GKS, finite matrix spectral algebra and nonnegative
series manipulations are the other explicit inputs.

A bounded text search of the available own-unit work and intake
Markdown for alternating-cycle or cut/boundary-loop formulations
returned no matching predecessor. The whole relevant OC response
section and the complete Wick source were read, and the OR/CS
proof boundaries were compared. This is a bounded comparison, not
a repository-wide priority claim or a new remote-main survey.

The sum in MP10 is a genuine joint score. Its exact internal S
correlations, actual hole covariances and loop cost still need
control under the original Q on the relevant events. A mean, a
positive fixed-shape atom or a lower bound on an upper certificate
would not provide that control. No uniformly bounded original
inverse row, joint magnetic remainder, Binder margin, non-Gaussian
field or conformal-limit solution follows here.

Only a new formation file in the authorized original_loss_response_successor
directory is written. No frozen OR/ORX/CS or source object, other unit,
navigation, Forum or remote object is changed. No mathematical
program, numerical scan or formal checker is used. This manuscript
has completed its own independent nonforming review and actual author
acceptance; the full original records are in the [MP review reader](review-multiport-wick-loop-normalizer-and-response.md).
