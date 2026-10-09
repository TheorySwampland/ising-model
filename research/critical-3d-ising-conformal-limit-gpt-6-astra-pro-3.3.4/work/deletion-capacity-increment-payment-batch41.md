# Paying the cross response of two vacuum components

Ising 3.3.4. Author: /root/audit_native. Analytic continuation of the frozen TCM theorem; original problem OPEN. This manuscript changes no earlier object or repository file. Full independent nonauthor review is pending.

The result pays a genuine part of TCM's two-component remainder under its actual double-vacuum law. The remaining quantity is the positive increase of one component's source capacity after deleting the other. It is smaller than the previous remainder, and the difference costs at most \(24V^2F_*^3\). A finite plaquette rules out discarding the remaining increase by a pointwise monotonicity claim. Its annealed scale bound, and hence a uniform proper-Q third moment, remain unproved.

Root suggested investigating mixed deletion or first-contact structure while retaining the two dependent vacuum components, and later selected this completed result for a separate manuscript after receiving the identities and constants. Native formed and checked the new decomposition, conditional contractions and example. Root supplied none of those formulas or estimates and is not designated this manuscript's independent reviewer. Earlier source authors and reviewers retain their separate roles.

## 1. Models, responses and the inherited remainder

Initially \(G\) is a finite connected loopless graph with positive finite ferromagnetic couplings, free boundary and zero field. Its induced deletion graphs may be disconnected. Let \(w\ge0\) be nonzero, with physical sites retained in all ordered sums. Write
\[
 X=\sum_z w_z\sigma_z,\quad V=E_GX^2,\quad
 F_z=E_G(X\sigma_z),\quad F_*=\max_zF_z,\quad
 S_z=E_G(X^3\sigma_z),\quad c=E_GX^4/V^2\in[1,3].
 \tag{DCI1}
\]
For any induced subgraph \(H\subseteq G\), use the restricted source \(w|_H\), and set \(X_H=\sum_{z\in H}w_z\sigma_z\), \(V_H=E_HX_H^2\), \(F_z^H=E_H(X_H\sigma_z)\), and \(S_z^H=E_H(X_H^3\sigma_z)\). Both responses are extended by zero for \(z\notin H\). An empty graph or a graph with zero restricted source causes no division by its variance.

For \(D\subseteq H\), define
\[
 \Delta_D^H F_z=F_z^H-F_z^{H\setminus D},\qquad
 \Delta_D^H S_z=S_z^H-S_z^{H\setminus D},\qquad
 \mathcal J_H(D)=\sum_{z\in H}w_z
             \Delta_D^H F_z\,\Delta_D^H S_z.
 \tag{DCI2}
\]
Deletion removes vertices and all their incident edges and drops their source weights. GKS coefficient by coefficient gives nonnegative response drops, including \(z\in D\). The usual four-spin Lebowitz inequality gives
\[
 S_z^H\le3V_HF_z^H,\qquad
 0\le\mathcal J_H(D)\le3V_H^2\max_zF_z^H
                  \le3V^2F_* .
 \tag{DCI3}
\]
The middle expression can simply be interpreted as zero when the restricted source is zero. All elementary comparisons below are undivided.

Write \(g_H(A)=E_H\sigma_A\) and \(Z_H^A=\sum_{\partial n=A}\prod_{e\in E(H)}J_e^{n_e}/n_e!\). Thus \(g_H(A)=Z_H^A/Z_H^0\). Let \(P_G^{A,B}\) denote independent **integer** currents with feasible even sources \(A,B\). Source labels are reduced modulo two; physical root positions are not removed when labels cancel. Under the same pair \(P_G^{0,0}\), let \(C_u\) be the complete component of u in the positive-support union, including singleton seeds. For each complete component \(C\), let \(m(C)=\sum_{u\in C}w_u\). TCM's precise nonnegative remainder is
\[
 \Xi_G(w)=E_G^{0,0}
   \sum_{\substack{C,D\ {\rm complete}\\C\ne D}}
       m(C)m(D)
       [\mathcal J_G(C\cup D)-\mathcal J_G(C)-\mathcal J_G(D)]_+ .
 \tag{DCI4}
\]
Pairs of components are ordered. The positive part follows the original five-source sums, as proved in TCM; it is not taken separately for each source tuple.

The original proper law has four ordered physical marks and conditional currents
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}
                         {cV^2},\qquad
 (n_1,n_2)\mid(a,b,x,y)\sim P_G^{abxy,0}.
 \tag{DCI5}
\]
Let \(K_a,K_b\) be its complete union components and \(M_a=\sum_{u\in K_a}w_u\), \(M_w=M_a+M_b\). TCM19, with its independent complete review, established
\[
 E_QM_a^3\le\frac{66}{c}F_*^3+\frac{\Xi_G(w)}{cV^2},
 \qquad
 E_QM_w^3\le\frac{528}{c}F_*^3+\frac{8\Xi_G(w)}{cV^2}.
 \tag{DCI6}
\]
The old switched five-mark law \(\Pi\) is not Q and is not used for a moment estimate here. Nor is the auxiliary double-vacuum law in DCI4 identified with Q. The unchanged inherited comparison DCI6 is the interface between them.

## 2. Conditioning on a complete vacuum component

Fix a vertex u and a possible vertex set \(C\) with \(P_G^{0,0}(C_u=C)>0\), and put \(H=G\setminus C\). Conditionally on this event, the restrictions of the two currents to H are exactly independent vacuum integer currents on H:
\[
 \operatorname{Law}\big((n_1|_{E(H)},n_2|_{E(H)})\mid C_u=C\big)
          =P_H^{0,0}.
 \tag{DCI7}
\]
Here is the full partition-factor reason. On the event, both currents are zero on every edge from C to H. Both internal restrictions on C have empty boundary, and their positive-support union connects all vertices of C to u. The constrained sum of their internal factorial weights is a factor \(A_C\) independent of the exterior configuration. A crossing edge with count zero contributes exactly one to the unnormalized integer weight. The exterior weights have unrestricted empty boundary and partition factor \((Z_H^0)^2\). Thus the event weight is \(A_C(Z_H^0)^2/(Z_G^0)^2\); conditioning cancels this factor and leaves \(P_H^{0,0}\). It is unnecessary to condition on the precise internal counts. This also covers \(C=\{u\}\), and an empty or disconnected H.

For \(v\notin C\), its component in the original configuration is consequently its full \(P_H^{0,0}\) component. In particular, for a nonnegative function \(\Phi\) of disjoint sets,
\[
 E_G^{0,0}\!\sum_{C\ne D}m(C)m(D)\Phi(C,D)
 =\sum_u w_u E_G^{0,0}
       \left[\sum_{v\notin C_u}w_v
                   E_{G\setminus C_u}^{0,0}
                        \Phi(C_u,C_v^{\,G\setminus C_u})\right].
 \tag{DCI8}
\]
The inner expectation is the actual conditional exterior law from DCI7. It is not an independent full-G replacement for a second component. Edges from C to D may exist in G. Their observed integer counts are zero, but their original spin couplings have not thereby become zero in \(\mathcal J_G\); deletion in H is explicit.

## 3. One-component response identities with all repeats

We use an established one-hit switching mechanism, spelling out its contraction for these responses. On any finite induced graph H with the restricted nonnegative source, and for \(v,z\in H\),
\[
 E_H^{0,0}\Delta_{C_v}^H F_z=F_v^H G_{vz}^H .
 \tag{DCI9}
\]
To see the physical-root convention, for any formal even tuple with XOR source A and physical set \(R_A\), complete-component factorization gives
\[
 g_H(A)-E_H^{0,0}
       [\,\mathbf1_{\{C_v\cap R_A=\varnothing\}}\,
                        g_{H\setminus C_v}(A)\,]
 =g_H(A)P_H^{A,0}\{v\leftrightarrow R_A\}.
 \tag{DCI10}
\]
Correlations at a missing site are never evaluated: the whole retained term is zero unless all physical roots lie outside the deleted set. For infeasible A both sides are defined as zero before any sourced probability is introduced. Indeed every retained correlation is then zero by GKS or component parity. This is an undivided identity on disconnected H.

For \(A=a\triangle z\) and \(R_A=\{a,z\}\), the pair-source current forces a and z into the same component; if \(a=z\), the connection is trivial and the physical root is still present. One-hit switching gives
\[
 g_H(a\triangle z)\,P_H^{az,0}\{v\leftrightarrow a\}
                      =G_{av}^H G_{vz}^H.
 \tag{DCI11}
\]
If a,z are in different graph components, both undivided sides are zero. Multiplication by \(w_a\) and summation proves DCI9 without assuming distinct sites.

For the cubic response put \(D_{vz}^H=E_H(X_H^2\sigma_v\sigma_z)\). Apply DCI10 to the four formal positions \((b,z,x,y)\), and union-bound over those four positions **with multiplicity**. For each selected physical position r, switching gives the undivided expression \(G_{vr}^H g_H(bzxy\triangle v\triangle r)\). The r=z sum is \(G_{vz}^H S_v^H\); each of the other three position sums is \(F_v^H D_{vz}^H\). Hence
\[
 \begin{split}
 E_H^{0,0}\Delta_{C_v}^H S_z
 &\le G_{vz}^H S_v^H+3F_v^H D_{vz}^H\\
 &\le6V_HF_v^H G_{vz}^H+6F_z^H(F_v^H)^2 .
 \end{split}
 \tag{DCI12}
\]
The second line uses \(S_v^H\le3V_HF_v^H\) and \(D_{vz}^H\le V_HG_{vz}^H+2F_v^HF_z^H\). Repetitions, including four marks whose XOR source is empty, remain valid union overcounts. If the source is infeasible, a switched term can be nonzero only when v and r lie in the same component; toggling those two sites cannot repair an odd-source component elsewhere. Thus the undivided convention is consistent term by term and no \(0/0\) is hidden.

For later use, sum DCI9 and DCI12 over v with its physical weight. Since \(F_v^H\le F_*\), \(V_H\le V\), \(F_z^H\le F_z\), and \(\sum_vw_vF_v^H=V_H\), we have, with zero extension outside H,
\[
 \begin{split}
 \sum_{v\in H}w_vE_H^{0,0}\Delta_{C_v}^H F_z
      &\le F_*F_z,\\
 \sum_{v\in H}w_vE_H^{0,0}\Delta_{C_v}^H S_z
      &\le12VF_*F_z .
 \end{split}
 \tag{DCI13}
\]
These are deterministic bounds for each possible H. They therefore apply after conditioning on \(C_u=C\), without changing that component's distribution.

## 4. Exact decomposition and the paid constant 24

For disjoint sets C,D put \(H=G\setminus C\), and define
\[
 \mathcal X_G(C,D)=\sum_z w_z\left[
       \Delta_C^G F_z\,\Delta_D^H S_z
      +\Delta_C^G S_z\,\Delta_D^H F_z\right]\ge0.
 \tag{DCI14}
\]
All H-responses are still zero outside H. Telescoping each response gives \(\Delta_{C\cup D}^G F=\Delta_C^G F+\Delta_D^H F\) and the same identity for S. Expanding the product in DCI2, including sites in C or D, proves
\[
 \mathcal J_G(C\cup D)-\mathcal J_G(C)-\mathcal J_G(D)
   =\mathcal X_G(C,D)+\mathcal J_{G\setminus C}(D)-\mathcal J_G(D).
 \tag{DCI15}
\]
The \(\Delta_D^H F\,\Delta_D^H S\) term is exactly \(\mathcal J_H(D)\), with its restricted physical source. This is not an assumption of submodularity of any correlation or of a sign for a mixed derivative.

Define the remaining quantity on the same complete components:
\[
 Y_G(w)=E_G^{0,0}\sum_{C\ne D}m(C)m(D)
                    [\mathcal J_{G\setminus C}(D)-\mathcal J_G(D)]_+ .
 \tag{DCI16}
\]
This is again an ordered sum. Because \(x\ge0\) implies \(d_+\le(x+d)_+\le x+d_+\), DCI14–15 immediately give \(Y_G(w)\le\Xi_G(w)\), and the opposite comparison with an added cost \(E^{0,0}\sum_{C\ne D}m(C)m(D)\mathcal X_G(C,D)\).

Here is that cost without suppressing either observer sum. For the first term of \(\mathcal X\), condition on \(C_u\), apply DCI7 and the second line of DCI13, then average over the original u-component:
\[
 \begin{split}
 T_1
 &=\sum_u w_u E_G^{0,0}\sum_z w_z\Delta_{C_u}^G F_z
       \sum_{v\notin C_u}w_v
          E_{G\setminus C_u}^{0,0}\Delta_{C_v}^{G\setminus C_u}S_z\\
 &\le12VF_*\sum_z w_zF_z
                \sum_u w_u E_G^{0,0}\Delta_{C_u}^G F_z\\
 &\le12VF_*^2\sum_z w_zF_z^2
 \le12V^2F_*^3 .
 \end{split}
 \tag{DCI17}
\]
The penultimate step uses DCI9 on G; the last uses \(\sum_z w_zF_z^2\le F_*V\). Both uses are on their specified vacuum laws.

For the other term, first use the first line of DCI13 in the conditional exterior; then use the second line on G for the u-sum:
\[
 \begin{split}
 T_2
 &=\sum_u w_u E_G^{0,0}\sum_z w_z\Delta_{C_u}^G S_z
       \sum_{v\notin C_u}w_v
          E_{G\setminus C_u}^{0,0}\Delta_{C_v}^{G\setminus C_u}F_z\\
 &\le F_*\sum_z w_zF_z
                 \sum_u w_u E_G^{0,0}\Delta_{C_u}^G S_z\\
 &\le12VF_*^2\sum_z w_zF_z^2
 \le12V^2F_*^3 .
 \end{split}
 \tag{DCI18}
\]
Every factor \(w_u,w_v,w_z\) remains present until its displayed contraction. No independent-component comparison, maximal spin coupling, or \(\Pi\)-moment was used. Together these calculations prove
\[
 \boxed{\quad Y_G(w)\le\Xi_G(w)\le
                   Y_G(w)+24V^2F_*^3.\quad}
 \tag{DCI19}
\]
Combining with the inherited actual-Q inequality DCI6 yields
\[
 \boxed{E_QM_a^3\le\frac{90}{c}F_*^3+\frac{Y_G(w)}{cV^2}},
 \qquad
 \boxed{E_QM_w^3\le\frac{720}{c}F_*^3+\frac{8Y_G(w)}{cV^2}}.
 \tag{DCI20}
\]
These are not uniform third-moment conclusions: \(Y_G\) has not been bounded at the required scale. However, \(Y_G=O(V^2F_*^3)\) and \(\Xi_G=O(V^2F_*^3)\) are now equivalent upper-bound tasks up to the explicit paid constant. The new remaining term has a narrower meaning than an arbitrary two-component interaction.

## 5. A finite plaquette excludes pointwise capacity monotonicity

Use four sites a,c,z,d and precisely the four square edges a–c, c–z, z–d, d–a. All have tangent \(t=\tanh J\in(0,1)\). This finite graph embeds as a nearest-neighbor cubic plaquette, but it is not asserted to be a typical or an NS-reachable residual graph of the full critical lattice.

First take \(w_a=w_z=1\), \(w_c=w_d=0\), and the deterministic deletion sets \(C=\{c\}\), \(D=\{d\}\). The observed components to be used below are the vacuum components rooted at c and d, not at the weighted roots a,z. Here \(X=\sigma_a+\sigma_z\), so \(X^3=4X\) identically. A direct high-temperature expansion of the four-cycle gives
\[
 g=G_{az}=\frac{2t^2}{1+t^4},\qquad
 \mathcal J_G(D)=8(g-t^2)^2,\qquad
 \mathcal J_{G\setminus C}(D)=8t^4.
 \tag{DCI21}
\]
Indeed, deleting d leaves the path a–c–z with correlation \(t^2\). Each of the two positively weighted z-indices a,z has first-response drop \(g-t^2\) and cubic-response drop four times this amount. On \(G\setminus\{c\}\), the remaining path a–d–z has correlation \(t^2\); deleting d disconnects its endpoints and makes their correlation zero. These observations give both capacities in DCI21 with no enumeration program. Consequently
\[
 \mathcal J_{G\setminus C}(D)-\mathcal J_G(D)
      =\frac{32t^8}{(1+t^4)^2}>0 .
 \tag{DCI22}
\]
At these initial weights \(m(C)m(D)=0\). Thus DCI22 alone is a pointwise capacity example, not a positive weighted contribution to Y.

Now assign \(w_c=w_d=\epsilon>0\), keeping \(w_a=w_z=1\) and the same fixed t. Each capacity is a finite polynomial in the four weights, with fixed finite-graph spin correlations as coefficients. Continuity therefore preserves DCI22's strict sign for all sufficiently small positive \(\epsilon\). Under the actual double-vacuum integer law, the event that **both integer currents vanish on every edge** has probability \((Z_G^0)^{-2}>0\). On that event every component is a singleton, in particular \(C_c=C\), \(C_d=D\), and \(m(C)m(D)=\epsilon^2>0\). The ordered pair \((C_c,C_d)\) consequently makes a strictly positive contribution to Y. This uses full integer zero counts, not merely even parities.

The example refutes the universal pointwise claim \(\mathcal J_{G\setminus C}(D)\le\mathcal J_G(D)\), even for two distinct complete vacuum components of a finite cubic plaquette with strictly positive source weights. It does not give a lower bound on Y at Gaussian critical scales, an annealed obstruction to DCI20's desired estimate, an original-Q counterexample, or any macroscopic frequency assertion.

## 6. Fixed-source critical passage and all real Gaussian scales

Use the exact critical homogeneous nearest-neighbor Ising state on \(\mathbb Z^3\), exhausted by connected free boxes. The adopted KS §2 and critical-rooted §§3–4 give the actual laws for fixed finite even source pairs, almost-sure finiteness of their complete decorated components, finite-edge perturbation limits, and TV convergence of finitely many complete rooted support data. These are the same reviewed inputs used by TCM. Their external critical continuity/nonpercolation dependencies remain inherited at that established depth, not newly reviewed as whole primary papers here.

For a fixed observer u, each positive-mass finite datum \(C_u=C\) has zero integer crossing counts. The finite conditional factorization DCI7 passes for exterior cylinder events by ordinary cylinder convergence and division by that positive event probability. It gives the genuine double-vacuum law on \(\mathbb Z^3\setminus C\), not a full-G law and not a statement about zero-probability data. No total-variation convergence of the entire infinite current configuration is claimed.

One can pass all estimates without requiring any uniformity over random C. First fix a finite source support and finitely many observer sites. The joint complete datum \((C_u,C_v)\) is a.s. finite. Each such finite atom is a cylinder; its probability converges, and the countable limiting distribution has total mass one. The resulting rooted-data TV and the finite-edge perturbation limit imply convergence of every response and capacity on each fixed atom, including the nested deletion \(G\setminus(C\cup D)\). A finite set of atoms with almost full probability then gives convergence for bounded capacity expressions. This covers \(\Xi\), Y, and \(\mathcal X\); it does not assume monotonicity of their signed integrands.

For each fixed real \(R\ge1\), take the full source
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad W_R=\sum_z w_R(z)<\infty,
 \qquad \lambda_R=\sum_z w_R(z)G_{0z}.
 \tag{DCI23}
\]
Remove the finite source and observer cutoffs after the preceding limits. Responses are absolutely convergent polynomials of degrees one and three in w, with bounded correlation coefficients. For example \(0\le\mathcal J_H(D)\le W_R^5\); the positive part in Y is bounded by \(\mathcal J_H(D)\), and its component-pair weights sum to at most \(W_R^2\). Thus \(W_R^7\) bounds Y at this fixed R, while analogous fixed multiples of \(W_R^7\) dominate \(\Xi\) and the two cross terms. This gives the needed fixed-R dominated passage, with all physical repeats, rather than a scale-uniform integrability assertion. Complete fixed-source Q-root data pass by the same input; \(M_a\le W_R\) and the summable four-mark weights pass the original-Q moment and its positive normalizer.

Before these limits, finite-box responses with truncated source are bounded by the full critical responses. The existing Gaussian convolution maximum gives \(F_{R,z}\le F_{R,0}=\lambda_R\); hence the finite \(F_*\) in the paid constants may be replaced by \(\lambda_R\) before taking limits. Write \(Y_R,\Xi_R\) for the actual critical double-vacuum quantities with all full Gaussian responses and complete components. For every fixed real \(R\ge1\) the conclusions are
\[
 \boxed{Y_R\le\Xi_R\le Y_R+24V_R^2\lambda_R^3},
 \qquad
 \boxed{E_{Q_R}M_a^3\le\frac{90}{c_R}\lambda_R^3
                         +\frac{Y_R}{c_RV_R^2}},
 \tag{DCI24}
\]
and \(E_{Q_R}M_w^3\le720\lambda_R^3/c_R+8Y_R/(c_RV_R^2)\). All exhaustion and source-cutoff limits have been completed separately at each R before R varies. There is no H-family restriction, unproved exponent, regular-variation premise, fixed-ratio outer box, or source-uniform path-tilt constant.

## 7. Attribution and the remaining task

The standard single-component source avoidance and one-hit switching mechanisms, positivity/Lebowitz bounds, actual-Q second moment, TCM comparison and critical rooted-data passage are retained inputs. The new work is the ordered deletion-capacity decomposition DCI15, the two original conditional contractions DCI17–18, the paid comparison DCI19, and the strictly local DCI21–22 monotonicity calibration. The proof does not require a general higher-observer chain inequality.

What remains is a genuine joint-law estimate
\[
 E_{\rm critical}^{0,0}\sum_{C\ne D}m(C)m(D)
       [\mathcal J_{\mathbb Z^3\setminus C}(D)
                        -\mathcal J_{\mathbb Z^3}(D)]_+
       \ \le\ C V_R^2\lambda_R^3
\]
with a constant independent of R. Neither GKS nor DCI22 gives it. The capacity increase includes the effect of cross edges between C and D and all other changes in the source responses; DCI15 includes those effects exactly, with no separate-edge disjointness assumption.

This manuscript proves no uniform third moment, uniform integrability of \((M_w/\lambda_R)^2\), inverse-source time payment, removal of retained flags, positive macroscopic capture, non-Gaussian amplitude, scale-limit uniqueness or conformal covariance. All previous frozen objects remain untouched. Mathematical programs, enumeration, simulation, symbolic computations, old checker runs and received-helper execution are zero; metadata alone uses the author's own uv run --no-project python invocation.
