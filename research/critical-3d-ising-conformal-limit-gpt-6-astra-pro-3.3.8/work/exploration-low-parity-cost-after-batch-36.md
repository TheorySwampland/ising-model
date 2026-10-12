# Post-B36 exploration: fresh-cluster products and low-parity cost

Unit Ising 3.3.8. Author: `/root/linear_response`.
Date: 2026-10-12 UTC. This is an author exploration checkpoint,
not a new numbered batch or a complete nonauthor review.
It was formed after the frozen PM36 manuscript and does not
retroactively become a premise of that manuscript or its review.
The original non-Gaussian conformal-limit problem remains open.

## 1. A fresh, unconditioned two-cluster estimate

Let H be any finite graph, with free zero-field ferromagnetic
Ising/FK law, retaining every isolated vertex. For nonnegative
sources w,z, write M_w(C)=sum_{x in C} w_x and
F_H^w(a)=sum_x w_x G_H(a,x). For distinct vertices u,v, define

\[
 \alpha_H^{w,z}(u,v)
 =E_H[M_w(C_u)M_z(C_v);C_u\ne C_v].
\]

Then

\[
 \boxed{\alpha_H^{w,z}(u,v)
       \le F_H^w(u)F_H^z(v).}                 \tag{LC1}
\]

Indeed, condition on each possible exact cluster C_u=C.
On v not in C the remaining edges have the free FK law on
H with all vertices of C and their incident edges removed.
The finite FK weight factors into the connected interior
weight, its forced closed boundary, and this free exterior
weight. Thus the conditional expected z-mass of C_v equals
F_{H\setminus C}^{z1_{C^c}}(v), which is at most F_H^z(v)
by the ordinary ferromagnetic graph comparison. Consequently

\[
 \alpha_H^{w,z}(u,v)
 \le F_H^z(v)\sum_{C:u\in C,v\notin C}
                    P_H(C_u=C)M_w(C)
 \le F_H^z(v)F_H^w(u).
\]

This is the exact-cluster/free-exterior factorization already
used in [FH34](full-fk-cluster-response-batch-34.md), applied
here to a different observable. No conditional posterior
with prewired vertices is being replaced by the unconditioned
H law. If H is obtained by deleting edges from E, then also
F_H^w(a)<=F_E^w(a). Neither this last inequality nor LC1 is
asserted with an arbitrary wired prefix in place of fresh H.

For a locally finite infinite free graph and summable w,z,
first prove LC1 in free boxes with finitely supported sources.
Each product expands as a nonnegative sum over two source
positions of probabilities of finite connection events and
their complements. Under increasing free-box couplings,
the partition of any fixed finite vertex set stabilizes by
finite path witnesses. These probabilities therefore converge.
The total source weight is bounded by ||w||_1||z||_1.
Finite-source truncation and dominated convergence prove LC1
without conditioning on any exact infinite cluster.

## 2. The entire bounded-parity sector of the actual PM mixture

Use exactly the objects of
[PM36](parity-cluster-matching-response-batch-36.md):
H=E\K, finite K, even A, and m_A^H(omega;w) the minimum
source-mass pairing cost of every A-odd H cluster, including
every zero-mass odd cluster. In a configuration choose one
representative a_i in A from each of its A-odd clusters.
Any perfect matching of these cluster representatives uses
only distinct-cluster terms in the nonnegative sum over all
unordered pairs in A. Hence, also when there are no odd clusters,

\[
 m_A^H(\omega;w)
 \le 2\sum_{\{a,b\}\subset A}
      M_w(C_a)M_w(C_b)1_{\{C_a\ne C_b\}}.
\]

LC1 gives the deterministic-A expectation bound

\[
 \boxed{E_Hm_A^H
 \le 2\sum_{\{a,b\}\subset A}F_H^w(a)F_H^w(b)
 \le |A|(|A|-1)F_{*,E}(w)^2,}               \tag{LC2}
\]

where F_{*,E}(w)=sup_a F_E^w(a). The first sum remains
available when a spatially uniform supremum is wasteful.
Representatives are used only for the pointwise comparison;
LC1 is then applied to each deterministic pair a,b in A.
No representative-selection probability is suppressed.

For an integer m>=0 define the actual low-parity cost

\[
 {\cal M}^{\le m}_K(w)
 =\sum_{B\subseteq K:\,|\partial B|\le m}
       q_K(B)E_Hm_{\partial B}^H,
 \qquad
 q_K(B)=\frac{t^{|B|}g_{\partial B}^H}{Z_K}.
\]

The boundary is reduced modulo two. PM's q_K is the actual
vacuum high-temperature marginal and sums to one. LC2 gives

\[
 \boxed{0\le {\cal M}^{\le m}_K(w)
 \le m(m-1)F_{*,E}(w)^2\quad(m\ge1).}       \tag{LC3}
\]

For m=0 the cost is zero. Terms with empty boundary or g_A=0
are zero. The bound is uniform in every finite K and retains
the true normalizer; it does not replace q_K by an unweighted
list of subsets. It covers all two-endpoint terms even when
their defining subsets B have arbitrarily many edges.

Now draw K=K_h using precisely the original source-pair/history
law nu_w of PM, and use its independent vacuum label and fresh
H sample as specified there. Averaging LC3 requires no moment
of |K_h| or |partial B|. For a history-dependent 0<=z_h<=w,
the same statement holds with m_A formed from z_h while the
original nu_w and q_K are unchanged, since F_H^{z_h}<=F_E^w.
All limiting passages follow the fixed-source PM passage;
the cost also lies below PM's integrable complete certificate.

For the exact variance-one Gaussian source of
[PB18](pinned-prefix-budget-batch-18.md), every real N>=4 has
F_{*,E}(w_N)^2<=1/(c_eff N). Therefore

\[
 E_{\nu_N}{\cal M}^{\le m_N}_{K_h}(w_N)
 \le\frac{m_N(m_N-1)}{c_{\rm eff}N}
 \longrightarrow0\quad\hbox{if }m_N=o(\sqrt N).
                                                        \tag{LC4}
\]

If the mean complete PM certificate has a positive liminf,
its cost-weighted sector |partial B|>m_N must supply that
liminf. This is only a necessary condition on that certificate.
There is no positive unweighted probability conclusion for
the large-boundary event: a uniform bound on its individual
costs as N grows has not been proved. In particular LC4 does
not bound the true response R_K or complete loss L_K above.

## 3. A failed shortcut and the remaining question

Pairing the deterministic marks of A before examining their
clusters is not a valid replacement for matching the odd
clusters. For example, let H be the four-vertex path a-c-d-b,
with strictly positive finite couplings and source weights
w_a=w_b=1, w_c=w_d=0. The positive-probability configuration
with just c-d open has two odd clusters {a},{b}, each of
mass one, and one even cluster {c,d} of mass zero, for
A={a,b,c,d}. Its true minimum odd-cluster cost is two.
The deterministic mark pairs (a,c),(b,d) have product cost
zero and so cannot provide an upper bound for that cost.
This is a pointwise counterexample to a proof shortcut,
not a counterexample under the natural history average.

LC2 is quadratic in |A|. No linear-in-|A| bound, no bound
uniform in |A|, and no positive contribution of the required
large-boundary sector has been established here. The possible
collective mechanism must still be analyzed in its actual
joint averaging; merely substituting the full endpoint
means into a lower mass bound is invalid.

## 4. Actual source and formation record

This derivation was formed independently by the named author
after PM main524/formation245 froze. Root received the formulas
and requested an exploration checkpoint rather than a separate
two-endpoint micro-batch; root supplied no LC proof step.
The author then accepted PM's complete review at 15:48:06 UTC,
and HI35's complete review as a limited coauthor at 15:49:30 UTC.
The checkpoint's preceding metadata clock was 15:55:20 UTC.

The adopted own-unit dependencies have these immutable identities:

| File | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| FH34 | 544 / 22559 | 176e5bdc9e65c1779b7d616dbcec8b2765816e9124611e2c3d13340444b5b549 | 7e2857636973a31d2dda42f9385ef59c10450a8f |
| PM36 | 524 / 19878 | 8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389 | 4e3f9737daefded8f2596191bc3c884f931dbda1 |
| PB18 | 746 / 32492 | 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406 | 90601621a72a9435522d2fb255ba101c73c89f33 |

FH and PM were previously fully author-read; the PM review274
was newly fully read for actual acceptance. PB had previously
been fully read, with the recent 410--525 range giving the
adopted all-real-N norm estimate. These are not new reviews
of those predecessors. The source-specific original-history
and infinite-completion inputs remain those bound in PM.

Two own-work keyword searches were navigation, not full reads.
Fresh comparison reads were ER15 LF1--245 (of376, SHA256
eb200da721a319a4195ddd176f72db913e97110b028730d2803de1817f063c3d),
PT16 LF245--360 (of512, SHA256
a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621),
and CM03 LF1--210 (of283, SHA256
0c6aa74384fb7859c5e53fc02f4a771c80dc4df603cf9395a10853ac4522683e).
These ranges respectively concern the failure of a full-endpoint
lower comparison, actual conditional-prefix mass budgets, and
contact mass versus mass-weighted cluster escape. They do not
pay a positive large-parity contribution. This bounded search
does not establish absence of a precedent elsewhere.

The author also newly read peer HV at pin
e2b23524f92a8807ac1993f75d6ca8f174e81fa8, path
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss.md,
returned blob 51bce2bea74aff7f97f0d4ef39ef51636bcf4d54,
actual LF1--118 and323--546 of733, not the whole file.
HV20--26 already give the naive normalization-cancellation
completion: its upper law is (S/V)phi and its gain must lose
Var_phi(S)/V. That cancellation is therefore not a new way
to pay the missing original mean response or matching mass.
It is not an LC1--LC4 mathematical premise.

No mathematical program, enumeration, simulation, CAS or
formal-prover run was made. The small path check above was
done by hand. Python, only through uv run, checked document
identities. The B20 program was not rerun. No frozen predecessor,
other unit, repository root file or remote GitHub state was edited.
This checkpoint still requires complete nonauthor checking
before any later theorem or report adopts it as reviewed.
