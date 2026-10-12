# 第五十批：原全递增标记曲率推广的九点反例

Ising 3.3.5，2026-10-12 UTC。**原三维临界 Ising 非高斯共形全标度极限仍 OPEN。** 本批采用已完成完整独立非作者 PASS 与 root 作者侧全文接收的 TMC-author-v1；新增一张 TMC 数学票，作者侧和报告采用核对均为零额外票。

[TMC 完整正文](../work/theta-marked-curvature-obstruction.md) · [完整独审](../work/review-theta-marked-curvature-obstruction.md) · [作者侧接收](../work/theta-marked-curvature-obstruction-author-acceptance.md) · [来源](../input/batch50-source.json) · [报告核对](../work/review-batch-50.md) · [第 49 批真实收据](../input/batch49-publication-receipt.json)。

## 1. 精确否定的命题

第 48 批 MCC 已证明边/三角经单割点连接的有限图上的全递增标记坐标凹性。把同一结论推广到**任意有限铁磁图、任意固定非负递增原组件标记**是一个更强命题。本批给出严格反例，因而这项普适推广不能继续作为待证引理使用。

被考察的原量为
\[
 \mathcal G^\phi_{xr,i}(h)=
 E_{Q_{xr}}\!\left[
 R_C(h)^2\phi(C)
 \{\mathbf1_{\{i\in C\}}-(m_i(h)-m_i^C(h))^2\}\right].
\]
所有对象保留原 source-plus-vacuum 双 current、重复根、完整外域与原全域配分函数。对于任意有限图，
\(U^\phi=E_{Q_{xr}}R_C^2\phi(C)\) 关于单坐标后验均值 \(m_i\) 恰为二次式，且
\[
 \mathcal G^\phi_{xr,i}
 =-(1-m_i^2)^2[m_i^2]U^\phi.
\]
本批构造 \(\mathcal G^\phi<0\)，即该二次式严格凸。

反例标记是一个完整八环被原组件包含的事件。它没有被识别为原固定删除矩阵条目 \(B_C(j,k)\) 或 \(g(C,D)\)。本批因此不证明这些较小标记类失败，也不证明原实际平均或完整第四张量上界失败。

## 2. 九顶点诱导格点图

取八环 \(K\)，相对顶点 \(a,b\) 间有两条长度 4 的路径；增加顶点 \(i\) 与边 \(ai,ib\)，得到第三条长度 2 的路径。九个顶点、十条边、最大度 3。

一个精确诱导 \(\mathbb Z^3\) 实现是
\[
 a=(0,0,0),\quad b=(1,1,0),\quad i=(1,0,0),
\]
\[
 (0,0,\pm1),\quad(0,1,\pm1),\quad(1,1,\pm1).
\]
除三条给定路径外，没有遗漏或额外的最近邻边。这个有限图的几何事实不把有限自由先验等同于无限临界先验。

全部边取同一个有限正耦合
\[
 J_0=\operatorname{arsinh}(1/2).
\]
它与第 49 批星图的 \(\operatorname{atanh}(1/2)\) 是不同的数；本批没有使用或声称晶格临界点的外部数值界。

取重复根 \(r=a\)，固定递增标记
\[
 \phi(C)=\mathbf1_{\{K\subseteq C\}}.
\]
只有原组件 \(C=K,V\) 两个原子贡献。选定的有限场为
\[
 h_v=H_0=3J_0+\log8\quad(v\in K),\qquad h_i=0.
\]
每个场非负，没有钉扎边界、无限耦合或无限场。

## 3. 保留原 raw 权的精确计数

令 \(W_{xr}(C)\) 为诱导子图 \(C\) 上 source-plus-vacuum 两 current 的并在全部顶点上连通的 raw 权。归一化自旋计数下，原恒等式为
\[
 Q_{xr}(C)R_C(h)^2
 =\frac{W_{xr}(C)Z_{V\setminus C}(h)^2}
        {G_{xr}Z_V(h)^2}.
\]
完整外域配分函数的平方始终保留。

把总 current 的每个边副本标号后，固定总连通支持上的合法红蓝染色数给出
\[
 \sum_{\substack{\partial n_1=A,\ \partial n_2=B\\
                  n_1+n_2\ {\rm connected\ on}\ C}}
      w_J(n_1)w_J(n_2)
 =2^{1-|C|}
   \sum_{\substack{\partial m=A\triangle B\\
                   m\ {\rm connected\ on}\ C}}w_{2J}(m).
\]
TMC 直接给出有限组合证明，明确 raw 常数及奇偶源；一般双 current/XOR 耦合计数已有文献来源，不提出新颖性主张。

八环中完整连通支持只能是全环或删一边的生成路径。对源位置逐一列举奇偶情形，并对恰有两个分量、分别含 \(a,b\) 的十六种切断作同样计数，得到
\[
 W_0=W_{\circ}(K)=\frac{321}{16384},\quad
 W_1=W_{ab}(K)=\frac{225}{16384},\quad
 D_{ab}=\frac1{256}.
\]
加入顶点 \(i\) 后，两条新边上各 current 的奇偶性相同。TMC 的五行穷尽表给
\[
 W_V=2\sinh^2J_0\cosh^2J_0(W_0+W_1)
                +D_{ab}\sinh^4J_0
       =\frac{1381}{65536},
\]
\[
 W_V-W_0\sinh^2(2J_0)=-\frac7{2048}<0.
\]
这是原连通 raw 权比较；尚需下一节的有限场证书，不能仅凭饱和值宣称有限场反例。

## 4. 明确有限场上的严格负号

令
\[
 Z_\pm=Z_K(H_0\mathbf1\pm J_0(\mathbf1_a+\mathbf1_b)),
 \quad \alpha=\sqrt{Z_+Z_-},\quad
 \eta=\frac12\log\frac{Z_+}{Z_-}.
\]
直接对第九自旋求和给 \(Z_V(h)=\alpha\cosh(h_i+\eta)\)。
八环组件的外域是孤立自旋 \(i\)；完整组件的外域为空。因此
\[
 U_{rr}^\phi=
 \frac{W_0\cosh^2h_i+W_V}{\alpha^2\cosh^2(h_i+\eta)},
\qquad
 \mathcal G^\phi_{rr,i}=
 \frac{W_V-W_0\sinh^2\eta}
      {\alpha^2\cosh^4(h_i+\eta)}.
\]
没有省略任何分母。

在 \(Z_-\) 对应的八自旋 Gibbs 态中，给定其余自旋后，\(a,b\) 各自的条件场至少为 \(\log8\)，故
\[
 \Pr_-(\sigma_a=\sigma_b=+1)\ge\frac{31}{32},\qquad
 \frac{Z_+}{Z_-}\ge\frac{31}{32}e^{4J_0}.
\]
TMC 通过显式整数比较得 \(\sinh^2\eta>9/8\)，从而
\[
 W_V-W_0\sinh^2\eta
 <-\frac{127}{131072}<0.
\]
负号对每个有限 \(h_i\) 成立，特别包含本批选择的 \(h_i=0\)。证明不依赖任何扫描结果或形式小时间展开。

## 5. 保留严格正的完整源与原速率

固定同一模型和场，取
\[
 w_r=1,\qquad w_x=2^{-17}\quad(x\ne r).
\]
九个源坐标全部严格为正。用原源混合 \(Q_r=\sum_xw_xG_{xr}Q_{xr}/F_r\)，TMC 精确得到共同分母下的原分子
\[
 \sum_xw_x\{W_{xr}(V)-W_{xr}(K)\sinh^2\eta\},
\]
其中 \(x=i\) 时按原源支持 \(W_{ir}(K)=0\)。

零场 theta 图只有空集、八环、两个六环这四个偶子图，故
\(Z_V(0)=795/256\)。对其余八个源通道只使用
\(W_{xr}(V)\le G_{xr}Z_V(0)^2\le Z_V(0)^2\)，保留原重复源的严格负号，便有
\[
 \sum_xw_x\{W_{xr}(V)-W_{xr}(K)\sinh^2\eta\}
 <-\frac{408359}{2^{30}}<0.
\]
这不是删掉其他源后得到的反例。

取原处方
\[
 \Lambda=\max_jF_j,\qquad q_j=w_j/\Lambda.
\]
有 \(q_jF_j\le w_j\)，所有观察速率为正。非负对称矩阵
\(A=\sqrt qG\sqrt q\) 满足 \(A\sqrt w\le\sqrt w\)，加权 Schur 不等式直接给真 operator norm \(\|A\|_{\rm op}\le1\)。重复观察条目
\[
 \kappa_{4,0}(X,s_r,s_r,s_r)=-2q_r^{3/2}F_r\ne0
\]
保证原 \(T_0>0\)。

这些有限正源没有被等同于原无限晶格 Gaussian 源 \(w_R\)。

## 6. 一段耦合范围与实际测度边界

若八环耦合为 \(J>0\)、两新边耦合为 \(\varepsilon>0\)，令 \(x=\sinh^2J\)，同一精确计数给
\[
 W_V-W_0\sinh^2(2\varepsilon)
 =4x^4\sinh^2\varepsilon\cosh^2\varepsilon
       [-1+4x^2(1+\tanh^2\varepsilon)].
\]
特别地，\(0<J\le\operatorname{arsinh}(1/2)\) 和任意有限 \(\varepsilon>0\) 时为负。TMC 另给每组参数的明确有限场处方，并未把这一范围解释成临界耦合结论。

因所有 \(q_j>0\)，原实际场
\(h_j(t)=tq_j\sigma_j+\sqrt{tq_j}Z_j\) 在每个固定 \(t>0\) 具有严格正的混合 Gaussian 密度。严格负号的有限场开邻域因此有正实际概率。

**这只给坏邻域的正概率，不给实际期望的负号。** 原 \(\Pi_0\) 加权平均、\(B/g\) 标记、原 moving 第四张量及其相对上界均未由此判定。若后续使用分量对测度，每个 \(N_{CD}\)、同一输出和 \(p^{-3}\) 仍须保留。

## 7. 采用范围与下一步

本批排除了一个原本更强的通用引理。已付 MCC 边/三角块定理不变；TG/FC 的固定标记支配不是本次被反驳的曲率命题；既有原相对下界、完整记录和固定 \(R\) 结果保持原假设。

下一步集中在原矩阵标记的较小集合和完整实际平均。任意递增 upset 的反例不能替代对原 \(B_C(j,k)\)、\(g(C,D)\) 或带质量乘积的逐一分析。尤其不能将选择的 all-\(K\) 事件直接塞进原第四张量。

原作者 advance_actual_average 给出完整有限计算，root 提供诱导格点坐标及有限证书/范围要求，均是作者侧贡献。新的完整独立审查由 review_sixth_curvature 承担；作者侧接收与报告采用核对均为零额外数学票。独审票不从 MCC、TG 或任何旧结果转移。

正文、来源、作者冻结、独审与作者侧接收按原字节保存，冻结历史不回写。另保存曾用于路线分析但未获独审的 [DSS 官方证明路线笔记](../input/batch50-dss-official-proof-route-notes.md)：它不是 TMC 数学前提，不获新数学票，其中通用全标记运输目标须受到本批反例限制。

原三维全题仍包含全部实网格的唯一非高斯广义场、固定纯幂归一化、全部实 Schwartz 混合矩、OS/欧氏/反射正性/聚类、光滑分离点相关函数以及完整 Möbius/SCT 协变。本批没有完成这项合取目标；只修改本 unit，其他 13 个 unit 与根级共享路径保持只读。
