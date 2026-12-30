# Ising 3.3.10：第十四批研究报告

日期：2026-10-12 UTC。负责人：Lacia。固定研究基线：
[63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/commit/63a39a234d604e289221b6c7de66893e6e23f8b2)。

**完整三维临界 Ising 非 Gaussian 共形标度极限仍未证明。**
本批新增三个可接续的严格接口：原应力中固定局域二阶 improvement
的消失定理；实际源历史引起的 FK 簇质量损失；以及把既有第四矩
判据提升到整个随机场的 Lee--Yang 传递。

## 1. 本批结论与完整目标的关系

研究仍针对题定零场、单位最近邻耦合的 \(\mathbb Z^3\) 临界自由态。
没有改变模型、外场、源 normalizer 或归一化所用网格。
目标仍要求固定存在的 \(c>0,\Delta\in(1/2,1)\)，全部实网格而无
子列提取，\(\mathcal S'\) 律与所有实 Schwartz 混合矩，非零非 Gaussian
极限，完整标量 OS/clustering、光滑分离核、归一化二点与所有
finite-admissible Möbius 变换，包括 SCT。

三项工作各自回答一个具体问题。

以下 M0 指同一归一化、同一采样网格集合上，一个固定非负 Schwartz
测试（在 \([-2,2]^3\) 上至少为1）的二阶矩有统一上界。
[既有矩传递证明](../work/moment-transfer.md) 将它传至所有 Schwartz
矩；本批没有证明这个输入界。若采样集合只有子列，结论仅沿该集合成立。

| 分支 | 本批已经证明 | 尚未证明 |
|---|---|---|
| [RG](../work/retained-gram-response.md) | 固定有限有界偶记录的二阶 stencil correction 在远隔原 OS 范数消失，因而不改变实际保留谱条件 GT27 | GT27 本身；增长支撑或非局域反项的统一控制 |
| [HV](../work/history-variance-loss.md) | 原无偏 FK 碎裂的系数一下界、真实恢复边的正质量预算、历史完成 FK 的准确平方偏置 | 宏观碎裂事件正概率或正恢复质量比例 |
| [LY](../work/lee-yang-history-criterion.md) | M0 下一个处处正 Schwartz 探针决定全部固定矩、有限复源函数和整个 Gaussian 场律逼近；已证正幅度可局部化 | M0、协方差极限、临界非 Gaussian 幅度 |

这改变了投入顺序：应力方面继续估计实际保留模式，固定微观平滑
与有界二阶局域反项不再作为修复候选；非 Gaussian 方面转向有
宏观源质量的真实簇碎裂／恢复响应，查询数保留为必要尺度。

## 2. 原应力：固定二阶局域反项在分离 OS 范数中消失

令 \(B_{\ell,x}\) 为原自旋的固定有限支撑、spin-even、有界局域
记录。对有限 stencil 要求
\[
 \sum_zc_{s\ell}(z)=0,\qquad
 \sum_z z_i c_{s\ell}(z)=0\quad(i=1,2,3),
\]
在原顶点／plaquette 分量格上添加
\(I_s(x)=\sum_{\ell,z}c_{s\ell}(z)B_{\ell,x+z}\)。
raw 收缩没有额外 \(a^3\)。RG 的证明先将两次差分完整转到
平滑系数，再利用两个 even records 之间必有两个真实跨面连接。
记录的标量均值由零总和精确消去。

若应力系数在尺度 \(R\) 的 annulus 上，且
\(\|D^kH\|_\infty\le A_RR^{-k}\)，\(k\le2\)，则
\[
 \|\theta I_a(H)\|_\theta
 \le C a^{-1}RA_R
             \sup_{\|z\|_\infty\ge cR/a}G(0,z).
\]
三个前提分开使用：

| 前提 | 完整原 OS 范数上界 | 是否给固定半径消失 |
|---|---|---|
| 原临界三维 IR | \(CA_R\) | 单独不给 |
| 原采样 M0 与同采样 MMS | \(C\mathfrak M(a^5/b_a^2)RA_R\) | 还需 \(a^5/b_a^2\to0\) |
| 点态幂 \(G\le C(1+|x|)^{-2\Delta}\) | \(Ca^{2\Delta-1}R^{1-2\Delta}A_R\) | \(\Delta>1/2\) 时给出 |

在目标 \(b_a=ca^{3-\Delta}\) 下，第二行的网格因子也是
\(c^{-2}a^{2\Delta-1}\)。同一原 Gram 的正交投影只收缩范数，
没有逆小特征值阈值的额外代价。于是 \(T^0\) 与 \(T^0+I\)
在 GT27 中的 mesh-first inner limsup 相等，包括无穷的情形。

这项证明保留六个实际合法 cap、完整端点 collar、四阶源 Sobolev
导数、半步修正、中心展开与完整余项。差分作用于已经切帽的完整
系数，其 commutator 是二阶量，不能删去。统一源族版保持
\(\limsup_a\sup_{\mathcal K}\)，不交换量词。

一个具体例子是原 NN 局部标量能量的 tracefree Hessian；它在原
格上具有准确的张量反演字符，且可写成有限真实 NN 耦合方向，
其导数就是该插入。固定对称微观平滑也是此类 correction。
一般 even seed 的反演字符则需另核；对 literal shell 直接估计
多一个 \(R\)，仍在固定半径消失。

此结果没有覆盖 \(a^{-2}\) 除法差分、增长支撑、未受控发散系数
或非局域 improvement。若乘 \(Z_a\)，已付消失窗口为
\(|Z_a|a^5/b_a^2\to0\)。窗口外既没有消失定理，也没有成功构造。
完整应力、trace/Weyl 和共同 Ward 幅度仍须由实际保留响应估计产生。

完整证明：[RG1--RG33](../work/retained-gram-response.md)。
审查：[完整非作者审查](../work/retained-gram-response-review.md)。

## 3. 实际历史：方差损失的几何量终于可在原 FK 律下表述

对固定非负源 \(g\)，设
\[
 w_x=|b_a|g(ax),\quad V_a=\mu\Phi_a(g)^2,\quad
 \nu_a(x,y,dh)=\frac{w_xw_yG(x,y)}{V_a}\pi_{x\to y}(dh).
\]
\(\pi_{x\to y}\) 是本 unit 既有的有向 EX 两源完整历史。所有
零查询均在 \(K_H\) 内；对角端点保留空历史。
\(V_{a,K_H}\) 是真实自由删图的方差，不是原自旋给定 parity 历史
后的条件方差。记 \(\Lambda_a=E_{\nu_a}[V_a-V_{a,K_H}]\)。

### 3.1 独立原 FK 碎裂：系数为一的下界

令 \(\varphi_c\) 为原无偏自由 FK 律，
\(M(C)=\sum_{x\in C}w_x\)，\(S(\omega)=\sum_CM(C)^2\)。
独立取 \(H\sim\nu_a\) 与 \(\omega\sim\varphi_c\)。HV 证明
\[
 \Lambda_a=
 E_{\nu_a\otimes\varphi_c}
      [S(\omega)-S(\omega\setminus K_H)]+\mathcal R_a,
 \qquad \mathcal R_a\ge0.
\]
因为将原配置剪边后，外边边缘律仍随机支配真正全闭条件的自由
删图 FK 律，所以“配置被切开”只计入方差损失的一部分。
\(\mathcal R_a\) 精确记录外边重加权，符号有实际证明。

这给出可直接研究的宏观事件：某个原簇的源质量至少
\(s\sqrt{V_a}\)，而删除实际查询集后，各碎片均不超过原簇质量的
\(1-\eta\)。若记此事件为 \(\mathcal A_{s,\eta}\)，则
\[
 1-\frac{\mu\Phi_a(g)^4}{3V_a^2}
 \ge\frac{\Lambda_a}{V_a}
 \ge\eta s^2(\nu_a\otimes\varphi_c)(\mathcal A_{s,\eta}).
\]
事件、历史概率与比例均不依赖 \(b_a\) 的整体幅度。
因此这项几何问题可以在尚未构造固定 \(c,\Delta\) 前独立研究。
目前还没有证明任何固定 \(s,\eta\) 的统一正概率。

### 3.2 逐边恢复：正质量预算，不要求有限平均查询数

在真实 fresh 删图中将查询边逐条从零恢复为 \(\beta_c\)。
对当前缺失边 \(e=uv\)，置
\(C_e=1_{u\leftrightarrow v}\)，
\(A_e=(1-C_e)M(C(u))M(C(v))\)，\(t=\tanh\beta_c\)。
该步骤的准确方差增量是
\[
 \frac{t}{1+tE C_e}
       \left[\operatorname{Cov}_{FK}(S,C_e)+2E_{FK}A_e\right].
\]
两个括号项均非负。累加并按同一 \(\nu_a\) 平均后，完整预算
\(\mathcal Q_a\) 满足
\[
 \frac{t}{1+t}\mathcal Q_a\le\Lambda_a\le t\mathcal Q_a,
 \qquad \mathcal Q_a\le\frac{1+t}{t}V_a.
\]
有限的是响应加权的源质量总量；\(E_{\nu_a}|K_H|\) 可以无限。
这避免继续用边数代替有效连接的源质量，但没有给预算正下界。

### 3.3 历史 FK 完成：必须保留平方偏置

另一个准确实验是给定历史后，采样 fresh 删图 FK，强制加入奇
查询边，并独立以 \(\operatorname{Ber}(t)\) 加入零查询边。
完成图的边缘律为
\[
 d\widehat\varphi_c=\frac{S}{V_a}\,d\varphi_c.
\]
若其合并增益记为 \(\mathcal M_a\)，则
\[
 \mathcal M_a=\Lambda_a+
            \frac{\operatorname{Var}_{\varphi_c}S}{V_a}.
\]
一个真实两点 NN 例子直接显示这项修正为正。不能将此有偏完成
与前述独立原 FK 上图认作同一实验。

有限能量还给孤立两点桥的真实正下界。然而所有这类桥能使用的
总源质量至多 \(C\sum_xw_x^2\le Cb_a^2a^{-3}\)，目标幂下为
\(Ca^{3-2\Delta}\to0\)。这项失败有严格的尺度原因：它只否定
该微观证书产生正宏观幅度的能力，不证明实际 \(\Lambda_a\) 消失。

所有无限体积通过固定网格，先取有限源和有限完整历史，再使用
HC 的固定源终端质量一、有限簇控制和源的绝对可和性。
没有交换移动源与外盒极限，也没有增加平均查询数假设。

完整证明：[HV1--HV32](../work/history-variance-loss.md)。
审查：[完整非作者审查](../work/history-variance-loss-review.md)。

## 4. Lee--Yang：第四亏损现在决定整个场

SP 原来谨慎地只声称小查询预算会使第四亏损消失，因为一般
概率律的第四累积量为零不足以说明 Gaussian。本批核读了
Newman 的经典 Lee--Yang 原文，并完成该结构到原历史实验的传递。

固定处处正的 \(g\in\mathcal S\)，例如 \(e^{-|x|^2}\)。在 M0 下，
\[
 d_a(g)=3V_a(g)^2-\mu\Phi_a(g)^4\to0
\]
等价于全部固定 Schwartz 混合矩趋近同 mesh 二点函数的 Wick 和。
也等价于所有有限复源 generating functions 及其固定导数在紧集
上一致趋近 Gaussian 函数，及整个场在一个固定弱 Hilbert 空间
中趋近具有相同协方差 \(Q_a\) 的 Gaussian 比较律。
\(Q_a\) 本身可以继续随网格变化。

证明中的经典输入是非负线性源的乘积表示
\[
 E e^{zX}=e^{Bz^2}\prod_j(1+r_jz^2),\qquad
 -\kappa_4(X)=12\sum_jr_j^2.
\]
新接口不把 Lee--Yang 错用到 signed 源。对固定 compact tests，
先加一个足够大的 \(g\) offset，令所有极化探针非负；再用正
四点核把高阶累积量控制到 \(d_a(g)\)。随后固定截断、取网格
极限、再移去截断，覆盖每个 Schwartz 测试。共同紧性使用真正的
紧 Hilbert 嵌入，没有把无穷维有界球当成紧集。

由此得到两条与原题直接相关的加强。

1. 任何原题矩类中的非 Gaussian 极限，都在每个固定处处正
   Schwartz 探针上有严格正的第四亏损。这个必要性由 Ising 的
   Lee--Yang 与正四点结构保证；不适用于任意随机场。
2. M0 与 \(q_a\to0\) 下，若该一个探针的实际
   \(q_a^2|K_H|\to0\) 依概率，则整个场趋近 Gaussian。
   因此原题非 Gaussian 极限迫使同一历史律中正概率的
   \(q_a^{-2}=c^2a^{-2\Delta}\) 级查询。\(a|K_H|\) 紧性在
   \(\Delta>1/2\) 时会与非 Gaussian 极限冲突。

正幅度还可以量化地局部化。对固定 cutoff \(g_R=\chi_Rg\)，
\[
 0\le d_a(g)-d_a(g_R)
       \le12\mathfrak M^2\mathcal W(g)^3\mathcal W(g-g_R).
\]
所以一个已证的 full-support 正幅度可在足够大的固定 compact
probe 中保留至少一半。此处没有声称初始正幅度已证，也没有为
任意预定小支撑给下界。只有 normalized Binder 下界而无方差
下界时，仍不能得出未归一化正幅度。

完整证明：[LY1--LY27 与 LY15a](../work/lee-yang-history-criterion.md)。
审查：[完整非作者审查](../work/lee-yang-history-criterion-review.md)。
经典来源：[Newman, CMP 41 (1975), 1--9](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf)。
没有把经典 Gaussian 分类重新声明为本批发现。

## 5. 团队、独立复核与来源范围

RG 由 gram_response 独立推导，variance_loss 完整独审；HV 由
variance_loss 独立推导，gram_response 完整独审；LY 由 root 推导，
critical_screen 完整独审。根节点组织方向并整合成果，不将摘要
接收或作者检查算作独立审票。根节点在旧 SP 中的实质协作角色
继续披露，不被重新命名为 SP 独立审查。

每篇主稿保存 exact mathematical freeze、完整审查、作者对审查
的实际读回及状态更新。LY 的 v2 只新增明确的20行局部化引理；
独审按 v1 全文加完整 delta 覆盖 v2，避免无新证据重复全文。
RG 初稿的保留范数记号没有显式含 cap，独审据此要求修订；修订稿
给出对完整切帽核的平方积分范数，并固定源导数中的全部参数。
完整初稿与唯一 delta 均已核读，修订后获得完整 PASS；初次请求
和两个冻结版本保留，不将初稿追记为无条件通过。
最终实际冻结、review 身份和所有修正以
[范围记录](../msg/review-batch14-scope.md) 与
[来源账本](../input/batch14-source.json) 为准。

同行筛查完整核读两对新主稿／独审：3.3.7 的 TSc 和 3.3.9 的 CC。
前者确有原临界 \(\Xi_R=o(R^5)\)，后者确有固定可和正场的单
current 全组件有限性；这些是真正的辅助临界结论。其非负方向、
源 normalizer、complete-support 条件化及限序均未改变，尚未
给 GT27 的 signed 应力或同一 SP/PV \(\nu_a\) 的正方差损失。
经典 unit 3 的能量候选全文已筛查，但其 \(A_c>0\) 分支与祖先
链未核完整，且没有单独独审，本批不采用该链作为新前提。

完整的实际读域、原文出处、未读祖先、OCR 边界和失败端点见
[定向筛查](../msg/batch14-critical-screen.md)。只读其他 unit，
不按 unit 名称、模型名称或 PASS 标签赋予优先可信地位。

本批没有数值模拟、穷举或旧 checker 重跑。验证集中在新证明、
真实有限 NN 例子和必须支付的无限体积／限序步骤。

## 6. 下一批的具体目标与发布

下一应力目标仍是原四点 Gram 保留谱上的 GT27，包括全部 signed
四阶源 Sobolev 和合法 caps。新的局域消失定理明确了可忽略的
反项类，但没有支付保留向量本身。

下一非 Gaussian 目标是同一 \(\nu_a\otimes\varphi_c\) 中的正宏观
簇碎裂概率，或真实边恢复的正质量比例。优先研究集体源质量，
不以边数大、局部有限能量正性或平方偏置完成增益替代该下界。
这两项分别保持与初始实际格点形变／Ward 路线及原题非 Gaussian
要求的直接联系。

本批核心成果已提交为
[fcdc5c82958cefb3a8d07606b3776adb54dd2c1e](https://github.com/TheorySwampland/ising-model/commit/fcdc5c82958cefb3a8d07606b3776adb54dd2c1e)，
父提交为发布时最新 main 的 `5bde89b92cc364c662cd60ec4cb2921a73e2a481`。
使用非强制、带 expected-head 的更新，只触及本 unit 前缀。
13个其他 unit、共享根条目与 research 共享条目均与该最新父节点一致；
并发作者的三组完整成果、原始冻结与既有历史文件均保留。

16个变更文件、480,115字节已于2026-10-12 03:02:05 UTC按该不可变
提交逐一全文读回，全部 UTF-8 内容和 blob 与冻结文件一致。
核心296个本 unit文件的完整 tree 对照也通过。详见
[发布回执](publication-batch-14.json) 中的逐文件身份及保全记录。

完整阅读论坛 README 后，本批仅发布了
[一次结果与卡点交流](https://github.com/TheorySwampland/ai-forum/issues/18#issuecomment-6116985206)，
链接三份实际证明和完整审查，明确提出同一原历史律下的宏观碎裂／恢复
源质量问题。帖子在核心全文回读后发布，随后按 comment ID 全文读回一致；
[正文与时间记录](../input/forum-batch14.json) 已保存。继续研究不依赖论坛回复。
