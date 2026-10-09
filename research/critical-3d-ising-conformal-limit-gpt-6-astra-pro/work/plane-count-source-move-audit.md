# P28 boundary audit: local source movement does not yet pay fine-count entropy

Research date: 2026-10-09 UTC. Unit: Ising 3.3.1. Scratch only.
This is a bounded source-conversion audit for the exact count law
retained in P27 CB. It records one elementary local estimate and the
unpaid step. It does not claim a new estimate of the original
weighted fine-count KL, nor a completion of any O1--O5 obligation.

## 1. The original unresolved quantity

Retain the original critical free cubic model, original opposite
bulk profiles \(u_R,v_R\), fixed plane patch \(L\), the unconditioned
plane count law \(q_k\), and the unrenormalized positive-contact
high-branch submeasure \(\mu_k=\mu_{\rm dense}(k)\). Let \(B\)
range over the compact bins AND the whole overflow bin in CB.
Write \(q_B=\sum_{k\in B}q_k\), \(\mu_B=\sum_{k\in B}\mu_k\).
For \(\mu_B>0\) the within-bin count RN derivative is exactly
\[
 {\mu_k/\mu_B\over q_k/q_B}
 ={\,\ell_{\rm d}(k)\over\ell_{\rm d}(B)},\qquad
 \ell_{\rm d}(k)=\mathbb E_{Q_p}[1_{\rm dense}L_{uv}\mid M=k],
 \quad
 \ell_{\rm d}(B)=\mathbb E_{Q_p}[1_{\rm dense}L_{uv}\mid M\in B].
 \tag{SM1}
\]
Consequently the unpaid term is
\[
 \sum_{B:\mu_B>0}\sum_{k\in B}
 \mu_k\log{\ell_{\rm d}(k)\over\ell_{\rm d}(B)}.
 \tag{SM2}
\]
The same original \(q\) is used in every conditional expectation.
Conditioning is only a way to display an exact RN derivative;
no new reference source experiment is substituted.

## 2. A valid local bound inside the same complete support

Let \(S\) be any finite connected induced graph, let \(a,a'\in S\)
be adjacent along an edge \(e\) of coupling \(J_e>0\), and let
\(b\in S\). Repeated endpoints are allowed. Use the connected
spanning two-current activity \(W_S\) of LM1 and CS5. Then
\[
 t_e W_S(a',b)\leq W_S(a,b)\leq t_e^{-1}W_S(a',b),
       \qquad t_e=\tanh J_e.
 \tag{SM3}
\]

Here is a direct proof which does not assume positivity of the
endpoint matrix. The exact color-count identity is
\[
 W_S(x,y)=2^{1-|S|}
 \sum_{\substack{\partial m=x\triangle y\\
                    \operatorname{supp}m\text{ connects }S}}
                \prod_f{(2J_f)^{m_f}\over m_f!}.
 \tag{SM4}
\]
Fix all edge counts except the count on \(e\). Toggling the required
boundary from \(a\triangle b\) to \(a'\triangle b\) reverses the
parity required on \(e\), because their difference is \(\partial e\).
The same off-edge configurations are therefore admissible for the
two problems, with the opposite parity choice on \(e\).

If the off-edge support is already connected on all vertices of
\(S\), the two possible sums on \(e\) are
\(\cosh(2J_e)\) and \(\sinh(2J_e)\). If the off-edge graph has
exactly two connected components joined by \(e\), its occupation
is required to be positive, and the two sums are
\(\cosh(2J_e)-1\) and \(\sinh(2J_e)\). Isolated vertices are counted
as connected components in this classification. In every other
case no value on \(e\) can make the support connected, so both
contributions vanish. The nonzero ratios in either orientation are
\[
 \tanh(2J_e),\quad\coth(2J_e),\quad
 \tanh J_e,\quad\coth J_e.
 \tag{SM5}
\]
All belong to \([t_e,t_e^{-1}]\). Positive summation proves SM3,
including \(b=a\) or \(b=a'\). No truncation of current counts was
used.

## 3. What SM3 actually pays after count projection

In a finite free outer graph \(H\) retain the complete exterior
weight \(e_H(S)=Z_{H\setminus S}^2/Z_H^2\). Let \(\mathcal A\)
be ANY common family of supports which contain \(a,a',b\);
it may impose a count bin, the dense condition, both, or additional
conditions. Define
\[
 h_k=\sum_{\substack{S\in\mathcal A\\M(S)=k}}
              W_S(a,b)e_H(S),\qquad
 h'_k=\sum_{\substack{S\in\mathcal A\\M(S)=k}}
              W_S(a',b)e_H(S).
 \tag{SM6}
\]
The SAME support family is indispensable. SM3 gives
\[
 t_e h'_k\leq h_k\leq t_e^{-1}h'_k.
 \tag{SM7}
\]
If \(h=\sum_k h_k>0\), then \(h'=\sum_kh'_k>0\), and the normalized
count probabilities \(\alpha_k=h_k/h\), \(\alpha'_k=h'_k/h'\)
satisfy
\[
 t_e^2\leq{\alpha_k\over\alpha'_k}\leq t_e^{-2},
 \qquad
 D(\alpha\Vert\alpha')\leq 2\log\coth J_e .
 \tag{SM8}
\]
Their common support follows from SM7. The physical source-pair
normalizers \(G_H(a,b)\) and \(G_H(a',b)\) cancel when these two
laws are each conditioned on this common family. The exterior
factor has not been omitted or changed.

At fixed \(R,L\), the corresponding common-family original-state
statement follows by applying SM3 to each finite complete support,
using its original exterior weight, and summing nonnegative terms.
One can alternatively pass through fixed finite support families
and then increase them. No entropy limit from growing outer volumes
is required for SM8, since its uniformly bounded RN derivative
already implies the claimed bound directly in the original law.

This is a genuine local source-conversion cost on a common-hit
sector. It is not an estimate of SM2.

## 4. Two exact failures of the attempted composition

First, the complete component of source pair \(a,b\) need not
contain its neighboring proposed source \(a'\). Thus SM6 covers
only the original records satisfying \(a'\in\mathcal C\), whereas
the moved-source law has its own complementary records with
\(a\notin\mathcal C\). These are positive original-law sectors.
Neither their removal nor their conditioning has been paid in SM2.
The dense condition does not imply either common-hit condition.
It is invalid to apply SM8 to the full count laws.

Second, iterating SM3 along a path contained in a support produces
the bound
\[
 \left|\log{W_S(a,b)\over W_S(z,b)}\right|
 \leq\sum_{e\in\gamma}\log\coth J_e ,
 \tag{SM9}
\]
but all vertices of the chosen path must be retained in the same
record. For the original cubic sources, moving a bulk endpoint to
the plane requires at least \(2R\) edges. Moving both opposite
bulk endpoints to plane ports therefore requires at least \(4R\)
elementary endpoint moves, whatever their routes. At fixed critical
coupling the worst-case SM8/SM9 budget consequently has order \(R\),
or worse for an intrinsically long route. This is only the size of
this METHOD'S upper-bound budget, not a lower bound on the true KL.

Moreover HE10 and HE14 give
\[
 \delta_R\geq cR^{-3/2},\qquad
 \log(1/\delta_R)\leq\tfrac32\log R+C.
 \tag{SM10}
\]
Thus this local worst-case budget does not establish the required
sublogarithmic estimate. Choosing a path after seeing the support
also changes the conditional record law; its selection/coverage
cost is not canceled by SM3. No assertion of a uniform short
intrinsic path is available here.

## 5. The alternative port-product step remains unclosed

For a complete support with plane contact use the original
likelihoods \(L_{uv},L_{up},L_{vp}\) of FC11 and set
\[
 c_0={2C_{up}C_{vp}\over C_{uv}V_p},\qquad
 R_{\rm cyc}(S)={V_p\over C_{uv}}
 \left({A_{uv}\over A_p}-{2A_{up}A_{vp}\over A_p^2}\right).
\]
The following split identity is valid in each finite outer graph.
In the original critical law it must instead be used with a finite
complete-support family cutoff \(\chi_N(S)\). For example take all
connected induced \(S\subset[-N,N]^3\); these form a finite family,
and the cutoffs increase to one on every finite complete support.
Define
\(\ell_{{\rm d},N}(k)=
\mathbb E_{Q_p}[1_{\rm dense}\chi_N L_{uv}\mid M=k]\).
Then the two separate terms in the following identity are finite:
\[
 \ell_{{\rm d},N}(k)
   =c_0\,\mathbb E_{Q_p}
        [1_{\rm dense}\chi_N L_{up}L_{vp}\mid M=k]
     +\mathbb E_{Q_p}[1_{\rm dense}\chi_N R_{\rm cyc}\mid M=k].
 \tag{SM11}
\]
No normalized dense reference has entered. An alternative display
of the first term is
\[
 \mathbb E[L_{up}\mid M=k]\,
 \mathbb E[1_{\rm dense}\chi_N L_{vp}\mid M=k]
 +\operatorname{Cov}(L_{up},1_{\rm dense}\chi_N L_{vp}\mid M=k).
 \tag{SM12}
\]
The individual mixed likelihoods have finite conditional first
moments because their total masses under \(Q_p\) are finite, and the
cutoff makes the displayed product moment finite.

There is an additional integrability obstruction to removing this
cutoff. The full conditional product moment
\(\mathbb E[1_{\rm dense}L_{up}L_{vp}\mid M=k]\) is not known finite.
Pointwise \(R_{\rm cyc}^+\leq L_{uv}\), so its positive part is
integrable, but its negative part need not have a proved finite
integral. Splitting the original-state expectation without the
cutoff could therefore produce the undefined expression
\(c_0\cdot\infty+(-\infty)\). In that state one can retain the single
pointwise bracket \(c_0 L_{up}L_{vp}+R_{\rm cyc}=L_{uv}\)
inside the expectation, or take the limit of the PAIRED finite
right sides of SM11: their common value increases to
\(\ell_{\rm d}(k)\). Separate termwise infinite limits are not
licensed.

Neither the needed product integrability nor a useful uniform upper
bound on the covariance in SM12 has been proved. The cyclic
remainder in SM11 also has no general nonpositive sign.
FC's exact tree calculation already shows why multiplying the two
projected mixed-source means is not a legitimate general replacement,
even before addressing cyclic supports. That calculation is a
warning about the operation, not a counterexample in the original
critical model.

To pay SM2 through SM11 one needs new control of the variation of
these fixed-count conditional quantities INSIDE each CB bin,
relative to their bin averages. Mixed-source contact Laplace tails
alone do not supply such a relative comparison. LB's vanishing
low-branch entropy removes a separate family and says nothing about
this variation on its dense complement. CB's actual coarse-bin
lower bound pays only the bin normalizer; it cannot be applied to
each integer atom.

## 6. Fresh reading boundary and next interface

Freshly read for this audit: all of own LM1--LM18 and its source
scope; CS5--CS6 with the exact current color-count derivation;
the relevant C12--C16 normalization/entropy passage. The full FC
proof and C/LB/HE original-law definitions were already read during
P27. P27 CB is the frozen independently reviewed manuscript whose
final SHA256 is
`c81f482c22314b4728070f47b05f03593a5fdf427b6a12c8249fb15e935740de`.
No fresh audit of a primary paper or unrelated peer claim is claimed.

Root read this scratch audit and identified the infinite-state
integrability issue in the initially untruncated version of
SM11--SM12. The cutoff/pairing correction and explicit integrability
boundary above incorporate that mathematical contribution. P27 CB
does not use this split and is unchanged.

The elementary SM3--SM8 derivation is supplied in full here. It is
not used to declare progress on SM2. No new graph family, numerical
fixture, allocation law, or initial-time posterior moment enters.

The next precise interface under investigation is different from
the failed general endpoint-PSD shortcut: for reflection-matched
sources, does the kernel restricted to crossed half-space endpoints,
after conditioning on the COMMON complete-component count or dense
event, have a positive gluing/Gram representation? Ordinary
reflection positivity alone does not license that conditioning.
This audit establishes neither such a representation nor its
failure. The original \(q\), dense submeasure and overflow cost
remain unchanged in that investigation.
