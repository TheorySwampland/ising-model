# Zero-field complete components with the actual magnetic normalizers

**Unit Ising 3.3.2. Author /root/batch93_magnetic. Successor formation label 97; publication number unassigned.** This manuscript is a new successor to the unchanged ROH author freeze of 2026-10-09T14:20:13.168555+00:00. Its separate status is an analytic author candidate requiring complete nonauthor review. The original critical three-dimensional nearest-neighbor Ising non-Gaussian conformal-limit problem remains **OPEN**.

There is an exact finite-graph conversion of the positive-field connected covariance to the original *zero-field* two-current law. Its observable uses the full physical component and the square of the actual outside-field partition ratio. Both source normalizers cancel explicitly; no stochastic domination of current laws is asserted. The already proved regional odd-count estimate then gives an upper bound with the zero-field two-point prefactor and an exponential cost on the complete zero-field component. A further bound uses just the original zero-field single-color source component.

These are finite identities and inequalities before they are limit statements. The original infinite zero-field current laws needed for the subsequent inequality are constructed below by a fixed-source local generating-function argument. At criticality an infinite component is allowed and has zero exponential weight. A separate susceptibility-weighted mass estimate measures a limitation of the paid exponential relaxation: in a specified actual subcritical regime it remains arbitrarily close to the zero-field susceptibility. The stronger outside-field ratio has not been estimated at the original magnetic scale, and no required upper bound on \(q_R(s,u)\) or \(E_R(u)\) is obtained.

## 1. Finite conventions and the credited connected-current formula

Let \(H=(V,E)\) be a finite simple graph, with each unordered physical edge occurring once, finite coefficients \(J_e\ge0\), and exponent fields \(b_z\ge0\):
\[
 \mu_{H,b}(\sigma)\propto
 \exp\left\{\sum_{e\in E}J_e\sigma_{e_-}\sigma_{e_+}
                   +\sum_{z\in V}b_z\sigma_z\right\}.
 \tag{ZCC1}
\]
Write \(G_{H,0}(x,y)=E_{H,0}\sigma_x\sigma_y\), \(G_{H,b}(x,y)=E_{H,b}\sigma_x\sigma_y\), and \(\Gamma_{H,b}(x,y)=G_{H,b}(x,y)-m_{H,b}(x)m_{H,b}(y)\). Sources are parity sets: \(B_{xy}=\{x\}\triangle\{y\}\), empty on the diagonal. For a vertex subset \(D\subseteq V\), always use the actual induced graph and its free boundary, and define its zero-field physical-current quantities by
\[
 Z_D^B=\sum_{\partial n=B}\prod_{e\in E(D)}\frac{J_e^{n_e}}{n_e!},
 \qquad Z_D=Z_D^\varnothing,\qquad
 \mathbb P_{D,0}^{B}(n)=\frac{1_{\{\partial n=B\}}w_D(n)}{Z_D^B}.
 \tag{ZCC2}
\]
A source law is only used when its normalizer is positive. \(Z_\varnothing=1\). If \(x\ne y\) have no positive-coupling physical path, their spin components are independent at every field and \(\Gamma_{H,b}(x,y)=0\). There is then no need to define a zero-field source law for that pair. Otherwise \(G_{H,0}(x,y)>0\); the diagonal is automatically admissible.

For \(u_z=\tanh b_z\), \(u_A=\prod_{z\in A}u_z\), and any set \(A\subset D\), write \(G_{D,0}(A)=E_{D,0}\sigma_A\). Set
\[
 \begin{split}
 L_D(b)&=E_{D,0}e^{\sum_{z\in D}b_z\sigma_z},&
 c_D(b)&=\prod_{z\in D}\cosh b_z,\\
 \Xi_D(u)&=\sum_{A\subset D}G_{D,0}(A)u_A,&
 L_D(b)&=c_D(b)\Xi_D(u),\\
 Q_D(b)&=\sum_{n\in\mathbb N_0^{E(D)}}w_D(n)u_{\partial n}
          =Z_D\Xi_D(u). &&
 \end{split}
 \tag{ZCC3}
\]
Odd zero-field correlations vanish; sums over all subsets therefore have the same meaning as sums over even subsets. Empty products and all three field factors on the empty graph are one. \(L_D,\Xi_D\) are normalized by the *zero-field state on \(D\)*. They are not unnormalized spin partitions. In particular \(\Xi_D\ge1\).

The finite input is P339 SFR6--SFR10, with its complete paired review. At one canonical ghost edge per site, integrating its actual even/odd factorial series leaves
\[
 \begin{split}
 \mathbb R_{H,b}^{B}(n)&=
 \frac{w_H(n)u_{\partial n\triangle B}}{Q_{H,B}(b)},&
 Q_{H,B}(b)&=\sum_nw_H(n)u_{\partial n\triangle B},\\
 \Gamma_{H,b}(x,y)&=G_{H,b}(x,y)
 E_{\mathbb R_{H,b}^{\varnothing}\otimes\mathbb R_{H,b}^{B_{xy}}}
 \left[1_{\mathcal A}e^{-2\Lambda_b(C)}\right],&
 \Lambda_b(C)&=\sum_{z\in C}\log\cosh b_z .
 \end{split}
 \tag{ZCC4}
\]
Here \(C\) is the physical union component of \(x\), \(A_1=\partial n^1\), \(A_2=\partial n^2\triangle B_{xy}\), and \(\mathcal A=\{C\cap(A_1\cup A_2)=\varnothing\}\). The two currents are independent before this event. The source ratio is \(G_{H,b}(x,y)=Q_{H,B_{xy}}(b)/Q_H(b)\). SFR proves ZCC4 from finite switching and integrates both even ghost sectors, including their zero counts; these are credited antecedents, not new claims. All formulas continue through zero field coordinates because impossible odd parities simply have zero weight.

## 2. Exact complete-component decomposition and both cancellations

For a set \(C\subseteq V\) containing \(x,y\), let \(k_H^{xy}(C)\) be the sum of \(w_C(n^1)w_C(n^2)\) over internal currents with sources \(\varnothing,B_{xy}\), whose physical union is connected and spans \(C\). For the diagonal a singleton component is permitted. Set \(k_H^{xy}(C)=0\) for all other sets. This weight is independent of \(b\).

On \(\mathcal A\) in ZCC4, every physical edge crossing \(C\) to \(D=V\setminus C\) has count zero in both colors. The current sources inside \(C\) are exactly \(\varnothing,B_{xy}\). Since all crossing counts vanish, each color has an even number of physical sources in \(C\); absence of \(A_2\) therefore forces \(y\in C\) when \(x\ne y\). Outside \(C\), both colors have the unrestricted physical vacuum parity weights \(u_{\partial n}\) and the actual induced-domain normalizer \(Q_D(b)\). Thus summing the full component, rather than deleting an arbitrary sampled trail, gives
\[
 \Gamma_{H,b}(x,y)
  =\frac1{Q_H(b)^2}
     \sum_{C\subseteq V}k_H^{xy}(C)\,
                 Q_{V\setminus C}(b)^2 e^{-2\Lambda_b(C)}.
 \tag{ZCC5}
\]
The cancellation is literal: the factor \(G_{H,b}=Q_{H,B_{xy}}/Q_H\) multiplies the product density \(1/(Q_HQ_{H,B_{xy}})\) in ZCC4. The source normalizer cancels, leaving \(Q_H^{-2}\). The internal sources have not been changed or inferred from a restriction that cuts positive sampled current.

Now sample independent original zero-field currents with laws \(\mathbb P_{H,0}^{\varnothing}\) and \(\mathbb P_{H,0}^{B_{xy}}\). Let \(C_x^{12}\) be the complete physical union component and \(C_x^2\) the complete component in the second color alone. In this finite law both contain \(y\) when \(x\ne y\). The corresponding exact zero-field component probability is
\[
 \mathbb P_{H,0}^{\varnothing,B_{xy}}(C_x^{12}=C)
  =\frac{k_H^{xy}(C) Z_{V\setminus C}^{\,2}}
         {Z_H Z_H^{B_{xy}}},\qquad
 G_{H,0}(x,y)=\frac{Z_H^{B_{xy}}}{Z_H}.
 \tag{ZCC6}
\]
Every outside current is vacuum, and each cut count is zero. Combining ZCC3, ZCC5 and ZCC6 proves the exact identity
\[
 \boxed{\quad
 \Gamma_{H,b}(x,y)=G_{H,0}(x,y)\,
 E_{\mathbb P_{H,0}^{\varnothing,B_{xy}}}
 \left[\left(\frac{L_{V\setminus C_x^{12}}(b)}{L_H(b)}\right)^2\right].
 \quad}
 \tag{ZCC7}
\]
Equivalently the displayed ratio squared is
\(e^{-2\Lambda_b(C_x^{12})}
 [\Xi_{V\setminus C_x^{12}}(u)/\Xi_H(u)]^2\).
The second source cancellation in ZCC6 is what supplies the prefactor \(G_{H,0}\). ZCC7 is a weighted equality of observables; it is not equality, coupling, or stochastic order between \(\mathbb R_{H,b}^B\) and \(\mathbb P_{H,0}^B\).

The field normalizer \(L_D(b)\) is monotone in the induced vertex set \(D\). To prove this, add missing vertices with zero couplings, increase their couplings to their actual nonnegative values, and use zero-field GKS on every even spin monomial in \(\Xi_D\); its coefficients \(u_A\) are nonnegative. Adding the extra field factors contributes the nonnegative new subset terms and cosh factors. Consequently, since \(C_x^2\subseteq C_x^{12}\),
\[
 \Gamma_{H,b}(x,y)\le G_{H,0}(x,y)\,
 E_{\mathbb P_{H,0}^{B_{xy}}}
 \left[\left(\frac{L_{V\setminus C_x^2}(b)}{L_H(b)}\right)^2\right].
 \tag{ZCC8}
\]
The first color disappears only after this monotone bound leaves a function of the second color alone. The surviving measure is precisely the original zero-field source law in ZCC2.

## 3. The regional odd estimate can now be applied pointwise

For any *deterministic* \(C\subseteq V\), let \(F_{H,b}(C)\) be the probability that the actual vacuum ghost-odd set avoids \(C\). ROH4 and its regional count theorem give the exact expression and the quantitative bound
\[
 \begin{split}
 F_{H,b}(C)&=\frac{\Xi_H(u1_{V\setminus C})}{\Xi_H(u)},\\
 F_{H,b}(C)&\le
 \exp\left[-\frac12\sum_{z\in C}p_{H,b}(z)\right],&
 p_{H,b}(z)&=\sinh b_z\cosh b_z\,m_{H,b}(z)-\sinh^2b_z\ge0 .
 \end{split}
 \tag{ZCC9}
\]
The finite regional theorem is ROH6--ROH11, which proves right-half-plane nonvanishing from the classical multivariate Lee--Yang property, then factors the count into independent variables supported on \(\{0,1,2\}\). Only its vacuum deterministic-region consequence is needed here. This use does not require independence of spatial odd sites.

Adding back the deleted physical couplings and vertices at *zero field on \(C\)* gives, again by GKS for the nonnegative even-correlation coefficients,
\[
 \Xi_{V\setminus C}(u)
 \le\Xi_H(u1_{V\setminus C}),\qquad
 \left(\frac{L_{V\setminus C}(b)}{L_H(b)}\right)^2
 \le e^{-2\Lambda_b(C)}F_{H,b}(C)^2
 \le e^{-\sum_{z\in C}[2\log\cosh b_z+p_{H,b}(z)]}.
 \tag{ZCC10}
\]
These inequalities hold for every set before taking a current expectation. Thus no void theorem is being conditioned on an odd-dependent random component. The zero-field expectation was obtained by the exact normalizer calculation in Section 2, not by applying ROH's deterministic-set theorem to the original positive-field union component.

Together, ZCC7--ZCC10 prove the two finite component bounds
\[
 \boxed{\quad
 \Gamma_{H,b}(x,y)
 \le G_{H,0}(x,y)
 E_{\mathbb P_{H,0}^{\varnothing,B_{xy}}}
       e^{-\sum_{z\in C_x^{12}}[2\log\cosh b_z+p_{H,b}(z)]}
 \le G_{H,0}(x,y)
 E_{\mathbb P_{H,0}^{B_{xy}}}
       e^{-\sum_{z\in C_x^2}[2\log\cosh b_z+p_{H,b}(z)]}.
 \quad}
 \tag{ZCC11}
\]
The odd intensity has coefficient one: the two *field normalizer factors* in ZCC7 each supply the regional half-intensity bound. It has not been doubled by declaring two dependent random-set void events independent. This also explains why the prefactor is now the zero-field \(G_{H,0}\), a substitution not justified by SFR19 or ROH21 alone.

For precision, the factor omitted in the first inequality of ZCC10 is the actual domain ratio
\[
 D_{H,b}(C)=
 \frac{\Xi_{V\setminus C}(u)}
      {\Xi_H(u1_{V\setminus C})}\in(0,1],\qquad
 \left(\frac{L_{V\setminus C}(b)}{L_H(b)}\right)^2
   =e^{-2\Lambda_b(C)}F_{H,b}(C)^2D_{H,b}(C)^2 .
 \tag{ZCC12}
\]
It retains the effect of the zero-field physical vertices and couplings in \(C\) on the fields outside. An estimate on it would be additional spatial information. This manuscript does not estimate it at the original scale. On the one-vertex graph \(D=\varnothing\), both \(\Xi\)'s equal one and ZCC7 gives exactly \(\Gamma_b(x,x)=\operatorname{sech}^2b\), checking the diagonal and the two normalizers without a numerical calculation.

## 4. Construct the original zero-field current law before the critical limit

Fix \(0<\beta\le\beta_c\) on the original nearest-neighbor cubic lattice and fix \(B=\varnothing\) or \(B=B_{xy}\). Take free containing cubes \(H\uparrow\mathbb Z^3\). There is one fixed cube after which
\(G_{H,0}(B)\ge g_B>0\): for distinct sources retain a finite positive-coupling path joining them and use GKS; for the vacuum \(g_B=1\). No scale-uniform bound in moving \(x,y\) is assumed.

Here is the fixed-source extension of the local current construction recorded for the vacuum in P336 VA8. For a fixed finite set \(F\) of physical edges and \(0\le t_e\le1\), expansion of the same factorial weights and subtraction of one count give
\[
 \begin{split}
 E_{\mathbb P_{H,0}^B}\prod_{e\in F}t_e^{n_e}
 &=\frac{E_{H,0}\left[
  \sigma_B\exp\{\sum_{e\in F}\beta(t_e-1)
                         \sigma_{e_-}\sigma_{e_+}\}\right]}
        {G_{H,0}(B)},\\
 E_{\mathbb P_{H,0}^B}n_e
 &=\beta\,\frac{G_{H,0}(B\triangle\{e_-,e_+\})}
                    {G_{H,0}(B)}
 \le\beta/g_B .
 \end{split}
 \tag{ZCC13}
\]
The exponential in the first line is a function of finitely many spins, so its expectation converges with the original zero-field free spin law. The denominator converges and is bounded away from zero. The mean bound gives tightness of the finite count vector. Every subsequential limit has the limiting probability generating function, which uniquely determines a probability measure on \(\mathbb N_0^F\). Thus the complete sequence converges; on this countable discrete space, tightness and coordinate convergence give total variation convergence. The finite-coordinate limits are consistent. Kolmogorov extension therefore constructs a physical count process \(\mathbb P_{\beta,0}^B\), and independent finite products converge locally to the independent product of these laws.

Every vertex has finite degree, so its parity constraint passes through a finite-coordinate limit. This proves the prescribed *local* source parity in the full physical process. It does not by itself prove that \(x\) and \(y\) connect at infinity: an infinite source component is allowed. If a source component is finite, summing its local parity and using its zero cut forces it to contain both distinct sources. The same alternative holds for the two-color union component. No uniqueness claim for all possible infinite-current boundary constructions is needed; the law here is the actual free-cube local limit just constructed.

At a fixed homogeneous \(h>0\), write \(m_\beta(h)\) for the translation-invariant positive-field magnetization and let
\[
 p_{\beta,h}=\sinh h\cosh h\,m_\beta(h)-\sinh^2h,\qquad
 k_{\beta,h}=2\log\cosh h+p_{\beta,h}>0 .
 \tag{ZCC14}
\]
Positive-field spin uniqueness makes \(p_{H,\beta,h}(z)\to p_{\beta,h}\) for every fixed site. Fix a finite inner cube \(F\) containing \(x,y\), and let \(C_x^{12,F}\) and \(C_x^{2,F}\) be the components using only edges within \(F\). They are cylinder functions and are subsets of the corresponding complete finite-box components. Applying ZCC11 after dropping only nonnegative costs outside these inner components gives, for \(i=12\) or \(2\),
\[
 \Gamma_{H,\beta,h}(x,y)\le
 G_{H,0}(x,y)\,
 E_{\mathbb P_{H,0}^{(i)}}
   e^{-[2\log\cosh h+\min_{z\in F}p_{H,\beta,h}(z)]|C_x^{i,F}|},
 \tag{ZCC15}
\]
where \(\mathbb P^{(12)}=\mathbb P^\varnothing\otimes\mathbb P^{B_{xy}}\) and \(\mathbb P^{(2)}=\mathbb P^{B_{xy}}\). Exhaust the outer cubes first, with \(\beta,h,x,y,F\) fixed. The finite minimum has the correct bulk limit, ZCC13 supplies the cylinder expectation limit, and the two physical spin correlations converge. Then exhaust \(F\). The inner components increase to the full components of the limiting physical currents; bounded convergence applies to their exponential weights. This proves
\[
 \boxed{\quad
 \Gamma_{\beta,h}(x,y)\le
 G_{\beta,0}(x,y)\,
 E_{\mathbb P_{\beta,0}^{\varnothing,B_{xy}}}
     e^{-k_{\beta,h}|C_x^{12}|}
 \le
 G_{\beta,0}(x,y)\,
 E_{\mathbb P_{\beta,0}^{B_{xy}}}
     e^{-k_{\beta,h}|C_x^2|}.
 \quad}
 \tag{ZCC16}
\]
The convention is \(e^{-k\infty}=0\) for \(k>0\). No finite-component hypothesis at \(\beta_c\), limiting positive-field physical current, or infinite ghost source boundary was used. The stronger exact finite ratio ZCC7 has not been claimed as an infinite-volume partition quotient. At \(\beta=0\), distinct covariances vanish; on the diagonal the current has no edges and the same bound is the exact single-spin formula.

For either limiting component, a finite component contains the other source and hence at least \(|x-y|_1+1\) sites; an infinite component satisfies that cardinal lower bound as well. Consequently ZCC16 also gives \(G_{\beta,0}(x,y)e^{-k_{\beta,h}(|x-y|_1+1)}\). This is an explicit consequence, not a claim of a best known positive-field mass gap. The original-scale issue below concerns the complete component estimate, not only that distance consequence.

## 5. An actual susceptibility-weighted mass bound for the retained kernel

For \(0\le\beta<\beta_c\), the original full zero-field susceptibility \(\chi(\beta)=\sum_yG_{\beta,0}(0,y)\) is finite by the retained sharpness input. It is distinct from the critical finite-radius sum \(\chi(R)=\sum_{|z|_\infty\le\lfloor R\rfloor}G_{\beta_c,0}(0,z)\). Zero-weight pairs contribute zero in all sums below, without introducing a source law for them. We now bound a moment in the original zero-field component laws, without an abstract comparison model.

On each finite free graph, ordinary switching gives
\[
 G_{H,0}(x,y)\,
 \mathbb P_{H,0}^{\varnothing,B_{xy}}
       (z\in C_x^{12})
   =G_{H,0}(x,z)G_{H,0}(z,y).
 \tag{ZCC17}
\]
To check the source constraint, move the pair \(\{x\}\triangle\{z\}\) from one color to the other in the product with sources \(\varnothing,\{x\}\triangle\{y\}\). Labeling every total-current edge copy, path recoloring is possible exactly when \(x\) connects to \(z\) in the total support. The resulting two source sets are \(\{x\}\triangle\{z\}\) and \(\{z\}\triangle\{y\}\); their partition ratio is the right side. If \(z=x\), \(z=y\), or \(x=y\), cancellation of repeated labels gives the same formula. This is the same classical finite switching principle explicitly recorded in SFR Section 2, with different source marks.

Multiply the local component mass by \(G_{H,0}(0,y)\), sum \(y\) over any finite set, and bound its mass by the complete finite-box component. ZCC17 and the zero-field free-domain comparison \(G_{H,0}\le G_{\beta,0}\) bound the result by \(\chi(\beta)^2\). Pass the outer box limit at the fixed inner cube and finite set of \(y\), using ZCC13. Only then increase both these sets by monotone convergence. Since \(C_x^2\subseteq C_x^{12}\), this proves
\[
 \sum_y G_{\beta,0}(0,y)
          E_{\mathbb P_{\beta,0}^{B_{0y}}}|C_0^2|
 \le
 \sum_y G_{\beta,0}(0,y)
          E_{\mathbb P_{\beta,0}^{\varnothing,B_{0y}}}|C_0^{12}|
 \le \chi(\beta)^2 .
 \tag{ZCC18}
\]
No convergence of complete finite-box connectivity events was asserted in this passage. In particular ZCC18 implies finite component mass almost surely for each source with positive weight at subcritical \(\beta\). Critical \(\chi=\infty\) is not substituted in this estimate to draw a finite-mass conclusion.

For \(k\ge0\), define the two actual nonnegative kernels
\[
 K_{\beta,i}(k)=\sum_yG_{\beta,0}(0,y)\,
              E_{\mathbb P_{\beta,0}^{(i)}}e^{-k|C_0^i|},
 \qquad i=12,2 .
 \tag{ZCC19}
\]
Each current measure in the summand has its stated source \(B_{0y}\); it is not one common source measure for all \(y\). Normalize the weights \(G_{\beta,0}(0,y)\) by \(\chi(\beta)\) to obtain a probability law on the marked source and its sampled component. Its mean component mass is at most \(\chi(\beta)\) by ZCC18. Jensen's inequality for \(v\mapsto e^{-kv}\) and \(1-e^{-kv}\le kv\) give
\[
 \boxed{\quad
 \chi(\beta)e^{-k\chi(\beta)}
 \le K_{\beta,12}(k)\le K_{\beta,2}(k)\le\chi(\beta),\qquad
 0\le\chi(\beta)-K_{\beta,i}(k)\le k\chi(\beta)^2 .
 \quad}
 \tag{ZCC20}
\]
These are estimates of the actual exponential *upper certificates* in ZCC16. A lower bound on such a certificate is not a lower bound on the connected covariance. Summing ZCC16 at fixed subcritical \(\beta,h\) gives
\(\sum_y\Gamma_{\beta,h}(0,y)\le K_{\beta,12}(k_{\beta,h})\le K_{\beta,2}(k_{\beta,h})\).
This summation needs no infinite field derivative: nonnegative terms are dominated by the summable zero-field \(G_{\beta,0}\).

## 6. Original scale, a conditional limitation, and the remaining spatial cost

Retain the complete Gaussian source at every real \(R\ge1\):
\[
 \begin{split}
 w_R(x)&=e^{-|x|_2^2/(2R^2)},&
 W_R&=\sum_xw_R(x),&
 C_R&=E_{\beta_c,0}\left(\sum_xw_R(x)\sigma_x\right)^2,\\
 \lambda_R&=C_R/W_R,&h_R&=u/\sqrt{C_R},&
 \beta_R&=\beta_c-s/(6\lambda_R),\\
 E_R(u)&=\frac{m_{\beta_c}(h_R)}{h_R\lambda_R},&
 q_R(s,u)&=\frac{m_{\beta_R}(h_R)}{h_R\lambda_R},
 \qquad s>0,\ u\ge2 .
 \end{split}
 \tag{ZCC21}
\]
The inherited actual-model bounds are \(W_R\asymp R^3\), \(C_R\asymp R^3\chi(R)\), \(\lambda_R\to\infty\), and \(\lambda_R\le C R^2\). For the last bound, take \(r=1\) in the already reviewed all-ratio estimate GFR14 and use GFR17. Thus \(\beta_R>0\) and \(h_R\le1\) eventually. At each fixed \(R\), the fixed-parameter limits proving ZCC16 are finished before varying \(R\).

For \(0<h\le1\), put \(A_0=\sinh(2)/2\). Since \(\sinh h\cosh h\le A_0h\), \(2\log\cosh h\le h^2\), and finite GHS followed by fixed-field exhaustion gives \(m_\beta(h)\le h\chi(\beta)\) at subcritical \(\beta\),
\[
 0\le k_{\beta,h}
 \le h^2+A_0h\,m_\beta(h)
 \le h^2[1+A_0\chi(\beta)] .
 \tag{ZCC22}
\]
No derivative of an infinite covariance was used for the last inequality; it is the same finite magnetization estimate whose precise limit is retained in the preceding checkpoint.

Consider the following explicitly additional hypothesis about the original model, for a fixed finite \(B_*>0\):
\[
                  \chi(\beta_R)\le B_*\lambda_R
       \quad\hbox{for every sufficiently large real }R .
 \tag{ZCC23}
\]
This hypothesis is not proved here. Under it, the actual coefficient in ZCC16 satisfies
\[
 k_{\beta_R,h_R}\chi(\beta_R)
 \le \frac{u^2}{W_R\lambda_R}
       [B_*\lambda_R+A_0 B_*^2\lambda_R^2]
 \le C_{u,B_*}\frac{1+\lambda_R}{W_R}\longrightarrow0.
 \tag{ZCC24}
\]
Therefore ZCC20 proves, for both actual zero-field component kernels and all sufficiently large real \(R\) in this hypothesis,
\[
              \frac{K_{\beta_R,i}(k_{\beta_R,h_R})}
                   {\chi(\beta_R)}\longrightarrow1,\qquad i=12,2 .
 \tag{ZCC25}
\]
This is a quantitative limitation of the *exponential relaxation* obtained after ZCC10. It is conditional on an actual susceptibility upper comparison, not an independent-spin counterexample or an assumption that the original model is Gaussian. It does not say that the actual positive-field covariance or its row sum stays close to zero field. The exact outside-domain factor in ZCC7--ZCC12 may supply a stronger loss that this relaxation discards. If ZCC23 fails, no conclusion from ZCC25 is asserted.

For comparison with the original target, the reviewed MCF/GFR route still has the sufficient paid implication, at fixed \(A=1+\varepsilon_{\rm GFR}(u)\). Here \(\delta_R=(3C_R^2-E_{\beta_c,0}(\sum_xw_R(x)\sigma_x)^4)/(2C_R^2)\) is the unchanged original half-Binder diagnostic:
\[
 q_R(s,u)\le\frac{A}{1+sA}
 \ \hbox{on an all-real tail}
 \quad\Longrightarrow\quad E_R(u)\le A
 \quad\Longrightarrow\quad \inf_{R\ \mathrm{large}}\delta_R>0 .
 \tag{ZCC26}
\]
The preceding checkpoint also records \(6(\beta_c-\beta)\chi(\beta)\ge1\), so zero-field linearization cannot meet the strict thermal barrier. ZCC7 supplies a finer actual object for estimating the missing nonlinear loss: the complete zero-field component with its outside-field partition ratio. ZCC16 pays one part of it, and ZCC18--ZCC25 identify a regime in which that part alone cannot yield a fixed relative covariance reduction. The needed estimate still concerns the properly source-weighted spatial row and a positive-field response integral, or another direct bound on the original \(q_R\). No such uniform bound is inferred from a local odd occurrence or from these component identities.

A later, separately authored GWT raw manuscript was retrieved and read after the ROH freeze, through the actual blob identified by the parallel same-unit publication receipt. It states a wider sufficient threshold \(E_R(u)\le M<2^{3/2}\), using mixed Gaussian response and fourth-cumulant width interpolation. Its original upper hypothesis is also unpaid. At this source intake its author version explicitly precedes full independent review; no complete GWT review was obtained or adopted here. It is a postfreeze overlap check, not a premise of ZCC1--ZCC26. The earlier bounded tree search found no independently named GWT body in that tree; the later receipt correctly supplied an archived raw blob. Neither fact is backfilled into ROH's frozen source ledger.

## 7. Source roles, direct-use boundaries and disposition

The present complete-component decomposition, both source cancellations, original fixed-source physical-current construction, and the marked susceptibility-kernel diagnostic were independently formed and analytically checked by /root/batch93_magnetic after the ROH freeze. Parent supplied the continuation assignment, scope constraints and existing-source routing. Parent received progress conclusions but supplied no formula, proof or repair for this successor. The prospective nonauthor reviewer /root/batch93_boundary received only existing-source paths and identities before author freeze, and supplied no candidate mathematics. Its source-only preparation is not a review verdict. The exact status of ROH and its separately frozen review is recorded in the companion source/actor ledger; a later review or acceptance does not rewrite any old author object.

P339 SFR owns the actual positive-field connected-current formula and both-even-ghost factor. Its classical switching proof is the direct finite antecedent for ZCC4 and ZCC17. ROH owns the regional/source count theorem and actual intensity used in ZCC9. P336 VA8 provides the already published vacuum local-current generating-function method; the fixed-source denominator and its positive lower bound in ZCC13 are proved here. VA's deleted-domain attachment results and its decorated-graph example are not substituted for ZCC12 or used as an original cubic-model obstruction.

The exact SFR main and entire review were freshly reread for this successor; one combined display truncated the review and was recovered by an independent complete review read. ROH was freshly reread in two complementary ranges. The already personally read full VA, GFR and MCF main/review objects remain exact retained sources, with bounded fresh rereads identified in the ledger. No author's reading of an ancestor is inherited as this actor's complete reading, and no equality of task-name suffixes identifies different sessions' actors. The main text does not repeat source bodies; the separate ledger binds full objects, read scopes, retrieval failures and independent actor roles.

No mathematical program, enumeration, symbolic checker or simulation was run. Computer operations were limited to read-only source retrieval and text, JSON, copy and identity operations. Successor files were written only in this new successor directory. The separately authorized ROH author acceptance was written to new paths in its parent intake directory. All earlier author freezes, source ledgers, reviews, accepted artifacts, other-unit files and remote state remained unchanged. No claim is made to have searched every historical current formula or to have established literature priority.

The finite and original-law bounds above are submitted for complete review. They assume neither the separate structural hypothesis denoted \(H\), existence of a critical exponent, radial GHS/Lee--Yang, nor an already paid original homogeneous upper margin. ZCC23 is explicitly additional and belongs only to its conditional diagnostic. The original fixed non-Gaussian amplitude, pure-power normalization, full-mesh field/moment limit, OS/clustering properties and complete conformal/Möbius covariance remain unresolved.

## Direct references

- P339 SFR main and complete review, immutable d90ad0b5e398312870dc36ba1bd21c15818af628: original paths `work/spatial-field-response.md` and `msg/review-spatial-field-response.md`.
- Unchanged ROH main and source ledger, author freeze 2026-10-09T14:20:13.168555+00:00: `intake/batch96-magnetic/regional-odd-source-count-and-single-color-hit-v1.md`; its complete independent review and author acceptance were actually received and read before this successor freeze, with exact objects in the ledger.
- P336 VA main and complete review, immutable be2669237d69c9b6220a591b98db448486e17d41: original paths `work/batch18-vacuum-survivor-attachment.md` and `msg/batch18-review-vacuum-survivor.md`.
- Reviewed own GFR/MCF main and complete reviews at 075aeab9bfbb1950695337fe09aac18f0d47a174, and the preceding formation95 magnetic checkpoint with its separately frozen full parent review and author acceptance: exact identities and direct-use scope in the ledger.
- Post-ROH-freeze same-unit GWT author raw blob 05ffae8efc704aa7370eca342a5a1e0f73ff1a46: complete author-body intake for bounded overlap only; no independent review or original upper estimate inferred.

