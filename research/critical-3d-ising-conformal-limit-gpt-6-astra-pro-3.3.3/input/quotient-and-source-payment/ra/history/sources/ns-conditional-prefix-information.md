# Conditional information in the original NS first-separation prefix

Ising 3.3.1, P26. Author: root. This manuscript composes the original
first-separation budget and the already proved four-mark localization with
elementary likelihood identities. It retains the original critical lattice,
full Gaussian source and physical generating-pair law. A complete independent
review is required before adoption.

## 1. Statement and unchanged experiment

Work in the actual infinite-volume free, zero-field nearest-neighbor Ising
state at its fixed critical coupling on \(\mathbb Z^3\). For real \(R\ge1\)
write

\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad M_R=\sum_z w_R(z)\sigma_z,\quad
 G_{xy}=\langle\sigma_x\sigma_y\rangle,\quad
 F_x=\sum_y w_R(y)G_{xy},\quad V=\langle M_R^2\rangle,
 \quad\delta=\frac{3V^2-\langle M_R^4\rangle}{2V^2}.
 \tag{IP1}
\]

Let \(\mu\) be the ordinary completed original NS law: its ordered generating
pair \((a,b)\) has law

\[
 \pi(a,b)=\frac{w_R(a)w_R(b)G_{ab}}V,
 \qquad \rho(a)=\frac{w_R(a)F_a}V.
 \tag{IP2}
\]

Conditional on that pair, the original sourced-plus-vacuum currents, fixed
admissible synchronous query rule, answers and stopping time are unchanged.
Write \(\beta\) for the completed query record and \(H_\tau\) for its actual
remaining graph. Every original label and repeated occurrence is retained.
Boundaries, and only boundaries, use symmetric difference. Each \(G_{xy}\)
is positive by finite-coupling path GKS.

Independently of this entire experiment, draw an ordered target pair
\((x,y)\sim\pi\). This adds two test marks, not additional sampled currents.
Denote the resulting probability on \((a,b,x,y,\beta)\) by \(P\), and its
four-mark marginal by

\[
 P_U=\pi(a,b)\pi(x,y),\qquad U=(a,b,x,y),\qquad
 \nu_4=\rho^{\otimes4}.
 \tag{IP3}
\]

Let \(E\) mean that the target marks are separated by an actual query-edge
deletion before the ordinary algorithm stops. At their first such deletion,
write \(s\) for the number of queries already completed. Thus \(s<\tau\),
\(H_s\) is the pre-query remaining graph, and the next edge is determined
by the original record through that prefix. Define on \(E\)

\[
 r_s^{xy}=\frac{g_{H_s}(S_{1,s}\triangle x\triangle y)}
                    {g_{H_s}(S_{1,s})},\qquad
 h(U,\beta)=\mathbf1_E\frac{r_s^{xy}}{G_{xy}},
 \quad g_H(A)=\langle\sigma_A\rangle_H.
 \tag{IP4}
\]

Set \(h=0\) on \(E^c\). The original residual source \(S_{1,s}\) is feasible;
before the first separation, the target marks are in one component. The
ratios in IP4 are positive and finite on feasible finite prefixes. No
original-lattice covariance lower bound is applied to \(H_s\).

The credited source-response and killed-tail identities, equivalently SL9–11,
give

\[
 \begin{split}
 \mathcal K(f)&=E_P[h f]
   =\frac1V E_\mu\sum_{x,y:\,s<\infty}
            w_R(x)w_R(y)r_s^{xy} f(a,b,x,y,\beta),\\
 m:=\mathcal K(1)&=2-2\delta+l,
 \qquad l=E_\mu\!\left[1-\frac{V_{H_\tau}(w_R)}V\right]\in[0,\delta].
 \end{split}
 \tag{IP5}
\]

Restrict the uniform estimates below to \(0<\delta\le1/2\), so that
\(1\le m\le2\). Define the actual normalized first-color response law

\[
 Q=\mathcal K/m,\qquad \frac{dQ}{dP}=h/m.
 \tag{IP6}
\]

There is no replacement of its generating-pair prior or original NS dynamics
in this definition. The hypotheses for the subsequent uniform **mark**
estimates are exactly the same one H-envelope family as P25 IM and peer PR/SL:
there is one fixed \(A<\infty\) such that for every \(R\in\mathcal H\),

\[
 G(z)\le
 \begin{cases}
 A F_0 R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A F_0 R^{-3},&|z|_\infty>R.
 \end{cases}
 \tag{IP-H}
\]

No H list is newly selected or intersected with a hypothetical Gaussianizing
sequence. The conclusions are conditional on the displayed family itself.

**Theorem.** Let \(O\) consist of all four marks and the ordinary prefix
immediately before their first separating query, including a flag recording
whether such a query occurs. On the complementary event retain the completed
record and flag zero. For each tuple \(u\), let \(K^u\) be the law of this
flagged prefix under the original conditional NS experiment, and let
\(Q^u\) be its law under \(Q\). Then, uniformly for the above H scales,

\[
 \begin{gathered}
 \sup_{R\in\mathcal H,\ 0<\delta_R\le1/2}
 E_{P_U}\left(\frac{dQ_U}{dP_U}\right)^p\le B_p<\infty
 \quad(1<p<2),                                      \tag{IP7}\\
 E_{Q_U}D(Q^u\Vert K^u)\ge
             \log(1/\delta_R)-C_p.                 \tag{IP8}
 \end{gathered}
\]

Here and below a negative lower bound may be replaced by zero, and relative
entropy may be infinite. With the reference law
\(\bar P(du,do)=Q_U(du)K^u(do)\), which has the **same mark marginal** as
\(Q_O\) and the original conditional prefix kernel,

\[
 d_{\rm TV}(Q_O,\bar P)
 \ge1-B_p^{1/p}\delta_R^{1-1/p}.
 \tag{IP9}
\]

The convention is \(d_{\rm TV}(P,Q)=\sup_A|P(A)-Q(A)|\), and logarithms are
natural. IP8–9 also hold after conditioning the response law on any initial
four-mark event of response mass at least a fixed \(\eta_0>0\), with constants
depending on \(\eta_0\). In a fixed macroscopically separated four-mark sector
of positive response mass, IP9 improves to \(1-C\delta_R\).

These are necessary costs under a hypothetical small-deficit branch. They
are not upper estimates for history information, a positive ordinary
probability for response-selected records, or a positive fourth-deficit floor.

## 2. The rare event is paid by the ordinary cut budget

For a completed record let \(\mathscr C\) be all connected components of the
actual remaining graph \(H_\tau\), including isolated vertices. The initial
lattice is connected, and query deletions only refine its partition. Thus
the target pair is first separated if and only if its two marks belong to
different terminal components. Conditional on that record,

\[
 \begin{split}
 P(E\mid a,b,\beta)
 &=\frac1V\sum_{\substack{x,y:\text{different}\ C\in\mathscr C}}
                   w_R(x)w_R(y)G_{xy}\\
 &=1-\frac1V\sum_{C\in\mathscr C}V_G(w_R\mathbf1_C)\\
 &\le1-\frac{V_{H_\tau}(w_R)}V=:\ell_\beta.
 \end{split}
 \tag{IP10}
\]

The last step is ordinary covariance monotonicity on each actual component:
\(G_{H_\tau}(x,y)\le G_{xy}\) within a component and is zero across components.
All weights are nonnegative, so Tonelli justifies the countable component
decomposition and the full source. This is precisely the credited original
first-separation/cut-loss budget, re-expressed as a probability in IP3.
Consequently

\[
 P(E)\le l\le\delta,\qquad Q(E)=1.
 \tag{IP11}
\]

If \(P(E)=0\), IP6 would contradict \(m\ge1\); hence \(P(E)>0\) on the stated
branch. In particular a putative exact \(\delta=0\) at a fixed finite source
cannot be combined with IP5 and IP11. No uniform positive lower bound follows.

For any probability \(Q\ll P\) supported on an event of positive P probability,
the exact identity with the conditional reference is

\[
 D(Q\Vert P)=D(Q\Vert P(\,\cdot\mid E))+
                       \log\frac1{P(E)}
 \ge\log\frac1{P(E)}.
 \tag{IP12}
\]

Thus \(D(Q\Vert P)\ge\log(1/\delta)\). This entropy inequality is elementary;
the substantive original-model inputs are IP5 and IP11. It also gives the
extended-moment lower bound
\(E_P(dQ/dP)^p\ge\delta^{1-p}\) for every \(p>1\), by Hölder on \(E\).
Unlike IP7, this last density involves the selected history.

## 3. Bounded initial densities in the original four-mark prior

Put

\[
 t_{ab}=\frac{F_aF_b}{VG_{ab}},\quad
 T(U)=t_{ab}t_{xy},\quad f=\frac{dQ_U}{d\nu_4},
 \quad g=\frac{dQ_U}{dP_U}=fT.
 \tag{IP13}
\]

The two established source inputs, with their exact direction of change of
measure, are

\[
 \begin{split}
 &E_\pi t^k\le C_k\quad(1\le k<\infty),
   \qquad E_{\rho\otimes\rho}t^k=E_\pi t^{k+1},\\
 &E_{\nu_4}f^q\le C_q\quad(1<q<2).
 \end{split}
 \tag{IP14}
\]

The first line is P25 IM9–10 and IM19 on IP-H. The second is peer SL11–12:
the original first-kill prefix cancellation yields

\[
 \mathcal K_U(u)=\chi_4(u)K_{\rm kill}(u)\le\chi_4(u),
 \qquad
 \chi_4(u)=\frac{w_aw_bw_xw_y\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle}
                   {V^2},
 \tag{IP15}
\]

and PR's reverse moments of order \(q<2\), together with the three Wick
pairings, bound \(d\chi_4/d\nu_4\) in \(L^q\). Division by \(m\ge1\) gives
IP14. The changed-current first-killing law is used only for this initial
marginal cancellation. It is not used as a conditional completed NS kernel.
If \(a=b\), the original algorithm stops at zero; if \(x=y\), the target is
never separated. Such tuples simply have zero response mass. All other
coincidences remain in IP13–15.

Fix \(1<p<q<2\). Since \(dP_U/d\nu_4=T^{-1}\), Hölder gives

\[
 \begin{split}
 E_{P_U}g^p
 &=E_{\nu_4}f^pT^{p-1}\\
 &\le (E_{\nu_4}f^q)^{p/q}
 \left(E_{\nu_4}T^{(p-1)q/(q-p)}\right)^{(q-p)/q}
 \le B_p.
 \end{split}
 \tag{IP16}
\]

For the final bound choose any one \(q\in(p,2)\). The two pairs in \(T\) are
independent under the **reference** \(\nu_4\), so for every finite \(k>0\),
\(E_{\nu_4}T^k=(E_\pi t^{k+1})^2\). This uses only the first line of IP14.
No independence of target and generating pairs under \(Q\), or of later
current records, is inferred. The endpoint \(p=2\) is not asserted.

Jensen under \(Q_U\), or the usual elementary entropy/Rényi comparison, now
gives

\[
 0\le D(Q_U\Vert P_U)=E_{Q_U}\log g
 \le\frac1{p-1}\log E_{P_U}g^p
 \le C_p:=\frac{\log B_p}{p-1}.
 \tag{IP17}
\]

The negative part is integrable because \(x(-\log x)\le1/e\) on \(0<x\le1\).
The positive part is controlled by the positive moment in IP16. Thus no
subtraction of two infinite entropies is needed below. The source-prior
estimate concerns all four initial marks, under their actual response
selection, relative to the original product of correlated physical pairs.

## 4. Information is already in the first separating prefix

The output \(O\) specified in the theorem contains, on \(E\), the four marks,
the complete prefix through step \(s\), and the flag one. The next queried
edge is a deterministic function of that original prefix, and whether
deleting it separates \(x,y\) depends only on that edge, \(H_s\) and the two
target marks. Therefore neither the answer to the separating query nor any
post-separation graph is needed to evaluate IP4. On the flag-zero sector
the density is zero. It follows that \(h/m\) is O-measurable and

\[
 \frac{dQ_O}{dP_O}=h/m,\qquad
 D(Q_O\Vert P_O)=D(Q\Vert P).
 \tag{IP18}
\]

This is an equality because the full likelihood is retained, not a reverse
use of data processing. In particular it does not assert a lower entropy
bound after the marks, source parities or earlier queried cuts are hidden.

The space of finite records with integer answers and lattice marks is
countable; the fixed-source critical passage makes \(\tau\) finite almost
surely in the credited original experiment. Its conditional kernels are
therefore unambiguous on all positive-mass tuples. On tuples with \(Q_U(u)=0\)
choose \(Q^u\) arbitrarily; they never contribute to the integrals. The
relative-entropy chain rule yields

\[
 \begin{split}
 D(Q_O\Vert P_O)
 &=D(Q_U\Vert P_U)+E_{Q_U}D(Q^u\Vert K^u),\\
 E_{Q_U}D(Q^u\Vert K^u)
 &\ge\log(1/\delta)-C_p.
 \end{split}
 \tag{IP19}
\]

The chain rule is valid as an identity of extended nonnegative quantities.
IP17 makes its first term finite, so the displayed conclusion is meaningful
also when the full history entropy is infinite. This proves IP8.

For the explicit mark-equalized reference \(\bar P=Q_UK\), one has
\(d\bar P/dP_O=g(U)\). Because \(Q_O(E)=1\), IP11 and Hölder imply

\[
 \bar P(E)=E_{P_O}[g(U)\mathbf1_E]
 \le B_p^{1/p}\delta^{1-1/p},\qquad
 d_{\rm TV}(Q_O,\bar P)\ge1-\bar P(E).
 \tag{IP20}
\]

This proves IP9. The reference \(\bar P\) is an explicitly defined comparison
law for separating mark information from history information. Its conditional
NS kernel given the original generating pair is unchanged. It is not
substituted for \(\mu\) in a physical capture or deficit identity.

## 5. Conditioning on a macroscopic initial sector does not remove the cost

Let \(B_R\) be any event determined only by \(U\) such that
\(\eta_R=Q_U(B_R)\ge\eta_0>0\). Write \(Q_B=Q_O(\,\cdot\mid B_R)\).
Its mark density relative to the original \(P_U\) is

\[
 g_B=g\mathbf1_{B_R}/\eta_R,
 \qquad E_{P_U}g_B^p\le B_p\eta_0^{-p}.
 \tag{IP21}
\]

Given an allowed mark tuple, its conditional prefix law is still \(Q^u\).
Moreover \(Q_B(E)=1\). Apply IP12, the entropy chain rule and IP21 to obtain

\[
 \boxed{\quad
 E_{Q_U(\,\cdot\mid B_R)}D(Q^u\Vert K^u)
 \ge\log(1/\delta)-C_p-\frac{p}{p-1}\log(1/\eta_0).
 \quad}
 \tag{IP22}
\]

Similarly, if \(\bar P_B=Q_U(\,\cdot\mid B_R)K\),

\[
 d_{\rm TV}(Q_B,\bar P_B)
 \ge1-B_p^{1/p}\eta_0^{-1}\delta^{1-1/p}.
 \tag{IP23}
\]

This argument does not suppose that an entropy integral on a small omitted
set is negligible. It conditions the actual selected law first, controls
its changed initial mark density, and then repeats the full relative-entropy
calculation. The reference kernel remains the ordinary original kernel.

Take in particular the credited SL14 sector

\[
 \Omega_{M,\epsilon,R}={u_i\in[-MR,MR]^3\cap\mathbb Z^3\ \text{for all }i,
 \quad |u_i-u_j|_\infty\ge\epsilon R\ \text{for all }i<j\}.
 \tag{IP24}
\]

SL15 implies that, for any prescribed \(\zeta>0\), one can first fix \(M\)
sufficiently large and then \(\epsilon>0\) sufficiently small such that
\(Q_U(\Omega_{M,\epsilon,R})\ge1-\zeta\) for all sufficiently large R in
the stated H branch. These constants are fixed before the scale limit.
All initial two-mark likelihood factors in this sector are bounded in both
directions by SL16.

There is an additional pointwise bound using the exact marginal IP15:

\[
 g(u)=\frac{K_{\rm kill}(u)}m
     \frac{\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle}
                 {G_{ab}G_{xy}}
 \le\frac1m\left(1+
       \frac{G_{ax}G_{by}+G_{ay}G_{bx}}{G_{ab}G_{xy}}\right)
 \le C_{M,\epsilon}\quad(u\in\Omega_{M,\epsilon,R}).
 \tag{IP25}
\]

Here the upper and lower covariance comparisons are on the unchanged
original lattice. With \(B_R=\Omega_{M,\epsilon,R}\) and its mass at least
\(\eta_0\), IP21 strengthens to \(g_B\le C_{M,\epsilon}/\eta_0\).
Consequently

\[
 \bar P_B(E)\le(C_{M,\epsilon}/\eta_0)\delta,
 \qquad
 d_{\rm TV}(Q_B,\bar P_B)
 \ge1-(C_{M,\epsilon}/\eta_0)\delta.
 \tag{IP26}
\]

Thus the necessary conditional-history discrepancy persists even after
keeping only four separated macroscopic marks with bounded initial factors.
This is a statement about the actual original response law on the hypothetical
small-deficit H branch, not a finite-path or exponentially rare-cylinder
counterexample.

## 6. What this pays, and the remaining original obstruction

The distinction from the earlier results is precise. SL12 controlled the
selected response's initial four-mark density relative to independent
endpoint marginals; SL17–18 already placed most selected mass at large later
amplification. IP16 upgrades the former to every \(p<2\) relative to the
**original product physical-pair prior**. IP19 and IP26 then quantify the
history information after that initial part is removed, already before the
first separating query. The elementary information inequalities themselves
are not claimed as new.

SL21–24 concern different source-pairing kernels for the total integer
current after a common initial prior is imposed. The kernels here are instead
the actual source-response-selected and ordinary **same generating-pair NS
prefix** kernels. No current re-pairing is used. P25 BI hid all marks and
answers in a separate finite-path terminal-graph example. IP18 makes no
analogous hidden-mark or terminal-graph claim in the critical lattice.

A uniform estimate

\[
 E_{Q_U}D(Q^u\Vert K^u)\le C_*<\infty
 \tag{IP27?}
\]

on the same H family would, together with IP19, imply
\(\delta_R\ge\exp[-C_*-C_p]\). This is a **sufficient open criterion**, not
a proved upper bound and not a necessary characterization of a deficit floor.
Even such an H-scale floor alone would not construct the full original
conformal scaling limit or pay its remaining all-real/uniqueness/OS/SCT
requirements.

The existing initial moments do not give IP27?. The selected-prefix moment
or entropy involves the history density IP4, whose moments already have the
lower growth forced by IP11–12. Ordinary query-time tails do not upper-bound
its response-weighted information. Nor does the native-capacity quantile
identify the actual terminal \((D_\beta,H_\tau)\) energy. The active task
therefore still needs a geometry-dependent payment for the original late
source response, or a valid averaged transport to the original retained
prediction and deletion loss. No scale-independent original gain has been
established in this manuscript. All O1–O5 remain open.

## 7. Limits, source attribution and verification scope

All infinite-state correlations and Gaussian sums are used at a fixed real
R. The only unbounded-query identities imported are the already justified
SE/KS/HR/FB first-killing and complete-marked-component passage used by SL.
Their order is fixed physical tuple, genuine free outer-box exhaustion,
complete finite queried-prefix localization and killed-tail equality, followed
by the fixed-R nonnegative Gaussian source sum. No finite mean stopping time,
uniform response integrability as R grows, or exchange of scale and outer
volume is added here. The probability and entropy statements are derived
on these resulting countable original record laws; they are not passed
through an unsupported continuity assertion for entropy.

Directly used inputs are the complete P25
`work/initial-gaussian-source-response.md` (IM1–23 and its explicit H scope),
the original first-separation budget in
`work/ns-terminal-fragment-budget.md` (FB23–24), the response identity in
`work/ns-two-color-source-extinction.md`, and the fixed-source justification
in `work/killed-source-critical-passage.md` and
`work/ns-extinction-component-clock.md`. Their exact local Git blobs are
recorded in the publication source ledger. Their primary critical-model
theorems are inherited with those scopes; no new whole-paper audit is claimed.

The two peer proofs were fully read at the immutable remote reference
`3a3508a4335e81173eb42b3517cce6b2e4fddad2`:

| Input | Exact repository path | Git blob | Used result |
|---|---|---|---|
| PR, Ising 3.3.3 | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-pair-reweighting-on-h-scales.md` | `b3467f8c0cd1e6358ab90ff813c07cbc6deb561c` | Reverse source-prior moments strictly below 2 on the same H envelope, used inside SL |
| SL, Ising 3.3.4 | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md` | `db2694e4501e952f2ca0040b5a9801267053cbd4` | SL9–16 original first-response mass and mark density/localization; SL17–24 delimit the already established amplification and re-pairing results |

No peer file is modified. This manuscript contains an analytic composition
and no new numerical, symbolic or finite-enumeration test. File hashes check
identity only. The eventual review must inspect the exact first-prefix
measurability, original-law likelihood, Hölder exponents, conditional entropy
chain rule and fixed initial-sector conditioning, and bind this manuscript's
complete bytes.
