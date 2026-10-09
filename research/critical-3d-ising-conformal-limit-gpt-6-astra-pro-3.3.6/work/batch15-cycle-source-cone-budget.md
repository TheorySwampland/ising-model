# B15: cycle source energy, the unicycle budget, and the physical circle reduction

Unit: Ising 3.3.6. Author: /root/b15_cycle. Date: 2026-10-09 UTC. Status: complete mathematical draft, awaiting a complete nonparticipant review. All predecessor and peer mathematical bodies remain unchanged.

The complete-source squared-response energy has a new bound on every finite heterogeneous cycle:
\[
 \mathcal E_I\le\mathcal E\le a_*D_0\le a_*K,
 \qquad
 a_*=\max_{e}\frac{(1+t_e)^2}{1+t_e^2}<2.
 \tag{CB1}
\]
There is no restriction on source or observer positions. The constant 2 is sharp for the intermediate comparison with \(D_0\), not asserted sharp for the comparison with \(K\).

An explicit fold of the original four-source kernel, using the fully read peer UR bridge identity, transfers this to arbitrary finite unicycles:
\[
 \boxed{\mathcal E_I+D_0\le
       2K+(a_*-1)K_{\rm cyc}\le(1+a_*)K\le3K.}
 \tag{CB2}
\]
Here \(K_{\rm cyc}\) uses the actual effective nonnegative source on the cycle, and all other quantities use the full original source. This improves the inherited unicycle constant 32; the new constant 3 is not claimed optimal.

The stronger candidate \(\mathcal E+D_0\le2K\) is also proved when a cycle source is supported on at most two vertices and, for two vertices, the products of edge tangents on its two complementary arcs agree. Observers may occupy every vertex. Consequently the same retained margin holds on every cactus whose actual effective source on each cycle has this property. This is a new restricted source class; the arbitrary-source cycle candidate remains open.

Finally, arbitrary heterogeneous physical cycles are reduced exactly to positive atomic sources for a scalar Green kernel on a circle. The full candidate is equivalent to one explicitly stated integral inequality on that source cone. This is a finite graph refinement device, not a critical field limit.

## 1. Objects, accepted inputs, and the scope of the proof

On a finite free zero-field ferromagnet with finite pair couplings, retain
\[
 X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
 C=EX^2,\qquad F_i=E(X\sigma_i),\qquad p_i=F_i^2,
\]
\[
 G_{ij}=E(\sigma_i\sigma_j),\qquad c_{ij}=G_{ij}^2,\qquad
 K=-\tfrac12\kappa_4(X)=\tfrac12(3C^2-EX^4),
\]
\[
 D_0=\sum_iw_iF_i^3,\qquad
 \mathcal E=p^Tc^{-1}p,\qquad
 \mathcal E_I=p_I^Tc_I^{-1}p_I.
 \tag{CB3}
\]
An empty window has energy zero and requires no inverse. Source outside \(I\) remains in every \(F_i\). Finite full spin support makes each nonempty overlap covariance SPD. The zero source gives zero throughout; for a nonzero source \(C>0\).

The complete CC main and complete nonparticipant review, CQ main and complete review, LF main and complete review, and CT main and complete review were read. The CC inputs actually used are:

* CC3: \(K\ge D_0\ge0\) for every finite pair ferromagnet and nonnegative source.
* CC4–CC9: actual effective block sources, matching \(D_0\) counterterm, and the exact additivity of \(2K-\mathcal E-D_0\).
* CC16–CC18: nonnegative edge remainder and the retained forest margin.
* CC19–CC21 and CC27: the physical periodic-cycle precision and exact fourth-deficit formula.

These are credited inputs. In particular, the finite GHS argument and its heterogeneous reduction remain CC's established ancestry; this note does not claim a fresh reading of the original GHS proof. The new cycle estimate in Section 2 is an elementary quartic identity.

The peer UR, its complete designated review, CA and its complete designated review, and the complete B29 report and report review were read at immutable repository ref
96ba7624f113684ccb593facf70e3261f019304d. Their byte-exact strings, Git blobs, SHA256 values, and precise uses are archived in
[batch15-cycle-peer-intake.json](../input/batch15-cycle-peer-intake.json).
UR36–UR40 supply only the bridge-quartet and nonnegative cycle kernel used in Section 4. The posterior tensor theorems of UR/CA and B29 are not quantitative premises of this note.

On cacti, the credited CQ theorem also gives \(c_I^{-1}p_I\ge0\), equality of the signed and nonnegative linear optima, and equality with the obstacle. Thus division by the one original \(C^2\), after the unnormalized proof, translates every stated window budget into the actual obstacle/linear budget. No changed source variance is used.

## 2. An exact source-energy bound on one arbitrary cycle

Consider a positive cycle of length \(n\ge3\), with \(0<t_i=\tanh J_i<1\) on edge \(i,i+1\). Put
\[
 P=\prod_it_i,\qquad k=\frac{1-P}{1+P},\qquad
 \beta=\frac{1-k^2}{2}.
\]
For \(r_i\in(0,1)\), use the periodic matrix
\[
 z^T\mathsf Q_rz=\sum_i
       \frac{(z_{i+1}-r_iz_i)^2}{1-r_i^2}.
\]
Write
\[
 H_0=\mathsf Q_t,\quad L_0=\mathsf Q_{t^2},\quad
 b=L_0\mathbf1,\quad D=\mathbf1^TL_0\mathbf1,\quad
 S=b^Tp,\quad E_0=p^TL_0p.
 \tag{CB4}
\]
The already proved physical identities are
\[
 G=kH_0^{-1},\qquad H_0F=kw,\qquad
 \mathcal E=\frac{E_0}{k}
       -\frac{\beta S^2}{k(k+\beta D)}.
 \tag{CB5}
\]
In particular \(D>0\), \(b_i>0\), and every denominator is positive.

For a single edge tangent \(t\), and arbitrary real \(x,y\), define
\[
 \Lambda_t(x,y)=
 \frac{\frac12(1+t^2)(x^4+y^4)-txy(x^2+y^2)}{1-t^2},
\]
\[
 \Pi_t(x,y)=
 \frac{\frac12(1+t^4)(x^4+y^4)-2t^2x^2y^2}{1-t^4},
 \qquad h(t)=\frac{(1+t)^2}{1+t^2}.
 \tag{CB6}
\]
The source form is nonnegative for every real \(x,y\):
\[
 \Lambda_t(x,y)=
 \frac{\frac12(1-t)^2(x^4+y^4)
       +t(x-y)^2(x^2+xy+y^2)}{1-t^2}\ge0.
 \tag{CB7}
\]
Expanding the periodic matrices gives exactly
\[
 \sum_i\Lambda_{t_i}(F_i,F_{i+1})
   =\sum_iF_i^3(H_0F)_i=kD_0,\qquad
 \sum_i\Pi_{t_i}(F_i,F_{i+1})=E_0.
 \tag{CB8}
\]
To check the vertex coefficients, the diagonal in \(H_0\) is
\[
 \tfrac12\coth\ell_{i-1}+\tfrac12\coth\ell_i
 =1+\frac{t_{i-1}^2}{1-t_{i-1}^2}
      +\frac{t_i^2}{1-t_i^2},\qquad \ell_i=-\log t_i.
\]
Each edge supplies half of each displayed diagonal contribution and the two cross monomials. The same computation with \(t_i^2\) gives the second identity. Thus there is no factor of two lost by using symmetric edge forms.

The decisive exact identity is
\[
 \boxed{
 h(t)\Lambda_t(x,y)-\Pi_t(x,y)
 =\frac{t}{4(1-t^4)}
   \left[(3+2t+3t^2)(x^2-y^2)^2
                     +(1+t)^2(x-y)^4\right]\ge0.}
 \tag{CB9}
\]
For a direct expansion before completing squares, the numerator on the left, with denominator \(1-t^4\), is
\[
 t(1+t+t^2)(x^4+y^4)
 -t(1+t)^2(x^3y+xy^3)+2t^2x^2y^2.
\]
It factors as
\[
 t(x-y)^2\big[(1+t+t^2)(x^2+y^2)+(1+t^2)xy\big].
\]
Writing the bracket as
\[
 \tfrac14(3+2t+3t^2)(x+y)^2
       +\tfrac14(1+t)^2(x-y)^2
\]
gives CB9. This proof is valid for all real response vectors, so it certainly applies on the physical nonnegative-source cone.

Let \(a_*=\max_i h(t_i)\). Since \(1<h(t)<2\) on \(0<t<1\), CB7–CB9 give
\[
 E_0\le\sum_i h(t_i)\Lambda_{t_i}(F_i,F_{i+1})
       \le a_*kD_0.
\]
More precisely, writing \(\Psi_t=h(t)\Lambda_t-\Pi_t\),
\[
 \boxed{
 a_*D_0-\mathcal E
 =\frac1k\sum_i\big[
      (a_*-h(t_i))\Lambda_{t_i}(F_i,F_{i+1})
       +\Psi_{t_i}(F_i,F_{i+1})\big]
       +\frac{\beta S^2}{k(k+\beta D)}\ge0.}
 \tag{CB10}
\]
For a nonzero physical source the last term is strictly positive. The bound does not rely on separately making the CC29 loop bracket nonnegative.

Combining CB10 with CC3 proves
\[
 \boxed{\mathcal E_I\le\mathcal E<a_*D_0\le a_*K<2K}
 \tag{CB11}
\]
for a nonzero source on a positive cycle. The weak inequalities of CB1 include the zero source. The window inequality follows by completing the inverse quadratic form with its SPD Schur complement; it is the same full-source response restricted to the window.

If some cycle coupling is zero, deleting it gives a finite forest, where the already proved retained forest margin applies. No singular periodic formula is needed. One may also extend CB6–CB10 continuously to zero tangents, but that extension is not needed for the positive-cycle theorem.

### 2.1 Sharpness and what it does not establish

The uniform coefficient 2 in \(\mathcal E\le2D_0\) cannot be lowered over all positive cycles. For integers \(m\ge2\), take
\[
 n=m^2,\qquad t=e^{-1/m},\qquad
 P=e^{-m},\qquad k=\frac{1-e^{-m}}{1+e^{-m}},
 \qquad
 w_i=\frac{1-t}{k(1+t)}.
 \tag{CB12}
\]
Then the physical response is \(F_i=1\). Set
\[
 d_1=\frac{1-t}{1+t},\qquad
 d_2=\frac{1-t^2}{1+t^2},\qquad
 \beta=\frac{1-k^2}{2}.
\]
The exact formulas are
\[
 D_0=\frac{nd_1}{k},\qquad
 \mathcal E=\frac{nd_2}{k+\beta nd_2},\qquad
 \frac{\mathcal E}{D_0}
 =h(t)\frac{k}{k+\beta nd_2}\longrightarrow2.
 \tag{CB13}
\]
Indeed \(nd_2\sim m\), while \(\beta nd_2\to0\).

This does not prove that 2 is the optimal coefficient multiplying \(K\). The same explicit family gives a useful lower benchmark. For its local amplitudes \(\alpha_i=\zeta_i=1/(1+t)\), CC27 gives
\[
 K=\frac{nd_2}{k^3}
       \left[1-\frac{4t^2}{(1+t)^4}\right]
      -\frac32\frac{1-k^2}{k^2}
                      \left(\frac{nd_1}{k}\right)^2.
 \tag{CB14}
\]
Thus \(K\sim3m/4\), whereas \(\mathcal E\sim m\), and
\[
 \frac{\mathcal E}{K}\longrightarrow\frac43.
\]
A possible optimal uniform bare-cycle coefficient is therefore between \(4/3\) and 2. No optimum in that interval is proved here.

## 3. What the source-energy estimate alone does not glue

CC proves the exact block identity
\[
 2K-\mathcal E-D_0
  =\sum_B(2K_B-\mathcal E_B-D_{0,B}),
 \tag{CB15}
\]
with actual effective nonnegative block sources. This works because the three articulation counterterms match.

The bare-cycle bound \(\mathcal E_B\le a_*D_{0,B}\le a_*K_B\) does not itself make every summand in CB15 nonnegative. In particular it does not imply
\(\mathcal E_B+D_{0,B}\le2K_B\). Replacing that missing retained margin by the bare bound would reintroduce articulation terms. The general cactus constant-two conclusion is not an inference from Section 2.

For one cycle with hanging trees, the additional global fourth-deficit comparison proved next is available. That comparison permits a genuine constant-three transfer without assuming the missing retained cycle inequality.

## 4. Folding the fourth deficit from an arbitrary unicycle

Let \(H\) be a connected positive-edge unicycle, with unique cycle \(B\). Removing its cycle edges gives trees \(T_v\), one rooted at each \(v\in B\), which partition its vertices. The actual effective source on \(B\) is
\[
 v_z=\sum_{x\in T_z}w_xG_H(z,x)
     =\sum_{x\in T_z}w_x
               \prod_{e\in[z,x]}t_e\ge0.
 \tag{CB16}
\]
The zero-field tree branches have root-independent partition factors. Their conditional source means give this formula and preserve \(F_z\) on the cycle. Let \(K_B\), \(D_{0,B}\), and \(\mathcal E_B\) use this source and the isolated physical cycle law.

The peer UR36–UR40 identity, now in the half-deficit convention
\(\mathscr K=-\kappa_4/2\), says that for any four physical occurrences \(\mathbf x=(x_1,x_2,x_3,x_4)\), including repetitions,
\[
 \mathscr K_H(\mathbf x)
 =\left(\prod_{e\notin B}
              t_e^{\min(n_e,4-n_e)}\right)
     \mathscr K_B(\pi x_1,\pi x_2,\pi x_3,\pi x_4),
 \tag{CB17}
\]
where \(n_e\) counts occurrences in the component away from the cycle after deleting the bridge, and \(\pi x_j\) is its cycle root. Exponent-zero factors are omitted.

For completeness, the exact local proof is short. Reconnecting a bridge between independent zero-field component laws gives density
\(1+t\sigma_a\sigma_b\). In a \(1/3\) allocation, the fourth moment and every paired product have one factor \(t\). In a \(2/2\) allocation, the within-component paired product cancels the fourth moment and the two remaining paired products have two factors \(t\). A \(0/4\) allocation is independent of that bridge. Evaluating the remaining algebraic coefficient at \(t=1\) identifies the endpoint spins, which is the contracted graph law; it is not a physical infinite-coupling assumption. Iterating gives CB17.

The cycle kernel is nonnegative. If its four occurrences are ordered cyclically and the consecutive arc products are \(A,B',C',D'\), empty arcs allowed, then UR40 gives precisely
\[
 \mathscr K_B
 =\frac{B'D'(A^2+(C')^2)+AC'((B')^2+(D')^2)}
        {(1+AB'C'D')^2}\ge0.
 \tag{CB18}
\]
UR uses \(-\kappa_4\), twice the kernel in CB18; this factor has been changed throughout CB17–CB18, not only at the final conclusion.

Expand the folded deficit \(K_B(v)\) in the four original source labels using CB16. For a fixed quartet its bridge factor is
\[
 \prod_{j=1}^4\prod_{e\in[\pi x_j,x_j]}t_e
       =\prod_{e\notin B}t_e^{n_e}.
\]
Since \(\min(n_e,4-n_e)\le n_e\) and \(0<t_e<1\), this factor is no greater than the one in CB17. Multiply by the nonnegative kernel CB18 and nonnegative source weights, then sum all ordered quartets. This proves the new use
\[
 \boxed{K_B(v)\le K_H(w).}
 \tag{CB19}
\]
This is an unnormalized comparison with an explicitly changed effective source. It does not identify the two source variances or their full source laws. Zero bridge couplings can either be included with the omitted-zero-power convention or handled by first separating their independent positive-edge components.

### 4.1 The new arbitrary-unicycle budget

All other blocks are bridge edges. Their retained remainder is nonnegative by CC16. Equation CB15 therefore gives, for every window,
\[
 \mathcal E_I+D_0
 \le2K+\mathcal E_B+D_{0,B}-2K_B.
 \tag{CB20}
\]
By Section 2 and CC3,
\[
 \mathcal E_B+D_{0,B}-2K_B
 \le(a_*+1)D_{0,B}-2K_B
 \le(a_*-1)K_B.
\]
Now use CB19 and \(a_*-1>0\). This proves exactly
\[
 \boxed{\mathcal E_I+D_0
     \le2K+(a_*-1)K_B\le(1+a_*)K<3K}
 \tag{CB21}
\]
for a nonzero source on a positive connected unicycle. The weak uniform form includes zero source. A forest obeys the better \(\mathcal E_I+D_0\le2K\).

For a finite graph whose positive-edge connected components are forests or unicycles, \(K,\mathcal E,D_0\) add before normalization. The raw inequality below includes zero sources; its normalized statement assumes \(C>0\):
\[
 \boxed{\mathcal E_I+D_0\le3K,\qquad
   \mathcal O(c_I,p_I/C)=\mathcal E_I/C^2
            \le3\delta-D_0/C^2\le3\delta.}
 \tag{CB22}
\]
Here the obstacle equality is the credited CQ theorem. The same bound covers the signed and nonnegative variance-normalized linear optima and the admissible diagonal optimum. Neither the old value 32 nor a comparison-tree variance is a premise of this proof.

The coefficient 3 is a valid uniform estimate, not an optimality claim. The proof uses one cycle and its remaining bridge blocks; it does not silently sum CB19 over arbitrarily many cycles.

## 5. Exact characterization of the physical cycle source cone

The variables \(F_i\) in CC29 cannot be arbitrary nonnegative numbers, and nonnegative edge amplitudes alone are insufficient. The following equivalent continuous description fixes the domain exactly.

Write
\[
 \ell_i=-\log t_i>0,\qquad L=\sum_i\ell_i,\qquad
 x_0=0,\quad x_i=\sum_{j<i}\ell_j\pmod L.
\]
Then \(k=\tanh(L/2)\). If \(d_L(s,x)\in[0,L/2]\) is circular distance, define
\[
 \Gamma_L(s,x)=
 \frac{\cosh(L/2-d_L(s,x))}{\cosh(L/2)}.
 \tag{CB23}
\]
At the original vertices, this is exactly the physical \(G\): its two complementary arc products are \(e^{-d_L}\) and \(e^{-(L-d_L)}\). Thus the full physical response extends to
\[
 F(s)=\sum_iw_i\Gamma_L(s,x_i).
 \tag{CB24}
\]
This is a continuous periodic function, smooth off source atoms, and
\[
 (-\partial_s^2+1)F=2k\sum_iw_i\delta_{x_i}
 \tag{CB25}
\]
in distributions. The derivative jump of \(\Gamma_L\) at its source is \(-2k\).

Conversely, take any real vertex vector \(f\), and extend it on each open arc by the unique solution \(F''=F\) with its specified two endpoint values. Its derivative jump satisfies
\[
 F'_-(x_i)-F'_+(x_i)=2(H_0f)_i.
\]
Indeed the incoming derivative is
\(f_i\coth\ell_{i-1}-f_{i-1}\operatorname{csch}\ell_{i-1}\),
while the outgoing derivative is
\(f_{i+1}\operatorname{csch}\ell_i-f_i\coth\ell_i\).
The unique periodic solution of \((-\partial_s^2+1)F=0\) is zero. Consequently this extension is CB24 with source
\(w=H_0f/k\), and
\[
 \boxed{
 f\text{ is a physical response to a nonnegative source}
 \quad\Longleftrightarrow\quad H_0f\ge0
 \quad\Longleftrightarrow\quad
 F'_-(x_i)\ge F'_+(x_i)\text{ for all }i.}
 \tag{CB26}
\]
For a nonzero such source \(F>0\), and the explicit kernel gives the useful necessary constraints
\[
 |F'(s)|\le kF(s)\quad\text{a.e.},\qquad
 \frac{\max F}{\min F}\le\cosh(L/2).
 \tag{CB27}
\]
They follow by nonnegative summation of
\(|\partial_s\Gamma_L|\le k\Gamma_L\) and the bounds on its maximum and minimum. These necessary inequalities are not separately asserted sufficient; CB26 is the exact characterization.

For an explicit domain warning, take a four-cycle with \(t_i=1/2\) and
\[
 f=(1,3/4,1,3/4).
\]
Both algebraic amplitudes
\((f_i-t_if_{i+1})/(1-t_i^2)\) and
\((f_{i+1}-t_if_i)/(1-t_i^2)\)
are nonnegative on every edge. Nevertheless
\[
 H_0f=(2/3,-1/12,2/3,-1/12),\qquad
 w=(34/45,-17/180,34/45,-17/180).
 \tag{CB28}
\]
Thus this vector lies outside the nonnegative physical source cone. This is an exact failure of a proposed domain relaxation; it is not a physical counterexample to the compensated inequality.

## 6. Refinement gives an exact integral envelope

Subdivide each original arc into \(m=2^r\) equal log-length pieces and give every new vertex source zero. Each new tangent is \(t_i^{1/m}\in(0,1)\). Summing the new path interiors gives back the original edge exactly, because its path transmissions multiply. Therefore the original-spin joint law, \(X,C,K,D_0\), and all original responses remain unchanged. Every new response is the value of CB24 at its new position.

Let \(\mathcal E_m\) be the energy when every vertex of this refined finite cycle is observed. The covariances and responses on an earlier vertex set are the corresponding principal data at the next level. The inverse Schur residual is nonnegative, so
\[
 \mathcal E\le\mathcal E_2\le\mathcal E_4\le\cdots.
 \tag{CB29}
\]
These are actual finite Ising models with the same original source, not a new normalization.

Use the integrals over one circle
\[
 U=\int_0^L F^2,\quad V=\int_0^L(F')^2,\quad
 A=\int_0^L F^4,\quad B=\int_0^L F^2(F')^2,\quad
 W=\int_0^L(F')^4.
 \tag{CB30}
\]
All are finite. Integration by parts in CB25 gives
\[
 \boxed{C=\frac{U+V}{2k},\qquad
        D_0=\frac{A+3B}{2k}.}
 \tag{CB31}
\]
The products \(F,F^3\) are continuous at source atoms. Summing integration by parts on the finitely many smooth arcs includes exactly the derivative jumps, so no point source contribution is omitted.

On a refined edge of length \(h\), with \(p=F^2\), the auxiliary energy is
\[
 \frac{(p(s+h)-e^{-2h}p(s))^2}{1-e^{-4h}}.
\]
Its sum converges to
\[
 \frac14\int_0^L(p'+2p)^2
  =A+B,
\]
since the periodic integral of \(pp'\) is zero. Also
\[
 D_m=\sum_{\rm edges}\tanh h\longrightarrow L,
\]
\[
 S_m=\sum_{\rm edges}\tanh h\,
                 \frac{p(s)+p(s+h)}2\longrightarrow U.
\]
These are ordinary Riemann limits on finitely many smooth arcs. The finite number of derivative jumps lies at retained source vertices and does not obstruct them. Applying the exact finite rank-one formula CB5 gives
\[
 \boxed{\mathcal E_\infty:=\lim_{r\to\infty}\mathcal E_{2^r}
   =\frac{A+B}{k}
      -\frac{\beta U^2}{k(k+\beta L)}.}
 \tag{CB32}
\]

The local CC amplitudes on a small arc satisfy
\[
 \alpha\longrightarrow\tfrac12(F-F'),\qquad
 \zeta\longrightarrow\tfrac12(F+F'),\qquad
 t\,d\sim h,\quad t^2d\sim h.
\]
Hence the CC quantity \(Q_0\) converges to
\[
 \frac14\int_0^L(F^2-(F')^2)^2
       =\frac14(A-2B+W).
\]
The exact physical \(K\) is unchanged along the entire refinement. Taking the limit in CC27 therefore proves
\[
 \boxed{
 K=\frac{3A+6B-W}{4k^3}
          -\frac32\frac{1-k^2}{k^2}C^2.}
 \tag{CB33}
\]
This is an identity for each fixed finite original cycle and source.

As a useful check, CB31–CB32 give the exact nonnegative source gap
\[
 2D_0-\mathcal E_\infty
 =\frac{2B}{k}
       +\frac{\beta U^2}{k(k+\beta L)}\ge0.
 \tag{CB34}
\]
This independently explains the uniform coefficient 2 in Section 2. It does not replace the sharper finite coefficient \(a_*\).

### 6.1 The exact remaining integral inequality

Put \(q=1-k^2=2\beta\). Combining CB31–CB33 gives
\[
 \boxed{
 \begin{aligned}
 2k^3(2K-\mathcal E_\infty-D_0)
  ={}&3qA+(6-5k^2)B-W\\
    &-\frac{3q}{2k}(U+V)^2
       +\frac{k^2q}{k+\beta L}U^2.
 \end{aligned}}
 \tag{CB35}
\]
Every factor here comes from the same physical source profile CB24.

The strengthened inequality on every finite positive cycle is equivalent to nonnegativity of CB35 for every \(L>0\) and every finite positive atomic source in CB25. In one direction, a nonnegative envelope remainder dominates the original remainder because \(\mathcal E\le\mathcal E_\infty\). In the other, if the finite inequality holds for every cycle, apply it to every refinement and pass to CB32. Any finite atomic circle source can be realized by a cycle containing its atom positions; add zero-source vertices if necessary to obtain at least three vertices.

Accordingly a strictly negative value in CB35 on this physical cone would yield a genuine finite counterexample at a sufficiently fine refinement. A negative value outside the cone, including a response whose edge amplitudes alone are nonnegative, would not do so.

No sign of CB35 is proved here on the entire cone. The separate-sign failure in CC29 is not repaired by dropping its loop term. The new integral reduction is equivalent to the coupled problem and preserves that open boundary.

## 7. The retained margin for two balanced source positions

Suppose a positive cycle source is supported on two distinct vertices \(a,b\), with weights \(\alpha,\gamma\ge0\), and the products of edge tangents on the two complementary arcs are equal. Equivalently their log-lengths are both \(A_0=L/2\). Put
\[
 k=\tanh A_0,\qquad g=\operatorname{sech}A_0,\qquad
 g^2=1-k^2,\qquad \beta=g^2/2.
 \tag{CB36}
\]
The physical two-source correlation is \(G_{ab}=g\). If only one weight is nonzero, the same formulas below have a zero mixed term and need no balance condition.

Let \(u(s)=\Gamma_L(s,a)\), \(v(s)=\Gamma_L(s,b)\), and \(d(s)=u(s)v(s)\). The refined energy quadratic form for a continuous, piecewise smooth periodic data function \(z\), and its associated bilinear form, are
\[
 \|z\|_Q^2=
 \frac1{4k}\int_0^L\big((z')^2+4z^2\big)
       -\frac{\beta}{k(k+\beta L)}
                      \left(\int_0^Lz\right)^2.
 \tag{CB37}
\]
This follows from the same Riemann calculation as CB32. We use it only on the finite span of \(u^2,v^2,d\). On every finite refinement, \(u^2\) and \(v^2\) are columns of the actual covariance \(c\), so taking their finite inner products and then limits gives exactly
\[
 \|u^2\|_Q^2=\|v^2\|_Q^2=1,\qquad
 \langle u^2,v^2\rangle_Q=g^2,\qquad
 \langle u^2,d\rangle_Q=\langle v^2,d\rangle_Q=g.
 \tag{CB38}
\]
No assertion about a new Gaussian spin law is used.

On each open half-circle,
\[
 uv-u'v'=g.
\]
For example on \(0<s<A_0\), after placing \(a=0,b=A_0\),
\[
 u=\frac{\cosh(A_0-s)}{\cosh A_0},\qquad
 v=\frac{\cosh s}{\cosh A_0},
\]
and the hyperbolic addition formula gives the identity. The derivative jumps of \(u,v\) then give
\[
 (-\partial_s^2+4)d
   =2g+2kg(\delta_a+\delta_b),\qquad
 \int_0^Ld=g(A_0+k).
 \tag{CB39}
\]
The integral also follows by integrating the differential identity:
\(4\int d=2gL+4kg\).

Let \(\mathcal V=\|d\|_Q^2\). Since \(d(a)=d(b)=g\), CB37–CB39 give
\[
 \begin{aligned}
 \mathcal V
 &=g^2+\frac{g}{2k}\int d
       -\frac{\beta(\int d)^2}{k(k+\beta L)}\\
 &=\boxed{g^2+
       \frac{g^2k^2(A_0+k)}{2(k+g^2A_0)}}.
 \end{aligned}
 \tag{CB40}
\]
Every denominator is positive.

Now \(F=\alpha u+\gamma v\), and
\(F^2=\alpha^2u^2+2\alpha\gamma d+\gamma^2v^2\).
Using CB38,
\[
 \mathcal E_\infty
 =\alpha^4+\gamma^4
     +4g(\alpha^3\gamma+\alpha\gamma^3)
       +(2g^2+4\mathcal V)\alpha^2\gamma^2.
\]
The original two-source Ising law gives
\[
 K=\alpha^4+\gamma^4
      +4g(\alpha^3\gamma+\alpha\gamma^3)
        +6g^2\alpha^2\gamma^2,
\]
\[
 D_0=\alpha^4+\gamma^4
      +(3g+g^3)(\alpha^3\gamma+\alpha\gamma^3)
        +6g^2\alpha^2\gamma^2.
 \tag{CB41}
\]
These are raw quartic formulas from the same two observed source spins; no substituted variance occurs.

Subtracting and using CB40 gives the exact compensated envelope:
\[
 \boxed{
 \begin{aligned}
 2K-\mathcal E_\infty-D_0
 ={}&gk^2\alpha\gamma(\alpha-\gamma)^2\\
 &+\frac{2gk^2(1-g)(k-gA_0)}
             {k+g^2A_0}\,\alpha^2\gamma^2
 \ \ge0.
 \end{aligned}}
 \tag{CB42}
\]
Indeed
\[
 k-gA_0=\frac{\sinh A_0-A_0}{\cosh A_0}>0
 \quad(A_0>0),
\]
because the derivative of \(\sinh x-x\) is \(\cosh x-1\ge0\) and its value at zero is zero. The two positive source weights may be unequal.

By CB29,
\[
 \boxed{\mathcal E_I+D_0\le\mathcal E+D_0\le2K}
 \tag{CB43}
\]
on the original finite cycle, with arbitrary source-free observed vertices. A source at a single site has \(p=w_a^2ce_a\) and
\(\mathcal E=D_0=K=w_a^4\) on the full cycle, so it obeys CB43 without a balance requirement.

### 7.1 Exact cactus transfer for this source class

On a finite positive-edge cactus, compute the actual effective source on every cycle block by CC4. Suppose each such source is zero, supported on one vertex, or supported on two vertices whose complementary arc products in that block agree. Sources and observers elsewhere are arbitrary subject to that effective-source condition. In particular, observations do not enter the condition.

Every cycle then has nonnegative retained remainder by CB43, and every edge has it by CC16. Sum CB15 componentwise. This proves
\[
 \boxed{\mathcal E_I+D_0\le2K,\qquad
        \mathcal O(c_I,p_I/C)
              \le2\delta-D_0/C^2.}
 \tag{CB44}
\]
This has no factor depending on the number of cycles. Its condition is on actual block sources; it is not a claim for arbitrary positive sources on all vertices of long cycles. A full positive Gaussian source on the original cubic graph does not meet this finite class.

CT's earlier representation condition marked the union of all source and observer sites. The current balanced two-source result can allow four or more observed vertices on a long cycle, so its proof is not an invocation of CT's three-port theorem. It uses the special source span in CB38, while the full observed spin law can still fail a binary-tree representation.

## 8. Relation to the new peer source reductions

The fully read peer UR and CA prove actual one-source Gaussian posterior fourth-square budgets under their observer geometry and source-rate adaptation. CA's retained tree is chosen by observers alone. Its positive conditional-source map can eliminate unobserved source mass, preserves every moment with one source occurrence and retained spins, and preserves the actual Gaussian record. The original source variance is kept as a denominator after an unnormalized tensor identity.

Those facts do not identify moments with four occurrences of the full source. In particular they do not identify this note's \(K\) or \(D_0\) with their folded-tree values. Their observer-only port criterion cannot therefore be substituted for the source-preserving criterion in CC18 or for CB44.

The proof here uses UR's separate zero-field bridge-quartet factorization, with its actual proof and full review, to establish CB19. It does not substitute the UR/CA positive-time tensor for an overlap covariance energy, or claim that CB22 proves a Gaussian posterior tensor budget. The normalization, the experiment, and the observable being bounded remain distinct.

The constant-two bare-cycle theorem applies at arbitrary source and observer positions. The balanced retained-margin theorem allows arbitrary observers but restricts the actual source. The arbitrary-unicycle constant-three theorem allows arbitrary hanging-tree sources and observers. None of these removes the source restriction in the new cactus retained-margin theorem or the observer restriction in peer CA.

## 9. Development, checks, and exact stopping point

Root supplied the task of investigating the coupled physical cycle residual and the peer routing. Root did not supply CB9, the folded-kernel comparison CB19, the new constant-three combination, the circle formulation, or CB42. These were derived in this branch. Development updates reporting completed steps were sent after derivation. The root's separate RV development body was not read during formation of this manuscript. A complete nonparticipant review is required before these results become batch premises.

The analytic route first sought an estimate for the whole CC residual. Passing to log-lengths suggested the refinement envelope and exposed the simpler intermediate source bound. The finite quartic form then yielded the exact edgewise square identity CB9. The bare estimate by itself failed to provide a retained articulation margin; Section 4 records the additional kernel comparison needed for the valid unicycle transfer. The two-source reduction of the envelope supplied CB42 without claiming the remaining source cone.

Discarded or unresolved steps are retained in
[the development record](../msg/batch15-cycle-development.md).
In particular: separate loop-bracket positivity is not reused; positive edge amplitudes are not treated as source-cone membership; the intermediate source constant is not claimed as a sharp deficit constant; and arbitrary hanging trees or multiple cycles are not covered by an unjustified block sum.

There was one fixed computational design, with two program invocations:
[batch15-cycle-budget-exact.py](../check/batch15-cycle-budget-exact.py) and
[its saved JSON](../check/batch15-cycle-budget-exact.json).
It checks one original eight-spin heterogeneous branched unicycle by exact rational spin enumeration, one unequal-edge balanced six-cycle with every vertex observed, and the exact cone witness CB28. The balanced envelope is checked at 75 decimal digits. All mathematical assertions passed on the first invocation, which then failed while serializing a tuple containing fractions. After allowing tuple recursion in the serializer, the second invocation reproduced the same assertions and saved the result. This serialization repair changed no mathematical routine.

The unicycle example has \(\mathcal E/K\approx1.1588494548369415\). The balanced example has finite compensated remainder approximately 0.022405152951432302 and envelope remainder approximately 0.017404995230769318. These examples only check the formulas and normalizations. They are not proofs of universal constants or evidence about the critical model. No random sample, parameter optimization, new graph scan, old 800-case run, old four-cycle loop check, or legacy mathematical checker was executed.

All adopted local and peer source identities and full reading scopes are recorded in
[the source index](../input/batch15-cycle-source-index.json) and the byte-exact peer archive. Root AGENTS.md and the complete own ENTRY.md, input/problem.md and input/README.md were read. AGENTS2.md was not read. Only new batch15-cycle files in the assigned unit were written. No remote state, peer file, predecessor proof, navigation file, or publication was changed by this author.

Proved: the arbitrary-cycle source-energy bound with exact remainder; its sharp intermediate coefficient and the \(4/3\) lower benchmark for a deficit coefficient; the folded unicycle fourth-deficit comparison; constant 3 on arbitrary unicycles with a retained source term; the exact physical circle cone and refinement envelope; the equivalence of the full retained cycle problem to CB35; and the balanced two-source retained margin with its valid cactus assembly.

Still open: CB35 on the entire nonnegative atomic source cone, equivalently the retained margin on every finite cycle; any resulting unrestricted-cactus constant independent of cycle count; optimality of the bare-cycle or unicycle deficit constants; the full original-source posterior budget on the critical cubic graph; and the prescribed non-Gaussian conformal scaling-limit proposition.

In field-theory language, \(D_0\) retains a local source insertion, while \(K\) is the connected fourth response with its original factor. The new cycle estimate bounds the complete squared-response projection through that source insertion, and the bridge kernel controls the loss under source folding. The scalar circle resolves one finite loop and keeps its positive-source domain explicit. It does not select a three-dimensional scaling exponent, a positive continuum fourth amplitude, a full-mesh field limit, or Möbius covariance.

