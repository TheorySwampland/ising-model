# 真正单 current 的占据：删域响应下界与增强比较的边界

2026-10-07。第五批研究。下文是有限图上的完整证明、一个定量反例和有限图精确检查；未证明固定三维最近邻临界 Ising 的宏观占据下界，亦未证明原题的非高斯标度极限。本文不修改其他 unit。`current-intersection.md` 的增强簇一阶、二阶矩和单簇待证输入 H 已另行独立复核。

## 1. 可用增量及其范围

增强 current 的访问公式不直接适用于单 current。本稿给出一个可以完全留在真实单 current 中的下界：

\[
\boxed{\quad
\mathbb P_G^{ab}\big[C_n(a)\cap D\ne\varnothing\big]
\ge 1-\frac{G_{ab}^{G\setminus D}}{G_{ab}^{G}},
\qquad D\cap\{a,b\}=\varnothing.
\quad}
\tag{1.1}
\]

这里右侧是**实际删域造成的二点函数相对损失**。对于一条边 \(e=\{u,v\}\)，还能直接写成物理能量响应：

\[
\boxed{\quad
\min\{h_{ab}(u),h_{ab}(v)\}
\ge 1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^{G}}
=\frac{\sinh K_e}{\cosh K_e-\sinh K_e G_{uv}}
\left(\frac{G_{abuv}}{G_{ab}}-G_{uv}\right).
\quad}
\tag{1.2}
\]

实际上，(1.2) 的左侧可加强为该边在真实源簇中开启的概率，见 (5.6a)。两式均不需要 current 的 FKG 性质。证明只用真正源簇外部的无源分解，以及原 Ising 的 GKS 不等式。

这些下界把一部分占据问题变为具体的删域或局部温度响应问题；目前仍没有把右侧证明成所需的宏观量级。另一方面，一条树枝就给出

\[
\frac{h_{ab}(u)}{\mathbb P^{ab,\emptyset}[u\in C_{n_1+n_0}(a)]}
=(1+\operatorname{sech}K)^{-m},
\tag{1.3}
\]

因此统一常数型的单流／增强流占据比较，在一般有限铁磁图上是错误的。这个反例不涉及完整 \(\mathbb Z^3\) 的临界几何。

## 2. 模型、奇偶分解与真实的有限能量下界

### 2.1 统一的有限图记号

设有限简单图 \(G=(V,E)\)，边耦合 \(K_e>0\)，零外场，两个源点 \(a\ne b\)。允许删边后图不连通。定义

\[
Z_A^G=\sum_{\partial n=A}\prod_{e\in E}\frac{K_e^{n_e}}{n_e!},
\qquad
\mathbb P_G^A(n)=\frac{1_{\{\partial n=A\}}}{Z_A^G}
\prod_e\frac{K_e^{n_e}}{n_e!}.
\tag{2.1}
\]

记 \(C=C_n(a)\) 为支持 \(\{e:n_e>0\}\) 的源簇，

\[
G_A^G=\left\langle\prod_{x\in A}\sigma_x\right\rangle_G
=Z_A^G/Z_\emptyset^G,
\qquad h_{ab}(u)=\mathbb P_G^{ab}(u\in C).
\tag{2.2}
\]

每个支持连通分支含偶数个奇度顶点，因此当源集恰为 \(\{a,b\}\) 时，\(b\in C\) 必然成立。全文仅在 \(G_{ab}^G>0\) 时使用对应源测度。重复标签的自旋乘积按 \(\sigma_x^2=1\) 约化，故例如 \(G_{abuv}\) 指集合对称差对应的矩。

删除顶点可等价地在同一顶点集合上把所有相接边耦合置零。这样
\(Z_\emptyset=2^{-|V|}\sum_\sigma e^{\sum_eK_e\sigma_e}\)
的归一化在各图比较中保持一致，不会多出孤立自旋的 \(2\) 因子。

### 2.2 源版本的独立 Bernoulli 分解

令 \(\eta_e=n_e\bmod2\)。求和偶数、奇数 multiplicity 得

\[
\mathbb P_G^{ab}(\eta)
\propto 1_{\{\partial\eta=ab\}}\prod_e(\tanh K_e)^{\eta_e}.
\tag{2.3}
\]

给定全部 \(\eta\) 后，各边 multiplicity 独立：奇边必开；偶边的零概率为 \(1/\cosh K_e\)。所以可精确构造

\[
\operatorname{supp}n=\eta\cup\omega,
\qquad
\omega\sim\bigotimes_e\operatorname{Bernoulli}(p_e),
\qquad p_e=1-\operatorname{sech}K_e,
\tag{2.4}
\]

其中 \(\omega\) 与 \(\eta\) 独立。奇边处额外 Bernoulli 值不影响并集。无源版本见 [HKK, Theorem 2.5]；这里直接计算了任意两源的版本，不借未说明的源单调性。

因此对任意确定的 \(a\)-到-\(u\) 路径 \(\gamma\)，

\[
h_{ab}(u)\ge\prod_{e\in\gamma}p_e.
\tag{2.5}
\]

当耦合固定且路径长为 \(R\) 量级，这只是指数小的下界。不能把单 current 的 \(p_e\) 替换成两 current 的 \(\tanh^2K_e\)。

还有一个无需 current FKG 的相邻占据比较：

\[
h_{ab}(u)\ge p_eh_{ab}(v),\qquad
h_{ab}(v)\ge p_eh_{ab}(u),\qquad e=\{u,v\}.
\tag{2.6}
\]

**证明。** 给定除 \(e\) 外所有 multiplicity。源约束固定 \(n_e\) 的奇偶性；其开概率为 \(1\) 或 \(p_e\)。在删去 \(e\) 的剩余支持中，若源 \(a\) 与两端均不连通，添回 \(e\) 后仍均不连通；若均连通，两个占据指标都是 \(1\)；若只与 \(v\) 连通，则 \(v\) 的指标是 \(1\)，\(u\) 的条件占据概率至少 \(p_e\)；余下情形交换两端。逐个条件空间比较再取平均即得。∎

迭代 (2.6) 仍只产生指数尺度比较，没有产生临界 Harnack 型的尺度无关常数。

## 3. 真正源簇外部的分解

对 \(S\subseteq V\)、\(a,b\in S\)，定义

\[
k_{ab}(S)=
\sum_{\substack{\partial n=ab\text{ on }G[S]\\
\operatorname{supp}n\text{ connects all vertices of }S}}
\prod_{e\in E(G[S])}\frac{K_e^{n_e}}{n_e!}.
\tag{3.1}
\]

若没有此类 current，则该数为零。条件 \(C=S\) 强迫所有跨越 \(S\) 与 \(V\setminus S\) 的边为零；\(S\) 内有上述连通两源 current，外部为任意无源 current。于是

\[
\boxed{\quad
\mathbb P_G^{ab}(C=S)
=\frac{k_{ab}(S)Z_\emptyset^{G\setminus S}}{Z_{ab}^G}.
\quad}
\tag{3.2}
\]

特别地，给定 \(C=S\)，外部 current 的条件分布正好是
\(\mathbb P_{G\setminus S}^\emptyset\)。这是条件于**真实源簇顶点集合**的精确分解，不是给全部 current 加一个无源样本，也不是 current 的一般域单调性。

## 4. 删域响应定理

### 4.1 所需的配分函数超模性

固定顶点集及各条保留边的 \(K_e\ge0\)。对两个边集 \(F_1,F_2\subseteq E\)，有

\[
Z_\emptyset(F_1)Z_\emptyset(F_2)
\le Z_\emptyset(F_1\cap F_2)Z_\emptyset(F_1\cup F_2).
\tag{4.1}
\]

确实，

\[
\partial_{K_e}\partial_{K_f}\log Z_\emptyset
=\operatorname{Cov}_G(\sigma_{u_e}\sigma_{v_e},
                       \sigma_{u_f}\sigma_{v_f})\ge0
\tag{4.2}
\]

由 GKS 成立；本 unit 的 [translation-restoration.md](translation-restoration.md) §8 留有本稿所用有限零场 GKS 的独立双自旋证明。以交集为共同底图，对 \(F_1\setminus F_2\) 与 \(F_2\setminus F_1\) 的耦合逐坐标积分，即得 (4.1)。同样 \(\partial_{K_e}\log Z_\emptyset=G_{u_ev_e}\ge0\)，故配分函数随保留耦合增加。

设 \(S,D\) 不相交。将 (4.1) 用于
\(F_1=E(G\setminus S)\)、\(F_2=E(G\setminus D)\)。它们的交集为 \(E(G\setminus(S\cup D))\)，并集可能缺少 \(S\)-到-\(D\) 的边，但一定包含在 \(E(G)\) 中。因此

\[
\boxed{\quad
\frac{Z_\emptyset^{G\setminus S}}{Z_\emptyset^G}
\le
\frac{Z_\emptyset^{G\setminus(S\cup D)}}
     {Z_\emptyset^{G\setminus D}}.
\quad}
\tag{4.3}
\]

不应把两个边集的并集误写成完整 \(E(G)\)；这里正是用额外的单调性补上跨 \(S,D\) 的边。

### 4.2 删点集占据下界

**定理。** 对任意 \(D\subseteq V\setminus\{a,b\}\)，式 (1.1) 成立。

**证明。** 按 (3.2) 分解避开 \(D\) 的源簇，再用 (4.3)：

\[
\begin{aligned}
\mathbb P_G^{ab}(C\cap D=\varnothing)
&=\frac1{Z_{ab}^G}
  \sum_{\substack{S\subseteq V\setminus D\\a,b\in S}}
  k_{ab}(S)Z_\emptyset^{G\setminus S}\\
&\le\frac{Z_\emptyset^G}{Z_{ab}^GZ_\emptyset^{G\setminus D}}
  \sum_{\substack{S\subseteq V\setminus D\\a,b\in S}}
  k_{ab}(S)Z_\emptyset^{G\setminus(S\cup D)}\\
&=\frac{Z_\emptyset^G Z_{ab}^{G\setminus D}}
        {Z_{ab}^G Z_\emptyset^{G\setminus D}}
=\frac{G_{ab}^{G\setminus D}}{G_{ab}^G}.
\end{aligned}
\tag{4.4}
\]

倒数第二步是删域 \(G\setminus D\) 自己的源簇分解。若删域不再连接 \(a,b\)，求和为零，仍然成立。取补事件即证。∎

同一逐项论证还给出受限源簇权重比较。对任意源簇顶点集的集合 \(\mathcal E\)，

\[
G_{ab}^G\,
\mathbb P_G^{ab}(C\in\mathcal E,\ C\subseteq V\setminus D)
\le
G_{ab}^{G\setminus D}\,
\mathbb P_{G\setminus D}^{ab}(C\in\mathcal E),
\tag{4.5}
\]

右侧仅在其源测度存在时解释；若 \(G_{ab}^{G\setminus D}=0\)，直接用未归一化求和。式 (4.5) 是特定限制事件的比较，不等于声称所有 current 事件随域满足随机单调性。

## 5. 单条物理边的响应给出两端占据下界

### 5.1 开边概率与真实簇外分解

令 \(e=\{u,v\}\)，

\[
p_A=\mathbb P_G^{ab}(n_e>0),\quad
p_0=\mathbb P_G^\emptyset(n_e>0),\quad
r=\mathbb P_G^{ab}(n_e>0,\ C\cap\{u,v\}\ne\varnothing),
\]
\[
s=\mathbb P_G^{ab}(C\cap\{u,v\}\ne\varnothing).
\tag{5.1}
\]

若 \(C\cap\{u,v\}=\varnothing\)，该边位于簇外部，条件分布为删域的无源 current；若只含一个端点，该边强迫关闭。无源边开率的精确公式是

\[
\mathbb P_H^\emptyset(n_e>0)
=1-\cosh K_e+\sinh K_eG_{uv}^{H}.
\tag{5.2}
\]

GKS 给 \(G_{uv}^{H}\le G_{uv}^{G}\)，所以 (3.2) 蕴含

\[
p_A\le r+p_0(1-s).
\tag{5.3}
\]

开边若触到 \(C\)，其两个端点都在 \(C\)。因此
\(r\le\min\{h_{ab}(u),h_{ab}(v)\}\)。又有 \(s\ge r\)，所以实际上

\[
p_A-p_0\le r-p_0s\le(1-p_0)r
\le(1-p_0)\min\{h_{ab}(u),h_{ab}(v)\}.
\tag{5.4}
\]

### 5.2 两种完全等价的响应表达

设 \(G\setminus e\) 只删除这条边。逐边 multiplicity 为零的权重给

\[
1-p_A=\frac{Z_{ab}^{G\setminus e}}{Z_{ab}^{G}},\qquad
1-p_0=\frac{Z_\emptyset^{G\setminus e}}{Z_\emptyset^{G}}.
\tag{5.5}
\]

所以

\[
\frac{p_A-p_0}{1-p_0}
=1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^{G}}.
\tag{5.6}
\]

分母严格正。非负性由 GKS 的删边单调性给出。结合 (5.4)，还有比 (1.2) 更强的源簇边概率下界：

\[
\boxed{\quad
\mathbb P_G^{ab}(n_e>0,\ u,v\in C)
\ge1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^{G}}.
\quad}
\tag{5.6a}
\]

这个加强由 `anisotropic_response` 在独立复核时指出；它只在同一条件分解中保留 \(s\ge r\)，没有增加新的模型输入。另一方面，对任意满足 \(Z_A^G>0\) 的源集合 \(A\)，单边高温展开反解为

\[
\frac{Z_A^{G\setminus e}}{Z_A^G}
=\cosh K_e-\sinh K_e\frac{G_{A\triangle\{u,v\}}}{G_A}.
\tag{5.7}
\]

代入 (5.6) 即得 (1.2)。其括号正好是

\[
\partial_{K_e}\log G_{ab}
=\frac{\operatorname{Cov}_G(\sigma_a\sigma_b,\sigma_u\sigma_v)}{G_{ab}}.
\tag{5.8}
\]

这里的导数是原 Ising 物理耦合的一阶导数，没有辅助高斯指标二阶项或应力接触重整化。因 \(G_{uv}\ge0\) 且 \(1-p_0\le\cosh K_e\)，还可保留略弱但简单的下界

\[
\min\{h_{ab}(u),h_{ab}(v)\}
\ge \tanh K_e\,\partial_{K_e}\log G_{ab}.
\tag{5.9}
\]

真正的 (5.6) 比单纯有限能量指数路径下界使用了更多原模型信息；然而局部能量与两源的相关幅度仍需证明。知道整空间 \(G(x)\) 的幂律，不等于已经知道这个三插入响应的量级。

## 6. 枝图上增强占据比较的定量失败

取任意有限树，源点 \(a,b\) 的唯一主路径上选一个顶点 \(v\)，在 \(v\) 上接一条长度为 \(m\) 的支枝，端点为 \(u\)。枝边耦合均为固定 \(K>0\)，主路径边也取正耦合。

树上删除一条边产生一个割。流的该边奇偶性由割一侧的源点奇偶数唯一确定。因此，\(a\)-\(b\) 主路径上所有边为奇数，主路径外所有边为偶数；给定这些唯一奇偶性，各边独立。

为了让 \(u\) 进入单 current 源簇，\(m\) 条枝边必须全部为正的偶数。于是

\[
h_{ab}(u)=(1-\operatorname{sech}K)^m.
\tag{6.1}
\]

再加独立无源 current 后，每条枝边两份均为零的概率是 \(\operatorname{sech}^2K\)，故

\[
A_{ab}(u)=\mathbb P^{ab,\emptyset}(u\in C_{n_1+n_0}(a))
=(1-\operatorname{sech}^2K)^m=(\tanh^2K)^m.
\tag{6.2}
\]

也可完全从树上二点乘积公式核对：\(G_{au}\) 与 \(G_{ub}\) 的乘积除以 \(G_{ab}\)，主路径因素恰好消去，只剩每条枝边两次的 \(\tanh K\)。因此

\[
\boxed{\quad
\frac{h_{ab}(u)}{G_{au}G_{ub}/G_{ab}}
=(1+\operatorname{sech}K)^{-m}\longrightarrow0.
\quad}
\tag{6.3}
\]

这一例子只需最大度数为三，亦可嵌入 \(\mathbb Z^3\) 的薄最近邻子图。它排除固定 \(K\) 下对所有有限图统一的正比较常数 \(\kappa\)，没有改变原题的完整格点模型来声称反证。

它也澄清删域下界的边界：删除枝上的顶点并不改变树的 \(a\)-\(b\) 二点函数，因此 (1.1) 在此给零。真实 \(h_{ab}(u)\) 仍严格正。删域响应是充分的占据证书，不是占据概率的等价表达。

该枝图公式由本稿与 `literature_route` 分别从 even-Poisson 与树二点乘积独立推导并核对；一般的单 current／loop O(1) 非单调性已有 [K] 等原论文研究，本稿不把有限能量或奇偶分解作为新发现。

## 7. 如何返回真实四点交叉

### 7.1 一个不固定单簇维数的删域证书

令 \(n_1\sim\mathbb P_G^{ab}\)、\(n_2\sim\mathbb P_G^{cd}\) 独立，四个源互异，记 \(C_1=C_{n_1}(a)\)、\(C_2=C_{n_2}(c)\)。对任意源簇集合 \(S\)，定义

\[
R_{cd}(S)=
\begin{cases}
G_{cd}^{G\setminus S}/G_{cd}^{G},&S\cap\{c,d\}=\varnothing,\\
0,&S\cap\{c,d\}\ne\varnothing.
\end{cases}
\tag{7.1}
\]

条件于 \(C_1=S\)，将 (1.1) 用于第二个真正单 current；若已经含 \(c\) 或 \(d\)，两簇相交必然。于是

\[
\boxed{\quad
q_{ab\mid cd}^{\mathrm{true}}
\ge\mathbb P(C_1\cap C_2\ne\varnothing)
\ge\mathbb E_G^{ab}\big[1-R_{cd}(C_1)\big].
\quad}
\tag{7.2}
\]

左端是 `current-intersection.md` 中进入精确四点累积量的真实双 current 事件。式 (7.2) 提供一个尚待估计但无需预设单簇体积维数的非负量。

这里将被删除的集合取为另一个**完整真实源簇**，并先对它条件化；因此命中该集合就是两簇实际相交。分别证明两簇访问同一个确定的宏观区域，只能说明它们都命中了该区域，不能代替这里的条件化步骤或推出彼此相交。

准确归属：最后一个下界也可由 [ADC, Lemma A.1] 的增强源簇删域恒等式，再用 \(C_1\subseteq C_{n_1+n_0}(a)\) 和 Ising 删域单调性推出。这里额外证明了**中间的真实单簇交叉事件本身**控制同一个删域量，未把该四点下界说成脱离既有 switching 理论的新公式。

若将源点按 `current-intersection.md` §3 的四个分离宏观正测试函数取样，则证明

\[
\liminf_{a\downarrow0}
\mathbb E_{\pi_{12,a}\otimes\pi_{34,a}}
\mathbb E^{ab}\big[1-R_{cd}(C_1)\big]>0
\tag{7.3}
\]

足以填补其中的真实交叉下界，进而在已另行得到二阶、四阶矩收敛及两个非零交叉协方差后证明非高斯。

有限外盒中，\(\pi_{ij,a}\) 使用同一外盒的二点函数定义。固定 \(a\) 时源支撑有限，各权重随外盒相关函数收敛，故外盒极限后的取样测度正是该节使用的无限体积 \(\pi_{ij,a}\)。

**(7.3) 未证。** 相比 H，它没有要求单 current 具有增强簇的一阶占据量级；其难点变成由真实随机源簇删去的域，对另一对远隔自旋相关有多大的平均影响。没有二点函数的带随机孔洞域估计，就不能从整空间 Riesz 核或 bubble 发散直接读出该下界。

### 7.2 若仍使用 H，响应输入应如何写

在中央区 \(D_R\) 给每个点 \(u\) 选一条物理最近邻边 \(e(u)\ni u\)，并记

\[
d_{ab}(u)=1-\frac{G_{ab}^{G\setminus e(u)}}{G_{ab}^{G}}
\in[0,1].
\tag{7.4}
\]

(1.2) 给 \(h_{ab}(u)\ge d_{ab}(u)\)。因此一个比直接指定 single current 访问概率更可与格点耦合响应联系的充分输入是

\[
\sum_{u\in D_R}d_{ab}(u)d_{cd}(u)
\ge c R^{3-4\Delta}.
\tag{7.5}
\]

它严格蕴含 H，但仍是一个额外的、目前未证明的强输入。不能只凭两个独立 source score 的非负号，把它的右侧量级补出来；也不应在没有证据时坚持 H 所要求的占据指数。如果真实 single current 比增强簇稀疏，(7.3) 或直接匹配单簇一阶与二阶访问量的办法可能更合适。

### 7.3 外盒和标度极限顺序

以上每一步对有限自由图精确成立。用于完整 \(\mathbb Z^3\) 时，先固定宏观格点尺度及四个源支撑，之后让外自由盒增大。

对确定有限删点集 \(D\)，相关函数 \(G_{ab}^{G_N\setminus D}\)、\(G_{ab}^{G_N}\) 有铁磁自由体积极限，因此 (1.1) 至少给相应有限盒占据概率的 \(\liminf\) 下界。它不依赖把无限连通事件当成局部弱收敛的连续函数。

在 (7.2) 中 \(C_1\) 随外盒变化，不能只用逐个固定域的相关收敛交换随机域期望。安全输入是：对每个固定宏观尺度，(7.3) 的有限外盒版本在所有充分大的外盒上一致成立，或明确证明其 \(\liminf\) 下界。真实 \(q\) 随后可通过精确四点相关比值取外盒极限。最后才送格距趋零。

## 8. 精确小图核验与文献适用范围

### 8.1 可复现的有理核验

脚本 [single_current_occupancy.py](../check/single_current_occupancy.py) 与报告 [single_current_occupancy.json](../check/single_current_occupancy.json) 使用 \(K=\log2\)。逐边三个聚合状态的未归一化权重恰为

\[
n_e=0:\ 1,\qquad n_e>0\text{ 偶数}:\ 1/4,\qquad n_e\text{ 奇数}:\ 3/4.
\]

它们已经精确求和全部 multiplicity，故不是把 current 截断成小整数。四个图为三角形、带一条对角线的四边形、有支枝的树和三维单位立方体；共检查 25 条边的 (1.2)、(2.6)、(5.6)–(5.8)，以及 82 个不含源点的非空删点集的 (1.1)。全部用整数及 `Fraction`，结果通过。另核验 \(m=1,\ldots,10\) 的枝图公式；此时 \(p=1/5\)、\(q=9/25\)、\(h/A=(5/9)^m\)。

这些有限枚举只核对代数、事件与分母，没有声称对临界三维的宏观占据提供数值证据。

### 8.2 最新原始论文核查

以下只把已读取的原始结果按实际假设归位。

| 来源 | 与本稿有关的已核验内容 | 不提供的原题输入 |
|---|---|---|
| [HKK], CMP 2025，Theorem 2.5 | 无源 single current 为 odd subgraph 加独立 Bernoulli \(1-\operatorname{sech}\beta\)；本稿源版本另作直接证明 | 不含临界有源的尺度一致占据公式 |
| [HKK], Corollary 1.6 | \(\beta>\beta_c\)、\(d\ge2\)，无源单 current 的一臂概率至少为 \(c/k\) | 严格超临界且无源；不能代入 \(\beta=\beta_c\) 的 H |
| [HK26], Theorems 1.1–1.2 及 §4 | 严格超临界的 Gibbs 唯一性与指数 ratio weak mixing；另处理固定 bulk sources | 这些定理依赖超临界 FK 输入，没有给临界三维 single-current 访问指数 |
| [K], 2022 | 单 current 与 loop O(1) 的若干单调性存在反例 | 不能默认 current FKG 或任意源／域随机单调性 |
| [ADC], Appendix A | 增强源簇删域恒等式与增强访问公式；适用于一般有限铁磁图 | 单 current 的反向尺度比较仍需独立估计 |

检索也核验了 2026 年 *The End of the Double Random Current* 的原始摘要：研究对象是双 current 在适当无限图上的拓扑端数。这不是临界单 source cluster 的宏观占据或四点非高斯下界；本稿未从该文的标题或唯一性结论推断 H。

## 9. 一手来源及后续可证明目标

**[HKK]** Ulrik Thinggaard Hansen, Boris Kjær, Frederik Ravn Klausen, *The Uniform Even Subgraph and Its Connection to Phase Transitions of Graphical Representations of the Ising Model*, Communications in Mathematical Physics **406**, 124 (2025), 2025-05-07。[正式全文](https://link.springer.com/article/10.1007/s00220-025-05297-3)，[arXiv](https://arxiv.org/abs/2306.05130)。已逐项读取 Theorem 2.5、Theorem 1.5、Corollary 1.6 及模型／边界条件定义。

**[HK26]** Ulrik Thinggaard Hansen, Frederik Ravn Klausen, *The Supercritical Loop O(1) and Random Current Models: Uniqueness and Mixing*, [arXiv:2603.28520v2](https://arxiv.org/html/2603.28520v2)，v2 2026-08-17。已读 Theorems 1.1–1.2、§1.1–1.2 的适用范围，及 §2 的有源高温图／FK 耦合；未将超临界结论延伸至临界。

**[K]** Frederik Ravn Klausen, *On monotonicity and couplings of random currents and the loop-O(1)-model*, ALEA **19** (2022), 151–161，[arXiv:2006.15897v2](https://arxiv.org/abs/2006.15897v2)，v2 2021-06-04。本稿只将其单调性反例作为方法范围提示；上面的所有占据不等式均有独立有限图证明。

**[ADC]** Michael Aizenman, Hugo Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and φ⁴₄ models*, Annals of Mathematics **194** (2021), 163–235，[arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)。已读取 Appendix A；本文不移用其四维 Gaussian 主定理。

**[HK-end]** Ulrik Thinggaard Hansen, Frederik Ravn Klausen, *The End of the Double Random Current*, [arXiv:2607.07616v1](https://arxiv.org/abs/2607.07616v1)，2026-07-08。仅核验摘要所界定的目标，不作为本文不等式的依据。

可继续投入的两个具体估计是：第一，证明完整三维临界格点中真实 source cluster 的删域作用在四盒加权平均下满足 (7.3)；第二，若走局部占据路线，则估计物理能量响应 (5.8)，并同时寻找与单簇真实占据量级匹配的两次访问上界。单靠整空间二点核、有限能量和现有增强簇二阶矩，尚未完成其中任何一项。
