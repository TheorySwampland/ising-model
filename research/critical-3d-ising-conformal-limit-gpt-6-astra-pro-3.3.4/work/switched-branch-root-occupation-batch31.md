# Switched branch-root kernels and a bounded unsigned-amplitude interface

2026-10-09 UTC. Ising 3.3.4. Author: audit_scale. New successor to BAC, requiring complete separate nonauthor review. BAC's main, both source ledgers, reversible provenance record and complete review remain immutable.

This manuscript identifies BAC's biased **total-current root** kernel as a genuine switched-source current law. It proves an exact factorization of the original hit correlation, and gives a finite physical path calibration which excludes a direct transfer of an unconditioned vacuum/FK domination through that bias. Separately, the full unsigned root amplitude, divided by the original response, is a bounded cost. This permits a precise extension of the existing CP/CO discounted occupation estimate to that amplitude and to BAC's actual joint-weak remainder. The origin weight and core discount remain. No undiscounted upper bound for that remainder is proved.

All finite identities retain physical repeated labels. The critical conclusions concern the actual fixed-coupling cubic law, the original synchronous NS policy and original full Gaussian at each fixed real width. They do not introduce a new source-pair exploration or use a modified initial source prior as the original law.

## 1. A switching identity with a test of the total current

Let H be a finite connected free zero-field ferromagnet with finite positive couplings. Denote its normalized spin correlations by g_H(A), with even source sets and symmetric difference. Let \(\mathbb P_H^{A,B}\) be the pair of independent integer currents with these boundaries. Write \(n=n_1+n_2\), and let \(F_A(n)\) mean that each total-support component, including isolated vertices, contains an even number of A-sites.

SFN's labelled-edge switching argument permits any nonnegative function \(\Phi(n)\) of the total integer current:
\[
 g_H(A)g_H(A\triangle T)\,
 E_H^{A,A\triangle T}\Phi(n)
 =
 g_H(T)\,
 E_H^{T,0}\!\left[\Phi(n)1_{F_A(n)}\right].
 \tag{BK1}
\]
To verify the test-function extension, fix n of boundary T and replace each edge by its \(n_e\) labelled units. A first-color assignment of boundary A has the same number of admissible labelled subsets as an empty first-color assignment whenever \(F_A(n)\) holds, and none otherwise. Multiplication by \(\Phi(n)\) does not change this count. Summing the factorial edge weights gives BK1. This is the existing SFN switching mechanism with its invariant test retained, not a new general switching lemma.

In particular the **law of the total integer current** under \(\mathbb P_H^{A,A\triangle T}\) equals its law under \(\mathbb P_H^{T,0}\) conditioned on \(F_A\). This statement never equates two-color labelled data whose first-color boundaries differ. The conditioning probability is
\[
 m(A,T)=\frac{g_H(A)g_H(A\triangle T)}{g_H(T)}>0.
 \tag{BK2}
\]
The convention includes T empty and all source coincidences. In disconnected finite approximations, use the undivided BK1 until all needed finite source paths are present.

## 2. BAC's branch bias is a switched-source root law

Use exactly one of BAC's actual connected branches H at root z. Its off-core residual source is \(S_z\), \(p_z=|S_z|\pmod2\), and
\[
 A=S_z\triangle p_z\{z\},\qquad q=g_H(A).
\]
There is at most one physical off-core target x in this branch. Its auxiliary total source is \(T=\varnothing\), or \(T=z\triangle x\). Let K be the complete total-support component of z under \(\mathbb P_H^{T,0}\). In the second case it also contains x. All auxiliary sources have therefore been exposed.

Let \(\zeta\) record K and the **total integer multiplicity** on all incident edges, with zero crossing counts. It is the projection of BAC's two-color complete root datum. Put
\[
 f(K)=g_{H\setminus K}(S_z\setminus K).
\]
Given the complete two-color root datum, the exterior law is double vacuum by BAC's exact factorial factorization. Conditional exterior feasibility has probability \(f(K)^2\). Its occurrence also forces the captured source count to be even, because A is even and the exterior is then feasible. Thus the root component requires no extra unrecorded feasibility indicator. Averaging over the color allocations of the exposed datum gives
\[
 E_H^{T,0}[1_{F_A}\mid\zeta]=f(K)^2.
 \tag{BK3}
\]
This conditional expectation concerns the prescribed auxiliary currents only, not the actual two NS currents.

The normalizer in BK2 is \(q^2\) in a target-free branch, and \(q q'/v\) in a target-bearing branch, where \(q'=g_H(A\triangle zx)\) and \(v=G_H(z,x)\). Applying BK1 to functions of \(\zeta\), then BK3, proves
\[
 \boxed{\quad
 \operatorname{Law}^{A,A\triangle T}(\zeta)
 =
 \frac{f(K)^2}{m(A,T)}\,
 \operatorname{Law}^{T,0}(\zeta).
 \quad}
 \tag{BK4}
\]
The right side is precisely the total-current projection of BAC's normalized biased branch kernel. In its earlier notation \(m=q^2\theta\), with \(\theta=1\) or \(R_x/v_x\). For multiple exposed branches, the corresponding total-current kernels remain a product at a fixed core datum.

One may use BK4 for topology, hit sets, total multiplicities and any cutoff depending on them. One may not use it for the first-color parity, first-color multiplicities, or a function which distinguishes the two color allocations. Those remain governed by the original BAC kernel or by a separately specified switching coupling. In particular this identity does not preserve the second color as vacuum: in the target-free case both switched sources are A.

## 3. The actual and projected hit correlations have an exact product

Retain BAC's actual predeletion decomposition C into a core B containing the queried edge and finitely many one-vertex branches. For different-fiber targets, work on positive full root-amplitude data. Denote the core root union by \(U_B\), each exposed branch root component by \(K_z\), the full root union by \(U_C\), and the original residual first source by S.

BAC8 says that on these data
\[
 |S_z\cap K_z|\equiv p_z\pmod2 .
\]
For each exposed branch define its even actually hit source
\[
 A_z^{\rm hit}=(S_z\cap K_z)\triangle p_z\{z\},\qquad
 \beta_z=g_{H_z}(A_z^{\rm hit})\in(0,1].
\]
The original hit set \(W_C=S\cap U_C\), projected by the genuine one-vertex parity rule, gives precisely \(S_B\cap U_B\). Indeed an exposed root z receives the original core charge plus \(p_z\), while a root outside \(U_B\) receives no hit charge. The ordinary spin factorization on C consequently gives
\[
 \boxed{\quad
 \chi_C=g_C(W_C)
 =g_B(S_B\cap U_B)\prod_{z\in U_B}\beta_z
 =\chi_B\prod_{z\in U_B}\beta_z
 \le\chi_B .
 \quad}
 \tag{BK5}
\]
This is only asserted on positive amplitude data, where the parities above hold. On zero-amplitude data it need not be used. The factors are correlations on the actual **predeletion** pieces; deleting the root clusters first would define a different quantity.

It follows that if \(0<\kappa\le\varepsilon\le1\), the two weak filters in BAC21 simplify without discarding either condition:
\[
 1_{\{\chi_C<\varepsilon,\ \chi_B<\kappa\}}
 =1_{\{\chi_B<\kappa\}}
 \quad\hbox{on the amplitude support}.
\]
BAC13 therefore yields the exact local identity
\[
 \boxed{\quad
 \int 1_{\{\chi_C<\varepsilon,\chi_B<\kappa\}}\,d\Lambda_C
 =R_{xy}\int1_{\{\chi_B<\kappa\}}\,d\Lambda_B .
 \quad}
 \tag{BK6}
\]
For \(\varepsilon<\kappa\), the full expression is instead
\[
 R_{xy}\int1_{\{\chi_B<\kappa\}}
 \Pr_{\rm switched\ branches}
 \left\{\prod_{z\in U_B}\beta_z<\varepsilon/\chi_B
                  \,\middle|\,\zeta_B\right\}
 d\Lambda_B(\zeta_B).
 \tag{BK7}
\]
The probability in BK7 uses BK4's independent branch total-root laws at that core datum. It retains the actual target routing factor and physical target weights. It is not an unconditioned vacuum probability.

BK5–7 can be applied successively through a finite genuine block-tree decomposition, whenever every erasure has the one-vertex form in BAC. Source projection and target routing compose, as is seen by integrating the actual branch spins in either order. No maximal infinite block tree, frequency of available pieces, or bound on the final core hit correlation follows. BK6 is an exact simplification of the remaining object, not a new upper payment.

## 4. A physical path excludes an unconditioned FK transfer

Take a finite branch which is a simple path
\[
 z=v_0,v_1,\ldots,v_L=b,\qquad L\ge1,
\]
with the same coupling J on every edge and \(t=\tanh J\). It carries no off-core target and has residual off-core source \(S_z=\{b\}\). Thus \(A=\{z,b\}\), \(q=t^L\), and its original auxiliary law is double vacuum.

On a tree a vacuum current has even multiplicity on each edge. Its edge counts are independent, with probability \(1/\cosh J\) of zero. For two independent vacuum currents the total support therefore has independent edge-occupation probability
\[
 1-\cosh(J)^{-2}=t^2.
\]
If K fails to reach b, the exterior contains the single source b and \(f(K)=0\). If K contains b, it contains the whole path and \(f(K)=1\). Hence
\[
 \Pr^{0,0}(b\in K)=t^{2L},\qquad
 \frac{f(K)^2}{q^2}
 =\frac{1_{\{b\in K\}}}{t^{2L}}.
 \tag{BK8}
\]
The BAC-biased root kernel puts probability one on reaching b. BK4 identifies it with the root-total law of two independent currents each sourced at z,b; both have odd multiplicity on every path edge, in agreement with that conclusion.

The original free FK law on the same path has independent edge-occupation probability t. This follows either from the \(q=2\) tree weights with \(p=2t/(1+t)\), or from the ordinary spin connection identity \(G_H(z,b)=t^L\). Therefore
\[
 \boxed{\quad
 \Pr_{\rm BAC\ biased}(z\leftrightarrow b)=1
 >t^L=\phi_H(z\leftrightarrow b).
 \quad}
 \tag{BK9}
\]
Moreover no constant independent of L can compare these event probabilities by multiplying the right side. Even the square-weighting of the source has changed the event law, not merely its root location.

This exactly disproves the proposed **branch-kernel** exchange which replaces BAC's source-biased root sample by an unconditioned original free FK sample, or by the original double-vacuum root sample, while retaining their claimed upper probabilities. CP/KR/CO do not make that exchange: their killed reference has a different initial density, original history, live-prefix weights and retained second vacuum, and the path calculation does not contradict them.

The example is a finite genuine ferromagnet at any fixed \(t\), including the numerical critical cubic coupling. A path can be a one-vertex piece of a finitely edge-deleted cubic graph. No claim is made that the specified piece, sources and mark positions occur with a uniform probability under the actual NS law, or satisfy its macroscopic RA flags. This is not a counterexample to an original full-Gaussian averaged bound, a retained critical-sector estimate, or a carefully source-biased FK comparison. The original \(\mu\) weights have not been canceled by this local calibration.

## 5. The full unsigned amplitude is a bounded response cost

There is a different valid way to connect positive amplitudes to occupation estimates. In Sections 5–7 use the homogeneous finite coupling J and t=tanh J of the original NS experiment. At an actual nonbridge query \(e=uv\), write \(D=C-e\) and
\[
 a=g_D(S),\quad b=g_D(S\triangle uv),\quad
 a'=g_D(S\triangle xy),\quad
 b'=g_D(S\triangle uv\triangle xy),
\]
\[
 N=a+tb,\quad N'=a'+tb',\quad
 p=tb/N,\quad q=tb'/N',\quad r=N'/N.
 \tag{BK10}
\]
All four correlations are positive for targets in this connected component. Let \(T=uv\triangle xy\), \(h=g_D(T)\), and let E be the auxiliary total-support separation \(u\not\leftrightarrow v\). Its two complete root clusters contain all formal roots on E as in DRC, including physical repetitions. Write \(U=C_u\cup C_v\), \(f=g_{D\setminus U}(S\setminus U)\).

Under the base auxiliary law \(\mathbb P_D^{T,0}\), the positive and negative root-sign sectors are
\[
 E_+=E\cap\{|S\cap C_u|\ {\rm even}\},\qquad
 E_-=E\cap\{|S\cap C_u|\ {\rm odd}\}.
\]
On nonzero f, total hit parity is even. Conditional exterior feasibility gives
\[
 E[1_{F_S}\mid\hbox{complete roots}]=1_{E_+}f^2,\quad
 E[1_{F_{S\triangle uv}}\mid\hbox{complete roots}]
     =1_{E_-}f^2
\]
after restriction to E. Toggling uv changes precisely the two root parities, not the exterior source. Apply BK1 with the additional test of E and any function of the total-root datum. The two nonnegative amplitude measures then satisfy, on that projected datum space,
\[
 \begin{split}
 d\Lambda_+&=\frac{t ab'}{N^2}
          1_E\,d\operatorname{Law}_D^{S,S\triangle T},\\
 d\Lambda_-&=\frac{t ba'}{N^2}
          1_E\,d\operatorname{Law}_D^{S\triangle uv,S\triangle xy},
 \qquad \Lambda=\Lambda_++\Lambda_- .
 \end{split}
 \tag{BK11}
\]
Their signed difference recovers DRC's minor. The equality is again on total-root data, not on unchanged individual color allocations.

For every total-root filter \(0\le F\le1\), put
\[
 \mathcal A_F=\int F\,d\Lambda,\qquad
 b_F=\mathcal A_F/r.
\]
Formula BK11 gives the exact normalization
\[
 \boxed{\quad
 b_F=(1-p)q\,E_D^{S,S\triangle T}[1_EF]
      +p(1-q)\,E_D^{S\triangle uv,S\triangle xy}[1_EF],
 \quad 0\le b_F\le p+q-2pq\le1 .
 \quad}
 \tag{BK12}
\]
The expression uses the actual local source and target, not a restarted exploration from the switched sources. These two probabilities are auxiliary nodewise quantities on the already reached D. Their values become a predictable function of the original marked prefix after the auxiliary expectation is taken.

For F=1 one has \(|q-p|\le b_1\). Equality is not asserted: the two root signs can cancel. Thus a bound previously proved specifically for \(|q-p|\) cannot simply be renamed a bound for \(b_F\). BK12 is the extra bounded-cost input, while the source-square input is proved separately below. A repeated target \(x=y\) makes E empty. Other coincidences are already accounted for by symmetric difference and DRC's formal-root allocation. Outside-component and same-fiber zero cases are assigned zero; allowed bridges have no counted nonbridge amplitude.

BK11 is a direct consequence of the previously credited switching and DRC root exposure. Its use here is to normalize the **unsigned** cost. Root notified this author that native is separately developing a sourced-pair pivotal/history representation; no formula from that work has been received or used, and no priority claim over that parallel development is made.

## 6. Exact original-law transfer and the target-retaining core

Let \(\mu,P,Q,V,c,l\) be exactly BAC/DRC's original laws and normalizations. P appends an independent target with prior \(w_xw_yG_0(x,y)/V\) to \(\mu\); Q is the proper shifted first-current law on the common record tree, with prefix density \(r/[cG_0(x,y)]\). Both run the original nominal policy and stop normally or before a target-separating query.

For an actual prefix mask and total-root filter, their nonnegative transfer is
\[
 \boxed{\quad
 \frac1V E_\mu\sum_k\sum_{x,y}w_xw_y\,\mathcal A_{F,k}^{xy}
 =c E_Q\sum_k b_{F,k}.
 \quad}
 \tag{BK13}
\]
All time and target masks are included on both sides. The identity follows first through finite sums and then by Tonelli; it assumes neither finite expected lifetime nor prior finiteness of the unsigned total. In particular BAC21's exact Y equals this expression for its two weak-hit filters and original mask. Any extra original predictable restriction remains inside the sum.

For an occupation comparison now choose a **separate** consistent target-retaining core \(\mathcal B_k\) as in CP. It may depend on x,y, contains their physical sites, starts with \(\mathcal B_0=G\), and keeps the same graph on exterior queries. It is not silently identified with BAC's target-blind routed core B.

At a counted internal nonbridge, BAC's local factorization applies target by target to this decomposition. Its derivation requires no target blindness at one fixed node. Since both targets are in \(\mathcal B_k\), every exterior branch is target free, \(R_{xy}=v_{xy}=1\), and the full positive amplitude has the same mass as the core amplitude. Writing
\[
 s_k=g_{\mathcal B_k}(A_k)
\]
for CP's projected source, and using \(0\le f_{\mathcal B}^2\le1\) in the definition of its root amplitude, gives
\[
 s_k^2\mathcal A_{F,k}
 \le s_k^2\Lambda_{\mathcal B,k}(1)
 \le J_{{\rm vac},k}
 \le\Delta_{xy,k}.
 \tag{BK14}
\]
An exterior query puts both targets in the same attachment fiber relative to its query piece. Its auxiliary current connects u to v there, so E is empty and its **unsigned** amplitude is zero, not just its signed variation. The same is true for a query in a different component. Thus only internal nonbridges need be counted.

Apply BK13 before removing any target-dependent choice or stopping condition, then majorize by the original ordinary covariance loss:
\[
 \boxed{\quad E_Q\sum_{k<T}s_k^2b_{F,k}\le l/c\le\delta/c.\quad}
 \tag{BK15}
\]
This source-square positive-amplitude bound is different from CP13's TV statement, even though its right side is the same. It follows from root feasibility before cancellation. The estimate does not require a lower bound for the branch source factors, and no target-independent replacement pair measure is created.

## 7. The legitimate CO extension retains its discount

Impose CO's certified-root erasure rule on \(\mathcal B_k\), with its exact original exterior kernels, historical internal-positive-edge certificate and post-answer common erasure killing. Let \(C_k^{\mathcal B}\), \(L'_k\), \(Z_k\) be CP/CO's actual potentials, so
\[
 \frac{e^{-C_k^{\mathcal B}}}{s_k}=Z_kL'_k,\qquad
 E_Q\sum_{k<T}I_kL'_kw(z_k)\le2\Delta W.
\]
Here \(\Delta\) is the maximum graph degree and W is the original source sum. The internal occupation theorem includes a possible killing-query origin. It is used exactly with its stated core rule, not by pushing its FK sample through BK4.

On any original counted pre-query sector \(Z_k<M\), BK12 implies
\[
 E_Q\sum_{k<\sigma}
 \frac{w(z_k)e^{-C_k^{\mathcal B}}}{s_k}\,b_{F,k}
 \le2\Delta MW .
\]
Hölder on the nonnegative time-labelled measure \(b_{F,k}\,dQ\), together with BK15, proves
\[
 \boxed{\quad
 E_Q\sum_{k<\sigma}
 (w(z_k)e^{-C_k^{\mathcal B}})^{2/3}b_{F,k}
 \le(l/c)^{1/3}(2\Delta MW)^{2/3}.
 \quad}
 \tag{BK16}
\]
Every restriction from BAC's original RA mask, including macro marks, covariance retention, prospective clock and the complete last allowed answer, may remain. No new prospective post-deletion covariance guard is needed for BK16. A target-separating answer remains excluded by the original common stop, as before.

In original \(\mu\) notation, the left side multiplied by c is exactly the discounted version of BAC21's Y when F is its actual joint-weak root filter. Thus
\[
 \mathfrak Y^{\,{\rm disc}}_{\varepsilon,\kappa,z}
 \le c^{2/3}l^{1/3}(2\Delta MW)^{2/3}.
 \tag{BK17}
\]
The discount uses the explicitly chosen CP/CO core \(\mathcal B\), even if the weak filter uses another valid BAC core B. Both are functions of the same original marked prefix, and the auxiliary filter remains nodewise averaged as in BK12.

The proof works first through bounded horizons. Its two bounds are nonnegative, so increasing the horizon requires no assumption about the original unweighted cost mass. CO11 similarly gives an internal-late-clock version of BK16 by replacing \(2\Delta W\) with its original minimum against the proved late-clock tail. No new tail rate or root moment is being claimed.

There is still **no** undiscounted payment:
\[
 \mathfrak Y_{\varepsilon,\kappa,z}
 =c E_Q\sum_{k<\sigma} b_{F,k},\qquad
 \frac1{L'_k}=Z_ke^{C_k^{\mathcal B}}s_k .
 \tag{BK18}
\]
The weight \((w_R(z_k)e^{-C_k^{\mathcal B}})^{2/3}\) in BK16 can be small. The existing actual-cubic bound \(C^{\mathcal B}\ge\kappa_*n_{\mathcal B}\) is a lower bound on the compensator, not the upper moment that would remove it. The source-scale factor is still of order \(\delta_R^{1/3}R^2\). BK16 does not imply a vanishing original Y under a general same-H collapse. Replacing it with a deterministic core cutoff would merely reintroduce an unproved inverse-discount occupation estimate; no such cutoff is advertised here as progress.

## 8. Actual critical current laws and limit order

For BK1–12 first fix a feasible finite actual NS prefix, its physical targets and its finite one-vertex decomposition. DRC/BAC construct the necessary auxiliary free-current laws on its actual deleted component and pieces. Fixed finite source connections and nonbridge alternate paths have finite witnesses. Restriction to increasing genuine free boxes gives the correlation and finite-cylinder limits, with positive divided normalizers once those paths are present.

The switched branch laws in BK4 also exist through those genuine free limits. For each fixed pair of finite sources, their parity laws are obtained from the corresponding vacuum parity by toggling chosen finite joining paths with a positive bounded finite-coordinate density. Conditional parity-to-integer kernels change only the finitely toggled edges in this comparison. BAC/DRC already give finite total-support components for the vacuum piece laws, inherited from the full actual double-vacuum law after a fixed finite deletion. A finite source tilt and finitely many altered edges preserve this property: only finitely many finite components can be joined.

Consequently the complete finite root data with their total integer labels form a countable state space of full limiting mass under both sides of BK4 and BK11. Every fixed atom is a finite cylinder specifying its incident counts and zero crossings. Pointwise atom convergence and limiting mass one give total-variation convergence of these rooted marginals. On each fixed atom, the exterior finite-source correlation f converges. Its square is bounded by one, and every local normalizer in BK2 is fixed positive. The finite weighted identities therefore pass to the actual branch-root laws. No equality of different color-labelled boundary laws is inferred in this passage.

All auxiliary cutoff events are then defined directly on the actual prefix and root data. BK5–7 and BK12 apply there pointwise, without sending a discontinuous threshold through an unspecified weak limit. BK13–17 restore the entire nonnegative Gaussian source at each fixed real R and preserve its original V, c, pair law and \(\mu/P/Q\). Use bounded horizons first, and Tonelli/monotone convergence afterward. There is no expectation-of-lifetime hypothesis, infinite partition ratio, core-volume normalizer, or growing-R exchange with free volume.

Only after these fixed-R statements may the same already specified H family and its hypothetical deficit-collapse branch be used. None of the new formulas selects a different H, intersects it with an unrelated SQ list, or proves an all-real lower deficit bound.

## 9. Current source comparison and the exact unpaid input

The complete CP/KR/CO mains and complete reviews were freshly read, pinned to the cached immutable main snapshot 2b620d5b55b7a68ec1c95d42840a9966be1b39fc. They supply dynamic target-retaining core compensation, the particular killed reference, and CO's certified-core occupation. Their already proved TV/Hölder mechanism is credited. BK16 adds the separate unsigned-amplitude normalization BK12 and source-square estimate BK14–15; it does not rename their old TV theorem.

Before this freeze, root reported later peer333 CK and EGC files at snapshot 1339be86bcfcfd7ab66ad27e6317414d9e514379. I fetched and read CK's complete 230-LF main and 150-LF review, plus both new reports in full. CK already proves a prospective-guarded core source-square KL account and its certified-reference interpolation, with separately paid logarithmic target coefficients. That genuine KL result is not being claimed anew. Its guard excludes a final low-covariance answer; BK16 instead concerns a bounded unsigned cost on the original allowed RA observation and requires no such new guard. Neither removes the inverse core discount.

For EGC I read only LF1–54, LF187–228 and LF274–289 of its canonical main, in addition to its complete report. Its review was not read or adopted here. Those ranges define the independent fixed-dose spin observation and expressly exclude adaptive queried sets and retained/pruned masks. No claim of a whole EGC audit or absence of every possible related theorem is made. That energy comparison cannot by itself replace the actual source-biased branch kernel or BK18's adaptive occupation.

The precise remaining task is an upper estimate for the original nonnegative sum in BK18, keeping its source/history/target correlation, or a further actual sector estimate that removes part of it. The path calibration rules out only a particular unconditioned branch-kernel domination. The exact switched law still has its source-dependent connection bias; no quantitative critical frequency or original-mark probability has been paid by recognizing it. The full original problem remains open.

## 10. Attribution, author boundary and execution

SFN supplies labelled-current switching with source feasibility. DRC supplies complete double-root exposure and its exterior feasibility square. HSA supplies the actual hit-source density and ordinary original-law account. BAC supplies the positive branch compression and its biased disintegration. RB/RCF supply source/vacuum spin projection and routed targets. None of these general mechanisms is relabelled new here.

The new author-side deductions are the explicit switched total-root interpretation of BAC's kernel, the hit-correlation product BK5 and its exact filter consequences, the finite path obstruction to the particular unconditioned FK transfer, the unsigned bounded-response interface BK11–15, and its accurately discounted CP/CO composition. Root proposed the next research scope, requested a source audit and sent later published-file locations. Root supplied no proof step for these deductions.

Native had no participation in these derivations. Root's notice of native's parallel sourced-pair/history work arrived during this development; its manuscript and formulas have not been read or used. The shared finite switching ancestry and potential overlap are disclosed, rather than resolved by an unsupported priority claim. This candidate still needs a separate complete nonauthor reviewer; authorship of BAC or earlier reviews supplies no self-review.

No mathematical program, symbolic package, finite enumeration, simulation, numerical scan or old checker was written or executed. Metadata operations fetched exact GitHub blobs, matched them to fixed cached trees, copied immutable bytes and computed identities using uv for Python. The repository and every existing frozen object remained unchanged. No original retained macroscopic counterexample, undiscounted critical payment, non-Gaussian amplitude floor, or completed conformal-limit theorem is claimed.
