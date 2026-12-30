# Exact bare-current / current-plus-vacuum deletion comparison on trees

**Unit Ising 3.3.2. Author: /root/even_source_review/bare_union_obstruction. Formation date: 2026-10-12 UTC. Analytic candidate for parent review; no independent review is claimed.**

This note resolves two finite-tree versions of a possible geometric bridge. For every fixed coupling \(J>0\), a family of finite induced nearest-neighbor subgraphs of \(\mathbb Z^3\), each a tree of maximum degree three, has

\[
 \frac{E\Delta(C^{\mathrm{source+vacuum}};f)}
      {E\Delta(C^{\mathrm{source}};f)}\longrightarrow\infty,
 \qquad f(x)=f(y)=1,\quad 0\le f\le1.
 \tag{BT1}
\]

Every expectation uses the original fixed-source law with all integer counts retained. The profile in this counterexample is sparse. With the exact root-centered Euclidean Gaussian profile, fixed \(J\), and nearest-neighbor trees, a uniform comparison does hold. The latter conclusion uses uniform exponential decay specific to these trees. Neither statement decides the original Gaussian-source mixture on the full critical lattice.

## 1. Exact law, including positive even counts

Let \(T=(V,E)\) be a finite connected tree with free zero-field Ising law, and put the same finite coupling \(J>0\) on each edge. Write

\[
 t=\tanh J,\qquad p=1-\operatorname{sech}J,
 \qquad q=1-\operatorname{sech}^2J=t^2.
 \tag{BT2}
\]

In particular \(0<p<q<1\) and \(q/p=1+\operatorname{sech}J>1\). Fix vertices \(x,y\), allow \(x=y\), and let \(P=[x,y]\) be the unique simple source path, interpreted as the singleton \(\{x\}\) when the two marks coincide. The current weight is

\[
 \omega_J(n)=\prod_{e\in E}\frac{J^{n_e}}{n_e!},
 \qquad n_e\in\{0,1,2,\ldots\}.
\]

For source set \(\{x\}\triangle\{y\}\), deleting an edge and summing the source parity over either resulting component shows that \(n_e\) is odd exactly on \(P\), and is even on every other edge. Conversely these parities impose precisely the required vertex source set. Thus the actual source partition and normalized edge laws factor:

\[
 \begin{aligned}
 z_{\{x\}\triangle\{y\}}(J)
   &=(\sinh J)^{|E(P)|}(\cosh J)^{|E|-|E(P)|},\\
 P(n_e=k)&=\frac{J^k}{k!\sinh J},\quad k\text{ odd},
       && e\in E(P),\\
 P(n_e=k)&=\frac{J^k}{k!\cosh J},\quad k\text{ even},
       && e\notin E(P).
 \end{aligned}
 \tag{BT3}
\]

Edges are independent under this normalized law. An independent vacuum current has the even law on every edge. An off-path edge belongs to the positive support of the source current with probability \(p\), since its count is zero with probability \(\operatorname{sech}J\). It belongs to the positive support of the union with the independent vacuum current with probability \(q\), since both counts must vanish for the union edge to be closed.

Consequently the complete root component of the bare source current has exactly the law obtained by opening the source path and independently opening every off-path edge with parameter \(p\). The source-plus-vacuum component has the corresponding law with parameter \(q\). Denote the two percolation components by \(C_p,C_q\). This equality of support laws has been derived from all nonnegative integer counts. It does not replace an even current by its parity support, which would incorrectly remove every off-path edge.

Using the same first current and adding the second gives \(C_p\subseteq C_q\) on the original product-current probability space.

## 2. The full induced-hole loss has an exact tree kernel

For \(f:V\to[0,\infty)\), use the full induced-hole variance loss

\[
 \Delta(C;f)
 =\sum_{i,j\in V}f_i f_j G_T(i,j)
   -\sum_{i,j\in V\setminus C}f_i f_j G_{T\setminus C}(i,j).
 \tag{BT4}
\]

Both sums are ordered and include diagonal terms. This is the full loss \(\Delta\) in EFNR3, not its exterior-only part \(d\). Deleting \(C\) means taking the actual induced free hole graph with the same remaining couplings.

The finite tree spin law can be sampled from one uniform root spin and independent edge variables \(\sigma_{e_-}\sigma_{e_+}\) of mean \(t\). Therefore \(G_T(i,j)=t^{d_T(i,j)}\). In the induced hole forest, the same correlation survives if the entire path \([i,j]\) avoids \(C\); it is zero if the path is broken, since the two free components then have independent spin flips. This also handles diagonal terms. Hence

\[
 \Delta(C;f)
 =\sum_{i,j\in V}f_i f_j t^{d_T(i,j)}
       \mathbf 1_{\{[i,j]\cap C\ne\varnothing\}}.
 \tag{BT5}
\]

For two connected subtrees \(P,[i,j]\), let

\[
 \ell_P(i,j)=d_T(P,[i,j])\in\{0,1,\ldots\}.
\]

If they are disjoint, there is one bridge of this length between them. The root component meets \([i,j]\) exactly when every edge of this bridge is open. If they meet, the event is certain. Independence from BT3 gives the exact expectation, for \(r=p,q\),

\[
 \boxed{\quad
 E\Delta(C_r;f)=
 \sum_{i,j\in V}f_i f_j t^{d_T(i,j)}r^{\ell_P(i,j)}.
 \quad}
 \tag{BT6}
\]

This formula is for the original fixed-source experiment. No endpoint sampling, conditioning on a rare connection after sampling, source partition cancellation, or removal of positive even counts is implicit.

The simplest amplification is a single target \(z\) at distance \(L\) from the source path and \(f=\mathbf1_{\{z\}}\). Then

\[
 E\Delta(C_p;f)=p^L,\qquad E\Delta(C_q;f)=q^L.
 \tag{BT7}
\]

This first example has \(f(x)=0\). The next construction removes that weakness while keeping fixed coupling, bounded degree and actual nearest-neighbor geometry.

## 3. Root-normalized counterexample on an induced nearest-neighbor comb

Fix the coupling \(J>0\) once and for all. For integers \(L\ge1\), set

\[
 \begin{split}
 N_L&=\lceil p^{-2L}\rceil,\\
 S_L&=\max\left\{2,
    \left\lceil\frac{2L\log(q/p)}{-\log t}\right\rceil\right\},\\
 M_L&=(N_L+1)S_L,\qquad a_L=t^{S_L}.
 \end{split}
 \tag{BT8}
\]

In particular \(a_L\le(p/q)^{2L}\). Take the following vertices of \(\mathbb Z^3\) and all nearest-neighbor edges induced by them:

* A horizontal spine \(\{(m,0,0):0\le m\le M_L\}\).
* For each \(1\le j\le N_L\), a vertical branch \(\{(jS_L,k,0):1\le k\le L\}\).

Because \(S_L\ge2\), distinct vertical branches have no nearest-neighbor edges between them. The resulting graph is a tree of maximum degree three. Put

\[
 x=(0,0,0),\quad y=(M_L,0,0),\quad
 z_j=(jS_L,L,0),
 \qquad f=\mathbf1_{\{x,y,z_1,\ldots,z_{N_L}\}}.
 \tag{BT9}
\]

The entire spine is the forced source path. Each branch is off-path and retains the independent even count law. The profile satisfies \(f(x)=f(y)=1\) and \(0\le f\le1\). Every pair of distinct sites with positive weight has its connecting path meeting the source spine. Only the diagonal pairs \((z_j,z_j)\) have a nontrivial bridge to the spine, of length \(L\). Thus BT6 gives the exact formulas

\[
 \begin{split}
 E\Delta(C_p;f)&=B_L+N_Lp^L,\\
 E\Delta(C_q;f)&=B_L+N_Lq^L,\\
 V_T(f)&=B_L+N_L,
 \end{split}
 \tag{BT10}
\]

where the common deterministic contribution is

\[
 \begin{split}
 B_L={}&2+2a_L^{N_L+1}
       +4t^L\sum_{j=1}^{N_L}a_L^j\\
      &+2q^L\sum_{d=1}^{N_L-1}(N_L-d)a_L^d.
 \end{split}
 \tag{BT11}
\]

The first two diagonal contributions are the two source spins. The subsequent terms are, respectively, the ordered source-source, source-tip, and distinct-tip correlations. The factor \(q^L=t^{2L}\) in the last term is an exact tree correlation, with no use of a current connection inequality.

By geometric summation,

\[
 B_L\le4+\frac{4t^La_L}{1-a_L}
              +\frac{2N_Lq^La_L}{1-a_L}.
 \tag{BT12}
\]

Here \(N_Lp^L\ge p^{-L}\to\infty\), while

\[
 (q/p)^La_L\le(p/q)^L\longrightarrow0.
\]

Dividing BT12 by \(N_Lp^L\) therefore proves

\[
 \frac{B_L}{N_Lp^L}\longrightarrow0,\qquad
 \frac{E\Delta(C_q;f)}{E\Delta(C_p;f)}
  =(1+o(1))(q/p)^L\longrightarrow\infty.
 \tag{BT13}
\]

This proves BT1 at any fixed positive coupling, including the numerical value \(J=\beta_c\) of the full three-dimensional model if that value is inserted. It remains a sequence of free finite tree models, not an exhaustion of the full lattice with all its bonds.

The normalization by the common original variance does not remove the comparison obstruction. At the same time, BT10--BT12 show that both normalized losses vanish:

\[
 \frac{E\Delta(C_p;f)}{V_T(f)}=(1+o(1))p^L,
 \qquad
 \frac{E\Delta(C_q;f)}{V_T(f)}=(1+o(1))q^L.
 \tag{BT14}
\]

Thus this example does not provide a positive non-Gaussian loss floor for the union law.

Its source pair has correlation

\[
 G_T(x,y)=t^{M_L}=a_L^{N_L+1}.
 \tag{BT15}
\]

In the actual \(f\)-weighted ordered-pair mixture, that particular ordered pair has probability \(t^{M_L}/V_T(f)\), even though both endpoint coefficients equal one. This probability is extremely small. A counterexample at this fixed source pair does not settle a comparison after averaging over the full prescribed source prior. Multiplying both fixed-source losses by the same \(G_T(x,y)\) preserves their ratio but does not control the other terms of such a source sum.

## 4. A positive Gaussian comparison on nearest-neighbor trees

There is a useful exact bound special to trees. For a deterministic source path \(P\), put

\[
 F_a=\sum_{i\in V}f_i t^{d_T(a,i)}.
\]

Tree geometry gives

\[
 \min_{a\in P}\bigl(d_T(i,a)+d_T(j,a)\bigr)
   =d_T(i,j)+2d_T(P,[i,j]).
\]

Using \(q=t^2\) in BT6 and then bounding a maximum by a sum yields

\[
 \begin{split}
 E\Delta(C_q;f)
 &=\sum_{i,j}f_if_j\max_{a\in P}
       t^{d_T(i,a)+d_T(j,a)}\\
 &\le\sum_{a\in P}F_a^2.
 \end{split}
 \tag{BT16}
\]

On the other hand \(C_p\supseteq P\), so the diagonal terms alone give

\[
 E\Delta(C_p;f)\ge\Delta(P;f)\ge\sum_{a\in P}f_a^2.
 \tag{BT17}
\]

Now assume that \(T\) is a finite nearest-neighbor tree embedded in \(\mathbb Z^3\), that \(x=0\), and that the profile on every vertex is the actual restricted Euclidean Gaussian

\[
 f_R(i)=\exp\left(-\frac{|i|_2^2}{2R^2}\right),
 \qquad R\ge1.
 \tag{BT18}
\]

For each fixed \(J>0\), there is a finite constant \(C_J\), independent of \(T,y,R\), such that

\[
 \boxed{\quad
 E\Delta(C_p;f_R)\le E\Delta(C_q;f_R)
       \le C_J E\Delta(C_p;f_R).
 \quad}
 \tag{BT19}
\]

**Proof of the uniform constant.** Set \(\kappa=-\log t>0\), and for \(\alpha>0\) define

\[
 M_\alpha=\sum_{u\in\mathbb Z^3}e^{-\alpha|u|_1}
   =\left(\frac{1+e^{-\alpha}}{1-e^{-\alpha}}\right)^3.
\]

Graph distance is at least lattice \(\ell^1\) distance. Extend the Gaussian to all of \(\mathbb Z^3\). For every tree vertex \(a\),

\[
 F_a\le\sum_{u\in\mathbb Z^3}
        e^{-\kappa|u|_1}f_R(a-u).
 \tag{BT20}
\]

Let \(\rho=\kappa/2\). If \(|a|_2\le\rho R^2\), the exact Gaussian ratio obeys

\[
 \frac{f_R(a-u)}{f_R(a)}
 =\exp\left(\frac{2a\cdot u-|u|_2^2}{2R^2}\right)
 \le e^{\rho|u|_1}.
\]

Therefore

\[
 F_a\le M_{\kappa/2}f_R(a),
 \qquad |a|_2\le\rho R^2.
 \tag{BT21}
\]

For every \(a\), split BT20 into \(|u|_2\le|a|_2/2\) and its complement. On the first part the Gaussian is at most \(e^{-|a|_2^2/(8R^2)}\). On the second part, half of the exponential edge decay is at most \(e^{-\kappa|a|_2/4}\), leaving a summable kernel. Hence

\[
 F_a\le M_\kappa e^{-|a|_2^2/(8R^2)}
          +M_{\kappa/2}e^{-\kappa|a|_2/4}.
 \tag{BT22}
\]

There is consequently a finite constant \(B_\kappa\), independent of \(T,R\ge1\), with

\[
 \sum_{\substack{a\in V\\|a|_2>\rho R^2}}F_a^2\le B_\kappa.
 \tag{BT23}
\]

For completeness, an explicit admissible constant is

\[
 \begin{split}
 B_\kappa={}&2M_\kappa^2(1+\sqrt{8\pi})^3
       \sup_{R\ge1}\left(R^3e^{-\kappa^2R^2/32}\right)\\
   &+2M_{\kappa/2}^2M_{\kappa/(2\sqrt3)}<\infty.
 \end{split}
 \tag{BT24}
\]

Indeed, on the outer region,

\[
 e^{-|a|_2^2/(4R^2)}
 \le e^{-\kappa^2R^2/32}e^{-|a|_2^2/(8R^2)},
\]

the lattice Gaussian sum is at most \((1+\sqrt{8\pi})^3R^3\) for \(R\ge1\), and \(|a|_2\ge|a|_1/\sqrt3\) handles the other term in BT22. Squaring BT22 with \((u+v)^2\le2u^2+2v^2\) proves BT23--BT24.

Since \(0\in P\) and \(f_R(0)=1\), BT21 and BT23 imply

\[
 \sum_{a\in P}F_a^2
 \le M_{\kappa/2}^2\sum_{a\in P}f_R(a)^2+B_\kappa
 \le (M_{\kappa/2}^2+B_\kappa)
                \sum_{a\in P}f_R(a)^2.
 \tag{BT25}
\]

Combining BT16, BT17 and BT25 proves the upper bound in BT19 with \(C_J=M_{\kappa/2}^2+B_\kappa\). The lower bound follows either from the original coupling \(C_p\subseteq C_q\) and BT5 or directly from BT6. This includes the coincident-source case \(x=y=0\), where the original first current is itself a vacuum current and \(P=\{0\}\).

## 5. What these calculations do and do not pay

BT13 rules out a graph-size-independent bound for fixed source pairs and arbitrary nonnegative profiles, even after enforcing \(f(x)=f(y)=1\), \(f\le1\), constant coupling, maximum degree three and an induced nearest-neighbor graph in \(\mathbb Z^3\). The source pair and profile restrictions that remain relevant to a proposed bridge must therefore be kept in its statement and proof.

BT19 shows that the same obstruction does not automatically extend to an exact root-centered Euclidean Gaussian. In this restricted tree setting, the Gaussian comparison is a proved theorem. Its proof uses three features together: tree parity fixes a deterministic source path, the original off-path integer counts are independent, and the tree spin covariance has the uniform exponential kernel \(t^{d_T}\). All three would need a legitimate replacement in a full-lattice critical argument. The full critical model is not obtained by treating an arbitrary spanning tree as its original current law.

No claim is made here about a pointwise or averaged comparison for the full critical \(\mathbb Z^3\) model, an endpoint-weighted or subcritical susceptibility source mixture, a uniform inverse deletion-loss row, or a positive Binder deficit. No source prior has been changed. The original non-Gaussian conformal-limit problem remains open.

## Sources, authorship and verification boundary

The definition BT4 and the distinction between full and exterior-only losses are read from this unit's [exterior-field normalizer loss manuscript, EFNR3--4 and Section 8](https://github.com/TheorySwampland/ising-model/blob/e4236609a078861347aefa98b074bdb254950c81/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md). The operative full-current conventions and EFNR23 were also inspected. This is a scoped source reading, not an independent whole-manuscript or ancestor review.

BT2--BT25, including tree partition factors, induced-hole correlations, the comb counterexample and the Gaussian constant, are derived in this note. No numerical test, symbolic solver, graph enumeration, simulation, or external experimental input is used. File operations serve only writing and identity bookkeeping. The author is responsible for this candidate; a parent or separate reviewer must assess it before adoption.
