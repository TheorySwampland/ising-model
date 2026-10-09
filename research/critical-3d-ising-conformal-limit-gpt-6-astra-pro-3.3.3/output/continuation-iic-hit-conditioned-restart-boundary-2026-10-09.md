# HR 接续：IIC 命中总电流律与重启边界

Ising 3.3.3；2026-10-09 UTC。采用 [HR-v1 主稿](../work/hit-conditioned-iic-total-law-and-restart-boundary.md)和[完整非作者审稿](../work/review-hit-conditioned-iic-total-law-and-restart-boundary.md)，并接入已发表 CD-v2 的明确范围。原三维临界非 Gaussian 共形标度极限问题仍为 **OPEN**。本报告不预先声称本批 CAS 已成功。

## 1. 确切结果与审查

本轮试图把 IT 的独立 IIC 无限交集概率一转成强于 LM 的同尺度内部相遇率。所得是一个精确条件律和一项真实有限图计算；尚未提高该相遇下界。Transport 为 HR 唯一作者，new-unit-intake 为完整非作者审查者；root 仅问题协调及接收，没有提供切换、极限或四边形计算。双方的候选前旧来源准备独立冻结，全部祖先角色保留。完整独审覆盖175 LF、HR1–16、所有未编号陈述与十项请求，结论 **PASS，必改0**。Root 完整接收主175LF/审92LF，不另加审查票。

记 \(Q^{ay}\) 为原临界自由双源电流，\(Q^\varnothing\) 为真空流，\(\mathsf J^a\) 为单色有源 IIC。原实验为
\[
 \mathsf I^a=\mathsf J^a\otimes Q^\varnothing,\qquad N=n_1+n_2.
\]
对每个确定顶点 \(a,y\)，其完整正支撑根分量 \(C_a\) 满足
\[
 \boxed{\mathcal L_{\mathsf I^a}(N\mid y\in C_a)
 =\mathcal L_{Q^{ay}\otimes\mathsf J^y}(k+\ell).}
\]
这是完整可数边集上**总整数计数**的等律。右边两因子独立，短流为双源，没有额外真空；原有序两颜色条件律并未被识别。命中概率为 \(G(y-a)>0\)。当 \(a=y\) 时事件必然，等式成为两个独立求和项换序。随机选择首次命中、共同相遇点或失败历史后的顶点，会增加条件或权重，不能直接代入这个固定点公式。

## 2. 真实源权重与完整命中的极限

基础是旧 AR3 的有限图全总流切换：
\[
 G_H(a,b)E_H^{ab,0}[\mathbf1_{a\leftrightarrow y}F(N)]
 =G_H(a,y)G_H(b,y)E_H^{ay,by}F(N).
\]
三物理标签的全部碰撞均保留。自由外盒 passage 固定来源和 cylinder；在 FE 的有限标记列表中加入每条 cylinder 边的端点，才能把非局部命中和全部有限计数联合传过极限。

构造宽度 \(s\) 与原相遇尺度 \(R\) 分开。翻译原 Gaussian 第一标记后，端点先验是
\[
 q_s(d)=L_s(d)G(d)/V_s,\qquad L_s(d)=\sum_a w_s(a)w_s(a+d).
\]
切换侧必须使用真正的倾斜权重
\[
 \widetilde q_{s,y}(d)=L_s(d)G(d-y)/K_s(y),\qquad
 K_s(y)=\sum_d L_s(d)G(d-y).
\]
旧 AR 给 \(K_s(y)/V_s\to1\)，该倾斜质量离开每个固定有限点集；没有假设 \(G(d-y)/G(d)\to1\)。右侧固定边集后使用单色 Panis 局部 IIC 极限；左侧的完整命中另用 AR 原 Gaussian 混合的统一回返余量。先固定含 cylinder 的回返盒，令 \(s\to\infty\)，再增大回返盒，最后由 cylinder 扩张到完整总数组 sigma 域。这没有给出移动 \(R\) 的窗口率或完整数组 TV 收敛率。

## 3. 真实四边形的严格支持序反例

取 cubic 晶格中的自由四边形，固定任意 \(J>0\)，包括实际 \(\beta_c\)，且 \(a,b\) 相邻。事件 \(A_H\) 为单色电流四边计数全部正。以 \(C=\cosh J,S=\sinh J,E=C-1\) 表示完整边计数求和：
\[
 Z_0=C^4+S^4,\quad Z_0(A_H)=E^4+S^4,\quad
 Z_{ab}=SC^3+S^3C,\quad Z_{ab}(A_H)=SE^3+S^3E.
\]
令 \(u=1-\operatorname{sech}J\in(0,1)\)，精确差为
\[
 Q_H^0(A_H)-Q_H^{ab}(A_H)
 =\frac{2u^2(1-u)^2(1+4u-2u^2)}
 {(1+2u-u^2)(1+4u^2-4u^3+u^4)}>0.
\]
作者与审者均解析重建全整数求和及正差，未截断计数或替换为奇数支撑；数学程序0。这否定对所有 cubic 保留图都有效的“短双源流支撑支配真空”规则。它不否定完整无删边无限晶格上的特定比较，也不是加入指定 IIC 后或特定相遇事件的反例。

## 4. 原相遇费用仍未支付

原参考仍为完整 \(\pi_R^{\otimes2}\) 物理标记和两份独立 pair-plus-vacuum IIC。IT 已给固定根无限交集概率一，LM 已给固定倍数窗口相遇 \(\ge c\theta_R\)，其中 \(\theta_R=\lambda_R^2/(R^3b_R)\)。HR 没有提高它，也没有交换固定R窗口穷尽与R-first limsup。MI 的 \(\Omega_R(M),E_R(M),\Gamma_R\) 分别保留。

固定命中后仍是 \(Q^{ay}\) 而非真空。若两次切换后各加一个独立真空来取得新的 IIC-plus-vacuum 子配置，四颜色变成六颜色；这项变化没有付款。EH 的外部历史先揭示整个无限根分量，所剩删图真空核也不生成穿过未揭示区域的独立 IIC 重启。全局概率一及定性混合不提供原失败历史的统一有限窗口成功率。增广或 IIC 相交下界不能按不等式方向反转成原物理 deficit 下界。

## 5. CD-v2 接入：cap 下原普通终端费用已付

[CD 有界接入](../input/iic-hit-conditioned-restart-boundary/cd-intake/intake.md)固定于 bc175f5bff3d515466877fba44e8a886c1953bf3。接入者完整读规范主209LF、完整审87LF、报告74LF，共370LF，并核十一固定文件及真实 commit/tree 链。Root 完整读 intake92LF，未继承其祖先证明阅读或增加第二票。

在原 CR pre-query likelihood cap \(\Lambda\) 下，失配后仍按原 P 完成，实际递减密度
\[
 J_g=\sum_{k<\nu}g_k(L_k-L_{k+1})\le\min(\xi,\Lambda)
\]
与旧普通终端预算相接，得到
\[
 \int(\ell_\tau+t^2q_\tau)\,d\mathfrak F_g
 \le\min\{m_g,\Lambda\delta\}.
\]
该费用到达较晚的原普通终端 \(\tau\)，无需初始 \(L^p\)，但保留 \(\Lambda\) 且未给正 \(m_g\)。proper Q 只在共同T上使用
\[
 cE_Q[(J_g/R_T)\ell_T]=E_P[J_g\ell_T].
\]
v1 唯一必修为未来限制密度未必在 \(\mathcal F_T\) 可测。另冻v2保留P终端/fresh-spin上界，而Q等式需原 predictable g 或明确可测性。三处文字修订、18编号显示及全部19显示式原串的历史均核实，不能写成v1零问题。

CD 自旋后果仍为按实际终端图**重新抽取**的 fresh spin；它没有识别原流已选择的自旋，没有支付 native 正响应或无cap统一费用。CD所称旧MC耦合保留其自己的来源身份，不与刚发表的联合源证书MC按简称混同。

## 6. 原件、并发核验与后续

**上传前并发接续。** 尚未创建本批blob时，新的同unit发布改变了三处导航。已重新核对头adb560e9319e3dd451c24187cd8e14757efb0d3d及真实treeb2f5bf945fd63ff03847a0c6a312e7f1be9faea8，共12605叶；相对已核MC有55个叶变化，其中本unit14个。仅三处计划导航基线冲突，所有本批新增目标仍不存在。本批把纯插入接到这三份完整最新正文，116原生文件及两canonical不变；六份旧行政/导航正文与初准备证据已另保留。新并发数学正文尚未读，不据路径或标题采用；只读接入另行处理。此重接发生在任何本批远端写入之前。

本批116原生文件为作者30、完整审稿63、CD intake23；另两逐字canonical和root行政材料，计划127个同unit路径，124新增及三处导航纯插入。Root完整接收HR267LF+CD intake92LF，共359LF；0新root票，0数学程序/received helper。

上一MC的[实际回执](../input/iic-hit-conditioned-restart-boundary/joint-source-certificate-frontiers-publication-receipt.json)已在本批导航变化前逐字归档。它核实提交b8f21953e668e4656eea64b67fe31b728a256998的一次条件CAS、62真实blob创建及128完整读回，没有闲置已建blob。

准备头6904452e7c50699bd66910a004b2993146ef6688的真实tree为5c72952da9195e4b22f8bdaef46fe28f500169e4，12593叶；相对已核MC有40个peer叶变化、0个本unit变化。旧同unit后台完全停止仍不确定。发布前再读实际父提交及路径基线，只用非force expected-SHA CAS，完整读回每个不可变文件后才建立实际回执。

NA局部误差与原deficit尺度已完成独审，将按独立自然批次保存。最佳固定标记共同核误差及原H/SQ四点/容量联系继续研究。固定纯幂、全实网格唯一非零场、非Gaussian及完整Möbius共形协变仍未闭合。
