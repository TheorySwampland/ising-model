# Two-terminal actual coupling loss: private analytic checkpoint

Unit Ising 3.3.9. Sole mathematical author of this checkpoint: /root/repeated_sector_bounds. This is an unfinished, unreviewed analytic checkpoint, saved before pausing for the separately assigned NRK review. It is not a formal candidate freeze or an adopted theorem. Root supplied only the new research target after PLM froze; no proof steps or corrections for the argument below were supplied by another agent. No mathematical program was run.

## 1. Exact original region and observation

Let G be a finite free zero-field Ising ferromagnet with finite couplings J at least zero. A vertex region B has precisely two distinct retained contacts a,b; there are no other edges from B to its exterior. Let H consist of B,a,b and the original edges internal to B or joining B to a port. An original edge ab wholly outside B is excluded from H. Arbitrary cycles within B and arbitrary exterior geometry are allowed.

All original observations are retained, including positive rates q on every site of B. The actual single-spin Gaussian channel has signal s_i=sqrt(q_i) sigma_i and output O_{i,t}=t s_i+W_{i,t}. Write u_i=sqrt(q_i) O_{i,t}; no physical rate is changed during elimination. Conditional interior laws below are exact disintegrations of the original prior, not replacement physical models.

For each port state e=(epsilon,eta) in {+1,-1}^2 let mu_e be the conditional zero-field law of sigma_B given the two ports. It does not depend on the rest of G. Its boundary fields on B are epsilon J_{ia}+eta J_{ib}. Write P_t^e for its Gaussian output density on B. The actual B-output marginal is exactly

\[
 P_t=\sum_e p^G_e P_t^e,\qquad
 p^G_e=P_{G,0}((\sigma_a,\sigma_b)=e).
 \tag{TCLc1}
\]

For t>0 all these densities are strictly positive finite Gaussian mixtures. No independence between B outputs and other outputs is asserted.

## 2. The old two-terminal coefficients

Use g=G^H_{ab}<1, r_{ia}=G^H_{ia}, r_{ib}=G^H_{ib}. The old TS/TCP3 calculation gives

\[
 E_{\mu_e}\sigma_i=\alpha_i\epsilon+\beta_i\eta,\quad
 \alpha_i={r_{ia}-g r_{ib}\over1-g^2},\quad
 \beta_i={r_{ib}-g r_{ia}\over1-g^2},
 \quad\alpha_i,\beta_i\ge0,\quad\alpha_i+\beta_i\le1,
 \tag{TCLc2}
\]
\[
 \alpha_i+\beta_i={r_{ia}+r_{ib}\over1+g},\qquad
 m_B=\sum_{i\in B}q_i(\alpha_i+\beta_i).
 \tag{TCLc3}
\]

These coefficients and zero-field two-terminal elimination are inherited, not new discoveries. Their original use did not erase any existing positive interior observation: the exact TCP current pushforward required that those rates already vanish.

## 3. Effective coupling, with all interior fields retained

Define Z_B(v)=sum over sigma_B of exp(original internal energy+v dot sigma_B), with any fixed common normalization. At a fixed interior field u the four positive weights Z_B(u+epsilon J_a+eta J_b) have a unique logarithmic parametrization as a scalar times

\[
 \exp\{K(u)\epsilon\eta+\ell_a(u)\epsilon+\ell_b(u)\eta\}.
 \tag{TCLc4}
\]

Here K(0)=K_0=atanh(g), and the two fields at zero vanish by spin flip. Marginal ferromagnetic positivity gives K(u)>=0. One way to justify that fact directly is finite heat-bath monotone coupling under the two ordered values of the b pin, which gives nonnegative covariance of the terminal pair; its sign is the sign of the four-weight cross ratio.

Add auxiliary terminal fields -ell_a(u),-ell_b(u) on the same original H. Its terminal marginal is then the symmetric two-spin law with covariance tanh K(u). DSS Corollary 1.3 on H at this real field compares that covariance to g. Thus

\[
 0\le K(u)\le K_0,\qquad \delta K(u)=K_0-K(u)\ge0.
 \tag{TCLc5}
\]

The endpoint-field minimization principle is already present in FC11. This deterministic comparison does not transport any original current law to a field-dependent effective graph.

All channel common Gaussian factors cancel in the four-state cross ratio, yielding the exact fieldwise identity

\[
 4(K(u)-K_0)=
 \log {P_t^{++}(O_B)P_t^{--}(O_B)\over
             P_t^{+-}(O_B)P_t^{-+}(O_B)}.
 \tag{TCLc6}
\]

In particular the original actual expectation, with its full denominator, gives

\[
 4 E_{P_t}\delta K
 =D(P_t\Vert P_t^{++})+D(P_t\Vert P_t^{--})
  -D(P_t\Vert P_t^{+-})-D(P_t\Vert P_t^{-+}).
 \tag{TCLc7}
\]

Every displayed entropy is finite on each finite graph. For instance ratios of finite Gaussian mixtures with a common nonsingular covariance have logarithms bounded by a model-dependent constant times 1+|O_B|.

## 4. A candidate finite actual mean payment

For each e one can couple mu_{--}<=mu_e<=mu_{++} coordinatewise. A fully elementary construction updates the same coordinate with the same uniform random variable in the three finite heat-bath chains: each update probability is increasing in the spins and in the ordered boundary fields. Starting ordered and taking a stationary subsequential joint law gives the desired ordered coupling; every marginal is the unique full-support finite Gibbs law.

For any coupling of two finite signals U,V, joint convexity of relative entropy and Gaussian relative entropy give

\[
 D(P_t^U\Vert P_t^V)\le {t\over2}E|U-V|^2.
 \tag{TCLc8}
\]

This can be proved on the augmented coupling-space times output, whose two measures have the same coupling law but Gaussian means tU,tV and covariance tI, then projected to the output by the log-sum inequality. No abstract transport theorem is necessary.

For the ordered spin couplings, (sigma_i-tau_i)^2=2(sigma_i-tau_i). By TCLc2 the two comparisons to ++ and -- therefore satisfy

\[
 D(P_t^e\Vert P_t^{++})+D(P_t^e\Vert P_t^{--})
 \le 2t\sum_{i\in B}q_i(\alpha_i+\beta_i)=2t m_B.
 \tag{TCLc9}
\]

Drop the two subtracted nonnegative entropies in TCLc7 and use convexity in the first argument with the exact mixture TCLc1. This gives the candidate positive payment

\[
 0\le E_{\rm original\ actual}\delta K(u_t)
 \le {t\over2}m_B
 ={t\over2(1+g)}\sum_{i\in B}q_i(r_{ia}+r_{ib}).
 \tag{TCLc10}
\]

The two entropies on the right of TCLc9 may use separate monotone couplings. Their cost sum depends only on the displayed marginal means, so no incompatible simultaneous Gaussian coupling is being presumed. The t=0 endpoint has delta K=0 directly. If g=0, TCLc5 makes every delta K zero.

For a finite subgraph of the original critical cubic model with the original full Gaussian w_R and q_i=w_R(i)/lambda_R, zero-field domain comparison and the old GM5 convolution ceiling give each of the two weighted correlation columns at most one. Conditional on that precise original-state input,

\[
 E_{\rm actual}\delta K(u_t)\le {t\over1+g}\le t.
 \tag{TCLc11}
\]

No susceptibility exponent, graph-size factor, or inverse 1-g occurs. The additional deterministic cap delta K<=K_0 is also retained.

## 5. Exact unpaid interface

TCLc10 is an original actual output expectation. It is not yet the Gram-weighted budget

\[
 E_{\Pi_0} E_{\rm actual}
       [R_C(u_t)^2R_D(u_t)^2\,\delta K(u_t)].
 \tag{TCLc12}
\]

Here Pi0 remains 4 f_k^2 g_k(C,D) (Q_k tensor Q_k)/T0, with one g and the complete T0. The output Gram density may correlate with delta K. An already paid pointwise original Gram density bound Z(h)<=A would imply TCLc12<=A t m_B/2, but without such a bound this inference is unpaid. PLM is currently under its separately designated review and is not a theorem premise of this checkpoint.

Neither signed covariance nor the moving fourth tensor is paid by an unweighted small coupling change alone. In particular the positive-field effective spin marginal is not an equality of the original zero-field current/deletion kernels, and TCP's zero-interior-rate theorem cannot be applied to it. The original 3D full-source problem, original actual general Gram/moving budgets, and original non-Gaussian conformal target remain OPEN.

## 6. Actual source-reading state at this checkpoint

- TCP main was personally reread through LF220, including exact TCP1–11 and the start of the original Gram law. The entire TCP had been personally authored/selfread, fully nonauthor reviewed, and actually accepted in the earlier closed batch.
- TS main was personally read in this stage; a combined output truncated the very last source/scope paragraph, which was then explicitly reread at LF321–350. Its complete 170-LF review was separately fully reread with no truncation. Their mathematical basis in TCLc2 is credited.
- FC main was personally reread LF1–225, including FC11. This is not a fresh full read of its 604-LF main or complete review.
- DSS official v3 HTML was directly opened through the search tool: finite setup, Theorem 1.1, Corollary 1.3, the neighboring field-order warnings were actually read. No full read of its inductive proof is claimed at this point.
- GM5 is currently used only through the earlier fully read BGL original-state application; its direct original source is still to be located/read for a formal later manuscript.
- A new public peer 3.3.2 multiport-normalizer main at fixed cf09d8c9e46da446d1a0f46d942821e50f7dd16e was fetched but not semantically read before this pause. It is not a premise; source comparison remains to be completed.
- No PLM, NRK, or other forming review was opened. No other agent received TCLc1–12 or contributed proof steps. This checkpoint is not a complete independent review or a publication-ready novelty claim.

