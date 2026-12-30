# 第七十五批：低度根归约、有限环与完整原三槽六界

Unit：**Ising 3.3.5**。日期：2026-10-13 UTC。
本批采用已完成真实root作者接收的 LDR 七件，发表采用新增数学票0。
以第74批真实发布及固定提交原字节回读为基线，不预记第75批远端成功。
原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 本批把一般有限图问题归约到什么

考虑任意有限简单无自环铁磁图，零外场、自由边界，耦合有限且非负。
零耦合边的 current 计数恒为0，删除这些边不改变原模型或组件实验。
以下度数与连通分量均指正耦合图，孤立物理点仍保留。划分

\[
 L=\{r:\deg(r)\le2\},\qquad H=\{r:\deg(r)\ge3\}.
\]

记原相关为 \(G\)，原完整整数 source-plus-vacuum 双 current 组件律为
\(Q_{ab}\)，删除组件后的零延拓相关为 \(T^D\)。全部原有限观察率
\(q\ge0\) 任意，暂不要求适配，定义完整有序三槽矩阵

\[
 K_{kx}(q)=\sum_{a,b,c}q_aq_bq_cG_{ab}^{\,2}
 \operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).
\]

本批证明如下等价性：

\[
 \bigl[K_{kx}(q)\ge0\ \ \forall q\ge0,\ k,x\in V\bigr]
 \quad\Longleftrightarrow\quad
 \bigl[K_{hx}(q)\ge0\ \ \forall q\ge0,\ h,x\in H\bigr].
\]

右侧是同一张原图、全部原率下的高度数根块，绝不是删除 \(L\) 后的诱导图。
定理本身没有证明一般图的这个高度数块非负。
\(K\) 的协方差矩阵结构给对称性和非负对角，本批不将 PSD 当作逐项正号。

## 2. 单个低度根可以对任意另一不同根转移

度0的根取零系数，度1的根与唯一邻点 \(v\) 的系数为
\(\alpha_{rv}=\tanh J\)。度2的两个不同邻点 \(u,v\)，边耦合为 \(A,B>0\)，令

\[
 \alpha_{ru}=\frac{\tanh(A+B)+\tanh(A-B)}2,\qquad
 \alpha_{rv}=\frac{\tanh(A+B)-\tanh(A-B)}2.
\]

这些系数非负，且每个固定有限模型都有
\(\lambda_r=\sum_v\alpha_{rv}<1\)。度2的行和恰为 \(\tanh(A+B)\)；
没有要求整个耦合族有统一的 \(1-\lambda_r\) 下界。

若 source \(a,b\) 和 column \(c\) 均避开 \(r\)，另一物理根 \(x\ne r\)
可以任意，包括邻点、source、column和高度数点。原同一个组件律下有

\[
 E T^D_{rc}=\sum_v\alpha_{rv}E T^D_{vc},\qquad
 E[T^D_{rc}T^D_{xc}]
 =\sum_v\alpha_{rv}E[T^D_{vc}T^D_{xc}],
\]
\[
 \operatorname{Cov}(T^D_{rc},T^D_{xc})
 =\sum_v\alpha_{rv}\operatorname{Cov}(T^D_{vc},T^D_{xc}).
\]

对度二根，两邻点都保留时使用同一互补图中的条件自旋均值；
都删除时相应相关为零。只删除 \(v\)、保留 \(u\) 时，固定其余 core currents：
根保留的完整偶数计数权为 \(\cosh^2A\)，根加入删除组件的权为
\(\sinh^2B\)。所以条件保留率满足

\[
 \eta=\frac{\cosh^2A}{\cosh^2A+\sinh^2B},
 \qquad\eta\tanh A=\alpha_{ru}.
\]

保留的根在互补图中只是接到 \(u\) 的无场悬叶。求和该自旋只乘配分常数，
其余 \(T^D_{xc}\) 和 \(T^D_{uc}\) 不随该悬叶是否保留而变化，
这就同时给均值和联合矩转移。另一单邻点分支交换 \(u,v\)。
此处不要求 \(x\) 与 \(r\) 同邻域，也不假设两个组件函数独立。
等根 \(x=r\) 单独按方差非负处理，不套用这条协方差等式。

## 3. 消去根率的原 raw 差恰好非负

令 \(q^{(r)}\) 只把原率 \(q_r\) 置零，其余不变。
若 \(q_r=0\)，所有有权 source/column 槽自动避开 \(r\)，逐槽转移给

\[
 K_{rx}(q)=\sum_v\alpha_{rv}K_{vx}(q)\qquad(x\ne r).
\]

邻点 \(v=x\) 时右侧保留非负对角 \(K_{xx}\)。
一般 \(q\) 与 \(q^{(r)}\) 的差中，source 含 \(r\) 的项因 \(T_r\) 整行零而消失，
剩下只有 \(c=r,\ a,b\ne r\)。保留指示 \(I=T^D_{rr}\) 与
\(Y=T^D_{xr}\) 满足 \(IY=Y\)，因此

\[
 \operatorname{Cov}(I,Y)=\Pr(r\in D)\,E T^D_{xr}\ge0.
\]

设原 raw 期望为 \(\widehat E_{ab}=G_{ab}E_{Q_{ab}}\)，零通道取零。
完整有序槽的差精确为

\[
 K_{rx}(q)-K_{rx}(q^{(r)})
 =q_r\sum_{a,b\ne r}q_aq_b
   (\widehat E_{ab}\mathbf1_{\{r\in D\}})
   (\widehat E_{ab}T^D_{xr})\ge0.
\]

系数就是原 \(q_r\)，没有额外重复槽因子。
物理重合 source、正偶数计数与所有原率均保留。
这只是触及 \(r\) 的这一行的比较，不是 \(K\) 全部条目的逐坐标单调性；
中间率仅用于证明，最终不替换原图、原源或原组件实验。

## 4. 严格次随机最大值原理与全率归纳

有限集合上的实数若满足
\(z_r=\sum_v\alpha_{rv}z_v\)，边界值非负、系数非负、行和小于1，
则内部不可能有负值：若负最小值为 \(m\)，达到它的行满足

\[
 m=z_r\ge\lambda_r m>m,
\]

矛盾。空内部、空边界、孤立点与不连通集合均包括。

假设同一原图的高度数根块对全部原率非负，按正低度率数
\(N(q)=|\{r\in L:q_r>0\}|\) 归纳。
起步时先处理高度数列，再以已得边界和非负对角处理低度列。
归纳步对每个正率低度根 \(r\) 使用 \(q^{(r)}\) 的全矩阵非负和前述行比较，
先控制所有触及这些根的条目。剩下零率低度行满足精确转移，
再分高度数列、低度列两阶段使用有限最大值原理。
对称性和方差对角补齐边界，最终覆盖所有根对。

对某个固定 \(q\)，一个更局部的充分条件是：高度数根块在有限率族
\(\{q^S:S\subseteq L\}\) 上均非负，其中 \(q^S\) 只将 \(S\) 内的率置零。
归纳只使用这个族。仅初始 \(q\) 的高度数块非负，尚不足以由此证明闭合。
证明没有做数学枚举或数值计算。

## 5. 何时高度数根块自动得到控制

原正耦合分量之间有精确分解

\[
 K_G(q)|_{C\times C}=K_C(q|_C),\qquad
 K_G(q)|_{C\times C'}=0\quad(C\ne C').
\]

跨分量根对的每个固定 column 至少有一个相关变量恒零；
source 组件在根所在分量外时，该分量相关确定不变。
source 跨分量则原 raw 通道为零。其余分量的 current 配分因子相消，
留下恰好是原分量实验。

因此，若每个正耦合分量至多有一个度至少3的顶点，
高度数根块同分量最多一个方差对角、跨分量为零，条件自动成立。
本批由此覆盖：

- 全部有限路径、孤立点和任意不均匀正耦合有限环；
- 多个简单环仅在一个顶点相交；
- 在同一公共顶点接有限条互不相交尾路径，以及上述分量的不交并。

向其他环点加枝可能产生额外高度数点，本推论不自动覆盖。
森林六界和 sharp6 保留 CDF 的原来源与优先权；
本稿不依赖 PLC 的附树闭合，也没有证明一般 series-parallel 图的完整符号。

## 6. 完整原源的所有适配根三阶六界

回到完整原源 \(w\ge0\)、\(F=Gw\) 和原适配 \(qF\le w\)。
记 \(A=\sqrt{D_q}G\sqrt{D_q}\)、\(B_D=\sqrt{D_q}(G-T^D)\sqrt{D_q}\)，
\(M_D=\operatorname{tr}B_D\)、\(\tau_D=\operatorname{tr}(B_D^2)\)、
\(J_D=\operatorname{tr}(AB_D^2)\)。CDF 原完整混合组件律恒等式给

\[
 F_kE_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 =6[(GD_q)^3F]_k-4[K(q)w]_k.
\]

在满足前述高度数块假设或单高度数分量条件的原图上，\(K\) 逐项非负。
\(GD_qF\le F\) 迭代三次，遂对每个 \(F_k>0\) 得

\[
 E_{Q_k}[M_D^3+3M_D\tau_D+2J_D]
 \le\frac{6[(GD_q)^3F]_k}{F_k}\le6,\qquad E_{Q_k}M_D^3\le6.
\]

允许 \(q_k=0\)；\(F_k=0\) 时只使用原 raw 等式，不进行除法。
retained 费用非负来自铁磁删除差的非负条目积，没有假设 \(B_D\) 为 PSD。
全部 source-free 观察块与最初 \(q,w,G,F,Q_k\) 保留，
不把新增环图族的裸六上界称为最优。

## 7. 审查、来源与未付部分

数学共同作者为 /root/resume_cdf_reception 与 /root，各0独立票。
/root/resume_slp_reception 未参与 LDR 形成，冻结后完成非盲完整非作者审查，
对 LD1–LD20、LD13a 和全部未编号陈述裁决 PASS、0必修、新票1。
旧 UTH/RSC2/CKG/CPD/HET 审者和 MCS/STPL 作者身份已披露，旧票不转移。
审者正文201LF、证据390LF、真实最后门108LF均已保存后实际全文读回。
root 已实际完整接收审稿、证据及审者门，签署接受正文62LF、证据171LF，
保存后实际FULL541077；作者门148LF保存后实际FULL4da498。
本整理者又实际FULL接受对和作者门9ce78a，七件共76,994B、1,462LF，
冻结五件未改。第74批真实基线已经核对，发表采用新增数学票0。

直接数学前提是 UTH 的局部 current 保留率、根率删项方法和 CDF 的原律与全源恒等式。
14个直接对象、12个原绑定节点与形成、审查文件的真实身份均已核对，
不递归展开无关祖先，不把 JSON 解析当作全文语义阅读。
冻结三件和其他既有稿件保持原样；本发表准备不读第74批数学形成稿。

一般图的高度数根块、一般图逐项符号、度3以上的转移、统一参数间隙仍未付。
原共同输出的正时间 Gram 退出、未阻尼恢复差和非线性预算仍未控制；
临界一致性、全部实网格、固定纯幂规范、唯一非高斯极限及完整共形协变仍 **OPEN**。
这些有限低度图结论不能替代三维立方晶格所需的估计。

## 8. 实际基线与可复核文件

第74批已实际发布至 aa54666e9613136a42686e816985ba0ebb0d3a8b，
14件共430,333B在固定提交下原字节回读全等。本次重建root/research/own
及own子目录树身份，实际基线与既有导航、直接来源一致。

- [冻结证明](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/low-degree-root-reduction-cubic-six.md)。
- [冻结来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/low-degree-root-reduction-cubic-six-source.json)。
- [作者冻结](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/low-degree-root-reduction-cubic-six-author-freeze.json)。
- [完整独审](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-low-degree-root-reduction-cubic-six.md)。
- [审稿证据](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-low-degree-root-reduction-cubic-six-evidence.json)。
- [真实作者接受](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/low-degree-root-reduction-cubic-six-author-acceptance.md)。
- [作者接收证据](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/low-degree-root-reduction-cubic-six-author-acceptance-evidence.json)。

[本批来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch75-source.json)记录真实读深、三外门及准确来源映射；
[0票发表采用](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-75.md)只做接收、范围与字节核对；
[第74批实际回执](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch74-publication-receipt.json)绑定上一批真实发布。

七件保留原字节。直接UTH七件与CDF正文、接受正文已有精确发布副本；
UTH作者门已有parsed全文表示，CDF作者门既有身份与本source新增parsed原内容分开记录。
root原形成读取控制准确嵌入，指令缓存各比canonical多一个终止LF，未混称相同身份。
不递归无关祖先，不修改其他unit或共享根文件。

11新文件加3导航共14路径；本unit由1170 blobs/19目录/1189项变为
1181/19/1200，1167个旧非导航文件保持原身份。
保存后的实际全文读回和最终字节门另行完成；root提交前fresh读取最新main与外层树，
以非强制expected-SHA更新保留其他unit。远端成功另以实际回执记录。
