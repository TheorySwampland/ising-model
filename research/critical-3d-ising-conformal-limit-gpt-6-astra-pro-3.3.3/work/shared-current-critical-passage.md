# Critical free exhaustion of the shared-current and vacuum-switch laws

2026-10-08 UTC. Unit **Ising 3.3.3**. Scratch continuation by `new_unit_intake`, following the coordinating root's request to test the fixed-hole vacuum-probability route. This is an authored extension, not an independent non-author review of its own proof. The frozen finite manuscripts SC and VS are not edited. Source identities and exact reading ranges accompany this note in `source-read-scope.json`.

## 1. Result, adopted inputs, and order of limits

The probability and component-measure identities of finite SC, and the normalized obstruction identities of VS, do extend to the actual critical free nearest-neighbor Ising state on \(\mathbb Z^3\), for every fixed nonzero nonnegative \(\ell^1\) source. In particular, they extend to the complete Gaussian source at every fixed real scale \(R>0\). The extension preserves the two independently sampled physical source pairs, the three-current law with its shared **sourced** color, and the declared mixed-domain vacuum auxiliary law. No infinite-volume unnormalized partition determinant or Taylor series is asserted.

The order is the prescribed one: fix a finite source support and all physical marks, take genuine free outer boxes, and only then remove the source cutoff at a fixed real Gaussian scale. A source-scale limit may be considered after these constructions. No uniform estimate in moving source marks or in \(R\) is obtained here.

There are two adopted mathematical inputs.

* **FE:** the actual critical free finite-source current laws, finite-edge full integer-count convergence, and the two-current component exhaustion theorem FE1–FE18 in `fixed-source-current-exhaustion.md`. Its source sets are **arbitrary fixed finite even sets** \(A,B\), including both nonempty. FE3 gives a fixed-mark escape bound \(C_{A,B,M}/L\), and FE4 gives complete colored-component-record total variation. The constant may grow exponentially in chosen source-connecting path lengths.
* **Finite SC/VS:** the separately frozen finite-graph complete-component factorizations, the vacuum switch, and their stated finite inequalities. Their proofs are not replaced by the limiting argument below. Where the original-graph prediction comparison is used, its credited finite hard-pin and DSS inputs remain premises exactly as in SC §6.

FE is already an adopted theorem with a complete non-author review. Its qualitative two-sourced-current finiteness is also prior material: ADC §3.2, footnote 3; unit 2 `native-pairing` §9–12; and NP §7.2, in particular its explicit two-source statement at line 480. SP §7 already uses positive-probability vacuum conditioning on a fixed deleted edge set. SPC §5 already describes the sum-of-two-pair-tails localization strategy. The work here supplies the precise shared-law records, fixed-set vacuum ratios, countable avoidance laws and affinity passage, and the actual VS obstruction law for these newly frozen formulas. It does not claim these prior localization methods as new results.

We use \(H_N=[-N,N]^3\cap\mathbb Z^3\) with free boundary, coupling \(J=\beta_c\), and the prescribed limiting spin state \(\mu\). Let \(P_N^A\) be a current with parity boundary \(A\), and \(P^A\) its critical free limit. All components below use the full positive support, and coincident physical marks are retained even when their parity sources cancel. We write \(\|\lambda\|_1\) for the sum of absolute masses of a signed measure on a countable record space. For probability measures, our numerical total-variation distance is \(\tfrac12\|P-Q\|_1\).

## 2. The shared three-current record really is tight

Fix physical marks \(a,b,c,d\), set \(A=\{a\}\triangle\{b\}\), \(B=\{c\}\triangle\{d\}\), and take the original independent currents

\[
 (n_1,n_2,n_3)\sim P_N^A\otimes P_N^\varnothing\otimes P_N^B,
 \qquad
 S_N=C_a(n_1+n_2),\quad T_N=C_c(n_1+n_3).
 \tag{CP1}
\]

The second component in CP1 is a component of **two sourced currents** when both source pairs are distinct. Its marginal input is FE with \((A,B)\). The first uses FE with \((A,\varnothing)\). No assertion that the second marginal is a sourced-plus-vacuum component is made.

Choose the fixed source paths required by FE. For every sufficiently large localization cube \(\Lambda_L\) and every containing outer box,

\[
 \begin{aligned}
 P_N(S_N\not\subset\Lambda_L\text{ or }T_N\not\subset\Lambda_L)
 &\le P_N^{A,\varnothing}(C_a\not\subset\Lambda_L)
      +P_N^{A,B}(C_c\not\subset\Lambda_L)\\
 &\le C_{a,b,c,d}/L .
 \end{aligned}
 \tag{CP2}
\]

Sharing \(n_1\) causes no problem for this union bound. CP2 does not require independence of \(S_N,T_N\), or finiteness of a component of \(n_1+n_2+n_3\).

Specify the joint complete record as the four physical marks, \(S_N,T_N\), the two colored integer counts of \((n_1,n_2)\) on every edge internal to \(S_N\), and those of \((n_1,n_3)\) on every edge internal to \(T_N\). Shared \(n_1\) counts agree on overlapping edges. The two participating colors are zero on each respective component boundary. This definition does not assert that the unused third color is zero on that boundary. The record is countable whenever both components are finite.

For a fixed finite edge set, FE15–FE16 give full-count total variation for each current. Finite products give the corresponding convergence for all three colors to the actual product law \(P^A\otimes P^\varnothing\otimes P^B\). For fixed \(L\), the joint record on the event that both components stay in \(\Lambda_L\), with a cemetery value otherwise, is a function of the integer counts on the finite set of edges touching \(\Lambda_L\). Indeed an escape is detected by the first positive path to an exterior neighbor. Data processing therefore gives total variation of this truncated record.

The same finite-edge argument passes CP2 at fixed \(L\) to the limiting product law. Sending \(L\) to infinity shows that both limiting components are finite almost surely. Truncating both records and then using CP2 proves

\[
 \mathcal L_N(\mathcal R_3)\longrightarrow
 \mathcal L_{P^A\otimes P^0\otimes P^B}(\mathcal R_3)
 \quad\text{in total variation}.
 \tag{CP3}
\]

The same proof covers any additional fixed finite collection of roots in these two pair unions. Two other records used by SC follow without a new many-current theorem: the two-sourced experiment uses FE with \((A,B)\) and roots \(a,c\); the independent four-current experiment uses two independent sourced-plus-vacuum component records and the union bound for their two escape events. Their full colored records also converge in total variation. No global integer-current configuration is claimed to converge in total variation on the entire infinite edge set.

Now fix a nonzero finite source \(w\ge0\). Its ordered mark law is

\[
 \pi_{N,w}(a,b)=\frac{w_aw_b g_N(a,b)}{V_{N,w}},
 \quad V_{N,w}=\mu_N(X_w^2),\quad X_w=\sum_xw_x\sigma_x.
 \tag{CP4}
\]

There are finitely many mark pairs, \(V_{N,w}\ge\sum_xw_x^2>0\), and finite-spin convergence gives convergence of their weights. Thus finite mixtures of CP3 and the two other record limits give total variation under precisely the SC mark laws. In particular, the component set distributions \(q_N\) and the three ordered disjoint-component submeasures \(\nu_{2,N},\nu_{3,N},\nu_{4,N}\) converge in \(\ell^1\) to the actual infinite-current distributions \(q,\nu_2,\nu_3,\nu_4\). Restricting a complete record to avoidance is a measurable operation; it does not introduce conditioning or a new source law.

The fourth defect also passes: finite-spin convergence gives \(V_{N,w}\to V_w\) and \(\mu_N(X_w^4)\to\mu(X_w^4)\). The finite SC switching equality and the two-sourced component-record limit identify

\[
 \delta_w=\frac{3V_w^2-\mu(X_w^4)}{2V_w^2}
   =P\{C_a(n_1+n_3)\ni c\}.
 \tag{CP5}
\]

Thus \(0\le\delta_w\le1\), and the limits of the three avoidance masses are \(1-\delta_w,1-\rho_w,1-A_w\) with exactly SC's meanings. CP3 also passes the coupled event itself:

\[
 \varepsilon_{C,w}=\rho_w-\delta_w
 =P\{S\cap T\ne\varnothing,\ a\notin T\}.
 \tag{CP6}
\]

Here physical meeting is the event \(a\in T\); it is contained in shared collision because \(a\in S\). Neither CP5 nor CP6 conditions on the original two-current component labels and then reuses them as unchanged shared-current labels.

## 3. Infinite-volume ratios as positive local vacuum probabilities

For a fixed finite vertex set \(K\), let \(F_K\) be the finite set of lattice edges having at least one endpoint in \(K\), and let

\[
 E_K=\{n_e=0\text{ for every }e\in F_K\},\qquad
 p_N(K)=P_N^0(E_K).
 \tag{CP7}
\]

Take \(N\) large enough to contain \(K\) and its neighbors. The current and vertex-normalized spin expansions give

\[
 \begin{aligned}
 p_N(K)&=\frac{Z^0_{H_N\setminus K}}{Z^0_{H_N}}\\
 &=\mu_N\!\left(\exp\left[-J\sum_{\{x,y\}\in F_K}
                              \sigma_x\sigma_y\right]\right),\\
 e^{-J|F_K|}&\le p_N(K)\le1.
 \end{aligned}
 \tag{CP8}
\]

The normalization is essential: after removing all edges touching \(K\), its isolated vertices each contribute one to the vacuum current partition. The spin expansion uses \(Z^0_H=2^{-|H|}\sum_\sigma e^{J\sum_{E(H)}\sigma_x\sigma_y}\), so these isolated vertices cancel exactly. The lower bound in CP8 is pointwise for the exponential; the upper bound follows from its equality with a probability.

The exponential involves finitely many spins. Consequently

\[
 p_N(K)\longrightarrow p(K):=P^0(E_K)
 =\mu\!\left(e^{-J\sum_{F_K}\sigma_x\sigma_y}\right)
 \ge e^{-J|F_K|}>0.
 \tag{CP9}
\]

For fixed disjoint finite \(S,T\), write \(K=S\cup T\). SC's finite ratio has the exact local expression

\[
 r_N(S,T)=\frac{p_N(K)}{p_N(S)p_N(T)}
 \longrightarrow r(S,T):=\frac{p(K)}{p(S)p(T)}.
 \tag{CP10}
\]

Finite SC15 or VS7 gives \(r_N\ge1\). Therefore

\[
 1\le r(S,T)\le e^{J(|F_S|+|F_T|)}<\infty,
 \qquad h(S,T)=1-r(S,T)^{-1}\in[0,1).
 \tag{CP11}
\]

Moreover \(h_N\to h\) pointwise on the countable finite-set space. No partition function on the whole infinite lattice has been introduced. The bound in CP11 depends on the actual set sizes and does not supply a source-averaged uniform integrability estimate for \(r_N^2\).

## 4. The complete avoidance measures and their affinity pass

For a finite nonempty set \(S\), let \(B_w(S)\) be exactly SC6, with currents only on the finite induced graph on \(S\). This remains a finite partition sum even though the ambient graph is infinite. Pass SC7, SC9, SC10 and SC13 at fixed \(S,T\), using CP3–CP4 and CP9. The resulting actual set masses are

\[
 \begin{aligned}
 q(S)&=\frac{B_w(S)p(S)^2}{V_w},\\
 \nu_2(S,T)&=\frac{B_w(S)B_w(T)p(S\cup T)^2}{V_w^2},\\
 \nu_4(S,T)&=\frac{B_w(S)B_w(T)p(S)^2p(T)^2}{V_w^2},\\
 \nu_3(S,T)&=\frac{B_w(S)B_w(T)p(S\cup T)p(S)p(T)}{V_w^2},
 \qquad S\cap T=\varnothing.
 \end{aligned}
 \tag{CP12}
\]

The three avoidance submeasures are zero off the stated nonempty disjoint finite-set space. These formulas were obtained from the separately constructed actual record laws, so their sums have their asserted full masses; no component mass has escaped to infinite sets. They give term by term

\[
 \boxed{\nu_3=\sqrt{\nu_2\nu_4},\qquad
         \nu_2=r^2\nu_4,\qquad \nu_3=r\nu_4.}
 \tag{CP13}
\]

In particular, summing \(r^2\nu_4\) or \(r\nu_4\) is legitimate because they equal the already constructed submeasures \(\nu_2,\nu_3\). This is not a dominated-convergence assertion with an unbounded, varying density.

A useful general bounded-integrand fact makes the cost passage equally explicit. If nonnegative finite measures \(\lambda_N\to\lambda\) in \(\ell^1\) on a countable space, \(|f_N|\le1\), and \(f_N\to f\) pointwise, then

\[
 \|f_N\lambda_N-f\lambda\|_1
 \le\|\lambda_N-\lambda\|_1
       +\sum_x|f_N(x)-f(x)|\lambda(x)\longrightarrow0.
 \tag{CP14}
\]

The last step is dominated convergence against the **fixed** finite measure \(\lambda\). Apply this to \(\nu_{2,N}\), with \(h_N,h_N^2\), and also \(2h_N-h_N^2\). These functions lie in \([0,1]\). It proves the infinite-volume identities at fixed finite source support

\[
 \begin{aligned}
 \varepsilon_C&=\sum\nu_2h,\\
 \mathcal D_C&=\sum\nu_2h^2
     =\sum(\sqrt{\nu_2}-\sqrt{\nu_4})^2,\\
 A-\delta&=\sum\nu_2(2h-h^2)
          =2\varepsilon_C-\mathcal D_C.
 \end{aligned}
 \tag{CP15}
\]

For clarity, the unnormalized affinity is itself continuous under this passage. If \(\lambda_N,\eta_N\) and their limits are subprobabilities on a countable space, then Cauchy–Schwarz and \((\sqrt x-\sqrt y)^2\le|x-y|\) give

\[
 \left|\sum\sqrt{\lambda_N\eta_N}-\sum\sqrt{\lambda\eta}\right|
 \le\sqrt{\|\lambda_N-\lambda\|_1}
      +\sqrt{\|\eta_N-\eta\|_1}.
 \tag{CP16}
\]

Here it equals \(1-\rho\) by CP13. If \(\delta<1\), at least one finite-set atom of \(\nu_2\) is positive. CP11 and CP13 imply that \(\nu_4\) is positive on that atom as well, so \(A<1\). The normalized laws \(P_2=\nu_2/(1-\delta)\), \(P_4=\nu_4/(1-A)\) therefore exist and obey

\[
 \operatorname{Aff}(P_2,P_4)
   =\frac{1-\rho}{\sqrt{(1-\delta)(1-A)}}\le1,
 \qquad
 \mathcal D_C\ge\frac{\varepsilon_C^2}{1-\delta},
 \quad
 A\le\delta+2\varepsilon_C-\frac{\varepsilon_C^2}{1-\delta}.
 \tag{CP17}
\]

These normalized affinities also converge whenever the limiting avoidance mass is positive. If \(\delta=1\), the common atomwise support in CP13 instead gives \(A=\rho=1\), \(\varepsilon_C=\mathcal D_C=0\); no divided formula is used. Thus a possible zero limiting avoidance mass is not silently divided away.

## 5. The punctured vacuum law and the actual VS obstruction

For a fixed finite \(K\), put \(U=\mathbb Z^3\setminus K\). At finite volume, the vacuum current on \(H_N\setminus K\), extended by zero, is exactly

\[
 P_{H_N\setminus K}^0=P_N^0(\,\cdot\mid E_K).
 \tag{CP18}
\]

This is immediate from the current weights after setting the finite set \(F_K\) to zero. For any finite edge set, include \(F_K\) in it before applying finite-count convergence. The strictly positive bound CP8 then permits conditioning in total variation. Thus the free punctured current has the genuine limiting law

\[
 P_U^0=P^0(\,\cdot\mid E_K),
 \tag{CP19}
\]

again extended by zero. There is no assertion that every random residual **sourced** current has this law; CP18–CP19 concern only the displayed auxiliary vacuum law for a fixed hole.

Fix finite disjoint \(S,T\), \(K=S\cup T\). Sample the two VS colors \((a_0,b_0)\) with law \(P^0\otimes P_U^0\). This is the law of two independent full-lattice vacua conditioned on \(E_K\) in their second color. For every fixed finite set of marks \(W\), the complete components of their full positive union are finite almost surely, because this already holds under \(P^{0,0}\) and conditioning is on an event of positive probability. The finite-volume quantitative version is

\[
 (P_N^0\otimes P_{H_N\setminus K}^0)
       \{\exists x\in W:C_x\not\subset\Lambda_L\}
 \le\frac{P_N^{0,0}\{\exists x\in W:C_x\not\subset\Lambda_L\}}
           {p_N(K)}
 \le\frac{e^{J|F_K|}C_W}{L}
 \tag{CP20}
\]

for large enough \(L,N\). The restricted union on \(U\) has components contained in these full components. Hence the same bound suffices for its components meeting \(W\). This uses two currents at a time only.

Let \(W\) be the exterior vertex neighbors of \(K\). The parity set \(q_S(a_0+b_0)\) in VS5 lies in this **finite** set. Define an event-bearing record consisting of the two integer counts on \(F_K\), together with all complete two-colored components of the restricted union on \(U\) meeting \(W\). Edges of the second color on \(F_K\) are zero. On \(U\) the component boundary counts in both colors are zero. This is a countable finite record almost surely.

Finite-edge full-count convergence under CP18, followed by truncation using CP20, gives total variation of this record from \(H_N\) to \(\mathbb Z^3\). The record determines both tests in VS6: a direct positive \(S\)--\(T\) edge, and whether a restricted component contains an odd number of \(q_S\) vertices. Components not meeting \(W\) contain none of these vertices and are irrelevant. Isolated vertices of \(W\) are retained. Thus the actual VS event, defined by exactly the same parity criterion on the limiting restricted components, satisfies

\[
 (P_N^0\otimes P_{H_N\setminus K}^0)(\mathcal O_{S,T})
 \longrightarrow (P^0\otimes P_U^0)(\mathcal O_{S,T}).
 \tag{CP21}
\]

Every component used in the parity feasibility test is finite. The finite spanning-tree characterization of admissibility therefore remains valid, without invoking a parity construction on an infinite component. Combining finite VS9, CP10 and CP21 proves the literal probability representation

\[
 \boxed{h(S,T)=(P^0\otimes P_U^0)(\mathcal O_{S,T}).}
 \tag{CP22}
\]

The event still is VS's parity obstruction; it has not become the event of any positive connection between \(S\) and \(T\).

Finally retain the actual two-sourced avoidance record without renormalizing, and conditionally on its finite component labels \(S,T\) attach two independent copies of the mixed-domain vacuum experiment. This defines the infinite auxiliary submeasure \(\Xi\) of total mass \(1-\delta\). The kernel is measurable because its conditioning index \((S,T)\) is countable and every \(p(S\cup T)>0\).

One can pass more than just its scalar masses. For a countable base measure \(\lambda_N\to\lambda\) in \(\ell^1\) and probability record kernels \(K_N(x,\cdot)\to K(x,\cdot)\) in \(\ell^1\) for each fixed \(x\),

\[
 \|\lambda_NK_N-\lambda K\|_1
 \le\|\lambda_N-\lambda\|_1
   +\sum_x\lambda(x)\|K_N(x,\cdot)-K(x,\cdot)\|_1\to0.
 \tag{CP23}
\]

The sum converges by dominated convergence with bound two. Apply CP23 to the native complete record and two independent copies of the event-bearing record above. This proves total variation of the augmented **finite records**, including both obstruction indicators. It does not assert global total variation of the added currents on all lattice edges, or finiteness of the union of the four added currents.

Conditional independence and CP15, CP22 give the full critical version of VS12:

\[
 \boxed{\Xi(\mathcal O_1)=\varepsilon_C,\quad
 \Xi(\mathcal O_1\cap\mathcal O_2)=\mathcal D_C,\quad
 \Xi(\mathcal O_1\cup\mathcal O_2)=A-\delta.}
 \tag{CP24}
\]

These are identities of masses on the declared auxiliary law, with the original two-sourced base experiment unchanged. They do not identify its individual auxiliary records with SC's three-current extra-event records.

## 6. Removing the Gaussian source cutoff after the outer limit

The preceding sections first fixed a finite source. Now let \(0\ne w\ge0\) belong to \(\ell^1(\mathbb Z^3)\), and choose increasing finite cubes with \(w^{(M)}=w\mathbf1_{\Lambda_M}\ne0\). All currents and spins in this section already live in the limiting critical free state. Put \(V_M=\mu(X_{w^{(M)}}^2)\), \(V=\mu(X_w^2)\). Nonnegative correlations and absolute summability give \(V_M\uparrow V\), with \(0<V\le\|w\|_1^2\).

The full ordered mark law is \(\pi_w(a,b)=w_aw_b g(a,b)/V\). Its cutoff law is exactly this probability conditioned on both marks lying in \(\Lambda_M\). Consequently

\[
 d_{\rm TV}(\pi_{w^{(M)}},\pi_w)=1-\frac{V_M}{V},\qquad
 d_{\rm TV}(\pi_{w^{(M)}}^{\otimes2},\pi_w^{\otimes2})
 =1-\left(\frac{V_M}{V}\right)^2.
 \tag{CP25}
\]

The second equality is for the **two independently chosen source pairs**, not for independent shared components. Applying the unchanged conditional current kernel cannot increase these distances. This holds equally for the two-, three-, and four-current experiments. For the shared experiment the kernel is exactly \(P^{a\triangle b}\otimes P^0\otimes P^{c\triangle d}\), with its shared \(n_1\) used in both component maps. Every fixed-mark kernel already has finite components; their countable mixture has finite components almost surely and its record laws converge in total variation by CP25.

This also passes \(\Xi\): append the same fixed-set auxiliary kernels after the actual two-sourced record. They do not depend on the source cutoff. Its finite event-bearing records and obstruction masses thus converge by data processing or CP23.

For the target itself, write \(W=\|w\|_1\) and \(d_M=\|w-w^{(M)}\|_1\). Then

\[
 \|X_w-X_{w^{(M)}}\|_\infty\le d_M,
 \quad |V-V_M|\le2Wd_M,
 \quad |\mu(X_w^4)-\mu(X_{w^{(M)}}^4)|\le4W^3d_M.
 \tag{CP26}
\]

Thus the cutoff fourth defects converge to the physical full-source defect. The probabilities and countable laws converge at the same time, so all identities CP5–CP6, CP12–CP17 and CP22–CP24 hold for the full source. For fixed finite \(S\), the internal weight \(B_{w^{(M)}}(S)\) equals \(B_w(S)\) once the cutoff contains \(S\); hence CP12 is unchanged, with the full \(V\). Affinity continuity follows again from CP16, with the same separate treatment of zero limiting avoidance mass.

For \(w_x=e^{-|x|^2/(2R^2)}\) at any fixed real \(R>0\), all these assumptions hold. No source-diameter-uniform FE constant, full-sequence scaling-limit assertion, or exchange of \(M,N,R\) limits has entered the argument.

## 7. Original-graph prediction: the limiting step in SC28

This paragraph concerns passage of the already credited finite inequalities, not a new proof of the hard-pin or DSS comparisons. Let the spin sample used for prediction be independent of the component geometry. For fixed finite \(C\) and finite source \(w\),

\[
 \mathscr P_{N,w}(C)
 =\sum_{\eta\in\{\pm1\}^{C}}
   \frac{\mu_N(X_w\mathbf1_{\{\sigma_C=\eta\}})^2}
        {\mu_N(\sigma_C=\eta)}.
 \tag{CP27}
\]

Every finite-volume single-site conditional probability is at least \(c_J=(1+e^{12J})^{-1}>0\). Conditioning successively gives \(\mu_N(\sigma_C=\eta)\ge c_J^{|C|}\). The same lower bound survives the finite-spin limit. Consequently CP27 converges to \(\mathscr P_w(C)=\mu[\mu(X_w\mid\sigma_C)^2]\). Also \(0\le\mathscr P_{N,w}(C)/V_{N,w}\le1\). The convergence of the random full component law \(q_N\) and CP14 therefore pass the average prediction under \(Q_w\) at finite support.

For the subsequent full-source cutoff, conditional expectation is an \(L^2(\mu)\) contraction, so uniformly over all finite \(C\),

\[
 |\mathscr P_w(C)-\mathscr P_{w^{(M)}}(C)|
 \le(\|X_w\|_2+\|X_{w^{(M)}}\|_2)
        \|X_w-X_{w^{(M)}}\|_2
 \le2Wd_M.
 \tag{CP28}
\]

Together with the single-pair part of CP25 and \(V_M\to V>0\), this passes the normalized average \(\bar b_C\). SC28 consequently holds in the actual full critical source law:

\[
 \delta\le\bar b_C\le A
 =\delta+2\varepsilon_C-\mathcal D_C
 \le\delta+2\varepsilon_C-\frac{\varepsilon_C^2}{1-\delta}
 \quad(\delta<1).
 \tag{CP29}
\]

If the independently adopted critical SPC8 stopping-core interface and its actual set containment are invoked, combining them with CP29 gives exactly SC29 in that same limiting law. This note does not re-audit the full stopping algorithm or prove a new stopping capacity lower bound. The current task's new shared full-component law is justified by CP1–CP3, not merely by quoting SPC's summary.

## 8. What this resolves and what remains

There is no remaining fixed-source or fixed-real-Gaussian-scale passage gap for SC's actual shared three-current avoidance law, the three countable avoidance measures, their affinity and bounded cost moments, or VS's declared mixed-domain obstruction experiment, under the stated adopted finite and critical inputs. The potential obstruction caused by unbounded \(r_N^2\) is avoided by passing the actual measures separately; fixed-set positivity is supplied by CP8–CP10; the pair13 issue is paid by the arbitrary-two-source FE theorem.

What remains is quantitative. These constructions do not prove \(A_R\le K\delta_R\) with a useful uniform constant, \(\varepsilon_{C,R}=O(\delta_R)\), a positive capacity of the actual stopped pool, or a positive fourth-defect floor. In the declared auxiliary law the unpaid comparison is still \(\Xi_R(\mathcal O_1\cup\mathcal O_2)\le(K-1)\delta_R\). Nor do these fixed-scale identities prove pure-power normalization, full-sequence convergence, a non-Gaussian field limit, or the requested complete conformal covariance.

All source units retain their own authorship and scope. Reading an adopted proof or its review supplies evidence for its use; it does not create another independent review vote for that ancestor. The current extension requires its own non-author review before being described as independently reviewed.
