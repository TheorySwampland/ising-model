# Leaf deletion: a growing pointwise norm ratio with uniform actual norm payment

Ising 3.3.5. Author: /root (Lacia). 2026-10-12 UTC. Candidate **LSN-author-v1**, pending complete independent nonauthor review. This is a finite star-graph theorem in the original component interface. The full three-dimensional non-Gaussian conformal problem remains OPEN.

## 1. Statement and unmodified finite source

For an integer \(N\ge1\), let \(V=\{0,v,1,\ldots,N\}\). Connect the center \(v\) to every other vertex and put the same coupling
\[
 J=\operatorname{atanh}(1/2),\qquad a=\tanh J=1/2
 \tag{LSN1}
\]
on every edge. The prior is the zero-field ferromagnetic Ising measure of this entire finite star. All source weights are \(w_x=1\). With \(G_{xy}=E_0\sigma_x\sigma_y\), \(F=Gw\), take the original full rates
\[
 F_v=\frac{N+3}{2},\qquad F_j=\frac{N+6}{4}\quad(j\ne v),
 \qquad q_j=q=\frac1{\max F}=\frac2{N+3}.
 \tag{LSN2}
\]
Thus \(q_jF_j\le w_j\). The nonnegative symmetric matrix
\(A=qG\) has maximum row sum 1, so its actual operator norm satisfies \(\rho\le1\). No source or observer is omitted. This is a chosen finite full source; it is not a replacement of the prescribed infinite Gaussian source.

Delete the legitimate complete root component \(C=\{0\}\). Use \(s_j=\sqrt q\,\sigma_j\), the original normalized partition ratio \(R_C=\zeta_{V\setminus C}/\zeta_V\), and zero extension of all deleted means and covariances. Put
\[
 B_C=\operatorname{Cov}_0(s)-\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),
 \quad d_C=E_hs-\widetilde E_{V\setminus C,h}s,
\]
\[
 \Delta_C=\operatorname{Cov}_h(s)-
       \widetilde{\operatorname{Cov}}_{V\setminus C,h}(s),
 \qquad H_C=\Delta_C-2d_Cd_C^{\mathsf T},
 \qquad \tau_C=\|B_C\|_{\rm HS}^2 .
\]
Every norm below includes both orders of each off-diagonal pair.

The results are:

1. At explicit finite fields, the ratios
   \(R_C^4\|\Delta_C\|_{\rm HS}^2/\tau_C\) and
   \(R_C^4\|H_C\|_{\rm HS}^2/\tau_C\) grow without bound as \(N\to\infty\), although \(\rho\le1\) and the source/rate adaptation remains valid.
2. For every \(N\ge1\) and \(t\ge0\), in the same original actual experiment
   \[
    h_j(t)=qt\,\sigma_j+\sqrt{qt}\,Z_j
   \]
   with one original star sample and independent standard Gaussian coordinates,
   \[
   E_{\rm actual}[R_C^4\|\Delta_C\|_{\rm HS}^2]
        \le\frac{16}{9}(1+8t)\tau_C,\qquad
   E_{\rm actual}[R_C^4\|H_C\|_{\rm HS}^2]
        \le\frac{16}{9}(25+32t)\tau_C.
   \tag{LSN3}
   \]
   These constants are independent of \(N\), and are not asserted sharp.

The second claim is an actual **single-component Hilbert–Schmidt** bound. It neither replaces the complete original \(Q_k\) means by a single-component second moment nor proves a general-graph or full-tensor relative upper bound.

## 2. Initial matrix and positive original weight

Let \(S=V\setminus\{0\}\), ordered as \(v,1,\ldots,N\), and \(r_0=(1,a,\ldots,a)^{\mathsf T}\). Summing the zero-field leaf 0 leaves exactly the same zero-field star on \(S\). Consequently, in the order \(0,S\),
\[
 B_C=q\begin{pmatrix}1&a r_0^{\mathsf T}\\a r_0&0\end{pmatrix},
 \qquad
 \tau_C=q^2[1+2a^2(1+Na^2)]
       =q^2\frac{N+12}{8}>0.
 \tag{LSN4}
\]
The source-plus-vacuum current law with repeated endpoint 0 gives
\(Q_{00}(C)=\operatorname{sech}^2J=3/4\): both currents on edge \(0v\) must be zero, while the two exterior vacuum currents are unrestricted. Only source \(x=0\) can yield this singleton. The unchanged full-source mixture therefore has
\[
 Q_0(C)=\frac{w_0G_{00}}{F_0}Q_{00}(C)
       =\frac3{N+6}>0.
\]
For \(f_k=\sqrt q\,F_k\) and the complete original tensor norm
\[
 T_0=4\sum_k f_k^2\|E_{Q_k}B_D\|_{\rm HS}^2,
\]
we have \(T_0>0\), since every root-0 component contains 0 and has diagonal entry \(q\). With the original current Gram
\(\Pi_0(k,D,E)=4f_k^2Q_k(D)Q_k(E)\langle B_D,B_E\rangle/T_0\),
\[
 \Pi_0(0,C,C)=\frac{9q}{4T_0}\tau_C>0.
 \tag{LSN5}
\]
No zero-Gram atom or source-selected experiment is used. The exact size of this positive atom is not a whole-average lower bound; cross-component contractions remain in the full tensor.

## 3. Exact finite-field leaf identities

Write \(\theta_j=\tanh h_j\) and, for each leaf,
\[
 \eta_j=\operatorname{atanh}(a\theta_j),\qquad
 \alpha_j=\frac{\tanh(h_j+J)+\tanh(h_j-J)}2
          =\frac{(1-a^2)\theta_j}{1-a^2\theta_j^2},
\]
\[
 \beta_j=\frac{\tanh(h_j+J)-\tanh(h_j-J)}2
         =\frac{a(1-\theta_j^2)}{1-a^2\theta_j^2}.
 \tag{LSN6}
\]
All denominators are positive. In particular
\[
 |\alpha_j|\le1,\qquad 0\le\beta_j\le a,\qquad
 \sum_{j=1}^N\alpha_j^2\beta_j^2\le Na^2.
\]
Conditionally on \(\sigma_v\), distinct leaves are independent and have means
\(\alpha_j+\beta_j\sigma_v\). Integrating leaf 0 shifts only the field at \(v\). Define the actual and deleted center means by
\[
 m=\tanh\!\left(h_v+\sum_{j=0}^N\eta_j\right),\qquad
 n=\tanh\!\left(h_v+\sum_{j=1}^N\eta_j\right),\qquad
 \delta=m-n.
\]
Putting \(z=a\theta_0=\tanh\eta_0\) gives
\[
 \delta=\frac{z(1-n^2)}{1+nz},\qquad
 |\delta|\le2a|\theta_0| .
 \tag{LSN7}
\]
For the inequality use
\((1-n^2)\le2(1-|n|)\le2(1-|n||z|)\) and
\(1+nz\ge1-|n||z|>0\).

Use normalized spin counting in every partition, with \(\zeta_D=Z_D(h)/Z_D(0)\). Summing 0 gives the exact ratio
\[
 \zeta_V=\cosh h_0\,\zeta_S(1+a\theta_0 n),\qquad
 R_C^2=\frac{1-\theta_0^2}{(1+a\theta_0 n)^2}
       \le\frac1{1-a^2}=\frac43.
 \tag{LSN8}
\]
Indeed,
\((1-a|\theta_0|)^2-(1-a^2)(1-\theta_0^2)
 =(|\theta_0|-a)^2\ge0\).
Thus \(R_C^4\le16/9\) for every field, uniformly in \(N\). This bound keeps the original ratio; no exterior or posterior normalization is dropped.

## 4. Exact moving blocks

Let \(r=(1,\beta_1,\ldots,\beta_N)^{\mathsf T}\), and let \(D\) be the diagonal matrix on \(S\) with \(D_{vv}=0\), \(D_{jj}=\alpha_j\beta_j\). If the center mean is \(u\), the conditional-variance formula gives the spin covariance on \(S\) as
\[
 K_0-2uD+(1-u^2)rr^{\mathsf T},
\]
where \(K_0\) is diagonal, has \(vv\) entry 0 and \(jj\) entry \(1-\alpha_j^2-\beta_j^2\). The full and deleted models have the same \(K_0,D,r\); only \(u=m\) or \(u=n\) changes. Therefore
\[
 (d_C)_S=\sqrt q\,\delta r,\qquad
 (\Delta_C)_{SS}=-2q\delta D-q\delta(m+n)rr^{\mathsf T},
\]
\[
 (H_C)_{SS}=-2q\delta D-q\delta(3m-n)rr^{\mathsf T}.
 \tag{LSN9}
\]
This retains the moving covariance and the complete mean-difference correction, including its factor 2.

Let \(m_0=E_h\sigma_0=\alpha_0+\beta_0m\). The remaining row and column are
\[
 (\Delta_C)_{00}=q(1-m_0^2),\quad
 (\Delta_C)_{0j}=q\beta_0(1-m^2)r_j\quad(j\in S),
\]
\[
 (H_C)_{00}=q(1-3m_0^2),\quad
 (H_C)_{0j}
     =q[\beta_0(1-m^2)-2m_0\delta]r_j .
 \tag{LSN10}
\]
The transposed entries are also included. These are direct conditional-covariance identities, not entrywise comparisons with the initial \(B_C\).

## 5. Pointwise Hilbert–Schmidt growth

Fix any finite \(H\ne0\), put \(\theta=\tanh H\), and choose
\[
 h_0=H,\qquad h_v=-\operatorname{atanh}(a\theta),\qquad
 h_j=0\quad(1\le j\le N).
\]
Then \(r=r_0,D=0,m=0,n=-a\theta,\delta=a\theta\). Equations LSN8–9 give
\[
 (\Delta_C)_{SS}=qa^2\theta^2r_0r_0^{\mathsf T},\qquad
 (H_C)_{SS}=-qa^2\theta^2r_0r_0^{\mathsf T},\qquad
 R_C^2=\frac{1-\theta^2}{(1-a^2\theta^2)^2}.
\]
The complete norm is at least the norm of this \(SS\) block. For either \(K_C=\Delta_C\) or \(H_C\), LSN4 and \(a=1/2\) yield
\[
 \frac{R_C^4\|K_C\|_{\rm HS}^2}{\tau_C}
 \ \ge\
 \frac{(1-\theta^2)^2}{(1-\theta^2/4)^4}
 \frac{\theta^4(N+4)^2}{32(N+12)}
 \longrightarrow\infty.
 \tag{LSN11}
\]
The fields \(H,-\operatorname{atanh}(a\theta),0\) themselves do not grow with \(N\). This excludes a uniform deterministic Hilbert–Schmidt replacement by a finite multiple of the initial norm, even with the original likelihood factor included and \(\rho\le1\). The degree of the star grows; it is not a counterexample on the fixed cubic graph.

## 6. A scalar marginal estimate under the actual law

In the original zero-field star, the one spin \(\sigma_0\) is unbiased. Hence its actual field has exactly the marginal law
\[
 h_0(t)=v_*\mathcal S+\sqrt{v_*}\,Z,\qquad v_*=qt,
\]
where \(\mathcal S\) is unbiased and \(Z\) is independent standard Gaussian. No independence of \(\sigma_0\) from the other physical spins is claimed or needed. Define
\(p(v_*)=E\tanh^2(v_*\mathcal S+\sqrt{v_*}Z)\). Then
\[
 p(v_*)\le v_*,\qquad E_{\rm actual}\delta^2\le4a^2qt=qt.
 \tag{LSN12}
\]
For completeness, observe the one-spin process \(Y_v=v\mathcal S+B_v\). Its posterior mean is \(M_v=\tanh Y_v\), since the two signal likelihoods have ratio \(e^{2Y_v}\). In its observation filtration,
\(dY_v=M_v\,dv+dW_v\). Applying Itô to \(\tanh\), the drift cancels and
\(dM_v=(1-M_v^2)dW_v\). Since all coefficients are bounded,
\[
 p'(v)=E(1-M_v^2)^2\le1,\qquad p(0)=0.
\]
This proves the first inequality, and LSN7 proves the second. The scalar identity is also the one-spin estimate recorded in the existing ALB package; it is explicitly rederived here. It is applied only as a marginal estimate inside the unchanged full actual experiment.

## 7. Uniform actual matrix payment

Let \(\|K\|_{\mathrm{row}\,0}^2=|K_{00}|^2+
2\sum_{j\in S}|K_{0j}|^2\), so the full squared norm splits exactly into this quantity and \(\|K_{SS}\|_{\rm HS}^2\). Since \(\|r\|^2\le1+Na^2\), LSN10 gives
\[
 \|\Delta_C\|_{\mathrm{row}\,0}^2
 \le q^2+2q^2a^2(1+Na^2)=\tau_C.
\]
Also \(|1-3m_0^2|\le2\), while
\[
 |\beta_0(1-m^2)-2m_0\delta|
 \le a+4a|\theta_0|\le5a.
\]
Thus
\[
 \|H_C\|_{\mathrm{row}\,0}^2
 \le4q^2+50q^2a^2(1+Na^2)\le25\tau_C.
 \tag{LSN13}
\]
These row estimates are deterministic for every finite field.

For the \(SS\) blocks, use only
\(\|D\|_{\rm HS}^2\le Na^2\),
\(\|rr^{\mathsf T}\|_{\rm HS}^2=\|r\|^4\le(1+Na^2)^2\),
\(|m+n|\le2\), \(|3m-n|\le4\), and
\(\|X+Y\|^2\le2\|X\|^2+2\|Y\|^2\). Equation LSN9 then gives
\[
 \|(\Delta_C)_{SS}\|_{\rm HS}^2
 \le8q^2\delta^2[Na^2+(1+Na^2)^2],
\]
\[
 \|(H_C)_{SS}\|_{\rm HS}^2
 \le q^2\delta^2[8Na^2+32(1+Na^2)^2].
 \tag{LSN14}
\]
Average these pointwise bounds in the same actual joint law and use LSN12. For \(a=1/2,q=2/(N+3)\), dividing by LSN4 gives exactly the following upper bounds:
\[
 \frac{E\|(\Delta_C)_{SS}\|_{\rm HS}^2}{\tau_C}
 \le8t\,\frac{N^2+12N+16}{(N+3)(N+12)}
 \le8t,
\]
\[
 \frac{E\|(H_C)_{SS}\|_{\rm HS}^2}{\tau_C}
 \le32t\,\frac{N^2+9N+16}{(N+3)(N+12)}
 \le32t.
 \tag{LSN15}
\]
Both last inequalities follow by subtracting the displayed numerator from
\((N+3)(N+12)=N^2+15N+36\), for every \(N\ge1\).

Finally the pointwise original likelihood bound \(R_C^4\le16/9\) in LSN8 multiplies the sum of LSN13 and LSN15. This proves both bounds LSN3 without splitting the two replica factors into independent observations, replacing actual by annealed law, or conditioning on a different physical sample. At \(t=0\) every field is zero; the same inequalities hold directly without a positive-density convention.

## 8. Interpretation and limits of the theorem

The uniform expectation in LSN3 coexists with the pointwise divergence LSN11 because the actual field at the deleted leaf has the original rate \(q=2/(N+3)\). Its relevant squared scalar shift has expectation at most \(qt\); multiplying the rank-one \(SS\) response by this bound pays the growing matrix norm. This is an explicit use of the original actual observation law.

The theorem is restricted to a single deleted leaf in this finite star family. It does not control all current components, all component pairs, all roots, or the complete original \(Q_k\) means before squaring. In particular a bound by \(\tau_C\) does not replace the original pair denominator \(g_k(C,D)\), nor does it remove an unproved inverse-Gram or component-averaging cost. The positive original atom in LSN5 is a scope check only.

This result does not prove the desired original full fourth-tensor upper, marked curvature on general graphs, MC9, or any new infinite-volume, complete-record, fixed-\(R\), real-mesh, moment or conformal passage. It does not contradict the prior finite-forest whole-average bounds. All original target requirements remain unchanged and OPEN.

The proof is finite analytic algebra and a bounded one-spin Itô computation. No mathematical program, simulation, CAS or numerical scan was used. The original component/current/Gram definitions are inherited from RP; the scalar marginal fact is rederived and credited above. A separate source ledger and author freeze bind this exact text before a complete independent nonauthor review.
