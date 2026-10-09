# All even source edge response on a unique cycle

Unit: Ising 3.3.9. Batch 09. Researcher: cycle_scale.

## Status and scope

This manuscript proves the EF13 coefficient inequality for every even source set when the response edge belongs to at most one simple cycle of the ambient graph. The rest of the graph can contain arbitrary finite ferromagnetic blocks, with arbitrary cycle ranks, attached through articulation vertices. In the case where an edge endpoint is a source, only source pairs containing that endpoint are needed. This is a new class beyond the bridge and two-endpoints-in-source cases in work/six-source-coefficient.md.

Consequently, the actual real-field pressure comparison of work/edge-field.md holds for an arbitrary finite nonnegative source when only edges of this structural type change. No restriction to five field sites remains in this class. General EF13 on a graph where the response edge belongs to several simple cycles is still open here. The stronger connected, positive-field inequality used to formulate the one-overlap problem also remains open outside the proved class.

The core proofs are finite exact identities and ordinary two-current switching. No numerical result is used as a premise. The common edge-removal factor in Section 2 was communicated independently by patch_response and reconstructed here. The cactus scale obstruction cited in Section 8 is the independent result of multi_terminal; its proof is not duplicated.

## 1. Conventions and the exact question

Let \(\Gamma=(V,E)\) be a finite simple graph with free boundary, spins \(\sigma_x\in\{-1,1\}\), zero external field, and finite pair couplings \(J_b\ge0\). There are no multi-spin interactions. Write
\[
G_A=\left\langle\prod_{a\in A}\sigma_a\right\rangle,\qquad
G_\varnothing=1,\qquad
C_e(A)=\operatorname{Cov}(\sigma_u\sigma_v,\sigma_A)
       =G_{A\triangle\{u,v\}}-G_{uv}G_A ,
\tag{SR1}
\]
where \(e=uv\), \(u\ne v\), and \(\triangle\) denotes symmetric difference. Sets \(A\) have distinct elements; they may contain either edge endpoint. A prospective edge has \(J_e=0\); its derivative is still the derivative in the legitimate nonnegative pair interaction direction. GKS gives \(G_A\ge0\) for even \(A\) and \(C_e(A)\ge0\).

The full coefficient question is
\[
C_e(A)\ \le\
\sum_{\{i,j\}\subset A} C_e(ij)G_{A\setminus\{i,j\}},
\qquad |A|\text{ even}.
\tag{SR2}
\]
The sum uses unordered pairs. For \(|A|=0\), both sides are zero; for \(|A|=2\), they are equal. The four-site result was proved through the finite four-order coupling inequality in work/fourth-order-transfer.md. The unresolved first degree in the arbitrary-graph scope is six.

The structural hypothesis used below is
\[
\boxed{\ \Gamma\setminus e\text{ has at most one simple }u\text{--}v
\text{ path.}\ }
\tag{SR3}
\]
Equivalently, \(e\) belongs to at most one simple cycle of \(\Gamma\). This is a hypothesis on the chosen ambient graph, so it continues to hold as couplings in that graph are set to zero or increased. At a single fixed law, zero-weight edges can instead be omitted from the ambient graph. The theorem imposes no bound on the number of cycles away from \(e\).

## 2. Exact edge removal, including zero transmission

Set the coefficient of \(e\) to zero, and denote expectations in that law by \(G^0\). Put
\[
g=G^0_{uv},\qquad t=\tanh J_e\in[0,1).
\]
Binary reweighting gives, for every set \(A\),
\[
G^t_A
=\frac{G^0_A+tG^0_{A\triangle\{u,v\}}}{1+tg}.
\tag{SR4}
\]
Since \(\partial_{J_e}=(1-t^2)\partial_t\), it follows exactly that
\[
C_{e,t}(A)
=\frac{1-t^2}{(1+tg)^2}\,C_{e,0}(A).
\tag{SR5}
\]
The factor is the same for every source set, is positive at every finite \(J_e\), and is well defined when \(g=0\). Also \(G^t_B\ge G^0_B\) for every even \(B\) by GKS. Therefore any bound
\[
C_{e,0}(A)\le
\sum_{\{i,j\}\in\mathcal P} C_{e,0}(ij)G^0_{A\setminus\{i,j\}}
\tag{SR6}
\]
with a specified subset \(\mathcal P\) of actual source pairs transfers to the same bound at every \(J_e\ge0\): multiply by the common factor and then increase the remaining even correlations. No division by \(C_e\) or any spin moment is used.

This reduction is valid on every finite pair ferromagnet. Thus the general EF13 problem, too, only needs the prospective-edge case. It does not make a prospective edge within a graph with several \(u\)--\(v\) routes into a bridge.

## 3. A block pairing bound with the correct normalization

Let \(B\) be any finite zero-field free pair ferromagnet, \(p\) a distinguished spin in it, and \(D\subset B\) odd. Then
\[
G_B(D\triangle\{p\})
\le
\sum_{a\in D}G_B(pa)\,G_B(D\setminus\{a\}).
\tag{SR7}
\]
Here \(G_B(pp)=1\). If \(p\in D\), the \(a=p\) summand is already the left side, and the other summands are nonnegative. If \(p\notin D\), put \(S=D\cup\{p\}\). In two currents with boundaries \(S,\varnothing\), every support component contains an even number of source marks. The component of \(p\) therefore contains at least one \(a\in D\). A union bound over these marks followed by ordinary source switching gives
\[
G_B(S)\,{\mathbb P}^{S,\varnothing}(p\leftrightarrow a)
=G_B(pa)G_B(D\setminus\{a\}).
\tag{SR8}
\]
Summation proves (SR7). This probability notation is only needed when the corresponding source partition sum is nonzero. If it is zero, the left side of (SR7) is zero and GKS proves the result directly. Equivalently one can multiply (SR8) by the positive zero-source partition sum squared and state it entirely as an identity of unnormalized current sums.

This is the ordinary pairing inequality with a raw two-point factor. It is not a positive-field inequality with connected two-point factors. Its use below is inside zero-field blocks, exactly where (SR7) applies.

## 4. Path response and conditional projection of arbitrary blocks

### 4.1 Exact path algebra

Consider a zero-field path with ordered vertices \(p_0,\ldots,p_m\), \(m\ge2\), and transmissions \(t_k\in[0,1)\) on its consecutive edges. Let \(P\) denote its edge set and let \(e=p_0p_m\) be a prospective interaction. For a subset of edges \(D\), put \(t_D=\prod_{b\in D}t_b\), including \(t_\varnothing=1\).

Every even vertex set \(S\) has a unique parity edge set \(F_S\subset P\): its vertices of odd incident degree are exactly \(S\). The exact high-temperature formula on a path gives
\[
G^{\rm path}_S=t_{F_S},\qquad
C^{\rm path}_{e,0}(S)
=t_{P\setminus F_S}(1-t_{F_S}^{\,2}).
\tag{SR9}
\]
For two path vertices \(a,b\), let \(Q\) be their intervening path segment. Since the parity edge set of \(S\triangle\{a,b\}\) is \(F_S\triangle Q\), if \(F_S\subset Q\), then
\[
\begin{split}
C^{\rm path}_{e,0}(ab)\,
G^{\rm path}_{S\triangle\{a,b\}}
&=t_{P\setminus Q}(1-t_Q^2)t_{F_S\triangle Q}\\
&=t_{P\setminus F_S}(1-t_Q^2)\\
&\ge t_{P\setminus F_S}(1-t_{F_S}^2)
=C^{\rm path}_{e,0}(S).
\end{split}
\tag{SR10}
\]
This is an inequality between polynomials in nonnegative transmissions. It remains valid with zero transmissions. No ratio of correlations is taken.

When \(S\ne\varnothing\), choose its leftmost and rightmost vertices \(a,b\). They are distinct because \(|S|\) is positive and even. Their segment contains \(F_S\), so (SR10) uses one genuine pair from \(S\) and the remaining set is \(S\setminus\{a,b\}\).

A second choice will handle an endpoint source before projection. If \(b\) is the rightmost vertex of a nonempty \(S\), then \(b\ne p_0\) and the segment from \(p_0\) to \(b\) contains \(F_S\). Thus
\[
C^{\rm path}_{e,0}(S)
\le C^{\rm path}_{e,0}(p_0b)\,
G^{\rm path}_{S\triangle\{p_0,b\}},
\tag{SR11}
\]
whether or not \(p_0\in S\). The symmetric difference in (SR11) is essential.

### 4.2 Exact block projection

Suppose that \(\Gamma\setminus e\) has a unique simple \(u\)--\(v\) path
\[
p_0=u,p_1,\ldots,p_m=v.
\]
Every edge of that path is a bridge in \(\Gamma\setminus e\). Remove the path edges. In the component originally containing \(u,v\), this produces disjoint vertex blocks \(B_0,\ldots,B_m\), with \(p_k\in B_k\). There are no interactions between distinct blocks except the removed consecutive path edges. Internal block graphs are unrestricted finite zero-field pair ferromagnets. In particular their cycle ranks and numbers of source spins can be arbitrary.

For \(D\subset B_k\), define its conditional amplitude
\[
q_k(D)=
\begin{cases}
G_{B_k}(D),&|D|\text{ even},\\
G_{B_k}(D\triangle\{p_k\}),&|D|\text{ odd}.
\end{cases}
\tag{SR12}
\]
Every \(q_k(D)\ge0\). Spin-flip symmetry of the isolated block gives the exact conditional identity
\[
\mathbb E_{B_k}[\sigma_D\mid\sigma_{p_k}=s]
=q_k(D)s^{\,|D|\bmod 2},\qquad s=\pm1 .
\tag{SR13}
\]
Indeed the probability of either value of the port is \(1/2\), and conditioning multiplies the unconditioned expectation by \(1+s\sigma_{p_k}\). The even and odd terms are precisely (SR12). This proof does not condition on an event of zero probability and does not divide by \(q_k(D)\).

The partition weight inside a block for a fixed port spin is independent of the sign of that spin. After all internal block spins are summed out, the port law is therefore exactly the zero-field path law, at \(J_e=0\). For an even source set \(A\), write
\[
A_k=A\cap B_k,\qquad
S=\{p_k:|A_k|\text{ odd}\},\qquad q_k=q_k(A_k).
\]
Then \(|S|\) is even, and
\[
G_A^0=\Big(\prod_k q_k\Big)G^{\rm path}_S,\qquad
C_{e,0}(A)=\Big(\prod_k q_k\Big)C^{\rm path}_{e,0}(S).
\tag{SR14}
\]
For the second identity, the edge observable depends only on the ports, so it factors through the same conditional expectation.

Disconnected components outside this one cause no difficulty. If such a component contains an odd number of source spins, both terms of \(C_e(A)\) vanish by its separate spin-flip symmetry, so (SR2) follows from GKS. Otherwise its even source moment is a common nonnegative factor in the left side and in every chosen pair term within the \(u,v\) component. It can be retained throughout (SR14) and the proofs below. Thus restricting the displayed calculation to the \(u,v\) component loses no cases.

## 5. Main coefficient theorems

### Theorem SR-A: all even sources on an edge of a unique simple cycle

Under (SR3), for every even \(A\subset V\), (SR2) holds at every finite nonnegative choice of couplings.

When \(\Gamma\setminus e\) has a unique \(u\)--\(v\) path and the projected set \(S\) in (SR14) is nonempty, the sum can be restricted to source pairs with one source in the leftmost odd block and one source in the rightmost odd block.

**Proof in the unique-path case.** It suffices to set \(J_e=0\), by (SR5)--(SR6). If \(S=\varnothing\), (SR14) gives \(C_e(A)=0\). Otherwise let \(p_\ell,p_r\) be its extreme vertices. Both \(A_\ell,A_r\) are odd, and \(\ell<r\).

For \(a\in A_\ell\), \(b\in A_r\), the two-source conditional amplitudes are \(G_{B_\ell}(p_\ell a)\) and \(G_{B_r}(p_r b)\). Removing \(a,b\) from \(A\) changes these two block parities from odd to even. Thus, with \(R=\prod_{k\ne\ell,r}q_k\), the sum over just these actual source pairs is exactly
\[
\begin{split}
&\sum_{a\in A_\ell,\ b\in A_r}
C_{e,0}(ab)G^0_{A\setminus\{a,b\}}\\
&\quad=
R\,C^{\rm path}_{e,0}(p_\ell p_r)
G^{\rm path}_{S\setminus\{p_\ell,p_r\}}\\
&\qquad\quad\times
\left[\sum_{a\in A_\ell}
G_{B_\ell}(p_\ell a)G_{B_\ell}(A_\ell\setminus\{a\})\right]
\left[\sum_{b\in A_r}
G_{B_r}(p_r b)G_{B_r}(A_r\setminus\{b\})\right].
\end{split}
\tag{SR15}
\]
Each square bracket is at least the corresponding \(q_\ell\) or \(q_r\) by (SR7). All factors are nonnegative, including \(R\) when some amplitudes vanish. Apply (SR10) to the path factors and then (SR14). The result is at least \(C_{e,0}(A)\). Adding the unused nonnegative source-pair terms proves (SR2).

**The no-path case.** Here \(e\) joins two independent components \(L,R\) when its coefficient is zero. If the source counts on both sides are even, \(C_{e,0}(A)=0\). If both are odd, then
\[
C_{e,0}(A)=
G_L(A_L\triangle\{u\})G_R(A_R\triangle\{v\}).
\]
The sum over cross pairs factors into the two sums in (SR7), so it dominates this product. The edge-removal factor transfers the result to arbitrary \(J_e\). Sources in other components are handled as after (SR14). This is the previously established bridge argument, included to make the structural theorem complete. \(\square\)

### Theorem SR-B: one endpoint in the source needs only its source pairs

Assume (SR3), and let \(A\) be even with \(u\in A\). Then
\[
\boxed{\quad
C_e(A)\le
\sum_{a\in A\setminus\{u\}}C_e(ua)
G_{A\setminus\{u,a\}} .
\quad}
\tag{SR16}
\]
The result includes the requested exactly-one-endpoint case \(v\notin A\). It also allows \(v\in A\), although that case already has an arbitrary-graph proof in the preceding batch.

**Proof in the unique-path case.** Work at \(J_e=0\). The parity projection need not retain \(p_0=u\): the block \(B_0\) can contain further sources. The exact identity that prevents this from being a problem is
\[
q_0(A_0\setminus\{u\})=q_0(A_0).
\tag{SR17}
\]
If \(|A_0|\) is odd, both sides are \(G_{B_0}(A_0\setminus\{u\})\); if it is even, both sides are \(G_{B_0}(A_0)\).

If \(S=\varnothing\), the left side of (SR16) vanishes. Otherwise choose its rightmost vertex \(p_r\), with \(r\ge1\). For \(a\in A_r\), removing \(u,a\) flips the projected source set to \(S\triangle\{p_0,p_r\}\). The pair \(\{u,a\}\) has amplitude \(1\) at \(B_0\), amplitude \(G_{B_r}(p_ra)\) at \(B_r\), and projected pair \(\{p_0,p_r\}\). Hence
\[
\begin{split}
&\sum_{a\in A_r}C_{e,0}(ua)G^0_{A\setminus\{u,a\}}\\
&\quad=
\Big(\prod_{k\ne r}q_k\Big)
C^{\rm path}_{e,0}(p_0p_r)
G^{\rm path}_{S\triangle\{p_0,p_r\}}\\
&\qquad\quad\times
\sum_{a\in A_r}G_{B_r}(p_ra)G_{B_r}(A_r\setminus\{a\}).
\end{split}
\tag{SR18}
\]
Apply (SR7) to the last sum and (SR11) to the path factors. This dominates (SR14). Every pair used contains the actual source \(u\), even when the projected parity at \(p_0\) is even. Unused terms in (SR16) are nonnegative. Transfer to \(J_e\ge0\) by (SR5)--(SR6).

For a bridge, the only nonzero parity case has odd source counts in the two blocks. Since \(u\in A_L\), the \(a=u\) term already gives equality in the left block pairing sum (SR7). Retain this term and sum the right source only. This gives (SR16), again before and after edge insertion. \(\square\)

### Corollary SR-C: a single pair suffices when the deleted graph is a tree

If the component of \(u,v\) in \(\Gamma\setminus e\) is a tree, then for every nonempty even \(A\) in that component there is an actual source pair \(\{i,j\}\subset A\) such that
\[
C_e(A)\le C_e(ij)G_{A\setminus\{i,j\}}.
\tag{SR19}
\]
If \(u\in A\), one may take \(i=u\).

To verify the stronger assertion directly, let \(F\) be the unique parity edge set of \(A\) in the deleted tree, \(P\) its \(u\)--\(v\) path, and \(T=F\cap P\). At \(J_e=0\),
\[
C_e(A)=t_{F\setminus P}t_{P\setminus F}(1-t_T^2).
\tag{SR20}
\]
If \(T=\varnothing\), the left side is zero. Otherwise take the left endpoint of the first edge of \(T\) and the right endpoint of the last edge of \(T\), in the \(u\)-to-\(v\) order. Cutting the first edge from the parity forest leaves an odd number of \(A\)-marks on its left side; one can reach one of them, \(i\), from that endpoint using only \(F\)-edges off \(P\). The same argument at the last edge produces a mark \(j\) on the right. These marks are distinct. Their tree path \(Q\) satisfies
\[
Q\setminus P\subset F,\qquad T\subset Q\cap P.
\]
If \(u\in A\), replace the left mark by \(u\); these two inclusions still hold. The unique-path geometry of the tree is what ensures that the chosen off-path segments cannot return to a different vertex of \(P\).

Because the parity set of \(A\setminus\{i,j\}\) is \(F\triangle Q\), direct multiplication gives
\[
C_{e,0}(ij)G^0_{A\setminus\{i,j\}}
=t_{F\setminus P}t_{P\setminus F}(1-t_{Q\cap P}^2)
\ge C_{e,0}(A).
\tag{SR21}
\]
All identities remain valid at zero transmissions. The common edge-removal factor gives (SR19) at positive \(J_e\). The assertion for additional independent even-source components follows by multiplying their moments, as before.

## 6. Actual real fields with arbitrary source support

Let the fixed ambient graph satisfy (SR3) for the edge under consideration, and put nonnegative fields \(h_i\) on any finite set \(Q\subset V\). No cardinality bound is imposed on \(Q\). Set \(r_i=\tanh h_i\), \(r_A=\prod_{i\in A}r_i\), and
\[
Z_Q^*=\sum_{\substack{A\subset Q\\|A|\ {\rm even}}}r_A G_A.
\]
The usual \(\prod_i\cosh h_i\) factor cancels in the edge expectation, giving the exact formula
\[
\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}-G_{uv}
=\frac{\sum_{A\subset Q,\ |A|\ {\rm even}}r_A C_e(A)}
{Z_Q^*}.
\tag{SR22}
\]
Apply Theorem SR-A to every coefficient, keeping the full denominator. Reindex by the chosen unordered pair:
\[
\begin{split}
\sum_A r_A C_e(A)
&\le\sum_{\{i,j\}\subset Q}r_ir_j C_e(ij)
\sum_{\substack{B\subset Q\setminus\{i,j\}\\|B|\ {\rm even}}}r_B G_B\\
&\le Z_Q^*\sum_{\{i,j\}\subset Q}r_ir_j C_e(ij).
\end{split}
\]
The second step uses only nonnegativity and the inclusion of these terms in \(Z_Q^*\). Therefore
\[
0\le\langle\sigma_u\sigma_v\rangle_{\boldsymbol h}-G_{uv}
\le \sum_{\{i,j\}\subset Q}\tanh h_i\,\tanh h_j\,C_e(ij).
\tag{SR23}
\]
This is an actual-field inequality, not a Taylor approximation. It does not follow merely from a six-source result; it uses the all-even-source theorem proved above.

For \(M_w=\sum_iw_i\sigma_i\), \(w_i\ge0\), and \(h\in\mathbb R\), global spin-flip symmetry and \(|\tanh(hw_i)|\le |h|w_i\) yield
\[
0\le \partial_{J_e}
\log\langle e^{hM_w}\rangle
\le \frac{h^2}{2}\,\partial_{J_e}\operatorname{Var}_0(M_w).
\tag{SR24}
\]
Indeed \(\partial_{J_e}\operatorname{Var}_0(M_w)
 =2\sum_{i<j}w_iw_j C_e(ij)\); diagonal spin squares are constant.

More generally, let \(J^-\le J^+\) coordinatewise on one fixed finite ambient graph, and assume every edge whose coefficient changes belongs to at most one simple cycle of that ambient graph. Other edges and their blocks may be arbitrary. Integrate (SR23) along any coordinatewise nondecreasing, piecewise smooth coupling path from \(J^-\) to \(J^+\). One obtains
\[
0\le p_+(\boldsymbol h)-p_-(\boldsymbol h)
\le\sum_{i<j}\tanh h_i\,\tanh h_j
\bigl(G^+_{ij}-G^-_{ij}\bigr),
\quad \boldsymbol h\ge0,
\tag{SR25}
\]
where \(p_J(\boldsymbol h)=\log\langle e^{\sum_i h_i\sigma_i}\rangle_J\).
In particular, writing \(V_\pm=\operatorname{Var}_{J^\pm,0}(M_w)\),
\[
\boxed{\quad
0\le p_+(hw)-p_-(hw)
\le \tfrac12h^2(V_+-V_-),
\qquad h\in\mathbb R .
\quad}
\tag{SR26}
\]
This statement allows all vertices to carry a positive field. No claim about the derivative with respect to \(h\) is inferred by differentiating the pressure bound.

## 7. What remains of the general one-overlap problem

Let \(u\in A\), \(v\notin A\), and \(B=A\setminus\{u\}\), so \(B\) is odd. Pinning \(\sigma_u=+1\) converts the original zero-field pair ferromagnet into a pair ferromagnet on the remaining sites with nonnegative fields \(J_{ux}\). Direct spin-flip conditioning gives
\[
C_e(A)=\operatorname{Cov}^{u+}(\sigma_v,\sigma_B),
\tag{SR27}
\]
and the source pairs containing \(u\) become
\[
C_e(ui)G_{A\setminus\{u,i\}}
=\operatorname{Cov}^{u+}(\sigma_v,\sigma_i)
\left\langle\sigma_{B\setminus\{i\}}\right\rangle^{u+}.
\tag{SR28}
\]
Thus the following would be a sufficient general strengthening:
\[
\operatorname{Cov}_{\boldsymbol h}(\sigma_v,\sigma_B)
\ \stackrel{?}{\le}\
\sum_{i\in B}\operatorname{Cov}_{\boldsymbol h}(\sigma_v,\sigma_i)
\left\langle\sigma_{B\setminus\{i\}}\right\rangle_{\boldsymbol h},
\qquad \boldsymbol h\ge0,\ |B|\text{ odd}.
\tag{SR29}
\]
Theorems SR-A and SR-B prove the required original zero-field statement in the structural scope (SR3). They do not prove (SR29) for an arbitrary positive-field pair ferromagnet.

Ordinary GHS gives useful bounds for actual magnetization increments under ordered positive fields. It does not, by itself, extract the squarefree coefficients of a partition-function ratio. Likewise (SR7) has raw \(G_{vi}\), whereas (SR29) needs connected \(\operatorname{Cov}(\sigma_v,\sigma_i)\). Replacing one by the other is not justified.

The source audit by patch_response in work/gaussian-response-source.md obtained and read the original Newman 1975 paper; its raw Gaussian domination and its inequalities with powers of the unnormalized partition sum do not supply general (SR29) or EF13. This manuscript adopts no stronger claim from that source.

In the current representation of (SR27), after using the pinned vertex as a ghost, the component of \(v\) must avoid the ghost. It then contains an odd number of \(B\)-marks, which suggests selecting one of them. However the right side of (SR29) contains a further correlation and thus an additional current. A recoloring must preserve the ghost-avoidance event after that current is included. No legal injection with this property is supplied here. In the proved class, exact block conditioning replaces that unresolved three-current step.

The smallest remaining topology for a prospective edge has two pre-existing internally disjoint routes between its endpoints; insertion of the edge makes it belong to several simple cycles. The path projection proof does not apply to that topology because different port spins no longer separate all internal blocks.

## 8. Original-model scale significance and its limit

The actual-pressure theorem is uniform in source support and graph size, but the original cubic critical graph has many overlapping cycles and does not satisfy (SR3) for a typical interior edge. It cannot be inserted directly into the original-model comparison merely by summing microscopic edges.

There is also a separate reason why a whole cactus restriction is not a macroscopic positive-amplitude model. The independent proofs of multi_terminal in work/collective-clock-response.md, Theorems CCR10--CCR12, give, for any finite nearest-neighbor subgraph \(H\subset\mathbb Z^3\) whose positive-coupling blocks are single edges or simple cycles, and \(0\le J_e\le\beta_c\),
\[
G_H(x,y)\le \rho^{d_H(x,y)}
\le \rho^{|x-y|_1},\qquad
\rho=\tanh(2\beta_c)<1,
\]
\[
\sup_x\sum_yG_H(x,y)\le
\left(\frac{1+\rho}{1-\rho}\right)^3=e^{12\beta_c}.
\tag{SR30}
\]
Those bounds allow arbitrary numbers and lengths of cycles and arbitrary finite free outer depth.

For the fixed actual source \(f\ge0\), \(f\in C_c^\infty(\mathbb R^3)\), \(f\not\equiv0\), the original critical variance satisfies
\[
V_N=\operatorname{Var}_{\mathbb Z^3,\beta_c}
\left(\sum_xf(x/N)\sigma_x\right)
\asymp_f N^3\chi_{\lceil N\rceil}.
\]
For all sufficiently large real \(N\), all such finite \(H\), and all source restrictions \(0\le u_N(x)\le f(x/N)\), CCR12 consequently gives
\[
\frac{\operatorname{Var}_H(M_{u_N})}{V_N}
\le \frac{C_f}{\chi_{\lceil N\rceil}},
\qquad
\frac{-\kappa_{4,H}(M_{u_N})}{V_N^2}
\le \frac{C_f}{\chi_{\lceil N\rceil}^{\,2}}\longrightarrow0.
\tag{SR31}
\]
The lattice source, the ceiling convention and the original-model normalization are unchanged. The full CCR10--CCR12 statements and proofs were read and independently reconstructed: articulation conditioning gives the product law, the two-arc formula and convexity of \(\log\cosh\) give the stated exponential rate, and the lattice sum gives the variance bound. Equations (SR30)--(SR31) are credited to multi_terminal's separate manuscript, whose designated joint review remains a separate gate.

This identifies the scope of the new coefficient theorem: arbitrary positive-source response is controlled exactly for isolated cycle blocks, while an original-variance-retaining positive mechanism must involve more collective loop structure. No original normalized fourth-cumulant lower bound, normalized Lee--Yang first-zero bound, conformal covariance, or unique full scaling limit is claimed.

## 9. One new exact diagnostic, not a proof

The independently retained files are:

- tools/six-source-response-probe.py;
- output/six-source-response-probe.json.

They test the one-overlap case with seven visible spins, source set \(A=\{0,1,2,3,4,5\}\), prospective edge \(e=\{0,6\}\), and \(J_e=0\). This tests a different scope from the old eight-spin, disjoint-port, 3,500-case search, which was not rerun.

The concrete risk tested was that the five terms in (SR16), suggested by the pin-plus reduction, might already fail when exactly one endpoint is a source. Both the five-term strengthening and the full fifteen-term EF13 inequality were compared.

Seed 3399006 and the complete sampling rule are stored in the script. There were 1,600 trials. Every nonzero transmission was an integer divided by 100; complete enumeration of all 128 configurations with integer weights \(\prod_b(100+a_b\sigma_{b_1}\sigma_{b_2})\), followed by an integer Walsh transform, gave all unnormalized moments. Each difference was multiplied by the same strictly positive \(Z^3\). No floating-point comparison was used.

No counterexample was found to either inequality in those 1,600 finite probes. This proves no arbitrary-coupling seven-spin theorem and no arbitrary-graph statement. The output is retained to prevent repeating the same search without a new structural reason.

## 10. Continuation record

The new positive result is Theorems SR-A and SR-B, with the actual full-field consequences (SR23)--(SR26). They require neither a higher-cumulant sign hypothesis nor a conjectural multi-current switching. The preceding bridge result is reused only for the no-path endpoint of the structural theorem. Zero couplings and zero block amplitudes are handled without division.

The exact next missing input is EF13, or a sufficient actual full-denominator field bound, for response edges lying in multiple simple cycles. In the exactly-one-endpoint case, (SR29) is a stronger sufficient candidate but remains unproved. A failure of that stronger candidate would not automatically disprove full EF13; a failure of a single EF13 coefficient would likewise not automatically disprove the actual-field ratio in (SR22). Any continuation must keep those three levels distinct.
