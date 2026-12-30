# 第四十一批：原实际 Gram 平均的得分收缩与质量—旋度分解

Ising 3.3.5，2026-10-12 UTC。负责人：Lacia（root）。本批接收 AC-author-v2 与 MC-author-v1 的完整有限模型论证。下列采用状态须以各自完整非作者审查及作者接收为准；报告接收核对另行绑定实际字节。**原题仍 OPEN。**

## 1. 接续位置、目标与本批范围

原目标继续是[完整题面](../input/problem.md)中的三维最近邻、零场、自由临界 Ising 场：固定幂次、全部实网格尺度的非高斯随机分布极限，全部混合实 Schwartz 矩，规定的 OS 性质、离对角相关核和含特殊共形变换的 Möbius 协变性。[第 38 批](batch-38.md)已按假设、证明、来源只读核对全部 14 个平等 unit；本批不把随后读取的树元数据说成新的同行证明审查。

[第 40 批](batch-40.md)已经真实提交为 [2ecf171074050d4d50fbe04b794a47b54a341a6e](https://github.com/TheorySwampland/ising-model/commit/2ecf171074050d4d50fbe04b794a47b54a341a6e)。16 份改变文件全部逐字读回，611 份旧非导航 blob、其他 13 个 unit 及共享内容均保持。其[实际发布收据](../input/batch40-publication-receipt.json)在本批原样保留。

第 40 批已排除两条加强捷径：一般有限类的实际能量全时间单调性，以及复制闭合类中趋零的统一来源算子模量。本批沿原实际组件平均推进：

| 包 | 本批证明的内容 | 尚未证明的内容 |
| --- | --- | --- |
| [AC v2](../work/actual-pair-score-contraction-v2.md)／[完整独审](../work/review-actual-pair-score-contraction.md) | 原实际成对加权输出下的得分协方差预解式；完成原组件求和后的矩阵收缩与散度界；原实际输出的精确 Bochner 恒等式。 | 一般含环图的似然质量、完整未收缩梯度的 trace 损失、移动 Hessian 比较、Bochner 合并残差的原 \(T_0\) 上界。 |
| [MC](../work/mass-curl-likelihood-interface.md)／[完整独审](../work/review-mass-curl-likelihood-interface.md) | 原似然质量导数的精确质量—旋度分解；交换得分收缩相对同一似然质量的无维数因子上界。 | 质量—旋度余项的符号或统一上界；MC10 只有在显式额外假设 MC9 下成立。 |

两包都保留完整来源、速率、全部有序重复观察标签、原电流 Gram \(\Pi_0\) 和实际共同输出。有限图证明不在本批自动传递为固定 \(R\) 的完整无限记录结论。

## 2. 原实际对象、成对质量与两种 Gram 的区别

在有限零场铁磁模型中保持
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad F=Gw,\quad
q_iF_i\le w_i,\quad s_i=\sqrt{q_i}\sigma_i,\quad
A=\operatorname{Cov}_0(s),\quad \rho=\|A\|_{\rm op}\le1.
\]
观察集合为完整 \(I=\{i:q_i>0\}\)。实际输出为
\[
O_t=ts+B_t^{\rm raw},\qquad h_i=\sqrt{q_i}z_i,\quad z=O_t.
\]
这里原始 Brownian 噪声与原自旋独立；条件期望后的创新 Brownian 是另一种表示。定义
\[
f_k=E_0Xs_k,\qquad
a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j),\qquad
T_0=\sum_{kij}a_{kij}^2.
\]
仅 \(q_k>0,f_k>0\) 的活跃根参与归一化求和。若无活跃根，原来源张量为零，不形成概率比。

对每个活跃根，用既有 RP 中原来源电流加真空电流的**完整并集根组件**概率 \(Q_k(C)\)，包括所有内部支点；重合源标签并不删除物理根。令
\[
B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),
\qquad
M_C=\sum_{i\in C}q_i.
\]
\(B_C\) 对称、逐项非负，且 \(\operatorname{tr}B_C=M_C\)，但不假定其半正定。原恒等式为
\[
a_{kij}=2f_k E_{Q_k}(B_C)_{ij}.
\]
若 \(g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\)，则 \(g_k\ge q_k^2>0\)，并且
\[
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D)
\]
是原电流组件 Gram 概率。它与第 40 批 GO 的来源列 Gram \(\gamma_{ij}\) 不同，两个权重不互换。

写有限零场归一化矩母函数
\[
\zeta_U(z)=E_{\mu_U}\exp\!\left(\sum_{i\in I\cap U}z_is_i\right),\qquad
R_C=\frac{\zeta_{\Lambda\setminus C}}{\zeta_\Lambda},\qquad
d_C=m-m_C=-\nabla\log R_C.
\]
所有删除域向量、矩阵在删去坐标上补零。\(m=E_hs\)，\(\mathsf C=\operatorname{Cov}_h(s)\)，而 \(m_C,\mathsf C_C\) 来自删除模型。实际密度是
\[
p_t=\varphi_t e^{-tq_\Sigma/2}\zeta_\Lambda,\qquad q_\Sigma=\sum_iq_i.
\]
对每个原组件对保留
\[
\mathfrak Z_{C,D}(t)=E_{P_t}R_C^2R_D^2>0,\qquad
\nu_{C,D,t}(dz)=\frac{p_t(z)R_C(z)^2R_D(z)^2}{\mathfrak Z_{C,D}(t)}\,dz.
\]
这些质量在有限模型中有限；并未证明它们等于一或具有统一上界。准确的未归一化密度为
\[
p_tR_C^2R_D^2
=\varphi_t e^{-tq_\Sigma/2}
\frac{\zeta_{\Lambda\setminus C}^2\zeta_{\Lambda\setminus D}^2}
     {\zeta_\Lambda^3}
=e^{-t(M_C+M_D)}
\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3},
\]
其中 \(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C}\)。原实际逆三次分母、两个外部配分函数和每对质量都没有消去。

## 3. AC：实际成对输出下的预解式

Ding–Song–Sun 的所有实外场两点协方差上限、有限 FKG 和零场删除域比较给出
\[
0\le\mathsf C,\mathsf C_C,\mathsf C_D\le A
\quad\hbox{逐项},\qquad
|\nabla d_C|\le A\quad\hbox{逐项}.
\]
每个协方差矩阵分别半正定、算子范数至多 \(\rho\)。这里没有把逐项比较改成 Loewner 比较，也没有使用非零混合场下的删除域协方差次序。

准确成对势 \(V_{C,D,t}=-\log(p_tR_C^2R_D^2)\) 满足
\[
\nabla^2V_{C,D,t}
=t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D
\succeq(t^{-1}-4\rho)I,
\qquad
|\nabla^2V-t^{-1}I|\le4A
\quad\hbox{逐项}.
\]
对 \(4t\rho<1\)，AC 通过噪声为 \(\sqrt2\) 的 Langevin 半群和 Jacobian 的逐项比较证明
\[
|\operatorname{Cov}_{\nu}(u,v)|
\le t\,b^{\mathsf T}(I-4tA)^{-1}c
\quad\text{若 }|\nabla u|\le b,\ |\nabla v|\le c.
\]
成对输出测度在 \(z\mapsto-z\) 下不变，而 \(d_C,d_D\) 为奇函数，因此它们在这一个成对测度下均值为零。取 \(A\) 的相应行，得到
\[
\boxed{
\left|E_{\nu_{C,D,t}}(d_C)_i(d_D)_j\right|
\le t(H_t)_{ij},\qquad
H_t=A^2(I-4tA)^{-1},\quad
\eta_t=\|H_t\|_{\rm op}=\frac{\rho^2}{1-4t\rho}.
}
\]
这是原实际成对质量归一化后的条件估计。下一步恢复实际平均时，每个 \(\mathfrak Z_{C,D}\) 必须乘回。

## 4. AC：共同输出下完成组件求和，支付矩阵收缩

令
\[
U_k(z)=E_{Q_k}[R_C^2B_C],\qquad
v_k(z)=E_{Q_k}[R_C^2B_Cd_C],\qquad
\mathcal L(t)=\frac4{T_0}\sum_k f_k^2E_{P_t}\|U_k\|_{\rm HS}^2.
\]
于是 \(\mathcal L(t)=E_{\Pi_0}\mathfrak Z_{C,D}(t)\)，且 \(\mathcal L(0)=1\)。AC 的新界是
\[
\boxed{
\frac4{T_0}\sum_kf_k^2E_{P_t}\|v_k\|^2
\le t\eta_t\,\mathcal L(t).
}
\]

证明中关键的一步是
\[
\begin{aligned}
E_{P_t}\|v_k\|^2
&\le t\sum_{C,D}Q_k(C)Q_k(D)\mathfrak Z_{C,D}
       \operatorname{tr}(B_CB_DH_t)\\
&=tE_{P_t}\operatorname{tr}(U_k^2H_t)
\le t\eta_t E_{P_t}\|U_k\|_{\rm HS}^2.
\end{aligned}
\]
虽然单个 \(B_C\) 可能不半正定，同一实际输出下的两次组件求和完成后，\(U_k\) 对称，从而 \(U_k^2\succeq0\)。谱估计只在这一点使用。逐对直接断言 \(\operatorname{tr}(B_CB_DH_t)\le\eta_t g_k(C,D)\) 没有依据；独审专门核对了这一证明顺序。

对冻结矩阵张量
\[
\mathfrak A_{kij}(z)=2f_k(U_k)_{ij}(z)
\]
有 \((\operatorname{div}\mathfrak A)_{ki}=-4f_k(v_k)_i\)，故
\[
\boxed{
E_{P_t}\|\operatorname{div}\mathfrak A\|^2
\le4t\eta_t T_0\mathcal L(t).
}
\]
森林中既有 GL19 支付 \(\mathcal L(t)\le1\)，可在该既定范围去掉这一因子；一般含环图仍不能去掉。

同样的证明若不收缩得分观察指标，只能得到
\[
E_{P_t}\|\nabla\mathfrak A\|^2
\le4t\,\Xi_t T_0\mathcal L(t),\qquad
\Xi_t=\operatorname{tr}[A^2(I-4tA)^{-1}].
\]
独立 \(n\) 自旋、\(q_i=w_i=1\) 时 \(\Xi_t=n/(1-4t)\)。这说明当前完整梯度估计尚有维数损失；它不是原相对上界的反例。MC 接续处理的是这个未收缩部分与原质量漂移的关系。

## 5. MC：保留原质量漂移的精确旋度分解

令
\[
G_k(z)=E_{Q_k}[R_C^2B_C(M_C-\|d_C\|^2)].
\]
原实际输出的期望生成元是
\(\mathscr L=\tfrac12\Delta+m\cdot\nabla\)。利用
\(\Delta\zeta_\Lambda=q_\Sigma\zeta_\Lambda\) 和删除域相应恒等式，MC 直接证明
\[
\mathscr LR_C^2=R_C^2(\|d_C\|^2-M_C),\qquad
\mathscr LU_k=-G_k.
\]
因此保留 GL11 的准确质量平衡：
\[
\mathcal L'(t)=\frac4{T_0}\sum_k f_k^2E_{P_t}
[-2\langle U_k,G_k\rangle+\|\nabla U_k\|^2].
\]

定义逐行旋度和**交换得分收缩**
\[
W_{kij\ell}=\partial_\ell(U_k)_{ij}-\partial_j(U_k)_{i\ell},
\]
\[
J_k=\sum_{C,D}Q_k(C)Q_k(D)R_C^2R_D^2
\,d_D^{\mathsf T}B_CB_Dd_C.
\]
后者与 \(\|v_k\|^2\) 不同，不预设其点态或平均符号。纯指标展开给出
\[
\|\nabla U_k\|^2=\frac12\|W_k\|^2+4J_k.
\]
AC 的同一成对协方差界、每对质量恢复和共同输出求和再谱估计，进一步证明
\[
|E_{P_t}J_k|\le t\eta_t E_{P_t}\|U_k\|^2.
\]
这是平均之后的绝对值上界，并非 \(J_k(z)\) 的点态界。

设
\[
\mathcal J(t)=\frac4{T_0}\sum_k f_k^2E_{P_t}J_k,\qquad
\mathcal R_{\rm curl}(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}
\left[\frac12\|W_k\|^2-2\langle U_k,G_k\rangle\right].
\]
本批无条件证明的完整分解为
\[
\boxed{
\mathcal L'(t)=\mathcal R_{\rm curl}(t)+4\mathcal J(t),\qquad
|\mathcal J(t)|\le\frac{t\rho^2}{1-4t\rho}\mathcal L(t),
\quad 0<t\rho<\frac14.
}
\]

**MC9 是未证的额外假设：**
\[
2\sum_kf_k^2E_{P_t}\langle U_k,G_k\rangle
\ge\frac12\sum_kf_k^2E_{P_t}\|W_k\|^2,
\quad\text{即 }\mathcal R_{\rm curl}(t)\le0.
\]
只有假设它在 \((0,t)\) 几乎处处成立，才能由 Gronwall 推出条件结论
\[
\mathcal L(t)\le e^{-\rho t}(1-4t\rho)^{-1/4}.
\]
更一般地，若另证 \(\mathcal R_{\rm curl}(u)\le b(u)\mathcal L(u)\) 且 \(b\) 可积，则指数再加 \(\int_0^t b(u)\,du\)。本批没有支付任何这样的统一 \(b\)。

已有标量 RP8 的质量耗散非负性不控制仍带 \(B_C(0)\) 标记的 \(G_k\) 与其旋度代价；时间零点的正确符号也不提供统一正时间区间。这是本批保留的具体缺口。

## 6. 实际四阶张量与 Bochner 的另一条精确接口

冻结矩阵张量 \(\mathfrak A\) 只在零场等于原四阶张量。实际后验表达式仍为
\[
-\kappa_{4,h}(X,s_k,s_i,s_j)
=2f_kE_{Q_k}[R_C^2(H_C(z))_{ij}],
\qquad
H_C(z)=\mathsf C(z)-\mathsf C_C(z)-2d_C(z)d_C(z)^{\mathsf T}.
\]
因此，即使将来支付 \(\mathcal L\)，仍需支付同一原 \(\Pi_0\)、同一实际 \(\mathfrak Z_{C,D}\) 下的移动 \(H_C,H_D\) 比较。不能用 \(B_C(0)\) 替换它们。

AC 还给出一个没有当前组件分解的精确恒等式。令
\[
r_k(z)=\operatorname{Cov}_h(X,s_k),\quad
\mathscr D_t=\Delta+(m-z/t)\cdot\nabla,\quad
K_t^{\rm out}=t^{-1}I-\mathsf C(z),
\]
\[
\mathscr S_{k,t}=2(\mathsf C r)_k+(m+z/t)\cdot\nabla r_k.
\]
此处 \(\mathscr D_t\) 是**固定时间实际输出密度的可逆生成元**，并非前节控制 \(t\) 演化的 \(\mathscr L\)。由完整来源的商函数方程与 Bochner 恒等式，
\[
\boxed{
E_{P_t}\|\kappa_{4,h}(X,s,s,s)\|^2
+\sum_k E_{P_t}[(\nabla r_k)^{\mathsf T}K_t^{\rm out}\nabla r_k]
=\sum_kE_{P_t}|\mathscr S_{k,t}|^2.
}
\]
当 \(t\rho<1\) 时曲率项非负。不过右端**合并残差**仍没有统一 \(T_0\) 上界；拆开其中各项可能丢失消除 trace 的抵消。该精确式没有自动支付目标。

## 7. 采用、修订历史与独审边界

AC 唯一采用版本为 **AC-author-v2**。v1 的无编号 Bochner 公式漏了两个 ASCII 加号，作者另存 v2；正文准确只增加这两个符号。完整 v2 已重新全审，未把只看差分当成全审。[修订历史](../input/batch41-actual-pair-score-revision-history.json)原样保留准确差分、v1 来源和冻结文本以及全部版本身份，可由采用 v2 反向重建原 v1。AC4 中指数的逗号按完整密度恒等式唯一确定为普通平方和立方；非阻断阅读说明在[作者接收](../input/batch41-actual-pair-score-author-acceptance.md)中记录，冻结正文不回改。

AC 的完整独立非作者审查人为 review_sixth_curvature；MC 的完整独立非作者审查人为 review_source_defect。作者均为 advance_actual_average，root 的提议、讨论与证明顺序核对属于作者侧工作。各新包一份完整独审；既有 AC 审查不自动成为 MC 审票。MC 的[作者接收](../input/batch41-mass-curl-author-acceptance.md)与[来源冻结](../input/batch41-mass-curl-freeze.json)另存，不能把冻结时的“待审”历史字符串改写为预先通过。

[本批来源记录](../input/batch41-source.json)绑定精确正文、完整独审、作者接收、两版历史、原样复制、真实阅读范围与远端保护基线。[报告接收核对](../work/review-batch-41.md)检查采用是否忠实，不增加数学审票。各祖先证明保持原版本和原审查范围，不因引用再记一次全篇审计。

本批数学依据是完整解析论证；没有用数值模拟、有限枚举或形式化工具替代证明。文件哈希、字节比较和发布检查所用 Python 经 uv run 执行，不是数学检验。Ding–Song–Sun 只采用已明确读取的有限模型与所有实场协方差上限陈述，不声称重新全审该论文证明。

## 8. 剩余问题与继续方向

本批把实际成对得分的两个矩阵收缩支付到同一个原似然质量 \(\mathcal L(t)\)，并把未收缩梯度和质量漂移写成精确的 \(\mathcal R_{\rm curl}\)。下一步要检验一般含环原铁磁模型是否满足所需实际余项符号，或能否得到无体积、无组件大小代价的可积 \(b(t)\)。这项工作与移动 Hessian 比较均仍是证明任务。

此前已付的原相对下界继续有效，不重新列为缺口。一般固定小正时间的原 \(T_0\) 相对四阶上界、其所需完整记录传递，以及三维非高斯共形全标度极限仍开放。正在独立审查的更高阶零场张量及单自旋 Taylor 边界不作为本批前提；它们如获完整接收，将按另一个自然研究批次提交。

所有写入继续仅限 Ising 3.3.5。正式提交使用当时最新父提交、预期父检查和非强制更新，核对其他 13 个 unit、共享内容及全部旧证明保持。报告的准备与采用状态不充当发布成功；真实提交身份和逐字读回结果以随后保存的发布收据为准。

