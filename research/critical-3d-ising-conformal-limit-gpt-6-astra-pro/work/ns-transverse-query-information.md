# P30: ordinary-deletion payment for arbitrary-source NS information

Unit: Ising 3.3.1. Research date: 2026-10-09 UTC. Author: root, with the independently developed peer finite determinant interface credited in Section 8. Complete author-stage derivation; independent review and publication remain separate.

The first-color source may be any actual feasible residual source. A nonnegative part of its actual query KL can be paid by ordinary covariance deletion, without requiring a vacuum or matched-source certificate. The complement is bounded by an explicit determinant residual. On the zero-residual sector the entire query cost is paid. A two-vertex interface at the queried endpoints gives a concrete exact zero-residual class. The remaining transverse occupation and long-detour information have no upper budget here.

## 1. Original observation, local source and ordinary covariance

Use the original full-Gaussian four-mark NS probability P of [IH](ns-predictable-prefix-information.md) and [MC](ns-matched-likelihood-censoring.md), at each fixed real R. Its generating-pair law is the original mu and its independent target pair has probability
\[
 \pi(x,y)=w_xw_yG_{xy}/V,\qquad V=\sum_{x,y}w_xw_yG_{xy}.
 \tag{TK1}
\]
Physical labels, repeated labels, couplings, weights and the query rule are unchanged. T is the original pre-separation/normal-completion observation. When used below, the shorter stop is exactly MC's S, before the first old matched projected-source query with L2>M. No new stopping rule is defined in this manuscript. The letter S in local source formulas is instead denoted by A_src to avoid confusing it with this observation stop.

At a retained nonbridge query e=uv, let H be the actual remaining graph and H-minus=H without e. Let A_src be the actual first-color feasible source, including its feasible even parts in other components. Write g for normalized zero-field spin correlations, always reducing their source arguments by symmetric difference. Set
\[
 \begin{split}
 \gamma&=g_{H^-}(u\triangle v),\\
 a&=g_{H^-}(A_{\rm src}),\qquad
 b=g_{H^-}(A_{\rm src}\triangle u\triangle v),\\
 N&=a+tb,\qquad t=\tanh\beta_c\in(0,1).
 \end{split}
 \tag{TK2}
\]
Nonbridge deletion preserves the components and source feasibility, hence a,b>0 and gamma>0. The strict inequality gamma<1 holds in a finite graph with finite couplings. It also holds in the actual critical finite-deletion graph: at u the degree is at most six, and the finite-box conditional spin formula gives g(u triangle v)<=tanh(6 beta_c)<1 uniformly; this passes to the fixed-prefix free limit. No scale-uniform lower bound on a or gamma is used.

For two targets in the query component let
\[
 g=g_{H^-}(x\triangle y),\quad
 h=g_{H^-}(u\triangle v\triangle x\triangle y),\quad
 a_{xy}=g_{H^-}(A_{\rm src}\triangle x\triangle y),\quad
 b_{xy}=g_{H^-}(A_{\rm src}\triangle u\triangle v\triangle x\triangle y).
 \tag{TK3}
\]
The exact original and first-color-changed local probabilities, response ratio and weighted costs are
\[
 p=\frac{tb}{N},\quad
 q=\frac{tb_{xy}}{a_{xy}+tb_{xy}},\quad
 r=\frac{a_{xy}+tb_{xy}}N,\quad
 I_{xy}=r\,d_{\rm Ber}(q\Vert p),\quad J_{xy}=r|q-p|.
 \tag{TK4}
\]
They follow from the same single-edge parity recurrence used in IH/AD. For the actual finite-coupling nonbridge sector all four feasible source numerators are positive. The undivided identities below also admit nonnegative target numerators and the convention I=J=0 at zero target mass.

Targets in another component have both parity kernels equal, hence I=J=0; their ordinary covariance deletion is zero. A cross-component target pair has already ended its pre-separation observation and is not retained. Diagonal targets are included and have zero cost. These cases must not create a new normalization of the original target prior.

## 2. The arbitrary-source determinant and its nonnegative comparison

Two applications of finite GKS give
\[
 a\ge\gamma b,\qquad b\ge\gamma a.
 \tag{TK5}
\]
For the first, apply GKS to the even spin products with sources A_src triangle u triangle v and u triangle v; their product has source A_src. Interchanging A_src and A_src triangle u triangle v gives the second. Repeated vertices are already reduced in these identities. They pass through the fixed-source limits used by KS.

Consequently
\[
 A=\frac{a-\gamma b}{1-\gamma^2}\ge0,\qquad
 B=\frac{b-\gamma a}{1-\gamma^2}\ge0,\qquad
 a=A+B\gamma,\quad b=A\gamma+B.
 \tag{TK6}
\]
The nonnegative comparison target numerators and their actual residuals are
\[
 a^0_{xy}=Ag+Bh,\quad b^0_{xy}=Ah+Bg,\quad
 E_{xy}=a_{xy}-a^0_{xy},\quad F_{xy}=b_{xy}-b^0_{xy},\quad
 W_{xy}=aF_{xy}-bE_{xy}.
 \tag{TK7}
\]
No source projection is assumed to be exact in defining these quantities. Both residuals and W may be signed. Expansion gives
\[
 a b_{xy}-b a_{xy}=(A^2-B^2)(h-\gamma g)+W_{xy}.
 \tag{TK8}
\]
Indeed the comparison determinant is
\((A+B\gamma)(Ah+Bg)-(A\gamma+B)(Ag+Bh)\), whose cross terms cancel and whose remaining terms are exactly the first term in TK8.

The actual weighted parity change and ordinary two-point deletion drop satisfy
\[
 J_{xy}=\frac{t|a b_{xy}-b a_{xy}|}{N^2},\qquad
 \Delta_{xy}=G_H(x,y)-G_{H^-}(x,y)
             =\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
 \tag{TK9}
\]
For the first identity, multiply q-p by r before simplifying: r(q-p)=t b_xy/N-tb(a_xy+tb_xy)/N^2. The second follows by inserting the one-edge spin weight (1+t sigma_u sigma_v), and GKS makes its numerator nonnegative. Thus the zero-drop case remains an undivided equality.

Define
\[
 \Lambda=\frac{|A^2-B^2|(1+t\gamma)}
 {[A(1+t\gamma)+B(\gamma+t)]^2},\qquad
 J^0_{xy}=\Lambda\Delta_{xy},\qquad
 U_{xy}=[J_{xy}-J^0_{xy}]_+.
 \tag{TK10}
\]
Here J^0 is a nonnegative comparison budget, while U is the positive excess of the actual weighted parity change above that budget. They obey
\[
 0\le\Lambda\le t^{-2},\qquad
 0\le U_{xy}\le\frac{t|W_{xy}|}{N^2}.
 \tag{TK11}
\]
If A>=B, bound the numerator of Lambda by A^2(1+t gamma) and the denominator below by A^2(1+t gamma)^2; the result is at most one. If B>A, the ratio is at most (1+t gamma)/(gamma+t)^2<=t^{-2}, since t^2(1+t gamma)<=(gamma+t)^2 for gamma>=0 and 0<t<1. At A=B its numerator is zero; A,B cannot both vanish because a>0. TK8 and the triangle inequality give the bound on U. The positive excess U is sometimes smaller than the absolute W allowance and is retained explicitly.

If W=0 then J=J^0 and U=0. In weighted target coordinates the condition reads (E,tF)=(EN/a)(1-p,p). Thus a change parallel to the base parity probability leaves the weighted parity difference unchanged. Its scalar can have either sign, consistent with nonnegative actual target numerators. Equality of determinants is not an inequality between the actual and comparison KL: their target masses can differ. We make no such comparison.

## 3. An actual nonnegative KL split using a surviving detour

Let ell_e be the shortest actual alternate-path length in H-minus for the nonbridge e. It is finite. The cycle-toggle proof in [AD](ns-articulation-detour-information.md) puts the odds of each of p and q in
\([t^{\ell_e+1},t^{1-\ell_e}]\). Consequently
\[
 |\operatorname{logit}q-\operatorname{logit}p|
 \le2\ell_e b_t,\qquad b_t=\log(1/t).
 \tag{TK12}
\]
For interior Bernoulli probabilities,
\[
 d(q\Vert p)+d(p\Vert q)
 =(q-p)(\operatorname{logit}q-\operatorname{logit}p).
\]
Dropping the nonnegative reverse divergence proves
\[
 I_{xy}\le2\ell_e b_t J_{xy}.
 \tag{TK13}
\]
The detour must be a path in the actual graph after earlier queries and deletion of e. An ambient plaquette containing a previously deleted edge supplies no such bound.

For a finite deterministic D>=1 restrict to ell_e<=D and put a_D=2D b_t. Define actual, nonnegative pieces
\[
 I^{\rm del}_{xy}(D)=\min\{I_{xy},a_DJ^0_{xy}\},\qquad
 I^{\perp}_{xy}(D)=[I_{xy}-a_DJ^0_{xy}]_+.
 \tag{TK14}
\]
They split the **actual** KL cost exactly, and
\[
 \begin{split}
 I_{xy}&=I^{\rm del}_{xy}(D)+I^{\perp}_{xy}(D),\\
 0\le I^{\rm del}_{xy}(D)&\le a_Dt^{-2}\Delta_{xy},\\
 0\le I^{\perp}_{xy}(D)&\le a_DU_{xy}
                   \le a_D\frac{t|W_{xy}|}{N^2}.
 \end{split}
 \tag{TK15}
\]
The last line uses I<=a_D J and monotonicity of positive part: [I-a_D J^0]_+<=a_D[J-J^0]_+. It does not subtract infinite expectations, since the split is made at each finite local cost before any summation. At W=0 the entire actual I belongs to the paid piece. No anchor on a/b, equality of the two colors' sources, or cutoff on the late source response r/G_xy is used.

## 4. Payment in the unchanged original Gaussian law

For any predictable mask z_k(U,prefix) in [0,1], include only currently connected targets and nonbridge queries with ell_e<=D. It may contain an initial mark-sector indicator, MC's k<S indicator, and complements of other previously paid source certificates. Let
\[
 \mathcal C^{\rm del}_z(D)
 =E_P\sum_{k<T}\frac{z_k}{G_{xy}}I^{\rm del}_{xy,k}(D)
                  \mathbf1_{\{e_k\text{ nonbridge},\ \ell_{e_k}\le D\}}.
 \tag{TK16}
\]
The original target law in TK1 cancels G_xy, so, by Tonelli,
\[
 \mathcal C^{\rm del}_z(D)
 =\frac1V E_\mu\sum_{k<\tau}
   \sum_{x,y}w_xw_yz_k I^{\rm del}_{xy,k}(D)
       \mathbf1_{\{\text{retained nonbridge},\ \ell_{e_k}\le D\}}.
 \tag{TK17}
\]
Each target-dependent mask is kept inside the target sum. After applying TK15 it may be dropped because the ordinary covariance drops are nonnegative. Pairs already separated or in a different query component have zero such drop. The full ordinary target sum is therefore exactly the ordinary variance decrement Delta_k, and the original SP telescope yields
\[
 \boxed{\mathcal C^{\rm del}_z(D)\le
       2D b_t t^{-2}E_\mu\sum_{k<\tau}\frac{\Delta_k}{V}
       =2D b_t t^{-2}l_R\le2D b_t t^{-2}\delta_R.}
 \tag{TK18}
\]
This is a paid part of the actual first-color information for arbitrary feasible sources. The source-free or matching tests used in P28/MC are not prerequisites.

Define the transverse actual subcost by replacing I-del with I-perp in TK16. With the same mask it satisfies
\[
 \mathcal C^{\perp}_z(D)
 \le\frac{2D b_t}{V}E_\mu\sum_{k<\tau}
 \sum_{x,y}w_xw_yz_k U_{xy,k}
      \mathbf1_{\{\text{retained nonbridge},\ \ell_{e_k}\le D\}},
 \tag{TK19}
\]
and U may further be bounded by t|W|/N^2. That last occupation sum is not known to be finite or small. The finite total ordinary deletion loss alone cannot pay it. All inequalities are valid as nonnegative extended inequalities.

After the fixed-R law and its actual positive delta_R have been constructed, choose D_R=ceil(1/delta_R). Then
\[
 \mathcal C^{\rm del}_z(D_R)
 \le2b_t t^{-2}(1+\delta_R)=O_t(1).
 \tag{TK20}
\]
More generally D_R=ceil(J_R^alpha/delta_R), J_R=log(1/delta_R), for fixed 0<=alpha<1 gives O_t(J_R^alpha)=o(J_R) along a collapse branch. These are actual NS detour cutoffs; no growing outer-box requirement or plane-patch L(R) is inserted. No H hypothesis is needed for TK18–20.

## 5. A second coefficient and the intersection of the two tails

The same actual local information also has a coefficient that uses only its original parity probability. Convexity on either side of p, together with the endpoint values of Bernoulli KL, gives
\[
 d(q\Vert p)\le C(p)|q-p|,\qquad
 C(p)=\max\left\{\frac{\log(1/p)}{1-p},
                 \frac{\log(1/(1-p))}{p}\right\}.
 \tag{TK21}
\]
On q>=p use the chord from (p,0) to (1,log(1/p)); on q<=p use the chord to (0,log(1/(1-p))). Both directions and their endpoints are included. If v=min(p,1-p), then
\[
 C(p)=\frac{\log(1/v)}{1-v}\le2\log(1/v).
 \tag{TK22}
\]
To verify the equality, the function f(s)=log(1/s)/(1-s) decreases on (0,1). Its derivative has numerator 1-1/s-log s<=0, so the larger of f(p),f(1-p) is f(v). The last inequality uses v<=1/2. No lower bound on the changed probability q is needed for this chord argument.

Define a query coefficient independent of the target pair by
\[
 \alpha_k=\min\{2\ell_{e_k}b_t,\ C(p_k)\}
 \quad\hbox{on actual nonbridge queries}.
 \tag{TK23}
\]
It is a finite function of the original graph/source prefix. Both bounds proved above give I_xy<=alpha_k J_xy simultaneously. Define, now on every retained nonbridge,
\[
 I^{\rm del,\alpha}_{xy}=\min(I_{xy},\alpha_k J^0_{xy}),\qquad
 I^{\perp,\alpha}_{xy}=[I_{xy}-\alpha_kJ^0_{xy}]_+.
 \tag{TK24}
\]
Exactly as for TK15, I is the sum of these nonnegative actual pieces, the first is at most alpha_k t^{-2}Delta_xy, and the second is at most alpha_k U_xy<=alpha_k t|W|/N^2. The earlier D-specific split remains valid; TK24 is a separate, generally sharper choice rather than an assertion that the two splits coincide.

For any of the original predictable masks z and any deterministic K>0, the same target cancellation and ordinary telescope prove
\[
 \mathcal C^{\rm del,\alpha}_{z,\le K}
 \le Kt^{-2}l_R\le Kt^{-2}\delta_R.
 \tag{TK25}
\]
There is no detour restriction in this sum beyond alpha_k<=K. On the complementary coefficient tail,
\[
 \alpha_k>K\quad\Longrightarrow\quad
 \ell_{e_k}>\frac{K}{2b_t}\quad\hbox{and}\quad
 \min(p_k,1-p_k)<e^{-K/2}.
 \tag{TK26}
\]
The first implication follows from the minimum in TK23. For the second, C(p)>K and TK22 force log(1/v)>K/2. It is therefore an intersection of long-detour and extreme-original-parity conditions, not their union. No bound on the mass or information of this intersection is claimed.

For the same fixed-R choice D_R=ceil(1/delta_R), let
\[
 K_R=2b_tD_R+2.
 \tag{TK27}
\]
All detours of length at most D_R belong to alpha<=K_R. More generally all queries with min(p,1-p)>=exp(-K_R/2) do, even when their detours are arbitrarily long. The added constant two makes this latter threshold at most e^{-1}<1/2. The paid bound is
\[
 \mathcal C^{\rm del,\alpha}_{z,\le K_R}
 \le t^{-2}[2b_t(1+\delta_R)+2\delta_R]=O_t(1).
 \tag{TK28}
\]
These statements again do not use IP-H. Replacing D_R by ceil(J_R^alpha/delta_R), with fixed alpha in [0,1), gives o(J_R) instead. The symbol alpha in that deterministic exponent is unrelated to the query coefficient alpha_k in TK23.

## 6. An exact two-vertex source interface

The following gives a concrete sufficient configuration for E=F=W=0. Work first in a finite graph at the actual nonbridge prefix. Let B_root be a set containing u,v,x,y. All edges of H-minus from B_root to its complement must meet B_root at u or v. Assume that A_src has no vertex in B_root other than possibly u or v. Thus every actual source off the queried endpoints lies outside this query region, with a two-vertex interface at the endpoints themselves. This is a property of the actual remaining graph; no extra edge is deleted and no spin law is changed. Connectedness of the induced root after deleting e is not needed.

Condition on all spins in B_root. By the finite Gibbs weight, the conditional distribution of the remaining spins depends on the root spins only through sigma_u,sigma_v. The source product has no other root factors. Consequently
\[
 E[\sigma_{A_{\rm src}}\mid\sigma_{B_{\rm root}}]
       =f(\sigma_u,\sigma_v).
 \tag{TK29}
\]
The total source is even. Global spin flip in the conditional exterior, including its prescribed two boundary values, therefore gives f(-s,-t)=f(s,t). An even function of two signs has the form
\[
 f(\sigma_u,\sigma_v)=\widetilde A+
                           \widetilde B\sigma_u\sigma_v.
 \tag{TK30}
\]
This elementary two-dimensional expansion needs no conditional GKS inequality. Taking expectations with and without sigma_u sigma_v gives a=Atilde+Btilde gamma and b=Atilde gamma+Btilde. Since gamma<1, their unique solution is exactly Atilde=A and Btilde=B from TK6. In particular their nonnegativity follows from the unconditional GKS argument already given, not from a claim that the conditional source product is pointwise nonnegative.

Both sigma_x sigma_y and sigma_u sigma_v sigma_x sigma_y are measurable from the root spins, including all repeated-label cases. Conditional expectation in TK29–30 gives
\[
 a_{xy}=Ag+Bh,\qquad b_{xy}=Ah+Bg.
 \tag{TK31}
\]
Thus E=F=W=0. TK15 or TK24 pays the entire actual information on this interface whenever its respective coefficient is retained. The source cardinality outside the region is unrestricted. Sources in unrelated components merely enter the conditional expectation through their independent scalar factors, with their inherited even-component feasibility.

For clarity, sources at u or v are already included in sigma_A_src in TK29. They are not copied into both the root and exterior. The parity argument uses the complete source product, so one source at u paired with an exterior source is included, as are neither or both queried endpoint sources. An arbitrary different two-vertex separator does not give TK31: its spin product would generally differ from sigma_u sigma_v. The interface must be exactly at the queried endpoints for this conclusion.

The criterion is measurable at a prefix. In a connected locally finite query component, removing u,v leaves finitely many components, since every remaining component has a neighbor in {u,v}. Any set with boundary restricted to these vertices is a union of some of those components and {u,v}; there are finitely many choices for the fixed queried pair. The yes/no event that one choice contains the targets and no other first source is therefore predictable. It is counted once irrespective of multiple possible choices. Allowing B_root to be the whole query component includes the actual source-empty and source-uv cases, with other components factored out as above.

For an actual critical prefix, apply the finite argument in free outer boxes containing the fixed source and target labels and deleted edges. Intersect a fixed admissible root set with the box. Its interface property is preserved; temporary disconnected pieces do not affect the conditional-spin argument. Its scalar coefficients are determined by the actual a_Lambda,b_Lambda,gamma_Lambda, which converge to a,b,gamma with 1-gamma^2>0. The target correlations also converge by the existing KS fixed-prefix passage. Hence TK31 passes for that fixed actual certificate. Only afterwards is the certificate predicate defined on the actual limiting law. No convergence of an existential-certificate indicator is assumed.

## 7. Combination with the unchanged MC observation

Fix M=2 in MC, an initial four-mark sector A0, and a finite D>=1. The notation A0 here denotes the initial sector, not the coefficient A in TK6 or the residual source A_src. Let P_old be MC's once-counted union of its matched and VQ vacuum-side queries with ell_e<=D before the same stop S. Its cost has the already proved upper bound
\[
 \mathcal C'_{A0,\rm old}(D)
 \le B_{\rm MC}(D)\delta_R,\qquad
 B_{\rm MC}(D)=8\sqrt2+(2\sqrt2+1)\log(1+t^{-D-1}).
 \tag{TK32}
\]
Choose K>=2Db_t. On all other retained nonbridge queries with alpha_k<=K, apply the exact split TK24. Keep the coefficient tail alpha_k>K as an undivided actual cost. The four nonnegative pieces therefore give the exact extended decomposition
\[
 \mathcal C'_{A0}
 =\mathcal C'_{A0,\rm old}(D)
  +\mathcal C^{\rm del,\alpha}_{A0,\rm new}(D,K)
  +\mathcal C^{\perp,\alpha}_{A0,\rm new}(D,K)
  +\mathcal C'_{A0,\rm tail}(K).
 \tag{TK33}
\]
The new mask excludes P_old, so this is not a duplicate payment for the same actual query cost. There is no overlap between P_old and the coefficient tail because ell<=D implies alpha<=K. All retained nonseparating bridges have zero information and require no fifth term. The new deletion-paid piece is bounded by Kt^{-2}delta_R, while
\[
 \mathcal C^{\perp,\alpha}_{A0,\rm new}(D,K)
 \le \frac1V E_\mu\sum_{k<\tau}\sum_{x,y}w_xw_y
          z^{\rm new}_{k}(U)\,\alpha_k U_{xy,k}
 \tag{TK34}
\]
with the exact actual new mask from TK33. Neither this mean nor the coefficient-tail cost is upper-bounded in this manuscript. On any zero-W query selected by the new mask, including TK29's endpoint-interface configuration, the transverse actual piece is zero and its whole information has been paid.

On precisely MC's original IP-H small-deficit family, let m'_A0 be its retained successful source mass and suppose the original initial response sector has mass at least eta_0>0. MC gives C'_A0>=m'_A0 J_R-O_{p,eta_0}(1). Use D_R=ceil(1/delta_R) and K_R from TK27 in TK33. The two paid pieces are finite and O_t(1), so
\[
 \boxed{\mathcal C^{\perp,\alpha}_{A0,\rm new}(D_R,K_R)
          +\mathcal C'_{A0,\rm tail}(K_R)
       \ge m'_{A0}J_R-O_{p,\eta_0,t}(1).}
 \tag{TK35}
\]
This lower bound is also valid when the left side is infinite; only finite paid constants are subtracted. The tail in TK35 consists of queries satisfying both conditions in TK26. The transverse part is the actual positive residual KL, dominated by TK34, rather than a renamed claim of an already controlled source projection. A sublogarithmic upper bound for both terms would be new input contradicting that collapse branch, not a consequence of their definitions.

The MC stop, retained first-source mass, original four-mark Lp estimate and success event are unchanged. No information claim is transferred from the peer's normalized changed law by confusing it with MC's retained-success law. The old uncensored KL beyond S remains outside this deduction and may be large or infinite.

## 8. Critical passage, exact sources and authorship

The local algebra, the two Bernoulli inequalities and the endpoint-interface argument were proved above on finite ferromagnets. For the actual critical cubic state at each fixed tuple and finite deleted prefix, KS supplies feasible positive source correlators and their free limits; the uniform finite-energy gamma<1 bound in Section 1 keeps TK6 nonsingular. An actual alternate path is finite and eventually contained in the outer boxes. Its shortest length is then stable: a subgraph has no shorter path, and eventually contains a shortest actual one.

We form all coefficients, masks, minima and strict cutoff tests directly on the constructed actual critical prefix law. No weak-limit passage through an indicator, a logarithmically unbounded entropy or a stopping-time expectation is used. Each fixed-prefix target sum is finite, since the original Gaussian weights are summable and a,N are fixed strictly positive numbers there. Constants may depend on the prefix. Gaussian source mixing at fixed R, subsequent query sums and every mask restriction use nonnegative sums; the only accumulated paid quantity is the original SP ordinary deletion telescope. We assume neither a finite mean lifetime nor a uniform lower source-normalizer bound. The remaining transverse occupation may be infinite.

The source measurements and ordinary model are the exact own-unit IH, AD, SP and KS manuscripts. The shorter observation, mass retention, H-family entropy premise and old paid union are exactly MC, published in content commit `79e3bb3b82b0909a79f5f83135f84f4e3f225b27` with receipt `906812314bd65c6f0d025415d69c142402224b29`. Their source-reading histories and critical/current ancestry retain their declared limitations. No O1/O2/O4/O5 premise is supplied by these source-cost arguments.

The finite determinant interface TK5–11 and the zero-W idea were independently developed in Ising 3.3.4, `work/transverse-nonbridge-payment-batch23.md`, fixed at commit `866213b0def489375cd4629b9ca86cc06700ee44`, Git blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9` (18,649 bytes /277 LF). Root fetched the immutable file through the GitHub connector, checked its blob against the exact local archive, read its complete body, and independently reconstructed the finite GKS/determinant calculation above. Its two-sided secant proof is likewise read and reproduced in TK21–22. The archive is `../input/peer-audits/p30-peer334-transverse-source.md.txt` in the proposed own-unit adoption; the live peer file remains untouched.

Only this explicit finite algebra and secant interface is used from the peer manuscript. Its P/N stopped-law ancestry, full-history variation argument, likelihood-band exit report and their reviews are not adopted as black boxes. Our original probability/density and fixed-critical passage are supplied by the already proved own IH/KS/SP/MC constructions, and the above proofs specify every elementary new step. The peer's Q is N1/c; our I/G original-P integral is c times that unconditioned normalized changed-history cost, and MC's retained-success Q' is a different probability. We do not copy a peer Q inequality across these normalizations. Reading the entire peer body does not mean that all its ancestral papers or linked proofs were freshly reviewed.

Root authors the present actual KL min/positive-part transfer, detour/parity combined coefficient, tail-intersection localization, endpoint two-vertex conditional-spin proof, and combination with the unchanged MC observation. p26_native independently read the same peer body and provided an explicit min/positive-part split suggestion with the original-law normalization and no-infinite-subtraction checks; this is a mathematical contribution, not independent review. The peer determinant and secant derivations retain their authors' credit. Root's reused own-source reading includes complete prior IH/AD/KS and MC, SP's earlier complete reading with a fresh P28 loss-section check, and the exact frozen P28 inputs as previously recorded. No fresh whole primary-paper audit is claimed.

No mathematical program, simulation, graph enumeration or numerical certificate was used. This complete written argument requires independent nonauthor review before adoption; source-intake verification alone is not that review. The new nonnegative pieces do not prove a total successful-information upper bound or a fixed positive fourth-defect amplitude. All original O1–O5 remain open.

