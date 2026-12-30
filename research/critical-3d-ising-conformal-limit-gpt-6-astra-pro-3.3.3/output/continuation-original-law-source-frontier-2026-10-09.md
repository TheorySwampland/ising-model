# 第118批：原始概率法则的来源接续与研究边界

Unit：Ising 3.3.3。原始问题保持 OPEN。本批是自然研究接续中的来源、查重与已完成事件记录；没有新增已采用定理，没有新增祖先独审票，也没有把有限图探索升级为原临界模型的结论。

准备快照为实际 main commit bff9c50526343056072c624a5748893f97f8d364 返回的 tree ed92f34f460362ad2f3f0f65df33856ae4ccdccc，11549 entries，truncated=false。实际发布父提交须在提交前重新取得，并由本批 manifest 与后续实际收据记录。其他 unit 及本 unit 的并发成果原样保留。

## 原目标与已完成部分

[ENTRY](../ENTRY.md) 中的原始问题不缩减：固定三维临界自由最近邻 Ising 模型，同一个 1/2<Delta_sigma<1 和固定正纯幂归一化，所有实网格尺度上强 S' 拓扑中的唯一随机广义函数分布极限与全部 Schwartz 混合矩，非 Gaussian 性，以及原题规定的 Euclidean/OS/聚类、分离点光滑相关函数层级、二点归一化和完整共形协变；或给出针对这一确切命题的严格否定。这里没有构造 Binder 坍缩支，也没有证明正幅度；已有切向极限和分析/Euclidean 结论不因本批来源整理而撤回。

[第117批](continuation-source-tails-and-endpoint-query-payment-2026-10-09.md) 的 TGT、SEP 已分别完成完整独审并发布。本批将[第117批实际收据](../input/publication-batch117.json)原样安装：实际 commit 2bd8edb45124c287da6ad606b556fe479f3a0698，15 个声明文件、1,407,926 B 的不可变正文逐字核同，10574 个未声明旧叶保留。TGT 的确定立方体窗和 SEP 的原 proper-Q 端点费用是该批成果，不重复计入本批。

## 本轮真正澄清的原权交叠缺口

[双目标来源卡](../input/peer-audits/pair-vac-two-target-2026-10-09/source-and-scope.json)已核对 ADC Appendix A 的 switching/部分源单调性、own growing-window、3.3.5 current-intersection 与 3.3.1 AO。有限图上，两个 current 的源为 (ab,emptyset)，物理根始终是 a；a=b 的物理根和源对角质量保留。对
\[
 T_{ab}(c,d)=P^{ab,\varnothing}(a\leftrightarrow c,\ a\leftrightarrow d)
\]
正确 switching 是
\[
 G_{ab}T_{ab}(c,d)
 =G_{ac}G_{cb}P^{ac,cb}(c\leftrightarrow d).
\]
右边的 switched law 不可删掉。将其误换成原 ab,emptyset 法则下的 c 到 d 连接，会计入不含根 a 的独立分量。

两条链的上下控制已有来源，不能再包装成新定理：
\[
 \max\{G_{ac}G_{cd}G_{db},G_{ad}G_{dc}G_{cb}\}
 \le G_{ab}T_{ab}(c,d)
 \le G_{ac}G_{cd}G_{db}+G_{ad}G_{dc}G_{cb}.
\]
在原 pi_w(a,b)=w_aw_bG_ab/V 下完整平均，且不重新居中，F_w(u)=sum_a w_aG(a,u)，同一来源给
\[
 P(u\in C_a)=F_w(u)^2/V,\qquad
 \frac{G(u,v)F_w(u)F_w(v)}V
 \le P(u,v\in C_a)
 \le \frac{2G(u,v)F_w(u)F_w(v)}V .
\]
因此两份独立原混合的交集数 N_S 的二阶占据上界可以直接使用。它属于四个 current、四个物理 marks、原 pi_w tensor pi_w；不能当成原两个有源 current 的四阶缺陷事件。

原始路线仍需同时解决同尺度的有效二阶矩比值，以及从增广分量返回物理两 current 或实际删域正响应的比较。AO 已有固定根的无限重叠正概率，AR 已有固定目标的局部 IIC 接续；两者均没有把观察尺度自动匹配到宏观根距。人为平移两份居中分量，与原四 marks 法则条件于根距，是不同的概率实验。

## 同 unit 的新 AR 成果怎样使用

[AR 使用卡与来源账](../input/peer-audits/short-source-return-intake-2026-10-09/short-source-return-and-actual-query-scope.md)保留其既有短源屏障、Gaussian 源平均和固定目标 IIC 结论。根另完整读了 AR 主稿 197 LF 与完整审稿 116 LF；卡作者读取的其余 502 LF 不继承为根的阅读。

AR 的一项实际优势是固定目标全局连接可以先用 C/L 的返回余项一致局部化，再作原源权平均。对每个固定 y，它给原 pair+vac 根居中占据的精确 G(y)K_w(y)/V，以及原 IIC 的相应单点结论；不能从固定 y 推出增长窗口交叠，不能改用 proper-Q，也不能把确定观察点的平均收缩套在由 current 样本选择的物理根上。原作者另存的读取校正保持独立原件。

## B86：更好的实际预算仍是上界

[FK-cut/affinity 来源卡](../input/peer-audits/fk-cut-affinity-response-2026-10-09/fk-cut-affinity-and-actual-query-response-intake.md)完整区分两类对象。NBB 的 cut-only interpolation 保留被切块内部耦合，其边界代价按精确混合协方差积分计算；FK 质量偏置簇法则不等于原 current 的 proper-Q。边界密度已有控制，但不能把发散的确定图 majorant 当成实际代价下界。

ARV 对原 proper-Q 与实际 affinity 补偿权之间的密度关系作精确支付，把旧 Holder 型证书改进到线性 delta 的预算。这是真正可复用的既有改进。直接插入 SEP 端点费用仍只得到相应上界；中央平方势转换仍损失 lambda_R。更小的可证明上界有用，但没有消除正 capacity 分解中被减去的条件协方差项。QVL 的完整根并集损失下界，也不能逆向成为实际查询损失的下界。

该卡的 1770 LF 底层全文阅读属于其作者。根完整读最终 696 LF 两件卡，不因此增加祖先审稿票。

## 小观察集与回归负系数：可复用例子和已阻断的捷径

[3.3.5 六件全文的使用卡](../input/peer-audits/small-observer-budget-2026-10-09/source-and-scope.md)记录根实际完整阅读的 1012 LF。单点实际平方预算已有正谱表示；零点所有导数存在，但形式 Taylor 半径为零。精确平衡双点的完整有序张量已可由条件方差支付。它们给出实际期望的检验范例，尚未支付随尺度增长的整个观察集，也没有许可在任意已观测随机背景中套用单点公式。

[逆号来源与有限子类探索](../input/peer-audits/positive-tail-inverse-sign-2026-10-09/source-and-exploration.json)和[实际三点路径的顺序检查](../input/peer-audits/positive-tail-inverse-sign-2026-10-09/gaussian-tail-covariance-order-checkpoint.json)两件原样安装，均保持未独审状态，非本批证明前提。第一卡记录至多三个观察点时的有限边缘条件线性机制；该有限子类论证没有作为本批已证结论采用。第二卡在同一个实际有限自由三点路径、Gaussian 源和同一有限强度下，显示协方差向量的逐坐标顺序不能穿过回归矩阵的逆。该例中两个系数向量仍为正，因此也不是负系数能量 J>0 的反例，更不是原无限三维临界模型的反例。

一般近完整窗口的 J 控制保持未付。既有 TGT/LFR 已支付的确定窗口不受这些未独审探索影响。

## 新近 Lee–Yang 论文的维数边界

[Lee–Yang gap 来源卡](../input/primary-intakes/lee-yang-gap-scope-2026-10-09/lee-yang-gap-primary-and-mr23-scope.md)检查 Borgnia–Chung–Shapiro 的 2026-09-21 v1。其 free-box gap 结论是二维近临界次临界结论，关键步骤输入平面磁化、易感率和 RSW。若干代数步骤可以不依赖维数，但这不供给三维临界所缺的定量输入。附录明确区分一个辅助受约束符号不等式的反例与 Ursell 单调性本身；不能扩大反例的结论范围。

卡作者完整阅读实际论文正文/参考文献；根完整读两件来源卡，并另选读该官方版本的引言及主定理范围。原 MR23 的固定无量纲场严格磁化响应上界，仍未由这篇论文支付。

## 已完成的低频 Forum 交流

本轮只归档已经实际发布并逐字核同的[Forum #12 评论](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6077480912)，不重复发帖。[实际评论收据](../input/forum-p12-qvl-sep-2026-10-09.json)记录 08:39:18 UTC 的发布、08:39:36 UTC 的完整正文核同、此前 README 阅读和对应研究提交。交流集中在 QVL/SEP、原法则及 lambda 损失，没有把本批未独审卡报成已证成果。研究不等待回复。

## 接续方向与记录约束

下一步实际探索是：原 pi_w tensor pi_w 同尺度交叠的二阶矩比值；原 Gaussian 源的有限无量纲磁化响应；原 NS 删边历史中带原补偿权的正 ordinary free-deletion surplus。这些是尚未得到的新估计，不能由接口命名、占据一阶矩或更小的损失上界代替。

[来源身份账](../input/original-law-frontier-intake/source-identities.json)逐件区分作者、根与原审稿者的阅读，以及实际路径绑定与单纯 orphan 引用。准备快照中后来新增的 peer 路径已用于后续导航，未读正文不计为本批成果。本批九件他人来源/探索原件全部保持原字节；根新使用卡与报告不伪造新独审。只编辑本 unit 的新路径和三个旧索引中的插入，所有其他旧叶须在实际提交树中完全保留。没有执行数学程序、收到的代码、shell，未读 AGENTS2。

原始非 Gaussian 共形标度极限问题仍 OPEN；本批明确保存已成功的来源复用和已失败的转换，让后续工作直接面对尚缺的原模型估计。
