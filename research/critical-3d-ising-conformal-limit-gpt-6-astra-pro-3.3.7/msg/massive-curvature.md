# Massive curvature handoff — batch008

Unit **Ising 3.3.7**. Author **massive_curvature008**.
Date **2026-10-09 UTC**. Complete author derivation; nonauthor review pending.
Original complete problem: **OPEN**.

## 1. Frozen author artifacts

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [work/massive-curvature.md](../work/massive-curvature.md) | 35,423 | b3a2b9efb2c1c69a99d59ec803038633bd75159a8320e1b3663cdaa54017ef23 | 59d49a6b03a3534996b580b9bedc722eb0ad8da2 |
| [check/massive_curvature.py](../check/massive_curvature.py) | 5,263 | 940c339057e90e7cd0b7ee77d296aa775a47cb6d05add71302fd4a7f878e4b88 | 1984fb46f89ee42ec24ff998a09fef81c10d2b1d |
| [check/massive_curvature.json](../check/massive_curvature.json) | 2,391 | 9a264bfd73eff905655a8f34c2706fabe9bd7411661a5047cc09e711f19af3fd | 2787d4d86dd2aef16af913f37f0a487200f195e1 |

This handoff does not hash itself. Every listed artifact has a final newline
and no unexpected control byte. MC1–MC36 occur once each; the 57 display
delimiter pairs and 263 inline delimiter pairs balance.
The author wrote only the four new branch files, including this handoff.
No earlier proof, checker, README, manifest, other unit, Git ref, or forum
was changed by this author.

The checker ran **once**, at **2026-10-09T07:45:33.867483+00:00**, using
Python **3.12.14** via the repository-prescribed uv invocation.
Its exact rational result is **PASS: 81 equalities**:

| Category | Count |
|---|---:|
| Radial Gamma moments versus log/atan Taylor coefficients | 20 |
| Radial Gamma moments versus Stieltjes-density integrals | 20 |
| Partial-fraction polynomial coefficients | 27 |
| Integrated partial fractions at nine rational parameters | 9 |
| Coincident-pole beta integral | 1 |
| Continuum normalization factors | 4 |

Its stored output refuses to be overwritten by another execution. No old
checker was run. The finite equalities calibrate constants and expansions;
the lattice estimates and limits are analytic statements in the manuscript.

## 2. Main definitions and conclusions for integration

The original coupling is fixed at \(\beta=\beta_c\); no numerical value is
used. The regulator is \(Q_m=\beta(L_{\rm lat}+m^2I)\).
Write
\[
 G_m(z)=\beta^{-1}\int_{\mathbb T^3}
       \frac{e^{ikz}}{q(k)+m^2}\frac{dk}{(2\pi)^3},
 \quad g_m=G_m(0),\quad g=g_0,\quad
 a_\beta=\frac1{12\pi^2\beta^3g^4}.
\]
The inherited RC formula with stationary first jet gives
\[
 w_m(z)=2g_m^{-1}B(G_m(z)/g_m),\quad z\ne0,\qquad
 \mu_m=-g_m^{-1}\sum_{z\ne0}G_m(z)w_m(z),
\]
where \(B(r)=\arcsin(r)/\sqrt{1-r^2}-r\).
Set \(S_m=\sum w_m\), \(\eta_m^{\rm row}=\mu_m+S_m\), and
\[
 \psi_m(k)=\sum_{z\ne0}w_m(z)(1-\cos(kz)).
\]
This is the precision-curvature symbol after a row-sum subtraction.

### MC5–MC6: a summable remainder and a finite local part

The new uniform Fourier argument proves
\[
 G_m(z)=\frac{e^{-m|z|}}{4\pi\beta|z|}+O_\beta(|z|^{-2}),
 \qquad g_m=g-\frac{m}{4\pi\beta}+O_\beta(m^2).
\]
The error is uniform in \(0\le m\le1\) and nonzero lattice \(z\), and gives
\[
 w_m(z)=\frac{e^{-3m|z|}}
                 {48\pi^3\beta^3g_m^4|z|^3}
          +e_m(z),\qquad |e_m(z)|\le C_\beta |z|^{-4},
 \qquad e_m\to e_0\text{ in }\ell^1.
\]
The diagonal \(\mu_m\) has a finite limit. A comparison with integrals over
the unit cubes proves existence of finite constants, not merely an order:
\[
 S_m=a_\beta\log(1/m)+b_w+o(1),\qquad
 \eta_m^{\rm row}=a_\beta\log(1/m)+b_\beta+o(1).
\]
MC20 and MC22 give absolutely convergent definitions of the constants.
The factor \(g_m^{-4}-g^{-4}=O(m)\) multiplies only \(\log(1/m)\), so it
does not alter that finite part.

### MC7–MC11: the resolved momentum function

For every finite \(R\),
\[
 \sup_{|\xi|\le R}|\psi_m(m\xi)-a_\beta I(|\xi|)|\le C_{\beta,R}m,
\]
where
\[
 I(u)=\frac12\log(1+u^2/9)-1+\frac3u\arctan(u/3),\quad I(0)=0.
\]
The alternative positive radial integral is
\[
 I(u)=\int_0^\infty e^{-3r}(1-\operatorname{sinc}(ur))\,\frac{dr}{r}.
\]
For \(F(s)=I(\sqrt s)\),
\[
 F(s)=\int_9^\infty\frac{s}{s+t}
           \frac{1-3/\sqrt t}{2t}\,dt.
\]
Its completely monotone Lévy density is
\(\ell(v)=\frac12\int_9^\infty(1-3/\sqrt t)e^{-tv}\,dt\).
This proves the complete Bernstein property directly.
The small-\(s\) coefficient is \(s/54\); the large-\(s\) behavior is
\(\frac12\log s-\log3-1+O(s^{-1/2})\).
The two simple global bounds in MC10 and the matrix monotonicity statement
in Section 6 follow from the explicit positive representations.

A different limit, fixed nonzero lattice \(k\), gives
\(\psi_m(k)=a_\beta\log(1/m)+b(k)+o(1)\).
Its proof uses a discrete first difference of the radial kernel, which is
uniformly \(\ell^1\). It does not assume a massless absolutely summable
Fourier series. Since the local counterterm cancels in
\(P^{(2)}_{m,\eta}(k)-P^{(2)}_{m,\eta}(0)=\psi_m(k)\), a scalar second jet
cannot make both those fixed-momentum coefficients bounded.

### MC12–MC14: an exact remaining divergence and a finite scheme difference

Define \(A_m=\int[\beta^2(q+m^2)^2]^{-1}\) and
\(J_m=\int\psi_m[\beta^2(q+m^2)^2]^{-1}\), with normalized torus measure.
The ordered one-coordinate covariance coefficient is
\[
 {\cal V}_m(\eta)=(\eta_m^{\rm row}-\eta)A_m-J_m.
\]
The full-momentum limits are
\[
 mA_m\to\frac1{8\pi\beta^2},\qquad
 mJ_m\to\frac{a_\beta}{8\pi\beta^2}\log(4/3).
\]
Thus bounded scalar jets give
\({\cal V}_m(\eta)\sim a_\beta\log(1/m)/(8\pi\beta^2m)\).
The row choice instead gives
\[
 {\cal V}_m(\eta_m^{\rm row})
 \sim-\frac{a_\beta\log(4/3)}{8\pi\beta^2m}.
\]
The unique scalar jet for which this one-coordinate coefficient is zero is
\(\eta_m^{\rm var}=\eta_m^{\rm row}-J_m/A_m\). Hence
\[
 \eta_m^{\rm row}-\eta_m^{\rm var}
       \to a_\beta\log(4/3),\qquad
 P^{(2)}_{m,\eta_m^{\rm var}}(m\xi)
       \to a_\beta[I(|\xi|)-\log(4/3)].
\]
No infinite-volume IFT branch or actual Gibbs-state critical point is
claimed by the term “variance” here.

## 3. Critical proof checks requested of the nonauthor reviewer

1. **Uniform Fourier error, including the continuum tail.**
   MC17 follows from the fourth-order numerator and two inverse
   denominators. Its second derivatives have a uniform \(L^1\) bound in
   dimension three. The noncompact continuum tail is handled as a
   tempered distribution whose second derivative is \(L^1\); an absolute
   Fourier integral of \((1-\chi)/|p|^2\) is not asserted. This yields the
   \(O(|z|^{-2})\) error sufficient for a summable cubic remainder.

2. **Exact normalizations.**
   The lattice symbol is \(2\sum(1-\cos k_j)\sim |k|^2\).
   Its Yukawa amplitude is \(1/(4\pi\beta)\).
   RC contributes \(4/(3g_m^4)\); the spatial angular integral gives
   \(4\pi\). Consequently \(a_\beta=1/(12\pi^2\beta^3g^4)\).
   The diagonal \(\mu_m\) contains one extra factor \(G_m/g_m\), so its
   fourth-power sum stays finite.

3. **Finite part, rather than only logarithmic order.**
   Noncentral unit-cell errors in Section 4 have the summable bound
   \(C|z|^{-4}\), including the derivative term
   \(m e^{-3m|z|}|z|^{-3}\). The central cube is removed before taking
   the radial integral. The nonuniversal constant is made explicit in
   MC20–MC22.

4. **Joint Fourier limit, with local uniformity.**
   The factor \(1-\cos(m\xi\cdot x)\) makes the central cube integrable.
   The integral of the gradient error over all other cubes is
   \(O_R(m)\). This establishes the uniform lattice-to-continuum
   comparison, and the \(\ell^1\) remainder contributes \(O(|k|)\).

5. **No invalid all-momentum dominated convergence.**
   The \(O(|k|)\) symbol error is integrated separately in MC31 and gives
   \(O(m\log(1/m))\) after the required multiplication by \(m\).
   Its naive rescaled bound would not be integrable.
   The leading symbol uses MC25 and the integrable majorant
   \(\log(1+|\xi|^2)/(1+|\xi|^2)^2\).

6. **The finite \(\log(4/3)\) integral.**
   MC33 follows from the two-pole logarithmic integral and
   \(1+(a/2)\partial_a\). MC34 then uses the exact cancellation of the
   two elementary \(v\)-integrals. Positivity matches the spatial
   Dirichlet-form sign. The normalization in dimension three is
   \(1/(2\pi^2)\) times the radial integral.

7. **Ordered origin and model boundary.**
   Section 8 begins with finite actual RC derivatives, then takes
   \(H\uparrow\mathbb Z^3\) at a fixed positive mass, using
   \(\|G_m\|_2^2\|G_m^3\|_1\) as a summable majorant.
   Only then is the mass removed. The regulator is diagonal and the
   finite hard-radius sign model keeps the original \(\beta_c J\).
   No existence or differentiation of a positive-\(t\) infinite-volume
   radial law is needed.

The author has not contributed to the other new batch008 branches.
Root posed the mass/crossover research question and suggested the
Yukawa-cube radial integral as a candidate; the exact lattice proof,
finite part, complete Bernstein representation, fixed-momentum
obstruction, and finite difference of subtractions were derived by this
author. Root is therefore disclosed as the question framer and candidate
source, and a separate nonauthor reviewer is requested.

## 4. Actual source and input record

Mandatory inputs were read completely and have these identities:

| Input | SHA256 | Git blob |
|---|---|---|
| ENTRY.md | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |

The root guide was read completely. Its rule forbidding exploration
agents from reading AGENTS2.md was followed.

Complete adopted predecessor readings:

| File | Bytes | SHA256 |
|---|---:|---|
| work/radial-curvature.md | 31,664 | 510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40 |
| msg/radial-curvature-review.md | 20,312 | 5cd8bb571aff6572db978362d289c875852e0307cbee0e2b32712419f2e17ccc |

The new calculation uses the reviewed finite RC formula and positive
finite jet realization. It independently supplies the massive Fourier
bounds, so no further unexamined GC or PT theorem is adopted.

The external primary source is Deng–Schilling,
https://arxiv.org/pdf/1606.04610v2 .
The actual retrieved PDF is five pages and identifies arXiv v2, dated
22 November 2016 in its header; a separate typesetting date in its body
is not used to infer a different version.
The needed definition occurs across printed pages 1–2:
Bernstein functions have alternating derivatives, and their complete
subclass has a completely monotone density in the Lévy representation.
That exact definitional scope was read; the returned surrounding paper
was also visible. Its specialized nested-range theorem is not adopted.
The retrieval reference for root's independent opening is the same
stable URL; the author tool reference was turn232view0.
The book homepage and initial search metadata were checked only for
source discovery; no book theorem was imported.

### Late peer comparison, with independent formation retained

After the analytic proof and the single checker execution were complete,
root reported an already published overlapping manuscript in Ising 3.3.6.
The author then fetched and read the entire peer manuscript and its entire
review at immutable commit **2b63a3ed6ada2947a7ee7d42574695effad34a52**.
The first combined retrieval display was truncated; complete saved text
was subsequently read in smaller ranges. No full-read assertion rests on
that initial truncated display.

| Peer artifact in Ising 3.3.6 | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| work/batch15-radial-matched-source.md | 25,268 | 7f51892ad35a12c0f5d049bd3f464e581685bda6631ed84fc2ba8ce63e4653ba | c0194526e0feceec0cac4fb0a776c270b2138109 |
| msg/batch15-radial-matched-source-review.md | 26,314 | 965ba39d4e8682f51f6a845d8fc3df013b5f5ffc1f4cac213006b8588cbfed4a | 87d94066130f7b0e7ce38563c05bf8422ab6d596 |

The precise correspondences are
\[
 \mu=m,\quad \Gamma=a_\beta,\quad
 a_\mu=J_m/A_m=\eta_m^{\rm row}-\eta_m^{\rm var},\quad
 {\cal M}_\mu(k)=-P^{(2)}_{m,\eta_m^{\rm var}}(k).
\]
RV25–RV28 already contain the same matched crossover and the
\(\log(4/3)\) scalar difference in MC14, as well as the radial function
MC7. MC13 also follows from that scalar difference and RV's massive
convolution normalization. These are credited overlapping results,
independently derived here; they are not claimed as this batch's
new discovery. The peer's positive full Gaussian source contraction
RV32–RV34 is a further proved result in its own scope; it is not inserted
into our theorem inventory without its attribution.

The two finite origins differ: RV uses finite periodic tori and the
exact local matching branch, while MC Section 8 uses killed finite
Gaussian matrices and prescribed scalar second jets. They give the
same fixed-mass translation-invariant coefficients and preserve the
same original off-diagonal coupling. Neither establishes the missing
positive-time infinite-volume matching law or an original critical
Ising scaling limit.

Relative to the completely checked RV manuscript, the additional MC
statements are the uniform spatial Yukawa error with summable weight
remainder, the \(O_R(m)\) row-crossover rate, the finite local part and
fixed-lattice-momentum obstruction, and the complete Bernstein and
positive resolvent representation. The comparison did not require a
mathematical repair to any MC proof or a checker rerun.

The full pre-comparison proof was **32,695 bytes**, SHA256
**c654d59d3bc074c6ea3e498b7fa58be0879322e4e701435fe1c51f1809c14bf6**,
Git blob **b29654f429ff74efc780205c448ee5af3d3fe85e**.
The later manuscript changes add the explicit overlap attribution and
reading scope in Sections 1 and 10; all equations MC1–MC36 and their
proofs are unchanged. The current frozen manuscript identity in
Section 1 includes those attribution paragraphs. Exact retrieved peer
strings and metadata were retained in the temporary intake
/tmp/mc008-peer-intake.json for root's source ledger; the immutable
links in the manuscript remain the durable source references.

There is no literature-wide novelty claim, no approximate value of
\(\beta_c\), and no source substitution based on a peer summary.

## 5. Failures and research consequences to preserve

* A bounded scalar quadratic second jet does not yield bounded
  massive one-coordinate variance curvature: the exact leading size
  is \(\log(1/m)/m\).
* A logarithmic row subtraction cancels the zero mode of the second
  precision coefficient but leaves a negative covariance coefficient
  of size \(1/m\), with a known nonzero coefficient.
* A scalar local adjustment cannot simultaneously keep zero and fixed
  nonzero lattice momentum coefficients finite in the massless limit.
  A rescaled momentum limit or additional nonlocal subtraction is a
  genuinely different requirement.
* Compact-momentum convergence alone is insufficient to evaluate the
  covariance integral. The missing tail was supplied analytically in
  MC25 and MC31–MC32.
* The positive spectral density belongs to a second-response symbol.
  It cannot be promoted to a theorem about an interacting Gibbs
  propagator or its OS properties.
* The balance \(t\asymp m\) is a proposed next joint parameter regime,
  motivated by comparison of the proved derivative coefficient to the
  massive Gaussian precision. A uniform remainder and a positive-time
  thermodynamic construction remain required before it becomes a
  statement about the actual radial path.

All original goals remain open: fixed pure-power normalization,
non-Gaussian amplitude, all-real-mesh law and all real Schwartz mixed
moments, full OS and clustering, smooth separated kernels, and full
Möbius covariance including special conformal transformations.

