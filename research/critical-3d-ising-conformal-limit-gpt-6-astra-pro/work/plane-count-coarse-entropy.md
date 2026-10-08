# Original plane count: a paid coarse entropy and an unpaid fine-count remainder

Research date: 2026-10-08 UTC. Unit: Ising 3.3.1. Scratch continuation
after publication content checkpoint
`3af9258c2ed93a138785e390683f4e04a6a35bc3`.

This note proves lower bounds for compact intervals of the ORIGINAL
plane component count, on the selected branch where the original bulk
fourth deficit tends to zero. It then pays the entropy of a partition
with order \((\log(1/\delta_R))^{1/4}\) compact bins and one overflow bin.
The remaining conditional fine-count entropy is completely unpaid.
In particular the desired original high-branch-density count entropy,
the critical non-Gaussian amplitude, and O1--O5 remain open.

## 1. Original laws and the precise imported estimates

Fix an integer \(L\geq8\). Retain the original critical free state on
\(\mathbb Z^3\), the prescribed positive opposite bulk profiles \(u_R,v_R\),
\(w_R=u_R+v_R\), the selected radii, and
\[
 \delta_R={-\kappa_4(M_{w_R})\over2(\mathbb E M_{w_R}^2)^2},
 \qquad a_R={R+1\over\chi_R}.
 \tag{CB1}
\]
Every assertion about a vanishing-deficit branch means a sequence of
these same selected radii with \(\delta_R\to0\); existence of such a
branch is not asserted. Put
\[
 \Pi=\{0\}\times[-LR,LR]^2,\quad p=1_\Pi,\quad
 V_p=\mathbb E M_p^2,\quad G=G|_{\Pi\times\Pi},\quad K=a_RG.
\]
Under the original plane-sourced-plus-vacuum complete-component law
\(Q_p\), including the ordered diagonal marks, set
\[
 M=|\mathcal C\cap\Pi|,\quad X=a_RM,\qquad
 q_k=Q_p(M=k),\quad 1\leq k\leq|\Pi|.
 \tag{CB2}
\]
This is the unconditioned plane count law. It is never conditioned on
large branch density. The original bulk positive-contact submeasure
restricted to the high-branch-density supports of LB is denoted
\(\mu_k=\mu_{\rm dense}(k)\). Its mass is at most one; it is NOT
renormalized. C2 and LB19--LB21 give \(\mu\ll q\).

We use HE10--HE20 at precisely this source geometry and fixed \(L\).
Their consequences needed below are
\[
 \|K\|\leq B_L,\qquad a_RV_p\geq c_LR^2,\qquad
 |\Pi|\leq C_LR^2,\qquad
 \delta_p:={-\kappa_4(M_p)\over2V_p^2}\leq C_L\delta_R^{1/7}.
 \tag{CB3}
\]
The norm bound follows from the nonnegative row-sum bound; no
entrywise-to-Loewner comparison is used. The scale estimates in CB3
come from HE10 and HE13, and the plane-deficit estimate is HE18.

Here is the required plane-source version of the same covariance
comparison, with its dependence on time stated explicitly. Define
\[
 f=\sqrt{a_R/V_p}\,Gp,\qquad
 r_R(t)=1-t f^T(I+tK)^{-1}f,\qquad
 \mathcal L_R(t)=\sum_kq_ke^{-t a_Rk}.
\]
Then, for \(T\geq1\),
\[
 0\leq r_R(t)-\mathcal L_R(t)
       \leq C_L T^8\delta_R^{1/21},\qquad 0\leq t\leq T.
 \tag{CB4}
\]
The constant does not depend on \(R,T\).

For clarity, CB4 is a specialization of the HE backward-resolvent
argument, not a new assumption on an Ising-to-Gaussian limit. Its
finite exact clearing identity is
\[
 \mathbb E[V_{p,\mathrm{after}(t)}]/V_p
      =\mathbb E_{Q_p}e^{-t a_R|\mathcal C\cap\Pi|}
      =\mathcal L_R(t).
 \tag{CB5}
\]
Complete-component factorization proves this identity: components
outside the marked sourced component have identical double-vacuum
weights on the two sides; the independent plane clocks must avoid
each plane vertex of that component. Their conditional avoidance
probability is \(e^{-t a_R M}\). The source sums remain the ordered
\(p,p\) sums, including the diagonal marked-root term.

In HE15--HE16 replace the observing source \(w_R\) by \(p\), retaining
the same plane and the same rates. The profile bracket is then
\(\mathbb E Q_T^{f^p}\leq C_LT\delta_p^{1/3}\), exactly the second
estimate in HE16. Both profiles used in the backward error are now
this profile. HE13 gives \(\|f_A^p\|_\infty\leq C_L/R\);
HE19--HE20 therefore give the same predictable ridge bound
\[
 \|\beta_\eta^p\|_\infty
   \leq C_LR^{-1}(\eta^{-1}+\eta^{-2}+\eta^{-3})
\]
in every actual remainder. The post-query inverse and the positive
plane-source jump domination used in HE21 consequently yield
\[
 0\leq r_R(t)-\mathcal L_R(t)
 \leq C_L\{T^2+T^4(1+T)^4\}\delta_p^{1/3}
 \leq C_LT^8\delta_R^{1/21}.
 \tag{CB6}
\]
This explains both the plane-source substitution and the exponent in
CB4. It does not use the unresolved bulk entropy premise.

There is a relevant source-status distinction. The current plan
records FIXED_ENLARGED_PLANE_GROWING_WINDOW and its finite backward
resolvent, mixed annealed contraction and positive source-norm inputs
as rechecked. The flagged ancestor of
DENSE_COUNT_ENTROPY_CONDITIONAL_RECOVERY is the unproved estimate
BULK_HORIZON_DENSE_COUNT_ENTROPY itself. It does not make HE21 a
conditional import from the old monotonicity gap. Conversely, the
present argument does not promote that entropy gap or use P26's
initial tensor results to infer a positive-time bound.

## 2. The finite-dimensional Gaussian comparison law

Let \(E_K\) be the spectral resolution of the finite matrix \(K\), and
define a probability measure on its positive eigenvalues by
\[
 \nu_R(d\lambda)
  ={\,\lambda\,p^TE_K(d\lambda)p\over a_RV_p}.
 \tag{CB7}
\]
Indeed \(p^TKp=a_RV_p\). Zero eigenvalues have zero weight. Direct
diagonalization, including this possible null space, gives
\[
 r_R(t)=\int {1\over1+t\lambda}\,\nu_R(d\lambda).
 \tag{CB8}
\]
Thus \(r_R\) is the Laplace transform of an auxiliary nonnegative
variable \(Z_R=\Lambda_R E\), with \(\Lambda_R\sim\nu_R\) and an
independent mean-one exponential \(E\). This is the Gaussian
covariance comparison law. It is NOT asserted to be the exact Ising
count law. CB4 is the quantitative link to that original law.

The comparison has uniformly substantial positive spectral mass.
By Cauchy--Schwarz on the vector \(Gp\),
\[
 \int\lambda\,\nu_R(d\lambda)
   ={a_R\|Gp\|_2^2\over V_p}
   \geq {a_RV_p\over|\Pi|}\geq d_L>0.
 \tag{CB9}
\]
Enlarge \(B_L\) if necessary so that \(B_L\geq d_L\). Since
\(0<\lambda\leq B_L\),
\[
 \nu_R([d_L/2,B_L])\geq {d_L\over2B_L}.
\]
The density of \(Z_R\) therefore obeys, for any fixed \(B<\infty\),
\[
 g_R(x)=\int\lambda^{-1}e^{-x/\lambda}\nu_R(d\lambda)
   \geq b_{L,B}:={d_L\over2B_L^2}e^{-2B/d_L}>0,
        \qquad 0\leq x\leq B.
 \tag{CB10}
\]
The density may have additional mass from small eigenvalues.
No lower bound on the smallest eigenvalue is required.

## 3. Transfer to fixed compact bins of the actual count

For any fixed interval \(I\subset[0,B]\) of positive length,
there is \(c_{L,B,I}>0\) such that, eventually on the selected branch,
\[
       Q_p(a_RM\in I)\geq c_{L,B,I}.
 \tag{CB11}
\]
Use a triangular continuous bump \(\psi\), zero outside the interior
of \(I\), with \(0\leq\psi\leq1\). Its integral is positive. On
\([0,1]\) set \(h(y)=\psi(-\log y)\), with \(h(0)=0\).
This is continuous and Lipschitz, since the bump has compact support
in the \(x\) variable. Approximate \(h\) uniformly by a polynomial
\(P(y)=\sum_{j=0}^Da_jy^j\). For its fixed degree,
\[
 |\mathbb E P(e^{-X})-\mathbb E P(e^{-Z_R})|
 \leq \Big(\sum_j|a_j|\Big) C_LD^8\delta_R^{1/21}\longrightarrow0.
 \tag{CB12}
\]
Here \(j=0\) agrees exactly, so \(D=0\) would require no error bound.
CB10 gives \(\mathbb E\psi(Z_R)\geq b_{L,B}\int\psi\).
Choose the uniform polynomial error smaller than one quarter of
this positive number. Then CB12 gives CB11. The same argument on
an interval inside \((B,B+1)\) bounds below the overflow probability
\(Q_p(X\geq B)\).

Consequently any fixed finite partition into positive-length compact
bins and one overflow bin has all original \(q\)-bin masses bounded
below at fixed \(L\). Its submeasure entropy is \(O(1)\), uniformly
over every submeasure of mass at most one. This is an actual
reference-law lower bound. It is not a claim about each integer
count atom inside a bin.

## 4. Explicit refinement with a logarithmic number scale

The same argument permits a slowly growing number of bins with an
explicit rate. Write \(J_R=\log(1/\delta_R)\) and, for sufficiently
large \(J_R\), choose
\[
 D_R^{\rm poly}=\left\lfloor{J_R\over84\log3}\right\rfloor,
 \qquad
 N_R=\left\lfloor\kappa_L(D_R^{\rm poly})^{1/4}\right\rfloor ,
 \tag{CB13}
\]
where \(\kappa_L>0\) is fixed and small enough below. Partition
\([0,1)\) into \(N_R\) half-open intervals of length \(1/N_R\),
and put all \(X\geq1\) in one overflow bin. There is no choice
\(L=L(R)\).

Here are the quantitative details. Let \(b=b_{L,2}\). In each compact
interval take the triangle with height one at its midpoint and zero
at its endpoints. Its area is \(1/(2N_R)\); the associated \(h(y)\)
has Lipschitz constant at most \(2e^2N_R\). For the degree-\(D\)
Bernstein polynomial
\[
 {\mathsf B}_D h(y)=
   \sum_{k=0}^D h(k/D){D\choose k}y^k(1-y)^{D-k},
\]
the binomial variance bound gives
\[
 \|{\mathsf B}_D h-h\|_\infty\leq {e^2N_R\over\sqrt D},
 \qquad
 \sum_j|[y^j]{\mathsf B}_Dh|\leq3^D.
 \tag{CB14}
\]
The second inequality follows by expanding each \((1-y)^{D-k}\)
and summing \(\sum_k{D\choose k}2^{D-k}=3^D\), using \(0\leq h\leq1\).

Take \(\kappa_L^2\leq b/(16e^2)\). The two uniform approximation
errors then sum to at most \(b/(8N_R)\). The transformed expectation
error from CB4 is at most
\[
 C_L3^D D^8\delta_R^{1/21}
 \leq C_LD^8e^{-J_R/28}=o(1/N_R).
 \tag{CB15}
\]
For all sufficiently late radii it is at most \(b/(8N_R)\).
The triangle's Gaussian expectation is at least \(b/(2N_R)\).
Every compact original bin mass therefore satisfies
\[
 q_j:=Q_p(X\text{ lies in bin }j)\geq {b\over4N_R}.
 \tag{CB16}
\]
For overflow use the fixed triangle on \([1,2]\). Its Gaussian
expectation is at least \(b/2\), its Lipschitz constant is at most
\(2e^2\), and the same estimates give \(q_\infty\geq b/4\)
eventually. In particular every bin mass is at least \(b/(4N_R)\).

This is an explicit refinement rather than an unspecified diagonal
selection. The polynomial degree is \(O(J_R)\); the rate CB4 holds
for all finite times and so covers all its integer Laplace queries.
Even if one keeps only the stated growing window \(T_R=\delta_R^{-1/336}\),
\(D_R^{\rm poly}\leq T_R\) eventually. The exponential coefficient
cost was paid in CB15 and was not suppressed in an \(R\)-dependent
constant.

## 5. Exact one-sided entropy reduction and its unpaid term

Let \(\mathcal B_R\) denote the partition in CB13--CB16, let
\(\mu_j=\sum_{k:\,a_Rk\in j}\mu_k\), and retain the original
\(q_j=\sum_{k:\,a_Rk\in j}q_k\). For \(\mu_j>0\) define the conditional
probabilities only within that bin,
\[
 \alpha_j(k)={\mu_k\over\mu_j},\qquad
 \beta_j(k)={q_k\over q_j},\qquad
 \mathcal R_R=\sum_{j:\mu_j>0}\mu_j D(\alpha_j\Vert\beta_j).
 \tag{CB17}
\]
The factors \(\mu_j\) are retained; their sum can be less than one.
The reference \(\beta_j\) comes from the original \(q\), not from
a plane law conditioned on the high-branch family. Bins with no
\(\mu\)-mass contribute zero.

Define the coarse positive entropy
\(H_{\rm coarse}=\sum_j\mu_j\log_+(\mu_j/q_j)\). Since \(\mu_j\leq1\),
CB16 gives
\[
 H_{\rm coarse}\leq\log(4N_R/b)
        \leq {1\over4}\log J_R+C_L.
 \tag{CB18}
\]
For signed relative entropy the finite-alphabet chain rule is exact:
\[
 \sum_k\mu_k\log{\mu_k\over q_k}
   =\sum_j\mu_j\log{\mu_j\over q_j}+\mathcal R_R.
 \tag{CB19}
\]
For any subprobability absolutely continuous with respect to a reference probability, replacing the signed
entropy by its positive part changes it by a number in \([0,1/e]\):
the omitted terms have size at most
\(\sum_k q_k/e=1/e\). Applying this fact to both alphabets gives
\[
 \mathcal R_R-{1\over e}
 \leq H_{\rm dense}
 \leq \mathcal R_R+{1\over4}\log\log(1/\delta_R)+C_L+{1\over e}.
 \tag{CB20}
\]
Thus at every fixed \(L\), on the stipulated selected branch,
\[
 H_{\rm dense}=o(\log(1/\delta_R))
 \quad\Longleftrightarrow\quad
 \mathcal R_R=o(\log(1/\delta_R)).
 \tag{CB21}
\]
The right side is still unproved. In particular \(\mathcal R_R\)
includes the internal count entropy of the ENTIRE overflow bin.
No tail entropy was discarded on the basis of a small tail
probability. The compact-bin terms also retain all microscopic
integer-count likelihood fluctuations. Laplace approximation and
a smooth limiting density do not control these terms.

## 6. Limits, provenance and actual scope

Every exact clearing identity and backward comparison is first used
in a genuine finite free outer volume with \(R,L,t\) fixed. It passes
to the original critical state by the fixed finite-source/record
passage in HE. The matrix in CB7 is then the original finite plane
covariance matrix, and \(q\) is defined directly from the original
complete-component law. No convergence of finite-volume entropy
is used. After that passage choose the finite polynomial degree
and partition for this \(R,L\), then let \(R\) run along the selected
branch at this fixed \(L\). Any use of CB21 in the original clearing
criterion still sends \(L\to\infty\) last. Constants and thresholds
may depend on \(L\).

The proof relies on the existing HE/C/LB source qualifications:

| Own-unit input | Exact Git blob | Scope used here |
|---|---|---|
| work/horizon-entropy-clearing-criterion.md | fdd4af53822352f0f48a36c21ba772cb2671ea10 | HE10--HE20; HE21 backward comparison specialized to observing source p; fixed outer-volume passage |
| work/review-horizon-entropy-clearing-criterion.md | 6f1877d37a2a7672d452ce4cf033cd403da5bd8c | Recorded independent review of the inherited mechanism and time powers; no review of this new manuscript implied |
| work/contact-count-entropy-reduction.md | 8379eadfc3330b215ed8f063ff2614a8b74eef64 | Original q and positive-contact submeasure; entropy negative-part bound |
| work/low-branching-support-budget.md | 8450dac03f86b39b0cc15fcb72c76109187a8665 | Original high-branch remainder, unchanged q, equivalence to the full count target |
| work/vacuum-clearing-resolvent.md | e02e8a7c014afab2e583b50e19cfcc91d3acfbdc | Finite exact clearing process and backward-resolvent scope, through the HE specialization |

The plane growing-window mechanism and its exponents are inherited
and credited to the proofs listed in HE's source record. The new
deduction here is CB7--CB21: a spectral positive-mass bound, its
quantitative transfer to actual coarse count bins, and payment of
the resulting coarse entropy. It uses no new primary theorem,
no modified graph or source family, no mixed-source product closure,
and no numerical scan. FC's failure of that closure remains
untouched. This note supplies no estimate of the fine-count
conditional cost \(\mathcal R_R\), and hence no solution of the
original count-entropy challenge.
