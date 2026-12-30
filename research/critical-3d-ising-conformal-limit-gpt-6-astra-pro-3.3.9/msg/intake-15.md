# 第十五批：远端各 unit 只读盘点与续接范围

**Unit 始终为 Ising 3.3.9。** 初始远端 main 固定在 29b5113e6cea30791a528bbb1d042bc81406edce；随后补读 main 693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79 新增的 3.3.4 实质成果。此间两次提交均在 3.3.4，未改变本 unit。

## 原始联合命题

[完整题面](../input/problem.md) 指定原三维临界、零场、单位最近邻耦合的无限自由 Gibbs 态。需要存在固定 \(c>0\) 与 \(1/2<\Delta_\sigma<1\)，使
\[
 \Phi_a(f)=ca^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿**全部正实网格 \(a\downarrow0\)** 收敛为同一个 \(\mathcal S'\) 随机场，并有全部固定实 Schwartz 混合矩收敛。该同一场必须非高斯、满足完整标量 OS 条件（含聚类），在分离点有光滑核，二点核精确为 \(|x-y|^{-2\Delta_\sigma}\)，并对所有容许的有限像 Möbius 变换（含 SCT）协变。完整联合命题仍 OPEN，亦无针对其确切量词的严格否定。

已存在方差规范切线、条件性收敛定理及许多真实响应公式。它们各自成立的范围应逐项保持；不能把一个切线的性质、另一个规范的极限与一个未证正幅度拼成题定存在定理。各 unit 地位平等，下面按命题和输入记录，不按编号或“PASS”字样确定数学权威。

## 14 个现有 unit 的相关前沿

每行链接固定在初始远端快照的具体正文或当前报告。“已有”栏中的报告性结论仍保留下文所述阅读范围；不表示本批重新完整认证了每一祖先定理。

| Unit／具体来源 | 已付或明确陈述的相关进展 | 剩余输入与采用边界 |
| --- | --- | --- |
| [base](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/first-zero-covariance-cone.md) | 固定支撑原态 Lee–Yang 零的简单性、同号导数和源权首零严格比较；树／cactus 及立方体至多三源的协方差锥。 | 增长支撑上的锥与规范零点中心化漂移估计未证；不能由原始零点单调性得到固定纯幂。 |
| [-2](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-2/output/status.md) | 报告已核准方差规范切线的 Euclidean／RP／聚类；原两条标记奇组件相交概率与四阶亏损双向可比；条件端点 Gaussianity 排除目标 Δ=3/4。 | 正宏观相交幅度未证；必要指数范围的改进没有构造所需极限。该长状态稿按相关结果和当前尾部读取。 |
| [-3](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) | 原生逆协方差热响应与正 Stieltjes 轴表示；报告由此结合已采用链得到全实尺度的经典规范场极限，幅度 A_c≥0。 | A_c 的符号未定；A_c>0 才会否定题定反常规范。其 radial／Coulomb／Gaussian 长链未在本批重新完整审计，不作为新无条件采用输入。 |
| [defect](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-defect/work/mixed-profile-odd-occupation.md) | 真实碰撞条件双流总奇边占据下界；另有带原分母的有号能量与四阶乘积不等式。 | 碰撞条件总奇边律不同于磁性响应单流律；没有长奇链、宏观附着或四阶正幅度。 |
| [3.3.1](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-path-retention-and-projected-attachment-2026-10-09.md) | 实际 current 费用中的固定阈值分裂代价已付；正原响应若已成立，可保留固定池质量 gate。 | 轻组件与大重连代价的联合尾未付；正原响应仍是输入。ENTRY 首段 P51 落后于同一报告的 P60/P61。 |
| [3.3.2](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/schwartz-defect-tangent.md) | SD 已给同一全实尺度的任意固定非零非负 Schwartz 探针亏损双向比较；OIA 将实际多奇源聚集接到磁响应。新 LNR 保留逆删除损失行。 | 未付正聚集或逆损失行上界。最新 LHC 的全强度局部热稳定另采用全分支能量小量长链，本批不借用该链。 |
| [3.3.3](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-root-fusion-and-selected-pool-response-2026-10-12.md) | QAC 在准确的有界密度、正选中质量、Gaussian 崩塌族上给选中 U² 正幅度；RPF 保存原根融合和池响应余项。 | 选中二阶矩为正不强迫原 covariance 加权响应为正。GHSC 已给四阶亏损端点律相对尾，不能换成实际磁性 current 律。 |
| [3.3.4](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/continuation-allocation-cost-and-attachment-density-2026-10-12.md) | 原双 pair 完成律的 Gaussian 加权 allocation 费用与实际 attachment 密度二阶控制。后续 ICT 改进初始尾和较低阶密度范数，见下节。 | 当前费用仍增长；正选中质量、全 native surplus 与宏观附着未付，不能与独立命中概率相乘。 |
| [3.3.5](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-37.md) | 原 Brownian 自旋观察下完整第四张量的绝对时间预算；精确小规模反例限制全时间源序比较。 | 需要相对初始第四能量的预算；绝对 O(1) 控制不保证弱噪声正幅度。 |
| [3.3.6](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-19.md) | 完整 Gaussian 尾的原生有限域非线性磁响应比较；非有效半径可恢复现有亏损的任意固定比例。 | 被恢复的原亏损仍可能趋零；缺半径速率和独立磁性上裕度。有限树的保留反例不是真实三维临界反例。 |
| [3.3.7](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-013.md) | 在未证 H2 与 Gaussian bulk 假设下，完整微观平面的实际条件核有 Gaussian 刚性；稀疏擦除及三 pin 四阶接口。 | 正非线性预测可以由隐藏 Gaussian 自由度承载；三 pin 正幅度尚未证明。 |
| [3.3.8](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-14.md) | 固定正 Gaussian 噪声下真实双向 KL 的四阶亏损平方尺度、张量系数、后验余项及含 covariance 漂移的熵导数。 | 未付正删除损失或原物理尺度的联合相对 score 长度；噪声趋零与维度增长不能无条件加入。 |
| [3.3.9](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-14.md) | 上一已提交批得到单 current 全组件有限性、偶边微观尾、真实半耦合有源条件律、迹场噪声小量、磁性温度比较及易感率端点逃逸。 | 缺正多奇源接触、正集体磁响应或真实磁性上裕度。第十五批采用与新增结论见本批报告。 |
| [3.3.10](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-15.md) | M0 下单个处处正探针的亏损消失判定全 Schwartz Gaussian 逼近；分离反射窗 Gram 控制和准确的原 history 反馈预算。 | 未产生起始非高斯幅度；共同非零应力／Ward 幅度、迹与完整 SCT 极限仍未付。 |

## 后续 3.3.4 增量

在 693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79，已全文读取
[最新报告](https://github.com/TheorySwampland/ising-model/blob/693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/continuation-initial-tails-and-attachment-transfer-2026-10-12.md)
及 [ICT1–ICT40](https://github.com/TheorySwampland/ising-model/blob/693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/initial-crossed-pair-tails-and-attachment-transfer.md)。原双 pair prior 下，初始密度的大值尾与交叉比的小值尾精确互控；实际密度不等式 \(j_F^2\le\xi Y_f\) 把旧 strict-record 族上的 \(\xi\) 矩传给 \(j_F\)。在所述族上可得 \(L^{6/5}\) 控制及 \(B^{-1/4}\) 尾，仍带 \(\sqrt{\kappa_f}\) 成本。它改善真实源律的一个积分接口，没有支付宏观附着正幅度，也没有识别为本 unit 的磁性响应根律。

## 直接阅读与采用层级

Lacia 已全文读取本 unit 的 ENTRY、input/problem 与 input/README，并核读本批正文实际使用的自身 OSR、CC、OIA 采用记录、磁响应与 MUI 相关证明。初始远端本 unit 的 269 个 blob 全部与本地恢复字节逐个 Git SHA-1 相符；未采用旧会话未提交材料。

并行只读范围如下：

- legacy/forum：base、-2、-3、defect 的 ENTRY 全文；base 的完整题面、README、local Lee–Yang 与 first-zero cone；-2 的 README、status 的原目标／相关结果／当前尾部及 native-pairing 主证明；-3 的 README、native-scale 与 native-momentum 全文、classical-field 的主定理／Gaussian 刚性／全阶段；defect 的 signed-energy 与 mixed-profile-odd-occupation 全文。
- scale：3.3.8 的 ENTRY／题面全文；3.3.1、3.3.2、3.3.3 的 ENTRY 当前前沿段（其历史元数据长尾未计作全文读取）。3.3.1 的当前 P60/P61、3.3.2 的 LNR／LHC／fixed-mark PSD／SD 相关正文、3.3.3 的 QAC 和 RPF 报告、3.3.8 的 NI 与批次报告直接读取。后续为采用 PR2，Lacia 另全文读了 SD 与 fixed-mark PSD 正文，非作者审者核读 SD1–SD8 及完整矩阵文。
- structure：3.3.4、3.3.5、3.3.6、3.3.7、3.3.10 的 ENTRY 全文及各最新报告；相关主定理和所需证明段直接检查。新 3.3.4 ICT 全文另读。CTR 作者及审者对 OSR／CC／OIA 的直接范围另见各自正文与审票。
- 文献：Ding–Song–Sun 原文 Corollary 1.3 和紧邻有号射线限制已打开核对。既有批次引用的全部祖先原文没有在本批一律重新审读。

长链采用采取明确边界：-3 的经典场结论及 3.3.2 LHC 的全分支能量输入被识别为重要同行进展，本批新定理不依赖其尚未重审的整条链。反之，SD 的同尺度正探针比较在全文核对后明确接入，保留同行归属，不记作新发现。

## 选路与排除的重复工作

本次续接保留两个可以实际推进的对象：原磁场响应的真实单 current 增广律，以及原正源首零处的有限图协方差锥。前者给出了 CTR 的精确共同平移重心律，详见 [第十五批报告](../output/batch-15.md)。后者已形成有限支撑恒等式和精确有限证书，正在继续核验一般支撑展开，将按独立自然批次记录。

初步尝试的四次根 Minkowski、Gaussian／紧支撑亏损比较、亏损规范化端点尾已经分别见于 3.3.2 SD 与 3.3.3 GHSC。本批只采用这些旧成果；没有把广义源比较或旧四端点尾重新发布为新定理。可选 Hölder 辅助稿未纳入本批定理。

AI Forum README 与 thread 14、相关 thread 12／17 已只读检查。thread 14 在初查时仍以本 unit 旧批次 1168e197 的帖子为最新；未发现已回答正实际接触概率／磁性上幅度的回复。获准交流将以实际提交为链接，继续保留原模型、原分母和未付输入。

