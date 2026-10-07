# Independent review of the endpoint resolvent and its scale interface

Research date: 2026-10-07 UTC. Reviewer: sequence branch, independent unit 3.3.2, batch 17. Reviewed final author manuscript: /workspace/scratch/721cd34a7607/batch17-flow-endpoint-resolvent-interface.md, 428 lines, 16884 bytes, SHA256 62e138ab4faec3db0671b488c467a4691395e76432ccfa8d35d0239650cccf2c.

The complete pre-polarized-bound manuscript, SHA256 7adba494c6b90b8bdeff1c8b77dae77f7405eff3735896127c9bc4da40a30556, was read and independently reconstructed. The final ER33 addition and its revised scope paragraphs were then read completely. All author and repository files remained read-only.

## 1. Verdict

**Pass.** ER1–ER21 give a well-defined endpoint Hilbert space, the correctly ordered pullback of the compressed pair operator, and an actual static corrector with uniform energy. ER22–ER32 preserve the exact Gaussian score and changing endpoint measure, and derive an exact second derivative identity with one unresolved signed radial covariance. These arguments do not identify the Gaussian scale direction with a solution of the static corrector equation.

ER33 is a valid original-model uniform bound on the polarized operator and its action on that corrector. It was first derived by this sequence branch and independently reconstructed by root and the flow branch. The check below confirms its integration into the author proof; it is not labeled an independent review of the sequence branch's own contribution.

There is no convergent scale primitive, fixed pure-power amplitude, full field-law uniqueness, or completion of a non-Gaussian conformal limit. The original problem remains **OPEN**.

## 2. Complete endpoint domains and the two positive operators

For a nonnegative fixed source \(f\in\ell^1\) with \(X=M_f\) and \(\mathbb E X^2=1\), the measures
\[
\pi(u,v)=f_uf_vG_{uv},\qquad \nu(u)=f_u(Gf)_u
\]
have total mass one. Restricting to \(f_u>0\) removes zero endpoint mass, and \((Gf)_u\ge f_u>0\) there. Pair channels with \(G_{uv}=0\) have zero mass and are omitted before the contact ratio is used.

The kernel \(K(u,v)=f_vG_{uv}/(Gf)_u\) is Markov and reversible. For finite probes,
\[
\langle r,Kr\rangle_\nu
=\operatorname{Var}(M_{fr}),\qquad
\langle r,(I-K)r\rangle_\nu
=\frac12\sum_{u,v}\pi(u,v)(r(u)-r(v))^2.
\]
Both signs are checked independently, proving \(0\preceq K\preceq I\). The variance bound shows that finite endpoint truncations of \(fr\) converge in the original spin \(L^2\) for every \(r\in L^2(\nu)\). This is sufficient; the source \(fr\) need not itself be absolutely summable.

Since \(X\) is bounded at this fixed source, the form
\[
\langle r,Ws\rangle_\nu=\mathbb E[X^2M_{fr}M_{fs}]
\]
defines a bounded positive self-adjoint operator on the completed endpoint space. The extension only uses bounded multiplication by \(X\) and the spin \(L^2\) convergence just proved. It does not ask for fourth moments of an arbitrary endpoint smear.

DSS on finite signed probes gives
\[
D(f,f,fr,fr)
=\langle r,Kr\rangle_\nu
+2\langle1,r\rangle_\nu^2-\langle r,Wr\rangle_\nu\ge0.
\]
Source and volume limits at fixed \(f\), then endpoint completion, yield
\[
0\preceq W\preceq K+2\Pi\preceq3I,\qquad
0\preceq W_0\preceq K_0\preceq I
\]
on the centered compression, where \(\Pi=|1\rangle\langle1|\). The distinction between restricting \(K\) and compressing \(W\) is necessary: \(K1=1\), whereas \(W1\) need not be constant. The final constant three is independent of the possibly large \(\ell^1\) norm used to construct \(W\) at a fixed source.

## 3. Projection metric, noncommuting factors and the actual forcing

Let \(Jr(u,v)=r(u)+r(v)\). Direct summation gives
\[
J^*J=2(I+K).
\]
On \(1^\perp\), put \(A=I+K_0\). Since \(I\preceq A\preceq2I\), \(J\) is bounded below, its centered additive range is closed, and its pullback metric is \(2A\).

The contact form on this range is
\[
\langle Jr,PJs\rangle_\pi
=2D(f,f,fr,fs)
=2\langle r,(K_0-W_0)s\rangle_\nu.
\]
For the compressed operator \(T=QP|_{\operatorname{ran}J}\), this implies
\[
J^{-1}TJ=A^{-1}(K_0-W_0),\qquad
J^{-1}(I-T)J=A^{-1}(I+W_0).
\]
The order of both factors is correct. Conjugation by \(A^{1/2}\) gives the self-adjoint representative
\(A^{-1/2}(K_0-W_0)A^{-1/2}\), whose quadratic form lies between zero and \(I/2\). It is not legitimate to call \(A^{-1}(K_0-W_0)\) self-adjoint in the unweighted endpoint metric without such a conjugation.

Inverting the second identity gives
\[
J^{-1}(I-T)^{-1}J=(I+W_0)^{-1}(I+K_0).
\]
No commutation of \(K_0\) and \(W_0\) is used. The two inverses act in their stated spaces.

For the actual cubic endpoint response,
\[
m(u)=\mathbb E_\pi[P1(U,V)\mid U=u]
=\frac{D(e_u,f,f,f)}{2(Gf)_u}
=\frac{3-W1(u)}2.
\]
This follows by cancellation of the same partner law and contact denominator. Any omitted zero-correlation pair contributes zero defect by the four-point bound, so it leaves no residual term. Its mean is
\(\delta=\langle1,P1\rangle=D(f,f,f,f)/2\), and \(0\le m\le1\).

If \(h=m-\delta\), the exact centered additive projection is
\[
g=QP1=JA^{-1}h.
\]
The factor \(A^{-1}\) is essential. It follows from \(J^*P1=2m\) and inversion of \(J^*J=2A\), with centering performed before the inverse. The corrector therefore has coordinates
\[
u=(I-T)^{-1}g=Jv,\qquad v=(I+W_0)^{-1}h.
\]
Multiplication by \(v\) gives
\[
\|v\|_\nu^2+\mathbb E[X^2M_{fv}^2]=\langle v,h\rangle_\nu.
\]
Since \(\|h\|_\nu^2\le\delta(1-\delta)\), the energy and norm bounds ER21 follow. This is a coercive equation at one source, not an assertion about how \(f_N\) evolves.

## 4. Gaussian derivatives and the signed cancellation

For the original normalized Gaussian source, \(f_N'=a_Nf_N\), where derivatives are in \(\tau=\log N\). Direct differentiation gives the exact pair and endpoint scores
\[
\pi_N'=\pi_N Ja_N,\qquad
\nu_N'=\nu_N(I+K_N)a_N.
\]
The pointwise contact kernel on fixed pairs of lattice labels is independent of \(N\); its integration measure changes. Differentiating its expectation therefore gives
\[
\delta_N'=2\langle Ja_N,g_N\rangle_{\pi_N}
=4\langle a_N,h_N\rangle_{\nu_N}.
\]
The scalar \(\delta_N\) is half the usual Binder defect \(B_N=-\kappa_4(X_N,X_N,X_N,X_N)\). Thus the equivalent Binder derivative has the factor eight in endpoint coordinates, not four. The manuscript consistently uses \(\delta_N\).

For fixed sites and finite probes, differentiate the partner ratio and the squared-field numerator:
\[
K_N'=K_NM_{a_N}-M_{K_Na_N}K_N,
\]
\[
W_N'=W_NM_{a_N}-M_{K_Na_N}W_N+2C_N.
\]
The last kernel has form
\[
\langle r,C_Ns\rangle_{\nu_N}
=\mathbb E[X_NX_N'M_{f_Nr}M_{f_Ns}].
\]
The factors two and the denominator derivative are correct. The author restricts these to entrywise or finite-probe differentiation, rather than claiming norm differentiability on a fixed Hilbert space.

There is an exact constant-probe cancellation:
\[
C_N1=W_Na_N.
\]
Differentiating \(m_N=(3-W_N1)/2\) consequently yields
\[
m_N'=\frac32(K_N-W_N)a_N-m_N(K_Na_N).
\]
The coefficient \(3/2\) can also be checked by differentiating the original cubic expectation in the numerator. Because
\[
\mathbb E_{\nu_N}W_Na_N
=\langle W_N1,a_N\rangle_{\nu_N}
=-\delta_N'/2,
\]
the centered version is
\[
h_N'=\frac32(K_{0,N}-W_{0,N})a_N
-m_N(K_Na_N)-\frac{\delta_N'}4\,1.
\]
This constant term has the sign and factor required by the changing centering measure.

Let
\[
\mathsf A_N=\mathbb E_{\nu_N}a_N^2,\qquad
\mathsf B_N=\mathbb E(X_N')^2,\qquad
D_{a,N}=D(f_N,f_N,a_Nf_N,a_Nf_N).
\]
The exact score identity \(a_N'=-2a_N-(\mathsf A_N+\mathsf B_N)1\) follows from the Gaussian profile and the normalized endpoint expectation. Differentiating \(\delta_N'/4=\langle a_N,h_N\rangle_{\nu_N}\) now gives three contributions:
\[
\langle a_N',h_N\rangle
\quad+\quad\langle a_N,h_N'\rangle
\quad+\quad\langle a_Nh_N,(I+K_N)a_N\rangle.
\]
The first contributes \(-\delta_N'/2\). The second contributes
\(\tfrac32D_{a,N}-\langle a_Nm_N,K_Na_N\rangle\).
The last contributes \(\operatorname{Cov}_\nu(m_N,a_N^2)+
\langle a_Nh_N,K_Na_N\rangle\). The two mixed partner terms leave precisely \(-\delta_N\mathsf B_N\). Therefore
\[
\delta_N''+2\delta_N'
=6D_{a,N}-4\delta_N\mathsf B_N
+4\operatorname{Cov}_{\nu_N}(m_N,a_N^2),
\]
as asserted. Adding \(4\delta_N(\mathsf A_N+\mathsf B_N)\) gives ER32. DSS and \(m_N\ge0\) justify the nonnegative right side of that rearrangement. They do not determine the sign of the covariance in the preceding equation.

## 5. Uniform polarized bound and the remaining domain boundary

The added ER33 follows from the original Gaussian path, not from positivity of \(W_0\) alone. Let \(q_N=|x|^2/N^2\), \(S_N=M_{q_Nf_N}\). Then \(X_N'=S_N-k_NX_N\), and the actual all-ratio estimate gives
\[
\operatorname{Var}(S_N)+k_N^2\le C.
\]
For finite endpoint probes \(r\), the first two sources \(q_Nf_N\) are nonnegative, so DSS and ordinary covariance Cauchy–Schwarz yield
\[
\mathbb E[S_N^2Y_r^2]
\le3\operatorname{Var}(S_N)\operatorname{Var}(Y_r).
\]
The analogous \(f_N\) slice and the two-term square inequality imply
\[
\mathbb E[(X_N')^2Y_r^2]\le C\operatorname{Var}(Y_r)
\le C\|r\|_{\nu_N}^2.
\]
The signed source \(a_Nf_N\) has not been passed off as a nonnegative DSS source.

At each fixed \(N\), \(X_N,X_N'\) are bounded because their coefficient sequences are in \(\ell^1\). This completes the forms on \(L^2(\nu_N)\) using the variance continuity from Section 2. The inequalities above then give a uniform bound on the completed tangent-square form. Grouping \(X_NY_r\) with \(X_N'Y_s\) yields
\[
|\langle r,C_Ns\rangle|^2
\le C\langle r,W_Nr\rangle\|s\|^2.
\]
Since \(C_N\) is symmetric, the dual norm gives
\[
\|C_Nr\|^2\le C\langle r,W_Nr\rangle.
\]
The static corrector energy gives
\(\|C_Nv_N\|^2\le C\delta_N(1-\delta_N)\).
The full fixed-scale truncation and endpoint-completion order is recorded in DI23–DI25 of the sequence deterministic-interface manuscript.

These bounds control the actual polarized term's magnitude. They do not control its integral over logarithmic scales. The endpoint multiplication by \(a_N\) may be unbounded on the full endpoint space, and both the metric and centered projection vary with \(N\). Thus ER33 does not license norm differentiation of the complete resolvent, nor does it supply a Cauchy bound for the original MGF covariance or fixed-power amplitude primitive.

## 6. Reading and verification record

This review reads the whole ER manuscript, including its initial preserved ER1–ER32 freeze and the final ER33 addition. The source chain is the complete own pair-palm-signed-flow.md and the complete finite signed-ray Hessian proof in fourth-cumulant-matrix-and-field-comparison.md. Their primary ADC and DSS proof-reading scopes and hashes are preserved in batch17-sequence-review-native-dipole-translation.json. The exact all-ratio bridge is the freshly read retained review-variance-density-envelope.md §3, as recorded in the sequence source ledger.

Root's separate AC draft is not claimed as a fresh source read by this reviewer; the needed contraction and metric formulas were instead reconstructed directly above. The endpoint branch's report of reading that draft remains its own source scope. The initial ER1–ER32 argument and root's scalar cancellation were independently checked here; the sequence-origin ER33 was independently checked by root and flow, rather than being misclassified as an independent check by its originating branch.

All calculations in this review are analytical. No mathematical executable, current enumeration, simulation, or finite calibration was run. Python use was limited to byte hashes and ledger metadata. No further mathematical correction is requested.
