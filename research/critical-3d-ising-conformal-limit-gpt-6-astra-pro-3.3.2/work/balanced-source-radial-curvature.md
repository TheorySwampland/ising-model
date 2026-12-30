# Balanced lattice sources and the infrared cost of radial row subtraction

Unit **Ising 3.3.2**, natural batch **85**. Authors: **/root/batch85_global_frontier and root**. Independent full nonauthor review: **pending**. This is a complete analytic candidate about a finite-volume auxiliary Gaussian endpoint; the original critical three-dimensional Ising scaling-limit problem remains **OPEN**. The canonical links the [complete nonauthor review](review-balanced-source-radial-curvature.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Result, relation to P337, and the exact model

The current [P337 radial-curvature manuscript](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-curvature.md), denoted **RC**, computes the complete second covariance derivative for a radial deformation with stationary first covariance derivative. At the actual original nearest-neighbor coefficients, it proves an \(L\log L\) curvature for the single continuous coordinate at the origin under uniformly bounded local second jets. It also gives a finite row-sum subtraction with a nonpositive quadratic response.

This note classifies every **fixed finitely supported real lattice source**. For bounded local second jets, zero total source mass is exactly the condition for uniformly bounded second variance response. With a pointwise limit of those jets, the balanced response has an absolutely convergent thermodynamic coefficient. Nonzero total mass retains RC's \(L\log L\) response, with a quantitative bound on the balanced cross term. Finally, RC's row-sum subtraction makes every fixed nonzero balanced source diverge instead at negative logarithmic order. These statements concern derivatives taken first in each finite volume.

Fix \(\beta=\beta_c>0\) throughout, keeping the exact coefficient scope stated in RC. Let
\[
 \Lambda_L=[-L,L]^3\cap\mathbb Z^3,\qquad
 Q_L=\beta(6I-\mathcal A)_{\Lambda_L\Lambda_L},\qquad
 G_L=Q_L^{-1},\quad g_{L,x}=G_L(x,x),
 \tag{NRC1}
\]
for integer \(L\ge1\), where \(\mathcal A\) is nearest-neighbor adjacency. The diagonal is **six times \(\beta\) also at the boundary**. Thus \(G_L\) is the killed Gaussian Green function. It is not the original Ising spin two-point function.

For each finite \(L\), consider a twice continuously differentiable local path near \(t=0\),
\[
 d\nu_{L,t}(\phi)=Z_{L,t}^{-1}
 \exp\!\left[-\frac12\phi^TQ_L\phi
       +t\sum_{x\in\Lambda_L}\log|\phi_x|
       -\frac12\sum_{x\in\Lambda_L}\tau_{L,x}(t)\phi_x^2\right]d\phi,
 \quad
 \tau_{L,x}(0)=0,\quad \tau'_{L,x}(0)=g_{L,x}^{-1}.
 \tag{NRC2}
\]
The last equality, which makes the complete first covariance derivative vanish, is an essential hypothesis. Put \(\eta_{L,x}=\tau''_{L,x}(0)\). No common positive interval of the finite paths is assumed. For a fixed finitely supported \(b:\mathbb Z^3\to\mathbb R\), take \(L\ge L_b\) large enough to contain its support and the origin, and define
\[
 m_b=\sum_x b_x,\qquad X_b=\sum_xb_x\phi_x,\qquad
 u_L=G_Lb,\qquad
 \mathcal K_L(b)=
 \left.\frac{d^2}{dt^2}E_{\nu_{L,t}}X_b^2\right|_{t=0}.
 \tag{NRC3}
\]
Global sign symmetry makes \(E_{\nu_{L,t}}X_b=0\), so this is also the variance curvature. The source \(b\) and its support stay fixed as \(L\) grows. Constants below may depend on all of \(b\), not just on its total mass.

## 2. The exact coefficient retained from RC

Write
\[
 B(r)=\frac{\arcsin r}{\sqrt{1-r^2}}-r,\qquad
 \rho_{L,xy}=\frac{G_L(x,y)}{\sqrt{g_{L,x}g_{L,y}}},
\]
and define
\[
 w_{L,xy}=\frac{2B(\rho_{L,xy})}{\sqrt{g_{L,x}g_{L,y}}}
 \quad(x\ne y),\qquad
 M_{L,xy}=w_{L,xy},\qquad
 M_{L,xx}=-\frac2{g_{L,x}}\sum_{y\ne x}
                  \rho_{L,xy}B(\rho_{L,xy}).
 \tag{NRC4}
\]
RC6, derived there from the complete centered logarithmic Gaussian score, gives
\[
 \mathcal K_L(b)=u_L^T[M_L-\operatorname{diag}\eta_L]u_L.
 \tag{NRC5}
\]
This identity retains every local diagonal term. It applies to arbitrary real \(b\); positivity of the source is not required.

The precise RC19–RC22 inputs needed below are
\[
 \begin{gathered}
 0\le G_L(x,y)\le G_\infty(x-y)
          \le \frac{C_\beta}{1+|x-y|},\qquad
 (6\beta)^{-1}\le g_{L,x}\le g:=G_\infty(0),\\
 0\le w_{L,xy}\le \frac{C_\beta}{(1+|x-y|)^3},
 \qquad |M_{L,xx}|\le C_\beta,\\
 G_L(x,y)\ge\frac{c_\beta}{1+|x-y|}
 \quad\hbox{when }|x|_\infty,|y|_\infty\le\delta L,\ L\ge L_0.
 \end{gathered}
 \tag{NRC6}
\]
Here \(\delta>0,L_0\) are fixed. In the same interior, RC22 also gives \(w_{L,xy}\ge c_\beta G_L(x,y)^3\) for \(x\ne y\). Euclidean norm is used in decay bounds, while the box and interior restriction use max norm.

For completeness, the bounded diagonal in NRC6 follows from \(B(r)=O(r^3)\), the uniform distinct-site correlation gap below one, and \(\sum_z(1+|z|)^{-4}<\infty\). The interior lower bound follows from the unrestricted Green lower bound and the killed-walk exit correction; its domain is precisely the centered cubes in NRC1. No translation-invariant formula for a finite-volume diagonal is used.

## 3. A balanced source has a uniform killed dipole bound

**Lemma 1.** Suppose \(m_b=0\). Let
\[
 u_\infty(x)=\sum_yG_\infty(x-y)b_y,
\]
and extend \(u_L\) by zero outside \(\Lambda_L\). Then
\[
 \begin{gathered}
 |u_\infty(x)|\le C_{\beta,b}(1+|x|)^{-2},\\
 |u_L(x)|\le C_{\beta,b}(1+|x|)^{-2}
       \quad(x\in\mathbb Z^3,\ L\ge L_b),\\
 \sup_{x\in\Lambda_L}|u_L(x)-u_\infty(x)|
       \le C_{\beta,b}(1+L)^{-2},\qquad
 \|u_L-u_\infty\|_{\ell^2}\le C_{\beta,b}(1+L)^{-1/2}.
 \end{gathered}
 \tag{NRC7}
\]

**Proof of the unrestricted bound.** The Fourier representation is
\[
 u_\infty(x)=\frac1{\beta(2\pi)^3}
   \int_{[-\pi,\pi]^3} e^{ik\cdot x}
       \frac{\widehat b(k)}{\omega(k)}\,dk,\qquad
 \widehat b(k)=\sum_yb_y e^{-ik\cdot y},\qquad
 \omega(k)=2\sum_{j=1}^3(1-\cos k_j).
 \tag{NRC8}
\]
One can obtain the same Green normalization by integrating the nearest-neighbor continuous-time heat kernel. The multiplier \(\omega^{-1}\) is integrable in three dimensions, so this representation is an ordinary integrable Fourier integral.

Because \(b\) has finite support and \(\widehat b(0)=0\), near zero \(|\widehat b(k)|\le C_b|k|\), and every positive-order derivative of \(\widehat b\) is bounded by a constant depending on the corresponding finite moment of \(|b|\). Since \(\omega(k)\asymp|k|^2\), differentiation of the quotient gives, for each multi-index \(\alpha\),
\[
 \left|\partial^\alpha\!\left(\frac{\widehat b(k)}{\omega(k)}\right)\right|
      \le C_{\alpha,b}|k|^{-1-|\alpha|}
 \quad(0<|k|\le r_0).
 \tag{NRC9}
\]
For the term where no derivative hits \(\widehat b\), its zero supplies the extra factor \(|k|\); all other Leibniz terms have at least one derivative on \(\widehat b\) and satisfy the same bound.

Choose a smooth dyadic partition on this small Fourier ball, with pieces on \(|k|\asymp r_j\), \(r_j=2^{-j}r_0\), and a smooth periodic complementary piece away from zero. A piece of the quotient has \(L^1\) norm at most \(C_b r_j^2\) and its order-\(N\) derivative has \(L^1\) norm at most \(C_{N,b}r_j^{2-N}\). Integrating \(N\) times in a coordinate with \(|x_i|\ge|x|/\sqrt3\) therefore bounds its Fourier coefficient by
\[
 C_{N,b}r_j^2\min\{1,(r_j|x|)^{-N}\}.
 \tag{NRC10}
\]
The pieces are supported away from the boundary of the Fourier ball, so these integrations have no boundary terms. The complementary periodic piece is smooth and has \(O_{N,b}((1+|x|)^{-N})\) coefficients. For \(N>2\), summing NRC10 over \(r_j\le(1+|x|)^{-1}\) and over the remaining dyadic scales gives \(C_b(1+|x|)^{-2}\). This proves the first bound in NRC7 without importing a pointwise Green-gradient theorem.

**Proof of the killed bound.** Let \(S\) be the embedded simple walk and \(T_L\) its first exit from \(\Lambda_L\). RC20's exact decomposition, summed against the fixed source, is
\[
 u_L(x)=u_\infty(x)-E_xu_\infty(S_{T_L})
 \qquad(x\in\Lambda_L).
 \tag{NRC11}
\]
At exit, \(|S_{T_L}|_\infty=L+1\). The first bound in NRC7 therefore makes the correction at most \(C_b(1+L)^{-2}\), uniformly in the starting point. For \(x\in\Lambda_L\), this is at most \(3C_b(1+|x|)^{-2}\), up to a harmless enlargement of the fixed constant. This proves the uniform pointwise and interior difference bounds. Outside the box the extension is zero. Finally,
\[
 \sum_{x\in\Lambda_L}|u_L(x)-u_\infty(x)|^2
       \le C_b(1+L)^3(1+L)^{-4},\qquad
 \sum_{x\notin\Lambda_L}|u_\infty(x)|^2
       \le C_b(1+L)^{-1}.
\]
Adding gives the last bound in NRC7. \(\square\)

The cancellation is in the fixed source sum. It does not assert that the original spins, an arbitrary positive source, or a field sampled at nearby physical points have this decay.

## 4. Absolute summability and the balanced thermodynamic coefficient

**Lemma 2.** For \(f(x)=(1+|x|)^{-2}\) and \(k(x)=(1+|x|)^{-3}\),
\[
 \sum_y k(x-y)f(y)
      \le C\frac{\log(2+|x|)}{(1+|x|)^2},
 \qquad
 \sum_{x,y}f(x)k(x-y)f(y)<\infty.
 \tag{NRC12}
\]

**Proof.** The claim for bounded \(|x|\) follows directly by summing a tail of order \((1+|y|)^{-5}\). For \(r=|x|\ge4\), split into \(|y|\le r/2\), \(|x-y|\le r/2\), and their complement. The first region costs \(Cr^{-3}\sum_{|y|\le r/2}f(y)\le Cr^{-2}\). The second costs \(Cr^{-2}\sum_{|z|\le r/2}k(z)\le Cr^{-2}\log(2+r)\). On the complement with \(|y|\le2r\), both denominators have their indicated order and the \(O(r^3)\) count costs \(Cr^{-2}\). On the remaining tail, \(|x-y|\ge|y|/2\), so summing \(C|y|^{-5}\) again costs \(Cr^{-2}\). These estimates prove the first inequality; possible overlap of the first two regions only enlarges an upper bound. Multiplying by \(f(x)\) and summing gives the second because \(\sum_x(1+|x|)^{-4}\log(2+|x|)<\infty\). \(\square\)

**Theorem 3 — bounded balanced response.** Assume NRC1–NRC3 and
\[
 \sup_{L\ge L_b}\sup_{x\in\Lambda_L}|\eta_{L,x}|\le K<\infty.
 \tag{NRC13}
\]
If \(m_b=0\), then \(\sup_{L\ge L_b}|\mathcal K_L(b)|<\infty\). If in addition \(\eta_{L,x}\to\eta(x)\) for every fixed \(x\), the limit is
\[
 \begin{split}
 \mathcal K_\infty(b;\eta)
   ={}&\sum_{x\ne y}u_\infty(x)u_\infty(y)w(x-y)\\
     &+\sum_xu_\infty(x)^2\{m_0-\eta(x)\},\\
 w(z)={}&\frac2g B\!\left(\frac{G_\infty(z)}g\right)\quad(z\ne0),\qquad
 m_0=-\frac2g\sum_{z\ne0}\frac{G_\infty(z)}g
                        B\!\left(\frac{G_\infty(z)}g\right).
 \end{split}
 \tag{NRC14}
\]
Both sums in the first two lines are absolutely convergent. The scalar defining \(m_0\) is also absolutely convergent.

**Proof.** NRC5–NRC7 bound the off-diagonal summands in absolute value by \(C_{\beta,b}f(x)k(x-y)f(y)\), whose full sum is finite by Lemma 2. The diagonal summands are bounded by \(C_{\beta,b,K}f(x)^2\), which is summable. These bounds prove the uniform assertion, retaining both signs of \(b\) and every local diagonal term.

For fixed \(x,y\), killed Green convergence and NRC7 give the corresponding unrestricted quantities. RC's distinct-site correlation gap makes the \(B\)-function continuous in these limits. In each diagonal coefficient, the summands have a common bound \(C_\beta(1+|x-y|)^{-4}\), so dominated convergence gives \(M_{L,xx}\to m_0\). Apply dominated convergence again to the two full quadratic sums, using NRC13 and the assumed pointwise jet limit. This gives NRC14. \(\square\)

For example, the already published PT coefficient
\[
 \tau_{L,x}(t)=t+(g_{L,x}^{-1}-1)\frac{t}{1+t}
\]
has \(\eta_{L,x}=2(1-g_{L,x}^{-1})\), uniformly bounded and converging to \(2(1-g^{-1})\). Hence Theorem 3 applies to each of its fixed balanced probes. Arbitrary bounded jets without a pointwise limit still give the uniform bound, but the theorem does not assert their coefficient limit.

## 5. Nonzero total source mass retains the \(L\log L\) term

**Theorem 4 — complete fixed-source classification for bounded jets.** Under NRC1–NRC3 and NRC13, if \(m_b\ne0\), then
\[
 \mathcal K_L(b)
   =m_b^2\mathcal K_L(\delta_0)
       +O_{\beta,b,K}(\log^2(2+L)).
 \tag{NRC15}
\]
In particular, using RC25 for the same finite path and local jets, there are positive constants \(c_{\beta,b,K},C_{\beta,b,K}\) and a sufficiently large \(L_{\beta,b,K}\) such that
\[
 c_{\beta,b,K}L\log L\le\mathcal K_L(b)
       \le C_{\beta,b,K}L\log L,\qquad
 \frac{\mathcal K_L(b)}{m_b^2\mathcal K_L(\delta_0)}\longrightarrow1.
 \tag{NRC16}
\]
Thus, for a fixed finite source and these stationary-first-jet paths, uniformly bounded curvature is equivalent to \(m_b=0\).

**Proof.** Put \(b^\circ=b-m_b\delta_0\), so \(\sum b^\circ=0\), and let
\(\ell_L(x)=G_L(x,0)\), \(v_L=G_Lb^\circ\). NRC6 and Lemma 1 give
\[
 |\ell_L(x)|\le C_\beta(1+|x|)^{-1},\qquad
 |v_L(x)|\le C_{\beta,b}(1+|x|)^{-2}.
\]
Write \(\mathcal B_L(c,d)=(G_Lc)^T[M_L-\operatorname{diag}\eta_L](G_Ld)\). Lemma 2 bounds its off-diagonal cross part by
\[
 \begin{split}
 \sum_{\substack{x,y\in\Lambda_L\\x\ne y}}
       |\ell_L(x)w_{L,xy}v_L(y)|
 &\le C_{\beta,b}\sum_{x\in\Lambda_L}
          \frac{\log(2+|x|)}{(1+|x|)^3}\\
 &\le C_{\beta,b}\log^2(2+L).
 \end{split}
 \tag{NRC17}
\]
The absolute diagonal cross part is at most
\(C_{\beta,b,K}\sum_{x\in\Lambda_L}(1+|x|)^{-3}
 \le C_{\beta,b,K}\log(2+L)\).
The balanced quadratic term \(\mathcal K_L(b^\circ)\) is uniformly bounded by Theorem 3. Expanding the symmetric quadratic form,
\[
 \mathcal K_L(b)=m_b^2\mathcal K_L(\delta_0)
       +2m_b\mathcal B_L(\delta_0,b^\circ)
       +\mathcal K_L(b^\circ),
\]
proves NRC15.

RC25 applies here only because the precision is exactly NRC1, the entire first covariance derivative is stationary as in NRC2, and the local second jets obey the common bound NRC13. It gives positive upper and lower multiples of \(L\log L\) for \(\mathcal K_L(\delta_0)\) at sufficiently large \(L\). Since \(\log^2 L=o(L\log L)\) and \(m_b\ne0\) is fixed, NRC16 follows. No sign assumption on the individual source coefficients is needed. \(\square\)

Bounded second jets by themselves, without the stationary first jet and this killed three-dimensional Gaussian model, are not the hypotheses of Theorem 4. Nor is the claim uniform in sources whose total mass tends to zero or whose support grows with \(L\).

## 6. Row-sum subtraction has a negative logarithmic cost on every nonzero balanced source

The next statement uses a different second-jet choice from NRC13:
\[
 \eta^{\rm row}_{L,x}=\sum_{y\in\Lambda_L}M_{L,xy}.
\]
For each finite volume this is a legitimate finite jet; RC13 constructs positive radial paths with arbitrary prescribed finite second jets and the same finite hard endpoint. The row choice is not uniformly bounded as \(L\) grows.

**Theorem 5 — balanced cost of the row choice.** Let \(b\ne0\) be fixed, finitely supported and balanced. For the stationary first jet of NRC2 and the displayed row second jet,
\[
 -C_{\beta,b}\log L\le \mathcal K_L^{\rm row}(b)
                    \le-c_{\beta,b}\log L
 \quad\hbox{for all sufficiently large }L,
 \tag{NRC18}
\]
where both constants are strictly positive.

**Proof.** RC17 gives the exact finite identity
\[
 -\mathcal K_L^{\rm row}(b)
   =\sum_{\substack{x,y\in\Lambda_L\\x<y}}
        w_{L,xy}\{u_L(x)-u_L(y)\}^2,
 \tag{NRC19}
\]
where any fixed ordering of the vertices may be used. The diagonal of \(M_L\) has canceled algebraically in this row-subtracted formula; it has not been discarded from Theorems 3–4.

NRC6 implies \(\sup_x\sum_{y\ne x}w_{L,xy}\le C_\beta\log(2+L)\). Since \((r-s)^2\le2(r^2+s^2)\), NRC19 is at most
\(2C_\beta\log(2+L)\sum_xu_L(x)^2\), which is \(O_{\beta,b}(\log L)\) by NRC7.

For the lower bound, \(u_\infty\) is not identically zero: applying the lattice operator \(\beta(6I-\mathcal A)\) to its Fourier representation gives \(b\). Choose a fixed \(x_0\) with \(a_0:=|u_\infty(x_0)|>0\). For sufficiently large \(L\), NRC7 makes \(|u_L(x_0)|\ge a_0/2\). Choose a fixed \(R_0\) so large that \(C_{\beta,b}(1+|y|)^{-2}\le a_0/4\) whenever \(|y|_\infty\ge R_0\). Consequently \(|u_L(x_0)-u_L(y)|\ge a_0/4\) for all such \(y\) in the box.

Now restrict NRC19 to the pairs containing \(x_0\) and vertices \(y\) with
\(R_0\le|y|_\infty\le\delta L/2\). For sufficiently large \(L\), both endpoints are in NRC6's fixed interior. Its Green lower bound and RC22 give
\(w_{L,x_0y}\ge c_\beta(1+|x_0-y|)^{-3}\).
The sum of these weights is at least \(c_{\beta,b}\log L-C_{\beta,b}\) by three-dimensional shell counting. All other summands in NRC19 are nonnegative. This proves its lower bound and hence NRC18. \(\square\)

Thus finite row-sum cancellation does not yield a volume-uniform \(C^2\) covariance response even on nonzero balanced lattice probes. The fixed balanced sector that was bounded for bounded local jets now has a negative logarithmic coefficient. This is a statement about this precise second-jet construction; it does not rule out other parameter scalings, counterterms, or a nonanalytic continuation.

## 7. Original-target limits and source audit

The conclusions are coefficient theorems for the auxiliary continuous field at \(t=0\). The order is: differentiate each finite-volume measure twice, then take or estimate the containing-box limit. No positive-\(t\) thermodynamic measure has been constructed here, no uniform Taylor remainder has been proved, and no derivative has been interchanged with an infinite-volume limit. A diverging second derivative does not by itself prove a divergent variance at a fixed positive parameter.

The balanced probes have fixed **lattice** support. A family \(b_a(x)\) coming from a fixed physical Schwartz function as \(a\downarrow0\) has changing support and source moments. The constants in the Fourier and boundary estimates are not uniform in that family. No original-field scaling theorem, stress estimate, or macroscopic fourth-deficit lower bound follows by substituting such a family into this note.

The source matrix uses the actual nearest-neighbor coupling coefficient \(\beta_c\), and the finite radial families can retain the prescribed finite Ising hard endpoint in RC's scope. Nevertheless \(G_L\) in this note is a Gaussian Green function. It is never substituted for the Ising spin covariance. Fixed pure-power normalization, a unique law on all real meshes, every real Schwartz mixed moment, non-Gaussianity, complete scalar OS including clustering, and the full Möbius/SCT requirement of the [original problem](../input/problem.md) remain open.

| Source | Immutable identity and actual reading scope | Use here |
| --- | --- | --- |
| Root AGENTS.md | Blob a25aef365903faa0f4faed1f8b6255385620b25d; 997 bytes / 30 LF; SHA256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92; complete read | Repository and read-only unit rules; AGENTS2 was not read |
| Own input/problem.md | Blob f6353098d2c237c8bab5945f08eb0496ab962083; 2616 bytes / 18 LF; SHA256 21316aa9a66bea60c1372a682ac81416f84fa385c304cf0f89fe33d8a00ca816; complete read | Exact original target and its limits |
| P337 work/radial-curvature.md | Blob 37ff7629ee6bbc59519d5ad415e3f85471929c98; 31664 bytes / 398 LF; SHA256 510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40; complete read and analytic reconstruction of the displayed curvature and Green arguments | RC6, RC17, RC19–RC25 and finite jet realization RC13, with their domains and limit order |
| P337 output/batch-007.md | Blob b4aa54822f1c21f377e6ecbb4f63bb2860978b2d; 36590 bytes / 543 LF; SHA256 997c907881b46cf3154ff9ae492f960d6287531274967067d86ca363ec6c20c0; complete report read | Current adoption, role, overlap and original-goal scope only; a report label is not a proof input |
| P337 work/radial-matching.md | Blob 5ae5a64cfe2becb8ac182b0165c91289592431b2; 23986 bytes / 383 LF; SHA256 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5; complete read | Adjacent route comparison only; no matching theorem is a premise here |

All repository sources above were actually fetched at the immutable main snapshot 2b63a3ed6ada2947a7ee7d42574695effad34a52, whose complete nontruncated tree is 84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d. The complete RC manuscript already contains the finite quadratic derivative, the nonlocal kernel, the singleton \(L\log L\) bound and the finite row-subtracted identity. Those contributions are credited to P337. It does not state the fixed balanced-source classification or the negative logarithmic row cost established here. This is a bounded source comparison, not a repository-wide or literature-wide novelty claim.

The new dyadic Fourier cancellation, uniform killed-boundary estimate, absolute summability, cross-term estimate and row-cost proof are written out above. Root checked the broad neutral summability mechanism and required the explicit first-jet/model hypotheses and the fixed-source distinction; both contributors are authors. A complete nonauthor review of this whole candidate remains separate. No mathematical program, enumeration, simulation, numerical approximation or checker was run. JavaScript was used only for text identity, byte counts and immutable-source checks. No repository object or path was written while developing this candidate.

Author revision before independent review: the uncreated v1 candidate had Git blob digest b91464f2b27847a9451b3b7a4e50d6a55dd881b2, 21375 bytes / 293 LF, SHA256 c269a3ab412ef965d688d1c9a877093d8a3a47d3b8f3bcc3e5dbbe98ce9034e9. Root requested restricting the opening parameter prose to \(\beta=\beta_c\), matching RC's stated volume scope. This v2 makes that restriction; all 26 mathematical displays and NRC1–NRC19 are byte-identical. The complete v1 is retained separately and was never saved as a GitHub object.

Author freeze and provenance: the complete candidate is held in memory with a complete independently serialized backup before any authorized immutable save. Its eventual adoption, raw-to-canonical navigation additions and independent review identity must be recorded separately; this line is not a claim that publication or review has already occurred. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 90f83fb5506b9c7fa458803066d4fd69a4b3ea63 and fully read back at 2026-10-09 07:55:22 UTC. Its separately actual complete raw-review prefix is 71394ae174b810b60733160e0f87978871ae1c60, 19462 B /211 literal LF, SHA-256 53c66c29fb17a651f5ff41d9c6c41cb5374e52d51e03b5d9b0d4541597bd861c, read back at 2026-10-09 08:14:49 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
