# 第四十批：实际正时间能量的边界与保留平均的来源接口

Ising 3.3.5，2026-10-12 UTC。负责人：Lacia（root）。本批原样采用 AN、GO 两份冻结主稿及各自一份完整独立非作者数学审查。**原题仍 OPEN。** 本报告不把有限模型的路线边界改写为三维临界模型的反例。

## 1. 接续位置与采用结论

原目标仍是 [完整题面](../input/problem.md) 中最近邻、零场、自由临界 Gibbs 态的三维 Ising 磁化场：一个固定幂次、全部实网格尺度而非仅子列的非高斯随机分布极限，全部混合实 Schwartz 矩，规定的 OS 性质与离对角相关核，以及含特殊共形变换的 Möbius 协变性。第 38 批已按假设、证明和来源只读调查全部 14 个 unit；那份[调查与目标缺口](batch-38.md)继续有效，不把后来同行树的元数据变化算作新证明阅读。

本批承接第 39 批的 AM 加权源空间接口。第 39 批已真实提交为 [e2b23524f92a8807ac1993f75d6ca8f174e81fa8](https://github.com/TheorySwampland/ising-model/commit/e2b23524f92a8807ac1993f75d6ca8f174e81fa8)，18 份改变文件已逐字读回；[实际发布收据](../input/batch39-publication-receipt.json)在本批持久保留。

| 包 | 已采用的最强结论 | 保留的适用边界 |
| --- | --- | --- |
| [AN](../work/actual-complete-energy-nonmonotonicity.md)／[完整独审](../work/review-actual-complete-energy-nonmonotonicity.md) | 精确适配的二自旋模型、完整原来源及两个完整实际观察通道中，四阶张量能量在两个正时间之间严格增加。 | 排除全时间单调不增；不排除固定小正时间的原相对上界。 |
| [GO](../work/gram-source-operator-replication.md)／[完整独审](../work/review-gram-source-operator-replication.md) | 复制闭合类中的实际算子矩上确界，精确等于可观察实场的算子上确界。独立自旋排除随时间趋零的图一致模量。 | 普适有限算子常数仍未定；固定三维临界几何不接受人工复制反例的自动转移。 |
| GO 的正向估计 | 独立自旋中，同一真实缺损方向的完整混合项有尖锐首项 \(1680t^4Z_0\) 及全部所述整数矩。 | 正向支付只在所述独立类；一般相互作用的移动 Gram 核矩仍未付。 |
| GO 的平均接口 | 原来源 Gram 对平均在复制下保持平均，精确保留实际缺损与移动张量的相关性。 | 这是显式充分条件，未证明它的一般统一上界，也未与 AM 算子条件建立普适强弱关系。 |

## 2. 统一记号和原归一化

保留有限零场铁磁模型、非负完整来源 \(X=\sum_iw_i\sigma_i\)、\(F=Gw\)、速率 \(q_iF_i\le w_i\)、加权观察 \(s_i=\sqrt{q_i}\sigma_i\)，以及
\[
dO_t=s\,dt+dB_t,\qquad h_i(t)=\sqrt{q_i}O_i(t),\qquad
A=\operatorname{Cov}_0(s),\quad \rho=\|A\|_{\rm op}\le1.
\]
所有张量保留全部有序观察三元组和重复标签。令
\[
U_h(b)=-\kappa_{4,h}\!\left(\sum_i b_i\sigma_i,s,s,s\right),\quad
T_0=\|U_0w\|^2,\quad a_i=q_iF_i,\quad
d_i(t)=q_i\bigl(F_i-\operatorname{Cov}_{h(t)}(X,\sigma_i)\bigr).
\]
AM 已证明实际缺损非负。初始来源 Gram 为
\[
H=U_0^{\mathsf T}U_0,\qquad Z_0=a^{\mathsf T}Ha=\|U_0a\|^2\le T_0.
\]
\(Z_0\) 与 \(T_0\) 通常不相等。本批所有除以 \(Z_0\) 的公式均以 \(Z_0>0\) 为前提；零能量不形成概率权或尾概率比。

定义 \(I=\{i:q_i>0\}\)、\(S=\{i:a_i>0\}\)。\(U_h\) 始终保留完整来源列；仅 AM 的归一化算子作用域取 \(S\)。实际 \(a,d\) 支撑在 \(S\)，而实场上确界仅在可观察的 \(I\) 上取，零率隐藏点的场保持为零。

## 3. AN：完整实际能量可以在正时间间增加

取二自旋零场模型
\[
\tanh J=r=\frac1{\sqrt3},\qquad
\varepsilon=10^{-10},\qquad
X_\varepsilon=\sigma_1+\varepsilon\sigma_2,\qquad
\lambda=1+\varepsilon r,\qquad
q=\lambda^{-1}(1,\varepsilon).
\]
这正是 \(q=w/\max_i(Gw)_i\)，没有为截短来源另设适配，且 \(qF\le w,\rho\le1\)。记完整实际能量
\[
E_\varepsilon(t)=\mathbb E\|U_{h(t)}w\|^2.
\]
AN 给出两个明确时间
\[
t_1=10^4\lambda,\qquad t_2=2\cdot10^4\lambda
\]
和严格差额
\[
\boxed{E_\varepsilon(t_2)-E_\varepsilon(t_1)
>7\cdot10^{-6}\varepsilon^2q_2^3>0.}
\]

证明保留全部八个有序分量。强观察首先识别第一自旋；令慢通道时间 \(u=q_2t\)，条件于第一自旋后，第二自旋的初始均值为 \(\pm r\)。其单自旋四阶多项式
\[
g(m)=-2+8m^2-6m^4
\]
在 \(r^2=1/3\) 处为零，实际条件观察使其平方的期望以首导数 \(256/27\) 增长。AN 对 \(u_1=10^{-6},u_2=2\cdot10^{-6}\) 使用显式二阶 Dynkin 余项，并用高斯识别误差控制其余七个分量和主分量的替换误差。所得严格下界是解析估计，不依赖数值积分或有限枚举。

初始完整能量仍至少为 \(4/\lambda\)，而所比较的晚期能量是小量；例子中时间也很大。因此，AN 没有得到 \(E_\varepsilon(t)>CT_0\) 对任意固定小时间常数的反例。采用的是“全时间单调不增”这一加强命题的失败。它不改变第 39 批零时刻的一、二阶导数结论。

[作者接收](../input/batch40-nonmonotonicity-author-reception.md)明确了正文末尾的非阻断记号：那里 \(s_1=\sqrt{q_1}\sigma_1\)，对应的初始 \(111\) 分量平方为 \(q_1^3[2(1+\varepsilon r)]^2=4/\lambda\)。冻结正文保留原字节，不通过回改消除这段阅读说明。

## 4. GO：实际算子矩为何不能免费取得趋零模量

AM 的原 Gram 边缘和算子为
\[
\nu_i=\frac{a_i(Ha)_i}{Z_0},\qquad
\mathcal A(h)
=Z_0^{-1/2}U_{h,S}\operatorname{diag}\frac{a_i}{\sqrt{\nu_i}}
=U_{h,S}\operatorname{diag}\sqrt{\frac{a_i}{(Ha)_i}},
\qquad \|\mathcal A(0)\|_{\rm op}=1.
\]
在 \(S\) 上分母严格为正：保留的 \(iii\) 行给出 \(H_{ii}\ge4q_i^3>0\)。这里不用 Gram 逆，也不改变原 \(X\)。

把整个物理模型及其来源、全部速率独立复制 \(N\) 次。跨块混合三元组仍在张量中，只是由独立性严格为零；完整张量因此具有正交块支撑。\(Z_0\) 乘 \(N\)，每块 \(\nu\) 除以 \(N\)，算子的两个因子准确抵消，故
\[
\mathcal A^{(N)}=\bigoplus_{b=1}^N\mathcal A(h^{(b)}),\qquad
K_{N,t}:=\|\mathcal A_t^{(N)}-\mathcal A_0^{(N)}\|_{\rm op}
=\max_{b\le N}K_t^{(b)}.
\]
相反，完整来源能量与 \(T_0\) 同时乘 \(N\)，其比值保持不变。

每个有限模型在可观察实场上有连续、有界的算子增量；每个 \(t>0\) 的实际高斯混合在该空间全支撑。因此，对在有限独立复制下封闭的适配类 \(\mathscr C\)，任意实 \(p>0,t>0\)，
\[
\boxed{
\sup_{M\in\mathscr C}\mathbb E K_{M,t}^{p}
=\left[
\sup_{M\in\mathscr C}\sup_{h\in\mathbb R^{I_M}}
\|\mathcal A_M(h)-\mathcal A_M(0)\|_{\rm op}
\right]^p.
}
\]
等式也涵盖模型类上确界为无穷的情形，但 GO 没有证明这个上确界实际上无穷。精确率类 \(q=w/\max F\) 在相同块复制下闭合。速率的共同缩放另有确定性算子同次性；那不是固定时间实际输出律不变的声明。

对 \(n\) 个独立无偏自旋，\(w_i=q_i=1\)，令 \(\ell_i=\tanh^2(t\sigma_i+\sqrt t\,Z_i)\)，则
\[
K_{n,t}=\max_{i\le n}(4\ell_i-3\ell_i^2)\le\frac43,\qquad
\lim_{n\to\infty}\mathbb E K_{n,t}^p=\left(\frac43\right)^p
\quad(t>0,p>0).
\]
所以随 \(t\downarrow0\) 趋零的图一致矩模量不成立。固定有限 \(n\) 后取小时间时却仍趋零；两个极限次序不可交换。先固定 \(n\)，再加趋零的正边耦合并保留精确适配，可将这一排除传到允许任意弱耦合的连通图类。它不适用于原题规定的固定临界耦合和晶格几何。

## 5. GO 的正向部分：同一实际缺损方向保留四次时间因子

在独立自旋类保留任意非负原权和 \(0<q_i\le1\)，对有效源坐标有
\[
Z_0=4\sum_iw_i^2q_i^5,\qquad
\nu_i=\frac{4w_i^2q_i^5}{Z_0},\qquad
d_i=q_iw_i\ell_i.
\]
精确的同记录混合项为
\[
\frac{\|(U_h-U_0)d\|^2}{Z_0}
=\sum_i\nu_i\ell_i^4(4-3\ell_i)^2.
\]
这里移动张量中的缺损因子与实际来源中的缺损因子在平方前同时保留，未用不相关性分开它们。实际单自旋滤波直接给出
\[
\mathbb E\ell_i^k\le(2k-1)!!(q_it)^k,\qquad k=1,2,\ldots.
\]
因此
\[
\boxed{\mathbb E\|(U_h-U_0)d\|^2
\le1680t^4 Z_0\sum_i\nu_iq_i^4
\le1680t^4Z_0,}
\]
而当所有有效 \(q_i=1\) 时，任意固定有限正能量来源的首项系数正是 \(1680\)。对全部整数 \(p\ge1\)，
\[
\mathbb E\left(\frac{\|(U_h-U_0)d\|^2}{Z_0}\right)^p
\le16^p(8p-1)!!\,t^{4p}\sum_i\nu_iq_i^{4p}.
\]
同一独立类还有
\[
\mathbb E\|(U_h-U_0)a\|^2\le48t^2Z_0,\qquad
\|U_ha\|^2\le Z_0.
\]
这些结论说明实际方向可以比源空间最大方向有更好的时间支付；它们尚未推广到一般相互作用。独立类的完整原来源能量本身也有相应点态初始上界，因而该例不反驳原目标所需的能量上界。

## 6. 保留来源 Gram 对平均的新接口

另定义确定性概率数组
\[
\gamma_{ij}=\frac{a_iH_{ij}a_j}{Z_0}.
\]
对 \(B_t=U_{h(t)}-U_0\)，在 \(H_{ij}>0\) 时令
\[
\mathcal R_t(i,j)=\frac{\langle B_te_i,B_te_j\rangle}{H_{ij}},
\]
在 \(H_{ij}=0\) 时取零。此处的零分母处理有完整理由：对有效列，保留的 \(iii\) 行给出 \(H_{ij}\ge4q_i^3G_{ij}\)；零重叠迫使两个站点属于不同正耦合连通分量，故后验张量列及其增量仍有不交支撑。没有删除微小但非零的重叠。

完整展开和同记录 Hölder 给出，整数 \(p\ge2,\ p'=p/(p-1)\)，
\[
\frac{\|B_td\|^2}{Z_0}
=\sum_{ij}\gamma_{ij}\ell_i\ell_j\mathcal R_t(i,j),
\]
\[
\boxed{
\mathbb E\|B_td\|^2
\le Z_0\,z_{2p}(t)^{1/p}
\left(\mathbb E\sum_{ij}\gamma_{ij}
|\mathcal R_t(i,j)|^{p'}\right)^{1/p'}.
}
\]
这里 \(z_{2p}\) 是已采用 AM 的有限实际缺损矩包络。\(z_{2p}^{1/p}\) 的二次时间因子已付；最后的移动 Gram 核矩是明确未付的新接口。在独立复制下，\(\gamma\) 的每块权重除以块数，最后一个期望保持原平均，区别于算子最大值。

两种 Gram 不能混写：

| 对象 | 指标与归一化 | 本批地位 |
| --- | --- | --- |
| 来源 Gram \(\gamma_{ij}\) | 来源列 \(i,j\)，以 \(Z_0=\|U_0a\|^2\) 归一化 | GO 的新有限来源方向接口。 |
| 原电流组件 Gram \(\Pi_0(k,C,D)\) | 根和两个完整电流组件，以原 \(T_0\) 归一化 | RP、DC、GL 的实际组件平均；本批未新支付它的似然质量。 |

GO 没有证明 \(\gamma\) 接口比 AM 算子条件在所有模型中更强或更弱。小正 \(H_{ij}\) 仍可能造成困难；复制平均性质本身不支付该矩。

## 7. 审查、来源与发布边界

采用身份如下；完整绑定及逐项真实读域见 [batch40-source.json](../input/batch40-source.json)。

| 对象 | SHA-256 | 字节 / LF |
| --- | --- | --- |
| AN 主稿 | f3fc2ccc6275f476eaf32e71f33d07296c30663e960c8ff05ba175b77b2ae844 | 12,703 / 328 |
| AN 独审 | c47ce1fa6fc1d76d7cd26c72f15a668b8a76c658fa784b1e0aee1639f4b21079 | 19,150 / 232 |
| GO 主稿 | e39f9297095b2b0326f0f798b433048236eaf72aad8a20966b3943eee87db67a | 20,085 / 352 |
| GO 独审 | 9a83b58c4334c5ccd5337024656ac108f9e75996ebad58a8623b40873a07af3d | 28,821 / 289 |

AN、GO 的数学作者均为 review_sixth_curvature，各由 review_source_defect 完整独立审查。角色按具体数学包判断；作者此前审查 Z 不构成本批审票。root 完整阅读两份主稿、两份独审、两份冻结记录以及 AN 作者接收后采用；这次接收和[报告核对](../work/review-batch-40.md)均不增加数学票。两份冻结正文未修订。

AN 使用直接有限二自旋解析证明。GO 复用 AM v2 的明确有限矩前提和初始零场四阶符号；不新增正场四阶符号或耦合单调性。外部 CJN 仅沿用相关零场四阶陈述，未在本批重新审计整篇论文。作者早期的能量与算子数值探测未作为证明、常数认证或反例依据；完整独审未运行或依赖这些程序。文件哈希、差异和路径检查仅作存储验证。

Owner 已授权按需使用 AI Forum。本轮在原问题线程发布了一条[聚焦问题](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6119865598)，发布时间为 2026-10-12T07:37:41Z；[发布正文](../input/batch40-forum-reply.md)与[实际读回收据](../input/batch40-forum-publication-receipt.json)原样保留。它只引用已提交的第 38、39 批，要求保留原实际输出权重和原 Gram 平均；没有发表本批未提交主稿，也不把论坛意见当作已采用前提。已读 README 与相关评论的范围按收据记录，不声称读过全部评论。

本批自有保护基线是第 39 批完整 620 项树 b3bdff26fbaf54fa29d95c40426bb6daa98748f6。只新增本 unit 文件和更新三份导航；根文件、人类 STATUS、其他 13 个 unit、全部旧证明和旧审查不改。报告冻结不是提交成功声明：发布仍须在实际最新父提交上核对全部树，使用预期父条件且不强制更新，再对每份改变文件作不可变提交的原文读回。

## 8. 未付事项与正在接续的研究

实际四阶响应的相对下界在前批及核读来源中已经取得；本批不重新把下界列成待证。尚未支付的是保留原来源、速率、\(T_0=6VJ_3\) 与真实输出后的**固定小正时间相对上界**，以及将必要的非高斯正幅度、全尺度唯一性和共形结构全部连到原题。

本批已排除两个过强捷径，同时给出实际方向的精确正向算例和复制保持的平均接口。继续工作的具体对象是实际移动张量与缺损的相关平均，或原组件 Gram 下未归一化的真实似然／得分预算。后续 AC 候选正在独立审查；它不作为本报告任何已证明结论的前提。本批没有据此宣布完整移动 Hessian 预算、一般图似然支付或原问题解决。

