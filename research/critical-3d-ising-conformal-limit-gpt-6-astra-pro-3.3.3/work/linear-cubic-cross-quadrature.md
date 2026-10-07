# Sparse linear/cubic cross action and its deterministic fourth-kernel mean

2026-10-07, Ising 3.3.3. KQ1–KQ31 have passed a [complete non-author review](review-linear-cubic-cross-quadrature.md). Both cross actions retain the original observation probabilities and their full repeated-source terms.
This note proves both directions of the actual linear/cubic cross
Gram action on bounded smooth deterministic trials. All observed
source coincidences are retained. The final deterministic operator
still uses the original lattice fourth-cumulant kernel; identifying
its continuum limit is a separate same-law step.

## 1. The finite law, the features and the two trials

Work in a finite free zero-field critical nearest-neighbor Ising box
containing the planar observation window. Every spin moment below
belongs to this same finite law, denoted by \(E_N\). Write
\(G_N(i,j)=E_N\sigma_i\sigma_j\), suppressing the zero normal
coordinate of a planar site, and let \(U_{4,N}\) be the fourth
joint cumulant, with labelled repetitions allowed.

The only scaling hypothesis in this note is the actual planar bound
\[
 0\le G_\infty((0,z),(0,w))
       \le C_P(1+|z-w|_\infty)^{-p},\qquad 1<p<3/2.
 \tag{KQ1-P}
\]
Finite free correlations satisfy \(0\le G_N\le G_\infty\) and
\(G_N\le1\). In particular, uniformly in the box and row,
\[
 s_2:=\sup_{N,i}\sum_{j\ {\rm in\ the\ plane}}G_N(i,j)^2<\infty.
 \tag{KQ2}
\]
Finite-box terms outside the graph can be extended by zero in this
bound. It follows from the planar square summability when \(p>1\).

For a bounded fixed planar rectangle \(K\), put
\(\Lambda_a=\{z\in\mathbb Z^2:az\in K\}\), where \(0<a\le1/2\)
is real. Independent mask variables, independent also of the
spins, satisfy
\[
 E_B\xi_i=\pi_i\le C_\pi a^{2-p},\qquad
 B=\{i:\xi_i=1\},\qquad
 \lambda_a=\sum_{i\in\Lambda_a}\pi_i\le Ca^{-p}.
 \tag{KQ3}
\]
Write \(\pi_S=\prod_{j\in S}\pi_j\), and let
\(\mathcal T_a=\binom{\Lambda_a}3\); every unordered triple
contains three different sites and appears once.

For \(S=\{j,k,l\}\) define the exact normal-ordered feature
\[
 \zeta_S=\sigma_j\sigma_k\sigma_l
          -G_N(j,k)\sigma_l-G_N(j,l)\sigma_k-G_N(k,l)\sigma_j.
 \tag{KQ4}
\]
The rectangular cross Gram, in the original spin and these
normal-ordered cubic coefficient coordinates, is exactly
\[
 \mathsf K_{N,B}(i,S)
     =E_N[\sigma_i\zeta_S]=U_{4,N}(i,S),
 \qquad i\in B,\quad S\in\binom B3.
 \tag{KQ5}
\]
This includes the cases \(i\in S\); those are not different
observations and do not receive an independent extra mask factor.

Fix \(c>0\), a bounded deterministic function \(u\) on a
neighborhood of \(K\), and a bounded deterministic symmetric
function \(h\) on a neighborhood of \(K^3\). Define the two trial
coefficient arrays before sampling the mask by
\[
 b_a=\frac{a^{p/2}}c,\qquad
 \ell_{a,i}=b_a u(ai),\qquad t_{a,S}=b_a^3h(aS).
 \tag{KQ6}
\]
Symmetry makes \(h(aS)\) independent of an ordering. These are
deterministic arrays, restricted to the realized feature sets;
they are not mask-adaptive optimizing coefficients. Smoothness is
needed only for the final quadrature comparison in Section 5.

## 2. Disjoint sources: variance in both directions

Split \(\mathsf K=\mathsf K^{\rm off}+\mathsf K^{\rm ov}\),
according to \(i\notin S\) or \(i\in S\). The four-cycle estimate
NK23–NK24 gives the uniform weighted budget
\[
\begin{split}
 Q_{4,a,N}
 &:=\sum_{i\notin S}\pi_i\pi_S U_{4,N}(i,S)^2\\
 &=E_B\|\mathsf K^{\rm off}_{N,B}\|_{\rm HS}^2\\
 &\le Ca^{8-4p}
          \sum_{z_1,\ldots,z_4\in\Lambda_a}
                      U_{4,N}(z_1,\ldots,z_4)^2
 \le C.
\end{split}
\tag{KQ7}
\]
Enlarging to the labelled sum is an inequality, so no unordered
factor has been lost in this estimate.

For singleton and triple output rows, respectively, define the
deterministic disjoint means
\[
\begin{split}
 q_{1,a,N}(i)
    &=\sum_{S\not\ni i}\pi_S b_a^3h(aS)U_{4,N}(i,S),\\
 q_{3,a,N}(S)
    &=\sum_{i\notin S}\pi_i b_a u(ai)U_{4,N}(i,S).
\end{split}
\tag{KQ8}
\]
These are the conditional means of the disjoint portions when the
displayed row is observed. They are not claimed to be conditional
means of the complete matrices, whose overlaps have different
observation probabilities.

For the forward action, the BF3 proof applies with a singleton row
instead of a triple row. Here is the needed counting explicitly.
For a fixed \(i\), every input \(S\) avoids \(i\), so \(\xi_i\)
is independent of its centered input sum. Also
\[
 \operatorname{Cov}(\xi_S,\xi_T)
       =\pi_{S\cup T}(1-\pi_{S\cap T}),
 \qquad
 \sum_{\substack{T:T\cap S\ne\varnothing}}
       \operatorname{Cov}(\xi_S,\xi_T)
       \le\pi_S\left(1+3\lambda_a+\frac32\lambda_a^2\right).
 \tag{KQ9}
\]
The last inequality partitions \(T\) by its intersection size
\(3,2,1\) with \(S\). The identical triple \(T=S\) contributes
at most one factor \(\pi_S\); the other two contributions are
bounded by \(3\pi_S\lambda_a\) and
\(3\pi_S\lambda_a^2/2\). Dropping \(T\not\ni i\) only enlarges
this nonnegative sum. Taking absolute values of deterministic
coefficients and using \(2|xy|\le x^2+y^2\), as in BF4–BF7, gives
\[
\begin{split}
 E_B\|\mathsf K^{\rm off}_{N,B}t_{a,B}
                         -q_{1,a,N}|_B\|_2^2
 &\le C b_a^6
          \left(1+3\lambda_a+\frac32\lambda_a^2\right)Q_{4,a,N}\\
 &\le Ca^p.
\end{split}
\tag{KQ10}
\]

For the adjoint, a row \(S\) is independent of the singleton
variables \(\xi_i\), \(i\notin S\). Those input variables are
mutually independent, so the variance is exactly
\[
\begin{split}
 &E_B\|(\mathsf K^{\rm off}_{N,B})^T\ell_{a,B}
                              -q_{3,a,N}|_{\binom B3}\|_2^2\\
 &\quad=b_a^2\sum_{S\in\mathcal T_a}\pi_S
          \sum_{i\notin S}\pi_i(1-\pi_i)
                       u(ai)^2U_{4,N}(i,S)^2\\
 &\quad\le Cb_a^2Q_{4,a,N}\le Ca^p.
\end{split}
\tag{KQ11}
\]
KQ9–KQ11 remain valid when some \(\pi_i\) vanish or equal one;
no conditioning on a probability-zero event is used.

## 3. Source overlaps: separate small action bounds

The binary identity \(\sigma_i^2=1\) gives, for three different
sites \(i,j,k\),
\[
 U_{4,N}(i,i,j,k)=-2G_N(i,j)G_N(i,k).
 \tag{KQ12}
\]
For example, in the cumulant expansion its \(G_N(j,k)\) moment
cancels the pairing \(G_N(i,i)G_N(j,k)\), leaving the two equal
cross-pairing products. Thus no limiting current or point-source
estimate is needed for KQ12.

For each candidate row define
\(V_i^-=\sum_{j\in\Lambda_a\setminus\{i\}}\xi_jG_N(i,j)\), which is independent of
\(\xi_i\). Positivity and the unordered-pair sum imply
\[
 |(\mathsf K^{\rm ov}_{N,B}t_{a,B})_i|
       \le b_a^3\|h\|_\infty(V_i^-)^2,\qquad i\in B.
 \tag{KQ13}
\]
The row mean is uniformly bounded, since
\[
 E_BV_i^-
 \le C a^{2-p}\sum_{|z|\le C_K/a}(1+|z|_\infty)^{-p}
 \le C.
\]
Moreover independence, \(G_N\le1\), and KQ2 show
\[
 \log E_B e^{V_i^-}
 \le E_B V_i^-+
      \sum_{j\ne i}\pi_j
           (e^{G_N(i,j)}-1-G_N(i,j))
 \le C+C a^{2-p}s_2\le C.
 \tag{KQ14}
\]
The inequality \(e^g-1-g\le(e-2)g^2\), \(0\le g\le1\),
is the \(t=1\) instance of SR5. In particular
\(\sup_{a,N,i}E_B(V_i^-)^4<\infty\). Multiplication by the
actual row probability, without adding a second copy of \(\xi_i\),
proves
\[
 E_B\|\mathsf K^{\rm ov}_{N,B}t_{a,B}\|_2^2
 \le Cb_a^6\sum_i\pi_i E_B(V_i^-)^4
 \le Ca^{2p}.
 \tag{KQ15}
\]

For the adjoint and \(S=\{i,j,k\}\), KQ12 instead gives
\[
\begin{split}
 |((\mathsf K^{\rm ov}_{N,B})^T\ell_{a,B})_S|^2
 \le Cb_a^2\big[
    G_N(i,j)^2G_N(i,k)^2
   +G_N(j,i)^2G_N(j,k)^2
   +G_N(k,i)^2G_N(k,j)^2\big].
\end{split}
\tag{KQ16}
\]
Summing the observed unordered triples once, bounding
\(\pi_S\le C a^{6-3p}\), and using KQ2 twice yields
\[
 E_B\|(\mathsf K^{\rm ov}_{N,B})^T\ell_{a,B}\|_2^2
 \le Cb_a^2 a^{6-3p}|\Lambda_a|s_2^2
 \le Ca^{4-2p}.
 \tag{KQ17}
\]
This exponent is kept separately: for \(p>4/3\) it is smaller
than \(p\). In particular KQ17 is not stated as an \(O(a^p)\)
bound throughout the range of this note.

Combining the disjoint and overlapping portions gives the complete
finite comparison
\[
 \boxed{\begin{split}
 E_B\|\mathsf K_{N,B}t_{a,B}-q_{1,a,N}|_B\|_2^2
       &\le Ca^p,\\
 E_B\|\mathsf K_{N,B}^T\ell_{a,B}
                      -q_{3,a,N}|_{\binom B3}\|_2^2
       &\le C(a^p+a^{4-2p}).
 \end{split}}
 \tag{KQ18}
\]
The complete matrix is retained on each left side. Its full
Hilbert–Schmidt norm need not be bounded; NK31 exhibits the actual
overlap obstruction to that stronger assertion. Only its action
on the stated natural-scale fixed trials is used here.

## 4. The exact deterministic mean in cell coordinates

Now specialize to the prescribed finite observation probabilities
\[
 \pi_{a,z}=1-\exp[-\alpha c^2a^{2-p}\rho(az)],
 \quad \alpha,c>0,\quad
 \rho\in C_c^\infty(\mathbb R^2),\quad \rho\ge0.
 \tag{KQ19}
\]
Choose \(K\) with a fixed margin around \(\operatorname{supp}\rho\).
For the half-open cells \(C_{a,z}=a(z+[0,1)^2)\), write
\[
 K_a=\bigcup_{z\in\Lambda_a}C_{a,z},\qquad
 \rho_a(x)=\frac{\pi_{a,z}}{\alpha c^2a^{2-p}}
            \quad(x\in C_{a,z}).
 \tag{KQ20}
\]
Extend \(\rho_a\) by zero outside \(K_a\); all supports stay in
one fixed bounded region. For the rest of the note \(u,h\) are
smooth on neighborhoods of the indicated compact sets, with bounded
first derivatives there. Denote their cell-sampled functions by
\(u_a(x)=u(az)\) and \(h_a(\mathbf y)=h(az_1,az_2,az_3)\).

Define, with the same finite law as KQ5,
\[
 u_{4,a,N}(x_1,x_2,x_3,x_4)
       =c^4a^{-2p}U_{4,N}(z_1,z_2,z_3,z_4),
       \qquad x_j\in C_{a,z_j}.
 \tag{KQ21}
\]
Let \(E_a(x,\mathbf y)\) assert that all four cell labels are
different, and put
\[
\begin{split}
 m_{1,a,N}(x)
 &=\frac{\alpha^3}{6}\int_{K_a^3}
      \mathbf1_{E_a(x,\mathbf y)}
      u_{4,a,N}(x,\mathbf y)h_a(\mathbf y)
                            \prod_{j=1}^3\rho_a(y_j)\,d\mathbf y,\\
 m_{3,a,N}(\mathbf y)
 &=\alpha\int_{K_a}
      \mathbf1_{E_a(x,\mathbf y)}
      u_{4,a,N}(x,\mathbf y)u_a(x)\rho_a(x)\,dx .
\end{split}
\tag{KQ22}
\]
These are cellwise constant functions in their output variables.
For every candidate singleton and every distinct output triple,
direct substitution gives the exact identities
\[
 q_{1,a,N}(i)=b_a m_{1,a,N}(ai),\qquad
 q_{3,a,N}(S)=b_a^3m_{3,a,N}(aS).
 \tag{KQ23}
\]
The two cancellations, before taking the cell sums, are
\[
\begin{split}
 b_a^2\pi_S U_{4,N}(i,S)
       &=\alpha^3a^6 u_{4,a,N}(ai,aS)
                             \prod_{j\in S}\rho_a(aj),\\
 b_a^{-2}\pi_i U_{4,N}(i,S)
       &=\alpha a^2u_{4,a,N}(ai,aS)\rho_a(ai).
\end{split}
\tag{KQ24}
\]
Thus all \(c\) factors cancel. The first integral orders an input
triple and needs \(1/6\); the second sums a singleton and has no
such factor. On repeated output triple cells \(m_{3,a,N}=0\),
and those cells are not observed cubic features.

## 5. Full lattice-kernel quadrature, with a common squared-error rate

Remove the exclusions and sampling only in the deterministic mean:
\[
\begin{split}
 v_{1,a,N}(x)
 &=\frac{\alpha^3}{6}\int_{K_a^3}
       u_{4,a,N}(x,\mathbf y)h(\mathbf y)
                            \prod_{j=1}^3\rho(y_j)\,d\mathbf y,\\
 v_{3,a,N}(\mathbf y)
 &=\alpha\int_{K_a}
       u_{4,a,N}(x,\mathbf y)u(x)\rho(x)\,dx .
\end{split}
\tag{KQ25}
\]
These still use the deterministic original lattice kernel KQ21,
not a continuum kernel selected by an additional convergence claim.
They are constant on the output cells, so their evaluation at \(ai\)
or \(aS\) is defined by those cells, not by an arbitrary
representative of an \(L^2\) equivalence class.

Fix any
\[
                0<\eta_4<2-\frac{4p}{3}.
 \tag{KQ26}
\]
The common cell majorant and four-cycle small-diagonal bound in
NK23–NK24 imply
\[
 \|u_{4,a,N}\|_{L^2(K_a^4)}^2\le C,\qquad
 \|\mathbf1_{E_a^c}u_{4,a,N}\|_{L^2(K_a^4)}^2
                                      \le Ca^{\eta_4}.
 \tag{KQ27}
\]
Here \(E_a^c\) means a repeated cell label among the four labels.
This is a four-variable volume bound. It does not replace the
correct lower-order mask probability of a repeated observed site;
the latter was already handled separately in KQ12–KQ17.

The elementary remainder of the exponential in KQ19 and ordinary
smooth sampling give
\[
\begin{split}
 \|\rho_a-\rho\|_\infty&\le C(a+a^{2-p})\le Ca^{2-p},\\
 \|u_a\rho_a-u\rho\|_{L^2(K_a)}&\le Ca^{2-p},\\
 \left\|h_a\prod_j\rho_a(y_j)
                -h\prod_j\rho(y_j)\right\|_{L^2(K_a^3)}
                                      &\le Ca^{2-p}.
\end{split}
\tag{KQ28}
\]
All relevant functions are uniformly bounded on a fixed region.
Cauchy–Schwarz in the input variables and integration over the
output variables therefore apply KQ27 to the exclusion error and
KQ28 to the sampling error, proving
\[
 \|m_{1,a,N}-v_{1,a,N}\|_{L^2(K_a)}^2+
 \|m_{3,a,N}-v_{3,a,N}\|_{L^2(K_a^3)}^2
       \le C(a^{\eta_4}+a^{4-2p})\le Ca^{\eta_4}.
 \tag{KQ29}
\]
The same argument covers repeated output triple cells, on which
\(m_{3,a,N}\) vanishes.

For cellwise constant deterministic output errors \(e_1,e_3\),
with \(e_3\) symmetric, the coefficient norms have the exact
conversion formulas
\[
\begin{split}
 E_B\sum_{i\in B}|b_a e_1(ai)|^2
     &=\alpha\int_{K_a}\rho_a(x)|e_1(x)|^2\,dx,\\
 E_B\sum_{S\in\binom B3}|b_a^3e_3(aS)|^2
     &=\frac{\alpha^3}{6}\int_{K_a^3}
          \mathbf1_{\{\text{three row labels distinct}\}}
             \prod_{j=1}^3\rho_a(y_j)|e_3(\mathbf y)|^2\,d\mathbf y.
\end{split}
\tag{KQ30}
\]
In the second line \(\pi_Sb_a^6=\alpha^3a^6\prod_{j\in S}\rho_a(aj)\).
This is the output-triple \(1/6\), distinct from the input-triple
\(1/6\) in KQ22.

Combining KQ18, KQ23, KQ29 and KQ30 proves the main conclusion:
\[
 \boxed{\begin{split}
 E_B\|\mathsf K_{N,B}t_{a,B}
                       -b_a v_{1,a,N}|_B\|_2^2
                         &\le Ca^{\eta_4},\\
 E_B\|\mathsf K_{N,B}^T\ell_{a,B}
                  -b_a^3v_{3,a,N}|_{\binom B3}\|_2^2
                         &\le Ca^{\eta_4},
 \qquad 0<\eta_4<2-\frac{4p}{3}.
 \end{split}}
 \tag{KQ31}
\]
Indeed \(\eta_4<p\) and \(\eta_4<4-2p\) for \(1<p<3/2\).
The constants can depend on the fixed window, profile, intensity,
normalization, exponent, power bound and trial norms, but not on the
real mesh, the finite free outer box, or a chosen observed mask.
Expectation in KQ31 is over that original mask.

The constants in the two directions are consistent with the
continuous bilinear normalization, should the kernel limit later
be identified. With plane measure \(\rho(x)\,dx\) and ordered
symmetric triple measure \(\prod_j\rho(y_j)\,d\mathbf y\), the
linear output mass \(\alpha\) times its action coefficient
\(\alpha^3/6\) equals the cubic output mass \(\alpha^3/6\)
times its action coefficient \(\alpha\): both give
\(\alpha^4/6\) multiplying the fourth-cumulant bilinear integral.
No change of source law or observation intensity is made by this
normalization check.

## 6. Volume order, sources and scope

Every displayed finite estimate is uniform in all free outer boxes
containing the fixed rescaled window. At a fixed real mesh the site
set, all possible masks and all matrix sums are finite. Free-volume
convergence of their same-law moments passes KQ18 and KQ31 to the
prescribed infinite free state at that mesh. The deterministic
integrals are finite linear combinations of those moments with cell
weights. Thus no exchange of an infinite matrix inverse with a
volume limit, and no interchange of an infinite conditional
expectation with a continuum integral, is used.

The precise frozen inputs are:

| Source | Statements actually used | Frozen SHA-256 / Git blob |
|---|---|---|
| [normal-ordered-kernel-notes.md](normal-ordered-kernel-notes.md) | NK23–NK24 finite four-cycle envelope, common cell \(L^2\) bound and small diagonal rate; NK27–NK28 normal-order identity, also rederived here | 772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51 / 93dc5cace74b63ef73d407937f148d9cff052f6f |
| [disjoint-triple-fluctuation.md](disjoint-triple-fluctuation.md) | BF3–BF7 finite Bernoulli covariance and unordered intersection count, repeated here for singleton rows | 768d94b5c2ebd0f3d1cabb51e2f2d708cfc30cbdd37dfe3bd56826972a28ec36 / 3aa7e880c9148fdfe112f9d7b8dc88e742b7a7e8 |
| [sparse-row-norm.md](sparse-row-norm.md) | SR4–SR5 row mean and exponential estimate; only its fixed \(t=1\) case, proved here, is needed | 9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67 / 62edd493f4c00dc80d825b5365f7bf39086c29e1 |
| Own work/sparse-plane-linear-observation.md | SL8–SL13 normalization and the exact prescribed mask probabilities; only (P), not (R), is assumed here | 5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19 / 7fc53abfeee95250f5fd8c4670724ccffe7121cc |

The finite current four-point bound underlying NK23 is the original
same-law switching/Lebowitz inequality, reconstructed from finite
switching in the primary [Aizenman–Duminil-Copin paper,
Sections 3.1–3.2](https://arxiv.org/html/1912.07973v4).
Here it is used through the complete frozen NK proof, including its
repeated-label and cell-majorant arguments. No older unproved
rotation or Markov conclusion is an input.

KQ31 supplies the cross-block part of a possible finite-to-continuum
normal-equation argument. Passing from KQ25 to a specified continuous
fourth kernel still requires its strong action convergence on the
same actual law sequence. Off-diagonal locally uniform kernel
convergence, if independently proved for that sequence, combines
with NK's common majorant to give that convergence. Bare weak
moment convergence is not such an input. Even after this additional
identification, the other Gram blocks and the complete optimization
argument must be supplied separately. Nothing here proves a nonzero
fourth amplitude, non-Gaussianity, a complete nonlinear posterior
limit, or microscopic-to-macroscopic boundary sufficiency.


## Publication note

The preceding mathematical text is the reviewed frozen author object with only its opening status changed. Historical scratch paths and hashes identify the inputs used during derivation. The same-batch [continuous Gram](continuous-noisy-cubic-gram.md), [both cross actions](linear-cubic-cross-quadrature.md), [Wick/fourth actions](wick-fourth-action.md) and [trial-score passage](sparse-trial-score-stability.md) retain separate hypotheses and complete reviews. The full microscopic variational synthesis remains a separate result. No original fixed-power existence, strict non-Gaussian amplitude or conformal covariance is asserted here.
