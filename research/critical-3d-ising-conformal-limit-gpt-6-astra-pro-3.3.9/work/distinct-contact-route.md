# Four distinct response sources and the vacuum bridging cost

**Scratch analytical candidate; Ising 3.3.9. Author: `/root/distinct_contact_route`. Date: 2026-10-12 UTC.**  
**Status: frozen author candidate for a complete designated nonauthor review; not yet independently accepted.**

This manuscript keeps the exact magnetic-response root bias and the complete single physical current. It isolates the four-distinct-occurrence contribution, reconstructs its precise relation to the classical Lebowitz identity, and identifies a nonnegative vacuum bridging term that prevents reversing that identity without another estimate. It also gives an explicit diffuse, same-source finite-path family whose variance-normalized spin observable tends to a non-Gaussian Rademacher variable while the **entire** magnetic-response contact probability, with every ghost count retained, tends to zero. The latter is a varying-coupling path obstruction to a general converse. It is not the prescribed three-dimensional critical model and does not disprove the original conjecture.

The original infinite critical free nearest-neighbor model, its full Gaussian source at every real scale, and the original non-Gaussian conformal-limit problem retain their definitions and **OPEN** status. No mathematical program, simulation, symbolic enumeration or old mathematical checker was run.

## 1. Exact source and current conventions

First let H be a finite free zero-field pair-Ising graph with finite nonnegative couplings, and let w be a nonnegative nonzero source. Write
\[
 M=\sum_xw_x\sigma_x,\qquad V=E M^2>0,\qquad
 X=M/\sqrt V,\qquad \mathcal L(u)=E e^{uX},\qquad
 a=u/\sqrt V,\quad b_x=aw_x,\quad u>0.
 \tag{DCR1}
\]
Fields are coefficients in the Gibbs exponent. Put G(S)=E sigma_S for the parity-reduced spin product, and let P_0^S be the original zero-field integer-current law with boundary S. Every positive physical edge count, including a positive even count, is retained in its support. In weighted expressions a zero source partition contributes zero before normalization.

Use precisely the CTR3 Palm augmentation of the actual magnetic-response law. Its even count J includes the reattached marked ghost occurrence, its ordered tuple is z=(z_1,...,z_j), and S(z) contains the sites with odd tuple multiplicity:
\[
 \widehat{\mathsf Q}_{w,u}(J=j,Z=z,dn)
 =\frac{a^j}{(j-1)!\,u\mathcal L'(u)}
   \prod_{i=1}^jw_{z_i}\,
   G(S(z))\,P_0^{S(z)}(dn),\qquad j\ge2\text{ even}.
 \tag{DCR2}
\]
The marked root is r=z_1. Delete that one ghost occurrence without changing any physical count. The residual odd ghost set is A_r=S(z) triangle {r}; if C_r(n) is the complete physical component of r, then
\[
 H_{\rm con}=\{|A_r\cap C_r|\ge3\},\qquad
 q_w(u)=\widehat{\mathsf Q}_{w,u}(H_{\rm con}).
 \tag{DCR3}
\]
Thus DCR2 samples the actual marginal
\[
 \frac{b_rm_b(r)}{u(\log\mathcal L)'(u)}\,
                    \mathbb R_b^{\{r\}}(dn).
\]
It does not condition an unweighted vacuum current to be nonempty or choose a uniform physical root. The factor (j-1)! and the denominator u mathcal L' are both retained throughout.

The same definitions apply to the original model with
\[
 w=w_N,\qquad w_N(x)=e^{-|x|_2^2/(2N^2)},\qquad
 N\ge1\text{ real},\qquad V=V_N,\quad\mathcal L=L_N.
 \tag{DCR4}
\]
That actual fixed-summable-source current is the adopted CC construction. CC proves that all components of each fixed finite-even-source current, and of the resulting localized-field mixture, are finite. Hence finite-component parity makes DCR3 identical to the threshold-two contact in peer OIA. This assertion concerns a single current, not a union with an independent vacuum current.

The repeated-label Wick inequality OSG17 gives
\[
 E X^{2k}\le(2k-1)!!,\qquad
 u^2\le u\mathcal L'(u)\le u^2e^{u^2/2}.
 \tag{DCR5}
\]
The second inequality follows coefficient by coefficient from the even moment series. It is not obtained by differentiating a pointwise MGF inequality. All ensuing tuple sums are nonnegative. For the original Gaussian source they are absolutely bounded at each fixed N,u by its finite deterministic source mass.

## 2. Four distinct occurrences, the repeated-root sector, and the exact small-field coefficient

For four distinct vertices A={x_1,x_2,x_3,x_4}, define
\[
 c_H(A)=G_H(A)\,P_{H,0}^{A}
       (x_1,x_2,x_3,x_4\text{ belong to one physical component}).
 \tag{DCR6}
\]
This is symmetric in the four labels. Write the ordered, pairwise-distinct source contraction as
\[
 \mathfrak c_{H,\ne}(w)
 =\frac1{V^2}
   \sum_{x_1,x_2,x_3,x_4\ {\rm pairwise\ distinct}}
       w_{x_1}w_{x_2}w_{x_3}w_{x_4}\,c_H(A).
 \tag{DCR7}
\]
The corresponding original-model quantity is denoted mathfrak c_(N,ne), with its actual infinite fixed-source current in DCR6. On J=4 with all four occurrences distinct, the physical source is exactly A and the residual odd set consists of the other three labels. Therefore contact is precisely the event in DCR6, and DCR2 gives the exact identity
\[
 \boxed{\quad
 q_{4,\ne}(u):=
 \widehat{\mathsf Q}_{w,u}(H_{\rm con},J=4,Z_i\text{ all distinct})
 =\frac{u^4}{6u\mathcal L'(u)}\,\mathfrak c_{H,\ne}(w).
 \quad}
 \tag{DCR8}
\]
The factor 1/6 is (4-1)! inverse. No additional factor four is introduced when the ordered tuple already retains its marked first slot.

There is an exact classification of the remaining J=4 contact records. A residual triple can have three odd sites only if its three occurrences are distinct. If the complete tuple is not pairwise distinct, its marked root must then equal exactly one of those three sites. The full multiplicity pattern is (2,1,1), and the repeated site is the root. All other repeated J=4 patterns have fewer than three residual odd sites and give no contact.

For distinct y,z, their two-source current connects them almost surely in a finite graph; the same holds in the original infinite current by CC finiteness and parity. Let C_y denote this complete component. Define
\[
 \mathfrak r_H(w)=\frac1{2V^2}
 \sum_{y\ne z}w_yw_zG_H(y,z)
 E_{H,0}^{\{y,z\}}
       \sum_{r\in C_y\setminus\{y,z\}}w_r^2.
 \tag{DCR9}
\]
This is exactly the repeated-root contribution of CPG11, with its necessary ordered-endpoint factor 1/2. An unordered pair {y,z} has six residual orderings, which cancel 3!; using ordered y,z counts that multiset twice. Consequently, with
\[
 \kappa_w^{\rm con}=\frac16\mathfrak c_{H,\ne}(w)+\mathfrak r_H(w),
 \qquad \nu_w(u)=\frac{u^2}{u\mathcal L'(u)},
 \tag{DCR10}
\]
the complete four-occurrence contact probability is
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{w,u}(H_{\rm con},J=4)
       =u^2\nu_w(u)\kappa_w^{\rm con}.
 \quad}
 \tag{DCR11}
\]
In particular 0≤kappa_w^con≤1/2 by DCR5 and the fourth-moment coefficient. If W_2=sum_x w_x^2 and lambda=V/W_2, the CPG bound, or directly bounding the innermost sum in DCR9 by W_2, gives
\[
 0\le\mathfrak r_H(w)\le\frac{W_2}{2V}=\frac1{2\lambda}.
 \tag{DCR12}
\]

The contribution of all larger counts is uniformly controlled without changing the source law. From DCR2 and DCR5,
\[
 \begin{split}
 0&\le\widehat{\mathsf Q}_{w,u}(H_{\rm con},J\ge6)
       \le\widehat{\mathsf Q}_{w,u}(J\ge6)\\
 &\le\frac1{u^2}\sum_{k\ge3}
          \frac{u^{2k}}{2^{k-1}(k-1)!}
       =e^{u^2/2}-1-\frac{u^2}{2}.
 \end{split}
 \tag{DCR13}
\]
Contact cannot occur at J=2. Combining DCR11-DCR13, for every fixed U>0 and 0<u≤U,
\[
 \boxed{\quad
 \left|\frac{q_w(u)}{u^2}-\kappa_w^{\rm con}\right|
 \le u^2\left(\frac14+\frac{e^{U^2/2}}8\right).
 \quad}
 \tag{DCR14}
\]
Indeed the denominator error is at most (1-e^(-u^2/2))/2≤u^2/4; the remainder divided by u^2 is at most u^2 e^(U^2/2)/8. Thus kappa_w^con is exactly the first contact coefficient lim_(u downarrow 0) q_w(u)/u^2, and the convergence is uniform over all these normalized Ising sources.

For the original model lambda_N=V_N/W_(2,N)→infinity is paid in CPG18. In particular DCR12-DCR14 imply
\[
 \boxed{\quad
 \left|\frac{q_N(u)}{u^2}-\frac16\mathfrak c_{N,\ne}\right|
 \le\frac1{2\lambda_N}
      +u^2\left(\frac14+\frac{e^{U^2/2}}8\right),
 \qquad 0<u\le U.
 \quad}
 \tag{DCR15}
\]
This determines what is left in the first field coefficient once the repeated-root sector vanishes. It gives no positive lower bound on mathfrak c_(N,ne), and it does not say that higher-count contact is negligible at an arbitrary fixed non-small field.

## 3. The finite Lebowitz identity contains an additional current

This section is a finite identity. For four distinct vertices a,b,c,d let A={a,b,c,d}, and set
\[
 U_4(a,b,c,d)=G_H(A)-G_{ab}G_{cd}-G_{ac}G_{bd}-G_{ad}G_{bc}.
 \tag{DCR16}
\]
Independently sample n with sources A and m with empty sources. Let Conn_1 mean that A belongs to one component of n, and Conn_2 that A belongs to one component of n+m. Define the weighted vacuum bridging term
\[
 e_H(A)=G_H(A)P_H^{A,\varnothing}
                     (\operatorname{Conn}_2\setminus\operatorname{Conn}_1).
 \tag{DCR17}
\]
Then
\[
 \boxed{\quad
 -\frac12U_4(a,b,c,d)
 =G_H(A)P_H^{A,\varnothing}(\operatorname{Conn}_2)
 =c_H(A)+e_H(A),\qquad e_H(A)\ge0.
 \quad}
 \tag{DCR18}
\]

Here is the finite switching proof, including its event. Fix the total multigraph n+m with its edge occurrences distinguished. Switch colors along a path from a to b chosen deterministically from that total graph, when such a path exists. This weight-preserving involution maps the source allocation (A,emptyset) to ({c,d},{a,b}). Conversely the second current in the latter allocation supplies an a-to-b path, so the event is automatic there. Summing the distinguished colorings with their common factorial weights gives
\[
 G_{ab}G_{cd}
 =G_H(A)P_H^{A,\varnothing}(a\leftrightarrow b\text{ in }n+m),
 \tag{DCR19}
\]
and the other two pairings follow in the same way. If a source partition vanishes, these are unnormalized zero-weight identities.

Every component of the finite total graph contains an even number of vertices of A. Its source partition is consequently either one group of four or two groups of two. The sum of the three indicators a↔b, a↔c and a↔d is three in the first case and one in the second. Summing DCR19 therefore gives the first equality in DCR18. The second equality uses the literal inclusion Conn_1 subset Conn_2 in the product coupling. The vacuum has not been silently dropped or incorporated into the original single-current law.

Let
\[
 \mathfrak d_{H,\ne}(w)=\frac1{V^2}
       \sum_{x_1,\ldots,x_4\ {\rm pairwise\ distinct}}
           w_{x_1}\cdots w_{x_4}[-U_4(x_1,x_2,x_3,x_4)],
\]
\[
 \mathfrak e_{H,\ne}(w)=\frac1{V^2}
       \sum_{x_1,\ldots,x_4\ {\rm pairwise\ distinct}}
           w_{x_1}\cdots w_{x_4}e_H(A).
 \tag{DCR20}
\]
The ordered sums then satisfy
\[
 \boxed{\quad
 \frac12\mathfrak d_{H,\ne}
     =\mathfrak c_{H,\ne}+\mathfrak e_{H,\ne},\qquad
 q_{4,\ne}(u)
 =\frac{u^4}{12u\mathcal L'(u)}
          [\mathfrak d_{H,\ne}-2\mathfrak e_{H,\ne}].
 \quad}
 \tag{DCR21}
\]
Thus classical switching gives a direct upper bound for the four-distinct single-current contact, not a lower bound from the fourth defect. The exact omitted term is nonnegative and can use most of the defect, as Section 6 proves even with one diffuse source.

## 4. Original infinite Gaussian source: what passes exactly

For the prescribed original model, define c_c(A) by DCR6 using its actual infinite single-source current. The complete single-component event does converge under genuine finite free-box exhaustion, using the previously paid CC finiteness. To see both directions, first note that a connection of all four sites has a witness consisting of finitely many positive edges. If not all four sites are connected in the limiting current, the component of a is finite almost surely. Its full vertex set, internal connection to a, and zero counts on its finite edge cut give a finite-coordinate witness for the failure of all-four connectivity. This witness remains a disconnection witness in every sufficiently large finite box. The finite-edge laws converge by CC, and increasing finite witness families for both alternatives exhaust a probability-one set. Consequently
\[
 P_{H,0}^{A}(\operatorname{Conn}_1)
    \longrightarrow P_{c,0}^{A}(\operatorname{Conn}_1),\qquad
 c_H(A)\longrightarrow c_c(A).
 \tag{DCR22}
\]
No finiteness assertion for a double current is involved in this argument.

The four-spin and two-spin moments converge at fixed sites as well. Define
\[
 e_c(A)=-\frac12U_{4,c}(A)-c_c(A)
         =\lim_{H\uparrow\mathbb Z^3}e_H(A)\ge0.
 \tag{DCR23}
\]
At every fixed real N, the full Gaussian weight has finite sum. The bounds c_H(A)≤1 and |U_(4,H)(A)|≤4 dominate the entire ordered four-source sums by a summable product. Thus the normalized source contractions converge at fixed N, and
\[
 \boxed{\quad
 \frac12\mathfrak d_{N,\ne}
      =\mathfrak c_{N,\ne}+\mathfrak e_{N,\ne},\qquad
 q_{N,4,\ne}(u)
 =\frac{u^4}{12uL_N'(u)}
             [\mathfrak d_{N,\ne}-2\mathfrak e_{N,\ne}].
 \quad}
 \tag{DCR24}
\]
Here mathfrak e_(N,ne) is the nonnegative **fixed-source outer limit of the finite vacuum bridging cost**, or equivalently the scalar difference in DCR23. It is not identified in this manuscript with a nonlocal event of an independently sampled infinite double current. That stronger identification would require paying the relevant union-event passage. It is unnecessary for DCR23-DCR24.

The original q, w_N, V_N, root prior and critical state are unchanged. The limit order is fixed sites and fixed N,u before any scale limit. The Gaussian source is not replaced in a conclusion by a compact truncation. DCR24 does not establish a bound on mathfrak e_(N,ne) sufficient to produce positive mathfrak c_(N,ne).

## 5. An exponential fixed-mark obstruction at one fixed coupling

Take the finite free path with vertices 0,1,...,ell+2, at one fixed coupling beta>0, and mark
\[
 a=0,\qquad b=1,\qquad c=\ell+1,\qquad d=\ell+2,
 \qquad t=\tanh\beta,\quad s=\operatorname{sech}\beta,
 \quad r=1-s,
 \qquad \ell\ge1.
 \tag{DCR25}
\]
On a tree the source set uniquely determines each edge parity. Under P_0^A the two terminal edges have odd counts and are occupied, whereas all ell gap edges have even counts. Conditional on these fixed parities the counts on distinct edges are independent. An even edge is zero with probability sech beta=s. Hence
\[
 G_H(A)=t^2,\qquad c_H(A)=t^2r^\ell.
 \tag{DCR26}
\]
With an independent vacuum current added, a gap edge is unoccupied only when both even counts vanish, of probability s^2. Its occupied probability becomes 1-s^2=t^2. Therefore
\[
 -\frac12U_4(A)=t^2(t^2)^\ell,\qquad
 \boxed{\quad
 \frac{c_H(A)}{-U_4(A)/2}
       =\left(\frac{1-s}{1-s^2}\right)^\ell
       =(1+s)^{-\ell}\longrightarrow0.
 \quad}
 \tag{DCR27}
\]
Thus there is no positive uniform fixed-quadruple reverse factor at even one fixed beta. This includes the finite path with beta=beta_c, but that graph is not the original intact three-dimensional critical lattice. The earlier CO path obstruction concerned intersections of **two independently vacuum-enlarged** two-source components and had a linear factor in ell. DCR27 compares the single four-source current with one vacuum augmentation and has an exponential factor; the experiments and conclusions are different.

This fixed-mark example alone would not settle a same-source averaged converse: positive source averages retain other quadruples. The next construction retains those quadruples, controls all ghost counts, and has a diffuse normalized source.

## 6. A diffuse same-source non-Gaussian limit with vanishing full contact

### 6.1 Model, integer parameter and statement

Let L≥16 be an integer, let H_L be the free path on vertices {1,...,L}, and give every one of its L-1 edges coupling
\[
 \beta_L=\frac34\log L.
 \tag{DCR28}
\]
There is no external field in the base spin law. Use the **one common uniform source** w_i=1 at every vertex, and write
\[
 M_L=\sum_{i=1}^L\sigma_i,\qquad V_L=E M_L^2,\qquad
 X_L=M_L/\sqrt{V_L},\qquad
 \mathcal L_L(u)=E e^{uX_L},\qquad a_L=u/\sqrt{V_L},
\]
\[
 t_L=\tanh\beta_L,\qquad
 s_L=\operatorname{sech}\beta_L,\qquad r_L=1-s_L.
 \tag{DCR29}
\]
Let q_L(u) be **the complete DCR2-DCR3 magnetic-response contact probability for this path and this actual source**. The count J still denotes the total Palm ghost count; L denotes the integer number of path vertices. Neither is identified with the original real Gaussian scale N.

The claimed result is
\[
 X_L\ \Longrightarrow\ \varepsilon,\qquad
 P(\varepsilon=1)=P(\varepsilon=-1)=\frac12,
 \qquad E X_L^k\longrightarrow E\varepsilon^k
 \quad\text{for every fixed integer }k\ge0,
 \tag{DCR30}
\]
\[
 3-E X_L^4\longrightarrow2,\qquad
 \frac{\sum_iw_i^2}{V_L}=\frac L{V_L}\longrightarrow0,
 \tag{DCR31}
\]
but, for every fixed U>0,
\[
 \boxed{\quad
 0\le q_L(u)
 \le\frac{12\cosh(\sqrt2 U)}{L s_L}\,u^2
 \le12\cosh(\sqrt2 U)u^2L^{-1/4},
 \qquad 0<u\le U,\quad L\ge16.
 \quad}
 \tag{DCR32}
\]
In particular
\[
 \sup_{0<u\le U}\frac{q_L(u)}{u^2}\longrightarrow0,
 \qquad
 \int_0^Uq_L(u)\,\frac{du}{u}
 \le\frac{6\cosh(\sqrt2 U)U^2}{L s_L}\longrightarrow0.
 \tag{DCR33}
\]
No critical three-dimensional source estimate or GHSC constant is used in this construction.

### 6.2 Spin normalization and all bounded-field moments

For a free path the variables eta_i=sigma_i sigma_(i+1) are independent, independent also of the uniform sign sigma_1, and
\[
 P(\eta_i=-1)=\frac{1-t_L}{2}
       =\frac1{1+e^{2\beta_L}}\le L^{-3/2}.
 \tag{DCR34}
\]
The event E_L that all eta_i=1 has probability at least 1-L^(-1/2), and on it M_L/L=sigma_1. Since |M_L/L|≤1, all its fixed moments converge to those of sigma_1. This is a direct elementary spin construction.

For an explicit denominator bound use G_L(i,j)=t_L^(|i-j|). The inequalities t_L≥1-2L^(-3/2) and Bernoulli's inequality yield
\[
 L^2\ge V_L=\sum_{i,j=1}^Lt_L^{|i-j|}
 \ge L^2t_L^{L-1}
 \ge L^2(1-2L^{-1/2})\ge\frac{L^2}{2},
 \qquad L\ge16.
 \tag{DCR35}
\]
Thus V_L/L^2→1 and |X_L|≤sqrt 2. This proves DCR30-DCR31, including the normalization; it does not normalize by L while silently calling that the variance.

More precisely the preceding coupling has
\[
 E|X_L-\sigma_1|\le(4+2\sqrt2)L^{-1/2}.
 \tag{DCR36}
\]
For the normalization term, set z=2L^(-1/2)≤1/2 and use (1-z)^(-1/2)-1≤2z. For the remaining term use |M_L/L-sigma_1|≤2 1_(E_L^c) and L/sqrt(V_L)≤sqrt 2.

For every fixed integer k≥0 and U>0, the functions x↦x^k exp(ux) have a common finite Lipschitz constant on |x|≤sqrt 2, |u|≤U. DCR36 consequently gives
\[
 \sup_{|u|\le U}
 \left|\mathcal L_L^{(k)}(u)-\frac{d^k}{du^k}\cosh u\right|
 \le C_{k,U}L^{-1/2}.
 \tag{DCR37}
\]
The derivatives equal E X_L^k exp(u X_L) by the deterministic boundedness. In particular the actual log pressure converges, with every fixed derivative uniformly on bounded real intervals, to log cosh u. Its positive real denominator is bounded below by mathcal L_L(u)≥1. The root-response normalizer remains exactly u mathcal L_L'(u) and satisfies
\[
 u\mathcal L_L'(u)\ge u^2,
 \tag{DCR38}
\]
because its quadratic term is u^2 E X_L^2=u^2 and all remaining even terms are nonnegative.

### 6.3 Actual physical currents conditional on an occurrence record

Fix a tuple in DCR2 and let S be its parity set. The physical source set S determines the edge parities uniquely:
\[
 n_{\{i,i+1\}}\pmod2
   =|S\cap\{1,\ldots,i\}|\pmod2,
 \qquad 1\le i<L.
 \tag{DCR39}
\]
Conversely these parities satisfy exactly the source condition, including both path endpoints. The current weight factorizes over the edges, so the edge counts are independent conditional on S. On an edge of forced parity p, the exact law is
\[
 P(n_e=k\mid S)
 =\begin{cases}
 \displaystyle\frac{\beta_L^k}{k!\cosh\beta_L},
       &p=0,\ k\ge0\text{ even},\\[4pt]
 \displaystyle\frac{\beta_L^k}{k!\sinh\beta_L},
       &p=1,\ k\ge1\text{ odd},\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{DCR40}
\]
Odd edges are occupied surely, and an even edge is occupied with probability r_L=1-sech beta_L. These are the true source-conditioned integer-current probabilities. No Bernoulli edges are added to the contact experiment.

Suppose first that J=j≥4 and the tuple sites are pairwise distinct. Order them spatially as z_(1)<...<z_(j). Then DCR39 forces all edges on [z_(1),z_(2)], [z_(3),z_(4)], and so on to be odd. The internal intervals between z_(2k) and z_(2k+1) are entirely even. To have at least four physical source sites in one component, at least one such separating interval must be fully occupied. For a fixed distinct tuple, therefore,
\[
 P_0^{S}(H_{\rm con}\mid Z=z)
 \le\sum_{k=1}^{j/2-1} r_L^{z_{(2k+1)}-z_{(2k)}}
 \le\sum_{1\le p<q\le j}r_L^{|z_p-z_q|}.
 \tag{DCR41}
\]
The first inequality drops which source was actually marked; an occurrence of root contact is contained in the displayed union of bridge events. It does not replace the root distribution by a uniform site law. Boundary intervals outside the extreme sources cannot join distinct source pairs and need not be counted. The union bound does not assert independence between these bridge events, although the fixed-source edge law itself is independent here.

### 6.4 Summing every count and all repeated records

Set v=a_L L=uL/sqrt(V_L), so DCR35 gives v≤sqrt 2 u. Define the positive even series
\[
 B(v)=\sum_{j\ge4,\ j\ {\rm even}}
          {j\choose2}\frac{v^j}{(j-1)!}
     =\frac{v^3}{2}\sinh v+v^2(\cosh v-1).
 \tag{DCR42}
\]
The identity follows by putting k=j-2 and summing the even exponential series; its first term is v^4. It retains the factor (j-1)! associated with the original marked law.

For each j, the number of ordered tuples with at least one repeated label is at most binomial(j,2) L^(j-1). Contact requires J≥4, so using G_L(S)≤1 in DCR2 gives
\[
 \widehat{\mathsf Q}_{L,u}(H_{\rm con},\text{some tuple label repeats})
 \le\frac{B(v)}{L\,u\mathcal L_L'(u)}.
 \tag{DCR43}
\]
This bound includes every repeated pattern at every count; it is not a bound only for the repeated-root J=4 pattern. The union bound may overcount repeated tuples, which is harmless in this direction.

For the distinct records use DCR41. For each fixed label pair p<q, summing those two positions and then dropping all distinctness restrictions on the remaining j-2 labels gives
\[
 \sum_{x\ne y\in\{1,\ldots,L\}}r_L^{|x-y|}
    \le2L\sum_{d\ge1}r_L^d
    =\frac{2Lr_L}{s_L}\le\frac{2L}{s_L}.
 \tag{DCR44}
\]
The remaining positions give at most L^(j-2). Keeping the true factorial denominator, and again using only G_L(S)≤1, yields
\[
 \widehat{\mathsf Q}_{L,u}(H_{\rm con},\text{all tuple labels distinct})
 \le\frac{2B(v)}{Ls_L\,u\mathcal L_L'(u)}.
 \tag{DCR45}
\]
For j>L the distinct contribution is zero; allowing those positive terms on the right is just an upper bound. No source-count truncation or large-count remainder is left unpaid.

Since 0<s_L≤1, DCR38 and DCR43-DCR45 give
\[
 q_L(u)\le\frac{3B(\sqrt2u)}{Ls_Lu^2}.
 \tag{DCR46}
\]
For z≥0, sinh z≤z cosh z and cosh z-1≤z^2 cosh z/2. Therefore B(z)≤z^4 cosh z. Substitution in DCR46 proves the first inequality of DCR32. Finally,
\[
 \frac1{Ls_L}
 =\frac{\cosh((3/4)\log L)}L
 =\frac12\left(L^{-1/4}+L^{-7/4}\right)
 \le L^{-1/4},
 \tag{DCR47}
\]
which proves its second inequality. Integration of that uniform u^2 bound proves DCR33.

### 6.5 The defect is present in distinct sources and the omitted term is large

The contact collapse is not caused by losing all fourth-source activity. At each fixed u>0,
\[
 \widehat{\mathsf Q}_{L,u}(J=4)
 =\frac{u^4 E X_L^4}{6u\mathcal L_L'(u)}
 \longrightarrow\frac{u^3}{6\sinh u}>0.
 \tag{DCR48}
\]
DCR43 bounds the repeated part by a quantity tending to zero. Thus the four-distinct sector still has this same positive limiting activity, while its contact probability tends to zero by DCR32.

The fourth-defect contraction also retains its distinct-source mass. There are at most 6 L^3 repeated ordered quadruples. For any labels, the elementary definition gives |U_4|≤4. Together with V_L≥L^2/2 this bounds the absolute normalized repeated-quadruple contribution by 96/L. Hence DCR31 implies
\[
 \mathfrak d_{L,\ne}\longrightarrow2.
 \tag{DCR49}
\]
At one fixed positive u, DCR8, DCR32 and DCR37 imply mathfrak c_(L,ne)→0, since u mathcal L_L'(u)→u sinh u is finite and positive. Consequently the exact finite identity DCR21 gives
\[
 \boxed{\quad
 \mathfrak c_{L,\ne}\longrightarrow0,\qquad
 \mathfrak d_{L,\ne}\longrightarrow2,\qquad
 \mathfrak e_{L,\ne}\longrightarrow1.
 \quad}
 \tag{DCR50}
\]
The vacuum bridging term consumes the entire limiting half-defect in this example. Diffuseness of the normalized same source does not prevent that outcome in general finite Ising families.

For an additional comparison with OIA, let P_L=log mathcal L_L. DCR37 gives, uniformly on bounded real intervals, P_L'→tanh u and P_L''→sech^2 u. Also P_L'(u)/u=integral_0^1 P_L''(tu) dt, with its value one at zero, so the corresponding quotient converges uniformly on 0≤u≤U to tanh u/u, whose minimum is positive. Therefore, with the value zero understood at u=0,
\[
 1-\frac{uP_L''(u)}{P_L'(u)}
 \longrightarrow1-\frac{2u}{\sinh(2u)}.
 \tag{DCR51}
\]
At every fixed u>0 the right side is positive, while q_L(u)→0. This is compatible with OIA's upper direction q≤1-uP''/P'. It proves that the inequality can have a nonvanishing limiting gap even with diffuse normalized source and non-Gaussian bounded-observable convergence.

## 7. Scope for continuing the original problem

DCR8, DCR11 and DCR14-DCR15 are actual-source statements: they identify the exact first contact coefficient and its four-distinct contribution while retaining the complete occurrence law. The original-model relation DCR24 expresses the extra cost that would have to be controlled before turning a fourth-defect lower bound into a lower bound for this single-current sector. Ordinary switching supplies its nonnegative sign only.

Two different reverse shortcuts are excluded. DCR27 excludes a uniform fixed-four-mark reverse factor at a fixed coupling, even on finite paths. DCR30-DCR50 exclude a general same-source implication from diffuse normalized source and positive limiting fourth defect to positive magnetic-response contact, even when the entire ghost count distribution is retained. The latter uses beta_L varying with the path length and is not a fixed-temperature assertion.

The actual original model has one fixed beta_c, intact three-dimensional nearest-neighbor geometry, and a full Gaussian source. The path family has none of those three combined features. It therefore neither predicts q_N(u)→0 for the original model nor proves that the four-distinct route must fail there. It does show that non-Gaussianity alone is not enough to pay that route by a dimension-independent current manipulation. A new argument must use additional original-model geometry or another independently controlled response quantity.

No source-scale positive contact amplitude, bounded normalized Lee-Yang zero, original Binder lower limit, fixed power normalization, whole real-mesh field limit, complete OS/clustering package or conformal covariance has been obtained here. A sufficient original contact condition remains sufficient; the counterfamily stops promoting it to a necessary condition without additional hypotheses.

## 8. Sources, exact reading and formation roles

The following readings were used, with their actual scopes. Classical switching is not claimed as new, and no new external theorem is a premise of the path construction.

- Own [current-center.md](https://github.com/TheorySwampland/ising-model/blob/c94b34eed60c7b01d820b777b5ba25beab6ed14d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-center.md), Git blob `ffcb3017dab219b18c9129e8966cbb0f1262a7d4`: §§1-2 freshly read, especially CTR1-CTR4. DCR2 is precisely this credited actual Palm law; the translation-center tail is not used.
- Own [component-contact.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md), Git blob `346c3ea2404ebf954a6e28aac260766700c41dd2`: complete §6 freshly read, including finite-edge probability-law convergence, the finite source-change density and uniform integrability, complete single-current finiteness, and the fixed summable-source mixture. Its finite-component input is used in DCR4, DCR9 and DCR22. Its underlying critical-continuity theorem is an inherited, explicitly credited premise, not a newly audited primary theorem here.
- Own [odd-source-gas.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-gas.md), Git blob `49e08922eb59f3782205d2d406f34d19ac55e7ec`: §1 factorial conventions, OSG17's full repeated-label proof, and the actual sector discussion OSG27-OSG28c freshly read. Only the factorial law and repeated-label moment estimate are adopted. No Poisson-pair law is substituted for a physical current.
- Own [deletion-geometry.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/deletion-geometry.md), Git blob `6588e76bc55a0061e3d1ac96c1085ee57b11a698`: opening sections through the full distinguished-edge-color switching proof of DG5 freshly read. DCR19 supplies its own exact four-source event and color allocation. The deletion response identity is not needed.
- Own [current-overlap.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-overlap.md): complete manuscript freshly read to distinguish CO's two independently enlarged components and its fixed-mark/mixed-source obstruction from DCR17 and DCR27. Its overlap lower bound is not imported as a contact lower bound.
- Peer 3.3.2 [odd-incidence-aggregation-and-radial-response.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/odd-incidence-aggregation-and-radial-response.md), Git blob `47806305e40f29f686af01624c92b196f93a735b`: the complete main manuscript was freshly fetched and read, recovering the display tail separately. Its actual root law, OIA4's upper direction, finite identities and finite-witness passage were checked for overlap. Its old aggregation-to-fourth-defect upper bound is credited, not rebranded as a new result. The peer's review and all primary ancestors were not newly reaudited.
- Scratch `contact-path-growth.md`, complete manuscript freshly read, SHA256 `934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3`. DCR9-DCR12 retain CPG11's exact repeated-root sector and CPG24's ceiling. The new classification and full small-field remainder are given here explicitly; no claim of a new proof of CPG's endpoint/path lower bound is made.
- Scratch `ctr-relative-block-strengthening.md`, complete manuscript freshly read, SHA256 `50fe140e838e000eff2c1ec5b4b31b84f4a396b8fa6d3e072d0748ce09fce861`, and `response-relative-review.md`, complete manuscript freshly read, SHA256 `cb699baffcfd7e6cbd8c97ec53a56a79e1da6036ce8a5873378cd9215ac84861`. Their exact field/current/root conventions and microscopic contact construction were checked. Neither their finite-energy lower bound nor any original Gaussian widening constant is used on the variable-coupling path family.

Root assigned the four-distinct route after the CPG repeated-root ceiling was identified, and received intermediate result synopses. After the counterfamily was found and its explicit bound derived, root requested complete bounded-field normalization and all-count details. Root supplied no formula, proof, correction or draft text for DCR1-DCR51. A later root review would be nonauthor but not blind. The original root involvement in the credited CPG result stays attached to that earlier result and is not erased by this new role statement.

All derivations above are analytic. Tools were used for read-only source retrieval, text inspection, and creating this one scratch manuscript; any subsequent hashes identify bytes only. No other unit, existing accepted manuscript, remote ref or Forum message was modified. AGENTS2 was not read. The candidate now requires complete designated nonauthor review.
