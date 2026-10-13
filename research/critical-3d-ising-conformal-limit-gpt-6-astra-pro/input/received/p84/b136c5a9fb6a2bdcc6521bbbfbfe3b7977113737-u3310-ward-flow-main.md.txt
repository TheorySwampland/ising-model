# 原态 Ward 响应的有限时间积分与自动一致性

Unit Ising 3.3.10. Batch 07. Author: /root/trace_conformal.
Status: approved after root's complete [nonauthor review](review-ward-flow-response.md),
including WF18a; the author has read that review in full. The original
scaling-limit problem is not solved. This note does not assume that its
target field exists.

## 0. Result and distinction from the existing conditional bridge

The finite density from FT admits an exact Duhamel formula involving the
**original auxiliary law** at transported sources. The derivative of its
Gaussian contact is retained explicitly. No tilted-law moment estimate and
no original spin moment premise are needed for that identity.

Under the original single-bump second-moment premise, the same finite
density's characteristic response is uniformly twice continuously
differentiable in time, even though no uniform Lq norm of the density has
been proved. There is also a precise automatic compactness principle:
pointwise vanishing of any fixed-degree multilinear Ward hierarchy implies
uniform vanishing on compact test families. Combining that principle with
the original Ising moment bound permits integration degree by degree and
only then summation to characteristic functions. It avoids Taylor expanding
an uncontrolled raw-stress insertion.

The actual full Ward hierarchy and the signed stress in a conformal cutoff
region remain unproved. They are separate hypotheses in the corresponding
application below. General compact diffeomorphisms retain their stress
response and are not asserted to be symmetries.

The existing peer 3.3.5 [ward-bridge.md, §§5–6](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md)
has been read completely in those sections. It already integrates the
continuous, smooth separated-kernel conformal Ward equations and completes
the finite Möbius domain. The new statements here concern quantitative
original-lattice source families, exact finite auxiliary densities, and the
automatic uniformity of fixed-degree lattice functionals before a target
kernel or field exists. The old continuous integration is not claimed anew.

## 1. Model, notation, and explicit moment premise

The spin law is the prescribed critical free NN state μ. Use the same
Q0, actual component centers, and double off-diagonal contraction as CW1,
with no extra a3. Set b=b_a=c a^(3−Δ), c>0 and 1/2<Δ<1 when a rate is
specialized. All statements may be restricted to an arbitrary fixed mesh
set tending to zero; none promotes subsequence information to all meshes.

Fix a real v in C_c^∞(R3;R3), and use **exactly** the corrected CW/FT stencil
M, ω_a, D=diag ω_a, κ=3/2−Δ, and K=M−κD. Thus M is skew, usually not
row-zero, and Tr K=0. Write
\[
 B=\lambda I+\beta N,\quad C=B^{-1},\quad
 L_s=e^{sK},\quad P_s=BL_s^{\mathsf T}C,
 \quad h_s=P_s f_a.                                      \tag{WF1}
\]
Here λ>6β, β=β_c, f_a=(f(ax))_x. The original HS coupling has
φ=Bσ+η, ψ=Cφ=σ+ζ, with ζ independent Gaussian of covariance C.
For a real summable source array h let
\[
 \Phi_a(h)=b\,\sigma^{\mathsf T}h,\quad
 Y_a(h)=b\,\psi^{\mathsf T}h,\quad
 \chi_a(h)=\mu e^{i\Phi_a(h)},\quad q_a(h)=b^2h^{\mathsf T}Ch.
                                                               \tag{WF2}
\]
For a continuum test the sampled array is understood. E denotes the
original joint/auxiliary expectation, never a new posterior or tilted law.

The score and finite density are the actual ones from CW/FT:
\[
 \mathcal A_K=(C\phi-\tanh\phi)^{\mathsf T}K\phi-\operatorname{Tr}K,
 \qquad R_s=\exp\{S_I(\phi_I)-S_I((L_{-s}\phi)_I)\}.       \tag{WF3}
\]
I contains the finite active set. S_I uses the restriction of the original
infinite C and its exterior linear term. It is not formed with B_II^-1.

When stated, **(M)** is the prior single nonnegative-bump second-moment
bound, on the same mesh set. By the fully read [moment-transfer.md](moment-transfer.md),
after fixing its box size and platform constant, there are a constant V<∞
and a continuous Schwartz seminorm W of the box-supremum form such that
\[
 \|\Phi_a(f)\|_2\le\sqrt V W(f),\qquad
 \mu|\Phi_a(f)|^{2m}\le(2m-1)!! V^m W(f)^{2m}.
                                                               \tag{WF4}
\]
The same estimates hold for uniformly controlled smooth extensions of
source arrays. Their proof is the old original-Ising pairing/translation
argument, not a Gaussian law assumption. No part of this note proves (M).

## 2. Exact finite-density Duhamel identity in the original law

Put q_s=q_a(h_s), q_0=q_a(f_a), and define the deconvolved density response
\[
 \mathscr D_a(s;f)
 =e^{q_s/2}E[(R_s-1)e^{iY_a(f)}].                         \tag{WF5}
\]
FT's exact finite change of variables and Gaussian conditioning give
\[
 \mathscr D_a(s;f)
 =\chi_a(h_s)-e^{(q_s-q_0)/2}\chi_a(f).                   \tag{WF6}
\]
In particular q_s and q_0 cannot be interchanged before this subtraction.

The useful new exact derivative is
\[
 \frac{d}{ds}\chi_a(h_s)
 =e^{q_s/2}E[\mathcal A_K e^{iY_a(h_s)}]
       +\frac{q_s'}2\chi_a(h_s).                         \tag{WF7}
\]
To prove it, first work at fixed a. The source identity
Y_a(f)(L_sφ)=Y_a(P_s f)(φ) is exact, and K commutes with L_s.
Therefore differentiating E F(L_sφ), with F=e^{iY_a(f)}, is the same as
applying the generator Kφ·∇ to F∘L_s. Conditional integration by parts in
the genuine action S_I gives
\[
 \frac d{ds}E e^{iY_a(h_s)}
 =E[\mathcal A_K e^{iY_a(h_s)}].
\]
Multiplication by e^(q_s/2) proves WF7. Fixed-a differentiation is valid:
K acts in a finite set, all required linear/quadratic coordinates have
finite moments in the original Gaussian mixture, and the exponential has
modulus one. Schwartz tails are absolutely summable in the spin part and
converge in the Gaussian L2 norm. No uniform bound in a is used here.

Integrating WF7 and using WF6 yields the exact formula
\[
\begin{split}
 \mathscr D_a(T;f)
 ={}&\int_0^T e^{q_s/2}E[\mathcal A_K e^{iY_a(h_s)}]\,ds\\
 &+\frac12\int_0^T q_s'\chi_a(h_s)\,ds
 -(e^{(q_T-q_0)/2}-1)\chi_a(f).                           \tag{WF8}
\end{split}
\]
The last two terms are actual Gaussian contacts, with the displayed signs.
This is not integration under R_s times the original law.

FT's uniform Schwartz stability also controls any fixed number of time
derivatives. Indeed h_s=Be^(-sA)Cf, A=M+κD; for fixed j its j-th derivative
is B(-A)^j e^(-sA)Cf. The centered-shift operator A maps each higher
Schwartz seminorm to a fixed lower one uniformly in a, while FT13–FT16
control the exponential. Consequently, for |s|≤T and j=0,1,2,
\[
 |\partial_s^j q_s|\le C_{f,v,T,j} b^2a^{-3}.             \tag{WF9}
\]
This follows also directly from the ℓ2 norm O(a^-3/2) of each uniformly
Schwartz sampled coefficient array and the uniform operator norm of C.
Under b^2a^-3≤C0, the last line of WF8 has absolute value at most
C b^2a^-3. This bound and WF8 require **no (M)**. For the target powers it
vanishes. Neither E|R_s|^q for q>1 nor total-variation convergence follows.

## 3. (M) automatically pays compact-source time regularity

For real f,h, the first source derivative exists and obeys
\[
 D\chi_a(f)[h]=i\mu[\Phi_a(h)e^{i\Phi_a(f)}],\qquad
 |D\chi_a(f)[h]|\le\sqrt V W(h).                          \tag{WF10}
\]
The difference estimate, uniform in a, is
\[
 |D\chi_a(f)[h]-D\chi_a(g)[k]|
 \le\sqrt V W(h-k)+V W(k)W(f-g).                         \tag{WF11}
\]
Indeed split the difference into its h−k part and its change of phase,
use |e^(iu)−e^(iv)|≤|u−v|, then apply Cauchy–Schwarz and WF4. More generally
\[
 D^r\chi_a(f)[h_1,\ldots,h_r]
 =i^r\mu[\prod_j\Phi_a(h_j)e^{i\Phi_a(f)}]               \tag{WF12}
\]
has the uniform fixed-r seminorm bound furnished by WF4 and Hölder.

For a C² path g_s in Schwartz space, contained with its first two
derivatives in bounded sets, the characteristic path z_a(s)=χ_a(g_s)
satisfies
\[
\begin{split}
 z_a'(s)&=i\mu[\Phi_a(g_s')e^{i\Phi_a(g_s)}],\\
 |z_a'(s)|&\le\sqrt V W(g_s'),\\
 |z_a''(s)|&\le\sqrt V W(g_s'')+V W(g_s')^2.              \tag{WF13}
\end{split}
\]
Thus its first derivatives are uniformly bounded and equicontinuous on compact time
intervals. The same conclusion holds for the a-dependent paths h_s in
WF1: the coefficient bounds above are uniform, so no compactness of a
particular interpolation in the mesh parameter is required.

Combining WF6, WF9 and WF13 proves the new actual density-response bound
\[
 \sup_{a,|s|\le T}
 \bigl(|\mathscr D_a(s;f)|+|\partial_s\mathscr D_a(s;f)|
                  +|\partial_s^2\mathscr D_a(s;f)|\bigr)
 <\infty.                                                \tag{WF14}
\]
It depends only on the stated source/flow seminorms, V and C0. Uniform
regularity of these **tested** positive-density responses is therefore
already available under (M), without a density Lq estimate. It does not
say that the response or its derivative vanishes.

An immediate integration consequence is precise: if z_a'(s)→0 for each
fixed s along such a path, then z_a'→0 uniformly on every compact time
interval and z_a(T)−z_a(0)→0 uniformly in T there. A finite net and WF13
prove the first assertion; the fundamental theorem of calculus proves
the second. A single characteristic source value cannot serve as this
pointwise hypothesis for all the different g_s.

## 4. A self-contained multilinear uniformity lemma

Let E_1,...,E_r be Fréchet spaces with increasing defining seminorms.
Suppose {F_α} is a family of jointly continuous r-linear scalar forms
and is pointwise bounded on every tuple. Then there exist continuous
seminorms p_j and C such that
\[
 |F_\alpha(x_1,\ldots,x_r)|\le C\prod_jp_j(x_j)
 \quad\hbox{for all α and all tuples}.                    \tag{WF15}
\]
Here is a proof, to avoid assuming that boundedness only on simple tensors
is automatically boundedness on a completed tensor product. For r=1,
the closed sets {x:sup_α|F_α(x)|≤m} cover E_1. Baire, subtraction, and
linearity give a common neighborhood bound and then a seminorm bound.
For r>1, fix x_1 and apply the induction hypothesis to the remaining
r−1 arguments. After increasing the defining seminorm index and the
constant, x_1 belongs to one of the closed absolutely convex sets
\[
 A_m=\{x:\ |F_\alpha(x,x_2,\ldots,x_r)|
          \le m\prod_{j=2}^r p_{j,m}(x_j)
          \text{ for every α and all remaining arguments}\}.
\]
They cover E_1. Baire gives an A_m with nonempty interior, hence by
absolute convexity a neighborhood of zero inside it. Homogeneity gives
WF15. This works for an arbitrary, even uncountable, index family.

If F_a(x_1,...,x_r)→0 pointwise, and the whole family is pointwise bounded,
then WF15 plus a finite-net/telescoping argument gives
\[
 \sup_{x_j\in K_j}|F_a(x_1,\ldots,x_r)|\longrightarrow0
 \quad\hbox{for any compact }K_j\subset E_j.              \tag{WF16}
\]
No quantitative convergence rate is obtained. Uniformity on arbitrary
bounded sets would require an additional compactness argument; compact
sets are all that the flow application needs.

## 5. Applying the lemma to the actual polynomial Ward hierarchy

For a fixed compact vector-field support K, use the Fréchet space
D_K of smooth vector fields supported in K, and use Schwartz space for
each scalar source. Define on the actual lattice
\[
\begin{split}
 S_{a,n}(v;\mathbf f)
   &=\mu[T_a^0(\mathcal C(v))\prod_{r=1}^n\Phi_a(f_r)],\\
 G_{a,n}(v;\mathbf f)
   &=\sum_r\mu[\Phi_a(L_v^\Delta f_r)
                        \prod_{j\ne r}\Phi_a(f_j)],\\
 W_{a,n}(v;\mathbf f)&=Z S_{a,n}(v;\mathbf f)
                                      +G_{a,n}(v;\mathbf f),
 \qquad L_v^\Delta=v\cdot\nabla+(3-\Delta)\operatorname{div}v/3.
                                                               \tag{WF17}
\end{split}
\]
These are continuous (n+1)-linear forms at each fixed mesh. This follows
from bounded spins, finite support of the strain source, absolute
Schwartz summation, and continuity of (v,f)↦L_v^Δf. The same is true on
closed source subspaces with a specified common support.

Hence a pointwise limit W_{a,n}→0 for all fixed tuples automatically
holds uniformly on compact families by WF16; likewise for S_{a,n} if
its pointwise limit is zero. With the specified pure-power b_a,
pointwise convergence near a=0 indeed gives pointwise boundedness of
the entire family 0<a≤1: for a bounded away from zero the elementary
bounded-spin estimates are uniform. No (M) is needed for this purely
multilinear implication. No target distribution or mixed stress limit
is presumed.

Let g_{r,s}=U_{s,Δ}f_r for the continuum flow of the fixed compact v.
Then g'_{r,s}=−L_v^Δg_{r,s}; its time image is compact in Schwartz space.
At each fixed mesh, differentiation gives the exact original-state formula
\[
 \mu\prod_r\Phi_a(g_{r,T})-\mu\prod_r\Phi_a(f_r)
 =\int_0^T\{Z S_{a,n}(v;\mathbf g_s)
                         -W_{a,n}(v;\mathbf g_s)\}\,ds.  \tag{WF18}
\]
Consequently, if both W_{a,n} and S_{a,n} vanish pointwise on the relevant
source space, the left side vanishes uniformly for T in a bounded interval.
This conclusion needs neither a separate uniform-in-time hypothesis nor
a changed-law estimate. It does require both actual pointwise assertions.
Full Ward vanishing alone leaves precisely the integrated stress term.

For a conformal cutoff application, all probe trajectories must lie in
an open set on which v agrees with the required conformal generator.
There C(v)=0, and S_{a,n} is the remaining actual connecting-region
insertion, including its full lattice stencil. Its pointwise vanishing
is still the signed SCT/gluing problem. For general compact v the stress
in WF18 is an ordinary physical response and is not set to zero.

The usual iterated cutoff limit also suffices; uniformity in the cutoff
radius is not a new requirement. To be explicit, let ξ be the prescribed
conformal generator on a neighborhood of a fixed compact probe tube K0,
and let v_R equal ξ on that neighborhood for every sufficiently large R.
For sources in the closed Fréchet subspace D_K0, the functional
G_{a,n}(v_R;f) is exactly independent of R, since L_{v_R}f=L_ξf.
If, with the **same fixed Z**, for every fixed source tuple one has
\[
 W_{a,n}(v_R;\mathbf f)\to0\quad\hbox{for each fixed R},
 \qquad
 \lim_{R\to\infty}\limsup_{a\to0}
          |S_{a,n}(v_R;\mathbf f)|=0,                    \tag{WF18a}
\]
then the identity G=W−ZS first at fixed R and then as R→∞ gives
G_{a,n}(ξ;f)→0. Apply WF15–WF16 directly to this n-linear functional of
the scalar sources. Its compact-family convergence is automatic; no
uniform bound on the growing family v_R in a single D_K is asserted or
needed. Integrating the resulting source derivative gives exactly the
same finite moment conclusion as WF18 on the compact safe tube. Thus the
signed shell may retain its natural iterated R/a limits. Its actual
vanishing, including the full tensor and contacts, is still unproved.

Now suppose these pointwise conditions hold for every fixed n and that
(M) holds. Then finite characteristic invariance follows without an
all-degree estimate on S or W. For a real X, Taylor's integral remainder
on the imaginary axis gives
\[
 \left|\mu e^{iX}-\sum_{j=0}^{2m-1}\frac{i^j}{j!}\mu X^j\right|
 \le\frac{\mu|X|^{2m}}{(2m)!}.
\]
For X=Φ_a(g_s), WF4 makes the right side at most
\[
 \frac{(V W(g_s)^2/2)^m}{m!}.                            \tag{WF19}
\]
The bound is uniform over the compact source path. First use WF18 for
the finitely many degrees below 2m, then send m→∞. This proves
\[
 \sup_{|T|\le T_0}|\chi_a(U_{T,Δ}f)-\chi_a(f)|\to0,
 \qquad
 \sup_{|T|\le T_0}|\mathscr D_a(T;f)|\to0.              \tag{WF20}
\]
The second assertion uses FT's source consistency and WF6, whose
deterministic correction is already paid. More quantitatively, under (M)
WF6 and the O_S(a²) source consistency give
\[
 \sup_{|s|\le T_0}
 |\mathscr D_a(s;f)-\chi_a(U_{s,\Delta}f)+\chi_a(f)|
 \le C(a^2+b_a^2a^{-3}).
\]
Joint characteristic sources
are handled by f=Σt_r f_r with t in a compact set. Finite products of safe
flow segments are handled successively; FT's reversed source-product
order and its two-segment admissible SCT construction remain in force.

Crucially, WF19 is applied to spin endpoint moments **after** integrating
each fixed degree. No series of unknown raw-stress expectations is summed,
and no rate uniform in the polynomial degree is required.

This is a reduction in the number of independent estimates that a future
proof must supply. It does not establish either pointwise hypothesis in
WF18, the common finite nonzero Z, (M), or the original limit. For SCT it
applies to compact probe neighborhoods following safe finite trajectories;
it does not assert that a singular global SCT acts on every Schwartz test.

## 6. A no-(M) finite Ward/stress comparison with a paid error

There is also a quantitative interface that holds now, without assuming
any Ward vanishing. Put g_s=U_{s,Δ}f and q_a^G(g_s)=q_a((g_s)_a).
CW28 with the same fixed Z and Δ, applied to this compact Schwartz family,
is uniform for |s|≤T. The constants in its proof use finitely many source
seminorms; the scalar-stencil, signed-variance, and slow-source bounds are
unchanged. Since
\[
 \frac d{ds}\chi_a(g_s)
       =-i\mu[\Phi_a(L_v^\Delta g_s)e^{i\Phi_a(g_s)}],
\]
CW28 and FT26 give the **actual finite comparison**
\[
\begin{split}
 \mathscr D_a(T;f)
 ={}&\int_0^T\Big\{Z\mu[T_a^0(\mathcal C(v))e^{i\Phi_a(g_s)}]
       -e^{q_a^G(g_s)/2}
          E[\mathcal J_a^{Z,\Delta}(v)e^{iY_a(g_s)}]\Big\}\,ds\\
 &+O_{v,f,T,Z,\Delta,C_0}
       (\sqrt a+|b_a|a^{-1/2}+b_a^2a^{-3}).               \tag{WF21}
\end{split}
\]
Here J=Z(Q_M−Q_Θ)−A_K is exactly CW's full compressible score combination.
WF21 holds for any fixed finite Z; it does not select a physical Z_T.
The displayed error vanishes in the original target exponent range.
All expectations in the integrand are in the same original law.

The endpoint q_T from P_T, the internal q_a^G(g_s), and the retained
Bernoulli factor bar q from CW30 are distinct. WF21 has not deleted one
of them against an unknown raw response. A retained rewrite must retain
CW30's factor and contacts. The raw-stress Ψ→Ξ phase replacement now
extends from RT's off-diagonal result to the entire pointwise-traceless
tensor by [DO26](diagonal-os-response.md): the full stress endpoints and
all scalar probes, including Ψ's NN collar, must lie on opposite sides
of one fixed coordinate plane with a positive physical gap, and any
bounded retained multiplier uses only the probe side. Scalar trace and
a general cutoff shell are not covered.

The finite score formula WF8 and the Ward/stress formula WF21 are
complementary: the former is exact with explicit Gaussian contacts; the
latter exposes the still-unproved physical cancellation with a known
original-state error. Neither formula asks for an additional tilted-law
estimate just to make finite-time integration legitimate.

## 7. What fails without a source-moment budget

The original no-(M) Gaussian-domination estimate gives only
\[
 \|\Phi_a(h)\|_p\le C_{p,h}|b_a|a^{-5/2}.               \tag{WF22}
\]
For target powers its right side is proportional to a^(1/2−Δ), which
need not be uniformly bounded. It therefore does not pay WF13 or exclude
a concentration of a characteristic derivative in a shrinking time layer.

This is a real logical distinction even for characteristic functions.
As a calibration example, let X_ε be centered Gaussian with variance
ε^-2 and take the scalar source path g_s=s, 0≤s≤T. Then
\[
 z_\varepsilon(s)=e^{-s^2/(2\varepsilon^2)},\qquad
 z_\varepsilon'(s)=-s\varepsilon^{-2}e^{-s^2/(2\varepsilon^2)}.
                                                               \tag{WF23}
\]
For every fixed s, including s=0, the derivative tends to zero. Yet
z_ε(T)−z_ε(0)→−1 for every T>0. Its time integral has a boundary layer.
This is not an Ising counterexample and does not contradict the
multilinear hierarchy statement; that hierarchy does not vanish here.
It identifies why pointwise characteristic cancellation cannot simply
be integrated without some domination or equicontinuity input.

For a specified source path, a weaker alternative to the whole premise
(M) is sufficient: a uniform integrable bound on
μ|Φ_a(g_s')| permits dominated integration of pointwise characteristic
derivative cancellation. Uniform bounds on
μ|Φ_a(g_s'')| and μ|Φ_a(g_s')|² give the explicit equicontinuity in WF13.
These are original-state path estimates, not density Lq assumptions.
They have not been proved from the current no-(M) critical estimates.

## 8. Provenance and handoff

Read baseline supplied by root: c7096116896b587e2d19d4882a231cc704618627,
tree c1c89942cf83c679827e43ea863d083e3d840b15. Current ENTRY,
input/problem.md, input/README.md, and full open-estimate §12 were read.
The rules are unchanged; AGENTS2 was not read. Other units were read only.

Newly fully read owned input:
moment-transfer.md, blob 7bb8d3ce97680dc8e090ef863e077c9bf85d811e.
Its existing self-contained finite Ising pairing proof and M9/M16
quantitative seminorm bounds are used; their source attribution is kept.
No independent new pairing theorem is claimed.

CW main blob 77ce042aec71ae98759ef861b0e36fe14732606f and FT main blob
c9177deb3b535858ea102077a23b7bb092d6484d were completely read and mutually
reviewed in batch 06; the present author wrote CW and was FT's nonauthor
reviewer. This batch re-read the precise CW28/CW29 and FT source/density
interfaces as needed, rather than claiming a fresh independent audit of
their shared stencil.

Peer 3.3.5 ward-bridge.md is pinned at the stated baseline to blob
012ba182ac3aca7fd27f89137657ab0c60225f9a. Its entire §§5–6 (lines 367–508)
were fetched again through GitHub at that exact commit and fully read for
overlap, hypotheses and attribution. The rest was only heading-screened.
The initial local materialization had blob b709685d12d5e7b76cb205a994edb0e7bfd1acaa:
its only discrepancy is two terminal LF bytes instead of one. Recomputing
the Git blob with exactly one terminal LF gives the pinned 012ba... hash,
and the fetched relevant section matches the local section apart from
terminal LF. No peer file was modified. No continuous stress, smooth
kernel, tail estimate or scaling limit from that peer was adopted as an
established input here.

For the final same-batch interface sentence above, DO's complete §7
(DO23–DO26) and §7 of its [nonauthor review](review-diagonal-os-response.md)
were read. This is an adoption of that independently approved separation
scope, not a claim to have independently re-proved or fully re-read DO.

No checker was run: the new arguments are exact conditional integration,
uniform seminorm inequalities, a fully given Baire induction, and a
controlled Taylor remainder. Finite enumeration would not verify these
infinite-family or integration assertions. A nonauthor should in particular
check the WF8 contact signs, WF14 tested-density regularity, the Baire
induction in WF15, the fixed-source cutoff cancellation in WF18a, and the
order of limits in WF19–WF20.
