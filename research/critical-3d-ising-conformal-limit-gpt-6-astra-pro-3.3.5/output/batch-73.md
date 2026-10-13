# 第七十三批：铁磁枢纽边、完整三槽补偿与度三转移边界

Unit：**Ising 3.3.5**。日期：2026-10-13 UTC。
采用已完成真实作者接收的 HET 七件，发表采用新增数学票0。
原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。
本批以第72批真实发布及固定提交原字节回读为基线，不预记第73批远端成功。

## 1. 从两枢纽图推进到带铁磁枢纽边的完整图族

取严格有限 \(K_{2,n}\)，\(n\ge2\)，允许两个枢纽之间再有一条边。
每片叶 \(i\) 的两边耦合 \(A_i,B_i>0\) 有限，可彼此不同，也可逐叶变化；
枢纽边耦合 \(J_0\ge0\) 有限，没有其他顶点或边。保持零外场、自由边界、
完整原整数双 current 律、物理重合源标记及正偶数 current 计数。

对全部原有限观察率 \(q\ge0\)，包括两个枢纽率，令

\[
 K_{kx}(q)=\sum_{a,b,c}q_aq_bq_cG_{ab}^{\,2}
 \operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}),
\]

其中 \(T^D\) 是删除原组件 \(D\) 后的零延拓相关。本批证明

\[
 K_{kx}(q)\ge0\qquad\text{对全部物理根 }k,x.
\]

完整原源 \(w\ge0\)、\(F=Gw\)，只在最后适配根结论中要求 \(qF\le w\)。
沿用 \(\beta^D=G-T^D\) 和

\[
 A=\sqrt{D_q}G\sqrt{D_q},\quad B_D=\sqrt{D_q}\beta^D\sqrt{D_q},\quad
 M_D=\operatorname{tr}B_D,\quad\tau_D=\operatorname{tr}(B_D^2),\quad
 J_D=\operatorname{tr}(AB_D^2).
\]

对每个 \(F_k>0\)，包括 \(q_k=0\)，得到原混合组件律下的保留三阶六界

\[
 E_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 \le\frac{6[(GD_q)^3F]_k}{F_k}\le6,\qquad
 E_{Q_k}M_D^3\le6.
\]

这是完整原实验的所有适配根结论。本批没有证明裸六常数最优。

## 2. 新边在跨组件分支中贡献为一

定义

\[
 s_i=\tanh(A_i+B_i),\quad d_i=\tanh(A_i-B_i),\quad
 x_i=s_i^2-d_i^2>0,\quad\theta_i=1-d_i^2>x_i,
\]
\[
 P_\pm=\prod_i\cosh(A_i\pm B_i),\qquad
 \pi=\frac{e^{J_0}P_+}{e^{J_0}P_++e^{-J_0}P_-},\quad
 b=\frac{e^{-J_0}P_-}{e^{J_0}P_++e^{-J_0}P_-},
\]
\[
 \mathfrak c=\pi^2b^2/4,\qquad E=e^{4J_0}\ge1,\qquad
 g_{ij}=\pi s_is_j+b d_id_j\quad(i\ne j).
\]

新增枢纽边改变枢纽同号和异号的配分权。固定枢纽自旋后，各叶仍独立。
如果双 current 的源组件恰含一个枢纽，枢纽边跨过组件边界，
两份 current 在该边的计数都必须为零，权贡献恰为1。
不能为这个分支额外乘上 \(\cosh J_0\)。

原 raw 分支权中的 \(e^{J_0}\) 与 \(e^{-J_0}\) 在 \(\pi b\) 内相消。
因此三个不同叶槽的完整源加权协方差仍精确等于

\[
 g_{ij}^{\,2}\operatorname{Cov}_{Q_{ij}}
 (T^D_{h_1l},T^D_{h_2l})=-\mathfrak c\,x_ix_jx_l.
\]

该负项只属于全互异扇区，完整有序三槽结论需要保留重复槽。

## 3. 重复源保留枢纽边并产生显式余量

重复物理源 \(i,i\) 保留原带标记根。若两个枢纽都保留，则必有 \(D=\{i\}\)，
互补图中仍有原枢纽边 \(J_0\)。对于不同叶 \(i,j\)，精确有向系数为

\[
 R_{ij}:=\operatorname{Cov}_{Q_{ii}}(T^D_{h_1j},T^D_{h_2j})
 =g_{ij}^{\,2}\{\pi^2(1-s_i^2)-b^2(1-d_i^2)\}
\]
\[
 =b^2\theta_i g_{ij}^{\,2}
 \left[E\prod_{l\ne i}
 \left(1-\frac{x_l}{\theta_l}\right)^{-1}-1\right].
\]

被消去的是源 \(i\) 的因子，通常不能交换 \(i,j\)。
\(J_0=0\) 时此式精确恢复已接受的 UTH 公式。
不同叶的 \(d_i\) 不必同号，仍有 \(g_{ij}\ge\pi\sqrt{x_ix_j}\)。
保留乘积展开中的非负项，得到

\[
 R_{ij}\ge4\mathfrak c x_ix_j
 \left[(E-1)\theta_i+
 E\sum_{l\ne i,j}x_l\frac{\theta_i}{\theta_l}\right].
\]

记完整有序叶和

\[
 \mathcal S=\sum_{i,j,l\ {\rm all\ distinct}}x_ix_jx_lq_iq_jq_l,\qquad
 \mathcal P=\sum_{i\ne j}\theta_i x_ix_jq_i^2q_j.
\]

按每个无序三叶集合分组，六个有向单项中的每个 \(\theta\) 在分子、
分母各出现两次。六项 AM–GM 给

\[
 \sum_{i\ne j}q_i^2q_jR_{ij}
 \ge4\mathfrak c(E-1)\mathcal P+4\mathfrak c E\mathcal S.
\]

重复叶槽只有 \((i,i,j)\) 存活，系数为 \(q_i^2q_j\)，没有额外因子三。
所有枢纽率和重复枢纽槽也保留；后者由一般图 RSC2 给出非负余项
\(E_{\rm hub}\)。完整枢纽交叉条目因此满足

\[
 K_{h_1h_2}(q)\ge
 \mathfrak c(4E-1)\mathcal S+
 4\mathfrak c(E-1)\mathcal P+E_{\rm hub}\ge0.
\]

当 \(n=2\) 时 \(\mathcal S=0\)；若 \(J_0>0\) 且至少两个叶率正，
\(\mathcal P>0\) 仍给严格正下界。这只是充分条件，没有分类全部零点。
由于 \(\pi,b,\mathfrak c,g\) 本身也随 \(J_0\) 变化，此余量不表示不同
\(J_0\) 模型之间的 \(K\) 单调性。

## 4. 原率恢复、所有根与完整源

UTH 已证明的任意 core 局部根转移允许枢纽边位于 core 中。
暂将待转移根率置零，只移去零源槽和非负根列槽；对应根列协方差为
\(\Pr(k\in D)E T^D_{xk}\ge0\)。在同一原图恢复全部根率后，
完整 \(K\) 对所有物理根逐项非负，等根由方差非负处理。

最后使用 CDF 原恒等式

\[
 F_kE_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 =6[(GD_q)^3F]_k-4(K(q)w)_k.
\]

完整 \(w\ge0\) 使最后项有利，\(GD_qF\le F\) 迭代三次给六界。
这里只除 \(F_k>0\)，没有要求 \(q_k>0\)。
保留费用非负来自原条目乘积，没有假设删除差矩阵为 PSD。

## 5. 度三根转移的两个精确边界

等耦合 \(J>0\) 的度三根，设 \(u=\tanh J\)。固定三个邻点时的条件均值为

\[
 E[\sigma_r\mid\sigma_1,\sigma_2,\sigma_3]
 =\frac{u(1+u^2)}{1+3u^2}(\sigma_1+\sigma_2+\sigma_3)
 -\frac{2u^3}{1+3u^2}\sigma_1\sigma_2\sigma_3.
\]

非零三自旋项使两个邻点时的纯线性转移不能直接照搬。
如果一个邻点已删除、根仍保留，求和根自旋又产生剩余邻点间的正有效边

\[
 J_{\rm eff}=\frac12\log\frac{\cosh(A+B)}{\cosh(A-B)}>0,
 \qquad \tanh J_{\rm eff}=\tanh A\,\tanh B.
\]

根被删除时不存在这条新增边，所以原 pendant 的固定 core 权论证也不能直接照搬。
这两条是方法边界，不是完整 \(K\) 的负号反例。

## 6. 接受范围、身份与未付部分

数学共同作者为 /root/resume_cdf_reception 与 /root，各0独立票。
/root/resume_slp_reception 在冻结后完成非作者、非盲完整独审，
实际最终 FULL 审稿253LF、证据321LF和外门175LF，PASS、0必修、新票1。
其旧 UTH/RSC2/CKG/CPD 审者与 MCS/STPL 作者关系已披露，旧票没有转移。

/root 已真实接收完整审稿、证据与审者门，签署接受主文68LF、证据176LF，
实际完整读回后形成作者外门166LF。发表整理者实际 FULL 读取这三件，
保留原票1，作者0，发表采用新增数学票0。七件合计76,959B、1,426LF，
原冻结五件未改；冻结稿中的历史 pending 由真实后续外门说明完成状态。

定理覆盖 \(J_0=0\)、零率、全零率和 \(n=2\)，但仍要求所有叶耦合严格正有限。
不包括负枢纽边、额外边、零叶耦合极限、一般 series-parallel 图、
任意 core 的全局矩阵符号，或裸六常数最优性。

原共同输出加权退出、未阻尼恢复、moving Hessian 和非线性余项仍未付。
三维临界一致估计、全部实网格、固定纯幂规范、全部实 Schwartz 测试、
唯一非高斯极限及 Schwinger/OS/clustering 与完整共形协变仍 **OPEN**。

## 7. 实际基线与可复核文件

第72批已实际发布至 a8ffec3c2919bdaf02d3731a3e12a7ed2c67cc55，
14件共451,660B在固定提交下原字节回读全等。本次重建 root/research/own
及 own 子目录树身份，确认实际基线与本地既有导航、直接来源一致。

- [冻结证明](../work/ferromagnetic-hub-edge-cubic-six.md)。
- [冻结来源](../work/ferromagnetic-hub-edge-cubic-six-source.json)。
- [作者冻结](../work/ferromagnetic-hub-edge-cubic-six-author-freeze.json)。
- [完整独审](../work/review-ferromagnetic-hub-edge-cubic-six.md)。
- [审稿证据](../work/review-ferromagnetic-hub-edge-cubic-six-evidence.json)。
- [真实作者接受](../work/ferromagnetic-hub-edge-cubic-six-author-acceptance.md)。
- [作者接收证据](../work/ferromagnetic-hub-edge-cubic-six-author-acceptance-evidence.json)。

[本批来源](../input/batch73-source.json)记录真实读深、三外门和准确来源映射；
[0票发表采用](../work/review-batch-73.md)只做接收、范围与字节核对；
[第72批实际回执](../input/batch72-publication-receipt.json)绑定上一批真实发布。

七件保留原字节，直接 UTH/CDF/RSC2、root 实际读取与末稿文字差异分别准确映射；
两份指令缓存与 canonical 各相差一个终止LF，未混称相同身份。
不递归展开无关祖先，不修改其他 unit 或共享根文件。

11新文件加3导航共14路径；本 unit 从1148 blobs/19目录/1167项变为
1159/19/1178，1145个旧非导航文件保持原身份。
保存后的实际全文读回和最终字节门另行完成，root提交前fresh读取最新main及
外层树并以非强制expected-SHA更新；远端成功另以实际回执记录。
