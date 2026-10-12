# First-pair histories and the physical four-point deficit

**Unit:** Ising 3.3.10.  
**Batch:** 13, 2026-10-12.  
**Author:** /root/history_stress.  
**Substantive collaborator:** /root, for the integrated hit estimate and
the suggestion to remove the avoidance indicator from the deletion term.
The author independently checked both calculations.  
**Read baseline:** a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9.  
**Status:** SP1--SP26 and the complete manuscript passed the
[full nonauthor review](source-pair-response-review.md) by
/root/frontier_transfer, with no unresolved mathematical or textual
request. The reviewed v2 freeze is Git blob
31115b646c277af373b0a21b8661fbba18bab369, 28,770 bytes, 668 lines.
The author read back the entire 652-line review, Git blob
e2d647a73b325e4c644873a479074b35169c437a, and accepted its exact scope.
Only this status changed after review; the body from Section 0 to
the end remains byte-identical to v2. Author readback is not an
additional independent review, and root remains a substantive
collaborator rather than a nonauthor SP reviewer.

## 0. Result and scope

The original critical free nearest-neighbor Ising model has an exact
first-pair recursion in which the history retains every queried edge.
For four distinct sources, its positive Wick deficit splits into an
early-source-hit contribution and a two-point response in the actual
deleted free state. After summing physical sources, the hit contribution
is at most \(O(q_a^2)\), where \(q_a=a^3/|b_a|\). Repeated source positions
cost \(O(a^3)\). Consequently, under the same one-bump second-moment
premise M0, for nonnegative physical source weights the physical
fourth-cumulant deficit agrees, to these errors, with a positive average
of deleted-state covariance losses under the actual two-source history
weights. The common-test version is a variance-loss identity.

The resulting sufficient condition for a Gaussian four-point function
is small deletion dose **under these moving, source-pair-weighted
histories**. Almost-sure completion for each fixed pair does not provide
that condition. A nonzero fourth-cumulant deficit instead forces a
positive amount of the source-pair mass onto histories with at least
order \(q_a^{-2}\) queries.

All these statements concern the original zero-field NN model. The
finite identities hold at every \(\beta>0\); the infinite-volume
identities here are asserted at its actual \(\beta_c\), where the
previously proved HC completion theorem applies. No new critical
exponent, non-Gaussian amplitude, stress normalization, Ward identity,
or special conformal transformation is constructed. A fourth-cumulant
criterion is not relabeled as a proof about every possible
non-Gaussian law.

This is a concrete continuation of the classical backbone principle.
The new content being audited is the precise EX first-pair kernel,
its hit/deletion split with all zero queries, the source-summed error,
and the resulting actual-history budget obstruction. No priority is
claimed for backbone or random-current representations themselves.

## 1. A rooted first-pair kernel on a finite NN graph

Let \((V,E)\) be a finite connected free NN graph, first with all
couplings \(\beta>0\). Keep all vertices when deleting edges. Write
\[
 t=\tanh\beta,\qquad
 Z_A(F)=\sum_{\substack{\eta\subset F\\\partial\eta=A}}t^{|\eta|},
 \qquad G_A=\frac{Z_A(E)}{Z_\varnothing(E)},\qquad
 G_A^K=\frac{Z_A(E\setminus K)}{Z_\varnothing(E\setminus K)} .
\tag{SP1}
\]
An infeasible numerator is zero. A spin list is always reduced modulo
two when it indexes a correlation. In this section the original
source list \(B=\{x_1,\ldots,x_{2n}\}\), \(n\ge1\), has distinct
vertices, so it already is its parity set.

Fix the EX orders of directed neighbors. Prescribe \(x_1\) as the
first active source. Query unqueried edges in that order until an odd
edge is found, retaining every query, and follow that odd edge.
Stop this first trail immediately on reaching another member of
\(B\). The residual-source invariant EX9 guarantees that an odd edge
is available whenever another move is required. On a finite graph
this first trail terminates. The path may revisit vertices and
uses no edge twice.

A first-pair history \(h\) records its ordered queries and bits.
Let \(K_h\) be the entire queried set, \(k_h\) its odd subset,
\(L_h=|k_h|\), \(N_h=|K_h|\), and \(x_j\) its terminal source.
Then \(\partial k_h=\{x_1,x_j\}\), and the remaining source set is
\(R_j=B\setminus\{x_1,x_j\}\). The exact EX3 cylinder calculation is
\[
 P^B(H_{\rm first}=h)
   =\frac{t^{L_h}Z_{R_j}(E\setminus K_h)}{Z_B(E)}.
\tag{SP2}
\]
There is no independent factor \(1-t\) for a zero bit. Its edge
has been deleted from the partition function in SP2.

Separately run exactly the same query rule with just the two sources
\(\{x,y\}\), rooted at \(x\), until it reaches \(y\). Denote its
terminal law by \(\pi_{x\to y}\). For \(x\ne y\),
\[
 \pi_{x\to y}(h)
    =\frac{t^{L_h}Z_\varnothing(E\setminus K_h)}
                 {Z_{\{x,y\}}(E)} .
\tag{SP3}
\]
Its visited set \(V_h\) consists of the vertices reached by the odd
trail, including \(x\) and \(y\). The other endpoint of a zero-query
edge need not belong to \(V_h\). For use with coincident labels later,
define \(\pi_{x\to x}\) to be the genuine parity-empty law: one empty
history, \(K_h=V_h=\varnothing\), \(L_h=N_h=0\).

For \(j\in\{2,\ldots,2n\}\), under \(\pi_{x_1\to x_j}\) put
\[
 A_j(B)=\{V_H\cap R_j=\varnothing\}.
\]
Because these labels are distinct, this is exactly the event that
the pair history reaches \(x_j\) before any other source of \(B\).
The full-\(B\) and pair procedures have the same next-query rule up
to such a first hit. Induction over the recorded queries shows that
their histories agree precisely on \(A_j(B)\). Each such history
event is a finite cylinder; no unseen edge is constrained.

Combining SP2 and SP3, including zero weights when the residual
sources are infeasible, gives
\[
 \boxed{\quad
 G_B=\sum_{j=2}^{2n}G(x_1,x_j)\,
       E_{\pi_{x_1\to x_j}}
          \left[1_{A_j(B)}G^{K_H}_{R_j}\right].
 \quad}
\tag{SP4}
\]
To see every normalization, the contribution of one common history
on the right is
\[
 \frac{Z_{\{x_1,x_j\}}(E)}{Z_\varnothing(E)}
 \frac{t^{L_h}Z_\varnothing(E\setminus K_h)}
      {Z_{\{x_1,x_j\}}(E)}
 \frac{Z_{R_j}(E\setminus K_h)}
      {Z_\varnothing(E\setminus K_h)}
 =G_B P^B(H_{\rm first}=h).
\]
The disjoint first-pair histories exhaust \(P^B\), proving SP4.
This establishes a fixed-even-order recursion, without dropping
the avoidance condition or replacing the residual parity law by
a vacuum law before it is completed.

## 2. Infinite free limit with a paid history tail

Now use the original critical free state \(\mu=\mu^f_{\beta_c}\) on
\(\mathbb Z^3\). For fixed finite \(K\), its actual deleted state is
\[
 d\mu_K=
 \frac{\exp(-\beta_c\sum_{e\in K}\tau_e)}
      {\mu[\exp(-\beta_c\sum_{e\in K}\tau_e)]}\,d\mu,\qquad
 \tau_e=\sigma_{e^-}\sigma_{e^+}.
\tag{SP5}
\]
This is also the free-box limit with those edges assigned coupling
zero. Its denominator is strictly positive. The finite-history
pair weights have the EX22 limit
\[
 \pi_{x\to y}(h)=
 \frac{t^{L_h}(\cosh\beta_c)^{N_h}}{G(x,y)}
    \mu\!\left[\exp\!\left(-\beta_c
                        \sum_{e\in K_h}\tau_e\right)\right],
 \qquad x\ne y .
\]
A fixed finite path joining \(x,y\) gives the positive lower bound
\(G(x,y)\ge t^{|S_{xy}|}\). Thus this formula is well-defined.

The existing HC1/HC17 theorem says that, for each fixed finite
even source set and each fixed deterministic source-selection rule,
the full EX history terminates almost surely, counting zero queries.
In particular these rooted pair laws are proper, and their query
tails \(q_{xy,N}=\pi_{x\to y}(N_H>N)\) decrease to zero. This paper
uses that completed result and does not reprove critical completion.

For clarity, pass SP4 through free boxes by first truncating each
pair history at a fixed number \(N\) of queries. There are finitely
many possible terminal histories of at most \(N\) queries. Their
cylinder weights and every fixed \(G_{R_j}^{K_h}\) converge by SP5
and the finite local formulas. In a finite box the omitted part is
nonnegative and at most
\[
 \sum_{j=2}^{2n}G_\Lambda(x_1,x_j)\,
                   \pi^\Lambda_{x_1\to x_j}(N_H>N).
\tag{SP6}
\]
Indeed \(0\le G_{R_j}^{K_h}\le1\). Completion within \(N\) queries
is a finite union of cylinders, so SP6 converges, at fixed \(N\),
to \(\sum_jG(x_1,x_j)q_{x_1x_j,N}\). Only then let \(N\to\infty\)
and apply HC. This proves SP4 in the specified infinite free state.
No nonlocal connection event was passed through weak convergence,
and no finite mean of \(N_H\) was assumed.

All these limits have fixed sources. Later, at a fixed mesh, the
countable source sums are taken using absolute summability. The
mesh limit comes last. In particular HC is not being used as a
uniform moving-source tail estimate.

## 3. Four distinct sources: an exact positive decomposition

Let \(x_1,x_2,x_3,x_4\) be distinct. For each \(j=2,3,4\), let
\(\{k,l\}=\{2,3,4\}\setminus\{j\}\), in either order. Abbreviate
\(G_{ij}=G(x_i,x_j)\), and write
\[
 D_4(\mathbf x)=G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}
                    -\mu(\sigma_{x_1}\sigma_{x_2}
                                      \sigma_{x_3}\sigma_{x_4}).
\tag{SP7}
\]
The exact \(n=2\) instance of SP4 gives
\[
 \boxed{\quad
 D_4(\mathbf x)
 =\sum_{j=2}^4G_{1j}
    \left\{G_{kl}\,\pi_{1j}(A_j^c)
       +E_{\pi_{1j}}\!
          \left[1_{A_j}(G_{kl}-G_{kl}^{K_H})\right]\right\}.
 \quad}
\tag{SP8}
\]
Here \(\pi_{1j}=\pi_{x_1\to x_j}\). Both terms are nonnegative:
the pair-correlation response DS5 integrated down to zero couplings
gives \(0\le G_{kl}^{K_H}\le G_{kl}\). Thus SP8 also proves the
four-distinct-source sign needed here.

Define the unrestricted deletion part
\[
 L_4(\mathbf x)=\sum_{j=2}^4G_{1j}
             E_{\pi_{1j}}[G_{kl}-G_{kl}^{K_H}].
\]
Algebra in SP8 then gives the more useful identity
\[
 \boxed{\quad
 D_4(\mathbf x)-L_4(\mathbf x)
     =\sum_{j=2}^4G_{1j}
           E_{\pi_{1j}}[1_{A_j^c}G_{kl}^{K_H}]
     \in
       \left[0,\sum_{j=2}^4G_{1j}G_{kl}\pi_{1j}(A_j^c)\right].
 \quad}
\tag{SP9}
\]
The remainder contains the **deleted** correlation. Replacing it
by \(G_{kl}\) is only the displayed upper bound, not an equality.
The indicators in SP8 record earlier hits of original sources;
the remaining graph can also block \(k,l\) without either of those
vertices being visited. Both mechanisms have been retained.

### Two exact NN counterexamples to shortcuts

First take the NN three-arm star with center \(o=0\) and leaves
\(u=-e_1,v=e_1,w=e_2\), all three couplings \(\beta>0\).
Use sources \(B=\{u,o,v,w\}\), rooted at \(u\), and put the
unqueried arm \(ov\) before \(ow\) at the center. A tree has a
unique parity subgraph for each feasible source set.
Here \(G_B=t^3\).

The pair history \(u\to o\) deletes \(uo\), leaving the residual
\(v,w\) correlation \(t^2\), so its contribution is \(t^3\).
The pair history \(u\to v\) visits source \(o\) before its target.
It deletes \(uo,ov\), leaving \(G^K(o,w)=t\); its contribution
without \(1_{A_v}\) would be another \(t^3\).
The pair history \(u\to w\) queries \(ov=0\) before \(ow=1\);
its residual \(o,v\) correlation is zero. Thus omitting the
avoidance event produces \(2t^3\) in place of \(t^3\).

Next take the NN four-arm star with center \(0\), leaves
\(\pm e_1,\pm e_2\), and those four leaves as sources.
Root at one leaf. The center is not a source, so every pair
history avoids the other two sources. The actual four-point
function is \(t^4\). The target that comes first in the center's
remaining neighbor order deletes just the two odd arms, and its
residual pair contribution is \(t^4\). Every later target has
already queried an earlier target's arm as zero. That deleted
arm disconnects a residual source, giving contribution zero.
The exact sum is therefore \(t^4\).

If only odd arms were deleted, all three pair targets would leave
their residual two leaves connected and yield \(3t^4\).
The full \(2t^4\) Wick deficit in this example is carried by
zero-query deletion, even though the early-hit contribution is
zero. These are finite graphs of actual NN Ising bonds, valid
also on assigning \(\beta=\beta_c(\mathbb Z^3)\); they test the
algebraic shortcuts, not the infinite-volume scaling theorem.

## 4. Coincident labels preserve one-sided control

For an arbitrary four-label tuple, reduce only spin products to
parity. Continue to use the three labelled Wick pairings and the
pair laws defined in Section 1, including the empty diagonal law.
Then \(L_4\) remains well-defined and nonnegative.

If \(x_i=x_j=z\) for one label pair \(i<j\), with complementary
labels \(k,l\), direct cancellation of that Wick term gives
\[
 D_4(\mathbf x)=2G(z,x_k)G(z,x_l).
\tag{SP10}
\]
This includes double pairs, triple coincidences and the all-equal
tuple. In the Wick pairing containing the coincident pair,
the corresponding deletion term in \(L_4\) is zero. If that
pair contains label 1, its history is empty. If it does not,
the residual pair is diagonal and both of its correlations
are one. That Wick product equals the four-spin expectation.
Each of the other two deletion terms lies between zero and its
own Wick product. Consequently
\[
 0\le D_4(\mathbf x)-L_4(\mathbf x)\le D_4(\mathbf x)
              \quad\text{whenever labels coincide}.
\tag{SP11}
\]
One must not apply the distinct-source event \(A_j\) to a
repeated-label list. SP11 is the separate algebraic argument
that permits unrestricted physical source sums.

## 5. Physical source sums and the integrated hit bound

Return to exactly the original mesh set
\(\mathcal A\subset(0,1/4]\), with \(b_a\ne0\), and set
\[
 \Phi_a(f)=b_a\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,\qquad
 q_a=\frac{a^3}{|b_a|}.
 \qquad
 \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]\le\mathfrak M,
\tag{SP12}
\]
where the fixed real Schwartz bump satisfies
\(\rho\ge0\) and \(\rho\ge1\) on \([-2,2]^3\).
This is M0/DS1, a conditional input; it has not been proved here.

Let \(g_i\ge0\), \(i=1,2,3,4\), have finite
\(\mathcal W(g_i)=\sum_{z\in\mathbb Z^3}
                    \sup_{z+[0,1)^3}g_i\), and denote this by \(W_i\).
In particular one may use \(g_i=|f_i|\) for real Schwartz tests,
without asserting that these envelopes are smooth. Put
\[
 \begin{aligned}
 C_{a,ij}&=\mu[\Phi_a(g_i)\Phi_a(g_j)],
 &C^K_{a,ij}&=\mu_K[\Phi_a(g_i)\Phi_a(g_j)],\\
 h_i(u)&=|b_a|\sum_xg_i(ax)G(u,x).
 \end{aligned}
\]
The operative M9 and DS8 bounds, and an elementary lattice count,
are
\[
 \begin{aligned}
 0\le C^K_{a,ij}\le C_{a,ij}
     &\le\mathfrak M W_iW_j,&
 h_i(u)&\le\mathfrak M q_aW_i,\\
 \sum_xg_i(ax)&\le(1+a^{-1})^3W_i
                    \le8a^{-3}W_i,&
 |b_a|\sum_xg_i(ax)&\le8q_a^{-1}W_i.
 \end{aligned}
\tag{SP13}
\]
For the count, each unit half-open cube contains at most
\((1+a^{-1})^3\) lattice points of \(a\mathbb Z^3\). No rescaled
meshes were added to M0.

Define an unnormalized positive measure on endpoints and their
actual rooted terminal histories by
\[
 d\mathsf Q_{a;ij}(x,y,h)
   =b_a^2g_i(ax)g_j(ay)G(x,y)\,\pi_{x\to y}(dh).
 \qquad
 \mathsf Q_{a;ij}(1)=C_{a,ij}.
\tag{SP14}
\]
If \(C_{a,ij}>0\), write
\(\nu_{a;ij}=\mathsf Q_{a;ij}/C_{a,ij}\).
A zero-mass term is zero and requires no normalized law.
All coincident endpoints use the empty history. These are
positive source-pair parity experiments. They are not spin
posteriors representing the signed insertion \(\sigma_x\sigma_y\).

The unrestricted physical deletion loss is
\[
 \mathcal L_a(\mathbf g)=
     \sum_{j=2}^4\int
            [C_{a,kl}-C^{K_h}_{a,kl}]\,d\mathsf Q_{a;1j},
 \qquad \{k,l\}=\{2,3,4\}\setminus\{j\}.
\tag{SP15}
\]
Each deleted state in this formula is exactly SP5. The appearance
of its covariance follows from the partition-function identity
SP4, not from conditioning the original spins on a current.
Every fixed-mesh source sum is absolutely convergent since
\(\sum_xg_i(ax)<\infty\). Tonelli applies to the nonnegative
expressions, including the countable proper history laws.

To bound a premature visit to \(x_k\), use HS10 for the actual
rooted pair history, with the diagonal convention making its
left side zero when the endpoints coincide:
\[
 G(x_1,x_j)\pi_{1j}(x_k\in V_H)
       \le G(x_1,x_k)G(x_k,x_j).
\]
For the infinite-state version, first intersect the visit event
with completion in at most \(N\) queries. It is a finite union
of cylinders, bounded by the finite-box HS10 left side.
Take the free-box limit and then \(N\to\infty\), using HC.
This obtains the displayed inequality without passing a
nonlocal visit event directly through weak convergence.
Consequently the unrestricted source sum of one such hit is
\[
 \begin{split}
 &b_a^4\sum_{\mathbf x}\prod_{i=1}^4g_i(ax_i)\,
       G_{1j}G_{kl}\,\pi_{1j}(x_k\in V_H)\\
 &\qquad\le
 |b_a|\sum_zg_k(az)h_1(z)h_j(z)h_l(z)
 \le8\mathfrak M^3q_a^2\prod_{i=1}^4W_i .
 \end{split}
\tag{SP16}
\]
The first bound is the exact factorization of the three remaining
source sums after setting \(x_k=z\): the four powers of \(|b_a|\)
leave one power after the three \(h\)'s. The second uses all four
bounds in SP13. It does not use a query-count moment.

There are two forbidden source labels in \(A_j^c\) and three
values of \(j\). Restricting a nonnegative sum to distinct
quadruples can only decrease it, so
\[
 b_a^4\sum_{\mathbf x\ {\rm distinct}}\prod_i g_i(ax_i)
       \sum_{j=2}^4G_{1j}G_{kl}\pi_{1j}(A_j^c)
 \le48\mathfrak M^3q_a^2\prod_iW_i .
\tag{SP17}
\]
The source-summed hit estimate SP16--SP17 and its use to remove
the indicator in SP9 were proposed by /root, after the author
had independently obtained the exact first-pair split SP8.
The present author checked the actual-law hypothesis, endpoint
conventions, powers of \(b_a\), and both constants. This is a
substantive collaborative contribution, not an independent review.

For collisions, sum SP10 over the union of the six events
\(x_i=x_j\). The other two sums are \(h_k,h_l\), giving
\[
 \begin{split}
 &b_a^4\sum_{\mathbf x:\ {\rm a\ collision}}\prod_i g_i(ax_i)
                                    D_4(\mathbf x)\\
 &\quad\le
 2b_a^2\sum_{i<j}\sum_z
                 g_i(az)g_j(az)h_k(z)h_l(z)\\
 &\quad\le
 16\mathfrak M^2a^3
       \sum_{i<j}\mathcal W(g_ig_j)W_kW_l .
 \end{split}
\tag{SP18}
\]
In the last line \(b_a^2q_a^2=a^6\) and the same lattice count
were used. The bound is \(O(a^3)\) under arbitrary nonzero
normalizations satisfying M0; no pure-power ansatz was used.

Let
\(\kappa_{4,a}(\mathbf g)
=\mu[\prod_i\Phi_a(g_i)]
  -C_{a,12}C_{a,34}-C_{a,13}C_{a,24}-C_{a,14}C_{a,23}\).
Summing SP9 on distinct tuples and SP11 on the remainder proves
the main one-sided estimate
\[
 \boxed{\quad
 0\le-\kappa_{4,a}(\mathbf g)-\mathcal L_a(\mathbf g)
       \le r_a(\mathbf g):=
       48\mathfrak M^3q_a^2\prod_iW_i
       +16\mathfrak M^2a^3
          \sum_{i<j}\mathcal W(g_ig_j)W_kW_l .
 \quad}
\tag{SP19}
\]
All physical source labels in SP15 and SP19 are unrestricted.
The upper error has paid both earlier source hits and collisions.

For real Schwartz \(f_i\), define the signed multilinear
\(\mathcal L_a(\mathbf f)\) by SP15 with those test functions.
This denotes an absolutely convergent signed coefficient sum,
not a new probability measure. The pointwise nonnegative
remainder just proved implies, with \(g_i=|f_i|\),
\[
 \left|-\kappa_{4,a}(\mathbf f)-\mathcal L_a(\mathbf f)\right|
       \le r_a(\mathbf g),\qquad
 |\mathcal L_a(\mathbf f)|\le\mathcal L_a(\mathbf g).
\tag{SP20}
\]
Thus positive envelopes suffice for statements about arbitrary
real mixed four-point functions.

In particular let all four tests be one nonnegative \(g\), set
\(C_a=\mu[\Phi_a(g)^2]\), and use \(\nu_a=\nu_{a;gg}\) if
\(C_a>0\). The unnormalized fourth-cumulant deficit is
\(\delta_a(g)=3C_a^2-\mu[\Phi_a(g)^4]\). Then
\[
 \boxed{\quad
 \delta_a(g)
  =3C_a\,E_{\nu_a}
       [\,C_a-\mu_{K_H}(\Phi_a(g)^2)\,]+\epsilon_a,\qquad
 0\le\epsilon_a\le
 48\mathfrak M^3q_a^2\mathcal W(g)^4+
 96\mathfrak M^2a^3\mathcal W(g^2)\mathcal W(g)^2.
 \quad}
\tag{SP21}
\]
If \(C_a=0\), every term is zero and this line uses that
convention. A dimensionless fourth-cumulant deficit can be
formed as \(\delta_a/C_a^2\) when \(C_a>0\); no lower bound on
\(C_a\) is needed for SP19 or SP21 themselves.

## 6. What a small actual exploration budget would force

For each deterministic finite history \(h\), DS9 with the actual
downward path from \(\beta\) to zero on all of \(K_h\) gives
\[
 0\le C_{a,kl}-C^{K_h}_{a,kl}
 \le\min\{C_{a,kl},\
       2\beta_c\mathfrak M^2W_kW_l\,q_a^2N_h\}.
\tag{SP22}
\]
This is a pointwise assertion about its free deleted graph and
may be integrated under SP14. It does not assert that original
spins conditioned on the history have that law. Hence
\[
 \mathcal L_a(\mathbf g)\le
 \sum_{j=2}^4 C_{a,1j}\,
 E_{\nu_{a;1j}}
   \min\{C_{a,kl},\
       2\beta_c\mathfrak M^2W_kW_l\,q_a^2N_H\}.
\tag{SP23}
\]
Zero-mass terms are again zero. The bound remains useful when
\(E_{\nu_{a;1j}}N_H=\infty\).

Suppose \(a\to0\) within the original mesh set, M0 holds,
\(q_a\to0\), and for each of the three source-pair laws with
positive mass,
\[
 q_a^2N_H\longrightarrow0
          \quad\hbox{in probability under }\nu_{a;1j}.
\tag{SP24}
\]
For any fixed \(\eta>0\), the expectation in SP23 is at most
\(2\beta_c\mathfrak M^2W_kW_l\eta+
  \mathfrak M W_kW_l\,\nu_{a;1j}(q_a^2N_H>\eta)\).
The second moments multiplying it are uniformly bounded by SP13.
Let \(a\to0\) and then \(\eta\downarrow0\). SP19 proves
\(\kappa_{4,a}(\mathbf g)\to0\), and SP20 proves
\(\kappa_{4,a}(\mathbf f)\to0\) for the corresponding signed
tests. This proves a Gaussian four-point conclusion with its
precise moving-source hypothesis. It does not by itself prove
a full Gaussian field law.

Conversely, take one nonnegative \(g\) and abbreviate
\[
 C_0=\mathfrak M\mathcal W(g)^2,\qquad
 K_g=2\beta_c\mathfrak M^2\mathcal W(g)^2,\qquad
 R_a=48\mathfrak M^3q_a^2\mathcal W(g)^4+
        96\mathfrak M^2a^3\mathcal W(g^2)\mathcal W(g)^2 .
\]
Splitting SP23 at \(q_a^2N_H=\eta\), for every \(\eta>0\),
\[
 \delta_a(g)\le R_a+3C_aK_g\eta+
                  3C_a^2\,\nu_a(q_a^2N_H>\eta).
\tag{SP25}
\]
If along a sequence \(\delta_a(g)\ge\delta_0>0\), \(a\to0\)
and \(q_a\to0\), then \(C_0,K_g>0\) and, for all sufficiently
small meshes in that sequence, \(R_a\le\delta_0/4\). Choosing
\(\eta=\delta_0/(12C_0K_g)\) in SP25 yields the explicit bound
\[
 \boxed{\quad
 \nu_a\!\left(N_H>
      \frac{\delta_0}{12C_0K_g}\,q_a^{-2}\right)
      \ge\frac{\delta_0}{6C_0^2}.
 \quad}
\tag{SP26}
\]
Thus non-Gaussianity witnessed by a nonzero fourth cumulant
cannot coexist with a vanishing actual pair-weighted dose.
The statement is quantitative and does not require a mean
exploration length.

For the target pure-power normalization \(b_a=ca^{3-\Delta}\),
\(c\ne0\), one has \(q_a^{-2}=c^2a^{-2\Delta}\).
In the target range \(\Delta>1/2\), tightness of \(aN_H\) under
each relevant \(\nu_a\), for example, would imply SP24 because
\(q_a^2N_H=c^{-2}a^{2\Delta-1}(aN_H)\).
Such a proposed macroscopic path-length estimate would force the
four-point deficit to vanish. It therefore cannot be assumed
without proof in a route seeking a nonzero Binder deficit.
The queried set is not just a simple connecting path; zero
queries and revisits can matter at precisely this step.

## 7. What remains unproved and what is not being transferred

The new identities have not established M0, \(q_a\to0\) for an
unknown normalization, any positive \(\delta_a\) limit, or the
actual distribution of \(q_a^2N_H\) under moving sources.
HC supplies proper fixed-source laws, whereas SP14 moves their
endpoints with the mesh and weights them by the exact two-point
function. Pointwise completion cannot be exchanged with that
moving-source limit.

The natural next quantitative target is the covariance loss in
SP15 or its distribution under SP14. SP19 shows why blindly
driving that loss to zero can erase the desired four-point
non-Gaussian mechanism. It also separates this issue from the
point-source early-hit term, which is already negligible after
physical source summation if \(q_a\to0\).

No sign-changing physical insertion was used as a positive
probability. The fresh deleted field in SP15 appears through an
exact normalization identity. None of the records needed for an
EX stress insertion has been discarded. The raw stress keeps its
original normalization; no compensating \(a^3\) was introduced.
The finite local-coupling response of SP15 is a separate
continuation and is not claimed in this manuscript.

## 8. Proof inputs, actual reading, and provenance

All owned inputs below are read-only at baseline
a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9.
The shared guide actually read for this batch is the saved exact
remote guide at
/workspace/scratch/85835e247d5d/batch13-remote-repository-guide.md.
The current ENTRY.md (387 lines), input/problem.md (18 lines),
and input/README.md (23 lines) were read in full.
No other unit's conclusions were needed for this proof.

| Input | Exact current Git blob | Operative use and actual reading this batch |
|---|---|---|
| [EX](source-exterior-response.md) | 47926f3cab0b801b346a5d53af03e1f469566a99 | Lines 40--278 and 405--510 read continuously: EX2--EX4 cylinder weights, Section 3 query rule, EX22--EX24 local limit and cutoff mechanism. The whole 670-line paper had also been read in batch 12. |
| [HC](source-completion-response.md) | de235532c1b5d48235e7fd14d65fe9a983cb76ff | Current lines 1--80 and 315--430 reread, including HC1/HC2, HC16--HC19 and exact zero-query completion scope. The complete HC proof and its 528-line independent review were authored/read back in batch 12; this batch reuses completion, without repeating its proof or primary-source verification. |
| [HS](history-stress-response.md) | 541a45753ca72db4e239b3e4250cdd1427b57f18 | Lines 170--430 read continuously this batch, including the complete HS9--HS13 switching/visited-vertex proof. Only HS10 is operative in SP16. The pair-root choice does not affect its proof. |
| [DS](deletion-stability-response.md) | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Lines 1--175 read continuously: DS1, complete DS5 monotonicity argument, DS8 same-mesh source bound, DS9 finite downward response. These are the operative analytic estimates. |
| [WM](ward-matching-response.md) | e1ae97ef5265ca174a2da040232b3f767c233050 | Lines 1--170 read after the first SP freeze: complete WM3--WM7 translated-box covariance/multiplicity proof behind DS8, checking its constant and original-mesh quantifiers. No new mathematical premise was added. |
| [M](moment-transfer.md) | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | Lines 1--230 read continuously: original-mesh M0/M9 transfer including nonsmooth envelopes, finite switching and pairing proof. M9 is operative; M11 was checked as the source behind HS10. |
| [MD](moment-dose-response.md) | 1f7a15210afb0ae20830bb52c0257b5895e1bf5f | Lines 1--300 read as background while screening higher-even-order alternatives. No MD theorem or upward-resolvent estimate is required by SP1--SP26. |

The current HC status-only file points to reviewed mathematical
freeze 196b3cffab9ada5d19e57c53da01db2d5173cc2f and complete
nonauthor review 7c6897d202802f909522d6277ca68d5ac8c9422b.
The HS reviewed mathematical freeze is
b08be55edc29b20434f05d4d7bddc1b8bcefdd58.
These review labels are provenance, not substitutes for the
operative proof reading listed above.

For primary context the author opened Hugo Duminil-Copin,
*Random currents expansion of the Ising model* (2016),
[author-hosted proceedings PDF](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf),
associated with [arXiv:1607.06933](https://arxiv.org/abs/1607.06933).
Actually read PDF extracted lines 0--534 continuously, including
the finite model, current/HT expansion, random-walk discussion and
the complete backbone proposition on printed pages 8--9; additionally
lines 799--1004 were returned and read, including the truncated
four-point definition and its classical current formula (24) on
printed pages 14--15. A search also exposed portions of the
switching section, but this is not a claim to have read the whole
20-page article. The author-page open date is not a publication
date. The attempted arXiv HTML-v1 endpoint was disabled; its
unavailable contents were not used.

The cited proceedings is used for primary context and priority
attribution. The exact EX query convention and SP proofs were
derived directly above. No high-dimensional triviality result,
unproved three-dimensional scaling exponent, or planar
boundary formula from that source is an input.

The first-pair recursion, infinite-limit argument, two NN
counterexamples, collision argument, source measures and budget
corollaries were developed by /root/history_stress. The
integrated hit bound SP16--SP17 and the indicator-removal route
SP9 received the substantive /root contribution recorded above.
The assigned nonauthor reviewer /root/frontier_transfer has
not read an evolving version of this paper or supplied its
derivation; full review starts only after its exact proof freeze.
Neither author checks nor /root's integration work will be
counted as that review.
