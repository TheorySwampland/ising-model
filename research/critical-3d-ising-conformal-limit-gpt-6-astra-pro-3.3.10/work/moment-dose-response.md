# A linear dose bound for every fixed field moment

**Unit:** Ising 3.3.10.  
**Batch:** 11, 2026-10-09.  
**Author:** /root, Lacia.  
**Core contributor:** /root/micro_insertion.  
**Read baseline:** 3f4424e14234e47fa5fc8c49252d5959a7e515cd.  
**Status:** MD1–MD18 passed complete
[independent nonauthor review](moment-dose-response-independent-review.md)
by /root/source_exterior. The separate complete
[collaborator check](moment-dose-response-review.md) is retained.
Root read both complete checks; no mathematical revision was required.

## 0. Result

The fixed-moment estimate obtained from a whole-field coupling in
[DS](deletion-stability-response.md) and [SU](sparse-upward-response.md)
can be sharpened. A physical bond derivative is a centered even
insertion. The source-allocation proof of [MI](microscopic-insertion-response.md)
therefore pays two field attachments, rather than the one changed
field in a coupling estimate.

The improvement applies to every fixed even degree, and the constants
can be summed for a characteristic function. For a nonnegative NN
coupling perturbation with downward dose \(D_-\), upward source
resolvent \(Q_a\), and the original-mesh premise M0, the precise bound is
\[
 \left|\mu_K\prod_{j=1}^n\Phi_a(f_j)
                 -\mu\prod_{j=1}^n\Phi_a(f_j)\right|
 \le \sum_{i<j} B_{ij}
           \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                    \prod_{\{k,l\}\in P}V^*_{kl}.
\tag{MD1}
\]
Here \(n\ge2\) is even; the positive budgets \(B,V^*\) are defined
in MD9 below. In the row-sum specialization,
\[
 B_{ij}\le
 2\mathfrak M^2q_a^2\mathcal W(|f_i|)\mathcal W(|f_j|)
              \left(D_-+\frac{D_+}{1-\lambda}\right).
\]
Thus all fixed moment errors have the order of the variance change
budget. They do not require the square root appearing in the
Wasserstein distance. The latter is a different quantity and is not
claimed to improve by this argument.

The theorem below also retains the sharper matrix \(Q_a\) without a
row-sum hypothesis. It concerns actual deterministic free Gibbs laws
or explicitly sampled mixtures. It does not estimate an unrecorded
source-conditioned current experiment or a raw tensor volume sum.

## 1. One fixed bond endpoint suffices in the allocation argument

First let \(\nu\) be a finite zero-field Ising law with arbitrary
finite nonnegative edge couplings. Let \(p\ne q\) be vertices, and
let \(\mathbf y=(y_1,\ldots,y_n)\) be an even labeled list, with parity
set \(B\). Put \(A=\{p,q\}\), \(C=A\triangle B\).

The complete finite allocation identity MI17 gives
\[
 \operatorname{Cov}_\nu(\sigma_p\sigma_q,\sigma_{\mathbf y})
 =\frac{1}{Z_\varnothing^2}
   \sum_{\partial n_1=C,\ \partial n_2=\varnothing}
        w(n_1)w(n_2)\,
          1_{\mathcal F_B(n_1+n_2)^c}.
\tag{MD2}
\]
For clarity, this identity is finite combinatorics: fix every labeled
copy of the total current. The map from red/blue assignments to the
red boundary is linear over the two-element field. Each attainable
boundary has the same number of preimages; attainability is exactly
even parity in every component. Summing the resulting identical
fibers gives MI17, and subtracting the admissible fiber gives MD2.
Zero edge couplings and coincident physical source locations are
included; no source partition function is divided by zero.

In every component of the total current, the numbers of \(A\) and
\(B\) vertices have the same parity, because the number of vertices
of \(C=\partial(n_1+n_2)\) is even. It follows that
\(\mathcal F_B^c\) is exactly the event that \(p\) and \(q\) lie in
different components. On this event the component of the fixed
endpoint \(p\) contains an odd number of \(B\) vertices.

Consequently it suffices to sum over the external labels connected
to \(p\); no second union over the local endpoint \(q\) is needed.
The finite two-source switching identity then gives
\[
 0\le \operatorname{Cov}_\nu(\sigma_p\sigma_q,\sigma_{\mathbf y})
 \le \sum_{i=1}^n G_\nu(p,y_i)\,
               \nu\left(\sigma_q\prod_{j\ne i}\sigma_{y_j}\right).
\tag{MD3}
\]
If \(p=y_i\), the length-zero connection has factor \(G_\nu(p,p)=1\)
and the two identical labels cancel. The displayed remaining
monomial is still correct. Repeated external labels only enlarge
the union relative to their parity set. When that set is empty,
the failure event in MD2 is empty. These observations also cover
collisions at \(q\).

Apply the ordinary first-spin recursion M12 with the remaining
fixed endpoint \(q\), then the pairing bound M13 to the remaining
external labels. With \(\mathfrak P(I)\) the set of pairings of an
even labeled index set \(I\), this gives
\[
 0\le \operatorname{Cov}_\nu(\sigma_p\sigma_q,\sigma_{\mathbf y})
 \le\sum_{i\ne j}G_\nu(p,y_i)G_\nu(q,y_j)
       \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                   \prod_{\{k,l\}\in P}G_\nu(y_k,y_l).
\tag{MD4}
\]
The empty pairing has weight one. Both recursions are finite
current identities with labeled spin occurrences, so this expression
is valid with all repeated positions. It is not a hypothesis about
the sign or size of a high connected cumulant.

For real Schwartz sources define, at each fixed mesh,
\[
 h_{\nu,i}(u)=|b_a|\sum_xG_\nu(u,x)|f_i(ax)|,\qquad
 V_{\nu,ij}=\nu[\Phi_a(|f_i|)\Phi_a(|f_j|)].
\]
Taking absolute source weights in MD4 proves
\[
 \left|\operatorname{Cov}_\nu
       \left(\sigma_p\sigma_q,\prod_{j=1}^n\Phi_a(f_j)\right)\right|
 \le \sum_{i\ne j}h_{\nu,i}(p)h_{\nu,j}(q)
       \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                              \prod_{\{k,l\}\in P}V_{\nu,kl}.
\tag{MD5}
\]
This is first applied to finite spin sums. At a fixed mesh their
absolute Schwartz tails are deterministic, and pass the bound to
the displayed infinite sums in the prescribed free state.

## 2. The actual upward source resolvent

Use exactly SU's original free critical state, original mesh set,
normalization \(b_a\ne0\), bump premise M0 and
\(q_a=a^3/|b_a|\). Write
\[
 \delta_e^+=(K_e-\beta)_+,\quad
 \delta_e^-=(\beta-K_e)_+,\quad
 D_\pm=\sum_e\delta_e^\pm,\quad L=\min(K,\beta).
\]
The modification is finite at every mesh and \(K_e\ge0\).
Let \(U\) be the set of endpoints of the upward edges. On this
finite set let \(\Gamma_{uv}=G(u,v)\), and let the symmetric
entrywise nonnegative matrix \(A\) have entry \(\delta^+_{\{u,v\}}\)
on each upward edge and zero elsewhere. Assume
\(\operatorname{spr}(\Gamma A)<1\).
For every source put
\[
 \begin{split}
 h_i(u)&=|b_a|\sum_xG(u,x)|f_i(ax)|,\qquad u\in U,\\
 R_s&=(I-s\Gamma A)^{-1},\\
 Q_{ij}&=h_i^T A(I-\Gamma A)^{-1}h_j\ge0,\qquad
 V_{0,ij}=\mu[\Phi_a(|f_i|)\Phi_a(|f_j|)] .
 \end{split}
\tag{MD6}
\]
The matrix is finite and the Neumann series is entrywise
nonnegative. The symmetry of \(A,\Gamma\) makes \(Q_{ij}=Q_{ji}\).
No positive semidefiniteness of \(A\) or Loewner ordering is used.
If there are no upward edges, every \(Q_{ij}\) is defined to be zero.

For the actual path \(J_s=L+s\delta^+\), \(0\le s\le1\),
SU's proved comparison with \(\beta+s\delta^+\) gives
\[
 h_{J_s,i}|_U\le R_s h_i,\qquad
 V_{J_s,ij}\le V_{0,ij}+Q_{ij}=:V^*_{ij}.
\tag{MD7}
\]
The second bound follows by domination by the upward-only state,
then SU's actual integrated two-point increase. It is not obtained
by subtracting two unrelated upper bounds. On the downward path
from \(\beta\) to \(L\), the corresponding budget is simply
\(h_{\nu,i}(u)\le\mathfrak M q_a\mathcal W(|f_i|)\) and
\(V_{\nu,ij}\le V_{0,ij}\).

The complete derivative of the finite resolvent has the useful
bilinear form
\[
 \frac{d}{ds}\left[s\,h_i^TA(I-s\Gamma A)^{-1}h_j\right]
       =(R_s h_i)^T A(R_s h_j),\qquad
 \int_0^1(R_s h_i)^T A(R_s h_j)\,ds=Q_{ij}.
\tag{MD8}
\]
For example, \(R_s'=R_s\Gamma A R_s\) and
\(R_s+sR_s\Gamma A R_s=R_s^2\). The push-through identity
\(R_s^TA=A R_s\) then proves the first equality. Its value at
\(s=0\) is zero, proving the integral formula. The equality
holds for different nonnegative source vectors, not only on the
diagonal.

## 3. Integrating the physical bond derivatives

Set
\[
 W_i=\mathcal W(|f_i|),\qquad
 B_{ij}=2D_-\mathfrak M^2q_a^2W_iW_j+Q_{ij},\qquad
 V^*_{ij}=V_{0,ij}+Q_{ij}.
\tag{MD9}
\]
In a finite box the exact Gibbs derivative of
\(F_a=\prod_j\Phi_a(f_j)\) is
\(\partial_{J_e}\nu_J(F_a)=\operatorname{Cov}_{\nu_J}(\sigma_e,F_a)\).
All involved functions are finite sums at this stage.

For the upward path, apply MD5, multiply by \(\delta_e^+\),
and sum the actual unordered edges \(e=\{p,q\}\). The two ordered
external choices \(i,j\) and \(j,i\) combine to
\[
 \sum_e\delta_e^+
   [h_i(p)h_j(q)+h_j(p)h_i(q)]
       =h_i^T A h_j.
\]
This identity is also valid for the upper vectors \(R_s h_i\).
The remaining pairing product is at most its \(V^*\) value,
independently of \(s\). MD8 therefore integrates this path with
cost \(Q_{ij}\) for each unordered pair of external legs.

On the downward path the same ordered pair has cost at most
\(2D_-\mathfrak M^2q_a^2W_iW_j\). Adding the two paths proves
\[
 \boxed{\quad
 |\mu_K F_a-\mu F_a|
 \le\sum_{i<j}B_{ij}
        \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                               \prod_{\{k,l\}\in P}V^*_{kl}.
 \quad}
\tag{MD10}
\]
This establishes MD1 with all path couplings nonnegative. Odd
degrees have expectation zero in both laws; degrees zero and
one need no estimate. For \(n=2\) this is exactly the sharp
variance-change budget already available in SU.

For a single real source \(f\), abbreviate \(B=B_{ff}\) and
\(V^*=V^*_{ff}\). Counting the unordered external pair and the
remaining pairings gives, for every \(r\ge1\),
\[
 |\mu_K\Phi_a(f)^{2r}-\mu\Phi_a(f)^{2r}|
       \le r(2r-1)!!\,B(V^*)^{r-1}.
\tag{MD11}
\]
Indeed, \(\binom{2r}{2}(2r-3)!!=r(2r-1)!!\).
Pairing bounds the absolute even moments by
\((2r-1)!!(V^*)^r\), in both marginals. The characteristic
series is thus absolutely integrable. Summing MD11 gives
\[
 \boxed{\quad
 |\mu_K e^{it\Phi_a(f)}-\mu e^{it\Phi_a(f)}|
 \le \frac{t^2}{2}\,B\,e^{t^2V^*/2}.
 \quad}
\tag{MD12}
\]
The identity used here is
\((2r-1)!!/(2r)!=1/(2^r r!)\). At a fixed mesh, the deterministic
boundedness of the Schwartz spin sum is a second justification of
the series interchange. A fixed joint characteristic is obtained
by replacing \(tf\) with its actual real linear combination of tests.
No uniformity in arbitrary growing characteristic frequency is claimed.

## 4. A single Hilbert envelope and the mesh criterion

Let \(H,\rho_H\) be SU's fixed weighted Sobolev space and summable
point-evaluation majorant. The envelope spin sums are absolutely
convergent at every mesh, even though \(\rho_H\) need not be Schwartz.
Put
\[
 \begin{split}
 B_H&=2D_-\mathfrak M^2q_a^2\mathcal W(\rho_H)^2
                               +Q_a(\rho_H,\rho_H),\\
 V_H^*&=\mu[\Phi_a(\rho_H)^2]+Q_a(\rho_H,\rho_H).
 \end{split}
\tag{MD13}
\]
Point evaluation gives \(|f_i(z)|\le\|f_i\|_H\rho_H(z)\).
Entrywise positivity of the source matrices and ordinary positive
correlations imply
\(B_{ij}\le\|f_i\|_H\|f_j\|_H B_H\) and
\(V^*_{ij}\le\|f_i\|_H\|f_j\|_H V_H^*\). Consequently
\[
 |\mu_K F_a-\mu F_a|
 \le \binom n2(n-3)!!\,B_H(V_H^*)^{(n-2)/2}
                               \prod_{j=1}^n\|f_j\|_H .
\tag{MD14}
\]
For \(n=2\), use \((-1)!!=1\).
The original-mesh M0 bound makes the original envelope variance
uniformly bounded. Hence \(B_H\to0\) implies bounded \(V_H^*\)
and convergence of every fixed mixed-moment difference at order
\(O(B_H)\). SU's whole-field Wasserstein comparison remains at
order \(O(\sqrt{B_H})\).

In particular, if \(\lambda=\|\Gamma A\|_{\infty\to\infty}<1\),
SU's source resolvent bound gives
\[
 B_H\le2\mathfrak M^2q_a^2\mathcal W(\rho_H)^2
                  \left(D_-+\frac{D_+}{1-\lambda}\right).
\tag{MD15}
\]
There is a single power of \(1-\lambda\), inherited from the
exact derivative integral MD8. Replacing it by two independent
endpoint suprema before integrating would lose this precision.
The spectral-radius formulation MD13 remains available even
when this particular row-sum bound fails.

## 5. Two downward states and explicit source-history mixtures

For any two actual finite downward modifications
\(0\le K,L\le\beta\), the straight path stays below the original
state and has total absolute dose \(D_{KL}=\sum_e|K_e-L_e|\).
The argument above gives MD10 with
\[
 B_{ij}=2D_{KL}\mathfrak M^2q_a^2W_iW_j,\qquad
 V^*_{ij}=V_{0,ij}.
\tag{MD16}
\]
This is a direct improvement of the higher-degree DS23/MI33
comparison. It needs no detour through two separate square-root
doses. Neither state has to be translation invariant.

If a probability experiment first chooses a finite downward
modification and then samples its specified free law, integrate
MD16 over that choice. The bound uses its actual mean dose.
For the source-history experiment EX25, this yields
\[
 \left|\overline\mu_{B,N}\prod_{j=1}^n\Phi_a(f_j)
                    -\mu\prod_{j=1}^n\Phi_a(f_j)\right|
 \le C_{n,\mathbf f,\mathfrak M}\,
                         \beta q_a^2 d_{B,N}.
\tag{MD17}
\]
The original-law fallback contributes zero. For each finite \(N\),
the experiment is a finite mixture; countable mixtures follow
under finite mean dose. The constant is uniform over downward
graphs because their field moment budget is the original one.
This statement improves the auxiliary field's fixed-moment rate
in EX26. Its spin law still does not realize every physical
\(\sigma_B\)-inserted observable; the EX tensor record and
incomplete-history remainder remain necessary.

Under \(b_a=ca^{3-\Delta}\), a downward dose \(O(a^{-1})\) gives
\[
 |\mu_K F_a-\mu F_a|=O(a^{2\Delta-1})
 \quad\hbox{for every fixed even degree}.
\tag{MD18}
\]
The same rate holds for the small upward line perturbations
with uniform \(\lambda<1\) already justified in SU. SU's
original-mesh IR alternative with upward strength
\(O(1/\log(2+a^{-1}))\), and no downward dose, improves this to
\(O(a^{2\Delta-1}/\log(2+a^{-1}))\).
The distinct all-mesh MMS and original-mesh IR assumptions of
those geometric examples are inherited exactly; no new pointwise
critical power law is being deduced here.

## 6. Limit order, failure record and source scope

All derivative proofs begin in finite free boxes with finitely many
field positions. At a fixed mesh the finitely modified free laws are
bounded positive local density changes of the original law.
The spin expectations and bounded local derivatives have their
specified free limits. The bounds above are uniform in the containing
box, because the SU majorant uses the original infinite-volume \(G\).
Deterministic Schwartz tails then pass every finite-degree product
through the limit. No interchange of a mesh limit with a current
connectivity event is used.

This improvement addresses a former loss in fixed field moments.
It supplies neither an improved Wasserstein exponent nor a bound
on all microscopic observables of the changed state. In particular:

1. Dropping the local mean before a general even insertion is
   invalid. MD2 starts with the exact covariance produced by a
   physical coupling derivative.
2. The factor \(Q_{ij}\) is a source-weighted positive scalar,
   not a positive semidefinite matrix assertion about \(A\).
3. Moment convergence along a perturbation transfers only the
   original field limits that actually exist. M0, pure powers,
   all-mesh uniqueness and non-Gaussianity remain unproved for
   the target model.
4. A raw tensor contains \(O(a^{-3})\) local terms at fixed
   physical support. A two-attachment bound of size \(q_a^2\)
   alone leaves \(a^{2\Delta-3}\). Signed tensor cancellation,
   the source Ward contact and the special-conformal shell
   therefore still need new evidence.
5. An endogenous current-selected spin sample cannot be replaced
   by the external mixture in MD17 without EX's exact experiment.

Root read the complete frozen MI proof
8e1a1b3d2e26ff08acb59f3f2774b0b30c66a7f4, including MI17–MI27;
authored SU and read its complete independent review; and reviewed
the complete EX proof. M10–M15 were independently rebuilt in
batch 10 and their finite recursion is reused here. SU's source
label BW25 was corrected to BW26 before this note; neither older
estimate is silently enlarged.

The fixed-endpoint improvement was derived by root while integrating
MI and SU. The MI author independently obtained the same sharpening
and checked the collision cases. The MI author also proposed retaining
the exact integral \(Q_{ij}\), which root reconstructed as MD8
and incorporated here. These are substantive pre-draft contributions.
The MI author's complete check was initially described as nonauthor
review. The batch scope reviewer correctly required that it be
relabeled a complete collaborator check; its mathematical reconstruction
has been retained in full. A second complete review was performed by
/root/source_exterior, who did not participate in deriving MD, and
is the independent nonauthor review of this argument. Root read both
complete reports and accepts this role correction. No equation,
constant, hypothesis or limit order changed.

No new external theorem is invoked beyond the already scoped
finite-current, pairing and SU inputs. No numerical checker was
run or used as evidence.
