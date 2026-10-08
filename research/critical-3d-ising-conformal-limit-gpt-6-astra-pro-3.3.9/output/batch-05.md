# 第五批：真实温度窗口、空间簇形状与额外真空代价

**Unit：Ising 3.3.9。协调：Lacia。研究日期：2026-10-09（Asia/Shanghai）。**

## 结论与题面边界

**完整的三维临界 Ising 非高斯共形标度极限仍未证明，也没有被本批否定。** 本批取得了独立的原模型尺度控制：真实温度变化的误差由临界截断磁化率控制，并可同时转移整个场、所有固定 Schwartz 混合矩及真实局域磁化响应。几何方面，证明了特定四瓣正源的方差不能趋于全部集中在一个物理 FK 簇；重构了原标记双电流的纯桥式二点占据界；把独立完整电流分量相交与四阶亏损之间的差写成精确的额外真空扩张代价。

这些结果仍缺少一个在增长临界自由盒上保持正数的四阶幅度或有界规范首零点输入。四瓣簇形状定理给的是**单簇方差残差下界**，并没有给出该正幅度。首零点随耦合增强而内移的来源链也尚未修复，因此本批另存的常数深度零点转移是明确的条件命题。

本批再次完整阅读 [ENTRY](../ENTRY.md)、[完整题面](../input/problem.md) 和 [输入说明](../input/README.md)。目标仍是最近邻、单位耦合、零场、临界温度下题面指定的无限自由态，固定常数与固定纯幂归一化，全部实数网格 \(a\downarrow0\)，所有实 Schwartz 混合矩，非高斯性、OS 条件与聚类、分离点光滑核、精确二点归一化以及包括特殊共形变换的全部 Möbius 协变。下文用真实方差作中间比较，不替换题面的归一化。

## 1. 原模型的真实温度转移窗口

固定非零 \(f\ge0\)、\(f\in C_c^\infty(\mathbb R^3)\)，令

\[
M_N=\sum_x f(x/N)\sigma_x,\qquad
V_N=\langle M_N^2\rangle_{\beta_c},\qquad
\chi_n=\sum_{x\in\Lambda_n}\langle\sigma_0\sigma_x\rangle_{\beta_c},
\quad n=\lceil N\rceil .
\]

所有 \(\chi_n\) 均为原临界零场量。用 \(v_{N,R}(\beta)\) 表示同一源在真实有限自由盒 \(\Lambda_R\)、真实逆温度 \(0\le\beta\le\beta_c\) 下的方差。新尺度参数是

\[
s_N(\beta)=(\beta_c-\beta)\chi_{\lceil N\rceil}.
\]

对全部充分大的实数 \(N\)，全部整数 \(R\ge L_fN\)，证明了

\[
0\le d_{N,R}(\beta)
:=1-\frac{v_{N,R}(\beta)}{V_N}
\le
\min\left\{1,\,
C_f\left[\frac NR+s_N(\beta)\frac RN\right]\right\}.
\tag{B5.1}
\]

这里第一项是已经审查通过的临界自由边界损失；第二项来自本批对每条真实物理边耦合的插值。它不涉及源平方倾斜 \(e^{\lambda M^2}\)，也没有把正磁场的 FK 法则固定在零场。

### 1.1 为何温度代价只随外半径线性增长

写 \(F_N(u)=\sum_xG_c(u,x)f(x/N)\)。原有 MMS 与 sliding infrared 输入给出

\[
F_N(u)\le C_f\chi_n(1+|u|_\infty/N)^{-1},
\qquad
\sum_{u\in\Lambda_R}F_N(u)^2
\le C_fN^2R\chi_n^2.
\tag{B5.2}
\]

第二式把近源区域与远处整数壳层分别求和；外半径只出现一次。有限图真实温度导数为

\[
\partial_{J_{uv}}\operatorname{Var}(M)
=2F_uF_v+\kappa_4(M,M,\sigma_u,\sigma_v)
\in[0,2F_uF_v].
\]

积分并用格点度数为六以及 \(V_N\asymp_f N^3\chi_n\)，恰得到 (B5.1) 的 \(s_NR/N\)。初步算子范数估计会多损失一个 \(R/N\)，本批保留了改进所需的显式卷积证明。[完整证明：TS6–TS14](../work/thermal-scale.md)。

优化辅助半径 \(R\asymp N/\sqrt{s_N}\)，然后使用自由体积单调性，得到原无限自由态之间的比较

\[
0\le1-\frac{V_N(\beta)}{V_N(\beta_c)}
\le\min\{1,C_f\sqrt{s_N(\beta)}\}.
\tag{B5.3}
\]

因此

\[
(\beta_c-\beta(N))\chi_{\lceil N\rceil}\longrightarrow0
\tag{B5.4}
\]

是一个已经证明的充分转移窗口。由 \(\chi_n\le Cn^2\)，较易使用的条件
\((\beta_c-\beta(N))N^2\to0\) 也足够。没有从中识别热指数、最优窗口或相关长度的交叉尺度。

### 1.2 整个场与真实磁化响应

以固定正参考探针的临界方差 \(\Gamma_N^2\asymp N^3\chi_n\) 为共同归一化，令

\[
X_N^\beta=\Gamma_N^{-1}\sum_x\sigma_x^\beta\delta_{x/N},
\qquad
\|T\|_{\mathcal H_q}
=\|\rho T\|_{H^{-q}},
\quad
\rho(u)=(1+|u|^2)^{-2},\quad q>3/2.
\]

本批构造**同一个适用于全部探针的场耦合**，满足

\[
W_{2,\mathcal H_q}^2
\bigl(\mathcal L(X_N^{\beta_c}),\mathcal L(X_N^\beta)\bigr)
\le C_q\min\{1,\sqrt{s_N}\}.
\tag{B5.5}
\]

有限自由盒比较保留右侧 \(C_q[N/R+s_NR/N]\)。非紧支撑包络的卷积、统一尾部以及固定 \(N,\beta,R\) 后的外体积极限均单独处理，不能以只适用于一个正源的标量着色代替。

所有固定有符号 Schwartz 混合矩、联合整生成函数及其固定阶导数因而具有 \(O(s_N^{1/4})\) 的转移率。对固定实 Schwartz 源 \(g\)，真正的局域倾斜

\[
\frac{d\mu^{\beta,g}_N}{d\mu^\beta_N}
=
\frac{\exp[X_N^\beta(g)]}
{\langle\exp[X_N^\beta(g)]\rangle_\beta}
\]

下的固定响应矩也有同样转移率。这里没有包括在不断扩大的物理区域上保持常数的均匀场。若其中一个全实数尺度场族已收敛，另一个在 (B5.4) 内有相同极限；这没有证明两者本来就收敛，更没有证明 \(\Gamma_N\) 的纯幂渐近。[完整证明：TS15–TS25](../work/thermal-scale.md)。

### 1.3 复磁场比较的更小标量误差

对同一正源的有序耦合模型，分别规范化为方差一，设相对方差损失为 \(d\)。本批用 FK martingale 耦合的非负 call-function 差，证明每个固定复圆盘上的显式界

\[
\sup_{|z|\le T}|L_+(z)-L_-(z)|
\le\mathcal E_T(d),
\quad
\mathcal E_T(d)
=\frac52T^2d
\exp\left[T^2+T\sqrt{2\log(2/d)}\right],
\tag{B5.6}
\]

\(\mathcal E_T(0)=0\)。纯虚轴仍有更尖的
\(|\varphi_+(t)-\varphi_-(t)|\le t^2d\)，四阶亏损差仍由
\(\Psi(d)=12d[1+\log(2/d)]\) 控制。

圆盘界对实际 \(d\) 成立；显示式并非在整个 \(0<d\le1\) 上单调。代入尺度上界时使用
\(\mathcal E_T(d)\le C_{T,\varepsilon}d^{1-\varepsilon}\)，而不是无条件把 \(d\) 换成一个较大的数。由 (B5.3)，每个固定 \(T\) 和 \(0<\eta<1/2\) 得到

\[
|L_{\beta_c}-L_\beta|
=O_{f,T,\eta}(s_N^{1/2-\eta}),
\tag{B5.7}
\]

同样控制每个固定、分别按真实方差规范化的标量磁化响应。证明的通用部分为 [CR23–CR28](../work/complement-response.md)，原温度应用及归一化修正在 [TS26–TS33](../work/thermal-scale.md)。这一改进减少转移损失，本身不产生复零点或非线性响应的正余量。

## 2. 四瓣正源的单簇方差残差必须为正

本批选定一个带平台、在有符号坐标置换下不变的非负光滑紧支撑 bump \(g\)。四个中心为
\(\pm De_1,\pm De_2\)，其中 \(D\) 是一次固定的充分大常数，令

\[
f_D(u)=\sum_{q\in\{\pm De_1,\pm De_2\}}g(u-q).
\]

先固定 \(D\)，再固定充分深的 \(L\)。对源 \(f_D(x/N)\)，记物理零场 FK 簇质量为
\(W_C=\sum_{x\in C}f_D(x/N)\)，该模型真实方差为 \(V_H\)。证明了

\[
\boxed{\quad
1-\frac{E_{\phi_H}\max_CW_C^2}{V_H}>
\frac1{1024}.
\quad}
\tag{B5.8}
\]

它对题面无限临界自由态及所有真实有限自由盒
\(H=\Lambda_R,\ R\ge LN\) 成立，且对全部充分大的实数 \(N\) 一致。\(D,L\) 的有限性有解析证明，没有给出数值盒尺寸。非整数的源中心 \(qN\) 由精确的格点旋转与反射对称处理，没有假定非整数格点平移不变性。[完整证明：FS1–FS30](../work/fk-shape.md)。

### 2.1 有效机制是共同簇形状与混合四阶矩

更一般地，对 \(m\) 个分别方差一的正源 \(X_i\)，若每对相关系数
\(\rho_{ij}\le\rho<1/2\)，保留**同一个**边配置可测物理簇，舍弃的总源方差比例为 \(r\)，则

\[
K_{\mathrm{sum}}\ge
\frac{3(m-1)}m
\frac{(1-\rho)(1-2\rho)}
{[1+(m-1)\rho]^2}
-\Psi(r).
\tag{B5.9}
\]

共同簇的不同源投影 \(Z_i=A_i\varepsilon\) 使用同一公平符号。四阶公平着色展开和普通 Lebowitz 不等式给出

\[
E Z_i^2Z_j^2
\le\sqrt{E Z_i^3Z_j\,E Z_iZ_j^3}
\le3\rho_{ij}.
\]

这与低相关 Gaussian Wick 张量的 \(1+2\rho_{ij}^2\) 项形成确定差异。全部混合误差只支付一次总源的 \(\Psi(r)\)，没有按探针对数重复支付。

取 \(m=4,\rho=1/1000\)，(B5.9) 的第一项大于 \(17/8\)。因任意方差一变量都有 \(K_{\mathrm{sum}}\le2\)，必须有 \(\Psi(r)>1/8\)。而
\(\Psi(1/1024)<27/256<1/8\)，得到 (B5.8)。空间相关系数由原尺度界独立控制：

\[
\rho^\infty_{ij,N}\le A_g/D,\qquad
\rho^{\mathrm f}_{ij,N,R}\le2A_g/D.
\]

这里不需要挑选好尺度或输入临界指数。

### 2.2 这一正残差为何尚未给出非高斯性

(B5.8) 排除了这一个合法固定源的“单个簇渐近携带全部源方差”假设。剩余方差可以分散在很多小簇中，尚不能推出第二个宏观簇，也不能从特征函数误差的上界倒推其严格下界。

两瓣版本保留了一个明确条件证书。对反射相关的两个 bump，在同一最终自由盒族中，若相关系数 \(\rho\le1/4\)、边界方差损失 \(\delta\le1/1024\)，并另外证明单簇残差 \(r\le1/1024\)，则

\[
K_\infty\ge\frac{477}{3200},
\qquad y_{1,\infty}\le\frac{80}{\sqrt{159}}.
\tag{B5.10}
\]

相关系数和边界预算已独立完成；尚缺的是同一盒族中的残差**上界**。四瓣定理给的下界不能替代它。此前已采用的完全图高斯质量补偿例继续有效，本批没有重复计算该反例。

## 3. 原双电流的纯桥式占据界

在任意有限零场铁磁图 \(H\)，固定非零源 \(w\ge0\)，记
\(G=G_H,\ F=Gw,\ V=w^TGw\)。本批始终使用原标记法则

\[
\pi(a,b)=\frac{w_aw_bG_{ab}}V,
\]

再独立抽取边界为 \(a\triangle b\) 和空集的两条电流，取包含保留标记 \(a\) 的**完整并流分量** \(K\)。\(a=b\) 时仍保留该物理顶点。

从 Aizenman–Fernández 1986 年 Lemma 5.4 的分量因子化出发，补全有限图、非均匀源与重复标记处理，得到

\[
\boxed{\quad
\frac{G_{zt}F_zF_t}{V}
\le Q(z,t\in K)
\le\frac{2G_{zt}F_zF_t}{V}.
\quad}
\tag{B5.11}
\]

这是对上一批二点占据上界的实质加强：纯桥项现有完整证明，不再需要额外的 \(G_{zt}^2\) 上界项。上、下界均是同一原法则；没有对有源电流假定 FKG。[有限重构及来源边界：CR1–CR7](../work/complement-response.md)；[原文](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)，printed pp. 428–429。

对原临界紧支撑源 \(w_N=f(\cdot/N)\)，在充分深的真实有限自由盒中，本批因此证明

\[
E_QW_K\asymp_f\chi_n,\qquad
E_QW_K^2\asymp_f\chi_n^2,\qquad
Q(W_K\ge c_f\chi_n)\ge c_f.
\tag{B5.12}
\]

这提供了**电流分量自身质量尺度上的正概率**。但

\[
E_Q(W_K/\sqrt V)^2
\asymp_f\frac{\chi_n}{N^3}\le C_f/N,
\]

所以该质量尚处于整个磁化标准差以下。它不是一个固定规范磁化幅度。

若 \(K,K'\) 独立同服 \(Q\)，相交质量的二阶方法还给出

\[
(Q\otimes Q)(K\cap K'\ne\varnothing)
\ge c_f\frac{\chi_n^2}
{N^3B_{\lceil2sN\rceil}},
\quad
B_m=\sum_{x\in\Lambda_m}G_c(0,x)^2,
\tag{B5.13}
\]

其中 \(\operatorname{supp}f\subset[-s,s]^3\)。该比值没有被证明有统一正下界；即便交叠已获下界，还必须处理下一节的比较方向。

## 4. 独立完整分量交叠的准确余项

再独立取一对无源电流，令 \(\mathcal C(A)\) 为它们所有与 \(A\) 相交的完整分量之并，含 \(A\) 中孤立点。这是一次真空扩大操作，不是与原电流交替闭包。

本批证明了任意有限图上的精确恒等式

\[
\boxed{\quad
I_w:=P(K\cap K'\ne\varnothing)
=\frac{K_4(w)}2+\mathcal R_w,
\qquad
\mathcal R_w=
E_{Q,\mathrm{vac}}
\frac{V_{H\setminus K}(w)
-V_{H\setminus\mathcal C(K)}(w)}{V_H(w)}
\ge0.
\quad}
\tag{B5.14}
\]

关键中间式是确定集合 \(A\) 的规避概率

\[
Q(K\cap A=\varnothing)
=E_{\mathrm{vac}}
\frac{V_{H\setminus\mathcal C(A)}(w)}{V_H(w)}.
\tag{B5.15}
\]

完整分量因子化保留所有有序标记和删点后的对角项。由此，“把独立交叠下界变成四阶亏损下界”所需的反向比较
\(I_w\le C K_4(w)\)，恰等价于

\[
\mathcal R_w\le(C-\tfrac12)K_4(w).
\tag{B5.16}
\]

本批既没有证明，也没有反驳这个**同源平均**命题。以往 ADC 的 disentangling 方向为 \(K_4/2\le I_w\)，不足以完成所需推断。[完整新证明：CO2–CO12](../work/current-overlap.md)；[原始方向：ADC §3.2、Appendix A.1](https://arxiv.org/html/1912.07973v4)。

### 4.1 固定四标记的反向比较确实失败

在固定 \(J>0\) 的长路径上，取两端相邻标记对，中间相距 \(\ell\) 条边，令 \(p=\tanh^2J\)。两条有源电流在同一并流中接通的概率是 \(p^\ell\)；各自额外加入独立真空后，两个独立完整分量相交的概率恰为

\[
p^\ell[1+\ell(1-p)].
\tag{B5.17}
\]

比值随 \(\ell\) 发散。在两个不同的两点正源法则下，该障碍仍成立，完整计算还保留了两个终端额外边的贡献。因此先逐组固定四标记证明统一反向比较、再求和的捷径行不通。

这个路径不是题面的完整三维自由盒；把两端源相加为同一源后，规范四阶亏损趋于
\((1+3\tanh J)/[2(1+\tanh J)]>0\)。所以该反例没有反驳 (B5.16)，更没有反驳原三维临界问题。[CO13–CO22](../work/current-overlap.md)。

### 4.2 与相邻 unit 的新部分比较如何衔接

低频复查了 3.3.1 的全实数尺度 native capacity 稿及其直接依据 3.3.3 的正电流分量证明。对同一 \(w,H\)，它们的底层原标记实验与本 unit 相同；不同的是观察对象：

\[
S\subseteq T\subseteq K,
\]

\(S\) 是第一条电流的奇边分量，\(T\) 是第一条电流的正支撑分量，\(K\) 才是双电流完整分量。直接核对并重构的有限部分比较为

\[
P(T\cap K'\ne\varnothing)
\le K_4-\frac{K_4^2}{4}.
\tag{B5.18}
\]

扩展到 \(K\) 时仍多出
\(P(K\cap K'\ne\varnothing,\ T\cap K'=\varnothing)\)。原文明确保留了这个缺口。这个事件差项与 (B5.14) 的额外真空扩张方差代价是两种不同分解，不能直接等同。新的 native capacity 量级阈值也允许随尺度趋零，预测容量与删图损失不是同一个泛函，不能替换 (B5.16) 或剩余区域响应的下界。读取范围、不可移用的部分与精确 blob 均见 [补充来源记录](../msg/late-intake-05.md)。

## 5. 剩余区域响应与两接触机制

上一批已经证明，原 \(K\) 及宽度 \(r=o(\sqrt N)\) 的管状邻域直接覆盖的协方差加权源质量趋零。本批把这个定位推广到**远离该管的实际源响应**。

令 \(P=K^{[r]}\)，只保留远源 \(w\mathbf1_{P^c}\)，记它因删除 \(K\) 所失去的方差为
\(\mathcal V_K(P)\)。删的仍是 \(K\)，不是整个 \(P\)。则

\[
2J_H\le
K_4-2E_Q\mathcal V_K(K^{[r]})/V
\le4E_Qp(K^{[r]}),
\tag{B5.19}
\]

其中 \(p_z=w_zF_z/V\)，\(J_H=E_Qp(K)\)，并有
\(E_Qp(K^{[r]})\le C_f(r^2\chi_n/N^3+r^3/N^3)\)。
在真实 \(h=t/\sqrt V\) 下，相应剩余源压力表达式与规范化磁化方差亏损之差，至多为 \(2t^2E_Qp(K^{[r]})\)。证明只作实际源强度插值，保留每个场的真正归一化。[CR14–CR16](../work/complement-response.md)；管质量界沿用 [DG24](../work/deletion-geometry.md)。

对确定删集 \(A\) 与剩余图 \(B=H\setminus A\)，本批还保留一个精确有限机制：若每个 \(A\) 内部连通分量只接到 \(B\) 的一个顶点，零场积分掉 \(A\) 对整个 \(B\) 自旋边缘法则没有影响。至少两个不同接触点才可能产生剩余区域响应。

只留两条跨边 \((a,b),(a',b')\)，其中 \(b\ne b'\)，令

\[
q=\tanh J_{ab}\,\tanh J_{a'b'}\,G_A(a,a')<1.
\]

积分掉 \(A\) 恰在 \(b,b'\) 之间产生有效耦合 \(\operatorname{atanh}q\)，并得到真正的删图剩余项下界

\[
\operatorname{Rem}_A(u)\ge
\frac{q}{1+qG_B(b,b')}
\operatorname{Cov}_B(M_u^2,\sigma_b\sigma_{b'}).
\tag{B5.20}
\]

单条这样的通道规范化后至多 \(C_f\chi_n/N^3\to0\)。如何对大量接触通道求得不被相互作用抵消的总下界，仍是下一步任务。跨边二阶 Taylor 项不自动是全幅度下界；三点路径的精确
\(2\tanh^2(sJ)=2J^2s^2-\frac43J^4s^4+\cdots\) 已记录该障碍。剩余协方差差矩阵的对角为零、非零时不定，也排除了直接假设 Loewner 正序的捷径。[CR17–CR22](../work/complement-response.md)。

## 6. 首零点来源链与保留的条件收益

继续核对的新线索是 Hou–Jiang–Newman 的零点运动论文。其一般图第一零点运动方向引用 Camia–Jiang–Newman；直接重读 CJN 发现，其 Theorem 2 已涵盖任意非负权重，包含零权重，因此不需要另造有理权重或强耦合 clone 扩张。

真正未解决的是其证明依赖的高阶 Ursell 耦合单调性及辅助组合归纳。Borgnia–Chung–Shapiro 的 Appendix A 给出的反例针对任意约束版本的辅助命题；根协调直接核对了相关定义、反例和收缩越出归纳类的步骤。**该反例没有否定原始首零点结论或全部主定理。** 本批也没有把另一篇重复引用同一来源的论文当作独立修复。[完整来源链与条件证明](../work/zero-order-transfer.md)。

若将来独立建立固定非负源下的原始零点次序
\[
J\le J'\ \Longrightarrow\
\rho_1(J';w)\le\rho_1(J;w),
\tag{RO}
\]
则对小模型方差 \(v\)、大模型方差 \(V\)、\(q=v/V\)，立即有

\[
y_{1,+}\le q^{-1/2}y_{1,-},
\qquad
y_{1,-}\le T\ \Longrightarrow\
K_{4,+}\ge12q^2/T^4.
\tag{B5.21}
\]

本批完整保存了固定源外体积极限与重零点情形的证明。例如 \(q\ge1/2\) 会给
\(K_{4,+}\ge3/T^4\)，所需边界深度不再随 \(T\) 增长。**这些是以 (RO) 为前提的收益，目前不替代第四批无条件的 \(T^4\log T\) 深度预算。** 新温度窗口能控制 \(q\)，尚未证明 (RO) 或附近亚临界模型的有界规范首零点。

## 7. 复核、失败记录与下一批入口

五份证明稿均有完整、角色透明的非作者审查：[温度尺度](../msg/review-thermal-scale.md)、[FK 形状](../msg/review-fk-shape.md)、[剩余区域响应](../msg/review-complement-response.md)、[电流交叠](../msg/review-current-overlap.md)、[条件零点转移](../msg/review-zero-order-transfer.md)。stop-loss 的热分支协作核对单独标为合作核对，不重复计作不知情独立审查。完整装配记录见 [批次审查](../msg/review-batch-05.md)，原始证据及读取界限见 [来源记录](../msg/intake-05.md) 与 [来源索引](../input/source-05.json)。

本批没有运行新的数学测试、随机图扫描、模拟或重跑旧校准。有限路径和常数比较均解析复算；字节数、摘要与 Git blob 检查只作文件身份及发布核对。旧文件、其他 unit 和并发任务成果均按基线保留，发布采用真实最新父提交及非强制更新。

下一批优先级由本批证据决定：

1. **主方向：大量双接触导致的真实剩余区域响应。** 从 (B5.20) 的单通道精确公式出发，寻求在原 \(Q\) 平均下可累加的下界，或直接控制 (B5.14) 的额外真空代价。完整分量交叠的反向比较必须在同源平均层面处理，不能再依赖已失败的固定四标记常数比较。
2. **并行方向：真实多簇空间形状与相位。** 已有固定四瓣源的全部实数尺度低相关性和单簇残差下界。继续寻找带有补偿项控制的多簇四阶张量或严格相位余量；不再把最大质量本身当成充分证书。
3. **保留入口：温度窗口中的有限零点证书及首零点独立次序。** 任何在 (B5.4) 内、同一最终自由盒族上得到的有限非线性余量，现可通过已证明的温度、边界与整函数预算转回临界原态。只有发现新的独立证明或修复来源时才重新投入 (RO) 方向，避免重复核查同一引用链。

即使下一步取得正四阶幅度，题面剩余的固定纯幂渐近、唯一的全实数尺度极限、全部 OS/聚类条件、分离点正则性及完整 Möbius 协变仍需分别证明。它们没有被有限图响应或当前转移定理自动解决。
