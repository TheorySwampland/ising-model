# Narrow reconnaissance: signs after one inverse covariance

**Unit:** Ising 3.3.9. **Author:** /root/survey_structure.
**Status:** exploration, with an elementary subclass proof; no designated nonauthor review.
No remote writes, peer changes, Forum posts or cube reruns were made.

## Question and present conclusion

For a finite connected zero-field ferromagnetic pair Ising model, let \(G\) be the full spin covariance matrix, \(Q=G^{-1}\), and let \(B\) be a set of \(2m-1\) distinct source vertices. Does
\[
(-1)^{m-1}Q\,U_{2m}(\cdot,B)\ge0
\tag{AT1}
\]
hold at every free coordinate, retaining its occurrence when it repeats a vertex of \(B\)?

This scoped reconnaissance did not locate a verified general theorem giving AT1 and did not produce an exact finite ferromagnetic counterexample. Its finite numerical samples cannot decide the question. An exact all-order formula below proves AT1 for every finite star with arbitrary positive finite edge couplings.

The all-coupling finite-cube certificate therefore remains a graph-specific result. Neither the literature located here nor this numerical sample removes its graph hypothesis.

## Literature correction and exact logical boundary

Shlosman's original mixed-cumulant sign theorem states
\[
(-1)^{m-1}U_{2m}(x_1,\ldots,x_{2m})\ge0.
\]
Reference: S. B. Shlosman, *Signs of the Ising model Ursell functions*, Communications in Mathematical Physics 102(4), 679–686 (1986). This is the all-mixed sign statement recalled in equation (6) of [Camia–Jiang–Newman, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2) and in [Borgnia–Chung–Shapiro, Appendix A](https://arxiv.org/html/2609.25348v1#A1). It is stronger than a single-probe Lee–Yang sign rule. The 1986 proof was not re-audited here.

CJN additionally asserts coupling monotonicity of signed even Ursell functions in its Theorem 1. My first progress message described that published statement without the necessary source qualification. After root's correction I read the complete base [cumulant-monotonicity audit](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cumulant-monotonicity-audit.md), Git blob 91cb708419e5b4b7b8a2ce66a79022783cfa0ce6, and directly read the entire relevant primary Appendix A.

The CJN proof uses a constrained current-partition sign assertion that fails at \(k=2\): the constrained sum is \(+1\), although its predicted sign is nonpositive. The corresponding unconstrained sum is \(-2\). This invalidates that auxiliary assertion, without disproving the final monotonicity theorem. I therefore do not import coupling monotonicity as a verified tool. No new result in this note or the published cube certificate uses it.

Even a verified monotonicity result for the signed raw vector \(A=(-1)^{m-1}U_{2m}(\cdot,B)\) would not immediately prove AT1 or monotonicity of \(QA\), because
\[
\partial_J(QA)=Q\,\partial_J A-Q(\partial_JG)\,QA.
\tag{AT2}
\]
Neither term has the needed sign from raw mixed-cumulant monotonicity alone. The actual two-spin covariance already shows that \(Q\) is not an order-preserving operator:
\[
G=\begin{pmatrix}1&t\\t&1\end{pmatrix},
\qquad Q=\frac1{1-t^2}\begin{pmatrix}1&-t\\-t&1\end{pmatrix}.
\]
This observation is not a counterexample involving an actual high cumulant.

Searches around direct correlations, inverse susceptibility, inverse covariance and total positivity located no applicable general inverse-covariance cumulant theorem. The no-field discussion of arXiv:1905.00516v3 concerns a different statistical problem. These are search limits, not a claim that AT1 is absent from all literature.

## Exact star formula at every order

Consider a star with center \(0\) and leaf set \(L\), and put
\[
t_i=\tanh J_{0i}\in(0,1),\qquad
c_m=\left.\frac{d^{2m}}{dz^{2m}}\log\cosh z\right|_{z=0}.
\]
The scalar sign is \((-1)^{m-1}c_m>0\). For every distinct odd \(B\subseteq\{0\}\cup L\), \(|B|=2m-1\ge3\),
\[
U_{2m}(\cdot,B)
=c_m\left(\prod_{i\in B\setminus\{0\}}t_i\right)G(\cdot,0),
\qquad
QU_{2m}(\cdot,B)
=c_m\left(\prod_{i\in B\setminus\{0\}}t_i\right)e_0.
\tag{AT3}
\]
The signed tensor is strictly positive at the center and exactly zero at every leaf, at all admissible orders and all positive finite nonuniform edge couplings.

**Proof.** Generate the zero-field star using a uniform sign \(\varepsilon\), independent signs \(\eta_i\) of means \(t_i\), and
\(\sigma_0=\varepsilon,\ \sigma_i=\varepsilon\eta_i\).
The normalized logarithmic moment generating function near zero is
\[
\log Z(h)=
\sum_{i\in L}\left[\log\cosh h_i+\tfrac12\log(1-t_i^2\tanh^2h_i)\right]
+\log\cosh\left(h_0+\sum_{i\in L}\phi_i(h_i)\right),
\]
\[
\phi_i(h)=\operatorname{atanh}(t_i\tanh h),\qquad
\phi_i'(0)=t_i,\quad\phi_i''(0)=0.
\tag{AT4}
\]
Every derivative in question contains at least three distinct source coordinates, so the one-coordinate summands vanish. Each leaf is differentiated at most twice, including the repeated free-coordinate case. Its second derivative can only enter through \(\phi_i'(0)^2\), since \(\phi_i''(0)=0\). The center enters the effective phase linearly.

The free-center derivative equals \(c_m\prod_{i\in B\setminus\{0\}}t_i\). Every free-leaf derivative equals \(t_i\) times that quantity, including when that leaf lies in \(B\). Since \(G_{i0}=t_i\) and \(G_{00}=1\), this proves the first identity in AT3; \(QG=I\) proves the second. No mathematical program is needed for this argument.

This is not yet a general leaf-attachment induction for the distinct-source tensor property: replacing a source leaf by its neighbor can create a repeated source in the core. A distinct-source induction hypothesis alone does not control that new source list.

## Existing degree-three diagnostic and targeted search

I directly read the base [cactus manuscript, equations (19)–(28)](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cactus-zero-response.md), Git blob 5a281c84a2c07358a1143ad453c22246661dc464. The relevant diagnostic is already proved there.

If \(x\) has exactly three positively coupled neighbors \(n_1,n_2,n_3\), write
\[
E[\sigma_x\mid\sigma_{V\setminus\{x\}}]
=\sum_i a_i\sigma_{n_i}-\gamma\sigma_{n_1}\sigma_{n_2}\sigma_{n_3},
\qquad \gamma>0,
\]
\[
R=E[1-m_x^2]>0,\qquad T=-QU_4(\cdot,n_1,n_2,n_3).
\]
The existing exact identity is
\[
R Q_{xy}=-\gamma T_y
\quad\text{for }y\notin\{x,n_1,n_2,n_3\}.
\tag{AT5}
\]
A genuine positive \(Q_{xy}\) at such a nonneighbor would therefore refute the corresponding fourth-tensor sign. This is much cheaper to search than high-order cumulants. It is not a converse for every coordinate of the full row.

The single predefined degree-three run was then performed and stopped:

- Fixed seed 3391621; 400 graphs on seven vertices and 200 on eight.
- Vertex \(0\) has exactly the neighbors \(1,2,3\). Its edge parameters are chosen from \(\{1/5,1/2,4/5\}\).
- The other vertices contain a spanning path, with additional edges at the fixed densities \(0.3,0.6,1\). Their parameters are chosen from \(\{1/20,1/5,1/2,4/5,19/20\}\).
- The parameter is always \(\tanh J_e\). Every realized graph is connected and has finite positive ferromagnetic couplings.
- Only \(Q_{0y}\), \(y\ge4\), was examined. A numerical positive candidate beyond a relative \(10^{-8}\) threshold would have triggered exact Fraction reconstruction of the original moments, the covariance solve, and \(T\), followed by immediate termination if negative.
- All 600 samples completed without such a candidate. The largest raw floating value was approximately \(1.99\times10^{-12}\), which is not an exact-positive result.

No exact reconstruction branch was entered. The search was not enlarged after this predetermined run.

## Earlier bounded numerical observations

Before the degree-three diagnostic was supplied, the separate scratch program amputated_tensor_scout.py completed one fixed-seed run on 155 graphs (80 five-vertex, 50 six-vertex, 25 seven-vertex), each containing a cycle with additional positive edges. It included all admissible distinct three- and five-source sets, and seven-source sets on seven vertices. A targeted call also checked uniform \(K_{2,n}\), \(n=3,4,5,6\), at \(\tanh J=1/4,1/2,3/4\).

Neither run found a negative beyond its candidate threshold. Their most negative floating coordinates were about \(-5.28\times10^{-14}\) and \(-5.71\times10^{-14}\). They are recorded as finite scouting only. No floating positive row was promoted to a certificate; no exact-negative candidate was produced.

The recursive cumulant routine uses occurrence positions and the distinguished-block moment identity. It does not deduplicate repeated free/source occurrences. The exact fallback, if entered, would verify \(Gv=U\) with Fraction arithmetic.

## Meaning for the original research line

No general finite-graph sign theorem, smallest-graph exclusion theorem, or actual counterexample has been established by this reconnaissance. The star formula is a sharp elementary benchmark: a valid general representation must allow exact leaf zeros.

The finite-cube theorem can be used as a block input where separately proved one-vertex gluing applies. This does not supply the sign on general larger boxes, justify a thermodynamic limit of \(Q\), or provide a uniform original-model non-Gaussian amplitude. Arbitrary growing boxes and the original critical scaling-limit target remain unpaid.
