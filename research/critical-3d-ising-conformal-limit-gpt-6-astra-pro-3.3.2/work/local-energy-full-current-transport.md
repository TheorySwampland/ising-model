# Local thermal transport of the complete marked current and physical FK laws

Ising 3.3.2. Research manuscript, 2026-10-12 UTC. Formation author:
`survey_middle`. `survey_late` proposed transferring the already paid spin
heating likelihood through the current power-parameter identity, including
the quadratic count-noise cost and the positive source normalizer. The
author derived and checked the full formulation and proof below, including
the uniform source estimate, infinite-volume passage and physical FK
augmentation. The complete composition was independently reviewed by
`survey_early`, with its separate LHC/GLH authorship disclosed, and accepted
by the formation author. Root read the complete proof, review and acceptance.
The [complete review](review-local-energy-full-current-transport.md) retains
the original frozen identity and records the canonical editorial changes.

The original fixed-power non-Gaussian conformal-limit problem is open.
The new conclusion here is about the entire actual integer-current law,
with its original random source pair, and the entire physical FK law under
a finite local perturbation. It retains even multiplicities and unmarked
background components. Its substantial critical input is the already
proved original-spin local heating theorem, with that theorem's explicitly
recorded upstream energy-collapse dependencies.

## 1. Statement and law

Let the original zero-field free critical Ising model on Z^3 have coupling
\(J_e=\beta_c\) on every nearest-neighbor edge. At scale \(R\), let a
finite edge set \(F_R\) lie in a translate of a cube of diameter at most
\(LR\). With fixed \(K,L<\infty\), choose any deterministic real profile
\(|a_{R,e}|\le K\), and put
\[
 d_e=\frac{s_Ra_{R,e}}{R^2}\mathbf1_{e\in F_R},\qquad
 J'_e=J_e+d_e.                                             \tag{CT1}
\]
All the couplings invoked below are strictly positive at sufficiently
large \(R\). Fix an integer \(k\ge1\). For an arbitrary nonzero
nonnegative summable source \(w=w_R\), set
\[
 X=\sum_xw_x\sigma_x,\qquad V_J=E_JX^2>0.
\]
The complete marked-current experiment \(\mathscr P_{J,w}^{(k)}\) is:

1. Draw ordered marks \((x,y)\) with probability
   \(w_xw_yG_J(x,y)/V_J\), including \(x=y\).
2. Conditional on those marks, draw one original current with sources
   \(x\triangle y\), and \(k-1\) independent original vacuum currents.
3. Retain the marks and every integer count of every current on the
   entire lattice.

The changed experiment uses the same deterministic source and its own
correct variance normalizer \(V_{J'}\). There is no condition on a
connection event beyond the given source constraint.

**Theorem CT.** Adopt the full critical spin-likelihood conclusion of LHC
or its growing-window refinement GLH. For every fixed \(k\), uniformly
over the supports, profiles and nonzero nonnegative summable sources above,
the laws \(\mathscr P_{J',w}^{(k)}\) and
\(\mathscr P_{J,w}^{(k)}\) have both chi-square divergences, both relative
entropies and total variation tending to zero. Every fixed real power of
the likelihood has expectation tending to one, in either direction.

This holds for bounded \(s_R\) by LHC and for \(|s_R|=o(h_R)\) by GLH,
where its explicitly defined \(h_R\to\infty\) satisfies
\(h_R=O(\log\log R)\). The assertion is along all real scales. At a
fixed positive fraction of \(h_R\), only the moment orders whose parameter
budget is paid may be used.

The same conclusions hold after appending the correct independent
Bernoulli augmentation for the sourced current. In particular the complete
physical source-pair marked FK laws converge in both chi-square directions
and in TV. The unmarked ordinary physical FK laws also converge in this
sense, by the separate vacuum specialization in section 6.

The theorem is not uniform in a fixed pair conditioned to be a rare
off-diagonal mark, an event-conditioned four-source law, a growing number
of current copies, or a homogeneous temperature change on infinitely many
edges. None of those changes is needed for the stated experiment.

## 2. Finite current algebra with the actual source normalizer

First work in a finite free nearest-neighbor graph H. All displayed edge
products in this section are finite. Write
\[
 \omega_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 z_A(J)=\sum_{\partial n=A}\omega_J(n),\qquad
 z_0(J)=z_\varnothing(J).
\]
Then \(G_J(x,y)=z_{x\triangle y}(J)/z_0(J)\), including the coincident
case. Relative to counting measure the original marked-current law is
\[
 \frac{w_xw_y}{z_0(J)^k V_J}
 \mathbf1_{\partial n_1=x\triangle y}
 \prod_{i=2}^k\mathbf1_{\partial n_i=\varnothing}
 \prod_{i=1}^k\omega_J(n_i).                              \tag{CT2}
\]
Indeed summing first over the currents and then over the marks gives
\(z_0(J)^k V_J\). Thus the mark prior cancels the source-current
partition function; it cannot be dropped while retaining this formula.

For a finite edge increment \(b\), define the spin partition ratio
\[
 F(b)=\log E_J\exp\Big\{\sum_eb_e\sigma_e\Big\}.
\]
The usual spin/current expansion gives
\(z_0(J+b)/z_0(J)=e^{F(b)}\). Put \(N_e=\sum_{i=1}^kn_{i,e}\).
The exact RN derivative of the changed law in CT2 is
\[
 \mathcal R_d
 =e^{-kF(d)}\frac{V_J}{V_{J+d}}
       \prod_e(1+d_e/J_e)^{N_e}.                         \tag{CT3}
\]
For every fixed real \(p\), set
\[
 d_e^{[p]}=J_e\big[(1+d_e/J_e)^p-1\big].                 \tag{CT4}
\]
The couplings \(J+d^{[p]}\) are positive whenever \(J+d\) and \(J\)
are positive, including negative \(p\). Summing CT2 after multiplication
by the count product at power \(p\) proves the exact identity
\[
 \boxed{
 E_{\mathscr P_{J,w}^{(k)}}\mathcal R_d^p
 =\exp\{k[F(d^{[p]})-pF(d)]\}
   \frac{V_{J+d^{[p]}}/V_J}{(V_{J+d}/V_J)^p}.}
                                                               \tag{CT5}
\]
No conditional-current domination or deletion comparison is used. Both
the perturbed source normalizer and every even count are still present.

## 3. Paying the count correction and source normalizers

For \(|d_e|\le\beta_c/2\), Taylor's theorem on the compact interval
\([-1/2,1/2]\) gives
\[
 r_e^{[p]}:=d_e^{[p]}-pd_e,\qquad
 D_p:=\sum_e|r_e^{[p]}|
 \le C_{p,\beta_c}\sum_ed_e^2
 \le C_{p,K,L}\frac{s_R^2}{R}.                           \tag{CT6}
\]
The last inequality uses \(|F_R|=O_L(R^3)\). This deterministic cost
is the extra integer-count fluctuation; replacing \(d^{[p]}\) by
\(pd\) without it would not give CT5.

Since \(|\sigma_e|=1\), any two finite increments satisfy
\[
 |F(b+r)-F(b)|\le\sum_e|r_e|.                            \tag{CT7}
\]
The density between their spin laws is in
\([e^{-2\|r\|_1},e^{2\|r\|_1}]\). Applied to the positive observable
\(X^2\), this also gives
\[
 \left|\log\frac{V_{J+b+r}}{V_{J+b}}\right|
 \le2\|r\|_1.                                          \tag{CT8}
\]

The source change at the remaining linear parameter is uniformly paid
by the spin likelihood. Let
\[
 L_b=\exp\{\textstyle\sum_eb_e\sigma_e-F(b)\},\qquad
 \epsilon(b)^2=E_J(L_b-1)^2.
\]
For a nonnegative source, the repeated-label fourth-moment bound gives
\(E_JX^4\le3V_J^2\). Hence
\[
 \begin{split}
 \left|\frac{V_{J+b}}{V_J}-1\right|
 &=\left|E_J[(L_b-1)(X^2/V_J-1)]\right|\\
 &\le\sqrt2\,\epsilon(b).                              \tag{CT9}
 \end{split}
\]
The constant is independent of the source mass, diameter and shape. It
also does not require the source to lie near the perturbed edges.
If \(\sqrt2\epsilon(b)\le1/2\), then
\[
 \left|\log\frac{V_{J+b}}{V_J}\right|
 \le2\sqrt2\,\epsilon(b).                              \tag{CT10}
\]

Use the original centered spin log transform
\[
 g_R(t)=\log E_J e^{tY_R},\qquad
 Y_R=R^{-2}\sum_ea_{R,e}(\sigma_e-E_J\sigma_e).
\]
Its exact cancellation of the deterministic mean is
\[
 F(pd)-pF(d)=g_R(ps_R)-pg_R(s_R),
\]
\[
 \epsilon(pd)^2
 =\exp\{g_R(2ps_R)-2g_R(ps_R)\}-1.                       \tag{CT11}
\]
Combining CT5--CT11 gives, whenever the two source errors are at most
one half as above,
\[
 \boxed{
 \begin{split}
 \left|\log E\mathcal R_d^p\right|
 &\le k\big[g_R(ps_R)+|p|g_R(s_R)\big]+(k+2)D_p\\
 &\quad+2\sqrt2\big[\epsilon(pd)+|p|\epsilon(d)\big].
 \end{split}}
                                                               \tag{CT12}
\]
Jensen gives \(g_R\ge0\), including negative arguments. This quantitative
bound isolates all three costs: the paid spin transform, the deterministic
count correction and the positive source normalizer. In particular it
contains no inverse rare mark probability or inverse Binder deficit.

## 4. Full likelihood conclusions and the growing parameter budget

Under LHC, for every fixed \(p\) and bounded \(s_R\), the values of
\(g_R\) in CT11--CT12 tend to zero uniformly. Under GLH they do so for
\(|s_R|=o(h_R)\). Moreover CT6 tends to zero in either case. Thus
\[
 E_{\mathscr P_{J,w}^{(k)}}\mathcal R_d^p\longrightarrow1
 \qquad(p\in\mathbb R\text{ fixed}).                     \tag{CT13}
\]
For a fixed order \(p\), a concrete sufficient GLH budget is
\[
 4\max\{1,|p|\}|s_R|\le h_R.                            \tag{CT14}
\]
Indeed the largest spin-transform argument needed for the two variance
comparisons is \(2\max\{1,|p|\}|s_R|\), and GLH controls signed
transforms through \(h_R/2\). The small remainder in CT6 is handled by
CT7--CT8, not by assuming a larger profile window. To obtain all fixed
orders at once the stated \(o(h_R)\) choice suffices. No moment-order
claim is made at a larger unbudgeted constant fraction of that window.

The forward and reverse chi-square identities are
\[
 \chi^2(\mathscr P_{J+d,w}^{(k)}\Vert\mathscr P_{J,w}^{(k)})
   =E\mathcal R_d^2-1,
\]
\[
 \chi^2(\mathscr P_{J,w}^{(k)}\Vert\mathscr P_{J+d,w}^{(k)})
   =E\mathcal R_d^{-1}-1.                                \tag{CT15}
\]
The reverse moment of order \(p\), evaluated under the changed law, is
\(E_{J+d}\mathcal R_d^{-p}=E_J\mathcal R_d^{1-p}\).
Both relative entropies and TV follow from the standard chi-square bounds.
For each fixed finite \(p\ge1\), the likelihood also converges to one
in \(L^p\): use CT15 for convergence in probability and CT13 at a larger
fixed power for uniform integrability. All these comparisons concern the
full current configuration, rather than a predetermined finite observation.

## 5. Infinite volume and full summable sources

The starting complete critical current laws are the original free-volume
laws. Their fixed finite-source local generating-function construction is
an adopted input, explicitly treated in the credited current-completion
source and FM. We need a further local change-of-couplings passage, not
a claim of global TV convergence of the outer finite boxes.

Fix \(R,d\) and a finite source support. In an increasing free exhaustion,
the scalar factors in CT3 converge: the spin factor is the expectation
of a bounded local exponential, and the source variance is a finite spin
sum. The random count factor uses only the finitely many edges of \(F_R\).
Its exponential moments of any fixed positive order are bounded uniformly
over the exhaustion. For example, increasing those finitely many couplings
by any prescribed finite amount changes the vacuum partition ratio by at
most the exponential of the sum of the increments, while
\[
 \sum_xw_x^2\le V_{H,J}\le\Big(\sum_xw_x\Big)^2.          \tag{CT16}
\]
The same bound applies to the numerator variance after the increase.
Using CT2 proves the required uniform bound on the count generating
function. Absolute values of any signed exponent are covered by such a
positive increase.

Consequently the local count factors and each of their fixed powers are
uniformly integrable. Their finite expectations converge with the local
current laws, and CT3 and CT5 hold for the complete infinite current
configuration. Applying the same argument with a bounded cylinder
observable shows that the measure with density CT3 is exactly the
free-volume limit with the locally perturbed couplings. Cylinder equality
identifies the measure on the countable product space. The positive finite
density and its inverse show mutual absolute continuity at every fixed
scale; no finite-component assumption is needed for this identification.

Next let \(w\in\ell^1\), \(w\ge0\), at that fixed scale. Restricting
the two marks to a finite set B conditions the experiment to the exact
same law with source \(w\mathbf1_B\), with probability \(V_B/V\).
Hence its TV distance from the full-source law is exactly \(1-V_B/V\),
and this tends to zero. Conditional current laws given the marks are
unchanged. The spin variances and the positive source expectations in
CT5 converge by bounded source truncation. The count generating-function
bounds above use finite \(\ell^1\) mass and a positive limiting variance,
so uniform integrability also passes CT3--CT5 to that source.

The estimates CT9 and CT12 have constants independent of B and of w.
They therefore hold for every summable source before \(R\to\infty\)
is taken. This order permits arbitrary scale-dependent full Gaussian
sources and restores all original ordered mark tails. It does not assert
outer-volume TV convergence of all background counts.

## 6. Complete ordinary physical FK augmentation

In the same experiment append independent Bernoulli variables \(b_e\),
with parameter
\[
 u_e(J)=1-e^{-J_e},\qquad
 \Omega=\{e:n_{1,e}>0\}\cup\{e:b_e=1\}.                 \tag{CT17}
\]
Use the complete positive support of the sourced current, including
positive even counts. Do not add the other vacuum currents to this map.
The credited current/FK parity sum shows that, conditional on the marks,
\(\Omega\) is the ordinary q=2 FK law with edge parameter
\(1-e^{-2J_e}\), conditioned on \(x\leftrightarrow y\). After the
original pair mixture its law is
\[
 \frac{w_xw_y}{V_J}\mathbf1_{x\leftrightarrow y}\phi_J(d\Omega).
                                                               \tag{CT18}
\]
For \(x=y\) the condition is empty. This is physical one-replica FK,
not the colored agreement-graph FK law of a two-replica construction.

The Bernoulli likelihood changes only on \(F_R\). Its exact p-th moment
under the original independent bits is
\[
 B_p(d)=\prod_{e\in F_R}
 \left[u_e(J+d)^p u_e(J)^{1-p}
 +(1-u_e(J+d))^p(1-u_e(J))^{1-p}\right].                 \tag{CT19}
\]
For each fixed real \(p\), the logarithm of each factor is zero at
\(d_e=0\), has zero first derivative there, and has bounded second
derivative for \(|d_e|\le\beta_c/2\). Thus
\[
 |\log B_p(d)|\le C_{p,\beta_c}\sum_ed_e^2
       =O_{p,K,L}(s_R^2/R)\longrightarrow0.              \tag{CT20}
\]
The bits are independent of the currents and marks in both underlying
experiments. Therefore the augmented likelihood moment is exactly
\(E\mathcal R_d^p\,B_p(d)\). This proves all the preceding likelihood
conclusions for their joint law. The same measurable map CT17 at both
couplings gives the full marked physical FK conclusion by data processing.
The extra Bernoulli cost is paid; the changed augmentation kernel is not
silently treated as identical.

There is a separate unweighted specialization. Take \(w\) supported
at one fixed site. The marks then coincide almost surely, \(V_J=w_x^2\)
is coupling-independent, and the first current is vacuum. CT17 is the
unconditioned ordinary FK law. This proves full TV and chi-square
convergence for \(\phi_{J+d}\) versus \(\phi_J\). Hiding marks in CT18
would instead leave the source-mass bias and is not used for this claim.

## 7. Actual locally heated geometry supplied by FM

Take the original Gaussian source \(w_R(x)=e^{-|x|_2^2/(2R^2)}\),
\(\lambda_R=V_J/W_R\) and \(m_R=m_c(1/\lambda_R)\) from FM.
The inherited critical susceptibility divergence and magnetic continuity
give \(m_R\to0\). In the common current/FK experiment with \(k=2\),
let A be the Gaussian mass of the root component of \(n_1+n_2\), and
S the mass of the root component of \(\Omega\). These are the same
measurable functions of the complete records at both couplings.

Writing \(\varepsilon_R^{\rm joint}\) for the TV error of the entire
augmented experiment proved above, FM18--FM21 imply under the **actual
locally perturbed law**, for every fixed \(0<\eta\le1\),
\[
 P_{J+d}(A\ge\eta S)
 \le(1+\coth1)\sqrt{K_0m_R/\eta}
           +\varepsilon_R^{\rm joint}\longrightarrow0,   \tag{CT21}
\]
where the already paid Gaussian envelope constant is
\(K_0=1/\vartheta_0\). The changed experiment retains its own variance
normalizer. CT9 additionally gives \(V_{J+d}/V_J\to1\) uniformly.
There is no use of critical GKS domination at the locally heated edges.

Likewise, the *unweighted* physical FK large-mass event transfers using
the separate unweighted comparison in section 6. If
\(S_{\max}=\sup_D\sum_{x\in D}w_R(x)\), then for each \(0<a<1\),
\[
 \liminf_{R\to\infty}\phi_{J+d}
       (S_{\max}>a\lambda_R/m_R)\ge(1-a)^2/3.             \tag{CT22}
\]
All quantities in its threshold are the established critical ones.
The source-weighted FK law and the unweighted physical FK law have not
been interchanged. As already explained in FM, \(\lambda_R/m_R\)
is not known to be comparable to \(\sqrt{V_J}\).

## 8. Dependency and novelty boundary

The main inputs are own-unit LHC and GLH, read in full, together with
their credited energy-collapse and finite Ising inequalities; the
standard finite random-current expansion and original complete-current
construction; and the same physical current/Bernoulli representation
and FM21--FM22 already independently reviewed in FM. This note is not
a new independent review of those inputs.

At the earlier frozen peer checkpoint, legacy unit 3's
`homogeneous-thermal-window.md` and `native-spectral-rate.md` gave complete
marked **odd-component** TV under homogeneous cooling. Their explicit
scope excludes the even counts and unmarked background loops. The
present local likelihood theorem retains those quantities, permits
signed local heating, and pays the entire source-pair marked experiment.
The different local and homogeneous supports must be kept distinct.
This is a bounded repository comparison, not a literature-wide priority
claim. The publication-stage read-only scope check at main
`ca654c912fd184e6dacb18fa0ef2a2eeaf971501` confirmed these two manuscripts'
explicit odd-component scope (Git blobs `cc442e3ceae0cc216ccecf69fcbf31055afdbd11`
and `28aec37a8ab95ec2fe72e1d2cb3aee3a7d879e6f`). Recent peer commit metadata
was also inspected; this is a bounded scope comparison, not a complete
re-review of later peer proofs or a repository-wide priority certificate.

The new work is the exact complete-law transfer CT5--CT15 with its
source-uniform constants and count cost, the infinite/full-source
identification, and the simultaneous actual physical FK transport and
locally heated FM consequences. It does not pay a homogeneous thermal
window of size \(1/\lambda_R\), an event-conditioned inverse density,
LNR's full deletion loss, a positive Binder floor, the fixed anomalous
normalization, or the complete conformal hierarchy.


## Sources in this continuation

* [LHC, batch 103](https://github.com/TheorySwampland/ising-model/blob/4af10b00ac22092d1e9f75960ca2123916ded156/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-heating-continuation.md): the fixed signed spin likelihood theorem and its declared critical energy-collapse inputs.
* [GLH, batch 104](https://github.com/TheorySwampland/ising-model/blob/80f8b2a6910cee83768b037f71f87714a4e875ee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-local-energy-heating-window.md): the actual growing window and fixed-order parameter costs.
* [FM, batch 104](https://github.com/TheorySwampland/ising-model/blob/80f8b2a6910cee83768b037f71f87714a4e875ee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/physical-fk-source-mass-separation.md): the original critical physical FK and double-current mass estimates used in CT21--CT22.
* [Unit 3.3.6, current/FK completion](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md): F4 and F15--F23, the finite physical augmentation, finite-edge construction and summable marks.

These sources are adopted only at the explicit scope stated above and in
the independent review. Their external and earlier proof dependencies are
retained; this composition supplies no additional review vote for them.
