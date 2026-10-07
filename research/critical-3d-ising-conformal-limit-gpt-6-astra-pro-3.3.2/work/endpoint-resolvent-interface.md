# The physical endpoint coordinates of the compressed contact resolvent

Research batch 17, 2026-10-07 UTC. Author: independent flow branch of Ising unit 3.3.2. All existing repository and companion-branch files remain read-only. This supplement follows the native dipole-translation proof and root's centered-endpoint half-contraction. It identifies the compressed inverse with a positive operator built from the actual squared magnetization, while retaining the original pair and root probabilities.

The result is an exact fixed-source coordinate formula and an energy bound. It does not identify the Gaussian scale velocity with a Poisson solution. Differentiation cancels one apparent new source response exactly. The resulting scalar equation still has a signed radial covariance. The polarized response exposed by a nonconstant corrector has a uniform static bound, also proved in section 5, but no integral decay estimate.

## 1. Native endpoint space and two spin operators

Work first in a finite free zero-field Ising ferromagnet, then in the prescribed critical free state on \(\mathbb Z^3\). Let \(f\ge0\) satisfy \(f\in\ell^1\) in the infinite case and normalize only by

\[
X=M_f,\qquad \mathbb E X^2=1.
\tag{ER1}
\]

Write \(G_{uv}=\mathbb E\sigma_u\sigma_v\), and retain

\[
\pi(u,v)=f_uf_vG_{uv},\qquad
\nu(u)=f_u(Gf)_u.
\tag{ER2}
\]

These are probability measures. Restrict the endpoint space to \(f_u>0\), equivalently \(\nu(u)>0\), since \(\nu(u)\ge f_u^2\). On this support \((Gf)_u>0\).

The true partner transition is

\[
(Kr)(u)=\sum_v\frac{f_vG_{uv}}{(Gf)_u}r(v).
\tag{ER3}
\]

It is a reversible Markov operator on \(L^2(\nu)\): its entries are nonnegative, its rows sum to one, and detailed balance is exactly \(\pi(u,v)=\pi(v,u)\). For finite probes, if \(Y_r=M_{fr}\), then

\[
\langle r,Kr\rangle_\nu=\mathbb E Y_r^2\ge0,
\qquad
\|r\|_\nu^2-\langle r,Kr\rangle_\nu
=\frac12\sum_{u,v}\pi(u,v)(r(u)-r(v))^2\ge0.
\tag{ER4}
\]

Thus \(0\le K\le I\). The term “positive” includes its quadratic-form positivity; it is not inferred from nonnegative entries alone.

For every \(r\in L^2(\nu)\), finite truncations of \(fr\) define \(Y_r\) in the original spin \(L^2\), because ER4 bounds the squared difference by the squared \(L^2(\nu)\) difference. The boundedness of \(X\), \(|X|\le\|f\|_1\), then defines a bounded positive self-adjoint operator \(W\) by

\[
\boxed{\langle r,Ws\rangle_\nu
=\mathbb E[X^2Y_rY_s].}
\tag{ER5}
\]

No fourth moment of \(Y_r\) is needed. For finite probes its kernel is

\[
W(u,v)=\frac{f_v\mathbb E[\sigma_u\sigma_vX^2]}{(Gf)_u}.
\tag{ER6}
\]

Let \(\Pi r=\langle1,r\rangle_\nu\,1\). The retained DSS fixed-slice theorem and the ordinary fourth-cumulant formula give, for every real \(r\),

\[
0\le D(f,f,fr,fr)
=\langle r,Kr\rangle_\nu
+2\langle1,r\rangle_\nu^2-\langle r,Wr\rangle_\nu,
\]

and hence

\[
\boxed{0\le W\le K+2\Pi\le3I.}
\tag{ER7}
\]

Here \(D=-\kappa_4\). The last estimate is uniform in the source, although the elementary construction of ER5 used a possibly large \(\|f\|_1\) at each fixed source. Finite probes, then the bounded product limit, justify the complete \(L^2(\nu)\) statement.

Put \(L_0^2(\nu)=1^\perp\), \(Q_0=I-\Pi\), and write

\[
K_0=K|_{L_0^2(\nu)},\qquad
W_0=Q_0W|_{L_0^2(\nu)}.
\]

The first is a restriction because \(K1=1\) and \(K\) is self-adjoint. The second is a compression and does not require \(W1\) to be constant. Equation ER7 yields

\[
\boxed{0\le W_0\le K_0\le I.}
\tag{ER8}
\]

## 2. Pulling the actual pair compression back to endpoints

Let \(P\) be the original physical two-current contact operator on \(L^2(\pi)\):

\[
p((u,v),(x,y))
=\frac{D(u,v,x,y)}{2G_{uv}G_{xy}},\qquad
(P\psi)(u,v)=\sum_{x,y}\pi(x,y)p((u,v),(x,y))\psi(x,y).
\tag{ER9}
\]

Channels of zero pair mass are omitted before division. The native finite switching identity gives \(0\le p\le1\), with every repeated source occurrence retained and no added vacuum. All operator statements can equally be defined by the displayed finite spin ratio followed by free exhaustion. Thus they do not require passage of an infinite connectivity event through weak convergence.

Write \(Jr(u,v)=r(u)+r(v)\). Its adjoint satisfies

\[
J^*J=2(I+K).
\tag{ER10}
\]

Indeed, each endpoint has marginal \(\nu\), and the partner conditional probability is exactly ER3. On \(L_0^2(\nu)\), let

\[
\mathcal A=I+K_0,\qquad I\le\mathcal A\le2I.
\]

The range \(\mathcal H=J L_0^2(\nu)\) is closed, and \(J\) is invertible from \(L_0^2(\nu)\) onto that range. Its pulled-back inner product is

\[
\langle Jr,Js\rangle_\pi=2\langle r,\mathcal A s\rangle_\nu.
\tag{ER11}
\]

Let \(Q\) be the orthogonal projection onto \(\mathcal H\), and \(T=QP|_{\mathcal H}\). The exact additive identity from the companion flow proof is

\[
\langle Jr,PJs\rangle_\pi=2D(f,f,fr,fs).
\]

For centered \(r,s\), the fourth-cumulant formula and ER5 turn it into

\[
\langle Jr,PJs\rangle_\pi
=2\langle r,(K_0-W_0)s\rangle_\nu.
\]

Therefore the exact coordinate formulas are

\[
\boxed{
J^{-1}TJ=\mathcal A^{-1}(K_0-W_0),\qquad
J^{-1}(I-T)J=\mathcal A^{-1}(I+W_0).
}
\tag{ER12}
\]

The factors must stay in that order. The first product need not be self-adjoint in the ordinary \(L^2(\nu)\) metric because \(K_0\) and \(W_0\) need not commute. It is self-adjoint in the metric ER11. Equivalently, its ordinary self-adjoint representative is

\[
\mathcal A^{-1/2}(K_0-W_0)\mathcal A^{-1/2}.
\tag{ER13}
\]

ER8 and \(K_0\le(I+K_0)/2\) imply that ER13 lies between zero and \(I/2\), independently reproducing the correct-space half-contraction.

Equation ER12 also gives a physical factorization of its inverse:

\[
\boxed{
J^{-1}(I-T)^{-1}J=(I+W_0)^{-1}(I+K_0).
}
\tag{ER14}
\]

Since \(W_0\ge0\), the first factor has ordinary \(L^2(\nu)\) norm at most one. This is a fixed-source resolvent identity, not a transition in the observation scale.

## 3. The forcing is an actual cubic endpoint response

Set

\[
\delta=\langle1,P1\rangle_\pi=\tfrac12D(f,f,f,f),
\qquad
m(u)=\mathbb E_\pi[(P1)(U,V)\mid U=u].
\tag{ER15}
\]

The current probability interpretation gives \(0\le m\le1\), and \(\mathbb E_\nu m=\delta\). The partner weights and the same pair denominator cancel exactly:

\[
\begin{aligned}
m(u)
&=\frac{D(e_u,f,f,f)}{2(Gf)_u}\\
&=\frac12\left[3-\frac{\mathbb E[\sigma_uX^3]}{(Gf)_u}\right]
=\frac{3-(W1)(u)}2.
\end{aligned}
\tag{ER16}
\]

If \(G_{uv}=0\), the corresponding \(D(e_u,e_v,f,f)\) vanishes by the same nonnegative-source four-point bound; such zero-mass channels do not leave an uncancelled term in ER16.

Thus, with \(H_3(x)=x^3-3x\),

\[
m(u)=-\frac{\mathbb E[\sigma_uH_3(X)]}{2(Gf)_u}.
\tag{ER17}
\]

This is the actual endpoint response of the variance-one cubic Hermite residual. It is not a response in an auxiliary Gaussian field.

Let \(h=m-\delta\), and retain the projected forcing \(g=QP1\). Since \(P1\) is invariant under exchanging its two endpoint labels, \(J^*P1=2m\). Projection with the exact metric ER10 gives

\[
\boxed{g=J(I+K_0)^{-1}h.}
\tag{ER18}
\]

In particular, replacing the projection by \(Jh\) would change the forcing and lose the true partner law.

The unique pair-space corrector \(u=(I-T)^{-1}g\) consequently has the explicit representation

\[
\boxed{
u=Jv,\qquad
v=(I+W_0)^{-1}h,\qquad v\in L_0^2(\nu).
}
\tag{ER19}
\]

Its energy identity is

\[
\boxed{
\|v\|_\nu^2+\mathbb E[X^2Y_v^2]
=\langle v,h\rangle_\nu.
}
\tag{ER20}
\]

Because \(0\le m\le1\) and \(\mathbb E m=\delta\),

\[
\|h\|_\nu^2=\operatorname{Var}_\nu(m)\le\delta(1-\delta).
\]

Cauchy–Schwarz in ER20 therefore yields

\[
\boxed{
\|v\|_\nu\le\sqrt{\delta(1-\delta)},\qquad
\|v\|_\nu^2+\mathbb E[X^2Y_v^2]\le\delta(1-\delta),
\qquad
\|u\|_\pi^2\le4\delta(1-\delta).
}
\tag{ER21}
\]

This bound is uniform in every fixed native Gaussian width. It controls a correctly weighted static corrector. No integral over observation scales is on its left side.

## 4. Insert the actual Gaussian scale velocity

Now take exactly the original critical state and

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E[M_{w_N}^2],\qquad
f_N=w_N/\sqrt{V_N},
\qquad
\tau=\log N,\qquad
a_N(x)=|x|^2/N^2-\tfrac12\partial_\tau\log V_N.
\]

Then

\[
\partial_\tau f_N=a_Nf_N,\qquad
\mathbb E_{\nu_N}a_N=0,\qquad
X_N'=Y_{a_N}.
\tag{ER22}
\]

The normalized pair law and its root marginal have exact scores

\[
\partial_\tau\pi_N(u,v)=\pi_N(u,v)[a_N(u)+a_N(v)],
\]

\[
\boxed{\partial_\tau\nu_N(u)
=\nu_N(u)[a_N(u)+(K_Na_N)(u)].}
\tag{ER23}
\]

All statements are at each fixed scale with absolutely summable Gaussian derivatives. No pure power or theta approximation is used.

Using the fixed physical contact kernel and the changing source weights gives

\[
\boxed{
\delta_N'=2\langle Ja_N,g_N\rangle_{\pi_N}
=4\langle a_N,h_N\rangle_{\nu_N}
=4\langle a_N,(I+W_{0,N})v_N\rangle_{\nu_N}.
}
\tag{ER24}
\]

The last expression is also

\[
\delta_N'
=4\langle a_N,v_N\rangle_{\nu_N}
+4\mathbb E[X_N^2X_N'Y_{v_N}].
\tag{ER25}
\]

Neither summand has a sign or an integrable bound from ER8 or ER21. The Gaussian source chooses \(a_N\) independently of this corrector equation. Identifying \(a_N\) with \(-v_N\) would define a different source evolution and would not be the original scale flow.

The first equality also concerns only the fourth-defect coefficient. Every higher even spectator sector in the full MGF equation retains its own source list and its original \(M_N(z)\) denominator. None is replaced by ER9.

## 5. One exact source-weight cancellation and the remaining signed term

There is a direct fixed-site calculation of the operator variation. Write \(\mathsf M_r\) for multiplication by a scalar endpoint function \(r\). For fixed sites and finite probes, differentiation of ER3 gives

\[
\boxed{K_N'=K_N\mathsf M_{a_N}-\mathsf M_{K_Na_N}K_N.}
\tag{ER26}
\]

For \(W_N\), the same differentiation gives the additional term

\[
\boxed{
W_N'=W_N\mathsf M_{a_N}-\mathsf M_{K_Na_N}W_N+2C_N,
\qquad
C_N(u,v)=
\frac{f_N(v)\mathbb E[\sigma_u\sigma_vX_NX_N']}
{(Gf_N)(u)}.
}
\tag{ER27}
\]

Indeed, the derivative of the source ratio contributes the first two terms; the derivative of \(X_N^2\) contributes \(2X_NX_N'\). This is an identity of differentiated kernel entries, or of their absolutely convergent action on finite probes at fixed scale. It does not assert bounded operator-norm differentiability on one fixed \(L^2\) space while \(\nu_N\) changes.

The new polarized term has bilinear form

\[
\langle r,C_Ns\rangle_{\nu_N}
=\mathbb E[X_NX_N'Y_rY_s].
\tag{ER28}
\]

There is a useful exact cancellation on the constant probe. Since \(Y_1=X_N\) and \(X_N'=Y_{a_N}\), ER28 gives \(C_N1=W_Na_N\). Consequently the first derivative of the endpoint response closes without a new polarized input:

\[
\boxed{
m_N'=\frac32(K_N-W_N)a_N-m_N(K_Na_N).
}
\tag{ER29}
\]

This also follows directly by differentiating the ratio in ER16: the derivative of \(\mathbb E[\sigma_uX_N^3]\) is \(3\mathbb E[\sigma_uX_N^2X_N']\). The factor \(3/2\) is therefore fixed by the actual cubic response. No new source or denominator is introduced.

Writing
\[
\mathsf A_N=\mathbb E_{\nu_N}a_N^2,\qquad
\mathsf B_N=\mathbb E(X_N')^2
=\langle a_N,K_Na_N\rangle_{\nu_N},\qquad
D_{a,N}=D(f_N,f_N,a_Nf_N,a_Nf_N),
\]
the exact Gaussian score identity is
\[
a_N'=-2a_N-(\mathsf A_N+\mathsf B_N)1.
\tag{ER30}
\]
For completeness, differentiate \(\mathbb E_{\nu_N}a_N=0\) with ER23 to obtain \(\mathbb E_{\nu_N}a_N'=-(\mathsf A_N+\mathsf B_N)\). Direct differentiation of \(a_N=|x|^2/N^2-k_N\) then gives ER30 and \(k_N'=\mathsf A_N+\mathsf B_N-2k_N\). The sequence branch independently derived the same two identities.

Because \(\mathbb E_\nu W_Na_N=\langle W_N1,a_N\rangle_\nu=-\delta_N'/2\), ER29 is equivalently
\[
h_N'=\frac32(K_{0,N}-W_{0,N})a_N
-m_N(K_Na_N)-\frac{\delta_N'}4\,1.
\]
Differentiate ER24, keeping the changing measure ER23. Its three contributions are
\[
\frac{\delta_N''}4
=\langle a_N',h_N\rangle_{\nu_N}
+\langle a_N,h_N'\rangle_{\nu_N}
+\langle a_Nh_N,a_N+K_Na_N\rangle_{\nu_N}.
\]
The terms containing \(a_Nh_NK_Na_N\) cancel. The remaining exact scalar equation is
\[
\boxed{
\delta_N''+2\delta_N'
=6D_{a,N}-4\delta_N\mathsf B_N
+4\operatorname{Cov}_{\nu_N}(m_N,a_N^2).
}
\tag{ER31}
\]
Equivalently,
\[
\delta_N''+2\delta_N'
+4\delta_N(\mathsf A_N+\mathsf B_N)
=6D_{a,N}+4\mathbb E_{\nu_N}[m_Na_N^2]\ge0.
\tag{ER32}
\]
Both nonnegative terms on the last right side have justified signs: DSS gives \(D_{a,N}\ge0\), and \(m_N,a_N^2\ge0\). The half-contraction also gives \(D_{a,N}\le(\mathsf A_N+\mathsf B_N)/2\). It does not assign a sign to the covariance in ER31, or make that covariance integrable in logarithmic scale. This is an actual source-weight cancellation with a remaining signed observable, rather than a dissipative closure.

For nonconstant probes, ER28 is not the nonnegative squared-field form ER5. In particular \(W_{0,N}\ge0\) alone supplies no sign to it. There is nevertheless a useful uniform size bound, subsequently derived by the sequence branch and independently checked by root and here. Put \(q_N(x)=|x|^2/N^2\) and \(Z_N=M_{q_Nf_N}\). Gaussian broadening and the retained all-ratio variance estimate give \(\mathbb E_{\nu_N}q_N^2\le C\), hence \(\operatorname{Var}(Z_N)+k_N^2\le C\) for \(N\ge1\). The first two sources \(q_Nf_N,q_Nf_N\) are nonnegative, so DSS and covariance Cauchy–Schwarz yield
\[
\mathbb E[Z_N^2Y_r^2]
\le\operatorname{Var}(Z_N)\operatorname{Var}(Y_r)
+2\operatorname{Cov}(Z_N,Y_r)^2
\le3\operatorname{Var}(Z_N)\|r\|_{\nu_N}^2.
\]
Since \(X_N'=Z_N-k_NX_N\), ER7 now gives \(\mathbb E[(X_N')^2Y_r^2]\le C\|r\|_{\nu_N}^2\). Applying Cauchy–Schwarz to ER28 and using its symmetry proves
\[
\boxed{
\|C_Nr\|_{\nu_N}^2\le C\langle r,W_Nr\rangle_{\nu_N},
\qquad
\|C_Nv_N\|_{\nu_N}^2\le C\delta_N(1-\delta_N),
\qquad N\ge1.
}
\tag{ER33}
\]
The second inequality uses the actual corrector energy ER20–ER21. Thus \(\sup_{N\ge1}\|C_N\|<\infty\). The uniform second radial moment follows directly from \(q_N^2w_N\le Cw_{\sqrt2N}\), covariance Cauchy–Schwarz, and \(V_{\sqrt2N}/V_N\le C\); there is no exponent assumption.

The identity \(C_N1=W_Na_N\) does not remove \(C_Nv_N\) for a general corrector, but ER33 controls its static magnitude. It supplies no integral decay for that response. The score multiplication terms in ER26–ER27 and the changing centering projection still need their own control for any scale differentiation of the corrector. The supplement makes no infinite-dimensional differentiability assertion about \(v_N\) from these static bounds.

The centered cubic response \(h_N\), the Gaussian velocity \(a_N\), and the covariance in ER31 are explicit original-state quantities. The calculation has not produced a convergent scale primitive or an integrable forcing. It identifies precisely what remains after the direct use of the half-contraction.

## 6. Source and verification scope

The full native pair-Palm proof and the full native dipole-translation manuscript were read in this flow branch. Root's complete centered-endpoint contraction draft, AC1–AC21 before its later notation and Schur-bound additions, was independently read, and its domain, half-contraction, exact fourth-defect derivative and finite calibration were reconstructed. This supplement does not require those later additions.

The complete primary DSS finite proof and both scalar-corollary arguments were freshly read earlier in this branch. The only imported consequence is the fixed-source fourth-cumulant slice positivity, not arbitrary pair-space PSD or a finite-field Loewner order. Finite current switching and the repeated-occurrence four-point identity retain the primary and own-source scope recorded in the dipole ledger. The ordinary spin covariance positivity and the identities above provide the remaining proof.

Root independently reconstructed ER29 and proposed retaining the scalar second-derivative calculation, which was then derived here from the exact Gaussian score and changing endpoint measure. The sequence branch supplied the independent ER30 derivation and the uniform polarized estimate ER33. Its complete deterministic-interface draft was read, and the polarized estimate was independently re-proved above. The all-ratio primary and fixed-small-Fourier-domain repair retain the complete section-reading scope recorded in the sequence cross-review ledger.

Every equality and energy bound in ER1–ER33 is derived in this supplement, with the stated collaborative credits. No numerical experiment, mathematical executable, or finite graph search is evidence for these statements. The complete pre-ER33 draft passed independent sequence-branch reconstruction; its byte identity and the final addition are retained in the ledger. The original fixed pure-power amplitude, full-sequence non-Gaussian field, and final OS and Möbius obligations remain open.
