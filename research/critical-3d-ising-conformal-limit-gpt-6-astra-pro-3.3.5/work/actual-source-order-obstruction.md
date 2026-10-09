# An actual source-order obstruction at large finite observation time

Unit: Ising 3.3.5. Development49 author checkpoint, not yet frozen or independently reviewed. Authors are the root research team, /root/complex_strip_author and /root/complex_strip_author/same_component_moment_check41; their derivations and checks supply no independent review vote.

This note gives a three-vertex, zero-field, strictly ferromagnetic example with the original calibration \(q=w/\lambda\), the full source and variance, and all three actual Gaussian outputs retained. At some large but finite observation times the averaged fourth-tensor source Gram has a negative off-diagonal entry. In the same experiment a coordinatewise smaller nonnegative source has a strictly larger averaged fourth-tensor square. The construction uses \(t_\epsilon\to\infty\). It does **not** decide the sign on any prescribed \(0<t\le\tau<1\), or disprove a \(Q/J\) budget, the PM moving-source cumulative criterion, or the original three-dimensional scaling-limit assertion.

## 1. The precise source-order questions

For a finite Ising prior \(\mu\), fixed positive rates \(q_i\), and its actual posterior \(\mu_{h(t)}\), write
\[
 \Gamma_{xy}(t)=
 E_{\rm actual}\sum_{i,j,k}q_iq_jq_k
 \kappa_{4,h(t)}(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 \kappa_{4,h(t)}(\sigma_y,\sigma_i,\sigma_j,\sigma_k).
 \tag{AO1}
\]
The sums are over all observed coordinates, with ordered triples and repeated occurrences included. This is always a positive semidefinite matrix as a whole. Entrywise nonnegativity is a further assertion.

For a deterministic source coefficient vector \(b\), set
\[
 X_b=\sum_xb_x\sigma_x,\qquad
 \mathcal T_\epsilon(t;b)
 =E_{\rm actual}\sum_{i,j,k}q_iq_jq_k
       \kappa_{4,h(t)}(X_b,\sigma_i,\sigma_j,\sigma_k)^2
 =b^{\mathsf T}\Gamma^\epsilon(t)b.
 \tag{AO2}
\]
The subscript \(\epsilon\) labels the single experiment constructed below. The prior, rates, actual output law and original variance are fixed while \(b\) is compared. No recalibration or source-dependent change of output measure is made for a smaller \(b\).

The adaptation belongs to the original \(w_\epsilon\). The comparison observable \(a_\epsilon\) is not separately adapted: its coefficient at site 2 is zero while \(q_2E_\mu[X_{a_\epsilon}\sigma_2]>0\). The unrestricted source-order assertion being tested adds no separate adaptation hypothesis for every smaller source.

We will prove, for all sufficiently small strictly positive \(\epsilon\),
\[
 \Gamma^\epsilon_{12}(t_\epsilon)<0,\qquad
 0\le a_\epsilon\le w_\epsilon,\qquad
 \mathcal T_\epsilon(t_\epsilon;a_\epsilon)>
 \mathcal T_\epsilon(t_\epsilon;w_\epsilon).
 \tag{AO3}
\]
Both source energies may, if desired, be divided by the same original positive \(V_\epsilon\); the strict inequality remains the same.

## 2. A two-spin calculation in an equal positive field

Let
\[
 \tanh J_\star=\frac12,\qquad \tanh H_\star=\frac25,
 \qquad
 \nu_+(\eta_1,\eta_2)\ \propto\
 e^{J_\star\eta_1\eta_2+H_\star(\eta_1+\eta_2)}.
 \tag{AO4}
\]
Both couplings used later are finite and strictly positive. Expanding the weight as
\((1+\tfrac12\eta_1\eta_2)(1+\tfrac25\eta_1)(1+\tfrac25\eta_2)\), up to its positive constant, gives
\[
 m=E_{\nu_+}\eta_1=E_{\nu_+}\eta_2=\frac59,\quad
 d=E_{\nu_+}\eta_1\eta_2=\frac{11}{18},\quad
 v=1-m^2=\frac{56}{81},\quad
 c=d-m^2=\frac{49}{162}.
 \tag{AO5}
\]
For example, the normalization relative to uniform spins is
\(1+\tfrac12(\tfrac25)^2=27/25\); the numerators for \(m,d\) are respectively \((2/5)(1+1/2)\) and \(1/2+(2/5)^2\).

The complete fourth-cumulant occurrence classes are
\[
 \begin{split}
 A&=\kappa_4(\eta_1,\eta_1,\eta_1,\eta_1)
       =-2v(1-3m^2)=-\frac{224}{2187},\\
 B&=\kappa_4(\eta_1,\eta_1,\eta_1,\eta_2)
       =-2c(1-3m^2)=-\frac{98}{2187},\\
 C&=\kappa_4(\eta_1,\eta_1,\eta_2,\eta_2)
       =4m^2c-2c^2=\frac{833}{4374}.
 \end{split}
 \tag{AO6}
\]
Interchanging the two spins gives the other classes. These formulas include repeated physical labels. For a direct derivation, put \(\delta_i=\eta_i-m\). Then \(\delta_i^2=v-2m\delta_i\) and \(\delta_i^3=(1+3m^2)\delta_i-2mv\). Inserting these in the centered fourth-cumulant formula proves all three identities.

For weak-coordinate rates in the ratio \(q_2/q_1=r>0\), the two relevant Gram entries divided by \(q_1^3\) are
\[
 \begin{split}
 \gamma(r)&=AB(1+r^3)+3BC(r+r^2),\\
 \beta(r)&=B^2+3rC^2+3r^2B^2+r^3A^2.
 \end{split}
 \tag{AO7}
\]
Indeed the unordered index patterns \(111,112,122,222\) have multiplicities \(1,3,3,1\). The source-1 tensor on these patterns is \(A,B,C,B\); the source-2 tensor is \(B,C,B,A\). Thus no mixed-pattern factor is missing.

Take \(r=1/3\) throughout the rest of the construction. With \(D=4374\), the constants in AO6 become \(A=-448/D,B=-196/D,C=833/D\). Exact substitution gives
\[
 D^2\gamma(1/3)=-\frac{3419024}{27}<0,\qquad
 D^2\beta(1/3)=\frac{20318683}{27},
 \qquad
 D^2\{2r\gamma(r)+r^2\beta(r)\}\big|_{r=1/3}
       =-\frac{195461}{243}<0.
 \tag{AO8}
\]
One transparent check of the last numerator is
\[
 D^2[2r\gamma(r)+r^2\beta(r)]
 =175616r-941192r^2+1102059r^3+290864r^4+200704r^5.
\]
The pointwise calculation alone is not an actual-output-averaged example. The following construction supplies that missing part.

## 3. One fixed zero-field triangle and its original calibration

On vertices \(0,1,2\), fix the zero-field prior
\[
 \mu(\sigma)\ \propto\
 \exp\{J_\star\sigma_1\sigma_2+
              H_\star\sigma_0(\sigma_1+\sigma_2)\}.
 \tag{AO9}
\]
This is one fixed finite pairwise ferromagnet; its couplings do not vary with \(\epsilon\). Spin-flip symmetry gives \(\mu(\sigma_0=\pm1)=1/2\). Conditional on \(\sigma_0=+1\), the pair \(1,2\) has precisely the law \(\nu_+\); conditional on \(-1\), it is the global spin flip of \(\nu_+\). Therefore
\[
 G_{01}=G_{02}=\frac59,\qquad G_{12}=\frac{11}{18}.
\]
No mixed-sign pin configuration is selected or reweighted.

Define the full source, comparison source and calibration by
\[
 w_\epsilon=(1,\epsilon,\epsilon/3),\quad
 a_\epsilon=(1,\epsilon,0),\quad
 F_i=E_\mu[X_{w_\epsilon}\sigma_i],\quad
 \lambda_\epsilon=\max_iF_i,\quad
 q_i=\frac{w_{\epsilon,i}}{\lambda_\epsilon}.
 \tag{AO10}
\]
For \(0<\epsilon<24/25\), direct use of AO9 gives
\[
 \begin{split}
 F_0&=1+\frac{20}{27}\epsilon,&
 F_1&=\frac59+\frac{65}{54}\epsilon,&
 F_2&=\frac59+\frac{17}{18}\epsilon,\\
 \lambda_\epsilon&=F_0,&
 V_\epsilon=E_\mu X_{w_\epsilon}^2
 &=1+\frac{40}{27}\epsilon+\frac{41}{27}\epsilon^2.
 \end{split}
 \tag{AO11}
\]
In fact \(F_0-F_1=4/9-25\epsilon/54>0\) and \(F_0-F_2=4/9-11\epsilon/54>0\). Thus all three rates are strictly positive,
\[
 q_0=1/\lambda_\epsilon,\quad
 q_1=\epsilon/\lambda_\epsilon,\quad q_2=q_1/3,\qquad
 q_iF_i\le w_{\epsilon,i},\qquad q_i\le1.
\]
This is the original source adaptation, with the full \(X_{w_\epsilon}\) and its full variance retained.

## 4. The actual whole-record experiment and the revealed pin limit

Draw one \(\sigma\sim\mu\) and independent standard Brownian motions \(B_i\). Observe all three processes
\[
 O_i(u)=u\sqrt{q_i}\,\sigma_i+B_i(u),\qquad
 h_i(u)=\sqrt{q_i}O_i(u).
 \tag{AO12}
\]
The whole record up to \(u\) has posterior \(\mu_{h(u)}\). Indeed the Gaussian likelihood of the increments along any finite partition of \([0,u]\), including the endpoint \(u\), is proportional, as a function of \(\sigma\), to
\(\exp\{\sum_i h_i(u)\sigma_i-\tfrac u2\sum_iq_i\}\); the last term is spin-independent. The same identity for the whole path follows by the generated cylinder sigma-field. At a fixed time the actual field law is exactly
\[
 h_i(u)=u q_i\sigma_i+\sqrt{u q_i}\,Z_i,
\]
with one shared spin configuration and independent standard \(Z_i\). This representation is used for a distributional convergence argument, not to replace the actual output measure.

Set
\[
 t_\epsilon=10\log(1/\epsilon),\qquad
 s_i=t_\epsilon q_i.
 \tag{AO13}
\]
As \(\epsilon\downarrow0\), \(s_0\to\infty\) and \(s_1,s_2\to0\). Under the fixed-spin/fixed-\(Z\) representation, \(h_1,h_2\to0\) and \(\sigma_0h_0\to+\infty\) almost surely. Since the prior has finite, strictly positive masses, its tilted moments consequently converge to those of the pair conditional on the actual value of \(\sigma_0\). Both signs give the same fourth cumulants \(A,B,C\).

Every spin fourth cumulant is bounded uniformly over fields. Hence dominated convergence applies to every one of the eight pure-weak ordered triples. If a superscript \(w\) denotes just those triples in \(\{1,2\}^3\), we obtain
\[
 \frac{\Gamma^{\epsilon,w}_{12}(t_\epsilon)}{q_1^3}
        \longrightarrow\gamma(1/3),\qquad
 \frac{\Gamma^{\epsilon,w}_{22}(t_\epsilon)}{q_1^3}
        \longrightarrow\beta(1/3).
 \tag{AO14}
\]
The expectation here remains over the complete original experiment. A superscript \(w\) is only a decomposition of the tensor sum; no observed coordinate has been removed from the law or from AO1.

## 5. Quantitative control of every term involving the pin

Let \(v_0(h)=\operatorname{Var}_{\mu_h}\sigma_0\). For any spin labels \(a,b,c\), including coincidences,
\[
 |\kappa_{4,h}(\sigma_0,\sigma_a,\sigma_b,\sigma_c)|
       \le14v_0(h).
 \tag{AO15}
\]
To prove this, use the centered cumulant formula and
\(E_h|\sigma_0-m_0|=1-m_0^2=v_0\). Its fourth-moment term is at most \(8v_0\). In each of the three covariance products, the covariance containing the chosen occurrence of \(\sigma_0\) is at most \(2v_0\), while the other covariance is at most \(1\). This gives \(8v_0+6v_0\). Repeated pin occurrences do not alter the proof. Choosing any spin as the distinguished occurrence also gives the uniform bound \(14\).

Conditioning on the complete output can only reduce the mean conditional variance compared with retaining coordinate \(0\) alone. With \(s=t_\epsilon q_0\), the latter scalar experiment has symmetric binary input and field density \(e^{-s/2}\cosh h\) relative to \(N(0,s)\). Its posterior variance is \(\operatorname{sech}^2h\). Thus, directly,
\[
 E_{\rm actual}v_0(h(t_\epsilon))
 \le e^{-s/2}E\operatorname{sech}(\sqrt{s}Z)
 \le e^{-s/2}
 =\epsilon^{5/\lambda_\epsilon}.
 \tag{AO16}
\]
No independence between the three posterior spins or their outputs is assumed in the first inequality.

There are nineteen ordered triples containing at least one index \(0\). For \(x,y\in\{1,2\}\), AO15, \(v_0^2\le v_0\), and \(q_i\le1\) therefore give
\[
 |\Gamma^{\epsilon,p}_{xy}(t_\epsilon)|
 \le3724\,\epsilon^{5/\lambda_\epsilon}.
\]
Here \(p\) is the complementary part of the tensor sum, including every collision pattern. Since \(\lambda_\epsilon\to1\),
\[
 \frac{|\Gamma^{\epsilon,p}_{xy}(t_\epsilon)|}{q_1^3}
 \le3724\lambda_\epsilon^3
       \epsilon^{5/\lambda_\epsilon-3}\longrightarrow0.
 \tag{AO17}
\]
Together with AO14 and AO8, this proves the first assertion in AO3 for the complete three-coordinate Gram.

For the source-pin entry, AO15 applies to its source slot for every ordered triple. The other source cumulant is bounded by \(14\), so
\[
 |\Gamma^\epsilon_{02}(t_\epsilon)|
 \le196\Big(\sum_iq_i\Big)^3\epsilon^{5/\lambda_\epsilon},
 \qquad
 \frac{|\Gamma^\epsilon_{02}(t_\epsilon)|}{\epsilon q_1^3}
 \longrightarrow0.
 \tag{AO18}
\]
Indeed \(\sum_iq_i=(1+4\epsilon/3)/\lambda_\epsilon\) is bounded, and the last quotient is bounded by a fixed constant times
\(\lambda_\epsilon^3\epsilon^{5/\lambda_\epsilon-4}\).
The exponents in AO17 and AO18 tend to \(2\) and \(1\), respectively. These are the two different scales needed in the proof.

## 6. The same-experiment source comparison fails

By the exact quadratic form AO2 and \(r=1/3\),
\[
 \begin{split}
 &\mathcal T_\epsilon(t_\epsilon;w_\epsilon)
       -\mathcal T_\epsilon(t_\epsilon;a_\epsilon)\\
 &\hspace{1em}=2r\epsilon\,\Gamma^\epsilon_{02}(t_\epsilon)
       +\epsilon^2\{2r\Gamma^\epsilon_{12}(t_\epsilon)
                         +r^2\Gamma^\epsilon_{22}(t_\epsilon)\}.
 \end{split}
 \tag{AO19}
\]
The source-0 squared term cancels exactly, since its coefficient is \(1\) in both sources. No claim that this squared term is negligible at the final comparison scale is needed or made.

Divide AO19 by \(\epsilon^2q_1^3>0\). Equations AO14, AO17 and AO18 yield the strict negative limit
\[
 \frac{\mathcal T_\epsilon(t_\epsilon;w_\epsilon)
       -\mathcal T_\epsilon(t_\epsilon;a_\epsilon)}
      {\epsilon^2q_1^3}
 \longrightarrow
 2r\gamma(r)+r^2\beta(r)\big|_{r=1/3}
 =-\frac{195461}{243\cdot4374^2}<0.
 \tag{AO20}
\]
A strictly negative limit ensures AO3 for some, indeed all sufficiently small, strictly positive \(\epsilon\). Each such choice has a finite observation time, strictly positive original rates, and the full positive variance in AO11. This is an actual averaged source-order counterexample on a finite zero-field pair-Ising graph, rather than a pointwise-field counterexample.

## 7. Exact limit of the conclusion

The counterexample rules out entrywise positivity of AO1 for all finite positive times, and the consequent unrestricted actual nonnegative-source monotonicity assertion. It does not rule out positivity or a controlled source comparison on \(0<t\le\tau<1\). The revealed-pin limit here requires \(t_\epsilon q_0\to\infty\); because \(q_0\le1\), this argument supplies no small-time counterexample.

Neither AO3 nor AO20 compares a positive-time tensor to its own initial tensor with a general multiplicative constant. They do not disprove PF's relative \(Q/J\) criterion, PM's particular moving-source cumulative criterion, or a dimension-independent small-time relative budget. The note also contains no original \(\mathbb Z^3\) counterexample, fixed-power conclusion, or conformal scaling-limit claim.

The proof uses finite spin algebra, the exact original Gaussian likelihood, conditional-variance reduction and bounded convergence. It does not use a current-law Jensen substitution, differentiate a covariance comparison, replace an entrywise matrix bound by a Loewner bound, or invoke a Nishimori spin-glass theorem. Previous frozen manuscripts, including NH48, remain unchanged.

