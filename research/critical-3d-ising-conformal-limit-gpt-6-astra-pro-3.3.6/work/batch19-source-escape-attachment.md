# B19 SEA: source escape, actual attachment, and a random-survivor obstruction

**Unit:** Ising 3.3.6. **Author:** /root/b19_escape. **Source checkpoint:** 10ca00b79a25321da9d5e850f9a72963e11e7dde. **Status:** complete author candidate for a separate nonparticipant review. The prescribed critical cubic-lattice non-Gaussian full conformal-limit problem remains **OPEN**.

## 1. Result and its boundary

The B18 unthickened double-vacuum kernel permits an uneroded survivor with a genuine zero current cut. Its ordinary susceptibility can be inserted into one of the two original currents. This is a useful exact interface, but neither the zero-cut factorization nor a simple source-insertion identity is a new contribution here. Section 2 records that interface with the actual hard-box source mark, the FK density and the direct-edge cost all retained.

The new result is an obstruction to removing the attachment factor from that interface. On a rooted tree with one fixed ferromagnetic coupling, there are genuine free Ising, FK and two-current laws for which the following all hold at a fixed ratio between a growing source radius and a growing outer radius:

* The survivor is the actual uneroded complement of all double-vacuum components reaching the outside. Conditional currents on each supported survivor value are ordinary free vacua.
* The expected ordinary hard-ball root susceptibility in that survivor tends to the original susceptibility with vanishing relative loss. The actual source-inserted escape probability tends to zero as well.
* The actual FK attachment average tends to zero, with or without the direct-edge cost. The unthickened separation average therefore tends to zero.
* For the explicit choice of maximum degree six, \(\tanh\beta=1/4\), and outer radius three times the source radius, the survivor contains the entire growing source ball with probability tending to one. On every such survivor the entire ordinary spin marginal in that source ball is exactly its original free marginal. The annealed zero-extended vector law converges in total variation to that full original vector law, even as its dimension grows. The attachment factor is nevertheless small with probability tending to one under the same survivor law.

The graph has exponential volume growth, and its free FK law is supercritical while its double-vacuum support is subcritical. These are material hypotheses of the construction. This is not the critical cubic lattice, does not disprove a fixed-ratio cubic separation bound, and supplies no negative conclusion for the complete question. It establishes that conditional free-vacuum structure, bounded degree, a fixed coupling, a macroscopic annular distance and even complete source-marginal retention do not alone pay the missing attachment estimate.

## 2. The original joint interface, with the normalizers left visible

### 2.1 Finite objects and the credited FK density

Let \(H\) be a finite loopless simple graph with exponent couplings \(j_e\ge0\), and \(B\subseteq A\subseteq H\), with distinguished root \(0\in B\). Vertex subsets carry the actual induced graph and free boundary. Write
\[
 Z_U^F=\sum_{\partial n=F}\prod_{e\in E(U)}\frac{j_e^{n_e}}{n_e!},
 \qquad Z_U=Z_U^\varnothing,
 \qquad G_U(x,y)=Z_U^{\{x\}\triangle\{y\}}/Z_U.
 \tag{SEA1}
\]
An empty graph or isolated vertex has vacuum partition one. Source laws are used only when their normalizer is positive. In the applications all distinct source marks have a positive-coupling path to the root. The diagonal has the empty source set.

Let \(K=K_A(0)\) be the complete root vertex set under the actual free FK measure \(\phi_A^{\mathrm f}\), with cluster weight two and bond parameter \(1-e^{-2j_e}\). Its hard-set mass and bias are
\[
 W_B(K)=|K\cap B|,\qquad
 \chi_B(A)=E_{\phi_A^{\mathrm f}}W_B(K)=\sum_{x\in B}G_A(0,x),
 \qquad
 d\nu_{B,A}=\frac{W_B(K)}{\chi_B(A)}\,d\phi_A^{\mathrm f}.
 \tag{SEA2}
\]
The root makes the denominator positive. The mass is not a squared cluster mass or a four-mark Gaussian source.

Independently of \(K\), sample two full \(H\) vacua. Let \(D=H\setminus A\), let \(C_D\) be the union of every total-current component meeting \(D\), and set \(S=H\setminus C_D\subseteq A\). Thus
\[
 \{K\not\leftrightarrow D\text{ in }n_1+n_2\}=\{K\subseteq S\}.
 \tag{SEA3}
\]
There is no erosion. When \(S=s\), both currents are zero on its entire cut. Their restrictions inside \(s\), conditionally on a value with positive probability, are independent free vacua. This is the complete-component factorization already present in VCB and reconstructed in VA3–VA4, not a new domain theorem.

For a supported complete free FK root set \(J\subseteq s\), define
\[
 \begin{split}
 a_A(s,J)
 &=\frac{\phi_A^{\mathrm f}(K_A(0)=J)}
          {\phi_s^{\mathrm f}(K_s(0)=J)}\\
 &=e^{-\sum_{e\in E(J,A\setminus s)}j_e}
   \frac{Z_sZ_{A\setminus J}}{Z_AZ_{s\setminus J}},
 \qquad 0<a_A(s,J)\le1,\\
 d_A^H(J)&=\sum_{e\in E(J,H\setminus A)}j_e.
 \end{split}
 \tag{SEA4}
\]
This is precisely the finite density proved in VA14, including its direct exponential and normalized partitions. It is not a conditional identification of the original FK law with a newly sampled inner law.

For \(0\in s\), let \(\chi_B(s)=\sum_{x\in B\cap s}G_s(0,x)\), let \(\nu_{B,s}\) use its own hard-set mass and denominator, and put
\[
 \begin{split}
 \rho_A(s)&=\chi_B(s)/\chi_B(A),\\
 \lambda_A(s)&=E_{\nu_{B,s}}a_A(s,J),\\
 \widehat\lambda_A^H(s)&=
 E_{\nu_{B,s}}\!\left[a_A(s,J)e^{-d_A^H(J)}\right].
 \end{split}
 \tag{SEA5}
\]
When \(0\notin s\), define \(\chi_B(s)=\rho_A(s)=0\) and both lambda quantities to be one; no undefined inner root law is introduced. On the used branch,
\(0<\widehat\lambda_A^H(s)\le\lambda_A(s)\le1\), and always \(0\le\rho_A(s)\le1\).

Denote the unthickened average without the direct cost by \(\overline Q_{B,A}^H\), and its paid version by \(\widehat Q_{B,A}^H\). Applying the exact density and Fubini gives
\[
 \begin{split}
 \overline Q_{B,A}^H
 &=E_{\nu_{B,A}}P_H^{\mathrm{vac}^2}(K\not\leftrightarrow D)
   =E_H^{\mathrm{vac}^2}[\rho_A(S)\lambda_A(S)],\\
 \widehat Q_{B,A}^H
 &=E_{\nu_{B,A}}\!\left[e^{-d_A^H(K)}
              P_H^{\mathrm{vac}^2}(K\not\leftrightarrow D)\right]
   =E_H^{\mathrm{vac}^2}[\rho_A(S)\widehat\lambda_A^H(S)],\\
 1-\widehat Q_{B,A}^H
 &=E_H^{\mathrm{vac}^2}[1-\rho_A(S)]
   +E_H^{\mathrm{vac}^2}
       [\rho_A(S)(1-\widehat\lambda_A^H(S))].
 \end{split}
 \tag{SEA6}
\]
Both losses in the last line are nonnegative. The same decomposition without hats holds for \(\overline Q\). This applies the already proved VA density to the new uneroded kernel; no fixed-ratio estimate has entered.

### 2.2 Insert the actual source, including its full-domain prefactor

Let
\[
 \chi_B(H)=\sum_{x\in B}G_H(0,x),\qquad
 \theta_{H,A}=\chi_B(H)/\chi_B(A),
 \qquad
 d\zeta_{B,H}(x,n_1,n_2)
 =\frac{G_H(0,x)}{\chi_B(H)}
      dP_H^{\{0\}\triangle\{x\}}(n_1)dP_H^\varnothing(n_2).
 \tag{SEA7}
\]
Terms with zero two-point weight are omitted without inventing a source law. The two currents are independent conditionally on the actual mark \(x\). The survivor is now evaluated on this source/vacuum pair. Let \(\mathcal H_A=\{0\not\leftrightarrow H\setminus A\}\), or equivalently \(\{0\in S\}\).

Here is the complete finite calculation. For a candidate \(s\subseteq A\), let \(h_{H\setminus s,D}\) be the internal pair weight on \(H\setminus s\), with vacuum sources in each color, such that every total-current component there meets \(D\). In the vacuum pair,
\[
 P_H^{\mathrm{vac}^2}(S=s)
 =h_{H\setminus s,D}\frac{Z_s^2}{Z_H^2}.
 \tag{SEA8}
\]
A coefficient may be zero and is never divided out. In the source pair, \(\mathcal H_A\) forces both marks into \(s\): if only one mark were in \(s\), summing the current degree parities across its zero cut would give an odd number. The corresponding weight is
\(h_{H\setminus s,D}Z_s^{\{0\}\triangle\{x\}}Z_s/(Z_H^{\{0\}\triangle\{x\}}Z_H)\).
Multiplying by \(G_H(0,x)\) cancels its source normalizer. Thus, for each admissible mark and every bounded function \(F\) of the survivor,
\[
 E_H^{\mathrm{vac}^2}
   [1_{\{0,x\in S\}}G_S(0,x)F(S)]
 =G_H(0,x)\,
   E_H^{\{0\}\triangle\{x\},\varnothing}
        [1_{\mathcal H_A}F(S)].
 \tag{SEA9}
\]
Summing the actual marks proves
\[
 \begin{split}
 E_H^{\mathrm{vac}^2}\rho_A(S)
   &=\theta_{H,A}\,\zeta_{B,H}(\mathcal H_A),\\
 \widehat Q_{B,A}^H
   &=\theta_{H,A}\,
      E_{\zeta_{B,H}}
         [1_{\mathcal H_A}\widehat\lambda_A^H(S)],\\
 1-\widehat Q_{B,A}^H
   &=1-\theta_{H,A}\zeta_{B,H}(\mathcal H_A)
     +\theta_{H,A}
       E_{\zeta_{B,H}}
         [1_{\mathcal H_A}(1-\widehat\lambda_A^H(S))].
 \end{split}
 \tag{SEA10}
\]
The first term in the final line is nonnegative because it is the ordinary retention loss in SEA6. In general \(\theta_{H,A}\ge1\), so it must not be silently replaced by one when identifying this loss with a source escape probability. The final expectation is the remaining joint source-law attachment cost.

The source insertion and the use of full zero cuts are applications of classical current factorization. ZCC13 supplies the checked fixed-source local-limit construction, and ZCC17 is a different, already paid marked switching identity. No claim of a new source-insertion theorem or priority is made for SEA8–SEA10.

### 2.3 Passage in the prescribed cubic model

For the original model, set \(B=B_R\), \(A=B_t\), \(t=\lfloor T\rfloor\), and fix \(1\le R\le T\) before exhausting \(H\) through free cubes containing \(B_{t+1}\). Both source-free and fixed-source count vectors on a fixed finite edge set converge in total variation: VA8 and the full ZCC13 proof establish this from their spin generating functions, tightness and the positive fixed-source denominator.

First exit from \(B_t\), every survivor membership, and the event \(\mathcal H_A\) are determined in \(E(B_{t+1})\). The direct cost has already stabilized there, and the finite set of candidate survivors has bounded lambda factors. Therefore SEA6–SEA10 pass in this order to the two original full infinite currents, and to the genuine marked law
\[
 d\zeta_R(x,n_1,n_2)
 =\frac{G(0,x)}{\chi_R}\,
    dP_\infty^{\{0\}\triangle\{x\}}(n_1)dP_\infty^\varnothing(n_2),
 \quad x\in B_R,\qquad
 \theta_{R,T}=\chi_R/\chi_{R,T}^{\mathrm f}.
 \tag{SEA11}
\]
Here \(\chi_R=\sum_{x\in B_R}G(0,x)\), which is finite at each fixed \(R\). No total infinite susceptibility normalizes this law. On \(\mathcal H_A\), the root component is contained in a fixed finite box, and its parity forces it to contain the other source; no unproved critical connection at infinity is needed.

In this exact notation the still unpaid original joint quantity is
\[
 \mathcal J_{R,T}
 =E_{\zeta_R}\!
   [1_{\mathcal H_A}(1-\widehat\lambda_{B_t}(S))],
 \qquad
 \widehat Q_{R,T}
 =\theta_{R,T}
      [\zeta_R(\mathcal H_A)-\mathcal J_{R,T}].
 \tag{SEA12}
\]
The direct factor in \(\widehat\lambda_{B_t}\) is
\(e^{-\beta_c|E(J,\mathbb Z^3\setminus B_t)|}\). There is no replacement by the one-current six-reflection domain, by a Gaussian proper-Q law, or by an independently tilted current. Neither a source-escape upper bound nor a joint bound on \(\mathcal J_{R,cR}\) is proved for the original lattice here.

## 3. A genuine tree experiment at one fixed coupling

Let \(\mathbb T_b\) be the infinite rooted tree with \(b\ge2\) children at every vertex. The root degree is \(b\), all other degrees are \(b+1\), and \(\mathbb B_j\) denotes its graph ball of integer radius \(j\). Fix one coupling \(\beta>0\), and write
\[
 \tau=\tanh\beta,\qquad
 m=b\tau>1,\qquad
 a=b\tau^2<1.
 \tag{SEA13}
\]
Equivalently \(1/b<\tau<1/\sqrt b\). All following free laws are the actual limits of finite free rooted balls; no other infinite-tree boundary prescription is substituted.

Use \(B=\mathbb B_r\), \(A=\mathbb B_t\), where integers \(t\ge r\) grow with \(t-r\to\infty\); in particular \(r=\lfloor R\rfloor\), \(t=\lfloor cR\rfloor\) for any fixed \(c>1\) are admissible. The full double vacuum is drawn on \(\mathbb T_b\), independently of the complete FK root set in \(A\). Define \(S_t\) to be the exact uneroded survivor relative to \(\mathbb T_b\setminus\mathbb B_t\).

The elementary laws are exact:

* Every structural edge in a finite tree is a bridge. Under free FK its conditional open probability is \(\tau\), independently of all other edges. Thus the finite and limiting free FK laws are independent Bernoulli \(\tau\).
* Every vacuum count on a finite tree edge is even. The factorial weight factorizes, with
\[
 P(n_e=2k)=\frac{\beta^{2k}}{(2k)!\cosh\beta}.
 \tag{SEA14}
\]
The original finite-free current limit is the product of these edge laws. For the two independent full currents, their total support is independent Bernoulli \(p=\tau^2\), because the probability that both counts vanish is \(\operatorname{sech}^2\beta=1-\tau^2\).
* In the fixed-source tree law with marks \(0,x\), the unique root-to-\(x\) path has odd edge counts, normalized by \(\sinh\beta\); every other edge has the even law SEA14. Consequently the source/vacuum total support consists of that forced path and independent Bernoulli \(p=\tau^2\) on all its other edges. These are untruncated current laws, not a support approximation.
* The zero-field free correlation is \(G(0,x)=\tau^{|x|}\). The finite containing-ball correlation is the same. Therefore
\[
 \chi_r:=\chi_{\mathbb B_r}(\mathbb B_t)
       =\sum_{j=0}^r (b\tau)^j
       =\frac{m^{r+1}-1}{m-1},
 \qquad \theta=1
 \tag{SEA15}
\]
for every \(t\ge r\).

For completeness, the current assertions follow by summing degree parity across a bridge and then factoring the factorial weights. A tree source set determines each edge parity uniquely. Conversely those edge parities satisfy every vertex constraint, so there are no remaining dependencies. The FK assertion follows because deleting a bridge always separates its two endpoints, giving conditional open probability
\((1-e^{-2\beta})/(1+e^{-2\beta})=\tau\). The spin correlation follows either from this free FK law or by successive summation of leaves. These derivations also establish the infinite free limits directly, edge by edge.

The survivor is decided in \(\mathbb B_{t+1}\), and its zero cut gives the same conditional free-vacuum factorization as Section 2. In particular this example has none of the erosion-induced source failure of VA23.

The actual root-mass law is
\[
 d\nu_{r,t}(K)
   =\frac{|K\cap\mathbb B_r|}{\chi_r}\,
        d\phi_{\mathbb B_t}^{\mathrm f}(K).
 \tag{SEA16}
\]
The complete root set, including its vertices between radii \(r\) and \(t\), is retained. The outer current pair is independent of that entire draw.

## 4. Almost complete susceptibility retention in the actual survivor

For a mark \(x\) at depth \(k\le r\), let \(\gamma_x\) be the unique root-to-\(x\) path. Since the ambient graph is a tree, the ordinary free correlation on \(S_t\), extended by zero when either endpoint is missing, is
\[
 1_{\{0,x\in S_t\}}G_{S_t}(0,x)
   =\tau^k\,1_{\{\gamma_x\subseteq S_t\}}.
 \tag{SEA17}
\]
If the path is missing, the marked vertices either are absent or lie in distinct induced components; otherwise all omitted branches are pendant to the retained path and have no effect on its correlation.

If some vertex of \(\gamma_x\) connects to the outside in the vacuum-pair support, a simple such path has a last vertex \(v\) on \(\gamma_x\). If \(v\) has depth \(j\), the remaining path goes down a descendant branch outside \(\gamma_x\), has length \(t+1-j\), and uses only independent Bernoulli \(p\) edges. There are at most \(b^{t+1-j}\) candidates. The same description holds when \(\gamma_x\) has first been forced by the source insertion: all edges after the last spine vertex remain outside the forced path. Thus, in either description,
\[
 P(\gamma_x\not\subseteq S_t)
 =P^{\{0\}\triangle\{x\},\varnothing}
        (0\leftrightarrow\mathbb T_b\setminus\mathbb B_t)
 \le \sum_{j=0}^k a^{t+1-j}
 \le \frac{a^{t+1-r}}{1-a}
 =:\varepsilon_{r,t}.
 \tag{SEA18}
\]
The first probability uses the vacuum survivor and the second uses the source-pair survivor; they are different laws with the displayed equal event probability. Equality follows by deleting the forced spine edges from the possible exits: nonconnection of every spine vertex is precisely absence of all such off-spine exits. No support ordering between general current laws is asserted.

Summing SEA17 over all hard-ball marks and dividing by SEA15 gives
\[
 0\le
 1-E^{\mathrm{vac}^2}\rho_A(S_t)
 =\zeta_r(\mathcal H_A^{\,c})
 \le\varepsilon_{r,t}\longrightarrow0 .
 \tag{SEA19}
\]
Here \(\zeta_r\) is the tree's genuine marked source/vacuum law from SEA7, with weights \(\tau^{|x|}/\chi_r\). This is the exact hard-ball bias and its actual source normalizer. For every fixed \(c>1\), the error decays exponentially in \(r\). It is a theorem for these tree laws, not a transferred cubic estimate.

## 5. The actual attachment average nevertheless vanishes

### 5.1 A boundary event gives a necessary condition for separation

Let \(Z_j=|K\cap\partial\mathbb B_j|\). Under the actual free FK law in \(\mathbb B_t\), \((Z_j)_{0\le j\le t}\) is a Galton–Watson process starting with \(Z_0=1\), with offspring distribution \(\operatorname{Bin}(b,\tau)\). Its offspring generating function is
\[
 f(u)=(1-\tau+\tau u)^b,\qquad f'(1)=m>1,
 \qquad W_r=\sum_{j=0}^r Z_j .
 \tag{SEA20}
\]
Only the finite root cluster up to generation \(t\) is sampled for the FK experiment.

Each vertex of \(K\cap\partial\mathbb B_t\) has exactly \(b\) distinct edges to the outside. If any one of those edges is occupied by the independent double-vacuum support, the unthickened disconnection fails. Conditional on the complete \(K\), those edge events are independent. Consequently
\[
 \begin{split}
 \overline q_t(K)
  &:=P^{\mathrm{vac}^2}
       (K\not\leftrightarrow\mathbb T_b\setminus\mathbb B_t)
       \le (1-\tau^2)^{bZ_t}=s_0^{Z_t},\\
 d_t(K)&=\beta bZ_t,\\
 \widehat q_t(K)
  &:=e^{-d_t(K)}\overline q_t(K)
       \le [e^{-\beta b}(1-\tau^2)^b]^{Z_t}
       =s_\beta^{Z_t}.
 \end{split}
 \tag{SEA21}
\]
Both \(s_0\) and \(s_\beta\) belong to \((0,1)\). The direct-edge factor has been kept in the exact definition and in its bound. The first bound also shows that its removal would not cure the obstruction. Paths beginning at other parts of \(K\) can only further reduce the probabilities.

### 5.2 A marked branching calculation, with the original mass in the numerator

Write \(f^j\) for the \(j\)-fold composition, with \(f^0(u)=u\). For any fixed \(s\in(0,1)\), the branching property gives the exact identity
\[
 \begin{split}
 E[Z_j s^{Z_t}]
 &= E[Z_j (f^{t-j}(s))^{Z_j}]\\
 &=f^{t-j}(s)\,(f^j)'(f^{t-j}(s)),\\
 E[W_r s^{Z_t}]
 &=\sum_{j=0}^r
        f^{t-j}(s)\,(f^j)'(f^{t-j}(s)).
 \end{split}
 \tag{SEA22}
\]
This is derived from the generating function \(E u^{Z_j}=f^j(u)\). It is not a replacement of the size-biased law by an unweighted survival probability.

There is a smallest fixed point \(q\in(0,1)\) of \(f\), and \(f'(q)<1\). To check these facts without a branching-limit theorem, note that \(f(0)>0\), \(f(1)=1\), \(f'(1)>1\), and \(f(u)-u\) is strictly convex. It is negative just below one, has exactly one earlier zero \(q\), and has negative derivative there. Its sign on either side of \(q\) also shows \(f^n(s)\to q\) for every \(s\in[0,1)\). Since \(P(Z_n=0)=f^n(0)\uparrow q<1\), the corresponding infinite free FK law has positive probability of an infinite root cluster. For the vacuum support, the mean number at depth \(n\) is \(a^n\to0\), so the probability of a root path to that depth tends to zero. This verifies the claimed distinction between the two percolation regimes.

Choose \(q_* \in(q,1)\) and \(\kappa<1\) so that \(f'(u)\le\kappa\) on \(0\le u\le q_*\). For the fixed \(s\), there is \(n_0(s)\) with \(f^n(s)\le q_*\) for all \(n\ge n_0(s)\). If \(t-r\ge n_0(s)\), every factor in the chain-rule product for
\((f^j)'(f^{t-j}(s))\) is at most \(\kappa\). Therefore
\[
 E[W_r s^{Z_t}]
 \le\sum_{j=0}^r\kappa^j
 \le\frac1{1-\kappa}.
 \tag{SEA23}
\]
All constants are independent of \(r,t\) after this specified finite offset. This calculation does not invoke a martingale limit, condition on eventual extinction or alter the original FK root set.

Averaging SEA21 under SEA16 now proves
\[
 \overline Q_{r,t}
    \le\frac{C_{s_0}}{\chi_r}\longrightarrow0,\qquad
 0\le\widehat Q_{r,t}\le\overline Q_{r,t},
 \quad (r\to\infty,\ t-r\to\infty).
 \tag{SEA24}
\]
The exponential growth \(\chi_r\asymp m^r\) in SEA15 is essential here. One can separately use \(s_\beta\) in SEA23, but the displayed common upper bound is sufficient.

### 5.3 The loss is the genuine FK attachment, on the same random domains

On a tree the density SEA4 simplifies, for every supported root set \(J\subseteq s\), to
\[
 a_A(s,J)
 =(1-\tau)^{|E(J,A\setminus s)|}.
 \tag{SEA25}
\]
Indeed every internal edge of the connected tree \(J\) must be open, and every edge from \(J\) to its domain complement must be closed. The internal factors cancel in the ratio; only the additional independent closed bonds remain. Equivalently the normalized current partitions are products of cosh factors and \(e^{-\beta}/\cosh\beta=1-\tau\). This checks the exact density, including the exponential in SEA4.

Apply SEA6 to the actual tree survivor; first-exit events have already stabilized in every finite outer ball containing \(\mathbb B_{t+1}\). Thus
\[
 \begin{split}
 E^{\mathrm{vac}^2}[\rho_A(S_t)\lambda_A(S_t)]
    &=\overline Q_{r,t}\le C_{s_0}/\chi_r,\\
 E^{\mathrm{vac}^2}\lambda_A(S_t)
    &\le E^{\mathrm{vac}^2}[\rho_A(S_t)\lambda_A(S_t)]
       +E^{\mathrm{vac}^2}[1-\rho_A(S_t)]\\
    &\le C_{s_0}/\chi_r+\varepsilon_{r,t}\longrightarrow0,\\
 E^{\mathrm{vac}^2}
       [\rho_A(S_t)(1-\lambda_A(S_t))]
    &\ge1-\varepsilon_{r,t}-C_{s_0}/\chi_r
       \longrightarrow1 .
 \end{split}
 \tag{SEA26}
\]
The same conclusions hold for \(\widehat\lambda\), since it is no larger than \(\lambda\). The ordinary susceptibility loss goes to zero, whereas essentially the entire separation loss comes from the actual attachment factor.

This is also visible without leaving the source-inserted law:
\[
 \zeta_r(\mathcal H_A)\ge1-\varepsilon_{r,t},
 \qquad
 E_{\zeta_r}[1_{\mathcal H_A}(1-\lambda_A(S_t))]
   =\zeta_r(\mathcal H_A)-\overline Q_{r,t}
   \longrightarrow1 .
 \tag{SEA27}
\]
The hatted joint cost has the same limit. Thus an original-type source escape estimate that tends to zero can coexist with a joint attachment cost that tends to one, even with the correct marked current law and normalizer.

For each fixed \(u\in(0,1)\), Markov's inequality gives the simultaneous probability statement
\[
 P^{\mathrm{vac}^2}
   \{\rho_A(S_t)\ge1-u,\ \lambda_A(S_t)\le u\}
 \ge1-\frac{2\varepsilon_{r,t}+C_{s_0}/\chi_r}{u}
 \longrightarrow1 .
 \tag{SEA28}
\]
No favorable FK root-set conditioning was used to prove any average. This last line merely describes a high-probability property of the same original survivor sample.

## 6. Explicit degree-six example: retention of the entire growing spin vector

Take
\[
 b=5,\qquad \tau=\frac14,\qquad
 \beta=\operatorname{arctanh}\frac14,\qquad
 t=3r,\qquad
 a=\frac5{16},\quad m=\frac54,\quad
 \chi_r=4\big[(5/4)^{r+1}-1\big].
 \tag{SEA29}
\]
The maximum degree is six, the coupling is one fixed positive number, and the distance from the source ball to the target is \(2r+1\) graph edges.

### 6.1 An explicit attachment constant with no asymptotic branching input

For \(f(u)=(3/4+u/4)^5\), the value \(s_0=(15/16)^5\) is below \(3/4\), and
\[
 f(3/4)=(15/16)^5<3/4,\qquad
 \sup_{0\le u\le3/4} f'(u)
 =\frac54(15/16)^4
 =\frac{253125}{262144}
 =:\kappa<1 .
 \tag{SEA30}
\]
Every iterate starting from \(s_0\) stays in this interval. SEA23 therefore applies with \(n_0=0\), for all \(t\ge r\), and gives the fully explicit estimate
\[
 \overline Q_{r,t}
 \le\frac{262144}{9019\,\chi_r},
 \qquad
 \widehat Q_{r,t}\le\overline Q_{r,t}.
 \tag{SEA31}
\]
Bounds larger than one at small radii are harmless. The claimed conclusion is their eventual decay. All constants in SEA29–SEA31 follow by exact algebra; no numerical fit or computational iteration is needed.

### 6.2 Containment of the whole source ball

If any vertex of \(\mathbb B_r\) connects to the outside of \(\mathbb B_t\) in the vacuum pair, some vertex at depth \(r\) has a descending occupied path of length \(t+1-r\) to that outside. There are \(b^r\) possible starting vertices and at most \(b^{t+1-r}\) such paths per vertex; every path uses independent Bernoulli \(p=\tau^2\) edges. Therefore
\[
 \begin{split}
 \alpha_{r,t}
 &:=P^{\mathrm{vac}^2}(\mathbb B_r\not\subseteq S_t)
 \le b^r a^{t+1-r},\\
 \alpha_{r,3r}
 &\le\frac5{16}\left(\frac{125}{256}\right)^r
 \longrightarrow0 .
 \end{split}
 \tag{SEA32}
\]
This is stronger than needed for susceptibility retention, and uses the particular fixed ratio. It is not asserted for every \(c>1\); SEA19 and SEA26, which concern susceptibility and attachment, already hold for every such ratio.

Suppose now that \(s\supseteq\mathbb B_r\) is a possible survivor value. Each connected component of \(s\setminus\mathbb B_r\) is a finite tree attached to \(\mathbb B_r\) by at most one edge, or is disconnected from it. Successively summing its leaf spins contributes factors \(2\cosh\beta\) independent of the adjacent retained spin. The induced couplings in \(\mathbb B_r\) are unchanged. Hence the ordinary free Ising marginal on the entire \(\mathbb B_r\) is exactly
\(\mu_{\mathbb B_r}^{\mathrm f}\), also the marginal of \(\mu_{\mathbb B_t}^{\mathrm f}\). This is an equality of joint distributions, for every such \(s\), not only an equality of a variance or a fixed number of moments.

For any survivor \(s\), sample ordinary free spins on \(s\) and define the zero-extended source vector
\[
 \Sigma_r^{\,s}
   =(\sigma_x1_{\{x\in s\}})_{x\in\mathbb B_r}
   \in\{-1,0,1\}^{\mathbb B_r}.
 \tag{SEA33}
\]
Let \(\mathcal M_{r,t}\) be its annealed law under the original vacuum survivor, and embed \(\mu_{\mathbb B_r}^{\mathrm f}\) into the same vector space, supported on vectors with no zeros. Conditional on \(\mathbb B_r\subseteq S_t\), the marginal is exactly this free law by the preceding leaf summation. Conditional on failure, the vector has at least one zero. Thus for a probability law \(\eta_{r,t}\) supported on the latter, disjoint subset,
\[
 \mathcal M_{r,t}
  =(1-\alpha_{r,t})\mu_{\mathbb B_r}^{\mathrm f}
      +\alpha_{r,t}\eta_{r,t},
 \qquad
 d_{\mathrm{TV}}(\mathcal M_{r,t},\mu_{\mathbb B_r}^{\mathrm f})
  =\alpha_{r,t}.
 \tag{SEA34}
\]
Here \(d_{\mathrm{TV}}(\mu,\nu)=\sup_E|\mu(E)-\nu(E)|\), equivalently half the finite sum of absolute mass differences. If \(\alpha_{r,t}=0\), an arbitrary law on the zero-vector subset can be assigned to the unused \(\eta\) term. The equality and SEA32 prove convergence in total variation of the complete growing-dimensional source vector. The conditional spin law is an explicitly sampled ordinary free law; no current has been reinterpreted as a spin.

On the containment event, \(\rho_A(S_t)=1\) exactly. Combining the exact marginal statement with SEA26 and Markov's inequality yields, for every fixed \(u>0\),
\[
 \begin{split}
 P^{\mathrm{vac}^2}
 \{\mathbb B_r\subseteq S_{3r},\ \lambda_A(S_{3r})\le u\}
 &\ge1-\alpha_{r,3r}
   -\frac{\varepsilon_{r,3r}
          +262144/(9019\chi_r)}{u}
 \longrightarrow1 .
 \end{split}
 \tag{SEA35}
\]
For every domain in this event, the entire growing-ball free spin marginal is exactly retained while its genuine FK attachment factor is at most \(u\). The original root-mass experiment itself has not been conditioned on this event or changed.

## 7. What this does and does not close

SEA19, SEA24 and SEA26 disprove a general transfer from almost complete ordinary susceptibility retention in an actual double-vacuum zero-cut survivor to a positive lower bound for the associated FK separation average. SEA32–SEA35 give the stronger version with the entire growing source-ball spin marginal. In particular no uniformly vanishing bound for the attachment loss in terms of only the source escape loss or the retained source-spin marginal can hold over this class.

The mechanism is explicit: free FK branches reproduce with mean \(b\tau>1\), whereas independent double-vacuum branches reproduce with mean \(b\tau^2<1\). The source-current law forces one marked path but leaves the latter subcritical branching law away from it. The actual hard-ball FK mass bias instead emphasizes many late-generation FK vertices. Their independent outer current edges and their actual direct-edge costs force the separation average down. The proof keeps both laws rather than equating them.

At the same time the ambient tree has exponentially many sites at a fixed graph distance, and \(\beta\) is above the free FK percolation threshold of that tree. The prescribed cubic lattice has polynomial volume growth and is evaluated at its own critical point. The explicit example uses \(\operatorname{arctanh}(1/4)\), not a newly asserted numerical value of the cubic \(\beta_c\). The graph has no cubic embedding preserving these unit-edge balls. Those differences are indispensable to the present example and remain available to a successful original-model proof.

This result therefore refines the routing after B18: paying only a source-current escape estimate, even one with an error tending to zero and even with a valid zero-cut factorization, is not a general replacement for the joint cost SEA12. A useful cubic proof must control its actual attachment term using information that the counterexample lacks, such as the original critical geometry or a quantitative joint law. No such quantitative cubic input has been supplied here.

The original required fixed pure-power normalization, exponent range, full real mesh, all mixed Schwartz moments, non-Gaussian amplitude, OS and clustering properties, smooth separated kernels and complete Möbius covariance remain unresolved. No tree statement is inserted as a premise proving any of them.

## 8. Sources, formation and failed directions

The entire root guide available locally, unit ENTRY, input/problem and input/README were read. After root reported the changed guide, the actual frozen remote AGENTS.md at 10ca00b was fetched and read completely; its blob is 0f0b092d419aeb62b1cccce22a8c66929b38e05a and its length is 817 bytes. The local older guide was preserved. AGENTS2 was not opened.

The full B18 VA main, its complete final review, the full post-freeze routing note and full development record were read. The VA main is blob 57783e4bb5e42b6ffa0ded8af1cc6b00eb4acbda, 34,747 B /430 LF, SHA256 056fba868d08735e1389404d02cc3ba5f215ca1d2aa8b2e95f3711cddb8635b3. The final review is blob 4cd592ae69027c61cb5bdc7d7e51bfeb74995022, 42,897 B /268 LF. These supply the adopted finite FK density, original kernel, current local-limit scope and the correctly separated prior decorated-graph obstruction. The routing note supplies provenance for the already paid VCB zero-cut mechanism; VCB, CCE, TSB, SD and SF ancestors were not newly read in full by this author and are not claimed as additional freshly audited sources.

The full ZCC main and its complete final review were independently fetched at 10ca00b and read completely. Their blobs are 8eb785064936b2f29383ca6025a00cf3a0e805c0 and 7253f0da778ad846654a9b5a7f6c2d56f4347709. The main is 28,896 B /334 LF, SHA256 fd98a336052971da881b126a42ce41529e6a948aa5449e463e16f783c3f47edd. ZCC13 is the adopted fixed-source local-current construction. Its complete-component field identity and simple marked switching identity are credited existing results, not B19 novelty. The current B99 report's ZCC passages were used to locate the final review and to register its late NW/CL attribution; those earlier main proofs were not themselves adopted or newly read. The source ledger distinguishes these bounded navigation reads from the two full ZCC bodies.

The author first tried to formulate the exact original joint estimate without a changed law. That led to SEA8–SEA12, but the source insertion leaves a separate nonnegative attachment cost. Dropping that factor supplies an upper bound, and a crude all-closed-cut lower bound from VA19–VA20 retains an uncontrolled large random cut cost. Neither operation paid the target. Reusing the separate one-current six-reflection retention rate would change the domain law, so it was not used. Speculative comparisons of lambda with only ordinary source retention were abandoned; the tree construction gives a concrete obstruction to such a general comparison.

The tree result, its forced-path exit bound, mass-biased branching derivative formula, explicit rational constants and full-vector strengthening were derived by this author. Root received the proposed results and requested that the full source bias, ordinary-spin marginal and scope be written completely. Root supplied no formula, proof repair or computational result. The future reviewer was not involved in forming this manuscript. The planned review is nonparticipant review, with any later synopsis exposure to be disclosed separately.

An optional attempt to match the example's coupling to the cubic numerical \(\beta_c\) was considered and then stopped. A bounded primary lookup found Beffara–Duminil-Copin, arXiv:1010.0526v3, and inspected the square-lattice normalization and critical-temperature theorem statement; no full proof audit or cubic matching theorem was adopted. The explicit interval SEA13 and fixed choice SEA29 already give the required mechanism obstruction. The unused primary lookup is recorded as a stopped source branch, not as a premise or as a claim about the cubic \(\beta_c\).

One guessed remote review path under msg returned an error. The actual B99 report provided the correct work/review-zero-field-complete-component-response.md path, whose full fetch succeeded. Two aggregate local displays were truncated by the response budget; complementary reads of VA review LF1–40 and LF190–245 recovered the affected intervals, in addition to the original LF1–140 and LF141–268 displays. No incomplete display is certified by its hash. The exact source payloads, paths, identities, reading scopes and these failures are bound in the source intake.

No mathematical program, symbolic checker, finite-spin enumeration, current truncation, simulation, numerical scan or old verification program was run. All mathematics above was checked analytically. Code was used only for source retrieval, text preservation, identity calculation and the author freeze. Only the author's new B19 files in this unit and transient scratch files were written. Earlier proofs, other units, shared navigation, existing unsubmitted work and remote state were left unchanged.

The exact completed text and its source/development companions are to be bound by a separate author-freeze receipt before the independent full review. That receipt and the author's analytic check are not independent review votes.

