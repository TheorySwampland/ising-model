# B16: a physical cycle counterexample to the retained coefficient-two margin

Unit: Ising 3.3.6. Author: /root/b16_cycle. Date: 2026-10-09 UTC. Status: complete author manuscript, awaiting complete nonparticipant review. Earlier mathematical manuscripts remain unchanged.

The arbitrary-cycle candidate left open in B14 CC13 and B15 CB35 is false. A simple finite cycle with 256 vertices, coupling \(J=\tfrac12\log63\) on every edge, source weight 1 at every vertex, and every vertex observed satisfies
\[
 \boxed{\mathcal E+D_0>2K.}
 \tag{CF1}
\]
Here \(K=-\kappa_4(X)/2\), \(D_0=\sum_iw_iF_i^3\), and \(\mathcal E=p^Tc^{-1}p\) use the same original finite Ising law and source as those earlier manuscripts. This is a genuine positive-source example. No relaxed response cone, signed source, changed variance, or enhanced observation law occurs.

The complete finite proof below is elementary: the original two-point function is a geometric sum, the original fourth cumulant comes from a two-by-two transfer matrix, and the overlap precision energy lies in its constant Fourier mode. The sign is certified by coarse rational inequalities. A separate exact rational certificate also gives
\[
 \frac{\mathcal E+D_0}{K}>\frac{20007}{10000}
       =2.0007,\qquad
 \frac{\mathcal E-D_0}{K-D_0}>\frac{1001}{500}
       =2.002.
 \tag{CF2}
\]
Their approximate values are \(2.0007160186487893\) and \(2.0021641612558203\).

The counterexample disproves the strengthened retained source margin, including its version as a proposed uniform block criterion. It does not refute the already proved bare-cycle inequality \(\mathcal E<2K\), the arbitrary-unicycle retained coefficient 3, the balanced two-source result, or any assertion about the prescribed three-dimensional critical nearest-neighbor scaling limit. The latter uses a different fixed graph, coupling, state, and source family.

## 1. The exact finite statement being disproved

For a finite zero-field Ising ferromagnet on a simple cycle, with finite positive couplings and a nonzero nonnegative source, set
\[
 X=\sum_iw_i\sigma_i,\quad C=EX^2,\quad
 F_i=E(X\sigma_i),\quad p_i=F_i^2,\quad
 G_{ij}=E(\sigma_i\sigma_j),\quad c_{ij}=G_{ij}^2,
\]
\[
 K=\frac{3C^2-EX^4}{2},\qquad
 D_0=\sum_iw_iF_i^3,\qquad
 \mathcal E=p^Tc^{-1}p.
 \tag{CF3}
\]
For a nonempty window \(I\), put \(\mathcal E_I=p_I^Tc_I^{-1}p_I\), and put \(\mathcal E_\varnothing=0\). The full vertex set is observed in the counterexample. There are no fixed boundary spins or external magnetic fields. Cyclic indexing specifies the interaction graph; it is not an assertion about a free box in \(\mathbb Z^3\).

For two independent original replicas, the overlaps \(q_i=\sigma_i\tau_i\) have mean zero and covariance \(c\), and \(E(XX'q_i)=F_i^2\). Thus \(\mathcal E/C^2\) is the squared projection norm of the actual normalized source \(XX'/C\) onto the span of these overlaps. Finite couplings give full spin and overlap support, so \(c\) is SPD: a zero-variance linear combination would vanish on every sign vector and hence have all coefficients zero.

The proposed statement was
\[
 \forall\text{ finite positive cycles, nonnegative sources and windows},
 \qquad \mathcal E_I+D_0\le2K.
 \tag{CF4}
\]
One full-window failure refutes this universal statement. All formulas below retain the original raw \(K,D_0,\mathcal E,C\).

The exact physical model for CF1 is
\[
 n=256,\qquad
 t=\tanh J=\frac{31}{32},\qquad
 J=\frac12\log63,\qquad
 w_i=1\quad(0\le i<n),\qquad I=V.
 \tag{CF5}
\]
Every coupling and source weight is strictly positive and finite.

## 2. Constant-mode response and overlap energy

First derive the formulas for arbitrary \(n\ge3\) and \(0<t<1\), still with source weight 1 at every vertex. Introduce
\[
 P=t^n,\quad k=\frac{1-P}{1+P},\quad q=1-k^2,
 \quad d=\frac{1-t}{1+t},\quad a=nd,\quad z=d^2.
 \tag{CF6}
\]
In this manuscript the scalar \(q\) in CF6 is always distinguished from an overlap spin by its absence of an index. All denominators below are positive.

Expand the original zero-field weight as a constant times \(\prod_i(1+t\sigma_i\sigma_{i+1})\). The even edge subsets are the empty set and the full cycle. For a pair at separation \(j\), the subsets with those two odd endpoints are its two complementary arcs. Thus
\[
 G_j=\frac{t^j+t^{n-j}}{1+P},\qquad 0\le j<n.
 \tag{CF7}
\]
This includes \(G_0=1\).

The source response is constant:
\[
 F_i=F=\sum_{j=0}^{n-1}G_j
     =\frac{k}{d},\qquad C=nF.
 \tag{CF8}
\]
The overlap covariance is circulant, with positive row sum
\[
 \begin{aligned}
 S_c:=\sum_{j=0}^{n-1}G_j^2
 &=\frac{(1+t^2)(1-P^2)/(1-t^2)+2nP}{(1+P)^2}\\
 &=\frac{k(1+z)+qa}{2d}.
 \end{aligned}
 \tag{CF9}
\]
The first equality follows by summing the two squared arc terms and their constant product. In particular \(c\mathbf1=S_c\mathbf1\) and \(p=F^2\mathbf1\), so
\[
 c^{-1}p=\frac{F^2}{S_c}\mathbf1>0,\qquad
 \mathcal E=\frac{nF^4}{S_c},\qquad D_0=nF^3.
 \tag{CF10}
\]

To display quartic quantities compactly, put \(\widehat Q=Q/F^4\) for \(Q=K,D_0,\mathcal E\) and their linear combinations. This is division of the same original raw quantities by one common positive scalar; it does not change the source in the experiment or replace \(C\). Then
\[
 \widehat{\mathcal E}
   =\frac{2a}{k(1+z)+qa},\qquad
 \widehat D_0=\frac ak.
 \tag{CF11}
\]

The positive charge in CF10 also makes this example a failure of the retained obstacle margin. Indeed for any vector \(h\ge0\),
\[
 (p+h)^Tc^{-1}(p+h)-p^Tc^{-1}p
 =2h^Tc^{-1}p+h^Tc^{-1}h\ge0.
\]
Consequently the obstacle with lower bound \(p\) is minimized at \(p\). Division by the one original \(C^2\) gives its normalized interpretation. No general cactus charge theorem is needed for this example.

## 3. The fourth cumulant from the actual spin transfer matrix

Use the field generating function of the original uniform source, with transfer matrix
\[
 T(h)=
 \begin{pmatrix}
 (1+t)e^h&1-t\\
 1-t&(1+t)e^{-h}
 \end{pmatrix},\qquad
 E e^{hX}=\frac{\operatorname{Tr}T(h)^n}
                      {\operatorname{Tr}T(0)^n}.
 \tag{CF12}
\]
The split endpoint fields on each edge contribute \(e^{h\sum_i\sigma_i}\) around the cycle. The omitted constant product of \(\cosh J\) cancels from this normalized expectation.

The two eigenvalues are
\[
 \lambda_\pm(h)
 =(1+t)\left(\cosh h\pm\sqrt{d^2+\sinh^2h}\right).
\]
They are analytic and positive near \(h=0\), with \(\lambda_+(0)=2\), \(\lambda_-(0)=2t\), and constant product \(4t\). Define
\[
 y(h)=\log\frac{\lambda_+(h)}2
 =\log\frac{\cosh h+\sqrt{d^2+\sinh^2h}}{1+d}.
\]
The exact normalized logarithm is
\[
 \log E e^{hX}
 =\ell(ny(h)),\qquad
 \ell(v)=v+\log(1+Pe^{-2v})-\log(1+P).
 \tag{CF13}
\]
This is a finite transfer identity, not an asymptotic Perron approximation.

For clarity, the Taylor coefficients needed here can be computed directly:
\[
 \sqrt{d^2+\sinh^2h}
 =d+\frac{h^2}{2d}
       +\left(\frac1{6d}-\frac1{8d^3}\right)h^4+O(h^6),
\]
\[
 y(h)=\frac{h^2}{2d}
             +\frac{d^2-3}{24d^3}h^4+O(h^6),
 \qquad
 \ell'(0)=k,\quad\ell''(0)=q.
 \tag{CF14}
\]
For the logarithmic fourth coefficient, the numerator before canceling \(1+d\) is
\[
 d^3+4d^2-3-3d(1+d)
 =(1+d)(d^2-3).
\]
Only finite derivatives at \(h=0\) are used.

Because \(y\) is even, the chain rule gives
\[
 C=\frac{nk}{d},\qquad
 \kappa_4(X)=\frac{nk(d^2-3)}{d^3}
                         +\frac{3qn^2}{d^2}.
 \tag{CF15}
\]
The second-moment formula agrees with the direct geometric sum CF8. Hence
\[
 \boxed{
 \widehat K
   =\frac{a(3-z)}{2k^3}
                  -\frac{3qa^2}{2k^4}.}
 \tag{CF16}
\]
This reproduces the specialization of B14 CC27 and B15 CB14, but the finite counterexample proof has derived it directly from its own original spin law.

## 4. One compact sign numerator

Let
\[
 R=2K-\mathcal E-D_0,\qquad
 B_*=k(1+z)+qa>0.
\]
Substituting CF11 and CF16, and bringing the terms over one denominator, gives
\[
 \boxed{
 \widehat R
 =\frac{aN}{k^4B_*},}
 \tag{CF17}
\]
where
\[
 \boxed{
 N=q(3k^2-ak^3-3qa^2)
       +z\{k^2(1+q)-4kqa\}-k^2z^2.}
 \tag{CF18}
\]
For an explicit algebra check before using \(q=1-k^2\), the numerator is
\[
 \{k(3-z-k^2)-3qa\}\{k(1+z)+qa\}-2k^4.
\]
Expanding it gives CF18. Thus its sign is exactly the sign of the original physical remainder.

## 5. A hand-checkable rational certificate

For the model CF5,
\[
 d=\frac1{63},\qquad a=\frac{256}{63},\qquad
 z=\frac1{3969},\qquad P=\left(\frac{31}{32}\right)^{256}.
\]
The coarse product bounds
\[
 \frac13<\left(\frac{31}{32}\right)^{32}<\frac12,
 \qquad
 \frac1{6561}<P<\frac1{256}
 \tag{CF19}
\]
are sufficient.

Here is one elementary verification without decimal logarithms. The reciprocal satisfies
\[
 \left(1+\frac1{31}\right)^{32}>1+\frac{32}{31}>2.
\]
Also
\[
 \left(1+\frac1{31}\right)^{31}
 \le\sum_{j=0}^{31}\frac1{j!}
 <\frac83+\frac1{24}\sum_{r=0}^{\infty}5^{-r}
 =\frac{87}{32}.
\]
Multiplication by \(32/31\) gives a bound \(87/31<3\) for the same reciprocal with exponent 32. Taking reciprocals and eighth powers proves CF19.

The following coarse rational consequences follow:
\[
 k>\frac{255}{257}>\frac{99}{100},\qquad
 \frac1{2000}<q<\frac1{64},\qquad
 4<a<5.
 \tag{CF20}
\]
For the lower bound on \(q\), use
\[
 q=\frac{4P}{(1+P)^2}
 >\frac4{6561}\left(\frac{256}{257}\right)^2
 >\frac1{2000};
\]
the last comparison is the integer inequality
\(524288000>433347489\). The upper bound is \(q<4P<1/64\).

Dropping only negative terms from CF18, and using \(k^2<1\), gives the strict upper bound
\[
 N<q(3-ak^3)+z(1+q).
\]
Because
\[
 ak^3>4(99/100)^3>\frac{19}{5},
\]
the first term is less than \(-1/2500\). The positive term satisfies
\[
 z(1+q)<\frac{65}{64\cdot3969}<\frac1{3000}.
\]
Therefore
\[
 \boxed{N<-\frac1{15000}<0,\qquad
                  2K-\mathcal E-D_0<0.}
 \tag{CF21}
\]
Every comparison here concerns an exact rational number.

The denominator \(K-D_0\) used later is also strictly positive. Direct subtraction gives
\[
 \widehat K-\widehat D_0
 =\frac{a}{2k^4}
       \{k(1+2q-z)-3qa\},
\]
\[
 \widehat{\mathcal E}-\widehat D_0
 =\frac{a\{k(1-z)-qa\}}{kB_*}.
 \tag{CF22}
\]
For the first braces, discard the positive \(2kq\) and use CF20 to obtain a lower bound
\[
 (99/100)(1-1/3969)-15/64>0.
\]
The second braces have the still larger lower bound with \(5/64\) in place of \(15/64\). Thus \(K>D_0>0\) and \(\mathcal E>D_0\) on this example. No use of GHS or a conjectured compensation theorem is needed for those signs.

The [rational certificate](../check/batch16-cycle-rational-certificate.py) evaluates CF6 and CF18 with exact fractions and records all 21 asserted comparisons, including CF21, CF22 and the stronger ratio bounds CF2. Its [saved output](../check/batch16-cycle-rational-certificate.json) retains their exact numerators and positive denominators. The coarse sign proof above is independent of floating-point values.

## 6. Membership in the exact physical source cone

For the homogeneous cycle, the B15 periodic matrix satisfies
\[
 H_0\mathbf1=d\mathbf1.
\]
The actual source in CF5 is \(w=\mathbf1\), with response \(F\mathbf1=(k/d)\mathbf1\). Consequently
\[
 \boxed{H_0(F\mathbf1)=k\mathbf1=kw>0.}
 \tag{CF23}
\]
This is the exact B15 source-cone condition, not merely positivity of edge amplitudes.

It is also explicit in the circle formulation. Let \(\ell=-\log t\), \(L=n\ell\), and divide the response by its constant vertex value \(F\) only to display its shape. On an arc with local coordinate \(0\le s\le\ell\),
\[
 f(s)=\frac{\cosh(s-\ell/2)}{\cosh(\ell/2)}.
\]
At every original vertex the downward derivative jump is \(2\tanh(\ell/2)=2d\). Hence
\[
 (-\partial_s^2+1)f
       =2d\sum_{j=0}^{n-1}\delta_{j\ell}
       =2k\sum_{j=0}^{n-1}\frac dk\,\delta_{j\ell}.
 \tag{CF24}
\]
All atom weights are positive. Multiplication by the positive factor \(F\) restores the source weights 1. There is no atom with negative or unspecified sign.

By the accepted B15 refinement theorem CB29–CB35, the envelope energy of this same finite atomic source obeys \(\mathcal E_\infty\ge\mathcal E\), with the original \(K,D_0\) unchanged under the finite refinements. Thus
\[
 2K-\mathcal E_\infty-D_0
       \le 2K-\mathcal E-D_0<0.
 \tag{CF25}
\]
This refutes CB35 on its exact finite positive atomic cone. It does not rely on declaring a continuous uniform source to be a finite atomic source.

## 7. Why the negative sign appears: a dense positive-source family

The discovery can be explained analytically without a search. Fix \(A>0\), put \(L=2A\), and consider the physical homogeneous \(n\)-cycles
\[
 t_n=e^{-2A/n},\qquad
 d_n=\tanh(A/n),\qquad
 k=\tanh A,\qquad q=\operatorname{sech}^2A.
 \tag{CF26}
\]
Choose a constant nonnegative source giving vertex response 1, namely \(w_i=d_n/k\). This source is used only for the family description; CF5 continues to use its literal unit source. Since all three relevant quantities are quartic, the common display scaling above already gives the same family formulas. Each finite \(n\) is an ordinary positive Ising cycle.

One has \(nd_n\to A\) and \(d_n^2\to0\). Taking these elementary limits in CF11 and CF16 gives
\[
 D_{\rm dens}=\frac Ak,\qquad
 E_{\rm dens}=\frac{2A}{k+qA},\qquad
 K_{\rm dens}=\frac{3A}{2k^3}
                    -\frac{3qA^2}{2k^4}.
 \tag{CF27}
\]
The exact dense-source remainder is
\[
 \boxed{
 R_{\rm dens}
 =\frac{Aq}{k^4(k+qA)}
       \{3k^2-Ak^3-3qA^2\}.}
 \tag{CF28}
\]
This can also be read directly from CB35: the positive atomic profiles tend uniformly to 1, their first derivatives tend uniformly to 0 away from their vertices, and the integrals tend to \(U=A_4=L\), \(V=B_4=W_4=0\). Here \(A_4,B_4,W_4\) refer to the fourth-order integrals in CB30 and are distinguished from the half-circumference \(A\).

For every \(A\ge4\), \(k=\tanh A\ge\tanh4>3/4\), so \(Ak>3\). Therefore
\[
 3k^2-Ak^3-3qA^2
       =k^2(3-Ak)-3qA^2<0.
\]
For example \(\tanh4>3/4\) follows from \(e^8>7\), already implied by \(e^8>1+8\). Hence for every fixed circumference \(L\ge8\), all sufficiently fine members of CF26 violate the retained margin.

The strictly negative limit explains why a coarse finite trial can remain positive: the discretization term proportional to \(z=d^2\) in CF18 can still dominate the negative loop term. The first fixed rational trial at \(n=64,t=9/10\) had a positive remainder. The subsequent \(n=256,t=31/32\) resolves the sign. This is a controlled positive-source construction with a proved limiting mechanism, not an inference from a parameter scan.

This family changes graph size and coupling. Its scalar circle is the exact finite-loop representation from CB, and it supplies counterexamples to a universal finite graph estimate. It is not a thermodynamic or continuum limit of the original critical model on \(\mathbb Z^3\).

## 8. Persistence and the revised block target

The failure persists under small changes of the finitely many positive couplings and source weights. Finite spin moments are real analytic in those parameters, \(c\) remains SPD in a neighborhood, and the strict remainder is continuous. Thus heterogeneous positive-source counterexamples form an open neighborhood of CF5; homogeneity is convenient for the proof, not a necessary equality condition.

It also persists under any finite source-free subdivision of the cycle edges that preserves their products of transmissions. Summing each inserted path gives the original spin marginal. The original \(K,D_0\) remain fixed, while adding actual observed coordinates can only increase the same precision energy by its nonnegative Schur residual. This is the accepted finite refinement mechanism in CB29, now applied to a strictly negative remainder.

Arbitrary finite zero-source trees may be attached to cycle vertices without changing the full energy or the remainder when all their vertices are observed. For a leaf \(u\) attached to \(v\) with tangent \(r\), its conditional mean is \(E(\sigma_u\mid\sigma_v)=r\sigma_v\). For two independent replicas and every previous vertex \(j\ne u\),
\[
 c_{uj}=r^2c_{vj},\qquad p_u=r^2p_v.
\]
The inverse Schur residual for that leaf is zero, because its observed response is exactly its covariance prediction from \(v\). Its conditional overlap variance is \(1-r^4>0\). The source law and the old source responses are unchanged, and its own contribution to \(D_0\) is zero. Repeated leaf elimination proves the claim. Thus actual unicycles with arbitrary zero-source hanging trees also contain the failure; sufficiently small positive added tree sources preserve it by continuity. The already proved retained coefficient 3 is respected.

For the exact block assembly, retain the credited B14 notation
\[
 \mathcal D=\mathcal E-D_0,\qquad
 \mathcal H=K-D_0.
\]
CC9 proves their additivity over actual effective blocks. A replacement coefficient \(\alpha\) would have to establish
\[
 \mathcal D_B\le\alpha\mathcal H_B
 \quad\text{on every positive cycle with its actual nonnegative source}.
 \tag{CF29}
\]
Under that hypothesis, the same assembly would give
\(\mathcal E+(\alpha-1)D_0\le\alpha K\) on arbitrary finite cacti. For the explicit example,
\[
 \boxed{
 \alpha\ge
 \alpha_{\rm req}:=
 \frac{\mathcal E-D_0}{K-D_0}
 =
 \frac{2k^3\{k(1-z)-qa\}}
 {[k(1+z)+qa]\{k(1+2q-z)-3qa\}}
 >\frac{1001}{500}>2.}
 \tag{CF30}
\]
The rational inequality is recorded in the exact certificate. In the former parameter \(\eta=1/\alpha\), the necessary bound is \(\eta\le\alpha_{\rm req}^{-1}<500/1001\). No universal sufficient value of \(\alpha\), including 3, is proved here.

A tempting amplification does not supply a stronger claim. If two identical cycle blocks are glued at one articulation and a globally constant response 1 is imposed, each isolated block requires source \(d/k\) at that articulation. The common precision counterterm then forces the original source there to be
\[
 w_v=2d/k-1<0
\]
for the present parameters. This follows directly from CC6, or from the spin precision sum with its single articulation subtraction. Therefore this constant-response gluing lies outside the global nonnegative source cone. It cannot be used to assert failure of the bare cactus inequality \(\mathcal E\le2K\), or an unbounded cactus constant. The counterexample establishes only the finite statements specified above.

## 9. Source, review, and execution boundary

The complete own ENTRY.md, input/problem.md, input/README.md and root AGENTS.md were read. AGENTS2.md was not read. The complete B15 CB main and its complete designated nonparticipant review were read. Their accepted cycle precision, exact source cone, and finite refinement theorem are used where stated. The counterexample's transfer moments and constant-mode energy are independently derived in Sections 2–5.

For the revised block target, B14 CC main Sections 1–4, including CC4–CC13, and the corresponding completed review Sections 1–4 were freshly read in full. The exact character scopes and immutable identities are recorded in [the source index](../input/batch16-cycle-source-index.json). The rest of the B14 derivation and original GHS proof are not relabeled as freshly audited; no GHS theorem is a premise of the explicit counterexample.

At fixed current intake ref 3574fcc6fcd9a6843a62c0be5bbbef6c3176560b, three peer manuscripts were retrieved only for routing after both physical checks. Their exact first 4,500 characters were separately recovered after an aggregate display truncation. Their complete bodies and actual read scopes are preserved in [the peer intake](../input/batch16-cycle-peer-intake.json). The two 3.3.9 notes concern complete-current component intersection and claimed source-scale cycle density. Those are different quantities from the present linear overlap energy, and no theorem from either note is adopted. The 3.3.4 CT header retains its source-plus-observer port condition; its already credited restricted theorem is not contradicted by an all-source, all-observer long cycle. No new peer review or broad priority claim is made.

There were three mathematical program executions, with their actual order preserved in [the execution history](../input/batch16-cycle-execution-history.json):

1. One fixed rational candidate, \(n=64,t=9/10,w_i=1\), computed the original spin generating polynomial through degree 4 and the actual overlap constant mode. All identity comparisons passed, but \(R>0\). This candidate was not called a counterexample.
2. One finer fixed rational candidate, CF5, used the same original-law construction. The exact finite polynomial fourth derivative, the independent closed formula, and the constant-mode inverse agreed; \(R<0\) and \(K>0\) were proved by rational arithmetic. Its actually executed program is [batch16-cycle-direct-transfer.py](../check/batch16-cycle-direct-transfer.py), with its exact output retained in the history.
3. The separate rational certificate checked the elementary hand bounds, the compact numerator identity and the necessary compensation coefficient. It did not repeat either polynomial transfer calculation.

No random sample, parameter optimizer, graph scan, old balanced-source check, old 800-case run, or prior-batch mathematical checker was executed. The first positive trial, the abandoned full-cone sign route, and the failed global constant-response amplification are retained in [the development record](../msg/batch16-cycle-development.md).

The root assigned the physical source-cone question and did not supply this construction or any derivation step. The uniform-circle negative limit and both original finite checks preceded the first current-peer routing retrieval. The complete manuscript and its companion records are frozen before requesting a nonparticipant review. Only new batch16-cycle files in the assigned unit were written; earlier mathematical files, other units, governing input, navigation, and remote state were not modified by this author.

## 10. Consequence for the original research direction

The new result settles one precise finite bridge question negatively: the coefficient-two retained source margin cannot hold on the entire physical cycle cone. B15's source-cone formulation was exact, and its open boundary was genuine; the new proof supplies a point inside that boundary with the opposite sign.

The useful surviving direction is to control \(\mathcal E-D_0\) by \(K-D_0\) with a larger uniform coefficient, or to find another source-aware block comparison that respects the global source cone. A sufficient coefficient and its relevance to the many-loop critical cubic graph remain unproved. The complete-current and feedback-set routes identified in current peer material require their own full proof and law audit before they can supply an alternative bridge.

The prescribed fixed-power normalization, all-mesh field convergence, all Schwartz mixed moments, non-Gaussian limit, OS axioms, clustering, and full Möbius covariance remain unresolved. CF5 is a finite auxiliary model with coupling \(\tfrac12\log63\), not the original critical nearest-neighbor law. The counterexample removes an invalid universal intermediate target while preserving all earlier proved results within their stated scopes.
