# From covariance copy matchings to the original Ising currents

Unit **Ising 3.3.7**, batch **008**. Date **2026-10-09 UTC**. Author: **matching_currents008**. **Research manuscript; independent review pending.**

The full repository guide, own ENTRY.md, input/problem.md and input/README.md were read. The complete adopted [radial-matching proof](radial-matching.md) and [review](../msg/radial-matching-review.md), the complete PT proof and review, and the actual GC finite-kernel/radial/endpoint portions were read. No old proof or other unit is modified. The full original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. What is proved

The matching graph of RM is dense, even when the original precision has nearest-neighbor off-diagonal entries. This manuscript gives three exact or quantitative bridges that retain the original graph.

1. Summing same-site copy pairings gives an even-current measure with covariance-derived edge weights and an explicit **falling-factorial vertex penalty**. At the actual GC/PT couplings, its entire edge-count law is within \(C|H|/t\) in total variation of the original Ising current.
2. Resolving every covariance edge into a nearest-neighbor walk and adding an independent Gaussian loop soup gives, at every even integer \(t\), the exact nearest-neighbor **radial current**. The walk resolution differs from raw folded copy edges near a fixed set \(S\) with probability at most \(C|S|/t\), independently of the containing volume.
3. The coefficient gap \(a_1^2-2a_0a_2\) is exactly the weight of a crossed alternating-path event in two two-monomer matchings. Within each original site, the hard-pinning limit of the internal matching connections is a uniform pairing of all external ports. Its degree-dependent error is explicit. These facts give
\[
 \left|
 \frac{a_1^2-2a_0a_2}{a_1^2}
 -\frac23\,\mathbb P_J^{b,b}(\mathcal C_4)
 \right|
 \le \min\{1,C_\beta |H|/t\}.
 \tag{WC1}
\]
Here \(\mathbb P_J^{b,b}\) is a pair of original Ising currents with two positive-source-weighted marked endpoints each, and \(\mathcal C_4\) means all four marked vertices belong to one component of their union. Repeated marked vertices are included. The constants are uniform in the nonzero nonnegative source \(b\).

In particular, the **actual-variance-normalized** fourth deficit of the continuous pinned field satisfies
\[
 |D_{t,H}(b)-D_H^{\rm I}(b)|
 \le 3\min\{1,C_\beta |H|/t\}.
 \tag{WC2}
\]
This pays the hard endpoint for a growing positive source directly at the normalized four-point level. It requires a volume/pinning relation when used globally. The local current convergence below does not require that relation.

The terminal-connection identity recovered at the Ising endpoint is the classical double-current four-point mechanism. The new contribution is the finite-copy combinatorics, quantitative transfer through the actual dense covariance, and control of the internal port pairing. **No positive critical-scale lower bound on \(\mathbb P_J^{b,b}(\mathcal C_4)\) is proved.** Gaussian behavior can still arise from small macroscopic connection probability.

## 2. Conventions and the exact folded-current law

Let \(H\) be finite, \(J_{xy}=J_{yx}\ge0\), \(J_{xx}=0\), and
\[
 A_t=\operatorname{diag}(q_x)-J>0,\qquad
 C=A_t^{-1},\qquad t=2n,\quad n\ge1.
 \tag{WC3}
\]
The pinned field has density proportional to
\[
 \prod_{x\in H}\phi_x^{\,t}
 \exp\!\left[-\tfrac12\sum_xq_x\phi_x^2
                  +\sum_{x<y}J_{xy}\phi_x\phi_y\right].
\]
There are \(t\) labeled copies of each \(x\), with pair weight \(C(x,y)\), including the positive diagonal weight for two **different** copies of the same site. For \(b\ge0\), \(b\ne0\), put \(v=Cb\). Components unreached by \(b\) simply have no monomers. Write
\[
 P(zv)=a_0+a_1z^2+a_2z^4+\cdots,\qquad
 B_0=\prod_x(t-1)!!\,C(x,x)^n .
\]
The Gaussian prefactor in RM7 is retained throughout whenever a field variance or cumulant is used.

Fold a matching to off-site pair counts \(m_{xy}\), \(x<y\), and monomer counts \(u_x\). Put
\[
 d_m(x)=\sum_{y\ne x}m_{xy},\quad
 r_x=d_m(x)+u_x,\quad
 K_{xy}=t\,\frac{C(x,y)}{\sqrt{C(x,x)C(y,y)}},\quad
 \alpha_x=\frac{\sqrt t\,(Cb)_x}{\sqrt{C(x,x)}}.
 \tag{WC4}
\]
Set
\[
 f_n(r)=
 \begin{cases}
 (n)_{r/2}/n^{r/2},&r\in2\mathbb N_0,\ r\le2n,\\
 0,&r>2n\text{ and }r\in2\mathbb N_0,
 \end{cases}
 \qquad (n)_k=n(n-1)\cdots(n-k+1).
\]
Only even \(r_x\) occur. Then, coefficientwise in \(z\),
\[
 \boxed{\quad
 \frac{P(zv)}{B_0}
 =\sum_{\substack{m,u\ge0\\d_m(x)+u_x\ {\rm even}\ \forall x}}
  \left[\prod_{x<y}\frac{K_{xy}^{m_{xy}}}{m_{xy}!}\right]
  \left[\prod_x\frac{(z\alpha_x)^{u_x}}{u_x!}
                       f_n(d_m(x)+u_x)\right].
 \quad}
 \tag{WC5}
\]
In particular, at \(z=0\) the folded perfect-matching law is the source-free current with couplings \(K\), tilted by \(\prod_x f_n(d_m(x))\).

**Proof.** For specified \(m,u\), the number of unused copies at \(x\) is \(t-u_x-d_m(x)=2\ell_x\). Assign copies to monomers and to the labeled off-site half-edges, pair the \(2\ell_x\) remaining copies internally, and join corresponding half-edges across each off-site pair. The number of distinct matchings is
\[
 \frac{\prod_x t!/(u_x!\,2^{\ell_x}\ell_x!)}
      {\prod_{x<y}m_{xy}!}.
 \tag{WC6}
\]
The denominator removes the artificial order of the \(m_{xy}\) parallel off-site edges. Multiplying by \(\prod C(x,y)^{m_{xy}}\prod C(x,x)^{\ell_x}v_x^{u_x}\), and dividing by \(B_0\), gives at each site the factor
\(2^{r_x/2}(n)_{r_x/2}C(x,x)^{-r_x/2}/u_x!\).
Redistribute the diagonal and \(t\) factors between edges and monomers to get WC5. This proves the formula, including all coincidences and capacity constraints. \(\square\)

For even \(r\ge0\),
\[
 0\le f_n(r)\le1,\qquad
 1-f_n(r)\le \frac{r(r-2)}{4t}.
 \tag{WC7}
\]
For \(r\le t\), use \(1-\prod_{j=0}^{r/2-1}(1-j/n)\le
\sum_{j=0}^{r/2-1}j/n\). For \(r>t\), the right side is at least one; this includes \(t=2,r=4\).

## 3. Current comparison facts with no small partition denominator

For nonnegative couplings \(L\) on any finite graph, let
\[
 \mathcal Z(L)=\sum_{\partial m=\varnothing}
                  \prod_e\frac{L_e^{m_e}}{m_e!}
 =2^{-|V|}\sum_{\sigma\in\{-1,1\}^V}e^{\sum_eL_e\sigma_e},
 \qquad \mathbb I_L(m)=\mathcal Z(L)^{-1}w_L(m).
 \tag{WC8}
\]
The factor \(2^{-|V|}\) fixes the convention. For a finite collection of edges and nonnegative integers \(k_e\),
\[
 E_{\mathbb I_L}\prod_e(m_e)_{k_e}
 =\prod_eL_e^{k_e}
    \left\langle\prod_e\sigma_e^{k_e}\right\rangle_L
 \le\prod_eL_e^{k_e}.
 \tag{WC9}
\]
The left side is nonnegative; the spin product is in \([-1,1]\). The identity follows by lowering the indicated edge multiplicities and then summing spins. It does not require GKS as an extra theorem.

If \(R_x=\sum_{e\ni x}L_e\), then the degree has factorial moments
\[
 E(d_m(x))_k\le R_x^k,\qquad
 E d_m(x)^2\le R_x^2+R_x .
 \tag{WC10}
\]
The same statements hold after adding a ghost vertex and ordinary nonnegative ghost-edge couplings.

Two useful total-variation estimates are
\[
 \|\mathbb I_L-\mathbb I_{\widetilde L}\|_{\rm TV}
 \le \sum_e|L_e-\widetilde L_e|,
 \qquad
 \left\|\frac{F\mathbb I_L}{E_{\mathbb I_L}F}-\mathbb I_L\right\|_{\rm TV}
 \le E_{\mathbb I_L}(1-F)\quad(0\le F\le1,\ EF>0).
 \tag{WC11}
\]
For the first, interpolate couplings. The derivative of an event probability with respect to \(L_e>0\) is
\(\operatorname{Cov}(\mathbf1_A,m_e)/L_e\), whose absolute value is at most
\(E m_e/L_e=\langle\sigma_e\rangle_L\le1\). Continuity handles zero couplings; all finite-graph exponential series converge absolutely. For the second, the common probability mass is
\(E\min(F/EF,1)\ge EF\). This avoids dividing by a possibly small acceptance probability.

## 4. The actual covariance and a uniform marked-current endpoint

The remaining estimates use exactly
\[
 Q_H=\beta_c(L_{\rm lat})_{HH},\qquad d=6\beta_c,
 \qquad J_{xy}=\beta_c\mathbf1_{\{x,y\}\subset H,\ x\sim y}.
 \tag{WC12}
\]
For GC, \(q_x=t+d\). For PT,
\[
 q_x=d+\frac{t(t+g_{H,x}^{-1})}{t+1},\qquad
 g_{H,x}=(Q_H^{-1})_{xx}.
\]
The Gaussian conditional-variance bound gives \(0<g_{H,x}^{-1}\le d\). Consequently both paths have
\[
 q_x=t+\delta_x(t),\quad |\delta_x(t)|\le A_\beta,\quad
 \sup_x\sum_yJ_{xy}\le d.
 \tag{WC13}
\]
All constants below depend only on \(\beta_c\), not on \(H,b,t\). The arguments work more generally with bounded \(\delta\) and bounded interaction row sum.

For large \(t\), set
\[
 T=\operatorname{diag}(q)^{-1/2}J\operatorname{diag}(q)^{-1/2},
 \qquad S=(I-T)^{-1}.
\]
The row and column sums of \(T\) are bounded by \(d/q_{\min}<1\). Since \(T_{xx}=0\),
\[
 S_{xx}=1+O(t^{-2}),\quad
 \sup_x\sum_{y\ne x}|K_{xy}-J_{xy}|\le C_\beta/t,\quad
 \sup_x\sum_{y\ne x}K_{xy}\le C_\beta.
 \tag{WC14}
\]
Indeed \(K_{xy}=tS_{xy}/\sqrt{S_{xx}S_{yy}}\). Its one-step term is
\(J_{xy}t/\sqrt{q_xq_y}=J_{xy}(1+O(t^{-1}))\), the row sum of all terms of length at least two is \(O(t^{-1})\), and the two diagonal normalization factors are \(1+O(t^{-2})\).

The monomer vector obeys
\[
 \|\alpha-b\|_1\le C_\beta t^{-1}\|b\|_1,\quad
 \|\alpha\|_1\le C_\beta\|b\|_1,\quad
 \|\alpha\|_2\le C_\beta\|b\|_2 .
 \tag{WC15}
\]
To verify this directly, its matrix is
\(\sqrt t\,\operatorname{diag}(S_{xx}^{-1/2})S
\operatorname{diag}(q_x^{-1/2})\).
The diagonal differs from one by \(O(t^{-1})\), and the off-diagonal row and column sums are \(O(t^{-1})\). The \(\ell^2\) bound follows from the elementary row/column Schur bound.

### 4.1 Source-free currents

By WC7, WC10 and WC14, under \(\mathbb I_K\),
\[
 E\left[1-\prod_x f_n(d_m(x))\right]\le C_\beta |H|/t .
\]
The acceptance is positive because the zero current has positive weight. Combining WC5 and WC11 yields
\[
 \boxed{\quad
 \|\operatorname{Law}(\text{folded perfect matching})
                 -\mathbb I_J\|_{\rm TV}
 \le \min\{1,C_\beta |H|/t\}.
 \quad}
 \tag{WC16}
\]
Both measures are on the complete off-site edge set; \(\mathbb I_J\) assigns zero multiplicity to every absent original edge.

### 4.2 Two marked endpoints, uniformly in the positive source

A two-monomer matching has probability proportional to its dimer weight times the two factors \(v\). Label its two monomers in a uniformly random order. After folding, retain their ordered original vertices and all off-site edge multiplicities.

The original target law \(\mathbb I_J^{b,2}\) assigns to ordered marks \(x_1,x_2\) and an original current \(m\) the probability
\[
 \frac{b_{x_1}b_{x_2}\,w_J(m)}
      {\mathcal Z(J)V_H^{\rm I}(b)}
 \mathbf1_{\{\partial m=\{x_1\}\triangle\{x_2\}\}},
 \qquad
 V_H^{\rm I}(b)=E_{\mu_{J,H}}(b\cdot\sigma)^2 .
 \tag{WC17}
\]
Coincident marks have empty source. Components that cannot support a chosen pair simply have zero weight.

Then
\[
 \boxed{\quad
 \|\operatorname{Law}(\text{folded two-monomer matching with marks})
                 -\mathbb I_J^{b,2}\|_{\rm TV}
 \le \min\{1,C_\beta |H|/t\}.
 \quad}
 \tag{WC18}
\]

**Proof.** Introduce a ghost vertex \(g\), with coupling \(h\alpha_x\) from \(x\) to \(g\). Its current multiplicity is \(u_x\), and \(U=\sum_xu_x\). Requiring even degree at every \(x\in H\) already makes \(U\) even. WC5 says exactly that the full matching law with monomer field \(hv\) is this source-free ghost current, tilted by
\[
 F=\prod_{x\in H}f_n(d_m(x)+u_x).
\]
There is no penalty at \(g\).

Let \(V=E_{\nu_t}(b\cdot\phi)^2\), and choose \(h=V^{-1/2}\). The adopted RM23–RM24 give \(V\ge c_\beta\|b\|_2^2\), for large \(t\). Therefore \(h\|\alpha\|_2\le C_\beta\) and \(h\|b\|_1\le C_\beta |H|^{1/2}\). All original-site ghost-current row sums are uniformly bounded. WC7–WC11 show that the full folded \((m,u)\) law differs from the original ghost current with couplings \(J_{xy}\) and \(hb_x\) by at most \(C_\beta |H|/t\).

It remains to condition on \(U=2\) without a small-probability loss. RM13–RM16 give
\[
 \mathbb P_{\rm match,h}(U=2)
 =\frac{h^2a_1/a_0}{P(hv)/a_0}
 \ge \frac{1-\gamma}{2e^{1/2}},
 \qquad \gamma=\frac{b^TCb}{V}\le C_\beta/t .
 \tag{WC19}
\]
Here \(2a_1/a_0=V-b^TCb\), and \(P(hv)/a_0\le e^{1/2}\) follows from the **full** normalized MGF bound with its Gaussian factor. Thus the event probability is at least an absolute positive constant for large \(t\). For two measures \(P,Q\), an event \(A\) with \(P(A)>0\) satisfies
\[
 \|P(\,\cdot\,|A)-Q(\,\cdot\,|A)\|_{\rm TV}
 \le \frac{2\|P-Q\|_{\rm TV}}{P(A)}
\]
whenever \(Q(A)>0\); the bound follows by subtracting the two normalized restrictions. The original ghost event has positive probability because \(b\ne0\). Conditioning on \(U=2\) removes the factor \(h^2\) on both sides, and giving the two ghost occurrences an independent uniform order gives WC17. This proves WC18. For the remaining bounded range of \(t\), increase \(C_\beta\) and use the trivial TV bound. \(\square\)

We will also need a moment bound under WC17. For every fixed integer \(k\ge1\),
\[
 E_{\mathbb I_J^{b,2}}
       [d_m(x)+u_x]^k\le C_{\beta,k}
 \quad\text{uniformly in }H,\ b\ge0,\ b\ne0,\ x\in H .
 \tag{WC20}
\]
To prove it, use the original ghost current with
\(h=(V_H^{\rm I}(b))^{-1/2}\). Ferromagnetic two-spin positivity gives
\(V_H^{\rm I}(b)\ge\|b\|_2^2\), so every site row sum is at most \(d+1\).
The Ising endpoint of RM16, justified by its finite-volume moment convergence, gives \(Ee^{h b\cdot\sigma}\le e^{1/2}\). Hence the original ghost probability of \(U=2\) is at least \(1/(2e^{1/2})\). Divide the factorial moment bounds WC9–WC10 by this constant and expand ordinary powers in factorial powers. No estimate for a fixed rare source partition function is used.

## 5. The coefficient gap is an alternating-path event

Let two matchings \(M_{\rm r},M_{\rm b}\) be independent, each with exactly two monomers and weight proportional to its dimer product times the monomer factors \(v\). Keep red and blue edges distinct even if they join the same two copy labels. Their union has alternating cycles and paths. A copy unmatched in both colors is a length-zero path with one red and one blue monomer occurrence.

There are exactly two path components carrying the four monomer occurrences. Define \(\mathcal X\) to mean that each of those paths has one red and one blue monomer endpoint. Then
\[
 \boxed{\qquad
 \mathbb P(\mathcal X)
 =\frac{a_1^2-2a_0a_2}{a_1^2}.
 \qquad}
 \tag{WC21}
\]

**Proof.** The total weight of all ordered two-monomer pairs is \(a_1^2\). A pair outside \(\mathcal X\) has one red-red endpoint path and one blue-blue endpoint path. Switching the edge colors along the red-red path fills the red monomers and makes its endpoints additional blue monomers. This is an ordered pair consisting of a perfect red matching and a four-monomer blue matching, of total weight \(a_0a_2\).

Every such \((0,4)\) pair has exactly two blue-blue paths. Switching either one produces a distinct \((2,2)\) pair outside \(\mathcal X\), and these are its only preimages. All edge-weight and monomer-weight products are unchanged, including repeated original sites. A length-zero path is automatically crossed and cannot lie in the switched complement. Thus the complement has weight \(2a_0a_2\), proving WC21. \(\square\)

This is a positive finite matching proof of the coefficient inequality. It does not rely on locating zeros or on applying an Ising switching lemma to covariance edges.

## 6. Exact internal-port pairing law and its hard limit

At one original site, let \(r\) copy labels be used externally by the red matching and \(s\) by the blue matching; an external use is either an off-site edge or a monomer. Both \(r,s\) are even and at most \(t\).

Conditional on the folded counts and on labels for the external half-edges, each color has a uniform perfect matching on its remaining copies: every such internal pairing has the same power of \(C(x,x)\). Red and blue internal matchings are independent. The external label sets are uniform subsets of their specified sizes, independent across colors. Therefore
\[
 \mathbb P(\text{a red external label equals a blue external label})
 \le rs/t.
 \tag{WC22}
\]
For a whole graph, the union bound sums this quantity over sites.

Suppose the two external label sets are disjoint. Put
\[
 D=r+s=2m,\qquad N=t-D,\qquad L=N/2.
\]
The internal red/blue graph connects its \(D\) labeled external ports into a perfect pairing \(\pi\), together with internal alternating cycles. Let \(c(\pi)\) be the number of pairs joining a red port to a blue port. Since \(r,s\) are even, \(c(\pi)\) is even. The **exact number** of internal matching pairs producing this specified port pairing is
\[
 \boxed{\quad
 N!\,[z^{\,N-c(\pi)}](1-z^2)^{-m-1/2}
 =
 N!\,\frac{(m+\tfrac12)_{L-c(\pi)/2}}
             {(L-c(\pi)/2)!},
 \quad}
 \tag{WC23}
\]
where it is zero if \(L<c(\pi)/2\). The rising factorial here is separate from the falling factorial in WC5.

**Proof.** A path joining ports of the same color has an even number of internal vertices; a path joining opposite colors has an odd number. For fixed endpoints, there is one path for each ordering of its internal labels. Their exponential generating functions are respectively
\((1-z^2)^{-1}\) and \(z(1-z^2)^{-1}\).
A connected alternating cycle on \(2j\) prescribed internal labels has
\((2j-1)!\) possibilities: choose an undirected cyclic order and one of its two alternating colorings. For \(j=1\), the two parallel differently colored edges give one possibility, agreeing with the same formula. Thus the generating function for a set of internal cycles is
\[
 \exp\!\left(\sum_{j\ge1}\frac{z^{2j}}{2j}\right)
 =(1-z^2)^{-1/2}.
\]
Multiplying the \(m\) path series with this cycle series, and then assigning the \(N\) internal labels, gives WC23. These are ordinary finite labeled counting identities; no random-loop theorem is used. \(\square\)

Consequently, if \(\mathsf U_D\) is uniform on all \((D-1)!!\) port pairings,
\[
 \|\operatorname{Law}(\pi)-\mathsf U_D\|_{\rm TV}
 \le \min\{1,C D^2/t\}.
 \tag{WC24}
\]
For \(D=0\), this is interpreted as the unique empty pairing. For \(D\le t/2\), divide the weight with \(c=2j\) by the weight with \(c=0\):
\[
 \frac{w_{2j}}{w_0}
 =\prod_{\ell=0}^{j-1}
       \frac{L-\ell}{L+m-\tfrac12-\ell}.
\]
It lies in \([0,1]\), and
\(1-w_{2j}/w_0\le jm/L\le C D^2/t\).
View the law as a tilt of \(\mathsf U_D\) by these ratios and use WC11. For \(D>t/2\), the trivial bound proves WC24 after increasing the absolute constant, including the finitely many small values of \(t\).

The limit is a **uniform pairing**, not complete connection of every port. For example, with two external ports of each color on disjoint labels,
\[
 \mathbb P(\text{both port paths are crossed})
 =\frac{2(t-4)}{3(t-3)}
 \longrightarrow \frac23 .
 \tag{WC25}
\]
At \(t=4\) the probability is zero because no internal label is available. At a fixed macroscopic vertex with four ports the limiting three pairings each have probability \(1/3\).

## 7. Quantitative double-current transfer and the \(2/3\) factor

Take two independent copies of WC17 and, at each original vertex, pair **all** incident current half-edges and marked-terminal stubs uniformly. These pairings are independent from vertex to vertex and ignore the current colors. They produce two terminal paths and closed trajectories. Denote their crossed-terminal event by \(\mathcal X_\infty\).

First, WC18, WC20, WC22 and WC24 give
\[
 \left|\mathbb P(\mathcal X)-\mathbb P_J^{b,b}(\mathcal X_\infty)\right|
 \le \min\{1,C_\beta |H|/t\}.
 \tag{WC26}
\]
Here is the complete coupling argument. Couple the two folded marked currents to the two original marked currents using WC18. The failure probability is at most \(C_\beta|H|/t\). On matching counts, attach labeled parallel-edge half-edges in a uniform order at each site; this artificial labeling changes neither law. For each color, choose its external copy labels uniformly without replacement. A red/blue label collision costs at most \(r_xs_x/t\). When no collision occurs, couple the internal port kernel to a uniform pairing with error at most \(C(r_x+s_x)^2/t\). Conditional independence of the internal matchings across sites is inherited from the explicit counting construction WC6. Summing these errors and using the original-current second moment bound WC20 gives \(C_\beta|H|/t\). The marked paths are the same on the resulting success event. For a bound larger than one use the trivial probability bound.

Next,
\[
 \boxed{\qquad
 \mathbb P_J^{b,b}(\mathcal X_\infty)
 =\frac23\,\mathbb P_J^{b,b}(\mathcal C_4).
 \qquad}
 \tag{WC27}
\]
This equality holds for the **contracted positive-source law** WC17, including coincidences. It is not asserted after fixing a particular colored pair of currents.

**Proof of WC27.** Give every unit of the total current \(m=m_{\rm r}+m_{\rm b}\) a separate label. The factor
\(1/(m_{{\rm r},e}!m_{{\rm b},e}!)\)
becomes \(1/m_e!\) times the number of ways to choose red labels on that edge. Randomly relabel the four terminal occurrences and retain their red/blue colors. After forgetting the colors, the source weight is the same product of four \(b\)'s for every choice of two red terminal occurrences.

For a prescribed choice of red terminals, the allowable red edge-label subsets solve a linear incidence equation over \(\mathbb F_2\). On the support graph of \(m\), the number of solutions is
\[
 2^{M-|H|+c(m)}
\]
when every support component contains an even number of the chosen red terminal occurrences, and is zero otherwise. Here \(M=\sum_em_e\), and \(c(m)\) includes isolated vertices. This follows by choosing a spanning forest: its edges solve the parity equations uniquely after the nonforest edge bits are assigned. Multiple parallel edges are separately labeled. Every component contains an even number of all four terminal occurrences, so the terminal distribution among components is either \(4\) or \(2+2\).

If all four terminals lie in one support component, every choice of two red terminals is feasible and has the same number of edge colorings. Thus the three unordered color partitions of the four labeled terminals are uniform. The independent uniform port pairings ignore this color partition. Whatever terminal pairing the trajectories produce, exactly two of the three color partitions make its two paths crossed. The conditional probability is \(2/3\).

If the terminals split \(2+2\) between components, the only feasible unordered color partition puts the two terminals of one component together. Every trajectory remains inside its component, so neither terminal path is crossed. This gives zero. Repeated terminal vertices are handled by occurrence labels and parity modulo two. Combining the two cases proves WC27. \(\square\)

WC21, WC26 and WC27 prove WC1. The exact RM identity
\(D_{t,H}=3(1-\gamma)^2\mathbb P(\mathcal X)\), together with
\(\gamma\le C_\beta/t\), gives WC2 after identifying
\[
 D_H^{\rm I}(b)=2\,\mathbb P_J^{b,b}(\mathcal C_4).
 \tag{WC28}
\]
One may obtain WC28 by taking \(t\to\infty\) at fixed \(H,b\) in the proved identities and using the already reviewed finite hard endpoint RM26. This is a derivation of the familiar Ising double-current identity from the copy-matching bridge, not a new Ising switching theorem.

The ordered real-scale application is explicit. For
\(b_{H,N}(x)=e^{-|x|^2/(2N^2)}\mathbf1_H(x)\), every real \(N>0\) is allowed. If \(t=2n\) and \(|H|/t\to0\), WC2 compares normalized deficits even when \(H,N\) grow simultaneously. Passing from the finite Ising source to the infinite \(\ell^1\) Gaussian probe still uses a containing-volume limit or an explicitly paid tail estimate. WC2 does not supply a positive lower bound in the subsequent real \(N\to\infty\) limit.

## 8. An exact nearest-neighbor walk-and-loop lift

The previous folded edges are dense. There is also an exact finite construction on the original edge set, with no nearest-neighbor substitution.

For each copy-matching edge joining sites \(x,y\), independently choose a finite nearest-neighbor walk \(\omega:x\to y\) with weight
\[
 \frac{q_x^{-1/2}q_y^{-1/2}}{C(x,y)}
       \prod_{e\ {\rm traversed\ by}\ \omega}T_e.
 \tag{WC29}
\]
Its weights sum to one by the Neumann series. Length zero is allowed exactly when \(x=y\). Independently add a Poisson collection of rooted oriented closed walks of length \(\ell\ge1\), each atom of intensity
\[
 \frac1{2\ell}\prod_{e\ {\rm traversed\ by}\ \omega}T_e.
 \tag{WC30}
\]
The total intensity is
\(\frac12\sum_{\ell\ge1}\operatorname{tr}(T^\ell)/\ell<\infty\).
Rooted sequences, including periodic ones, are counted exactly as in the trace. No informal division by the number of distinct roots is made.

Let \(k_e\) be the total number of traversals of the undirected original edge \(e\) by all these walks. Then
\[
 \boxed{\quad
 \operatorname{Law}(k)
 =\frac1{\mathcal Z_{\rm rad}(t,q,J)}
   \mathbf1_{\{\partial k=\varnothing\}}
   \left[\prod_e\frac{J_e^{k_e}}{k_e!}\right]
   \left[\prod_x M_{t,q_x}(d_k(x))\right],
 \quad}
 \tag{WC31}
\]
where
\[
 M_{t,q}(2j)
 =q^{-j}\prod_{\ell=0}^{j-1}(t+2\ell+1)
 =E_{\rho_{t,q}}|\phi|^{2j},
 \qquad d\rho_{t,q}\propto|\phi|^t e^{-q\phi^2/2}d\phi.
 \tag{WC32}
\]
These are **rising** one-site moments. They are not the falling capacity factors of the raw folded law.

**Proof by a full probability generating function.** For \(s_e\in[0,1]\), put \(J_s(e)=s_eJ_e\), \(T_s=q^{-1/2}J_sq^{-1/2}\), \(C_s=(\operatorname{diag}q-J_s)^{-1}\). All Gaussian integrals and Neumann expansions converge; \(0\le T_s\le T\) and the positive spectral radius is below one.

Conditionally on the perfect matching, its walk PGF is the product of \(C_s(x,y)/C(x,y)\). Averaging over matchings gives \(P(C_s)/P(C)\), where \(P(C)\) denotes the perfect-matching sum. The independent loop PGF is
\[
 \exp\!\left\{\frac12\sum_{\ell\ge1}
      \frac{\operatorname{tr}(T_s^\ell)-\operatorname{tr}(T^\ell)}{\ell}\right\}
 =\left[\frac{\det(I-T)}{\det(I-T_s)}\right]^{1/2}.
 \tag{WC33}
\]
The logarithm identity follows by diagonalizing the real symmetric \(T\) and using the absolutely convergent scalar logarithm series; alternatively it follows by differentiating in a scalar multiplier. The PGF of their sum is therefore
\[
 \frac{\det(\operatorname{diag}q-J_s)^{-1/2}P(C_s)}
      {\det(\operatorname{diag}q-J)^{-1/2}P(C)}.
\]
By Wick's formula including the Gaussian integral normalizer, this is precisely the ratio of pinned-field partition functions with \(J_s\) and \(J\), with \(q\) held fixed. Expanding their original edge exponentials and integrating the independent one-site powers gives WC31–WC32: spin parity forces even degrees, and every surviving term is nonnegative. The all-plus radial Gaussian quadratic form dominates the expansion, so Tonelli and polynomial Gaussian integrability justify it. PGFs on \([0,1]^E\) determine these probability laws. \(\square\)

The finite determinant/loop relation is classical. The present construction applies it with the actual \(2n\)-copy pinning insertion and keeps both the determinant contribution and same-site walk excursions.

## 9. Uniform local cost of resolving covariance edges

The exact lift can be compared to the raw folded counts locally. Regard the original current as zero on absent off-site edges. If \(S\subset H\), restrict both edge-count configurations to off-site edges with at least one endpoint in \(S\). Then
\[
 \boxed{\quad
 \|\operatorname{Law}(m|_S)-\operatorname{Law}(k|_S)\|_{\rm TV}
 \le \min\{1,C_\beta |S|/t\}.
 \quad}
 \tag{WC34}
\]
The full-volume version, combined with WC16, gives
\[
 \|\operatorname{Law}(k)-\mathbb I_J\|_{\rm TV}
 \le\min\{1,C_\beta |H|/t\}.
 \tag{WC35}
\]
In particular, this bypasses any unjustified exponential domination of rising vertex factors.

Here are the detailed uniform estimates behind WC34. Under the actual pinned field,
\[
 E_{\nu_t}|\phi_x|^{-2}\le\frac{q_x}{t-1}\qquad(t>1).
 \tag{WC36}
\]
Condition on the other signed real fields and sum the remaining sign. Its conditional radius density is the scalar base density times \(\cosh(h_xr)\). This tilt is increasing in \(r\), while \(r^{-2}\) is decreasing. The two-copy covariance identity shows that the tilt can only lower the inverse moment. The zero-field scalar integral is \(q_x/(t-1)\). Integrability at zero holds for \(t>1\).

For a specific pair of different copy labels at sites \(x,y\), its matching probability is
\[
 C(x,y)\,\frac{P_{I\setminus\{i,j\}}(0)}{P_I(0)}.
\]
The ratio equals \(E_{\nu_t}[(\phi_x\phi_y)^{-1}]\) if \(x\ne y\), and \(E_{\nu_t}\phi_x^{-2}\) if \(x=y\). It is nonnegative by the Wick sum, and Cauchy–Schwarz with WC36 bounds it by
\(\sqrt{q_xq_y}/(t-1)\le C_\beta\) for large \(t\).

Let \(\eta=d/q_{\min}=O(t^{-1})\). Summing Neumann walk weights over all endpoint sites, with a marked visit to \(S\), gives for length \(\ell\)
\[
 \sum_{x,y}\ 
 \sum_{\substack{\omega:x\to y\\|\omega|=\ell}}
 q_x^{-1/2}q_y^{-1/2}\,
       \#\{j:\omega_j\in S\}\prod T_e
 \le \frac{|S|(\ell+1)}{q_{\min}}\eta^\ell .
 \tag{WC37}
\]
For each marked visit, split the walk there and use the row and column bounds of \(T\). There are at most \(t^2/2\) copy-label pairs per ordered original-site pair after symmetrizing; the diagonal case has fewer. Thus the expected number of matching walks of length at least two that touch \(S\) is at most
\[
 C_\beta t^2\frac{|S|}{q_{\min}}
       \sum_{\ell\ge2}(\ell+1)\eta^\ell
 \le C_\beta |S|/t .
 \tag{WC38}
\]
Repeated visits only overcount the relevant bad event.

The expected number of loop-soup visits to \(S\) is
\[
 \frac12\sum_{\ell\ge1}\sum_{x\in S}(T^\ell)_{xx}
 \le C_\beta |S|/t^2,
 \tag{WC39}
\]
because \(T_{xx}=0\). In the first equality each of the \(\ell\) possible visits cancels the \(1/\ell\) rooted-loop intensity, even for periodic loops.

If no matching walk of length at least two touches \(S\), and no loop visits \(S\), every lifted contribution touching \(S\) is either a length-zero same-site pairing or a one-step original edge. The raw folded off-site counts and lifted edge traversals therefore agree on all edges incident to \(S\). The union bound proves WC34. This argument is local and does not divide by a probability decaying with \(|H|\).

## 10. The local current limit has the prescribed critical free state

For every fixed finite set \(F\) of original nearest-neighbor edges, the lifted radial currents in WC31 converge in law, and in total variation on the countable space \(\mathbb N^F\), to the original infinite-volume **free Ising current** whenever
\[
 t\to\infty,\qquad H\uparrow\mathbb Z^3,
 \tag{WC40}
\]
with no relation between these two rates. Here the lifted construction requires even \(t\); the positive radial-current formula and this convergence proof also make sense for real \(t>1\). By WC34 the folded perfect-matching counts on a fixed finite set of original edges have the same limit along even \(t\). The probability of any non-nearest-neighbor folded edge incident to a fixed \(S\) tends to zero.

For completeness, the current limit and the needed uniform integrability are proved explicitly. First, at finite \(H\), the original current PGF on \(F\) is
\[
 E_{\mathbb I_{J,H}}\prod_{e\in F}s_e^{m_e}
 =
 E_{\mu_{J,H}}
 \exp\!\left[\sum_{e=\{x,y\}\in F}J_e(s_e-1)\sigma_x\sigma_y\right].
 \tag{WC41}
\]
The right side is a bounded local spin observable. The prescribed free Ising volume limit gives its limit for every \(s\in[0,1]^F\). WC9 gives a uniform first moment on each current edge, hence tightness. Every subsequential limit on the countable finite-edge state space has the limiting PGF; power-series uniqueness identifies it. These consistent marginals define the free infinite-volume current. No uniqueness of an arbitrary current Gibbs specification is being asserted.

For the radial current,
\[
 E_{\rm rad}\prod_{e\in F}s_e^{k_e}
 =
 E_{\nu_{t,H}}
 \exp\!\left[\sum_{e=\{x,y\}\in F}J_e(s_e-1)\phi_x\phi_y\right].
 \tag{WC42}
\]
The exponential is not bounded on all real fields, so the spin-cylinder theorem alone would not justify replacing radii by one.

Let \(B=\sup_x\sum_yJ_{xy}\) and \(q_{\min}\ge t-A\). Put
\(M_p=\max_xE_{\nu_t}|\phi_x|^{2p}\), \(M_0=1\).
Integration by parts in \(\phi_x\), followed by Hölder, yields
\[
 (t-A-B)M_p\le(t+2p-1)M_{p-1},
 \qquad
 M_p\le
 \frac{2^p((t+1)/2)_p}{(t-A-B)^p}.
 \tag{WC43}
\]
To see the first inequality, choose a site maximizing the \(2p\)-th moment and use
\[
 q_xE\phi_x^{2p}
 =(t+2p-1)E\phi_x^{2p-2}
       +\sum_yJ_{xy}E[\phi_x^{2p-1}\phi_y].
\]
Each mixed term is at most \(M_p\) in absolute value by Hölder. The boundary term at zero vanishes for \(t>1\); all finite-graph polynomial moments exist.

Consequently, for every fixed \(a>0\) and sufficiently large \(t\),
\[
 E e^{a\phi_x^2}
 \le\left(1-\frac{2a}{t-A-B}\right)^{-(t+1)/2}.
 \tag{WC44}
\]
For fixed \(a\), this is bounded uniformly in all containing volumes and all sufficiently large \(t\). Hölder supplies the analogous bound for \(e^{a\sum_{x\in S}\phi_x^2}\) on every fixed finite \(S\). WC44 with twice the required exponent gives uniform integrability of WC42.

The approved GC39/PT12 give \(|\phi_x|\to1\) in \(L^2\), uniformly in containing volume. On a bounded-radius set the difference between the exponential in WC42 and its sign version tends to zero in mean. WC44 removes the bounded-radius cutoff uniformly. The approved fixed-cylinder return GC35/PT10 then sends the sign version to the critical free-state expectation in WC41. Thus the radial PGFs converge to the original free-current PGFs.

Finally, differentiation of the finite radial partition function gives
\[
 E_{\rm rad}k_{\{x,y\}}=J_{xy}E_{\nu_t}\phi_x\phi_y
 \le J_{xy}M_1\le C_\beta .
\]
This yields tightness. PGF uniqueness proves the finite-edge law limit. On a countable discrete space, weak convergence of probability measures to a probability measure implies total variation convergence: truncate to a finite set carrying almost all limiting and approximating mass and sum pointwise probabilities there. This proves WC40.

No quantitative decay rate for the critical plus-boundary magnetization, no intermediate critical path, and no exchange of an unproved infinite-volume derivative are used.

## 11. Failed shortcuts and the remaining spatial problem

The precise failure boundaries are useful.

- A covariance edge is not an original Ising bond. WC29–WC33 retain its complete walk expansion and the independent determinant loops. Omitting same-site copy edges or the loop factor gives a wrong finite partition function.
- Hard-pinning ports do not become one completely connected block. WC23–WC25 give uniform pairings. Treating every port as joined would miss both the \(2/3\) factor and finite-copy corrections.
- The \(2/3\) identity is after contracting with a positive source and averaging feasible source-color partitions. For a fixed colored current configuration, the routing probability need not be \(2/3\), even if all marked vertices are connected.
- The estimate \(e^{C d^2/t}\) is not an integrable universal upper bound under a Poisson-type current: its one-edge terms grow faster than any factorial tail for fixed \(t\). We use bounded falling factors, exact walk lifting, and local inverse moments instead.
- Uniform disappearance of non-nearest-neighbor covariance edges is not a lower bound on large-scale current intersections. It validates the geometry being studied but does not control its critical connectivity.
- Source positivity is essential for the ghost normalization and RM moment bounds. No signed-source version of WC1–WC2 or WC18 is asserted; the earlier exact signed-source failure remains in force.

The concrete retained estimate is now
\[
 \liminf_{N\to\infty}\liminf_{H\uparrow\mathbb Z^3}
 \mathbb P_{J,H}^{\,b_{H,N},b_{H,N}}(\mathcal C_{4,H})>0,
 \tag{WC45}
\]
with the original free finite-volume current laws and the positive Gaussian spatial probe. The displayed order retains the containing-volume limit before the real source-scale limit. For fixed real \(N\), the \(\ell^1\) spin-source moment limit and WC28 identify the limit of these scalar connection probabilities with \(D_N^{\rm I}/2\). This does not assert a new theorem about an infinite-volume four-source connectivity event or interchange it with its finite-volume version. The macroscopic positive lower bound is not proved here. WC1–WC2 allow this estimate to be sought on integer copy matchings with an explicitly paid \(t\gg|H|\) endpoint, while WC34–WC40 give a local geometric limit with unrestricted joint pinning/volume rates.

This manuscript does not construct the fixed pure-power spin-field normalization, establish all-real-mesh field or mixed-moment convergence, prove a non-Gaussian scaling amplitude, obtain full OS/clustering for such a limit, or produce the smooth Möbius-covariant kernels of the original problem.

## 12. Sources, contribution record, and verification boundary

The actual finite RM representation, positive-source normalized moment bounds, original-coupling Gaussian fraction and fixed finite Ising endpoint are adopted in their reviewed scope. The complete RM manuscript and its complete independent review were read. The complete PT manuscript and review were read, including the bounded-correction Laplace majorant. GC Sections 2 and 7–8 were read in full for the exact original matrix, finite radial law, all-moment endpoint, conditional estimates and fixed-cylinder critical return. The separate fractional Gaussian sign-field limit is not a premise. Critical continuity is used only through the previously approved GC/PT fixed-cylinder consequence; its historical proof is not represented as newly re-reviewed here.

Primary background actually read:

- Gregory F. Lawler, *Loop measures and random currents*, [author-hosted manuscript](https://www.math.uchicago.edu/~lawler/loop16.pdf), 23-page retrieved version. Sections 2.1–2.3 were read through the definitions of path weights, rooted/unrooted loops, the determinant identity and the positive Poisson construction. The actual Gaussian/current formulas in Section 4.1, including the complete parity-expansion Lemma 4.1 and its proof, were read. The long Section 3 current-loop counting proof was not adopted or claimed as read. WC29–WC33 have a complete finite PGF proof above.
- Titus Lupu and Wendelin Werner, *A note on Ising random currents, Ising-FK, loop-soups and the Gaussian free field*, [arXiv:1511.05524v1](https://arxiv.org/pdf/1511.05524), 17 November 2015. The complete main Sections 1 and 2 were read for classical provenance. The general fair-coloring characterization sentence and the preprint's square/radius notation are not used. The present current normalizer is explicitly WC8, and all radius factors are explicitly \(r_xr_y\).

These papers establish the classical setting; the current manuscript supplies its finite combinatorics and all bounds used in the migration. No global novelty claim is made for random-current switching or Gaussian loop representations.

**Contribution disclosure.** The author developed the folded falling-factor identity, marked ghost-current comparison, alternating-path gap, exact internal-port count, color-blind \(2/3\) transfer, inverse-moment local lift estimate and fixed-cylinder current limit. Root independently suggested a source-partition ratio bound using \(\coth J_e\) along original paths; that possible alternative is not a premise of the proof above. Root also independently suggested comparing the folded current first and then paying nontrivial same-site walks and determinant loops. This agrees with the walk-lift strategy developed in parallel here and is recorded as a narrow parallel contribution; the local \(C|S|/t\) bound is proved here with inverse moments and marked walk visits.

The new [exact checker](../check/matching_currents.py) was executed exactly once, at 2026-10-09T07:55:03.210171+00:00, with Python 3.12.14. Its [saved output](../check/matching_currents.json) reports PASS: 58 folded-weight identities in 7 cases, 6 complete alternating-path gap identities, 203 exact internal-port counts in 23 cases and 4 four-port probabilities, 8,814 parity-coloring fiber identities, 3,507 contracted two-thirds identities, and 35 coefficients through degree six of the walk-plus-loop PGF against the direct original-edge current expansion. Four examples also detect the error from omitting the loop factor. All arithmetic is exact rational arithmetic. The finite checks supplement the analytic proofs; they do not certify the volume-uniform bounds or any critical theorem. No old checker was rerun. The accompanying handoff records frozen identities and pending independent-review status.

