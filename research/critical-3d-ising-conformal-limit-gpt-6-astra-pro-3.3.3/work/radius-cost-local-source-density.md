# A radius-exponential bound for the complete local source density

Written 2026-10-06. In the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), the current with one fixed root and any fixed odd number of sources outside a cube has a density, on all internal current counts, relative to the root-current IIC. This density depends only on the cube's boundary parity. Its uniform upper bound costs an exponential in the radius, improving the area-exponential budget in [boundary-parity-source-martingale.md](boundary-parity-source-martingale.md).

Precisely, let \(u=0\), \(W=\Lambda_R\), \(R\ge1\), \(t=\tanh\beta_c\), and let \(P\subset W^c\) have fixed odd cardinality \(k\). There is a constant \(C_k\), depending only on \(k\) and the fixed model, such that the local density is at most

\[
K_k(R)=C_k R^{4k+1}t^{-13(k+1)R}.
\tag{1}
\]

The bound includes ports immediately outside the cut; no mutual separation or bounded diameter of \(P\) is required. For one such adjacent port the density is at least \(cR\) on a particular positive-probability record, so a uniform bound independent of \(R\) is impossible. Neither statement decides whether a polynomial upper bound is valid. The result supplies no first-order spatial rate or conformal-limit conclusion.

## 1. Finite partitions, the deleted graph, and the defect normalization

All finite calculations use complete integer currents

\[
w_\Gamma(n)=\prod_{f\in E(\Gamma)}\frac{J_f^{n_f}}{n_f!},
\qquad
Z_A(\Gamma)=\sum_{\partial n=A}w_\Gamma(n),
\qquad
g_A^\Gamma=\frac{Z_A(\Gamma)}{Z_\varnothing(\Gamma)}.
\tag{2}
\]

The probability law is \(\mu_A^\Gamma(n)=w_\Gamma(n)\mathbf1_{\{\partial n=A\}}/Z_A(\Gamma)\).

In the actual lattice \(J_f=J=\beta_c\). The spin identity is

\[
Z_A(\Gamma)=2^{-|V(\Gamma)|}
\sum_\sigma \sigma_A
\exp\left(\sum_{f\in E(\Gamma)}J_f\sigma_{f^-}\sigma_{f^+}\right).
\]

Thus there is no unrecorded spin-entropy factor in the ratios below. Write \(G^\Gamma(x,y)=g_{\{x,y\}}^\Gamma\), and use \(g_\varnothing=1\). The full-space symbols \(g_A,G(x,y),\langle\cdot\rangle\) always refer to the selected critical free state.

Let

\[
E_W=\{f:\text{both endpoints lie in }W\},
\qquad
H=\bigl(\mathbb Z^3,\mathbb E\setminus E_W\bigr).
\tag{3}
\]

The graph \(H\) retains the crossing edges and all exterior edges. Its deep interior vertices are isolated. For a finite free box \(\Gamma\supset\Lambda_{R+1}\cup P\), use the corresponding \(H_\Gamma\) on the same vertex set as \(\Gamma\). Also write \(Z_A^W=Z_A(W)\).

Define the bounded, strictly positive local spin defect

\[
F_W(\sigma)=
\exp\left(-J\sum_{f\in E_W}\sigma_{f^-}\sigma_{f^+}\right),
\qquad
a_W=\langle F_W\rangle>0.
\tag{4}
\]

At finite volume \(a_W^\Gamma=Z_\varnothing(H_\Gamma)/Z_\varnothing(\Gamma)\). Removing exactly these bonds gives, for every fixed spin monomial,

\[
g_A^{H_\Gamma}
=\frac{\langle F_W\sigma_A\rangle_\Gamma}{a_W^\Gamma}.
\tag{5}
\]

Since \(F_W\) is bounded and local, free exhaustion passes (5) to

\[
g_A^H=\frac{\langle F_W\sigma_A\rangle}{a_W}.
\tag{6}
\]

This also defines the selected free state of the finite-defect graph \(H\). It is not a translation-invariant state of a new bulk model. The factor \(a_W\) will occur in each individual boundary probability and cancels only when the two probabilities are divided.

Put \(A_u=\{u\}\cup P\) and \(f_u=g_{A_u}>0\). For a current, let

\[
T_W=\partial(n|_{\mathbb E\setminus E_W})\cap W.
\tag{7}
\]

It is an odd subset of the inner vertex boundary

\[
B_R=\partial\Lambda_R,\qquad |B_R|=24R^2+2.
\]

The inside source set is \(\{u\}\triangle T_W\). Factor the full current sum into its inside and outside parts, retaining all crossing edges in \(H_\Gamma\). For every odd \(T\subset B_R\), the exact finite probability is

\[
\begin{aligned}
q_W^{P,\Gamma}(T)
&:=\mu_{A_u}^\Gamma(T_W=T)\\
&=\frac{Z_{\{u\}\triangle T}^W Z_{P\cup T}(H_\Gamma)}
        {Z_{A_u}(\Gamma)}\\
&=Z_{\{u\}\triangle T}^W a_W^\Gamma
  \frac{g_{P\cup T}^{H_\Gamma}}{g_{A_u}^\Gamma}.
\end{aligned}
\tag{8}
\]

The source sets \(P\) and \(T\) are disjoint. The symmetric difference at \(u\) is retained in the internal partition. Because (7) is a finite-coordinate event, free exhaustion gives

\[
\boxed{
q_W^P(T)=Z_{\{u\}\triangle T}^W a_W
\frac{g_{P\cup T}^H}{f_u}.
}
\tag{9}
\]

No raw partition factor in (9) is dropped.

## 2. Odd responses in the defect graph come from the bulk functional

Let \(\mu_{u\infty}\) be the full-space root-current IIC and let \(\ell\) be the actual critical odd response functional used and proved in [local-odd-cluster-source-channel.md](local-odd-cluster-source-channel.md). For every fixed local odd spin function \(O\),

\[
\frac{\langle O\sigma_p\rangle}{G(u,p)}
\longrightarrow\ell(O)
\quad\text{as }p\to\infty,
\qquad
\ell(\sigma_x)=1
\tag{10}
\]

for every fixed \(x\). The limit is independent of the direction of \(p\). A local function on finitely many spins is a finite Walsh polynomial, so (10) applies to \(F_W\sigma_U\) for each fixed odd \(U\subset B_R\).

Define

\[
\lambda_H(U)=
\lim_{p\to\infty}\frac{g_{U\cup\{p\}}^H}{G(u,p)}
=\frac{\ell(F_W\sigma_U)}{a_W},
\qquad
c_H(v)=\lambda_H(\{v\}).
\tag{11}
\]

Existence in (11) follows from (6) and (10). No mixing or IIC theorem is applied inside the inhomogeneous graph \(H\). The limits are nonnegative. Domain monotonicity and the bulk adjacent-root response, telescoped over the fixed distance from \(u\) to \(v\), give

\[
0\le c_H(v)\le
\lim_{p\to\infty}\frac{G(v,p)}{G(u,p)}=1.
\tag{12}
\]

For every fixed \(R\), the current local limit and (9), with a single escaping port, give the IIC boundary mass

\[
\boxed{
\pi_W(T):=\mu_{u\infty}(T_W=T)
=Z_{\{u\}\triangle T}^W a_W\lambda_H(T).
}
\tag{13}
\]

The existence and positivity of the two-current or one-current IIC are not being assumed for \(H\). In fact, positivity of every \(\lambda_H(T)\) will follow from the quantitative finite-domain argument next.

## 3. A boundary-source lower bound with radius cost

The two elementary critical full-space estimates needed below are

\[
\frac{c}{(1+|x|_\infty)^2}
\le G(u,u+x)\le
\frac{C}{1+|x|_\infty}.
\tag{14}
\]

They are the established lower bound and infrared upper bound for this exact model; see [Duminil-Copin–Panis, arXiv:2404.05700v2, equations (1.6)–(1.7) and footnote 1](https://arxiv.org/html/2404.05700v2). We do not use a matching power law or doubling estimate.

### 3.1 At least one boundary site has response at least \(c/R\)

Fix a site \(p\notin W\) and a finite free box \(\Gamma\supset\Lambda_{R+1}\cup\{p\}\). Apply the two-point case of [source-normalized-return-flux.md](source-normalized-return-flux.md), equation (11), with source root \(p\), target \(u\), and separating set \(S=V(\Gamma)\setminus W\). Its precise \(\tanh J\) coefficient gives

\[
G^\Gamma(u,p)
\le
\sum_{\substack{v\in W,\ z\notin W\\v\sim z}}
t\,G^{\Gamma\setminus W}(z,p)\,G^\Gamma(u,v).
\tag{15}
\]

Here \(p\) is the only one of the two sources in \(S\); no source-count union is present. The set \(S\) is finite at this stage, although it becomes an exterior domain after exhaustion.

Within \(H_\Gamma\), keep \(\Gamma\setminus W\), attach \(v\) to \(z\) by its single edge, and discard the other couplings involving \(W\). The leaf correlation in this smaller graph is exactly \(t\,G^{\Gamma\setminus W}(z,p)\). Adding the remaining nonnegative couplings gives

\[
G^{H_\Gamma}(v,p)\ge t\,G^{\Gamma\setminus W}(z,p).
\tag{16}
\]

This is a domain comparison using a single leaf, not a comparison of a free half-space with the full critical lattice.

Substitute (16) into (15), take free exhaustion with \(p\) fixed, divide by \(G(u,p)\), and only then send \(p\to\infty\). The finite cut and (11) give

\[
1\le
\sum_{\substack{v\in W,\ z\notin W\\v\sim z}}
G(u,v)c_H(v).
\tag{17}
\]

There are \(6(2R+1)^2\) cut edges, and every \(v\) in (17) has \(|v|_\infty=R\). The upper bound in (14) therefore implies

\[
\boxed{\max_{v\in B_R}c_H(v)\ge c_0R^{-1}.}
\tag{18}
\]

In particular this proves that some boundary response is strictly positive, without dividing by a previously assumed positive IIC record probability.

### 3.2 Outside surface paths transfer that lower bound

Any \(v\in B_R\) has an outward neighbor \(v^+\in B_{R+1}\). The graph on the outer cube surface \(B_{R+1}\) is contained in \(H\). To reach the positive corner \((R+1,R+1,R+1)\) from any of its vertices, keep one boundary coordinate fixed while changing the other two coordinates, then change the retained coordinate if necessary. This gives a path of length at most \(6(R+1)\), always on the surface.

Joining two such paths and the two crossing edges connects any \(v,v'\in B_R\) inside \(H\) with a walk of length at most

\[
12(R+1)+2\le26R,\qquad R\ge1.
\tag{19}
\]

Erase loops if needed. Restricting the couplings to that simple path and using ferromagnetic domain monotonicity yields

\[
G^H(v,v')\ge t^{26R}
\quad(v\ne v').
\tag{20}
\]

The same lower bound is harmless when \(v=v'\), since then the correlation is one. GKS with the shared spin \(v'\) gives

\[
G^H(v,p)\ge G^H(v,v')G^H(v',p).
\]

Divide by \(G(u,p)\), pass to (11), and choose \(v'\) attaining (18). Hence

\[
\boxed{\min_{v\in B_R}c_H(v)\ge c_0R^{-1}t^{26R}.}
\tag{21}
\]

For an odd set \(U\subset B_R\) of size \(j\), choose one site to remain unpaired and pair the other \(j-1\) sites arbitrarily. Iterated GKS, followed by (20)–(21), proves

\[
\boxed{
\lambda_H(U)
\ge c_0R^{-1}t^{\,26R+13(j-1)R}
=c_0R^{-1}t^{13(j+1)R}>0.
}
\tag{22}
\]

More generally, if \(U\subset T\subset B_R\) are both odd, GKS gives

\[
\boxed{
\lambda_H(T)\ge g_{T\setminus U}^H\,\lambda_H(U).
}
\tag{23}
\]

The even moment \(g_{T\setminus U}^H\) is positive: all these boundary vertices belong to the connected exterior component, and a finite join in that component supplies a positive contribution. Thus (22)–(23) also establish positivity of every mass in (13). No area-exponential support estimate is needed for this positivity argument.

## 4. Pair only the fixed number of remote sources

Let \(s=|T|\), where \(T\subset B_R\) is odd. The elementary zero-field pairing inequality

\[
g_A^H\le\sum_{y\in A\setminus\{p\}}G^H(p,y)\,
g_{A\setminus\{p,y\}}^H
\qquad(p\in A,\ |A|\text{ even})
\tag{24}
\]

is the rooted-current Gaussian upper bound. To retain its normalization explicitly, on a finite graph set \(Q^{A,0}=\mu_A\otimes\mu_\varnothing\). Ordinary switching gives

\[
g_A\,Q^{A,0}(p\leftrightarrow y)
=G(p,y)\,g_{A\setminus\{p,y\}},
\qquad y\in A\setminus\{p\}.
\]

The source-containing component of \(p\) contains another \(A\)-vertex, so the sum of these connection indicators is at least one. Summing the identity proves (24). Its finite-graph form passes to \(H\) by free exhaustion. This is the same inequality underlying the earlier odd-port multiplicity identities; it is not a new pairing theorem.

Apply (24) to \(A=P\cup T\), always selecting one of the as yet unpaired \(P\)-vertices as \(p\). Continue until every \(P\)-vertex has been removed. The resulting terms have the following precise form:

\[
\left(\prod_{(p,v)\in M_{PT}}G^H(p,v)\right)
\left(\prod_{(p,p')\in M_{PP}}G^H(p,p')\right)
g_{T\setminus U}^H.
\tag{25}
\]

Every port occurs in exactly one pair. The set \(U\subset T\) consists of the distinct near endpoints of the \(P\)-to-\(T\) pairs. If \(j=|U|\), then

\[
j\in\{1,3,\ldots,k\},\qquad
|M_{PT}|=j,\qquad |M_{PP}|=(k-j)/2.
\tag{26}
\]

The odd value of \(j\) follows from \(k-j\) being even; it is never zero. No pairs between two \(T\)-vertices are expanded. All their remaining correlations stay in \(g_{T\setminus U}^H\). This is why the number of remote ports, rather than the possibly area-sized number of boundary marks, controls the costly part of the argument.

For fixed \(j\), the number of such terms is at most

\[
\binom{k}{j}(k-j-1)!!\,(s)_j\le C_k s^j,
\tag{27}
\]

where \((-1)!!=1\), and \((s)_j=0\) if \(j>s\). One can fix an ordering of \(P\) in the recursion; each admissible partial matching is then generated once.

For a cross pair \((p,v)\), domain monotonicity and full-space GKS give

\[
G^H(p,v)\le G(p,v)
\le\frac{G(u,p)}{G(u,v)}
\le C R^2G(u,p),
\tag{28}
\]

where (14) is used only in the full lattice, at distance \(R\). No pointwise power lower bound in \(H\) is asserted. For a port-port pair, simply use \(G^H(p,p')\le G(p,p')\).

Let \(P_\times\subset P\) be the \(j\) ports participating in cross pairs. The complete far-source normalization is retained by another GKS product:

\[
\boxed{
\left(\prod_{p\in P_\times}G(u,p)\right)
\left(\prod_{(p,p')\in M_{PP}}G(p,p')\right)
\le g_{\{u\}\cup P}=f_u.
}
\tag{29}
\]

Indeed the spin monomials in this product have total parity support \(\{u\}\cup P\): \(u\) occurs \(j\) times, which is odd, and every \(P\)-vertex occurs once. Iterated GKS permits this shared root and performs exactly the symmetric-difference cancellations. Replacing it by disjoint-source notation would obscure the crucial oddness in (29).

Divide (25) by \(f_u\lambda_H(T)\). Equations (23), (28), and (29) cancel the entire residual \(g_{T\setminus U}^H\) and all far correlations, leaving

\[
\frac{\text{term in (25)}}{f_u\lambda_H(T)}
\le\frac{(CR^2)^j}{\lambda_H(U)}
\le C_k R^{2j+1}t^{-13(j+1)R}.
\tag{30}
\]

There is no additional power of the far-source denominator. Combine (27), \(s\le24R^2+2\le26R^2\), and (30), and sum over the finitely many odd \(j\le k\):

\[
\boxed{
\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}
\le C_k R^{4k+1}t^{-13(k+1)R}
=K_k(R).
}
\tag{31}
\]

This is the asserted radius-exponential bound. The proof never requires that the ports be far from the cut itself.

## 5. The exact density on all internal counts

Let \(q_W^P,\pi_W\) be (9) and (13). Dividing them, and only now canceling their common factors, gives

\[
\boxed{
L_P^W(T):=\frac{q_W^P(T)}{\pi_W(T)}
=\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}
\le K_k(R).
}
\tag{32}
\]

The conditional law of the internal current given \(T\) is

\[
\mu_{\{u\}\triangle T}^W
\tag{33}
\]

under both the finite-source current and the IIC. The full-exterior conditional version of (33), including its cylinder-to-sigma-algebra passage, was proved in [boundary-parity-source-martingale.md](boundary-parity-source-martingale.md), §§2–4; conditioning it further on \(T\) gives the stated version.

Conversely, the internal current \(n_{\mathrm{in}}\) determines its boundary record on the common support:

\[
T=\{u\}\triangle\partial n_{\mathrm{in}}.
\tag{34}
\]

Thus the mixture kernels (33) have disjoint source-parity supports. In particular the density of the entire internal current law is exactly, not merely bounded by a conditional average,

\[
\boxed{
\frac{d(\mu_{\{u\}\cup P}|_{E_W})}
     {d(\mu_{u\infty}|_{E_W})}(n_{\mathrm{in}})
=L_P^W\bigl(\{u\}\triangle\partial n_{\mathrm{in}}\bigr).
}
\tag{35}
\]

This equality concerns complete nonnegative integer counts. It compares neither the full infinite current configurations nor the full exterior configurations. Their different far-source parities would make those full-law comparisons singular.

The finite-boundary and full-internal distances consequently agree:

\[
\begin{aligned}
\operatorname{TV}(q_W^P,\pi_W)
&=\operatorname{TV}(\mu_{\{u\}\cup P}|_{E_W},\mu_{u\infty}|_{E_W}),\\
\chi^2(q_W^P\Vert\pi_W)
&=\chi^2(\mu_{\{u\}\cup P}|_{E_W}\Vert\mu_{u\infty}|_{E_W}).
\end{aligned}
\tag{36}
\]

Choose \(C_k\) in (1) large enough that \(K_k(R)\ge1\). Since \(0\le L_P^W\le K_k(R)\) and \(E_{\pi_W}L_P^W=1\),

\[
\boxed{
\chi^2(q_W^P\Vert\pi_W)\le K_k(R)-1.
}
\tag{37}
\]

There is also a useful estimate retaining the native TV. Set \(X=L_P^W-1\). Then \(EX=0\), \(X\in[-1,K_k(R)-1]\), and

\[
EX_+=EX_-=\operatorname{TV}(q_W^P,\pi_W),
\qquad
X^2\le(K_k(R)-1)X_++X_-.
\]

Hence

\[
\boxed{
\chi^2(q_W^P\Vert\pi_W)
\le K_k(R)\operatorname{TV}(q_W^P,\pi_W).
}
\tag{38}
\]

For example, define the actual local source-IIC modulus

\[
\eta_k(R,m)=
\sup_{\substack{|P|=k\\P\cap\Lambda_m=\varnothing}}
\operatorname{TV}(\mu_{\{u\}\cup P}|_{E_W},\mu_{u\infty}|_{E_W}),
\qquad m>R.
\tag{39}
\]

The existing source-channel theorem gives \(\eta_k(R,m)\to0\) for every fixed \(R\). Uniformly over the same ports, (37)–(38) give the proved bound

\[
\chi^2(q_W^P\Vert\pi_W)
\le\min\{K_k(R)-1,\ K_k(R)\eta_k(R,m)\}.
\tag{40}
\]

No rate for a growing \(R\) is inserted into \(\eta_k\).

## 6. A near-cut obstruction to a radius-independent bound

Take

\[
v=(R,0,0),\qquad p=(R+1,0,0),\qquad P=\{p\},\qquad T=\{v\}.
\]

In \(H\), the face-center vertex \(v\) has exactly one retained incident edge, namely \(\{v,p\}\). Integrating this leaf spin gives \(G^H(v,p)=t\). Equations (12) and (32), together with the full-space infrared bound, yield

\[
\boxed{
L_{\{p\}}^W(\{v\})
=\frac{t}{G(u,p)c_H(v)}
\ge\frac{t}{G(u,p)}
\ge cR.
}
\tag{41}
\]

The record has positive \(\pi_W\)-mass by (13) and (22). Thus (41) is an essential-supremum lower bound, not a value assigned on a null record. It disproves a bound independent of \(R\) for all ports outside \(W\), already with one port. Both the graph and coupling are the actual full critical nearest-neighbor model; only the auxiliary domain \(H\) is used to compute the density.

Equation (41) alone gives no nonvanishing lower bound for TV or \(\chi^2\) as \(R\to\infty\), because the displayed record may be rare. It also does not rule out a polynomial upper bound. It identifies why the fixed-window source-IIC limit cannot be treated as uniform when the observation window itself approaches the far source.

## 7. Effect on the signed spatial-response budget and scope

For a fixed neighboring root \(w\), let \(H_W^{u,w}\) be the bounded score in the preceding boundary-martingale note and let

\[
d_{u,w}(W)=\operatorname{TV}
(\mu_{w\infty}|_{\mathcal F_W^{\mathrm{out}}},
 \mu_{u\infty}|_{\mathcal F_W^{\mathrm{out}}}).
\]

Its exact identity and bound combine with (40) to give

\[
\boxed{
\left|\frac{g_{\{w\}\cup P}}{g_{\{u\}\cup P}}-1\right|^2
\le(t^{-1}-t)d_{u,w}(W)
\min\{K_k(R)-1,\ K_k(R)\eta_k(R,m)\}.
}
\tag{42}
\]

The earlier unrestricted finite-simplex estimate had an area-exponential factor. Formula (42) replaces that density cost by (1) and can retain the actual local TV through (38). The proof requires neither a cross-scale \(\chi^2\) hypothesis nor a polynomial lower bound in a free half-space.

It still gives no mesh-first-order estimate. The known \(d_{u,w}(\Lambda_R)\to0\) and the fixed-\(R\) convergence of \(\eta_k(R,m)\) have no quantitative growing-window rate here. Multiplication by \(a^{-2}\) in (42), for remote sources at lattice distance of order \(a^{-1}\), therefore leaves a genuine unestimated budget. Improving (1) to a polynomial would require a further argument: the present proof pays \(t^{26R}\) for boundary-to-boundary paths and for transferring a nonzero exterior response around the hole.

All current identities were derived in finite volume with exact source partitions, then passed through fixed-source free exhaustion. The only limit creating \(\lambda_H\) uses the already proved full-lattice local odd response at fixed \(W\). No Panis theorem is transferred to \(H\), no arbitrary infinite-current union is introduced, and no count truncation or finite-graph enumeration is used.

The root investigator independently checked the radius-cost mechanism and the local-density interpretation and requested the retained TV bound. The reflected-multipoint investigator independently checked the reverse Simon–Lieb domain, the partial pairing recursion, the shared-root GKS normalization, the path exponents, and the exact internal recovery before this author draft was completed. Those targeted checks are disclosed; they do not substitute for a subsequent full-document independent review. The frozen predecessor notes and their indices were not modified.
