# B19: arbitrary source weights at three equal-transmission positions

Unit: **Ising 3.3.6**. Author: **/root/b19_three_source**. Date: **2026-10-11 UTC**. Status: complete author manuscript, to be frozen before complete nonparticipant review. Earlier manuscripts remain unchanged.

The retained coefficient two is proved for three source positions dividing a finite positive Ising cycle into arcs with the same product of edge tangents. The three source weights are arbitrary nonnegative numbers. The cycle can be heterogeneous, each arc can contain arbitrarily many observed vertices, and every original vertex may be observed:

\[
 \boxed{\mathcal E_I+D_0\le2K.}
 \tag{EA1}
\]

Equivalently, the three source positions have equal pair correlations in that cycle. Their common correlation can be any number in \((0,1)\); no lower correlation threshold or relation between the positive source weights is imposed. This covers weights and correlations outside B18's sufficient balance test TS2. If all three weights are positive, the proof gives a strictly positive explicit margin even in the complete-observer refinement envelope.

The main step is a symmetric three-variable quartic identity. It keeps the previously proved two-source endpoint margin and reduces the remaining mixed compensation to the actual equal-weight three-source experiment. The latter is evaluated exactly. Symmetry is used after passing to the physical source-free refinement envelope; the original finite observer array need not itself be invariant under a source permutation.

The theorem also passes to actual cactus block sources under the corresponding three-position condition. It does not prove coefficient two for arbitrary unequal source arc products, for all finite ferromagnets with M-matrix overlap precision, or for an unrestricted source support. B16's physical 256-source counterexample remains valid. The file's assigned sharpness-route name does not mean that the optimal coefficient for the new class has been determined. The complete original critical cubic-lattice scaling-limit proposition remains open.

## 1. One original law, source, and normalization

Let the original graph be a finite simple cycle of length at least three, with finite positive zero-field couplings \(J_e\), free spin summation, and edge tangents \(t_e=\tanh J_e\in(0,1)\). Fix distinct cyclically ordered source positions \(a,b,c\), and let their consecutive arc products be \(r_1,r_2,r_3\). The new condition is

\[
 \boxed{r_1=r_2=r_3=r\in(0,1).}
 \tag{EA2}
\]

The source is \(X=\alpha\sigma_a+\beta\sigma_b+\gamma\sigma_c\), with \(\alpha,\beta,\gamma\ge0\), and no source at other vertices. Keep the same original quantities throughout:

\[
 C=EX^2,\quad G_{ij}=E(\sigma_i\sigma_j),\quad
 F_i=E(X\sigma_i),\quad p_i=F_i^2,\quad
 c_{ij}=G_{ij}^2,\quad Q=c^{-1},
\]
\[
 K=\frac{3C^2-EX^4}{2},\quad
 D_0=\sum_iw_iF_i^3,\quad
 \mathcal E=p^TQp,\quad
 \mathcal H=K-D_0,\quad
 \mathcal D=\mathcal E-D_0.
 \tag{EA3}
\]

For an observation window \(I\), use \(\mathcal E_I=p_I^Tc_I^{-1}p_I\), with zero for the empty window. Every response uses the complete original source, including when every source position lies outside \(I\). Finite couplings give full spin and overlap support, so every nonempty covariance in EA3 is SPD. A nonzero source has \(C>0\). Zero sources are retained in all raw formulas, and normalization is performed only for \(C>0\).

The cycle overlap precision has nonpositive off-diagonal entries by the complete CQ proof and review. No precision sign is inferred for the critical cubic graph. The new theorem uses the actual cycle, not merely an arbitrary square-kernel matrix with that sign.

The two-arc expansion gives

\[
 G_{ab}=\frac{r_1+r_2r_3}{1+r_1r_2r_3},\quad
 G_{bc}=\frac{r_2+r_1r_3}{1+r_1r_2r_3},\quad
 G_{ca}=\frac{r_3+r_1r_2}{1+r_1r_2r_3}.
\]

The first two numerators differ by \((r_1-r_2)(1-r_3)\). Since every arc product is strictly below one, equality of all three pair correlations is equivalent to EA2. Under EA2 their common value is

\[
 g=\frac{r+r^2}{1+r^3}\in(0,1).
 \tag{EA4}
\]

Zero edge couplings are handled by deleting the zero edges and applying the previously proved forest margin. They are not inserted into the positive-cycle denominators below.

## 2. The accepted source-free refinement, with every source quantity fixed

Set \(\ell=-\log r>0\), \(L=3\ell\), \(k=\tanh(L/2)\), and \(q=1-k^2\). Place the source positions at \(0,\ell,2\ell\) on the log-length circle. All original vertices remain at their cumulative log-length positions. Define the physical two-point kernel and source response

\[
 \Gamma_L(s,x)=
 \frac{\cosh(L/2-d_L(s,x))}{\cosh(L/2)},\qquad
 F(s)=\alpha\Gamma_L(s,0)+\beta\Gamma_L(s,\ell)
                  +\gamma\Gamma_L(s,2\ell).
 \tag{EA5}
\]

At each original vertex this is exactly its original response. The complete CB proof and review establish the following finite-refinement interface. Subdivide every original edge into successively finer positive edges with the same product of tangents and put source zero at the inserted vertices. Summing those inserted path spins gives back the original joint spin law. Thus \(X,C,K,D_0\) and the original responses stay exactly fixed. The full observed energy increases by nonnegative Schur residuals and has the limit

\[
 \mathcal E_I\le\mathcal E\le\mathcal E_\infty
       =\mathscr B(F^2,F^2),
 \tag{EA6}
\]
\[
 \mathscr B(u,v)=
 \frac1{4k}\int_0^L(u'v'+4uv)\,ds
 -\frac{q}{2k(k+qL/2)}
       \left(\int_0^L u\,ds\right)
       \left(\int_0^L v\,ds\right).
 \tag{EA7}
\]

Only the finite span of the products of the three kernels in EA5 is needed. Its piecewise smooth functions have finite integrals; source derivative jumps are included. EA7 follows from CB's Riemann-sum argument on that span exactly as it does for the two-source span in CB37. The finite identities used before passing to the limit justify the covariance-column evaluations below.

The circle is a device for bounding actual finite source-free refinements. It is not a new Ising spin law, a replacement covariance for the original observation experiment, or a scaling limit of the prescribed critical model. In particular, \(\mathcal E_\infty\) is an upper bound on the original energy while its \(K,D_0,C\) are still the unchanged original source quantities.

Write

\[
 R_\infty(\alpha,\beta,\gamma)
       =2K(\alpha,\beta,\gamma)-D_0(\alpha,\beta,\gamma)
                         -\mathcal E_\infty(\alpha,\beta,\gamma).
 \tag{EA8}
\]

Then the actual finite-window remainder is at least \(R_\infty\).

## 3. The full three-variable compensation reduces to one equal-weight value

The rotations and reflections of the circle that permute \(0,\ell,2\ell\) act as every permutation of these three points. They preserve \(\Gamma_L\), the integrals and derivative form in EA7, and the original three-source joint law determined by its equal pair correlations and spin flip. Therefore \(R_\infty\) is a symmetric homogeneous quartic in the three source weights. The original finite observer array need not have these symmetries.

There is no pure fourth-power term: with just one source, \(\mathcal E_\infty=D_0=K\) equals that weight's fourth power. To determine the coefficient of \(\alpha^3\beta\), put \(u=\Gamma_L(\cdot,a)\), \(v=\Gamma_L(\cdot,b)\). At every finite refinement, \(u^2\) is the covariance column at \(a\). Thus its inverse-form pairing with any retained data vector is evaluation at \(a\). Passing to EA7 gives

\[
 \mathscr B(u^2,u^2)=1,\quad
 \mathscr B(u^2,v^2)=g^2,\quad
 \mathscr B(u^2,uv)=\mathscr B(v^2,uv)=g.
 \tag{EA9}
\]

The \(\alpha^3\beta\) coefficients in \(K,D_0,\mathcal E_\infty\) are respectively \(4g,3g+g^3,4g\), using the repeated-spin identity \(\sigma_a^2=1\). Hence its coefficient in \(R_\infty\) is

\[
 h=g(1-g^2)>0.
 \tag{EA10}
\]

This is the same endpoint coefficient as in the accepted CM two-source proof. Let

\[
 A_2=R_\infty(1,1,0),\qquad A_3=R_\infty(1,1,1).
 \tag{EA11}
\]

The complete CM theorem applies to every finite refinement with the two retained source positions. Their complementary arcs have lengths \(\ell\) and \(2\ell\), which need not be balanced. Its uniform bound passes to the EA7 limit, so \(A_2\ge0\). This uses the arbitrary two-position CM result, not the older balanced-pair CB result.

The only remaining symmetric quartic types are
\(\alpha^2\beta^2+\beta^2\gamma^2+\gamma^2\alpha^2\) and
\(\alpha\beta\gamma(\alpha+\beta+\gamma)\). Their coefficients are fixed by \(A_2,A_3\). Expanding gives the exact identity

\[
 \boxed{\begin{aligned}
 R_\infty(\alpha,\beta,\gamma)
 ={}&h\sum_{\{u,v\}\subset\{\alpha,\beta,\gamma\}}
                         uv(u-v)^2\\
 &+\frac{A_2}{2}\bigl[
      (\alpha\beta-\beta\gamma)^2+
      (\beta\gamma-\gamma\alpha)^2+
      (\gamma\alpha-\alpha\beta)^2\bigr]\\
 &+\frac{A_3}{3}\alpha\beta\gamma(\alpha+\beta+\gamma).
 \end{aligned}}
 \tag{EA12}
\]

The sum uses the three unordered pairs of labeled weights, including equal numerical values as separate labels. One direct check is to write the pre-square polynomial as

\[
 h\sum_{\{u,v\}}(u^3v+uv^3)
 +(A_2-2h)\sum_{\{u,v\}}u^2v^2
 +(A_3/3-A_2)\alpha\beta\gamma(\alpha+\beta+\gamma).
\]

Also,
\(\sum_{\{u,v\}}u^2v^2-\alpha\beta\gamma(\alpha+\beta+\gamma)\)
equals one half of the three squares in EA12. This verifies every multiplicity.

Thus the full three-source inequality follows from \(A_3\ge0\), together with the previously paid \(A_2\ge0\). This identity pays the mixed terms globally. It does not assert that any individual \(\alpha^2\beta\gamma\) coefficient is nonnegative. All terms and the two-source input concern the same physical source kernels and the same refinement form.

## 4. The original equal-weight moments

In this section only, take the actual source weights to be \((1,1,1)\). By the three equal pair correlations,

\[
 C_3=3+6g,\qquad EX_3^4=21+60g,
\]
\[
 K_3=3+24g+54g^2,\qquad
 D_{0,3}=3(1+2g)^3,\qquad
 \mathcal H_3=6g(1-g)(1+4g).
 \tag{EA13}
\]

For example, the fourth moment has three pure terms, eighteen \(2+2\) terms, twenty-four \(3+1\) correlation terms, and thirty-six \(2+1+1\) correlation terms. This gives \(21+60g\) without importing a fourth-cumulant formula for an infinite or changed source.

Put \(f=1+2g\). The equal-weight response is \(\ell\)-periodic. On any open source arc,

\[
 F(s)=f\frac{\cosh(s-\ell/2)}{\cosh(\ell/2)}
       \qquad(0<s<\ell).
 \tag{EA14}
\]

It solves \(F''=F\) and has equal endpoint values \(f\); uniqueness of this two-point boundary problem proves the formula. The source jump also gives \(f=k\coth(\ell/2)\), consistently with EA4. Define

\[
 U_0=\frac{f^2}{\cosh^2(\ell/2)},\qquad
 J_2=\int_0^{3\ell}F^2\,ds
          =\frac{3U_0}{2}(\ell+\sinh\ell),\qquad
 M_0=k+\frac{3q\ell}{2}.
 \tag{EA15}
\]

On each open arc, \(F^2-(F')^2=U_0\). At each of the three source points \(F'\) jumps by \(-2k\). For \(p=F^2\), therefore,

\[
 (-\partial_s^2+4)p
       =2U_0+4kf\sum_{j=0}^{2}\delta_{j\ell}.
 \tag{EA16}
\]

Multiplication by continuous \(p\), summation of integration by parts on the arcs, and EA7 now give exactly

\[
 \mathcal E_{\infty,3}
 =D_{0,3}+\frac{U_0J_2}{2k}
                   -\frac{qJ_2^2}{2kM_0},\qquad
 \mathcal D_{\infty,3}
 =\frac{J_2}{2k}\left(U_0-\frac{qJ_2}{M_0}\right).
 \tag{EA17}
\]

The three delta contributions are \(3f^3=D_{0,3}\). Omitting them or halving their derivative jump would change the retained margin. The negative rank-one term is also kept.

## 5. A positive scalar numerator, with all parameters physically constrained

Set

\[
 b=\tanh(\ell/2),\qquad z=b^2\in(0,1),\qquad
 a=\frac{\operatorname{atanh}b}{b}.
 \tag{EA18}
\]

Then \(\ell=2ba\). The triple-angle identities give

\[
 k=\frac{b(3+z)}{1+3z},\quad
 q=\frac{(1-z)^3}{(1+3z)^2},\quad
 f=\frac{3+z}{1+3z},\quad
 g=\frac{1-z}{1+3z}.
 \tag{EA19}
\]

In particular, \(a\) is not an independent positive parameter. It has the physical value in EA18. Put

\[
 M=(3+z)(1+3z)+3(1-z)^3a>0,
\]
\[
 T(z)=3-93z+33z^2-7z^3,\qquad
 N=(3+z)(1+22z-7z^2)+(1-z)T(z)a.
 \tag{EA20}
\]

Substituting EA15 and EA19 into EA17 and subtracting from twice EA13 yields

\[
 \boxed{
 A_3=2\mathcal H_3-\mathcal D_{\infty,3}
   =\frac{24z(1-z)}{(1+3z)^3}\frac{N}{M}.}
 \tag{EA21}
\]

Here are intermediate identities that permit a direct normalization check:

\[
 U_0=f^2(1-z),\quad
 J_2=3U_0b\left(a+\frac1{1-z}\right),\quad
 M_0=\frac{bM}{(1+3z)^2},
\]
\[
 k-\frac{3q}{2}\sinh\ell
       =\frac{16bz}{(1+3z)^2},\qquad
 \mathcal H_3=\frac{24z(1-z)(5-z)}{(1+3z)^3}.
\]

It follows that

\[
 \mathcal D_{\infty,3}
 =\frac{24z(1-z)}{(1+3z)^3}
       \frac{(3+z)^3[1+(1-z)a]}{M}.
\]

Consequently the numerator before expanding is
\(2(5-z)M-(3+z)^3[1+(1-z)a]\), which expands to \(N\) in EA20.

The physical logarithmic parameter satisfies the elementary bound

\[
 a=\int_0^1\frac{dt}{1-zt^2}
   =1+\sum_{n\ge1}\frac{z^n}{2n+1}
   \le1+\frac{z}{3(1-z)}.
 \tag{EA22}
\]

Every term is nonnegative and the power series converges for \(0<z<1\). This bound is used only when the coefficient \(T(z)\) is negative.

If \(T(z)\ge0\), then
\(N\ge(3+z)(1+22z-7z^2)\ge3\).
If \(T(z)<0\), multiplication of EA22 by its negative coefficient reverses the comparison and gives

\[
 N\ge\frac23
        [9-42z+144z^2-54z^3+7z^4].
\]

The polynomial in brackets has the explicit positive decomposition

\[
 90\left(z-\frac7{30}\right)^2+\frac{41}{10}
       +54z^2(1-z)+7z^4\ge\frac{41}{10}.
\]

Thus both cases imply

\[
 \boxed{N\ge\frac{41}{15}>0,\qquad
 A_3\ge
 \frac{328}{5}
 \frac{z(1-z)}{(1+3z)^3M}>0.}
 \tag{EA23}
\]

No sign test on independently varied \(a,z\), numerical parameter search, or omitted logarithmic term is used. The fixed symbolic checker verifies the rational identities in EA19–EA23; the proof of their inequality is the elementary constrained argument above.

Combining EA6, EA12 and EA23 proves EA1 and the explicit lower bound

\[
 \boxed{
 2K-D_0-\mathcal E_I
 \ge\frac{328}{15}
       \frac{z(1-z)}{(1+3z)^3M}
       \alpha\beta\gamma(\alpha+\beta+\gamma).}
 \tag{EA24}
\]

The two additional nonnegative terms in EA12 may also be retained. The displayed bound is strict for three positive source weights at every fixed \(0<r<1\). With one or two positive weights, the complete CM result already supplies the appropriate conclusion, and no division by a vanishing weight or residual is made.

## 6. Actual cactus sources and the one original normalization

Let the original positive-edge graph be a finite cactus. For each cycle block \(B\), deleting its cycle edges leaves a component \(T_i^B\) attached at each \(i\in B\). Its actual effective source is

\[
 v_i^B=\sum_{x\in T_i^B}w_xG_H(i,x)\ge0.
 \tag{EA25}
\]

The complete CC proof and review establish that this source gives the unchanged original response \(F_i\) on the isolated cycle. It need not have the original source law or variance. The three raw quantities \(\mathcal E,K,D_0\) have the same articulation subtraction \(\sum_i(d_i-1)F_i^4\). Hence

\[
 2K-\mathcal E-D_0
   =\sum_B(2K_B-\mathcal E_B-D_{0,B}).
 \tag{EA26}
\]

Bridge blocks have their already proved nonnegative retained remainder. Every cycle with at most two positive effective positions has the CM margin. A cycle with exactly three positive effective positions has the new margin when their consecutive tangent products agree. Therefore

\[
 \boxed{\mathcal E_I+D_0\le2K}
 \tag{EA27}
\]

on every finite cactus satisfying those actual effective-source alternatives, with no factor depending on its cycle count. Disconnected components add before normalization. An isolated vertex has \(\mathcal E=K=D_0=w_i^4\), and a source-free component contributes zero.

For a nonzero original source, divide only now by its one \(C^2\). With \(\delta=K/C^2\), the credited CQ theorem identifies the signed linear, nonnegative linear, admissible diagonal, and obstacle optima on every window. Thus

\[
 \mathcal O(c_I,p_I/C)=\frac{\mathcal E_I}{C^2}
       \le 2\delta-\frac{D_0}{C^2}.
 \tag{EA28}
\]

The source insertion is complete, even if the window omits every original source position. Neither a block variance nor an observer-truncated source replaces \(C\) or \(D_0\). The actual block-source condition is additional geometry; it has not been established for the original critical cubic graph or its Gaussian source family.

## 7. One new exact finite-law certificate

The single new program has two fixed components: symbolic verification of the displayed scalar and symmetric-quartic identities, and one original six-spin law. It is not a graph scan or a parameter search.

Take a six-cycle with ordered tangents
\((2/3,3/4,2/3,3/4,2/3,3/4)\).
Put source weights \(1,2,3\) at vertices \(0,2,4\), respectively, and source zero at \(1,3,5\). Every original vertex is observed. The three arc products are \(1/2\), and every source-pair correlation is \(2/3\). B18's ordered source-pair test TS2 fails. There are six source-or-observer positions on the cycle, so the older at-most-three-retained-port representation is not the source of this conclusion.

The program enumerates the 64 original states with the positive weight
\(\prod_e(1+t_e\sigma_i\sigma_j)\).
It computes original moments, \(G,c,Q,F,p\), and the energy by rational arithmetic. The full and source-free window remainders are

\[
 2K-\mathcal E-D_0
       =\frac{1003199644}{62457075}>0,\qquad
 2K-\mathcal E_{\{1,3,5\}}-D_0
       =\frac{905284967}{4461480}>0.
\]

Using the same already enumerated law and its covariance, the equal three-source and equal two-source remainders are \(63692/92529\) and \(24649444/811941975\). Rotation by two vertices, together with the common covariance-column coefficient \(h\) in EA10, makes this finite array's quartic symmetric on its three source labels. The exact check verifies
\(R(1,2,3)=20h+13R(1,1,0)+12R(1,1,1)\),
the specialization of EA12.

The [program](../check/batch19-three-source-equal-arcs.py), [complete exact result](../check/batch19-three-source-equal-arcs.json), [first run log](../check/batch19-three-source-equal-arcs-run-01.txt), and [execution history](../input/batch19-three-source-execution-history.json) retain both components. There was exactly one mathematical program invocation; it passed on its first invocation. The required SymPy dependency was installed by uv during that invocation. No prior checker, prior state enumeration, random sample, old failure model, or continuum numerical integration was rerun. The finite calculation checks identities and the original-law scope; the analytic proof establishes the full parameter theorem.

## 8. Unresolved routes and the exact new boundary

The arbitrary unequal-arc three-source problem remains open. The B18 reduced charges give its exact retained quartic, but their separate pointwise coefficient-two brackets can be negative. The current proof uses the full three-source permutation symmetry of the refinement form to combine all mixed terms. Without that symmetry, its single coefficient \(A_3/3-A_2\) becomes three different mixed coefficients, and EA12 does not follow.

A local squared-distance observation also did not close the general problem. Away from source positions, the CQ column equations express a reduced pair charge as a nonnegative sum of squared response-ratio differences. Merely requiring such squared-distance form still does not make the coefficient-two bracket positive. For three formal source contributions \(f=(1,1,1/3)\) and formal positive ratio values \(r=(3,1,2)\),

\[
 \sum_{\{a,b\}}f_af_b(r_a-r_b)^2
       \bigl[(f_a-f_b)^2+
                   f_c\{5f_c-2(f_a+f_b)\}\bigr]
       =-\frac{34}{27}<0,
\]

where \(c\) is the third label. These numbers are not claimed to satisfy the simultaneous covariance-column equations of any actual Ising model. The calculation rules out only that relaxed pointwise sign argument. It is not a physical counterexample, a new general sharp constant, or a replacement for B18's legitimate \(7/3\) theorem.

No uniform neighborhood of EA2, no comparison making equal arc products extremal among all triples, and no sufficient coefficient independent of arbitrary source support is asserted. The earlier two-source result remains valid without any positional balance. The new three-source result has a positional condition and permits arbitrary weights. B18's different source-balance class and its support-dependent coefficients retain their own scopes. B16's many-source failure is unaffected.

## 9. Sources, formation, and adoption

The complete local root AGENTS.md and the own ENTRY.md, input/problem.md, and input/README.md were read before the investigation. Root then identified a newer remote guide at the frozen current intake ref \(10ca00b79a25321da9d5e850f9a72963e11e7dde\). That entire current guide was read directly and preserved in the new intake. It keeps exploration inside its unit, the guide read-only, AGENTS2 unread, and Python execution through uv. The earlier local guide was left unchanged.

The complete actual mains and complete designated reviews for TS, CM, CQ, CB, CC, and CF were read. Their byte-exact local bodies, read ranges, SHA256 and Git-blob identities, and comparison with the frozen current own-unit tree are in the [source index](../input/batch19-three-source-source-index.json). TS supplies the previous three-source boundary; CM supplies the arbitrary two-source margin; CQ supplies the actual cycle/cactus precision and window optimization; CB supplies only its finite source-free refinement and physical integral form in the new proof; CC supplies the actual source and common-counterterm assembly; CF supplies the retained unrestricted-source failure and its scope.

The current remote own direction prefix and peer 3.3.4 README prefix were read for routing. Complete filename trees for 3.3.2, 3.3.3, 3.3.4 and 3.3.10 were inspected with a recorded finite-compensation filter. Their current root-moment, clock and source-normalizer routes do not themselves become premises here. Those inspections do not constitute complete semantic reading of the peer units or proof of repository-wide novelty. Exact routing and the current guide are in the [remote intake](../input/batch19-three-source-remote-intake.json). No new external primary theorem is needed for the new calculation, and no fresh whole-ancestry or literature-priority audit is claimed.

Root assigned the finite compensation question and supplied the frozen intake ref, publication boundary and source-routing information. Root did not supply the equal-arc reduction, symmetric quartic identity, equal-source integral calculation, constrained logarithmic estimate, example, or proof repair. These were derived in this branch before their announcement. The complete manuscript and its evidence are frozen in the [author freeze](../input/batch19-three-source-author-freeze.json) before a distinct nonparticipant reviews the whole result. Current source reading is not another independent review vote on TS or its ancestors.

In field-theory language, the result pays the squared-response projection through the original connected fourth response while retaining the complete local source insertion, for three equicorrelated source sites on one resolved loop and their compatible cactus assemblies. It does not establish a positive critical fourth amplitude, pure-power normalization, full real-mesh field convergence, all Schwartz mixed moments, non-Gaussianity, the complete OS package, clustering, smooth distinct-point kernels, or full admissible Möbius covariance for the original three-dimensional model.
