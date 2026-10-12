# Complete positive two-current components with a fixed even number of marks

Ising 3.3.2. Date: 2026-10-12 UTC. Formation author: `thermal_frontier`.
Research batch 108. This strengthening was discovered while checking
[EN](even-source-native-component-localization.md). The complete independent
review by `component_localization_review` gives it a separate verdict for
its stronger positive-current observable; see [the review and reception](review-even-source-component-localization.md).
Root read this complete proof and the complete review and accepts their
stated boundary. Root participated in formation and is not an independent reviewer.

The same selected ghost layer used in EN10 retains an unrestricted
original vacuum current as its second current. Consequently the event
inside that layer can be the exit of the **positive** marked components
of the original sourced-plus-vacuum pair, not just the odd components of
its first current. The exact deletion factorization for the positive
record uses the current partition \(z_0\), squared. Its insertion
ratios are increasing by GKS, so that record also has a one-sided exact
deletion comparison. The conclusion remains an absolute-TV localization;
it does not by itself estimate an unbounded LNR deletion loss.

## 1. Actual record and its finite reflection bound

Fix \(m\ge1\). In a finite graph \(H\), draw the \(2m\) ordered marks
with the exact prior EN1,
\[
 \pi(\boldsymbol x)
 =\frac{\prod_iw_{x_i}\,E_H\sigma_{A(\boldsymbol x)}}{Q_m},
 \qquad Q_m=E_HM_w^{2m},\quad A(\boldsymbol x)=\triangle_i\{x_i\}.
\]
Given the marks, take one original current \(n_1\) with boundary
\(A(\boldsymbol x)\) and an independent original vacuum current
\(n_2\). Their full joint mass is ES5 at \(k=2\):
\[
 \frac{\prod_iw_{x_i}}{z_0(H)^2Q_m}
       \omega_J(n_1)\omega_J(n_2)
       \mathbf1_{\partial n_1=A(\boldsymbol x),\,\partial n_2=\varnothing}.
 \tag{PC1}
\]
Let \(\mathcal G\) have occupied edges \(e\) for which
\(n_{1,e}+n_{2,e}>0\). Retain
\[
 r_+=(\boldsymbol x,C_+,\kappa_1,\kappa_2),\qquad
 C_+=\bigcup_i C_{\mathcal G}(x_i),\qquad
 \kappa_j=n_j|_{E(C_+)}.
 \tag{PC2}
\]
Thus every retained component contains a mark; every internal integer
count in both original currents is recorded. Marks that repeat or cancel
in the source boundary, marked singletons, and disjoint marked positive
components remain in the output. Call this record law
\(\mathsf Q^{(m),+}_{H,w}\).

Use the reflected finite graph \(H=A\sqcup B\sqcup\theta A\), source
\(w\) supported in \(A\), reflected moment \(C_\theta\), variance
\(V\), and augmented ghosts from EN6--8. In two augmented vacuum
currents, select the same layer as EN10: the first current has total
\(2m\) on \(g\)-edges and zero on \(\theta g\)-edges; the second
has zero on all ghost edges. Conditional on its ordered multiplicities,
the original parts are precisely the sourced current and independent
vacuum current in PC1.

If any component in PC2 hits \(B\), take one of its marks. Its positive
ghost edge joins it to \(g\), even when its multiplicity is positive
even. The original positive path in \(n_1+n_2\) then connects \(g\)
to \(B\) in the augmented positive union. All outside-layer terms are
nonnegative, and P331 (14) applies at \((g,g)\). Thus, writing
\(p_m^+(B)=\mathsf Q^{(m),+}_{H,w}(C_+\cap B\ne\varnothing)\),
\[
 Z_h^{-2}\frac{h^{2m}Q_m}{(2m)!}\,p_m^+(B)
 \le\mathbb P_{H_h}^{\varnothing,\varnothing}(g\leftrightarrow B)
 \le2N_h/Z_h.
 \tag{PC3}
\]
The left side has exactly the same base and augmented current partitions
as EN10. The event now depends on both original currents. It is still
measurable on that selected layer, and no law of the second original
vacuum current has been changed.

The same Wick comparison and \(Q_m\ge V^m\), evaluated at
\(h=V^{-1/2}\), give
\[
 \boxed{p_m^+(B)\le\min\{1,A_mC_\theta/V\},\qquad
             A_m=2e^4(2m)!.}
 \tag{PC4}
\]
For \(m=1\), applying P331 (14) directly before contracting the two
original marks also gives this conclusion, with the better constant 2.
The ghost argument handles all marked components for general fixed \(m\).

## 2. The current partition, not the even-parity partition

For a complete legal record PC2 all counts crossing \(C_+\) vanish in
both currents. Both outside currents have empty source, since all marks
were included. Consequently the exact factorization of PC1 is
\[
 \boxed{
 \mathsf Q^{(m),+}_{H,w}(r_+)
 =\frac{\prod_iw_{x_i}}{Q_{H,m}(w)}
       \prod_{j=1}^2\omega_J(\kappa_j)
       \left[\frac{z_0(H\setminus C_+)}{z_0(H)}\right]^2.}
 \tag{PC5}
\]
No cosh factor on crossing edges should be restored: those edge counts
are exactly zero and their current weight is one. The partitions in PC5
are \(z_0\), the normalized spin/current partitions, not \(Z_{\rm ev}\).

For every \(v\notin U\), the precise insertion identity is
\[
 \frac{z_0(U\cup\{v\})}{z_0(U)}
 =\prod_{e\in E(v,U)}\cosh J_e
       \sum_{\substack{F\subset E(v,U)\\|F|\ {\rm even}}}
           t^F\langle\sigma_{\partial_UF}\rangle_{U,0}.
 \tag{PC6}
\]
It follows either by summing the spin at \(v\) or by the relation
\(z_0=Z_{\rm ev}\prod_e\cosh J_e\). On enlarging \(U\), old
correlations increase by GKS, new terms are nonnegative, and the new
cosh factors are at least one. Therefore the insertion ratio is
increasing. For arbitrary \(C_+\subset D\subset H\),
\[
 \frac{z_0(H\setminus C_+)}{z_0(H)}
 \le\frac{z_0(D\setminus C_+)}{z_0(D)}.
\]
Since \(Q_{D,m}(w\mathbf1_D)\le Q_{H,m}(w)\), PC5 gives
\[
 \mathsf Q^{(m),+}_{H,w}(r_+)
 \le\frac{Q_{D,m}(w\mathbf1_D)}{Q_{H,m}(w)}
                      \mathsf Q^{(m),+}_{D,w\mathbf1_D}(r_+)
 \le\mathsf Q^{(m),+}_{D,w\mathbf1_D}(r_+),\quad C_+\subset D.
 \tag{PC7}
\]
Here \(w\mathbf1_D\ne0\), but source mass outside \(D\) is allowed.
It follows by summing the one-sided difference on this common countable
record space that
\[
 \boxed{
 \begin{split}
 \|\mathsf Q^{(m),+}_{H,w}-\mathsf Q^{(m),+}_{D,w\mathbf1_D}\|_{\rm TV}
 &=\mathsf Q^{(m),+}_{H,w}(C_+\not\subset D),\\
 0\le1-\frac{Q_{D,m}(w\mathbf1_D)}{Q_{H,m}(w)}
 &\le\mathsf Q^{(m),+}_{H,w}(C_+\not\subset D).
 \end{split}}
 \tag{PC8}
\]
Unlike parity records, there are countably many inside records even in
a fixed finite \(D\), because internal integer counts are unbounded.
Countability suffices for this exact finite identity.

## 3. Local counts and the critical volume passage

The compact-source critical argument uses the same original torus and
the same six reflections as EN12. PC4 gives, at fixed \(N,R,w\),
\[
 \mathsf Q^{(m),+}_{T,w}(C_+\not\subset D_R)
 \le\frac{A_m}{V_T}\sum_{i,s,a,b}w_aw_bG_T(a,\theta_{i,s}b).
 \tag{PC9}
\]
To pass to the original positive-current law one needs actual local count
convergence, rather than only EN13's parity-cylinder formula. It follows
directly from the same spin convergence, with an explicit tightness check.

For a fixed finite edge set \(F\), fix nonnegative integer patterns
\(k_1,k_2\) on \(F\), put \(A_1=A(\boldsymbol x)\),
\(A_2=\varnothing\), and write
\(\omega_{J,F}(k)=\prod_{e\in F}J_e^{k_e}/k_e!\).
The joint law before the PC2 projection obeys the exact finite identity
\[
 \begin{split}
 &\mathscr P^{(m,2)}_{H,w}
     (\boldsymbol x,n_1|_F=k_1,n_2|_F=k_2)\\
 &=\frac{\prod_iw_{x_i}}{Q_{H,m}(w)}
      \prod_{j=1}^2\left\{
         \omega_{J,F}(k_j)
         E_H\left[\sigma_{A_j\triangle\partial k_j}
                   e^{-\sum_{e\in F}J_e\sigma_e}\right]\right\}.
 \end{split}
 \tag{PC10}
\]
Fixing the counts on \(F\) and summing the remaining current produces
\(z_{A_j\triangle\partial k_j}(H\setminus F)\); division by
\(z_0(H)\) gives the indicated local spin expectation. This proves
PC10, including all even counts and repeated marks.

For positive increments \(c\) on \(F\), current expansion also gives
\[
 \begin{split}
 E_{\mathscr P^{(m,2)}_{H,w}}
       \prod_{e\in F}(1+c_e/J_e)^{n_{1,e}+n_{2,e}}
 &=\left[\frac{z_0(J+c)}{z_0(J)}\right]^2
                    \frac{Q_{J+c,m}(w)}{Q_{J,m}(w)}\\
 &\le e^{2\sum_ec_e}
       \frac{(\sum_xw_x)^{2m}}{(\sum_xw_x^2)^m}.
 \end{split}
 \tag{PC11}
\]
For the critical original graph all \(J_e=\beta_c>0\), so this is a
uniform local exponential count bound in both torus and free outer
volumes. At a fixed compact nonzero source the displayed right side is
finite and independent of the outer volume.

Critical uniqueness and PC10 give convergence of every fixed count atom;
PC11 prevents probability from escaping to infinite local counts. The
resulting compatible finite-edge laws define the same entire original
marked-current law as ES's free exhaustion. In particular every bounded
event of finitely many edge counts has the claimed limit.

The positive exit in PC9 is such a local event: an exiting component has
a first positive path from one mark to a face, witnessed using only the
edges of \(\Lambda_R\). Pass \(T\to\infty\) at fixed \(N,R,w\),
then apply EN15's MMS/sliding/positive-cone estimates to the right side.
This gives
\[
 \boxed{
 e^{(m),+}_{c,w}(R)
 :=\mathsf Q^{(m),+}_{c,w}(C_+\not\subset D_R)
 \le\min\{1,C_mN/(R-N)\}.}
 \tag{PC12}
\]
The constants may be the same as in EN16. In particular, only after this
fixed-parameter volume passage, let \(R\to\infty\) at a fixed compact
source to obtain finiteness of \(C_+\) almost surely.

For a fixed complete positive record, all its internal counts and its
zero crossing counts form a finite count cylinder. Thus PC7 passes from
free outer boxes to each such record by PC10--11. Both limiting record
laws are probabilities on the countable space of finite records. Summing
the one-sided pointwise inequality proves PC8 in the infinite critical
reference law. An interchange of an unbounded count sum with a volume
limit is not used.

## 4. Full-source and local-coupling scope

All original ordered marks remain in PC2. Thus the conditional source
tail identity is still exactly EN19, with normalizer \(Q_m(w)\); the
source-coefficient Wick estimate EN20 is unchanged. At a fixed summable
nonnegative source, truncate first, perform the outer-volume passage,
and then restore the source. This proves finiteness and PC8 for the full
source. For a fixed Schwartz profile, EN21 gives
\[
 e^{(m),+}_{c,r_N}(R)\le C_{m,r}(R/N)^{-1/2}
 \quad\text{for sufficiently large }N,R/N.
 \tag{PC13}
\]

For the finite local change in internal \(D_R\) couplings, use ES with
\(k=2\). Its strictly positive local density transfers the just-proved
critical component finiteness at every fixed physical parameter value.
Its source-uniform entire-current TV error
\(\alpha^{(m,2)}_{R,\delta}\) bounds the record error and the change
of the exit event. Pass the arbitrary-graph comparison PC7 through fixed
free outer volumes as above. Therefore
\[
 \boxed{
 \|\mathsf Q^{(m),+,\mathrm f}_{R,\delta,w\mathbf1_{D_R}}
              -\mathsf Q^{(m),+}_{c,w}\|_{\rm TV}
 \le e^{(m),+}_{c,w}(R)+2\alpha^{(m,2)}_{R,\delta}.}
 \tag{PC14}
\]
Every model on the left is the actual sourced-plus-vacuum experiment in
a genuine free box at homogeneous coupling \(\beta_c+\delta\), with
its own source moment and current normalizers. The infinite comparison
law is critical; the intermediate perturbed infinite law differs from it
only on the finitely many internal edges.

ES gives \(\alpha^{(m,2)}_{R,\delta_R}\to0\) whenever
\(\delta_RR^2=o(h(R))\). Applying the already explicit HF/EN27 schedule
at the box scale gives convergence in PC14 for every fixed \(m\),
uniformly over sources supported in \(\Lambda_N\), or for each fixed
full nonnegative Schwartz profile. No statement here is uniform in a
growing \(m\), or in an uncontrolled full-source spatial tail.

The theorem localizes the actual positive components needed for
sourced-plus-vacuum geometry questions within the stated source and scale scope.
Absolute TV alone does not bound expectations of unbounded normalized
component masses or LNR's inverse-loss factor \(r^{-1/2}\) under its
susceptibility-weighted root prior. No such moment
bound, relative rare-event approximation, positive Binder defect, or
homogeneous infinite supercritical statement is inferred from PC14.

## Direct proof boundary

This addendum uses the actual pinned P331 finite reflected screen and
critical lattice inputs identified in EN's source item 1; the complete
P331 body was read. Its finite graph factorization and count-cylinder
identities PC1--11 are derived explicitly here. The local thermal
consequence uses ES's full \(k=2\) theorem and HF's schedule at the
source boundaries already recorded in EN. The new EN ghost argument and
this positive extension have each received their own complete independent
verdict in the review linked above.

The EN version that led to this observation had Git blob
`5dfc80404c7bc2317ad63a594fe621456a0ee4fe`. Its updated source-only v2 is
`intake/thermal_frontier/even-source-native-component-localization.md`,
32,467 bytes, SHA-256
`2cc5bf41cd164f647c1634bcb30f2dcb61d8cbd5994dd495576bd103d1d57fc3`,
Git blob `5dc2cbef35100af752c243dde44e1fa5bd6b93bb`. That v2 adds the
actually read published ES and HF pins without changing EN1--28. The
present positive-current manuscript has been reviewed separately; the
original formation identities are preserved in the review binding.
