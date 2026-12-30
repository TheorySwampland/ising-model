# A genuine one-query response floor and logarithmic localization

Unit Ising 3.3.8, batch 21. Author: /root/linear_response.
Date: 2026-10-12 UTC. Status: completed author manuscript;
independent nonauthor review pending.
The original non-Gaussian conformal-limit problem remains open.

The original two-source history law assigns a computable positive
weight to a particular one-query history at each starting vertex.
Combining that exact weight with a one-edge outside-law covariance
gives a strict lower bound for the original averaged outside response.
For the unchanged variance-normalized Gaussian source, it yields
\[
 \mathcal R_N\ge c_0\,\frac{N^3}{A_N^4}
                  \ge c_*N^{-7}>0,\qquad N\ge4\text{ real}.
\]
The constants are independent of the actual history and of the
independent outside-scan seed. This decaying lower bound makes the
full response-weighted law well-defined at every such scale and pays
the first PT variance cutoff relatively with a logarithmic threshold.
The RT cumulative-response cutoff then retains any prescribed
relative fraction with an explicit pathwise response cap.

The lower bound comes from actual atoms of the original history
prior. It does not supply a positive macroscopic lower limit,
a fixed threshold independent of scale, or a solution of the
original field/conformal problem.

## 1. Original laws and the first eligible neighbor

Use the original free zero-field nearest-neighbor critical Ising
state on \(\mathbb Z^3\), with spin law \(\mu_c\), unweighted FK
law \(\varphi_c\), and
\[
 \beta=\beta_c,\qquad t=\tanh\beta\in(0,1),\qquad
 p=1-e^{-2\beta},\qquad t=\frac p{2-p}.
 \tag{OF1}
\]
First let \(w\ge0\) be a nonzero summable source, fixed before any
history or FK observation, and put
\[
 X=\sum_xw_x\sigma_x,\quad V=\mu_cX^2>0,\quad
 G(x,y)=\mu_c(\sigma_x\sigma_y),\quad W=\sum_xw_x<\infty.
 \tag{OF2}
\]
The original proper source-pair/history prior is exactly
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}V\,\pi_{x\to y}(h).
 \tag{OF3}
\]
Here \(\pi\) is the rooted two-source parity exploration of SP1--SP6:
at the active vertex, query previously unqueried edges in the
original fixed directed-neighbor order until an odd bit is found,
retain every queried edge including every zero query, follow that
odd edge, and stop immediately on reaching the other source.
The diagonal pair has its one empty history. Proper completion at
this exact critical point is the existing SP/HC input. Thus the
sum of OF3 is \(V/V=1\), with no history-length moment assumed.

For each \(x\), let \(y(x)\) be the first eligible neighbor of \(x\)
in this original order at the empty prefix. All six nearest-neighbor
edges are then unqueried. Set \(e_x=\{x,y(x)\}\), and let \(h_x\)
be the history with this one query, its bit equal to one.
For the pair \((x,y(x))\), this query reaches the other source and
ends the original rule. It therefore has \(K_{h_x}=\{e_x\}\).
The definition of \(y(x)\) is essential: an arbitrarily chosen
neighbor need not yield a one-query history in the given rule.
No change of that rule or deletion of preceding zero queries is made.

Different \(x\)'s give distinct ordered source/history records in
OF3, even if two records happen to delete the same undirected edge.
Consequently their probabilities can be summed as disjoint atoms.
The order need not be translation invariant for the bounds below.

## 2. The exact probability of that one-query history

We first verify the weight in a finite free graph containing \(e_x\).
For an edge set \(F\), write
\[
 Z_A(F)=\sum_{\substack{\eta\subset F\\\partial\eta=A}}t^{|\eta|},
 \qquad
 g_e=G^{\{e\}}(u,v)
       =\frac{Z_{\{u,v\}}(E\setminus\{e\})}
              {Z_\varnothing(E\setminus\{e\})},
 \quad e=\{u,v\}.
 \tag{OF4}
\]
The event \(h_x\) is exactly that the first queried bit is odd.
Removing that occupied edge from a parity configuration with sources
\(\{x,y(x)\}\) leaves an even configuration on its complement.
Conversely, adjoining \(e_x\) to any such even configuration produces
this one-query terminal history. Hence SP3, or this bijection, gives
\[
 \pi_{x\to y(x)}(h_x)
  =\frac{tZ_\varnothing(E\setminus\{e_x\})}
          {Z_{\{x,y(x)\}}(E)}.
 \tag{OF5}
\]
There is no zero query in this specific history and no omitted
factor for one. Splitting an even configuration according to its
bit on \(e\) also gives the exact partition identity
\[
 Z_\varnothing(E)
  =Z_\varnothing(E\setminus\{e\})(1+t g_e).
 \tag{OF6}
\]
Multiplying OF5 by the original source-pair weight in OF3 cancels
its two-point denominator. Thus
\[
 \boxed{
 \nu(x,y(x),h_x)
   =\frac{t\,w_xw_{y(x)}}{V(1+t g_{e_x})}
   \ge\frac{t}{1+t}\frac{w_xw_{y(x)}}V .}
 \tag{OF7}
\]
The factor \(V\) is the original variance, not a deleted or
history-conditioned normalizer.

The same identity holds in the stated infinite critical law.
One may pass the finite identity at fixed \(x,e_x\) using the
actual free-box correlations and the fixed-history SP5 formula.
Equivalently, that formula gives
\(\pi(h_x)=t\cosh\beta\,\mu_c(e^{-\beta\sigma_x\sigma_{y(x)}})/G(x,y(x))\).
The exact one-edge spin tilt from the freshly deleted free state is
\[
 d\mu_c
   =\frac{e^{\beta\sigma_u\sigma_v}}
          {\cosh\beta(1+t g_e)}\,d\mu_c^{\{e\}},
\]
so this expectation is \(1/[\cosh\beta(1+t g_e)]\).
It gives OF7 directly in the infinite state. This use requires only
a fixed finite edge deletion; it does not average any growing
likelihood-ratio bound or exchange a moving history with a box limit.

## 3. A positive outside response after deleting that edge

For any finite \(K\), let \(\varphi_c^K\) be the fresh FK law with
those edges deleted, and let \(\psi_K\) be the outside marginal of
the original FK sample with the \(K\)-edges clipped. On its outside
configuration put
\[
 S^K(\omega)
  =\sum_{a,b}w_aw_b{\bf1}_{\{a\leftrightarrow b\text{ in }E\setminus K\}},
 \qquad
 R_K=E_{\psi_K}S^K-E_{\varphi_c^K}S^K\ge0 .
 \tag{OF8}
\]
Both expectations use precisely the models of MH4--MH7 and PT3--PT4.
The nonnegative source gives \(0\le S^K\le W^2\).
The original averaged outside response is
\[
 \mathcal R=E_\nu R_{K_h},\qquad 0\le\mathcal R\le V .
 \tag{OF9}
\]
Inside an expectation over \(\nu\), \(h\) includes its ordered
source pair as well as its parity-query record.
The inequalities in OF8--OF9 are the retained FK comparison and
variance-loss decomposition. They do not identify the clipped
outside law with the freshly deleted law.

For \(K=\{e\}\), \(e=\{u,v\}\), write
\(I_e={\bf1}_{\{u\leftrightarrow v\}}\) in the deleted graph and
\(g_e=E_{\varphi_c^{\{e\}}}I_e\).
The exact MH one-edge density reduces to
\[
 D_e=1+tI_e,\qquad
 \frac{d\psi_{\{e\}}}{d\varphi_c^{\{e\}}}
    =\frac{1+tI_e}{1+t g_e},\qquad
 R_{\{e\}}=\frac{t}{1+t g_e}
        \operatorname{Cov}_{\varphi_c^{\{e\}}}(S^{\{e\}},I_e).
 \tag{OF10}
\]
To see the density directly, color deleted FK clusters by independent
symmetric spins and restore the edge spin factor
\(1+t\sigma_u\sigma_v\). Its conditional cluster-color average
is \(1+tI_e\); its total average is \(1+t g_e\).
This is a single fixed edge restoration, not an additional sampling
law for the source history.

FK association makes the covariance of each increasing connection
indicator with \(I_e\) nonnegative. In the absolutely convergent
ordered source sum for \(S^{\{e\}}\), keep just the two terms
\((a,b)=(u,v),(v,u)\). Each of their indicators is \(I_e\).
It follows that
\[
 \operatorname{Cov}_{\varphi_c^{\{e\}}}(S^{\{e\}},I_e)
       \ge2w_uw_v\,g_e(1-g_e).
 \tag{OF11}
\]
For clarity, this use of association can first be made with a finite
source support containing \(u,v\). Restoring the summable source
changes a quadratic mass by at most \(2W\) times its omitted mass,
so the covariance converges and the same inequality follows.

The deleted cubic graph contains a three-edge plaquette detour
joining \(u\) to \(v\). Each retained FK edge has conditional open
probability at least \(t\); conditioning only finitely many other
bits preserves that lower bound by conditional expectation.
Opening the three detour edges therefore has probability at least
\(t^3\). On the other hand, close the five remaining edges incident
to \(u\). Every conditional closed probability is at least \(1-p\),
and this event isolates \(u\) in the deleted graph. Consequently
\[
 g_e\ge t^3,\qquad 1-g_e\ge(1-p)^5,\qquad
 \boxed{
 R_{\{e\}}\ge
      \frac{2t^4(1-p)^5}{1+t}\,w_uw_v .}
 \tag{OF12}
\]
These finite-energy estimates hold uniformly in finite free boxes
containing the specified local edges and in their genuine infinite
limits. No event specifying all edges of a long history is used.
The two bounds for \(g_e\) and \(1-g_e\) are separate inequalities
for the same number and may therefore be multiplied.

Retain in OF9 exactly the disjoint atoms from OF7. All omitted
history responses are nonnegative. Combining OF7 and OF12 proves
the original-history lower bound
\[
 \boxed{
 \mathcal R\ge\frac{c_\beta}{V}
           \sum_x(w_xw_{y(x)})^2,\qquad
 c_\beta=\frac{2t^5(1-p)^5}{(1+t)^2}>0 .}
 \tag{OF13}
\]
Tonelli justifies this countable sum. In particular the right side
is positive whenever one of these prescribed neighboring pairs
has two positive source weights. Formula OF7 pays its actual
history probability; a deterministic deleted graph alone would
not give OF13.

## 4. The unchanged Gaussian source at every real scale

Use exactly the source and normalizer already fixed in NI55 and
PB25, for every real \(N\ge4\):
\[
 g_N(x)=e^{-|x|^2/N^2},\qquad
 A_N^2=\mu_c\left(\sum_xg_N(x)\sigma_x\right)^2,\qquad
 w_N(x)=g_N(x)/A_N,\qquad V_N=1 .
 \tag{OF14}
\]
No source is chosen after a history or an FK observation.
Restrict the sum in OF13 to \(|x_i|\le N/4\), \(i=1,2,3\).
Its number of lattice points is
\[
 (2\lfloor N/4\rfloor+1)^3\ge N^3/64.
 \tag{OF15}
\]
Indeed \(2\lfloor N/4\rfloor+1\ge N/2-1\ge N/4\) for \(N\ge4\).
For any such \(x\), its prescribed neighbor satisfies
\[
 |x|^2\le3N^2/16,\qquad
 |y(x)|^2\le2|x|^2+2\le N^2/2,
\]
where \(2\le N^2/8\) was used. Therefore
\((g_N(x)g_N(y(x)))^2\ge e^{-11/8}\), and OF13 proves
\[
 \boxed{\mathcal R_N\ge
       \frac{c_\beta e^{-11/8}}{64}\frac{N^3}{A_N^4}.}
 \tag{OF16}
\]
Neither this count nor its constants require \(N\) to be an integer.

We state the upper spectral input in its full adopted form. PB26,
with its cited HC ancestry, represents the complete actual critical
covariance by a density on the Brillouin cube:
\[
 G_c(z)=\int_{[-\pi,\pi]^3}e^{ik\cdot z}\rho_c(k)\,dm(k),\qquad
 0\le\rho_c(k)\le\frac{C_{\rm IR}}{\mathcal E(k)}\quad\text{a.e.},
 \quad
 \mathcal E(k)=2\sum_{\ell=1}^3(1-\cos k_\ell),\quad
 dm=(2\pi)^{-3}dk .
 \tag{OF17}
\]
There is no unrepresented atom at \(k=0\). The critical passage and
this full-density assertion are retained source inputs, not a new
infrared theorem proved here. An estimate only away from \(k=0\)
would not suffice for the following step.

Poisson summation gives
\[
 \widehat g_N(k)=\pi^{3/2}N^3
       \sum_{\ell\in\mathbb Z^3}e^{-N^2|k+2\pi\ell|^2/4}
       \le C_GN^3e^{-N^2|k|^2/8},
 \quad
 C_G=\pi^{3/2}\sum_{\ell\in\mathbb Z^3}e^{-2\pi^2|\ell|^2}<\infty .
 \tag{OF18}
\]
For completeness, on the cube each coordinate of \(k+2\pi\ell\)
has absolute value at least both \(|k_i|\) and \(\pi|\ell_i|\).
Its square is at least half the sum of their squares.
Thus \(|k+2\pi\ell|^2\ge(|k|^2+\pi^2|\ell|^2)/2\); \(N\ge4\)
then proves the displayed constant in OF18.
Also \(\mathcal E(k)\ge4|k|^2/\pi^2\). Absolute summability of
the source and OF17 give
\[
 \begin{split}
 A_N^2
  &=\int|\widehat g_N(k)|^2\rho_c(k)\,dm(k)\\
  &\le\frac{C_{\rm IR}C_G^2\pi^2}{4(2\pi)^3}N^6
       \int_{\mathbb R^3}\frac{e^{-N^2|k|^2/4}}{|k|^2}\,dk
   =\frac{\sqrt\pi}{8}C_{\rm IR}C_G^2N^5
   \le C_A N^5 ,
 \end{split}
 \quad
 C_A=\max\left\{1,\frac{\sqrt\pi}{8}C_{\rm IR}C_G^2\right\}.
 \tag{OF19}
\]
The radial integral equals \(4\pi^{3/2}/N\). This is the familiar
Gaussian upper estimate already recorded in NI56; no pointwise
decay estimate for \(G_c(z)\) is inferred from OF17.

Combining OF16 and OF19, define once and for all
\[
 c_*=\min\left\{1,\frac{c_\beta e^{-11/8}}{64C_A^2}\right\}>0.
 \qquad
 \boxed{c_*N^{-7}\le\mathcal R_N\le1,\quad N\ge4\text{ real}.}
 \tag{OF20}
\]
The normalization \(A_N\) is the original scalar research
normalizer. No asymptotic pure power or nonzero constant amplitude
for that normalizer is established.

## 5. First variance cutoff with its actual relative error

Fix such an \(N\), draw \(h\) under the full original \(\nu_N\),
draw an independent allowed scan seed \(\theta\) with law \(\rho\),
and draw a fresh independent original FK sample \(\omega\).
The base law throughout is
\(\mathbb P_N=\nu_N\otimes\rho\otimes\varphi_c\).
For each fixed \(h,\theta\), use the predictable fair outside scan
of PT/RT. Its first \(j\) observed edge labels and bits generate
\(\mathscr F_j\); \(S\) is the full original cluster-square source
mass with \(E_{\varphi_c}S=1\). Write the actual predictable response
and upper conditional variance as
\[
 q_j=\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j\ge0,\qquad
 B_j=E_{\varphi_c}[S\mid\mathscr F_j],\qquad T=\sum_{j\ge0}q_j .
 \tag{OF21}
\]
The upper and freshly \(K_h\)-deleted lower models in \(G_j^\pm,d_j\)
share that same realized prefix, exactly as in PT10.
PT13 gives the inclusive future estimate
\(E[\sum_{k\ge j}q_k\mid\mathscr F_j]\le B_j\).
Also \(E_{\varphi_c}T=R_{K_h}\) and \(E_{\mathbb P_N}T=\mathcal R_N\).
Thus \(T<\infty\) almost surely under the original product law.

For a deterministic \(R\ge1\), put
\[
 \tau_R=\inf\{j:B_j>R\},\quad
 a_j=q_j{\bf1}_{\{j<\tau_R\}},\quad
 T_R=\sum_j a_j,\quad \mathcal R_{N,R}=E_{\mathbb P_N}T_R .
 \tag{OF22}
\]
PT19 and PT25, including their independent seed average, prove
\[
 0\le\mathcal R_N-\mathcal R_{N,R}\le\eta(R),\qquad
 \eta(R)=\min\{1,\sqrt2(R+4)e^{-R/4}\}.
 \tag{OF23}
\]
All constants are independent of the fixed history. The query that
creates the first excessive-variance prefix is retained.

The new floor OF20 now pays the denominator in the actual first
relative loss:
\[
 e_{N,R}:=\frac{\mathcal R_N-\mathcal R_{N,R}}{\mathcal R_N}
 \le\min\left\{1,\frac{\sqrt2}{c_*}N^7(R+4)e^{-R/4}\right\}.
 \tag{OF24}
\]
In particular, for every fixed \(C>28\), taking exactly \(R=C\log N\)
gives, for all real \(N\ge4\),
\[
 e_{N,C\log N}\le
 \min\left\{1,\frac{\sqrt2}{c_*}(C\log N+4)N^{7-C/4}\right\}
 \longrightarrow0 .
 \tag{OF25}
\]
This is a bound for the actual relative error; it is not an asserted
asymptotic equality or a scale-independent variance threshold.

There is also a completely explicit bound at every scale.
For \(R\ge0\), elementary maximization gives
\((R+4)e^{-R/8}\le8\). For \(0<\alpha<1\), choose
\[
 R_N(\alpha)
   =8\log\left(\frac{8\sqrt2\,N^7}{\alpha c_*}\right)
   =56\log N+8\log\left(\frac{8\sqrt2}{\alpha c_*}\right)>1 .
 \tag{OF26}
\]
Then \(\eta(R_N(\alpha))\le\alpha c_*N^{-7}\le\alpha\mathcal R_N\).
It follows that
\[
 \mathcal R_{N,R_N(\alpha)}
       \ge(1-\alpha)\mathcal R_N
       \ge(1-\alpha)c_*N^{-7}>0 .
 \tag{OF27}
\]
The threshold is deterministic at each original scale and is fixed
before all history, seed and FK samples.

## 6. Exact marked laws and the second predictable cutoff

The positivity in OF20 defines the full marked-stage response law
on \((h,\theta,\omega,J)\), \(J\in\{0,1,\ldots\}\):
\[
 d\widehat{\mathbb P}_N(h,\theta,\omega,\{j\})
       =\frac{q_j(h,\theta,\omega)}{\mathcal R_N}
                  \nu_N(dh)\rho(d\theta)\varphi_c(d\omega).
 \tag{OF28}
\]
Tonelli and \(E_{\mathbb P_N}T=\mathcal R_N\) give total mass one.
Its sample marginal has density \(T/\mathcal R_N\).
Its history marginal has density \(R_{K_h}/\mathcal R_N\) against
the original \(\nu_N\); the full mean for each \(h\) is independent
of the fair scan seed.

When \(\mathcal R_{N,R}>0\), let \(\widehat{\mathbb P}_{N,R}\)
have the same definition with \(a_j,\mathcal R_{N,R}\).
Let \(A_R=\{J<\tau_R\}\) be an event in this marked space. Directly
from their densities,
\[
 \widehat{\mathbb P}_N(A_R)=\frac{\mathcal R_{N,R}}{\mathcal R_N},
 \qquad
 \widehat{\mathbb P}_{N,R}
       =\widehat{\mathbb P}_N(\,\cdot\mid A_R),\qquad
 \|\widehat{\mathbb P}_{N,R}-\widehat{\mathbb P}_N\|_{\rm TV}
       =e_{N,R}.
 \tag{OF29}
\]
Here total variation means \(\sup_E|P(E)-Q(E)|\).
For any probability \(P\) and event \(A\) of probability \(a>0\),
the density \({\bf1}_A/a\) shows
\(\|P(\cdot\mid A)-P\|_{\rm TV}=1-a\); this proves the last equality.

We adopt the stronger stopped moment estimate RT13--RT19, whose
first moment is the actual one:
\[
 E_{\mathbb P_N}T_R^n
       \le n!R^{n-1}\mathcal R_{N,R},\qquad n\ge1.
 \tag{OF30}
\]
It uses \(0\le a_j\le R\) and the stopped inclusive conditional
future bound, and survives averaging over the original history and
seed without replacing its first-moment factor.
For \(0\le\lambda<1\), positive power-series summation in OF30 gives
\[
 \begin{split}
 E_{\widehat{\mathbb P}_{N,R}}e^{\lambda T_R/R}
 &=\frac{E_{\mathbb P_N}[T_Re^{\lambda T_R/R}]}
          {\mathcal R_{N,R}}\\
 &\le\sum_{n\ge0}
       \frac{\lambda^n(n+1)!R^n\mathcal R_{N,R}}
            {n!R^n\mathcal R_{N,R}}
   =(1-\lambda)^{-2}.
 \end{split}
 \tag{OF31}
\]
Consequently
\[
 \frac{E_{\mathbb P_N}[T_R{\bf1}_{\{T_R>uR\}}]}
            {\mathcal R_{N,R}}
       \le\min\{1,4e^{-u/2}\},\qquad u\ge0.
 \tag{OF32}
\]
The denominator cancellation uses the same actual averaged response
on both sides of OF30, however small its positive value is.

Define the second stopping time from the past retained response:
\[
 P_j^R=\sum_{i<j}a_i,\quad
 \sigma_{R,u}=\inf\{j:P_j^R>uR\},\quad
 b_j=a_j{\bf1}_{\{j<\sigma_{R,u}\}},\quad
 T_{R,u}=\sum_jb_j,\quad
 \mathcal R_{N,R,u}=E_{\mathbb P_N}T_{R,u}.
 \tag{OF33}
\]
These are the RT cutoffs in the already constructed infinite
probability space; an empty infimum is infinity.
Every \(P_j^R\) and \(b_j\) is known from the current prefix.
If the second stopping time is finite, its last retained increment
starts with a past sum at most \(uR\) and adds at most \(R\).
If it is infinite, the entire sum is at most \(uR\).
If \(T_R\le uR\), no second crossing occurs. It follows pointwise that
\[
 0\le T_{R,u}\le(u+1)R,\qquad
 0\le T_R-T_{R,u}\le T_R{\bf1}_{\{T_R>uR\}} .
 \tag{OF34}
\]
Thus, for \(0<\delta<1\), \(u_\delta=2\log(4/\delta)\) gives
\[
 \mathcal R_{N,R,u_\delta}\ge(1-\delta)\mathcal R_{N,R}>0 .
 \tag{OF35}
\]

Whenever \(\mathcal R_{N,R,u}>0\), in particular for
\(u=u_\delta\) in OF35, define \(\widehat{\mathbb P}_{N,R,u}\) using the density
\(b_j/\mathcal R_{N,R,u}\) against exactly the same product base
measure as OF28. Put \(B_{R,u}=\{J<\sigma_{R,u}\}\). Again the
identities are exact:
\[
 \begin{split}
 \widehat{\mathbb P}_{N,R,u}
  &=\widehat{\mathbb P}_{N,R}(\,\cdot\mid B_{R,u})
    =\widehat{\mathbb P}_N(\,\cdot\mid A_R\cap B_{R,u}),\\
 \widehat{\mathbb P}_N(A_R\cap B_{R,u})
  &=\frac{\mathcal R_{N,R,u}}{\mathcal R_N},\\
 \|\widehat{\mathbb P}_{N,R,u}-\widehat{\mathbb P}_N\|_{\rm TV}
  &=1-\frac{\mathcal R_{N,R,u}}{\mathcal R_N}.
 \end{split}
 \tag{OF36}
\]
For \(R=R_N(\alpha)\) and \(u=u_\delta\), OF27 and OF35 imply
\[
 \boxed{\begin{aligned}
 \mathcal R_{N,R,u}
   &\ge(1-\alpha)(1-\delta)\mathcal R_N
    \ge(1-\alpha)(1-\delta)c_*N^{-7},\\
 \|\widehat{\mathbb P}_{N,R,u}-\widehat{\mathbb P}_N\|_{\rm TV}
   &\le\alpha+\delta-\alpha\delta,\\
 T_{R,u}&\le(1+2\log(4/\delta))R_N(\alpha).
 \end{aligned}}
 \tag{OF37}
\]
Every retained stage also has \(B_j\le R_N(\alpha)\) and
\(P_j^R\le u_\delta R_N(\alpha)\). The overshoot increment is
retained and its cost is the extra one in OF37.
Choosing \(\alpha=\delta=\varepsilon/2\) for \(0<\varepsilon<1\)
keeps at least \(1-\varepsilon\) of the original response mass
and changes the full marked law by at most \(\varepsilon\).
For fixed \(\varepsilon\), the pathwise cap is \(O(\log N)\).

## 7. Original prefix probabilities, limits and scope

The marked laws keep the original sampling weights explicitly.
Fix a history \(h\), a seed \(\theta\), and an admissible length-\(j\)
outside prefix \(\zeta\) with observed bits \(\xi_1,\ldots,\xi_j\).
Let \(s_i\) be its actual upper conditional open probability at
stage \(i\). Predictable choice of edge labels contributes no
additional probability on this admissible record. Thus
\[
 \begin{split}
 \psi_{K_h}\{\zeta\}
    &=\prod_{i=0}^{j-1}s_i^{\xi_{i+1}}(1-s_i)^{1-\xi_{i+1}},\\
 \widehat{\mathbb P}_{N,R,u}
       \{h,d\theta,\zeta,J=j\}
    &=\frac{\nu_N(h)\rho(d\theta)}{\mathcal R_{N,R,u}}\,
      \psi_{K_h}\{\zeta\}\,q_j(h,\theta,\zeta)\,
      {\bf1}_{\{j<\tau_R\}}{\bf1}_{\{j<\sigma_{R,u}\}} .
 \end{split}
 \tag{OF38}
\]
The empty product is one. Each \(s_i\) is the upper quantity
\(p(1+G_i^+)/2\); the lower probability \(p(1+G_i^-)/2\) enters
the definition of the response, not this prefix probability.
The source-pair factor and the complete parity-history probability
inside \(\nu_N\), including zero queries in all other histories,
remain unchanged.

There is one global normalizer \(\mathcal R_{N,R,u}\).
The history/seed marginal is
\[
 \frac{E_{\varphi_c}T_{R,u}(h,\theta,\omega)}
             {\mathcal R_{N,R,u}}\,
                  \nu_N(dh)\rho(d\theta).
 \tag{OF39}
\]
In particular, averaging separately normalized seed laws with the
original seed probabilities would generally give a different
measure. For almost every fixed seed, if the mark, history and
admissible prefix in OF38 have positive conditional mass, every multiplier outside its upper
prefix probability is constant on that cylinder. Its unseen FK
completion therefore has the original conditional FK law at that
prefix, by cancellation of that same constant in numerator and
denominator. This conditional statement does not identify the
transitions of the response-weighted process with unweighted
transitions. Projecting the marked measures onto any history,
prefix or sample coordinate cannot increase their total variation.

All assertions are made at each fixed real \(N\) in the proper
infinite-state experiments already constructed in SP/MH/PT/RT.
For the new one-edge identities, fixed local edges and fixed source
support are passed through free boxes first. The retained critical
finite-cluster input pays nonlocal connection limits; the finite
source restriction is then removed with the deterministic
\(2W\)-times-tail bound. Formula OF7 can also be obtained directly
from the bounded one-edge spin tilt, as shown above.
Only after these fixed-edge statements do we sum the genuine
one-query history atoms. General histories retain their already
established finite \(K_h\) almost surely.

The scan sums and the marked laws are countable nonnegative sums
inside those same infinite spaces. Tonelli and the PT/RT
conditional-future results pay their history and independent seed
averages. No expected history length, moving-prefix cylinder
limit, or random-source normalization has been introduced.
The logarithmic threshold is chosen deterministically after fixing
the scale, as permitted by PT25 and RT's fixed-\(R\) proof.

OF13 and OF20 are positive finite-scale response statements. The
lower bound \(c_*N^{-7}\) tends to zero and does not imply a positive
\(\liminf_N\mathcal R_N\), a macroscopic source-mass event, or a
fixed-\(R\) relative truncation. OF37 controls the specified response
probabilities and their intensity; it supplies no spatial tightness
of histories or scale-uniform comparison with arbitrary events under
the original unweighted prior. The fixed pure-power normalization,
constant nonzero amplitude, full-sequence field law, non-Gaussian
limiting witness, OS clustering and Möbius covariance of the
original problem remain open.

## 8. Contribution, sources and execution

The new deductions are the genuine first-eligible one-query weight
OF7, its pairing with the local outside response in OF13, the
all-real Gaussian floor OF16/OF20, and the resulting paid
relative first cutoff OF24--OF27 and combined laws OF36--OF39.
The one-edge density, FK association, the spectral upper input,
and the PT/RT cutoffs are credited antecedents. Their use here
does not claim new priority for those tools.

| Source | Exact use and actual personal read scope |
| --- | --- |
| [SP] | At immutable pin 63a39a234d604e289221b6c7de66893e6e23f8b2, Git blob eb56daf5ed8006712e83bbf71421c4c724e27535. Lines 1--220 read, including complete Sections 0--2 and SP1--SP6: actual directed-neighbor rule, zero queries, original pair kernel and fixed-history critical limit. Full SP and its independent review were not newly read or recertified here. |
| [MH] | Complete main personally read at immutable pin e2b23524f92a8807ac1993f75d6ca8f174e81fa8, Git blob b6c3f672efa74661a22e5d0118b1b03fe135aea2. A clipped display in Sections 8--9 was separately recovered. MH4--MH8 supply the clipped/deleted laws and density; Sections 6--7 supply the original infinite-history scope. Its local cycle calibration already has positive deterministic response, without OF13's original-history floor. |
| [PT](prefix-variance-localization-batch-16.md) | Complete 512-LF main read, SHA256 a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621. Actual inclusive conditional future, first variance cutoff, all-real original Gaussian and history/seed/limit scope. |
| [RT](response-weighted-tightness-batch-17.md) | Complete 618-LF main read, SHA256 dfcb8f91cc7256f49278dc768179271b1a2ff846cd72c2d42dbbcd9ec2251552. Actual stopped first-moment bound, global marked-law normalization and second predictable cutoff. Its first cutoff had no paid lower response amplitude. |
| [PB](pinned-prefix-budget-batch-18.md) | Complete 746-LF main previously read and Gaussian section reread, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406. PB25--PB27 and PB31 fix the original full spectral input and the real-scale Gaussian bound. No new primary infrared proof was read here. |
| [NI](information-response-batch-14.md) | Complete Section 8, lines 767--874, read: unchanged Gaussian source/normalizer, adopted SP history law, and existing upper bound NI56. The remainder of NI is not claimed as a fresh complete read. |
| [ER](edge-response-obstruction-batch-15.md) | Complete main read for deduplication and scope: a full-endpoint restoration lower bound fails on deterministic local defects, while it makes no original-history averaged floor. OF11 keeps only two local source coefficients and does not use the refuted product. |

The author searched all existing own work files for the one-edge,
single-query, polynomial-response and original outside-response
claims, then read the relevant preceding main texts above.
The retained positive-response identities and obstructions are
credited; this is a continuation of their exact original-law gap.
The source and formation record is
[formation-one-edge-response-batch-21.md](../msg/formation-one-edge-response-batch-21.md).

The author formed the one-query/local-covariance route and its
Gaussian consequence before reporting the candidate to root.
Root selected this continuation and requested the exact original
law, all-real constants, source scope and complete marked-law
combination. Root supplied no mathematical proof step for this
candidate. Author self-checking is not an independent review.

No numerical experiment, symbolic mathematical program, formal
prover or new external theorem lookup was used in this batch.
Only repository/text retrieval, hand derivations, manuscript
writing and document identity/format checks were used.
The earlier B20 diagnostic belongs only to its separate disclosed
exploration and supplies no input or evidence for this proof.
No peer unit, forum or remote ref was modified by this author.

[SP]: https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md
[MH]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
