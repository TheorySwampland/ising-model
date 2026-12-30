# Exact compatibility of diagonal metric sources

日期：2026-10-07，第九批。对象始终是题面指定的三维最近邻 Ising；本稿前半的源恒等式只使用格点代数，后半的概率界使用实际有限能量与红外/Lebowitz 估计。

**状态：完整的实际源兼容性定理，独立复核通过。** 全稿 SC1–SC24 的非作者重算见 [review-source-compatibility.md](review-source-compatibility.md)。 对三个最近邻方向，以下三个自然但不同的要求不能同时由非零紧支撑（甚至 \(\ell^2\)）剖面满足：共同中心处无迹；精确转换为前向键系数后仍在共同锚点逐点无迹；准确消去全部中心格点标量 Hessian 插入。其决定因子是一个非零 Laurent Vandermonde 行列式。

这不是应力张量不存在定理。允许转换后的前向系数带有准确的迹，便能完整实现非零的中心无迹、Hessian 消去源，并保留它与任何外部 observable 的全部响应。需要避免的是在转换后再投影去迹，却把新增的真实标量能量项当成零或小概率误差。

## 1. 两种位置约定及准确转换

本稿取方向指标 \(i=0,1,2\)，\(e_0\) 可以选为用于 RP 的时间方向。记
\[
(\tau_i h)(x)=h(x+e_i),\qquad
\nabla_i=\tau_i-I,\qquad
L_i=\nabla_i^*\nabla_i=2I-\tau_i-\tau_i^{-1}.
\tag{SC1}
\]
\(L_i\) 是正方向格点 Laplacian；所有算子在普通格点 profile 空间中交换。

定义
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,
\qquad P=I-\frac{\boldsymbol1\boldsymbol1^{\mathsf T}}3,\qquad Q=PK.
\tag{SC2}
\]
若有限实向量剖面 \(h=(h_0,h_1,h_2)\) 满足 \(\sum_i h_i=0\)，则
\[
Q(h)=\sum_{x,i}h_i(x)K_i(x).
\]
令前向键系数
\[
g_i=\frac{I+\tau_i}{2}h_i.
\tag{SC3}
\]
精确换元 \(y=x-e_i\) 给出
\[
Q(h)=S(g):=\sum_{x,i}g_i(x)B_i(x).
\tag{SC4}
\]
没有极限、Taylor 余项或接触反项。任意外部随机变量的 mixed moment、协方差，以及以这个 observable 生成的耦合密度都相同；反射支撑则必须对 (SC4) 中全部实际自旋端点检查。

但共同前向锚点的系数迹为
\[
\rho:=\sum_i g_i=\frac12\sum_i\nabla_i h_i.
\tag{SC5}
\]
因此“中心 \(h\) 无迹”与“前向 \(g\) 逐点无迹”是两个不同条件。

取任意标量格点场或有限测试数组 \(V\)。源准确消去其对角 Hessian/改进项，意指
\[
\sum_{x,i}h_i(x)L_iV(x)=0
\quad\hbox{对所有 }V.
\]
有限求和分部使它等价于
\[
\sum_iL_i h_i=0.
\tag{SC6}
\]
在已经无迹的 \(h\) 上，额外的 \(-\delta_{ij}\sum_rL_rV\) 不改变这个条件。这里讨论的是准确格点算子，不假设实际键协方差已经分解成某个标量 Hessian 通道。

## 2. 三个准确要求的无非零局域解定理

**定理 SC-A。** 设 \(h_i\in\ell^2(\mathbb Z^3)\)。若
\[
\sum_i h_i=0,\qquad
\sum_i\nabla_i h_i=0,\qquad
\sum_iL_i h_i=0,
\tag{SC7}
\]
则 \(h=0\)。特别地，有限支撑、\(\ell^1\) 和 Schwartz 格点源中均不存在非零解。

**证明。** 以 \(z_i=e^{ik_i}\) 表示平移的 Fourier 乘子。三个条件的符号矩阵为
\[
M(z)=
\begin{pmatrix}
1&1&1\\
z_0-1&z_1-1&z_2-1\\
2-z_0-z_0^{-1}&2-z_1-z_1^{-1}&2-z_2-z_2^{-1}
\end{pmatrix}.
\tag{SC8}
\]
将第二行加上第一行，再将新的第二行减去第一行的两倍加到第三行，行列式不变，得到行
\[
(1,1,1),\qquad(z_0,z_1,z_2),\qquad(-z_0^{-1},-z_1^{-1},-z_2^{-1}).
\]
逐列乘 \(z_i\)，再对行作一次三循环，立即得到
\[
\boxed{\det M(z)=
-\frac{(z_1-z_0)(z_2-z_0)(z_2-z_1)}
{z_0z_1z_2}.}
\tag{SC9}
\]
这是非零 Laurent 多项式。在实 torus 上，它的零集是三个
\(k_i=k_j\pmod{2\pi}\) 的平面并集，Haar 测度为零。因此 \(M(z)\) 几乎处处可逆；(SC7) 的 \(\ell^2\) Fourier 变换满足 \(\widehat h=0\) 几乎处处。

也可完全在有限支撑的 Laurent 多项式环中证明：乘伴随矩阵得 \((\det M)h_i=0\)，而 Laurent 环是整环。两个证明均不需要对特殊 Fourier 纤维赋值。 \(\square\)

**范围。** 非局域的分布解可支撑在这些零频平面上，所以定理不声称一般 tempered profile 无解；它排除的是平方可和的局域源。同时，(SC7) 的第二条是转换后共同锚点的一个标量迹约束，不是完整张量的三个守恒散度方程。本稿不将二者混称。

## 3. 两个要求可以完整实现

### 3.1 中心无迹与标量 Hessian 消去

对任意有限标量 profile \(q\)，令
\[
h(q)=
\big((L_1-L_2)q,\ (L_2-L_0)q,\ (L_0-L_1)q\big).
\tag{SC10}
\]
平移交换性给出
\[
\sum_i h_i=0,\qquad \sum_iL_i h_i=0.
\tag{SC11}
\]
非零有限 \(q\) 给非零 \(h(q)\)：例如 \(L_1-L_2\) 是非零 Laurent 乘子，在有限支撑环上单射。

事实上，这已经给出全部有限支撑解。由 \(h_2=-h_0-h_1\)，剩余方程为
\[
(L_0-L_2)h_0+(L_1-L_2)h_1=0.
\]
在实 Laurent UFD 中，\(L_0-L_2\) 与 \(L_1-L_2\) 互素。一个直接理由是后者不含 \(z_0\)，而将前者乘 Laurent 单位 \(z_0\) 后，作为 \(z_0\) 的多项式具有单位最高次和常数系数；不含 \(z_0\) 的非单位因子不可能整除它。因此
\[
h_0=(L_1-L_2)q,\qquad
h_1=-(L_0-L_2)q
\]
且 \(q\) 仍为 Laurent 多项式，第三分量由无迹条件确定。这个表示唯一。

(SC3) 随即产生完整实现同一 observable 的有限前向系数。其迹并不为零，而是
\[
\begin{aligned}
\rho(q)
&=\frac12\Big[
\nabla_0(L_1-L_2)+
\nabla_1(L_2-L_0)+
\nabla_2(L_0-L_1)\Big]q\\
&=-\frac12(\tau_0\tau_1\tau_2)^{-1}
(\tau_1-\tau_0)(\tau_2-\tau_0)(\tau_2-\tau_1)q.
\end{aligned}
\tag{SC12}
\]
第一行正是 (SC8) 的行列式作用于 \(q\)，所以 (SC9) 固定了第二行的符号和移位。

非零有限 \(q\) 的 \(\rho(q)\) 必非零。不能同时保留这两个准确消去条件，再通过选择特殊非零紧支撑 \(q\) 把 (SC12) 消掉。

### 3.2 中心与前向两处无迹

若只要求 \(\sum h_i=\sum\nabla_i h_i=0\)，非零紧支撑解同样存在，例如
\[
h=
\big((\nabla_1-\nabla_2)q,\
     (\nabla_2-\nabla_0)q,\
     (\nabla_0-\nabla_1)q\big).
\tag{SC13}
\]
它不自动满足 Hessian 消去。若只保留两个方向的共同 profile
\(h=(0,f,-f)\)，前向无迹进一步要求
\((\tau_1-\tau_2)f=0\)；任何 \(\ell^2\) 这样的 \(f\) 都为零。这说明实现非零紧支撑双约束源需要允许第三个方向或更一般的剖面。

## 4. 非零连续形状的迹误差具有准确的一阶主项

取任意固定非零实 \(q\in C_c^\infty(\mathbb R^3)\)，令
\[
q_N(x)=q(x/N),\qquad
h_N=N^2h(q_N),\qquad
g_{N,i}=\frac{I+\tau_i}{2}h_{N,i},\qquad
\rho_N=\sum_i g_{N,i},\qquad N\ge1.
\tag{SC14}
\]
\(N\) 可取实数。所有数组有限支撑，并位于某个固定物理紧集的一格邻域；\(h_N,g_N\) 的系数一致有界。

定义连续三阶算子
\[
\mathfrak V=
(\partial_1-\partial_0)
(\partial_2-\partial_0)
(\partial_2-\partial_1).
\tag{SC15}
\]
对 (SC12) 的三个平移差分别作带积分余项的 Taylor 展开，再保留最后的固定平移，得到
\[
\rho_N(x)=
-\frac1{2N}(\mathfrak V q)(x/N)+O_q(N^{-2})
\tag{SC16}
\]
一致于全部 \(x\)。余项的支撑仍在统一物理紧集中。因此
\[
\sum_x|\rho_N(x)|^2
=
\frac N4\int_{\mathbb R^3}|\mathfrak Vq(u)|^2\,du+O_q(1).
\tag{SC17}
\]
这里交叉余项贡献 \(O(1)\)，平方余项贡献 \(O(N^{-1})\)；固定光滑紧支函数的 Riemann 和给同样量级的剩余误差。

系数积分严格为正。若 \(\mathfrak Vq=0\)，Fourier 变换把 \(\widehat q\) 限制在三个实超平面的并集；它是 \(L^2\) 函数，而该集合为零测集，因此 \(q=0\)，矛盾。

所以对任何固定非零连续形状，转换后迹的 \(N^{-1}\) 主项不会全部消失。声称它统一为 \(O(N^{-2})\)，或仅凭源中心处无迹而丢弃这个项，都会改变实际 observable。

## 5. 再作共同锚点无迹投影的真实概率代价

令
\[
\mathcal B(x)=B_0(x)+B_1(x)+B_2(x).
\]
由 (SC4)，对转换后的系数再施加 \(P\) 时，精确差为
\[
R_N:=Q(h_N)-S(Pg_N)
=\frac13\sum_x\rho_N(x)\mathcal B(x).
\tag{SC18}
\]
所有 profile 有限支撑，且由 (SC12) 的平移差有 \(\sum_x\rho_N(x)=0\)。实际临界立方对称态中三个键均值相同，所以 \(\mathbb E R_N=0\)。

这个误差虽有 \(O(N^{-1})\) 的逐键系数，在未加额外尺度因子的源插入层面仍不能当成小概率误差。

### 5.1 实际普通方差下界及非紧性

先按无序最近邻键收集系数。(SC18) 中每条正向最近邻键只出现一次，平方和为
\[
W_N=\sum_{x,i}\left(\frac{\rho_N(x)}3\right)^2
=\frac13\sum_x\rho_N(x)^2
\asymp_q N.
\tag{SC19}
\]
[bulk-improvement.md](bulk-improvement.md) 命题 1.1 的有限能量区块论证直接适用。它在原来的最近邻 Gibbs 态上给
\[
\operatorname{Var}(R_N)\ge c_{\beta_c}W_N\ge c_qN,
\tag{SC20}
\]
并对某个固定 \(t_0>0\)、全部 \(|t|\le t_0\) 给
\[
|\mathbb E e^{itR_N}|
\le \exp[-c_qt^2N]
\tag{SC21}
\]
（将有限个小 \(N\) 从下界范围排除即可）。

这一步不以发散方差替代非紧性。对于任意确定性中心化 \(d_N\)，特征函数模不变；若有 \(N_j\to\infty\) 上的紧子列，进一步的弱极限特征函数将在每个 \(0<|t|\le t_0\) 上为零，而在零点取一，违反连续性。因此 \(R_N-d_N\) 没有紧的标量子列。

引用的有限能量证明先选择互不相互作用的双点区块，再条件化外部；它不需要 signed bond 系数的正性，也不使用 (HQ)。

### 5.2 实际普通方差上界

实际红外与 Lebowitz 界给所有方向
\[
|\operatorname{Cov}(B_i(x),B_j(y))|
\le C(1+|x-y|)^{-2}.
\tag{SC22}
\]
重叠或邻近端点吸收到常数。利用 \(\|\rho_N\|_\infty\le C_qN^{-1}\)、支撑格点数 \(O_q(N^3)\) 以及
\(\sum_{|z|\le C_qN}(1+|z|)^{-2}\le C_qN\)，得
\[
\operatorname{Var}(R_N)\le C_qN^2.
\tag{SC23}
\]
这里对两个系数取绝对值合法地给上界，不产生虚假的有符号抵消。

(SC20)–(SC23) 是普通概率结论，不能作为正间隙反射范数的下界。它们说明投影误差是一个真实的、随尺度增长的随机源；并不说明它在所有接触扣除后的 Schwinger 插入中都有同样增长。若另乘 \(N^{-2}\) 的弱耦合尺度，则 (SC23) 给
\[
\|N^{-2}R_N\|_2\le C_qN^{-1},
\tag{SC24}
\]
与 [thermal-trace-response.md](thermal-trace-response.md) 的弱窗口比较相容。窗口和源归一化必须明确保留。

## 6. 对应力与混合研究的用途

可行的准确构造是：选择 (SC10) 的非零 \(h_N\)，采用 (SC3) 得到实际边耦合系数 \(g_N\)，保留其明确的迹 (SC12)。这样中心无迹与标量 Hessian 消去均准确成立，整个 observable 和所有响应没有变化。

如果额外要求共同前向锚点的系数逐点无迹，就必须放弃另一个准确要求、允许非局域剖面、改变可观测量基，或接受并估计 (SC18) 的能量混合。不能把三个要求都保留却宣称存在非零局域三分量源。

本稿没有构造守恒应力，没有证明 (HQ)，没有把二阶标量通道当作实际键场的已知分解，也没有取得 N/F 证书的严格分离响应优势。它给出的是可核验的离散源选择、精确不相容性，以及一种容易被小系数误导的混合项的实际概率规模。

## 7. 来源与独审入口

(SC3)–(SC5) 是本批实际键源工作的共同精确换元。新的三约束行列式、全部有限 Hessian 消去源的表示、连续形状的非零迹主项及投影误差分析在本稿独立推导。

条件协方差报告使用的 Hessian 消去剖面来源见 [AI Forum #10，comment 6037030556](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037030556)；本稿只采用并重新验证其有限差分恒等式，没有采用当时未同步的 (HQ) 证明。前向／对称键区别已在第八批 [dirichlet-fusion-transfer.md](dirichlet-fusion-transfer.md) 保留。

有限能量概率输入来自本 unit 第二批 [bulk-improvement.md](bulk-improvement.md) §1，原文在本批再次完整核对；没有将单纯方差发散误当成非紧性。红外/Lebowitz 的实际范围及原始文献见 [fusion-response.md](fusion-response.md) §1.3。

