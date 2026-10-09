# Actual query-information payment with finitely many hanging sides

Ising 3.3.1. Research date: 2026-10-09 UTC. Author-stage scratch manuscript by p26_allocation, with root's edge-pair-source extension and other author contributions credited below. This manuscript changes no current law, query rule, coupling, target prior or observation stop. It requires complete independent nonauthor review before adoption.

The new estimate enlarges the actual first-colour source class paid by the ordinary NS covariance-loss budget. The queried edge and both target marks may lie in a connected root with finitely many genuine hanging sides. Arbitrary feasible charges are allowed in those sides. The projected first-colour boundary on the root must be either empty or exactly the two endpoints of the queried edge. The empty projection has the old VQ coefficient; the endpoint projection costs at most an additional factor \(t^{-2}\), where \(t=\tanh\beta_c\). Both are estimates of the original source-weighted local KL. No assertion is made that most actual prefixes possess such a certificate.

## 1. The original experiment and the unchanged stop

Use the fixed-real-\(R\) critical free cubic-lattice experiment of MC1–9:
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad
 V=\sum_{x,y}w_xw_yG_{xy},\qquad
 \pi(x,y)=w_xw_yG_{xy}/V,\qquad
 P=\mu(d\beta)\pi(dx,dy).
 \tag{MV1}
\]
Here \(\mu\) is the original sourced-plus-vacuum NS record law, including its generating ordered pair \((a,b)\). Its target pair \((x,y)\) is independent with the original prior \(\pi\). All four marks and all repetitions are retained; boundaries alone use symmetric difference. \(G\) without a graph subscript is the original critical two-point function.

At an actual finite prefix \(k\), \(H=H_k\) is the lattice with precisely the already queried edges removed. \(A_k=S_{1,k}\) is the actual first-colour feasible residual source, \(e=e_k=\{u,v\}\) the predictable query and \(\tau\) ordinary completion. Write
\[
 r_k^{xy}=\frac{g_H(A_k\triangle\{x\}\triangle\{y\})}{g_H(A_k)},
 \quad R_{1,k}^{xy}=\frac{r_k^{xy}}{G_{xy}},
 \quad d_k^{xy}=d_{\rm Ber}(\widehat p_k^{xy}\Vert p_k).
 \tag{MV2}
\]
\(p_k\) is the actual first-colour parity probability for \(e\); the hat is the feasible source-toggled one-step law, without conditioning on eventual success.

We keep exactly MC's stop. If \(T\) stops before the first query separating the two targets or at ordinary completion, \(\mathsf M_k\) is MC7's existing matched-source indicator, and \(L_{2,k}=r_{2,k}/G_{xy}\), then for fixed \(M>1\)
\[
 \sigma=\inf\{k<T:\mathsf M_k=1,\ L_{2,k}>M\},
 \qquad S=T\wedge\sigma.
 \tag{MV3}
\]
There is no enlargement of \(\mathsf M_k\), no additional stopping test and no claim that a new matching test would retain MC's mass estimate.

The ordinary covariance decrement and its inherited exact budget are
\[
 \Delta_k=V_{H_k}(w)-V_{H_k\setminus e_k}(w)\ge0,\qquad
 \frac1V E_\mu\sum_{k<\tau}\Delta_k=l_R\le\delta_R,
 \quad
 \delta_R=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
 \tag{MV4}
\]
This is VQ2/SP's budget in the original law. It does not require a finite mean query count.

## 2. A finite certificate using only the actual graph

Let \(C\) be the connected component of the actual \(H\) containing a nonbridge \(e\). A certificate consists of a connected root \(B\) and finitely many connected sides \(H_1,\ldots,H_m\), with
\[
 C=B\cup H_1\cup\cdots\cup H_m,\qquad
 E(C)=E(B)\mathbin{\dot\cup}\bigsqcup_{i=1}^m E(H_i),
 \quad V(B)\cap V(H_i)=\{z_i\},
 \tag{MV5}
\]
where distinct sides have disjoint interiors, no attachment lies in another side's interior, and no other edges connect the pieces. Require
\[
 e\in E(B),\qquad x,y\in V(B).
 \tag{MV6}
\]
The sides can be infinite. They are actual subgraphs in a decomposition of the actual component; no auxiliary edge deletion is performed. The case \(m=0\), \(B=C\), is allowed.

If several sides attach at the same \(z\), merge their union, together with \(z\), into one side. It remains connected and meets the root only at \(z\). Empty sides can be discarded. We may therefore use distinct \(z_i\) below. This merging loses no certificate of the stated form.

Put \(A=A_k\cap V(C)\) and \(W_i=V(H_i)\setminus\{z_i\}\). Define
\[
 \epsilon_i=|A\cap W_i|\pmod2,\qquad
 A_i=(A\cap W_i)\triangle
       \bigl(\{z_i\}\ \hbox{if }\epsilon_i=1,\ 
                         \varnothing\ \hbox{otherwise}\bigr),
 \qquad
 A_B=(A\cap V(B))\triangle\bigtriangleup_{\{i:\epsilon_i=1\}}\{z_i\}.
 \tag{MV7}
\]
Actual source membership at an attachment is included in \(A\cap V(B)\) once. It is not copied into every attached side. Each \(A_i\) is even. Since \(A\) is feasible and hence even in \(C\), \(A_B\) is also even.

On a finite graph write \(Z_F(J)=\sum_{\partial\eta=F}t^{|\eta|}\) for the high-temperature parity partition sum, so \(g_J(F)=Z_F(J)/Z_\varnothing(J)\). This is the exact parity marginal representation of the actual current law. Restricting a global parity configuration to the pieces in MV5 forces side boundary \(A_i\): the boundary is fixed on \(W_i\), and its even cardinality fixes its value at \(z_i\). Subtracting these side boundaries from \(A\) forces root boundary \(A_B\). Conversely configurations on the pieces with these boundaries paste uniquely to one configuration of boundary \(A\), with the product weight. Therefore
\[
 Z_A(C)=Z_{A_B}(B)\prod_{i=1}^m Z_{A_i}(H_i),
 \qquad
 g_C(A)=g_B(A_B)\prod_{i=1}^m g_{H_i}(A_i).
 \tag{MV8}
\]
The same argument applies with a repeated attachment before merging; MV7 is the simpler merged formula. Other connected components of \(H\) factor independently.

Because both targets are in the root, toggling them changes only \(A_B\) to \(A_B\triangle\{x\}\triangle\{y\}\); all \(A_i\) remain fixed. This includes a target equal to an attachment. Consequently
\[
 r_k^{xy}=
 \frac{g_B(A_B\triangle\{x\}\triangle\{y\})}{g_B(A_B)}.
 \tag{MV9}
\]
Querying \(e\), or toggling its endpoints in the one-edge recurrence, also changes only the root factors. Thus \(p_k\) and \(\widehat p_k^{xy}\) are exactly the parity marginals in the root with boundaries \(A_B\) and \(A_B\triangle\{x\}\triangle\{y\}\), respectively. No positive side normalizer or its inverse remains in these three local quantities.

Every simple alternate \(u\)-to-\(v\) path in \(C\setminus e\) stays in \(B\setminus e\): a visit to \(W_i\) must enter and leave through the same \(z_i\), contradicting simplicity. Thus \(D=B\setminus e\) is connected and \(e\) has exactly the same shortest alternate-path length in the root as in the actual graph. The same decomposition persists after deletion. Applying MV8 to the vacuum and a root target pair gives
\[
 G_H(x,y)=G_B(x,y),\qquad
 G_{H\setminus e}(x,y)=G_D(x,y),\qquad
 G_{H\setminus e}(u,v)=G_D(u,v).
 \tag{MV10}
\]

## 3. Empty and endpoint root sources: exact local payments

Let
\[
 s=G_D(u,v),\qquad g=G_D(x,y),\qquad
 h=g_D(\{x\}\triangle\{y\}\triangle\{u\}\triangle\{v\}),
 \qquad p_e^0=\frac{ts}{1+ts}.
 \tag{MV11}
\]
The connected \(D\) and finite connecting paths make \(s,g,h\) positive. GKS, also with coincidences, gives \(h\ge sg\). Adding \(e\) to \(D\) yields
\[
 G_B(x,y)=\frac{g+th}{1+ts},\qquad
 \Delta G_{xy}:=G_H(x,y)-G_{H\setminus e}(x,y)
               =\frac{t(h-sg)}{1+ts}\ge0.
 \tag{MV12}
\]

If \(A_B=\varnothing\), the actual local quantities are
\[
 r=\frac{g+th}{1+ts}=G_H(x,y),\quad
 p=\frac{ts}{1+ts}=p_e^0,\quad
 \widehat p=\frac{th}{g+th}\ge p,\quad
 r(\widehat p-p)=(1-p)\Delta G_{xy}.
 \tag{MV13}
\]
Convexity of Bernoulli KL on \([p,1]\) gives
\[
 d_{\rm Ber}(q\Vert p)\le
             \frac{q-p}{1-p}\log(1/p)\quad(q\ge p).
\]
This proves the original source-weighted inequality
\[
 \boxed{\quad r_k^{xy}d_k^{xy}
       \le \log(1/p_e^0)\Delta G_{xy}
       \qquad(A_B=\varnothing).\quad}
 \tag{MV14}
\]
Here \(r_k^{xy}/G_{xy}=G_H(x,y)/G_{xy}\le1\), by ordinary deletion monotonicity. This is an exact elimination of the source amplification on the specified target pairs, even with many genuinely charged hanging sides.

Root proposed the further case \(A_B=\{u,v\}\). The same factorization now gives
\[
 r=\frac{h+tg}{s+t},\qquad
 p=\frac{t}{s+t},\qquad
 \widehat p=\frac{tg}{h+tg}\le p,\qquad
 r(p-\widehat p)=\frac{1+ts}{(s+t)^2}\Delta G_{xy}.
 \tag{MV15}
\]
These equations follow directly from the one-edge recurrence, since the root's untoggled denominator is \(Z_{\{u,v\}}(D)+tZ_\varnothing(D)\). The hanging-side factors in both terms of that recurrence are identical. There is no reversal of the GKS sign: the endpoint-source case has the opposite ordering of the Bernoulli parameters from MV13.

For \(0\le q\le p<1\), the other convexity chord is
\[
 d_{\rm Ber}(q\Vert p)\le
              \frac{p-q}{p}\log(1/(1-p)).
\]
Combining it with MV15 gives
\[
 r\,d_{\rm Ber}(\widehat p\Vert p)
 \le \frac{1+ts}{t(s+t)}\log\frac{s+t}{s}\ \Delta G_{xy}.
\]
Since \(0<t<1\),
\[
 \frac{1+ts}{t(s+t)}\le t^{-2},
 \qquad
 1-p=\frac{s}{s+t}\ge\frac{ts}{1+ts}=p_e^0.
\]
We have therefore proved
\[
 \boxed{\quad r_k^{xy}d_k^{xy}
       \le t^{-2}\log(1/p_e^0)\Delta G_{xy}
       \qquad(A_B=\{u,v\}).\quad}
 \tag{MV16}
\]
No claim \(r/G_{xy}\le1\) is made in this case. Its source weight is paid by the exact identity MV15, not by omitting that weight. Both cases give zero when \(x=y\), and all other repeated-label cases remain covered by the displayed symmetric differences. No arbitrary-source influence theorem from another unit is required for this proof.

## 4. Predictable certificates and the full original target sum

Let \(\mathsf F_k^0(x,y)\) be the indicator that some finite certificate MV5–6 has \(A_B=\varnothing\). Let \(\mathsf F_k^e(x,y)\) be the analogous indicator with \(A_B=\{u,v\}\). Set them to zero on bridge queries, at completion and after absorption. Multiple certificates count only once. In particular, \(\mathsf F^0\) includes the whole-component and the one-vertex source-free query-side certificates of VQ.

These are measurable functions of the actual prefix and the original marks. To see the countability explicitly, enumerate finite tuples of lattice attachment vertices. For any fixed \(z\in C\), the components of \(C\setminus\{z\}\) number at most its degree, hence at most six. A permissible side interior is a union of selected such components; there are finitely many selections for each \(z\). Enumerate the finite lists of selections, reject overlaps or other violations of MV5, and test the connected root, root targets and MV7. This enumerates every certificate, including infinite sides, by a countable list. Component membership and connectivity are determined by countably many finite paths in the actual graph. No future query answer is used. If desired, the first qualifying certificate in this enumeration gives a measurable selection.

If both types of certificate exist, use the empty one for the sharper bound. Define the single paid indicator
\[
 \mathsf F_k=\mathsf F_k^0\vee\mathsf F_k^e,\qquad
 \lambda_k(x,y)=
 \mathbf1_{\{\mathsf F_k^0=1\}}+
 t^{-2}\mathbf1_{\{\mathsf F_k^0=0,\ \mathsf F_k^e=1\}}.
 \tag{MV17}
\]
Then \(\lambda_k\le t^{-2}\), and the local inequality is
\[
 \mathbf1_{\{\mathsf F_k=1\}}r_k^{xy}d_k^{xy}
 \le \lambda_k(x,y)\log(1/p_e^0)\Delta G_{xy}.
 \tag{MV18}
\]

Let \(\mathcal A\) be any initial event of the original four marks, and let \(\ell_e\) be the shortest actual alternate-path length. For finite deterministic \(D\ge1\), define the actual restricted cost
\[
 \mathcal C'_{\mathcal A,\mathsf F}(D)=
 E_P\mathbf1_{\{U\in\mathcal A\}}
 \sum_{k<S}R_{1,k}^{xy}d_k^{xy}
 \mathbf1_{\{\ell_{e_k}\le D,\ \mathsf F_k=1\}}.
 \tag{MV19}
\]
The indicator includes the nonbridge requirement by definition. Path GKS in the actual deleted graph gives
\[
 s\ge t^{\ell_e},\qquad
 \log(1/p_e^0)\le K_D:=\log(1+t^{-(D+1)})
                    \quad(\ell_e\le D).
\]
In the original independent target sum, \(\pi(x,y)\) cancels exactly the original \(G_{xy}\) denominator in \(R_1\). Use MV18 and then drop the initial-sector, stop and certificate restrictions, all inside a nonnegative sum. The full target decrement is
\[
 \sum_{x,y}w_xw_y\Delta G_{xy}=\Delta_k.
\]
Using MV4 therefore proves
\[
 \boxed{\quad
 \mathcal C'_{\mathcal A,\mathsf F}(D)
       \le t^{-2}K_D\,l_R
       \le t^{-2}K_D\,\delta_R.
 \quad}
 \tag{MV20}
\]
The sharper empty-projection statement is
\[
 \boxed{\quad
 \mathcal C'_{\mathcal A,\mathsf F^0}(D)
       \le K_D\,l_R\le K_D\,\delta_R.
 \quad}
 \tag{MV21}
\]
One can also retain the pointwise \(\lambda_k\) of MV18 in the actual covariance sum. There is no sum of an empty-source loss budget and an endpoint-source loss budget in MV20: the union is counted once and bounded by \(t^{-2}\Delta_k\).

The stop \(S\) depends on the target pair. It is dropped by nonnegativity when bounding MV19, not treated as a target-independent graph cutoff in an equality. The initial event \(\mathcal A\) may depend on all four marks and is handled in exactly the same way. In particular none of MV19–21 is an estimate for a conditional or resampled experiment.

## 5. Replacement in MC's paid union, with the same observation

MC26 already proves, for the unchanged \(\mathsf M_k\) and \(S\),
\[
 \mathcal C'_{\mathcal A,\mathrm{match}}(D)
 \le 2\sqrt M(4+K_D)l_R.
\]
Replace its old VQ indicator by \(\mathsf F^0\), keeping the union with \(\mathsf M\) and counting it once. MV21 gives exactly the old MC28 coefficient,
\[
 \mathcal C'_{\mathcal A,\mathrm{match}\,\cup\,\mathsf F^0}(D)
 \le[2\sqrt M(4+K_D)+K_D]l_R.
 \tag{MV22}
\]
Thus the enlargement to finitely many hanging sides does not change that constant. Allowing the endpoint-root-source case as well gives
\[
 \boxed{\quad
 \mathcal C'_{\mathcal A,\mathrm{match}\,\cup\,\mathsf F}(D)
 \le[2\sqrt M(4+K_D)+t^{-2}K_D]l_R
 \le[8\sqrt M+(2\sqrt M+t^{-2})K_D]\delta_R .
 \quad}
 \tag{MV23}
\]
The union upper bound may overcount overlap when adding its two bounds; this only enlarges the right side. Both terms use the same already defined \(l_R\). They are not independent lower amplitudes.

After the fixed-\(R\) critical law has been constructed, take \(M=2\) and, for \(0<\delta_R<1\), \(D_R=\lceil1/\delta_R\rceil\). Since \(K_D\le\log2+(D+1)\log(1/t)\), MV23 gives
\[
 \begin{split}
 \mathcal C'_{\mathcal A,\mathrm{match}\,\cup\,\mathsf F}(D_R)
 \le{}&(2\sqrt2+t^{-2})\log(1/t)\\
 &+\delta_R\bigl[8\sqrt2+
       (2\sqrt2+t^{-2})(\log2+2\log(1/t))\bigr].
 \end{split}
 \tag{MV24}
\]
This is \(O_t(1)\), hence \(o(\log(1/\delta_R))\) on a collapsing-deficit branch. Likewise \(D_R=\lceil\log(1/\delta_R)^\alpha/\delta_R\rceil\), \(0\le\alpha<1\), costs \(O_t(\log(1/\delta_R)^\alpha)\). The upper bounds require no IP-H hypothesis. If \(\delta_R=0\) at a fixed scale, MV20 vanishes for each finite \(D\), and monotone convergence then removes the cutoff on this certified class; no division by zero is made.

Define the remaining cost by the original nonnegative sum over \(k<S\) outside
\[
 \{\ell_{e_k}\le D,\ 
       \mathsf M_k=1\ \hbox{or}\ \mathsf F_k=1\}.
\]
Nonseparating bridges have zero local KL by the inherited IH/AD input. Thus total cost is the sum of this remainder and the paid union, also for extended expectations. On the original IP-H family, MC24 and MV23 imply
\[
 \mathcal C'_{\mathcal A,\mathrm{rem,new}}(D)\ge
 m'_{\mathcal A}\left[
     J_R-C_p-\frac p{p-1}\log\frac m{m'_{\mathcal A}}
                 \right]-c_{\mathcal A}\log2
   -[8\sqrt M+(2\sqrt M+t^{-2})K_D]\delta_R.
 \tag{MV25}
\]
The quantities \(m,m'_{\mathcal A},c_{\mathcal A},C_p\) and the original H family are exactly MC's, and this normalized statement is used only when \(m'_{\mathcal A}>0\). For \(M=2\), \(D=D_R\), and an original sector of response mass at least \(\eta_0>0\), it retains the lower obligation \(m'_{\mathcal A}J_R-O_{p,\eta_0,t}(1)\). This pays a genuinely enlarged specified portion; it does not give an upper bound for the new remainder.

## 6. Exact limits of the enlargement

The number of hanging sides need not be one, and charged sides can attach at distinct root vertices. No single-articulation certificate is required to hide all those sources. The endpoint-source case is also valid without any agreement with the second-colour projected source. These are enlargements of the certifiable first-source class, not estimates for the probability or mass of the enlarged class in the actual NS law.

For completeness the exact two-colour discrepancy at a prefix is
\[
 D_k=S_{1,k}\triangle S_{2,k}
 =\{a\}\triangle\{b\}\triangle
       \partial(\eta_{1,k}\triangle\eta_{2,k}),\qquad
 D_{k+1}=D_k\triangle
       ((\eta_1(e_k)\mathbin{\oplus}\eta_2(e_k))\,\partial e_k).
 \tag{MV26}
\]
Here the last notation toggles \(\partial e_k\) only if the displayed bit is one. MV7 is linear over parity, so its projection of \(D_k\) is the difference of the two projected root boundaries. Equal projected boundaries would give equal local source ratios and kernels. We do not use this to enlarge MC's matching stop, and MV26 gives no controlled number or averaged mass of mismatched connections by itself.

Keeping the targets in the root is necessary for the proved bound. To display the exact unpaid factor, assume \(A_B=\varnothing\), \(x\in W_i\) and \(y\in V(B)\). All untouched side factors still cancel, but the \(i\)th side changes. Factorization now gives
\[
 r_k^{xy}
 =G_B(z_i,y)\,
     \frac{g_{H_i}(A_i\triangle\{x\}\triangle\{z_i\})}
          {g_{H_i}(A_i)},\qquad
 G_H(x,y)=G_B(z_i,y)G_{H_i}(x,z_i).
 \tag{MV27}
\]
The ordinary covariance decrement for deleting the root edge is
\[
 \Delta G_{xy}=G_{H_i}(x,z_i)
                 [G_B(z_i,y)-G_{B\setminus e}(z_i,y)].
\]
Thus attempting the same payment introduces exactly
\[
 \frac{g_{H_i}(A_i\triangle\{x\}\triangle\{z_i\})}
      {g_{H_i}(A_i)\,G_{H_i}(x,z_i)}.
 \tag{MV28}
\]
GKS gives a lower bound of one, not a needed upper bound. For \(y=z_i\) the root target toggle is trivial and the local query information and root decrement vanish; MV27 is still valid. For targets in different charged sides analogous source ratios occur. The endpoint-root-source case also retains outside-side factors when targets leave the root. This manuscript gives no pointwise or averaged payment for them.

Arbitrary nonempty root sources other than the queried endpoint pair also remain outside this proof. Long actual detours retain the logarithmic moment of the covariance-loss measure, rather than only its total mass \(l_R\). None of these contributions is deleted, normalized away or assigned a small value here.

## 7. Critical passage and nonnegative sums

Prove MV7–16 first on finite free graphs. Now fix physical marks, an actual finite prefix of the critical NS law, and one specified certificate of that actual \(H_k\). Its source sets and attachment list are finite. Intersect all its pieces with free outer boxes. The edge partition and absence of cross-piece edges persist. Truncated pieces can be disconnected, but the same parity restriction-and-pasting identity still holds, with zero partition sums for any temporarily infeasible boundaries.

There are only finitely many source sets used in the displayed identities. Include fixed finite paths connecting their marks within the corresponding connected pieces, and a fixed finite alternate \(u\)-to-\(v\) path. In all sufficiently large boxes the needed normalizers are positive. The normalized free correlations on each piece have their usual monotone ferromagnetic limits; no unique infinite state of an arbitrary auxiliary side is postulated. The finite product identities pass through positive limiting denominators. On the left, KS's inherited critical finite-deletion construction identifies the limit with the actual free law on \(H_k\). This proves the factorization and local estimates for the specified actual certificate, even if one side is infinite. The actual nonbridge alternate path is eventually present, and its shortest length stabilizes.

The same proof cancels feasible source factors in other graph components. All repeated marks are already handled by parity and GKS. One may then define the countable existential indicators \(\mathsf F^0,\mathsf F^e\) directly in the actual critical graph. We do not claim convergence of finite-box existential certificates, of threshold tests at \(M\), or of unbounded finite-box KL expectations.

At each fixed \(R\), the full original Gaussian is summable, and
\[
 \sum_{x,y}w_xw_y\Delta G_{xy}\le(\sum_xw_x)^2<\infty
\]
at each prefix. Tonelli first sums the nonnegative target contributions, then all actual prefixes. The final right side is the already proved actual ordinary loss MV4. This proves MV20–23 without a source-uniform inverse-correlation bound, a finite mean \(\tau\), or a separate uniform-integrability argument for the entropy. Source amplification in the endpoint-root case is included in MV15 before these sums.

The order is fixed tuple and prefix with its actual free outer-volume limit, then the complete original record and full Gaussian mixture at fixed real \(R\), then any large-\(R\) argument. Cutoffs \(D_R\) depending on the actual \(\delta_R\) are chosen only after the fixed-\(R\) inequalities hold. There is no plane parameter \(L\), no change of the challenger's reference count law, and no change to its unpaid fine-count entropy.

## 8. Inputs, actual reading scope and contributions

The exact local source and stopping inputs are as follows. These are byte identities, not a claim that a status label proves their mathematics.

| Input | SHA256 | Git blob |
|---|---|---|
| MC, p29-native-matched-likelihood-censoring.md | 015e96e78abbf92bd5353ea0dddd598ae423640c2e2e4b468c81e33332d66616 | ec9d2945b16f0222249154932cbc2414c1e1e676 |
| VQ, ns-vacuum-side-query-information.md | aa1ff99c1cd7165d55c3e7ddfb49d67cd740549d4f89aa9f91536bc40a7c8236 | 52a56d0823897c3df3f94172f816ff9debbd158a |
| HG, ns-second-color-hellinger-budget.md | 244287ab76a3dd4840fbd7e79225af827cfe029bb85e046d41090518cd7c8f1f | e7c8dd1d54f662859b484a0c81d77db00bc7a813 |
| AD, ns-articulation-detour-information.md | 86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454 | fa12bff38d243fd0cfede5c07e791f51caeae0c7 |
| SP, single-stop-prediction-budget.md | b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9 | 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5 |
| SE, ns-two-color-source-extinction.md | 00037fab80f2b801e7df54305e346d9c0df03be53f3786bdf8050684da154c1a | 856a4607086825f041d1aa055ded9d78caf8a3f5 |
| NS, unit 3.3.4 native-two-parity-stopping-batch14.md | 495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911 | 752eb35dc455cb9465d91a05a6bc9d17e31bbd73 |

For this derivation MC, VQ and HG were freshly read in full. VQ and MC's relevant defining/payment passages were read again while writing. AD's first 220 LF, SP's first 160 LF, and the original NS source (all 266 LF) were freshly read. SE's source evolution, its SE1–20 formulas and critical passage were freshly read; a tool output omitted a short part of its unrelated toy-path subsection, so no fresh complete-file reading of that subsection is claimed. The original NS file is the already adopted fixed-source object pinned at a90af0420fb0806ecde26ca486c8c398ee2bb63a; no latest-remote audit of that peer is claimed here. All peer files remained read-only.

The proper critical law and its free finite-deletion qualification are inherited through these exact own inputs. The full fixed-\(R\) original loss is used through VQ2/MC5. The matched payment and retained entropy obligation are used through MC24–26. This manuscript does not freshly re-audit their external primary ancestors and does not import another unit's arbitrary-source influence decomposition.

p26_allocation proposed the finite-many-side first-source projection criterion, derived its exact factorization and the ordinary covariance payment, and developed the measurable-certificate, fixed-certificate critical passage, target restriction and replacement-union proofs. Root specified the requirement to keep the original MC stop, requested complete attachment bookkeeping and the outside-target boundary, and proposed that projected first source equal to the queried endpoint pair should also be paid. p26_allocation checked that extension by the self-contained one-edge algebra MV15–16, including the reverse Bernoulli chord and the explicit \(t^{-2}\) coefficient. These are author contributions; root's check does not substitute for independent review.

No canonical, peer or remote file was modified. No numerical scan, toy graph catalogue, initial Taylor expansion or allocation reference law was used. The original unmatched/general-source, outside-root amplification and long-detour upper bounds remain open, as do O1–O5 and the original non-Gaussian conformal-limit problem.
