# All occupation moments of the original source-current component

Ising 3.3.5. Date: 2026-10-12 UTC.
Authors of this new contraction and occupation argument:
`/root/advance_current_occupation` and `/root`.

**Author candidate; zero independent mathematical votes.**
The accepted OC3 objects and the separately frozen and reviewed OC4 package are unchanged.
No conclusion here is inserted into either package. The original
three-dimensional critical non-Gaussian conformal full scaling-limit goal
remains **OPEN**.

## 1. Finite statement, and the exact strength of the conclusion

Let a finite loopless zero-field free pair Ising ferromagnet have finite
couplings \(J_e\ge0\). Keep the complete original source and rates
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 q_i\ge0,\quad q_iF_i\le w_i,\quad D_q=\operatorname{diag}(q_i).
 \tag{OM1}
\]
For \(F_k>0\), let \(Q_k\) be the original complete
source-plus-vacuum two-current union root-component law in Section 2.
Write \(M_C=\sum_{i\in C}q_i\) and
\[
 H_{n,k}=[(GD_q)^nF]_k,\qquad
 d_m=(-1)^m\left.\frac{d^{2m}}{dh^{2m}}\operatorname{sech}^4h\right|_{h=0}.
\]
The proposed general finite theorem is
\[
 \boxed{\qquad
 E_{Q_k}M_C^n\le C_n\frac{H_{n,k}}{F_k}\le C_n,\qquad
 C_n=2^{1-n}d_{n-1},\qquad n=1,2,\ldots .
 \qquad}
 \tag{OM2}
\]
For the general theorem we explicitly use all finite orders of the
Camia--Jiang--Newman signed-Ursell coupling-monotonicity theorem.
This is the same published theorem underlying the previously written
all-order pointwise inequality E15; it is stronger in order range than
the \(k=2\) input sufficient for OC4. No restriction of the graph or source
is added. Section 9 separately proves that the new fifth bound
\(C_5=4016\) needs only \(k=2\).

For \(0\le\eta<\pi/\sqrt2\), put \(z=\eta/\sqrt2\). A further proposed
consequence is the explicit uniform bound
\[
 \boxed{\qquad
 E_{Q_k}\cosh(\eta\sqrt{M_C})
 \le 1+\frac{\tan^2z}{3}-\frac43\log\cos z,\qquad
 E_{Q_k}e^{\eta\sqrt{M_C}}
 \le2\left(1+\frac{\tan^2z}{3}-\frac43\log\cos z\right).
 \qquad}
 \tag{OM3}
\]
The second inequality is useful for \(\eta>0\); its factor two is not
asserted sharp. These are exponential bounds in the square root of the
mass. A uniform bound for \(E_{Q_k}e^{\lambda M_C}\) at any fixed
\(\lambda>0\) is **not** proved.

Every constant is independent of graph, coupling, root, source scale,
and observation count. The root may have \(q_k=0\). The original
Gaussian-source specialization is included whenever its unchanged rates
satisfy OM1. No source renormalization or alternative cluster law occurs.

## 2. The original law and the current identities actually used

For an induced set \(U\), use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\left\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right\},
 \qquad Z_\varnothing=1.
\]
A current has values \(n_e\in\mathbb N_0\) and weight
\(w_J(n)=\prod_eJ_e^{n_e}/n_e!\).
Let \(W_{xk}(C)\) sum the products of the weights of two currents on \(C\),
with sources \((\{x\}\triangle\{k\},\varnothing)\), whose full union is
connected on \(C\) and contains the two marked endpoints.
For \(x=k\) the source parity cancels, while the root remains marked;
in particular \(W_{kk}(\{k\})=1\). Put
\[
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 Q_k(C)=\frac{a_C^2}{F_k}\sum_xw_xW_{xk}(C),\qquad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{a_C}.
 \tag{OM4}
\]
Equivalently \(Q_k=\sum_x(w_xG_{xk}/F_k)Q_{xk}\) over positive channels.
All integer and positive-even edge multiplicities are retained.

Use weighted field coordinates \(h_i=\sqrt{q_i}z_i\) and spins
\(s_i=\sqrt{q_i}\sigma_i\). Complement spins are extended by zero.
For a fixed component define
\[
 \phi_C=\log R_C,\quad
 d_{C,i}=E_hs_i-\widetilde E_hs_i=-\partial_{z_i}\phi_C,\quad
 H_C=e^{2\phi_C},\quad L_C=M_C-\|d_C\|^2,\quad
 \Delta=\sum_i\partial_{z_i}^2.
\]
The earlier RP identity, reproduced in the accepted OC3 main, is
\[
 F_kE_{Q_k}[H_C(z)L_C(z)]=S_k(z),\qquad
 S_k(h)=\sum_mq_m\operatorname{Cov}_h(\sigma_k,\sigma_m)
                         \operatorname{Cov}_h(X,\sigma_m).
 \tag{OM5}
\]
The earlier polarized covariance identity is
\[
 \operatorname{Cov}_h(\sigma_a,\sigma_b)
   =G_{ab}E_{Q_{ab}}R_C(h)^2 .
 \tag{OM6}
\]
These are original finite partition identities, not replacements of the
source law by auxiliary independent currents. The zero-field data \(F,Q,q\)
are fixed during differentiation. There are finitely many components.

Write
\[
 A=\sqrt{D_q}G\sqrt{D_q},\qquad
 T_C=\sqrt{D_q}\widetilde G^{\Lambda\setminus C}\sqrt{D_q},\qquad B_C=A-T_C.
\]
Then \(B_C\) is symmetric and entrywise nonnegative,
\((B_C)_{ii}=q_i\mathbf1_{\{i\in C\}}\), and
\(\operatorname{tr}B_C=M_C\).
No positive-semidefinite order is asserted for \(B_C\).

A positive-weight root component lies in the positive-coupling component
of \(k\). Because \(F_k>0\), that component has a positive source weight
and \(F_i>0\) on every one of its vertices. Independent source-free
components elsewhere contribute zero mixed source cumulants and zero
deletion differences. Their rates need not be artificially bounded.
No normalized law is formed when \(F_k=0\).
Every use of the root in OM5 is the unweighted \(\sigma_k\), including
\(q_k=0\).

The only summation payment required below is
\[
 GD_qF=G(qF)\le Gw=F,\qquad 0\le H_{n,k}\le F_k.
 \tag{OM7}
\]
It follows by entrywise positivity and iteration. It needs no global
operator bound on irrelevant source-free blocks.

## 3. Published monotonicity, the old selected-pair inequality, and signs

Let
\[
 {\cal U}_{2r}(Y_1,\ldots,Y_{2r})
   =(-1)^{r-1}\kappa_{2r,0}(Y_1,\ldots,Y_{2r}).
\]
All arguments below are labelled spin occurrences or nonnegative linear
combinations; there is at most one full source occurrence in a network.

The explicit external premise is Camia, Jiang and Newman,
*Monotonicity of Ursell functions in the Ising model*,
[arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2),
Theorem 1, equation (7): for the finite zero-field pair model,
\(\partial_{J_{ab}}{\cal U}_{2r}\ge0\), for every finite order, with
repeated physical pins permitted. The paper's model, statement, and its
Section 4 treatment of repetitions were personally read; its complete
Sections 2--3 combinatorial proof is not claimed to have been reverified.
The same \(k=2\) premise already appears in HM6, DC, and Z.
The full-order pointwise consequence below is already E15.

For clarity, the nonnegative sign used here can be recovered without the
paper's unqualified Remark 1 sentence about zero coupling.
For one unbiased spin let
\[
 K_r=(-1)^{r-1}\kappa_{2r}(\sigma),\quad K_1=1.
\]
The identity \((\log\cosh h)''=1-((\log\cosh h)')^2\), followed by labelled
zero-field differentiation, gives
\[
 K_r=\sum_{\substack{s=1,\ldots,2r-3\\s\ {\rm odd}}}
       {2r-2\choose s}K_{(s+1)/2}K_{(2r-1-s)/2}>0,\quad r\ge2.
 \tag{OM8}
\]
At zero coupling a cumulant of physical spins is zero if its occurrences
belong to more than one independent spin, and equals its one-spin value
otherwise. Its signed value is therefore nonnegative, including all
repetitions. Integrating the published coupling monotonicity from zero
couplings gives \({\cal U}_{2r}\ge0\) at every finite order.
Nonnegative argument coefficients preserve this sign.

The same theorem gives the zero-extended deletion comparison
\[
 D_C^{(2r)}={\cal U}_{2r}^{\Lambda}
       -\widetilde{\cal U}_{2r}^{\Lambda\setminus C}\ge0
       \quad\hbox{entrywise}.
 \tag{OM9}
\]
If all pins survive, decrease to zero the couplings touching \(C\).
The surviving marginal becomes the induced complement law, so integrate
monotonicity. If a pin is deleted, the complement multilinear cumulant is
zero and the full sign applies. This covers every repeated weighted pin.

Here is the old E15 inequality in the exact form used. Select two labelled
occurrences \(a,b\) of a factor of degree \(2r\ge4\), and let \(L\) be the
other \(2r-2\) occurrences. Then
\[
 0\le{\cal U}_{2r}(a,b,L)
 \le\sum_{\substack{I\subset L\\|I|\ {\rm odd}}}
       {\cal U}_{|I|+1}(a,I)
       {\cal U}_{2r-1-|I|}(b,L\setminus I).
 \tag{OM10}
\]
This pointwise inequality is not a new result of this manuscript.
For a complete reconstruction, differentiate the finite log partition
function \(K\) using
\[
 \partial_{J_{ab}}K=K_{ab}+K_aK_b.
\]
The \(2r-2\) labelled field derivatives leave only odd allocations into
the two first-derivative factors at zero field. Multiplication by the
sign of the \(2r-2\) cumulant yields
\[
 \partial_{J_{ab}}{\cal U}_{2r-2}(L)
 =-{\cal U}_{2r}(a,b,L)
   +\sum_{\substack{I\subset L\\|I|\ {\rm odd}}}
       {\cal U}_{|I|+1}(a,I)
       {\cal U}_{2r-1-|I|}(b,L\setminus I)\ge0.
 \tag{OM11}
\]
If the distinct physical pair is absent from the graph, add it at coupling
zero and take the right derivative of the same finite analytic function.
If the physical endpoints coincide, the interaction is the constant
\(\sigma_a^2=1\); the derivative is zero and OM10 is an equality, by the
same labelled calculation. There is no external theorem about a self-loop.
For a selected source slot, expand \(X=\sum_xw_x\sigma_x\) first and sum
the physical-pair inequalities. In every term the source occurs exactly
once. Every nonnegative observation weight distributes once per slot.

Thus the argument permits arbitrary physical coincidences, zero rates,
zero correlations, and unobserved source sites without division.
OM10 separates its selected anchors into its two children; it does not
give an arbitrary fixed covariance matching for a higher cumulant.

## 4. A connected-network theorem from an external path

Consider a connected bipartite incidence multigraph. Its variable vertices
are the two distinguished endpoints \(\sigma_k,X\), of degree one,
and \(n\) formal internal variables, each of degree two.
Each internal variable is assigned a physical value \(v\) and summed with
one factor \(q_v\). A factor vertex of degree \(2r\) represents
\({\cal U}_{2r}\) evaluated at its incident occurrences.
The assignments are unrestricted; distinct formal variables may receive
the same physical value. The source stays one nonnegative linear endpoint.

For such a network, with factor half-degrees \(r_f\), the new claim is
\[
 \boxed{\qquad {\cal N}_k\le\left(\prod_fK_{r_f}\right)H_{n,k}.
 \qquad}
 \tag{OM12}
\]

### 4.1. Selecting two anchors connected outside the factor

The finite connected multigraph has exactly two odd vertices, the root
and source, so it has an Euler trail from one to the other.
A factor of degree \(2r\ge4\) is visited \(r\ge2\) times.
Take two consecutive visits to that factor along the trail.
The half-edge by which the trail leaves its first visit and the half-edge
by which it returns on its next visit define two distinct occurrences
\(a,b\). The intervening trail segment contains no visit to that factor.
It therefore connects the two selected ports using only the rest of the
network. Its endpoints may even be the same internal variable, when that
variable has two incidences at the factor; this is a legitimate repeated
formal pair.

Apply OM10 to these two anchors. In every one of its labelled terms,
\(a\) belongs to one child factor and \(b\) to the other. The unchanged
external segment connects these two children. Every remaining connected
component of the graph with the old factor removed had at least one
incident port at that factor, and now attaches at the same port to one
of the children. As the two children are already connected to each other,
the entire replacement graph is connected.

Every internal variable still has exactly two incident occurrences and
one rate weight. The endpoint variables still have degree one.
These assertions hold for each term, before assigning any physical values.
They are not an assertion about pointwise current FKG or BK.

### 4.2. Induction and its exact coefficient

Use complexity \(\sum_f(r_f-1)\). Splitting a degree-\(2r\) factor into
the two factors in OM10 decreases this complexity by one.
It leaves the number \(n\) of internal variables unchanged.
Induction on this nonnegative integer therefore terminates.

When all factors have degree two, the connected graph, with two
degree-one endpoints and all other vertices of degree two, is one chain.
Its contraction is exactly
\[
 \sum_{v_1,\ldots,v_n}q_{v_1}\cdots q_{v_n}
 G_{kv_1}G_{v_1v_2}\cdots G_{v_{n-1}v_n}F_{v_n}=H_{n,k}.
 \tag{OM13}
\]
For \(n=0\), this is the single covariance \(H_{0,k}=F_k\).
Every internal formal variable occurs exactly once in the chain order.
The factor \(F_{v_n}\) is the complete original source contraction.

In the induction step, a subset \(I\) with \(|I|=s\) incurs the child
constant \(K_{(s+1)/2}K_{(2r-1-s)/2}\), times the unchanged constants
for the other factors. Summing the \({2r-2\choose s}\) labelled subsets
gives \(K_r\) by OM8. This proves OM12.

This is a contraction theorem for connected networks, not a pointwise
chosen matching theorem for one isolated higher cumulant. An anchor
chosen without regard to the rest of the network need not have this
connectivity property. The new external-path selection is the distinction
between this argument and merely invoking the old E15 pointwise recursion.

## 5. Payment of the complete source derivative at every order

Take \(n\ge1\) and label the \(2n-2\) derivative occurrences of
\(\Delta^{n-1}\) as \(n-1\) designated pairs.
Together with the index \(m\) in OM5 there are \(n\) formal internal
variables, each carrying exactly one rate \(q\).

A surviving Leibniz term assigns \(2a\) of the derivative occurrences
to the first covariance and \(2n-2-2a\) to the second, where
\(0\le a\le n-1\). It is the product of cumulant factors of degrees
\(2a+2\) and \(2n-2a\). There are \({2n-2\choose2a}\) such assignments.
The sign of their product is \((-1)^{n-1}\), and their incidence graph
is connected through their shared variable \(m\). Hence OM12 gives
\[
 \begin{aligned}
 0\le(-1)^{n-1}\Delta^{n-1}S_k(0)
 &\le \sum_{a=0}^{n-1}{2n-2\choose2a}
             K_{a+1}K_{n-a}\,H_{n,k}\\
 &=d_{n-1}H_{n,k}.
 \end{aligned}
 \tag{OM14}
\]
For the last equality, \((\log\cosh h)''=\operatorname{sech}^2h\) has
\(2a\)-th derivative \((-1)^aK_{a+1}\) at zero.
The product rule for its square is exactly the displayed sum.
This identifies every labelled coefficient; it is not a numerical
comparison between the graph and one spin.

No covariance trace separates from the source. No new source norm,
observation count, or inverse root rate is present.

## 6. Componentwise extraction of every mass power

At zero field, the tensors in OM9 give
\[
 \phi_C^{(2r)}=(-1)^rD_C^{(2r)},\qquad
 d_C^{(2r-1)}=(-1)^{r-1}D_C^{(2r)}.
 \tag{OM15}
\]
All odd derivatives of \(\phi_C\) and even derivatives of \(d_C\) vanish.
For \(r=1\), \(D_C^{(2)}=B_C\).

In an even derivative \(H_C^{(2a)}\), the exponential partition formula
has factors \(2\phi_C^{(2r)}\) with total half-order \(a\).
Every nonzero term consequently has sign \((-1)^a\) and nonnegative
coefficient after removing that sign.

For \(L_C=M_C-\sum_ud_{C,u}^2\), a nonzero derivative of positive order
\(2b\) has odd orders \(2a-1,2c-1\) on its two \(d\) factors, with
\(a+c=b+1\). Including the leading minus sign, its sign is \((-1)^b\).
The remaining product of deletion tensors is nonnegative by OM9.
The order-zero value is \(L_C(0)=M_C\ge0\).

It follows that each labelled term in
\((-1)^{n-1}\partial_{i_1}^2\cdots\partial_{i_{n-1}}^2(H_CL_C)(0)\)
is nonnegative. Retain \(L_C(0)=M_C\) and the exponential partition
consisting only of the \(n-1\) designated derivative pairs.
Its contribution is
\[
 2^{n-1}M_C\prod_{j=1}^{n-1}(B_C)_{i_ji_j}.
\]
Each labelled partition occurs once; there is no extra factorial here.
Summing the \(n-1\) indices and using \(\operatorname{tr}B_C=M_C\) gives
\[
 (-1)^{n-1}\Delta^{n-1}(H_CL_C)(0)\ge2^{n-1}M_C^n .
 \tag{OM16}
\]
For \(n=1\) this is the equality \(H_C(0)L_C(0)=M_C\).
Neither a PSD deletion order nor a coordinate-concavity claim is used.

Differentiate the finite identity OM5 and combine OM14--OM16:
\[
 2^{n-1}F_kE_{Q_k}M_C^n
 \le(-1)^{n-1}\Delta^{n-1}S_k(0)
 \le d_{n-1}H_{n,k}\le d_{n-1}F_k .
 \tag{OM17}
\]
Only \(F_k>0\) is divided out. This proves OM2 under the stated all-order
published premise.

## 7. Positive summation, square-root exponential moment, and constants

The Taylor coefficients of \(\sec^4z=\operatorname{sech}^4(iz)\) are
\(d_m/(2m)!\), all nonnegative by OM14's scalar coefficient formula.
Its Taylor series converges for \(|z|<\pi/2\).
For \(z=\eta/\sqrt2\) in this interval, nonnegative summation and OM2 give
\[
 \begin{aligned}
 E_{Q_k}\cosh(\eta\sqrt{M_C})
 &=1+\sum_{n\ge1}\frac{\eta^{2n}E_{Q_k}M_C^n}{(2n)!}\\
 &\le1+2\sum_{n\ge1}\frac{d_{n-1}z^{2n}}{(2n)!}\\
 &=1+2\int_0^z(z-u)\sec^4u\,du\\
 &=1+\frac{\tan^2z}{3}-\frac43\log\cos z .
 \end{aligned}
 \tag{OM18}
\]
Tonelli justifies the first sum. The last two equalities use an ordinary
convergent scalar Taylor series; they involve no observation-time Taylor
series or complex-field current law. One may check the integral by
\(\int_0^z\sec^4u\,du=\tan z+\tan^3z/3\).
Finally \(e^x\le2\cosh x\) for \(x\ge0\), proving OM3.

For every fixed admissible \(\eta>0\), put
\[
 B_\eta=2\left(1+\frac{\tan^2(\eta/\sqrt2)}3
                    -\frac43\log\cos(\eta/\sqrt2)\right).
\]
Then \(Q_k(M_C\ge L)\le B_\eta e^{-\eta\sqrt L}\).
Every fixed positive power of \(M_C\) is uniformly integrable: choose
an integer \(n>p\) in OM2 to obtain
\(E[M_C^p\mathbf1_{\{M_C>L\}}]\le C_nL^{p-n}\).

The first exact scalar costs from OM8 and OM14 are
\[
 (K_1,K_2,K_3,K_4,K_5)=(1,2,16,272,7936),
 \qquad(d_0,d_1,d_2,d_3,d_4)=(1,4,56,1504,64256).
\]
Thus:

| Mass power \(n\) | General \(C_n\) here | Relation to the earlier occupation work |
|---|---:|---|
| 1 | 1 | Same original adapted first-mass bound. |
| 2 | 2 | Same original second-mass bound. |
| 3 | 14 | The separately accepted OC3 bound 10 is sharper and remains in force. |
| 4 | 188 | Same number as the separately reviewed OC4 theorem. Its review is separate. |
| 5 | 4016 | New finite occupation payment in the present author argument. |

The coefficients can be checked entirely by hand:
\(K_4=12\cdot16+20\cdot4=272\),
\(K_5=16\cdot272+112\cdot32=7936\), and
\[
 d_4=2(7936)+56(2)(272)+70(16)^2
     =15872+30464+17920=64256.
 \tag{OM19}
\]
These recurrences are part of the analytic coefficient proof.
They are not simulation or symbolic-program evidence.
No optimality of the mass constants or the square-root parameter range
is claimed.

## 8. The original OF17 double-sixth core, including the first six-term route

For clarity this section records both the initially found original-current
reduction and the stronger connected payment used above.
Let the unweighted deletion matrices temporarily be
\(T=\widetilde G^{\Lambda\setminus C}\), \(B=G-T\), and let
\(D^{(4)}={\cal U}_4^\Lambda-\widetilde{\cal U}_4^{\Lambda\setminus C}\).

Four field derivatives of the exact original covariance identity OM6 give,
for every chosen anchor pair \(a,b\) and four remaining labelled slots,
\[
 {\cal U}_6(a,b,c,d,e,f)
 =G_{ab}E_{Q_{ab}}\left[
  2D^{(4)}(c,d,e,f)+4\sum_{\mathrm{3\ pairings}}B_{uv}B_{st}\right].
 \tag{OM20}
\]
The displayed coefficient follows from
\((e^{2\phi})^{(4)}=2D^{(4)}+4\sum BB\).
Thus the general sixth sign itself follows here from the \(k=2\) deletion
comparison and original currents; no \(k=3\) sign premise is needed.

For the raw four-spin moment write \(m_4^\Lambda\) and its zero-extended
deleted analogue \(\widetilde m_4\).
Their difference is nonnegative. If all pins survive, decrease cut
couplings and use the nonnegative coupling derivative of any even spin
product. To see that derivative directly, reduce repeated pins modulo two
to a set \(A\). Switching gives, with
\(Z_*=\sum_{\partial n=\varnothing}w_J(n)\),
\[
 \partial_{J_{uv}}E_0\sigma_A
 =Z_*^{-2}\!\!\sum_{\substack{\partial n=A\triangle\{u,v\}\\
                              \partial m=\varnothing}}
    w_J(n)w_J(m)\mathbf1_{\{u\not\leftrightarrow v\text{ in }n+m\}}
 \ge0 .
 \tag{OM21}
\]
The current weights are the full nonnegative integer weights.
If any pin is deleted, the zero-extended product is zero and the full
even-product moment is nonnegative by its current expansion.
This argument covers raw repeated moments without pretending deleted
zero spins still have square one.

Since \({\cal U}_4=\sum_{\mathrm{3\ pairings}}GG-m_4\), it follows that
\[
 0\le D^{(4)}(c,d,e,f)
 \le\sum_{\mathrm{3\ pairings}}(G_{uv}G_{st}-T_{uv}T_{st}).
 \tag{OM22}
\]
For each pairing its summand is \(G_{uv}B_{st}+B_{uv}G_{st}-B_{uv}B_{st}\).
Because \(0\le B\le G\) entrywise,
\(B_{uv}B_{st}\le(G_{uv}B_{st}+B_{uv}G_{st})/2\).
Consequently the bracket in OM20 is bounded by
\(3\sum_{\mathrm{3\ pairings}}(G_{uv}B_{st}+B_{uv}G_{st})\).
The old fourth current identity
\(G_{ab}E_{Q_{ab}}B_{st}={\cal U}_4(a,b,s,t)/2\) yields
\[
 \boxed{\quad
 {\cal U}_6(a,b,c,d,e,f)
 \le\frac32
 \sum_{\substack{P\subset\{c,d,e,f\}\\|P|=2}}
 G_P\,{\cal U}_4(a,b,\{c,d,e,f\}\setminus P).
 \quad}
 \tag{OM23}
\]
There are six terms of coefficient \(3/2\), on subsets of occurrences.
This is a same-anchor reduction; the anchors stay in its fourth factor.

If \(G_{ab}=0\), the unnormalized current channel is zero. Equivalently
the distinct anchors lie in independent positive-coupling components,
so their joint cumulant with the other pins vanishes. OM20 and OM23 are
then interpreted unnormalized, never by a normalized zero channel.
If \(a=b\), \(G_{aa}=1\) and \(Q_{aa}\) retains the marked root with
vacuum-plus-vacuum source parity. Physical repetitions among any of the
other slots keep their labelled multiplicities in every formula.
If one slot is \(X\), expand its full nonnegative source first and sum;
all right terms remain linear in that one occurrence.

The precise original double-sixth contraction is
\[
 V_k=\sum_{m,i,j,\ell,t}q_mq_iq_jq_\ell q_t\,
 {\cal U}_6(\sigma_k,\sigma_m,\sigma_i,\sigma_j,\sigma_\ell,\sigma_t)
 {\cal U}_6(X,\sigma_m,\sigma_i,\sigma_j,\sigma_\ell,\sigma_t).
 \tag{OM24}
\]
Use OM23 first with anchor \(k,m\). For any one of its six choices relabel
the split covariance as \(G_{ij}\) and the remaining fourth factor as
\({\cal U}_4(k,m,\ell,t)\).
Then use OM23 on the second sixth factor with anchor \(i,j\).
Let \(A_3=\{m,\ell,t\}\), as a set of three labelled occurrences.
The six new terms have exactly the following two types:

| Second split pair | Count for this first choice | New factors and reason for connectivity |
|---|---:|---|
| \(\{X,a\}\), \(a\in A_3\) | 3 | \(G_{Xa}\), \({\cal U}_4(i,j,A_3\setminus\{a\})\); the two fourth factors share the other two members of \(A_3\), the source is attached through \(a\), and \(G_{ij}\) attaches at the second fourth factor. |
| \(\{a,b\}\subset A_3\), remaining member \(c\) | 3 | \(G_{ab}\), \({\cal U}_4(X,i,j,c)\); the fourth factors share \(c\), the source is in the second one, and both covariance factors have their endpoints attached. |

Thus all \(6\cdot6=36\) networks are connected and have exactly five
internal degree-two variables. They each have two fourth factors.
The degree-four case of OM12, or the earlier OF13 Euler-matching proof,
pays each by \(4H_{5,k}\). Including \((3/2)^2\) gives
\[
 0\le V_k\le324H_{5,k}\le324F_k .
 \tag{OM25}
\]
This verifies every class in the first route, but OM25 is not needed for
the better bound next.

The degree-six case of the old OM10 is the eight-term inequality
\[
 {\cal U}_6(a,b,L)
 \le\sum_{s\in L}
   \left[G_{as}{\cal U}_4(b,L\setminus\{s\})
        +G_{bs}{\cal U}_4(a,L\setminus\{s\})\right],
 \qquad |L|=4 .
 \tag{OM26}
\]
It is Z8--Z10 and E15 at order six. Only CJN \(k=2\) is used.
The external-path proof in Section 4 applies using degree-four and
degree-six factors alone, with costs \(K_2=2\), \(K_3=16\).
It gives the stronger complete-network payments
\[
 V_k\le256H_{5,k},\qquad
 {\cal N}_{6,4,2}\le32H_{5,k},\qquad
 {\cal N}_{6,2,2,2}\le16H_{5,k},
 \tag{OM27}
\]
whenever the displayed profiles have the original connected two-endpoint
incidence structure and five internal variables.

For the last type a representative is
\(\sum q_mq_iq_jq_\ell q_t\,G_{km}G_{ij}G_{\ell t}
{\cal U}_6(X,m,i,j,\ell,t)\).
Choosing the two slots \(i,j\) as anchors in OM26 makes use of the
external covariance edge \(G_{ij}\). They are already connected outside
the sixth factor, so all eight terms remain connected.
This is precisely the type that the same-anchor six-term estimate alone
did not immediately pay. The rule is an adaptive joint-network
contraction; no arbitrary sixth fixed matching is asserted.

## 9. The fifth moment can be isolated using only CJN \(k=2\)

Although the full theorem uses all orders, the fifth statement requires
less. Here are all additional reductions needed to keep its premise at
the same \(k=2\) range as OC4.

For a repeated spin \(s_t\), the exact classical identity, reconstructed
from \(s_t^2=q_t\), is
\[
 {\cal U}_{2r}(Y_1,\ldots,Y_{2r-2},s_t,s_t)
 =\sum_{\substack{I\subset\{1,\ldots,2r-2\}\\|I|\ {\rm odd}}}
     {\cal U}_{|I|+1}(Y_I,s_t)
     {\cal U}_{2r-1-|I|}(Y_{I^c},s_t).
 \tag{OM28}
\]
It is an identity even when no all-order signs are assumed.
At order six it consists of eight covariance--fourth products.
Their nonnegative signs and their deletion comparisons follow from the
covariance comparison and \(D^{(4)}\ge0\). Thus \(D^{(6)}\ge0\) for
every repeated sixth configuration.

An eighth configuration with at least three designated repeated pairs
also has \(D^{(8)}\ge0\). Split at one pair in OM28. The children have
orders \(2+6\), \(4+4\), or \(6+2\). In a sixth child, five of the six
remaining slots were retained, while those six slots contain at least
two full designated pairs. Omitting at most one occurrence cannot break
both pairs. Its sixth child still repeats, so all factors have the
already proved sign and deletion comparison. Their products increase
from the complement to the full model. If a pin is deleted, the full
positive reduction and the zero complement give the same conclusion.

For the component extraction at \(n=5\), eight derivative slots consist
of four designated pairs. A sixth \(\phi\)-block receives six slots from
only four labels, and a fifth \(d_u\)-derivative receives five such slots
plus \(u\); both repeat. An eighth \(\phi\)-block has all four pairs.
A seventh \(d_u\)-derivative has seven of the eight slots, hence three
full designated pairs plus the additional slot \(u\).
These are every possible sixth/eighth deletion block in the exponential
and Leibniz formulas; the fourth blocks use \(D^{(4)}\).
The sign proof of Section 6 therefore applies at this order with only
the stated repeated sixth/eighth comparisons, and gives
\[
 \Delta^4(H_CL_C)(0)\ge16M_C^5 .
 \tag{OM29}
\]

For the source derivative, the initial profiles are \(2+10\), \(4+8\),
\(6+6\), \(8+4\), \(10+2\), with labelled multiplicities
\(1,28,70,28,1\). There are five formal internal variables.
Each initial factor contains just one of the two external endpoints.
Repeated-spin splits preserve this property: they split factors and
never merge their endpoint sets. A factor can therefore have at most
six different formal variable labels. Every factor of order eight or
ten has a repeated internal formal variable and can be split by OM28.
That split preserves connectivity through the repeated internal variable,
and preserves every rate and endpoint. Iteration leaves only factors of
degree at most six.

The scalar cost in each exact split is preserved by OM8.
The remaining degree-two/four/six networks are paid by Section 4 using
only OM26, covariance monotonicity, and the old fourth inequality.
Thus the complete source derivative is bounded by
\[
 \Delta^4S_k(0)
 \le\left[2K_1K_5+56K_2K_4+70K_3^2\right]H_{5,k}
 =64256H_{5,k}.
 \tag{OM30}
\]
Here \(K_4,K_5\) are finite coefficient costs of exact repeated reductions,
not assumed signs or derivative monotonicities of arbitrary eighth or
tenth tensors. General sixth nonnegativity is already OM20.

Combining OM5, OM29, OM30, and OM7 proves the separate proposed theorem
\[
 \boxed{\qquad E_{Q_k}M_C^5\le4016H_{5,k}/F_k\le4016
 \quad\hbox{using only CJN }k=2.\qquad}
 \tag{OM31}
\]
This derivation does not take the separately reviewed OC4 bound 188 as a premise.

## 10. Priority, formation, diagnostics, and the remaining original targets

The following distinctions are part of the claim.

The original full-component law, all-real covariance identity, and RP8
come from the unit's earlier RP/NW/NL work; the frozen OC3 main reproduces
the needed interface. The fourth fixed-matching bound and \(k=2\)
deletion premise precede this note in HM/DC. Z8--Z10 already give the
eight-term sixth selected-pair inequality. E15 already gives the
all-order pointwise form and explicitly stops short of a general
all-order contraction theorem. Those statements retain their earlier
authors and priority. They are reconstructed here to make the present
network proof independently checkable.

The author `/root/advance_current_occupation` first developed OM20--OM25
as an original-current same-anchor route, then identified the separate
anchor mechanism for the sixth networks and the fifth-moment cost.
The targeted priority search then located Z8--Z10 and E15; no new
discovery credit for those pointwise inequalities is claimed.
The new work is the exterior-path choice that keeps every child network
connected, its original-source chain contraction, and the occupation
application. Root supplied an explicit all-order Euler/recurrence
extension and the square-root cosh summation with its closed integral.
The writing author reconstructed and checked the complete combined
argument; root's own supplied derivations are author-side contributions,
not a claimed complete read of this subsequently written manuscript.
Root is therefore an author of this package and cannot supply a
nonauthor vote for it.

The already personally read peer 3.3.9 WPT family concerns the same
original source-current law on finite paths. Its all fixed moments and
its obstruction at linear exponential parameters \(\lambda\ge1\)
retain their scope and priority. That path result is not an upper-bound
premise here. The current proof is a general finite-graph bound for
square-root exponential moments, and does not settle the general
small-positive-\(\lambda\) linear exponential question.

The source manifest records exact local identities, fresh and earlier
personal reading scopes separately, the primary article scope, and
the predecessor review boundaries. Reading prior independent reviews
does not add a vote to them or to this manuscript. The main's reasoning
is analytic. No mathematical program, enumeration, simulation, symbolic
checker, or old diagnostic script was run for this package.
Python through `uv run` is used only for administrative byte identities.

All newly written files are in `occupation_research/fifth_followup`.
Every OC3/OC4 frozen object, repository file, other unit, and peer cache
remains read-only. There are no GitHub or forum writes.
The writing author did not read AGENTS2; none of its content is an input.
Complete final author rereading and
identity binding must precede a new complete nonauthor review.

The mass results do not bound the actual positive-time Gram posterior,
its original inverse Gram factor, the shared output density quotient,
or the signed moving Hessian/score contraction. They do not justify an
observation-time Taylor series with positive radius. They supply no
new infinite-volume, uniqueness, conformal, or non-Gaussian passage
beyond their explicit finite occupation statements.
The original full three-dimensional critical scaling-limit conjunction
remains **OPEN**.

