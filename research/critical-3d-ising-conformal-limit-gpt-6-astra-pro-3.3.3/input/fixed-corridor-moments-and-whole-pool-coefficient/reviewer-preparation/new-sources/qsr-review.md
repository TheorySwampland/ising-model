# QSR-v1 完整非作者独立审查

## 1. 结论与独立性

**PASS，精确限于冻结稿所声明的原法、指定 selector、固定质量条件下的固定池门衰减响应下界。** 我检查了全部 QSR1–20、258 LF 主文中的所有未编号证明、适用族、观测限制、来源与非结论，完整作者账 51 LF、作者 freeze 34 LF，以及唯一直接数学来源 BCR main 365 LF 和其完整 matching review 161 LF。必改 0、可选 0、blocker 0、请求证明修补 0；候选和所有旧冻结件未修改。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

本次审者为 /root/explore_occupation，候选唯一新证明作者为 /root。我没有形成、建议、预审或修补 QSR 新证明。此前收到的是 BCR 的既有合同和来源准备问题，主题已知，因此不作主题盲审声称；未收到冻结前的 QSR 新公式或推导。正式冻结后交付消息提供题名、身份及审查重点，之后才读取候选。我的 IFM 作者身份、前面的 IFM 作者接收和 BCR 来源准备属于另外的对象；IFM 不是 QSR 的前提。Root 的 RPC 审者和 GPF 作者身份也不提供本稿的新证明前提。

此报告形成 **一份 QSR 完整非作者审票**，新增祖先票 0。前置 BCR source-only 准备仍是零证明、零票；重新读取 BCR matching review 不转移或增加其票。本报告不预记 root 的作者接收、采用或出版。

## 2. 精确对象、实际读域与来源合同

| 冻结对象 | Bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| QSR 主文 | 14738 / 258 / 0 | 153503a03c2256becb10b82c45aefc1529719384 | 1faaa3f88ded89ef2e784d8c0c8f6b9a3b37192d7c5cad23be6bc41b376f0abe |
| 完整作者账 | 14704 / 51 / 0 | 21eb9ad370bceb7ee1f0dd4abf724910e12e9c60 | 93ba54c5af6a3c938c56bcd90cbb69c1fe02c49b129038aede31ed6d23dba2a0 |
| 作者 freeze | 6182 / 34 / 0 | 747ae526ea8cb8677294260b96e9de4f63ba3dee | 2249600f6ff5c9016777b1580e7d63313bfa3f66367a2c30d34210beaa4f9889 |

首次实际候选元数据访问为 2026-10-12T12:02:25.683394Z，五件候选／来源身份守卫于 12:02:25.683932Z 全部匹配；首个主文访问与完整显示始于 12:02:29.795862Z。完整作者账和 freeze 于 12:03:48 分别完整显示。该顺序晚于作者 freeze 11:54:38 UTC，也晚于本人 IFM 接收的最终 50 路径守卫及交付 12:01:37.781929Z。QSR 核心三件共 343 LF 全部实际读取。

BCR 的两个完整精确来源曾在本人前置 source-only 阶段读取。本次又实际重新全文读取主文 LF1–185（12:04:16.947003Z）、186–365（12:04:23.034190Z）和完整 review LF1–161（12:04:33.280275Z）。这次新增重读的 526 LF 不依赖作者或其他审者的阅读声明。

| 直接来源 | 五身份 | 本稿采用范围 |
|---|---|---|
| [BCR main][BCR] | 32839 B / 365 LF / CR0；blob 0e24bf5a671649e37ac7e7d18f29f3251c197035；SHA256 42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a | BCR2–3 的实际原池和指定选择器；BCR9、13、18 与 §6 的原 self response / parity padding；BCR16 及 §9 的原 Gaussian 合同。 |
| [BCR complete review][BCR-R] | 25259 B / 161 LF / CR0；blob e516379876b2a71d5358a9f16118a023600bf822；SHA256 3bf40e5803018f40c8cdaa7e0c4a6118745fc82414dd7430875678d292fd510f | 全文明确绑定上述 BCR 主文；核过其有限图、真实条件字段、完整根、原 source restoration、Gaussian 比较和全部限制。 |

Canonical 固定切点为 2938750acc8837ad139cbce76a253fb0838974cd。本次独立解析本人此前两份完整 GitHub connector 回执，仅去掉 730 / 562 个 ASCII 运输空白后作严格 base64 解码；canonical ref、URL、返回 blob、完整解码字节、原本、本人前置副本与 QSR 来源副本均一致，12:06:37.346297Z 完成。当前审查没有新 GET，没有从 root 的全量回读继承语义读域。

截至该时刻，23 个明确列出的保护路径五身份守卫差异 0：QSR 作者包所绑定的 13 件、本人的 BCR source-only 七件、刚闭合的 IFM 作者接收三件。作者保护清单中的六件 RPC 文本仅作字节元数据守卫，没有读取其数学正文、采用其结论或赋予新票。完整每路径账保存在随附 source-ledger.json。

## 3. 原法、池、selector 和核

QSR2 正确保留 \(P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing}\)。两个 ordered priors 使用同一个原 \(V_R\)；目标 pair 不给 current 增加源。重复物理 marks、对角生成对和 marked singleton 不被删掉。完整记录和原 kernel 只作为该原法的既有概率构造使用，没有额外 selected normalization。[QSR LF23–44；BCR LF18–43；BCR-R LF17–27。]

\(K\) 是含生成标记 \(a\) 的完整 positive-\(N\) raw root；不是 parity root、第一 current 的另一个 FK 根或新 target-root law。\(E=A_{\bar\beta}\cup V(F)\) 是实际 ordinary 完成池，保留 queried-zero endpoints 和 isolates。BCR LF270 及完整审稿 LF92 明确保留原 positive-Gaussian supported record 的 generating mark；结合 raw root 定义，QSR 所需的是 \(a\in E\cap K\)。\(E\subset K\) 不成立也不需要。零选择贡献不会产生新的条件除法。

QSR3 的 \(j\) 只能是 BCR3 的 \(j^\chi,j^{\min}\) 或已经准许的 \(\mathscr H_{\rm par}\) restrictions；真实 answered decrements、原 \(k<\nu\)、cap、guard、late/retained masks、proper prospective exclusion、实际归一化 prefix hit rate 均留在该 \(j\) 本身。BCR 的 integer magnitude/common-answer cancellation 证明了这里所需的特定奇偶可测性，并未覆盖任意 integer-predictable attachment 密度。候选正确明确：只有有界性和正质量还不足以套用 padding。

\(E\) 由 coarse parity record 确定，所以确定池门 \(W_E\le L\lambda_B\) 在原允许的 \(\mathscr H_{\rm par}\) 合同内。QSR5 的第一步是已有同 selector、同池门的 genuine padding，第二步是完整根平均后的非负 self term；它们不是本稿重新提出的定理。BCR 对一般 \(\mathscr K\)-measurable weight 的条件恒等式扩展，没有被拿来扩张 padding。完整 \(\mathscr K\) 仍保留四个 marks、内部整数和零边界，双 vacuum exterior 只在固定完整根条件后成立；live residual 第二源没有被置空。[BCR LF49–65、100–104、145–151、238、261–277；BCR-R §§2–6。]

QSR 的 \(E_N\) 是原 double-current-to-color-to-spin kernel：raw-root fair signs、同色边的原 \(1-e^{-2J}\) coins、augmented component spin signs。它不是 conditional exterior 的 \(1-e^{-4J}\) 参数，也不是 single-current 的 \(1-e^{-J}\) 扩展。原 observer、unit Gaussian noise、强度 \(\alpha_R\) 与池均不改变。\(K\) 和用于下界的几何只是 latent analysis，不交给 observer。

固定 \(R\) 时这些混合量有定义。\(W_R<\infty\)，两点函数非负且至多一，\(\lambda_B,V_R>0\)；原源严格为正且 supported 池保留标记。还可直接核对 \(|M_w^i|\le W_R\)、\(|M_E^i|\le W_E\le W_R\)，所以 QSR4 的绝对 integrand 至多 \(B W_R^3/(\lambda_BV_R)\)。这只检查已有固定尺度积分的有限性，不增添新的源、观察或极限假设。

## 4. 全部 QSR1–20 的逐式核查

| 原式 | 独立核查与判定 |
|---|---|
| QSR1 | 是 QSR17 与 QSR19–20 的组合；前提是正在使用的指定 \(j\) 的固定 \(B,m_0\)，不是无条件结论。常数和分母一致。 |
| QSR2 | Gaussian、\(W_A\)、\(\lambda_B,V,\pi\)、sourced-plus-vacuum 原法与 \(p_{\rm D}=\tanh^2\beta_c\) 全部符合 BCR。没有引入 \(\lambda_M=V/W\)。 |
| QSR3 | 原 \(P_R\) 下 \(0\le j\le B\)、\(m_R=E j\ge m_0\) 是明示假设；\(0<m_0\le B\) 与概率质量一相容。 |
| QSR4 | 同一原池门版本的 mixed coefficient 保留 \(\lambda_B V W_E\) 分母和真实 kernel，固定尺度有限。 |
| QSR5 | 同门 genuine padding 后使用 \(V\bar r=W_K^2+W_Kb_K+q_K^\partial\ge W_K^2\)；两个旧来源贡献归因正确，没有漏 root self term。 |
| QSR6 | 原未选中 pool 二阶矩是 \(2/p_{\rm D}^2\)；GM5 给 \(F\le\lambda_B\)，SSG31 给 \(V\ge c_G\lambda_BW\)。均仅在原 homogeneous critical Gaussian 全实尺度域使用。 |
| QSR7 | 对原 generating prior 只求和 \(b\)，其余概率核与独立目标 prior 积分为一，得到 \(w(z)F(z)/V\)。没有对 \(j\) 条件化。 |
| QSR8 | 将 QSR6 的 upper 和 lower 按正确方向代入生成边缘后求和，得到 \(c_G^{-1}\sum_{\lvert z\rvert>CR}w(z)/W\)。 |
| QSR9 | 单位立方体中 \(h=\sqrt3/2\)，\(\lvert z\rvert^2\ge\lvert x\rvert^2/2-h^2\)。\(R\ge1\) 给 \(e^{3/8}\)，立方体尾包含给半径 \(C-h\)，变量代换给 \(R^3\)。 |
| QSR10 | 所选格点均在半径 \(R\) 内，权至少 \(e^{-1/2}\)；\(2\lfloor t\rfloor+1\ge t\) 给 \(\frac{e^{-1/2}}{3\sqrt3}R^3\)，包括 \(1\le R<\sqrt3\)。 |
| QSR11 | 相除常数为 \(3\sqrt3e^{3/8+1/2}=3\sqrt3e^{7/8}\)。尾积分在 \(C>h\) 上下降至零。 |
| QSR12 | 原生成边缘的尾对所有实 \(R\ge1\) 一致；这不是所选历史的相对尾。 |
| QSR13 | 先用 Gaussian 尾选有限 \(C_0>h\)，再取 \(L_0=\max\{1,\sqrt{8B/(p_{\rm D}^2m_0)}\}\) 即可。常数独立于 \(R\) 和实现。 |
| QSR14 | 只用 \(j\le B\) 乘原尾；池尾用原二阶矩的 Markov 界。两个尾各至多 \(m_0/4\)，不需要独立性。 |
| QSR15 | 在同一非负有限测度 \(j\,dP\) 下，并集预算给好区至少 \(m_R-m_0/2\ge m_0/2\)；没有除以 \(m_R\)。 |
| QSR16 | \(\lvert a\rvert\le C_0R\) 给 \(w(a)\ge e^{-C_0^2/2}\)，\(a\in E\cap K\) 给 \(W_EW_K^2\ge w(a)^3\)。三次源权正确。 |
| QSR17 | 先套合法池门 padding，再在非负 self expectation 内限制好区；系数是 \(p_{\rm D}^2e^{-3C_0^2/2}/(\lambda_BV)\)，乘好区质量 \(m_0/2\) 后正是 QSR1。 |
| QSR18 | 单调一维 Gaussian 的区间积分比较给 \(1+\sqrt{2\pi}R\)，\(R\ge1\) 后三维乘积给 \((1+\sqrt{2\pi})^3R^3\)。 |
| QSR19 | \(0\le G\le1\) 给 \(\lambda_B\le W,V\le W^2\)，故 \(\lambda_BV\le W^3\le(1+\sqrt{2\pi})^9R^9\)。方向正确。 |
| QSR20 | 对上一个分母 upper 取倒数得到正 lower；\(c_{\rm QSR}=p_{\rm D}^2m_0e^{-3C_0^2/2}/[2(1+\sqrt{2\pi})^9]\)。指数只来自粗体积界，无临界指数或最优性声称。 |

## 5. Gaussian 常数与两个相关门的完整重建

我独立核了单位立方体论证，包含容易发生方向错误的两个步骤。对 \(x\in z+[-1/2,1/2]^3\)，\(|x-z|\le h\) 给 \(|x|^2\le2|z|^2+2h^2\)，所以
\[
 e^{-|z|^2/(2R^2)}
 \le e^{h^2/(2R^2)}e^{-|x|^2/(4R^2)}
 \le e^{3/8}e^{-|x|^2/(4R^2)}.
\]
若 \(|z|>CR\)，则 \(|x|>CR-h\ge(C-h)R\)，最后一步使用 \(R\ge1\)。对每个单位体积立方体积分，再把其并集扩大到外部球尾，给 QSR9；立方体边界零 Lebesgue 测度不引入重复质量。

下界格点数对小 \(R\) 也成立。若 \(0\le t<1\)，\(2\lfloor t\rfloor+1=1\ge t\)；若 \(t\ge1\)，由 \(\lfloor t\rfloor>t-1\) 或直接分区间可得同一不等式。取 \(t=R/\sqrt3\) 后得到 QSR10。上下两界相除的指数是 \(3/8+1/2=7/8\)，没有漏掉 lattice 单元大小或 Gaussian 的二次分母。普通 Gaussian 可积性足以选有限 \(C_0\)，无需程序或数值计算。

两个门可能高度相关，但候选没有相乘它们的概率。它分别证明
\[
 \int j1_{\{|a|>C_0R\}}\,dP\le m_0/4,\qquad
 \int j1_{\{W_E>L_0\lambda_B\}}\,dP\le m_0/4,
\]
然后从同一个实际质量 \(m_R\) 中减去这两个 upper。池门自身保留至少 \(m_R-m_0/4\ge3m_0/4\) 的选择质量；好区至少 \(m_0/2\)。这些结论依赖 \(j\le B\)，没有把 \(E_P(W_E/\lambda_B)^2\) 自动移到 \(jP/m_R\)，也没有暗设 \(j\)、生成位置和池质量独立。

生成位置门只在已有非负 self term 中使用。候选未把它增加为新的停时、未将完整根或外部颜色揭示给 Gaussian observer，也没有请求一个未证明的 spatial-gated padding 定理。这个次序保留了来源合同的边界。

## 6. 分母、门增大与未编号结论

由 QSR5 得到的 self integrand 是
\[
 \frac{p_{\rm D}^2}{\lambda_BV}\,
 j\,1_{\{W_E\le L_0\lambda_B\}}\,W_EW_K^2.
\]
其中一份池质量来自原 padding 权 \(Z=jW_E/\lambda_B\)，两份根质量来自 \(V\bar r\) 的 self term；没有遗失原 \(V\)，没有把源边缘中的 \(V\) 又除一次，也没有把 \(\lambda_B\) 换成 AFN 的 \(\lambda_M\)。在好区使用 \(w(a)^3\) 后正是 QSR17 的常数。

对任意已指定 \(L\ge L_0\)，再次对这个 \(L\) 应用原合法 padding，原好区仍是池门的子集，故同一下界成立。对无门 \(\mathcal J_R\) 直接应用原无门 padding 同理。这些推论不依赖未知 mixed integrand 的点态单调性；候选 LF192 的说明是正确的，也没有声称某固定池门捕获完整响应的固定比例。

QSR20 只利用 \(G\le1\) 和 Gaussian 总质量，不需要 infrared 上界或未知临界纯幂。它对每个满足 QSR3 的实尺度成立；在一个已给定无界族上，如果同一 \(B,m_0\) 最终统一，则同一 \(C_0,L_0,c_{\rm QSR}\) 统一。仅有逐尺度 \(m_R>0\) 或增长的 \(B_R\)，不足以称这些常数固定。候选没有合并独立选择出的族，也没有把子序列结果变成 full mesh。

固定尺度的实际 current、complete root、physical kernel 和完整 Gaussian priors 已由 BCR 的构造合同支付。QSR 直接在该 law 上作确定源和的比较、非负限制和有限测度积分；没有重新取 finite-volume selector 极限，没有要求 cap equality 连续，也没有用裸 cylinder-TV 来识别完整随机根。BCR 的 fixed-hole/source-order 说明和完整审稿 §§9–10 均已全文检查；本次采用其明确合同，不声称重新独审全部 CFK/SP/RPF/PPD/GM/SSG 祖先。

零强度 \(\alpha_R=0\) 时，正的 mixed coefficient 不产生正 Gaussian 观察信号。\(m_R=0\) 或 \(B=0\) 也不能使用本稿正结论；没有对零质量归一化。重复 generating marks、singleton、\(j=0\) 记录和 queried-zero 外端点均符合上述处理。QSR 的小下界与 BCR self term 的旧 \(O(BR^{-1/3})\) upper 相容；没有把衰减的 lower certificate 当作整体 response upper。

## 7. 尚未支付的量

冻结稿准确保留了以下缺口，PASS 不予扩大：

- \(c_{\rm QSR}R^{-9}\) 不给统一正的 \(\liminf\mathcal J_R^{L_0}\)，也不给宏观 native response、surplus 或 Binder floor。
- 固定门内有选择质量和微弱 self response，不等于其捕获完整 response 的固定比例；response-weighted 门外相对成本未控制。
- 自项不证明同色互异 exterior pair 的 \(\Xi_R\) 或 \(\mathcal B_R^\partial\) 正质量，不证明 BCO 的固定 cut 质量。
- \(j^\chi\) 的正质量不能给 \(j^{\min}\) 代用，任意实际 attachment 密度、改 prior、改 target law 或 integer masks 也不能套用该 padding。真实 allocation \(\kappa\) 未付。
- Native/Gaussian 转换须保留原 \(\alpha_R\)、unit noise、记录和既有投影误差。任何下游正输入必须核对同 law、selector、gate、normalizer 和尺度族。
- 固定纯幂归一化、唯一 full-mesh 非高斯 tempered field、全部 Schwartz mixed moments、OS/clustering 和完整 Möbius/SCT 协变仍 OPEN。

## 8. 来源归属、历史与执行

QSR 的旧 self term、root flip、genuine padding、pool second moment 和 Gaussian 比较归原 BCR/RPF/SP/PPD/GM/SSG 等来源。新候选仅由 root 将它们与生成位置尾、固定双门和粗体积率组合。本审查没有以 unit 的地位或作者身份作为真值依据，也没有进行或声称全仓优先权审计。

BCR 作者主文原有 RPF/FNC pending 形成文字保持原样；其完整审稿保留后到 FNC 审查及接收历史。QSR 不使用 BCR26–28/FNC 组合，因此没有将其 pending 作者状态偷换成新前提。完整 BCR review 中其审者曾“只读 helper 文本”及各 metadata/clipping 恢复的历史，是该 source reviewer 自己的历史；我既没有打开该 helper 代码体，也没有执行或 import 它，不把那项阅读继承为自己的读域。

QSR 作者账记录未对本主文或账作冻结前修订；本轮身份守卫吻合该精确最终稿，没有候选修补。Root 在我审查期间另确认已在 QSR 冻结后才全文接收本人的 BCR source-only 包，不回填作者形成期；这不新增本人的共同形成角色。闭合 IFM 的作者接收和 RPC 的保护身份也不成为本稿来源。当前候选、两直接来源和已完成的本报告写作以前的显示均无裁剪或工具失败；更早 source-only/IFM 接收阶段的裁剪及恢复保留在它们各自冻结账内。

所有数学均手工检查。工具仅在 uv 下运行自写的文本、JSON、路径、base64 运输、字节、Git blob、SHA256、LF/CR 和时钟元数据操作；数学程序、CAS、枚举、模拟、形式 checker、received-helper 代码体阅读／执行／import、Git CLI、远端写入、作者／同行／旧冻结编辑均为 0。新审稿三件仅写本人的 review-qsr 目录。完整自读和最终身份守卫将在实际发生后由本报告的完整来源账、freeze 和最终交付记录。

## 9. 最终判定

| 项目 | 数量／结论 |
|---|---|
| 必改／可选／blocker／证明修补 | 0 / 0 / 0 / 0 |
| 新 QSR 完整非作者审票 | 1，由本报告及完整来源账、freeze 共同绑定 |
| 新祖先票 | 0 |
| 候选字节修改 | 0 |
| 数学结论 | PASS，精确 stated scope |
| 原始问题 | OPEN |

[BCR]: https://github.com/TheorySwampland/ising-model/blob/2938750acc8837ad139cbce76a253fb0838974cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/bco/sources/BCR-main.md
[BCR-R]: https://github.com/TheorySwampland/ising-model/blob/2938750acc8837ad139cbce76a253fb0838974cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/bco/sources/BCR-review.md
