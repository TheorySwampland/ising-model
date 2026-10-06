# Local vacuum replacement under the complete surplus-selected law

Research date: 2026-10-06 UTC. Independent unit 3.3.2, interaction branch of batch 16. This is a new manuscript; all earlier unit and peer manuscripts remain unchanged and equal-status sources. The prescribed model is the critical free, zero-field, nearest-neighbor Ising state on Z³. The fixed pure-power, full-sequence, non-Gaussian conformal-limit proposition remains open.

## 1. Result and the law it actually compares

The new double-vacuum screen in the independently reconstructed RS manuscript gives a full-count local/exterior coupling for one original vacuum current. Surplus selection changes the density of that experiment. The present proof keeps that change exactly and bounds it using the original nonroot-component boundary estimate, before any Taylor or source normalization is discarded.

Let E_* be a finite edge template with endpoint set A_* contained in Λ_r. At the actual selected occurrence u=p_I, compare its original vacuum counts on u+E_* with a fresh independent vacuum template. Both laws retain the same joint base record consisting of the complete ordered source list, the selected index, the entire original sourced current, and the original vacuum counts on every edge not entirely inside u+Λ_s. The reference preserves this base marginal exactly. In particular the exterior of the original total is retained, since it is the sum of two records in the base.

For integers s>r+2 and real d≥s, the comparison proved below is

\[
 D_N(z)\|Q_{N,z}-Q^{\rm ind}_{N,z}\|_{\rm TV}
 \le C_Zz^4\left[
 \min\left\{1,\frac{|A_*|}{s-r-1}\right\}
 +\frac{(1+s)^2\chi_N}{N^3}
 +\frac{(1+d)^3}{N^3}\right],\qquad 0<z\le Z.
 \tag{SV1}
\]

Here TV is one half of the total-variation norm of an equal-mass signed measure. The probabilities, normalizers and source weights are defined explicitly below. Every integer count is retained; the comparison permits arbitrary bounded measurable joint tests of the local record and the full specified base. A source-only exponential weight, and hence every fixed polynomial in the source order and cloud, obeys the same bound with a changed constant.

For a fixed template, s=d=⌊N^{1/3}⌋ gives O_Z(z⁴N^{-1/3}). For a template contained in radius N^γ with O(N^{3γ}) endpoints, s=d=⌊N^{γ+1/3}⌋ gives O_Z(z⁴N^{2γ-1/3}) when 0≤γ<1/6. These errors are integrable in dN/N. The coefficient D_N is essential to the theorem. The comparison leaves the source-position marginal unchanged and does not estimate the source-position covariance in RP20.

## 2. Exact finite currents, occurrences, and selection

First work on a finite connected free graph Γ with positive finite couplings J_e. Write

\[
 w_\Gamma(n)=\prod_{e\in E(\Gamma)}\frac{J_e^{n_e}}{n_e!},\quad
 Z_A=\sum_{\partial n=A}w_\Gamma(n),\quad
 g_A=Z_A/Z_0,\quad
 \mu_A(n)=Z_A^{-1}w_\Gamma(n)\mathbf1_{\{\partial n=A\}}.
 \tag{SV2}
\]

The source f≥0 has finite support. Every required translated window and incident edge lies in Γ. Put

\[
 v_f=\langle(f\cdot\sigma)^2\rangle,\quad M_f(z)=\langle e^{zf\cdot\sigma}\rangle,
 \quad D_f=z^2v_f-zM_f'/M_f,\quad W_f=M_fD_f.
 \tag{SV3}
\]

For an ordered even list P=(p_1,…,p_m), use A(P)=△_j{p_j}, retain all repeated occurrences, and set α_f(P)=z^m\prod_j f(p_j)/m!. Conditional on P take

\[
 n_{\rm s}\sim\mu_{A(P)},\qquad n_{\rm v}\sim\mu_0,
 \qquad n'_{\rm v}\sim\mu_0
 \quad\hbox{independently},\qquad T=n_{\rm s}+n_{\rm v}.
 \tag{SV4}
\]

The third current is an auxiliary vacuum; it is never inserted into the original physical total T. For every occurrence index I let c_I(T) count all occurrences in the component of p_I in T, and set ρ_I(T)=c_I(T)-2. Each such component has even occurrence count, including coincident labels, so 0≤ρ_I≤m-2. When m=2, ρ_I=0 identically.

Use the finite, unnormalized augmented measure notation

\[
 \mathcal U_f(H)=
 \sum_{\substack{m\ge4\\m\ {\rm even}}}\frac{z^m}{m!}
 \sum_P\Bigl(\prod_jf(p_j)\Bigr)g_{A(P)}
 \sum_{I=1}^m E_{\mu_{A(P)}\otimes\mu_0\otimes\mu_0}[H(P,I,n_{\rm s},n_{\rm v},n'_{\rm v})].
 \tag{SV5}
\]

The actual selected law, with the independent auxiliary current appended, is

\[
 \widehat{\mathcal R}_{f,z}(H)=W_f^{-1}\mathcal U_f(\rho_I H).
 \tag{SV6}
\]

Its marginal without n'_v is the original complete surplus law. For clarity, the identity \(\mathcal U_f(\rho_I)=W_f\) follows from ordinary pair switching:
\(g_AE\rho_I=\sum_{j\ne I}G(p_I,p_j)g_{A\triangle\{p_I\}\triangle\{p_j\}}-g_A\).
Sum I, then the full even Taylor series. The first term is z²v_fM_f and the second is zM'_f. No event probability or moment estimate replaces W_f. If W_f=0, all unnormalized assertions below remain valid; the selected probability is used only when W_f>0, as holds in the present nontrivial Ising setting for z>0.

Let u=p_I, B=B_{u,s}=u+Λ_s, and

\[
 E_{\rm ext}(B)=\{e:e\not\subset B\},\quad
 Y=(P,I,n_{\rm s},n_{\rm v}|_{E_{\rm ext}(B)}),\quad
 L=n_{\rm v}|_{u+E_*},\quad L'=n'_{\rm v}|_{u+E_*}.
 \tag{SV7}
\]

Count vectors on u+E_* are identified with the template E_* by translation. Q_f is the law of (Y,L) under (SV6). The reference Q_f^ind is the law of (Y,L') under the same (SV6). Thus

\[
 Q_f^{\rm ind}(dY,d\ell)
 =(Q_f)_Y(dY)\,\omega_{\Gamma,u,E_*}(d\ell),
 \tag{SV8}
\]

where ω_{Γ,u,E_*} is the original finite-Γ vacuum marginal at u+E_*. This kernel can depend on u in finite volume. Translation invariance is imposed only after the prescribed infinite critical limit. Both laws have exactly the same base marginal and total mass one. Their restrictions to a source-only event have the same mass without renormalizing that event.

The base includes the entire original sourced current, not just its exterior. It includes the original total exterior by addition, but does not include the vacuum internal counts on all of B. An arbitrary observable of the full original total that reads those omitted internal counts is not declared to be a base observable.

## 3. A fixed-window, weight-preserving vacuum swap

Let U=n_v+n'_v, let C be the union of its positive-support components meeting u+A_*, and let

\[
 \mathsf G_s=\{C\subset B\}.
 \tag{SV9}
\]

On G_s swap the two vacuum colors on all edges of these complete components; off G_s apply the identity. Call this map S, and write tilde n_v, tilde n'_v and tilde T=n_s+tilde n_v for its outputs. The rule is determined by U, which is fixed by S. Each swapped component has no crossing count in either color, so its source boundary in each vacuum color is empty. The map is an involution preserving the exact product w(n_v)w(n'_v), including every edge factorial. It preserves µ_0⊗µ_0, and hence preserves U_f, for each fixed ordered source record and I. It leaves n_s fixed.

The source record and the entire vacuum exterior are unchanged on every configuration: on G_s the swapped positive edges are internal to B, and off G_s nothing changes. Consequently Y∘S=Y. Moreover

\[
 \widetilde L=L',\quad\widetilde L'=L\quad\hbox{on }\mathsf G_s,
 \qquad \Delta\rho:=\rho_I(\widetilde T)-\rho_I(T)=0
 \quad\hbox{on }\mathsf G_s^c.
 \tag{SV10}
\]

The equality of the local counts uses all endpoint components. If a local edge has positive total count, its component is included in C. If its total is zero, both local counts are zero. No parity-only replacement is made.

Set η_{Γ,u}(s)=P_{µ_0⊗µ_0}(G_s^c). At this finite stage retain this actual Γ-dependent number; no domain-monotonicity theorem for current arms is assumed. In the prescribed infinite critical law, the independent RS theorem gives

\[
 \eta_*(s):=\mathbf P^{0,0}(C_{A_*}\not\subset\Lambda_s)
 \le\min\left\{1,\frac{C|A_*|}{s-r-1}\right\},\qquad s>r+2.
 \tag{SV11}
\]

The proof of that input uses a reflected finite inequality for two original vacuum currents, including its diagonal source convention. It passes each fixed first-exit cylinder through its own reflection-symmetric free exhaustion, then sums the six limiting face bounds. It is separate from the single-current folding theorem used in VC and FS.

## 4. Exact selection-change identity and its cancellation

Let H(Y,L) be any bounded measurable joint test. Apply S in the first selected expectation and use (SV10). One obtains the exact identity

\[
\begin{aligned}
 W_f\bigl(Q_f(H)-Q_f^{\rm ind}(H)\bigr)
 ={}&\mathcal U_f\bigl(\Delta\rho\,H(Y,L')\bigr)\\
 &+\mathcal U_f\bigl(\rho_I\mathbf1_{\mathsf G_s^c}
       [H(Y,L)-H(Y,L')]\bigr).
\end{aligned}
 \tag{SV12}
\]

Both terms retain the original current n_s, original vacuum n_v, auxiliary n'_v, and original selection denominator W_f. For example H=F(L)J(Y) permits every bounded original exterior-total test J, with any additional dependence on the entire n_s and source record.

The first term has a signed cancellation, not a new positive selection density:

\[
 \mathcal U_f(\Delta\rho\,J(Y))=0,\qquad
 \mathcal U_f(\Delta\rho F(L')J(Y))
 =\tfrac12\mathcal U_f(\Delta\rho[F(L')-F(L)]J(Y)).
 \tag{SV13}
\]

Indeed Δρ changes sign under S, the base is fixed, and Δρ vanishes off G_s. These statements remain true after multiplication by any source-only weight or event. When H depends only on Y, both terms in (SV12) are exactly zero. This proves directly, including the F=1 test, that the reference has the same base and source-position marginal. No approximate normalizer is needed.

Without a source-separation condition, the exact microscopic residual satisfies

\[
 |\Delta\rho|\le\sum_{j\ne I}
 \left|\mathbf1_{\{p_I\leftrightarrow p_j\}}(\widetilde T)
       -\mathbf1_{\{p_I\leftrightarrow p_j\}}(T)\right|.
 \tag{SV14}
\]

Thus a local vacuum change can alter connectivity through the fixed sourced current. No rare-arm estimate for that sourced current is used. The next section controls this actual selection residual by a different, root-excluding connection event.

## 5. The same wired exterior converts Δρ into a nonroot change

Let

\[
 \mathsf F_{I,d}=\{\|p_j-p_I\|_\infty>d\text{ for every }j\ne I\},\qquad d\ge s.
 \tag{SV15}
\]

On this far event u is the only occurrence in B. All other occurrences are retained outside B, with arbitrary repetitions among them. Let K_u(T)=c_I(T)-1 count the remaining occurrences in the root component. It is odd and at least one. Let M_B(T) count every remaining occurrence in nonroot original T-components that meet B. Finally let widehat K_B count the remaining occurrences connected to B when the internal edges of B are deleted and B is wired, with every crossing edge retained.

The deterministic identity is

\[
 \widehat K_B=K_u(T)+M_B(T),\qquad
 \rho_I(T)=\widehat K_B-1-M_B(T).
 \tag{SV16}
\]

Each occurrence whose original component meets B has an exterior path stopped at its first entry into B; conversely each exterior wired path certifies such a meeting. This proves the equality of the wired count and the count of all original components meeting B. The root component is one of them. Nonroot components contribute their complete occurrence counts, each even; parity does not identify these components with source labels.

The exterior is pointwise fixed by S, so the same widehat K_B is obtained for T and tilde T. Consequently on the far event

\[
 \boxed{\Delta\rho=-[M_B(\widetilde T)-M_B(T)]},\qquad
 |\Delta\rho|\le M_B(T)+M_B(\widetilde T).
 \tag{SV17}
\]

Using the raw, weight-preserving involution, with the far event fixed, gives

\[
 \mathcal U_f(\mathbf1_{\mathsf F_{I,d}}|\Delta\rho|)
 \le2\mathcal U_f(\mathbf1_{\mathsf F_{I,d}}M_B(T)).
 \tag{SV18}
\]

This is an estimate under the original sourced-plus-vacuum total, before surplus bias is normalized. The auxiliary vacuum has disappeared from its right side. The estimate does not require the auxiliary component C to be small in a sourced-current metric, and does not make a forced root arm rare.

## 6. Root-excluding connection bound, with every repeated occurrence

Here is the exact RP9–RP10 argument needed for the raw M_B term. Fix u and an odd remaining list p=(p_1,…,p_a), all outside B. Set A_u={u}△A(p), F_u=g_{A_u}, and ν_u=Law(n_{A_u}+n_0). For y distinct from u and every remaining occurrence position, put M_y=#\{i:p_i∈C_y\}1_{\{u∉C_y\}}. Then

\[
 F_u E_{\nu_u}M_y
 \le2\sum_{i<j}G(y,p_i)G(y,p_j)
      g_{\{u\}\triangle A(p\setminus\{i,j\})}.
 \tag{SV19}
\]

For a fixed i, switch y,p_i and retain y not connected to u in the original total. The switched pair color has sources {y}△{p_i}, and the other color has sources E_i={u,y}△A(p\setminus i). In that other current, y and u are sources. The retained exclusion implies that the component of y avoids u, so its even source parity forces a surviving source represented by a remaining index j≠i. Bound the union over these indices. For each single-current connection y↔p_j, append an independent vacuum only to enlarge the event and perform a second switch. The product of normalized factors is

\[
 \frac{G(y,p_i)g_{E_i}}{F_u}
 \frac{G(y,p_j)g_{\{u\}\triangle A(p\setminus\{i,j\})}}{g_{E_i}}.
 \tag{SV20}
\]

The intermediate source normalizer cancels exactly. Summing i counts each unordered pair twice, proving (SV19). If two remaining indices occupy the same vertex, removing both toggles that vertex twice; the formula and its upper bound remain correct. The extra vacuum in this proof is integrated out and is not a fourth current in the swap experiment (SV4).

Every component counted by M_B has a remaining occurrence outside B and a path into B. Its first entry visits ∂_in B. Thus M_B≤Σ_{y∈∂_in B}M_y, and

\[
 F_u E_{\nu_u}M_B
 \le2\sum_{y\in\partial_{\rm in}B}\sum_{i<j}
 G(y,p_i)G(y,p_j)g_{\{u\}\triangle A(p\setminus\{i,j\})}.
 \tag{SV21}
\]

Each boundary y is different from u and from all remaining positions because the far event is still imposed at this step. This bound concerns M_B itself. It does not require or introduce the smaller M_B/widehat K_B appearing in the older pair-Palm correction.

Define the raw complete nonroot mass

\[
 \mathscr A_f(s,d)=\frac1{M_f(z)}
 \mathcal U_f(\mathbf1_{\mathsf F_{I,d}}M_{B_{p_I,s}}(T)).
 \tag{SV22}
\]

Selecting the original index I first gives m/m!=1/(m-1)!. Removing that index leaves an odd list of length a=m-1. The twice-unordered-pair factor in (SV21) is 2\binom a2/a!=1/(a-2)!. The two removed source positions sum to ℓ_f(y)², where ℓ_f=Gf. The full residual odd Taylor series is H_{f,u}(z)=⟨σ_u sinh(zf·σ)⟩. Positivity allows the far restriction to be removed only after this upper bound. Therefore

\[
 \mathscr A_f(s,d)\le\mathcal A_f(s):=
 \frac{z^3}{M_f(z)}\sum_u f(u)H_{f,u}(z)
 \sum_{y\in\partial_{\rm in}B_{u,s}}\ell_f(y)^2.
 \tag{SV23}
\]

All ordered lists, source multiplicities and factorials have been summed. Although the positive majorant is permutation invariant, its use in (SV18) bounds arbitrary ordered-list joint tests after taking their supremum norm; no permutation-invariance assumption is placed on those tests.

The full one-mark pairing inequality gives H_{f,u}(z)≤zℓ_f(u)e^{z²v_f/2}. At order 2j+1 its coefficient is bounded by (2j+1)!!ℓ_f(u)v_f^j, and (2j+1)!!/(2j+1)!=1/(2^jj!). In particular no reciprocal of a source correlation or rooted generating function remains in (SV23).

## 7. The auxiliary failure sum and the exact TV coefficient

For the independent auxiliary failure, first use 0≤ρ_I≤m-2 under the raw law. At fixed P,I, the sourced current is independent of the two vacua. In the infinite homogeneous law their failure probability is η_*(s), independent of u. Hence

\[
 \frac1{M_f}\mathcal U_f(\rho_I\mathbf1_{\mathsf G_s^c})
 \le\mathcal B_f\eta_*(s),\qquad
 \mathcal B_f:=\frac{z^4v_f^2e^{z^2v_f/2}}{M_f(z)}.
 \tag{SV24}
\]

Indeed the complete remaining series is bounded by
\(\sum_{m\ge4,\,m\mathrm{\ even}}m(m-2)z^m\langle(f\cdot\sigma)^m\rangle/m!\).
Pairing bounds its m-th moment by (m-1)!!v_f^{m/2}. With m=2j, the resulting series is exactly z⁴v_f²e^{z²v_f/2}. This accounts for every index and order, starts at order four, and uses no Binder denominator. At finite Γ one instead retains η_{Γ,u}(s) within the nonnegative source sum, or bounds it by its actual finite-Γ supremum over supported u; (SV11) is used only after the fixed-parameter infinite limit.

Let Q_f^far and (Q_f^ind)^far be the unnormalized restrictions by F_{I,d}. They have the same total mass. For any real joint test |H|≤1, (SV12), (SV18) and (SV24) give

\[
 D_f\left|Q_f^{\rm far}(H)-(Q_f^{\rm ind})^{\rm far}(H)\right|
 \le2\mathscr A_f(s,d)+2\mathcal B_f\eta_*(s).
\]

Here the identity D_f/W_f=1/M_f is used exactly once. Taking one half of the supremum over |H|≤1 proves

\[
 \boxed{
 D_f\|Q_f^{\rm far}-(Q_f^{\rm ind})^{\rm far}\|_{\rm TV}
 \le\mathscr A_f(s,d)+\mathcal B_f\eta_*(s)
 \le\mathcal A_f(s)+\mathcal B_f\eta_*(s).}
 \tag{SV25}
\]

An equivalent proof uses 0≤H≤1 and (SV13): the signed selection term has zero mass, so its integral has absolute value at most one half of U_f(1_far|Δρ|). This confirms the factor in (SV25). For H=F(L)J(Y), the difference of expectations is at most twice the right side divided by D_f, times ||F||∞||J||∞. The full sourced current and arbitrary measurable exterior counts remain in that test.

There is also an exact interpretation under the actual selected augmented law. Define

\[
 R_I=\left(1-\frac{\rho_I(\widetilde T)}{\rho_I(T)}\right)_+
 \quad\hbox{on }\{\rho_I(T)>0\}.
 \tag{SV26}
\]

Values where ρ_I=0 are immaterial to the selected measure. By the involution,

\[
 D_fE_{\widehat{\mathcal R}_{f,z}}[R_I;\mathsf F_{I,d}]
 =\frac1{2M_f}\mathcal U_f(\mathbf1_{\mathsf F_{I,d}}|\Delta\rho|)
 \le\mathscr A_f(s,d).
 \tag{SV27}
\]

Thus the actual selected fractional loss of original surplus under this concrete swap has a quantitative bound. Its support is the event that the original selected component loses occurrence count through a changed attachment. An individual partner-connectivity event can change without changing c_I; (SV27) is not asserted to control every such event separately.

## 8. Full Gaussian source, near contribution, and weights

Use the exact lattice quantities

\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad V_N=\langle(w_N\cdot\sigma)^2\rangle,
 \quad f_N=V_N^{-1/2}w_N,\quad v_{f_N}=1,\quad\ell_N=Gf_N.
 \tag{SV28}
\]

The retained Gaussian covariance bounds are V_N≍N³χ_N, ||ℓ_N||∞²≤Cχ_N/N³, Σ_u f_N(u)ℓ_N(u)=1, and χ_N≤CN². Since |∂_in B_{u,s}|≤C(1+s)², (SV23) and its one-mark pairing bound give

\[
 \mathcal A_{f_N}(s)\le C_Zz^4\frac{(1+s)^2\chi_N}{N^3},\qquad
 \mathcal B_{f_N}\le C_Zz^4.
 \tag{SV29}
\]

For completeness the required near bound concerns the original selected index. For b≥0 set L_b^I=Σ_{j≠I}b(p_I,p_j), and μ_f(x)=f(x)(Gf)(x). The CS32–CS34 coefficient argument gives

\[
 D_fE_{\mathcal R_{f,z}}L_b^I
 \le z^4 C_b(f),\qquad
 C_b(f)=\sum_{x,y}b(x,y)\mu_f(x)\mu_f(y).
 \tag{SV30}
\]

To reconstruct that argument, put P=(x,y,B') with the selected index at x. Its coefficient K_{m,1}=g_{A(P)}Eρ_1 equals
\(G_{xy}g_{A(B')}+\sum_{a\in B'}G_{x p_a}g_{\{y\}\triangle A(B'\setminus a)}-g_{\{x\}\triangle\{y\}\triangle A(B')}\).
GKS bounds the last correlation from below by G_xy g_{A(B')}. Apply the one-mark pairing inequality at y to the remaining sum. The result is
\(K_{m,1}\le\sum_{a\ne b\in B'}G_{x p_a}G_{y p_b}g_{A(B'\setminus\{a,b\})}\).
Selecting the ordered pair (I,j) gives m(m-1)/m!=1/(m-2)!, and selecting the two further distinct occurrence indices gives the complete z⁴M_f C_b(f) numerator. Dividing by W_f and multiplying by D_f proves (SV30). Repeated positions are retained throughout; only indices must be distinct.

For b(x,y)=1_{\{||x-y||∞≤d\}}, the actual near event F_{I,d}^c is bounded by L_b^I. The Gaussian profile ||μ_{f_N}||∞≤CN^{-3} and Σμ_{f_N}=1 yields C_b(f_N)≤C(1+d)³/N³. Hence

\[
 D_NE_{\mathcal R_{N,z}}\mathbf1_{\mathsf F_{I,d}^c}
 \le Cz^4\frac{(1+d)^3}{N^3}.
 \tag{SV31}
\]

The two near submeasures have the same mass, so their TV is at most this common selected near probability. Combining (SV11), (SV25), (SV29) and (SV31) proves (SV1). No conditioning on the far event occurs. Similarly (SV27) and the bound 0≤R_I≤1 give the full actual fractional-loss estimate

\[
 D_NE_{\widehat{\mathcal R}_{N,z}}R_I
 \le C_Zz^4\left[\frac{(1+s)^2\chi_N}{N^3}
                 +\frac{(1+d)^3}{N^3}\right].
 \tag{SV32}
\]

The theorem also retains source-order and radial weights. Put Q_N(P)=Σ_j |p_j|²/N². For θ≥0 let h(P)=e^{θm+Q_N(P)/4}, and multiply both compared measures by this same source-only weight, without dividing their resulting common mass. Then (SV1), (SV25) and (SV32) hold with C_{Z,θ} for these finite weighted measures and weighted expectations. To see every normalization, set

\[
 g_N(x)=V_N^{-1/2}e^{-|x|^2/(4N^2)},\qquad \tau=e^\theta z.
 \tag{SV33}
\]

The numerator identity is exactly h(P)z^m\prod_j f_N(p_j)=τ^m\prod_j g_N(p_j). The currents, occurrence list, selection weight and original denominator W_N(z) are unchanged. After multiplication by D_N, the denominator is still the original M_N(z), not M_{g_N}(τ). The nonroot bound becomes
\(\tau^3M_N(z)^{-1}\sum_u g_N(u)H_{g_N,u}(\tau)\sum_{\partial B}(Gg_N)^2\).
The auxiliary-failure bound becomes τ⁴v_{g_N}²e^{τ²v_{g_N}/2}/M_N. The near bound becomes τ⁴M_{g_N}(τ)C_b(g_N)/M_N. The retained bounds v_{g_N}≤C, ||Gg_N||∞²≤Cχ_N/N³, ||g_NGg_N||∞≤CN^{-3}, and M_{g_N}(τ)≤e^{τ²v_{g_N}/2}, together with M_N≥1, give the claimed constants.

For any fixed nonnegative polynomial in m and Q_N, choose θ>0 and dominate it by a constant times this exponential. The radial factor a_N(p_I)=|p_I|²/N²-k_N has |a_N|≤Q_N+3 because the retained exact variance derivative satisfies 0≤k_N≤3. Thus it is covered without discarding the original radial weight. More directly, its nonroot term follows from Σ_u |a_N(u)|f_N(u)ℓ_N(u)≤2k_N≤6. Neither argument centers a_N under the selected law.

## 9. Infinite-law passage without a moving component limit

The vacuum swap itself has an especially local construction. At fixed u,s,E_*, explore the components of u+A_* using edges internal to B, and require every edge leaving those components to have zero U-count. This is exactly G_s. Both the decision and the modified counts use finitely many edges. Therefore the same finite-window involution passes through local count convergence at fixed parameters, first for cylinder tests. The monotone-class theorem identifies the full augmented measure and allows arbitrary measurable exterior records. No infinite product of current weights or limit s→∞ is used to construct S.

There is also a direct fixed-finite-source localization consequence of the new double-vacuum input, which suffices for the nonlocal marked counts in (SV16)–(SV21). Here are the details, so the limiting step does not assume a source-uniform arm bound. Fix an even finite A and a finite edge set F with ∂F=A. Write t=tanh β_c. The odd-edge parity η of a finite current has high-temperature weight proportional to t^{|η|}. Relative to a vacuum parity η, the source toggle η↦η△F has the bounded local density

\[
 R_{A,F}(\eta)=\frac{t^{|\eta\triangle F|-|\eta|}}{g_A},
 \qquad E_{\mu_0}t^{|\eta\triangle F|-|\eta|}=g_A,
 \qquad R_{A,F}\le t^{-|F|}/g_A.
 \tag{SV34}
\]

All cardinality differences in (SV34) mean the finite difference |F|-2|η∩F|. Given parity b on an edge, the count kernel is
\(p_b(k)=\beta_c^k/(k!c_b)\,1_{k\equiv b\pmod2}\), where c_0=cosh β_c and c_1=sinh β_c. Tilt the original vacuum by R_{A,F}, flip parity on F, and resample only the counts on F with the required p_b kernels. Leave every outside count unchanged. The finite current expansion proves that this produces µ_A exactly. This uses only finitely many count kernels. Boundedness of the tilt and fixed-source spin convergence pass the identity to every cylinder in the prescribed infinite law; g_A>0 is retained at this fixed A. In finite volume the formula also gives g_A≥t^{|F|}, so no zero denominator arises in the limit.

Append an independent original vacuum to this construction. Under the bounded tilt the original two-vacuum total still has only finite components almost surely, by (SV11) and a countable union over vertices. Modifying finitely many edges in F joins only finitely many of those finite components at a time and cannot create an infinite component. Hence the total n_A+n_0 has only finite components for this fixed A. The constant t^{-|F|}/g_A is not used in any source summation or claimed uniform in A, N or source diameter. Its sole purpose is to justify fixed-source component localization.

Now truncate the Gaussian source support while retaining the original V_N^{-1/2}; keep N,z,s,d fixed. At a fixed finite ordered list, record the finitely many total components meeting its labels. Exact component records are finite-edge cylinder events, including the zero crossing counts. Their limiting probabilities sum to one by the preceding localization, so a finite-family truncation passes bounded functions of c_I, K_u, M_B and widehat K_B to the limit. Apply the same argument to tilde T, which has the same fixed-list raw marginal as T under S. Include a cylinder in the full n_s and vacuum exterior record at this stage. The finite-measure identities extend to arbitrary bounded base tests by the monotone-class theorem after this limit; arbitrary nonlocal tests are not asserted continuous under weak current convergence.

At finite support the full Taylor sum has finite Gaussian-pairing majorants for every fixed source-order moment. Pass its order tails and then remove the source support cutoff. Positivity and (SV23)–(SV24), (SV30), and their source-enlarged versions supply all required absolute majorants, while the exact masses converge to M_N and W_N. For signed joint tests use their bounded or stated weighted envelope. Only after this construction use the infinite critical bound (SV11) and the exact full-source Gaussian profiles. Finally vary N,s,d and the template according to the theorem. No current arm estimate uniform over a growing source set is assumed in these limiting operations.

## 10. Growing windows, integrability, and the remaining source covariance

For a fixed template choose s_N=d_N=⌊N^{1/3}⌋ on a tail where s_N>r+2. By χ_N≤CN², (SV1) is bounded by C_Zz⁴N^{-1/3}. More generally, suppose r_N≤C N^γ and |A_{*,N}|≤C N^{3γ}, with 0≤γ<1/6, and choose s_N=d_N=⌊N^{γ+1/3}⌋. The three terms have respective bounds

\[
 C N^{2\gamma-1/3},\qquad C N^{2\gamma-1/3},
 \qquad C N^{3\gamma-2}.
 \tag{SV35}
\]

Thus the whole bound is C_Zz⁴N^{2γ-1/3}, integrable in dN/N, including all stated fixed source-order/radial weights. Sparse templates can use the explicit cardinality in (SV1) and need not pay their ambient volume. This conclusion concerns the actual selected joint projection, not only a fixed finite-source law.

The retained Binder lower bound does not remove D_N from this estimate. The positive surplus series gives D_N≥z⁴B_N/[6M_N(z)] and M_N(z)≤e^{z²/2}; using only B_N≥cN^{-3/4}/log(2+N), the resulting guaranteed upper-bound majorant pays the factor C_ZN^{3/4}log(2+N). For a fixed template, making the auxiliary term small by this bound requires s much larger than N^{3/4}log N. Even the unmultiplied raw nonroot majorant s²χ_N/N³, before paying that additional factor, requires s much smaller than N^{1/2} when only χ_N≤CN² is used. The divided majorant is stricter still. These sufficient requirements have no common range. This proves a limitation of the established bounds, not failure of ordinary selected TV convergence itself.

To identify the exact remaining scalar obstruction, recall the fully specified pair-Palm law Π_{N,z}: choose (u,v) with probability f_N(u)f_N(v)G(u-v); independently choose the complete even spectator list q with mass z^a\prod_jf_N(q_j)g_{A(q)}/[a!M_N(z)]; then draw two independent currents with source sets {u}△{v} and A(q). Their actual total has no additional vacuum color. Let b_{u,s}=1-widehat K_{u,s}^{-1} count the wired remaining occurrences as in RP5, and let F_{u,d} exclude every remaining occurrence from u+Λ_d. The already proved native flow is

\[
 \partial_{\log N}\log M_N(z)
 =-z^2\operatorname{Cov}_{\Pi_{N,z}}
       (a_N(u),b_{u,s}\mathbf1_{\mathsf F_{u,d}})
 +\varepsilon_{N,z;s,d},
\quad
 |\varepsilon_{N,z;s,d}|
 \le C_Zz^4\left[\frac{(1+d)^3}{N^3}
                  +\frac{(1+s)^2\chi_N}{N^3}\right].
 \tag{SV36}
\]

The first factor is centered under the exact pair-position law. Equivalently the unresolved covariance is

\[
 \sum_u f_N(u)\ell_N(u)a_N(u)h_{N,z;s,d}(u),\qquad
 h_{N,z;s,d}(u)=E_{\Pi_{N,z}}
          [b_{u,s}\mathbf1_{\mathsf F_{u,d}}\mid U=u].
 \tag{SV37}
\]

The new reference (SV8) leaves every source-only and sourced/exterior-base observable exactly unchanged; set H=J(Y) in (SV12) to see this. It therefore does not make h constant or compare its values at different macroscopic u. Pair switching into Π is an identity for functions of the total. A local vacuum-color test generally is not such a function, so (SV25) cannot be transplanted into Π as an independent-vacuum assertion. In Π both source sets can be nonempty, and a pair current rooted at u must reach its remote partner. The small arm in (SV11) concerns the two auxiliary vacuum colors only.

The concrete gain is a summably small replacement of an entire local vacuum record under the actual complete selection, while keeping its sourced and exterior base. The remaining new input for (SV36) is a signed Cauchy estimate for the logarithmic primitive of (SV37), or an integrable absolute estimate, under that actual pair-Palm law. Fixed pure-power amplitude, persistent non-Gaussianity, full joint-field uniqueness, OS completion and Möbius covariance remain unresolved.

## 11. Sources, proof scope, and verification

The complete frozen RS text used here is scratch/batch16-radial-review-reflected-two-current-screen.md, SHA256 34c4e1a1350773ec2a16696bdc07e2848ebdb2a9c3a186287882869670bcfcb8, 21,467 bytes / 387 lines, Git blob 005a3442b6238373e374bbc8f9914d07a91bd2b3. Its sections 2–6 reconstruct the finite reflected screen, including the diagonal double-vacuum case; section 9 supplies the fixed-window truncated involution. The interaction branch completely read and independently reconstructed this text, including source partitions, the signed-field covariance identity, squared boundary marginal, Walsh comparison, and fixed-cylinder passage. The three underlying peer manuscripts were fully read by the RS author and independently checked by root and amplitude; this branch does not claim a new complete read of those underlying peer files. Their exact commit/blob chain is retained in RS and in this manuscript's source ledger. Review labels are not premises; the reconstructed identities are.

The own-unit manuscripts adopted here are work/pair-palm-signed-flow.md (RP6–RP21, especially the full raw RP9–RP10 proof, full-index bookkeeping, and RP14–RP15 complete summation), work/complete-source-separation.md (CS32–CS35), and work/marked-source-local-comparison.md (ML26, ML35–ML43). All were read completely in this branch; the precise relevant proofs were reread while drafting this supplement. They are preserved unchanged. The fixed-source parity transport in section 9 is proved here from the finite current expansion; it is not an infinite-product density assumption or a source-uniform quantitative estimate.

The underlying single-current primary paper Duminil-Copin–Panis, arXiv:2404.05700v2, was read earlier through the full reflected-current Lemmas 2.2–2.4 and its infrared input. That single-current theorem is not cited as a double-current arm theorem. The stronger double-vacuum screen is attributed to the peer finite proof reconstructed in RS. The separate recent primary comparison discussed by RS is not a premise beyond the finite identities fully reproduced there.

No mathematical simulation, graph enumeration, source sample, integer-count cutoff, or heuristic computation was used. Source and draft checks use byte hashes only. The radial branch independently anticipated and reconstructed the wired-count cancellation, raw M_B sum, exact TV coefficient, growing-window optimization, and finite-volume reference dependence. Root requested the complete proof and source ledger for full review; the final review status is recorded separately after this manuscript is frozen.
