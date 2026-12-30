# 第26批采用、来源与不可升级的边界

2026-10-09 UTC。Ising 3.3.4。**原始三维临界非高斯共形标度极限仍为 OPEN。** 当前采用由下列完整主证明、对应完整非作者审查与精确来源共同限定；作者原串中历史待审/未发布措辞不回写。

## 1. 四项新结果与独立角色

| 结果 | 主稿及完整独审 | 采用范围 |
|---|---|---|
| UC | [UC1–29](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/uniform-coupling-occupation-obstruction-batch26.md)、[scale审稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-uniform-coupling-occupation-obstruction-batch26.md) | 固定每条微观边t的有限简单连通图，完整原NS U、W无图一致趋零模量；root提出构造及路线，不计独审。 |
| AF | [AF1–24 v2](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/unmatched-source-affinity-batch26.md)、[root审稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-unmatched-source-affinity-batch26.md) | 真正第一色亲和链与同一H上的未匹配成本正下界；root未参与证明形成，完整非作者审查通过。 |
| RA | [RA1–22](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/retained-unmatched-affinity-batch26.md)、[scale审稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-retained-unmatched-affinity-batch26.md) | 原macro marks、prospective clock、似然带、协方差retention及first-exit条件下的实际未匹配U正下界；尚无上付款。 |
| EA | [EA1–17](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/endpoint-complementary-affinity-batch26.md)、[response审稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-endpoint-complementary-affinity-batch26.md) | 原查询分量或真实单割点查询侧上两色投影源差等于查询端点，完整加权亲和成本由第二色预算支付。 |

四篇作者均为native；UC另有root形成贡献。独审为scale两篇、root一篇、response一篇，共三位不同审稿人，不冒充四位。Scale对旧T/G有作者角色、对旧TV有审查角色，已逐篇披露；Response对旧森林的作者角色不参与EA证明。Root已全文读四主稿及四审稿，但不会由这种综合阅读再加审票。

AF [原v1](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/unmatched-source-affinity-batch26-v1.md)与[精确格式记录](unmatched-source-affinity-versions-batch26.json)同时保存。唯一变化为LF22补一处TeX反斜线，21697→21698字节、284LF不变；原v1逐字可恢复，数学内容相同。RA的作者源账仍准确绑定v1；EA绑定v2。四份原作者源账也保持冻结：[UC](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/uniform-coupling-occupation-sources-batch26.json)、[AF](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/unmatched-source-affinity-sources-batch26.json)、[RA](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/retained-unmatched-affinity-sources-batch26.json)、[EA](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/endpoint-complementary-affinity-sources-batch26.json)。其中旧“local/unpublished”是各自冻结时刻，不能被解读为现在未发表的声明。

## 2. 不能互换的概率、权重和停止时刻

P 是原 μ 加独立原目标先验π；Q₁的初始标记为χ₄/c且第一色改源；P₂保持π⊗π而第二色改源。响应选中K/m只在正响应质量时等于Q₁的分离条件法。所有对照都继续原nominal查询策略，T在读取第一条分离答案之前停止；τ仅指原μ完整终止。

AF/EA亲和成本的原μ权重是 \(w_xw_y\sqrt{G_G(x,y)r_{1,k}^{xy}}/V\)，TV的J权重则是 \(w_xw_yr_{1,k}^{xy}/V\)。二者只有在真实pre-query似然下界带内才按RA得到所需下界转换；未带截止的affinity付款不是线性TV/完整KL上界。所有源、目标、分母、实际查询历史保持原定义。

RA的flag优先级为坏标记、上似然、下似然、retention、prospective clock、原T。上flag先于retention才有retention处Q₁质量≤M倍P质量。最后一次造成越界的查询仍计费；不能用之后的似然值假充之前的上界，亦不把退出后返回的记录重新纳入。Clock只在原分离响应上有已付尾，并非整个Q₁上的平均寿命或平均clock。

## 3. 同一H、临界限序与有限图界限

固定源的AF/RA亲和等式及EA付款直接在已构成的实际临界概率中成立；固定四物理标记先于全可和Gaussian混合，固定实R先于尺度变化。N/HG/KS提供实际终端质量和几乎处处有限寿命；没有用形式柱martingale代替概率，也没有假定平均查询次数有限。

统一正margin只在原SL/N/TV的同一个明确H家族及0<δ≤1/2使用。H未被证明覆盖所有坏序列，不能推出全实尺度非高斯幅度。RA/EA的U时间和仍可能无穷；所有余项先按非负项定义，只减有限ordinary-loss费用，不出现无穷减无穷。

UC图的核心度数无统一上界、内部源为零；精确CW自旋边缘不等于在有效核心上运行NS。其完整原记录反例并不提供RA的空间/clock/retention扇区反例，也不反驳固定临界立方模型。固定t的普通恒等式不足以支付全部图的U，这不等于证明“三维几何是唯一可能的额外假设”。

EA单步推导可用当前边的t，统一全历史常数 \(K_t=4t^{-3}\) 在本文用于相同固定耦合的有限模型及原临界模型。没有把此常数用于无统一正边权的非均匀图。EA的真实单割点查询侧必须同时包含查询边和两个目标；源投影的割点电荷按该侧奇偶性确定。

## 4. 已付并集与仍未付上界

HG匹配证书上r₁=r₂且两个原/改变核分别相同。EA端点互补证书上首先有 \(t^2\le r_1/r_2\le t^{-2}\)，再有 \(h_1^2\le4t^{-2}h_2^2\)，组合才给Kt。取两种证书的一个并集指示，整体≤2Kt l；不是把同一第二色预算算两遍。

EA17有限plaquette仅证明相对HG匹配集合的局部严格扩张及正亲和成本。它不证明正横向excess、宏观retained频率，或该例不属于其他早已付类别。P30报告已有端点源/二端口等不同付款，当前来源层明确保留；EA作者冻结历史不回写。

RA19常数 \(M=48/\alpha_H^2\)、\(\eta=\alpha_H/12\)、\(\rho=1/2\) 下，EA后的余区仍满足

\[
\mathfrak U_{\rm rest}^{\sigma}\ge
\frac{\sqrt{2\eta}}2[\alpha_H-(9M+2K_t)\delta]_+-t^{-2}\delta.
\]

因此同H上的假想δ→0分支必须在既不匹配也非端点互补的实际保留区留下正占用；该余区上界仍是缺口。源差D的真实更新 \(D'=D\triangle[(\xi_1\mathbin{\mathrm{xor}}\xi_2)\{u,v\}]\) 不保证只剩两源、频率小、后续仍付、query origin属于D或同一paid class不变。

## 5. 来源和研究批次

32项来源区分正文、完整review段、报告与继承。HG534LF、其审稿HG段180–265以及KS146LF的root新读取逐一说明；NS/SR/deletion只采用其明确有限段。没有新全文重审ADS/DSS原始论文。七份最新同行报告不充当其底层新定理的证明前提，各unit平等，其他目录零修改。

新的两端口相对第二色混合、target-complement clock及SFN的小源相关定位在下一自然批次继续；本批不预支这些候选的非作者审查。四份作者稿没有数学程序、旧checker或枚举执行；来源和发表完整性检查也不称作数学测试。

原题的固定纯幂及正幅度、全实mesh唯一场和全部Schwartz矩、同一最终场非高斯与完整OS/聚类、光滑规范相关层级和完整Möbius/SCT分别保持未完成。任何一个局部付款都不自动完成这个合取。
