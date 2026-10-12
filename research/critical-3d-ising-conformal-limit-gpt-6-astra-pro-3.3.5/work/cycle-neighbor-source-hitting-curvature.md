# CNH-author-v1：单环上相邻源渠道的任意场命中曲率

作者：`/root/advance_matrix_marks`。日期：2026-10-12 UTC。

**状态：完整解析作者候选，尚待完整独立数学复审；0 张独审票、0 张采用票。** 新结论覆盖任意长度、任意有限正耦合的单环、任意独立有限 signed fields，以及一个明确的原 source-plus-vacuum 渠道：更新点的两个邻居分别作为根和 source endpoint。该渠道的每个非空集合命中标记曲率严格为正，原固定 B 条目与 fixed-D Gram 随之得到符号。本稿不声称其他 source 渠道、任意 full-source 混合或原 actual 平均已经解决。

## 1. 图、原渠道与定理

取简单单环，顶点顺序为
\[
r=v_0,v_1,\ldots,v_L=b,i,r,\qquad L\ge1.
\tag{CNH1}
\]
互补路径 \(r=v_0,\ldots,v_L=b\) 的耦合为 \(J_1,\ldots,J_L\)，两条更新边的耦合为
\[
u=J_{ri}>0,\qquad v=J_{ib}>0,\qquad K=u+v.
\]
所有耦合都有限且严格正。记 \(C_0=V\setminus\{i\}\)，它是从 \(r\) 到 \(b\) 的整个互补路径。场 \(h\in\mathbb R^V\) 的各坐标任意且有限。

原根是 \(r\)，原 source endpoint 固定为 \(b\)。本定理是这一原渠道的定理；没有将重复 source \(x=r\) 或其他 source \(x\) 假装包含在本结论内。对角 observer 标签及完整有序 Gram 的重复标签仍然保留。

对任意诱导域 \(D\) 用规范化分区
\[
Z_D(h)=2^{-|D|}\sum_{\sigma_D}
e^{\sum_{e\subset D}J_e\sigma_e+\sum_{z\in D}h_z\sigma_z},
\qquad Z_\varnothing=1,
\]
并写 \(G_{ab}=E_0\sigma_a\sigma_b\)。\(W_{br}(C)\) 是原两份 current 的完整连通权重，source 分别为 \((\{b,r\},\varnothing)\)，组件包含两个标记端点。原渠道及原 likelihood ratio 为
\[
Q_{br}(C)=\frac{W_{br}(C)Z_{V\setminus C}(0)^2}{G_{br}Z_V(0)^2},
\qquad
R_C(h)=\frac{Z_{V\setminus C}(h)/Z_{V\setminus C}(0)}{Z_V(h)/Z_V(0)}.
\tag{CNH2}
\]
原分母 \(G_{br}>0\)，且 \(Q_{br}(C)R_C^2=W_{br}(C)Z_{V\setminus C}(h)^2/[G_{br}Z_V(h)^2]\)。令 \(m_i=E_h\sigma_i\)，删域均值 \(m_i^C\) 在 \(C\) 上零延拓。固定标记的原曲率为
\[
\mathcal G_{br,i}^{\phi}(h)
=E_{Q_{br}}\!\left[R_C^2\phi(C)
  \{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}\right].
\tag{CNH3}
\]

**定理（命中标记）。** 对任何非空 \(P\subseteq V\)，令 \(\phi_P(C)=\mathbf1_{C\cap P\ne\varnothing}\)。在上述完整有限范围内，
\[
\mathcal G_{br,i}^{\phi_P}(h)>0.
\tag{CNH4}
\]
因此每个固定非负 coverage mark，即常数与有限个命中标记的非负线性组合，都有非负曲率；非零的这种表示在正耦合情形给严格正。这里“非零”是指常数系数正，或至少一个非空集合的命中系数正。

## 2. 唯一可能带负号的组件

若原组件 \(C\) 不含 \(i\)，它必须在删 \(i\) 后的路径中连通两个端点 \(r,b\)。这条路径是唯一的，故
\[
i\notin C\quad\Longrightarrow\quad C=C_0.
\tag{CNH5}
\]
反之 \(C_0\) 有正原权重。其 source current 在每条路径边上都为奇数，vacuum current 在每条边上都为偶数，且奇数 source current 已保证整个路径连通。因此
\[
W_0:=W_{br}(C_0)
=\prod_{\ell=1}^L\sinh J_\ell\cosh J_\ell>0.
\tag{CNH6}
\]
这一步直接对原两条 current 的各边无限级数求和，没有截断占据数。

把全分区按更新自旋拆开：
\[
Z_V(h)=Ae^{-h_i}+Be^{h_i}
=2\sqrt{AB}\cosh(h_i+\eta),\qquad
\eta=\tfrac12\log(B/A).
\tag{CNH7}
\]
这里 \(A=\tfrac12 Z_{C_0}(h-u\mathbf1_r-v\mathbf1_b)\)、\(B=\tfrac12 Z_{C_0}(h+u\mathbf1_r+v\mathbf1_b)\)，都严格正且与 \(h_i\) 无关。因而 \(m_i=\tanh(h_i+\eta)\)。

令 \(L_i(\sigma)=u\sigma_r+v\sigma_b\)。比值 \(B/A\) 是 \(e^{2L_i(\sigma)}\) 在权重正比于 \(e^{\mathrm{energy}_{C_0}+h_{C_0}\cdot\sigma-L_i(\sigma)}\) 的概率下的期望。所有自旋配置在有限耦合和有限场下都有正权重，所以
\[
e^{-2K}<B/A<e^{2K},\qquad |\eta|<K.
\tag{CNH8}
\]
此界不要求各场同号，也不使用无限钉边界作为物理输入。

对任意固定非负标记定义正组件分子
\[
M_\phi(h)=\sum_{C\ni i}W_{br}(C)\phi(C)Z_{V\setminus C}(h)^2.
\tag{CNH9}
\]
它与 \(h_i\) 无关。由 CNH5，原曲率只有一个可能的负组件；该组件的外部正是单点 \(i\)，故外部分区为 \(\cosh h_i\)、删域均值为 \(\tanh h_i\)。利用
\[
\cosh^2h_i\,[\tanh(h_i+\eta)-\tanh h_i]^2
=(1-m_i^2)\sinh^2\eta,
\]
得到精确恒等式
\[
\boxed{\displaystyle
\mathcal G_{br,i}^{\phi}(h)
=\frac{1-m_i^2}{G_{br}Z_V(h)^2}
  \left[M_\phi(h)-W_0\phi(C_0)\sinh^2\eta\right].}
\tag{CNH10}
\]
原外部分区平方、原 \(G_{br}\) 分母和 full-model 均值均保留。前因子严格正，但没有声称它对所有有限场有统一正下界。

## 3. 任意 signed fields 的正项下界

零场自旋翻转对称性给任意诱导域和任意实向量 \(h_D\)
\[
\frac{Z_D(h)}{Z_D(0)}
=E_{0,D}\cosh\!\left(\sum_{z\in D}h_z\sigma_z\right)\ge1.
\]
每个 CNH9 系数非负，故逐项有
\[
M_\phi(h)\ge M_\phi(0).
\tag{CNH11}
\]
这只是正组件分子的下界，没有给整个 \(U^\phi\)、其场导数或任何分母比值另立 domination 定理。

先取 singleton \(P=\{j\}\)，\(j\in C_0\)。于是 \(\phi_j(C_0)=1\)。记
\[
N_j(0)=\sum_C W_{br}(C)\phi_j(C)Z_{V\setminus C}(0)^2
=W_0+M_{\phi_j}(0).
\]
原零场 switching 恒等式精确给出
\[
N_j(0)=Z_V(0)^2G_{bj}G_{rj}.
\tag{CNH12}
\]

为明确这一步的原 law：在全图上给定总 current，把每条边的 copies 区分并分红蓝。原红边界是 \(\{b,r\}\)，蓝边界为空；事件 \(j\in C_r\) 等价于总 current 中 \(r\) 与 \(j\) 连通。在该事件上选定一条只依赖总 current 的 \(r-j\) 路径，交换其 copies 的红蓝颜色。此双射把红边界变为 \(\{b,j\}\)、蓝边界变为 \(\{r,j\}\)，反向使用同一路径。后一对 source currents 的 union 自动把 \(b,r,j\) 连通。每个总 current 的 factorial 权重配合颜色数不变，所以有
\[
G_{br}Z_V(0)^2E_{Q_{br}}\mathbf1_{j\in C}
=G_{bj}G_{rj}Z_V(0)^2.
\]
这正是 CNH12。若 \(j=r\) 或 \(j=b\)，恒等式由 \(G_{rr}=G_{bb}=1\) 直接退为常数标记质量身份，无需切换。该证明只在零场使用 switching；没有把右侧替换成任意场 covariance 乘积。

## 4. 单环高温式给出显式支付余量

写 \(j=v_k\)，\(0\le k\le L\)，并定义
\[
c=\prod_{\ell=1}^{k}\tanh J_\ell,\qquad
d=\prod_{\ell=k+1}^{L}\tanh J_\ell,\qquad
p=\tanh u\tanh v,
\]
其中空积为 1，故 \(c,d,p>0\)。令 \(C_{\rm path}=\prod_{\ell=1}^L\cosh^2J_\ell\)。单环的偶高温子图只有空图和全环；两点奇源子图是两条对应环弧，因此
\[
\begin{split}
Z_V(0)&=\left(\prod_{\ell=1}^L\cosh J_\ell\right)
             \cosh u\cosh v\,(1+cdp),\\
G_{rj}&=\frac{c+dp}{1+cdp},\qquad
G_{bj}=\frac{d+cp}{1+cdp},\qquad W_0=C_{\rm path}cd.
\end{split}
\tag{CNH13}
\]
端点 \(j=r,b\) 的公式同样成立，因空弧给单位相关函数。

将 CNH13 代入 CNH12，直接相乘得到
\[
\begin{split}
N_j(0)
&=C_{\rm path}\cosh^2u\cosh^2v\,
       \{cd(1+p^2)+p(c^2+d^2)\}\\
&=W_0\cosh^2(u+v)+\Delta_j,\\
\Delta_j
&=C_{\rm path}\cosh^2u\cosh^2v\,p(c-d)^2\ge0.
\end{split}
\tag{CNH14}
\]
第二行使用 \(\cosh(u+v)=\cosh u\cosh v(1+p)\)。等价地，所需比值不等式就是 \(c/d+d/c\ge2\)，但 CNH14 还保留了完整平方余量。

因此 \(M_{\phi_j}(0)=W_0\sinh^2K+\Delta_j\)。结合 CNH8、CNH10–11 得到
\[
\boxed{\displaystyle
\mathcal G_{br,i}^{\phi_j}(h)
\ge\frac{1-m_i^2}{G_{br}Z_V(h)^2}
\left[W_0\{\sinh^2K-\sinh^2\eta\}+\Delta_j\right]>0.}
\tag{CNH15}
\]
即使 \(c=d\) 使 \(\Delta_j=0\)，有限场的严格 \(|\eta|<K\) 仍支付所需严格正性。这里没有把场趋无穷时可能趋零的余量误写成全场统一正下界。

## 5. 任意命中集合与 coverage 正锥

若非空 \(P\) 命中 \(C_0\)，选 \(j\in P\cap C_0\)。则 \(\phi_P(C_0)=\phi_j(C_0)=1\)，且 \(M_{\phi_P}(h)\ge M_{\phi_j}(h)\)。CNH10 与 CNH15 直接给 \(\mathcal G^{\phi_P}\ge\mathcal G^{\phi_j}>0\)。这也可表述为两个命中标记之差非负、且只在含更新点的原组件上非零。

剩下的非空集合只能是 \(P=\{i\}\)。此时 \(\phi_P(C_0)=0\)，并且含全图的原 current 事件具有正权重，故 \(M_{\phi_P}(h)>0\)；CNH10 再给严格正性。常数标记等于 \(\phi_{\{r\}}\)。最后对固定标记的曲率作非负线性组合，证明 CNH4 和所述 coverage 正锥结论。

## 6. 原固定矩阵条目与完整有序 Gram

删根图 \(T=V\setminus\{r\}\) 是一条树路径。对 \(j,k\ne r\)，包括 \(j=k\)，设 \(P_{jk}\) 为其中唯一含端点路径，并令 \(\rho_{jk}=\prod_{e\in P_{jk}}\tanh J_e\)。对每个原组件 \(C\ni r\)，零场删域路径公式给
\[
b_C(j,k)=G_{jk}-G^{V\setminus C}_{jk}
=(G_{jk}-\rho_{jk})+\rho_{jk}\phi_{P_{jk}}(C).
\tag{CNH16}
\]
\(G_{jk}-\rho_{jk}\ge0\)：在全图高温偶子图上切换固定路径的每个子图，奇源权重至少是原偶源权重乘该路径的 \(\tanh\) 积。根条目只有非负常数 \(G_{jk}\)；对角非根条目恰为 \(\phi_j\)。这是原固定零场 deletion matrix，非 moving covariance，也不使用 PSD 次序。

对任意固定 \(q\ge0\)，原 \(B_C(j,k)=\sqrt{q_jq_k}\,b_C(j,k)\) 的曲率由 CNH4、CNH16 非负；若 \(q_jq_k>0\)，在本正耦合图和有限场上严格正。

固定原支持内的 \(D\ni r\)。原 Gram 为完整有序和
\[
g(C,D)=\sum_{j,k\in V}q_jq_k b_D(j,k)b_C(j,k).
\tag{CNH17}
\]
每个固定系数 \(q_jq_k b_D(j,k)\) 非负，将 CNH16 逐项代入给常数与命中标记的非负组合，故其原 \(Q_{br}\) 渠道曲率非负。若 \(q_r>0\)，根对角常数贡献 \(q_r^2\) 使其严格正。根行列、所有对角、两个非对角次序都保留。该完整 Gram 正锥结构仍归 root 先前已披露的作者侧贡献；本稿新增的是支付这些命中标记的 CNH4–15。

若固定整个单环拓扑而允许部分耦合降为零，对任何极限中仍为正的原渠道 \(G_{br}>0\)，非负结论由连续性保留。有限图的分区及 current 组件权重是有限场／有限耦合处连续的，原归一化分母仍正；可将每个零耦合加正 epsilon 后取极限。此延伸只声称非负，不保留正耦合情形的严格不等式。

## 7. 范围与来源

本结论的 source 限制是实质的：只有 \(i\) 的另一邻居 \(b\) 作为 source 时，删 \(i\) 后连接原端点才强制唯一组件 \(C_0\)。换成其他 source 后，CNH5 的唯一负组件性质通常消失。本稿未证明任意 full-source 权重下全部原渠道求和的结论，也未改变其原权重。

coverage 正锥不包括任意递增标记；命中标记的乘积不能由本文的非负组合结论自动支付。一般图 all-mark 曲率的 TMC 反例继续有效；全局固定标记 domination D 是另一个命题。本稿没有计算实际同输出 Gaussian-mixture 积分，没有删除 R_C^2R_D^2、N_CD 或 p_t^3 分母，没有新的 operator cap、moving matrix、第四张量或无限体积结论。三维非高斯共形完整目标仍 **OPEN**。

原 Q/R、零延拓均值与曲率接口采用 MCC3–9。本作者在本轮实际完整读取 canonical MCC 的 28–116 LF，在持续会话此前已全文读取 629 LF，实际来源记录见 THS source。新 SFE 作者侧稿 `singleton_side/singleton-forced-field-endpoint-reduction.md` 的 1–288 LF 及其 source 1–88 LF 在本轮均已全文读完、无截断；其中强制顶点场／半配分归约促成这里转向局部更新比值。CNH7–10 在本稿独立写出了所需特殊公式，CNH8 的严格界直接来自有限正权重平均，不调用尚未证明的 SFE 端点正性。

本稿的唯一负组件、零场 switching 加单环高温式的平方余量，以及任意场 singleton／命中正性，为本作者本轮新推导；SFE 是作者侧协作输入，0 张独审票。原森林矩阵与完整有序 Gram 结构的既有贡献按上节披露。没有新读外部论文，也没有文献优先性主张。

没有使用数学程序、浮点扫描或新的有限系数表证明本定理。所有新文件只在 `matrix_mark_research/general_field_followup/`；任何 Python 身份核查仅经 uv run。THS 正文、source、freeze、acceptance、review、证据及其他旧文件不改；不读 AGENTS2，不触其他 unit 或 GitHub。本稿尚待自己的完整独审，0 张独审票、0 张采用票。
