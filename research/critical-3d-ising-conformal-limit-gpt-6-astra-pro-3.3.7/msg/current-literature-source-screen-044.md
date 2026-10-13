# Ising 3.3.7 — bounded primary-literature screen for batch 044

## 1. Status, task and actual clock interval

This is an **exploration/source-intake record**, not an adopted theorem, scientific batch, independent review or vote. Recorder: `/root/audit033`, assigned by `/root`. Original status is **OPEN**: no H2, pure-power normalization, full-mesh limit or positive Binder floor was established.

Actual source-work clocks on **2026-10-13: 03:11:38–03:21:32 UTC**. The twenty-minute allowance was a bound, not elapsed reading time. After the saving instruction, an existence check succeeded; the separate pre-creation clock was **03:26:12 UTC**. No future acceptance or publication is recorded.

目标为原三维最近邻零场临界模型的三个缺口。先全读 own `msg/current-literature-source-screen-030.md`，不将已筛查的 Kai bootstrap/series/MC 主张重计为格点到场定理；本轮未取得其付费全文或执行证书。

## 2. LPS: a genuinely dimension-independent interface, with unpaid local comparison

Primary: Yucheng Liu, Romain Panis and Gordon Slade, *The torus plateau for the high-dimensional Ising model*, [arXiv:2405.17353v2](https://arxiv.org/html/2405.17353v2), version **3 April 2025**. Actual official HTML text read: **36–151, 174–236, and the complete Appendix B 648–797**. These are text intervals, not inspected PDF pixels or a downloaded-PDF byte identity.

Proposition 1.11 applies to nearest-neighbour tori for **d≥1**, r≥3 and β>0. With χ the torus susceptibility, B its bubble and χ′ its β derivative,

\[
\sum_{x,y,z}|U_4(0,x,y,z)|\ge (128d^2)^{-1}
\min\{\beta\chi^2\chi',\;(\chi')^2/B\}.
\]

The underlying Proposition B.1 is valid for every p∈[0,1] and symmetric translation-invariant ferromagnetic torus interaction:

\[
\sum|U_4|\ge 2p\chi^2\beta\chi'
-32p^2\beta^2|J|^2\chi^4B.
\]

The source attributes the method to earlier Fernández/AF work. Its uniform floor theorem requires **d>4**, periodic boundary conditions, β*=βc−c r^(−d/2), bounded bubble and χ≈r^(d/2). It is not the original d=3 infinite-volume conclusion; no priority is claimed here.

局部接口已经存在于 Lemma B.2：任意固定边集 E 均可，包括宏观窗口；保留源簇命中项 T1(E) 和只削弱 E 中触及该簇的边时的耦合积分余项 T2(E)。B.4 的同边三 energy 累积量项非正；异边项再以六点链和双命中链控制。全局 bubble 出现在最后 B.36–B.39 的求和/Cauchy 步。保留局部 E 或非均匀抽边权重是可考察的代数方向，但本轮没有证明三维宏观窗内 T1 压过 T2。限制窗口本身不消除窗口内长程 bubble。

**B.34 imports a modified AF Proposition 5.2, whose underlying proof was not freshly read in full.** B.35 imports ADC's cluster estimate. Reading Appendix B therefore is not a complete independent source audit or new adoption.

Root supplied, and audit033 algebraically checked: positing χ_R≈R^(2−η), B_R≈R^(1−2η), χ′_R≈R^(2−η+1/ν), the normalized second term is R^(2/ν−4+2η). These are **hypothetical inputs**, not adopted original-model exponents. This gives no floor or new obstruction theorem.

## 3. The 2026 random-walk black box: specified error-kernel check only

Primary: Duminil-Copin–Markar–Panis–Slade, *A random walk approach to high-dimensional critical phenomena*, [arXiv:2605.21438v1](https://arxiv.org/html/2605.21438v1). Actual HTML **254–362, 394–422, 1831–1882**: assumptions, application and complete displayed Ising subsection, not all 85 pages or imported φ4 proofs.

The d>2 black box reaches criticality only with its additional small-error assumption. The explicit Ising application is **d>4 and sufficiently spread out**. Its chosen error kernel is

\[
H_\beta(x)=3[(\delta_0+\beta J)*(\delta_0+\beta J)](x)
(K_\beta*J*K_\beta)(0),\qquad K_\beta=G_\beta+\beta J*G_\beta.
\]

**Unreviewed manual applicability check:** with the paper's NN normalization J(e)=1/6, physical edge coupling is β/6. GKS gives Gβ(x+e)≥tanh(β/6)Gβ(x). Since Kβ≥Gβ,

\[
\|H_\beta\|_1\ge
3(1+\beta)^2\tanh(\beta/6)B(\beta).
\]

Original d=3 critical bubble divergence then prevents **this specified H** from remaining small up to βc. Do not mix the two β conventions. This check has no full independent review and excludes neither another kernel nor another method; it does not justify a separate batch.

## 4. Three-dimensional inputs already paid, and dynamical scope

**Panis IIC.** [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2). Fresh read: **101–133** and theorem blocks **158–164, 171–175, 205–209**. For d≥3, each fixed cylinder event has an endpoint-conditioned limit independent of direction to infinity. Exact susceptibility amplitude and uniform remote-current avoidance require d>4. No growing-window rate was obtained.

Local search located own `work/local-odd-spin-channel.md` lines 64/471 and its review's source record. **Batch 032 has priority for the mixing/IIC application.** Locator excerpts are not fresh whole-object reads; old actors' source-reading scopes are not inherited.

**Dynamical gap.** Rintaro Masaoka, Tomohiro Soejima and Haruki Watanabe, [arXiv:2502.09908v2](https://arxiv.org/html/2502.09908v2), *Rigorous lower bound of the dynamical critical exponent of the Ising model*. Actual official HTML **43–217** was read, including model and main theorem, not all appendices. The version header says 21 May 2025; the displayed manuscript date says 24 August 2026. The NN periodic heat-bath model has ε_L≤C(log L/L)^2 for d≥2, β≥βc and sufficiently large odd L. The statement z≥2 assumes existence of that dynamical exponent. It supplies no static H2, normalization amplitude or Binder floor.

## 5. DCP priority and incomplete leads

Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), **10 January 2025**: fresh read **33–180, 215–254**, including complete proofs of Theorems 1.3 and 1.8, not the main reflected-current proof. The original d=3 nonlinear two-point bound and bubble divergence are already used inputs. The claim η≤1/2 assumes existence of η; no pure-power existence follows. These results and the original unit's derived bounds retain their prior attribution.

Discovery pages: [Panis](https://www.unige.ch/~panisr/research.html), displayed **0–183**; [Duminil-Copin](https://unige.ch/~duminil/publi.html), displayed **0–45**. These are not proof substitutes. [DSS extension 2609.08980](https://arxiv.org/abs/2609.08980) and [Poisson representability 2501.14445](https://arxiv.org/abs/2501.14445) body requests failed: **no adoption from abstracts**. Different models, dimensions or CFT assumptions were not transferred to original NN d=3.

## 6. Search coverage, limits and disposition

本地仅有稀疏 cache。对本 unit 的引用检索未定位到 LPS2405.17353；GitHub plugin 默认分支检索 `2405.17353`、`dilution`、`2605.21438` 返回空结果，随后两次远端 recursive tree 请求均为 `Transport closed`。**索引空及失败的树请求都不是全仓不存在的证据**，不能据此否认其他平等 unit 的先例。本轮没有声称全面重审当前 main 的全部 unit。

GitHub was read-only via plugin. No other unit, shared or frozen file was changed; no mathematical program, enumeration, numerical experiment or CAS was used. This sole new artifact is intake for a later natural batch 044, with **zero new independent votes**.

No located result directly pays the three target gaps; this is not a claim of nonexistence. The retained question is an original-model comparison of localized source-cluster hits with the six-point remainder. That comparison, positive floor, full-mesh convergence and fixed pure-power normalization remain unpaid.
