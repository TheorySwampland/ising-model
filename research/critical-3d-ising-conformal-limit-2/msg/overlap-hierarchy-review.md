# Review of the overlap hierarchy obstruction

Date: 2026-10-06. Independent review of [the overlap hierarchy](overlap-hierarchy-obstruction.md), equations (1)–(28). **Verdict: pass.** The argument proves that \(\mathbb E m(q)^2/\kappa\) is unbounded over actual finite vertex-transitive zero-field ferromagnets with uniform positive sources. In particular, it refutes the stronger sufficient criterion \(\mathbb E m^2\le3\kappa\). It does not refute the inverse-bubble inequality with coefficient \(1/3\).

The review includes a direct reconstruction of the overlap identity, tilted overlap law, projection matrix, cooling coefficient, and finite induction. The complete [accepted block hierarchy](critical-block-hierarchy.md) was read to check the fixed-base auxiliary-field and fourth-defect inputs. A separate independent audit checked the overlap identity and all mixed-moment limits needed for the projection.

## Exact overlap calculation

Equation (3) is the normalized overlap probability. For fixed \(q\), the bijection \(\tau_i=q_i\sigma_i\) changes the two-replica interaction into
\[
 \sum_{i<j}K_{ij}(1+q_iq_j)\sigma_i\sigma_j.
\]
The two sign sectors have no interaction between them and carry doubled original couplings internally. Their partition functions therefore multiply, with denominator \(Z_H^2\). There is no omitted overlap-dependent normalizer.

The two sector magnetizations \(X,Y\) are independent and centered conditionally on \(q\). Thus
\[
 \mathbb E[(X+Y)^4-(X+Y)^2(X-Y)^2\mid q]=8uv,
 \qquad d^2-m^2=4uv.
\]
Averaging the first identity uses independence of the original replicas to identify \(\mathbb E[M_\sigma^2M_\tau^2]=V^2\). It gives (5), and then
\[
 \operatorname{Var}(d)=\mathbb E m^2-\kappa.
\]
The transformation \(q\mapsto-q\) preserves the overlap law, reverses \(m\), and preserves \(d\), proving the remaining means and covariance in (6). Consequently \(r\ge1\) when \(\kappa>0\).

Substituting the two sector fourth defects into the conditional fourth moment also gives (7), including its factor \(2\). The three inequalities listed after that equation are indeed equivalent. Their corresponding ratios all become unbounded when \(r\) does.

## Actual block law and moment passage

The square tilt (8) adds \(J_n/n\) to every distinct spin pair, including pairs within a base copy. It therefore defines a finite ferromagnetic Ising model and preserves vertex transitivity. The accepted block argument supplies (9)–(11) with the whole finite base and cooling parameter fixed. It does not require a uniform saddle estimate over successive bases.

Conditional on the two independent auxiliary fields, the two replicas factor across base blocks. Within one block, the exact overlap law is (12). In particular, its denominator retains both base field partition functions. The degree-two expansion is
\[
 \frac{p_{h_1,h_2}(q)}{p_0(q)}
 =1+h_1h_2m(q)
   +\frac{h_1^2+h_2^2}{2}[d(q)-V]
   +O_H((|h_1|+|h_2|)^4).
\]
Using (6) in this density expansion gives precisely the two mean shifts in (14). The conditional score covariance approaches \(\operatorname{diag}(\kappa r,\kappa(r-1))\).

The mixed-moment assertion in (16) is justified, not merely a formal conditional central limit approximation. For each fixed base, the score values range over a finite set. Conditional centered normalized sums therefore have uniformly bounded moments of every fixed order. Their moments are given by covariance pairings plus terms involving normalized cumulants of order at least three, which vanish as \(n\to\infty\). The conditional covariance converges to its value at zero field because the auxiliary fields tend to zero.

The conditional means satisfy the global bounds stated in the draft: the local quadratic expansion extends globally using boundedness of the score expectations away from zero. Its fourth-order remainder similarly extends to a global \(C_H(|h_1|+|h_2|)^4\) bound. Since \(h_i=n^{-1/4}\kappa^{-1/4}X_{i,n}\), the normalized remainder tends to zero in every fixed \(L^p\). The accepted all-moment bounds for \(X_{i,n}\) control products of the mean shifts and centered score moments. This proves the required joint moment convergence and the independence of the limiting Gaussian noises from \(X_1,X_2\).

Finally, (9) and Hölder allow replacement of the auxiliary-field product by the normalized global magnetization product in all projection cross-moments. No independence of this vanishing replacement error from the scores is required. Equivalently, conditioning on the auxiliary field and using bounded block magnetizations gives an \(O(n^{-1/4})\) error in each fixed \(L^p\).

At \(r=1\), the second score would have a zero denominator. The draft correctly uses \(d\equiv V\) and retains only the first score. The continuous matrix formula at that endpoint is interpreted as the one-feature bound, not as an additional observed Gaussian statistic.

## Projection and cooling coefficient

Both finite features in (17) are functions of the full output overlap and have mean zero by global reversal of one replica. Projection onto their span is consequently bounded by the squared norm of the full conditional expectation. The scaling factor is exactly \(n^3V^4/\kappa\). Together with (11), this proves the direction and normalization of the lower bound (21) once the finite Gram matrix converges.

Direct calculation from the independent Gaussian noises gives all entries in (20). In particular,
\[
 \mathbb E[U^2(bH_c+N_2)]=a^2b\,d_*,
 \qquad
 \mathbb E[U^2(bH_c+N_2)^2]
 =1+a^2v+b^2h+a^2b^2e_*.
\]
The component \(UN_2\) is orthogonal to \(U\) and \(UbH_c\); its positive variance, together with \(\mathbb E U^2>0\), makes the Gram matrix positive definite. This orthogonality does not require the product \(UN_2\) to be independent of \(U\).

For an additional check on the highest moment used in the matrix,
\[
 e_*=\frac12u\,\mathbb E Z^6
       +\frac12(\mathbb E Z^4)^2
       -2u^2\mathbb E Z^4+u^4.
\]
At \(\epsilon=0\), the Gaussian moments \(u=1\), \(\mathbb E Z^4=3\), and \(\mathbb E Z^6=15\) give \(e_*=7\). Thus the finite mixed-moment input established above covers every Gram entry and cross-moment; convergence of posterior conditional expectations is unnecessary.

The controlled Gaussian expansion in (22) and the matrix entries imply, independently term by term,
\[
 \frac{z_1^2}{C_{11}}
 =r\epsilon-r(4+r)\epsilon^2+O_R(\epsilon^3),
 \qquad
 \frac{z_2^2}{C_{22}}
 =4r(r-1)\epsilon^2+O_R(\epsilon^3).
\]
The off-diagonal correction begins at order \(\epsilon^3\). Summing and dividing by \(k_A=\epsilon^2(1-7\epsilon+O(\epsilon^2))\) therefore gives
\[
 \Phi_A(r)
 =r+r(3r-1)\epsilon+O_R(\epsilon^2).
\]
This confirms the coefficient in (24), including the contribution from the second score. The first score alone would give \(r+r(3-r)\epsilon\) at this order.

All remainder claims used here are uniform on each fixed interval \(1\le r\le R\). The tilted Gaussian moment expansions have controlled remainders, and the Gram matrix tends uniformly to the identity. There is no inverse-matrix singularity as \(r\downarrow1\).

## Finite induction and scope

The lower bound, without an equality or upper recurrence, is sufficient for the claimed construction. Fix a finite target \(R\), then choose one finite \(A=A(R)\) so that (25) holds uniformly on \([1,R]\). Once an entire finite base has been selected, (11) and (21) allow a sufficiently large finite copy number satisfying (26). If the resulting ratio exceeds \(R\), the construction is complete. Otherwise its increment is at least \(\epsilon/2\), and it remains inside the interval where the same bound applies.

The stated maximum number of enlargements exceeds \(2(R-1)/\epsilon\), so termination with \(r>R\) follows. No upper control on an overshooting output is needed. Each new finite block is fixed before its own asymptotic estimate is used, and no convergence rate uniform over different blocks is assumed. The separate fixed-\(A\) Jensen ceiling \(q_A^2/k_A\sim A^2\) is correctly retained; unboundedness is obtained by allowing the cooling parameter to depend on the target.

Finally, (28) is the exact linear-overlap projection identity. The finite overlap law has full support, so the Gram matrix of the coordinate functions \(q_i\) is positive definite. Its cross-vector with \(m\) is \(f_i=(\mathbb E[M\sigma_i])^2\). Therefore the inverse-bubble quadratic form is bounded above by \(\mathbb E m^2\). Unboundedness of the latter relative to \(\kappa\) disproves the proposed stronger criterion, while leaving the coefficient-\(1/3\) inverse-bubble question open. The restriction to finite models with growing degree and variable couplings is explicit and essential to the stated scope.
