# Fourth-defect control of the complete port response

**Ising 3.3.2. Formation coauthors: `/root` and
`/root/original_numerator_lower_tail_frontier`; writer: the latter.
Complete independent nonforming review and actual author acceptance are
preserved in the [DPB review reader](review-fourth-defect-and-boundary-potential-response.md). The original non-Gaussian
conformal scaling-limit problem remains OPEN.**

The full MP numerator can be compared with an actual two-point variance
on the induced component. Its error is bounded by the square root of the
unpunctured fourth defect times one two-point port cost. The same cost
controls MP's full loop normalizer after a legal cut reduction. Thus the
normalized error has no additional power of the source scale, susceptibility,
number of ports or source mass. On a small-defect branch this pays the
conditional nested-survival error in MN, leaving an explicit two-point
boundary-potential lower-tail problem under the unchanged original law.

The new cost is obtained by completing the port matrices with their actual
diagonals. Those completed matrices are spin-covariance Gram matrices.
The zero-diagonal matrices in MP are still not asserted to be positive
semidefinite. A genuine finite FK partition is used only to decompose a
positive port source in the deterministic induced S model. It does not
replace the original two-current probability or redraw its random hole.

## 1. Finite model and the precise fourth-order inputs

Let H be a finite loopless zero-field free Ising graph with finite
nonnegative pair couplings. Fix a nonempty set S and its full induced
complement D. Select distinct actual cut edges
\(e_i=p_i a_i\), with \(p_i\in S\), \(a_i\in D\),
\(1\le i\le m\), and choose \(0\le q_i\le\tanh J_{e_i}\).
Physical endpoints can repeat. All internal couplings remain original.
Let f be a nonnegative source, always literally restricted after deletion.
For an induced U, use
\[
 X_h=\sum_{x\in U}h_x\sigma_x,\quad
 V_U(h)=E_U X_h^2,\quad
 F_U(a;h)=E_U(\sigma_aX_h),\quad
 \mathcal K_U(h_1,h_2,h_3,h_4)
     =-\kappa_{4,U}(X_{h_1},X_{h_2},X_{h_3},X_{h_4}),
 \quad K_U(h)=\mathcal K_U(h,h,h,h).
 \tag{DPB1}
\]
Ordered labels, including repetitions, are retained. Empty-graph sources
and their moments are zero. The finite fourth comparison in accepted [F5][F5],
specifically F55--57, supplies entrywise nonnegativity and its scalar
induced-domain consequence
\[
 0\le K_D(f1_D)\le K_H(f).
 \tag{DPB2}
\]
The right side has the full unpunctured source. No entrywise fourth-tensor
bound is needed after this scalar consequence has been taken. The F5
proof's separate handling of a deleted repeated label is retained:
zero extension is not an independent surviving spin.

The other input is the finite arbitrary-real-field covariance theorem of
Ding--Song--Sun, Corollary 1.3, equation (1.4), at the fixed version
[arXiv:2107.09243v3][DSS]. It implies the already recorded own fourth-matrix
theorem as follows. For arbitrary signed r, the real analytic function
\(t\mapsto\operatorname{Cov}_{tr}(\sigma_a,\sigma_b)\) has a maximum
at zero. Its second derivative there is
\(\kappa_4(\sigma_a,\sigma_b,X_r,X_r)\). Hence
\[
 \mathcal K_U(\delta_a,\delta_b,r,r)\ge0
 \quad\text{for every signed r and every fixed physical pair }a,b.
 \tag{DPB3}
\]
This uses the theorem for all signed fields, without asserting monotonicity
along a signed ray. Repeated a,b are included. Contracting a,b against
two nonnegative sources u,v preserves this positive quadratic form.
The Hessian deduction is credited to the earlier [fourth-matrix note][FM],
not claimed as a new DSS inequality. The new primary reading checks the
model definition, full corollary statement and its deduction from Theorem
1.1; the paper's entire induction proof is not a new full audit here.

## 2. Positive-source mixed Hölder bound

For nonnegative f,h on the same finite graph put
\(a_j=\mathcal K(f^{4-j},h^j)\), \(0\le j\le4\), where the notation
means four multilinear slots. These numbers are nonnegative by the
labelled fourth sign. Apply Cauchy--Schwarz to DPB3 contracted respectively
with the fixed positive pairs (f,f), (f,h) and (h,h):
\[
 a_1^2\le a_0a_2,\qquad a_2^2\le a_1a_3,
 \qquad a_3^2\le a_2a_4.
 \tag{DPB4}
\]
If a2 is zero the desired bound is immediate. Otherwise multiplication
of the first and third inequalities, followed by the middle one, gives
\(a_2^2\le a_1a_3\le a_2\sqrt{a_0a_4}\); divide only by this
positive a2. Consequently
\[
 \boxed{\quad
 0\le\mathcal K_U(f,f,h,h)
      \le\sqrt{K_U(f)K_U(h)}
      \le\sqrt{2K_U(f)}\,V_U(h).
 \quad}
 \tag{DPB5}
\]
The last inequality follows from
\(K_U(h)=3V_U(h)^2-E_UX_h^4\le2V_U(h)^2\), since
\(E_UX_h^4\ge(E_UX_h^2)^2\). No positivity of a full pair-index
fourth-cumulant tensor, signed-source fourth-root norm or higher-cumulant
order is assumed. All three Cauchy--Schwarz steps use the specific
positive-mark contractions of DPB3.

## 3. A genuine positive partition of the internal port Gram matrix

Here is the required finite FK representation, with its normalization
explicit. On the internal edges of S use
\[
 e^{J_e\sigma_x\sigma_y}
   =e^{-J_e}\{1+(e^{2J_e}-1)1_{\{\sigma_x=\sigma_y\}}\}.
 \tag{DPB6}
\]
Expand this product over open edge subsets. Summation of spins contributes
\(2^{k(\omega)}\), where k counts every component, including singletons.
After division by the actual finite partition, the resulting probability
has weights proportional to
\(2^{k(\omega)}\prod_{e\in\omega}(e^{2J_e}-1)\).
Zero-coupling open edges have weight zero. Conditional on this partition,
its component signs are independent and uniform. Summing these same joint
weights recovers the original S spin law. Therefore
\[
 G_S(p_i,p_j)=\mathbb P_S^{\rm FK}(p_i,p_j
                    \text{ belong to the same component}).
 \tag{DPB7}
\]
This is the ordinary finite Edwards--Sokal expansion, derived here to fix
the measure used in the following positive-source sum.

For each FK component C inside S define a nonnegative source on D by
\[
 h_C(a)=\sum_{i:\,p_i\in C}q_i1_{\{a_i=a\}}.
 \tag{DPB8}
\]
All ports at one physical point contribute with their actual multiplicity.
There is no field or source normalization attached to hC. Write
\(F_i=F_D(a_i;f1_D)\), and define three finite quantities
\[
 \begin{split}
 P_S&=\sum_{i,j}q_iq_jG_S(p_i,p_j)F_iF_j
     =V_S\!\left(\sum_iq_iF_i\delta_{p_i}\right),\\
 L_S&=\sum_{i,j}q_iq_jG_S(p_i,p_j)G_D(a_i,a_j),\\
 U_S&=\sum_{i,j}q_iq_jG_S(p_i,p_j)
       \mathcal K_D(\delta_{a_i},\delta_{a_j},f1_D,f1_D).
 \end{split}
 \tag{DPB9}
\]
Both index diagonals are included. In DPB9's variance the displayed
nonnegative source on S is formed by summing repeated internal marks.
DPB7--8 give the exact identities
\[
 \begin{split}
 P_S&=E_S^{\rm FK}\sum_C E_D(X_{h_C}X_{f1_D})^2,\\
 L_S&=E_S^{\rm FK}\sum_C V_D(h_C),\\
 U_S&=E_S^{\rm FK}\sum_C
                 \mathcal K_D(h_C,h_C,f1_D,f1_D).
 \end{split}
 \tag{DPB10}
\]
The square in the first line is the square of the stated expectation,
not an expectation of the product squared. Finite sums and DPB7 prove
these formulas directly. Applying DPB5 and ordinary covariance
Cauchy--Schwarz to each actual positive hC gives
\[
 0\le U_S\le\sqrt{2K_D(f1_D)}\,L_S,
 \qquad 0\le P_S\le V_D(f1_D)L_S.
 \tag{DPB11}
\]
The partition is used only inside this deterministic-hole proof. No
identification with an ambient-current restriction has been made.

## 4. Complete response and all coincidence cancellations

Retain precisely MP's jointly weighted numerator
\[
 N_2=\sum_{i<j}q_iq_jG_S(p_i,p_j)
             \operatorname{Cov}_D(X_{f1_D}^2,
                                  \sigma_{a_i}\sigma_{a_j}).
 \tag{DPB12}
\]
For any a,b, including a=b, the fourth-cumulant definition gives
\[
 \operatorname{Cov}_D(X_{f1_D}^2,\sigma_a\sigma_b)
   =2F_D(a;f1_D)F_D(b;f1_D)
       -\mathcal K_D(\delta_a,\delta_b,f1_D,f1_D).
\]
At a=b the last term is exactly twice the squared potential and the
covariance is zero. The same cancellation holds on the index diagonal.
Consequently the complete ordered sum, with its factor one half, yields
\[
 \boxed{\qquad N_2=P_S-\tfrac12U_S,
 \qquad
 N_2\ge\left[P_S-\sqrt{K_H(f)/2}\,L_S\right]_+.
 \qquad}
 \tag{DPB13}
\]
Nonnegativity of N2 is the finite GKS assertion already used in MP;
it justifies the positive part. The stronger version with K_D in place
of K_H also holds. The actual full numerator has been retained, without
maximizing isolated ports or summing overlapping zero-cut event scores.

For one selected edge N2 is zero, whereas PS and LS can be positive.
DPB11 and the exact cancellation then force
\(P_S\le\sqrt{K_H(f)/2}L_S\), so the right side of DPB13 is zero.
Empty cuts, D empty, zero transmissions and a source wholly in S give
zero P, U and N2. Equal exterior marks at distinct edge indices are
handled by the same exact cancellation, not dropped from the cost.

## 5. The same two-point cost controls the full MP loop series

Define the completed port matrices
\[
 A_{ij}=\sqrt{q_iq_j}G_S(p_i,p_j),\qquad
 B_{ij}=\sqrt{q_iq_j}G_D(a_i,a_j).
 \tag{DPB14}
\]
They are symmetric, entrywise nonnegative and positive semidefinite:
their quadratic forms are the actual second moments of
\(\sum_i r_i\sqrt{q_i}\sigma_{p_i}\) and
\(\sum_i r_i\sqrt{q_i}\sigma_{a_i}\). Put
\(A_0=A-\operatorname{diag}(q_i)\) and similarly B0. These are exactly
MP's zero-index-diagonal matrices at the base transmissions. They need
not be positive semidefinite. The products satisfy entrywise
\(0\le A_0B_0\le AB\).

Let \(C_*=A^{1/2}BA^{1/2}\succeq0\). Cyclic trace multiplication gives
\(\operatorname{Tr}((AB)^k)=\operatorname{Tr}(C_*^k)\) for every
positive integer k, even if A is singular. The same nonzero eigenvalues
of AB and C* follow from the elementary XY/YX determinant identity;
their matrix sizes are equal, so all eigenvalues with multiplicity agree.
Their nonnegative eigenvalues sum to
\(\operatorname{Tr}C_* =\operatorname{Tr}(AB)=L_S\). Thus
\[
 0\le\operatorname{Tr}((A_0B_0)^k)
 \le\operatorname{Tr}(C_*^k)\le L_S^k,
 \qquad \rho(A_0B_0)\le\rho(AB)\le L_S.
 \tag{DPB15}
\]
The first comparison uses multiplication of entrywise nonnegative
matrices. For the radius comparison the same domination holds for every
power; an entrywise monotone matrix norm and its spectral-radius limit
give the assertion. No positive-semidefinite order for A0 or B0 is used.

For \(0\le t\le1\) with \(tL_S<1\), reduce each actual comparison
transmission to \(\sqrt t\,q_i\). The accepted [MP9 theorem][MP] and DPB15 give
\[
 \mathscr L_t
 =\tfrac12\sum_{k\ge1}\frac{t^k\operatorname{Tr}((A_0B_0)^k)}k
 \le-\tfrac12\log(1-tL_S),\quad
 \mathfrak D(\sqrt t\,q)\le(1-tL_S)^{-1/2},\quad
 d_{H,S}(f)\ge t\sqrt{1-tL_S}\,N_2.
 \tag{DPB16}
\]
Here \(\mathfrak D\) is MP's true common marginal denominator.
The selected coupling is \(\operatorname{arctanh}(\sqrt t q_i)\),
which is finite and no greater than its original coupling. The two
original current laws have not changed. For L=0, all q_i are zero
because LS includes \(\sum_iq_i^2\), and the zero case is literal.

Choose \(t=(1+2L_S)^{-1}\). Then \(tL_S<1/2\), giving
\[
 \boxed{\quad
 d_{H,S}(f)\ge
 \sqrt{\frac{1+L_S}{1+2L_S}}\frac{N_2}{1+2L_S}
 \ge\frac{N_2}{\sqrt2(1+2L_S)}.
 \quad}
 \tag{DPB17}
\]
The completed cost also obeys
\[
 L_S\le\tfrac12(\|A\|_F^2+\|B\|_F^2)
       =E_\partial(S)+\sum_iq_i^2.
 \tag{DPB18}
\]
This last comparison is useful for relating the earlier PH geometry;
the normalizer theorem DPB16 uses LS directly and does not need that
larger squared-correlation sum.

For any fixed \(C>0\) with \(V_H(f)\le C\), set
\[
 \epsilon=\frac{K_H(f)}{2C^2},\quad
 b_S=\frac{P_S}{C(1+2L_S)},\quad
 \zeta_S=\frac{L_S}{1+2L_S}<\tfrac12.
 \tag{DPB19}
\]
DPB11 implies \(0\le b_S\le V_D(f1_D)/(2C)\le1/2\).
Together DPB13 and DPB17 give the finite defect-to-response bridge
\[
 \boxed{\quad
 \frac{d_{H,S}(f)}C\ge
 \frac1{\sqrt2}[b_S-\sqrt\epsilon\,\zeta_S]_+
 \ge\frac1{\sqrt2}[b_S-\tfrac12\sqrt\epsilon]_+.
 \quad}
 \tag{DPB20}
\]
The error is paid by the same LS that paid the normalizer. In particular,
there is no free replacement of a true hole potential by an ambient one.

## 6. Fixed subcritical holes and the full source

Fix \(0<\beta<\beta_c\), a finite S in the cubic lattice, and a
nonnegative f in \(\ell^1\). Use its complete cut list and exhaust
the actual D by free induced complements in containing boxes. The list
of cut edges eventually stabilizes. At each fixed mark, its hole
potential converges: discarding source mass e changes any potential by
at most e. The second and fourth source moments converge by bounded
linear-spin sums and source-tail approximation. A marked covariance of
the squared source changes by at most \(4\|f\|_1e\).

Thus every coefficient of P, L, U and N2 converges, and the finite
K_D and K_H converge with the same literal source restriction. The
internal S FK distribution is fixed; it has finitely many partitions.
Every DPB10--20 assertion passes from the genuine finite comparison.
No infinite partition quotient, infinite determinant, new infinite FK
construction or uniform approximation over growing S is needed.

For the original problem fix each admissible real R>=1 and s>0, with
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 C=E_{\beta_c}^{\rm f}X_w^2,\quad\lambda=C/W,\quad
 \beta=\beta_c-s/(6\lambda)\in(0,\beta_c).
 \tag{DPB21}
\]
All losses, potentials, currents and K below use this same subcritical
beta. Only C and lambda are critical. In particular
\[
 \epsilon=K_\beta(w)/(2C^2)\le
 \delta_R:=K_{\beta_c}(w)/(2C^2)\le1.
 \tag{DPB22}
\]
The first comparison is DPB2's underlying raw fourth coupling order,
first in finite boxes and then with this fixed summable source. It is
not a monotonicity assertion for separately standardized Binder ratios.

Let \(g(y)=G_\beta(0,y)\), \(\chi=\sum_yg(y)<\infty\). Keep precisely
\[
 Q=\chi^{-1}\sum_yg(y)P_\beta^{\varnothing,0\triangle y},\qquad
 \nu=\lambda^{-1}\sum_yg(y)P_\beta^{\varnothing,0\triangle y}
      =D_\chi Q,\qquad D_\chi=\chi/\lambda.
 \tag{DPB23}
\]
Each factor of each integer-current channel has its actual source
partition. The complete positive-count union component S contains the
physical root even in the y=0 double-vacuum channel. Positive even
counts and the full induced spin graphs on S and D are retained.
There is no endpoint factor w_y. The accepted MP/PH complete-component
passage makes S finite almost surely at this fixed beta.

Put \(r_S=\Delta_S(w)/C\), with the same-beta full deletion
\(\Delta_S=T_S+d_S\). The ordered touch includes the root diagonal,
so \(T_S\ge1\). The completed comparison gives
\[
 r_S\ge\phi_S:=\frac{T_S}C+
          \frac1{\sqrt2}[b_S-\tfrac12\sqrt\epsilon]_+,
 \qquad C^{-1}\le\phi_S\le r_S\le1.
 \tag{DPB24}
\]
These are measurable functions on the countable space of finite S.
The fixed-parameter actual finite-row limits for r, phi and b follow
from complete-component total variation at each fixed endpoint and
their respective uniform bounds 1, 1 and 1/2. For inverse square roots
the majorant is \(\sqrt C\,g(y)/\lambda\). For bounded continuous
functions of these observables it is a constant times
\(g(y)/\lambda\). Both are summable at the fixed beta. This does not
assert convergence of arbitrary threshold events without checking their
boundary atoms. All these passages precede a change of R,s or field amplitude.

## 7. Actual first moment of the completed cost

Use the full original cut and \(q_i=q=\tanh\beta\). For directions
\(\delta,\varepsilon\in\{\pm e_1,\pm e_2,\pm e_3\}\), set
\(z=u-v\) and \(h=\delta-\varepsilon\). GKS on each actual induced
graph gives
\[
 L_S\le q^2\sum_{\delta,\varepsilon}
                 \sum_{u,v\in S}g(z)g(z+h).
 \tag{DPB25}
\]
This enlarged sum includes every actual index-diagonal contribution.
There is no distinct-edge indicator and no later omitted diagonal cost.
[PH19's accepted original two-visit bound][PH] gives
\(Q(u,v\in S)\le[g(u)+g(v)]g(u-v)\). Consequently Tonelli and
Hölder with exponents 3/2 and 3 imply, for each fixed h,
\[
 \sum_{u,v}[g(u)+g(v)]g(u-v)^2g(u-v+h)
 =2\chi\sum_zg(z)^2g(z+h)\le2\chi D_3,
 \qquad D_3=\sum_zg(z)^3.
\]
There are exactly 36 direction pairs. Therefore
\[
 \boxed{\qquad E_Q L_S\le72q^2\chi D_3,
 \qquad \nu(L_S)\le72q^2D_\chi\chi D_3.
 \qquad}
 \tag{DPB26}
\]
PH27 supplies its accepted uniform three-dimensional estimate
\(D_3\le K_A[1+\log(1+\chi)]\). The new cost therefore has the
same susceptibility/logarithm order, with no extra diagonal term.
In particular, for l>0,
\(Q(L_S>l)\le\min\{1,72q^2\chi D_3/l\}\).

For completeness the actual finite first moments also converge; a
mean bound alone is not used as uniform integrability. Define the
finite summand for the label \((u,v,\delta,\varepsilon)\) by
\[
 \Gamma_\Lambda(S)=q^2
 1_{\{u\in S,u+\delta\in\Lambda\setminus S\}}
 1_{\{v\in S,v+\varepsilon\in\Lambda\setminus S\}}
 G_S(u,v)G_{\Lambda\setminus S}(u+\delta,v+\varepsilon),
\]
and zero it if either indicator fails. Its exact sum is the finite LS.
At fixed S and label the indicators stabilize and the correlation
converges. Each summand is bounded by q², so fixed-endpoint complete
component TV gives convergence of its expectation. PH22--23's
undivided actual two-chain visit bound supplies the summable majorant
\[
 q^2g(z)g(z+h)
 \{g(v)g(z)g(u-y)+g(u)g(z)g(v-y)\}.
 \tag{DPB27}
\]
Sum y first to get chi, then u,v to get
\(2\chi\sum_zg(z)^2g(z+h)\), and finally the 36 directions.
The total is at most \(72q^2\chi^2D_3<\infty\).
Countable dominated convergence passes the whole endpoint-prefactored
sum. Divide by the actual finite \(\chi_\Lambda(0)\to\chi\), giving
\(E_{Q_\Lambda}L_{\Lambda,S}\to E_QL_S\). The finite bound itself
follows as in PH22 by using only \(\chi_\Lambda(x)\le\chi\), never
identifying susceptibilities at different finite roots. Replacing that
denominator by the fixed lambda gives the corresponding nu moment limit.

## 8. A paid conditional nested-survival error

[MN16--18][MN] define the genuine conditional port/hole-current law Pi at
each S with positive amplitude
\(\mathcal A_2=2\sum_{i<j:a_i\ne a_j}q_iq_jG_S(p_i,p_j)F_iF_j\).
Its exact surviving fraction R is in [0,1] and
\(N_2=\mathcal A_2E_{\Pi_S}R\). The difference
\(\mathcal A_2-N_2\) retains only nonnegative distinct-exterior-mark
fourth-cumulant terms and is bounded by US/2. DPB11--13 now give
\[
 \boxed{\qquad
 \Pi_S(R\le\tau)\le
 \min\left\{1,\frac{C\sqrt\epsilon L_S}
                         {(1-\tau)\mathcal A_2}\right\},
 \qquad 0\le\tau<1,\quad\mathcal A_2>0.
 \qquad}
 \tag{DPB28}
\]
Indeed on the closed event R<=tau, 1-R is at least 1-tau; its expectation
is exactly \((\mathcal A_2-N_2)/\mathcal A_2\). No Pi is assigned
when its amplitude is zero. For any alpha>0, averaging DPB28 over the
unchanged original Q on
\(E_\alpha=\{\mathcal A_2>0,\mathcal A_2\ge\alpha C L_S\}\)
proves the genuine joint error bound
\[
 E_Q[1_{E_\alpha}\Pi_S(R\le\tau)]
 \le\frac{\sqrt\epsilon}{(1-\tau)\alpha}Q(E_\alpha).
 \tag{DPB29}
\]
The corresponding nu mass is this bound times the actual D_chi. The
inner experiment still has MN's actual endpoint weights and separate
source partitions. This estimate pays its survival error on the stated
amplitude sector; it does not assert that the sector has sufficient Q mass.

## 9. The remaining original two-point event and magnetic use

For every eta>=0, DPB24 gives the pointwise closed-event implication
\[
 \{r_S\le\eta\}\subseteq
 \left\{\frac{T_S}C\le\eta,\quad
 b_S\le\sqrt2\left(\eta-\frac{T_S}C\right)
                     +\tfrac12\sqrt\epsilon\right\}.
 \tag{DPB30}
\]
It already includes the loop cost and the full fourth-response error.
Taking its probability uses the same Q, with no independence assumption.
The only remaining random amplitude in the second condition is the
two-point boundary variance PS divided by its actual two-point cost.

Let \(\eta_0=\sqrt\epsilon/2\). For x>0, splitting at the closed
event \(b_S\le\eta_0+x\) and using the retained root gives
\[
 \mathcal J:=\nu(r_S^{-1/2})
 \le D_\chi\left\{\sqrt C\,Q(b_S\le\eta_0+x)
                         +\frac{2^{1/4}}{\sqrt x}\right\}.
 \tag{DPB31}
\]
This is a sufficient inverse-row certificate, whose required lower tail
is explicitly unpaid. A second integrated sufficient estimate keeps
the whole bottom interval and its joint touch condition:
\[
 \mathcal J\le D_\chi\left[1+\frac12\int_{1/C}^1
 t^{-3/2}Q\left\{\frac{T_S}C\le t,\quad
 b_S\le\sqrt2(t-T_S/C)+\eta_0\right\}\,dt\right].
 \tag{DPB32}
\]
Layer cake for r in [1/C,1] proves this after DPB30. Closed thresholds
can be used; possible equality atoms do not reverse the upper estimate.

The original goal does not require a scale-uniform bound for DPB31 if
a growing-field magnetic comparison can already be closed. Retain
[LNR8--12's actual homogeneous response][LNR] \(q_R(s,u)\), with u>=2 and
the same epsilon,C,lambda. If \(\epsilon u^4/6\le T_0\), its logarithmic
integrand is at most one everywhere and at most
\(e^{T_0}\sqrt\pi/(2u\sqrt r)\). On the complementary good b event,
DPB24 gives \(r>x/\sqrt2\). Therefore the actual finite-amplitude row obeys
\[
 \boxed{\quad
 \frac1{1+s+\delta_Ru^2/3}\le q_R(s,u)
 \le D_\chi\left\{Q(b_S\le\eta_0+x)
       +\frac{e^{T_0}\sqrt\pi\,2^{1/4}}{2u\sqrt x}\right\}.
 \quad}
 \tag{DPB33}
\]
The absence of sqrt(C) from this bad-event term comes from the original
bounded logarithmic integrand, not from suppressing a row normalization.
Thus a hypothetical admissible sequence would give a contradiction if
\(s\), \(\delta_Ru^2\) and \(\epsilon u^4\) stayed bounded while
\(D_\chi Q(b_S\le\eta_0+x)\to0\) and
\(D_\chi/(u\sqrt x)\to0\). These requirements are stated as an
unpaid sufficient route. No such parameter schedule or original-Q
lower-tail estimate is supplied by the present theorem. In particular
arbitrary delta_R tending to zero is never assumed to beat an R power.

## 10. Scope, sources and formation roles

The finite fourth-matrix Hessian deduction is old FM, now checked against
the exact official DSS corollary. DPB4--5 is its explicit positive-source
mixed contraction. F5's completed labelled comparison is used only for
the scalar raw fourth-defect order and sign. Its fifth occupation theorem
and critical source normalization are not substituted for DPB23.
The actual MP common-denominator loop theorem is the input to DPB16.
PH supplies the original two-visit and uniform cubic-sum interfaces;
DPB25--27 prove the new completed-cost statement with its own actual
finite-moment passage. MN supplies the exact full-source inner law for
DPB28--29. LNR supplies the already established physical logarithmic
row and critical magnetic lower response used in DPB33.

The writer formed the mixed-Hölder/FK response contraction, full-diagonal
amplitude identity and completed-Gram trace route. Root rederived the
three Cauchy--Schwarz steps and constants, supplied actual coformation
feedback on the first cost moment and its endpoint-majorant passage,
and clarified the sufficient growing-amplitude goal. The independent
completed-cost observations overlapped; both receive formation credit.
Both provide zero independent votes on this manuscript. The complete
nonforming review and actual author acceptance are preserved in the linked DPB review reader.

Exact actual source-reading scopes, canonical/raw identity distinctions,
the official primary reading depth and administrative checks are recorded
in the [companion source and formation ledgers](../input/batch133-source-index.json). No old review is invented
for the fourth-matrix note and no actor's ancestor reading is inherited.
Bounded text searches serve navigation and comparison only; clipped
search output is not treated as full source reading or a priority survey.

The paid result controls the complete nested-response error and full
normalizer by actual two-point data plus the scalar fourth defect.
The pure two-point boundary-potential lower tail under original Q remains
unpaid. No adequate inverse-tail integral, closed magnetic schedule,
Binder floor, fixed pure power, unique full real-mesh non-Gaussian field
law or required OS/conformal hierarchy has been proved. The previously
paid conditional field-law-to-required-Schwartz-moments transfer is kept.

Formation writing by the original writer was confined to
`intake/original_numerator_lower_tail_frontier/`. All prior files, other units, navigation, remote and Forum
objects remain unchanged. AGENTS.md was personally read; AGENTS2 was not
opened. No mathematical program, numerical scan, simulation, graph/current
enumeration, CAS or formal checker is used. Code concerns documents,
exact bytes, JSON, source identities and actual times only.

[DSS]: https://arxiv.org/pdf/2107.09243v3
[FM]: https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md
[F5]: https://github.com/TheorySwampland/ising-model/blob/dd3ed35a005473b28f42ae94e23318e3863e9a19/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fourth-tensor-order-and-original-fifth-moment.md
[MP]: https://github.com/TheorySwampland/ising-model/blob/cf09d8c9e46da446d1a0f46d942821e50f7dd16e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/multiport-wick-loop-normalizer-and-response.md
[PH]: https://github.com/TheorySwampland/ising-model/blob/ecc41f912480a80a4c0854db777fcfdfccc799b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/port-hilbert-schmidt-loop-cost-and-original-row.md
[MN]: https://github.com/TheorySwampland/ising-model/blob/225578a181cadb71cdc2db20cbd36c9e7a555488/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/hole-current-response-and-local-source-cost.md
[LNR]: https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md
