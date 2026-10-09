# Exact source-normalizer compensation in the original NS history

2026-10-09 UTC. Ising 3.3.4. Author: audit_native. **Analytic candidate; author checks complete, nonauthor review remains separate.** No frozen file or original query policy is changed. This note gives an actual stopping-event bound, not an upper bound for the outstanding small-source occupation.

The complete original cylinder contains both residual source normalizers. Erasing these factors by a genuine history likelihood requires an explicit compensator. Its nonbridge part is a vacuum partition decrement and its bridge part counts forced odd answers. The resulting likelihood is a martingale at every finite horizon. It yields a quantitative original-law bound for first reaching a small component source correlation before the compensator exceeds a prescribed level. Without that level restriction there is no small-source probability claim.

The construction below uses an auxiliary probability only to prove identities and inequalities under the original NS law. This auxiliary probability is not a sourced current law and is never substituted for μ, Q₁, P₂ or the selected K/m response. Its critical stopping time is not asserted finite.

## 1. Fixed original law, global and local sources

First work on a finite connected simple graph G with strictly positive finite couplings and common tangent $t\in(0,1)$. Conditional on a fixed physical generating pair $(a,b)$, the original law $\mu^{ab}$ draws a first parity with source $a\triangle b$ and an independent vacuum second parity. The nominal NS policy always chooses the first vertex in the union of its two residual source sets and its first unread incident edge, queries both parities, and stops when both nominal sources vanish. Use any fixed deterministic orders; the query policy is exactly NS4–5. At a prefix after k answers denote its residual graph and sources by $H_k,S_{1,k},S_{2,k}$.

All actual residual sources are feasible on each component. Distinguish their full correlations from the source correlation of the next query component:
\[
\bar s_{j,k}=g_{H_k}(S_{j,k})\in(0,1],\qquad
s_k=g_{H_k|C(e_k)}(S_{1,k}\cap C(e_k)).
\tag{NC1}
\]
The second expression is defined only while a next query exists. Component factorization and the bounds on ferromagnetic correlations give
\[
\bar s_{1,k}\bar s_{2,k}\le s_k.
\tag{NC2}
\]
Initially $(\bar s_{1,0},\bar s_{2,0})=(G_G(a,b),1)$. At normal completion both full correlations are one. Sources and physical labels reduce only where a spin/parity product calls for symmetric difference; repeated physical marks remain in their original prior.

Let the next query be $e=uv$ and put $D=H_k-e$ and $\gamma_e=G_D(u,v)$. For each colour, write $a_j=g_D(S_{j,k})$, $b_j=g_D(S_{j,k}\triangle uv)$. Then
\[
\bar s_{j,k}=\frac{a_j+tb_j}{1+t\gamma_e},\qquad
p_j=\frac{tb_j}{a_j+tb_j}.
\tag{NC3}
\]
Given the entire original prefix, the two answers are independent with these probabilities. If e is a nonbridge, $a_j,b_j>0$. If e is a bridge, $\gamma_e=0$ and exactly one of $a_j,b_j$ is positive for each feasible source. Its parity answer $\xi_j$ is forced, with $\xi_j=1$ precisely when either side contains an odd number of that colour's sources. These elementary source-feasibility facts refer to the actual residual graph, not an ambient plaquette.

## 2. An auxiliary reference that keeps all forced source parities

Define a reference probability $\mathsf R^{ab}$ on the same nominal record tree. It starts with the same physical pair and nominal charges and uses the same fixed query rule. At an actual nonbridge of its current feasible graph, it draws the two answers independently with probability
\[
\rho=\frac{t}{1+t}.
\tag{NC4}
\]
At a bridge it uses the two uniquely feasible source parities just described, with probability one. Every reference prefix remains feasible: a nonbridge leaves the component connected and toggles an even endpoint pair, and the forced bridge answer gives even source parity to both new components. If the policy has not stopped, a charged vertex therefore has an unread incident edge. On a finite graph this reference also stops after at most $|E(G)|$ queries.

This is a well-defined comparison probability, not an assertion that independent Bernoulli parities are a current sample. The feasible bridge clause matters. Using independent Bernoulli answers also at bridges would instead kill a positive reference mass; it would not give the normalized reference used here. No physical marks, original samples or actual observations are resampled in applying the following likelihood identity.

Define two actual prefix quantities, summing only already completed queries:
\[
K_k=\sum_{\substack{i<k\\e_i\ {\rm nonbridge}}}
 \log\frac{1+t}{1+t\gamma_{e_i}},\qquad
B_k=\sum_{\substack{i<k\\e_i\ {\rm bridge}}}(\xi_{1,i}+\xi_{2,i}),
\]
\[
b_t=\log(1/t),\qquad L_k=2K_k-b_tB_k.
\tag{NC5}
\]
At a bridge both answers in $B_k$ are known already from the pre-query sources. The quantity $L_k$ may be negative. It is not the ordinary covariance-loss clock, and $K_k$ is not the Gaussian-weighted query count. Let
\[
\boxed{\quad
M_k=G_G(a,b)\,\frac{\exp(-L_k)}
                     {\bar s_{1,k}\bar s_{2,k}}.
\quad}
\tag{NC6}
\]
All three quantities are frozen after a common observation stop.

**Exact likelihood.** On every feasible original prefix,
\[
M_k=\frac{d\mathsf R^{ab}|_{\mathcal F_k}}
          {d\mu^{ab}|_{\mathcal F_k}}.
\tag{NC7}
\]
Here stopped terminal records may be padded by a deterministic no-query symbol. At a nonbridge and for either answer $\xi_j$, the original probability is
$t^{\xi_j}s'_{j}/[\bar s_j(1+t\gamma_e)]$, where $s'_j$ is the next full source correlation. The reference probability is $t^{\xi_j}/(1+t)$. Thus their ratio is
$[\bar s_j/s'_j](1+t\gamma_e)/(1+t)$. Multiplying over the two colours gives exactly the increment in NC6. At a bridge, $s'_j=t^{-\xi_j}\bar s_j$, so the denominator change in NC6 is canceled by $\exp(b_t(\xi_1+\xi_2))$. Both laws give the same forced answers and the increment is one. Initially $M_0=1$. This proves NC7 by the ordinary sequential likelihood-product identity.

Consequently M is a nonnegative martingale on each finite graph, and for every common stop $\sigma\le\tau$,
\[
E_{\mu^{ab}}M_\sigma=1.
\tag{NC8}
\]
Taking $\sigma=\tau$ and using both terminal sources empty yields the exact original-law identity
\[
E_{\mu^{ab}}\exp(b_tB_\tau-2K_\tau)=G_G(a,b)^{-1}.
\tag{NC9}
\]
The right side is finite for every fixed feasible pair. It is not a bound independent of the physical pair or the source scale.

The elementary likelihood-product principle is standard. The content specific to this original NS experiment is the closed form NC6, the forced-bridge compensation, and the resulting source-aware stopping estimates below. In particular one must not erase $\bar s_1\bar s_2$ from a cylinder and call the remainder a probability without $\exp(-L)$.

## 3. The source entropy drift and what the compensator costs

Put $F_{j,k}=-\log\bar s_{j,k}\ge0$. On a nonbridge,
\[
E_{\mu^{ab}}[F_{j,k+1}-F_{j,k}\mid\mathcal F_k]
=\log\frac{1+t}{1+t\gamma_e}
-d_{\rm Ber}(p_j\Vert\rho).
\tag{NC10}
\]
Indeed, $a_j=\bar s_j(1+t\gamma_e)(1-p_j)$ and
$b_j=\bar s_j(1+t\gamma_e)p_j/t$. Substitute these two possible next correlations into the conditional logarithmic mean. The two logarithmic probability terms are the Bernoulli entropy, and rearranging gives NC10. At a bridge the exact increment is instead
\[
F_{j,k+1}-F_{j,k}=-b_t\xi_j.
\tag{NC11}
\]
Equivalently the same formula as NC10 holds with $\gamma_e=0$ and the appropriate deterministic Bernoulli divergence, but NC11 displays the source discharge explicitly.

For a finite graph and any common stop $\sigma$, summing these identities gives
\[
E_{\mu^{ab}}\sum_{\substack{k<\sigma\\e_k\ {\rm nonbridge}}}
\{d_{\rm Ber}(p_{1,k}\Vert\rho)+d_{\rm Ber}(p_{2,k}\Vert\rho)\}
=-\log G_G(a,b)+E_{\mu^{ab}}L_\sigma
 -E_{\mu^{ab}}(F_{1,\sigma}+F_{2,\sigma}).
\tag{NC12}
\]
Every term here is integrable on that finite record tree. It is also the relative-entropy chain rule for $\mu^{ab}$ against $\mathsf R^{ab}$, since the bridge kernels coincide and
$\log(d\mu/d\mathsf R)=-\log G_G(a,b)+L_\sigma-F_{1,\sigma}-F_{2,\sigma}$. At normal completion the last two source entropies vanish. NC12 does not put an upper bound on $E L_\sigma$; the initial entropy and the accumulated compensator have not been paid by l or δ.

Subtracting the two single-colour drift identities cancels the nonbridge vacuum term, but leaves a signed difference of Bernoulli divergences and the signed bridge discharge. This is not a nonnegative budget for first-colour response. In particular replacing that signed difference by its positive part would require a new estimate.

The complete source cancellation can also be seen directly in a cylinder. With $\mathcal Z_S$ the high-temperature parity partition, its original fixed-pair mass is proportional to
\[
\left(\prod_{e\in F}t^{\eta_1(e)+\eta_2(e)}\right)
\mathcal Z_{S_1}(H)\mathcal Z_{S_2}(H).
\tag{NC13}
\]
In the original Gaussian generating mixture the initial $G_G(a,b)$ cancels the initial sourced normalizer. At a current nonbridge,
$\mathcal Z_{S_j}(H)=\mathcal Z_0(D)(a_j+tb_j)$.
Multiplication by the genuine first-colour variation cost
$J=t|a_1b'_1-b_1a'_1|/(a_1+tb_1)^2$
therefore leaves the ratio
\[
\frac{a_2+tb_2}{a_1+tb_1}
\tag{NC14}
\]
in the raw prefix weight, not a complete cancellation of its denominator. The target prior cancels exactly as in N/T/SFN; it does not remove NC14. NC6 supplies a consistent history likelihood for source erasure, but its compensator and the unequal-colour source ratio cannot both be discarded. This calculation preserves every actual residual charge.

## 4. A true first-small-source probability bound

Fix a common stopping time $\sigma$ and an event A determined by its stopped record, contained in $\{\sigma<\tau\}$, so that the next query component and $s_\sigma$ exist. Suppose, on A,
\[
s_\sigma\le\kappa,\qquad L_\sigma\le H,
\qquad 0<\kappa\le1,\quad H\in\mathbb R.
\tag{NC15}
\]
By NC2 and NC6, $M_\sigma\ge G_G(a,b)e^{-H}/\kappa$ on A. Thus
\[
\boxed{\quad
\mu^{ab}(A)\le\min\{1,\kappa e^H/G_G(a,b)\}.
\quad}
\tag{NC16}
\]
This applies to a first-hit event or any other single stopped event. It does not bound a sum over all small-source visits. It requires no lower bound for the source at earlier prefixes.

Now restore the unchanged Gaussian generating prior
$\pi(a,b)=w_aw_bG_G(a,b)/V$, and any independent target pair with that same original prior. The stopping rule and event may depend on all four marks. Conditioning on those marks, NC16 is uniform in the targets. Hence the actual marked original law P satisfies
\[
P(A)\le \mathcal I_R(\kappa e^H)
:=\frac1V\sum_{a,b}w_aw_b\min\{G_G(a,b),\kappa e^H\}
\le\min\{1,C_R\kappa e^H\},
\]
\[
C_R=\frac{W_R^2}{V},\qquad W_R=\sum_aw_a.
\tag{NC17}
\]
There is no Gaussian source renormalization in this assertion. Both the exact capped sum and the displayed weaker bound use its original pair law. For the actual fixed-R full Gaussian, $W_R,V$ are finite and positive. No uniform bound for $C_R$ is asserted.

At a counted RA prefix before its first exit, the first-colour likelihood is
$Z_k=r_{1,k}/(cG_G(x,y))<M$. If A stops at such a prefix, the proper N/RA likelihood identity gives
\[
\boxed{\quad Q_1(A)=E_P[Z_\sigma;A]
\le M\mathcal I_R(\kappa e^H)
\le MC_R\kappa e^H.\quad}
\tag{NC18}
\]
This uses the actual stopped Q₁, not the selected response probability K/m. It is a paid stopping-event estimate for a small source with a controlled compensator. A small source alone has not been shown rare under either P or Q₁.

## 5. A conditional scalar exit obligation from RA and SFN

This section records a precise conditional consequence, not an extra small-deficit theorem. Keep RA's original flags and stop $\sigma_{\rm RA}$. Shorten that observation by the following two tests only while RA would still perform a query: first stop if $L_k>H$, and otherwise stop if $s_k\le\kappa$. Call the first-exit events $E_L,E_s$, and the resulting common stop $\sigma'$. The underlying original query policy is unchanged; a full T continuation may still be used for probability estimates as in RA. Original RA flags take priority, and the new energy flag has priority over the source flag. Thus on $E_s$, the hypotheses of NC15 and $Z<M$ hold. Put
\[
q_L=Q_1(E_L),\qquad q_s=Q_1(E_s)
\le M\mathcal I_R(\kappa e^H).
\tag{NC19}
\]
Every query counted before $\sigma'$ has component source correlation greater than κ. Peer SFN's exact original-law bound $s_k^2J_{xy,k}\le\Delta_{xy,k}$ therefore pays the entire first-colour variation:
\[
\mathfrak J^{\sigma'}=\frac1V E_\mu
\sum_{\substack{k<\tau\\e_k\ {\rm nonbridge}}}\sum_{x,y}
w_xw_y\,\mathbf1_{\{k<\sigma'(x,y)\}}J_{xy,k}
\le\kappa^{-2}l.
\tag{NC20}
\]
This is a direct use of SFN, including its component-local source weight; it is not a new source-minor inequality. As $a_k=cZ_k>c\eta$ at every counted RA prefix and $h_1^2\le2|q_1-p_1|$,
\[
\mathcal H_1^{\sigma'}\le
\frac{2}{\sqrt{c\eta}}\kappa^{-2}l.
\tag{NC21}
\]

In RA's upper-exit argument, a full separating Q₁ history can now also end at $E_L$ or $E_s$. The same union bound therefore adds only $c(q_L+q_s)$ to its displayed $\varepsilon_*$. Its terminal-affinity argument, with no other alteration, gives
\[
\mathcal H_1^{\sigma'}
\ge2A_0-2\sqrt{c/M}-\varepsilon_*-c(q_L+q_s).
\tag{NC22}
\]
Here $A_0$ is AF's initial affinity excess and
$\varepsilon_*=cMd+c\eta+e_\Omega+h(s)+cMl/(1-\rho)$ as in RA. An initial extra flag is allowed. The upper event and its last overshoot answer retain RA's original conventions. The new lower bound subtracts only finite event masses, not potentially infinite occupations.

With RA's same-H choices, $c\in[2,3]$, and its already paid macro-mark and Gaussian-clock tails, the whole first-colour affinity lower bound before matched-sector subtraction is
$\alpha_H-9M\delta$. Combining NC19–22 yields
\[
\boxed{\quad
q_L\ge\frac13
\left[\alpha_H-9M\delta
-3M\mathcal I_R(\kappa e^H)
-\sqrt{2/\eta}\,\kappa^{-2}\delta\right]_+.
\quad}
\tag{NC23}
\]
This is a necessary lower bound for an actual compensator exit, with all stops and laws specified. It has no hypothesis that small-source occupation has already been bounded. If the capped prior term and $\delta/\kappa^2$ tend to zero on a same-H collapse branch, the energy exit must have positive Q₁ mass. For example the sufficient compatibility condition
$\delta C_R^2e^{2H}\to0$, together with $\delta\to0$, allows a choice with both
$C_R\kappa e^H\to0$ and $\delta/\kappa^2\to0$ (take
$\kappa=\min\{1,(\delta/(C_Re^H))^{1/3}\}$).
Neither that quantitative collapse condition nor a small value of $q_L$ follows from $\delta\to0$ alone. The exact capped sum in NC23 may be used instead of this sufficient condition.

The bound is conditional on the same H family already used by RA. It does not supply an intersection with an arbitrary Gaussianizing sequence or an all-real-scale deficit floor. It is a scalar form of a remaining obstruction, not a proof of the missing upper estimate.

## 6. Why the old clock and an uncompensated one-colour potential do not close it

The actual HR/RA clock is $\sum_{i<k}w_R(z_i)$, including its prospective increment, with z the charged query origin. HR22 controls its tail under the separation response. In contrast, each nonbridge contribution to K is
$\log[(1+t)/(1+t\gamma_e)]$ and carries no Gaussian origin factor. Therefore an HR clock bound cannot be substituted for a bound on K or L. Even on a fixed macro-window it would at most bound an unweighted query count by a multiple of the clock, which is on the susceptibility scale, not supply the logarithmic or uniform compensator control needed in NC17–23. No tail bound for all of Q₁ is taken from the separation-only HR statement.

There is also a strict obstruction to the most direct one-colour source-potential supermartingale. In the original cubic process choose neighbouring generating marks a,b, put a first in the vertex order and ab first in its incident order, and consider the positive-probability first answer $(1,1)$. The first colour then has empty residual source and the second has source $\{a,b\}$. The original policy continues. Choose as the next ordered edge any other e incident to a. In the cubic lattice after deletion of ab, e is a nonbridge and its deleted two-point value $\gamma$ satisfies $0<\gamma<1$. This finite prefix is feasible with fixed connecting paths, so it has positive probability under the actual fixed-source critical law.

Before this query $\bar s_1=1$. Afterwards its first-colour residual correlation equals 1 if its answer is zero and γ if its answer is one. The original odd probability is $p_0=t\gamma/(1+t\gamma)>0$. Consequently, for any finite nonnegative function f with $f(1)=0$ and $f(\gamma)>0$,
\[
E_\mu[f(\bar s_{1,k+1})\mid\mathcal F_k]
=p_0f(\gamma)>0=f(\bar s_{1,k}).
\tag{NC24}
\]
This includes $f(s)=-\log s$ and $f(s)=s^{-1}-1$. Thus these uncompensated one-colour quantities cannot be nonnegative supermartingales on all actual original prefixes: the other colour can keep the policy running while the first colour regenerates a source. This is a rigorous pointwise obstruction on an actually reachable prefix, not a rare-record counterexample to an annealed occupation theorem. It supplies no lower bound for the mean small-source occupation on a large-scale critical family.

## 7. Critical passage and exact scope

For every fixed physical tuple and finite feasible prefix in the critical cubic graph, use the inherited fixed-source free-box passage of N/KS. All source correlations and nonbridge parity kernels above have positive limits. An actual bridge is eventually a bridge in every sufficiently large box containing the finite source-connecting paths in its pieces. For an actual nonbridge, a finite alternate path is eventually present and ensures the same nonbridge status. Thus each fixed finite record's NC3–7 identities pass to the actual free limit. Define the reference directly on that actual feasible record tree. It may run forever; no termination conclusion is transferred from the original current law to this reference.

For fixed marks and a fixed finite horizon the original and reference probabilities have the same feasible prefix support and NC7 is an exact density with mean one. There are only finitely many possible prefixes at that horizon in the locally finite graph, so its source logarithms are finite. Ordinary optional stopping at finite horizons and Fatou give, for any original almost surely finite common stop,
\[
E_{\mu^{ab}}M_\sigma\le1.
\tag{NC25}
\]
Equivalently the terminal mean is the reference mass of finite stopped cylinders. Equality would require that reference observation to terminate almost surely; no such assertion or uniform-integrability claim is made here. The critical versions of NC16–18 need only NC25. NC9's equality is stated for finite graphs only; at critical normal completion its left side has at most $G_G(a,b)^{-1}$. NC12's separately integrated potential formula is likewise used on finite graphs or fixed finite horizons; no difference of infinite critical entropy terms is asserted.

After this fixed-source construction, form the unchanged summable full-Gaussian mixture at each fixed real R. Nonnegative sums justify NC17–21; the proper original P/Q₁ stopped likelihood and the already proved RA/HR source-response bounds justify NC22. The large-R conditional statement in NC23 is taken only afterwards. Neither an auxiliary reference source prior nor a success-conditioned probability is inserted into an original-law cost.

The source-reading ledger accompanying this candidate records exact hashes and actual scopes. The original NS policy/cylinder and the N stopped-law inputs are reused at their already fully read identities. RA's original flags and affinity argument are own frozen inputs. Peer SFN's complete main and review were read for BT and are credited in NC20. HR's clock definition and its explicit separation-response limitation were freshly reread in Sections 4–5 (HR13–23); its earlier complete reading is not relabeled a new primary-paper audit. No use is made of the developing TC/common-charge-origin continuation, and no mathematical checker, numerical enumeration, symbolic run or simulation was executed.

Audit_native derived this exact compensator, its finite and critical likelihood scopes, NC16–23 and the actual-prefix obstruction. Root proposed investigating historical source-normalizer costs after BT, but supplied none of these formulas or proof steps. Standard likelihood products, Bernoulli relative entropy and optional stopping retain their ordinary mathematical status rather than being presented as new general mechanisms. Existing own and peer manuscripts and their reviews are unchanged.

The new actual stopping bound preserves an explicit unpaid compensator and initial-prior scale. It does not establish that the retained small-source event is rare, pay its complete occupation, or solve the original non-Gaussian conformal scaling-limit problem.
