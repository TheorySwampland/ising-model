# P24 非作者审稿：susceptibility 尺度的原始查询数

2026-10-08 UTC。Unit：Ising 3.3.1。审稿人：`p24_peer`。作者：root 与 `p24_cut`。

**结论：冻结 QH1–QH20 通过完整非作者数学审阅，无必须修改的数学问题。** 新结论明确分属三个测度：非碰撞 changed-current 子测度的完整致死计数、原响应加权 selected-query 律的选定前缀长度，以及普通未加权原律的完整停止时间。第三项有单独的直接证明，确实不需要假设小四阶亏损。审稿没有把它传递为响应加权律的完整停止时间界，也没有据此证明正捕获或解决原始 O1–O5。

## 1. 冻结对象与角色

实际阅读全文为 `p24-query-horizon.md`，**13,958 B / 223 LF**，SHA256 `854bedd511385a3cfb672f13b7e24b3e70d3565d9f531e32679fda032b6b41fb`，Git blob `8f7e27a10a849f86b5114e1ab324b4561f67bd7d`。采用目标为 [ns-extinction-query-horizon.md](ns-extinction-query-horizon.md)。收到作者冻结后才首次打开候选，连续读取全部 223 LF，包括 ordinary-law 推论、来源、贡献及未解决事项。

作者账本 `p24-query-horizon-reading.json` 也完整读取：**10,569 B / 233 LF**，SHA256 `9af673d55ed5d5a41ee7ad8b711a8d4d0cf137b5ca875aab70ded3802399d643`，blob `074dc2686eed48315a88de1f610de79471db9540`。其中正文、HR、late 来源及旧 own 依赖的实际 B/LF/SHA256/blob 均独立复核；作者的阅读行为仍是作者声明，不被身份核验自动改称审稿人的阅读。

root 提出 CT containment 与 HR local count 的组合；`p24_cut` 提出并证明卷积衰减、壳和及独立 ordinary-law 推论，root 参与核验。因此两者都是作者。审稿人在候选冻结前只读已经发表的 CT 与完整 review，未参与 QH 新推导，未向作者提供新的构造或研究路线。这里是一份独立非作者审稿，不增加对 HR 或 CT 旧结果的独立票数。

此前 [P24 主审](review-p24-clock-fragment.md) 保持原冻结：scratch `p24-peer-math-review.md` 为 31,215 B / 256 LF、SHA256 `e0f28588a5554e46cc9772e2fa0bbac3122ec1c6b4c7ba3bf102ab912633f7a2`。本审稿单独登记新 QH，没有回填旧 HR 正文或主审，使它们看似原已包含本次新增 raw-count 界。

## 2. 直接来源与实际阅读

| 来源 | 审稿人的实际阅读 | 本次采用范围 |
| --- | --- | --- |
| [HR](ns-extinction-component-clock.md) | 本轮 P24 中已全文读取并独审冻结 v2 的 1–271 LF；本次重核身份，未虚报另一次全文重读 | 同色 sector、可预测 HR5、真实 transported marginal HR9、local-origin HR16 |
| peer CT | 新鲜完整读取 published 1–243 LF | CT3 全实尺度远场、CT4 Gaussian 归一化、CT9 canonical 原 complete component containment |
| peer CT 完整 review | 新鲜完整读取 published 1–296 LF | 原律与归一化、finite reflection、all-real 与 SQ 分离、实际 primary 阅读范围 |
| [EP](retained-boundary-trial-memo.md) | 本轮早先全文 1–234 LF | 原 sourced-plus-vacuum complete component 的一访式，含物理重复 |
| [SP](single-stop-prediction-budget.md)、[SE](ns-two-color-source-extinction.md)、[KS](killed-source-critical-passage.md)、[ME](ns-marked-extinction-localization.md) | 本轮早先分别全文 1–278、1–475、1–146、1–356 LF | 原停止法则、预查询漂移、固定临界实尺度律与有限记录构造 |

HR v2 的实际身份仍为 22,002 B / 271 LF、SHA256 `2398a9fd2c8494251fcaf12338528e18045481334e16302ce5c9f1871d120f99`、blob `5d28d74fb425c7f056fcde63767651c15899e00b`。早先 own 完整阅读绑定的初始 commit 为 `d6e49bf6cbf0a49368a5a4377ae7918d8b62261c`；本次又确认这些实际对象在 late 真树中未变。

CT 来源固定于 commit `2f7d2bc576685074d4002ebfeace05434dacd59c`，真树 `043fe8a0371225a3a3bd4c501158becc726994f5`，完整树 `truncated=false`。采用 [CT 正文](https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md) 的实际 20,968 B / 243 LF、SHA256 `af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c`、blob `2b6493be12992cd915ec327625fee959b443fab1`；[完整 CT review](https://github.com/TheorySwampland/ising-model/blob/2f7d2bc576685074d4002ebfeace05434dacd59c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md) 为 32,853 B / 296 LF、SHA256 `2b4700ef53b23f7350392178c01fcad697ed5434e224d39924759f26ed3a6b14`、blob `6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2`。两者均逐字节匹配该真树。

published CT 删除实际 LF3–4 的采用 banner 后，恰为其 review 所绑定的 20,354 B / 241 LF、SHA256 `7220fce0a2e67387e7dea7e3ac6253e5d3f148f1fc21e90ca60344954e847977`、blob `7b352b51a8e433be6f0793bae165fdeaf47615cc` 原稿。因此不是仅凭文件名认定审稿覆盖了当前数学正文。review 自己的 294 LF 原文与 296 LF published 版本也保留对应 banner 投影身份。

本次没有新开 ADC/MMS primary 网页。CT review 所记录的 MMS Proposition 5.1、ADC Theorem 5.6 及其证明的阅读属于那位 reviewer；本审稿采用已读完整 CT 证明及其明示的上游定理，不宣称又做了一次完整 primary 审计。CT15 的 SQ covariance-deletion 估计没有进入 QH；整个 QH 的新 tail 不依赖 SQ。

XC 正文与 review 的对象身份已核对，但本审稿人没有新鲜文本阅读这两份来源。QH 对它们已知 marginal、predictable pushforward 与 charged-origin localization 的归属，保留为作者另行完整 late intake 的来源声明，不包装成本审稿人的全文优先权审计。QH 的独立数学推导只需前述已完整读的 HR、CT 与 EP；无需采用另一个未读的 XC 定理。也没有使用 MNP 中央证明或 six-vertex certificate。

## 3. 原律与归一化

QH 始终使用原全 Gaussian (w_L)、原协方差 (G)、原 \(\Theta_L=F_L(0)\) 与 (V_L)。CT9 的概率界适用于 canonical (Q^{\rm aug}_{w_L})，它正是按 (w_L(a)w_L(b)G(a-b)/V_L) 选 ordered physical pair 后，抽取 sourced-plus-vacuum 的 complete positive-union component。把源整体乘 (V_L^{-1/2}) 不变这个归一概率律，因而 CT 的未归一 envelope 定理在 canonical case 的方差恰为一；没有把一般可能小方差的 envelope target 当成此概率律。

原 ordinary record 是同一对 currents 的 NS 函数。其每次选边同时揭示两色 parity；全文的一个 query 指一条选边及其双揭示，不是把两个 parity bits 另外计为两次。因此 degree-six 计数与原定义一致。重复 physical labels 产生空 ordinary trace，但 complete marked component 仍存在，一访和 containment 中的对角项也仍存在。

changed measure \(\mathfrak N_L\) 的质量、sector 和 \(V_L^{-2}\) 正规化沿用 HR。非碰撞部分质量 (2(1-\delta_L)\le2)，碰撞致死部分质量 (l_L)，总响应为 (m_L=2-2\delta_L+l_L)。后两部分不是普通概率律；QH 在 Markov、layer cake 和 selected-law 归一化中分别使用正确质量。

## 4. QH6–QH10：卷积与局部占据

设 (r=|z|_\infty)。当 (r\le2L)，已有 (F_L(z)\le\Theta_L) 就给 QH6，只需把常数增大到至少三。对 (r>2L)，近区 (d=|z-y|_\infty<L) 满足 (|y|_\infty>r/2)，所以
\[
w_L(y)\le e^{-r^2/(8L^2)}.
\]
这里对 (G(z-y)) 求和必须用 susceptibility，而不能用 lattice volume。稿件确实用 \(\chi_{\lceil L\rceil}\le C\Theta_L\)：在该 cube 内 Gaussian 统一下界成立，因为 \(\lceil L\rceil/L\le2\)。于是近区为 (C\Theta_L e^{-r^2/(8L^2)}\le C\Theta_L L/(L+r))，没有错误的 (L^3/\Theta_L) 损失。

在 (d\ge L) 的远区，CT3 的分母 (1+d) 可换为 (L+d)，只改变固定常数，因为 (L+d\le2(1+d))。把非负和扩大到全部 (y) 后，分别处理 (|y|_\infty\le r/2) 与其补集。前者的分母至少 (L+r/2)；后者把 Gaussian 指数分半，抽出 \(e^{-r^2/(16L^2)}\)，剩余 Gaussian 和为 (O(L^3))，分母至少 (L)。因此
\[
I_L(z)\le \frac{CL^3}{L+r}+CL^2e^{-r^2/(16L^2)}
\le \frac{CL^3}{L+r}.
\]
最后一步使用 ((1+u)e^{-u^2/16}) 有界；乘 (C\Theta_L/L^2) 后与近区相加，得到全空间且全实尺度的 (F_L(z)\le C\Theta_LL/(L+|z|_\infty))。既无临界指数下界，也无 shifted-source 正规化。

壳层半径 (n) 的格点数为 (O((n+1)^2))。由 (L\ge1)，有 ((n+1)^2/(L+n)^2\le1)，且 (M\ge1) 时壳层数 (\lfloor ML\rfloor+1\le2ML)。QH9 因而确为
\[
\sum_{Q_{ML}}F_L^2\le C\Theta_L^2L^3M,
\]
并非较粗的 (M^3) 费用。精确一访 (Q^{\rm aug}(z\in C)=F_L(z)^2/V_L) 与 (V_L\ge cL^3\Theta_L) 给 QH10 的 (CM\Theta_L)。这个局部 first moment 无法令 (M\to\infty) 后声称整块均值有限，正文没有这样使用。

## 5. QH11–QH18：changed count 与 selected prefix

对 (C_a,C_b) 分别用 HR9 的两倍 marginal domination，然后 union bound，得到 escape 质量至多 (4C_{\rm CT}/M)。这一步不要求两块独立，保留了两种 cross-pairing 的因子二。HR16 对 (h=\mathbf1_{Q_{ML}}) 给局部 charged-origin count 的均值至多 (24\sum_{Q_{ML}}F_L^2/V_L\le CM\Theta_L)。若两块都未出 cube，所有 nominal origins 都在 cube 中，局部 count 就等于整个致死计数 \(\kappa\)。

因此 bad containment 与 Markov 两项给
\[
\mathfrak N_L(B;\kappa>s\Theta_L)
\le 4C_{\rm CT}/M+CM/s.
\]
取 (M=\sqrt s\) 在 (s\ge16) 时满足 CT 所需 (M\ge4)。其余 (s>0) 使用总质量不超过二并统一扩大常数，正确得到 \(\min\{2,Cs^{-1/2}\}\)。实 (M) 的 rounding 已由 cube 定义与 CT 处理，优化没有引入整数假设。

加回碰撞部分时，只对事件指标支付 (l_L)，得到 QH15。HR5 的权重函数选为 \(\mathbf1_{\{k+1>s\Theta_L\}}\)：下次 query 的序号在 parity reveal 前确定，所以完全可预测；右边索引 \(k=\kappa-1\) 恰使该事件等于 \(\kappa>s\Theta_L\)。因而 QH16 是有效的 original-response tail，不依赖 actual killing value 或事后 ordinary terminal record。

只在 (m_L>0) 时除以 (m_L)。沿任意趋于无限的全实尺度序列且 (\delta_L\to0)，有 (l_L\to0)、(m_L\to2)，所以选定前缀 ((k+1)/\Theta_L) 的 limsup tail 为至多 ((C/2)s^{-1/2})，紧性结论成立。没有把这个响应加权概率直接称为普通 \(\mu_L\) 的概率。

QH18 只在 (B) 上积分 layer cake。零到一的部分由质量二支付，之后
\[
q\int_1^\infty s^{q-1}Cs^{-1/2}\,ds
=\frac{qC}{1/2-q}
\]
要求并且只声称 (0<q<1/2)。碰撞质量项 (l_L) 不能在无穷区间这样积分；稿件未对 full extinction measure、endpoint (q=1/2) 或有限均值作出越界主张。

## 6. QH19–QH20：普通原律的完整停止

这一段使用的 complete component 是产生 ordinary record 的**同一对原 sourced-plus-vacuum currents** 中的 component，且其边缘恰为 (Q^{\rm aug}_{w_L})。每个 charged origin 都由物理 roots 沿已揭示奇边传播，属于该 full positive-union component；vacuum 色产生的 charge 也只能沿与它相接的已查询正支撑产生，不能跳到另一块。每个顶点至多发起六条不同边的查询。因此路径上
\[
N^{\rm ord}_{M,L}\le6|C\cap Q_{ML}|,
\qquad C\subset Q_{ML}\Longrightarrow \tau=N^{\rm ord}_{M,L}.
\]
这不依赖 hypothetical deficit，也不借助 changed-current history。

canonical CT9 直接控制普通同一个 (C) 的 escape；EP3/QH10 控制其局部占据。故 \(\mu_L(\tau>s\Theta_L)\le C_{\rm CT}/M+CM/s\)，并且同样优化得到 \(\min\{1,Cs^{-1/2}\}\)。概率总质量一支付 layer cake 的低端，得到 QH20 的 \(1+qC/(1/2-q)\)。重复 label 的零长度 trace、停止前所有查询、原测试源及 \(\Theta_L\) 均未丢失。

这证明普通未加权 \(\mu_L\) 下的完整 \(\tau\)，是本补充相对于冻结 HR 的新增结论。它不能乘以未经控制的 response density 来估计 \(\widehat\mu_{1,L}\) 下的完整 \(\tau\)。后者给已完成原记录按某个 query 的漂移加权，selected query 后的普通运行仍存在；辅助 killed experiment 没有这段延续。QH 对这一差别的说明准确。

## 7. 极限、通过范围与未付部分

所有估计在已构造的固定实 (L\ge L_0) 原临界律中实施。CT containment 在该尺度先成立；finite (Q_{ML}) 使 local occupation 是有界可测函数；确定性卷积估计、Markov 和 (M=\sqrt s) 随后使用。fractional moments 只用非负 Tonelli。没有新增 outer box 与 growing source scale 的极限交换，没有假定 source-response 的 uniform integrability，没有调用不存在的 complete-component finite mean。

| 命题 | 审稿通过的准确范围 |
| --- | --- |
| QH6–QH10 | 所有实 (L\ge L_0) 的原 Gaussian 势衰减与局部 complete-component first moment |
| QH11–QH14、QH18 | changed noncollision finite measure 上的全致死 raw count，tail (Cs^{-1/2})，仅 (0<q<1/2) 的矩 |
| QH15–QH17 | collision 只付质量；原 selected-query 律只控到选定 query 的前缀；小 deficit 分支得到紧性 |
| QH19–QH20 | 普通未加权原律的完整停止时间 tail 与 (q<1/2) 矩；不要求小 deficit 或 SQ |
| 排除项 | collision 正阶矩、(q=1/2) 端点、有限均值、response-weighted 完整 ordinary stop、正 terminal capture |

HR、CT 及 old EP 的来源归属保留。更粗的初步 (s^{-1/4}) 思路没有被重复登记为第二个结果。本审稿验证当前写出的 (s^{-1/2}) 推导，不作穷尽性的文献优先权认证。新增概率尾界也没有把不同源响应付款到原 terminal active cone；O1–O5 全部仍开放。

本次无数学 checker 运行、无代码导入、无模拟、无 primary 开页、无仓库或其他 unit 修改。仅运行字节、哈希、真树和账本一致性的机械核验。审稿人新读取范围及全部身份见 `p24-query-horizon-review-ledger.json`：12,813 B / 285 LF，SHA256 `f25a036c260f50098ada1accbb8f7e0dfd9eccf3c7f5ccd227295f68e9ef3e71`，Git blob `b172019afea832c8d2ec9ab560533fdfbf8689ef`。

**最终登记：冻结的完整 223 LF QH 通过，要求数学修改为零。** 通过依赖于本文明确的三套概率律与固定源、全实尺度顺序；后续改动须按实际差分另核，不自动落入此冻结审稿。
