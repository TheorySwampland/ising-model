# Fourth occupation moment of the original source-current root component

Ising 3.3.5. Date: 2026-10-12 UTC.
Mathematical author: /root/advance_current_occupation.
New author derivation, to be frozen after complete author rereading and then
submitted to a separate complete nonauthor review. It currently has zero
independent review votes. The fourth-moment bound is not an adopted premise
of the already accepted OC3 package. The original three-dimensional critical
non-Gaussian conformal full scaling-limit problem remains **OPEN**.

## 1. Statement and unchanged finite experiment

Keep a finite loopless zero-field free pair Ising ferromagnet with finite
couplings \(J_e\ge0\), the complete nonnegative source
\(X=\sum_xw_x\sigma_x\), and
\[
 G_{ij}=E_0[\sigma_i\sigma_j],\qquad F=Gw,\qquad
 q_i\ge0,\qquad q_iF_i\le w_i,\qquad D_q=\operatorname{diag}(q_i).
 \tag{OF1}
\]
For every root \(k\) with \(F_k>0\), let \(Q_k\) be the original complete
source-plus-vacuum two-current union root-component law defined below, and
let \(M_C=\sum_{i\in C}q_i\).

The proposed finite theorem is
\[
 \boxed{\quad
 E_{Q_k}M_C^4
 \le188\,\frac{[(GD_q)^4F]_k}{F_k}
 \le188.
 \quad}
 \tag{OF2}
\]
In addition to the already established current identities and covariance
domain comparison, the proof imports the \(k=2\) case of the signed-Ursell
coupling-monotonicity theorem of Camia, Jiang and Newman. That theorem is
stated for the same finite zero-field pair ferromagnets; it is a new external
mathematical input for this package, not an extra restriction on \(w,q\),
the graph, or the component law. No \(k\ge3\) case of that theorem is used.
The same \(k=2\) deletion comparison was already used in HM6 and DC;
this note claims no first adoption of it by this unit.

The constant is independent of graph, degree, couplings, root, source scale
and number of observations. A zero observation rate at the root is allowed.
The unchanged Gaussian-source choice \(q_i=w_i/\lambda_R\) is included
whenever its original adaptation OF1 holds. No source normalization,
variance, or rate is changed.

The derivative lower extraction and the source-side network estimate are
separate. Their explicit coefficients are
\[
 -\Delta^3(H_CL_C)(0)\ge8M_C^4,\qquad
 0\le-\Delta^3 S_k(0)\le1504[(GD_q)^4F]_k.
 \tag{OF3}
\]
The number 1504 comes from 192 networks with one fourth-cumulant factor and
280 networks with two such factors: \(192\cdot2+280\cdot4=1504\).
Every network remains connected between the original root and the full
source. This connectedness is what prevents an unbounded trace factor.

## 2. Original current law, support, and imported identities

For an induced vertex set \(U\), use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\left\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right\},
 \qquad Z_\varnothing=1.
\]
A current \(n:E\to\mathbb N_0\) has weight
\(w_J(n)=\prod_e J_e^{n_e}/n_e!\). Let \(W_{xk}(C)\) be the sum of the
products of the weights of two currents on \(C\), with sources
\((\{x\}\triangle\{k\},\varnothing)\), whose full union is connected on
\(C\) and contains both marked endpoints. If \(x=k\), the parity source
set is empty but the root remains marked; in particular
\(W_{kk}(\{k\})=1\). Define
\[
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 Q_k(C)=\frac{a_C^2}{F_k}\sum_xw_x W_{xk}(C),\qquad
 R_C(h)=
 \frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{a_C}.
 \tag{OF4}
\]
Thus \(Q_k=\sum_{x:G_{xk}>0}(w_xG_{xk}/F_k)Q_{xk}\), with the original
source-plus-vacuum channel \(Q_{xk}\). All nonnegative integer
multiplicities and positive even multiplicities are retained. There is no
odd-support, Bernoulli-cluster, FK-cluster, or vacvac substitution.

A positive-weight component \(C\) stays in the positive-coupling component
of \(k\). This coupling component contains a positive source weight, so
\(F_i>0\) throughout it. Source-free coupling components elsewhere have
zero deletion difference and contribute neither to \(M_C\) nor to the
contractions below. Their rates need not be artificially restricted.
When \(F_k=0\), the normalized channel is not formed and is outside the
statement. When \(F_k>0\) and \(q_k=0\), the proof applies directly:
the root is always the unweighted \(\sigma_k\).

Set \(s_i=\sqrt{q_i}\sigma_i\) and write physical fields as
\(h_i=\sqrt{q_i}z_i\). For a fixed component let
\[
 \phi_C(z)=\log R_C(z),\qquad
 d_{C,i}(z)=E_hs_i-\widetilde E_hs_i,\qquad
 H_C(z)=e^{2\phi_C(z)},\qquad L_C(z)=M_C-\|d_C(z)\|^2.
\]
Deleted spins are extended by zero. Put
\[
 A=\sqrt{D_q}G\sqrt{D_q},\quad
 T_C=\sqrt{D_q}\,\widetilde G^{\Lambda\setminus C}\sqrt{D_q},\quad
 B_C=A-T_C,\quad\Delta=\sum_i\partial_{z_i}^2.
\]
At zero field \(d_C=0\), \(H_C=1\), \(L_C=M_C\);
\(d_C=-\nabla\phi_C\), \(B_C\) is symmetric and entrywise nonnegative,
and \((B_C)_{ii}=q_i\mathbf1_{\{i\in C\}}\).
No positive-semidefinite order for \(B_C\) is asserted.

With
\[
 c_i(z)=\operatorname{Cov}_h(\sigma_k,s_i),\qquad
 r_i(z)=\operatorname{Cov}_h(X,s_i),\qquad S_k(z)=c(z)^{\mathsf T}r(z),
\]
the previously established all-real-field RP8 identity is
\[
 F_k E_{Q_k}[H_C(z)L_C(z)]=S_k(z).
 \tag{OF5}
\]
It is reproduced as OC7 in the separately frozen and reviewed third-moment
main. Here \(F_k,Q_k,q\) remain the original zero-field data during
differentiation. Finitely many sets \(C\) allow differentiation under
the expectation, without any observation-time series.

The other imported current inequality is the zero-field fixed-matching
fourth bound, reproduced as OC9:
\[
 0\le {\cal U}_4(a,b,c,d):=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 \le2G_{ab}G_{cd}.
 \tag{OF6}
\]
It is valid for every chosen matching of the four argument occurrences,
including repeated physical indices. One direct original-current form is
\[
 -\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
 =2G_{ab}E_{Q_{ab}}
   [G_{cd}-\widetilde G^{\Lambda\setminus C}_{cd}],
\]
with zero-correlation channels interpreted by the unnormalized identity.
Positive source linearity extends OF6 when one argument is \(X\).
Covariance domain comparison and OF6 are old inputs; no new proof or
independent vote for their whole predecessor chains is claimed here.

Finally, define the paid chain
\[
 H_{n,k}:=[(GD_q)^nF]_k,\qquad n\ge0.
\]
Since \(GD_qF=G(qF)\le Gw=F\), positivity gives
\[
 0\le H_{n,k}\le F_k\quad(n\ge0).
 \tag{OF7}
\]
This argument needs neither a division by a root rate nor a global
operator bound on irrelevant source-free blocks.

## 3. The exact additional input and repeated-spin reduction

The external input is Theorem 1, \(k=2\), of F. Camia, J. Jiang and
C. M. Newman, *Monotonicity of Ursell functions in the Ising model*,
[arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2).
It says that the negative fourth cumulant increases with each
ferromagnetic pair coupling, including repeated spin arguments.
The author's precise paper reading is recorded in the source manifest;
the complete combinatorial proof is not claimed to have been reverified.

For the weighted arguments \(s_i\), this and the old fourth sign imply
\[
 D_C^{(4)}:=-\kappa_4^\Lambda+
                  \widetilde\kappa_4^{\Lambda\setminus C}\ge0
 \quad\hbox{entrywise}.
 \tag{OF8}
\]
If all pins survive, decrease every coupling touching \(C\) to zero.
The surviving marginal is the induced complement model; integrate the
coupling monotonicity. If any pin is deleted, the extended complement
cumulant is zero and the old fourth sign applies. This reasoning does not
use an assertion that all repeated-spin cumulants vanish at zero coupling.

Here is the exact classical repeated-spin identity in the needed notation,
with a direct finite derivation. Write
\({\cal U}_{2a}=(-1)^{a-1}\kappa_{2a}\), and let \(s_t\) be one weighted
spin. For \(r\ge2\),
\[
 {\cal U}_{2r}(Y_1,\ldots,Y_{2r-2},s_t,s_t)
 =
 \sum_{\substack{I\subseteq\{1,\ldots,2r-2\}\\ |I|\ {\rm odd}}}
 {\cal U}_{|I|+1}(Y_I,s_t)
 {\cal U}_{2r-1-|I|}(Y_{I^c},s_t).
 \tag{OF9}
\]
The \(Y\)'s are labelled argument occurrences and may include the unweighted
root, a positive linear source, or repeated physical spins.
The identity itself is not an all-order sign assumption.

To derive it, use \(s_t^2=q_t\) to write
\[
 \partial_t^2\log Z=q_t-(\partial_t\log Z)^2.
\]
Apply the \(2r-2\) other labelled derivatives at zero field. The constant
term disappears because \(r\ge2\), and spin-flip symmetry leaves only odd
cardinalities \(I\). The sign from the two even cumulants and the leading
minus sign is exactly the sign in OF9. This also covers \(q_t=0\).
The unweighted identity is obtained by setting the corresponding spin
weight to 1. Repeated-spin reduction is classical; the connected-network
use below is the contribution of this note.

For \(r=2\), OF9 says
\({\cal U}_4(Y_1,Y_2,s_t,s_t)
=2\operatorname{Cov}(Y_1,s_t)\operatorname{Cov}(Y_2,s_t)\).
Thus the repeated-spin cases of OF8 also follow directly from covariance
comparison. Only its four-distinct-spin case needs the additional
coupling-monotonicity input.

In particular, every sixth cumulant with a repeated spin is a sum of eight
products of a covariance and a negative fourth cumulant. Both factors
are nonnegative and increase from the induced complement to the full
model by covariance comparison and OF8. Therefore
\[
 D_C^{(6)}:=\kappa_6^\Lambda-
                  \widetilde\kappa_6^{\Lambda\setminus C}\ge0
 \quad\hbox{whenever its six occurrences contain a repeated spin}.
 \tag{OF10}
\]
If a pin is deleted, the same identity gives nonnegativity of the full
sixth cumulant and the complement is zero. OF10 is derived from \(k=2\);
it does not import the \(k=3\) case of the external theorem.

## 4. Componentwise extraction of the fourth mass

At zero field the derivative tensors satisfy
\[
 \phi^{(2)}=-B,\quad \phi^{(4)}=D^{(4)},\quad
 \phi^{(6)}=-D^{(6)},\qquad
 d^{(1)}=B,\quad d^{(3)}=-D^{(4)},\quad d^{(5)}=D^{(6)}.
 \tag{OF11}
\]
All odd derivatives of \(\phi\), and all even derivatives of \(d\), vanish.

Take six labelled derivative occurrences
\[
 (i_1,i_2,j_1,j_2,\ell_1,\ell_2),\quad
 i_1=i_2=i,\ j_1=j_2=j,\ \ell_1=\ell_2=\ell
\]
as physical labels. The six occurrences remain distinct for Leibniz
counting, even when some or all of \(i,j,\ell\) coincide physically.

In an even derivative \(H^{(2a)}\), the exponential partition formula
uses products of \(2\phi^{(2r)}\) whose total half-order is \(a\).
Every nonzero term has sign \((-1)^a\).
A sixth \(\phi\)-block, if present, receives all six derivative slots,
so OF10 applies. A fourth block is covered by OF8.

For \(L=M-\sum_ud_u^2\), each nonzero derivative of order \(2b>0\)
splits into two odd \(d\)-derivatives. If their orders are \(2a-1\)
and \(2c-1\), then \(a+c=b+1\), and the sign including the initial minus
is \((-1)^b\). At order six the only possibilities are \(1+5,5+1,3+3\).
Each fifth \(d_u\)-derivative takes five of the six slots plus \(u\);
five slots from only three derivative labels always contain a repeated
label. Its \(D^{(6)}\) thus falls within OF10. The third derivatives are
covered by OF8. All scalar factors left after these signs are nonnegative.

Consequently every nonzero labelled Leibniz term in
\(-\partial_i^2\partial_j^2\partial_\ell^2(HL)(0)\) is nonnegative.
Retain \(L(0)=M\) and only the exponential partition with the three
designated blocks \(\{i_1,i_2\},\{j_1,j_2\},\{\ell_1,\ell_2\}\).
Its contribution is \(8M B_{ii}B_{jj}B_{\ell\ell}\), so
\[
 -\partial_i^2\partial_j^2\partial_\ell^2(HL)(0)
 \ge8M B_{ii}B_{jj}B_{\ell\ell}.
\]
Sum \(i,j,\ell\), using \(\sum_iB_{ii}=M\), to obtain
\[
 -\Delta^3(H_CL_C)(0)\ge8M_C^4.
 \tag{OF12}
\]
No tensor coordinate concavity, current FKG/BK, or PSD deletion comparison
has entered this argument.

## 5. A connected fourth-cumulant network lemma

Consider a connected bipartite incidence multigraph with two distinguished
variable vertices: the root \(\sigma_k\) and the full source \(X\), each
of degree one. Every internal variable vertex has degree two and its own
formal summation label. A physical value \(v\) assigned to it is summed
with weight \(q_v\). Factor vertices have degree two or four and represent,
respectively, a covariance or \({\cal U}_4=-\kappa_4\). Argument occurrences
are the incident half-edges. If there are \(n\) internal variable vertices
and \(r\) fourth factors, its nonnegative contraction \({\cal N}_k\) obeys
\[
 {\cal N}_k\le2^r H_{n,k}.
 \tag{OF13}
\]

Indeed, the root and source are the only odd-degree vertices. A finite
connected multigraph with exactly these two odd vertices has an Euler
trail between them. At each factor vertex pair the entering half-edge
of each visit with its exiting half-edge. For a fourth factor this gives
one particular perfect matching of its four occurrences. Apply OF6 for
that matching; degree-two factors are unchanged. Each fourth factor costs
2. Following the paired edges follows the entire chosen Euler trail.

Every internal variable has degree two, so the resulting paired graph is
one chain through each formal internal variable exactly once, with no
detached cycle. Its contraction is exactly
\[
 \sum_{v_1,\ldots,v_n}q_{v_1}\cdots q_{v_n}
 G_{kv_1}G_{v_1v_2}\cdots G_{v_{n-1}v_n}F_{v_n}
 =H_{n,k},
\]
with \(H_{0,k}=F_k\) for a chain with no internal variables.
Source linearity preserves \(X\) at the one final endpoint throughout.

The Euler trail and matchings are selected from the formal graph before
assigning physical values. Thus physically coincident labels, including
a repeated endpoint, cause no exclusion or relabeling of the experiment.
Zero entries and zero rates are harmless. Choosing unrelated matchings
factor by factor could leave detached cycles; the Euler construction is
essential to the stated payment.

## 6. Exact source reduction and the coefficient 1504

For this calculation it is convenient to use physical derivatives:
\(\Delta=\sum_iq_i\partial_{h_i}^2\) and
\[
 S_k(h)=\sum_mq_m\operatorname{Cov}_h(\sigma_k,\sigma_m)
                         \operatorname{Cov}_h(X,\sigma_m).
\]
After three Laplacians the four formal internal variables are
\(m,i,j,\ell\), each carrying one \(q\). Label the six derivative slots
\(i_1,i_2,j_1,j_2,\ell_1,\ell_2\). A surviving Leibniz term puts an even
number of slots into each covariance. Its two cumulant block sizes are
\[
 (2,8),\ (4,6),\ (6,4),\ (8,2).
\]
There are two pure terms and \(15+15=30\) mixed terms, for 32 in all.
The product of their signed even cumulants has exactly the sign removed
by the leading minus in \(-\Delta^3S_k\). The original incidence graph
is connected because the two factors share \(m\).

Each size-six block initially receives four derivative occurrences from
only \(i,j,\ell\), hence has a repeated formal label. Applying OF9 gives
eight positive products \({\cal U}_2{\cal U}_4\).
For a size-eight block, first split at one of its three designated
derivative pairs. Its remaining six occurrences consist of the two
original endpoints and two derivative pairs. OF9 has 12 splits of sizes
\(2+6\) or \(6+2\), and 20 splits of sizes \(4+4\).
A size-six child in one of the former splits receives five of those
remaining six occurrences plus the splitting label. Those five cannot
omit a member of both remaining pairs, so a repeated formal label is
still present. It reduces into eight \({\cal U}_2{\cal U}_4\) terms.

At each split, the two removed occurrences of the chosen repeated label
are replaced by one occurrence in each child factor. This preserves every
argument occurrence and every rate, and joins the two new factors through
that internal variable. A connected parent graph therefore remains
connected. Choosing a designated formal repeated pair never depends on
the later physical values. No irreducible sixth or eighth block remains.

The full labelled count is now explicit:

| Initial group | Initial multiplicity | Reduced networks per initial term | Total fourth-factor counts |
|---|---:|---|---|
| Pure \(2+8\) or \(8+2\) | 2 | \(12\cdot8=96\) with one fourth factor; \(20\) with two | 192 with one; 40 with two |
| Mixed \(4+6\) or \(6+4\) | 30 | \(8\) with two fourth factors | 240 with two |

There are 472 reduced positive networks: 192 with one fourth factor and
280 with two. All have exactly the same four internal rate labels and
the original unweighted root and complete source endpoints. OF13 gives
\[
 0\le-\Delta^3S_k(0)
 \le(192\cdot2+280\cdot4)H_{4,k}
 =1504H_{4,k}.
 \tag{OF14}
\]
In particular, no sum such as \(\operatorname{tr}(A^r)\), no source
norm, and no observation count has been introduced.

An independent hand check of this integer is obtained by assigning all
argument occurrences to one unbiased spin, with its source and rate both
1. Each \({\cal U}_2\) is 1 and each \({\cal U}_4\) is 2. The exact
reductions must therefore sum to
\[
 -\left.\frac{d^6}{dh^6}\operatorname{sech}^4h\right|_{h=0}=1504.
\]
With \(u(h)=\operatorname{sech}^2h\), the values
\(u(0)=1,u''(0)=-2,u^{(4)}(0)=16,u^{(6)}(0)=-272\) give
\((u^2)^{(6)}(0)=2(-272)+30(-2)(16)=-1504\).
This is a coefficient check, not a stochastic comparison to one spin.
No symbolic program or graph enumeration was used.

## 7. Combination and finite consequences

Differentiate OF5 three times with the negative Laplacian and use OF12,
OF14 and OF7:
\[
 8F_kE_{Q_k}M_C^4
 \le F_kE_{Q_k}[-\Delta^3(H_CL_C)(0)]
 =-\Delta^3S_k(0)
 \le1504H_{4,k}\le1504F_k.
 \tag{OF15}
\]
Division only by \(F_k>0\) gives OF2, including zero-rate roots.
This completes the author derivation of the proposed fourth-moment
theorem relative to the explicitly stated external \(k=2\) input.

If accepted after its own complete independent review, it supplies for
\(L>0\) and \(0<p<4\)
\[
 Q_k(M_C\ge L)\le188L^{-4},\qquad
 E_{Q_k}[M_C^p\mathbf1_{\{M_C>L\}}]\le188L^{p-4}.
 \tag{OF16}
\]
In particular, \(E[M_C^3\mathbf1_{\{M_C>L\}}]\le188/L\) would add uniform
integrability of the cubic mass, which the accepted bare cubic bound 10
alone does not give. It does not imply fourth-mass uniform integrability.

The peer 3.3.9 WPT exact original finite-path family, already personally
read from its pinned main/review/acceptance, has fourth moment tending to
\(4!=24\). That is a necessary lower bound on any uniform fourth-moment
constant in this full finite class. The path result is used only for
scope and priority, not in OF12–OF15. No optimality of 188 is asserted.

## 8. Precise next obstruction and unchanged OPEN targets

At the next derivative order, the source split \(6+6\) can put one
occurrence of each of four derivative labels into each factor. The result
contains the product
\[
 {\cal U}_6(\sigma_k,\sigma_m,\sigma_i,\sigma_j,\sigma_\ell,\sigma_t)\,
 {\cal U}_6(X,\sigma_m,\sigma_i,\sigma_j,\sigma_\ell,\sigma_t),
 \tag{OF17}
\]
summed with \(q_mq_iq_jq_\ell q_t\). Each block can have six distinct
formal labels. OF9 then gives no split, and OF13 is a lemma for factors
of degree at most four. OF17 is an explicit further contraction to pay,
not a term bounded by the present argument.

An unrestricted chosen-matching replacement for sixth cumulants is false.
For two spins with \(G_{ab}=u\in(0,1)\), direct differentiation of
\[
 \log\{\cosh h_a\cosh h_b(1+u\tanh h_a\tanh h_b)\}
\]
gives
\[
 \kappa_6(\sigma_a,\sigma_a,\sigma_a,
                 \sigma_b,\sigma_b,\sigma_b)=4u+12u^3.
 \tag{OF18}
\]
Indeed the coefficient of \(h_a^3h_b^3\) in the displayed logarithm is
\(u/9+u^3/3\); multiplication by \((3!)^2=36\) gives OF18.
The matching pairing each \(a\) occurrence to a \(b\) occurrence produces
\(u^3\); no universal finite multiplier of \(u^3\) bounds OF18 as \(u\)
goes to zero. Thus one cannot silently extend OF13 by allowing arbitrary
even cumulant factors. This does not disprove a different joint network
estimate for OF17, nor the desired small positive exponential bound.

No recursion with factorial moment growth or fixed positive exponential
parameter is proved here. The WPT path obstruction at \(\lambda\ge1\)
remains, and the general \(0<\lambda<1\) exponential upper budget is
**OPEN**. Bare original \(Q_k\) moments do not themselves pay the original
positive-time Gram posterior, inverse Gram factor, shared output density
quotient, or moving Hessian/score contraction. The complete original
three-dimensional conformal full scaling-limit goal remains **OPEN**.

## 9. Formation, verification and review boundary

This separate note develops the earlier unreviewed fourth-moment idea,
including a now explicit 192/280 labelled-network count. It does not edit,
reopen, or enlarge the accepted OC3 package. Its proof formation is by
/root/advance_current_occupation. Root requested a separate full package
and proper review; no root mathematical contribution to this fourth proof
is claimed. The root's later cubic-fee conjectures are not premises here.

Targeted local searches before this package found earlier fourth moments
of spin directions or observation variables, but no earlier uniform fourth
mass bound under the original \(Q_k\) in the searched unit work files.
This is a limited local scope check, not an exhaustive literature-priority
claim. HM/DC first- and second-mass fees under the Gram law, and the peer
WPT path moments, keep their previous scope and priority.

The source manifest records exact predecessor and peer identities,
actual personal reading, the external theorem's limited use and reading
scope, and the distinction between analytic proof and diagnostics.
All displayed coefficient checks and OF18 are hand analytic calculations.
No mathematical code, enumeration, simulation, received program, or old
test has been executed for this package. Administrative Python uses uv.

Only new files in occupation_research are written. Existing frozen
mathematical objects, their reviews and acceptances, repository files,
other units and peer caches remain read-only. There are no GitHub writes
or forum publications. Author reading and checking contribute zero
independent mathematical votes. Complete author rereading and byte binding
must precede the requested new complete nonauthor review.
