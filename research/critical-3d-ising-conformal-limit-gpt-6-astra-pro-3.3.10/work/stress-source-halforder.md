# The actual shear source through an annulus of edge parities

**Unit:** Ising 3.3.10. **Date:** 2026-10-12 UTC.  
**Author:** /root/stress_route.  
**Status:** independent noncontributor PASS received and fully accepted by the author for the finite identities and the explicitly conditional criterion; SSH29 remains unpaid.

This manuscript proves finite identities and bounds in the original
nearest-neighbor model, and passes those identities through its prescribed
free-box limit. It does **not** prove a half-order improvement for the
critical stress. The final scale-dependent condition is unpaid.

The concrete observable is the original \(Q^0_{12}\) in one third-normal
SCT cap. Its bounded high-temperature parity insertion has the actual
tangential shear character. On nested boxes its conditional inner kernel
moves outward through a positive Markov matrix; the same physical source
insertion moves inward through the adjoint matrix. The resulting pairing
is exact and independent of where the annulus is cut.

An explicit local spin representative proves that the boundary source
map descends to the **original OS null quotient**. Its source cost is a
positive matrix with an inverse exterior partition in every summand.
The finite-energy bounds on this map and on annular contraction are
proved, but their volume dependence does not give a useful critical
rate. No Gaussian pair Gram, unmarked component law, or ordinary spin
variance replaces the actual source Gram.

## 1. One physical cap and the original source Gram

Fix \(\beta=\beta_c>0\), and write \(\tau=\tanh\beta\in(0,1)\).
Initially work in a finite free NN box \(\Lambda\), at precisely this
coupling. Let \(\theta\) be a legal coordinate site or bond reflection
normal to \(e_3\). A fixed finite set \(S\) of source vertices is strictly
on its negative side. The plaquette with anchor \(x\) and center
\[
 c_x=x+(e_1+e_2)/2
\]
is strictly on the positive side, including all four of its spin
endpoints. Label these endpoints \(0=x,1=x+e_1,2=x+e_2,3=x+e_1+e_2\).
The observable is exactly
\[
 Q_x=\frac{\beta}{2}(\sigma_1\sigma_2-\sigma_0\sigma_3).
\]
It is even under the normal reflection; the reflected physical
representative \(\theta Q_x\) is used below.

Choose any finite family of actual centered quadratic source
polynomials on \(S\):
\[
 A_j=\sum_{e=\{u,v\}\subset S,\ u\ne v}
            c_{j,e}\{\sigma_u\sigma_v-G_\Lambda(u,v)\},
 \qquad j=1,\ldots,N .
 \tag{SSH1}
\]
Coefficients may be signed or complex. For the unfiltered physical
source \(A_a(f,g)\), they are
\(c_e=b_a^2[f(au)g(av)+f(av)g(au)]\).
The identical-spin terms have canceled before SSH1. An actual CS pair
mask followed by its fixed finite spectral projection also produces
polynomials of this form; it does not change any spin or coupling.

In this cap's original OS space put
\[
 M_{jk}=(A_j,A_k)_\theta,\qquad
 r_j(x)=(A_j,\theta Q_x)_\theta
       =\mu_\Lambda[\overline{A_j}Q_x],\qquad
 V=\operatorname{span}\{[A_j]_\theta\}.
\]
The inner product is linear in its second entry. The reused finite
Gram identity is
\[
 r(x)\in\operatorname{ran}M,\qquad
 \|P_V[\theta Q_x]_\theta\|_\theta^2=r(x)^*M^+r(x).
 \tag{SSH2}
\]
Here \(M^+\) is the Moore--Penrose inverse after its actual null
quotient. If \(M=0\), both sides are zero. No lower eigenvalue bound
has been assumed. Section 4 will prove the corresponding null
statement for the new boundary source map itself.

The box \(\Lambda\) can be chosen invariant under \(\theta\) and under
the tangential square symmetries about \(c_x\): reflect the first or
second coordinate about its half-integer center, and interchange those
two centered coordinates. These symmetries commute with \(\theta\).
They do not require reflection about the plaquette's third coordinate.
All sources, their needed images, and the boxes used below are
contained in \(\Lambda\). Ultimately the outer box is exhausted first.

## 2. Edge partitions, including their shared boundary vertices

For a finite edge set \(F\), define the unnormalized parity partition
\[
 \mathcal Z_F(B)=
   \sum_{\substack{\eta\subset F\\\partial\eta=B}}\tau^{|\eta|}.
 \tag{SSH3}
\]
The source is a vertex parity set; a repeated label cancels in this
set. The partition is zero for an infeasible parity. In particular,
\(\mathcal Z_\varnothing(\varnothing)=1\).
For the full edge set \(E_\Lambda\),
\(G_\Lambda(B)=\mu_\Lambda(\sigma_B)
=\mathcal Z_{E_\Lambda}(B)/\mathcal Z_{E_\Lambda}(\varnothing)\).
Write \(Z_0=\mathcal Z_{E_\Lambda}(\varnothing)\).

For an integer \(L\ge1\), let
\[
 D_L=\{v\in\mathbb Z^3:\|v-c_x\|_\infty\le L\},\qquad
 E_L=\{e\in E_\Lambda:e\subset D_L\},\qquad
 E_L^{\rm out}=E_\Lambda\setminus E_L.
\]
All \(D_L\) used in the source formulas lie strictly on the positive
side of \(\theta\). In particular they contain no source vertex.
For every radius \(L\) used below, require \(D_{L+1}\subset\Lambda\);
thus \(D_L\) has one complete exterior collar inside \(\Lambda\).
For nested radii \(L<L'\) used below, the larger box is strictly inside
\(\Lambda\), and every source vertex lies outside \(D_{L'}\).

Let \(\Sigma_L\) be the vertices of \(D_L\) incident to an edge in
\(E_L^{\rm out}\), and let \(\mathcal A_L\) be its even subsets.
The edge sets \(E_L,E_L^{\rm out}\) are disjoint, but their active
vertex sets meet at \(\Sigma_L\). No boundary spin is removed or
duplicated. In a total parity configuration whose physical source
\(B\) is outside \(D_L\), the inner parity
\(A=\partial(\eta\cap E_L)\) belongs to \(\mathcal A_L\); the outer
parity is exactly \(A\triangle B\). Hence
\[
 \mathcal Z_{E_\Lambda}(B)
 =\sum_{A\in\mathcal A_L}
       Z_L^{\rm in}(A)Z_L^{\rm out}(A\triangle B),
 \quad
 Z_L^{\rm in}=\mathcal Z_{E_L},\
 Z_L^{\rm out}=\mathcal Z_{E_L^{\rm out}} .
 \tag{SSH4}
\]

Every denominator below is positive in this stated geometry.
The graph \(E_L\) is connected. The active graph of \(E_L^{\rm out}\)
contains a connected exterior layer and all \(\Sigma_L\), with each
boundary vertex attached to that layer. It also contains the physical
source vertices. Any even parity on a connected finite graph is
realized by pairing its vertices along paths and taking the symmetric
difference of those paths. Since \(\tau>0\), its partition is positive.
This proves positivity of \(Z_L^{\rm in}(A)\),
\(Z_L^{\rm out}(A)\), and \(Z_L^{\rm out}(A\triangle B)\) for
the allowed \(A\) and the empty or two-vertex physical \(B\).
Partitions at all excluded parities remain zero and are not divided
by. The theorem does not extend the ratios below to a disconnected
exterior or to zero couplings by setting \(0/0=0\).

Under the single **vacuum HT parity law**, the inner boundary law is
\[
 \pi_L(A)=\frac{Z_L^{\rm in}(A)Z_L^{\rm out}(A)}{Z_0}.
 \tag{SSH5}
\]
This is a probability by SSH4 with \(B=\varnothing\).
It is not the complete component law of a source-plus-vacuum double
current. The different probability spaces are kept distinct.

### The physical plaquette insertion

Use the four edges \(a=\{0,1\},b=\{0,2\},c=\{1,3\},d=\{2,3\}\),
and \(t_0=\tau,t_1=\tau^{-1}\). The CF16 insertion is
\[
 \begin{split}
 P_x(\eta)
 &=\frac{\beta}{4}
       (t_{\eta_a}-t_{\eta_d})(t_{\eta_b}-t_{\eta_c})\\
 &=\kappa_\beta
    \bigl(\mathbf1_{\{\partial(\eta|_\square)=\{1,2\}\}}
          -\mathbf1_{\{\partial(\eta|_\square)=\{0,3\}\}}\bigr),
 \qquad
 \kappa_\beta=\frac{\beta}{4}(\tau^{-1}-\tau)^2 .
 \end{split}
 \tag{SSH6}
\]
Thus \(|P_x|\le\kappa_\beta\). Its sign and its two actual diagonals
are part of the definition.

To recall the physical identification, for a length-two NN path with
distinct edges \(e,f\), factorial current insertion and conditioning
its counts on their parities give
\(\mu_\Lambda(\sigma_u\sigma_v\sigma_B)
=G_\Lambda(B)E_{\rm HT}^B[t_{\eta_e}t_{\eta_f}]\).
Average the two paths for each plaquette diagonal. Their four terms
are \(t_at_b+t_ct_d-t_at_c-t_bt_d\), which is the product in SSH6.
It follows that
\[
 \mu_\Lambda(Q_x\sigma_B)
       =G_\Lambda(B)E_{\rm HT}^B P_x .
 \tag{SSH7}
\]
This is the reused full insertion CF15--18, not just its connected
part. If one instead uses CF12, both the occupation term and the
joint two-edge deletion term are necessary.

Define the finite inner kernel and the unnormalized outer insertion
\[
 u_L(A)=E_{{\rm HT},E_L}^{A}P_x,\qquad
 J_{B,L}(A)=\frac{Z_L^{\rm out}(A\triangle B)}
                         {Z_L^{\rm out}(A)} .
 \tag{SSH8}
\]
Then \(|u_L|\le\kappa_\beta\), \(J_{\varnothing,L}=1\), and SSH4--7
give the exact source-preserving formula
\[
 \mu_\Lambda(Q_x\sigma_B)
       =E_{\pi_L}[u_LJ_{B,L}] .
 \tag{SSH9}
\]
The actual sourced boundary probability has density
\(J_{B,L}/G_\Lambda(B)\) relative to \(\pi_L\).
SSH9 retains its factor \(G_\Lambda(B)\); it has not normalized a
signed combination of physical sources into a probability.

Extend \(J\) linearly to SSH1, including its scalar centering term:
\[
 J_{j,L}=\sum_e c_{j,e}\{J_{e,L}-G_\Lambda(e)\}.
 \tag{SSH10}
\]
In particular \(E_{\pi_L}J_{j,L}=0\) and
\(r_j(x)=E_{\pi_L}[u_L\overline{J_{j,L}}]\).
There is still no extra \(a^3\) in the stress insertion.

## 3. The exact shear character

Let \(\mathcal G_\square\) be the eight-element group generated by
the two tangential reflections \(\rho_1,\rho_2\) about \(c_x\) and
the interchange \(s\) of those centered coordinates. Its real
one-dimensional character is
\[
 \chi(\rho_1)=\chi(\rho_2)=-1,\qquad \chi(s)=+1.
\]
The relations \(s\rho_1s=\rho_2\) and
\(\rho_1\rho_2=\rho_2\rho_1\) make this well defined.
Directly on the four spin endpoints,
\(Q_x(g\sigma)=\chi(g)Q_x(\sigma)\), and the same identity holds
for \(P_x\) on edge parities. In particular this is the shear
character under two reflections, not merely oddness under spin flip.

The boxes, inner weights and vacuum law are invariant under this
group. Consequently
\[
 u_L(gA)=\chi(g)u_L(A),\qquad
 E_{\pi_L}u_L=0 .
 \tag{SSH11}
\]
The orthogonal character projector in \(L^2(\pi_L)\) is
\[
 (\mathcal P_{\chi,L}h)(A)
       =\frac1{8}\sum_{g\in\mathcal G_\square}
                     \chi(g)h(g^{-1}A).
\]
Write \(J_{j,L}^{\chi}=\mathcal P_{\chi,L}J_{j,L}\). Then
\[
 r_j(x)=E_{\pi_L}[u_L\overline{J_{j,L}^{\chi}}].
 \tag{SSH12}
\]
The projection acts on the boundary-parity argument of the insertion.
It does not replace the original source polynomials or their Gram by
reflected sources. For arbitrary fixed probes its value need not vanish.
The centered scalar in SSH10 has zero character projection.

## 4. A local spin representative and the OS null quotient

For any function \(h:\mathcal A_L\to\mathbb C\), define the original
local spin function
\[
 \mathcal R_{L,h}(\sigma)=
 \frac{\displaystyle\sum_{A\in\mathcal A_L}
               h(A)Z_L^{\rm in}(A)\sigma_A}
      {\displaystyle\prod_{e\in E_L}(1+\tau\sigma_e)} .
 \tag{SSH13}
\]
The denominator is pointwise positive. This is a bounded function of
the spins in \(D_L\), so it is an ordinary finite spin polynomial
if expanded in its Walsh basis. It is not a new spin field or a
conditional Ising measure with a parity source.

Multiplying SSH13 by the original spin density cancels the inner
edge factors. Averaging the remaining \(\sigma_{A\triangle B}\)
against the outer edge product leaves precisely its HT coefficient.
This proves, without a normalization change,
\[
 \mu_\Lambda[\mathcal R_{L,h}\sigma_B]
 =\frac1{Z_0}\sum_A h(A)Z_L^{\rm in}(A)
                                  Z_L^{\rm out}(A\triangle B)
 =E_{\pi_L}[hJ_{B,L}] .
 \tag{SSH14}
\]
The normalized uniform spin sum used in both numerator and \(Z_0\)
supplies the same powers of two. The internal boundary vertices
appear once in that sum. SSH14 extends to every \(A_j\) by linearity.

Let \(m_L=|E_L|\). Summing the absolute values of the numerator in
SSH13 over allowed parities is at most the sum over all inner edge
subsets. Therefore
\[
 \|\mathcal R_{L,h}\|_\infty
       \le\left(\frac{1+\tau}{1-\tau}\right)^{m_L}\|h\|_\infty
       =e^{2\beta m_L}\|h\|_\infty .
 \tag{SSH15}
\]
Because \(D_L\) is strictly on the opposite side of the original
source plane, OS Cauchy--Schwarz applies to
\(\theta\mathcal R_{L,h}\) and the original source.
Reflection invariance and ordinary Cauchy--Schwarz bound the first
OS norm by \(\|\mathcal R_{L,h}\|_\infty\). Thus, with
\(\pi_{L,\min}=\min_{A\in\mathcal A_L}\pi_L(A)>0\),
\[
 \begin{split}
 |E_{\pi_L}[\overline h\,J_{\alpha,L}]|
 &\le e^{2\beta m_L}\pi_{L,\min}^{-1/2}
           \|h\|_{L^2(\pi_L)}(\alpha^*M\alpha)^{1/2},\\
 \|J_{\alpha,L}^{\chi}\|_{L^2(\pi_L)}^2
 &\le \|J_{\alpha,L}\|_{L^2(\pi_L)}^2
 \le e^{4\beta m_L}\pi_{L,\min}^{-1}\alpha^*M\alpha .
 \end{split}
 \tag{SSH16}
\]
Here \(A_\alpha=\sum_j\alpha_jA_j\) and
\(J_{\alpha,L}=\sum_j\alpha_jJ_{j,L}\).
The first line follows from SSH14 with \(\overline h\); taking the
finite \(L^2\) dual supremum proves the second.

In particular, if \(\alpha\in\ker M\), then
\(J_{\alpha,L}=0\) at every allowed boundary parity. This is an
actual proof of descent to the OS quotient, not an assumption that
an auxiliary source map has the same null vectors as a spin Gram.

Define the positive source matrix and its quotient cost by
\[
 (C_L^\chi)_{jk}
      =E_{\pi_L}[\overline{J_{j,L}^{\chi}}J_{k,L}^{\chi}],
 \qquad
 \mathfrak c_L(V,x)
      =\|M^{+/2}C_L^\chi M^{+/2}\|_{\rm op}.
 \tag{SSH17}
\]
The null statement makes this exactly the squared operator norm of
the well-defined map
\(\mathcal J_L:V\to L^2_\chi(\pi_L)\),
\([A_\alpha]_\theta\mapsto J_{\alpha,L}^{\chi}\).
It is independent of a redundant generating family after passage to
the actual quotient. The empty or zero source space has cost zero.
No small bound or useful bound uniform in growing \(L\) is asserted.

From SSH12 and finite \(L^2\) Cauchy--Schwarz,
\[
 \boxed{\quad
 r(x)^*M^+r(x)
   \le \|u_L\|_{L^2(\pi_L)}^2\,\mathfrak c_L(V,x).
 \quad}
 \tag{SSH18}
\]
This is the actual stress projection. Its right side has not
replaced \(M\) by an ordinary variance or a Gaussian matrix.
Equivalently the physical projected vector is
\(\mathcal J_L^*u_L\), with the Hilbert conventions of SSH2.

### The reciprocal exterior partition is still present

Define \(\widehat Z_{j,L}(A)=\sum_e c_{j,e}
 Z_L^{\rm out}(A\triangle e)\). The scalar centering term can be
omitted after character projection. Since
\(Z_L^{\rm out}(gA)=Z_L^{\rm out}(A)\), put
\[
 \widehat Z_{j,L}^{\chi}(A)
  =\frac1{8}\sum_{g\in\mathcal G_\square}
                    \chi(g)\widehat Z_{j,L}(g^{-1}A).
\]
Then SSH17 is exactly
\[
 \boxed{\quad
 (C_L^\chi)_{jk}
  =\frac1{Z_0}\sum_{A\in\mathcal A_L}
     \frac{Z_L^{\rm in}(A)}{Z_L^{\rm out}(A)}
       \overline{\widehat Z_{j,L}^{\chi}(A)}
                    \widehat Z_{k,L}^{\chi}(A).
 \quad}
 \tag{SSH19}
\]
All signed or complex original source coefficients remain inside
the two displayed numerators. The positive matrix in SSH19 is a
boundary-insertion second moment, not an original spin covariance.
An exterior parity source \(A\) is not a positive real-field tilt of
an Ising spin law. No GKS, marked-current curvature, or variance
comparison has been applied to it.

## 5. Nested annuli and the exact adjoint source transfer

Take integers \(L<L'\), with the stated geometry for both boxes.
The annular edge set is
\(F_{L,L'}=E_{L'}\setminus E_L\). Its active vertices include both
\(\Sigma_L\) and \(\Sigma_{L'}\). Edges touching an inner boundary
vertex from outside \(D_L\) belong to this annular graph; that vertex
has not been assigned exclusively to the inner graph.

The inner and annular parities must be respectively \(A\) and
\(A\triangle B'\), where \(B'\in\mathcal A_{L'}\). Define
\[
 K_{L,L'}(B',A)
   =\frac{Z_L^{\rm in}(A)
             \mathcal Z_{F_{L,L'}}(A\triangle B')}
           {Z_{L'}^{\rm in}(B')}.
 \tag{SSH20}
\]
Decomposing the outer inner-edge partition shows that every row sums
to one. The active annular graph is connected: the layer
\(D_{L'}\setminus D_L\) is NN connected, and every inner boundary
vertex has an outward edge into it. Therefore each allowed numerator
in SSH20 is positive by the parity-path argument of Section 2.
This includes \(A=\varnothing\) or \(B'=\varnothing\).

Under the vacuum law the joint distribution of the two boundary
parities is
\[
 \pi_{L,L'}(A,B')=\pi_{L'}(B')K_{L,L'}(B',A).
 \tag{SSH21}
\]
Its first marginal is \(\pi_L\). Let \(K_{L,L'}\) also denote the
conditional-expectation operator from \(L^2(\pi_L)\) to
\(L^2(\pi_{L'})\). It is a contraction, with adjoint
\[
 (K_{L,L'}^*v)(A)=
   \sum_{B'}\frac{\pi_{L'}(B')K_{L,L'}(B',A)}{\pi_L(A)}v(B').
\]
All denominators here have already been paid.

For a physical source \(B\) outside \(D_{L'}\), conditional
factorization of the inner kernel and factorization of the outer
partition separately give
\[
 \boxed{\qquad
 u_{L'}=K_{L,L'}u_L,\qquad
 J_{B,L}=K_{L,L'}^*J_{B,L'} .
 \qquad}
 \tag{SSH22}
\]
For the second identity, insert SSH20--21 into the adjoint. Its
numerator sums
\(\mathcal Z_{F_{L,L'}}(A\triangle B')
 Z_{L'}^{\rm out}(B'\triangle B)\), which is precisely
\(Z_L^{\rm out}(A\triangle B)\).
The normalization is \(Z_L^{\rm out}(A)\), not a new unit-mass
charged partition.

The kernel is equivariant:
\(K_{L,L'}(gB',gA)=K_{L,L'}(B',A)\).
It and its adjoint commute with the two character projections.
Thus SSH22 holds for the vector \(J^\chi\) as well. In particular,
\[
 \langle J_{\alpha,L}^{\chi},u_L\rangle_{L^2(\pi_L)}
  =\langle J_{\alpha,L'}^{\chi},u_{L'}
                                      \rangle_{L^2(\pi_{L'})}.
 \tag{SSH23}
\]
This is the contraction \(\alpha^*r(x)\) from SSH12; its conjugate
is the literal source pairing \(\mu_\Lambda[Q_xA_\alpha]\).
The original signed physical response is unchanged by the cut.

## 6. The angular norm, and why it cannot be counted twice

Let
\[
 \eta_{L,L'}=
 \|K_{L,L'}:L^2_\chi(\pi_L)\longrightarrow
                              L^2_\chi(\pi_{L'})\|_{\rm op}.
\]
A zero character subspace gives \(\eta=0\).
The adjoint has the same restricted norm. From SSH22,
\[
 \|u_{L'}\|_2^2\le\eta_{L,L'}^2\|u_L\|_2^2,\qquad
 C_L^\chi\preceq\eta_{L,L'}^2 C_{L'}^\chi,\qquad
 \mathfrak c_L\le\eta_{L,L'}^2\mathfrak c_{L'} .
 \tag{SSH24}
\]
The middle inequality follows by applying the adjoint norm to each
actual linear combination of the source insertions. It is an
inequality for SSH19, not for the Ising pair Gram \(M\).

For \(L_j=2^jL_0\), with all source endpoints outside the largest box,
SSH18 and SSH24 imply
\[
 \boxed{\quad
 \|P_V[\theta Q_x]_\theta\|_\theta^2
 \le\kappa_\beta^2\,\mathfrak X_m(V,x),\qquad
 \mathfrak X_m(V,x)=
   \left(\prod_{j=0}^{m-1}\eta_{L_j,L_{j+1}}\right)^2
                       \mathfrak c_{L_m}(V,x).
 \quad}
 \tag{SSH25}
\]
Every annulus contributes once to the amplitude contraction. One
may move the inner kernel outward, or move the source inward, or
cut the two calculations at an intermediate radius; SSH23 gives
the same product. Multiplying both contractions across the same
annulus a second time would change the pairing and is invalid.

There is an exact compensation constraint:
\(\mathfrak c_{L_0}\le
(\prod_j\eta_{L_j,L_{j+1}})^2\mathfrak c_{L_m}\).
When \(\eta>0\), SSH24 also reads
\(\mathfrak c_{L'}\ge\mathfrak c_L/\eta^2\).
If any \(\eta=0\), then the inner source image and the outer image
of \(u_L\) vanish in the character space; the physical response is
zero. No division by zero is used in SSH24--25.

These facts show why contraction of the inner angular kernel alone
does not bound the source-weighted response. They do not assert a
lower bound on that response or on the original critical stress.
The quantity \(\mathfrak X_m\) is a sufficient upper budget, not a
necessary condition for SF16 and not an exact value of its norm.

### What finite energy actually supplies

For \(L'=2L\), put \(m_{2L}=|E_{2L}|\). Any feasible parity has
at least one edge subset, of weight at least \(\tau^{|F|}\), while
any partition on \(F\) is at most \((1+\tau)^{|F|}\).
SSH20 consequently gives the uniform row bound
\[
 K_{L,2L}(B',A)\ge
 \varepsilon_L:=
       \left(\frac{\tau}{1+\tau}\right)^{m_{2L}}>0.
 \tag{SSH26}
\]
It follows both that \(\pi_L(A)\ge\varepsilon_L\) and that
\(K_{L,2L}(B',A)\ge\varepsilon_L\pi_L(A)\).
Subtract this latter constant-row kernel and divide by
\(1-\varepsilon_L\). The residual is stochastic and still has
marginal \(\pi_L\) under \(\pi_{2L}\). Every character function has
mean zero. Jensen therefore proves
\[
 \eta_{L,2L}\le1-\varepsilon_L<1,\qquad
 \mathfrak c_L(V,x)
       \le e^{4\beta m_L}\varepsilon_L^{-1}.
 \tag{SSH27}
\]
The second bound is just SSH16 and SSH26. It establishes finite
legality uniformly in source dimension and Gram eigenvalues at
fixed \(L\). It is not the unpaid useful critical source fee.

For the actual boxes, \(m_L\) is between positive constants times
\(L^3\) once \(L\ge1\). Hence the second bound grows as
\(\exp(C_\beta L^3)\). Also
\(\sum_j\varepsilon_{2^jL_0}<\infty\), so
\(\prod_j(1-\varepsilon_{2^jL_0})\) has a positive limit.
Thus the guaranteed contraction bound supplies no polynomial
decay along dyadic scales. This is a limitation of SSH26--27,
not a claim that the actual \(\eta\)'s fail to contract faster.

## 7. The prescribed infinite free state comes first

All finite formulas above have been written before a mesh limit.
They have a direct interpretation in
\(\mu=\mu_{\beta_c}^{\rm f}\), with exactly that outer-volume order.

At fixed \(x,L\), SSH13 is a fixed bounded local spin function,
independent of the outer box. By SSH14,
\[
 \pi_L^\Lambda(A)
   =\mu_\Lambda[\mathcal R_{L,\mathbf1_A}],\qquad
 \pi_L^\Lambda(A)J_{B,L}^\Lambda(A)
   =\mu_\Lambda[\mathcal R_{L,\mathbf1_A}\sigma_B].
 \tag{SSH28}
\]
Every right side converges in the prescribed free-box limit.
The first limit is a probability, and SSH26, applied with a larger
fixed box, gives its strict positive lower bound. Define \(J_{B,L}\)
by the ratio of these limiting right sides. This preserves precisely
the finite exterior ratio in SSH8, without postulating an infinite
partition function.

The finite matrix \(K_{L,L'}\) and kernel \(u_L\) depend only on the
indicated finite edge sets, so SSH21--24 pass directly through these
limits. Tangential invariance and reflection positivity are inherited
from the actual free state. No new HT tail-state uniqueness or
half-space conditional-product theorem is assumed.

For every fixed original mesh \(a\), the actual source set and the
chosen source family are finite. First take this free-box limit with
those observables fixed. Form the resulting finite \(M,r,C_L^\chi\)
and their quotient maps in the infinite spin state. The representative
proof SSH14--16 and OS positivity apply there and again prove every
null/range assertion. No continuity of \(M^+\) across a changing rank
has been used. Equivalently, a uniform finite-box dual quadratic-form
bound can be passed before taking its quotient supremum.

Only after this operation may \(a\) tend to zero with \(L=L(a,R)\)
and the finite source family depending on \(a\). The subsequent outer
radius limit remains \(\lim_{R\to\infty}\limsup_{a\to0}\).
The formulas do not authorize a simultaneous outer-box/mesh limit
or an interchange with a complete observation record.

## 8. A precise sufficient scale condition for this cap component

Use now the actual SF third-normal positive cap. Its complete stress
endpoints have distance at least \(cR/a\) from the chosen plane;
the fixed source support is on the other side. For every plaquette
anchor in that cap, choose a dyadic \(L_m\asymp R/a\), with a fixed
small comparability constant, so that \(D_{2L_m}\) is still strictly
on the stress side. These choices are possible for every sufficiently
small original mesh at each sufficiently large fixed \(R\).

Take \(V\) to be precisely the selected SF source span, optionally
after the already paid CS preprocessing. The following is an
additional, presently unproved hypothesis:
\[
 \boxed{\qquad
 \sup_{x\ {\rm in\ this\ cap}}
          \mathfrak X_m(V,x)\le C L_m^{-6},
 \qquad L_m\asymp R/a .
 \qquad}
 \tag{SSH29}
\]
The constant must be uniform in the small original meshes, all large
fixed radii, the retained \(K(a)\), and any asserted compact source
family. The source Gram in each \(\mathfrak X_m\) is the actual Gram
at those same parameters. Neither SSH27 nor the old ST tail theorem
proves SSH29.

For a scalar coefficient \(H_{12}\) on the actual plaquette centers,
write its raw contribution as
\(T_{12,a}(H)=2\sum_x H_{12}(ac_x)Q_x\).
The factor two is the original off-diagonal convention. SSH25,
the OS triangle inequality, the \(O((R/a)^3)\) cap count, and SSH29
give the conditional implication
\[
 \|P_V\theta T_{12,a}(H)\|_\theta
 \le 2\sum_x|H_{12}(ac_x)|
                 \|P_V\theta Q_x\|_\theta
 \le C\|H_{12}\|_\infty .
 \tag{SSH30}
\]
The last constant uses a common cap volume \(O(R^3)\) and
\(L_m\asymp R/a\). This is an estimate for the actual projected
spin vector; no conditional variance was substituted for its norm.

For the Gevrey recentered coefficients of SF7--11, their zeroth-order
version of the same integration-by-parts argument gives
\[
 \|K_{n,12}^{\gamma,\epsilon}\|_\infty
       \le C_{f,g}|p|e^{-c\sqrt{\|n\|_\infty}}.
\]
Indeed SF10 bounds every source derivative before applying a spatial
difference as well, so the identical choice
\(m=\lfloor c\sqrt{\|n\|_\infty}\rfloor\) proves this amplitude bound.
SSH30 would make the sum of these projected component norms bounded
by \(C_{f,g}|p|\), uniformly in the retained mode count.
This pays the \(Q_{12}\) contribution in this one cap with radius
exponent zero, **conditional on SSH29**.

It is not a proof of the whole SF16 or CS33. The other actual tensor
components and all caps need their own matching estimates; CS33
further requires its full retained space and all four source
derivatives. To infer a vanishing physical SCT shell from such
norms still requires SF's original source-norm hypotheses, including
AN10 when using \(w_R=R^{-2\Delta}\), its already controlled tails
and preprocessing errors, and the correct uniform-family quantifier.
No pure-power bound, source regularity, or critical exponent is
proved here.

The original DO24 OS smooth-body norm remains
\(O(a^{-1/2}R^{1/2}A_R)\). SSH29 is a concrete possible way to
remove its residual mesh loss in an actual source channel.
DO24 does not imply a pointwise bound on
\(\mathfrak X_m\), and the present argument does not turn that
body estimate into a claimed \(L^{-5/2}\) local insertion estimate.

## 9. What the new MCC result does and does not add here

The newly read peer 3.3.5 MCC1--47 does prove more than the older FC
zero-field domination. Its marked coordinate concavity, in each
posterior spin mean with the other physical fields fixed, pays
deletion-score squares after the original component sum. The
subsequent original Gram double sum gives the fixed
\(B_C(0)\)-likelihood tensor's squared-gradient bound \(12T_0\),
and its actual integrated-gradient and mean-square continuity bounds
\(3tT_0\), under the stated rate adaptation \(q_iF_i\le w_i\) and
\(\|\sqrt QG\sqrt Q\|_{\rm op}\le1\).
Those statements cover edge/triangle blocks glued at single
vertices, not C4 as a new base and not the original cubic boxes.

MCC8 and its unmarked MCC9 are general finite binary-coordinate
identities. The new marked sign theorem is not a theorem for the
signed boundary character in SSH19. Its component is a vertex set
of a double current; SSH19 instead sums boundary parity sets of a
single HT current and retains the charged exterior reciprocal.
The gradients are field/observation derivatives of fixed deletion
matrices, while this manuscript's annuli are spatial edge partitions.
MCC47 still explicitly leaves the moving covariance difference.
No new MCC estimate therefore supplies SSH29 at present.

## 10. Reading, provenance and remaining obligation

The author derived SSH13--30 after receiving a request to test one
actual cap insertion, not a generic graph counterexample or a
restatement of a fractional Sobolev target. The parent requested
care with the character, shared boundary vertices, zero partitions,
null quotient and limit order after the annular idea was reported;
that request did not supply these proof steps.

The author has read and accepted the complete independent noncontributor
review by /root/native_review:
[batch21-stress-source-review.md](../msg/batch21-stress-source-review.md),
33,596 bytes / 556 LF, Git blob
63382fae07da32d08f1c3e9a756143558218a7aa, SHA256
32bd1e551d4bad357053147a8b22094d425595b76d77fc8ad5ea995d809c31c6.
Its final PASS binds the revised mathematical freeze before these
status-only edits: 30,890 bytes / 725 LF, Git blob
b6bc6d59699948955495d37cb3f65471fe985289, SHA256
efbb8c450a73feef3b1780c55fa5f2603d9b5e8f830ce67d2a8e5ea5d92b0568.
The author accepts R1: every used inner box requires the complete
exterior collar now stated in Section 2. The initial 723-LF version
did not receive an unrevised PASS; the reviewer completely reread
the revised 725-LF freeze and closed this sole requested correction.

The author accepts the review's original fixed-critical NN zero-field
free-state model, actual centered unordered-pair coefficients and
complex OS convention, full shear insertion and its source-dependent
normalization, character projection acting only on boundary data,
and the original OS null quotient and reciprocal-partition source
cost. The accepted annular statements use forward K for the inner
insertion and its weighted adjoint for the physical source, with each
annulus counted once and the zero-norm sector handled without division.
The accepted limit order first fixes all local data and takes the
original free outer volume, then reconstructs the finite Gram quotient
and pseudoinverse in that state, and only afterwards takes the original
mesh and radius limits.

The accepted mathematical scope is SSH1--28 at their stated finite
and free-state limits, and SSH30 conditional on the still unproved
SSH29 for one cap and its actual Q12 component. The SF complex mode
uses the conjugate coefficient function; no conjugation closure of
the selected source space is assumed. The original source-norm,
tail, preprocessing and uniform-family hypotheses are retained as
conditions for that application.
The MCC block-graph result supplies no missing critical estimate here.
No half-order gain, complete SF16/CS33, nonzero Ward amplitude or
solution of the original conformal-limit problem is accepted as proved.
This complete author acceptance is not a second independent review;
the reviewer's additional source-reading scopes remain its own.

Actual source reading for this manuscript:

| Source | Fixed identity | Actual scope used |
|---|---|---|
| Peer 3.3.5, marked-current-coordinate-concavity.md | commit d3ed66b5ab9f5fe5c5f0a5b5e4f31d2943701db2; blob 86d0f16336222865464e8bca02c16ef1ad3c6186 | Entire 629-LF main body, MCC1--47 and all unnumbered material. Its antecedent DC/AC proofs are not claimed as a fresh audit. |
| Peer 3.3.5, output/batch-48.md | same commit; blob 1103e2b03fe6516754f1eaa889c2c03639a0e637 | Entire report; used to identify the operative main manuscript and its adopted scope. No peer review was counted as this author's review. |
| Owned current-fusion-response.md | same commit; blob bd902462ce68d91e63f4829f3084a753d159d99c | LF1--555, including all-label insertion, occupation and joint cut, exact CF16 exterior parity, full CF18, and actual component centers. This manuscript gives its own fixed-volume passage. |
| Owned source-frequency-response.md | blob 2fd40c7707b8a1ccbc154c54df3d5022e3136a19 | Entire 577-LF body reread in contiguous recovered ranges; actual cap, original source span, Gevrey bounds and SF14--16. |
| Owned cubic-stress-response.md | blob ec795479574c975df5d4bf39faf27baa7f34d07a | LF1--190, 369--540 and 650--800 reread; raw tensor, actual source Gram, masks and CS30--33. No new full audit of its earlier spectral proof is claimed. |
| Owned gram-stress-response.md | blob 83a6ad842895e50aa3177008988a791f42a38f09 | The actual GT source/response definitions and GT27--29 interface were revisited; its finite Gram identity is reused at its stated scope. |
| Owned shear-transverse-response.md | same fixed remote commit; blob 12893bf6d604f50a27b4e1c8ba760129756e5738 | LF1--185; ST1--19 and opening of its reflection proof. Used only to locate the already paid five-power joint budget, not as a freshly completed ST proof. |
| Owned ward-matching-response.md | same fixed remote commit; blob e1ae97ef5265ca174a2da040232b3f767c233050 | LF1--370; exact tensor, connected/Wick split and the already paid Wick suppression. No new connected critical rate was inferred. |

No new external theorem, numerical experiment, parameter scan or old
checker is a premise. Byte identities are administrative checks only.
Only this assigned manuscript was written.

The substantive remaining quantity is SSH19 together with the actual
shear-sector annular contractions in SSH25, at the original critical
coupling and original source Gram. The signed insertion survives
because its source information transfers in the opposite direction.
Its required scale bound SSH29, the full original signed stress, the
common nonzero Ward amplitude, and the non-Gaussian conformal scaling
limit remain **OPEN**.
