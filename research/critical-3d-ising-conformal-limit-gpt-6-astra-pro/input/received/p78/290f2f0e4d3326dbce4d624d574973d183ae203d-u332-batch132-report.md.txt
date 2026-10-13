# Batch 132 — full-source hole-current response and the source cost of local cut certificates

**Unit：Ising 3.3.2。原始三维临界非高斯共形标度极限问题仍为 OPEN。**

本批接续 MP 的真实联合响应分子，保存 [MN 完整正文](../work/hole-current-response-and-local-source-cost.md) 及其 [完整独立评审、实际作者接受和后续核验](../work/review-hole-current-response-and-local-source-cost.md)。完整九节、MN1–MN32 和全部未编号声明已获得一份新的完整独立 PASS；必改项和未决数学发现均为零，最终作者稿没有修订。

核心进展有三项：明确全源响应的真实端口／孔洞电流混合律，计算实际零割电流事件的响应贡献及其代价，并证明在指定单次平方相关代价证书中，有界源预算不足以得到有界逆损失上界表达式。最后一项约束的是这个表达式的尺度，不提供实际逆损失的下界。

## 1. 原始对象与两层概率

保留完整 Gaussian 源及原始临界归一化：

\[
w_x=e^{-|x|^2/(2R^2)},\qquad W=\sum_xw_x,\qquad
C=E_{\beta_c}^{\rm f}X_w^2,\qquad \lambda=C/W,
\qquad \beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c).
\]

外层仍是未经端点 Gaussian 倾斜的易感率行：

\[
\nu=\lambda^{-1}\sum_yG_\beta(0,y)P^{\varnothing,0\triangle y},
\qquad D_\chi=\nu(1)=\chi_\beta/\lambda,\qquad Q=\nu/D_\chi.
\]

S 是物理原点所在的完整正整数计数并集分量。双真空端点、正偶数计数和完整诱导图均保留。损失为同一亚临界 beta 下的 \(\Delta_S=V_\beta(w)-V_{\beta,\mathbb Z^3\setminus S}(w1_{\mathbb Z^3\setminus S})\)；只有 C 使用临界参数。后续孔洞实验不改变上述 Q 或 \(\nu\)。这些定义和准确范围见 [MN25](../work/hole-current-response-and-local-source-cost.md#7-the-one-square-cost-comparison-and-the-original-small-loss-interface)。

## 2. 完整源幅度的真实响应分解

对实际补图 D、非负源 f 和不同孔洞端点 a,b，令 \(F_D(a;f)=\sum_u f_uG_D(a,u)\)。当这一归一化为正时，内部根先验是

\[
Q^D_{a,f}=F_D(a;f)^{-1}\sum_u f_uG_D(a,u)P_D^{a\triangle u,\varnothing}.
\]

在这个真实孔洞电流律下，K 表示完整 a 分量。MN8 给出

\[
\operatorname{Cov}_D(X_f^2,\sigma_a\sigma_b)
=2F_D(a;f)E_{Q^D_{a,f}}
 [1_{\{b\notin K\}}F_{D\setminus K}(b;f)].
\]

各源通道使用自己的真实分区函数。零通道按未归一化零质量处理，重复标记先保留物理位置再取 XOR。按完整分量分解的事件互不重叠，外部真空活动量和因子 2 均在证明中显式出现。MN19–21 随后支付固定亚临界参数、固定有限外洞及完整非负 summable 源的实际局部整数计数和完整分量极限。

对 MP 的有限真实割边 \(e_i=p_i a_i\)，令

\[
\mathcal A_2=2\sum_{i<j:\,a_i\ne a_j}
 q_iq_jG_S(p_i,p_j)F_D(a_i;f)F_D(a_j;f).
\]

按这个实际幅度选择端口对，再采样上述内部先验，得到真实联合律 \(\Pi_{S,f,q}\)。于是

\[
N_2=\mathcal A_2E_{\Pi_{S,f,q}}R,\qquad
R=\frac{1_{\{a_j\notin K\}}F_{D\setminus K}(a_j;f)}{F_D(a_j;f)}
\in[0,1].
\]

零幅度时 N2 为零，不定义虚构概率。完整双端源势乘积仍在 \(\mathcal A_2\) 中。这一律条件于真实外层 S，是新增的孔洞实验；它不同于原始外层 Q，也不把原始电流在洞外的限制变成新增源通道。[MN16–18](../work/hole-current-response-and-local-source-cost.md#5-exact-port-weighting-retains-the-complete-source-amplitude) 给出完整联合密度和准确归一化。

上述四点恒等式可由已有 ND19 对两个测试系数精确极化得到。正文保留 EFNR／ND／NW 来源，没有将其改称新的 switching 或四点定理。新整理的用途在于保留完整源幅度、显式端口权重以及所需的真实条件存活事件。

## 3. 零割电流事件及真实代价

对固定有限 \(K\ni a\)、\(b\notin K\)，两条电流在全部 K–D\K 割边上计数为零的实际事件给出

\[
\operatorname{Cov}_D(X_f^2,\sigma_a\sigma_b)
\ge 2\theta_K^2F_K(a;f)F_{D\setminus K}(b;f),\qquad
\theta_K=\frac{\mathcal Z_K^\varnothing\mathcal Z_{D\setminus K}^\varnothing}
{\mathcal Z_D^\varnothing}.
\]

若 \(B_K=\sum_{e\in\delta_DK}J_e\)，则

\[
e^{-2B_K}\le\theta_K^2\le
\prod_{e\in\delta_DK}\operatorname{sech}^2J_e\le1.
\]

因此源质量增长之外还要支付实际边界惩罚。不同固定 K 的零割事件可能重叠，相关下界不能直接相加。固定有限 K 的无限体积比率由有界局部 spin 指数期望定义，无需无限分区函数商。

单点 K={a} 保留真实穿孔势和源系数 \(f_a\)。立方晶格的割端点最多保留五条孔洞邻边，局部因子有正的有限能量下界。两个方向可取最大值或平均，直接相加没有相应保证。WR26–27 已有这一有限能量机制，正文明确保留其来源。[MN11–15](../work/hole-current-response-and-local-source-cost.md#4-exact-zero-cut-contributions-and-their-source-cost) 给出精确事件贡献及重复端点处理。

## 4. 指定平方代价证书的源预算尺度

保留 MP 的同一真实共同分母。将实际比较割传输缩小后，MN22–23 从已接受的 MP 重新证明有限平方相关代价推论，并给予 PH 形成来源署名：

\[
E_\partial=\tfrac12(\|A_0\|_F^2+\|B_0\|_F^2),\qquad
d_S\ge\frac{e^{-1/2}N_2}{1+2E_\partial}.
\]

这里仅去掉矩阵的指标对角线；重复物理端点保留。该证明不假设乘积矩阵正半定，也不以分开取得的局部损失下界之和代替共同分母。PH 的额外原始代价矩结论及其后续接收均没有成为 MN 的证明前提。

令 \(F_0=\sum_u w_uG_\beta(0,u)\)。每个端口对选用源质量最多 \(k_R\) 的零割区域下界，并允许逐对最大值、凸组合和合法传输优化，可得

\[
0\le\ell_{ij}\le2k_RF_0,\qquad
h_S=\frac{e^{-1/2}\sum_{i<j}q_iq_jG_S(p_i,p_j)\ell_{ij}}
 {1+2E_\partial}
\le3e^{-1/2}k_RF_0|S|.
\]

原始 Q 满足 \(E_Q|S|=\chi\)、\(E_QT\le2F_0^2\)。有限盒的一访式仍保留 \(\chi_H(x)/\chi_H(0)\)，这些不同根易感率没有被等同。对任意 \(0\le h_S\le A_RF_0|S|\)，Jensen 给出

\[
\mathcal B_h:=\nu\sqrt{\frac{C}{T+h}}
\quad\Longrightarrow\quad
\mathcal B_h^2\ge
\frac{e^{-3/2}}{2^{3/2}Ls}\frac{R}{2+A_R},
\]

其中固定 L 来自既有全部实数尺度 \(\lambda_R\le LR^2\)。Gaussian 比较和原始行质量仍分别是 \(F_0\le2^{3/2}\lambda_R\)、\(\chi/\lambda_R\ge1/s\)。

**把此式用作实际逆损失的逐点比较证书时，采用 `h <= d`，等价于 `T+h <= Delta`；这一条件给出 `J <= B_h`。** 单独 `h <= Delta` 不足以在分母再加 T。这是 MN24 的既有适用条件，由完整评审第十一节明确解释并被作者实际接受。上述 B 的增长下界始终不推出实际 J 的下界。

单点构造对应 \(A_R=3e^{-1/2}\)，其表达式至少按固定 s 的正倍数 \(\sqrt R\) 增长。预算 \(k_R\) 对应 \(A_R=3e^{-1/2}k_R\)；若表达式在允许尾部有统一有限上界 M，则必须

\[
2+3e^{-1/2}k_R\ge
\frac{e^{-3/2}}{2^{3/2}LsM^2}R.
\]

这是指定 `1+2E` 证书中线性源预算的必要条件，充分性仍需证明。结论不覆盖 MP 的更强真实 loop 分母、PH 的更强双范数分母、正确支付的互不重叠完整分量和，以及全部局部响应路线；也没有建立临界缺陷随 R 的统一关系。[MN28–32](../work/hole-current-response-and-local-source-cost.md#8-a-rigorous-source-budget-obstruction-for-this-specific-certificate) 保留全部常数、方向和优化范围。

## 5. 实际审查、作者接受与来源保存

形成合作者为 `/root` 和 `/root/inverse_loss_frontier`，新唯一完整独立评审人为 `/root/inverse_loss_frontier/mn_independent_review`。其文档身份助手只做文档检查。`/root/current_remote_delta` 的先行来源接收不计为 MN 审查。完整报告 609 LF、实际作者接受 233 LF 和后续核验 129 LF 在 reader 中逐字节保存，三个原件连同各自冻结和实际读回可由 [source index](../input/batch132-source-index.json) 恢复。

实际作者于 2026-10-12 23:42:36.735101 UTC 接受全部完整报告；独立评审人于 23:47:24.537225 UTC 完成实际接收核验，并于 23:50:14.961251 UTC 完成最终冻结读回。原始 733 LF 主稿未改，source／formation 中的历史待办状态保留在原记录；后续接收没有倒填早期冻结。

Root 于 2026-10-13 00:55:28.256499 UTC 完成了后续实际完整数学接收，明确接受九节、MN1–MN32、全部未编号声明及上述精确 `h <= d` 适用条件。其 39 LF 原记录和各项实际读取范围完整存档，仍为形成作者接收，独立数学票不增加。规范编辑接收和远端提交保留为后续实际步骤。

来源档案区分各演员实际全文读域、仅身份检查的材料和历史已接收合同。规范文件的状态与链接改动有完整可逆字面映射；所有数学表达式及其他未替换字节不变。已有 MP130、ORX128、CK124 和 PML122 的精确原件通过既有发表载体恢复，不递归复制或虚称全文阅读祖先。文档准备没有增加独立数学票。

## 6. 紧接着需要解决的缺口

MN17 保留的完整幅度路线仍可继续。所需的是在原始随机 S 下，同时控制条件存活概率、端口幅度和共同归一化代价，从而支付 MN27 中真实 Q 下的联合小分子事件。只有固定 S 的正响应或均值界，尚不足以支付所需底尾积分。

本批未支付原始逆损失的统一上界、联合磁性余项、Binder 正下界、固定幂律指数与振幅、全部实数网格的唯一非高斯场律，以及完整 OS／共形层级。此前已支付的条件性场律到所需 Schwartz 矩转换保持已支付状态。原始问题继续为 OPEN。
