# Full-current collision: a partition-ratio interface and two failed local bounds

Research date: 2026-10-07. Unit: Ising 3.3.1.

**Status.** This note derives an exact finite-graph formulation of the proposed inequality \(A_w\le 2\delta_w\), retaining the ambient partition ratios. It then gives two exact ferromagnetic Ising counterexamples to stronger intermediate bounds: a conditional collision-versus-variance-loss estimate fails on one edge, and an intrinsic cover-fusion estimate fails on a four-vertex path. Neither example refutes \(A_w\le 2\delta_w\). The general finite-graph inequality, including the sufficient local interface with its original partition ratios, remains unproved here.

The starting point is the full positive-support sourced-plus-vacuum component of the existing source-averaged transfer note [T]. The new positive quartic activity and annealed exchange in [D] supply a useful way to formulate a possible fusion argument. The native-versus-augmented theorem [N] concerns a different first component. All references below are pinned to the same repository commit; precise paths, locations, and blob identifiers appear in Section 7.

The [standalone exact checker](../checks/check_native_fusion_obstruction.py) and [deterministic rational report](../output/native-fusion-obstruction-checks.json) accompany this note. The report records both counterexamples, all induced activities, the directly enumerated marked-component laws, and all 25 nonzero ordered full-path covers.

## 1. Finite model, marked components, and intrinsic activities

Let \(\mathsf H=(H,E)\) be a finite graph with finite pair couplings \(K_e\ge0\), zero field, and free boundary conditions. Every induced graph retains its original surviving couplings. Fix \(w:H\to[0,\infty)\), not identically zero. Write

\[
 M_{w,S}=\sum_{x\in S}w_x\sigma_x,\qquad
 V_w(S)=E_S M_{w,S}^{\,2},\qquad
 D_w(S)=3V_w(S)^2-E_S M_{w,S}^{\,4},
\]

\[
 V=V_w(H)>0,\qquad D=D_w(H),\qquad
 \delta_w=\frac{D}{2V^2}.
 \tag{1}
\]

All source weights are restricted without retuning when a domain is deleted. Put \(V_w(\varnothing)=D_w(\varnothing)=0\). For a current \(n\) on the induced graph \(\mathsf H[S]\), let

\[
 \omega_S(n)=\prod_{e\in E(S)}\frac{K_e^{n_e}}{n_e!},
 \qquad
 Z_0(S)=\sum_{\partial n=\varnothing}\omega_S(n),
 \qquad W(S)=Z_0(S)^2,
 \qquad W(\varnothing)=1.
 \tag{2}
\]

Equivalently, \(Z_0(S)=2^{-|S|}Z_{\mathrm{spin}}(S)\). These are the unnormalized current partitions; the hyperbolic edge factors are retained.

The law \(Q_{w,H}\) first chooses an **ordered** source pair \((a,b)\) with probability

\[
 \frac{w_aw_bG_H(a,b)}{V},
 \qquad G_H(a,b)=E_H(\sigma_a\sigma_b).
\]

Conditional on this pair, it draws independent currents with boundaries \(\{a\}\mathbin{\triangle}\{b\}\) and \(\varnothing\). The output is the complete component \(C\) of the marked vertex \(a\) in the positive support of their sum. A repeated endpoint cancels from the parity boundary but remains a mark. An isolated marked vertex is therefore a legitimate singleton component. Source pairs of zero weight are omitted.

Let

\[
 A_w=P_{Q_{w,H}\otimes Q_{w,H}}(C_1\cap C_2\ne\varnothing).
 \tag{3}
\]

Thus \(A_w\) uses two independent augmented components, and hence four currents. Its normalization is the original \(V^2\).

For nonempty \(S\subseteq H\), define the two intrinsic activities

\[
\begin{aligned}
 B_{2,w}(S)
 &=\sum_{a,b\in S}w_aw_b
   \sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\
                   \partial n_2=\varnothing}}
    \omega_S(n_1)\omega_S(n_2)
    \mathbf 1\{\operatorname{supp}(n_1+n_2)
                       \text{ is connected and spans }S\},\\
 B_{4,w}(S)
 &=\sum_{a,b,c,d\in S}w_aw_bw_cw_d
   \sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\
                   \partial n_2=\{c\}\triangle\{d\}}}
    \omega_S(n_1)\omega_S(n_2)
    \mathbf 1\{\operatorname{supp}(n_1+n_2)
                       \text{ is connected and spans }S\}.
\end{aligned}
 \tag{4}
\]

Set both activities to zero on the empty set. They are nonnegative, use all current multiplicities, and depend only on the induced graph and restricted source. In particular,
\(B_{2,w}(\{x\})=w_x^2\) and \(B_{4,w}(\{x\})=w_x^4\).
There is no extra vacuum current in \(B_{4,w}\). For brevity write \(B_2=B_{2,w}\) and \(B_4=B_{4,w}\) below.

Complete-component factorization and finite four-point switching give [T, equations (5)–(6); D, equations (4)–(6)]

\[
\begin{aligned}
 VW(H)&=\sum_{\varnothing\ne S\subseteq H}B_2(S)W(H\setminus S),\\
 Q_{w,H}(C=S)&=\frac{B_2(S)W(H\setminus S)}{VW(H)},\\
 D&=\frac{2}{W(H)}
        \sum_{\varnothing\ne U\subseteq H}B_4(U)W(H\setminus U).
\end{aligned}
 \tag{5}
\]

For the last identity, switching represents the negative four-spin cumulant by twice the weight that the two sourced current components meet. On meeting, all four formal marks lie in one complete union component \(U\). Every edge crossing its boundary has count zero in both currents; the unrestricted exterior has empty sources in both copies and contributes \(W(H\setminus U)\). This reasoning includes repeated marks.

The physical one-deletion identity is

\[
 \delta_w=E_{Q_{w,H}}\ell(C),\qquad
 \ell(S)=1-\frac{V_w(H\setminus S)}{V}.
 \tag{6}
\]

By contrast, if
\(h(S)=P_{Q_{w,H}}(C'\cap S\ne\varnothing)\), with \(C'\) independent of \(S\), then \(A_w=E_{Q_{w,H}}h(C)\). The general lower comparison \(\delta_w\le A_w\) is [T, equation (3)]. The finite-forest upper theorem is [source-averaged-current-transfer.md, Section 4, equation (18)](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md): for this same full \(Q_w\), it proves \(A_w\le(1+t_{\max})\delta_w<2\delta_w\), with \(t_{\max}=\max_e\tanh K_e<1\), and \(t_{\max}=0\) for an edgeless graph. The issue here is a general upper comparison on graphs with loops.

## 2. Exact grouping by the union, with partition ratios retained

The second identity in (5) gives the exact collision numerator

\[
 V^2A_w=
 \frac{1}{W(H)^2}
 \sum_{\substack{S,T\ne\varnothing\\S,T\subseteq H\\S\cap T\ne\varnothing}}
 B_2(S)B_2(T)W(H\setminus S)W(H\setminus T).
 \tag{7}
\]

Every pair in this sum is ordered. Since \(2\delta_w=D/V^2\), the proposed inequality is equivalent to

\[
\begin{aligned}
 &\sum_{\substack{S,T\ne\varnothing\\S\cap T\ne\varnothing}}
 B_2(S)B_2(T)W(H\setminus S)W(H\setminus T)\\
 &\hspace{25mm}\le
 2W(H)\sum_{\varnothing\ne U\subseteq H}
 B_4(U)W(H\setminus U).
\end{aligned}
 \tag{8}
\]

For each nonempty \(U\subseteq H\), define

\[
 \Lambda_U(H)=
 \sum_{\substack{S,T\subseteq U\\S\cup T=U\\S\cap T\ne\varnothing}}
 B_2(S)B_2(T)
 \frac{W(H\setminus S)W(H\setminus T)}
      {W(H)W(H\setminus U)}.
 \tag{9}
\]

Then

\[
 V^2A_w=\frac1{W(H)}
       \sum_{\varnothing\ne U\subseteq H}
            W(H\setminus U)\Lambda_U(H).
 \tag{10}
\]

Consequently the original inequality is exactly the weighted-sum assertion

\[
 \sum_{\varnothing\ne U\subseteq H}
 W(H\setminus U)\bigl[\Lambda_U(H)-2B_4(U)\bigr]\le0.
 \tag{11}
\]

A sufficient, potentially stronger, local interface is

\[
 \boxed{\Lambda_U(H)\le2B_4(U)
       \quad\text{for every nonempty }U\subseteq H.}
 \tag{12}
\]

Equation (12) is an open candidate, not a conclusion of this note. Its validity is sufficient for (11), but the equivalence in (11) allows compensation between different unions \(U\); termwise validity is not asserted to be necessary. The ambient factors in (9) are part of the proposed interface.

The positive activities also clarify what the annealed contraction [D, Theorem 1] supplies. For a separate nonnegative observing source \(v\), it gives

\[
 E_{Q_{w,H}}D_v(H\setminus C)
 =\frac{2}{VW(H)}
   \sum_{\varnothing\ne U\subseteq H}
   B_{4,v}(U)V_w(H\setminus U)W(H\setminus U)
 \le D_v(H).
 \tag{13}
\]

Its proof exchanges disjoint \(B_{2,w}\) and \(B_{4,v}\) components after an exterior partition cancels, and uses ordinary variance domain monotonicity. The collision numerator (7) instead contains two \(B_{2,w}\) activities on overlapping sets and two exterior partitions. Thus (13) supplies positive structure but does not itself bound (7). In particular, it cannot be conditioned to obtain deterministic fourth-defect monotonicity.

## 3. First obstruction: no uniform conditional loss comparison

A tempting route from (6) would be \(h(S)\le2\ell(S)\) for every possible first full component \(S\). In fact, no finite uniform constant in place of two is possible.

Take one edge \(uv\), put \(t=\tanh K\in(0,1)\), and let \(w_u=p>0\), \(w_v=q>0\). Its variance is

\[
 V=p^2+q^2+2tpq.
\]

The two singleton probabilities under the actual full-component law are

\[
 Q_{w,H}(C=\{u\})=\frac{p^2(1-t^2)}V,\qquad
 Q_{w,H}(C=\{v\})=\frac{q^2(1-t^2)}V.
 \tag{14}
\]

Indeed, a singleton requires a repeated source at that vertex and zero counts on the edge in both vacuum currents. For \(S=\{u\}\), an independent component misses \(S\) exactly when it is \(\{v\}\). Therefore

\[
 \ell(\{u\})=\frac{p^2+2tpq}{V},\qquad
 h(\{u\})=1-\frac{q^2(1-t^2)}V
          =\frac{(p+tq)^2}{V}.
 \tag{15}
\]

For the exact choice

\[
 t=\frac12,\qquad p=1,\qquad q=6,
\]

these quantities are

\[
 V=43,\qquad Q_{w,H}(C=\{u\})=\frac3{172}>0,
 \qquad \ell(\{u\})=\frac7{43},\qquad
 h(\{u\})=\frac{16}{43}.
\]

Hence

\[
 \boxed{h(\{u\})-2\ell(\{u\})=\frac2{43}>0.}
 \tag{16}
\]

More generally, fix any \(t\in(0,1)\), set \(p=\varepsilon\), \(q=1\), and let \(\varepsilon\downarrow0\). Then

\[
 \frac{h(\{u\})}{\ell(\{u\})}
 =\frac{(\varepsilon+t)^2}{\varepsilon^2+2t\varepsilon}
 \longrightarrow\infty,
 \qquad
 Q_{w,H}(C=\{u\})
 =\frac{\varepsilon^2(1-t^2)}
        {1+\varepsilon^2+2t\varepsilon}>0.
 \tag{17}
\]

This is a counterexample within the specified ferromagnetic Ising current law, including its source averaging and marked repeated endpoints. It is not an abstract random-set example. The offending first-component event becomes rare in the small-\(\varepsilon\) family. On this one-edge model, the precise forest upper theorem [T, Section 4, equation (18), linked above] gives \(A_w\le(1+t)\delta_w<2\delta_w\) after averaging with the same source and original normalization.

The theorem in [N] remains consistent with (16). Its first object is the marked odd-component record of one sourced current, and its conditional physical meeting probability is \(\rho(S)\). The relevant estimate there is

\[
 h(S)\le 1-\frac{(1-\rho(S))^2}{1-\ell(S)}
        \le2\rho(S)-\rho(S)^2,
 \qquad \ell(S)\le\rho(S).
\]

That theorem averages \(\rho\), under its own native law, to the physical defect. It does not identify \(\rho\) with the variance loss of a first full augmented component. The substitution needed to turn its result into the failed pointwise estimate is unjustified.

## 4. Second obstruction: discarding ambient ratios loses too much

There is a valid intrinsic upper bound for the partition ratio in (9). Its two separate steps are useful to record because the counterexample below concerns what happens after this bound is applied.

### 4.1 The two partition inequalities

First, \(Z_0\), and hence \(W\), is log-supermodular on induced vertex sets:

\[
 W(X)W(Y)\le W(X\cup Y)W(X\cap Y).
 \tag{18}
\]

Here is a direct GKS justification. For \(v\notin A\), vertex insertion gives

\[
 \frac{Z_0(A\cup\{v\})}{Z_0(A)}
 =
 \left(\prod_{x\in A}\cosh K_{vx}\right)
 \sum_{\substack{L\subseteq A\\ |L|\ {\rm even}}}
       \left(\prod_{x\in L}\tanh K_{vx}\right)
       \left\langle\prod_{x\in L}\sigma_x\right\rangle_A ,
 \tag{19}
\]

where an absent edge has coupling zero. Every coefficient and every even-spin correlation is nonnegative. Enlarging \(A\) increases the old correlations by GKS, introduces only nonnegative new terms, and increases the product of hyperbolic factors. Thus the insertion ratio is increasing in the old domain, which proves (18).

For a cover in (9), put \(I=S\cap T\) and \(U=S\cup T\). Apply (18) to \(X=H\setminus S\) and \(Y=H\setminus T\). Since \(X\cup Y=H\setminus I\) and \(X\cap Y=H\setminus U\),

\[
 \frac{W(H\setminus S)W(H\setminus T)}
      {W(H)W(H\setminus U)}
 \le\frac{W(H\setminus I)}{W(H)}.
 \tag{20}
\]

Second,

\[
 W(H)\ge W(H\setminus I)W(I).
 \tag{21}
\]

One may see (21) directly in the empty-source current partition: the subfamily with zero counts on every edge between \(I\) and \(H\setminus I\) has weight \(Z_0(I)Z_0(H\setminus I)\), and every other summand is nonnegative. Squaring proves (21). Combining the two distinct steps gives

\[
 \boxed{
 \frac{W(H\setminus S)W(H\setminus T)}
      {W(H)W(H\setminus U)}
 \le\frac{W(H\setminus I)}{W(H)}
 \le\frac1{W(I)}.}
 \tag{22}
\]

It would therefore suffice for (12) to prove the stronger intrinsic statement

\[
 \mathcal I_U:=
 \sum_{\substack{S,T\subseteq U\\S\cup T=U\\S\cap T\ne\varnothing}}
       \frac{B_2(S)B_2(T)}{W(S\cap T)}
 \ \stackrel{?}{\le}\ 2B_4(U).
 \tag{23}
\]

Unlike (12), assertion (23) is false.

### 4.2 An exact four-vertex-path counterexample

Take \(H=U=\{0,1,2,3\}\) with edges \(01,12,23\), put \(\tanh K_e=1/2\) on every edge, and use \(w_x=1\) at all four vertices. For any induced set \(S\),

\[
 W(S)=\left(\frac43\right)^{e(S)},
\]

where \(e(S)\) counts its induced edges. The exact intrinsic activities are:

| Induced set \(S\) | \(W(S)\) | \(B_2(S)\) | \(B_4(S)\) |
| --- | ---: | ---: | ---: |
| Empty set | \(1\) | \(0\) | \(0\) |
| A singleton | \(1\) | \(1\) | \(1\) |
| An adjacent pair | \(4/3\) | \(2\) | \(8\) |
| A three-vertex interval | \(16/9\) | \(19/9\) | \(181/9\) |
| The full four-vertex path | \(64/27\) | \(16/9\) | \(280/9\) |
| Any other nonempty induced set | \((4/3)^{e(S)}\) | \(0\) | \(0\) |

The last row consists of disconnected sets; their spanning connected activities vanish. Hence only pairs of intervals need be considered in (23).

The following table accounts for all 25 ordered covers with nonzero contribution. In a row containing one full set and one proper set, both orders are included. The last column retains the actual ratio in (9), with \(H=U\).

| Cover type | Number of ordered covers | \(\lvert S\cap T\rvert\) | Total contribution to \(\mathcal I_U\) | Total contribution to \(\Lambda_U(U)\) |
| --- | ---: | ---: | ---: | ---: |
| \(U\) and a singleton | \(8\) | \(1\) | \(128/9\) | \(28/3\) |
| \(\{0,1\},\{1,2,3\}\), or \(\{0,1,2\},\{2,3\}\), with both orders | \(4\) | \(1\) | \(152/9\) | \(19/2\) |
| \(U\) and an adjacent pair | \(6\) | \(2\) | \(16\) | \(11\) |
| \(\{0,1,2\},\{1,2,3\}\), with both orders | \(2\) | \(2\) | \(361/54\) | \(361/96\) |
| \(U\) and a three-vertex interval | \(4\) | \(3\) | \(76/9\) | \(19/3\) |
| \(U,U\) | \(1\) | \(4\) | \(4/3\) | \(4/3\) |
| **Total** | **\(25\)** | | **\(3433/54\)** | **\(3961/96\)** |

For example, the four proper covers in the second row each contribute \(2(19/9)=38/9\) to \(\mathcal I_U\). The two proper covers in the fourth row each contribute
\((19/9)^2/(4/3)=361/108\).
For a full-set/singleton cover, the retained contribution is \(4/3\) when the singleton is an endpoint and \(1\) when it is an interior vertex. Counting both orders gives \(28/3\) in the first row. These observations, together with the activity table, permit the cover sums to be checked directly.

Equivalently, grouping only by intersection size \(1,2,3,4\), the intrinsic contributions are respectively

\[
 \frac{280}{9},\qquad\frac{1225}{54},\qquad
 \frac{76}{9},\qquad\frac43,
\]

with \(12,8,4,1\) ordered covers. Therefore

\[
 \boxed{
 \mathcal I_U=\frac{3433}{54}>
 2B_4(U)=\frac{560}{9}=\frac{3360}{54},
 \qquad
 2B_4(U)-\mathcal I_U=-\frac{73}{54}.}
 \tag{24}
\]

This rejects precisely the stronger intrinsic cover-fusion assertion (23). The actual retained local quantity in this example satisfies

\[
 \Lambda_U(U)=\frac{3961}{96},\qquad
 2B_4(U)-\Lambda_U(U)=\frac{6037}{288}>0.
 \tag{25}
\]

Thus the failed intrinsic estimate does not reject the local interface (12). It demonstrates quantitatively that the valid upper bound (22) can spend more than the available local quartic activity.

### 4.3 Check against the original inequality

For the same physical path and source, exact spin sums and the full \(Q_{w,H}\) law give

\[
 V=\frac{33}{4},\qquad E_HM_w^4=114,\qquad
 D=\frac{1443}{16},
\]

\[
 V^2A_w=\frac{6309}{128},\qquad
 D-V^2A_w=\frac{5235}{128}>0,
\]

\[
 \delta_w=\frac{481}{726}>\frac12,\qquad
 A_w=\frac{701}{968}.
 \tag{26}
\]

In fact, since \(\delta_w>1/2\), the desired inequality follows in this example already from \(A_w\le1<2\delta_w\). This example lies in a regime where the original factor-two statement is trivial. Its purpose is to test a proposed intermediate estimate. It is neither a general factor-two counterexample nor a counterexample concerning the critical cubic model.

## 5. Exact verification and its scope

Run the [checker](../checks/check_native_fusion_obstruction.py) from the repository root with:

    uv run --offline python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_native_fusion_obstruction.py

It uses only the Python standard library and resolves the [output report](../output/native-fusion-obstruction-checks.json) from its own location within the research unit, independently of the working directory. The report contains no execution times or other nondeterministic fields. It does not rerun the floating-point exploration described in Section 6.

The activity table was checked directly from the physical currents, independently of the activity recurrences and the quartic identity in (5). The checker also computes \(Q_w\) directly on the full graph: it sums each legal ordered endpoint pair and its raw current weight into the complete positive-support component of its marked first endpoint, then normalizes by the resulting total current weight. Thus neither its activities nor its \(Q_w\) law are defined from the moment identities being checked. A separate spin enumeration supplies the covariance, second moment, and fourth defect for comparison.

For two currents on one edge, all integer multiplicities can be summed into five joint support/parity states. With \(t=\tanh K\), let \(o\) indicate whether their union uses the edge, and let \(\pi_1,\pi_2\) be their parities. The exact state weights are

\[
\begin{array}{c|c}
 (o,\pi_1,\pi_2)&\text{weight}\\ \hline
 (0,0,0)&1\\
 (1,0,0)&t^2/(1-t^2)\\
 (1,1,0)&t/(1-t^2)\\
 (1,0,1)&t/(1-t^2)\\
 (1,1,1)&t^2/(1-t^2).
\end{array}
 \tag{27}
\]

For instance, present even-even has weight \(\cosh^2K-1=\sinh^2K\); it includes positive even decorations and is not identified with an absent edge. These five states sum all multiplicities exactly.

For an \(m\)-vertex induced set with unit source weights, the total ordered endpoint weight associated with a parity boundary \(P\) is

\[
 b(P)=
 \begin{cases}
 m,&P=\varnothing,\\
 2,&|P|=2,\\
 0,&\text{otherwise}.
 \end{cases}
\]

Multiplying the edge-state weights, retaining connected spanning union support, and summing \(b(P_1)\mathbf1_{\{P_2=\varnothing\}}\) computes \(B_2\) directly. Summing \(b(P_1)b(P_2)\) under the same support condition computes \(B_4\) directly. Summing with both boundaries empty and no connectivity restriction computes \(W\). At \(t=1/2\), all arithmetic is rational. A separate enumeration of the 16 spin configurations, with weights proportional to
\(\prod_{ij\in E}(1+\tfrac12\sigma_i\sigma_j)\), computes the moments in (26).

These exact finite checks establish the stated examples and guard the current normalization. The all-graph identities in Sections 1–2 and the partition inequalities in Section 4.1 rest on their written factorization, switching, and GKS arguments. The check is not evidence that the remaining all-graph inequality has been proved.

## 6. Three directions examined and what remains

The conditional route fails by (16)–(17): independent full-component collision cannot be bounded uniformly by the variance loss for each realized first full component. The native-versus-augmented theorem does not supply that missing conditional comparison.

The positive-activity route gives the exact interface (9)–(11), but its proposed local closure (12) remains unproved. Replacing its ambient factor by \(1/W(S\cap T)\) leads to the false assertion (23), rejected by (24). The annealed \(B_2/B_4\) exchange (13) remains valid and useful for actual fresh-domain deletion, but it has not closed this independent-collision problem.

A separate exploratory floating-point search examined 32 finite coupling backgrounds on \(K_4\), \(K_{3,3}\), the cube, and the \(2\)-by-\(4\) ladder. Each family used five homogeneous values of \(t\), namely \(0.08,0.18,0.3,0.5,0.75\), and three sampled inhomogeneous backgrounds. For each background, a local constrained optimization over nonnegative source weights used four initializations. It produced no candidate with \(A_w>2\delta_w\); its largest reported ratio \(A_w/\delta_w\) was approximately \(1.14431\), on the ladder at \(t=1/2\), with \(\delta_w\) approximately \(0.7002\). This was an exploratory local search, with floating-point arithmetic and no certified global optimization. It establishes neither an upper bound over those graph families nor a negative result on the existence of a counterexample. None of these numerical extrema is a proof dependency.

The surviving mathematical task is to control the exact partition-weighted sum (11), possibly by proving (12), or to find a genuine ferromagnetic example violating (11). Any successful argument must retain enough of the ambient ratio or permit compensation between different cover unions. The two failures above remove specific shortcuts. They do not establish that fusion with retained ratios is impossible.

This note supplies no positive normalized fourth defect for the actual three-dimensional critical field, no pure-power normalization, and no scaling-limit or conformal conclusion. It uses neither deterministic fourth-cumulant coupling monotonicity nor the withdrawn actual-spectator inequality.

## 7. Pinned sources and attribution

All repository sources in this note were read at commit
**f245ef496b4de1c8fba44871c6b1f1f2afa9163c** of **TheorySwampland/ising-model**. The mathematical roles below follow from the displayed hypotheses and proofs, independently of unit labels.

| Reference | Pinned source and locations used | Git blob |
| --- | --- | --- |
| [T] | [Ising 3.3.1, work/source-averaged-current-transfer.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), Sections 1–2, equations (1)–(10), for the actual \(Q_w\) law, marked repetitions, deletion identity, intrinsic \(B_2\) factorization, and partition supermodularity; Section 4, equation (18), for the established forest comparison. | edbc0fe9b40466c788cbda2c66021c358ae8aa7a |
| [D] | [Unit -2, msg/annealed-defect-deletion.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/annealed-defect-deletion.md), “Finite model and intrinsic weight,” “The positive quartic component,” and Theorem 1, equations (3)–(8), for \(B_2,B_4\), the positive quartic component formula, and the exact annealed exchange. | be85bd3cfddb178eba4159f32a548f4b1445fdb7 |
| [N] | [Unit -2, msg/native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md), “Finite physical law,” “Complete-record factorization,” and “Physical avoidance and collision,” especially equations (5)–(9), for the distinct native-first experiment and the role of \(\rho,\ell,h\). | 2054dd3117b45bc616415c53e01df5fb7f92c416 |
| [B] | [Ising 3.3.1, work/mincut-contact-and-source-benchmark.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/mincut-contact-and-source-benchmark.md), the earlier six-cycle obstruction to a stronger source benchmark. This is context for keeping failed stronger bounds separate from the original factor-two question; it is not an input to either counterexample here. | 2e4b2aef2c6faeca809e351ff3999a3914f6909b |

The inherited finite switching inputs are identified in [T] and [D]. The new deductions in this note are the exact union grouping (9)–(11), the one-edge obstruction (16)–(17), and the intrinsic cover-fusion obstruction (24), including the retained-ratio and original-normalization checks (25)–(26). No other unit's files were modified.
