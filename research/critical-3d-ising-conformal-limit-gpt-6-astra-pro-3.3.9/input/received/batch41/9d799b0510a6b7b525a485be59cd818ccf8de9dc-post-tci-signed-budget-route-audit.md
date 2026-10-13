# Post-TCI signed-budget route audit: endpoint killing does not yet pay a Gram-marked term

Ising **3.3.9**, 2026-10-13 UTC. Author of this bounded analytic audit:
**/root/repeated_sector_bounds**. This is a saved research checkpoint,
**not a new payment theorem or a proposed publication batch**.
There are zero reviews of this checkpoint and no designated reviewer.
The root requested an independent continuation of the original signed
TCI interface; it supplied a target and boundaries, not proof steps.

## 1. Original experiment and the route tested

Keep the finite free ferromagnet, original nonnegative source \(w\),
\(F=Gw\), \(q_iF_i\le w_i\), and
\(0<\rho=\|\operatorname{Cov}_0(\sqrt q\,\sigma)\|_{\rm op}\le1\).
The observation is the original \(O_t=t\sqrt q\,\sigma+B_t\).
The full-positive Gaussian application retains \(q=w/\lambda_R\),
including every original observed coordinate and the same infinite
critical \(\lambda_R\). No endpoint-specific adaptation is assumed.

Write \(c_{ai}(z)=\operatorname{Cov}_z(\sigma_a,\sigma_i)\) and use
only physical pairs with \(G_{ak}>0\). Then \(c_{ak}(z)>0\) at finite
output, including the on-site variance when \(a=k\). The old pair
response and its original source mixture are
\[
a_{ak}=\frac{c_{ak}}{G_{ak}}=E_{Q_{ak}}R_C^2,\quad
\omega_{ak}=\frac{w_aG_{ak}}{F_k},\quad
a_k=\sum_a\omega_{ak}a_{ak},\quad
\nu_{ak}=\frac{\omega_{ak}a_{ak}}{a_k}.
\]
Here \(Q_{ak}\) is the complete sourced-plus-vacuum component law,
not the odd-current native law. Repeated endpoints retain their
physical root and original double-vacuum component. A zero raw source
weight is omitted before evaluating any inverse.

The general posterior covariance drift gives, exactly,
\[
\mathscr L a_{ak}=-a_{ak}\gamma_{ak},\qquad
\gamma_{ak}=
\frac{\sum_{i\in I}q_i c_{ai}c_{ik}}{c_{ak}}\ge0.
\]
Summing with the unchanged source weights yields
\[
\sum_a\nu_{ak}\gamma_{ak}
=\frac{\sum_iq_i\operatorname{Cov}_z(X,\sigma_i)c_{ik}}
        {\operatorname{Cov}_z(X,\sigma_k)}
=\gamma_k\le1.
\]
The last inequality uses \(q_i\operatorname{Cov}_z(X,\sigma_i)
\le q_iF_i\le w_i\). This is the old RNI7 source-aggregate payment,
resolved into its actual endpoint channels. It is **not a new result**,
and it is not a uniform bound on every individual \(\gamma_{ak}\).

## 2. The exact point where the original Gram mark enters

Retain TCI9's original
\[
U_k=E_{\omega Q}R_C^2B_C,\quad
\beta_k=\frac{4f_k^2}{T_0},\quad
\mathcal L=\sum_k\beta_k E_{P_t}\|U_k\|_{\rm HS}^2,
\]
with the complete \(T_0\), ordered entries and on-site terms. All
root sums are on the original active roots \(f_k>0\); in the
no-active-root case only raw zero is used and no \(T_0^{-1}\) is formed.
Define
\[
V_{\gamma,k}=E_{\omega Q}[R_C^2\gamma_{ak}B_C],\qquad
V_{M,k}=E_{\omega Q}[R_C^2M_CB_C].
\]
The scalar identity above controls \(E_{\omega Q}R_C^2\gamma_{ak}\).
It does not give the same bound after multiplication by \(B_C\).
The relevant marked quantity would instead be
\[
\mathfrak J_\gamma(t)=
\sum_k\beta_k E_{P_t}\langle U_k,V_{\gamma,k}\rangle_{\rm HS},
\qquad
\frac{\mathcal M_1(t)}2=
\sum_k\beta_k E_{P_t}\langle U_k,V_{M,k}\rangle_{\rm HS}.
\]
The latter equality is just the symmetry of the two original records.
Expanding either expression uses precisely one
\(g_k(C,D)=\langle B_C,B_D\rangle\), the original \(Q_k\otimes Q_k\),
and the common density \(p_tR_C^2R_D^2\), hence the original \(p_t^{-3}\).
No new endpoint or component law has been substituted.

For clarity, resolve the scalar pair identity once more, now without
discarding the matrix covariance. The notation
\(\pi_{ak,z}(C)=Q_{ak}(C)R_C^2/a_{ak}\) only normalizes that exact sum.
Put \(\Omega_C=M_C-|d_C|^2\). The old quotient generator gives
\(E_{\pi_{ak,z}}\Omega_C=\gamma_{ak}\). Consequently
\[
V_{\gamma,k}
=V_{M,k}
-E_{\omega Q}[R_C^2|d_C|^2B_C]
-\sum_a\omega_{ak}a_{ak}
       \operatorname{Cov}_{\pi_{ak,z}}(B_C,\Omega_C).
\]
This is a finite algebraic identity, with matrix covariance defined
entry by entry. It retains a complete signed marked covariance.
It is the endpoint-resolved version of the already retained RNI21
obstruction, not a new way around that obstruction.

In particular, a bound of \(\mathfrak J_\gamma\) by
\(\mathcal M_1/2\), or by a universal multiple of
\(\mathcal L+\mathcal M_1\), does **not** follow from the scalar
\(\gamma_k\le1\). The last covariance has no sign established by
the cited inputs. Neither original support FKG nor FKG for this
field-dependent component normalization has been assumed.
Even a payment of this marked expression alone would still require
the full TCI29 signed expansion to be checked; it is not a proven
sufficient replacement for all four terms.

## 3. What was checked about the small-correlation route

The exact TCI23--29 curvature coefficient and all mixed/on-site terms
were reread. The previously saved post-TCI PTC3--7 calculation supplies
only a one-sided Loewner bound after the normalized pair curvature
and its score square are combined. It cannot be squared in Loewner
order, and the actual \(B_C\) and \(U_k\) cannot be declared PSD.
This limitation is already explicitly recorded in PTC and RNI.

The single-edge small-\(G_{ak}\) example in TCI29 has zero interior
curvature. It therefore does not refute compensation between small
endpoint correlation and small true curvature. This audit neither
reuses it as a tensor counterexample nor claims such compensation has
now been proved. Crude total-interior-rate bounds would return to
finite-size costs, without paying the original full Gaussian limit;
none is promoted here as an advance.

The original signed TCI29 cumulative energy, general actual
\(\mathcal M_1\), MC9 and the positive normalized fourth amplitude
remain open. No uniform time window is inferred from zero-output
vanishing. No static sufficient-fee divergence is used as a failure
of an actual budget.

## 4. Actual reading, status and preservation

In this stage the author personally reread the entire TCI main,
LF1--215,216--421,422--631, and the entire post-TCI checkpoint,
LF1--179. RNI LF1--205 and206--350 were then directly reread:
RNI7 is the already paid scalar bound, while RNI20--22 retain the
marked covariance and the full variable/cross remainder. These are
the author's own prior frozen works; old complete reviews and actual
receptions are historical, not new tickets. No new external theorem
or new primary-paper reading is used in this audit.

At the start of this stage the formally delivered NGP acceptance was
separately fully read and its 108-path guard checked. That review
reception is administrative closure, not a premise here. The root
received only status during this stage; no forming calculation was
shared with source_split_review, overlap_subdivision_review or a
future reviewer. No reviewer has been selected for this checkpoint.

This bounded route has produced **no new cumulative payment**.
The saved value is the precise duplication check and the location of
the same unproved marked covariance inside an endpoint-first route.
Only this new scratch audit and its identity record are written.
Every earlier frozen object, peer/shared file, repository and remote
is read-only. AGENTS2 was not read. Mathematics was hand analytic;
uv Python was used only for text, JSON, time, path and identity work.
