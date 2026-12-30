# 第七十一批：不平衡两枢纽图的根转移与完整三槽六界

Unit：**Ising 3.3.5**。日期：2026-10-13 UTC。
本批采用已完成真实作者接收的 UTH 七件；发表采用新增数学票0。
原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

## 1. 本批支付的有限结论

本批把先前每叶两边等耦合的两枢纽图结论，推进到每条边都可不同的严格
有限 \(K_{2,n}\)。对叶 \(i\)，两边耦合 \(A_i,B_i\) 均严格正且有限，
同叶可以不相等，叶间也可以任意变化；\(n\ge2\)，没有额外边。
模型保持零外场、自由边界及原完整整数电流组件律。

对全部原有限非负率 \(q\ge0\)，完整有序三槽矩阵

\[
 K_{kx}(q)=\sum_{a,b,c}q_aq_bq_cG_{ab}^{\,2}
  \operatorname{Cov}_{D\sim Q_{ab}}(T^D_{kc},T^D_{xc})
\]

在所有物理根 \(k,x\) 上逐项非负。这里保留枢纽率、重复物理槽、
正偶数 current 计数以及源奇偶抵消后的物理根标记。

令完整原源 \(w\ge0\)、\(F=Gw\)，只在最终根结论使用原适配 \(qF\le w\)。
记 \(T^D\) 为零延拓的删除图相关，\(\beta^D=G-T^D\)，并令

\[
 A=\sqrt{D_q}G\sqrt{D_q},\quad B_D=\sqrt{D_q}\beta^D\sqrt{D_q},\quad
 M_D=\operatorname{tr}B_D,\quad\tau_D=\operatorname{tr}(B_D^2),\quad
 J_D=\operatorname{tr}(AB_D^2).
\]

对每个 \(F_k>0\)，包括 \(q_k=0\)，得到

\[
 E_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 \le \frac{6[(GD_q)^3F]_k}{F_k}\le6,
 \qquad E_{Q_k}M_D^3\le6.
\]

这是原完整源的固定根结论，不把原实验缩成有限个观察点，也不只是源平均界。
本批未证明该图族裸常数六最优。

## 2. 局部根转移为何允许任意其余 core

首先证明一个范围更宽的局部恒等式：待转移的不同根 \(r,s\) 各自仅有
两个相同枢纽邻点 \(h_1,h_2\)，其余有限铁磁 core 可以任意。
定义

\[
 s_v=\tanh(A_v+B_v),\quad d_v=\tanh(A_v-B_v),\quad
 a_v=(s_v+d_v)/2>0,\quad b_v=(s_v-d_v)/2>0.
\]

在源与列不等于这些待转移根的条件下，令

\[
 U_c=(T^D_{h_1c},T^D_{h_2c})^{\mathsf T},\qquad
 v_r=(a_r,b_r)^{\mathsf T}.
\]

同一个原 \(Q_{ab}\) 下有精确协方差转移

\[
 \operatorname{Cov}(T^D_{rc},T^D_{sc})
 =v_r^{\mathsf T}\operatorname{Cov}(U_c)v_s\quad(r\ne s).
\]

关键是恰有一个枢纽删除的分支。若 \(h_2\in D,h_1\notin D\)，
根保留与删除的原完整电流权分别为 \(\cosh^2 A_v\) 和 \(\sinh^2 B_v\)。
因此保留率乘剩余边相关 \(\tanh A_v\) 恰为 \(a_v\)。
不同根为不同 pendant，其局部状态在固定 core 电流后条件独立。
两枢纽都保留时使用固定枢纽自旋条件均值；都删除时对应列为零。

这不是整个组件律的正关联陈述。等根有额外条件方差，单独按方差非负处理。
一般 core 上也尚未支付两枢纽交叉条目的符号。

为恢复待转移根自身的观察率，证明暂置这些根率为零得到 \(q'\)。
删去的源槽使对应变量恒零；删去的根列槽贡献

\[
 \operatorname{Cov}(T^D_{kk},T^D_{xk})
 =\Pr(k\in D)E T^D_{xk}\ge0.
\]

所以 \(K_{kx}(q)\ge K_{kx}(q')\)。在 \(q'\) 的完整和中用局部转移，
就把不同根条目归结到同一原图的枢纽二乘二矩阵。最终结论仍为全部原 \(q\)。

## 3. 不平衡参数与有向重复槽公式

在严格 \(K_{2,n}\) 上，设

\[
 x_i=s_i^2-d_i^2>0,\quad\theta_i=1-d_i^2>x_i,\quad
 P_\pm=\prod_i\cosh(A_i\pm B_i),
\]
\[
 \pi=\frac{P_+}{P_++P_-},\quad b=\frac{P_-}{P_++P_-},\quad
 \mathfrak c=\pi^2b^2/4,\quad
 g_{ij}=\pi s_is_j+b d_id_j.
\]

这里 \(b\) 是枢纽异号概率参数，不是局部根系数 \(b_i\)。
完整 current 单枢纽分支给出全互异三叶槽的精确负项

\[
 g_{ij}^2\operatorname{Cov}_{Q_{ij}}(T^D_{h_1l},T^D_{h_2l})
 =-\mathfrak c\,x_ix_jx_l.
\]

重复叶源 \(i,i\)、列 \(j\) 的系数则是有向的：

\[
 R_{ij}=g_{ij}^2[\pi^2(1-s_i^2)-b^2(1-d_i^2)]
 =b^2\theta_i g_{ij}^2
  \left[\prod_{l\ne i}\left(1-\frac{x_l}{\theta_l}\right)^{-1}-1\right].
\]

被排除的是源索引 \(i\)，一般不能交换 \(i,j\)。当全部 \(A_i=B_i\)，
\(d_i=0,\theta_i=1\)，此式直接退化为已接受的 BTH 有向公式。

## 4. 六个有向项共同完成补偿

即使不同叶的 \(d_i\) 符号相反，仍有

\[
 g_{ij}\ge\pi(s_is_j-|d_id_j|)\ge\pi\sqrt{x_ix_j}.
\]

乘积展开只保留非负一次项给出

\[
 R_{ij}\ge4\mathfrak c\,x_ix_j
       \sum_{l\ne i,j}x_l\frac{\theta_i}{\theta_l}.
\]

不能逐项抹去参数比值。按无序三叶集合分组后，六个有向单项中的
每个 \(\theta\) 恰在分子、分母各出现两次；六项乘积为
\((q_iq_jq_l)^6\)。AM–GM 因而在保留全部不平衡参数时给出所需六项下界。
令 \(S=\sum_{i,j,l\text{ 全互异叶}}x_ix_jx_lq_iq_jq_l\)，于是

\[
 \sum_{i\ne j}q_i^2q_jR_{ij}\ge4\mathfrak c S,
\]
\[
 K_{h_1h_2}(q)
 =\sum_{i\ne j}q_i^2q_jR_{ij}-\mathfrak c S+E_{\rm hub}(q)
 \ge3\mathfrak c S+E_{\rm hub}(q)\ge0.
\]

重复叶槽只有 \((i,i,j)\) 存活，系数为 \(q_i^2q_j\)，没有额外因子三。
其余重复枢纽槽由一般图 RSC2 证明非负，组成完整 \(E_{\rm hub}\)。
至少三个叶率正时，全互异扇区单独仍严格负；结论依赖完整重复槽补偿。

## 5. 原完整源、边界与未付部分

CDF 原恒等式给出

\[
 F_kE_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 =6[(GD_q)^3F]_k-4(K(q)w)_k.
\]

完整条目非负与完整 \(w\ge0\) 使最后项有利。再用 \(GD_qF\le F\)
迭代三次，只除 \(F_k>0\)，得到本批六界。保留费用的非负来自条目乘积，
未假设删除差矩阵为 PSD。

零率及全零率均覆盖；\(n=2\) 的三叶和为空。有限模型的正分母足够，
不要求全图族统一正下界。图族定理仍要求每边耦合严格正；零耦合极限、
额外枢纽边或叶间边、任意 core 的枢纽符号和一般图完整 \(K\) 或 \(Kw\)
符号均未纳入本批。裸六常数的一般性与最优性仍未解决。

原共同输出正时间加权退出、moving Hessian 和非线性余项未付。
原三维全实网格、固定纯幂规范、全部实 Schwartz 测试、唯一非高斯极限、
Schwinger/OS/clustering 与完整共形结论仍 **OPEN**。

## 6. 审核身份与发表状态

数学共同作者为 `/root/resume_cdf_reception` 与 `/root`，各0独立票。
`/root/resume_slp_reception` 在未参与本稿形成的情况下完成了非盲完整独审，
实际最终读回审稿252LF、证据306LF和外门168LF，裁决 PASS、0必修、1张新票。
审者旧 MCS/STPL 作者和 RSC2/CKG/CPD 审者身份已披露，旧票未转移。

数学共同作者 `/root/resume_cdf_reception` 已实际全文接收审稿252LF、证据306LF
与审者外门168LF，随后签署接受主文91LF和证据300LF，实际完整读回后形成
作者外门163LF。本发表核对又实际完整读取了该接受对与作者门；保留原新审票1，
作者0、发表采用新增数学票0，未代签另一共同作者的新接收或阅读。
七件合计83,247B、1,676LF；原冻结五件未改。真实第70批提交
`8fc39845a3b08f474666d64ef302729731bd60d3` 的14件、437,530B固定 raw 回读全等，
作为本批实际基线。本稿未预记第71批远端成功。
冻结原件的历史 pending 保持原样，由实际后续外门说明完成情况。

最终文件保留七件原字节，绑定实际作者与审者外门，并准确映射 BTH 已发
七件、直接 CDF/RSC2 和指令缓存。只生成本 unit 的11新文件及3个导航变更；
不重复递归无关祖先描述符，不修改其他 unit。

## 7. 可复核文件与发表范围

- [冻结证明](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unbalanced-two-hub-root-transfer-cubic-six.md)。
- [冻结来源](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unbalanced-two-hub-root-transfer-cubic-six-source.json)。
- [作者冻结](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unbalanced-two-hub-root-transfer-cubic-six-author-freeze.json)。
- [完整独审](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-unbalanced-two-hub-root-transfer-cubic-six.md)。
- [审稿证据](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-unbalanced-two-hub-root-transfer-cubic-six-evidence.json)。
- [真实作者接受](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unbalanced-two-hub-root-transfer-cubic-six-author-acceptance.md)。
- [作者接收证据](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/unbalanced-two-hub-root-transfer-cubic-six-author-acceptance-evidence.json)。

[本批来源](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch71-source.json)记录实际读深、外门及准确来源映射；
[0票发表采用](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-71.md)只做接收、范围与字节核对；
[第70批实际回执](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch70-publication-receipt.json)绑定上一批真实发布。

本批11新文件加3导航共14路径。本 unit 由1126 blobs/19目录/1145项变为
1137/19/1156，1123个旧非导航文件保持原身份。最新 main 与外层树由 root
提交前重新读取，以非强制 expected-SHA 更新保留其他 unit 和共享根条目。
本地最终全文读回与字节门在保存后实际执行，远端成功另以实际回执记录。
