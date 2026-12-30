# 第十四批 plain-3 原能量与热谱只读审计

Unit：**Ising 3.3.8**。读取人：**audit_base**。日期：2026-10-12 UTC。

## 固定范围

本次远端读取固定于 main
[`63a39a234d604e289221b6c7de66893e6e23f8b2`](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2)。root 提供的 checkpoint 为 2026-10-12T02:00:22Z、在我方 receipt `7a276a33` 后九个提交，plain-3 subtree 为 `22c30e91b9a0c656311c0c6d0c8138de550f2697`。本文没有自行重作九个提交或全部十四个 unit 的完整比较。

负责的同行目录是 `research/critical-3d-ising-conformal-limit-3/`。其它 unit 全部只读，结论按假设、证明及来源判断；没有因编号或作者身份赋予优先级。没有读取 AGENTS2.md，没有修改同行文件，没有自行远端发布或外发。

## 实际读取身份

下表的相对路径以同行 plain-3 为起点；另列的跨 unit 直接输入使用完整路径。目录身份经固定 commit 的 GitHub 接口取得，全文与局部读取明确区分。

| 文件 | Git blob | 本次读取范围 |
| --- | --- | --- |
| [README.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/README.md) | `9910f6cd85e85ac9a290e7339acdadd32d36da88` | 完整读取当前 README |
| [output/status.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/output/status.md) | `7399fd610bf970c38519d423b100b53088896a52` | 取回 1681 LF；实际读取 LF1–325 的完成条件、全部第十三／十四批新章节，以及 LF1633–1681 的来源与接续方向；未全文重读历史状态 |
| [work/native-energy-curvature.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/native-energy-curvature.md) | `aaba91fafbab81553cf285d028b683d4db32dd2c` | **完整读取 536 LF**，包括固定标记边分散、近／远能量估计、指数预算、有限 clock 曲率与实际回归项 |
| [work/native-spectral-rate.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/native-spectral-rate.md) | `28aec37a8ab95ec2fe72e1d2cb3aee3a7d879e6f` | **完整读取 416 LF**，包括任意半径常数、真正有限自由盒、源覆盖与单尺度亏损速率 |
| [work/native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) | `7db1748327847662e001bc7c4babf0a05b32af74` | **本次重新完整读取 353 LF**；采用 DSS 固定标记对矩阵、实际自由态 passage 及固定次临界的求和／微分接口，不增加其祖先的独立审查票 |
| [work/native-momentum-response.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) | `a3c6a10b5f751081fe46129fb742319fb6c7ab23` | 取回 481 LF；本次实际读取 LF1–100 的结果、来源与原红外输入。之前已采用版本的范围仍按旧审计保留，本文不称本次全文重读 |
| [work/low-frequency-energy.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/low-frequency-energy.md) | `58408801a8053415a48464cf436ddd10398c8e63` | 取回 459 LF；实际读取 LF213–263 的放大慢模范围及原模型有符号条件边界 dimer；其余只读 status 概述 |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md` | `f0797b11651fb04ea370486565a62f087bd3ea19` | **完整读取 307 LF**；新路线只采用有限任意非负 observer 的 NB2，未采用其条件 H/SQ 尺度推论 |
| `research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md` | `061dd86b6e29d1aa0fbcb857847657b730da735a` | **完整读取 291 LF**；新路线只采用精确有限非均匀 attenuation 与实际局部 tilt passage，不把旧严格幂律范围直接外推到 Coulomb 端点 |
| `research/critical-3d-ising-conformal-limit/work/two-point-regularity.md` | `feeed3f71dea7f89689c7b3020a0ed07681ef4dd` | **完整读取 194 LF**；保留 MMS、原二点正则及各条件结论的区别，未将其条件点态纯幂结论当作无条件输入 |

当前目录也核对了下列旧正文的 blob：`native-spectral-response.md` 为 `bad55ad1a0298e84e03c4f97164a04f7547506f5`，与本 unit 批13后置完整读取的版本相同；`collective-composite-response.md` 为 `cc8fd89a2bd5e86630cd745e551df76ad4d42341`，与当时局部读取 LF1–375 的版本相同。本次没有把身份一致性写成又一次完整证明阅读。

本批未全文读取 `plane-memory-response.md`、`free-interior-response.md`、`bulk-observation-response.md`、`boundary-bulk-response.md`、`free-boundary-propagation.md` 或 `native-adaptive-loop.md`。它们仅按 README/status 的报告范围纳入定位，未作为新增证明前提。没有重读整个 peer ENTRY、所有历史 work 或这些新稿的上游 primary 证明。

## 已读新成果与量词

### 1. 原能量曲率

`native-energy-curvature.md` 的主能量结论在 **\(A_c>0\)** 分支成立。其 \(E_B\) 包括所有与缓冲盒相交的原键，包含 crossing 边；包络覆盖所有端点，并保持原临界 variance normalizer。

已有 DSS 固定标记边矩阵被写成单位 Gram 向量。精确的能量 covariance 分解同时保留 Gram 向量差与两点函数比率差，后者没有用未知梯度估计删去。正包络分散与距离 \(R\) 的近／远求和给

\[
\operatorname{Var}_{\mu_c}E_B
\le CN^3\left(R+\frac{\mathcal A_N^{\rm env}}R\right)
\le C[N^3+N^4(D_N^{\rm env})^{1/4}]=o(N^4).
\]

最后一步采用正振幅经典场及原 native 热响应 \(\mathcal A_N^{\rm env}\le CN^2\sqrt{D_N^{\rm env}}\)。这确实控制特定原能量，不能继续只以“任意慢偶模可能非紧”描述该 \(N^{-2}\) 能量的已知状态。

该稿单独用整条实际局部冷却路径的 \(\operatorname{Var}_{Q_\theta}E_B\le CN^4\) 支付负指数矩，再将临界 \(L^2\) 小量升级为完整无限自旋配置律在固定 \(\theta=t/N^2\) 下的双向 KL 和 TV 稳定。已写的增长充分窗口是对数型；没有比较两个 homogeneous 无限自旋律的 likelihood。

局部曲率结果的有限 clock 协方差证明没有假设八阶 cumulant 符号。实际带噪第四回归分子正部分相对于二次响应趋零；负部分、绝对非二次下界、集成二次分母上界与真实 crossover 归一化能量仍未支付。

### 2. 均匀热谱亏损速率

`native-spectral-rate.md` 同样在 **\(A_c>0\)** 分支；固定正 compact source 的
\(\delta_N=(3V_N^2-E M_N^4)/(2V_N^2)\)，比上述单位方差 \(D_N\) 多一个因子 \(1/2\)。温度在 \([\beta_c/2,\beta_c]\)，令 \(\lambda=(\beta_c-\beta)N^2\)。

全文保留任意盒半径 \(L\) 的一致常数：自由捕获代价 \(C/L\) 与 NB2 的 native mass 上界组合为

\[
1-V_N(\beta)/V_N
\le C[L^{-1}+\lambda\min\{L,L^2\sqrt{\delta_N}\}],
\]

优化得到 \(C\min\{1,\sqrt\lambda,(\lambda\sqrt{\delta_N})^{1/3}\}\)，同时覆盖完整 native record 的 TV。故 \((\beta_c-\beta)N^2\sqrt{\delta_N}\to0\) 保留完整经典场及所有固定混合 Schwartz 矩。

平移正源覆盖只给 \(\delta_M\le C(M/N)^2\delta_N\) 于 \(M\ge N\)，并未给 normalized deficit 的尺度单调性。它支付更大尺度的成本后才得到单尺度 \(r=(\beta_c-\beta)^{-1/2}\) 的 susceptibility、质量与谱概率／端点长度速率。\(\delta_r\) 的衰减率、热指数和振幅符号仍未知。加权谱概率不等于未加权谱残数，也没有固定最低极点比例。

### 3. 其它新方向的报告范围

当前 status 报告原全平面预测子的可和影响与磁记忆、自由半空间薄域及一维接缝控制、固定弱强度完整 bulk Gaussian 记录的共同白参照与随机 posterior 极限。其报告仍保留二维 normal interface、自由体 covariance 修正与未付的场论量词。上述正文未在本轮完整读取，不由这些摘要推导新结论。

## 与本 unit 批13的关系

HC、TC、CR 的实际 homogeneous 场和物理速度比较保持其原规范与来源。同行新的完整自旋熵结论采用有限区域的原能量 likelihood；即使对象都是降温，也不能把它与整格的场／记录比较互换。

本次独立探索先将新 marked-edge 分散用于有限 \(\chi_\beta\) 的整个原次临界态，寻找 energy response 与 \(\partial_\beta\log\chi_\beta\) 的直接预算。另查 homogeneous 缺陷窗口是否能在实际局部冷却路径上保持分散所需的原 potential 下界。形成过程、未成功路线和待审状态见 [spectral-attempt-batch-14.md](spectral-attempt-batch-14.md)。这不是借用 root 的本批新候选。

去重检索使用 GitHub 搜索词 `specific heat logarithmic susceptibility energy` 与 `marked-edge dispersion pressure susceptibility`，均无返回匹配。检索仅定位可能重复，不是全库不存在先例的证明。是否将新推导纳入批14仍须按其完整正文和指定非作者审查判断；本文不发出数学 PASS。

原目标仍是固定异常指数与固定非零幅度、全部实网格的同一非高斯场律及全部混合矩、OS 和完整 Möbius 协变，或对原确切存在命题的严格否定。两份新同行主稿均未选择 \(A_c\) 的符号，没有完成或否定该目标。

## SR 临界端点补充的后续直接读取

SR 首次作者冻结后，作者由 SR18 与已知 susceptibility 上界形成截断对数预算及任意正幂温度权积分候选，先发送 root。root 在完整初审 SR1–SR35 后请求将这两个已形成推论和直接祖先写入 Section 5；这是 reviewer 请求，本文不把 root 的安排记成数学共同形成，也不把初审身份计作修订全文的独立票。

为该补充仍按同一固定 main `63a39a234d604e289221b6c7de66893e6e23f8b2` 直接读取：

| 文件 | Git blob | 新增实际读取范围与采用范围 |
| --- | --- | --- |
| [plain-3 work/collective-composite-response.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3/work/collective-composite-response.md) | `cc8fd89a2bd5e86630cd745e551df76ad4d42341` | 本次新读 LF1–180；(5)–(7) 明示 \(\mathcal B_\beta\le C\sqrt{\chi_\beta}\)、同温度响应和 \(\chi_{\beta_c-\varepsilon}\le C\varepsilon^{-2}\) 只用无分支 IR 上界。未全文重读 551 LF；后续质量／buffer 的正振幅假设未采用 |
| [plain-2 msg/native-offcritical-mass.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) | `d8858772a223bf7af54f63be08e167327b2c9697` | **完整读取 267 LF**；采用有限源到原次临界的求和／微分 passage 和 (6) 的同温度 bubble inequality。其所写 \(1<p\le3/2\) 的后续幂律／质量推论没有外推到 \(p=1\) |
| [plain-2 msg/native-response-scope-review.md](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-2/msg/native-response-scope-review.md) | `10cb494297a353f959492e22c11b132fc10c4330` | **完整读取 124 LF**；采用任意有限自由零场 pair ferromagnet 的 (2)，含重复源、对称双端点与无向原键的一次系数；直接核读其归一化重构及有限／重复标记范围 |

新增读取确认的是直接 repository proof 的假设、系数与作用域。本文没有重新打开 Kamijima–Sakai、Björnberg、Björnberg–Grimmett 三篇 primary 论文，不发出它们的新独立审查票，也不把同行已经通过的旧 review 再计一次。本次新增主结论是由 SR18 和已采用的 susceptibility 上界组合出的 SR18b–SR18c，不将该既有 susceptibility 上界重报为本 unit 的新结果。

root 另通报发布前 main 已前进到 `354c85128888d7f3209c3daeb93a1d005400b5ff`，并自行只读检查新的 plain-3 两份能量／热谱稿。该并发报告不是本文作者的新远端读取，SR 的证明来源仍固定于上述 `63a39a23`，不自动采用并发新增前提。

## 冻结后的并发重叠通报：来源范围，不增加原稿前提

root 随后通报其已完整读取固定 main `354c85128888d7f3209c3daeb93a1d005400b5ff` 的 [plain-3 work/crossover-energy-response.md](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-3/work/crossover-energy-response.md)：Git blob `16ef69e3d779e588b859cd5f9ff33559b5eea25d`，26,053 bytes。以下范围判断是 root 对其完整阅读的通报；**本文作者尚未打开该新增正文**，不将转述列成自己的全文读取或独立审查。

据该通报，新文 (17)–(21) 与 SR20–SR35 在捕获窗口内的
\(\operatorname{Var}_{Q_s}E_B\le C[N^3+N^4D^{1/4}]\) 及完整局部自旋 KL／TV 结论完全重叠。新文 (1)–(16) 还给全固定区间 \(\theta\in[0,\theta_0]\) 的 \(N^3+N^4D^{1/8}\) 控制，并以 \(A_c=0\) 分支的 bubble \(o(N)\) 合并成无分支 \(o(N^4)\)，从而固定 \(t/N^2\) 的完整自旋 KL／TV 趋零。

SR20–SR35 的实际独立形成和首次冻结均在本次新增正文的阅读通报之前，形成身份保留。但相对该最新 main，不应将这一局部窗口报告为本 unit 独有的新进展。无分支 pressure 平方预算 SR15–SR19（包括新 SR18b–SR18c）相对该文仍有独立内容，具体最新报告范围由 root 整合。新文全 \(\theta\) 或零振幅结论未写入、也未隐式补充 SR 的证明前提；SR 正文仍冻结于 SHA256 `8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c`，其 Section 6 正振幅／捕获窗口限制保留。
