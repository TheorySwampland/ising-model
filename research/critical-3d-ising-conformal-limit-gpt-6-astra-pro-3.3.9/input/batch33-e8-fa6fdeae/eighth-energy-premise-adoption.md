# Development 59：旧八阶估计的前提补齐与采用范围

**Unit：Ising 3.3.5。日期：2026-10-12 UTC。采用责任人：/root。原问题：OPEN。**

本记录把两个不同时间的证明接在一起：Development 55 已冻结的条件性八阶估计，以及本轮 Development 59 对其四阶、六阶耦合单调性前提的自足证明。结论在下列有限模型及原源适配条件内成立。旧稿、旧来源记录和旧条件审查均保留原字节；本记录不把旧审查改记为对新证明的审查。

新 AM 证明的正式审查票与本采用记录的精确文件身份，由同目录的 batch59-intake.json 在实际完整摄取后绑定。本记录不预填自己的未来提交或远端读回成功。

## 1. 被补齐的恰是哪些前提

取任意有限零场铁磁 pair-Ising 模型，所有耦合有限且非负。物理自旋为 \(\sigma_x\in\{-1,1\}\)。对 \(2m\) 个带标签的格点出现次数，允许任意重复，记
\[
U_J(A)=(-1)^{m+1}\kappa_J(A).
\]
[本轮全阶证明](../batch33-om-bf341866/all-order-coupling-monotonicity.md) AM-2 给出
\[
U_J(A)\ge0,\qquad
\partial_{J_{uv}}U_J(A)\ge0\quad(u\ne v).
\]
零耦合、缺失边的添加、诱导子模型和重复格点都包含在量词中。AM-21 另外给出额外两个物理格点重合时的准确切割恒等式；它不引入物理自环。

因此旧八阶稿的两个前提现在有独立于所审外部辅助命题的证明：
\[
\mathrm{H4Mon}:\quad-\partial_J\kappa_4\ge0,\qquad
\mathrm{H6Mon}:\quad \partial_J\kappa_6\ge0.
\]
AM-15 还给出旧 E8-17--20 所需的删除差非负性。若某个格点被删，补集对应观测量是零变量；若所有格点保留，先令跨删除集的边耦合为零，再沿非负耦合路径恢复。这里没有把保留的孤立自旋当成零变量，也没有使用“零耦合时所有高阶累积量都为零”的错误初始化。

AM 证明的关键顺序是
\[
S_1\ \Longrightarrow\ M_1\ \Longrightarrow\ S_2\
\Longrightarrow\ M_2\ \Longrightarrow\cdots,
\]
其中 \(S_m\) 为本阶物理符号，\(M_m\) 为本阶耦合单调性。证明 \(M_m\) 时，最高阶删除差只用上界 \(D_C\le U_\Lambda\)；乘在它后面的分拆多项式只包含已经证明非负的较低阶删除差。对根的出现次数取平均，再交换额外两格点并取补集，正好给出耦合乘法法则中的系数一。完整的 ghost-current 归一化、翻色双射和分量分解已写在 AM-3--8，而不是作为未审的高阶关联不等式使用。

这是一条单独的证明路线。全阶符号的原定理归属 Shlosman，全阶单调性陈述对应 Camia--Jiang--Newman Theorem 1；本记录不声称新的定理陈述优先权或完整文献新颖性。参见 [CJN v2](https://arxiv.org/html/2207.12247v2) 和 [Shlosman 原刊页面](https://link.springer.com/article/10.1007/BF01221652)。本轮外部阅读的精确范围在 AM 作者及审查来源记录中，未取得的外部全文没有被当作已读证明。

## 2. 原源、观测率和归一化

保留旧 E8-2--8 的同一个有限实验：
\[
X_w=\sum_{x\in\Lambda}w_x\sigma_x,\qquad w_x\ge0,\qquad
F_i=E_0(X_w\sigma_i),\qquad q_iF_i\le\alpha w_i.
\]
所有未观测的物理源项仍在 \(X_w\) 中。令
\[
s_i=\sqrt{q_i}\sigma_i,\quad
A=\operatorname{Cov}_0(s),\quad
\rho=\|A\|_{\mathrm{op}}\le\alpha,\quad
T_0=\|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\mathrm{HS}}^2.
\]
这里的 \(A,\rho\) 用旧稿说明的源活跃坐标；零速率或源独立分量只去掉本来为零的源张量坐标。

在把 AM 的物理格点结论线性组合成旧耦合切割时，外部 \(w,q\) 保持固定。没有对源适配条件本身求导，没有插入随耦合重新计算的观测率。即使 \(X_w\) 包括未观测自旋，逐项展开同样合法。

## 3. 现在可以采用的完整八阶结果

将上述前提代入[旧八阶主稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-11-2224/eighth-cumulant-relative-energy.md)的完整 E8-22--39 收缩证明，得到
\[
\boxed{\quad
\|\kappa_{8,0}(X_w,s^{\otimes7})\|_{\mathrm{HS}}^2
\le136^2\alpha^4T_0.
\quad}
\]
左侧是完整的七个自由观测指标平方和，保留所有碰撞项。它不是重复对角上的估计，也没有额外的 \(V=E_0X_w^2\) 项。

旧证明的数值收缩已经有一份完整的[条件性非作者审查](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-11-2224/review-eighth-cumulant-relative-energy.md)。本轮 root 重新完整读了旧主稿 480 LF、作者来源 162 LF、该审查 247 LF，并核对新 AM 的量词恰好覆盖旧前提。新的 AM 非作者审查认证新有限证明及此前提替换接口；它们没有冒充对旧 E8 每个数值收缩的第二、第三次完整审查。

单自旋给
\[
\kappa_4(\sigma)=-2,\qquad \kappa_8(\sigma)=-272,\qquad
\frac{\|\kappa_8(w\sigma,(\sqrt q\,\sigma)^{\otimes7})\|^2}
{\|\kappa_4(w\sigma,(\sqrt q\,\sigma)^{\otimes3})\|^2}
=136^2q^4.
\]
取 \(\alpha=\rho=q\)，等号成立。因此 136 是平方根相对常数，\(136^2\) 是本有限适配类的锐平方常数；不声称实际三维临界格子饱和它。

同一个物理八阶符号和源线性性保留完整确定性源立方体：
\[
\boxed{\quad
\sup_{0\le\eta\le w}
\|\kappa_{8,0}(X_\eta,s^{\otimes7})\|^2
\le136^2\alpha^4T_0.
\quad}
\]
右侧、观测率和上界源始终是原来的 \(w,q,T_0\)。不要求每个 \(\eta\) 独立满足重新适配的条件。空活跃集的张量为零；非空活跃集有
\(-\kappa_4(X_w,s_i,s_i,s_i)=2q_i^{3/2}F_i>0\)，所以原归一化非退化。

本轮 [Development 57](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/sixth-frames-and-mixed-contraction.md) 还单独给出更强的
\[
I_6\le16\rho^3T_0\le16\alpha^3T_0.
\]
它提供旧 E8-16 的另一条无 H4Mon 证明，但 AM 对完整八阶前提的补齐并不以该新框架为前提。Development 56 的独立六阶符号与锐六阶能量证明同样保留自己的独立路线。

## 4. 原始初始 Gram 三项费用

只在有限模型且 \(T_0>0\) 时，保留旧 E8-43 的同一概率法则：
\[
d\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}\,
g(C,D)\,d\mathbb Q_k(C)d\mathbb Q_k(D),
\qquad g=\langle B_C,B_D\rangle_{\mathrm{HS}}.
\]
这里是共享根的两份原根分量法则、四条原 currents、原 Gram 倾斜和原 \(T_0\)；先在 \(\mathbb Q_k\) 下取均值，再平方。

旧 E8-44--45 的完整展开及刚补齐的删除符号给
\[
\boxed{\quad
E_{\Pi_0}\frac{\langle D_C^{(6)},D_D^{(6)}\rangle}{g}
+60E_{\Pi_0}\langle D_C^{(4)},D_D^{(4)}\rangle
+240E_{\Pi_0}g^2
\le136^2\alpha^4.
\quad}
\]
系数 60 和 240 分别保留全部十五个 \(2+4\) 项与十五个三对分拆项。每个被积函数非负，原根在两个完整分量中使 \(g\ge q_k^2>0\)。这支付的是三项指定的**初始有限模型**费用。

普通自旋张量的无限体积极限不等于构造无限 current 法则。本记录没有因此定义无限 \(\Pi_0\)，也没有把上式替换成后验时刻的同名不等式。

## 5. 每个固定实尺度的原临界自由态

按照旧 E8-46--47 和已读原校准，固定任意实数 \(R\ge1\)，保持
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R,
\quad X_R=\sum_xw_R(x)\sigma_x.
\]
取真正的有限自由盒，保留原 \(\lambda_R,q_R\) 和盒内完整源。域比较给相同的适配常数 \(\alpha=1\)。先用有限圆柱矩收敛和可求和的完整源尾处理每个固定张量坐标，再对完整非负平方和用 Fatou，得到
\[
\boxed{\quad
T_{8,R}\le136^2T_{4,R},\qquad
T_{4,R}=6V_RJ_3(R),\qquad R\ge1.
\quad}
\]
完整确定性源立方体也通过同一限序。没有选择整数尺度或子序列，没有引入盒依赖校准，没有声称对 \(R\) 一致的自由盒收敛速率。

## 6. 固定正观测时间的缺口仍保留

这些八阶估计发生在**零物理场／初始时刻**。原 Gaussian 观测在 \(t>0\) 产生符号混合的后验场；AM 不在这些场上给出高阶符号或高阶耦合单调性。

[Development 58](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-12-0118/relative-sixth-flow.md) 已把原相对第四累计预算压到明确的正时间八阶费用：
\[
\liminf_{n\to\infty}\int_0^T
W_T(v)\,\mathfrak F_{8,R,I_n}(v)\,dv
\le C_\tau T_{4,R},\qquad 0<T\le\tau<1.
\]
这正是该稿 **RF39 的未证明条件**；\(W_T\) 是 RF32 的固定非负核，\(\mathfrak F_8\) 用原有限记录法则及期望外的确定性全源最大值。零时刻的 \(T_{8,R}\) 上界不能替代此条件。将它粗放换成 \(CV_R\) 又会留下原来的相对 \(T^4/J_3(R)\) 代价。

全阶零场符号也没有给出统一阶数增长估计或可收敛的时间 Taylor 级数。既有单观测例已经证明其真实时间函数具有全部有限右导数而 Taylor 收敛半径为零；本次采用不改变该边界。

## 7. 原始联合目标与记录边界

原题仍要求在指定三维临界最近邻自由态中，存在一个固定 \(c>0\) 和一个固定 \(\Delta_\sigma\in(1/2,1)\)，使全部正实网格趋零时收敛到同一个非高斯温和分布场，且全实 Schwartz 混合矩、完整标量 OS（含聚类）、光滑分离点函数、单位 Riesz 二点核和全部有限可容许 Möbius/SCT 协变同时成立。本次前提补齐没有完成该联合命题，也没有把它反证。

本记录只写入本轮新隔离目录。各 unit 地位相同；当前外部同行进展的实际阅读范围保持在本轮远端审计记录中。旧会话后台终止及未发布内容完全恢复继续为 UNKNOWN。所有数学推导、常数、归一化与限序均为手工核查，程序只用于文本、JSON、路径及 Git/字节身份。

