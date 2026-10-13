# 第45批：原实际观测下四异标签的弱桥转移

Unit **Ising 3.3.9**，2026-10-13 UTC。原始问题仍 **OPEN，既未证明也未反驳**。

本批闭合 FBT：在指定四顶点弱桥模型及其有限独立块直和上，首次为本批所处理的四异标签余项写出带明确驱动项的实际能量上界，并证明仅靠该余项自身零时能量的统一齐次控制不成立。结论保留原完整源、观测率、完整归一化和共同输出。它不宣称已控制一般临界格点，也没有把局部相对比值发散误判为完整能量发散。

## 1. 与原题的关系

原题指定零场、单位最近邻耦合的三维临界自由态，需要固定 c>0、Delta_sigma在(1/2,1)，使 c a^(3-Delta_sigma) sum_x sigma_x f(ax) 沿全部正实 a趋0收敛到唯一实S-prime场，全部实Schwartz混合矩也收敛；同场须非Gaussian、具有规范纯幂二点函数、OS与聚类、分离点光滑相关核和完整有限像Möbius/SCT协变。统一正归一第四振幅仍是未付核心之一。

既有 ROT 控制重复观测指标，SCT 控制三个不同观测指标中与源重合的部分。剩余四个不同物理指标可记为F，完整不同观测指标张量仍是S+F，二者有符号交叉不能删。本批给出一个有限图族中的实际F控制，检验这种分解是否必须允许部分间的驱动。

## 2. 原有限族和正估计

图为路径1—2—3—4。两个外边的tanh耦合均为1/2，中桥为epsilon∈[0,1/4]。完整源w_i=1，四个正观测率均为

\[
q_\epsilon=\frac{2}{3(1+\epsilon)}.
\]

逐行验证给出原适应条件qF<=w和完整rho<=1。记K_epsilon(h)为四个不同自旋的四阶连通累积量，原实际观测场为h=tq_epsilon sigma+sqrt(tq_epsilon)Z。保留全部有序标签，则

\[
\mathcal E_F(t)=24q_\epsilon^3E[K_\epsilon(h_t)^2],
\qquad \mathcal E_F(0)=6q_\epsilon^3\epsilon^4.
\]

以E_U(0)记旧SCT源onsite的初始平方能量，完整原分母仍为T0，有16q_epsilon^3<=E_U(0)<=T0。本批证明

\[
\boxed{\mathcal E_F(t)\le1152\mathcal E_F(0)
 +3\epsilon^2\min\{25t^2/36,1\}\mathcal E_U(0).}
\]

因而每个有限T>=0，

\[
\boxed{B_F(T)\le1152T\frac{\mathcal E_F(0)}{T_0}
 +\epsilon^2\min\{25T^3/36,3T\}
                   \frac{\mathcal E_U(0)}{T_0}.}
\]

特别地B_F(T)<=432T epsilon^4+epsilon^2 min(25T^3/36,3T)。这些常数不主张最优。与旧ROT/SCT通过完整Hilbert空间Cauchy合并即可控制此有限族的完整张量，原S与F的交叉没有被当作零。

## 3. 证明中新的实际律步骤

对两个孤立二聚体的条件均值a,b和内部协方差c,d，精确桥分区函数给出全实场展开

\[
K_\epsilon(h)=4\epsilon abcd+E_\epsilon(h),
\qquad |E_\epsilon(h)|\le12\epsilon^2.
\]

原相互作用自旋律相对两个独立零场二聚体的密度恰为1+epsilon sigma2 sigma3。a²c²与b²d²分别在整块自旋/噪声翻转下为偶函数，故其乘积的密度修正期望精确消失。此处在原率q_epsilon与原实际共同输出上计算，未假设相互作用后的两个posterior独立。

二聚体均值鞅的实际Itô等距再给Lambda_q(t)<=min(5qt/4,1)/4；平方并保留展开余项便得到上面的非齐次界。原分量记录中的对应仍用一次g/fullT0、相同输出密度p^-3，以及ZZ、ZY、YZ、YY完整有符号和。

## 4. 为什么不能只控制自身初值

每个固定t>0，Lambda_(2/3)(t)>0，且有限自旋/Gaussian支配收敛给出

\[
\epsilon^2\frac{\mathcal E_F(t)}{\mathcal E_F(0)}
 \longrightarrow64\Lambda_{2/3}(t)^2>0.
\]

固定正有限区间积分有同样正极限。因此对整个epsilon族，不存在仅以四异标签自身初始能量作齐次上界的统一常数。这个结论针对实际量，不仅是某条充分费用测试失败。

但完整T0趋56/3，正时间四异标签能量按epsilon²趋零。它并没有造成完整归一能量发散，不是一般actual M1的反例，更不是原临界三维非Gaussian共形极限的反例。有限个独立块可精确相加；额外连接边或一般临界图不在证明内。

## 5. 证据链与原字节

- [完整主稿](../work/four-distinct-tensor-weak-bridge-transfer.md)：FBT1–29和全部未编号证明。
- [作者冻结](../work/four-distinct-tensor-weak-bridge-transfer-author-freeze.json)、[来源身份](../work/four-distinct-tensor-weak-bridge-transfer-author-inputs.json)。
- [唯一完整独审](../work/four-distinct-tensor-weak-bridge-transfer-full-review.md)、[审查交付](../work/four-distinct-tensor-weak-bridge-transfer-review-delivery.json)。
- [实际作者接收](../work/four-distinct-tensor-weak-bridge-transfer-author-acceptance.md)、[root有限范围采用](../input/four-distinct-tensor-weak-bridge-transfer-root-adoption.md)、[实际闭合记录](../input/batch45-fbt-actual-closure.json)。

唯一作者source_split_review；正式冻结后指定repeated_sector_bounds为唯一完整非作者非盲审者。既有交叉角色明示，0形成贡献、0必改、0修补；实际作者完整读后接收。root九件实际全读1360LF并作范围采用，新增0票。旧RP、SCT、ROT、TCI各自保留来源信用，没有从审者读表继承root阅读。该链共1票。

## 6. 未闭合计算、公开导航和下一步

[FSE动力学检查点](../work/full-source-observation-energy-checkpoint.md)保留完整源交叉，却仍留下终端三阶量和有符号收缩，不能从低阶能量直接推出原T0尺度四阶界。它按0新支付、0审票归档。

[本轮范围记录](../input/batch45-route-and-navigation-intake.md)区分10份完整公开报告805LF和未读的证明链。[固定1278e930导航](../input/batch45-navigation-1278e930.json)核得14个unit元数据、本unit树未变；其余13unit均只读。公开报告提出的条件质量、窗口计算与观测边际边界不自动成为本unit已采用定理。

下一批单顶点分离的有限图候选OSQ与原native补全的限定路线候选NCC正在各自完整审查；本批不把形成中审票或未来接收计入成果。关键仍是一般原临界模型的四异标签/完整符号预算或同记录native核估计，以及能保留统一正第四振幅的实际下界。

## 7. 发布边界

[来源及逐路径原字节映射](../input/source-45.json)记录所有采用、保护、导航与零增量对象的准确状态。[第44批实际回执](../input/batch44-publication-receipt.json)与[当批论坛回执](../input/forum-batch44-sct-receipt.json)记录已发生事实。当前报告的实际发布以随后远端GET核验为准，不预签成功。

本批只写本unit；所有旧非README文件原字节保持，README旧批次历史原字节保留。GitHub plugin当前访问正常，未发现可调用cache-clear接口，未声称清缓存。按最新实际父提交保留并发成果并用expected_sha非force更新。数学全人工，代码仅自写uv文本/JSON/路径/身份管理。
