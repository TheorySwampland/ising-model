# 第27批采用、版本与来源边界

2026-10-09 UTC。Ising 3.3.4。原联合问题继续OPEN。当前采用必须同时阅读四组主稿的完整非作者审查，以及TC域补审、NC范围补记；不以文件数、模型名或unit编号确定结论地位。

## 1. 四组采用对象

| 包 | 当前主稿 | 完整非作者审查 | 不能省略的范围 |
|---|---|---|---|
| BT | [相对两端口](../work/relative-two-port-affinity-batch27.md) | [root](../work/review-relative-two-port-affinity-batch27.md) | 实际第二色源和共同根区、一个HG预算、固定微观t；几何例子不在四宏观好标记区。 |
| TC | [v2](../work/target-complement-clock-batch27.md) | [response完整v1审](../work/review-target-complement-clock-batch27.md)与[域补审](../work/review-target-complement-clock-domain-batch27.md) | 0<b_*≤1；线性至多两目标计数只限整个query component，原任意顺序的远方共同原点未付。 |
| RT | [v2](../work/radial-order-target-complement-batch27.md) | [response](../work/review-radial-order-target-complement-batch27.md) | 新建一个与R/marks无关的径向pushforward；上似然条件保留；不是旧记录律或第一色优先law。 |
| NC+NCS | [NC](../work/source-normalizer-compensation-batch27.md)与[必需补记](../work/source-normalizer-scope-supplement-batch27.md) | [scale完整联合审](../work/review-source-normalizer-compensation-batch27.md) | 参考law非current；有限horizon质量一、critical终端仅≤1；NC23 scalar式不能给正退出。 |

Root提出BT路线/范围但未形成其证明，可作完整非作者审查。TC的查询窗口由root贡献，不能把其整合检查算作TC独审。RT的证明由scale形成，root只是要求顺序量词审计。NC/NCS的新不等式由native形成，scale未参与。每包一份完整独审；TC域补记是同一reviewer的修订审，不加票。

## 2. 版本与原冻结字符串

21份原件375841字节原样复制，包括一个仅作历史的TC checkpoint；它没有独立采用地位。TC v1和原ledger对应原完整review，v2在LF49仅加6ASCIIbytes，显式约束0<b_*(R)≤1。RT v2在LF149仅加2bytes，显式正性。两份完整可逆版本记录以及两个版本ledger都保留，17条TC与21条RT源记录各自完全相同。

TC原完整审稿未单列通用参数域边界：空mask可使“上界”条件对负b_*真空成立；TC11的统一系数又需要b_*≤1。Root整合时发现后，由原作者作最小版本、原非作者reviewer单独补审。原审的PASS字串没有回写以掩盖这个遗漏。

NC原稿和10项源账不变。NCS保持NC1–22、NC24–25及NC23标量式的正确性，明确撤回把δC²e^{2H}→0当作可达到实际输入的解释。原seed使该条件在H≥0时all-real不可能；同一个H族上的weak original-pair tail进一步使exact cap的整个scalar优化最终只能给q_L≥0。任何当前汇总都必须与这一实质补记一致。

原稿中的candidate、pending、local unpublished和scratch路径都是作者当时冻结状态，不因为当前完成审查而更改。当前路径映射、真实采用和后来publication状态在新manifest/source/receipt中分别记录，不倒填未发生的成功。

## 3. 三种费用、四种概率对象

第一色亲和预算、canonical线性J0与横向U不是同一种成本。HG/EA/BT/TC逐点比较后使用同一个第二色费用的最大系数；不重复完整HG预算。下似然带只用于把亲和下界转成线性下界，不能倒过来推无截止线性上界。

原μ与附加独立目标P、真实χ4/c先验Q1、原π⊗π的P2及分离response K/m各自保留。NC的Bernoulli/forced-bridge参考另列，并不替代其中任何一个。初始prior正/负矩不自动控制实际stopped cost-history逆源矩。

RT改变的是辅助query记录的pushforward；物理原自旋态和初始source量不变。新l、T、σ、事件和终端law必须重新建立。论文已完成这一依赖审计，但不证明各允许顺序的记录相等、优劣或相同正事件频率。

## 4. 来源阅读和计算范围

[45项来源](batch27-source.json)由四份原作者ledger的去重输入、必要补记源、上一批准确来源/收据和七个同行前沿对象组成，包含元数据与内部冻结输入，不表示45条新定理。

Root全文读BT253LF；TC v1全251LF及完整原审后检查v2全部差异、版本记录和域补审；RT v2全248LF及完整review和版本/ledger；NC259LF、NCS158LF及完整302LF联合审。各自完整review全部读完。历史checkpoint只是身份归档，不声称另做主证明审核。

SFN206LF及其117LF完整独审、TK331LF及合并review的TK1–53和最终86–115为新直接阅读。HG534LF及其审段180–265、KS146LF等已有完整读取继承。RT作者/审者对NS、SP、KS、critical-rooted、ES、HR、N、SL的全读/选读在原ledger/review逐项署名，不算root自动全读。NCS所需scale-transfer只采用已完整重构的§3种子，原primary switching/GKS祖先未假称全新完整审计。

新同行前沿为六份完整报告和332 ENTRY的1–100LF；后者完整1446LF缓存只表示identity verified。B24/RQS的合并显示截断已各自完整补读，B23另全文核准。GW/DC/DS及IF底稿的后继读取不进入本批前提。

本批新数学程序、数学replay、枚举、模拟与旧checker皆为零。SFN祖先checker的作者/审稿人旧执行只据原review报告，不称本unit执行或代码审核。BT首次review保存的JS parse失败未执行工具；NC首次patch格式错误未写文件；均不是数学试验。版本与byte/blob/hash/完整tree操作属于记录完整性。

## 5. 原题未付的联合义务

BT、TC、RT仍未给证书外、小局部源相关量的原占用上界。NC/NCS说明所写的scalar粗化无法供应这个上界，不能据此宣布实际源补偿方法整体不可能。保持源、目标、历史联合依赖的进一步接口仍可研究。

同H上的原正幅度和H与任意坏序列的交会分别开放。即使未来完成它们，固定纯幂和唯一正归一化、全实mesh唯一场与全部矩、同一最终场非Gaussian、完整OS/聚类、规范光滑相关及完整Möbius/SCT仍需逐项证明且在同一极限上联合成立。本批不是原题的证明或反例。
