# Integer radial pinning, Wick matchings, and zero-carried variance

Unit **Ising 3.3.7**, batch **007**. Date **2026-10-09 UTC**. Author: **radial_matching007**. Root proposed the volume-uniform Gaussian-variance estimate in Section 5; the author supplies the proof, constants, and counterexample to a stronger interpretation. **Research manuscript; nonauthor review pending.**

The starting repository snapshot supplied by root is 3b9e1c32f0f16780ef15d6362e03fcaba241851e. The complete repository guide, ENTRY.md, input/problem.md, and input/README.md were read. No AGENTS2, other-unit file, or existing published file was modified.

## 1. Result and model boundary

At every even integer pinning strength, both radial paths of batch 006 admit an exact finite matching representation. Its dimer weights are entries of a massive Gaussian covariance; its monomer variables are that covariance applied to the magnetic source. The classical deletion-ratio proof of the multivariate Heilmann–Lieb theorem therefore proves a Lee–Yang half-plane property for the **continuous pinned field** at these parameters. This is not an annealed-sign Lee–Yang claim.

There is a quantitative original-coupling consequence. At \(t=2n\), for every finite containing set and every nonnegative source, the explicit Gaussian factor accounts for at most \(O_{\beta_c}(n^{-1})\) of the pinned field's variance. Almost all variance is consequently carried by the matching zero factors, uniformly before a volume or source-scale limit. The remaining non-Gaussian amplitude is their concentration, not their total mass. An exact independent-site triangular array has vanishing Gaussian factor and a Gaussian limit, so this distinction is necessary.

The representation is a new interface for this unit, not a new general matching-polynomial or Lee–Yang theorem. No positive-time criticality, whole-path Lee–Yang property, uniform original-Ising fourth-deficit lower bound, spin exponent, full real-mesh field limit, OS/clustering theorem for that limit, or Möbius covariance is obtained. The complete original target remains **OPEN**.

## 2. The exact Wick-matching dictionary

Let \(V\) be finite and
\[
 Q=D-J>0,\qquad D_{xx}=d_x>0,\quad J_{xy}=J_{yx}\ge0,\quad J_{xx}=0.
 \tag{RM1}
\]
The two paths under consideration are [GC23](gaussian-cluster.md) and [PT3](pinning-tangent.md). At \(t=2n\), \(n\ge1\), define
\[
 A_n=Q+\operatorname{diag}\tau_x(2n),\qquad C_n=A_n^{-1},
 \tag{RM2}
\]
where \(\tau_x(t)=t\) for GC, whereas PT uses
\[
 \tau_x(t)=\frac{t(t+g_x^{-1})}{1+t},
 \qquad g_x=(Q^{-1})_{xx}.
\]
Both choices have \(\tau_x(t)\ge0\). In this section write \(C=C_n\). The pinned law is exactly
\[
 d\nu^{(n)}(\phi)
 =\frac{\prod_{x\in V}\phi_x^{2n}}{E_C\prod_{x\in V}\psi_x^{2n}}\,
   dN(0,C)(\phi),
 \qquad \psi\sim N(0,C).
 \tag{RM3}
\]
Thus the covariance \(C\) appearing in the dictionary is the **Gaussian reference covariance at this positive integer parameter**, not the original covariance \(Q^{-1}\), and not the actual covariance of \(\nu^{(n)}\).

The matrix \(C\) is entrywise nonnegative. For completeness, choose \(c\ge\max_x(A_n)_{xx}\) and put \(B=cI-A_n\). Then \(B\) is symmetric and entrywise nonnegative. Its largest eigenvalue is \(c-\lambda_{\min}(A_n)<c\); Perron–Frobenius identifies this largest eigenvalue with its spectral radius. Therefore
\[
 C=c^{-1}\sum_{k\ge0}(B/c)^k\ge0.
 \tag{RM4}
\]
The diagonal is positive, and \(C(x,y)>0\) when \(x,y\) belong to the same connected component of the positive-\(J\) graph.

Give every \(x\in V\) precisely \(2n\) **distinct copies**:
\[
 I=V\times\{1,\ldots,2n\},\qquad \pi(x,\ell)=x.
\]
The matching graph is the loopless complete graph on \(I\), with nonnegative edge weights
\[
 w_{ij}=C(\pi i,\pi j)\quad(i\ne j).
 \tag{RM5}
\]
In particular, two different copies of the same original site have edge weight \(C(x,x)\). They are ordinary matching edges, not loops; deleting them would invalidate the formula.

For monomer variables \(\boldsymbol z=(z_i)_{i\in I}\), let
\[
 P_I(\boldsymbol z)
 =\sum_{\mathfrak m\text{ a matching of }I}
     \prod_{\{i,j\}\in\mathfrak m}w_{ij}
     \prod_{i\notin V(\mathfrak m)}z_i .
 \tag{RM6}
\]
Write \(P_I(Ch)\) when \(z_i=(Ch)_{\pi i}\). For every complex source \(h\in\mathbb C^V\),
\[
 \boxed{\quad
 E_{\nu^{(n)}}e^{h\cdot\phi}
 =e^{h^TCh/2}\frac{P_I(Ch)}{P_I(0)}.
 \quad}
 \tag{RM7}
\]
The denominator is strictly positive: pairing the copies separately within each original site already gives a positive contribution. The unnormalized Lebesgue partition function in RM3 is
\[
 (2\pi)^{|V|/2}(\det C)^{1/2}P_I(0).
 \tag{RM8}
\]

**Proof.** Gaussian source insertion translates the mean from zero to \(Ch\) and contributes \(e^{h^TCh/2}\). Expand the product \(\prod_i(\psi_{\pi i}+(Ch)_{\pi i})\). Choose the unpaired, mean-supplied factors; Wick's formula pairs the remaining labeled factors, contributing exactly RM5–RM6 with no additional factorial. Equivalently, this follows by taking the \(2n\) labeled derivatives at every site of the Gaussian exponential. The calculation first holds for real \(h\), and both sides are entire in every component, by Gaussian domination of polynomial times exponential integrals. It therefore holds for complex \(h\). At \(h=0\) it identifies the normalizer and proves RM7–RM8. \(\square\)

The same argument permits unequal even powers \(2n_x\), including \(n_x=0\). Equal powers are retained below because they are the actual GC/PT paths and give the uniform hard endpoint. No replica limit or approximation is involved.

## 3. Multivariate half-plane property and the essential source restriction

For any finite loopless matching graph with nonnegative weights,
\[
 \operatorname{Re}z_i>0\ \forall i
 \quad\Longrightarrow\quad
 P_I(\boldsymbol z)\ne0.
 \tag{RM9}
\]
Here is the full short proof in the required convention. Deleting one copy \(i\) gives
\[
 P_I=z_iP_{I-i}+\sum_{j\ne i}w_{ij}P_{I-i-j}.
\]
Induct simultaneously on the size of every induced subgraph that its polynomial is nonzero and that \(P_I/P_{I-i}\) has positive real part. The quotient is
\[
 z_i+\sum_{j\ne i}\frac{w_{ij}}{P_{I-i}/P_{I-i-j}}.
\]
Every reciprocal in this sum has positive real part by induction. The term \(z_i\) makes the sum strictly positive in real part. Empty and one-vertex graphs start the induction. This proves RM9. This is the classical Heilmann–Lieb deletion argument in the complementary matching convention; source and reading scope appear in Section 9.

Since \(C\ge0\) and \(C(x,x)>0\),
\[
 \operatorname{Re}h_x>0\ \forall x
 \quad\Longrightarrow\quad
 \operatorname{Re}(Ch)_x>0\ \forall x.
\]
The exponential factor in RM7 never vanishes, so
\[
 \boxed{\quad E_{\nu^{(n)}}e^{h\cdot\phi}\ne0
 \quad\text{if all }\operatorname{Re}h_x>0.\quad}
 \tag{RM10}
\]
Global sign reversal gives the corresponding left half-plane statement. This is a statement in the external fields \(h_x\), not merely in artificially independent copy variables.

For a nonzero \(b\ge0\), let \(S\) be the union of connected components of \(J\) that meet \(\operatorname{supp}b\). Components outside \(S\) cancel between numerator and denominator in RM7. On \(S\), every \((Cb)_x\) is strictly positive. The remaining polynomial
\[
 p_b(z)=P_{I_S}(zCb),\qquad L=n|S|,
 \tag{RM11}
\]
is even, has positive constant term and positive leading coefficient, and has degree exactly \(2L\). RM9 for \(z\) in the right and left half-planes places all its zeros at nonzero purely imaginary points.

The source condition cannot be discarded. At \(n=1\), use the GC path with
\[
 Q=\begin{pmatrix}10/3&-8/3\\-8/3&10/3\end{pmatrix}>0,\qquad
 C=(Q+2I)^{-1}
 =\begin{pmatrix}1/4&1/8\\1/8&1/4\end{pmatrix}.
\]
For the signed source \(b=(1,-1)\), RM7 gives exactly
\[
 E_{\nu^{(1)}}e^{z(\phi_1-\phi_2)}
 =e^{z^2/8}\left(1+\frac{z^4}{384}\right).
 \tag{RM12}
\]
Its four zeros lie off the imaginary axis. Its variance is \(1/4\), its fourth cumulant is \(1/16\), and its normalized fourth deficit is \(-1\). This finite ferromagnetic example belongs to the GC path itself. It does not contradict RM10, whose source half-planes have all coordinates on the same side. Nor does it contradict the signed-source positive **initial derivative** at \(t=0\) in GC25/PT8.

## 4. Exact zeros, cumulants, and monomer observables

For \(b\ge0\), write the \(L\) imaginary zero pairs of RM11, with multiplicity, as \(\pm ir_j\), \(r_j>0\), and put \(\theta_j=r_j^{-2}\). Set
\[
 X=b\cdot\phi,\qquad v_0=b^TCb,\qquad
 V_b=E_{\nu^{(n)}}X^2,\qquad
 \gamma_b=v_0/V_b,\qquad \lambda_j=\theta_j/V_b.
\]
Then
\[
 E_{\nu^{(n)}}e^{uX/\sqrt{V_b}}
 =e^{\gamma_bu^2/2}\prod_{j=1}^L(1+\lambda_ju^2),
 \qquad
 \gamma_b+2\sum_j\lambda_j=1.
 \tag{RM13}
\]
Here \(\gamma_b>0\), every \(\lambda_j>0\), and consequently \(\gamma_b<1\). In particular,
\[
 \boxed{\quad
 D_{n,V}(b):=3-\frac{E X^4}{V_b^2}
 =12\sum_j\lambda_j^2>0.
 \quad}
 \tag{RM14}
\]
For every \(k\ge2\),
\[
 \kappa_{2k}(X/\sqrt{V_b})
 =2(-1)^{k-1}(2k-1)!\sum_j\lambda_j^k .
 \tag{RM15}
\]
These identities follow by expanding the logarithm of the finite product near zero. No infinite-product theorem is needed.

The product also yields both an entire-function bound and a coefficientwise moment bound:
\[
 \left|E e^{uX/\sqrt{V_b}}\right|\le e^{|u|^2/2},
 \qquad E(X/\sqrt{V_b})^{2k}\le(2k-1)!!.
 \tag{RM16}
\]
For the first statement use \(|1+\lambda u^2|\le e^{\lambda|u|^2}\). For the second, the elementary-symmetric coefficient of \(\prod(1+\lambda_ju^2)\) is at most \((\sum_j\lambda_j)^k/k!\); multiply by the nonnegative coefficients of the Gaussian factor. The bound uses the **actual variance of this positive source**, in contrast to the bare-Gaussian variance majorant used for the auxiliary sign field in GC4.

For a completely positive matching formulation, expand
\[
 p_b(z)=a_0+a_1z^2+a_2z^4+\cdots .
\]
For \(k=0,1,2,\ldots,L\), its coefficients are
\[
 a_k=\sum_{\substack{U\subset I_S\\|U|=2k}}
       \left(\prod_{i\in U}(Cb)_{\pi i}\right)
       \sum_{\mathfrak m\text{ perfect on }I_S\setminus U}
                    \prod_{\{i,j\}\in\mathfrak m}w_{ij}.
 \tag{RM17}
\]
In particular \(a_0=P_{I_S}(0)>0\), and
\[
 V_b=v_0+2a_1/a_0,\qquad
 D_{n,V}(b)=\frac{12(a_1^2-2a_0a_2)}{a_0^2V_b^2}.
 \tag{RM18}
\]
When \(L=1\), define \(a_2=0\). RM14 proves the strict weighted inequality \(a_1^2>2a_0a_2\).

At real \(h>0\), RM6 defines an ordinary probability measure on matchings by normalizing their positive weights with monomer variable \(h(Cb)_{\pi i}\). Let \(U_h\) be its number of monomers. The real-field magnetization and susceptibility are exactly
\[
 E_hX=v_0h+\frac{E U_h}{h},\qquad
 \frac{d}{dh}E_hX
 =v_0+\frac{\operatorname{Var}(U_h)-E U_h}{h^2}.
 \tag{RM19}
\]
These follow by one and two logarithmic derivatives of \(p_b(h)\); the Gaussian exponential in RM7 is included. The monomer law in RM19 is on copy matchings with covariance weights. It is not the original nearest-neighbor FK measure.

Useful consequences of RM13–RM14 are
\[
 \frac{3(1-\gamma_b)^2}{L}\le D_{n,V}(b)
 \le3(1-\gamma_b)^2,
 \qquad
 12\lambda_{\max}^2\le D_{n,V}(b)\le6\lambda_{\max}.
 \tag{RM20}
\]
The first pair uses Cauchy–Schwarz and \(\sum\lambda_j=(1-\gamma_b)/2\); the second uses \(\sum\lambda_j^2\le\lambda_{\max}\sum\lambda_j\). These bounds make no assertion of a source-scale-uniform zero or deficit.

## 5. At the original couplings, the Gaussian variance fraction vanishes uniformly

Use exactly the actual-coupling finite Gaussian matrix of GC31/PT10:
\[
 Q_H=\beta_c(L_{\mathrm{lat}})_{HH},\qquad d=6\beta_c,
 \tag{RM21}
\]
for any finite \(H\subset\mathbb Z^3\), with retained diagonal \(d\). At \(t=2n\ge2\), for every nonzero \(b\ge0\) supported in \(H\),
\[
 \boxed{\begin{aligned}
 \gamma^{\mathrm{GC}}_{b,H,t}
 &\le \min\left\{1,\frac{t+d}{t(t+1)}\right\},\\
 \gamma^{\mathrm{PT}}_{b,H,t}
 &\le \min\left\{1,\frac{t^2+2dt+d}{t^2(t+1)}\right\}.
 \end{aligned}}
 \tag{RM22}
\]
Thus both are \(O_{\beta_c}(n^{-1})\), uniformly in \(H\), the shape or size of the source, and its positive weights.

**Proof.** In either path put \(q_x=d+\tau_x(t)\). Condition on all real fields except \(\phi_x\), and let \(h_x=\beta_c\sum_{y\sim x,\,y\in H}\phi_y\). After summing the remaining sign, the conditional radius density is proportional to
\[
 r^t e^{-q_xr^2/2}\cosh(h_xr)\,dr,\qquad r>0.
\]
The function \(\cosh(h_xr)\) is increasing in \(r>0\), including when \(h_x<0\). The two-copy covariance identity for two increasing functions shows that its tilt can only increase the expectation of \(r^2\). At zero tilt, integration by parts gives \(Er^2=(t+1)/q_x\). Therefore
\[
 E_{\nu_t}\phi_x^2\ge\frac{t+1}{q_x}.
 \tag{RM23}
\]
This step conditions on the other **signed real fields** and then sums the remaining sign. Conditioning on the full sign pattern would instead leave a factor \(e^{h_xr}\), whose field can be negative, and would not justify this lower bound.

Given all radii, the signs have the zero-field ferromagnetic Ising kernel with couplings \(\beta_c r_xr_y\). Its two-spin functions are nonnegative: the elementary high-temperature expansion has a positive denominator and a numerator whose surviving edge terms are all nonnegative. Hence
\[
 E_{\nu_t}\phi_x\phi_y\ge0,\qquad
 V_b\ge\frac{t+1}{q_{\max}}\sum_xb_x^2
 \quad(b\ge0).
 \tag{RM24}
\]
This includes the diagonal terms and does not require a uniform lower bound on every off-diagonal correlation.

For GC, \(q_{\max}=t+d\), while \(Q_H>0\) gives
\(C=(Q_H+tI)^{-1}\le t^{-1}I\).
Combining this operator upper bound for \(v_0\) with RM24 gives the first line of RM22.

For PT, the diagonal Gaussian Green function obeys \(g_{H,x}\ge d^{-1}\). One direct proof is the one-coordinate Gaussian conditional variance \(d^{-1}\), followed by the law of total variance. Thus \(0<g_{H,x}^{-1}\le d\), and
\[
 \tau_x(t)\ge\frac{t^2}{t+1},\qquad
 q_x\le d+\frac{t(t+d)}{t+1}
      =\frac{t^2+2dt+d}{t+1}.
 \tag{RM25}
\]
Consequently \(C\le(t+1)t^{-2}I\). Combine with RM24 to obtain the second line of RM22. Finally \(\gamma_b<1\) already follows from RM13; taking the displayed minimum is harmless. \(\square\)

This argument needs neither the numerical value of \(\beta_c\), a thermodynamic limit at positive \(t\), nor a rate of critical magnetization decay. The preceding variance inequalities make sense for every real \(t>0\); their interpretation as variance of explicit zero factors uses the even-integer matching theorem.

## 6. What happens at the Ising endpoint

For fixed finite \(H\) and fixed nonzero \(b\ge0\), the approved GC24/PT9 hard-endpoint theorem gives all polynomial moments of \(X=b\cdot\phi\) converging as \(n\to\infty\) to those of \(b\cdot\sigma\) under the free finite Ising measure with the original couplings. In particular,
\[
 V_{b,H,2n}\longrightarrow V^{\mathrm I}_{b,H}>0,\qquad
 D_{n,H}(b)\longrightarrow D^{\mathrm I}_{H}(b).
 \tag{RM26}
\]
The variance is positive, for instance because its diagonal terms and all ferromagnetic cross terms are nonnegative and \(\sum_xb_x^2>0\).

RM16 and moment convergence additionally show that the **variance-normalized univariate moment generating functions converge locally uniformly on the whole complex plane**. Indeed every coefficient is bounded by the corresponding coefficient of \(e^{|u|^2/2}\), so truncating the entire series gives a tail uniform in \(n\) on every compact set. Coefficient convergence then proves the assertion. Hurwitz, with value one at zero and positivity on the positive real axis, transfers the univariate half-plane nonvanishing to the finite Ising endpoint. This recovers a known Lee–Yang consequence; it is not claimed as a new finite Ising theorem.

The actual local original-state return in GC35/PT10 remains available in its stated fixed-cylinder scope. The even-integer subsequence is admissible there. RM22 is stronger in one different respect: its Gaussian-fraction estimate is already uniform for growing positive sources and containing sets. It supplies no comparison of their full pinned and original Ising fourth moments. The volume-dependent endpoint cost and possible intermediate mass tuning are not removed.

To isolate the outstanding matching estimate, define
\[
 \mathcal R_{n,H}(b)
 =\frac{(\sum_j\lambda_j)^2}{\sum_j\lambda_j^2}
 =\frac{a_1^2}{a_1^2-2a_0a_2}\in[1,L].
\]
Then
\[
 \boxed{\quad
 D_{n,H}(b)=\frac{3(1-\gamma_b)^2}{\mathcal R_{n,H}(b)}.
 \quad}
 \tag{RM27}
\]
Thus \(\mathcal R\) measures how many zero factors effectively carry the variance. RM22 controls the numerator in RM27; it does not bound \(\mathcal R\).

For example, take the original positive Gaussian spatial probe
\(b_{H,N}(x)=e^{-|x|^2/(2N^2)}\mathbf1_H(x)\), with every real \(N>0\). The following is a concrete **unproved** matching inequality that would give a positive original-model fourth-deficit amplitude:
\[
 a_1(n,H,N)^2-2a_0(n,H,N)a_2(n,H,N)
 \ge\varepsilon\,a_1(n,H,N)^2
 \tag{RM28}
\]
with fixed \(\varepsilon>0\) in the appropriate ordered large-\(n\), containing-box, and large-real-\(N\) limits. More precisely, a positive lower bound on
\[
 \liminf_{N\to\infty}
 \liminf_{H\uparrow\mathbb Z^3}
 \liminf_{n\to\infty}
 \frac{a_1^2-2a_0a_2}{a_1^2}
 \tag{RM29}
\]
implies a positive lower bound on the original normalized fourth deficit. Here the hard limit is taken first for fixed \(H,N\). At fixed \(N\), the free Ising containing-volume moment limit for this \(\ell^1\) source follows by truncating it and using \(|\sigma_x|=1\), and its variance stays positive. Hence RM26–RM27 justify this implication without exchanging any unproved critical or pinning limits.

The same formula shows why RM28 is a real missing amplitude estimate: in these ordered limits its ratio is exactly one third of the original fourth deficit, since \(\gamma_b\to0\). The positive matching coefficients provide a different object on which to seek the estimate; the dictionary alone is not its proof. The \(2n|H|\) copy graph is dense through \(C_n\), even though \(Q_H\) has nearest-neighbor off-diagonal entries. Replacing its weights by independent or nearest-neighbor matching weights has not been justified.

## 7. Exact failure: zero-carried variance can still produce a Gaussian limit

Consider \(m\) independent coordinates with the GC precision \(Q=I_m\) and \(t=2n\), so each coordinate has density proportional to
\[
 |\phi|^{2n}e^{-(2n+1)\phi^2/2}.
\]
Its variance is one. Direct integration by parts gives
\[
 E\phi^4=\frac{2n+3}{2n+1},\qquad
 D_{\mathrm{one}}=\frac{4n}{2n+1},\qquad
 \gamma_{\mathrm{one}}=\frac1{2n+1}.
 \tag{RM30}
\]
For \(Y_{m,n}=m^{-1/2}\sum_{x=1}^m\phi_x\), independence gives exactly
\[
 E Y_{m,n}^2=1,\qquad
 D(Y_{m,n})=\frac{4n}{m(2n+1)},\qquad
 \gamma(Y_{m,n})=\frac1{2n+1}.
 \tag{RM31}
\]
The zero-factor effective count from RM27 is
\[
 \mathcal R(Y_{m,n})=\frac{3mn}{2n+1}.
 \tag{RM32}
\]
It grows linearly in \(m\), although the total zero-carried variance tends to one as \(n\to\infty\).

In fact \(Y_{m,n_m}\) converges to a standard Gaussian for **every** choice \(n_m\ge1\) as \(m\to\infty\), including \(n_m\to\infty\). To see this uniformly, use the one-site product RM13. Since \(\lambda_j\le1/2\) and \(\sum_j\lambda_j\le1/2\), its analytic logarithm near zero satisfies
\[
 \log E e^{u\phi}=u^2/2+O(|u|^4)
\]
with an absolute constant for \(|u|\le1\), independently of \(n\). Substitution of \(u=z/\sqrt m\) and multiplication by \(m\) gives
\[
 E e^{zY_{m,n_m}}=\exp[z^2/2+O_R(m^{-1})]
 \quad\text{uniformly for }|z|\le R.
 \tag{RM33}
\]
The characteristic functions imply law convergence, and locally uniform entire convergence gives convergence of every moment. Along \(n_m\to\infty\), \(\gamma\to0\) simultaneously. This example is an independent-site family, not the original critical nearest-neighbor model. It disproves the general implication from small explicit Gaussian factor to a positive normalized fourth deficit.

## 8. Verification and division of work

The new checker [radial_matching.py](../check/radial_matching.py), with saved output [radial_matching.json](../check/radial_matching.json), compares the labeled-copy partial-matching source polynomial with independently generated Gaussian multi-index moments through degree eight. It includes repeated-site diagonal pairings, GC and PT positive integer parameters on small rational finite nearest-neighbor sets, the variance-fraction inequalities, and the exact signed-source failure RM12. Rational arithmetic is used throughout; no root-location numerical approximation enters a proof.

The checker is supplementary to the analytic arguments. It does not prove critical-scale amplitude, half-plane stability in all complex variables, or the infinite-volume target. No old checker was rerun.

Root separately owns the noninteger one-site Lee–Yang classification in this batch. During exploratory work here, the author derived the finite-cumulant necessary-condition determinant
\[
 p_2p_4-p_3^2
 =\frac{t^2(t+1)^2(t-2)(t+3)}{18900\,q^6},
 \qquad
 p_k=\frac{(-1)^{k-1}\kappa_{2k}}{2(2k-1)!},
\]
for the density proportional to \(|x|^t e^{-qx^2/2}\), and communicated it to root. Root independently checked its scalar coefficients and will include its role and canonical-product scope in that separate treatment. No whole noninteger classification is claimed in the present manuscript.

## 9. Sources and actual reading scope

**Local mathematical dependencies.** The exact finite Gaussian/sign kernel GC1–GC2 and Sections 7–8 of [gaussian-cluster.md](gaussian-cluster.md), including GC23–GC40, were read in full. The actual GC review's verdict, bound identities, source/dependency scope, and complete radial, endpoint, and failure sections were read. Its full-manuscript PASS includes one unrelated localized GC20 event correction; no assumption here depends on that auxiliary sign-field argument. The complete [pinning-tangent.md](pinning-tangent.md) and its complete [independent review](../msg/pinning-tangent-review.md) were read. The latter proves the bounded-negative-correction Laplace domination, confirms PT1–PT12, and retains the precise fixed-cylinder and finite-volume restrictions. No other unit's theorem or source report is adopted.

**Primary matching source actually read.** Young-Bin Choe, James G. Oxley, Alan D. Sokal, David G. Wagner, *Homogeneous Multivariate Polynomials with the Half-Plane Property*, arXiv:math/0202034v2, 4 December 2002, [author-hosted full paper](https://www.math.lsu.edu/~oxley/ycjoasdw.pdf). The complete Section 10.1, printed pages 61–63, was read: both matching conventions, equations (10.1)–(10.6), Theorem 10.1 and its full induction proof, and the remarks specifying the half-planes and classical provenance. The present proof uses exactly the complementary monomer convention and reproduces the induction with all needed hypotheses. The paper credits Heilmann–Lieb, *Communications in Mathematical Physics* 25 (1972), 190–232, Theorem 4.6 and Lemma 4.7. That original paper's full proof was not successfully retrieved here and is not falsely recorded as read.

The original-paper attempts through guessed Project Euclid URLs returned internal errors, and the Springer PDF endpoint redirected to article metadata. Those attempts supplied no theorem used above. Search snippets and secondary descriptions were not premises. A DLMF general-complex-analysis page was opened while considering a noninteger branch; no result from it is adopted here.

The new mathematics is finite Gaussian completion of the square, labeled Wick expansion, the fully written matching induction, finite-product algebra, an original-coupling conditional-radius estimate, and the independent-site limit proved above. The original hard endpoint is adopted only in the verified GC/PT scope. Root's proposed uniform Gaussian-fraction mechanism is credited separately from the classical matching theorem and from the author's exact implementation and counterexamples.
