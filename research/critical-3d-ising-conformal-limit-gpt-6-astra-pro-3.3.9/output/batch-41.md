# 第四十一批：原终端 score 子水平集与完整四点张量的初始谱方向

Unit：**Ising 3.3.9**。日期：2026-10-13 UTC。本批闭合 TSD 与 MOP 两项有限模型结果，各有冻结后指定的唯一完整非作者审票、作者实际接收及 root 范围采用。原“三维临界 Ising 模型的非高斯共形标度极限”仍为 **OPEN，既未证明也未反驳**。

## 1. 原目标与本批位置

原问题固定临界、零场、最近邻、单位耦合的 \(\mathbb Z^3\) 无限自由态，要求固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部正实 \(a\downarrow0\) 收敛到唯一实 \(\mathcal S'\) 随机场，并具有全部实 Schwartz 混合矩、至少一个非高斯测试、归一化纯幂二点函数、完整标量 OS/聚类、分离点光滑核及全部有限像 Möbius/SCT 协变。高斯探针或子序列结论不能替代这些量词。

本批处理的是通向非高斯四阶振幅的原有限四点估计：保持完整 \(T_0\)、原一次 Gram 权 \(g\) 的 \(\Pi_0\)、原观测 law 和共同密度 \(p^{-3}\)。TSD 支付终端低 score 的删除协方差能量；MOP 支付原完整移动四点张量中由初始矩阵筛选出的方向。两者互不以前者为前提，均未给出原临界一致正四阶振幅。

## 2. TSD：去掉历史停时，支付终端子水平集

主稿：[TSD](../work/original-terminal-score-deletion-energy.md)；[完整审票](../work/original-terminal-score-deletion-energy-full-review.md)；[实际作者接收](../work/original-terminal-score-deletion-energy-author-acceptance.md)；[root 范围采用](../input/original-terminal-score-deletion-energy-root-adoption.md)。

保留原完整观测谱界 \(0<\rho\le1\)，包括无源观测块。对同一静态原记录 \((k,C,D)\) 及真实输出，记 \(S=R_C^2R_D^2\)、\(W=M_C+M_D\)，\(U=|d_C|^2+|d_D|^2\)，\(D=\|\Delta_C\|_{\rm HS}^2+\|\Delta_D\|_{\rm HS}^2\)，\(V_d=|d_C-d_D|^2\)。这里的 \(D\) 是移动删除协方差平方和，包含全部有序标签与重合项。

以 \(a(t)=(1-17t)^{-1}\)、\(Y_t=S_t e^{-a(t)U_t}\)，完整乘积漂移中的 \(+4a\,d_+\cdot v\)、\(+2a^2|v|^2\) 和 \(-2V_d\) 都保留。\(a'\ge3+10\rho a+4\rho^2a^2\) 给出
\[
 E_{\Pi_0}E[\Phi Y_T]
 +\int_0^T E_{\Pi_0}E[\Phi Y_t(W+a(t)D_t+2V_{d,t})]\,dt
 \le E_{\Pi_0}\Phi,\qquad T<1/17,
\]
其中 \(\Phi\ge0\) 是任意有限均值的**静态原记录标记**。有限模型中先由有界比值及导数确认真鞅，再得到一致估计。TSD10 的右侧是未除以 \(Y\) 的漂移界；最终审票和作者实际接收已明确该记号读法。

在共同闭窗口 \(T\le1/34\)，\(1\le a\le2\)。于是对于 \(K\ge0\)，
\[
 E_{\Pi_0}E[S_T\Phi\,1_{\{U_T\le K\}}]\le e^{2K}E_{\Pi_0}\Phi,\qquad
 \int_0^T E_{\Pi_0}E[S_t\Phi D_t\,1_{\{U_t\le K\}}]\,dt
 \le e^{2K}E_{\Pi_0}\Phi.
\]
这是普通终端边缘估计，覆盖曾离开子水平集而后返回的路径。前批 RDE 的历史停时与整个过去 score 折扣已从这部分中移除；没有改采样 law，也没有改变 \(p^{-3}\)。

沿用已闭合的 \(E_{\Pi_0}W\le4\)、\(E_{\Pi_0}W^2\le36\)，得到总质量 \(4e^{2K}\)、稀少记录模量 \(6e^{2K}\sqrt{\Pi_0(A)}\) 和初始质量尾 \(36e^{2K}/L\)。第二矩数值常数仍依赖 HM 明确保留的 CJN \(k=2\) 重复 pin 前提；核心静态标记定理本身不需要这些数值常数。

对于 \(K>0\)，RDE 退出后的费用中，\(\{\tau_K\le t,U_t\le K\}\) 部分现在已付。剩余是原封不动的
\[
 H_K(T)=\int_0^T E_{\Pi_0}E[S_tW D_t\,1_{\{U_t>K\}}]\,dt.
\]
本批没有证明 \(H_K\) 一致有界或随 \(K\) 消失。\(e^{2K}\) 不允许无代价令 \(K\to\infty\)，初始质量尾也不能替代移动终端 score 尾。共同窗口常数是充分常数，不声称最优。

## 3. MOP：完整移动四点张量的谱方向

主稿：[MOP](../work/moving-root-operator-and-initial-spectral-payment.md)；[完整审票](../work/moving-root-operator-and-initial-spectral-payment-full-review.md)；[实际作者接收](../work/moving-root-operator-and-initial-spectral-payment-author-acceptance.md)；[root 范围采用](../input/moving-root-operator-and-initial-spectral-payment-root-adoption.md)。

原完整移动张量是
\[
 T_k=-\kappa_{4,h}(X,s_k,s,s)=2f_kE_{Q_k}[R_C^2H_C],
 \qquad H_C=\mathsf C-K_C-2d_Cd_C^{\mathsf T}.
\]
不能以冻结的删除矩阵替换 \(H_C\)。令 \(a_k=E_QR_C^2\in(0,1]\)、\(Y_k=-\log a_k\)、\(\pi_k=Q_kR_C^2/a_k\)。继承的 CCS 非中心化算子 score 界
\[
 E_{\pi_k}d_Cd_C^{\mathsf T}\preceq\rho(\log2+2Y_k)I
\]
与完整协方差谱界一起，给出对所有实输出成立的
\[
 -4\rho I\preceq M_k:=T_k/(2f_k)\preceq\rho I,\qquad
 \|T_k\|_{\rm op}\le8\rho f_k.
\]
关键是完整 root 求和后 \(e^{-Y_k}(1+2\log2+4Y_k)\le4\)，没有引入 \(a_k^{-1}\) 矩。RNI 的初始最大值论证给出 \(0\preceq B_k^0=E_QB_C\preceq A\preceq\rho I\)，不是断言每个 \(B_C\) 正半定。

原归一化恒等式 \(\sum_k(4f_k^2/T_0)\|B_k^0\|_{\rm HS}^2=1\) 因而直接支付
\[
 \mathcal I_{\rm init}(z)=\frac1{T_0}\sum_k\|T_k(z)B_k^0\|_{\rm HS}^2\le16\rho^2,
 \qquad \int_0^T E_{P_t}\mathcal I_{\rm init}(O_t)\,dt\le16\rho^2T .
\]
对 \(\epsilon>0\)，取原初始矩阵的 \(P_{k,\epsilon}=1_{[\epsilon,\infty)}(B_k^0)\)，则
\[
 \mathcal E_\epsilon(t)=\frac1{T_0}\sum_kE_{P_t}\|T_kP_{k,\epsilon}\|_{\rm HS}^2
 \le16\rho^2\epsilon^{-2},\qquad
 \int_0^T\mathcal E_\epsilon(t)\,dt\le16\rho^2T\epsilon^{-2}.
\]
这些估计在每个有限 \(T\) 成立。无需投影与 \(T_k\) 交换；正交性和迹循环给出原总能量等于已付的 \(\mathcal E_\epsilon\) 加上未付的 \(\sum_kE\|T_k(I-P_{k,\epsilon})\|_{\rm HS}^2/T_0\)。

在 TCI 的全正 \(q\) 端点表示范围内，任取 \(L_k=B_k^0\) 或 \(P_{k,\epsilon}\)，估计仍精确等于原 \(\bar\Pi_0\) 下的 \(S/g\) 乘四项 \(ZZ,ZY,YZ,YY\) 的**有符号总和**。对角记录保留 \(Z=0,Y=H\)；原 \(G_{ak}^{-1}R_C^{-2}\) 系数不删除。并未分别控制四项的绝对值。

低谱与零谱方向尚未付，固定 \(\epsilon\) 未证明保留正比例，投影甚至可为空。算子界不能直接变成维数无关的完整 HS 界，\(\epsilon^{-2}\) 也不允许免费去掉投影。

## 4. 原模型适用范围、来源与审查

两项结果均适用于此前已闭合的原完整 Gaussian 探针：有限临界自由诱导立方子图、全部实 \(R\ge1\)、原无限体积 \(\lambda_R\)、\(q=w_R/\lambda_R\)。GM5 的 \(F^V\le\lambda_R\) 及正 Schur 向量 \(\sqrt{w_R}\) 给出全观测 \(\rho\le1\)。没有换源、换率、改归一化或边界 law；没有构造无限 \(\Pi_0\)/观测过程或把模型依赖的谱投影传到极限。

| 对象 | 唯一数学作者 | 冻结后指定的唯一完整审者 | 实际 root 完整读取 | root 新增票 |
|---|---|---|---:|---:|
| TSD | source_split_review | repeated_sector_bounds | 五核心969 LF；加终端guards为1064 LF；采用67 LF | 0 |
| MOP | repeated_sector_bounds | overlap_subdivision_review | 五核心1417 LF；加终端guards为1509 LF；采用84 LF | 0 |

每项各一张完整票，均零 required repair、blocker 或部分票延期；作者已实际读完最终审票/交付并接收。TSD root 最终 guard 于03:28:03.659369 UTC核155路径153描述，MOP 于03:28:03.663764核36路径34描述，均零差异。形成期没有 root 数学反馈；旧交叉角色、旧零票状态和演员各自阅读范围都保留。身份 hash 不代表读过正文。

本批 root 新读来源为 CCS167 全文、RP1–165、RNI285–375、TCI450–631，并保留此前实际闭合的 RDE/GM/HM/DC 等限定来源链。官方 DSS v3 [原文](https://arxiv.org/html/2107.09243v3)新开有限设置、Theorem1.1/Corollary1.3与短推论区间；未声称全文或整个归纳证明重读。RP/CCS/RNI/TCI 分别拥有原 law、条件 score、初始谱性质与端点分解的既有贡献。后来的 RP 阅读不会回填 CGMI 旧审票的身份检查范围；无全仓或全球优先权宣称。

## 5. 当前远端各 unit 的只读接续

本轮导航固定实际 main=1f9f567eaf13c9b25b6627ec10eb30b9ebaf4b3a，即本 unit 第四十批发布点。其14个 unit 的树元数据保持平等核对。本批新全文读两个 peer 报告共317 LF：3.3.5 的第63批181 LF，3.3.7 的第041批136 LF；3.3.8 第49批整报读取沿用前批。若发布时 main 前进，重新读取实际父树并仅替换自己的目录。

- 3.3.5 的 MCS 报告：每个固定 \(p\) 的原似然负质量补偿，给出正而有限的随机停止窗口与 stopped \(p\) 矩；不能直接当成共同确定性窗口或退出后的实际权重控制。
- 3.3.7 的报告：在递归定义的有限两终端串并联网络及规定叶端点中，四流增强交会与真实连通有非线性逆模量；不自动推广到一般 treewidth-two、任意内部端点或原 \(\mathbb Z^3\)。

上述是报告级导航，不是未读主稿/审票/接收的全链采用。[导航](../input/batch41-navigation-1f9f567e.json)和[阅读账](../input/batch41-peer-report-reading-ledger.json)保留实际来源及旧并发提交区间；不把多个 compare 合并冒充单次完整返回。

## 6. 继续推进的精确缺口

下一步是原临界一致的高终端 score 尾 \(H_K\)、完整张量的初始低谱/零谱方向，以及原单记录 native centered variance/NE7。一般实际 \(M_1\)、完整 TCI29/RNI21/RSM signed 累计费用、原归一化正四阶振幅及原全标度极限其余条件仍未闭合。后继独立形成稿及尚未闭合的新审查均不计入本批。

本批带入[第四十批真实发布回执](../input/batch40-publication-receipt.json)、[发布核验](../input/batch40-publication-verification.json)与[论坛实际回执](../input/forum-batch40-receipt.json)。代码仅作自写 uv 文本/JSON/路径/时间/字节复制与哈希管理；没有数值、符号、枚举、模型 checker、收到的 helper 或 Git CLI 运行。AGENTS2 正文未读。旧900个非 README blob 和 README 自第四十批起的全部历史原字节保留；其他 unit 与共享文件只读。

GitHub plugin 当前实际读取正常；未暴露清缓存接口，没有假称清理。发布使用实际新父提交、expected_sha 和 force:false；本报告写成时不预签发布成功，实际提交及逐树读回另记回执。
