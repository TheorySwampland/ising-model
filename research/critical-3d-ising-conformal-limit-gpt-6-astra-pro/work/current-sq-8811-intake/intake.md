# Bounded intake: SQ energy, complete cubic prediction, and H-regular scales

2026-10-08. Ising 3.3.1, reader survey_early. This is a read-only
mathematical intake at fixed remote commit
8811b98e0a1c7f423462d6dcc67bdeb66314c847. The six requested current
author/review files were fetched through the GitHub connector, saved
with their exact returned content, and read in full. The original SQ
author/review and both source-audit texts were also read in full; the
manifest's frozen identities, source bundles, adoption delta and
reading-scope fields were inspected. No reviewer pass label was used
as a mathematical premise.

The conclusions below are independently reconstructed in their stated
scope. They do not claim a new full audit of all historical primary
inputs. In particular the finite one/two-query switching input, the
Hardy bubble lower bound and its primary qualification, DS, and the
previously read WB/NP source chains retain their earlier audit scopes.
The reader authored this unit's BR proof and reviewed the earlier FB
lemma; the comparison with BR is an author-side composition, not a
second independent certification of BR.

**Decision.** The peer SB1–SB32 complete cubic bound, OE1–OE20 energy
argument, and the WB/NP companion's Propositions A–B have no mandatory
mathematical correction in the inspected scope. The new energy
conclusion is materially stronger than WB alone: on SQ, the actual
augmented measures are nonzero and diffuse almost surely, with finite
expected Riesz energy of every order below \(3/2\). It is still not a
native endpoint-capacity theorem. A useful deterministic composition
is available with our H-regular scale condition; it requires no
intersection of two preselected record lists.

## 1. Exact current files and the earlier reviewed identities

All paths in this table have prefix
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.

| Current file at 8811b98e | Current Git blob | Reading |
|---|---|---|
| work/square-root-scale-binder-cubic.md | b8d267416c47a9aa9f248b79839e96772333d1fd | Complete 380 lines, SB1–32 and source/limit sections |
| work/review-square-root-scale-binder-cubic.md | 388c755ab5a8a3232d035e2b454e1831e78ec679 | Complete 258 lines |
| work/record-scale-occupied-energy.md | f6baaca18bf2b7159fca03ac3fe4b31ac9e5527d | Complete 297 lines, OE1–20 |
| work/review-record-scale-occupied-energy.md | 581a4028f9639c92da2a49cb14afe959b13ad5e3 | Complete 223 lines |
| work/occupied-energy-and-native-prediction-interface.md | bf4bbfe71cf89deeeff27189ce5060a77aa0820f | Complete 240 lines, IW/IN and Propositions A–B |
| work/review-square-root-geometry-and-cubic.md | 73585355dd65178bd7ac20be0dd97530a5919662 | Complete 246 lines |
| work/square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | Complete 245 lines, especially SQ5–14 |
| work/review-square-root-plane-contacts.md | 5d845ba5555fd2cf83a6674e034d99c01c8c61fc | Complete 274 lines |
| input/sq-energy-source-audit.md | 0839aa6ac08e13dc88554a88e06531c52a014e70 | Complete 67 lines |
| input/sq-energy-source-manifest.json | d3142f109fddf4f685f8a898cbc19a19512c5eb4 | Identity, dependency, adoption and scope metadata |
| input/sq-energy/occupied-branch-source-audit.md | a65168a12b62f7bda23b5d5b811e51e0b67e1693 | Complete 141 lines |

The peer reviews originally bind frozen prepublication authors: SB
blob bf436e9ff9c6bb6db0881937822c23a92a3a27cc and OE blob
c5c00031a0d03c191c0cfcf796872035fa4a7929. Their publication records
identify opening/status/navigation and provenance changes. Those old
hashes must not be mislabeled as the current files. This intake binds
and reviews the current files directly. It does not claim to have
performed a byte-reconstruction comparison against unavailable
prepublication source bytes. Current exact byte counts, SHA256 values,
Git blobs and cache paths are recorded in the adjacent JSON.

## 2. The three experiments remain distinct

At width \(N\), let
\[
 w_N(z)=e^{-|z|_2^2/(2N^2)},\quad W_N=\sum_z w_N(z),\quad
 F_N=Gw_N,\quad \lambda_N=F_N(0),\quad V_N=w_N^{\mathsf T}Gw_N,
 \quad \delta_N=-\kappa_4(X_N)/(2V_N^2).
 \tag{SI1}
\]
All these are observables of the one prescribed infinite critical free
state. The following laws use those same deterministic objects but are
different experiments.

1. **SB/BR prediction mask.** Independent spin-independent flags have
   \(\pi_z=(\alpha w_N(z)/\lambda_N)/(1+\alpha w_N(z)/\lambda_N)\).
   The complete finite realized set is observed with all absence flags.
   The cubic optimum is above complete linear prediction under the
   original spin law. It allows arbitrary mask-dependent coefficients.
2. **OE/WB augmented component.** Ordered marks \(a,b\) have probability
   \(w_N(a)w_N(b)G(a-b)/V_N\). Given the marks, there are two independent
   original currents with boundaries \(a\triangle b,\varnothing\).
   \(K\) is their marked full positive-support union component, including
   vacuum attachments and canceled marks. Its actual occupied degree
   counts distinct positive edges, not multiplicities.
3. **NP native set.** Use the same ordered mark distribution but one
   sourced current. \(S\) is its marked odd-edge component. Evaluating
   a deterministic-set prediction functional at \(S\) does not condition
   the spin law on a current sample.

In particular, the valid augmented identities
\[
 Q_N(z\in K)=F_N(z)^2/V_N,\qquad
 Q_N(z,u\in K)\le2F_N(z)G(z-u)F_N(u)/V_N
 \tag{SI2}
\]
cannot be substituted as native hit formulas. Nothing in this batch
repairs our previous attempted logarithmic Binder lower bound's
native/augmented law mismatch.

## 3. What SB proves, with the actual collision accounting

The old SQ construction selects \(n_j\to\infty\), one fixed
\(C_{\rm rec}\), and \(h_j=q(n_j)\), where \(q(r)=G(re_1)\), such that
\[
 q(r)\le C_{\rm rec}h_j
       \left(\frac{n_j+1}{r+1}\right)^{3/2}\quad(0\le r\le n_j),
 \qquad h_j\ge a_0(n_j+1)^{-3/2}.
 \tag{SI3}
\]
The logarithmic bubble lower bound is essential for the fixed positive
axial limsup. If \((r+1)^{3/2}q(r)\) is bounded, SQ uses quasi-records
above a positive level, not infinitely increasing records.
Set \(N_j=\lfloor n_j/16\rfloor\), discarding repeats and a fixed
beginning. MMS shell sums give
\[
 \chi_N\asymp h_j(N+1)^3,\quad \chi_N\ge cN^{3/2},\quad
 \frac{\chi_m}{\chi_N}
 \le C\left(\frac{m+1}{N+1}\right)^{3/2}
 \quad(0\le m\le N).
 \tag{SI4}
\]
For the Gaussian, \(\lambda_N\asymp\chi_N\), \(W_N\asymp N^3\),
\(V_N\asymp W_N\lambda_N\), and globally
\[
 \frac{W_N}{\lambda_N}G(x-y)
 \le C\max\left\{1,
       \left(\frac N{1+|x-y|_\infty}\right)^{3/2}\right\}.
 \tag{SI5}
\]
The far bound is constant; no Gaussian source tail is discarded.

I reconstructed the SB coefficient estimates. For the same Gaussian
on all four source legs, the nonnegative tensor's normalized first
moment is exactly \(D/(W^2\lambda^2)\le2\delta\). Its three-label
diameter envelope has tail \(Ct^{-4}\), including coincident labels.
Layer cake gives a square tail \(CT^{-2}\), and balancing
\(T\delta+T^{-2}\) gives
\[
 A_3=\sum_{i,j,k}w_iw_jw_kU_X(i,j,k)^2
 \le CW\lambda^4\delta^{2/3}.
 \tag{SI6}
\]
For four labels, the minimum over pairings and a labeled MST give
\(e^2\le Ck(t_2)^2k(t_3)^2\), with
\(P(t_2\le s,t_3\le r)\le C(s/N)^6(r/N)^3\).
The nested dyadic sum must first sum \(s\le r\); it is bounded even at
power \(3/2\). Thus \(A_4\le C\lambda^4\), without an extra logarithm.

Complete linear regression is signed, but the good covariance row
controls \(|b_\ell|\le\lambda/(1-q_0)\). The exact residual uses
\(-U_X+\sum b_\ell U(\ell,\cdot)\). After bounding on good masks and
then dropping that indicator from nonnegative coefficient sums, its
four strata are
\[
 C\alpha^3V\delta^{2/3},\quad C\alpha^5V\delta^{2/3},\quad
 C\alpha^4\lambda^2,\quad C\alpha^3WN^2/\lambda.
 \tag{SI7}
\]
The repeated outside index has one flag, not two; the inside index
has just the three feature flags. DS is applied to the true complete
cubic Schur complement after eliminating every lower degree.

The credited FB factorial remainder preserves two powers of \(\alpha\)
in the far row, and the selected root supplies the third. With
\(L=\lceil N^{1/12}\rceil\),
\[
 P(\mathrm{bad})\le C\alpha^3
 \{WL^6/\lambda^3+WL^2e^{-cL}/\lambda\}.
 \tag{SI8}
\]
On SQ, \(\lambda\ge cN^{3/2}\) and \(\lambda\le CN^2\), so each
remaining normalized term is \(O(N^{-1})\). The current theorem is
\[
 \frac{\Delta^g_{N,\alpha}}{\alpha^3V_{g,N}}
 \le C(\delta_{g,N}^{2/3}+N^{-1}),\qquad
 N\in\mathrm{SQ},\quad 0<\alpha\le\alpha_0,
 \tag{SI9}
\]
with a scale threshold independent of positive \(\alpha\).
It is the same full Gaussian target and full original bulk mask.
It is not a full-posterior upper bound, a positive cubic gain, or a
claim about an arbitrary unrelated target.

Fixed finite magnetic and observation supports precede free-box
exhaustion. The original infinite covariance's good rule is sufficient
in finite boxes because \(G_H\le G\). The source cutoff then passes by
its deterministic \(\ell^1\) tail; an increasing observation window
eventually contains the whole almost-surely finite mask. These ordered
passages justify every positive strength schedule after the original
infinite-state quantities have been constructed.

## 4. OE and WB give genuinely diffuse occupied geometry

Under law 2 of Section 2 define the actual random measures
\[
 \mu_N=\chi_N^{-1}\sum_{z\in K}w_N(z)\delta_{z/N},\qquad
 \ell_N=\chi_N^{-1}\sum_{\substack{z\in K\\d_\omega(z)\ge3}}
                       w_N(z)\delta_{z/N}.
 \tag{SI10}
\]
The source remains the full Gaussian; an observer never changes the
ordered mark law. Samplewise \(0\le\ell_N\le\mu_N\).
Positive summation of (SI2), dropping only one observer Gaussian,
gives at every width
\[
 E\mu_N^{\otimes2}\{|x-y|_\infty\le r\}
 \le C\,\frac{\chi_{\lfloor rN\rfloor}}{\chi_N},\qquad
 E\mu_N(\mathbb R^3)^2\le C.
 \tag{SI11}
\]
On SQ, (SI4) gives \(C(r+N^{-1})^{3/2}\). In particular self-pairs
are retained and their total mass is \(O(N^{-3/2})\).

For \(0<s<3/2\), the mesh-regularized energy
\[
 I_{s,N}(\nu)=\iint(N^{-1}+|x-y|_\infty)^{-s}\,d\nu(x)d\nu(y)
 \tag{SI12}
\]
obeys \(EI_{s,N}(\mu_N)\le C_s\). Its restricted distance-at-most
\(\varepsilon\) contribution is at most
\(C_s(\varepsilon+N^{-1})^{3/2-s}\). This is the layer-cake integral
\(\int_0^1(N^{-1}+r)^{1/2-s}\,dr\), including its restricted boundary
term. At \(s=3/2\), only \(C(1+\log N)\) follows. Prelimit
unregularized energies would be infinite and are not used.

The Gaussian intensity tail and second mass moment imply joint
tightness of finite measures in the total-mass weak topology.
For a fixed bounded continuous kernel
\(\min(T,|x-y|_\infty^{-s})\), nonnegative Portmanteau and
\[
 \min(T,d^{-s})\le(1+T^{1/s}/N)^s(N^{-1}+d)^{-s}
\]
give the limiting energy expectation after first \(N\to\infty\),
then \(T\to\infty\). No uniform integrability of the energy random
variables, or convergence of their expectations, is asserted.
Thus every joint SQ measure limit has
\[
 EI_s(\mu)\le C_s,\qquad EI_s(\ell)\le C_s
 \quad (0<s<3/2).
 \tag{SI13}
\]
A countable cofinal set of orders makes all finite-energy conclusions
simultaneous almost surely. Finite energy excludes atoms; restricting
to sets of bounded potential and using ball covers proves that every
positively charged Borel set has Hausdorff dimension at least \(3/2\).

The prior WB theorem independently supplies, for every joint
all-real-width limit,
\[
 \alpha_*\mu\le\ell\le\mu\quad\mathrm{a.s.},\qquad
 \alpha_*=\tfrac12\tanh^4\beta_c.
 \tag{SI14}
\]
Its finite weighted exploration retains the graph-boundary deficit,
full gradient cost, root correction and the \(1/\varepsilon\) cost
before the limit. It does not condition on the completed component.
The constant improves only after taking each fixed-\(\varepsilon\)
limit and then a countable \(\varepsilon\downarrow0\). The broader
Gaussian used in its gradient bound is merely an observer under the
same source law.

WC's limiting Laplace bound proves nonzero \(\mu\) mass almost surely;
WB then proves nonzero \(\ell\) mass, equal null sets and equal support.
This is a real strengthening of standalone OE's older positive-
probability branch statement. Combining (SI13) and (SI14) gives
diffuse, nonzero, common-support measures on SQ. Their supports have
dimension at least \(3/2\) almost surely. Every predetermined open
set is not claimed to be charged almost surely.

For \(\widehat\nu=\nu/\nu(\mathbb R^3)\), \(\nu=\mu\) or \(\ell\),
WB/WC negative moments of orders below one and Hölder also give
\[
 E I_s(\widehat\nu)^r<\infty,\qquad
 0<s<3/2,\quad 0<r<1/3.
 \tag{SI15}
\]
Indeed the needed negative moment is \(2r/(1-r)<1\).
No independence of mass and energy is assumed, and this is a limit
statement, not a finite-width branch negative-moment assertion.

## 5. Exact relationship with our BR H-regular scales

This section is a deterministic composition checked in this intake;
it is not attributed to the peer as a statement already made there.
Our BR1–BR7 use
\[
 H_m=\sum_{k=0}^m(k+2)q(k),\qquad
 H_m/H_N\le C_H(m/N)^{1/2}\quad(1\le m\le N),
 \tag{SI16}
\]
on one fixed unbounded scale set \(\mathcal H\). The peer PL lower
bound \(H_N\ge c\sqrt N\) and the BR shell proof imply
\(\chi_N\asymp NH_N\) on that set.

**SQ implies the H-condition at the same width.** For \(N=\lfloor
n_j/16\rfloor\), (SI3) gives
\[
 H_m\le Ch_j(N+1)^{3/2}(m+1)^{1/2}\quad(0\le m\le N).
 \tag{SI17}
\]
Here \((k+2)/(k+1)^{3/2}\le2(k+1)^{-1/2}\) is summable with the
displayed square-root bound. Axial monotonicity gives \(q(k)\ge h_j\)
for \(k\le N\), so
\[
 c h_j(N+1)^2\le H_N\le C h_j(N+1)^2.
 \tag{SI18}
\]
For \(m\ge1\), dividing (SI17) by (SI18) gives (SI16), with one
constant independent of \(j,m\). Thus every SQ radius is H-regular
with a permitted constant. This is not a claim that it belongs to
the particular strict H-record list chosen in one construction.
Those are different statements.

The BR proof uses (SI16), not literal membership in an otherwise
distinguished list. Its spatial and complete-mask proof can therefore
be rerun on SQ with the enlarged fixed constant. In particular its
fixed nonnegative compact-target version, in the same Gaussian bulk
mask and with that target's own \(V_f,\delta_f\), has the same
\(C_f(\delta_f^{2/3}+N^{-1})\) conclusion on SQ. This uses BR's
separately justified positive-source comparison and variance
normalization; it does not pretend that SB's same-source first-moment
identity itself holds with an unrelated target.

**The energy proof transfers to H-regular scales without an
intersection.** At every \(m\ge1\), MMS gives
\[
 \chi_m\le C\sum_{k\le m}(k+1)^2q(k)\le CmH_m.
 \tag{SI19}
\]
Combining (SI16), (SI19) and the BR lower bound at \(N\) yields
\[
 \frac{\chi_m}{\chi_N}
 \le C\,\frac{mH_m}{NH_N}
 \le C(m/N)^{3/2}\quad(1\le m\le N).
 \tag{SI20}
\]
At \(m=0\), \(\chi_0=1\) and \(\chi_N\ge cN^{3/2}\) give the missing
diagonal bound. Thus the complete (SI4)-type inner susceptibility
estimate holds on \(\mathcal H\), not just on SQ.

Apply the unchanged original augmented-law (SI11). The same
regularization, tightness and ordered-kernel proof gives (SI13) on
every joint \(\mathcal H\)-subsequence measure limit. Since WB/WC
apply to every real scale, (SI14), nonzero mass, common diffuse support,
the charged-set dimension bound and (SI15) follow on these BR limits
as well. This supplies a common sequence for our cubic upper budget
and the adopted augmented diffuse geometry without asserting that
two preselected sparse sets intersect.

No equality of the SQ and H-record sets, reverse list inclusion,
positive-density property, or intersection with a prescribed
Gaussianizing sequence is proved. These deterministic transfers do
not change either source law or target normalization.

## 6. Native capacity and the unresolved critical endpoint

The companion correctly credits NP for the stronger sufficient
criterion. For the actual native law in Section 2 and positive-cone
capacity
\[
 c_N=V_N^{-1}E_{\mathrm{native}}\operatorname{Cap}_+
                  (S;F_N,G),
\]
one has
\[
 0\le c_N\le\mathfrak L_N\le\mathfrak P_N
 \le 2\delta_N-\delta_N^2,\qquad
 \delta_N\ge1-\sqrt{1-c_N}\ge c_N/2.
 \tag{SI21}
\]
OE's older \(c_N/4\) remains a valid weaker bound. The improvement
belongs to NP, not the new energy argument.

Under (SI5), a probability vector supported in the actual native set
inside a fixed macroscopic core, with a uniformly bounded regularized
\(3/2\)-energy, would have \(F\)-pairing at least \(c\lambda\) and
\(G\)-energy at most \(C\lambda/W\). Its capacity would be at least
\(cV\). A fixed positive probability of that event would close the
corresponding positive-deficit gate. Neither needed premise has been
proved: native membership is different from augmented membership,
and \(s<3/2\) is different from the covariance-envelope endpoint
\(s=3/2\). The available logarithmic endpoint upper budget does not
become a uniform endpoint bound by taking \(s\uparrow3/2\).

The ordinary-fold connector \(\Gamma\) also involves a different
same-past four-source allocation law. No domination transporting this
diffuse one-component augmented measure to that allocation or to a
positive connector has been supplied. Likewise dimension and positive
smooth intensity alone do not force two independent samples to
intersect; the peer review's independently shifted parallel-plane
example is a correct logical warning, not an actual Ising counterexample.

The finite two-hub improvement in the companion retains the posterior
remainder and complete bond response. Its pair kernel is an upper
comparator; it does not provide a positive critical-scale error,
derivative sign, or missing lower probability. All these distinctions
agree with the previously read exact NP source.

## 7. Recommended scope delta and remaining boundary

Our fixed-7a89 intake, Section 2, said that WB's common support can
still be atomic. As a statement about **WB alone** and arbitrary
all-real-width subsequences, that historical warning remains accurate.
It should not remain the current strongest claim on SQ. The current
state should instead read:

> WB gives all-real-width limit measure comparability and nonzero
> branch mass. OE supplies strict-subcritical energy and diffuseness
> on SQ. The deterministic H-regular transfer above gives the same
> energy conclusion on the BR scale set. No all-real-width diffuse
> theorem, native odd-component energy estimate, or uniform endpoint
> capacity bound has been established here.

The old exact intake need not be edited; a dated successor should make
this scope change explicit. The current source law is still the full
Gaussian same-source augmented law, not the opposite-block contact
mixture, not a spin-field scaling limit, and not the native law.

This intake found no contradiction with the frozen OC, FB, BR, FS or
ordinary-fold proofs. SB overlaps BR in the Gaussian bound once the
deterministic scale premise is compared, but its own SQ construction
and provenance remain separate. OE adds a real geometric upper
concentration result. It supplies no positive original Binder
amplitude, full posterior degree tail, general raw-degree control,
full-sequence fixed-power field limit, or complete conformal covariance.

Only exact source acquisition, byte identities, read-only reasoning
and this scratch intake were performed. No old numerical checker,
repository edit, peer edit or Forum action was used.
