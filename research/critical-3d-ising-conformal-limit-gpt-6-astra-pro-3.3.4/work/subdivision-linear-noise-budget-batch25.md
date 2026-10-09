# A uniform original-law linear noise budget for physical edge subdivisions

Ising 3.3.4; audit_scale, with the coordinator's initiating construction and control-variate contribution; 2026-10-09 UTC. Scratch author manuscript. No independent mathematical review is claimed. No frozen manuscript, repository file, or peer unit is modified.

The proposed use of the genuine subdivision/FK mechanism to defeat a universal original-law linear budget does not work on the Curie--Weiss cores considered here. For every $N\ge4$, $0<\beta\le1$, unit source on a complete core of coupling $K=\beta/N$, and every finite collection of private parallel paths replacing each core edge while preserving that edge's total effective coupling, this note proves
\[
 \boxed{L_{\rm core}\le L_{\rm fine}
       \le(1+8\log N/N)L_{\rm core}.}                 \tag{SN1}
\]
Lengths and individual positive finite path couplings may vary arbitrarily, and the optimal fine observer may use arbitrary signed coefficients on all vertices. In the Gaussian window $\epsilon_N=1-\beta_N=N^{-\alpha}$, $1/3<\alpha<1/2$,
\[
 L_{\rm fine}/\delta_N\longrightarrow1,
 \qquad L_{\rm fine}\longrightarrow0,                \tag{SN2}
\]
uniformly over all such finite subdivisions, including parallel ones. The same asymptotic holds for the supremum of the admissible nonnegative diagonal design quantity $A$. These conclusions concern the original covariance $c_{ij}=G_{ij}^2$, not the marked covariance $B$ or complete nonlinear hidden-sign recovery. They neither establish a general loopy-graph inequality $L_{\rm orig}\le2\delta$ nor contradict the actual nonlinear recovery counterfamily.

## 1. The unchanged source and the exact finite decoration class

Let a finite connected zero-field ferromagnetic core have finite positive couplings $K_e$. For each edge $e=ij$, choose a finite collection of paths with disjoint internal vertices, also disjoint from all other paths and the core. A path $P$ has positive finite edge couplings $J_{P,1},\ldots,J_{P,\ell_P}$, tangents $t_{P,j}\in(0,1)$, and effective tangent and coupling
\[
 T_P=\prod_jt_{P,j},\qquad k_P=\operatorname{atanh}T_P,
 \qquad \sum_{P\text{ over }e}k_P=K_e.              \tag{SN3}
\]
A direct core edge can be kept as a length-one path; multiple direct edges can be combined. There are no other interactions involving internal vertices. This is a genuine finite pair-interaction Ising model.

Summing the internal spins on one path gives an endpoint factor proportional to $1+T_P\sigma_i\sigma_j$. Multiplying these factors gives exactly the original core coupling $K_e$. Thus the entire core spin law, and independently its two-replica product law, are unchanged. Put a nonzero source $w\ge0$ on the core and zero on the new vertices. The source $X=\sum_iw_i\sigma_i$, its independent replica $Y$, variance $C=EX^2$, and deficit $\delta=(3C^2-EX^4)/(2C^2)$ are unchanged for every finite decoration.

Under the two original replicas set $q_v=\sigma_v\tau_v$, $Z=XY/C$, and $d=E(Z\mid q)$. The original allocation covariance and source response are
\[
 c_{uv}=Eq_uq_v=G_{uv}^2,\qquad s_v=EZq_v=h_v^2/C.
 \tag{SN4}
\]
Here $h_v=EX\sigma_v$. All q coordinates have mean zero. Full spin support gives full q support, so each finite covariance matrix is positive definite. For a set of observed vertices $I$,
\[
 L_I=s_I^{\mathsf T}c_I^{-1}s_I
     =\|\operatorname{Proj}_{\operatorname{span}\{q_v:v\in I\}}Z\|_2^2.
 \tag{SN5}
\]
The projection can equivalently act on d. Write $L_{\rm core}$ and $L_{\rm fine}$ for observation of all core and all fine vertices. Formula SN5 is a Hilbert projection in the original law. No source tilt, hidden-bit normalization, or replacement of q by a Gaussian vector is made.

## 2. The exact one-path conditional response

Temporarily suppress the path index. Number a path $0,1,\ldots,\ell$, with endpoints i and j, edge tangents $t_j$, and product $T\in(0,1)$. Put
\[
 l_k=\prod_{a\le k}t_a,\quad r_k=\prod_{a>k}t_a,
 \quad l_kr_k=T,
\]
\[
 a_k=\frac{l_k-Tr_k}{1-T^2},\qquad
 b_k=\frac{r_k-Tl_k}{1-T^2},\qquad d_k=a_kb_k.
 \tag{SN6}
\]
The usual chain product calculation, or direct summation of its two endpoint signs, gives
\[
 E(\sigma_k\mid\sigma_i,\sigma_j)=a_k\sigma_i+b_k\sigma_j.
\]
Consequently, with $R_{ij}=\sigma_i\tau_j+\sigma_j\tau_i$,
\[
 E(q_k\mid\sigma_{\rm core},\tau_{\rm core})
   =a_k^2q_i+b_k^2q_j+d_kR_{ij}.                    \tag{SN7}
\]
In particular a midpoint can carry a cross-endpoint signal. SN7 alone gives no noise bound and does not make the internal q variables independent. The rest of the argument computes the relevant noise uniformly in the number of those variables.

For the next calculation only, take the reference law of two independent *free isolated copies of this same path*. Conditional on their four endpoint spins, their internal law is exactly the conditional law in the decorated graph. The reference is used to compute a conditional noise matrix, not to replace the actual core distribution.

In the reference law the q path is itself a zero-field chain: its root is fair and the independent q edge products have means $\rho_j=t_j^2$. Let $V$ be the covariance of the internal q vector after its linear projection on $q_i,q_j$. Its inverse is the internal block of the precision matrix of the full q chain. For any vector f with endpoint values $f_0=f_\ell=0$,
\[
 f^{\mathsf T}V^{-1}f
   =\sum_{j=1}^{\ell}
      \frac{(f_j-\rho_j f_{j-1})^2}{1-\rho_j^2}.
 \tag{SN8}
\]
One verification is to apply successive linear innovations $q_j-\rho_jq_{j-1}$: their covariances are diagonal with variances $1-\rho_j^2$, and their covariance with the root is zero. This verifies the covariance inverse by finite linear algebra, without assuming the q innovations are Gaussian.

The reference linear projection of $R_{ij}$ on the two endpoint q variables is $2T(q_i+q_j)/(1+T^2)$, because
\[
 E R_{ij}^2=2(1+T^2),\quad E R_{ij}q_i=E R_{ij}q_j=2T,
 \quad Eq_iq_j=T^2.
\]
Its residual variance is therefore
\[
 v=\frac{2(1-T^2)^2}{1+T^2}.                       \tag{SN9}
\]
Let $\mathcal R$ be the *reference mean conditional covariance* of the internal q vector given the four endpoint spins. Projection of SN7 on endpoint q and the law of total covariance give the exact matrix identity
\[
 \mathcal R=V-vdd^{\mathsf T}.                       \tag{SN10}
\]
Indeed the residual conditional mean is d times the residual of $R_{ij}$; all the conditional noise is orthogonal to every endpoint function. Conditional full support makes $\mathcal R$ positive definite whenever there are internal vertices.

## 3. Exact path information and a length-independent bound

Define $Q=d^{\mathsf T}V^{-1}d$. Since $d_0=d_\ell=0$, SN8 applies. From SN6,
\[
 d_k=\frac{T}{(1-T^2)^2}
      [1+T^2-l_k^2-r_k^2].
\]
Writing $S=\sum_j(1-\rho_j)/(1+\rho_j)$, direct substitution into SN8 gives
\[
 \boxed{Q=\frac{T^2}{(1-T^2)^4}
       [(1+T^2)^2S-(1-T^4)].}                       \tag{SN11}
\]
Here is the telescope, to retain the full path dependence. With $b=T/(1-T^2)^2$ and $z_j=r_j^2$,
\[
 d_j-\rho_jd_{j-1}
     =b(1-\rho_j)[1+T^2-(1+\rho_j)z_j].
\]
In the squared energy, the cross sum is
\(\sum_j(1-\rho_j)z_j=1-T^2\), and the last sum is
\(\sum_j(1-\rho_j^2)z_j^2=1-T^4\). Expanding yields SN11. In a length-one path there are no internal variables and SN11 is zero; define its information below to be zero.

The rank-one inverse formula applied to SN10 gives
\[
 \boxed{I_P:=d^{\mathsf T}\mathcal R^{-1}d
              =\frac{Q}{1-vQ}.}                    \tag{SN12}
\]
The denominator is positive by the positive definiteness of $\mathcal R$; the formula is also valid at Q=0. Furthermore
\[
 S=\sum_j\tanh(\log(1/t_j))
       \le\sum_j\log(1/t_j)=\log(1/T).
\]
For $0<T\le1/4$, $(1+T^2)^2/(1-T^2)^4<2$, so
\(Q\le2T^2\log(1/T)\). Since $v\le2$,
\(vQ\le4T^2\log(1/T)\le\tfrac14\log4<1/2\).
Thus
\[
 \boxed{I_P\le4T_P^2\log(1/T_P)\quad(0<T_P\le1/4).}
 \tag{SN13}
\]
This controls the best signed linear combination of all internal positions after endpoint q control variates. It is uniform in path length and nonuniform edge strengths. For equal tangents $T^{1/\ell}$, S tends to $\log(1/T)$ as $\ell\to\infty$; the finite information has a finite limit instead of growing proportionally to the number of vertices.

## 4. Returning to the actual loopy core and every control variate

Let $g_e=G_{\rm core}(i,j)<1$. Since the original core contains at least the effective path coupling $k_P$, $g_e\ge T_P$. For example, delete that coupling and write the nonnegative remaining endpoint correlation as $\gamma$; restoring it gives $(\gamma+T_P)/(1+\gamma T_P)\ge T_P$. Nonnegativity follows from the finite ferromagnetic high-temperature expansion.

The actual one-replica endpoint probability is $(1+g_e\sigma_i\sigma_j)/4$; its free-path reference is $(1+T_P\sigma_i\sigma_j)/4$. For the two replicas their endpoint-law density ratio is bounded below by
\[
 \lambda_P=\left(\frac{1-g_e}{1-T_P}\right)^2>0.
 \tag{SN14}
\]
The conditional internal laws agree exactly. Therefore every internal coefficient vector b satisfies
\[
 E_{\rm actual}\operatorname{Var}
       (b\cdot q_{P,\rm int}\mid\sigma_{\rm core},\tau_{\rm core})
       \ge\lambda_P b^{\mathsf T}\mathcal R_Pb.
 \tag{SN15}
\]
This compares conditional variances, which are nonnegative for each endpoint assignment. It does not compare the two full q covariance matrices by an unjustified entrywise-to-operator step.

Let $Z_0=Z-\operatorname{Proj}_{\rm core\ q}Z$, and set
\[
 \eta_e=E(Z_0 R_{ij}).
\]
For any internal coordinate, SN7 and orthogonality to core q give $E Z_0q_{P,k}=\eta_e d_{P,k}$. For a linear combination of all internal coordinates, subtract its entire linear projection on all core q. Its norm squared is at least its mean conditional variance given the two core spin configurations. Different paths are independent given those configurations, hence this conditional variance is the sum of the path conditional variances. SN15 then bounds it below by the positive block form $\sum_P\lambda_P b_P^{\mathsf T}\mathcal R_Pb_P$.

Apply block Cauchy--Schwarz in this form to its covariance with $Z_0$. The orthogonal decomposition of the enlarged linear observation space gives
\[
 \boxed{L_{\rm core}\le L_{\rm fine}
 \le L_{\rm core}+\sum_{e}\sum_{P\text{ over }e}
                         \frac{\eta_e^2 I_P}{\lambda_P}.}
 \tag{SN16}
\]
Every core control variate and every signed internal coefficient is covered. No symmetry of the decorated graph was used. The inequality is for the actual original spin-product law of that graph.

## 5. Exact Curie--Weiss substitution and arbitrary parallel paths

Take the complete N-vertex core with $K_e=K=\beta/N$ and unit source. Its off-diagonal two-point value g and source response satisfy
\[
 C=N+N(N-1)g,\qquad h_i=C/N,\qquad s_i=C/N^2=:s,
 \qquad D=1+(N-1)g^2.
\]
The core covariance has diagonal one and off-diagonal $g^2$. Consequently
\[
 L_{\rm core}=\frac{Ns^2}{D}=\frac{C^2}{N^3D},
 \qquad \operatorname{Proj}_{\rm core\ q}Z=\frac{s}{D}\sum_iq_i.
 \tag{SN17}
\]
For an edge ij, replica independence gives
\[
 EZR_{ij}=2s,\qquad
 E\left[(\sum_kq_k)R_{ij}\right]=2[2g+(N-2)g^2].
\]
Thus the exact residual response is
\[
 \eta_e=\frac{2s(1-g)^2}{D}.                        \tag{SN18}
\]
This is where subtracting the core controls is accounted for. Combining SN14--SN18 and $(1-T_P)^2\le1$ gives
\[
 \frac{L_{\rm fine}-L_{\rm core}}{L_{\rm core}}
 \le\frac{4(1-g)^2}{ND}\sum_{e,P}I_P
 \le\frac4N\sum_{e,P}I_P.                         \tag{SN19}
\]

For $N\ge4$, $0<\beta\le1$, each $k_P\le K\le1/4$. The function $x^2\log(1/x)$ is increasing on $(0,1/4]$, so SN13 and $T_P=\tanh k_P\le k_P$ imply
\[
 I_P\le4k_P^2\log(1/k_P).
\]
Because $x\log(1/x)$ is increasing on $(0,1/4]$, splitting the effective coupling obeys
\[
 \sum_{P\text{ over }e} k_P^2\log(1/k_P)
 \le\sum_P k_P[K\log(1/K)]=K^2\log(1/K).
 \tag{SN20}
\]
There are $N(N-1)/2$ core edges. Therefore SN19 yields the sharper finite bound
\[
 1\le\frac{L_{\rm fine}}{L_{\rm core}}
 \le1+8(N-1)\frac{\beta^2}{N^2}\log(N/\beta)
 \le1+8\frac{\log N}{N}.                          \tag{SN21}
\]
For the last step, $\beta^2\log(N/\beta)\le\log N$ on $0<\beta\le1$, $N\ge4$, by differentiation. This proves SN1 for arbitrarily many finite parallel paths, including unequal ones, and for arbitrarily large finite path lengths. Increasing the number of paths does not supply independent signals of unchanged strength: SN20 is the exact constraint caused by preserving the core coupling.

## 6. The original deficit, including the Gaussian triangular window

At each fixed $0<\beta<1$, SF14 proves
$C\sim N/(1-\beta)$ and $\delta\sim1/[N(1-\beta)^2]$.
Then g is $O_\beta(N^{-1})$, D tends to one, and SN17--SN21 immediately give $L_{\rm fine}/\delta\to1$, uniformly over the specified decorations.

The following argument also proves the needed uniform rate when $\beta\uparrow1$; it does not apply SF's fixed-beta remainder outside its stated scope. Put $\epsilon=1-\beta$, assume $1/2\le\beta<1$ and $N\epsilon^2\to\infty$, and append the usual conditional Gaussian
\[
 x\mid X\sim N(\beta X/N,\beta/N),\qquad
 z=\sqrt{N\epsilon/\beta}\,x.
\]
The exact density of z is proportional to $e^{-z^2/2}e^{R(z)}$, where
\[
 R(z)=N\left[\log\cosh\!\left(\sqrt{\frac{\beta}{N\epsilon}}z\right)
               -\frac{\beta z^2}{2N\epsilon}\right]\le0.
\]
Let $a=\beta^2/(N\epsilon^2)\to0$. On $|z|\le a^{-1/12}$, the Taylor expansion gives
\[
 R(z)=-az^4/12+O(a^2|z|^6),
\]
uniformly in the stated parameter range, since the sixth-order coefficient is $\beta^3/(N^2\epsilon^3)\le a^2$. The argument of log cosh tends uniformly to zero on this interval. Exponentiation has integrated error $O(a^2)$ against each fixed polynomial times $e^{-z^2/2}$: on the interval use $O(a^2(|z|^6+|z|^8))$, and outside it use $e^{R}\le1$ and Gaussian tails also for the polynomial approximant. Normalizing the moments gives
\[
 Ez^2=1-a+O(a^2),\qquad Ez^4=3-8a+O(a^2),
 \qquad\kappa_4(z)=-2a+O(a^2).                    \tag{SN22}
\]
All O constants here can be chosen independent of $N,\epsilon,\beta$ once a is small and $1/2\le\beta<1$. This is an integrated moment expansion, not a global pointwise approximation of the density.

The original conditional Gaussian construction also gives
\[
 z=\sqrt{\beta\epsilon/N}\,X+\sqrt\epsilon\,Z_0',
\]
with $Z_0'$ an independent standard Gaussian. Thus, using $1-\epsilon=\beta$,
\[
 C=\frac N\epsilon[1+O(a)],\qquad
 3C^2-EX^4=\frac{2N}{\epsilon^4}[1+O(a)],
 \qquad \delta=\frac1{N\epsilon^2}[1+O(a)].        \tag{SN23}
\]
Here the second statement follows by transferring the fourth cumulant in SN22, not by subtracting two relative $o(1)$ moment approximations. Also
$g=O((N\epsilon)^{-1})$, so $D=1+O((N\epsilon^2)^{-1})=1+O(a)$, because $\beta\ge1/2$. Hence
\[
 L_{\rm core}=\frac1{N\epsilon^2}[1+O(a)],\qquad
 \frac{L_{\rm fine}}\delta=1+O(a+\log N/N).         \tag{SN24}
\]
The error is uniform over all finite decorations in SN3. In particular it applies to the prior physical nonlinear-recovery window $\epsilon=N^{-\alpha}$, $1/3<\alpha<1/2$. It actually needs only $N\epsilon^2\to\infty$ and the parameter range above. This proves SN2 and rules out both a positive limiting original linear gain and an unbounded $L_{\rm fine}/\delta$ from that particular subdivision construction.

## 7. The nonnegative diagonal design is distinct, but also controlled here

For an observation set I and nonnegative strengths u, preserve the exact admissibility condition
$D_uc_ID_u\preceq I$, and put $A=\sum_i u_i^2s_i^2$.
Equality of the singular-value squares of $D_uc_I^{1/2}$ and its transpose implies $c_I^{1/2}D_u^2c_I^{1/2}\preceq I$, hence $D_u^2\preceq c_I^{-1}$. Thus
\[
 A\le L_I\le L_{\rm fine}.                         \tag{SN25}
\]
This is one inequality, not an identification of the two optimizations. Let $A_*$ be the supremum over all such fine-vertex diagonal designs. Observing just the core and taking $u_i^2=1/D$ is admissible, since the largest core covariance eigenvalue is D. This design attains $A=Ns^2/D=L_{\rm core}$. Therefore in this particular decoration class
\[
 L_{\rm core}\le A_*\le L_{\rm fine},\qquad
 A_*/\delta\longrightarrow1                      \tag{SN26}
\]
in either asymptotic regime above. In particular A also tends to zero. The conclusion is obtained from separate lower and upper bounds, not from claiming that the signed inverse-covariance optimizer is an admissible diagonal design on an arbitrary graph.

The source in the theorem is zero on internal vertices, as in SF. At each fixed finite graph, the moments, response and inverse covariance depend continuously on the source weights and the covariance is fixed. One may choose sufficiently small strictly positive internal source weights along a sequence to preserve SN2 and SN26 up to a vanishing relative error. This is only an existence of small perturbations. SN21 is not asserted unchanged for arbitrary additional positive source weights.

## 8. What this settles, and the remaining actual-model question

SF's physical subdivision preserves the core law and recovers nonlinear FK information. Its common-mode variance counterexample remains valid. The later complete q-only recovery construction can still have $\Theta\to1/2$ and $\delta\to0$ on these graphs. SN24 shows that the same zero-internal-source family has vanishing original-law deterministic linear gain, asymptotically equal to its original deficit. These are different observation functionals, and the marked linear covariance B has not been analyzed by the present argument.

The proposed subtraction of core q terms is fully allowed in SN16. It exposes a cross-endpoint signal but also leaves a conditional path noise budget. Long paths have finite total linear information at fixed effective tangent, of order $T^2\log(1/T)$ for small T. Parallel paths cannot circumvent the total-effective-coupling constraint. Thus this route supplies an obstruction to the proposed *counterexample mechanism*, not a counterexample to the general linear budget.

Nothing here proves the forest constant 2 on arbitrary graphs with cycles, pays the actual critical NS transverse occupation, or yields a positive critical fourth amplitude. The models and the general finite comparison SN16 permit other core laws, but estimating its edge responses $\eta_e$, endpoint density factors $\lambda_P$, and the core gain on the actual cubic graph is a separate problem. SN24 uses full permutation symmetry of the source-bearing core only in its exact core computations. No pure power, critical exponent, selected tangent limit, or critical cubic applicability is assumed.

## 9. Source identities, actual reading and development boundary

Fresh full reads in this branch:

* Peer 3.3.3 SF main, `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/subdivision-fk-even-mode-counterexample.md`, at fixed ref `08c9a2bfb9d68af4985323a87780c2e4225a1098`: cached `batch22-sf-source/SF.md`, 18,935 bytes, blob `1dd4bd7c9ec30095da6f857bcedc54064ed7a26a`, SHA256 `eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b`. Full SF1--21 and the complete scope/execution prose were read. The core-law preservation and fixed-beta source asymptotics are credited inputs, also reconstructed at their needed scope above.
* Its complete review, same fixed ref and peer unit, `work/review-subdivision-fk-even-mode-counterexample.md`: cached `batch22-sf-source/SF-review.md`, 25,483 bytes, blob `06d7e062cfb6d544105f38871b00838f8bbbc47c`, SHA256 `0778940132f234e43e1d573d5c443d8867df78afb24c3e893f482ad51617014e`. Full read; no reproduction of its checker or new ancestor FI audit is claimed.
* Own scratch forest candidate `next-batch-tree-allocation-linear-budget-v2.md`, 15,817 bytes, blob `197df823834990cc90d20703f63bbbeaee7a9a03`, SHA256 `025ed3928d2f0cbad3a8b99aa973af5df619c8e51403bbc2119f2747a7a8c6c5`: full read. It motivates the question and supplies the unchanged definitions. Its tree fourth-deficit proof is not a premise for SN6--24. The coordinator subsequently reported a parallel peer 3.3.6 forest manuscript with the same or stronger conclusion; that newer manuscript was not read here, and no priority judgment or theorem adoption is made from the coordinator's summary.

Own earlier `next22-curie-weiss-giant-recovery.md`, blob `4ba545ce332d4774e0698ea3f46196afb2680112`, SHA256 `77d3c579c3fce6b6bcf31b3203ad02caa35f2da300542c1305232f52e410402a`, was freshly read only through line 180, including its definitions, G7--12 Gaussian-window argument and the opening largest-component section. The remainder and its existing review were not freshly reread. Its `next22-giant-recovery-post-freeze-scope.md` attribution supplement, blob `77096583f9dc491cddca41619163ed597c0caaf1`, SHA256 `0f6009813cf04e98259d2db6b13005869d16ab6dd8d7b42647d368237b38b87c`, is a retained prior read, not a fresh full read in this branch. Its correction stands: peer 3.3.7 independently published the same Curie--Weiss Gaussian window and ordinary giant mechanism earlier; neither the window nor those earlier mechanisms are claimed new here. The current integrated quartic remainder and original linear path budget are proved directly above.

The coordinator proposed testing whether strong path subdivisions plus core control variates could linearly recover the source product, and supplied the conditional-mean outline. That is a formation contribution. Audit_scale derived the conditional-noise rank-one identity, exact precision energy, general finite comparison, uniform parallel-path bound, and the cumulant-rate application, then reported these author results to the coordinator. Those exchanges do not count as independent review. No claim of global literature priority is made.

No mathematical program, symbolic algebra, simulation, parameter screen, or old checker was run in this branch. Hash computations only checked artifact identities. All displayed identities and estimates were derived analytically. The files cited above remain unchanged. This manuscript awaits a complete nonauthor review before adoption.
