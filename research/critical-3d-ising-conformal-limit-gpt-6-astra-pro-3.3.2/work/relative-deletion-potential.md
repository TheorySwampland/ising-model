# Relative deletion potential and window-independent exploration variation

Research date: 2026-10-06 UTC. Author: amplitude_batch16, independent unit 3.3.2. Source checkpoint supplied by root: `ddff5bbf64b1068af6b1abfe727342a64bf02927`; the prerequisite own manuscripts were published at `bfe620bfd789c0d0b9aac7b5f316db4e8df96658`. This draft is written only outside the repository. The fixed pure-power, full non-Gaussian conformal-limit target remains open.

The new step is to keep the covariance in the already deleted graph throughout the finite coupling interpolation, then sum that covariance by the exact first-exit identity. This removes the unnormalized exit-flux factor from the previous remote-prefix bound. A second result controls the entire future revealed backbone, while explicitly excluding the untested current field.

## 1. State and input

All measures refer to the zero-field, nearest-neighbor Ising model on Z3 at the original critical coupling (J=\beta_c>0), with free infinite-volume state. Put (t=\tanh J\in(0,1)), (G(x-y)=\langle\sigma_x\sigma_y\rangle), and (G^B(x,y)) for the covariance after setting the finite edge set (B) to zero. All graphs keep their vertices when edges are removed. The ordinary single-current local IIC at (x) is denoted by (\mu_{x\infty}); the sourceless current law is (\mu_0). For finite (B), put

\[
D_B=\{n_e=0\text{ for all }e\in B\},\qquad
d_B=\mu_0(D_B)>0,\qquad
a_B(x)=\frac{\mu_{x\infty}(D_B)}{d_B}
=\lim_{|z|\to\infty}\frac{G^B(x,z)}{G(x-z)}.
\tag{RD1}
\]

The limit is taken at fixed (B,x), after free-volume exhaustion. The fully read PF and DP manuscripts prove (0\le a_B(x)\le1), (a_C\le a_B) for (B\subset C), and (a_B(x)>0) exactly when (x) lies in an infinite deterministic component after deletion. The fixed-root ratio (G(y-z)/G(x-z)\to1) holds for every fixed (x,y). The native infrared input is

\[
G(y)\le \frac{C_{\mathrm{IR}}}{1+\|y\|_\infty}.
\tag{RD2}
\]

These are native-model inputs. No IIC theorem for a separately chosen inhomogeneous model is assumed. A conditioned deleted IIC always means (\mu_{x\infty}(\cdot\mid D_B)), only when (a_B(x)>0).

The finite inequalities needed below are GKS and the fourth-Ursell/Lebowitz bound

\[
0\le \langle\sigma_x\sigma_z\sigma_u\sigma_v\rangle
-G(x,z)G(u,v)
\le G(x,u)G(z,v)+G(x,v)G(z,u).
\tag{RD3}
\]

They hold at arbitrary nonnegative couplings, including zero couplings and disconnected finite graphs. Coincident labels reduce using (\sigma_y^2=1); the same bound remains valid. The finite switching formula and fourth-Ursell representation were read directly in Aizenman--Duminil-Copin, arXiv:1912.07973v4, §§3.1--3.2, equations (3.6)--(3.11).

## 2. Keep the deleted covariance before the endpoint limit

**Proposition 1.** For any finite disjoint edge sets (B,K),

\[
\boxed{
0\le a_B(x)-a_{B\cup K}(x)
\le J\sum_{uv\in K}
\big[G^B(x,u)a_B(v)+G^B(x,v)a_B(u)\big].
}
\tag{RD4}
\]

No positivity of (a_B(x)) is needed in RD4. Its right side retains the response at the distant defect endpoints; replacing both factors by undeleted covariances before the limit gives only the earlier additive DP bound.

**Proof.** Work on a genuine finite free graph (\Gamma) with all displayed objects present. Keep (B) absent. Remove the edges of (K) one at a time, interpolating each selected coupling (s\in[0,J]). Exact differentiation of a finite spin sum and RD3 give

\[
0\le\partial_sG_s(x,z)
\le G_s(x,u)G_s(z,v)+G_s(x,v)G_s(z,u).
\]

Every intermediate coupling is bounded by the coupling of the (B)-deleted graph. GKS therefore bounds these products by

\[
G^B_\Gamma(x,u)G^B_\Gamma(z,v)
+G^B_\Gamma(x,v)G^B_\Gamma(z,u).
\]

Integrating and summing the finitely many edges gives

\[
0\le G^B_\Gamma(x,z)-G^{B\cup K}_\Gamma(x,z)
\le J\sum_{uv\in K}
\big[G^B_\Gamma(x,u)G^B_\Gamma(z,v)
+G^B_\Gamma(x,v)G^B_\Gamma(z,u)\big].
\tag{RD5}
\]

Take free exhaustion with (B,K,x,z) fixed. Divide by the positive original (G(x-z)), and then send (z\) to infinity. For example,

\[
\frac{G^B(z,v)}{G(x-z)}
=\frac{G^B(v,z)}{G(v-z)}\frac{G(v-z)}{G(x-z)}\longrightarrow a_B(v).
\]

There are finitely many terms. This proves RD4 without an infinite-volume derivative or an exchange of a growing defect set with the endpoint limit. QED.

When (a_B(x)>0), define the two nonnegative relative potentials

\[
\mathcal P_B(x,K)=\frac{J}{a_B(x)}\sum_{uv\in K}
\big[G^B(x,u)a_B(v)+G^B(x,v)a_B(u)\big],
\tag{RD6}
\]

\[
\mathcal U_B(x,W)=\frac1{a_B(x)}\sum_{u\in W}G^B(x,u)a_B(u),
\tag{RD7}
\]

for finite vertex sets (W). These formulas name actual deleted-model quantities. They do not assert a uniform spatial bound in arbitrary (B). Equation RD4 gives

\[
0\le1-\frac{a_{B\cup K}(x)}{a_B(x)}\le\min\{1,\mathcal P_B(x,K)\}.
\tag{RD8}
\]

For an undeleted edge (uv\notin B), GKS also gives (t\le G^B(u,v)\le a_B(u)/a_B(v)\le G^B(u,v)^{-1}\le t^{-1}) whenever the denominator is positive. Thus the crossed relative potential can be bounded by (Jt^{-1}) times its endpoint version RD7. This comparison alone supplies no distant decay.

## 3. Sum the exit continuation before dominating it

Let (S\ni x) be finite, and suppose

\[
B\cap K=\varnothing,\quad
K\cap(E(S)\cup\partial_E S)=\varnothing,\quad
a_B(x)>0,\quad a_{B\cup K}(x)>0.
\tag{RD9}
\]

Explore the deterministic first-exit odd trail in the graph with (B) absent. Tested-even edges and traversed odd edges are removed from subsequent tests. Vertices may be revisited, edges may not. Let (\eta) be a prefix, (L_\eta) its newly tested set, and (v_\eta\notin S) its last endpoint. Inherited edge order and RD9 make the same finite family valid with (B\cup K) absent. Define

\[
P_\eta=(\sinh J)^{|T_\eta|}(\cosh J)^{|L_\eta\setminus T_\eta|},
\qquad r^B_\eta=P_\eta\frac{d_{B\cup L_\eta}}{d_B}.
\tag{RD10}
\]

The complete partition factorization in PF, valid also for arbitrary finite (B), gives the two exact probabilities

\[
p^B_\eta=r^B_\eta\frac{a_{B\cup L_\eta}(v_\eta)}{a_B(x)},
\quad
p^{B\cup K}_\eta=r^B_\eta q_B(K,L_\eta)
\frac{a_{B\cup K\cup L_\eta}(v_\eta)}{a_{B\cup K}(x)},
\tag{RD11}
\]

where

\[
q_B(K,L)=\frac{d_{B\cup K\cup L}d_B}{d_{B\cup K}d_{B\cup L}}\ge1.
\tag{RD12}
\]

For the sign, in a finite graph with (B) absent, give all (K)-edges coupling (s) and all (L)-edges coupling (t'). The mixed derivative of the log vacuum partition is the sum over (e\in K,f\in L) of the nonnegative GKS covariances of (\sigma_e,\sigma_f). Integration over ([0,J]^2), followed by fixed-local free exhaustion, proves RD12. This avoids any claim of FKG for current zero events.

Both probabilities in RD11 sum to one. Since (a_{B\cup K}(x)\le a_B(x)), comparing only their positive loss gives

\[
\operatorname{TV}(p^{B\cup K},p^B)
\le\frac1{a_B(x)}\sum_\eta r^B_\eta
\big[a_{B\cup L_\eta}(v_\eta)-a_{B\cup K\cup L_\eta}(v_\eta)\big].
\tag{RD13}
\]

This is the previous RV22, now used with the stronger RD4.

**Theorem 2.** Under RD9,

\[
\boxed{\operatorname{TV}(p^{B\cup K},p^B)
\le\min\{1,\mathcal P_B(x,K)\}.}
\tag{RD14}
\]

**Proof.** Apply RD4 in the child background (C=B\cup L_\eta). Since (a_C(u)\le a_B(u)), the numerator in RD13 is at most

\[
J\sum_{uv\in K}\sum_\eta r^B_\eta
\big[G^{B\cup L_\eta}(v_\eta,u)a_B(v)
+G^{B\cup L_\eta}(v_\eta,v)a_B(u)\big].
\tag{RD15}
\]

Each endpoint (u,v) of (K) is outside (S), because RD9 forbids every edge incident to (S). The exact first-exit identity, at the finite target (u), therefore says

\[
\sum_\eta r^B_\eta G^{B\cup L_\eta}(v_\eta,u)=G^B(x,u).
\tag{RD16}
\]

This equality first holds in a finite graph and then under free exhaustion with all objects fixed. It still holds when (u=v_\eta), because coincident pair sources give the empty source sector and (G^C(u,u)=1). The same equality applies to (v). Inserting RD16 into RD15 proves RD14. QED.

The substantive cancellation is RD16. Replacing its deleted covariance by the bulk bound before summing would reintroduce the unnecessary unnormalized flux (\sum_\eta r^B_\eta).

## 4. Every tested integer count is retained

For a given prefix (\eta), the actual current counts on its tested edges have the same conditional kernel under the two laws:

\[
\kappa_\eta(\mathbf n)=P_\eta^{-1}
\prod_{e\in L_\eta}\frac{J^{n_e}}{n_e!}
\mathbf1_{\{n_e\text{ odd on }T_\eta,\text{ even otherwise}\}}.
\tag{RD17}
\]

The hyperbolic sums give (\sum_{\mathbf n}\kappa_\eta=1) with no cutoff. Only parity determines the remaining source boundary. Therefore the enlarged record laws are (p^B_\eta\kappa_\eta) and (p^{B\cup K}_\eta\kappa_\eta), and their TV equals that in RD14. This extension does not append untested edges or an exterior current configuration.

In particular, with (B=\varnothing), RD14 gives the stronger native bound

\[
\boxed{
\operatorname{TV}(p^K,p)
\le\min\left\{1,J\sum_{uv\in K}[G(x-u)+G(x-v)]\right\}
\le\min\left\{1,\frac{2JC_{\mathrm{IR}}|K|}{1+d(x,K)}\right\}.
}
\tag{RD18}
\]

There is no window radius or exit-flux factor. The window may grow up to the defect region, as long as no potentially inspected edge lies in (K). For (|K|\le C(n+1)^3), (n\le R^\delta), (d(x,K)\ge R), every fixed (\delta<1/3) gives a logarithmically integrable bound (O(R^{3\delta-1})). Positivity of the conditioning follows for large (R) from RD8 whenever that right side is less than one. This improves the previous restriction (3\delta+\eta<1), which had included the observation radius (\rho\le R^\eta).

## 5. A first-hit inequality for a conditioned IIC backbone

The local IIC has odd parity at its root and even parity at every other vertex: these statements are finite-coordinate events and hold before the far-endpoint limit. Conditioning on (D_B) preserves them. With finitely many incident edges at every vertex, the deterministic odd-trail exploration cannot get stuck, after the removed trail's parity is accounted for. It therefore defines an infinite edge-simple trail and its complete sequence of tested integer counts. Each finite box is eventually left because only finitely many edges touch it. Denote the law of this complete revealed record by (\mathcal Q_x^B). This law is a measurable image of the actual conditioned IIC, not a law assigned independently to a Markov chain.

For (u\ne x), let \(\tau_u\) be the first time the trail visits (u). Every event \(\tau_u<\infty\) is a disjoint union over finite first-hit prefixes (\zeta). The same factorization gives its mass as

\[
r^B_\zeta\frac{a_{B\cup L_\zeta}(u)}{a_B(x)}
\le r^B_\zeta\frac{a_B(u)}{a_B(x)}.
\]

For any finite collection of these prefixes, take a finite graph containing all their tested edges and the pair (x,u). Each prefix is a legitimate complete first-target backbone for the finite pair-source current, so their positive weights sum to at most (G^B_\Gamma(x,u)). Take free exhaustion and then the supremum over the finite prefix collections. This proves \(\sum_\zeta r^B_\zeta\le G^B(x,u)\), without claiming continuity of a nonlocal hitting event. Consequently,

\[
\boxed{\mathcal Q_x^B(\tau_u<\infty)
\le \frac{G^B(x,u)a_B(u)}{a_B(x)}.}
\tag{RD19}
\]

The case (u=x) has hitting probability one and the same bound equals one. Summing RD19 gives the finite-set hit bound (\mathcal Q_x^B(\tau_W<\infty)\le\min\{1,\mathcal U_B(x,W)\}\).

## 6. Entire future revealed record

Let (H=B\cup K), (W=V(K)), with (B\cap K=\varnothing), (x\notin W), and (a_H(x)>0). Then (a_B(x)>0). Stop each of the two infinite revealed backbones at its first visit to (W). Before that visit, its inspected edges avoid (K). Use nested finite domains (S_M=(x+\Lambda_M)\setminus W), keeping only those with (x\in S_M), and the first-exit record on each domain. The family is consistent under restriction: a larger-domain exploration agrees until the earlier exit or visit to (W). Formula RD14 holds on every such domain with the same bound \(\mathcal P_B(x,K)\).

The increasing sigma-algebras of these records generate the whole stopped record, including every revealed integer count. Total variation on their union is bounded by the same number, and the bound extends to the generated sigma-algebra by finite-measure approximation (or the monotone-class theorem). Thus the full stopped-record TV is at most \(\min\{1,\mathcal P_B(x,K)\}\). No global current event is passed through weak convergence in this step: both infinite IIC probability measures are already defined.

On the event that (W) is never visited, the stopped record is the whole future record. On the two hit events, discarding information can cost at most the sum of their probabilities. Applying RD19 gives the useful deterministic bound

\[
\boxed{
\operatorname{TV}(\mathcal Q_x^H,\mathcal Q_x^B)
\le\min\{1,\mathcal P_B(x,K)
+\mathcal U_B(x,W)+\mathcal U_H(x,W)\}.
}
\tag{RD20}
\]

For a direct measure proof, test any full-record event, split it according to hit or non-hit of (W), use the stopped-record TV on the non-hit part, and bound the two remaining probabilities by RD19. This deliberately uses a harmless upper bound rather than claiming equality for the three terms.

A native remote-set corollary follows for (B=\varnothing), under the inherited hypothesis (a_K(x)>0) needed to define \(\mathcal Q_x^K\). A finite remote cutset can isolate the root, so distance by itself does not remove that hypothesis. Write \(T(x,K)=\sum_{uv\in K}[G(x-u)+G(x-v)]\). If (JT\le1/2), RD8 automatically gives (a_K(x)\ge1/2), and GKS gives \(\mathcal U_K(x,W)\le2T\), \(\mathcal U_\varnothing(x,W)\le T\). Hence RD20 is at most \((J+3)T\). If (JT>1/2) and (a_K(x)>0), the probability bound one is at most (2JT\). Therefore, for (C_J=\max\{J+3,2J\}),

\[
\boxed{
\operatorname{TV}(\mathcal Q_x^K,\mathcal Q_x^\varnothing)
\le\min\{1,C_JT(x,K)\}
\le\min\left\{1,\frac{2C_JC_{\mathrm{IR}}|K|}{1+d(x,K)}\right\}.
}
\tag{RD21}
\]

This compares the entire infinite revealed backbone and its tested counts. It does not compare the entire current field; that stronger assertion would already detect the forced zeros in (K) with order-one probability.

## 7. Remaining use and source boundary

For arbitrary growing nearby (B), RD14 and RD20 retain the true relative responses. GKS alone gives no spatial decay for those responses. The companion manuscript averages RD20 with the actual first-exit IIC history law and converts the remaining return terms to a fixed native sourceless odd-component arm. A reflected single-current identity, independently reconstructed from Duminil-Copin--Panis, arXiv:2404.05700v2, then bounds that arm by (6G(2r e_1)\le C/r). Consequently, erasing a fixed old core, or a core with explicitly restricted logarithmic growth, has an integrable error on logarithmic scales even though the retained intervening history grows without restriction. The exponential cost in the erased core size does not control a core at a positive fraction of the observation scale.

The native Gaussian variance still needs a finite real limit of \(\int_{N_0}^N(k_R-\kappa_0)\,dR/R\) for a fixed \(\kappa_0\in(2,5/2)\). The full field additionally needs all mixed-probe limits, non-Gaussian persistence, OS properties and Möbius covariance. None follows from RD18 or RD21 alone.

The full own prerequisite reads for this draft are `first-exit-flux-history.md` (PF1--PF31 and all prose), `finite-deletion-potential.md` (DP1--DP19 and all prose), `remote-deletion-prefix-variation.md` (RV1--RV22 and all prose), `review-first-exit-hardy-potential.md`, and `review-remote-deletion-prefix-variation.md`. The repository guide, own ENTRY and input/problem were read in full; output/status was read through the fifteenth-batch section and the opening fourteenth-batch context only. No peer unit is modified or assigned superior status.

Direct primary reads for the used finite identities: ADC v4 §§3.1--3.2 through (3.14); for local IIC existence: Panis, arXiv:2406.15243v1, complete §2.1 and complete Theorem 3.1 proof, with the statement and dimension restrictions of Theorem 2.4. Its full §5 mixing proof remains a previously adopted deep theorem input rather than a newly reconstructed proof here. For the companion's single-current arm bound, Duminil-Copin--Panis v2 §2.1 and the complete folded construction, Lemma 2.3 proof and Lemma 2.4 proof in §2.2 were read directly; that finite bijection and the safe infinite-volume upper-bound passage are proved again in the companion. The new finite interpolation, exit summation, first-hit and whole-record measure arguments are proved above. Source-byte metadata and exact reading scopes are recorded separately.

No mathematical executable, finite-current truncation, simulation or numerical inference was used. Metadata hashing is not a mathematical verification. This draft awaits independent reconstruction of RD4, the finite-target sum RD16, and the full-record passage RD19--RD21.
