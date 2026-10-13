# Working reduction: the genuine fixed-B local PSD question after pinning

Unit Ising 3.3.5. Date 2026-10-13 UTC.
Mathematical coauthors: /root/resume_slp_reception and /root; each has
zero independent votes. The writer derived the reduction; root checked
the one/two-pin conditional-mean argument and requested this record.
This is an unfrozen partial result, not an independent review or a
proof of the general fixed-mark comparison. This round of PSD search
ends with the exact remaining condition below. No numerical screening,
general-mark counterexample, or extra small-graph example is used.

## 1. Disintegrate the original full source without changing it

Let G be the zero-field spin correlation matrix of a finite ferromagnetic
Ising graph with finite couplings. Write B_C=G-G_(V\C), with the
induced-complement correlation matrix zero-extended. Keep the original
full nonnegative source X=sum_a w_a sigma_a and its original Q_k.
For F_k=sum_a w_a G_ak>0 the exact source-endpoint decomposition is

\[
 Q_k=\sum_{a:G_{ak}>0}\frac{w_aG_{ak}}{F_k}Q_{ak}.    \tag{PS1}
\]

Q_ak is the complete union root-component law of one current with
sources {a} symmetric-difference {k} and one vacuum current. Both
physical marks belong to C, including the coincident channel a=k.
Zero-weight channels are absent. Equation PS1 is an algebraic
disintegration of the full original law, not a change to the source
or a proposed recalibration of the original observation rates.

For fixed physical i,j, the genuine mark is b_C=B_C(i,j)>=0.
It suffices to establish E_Qak[b_C B_C]>=0 in Loewner order for
every nonzero channel: PS1 then restores the complete full-source
average. A pure-channel failure need not survive an arbitrary fixed
source mixture, so that implication is not reversed here.

The following algebra uses unweighted spins. For original nonnegative
q, B_C^q=D_q^(1/2) B_C D_q^(1/2), and its marked average equals
sqrt(q_iq_j)D_q^(1/2)E[b_C B_C]D_q^(1/2). Thus an unweighted PSD
proof implies the original weighted one. Zero-rate labels are raw
zero; no division by a zero q is used.

## 2. Exact Schur-complement characterization

Fix a,k and let S={a,k} as a physical set, so |S| is one or two;
put T=V\S. Every C contains S. Set m=E_Qak b_C.
If m=0 then b_C=0 almost surely and E[b_C B_C]=0 exactly.
For m>0 let mu_b(C)=b_C Q_ak(C)/m be only the algebraic mark tilt.
Because complement rows and columns on S vanish,

\[
 \frac{E[b_CB_C]}m=
 \begin{pmatrix}
  G_{SS}&G_{ST}\\
  G_{TS}&G_{TT}-E_{\mu_b}(G_{V\setminus C})_{TT}
 \end{pmatrix}.                                    \tag{PS2}
\]

The zero-field finite Ising law has full support. Consequently
G_SS is positive definite for the distinct physical spins in S.
The usual congruence eliminating the ST block gives the equivalence

\[
 \boxed{\quad E_{Q_{ak}}[b_CB_C]\succeq0
 \iff
 E_{\mu_b}(G_{V\setminus C})_{TT}
       \preceq G_{TT}-G_{TS}G_{SS}^{-1}G_{ST}.\quad} \tag{PS3}
\]

If T is empty, the residual condition is empty and PS2 is PSD.
This is the ordinary Schur complement of the actual marked matrix,
not an entrywise comparison or an independent-components assumption.

## 3. The right side is an actual pinned conditional covariance

Global spin flip implies that E[sigma_T | sigma_S] is an odd
function on the one- or two-spin cube. When |S|=2 every odd
function on that cube is linear in its two coordinates: the constant
and product terms of its four-term Fourier expansion are even.
When |S|=1 the same conclusion is immediate. Thus

\[
 E[\sigma_T\mid\sigma_S]=L\sigma_S,\qquad
 L=G_{TS}G_{SS}^{-1}.                               \tag{PS4}
\]

The coefficient follows by multiplying by sigma_S^T and averaging.
The law of total covariance now proves

\[
 G_{TT}-G_{TS}G_{SS}^{-1}G_{ST}
       =E[\operatorname{Cov}(\sigma_T\mid\sigma_S)]. \tag{PS5}
\]

Therefore the precise remaining assertion is a Loewner comparison
between the genuine mark-tilted deleted zero-field covariance and
the actual spin covariance averaged after pinning one or two physical
source/root spins. Both sides are PSD individually; that fact alone
does not order them. Entrywise domain monotonicity does not prove PS3.
This note does not establish that missing comparison or provide a
strict Ising counterexample to it.

## 4. The vacuum-root channel isolates a covariance slice

For real physical field h, set R_C(h)=zeta_(V\C)(h)/zeta_V(h),
where zeta_U=Z_U(h)/Z_U(0), and delta_i^C=m_i-m_i^(V\C),
with complement means zero-extended. For a=k, let g_u=G_ku.
The original finite current identity is
E_Qkk R_C(h)^2=Var_h(sigma_k)=1-m_k(h)^2. Two field derivatives
at zero, using Hess log R_C(0)=-B_C, give exactly

\[
 E_{Q_{kk}}B_C=g g^T,\qquad m=g_i g_j.               \tag{PS6}
\]

Equivalently, the repeated-source fourth cumulant is
kappa_4(sigma_k,sigma_k,sigma_u,sigma_v)=-2g_u g_v.
For m>0, the Schur residual of E[b_C B_C] on T=V\{k} is consequently

\[
 E[b_C(B_C)_{TT}]-m g_Tg_T^T
       =\operatorname{Cov}_{Q_{kk}}
                         (B_C(i,j),(B_C)_{TT}).    \tag{PS7}
\]

The covariance here is entrywise between one scalar mark and a
matrix-valued observable. Positivity of the covariance Gram matrix
indexed by pairs (i,j) does not imply PSD of this reshaped fixed-pair
slice. A proof of that extra property for the actual current law
would be substantive. Root-coincident constant marks give a zero
Schur residual, as expected; this does not settle general marks.

## 5. A derivative identity leaves an explicit unpaid square subtraction

For the diagonal genuine mark b_C=B_C(i,i)=1_(i in C), the old
finite RP8 identity, before summing observation coordinates, reads

\[
 E_{Q_{ak}}\!\left[R_C(h)^2
             \{1_{\{i\in C\}}-(\delta_i^C(h))^2\}\right]
 =\frac{\operatorname{Cov}_h(\sigma_a,\sigma_i)
             \operatorname{Cov}_h(\sigma_k,\sigma_i)}{G_{ak}}.
                                                               \tag{PS8}
\]

Let v be any real vector and V_v=sum_u v_u sigma_u. Differentiate
twice along h=epsilon v at zero. First derivatives vanish by spin
flip; the second derivative of R_C^2 is -2v^TB_Cv and that of
(delta_i^C)^2 is 2(B_Cv)_i^2. Hence

\[
 E[1_{\{i\in C\}}\,v^TB_Cv]
 =-\frac{G_{ki}\kappa_4(\sigma_a,\sigma_i,V_v,V_v)
          +G_{ai}\kappa_4(\sigma_k,\sigma_i,V_v,V_v)}{2G_{ak}}
       -E[(B_Cv)_i^2].                             \tag{PS9}
\]

This is not a sum-of-squares proof: the displayed square is subtracted.
Discarding it would give the wrong direction for the desired lower
bound. Any switching or multi-current proof must still pay this
comparison or prove PS3 by another mechanism. No additional search
or unproved positivity is recorded here.

The direct old identities used are the source decomposition and RP1/RP8
from root-pair-posterior-budget.md, actually read through section4,
and the already established definition of the genuine B mark.
All new reductions are hand linear algebra and finite differentiation.
No old frozen object or other unit is changed. General fixed-B local
PSD, fixed-B global domination, the positive-time original HS fee,
and the critical 3D conformal-limit goal remain OPEN.
