# Independent review of the radius-cost local source density

Reviewed 2026-10-06 by the reflected-multipoint investigator. I read the entire author note [radius-cost-local-source-density.md](radius-cost-local-source-density.md), checked every displayed identity and estimate, and rechecked the dependency passages identified below. The radius-exponential upper bound, the exact density on complete internal current counts, and the actual near-cut essential-supremum example are valid in the stated critical nearest-neighbor model.

The reviewed final author object has 19,886 bytes and 517 lines, SHA256 178cd012803dac674c30259bbb8dee9975d896ac39da26aac68220db3baff952, and Git blob f8353024ce6de28b683d16422696dc0a975d862f. After my full read of the initial frozen object, the root investigator made the sole wording correction in §6 specifying that the rare-record argument gives no nonvanishing TV or \(\chi^2\) lower bound. I verified that this exact sentence replacement accounts for the entire change; all formulas and other text are unchanged. All references to numbered equations without an R-prefix refer to the final author note.

This is a full-document mathematical review within the same research collaboration. Before the author draft was completed, I had contributed targeted checks of the reverse flux application, partial pairing, shared-root GKS normalization, path constants, and exact internal recovery, including the retained-TV estimate. The root investigator also checked the mechanism. This subsequent review is independently worked through, but it is not blind review or external certification. No mathematical program, graph enumeration, or numerical test was used. File reading and content hashes are the only computational verification reported here.

## 1. Scope and result being accepted

The state is the selected critical free zero-field nearest-neighbor Ising state on the full cubic lattice. Write \(u=0\), \(W=\Lambda_R\) for an integer \(R\ge1\), \(J=\beta_c\), and \(t=\tanh J\in(0,1)\). Let \(P\subset W^c\) be a set of fixed odd cardinality \(k\). The conclusion holds uniformly over these \(P\), including ports at distance one from the cut and port configurations with no mutual-separation condition.

The two probability measures compared are the finite-source current \(\mu_{\{u\}\cup P}\) and the actual root-current IIC \(\mu_{u\infty}\), each restricted to all integer counts on the internal edges \(E_W\). Their density is a function of the finite odd boundary record. The accepted upper bound is

\[
\left\|
\frac{d(\mu_{\{u\}\cup P}|_{E_W})}
     {d(\mu_{u\infty}|_{E_W})}
\right\|_\infty
\le C_k R^{4k+1}t^{-13(k+1)R}.
\tag{R1}
\]

The constant depends on \(k\) and the fixed model. The assertion is an infinite-volume statement proved using finite identities and known full-lattice inputs. No uniform critical power estimate on arbitrary finite domains is asserted. The useful improvement is that the exponent of \(t^{-1}\) grows linearly in the radius when \(k\) is fixed; the previous generic boundary-simplex support estimate had an area exponent.

The proof uses the already established full-lattice odd source channel and finite source-normalized flux theorem in this unit. It supplies a new density estimate from those inputs. It does not independently reconstruct the IIC theorem or replace the first-order spatial input required for the conformal-limit problem.

## 2. Exact finite normalization and the auxiliary deleted graph

I checked equations (2)–(9) directly at the level of the complete current sums. On a finite graph with finite couplings,

\[
Z_A(\Gamma)
=\sum_{\partial n=A}\prod_{e\in E(\Gamma)}
\frac{J_e^{n_e}}{n_e!}
=2^{-|V(\Gamma)|}
\sum_\sigma \sigma_A
e^{\sum_eJ_e\sigma_{e^-}\sigma_{e^+}}.
\tag{R2}
\]

The graph \(H_\Gamma\) has the same vertex set as \(\Gamma\) and deletes exactly \(E_W\). It retains every crossing edge. Therefore multiplying the spin weight by

\[
F_W=\exp\!\left(-J\sum_{e\in E_W}
\sigma_{e^-}\sigma_{e^+}\right)
\]

gives exactly the \(H_\Gamma\) weight, with the same spin-entropy factor in (R2). In particular,

\[
a_W^\Gamma
=\langle F_W\rangle_\Gamma
=\frac{Z_0(H_\Gamma)}{Z_0(\Gamma)},
\qquad
g_A^{H_\Gamma}
=\frac{\langle F_W\sigma_A\rangle_\Gamma}{a_W^\Gamma}.
\tag{R3}
\]

For fixed \(W\), the defect is bounded and strictly positive. Both identities pass through free exhaustion to the selected finite-defect state \(H=\mathbb Z^3\setminus E_W\). This passage is local and does not invoke translation invariance of \(H\). A crude estimate for the reciprocal of \(a_W\) could introduce a volume cost, but no such estimate is used: the common defect normalization is retained until the density is formed.

For an exterior current, let \(T=\partial n_{\mathrm{out}}\cap W\). Since there is exactly one full-current source inside \(W\), this is an odd subset of \(B_R=\partial\Lambda_R\). The internal source set is \(\{u\}\triangle T\); the exterior source set is \(P\cup T\). The two edge sets are disjoint, even though their vertex sets overlap, so summing the exact weights gives

\[
q_W^{P,\Gamma}(T)
=\frac{Z_{\{u\}\triangle T}(W)\,
        Z_{P\cup T}(H_\Gamma)}
       {Z_{\{u\}\cup P}(\Gamma)}
=Z_{\{u\}\triangle T}(W)\,a_W^\Gamma
\frac{g_{P\cup T}^{H_\Gamma}}
     {g_{\{u\}\cup P}^{\Gamma}}.
\tag{R4}
\]

There is no missing \(Z_0(W)\) in (R4). Its inside factor is the raw partition \(Z_{\{u\}\triangle T}(W)\), not an inside spin correlation. Summing its first expression over all odd \(T\) gives one, by the original inside/outside decomposition of the full partition.

The event specifying \(T\) depends only on the finitely many crossing-edge parities. All its edges lie in a fixed enlargement of \(W\). Thus local convergence of the free currents, together with convergence of the finitely many spin correlations in (R4), proves (9). The positive denominator \(f_u=g_{\{u\}\cup P}\) is kept throughout this fixed-\(P\) passage. No infinite raw partition function appears in the resulting formula.

## 3. Existence of the defect response and the IIC boundary mass

For each fixed \(W\) and odd \(U\subset B_R\), the function \(F_W\sigma_U\) is a local odd spin function. Its finite Walsh expansion may have signed coefficients, but every odd monomial has the established full-space response limit. Linearity therefore gives

\[
\lambda_H(U)
=\lim_{p\to\infty}
\frac{g_{U\cup\{p\}}^H}{G(u,p)}
=\frac{\ell(F_W\sigma_U)}{a_W}.
\tag{R5}
\]

All sets and the defect are held fixed before \(p\) escapes. This proves existence and finiteness without applying any IIC or mixing theorem to \(H\). The limits are nonnegative because the finite spin correlations in their defining ratios are nonnegative. The response functional \(\ell\) need not be a probability state for this argument.

For a singleton boundary source, domain monotonicity gives

\[
0\le
\frac{G^H(v,p)}{G(u,p)}
\le\frac{G(v,p)}{G(u,p)}.
\]

The full-space ratio on the right tends to one for every fixed \(v\), by the established fixed-root response. Hence \(0\le c_H(v)\le1\). This upper bound does not require any spatial symmetry of \(H\).

Apply (R4) with a single escaping port. The local convergence of the source current to \(\mu_{u\infty}\), on a box containing the crossing edges, implies

\[
\pi_W(T)
=Z_{\{u\}\triangle T}(W)\,a_W\,\lambda_H(T).
\tag{R6}
\]

The boundary simplex is finite for fixed \(R\), so these probabilities have total mass one. Positivity of individual \(\lambda_H(T)\) has not been assumed in this derivation. It is proved in the next section. This order avoids using a previously postulated density or a positive IIC record to prove its own positivity.

## 4. The radius-cost lower bound in the deleted graph

### 4.1 The reverse flux has the correct domain and coefficient

At finite volume take \(S=V(\Gamma)\setminus W\), root \(p\in S\), and the other source \(u\notin S\). In equation (11) of [source-normalized-return-flux.md](source-normalized-return-flux.md), the source set is \(A=\{p,u\}\) and \(A\cap S=\{p\}\). Every such source current connects \(p\) to \(u\), so the probability used to obtain the pure-spin consequence is exactly one. The resulting inequality is

\[
G^\Gamma(u,p)
\le
\sum_{\substack{v\in W,\ z\notin W\\v\sim z}}
t\,G^{\Gamma\setminus W}(z,p)\,G^\Gamma(u,v).
\tag{R7}
\]

I reread the finite proof of the cited consequence, including its raw mixed-domain switching normalizers and leaf exit sum. Its coefficient is \(\tanh J=t\), so replacing it by \(J\), or subsequently losing a factor of \(t\), is unnecessary. The separating set is finite at this stage. The theorem allows this exterior-shaped \(S\); it need not be a small box about the chosen root.

For each cut edge \(vz\), retain the exterior graph \(\Gamma\setminus W\) and this single attachment to \(v\). All other \(W\)-vertices may remain isolated. Integrating the leaf \(v\) gives the exact correlation \(tG^{\Gamma\setminus W}(z,p)\). Adding the other bonds of \(H_\Gamma\) and applying GKS yields

\[
tG^{\Gamma\setminus W}(z,p)\le G^{H_\Gamma}(v,p).
\tag{R8}
\]

This step absorbs the exterior-domain factor before any limit is taken. The proof uses an elementary ferromagnetic domain comparison. It has no free-half-space comparison assumption.

Substitute (R8) in (R7), exhaust \(\Gamma\) at fixed \(p\), divide by the positive full-space \(G(u,p)\), and then let \(p\) escape. The cut has finitely many terms, so (R5) gives

\[
1\le\sum_{\substack{v\in W,\ z\notin W\\v\sim z}}
G(u,v)c_H(v).
\tag{R9}
\]

The order of these limits is part of the proof. It never requires a remote-source limit uniform in the finite free box.

### 4.2 The full-space upper bound supplies one nonzero response

There are exactly \(6(2R+1)^2\) cut edges, counting a boundary vertex once for each outward edge. Every inside endpoint is at sup-norm distance \(R\) from \(u\). The full-space infrared estimate \(G(u,v)\le C/(1+R)\) and (R9) imply

\[
1\le C R\max_{v\in B_R}c_H(v),
\qquad
\max_{v\in B_R}c_H(v)\ge c_0/R.
\tag{R10}
\]

This is a maximum of the already existing singleton limits, on a finite set. No interchange of a limiting maximum over an unbounded set is present.

### 4.3 Surface paths, GKS, and all odd boundary sets

For \(v\in B_R\), choose an outward neighbor \(v^+\in B_{R+1}\). To join a vertex of \(B_{R+1}\) to the positive corner, hold one extreme coordinate fixed while changing the other two, and then change the held coordinate. At all times at least one coordinate is extreme. Each of the three coordinate changes has length at most \(2(R+1)\), so the walk length is at most \(6(R+1)\).

Joining two such walks and the two cut edges gives, inside \(H\), a \(v\)-to-\(v'\) walk of length at most

\[
12(R+1)+2\le26R.
\tag{R11}
\]

Loop erasure shortens this to a simple path. On the path the endpoint correlation is \(t^{\text{length}}\ge t^{26R}\), and adding ferromagnetic bonds preserves that lower bound. Thus (20) holds for distinct endpoints; for equal endpoints the correlation is one.

Shared-spin GKS supplies

\[
G^H(v,p)\ge G^H(v,v')G^H(v',p).
\]

Divide by the full-space \(G(u,p)\), take the limit, and use a maximizing \(v'\) from (R10). This gives

\[
\min_{v\in B_R}c_H(v)\ge c_0R^{-1}t^{26R}.
\tag{R12}
\]

For an odd \(U\subset B_R\), write \(j=|U|\), leave one vertex to pair with the escaping source, and pair the other \(j-1\) vertices among themselves. Iterated GKS yields the lower bound in (22):

\[
\lambda_H(U)
\ge c_0R^{-1}t^{26R}\,
     \bigl(t^{26R}\bigr)^{(j-1)/2}
=c_0R^{-1}t^{13(j+1)R}>0.
\tag{R13}
\]

The exponent is \(26R+13(j-1)R\). For odd \(U\subset T\), applying GKS before the escaping-source limit also proves

\[
\lambda_H(T)\ge g_{T\setminus U}^H\lambda_H(U).
\tag{R14}
\]

The even correlation in (R14) is positive: its vertices lie in the exterior-connected component, and finitely many paths give a finite join with positive weight in some finite subgraph. The same reasoning and connectedness of \(W\) give \(Z_{\{u\}\triangle T}(W)>0\). Therefore every odd \(T\) has positive IIC mass in (R6), independently of the older area-cost support construction.

## 5. Partial pairing and retention of the rare far-source denominator

### 5.1 The rooted pairing identity uses exactly two currents

For finite even \(A\) and distinct \(p,y\in A\), ordinary switching gives the raw identity

\[
Z_A Z_0\,Q^{A,0}(p\leftrightarrow y)
=Z_{\{p,y\}}Z_{A\setminus\{p,y\}}.
\tag{R15}
\]

The connection is automatic under the switched pair-source first current. Dividing by \(Z_0^2\) gives precisely the identity preceding (24). In a finite total current with source set \(A\), the component containing \(p\) has another \(A\)-source. Therefore the sum of the corresponding connection indicators over \(y\in A\setminus\{p\}\) is at least one. Summing (R15) proves the rooted Gaussian upper bound with no extra constant:

\[
g_A\le
\sum_{y\in A\setminus\{p\}}
G(p,y)g_{A\setminus\{p,y\}}.
\tag{R16}
\]

Its passage to \(H\) involves only a finite list of correlations. No assertion about the finiteness of arbitrary infinite current components is needed. This is the established rooted pairing inequality already used in the unit, with its source normalization written out.

### 5.2 Why only \(k\) sources are paid for

Fix an ordering of \(P\). Apply (R16) at the first remaining \(P\)-vertex until no \(P\)-vertex remains. Each term consists of \(j\) port-to-boundary pairs, \((k-j)/2\) port-to-port pairs, and the unexpanded residual correlation \(g_{T\setminus U}^H\), where \(U\) is the set of boundary endpoints used by the cross pairs.

Every original port occurs exactly once. Hence \(k-j\) is even and \(j\) is odd. In particular \(j\ge1\). The recursion never pairs two remaining \(T\)-vertices, so the possibly area-sized residual boundary set does not create a costly full Wick expansion.

For fixed \(j\), choose its \(j\) cross ports, pair the other \(k-j\) ports, and inject the ordered cross ports into \(T\). This gives exactly the stated upper count

\[
\binom{k}{j}(k-j-1)!!\,(|T|)_j\le C_k|T|^j.
\tag{R17}
\]

There is no additional \(j!\): the injection is already the falling factorial. With the fixed recursion order, a given partial matching is generated once. When \(j>|T|\), the term count is zero; when \(k-j=0\), the convention \((-1)!!=1\) is correct.

### 5.3 The two applications of shared-spin GKS have the required direction

For a cross pair \((p,v)\), domain monotonicity and GKS with the common spin \(v\) give

\[
G^H(p,v)\le G(p,v),\qquad
G(u,p)\ge G(u,v)G(v,p).
\]

The full-space lower bound at \(|v|_\infty=R\) then gives

\[
G^H(p,v)\le CR^2G(u,p).
\tag{R18}
\]

Every denominator here is a full-lattice two-point function. The proof has not assumed a power lower bound on the deleted graph. Port-to-port factors are bounded simply by their full-lattice correlations.

Now multiply the \(j\) even monomials \(\sigma_u\sigma_p\) for the cross ports and the \((k-j)/2\) even monomials \(\sigma_p\sigma_{p'}\) for the remaining pairs. Their total spin product is \(\sigma_u\sigma_P\): each port appears once and the shared root appears the odd number \(j\) of times. Iterated GKS therefore gives

\[
\prod_{\text{cross }p}G(u,p)
\prod_{\text{port pairs }(p,p')}G(p,p')
\le g_{\{u\}\cup P}=f_u.
\tag{R19}
\]

GKS allows this overlap of the supports. Symmetric difference is essential here. The step would have a different right-hand side if \(j\) were even; the odd-\(k\) assumption is doing real work.

For one term of the recursion, use (R18)–(R19) in its numerator and (R14) in its denominator. The result is

\[
\frac{\text{partial-pairing term}}
     {f_u\lambda_H(T)}
\le\frac{(CR^2)^j}{\lambda_H(U)}
\le C_kR^{2j+1}t^{-13(j+1)R}.
\tag{R20}
\]

Both \(f_u\) and the residual \(g_{T\setminus U}^H\) cancel completely. This verifies the normalization even when \(f_u\) is very small. No additional inverse power of \(f_u\), product of port-to-root reciprocals, or separation-dependent constant remains.

Finally, \(|T|\le24R^2+2\le26R^2\). The factor in (R17) contributes at most \(C_kR^{2j}\), yielding \(C_kR^{4j+1}t^{-13(j+1)R}\). Summing over odd \(j\le k\), and using \(R\ge1\) and \(0<t<1\), proves the exact bound in (31) and (R1). This accounting checks both the polynomial power \(4k+1\) and the exponential coefficient \(13(k+1)\).

## 6. Recovery of the complete internal law

Dividing (R4) after exhaustion by (R6) cancels the common factors only at this final point:

\[
L_P^W(T)=\frac{q_W^P(T)}{\pi_W(T)}
=\frac{g_{P\cup T}^H}{f_u\lambda_H(T)}.
\tag{R21}
\]

All denominators are positive by the preceding argument. The older deterministic-window DLR result gives, under both measures, the conditional inside law

\[
\mu_{\{u\}\triangle T}^W.
\tag{R22}
\]

For the IIC, the cylinder-to-full-exterior conditional identity was proved in the boundary-martingale note. Conditioning it further on \(T\) yields (R22). Thus the argument does not assume an unproved conditional law for the infinite-source process.

More directly, for an internal count configuration \(n\) in the common support define

\[
T(n)=\{u\}\triangle\partial n.
\]

This is necessarily the exterior boundary record. The two internal probability masses at \(n\) are

\[
q_W^P(T(n))\,
\frac{w_W(n)}{Z_{\{u\}\triangle T(n)}(W)}
\quad\text{and}\quad
\pi_W(T(n))\,
\frac{w_W(n)}{Z_{\{u\}\triangle T(n)}(W)}.
\tag{R23}
\]

Consequently their ratio is exactly \(L_P^W(T(n))\). This proves (35) for every complete count configuration in the common support. Different \(T\)'s have disjoint internal source-parity supports; the internal law does not average the density over different boundary sectors.

Summing (R23) over each sector proves both equalities in (36):

\[
\operatorname{TV}(\text{internal laws})
=\operatorname{TV}(q_W^P,\pi_W),
\qquad
\chi^2(\text{internal laws})
=\chi^2(q_W^P\Vert\pi_W).
\tag{R24}
\]

These equalities include all unbounded nonnegative integer counts on the finite edge set. They require no cutoff in the counts. The full external laws have different remote source parities and are not the measures compared in (R21)–(R24).

## 7. The retained-TV estimate and its scale dependence

Let \(K=K_k(R)\), enlarged if necessary so that \(K\ge1\), and \(L=L_P^W\). Under \(\pi_W\), \(0\le L\le K\) and \(EL=1\). Therefore

\[
\chi^2(q_W^P\Vert\pi_W)=EL^2-1\le K-1.
\tag{R25}
\]

For the sharper estimate keeping the actual TV, set \(X=L-1\). The convention used throughout is \(\operatorname{TV}(q,\pi)=\tfrac12E_\pi|L-1|\). Since \(EX=0\),

\[
EX_+=EX_-=\operatorname{TV}(q_W^P,\pi_W).
\]

The pointwise bounds \(0\le X_+\le K-1\) and \(0\le X_-\le1\) imply

\[
X^2\le(K-1)X_++X_-.
\]

Taking expectations gives the exact coefficient in (38):

\[
\chi^2(q_W^P\Vert\pi_W)
\le K\operatorname{TV}(q_W^P,\pi_W).
\tag{R26}
\]

The factor \(K\) is sufficient; the centered calculation avoids an unnecessary factor of two. Combining (R24)–(R26) with the actual fixed-window source-channel theorem gives

\[
\chi^2(q_W^P\Vert\pi_W)
\le\min\{K_k(R)-1,\ K_k(R)\eta_k(R,m)\}
\tag{R27}
\]

for the modulus defined in (39). Its convergence is uniform over fixed \(k\) with \(P\cap\Lambda_m=\varnothing\), but only at each fixed \(R\). Nothing in this deduction supplies a bound on \(\eta_k(R,m)\) uniform for an arbitrarily growing observation window.

## 8. The near-cut example and the precise norm qualification

At the face-center vertex \(v=(R,0,0)\), deleting \(E_W\) removes its five other incident edges. Its unique retained neighbor is \(p=(R+1,0,0)\). Thus \(v\) is an actual leaf in \(H\), and conditioning on the other spins gives \(G^H(v,p)=t\) exactly. For \(P=\{p\}\) and \(T=\{v\}\),

\[
L_{\{p\}}^W(\{v\})
=\frac{t}{G(u,p)c_H(v)}
\ge\frac{t}{G(u,p)}
\ge cR.
\tag{R28}
\]

The first inequality uses the independently proved \(c_H(v)\le1\); the second uses the full-space upper bound. Equation (R6), connectedness of \(W\), and (R13) imply \(\pi_W(\{v\})>0\). Hence this is a genuine essential-supremum lower bound for the actual critical internal law. No finite-domain example is being substituted for that law.

The norm qualification should be read precisely. If \(T_0=\{v\}\) and \(L_0=L_{\{p\}}^W(T_0)\), the single record always supplies

\[
\operatorname{TV}(q_W^{\{p\}},\pi_W)
\ge\pi_W(T_0)(L_0-1)_+,
\qquad
\chi^2(q_W^{\{p\}}\Vert\pi_W)
\ge\pi_W(T_0)(L_0-1)^2.
\tag{R29}
\]

These estimates retain the possibly very small record probability. The \(L^\infty\) argument alone supplies no nonvanishing TV or \(\chi^2\) lower bound as \(R\to\infty\). It disproves a radius-independent uniform density upper bound over all ports outside \(W\), and it leaves open the possibility of a polynomial upper bound. This is the precise scope of the rare-record qualification in the author note.

## 9. The signed response estimate remains a quantitative budget

For an adjacent \(w\in W\), the boundary-martingale note supplies the exact finite-simplex identity

\[
\frac{g_{\{w\}\cup P}}{g_{\{u\}\cup P}}-1
=E_{\pi_W}\!\left[H_W^{u,w}(L_P^W-1)\right].
\tag{R30}
\]

The IIC score has mean zero, range \([t-1,t^{-1}-1]\), and half its mean absolute value is \(d_{u,w}(W)\), the TV between the two IIC root exteriors. Splitting its positive and negative parts therefore yields

\[
E_{\pi_W}(H_W^{u,w})^2
\le(t^{-1}-t)d_{u,w}(W).
\tag{R31}
\]

Cauchy–Schwarz and (R27) now prove exactly (42), with no new density on the full exterior:

\[
\left|\frac{g_{\{w\}\cup P}}{g_{\{u\}\cup P}}-1\right|^2
\le(t^{-1}-t)d_{u,w}(W)
\min\{K_k(R)-1,\ K_k(R)\eta_k(R,m)\}.
\tag{R32}
\]

This combines an IIC exterior divergence with a finite-boundary, equivalently full-internal, divergence. The two factors concern different pairs of measures, as required by (R30). The proof does not silently identify finite-source and IIC full-exterior likelihoods.

For a mesh \(a\) and ports at lattice distances of order \(a^{-1}\), a first-order squared response would multiply the right-hand side by \(a^{-2}\). The known qualitative limits for \(d_{u,w}(\Lambda_R)\) and fixed-\(R\) \(\eta_k(R,m)\) do not estimate this product along the needed growing windows. The radius-cost theorem improves one factor in that budget and proves no derivative, conservation law, trace cancellation, or conformal covariance.

## 10. Primary inputs, predecessor pins, and review conclusion

I independently reopened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), including the model definition, equations (1.6)–(1.7), and footnote 1. They supply the full-lattice bounds \(G(0,x)\le C|x|_\infty^{-1}\) and \(G(0,x)\ge c|x|_\infty^{-2}\) in dimension three. The latter is the classical Simon lower bound. The sharper results requiring different dimensional or additional hypotheses are not used here.

I also reopened [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Lemma 5.7, equation (5.37), and the complete proof of Corollary 5.8, equations (5.39)–(5.43). The lower-bound proof iterates the boundary flux and then uses MMS and the correlation length; at criticality its exponential factor is one. These statements cover the present dimension. The upper bound can also be obtained from MMS by summing over an inner cube and using \(\chi_r\le Cr^2\); no distant-annulus comparison from the first printed inequality of (5.36) is needed. This review does not import the dimension-four mixing or intersection estimates from that paper.

The finite flux proof used here is already fully audited in [review-source-normalized-return-flux.md](review-source-normalized-return-flux.md). I reread its author's finite normalizers, leaf exit inequality, two switches, and pure-spin consequence for the current review. The local odd channel and the boundary DLR/score results were fully reviewed in their own batches; I reread the passages actually used above. The corresponding immutable file identities are:

| Dependency | Bytes / lines | SHA256 | Git blob |
| --- | --- | --- | --- |
| source-normalized-return-flux.md | 19,440 / 352 | b0ee67e80a59355e88e45967faa373f678f315f2b318b93e3bfacb62227fc93c | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 |
| local-odd-cluster-source-channel.md | 31,843 / 672 | d471cd3cdd87995d01569e0925fd86a5050f2f981064b744377c7fbdf4aa187c | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 |
| boundary-parity-source-martingale.md | 25,050 / 595 | d6d6126096013d506265f22988e5841de51c864d59e1701c1e442493420c9c97 | 9e490b0739ab81c9761d60d259597fdbc3e36411 |

The exact new proof keeps the defect normalization until it cancels, constructs every defect response from the full-space odd functional, obtains one exterior response by reverse finite flux, transfers it by explicit surface paths, and expands only the fixed number of remote sources. Its shared-root GKS step removes the entire rare-source denominator. The final boundary density is exactly the complete internal-count density because the internal source parity recovers the boundary record.

I find no substantive mathematical defect in this chain. The all-odd-sector estimate, its radius dependence, the retained-TV \(\chi^2\) estimate, and the actual near-cut essential-supremum obstruction are accepted with the hypotheses and quantitative limits stated above. This review modifies no predecessor proof or index and introduces no additional model claim.
