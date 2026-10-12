# 有限磁源试验的恢复缺陷与光滑标量的观测精度

Ising **3.3.7**，batch **012**，2026-10-12 UTC。作者：recovery012。**冻结 v1，待非贡献者完整独审**；完整原题 **OPEN**。

**贡献与审查边界。** 本作者独立形成有限 bulk 磁源、统计试验比较及多层通道候选，随后读旧 LS、NC、plane-rank、IF 和真正采用的完整 review。本文有限源 likelihood 的二阶 Gram 极限、参数窗口一致性、任意随机恢复核的总变差下界由本作者形成。§9 的固定光滑 bump 精确编码种子、§10 的有限能量熵/精度种子由 **root 提供**，作者逐项重建；root 另提醒二阶 likelihood Gram 不能识别整个平面试验，本文保留该范围。故 root 不是本整包的非贡献者独审人。正式独审另行记录。

## 1. 保留的结果及没有重复的接口

本文给出两个不同层次的原模型结论。

1. **Gaussian bulk 分支的必要统计限制。** 假定固定纯幂、全实网格 H2，另假定 bulk 法则沿全实网格收敛且为 Gaussian。对任何固定有限个线性独立、严格离开平面的光滑 bulk 磁源，在一个避开零的紧参数窗口中，完整微观平面的源试验不能从任何固定有限、固定正噪声的光滑 trace 试验恢复。结论允许解码器随网格变化、任意 Borel、任意随机化。其总变差误差有一个明确的正下界，而且该常数不依赖所选固定观察窗口、光滑测试数或正噪声大小。网格极限必须在这些观察参数之前。
2. **不需要 H2 的精度校准。** 对预先给定的任意可数网格序列，同一个正的紧支撑光滑 bump 可以使一个无噪声实数精确编码其支撑窗口内的全部自旋。足够快趋零的观测噪声仍允许逐位恢复；但原最近邻模型的有限能量要求，平均逐位错误趋零时噪声至少为窗口自旋数的指数小量。

第一项并非从旧正余量换一个 Fisher 名称：它处理有限磁源的完整 likelihood、紧参数窗口、最优可变 Borel 解码以及任意反向 Markov 核，给二点参数试验的 TV 缺陷。第二项防止把“固定光滑实值坐标”未经证明地视为粗粒化观察。

以下旧事实不计为本文新增：LS 的全部微观线性最优值和正余量；NC 的平面热浴慢谱；plane-rank 的 Gaussian innovation、连续速率/Hankel 秩；IF 的点源 Fisher/Shannon 字典；CP12–CP14 的固定有限 Gaussian 平滑与条件投影极限次序。本文没有再做多层塔式恒等式或有限 Gaussian 状态秩计算。

## 2. 原模型、源族及明确的条件分支

始终以原状态
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 \Phi_a(f)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \quad c>0,\quad \tfrac12<\Delta<1
 \tag{RO1}
\]
为零源基准。耦合为三维最近邻单位耦合，零外场，无限体积临界自由态。所有网格极限均为 **全部实数** \(a\downarrow0\)，不是一个可选子列。

H2 是每对实 \(f,g\in C_c^\infty(\mathbb R^3)\) 的
\[
 E_\mu[\Phi_a(f)\Phi_a(g)]\longrightarrow
 Q(f,g):=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy .
 \tag{RO2}
\]
它仍未证明。§3–8 另外研究以下 **G 分支**：每个固定有限 Schwartz bulk 向量的法则沿全部实网格收敛到 centered Gaussian 向量，协方差为 \(Q\)。这是待排除的条件分支，不是原 Ising 的已证 Gaussian 结论。BS4 在该分支下支付 bulk 与固定有限原格点 trace 的联合 Gaussian 收敛；这里不另假定一个观察代数极限。

固定有限个实线性独立测试
\[
 f_1,\ldots,f_r\in C_c^\infty((0,\infty)\times\mathbb R^2),
 \qquad r\ge1.
\]
它们的联合支撑包含在一个固定紧集内，与 \(P=\{t=0\}\) 的距离严格为正。写
\[
 \mathbf U_a=(\Phi_a(f_1),\ldots,\Phi_a(f_r)),\qquad
 \theta(t,z)=(-t,z),\qquad f_u=\sum_{j=1}^r u_jf_j .
 \tag{RO3}
\]
对任意有限参数 \(u\in\mathbb R^r\)，定义实际磁源扰动
\[
 \frac{d\mu_{a,u}}{d\mu}
 =\frac{e^{u\cdot\mathbf U_a}}{Z_a(u)},\qquad
 Z_a(u)=E_\mu e^{u\cdot\mathbf U_a}.
 \tag{RO4}
\]
每个固定 \(a\) 的源有有限格点支撑；外场恰为
\(h_x=ca^{3-\Delta}f_u(ax)\)。源不改变最近邻耦合，且没有直接作用在平面点。RO4 是对所指定零场态的有限局部 tilt，不引入另一种临界态或重新调节 \(c,\Delta\)。

记 \(\tau_z=\sigma_{(0,z)}\)、\(\mathcal B=\sigma(\tau_z:z\in\mathbb Z^2)\)，完整平面空间为
\(E=\{-1,1\}^{\mathbb Z^2}\)。令 \(\pi_{a,u}\) 为 \(\mu_{a,u}\) 在 \(E\) 上的边缘法；\(\pi_{a,0}=\pi\) 不依赖 \(a\)。其 likelihood 是
\[
 \Lambda_{a,u}(\tau)
 =\frac{E_\mu[e^{u\cdot\mathbf U_a}\mid\mathcal B]}{Z_a(u)},
 \qquad \frac{d\pi_{a,u}}{d\pi}=\Lambda_{a,u}.
 \tag{RO5}
\]
它在每个固定网格正且有界。无穷平面是标准 Borel 空间，所需条件分布和 Markov 核均存在。

### 2.1 三个有限矩阵

定义
\[
 V_{ij}=Q(f_i,f_j),\qquad
 C^{\rm ref}_{ij}=Q(f_i,\theta f_j),\qquad
 L_{ij}=Q^{\rm pl}_{0,0}(p_{f_i},p_{f_j}),
 \qquad R=C^{\rm ref}-L .
 \tag{RO6}
\]
其中沿用 LS 的显式回归核
\[
 p_f(z)=\int_{t>0}\int_{\mathbb R^2}
 f(t,w)\frac{1-\Delta}{\pi}
 \frac{t^{2-2\Delta}}{(t^2+|z-w|^2)^{2-\Delta}}\,dw\,dt,
 \tag{RO7}
\]
且
\(Q^{\rm pl}_{0,0}(h,k)=\iint h(z)k(w)|z-w|^{-2\Delta}\,dz\,dw\)。
\(p_f\) 可有符号，光滑且衰减为 \(O((1+|z|)^{-(4-2\Delta)})\)；它一般不是 Schwartz。LS 的尾论证支付 RO6–RO7。

LS1/LS36 识别完整微观平面线性预测的极限为 \(L\)。LS39–LS44 另给每个非零严格上半实源
\[
 R_\Delta(f)=Q(f,\theta f)-L_\Delta(f)>0.
\]
线性独立性使 \(f_u\ne0\) 对 \(u\ne0\)，故
\[
 u^{\mathsf T}Ru=R_\Delta(f_u)>0\quad(u\ne0),\qquad
 \lambda_*:=\lambda_{\min}(R)>0 .
 \tag{RO8}
\]
这是采用旧 strict signed 余量后的有限维紧性推论，不是重新证明 Gaussian 速率秩。\(L\) 可奇异；下文不假定其可逆。

## 3. 全源强指数尾与紧参数一致性

选一个固定非负 \(g\in C_c^\infty((0,\infty)\times\mathbb R^2)\)，使
\(g\ge\sum_j|f_j|\)。H2 允许选 \(a_0>0\) 和有限 \(V_g>0\)，满足
\[
 \sup_{0<a\le a_0}E\Phi_a(g)^2\le V_g.
 \tag{RO9}
\]
例如可先取 \(V_g=2Q(g,g)\)，再由 H2 缩小 \(a_0\)。

**引理 RO1。** 对全部 \(0<a\le a_0\)、\(u\in\mathbb R^r\)、\(s\in\mathbb R\)，
\[
 E e^{s u\cdot\mathbf U_a}
 \le \exp\!\left(\tfrac12s^2|u|^2V_g\right),\qquad Z_a(u)\ge1.
 \tag{RO10}
\]
特别，对每个 \(T<\infty\)，
\[
 \sup_{a\le a_0,\ |u|\le T}E_\pi\Lambda_{a,u}^4
 \le K_T:=e^{8T^2V_g}.
 \tag{RO11}
\]

**证明。** 已完整读取的 BS29–BS30 及其完整 review 给原零场铁磁模型的配对上界：非负系数线性自旋和 \(X\) 满足
\(EX^{2k}\le(2k-1)!!(EX^2)^k\)；signed 系数的偶矩由绝对系数包络控制。这是维度无关 current pairing 界，未采用四维 Gaussianity。

\(|f_u|\le|u|g\)，所以
\[
 E(u\cdot\mathbf U_a)^{2k}
 \le(2k-1)!!(|u|^2V_g)^k.
\]
零场翻转对称使所有奇矩为零。在每个固定网格自旋和有界，指数 Taylor 级数可积，求和给 RO10；Jensen 给 \(Z_a(u)\ge e^{E(u\cdot\mathbf U_a)}=1\)。条件 Jensen 以及 RO10（\(s=4\)）给
\[
 E\Lambda_{a,u}^4
 \le E\left(\frac{e^{u\cdot\mathbf U_a}}{Z_a(u)}\right)^4
 \le e^{8|u|^2V_g}.
\]
证明完毕。这里始终使用绝对源包络的方差，没有将它换成 signed 源自己的方差。\(\square\)

同一论证给任意固定阶的指数矩；对反射源族 \(\theta f_j\) 亦然。对联合向量 \((\mathbf U_a,\theta\mathbf U_a)\)，用 \(g+\theta g\) 的非负包络及协方差 Cauchy–Schwarz 即得相同类型的一致指数尾。

因此 G 分支的联合弱收敛可以传递固定参数指数期望。所需的**紧参数一致性**也有独立支付。记
\(r_{a,u}=e^{u\cdot\mathbf U_a}/Z_a(u)\)。对任意固定 \(T<\infty\) 及 \(|u|,|v|\le T\)，
\[
 \sup_{0<a\le a_0}\|r_{a,u}-r_{a,v}\|_2\le C_T|u-v|.
 \tag{RO12}
\]
一种直接证明是对 \(u\) 求导：
\[
 \nabla_u r_{a,u}
 =r_{a,u}\bigl(\mathbf U_a-\nabla\log Z_a(u)\bigr).
\]
RO10、\(Z_a\ge1\) 和有限源数保证导数的 \(L^2\) 范数在球上一致有界。具体地，\(|\mathbf U_a|\le\sum_j|U_{a,j}|\)，而
\(e^{b\sum_j|U_{a,j}|}\le\sum_{\varepsilon\in\{\pm1\}^r}e^{b\sum_j\varepsilon_jU_{a,j}}\)；RO10 再加一次 Cauchy–Schwarz 控制乘上的任意固定多项式。积分导数即给 RO12。

条件期望是 \(L^2\) 收缩，所以完整 likelihood 及任何固定观察核下的 likelihood 也满足 RO12。它们的二阶 Gram 在紧参数对上等度连续。以后只要先证明逐参数收敛，有限参数网就把它提升为紧参数一致收敛；没有取网格依赖的无限参数网。

## 4. 完整原平面 likelihood 的二阶 Gram

采用 IF1–IF3 所证明、LS 完整审查再次核清的原临界无限平面条件乘积。它并非未经支付的有限 DLR 极限。每个固定 \(a\) 的源是有限上半自旋函数，因而对任意 \(u,v\in\mathbb R^r\)，准确地有
\[
 E_\pi[\Lambda_{a,u}\Lambda_{a,v}]
 =\frac{E_\mu\exp\{u\cdot\mathbf U_a+v\cdot\theta\mathbf U_a\}}
 {Z_a(u)Z_a(v)}.
 \tag{RO13}
\]
先对真实完整平面条件化，反射使两侧条件核相同，条件乘积给分子。这一步在固定网格的原无限态中完成，之后才取 \(a\downarrow0\)。

G 分支、RO10 的指数统一可积性与 Gaussian 指数积分给
\[
 \boxed{\quad
 E_\pi[\Lambda_{a,u}\Lambda_{a,v}]
 \longrightarrow e^{u^{\mathsf T}C^{\rm ref}v}.
 \quad}
 \tag{RO14}
\]
原因是分子趋于
\(\exp\{\tfrac12u^{\mathsf T}Vu+\tfrac12v^{\mathsf T}Vv+u^{\mathsf T}C^{\rm ref}v\}\)，分母恰消去前两项。RO12 支付任意固定紧集上 \((u,v)\) 的一致收敛。

**范围。** RO14 只识别完整平面 likelihood 的**二阶** Gram。三个或更多给定平面独立半空间副本组成书页几何；它们不是原三维模型的两个物理半空间。本文没有从 G 分支推断这些副本的法则，没有证明 \(\Lambda_{a,u}\) 联合趋于 lognormal，也没有宣称完整平面统计试验就是 Gaussian shift。RO11 是条件 Jensen 的上界，不是一个被假造的四副本 Gaussian 极限。

## 5. 固定有限光滑观察与正噪声

固定任意 \(m\ge1\)、实 \(h_1,\ldots,h_m\in\mathcal S(\mathbb R^2)\)，以及 \(\epsilon>0\)。若要限定物理观察窗，可任取一个固定有界开集 \(W\)，并令全部 \(h_i\in C_c^\infty(W)\)；下文结论对每个这样的选择都成立。

定义实际 trace 向量和观测
\[
 \mathbf T_a=(T_a(h_1),\ldots,T_a(h_m)),\qquad
 T_a(h)=ca^{2-\Delta}\sum_z h(az)\tau_z,
 \qquad Y_a=\mathbf T_a+\epsilon\eta,
 \tag{RO15}
\]
其中 \(\eta\sim N(0,I_m)\) 独立于全部自旋，且在各源法下使用同一个条件观察核。记其源法为 \(\nu_{a,u}\)，基准为 \(\nu_{a,0}\)。令
\[
 \Gamma_{a,u}(Y_a)
 =\frac{d\nu_{a,u}}{d\nu_{a,0}}(Y_a)
 =E[\Lambda_{a,u}\mid Y_a].
 \tag{RO16}
\]
最后一个条件期望在 \(\mu\otimes\operatorname{Law}(\eta)\) 上进行；独立噪声不改变完整平面的源 posterior。

### 5.1 使用并扩展旧 CP12 的准确平滑引理

CP12 已证明固定维数、固定正 Gaussian 噪声下，**有界**目标的条件投影能量随联合弱极限连续。CP14 规定网格先、噪声后、坐标数最后的次序。本文采用其完整分母/尾方法；以下只是给指数目标所需的 \(L^{2+\delta}\) 版本，旧平滑机制不算新发现。

**引理 RO2。** 若 \((F_n,X_n)\Rightarrow(F,X)\)，\(F_n,F\) 实值、\(X_n\in\mathbb R^m\)，且某个 \(\delta>0\) 满足
\(\sup_nE|F_n|^{2+\delta}<\infty\)，则对固定 \(\epsilon>0\)，
\[
 E|E[F_n\mid X_n+\epsilon\eta]|^2
 \longrightarrow E|E[F\mid X+\epsilon\eta]|^2.
 \tag{RO17}
\]
这里每个标准 Gaussian 噪声均独立于相应的目标/观察对；概率空间可以随 \(n\) 改变。

**证明。** 写 \(\varphi_\epsilon\) 为正 Gaussian 密度，
\[
 p_n(y)=E\varphi_\epsilon(y-X_n),\qquad
 b_n(y)=E[F_n\varphi_\epsilon(y-X_n)].
\]
有界截断和 \(F_n\) 的一致可积性给二者逐点收敛。密度的一阶导数全局有界，且 \(\sup E|F_n|<\infty\)，故它们在每个紧集等度连续，进而局部一致收敛。极限 \(p(y)>0\) 处处成立，所以每个紧集有正的最小值。

投影能量为 \(\int b_n(y)^2/p_n(y)\,dy\)。紧集部分已经收敛；全空间不能假定分母有正下界。加权 Cauchy–Schwarz 给
\[
 \frac{b_n(y)^2}{p_n(y)}
 \le E[F_n^2\varphi_\epsilon(y-X_n)].
\]
积分到 \(|y|>M\) 后，右侧为
\(E[F_n^2\mathbf1_{\{|X_n+\epsilon\eta|>M\}}]\)，再由 Hölder 控制为
\[
 (E|F_n|^{2+\delta})^{2/(2+\delta)}
 P(|X_n+\epsilon\eta|>M)^{\delta/(2+\delta)}.
\]
观测法紧，故尾对 \(n\) 一致消失；有限起始项也可并入。极限变量继承相同矩界。先取紧集极限，再去 \(M\)，证明 RO17。对两个目标的交叉内积，用极化或同一个紧集上的乘积和尾 Cauchy–Schwarz 即可。\(\square\)

### 5.2 最优观察 likelihood 的确切极限

BS4 支付 G 分支上 \((\mathbf U_a,\mathbf T_a)\) 的联合 Gaussian 极限。定义
\[
 C_{ij}=Q^{\rm pl}_{0,0}(h_i,h_j),\qquad
 B_{ij}=Q(f_j,\delta_0\otimes h_i),\qquad
 I_{h,\epsilon}=B^{\mathsf T}(C+\epsilon^2I_m)^{-1}B .
 \tag{RO18}
\]
混合协方差符号 \(Q(f,\delta_0\otimes h)\) 表示 BS19 的有限普通积分，不假定分布 \(\delta_0\) 是原题的 Schwartz 测试。\(C+\epsilon^2I_m\) 严格正定，允许 \(C\) 本身退化。

在 Gaussian 极限中，\(Y\sim N(0,C+\epsilon^2I_m)\)，源 likelihood 恰为
\[
 \Gamma_u(Y)=
 \exp\!\left\{u^{\mathsf T}B^{\mathsf T}(C+\epsilon^2I_m)^{-1}Y
              -\tfrac12u^{\mathsf T}I_{h,\epsilon}u\right\}.
 \tag{RO19}
\]
这是有限维 Gaussian 条件积分：\(u\cdot\mathbf U\) 的条件均值是显示式的线性项，条件方差为
\(u^{\mathsf T}(V-I_{h,\epsilon})u\)；除以 \(Z(u)=e^{u^{\mathsf T}Vu/2}\) 后得到 RO19。

将 RO2 用于 \(r_{a,u}=e^{u\cdot\mathbf U_a}/Z_a(u)\)，RO11 的同一 Jensen 前指数四矩界支付其假设。固定 \(u,v\) 的极化给
\[
 \boxed{\quad
 E_{\nu_{a,0}}[\Gamma_{a,u}\Gamma_{a,v}]
 \longrightarrow e^{u^{\mathsf T}I_{h,\epsilon}v}.
 \quad}
 \tag{RO20}
\]
RO12 及条件收缩使该收敛在紧参数对上一致。RO20 包含最优的、可随 \(a\) 改变的 Borel likelihood；不是仅对某个固定连续响应的收敛。

Gaussian 协方差 Hilbert 投影还给
\[
 0\preceq I_{h,\epsilon}\preceq L .
 \tag{RO21}
\]
也可不借条件概率而直接证明：对每个 \(u\)，
\[
 u^{\mathsf T}I_{h,\epsilon}u
 =\sup_{b\in\mathbb R^m}
 \{2b^{\mathsf T}Bu-b^{\mathsf T}Cb-\epsilon^2|b|^2\}.
\]
去掉最后的非正项，并把所选有限 trace 线性空间扩大到完整 trace Hilbert 空间，其上确界是 \(u^{\mathsf T}Lu\)。这证明 RO21，且没有倒置奇异的 \(L\)。

## 6. 有限源、最优可变解码的恢复余量

独立噪声加入完整记录后，\(\Gamma_{a,u}=E[\Lambda_{a,u}\mid Y_a]\)。正交投影因此给
\[
 \begin{split}
 D_{a,h,\epsilon}(u)
 &:=\inf_{H:\mathbb R^m\to\mathbb R\ {\rm Borel}}
        E|\Lambda_{a,u}-H(Y_a)|^2\\
 &=E\Lambda_{a,u}^2-E\Gamma_{a,u}^2\\
 &=\chi^2(\pi_{a,u}\Vert\pi)
       -\chi^2(\nu_{a,u}\Vert\nu_{a,0})\ge0.
 \end{split}
 \tag{RO22}
\]
无穷风险的函数不影响下确界；最优者就是 \(\Gamma_{a,u}\)。每个 \(a,u\) 都可单独选择 \(H\)，不要求同一个响应沿网格使用。

RO14 和 RO20 给新有限源公式
\[
 \boxed{\quad
 D_{a,h,\epsilon}(u)\longrightarrow
 d_{h,\epsilon}(u):=
 e^{u^{\mathsf T}C^{\rm ref}u}-e^{u^{\mathsf T}I_{h,\epsilon}u}.
 \quad}
 \tag{RO23}
\]
它在每个紧参数集上一致。交叉余量内积也一致趋于
\(e^{u^{\mathsf T}C^{\rm ref}v}-e^{u^{\mathsf T}I_{h,\epsilon}v}\)。

给定 \(0<\delta\le T<\infty\)，令
\[
 A_{\delta,T}=\{u:\delta\le|u|\le T\},\qquad
 d_*:=e^{\delta^2\lambda_*}-1>0.
 \tag{RO24}
\]
RO8、RO21 使每个 \(u\in A_{\delta,T}\) 满足
\[
 d_{h,\epsilon}(u)
 =e^{u^{\mathsf T}I_{h,\epsilon}u}
   \big(e^{u^{\mathsf T}(C^{\rm ref}-I_{h,\epsilon})u}-1\big)
 \ge d_*.
 \tag{RO25}
\]
常数与所选固定 \(m,h,\epsilon,W\) 无关。它同时适用于任意实 signed 源方向，并非只在 \(u\ge0\) 的锥内成立。

零源处的二阶展开复现已有线性信息差：
\(d_{h,\epsilon}(su)=s^2u^{\mathsf T}(C^{\rm ref}-I_{h,\epsilon})u+O(s^4)\)。这一导数本身不算新增；新增范围是所有有限参数及其最优恢复风险。

## 7. 任意随机恢复核的总变差下界

只给平方预测误差还不能自动断言任意统计恢复失败。下面单独支付这个转移，保留阈值和常数。

采用 \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\)。固定 \(a,u,h,\epsilon\)，定义二点参数试验的反向恢复缺陷
\[
 \mathfrak d_{a,h,\epsilon}(u)
 :=\inf_{\mathsf R}\max\{
       \|\nu_{a,0}\mathsf R-\pi\|_{\rm TV},\,
       \|\nu_{a,u}\mathsf R-\pi_{a,u}\|_{\rm TV}\},
 \tag{RO26}
\]
其中 \(\mathsf R\) 遍历从 \(\mathbb R^m\) 到完整平面空间 \(E\) 的全部 Markov 核。核允许依赖 \(a,u,h,\epsilon\)，并可任意随机化；同一个核须服务于参数对 \(\{0,u\}\) 的两个值。

**引理 RO3（截断 likelihood 的恢复界）。** 对一般被一个观察核粗化的二点试验 \((P_0,P_1)\to(Q_0,Q_1)\)，若
\(\Lambda=dP_1/dP_0\)、\(E_{P_0}\Lambda^4\le K\)，则对每个阈值 \(b>0\)，
\[
 \inf_{\mathsf R}\max_{j=0,1}
        \|Q_j\mathsf R-P_j\|_{\rm TV}
 \ge
 \frac{\chi^2(P_1\Vert P_0)-\chi^2(Q_1\Vert Q_0)-K/b^2}
      {b^2+2b}.
 \tag{RO27}
\]
右侧为负时也正确，可另取其正部。

**证明。** 取 \(H=\Lambda\wedge b\)，于是 \(0\le H\le b\)。完成平方给
\[
 2E_{P_1}H-E_{P_0}H^2-1
 =\chi^2(P_1\Vert P_0)-E_{P_0}(\Lambda-H)^2.
\]
尾满足
\(E(\Lambda-H)^2\le E[\Lambda^2\mathbf1_{\{\Lambda>b\}}]\le K/b^2\)。

若某个恢复核的两项 TV 误差都至多 \(e\)，因为非负函数的取值区间分别是 \([0,b]\) 和 \([0,b^2]\)，
\[
 2E_{P_1}H-E_{P_0}H^2-1
 \le 2E_{Q_1}\mathsf RH-E_{Q_0}\mathsf R(H^2)-1
             +(2b+b^2)e.
\]
这里使用 \(|E_PH-E_QH|\le b\|P-Q\|_{\rm TV}\)，不多出二倍约定。核内 Jensen 给
\(\mathsf R(H^2)\ge(\mathsf RH)^2\)。再次完成平方，或用 \(dQ_1/dQ_0\) 的二次变分式，得
\[
 2E_{Q_1}\mathsf RH-E_{Q_0}\mathsf R(H^2)-1
 \le\chi^2(Q_1\Vert Q_0).
\]
合并并对核取下确界即得 RO27。全程没有假定核保持基准法，也没有假定其输出 likelihood 有四矩；四矩只在真实 \(P_1/P_0\) 上使用。\(\square\)

### 定理 RO4：原模型的有限源统一恢复障碍

在 H2 与 G 分支下，对 §2 的固定源族及每个 \(0<\delta\le T<\infty\)，令
\[
 b_*:=\max\{1,\sqrt{2K_T/d_*}\},\qquad
 c_*:=\frac{d_*}{2(b_*^2+2b_*)}>0.
 \tag{RO28}
\]
则对**每个固定**有限观察族、固定正噪声及固定物理观察窗，
\[
 \boxed{\quad
 \liminf_{a\downarrow0}\ \inf_{u\in A_{\delta,T}}
       \mathfrak d_{a,h,\epsilon}(u)\ge c_* .
 \quad}
 \tag{RO29}
\]

**证明。** RO11 给源窗口一致四矩 \(K_T\)。把 RO22 代入 RO27，得到每个 \(a,u\) 的
\[
 \mathfrak d_{a,h,\epsilon}(u)
 \ge\frac{D_{a,h,\epsilon}(u)-K_T/b_*^2}{b_*^2+2b_*}.
\]
RO23 的紧参数一致收敛及 RO25 给
\(\liminf_a\inf_{u\in A_{\delta,T}}D_{a,h,\epsilon}(u)\ge d_*\)，而
\(K_T/b_*^2\le d_*/2\)。这恰给 RO29。\(\square\)

这是一个关于原 Ising 磁源试验的严格条件必要结论；它不依赖人为选择的平方损失或同一个固定响应。下界常数只依赖固定源族、\(c,\Delta\) 及参数窗口。收敛进入下界所需的网格阈值可以依赖 \(h,m,\epsilon\)，所以 **不允许** 在 \(\liminf_a\) 内选择 \(m(a),h_a,\epsilon(a)\)。

## 8. 观察窗、噪声与源极限的次序

RO29 保留以下完整量词：先固定有限源族和参数环，再固定任意有限光滑观察及正噪声，最后取全实网格极限。由于下界常数不依赖所选固定观察，之后任意扩大物理观察窗、增加固定观察数或减小噪声，仍不能消除此下界。不能把这些“之后”的极限改成网格依赖的对角选择。

对 RO23 的平方风险，可以识别最充分宏观线性观察的精确值。取固定光滑 cutoff \(\chi_R\)，等于一于半径 \(R\) 的球内，支撑在半径 \(2R\) 的球内，置
\[
 h_j^{(R)}=\chi_Rp_{f_j},\quad 1\le j\le r.
\]
这是只有 \(r\) 个坐标的有限窗观察。LS/BS 的多项式尾界使
\(T(h_j^{(R)})\to T(p_{f_j})\) 于 \(L^2\)。于是
\[
 \lim_{R\to\infty}\lim_{\epsilon\downarrow0}I_{h^{(R)},\epsilon}=L.
 \tag{RO30}
\]
证明不需要可逆的 \(L\)：RO21 给上界；对方向 \(u\)，在 RO21 的变分式中用试探线性观测
\(\sum_j u_j(T(h_j^{(R)})+\epsilon\eta_j)\)，得到下界
\[
 2\operatorname{Cov}\!\left(\Phi(f_u),\sum_j u_jT(h_j^{(R)})\right)
 -\operatorname{Var}\!\left(\sum_j u_jT(h_j^{(R)})\right)
 -\epsilon^2|u|^2.
\]
先去噪声、再去 cutoff，该下界趋于 \(u^{\mathsf T}Lu\)。有限维极化证明 RO30；\(\epsilon\downarrow0\) 的内层矩阵极限存在，因为其二次型单调且受 \(L\) 控制。

因此对每个固定 \(u\)，准确地有
\[
 \boxed{\quad
 \lim_{R\to\infty}\lim_{\epsilon\downarrow0}\lim_{a\downarrow0}
 D_{a,h^{(R)},\epsilon}(u)
 =e^{u^{\mathsf T}C^{\rm ref}u}-e^{u^{\mathsf T}Lu}>0
 \quad(u\ne0).
 \quad}
 \tag{RO31}
\]
这也对紧参数环一致。内层网格极限只调用固定 Schwartz/紧支撑测试；没有让未紧支撑的 \(p_f\) 直接充任原题测试，也没有交换极限次序。

由此可提出一个**可检验但尚未证明的原模型非 Gaussian 判据**：在 H2 下，若对某个非零固定离面源，能证明相应二点磁源试验的反向 TV 缺陷，在“网格先、噪声后、固定观察逐次完善”的次序中趋零，则 G 分支不成立。必须真的控制 RO26 中的原平面源法；仅保留热浴慢谱、低单点影响或固定响应正交均没有证明这个恢复性质。本文给的是必要障碍和实验量，不是该恢复估计。

## 9. Root 种子：固定光滑标量可精确编码有限物理窗

本节无需 H2、G 分支或临界关联渐近。它是适用于原模型每个自旋配置的路径级事实，解释为何正噪声条件不能直接删除。

固定一个有界开球 \(W\subset\mathbb R^2\)，以及预先给定的任意序列 \(a_n\downarrow0\)。选 \(h_0\in C_c^\infty(\mathbb R^2)\)，使 \(h_0>0\) 恰在 \(W\) 内，\(h_0=0\) 于 \(W^c\)，支撑为 \(\overline W\)。记
\[
 V_n=\{z\in\mathbb Z^2:a_nz\in W\},\qquad N_n=|V_n|.
\]

**命题 RO5（同一 bump 的逐网格单射）。** 存在同一个 \(h=h_0e^v\in C_c^\infty\)、\(v\in C^\infty(\mathbb R^2)\)，使对每个 \(n\)，
\[
 \{\pm1\}^{V_n}\ni\tau\longmapsto
 ca_n^{2-\Delta}\sum_{z\in V_n}h(a_nz)\tau_z
 \tag{RO32}
\]
为单射。因此在原模型以及每个有限磁源 tilt 下，
\[
 \sigma(T_{a_n}(h))=\sigma(\tau_z:z\in V_n).
 \tag{RO33}
\]
这里是任意 Borel 解码的精确实数观察；解码函数可随 \(n\) 改变。

**证明。** 在完全可度量的 Fréchet 空间 \(\mathcal X=C^\infty(\mathbb R^2)\) 中，对每个 \(n\) 及非零系数向量
\(d\in\{-1,0,1\}^{V_n}\)，坏集合是
\[
 Z_{n,d}=\left\{v:\sum_{z\in V_n}d_zh_0(a_nz)e^{v(a_nz)}=0\right\}.
\]
有限点求值连续，故集合闭。选 \(d_{z_0}\ne0\) 的一个点；取在该点为一、在其余有限点为零的紧支撑光滑 \(w\)。沿 \(v+sw\) 上式只有一个非零系数项乘上 \(e^s\)，所以不可能在任何 \(s\) 邻域恒为零。这使坏集合没有内点。

全部 \((n,d)\) 构成可数族；Baire 定理使其补集的交稠密且非空。取其中一个 \(v\)。若两个自旋配置给相同实数，差除以二恰给一个上述非零 \(d\) 关系，矛盾。有限像上的逆映射可用单点集合的指标定义为 Borel 函数；像外任意指定值。反向可测性显然，得 RO33。边界采样点的权重为零，它们从 \(V_n\) 中排除，故没有遗漏的零权重位。\(\square\)

RO5 的量词是“任意预给定可数网格序列，有同一个 bump”，不声称一个 bump 对不可数的全部实网格同时单射。它只恢复固定物理窗内的自旋；没有恢复整个无限平面。

### 9.1 足够细噪声可恢复整个窗内统计试验

若 \(V_n\ne\varnothing\)，令 \(s_n>0\) 为 RO32 全部有限像值的最小间隔。取
\(\epsilon_n=s_n/(2n)\)，并对
\(Y_n=T_{a_n}(h)+\epsilon_n Z\)、\(Z\sim N(0,1)\)
做有限像上的最近点解码（并固定平局规则）。则
\[
 \sup_{\tau\in\{\pm1\}^{V_n}}
 P(\widehat\tau_n\ne\tau\mid\tau)
 \le P(|Z|\ge n)\longrightarrow0.
 \tag{RO34}
\]
空窗时无须解码。因为 \(|\epsilon_nZ|<s_n/2\) 保证正确，RO34 对任何自旋分布成立，特别对全部原磁源参数同时成立。把真实窗自旋与解码结果耦合，整个有限窗试验的反向 TV 缺陷至多 \(P(|Z|\ge n)\)；正向观察核本来就是精确的。

这严格说明，若让噪声随网格以未经控制的速度变小，固定光滑标量及任意 Borel 解码可以保留逐位信息。RO34 不是 RO29 的反例，因为它改变了关键极限次序，且恢复对象是有限窗。

一个确定性间隔估计显示可能需要何种精度。令
\(A_n=ca_n^{2-\Delta}\sum_z h(a_nz)\)。\(2^{N_n}\) 个不同像值都在 \([-A_n,A_n]\)，故
\[
 s_n\le\frac{2A_n}{2^{N_n}-1},\qquad
 A_n=ca_n^{-\Delta}\bigl(\int h+o(1)\bigr),\qquad
 N_n=|W|a_n^{-2}+o(a_n^{-2}).
 \tag{RO35}
\]
此式只是最坏配置最小间隔的上界；下一节给原 Gibbs 分布下平均逐位恢复真正需要的噪声限制。

## 10. Root 种子：有限能量、信息容量与平均逐位错误

本节仍不需要 H2。固定同一个有界开球 \(W\)，令
\(V_a=\{z:az\in W\}\)、\(N_a=|V_a|\)，并取任意固定实 \(h\in C_c^\infty(W)\)；也允许 §9 那种支撑为 \(\overline W\)、在边界平坦的 bump。只观察窗内自旋的加权和
\[
 S_a=ca^{2-\Delta}\sum_{z\in V_a}h(az)\tau_z,
 \qquad Y_a=S_a+\eta_a Z,\quad \eta_a>0,\quad Z\sim N(0,1).
 \tag{RO36}
\]
外部随机性只用于独立观测噪声和随后解码。用自然对数二元熵
\(\mathsf h(p)=-p\log p-(1-p)\log(1-p)\)，端点按连续值定义。

原最近邻单点 DLR 给
\[
 p_*\le P(\tau_z=1\mid\text{其余全部三维自旋})\le1-p_*,
 \qquad p_*:=\frac1{1+e^{12\beta_c}}\in(0,\tfrac12).
 \tag{RO37}
\]
对任意更小、仍不包含 \(\tau_z\) 的条件 sigma-field，再取条件期望保留这个区间。逐点熵链式法则因此给
\[
 H(\tau_{V_a})\ge N_a\mathsf h(p_*).
 \tag{RO38}
\]
条件概率的界不要求窗内自旋独立。对 §2 的离面源 tilt 也成立，因为直接磁源在平面为零；本节只需零源法即足够。

**命题 RO6（精度与 Hamming 风险）。** 对任何从 \(Y_a\) 随机解码出的 \(\widehat\tau\in\{\pm1\}^{V_a}\)，令
\[
 d_a=\frac1{N_a}\sum_{z\in V_a}P(\widehat\tau_z\ne\tau_z).
\]
当 \(N_a>0\) 时，
\[
 \boxed{\quad
 N_a[\mathsf h(p_*)-\mathsf h(d_a)]
 \le I(\tau_{V_a};Y_a)
 \le\tfrac12\log\!\left(1+\frac{\operatorname{Var}(S_a)}{\eta_a^2}\right).
 \quad}
 \tag{RO39}
\]
该式对 \(0\le d_a\le1\) 都成立，无需默设错误率不超过二分之一。

**证明。** 解码的 Markov 性给
\(I(\tau_{V_a};\widehat\tau)\le I(\tau_{V_a};Y_a)\)。记错误位 \(E_z=\mathbf1_{\{\widehat\tau_z\ne\tau_z\}}\)。给定 \(\widehat\tau\)，\(\tau\) 由错误位唯一确定，所以
\[
 H(\tau\mid\widehat\tau)
 =H((E_z)_z\mid\widehat\tau)
 \le\sum_zH(E_z)
 =\sum_z\mathsf h(P(E_z=1))
 \le N_a\mathsf h(d_a).
\]
最后一步只用二元熵在整个 \([0,1]\) 上的凹性。与 RO38 相减得到左界。

右界也可自足核对。\(S_a\) 是有限自旋向量的确定函数，且 \(Y_a\) 给定自旋的条件熵等于 \(\eta_aZ\) 的 Gaussian 微分熵。因此
\(I(\tau;Y_a)=I(S_a;Y_a)=h_{\rm diff}(Y_a)-\tfrac12\log(2\pi e\eta_a^2)\)。
令 \(v=\operatorname{Var}(S_a)+\eta_a^2\)。\(Y_a\) 相对具有同均值、方差 \(v\) 的 Gaussian 的相对熵非负，展开其对数密度给
\(h_{\rm diff}(Y_a)\le\tfrac12\log(2\pi ev)\)。这些熵有限，因为 \(S_a\) 有限值而噪声有正方差。两式相减证明右界。\(\square\)

有限支撑光滑采样给一个有限常数 \(C_h\ge1\) 及确定性范围界
\[
 |S_a|\le ca^{2-\Delta}\sum_z|h(az)|\le C_h a^{-\Delta},
 \qquad \operatorname{Var}(S_a)\le C_h^2a^{-2\Delta}.
 \tag{RO40}
\]
而 \(N_a=|W|a^{-2}+o(a^{-2})\)。于是：

- 若 \(\log_+(1/\eta_a)=o(N_a)\)，RO39 的右侧为 \(o(N_a)\)，故
  \[
  \liminf_{a\downarrow0}d_a\ge p_*.
  \tag{RO41}
  \]
  若有一子列 \(d_a\le p_* -c\)，二元熵在 \([0,1/2]\) 严格增加就使 RO39 左侧至少为一个正数乘 \(N_a\)，矛盾。这也支付 \(d_a\) 可能大于二分之一时的量词。
- 若 \(d_a\to0\)，则必要地
  \[
  \liminf_{a\downarrow0}\frac{\log_+(1/\eta_a)}{N_a}
       \ge\mathsf h(p_*)>0.
  \tag{RO42}
  \]
  由 RO39–RO40 直接得
  \(\tfrac12\log(1+C_h^2a^{-2\Delta}/\eta_a^2)
       \ge N_a(\mathsf h(p_*)-o(1))\)。解出 \(\eta_a\)，所添的 \(\Delta\log(1/a)+O(1)=o(N_a)\) 不改变 RO42。

RO42 与 §9 的精确编码相容：它量化了平均逐位恢复的必要精度。**恢复固定 bulk 磁源 likelihood 不需要先恢复全部窗内位。** 因而 RO39–RO42 不能被拿来替代 §8 尚未证明的宏观恢复判据，也不单独证明任何 bulk 非 Gaussian 性。

## 11. 对原问题的作用、限制和下一项检验

本稿新增的可复用原模型命题是 RO23、RO29 的有限源/随机恢复下界，以及 RO33–RO42 的固定光滑编码与精度校准。第一组在明确的 H2+G 条件分支上成立；第二组是原最近邻有限能量和路径级编码的结论。全部新证明均在正文，不依赖数值模拟或 Gaussian 平面试验的未证识别。

这组结果把需要新几何输入的位置缩得更具体：应估计固定离面原磁源对完整微观平面的影响，能否在网格极限之后，由有限光滑观察逐步恢复其**统计试验**。若恢复成功，RO29 排除 G 分支；若恢复失败，必须进一步判断隐藏试验是否能由其他固定 bulk connected 观测检测。本文没有证明其中任何一个方向。

多张平面间的塔式投影仍只给已知的信息递减恒等式，没有产生新的恢复率，故该初始候选在本批停止。固定 trace 的无噪声任意 Borel Fisher 极限也未被当作候选定理：§9 显示其逐位编码风险，而 CP12 的固定噪声正是支付可变解码连续性所需的条件。

H2 本身、固定 \(c,\Delta\) 的原场强 \(\mathcal S'\) 全实网格法则、全部 Schwartz 混合矩、严格非 Gaussian、完整 OS/clustering、分离点光滑性和所有有限像 Möbius/SCT 协变，仍没有被证明或否定。本文不能作为完整原题解决声明。

## 12. 实际来源、程序及后续审查

本批按要求先完整读当前 AGENTS 快照、ENTRY、input/problem 和 input/README，未读 AGENTS2。完整读了 LS、NC、plane-rank、IF、LS/NC 的完整独审；后来为实际采用的联合 trace 和配对矩界，完整读 BS 及其完整独审。跨 unit 的 CP 主稿和两份完整 review 均通过只读 GitHub connector 在固定 head **f6a7a55ef8675b83486f9123b1b1ed530279616f** 读取：

| 3.3.2 work/ 中的文件 | connector 返回的 blob | 实际采用范围 |
| --- | --- | --- |
| conditional-boundary-projection-continuity.md | 6502f046c222f34dda3718408c8605705b318bc5 | CP12 的固定噪声分母/尾方法；CP14 极限次序 |
| review-conditional-boundary-projection-continuity.md | 8194bd713f80324abc4cc8d76b283f2868547da2 | 完整原稿审查，尤其 §5 固定平滑和次序 |
| review-conditional-boundary-projection-peer.md | 38f6cfb57f98f9cbb134b83b75293793b50c2253 | 完整 peer review，尤其 §5–6；保留其 decoder-class 修订 |

CP 的 BL/PS、稀疏揭示或历史源链没有成为本文前提。NC 只用于校准候选和不重复上一批，新的有限源恢复证明不依赖 NC 的热浴能量或其有限模型。IF 无限平面乘积按已完整读的原稿及 LS 完整审查采用；本文不新增 DSS/ADS 原始长证明的审票。BS/LS 所用 MMS、Fourier、current pairing 的原始文献也没有在本批重新检索，不把旧作者的阅读记作本作者的新读。

**本分支新数学程序 0；旧 checker 重跑 0；模拟 0。** 未创建数学 checker 或 JSON。元数据计算与所有实际执行/失败另记于 [交接](../msg/recovery-obstruction.md)。旧缓存保留，其他 unit/旧文件/共享汇总/Git/Forum 没有修改。作者自查和 root 共同形成都不能替代冻结后的非贡献者完整独审。
