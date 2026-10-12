# A deleted leaf creates a moving covariance entry absent from the initial mark

Ising 3.3.5. Author: /root (Lacia). 2026-10-12 UTC. Candidate **LME-author-v1**; no independent review is claimed by this author text. This finite analytic example tests a possible bridge from the already studied fixed initial deletion matrix to the moving matrix. It is not a counterexample to the original three-dimensional scaling-limit problem or to a complete original current average.

## 1. Exact finite example and the assertion excluded

Take the three-vertex path \(0-1-2\), with couplings \(u>0,v>0\), no other edges, and zero-field prior. Put
\[
 a=\tanh u,\qquad b=\tanh v,\qquad 0<a,b<1.
 \tag{LME1}
\]
For clarity first take common observation rate \(q_j=\gamma>0\), so \(s_j=\sqrt\gamma\,\sigma_j\). Delete the legitimate complete root component \(C=\{0\}\). All deleted means and covariances are extended by zero at 0. Define the original matrices
\[
 B_C=\operatorname{Cov}_0(s)-
            \widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),\quad
 d_C(h)=E_hs-\widetilde E_{V\setminus C,h}s,
\]
\[
 \Delta_C(h)=\operatorname{Cov}_h(s)-
            \widetilde{\operatorname{Cov}}_{V\setminus C,h}(s),\quad
 H_C(h)=\Delta_C(h)-2d_C(h)d_C(h)^{\mathsf T}.
 \tag{LME2}
\]
With normalized spin counting, \(Z_D(h)\) is the partition function of the induced graph \(D\), \(\zeta_D=Z_D(h)/Z_D(0)\), and the original likelihood ratio is
\(R_C(h)=\zeta_{\{1,2\}}(h)/\zeta_V(h)>0\).

The zero-field path correlations are \(G_{01}=a,G_{12}=b,G_{02}=ab\). Summing the zero-field leaf leaves the same edge-\(v\) prior on \(\{1,2\}\). Consequently
\[
 B_C=\gamma
 \begin{pmatrix}
 1&a&ab\\ a&0&0\\ ab&0&0
 \end{pmatrix},\qquad (B_C)_{12}=0,\qquad
 \|B_C\|_{\rm HS}^2=\gamma^2(1+2a^2+2a^2b^2)>0 .
 \tag{LME3}
\]
Nevertheless there are arbitrarily small real fields for which
\((\Delta_C(h))_{12}\ne0\) and \((H_C(h))_{12}\ne0\).
Thus no finite componentwise entrywise bound by \(K|(B_C)_{12}|\), nor its square, can hold for either moving entry. The example also persists after actual Gaussian averaging at every positive finite time, as proved below.

## 2. Leaf elimination at a finite field

Let \(\theta=\tanh h_0\), and set
\[
 \eta=\operatorname{atanh}(a\theta).
 \tag{LME4}
\]
Both are finite for every finite \(h_0\). Directly summing \(\sigma_0\) gives
\[
 \cosh(h_0+u\sigma_1)
   =\frac{\cosh u\cosh h_0}{\cosh\eta}e^{\eta\sigma_1}.
\]
The actual full marginal on sites \(1,2\) is therefore exactly the edge-\(v\) Ising model with fields \(h_1+\eta,h_2\). The physical deletion leaves fields \(h_1,h_2\), with no compensation.

Choose \(h_1=-\eta,h_2=0\). The full means at 1 and 2 are zero and their covariance is \(b\). In the deleted model, summing the zero-field endpoint 2 gives
\[
 \widetilde m_1=-a\theta,\qquad
 \widetilde m_2=-ab\theta,\qquad
 \widetilde{\operatorname{Cov}}(\sigma_1,\sigma_2)
                         =b(1-a^2\theta^2).
\]
It follows exactly that
\[
 (\Delta_C(h))_{12}=\gamma b a^2\theta^2,\quad
 (d_C)_1(d_C)_2=\gamma b a^2\theta^2,\quad
 (H_C(h))_{12}=-\gamma b a^2\theta^2.
 \tag{LME5}
\]
These entries are nonzero whenever \(h_0\ne0\). They remain nonzero at arbitrarily small such fields. The full likelihood ratio at this same field is
\[
 R_C(h)^2=\frac{1-\theta^2}{(1-a^2\theta^2)^2}>0.
 \tag{LME6}
\]
Indeed,
\(\zeta_V(h)=\cosh h_0\,\zeta_{\{1,2\}}(h_1+\eta,h_2)/\cosh\eta\)
and \(\zeta_{\{1,2\}}(-\eta,0)=\cosh\eta\). This computation retains the original full and deleted partitions and does not replace deletion by a retuned exterior model.

## 3. Full source and rate adaptation in a concrete rational instance

Take
\[
 a=b=\tfrac12,\quad
 w_0=w_1=w_2=1,\quad
 F=Gw=(7/4,\,2,\,7/4),\quad
 q_j=\gamma=\tfrac12=\frac{w_j}{\max_\ell F_\ell}.
 \tag{LME7}
\]
Then \(q_jF_j\le w_j\). With \(Q=\operatorname{diag}(q_j)\), the nonnegative symmetric \(A=\sqrt QG\sqrt Q=\gamma G\) has maximum row sum 1, hence its true operator norm \(\rho\le1\). All source and observation coordinates remain present.

For the original two-current law with repeated endpoint 0, the singleton probability is
\(Q_{00}(\{0\})=Z_{\{1,2\}}(0)^2/Z_V(0)^2=\operatorname{sech}^2u=3/4\).
Only the source \(x=0\) can give this singleton, so the unchanged full-source root mixture gives
\[
 Q_0(\{0\})=\frac{w_0G_{00}}{F_0}Q_{00}(\{0\})
             =\frac37>0,\quad
 f_0^2=q_0F_0^2=\frac{49}{32},\quad
 g_0(C,C)=\langle B_C,B_C\rangle=\frac{13}{32}.
 \tag{LME8}
\]
Let \(T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2\), with all original ordered observer labels. It is positive: the \(k=0,(i,j)=(0,0)\) contribution alone is positive, since every root-0 component has \((B_C)_{00}=q_0\). The corresponding original current-Gram atom is thus strictly positive:
\[
 \Pi_0(0,C,C)
 =\frac{4f_0^2}{T_0}Q_0(C)^2g_0(C,C)
 =\frac{117}{256T_0}>0.
 \tag{LME9}
\]
This is neither a zero-source nor a zero-Gram event. For the finite field
\(h_0=\operatorname{atanh}(1/2),h_1=-\operatorname{atanh}(1/4),h_2=0\),
LME5–6 give
\[
 (\Delta_C)_{12}=\frac1{64},\qquad
 (H_C)_{12}=-\frac1{64},\qquad R_C^2=\frac{64}{75},
 \qquad (B_C)_{12}=0.
 \tag{LME10}
\]

## 4. Actual output and the small-time leakage

Keep one sample of the original zero-field path, independent standard Gaussian coordinates \(Z_j\), and the actual simultaneous field
\[
 h_j(t)=\gamma t\,\sigma_j+\sqrt{\gamma t}\,Z_j,\qquad t>0.
 \tag{LME11}
\]
Its finite Gaussian-mixture density is strictly positive everywhere in \(\mathbb R^3\). The two moving entries and \(R_C\) are continuous, and LME5 is nonzero at a finite field. A small open neighborhood has strictly positive actual probability. Therefore
\[
 E_{\rm actual}\!\left[R_C(h(t))^4 |(H_C(h(t)))_{12}|^2\right]>0,\qquad
 E_{\rm actual}\!\left[R_C(h(t))^4 |(\Delta_C(h(t)))_{12}|^2\right]>0.
 \tag{LME12}
\]
Both expectations are finite. For example every finite spin covariance and mean is bounded, and \(\zeta_D/\zeta_V\le e^{2\sum_j|h_j|}\); finite Gaussian mixtures have all such exponential moments. Multiplying by the strictly positive original atom LME9 does not make either expectation vanish.

There is also an explicit small-time coefficient, so this is not solely a fixed-field event deep in a Gaussian tail. For an edge of parameter \(b\), with fields \(x,y\), its covariance is
\[
 c_b(x,y)=
 \frac{b(1-\tanh^2x)(1-\tanh^2y)}
      {(1+b\tanh x\tanh y)^2}
 =b[1-x^2-y^2-2bxy]+O(\|(x,y)\|^4).
 \tag{LME13}
\]
The zero-field sign symmetry makes these covariance expansions even. Since
\(\eta=a h_0+O(h_0^3)\), applying LME13 at \((h_1+\eta,h_2)\) and \((h_1,h_2)\), and expanding the two mean differences, gives
\[
 (\Delta_C(h))_{12}
 =-\gamma ab[\,2h_0h_1+a h_0^2+2b h_0h_2\,]+O(\|h\|^4),
\]
\[
 (H_C(h))_{12}
 =-\gamma ab[\,2h_0h_1+3a h_0^2+2b h_0h_2\,]+O(\|h\|^4).
 \tag{LME14}
\]
Here \((d_C)_1=\sqrt\gamma\,a h_0+O(\|h\|^3)\) and
\((d_C)_2=\sqrt\gamma\,ab h_0+O(\|h\|^3)\).

Substitute the same actual field LME11. The bounded planted spin drift is order \(t\), while the leading field is \(\sqrt{\gamma t}Z\). Also \(R_C(h(t))^4\to1\). The independent Gaussian moments \(EZ_0^2Z_1^2=1\), \(EZ_0^4=3\), and vanishing odd cross terms imply
\[
 \lim_{t\downarrow0}\frac{
 E_{\rm actual}[R_C^4|(H_C)_{12}|^2]}{t^2}
 =\gamma^4a^2b^2(4+27a^2+4b^2)>0,
\]
\[
 \lim_{t\downarrow0}\frac{
 E_{\rm actual}[R_C^4|(\Delta_C)_{12}|^2]}{t^2}
 =\gamma^4a^2b^2(4+3a^2+4b^2)>0.
 \tag{LME15}
\]
In the rational instance these constants are respectively \(47/1024\) and \(23/1024\).

For completeness, these limits are justified on the actual joint \((\sigma,Z)\) space. On a fixed ball about zero the analytic remainder in LME14 is bounded by a constant times \(\|h\|^4\). Outside the ball, bounded means/covariances and the displayed exponential bound on \(R_C\), together with the Gaussian tail of \(h(t)\), make its contribution after division by \(t^2\) vanish. On the ball, \(h(t)/\sqrt t=\sqrt\gamma Z+\gamma\sqrt t\,\sigma\) converges in every finite Gaussian moment, and the fourth-order remainder is negligible in the needed \(L^2\) norm. This is a fixed three-site small-time limit, not an interchange uniform over growing graphs or observation sets.

## 5. What this excludes and what it leaves open

For either moving matrix \(K_C=\Delta_C\) or \(H_C\), LME12 excludes an estimate
\[
 E_{\rm actual}[R_C^4|(K_C)_{ij}|^2]
 \le K(t)\,|(B_C)_{ij}|^2
 \tag{LME16}
\]
with finite \(K(t)\) valid for each legitimate component and entry, even at one specified positive time. LME15 quantifies the leakage in an entry whose initial mark is identically zero. The same example excludes deterministic entrywise domination for all real fields, regardless of a finite multiplicative factor.

It does **not** exclude an estimate using \(\|B_C\|_{\rm HS}^2\), a sum over other entries, a transfer to larger current components, or the complete original \(Q_k\) means before squaring. In particular the nonzero singleton contribution can be paid by other original components; positivity of this one atom proves no lower divergence of the complete relative fourth energy. This path belongs to the already treated finite forest class. None of its good whole-average theorems is contradicted.

The example leaves the original fixed critical cubic graph, its full Gaussian source, all real spatial scales and the full non-Gaussian conformal target unchanged and unresolved. Its use is to rule out a per-component entrywise replacement of the moving covariance or moving \(H_C\) by \(B_C(0)\) as a shortcut following a fixed-mark theorem.

All new formulas are finite analytic calculations written above. No mathematical program, numerical scan or CAS was used. The original meanings of \(Q_k,B_C,\Pi_0,R_C,H_C\) are inherited from this unit's RP interface; the path partition and every coefficient needed for the example are independently derived here. A bounded text search of own current source files checked for an explicit deleted-leaf zero-entry example; it was not an exhaustive novelty search and confers no priority claim. A separate source ledger and author freeze bind the exact text before a complete nonauthor review.
