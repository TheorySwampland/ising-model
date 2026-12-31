# The original linear budget on a genuine four-port uniform cycle

Ising 3.3.4; audit_scale; 2026-10-09 UTC. Scratch author manuscript. No independent review is claimed. No previously frozen file or repository file is changed.

On the finite zero-field free Ising square with the same finite ferromagnetic coupling on its four edges, every nonnegative source on its four vertices and every observation window I satisfy
\[
 \boxed{c_I^{-1}s_I\ge0,\qquad
 \mathcal O(c_I,s_I)=L_I=s_I^{\mathsf T}c_I^{-1}s_I\le2\delta.}
 \tag{SQ1}
\]
The source support and observation set may together contain all four vertices. This is therefore a four-port result beyond the preceding three-port hidden-tree reduction. Its proof is an exact covariance and quartet calculation. It does not assert a hidden-tree realization of the square, a result for unequal square edges, an unrestricted cactus gluing theorem, or any critical cubic conclusion.

## 1. Source normalization and the exact finite square

Number the vertices cyclically 1,2,3,4, with only the four cycle edges and no diagonals or external vertices. For \(J>0\) finite put \(t=\tanh J\in(0,1)\). Let \(w_i\ge0\), not all zero, \(X=\sum_iw_i\sigma_i\), \(C=EX^2\), and
\[
 G_{ij}=E\sigma_i\sigma_j,\quad h=Gw,\quad p=h^2,\quad
 c=G\circ G,\quad s=p/C,\quad
 \delta C^2=:K=-\tfrac12\kappa_4(X).
 \tag{SQ2}
\]
The square denotes coordinatewise squaring only in \(p=h^2\). All spin expectations are under the original zero-field pair-interaction law. Independent original replicas give \(q_i=\sigma_i\tau_i\), \(Eq_i=0\), \(Eq_iq_j=c_{ij}\), and \(E[(XX'/C)q_i]=s_i\). Define the original source functions \(m=E(X^2/C\mid q)\) and \(d=E(XX'/C\mid q)\), with the complete original allocation in these conditional expectations.

The signed full-window gain is \(L=p^{\mathsf T}c^{-1}p/C^2\). On I its restriction is \(L_I=s_I^{\mathsf T}c_I^{-1}s_I\), with zero assigned to an empty window. Finite full support gives SPD for all nonempty covariance matrices.

For any entrywise nonnegative SPD c and nonnegative s, peer VO1--VO8 identifies
\[
 \mathcal O(c,s)=\min_{z\ge s}z^{\mathsf T}c^{-1}z
 =\sup_{u\ge0:\ D_ucD_u\preceq I}\sum_i u_i^2s_i^2
 =\max_{a\ge0:\ a^{\mathsf T}ca\le1}(a^{\mathsf T}s)^2.
 \tag{SQ3}
\]
It equals the signed gain if and only if \(c^{-1}s\ge0\). We prove that sign here before identifying the objectives. The constant-two forest theorem is not used as a proof of the square's budget.

## 2. Correlations, spectrum and the precision sign

The even-subgraph expansion has denominator \(1+t^4\). Put
\[
 a:=G_{12}=G_{23}=G_{34}=G_{41}=\frac{t+t^3}{1+t^4},
 \qquad b:=G_{13}=G_{24}=\frac{2t^2}{1+t^4}.
 \tag{SQ4}
\]
The four-spin expectation is also
\[
 E(\sigma_1\sigma_2\sigma_3\sigma_4)=b.
\]
For the latter, the two admissible boundary subgraphs are the opposite-edge pairs, each of weight \(t^2\). All these formulas are at finite t. In particular
\[
 0<b<1,\qquad a^2=\frac{b(1+b)}2.
 \tag{SQ5}
\]
Thus G has first row \((1,a,b,a)\), while c has first row \((1,a^2,b^2,a^2)\). Define
\[
 D=1+b+2b^2.
\]
The orthogonal Fourier eigenspaces of c have eigenvalues
\[
 D \quad\text{on }(1,1,1,1),\qquad
 1-b^2 \quad\text{with multiplicity two},\qquad
 1-b \quad\text{on }(1,-1,1,-1).
 \tag{SQ6}
\]
All are positive. Write \(Q=c^{-1}\). Its adjacent and opposite off-diagonal entries are respectively
\[
 Q_{12}=\frac14\left(\frac1D-\frac1{1-b}\right)<0,\qquad
 Q_{13}=\frac14\left(\frac1D-\frac1{1+b}\right)<0.
 \tag{SQ7}
\]
The opposite formula uses
\(1/(1-b)-2/(1-b^2)=-1/(1+b)\).
Permutation symmetry gives every other off-diagonal entry. Thus Q is an SPD matrix with nonpositive off-diagonal entries; no tree precision formula has been imposed.

## 3. The nonnegative source charge on all four sites

For any labels i,j put
\[
 B_{ij}=G_{\cdot i}\circ G_{\cdot j}.
\]
Then
\[
 p=\sum_iw_i^2B_{ii}+2\sum_{i<j}w_iw_jB_{ij}.
 \tag{SQ8}
\]
Since \(B_{ii}\) is the i-th column of c, \(QB_{ii}=e_i\ge0\). For distinct labels only adjacent and opposite cases are needed.

For an adjacent pair, say 1,2,
\[
 B_{12}=(a,a,ab,ab).
\]
Using the constant eigenspace and the \(1-b^2\) eigenspace in SQ6 gives
\[
 (QB_{12})_1=(QB_{12})_2
 =\frac a2\left(\frac{1+b}{D}+\frac1{1+b}\right)>0,
\]
\[
 (QB_{12})_3=(QB_{12})_4
 =\frac a2\left(\frac{1+b}{D}-\frac1{1+b}\right)
 =\frac{ab(1-b)}{2D(1+b)}>0.
 \tag{SQ9}
\]
For an opposite pair, set \(A=a^2=b(1+b)/2\), so \(B_{13}=(b,A,b,A)\). The constant and alternating eigenspaces give
\[
 (QB_{13})_1=(QB_{13})_3
 =\frac b4\left(\frac{3+b}{D}+1\right)>0,
\]
\[
 (QB_{13})_2=(QB_{13})_4
 =\frac b4\left(\frac{3+b}{D}-1\right)
 =\frac{b(1-b^2)}{2D}>0.
 \tag{SQ10}
\]
All permutations have the same signs. Nonnegative source weights in SQ8 therefore imply
\[
 \boxed{Qp\ge0.}                                      \tag{SQ11}
\]
This is specific to the original source response p; Q is not entrywise nonnegative and is not claimed to preserve arbitrary positive vectors.

## 4. The exact quartet comparison to the original fourth deficit

The new upper bound is proved coefficientwise before summing the nonnegative source weights. For an ordered formal quartet \(i,j,k,l\), including repetitions, write
\[
 k(i,j,k,l)=-\tfrac12\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l),
\]
\[
 e(i,j,k,l)=\frac13\left[
 B_{ij}^{\mathsf T}QB_{kl}
 +B_{ik}^{\mathsf T}QB_{jl}
 +B_{il}^{\mathsf T}QB_{jk}\right].
 \tag{SQ12}
\]
Expansion of the source and symmetrization over its formal labels give exactly
\[
 K=\sum_{i,j,k,l}w_iw_jw_kw_l\,k(i,j,k,l),\qquad
 p^{\mathsf T}Qp=\sum_{i,j,k,l}w_iw_jw_kw_l\,e(i,j,k,l).
 \tag{SQ13}
\]
The three-pairing average does not remove repeated labels; dummy-index symmetry gives the identity also for every repeated multiset.

First establish a pair-vector norm bound, for distinct i,j:
\[
 \boxed{B_{ij}^{\mathsf T}QB_{ij}\le\tfrac52 G_{ij}^2.}
 \tag{SQ14}
\]
For adjacent labels the exact expression is
\[
 B_{12}^{\mathsf T}QB_{12}
 =a^2\left[\frac{(1+b)^2}{D}+\frac{1-b}{1+b}\right].
\]
Since \((1+b)^2/D=1+b(1-b)/D\le5/4\) and \((1-b)/(1+b)\le1\), this is at most \((9/4)a^2\), which is stronger than SQ14.

For opposite labels the exact expression is
\[
 B_{13}^{\mathsf T}QB_{13}
 =\frac{b^2}{4}\left[\frac{(3+b)^2}{D}+1-b\right].
\]
Its difference from the required bound is
\[
 \frac52b^2-B_{13}^{\mathsf T}QB_{13}
 =\frac{b^2}{4D}\,[4b+18b^2+2b^3]\ge0.
 \tag{SQ15}
\]
No parameter approximation is used.

Now treat all repeated-label patterns:

* For iiii, \(k=e=1\).
* For iiij with \(i\ne j\), \(k=e=G_{ij}\), using \(QB_{ii}=e_i\).
* For iijj with \(i\ne j\), \(k=G_{ij}^2\), and
  \[
  e=\tfrac13\left[G_{ij}^2+2B_{ij}^{\mathsf T}QB_{ij}\right]
  \le2G_{ij}^2=2k.
  \]
* For iijk with i,j,k distinct, \(k=G_{ij}G_{ik}\), and
  \[
  e=\tfrac13\left[G_{ij}G_{ik}
                    +2B_{ij}^{\mathsf T}QB_{ik}\right]\le2k.
  \]
  Indeed SPD Cauchy--Schwarz and SQ14 bound the absolute cross inner product by \((5/2)G_{ij}G_{ik}\). The sign of that cross inner product need not be assumed.

These k formulas follow directly by \(\sigma_i^2=1\) and the three-pairing definition of the cumulant. This checks all repeated physical labels in the source expansion.

Only the all-distinct quartet remains. SQ4--SQ5 give
\[
 k(1,2,3,4)=\tfrac12(2a^2+b^2-b)=b^2.
 \tag{SQ16}
\]
The two types of disjoint pair-vector inner products, from SQ6, are
\[
 B_{12}^{\mathsf T}QB_{34}
 =a^2\left[\frac{(1+b)^2}{D}-\frac{1-b}{1+b}\right]
 =\frac{b^2(3+2b+3b^2)}{2D},
\]
\[
 B_{13}^{\mathsf T}QB_{24}
 =\frac{b^2}{4}\left[\frac{(3+b)^2}{D}-(1-b)\right]
 =\frac{b^2(4+3b+b^3)}{2D}.
\]
The third pairing equals the first by symmetry. Consequently
\[
 e(1,2,3,4)=\frac{b^2(10+7b+6b^2+b^3)}{6D}.
\]
In particular
\[
 2k-e
 =\frac{b^2}{6D}(2+5b+18b^2-b^3)>0
       \qquad(0<b<1).                              \tag{SQ17}
\]
The last polynomial is positive because \(18b^2-b^3\ge17b^2\).

All possible formal quartet patterns have now been handled. Multiply \(e\le2k\) by the nonnegative original source weights in SQ13 to obtain
\[
 \boxed{p^{\mathsf T}Qp\le2K,\qquad L\le2\delta.}    \tag{SQ18}
\]
The full source quartic is kept; there is no replacement of the physical deficit by a function inferred from c. In particular SQ16 uses the actual four-spin expectation b.

## 5. Every observation window and the exact nonnegative optimum

For \(I\subset\{1,2,3,4\}\), let \(J\) be its complement and \(r=Qp\ge0\). Every nonempty \(Q_{JJ}\) is SPD with nonpositive off-diagonal entries, so \(Q_{JJ}^{-1}\ge0\) entrywise. One direct proof takes \(\lambda\ge\lambda_{\max}(Q_{JJ})\), expands its inverse as the convergent series in \((\lambda\mathrm{Id}-Q_{JJ})/\lambda\), and uses entrywise nonnegativity of that matrix.

The block equation \(Qp=r\) and the Schur complement give
\[
 c_I^{-1}p_I=r_I-Q_{IJ}Q_{JJ}^{-1}r_J\ge0.
 \tag{SQ19}
\]
The full source is retained in p and r, including its sites outside I. Empty blocks are handled by omitting their term. Projection monotonicity gives \(L_I\le L\); dividing SQ19 by the original C and applying SQ3 proves SQ1.

The normalized nonnegative optimizer, when \(L_I>0\), is
\[
 a_*=\frac{c_I^{-1}s_I}{\sqrt{L_I}},\qquad
 u_i^2=\frac{(c_I^{-1}s_I)_i}{s_i}\quad(s_i>0),
 \qquad u_i=0\quad(s_i=0).
\]
Their normalization and matrix feasibility are the credited VO optimizer theorem. They attain \(A=\mathcal O=L_I\). If a response coordinate vanishes, its charge also vanishes by nonnegativity of c and of the charge, with positive c diagonal; no zero denominator is used. With \(L_I=0\) choose \(a=u=0\), and form no normalized quotient.

For every coefficient vector \(a\ge0\), \(a^{\mathsf T}c_Ia\le1\), and \(\theta\ge0\), use the normalized actual kernel \(P(Y=y\mid q)=[1+y\tanh(\theta a^{\mathsf T}q_I)]/2\). The inherited logistic bound \(0\le b_\theta:=E[d\tanh(\theta a^{\mathsf T}q_I)]\le\theta a^{\mathsf T}s_I\) yields
\[
 b_\theta^2\le2\theta^2\delta,\qquad
 \operatorname{Cov}(m+d,m-d\mid Y=y)
 =b_\theta^2-\delta\le(2\theta^2-1)\delta .
 \tag{SQ20}
\]
Thus every such normalized bit is paid through \(\theta=1/\sqrt2\), in particular with upper covariance \(-7\delta/9\) at the prescribed strength \(1/3\). This uses the original source functions and exact parity identity, not posterior FKG.

At \(J=0\) the four original spins are independent. Then \(c=\mathrm{Id}\), \(p_i=w_i^2\), \(K=\sum_iw_i^4\), and \(L=K/C^2=\delta\); all window and zero-response conclusions hold directly. Infinite coupling is excluded and is never inserted into a singular covariance inverse.

## 6. A precise equal-arc four-port extension

Consider any finite simple cycle with positive finite edge couplings. Choose four distinct ports in cyclic order. All nonzero source weights and every observed vertex must belong to these four ports; their union may be all four. Suppose the products of the edge tangents on each of the four intervening arcs are equal to the same \(t\in(0,1)\).

Integrating each arc's internal spins gives an effective edge with tangent t. Its endpoint-independent factor cancels from the joint port law. Therefore the complete retained four-spin law is exactly the uniform square of Sections 1--5. The original source X, its original C and fourth deficit, the observation covariance \(c_I\), and \(s_I\) are unchanged. Applying SQ1 gives
\[
 \boxed{\text{four equal effective arcs, with source and observers on ports}
 \quad\Longrightarrow\quad
 \mathcal O(c_I,s_I)=L_I\le2\delta,\quad c_I^{-1}s_I\ge0.}
 \tag{SQ21}
\]
The arc lengths need not be equal, and their individual couplings need not be uniform. No hidden spin gets a new source weight. If an internal arc vertex is observed or has nonzero source, this retained four-port argument does not apply. If the effective arc tangents are unequal, the equal-edge spectral and coefficient identities used above are unavailable and no conclusion is asserted here.

One may remove zero-coupling edges first; if they break the cycle the forest theorem applies directly. The equal-positive-arc assertion does not use a singular zero-product formula.

## 7. Scope, prior reading and execution record

This is a genuine finite cyclic result with a source-and-observer union of four points. It proves the full signed budget and charge sign only under the displayed uniform-square or equal-effective-arc assumptions. It does not glue arbitrary square blocks with source-bearing attached branches, cover a general unequal-edge four-cycle, or extend the bound to all cactus graphs. It does not cover the fixed critical cubic model with a full positive Gaussian source.

The peer forest LF theorem motivated the comparison but is not a premise of the square's new quartic bound SQ18. The finite variational equality, its optimizer, and the original logistic/parity interfaces are inherited from peer 3.3.6 VO. That proof distinguishes the needed obstacle optimum from the stronger signed quantity; this note proves the additional sign specifically for its four-site class.

Exact VO source: fixed ref 2fb25beaf5786d42a502d798d1b724bf7f97befc, repository TheorySwampland/ising-model, under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/:

* work/batch11-positive-linear-optimization.md, local cache /workspace/scratch/8e5a123ef71e/batch24-peer336-positive-linear.md; 19,101 bytes; blob 4c0e23e42904fc76ae544f16e34d6f2901fab9be; SHA256 fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373.
* msg/batch11-positive-linear-optimization-review.md, cache /workspace/scratch/8e5a123ef71e/batch24-peer336-positive-linear-review.md; 16,049 bytes; blob 8b0e6ac9c6302cef3fbdd10dec0096ecfe4e45d6; SHA256 ca9fe2468c3bc75336bd32474ff0b5229f8cdce2dc6a8f8af570bdc093fc9be5.

Both were fetched directly and read in full in this same research continuation before the preceding CT manuscript froze; those complete reads are reused, not counted as a second fresh full review. The complete LF main and review were also read in that continuation. Their four-item raw identity and read-scope record is /workspace/scratch/8e5a123ef71e/cactus-source-index.json, 3,615 bytes, blob e6ceb4d11833f3d5993ff7f3bb3f16ac9f305ae0, SHA256 4ea356cb663d4ea8bcafefb930ac10081d0247b38e9ab73cf337f0510541671d. The LF theorem is used only to identify the zero-edge forest fallback; no unexamined GO/SP result or primary spatial paper is a premise here.

The preceding frozen CT manuscript proves the related window-inheritance algebra and triangle/three-port transfer. Its cyclic theorem is not used to infer the square bound. SQ19 reproduces the finite Schur argument with the independently proved square precision and source charge, so the new proof does not depend on an assumed tree representation.

The coordinator proposed testing the first four-port cycle gap after CT froze. Audit_scale derived the square spectrum, pair charges, quartet estimates and equal-arc consequence and reported these after derivation. The coordinator supplied no step of the new square calculation; that interaction does not itself constitute review. No global literature-priority claim is made.

No mathematical program, symbolic algebra, numerical sweep, simulation, or old checker was run. The identities and polynomial signs were calculated by hand. File writes and identity checks are provenance operations, not mathematical executions. All previous frozen files remain unchanged. Full nonauthor review of SQ1--21 is required before adoption.
