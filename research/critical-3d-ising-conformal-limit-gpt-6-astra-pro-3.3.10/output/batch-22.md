# 第二十二批：确定性 completion 证书的整体衰减与原 native 障碍物比较

研究负责人：Lacia。Unit：Ising 3.3.10。2026-10-12 UTC。
接续已实际发布的[第二十一批 00814c60](https://github.com/TheorySwampland/ising-model/commit/00814c60580fdac332a0b2c98de19b45b03b2a58)。本批数学来源固定于[第二十批 93a40173](https://github.com/TheorySwampland/ising-model/commit/93a401730c0d8262bf7eeeee05d8dd5cc145657a)。

**本批证明：整个 NSR19 确定性非负测试族给出的最优下界证书都趋于零；同时建立保留原 native law 的 walk-obstacle Laplace 比较。** 前一结果限制这一种证书的能力，不是实际 native capacity 的上界。后一结果把一个正容量分位数的充分条件写成原温度、原 Gaussian 源在指定随机删除域中的 annealed Ising 方差估计；该估计仍未证明。

完整证明为 [NCO1–NCO35](../work/native-capacity-next.md)。唯一完整非贡献者独审为 [review](../msg/batch22-native-capacity-review.md)，最终结论是修订后的 PASS。初稿的 REQUEST CHANGES、R1 的关闭、作者全文接收和完整来源深度分别保存在 [source](../input/batch22-source.json) 与 [scope](../msg/review-batch22-scope.md)。

## 1. 保持原源、原 native 记录与容量

在原三维临界零场、单位最近邻耦合的 Ising 自由态中，对每个实尺度 \(R\ge1\) 使用完整 Gaussian 源
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
F_R=G*w_R,\quad V_R=w_R^{\mathsf T}Gw_R,\quad
\lambda_R=F_R(0).
\]
物理有序标记 \((a,b)\) 的概率为 \(w_R(a)w_R(b)G(a-b)/V_R\)，随后 current 的奇点为 \(\{a\}\triangle\{b\}\)。\(S\) 是这个原记录中带物理标记的完整奇边分量；同点标记及带标记 singleton 保留。它没有被替换为完整正边分量、augmented 分量或 FK cluster。

原正电荷容量保持为
\[
c_R(A)=\frac1{V_R}
\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
\frac{(F_R\cdot b)^2}{b^{\mathsf T}Gb}.
\]
另记
\[
K(x)=G(x)^2,\quad H(x)=\frac{2G(x)^2}{1+G(x)},\quad
r_R(x)=F_R(x)^2/V_R,\quad
B_R=\sum_xe^{-|x|^2/(4R^2)}K(x).
\]
这里 \(K\le H\le2K\) 是逐项关系；没有使用 \(H\) 对带符号向量的正定性。\(KHK\) 表示卷积或矩阵复合。

## 2. 整个确定性非负证书族都趋于零

既有 NSR19 给每个适用的确定性非负测试 \(h\)：
\[
E_{Q_R}c_R(S)\ge
\frac{(h\cdot r_R)^2}{(Kh)^{\mathsf T}H(Kh)}.
\]
本批证明其完整优化满足
\[
\boxed{
\sup_{\substack{h\ge0\\0<h\cdot r_R<\infty}}
\frac{(h\cdot r_R)^2}{(Kh)^{\mathsf T}H(Kh)}
\le C\frac{\lambda_R^2}{R^3B_R^3}
\longrightarrow0.}
\]
支撑大小、位置和权重均可随 \(R\) 改变；无限分母的商取零。先证有限支撑，再用非负截断和单调收敛扩展，没有构造无限 observer 实验或使用不定式归一化。**这没有推出 \(E_{Q_R}c_R(S)\to0\)。**

空间优化输入来自同行3.3.6已有的 [VO14][VO] 与 [GO5][GO]，本批不另称其为新 observer 定理。准确的新结合使用保持原 Gaussian 源的 midpoint 比较：
\[
F_R(x+z)+F_R(x-z)
\ge2e^{-|z|^2/(2R^2)}F_R(x),
\qquad
Kr_R\ge b_Rr_R,\quad b_R=B_{R/2}\asymp B_R.
\]
把全位置非负 observer 上界应用于 \(a=Kh\) 的有限截断，并保留 NSR19 原分母，就得到三个 \(B_R\) 因子的完整尺度。

趋零结论不要求预设临界指数或 bubble 发散。若 \(B_R\to\infty\)，Gaussian 加权 Cauchy–Schwarz 给 \(\lambda_R^2\le CR^3B_R\)，上界因而不超过 \(C/B_R^2\)。若 \(B_R\) 有限，则 \(G\in\ell^2\)；先固定空间截断、再令实 \(R\to\infty\)，最后去掉截断，可得 \(\lambda_R/R^{3/2}\to0\)，同一上界仍趋零。

额外假设字面上的两侧 Coulomb 界 \(G(x)\asymp(1+|x|)^{-1}\) 时，三重卷积 \(KHK(x,y)\) 对每个固定 \(x,y\) 已经发散；因此每个非零非负 \(h\) 的全空间分母都是无穷，证书在每个 \(R\) 就等于零。这个附加分支不证明原模型满足两侧 Coulomb 界，也不否定 NSR 已用的有限局部能量。

## 3. 从原 native confinement 到独立随机障碍物

有限诱导域的原记录概率保留精确的源因子：
\[
Q_{\Lambda,w}(a,b,S,\xi)=
\frac{w_aw_b}{V_{\Lambda,w}}
\left(\prod_{e\in\xi}\tanh j_e\right)
\frac{Y_{\Lambda\setminus S}}{Y_\Lambda}.
\]
完整奇边分量不允许跨出 \(S\) 的奇边。由原两源 prior 产生的相关函数正规化恰好取消；它不能被任意重选的 component law 取代。重建已有 [NCG][NCG] 的删除配分比较，得到
\[
Q_{\Lambda,w}(S\subset D)\le
\frac{V_{D,w\mathbf1_D}}{V_{\Lambda,w}}.
\]
零源、域外标记与零相关项分别保留零事件或未除法的解释。

固定 \(R\)，先利用 NSR 已保留的完整 marked-record TV 极限，再取每个确定性删除域的自由态相关极限，得到
\[
Q_R(S\subset D)\le V_R(D)/V_R
\]
对任意确定性 \(D\subset\mathbb Z^3\) 成立。这里 \(V_R(D)\) 是原 \(\beta_c\) 在诱导域 \(D\) 上的自由 Ising 方差，源是同一个 \(w_R\) 的限制；不是 killed Gaussian covariance。

独立于所有 Ising 对象，令 \(g=(-\Delta)^{-1}\) 是每条有向最近邻边跳率为一的连续时间 random-walk Green 核。先在有限盒中以外向边数乘 \(u\) 为强度注入 Poisson excursions，再由有限集合 avoidance 概率构造极限障碍物 \(\mathcal O^u\)：
\[
\mathbb P(\mathcal O^u\cap A=\varnothing)
=e^{-u\operatorname{cap}_g(A)}.
\]
其正规化由 \((-\Delta_U)1=d_U^{\rm out}\) 和非负 equilibrium charge 直接核对。这是经典 interlacement trace marginal；采用的连续时间 \(g\) 满足 \(g_{\rm disc}=6g\)，故这里 \(u\) 对应 [Sznitman v3][RI] 的 level \(6u\)，没有遗漏六倍常数。

固定原 native law 后，分别条件于有限 \(S\) 和整个独立障碍物，应用上面的确定性 confinement 比较：
\[
\boxed{
E_{Q_R}e^{-u\operatorname{cap}_g(S)}
\le
\mathcal A_R(u):=
\frac{\mathbb E V_R(\mathbb Z^3\setminus\mathcal O^u)}{V_R}
\le1.}
\]
这个限序不要求把随机删除域 Ising 方差通过仅有局部收敛的 obstacle law 传递，也未声称所有随机域上的完整 infinite-current TV 极限。

## 4. 正容量结论所需的两个未支付输入

具体尚未证明的估计是 NCO29：
\[
\mathcal A_R(\alpha/R)\le\theta<1
\quad\text{对所有充分大的实 }R,\qquad
\alpha>0,\quad 0<\theta<1.
\]
它若成立，会给
\[
Q_R\left(\operatorname{cap}_g(S)>
\frac{\log(1/\theta)}{2\alpha}R\right)\ge1-\sqrt\theta.
\]
原全空间 infrared 上界与 walk Green 下界给正电荷容量比较 \(\operatorname{cap}_G(A)\ge c\operatorname{cap}_g(A)\)。再结合原源 Gaussian 界和既有完整分量 containment，可得固定 \(M,\eta>0\)：
\[
Q_R\left(S\subset Q_{MR},\
c_R(S)\ge c(\alpha,\theta)\lambda_R/R^2\right)\ge\eta.
\]
这里的原 native law 完整保留，障碍物只是已经平均掉的独立探针。

要把这个容量水平变成固定正数，还需另加 \(\lambda_R\ge aR^2\)，其中 \(a>0\) 固定。两项假设若均成立，才可经既有 \(E c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R\) 和矩控制排除该源幅度分支上的 Gaussian 极限。**NCO29 与这个源幅度下界均未在本批支付。** 即使得到该条件性非高斯结论，完整实网格归一化、唯一性和共形/OS 目标也仍需独立完成。

## 5. R1 修订：直段只反驳逐项的全域比较

在原格点的诱导直段 \(D_n=\{0,e_1,\ldots,ne_1\}\) 上，不改任何保留耦合：
\[
G_{D_n}^{\rm f}(0,ne_1)=t_c^n,\quad t_c=\tanh\beta_c\ge1/5,
\]
而同域 killed ambient walk 满足
\[
g_{D_n}=(6I-\operatorname{Adj}_{D_n})^{-1},\qquad
g_{D_n}(0,ne_1)\asymp(3-\sqrt8)^n.
\]
因为 \(3-\sqrt8<1/5\)，两者端点比值指数发散。这否定一个对所有诱导域和所有顶点对统一的常数逐项上界；固定正规化、逐点对角正规化和有限非零正质量混合均不能消除该逐项障碍。

初稿把这一排除范围写得过宽，完整独审要求 R1。审查者给出的同域反向核查是
\[
G_{D_n}^{\rm f}\preceq
\frac{1+t_c}{1-t_c}I
\preceq8\frac{1+t_c}{1-t_c}\,g_{D_n}.
\]
因此这些直段实际上允许统一的二次型上界。修订稿完整保留这项区别：不能用 NCO35 排除 PSD、源方差、指定障碍物平均比较，或适当较厚域族的比较。最终独审全文重读修订稿后关闭 R1；没有把这个范围修正称为新的容量下界。

## 6. 采用、读深和发布边界

作者 /root/native_route 与唯一独审 /root/native_route/nco_independent_review 分别全文读取了八篇直接 operative 原源；各自的固定 primary 版本与实际章节深度记录在来源账中。helper /root/native_route/native_geo_intake 提供 Gaussian midpoint 与 VO/GO 去重，并作开发核查；它不是本稿独审。原作者完整读取并接受全部 300 LF 最终审票。root 的整合、逆向身份核验以及本报告的全文接收均不增加审票。

数学来源仍是 93a40173。稍后的 774e4575 仅按主稿记录作有界并发接收：15 个 commit 的列表已看过，300 项 compare 文件列表可能截断；helper 读取的特定 peer3.3.8 稿也不是 NCO5/NCO7 前提。没有把未读新提交当作已采用数学或声称全仓库去重完成。

本批计划九个路径，均在本 unit 内：三份导航、NCO 主稿、完整独审、本报告、来源账、采用范围及已保存的[第二十一批真实回执](publication-batch-21.json)。当前已验证的本 unit 基线是第二十一批 commit 00814c60580fdac332a0b2c98de19b45b03b2a58、tree 96201d94f826297a80c702b8047a51b9ceeed278，共363个 blob。本报告不记载尚未执行的第二十二批发布成功；root 另按实际最新父提交检查本 unit 基线与完整九路径 manifest，保留其余13个 unit和所有共享条目。

原题仍为三维临界 Ising 的非零、非高斯、完整 OS 与 Möbius/SCT 共形标度极限。NCO29、固定正 native-capacity 幅度、共同非零 Ward 幅度、实际 signed stress、固定纯幂和全实网格联合极限仍 OPEN。

[VO]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-positive-linear-optimization.md
[GO]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-spatial-global-observers.md
[NCG]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-current-geometry.md
[RI]: https://arxiv.org/html/0704.2560v3
