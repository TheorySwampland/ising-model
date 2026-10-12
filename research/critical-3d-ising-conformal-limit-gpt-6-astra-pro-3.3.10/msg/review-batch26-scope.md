# 第二十六批采用范围：真实温度族的同源方差下降

Unit **Ising 3.3.10**，2026-10-12 UTC。整理者兼作者 `/root/native_response_continuation`。本记录连接 [IT 主稿](../work/native-temperature-response.md)、[唯一独审](batch26-native-temperature-review.md)和实际作者接收。唯一独审已 PASS，无 R1；作者已全文接收，root 已实际全文读完并接收本批报告 136 LF、来源账 409 LF 与本记录 75 LF。本文件不是新的独立审票。原题仍为 **OPEN**。

## 1. 数学采用范围

| 内容 | 本批可采用 | 保留的条件与区别 |
|---|---|---|
| IT1–2 | 同一完整 Gaussian 源、实际无限 free NN Ising 温度族及其方差和亏损 | 每个固定实 \(R\ge1\) 先取极限；\(0\le\beta\le\beta_c\)，零场，源不随温度改归一化 |
| IT6–10 | 固定非负源 slice 的 ordinary PSD、逐项非负 Gram、重复标签对角、精确 coupling covariance 能量 | 不扩大成 pair-index PSD；以 DSS signed-field 定理为命名输入 |
| IT11–14 | 同源 \(\lambda w_R\le F\le\lambda\)、\(V\asymp R^3\lambda\)、cube Gram 总量控制、固定尺度亏损严格为正 | 原均匀平移不变态；未给实际临界幅度下界或改进 Binder 指数 |
| IT15–21 | 反射 cube heat kernel 和 \(\mathcal E_R\ge cR\varepsilon^{-2/3}\) | 只需 \(0<\varepsilon\le\varepsilon_0\)；所有正时间的 heat estimate，无隐藏 \(t\ge1\) 条件 |
| IT22–23 | 实际原态、完整源的有限 NN bond 插入和 \(T_\beta\ge cV_\beta^{10/3}/(R^5D_\beta^{2/3})\) | 不是删点后的 surviving-neighbor 和；source Gram 没有跨域替换 |
| IT24 | 未归一化 \(D_\beta\le D_*\) | CJN Theorem 1 的重复标签范围；不假设 normalized ratio 单调 |
| IT25–30 | 有限体积先积分，固定源取极限，再对单调方差分割积分 | 不需无限体积导数或绝对连续；跳跃、奇异连续变化不被丢弃 |
| IT3 | 完整两分支温度响应不等式，包含 \(h=0\)、\(\beta_*-h=0\) | 两项取 maximum；\(\varepsilon_*>0\) 已付；大亏损时界可能仅平凡 |
| IT4–5 | 在小亏损阈值和可允许温度区间下，固定比例冷却损失及其 \((R^2/\lambda_*)\varepsilon_*^{2/3}\) 尺度 | 允许 \(h\le\beta_*\) 的存在必须保留；Coulomb 幅度与临界小亏损应用均为额外假设 |

IT3 不包含 correlated-obstacle comparison。NH/GE 的旧单温度结果在这里被完整复现并沿实际均匀温度族积分；这项贡献不改变 RS 真实删除恒等式的模型或概率律。

## 2. 准确结论与未支付接口

对固定实 \(R\ge1\)、\(0<\beta_*\le\beta_c\)、\(0\le h\le\beta_*\)，

\[
\frac{V_{\beta_*-h}}{V_*}
\le\max\left\{\sqrt{\frac{\varepsilon_*}{\varepsilon_0}},
\left[1+\frac{chV_*}{R^5\varepsilon_*^{2/3}}\right]^{-3/7}\right\}.
\]

这是原 Gaussian 源上的实际温度结果。对固定 \(0<\theta<1\)，若 \(\varepsilon_*\le\theta^2\varepsilon_0\)，且 \(C_\theta R^5\varepsilon_*^{2/3}/V_*\le h\le\beta_*\)，则比值至多 \(\theta\)。假设 \(\lambda_{\beta_c}\ge aR^2\) 和 \(\varepsilon_{\beta_c}\to0\) 后，才可给出最终可允许的 \(h_R=O(\varepsilon_{\beta_c}^{2/3})\)；本稿未证明这两项假设。

实际障碍下，源响应 \(F_D\)、固定源 cumulant kernel 和剩余域均随机改变。Gaussian Fourier/cosh 平台在每个均匀温度态中可用，不能由这一事实推给所有被删域。RS 的 surviving-neighbor response 发生在删去中心之后；它不等于 IT22 的原态 NN 插入。这一比较、任何固定正 native-capacity 分位以及原非高斯共形场结论都仍未闭合。

## 3. 唯一审票和作者实际接收

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| 初始数学冻结 | 20,535 / 290 | e1448a6006978be591865fbd9ecf8d724c61d8a8 | 57a3e4ed752e63ff067ced85044bdd8b1e05c9ca55226f92e3d163104a9ddc93 |
| 作者接收状态版 | 21,602 / 290 | 45a20db26c280f154ae5a694d0a7eafa8b69ae7d | 2d0bc8657061ade19c0dd61389e19b04e73a9f9d9d1dfffd12c443a29e3e56aa |
| 唯一完整独审 | 25,809 / 298 | 21cd1312cfa04866cc505339f80a0f1bbfa26e52 | c3e3e26130e66a7ada23ebefefeb1a2fd7705df333efccc09cf1aa96d06e3d57 |

`/root/batch24_integration` 是唯一非贡献者 reviewer；其先前 batch24 文件整合不构成本稿数学贡献或本稿额外审票。该 reviewer 在冻结后读取主稿所有 290 LF、IT1–30，以及下表四份来源全部 734 LF，实际独立重建当前温度论证。原 NH/GE 贡献者 `/root/native_route` 和当前温度论证作者均不是本稿独审者。旧 GE PASS 只属于旧对象。

当前作者已实际连续读取审票 LF1–155 与 LF156–298，即全部 298 LF、Sections 1–14，并核准精确身份。接受全部模型、同源、重复标签、限序、外部来源读深、条件应用及 obstacle-gap 限制，无任何数学修订。root 已报告完整读取初始 290 LF 和独审 298 LF，并重建 IT6–30；这是协调者整合，不增加独审票。

主稿只更改开头候审状态和 §8 的未来审查状态，共两处字符串、增加 1,067 bytes、LF 不变。作者读过完整 exact old/new，反向替换恢复初冻的全部 bytes、LF、Git blob、SHA256，并与原冻结副本逐字节相同。完整替换字符串永久收录于[来源账](../input/batch26-source.json)，不依赖临时 diff 的继续存在。该 diff 为 4,946 bytes / 19 LF，blob `1be0634e966a461c2cd99aacec7846360a96aec1`，SHA256 `82af8f441bba7932d817a4eb59cacdaba155c554ed35fe5a06abdf0264acd0d4`。

## 4. 来源、贡献和每人读深

| 本地 provenance 对象 | Bytes / LF；Git blob | 作者本人读深 | 唯一 reviewer 本人读深 | 在 IT 中的地位 |
|---|---|---|---|---|
| native-retained-star-response-scratch.md | 8,441 / 117；c6f75b6b6f1a12c83e7e667f203e00929bdee069 | 完整 117 LF、RS1–9 | 完整 117 LF | 真实删点 law 区别；不作 IT3 数学前提 |
| nonnegative-fourth-holder-scratch.md | 18,302 / 270；fa0d9805078d1422a4f4bc8eb8bddf18ee4ab430 | 完整 270 LF、NH1–27 | 完整 270 LF | 必需的 NH4、NH12–16 在 IT6–10 中完整复现；额外四源 Hölder 不需使用 |
| native-gram-energy-scratch.md | 7,925 / 141；4665767a69aab53f421ffbcb037d47b3e9571f9e | 完整 141 LF、GE1–15 | 完整 141 LF | 全部必需空间证明在 IT11–23 复现，显示温度参数 |
| native-gram-energy-scratch-review.md | 14,679 / 206；bc736894cef49d1187873fa1e8cdfdd8d2cec09c | 完整 206 LF、Sections 1–8 | 完整 206 LF | 旧 GE 对象审票，非当前 IT 票；未替代当前重建 |

主稿包含 IT3 需要的每个本地数学步骤，因此以上 scratch 作为开发 provenance 具有精确身份即可；无需添加 raw 副本才能让本批定理可复核，也不把名称解释为已存在远端仓库路径。这里不声称 RS 与 NH 的每一项额外结果都在 IT 中重证。root 当前新读范围明确为 IT 主稿与唯一审票；不将审票中的 scratch 全读记录转记为 root 本次本人全读。

| 必需 primary | 当前作者实际读深 | 唯一 reviewer 实际读深 | root 报告的本次实际读深 |
|---|---|---|---|
| [DSS, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，2022-03-28 | 实际 finite setup、Thm1.1、Cor1.3、signed-field/free-boundary qualifications，返回 HTML 至初始 §2；statement/applicability 采用 | operative 设置、Thm1.1、Cor1.3/remarks HTML42–84；两份完整 Cor1.3 proof HTML263–286 | 直接打开同版，完整上述 HTML42–84 与两份 proof263–286 |
| [CJN, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2)，2023-03-07 | finite pair-interaction setup、Theorem1、重复标签范围；返回 introduction 与 initial-current opening，未审完整证明 | Ursell/setup/Theorem1/repeated labels HTML30–70；statement/applicability 审查 | 直接打开同版，Ursell/setup/Theorem1/repeated labels HTML30–70 |

三位均未宣称本次完整重审 DSS Thm1.1 或 CJN Sections 2–4 全证明；DSS Cor1.3 proofs 的 reviewer/root 新读范围不转记成作者自己的新读。HTML 行号是返回页面范围，不是外部 raw LF/hash 身份。GKS、free-state 构造、谱表示、Gaussian Poisson 求和、有限谱计算、单调函数几乎处处连续是显式推导使用的标准背景。

主稿记载的 unit-2 thermal-window、peer 3.3.2 NT 和本 unit NSR 只作有界 overlap check，不是 IT3 输入；这些文件及其 ancestors 未被本批重新全部独审。更新 peer 的后续 matching scratch 和 root 后续 ORM 均不在本批成果或前提中。各 unit 地位平等，依实际假设与证明采用，不按编号或标题采用。

## 5. 整合与发布边界

作者本次另完整读过 AGENTS.md 30 LF、原题 18 LF 和实际 `publication-batch-25.json` 41 LF；未读 AGENTS2。身份、状态反向替换和 JSON 检查采用 `uv run`，没有模拟或枚举充当证明。当前作者只修改本稿状态和指定的 batch26 report、ledger、scope；未改导航、其他 unit 或任何远端／Forum 资源。

前批 receipt 包含第 25 批实际 commit `c2698152aa6d648c332b891771cff280bd55b8e2` 和第 23–25 批合并 Forum comment `6129714841`，当前为 1,666 bytes / 41 LF，blob `b4ee75ea4f2ea786bd7079c74c3dec15e617d4d1`，SHA256 `5d70ef3402d22d061b871206df1b06c25d38203adc235732b988b97110ce7ff1`。这是实际读过的 root 凭据；本作者不另声称本人远端复核。第 26 批未来 commit 和 main 状态没有预填。

root 已实际全文读取 report 136 LF、ledger 409 LF 与 scope 75 LF，接受全部采用和来源边界；随后仅更新整合状态，并读回这些状态变化。原命题固定纯幂、全部实网格场律与 Schwartz 矩、非高斯性、完整 OS/clustering 和有限像 Möbius/SCT 联合要求仍为 OPEN；当前 PASS 只绑定上列同源均匀温度结论。
