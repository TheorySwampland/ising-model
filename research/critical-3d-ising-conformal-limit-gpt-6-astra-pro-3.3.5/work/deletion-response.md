# 真实删耦合响应：单边闭式、多边拼合失败与临界块源上界

2026-10-07，第六批。本文继续 [single-current-occupancy.md](single-current-occupancy.md) 的真实源簇删域路线。下文包含实际最近邻临界 \(\mathbb Z^3\) 的一个平均响应上界、有限图上的精确公式、两种固定耦合拼合反例，以及随机域的选择偏差公式。未证明原题所需的宏观正响应、四点非高斯性或固定幂场极限。

## 1. 本批结论

本批不把待证的平均删域条件 D 改名重述，而是确定可以怎样计算、控制和比较其组成部分。

1. **单边软删除是原模型能量响应的显式倍数。** 删除强度从 \(0\) 到完整耦合的整条路径可精确消元；无需把积分路径上的未知相关作为额外输入。
2. **多边删除不能由基准模型的单边响应总和作普遍双侧比较。** 一个长环给出总删除远小于单边总和；一个最大度三、全部耦合 \(K=\log3\) 的递归双树给出单边总和趋零而总删除损失等于 \(1\)。第二个反例具有指数体积增长，不是完整临界 \(\mathbb Z^3\) 的反例。
3. **实际临界块源取样有无条件上界。** 对半径 \(R\) 的立方体内按二点函数取样的两个不同源点，任意确定有限删边集 \(F\) 满足

   \[
   \boxed{\quad
   \mathbb E_{\pi_R}\!\left[1-\frac{G_{ab}^{\setminus F}}{G_{ab}}\right]
   \le \min\{1,C|F|/R\}.
   \quad}
   \tag{1.1}
   \]

   因此 \(|F_R|=o(R)\) 的删边在这种实际取样下没有宏观响应。若另外有第五批所研究的二点上界 \(G(x)\le C(1+|x|)^{-\alpha}\)，则 \(R^{-1}\) 可加强为 \(R^{-\alpha}\)。这项上界没有使用任何场极限或能量算符极限。
4. **随机删域必须冻结选择测度。** 从原 current 选出 \(C\) 后，可以对给定 \(C\) 插值；同时改变选择 current 的耦合会出现一个明确的 score 协方差项。该项甚至可以贡献全部导数。块源上界的删除集合必须固定，或与被平均的目标源对独立。

## 2. 有限图记号与真正的物理响应

先在有限简单图 \(G=(V,E)\) 上取零外场、\(K_e>0\)。以下所有源对 \(a\ne b\) 都满足 \(G_{ab}>0\)。记

\[
G_A(K)=\left\langle\prod_{x\in A}\sigma_x\right\rangle_K,
\qquad \sigma_e=\sigma_u\sigma_v\quad(e=\{u,v\}),
\]
\[
L_{ab;e}(K)=\partial_{K_e}\log G_{ab}(K)
=\frac{\operatorname{Cov}_K(\sigma_a\sigma_b,\sigma_e)}{G_{ab}(K)}\ge0.
\tag{2.1}
\]

最后的非负号是 GKS。重复自旋标签按 \(\sigma_x^2=1\) 约化。对于边集 \(F\subseteq E\)，令 \(K^{\setminus F}\) 把 \(F\) 上耦合置零，定义

\[
\delta_{ab}(F;K)
=1-\frac{G_{ab}(K^{\setminus F})}{G_{ab}(K)}\in[0,1].
\tag{2.2}
\]

删边后若两个源断开，分子为零。本文始终保留原分母；不会把某个删边模型的源测度在其分母为零时继续使用。

第五批已独立证明

\[
\delta_{ab}(\{e\};K)
\le \mathbb P_K^{ab}(n_e>0,\ e\subseteq C_n(a))
\le h_{ab}(u).
\tag{2.3}
\]

因此 (2.1) 通过删边损失确实连接到真实单 current 占据。以下的限制是响应本身的大小，不是把增强 current 当成真实 current。

## 3. 单边软删除：全部依赖可在基准模型中写出

固定 \(e=\{u,v\}\)，记 \(K=K_e\)、\(g=G_{uv}(K)\)、\(L=L_{ab;e}(K)\)。其余耦合保持原值。将该边改为 \(K-s\)，其中 \(0\le s\le K\)。有限 Ising 倾斜恒等式给

\[
G_{ab}(K-s)
=\frac{\cosh s\,G_{ab}(K)-\sinh s\,G_{abuv}(K)}
       {\cosh s-\sinh s\,g}.
\tag{3.1}
\]

于是整个软删除损失为

\[
\boxed{\quad
\delta_e(s)
=\frac{\tanh s}{1-g\tanh s}\,L.
\quad}
\tag{3.2}
\]

分母至少为 \(1-\tanh K>0\)。这只是原物理边变量 \(\sigma_e=\pm1\) 的有限倾斜，不涉及辅助 Gaussian 源或应力接触项。

GKS 的删其他边比较给 \(g\ge\tanh K\)，而 \(g\le1\)。完整删除 \(s=K\) 因而满足

\[
\boxed{\quad
\tfrac12\sinh(2K)\,L
\le\delta_{ab}(\{e\};K)
\le\tfrac12(e^{2K}-1)\,L.
\quad}
\tag{3.3}
\]

对固定最近邻耦合，单边删损失与同一个原模型中的规范化能量响应，以只依赖耦合的常数可比。问题没有因为改用删除而消失，但单边本身不需要再估计一族中间耦合。

还可独立直接求导。设 \(C_e=\operatorname{Cov}(\sigma_a\sigma_b,\sigma_e)\)，由 \(\sigma_e^2=1\)，

\[
\partial_{K_e}C_e=-2g C_e,
\qquad
\partial_{K_e}L=-2gL-L^2\le0.
\tag{3.4}
\]

所以 \(\log G_{ab}\) 沿**同一条边**的耦合是凹的；降低这条边会增大其自己的瞬时规范化响应。不同边的混合导数没有由 (3.4) 获得符号。第 5 节的相反拼合例子说明不能补上这样的符号。

### 3.1 相对于增强访问量，缺失的是哪个局部量

增强源簇的一次访问公式是

\[
A_{ab}(u)=\frac{G_{au}G_{ub}}{G_{ab}}.
\tag{3.5}
\]

自然耦合与 (2.3) 给无额外常数的上界

\[
0\le\delta_{ab}(\{e\};K)\le h_{ab}(u)\le A_{ab}(u).
\tag{3.6}
\]

另一方面，四点恒等式直接给

\[
L_{ab;e}
=\frac{G_{au}G_{bv}+G_{av}G_{bu}+U_4(a,b,u,v)}{G_{ab}}.
\tag{3.7}
\]

这里 \(u,v\) 为相邻格点。因此即使已经有整空间二点幂律，响应仍包含一个**短偶对的四点余项**。

更具体地，若另有第五批的两侧幂律及任意方向差分控制，且 \(a,b,u\) 的相互距离均为 \(R\) 量级，则 \(G_{av}/G_{au}=1+O(R^{-1})\)、\(G_{bv}/G_{bu}=1+O(R^{-1})\)，所以

\[
\frac{L_{ab;e}}{A_{ab}(u)}
=2+\frac{U_4(a,b,u,v)}{G_{au}G_{bu}}+O(R^{-1}).
\tag{3.8}
\]

这项条件计算精确指出尚未控制的抵消。不能将四个固定分离宏观点的 Wick 极限直接代入这里：\(u,v\) 的物理间距正趋于零，属于另一个融合极限。也不能由 (3.8) 猜测一个未证明的能量维数或非零融合振幅。

第五批的支枝反例中，枝边删除不影响主路径二点函数，故 \(L=\delta_e=0\)，而 \(A_{ab}(u)>0\)。因此一般图上不存在 \(\delta_e\ge cA_{ab}(u)\) 的正统一比较；完整临界 \(\mathbb Z^3\) 是否有足够强的局部下界，需要额外的几何或响应估计。

## 4. 多边删除的正确积分与逐步拼合

### 4.1 线性插值的精确恒等式

对确定 \(F\)，令

\[
K_e^t=\begin{cases}tK_e,&e\in F,\\K_e,&e\notin F,\end{cases}
\qquad 0\le t\le1.
\tag{4.1}
\]

有限 Ising 期望关于这些参数光滑，直接积分 \(\frac d{dt}G_{ab}(K^t)\) 得

\[
\boxed{\quad
\delta_{ab}(F;K)
=\frac1{G_{ab}(K)}\int_0^1
\sum_{e\in F}K_e\,
\operatorname{Cov}_{K^t}(\sigma_a\sigma_b,\sigma_e)\,dt.
\quad}
\tag{4.2}
\]

这是有限且非负的公式，甚至允许 \(G_{ab}(K^0)=0\)。在 \(t>0\) 源分母为正时，也可写成

\[
\delta_{ab}(F;K)
=1-\exp\left[-\int_0^1\sum_{e\in F}K_e L_{ab;e}(K^t)\,dt\right],
\tag{4.3}
\]

但删后断连时括号积分为 \(+\infty\)。因此 (4.2) 更适合外盒及概率取样；它不产生一个隐藏的删后非零源分母假设。

### 4.2 逐边删除的精确权重

任意排序 \(F=\{e_1,\ldots,e_m\}\)，记 \(G_j\) 为已删前 \(j\) 条边的模型，\(G_0=G\)。则

\[
\boxed{\quad
\delta_{ab}(F;G)
=\sum_{j=1}^m
\frac{G_{ab}^{G_{j-1}}}{G_{ab}^{G}}
\delta_{ab}(\{e_j\};G_{j-1}).
\quad}
\tag{4.4}
\]

若某步已断开两个源，后续增量按零解释，不再使用那个模型中的源比值。证明只是对 \(G_{ab}^{G_{j-1}}-G_{ab}^{G_j}\) 逐项求和。中间单边损失既依赖已删边的模型，又带剩余二点函数比值的权重。这两项都不能一般省去。

### 4.3 可用于原模型的确定性上界

Lebowitz 四点符号与 GKS 的降耦合单调性给

\[
\begin{aligned}
0&\le\operatorname{Cov}_{K^t}(\sigma_a\sigma_b,\sigma_u\sigma_v)\\
&\le G_{au}(K^t)G_{bv}(K^t)+G_{av}(K^t)G_{bu}(K^t)\\
&\le G_{au}(K)G_{bv}(K)+G_{av}(K)G_{bu}(K).
\end{aligned}
\tag{4.5}
\]

重复标签仍满足相同上界，可直接约化或使用 \(U_4\le0\) 的重复标签版本。因此

\[
\boxed{\quad
\delta_{ab}(F;K)
\le\min\left\{1,
\frac{\sum_{e=\{u,v\}\in F}K_e
(G_{au}G_{bv}+G_{av}G_{bu})}{G_{ab}}\right\}.
\quad}
\tag{4.6}
\]

(4.6) 的右侧是原模型的二点量，但不是原模型的单边删损失之和；它故意不保留那些单边内部可能很大的四点抵消。不能反转 Lebowitz 来得到一个对应正下界。

## 5. 基准单边响应总和的两种固定耦合反例

### 5.1 下比较失败：同一条弱绕路被重复计数

取一个环，由直接 \(a\)-\(b\) 边和另一条长度为 \(m\ge3\) 的 \(a\)-\(b\) 路径组成，所有边耦合为同一个 \(K>0\)，令 \(t=\tanh K\)。一维高温展开或串并联消元给

\[
G_{ab}=\frac{t+t^m}{1+t^{m+1}}.
\tag{5.1}
\]

设 \(F\) 为长绕路的全部 \(m\) 条边。删除其中任何一条后，源间唯一有效路径只剩直接边，故删一条和删全部都给 \(G_{ab}^{\setminus e}=G_{ab}^{\setminus F}=t\)。因此

\[
\delta_{ab}(F)=\delta_{ab}(\{e\})
=d_m:=\frac{(1-t^2)t^{m-1}}{1+t^{m-1}}
\quad(e\in F),
\]
\[
\boxed{\quad
\frac{\delta_{ab}(F)}{\sum_{e\in F}\delta_{ab}(\{e\})}=
\frac1m\longrightarrow0.
\quad}
\tag{5.2}
\]

由于 \(md_m\to0\)，即便将总和截成 \(\min(1,\sum\delta_e)\)，也不能获得图无关的正下比较常数。图最大度为二。取奇数 \(m\)，该偶环可以作为 \(\mathbb Z^3\) 的有限薄最近邻子图；这不是把完整 \(\mathbb Z^3\) 的其余边保留后的反例。

在正确公式 (4.4) 中，第一次删断绕路后，剩余绕路边的响应全部变成零。这正是基准单边总和漏掉的信息。

### 5.2 上比较失败：有大量可互相替代的连接

递归定义两端图 \(H_m\)，端点记为 \(a,b\)。\(H_0\) 是一条边；\(H_{m+1}\) 由两条并联分支组成，每条分支依次为一条边、一个独立 \(H_m\) 副本和一条边。两分支只共享最外端点。令 \(F_m\) 为递归最底层的 \(2^m\) 条边。

所有边耦合固定为

\[
K=\log3,\qquad t=\tanh K=4/5.
\tag{5.3}
\]

这些图的最大度至多三，顶点数为 \(2^{m+2}-2\)，两端图距离为 \(2m+1\)。\(F_m\) 是一个分离两个源的割集，删除它以后

\[
\delta_{ab}(F_m;H_m)=1.
\tag{5.4}
\]

零场两端子图的边界权重可写成一个有效 Ising 耦合。串联时相关系数相乘，并联时有效耦合相加。因此令 \(r_m=G_{ab}^{H_m}\)，有精确递推

\[
r_0=t,\qquad
r_{m+1}=\mathcal F(r_m),\qquad
\mathcal F(r)=\frac{2t^2r}{1+t^4r^2}.
\tag{5.5}
\]

这里的递推是有限图消元，未使用热力学极限。\(\mathcal F\) 单调，\(\mathcal F(t)>t\)，并将 \([t,1]\) 映回 \([t,1]\)，故 \(r_m\ge t\)。而

\[
\mathcal F'(r)
=\frac{2t^2(1-t^4r^2)}{(1+t^4r^2)^2},
\qquad
0<\mathcal F'(r)\le\mathcal F'(t)
=\frac{230580000}{388917841}<\frac35
\quad(t\le r\le1).
\tag{5.6}
\]

为了求所有底层边的瞬时响应，把它们的共同耦合改为 \(\lambda\)，其余边仍为 \(K\)。则

\[
r_m(\lambda)=\mathcal F^{\circ m}(\tanh\lambda),
\qquad
\sum_{e\in F_m}L_{ab;e}(K)
=\left.\partial_\lambda\log r_m(\lambda)\right|_{\lambda=K}.
\tag{5.7}
\]

链式法则、\(r_m\ge4/5\) 和 (5.6) 给

\[
\sum_{e\in F_m}L_{ab;e}(K)
\le\frac{1-t^2}{t}(3/5)^m
=\frac9{20}(3/5)^m.
\tag{5.8}
\]

(3.3) 的上系数在 \(K=\log3\) 时等于 \(4\)。所以

\[
\boxed{\quad
\sum_{e\in F_m}\delta_{ab}(\{e\};H_m)
\le\frac95(3/5)^m\longrightarrow0,
\qquad \delta_{ab}(F_m;H_m)=1.
\quad}
\tag{5.9}
\]

这排除图无关的上比较 \(\delta(F)\le C\sum_{e\in F}\delta_e\)，也排除任何以基准单边总和趋零为充分条件的普遍连续拼合原则。两种反例可使用同一个固定耦合 \(\log3\) 和最大度三。

此外，每个真正 \(ab\)-源簇都必须通过 \(F_m\) 至少一条边，故源簇内开启的 \(F_m\) 边数期望至少为 \(1\)，而 (5.9) 的单边响应总和趋零。第五批的源簇开边下界没有一个一般图上的常数反向版本，即使先沿割集求和也是如此。

**范围。** 这些双树的体积随端点距离指数增长，耦合也没有取固定 \(\mathbb Z^3\) 的 \(\beta_c\)。不能由此否定完整临界三维中某个利用几何的比较；它排除的是仅凭有限图 GKS、有限能量和固定耦合提出的普遍拼合。

## 6. 随机删除集合：冻结与重新选择是不同导数

### 6.1 冻结原源簇后的正确积分

在基准 \(K\) 下取第一条 current \(n\sim\mathbb P_K^{ab}\)，令 \(C=C_n(a)\)，\(F(C)\) 为所有与 \(C\) 相接的物理边。目标源对为另一对固定的 \(c,d\)。给定 \(C=S\)，用 (4.1) 软删 \(F(S)\)；外层 \(C\) 的分布不随插值参数变化。于是

\[
\boxed{\quad
\mathbb E_K^{ab}\delta_{cd}(F(C);K)
=\frac1{G_{cd}(K)}\int_0^1
\mathbb E_K^{ab}\!\left[
\sum_{e\in F(C)}K_e
\operatorname{Cov}_{K^{t,C}}(\sigma_c\sigma_d,\sigma_e)
\right]dt.
\quad}
\tag{6.1}
\]

这是有限图上逐个 \(S\) 应用 (4.2) 后求和，或直接用非负性作 Tonelli。若 \(S\) 含 \(c\) 或 \(d\)，软删端点全部相接边在 \(t=0\) 使目标二点函数为零，线性积分仍然正确；无需在端点定义对数导数。

协方差模型依赖整个所选的 \(S\)。不能将其平均换成原模型的协方差，也不能把它与开边集合的概率拆成乘积。在另一个独立源对的取样中条件于第一簇是合法的；把目标自己的源对或 current 用于选择 \(F\)，则不再属于独立删除集合的情形。

### 6.2 若重新抽 current，必须加的 score 项

设 \(K(t)\) 是一个**确定的**可微正耦合族，\(\nu_t=\mathbb P_{K(t)}^{ab}\)。对有界的 \(A_t(C(n))\)，有限 current 的微分给

\[
\boxed{\quad
\frac d{dt}\mathbb E_{\nu_t}A_t(C)
=\mathbb E_{\nu_t}\partial_tA_t(C)
+\operatorname{Cov}_{\nu_t}\!\left(
A_t(C),\sum_e\dot K_e(t)\frac{n_e}{K_e(t)}\right).
\quad}
\tag{6.2}
\]

原因是
\(\partial_t\log w_{K(t)}(n)=\sum_e\dot K_e n_e/K_e\)，归一化导数恰减去其期望。参数停留在有限图正耦合的紧区间时，current 的指数矩使逐项微分成立；零耦合端点通过配分函数连续性另取极限，不直接代入 \(n_e/K_e\)。

若 \(A_t(S)=G_{cd}^{K(t)\setminus S}/G_{cd}^{K(t)}\)，且 \(S\) 不含目标源、删域仍连接二者，则

\[
\partial_tA_t(S)=A_t(S)\left[
\sum_{e\notin F(S)}\dot K_e L_{cd;e}(K(t)^{\setminus S})
-\sum_e\dot K_e L_{cd;e}(K(t))\right].
\tag{6.3}
\]

对删后恒断连或 \(S\) 含目标源的情形，\(A_t(S)\equiv0\)，其导数按零处理，不使用无定义的删域 \(L\)。这给出明确的域响应部分与选择测度部分。

若耦合改成 \(K^{t,S}\) 并依赖事后所选的 \(S\)，则 \(\mathbb P_{K^{t,S}}^{ab}(C=S)\) 是来自许多不同 Gibbs 测度的数值，不能未经共同归一化就把它们当成一个新的源簇分布。完整删除自己的源簇还可能直接使相应 \(ab\)-源分母为零。

### 6.3 score 项可以是全部变化

取两条源叶边 \(a\)-\(b\)、\(c\)-\(d\)，以一条耦合为 \(K\) 的桥 \(a\)-\(c\) 相接。第一 current 的源是 \(ab\)，桥 multiplicity 因而为偶数。若桥不开，删除第一源簇不影响 \(cd\) 相关；若桥开，第一源簇含 \(c\)，目标相关被删为零。因此

\[
\delta_{cd}(F(C))=1_{\{n_{ac}>0\}},\qquad
\mathbb E_K^{ab}\delta_{cd}(F(C))=1-\operatorname{sech}K.
\tag{6.4}
\]

对固定 current 的指示函数没有显式 \(K\) 导数，然而

\[
\frac d{dK}\mathbb E_K^{ab}\delta_{cd}(F(C))
=\operatorname{sech}K\tanh K
=\operatorname{Cov}_K^{ab}\!\left(1_{\{n_{ac}>0\}},n_{ac}/K\right)>0.
\tag{6.5}
\]

所以忽略重新选择源簇造成的协方差项，甚至会将一个严格正导数误算为零。

## 7. 实际临界 \(\mathbb Z^3\) 的块源删除上界

### 7.1 先在有限图保留正确取样权重

对非负有限权 \(f_x\)，定义不同源对的归一化

\[
V_f(K)=\sum_{a\ne b}f_af_bG_{ab}(K)>0,
\qquad
\pi_f^K(a,b)=\frac{1_{\{a\ne b\}}f_af_bG_{ab}(K)}{V_f(K)},
\]
\[
W_f(u;K)=\sum_xf_xG_{xu}(K).
\tag{7.1}
\]

对确定 \(F\)，精确消去源对分母，得到

\[
\boxed{\quad
\mathbb E_{\pi_f^K}\delta_{ab}(F;K)
=1-\frac{V_f(K^{\setminus F})}{V_f(K)}.
\quad}
\tag{7.2}
\]

由 (4.6) 逐项非负求和，并把 \(a=b\) 的非负交叉乘积加回去作上界，

\[
\boxed{\quad
\mathbb E_{\pi_f^K}\delta_{ab}(F;K)
\le \min\left\{1,
\frac{2}{V_f(K)}\sum_{e=\{u,v\}\in F}K_e W_f(u;K)W_f(v;K)
\right\}.
\quad}
\tag{7.3}
\]

瞬时物理响应同样满足

\[
\mathbb E_{\pi_f^K}L_{ab;e}
=\partial_{K_e}\log V_f(K)
\le\frac{2W_f(u;K)W_f(v;K)}{V_f(K)}.
\tag{7.4}
\]

这几式的 \(\pi_f^K\) 始终是**原模型**源权重。它们没有以变化后的源分布替换基准权重，也没有使用已被第 5 节反驳的单边拼合。

### 7.2 无限临界块中的统一空间控制

现在专取原题的完整最近邻临界自由态。记

\[
Q_R=[-R,R]^3\cap\mathbb Z^3,\quad
\chi_R=\sum_{x\in Q_R}G(x),\quad
\Gamma_R^2=\sum_{x,y\in Q_R}G(x-y),
\]
\[
V_R=\Gamma_R^2-|Q_R|,\qquad
W_R(u)=\sum_{x\in Q_R}G(x-u).
\tag{7.5}
\]

MMS 的合法坐标中边反射给：固定其余坐标时，\(G\) 关于每个坐标是偶且在非负半轴非增的。对一个非负偶单调序列，固定长度的中心区间求和最大；从中心区间向右平移一步，增加的右端项不大于删去的左端项。逐个坐标应用这个事实即得

\[
\boxed{\quad W_R(u)\le W_R(0)=\chi_R
\quad\text{对所有 }u\in\mathbb Z^3.\quad}
\tag{7.6}
\]

这一步只在完整的平移不变最近邻模型中使用；没有给任意孔洞图添加 MMS 假设。

同一无限态中的重叠计数为

\[
\Gamma_R^2=\sum_{z\in Q_{2R}}
\prod_{j=1}^3(2R+1-|z_j|)G(z)
\ge(R+1)^3\chi_R.
\tag{7.7}
\]

原始 [DCP, (1.7)] 的临界下界 \(G(z)\ge c(1+|z|)^{-2}\) 给 \(\chi_R\ge cR\)、\(\Gamma_R^2\ge cR^4\)。因此对足够大 \(R\)，

\[
V_R\ge\tfrac12\Gamma_R^2
\ge\tfrac12(R+1)^3\chi_R.
\tag{7.8}
\]

对角源对被去除只减去 \(|Q_R|=O(R^3)\)，没有改变 (7.8) 的量级。

将 (7.6)–(7.8) 代入 (7.3)，最近邻 \(K_e=\beta_c\) 得

\[
\boxed{\quad
\mathbb E_{\pi_R}\delta_{ab}(F)
\le\min\left\{1,
4\beta_c\,\frac{|F|\chi_R}{(R+1)^3}\right\}.
\quad}
\tag{7.9}
\]

IR 与 MMS 的点态上界 [DCP, (1.6)] 给 \(G(z)\le C(1+|z|)^{-1}\)、\(\chi_R\le CR^2\)，于是得到 (1.1)。对单条边，(7.4) 还给

\[
\sup_e\mathbb E_{\pi_R}L_{ab;e}\le C/R,
\qquad
\sup_e\mathbb E_{\pi_R}\delta_{ab}(\{e\})\le C/R.
\tag{7.10}
\]

这里上确界允许边在块内或块外，没有先限制其距源块的位置。

### 7.3 条件幂律加强及可用的随机版本

若另有

\[
G(z)\le C_\alpha(1+|z|)^{-\alpha},\qquad 0<\alpha<3,
\tag{7.11}
\]

则 \(\chi_R\le C R^{3-\alpha}\)，同一证明给

\[
\boxed{\quad
\mathbb E_{\pi_R}\delta_{ab}(F)
\le\min\{1,C|F|R^{-\alpha}\}.
\quad}
\tag{7.12}
\]

原题若完成第五批的固定幂全族紧性输入，可以取 \(\alpha=2\Delta\)；这里没有无条件选定这样一个指数。无条件版本只取 IR 所给的 \(\alpha=1\)。

如果随机有限集 \(F\) 与**本式目标源对 \((a,b)\sim\pi_R\) 独立**，可以先对 \(F\) 条件化，再用 (7.12)，得到 \(C R^{-\alpha}\mathbb E|F|\) 的上界。例如在有限盒或先作有限截断时，第一条独立 current 的源簇可以决定删除集合，而目标源对从另一份独立的块源测度取样。这个例子中，(7.12) 控制的是第二个目标源对的平均响应；没有假设无限临界 source cluster 有限或具有有限平均边数。

不能据此令 \(F\) 依赖本式自己的 \((a,b)\) 或其 source current 后仍沿用相同平均上界。对原来的四个分离宏观小盒，\(\pi_R\) 也并非相同取样；需要另行控制两个指定源盒的交叉二点归一化，本节不将实际块源结论直接当成四盒条件 D。

### 7.4 自由外盒的顺序

上述 (7.6)–(7.8) 是无限临界态的量，不在任意有限外盒直接声明。对固定 \(R\) 和有限 \(F\)，先在自由外盒 \(G_N\) 写出 (7.2)–(7.4)。有限图的相关满足 \(G_N(x,y)\le G(x-y)\)，所以对应 \(W_{R,N}(u)\le\chi_R\)。固定 \(R\) 的有限源和又给 \(V_{R,N}\to V_R\)，故所有充分大 \(N\) 有 \(V_{R,N}\ge V_R/2\)。这给外盒中同阶的统一上界，再取外盒极限。

对固定有限 \(F\)，降耦合后的相关也有自由体积极限，所以 (7.2) 的极限可由有限个源对逐项识别。若 \(F\) 随外盒随机变化，保持有限盒公式并要求目标源对独立，再用统一的 \(\mathbb E|F|\) 上界或其 \(\limsup\)；不凭逐个确定域的相关收敛交换随机域期望。最后才让 \(R\to\infty\)。

## 8. 源对依赖的选择会破坏确定删除上界

下面给一个固定耦合、连通、最大度二的精确反例，说明独立性要求不是排版细节。

在 \(N\) 个顶点的路径图上取所有边耦合 \(K>0\)，\(t=\tanh K\)。则

\[
G_{ab}=t^{|a-b|},\qquad
V_N=\sum_{a\ne b}G_{ab}
=2\sum_{r=1}^{N-1}(N-r)t^r\ge2(N-1)t.
\tag{8.1}
\]

令 \(\pi_N(a,b)=G_{ab}/V_N\)。删除一个确定的边 \(e_k=\{k,k+1\}\)，只影响位于它两侧的源对；对这些对，损失恰为 \(1\)。因此

\[
\mathbb E_{\pi_N}\delta_{ab}(\{e_k\})
=\frac{2\sum_{a\le k<b}t^{b-a}}{V_N}
\le\frac1{(N-1)(1-t)^2}\longrightarrow0
\tag{8.2}
\]

对 \(k\) 一致。然而在观察目标源对后，选择其唯一路径上的第一条边作为 \(F(a,b)\)，则

\[
|F(a,b)|=1,\qquad
\delta_{ab}(F(a,b))=1
\quad\text{对每个 }a\ne b.
\tag{8.3}
\]

即 \(\mathbb E_{\pi_N}\delta_{ab}(F(a,b))=1\)。这条被选择的边也必然位于真正 \(ab\)-源簇中，因为树上源路径各边 multiplicity 为奇数。故即使删除只含一条真实源簇边，也不能把“对每个确定边都小”与“按自己的源对选择的边平均也小”混为一谈。

这不是临界三维几何的反例；它精确排除对随机目标依赖集合省去选择条件的一般推理。

## 9. 核验、来源和仍未完成的实际估计

### 9.1 独立有限图核验

[deletion_response.py](../check/deletion_response.py) 与 [deletion_response.json](../check/deletion_response.json) 记录了可重跑的精确检查：

- 在 \(K=\log3\) 下，固定一个全局自旋，以整数 Boltzmann 权重 \(9\)（同号）与 \(1\)（异号）独立枚举自旋。四个偶环逐条核对 (5.1)–(5.2)。
- 递归双树深度 \(m=0,1,2\) 的直接自旋枚举，独立核对两端消元、叶耦合导数、逐条删除总和及全部删除断连；没有只将同一个递推实现两遍。
- 对 \(m=0,\ldots,10\) 用 `Fraction` 核对递推和 (5.6)–(5.8) 的有理界；大分子的完整值不填进报告，只保留精确断言及可读数值。
- 在四边环的每条边上，核对 \(s=0,\log(3/2),\log3\) 的软删除闭式，共 12 项；还记录 (6.5) 的纯选择导数及路径图目标依赖反例。

全部通过。临界 \(\mathbb Z^3\) 的块源上界依靠正文的解析证明，未用这些有限图数值代替。

### 9.2 一手来源及核验范围

**[DCP]** H. Duminil-Copin, R. Panis, *New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，v2 2025-01-10。已再次核读自由最近邻模型定义、无限范数约定，以及 (1.6) 的 \(r^{-1}\) 上界和 (1.7) 的临界 \(r^{-2}\) 下界。本稿不依赖 \(\eta\) 或 \(\nu\) 已存在。

**[ADC]** M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and φ⁴₄ models*, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)，v4 2021-06-17。已再次核读 §5.1、(5.2) 的合法坐标反射范围。本文仅使用有限图四点符号、一般 current 结构和最近邻二点单调性；没有移用四维 Gaussian 主定理。

有限图 GKS 的独立证明已留在 [translation-restoration.md](translation-restoration.md) §8；四点 Lebowitz 符号、重复标签和增强一次访问公式的原始核验见 [current-intersection.md](current-intersection.md)。本稿的软删除、积分、反例和选择导数均在正文直接证明。

检索中另外读到 Sokal 1979 年 *A rigorous inequality for the specific heat of an Ising or φ⁴ ferromagnet* 的[原刊摘要](https://www.sciencedirect.com/science/article/pii/0375960179906339)，其明确给的是比热上界。本文没有把未逐条读取的该文不等式当作临界局部能量的下界。本轮原始检索没有找到可直接补上所需短偶对响应正幅度的定理；这不是声称不存在这样的定理。

### 9.3 可接续的缺口

单边方面，(3.8) 将待控制量固定为一个短偶对四点抵消；目前只有非负性和增强占据上界。多边方面，正确证书是 (4.2) 或 (4.4)，一般图反例要求保留沿删除过程变化的响应。实际临界块源方面，(7.9) 给出了可用的上界和小删除规模障碍，但不保证一个宏观随机源簇具有非消失的删域作用。

因此后续真正需要的估计仍是：在完整最近邻临界三维及明确的独立四盒源取样下，证明随机孔洞沿路径的物理能量协方差没有消失得过快，或直接给其积分正下界。不能以基准单边响应的符号、总和、确定区域命中或一维插值的形式正确性代替这项实质工作。
