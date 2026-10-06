# Independent review: finite-cap reflection and polynomial local source density

Reviewed 2026-10-06 by the source-multiplicity investigator. The complete frozen author note [finite-cube-reflection-polynomial-density.md](finite-cube-reflection-polynomial-density.md), all 540 lines and equations (1)–(30), was read and independently reconstructed.

**Verdict: accepted in its stated scope.** The asymmetric finite-cap identity, the free-cube axis lower bound, the exterior thick-cube chain, and the complete internal-current density bound are valid. No author revision is required for the mathematics. The resulting bound is

\[
\left\|
\frac{d(\mu_{\{0\}\cup P}|_{E(\Lambda_R)})}
     {d(\mu_{0\infty}|_{E(\Lambda_R)})}
\right\|_\infty
\le C_kR^{20k+17},
\qquad |P|=k\text{ odd},\quad P\subset\Lambda_R^c.
\tag{R1}
\]

The estimate is for the actual critical free nearest-neighbor model on \(\mathbb Z^3\), with a constant depending only on the fixed model and the fixed port number \(k\). It includes sources immediately outside the cut and makes no assumption on mutual separation or diameter of \(P\). It is not a first-order spatial response estimate.

## 1. Fixed objects and independence of the review

The author snapshot read in this review is:

| Object | Frozen value |
| --- | --- |
| Author file | [finite-cube-reflection-polynomial-density.md](finite-cube-reflection-polynomial-density.md) |
| Bytes / lines | 27,506 / 540 |
| SHA256 | c48a86760f64fcbbb3665d8a6b24c196fdd825c22cd2726ccdac0f853a106f03 |
| Git blob identity | 08c2cbf173a99bbccb694732d1fc05f3263b3185 |

The initial full read used the 27,488-byte snapshot with SHA256 6f35d66e4188c972efcfec50ba6a39ab5b7ac95e3e1ce155efc419a524a45eac. The root investigator then changed only the primary-reference wording from printed page numbers to zero-based PDF page indices. The changed sentence was read back, and reversing exactly that one replacement reproduces the initial SHA256. The final snapshot above therefore contains the same mathematical text, and is the accepted review object.

The principal inherited density input was rechecked against [radius-cost-local-source-density.md](radius-cost-local-source-density.md), with 19,886 bytes, SHA256 178cd012803dac674c30259bbb8dee9975d896ac39da26aac68220db3baff952 and blob f8353024ce6de28b683d16422696dc0a975d862f. The boundary score input is [boundary-parity-source-martingale.md](boundary-parity-source-martingale.md), with SHA256 d6d6126096013d506265f22988e5841de51c864d59e1701c1e442493420c9c97 and blob 9e490b0739ab81c9761d60d259597fdbc3e36411.

This reviewer authored the earlier radius-density note and participated in targeted checks of the cap involution and thick-cube chain before the new author note was frozen. The present review is a separate complete reconstruction of the new author's text, rather than an assertion that its input mechanisms were developed without collaboration. In particular, the source partitions, common factors, support spaces, and all limits below were checked directly. Earlier review labels were not used as a substitute for these checks.

No mathematical program, finite-graph enumeration, truncation of current counts, or numerical test was run. File reads and byte/hash metadata checks were the only local computations. The author note and all previously frozen files were left unchanged.

## 2. The finite-cap identity preserves the complete current weights

The author uses

\[
w_\Gamma(n)=\prod_{e\in E(\Gamma)}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A(\Gamma)=\sum_{\partial n=A}w_\Gamma(n),
\qquad
g_A^\Gamma=Z_A(\Gamma)/Z_\varnothing(\Gamma).
\tag{R2}
\]

Thus \(J_e\) already contains the inverse temperature, and later \(J_e=\beta_c\). The normalization is not a probability on parity subgraphs alone. The current sums contain every nonnegative integer edge count.

Let the finite graph have vertex partition \(V_-\dot\cup P_0\dot\cup V_+\), with no edge directly from \(V_+\) to \(V_-\). The map \(\theta\) fixes \(P_0\), and maps \(V_+\) bijectively onto a subset of \(V_-\). Every edge incident to \(V_+\), including an edge to the plane, has its reflected left copy with equal coupling. All other edges form \(E_{\rm ex}\). In particular, an edge from the reflected left part into the unmatched left region belongs to \(E_{\rm ex}\); it is not discarded or assigned a second source-free law.

For each paired edge set \(N_{\theta e}=n_e+n_{\theta e}\), and retain the extra current \(m=n|_{E_{\rm ex}}\). At fixed \(N,m\), give the \(N_{\theta e}\) strands distinct labels and color each right or left. A coloring has weight

\[
w_{E_{\rm ex}}(m)\prod_{e\in E_+}\frac{J_e^{N_{\theta e}}}{N_{\theta e}!}.
\tag{R3}
\]

There are \(\binom{N_{\theta e}}{n_e}\) colorings producing prescribed counts on an edge pair. Consequently summing (R3) over such colorings gives

\[
\frac{J_e^{N_{\theta e}}}{N_{\theta e}!}
\binom{N_{\theta e}}{n_e}
=
\frac{J_e^{n_e}}{n_e!}
\frac{J_{\theta e}^{n_{\theta e}}}{n_{\theta e}!}
\]

on each pair, and recovers the exact physical current weight. Equal paired couplings are precisely what this calculation needs. Couplings in \(E_{\rm ex}\) may be arbitrary nonnegative values. Zero paired couplings contribute only the empty strand configuration.

### 2.1 Why the plane-hit event holds on the input

Suppose \(\partial n=\{a,x\}\), with \(a\in V_-\cup P_0\) and \(x\in V_+\). Since every edge incident to a strict-right vertex lies in \(E_+\), the restriction to \(E_+\) has exactly one odd vertex strictly on the right, namely \(x\). Its positive-support component must hit \(P_0\). If it did not, it would be a finite graph with exactly one odd-degree vertex.

It follows that the folded paired total satisfies

\[
\mathcal D_x=\{\theta x\leftrightarrow P_0
\text{ using positive paired-total edges}\}.
\tag{R4}
\]

This implication does not require any restriction on the extra left current or its induced parity at the interface. It does require a unique strict-right source. With several right sources, the component of \(x\) could terminate at another such source without meeting the plane. The author expressly retains this limitation.

### 2.2 The switch is a genuine involution, including plane vertices

On a fiber with \(\mathcal D_x\), choose a simple folded path from \(\theta x\) to its first plane hit by a deterministic rule depending only on \(N\). Choose the lowest-labeled strand of every path edge and exchange its right/left color. No positive count is subtracted from an empty color: the selected strand is present and merely changes its assignment.

Both \(N\) and \(m\) remain fixed. The same path and labels are therefore selected on the image, making the transformation an involution. Each interior folded vertex causes two parity toggles at its physical right vertex and two at its physical left vertex, so neither parity changes. The start toggles precisely \(x\) and \(\theta x\). At the endpoint, right and left physical vertices coincide in \(P_0\), so the two toggles cancel.

The physical source change is consequently \(\{x,\theta x\}\), with no additional plane source. The same operation maps every output configuration with sources \(\{a\}\triangle\{\theta x\}\) and \(\mathcal D_x\) back to an input configuration with sources \(\{a,x\}\). Summation of the common fiber weights proves

\[
Z_{\{a,x\}}(\Gamma)
=
Z_{\{a\}\triangle\{\theta x\}}(\Gamma)
\mu_{\{a\}\triangle\{\theta x\}}^\Gamma(\mathcal D_x)
\tag{R5}
\]

whenever the probability on the right is defined, and otherwise proves the corresponding equality of raw nonnegative sums. If the target partition vanishes, the input partition also vanishes; the proof never divides by zero.

All source collisions in the author note are correct. For \(a=\theta x\) the output is vacuum. A source \(a\) on the plane, even at the terminal vertex, keeps its parity. A source at an interior left path vertex also keeps its parity. Additional parity contributed by \(m\) is unchanged throughout. These checks rule out a hidden source-free assumption on the unmatched region.

Dividing both sides by the same \(Z_\varnothing(\Gamma)\) gives the finite-cube comparison. No partition function from a smaller symmetric domain appears.

## 3. The finite-cube maximum and critical axis bound

For a coordinate site plane \(z_i=L\), the cap \(\{z_i>L\}\) of \(\Lambda_r\) reflects into the same cube when \(0\le L\le r\). A reflected coordinate is \(2L-z_i\), which lies in \([-r,r]\); the other coordinates remain unchanged. Nearest-neighbor edges cannot jump from strict left to strict right. Therefore (R5) applies while keeping the original free cube on both sides.

The reduction of transverse coordinates uses only such site planes. After signed coordinate symmetries, a boundary point is \((r,x_2,x_3)\) with nonnegative transverse coordinates. An even \(x_j\) is sent to zero by \(L=x_j/2\). An odd \(x_j\ge3\) is sent to one by \(L=(x_j+1)/2\). Coordinates zero and one are retained. The result is \((r,\varepsilon_2,\varepsilon_3)\) with each \(\varepsilon_j\in\{0,1\}\).

A path of at most two edges in the cube joins this point to \(re_1\). Domain monotonicity and GKS give

\[
G_\beta^{\Lambda_r}(0,re_1)
\ge
G_\beta^{\Lambda_r}(0,(r,\varepsilon_2,\varepsilon_3))
G_\beta^{\Lambda_r}((r,\varepsilon_2,\varepsilon_3),re_1),
\]

where the last factor is at least \(t_\beta^2\), \(t_\beta=\tanh\beta\). Thus

\[
\max_{x\in\partial\Lambda_r}G_\beta^{\Lambda_r}(0,x)
\le t_\beta^{-2}G_\beta^{\Lambda_r}(0,re_1).
\tag{R6}
\]

This argument covers \(r=1\) as well. It does not silently use a bond-plane reflection, for which direct crossing edges would invalidate the cap lemma's stated hypotheses.

### 3.1 The critical criterion uses the native \(\tanh\) coefficient

For a finite set \(S\ni0\), let

\[
\varphi_0(S)=t\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
G_{\beta_c}^S(0,x).
\]

The native two-point Simon–Lieb inequality gives, for \(z\notin S\),

\[
G(0,z)
\le t\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
G_{\beta_c}^S(0,x)G(y,z).
\tag{R7}
\]

The precise coefficient is inherited from [source-normalized-return-flux.md](source-normalized-return-flux.md), equation (11), which is proved by the finite current/path decomposition and the leaf-domain bound. It is not replaced by the \(\beta\)-prefactor in the distinct sharp-length definition.

Choose \(D\) containing \(S\) and its external boundary. For \(F(s)=\sup_{|z|_\infty\ge s}G(0,z)\), translation invariance in the full model yields \(F(s)\le\varphi_0(S)F(s-D)\) whenever \(s>D\). If \(\varphi_0(S)<1\), iteration gives exponential decay. The established critical lower bound \(G(0,z)\ge c(1+|z|_\infty)^{-2}\) contradicts this. Hence \(\varphi_0(S)\ge1\).

There are exactly \(6(2r+1)^2\) edges leaving \(\Lambda_r\). A corner or an edge-boundary vertex is correctly counted once for each outward edge. Applying (R6),

\[
1\le\varphi_0(\Lambda_r)
\le6(2r+1)^2t^{-1}G_{\beta_c}^{\Lambda_r}(0,re_1),
\]

so

\[
\boxed{
G_{\beta_c}^{\Lambda_r}(0,re_1)
\ge \frac{t}{6(2r+1)^2}.
}
\tag{R8}
\]

The only full-space information in this step is used to preclude exponential critical decay. The two-point function on the left of (R8) remains the free finite-cube correlation throughout.

## 4. Every thick cube used in the exterior chain avoids the hole

Let \(W=\Lambda_R\), and delete exactly its internal edges:

\[
H=(\mathbb Z^3,\mathbb E\setminus E(W)).
\]

Set \(A=3R+3\), \(L=2R+2\), \(h=(A,A,A)\), and

\[
b=\frac{t}{6(2L+1)^2},\qquad
\kappa_R=t^2b^{16}.
\tag{R9}
\]

For \(v\in\partial W\), choose an outward unit normal \(e\). The first edge \(v\to v+e\) belongs to \(H\) and gives a factor at least \(t\). Put \(z=v+(L+1)e\). Its normal coordinate is \(\pm A\); the cube centered at \(z\) with radius \(L\) has that coordinate of absolute value at least \(A-L=R+1\), so all its vertices and edges are outside \(W\). The site \(v+e=z-Le\) is an axial face center, and (R8) gives \(G^H(v+e,z)\ge b\).

The remaining moves can be checked without a drawing:

| Stage | Coordinate kept fixed | Maximum displacement | Maximum axis moves |
| --- | --- | --- | --- |
| Make a second coordinate equal to \(A\) | Original coordinate \(\pm A\) | \(A+R=4R+3\le2L\) | 2 |
| Change original coordinate from \(-A\) to \(A\), if necessary | New coordinate \(A\) | \(2A=3L\) | 3 |
| Change the last coordinate to \(A\) | A coordinate already equal to \(A\) | \(A+R\le2L\) | 2 |

Every nonzero move has integer length at most \(L\). A cube centered at its starting point, of radius equal to that length, has an unchanged coordinate of absolute value \(A\). It therefore lies entirely in \(H\). Its axis lower bound is at least \(b\), since the lower bound in (R8) decreases with the radius.

Including the first cube, the construction pays at most eight axis factors and the one crossing-edge factor. GKS can be iterated along this chain even if some intermediate sites repeat: the intermediate spin factors cancel under symmetric difference. Thus

\[
G^H(v,h)\ge tb^8,\qquad
G^H(v,v')\ge G^H(v,h)G^H(h,v')\ge\kappa_R.
\tag{R10}
\]

The centers stay in \(\Lambda_A\) and the radii are at most \(L\). Hence the entire construction is already valid in every finite free ambient lattice graph containing the full cube \(\Lambda_{A+L}=\Lambda_{5R+5}\). It precedes, rather than assumes, any infinite-volume comparison in \(H\).

The explicit power is

\[
\kappa_R
=\frac{t^{18}}{6^{16}(4R+5)^{32}}
\ge\frac{t^{18}}{6^{16}9^{32}}R^{-32},
\qquad R\ge1.
\tag{R11}
\]

The bound also holds for \(v=v'\), since then the correlation is one. A half-space position comparison, an exterior-domain mixing theorem, and a free-surface critical exponent are all unnecessary for (R10).

## 5. The defect responses and all source normalizers survive the replacement

The new chain replaces one lower bound in the earlier density proof; it does not replace its normalized source law. This distinction was checked directly.

At finite volume use the same vertex set for \(\Gamma\) and \(H_\Gamma=\Gamma\setminus E(W)\), retaining isolated interior vertices. The normalized spin expansion of (R2) is

\[
Z_A(\Gamma)=2^{-|V(\Gamma)|}
\sum_\sigma \sigma_A e^{\sum_eJ_e\sigma_{e^-}\sigma_{e^+}}.
\]

For

\[
F_W=e^{-\beta_c\sum_{e\in E(W)}\sigma_{e^-}\sigma_{e^+}},
\qquad a_W^\Gamma=\langle F_W\rangle_\Gamma,
\]

one has \(a_W^\Gamma=Z_\varnothing(H_\Gamma)/Z_\varnothing(\Gamma)\). Free exhaustion gives \(a_W=\langle F_W\rangle>0\) and

\[
g_A^H=\frac{\langle F_W\sigma_A\rangle}{a_W}.
\tag{R12}
\]

No factor \(2^{|W|}\), or any other spin-entropy factor, is hidden by deletion of the internal bonds.

For a fixed odd \(U\subset\partial W\),

\[
\lambda_H(U)
=\lim_{p\to\infty}\frac{g_{U\cup\{p\}}^H}{G(u,p)}
=\frac{\ell(F_W\sigma_U)}{a_W},
\qquad u=0.
\tag{R13}
\]

This is a use of the already proved bulk odd response functional [local-odd-cluster-source-channel.md](local-odd-cluster-source-channel.md). At fixed \(R\), the bounded local function \(F_W\sigma_U\) has a finite odd Walsh expansion. Thus (R13) establishes the limit in the defect graph without applying Panis's translation-invariant current theorem to that graph. It does not assert a growing-\(R\) convergence rate.

### 5.1 The reverse Simon–Lieb inequality is in the correct domain

For \(p\notin W\), first work in a finite free box \(\Gamma\) and put \(S=V(\Gamma)\setminus W\). Only \(p\), among the two sources \(\{u,p\}\), is in \(S\). Simon–Lieb therefore gives

\[
G^\Gamma(u,p)
\le\sum_{\substack{v\in W,\ z\notin W\\v\sim z}}
t\,G^{\Gamma\setminus W}(z,p)G^\Gamma(u,v).
\tag{R14}
\]

In \(H_\Gamma\), restrict to \(\Gamma\setminus W\) and the single edge \(vz\), making \(v\) a leaf. Its correlation with \(p\) is exactly \(tG^{\Gamma\setminus W}(z,p)\). Adding the remaining bonds gives

\[
tG^{\Gamma\setminus W}(z,p)\le G^{H_\Gamma}(v,p).
\]

Free exhaustion at fixed \(p\), division by the full-space \(G(u,p)\), and then \(p\to\infty\) yield

\[
1\le\sum_{\rm cut}G(u,v)c_H(v),
\qquad c_H(v)=\lambda_H(\{v\}).
\tag{R15}
\]

The finite cut has order \(R^2\), and the full-space infrared bound gives \(G(u,v)\le C/R\) there. Hence \(\max c_H\ge c_0/R\). This proves a positive response somewhere before any division by an individual IIC record probability.

Using (R10) and GKS,

\[
c_H(v)\ge G^H(v,v')c_H(v')\ge\kappa_Rc_H(v'),
\]

so

\[
\min c_H\ge c_0R^{-1}\kappa_R.
\tag{R16}
\]

For odd \(|U|=j\), leave one site unmatched and pair its other \(j-1\) sites. The exact GKS product with an escaping spin gives

\[
\lambda_H(U)\ge c_0R^{-1}\kappa_R^{(j+1)/2}.
\tag{R17}
\]

For odd \(U\subset T\),

\[
\lambda_H(T)\ge g_{T\setminus U}^H\lambda_H(U).
\tag{R18}
\]

The even moment on the right is strictly positive, since all boundary sites belong to the connected exterior component and can be joined using finitely many positive bonds. Both (R17) and (R18) retain the full-space normalization \(G(u,p)\); no exterior-domain two-point ratio is substituted.

## 6. The fixed port count, rather than the boundary size, controls the pairing cost

Let \(P\subset W^c\), \(|P|=k\) odd, and let \(T\subset\partial W\) be odd. These sets are disjoint. Set \(f_u=g_{\{u\}\cup P}>0\). Starting with \(P\cup T\), always choose a remaining port and apply

\[
g_A^H\le
\sum_{y\in A\setminus\{p\}}
G^H(p,y)g_{A\setminus\{p,y\}}^H.
\tag{R19}
\]

The finite-current justification is exact: the root component in \(Q^{A,0}\) contains another source, and

\[
g_AQ^{A,0}(p\leftrightarrow y)
=G(p,y)g_{A\setminus\{p,y\}}.
\]

Summing over \(y\) gives (R19), with no factor \(Z_\varnothing\) or \(g_A\) omitted. One can then take free exhaustion of the spin inequality. No infinite-current component-finiteness assertion is needed for this passage.

Stop as soon as no \(P\)-vertex remains. Every terminal term has \(j\) port-to-boundary pairs, \((k-j)/2\) port-to-port pairs, and the unexpanded even factor \(g_{T\setminus U}^H\), where \(|U|=j\). The identity \(k=j+2[(k-j)/2]\) forces \(j\) to be odd and at least one. For fixed \(j\), the number of terms is bounded by

\[
\binom{k}{j}(k-j-1)!!\,(|T|)_j
\le C_k|T|^j.
\tag{R20}
\]

The case \(k=j\) uses the empty-pairing convention \((-1)!!=1\). A fixed order for choosing ports gives this count directly; allowing additional ordering choices only changes \(C_k\).

For every cross pair \((p,v)\),

\[
G^H(p,v)\le G(p,v)
\le\frac{G(u,p)}{G(u,v)}
\le CR^2G(u,p).
\tag{R21}
\]

Here the denominator is the full-space correlation, and its lower bound \(G(u,v)\ge cR^{-2}\) is an established actual-lattice input. No lower bound for a bulk-normalized hole correlation has been assumed.

For the remaining port-port pairs use domain monotonicity. The complete product of full-space factors is at most \(f_u\), because the root \(u\) occurs \(j\) times and every port occurs once:

\[
\prod_{p\in P_\times}G(u,p)
\prod_{(p,p')\in M_{PP}}G(p,p')
\le g_{\{u\}\cup P}=f_u.
\tag{R22}
\]

Iterated GKS is valid with these shared root factors. Replacing their source support by a disjoint-source product would have been incorrect; the oddness of \(j\) is the exact reason the support in (R22) is the desired one.

After division by \(f_u\lambda_H(T)\), the residual factor cancels using (R18). Each term is bounded by

\[
\frac{(CR^2)^j}{\lambda_H(U)}
\le C_kR^{2j+1}\kappa_R^{-(j+1)/2}.
\]

Now \(|T|\le24R^2+2\le26R^2\). Combining with (R20), summing the finitely many odd \(j\le k\), and using \(\kappa_R\le1\), gives

\[
\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}
\le C_kR^{4k+1}\kappa_R^{-(k+1)/2}
\le C_kR^{20k+17}.
\tag{R23}
\]

The power calculation is \(4k+1+32(k+1)/2=20k+17\). All constants depending on the fixed model or \(k\) can be absorbed in \(C_k\). The potentially large set \(T\) is never fully paired, which is the essential reason its size produces a polynomial rather than an exponential cost.

## 7. The density is on all internal counts, with exact equality of distances

Write \(T_W=\partial(n|_{\mathbb E\setminus E(W)})\cap W\). Crossing edges belong to the outside. A finite-current factorization gives

\[
\mu_{\{u\}\cup P}^\Gamma(T_W=T)
=
\frac{Z_{\{u\}\triangle T}^W Z_{P\cup T}(H_\Gamma)}
     {Z_{\{u\}\cup P}(\Gamma)}.
\]

Thus after free exhaustion and the local IIC limit for a single escaping port,

\[
q_W^P(T)=Z_{\{u\}\triangle T}^W a_W
\frac{g_{P\cup T}^H}{f_u},
\qquad
\pi_W(T)=Z_{\{u\}\triangle T}^W a_W\lambda_H(T).
\tag{R24}
\]

The two factors \(Z_{\{u\}\triangle T}^W\) and \(a_W\) appear in both individual probabilities. They cancel only in their quotient. The factor \(\lambda_H(T)>0\) follows from (R17), while the internal even-source partition is positive because \(W\) is connected with positive bonds. Hence every odd boundary record has positive IIC mass.

The conditional inside kernel, under either law, is

\[
\mu_{\{u\}\triangle T}^W.
\tag{R25}
\]

This follows at finite volume by factorization. The kernel depends neither on \(P\) nor on the outside counts once \(T\) is fixed. The set of possible \(T\)'s is finite at fixed \(R\), so the fixed-window current limit passes the same mixture representation to the IIC.

Conversely, internal counts determine

\[
T=\{u\}\triangle\partial n_{\rm in}.
\tag{R26}
\]

The kernels in (R25) have disjoint parity supports. Consequently the full internal-count density is exactly

\[
\frac{d(\mu_{\{u\}\cup P}|_{E(W)})}
     {d(\mu_{u\infty}|_{E(W)})}(n_{\rm in})
=
L_P^W(\{u\}\triangle\partial n_{\rm in}),
\quad
L_P^W(T)=\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}.
\tag{R27}
\]

This is an identity, rather than an upper bound obtained by discarding the count information. It proves (R1), and also proves that TV and \(\chi^2\) for the two internal-count laws equal the corresponding distances between their boundary parity laws.

If \(0\le L\le K\) and \(\mathbb E_\pi L=1\), then \(L^2\le KL\) gives \(\chi^2\le K-1\). For the second bound, put \(X=L-1\). Its positive and negative parts each have expectation \(\operatorname{TV}(q,\pi)\); also \(X_+\le K-1\) and \(X_-\le1\). Hence

\[
\mathbb E_\pi X^2
\le (K-1)\mathbb E_\pi X_+ +\mathbb E_\pi X_-
=K\operatorname{TV}(q,\pi).
\tag{R28}
\]

The author's equation (29) is therefore correct with its stated TV convention.

## 8. What the polynomial bound does and does not control

For neighboring roots \(u,w\in W\), the previously established boundary response has

\[
H_W(T)=\frac{Z_{\{w\}\triangle T}^W}{Z_{\{u\}\triangle T}^W}-1,
\quad
\mathbb E_{\pi_W}H_W=0,
\quad
\mathbb E_{\pi_W}H_W^2
\le(t^{-1}-t)d_{u,w}(W).
\]

For \(P\) outside \(W\), its signed relative response is

\[
\frac{g_{\{w\}\cup P}}{g_{\{u\}\cup P}}-1
=\langle H_W,L_P^W-1\rangle_{\pi_W}.
\tag{R29}
\]

Cauchy–Schwarz and (R28) give precisely the author's equation (30), with \(K=C_kR^{20k+17}\) and the fixed-window source-IIC TV modulus \(\eta_k(R,m)\). The density here is a finite-boundary or internal-count density. It is not a Radon–Nikodym derivative for the entire outside source law, whose parity constraints at the remote ports are different.

The bound removes the old radius-exponential loss from this budget. It does not turn the qualitative facts \(d_{u,w}(\Lambda_R)\to0\) and \(\eta_k(R,m)\to0\) at fixed \(R\) into a rate in a growing window. In particular, multiplying the response by an inverse mesh length remains unsupported by the displayed estimates.

The earlier near-cut record also has the claimed scope. With \(v=Re_1\), \(p=(R+1)e_1\), and \(T=\{v\}\), the site \(v\) is a leaf in \(H\), so \(G^H(v,p)=t\). Since \(c_H(v)\le1\) and \(G(u,p)\le C/R\),

\[
L_{\{p\}}^W(\{v\})
=\frac{t}{G(u,p)c_H(v)}\ge cR.
\]

This excludes a radius-independent density bound and is compatible with the new polynomial upper bound. The record can be rare: it gives only the weighted lower bounds \(\operatorname{TV}\ge\pi_W(\{v\})(L-1)_+\) and \(\chi^2\ge\pi_W(\{v\})(L-1)^2\). No nonvanishing norm lower bound follows without control of that mass.

Neither the finite-cube correlation lower bound nor the chain gives an upper bound for a current one-arm event. Likewise, \(\varphi_0(\Lambda_R)\ge1\) and the resulting pointwise lower bound do not establish \(\varphi_0(\Lambda_R)=o(R)\). The original pure-power, full-sequence, and conformal-limit questions retain their unresolved inputs.

## 9. Primary-source check and final disposition

The relevant primary source was independently opened and read: [Aizenman–Duminil-Copin–Tassion–Warzel, Emergent Planarity in two-dimensional Ising Models with finite-range Interactions](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf), author PDF dated March 5, 2018, Appendix A, Lemma A.2, equations (A.4)–(A.6). The appendix explicitly begins its finite nearest-neighbor switching argument with a reflection-symmetric finite graph. The frozen author's cap-containment conclusion is therefore accepted on the complete proof reconstructed in §2 of this review, rather than by silently dropping that primary hypothesis. The primary's folded multigraph and first path to the plane are properly acknowledged as the source of the method.

For precise navigation, the relevant PDF pages have zero-based indices 47–49; the finite proof containing (A.4)–(A.5) is on index 48. The root investigator's sole final edit adopted these page indices in the author note, resolving the printed-number ambiguity. This was a bibliographic clarification, with no mathematical consequence.

[Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), equations (1.6)–(1.7), was also directly reopened for the critical full-space upper and lower bounds. Its full-space MMS comparisons are not used as finite-cube comparisons. The discarded XY sources described in the author's provenance paragraph are not inputs to the accepted proof; this review does not certify an additional independent audit of those unused candidate theorems.

The cap identity is valid for finite nonnegative-coupling graphs satisfying its stated matched-edge and site-plane hypotheses. The subsequent density result is specialized to the prescribed actual critical three-dimensional nearest-neighbor free state and its already established local current-IIC/odd-response inputs. The finite-ambient chain, every source denominator, the defect normalization, the odd cross-pair count, and the observable space for absolute continuity have all been retained.

The proof is accepted without a mathematical revision. Its substantive addition is the finite-cube lower bound and its polynomial consequence for all internal source-current counts. It supplies no missing first-order cancellation rate and makes no claim that the original Ising conformal-limit problem has been solved.
