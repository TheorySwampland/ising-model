# Working check: a genuine fixed-B local matrix on a symmetric theta graph

Unit Ising 3.3.5. Writer /root/resume_slp_reception, 2026-10-13 UTC.
Unfrozen exploratory hand calculation, zero independent votes.

The original full-positive-source case constructed below has a strictly
positive definite fixed-mark local matrix. It therefore does not give
the sought local counterexample. This is a narrow diagnostic result,
not a uniform HS estimate or a proposed new natural batch.

Trees already have the complete fixed-B comparison in old GL18–19.
Root also identified old FC52's global coverage of edge/triangle/C4
blocks; no new priority is claimed for those cases. The present n=3
theta calculation is kept separate from b59's general n-cycle work.

## 1. Graph, correlations and actual original vacuum-root channel

Let the graph be K_{2,n}, n>=2: hubs A,B, middle vertices 1,...,n.
All 2n edges have the same fixed finite coupling J>0. Define

\[
 \theta=\tanh J,\quad x=\theta^2,\quad
 r=\frac{\theta}{1+x},\quad
 b=\tanh(n\operatorname{arctanh}x),\quad
 c=r(1+b),\quad g=2r^2(1+b).
 \tag{TH1}
\]

All symbols in this note are unweighted spin quantities until section4.
Condition on sigma_A=1. Given sigma_B, middle spins are independent
with conditional mean r(1+sigma_B). Summing them gives
E[sigma_B|sigma_A=1]=b. Thus, exactly,

\[
 G_{AB}=b,\quad G_{Ai}=G_{Bi}=c,\quad
 G_{ij}=g\ (i\ne j),\quad G_{ii}=1.
 \tag{TH2}
\]

Write u=G_{A,*}=(1,b,c,...,c). Spin flip and the binary value of sigma_A
give the conditional covariance identity

\[
 G-uu^T=\operatorname{Cov}(\sigma\mid\sigma_A=1),
 \tag{TH3}
\]

with its A row and column zero.

Temporarily use the actual endpoint channel Q_{AA}: two sourceless
integer currents, their complete union component C marked at A.
This is an intermediate original current channel, not the final
full-source law. The old exact current/covariance identity gives

\[
 E_{Q_{AA}}B_C^0=uu^T,\qquad
 B_C^0=G-\widetilde G^{V\setminus C}.
 \tag{TH4}
\]

One can check TH4 directly by differentiating
E_Q R_C(h)^2=Var_h(sigma_A)=1-m_A(h)^2 twice at zero:
Hess left=-2E_Q B_C^0 and Hess right=-2uu^T.

Fix two different middle vertices i,j. Define the genuine event

\[
 \mathcal E=\{B\notin C,\ i\notin C,\ j\notin C\},\qquad
 \eta=Q_{AA}(\mathcal E)>0.
\]

If C contains B, every remaining middle vertex is isolated in its
complement, so its off-diagonal complement correlation is zero.
If C excludes B, its complement is the star centered at B; the
correlation of i,j is x exactly when both remain. Consequently the
actual fixed mark, with no substitute increasing mark, is

\[
 (B_C^0)_{ij}=g-x\,1_{\mathcal E}.
 \tag{TH5}
\]

## 2. Exact conditional component calculation

A component containing A but not B has the form {A} union S, where
S is a subset of the middle vertices. Its internal graph is a star.
Each selected edge must carry positive even total occupation in the
two sourceless currents; its summed weight is sinh(J)^2.
Each unselected middle vertex belongs to the complementary B-star,
whose squared zero-field partition contributes cosh(J)^2.

After dividing by the unchanged full Z(0)^2, the actual component
weight is therefore proportional to

\[
 (\sinh^2J)^{|S|}(\cosh^2J)^{n-|S|}.
 \tag{TH6}
\]

There is no forced-path replacement, source truncation or Bernoulli
approximation. Formula TH6 results by summing the original even
integer occupations on these tree pieces; absent boundary edges
have occupation zero in both currents.

Conditional on E, i,j are not selected, and each other middle vertex
is independently selected with probability x/(1+x). Define keep
probabilities t_i=t_j=1 and t_l=1/(1+x) for l different from i,j.
Let Cbar=E[tilde G^{V\setminus C}|E]. Its A row is zero. On B and
the middle coordinates it has

\[
 \overline C_{BB}=1,\quad
 \overline C_{Bl}=\theta t_l,\quad
 \overline C_{ll}=t_l,\quad
 \overline C_{lm}=x t_lt_m\ (l\ne m).
 \tag{TH7}
\]

All these entries follow from the original zero-field star correlation,
with independently retained middle vertices only in this exact
conditional component calculation.

Combining TH4–7 gives the marked matrix

\[
 M:=E_{Q_{AA}}[(B_C^0)_{ij}B_C^0]
   =(g-x\eta)uu^T+x\eta D,\qquad
 D=\overline C-(G-uu^T).
 \tag{TH8}
\]

## 3. Strict positivity by a scalar Schur complement

Set w=(1,r,...,r) on the non-A coordinates, and let p be zero at B
and at unmarked middle vertices, and p_i=p_j=theta-r=theta x/(1+x).
The conditional covariance in TH3 has common factor
(1-b^2)ww^T and middle diagonal remainder 1-g. Formula TH7 therefore
gives, on these coordinates,

\[
 D=b^2ww^T+wp^T+pw^T+pp^T+\operatorname{diag}(0,d_1,\ldots,d_n),
\]
\[
 d_i=d_j=\delta:=g-x
  =\frac{x(1+2b-2x-x^2)}{(1+x)^2},\qquad
 d_l=\frac{x(2b-x)}{(1+x)^2}\quad(l\ne i,j).
 \tag{TH9}
\]

Because b>=x and 0<x<1, every d_l is positive.
The B,B entry is b^2>0. Its Schur complement is

\[
 \operatorname{diag}(d_1,\ldots,d_n)
       -\frac{1-b^2}{b^2}pp^T .
\]

A positive diagonal matrix minus this rank-one matrix is strictly
positive definite exactly when

\[
 2x^2(1-b^2)<b^2(1+2b-2x-x^2),
\quad\text{or equivalently}\quad
 b^2[(1-x)^2+2b]>2x^2.
 \tag{TH10}
\]

Here n>=2 gives b>=2x/(1+x^2). The left side of the last inequality
is strictly increasing in b>0. At that lower endpoint the difference,
divided by 2x^2, equals

\[
 \frac{(1-x^2)(1+4x+2x^2+x^4)}{(1+x^2)^3}>0.
 \tag{TH11}
\]

This is a hand factorization, not a symbolic-program output.
Thus D is positive definite on the non-A coordinates and is zero
on its A row. Moreover g-x eta>=g-x=delta>0.
Equation TH8 now proves

\[
 \boxed{E_{Q_{AA}}[(B_C^0)_{ij}B_C^0]\succ0.}
 \tag{TH12}
\]

Indeed, a vector with a nonzero non-A part has a positive D contribution;
a vector supported only at A has a positive uu^T contribution.
This proves strict positivity for the entire matrix, not just a
two-coordinate principal submatrix.

For the genuinely theta case take n=3. The n=2 graph is C4 and is
already in the old FC scope; it is merely a check on the formula.

## 4. A full positive original source with actual adapted rates

TH12 alone is an endpoint-channel result. To obtain a genuine full
source, fix n and J and choose

\[
 w_A=1,\qquad w_v=\epsilon>0\quad(v\ne A).
\]

The original Q_A is exactly the zero-field endpoint mixture with weights
w_v G_{Av}/F_A. As epsilon decreases to zero, its finite-component
probabilities tend to Q_AA. Every B_C^0 is independent of the source.
Therefore its marked matrix tends entrywise to the strictly positive
definite matrix TH12. By finite-dimensional continuity there exists
epsilon_0(n,J)>0 such that every 0<epsilon<epsilon_0 gives

\[
 E_{Q_A(w)}[(B_C^0)_{ij}B_C^0]\succ0.
 \tag{TH13}
\]

This establishes existence of an actual full-positive-source class;
it does not assert the result for arbitrary positive w or a uniform
epsilon_0 over graphs or couplings.

Now select the original fixed rates q_v=w_v/(Gw)_v. They are all
positive and satisfy qF=w exactly. Weighted deletion matrices are
D_q^(1/2) B_C^0 D_q^(1/2). Their genuine marked local matrix is

\[
 E_{Q_A(w)}[(B_C^q)_{ij}B_C^q]
 =\sqrt{q_iq_j}\,D_q^{1/2}
     E_{Q_A(w)}[(B_C^0)_{ij}B_C^0]D_q^{1/2}\succ0.
 \tag{TH14}
\]

Congruence by this positive diagonal matrix is exact.
The complete source and every rate are retained after the finite model
has been selected. In particular the Hessian of its actual marked Xi
at zero is strictly negative definite.

This excludes this symmetric-theta, near-vacuum-source class as a
local-Hessian counterexample. It proves no global-field marked maximum,
no arbitrary-full-source comparison and no positive-time HS bound.
The continuity argument above concerns source choice in one finite graph;
it is not used to produce a uniform observation-time window.

## 5. Status and limitations

All steps TH1–14 were derived by hand from finite spin sums, original
integer-current component weights, the old unmarked identity and
elementary matrix algebra. No enumeration, simulation, CAS or other
mathematical program was run. Administrative code only saved the text.

The original problem and its positive-time averaged HS fee remain OPEN.
No new independent vote or formal natural-batch result is recorded.
No frozen file, other unit or remote repository was changed.


## 6. Second local test: a middle root and the two-hub mark

Keep the same equal-coupling graph but mark middle vertex0 as the root.
Use its original vacuum endpoint channel Q_00. Put
b=b_n, b_-=b_{n-1}, delta_b=b-b_->0, c=r(1+b), g=2rc.
Deleting only vertex0 leaves K_{2,n-1}. Any larger root component
contains at least one of A,B. The genuine two-hub mark is therefore

\[
 (B_C^0)_{AB}=b-b_-1_{\{C=\{0\}\}}.
 \tag{TH15}
\]

Write u=G_{0,*} and eta_0=Q_00(C={0})>0. The same exact unmarked
identity and binary conditioning as before give

\[
 E_{Q_{00}}[(B_C^0)_{AB}B_C^0]
 =(b-b_-\eta_0)uu^T+b_-\eta_0 D_0,\qquad
 D_0=\widetilde G^{V\setminus\{0\}}-(G-uu^T).
 \tag{TH16}
\]

The root row of D_0 is zero. Let m=n-1 be the number of other middle
vertices. Its nonroot block splits, by symmetry, into a hub
antisymmetric direction of eigenvalue delta_b, middle antisymmetric
directions of eigenvalue 2r^2 delta_b (absent when m=1), and the two
normalized constant directions. The matrix on those last directions is

\[
 \begin{pmatrix}
 A_0 & \sqrt{2m}\,r A_0\\
 \sqrt{2m}\,r A_0 &
       2r^2[2mc^2-(m-1)\delta_b]
 \end{pmatrix},
 \qquad A_0=2c^2-\delta_b.
 \tag{TH17}
\]

For example, its hub diagonal entries before taking symmetric
combinations are c^2 and its hub off-diagonal entry is c^2-delta_b;
the hub-middle entries are cg-r delta_b=r A_0.
Its determinant is exactly 2r^2 A_0 delta_b.

Write beta=b_- in [0,1). The addition formula gives
b=(beta+x)/(1+x beta), and therefore

\[
 A_0=
 \frac{x(1+\beta)}
      {(1+x\beta)^2}
       [\,1+3\beta-x\beta+x\beta^2\,]>0.
 \tag{TH18}
\]

Every nonroot eigenvalue is positive. Moreover
b-b_-eta_0>=b-b_-=delta_b>0. Thus TH16 is strictly positive definite.
As in section4, a sufficiently small positive source at every other
vertex, with the root source equal to one and all q=w/(Gw), gives an
actual full-positive-source class with the same strict local sign.

This second calculation excludes another natural local test on the
symmetric theta graph. It does not cover arbitrary source weights,
asymmetric branch couplings, every mark, or a global field comparison.
It remains an unfrozen diagnostic hand calculation only.

