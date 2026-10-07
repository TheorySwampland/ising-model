# Dense allocation review

Research date: 2026-10-08. Independently reviewed [allocation-dense-model.md](../work/allocation-dense-model.md), SHA-256 \(\texttt{8156155aca268549caed05f5fc8b3d64790f111cc1128e786358c35426a0bd62}\). The written identities, lower inequalities, finite constants, and stated scope pass. No substantive correction is required. The final editorial additions make the positivity convention explicit and link this review; both were checked. Equation (9) consistently uses \(u_x\) in its definition and in \(a_j\), with no \(\nu_x/u_x\) mismatch.

## General projection

For the overlap law, \(\mathbb E\xi_z=0\), \(\mathbb E[\xi_u\xi_v]=G(u,v)^2\), and

\[
\mathbb E[Q\xi_z]
=\mathbb E[M(\sigma)M(\tau)\sigma_z\tau_z]
=\mu(M\sigma_z)^2=b_z.
\]

Every overlap pattern has positive probability at finite couplings. Hence \(K\) is positive definite, and projection onto its coordinate span gives \(\mathbb E Q^2\ge b^{\mathsf T}K^{-1}b\). The row-sum eigenvalue bound yields equation (4), with precisely the factor \(2\) and the retained subtraction \(\mathbb E_\nu[E^2/P]\). No unproved sign for a residual covariance is used.

## Mixed normalization

Write \(C_{jk}=\mu(M_jM_k)\) and \(W=\mu(M_1M_2M_3M_4)\). Direct replica expansion gives

\[
\mathbb E[s_1s_2d_3d_4]
=\frac{W+C_{12}C_{34}-C_{13}C_{24}-C_{14}C_{23}}8.
\]

Since \(\mathbb E[s_1s_2]=C_{12}/2\) and \(\mathbb E[d_3d_4]=C_{34}/2\), the covariance is \(\kappa_{1234}/8\). Conditional independence of the two allocation colors therefore gives

\[
\operatorname{Cov}(F_{12},H_{34})=-\kappa_{1234}/8.
\]

Conditioning further on the block gives centered means \((A_{12}+E_{12})/(2P)\) and \((A_{34}-E_{34})/(2P)\). The overlap density \(P\) and both \(E\) numerators are even under \(\xi\mapsto-\xi\); both \(A\) numerators are odd. Thus the two cross terms integrate to zero. Multiplying the resulting conditional covariance by \(8\) proves the coefficient \(2\) in equation (14).

## Source factorization

For the star, put \(Y_j=\sum_{x\in X_j}w_{j,x}\epsilon_x\). Then \(M_j=\sigma_0Y_j\), and the four \(Y_j\) are independent because the source groups are disjoint. Their means are \(a_j\). Therefore the mixed fourth moment is \(\prod_j a_j\), each pairing contributes the same product, and \(-\kappa_{1234}=2\prod_j a_j\).

For even pivot \(S\), the variable \(\sigma_S\) depends only on pivot edges, while \(M_jM_k=Y_jY_k\) depends only on source edges. The mixed even covariance is exactly zero. For odd \(S\), \(\mu(M_j\sigma_S)=a_j\prod_{i\in S}t_i\). These facts establish all four independent source sums, \(A_{jk}=a_ja_kA_0\), \(E_{jk}=0\), and the exact certificate \(2(\prod_j a_j)I_B\).

## Four-vertex counterexample

The source marginal on \(x-y\) is unaffected by summing its pendant pivots. Direct expansion gives \(-\kappa_4(\sigma_x+\sigma_y)=4(1+r)(1+3r)\), \(g_u=g_v=(1+r)t\), \(q=rt^2\), and \(T=2t^2(1-r^2)\).

On a two-bit cube every odd function is in the linear span of the two coordinates. Thus the odd projection is exact, rather than merely a lower bound. Averaging \(1/(1+q^2\xi_u\xi_v)\) gives the even loss \(2q^2T^2/(1-q^4)\).

At \(r=1/2\), \(t=49/50\), exact rational arithmetic gives

\[
2b^{\mathsf T}K^{-1}b
=\frac{466948881}{30764801}
\approx15.1780237746>15,
\]

\[
\frac{2q^2T^2}{1-q^4}
=\frac{199397583417606}{197255689810133}
\approx1.0108584630,
\qquad C_B\approx14.1671653116.
\]

The displayed threshold \(t^4>10/11\) is correct. All couplings are finite and positive, and the source sites and pivots are disjoint.

## Finite constant

The linear-projection and posterior-update proofs of equation (16) are correct. For equal \(r_i=N^{-1}\),

\[
L_B=\frac{m}{N^2-1},
\qquad
\frac{L_B}{1+L_B}=\frac{m}{N^2+m-1}.
\]

The inequality \(\min(1,x)\le2x/(1+x)\) proves equation (19). The additive four-leg sum is \(m(\prod_j a_j)/N^2\), so multiplying it by \(2/[1+(m-1)/N^2]\) produces exactly the lower bound in equation (20). For \(m\le N^2\) that multiplier exceeds \(1\); at \(m=N^2\), the information lower bound is \(N^2/(2N^2-1)>1/2\).

The pivot spin correlations are \(N^{-1}\), so \(s_B=(m-1)/N\) and \(\eta_B=m(m-1)/(2N^2)\). Both diverge when \(m/N\to\infty\). When \(m/N^2\to\infty\), the information lower bound tends to \(1\), proving saturation. The construction correctly disclaims any direct extension to the homogeneous cubic lattice.

All formulas also hold for degenerate zero source weights or couplings. The phrase “captured fraction” refers to \(I_B\); interpreting a strict fraction of a positive numerical deficit presupposes \(\prod_j a_j>0\). Choosing positive source means already supplies every claimed obstruction, so this is a harmless degeneracy convention, not a defect.

## Verification

In addition to the symbolic checks above, exact finite-state summation was run on an eight-vertex star with four disjoint source leaves, three unequal pivot couplings, and unequal positive source weights. Summing both replicas directly over their \(256^2\) state pairs gave

\[
-\kappa_{1234}=0.03193344000000001,\qquad
8\operatorname{Cov}(\mathbb E[F_{12}\mid\xi_B],
                    \mathbb E[H_{34}\mid\xi_B])
=0.013886381114357946.
\]

The independent formula \(2(\prod_j a_j)I_B\) gave \(0.013886381114357966\). The largest error among the conditional-mean identities was \(2.9\times10^{-15}\). Numerical enumeration supplements the proofs and is not needed for their validity.
