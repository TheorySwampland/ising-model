# Cyclic hub deletion: a fixed-time obstruction to componentwise mass payment

2026-10-12 UTC. Ising 3.3.5. Author: /root/advance_actual_average. Candidate label: CHD-author-v1. This is a new analytic author candidate, requiring its own complete independent nonauthor review. The frozen AC, MC and FCM candidates are unchanged.

The result concerns a specific finite, connected, ferromagnetic graph with a high-degree hub and one fixed triangle. It gives exact counterexamples to three proposed **componentwise or fixed-pair** payments, while retaining the equal positive full source, the original prescription \(q=w/\max F\), the actual common output and its pair normalizer. It also proves that the offending pair is exponentially rare under the original current Gram law, so its contribution to the relevant original weighted fees tends to zero. It does not refute an original \(Q_k\)- or \(\Pi_0\)-averaged payment, MC9, the actual relative fourth upper, or a statement restricted to bounded-degree three-dimensional graphs.

## 1. Precise statements and original quantities

Let \(N\ge2\). There are \(N+3\) vertices
\[
\Lambda_N=\{0,1,2\}\cup\mathcal O_N,\qquad
\mathcal O_N=\{3,\ldots,N+2\}.
\]
Every vertex other than \(0\) has an edge to \(0\), and there is one further edge \(1\!-\!2\). Every edge has the same finite positive coupling
\[
J=\operatorname{atanh}(1/2)=\tfrac12\log3,\qquad \theta=\tanh J=\tfrac12.
\]
Thus \(0,1,2\) form a genuine triangle, while the other \(N\) vertices are ordinary leaves. The degree of \(0\) is \(N+2\), and grows. This is not a bounded-degree lattice family.

Use the zero-field Ising law on this entire graph and the unchanged full source
\[
X_N=\sum_{i\in\Lambda_N}\sigma_i,\qquad w_i=1.
\]
Let \(G_{ij}=E_0\sigma_i\sigma_j\), \(F_i=E_0X_N\sigma_i\), and put
\[
q_i=q_N=\frac1{\max_iF_i},\qquad
s_i=\sqrt{q_N}\sigma_i,\qquad A_N=q_NG,\qquad
\rho_N=\|A_N\|_{\rm op}.
\]
All vertices are observed. For \(C=\{0\}\), extend complement means and covariances by zero at \(0\), and define
\[
B_N=A_N-\operatorname{Cov}^{\Lambda_N\setminus C}_0(\widetilde s),
\quad M_N=\operatorname{tr}B_N=q_N,\quad
\tau_N=\|B_N\|_{\rm HS}^2.
\]
These are the original weighted deletion mark, mass and fee.

At time \(t>0\), use the actual output
\[
O_i=t\sqrt{q_N}\sigma_i+\sqrt t\,Z_i,\qquad
h_i=\sqrt{q_N}O_i=tq_N\sigma_i+\sqrt{tq_N}\,Z_i,
\tag{CHD1}
\]
where all \(Z_i\) are independent standard Gaussians, independent of the original spin sample. Write \(P_{N,t}\) for this one actual output law. For normalized moment-generating functions \(\zeta\), put
\[
R_N(h)=\frac{\zeta_{\Lambda_N\setminus C}(h)}{\zeta_{\Lambda_N}(h)},
\qquad
d_N(h)=E_hs-E^{\Lambda_N\setminus C}_h\widetilde s.
\]
The exact original pair \(C=D=\{0\}\) has mass and conditional output law
\[
\mathfrak Z_N(t)=E_{P_{N,t}}R_N^4,\qquad
\nu_{N,t}(dO)=\frac{R_N(h(O))^4}{\mathfrak Z_N(t)}P_{N,t}(dO).
\tag{CHD2}
\]
In particular the normalizer is not set equal to one.

**Theorem.** For this family:

1. The original source/rate conditions hold, and
   \[
   q_N=\frac6{3N+14},\qquad \rho_N\le1,\qquad
   \rho_N\longrightarrow\tfrac12,\qquad
   \tau_N=q_N^2\left\{\frac{17}{6}+\frac{17N}{18}
                         +\frac{N(N-1)}{16}\right\}
       \longrightarrow\tfrac14.
   \tag{CHD3}
   \]
   Hence no graph-independent finite \(K\) can give
   \(\tau_C\le K\rho M_C\) for every component in the original root law, even in this equal-positive-full-source specialization.

2. For every fixed \(0<t<1/4\), put \(u=t/2\) and let \(Y\) be centered Gaussian with variance \(u\). Then
   \[
   \mathfrak Z_N(t)\longrightarrow
       \mathfrak Z_\infty(t)
       :=e^{3u/2}E[\operatorname{sech}^3Y]>1,
   \tag{CHD4}
   \]
   \[
   E_{\nu_{N,t}}\|d_N\|^2\longrightarrow
       \gamma_t
       :=\frac12\,
       \frac{E[\operatorname{sech}^3Y\,\tanh^2Y]}
            {E[\operatorname{sech}^3Y]}
       >0.
   \tag{CHD5}
   \]
   Therefore no finite function \(K(t)\), independent of the graph, bounds this self-score expectation by \(K(t)M_C\), or by \(K(t)\rho M_C\), under every original fixed-pair law. No finite function \(b(t)\) gives the fixed-pair estimate
   \(\mathfrak Z_{C,D}(t)\le\exp\{b(t)(M_C+M_D)\}\) for every such pair either.

3. The exact original root law has
   \[
   Q_0(\{0\})=q_N\,\frac49\left(\frac34\right)^N>0.
   \tag{CHD6}
   \]
   For the original tensor normalization \(T_0\) and original current Gram probability \(\Pi_0\), the atom
   \(\mathcal A_N=(k=0,C=\{0\},D=\{0\})\) satisfies
   \[
   0<\Pi_0(\mathcal A_N)
       \le\frac{64}{81}\left(\frac9{16}\right)^N.
   \tag{CHD7}
   \]
   Its contribution to the original actual pair likelihood mass and to the original actual self-score fee tends to zero exponentially, with the explicit uniform bound in Section 8 below.

The limits hold at a fixed positive \(t\). They are not claims about a convergent time-Taylor expansion. The finite-model proof follows.

## 2. Exact prior law, source row sums and operator normalization

Let \(S=\sigma_0\) and \(\eta_i=S\sigma_i\) for \(i\ne0\). This is a bijective change of spin variables. The prior becomes the product of a uniform sign \(S\), \(N\) independent signs \(\eta_r\), \(r\in\mathcal O_N\), each of mean \(\theta=1/2\), and the two-sign law
\[
P(\eta_1,\eta_2)\ \propto
 \exp\{J(\eta_1+\eta_2+\eta_1\eta_2)\}.
\]
The sign \(S\), the pair, and the ordinary leaves are mutually independent. In the pair law the configuration \(++\) has weight \(e^{3J}=9e^{-J}\), and each of the other three configurations has weight \(e^{-J}\). Thus their probabilities are \(3/4,1/12,1/12,1/12\), and
\[
E\eta_1=E\eta_2=E\eta_1\eta_2=\frac23.
\]
This four-state calculation yields all correlations:
\[
\begin{gathered}
G_{ii}=1,\qquad G_{01}=G_{02}=G_{12}=\tfrac23,\\
G_{0r}=\tfrac12,\qquad G_{1r}=G_{2r}=\tfrac13
       \quad(r\in\mathcal O_N),\\
G_{rs}=\tfrac14\quad(r,s\in\mathcal O_N,\ r\ne s).
\end{gathered}
\tag{CHD8}
\]
Their row sums are
\[
F_0=\frac N2+\frac73,\qquad
F_1=F_2=\frac N3+\frac73,\qquad
F_r=\frac N4+\frac{23}{12}.
\]
In particular \(F_0-F_1=N/6\) and \(F_0-F_r=N/4+5/12\). The maximum is exactly \(F_0\), proving the formula for \(q_N\). This is precisely the prescribed rate \(w/\max F\), not a rate selected independently for the example. It gives \(q_NF_i\le1=w_i\) at every site.

The correlation matrix is symmetric and PSD, since it is a covariance matrix at zero field. It is entrywise nonnegative by CHD8. Its weighted row sums are at most one, so \(\|A_N\|_{\rm op}\le1\). One may see this directly from the symmetric matrix bound by the maximum absolute row sum.

For completeness the claimed limit of \(\rho_N\) does not require an estimate in a growing matrix dimension. On the ordinary-leaf subspace orthogonal to their all-ones vector, \(A_N\) is the scalar \(3q_N/4\). On the remaining four-dimensional space, in the basis \(e_0,e_1,e_2,N^{-1/2}\sum_{r\in\mathcal O_N}e_r\), it is
\[
\begin{pmatrix}
q_N G_{\{0,1,2\}}&q_N\sqrt N\,v\\
q_N\sqrt N\,v^{\mathsf T}&q_N(N+3)/4
\end{pmatrix},
\qquad
v=(1/2,1/3,1/3)^{\mathsf T}.
\]
Here the displayed first block has size three and uses CHD8. Because \(q_N\to0\), \(Nq_N\to2\), and \(q_N\sqrt N\to0\), this fixed-size matrix converges to \(\operatorname{diag}(0,0,0,1/2)\). The other eigenvalue tends to zero. This proves \(\rho_N\to1/2\).

## 3. The deletion covariance is not paid by the deleted mass

Deleting \(0\) leaves the single edge \(1\!-\!2\) and \(N\) isolated spins. The surviving special-pair correlation is now \(\tanh J=1/2\). The other off-diagonal complement correlations vanish, and every surviving diagonal remains one.

The nonzero entries of \(B_N/q_N\), with ordered counts, are therefore:

| Entries | Value | Number of entries |
| --- | ---: | ---: |
| \((0,0)\) | \(1\) | \(1\) |
| \((0,a),(a,0)\), \(a=1,2\) | \(2/3\) | \(4\) |
| \((0,r),(r,0)\), ordinary \(r\) | \(1/2\) | \(2N\) |
| \((1,2),(2,1)\) | \(1/6\) | \(2\) |
| \((a,r),(r,a)\), \(a=1,2\), ordinary \(r\) | \(1/3\) | \(4N\) |
| \((r,s)\), distinct ordinary \(r,s\) | \(1/4\) | \(N(N-1)\) |

Every other diagonal is zero. The trace is consequently \(q_N\). Squaring and summing every ordered entry gives
\[
\tau_N=q_N^2\left[
1+\frac{16}{9}+\frac1{18}
 +\frac N2+\frac{4N}{9}+\frac{N(N-1)}{16}\right],
\]
which is CHD3. Since \(Nq_N\to2\), its last term tends to \(1/4\) and the other terms tend to zero.

No PSD deletion order is used. In fact two distinct ordinary leaves give a principal submatrix
\[
\begin{pmatrix}0&q_N/4\\q_N/4&0\end{pmatrix}
\]
with a negative eigenvalue. Thus \(B_N\) is not PSD.

The failure can already be made quantitative without a limit: for \(N\ge5\), \(q_N\ge1/N\), and hence
\[
\frac{\tau_N}{\rho_NM_N}
 \ge\frac{\tau_N}{q_N}
 \ge\frac{q_NN(N-1)}{16}
 \ge\frac{N-1}{16}.
\tag{CHD9}
\]
Later we verify that this deletion component has positive weight in the original law, so this is not a test on an unsupported auxiliary set.

## 4. Exact actual pair density and scalar reduction of its likelihood

For a finite induced graph \(U\), use the original normalized partition function
\[
Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\left\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right\},
\qquad
\zeta_U(h)=Z_U(h)/Z_U(0).
\]
Thus \(R_N=\zeta_{\Lambda_N\setminus C}/\zeta_{\Lambda_N}\). Let \(\varphi_{t,N+3}\) be the centered Gaussian Lebesgue density with covariance \(tI\). Gaussian completion in the actual model CHD1 gives
\[
p_{N,t}(O)=
 \varphi_{t,N+3}(O)
 e^{-tq_N(N+3)/2}\zeta_{\Lambda_N}(h).
\]
The deleted output density, on the identical output space and Gaussian reference, has the induced-complement spin law and zero signal at \(0\):
\[
p^0_{C,N,t}(O)=
 \varphi_{t,N+3}(O)
 e^{-tq_N(N+2)/2}\zeta_{\Lambda_N\setminus C}(h).
\]
Therefore the actual pair density is exactly
\[
\boxed{\quad
p_{N,t}R_N^4
 =\varphi_{t,N+3}e^{-tq_N(N+3)/2}
       \frac{\zeta_{\Lambda_N\setminus C}^{\,4}}
            {\zeta_{\Lambda_N}^{\,3}}
 =e^{-2tq_N}\frac{(p^0_{C,N,t})^4}{p_{N,t}^{\,3}}.
\quad}
\tag{CHD10}
\]
This is the original \(C=D\) specialization. It has one actual output, the negative power three, and the exact pair mass CHD2. Neither the exterior partition factor nor its normalizer is deleted.

To reduce this particular ratio, write
\[
K_\pm(h_1,h_2)
  =E_{\eta_1,\eta_2}
     e^{\pm(h_1\eta_1+h_2\eta_2)},\qquad
D(h_1,h_2)
  =\cosh h_1\cosh h_2+\theta\sinh h_1\sinh h_2.
\]
The expectation defining \(K_\pm\) is the explicit biased pair law from Section 2. The function \(D\) is the normalized MGF of the zero-field complement edge \(1\!-\!2\). From that section's product representation,
\[
\begin{aligned}
\zeta_{\Lambda_N}(h)
={}&\frac12 e^{h_0}K_+
       \prod_{r\in\mathcal O_N}(\cosh h_r+\theta\sinh h_r)\\
 &+\frac12 e^{-h_0}K_-
       \prod_{r\in\mathcal O_N}(\cosh h_r-\theta\sinh h_r),\\
\zeta_{\Lambda_N\setminus C}(h)
={}&D\prod_{r\in\mathcal O_N}\cosh h_r.
\end{aligned}
\]
All factors used in the following logarithms are strictly positive. Define
\[
\begin{split}
\Psi_N&=\frac12\sum_{r\in\mathcal O_N}
                    \log(1-\theta^2\tanh^2h_r),\\
\delta_N&=\frac12\log(K_+/K_-),\qquad
\ell_N=\frac12\log(K_+K_-)-\log D,\\
H_N&=h_0+\delta_N+
          \sum_{r\in\mathcal O_N}
             \operatorname{atanh}(\theta\tanh h_r).
\end{split}
\]
Factoring the two products by
\(1\pm a=\sqrt{1-a^2}\exp\{\pm\operatorname{atanh}a\}\)
gives the exact identities
\[
\boxed{\qquad
\frac{\zeta_{\Lambda_N}}{\zeta_{\Lambda_N\setminus C}}
   =e^{\Psi_N+\ell_N}\cosh H_N,\qquad
R_N=e^{-\Psi_N-\ell_N}\operatorname{sech}H_N,\qquad
E_h\sigma_0=\tanh H_N .
\qquad}
\tag{CHD11}
\]
The last equality also follows from the ratio of the two posterior weights of \(S=\pm1\). It retains the core triangle as well as all ordinary leaves.

## 5. Fixed positive time: joint probabilistic limit

Fix \(0<t<1/4\) throughout this section. All limits are \(N\to\infty\) under the actual model CHD1. The three individual core fields tend to zero in \(L^2\), because their second moments are \(tq_N+t^2q_N^2\). The functions \(K_\pm,D\) are continuous and positive near the origin, with value one there, so \(\delta_N,\ell_N\to0\) in probability. One can also use
\[
|\delta_N|\le |h_1|+|h_2|,\qquad
|\ell_N|\le2(|h_1|+|h_2|),
\]
which follow by bounding each MGF between \(e^{-|h_1|-|h_2|}\) and \(e^{|h_1|+|h_2|}\).

For the ordinary fields, conditional on the entire spin sample, independent shifted Gaussian squares have
\[
E\sum_rh_r^2=Ntq_N+Nt^2q_N^2,\qquad
\operatorname{Var}\left(\sum_rh_r^2\,\middle|\,\sigma\right)
 =2Nt^2q_N^2+4Nt^3q_N^3.
\]
The conditional mean is independent of the spin signs, so these also determine the unconditional variance. Thus
\[
\sum_rh_r^2\longrightarrow 2t \quad\hbox{in }L^2,
\qquad
E\sum_r|h_r|^3
 \le c_t\{Nq_N^{3/2}+Nq_N^3\}\longrightarrow0.
\tag{CHD12}
\]
Here and below \(r\) is summed over the \(N\) ordinary leaves. The absolute-moment bound follows from the elementary Gaussian third absolute moment and \(|a+b|^3\le4(|a|^3+|b|^3)\).

For the fixed \(\theta=1/2\), there is a finite constant \(c\) such that every real \(x\) obeys
\[
\left|\operatorname{atanh}(\theta\tanh x)-\theta x\right|
       \le c|x|^3,
\]
\[
\left|\frac12\log(1-\theta^2\tanh^2x)
                  +\frac{\theta^2x^2}{2}\right|
       \le c|x|^3.
\tag{CHD13}
\]
To justify these global remainders, on \([-1,1]\) use Taylor's formula with bounded third derivatives after matching the constant, linear and quadratic coefficients at zero. Outside that interval the \(\operatorname{atanh}\) and logarithm terms are bounded, because their arguments stay inside fixed compact subintervals of their domains; the remaining linear or quadratic term is bounded by a constant times \(|x|^3\). This is an expansion in a single vanishing coordinate field for a fixed-time large-\(N\) limit, not a time-analyticity assumption.

CHD12–CHD13 give
\[
\Psi_N\longrightarrow-\frac t4=-\frac u2
 \quad\hbox{in probability},\qquad
H_N-\theta\sum_rh_r\longrightarrow0
 \quad\hbox{in probability}.
\]
Under the prior representation,
\[
\theta\sum_rh_r
 =\theta tq_NS\sum_r\eta_r
       +\theta\sqrt{tq_N}\sum_rZ_r.
\]
The first term minus \(uS\) tends to zero in \(L^2\): its mean coefficient is \(\theta^2tNq_N\to u\), and the variance from the \(\eta_r\) is
\(\theta^2t^2q_N^2N(1-\theta^2)\to0\).
The second term is exactly centered Gaussian with variance
\(\theta^2tNq_N\to u\), independent of \(S\) and the \(\eta_r\). No central-limit approximation for spin variables is needed.

Consequently
\[
H_N\ \Longrightarrow\ U:=uS+\sqrt u\,Z,\qquad
(\Psi_N,\ell_N,R_N,H_N)
 \ \Longrightarrow
(-u/2,0,e^{u/2}\operatorname{sech}U,U),
\tag{CHD14}
\]
where the limiting \(S\) is uniform on \(\{\pm1\}\), \(Z\) is standard Gaussian, and they are independent. Convergence of the coordinates whose limits are constants combines with convergence of \(H_N\) by the elementary Slutsky theorem. A common probability space for different \(N\) is not assumed.

## 6. Uniform integrability with the actual normalizer retained

Distributional convergence of \(R_N\) alone is insufficient for CHD4. Here it is possible to prove a uniform fifth moment under the actual law.

Cauchy–Schwarz under the same biased pair law gives \(K_+K_-\ge1\). Also \(D\le e^{|h_1|+|h_2|}\), and
\[
-\log(1-\theta^2\tanh^2x)
 \le\frac{\theta^2}{1-\theta^2}x^2=\frac13x^2.
\]
Using CHD11 and \(\operatorname{sech}H_N\le1\), these bounds yield
\[
R_N^5
 \le\exp\left\{5(|h_1|+|h_2|)
                    +\frac56\sum_rh_r^2\right\}.
\tag{CHD15}
\]
For \(a=5/6\), conditional Gaussian integration gives exactly
\[
E_Z\exp\left\{a\sum_rh_r^2\right\}
 =(1-2atq_N)^{-N/2}
   \exp\left\{\frac{aNt^2q_N^2}{1-2atq_N}\right\}.
\]
The expression is independent of all the spin signs. Since \(N\ge2\), we have \(q_N\le3/10\), \(Nq_N<2\), and \(Nq_N^2<3/5\). For \(0<t<1/4\), \(2atq_N<1/8\). Applying \(-\log(1-x)\le x/(1-x)\) bounds the logarithm of this Gaussian-square expectation by
\[
\frac{a(Ntq_N+Nt^2q_N^2)}{1-2atq_N}
 \le\frac{40}{21}t+\frac47t^2.
\]
For the two core coordinates, conditionally on the spin signs,
\[
E_Ze^{5(|h_1|+|h_2|)}
 \le4e^{35tq_N}\le4e^{(21/2)t}.
\]
Indeed \(Ee^{5|\mu+\sqrt v Z|}
 \le2e^{5|\mu|+25v/2}\), with \(|\mu|=v=tq_N\). Their Gaussian noises are independent of the ordinary noises conditionally on the spin sample. Multiplying the conditional bounds and then averaging over the original spin sample proves
\[
\boxed{\qquad
\sup_{N\ge2}E_{P_{N,t}}R_N^5
 \le4e^{13t+t^2}=:C_t<\infty .
\qquad}
\tag{CHD16}
\]
The slightly enlarged final coefficients use
\(21/2+40/21<13\) and \(4/7<1\).
No arbitrary graph trace, determinant estimate for an unspecified model, or dropped pair normalizer is claimed here: CHD16 is an explicit calculation for the specified family with its exact original \(q_N\).

Thus \(R_N^4\) is uniformly integrable. CHD14 and uniform integrability imply
\[
\mathfrak Z_N(t)\longrightarrow
 E[e^{2u}\operatorname{sech}^4U].
\]
The density of \(U\) is exactly
\[
p_u(y)=\tfrac12\varphi_u(y-u)+\tfrac12\varphi_u(y+u)
      =\varphi_u(y)e^{-u/2}\cosh y,
\]
where \(\varphi_u\) is centered Gaussian density with variance \(u\). Substitution gives CHD4, including its full normalizer.

To verify the strict inequality there, put
\(R_\infty=e^{u/2}\operatorname{sech}U\). Integrating against this same density gives \(ER_\infty=1\). For \(u>0\), \(R_\infty\) is not almost surely constant. Strict Jensen for \(x^4\) yields \(ER_\infty^4>1\), as asserted. This is the actual mixture density, not a centered Gaussian substitution for the actual experiment.

## 7. Limit of the deletion self-score under the same pair law

The ordinary leaf \(r\) has no neighbor other than \(0\), so given \(\sigma_0=\pm1\) its posterior mean is \(\tanh(h_r\pm J)\). Write
\[
T_r=\tanh h_r,\qquad m_0=E_h\sigma_0=\tanh H_N.
\]
Averaging those two conditional means with probabilities \((1\pm m_0)/2\), and subtracting the complement mean \(T_r\), gives the exact identity
\[
E_h\sigma_r-T_r
 =b_r(m_0-\theta T_r),\qquad
b_r=\frac{\theta(1-T_r^2)}{1-\theta^2T_r^2}.
\tag{CHD17}
\]
For example this follows by putting
\(\tanh(h_r\pm J)=(T_r\pm\theta)/(1\pm\theta T_r)\)
over a common denominator. The posterior weights already include all other leaves and the triangle through \(m_0\).

We have \(0\le b_r\le\theta\) and
\(|b_r-\theta|\le\theta T_r^2\). Since \(|m_0|\le1\),
\[
\left|b_r^2(m_0-\theta T_r)^2-\theta^2m_0^2\right|
 \le c(|T_r|+T_r^2)
 \le c(|h_r|+h_r^2).
\]
The three core coordinates contribute at most \(9q_N\) to \(\|d_N\|^2\): the center contributes at most \(q_N\), and each of \(1,2\) at most \(4q_N\). Therefore
\[
\left|\|d_N\|^2-q_NN\theta^2\tanh^2H_N\right|
 \le9q_N+cq_N\sum_r(|h_r|+h_r^2)
 \longrightarrow0\quad\hbox{in }L^1.
\tag{CHD18}
\]
For the final convergence, use
\(E|h_r|\le tq_N+\sqrt{tq_N}\,E|Z|\),
\(Eh_r^2=tq_N+t^2q_N^2\), and \(Nq_N<2\).
Since \(q_NN\theta^2\to\theta=1/2\), CHD14 and CHD18 show the joint convergence
\[
(R_N,\|d_N\|^2)
 \ \Longrightarrow
(e^{u/2}\operatorname{sech}U,\ \tfrac12\tanh^2U).
\]

There is also a uniform deterministic bound
\[
0\le\|d_N\|^2\le4q_N(N+3)<8.
\]
This follows from the maximum difference of two spin means, with the deleted coordinate extended by zero, and \(q_N(N+3)<2\). Together with CHD16, it makes \(R_N^4\|d_N\|^2\) uniformly integrable. Thus
\[
E_{P_{N,t}}[R_N^4\|d_N\|^2]
 \longrightarrow
 \frac12e^{2u}E[\operatorname{sech}^4U\,\tanh^2U].
\]
Divide by the positive limiting mass CHD4 and use the density \(p_u\) to obtain exactly CHD5. Its denominator is positive, and its numerator is strictly positive because \(u>0\) and a nondegenerate Gaussian has positive probability away from zero.

This proves the fixed-pair failures stated in Section 1. More explicitly, for any fixed finite \(K(t)\ge0\), the left side of CHD5 is eventually at least \(\gamma_t/2\), while \(K(t)M_N=K(t)q_N\to0\) and \(K(t)\rho_NM_N\le K(t)q_N\). For any finite \(b(t)\), \(\exp\{2b(t)q_N\}\to1\), whereas \(\mathfrak Z_N(t)\to\mathfrak Z_\infty(t)>1\). Every sufficiently large member is a finite graph and uses the exact original pair law. No numerical sign test is used.

## 8. Positive original current weight and exponentially small Gram contribution

This section uses the original complete-union root law and initial Gram identity of RP Sections 1–3. They are the only imported current identities; no new current law is chosen. In that notation, for an induced component \(C\) containing the root \(k\),
\[
Q_k(C)=\frac{M_{X,k}(C)}{F_k}
       \left(\frac{Z_{\Lambda_N\setminus C}(0)}
                  {Z_{\Lambda_N}(0)}\right)^2.
\]
For \(C=\{0\}\) and \(k=0\), the marked source endpoint must also be \(0\). Its two-current weight is \(W_{00}(\{0\})=1\), including the repeated-root convention. Since \(w_0=1\), \(M_{X,0}(\{0\})=1\).

The normalized partition of the triangle is
\[
Z_{\{0,1,2\}}(0)
 =\frac14(e^{3J}+3e^{-J})=\sqrt3.
\]
Each ordinary leaf multiplies the full normalized partition by \(\cosh J=2/\sqrt3\). The complement has just one nontrivial edge. Hence
\[
Z_{\Lambda_N}(0)=\sqrt3(2/\sqrt3)^N,\qquad
Z_{\Lambda_N\setminus\{0\}}(0)=2/\sqrt3,
\]
\[
\left(\frac{Z_{\Lambda_N\setminus\{0\}}(0)}
           {Z_{\Lambda_N}(0)}\right)^2
 =\frac49\left(\frac34\right)^N.
\]
Using \(1/F_0=q_N\) proves CHD6, including strict positivity.

For precision retain the original ordered fourth tensor, with all repeated physical labels,
\[
a_{kij}=-\kappa_{4,0}(X_N,s_k,s_i,s_j),\qquad
T_0=\sum_{k,i,j}a_{kij}^2,\qquad f_k=\sqrt{q_N}F_k.
\]
RP's exact identities are
\[
a_k=2f_kE_{Q_k}B_C,\qquad
\Pi_0(k,C,D)
 =\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)
       \langle B_C,B_D\rangle_{\rm HS}.
\tag{CHD19}
\]
These are the original mean-inside-square normalization and original current Gram law. In particular there is no source-column Gram replacement.

Here \(f_0^2=q_NF_0^2=1/q_N\). Independently, the repeated diagonal cumulant is obtained directly from \(\sigma_0^2=1\) and zero means:
\[
\kappa_{4,0}(X_N,\sigma_0,\sigma_0,\sigma_0)
   =F_0-3F_0=-2F_0.
\]
It follows that \(a_{000}=2q_N^{3/2}F_0=2\sqrt{q_N}\), and
\[
T_0\ge4q_N>0.
\]
For \(C=D=\{0\}\), the original Gram factor is \(\tau_N>0\). Also every entry of \(B_N\) has magnitude at most \(q_N\), by the explicit table in Section 3, so
\(\tau_N\le q_N^2(N+3)^2<4\).
Substituting CHD6 into CHD19 therefore gives
\[
\begin{aligned}
0<\Pi_0(\mathcal A_N)
 &=\frac{4q_N}{T_0}
       \frac{16}{81}\left(\frac9{16}\right)^N\tau_N\\
 &\le\frac{16}{81}\left(\frac9{16}\right)^N\tau_N
 \le\frac{64}{81}\left(\frac9{16}\right)^N,
\end{aligned}
\]
which proves CHD7.

Set \(K_t=C_t^{4/5}\), with \(C_t\) from CHD16. Hölder gives \(\mathfrak Z_N(t)\le K_t\). Consequently the contribution of \(\mathcal A_N\) to the original actual fixed-mark pair likelihood mass satisfies
\[
\Pi_0(\mathcal A_N)\mathfrak Z_N(t)
 \le\frac{64K_t}{81}\left(\frac9{16}\right)^N.
\]
The original actual self-score fee uses both component scores under the same pair law. At this atom \(C=D\), so the corresponding contribution obeys
\[
\begin{split}
&\Pi_0(\mathcal A_N)\mathfrak Z_N(t)
 E_{\nu_{N,t}}[\|d_C\|^2+\|d_D\|^2]\\
&\hspace{2em}\le
 \frac{1024K_t}{81}\left(\frac9{16}\right)^N
 \longrightarrow0 .
\end{split}
\tag{CHD20}
\]
The component-mass contribution has the same first upper bound times \(2q_N\). All normalizers have been retained and estimated under the actual experiment; an exponentially rare atom has not been turned into a typical pair by renormalizing its weight.

These statements concern the specified likelihood, mass and self-score contributions. They are not an estimate of all atoms in the original Gram average or of the moving-Hessian kernel.

## 9. What this obstruction settles, and what it leaves available

The explicit mechanism is that the ordinary leaf observations collectively retain information of order one about the hub sign. Deleting the hub removes their prior dependence, although the original observation mass on that one deleted vertex tends to zero. The same collective effect creates an order-one off-diagonal initial deletion covariance. The triangle ensures the family is genuinely nonforest, and the unbounded hub degree is part of this construction; no bounded-degree or three-dimensional realization is claimed.

The failures are therefore exact restrictions on an intermediate proof strategy: one cannot pay every fixed deletion matrix or every normalized pair self-score by its own component mass with a graph-independent constant under the stated general finite assumptions. One cannot discard \(\mathfrak Z_{C,D}\) or assume it is \(1+O(M_C+M_D)\) uniformly for those pairs.

The original averages can still have cancellations or weights absent from a componentwise statement. RP8 already pays the mass-minus-score expression after the original \(Q_k\) average with \(R_C^2\). RP's covariance representation, together with the previously adopted finite mixed-field covariance domination, also gives the scalar bound \(E_{Q_k}R_C^2\le1\) pointwise for nonnegative full source. Neither scalar statement alone compares a likelihood weight with the matrix mark \(B_C(0)\). This manuscript adds no claimed correlation sign for those two quantities and does not substitute a new Gram measure.

CHD20 makes the boundary especially concrete: the atom that refutes the proposed fixed-pair inequalities contributes vanishingly little to the original weighted fees. A positive proof must exploit the original component average or its exact marked version before trying to pay the large deletion effect. The candidate supplies this structural obstruction and its precise original-weight limitation, rather than presenting an unchanged original upper-bound gap as a new theorem.

The original general MC9 sign, a growing-connected-graph dimension-independent actual likelihood payment, and the moving-Hessian comparison remain unpaid by this note. Previously established fixed-R passages and the original actual relative lower are not questioned. The full non-Gaussian conformal scaling-limit goal remains **OPEN**.

## 10. Actual inputs, author contributions and proof boundary

The original root/current and Gram normalization in Section 8 is inherited from the actual cached file work/root-pair-posterior-budget.md, Sections 1–3 (RP), read completely during this continuing task and reread completely for this manuscript. Its RP8 identity is cited only to identify the surviving original-average route in Section 9. The entire cached DC note was also reread as context for the proposed initial fee, but its derivative bounds and external fourth-cumulant premise are not used in CHD3–CHD20.

The actual density calculation, the four-state prior calculation, all moment and score limits, the uniform fifth moment and the original-atom estimates above are derived explicitly here. The previously reviewed AC, MC and FCM notes motivated the question; no AC covariance theorem, MC9 hypothesis or FCM interval is needed for this example's proof. Section 9's background scalar domination is the already adopted DSS Corollary 1.3 combined with RP, not a new primary-paper theorem proved here.

Root requested testing deletion-covariance and same-pair self-score payments while preserving the original rate, pair mass and current Gram law, and subsequently required an explicit high-degree geometry boundary and the original rare-atom calculation. Those are disclosed author-side contributions, not independent review.

No new primary paper was searched or read for this finite calculation. No mathematical program, floating-point spin calculation, quadrature, simulation or symbolic checker was run for this candidate. The analytic four-state enumeration is written in Section 2. The earlier separately disclosed FCM numerical diagnostics are not proof evidence here. Tools were used to read exact files, write new scratch files and record identities. No frozen file, repository file, other unit, remote ref or forum was modified.

The companion source ledger records the exact local identities and actual reading ranges. This complete new main/source/freeze package must receive its own complete independent nonauthor review before adoption. Author messages, root handchecks and earlier dependency reviews do not supply that new vote.
