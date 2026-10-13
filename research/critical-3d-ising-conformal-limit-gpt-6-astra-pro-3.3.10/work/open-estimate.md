# 下一项实际模型估计：范围、归一化与退出标准

日期：2026-10-09。与 [第一批报告](../output/batch-01.md)、
[第二批报告](../output/batch-02.md)、[第三批报告](../output/batch-03.md) 配套。本文件保留未闭合条件，不把连续 Ward 假设或重新表述的共形性计作已证原模型估计。**最新接口在第 9 节；前文保留研究历史，其中离散应变的 bubble 预算已被第三批无条件 signed estimate 加强。**

## 0. 第二批更新：哪些预算已经支付

[实际细分](series-decoration.md) 已在题面指定临界自由态中证明

$$
\|\Psi_a^\zeta(f)-\Psi_a(f)\|_p
\le C_p|b_a|M_a a^{-3/2}p_8(f).
\tag{0.1}
$$

一般版本假设条件独立有界辅助变量、行和一与列和有界的非负局域平均核，
格点作用范围为 $M_a$，实际插点位移至多 $aM_a\le1$。
真实 pairwise Ising 实现已在每条指定方向原边的两段串联细分中给出，$M_a=1$。
差估计及有界联合特征泛函的参数响应不需原场目标矩界；
传递多项式混合矩仍需原场统一矩。不要把一般平均通道都称为已构造的 Ising 图。

新 [反射估计](reflection-stress-gap.md) 给原自由态中一般反射奇 slab 插入的外腿半导数。
它不自动给局域完整导数、与全部外自旋状态的统一控制或应力体积求和。
新 [交换/环流](exchange-stress.md) 和 [Weyl 接触](weyl-contact.md)
固定了一阶无散度源、场幅度源及其重合接触；基本 signed-flip Ward 结构沿用 native 来源。

下文 §§1–6 保留第一批的具体预算与界限。第二批带来的应力接续目标及候选检验在 §7；
宏观图比较的定量停止线在 §8。§2 的纯幂正 bump 二阶矩前提仍未证明。

## 1. 已取得的有限结果与依赖

三项主稿分别闭合了有限星形 DLR 商、有限 Möbius 几何校准、连续应力 SCT 通量的代数归约。对原题的作用依次为：约束局域 virial 候选；把几何采样误差和热响应剥离；把无穷远 Ward 义务缩到三个有符号模式。三者没有自动连接成完整应力构造。

下一阶段优先保留两条可证伪的实际格点接口：一个正 bump 的目标归一化二阶矩预算，以及已正确归一化的应力余项。本批后续已经证明前者可支付有限星形所需的 bubble 和全部 Schwartz 矩，故不再把这些列成相互独立的动力学缺口。只在取得新的估计或新的闭合结构时扩展投入，不反复演算已验证的有限恒等式。

## 2. 七点星：最弱的已知充分预算

令

$$
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f},
\qquad
\mathcal B(R)=\sum_{|z|\le R}G(z)^2,
\qquad
\Psi_a(f)=b_a\sum_x\sigma_xf(ax).
$$

对七点星中自旋偶、立方极向量的有界系数族 $V^a$，维数二插入

$$
\mathcal V_a(h)=a\sum_x h_i(ax)V_i^a(x)
$$

在主稿要求的固定自旋矩界下满足

$$
\left|\left\langle \mathcal V_a(h)\prod_r\Psi_a(f_r)\right\rangle\right|
\le C_{h,\mathbf f,n}\left[
\sqrt{a\,\mathcal B(C_h/a)}+\frac{|b_a|}{a^2}
\right].
\tag{2.1}
$$

$h$ 紧支光滑；外插入可重叠。两项分别来自双自旋平移原像和显式单点接触。最初的通用充分条件为

$$
\mathcal B(R)=o(R),\qquad b_a=o(a^2),
\tag{2.2}
$$

连同实际使用的混合矩界。题面 $b_a=c_\Phi a^{3-\Delta_\sigma}$、$\Delta_\sigma<1$ 已给第二项。后续已将其余前提收紧为同一网格集合上的一个非负 bump 二阶矩界：

$$
\sup_{a\in\mathcal A}\langle\Psi_a(f_0)^2\rangle<\infty,
\qquad f_0\ge0,\quad f_0\text{ 在一小立方体上严格正}.
\tag{2.3}
$$

[Schwartz 矩传递](moment-transfer.md) 由精确格点平移覆盖、协方差正性和自足的 Ising 配对递归，推出全部固定 Schwartz 矩。另由 [归一化到 bubble](bubble-from-spin-normalization.md) 的正配对计数与 MMS，

$$
\chi(C/a)\le C a^3/|b_a|^2.
$$

单尺度红外分割 $\mathcal B(R)\le C\sqrt{\chi(R)}$ 给

$$
\left|\left\langle \mathcal V_a(h)\prod_r\Psi_a(f_r)\right\rangle\right|
\le C\left[\frac{a^{5/4}}{\sqrt{|b_a|}}+
\frac{|b_a|}{a^2}\right].
\tag{2.4}
$$

因此 (2.3) 连同归一化窗口 $a^{5/2}\ll|b_a|\ll a^2$，已足以支付所有上述预算。对题面纯幂，它在任意给定、甚至稀疏的子序列上给
$O(a^{(2\Delta_\sigma-1)/4}+a^{1-\Delta_\sigma})$。同一个 bump 可以通过同网格的固定半径比较覆盖任何固定 $h$；没有外推到未观察网格。

若 (2.3) 对全部充分小网格成立，则每个大半径都有 $\chi(R)\le CR^{3-2\Delta_\sigma}$，MMS 进一步给 $G(z)\le C(1+|z|)^{-2\Delta_\sigma}$，获得主稿较强的三档速率。普通红外端点单独仍只给有界；使其变为小量的是额外的实际归一化矩信息，不能只从一个形式指数宣称矩界。

**下一项归一化输入是 (2.3) 本身**：在题面固定纯幂且 $\Delta_\sigma>1/2$ 下证明它。无需在已有该输入后另证一次独立 bubble 条件。即使它兑现，也尚需构造实际迹/virial 余项，并证明它落在该有界七点星空间加可忽略余项内。这里没有排除更大固定支持、增长支持或系数发散的混合族。也没有证明向量随机场的普通 L2 紧性；当前拓扑是对全部固定自旋多项式的单次混合插入。

## 3. 不能跨过的归一化差

一般归一化 $a^{3-\delta}\sum hV$ 的两个预算为

$$
\text{单重接触}\ \le C a^{-\delta}|b_a|,
\qquad
\operatorname{Var}(\text{导数部分})
\le C a^{5-2\delta}\mathcal B(C/a).
\tag{3.1}
$$

因此维数二的接触小量不适用于维数四的应力散度。旧 Ward 得分

$$
P_j(x)=\frac{\sigma_x-m_x}{1-m_x^2}\,
\frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,
\qquad
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right)
$$

确实属于本批的纯接触子空间；它的正确涂抹却是 $a^{-1}\sum_x\xi_j(ax)P_j(x)$。该量产生局部平移的源接触，通常应保留有限非零 Ward 作用，不能因为分离的局部配对为零而删除。

对于候选 $Q^a$，必须控制

$$
r_j^a(x)=P_j(x)+\sum_i[Q_{ij}^a(x)-Q_{ij}^a(x-e_i)],
\qquad
\mathcal R_a(\xi)=a^{-1}\sum_{x,j}\xi_j(ax)r_j^a(x),
\tag{3.2}
$$

并把源接触及任何反项的约定一并固定。给维数二矩元一个 $o(1)$ 上界不能推出 (3.2)；需要额外的 $a^2$ 抑制或直接在正确归一化下建立抵消。详见 [独立归一化审计](../msg/ward-normalization-audit.md)。

**当前最缺的对象**是实际模型中可验证的 $Q^a$ 与 (3.2) 的混合插入界。不能靠有限支持的纯代数散度去逐配置抵消旧 $P_j$ 的非零平移轨道商；可能有用的构造须真正利用 Gibbs 配对、源重整化或受控粗粒化。

## 4. 特殊共形的有符号壳估计

若已构造对称应力插入并建立 canonical divergence/trace contacts，平移电荷为零，则

$$
\mathcal D_{K_b}S_n=-2r^4 b\cdot
\int_{S^2}n\,G_{nn}(rn;X)\,d\Omega.
\tag{4.1}
$$

在应力只作为分布存在时，选择 $\eta_R(r)=R^{-1}\eta(r/R)$、$\int\eta=1$，使用紧支壳核

$$
k^{b,R}_{ij}(z)=2\eta_R(|z|)|z|^2(b\cdot n)
\left(n_i n_j-\frac13\delta_{ij}\right).
\tag{4.2}
$$

在壳上无接触时，$\langle G,k^{b,R}\rangle=-\mathcal D_{K_b}S_n$。因此仅需三个有符号投影的消失；不需要所有角模的绝对尾界。若此应力来自归一化

$$
T_a(k)=\sum_{x,i,j}k_{ij}(ax)Q_{ij}^a(x),
$$

实际义务是与给定自旋混合插入相配对后证明 $\langle T_a(k^{b,R})\prod_r\Phi_a(f_r)\rangle$ 的相应极限为零。

必须保持：固定 $a,R$ 先取题面指定的自由边界无限体积极限；随后固定 $R$ 取 $a\downarrow0$；仅在使用尾条件时再取 $R\to\infty$。壳须与全部外自旋支集分离，而且 $Q^a$ 的实际依赖自旋的物理支持半径须最终小于这段间隙。一般 Schwartz 支持的处理还需相应截断与统一界，不能由紧支版本直接省略。

已证半径独立性意味着，连续 Ward 前提真正建立后，在一个包围全部插点的壳上得零也足够；没有必要人为引入所有半径上的绝对值尾控制。然而 (4.2) 是从 Ward 归约得到的正确目标，尚不是对实际 Ising 的新上界。

若局部接触仍有余项 $E,Z$，必须同时控制

$$
A_v=\langle E,v\rangle+\langle Z,\omega_v\rangle.
$$

紧支对称应力反项对该 CK 配对不变，不能单独调迹项而保持散度不变。需要核对 divergence 到二阶、trace 到一阶的有限 jets。

## 5. 实际几何分支的剩余一步

两步局部校准已经把固定宏观区域内的耦合误差降到每边 $O(a^4)$，并用逐配置密度比较得到整个 Gibbs law 的 $O(a)$ 全变差。三点尺甚至精确保留原耦合。这些概率比较无临界前提，但只比较同一带标号图上的耦合。

移动网格的源给

$$
U_g f=\Omega_g^{3-\Delta_\sigma}f\circ g.
$$

它与均匀网格源之间的剩余差仍是

$$
\left\langle\prod_r\Phi_a(U_g f_r)\right\rangle
-\left\langle\prod_r\Phi_a(f_r)\right\rangle.
\tag{5.1}
$$

固定无极点有效区域及测试函数延零约定见几何主稿。沿 SCT 的精确导数为

$$
\sum_r\left\langle
\Phi_a\!\left(K_b\cdot\nabla f_r+
2(3-\Delta_\sigma)(b\cdot x)f_r\right)
\prod_{s\ne r}\Phi_a(f_s)\right\rangle.
\tag{5.2}
$$

证明其趋零需要实际源输运抵消或真正的不均匀网格粗粒化比较。用保持均匀点密度的单一格点置换完整实现非恒定 Jacobian 的有限 SCT，会遇到几何主稿中的计数障碍；这不排除第三批已构造的微观块内置换及其平滑场小量。零耦合响应没有证明 (5.1) 或 (5.2)。原 native unit 已有相应源输运表述，本 unit 不把再次写出 (5.2) 当成新的动力学推进。

## 6. 对完整题面的剩余条件

尚未在本 unit 内贯通：题面固定纯幂归一化下的全网格场与全部混合矩；非零性、非高斯性及 OS 条件；所需分离点光滑核与完整 Möbius 有限变换的域；实际应力、迹与特殊共形响应。内部已有场极限与正则性工作可以逐项按其真实规范化和量词接入，不能只因题名或摘要而采纳。

对下一批的退出标准：至少提供一个此前未得的原模型临界上界、一个与实际 $Q^a$ 直接连接的闭合 Ward 构造，或一个能改变研究方向的严格障碍。若只能从上述条件出发重述共形结论，应记录缺口并转向其他实际估计，避免无新证据的重复核验。

## 7. 同一应力的局域接触与剪切检验

本节中心差分约定独立于 §3 的前向边约定。令

$$
W_x=\frac{1-\exp(-2\beta_c\sigma_x\sum_{y\sim x}\sigma_y)}2,
\quad
\mathcal W_a(\omega)=\sum_x\omega(ax)W_x,
\quad
\omega_v=\frac13\operatorname{div}v.
$$

在一个正 bump 前提支付的连续 Schwartz 矩半范数下，对任意固定重叠探针 $F_a$，

$$
\left\langle[\mathcal P_a(v)+\Delta\mathcal W_a(\omega_v)]F_a\right\rangle
=-\sum_r\left\langle
\Psi_a\!\left(v\cdot\nabla f_r+(3-\Delta)\omega_vf_r\right)
\prod_{s\ne r}\Psi_a(f_s)\right\rangle
+O(a^2+b_a^2a^{-3}).
\tag{7.1}
$$

这是已知源代数与本批重合接触审计给出的公式，不是源作用已消失的证明。

对实际候选对称 $Q^a$，定义

$$
\begin{aligned}
(\delta^{\rm sym}Q^a)_j(x)
&=\frac12\sum_i[Q^a_{ij}(x+e_i)-Q^a_{ij}(x-e_i)],\\
\mathcal R_a^{\rm div}(v)
&=a^{-1}\sum_{x,j}v_j(ax)[P_j(x)+(\delta^{\rm sym}Q^a)_j(x)],\\
\mathcal R_a^{\rm tr}(\omega)
&=\sum_x\omega(ax)[\operatorname{tr}Q^a(x)+\Delta W_x],\\
k^a[v]_{ij}(ax)
&=D^{\rm sym}_{i,a}v_j(ax)-\omega_v(ax)\delta_{ij}.
\end{aligned}
$$

精确分部求和给

$$
\mathcal P_a(v)+\Delta\mathcal W_a(\omega_v)
=T_a(k^a[v])+
\mathcal R_a^{\rm div}(v)+\mathcal R_a^{\rm tr}(\omega_v).
\tag{7.2}
$$

**实际待证接口**：构造同一个 $Q^a$，在固定截断下控制 (7.2) 的混合插入。
分别证明两个余项趋零足以建立相应的 canonical divergence/trace 接口，
但 SCT 还需要控制 $T_a(k^a[v])$ 的连接区域贡献，不能把它省略。
对探针邻域等于所考察共形 Killing 场的延拓，若能直接证明三个项的总抵消也可；
一般紧支 $v$ 并无平直空间相关函数响应为零的要求。
不能仅把 (7.2) 左边改名为余项后称为进展。若已逐项建立 canonical Ward，
剩余连接区域可进一步用 §4 的三个有符号模式检验。

紧支探针的支持 $K$ 应严格包含于 $v=K_b$ 的开区域 $U$。
中心差分对二次 $K_b$ 精确；须使完整差分 stencil 位于 $U$。
若 $Q^a$ 依赖自旋的物理支持半径为 $r_a$，实际分离还须
$a+r_a<\operatorname{dist}(K,U^c)$。
一般 Schwartz 不能宣称紧支 $v$ 覆盖其全部支持，需要单独支付截断尾。

### 7.1 有向环流给一个可证伪的候选检验

在 $ij$ 平面，有向 plaquette 得分
$\mathcal A_{ij,a}(h)=(2a^2)^{-1}\sum h S_{ij}$
给无散度向量 $v_h=(\partial_jh)e_i-(\partial_ih)e_j$ 的源输运，并满足

$$
\left\langle[\mathcal A_{ij,a}(h)+\mathcal P_a(v_h)]F_a\right\rangle
=O(a^2+b_a^2a^{-3}).
\tag{7.3}
$$

因而 (7.2) 的中心散度候选至少应在这类测试上兑现

$$
\left\langle
\left[\mathcal A_{ij,a}(h)+
\sum_{x,k,\ell}D^{\rm sym}_{k,a}v_{h,\ell}(ax)Q^a_{k\ell}(x)\right]
F_a\right\rangle\longrightarrow0 .
\tag{7.4}
$$

对前向边候选则保留相应的 $\partial_a^+$，与 [交换主稿](exchange-stress.md) 的接口一致。
不能无估计把两种 stencil 等同。

值得首先测算的差是正反环流的完整密度比与相应能量切向量之差，
连同双线性应力、四点/六点局部响应及 DLR 接触投影的混合插入。
原始局部能量跳跃为 $O(1)$，所以指数余项不是自动的高阶网格误差。
若出现新支撑上的严格轨道障碍，应记录并扩大实际粗粒化候选；
若只有有限代数无小量，不再重复循环。

### 7.2 反射工具的额外义务

实际 slab 反射奇 $F$ 的插入有

$$
|(f,W_Fg)|\le C\|F\|_\infty
\left[\|(I-T^\ell)^{1/2}f\|\|g\|
+\|f\|\|(I-T^\ell)^{1/2}g\|\right].
\tag{7.5}
$$

这个界可用于候选检验中的外腿间隙，不能直接用于删除体积求和。
真空一侧把 $W_F\Omega$ 写成完整 $(I-T)$ 的像，
需要相应谱测度的 $\int(1-\lambda)^{-2}\,d\nu<\infty$；
RP 自动给出的半导数只支付逆一次矩。
一般交换子还须排除本征值相等块并控制双变量谱差的倒数。
两轨 Ising 中 $W\Omega=0$ 而自旋混合矩非零的严格例子要求研究保留全部外态。

## 8. 实际重采样路线的预算与迭代义务

由 (0.1)，题面归一化支付的总格点范围为
$M_a=o(a^{\Delta-3/2})$。
这使一个固定数目的微观细分或满足条件的局域通道保持已有场极限。
$M_a\asymp a^{-1}$ 的有限物理位移使上界变为
$O(a^{1/2-\Delta})$，不是可用小量；这不是该响应不趋零的证明。

若选择继续迭代，应先明确每一步的核心图、核心边缘律、场幅度及真实耦合，
并建立对整条变形路径统一的有符号源或另一种临界预算。
当前串联恒等式只保证把指定新增点消去后回到原核心，
不能证明重新选择核心后仍是均匀立方最近邻临界 Ising。
没有这个输入时，把 $O(a^{-1})$ 次误差当独立小量相加不成立。

第二批已经达成 §6 所述阶段退出标准中的实际临界上界和严格机制障碍。
下一个自然批次须在 (7.4)、同一 $Q^a$ 的迹/散度抵消、
§2 的目标纯幂矩预算，或变化核心律的可迭代估计中至少新增一项实质证据。
四份新主稿的有限恒等式与独立复核已完成，无新疑点时不再重跑。

## 9. 第三批：从实际裸张量到明确非线性余项

### 9.1 已支付的无条件应变预算

[真实环流作用](loop-action-response.md) (L17) 给明确张量

$$
Q^0_{ii}(x)=\frac{\beta_c}{2}[1-\sigma_{x-e_i}\sigma_{x+e_i}],
\qquad
Q^0_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)
=\frac{\beta_c}{2}[
\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j}].
\tag{9.1}
$$

保留 \(i<j\) 分量的真实半格中心及完整对称收缩的双计数。它来自真实非负 pair-coupling 插值的能量切向量；不是已匹配到连续应力的假设。

[实际非对角谱估计](shear-spectral-estimate.md) 与 [对角差补充](diagonal-shear-variance.md) 给任意逐顶点无迹、有限有符号张量源

$$
\mathbb E|T_a^0(E)|^2\le C\|E\|_{\ell^2}^2.
\tag{9.2}
$$

对 \(v_h=(\partial_jh)e_i-(\partial_ih)e_j\)，离散应变 \(e^a[h]\) 和连续 \(e(v_h)\) 两端的迹都准确为零。它们在各真实位置的差为 \(O_{\mathcal S}(a^2)\)，故

$$
\|T_a^0(e^a[h])-T_a^0(e(v_h))\|_2\le C_h\sqrt a.
\tag{9.3}
$$

(9.3) 不需第 2 节的 bump 或 bubble 前提。不要因此删除其他论证仍需的矩前提：任意外部 \(F_a\) 的误差为 \(C_h\sqrt a\,\|F_a\|_2\)。

### 9.2 首要待证函数及允许的重整化

取单个 plaquette 的真实正反能量差 \(\Delta_p^\pm\)，并令

$$
\mathcal N_a(h)=\frac1{2a^2}\sum_ph_p
\{e^{\Delta_p^+}-e^{\Delta_p^-}-(\Delta_p^+-\Delta_p^-)\}.
\tag{9.4}
$$

精确恒等式为
\(\mathcal A_a(h)+T_a^0(e^a[h])=\mathcal N_a(h)\)。
在原场统一 Schwartz 矩条件 (M) 下，固定重叠场乘积 \(F_a\) 满足

$$
\langle[\mathcal P_a(v_h)-T_a^0(e(v_h))]F_a\rangle
=-\langle\mathcal N_a(h)F_a\rangle
+O(a^2+b_a^2a^{-3}+\sqrt a).
\tag{9.5}
$$

当前最具体的新任务是估计右侧显式有符号插入。可以尝试直接消失，也可以先校准同一个与 \(h\)、外源个数及全部 \(f_r\) 无关的有限非零应力幅度常数 \(Z_T\)，再估计

$$
\left\langle
\{\mathcal N_a(h)-(1-Z_T)T_a^0(e(v_h))\}F_a
\right\rangle\longrightarrow0.
\tag{9.6}
$$

若需要其他混合项，必须给出真实自旋公式、系数、支撑及同一组混合测试，不能只重新命名 (9.5)。\(Z_T\) 的存在、非零性、统一性都未证明；裸张量的 Ward 幅度不先假定为一。

主稿已证明 \(\mathbb E[S_p-D_p\mid\text{exterior}]\) 在一个明确外壳上严格非零，且此条件投影有至少 degree-four 的自旋成分。局部 \(L^2\) 小量、纯 core DLR 接触删除以及保持给定 core 路径的纯外壳 pairwise 补偿均被排除。该 witness 只有微观分离；不构成 (9.4) 的宏观反例。实际路径若固定外壳，须保留完整 \(-\log[Z_s(A)/Z_0(A)]\) 多自旋作用。

### 9.3 真实 separated norm 的剩余一个尺度

非对角 \(Q_{ij}\) 的普通谱满足

$$
F_{ij}(k)=\kappa_{ij}(k_\ell)
+O((1-\cos k_i)+(1-\cos k_j)),\qquad \ell\notin\{i,j\}.
\tag{9.7}
$$

源的全部端点严格在法向 \(e_i\) 或 \(e_j\) 的正半侧时，
\(\|Q_{ij}(h)\|_\theta^2\le C D_{ij}(h)\)。
固定光滑体源的 raw 平方范数为 \(O(a^{-1})\)，并保留任意外态的真实 OS 范数。第三法向时 \(\kappa_{ij}\) 的卷积可以连接两侧；对角新增普通方差没有自动给 OS Dirichlet 收益。

下一项有价值的谱输入是进一步控制同一源的剩余低频或直接给归一化不变的非零响应/范数比例。仅把源乘 \(a^{1/2}\) 获得有界范数不会建立非零应力，也不会支付第 4、7 节的 SCT 壳与迹义务。无散度 Ward 即使完成，仍需同一张量的纵向/Weyl 联系。

### 9.4 微观形变与有效耦合应采用不同的比较目标

[密集重排](dense-remeshing.md) 在实际原态耦合下给

$$
\|\Phi_a(f)\circ T_{\Pi_a}-\Phi_a(f)\|_p
\le C|b_a|M_a^2a^{-1/2}.
\tag{9.8}
$$

前提是逐个不交的边长至多 \(M_a\) 方块内置换，而非任意有界位移。固定大小块以体积密度出现时，误差 \(O(a^{5/2-\Delta})\) 且有匹配 \(L^2\) 下界；完整 Gibbs 端点却有 \(1-e^{-c a^{-3}}\) 的 TV 下界。故场比较不应把完整记录 TV 接近作为必要条件。

增长块的有效范围是
\(M_a^2a^{5/2-\Delta}\to0\)，即
\(aM_a=o(a^{\Delta/2-1/4})\)。
它仍是趋零的物理长度，不是有限 SCT。若要累积，必须为真实变化的核心 law 证明统一源界；目前的 Gaussian domination 只在原临界态使用。

[保留记录估计](metric-source-projection.md) 则说明，在原 NN 图的明确正耦合邻域内，任何非零有限耦合方向都在完整奇子格记录中保持固定比例 Fisher/KL 信息，并能被半径三的局部探针精确检测。这排除将实际 effective-coupling 响应全部当成被消去子格的条件创新，但不排除平滑场弱响应趋零，也不能直接移用于含新增同子格边的重连图。

### 9.5 下一批的判别条件

第三批已新增真实临界 signed estimate、明确应力候选、尖锐形变小量和两类实际信息机制。下一批优先在 (9.5)/(9.6)、同一候选的非零 mixed response、迹/SCT 联系或变化核心 law 的统一界中取得新证据；未取得时应保留失败机制并调整方法。

第 2 节的目标纯幂矩前提、全实网格唯一极限、非零非高斯性及完整 Möbius 域量词继续未闭合。无须为本批已经独审的有限四自旋公式、切片恒等式和局部谱字符重复枚举。

## 10. 第四批：同一张量的条件接触已付，转向真实预测源

### 10.1 可以直接采用的新预算

固定原题临界自由态，令 \(\Pi=\mathbb E[\cdot\mid O]\) 保留全部奇子格自旋。对 (9.1) 的同一个完整 \(Q^0\)，将偶自旋代为
\(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\)、奇自旋保持原值，准确得到局部预测张量 \(\widehat Q^0\)。其分量位置及非对角双计数均不改变；支持增加一圈原 NN 邻域。

[完整张量条件响应](tensor-conditional-response.md) 与 [独审](review-tensor-conditional-response.md) 证明：对固定光滑紧支、对称且逐点无迹的张量源 \(k\)，
\[
\left|\left\langle[T_a^0(k)-\widehat T_a^0(k)]F_a\right\rangle\right|
\le C\epsilon_a,\qquad
\epsilon_a=|b_a|a^{-3/2}\sqrt{\log(2/a)}+b_a^2a^{-3}.
\tag{10.1}
\]
任意重叠的固定 Schwartz 场乘积保留原场矩条件 (M)。对
\(F_a=H_a(O)e^{i\Phi_a(f)}\)、\(|H_a|\le1\)，(10.1) 完全不需 (M)，常数对任意随 \(a\) 变化的保留记录乘子统一。题面指数窗口使 \(\epsilon_a\to0\)。

关键输入是有两个所用正交原生反射奇性的自旋奇局域源，其有限箱 signed 方差为对数乘系数平方和。更宽的 \(m\)-邻域要求允许有限个无符号短 lag：非对角的安全首 lag 为四，对角原生 coset 的首 lag 为三。偶—偶二次创新则需至少两条源腿碰撞，独立支付 \(b_a^2a^{-3}\)。不能只援用原 NN 源的单点创新公式。

原 NN metric 的对应结论见 [metric-field-response](metric-field-response.md)。它先给另一个耦合源的响应约化；本批已另外证明 (10.1) 确实用于第三批的同一个 \(Q^0\)。条件投影是普通 \(L^2\) 收缩，也保留
\[
\|\widehat T_a^0(e^a[h])-\widehat T_a^0(e(v_h))\|_2
\le C_h\sqrt a .
\tag{10.2}
\]
这些是原态的混合接触与普通范数估计，没有新的 OS 范数改善。

### 10.2 当前最直接的 Ward 估计

明确选连续应变 \(e=e(v_h)\)，并定义
\[
\mathcal R_a^Z(h)=\mathcal N_a(h)-(1-Z)T_a^0(e),
\qquad
\widehat{\mathcal R}_a^Z(h)=\mathcal A_a(h)+Z\widehat T_a^0(e).
\]
精确恒等式为
\[
\mathcal R_a^Z-\widehat{\mathcal R}_a^Z
=[T_a^0(e^a[h])-T_a^0(e)]
+Z[T_a^0(e)-\widehat T_a^0(e)].
\tag{10.3}
\]
第一项系数是 **一**。采用离散应变定义其他比较量时可能出现 \(1-Z\)，不可混用约定。由 (9.3)、(10.1)，固定有限 \(Z\) 给
\[
|\langle(\mathcal R_a^Z-\widehat{\mathcal R}_a^Z)F_a\rangle|
\le C(\sqrt a+|Z|\epsilon_a).
\tag{10.4}
\]
多项式版保留 (M)，有界记录乘特征相位版不需 (M)。

下一项首要估计因此是
\[
\boxed{\quad
\left\langle[\mathcal A_a(h)+Z_T\widehat T_a^0(e(v_h))]F_a\right\rangle
\longrightarrow0
\quad}
\tag{10.5}
\]
其中 \(Z_T\) 必须有限、非零，并对 \(h\)、外腿数及全部 \(f_r\) 统一。预测张量在此有明确原自旋公式、系数和有限支持；(10.4) 已支付从裸张量到它的全部接触差。尚未证明 (10.5)，不能把一次条件期望本身当作应力构造完成。

对特征源，保留记录的准确权重是
\[
\Pi e^{i\Phi_a(f)}
=e^{ib_a\sum_{x\in O}\sigma_x f(ax)}
\prod_{x\in E}\big[\cos(b_af(ax))+i m_x\sin(b_af(ax))\big].
\tag{10.6}
\]
应保留这个条件乘积，或明确支付其与条件均值相位的差在 raw 预测应力下的混合。单有无权重特征差趋零不足以删除一个未知尺度的应力插入；[metric-field-response](metric-field-response.md) (MF22) 的有限路径同样保留准确乘积。固定原 O 边缘的条件形变与使其乘上 \(e^{U_{a,s}}\) 的真实 pair 路径也不能混同。

### 10.3 两个已审的非线性工作接口

[真实保守轨道稿](nonlinear-loop-contact.md) (N11)、(N11a) 对任意 \(Z\) 给
\[
S-ZD=K^Z-ZC,\qquad
\Pi_{\rm orbit}K^Z=0,\qquad C=\Pi_{\rm orbit}D .
\]
全部二阶及更高的平滑源碰撞已经为 \(O(b_a^2a^{-3})\)。留下外壳预测 \(C\) 和准确一阶系数
\[
B_k^Z=(1-Z)(m_{k-1}-m_{k+1})
-\frac Z{\beta_c}\partial_{A_k}C .
\tag{10.7}
\]
特征源版无 (M)，多项式版有 (M)。两项均需宏观有符号抵消；采样差仍取真实位置。两个可实现外壳使局部一阶归零分别要求不同的 \(Z\)，已严格排除逐外壳统一消去。三负缺陷的全参数总和则排除任何固定有限支持、平移协变、逐配置的纯空间散度原像。它们都不否定 (10.5) 的宏观幅度匹配。

[Gaussian 桥](gaussian-loop-bridge.md) 采用经全文核查的 unit 3.3.5 精确原 Ising 辅助表示：
\(B=\lambda I+\beta_cN\)、\(C=B^{-1}\)、\(\lambda>6\beta_c\)、
\(\psi=\sigma+\eta\)、\(\eta\sim N(0,C)\) 独立。
实际环流矩阵 \(M=A_h/(2a^2)\) 给 \(H=[M,B]\) 和同一
\(S_a=\sigma^{\mathsf T}H\sigma/2=T_a^0(e^a[h])\)。
本批新证 \(HCf_a=a^2(g_a)_a\)，全部固定 Schwartz 半范数一致受控。对辅助二次插入 \(\mathcal Q_a\)、源 \(Y_a=b_a\psi(f_a)\) 和 \(q_a=b_a^2 f_a^{\mathsf T}Cf_a\)，
\[
\left|e^{q_a/2}\langle\mathcal Q_a e^{iY_a}\rangle
-\langle S_a e^{i\Phi_a(f)}\rangle\right|
\le C(|b_a|a^{-1/2}+b_a^2a^{-1})
\tag{10.8}
\]
不需 (M)。二、四外腿的连通转换分别有
\(O(a^{3-2\Delta})\)、\(O(a^{4-4\Delta})\) 的无 (M) 小量。
全部固定阶在 (M) 下有 \(O(a^2+b_a^2a^{-1})\)。
普通场乘积须用明确 Gaussian 正常积，不能借连通公式删除低阶 raw 响应。

完整辅助势响应
\[
\mathscr V_a(h)=\sum_x(M\phi)_x\tanh\phi_x
\]
满足无 (M) 的原模型比较
\[
\left|e^{q_a/2}\langle\mathscr V_a(h)e^{iY_a}\rangle
-\langle\mathcal N_a(h)e^{i\Phi_a(f)}\rangle\right|
\le C b_a^2a^{-3}.
\tag{10.9}
\]
因此 (10.5) 也可通过
\(\mathscr V_a-(1-Z_T)\mathcal Q_a\) 检验，保留去卷积因子和 (10.8) 的接触误差。尚缺的是这个完整非线性势的统一混合估计；标准 HS 变换、纯 Gaussian 接触或形式链式法则都不能替代它。

### 10.4 第三法向的实际低能义务

[剪切尾谱](shear-contact-spectrum.md) 从同一个原态谱
\(F(p,t)=\kappa(t)+O(|p|^2)\) 构造规范 \(p=0\) 正尾测度 \(\sigma_0\)。已经证明两条等价：
\[
\kappa(t)-\kappa(0)=O(1-\cos t)
\quad\Longleftrightarrow\quad
\int_{1/2}^1(1-\lambda)^{-3}\,d\sigma_0<\infty ,
\tag{10.10}
\]
\[
\exists A\in\mathbb R:\ 
\kappa(t)-\kappa(0)-A(1-\cos t)=O(|t|^3)
\quad\Longleftrightarrow\quad
\sigma_0([1-\varepsilon,1])=O(\varepsilon^4).
\tag{10.11}
\]
等价条件的实际成立仍未证明。即使 (10.11) 成立，当前横向误差只能给
\[
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^4+C\varepsilon |p|^2 .
\tag{10.12}
\]
二维 \(|p|\le\varepsilon\) 积分为 \(O(\varepsilon^5)\)，而全部光滑 raw 体源的 \(O(1)\) 平方 OS 范数要求相应 \(O(\varepsilon^6)\) 联合质量。五次上界不是发散下界。应继续寻找更强横向的正法向间隙比较，或直接证明所需联合质量，不能从两次普通反射切片自动多取一个导数。

保持正确反射字符的有限局部热浴反项只把安全尾测度乘以 \(\lambda^{N'-4}\)，不会改变 (10.10)–(10.11) 的近一行为；半径 \(L_R=o(R)\) 的增长接触在 \(\lambda\ge1-R^{-1}\) 同样不能改变该阶数。局部热浴的动态谱与这里的空间 \(T_3\) 谱有不同定义，不得互相代入。

### 10.5 退出线与全题剩余条件

第四批已在 (9.6) 新增同一 \(Q^0\) 的可消失接触、准确非线性接口和严格机制边界。下一批优先争取 (10.5) 的有符号实际响应、统一非零 \(Z_T\)、(10.10)–(10.12) 的原态低能新输入，或同一张量的迹与 SCT 连接区域。没有新证据时，不再重复有限轨道、局部纯空间原像或已支付的 Gaussian 接触。

无迹是本批对数小量的实质条件。有限条件形变留下四维立方标量奇扇区；它与原自旋场的统一幅度/算符匹配、迹/Weyl 得分和 canonical 接触尚未解决。第 2 节的固定纯幂矩、全实网格唯一非零非高斯极限、全部 OS/正则性及完整有限 Möbius 域量词继续保留。当前没有针对原题确切模型的严格反例。

完整综合与来源见 [第四批报告](../output/batch-04.md)、[固定来源](../input/batch04-source.json)，各主稿与独审均可从报告进入。


## 11. 第五批：原第三法向已得三次谱界，Ward 权重桥已付

本节记录第五批当时取代第 10 节的接续状态；当前最新入口为第 12 节。历史判断保留，其中第 11.1 节的过强 OS 必要前置另作明确更正。四份主稿、四份非作者独审与完整条件见 [第五批报告](../output/batch-05.md)。

### 11.1 第三法向新增了实际输入

对前批同一个规范正轴测度，现在已在原临界自由态证明
\[
\sigma_0([1-\varepsilon,1])\le C\varepsilon^3,\qquad
\sigma_p([1-\varepsilon,1])
\le C\varepsilon^3+C\varepsilon s(p),
\quad s(p)=\sum_{i=1}^2(1-\cos p_i).
\tag{11.1}
\]
因此实际 joint measure 满足
\[
\Sigma\{1-\lambda\le\varepsilon,\ |p|\le\varepsilon\}
\le C\varepsilon^5.
\tag{11.2}
\]
原 \(q_{12}\) 在第三坐标法向、固定严格正物理间隙的 smooth raw body source 有
\[
\|q_{12}(h_R)\|_{\theta_3}^2\le C_h R.
\tag{11.3}
\]
联合先前两个法向，三个坐标法向均已具备相同阶预算，无需 (M)。

新增机制是把实际 \(\bar q_{12},\bar q_{23}\) 对齐 cube centers，依次用 diagonal 与 coordinate RP，得到 L²-normalized bump 的
\[
N_R(n)\le C R^{-1}\sqrt{N_R(n/2)}.
\]
uniform transverse error 为 \(CR^{-2}\)，positive normal kernel 遂给
\(M(r)\le Cr^{3/2}J(r)^{1/2}+Cr^3\)。
有限 \(B_\varepsilon=\sup_{\varepsilon\le r\le1}M(r)/r^3\) 的整个谱区间 bootstrap 关闭三次质量。安全 tail start 从四到五的 measure multiplier 是 \((1+\lambda)^2/4\)，最后明确传回原 \(\sigma_0\)；没有选择 sharp \(p=0\) 状态。见 [完整证明](shear-transverse-response.md) 与 [独审](review-shear-transverse-response.md)。

第 (10.10) 的有限逆三次矩**仍未得到**。当前只有所有 \(q<3\) 的逆矩及
\[
|\kappa(t)-\kappa(0)|
\le C(1-\cos t)\log\frac4{1-\cos t}.
\tag{11.4}
\]
要获得无对数的任意 profile 第三法向 Dirichlet 界，需要越过这个边界；要获得 raw body \(O(1)\) 平方 OS 范数，仍需更强 joint 六次预算或其他同等有效机制。五次上界不是发散下界。三次 scalar bootstrap 的饱和密度只用于说明当前不等式的限度，不是原 Ising 谱反例。

**第六批更正（保留第五批原句以记录失败）**：上一句关于“任意 profile 第三法向 Dirichlet 界需要越过这个边界”的要求过强，现予撤回。现有三次轴质量已足以通过反射后的半轴 Hankel–Hardy 证明全 profile OS Dirichlet；见第 12.1 节、[SB 主稿](shear-spectral-boundary.md) 与 [独审](review-shear-spectral-boundary.md)。有限逆三次矩仍等价于 ordinary Fourier multiplier 的二次余项，旧 C12–C14 的充分链保持正确；它不是该 OS 结论的必要前置。raw body O(1) 与更强 joint 预算仍未得到。

### 11.2 准确保留场与应力权重的接续方程

仍令 \(\Pi=E[\cdot\mid O]\)、\(\nu=\mu|_O\)、\(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\)。定义
\[
\Psi_a(f)=\Pi\Phi_a(f),\quad
V_a(f,g)=b_a^2\sum_{x\in E}(1-m_x^2)f(ax)g(ax),\quad
\bar q_a(f,g)=\mu V_a(f,g).
\tag{11.5}
\]
固定 even local average 的原态 moment bound，按 peer 3.3.5 EM10–EM21 的完整已核查范围给
\[
\|V_a-\bar q_a\|_p\le C_p b_a^2a^{-2},\qquad p<\infty.
\tag{11.6}
\]
特征源只需 \(p=2\)，root 还独立从有限 switching 的两个 cross factors 重建了此阶。

准确 deterministic factor 保留后，同一 raw predictor 满足
\[
\left|
e^{\bar q_a(f,f)/2}
\mu[\widehat T_a^0(k)H_a(O)e^{i\Phi_a(f)}]
-\nu[\widehat T_a^0(k)H_a(O)e^{i\Psi_a(f)}]
\right|
\le C\delta_a,
\tag{11.7}
\]
\[
\delta_a=b_a^2a^{-7/2}+|b_a|^3a^{-9/2}\to0,
\qquad |H_a|\le1.
\]
此式完全不需 (M)。不能在一个未知 raw response 上单独丢掉 \(\bar q\)，即使它趋零；未居中的粗预算在 \(\Delta\ge3/4\) 时不能覆盖所需极限。

对同一个 fixed finite \(Z\)、\(e=e(v_h)\)，原 loop source 给
\[
\begin{split}
&e^{\bar q_a(f,f)/2}
\mu[(\mathcal A_a(h)+Z\widehat T_a^0(e))e^{i\Phi_a(f)}]\\
&\quad=
\nu[(i\Psi_a(v_h\cdot\nabla f)+Z\widehat T_a^0(e))e^{i\Psi_a(f)}]
+O(|b_a|a^{-1/2}+\gamma_a+|Z|\delta_a),
\end{split}
\tag{11.8}
\]
其中
\(\gamma_a=b_a^2a^{-3}+|b_a|^3a^{-9/2}+b_a^4a^{-11/2}\)。
全部误差在目标 \(1/2<\Delta<1\) 中消失，仍无 (M)。任意 \(H_a\) **不**加入这条 loop identity，因为它有自己的微观 finite difference。

所以当前最具体的未闭合条件是
\[
\boxed{\quad
\nu[(i\Psi_a(v_h\cdot\nabla f)+Z_T\widehat T_a^0(e(v_h)))
e^{i\Psi_a(f)}]\longrightarrow0
\quad}
\tag{11.9}
\]
对所有固定 \(h,f\)，同一个有限非零 \(Z_T\)。整项 vanishing 的等价不需要 individual raw response bounded，因为 (11.8) 的 deterministic factor 上下统一有界。

固定全部多项式层级在 (M) 下也已接通，但必须用
\(\exp(\sum t_r\Phi_r-\frac12\sum t_rt_s\bar q_{rs})\)
的 multilinear coefficients。条件 pair block 是 centered \(V-\bar q\)，所有更高 Bernoulli cumulants 仍保留并估计。普通 hierarchy 与此 normal-product hierarchy 通过有限 triangular pairings 等价，不能删去未知低阶 tensor responses。见 [retained Ward 主稿](retained-ward-response.md) 和 [独审](review-retained-ward-response.md)。

### 11.3 条件预测可以增长，响应与分离信息仍保留

令 \(P_n=\Pi_{c_n}\cdots\Pi_{c_1}\) 为任意确定颜色序列，\(T_a^{(n)}=P_nT_a^0(k)\)。新证明按实际支持半径 \(\rho\) 追踪了每个常数：flat first contact 的 FKG bound 为 \(K^2\rho^{13}/(1+r)\)，两次安全 ordinary RP slices 给 \(\rho^{15}\log D\)，真实中心差和 conditional Taylor 另行支付。

设初始固定支持半径为 \(\rho_0\)，在 \(a(\rho_0+n)\le1\)、\(|b_a|(\rho_0+n)^3\le1\) 的有限尺度条件下，结果是
\[
\left|\mu[(T_a^0(k)-T_a^{(n)}(k))F_a]\right|
\le C[(1+n)^{17/2}|b_a|a^{-3/2}\sqrt{\log(2/a)}
+(1+n)^7b_a^2a^{-3}].
\tag{11.10}
\]
特征源无 (M)，固定多项式需 (M)；整个迭代不附加 arbitrary retained multiplier。对
\[
n_a=O(a^{-\kappa}),\qquad \kappa<(3-2\Delta)/17,
\tag{11.11}
\]
误差趋零，且上述两个有限尺度条件在充分小 \(a\) 自动满足。任何固定 \(\kappa<1/17\)（例如 \(1/20\)）覆盖整个指定指数开区间。

若左右完整自旋支持在原 NN graph distance 上大于两侧投影次数之和，原条件独立给
\[
\mu[(P_nU)(Q_mV)]=\mu[UV].
\tag{11.12}
\]
反射即使换色也只改变反射侧的投影序列，所以在正物理间隙尚未被支持扩张吃掉时，平方 OS norm 准确保持。它不会随着预测次数增加而自动变小。不可先在 fixed mesh 把次数送到无穷，再交换与 \(a\to0\)；(11.10) 未批准该限序。见 [增长预测证明](tensor-projection-iteration.md) 与 [非作者独审](review-tensor-projection-iteration.md)。

### 11.4 实际非线性辅助流的已证作用范围

在前批准确 HS lift 中，\(B=\lambda I+\beta_cN\)、\(C=B^{-1}\)，令
\[
r=C\phi-\tanh\phi,\qquad \dot\phi=M_a r.
\tag{11.13}
\]
固定 mesh 下 \(M_a\) 有限支撑且反对称。完整条件作用量使用 \(C_{II}\) 和准确外部线性项；全局 ODE 保作用量与体积，故保原辅助 Gibbs law。对于 \(Y_a(f)=b_a f_a^\top C\phi\)，
\[
\dot Y_a(f)=-b_a r(M_aCf_a),\qquad
\left\|\sup_{|s|\le T}|Y_a(f;\phi_s)-Y_a(f;\phi_0)|\right\|_p
\le CT|b_a|a^{-3/2}.
\tag{11.14}
\]
不能把 \(M_aC\) 换序。真实条件 Bernoulli 回抽给原 Ising endpoint coupling：
\[
\|\Phi_a(f;\sigma_s)-\Phi_a(f;\sigma_0)\|_p
\le C(1+T)|b_a|a^{-3/2},\qquad |s|\le T.
\tag{11.15}
\]
固定时间或 \((1+T_a)a^{3/2-\Delta}\to0\) 的增长窗口内，其目标尺度作用趋于恒等。该更新只读有限 \(I\) 加 NN collar，Gaussian 的有限 covariance 包含原无限核 \(C_{II}\)，不是重新选择的有限图 inverse。\(K_s^*=K_{-s}\)，时间对称化满足详细平衡；投影核没有被宣布为 semigroup。

还有精确 contact covariance
\[
E(r_xr_y)=C_{xy}-d\delta_{xy},\quad
E(r_x\sigma_y)=d\delta_{xy},\quad
d=E\,\operatorname{sech}^2\phi_0,
\]
及 \((\lambda+6\beta_c)^{-1}-d>0\) 的 strict auxiliary contact gap。它由独立 onsite Gaussian 的高 Hermite 分量证明，与目标非 Gaussian 性无关；它只给初速度的正归一化方差，不给有限时间位移下界，也不是临界 spin 或空间 shear 的 mass gap。

因此无需再用这个已证 macrotrivial flow 反复尝试生成目标几何 Ward。真正有用的新机制必须在原 retained action 中产生 (11.9) 的 scalar transport，或直接支付原线性辅助流的完整 nonlinear potential response。见 [实际非线性流](auxiliary-chain-response.md) 与 [独审及原 spin finite-kernel 补审](review-auxiliary-chain-response.md)。

### 11.5 下一批的证据门槛与完整题面

优先研究 (11.9) 的原态有符号混合估计及共同非零幅度，或在 (11.1) 已证基础上排除逆三次的 logarithmic boundary、改善 joint transverse mass。若转向 Weyl/SCT，必须继续使用同一张量并支付第 4 节的三个有符号 first-spherical-harmonic 壳估计，而不是仅从无散度 transport、定性聚类或 scale covariance 推断全共形性。

不重复已经支付的 finite projection algebra、Gaussian contact、local pure-divergence no-go 与固定 shell calibration；更深局部预测也不能用来宣布 remaining stress 消失。新的投入以能否给出真实原态混合率、正确幅度或更强低能质量为准。

完整题面的一个固定纯幂 \(b_a=c a^{3-\Delta}\)、全部实 \(a\downarrow0\) 的 S′ law 与全部 Schwartz 混合矩、非零非 Gaussian 性、完整 OS 包括聚类、separated kernels 正则性、规范二点函数与全部有限可容许 Möbius 变换，仍未整体建立。当前没有原题确切模型的严格反例。

## 12. 第六批：完整应变、有限共形输运与全 profile OS 已接通

本节是最新接续入口；第 11 节保留第五批当时的证明与判断，其中 §11.1 的 OS 必要前置已明确纠正。四份新主稿、非作者独审及完整来源见 [第六批报告](../output/batch-06.md)。完整原题的模型、固定纯幂、全实网格及所有混合矩量词保持不变。

### 12.1 第三法向的全 profile OS 不再需要追逐逆三次对数边界

同一个 q₁₂ 的规范正尾由已证三次轴质量给 \(|c_n|\le Cn^{-3}\)；所有有限短 lag 单独用有界 multiplier 支付。合法 site/bond 第三法向的反射距离是 \(n+m-\tau\)，\(\tau\in\{0,1\}\)，所以
\[
\left|\sum_{n,m\ge1}\overline{u_n}u_m c_{n+m-\tau}\right|
\le C\sum_{n\ge1}\frac{|u_n|^2}{n^2}
\le C'\sum_{n\ge1}|u_n-u_{n-1}|^2 .
\tag{12.1}
\]
零延拓保留边界和最后一跳。普通 transverse cross-form 余项由 D₁+D₂ 支付，得到真实原态
\[
\boxed{\quad
0\le\|q_{12}(g)\|_\theta^2
\le C\sum_{\ell=1}^3\sum_x|g_{x+e_\ell}-g_x|^2 .
\quad}
\tag{12.2}
\]
任意有限 signed/complex g 的完整四自旋支撑必须严格在正侧；所有合法 coordinate site/bond 平移面统一。还有
\[
\|q_{12}(g)\|_\theta^2
\le C\left[D_{12}(g)+
\sum_{x_\perp,n\ge1}\frac{|g(x_\perp,m_\theta+n)|^2}{n^2}\right],
\tag{12.3}
\]
从而深度至少 L 时末项可换为 \(L^{-2}\|g\|_2^2\)。与旧两个法向及 cubic symmetry 合并，可在每个固定 coordinate OS 空间中支付整个非对角 Q⁰ 的同类界，外态保留真实 OS 范数，不需 (M)。

在已有普通 transverse cross-form 和规范正尾结构下，(12.2) 与三次轴质量等价：反向先固定法向长度 R，再送横向宽度到无穷；正尾下界 \(R^2\sigma_0([1-R^{-1},1])\) 与 Dirichlet 成本 \(R^{-1}\) 相比恰给三次。没有构造 sharp p=0 态。见 [SB1–SB26](shear-spectral-boundary.md) 及 [非作者独审](review-shear-spectral-boundary.md)。

旧有限逆三次矩与 ordinary Fourier 二次模连续性的等价仍正确；它是另一项接口。第 11.1 节确实把它作为 (12.2) 的必要前置，要求过强，现予撤回。正 Poisson mixture 可同时有普通 \(t^2\log(1/|t|)\) 与半轴无对数 Dirichlet；这个标量校准不是原 Ising 谱反例。仅为证明 (12.2) 而继续追逐该 logarithm 已无必要。

(12.2) 的 smooth raw body 平方范数仍为 O(R)，没有多出一个消失尺度。对角 E_g、raw O(1)、四次轴质量和 joint 六次仍未得到；不能把扩大 profile 范围写成应力标度极限。

### 12.2 原保留自旋已有真正 scalar transport，非线性接触不能逐循环删除

原 ν=μ|O 中令
\[
\Xi_a(f)=2b_a\sum_{x\in O}\sigma_xf(ax),\qquad
r_x=m_x-H_x/6,\quad x\in E.
\]
实际零电荷恒等式 \(r(g)=\Pi[\sigma\cdot(6I-N)g_E/6]\) 给所有 signed ℓ² 系数的 sub-Gaussian 上界。真实三点条件块、108 个偶 cosets 和唯一顶次 Walsh 系数还给
\[
\kappa_\beta\|g\|_2^2
\le\operatorname{Var}_\nu r(g)
\le(6\beta_c)^{-1}\|g\|_2^2,\qquad \kappa_\beta>0.
\tag{12.4}
\]
这是指定 local residue 的原态协方差预算，不是临界自旋或应力谱隙。

原 source 的 rough-envelope Gaussian domination 明确允许奇子格 mask，故所有固定 p 和 Schwartz f 有
\[
\|\Psi_a(f)-\Xi_a(f)\|_p+\|\Phi_a(f)-\Xi_a(f)\|_p
\le C_{p,f}|b_a|a^{-3/2}.
\tag{12.5}
\]
非零 f 的第一项 L² 范数具有同阶正下界。任意重叠 f、g 与任意 \(|H_a(O)|\le1\) 满足
\[
\left|\nu H_a\{
\Psi_a(g)e^{i\Psi_a(f)}-\Xi_a(g)e^{i\Xi_a(f)}
\}\right|
\le C(|b_a|a^{-3/2}+b_a^2a^{-4})\longrightarrow0 .
\tag{12.6}
\]
scalar Ward 外腿的非线性现在已可支付。

对 raw 非对角 S，如果其全部端点与全部外源及其 NN collar 在一个坐标面的两侧有固定正物理间隙，且 H 仅依赖外源正侧的奇记录，则
\[
|\nu[\widehat S_aH_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]|
\le C|b_a|a^{-2}\longrightarrow0.
\tag{12.7}
\]
RT 主稿只用第五批已审 smooth-body OS，避免与本批 SB 相互为前提。整合 (12.2) 后，同一支撑条件下任意有限 off-diagonal coefficient arrays 的一般预算为
\[
C|b_a|a^{-3/2}
\left(\sum_{i<j}D(E^a_{ij})\right)^{1/2}.
\tag{12.8}
\]
这里用原 μ 的 OS 空间，没有假设 Π 在 OS 中收缩。重叠 raw tensor、对角 tensor、任意两侧记录不在 (12.7)–(12.8) 的范围内。

步长二四点奇循环的准确原 retained RN 涉及二十个偶星和五十三个奇 halo 点。真实有符号 score
\[
\mathcal A_a^O(h)=\frac1{8a^2}\sum_{x\in O}
h(a(x+e_i+e_j))(\rho_x^+-\rho_x^-)
\]
给
\[
\nu[\mathcal A_a^O(h)e^{i\Xi_a(f)}]
=i\nu[\Xi_a(v_h\cdot\nabla f)e^{i\Xi_a(f)}]
+O(b_a^2a^{-3}+|b_a|a^{-1/2}).
\tag{12.9}
\]
原两色循环与这个真实奇循环的 scalar characteristic transport 因而相同至已付趋零误差，准确 \(e^{\bar q_a/2}\) 保留。任意 H 的有限差分不能从此式删除。特征版本不需 (M)，固定多项式仍需 (M)。

一个真实两缺陷记录在 flat source 上有
\[
\Delta_P\Psi_a=b_a[2\tanh4\beta-\tanh2\beta-\tanh6\beta]\ne0
\]
且事件概率有固定正下界，虽 \(\Delta_P\Xi_a=0\)。它否定 Ψ 逐循环 \(O(|b|a)\) 的捷径，不否定宏观有符号抵消。见 [RT1–RT32](retained-transport-response.md) 和 [独审](review-retained-transport-response.md)。

下一步应直接估计完整 log-cosh score 与同一 \(\widehat T_a^0\) 的混合及共同非零幅度。不能因为 (12.9) 正确便宣称二者已匹配，也不能把 (12.6) 的标量范围扩大为所有 raw 应力相位。

### 12.3 一般向量场的完整 strain 与 Weyl 桥已经支付

取
\[
u_{a,i}=v_i-\frac{a^2}{24}\partial_i^2v_i,\qquad
M_{x,x+e_i}=\frac{u_{a,i}(a(x+e_i/2))}{2a},
\quad M_{x+e_i,x}=-M_{x,x+e_i}.
\]
M 的行和通常非零。准确 \([M,B]\) 的矩阵对角项与 Q⁰ 的 spin-square 常数匹配；半密度源为
\(Mf=(v\cdot\nabla f+\tfrac12\operatorname{div}v\,f)_a+O_{\mathcal S}(a^2)\)。
对角四阶 stencil 修正使完整 strain 的标量误差可直接由 bounded spins 以 O(a) 支付，无迹部分以原 signed variance 付 O(√a)：
\[
\|T_a^0(e^a[v])-T_a^0(e(v))\|_2\le C_v\sqrt a.
\tag{12.10}
\]
任意紧支 v 成立，不需 scalar susceptibility 或 (M)。

实际 trace \(\Theta(w)=\frac{\beta_c}{4}\sum w(\sigma_{+i}-\sigma_{-i})^2\) 的 quadratic matrix 对平滑 Cf 有 a² 收益。准确 auxiliary dilation score \(\mathcal A_D\) 与原 spin-flip \(\mathcal W(\omega_a)\) 的响应差也已控制为 \(O(|b|a^{-1/2}+b^2a^{-3})\)。NN thermal、距离二 trace 和 W 不是同一局部函数，不能直接删除其差。

令 \(\omega=\operatorname{div}v/3\)、\(\mathcal C(v)=e(v)-\omega\delta\)、\(\kappa=3/2-\Delta\)、\(K=M-\kappa\operatorname{diag}\omega_a\)。以真实辅助概率得分 \(\mathcal A_K\) 定义
\[
\mathcal J_a^{Z,\Delta}(v)
=Z(\mathcal Q_M-\mathcal Q_\Theta)-\mathcal A_K.
\]
其准确 deconvolution 给
\[
e^{q_a^G/2}E[\mathcal J_a^{Z,\Delta}(v)e^{iY_a(f)}]
=\mu[(ZT_a^0(\mathcal C(v))
+i\Phi_a(L_v^\Delta f))e^{i\Phi_a(f)}]
+O(\sqrt a+|b_a|a^{-1/2}+b_a^2a^{-3}),
\tag{12.11}
\]
其中 \(L_v^\Delta=v\cdot\nabla+(3-\Delta)\omega\)。再用前批条件 tensor/noise 桥得到当前最完整的原保留态目标：
\[
\boxed{\quad
\nu[(Z_T\widehat T_a^0(\mathcal C(v))
+i\Psi_a(L_v^\Delta f))e^{i\Psi_a(f)}]\longrightarrow0
\quad}
\tag{12.12}
\]
对同一个有限非零 Z_T、所有固定 v、f。**(12.12) 消失和非零统一幅度均未证明。** Gaussian \(q_a^G\) 与 Bernoulli \(\bar q_a\) 分开保留；raw response 未知有界时不单独删去确定因子。所有特征桥无需 (M)，小网格 normalization bound \(b_a^2a^{-3}\le C_0\) 由目标纯幂满足。完整固定多项式使用准确 normal-product contacts 并保留 (M)。

SCT 二次生成元的修正仅为常向量 \(-a^2b/12\)；完整 stencil 在准确 SCT 区域内有 \(E^a[v]=0\)。这把应力留在真实连接区，没有支付它的有符号响应。trace 被定义为 −ΔW 的 representative 也不自动具有 canonical divergence。见 [CW1–CW33](trace-conformal-response.md) 与 [root 独审](review-trace-conformal-response.md)。

### 12.4 正确有限共形权重与 RN 已给出，弱中性仍是实际待证条件

令 \(L_{a,s}=e^{sK_a}\)、\(P_{a,s}=BL_{a,s}^{\mathsf T}C\)。真实 finite active set 上 detL=1。全部固定 Schwartz seminorm 与一次时间导数、所有有界时间窗统一有
\[
P_{a,s}f_a=(U_{s,\Delta}f)_a+O_{\mathcal S,T}(a^2),\qquad
U_{s,\Delta}f=J_{F_{-s}}^{1-\Delta/3}f\circ F_{-s}.
\tag{12.13}
\]
proof 使用 skew physical shifts、weighted Sobolev energy 与 Duhamel，没有 \(e^{CT/a}\)。原 μ 源差全部固定 Lp 成本为 \(O(|b|a^{-1/2})\)；同一 HS coupling 的 Y 与 Φ 全时间 sup 差为 \(O(|b|a^{-3/2})\)。

完整 conditional action 使用原无限核 restriction C_II 及外部 linear term，得到正 RN
\(R_{a,s}=\exp\{S_I(\phi_I)-S_I((L_{a,-s}\phi)_I)\}\)，条件期望准确为一。准确换元后才 Gaussian conditioning，故
\[
\begin{split}
\mu[e^{i\Phi_a(U_{s,\Delta}f)}]-\mu[e^{i\Phi_a(f)}]
={}&e^{q_{a,s}/2}E[(R_{a,s}-1)e^{iY_a(f)}]\\
&+O(|b_a|a^{-1/2}+b_a^2a^{-3}),
\end{split}
\tag{12.14}
\]
其中 \(q_{a,s}=b_a^2(P_{a,s}f_a)^{\mathsf T}C(P_{a,s}f_a)\)，并明确使用 \(b_a^2a^{-3}\le C_0\)。没有证明 R→1、TV 或额外 Lq 密度界。

(12.14) 对一般 compact v 是响应比较。只有 v 或有限复合在全部探针轨迹邻域实现题面的 similarity/SCT 时，右侧主项趋零才是共形不变性目标；一般 diffeomorphism 的 Ward 有 (12.11) 的应力，不要求无补偿中性。

有限 admissible SCT 点组的参数极点是有限集。两段路径避开极点并在每段紧 world tube 上 cutoff，可实现题面允许的终点，即使直线参数路经过无穷点。有限矩阵复合遵循正确转置源顺序。没有从逐固定时刻的 infinitesimal cancellation 自动交换出 finite identity；需要控制实际流动外源与相应密度。见 [FT1–FT29](finite-conformal-transport.md) 与 [非作者独审](review-finite-conformal-transport.md)。

### 12.5 下一批的证据门槛

首选 (12.12) 的原态有符号混合率与共同非零 Z_T，或 (12.14) 在真正共形作用下的弱密度中性。无散度部分可用 (12.9) 的真实奇循环；可压缩部分已有完整 \(\mathcal J^{Z,\Delta}\)。正确权重、完整 strain、Gaussian contacts 和 scalar phase bridge 已支付，不应无新疑点地重做。

SCT 仍需同一张量的三个 first-spherical-harmonic 壳估计，或等效的有符号连接区控制。(12.2) 支持更广半空间 profile 和深度分区，但不能自行控制包围探针的整个 shell，也不涵盖对角应力。进一步 joint 低能收益必须来自新实际证据。

原题全部义务继续未闭合：同一固定 c、Δ 的存在，全部实 a↓0 的 S′ law 与所有 Schwartz mixed moments，非零非 Gaussian、完整 scalar OS 含 clustering、分离点核正则、规范 S₂ 和所有 finite-admissible Möbius。当前不存在针对原题确切模型的严格反例。本批既保留失败记录，也不把有限局部 witness 外推为原题不可能。


## 13. 第七批：完整无迹 OS 已付，主估计集中到有符号 Ward 与 SCT 连接区

当前接续以 [第七批完整报告](../output/batch-07.md)、
[固定来源](../input/batch07-source.json) 和
[综合范围审查](../msg/review-batch07-scope.md) 为准。
§12 的历史论证保留；其中 diagonal OS 和分离对角 phase 的
缺口现由 DO 关闭，有限流统一性由 WF 给出准确的条件性支付。
完整原题和共同非零 Ward 幅度仍未证明。

### 13.1 同一张量的全部逐点无迹坐标 OS 与分离相位

对 \(R_i=\sigma_{x-e_i}\sigma_{x+e_i}\)、\(P=I-\mathbf1\mathbf1^T/3\)，
[DO1–DO28](diagonal-os-response.md) 及其
[完整独审](review-diagonal-os-response.md) 证明
\[
 F_R(0)=\kappa_RP,\quad
 \|F_R(k)-\kappa_RP\|\le C\sum_i(1-\cos k_i),\quad
 \kappa_R\ge\tfrac12\operatorname{sech}^4(6\beta_c)>0.
 \tag{13.1}
\]
新的对象特异证明包括距离二对的原生 lag 1、完整 endpoint 支撑、
两个 alias 和双色 quadratic-chaos 下界。方法归属已核读的
peer 中心对称 NN 键矩阵证明；没有把 NN 键和距离二对认成同一对象。

ordinary 双源余项在严格反射间隙内准确消去 contact，与旧 SB 合并给
\[
 0\le\|T^0(E)\|_\theta^2
 \le C\left[\sum_iD(E_{ii})+2\sum_{i<j}D(E_{ij})\right].
 \tag{13.2}
\]
任意有限 signed/complex profile、所有合法 coordinate site/bond
面均可用，但每个顶点 trace 必须为零，且逐分量完整自旋支撑
严格半空间。scalar trace 与任意连续法向不在结论内。
smooth raw body 的平方仍为 \(O(a^{-1})\)，不是 \(O(1)\)。

因此在原 §12.2 的同一坐标面、固定正物理间隙、probe 侧
奇记录 \(|H_a|\le1\) 条件下，
\[
 |\nu[(\Pi S_a)H_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})]|
 \le C|b_a|a^{-2}\to0
 \tag{13.3}
\]
现在涵盖**全部逐点无迹** smooth \(S_a=T^0(E(a\cdot))\)。
原 \(\mu\) 的 OS 空间支付此式，不需要 \(\Pi\) 的 OS contraction
或 (M)。任意 SCT 包围壳和两侧记录仍不能套用。

Eg 规范零切向轴谱另有有限 inverse-third moment、端点质量
\(o(\varepsilon^3)\)、尾系数 \(o(n^{-3})\)。这只属于该对象更强
ordinary modulus 的推论，不是全 profile OS 的必要条件，
也不自动给予任何 \(3+\eta\) 幂、off-diagonal ordinary modulus
或 raw \(O(1)\)。

### 13.2 原自旋的有限几何作用已经实现，密度响应未消失

[RF1–RF33](retained-finite-transport.md) 及
[独审](review-retained-finite-transport.md) 给任意紧集外恒等、
保体积 smooth \(F\) 的有限两色自旋置换。固定基本胞体积为
\(2a^3\)，其与活动紧集相交的有限胞并集准确 \(F\)-不变；
有限双随机交叠与自足 Hall 证明给
\[
 \sup_x|a\widetilde\pi_ax-F(ax)|\le C_Fa,\qquad
 \|\Phi_a(f)\circ P_{\widetilde\pi_a}-\Phi_a(f\circ F)\|_p
 \le C_{p,F,f}|b_a|a^{-3/2}.
 \tag{13.4}
\]
所有实网格成立；粗源能量已支付，未将匹配当光滑。

完整原 Gibbs RN 与奇 log-cosh RN 准确满足
\[
 \Pi R_{\rm full}=R_{\rm odd},\qquad
 \Psi_a^\pi(f)\circ P_{\pi_O}
       =\Pi[\Phi_a(f)\circ P_{\widetilde\pi}],
 \quad
 \|\Psi_a^\pi(f)-\Xi_a(f)\|_{L^p(\nu')}
                       \le C|b_a|a^{-3/2}.
 \tag{13.5}
\]
必须使用改变律中的真实 \(\Psi^\pi\)，不能继续套原 \(\Psi\)。
因此
\[
 \mu[e^{i\Phi_a(f\circ F)}]-\mu[e^{i\Phi_a(f)}]
 =\nu[(R_{\rm odd}-1)e^{i\Xi_a(f)}]+O(|b_a|a^{-3/2}).
 \tag{13.6}
\]
这里主项仍待估计。固定乘积保留 (M)；特征比较无 (M)。
匹配 \(F_{-s}\) 对齐 FT 的正时间 source 约定；逐时间独立
Hall 匹配不给可微流或同一个 Ward 幅度。

均匀等权格点置换若以 \(o(1)\) 逼近 \(F\)，计数恒等式强迫
\(F\) 保体积，且非保体积时可给正误差下界。
故这条置换路线不能直接实现压缩 SCT；保留作为已证明的机制限制，
不是完整共形目标的反证。

### 13.3 普通得分范数已证明过大，一个条件噪声分量却可支付

[GS1–GS26](geometric-score-fluctuation.md) 与
[独审](review-geometric-score-fluctuation.md) 在同一实际 HS lift 中
对固定非零紧支光滑向量场 \(v\)，把几何得分的混合有向对投到
\[
 \mathcal P_M=\sqrt\rho\sum_{x\ne y}M_{xy}R_{A_x}(G_x)G_y.
\]
\(R_A\) 为 tanh 对 \(1,G\) 的正交余项。
有向对包括反向对均正交；任何 deterministic quadratic in
\(\phi,\psi\) 与任意 onsite 和都没有这项投影。
对完整原自旋条件化后仍有统一的
\[
 \operatorname{Var}(\mathcal A_K\mid\sigma),
 \ \operatorname{Var}(\mathcal J_a^{Z,\Delta}\mid\sigma)
 \ge c\|M_a\|_{\rm HS}^2\asymp a^{-5}.
 \tag{13.7}
\]
精确有限作用量 IBP 给匹配上界；\(\operatorname{Tr}(K^2)\)
有符号，不能换成 HS 平方。D11 加 Gaussian 展开给
\(\|\mathcal Q_{\rm tf}\|_2=O(a^{-3/2})\)，所以对有界 \(Z_a\)
\[
 E\mathcal A_K^2\asymp a^{-5},\qquad
 E(\mathcal J_a^{Z_a,\Delta})^2\asymp a^{-5}.
 \tag{13.8}
\]
不应继续尝试靠二次/onsite 调整在 ordinary \(L^2\) 消去完整得分。

这没有阻断弱抵消：
\[
 E[H(\sigma)\mathcal P_M]=0,\qquad
 |E[H\mathcal P_Me^{iY_a(f)}]|
   \le C|b_a|^3a^{-4}=O(a^{5-3\Delta})\to0 .
 \tag{13.9}
\]
后一式允许 bounded \(\mathcal B=(\sigma,\zeta)\) 记录，无 (M)。
\(\mathcal P_M\) 不是 \(\phi\)-only physical counterterm；
它只在联合耦合中付掉一个已识别分析分量。
\(\mathcal J-\mathcal P_M\) 的完整弱配对仍为待证量；
不从这些信息推断有限时间 TV/KL、Gaussian law 或临界质量隙。

### 13.4 完整固定次数 Ward 逐测试消失自动沿安全有限流一致

[WF1–WF23、WF18a](ward-flow-response.md) 与
[独审](review-ward-flow-response.md) 保留原 \(\mathcal A_K\) 及
Gaussian source 因子，证明
\[
 \partial_s\chi_a(P_sf)
 =e^{q_s/2}E[\mathcal A_Ke^{iY_a(P_sf)}]
                          +\tfrac12q_s'\chi_a(P_sf).
 \tag{13.10}
\]
积分的 Gaussian 导数和端点项均显式保留、合计
\(O(b_a^2a^{-3})\)；无需改变律 \(L^q\) 或 (M)。
(M) 则给测试密度响应的一致 \(C^2\) 时间界。

对完整多项式形式
\(W_{a,n}=Z_TS_{a,n}+G_{a,n}\)，其中
\[
 S_{a,n}=\mu[T^0(\mathcal C(v))\prod\Phi_a(f_j)],
 \qquad G_{a,n}=\sum_r\mu[\Phi_a(L_v^\Delta f_r)
                                      \prod_{j\ne r}\Phi_a(f_j)],
\]
逐固定测试元组的 \(W\to0\) 自动在紧源族上一致；
这由实际连续多线性及完整 Baire 归纳推出，本步无 (M)。
Full Ward 仍留下 \(S\)，并不等于 source invariance。

对固定安全 tube 上相同的 SCT 生成元和 cutoff \(v_R\)，
\(G(v_R;\mathbf f)=G(\xi;\mathbf f)\) 准确与 \(R\) 无关。
因此以下自然限序已足够：
\[
 W_{a,n}(v_R;\mathbf f)\to0\ (R\hbox{ 固定}),\qquad
 \lim_{R\to\infty}\limsup_{a\to0}|S_{a,n}(v_R;\mathbf f)|=0.
 \tag{13.11}
\]
先固定源并按此顺序得到 \(G\to0\)，再对 scalar source 用 Baire，
即可积分沿 tube 的所有固定次数，不需新增 uniform-\(R\) 率。
最后用 (M) 阶乘矩对**端点**特征函数求和。
两项点态消失、共同非零 \(Z_T\) 及 (M) 都还未证明。

### 13.5 下一批的证据门槛

首选同一个有限非零 \(Z_T\) 的完整原态弱 Ward：
\[
 \mu[(Z_TT_a^0(\mathcal C(v))
              +i\Phi_a(L_v^\Delta f))e^{i\Phi_a(f)}]\to0.
 \tag{13.12}
\]
CW/WF 已付其准确 source、接触及有限积分。
由 (13.9)，联合辅助路线可改为估计
\(\mathcal J-\mathcal P_M\) 的相同特征配对。
这只是减去已付分析噪声，不能宣称物理应力已改进或归一化。

另需同一张量的 signed SCT connecting region。
有价值的新证据应是保持原符号的实际分区/外源抵消、可和的
单面分离壳误差，或真正增益的弱 source bound。
重复 raw \(D=O(R)\)、普通 contact 正数或有限 RN 归一化
不会支付剩余义务。

完整目标仍包括固定纯幂 \(c,\Delta\) 的存在、全部实网格
\(\mathcal S'\) law 和全部 Schwartz mixed moments、非零非 Gaussian、
scalar OS 含 clustering、smooth separated kernels、规范 \(S_2\)
及所有 finite-admissible Möbius。没有该确切模型的严格反例。
旧正文与所有并发成果保留，不重跑无新证据的旧 checker。


## 14. 第八批：完整高阶噪声与包围壳比较已付，保留有符号主项

以[第八批报告](../output/batch-08.md)、
[来源账本](../input/batch08-source.json)和
[综合范围审查](../msg/review-batch08-scope.md)为当前接续。
§13 保留历史状态；其中“只支付一个 Gaussian 投影”与“包围壳不能套分离相位”
已由本节明确扩展。完整题面及共同非零 Ward 幅度仍未证明。

### 14.1 完整条件 Gaussian degree ≥2 已有消失的弱测试

在原精确 lift 中固定 \(\lambda>6\beta_c\)，条件于全部原自旋：
\[
 \mathcal J=Z_a\mathcal Q_{\rm tf}-\mathcal A_K
 =\mathcal J_0(\sigma)+\ell_J(\sigma)^T\xi+\mathcal R_{\ge2}.
 \tag{14.1}
\]
[CG1–CG27](conditional-gaussian-ward.md)及其
[全文独审](review-conditional-gaussian-ward.md)给
\[
 \left|e^{q_a(f)/2}E[H_a\mathcal R_{\ge2}e^{iY_a(f)}]\right|
 \le C b_a^2a^{-4}=O(a^{2-2\Delta})\to0,
 \tag{14.2}
\]
\[
 e^{q_a/2}E[H_a\mathcal J e^{iY_a(f)}]
 =\mu[H_a\{\mathcal J_0+i b_a\mathcal J_1(f)\}e^{i\Phi_a(f)}]
                                     +O(b_a^2a^{-4}).
 \tag{14.3}
\]
这里 \(H_a\) 可为任意原自旋记录且 \(|H_a|\le1\)，\(v\) 固定紧支光滑、\(f\) Schwartz，
\(Z_a\) 一致有界、实且确定。特征式无 (M)，所有实网格成立。
全部固定 Gaussian normal products 的同阶结论显式保留 (M)。

[GC1–GC26](gaussian-cylinder-response.md)及其
[独审](review-gaussian-cylinder-response.md)将 (14.2) 扩为任意固定
\(C_b^2\) 柱函数；两条真实源腿直接收缩到完整实际 Hessian，
不用总源方差乘普通得分范数。对每个固定非零 \(v\)，同一完整余项仍有
\[
 c_va^{-5}\le E_\xi[\mathcal R_{\ge2}^2\mid\sigma]\le C_va^{-5}
 \quad\text{统一于 }\sigma.
 \tag{14.4}
\]
此强涨落不阻断 (14.2)。一般柱函数必须保留
\(\mathcal J_0\mathsf P_QF+b_a\sum\mathcal J_1(f_p)\mathsf P_QF_p\)
中的准确 Gaussian 热平滑；小 \(Q\) 不能乘未控原始系数后直接删除。

下一项辅助路线的真正对象现在是 (14.3) 的**完整零阶加一阶**原自旋配对。
投影不是 \(\phi\)-only 物理反项；第一 Gaussian 项不能扔掉，
\(\lambda\) 不随网格取极限。GC/CG 不证明物理场 Gaussian 或 Ward 消失。

### 14.2 局部原自旋得分、三阶源误差与正过程

[SS1–SS38、SS32a–b](spin-score-response.md)及其
[全文独审](review-spin-score-response.md)对
\(A_0=E_\xi[\mathcal A_K\mid\sigma]=\sum_xa_x\)给实际半径二因式
\[
 a_x=q_x(\sigma_x-t_x),\quad t_x=\tanh h_x,\quad
 h_x=\beta_c\sum_{y\sim x}\sigma_y,\quad
 q_x=\eta_\lambda(h_x)u_x+
           d_x\{\eta_\lambda'(h_x)-\eta_\lambda(h_x)t_x\},
 \tag{14.5}
\]
其中 \(u_x=\sum_{z\ne x}(KB)_{xz}\sigma_z\)、\(d_x=(KB)_{xx}\)，
\(q_x\) 不含 \(\sigma_x\)。
\(\eta_\lambda>0\) 是精确一站 Gaussian 通道系数，不是应力幅度。
原 DLR 给 \(E[a_x\mid\sigma_{\ne x}]=0\) 和
\[
 \mu[A_0G]=\tfrac12\sum_x\mu[a_x(G-G^x)].
\]
充分小的 \(a\) 使 \(\sup_x|b_af(ax)|<\pi/2\) 时，完整未删点特征相位还满足
\[
 \mu[A_0e^{i\Phi_a(f)}]
 =i\sum_x\tan(b_af(ax))\mu[\sigma_xa_xe^{i\Phi_a(f)}],
 \tag{14.6}
\]
故其一阶误差 \(O(|b_a|^3a^{-4})=O(a^{5-3\Delta})\to0\)。
一般 \(H\) 必须保留 SS23 的 \(H-H^x\) 项，不能沿用 CG 的任意记录许可。
原 score 的格点图距离大于二协方差准确为零；它不是物理 stress 的协方差。

非负速率
\[
 c_x=\tfrac12(|q_x|-\sigma_xq_x)(1-\sigma_xt_x)
\]
在有限活动集定义真实原自旋过程，满足
\[
 \mathscr L_\mu^*1=A_0,\quad
 E\sup_{s\le T}|\mathcal M_s(f)|^2\le CTb_a^2a^{-4}\to0.
 \tag{14.7}
\]
任意初态、固定时间、无 (M)；可预测二次变差的速率积分逐路径有确定上界，
没有对实际随机跳跃平方和断言同一确定上界。
一般 \(C_b^2\) 柱函数的链式余项也逐配置为 \(O(b_a^2a^{-4})\)。
因此鞅噪声及二阶 Leibniz/chain-rule 缺陷已付。

但完整漂移
\[
 \mathscr L\Phi_a(f)
 =b_a\sum_x f(ax)\sigma_xa_x
   -b_a\sum_x f(ax)|q_x|(\sigma_x-t_x)
 \tag{14.8}
\]
未证明实现 \(L_v^\Delta\) 或任意有限共形作用。
该过程只匹配 \(A_0\) 的初始密度切向量，不是完整辅助 \(\mathcal A_K\)，
正时间法则未必有原 DLR，负 \(K\) 给另一个正过程而非逆群。
SS35–SS37 的零/一阶接触重组恢复的是既有 CW 输运，
不能循环地用来证明尚未付的 \(Z_T\) 应力匹配。

### 14.3 完整 SCT 包围壳与线性奇场的等价义务

[SH1–SH24](conformal-shell-phase.md)及其
[独审](review-conformal-shell-phase.md)把 \(v_R=\chi(|z|/R)K_p(z)\)
的实际无迹应变 \(F_R^a\) 分成六个光滑坐标帽。
分割的是原系数而不是先分割 \(v_R\) 再微分；
各帽对角仍每点 trace 零，真实 plaquette centers 不动。
每帽有
\[
 \mathscr D(F_R^{a,\alpha})\le C|p|^2a^{-1}R^3.
\]
各自坐标 OS 中分别支付全部端点和 predictor collar 的严格间隙后求和，
原场与奇场比较为
\[
 \begin{split}
 &\left|\mu[T_a^0(\mathcal C(v_R))H_ae^{i\Phi_a(f)}]
 -\nu[(\Pi T_a^0(F_R^a))H_ae^{i\Xi_a(f)}]\right|\\
 &\hspace{12mm}\le C|p|\{|b_a|a^{-2}R^{3/2}+\sqrt{aR}\}.
 \end{split}
 \tag{14.9}
\]
全部探针和记录必须位于同一个固定紧球 \(B_{r_0}\)，
\(R\ge R_0(r_0)\)、\(a\) 充分小；
\(H_a\) 在显示的投影式中为奇子格可测记录且 \(|H_a|\le1\)。
特征式无 (M)；固定乘积保留 (M)。\(\Psi\to\Xi\) 同样已付。
一般 Schwartz 跨壳尾部和壳侧记录不在此结论内。

(14.9) 对每个固定 \(R\) 趋零，所以 WF18a 的自然限序
\[
 \lim_{R\to\infty}\limsup_{a\to0}
 |\mu[T_a^0(\mathcal C(v_R))\mathcal P(\Phi_a)]|=0
 \tag{14.10}
\]
等价于实际 \(\Pi T_a^0(F_R^a),\Xi_a\) 的同一条件。
**两边主项都未证明消失。**
\(R(a)=a^{-\gamma}\)、\(0<\gamma<2(1-\Delta)/3\) 只支付已证比较误差，
不许可交换未知 full Ward/shell 的极限。
原 scalar trace error 另由确定性 \(O(|p|a)\) 支付；没有 scalar OS 推广。

### 14.4 后续投入的证据门槛

继续优先研究一个有限非零 \(Z_T\) 的完整原态有符号 Ward：
\[
 \mu[\{Z_TT_a^0(\mathcal C(v))
      +i\Phi_a(L_v^\Delta f)\}e^{i\Phi_a(f)}]\to0.
 \tag{14.11}
\]
高阶辅助噪声、六帽相位比较和源接触重组已经支付，不应无新证据地重复它们。
值得新增的证据是：真正的有符号应力—源匹配；
(14.10) 转到线性奇场之后的主项抵消；
或 (14.8) 在正确改变律下的几何漂移估计。
普通接触、正通道系数、正速率或 RN 归一化都不足以给 \(Z_T\ne0\)。

(M)、固定一次纯幂 \(c,\Delta\)、全实网格 \(\mathcal S'\) law 与全部
Schwartz mixed moments、非零非 Gaussian、scalar OS 含 clustering、
光滑分离核、规范 \(S_2\) 与全部 finite-admissible Möbius 仍是完整题面的义务。
没有构造针对该确切临界模型的严格反例。旧稿、失败和并发结果全部保留。




## 15. 第九批：缩减到角向融合，保留同一 Ward 与 SCT 主义务

最新接续为[第九批报告](../output/batch-09.md)、
[来源账本](../input/batch09-source.json)和
[综合范围审查](../msg/review-batch09-scope.md)。§14 保留其固定辅助参数历史。
本节允许重新选择精确 lift 的参数，但原自旋态、物理 \(c,\Delta\) 和
实际 \(Q^0\) 不变。完整原题和共同非零 Ward 幅度仍未证明。

### 15.1 同 mesh 平移盒与两外腿融合

[WM1–WM31](ward-matching-response.md)及其
[全文非作者审查](review-ward-matching-response.md)只使用原态二点非负性、
整数平移和一个固定正 bump 的二矩预算。对单位平台 bump \(\rho\) 的
预算记为 \(\mathfrak M\)；从任意 M0 bump 传递时，始终限制在原
\(\mathcal A\) 的充分小部分 \(\mathcal A_1\)，不覆盖可能漏掉 bump 的粗网格。
两平移盒的 covariance 与位移计数给
\[
 \sup_w\sum_{|u-w|_\infty\le\lfloor1/a\rfloor}G(u)
 \le\mathfrak M a^3/b_a^2,\qquad
 \|F_{a,f}\|_{C_b^k}\le C_{k,f}\mathfrak M a^3/|b_a|.
 \tag{15.1}
\]
\(F_{a,f}(z)=b_a\sum_uG(u)f(z-au)\) 是源卷积的连续插值，导数不作用于
微观自旋。无 MMS、额外 mesh、点态幂律或连续旋转前提。

对同一个实际顶点／plaquette 中心的无迹 raw 张量和共同紧支有界系数，
\[
 \mu[T_a^0(E^a)\Phi_a(f)\Phi_a(g)]
 =\langle E^a,\mathfrak C_a(f,g)\rangle_a
           +O(\mathfrak M^2a^5/b_a^2).
 \tag{15.2}
\]
\(\mathfrak C_a\) 为 WM16 的**原自旋连通四点角差矩阵**。实际中点精确
消掉全部 Wick 跨腿项的零阶、一阶项，目标幂下误差为 \(a^{2\Delta-1}\)。
M0 本身、有效 \(c,\Delta\) 和此矩阵的极限都未证明。

若另有规范两点矩极限及同一个有限非零两外腿 Ward 幅度，WM25 中
一个局部平移源测试给严格 \(\mathcal B_v(f,g)<0\)，迫使
\[
 \langle\mathcal C(v),\mathfrak C_a(f,g)\rangle_a
              \longrightarrow-\mathcal B_v(f,g)/Z_T\ne0,
 \qquad
 a^3\sum_K|a^{-2\Delta}\mathfrak C_a|\ge c_0a^{3-2\Delta}.
 \tag{15.3}
\]
探针与应变有固定间隙；这不是接触正数。该结论严格条件化，不构造 \(Z_T\)。

WM31 允许减去任意共同中心的径向 scalar \(S_a(z,|h|)\)，不要求其大小、
径向正则性或 \(h=0\) 值。对角三个正半距相等、每个 plaquette 的两个
正半距相等，故它精确消掉。若剩余角向项满足一致
\(|V_a(z,h)-V_a(z,0)|\le C|h|^\gamma\)、\(\gamma>3-2\Delta\)，则 raw
响应趋零，不能承担 (15.3)。偶 \(C^2\) 或偶 \(C^{1,\alpha}\)、
\(\alpha>2-2\Delta\) 是这样的过强闭合。分离点光滑不提供该融合正则性。
非零微观融合也不自动给固定 Schwartz 极限非 Gaussian；极限交换仍须证明。

### 15.2 固定阶 SCT 只剩同块融合的有限有符号和

[SC1–SC31](shell-cancellation-response.md)及其
[全文非作者审查](review-shell-cancellation-response.md)证明，每个固定奇数
外腿集 \(I\) 的一局部 spin cumulant 有
\(\|\tau_{a,I}\|_{C_b^m}\le C a^3/|b_a|\)。采用已审 WM 同 mesh 引理后，
核心不需 MMS；原独立 MMS 证明仍保留。全部剩余固定外腿矩由 M0 传递支付。

准确分区给
\[
 \mu[T_a^0(E)\prod_{i=1}^n\Phi_a(f_i)]
 =\sum_{\substack{K\subset[n]\\|K|\ge2\ {\rm even}}}
 C_{a,K}(E)\,\mu\prod_{i\notin K}\Phi_a(f_i)
 +O_{n,\mathbf f,M0}(a^8b_a^{-2}\|E\|_{1,a}).
 \tag{15.4}
\]
\(C_{a,K}\) 含两颗应力自旋在同一累积量块；所有两颗 spin 分属不同块的
贡献已经支付。四外腿保留 fused 六变量项加六个 fused 四变量项乘真实两点矩。
没有把剩余场矩 Gaussian 化，没有估计同块主项。

对原／corrected SCT 壳 \(E_R\)，在 \(R\ge1\)、\(a\le R/100\) 下误差为
\[
 C|p|a^{2\Delta-1}R^4.
 \tag{15.5}
\]
它允许 Schwartz 源，沿原 M0 mesh 集合成立。另有全充分小实 mesh 的 M0、
固定纯幂和旧 MMS 点态推论时，紧支中心源才有改善
\(C|p|a^{2\Delta-1}R^{4-4\Delta}\)。没有从稀疏 mesh 推出全半径点态界。

每个固定 \(R\) 的已付误差趋零，故 (14.10) 可等价地估计 (15.4) 中
同块有限和的 \(\lim_{R\to\infty}\limsup_{a\to0}\)。无需每项单独收敛，
但该和的消失仍未证明。两个增长的 \(R\) 预算不支付外极限；次数常数
未统一，不许可直接求和未知 raw stress 的特征级数。

在 \(2c/a\in\mathbb Z^3\) 的原晶格合法中心，SC30 还给无 M0 的精确
反演奇性及
\[
 \mu[S_{a,R,c,p}A]=\tfrac12\mu[S_{a,R,c,p}(A-A\circ I_c)].
 \tag{15.6}
\]
只有反演偶的 \(A\) 自动为零。两 spin 的自身中点依赖这一对，不能改成
一般源共有中心；同一 retained 子格还要求 \(\sum_i2c_i/a\) 为偶。
corrected SCT 常数项和真正 plaquette 中心均已核对。

### 15.3 变化辅助参数可去热，但完整源项留下

[AP1–AP29](auxiliary-parameter-response.md)及其
[全文非作者审查](review-auxiliary-parameter-response.md)重新证明参数一致界。
设 \(\lambda_*\!>6\beta\)、\(\lambda_*\ge1\)、\(\epsilon_\lambda=\sqrt{\lambda/(2\pi)}e^{-\lambda/2}\)，
则
\[
 \eta_\lambda(h)=\frac{e^{-\lambda/2}\cosh h}{\sqrt{2\pi\lambda}}
 \int\operatorname{sech}x\,e^{-(x-h)^2/(2\lambda)}dx,
 \qquad
 \sup_\sigma E_\xi|\mathcal N_\lambda|\le C\epsilon_\lambda a^{-4}.
 \tag{15.7}
\]
相关 Gaussian 乘积用准确回归处理。完整 score 中的线性 Gaussian 与中心化
二次项没有删掉；旧固定参数 variance 下界不被假定沿 \(\lambda(a)\) 一致。

取 \(\lambda(a)=\lambda_*+a^{-2}\)，给定目标形式 \(b_a=c a^{3-\Delta}\)，
固定紧支光滑 \(v\)、有限组实 Schwartz 源、实确定性一致有界 \(Z_a\)，
任意原自旋 \(|H_a|\le1\) 与 \(F\in C_b^2\)，
\[
 \begin{split}
 E_{\lambda(a)}[H_a\mathcal J_aF(\boldsymbol Y_a)]
 =\mu\left[H_a\left\{
 Z_aT_a^0(\mathcal C(v))F(\boldsymbol\Phi_a)
 +\sum_p\Phi_a(L_v^\Delta f_p)F_p(\boldsymbol\Phi_a)
 \right\}\right]+o(1).
 \end{split}
 \tag{15.8}
\]
误差 \(O(\sqrt a+a^{2-2\Delta})\) 加超多项式小项，无 (M)，所有充分小实 mesh。
与 §14 固定参数不同，此处逐项支付 raw 系数乘热误差，所以物理右侧无
\(\mathsf P_Q\)。\(C_b^2\) 不暗含第三导数。
对数 \(\lambda_*+\gamma\log(1/a)\)、\(\gamma>8\)，只已证明支付特征去卷积
与下面的冻结，不支付显示的一般去热预算。

这两种选择都给最小 SS 过程任意初始律的完整路径冻结：
\[
 \Pr(\exists\hbox{ spin flip in }[0,T])
 \le CT\epsilon_{\lambda(a)}a^{-4}\to0.
 \tag{15.9}
\]
该概率给与初态常数路径的 TV 上界。投影 \(A_0\) 可消失，第一 Gaussian
源收缩却继续给完整 \(L_v^\Delta\)。不得把 (15.9) 当成 (15.8) 右侧消失、
共同非零 \(Z_T\) 或一个有限共形流。物理 spin law、\(Q^0\) 与归一化均未改变。

### 15.4 纯可逆场路径已付，改变后律有准确新条件

[SD1–SD37](spin-drift-response.md)及其
[全文非作者审查](review-spin-drift-response.md)固定辅助参数，分类所有逐点
同 score 正率 \(c_x^{(k)}=(1-\sigma_xt_x)(k_x-\sigma_xq_x)/2\)，
\(k_x^x=k_x\ge|q_x|\)。仅指定总散度时不声称该分类。

对单独可逆补偿、共同有限活动集与 halo、确定性可测时间率，从原 \(\mu\)
出发，正反向鞅在确定／有理时刻抵消，再由 cadlag 取最大值，得到
\[
 E_\mu\sup_{s\le T}|\Phi_a(f;X_s)-\Phi_a(f;X_0)|^2
 \le40b_a^2\int_0^T\sum_x\|k_{a,s,x}\|_\infty f(ax)^2ds.
 \tag{15.10}
\]
总率预算 \(Ca^{-4}\) 时为 \(O(Ta^{2-2\Delta})\)，无 (M) 或谱隙。
该平稳性不能插入完整非可逆过程或任意改变律后重复使用。

在同一个 \(\sup_{0\le s\le T}\sum_x\|k_{a,s,x}\|_\infty\le Ca^{-4}\)
预算下，对每个固定 \(T\)，改变律的充分条件是
\[
 \mathcal I_k(\nu\mid\mu)=\sum_xE_\nu[k_x
 (E_\nu[\sigma_x\mid\sigma_{\ne x}]-t_x)^2],\qquad
 b_a^2a^{-4}\int_0^T\mathcal I_{k_s}(\nu_{a,s}\mid\mu)ds\to0.
 \tag{15.11}
\]
它足以支付可逆算子对固定有界一阶光滑柱函数的时间积分弱贡献，且与
\(\mathcal D_k(\sqrt{d\nu/d\mu})\) 有显示的双边常数。它未被真实完整过程
满足的证明所支付，也不直接给随机漂移或任意路径记录估计。

固定非零 \(v\)、固定 \(\lambda\) 的最小完整过程还满足
\[
 H(\mathbf P^c_{[0,T]}\mid\mathbf P^r_{[0,T]})
 \ge c_va^{-3}(1-e^{-C_vT/a}).
 \tag{15.12}
\]
在 \(T=\theta a\) 已有 \(ca^{-3}\)。这阻断小微观路径 KL 迁移，不证明
归一化场路径不同，不反驳 (15.11)，也不把固定参数常数用于 (15.9)。

### 15.5 下一批的具体证据门槛

优先把 WM16 的角向原连通四点核接到实际 current／键响应表示，证明
(15.3) 所需的同一幅度匹配。径向共项已经可准确删去；剩余应获得实际
\(a^{-3}\mathfrak C_a\) 的弱收缩控制，不能假设会令主项消失的过强偶 Taylor 界。
随后对 SCT 估计 (15.4) 的同块有限有符号和，保持先 mesh 后半径的限序。

只有能在真实改变律下推进 (15.11) 或 signed 几何漂移时，才扩大正过程
支线投入。无新证据时不重做高阶 Gaussian 删除、不同块 Taylor 取消、
六帽比较、初始 score、正率构造或已经记录失败的微观小 KL。

固定纯幂、全部实网格 law 和全部 Schwartz 混合矩、非零非 Gaussian、完整
scalar OS 含 clustering、分离点光滑核、规范二点幂及全部 finite-admissible
Möbius/SCT 仍须在同一原模型上联合建立。没有该模型的严格反例。
旧证明、失败、其他 unit 和并发未提交成果全部保留。

## 16. 第十批接续：有源外部偏置与全场删键稳定性

本节接续[第十批报告](../output/batch-10.md)、
[来源账本](../input/batch10-source.json)及
[综合范围审查](../msg/review-batch10-scope.md)。旧 §15 全文保留。
本批五份主稿均经完整非作者审查并由作者读回。
完整原题、有效固定纯幂、M0、共同非零 Ward 幅度和 signed SCT
消失仍未证明；没有得到原模型的严格反例。

### 16.1 实际 NN 响应已准确实现，但幅度未匹配

[BW1–BW30](bond-ward-response.md)保留原 \(Q^0\)、实际中心、
raw 无 \(a^3\) 的 tensor 配对。对角用两条实际键的反向耦合变化，
shear 用一个实际 plaquette 四键的两参数变化：
\[
 \operatorname{Cov}_\mu(Q^0_{ii},F)
       =\frac\beta4\partial_s^2\mu_{i,s}(F)|_0,\qquad
 \mu[Q^0_{ij}F]=\frac\beta4\partial_s\partial_t\mu_{ij,s,t}(F)|_0 .
\tag{16.1}
\]
相应固定小参数的有限差分也已准确给出，含配分函数因子与
不退化的有限能量界。每项使用自己的局部改变律，不合并成一个
同时稠密改变的耦合场。一般单边共享顶点的导数保留 BW9 的
均值乘一阶导数项；不能把 composite bond cumulant 换成原四点 \(u_4\)。

[AS1–AS33](annealed-stress-response.md)进一步给有限应力倾斜
\[
             d\mu_s=\frac{e^{sT_a^0(E)}}{\mu e^{sT_a^0(E)}}\,d\mu
\tag{16.2}
\]
的精确正退火 NN 表示。块内有限二值噪声反演对
\(|s|\max_b|w_b|\le(\tanh(\beta/16))^2/8\) 保持正性；
物理边最多八个副本，所有实现下 \(J_e\in[\beta/2,3\beta/2]\)。
无需 M0。噪声归一化后含其配分函数倾斜，不是固定先验的
quenched 混合；各样本不被断言临界。

初始联合 score 投影到原 spin 正好给 \(T_a^0(E)\)。
额外条件方差至少 \(c\sum_bw_b^2\)，但创新与全部 spin 观测正交，
不能据此推导物理 Ward 的非零或消失。SCT 的有限参数区间随
\(\max|w|=O(|p|R)\) 缩小；(16.2) 也不是有限坐标共形流。
旧乘积一次近似与重复小步拥塞的失败保留在 AS。

### 16.2 同源 current：共同占据角差与联合删除

[CF1–CF30](current-fusion-response.md)对真实两边路径
\(\gamma=(r,h,s)\) 和外部 parity 源 \(B=\{y,z\}_{\rm parity}\)
使用同一 \((\varnothing,B)\) current 律。有限图上
\[
 -\frac12u_4(r,s,y,z)
  =\frac{G(y,z)}{\beta^2}
       \{\mathbb E[n_en_fH_{\rm anchor}]-\Pr(D_\gamma)\}.
\tag{16.3}
\]
所有端点重复标签按 parity 处理。对角方向保留共同顶点；
shear 的两路径保留共同边与 anchor，以及原物理 plaquette 中点。
非零 \(D_\gamma\) 必须两边总 current 数都恰为 1，且均来自
first current。occupation 角差仍是主项；CF 的实际正概率 sector
证明不能只留下联合删除概率。

无限体积极限只对经 spin 恒等式识别的完整括号取，不假设其中
两个非局部 current 项各自收敛。外源正分母在固定源位置由有限
高温路径下界保证；这不是关于移动远源的一致连接率。

### 16.3 完整 parity 应力把方向性放到外部 attachment

对同一个有源高温 parity 图律，完整 shear 的有界变量为
\[
 \mathcal P_{ij}(\eta)=\frac\beta4(\coth\beta-\tanh\beta)^2
  \left(1_{\partial\eta_\square=\{1,2\}}
                -1_{\partial\eta_\square=\{0,3\}}\right).
\tag{16.4}
\]
对角的有界式见 CF17，完整 tensor 期望见 CF18，带准确的 \(G_B\)
因子；不是将 (16.3) 中连接事件直接条件投影掉。
给定外部 parity 与物理源时
\[
 \partial\eta_\square
     =(B\cap V_\square)\triangle
                 (\partial\eta_{\rm out}\cap V_\square).
\tag{16.5}
\]
内部整圈翻转不改变 (16.4)。所以只证明局部 cycle 混合或占据数
松弛不会支付符号偏置；角向信息在外部有源 attachment 中。
下一估计要保持 (16.4) 的方向差，避免逐项绝对值的体积损失。

单 plaquette 删除还有精确逐配置式：
\[
 D=\sigma_1\sigma_2-\sigma_0\sigma_3,\quad
 H_\square=(\sigma_0+\sigma_3)(\sigma_1+\sigma_2),\quad
 De^{tH_\square}=D .
\tag{16.6}
\]
四条等耦合边删除／恢复时，任意 \(DF\) 插入只变配分函数比。
对角则需 \(D_{ij},R_{ij}=D_{ij}H_{ij}/2\) 两维混合，
\(D_{ij}H_{ij}^2=4D_{ij}\)；不能声称全 tensor 共用一个局部 scalar。

精确外腿碰撞于应力两端点的完整部分已支付：
\[
 |\langle E,\mathfrak C_a^{\rm end}\rangle_a|
       \le C(\mathfrak M a^2+b_a^2a^{-1})=O(a^2).
\tag{16.7}
\]
包括双重端点的回补，原同 mesh M0 与题定纯幂限制保留。
一般 \(y=z\)、邻近但不同位置及剩余同块核仍留下。

### 16.4 新的全场删键定理及其准确可用条件

[DS1–DS35](deletion-stability-response.md)使用原 WM2 平台 bump
二矩 \(\mathfrak M\)。任意 bump 的转移仅限充分小原 mesh；
不增加缩放 mesh。每个 mesh 的确定性耦合改变有限支撑且
\[
          0\le K_{a,e}\le\beta,\qquad
          D_a=\sum_e(\beta-K_{a,e})<\infty .
\tag{16.8}
\]
真删键 \(K_e=0\) 可用。改变后态是相应有限密度扰动的自由 Ising。
向下二点函数受原态支配，一般正比较中只剩向上剂量的指数因子；
全向下时为 1。因而
\[
 |\mu_{K_a}[\Phi_a(f)\Phi_a(g)]-\mu[\Phi_a(f)\Phi_a(g)]|
 \le2D_a\mathfrak M^2a^6b_a^{-2}\mathcal W(|f|)\mathcal W(|g|).
\tag{16.9}
\]
不要求删图 translation invariant 或最小耦合正下界。

有限 FK 嵌套簇采用包络权重比例的 anchor 着色。任意实 Hilbert
细簇向量 \(v_i\)、\(w_i\ge\|v_i\|\) 的平方耦合成本至多
\((\sum_iw_i)^2-\sum_iw_i^2\)，是准确 coefficient-one 方差亏损。
这保持两个 Ising 着色边缘律。固定 \(m_0>3\)，取加权二阶
Sobolev 完备化 \(H\) 与
\(\rho_H(z)=C(1+|z|^2)^{-m_0/2}\ge\|\delta_z\|_{H^*}\)。
固定 mesh 的整个 spin 场在 \(H^*\) 绝对一致收敛，故得到
\[
 W_2(\operatorname{Law}_{K_a}\Phi_a,\operatorname{Law}_\mu\Phi_a;H^*)
 \le\sqrt2\mathfrak M\mathcal W(\rho_H)
                          \sqrt{D_a}\,a^3/|b_a|.
\tag{16.10}
\]
同一个 \(H^*\) 用于全部 mesh，且连续注入强 \(\mathcal S'\)。
没有用非 Schwartz 包络测试任意分布；它只在原 spin 求和中出现。
没有假定无限 FK 簇定理；固定 mesh 的配置紧性及一致尾部完成极限。
Hilbert 二矩不被冒充为强紧性，另用 Hermite 紧嵌入证明后者。

所有固定 Schwartz 混合矩之差有
\(C_{n,\mathbf f,\mathfrak M}\sqrt{D_a}a^3/|b_a|\) 界。
当 \(D_a a^6/b_a^2\to0\)，两族在共同 mesh 子序列的 law 与固定
混合矩极限相同；不建立原族跨序列的唯一极限。
题定纯幂时 \(D_a=o(a^{-2\Delta})\) 足够。
实际删除 \(N_a=O(a^{-1})\) 条边给全场与固定矩误差
\(O(a^{\Delta-1/2})\)，二腿误差 \(O(a^{2\Delta-1})\)；
“曲线”应用先数其真实边。面积或体积剂量未被支付。

**接到 current 前必须分开两道尚未关闭的接口。**

1. 只有确定性删图和有限／可数外生混合可直接使用 DS。
   current 选出的边集给定后，source、occupation、停止历史、
   boundary attachment 及配分函数偏置可能仍在。必须先识别准确
   条件律，不能径直认作自由 \(\mu_K\)。
2. 即使删图已确定，plain 场 law 的 \(H^*\) 小距离不支付
   \(\nu_0[D\Phi_a(f)\Phi_a(g)]\) 的微观记录 \(D\)、对角
   companion \(R\) 或 raw tensor 求和。必须另证保留插入的弱响应。

因此 (16.10) 不是 (16.4) 已消失的证明，更没有建立共同 \(Z_T\)。

### 16.5 SCT 的源中心奇矩：核只剩相对位移

[SR1–SR34](sct-center-response.md)将两外腿自己的晶格反演准确
搬到任意共同壳中心 \(c\)。源为 \(ay,a(y+r)\)，
\(d=a(y+r/2)-c\)。原及 corrected SCT 应变 \(F_R^a\) 均为奇；
实际顶点及 plaquette coset 的两源 response 核均对自身中点为偶。
完整、connected、Wick 三类核分别有精确式
\[
      P_dF_R^a(w)=\tfrac12(F_R^a(w+d)-F_R^a(w-d)).
\tag{16.11}
\]
任意共同 \(c\) 可用，没有把它误作所有源共同的合法格点反演中心。
未知 \(\mathcal L_{a,r}\) 仅依赖 \(r\) 及真实中心 coset。
令 \(M_\alpha(r)=b_a^2\sum_y
[a(y+r/2)-c]^\alpha f(ay)g(a(y+r))\)，则任意固定 \(N\)
的准确有限展开为
\[
 \sum_{\substack{1\le|\alpha|\le2N-1\\|\alpha|\ {\rm odd}}}
 \frac1{\alpha!}\sum_r M_\alpha(r)
                      \mathcal L_{a,r}(\partial^\alpha F_R^a)
                   +\mathcal E_{N,a,R}.
\tag{16.12}
\]
保留完整积分余项。源在 \(B(c,r_0)\)、\(R\ge4r_0\) 时，
系数 raw \(\ell^1\) 预算 \(C|p|r_0a^{-3}R^3\)，
余项 \(C_N|p|r_0^{2N+1}a^{-3}R^{3-2N}\)。
这不是未知 response 核预算。普通二矩还给逐源对 corrected
差 \(C|p||d|\sqrt aR^{-1/2}\)，不能未付源对数便求和，也不能
用于单独 connected 核。

SR 的偶 profile seminorm \(\mathcal V^C_{a,R}\) 尚未证明受控。
若额外证 \(\limsup_{a\to0}\mathcal V^C_{a,R}\le CR^\kappa\)，
则 \(2N>\kappa\) 支付外半径余项；\(\kappa<2\) 才可只留一阶核。
该假设不来自 M0；始终先原 mesh 趋零，再 \(R\to\infty\)。
该 criterion 用于上述紧支源；一般 Schwartz 源还需一致加权
seminorm 或跨壳尾部预算。固定 mesh 的绝对收敛不自动支付内层
\(\limsup_{a\to0}\) 后的统一截尾。
一阶 vector profile 除 dilation/rotation 还有
\(((d\cdot\nabla)\chi_R)K_p\)；真实系数 witness 表明该 annular 项
不能代数删除。一般多外腿仍保留旧 SC 的同块高变量项。

### 16.6 下一批证据门槛

首要任务：对真实有限 NN current 的 exterior-parity 源附着写出
准确条件律，并保留方向符号。若探索有稀疏删边代价，证明其边数
与条件自由态结构后才调用 (16.10)；带微观插入另列一个必要估计。
局部 cycle 混合、非源删图稳定性和大 score 方差均不替代此任务。

并行考虑 SR 的一阶源中心核及额外 annular 项能否由完整原态
response 预算控制，而不是只改善系数的 \(R\) 次数。
同一个有限非零 \(Z_T\) 的完整 Ward 和 §14.10 的 signed SCT
自然限序仍是直接目标。无新证据时不重复已经支付的 Gaussian、
不同累积量块、端点碰撞或有限正表示，也不重复已记录失败的迁移。

所有原题联合量词维持不变：固定 \(c,\Delta\)、全实 mesh 的
\(\mathcal S'\) law 与全部实 Schwartz 混合矩、非零非 Gaussian、
完整 scalar OS 含 clustering、分离点光滑核、规范两点幂、
全部 finite-admissible Möbius/SCT。其他 unit 地位平等且只读；
未证明前提不在跨稿或跨 unit 采用时升级。

## 17. 第十一批接续：准确源历史、局部记录与完整物理源和

本节追加于 2026-10-09，不覆盖既有失败记录。完整报告为
[batch-11](../output/batch-11.md)，实际来源与读范围见
[batch11-source](../input/batch11-source.json)，整批量词审查见
[review-batch11-scope](../msg/review-batch11-scope.md)。
完整题面的所有联合量词仍开放，没有原模型的严格反例。

### 17.1 源配对后的自由律已经识别，但记录与尾部必须保留

[EX1–EX28](source-exterior-response.md) 给实际有限 NN 图的确定性
parity 查询规则。全部源配对后，已查询边集 \(K_h\) 含所有零
parity 查询；奇边集 \(k_h\) 满足 \(\partial k_h=B\)，且
\(|K_h|\le6|k_h|\)。完整历史是准确 cylinder，剩余 parity
正好服从删除全部 \(K_h\) 后的 vacuum HT 律：
\[
 \pi_B^\Lambda(h)=
 \frac{(\tanh\beta)^{|k_h|}
         Z_\varnothing(E_\Lambda\setminus K_h)}
      {Z_B(E_\Lambda)}.
\tag{17.1}
\]
未完成时残余源是 \(B\triangle\partial k_h\)，不能提前置空。
零 parity 的整数 current 可以非零。

对未查边用原 bond spin，对已查边用记录对应的
\(\tanh\beta\) 或 \(\coth\beta\)，得到准确 \(T_{a,h}\)：
\[
 \mu_\Lambda[\sigma_BT_a^0(E)]
 =G_{B,\Lambda}\mathbb E_h\mu_{\Lambda\setminus K_h}T_{a,h}(E).
\tag{17.2}
\]
真实中心、off-diagonal 因子二和无迹条件不变。
原 \(T_a^0\) 与记录版之差只在触及查询边的分量邻域出现，
每条边的加权邻域数至多十四。后加源必须使用预先固定的边多项式，
或重新建立有源实验；不能看到历史后任意改换路径。

无限体积按固定网格、固定历史取局部 RN 极限。截断于 \(N\) 次
查询后，未完成质量 \(q_{B,N}\) 留下
\(C_\beta\mathcal A(E)q_{B,N}\)，
\(\mathcal A(E)=O(a^{-3})\)。有限体积严格终止不证明无穷体积
几乎必然终止，更不证明缩放所需的完成速度或平均查询长度。

下一实际估计应保留
\[
 G_B\mathbb E_h\mu_{K_h}(T_{a,h}-T_a^0)
 \quad\hbox{和}\quad
 G_B\mathbb E_h\mu_{K_h}T_a^0
\tag{17.3}
\]
的符号。绝对 hitting 上界只是目前可用的基线。
按有源二点权重再平均两源是合法线性操作；它不删除微观记录。

### 17.2 微观自旋记录的两个已付接口

[MI1–MI37](microscopic-insertion-response.md) 用真实 pinning 和
有限单调热浴，证明任何有限记录 \(S\)、任意非负局部重权或硬条件，
在任意有限向下自由态 \(0\le K\le\beta\) 中满足
\[
 W_1(\operatorname{Law}_{r\mu_K}\Phi_a,
                    \operatorname{Law}_{\mu_K}\Phi_a;H^*)
 \le2|S|\mathfrak M\mathcal W(\rho_H)q_a,\qquad q_a=a^3/|b_a|.
\tag{17.4}
\]
可以保留同一个记录坐标来耦合 joint law 和实际边缘的乘积。
最终界没有模式概率倒数；固定网格的条件态极限另用有限能量保证。

固定支持大小的偶记录有更强中心化界：
\[
 \left|\operatorname{Cov}_{\mu_K}
   \left(h,\prod_{j=1}^n\Phi_a(f_j)\right)\right|
 \le C_{|S|,n}\|h\|_\infty
       \mathfrak M^{(n+2)/2}q_a^2\prod_j\mathcal W(|f_j|),
 \qquad n\ge2\ \hbox{偶}.
\tag{17.5}
\]
有限 source-allocation 先去掉真空乘积，再由标签奇偶性强迫两次
局部—外源附件。真实剪切和独立对角 companion 均已覆盖，全部
固定度和特征函数有准确常数。一般局部均值不为零：
删去 plaquette 一个顶点的六条键可使
\(\mu_KD\ge\tanh^2\beta>0\)，原态却有 \(\mu D=0\)。
跨改变律比较必须使用各自实际均值。

固定支持的任意强偶重权给固定矩 \(O(q_a^2)\)，常数依赖支持
大小和 \(\beta\)。这一高阶结论不对增长 Walsh degree 一致。
current 选图历史也不自动是这里的有限自旋密度。

### 17.3 向上矩阵准则和全部固定阶的线性剂量

[SU1–SU37](sparse-upward-response.md) 对每 mesh 的有限 NN
改变 \(K\ge0\)，把向上边端点的原两点矩阵记为 \(\Gamma\)，
向上边增量矩阵记为 \(A\)。在
\(\operatorname{spr}(\Gamma A)<1\) 下，准确源预算为
\[
 Q_a(f,g)=h_f^TA(I-\Gamma A)^{-1}h_g,\qquad
 h_f(u)=|b_a|\sum_xG(u,x)|f(ax)|.
\tag{17.6}
\]
逐项 Riccati 比较控制真实下背景上的耦合导数再积分。
\(A\) 不是半正定前提，也不采用 Loewner 比较。
若 \(\lambda=\|\Gamma A\|_\infty<1\)，则
\(Q_a(f,g)\le2D_+\mathfrak M^2q_a^2W_fW_g/(1-\lambda)\)。
任意向下边不计入 \(\lambda\)。
整个场的 \(W_2(H^*)\) 成本为
\(\sqrt{2D_-}\mathfrak M q_a\mathcal W(\rho_H)+\sqrt{Q_H}\)。

[MD1–MD18](moment-dose-response.md) 进一步把全部固定偶阶矩
及固定特征函数的误差改进为线性源剂量。固定一个键端点进行
source-allocation，第二端点再附着另一外腿；积分的双线性
resolvent 恰为 \(Q_a(f_i,f_j)\)。精确一般矩配对界见 MD10。
用同一个 \(H\) 包络可写为
\[
 |\mu_KF_a-\mu F_a|
 \le C_{n,\mathbf f,\mathfrak M}B_H,\qquad
 B_H=2D_-\mathfrak M^2q_a^2\mathcal W(\rho_H)^2+Q_H,
\tag{17.7}
\]
在 \(B_H\) 有界的小网格尾部上使用相应有界方差常数。
若 \(B_H\to0\)，原场已经存在的全部固定矩极限可以传递。
这一改进不把全场 \(W_2\) 的平方根次数改成线性。

两个任意向下律可以直接用
\(D_{KL}=\sum_e|K_e-L_e|\)，固定偶矩误差 \(CD_{KL}q_a^2\)。
EX25 明确采样的自由剩余场混合也得到 \(C\beta d_{B,N}q_a^2\)；
该结论不识别原 \(\sigma_B\) 插入。

纯幂 M0 若覆盖所有充分小 mesh，MMS 给原点态幂上界，固定有限
条真实坐标线段允许小的固定向上强度。若只有原 mesh M0，
实际 IR 界改用 \(O(1/\log(2+a^{-1}))\) 的向上强度。
两种论证均先数真实端点和边，严格保留不同前提。
题定纯幂下，有效剂量 \(D_-+D_+/(1-\lambda)=O(a^{-1})\)
给全场 \(O(a^{\Delta-1/2})\)、全部固定偶矩 \(O(a^{2\Delta-1})\)；
纯向下是其特例。原始双向剂量为 \(O(a^{-1})\) 时，
另需统一 \(\lambda\le\lambda_*<1\)，不能只用逐网格谱半径小于一。
这不是稠密应力倾斜或有限坐标共形流的定理。

### 17.4 SCT 剩余目标已经可以直接按物理源和表述

[SK1–SK33](sct-kernel-response.md) 将两源坐标的平滑依赖作
六维 Fourier 展开，保留每项中的两个完整归一化场。
调制源的四矩常数与频率无关；四阶源导数支付 Fourier Dirichlet
范数和，八阶源导数另支付每项 Wick 的频率代价。
六帽乘在真实张量中心，保留完整端点和逐帽 OS 面。

原 M0 与已证 DO24 下，紧支两源的完整物理壳满足
\[
 |\mu[T_a^0(F_R^\epsilon)\Phi_a(f)\Phi_a(g)]|
 \le C|p|a^{-1/2}R^{1/2},\qquad\epsilon=0,a.
\tag{17.8}
\]
相对旧 OS 界改善一个 \(R\)；没有微观源对绝对和的额外代价。
第 \(2k+1\) 阶中心项有
\(Ca^{-1/2}R^{1/2-2k}\)，完整余项将 \(k\) 换成 \(N\)。
这些各项的物理 stencil 比较均已支付：
\[
 C_k|p|a^{3/2}R^{-2k-3/2},\qquad
 C_N|p|a^{3/2}R^{-2N-3/2}.
\tag{17.9}
\]
题定纯幂下，每项 Wick 也可在固定 \(R\) 下去掉，误差
\(C(a^5/b_a^2)R^{3-2k}\)；一般归一化另需 \(a^5/b_a^2\to0\)。
物理比较的全半径一致性没有转赋给
独立 Wick/connected 部分。一般 Schwartz 尾部仍未支付。

首中心核的 similarity 与 cutoff-shift 两项都保留；
精确格点平移转连续源导数的误差 \(O(a^{3/2}R^{3/2})\) 已付。
这一兼容关系仍含源导数 SCT 响应。
新的首要估计是 SK22 完整源依赖偶环带 profile 的原网格一致
signed bound，并有足够 \(R\) 次数支付自然外极限。
不用先追求更强的逐源对绝对 seminorm。

固定 \(R\) 的 \(a^{-1/2}\) 仍发散，增加固定 Taylor 阶数不能修复；
同时放大 \(R(a)\) 的一个窗口也不能代替先 mesh 后半径。
逐中心双附件原始应力绝对和仍为 \(a^{2\Delta-3}\)。
同一个非零 \(Z_T\)、完整 source Ward 与 finite SCT 协变仍需
原态带符号应力估计。后续不重复已付 pinning、有限配对、stencil、
Wick 与矩剂量接口，除非出现具体新疑点。

## 18. 第十二批：概率预算、历史补偿与源可见应力

本节取代第 17 节的最新优先级，不倒改其历史状态。
完整证明在 FT、GR、HS、HC、AN 及各自非作者审稿；完整题面仍开放。

### 18.1 真实记录已从固定测试推进到整个条件弱场律

[FT1--FT26](frontier-transfer-response.md) 采用 DSS 单点影响，
在任意此前混合 pinning 下控制下一颗真实自旋的两分支差。
精确 \(p(1-p)\) Doob 平方增量给
\[
 \operatorname{Var}(E[F(\Phi_a)\mid\mathcal R_a])
 \le\operatorname{Lip}_{H^*}(F)^2
       E\sum_{i\le T}h_H(U_i)^2
 \le C\operatorname{Lip}(F)^2q_a^2ET .
\tag{18.1}
\]
这保持实际 spin-only 过滤、独立种子、位置与停止记录。
原 M0 只在实际网格集合上使用。

[GR1--GR33](growing-record-response.md) 的紧嵌入与有限网补齐了
“固定测试”到“整个随机条件律”的缺口。写
\(V_a=\sum_{i\le T}h_H(U_i)^2\)，在每步查询前按预算 \(\delta\)
停止并明确标记完成／预算停止，可得
\[
 E d_{\rm BL}(\operatorname{Law}_E(\Phi_a\mid\mathcal R_a),
                       \operatorname{Law}_E\Phi_a)
 \le \sqrt{N(L,\eta)\delta}+2\eta+4C_0/L^2
                                      +2\Pr(V_a>\delta).
\tag{18.2}
\]
所以依概率 \(V_a\to0\) 即可，不要求 \(ET<\infty\)。
这里 \(E=(H^3_{m+1})^*\) 是一个固定弱 Hilbert 场空间；
不是在原 Hilbert 空间里把二矩当成紧性。

对先选图再抽 fresh 自旋的准确实验，另保留
\[
 E_\Gamma\min\{2,\sqrt2 C_Hq_a\sqrt{D^\Gamma_a}\}.
\tag{18.3}
\]
因此路径附件预算和 \(q_a^2D^\Gamma_a\) 均依概率趋零足够。
每个标签的有限次数与剂量在一个固定标签概率律中无需一阶矩。
均值预算较强但可给固定度 \(s\) 多项式的
\(\sqrt\varepsilon\log(e/\varepsilon)^{(s-1)/2}\) 定量速率。

真实重要性采样另证 \(C/(nq_a^2)\) 重建误差；目标纯幂下
\(q_a^{-2}=c^2a^{-2\Delta}\)。该采样器重建每个固定 Schwartz
向量的结论不含非退化。实际格点场与增长记录的总变差距离仍趋于一，
不能更换弱律拓扑。

### 18.2 无限完成已付，宏观概率预算仍缺

[HS9--HS13](history-stress-response.md) 对实际 EX 查询过程给
\[
 G(y,z)\Pr_{y,z}(x\in V_H)\le G(y,x)G(x,z).
\tag{18.4}
\]
一般偶源用两枚附件乘其余配对和；零查询的另一个端点须保留
六邻点扩张。所有空间衰减声明要求完整源标签列表位于指定内盒，
或明确先用奇偶化后的 canonical 源列表，不能混用。

[HC1--HC22](source-completion-response.md) 由准确有限 FK 有源联合律
和既有临界零自发磁化定理，给固定有限偶数格点源 \(B\) 的无 M0 完成性：
\[
 G_Bq_{B,6|Q_R|}\le
    \sum_{y\in B}\mu^+_{Q_{R-1},\beta_c}(\sigma_y)\to0,
 \qquad \sum_h\pi_B(h)=1 .
\tag{18.5a}
\]
所有 zero-parity 查询均计入。无源奇偶图包含于真实 FK 图，有限源
通过固定路径 toggle 和有界局部权重构造；有限路径不能把有限簇变成
无限簇。完整终端律及准确 recorded multilinear 边多项式、fresh
删图混合因此有真正的无限完成，重复边幂在记录前约化并固定代表。

HS 的定量估计仍保留原网格 M0 与 \(a^{5/2}/|b_a|\to0\)；采样半径 MMS 给
\[
 G_Bq_{B,Ca^{-3}}\le C a^{10}/b_a^4\to0,\qquad
                         \sum_h\pi_B(h)=1.
\tag{18.5}
\]
HC 使定性完成不再需要这项 M0 窗口；HS 的定量尾保持原有用途。
两者都没有给有限均值。固定有限格点源 \(B\subset\mathbb Z^3\)
不随 \(a\) 变化时，HC 供应与网格无关的完整终端概率律；原网格
M0 与 \(q_a\to0\) 再由 GR33 支付其 fresh 条件场律及全部有限
查询端点记录。无需有限平均查询数或删边剂量。
相同事实不能自动用于变化宏观源的概率律。

HC22 还使固定有限耦合参数集 \(F\) 在紧正参数范围内的终端质量
一、二阶尾导数绝对和受 \(C_{F,\mathcal K}q_{B,N}\to0\) 控制。
这支付局部历史归一化的微分限序，常数不对增长 \(F\) 统一。

对非负 Schwartz 两源 \(f,g\ge0\)，相应未付预算现在可准确写成
（\(h_\psi\) 使用 \(|\psi|\)）
\[
 b_a^2\sum_{y,z}f(ay)g(az)G(y,z)
  E_{y,z}\sum_{x\in V_H}h_\psi(x)^2
 \le \sum_xh_f(x)h_g(x)h_\psi(x)^2.
\tag{18.6}
\]
额外全小网格纯幂 M0 下，右侧为 \(O(a^{4\Delta-3})\)；
在 \(\Delta\le3/4\) 不小。若左边要作为归一化概率预算，
还需除准确 \(V_a(f,g)>0\)，其正下界不是 M0 的结论。
低阶尾、几乎必然完成、有限均值和依概率小预算保持区分。

### 18.3 历史应力的真实补偿与可用局部性

同一 HS 稿的精确耦合 score 为
\[
 S_{h,e}=m_{h,e}-r_{B,e},\qquad
 m_{h,e}-\mu\tau_e=S_{h,e}+\partial_e\log G_B,\qquad
 C^B=EJ_h+E[S_hS_h^T].
\tag{18.7}
\]
已查询奇边有 \(J_{h,ee}=-\operatorname{csch}^2\beta\)。
原 NN 源 \(B=\partial e\) 给 \(C^B_{ee}=1-G(e)^{-2}<0\)；
Fisher 正性不能删除负接触或源补偿。

HS15 把真实向下导数与命中结合，得到下式；这里 \(\mathcal H_B\)
以固定有限 \(B\) 的 distinct canonical 源列表定义：
\[
 \Xi_B(r,s;\mathcal E)
  =\sum_{\{u,v\}\in\mathcal E}
   [G(r,u)G(s,v)+G(r,v)G(s,u)]
   [\mathcal H_B(u)+\mathcal H_B(v)] .
\tag{18.8}
\]
在源和局部插入都处在内盒时，原三维 IR 足以给
\(\Xi_B(r,s;E\setminus E(Q_R))\le C R^{-1}\)。
这是无需平均探索长度的远历史局部连续性。\(R\) 是格点半径；
整个 raw 应力仍有 \(\mathcal A(E)=O(a^{-3})\)。
后续应在实际源导数／曲率组合中保留符号，不能从正附件界
相减制造角向抵消。

### 18.4 首要新目标：原四点 Gram 中的完整 SCT 应力

[AN1--AN31](sct-annulus-response.md) 保留共同固定紧支源包络，
以及每个合法帽的完整源／应力端点严格分处反射面两侧的条件。
在每个真实反射帽先从偶场
乘积减去准确真空均值，再由两次跨面附件证明
\[
 \|A-\mu A\|_\theta
 \le c_n C_{a,\theta}(\rho)V_a(\rho)^{(n-2)/2},\qquad
 A=\prod_{i=1}^n\Phi_a(h_i),\quad |h_i|\le\rho,\quad n\ge2\text{ 偶}.
\tag{18.9}
\]
二场常数 \(\sqrt2\)，固定偶特征源也已在源侧求和。
额外点态幂前提，或全小网格纯幂 M0 加 MMS，给
\(C_{a,\theta}(\rho)\le C R^{-2\Delta}\)。
因此完整 SK22 核（含 cutoff-shift、中心项和余项）改善为
\(Ca^{-1/2}R^{1/2-2\Delta}\)，仍不能取固定半径内极限。

令 \(E_e=\sigma_u\sigma_v-G(u,v)\) 是中央真实自旋对，
\(\mathsf G_{ef}=(E_e,E_f)_\theta\)，
\(r_e=\mu[T_a^0(H)E_e]\)。准确投影关系为
\[
 \|P^{(2)}\theta T_a^0(H)\|_\theta^2=r^*\mathsf G^+r,\qquad
 \begin{pmatrix}\mathsf G&r\\r^*&B\end{pmatrix}\succeq0
 \ \Longleftrightarrow\ B\ge r^*\mathsf G^+r.
\tag{18.10}
\]
奇异矩阵的 range 条件已由原 OS 正性支付。目标是估计这个
实际有符号响应相对于原四点 Gram 的大小，不能只对角化为
独立自旋模型，也不能靠投影收缩重复原 \(a^{-1/2}\) 界。

对完整源依赖核的投影四阶 Sobolev 范数，足够的自然限序条件是
\[
 \limsup_{a\downarrow0}
  \sum_\gamma\mathcal N_{a,4}^{(2),\gamma}(\mathbb H_{\rm rec}^\gamma)
 \le C_{f,g}|p|R^\kappa,\qquad \kappa<2\Delta.
\tag{18.11}
\]
此处保留原网格集合的内层 limsup；该界须对所有 \(R\ge R_0\)
成立，常数与起始半径对网格统一，且常数不随 \(R\) 变化。
线性半径 \(\kappa=1\) 足够。所有固定偶阶有各自有限投影版本；
完整应力 OS 范数若有同样线性半径界，则同时支付全部固定阶与
特征源的 \(R^{1-2\Delta}\) 壳衰减。这些应力假设仍未证明。
固定源结论推广到紧源族／SCT 时间管，须把
\(\limsup_a\sup_{\mathcal K}\) 与统一常数、起始半径写入假设。

优先保留 18.7 的源补偿与负接触，借 18.8 分离远处历史，
争取 18.10--18.11 的实际 signed 比较。一般 Schwartz 跨壳尾、
compact Ward、trace/source 匹配、共同有限非零 \(Z_T\)、
固定纯幂与完整非高斯场构造均继续开放。
不重复已付固定源完成、有限记录弱律、源端跨面、stencil 或
Wick 接口，除非出现具体新证据。

## 19. 第十三批：实际谱舍去已付，四点缺口定位到正删图损失

本节替代“估计全部中央二次模式”和“尽量压小宏观历史”的笼统目标。
完整题面和前文尚未闭合的 Ward、trace/Weyl、全网格条件不变。
本批正文和复核见 [GT](gram-stress-response.md)、
[SP](source-pair-response.md)、[PV](pair-variance-response.md)；
不是对旧接口的再次命名。

### 19.1 小特征值部分已从完整物理 SCT 响应中支付

取同一原态、每个合法帽各自的原反射四点 Gram
\(\mathsf G\)，并记
\[
 d_a=b_a^2a^{-3},\quad
 B_{\{u,v\}}=d_a(\sigma_u\sigma_v-G(u,v)),\quad
 \mathsf K=d_a^2\mathsf G.
 \tag{19.1}
\]
真实平滑二场源的无序对系数是
\(a^3[h(au)j(av)+h(av)j(au)]\)，其 \(\ell^2\) 范数在固定紧源
包络下统一有界，且不损失 Fourier 频率。原采样 M0 加 MMS
在同一 \(L=\lfloor1/a\rfloor\) 给
\[
 G(z)\le C\mathfrak M a^6/b_a^2\quad(\|z\|_\infty\ge L),
 \qquad \operatorname{tr}\mathsf K\le C\mathfrak M^2.
 \tag{19.2}
\]
这不要求有效纯幂，也不提供半径衰减或稀疏网格间插值。

以 \(\ell=a\zeta_a^2\)、\(\zeta_a\to0\) 作实际谱投影。完整
物理 \(\mathbb H_{\rm rec}^{\epsilon}\) 的舍去响应为
\[
 |\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})
       -\mathfrak R_{a,+}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|
 \le C|p|\zeta_a R^{1/2},\qquad
 \operatorname{rank}P_+\le C\mathfrak M^2a^{-1}\zeta_a^{-2}.
 \tag{19.3}
\]
完整源 Fourier、四阶源导数、六帽的全部端点、真实中心、
cutoff-shift 和中心余项均在其中。DO24 用于原局部张量，
未用于一个伪装为局部张量的非局部投影代表。
对每个大固定 \(R\)，误差趋零，所以完整壳与保留壳的内层
limsup 相同，原 mesh-first 条件等价。没有选取 \(R(a)\)。

### 19.2 下一项应力估计只要求实际保留模式

在额外原态点态幂前提 GT10 下，改用
\(\ell=a\zeta_a^2R^{-4\Delta}\)，舍去误差成为
\(C|p|\zeta_aR^{1/2-2\Delta}\)，保留 rank 同阶。
记实际向量 \(t_e=d_a\mu[T_a^0(H)E_e]\)，则待控量是
\[
 \|P_+\theta T_a^0(H)\|_\theta^2
  =\sum_{\lambda_j>\ell}\frac{|v_j^*t|^2}{\lambda_j}.
 \tag{19.4}
\]
它保留 BW18 的真实局部 NN 归一化，以及 CF18 的同源外部偏置，
不能去掉符号或分母改用一个无源概率。

对完整核和全部源导数，一个足够的下一估计为
\[
 \limsup_{\substack{a\downarrow0\\a\in\mathcal A}}
 \sum_\gamma\mathcal N^\gamma_{a,4,+}
          ((\mathbb H_{\rm rec}^{\epsilon})^\gamma)
 \le C_{f,g}|p|R^\kappa,\quad
       \kappa<2\Delta,\quad R\ge R_0(f,g).
 \tag{19.5}
\]
常数不随 \(R\) 变化。原 GT27 尚未证明；\(\kappa=1\) 若能建立，
即足够支付 \(R^{1-2\Delta}\)。源族版本另需
\(\limsup_a\sup_{(f,g)\in\mathcal K}\) 和共同常数、起始半径。
\(O(a^{-1}\log(1/a))\) 个保留模式仍可集体承担旧负网格幂；
GT29 的 rank-one 例子只证明矩阵接口不足，未声称是 Ising 反例。
不再以更多普通投影收缩或模式计数充当 (19.5)。

### 19.3 非高斯四点机制是源加权的实际方差侵蚀

在原采样 M0 下，对非负固定 Schwartz \(f\)，令
\[
 V_a=\mu[\Phi_a(f)^2],\qquad
 \nu_a(x,y,h)=
 \frac{b_a^2f(ax)f(ay)G(x,y)\pi_{x\to y}(h)}{V_a}.
 \tag{19.6}
\]
对角源用空历史，\(K_h\) 包含每个奇、零查询。
此概率不是 \(\sigma_x\sigma_y\) 自旋后验。第一配对递归与
HS10 的三附件源求和给
\[
 \begin{split}
 3V_a^2-\mu\Phi_a(f)^4
 &=3V_a E_{\nu_a}[V_a-V_{a,K_H}]+\mathcal E_a,\\
 0\le\mathcal E_a&\le
 (48\mathfrak M^3q_a^2+96\mathfrak M^2a^3)\mathcal W(f)^4 .
 \end{split}
 \tag{19.7}
\]
先命中其他点源已付 \(O(q_a^2)\)，重复标签已付 \(O(a^3)\)；
剩余项是正的真实删图响应，不能通过预先移去全部删图影响来
证明四阶累积量缺口的正幅度。两个实际 NN 星形反例分别否掉去掉
首命中条件和只删除奇边的捷径。

DS9 保留
\[
 0\le V_a-V_{a,K_H}
 \le \min\{V_a,\ 2\beta_c\mathfrak M^2
                    q_a^2|K_H|\mathcal W(f)^2\}.
 \tag{19.8}
\]
所以原 M0 与 \(q_a\to0\) 下，实际源加权
\(q_a^2|K_H|\to0\) 依概率会迫使四点缺口趋零。
一个正的未归一化四阶缺口反而要求正概率的
\(|K_H|\ge c q_a^{-2}\)，SP26 给明确常数且不要求均值有限。
大剂量只是必要条件；下一步要证明同一 \(\nu_a\) 下的正方差损失。
若使用 Binder 归一化，还须另保留 \(V_a\ge v_->0\)。
固定格点源完成性不提供移动源的这类概率或下界。

### 19.4 有限局部 C2 余项与完整应力的距离

PV18--PV19 将 \(\mathcal E_a\) 写为非负多重仿射 HT 分子
除以单个真空分母。碰撞时先精确抵消一个完整配对，再展开
其余两项；参数变化不改变 first-hit 历史事件。因此对至多
\(m_0\) 个真实 NN 参数、固定正紧区间，统一有
\[
 \sup_\kappa|\partial_\kappa^\alpha\mathcal E_a(\kappa)|
       \le C_{m_0,\alpha}\mathcal E_a(\beta)
       \le C(q_a^2+a^3),\qquad |\alpha|\le2 .
 \tag{19.9}
\]
常数对这些边的位置统一，不对 \(m_0\to\infty\) 统一。
有限参数多项式系数收敛支付了自由外盒极限中的 \(C^2\) 通过。
正的 \(X^2\)-偏置态还给
\[
 \operatorname{Cov}_{X^2\mu/V}(\tau_e,\tau_f)
       =E_{\nu_a}J_{h,ef}+\operatorname{Cov}_{\nu_a}(m_{h,e},m_{h,f}),
 \qquad J_{h,ee}=-\operatorname{csch}^2\kappa_e
                        \text{ on an odd query}.
 \tag{19.10}
\]
方差损失的 Hessian 保留 \(\operatorname{Cov}_{\nu_a}(V_h,J_{h,ef})\)
和三阶中心项；原 source normalizer 仍在 score 中。
对 \(O(a^{-3})\) 个局部应力中心直接求绝对和，仅得
\(O(a^{-3}q_a^2+1)\)，没有支付 (19.5) 或 compact Ward。

下一批投入由这两个量决定：实际保留谱的有符号 NN 响应，
以及同一源加权历史的正自由方差损失。有限次点源命中、
固定源终止、普通谱秩、单纯少查询和内部 plaquette 混合已
各有明确边界，不重复它们而跳过尚缺的宏观估计。
完整非高斯场、纯幂全网格、OS clustering、一般 Schwartz 尾、
共同 \(Z_T\ne0\)、trace/Weyl 与全部有限 Möbius 协变仍开放。

## 20. 第十四批：局域 improvement 的边界与真实 FK 质量损失

本节接续 [RG](retained-gram-response.md)、
[HV](history-variance-loss.md) 与 [LY](lee-yang-history-criterion.md)。
三份数学稿的完整非作者审查和冻结身份见
[批次范围记录](../msg/review-batch14-scope.md)。
完整原题、同一归一化和先 mesh 后半径的限序保持不变。

### 20.1 固定局域二阶反项不能修复 GT27

设 \(B_{\ell,x}\) 是原模型中有限多个固定支撑、有界、spin-even
局域记录的平移，\(c_{s\ell}(z)\) 在固定有限支撑上有界，且
\[
 \sum_zc_{s\ell}(z)=0,\qquad
 \sum_z z_i c_{s\ell}(z)=0\quad(i=1,2,3).
 \tag{20.1}
\]
在原顶点／plaquette 分量格上添加
\(I_s(x)=\sum_{\ell,z}c_{s\ell}(z)B_{\ell,x+z}\)。
raw 收缩仍是 \(\sum_{s,x}\nu_sH_s I_s\)，没有额外 \(a^3\)。
把两次差分完整转到含 cap 的系数上，保留 cutoff commutator，
再用偶记录 covariance 的两个真实跨面连接，得到
\[
 \|\theta_\gamma I_a(H^\gamma)\|_{\theta_\gamma}
 \le C\,a^{-1}R A_R
          \sup_{\|z\|_\infty\ge cR/a}G(0,z).
 \tag{20.2}
\]
其中 \(\|D^kH\|_\infty\le A_RR^{-k}\)，\(k\le2\)。
原 IR 单独给 \(CA_R\)。原采样 M0 与同半径 MMS 给
\(C\mathfrak M(a^5/b_a^2)RA_R\)，没有从稀疏采样插值。
另有点态幂 \(G(0,z)\le C(1+\|z\|_\infty)^{-2\Delta}\)
时，给 \(Ca^{2\Delta-1}R^{1-2\Delta}A_R\)。

这些界覆盖完整 recentered SCT 核、全部源导数 \(|\alpha|\le4\)、
六个合法反射帽、实际中心和完整 Taylor 余项。
对原四点 Gram 的任何同一正交投影，收缩不引入
\(\ell^{-1/2}\) 损失。因此在原采样 M0 下，当 \(a^5/b_a^2\to0\) 时，
在每个大固定 \(R\)，
\[
 \limsup_a\sum_\gamma\mathcal N_{a,4,+}^{\gamma,T^0+I}
             (\mathbb H_{\rm rec})
 =\limsup_a\sum_\gamma\mathcal N_{a,4,+}^{\gamma,T^0}
             (\mathbb H_{\rm rec}).
 \tag{20.3}
\]
此处 \(\mathcal N^{\gamma,T}(\mathbb H)\) 明确是 GT18 对完整
\(\mathbb H^\gamma=w_\gamma\mathbb H\) 的范数；cap、反射面、源集合、
Gram、阈值及投影在源导数中固定。这是 RG 独审要求补明并已完成的约定。
等式允许两边为无穷。统一源族版保持 \(\limsup_a\sup_{\mathcal K}\)
及共同包络，不交换上确界与极限。目标纯幂给
\(a^5/b_a^2=c^{-2}a^{2\Delta-1}\to0\)。

RG30 的原 NN 局部能量 tracefree Hessian 与固定对称平滑均属此类；
前者还给真实有限 NN 耦合导数。一般 even seed 不自动有张量反演字符，
其 literal shell 直接多付一个 \(R\)，固定半径仍消失。
这不覆盖 \(a^{-2}\) 除法差分、增长支撑、非局域反项或未受控发散系数。
乘 \(Z_a\) 后的已付窗口是 \(|Z_a|a^5/b_a^2\to0\)；窗口外没有结论。
因此下一步应直接估计 GT27 的实际保留响应，不能靠这类反项消去它。

### 20.2 一个处处正探针已经决定整个场的 Gaussian 判据

固定 \(g\in\mathcal S\)，\(g>0\) 处处，设
\(d_a(g)=3V_a(g)^2-\mu\Phi_a(g)^4\)。在同一 M0 下，
LY 复用 Newman 的经典 Lee--Yang product，随后证明
\[
 d_a(g)\to0
 \quad\Longleftrightarrow\quad
 \text{全部固定 Schwartz 混合矩趋近同 mesh 协方差的 Wick 和}
 \quad\Longleftrightarrow\quad
 d_{\mathrm{BL},E}(\mu_a,\gamma_a)\to0.
 \tag{20.4}
\]
\(E\) 是一个固定弱 Hilbert 场空间，\(\gamma_a\) 是与原场具有
完全相同 \(Q_a\) 的 Gaussian 比较律。所有有限源 entire generating
functions 及固定源导数也在复紧集上一致趋近。
没有先假定协方差收敛。非负 scalar Lee--Yang 经带 offset 的极化
处理 signed compact tests，再经固定 cutoff／mesh／cutoff 限序
处理所有 Schwartz 测试；没有把任意 Schwartz 函数压到固定 Gaussian 包络下。

因此任何目标矩类中的非 Gaussian 极限，在每个这样的 \(g\) 上都满足
\(d(g)>0\)。这补足了 SP 原先只对“由第四矩见证的非 Gaussian”给出的边界。
在 M0 与 \(q_a\to0\) 下，只要该单一探针的实际历史满足
\(q_a^2|K_H|\to0\) 依概率，就会迫使整个场 Gaussian。
反过来，非 Gaussian 极限迫使同一 \(\nu_a\) 中正概率的
\(|K_H|\ge c_g q_a^{-2}\)，目标幂下是 \(a^{-2\Delta}\) 级。
这里的正概率由既有非 Gaussian 极限推出；还没有在临界模型中直接证明它。

另有明确的幅度局部化。若 \(g_R=\chi_Rg\)，\(0\le\chi_R\le1\)，则
\[
 0\le d_a(g)-d_a(g_R)
 \le12\mathfrak M^2\mathcal W(g)^3\mathcal W(g-g_R).
 \tag{20.5}
\]
故一个已证的 full-support 正幅度可转到某个固定 compact probe，
保留例如一半下界；它不提供初始幅度，也不选择预先指定的小支撑。
normalized Binder 的下界仍须配合方差下界，才给未归一化幅度。

### 20.3 正删图损失有独立原 FK 碎裂的实际证书

保留第 19 节同一 \(\nu_a\) 与全部零查询。设
\(w_x=|b_a|g(ax)\)，原无偏自由 FK 律为 \(\varphi_c\)，
\(M(C)=\sum_{x\in C}w_x\)，\(S(\omega)=\sum_CM(C)^2\)。
对 \(H\sim\nu_a\)，另独立取 \(\omega\sim\varphi_c\)。
HV 证明
\[
 \Lambda_a:=E_{\nu_a}[V_a-V_{a,K_H}]
 =E_{\nu_a\otimes\varphi_c}
       [S(\omega)-S(\omega\setminus K_H)]+\mathcal R_a,
 \qquad\mathcal R_a\ge0.
 \tag{20.6}
\]
\(\mathcal R_a\) 是剪去原配置的边与真正改成自由删图之间的外边重加权。
删边配置的外边分布随机支配全闭条件下的 FK 分布，所以符号有真实证明。
这不需要以很小的全闭概率作分母估计。

若某个原簇的质量至少 \(s\sqrt{V_a}\)，且删去实际 \(K_H\)
后每一碎片的质量至多 \((1-\eta)M(C)\)，记此事件为
\(\mathcal A_{s,\eta}\)。则
\[
 1-\frac{\mu\Phi_a(g)^4}{3V_a^2}
 \ge\frac{\Lambda_a}{V_a}
 \ge\eta s^2(\nu_a\otimes\varphi_c)(\mathcal A_{s,\eta}).
 \tag{20.7}
\]
这个事件、\(\nu_a\) 与归一化不等式均不依赖 \(b_a\) 的整体幅度。
可以先在同一临界模型中研究它的概率，再面对 \(c,\Delta\) 的构造。
目前还没有得到固定 \(s,\eta\) 的正概率下界。

### 20.4 恢复边的正预算与完成 FK 的平方偏置不能混同

将每个实际查询集从自由删图开始逐边恢复到 \(\beta_c\)。
在第 \(j\) 步的真实无该边图上，记 \(C_e=1_{u\leftrightarrow v}\)，
\(A_e=(1-C_e)M(C(u))M(C(v))\)，\(t=\tanh\beta_c\)。
准确方差增量为
\[
 \frac{t}{1+tE C_e}
       \{\operatorname{Cov}_{FK}(S,C_e)+2E_{FK}A_e\}.
 \tag{20.8}
\]
两项均非负。按 \(\nu_a\) 积分并累加的完整量 \(\mathcal Q_a\)
满足 \(\tfrac{t}{1+t}\mathcal Q_a\le\Lambda_a\le t\mathcal Q_a\)
及 \(\mathcal Q_a\le(1+t)V_a/t\)。这是真正的有限源质量预算，
不要求 \(E_{\nu_a}|K_H|<\infty\)。双簇项自身的正下界仍未证明。

另一种准确实验是：给定完整历史，从 fresh 自由删图 FK 开始，
将奇查询边强制开，将零查询边独立按 \(\operatorname{Ber}(t)\) 加回。
完成图的边缘律是 \((S/V_a)\varphi_c\)。其合并增益 \(\mathcal M_a\) 满足
\[
 \mathcal M_a=\Lambda_a+
                 \frac{\operatorname{Var}_{\varphi_c}S}{V_a}.
 \tag{20.9}
\]
两点 NN 精确例子证实这个修正不能删除。它与 (20.6) 的独立无偏
上图不是同一个实验，不能用图的包含关系把两者认作同一概率。

仅靠有限能量保证的孤立两点桥，虽能给实际正下界，却至多使用
\(C\sum_xw_x^2\le Cb_a^2a^{-3}=Ca^{3-2\Delta}\to0\) 的源质量。
这是该证书的失效，不是 \(\Lambda_a\to0\) 的定理。
没有新的集体簇质量机制时，不重复这一微观下界来宣称正宏观幅度。

### 20.5 下一批投入与原题未闭合处

两项直接研究目标继续并行，但新的证据改变了候选的优先级：

1. 对原保留 Gram 应力直接证明 GT27 的 signed 四阶源 Sobolev
   界；固定有界二阶局域 improvement 和固定微观平滑已被 (20.3)
   排除为修复手段。增长反项若另行尝试，须从真实 NN 实现及新的
   统一估计开始，不能把 RG 的固定支撑常数当作已付。
2. 在同一原临界实验中证明 (20.7) 的正碎裂概率，或 (20.8)
   的正恢复质量比例；查询数只是必要尺度。优先估计有宏观源质量
   的簇和集体外边重加权，避免把平方偏置完成增益当成损失。

同行本批筛查实际核对了 3.3.7 的正场 thermal-score 主稿／独审、
3.3.9 的 complete-support parity 主稿／独审。前者有原临界
\(\Xi_R=o(R^5)\)，后者有固定可和正场的单 current 全组件有限性；
二者的符号、源分母、条件化和限序均保留，尚未支付上述两个目标。
经典 unit 3 的 native-energy 候选依赖未核完整祖先链及 \(A_c>0\)
分支，本批未采用。详见实际读范围与失败端点记录。

M0、固定 \(c>0,\Delta\in(1/2,1)\)、全实网格唯一非零极限、
正非 Gaussian 幅度、完整 OS/clustering、光滑分离核、共同非零
Ward 幅度、scalar trace/Weyl 与所有有限 Möbius 协变仍未闭合。
新 Gaussian 传递保留全部 Schwartz 测试，但不冒充一般目标场的
存在证明或应力 Ward 估计。

## 21. 第十五批：剩余应力空间、原前缀质量与非 Gaussian 谱差

本节以[第十五批完整报告](../output/batch-15.md)、
[三份完整独审及身份](../msg/review-batch15-scope.md)和
[实际来源账](../input/batch15-source.json)为准。固定读取基线
130f3e61688ddd472afa8d188106836ecd306800。
新结论只按其明示的 M0、点态幂与几何条件使用。

### 21.1 标量生成类已经构造性分类，原应力仍在类外

[CS1–CS12](cubic-stress-response.md)处理实际随机多项式，
不要求最初的系数表示唯一。对各自在中心余类上按立方标量变换
的有限 even 记录，若有限平移组合确为无迹二阶张量，
48 元群平均及对角去迹能构造零总和、零一阶矩的等价模板。
真实分量中心的整数锚点位移保留，故合格的固定有界表示进入
上一批 RG 的消失类。原模板本身未必满足这些矩条件。

原张量的平移商含
\[
 -\frac{\beta_c}{2}
 \left(e_{2e_i}-\frac13\sum_k e_{2e_k}\right),\qquad
 \frac{\beta_c}{2}(e_{e_i-e_j}-e_{e_i+e_j}),
 \tag{21.1}
\]
二者非零。有限能量保证实际几乎处处多项式恒等式也是形式
Walsh 恒等式，所以该商真能排除有限标量生成类中的精确表示。
它不提供 OS 范数下界或 Ward 幅度，也不排除增长支撑、发散
系数或具有方向标签的多重态。后者需从真实模型另立估计。

### 21.2 近源对 frame 可以删去，整个近对张成空间未必小

在每个原合法反射帽，令
\[
 \mathsf F_a=\sum_e|B_e\rangle\langle B_e|,\qquad
 \mathsf E_{a,\delta}=\sum_{a\|u-v\|\le\delta}
                         |B_{\{u,v\}}\rangle\langle B_{\{u,v\}}|.
\]
CS 在实际 OS 空间内证明
\[
 \mathsf E_{a,\delta}\succeq0,\qquad
 \operatorname{tr}\mathsf E_{a,\delta}
 \le C(b_a^2a^{-6}g_{a,R})^2(\delta+a)^3.
 \tag{21.2}
\]
仅凭 frame trace 小不能令其 range projection 小。对预先给定的
sharp cut 只有 CS24 的缓冲阈值比较；同阈值的比较须实际选隙。

令 \(h_a=a\zeta_a^2\)，对六帽缩放 frame 的实际谱，在
\([h_a,2h_a]\) 共同选最大空隙中点。各 OS 空间彼此分开，
只合并有限 eigenvalue 数值。统一 trace 上界 \(L_0\) 给
距每个谱至少 \(h_a^2/[2(L_0+h_a)]\) 的间隙。Sylvester 计算
与原四阶源范数给
\[
 |\mathcal N^\gamma_{\rm full}-\mathcal N^\gamma_{\rm far}|
 \le C(\delta+a)^3a^{-5/2}\zeta_a^{-4}R^{1/2}A_R.
 \tag{21.3}
\]
取 \(\delta_a=a^{11/12}\) 与
\(\zeta_a=(\log(2/a))^{-1/2}\)，右端为
\(CR^{1/2}A_Ra^{1/4}\log^2(2/a)\)。
完整源族保留 \(\limsup_a\sup_{\mathcal K}\)，可得每个固定
\(R\) 下原范数与剩余范数同一 inner limsup，包括无穷值。

CS31 同时在物理 Fourier 重建中控制近对与小谱部分：
\[
 Cw_RR^{1/2}A_R
       [\,\zeta_a+a^{-1/2}(\delta_a+a)^3\,]\longrightarrow0
 \quad(a\downarrow0,\ R\text{ 固定}).
 \tag{21.4}
\]
采样 M0 取 \(w_R=1\)，额外 GT10 取 \(w_R=R^{-2\Delta}\)。
不把 mask 当作 OS 收缩；其实际 masked source 范数另有证明。
所有六帽、四阶源导数、实际分量中心、SK30 的两项核、
修正及连续 stencil、完整余项保留。

**当前应力主目标：** 对 CS33 的同一剩余 retained 范数证明
统一 \(C|p|R^\kappa\) 界，其中 \(\kappa<2\Delta\)，或直接
证明 (21.4) 留下的完整 signed 物理壳响应消失。
选隙并未界住原应力向量；剩余物理 pair separation 仍趋零。
后续仍需共同非零应力归一化、compact Ward 和 trace/Weyl 匹配。

### 21.3 原外边前缀有精确正预算，不能丢掉条件概率

[MH6–MH16](macroscopic-history-loss.md)固定全部查询集 \(K\)，
包括零查询，区分 original outside marginal \(\psi\) 和
fresh deletion law \(\varphi^-\)。其密度 \(D_K/\varphi^-D_K\)
用于固定 \(K\) 的无限态识别；粗界 \((1+t)^{|K|}\) 不作为
原历史平均的代价。

观察外边的真实前缀中，开边识别端点并聚合源权，闭边删除；
其余实际耦合、parallel edges 和 loops 均保留。若当前边的
上下相关为 \(G_j^\pm\)，下图再删该边的方差损失为 \(d_j\)，
则
\[
 R_K=\sum_jE_\psi
       \left[\frac{G_j^+-G_j^-}{1+G_j^-}d_j\right],
 \qquad
 \frac12Q_K^{\rm out}\le R_K\le\frac{Q_K^{\rm out}}{1+t},
 \qquad Q_K^{\rm out}\le2V.
 \tag{21.5}
\]
\(t=\tanh\beta_c\)。这是期望增量非负，不是每个 realized
martingale 增量非负。先在固定网格及固定 \(K\) 的无限态内
完成有界 martingale，再 Tonelli 积分原 \(\nu_a\)；
不要求 \(E_{\nu_a}|K_H|<\infty\)。

fresh 下方条件图中，两个不同端点簇的源质量乘积期望记为
\(\alpha_j\)。上方独立条件样本的外边商图中，两个端点簇
可经至多 \(L\) 条查询边相连的概率记为 \(\chi_{j,L}\)。
MH21 给
\[
 R_K\ge\frac{t^{L+1}}{1+t}
            \sum_jE_\psi[\chi_{j,L}\alpha_j].
 \tag{21.6}
\]
仅强制一条所选短路径，避免强制全 \(K\) 的指数代价。
两个 fresh 样本的条件图不同，不能拼成一个无偏原配置事件。

若两簇各带至少 \(s\sqrt V\) 的源质量，对原 \(\nu_a\)
积分后的 MH28 预算满足
\[
 \frac{\mathcal R_a}{V_a}
 \ge\frac{t^{L+1}s^2}{1+t}\mathcal T_{a,L,s},\qquad
 \mathcal T_{a,L,s}\le\frac{1+t}{t^{L+1}s^2}.
 \tag{21.7}
\]
\(\mathcal T\) 是按时刻求和的条件概率乘积，不能称作单个事件概率。
完整 SP 正余项又给
\[
 1-\frac{\mu X_a(g)^4}{3V_a^2}
 \ge\frac{\mathcal F_a}{V_a}
               +\frac{\mathcal Q_a^{\rm out}}{2V_a}.
 \tag{21.8}
\]
这些量的整体归一化幅度相消，但正宏观下界仍须在原模型证明。

**当前质量主目标：** 找到固定 \(L,s>0\) 使
\(\liminf_a\mathcal T_{a,L,s}>0\)，或直接证明 (21.6) 的原加权
总和与 \(V_a\) 同阶。MH 的 NN 大环反例显示，一个罕见 wired
前缀可把原 \(O(N^{-1})\) 单边损失变成 \(O(N)\)；
准确前缀概率使其加权贡献仍小。原 M0 不能逐状态迁移过去。
另一种完成律的 \(S/V\) 偏置与 \(\operatorname{Var}_{FK}S/V\)
修正继续有效，不能用完成增益代替真实损失。

### 21.4 全部固定分离 Gram 窗口检测正亏损，尚不控制应力向量

[GG13](gaussian-gram-response.md)在原 sampled M0 与 MMS 下给
\[
 \|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm op}
 \le\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm HS}
 \le C_{D,\eta,g}\mathfrak M\sqrt{\varepsilon_a(g)}.
 \tag{21.9}
\]
所有源对仍为原无序、distinct pairs，Gaussian covariance
始终是原二点函数。逐元亏损为 \(s_a^2D_4\ge0\)；最大项
\(O(a^6)\) 与总和上界 \(Ca^{-6}\varepsilon_a(g)\) 抵消，
所以没有随矩阵维数发散的额外因子。

若另有 GT10 的目标纯幂和点态界，GG26 用可积 Wick majorant、
坐标中位面与有限窗口列表证明反向预算。因此单正探针亏损趋零，
等价于所有固定有正 gap 的坐标反射窗口的 operator / HS 差趋零，
再由 LY 等价于全部固定源及整个弱 Hilbert 场律的 Gaussian 逼近。
只有六个 distant SCT caps 的比较不足以反推这一结论。

正 \(\varepsilon\) 给一个固定有限窗口列表的最大谱差正下界，
只保证其中一个固定窗口在一个 subsequence 上保持该下界。
反过来，正固定窗口 HS 差由 GG14 给正实际第四亏损。
**两种初始正下界目前都未取得。**

若用 GG13 支付原 cutoff \(a\zeta_a^2\) 处的误差，一个明确的
充分速率条件是 \(\varepsilon_a(g)=o(a^2\zeta_a^4)\)；
同阈值 sharp projector 另需实际谱隙。原 stress coupling vector
从未被该矩阵比较控制。六自旋真实 NN 例子还给
\[
 (1,-3,1)(\mathsf K^{\rm G}-\mathsf K)(1,-3,1)^T
 =-\frac{400}{5329}<0,
 \tag{21.10}
\]
因此不能把逐元亏损正性直接升级成半正定序。
同行 SR 的 fixed-marked-pair PSD 使用另一种指标排列，
不与该例矛盾，也没有填上原 signed vector 的空缺。

### 21.5 采用边界与完整原题

本批完整筛查 AF、SR、FCC 新主稿及独审，并追查实际 operative
祖先。AF 的 H2 正三源接口仍有未证前提；SR 的新谱界只及
严格亚临界的 NN 单键实线性组合；FCC 的完整显式下界证书
消失不等于原删图损失消失，四 raw components 的池余项仍待下界。
这些结果没有改变 (21.4)、(21.7) 或 (21.9) 的原律和量词。

下一批优先把资源投入 CS33 的剩余真实 signed 应力及原条件
质量实验，避免再次用没有新输入的有限标量反项、单微观桥、
小 rank 或无隙矩阵投影来替代所需估计。
M0、固定有效 \(c,\Delta\)、全实网格唯一非零场、正非 Gaussian
幅度、完整 scalar OS/clustering、光滑分离核、归一化二点核、
共同非零 Ward 幅度、trace/Weyl 以及全部有限可容许 Möbius /
特殊共形协变仍未闭合。

## 22. 第十六批：在真实方差门限内寻找正响应

本节接续第 21 节，原模型、源权、采样范围和所有完整量词不变。
本批来源与平等 unit 盘点见 [batch 16](../output/batch-16.md)。
以下新估计仍未给出原题解答。

### 22.1 无 M0 的原历史指数截断

[PB1–PB20](prefix-budget-response.md)固定全部查询 \(K\)，在同一
原 FK 外边前缀上比较 fresh 下图方差 \(m_n\) 和原上图条件方差
\(Z_n=E[S^+\mid\mathscr F_n]\)。准确条件商图给 \(0\le m_n\le Z_n\)；
原 \(S^+\) 的矩界为 \(E(S^+)^p\le(2p-1)!!V^p\)，无需 M0。
MH13 的可预测正增量及其补偿和满足
\[
 \mathfrak a_j=\frac{G_j^+-G_j^-}{1+G_j^-}d_j,\qquad
 E\mathfrak A_\infty^p\le p^p(2p-1)!!\,V^p .
 \tag{22.1}
\]
停时 \(\tau_B=\inf\{n:Z_n>BV\}\) 保留跨越门限的查询，所以每个
保留增量的前一状态有 \(d_j\le m_{j-1}\le BV\)。原源及逐点被其
支配的源在这些 fresh 图上具有相应全部固定偶矩界；不声称每个
平移源或每个 quotient graph 都继承原 M0。

固定 mesh 和有限 \(K\) 的无限态论证完成后，直接对原 \(\nu_a\)
积分，得到
\[
 0\le\frac{\mathcal R_a-\mathcal R_a^{(B)}}{V_a}
 \le r(B):=\min\{1,3/B,2\sqrt2e^{-B/4}\}.
 \tag{22.2}
\]
原历史的全部零查询、原前缀概率、actual quotient 的 parallel
edges / loops 与聚合源权保留。证明不需要 \(E_{\nu_a}|K_H|<\infty\)。
因此
\[
 \liminf_a\frac{\mathcal R_a}{V_a}>0
 \iff
 \exists B<\infty:\quad
 \liminf_a\frac{\mathcal R_a^{(B)}}{V_a}>0 .
 \tag{22.3}
\]
这是对同一原响应的等价截断，不是其正下界的证明。短路径证书
\(\mathcal T_{a,\ell,s}^{(B)}\) 保留原两种独立 fresh 条件样本，
其舍弃量至多 \(r(B)/(c_\ell s^2)\)，
\(c_\ell=t^{\ell+1}/(1+t)\)。SP 的准确正余项给
\[
 1-\frac{\mu X_a^4}{3V_a^2}
 \ge\frac{\mathcal F_a+\mathcal R_a^{(B)}}{V_a}
 \ge\frac{\mathcal F_a}{V_a}
                  +c_\ell s^2\mathcal T_{a,\ell,s}^{(B)} .
 \tag{22.4}
\]
这一方向不需要 M0 去估计 SP 余项的上界。

**下一实际质量估计：** 找固定 \(B,\ell,s\) 使
\(\liminf_a\mathcal T_{a,\ell,s}^{(B)}>0\)，或直接给 (22.3) 右边的
下界。方差门限没有保证两簇质量、两侧平衡或可用短路径出现。
peer 3.3.8 的真实 leaf 反例仍阻止用完整端点场积替代 cavity
质量；peer 3.3.2 的 actual current/FK 分离仍阻止混用簇质量。

### 22.2 固定局部平面二次方向不能提供所需正幅度

[LP1–LP17](plane-bond-response-bound.md)对实际
\(A_{UV}=(U-\theta U)(V-\theta V)/2\) 证明柱函数响应界。
固定平面区域、固定格点范围 \(r\) 的任意实二自旋和 \(W_\alpha\)
先合并重复 pair，有
\[
 \operatorname{Var}(W_\alpha)
 \ge \frac{e^{-24\beta_c}}{10[(2r+1)^2-1]}\sum_e\alpha_e^2 .
 \tag{22.5}
\]
这是原态 DLR 的双点残差投影下界，保留跨块二次项。源离平面有
固定正物理间隙时，同网格 M0 与 MMS 给
\[
 \frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
 {\sqrt{\operatorname{Var}(W_{\alpha_a})}}
 \le C\mathfrak M^2 q_a^2/a
 =O(a^{2\Delta_\sigma-1})\longrightarrow0
 \tag{22.6}
\]
于题定幂及原采样 mesh。核心不依赖 H2、Gaussian 分支或无限
条件独立；若另采用 peer CC/PK 的实际半空间条件乘积，便得到
同一平面条件协方差解释。原切向 \(Q^0\) 模板以 \(r=2\) 属于此类。
正响应需要超出该固定局部二次探针类；本界不控制整个条件
协方差的方差，更不控制原三维 CS33。

### 22.3 完整 SCT 可在更少真实源方向上继续估计

[SF1–SF16](source-frequency-response.md)用完整六维源 Fourier
展开给
\[
 |\mathrm{error}|
 \le C_s w_R a^{-1/2}R^{1/2}A_R K^{3-s},\qquad s>3 .
 \tag{22.7}
\]
原 sampled M0 取 \(w_R=1\)；额外 AN10 才允许
\(w_R=R^{-2\Delta_\sigma}\)。对有共同紧支撑和全部固定光滑
半范数界的族，存在同一个维数 \(a^{-o(1)}\) 的实际 OS 源空间，
误差 \(O(w_RR^{1/2}A_Ra^{1/4})\)。空间经原 null quotient 定义，
恢复原 source cutoff，不改变整个物理 Gram 的秩。

对实际完整 SCT 核，
\[
 \mathbb H_{\rm rec}^{\epsilon}(u;y,z)=
 \tfrac12f(y)g(z)
 [F_R^\epsilon(u-c)-F_R^\epsilon(u-y-z+c)] .
 \tag{22.8}
\]
固定任意光滑 \(f,g\)，仅对和坐标展开；明确选取 Gevrey-2 壳与
辅助平台后，三维尾至多
\(Cw_R|p|a^{-1/2}R^{1/2}e^{-c\sqrt K}\)。
\(K=C_\tau\log^2(2/a)\) 给 \(O(a^\tau)\) 误差及
\(O(\log^6(2/a))\) 维空间。这个空间依赖 \(f,g\)，不能用来声称
整个光滑源族具有共同 polylog 空间。

全部 half-step、实际 tensor grids、六帽端点、中心项、完整
Taylor 余项和 SK30 两项均保留。与 CS 远对保留投影合成需另付
原 CS31 误差；mask 不是 OS 收缩。

**下一实际应力估计：** SF16 中保留源方向上的原应力投影总范数，
在额外点态幂下要求 inner limsup 至多 \(C|p|R^\kappa\)，
\(\kappa<2\Delta_\sigma\)，或直接证明完整 signed 壳消失。
该充分条件还未证明，也未声称与整个 CS33 等价。未重定心壳
原本已有 rank-one 源表示；源方向数减少本身不消除
\(a^{-1/2}\)。共同非零 Ward 幅度、compact Ward、trace/Weyl
以及完整场极限的各项原始义务继续保留。

## 23. 第十七批：任意范围二次平面探针与原生容量

### 23.1 方差下界现在不含 pair 几何损失

[QR1–QR17](plane-pair-coercivity.md)在原三维 NN Gibbs 态中给
\[
 \operatorname{Var}(W_\alpha)\ge c_*\|\alpha\|_2^2,\qquad
 c_*=\left[
 \left(\frac{4^8}{5^{10}}\operatorname{sech}^4(6\beta_c)\right)^{-1}
 +\left(\frac{e^{-22\beta_c}}{12}\right)^{-1}
 \right]^{-1}>0.
 \tag{23.1}
\]
这里 \(W_\alpha\) 是任意有限实系数无序平面 pair 和，重复 pair
已合并，常数 pair 已去掉，不限制距离或可观察量图的度数。
非 NN 部分用随机独立顶点选择，在原完整外部条件下保留全部
中心化 pair；共享端点不破坏正交。NN 部分用十二个真实
induced matching 类的双点残差。该普通方差定理不需要 M0。

### 23.2 需要超出稀疏或受限增长范围的探针

原采样 M0 和固定分离体源下，LP 原 attachment 估计与 (23.1) 给
\[
 \frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
 {\sqrt{\operatorname{Var}(W_{\alpha_a})}}
 \le C\mathfrak M^2q_a^2\sqrt{N_{\rm eff}(\alpha_a)},\qquad
 N_{\rm eff}=\frac{\|\alpha\|_1^2}{\|\alpha\|_2^2}.
 \tag{23.2}
\]
在固定物理平面区域内，最大格点范围 \(r_a\) 给
\(C\mathfrak M^2(q_a^2/a)\min(r_a,a^{-1})\)，最大度数 \(D_a\)
给 \(C\mathfrak M^2(q_a^2/a)\sqrt{D_a}\)。故题定幂下
\[
 r_a=o(a^{-(2\Delta_\sigma-1)})\quad\hbox{或}\quad
 D_a=o(a^{-(4\Delta_\sigma-2)})
 \quad\Longrightarrow\quad\hbox{标准化响应趋零}.
 \tag{23.3}
\]
第二个条件允许宏观长 pair。正响应至少为 \(\varepsilon>0\)
则需要
\[
 N_{\rm eff}(\alpha_a)\ge
 c\varepsilon^2\mathfrak M^{-4}q_a^{-4}.
 \tag{23.4}
\]
它不提供正响应，也不控制所有平面条件协方差的方差。
若采用明确分开的实际半空间条件乘积，可赋予相同的 CC 解释；
柱函数主估计不使用这项祖先。普通方差不是原 OS pair Gram。
密集宏观二次矩阵、非线性探针及原三维 signed stress 仍需新估计。

### 23.3 真实正量应落在原生容量，不能落在错误的四-current 碰撞

[本批容量核对](../msg/batch17-gated-positive-route.md)完整读取
peer 3.3.2 的 native-path-capacity-anchor 主证明和准确依赖。
对 one sourced + one vacuum 的 augmented current，原同域一访
和二访界已经证明；它们不适用于原生奇边簇或完整已查询 trail。
两套独立 augmented 实验在额外两侧幂界 \(p=2\Delta_\sigma<3/2\)
下有正碰撞概率，是四-current 诊断，不是原非高斯正幅度。

正确已有接口取一个原生奇边簇 \(S\) 与独立 augmented 簇。
若 \(\delta=(3V^2-\mu X^4)/(2V^2)\)，其实际 finite 原生/augmented
比较及容量定理给
\[
 \delta\ge\frac{1}{4V}
 E_{\rm native}\operatorname{Cap}_G(F;S),\qquad
 F_z=\sum_xw_xG(x,z),
 \tag{23.5}
\]
其中容量对原生簇支撑上的非负测试取上确界。由此可直接把
\[
 E_{\rm native}\operatorname{Cap}_G(F;S)\ge cV
 \tag{23.6}
\]
作为一个充分正幅度目标。普通归一化 Binder 为 \(2\delta/3\)。
本批没有证明 (23.6)，也未把有限 collision 祖先重新声称为新证明。

在额外两侧幂界下，于固定源尺度区域取得 \(N^p\) 级非加权
原生容量足够；穿越路径只给 \(N\) 级，既有结果
\(\delta_N\ge cN^{1-p}\) 仍趋零。合法的稠密小块加长路径具有
\(N^p\) 顶点和 \(N\) 直径却只有 \(N\) 级容量，所以仅用质量、
直径和原生可容许性不能作确定性推断。其实际概率仍未知。

PB/PT/RT 的可预测门限对响应有用，但不产生原生簇的空间下界。
即使 (23.6) 以后成立，也先给直接四阶亏损；还需额外理由才能
将正量分配给 MH 的外边反馈，不能忽略碎裂项或 SP 余项。
完整原题的有效纯幂、全网格场和所有共形条件继续开放。

## 24. 第十八批：固定范围全部局域平面函数

### 24.1 反项与混合次数不能逃开固定范围响应界

[PL1–PL25](plane-local-polynomial-response.md)处理约简合并后的
\(W_\alpha=\alpha_\varnothing+\sum_A\alpha_A\sigma_A\)，其中每个
非空平面集合满足 \(\operatorname{diam}_\infty A\le r\)，\(r\) 为
固定格点整数。对同一有限耦合原三维 NN 规格的任意 Gibbs 态，
\[
 \operatorname{Var}W_\alpha\ge c_{r,\beta}\sum_A\alpha_A^2,
 \qquad c_{r,\beta}=(3r+2)^{-2}e^{-12\beta(2r+1)^2}.
 \tag{24.1}
\]
锚点分色后的有限块相互分离；条件于全部三维外部后，包含锚点的
单项式仍整个位于块内，所以高阶或外部项不能污染该锚定系数。
以有限能量概率下界控制计数 Walsh 方差，再对颜色平均。
全过程保留完整混合多项式，并未对各次数的方差分别求和。

在原临界自由态中，两次 M12 给偶平面集合的准确上界
\[
 0\le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_A)
 \le\sum_{i\ne j\in A}G(x,i)G(y,j)G_{A\setminus\{i,j\}}.
 \tag{24.2}
\]
先保留 \(x,y\) 配对项再减去它，不能用最终 Wick 上界作未付减法。
奇数集合的响应为零。反射的两个通道共用同一个非负上界，因而
两者之差可在取源系数绝对值前控制。

令 \(B_{UV}=\frac12(U-\theta U)(V-\theta V)\)。固定物理平面区域
内的锚点数为 \(O(a^{-2})\)，每个锚点的允许子集数依固定 \(r\)
有界。因此同网格 M0/MMS 前提下，固定分离光滑体源给
\[
 \frac{|\operatorname{Cov}(B_{U_aV_a},W_a)|}
 {\sqrt{\operatorname{Var}W_a}}
 \le C_r\mathfrak M^2\frac{q_a^2}{a}.
 \tag{24.3}
\]
题定纯幂使右侧为 \(O(a^{2\Delta_\sigma-1})\to0\)。每个有限自旋
局部函数有精确 Walsh 展开，所以混合次数、mesh 依赖系数和局域
反项均已覆盖。这个定理只用固定 \(r\)，没有声称可直接外推到
增长范围。QR 在二次类中的更强几何范围保持不变。

### 24.2 与 CC 和完整应力的准确边界

同行 CC 已有一般非负偶多项式符号和有限正揭示下界；本批新增的是
固定范围的标准化上界，非上述一般符号。字面柱函数主证明无需
无限半空间条件乘积。采用另外标明的原条件乘积输入后，(24.3)
才同时成为 CC 平面条件协方差接口的上界。

这里的方差是普通自旋方差。OS pair Gram、保留向量范数、CS/SF
原 signed stress 仍各有不同待证义务。密集宏观二次探针、一般
非局域预测量、增长物理区域，以及全部平面条件协方差的方差
没有被排除。固定局域类的消失不证明 Gaussian 场。

### 24.3 正容量与定点新资料

原生簇能量的尝试可以用 augmented 二访公式控制未归一化的分子，
却缺少原生随机质量分母的下界。现有 augmented 一访质量不能
转为原生下界；原穿越路径仅有 \(N^{-1}\) 级能量，与额外两侧
幂界下所需 \(N^{-p}\)、\(p=2\Delta_\sigma>1\)，仍有幂次缺口。
准确充分目标继续是第 23 节的
\[
 E_{\mathrm{native}}\operatorname{Cap}_G(F;S)\ge cV.
 \tag{24.4}
\]
本次尝试未证明它，也没有新增一个宣称正下界的主稿。

[并发 blue 接收](../msg/batch18-concurrent-blue-intake.md)保留同行
已付的显式巨大观察半径和 \(o(q_R)\) 原源有限观察误差；相对恢复
仍不能变为正宏观幅度。[原始文献范围](../msg/batch18-primary-scope-check.md)
保留 local IIC、严格超临界 mixing、条件性 double-current 单端性
与 sourced-plus-vacuum 一访/二访的准确对象。定点已读结果不支付
(24.4)，也不构成对全部潜在文献路线的穷尽结论。

完整原题继续 OPEN。接续需要实际原生空间扩散／容量的新下界、
超出局域类的真实相关矩阵估计，或 SF/CS 中完整 signed 应力
消去与共同非零 Ward 幅度，不能靠重复上方截断或更换概率律闭合。

## 25. 第十九批：非局域普通 Gram 的准确度量

### 25.1 不丢弃实际行相关的方差下界

[NP4](plane-nonlocal-response.md)证明任意有限次数平面多项式在
同一原三维 NN 规格的任意 Gibbs 态中满足
\[
 \operatorname{Var}W\ge\frac{v_\beta}{2d}\sum_iE(D_iW)^2,
 \qquad v_\beta=\operatorname{sech}^2(6\beta).
 \tag{25.1}
\]
每次仅条件化一个有限颜色的全部三维外部，没有把平面边缘律
当作二维最近邻律。由此得到最高次数系数控制，允许低次反项；
不是对所有混合次数系数平方和的无范围下界。

对真实不重复无序点对，令 \(W_A=\sigma^TA\sigma/2\)，A 对称且
物理零对角，G 为端点上的实际二阶矩阵。NP12–15 给
\[
 \operatorname{Var}W_A\ge\frac{v_\beta}{4}\operatorname{tr}(AGA),
 \quad\Gamma_E\succeq\frac{v_\beta}{4}H_E,
 \quad H_E\succeq v_\beta I.
 \tag{25.2}
\]
H 的对角为 2，共端点条目为剩余两点的 G，其余为零。QR 先前的
无范围系数下界仍有效；新增的是保留真实行相关的 Loewner 度量。
完整 n 点 pair sum 的下界为
\(v_\beta[(n-2)V_S+n]/4\)，\(V_S=E(\sum_S\sigma_i)^2\)。
因此有实际平面磁化率的改善，尚无保证足够的临界渐近。

### 25.2 原 signed covector 与对角限制

对同一原态 \(Z\in L^2\)，\(r_e=\operatorname{Cov}(Z,\sigma_i\sigma_j)\)。
NP20–25 给准确普通投影及其上界
\[
 \|\Pi_E(Z-EZ)\|_2^2=r^T\Gamma_E^{-1}r
 \le\frac4{v_\beta}r^TH_E^{-1}r
 =\frac1{v_\beta}\langle R,T_E^{-1}R\rangle_F,
 \quad T_EA=P_E(GA+AG)/2.
 \tag{25.3}
\]
符号必须保留，不能把 PL 的逐项上界直接放进逆矩阵。
完整点对集合的物理零对角约束给
\[
 \langle R,T_0^{-1}R\rangle_F
 =\sum_{kl}\frac{2|\widehat R_{kl}|^2}{\lambda_k+\lambda_l}
   -b^TQ^{-1}b,
 \quad Q=D^*T_G^{-1}D,\quad b=D^*T_G^{-1}R.
 \tag{25.4}
\]
这里 \(\lambda_k\) 是实际 G 的特征值，D 嵌入物理坐标对角。
特征值以和出现；Gaussian pair 的乘积并非这个度量。

若 (25.3) 的右侧在原 mesh 上趋零，则整个指定二次探针类的
标准化响应趋零；大的上界并不推出响应下界。同行 PV 已有的
\(\Pi_E E[Z\mid\mathcal P]=\Pi_EZ\) 和准确预测误差保持原归属。
尚需控制 \(\|E[Z\mid\mathcal P]-EZ-\Pi_E(Z-EZ)\|_2\)，才能从
二次类推进到完整 plane predictor。有限次数导数界本身没有这个
统一逼近结论，也不提供全无限平面算子的有界逆。

### 25.3 current 预算不能替代原 OS covector

[SI](../msg/batch19-stress-intake.md)接收同行 FC/TG/RP 的准确原
current、固定删除矩阵与输出后验，保留 moving Hessian 和图类
边界。SI8–14 在 FC 允许的四环加四叶上给真实 pair OS Gram K
及同两点 Gaussian Gram；在显式向量上比值随有限耦合族无界。
因此 FC current 平均不保证整个耦合族统一的 Gaussian OS 支配。
旧 GG 已有的常数一失败没有被登记为新发现。

这个有限例子不处理原固定 \(\beta_c\)、不构造原 stress covector
的失败，也不否定原始联合问题。NP 的普通方差与该 OS Gram
仍是不同对象；site reflection 固定平面函数不提供从一般 bulk
OS 向量到这些函数的等距映射。SF16/CS33 需要保留原应力、源
导数和符号的实际预算，其支付仍待新的机制。

### 25.4 继续正幅度方向

当前同行接收与读深见 [concurrent intake](../msg/batch19-concurrent-intake.md)。
3.3.1 的新 SAC/QPE 说明在其明示 joint-collapse 条件下，全部
Gaussian 观察与原 bounded pool 之间可以留下正信息；不能从
该正差导出矛盾。原生 S、单 sourced 正支撑 T、augmented C
和 physical FK 的来源始终保持各自定义。

下一批正在研究实际原生 S 的占据/容量及空间分位数；未审草稿
不并入本批已付结果。第 23–24 节记录的是相应当时已读来源的
范围，并非后来全部同行原生定理的穷尽断言。需要继续定点读取
新 ND、NP、SPC 等准确原文，再判断新证明和重叠。

原正幅度目标 \(E\operatorname{Cap}_G(F;S)\ge cV\) 仍未在本批
证明。即便以后建立，也还需原固定幂、全实网格极限、全部矩、
完整 OS/聚类、光滑分离核与完整 Möbius/SCT 的联合论证。

## 26. 第二十批：原生质量事件与实际能量

### 26.1 直接在原生律中消去源势

[NSR2](native-spatial-response.md)使用原 sourced current 的完整
标记奇边分量 S、原非负源 w，\(F=Gw\)、\(V=w^TGw\)。令
\[
 c_w(S)=\operatorname{Cap}_G(F;S)/V,\quad
 \delta=(3V^2-E M_w^4)/(2V^2),\quad
 H_{xy}=2G_{xy}^2/(1+G_{xy}).
\]
同行新版 NP 的预测/hit 比较给 \(E c_w(S)\le\kappa=2\delta-\delta^2\)。
本批对任意非负确定 g 新得
\[
 \left(E_{Q_w}\sum_{x\in S}g_x\right)^2
 \le E c_w(S)\,g^THg\le\kappa g^THg.
 \tag{26.1}
\]
容量测试 \(b_x=g_x\mathbf1_{x\in S}/F_x\) 保留源因子，NP 的
augmented 二访上界和准确对角单访式才使其平均能量化为 H。
这里只用 \(S\subset C\) 来付上界；没有认同二者概率律、没有
把随机原生质量分母换成均值，也不要求源势下界。

H 的条目非负且对角为一，所以在非负测试锥上可取完整上确界。
不声明它对 signed 测试 PSD。仅有 \(G\lesssim(1+|x|)^{-p}\) 的
上包络时，(26.1) 给原生局部质量的 \(\sqrt\delta\) 界，不要求
匹配下包络或指定源形状；旧 NA/NT 的平方根数值因子本身仍是
既有结果。与 NT 精确记录密度结合的衰减边误差亦保留同一源。

### 26.2 两点函数上的确定费用

令 \(K_{xy}=G_{xy}^2\)、\(q_x=Q_w(x\in S)\)、\(r_x=F_x^2/V\)。
ND 的原条件补全给 \(Kq\ge r\)。将 (26.1) 用于 \(g=Kh\)，得到
\[
 (h\cdot r)^2\le E c_w(S)(Kh)^TH(Kh).
 \tag{26.2}
\]
有限图取 \(h_x=w_x/F_x\) 于正源支撑，其他点取零，则 \(h\cdot r=1\)，
因此 NSR3 给
\[
 E c_w(S)\ge[(Kh)^TH(Kh)]^{-1},\qquad
 \delta\ge\frac1{4h^TK^3h}.
 \tag{26.3}
\]
K 的三次方是普通矩阵乘积。无限域需支付实际非负卷积和；
三维红外 \(p=1\) 的主函数在远区产生对数问题，不能据此认定
有限或尺度一致的费用。有限图公式不把这个剩余义务隐藏起来。

### 26.3 同一 S 的局部化容量分位数

令 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、\(\lambda_R=(G*w_R)(0)\)、
\(\mathcal B_R=\sum_z e^{-|z|^2/(4R^2)}G(z)^2\)。NSR4 证明存在
固定 \(M,c,\eta>0\)，对全部充分大实 R 有
\[
 Q_{w_R}\left(S\subset Q_{MR},\quad
       c_{w_R}(S)\ge c\lambda_R^2/(R^3\mathcal B_R^3)\right)
       \ge\eta.
 \tag{26.4}
\]
CT 的完整 C 包含估计、单访正质量及二阶矩，联合 ND 的条件补全，
给 \(S\subset Q_{MR}\)、\(\sum_{x\in S}w_R(x)/\lambda_R
\ge c/\mathcal B_R\) 的固定正概率。随后 (26.1) 的试探能量具有
\(C R^3\mathcal B_R/\lambda_R^2\) 的均值上界。交入一个 Markov
能量事件即可得到 (26.4)，无需任何事件独立性。

CT6 的有限外图结论是校准后的未归一化逃逸质量；其源方差
\(V_{R,U}\) 在固定 R 时趋于原 \(V_R\)，才给无限律 CT9 概率。
FE/ID 的完整整数分量记录 TV 及可求和源混合，推送到原生记录。
NSR31 先对有限支撑有界记录函数积分，再取固定源极限，因此
条件期望没有借用一个未定义的无限配分比。最后才改变 R。

ND 的条件分位数机制、SPC 的 T 平均容量和 Gaussian 能量、
NA/NT 的数值 Binder 率明确是先例。新增范围为实际 S 的加权
源一致式、确定卷积接口和原全实尺度局部化容量事件。既有最佳
数值指数没有被声明改进；有限部分范围的新证明也不作全仓库
原创性穷尽声明。

### 26.4 剩余尺度缺额

额外两侧幂律 \(1<p<3/2\) 时，(26.4) 的水平为 \(R^{4p-6}\)，
端点 \(p=3/2\) 为 \(\log(2+R)^{-3}\)；这些已存数值率仍趋零。
第十八批记录的原生质量缺口现在已有合法的量化质量事件，但
它与实际源容量能量之间的尺度差额尚未消去。正概率不等于正
容量水平，不直接给原正非高斯幅度。

后续可攻击原生空间分散、能量的更强 same-law 控制，或第 25 节
仍保留的实际 source/stress covector。任何条件量缩小，都须
落实到原临界态、相同源和相同记录；不以状态标签、有限图
类比或不相干 Gibbs 律取代这一步。原完整联合问题继续 OPEN。


## 27. 第二十一批：原剪切字符与 reciprocal 源范数

### 27.1 原态空间切割

[SSH1–SSH30](stress-source-halforder.md)保留真实第三法向帽的 Q12、原中心化二次源和其原 OS Gram M。原边分为 E_L 与 E_L^out，边界自旋共享；每个 D_L 均要求 D_(L+1) 位于自由外盒内。单 vacuum HT 的边界律为 π_L(A)=Z_in(A)Z_out(A)/Z_0。完整 CF shear insertion 给有界内核 u_L；外物理源的 J_B,L=Z_out(A△B)/Z_out(A) 保留其原 G(B) 质量。

切向两个反射的负号与坐标交换的正号给实际剪切字符 χ。原物理 pairing 是 E_π[u_L J_B,L]；对复原源取正确共轭。字符投影只作用于边界参数，不改变原 source family 或 Gram。

### 27.2 原 OS quotient 的合法源映射

SSH13 的局部自旋代表
\[
\mathcal R_{L,h}(\sigma)=
\frac{\sum_Ah(A)Z_L^{\rm in}(A)\sigma_A}
     {\prod_{e\in E_L}(1+\tau\sigma_e)}
\]
严格满足原自旋期望等于边界 pairing。完整端点在 source 的反射另一侧，原 RP 因而给 null descent。实际源矩阵和费用为
\[
(C_L^\chi)_{jk}=E_{\pi_L}[\overline{J_{j,L}^\chi}J_{k,L}^\chi],\qquad
\mathfrak c_L=\|M^{+/2}C_L^\chi M^{+/2}\|_{\rm op}.
\tag{27.1}
\]
该定义可处理冗余、零空间与小 Gram 特征值，且不依赖生成族。准确展开中保留 Z_in(A)/(Z_0 Z_out(A)) 及两个真实 signed source numerators。有限性并非临界统一范数界。

### 27.3 环域补偿与所需衰减

原 vacuum 联合律给 K 与其 π 加权伴随。物理源在较大内盒外时，
\[
u_{L'}=K_{L,L'}u_L,\qquad J_L^\chi=K_{L,L'}^*J_{L'}^\chi.
\tag{27.2}
\]
记 χ 空间上的 K 范数为 η，则
\[
\|P_V\theta Q_x\|_\theta^2\le\kappa_\beta^2\mathfrak X_m,
\quad\mathfrak X_m=\left(\prod_j\eta_{L_j,L_{j+1}}\right)^2\mathfrak c_{L_m},
\quad\mathfrak c_{L_0}\le\mathfrak X_m.
\tag{27.3}
\]
每个环域只贡献一次收缩；把 K 与 K* 的估计再相乘会重复计数。η=0 时响应为零，无除零。原有限能量只给 η≤1−exp(−O(L³)) 和 c_L≤exp(O(L³))，未获得需要的多项式上界。

单帽的充分条件为 SSH29：对其所有原小 mesh、大固定 R、实际 retained source span 与所声称紧源族，统一有
\[
\sup_{x\ {
m in\ cap}}\mathfrak X_m(V,x)\le C L_m^{-6},\qquad L_m\asymp R/a.
\tag{27.4}
\]
于是局部投影 O(L_m^{-3}) 可支付帽内 O((R/a)^3) 个 raw 插入，得到 Q12 分量的统一范数；SF Gevrey amplitude 可和，保留 mode 数不另收费。(27.4) 仍未证明，也不是 SF16 的必要条件。

### 27.4 限序与后续

固定内盒、源和系数时，局部代表给 π_L 和 π_LJ_B,L 的原自由态极限，严格正分母由固定更大盒 minorization 保留。先取该外体积，再在无限原自旋态重证 null/range、形成有限 M 的伪逆，最后取原 a 和 R 限序。没有传递变秩伪逆或额外假设无限 HT tail-state 唯一性。

完整[独审](../msg/batch21-stress-source-review.md)与作者接收覆盖全部 SSH1–30，单盒 collar 已按真实零分母反例修正。同行 MCC48 只按已核查的边/三角单割点图范围接收；后续并发主稿没有凭提交标题被采用。下一步需要直接改善 (27.3) 的真实 χ 扇区与源范数，或原生容量的实际随机几何。完整张量、其他帽、四个源导数、共同 Ward 幅度和原非高斯共形联合问题继续 OPEN。


## 28. 第二十二批：确定性补全证书的消失与随机障碍

### 28.1 整个非负确定测试通道的上限

[NCO1–NCO35](native-capacity-next.md)使用第 26 节的原完整 Gaussian 源、实际原生奇边分量 S、K=G²、H=2G²/(1+G) 和 r_R=F_R²/V_R。令

\[
\mathfrak M_R=\sup_{h\ge0,\ 0<h\cdot r_R<\infty}
\frac{(h\cdot r_R)^2}{(Kh)^TH(Kh)}.
\tag{28.1}
\]

无穷分母时商为零。新 NCO5 在原态对全体确定性测试给

\[
\mathfrak M_R\le C\frac{\lambda_R^2}{R^3B_R^3}\longrightarrow0.
\tag{28.2}
\]

同行3.3.6 VO14/GO5 已有任意位置、任意有限支持的非负 observer 上界。新 Gaussian midpoint 恒等式给 Kr_R≥b_Rr_R，b_R=B_(R/2) 与 B_R 可比；以 a=Kh 代入旧上界，先单调截断再传无限非负和，得到 (28.2) 的尺度。此组合不宣称重新发现旧 observer 最优性。

若 B_R 发散，Gaussian 加权 Cauchy 给 λ_R²≤CR³B_R，右侧至多 C/B_R²；若 B_R 有限，则 G∈ℓ²，先固定空间截断再取 R 极限可得 λ_R/R^(3/2)→0。两者均趋零，不需 bubble 发散或幂律前提。额外 literal Coulomb 两侧界下，KHK 的每个核值甚至发散，每个非零非负 h 都有无限全空间能量。

(28.2) 只控制 (26.2)–(26.3) 这类容量下界证书的最优值。原生平均容量可能大得多；原始非高斯性未被否定。换成依赖 S 的测试必须重新处理实际 joint law，不能把它直接放入确定性不等式。

### 28.2 原生 confinement 的原源比较

对原有限 current 的完整标记奇边记录，物理 prior 正好消去 sourced-current 的两点 normalizer，剩余原权重含 Y_(Λ\S)/Y_Λ。原 GKS 插值给同一完整 S 的删域比率比较；逐记录求和得到

\[
Q_{\Lambda,w}(S\subset D)\le\frac{V_{D,w1_D}}{V_{\Lambda,w}}.
\tag{28.3}
\]

此有限 confinement 结果来自 unit-3 NCG，NCO 逐项重建并保留重复物理 marks 和零源情况。固定 R 先用原 full-lattice complete-record TV 传有界事件，再用自由删域相关的单调极限及可求和源，得到对每个确定无限 D 的 Q_R(S⊂D)≤V_R(D)/V_R。不要求所有随机删域 current 的 TV。

### 28.3 独立 walk 障碍与还需证明的下降

取每条有向 NN 跳跃 rate 为一的 walk，g=(-Δ)^(-1)。有限盒中按外出边数注入 Poisson 条 walk，避开有限集 A 的概率恰为 exp[-u cap_g(A)]；有限窗口 inclusion–exclusion 构造相应无限障碍边缘律 O^u。这是经典 interlacement 避集律的明确归一化，未作为新 walk 模型。

先固定原 native law，再条件于独立障碍、应用确定 D 的 (28.3)，最后积分，得到

\[
E_{Q_R}e^{-u\operatorname{cap}_g(S)}
\le\mathcal A_R(u):=\frac{\mathbb E V_R(\mathbb Z^3\setminus\mathcal O^u)}{V_R}\le1.
\tag{28.4}
\]

未通过局部障碍极限交换随机删域 Ising 协方差。若能证明固定 α>0、θ<1 下所有大实 R 满足 A_R(α/R)≤θ，便得 cap_g(S)≥cR 的固定正概率。原 G≤C g 的正电荷比较及 CT 包含事件将其传为

\[
Q_R(S\subset Q_{MR},\ c_R(S)\ge c\lambda_R/R^2)\ge\eta>0.
\tag{28.5}
\]

这两步都明确条件于尚未证明的 NCO29。常数容量水平还需 λ_R≥c_*R²；不能把它作为一般3D临界态的已证纯幂。右侧原 Ising 平均方差不能直接换成 killed-walk、Gaussian 条件方差或独立 site dilution。

### 28.4 一个有限反例的准确边界

原临界 NN 自旋在诱导直段 D_n 上有 G_D(0,n)=t_c^n，t_c≥1/5；同域 ambient killed walk 为 (6I−Adj)^(-1)，端点按 q^n 衰减，q=3−√8<1/5。因此所有域统一的逐点 G_D≤Cg_D 不成立，纯 massless 及有限正质量混合也不能修复这个逐点结论。

但同一直段满足

\[
G_{D_n}\preceq8\frac{1+t_c}{1-t_c}\,g_{D_n},
\tag{28.6}
\]

常数与 n 无关。因此该例不排除一般 PSD、同源方差或障碍平均比较。独审 R1 要求收窄初稿的过强措辞并补入此反向边界；修订全文已独审并由原作者完整接收。下一步应直接估计 (28.4) 的原同源方差，或寻求更强随机几何机制；第 27 节实际剪切条件亦保持未付。完整原问题继续 OPEN。


## 29. 第二十三批：同源 walk 方差的精确阶与原 Ising 比较

### 29.1 原障碍、完整源及全部实尺度

[WOV1–WOV31](walk-obstacle-variance.md)保留第 28 节的独立障碍律
\(\mathbb P(\mathcal O^u\cap A=\varnothing)=e^{-u\operatorname{cap}_g(A)}\)、
\(D^u=\mathbb Z^3\setminus\mathcal O^u\) 和每条有向 NN 边跳跃率一的 walk。
其总率为六，有限诱导域中 \(g_D=(6I-\operatorname{Adj}_D)^{-1}\) 保留 ambient exit diagonal；
离散时间 Green 为 \(6g\)，经典障碍强度对应 \(6u\)。
使用原完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，定义

\[
\mathcal W_R(u)=\mathbb E\, w_R^{\mathsf T}g_{D^u}w_R.
\tag{29.1}
\]

删除起点时 killed kernel 的该行、列为零，等价于自动限制同一个源。
源的两端、全部非对角和以及每个实数 \(R\ge1\) 均保留。已证

\[
\mathcal W_R(\alpha/R)\le CR^5\min\{1,\alpha^{-2}\}
\quad(R\ge1\text{ real},\ \alpha>0),
\tag{29.2}
\]

以及

\[
\mathcal W_R(\alpha/R)\ge cR^5\min\{1,\alpha^{-2}\}
\quad(R\ge1\text{ real},\ 0<\alpha\le R).
\tag{29.3}
\]

这些结论只涉及 walk covariance；未用 killed Gaussian 核替换原自由删域 Ising covariance。

### 29.2 完整行和的证明机制与大强度限定

固定 \(q=5/2\)，三维热核和 \(g(x)\asymp(1+|x|)^{-1}\) 给
\(\|g(X_t)\|_q\le C(1+t)^{-1/2}\)。对有限时段 range \(A_t\) 的占据试探电荷，
\(I_t=\int_0^t\int_0^t g(X_s-X_r)\,ds\,dr\) 满足
\(\operatorname{cap}_g(A_t)\ge t^2/I_t\)。
Minkowski 只用增量的分布，不假定不同增量独立，得到

\[
\|I_t\|_q\le Ct^{3/2},\qquad
\int_0^\infty E e^{-u\operatorname{cap}_g(A_t)}\,dt\le Cu^{-2}.
\tag{29.4}
\]

\(q<3\) 用于 Green 矩的局部可积性，\(q>2\) 用于时间尾可积性。
精确避集律把第二式识别为 averaged killed-Green 的行和；对称性给任意有限实源
\(|f^{\mathsf T}\mathbb E g_{D^u}f|\le Cu^{-2}\|f\|_2^2\)。
完整 Gaussian 满足 \(\|w_R\|_2^2\asymp R^3\)，无障碍二次型为 \(\asymp R^5\)，二者合成 (29.2)。
这是普通二次型控制，不是 trace 或原 OS stress Gram。

下界取 \(L=R/\max\{1,\alpha\}\ge1\)。
walk 在 \(cL^2\) 时段保持于半径 \(L\) 球内的概率有统一下界，
range 容量至多 \(CL\)，且 \(uL\le1\)；在该事件上完整两端 Gaussian 权重有统一下界。
当 \(\alpha>R\) 时此 \(L\ge1\) 机制不再适用。对所有 \(u>0\) 另有

\[
cR^3e^{-u/g(0)}
\le\mathcal W_R(u)
\le CR^3u^{-2}e^{-u/(2g(0))}.
\tag{29.5}
\]

因此固定 \(R\) 下不能把 (29.3) 的多项式下界延伸到全部 \(\alpha>R\)；
未声称精确的微观指数渐近。

### 29.3 原 Ising 的充分比较仍待证明

原 \(G,\lambda_R,V_R\) 及 \(V_R(D)\) 继续采用原临界自由态。
Gaussian 中点恒等式无条件给 \(V_R\ge cR^3\lambda_R\)，但不产生
\(\lambda_R\ge aR^2\)。WOV26–29 的充分假设是：存在 \(a>0\)，所有大实 \(R\)
满足该幅度下界；并存在无界 \(\mathcal J\subset[1,\infty)\)，使每个固定
\(\alpha\in\mathcal J\) 有有限 \(C_*(\alpha),R_0(\alpha)\)，对所有实
\(R\ge R_0(\alpha)\) 成立

\[
\mathbb E V_R(D^{\alpha/R})\le C_*(\alpha)\mathcal W_R(\alpha/R),
\qquad
\liminf_{\substack{\alpha\to\infty\\\alpha\in\mathcal J}}
\frac{C_*(\alpha)}{\alpha^2}=0.
\tag{29.6}
\]

由 (29.2) 得
\(\mathcal A_R(\alpha/R)\le(C/a)C_*(\alpha)/\alpha^2\)。
先用 liminf 条件选定一个使右端小于一的 \(\alpha\)，再取全部充分大实 \(R\)；
不令 \(\alpha=\alpha_R\)，也不要求 \(R_0(\alpha)\) 一致有界。
这才支付 NCO29。原 source prior 和完整 marked odd-edge current law 下，
NCO30–32 继而给固定 \(M,b,\eta>0\) 及实阈值 \(R_*\)，使

\[
Q_R(S\subset Q_{MR},\ c_R(S)\ge b)\ge\eta
\quad(R\ge R_*\text{ real}).
\tag{29.7}
\]

重复物理端点的原 marks 保留，未假定其奇边分量总是 singleton。
常数比较、或 \(C_*(\alpha)=O(\alpha^\gamma)\) 且 \(\gamma<2\)，都足以满足这项条件；
(29.6) 是充分而非必要条件。原平均 Ising 比较及幅度下界仍均未证，
故 (29.7) 和经既有 capacity-to-fourth-deficit 得到的非高斯幅度仍为条件性推论。

### 29.4 端点上界的明确局限与采用范围

原 GKS 先作域比较再平均，只给 WOV30 的合法上界证书

\[
\mathcal A_R(u)\le\mathcal P_R(u)
=\frac1{V_R}\sum_{x,y}w_R(x)w_R(y)G(x-y)
e^{-u\operatorname{cap}_g(\{x,y\})}.
\tag{29.8}
\]

二点概率电荷的最小能量给
\(\operatorname{cap}_g(\{x,y\})=2/[g(0)+g(x-y)]\)，也包含对角 singleton。
因此 \(e^{-2u/g(0)}\le\mathcal P_R(u)\le e^{-u/g(0)}\)，每个固定
\(\alpha>0\) 下 \(\mathcal P_R(\alpha/R)\to1\)。
该证书不能供给所需的固定收缩；它没有给实际 \(\mathcal A_R\) 趋于一的下界。
第 28.4 节的直段也只排除 entrywise 比较，不排除 (29.6) 或一般 PSD 路线。

本稿由 /root/native_route 和 /root 共同开发；
唯一非贡献者 /root/stress_route 已完整重建全部 WOV1–31，全文读取固定 NCO
并按实际所需深度核对 RI 原源，给初冻无修订 PASS。
作者已全文读回并接受 [291 LF 独审](../msg/batch23-walk-obstacle-review.md)，
不增加独审票，也未递归升级未读的祖先来源。
批次入口为 [报告](../output/batch-23.md)、[来源账](../input/batch23-source.json)
和[范围记录](../msg/review-batch23-scope.md)。
接续需控制 retained endpoints 之间实际 Ising correlation 的内域响应，
或寻找不依赖该幅度分支的原生几何机制；第 27 节原 signed stress、
共同 Ward 幅度及原题完整非高斯 OS/Möbius 联合命题继续 OPEN。


## 30. 第二十四批：表面积阶源费用与实际平面预测器

### 30.1 原 OS 源费用中的配分函数相消

[FSP1–33](folded-source-next.md)继续使用 SSH 的实际自由态、盒边界奇偶参考律与原 OS Gram。设 \(L\ge1\) 为整数，\(\tau=\tanh\beta\)，则

\[
 b_L=72L^2-72L+20,\qquad
 t_L=48L^2+16L+15,\qquad
 n_L=24L^2-16L+4.
 \tag{30.1}
\]

内部自旋积分把旧的体内函数化为边界函数 \(S_h=N_h/B_L\)。其平方范数以原边界边缘律积分；该边缘律含有的 \(B_L\) 与 exterior 配分函数，正好抵消 HT 参考律转换产生的对应因子。内部能量比较付 \(e^{2\beta b_L}\)，外部 collar 的奇偶树路由付 \(\tau^{-t_L}\)，得到

\[
 \|S_h\|_{L^2(\mu)}^2\le {\cal C}_L\|h\|_{\pi_L}^2,
 \qquad {\cal C}_L=e^{2\beta b_L}\tau^{-t_L}.
 \tag{30.2}
\]

原 OS Cauchy–Schwarz 使完整源映射满足 Gram 不等式，因而在原零空间商上得到

\[
 \mathfrak c_L(V,x)\le{\cal C}_L
 \le \exp\{[144\beta+79|\log\tau|]L^2\}.
 \tag{30.3}
\]

不需要先假定原 Gram 的最小特征值下界，也不额外付 \(\pi_{\min}^{-1}\)。有限盒必须保留完整 exterior collar；该 collar 可接触反射面，内盒仍位于正半空间。表面积估计适用于主稿指定的 site 与 bond reflection；后面的平面条件分解只用于 site reflection。固定内盒后可取外体积极限，先通过有界代表元和 Gram 不等式，再在极限中取商，不交换奇异伪逆与极限。

### 30.2 真实 annular channel 的收缩尚不足以给幂衰减

同一内外奇偶路由为实际 channel 给出

\[
 K_{L,L'}(b,a)\ge\varepsilon_L
 =2^{-(24L^2-16L+3)}\tau^{72L^2+18}>0.
 \tag{30.4}
\]

保留真实 \(\pi_{L'}K=\pi_L\) 与源的伴随输运，有

\[
 \eta_{L,L'}\le1-\varepsilon_L,\qquad
 \mathfrak c_L\le\eta_{L,L'}^2\mathfrak c_{L'}.
 \tag{30.5}
\]

每个 annulus 仅计一次。沿 dyadic 尺度，\(\varepsilon_L\) 可求和，故这些显式保证相乘仍为正；不能由严格单步收缩自动获得任意幂衰减。实际剪切所需条件仍为

\[
 \left(\prod_{j=0}^{m-1}\eta_{L_j,L_{j+1}}\right)^2
 \mathfrak c_{L_m}(V,x)\le C L_m^{-6}.
 \tag{30.6}
\]

原容量上界的 \(L^3\) 因子和非对角组合因子保持不变；(30.3)–(30.5) 尚未支付 (30.6)。

### 30.3 实际平面源的完整预测器和反射补偿

在 site reflection 的实际折叠律下，条件于 \(D=\{q^2=1\}\)，两核 \(q,t\) 独立；半空间边加倍，平面内部边只计一次。原 OS 空间可用对物理平面自旋的条件期望实现。对 NP 的中心化 \(F=2Q_UQ_V\)，全平面预测器是 \(v=E(F-EF\mid\sigma_P)\)。

以下密度表示专用于非零非负重复源 \(w=\widetilde w\)，即 \(F=2Q_w^2\)。同行 FCS 的真实源分量律及其 exterior 被明确保留：删除 \(C\cup\theta C\) 后，还必须加入正的反射补偿边。该新 exterior 上不能继续使用原条件半空间乘积分解。以 \(\pi_P\) 为原物理平面边缘律、\(\pi_P^w\) 为相应源倾斜平面律、\(z_w=E Q_w^2\)，FSP21–22 给

\[
 v=2z_w\left(\frac{d\pi_P^w}{d\pi_P}-1\right),\qquad
 \|v\|_2^2=4z_w^2\chi^2(\pi_P^w\Vert\pi_P),
 \tag{30.7}
\]

以及对有限不同平面点对族 \(E\)，

\[
 \|\Pi_Ev\|_2^2=4z_w^2\,\delta g^T\Gamma_E^{-1}\delta g.
 \tag{30.8}
\]

\(\delta g\) 保留“删除损失加反射补偿”的原带符号和；\(z_w\) 不是 SSH 的 OS Gram。这里的 FCS 来源结论均有明确归属，FSP 的新增连接是其与完整预测器及有限核误差的关系。

### 30.4 有限核误差已经支付，两个真实余项仍在

有限实验首先使用实际 \(D\) 边缘律的限制，再按正确有限自由 \(q,t\) 核采样。用极端边界单调耦合控制指定支持上的失配，并用有界 Bayes 风险比较，可得

\[
 \|v_T-\widehat v_{R,T}\|_2^2
 \le {\cal E}_{R,F,T}
 :=8B\sum_x\alpha_x(F)m_R(x)
       +8B^2\min\left\{1,\sum_{z\in T}m_R(z)\right\}.
 \tag{30.9}
\]

这里 \(B\) 是 \(|F|\) 的上界，\(\alpha_x(F)\) 是单自旋翻转的有界变化量，\(m_R\) 是原临界有限体积 plus 磁化；\(\widehat v\) 在原 \(\pi_P\) 下重新中心化。对尺度为 \(a\)、系数 \(ca^{3-\Delta}f(ax)\) 的指定局部源与平面观测集，FSP29 给充分误差

\[
 {\cal E}_{R,F,T}\le C a^{-(4\Delta+2)}M(r),
 \qquad M(r)\downarrow0.
 \tag{30.10}
\]

因此可为所有实 \(a\downarrow0\) 选取 \(r(a)\) 使误差趋零；未推出任何多项式半径或临界衰减率。正交投影还直接给

\[
 (r_E-\widehat r_E)^T\Gamma_E^{-1}(r_E-\widehat r_E)
 \le{\cal E}_{R,F,T},
 \tag{30.11}
\]

无须用错误的谱底下界替换原度量。另一方面，\(\delta_T^2=\|v-v_T\|_2^2\) 的全平面观测尾，以及 \(\|(I-\Pi_E)\widehat v_{R,T}\|_2^2\) 的二次观测外余项仍未支付。固定源的 martingale 收敛不能直接给随源尺度变化的一致尾界。FSP32 的密度 \(L^p\) 控制也保留为额外前提。

本稿经唯一非贡献者 [完整独审](../msg/batch24-folded-source-review.md)；作者已完整读取并接受全部 682 LF 审票，初冻无需数学修订。主稿首尾两处状态变化可逆恢复精确数学冻结，记录于[来源账](../input/batch24-source.json)。[报告](../output/batch-24.md)和[采用范围](../msg/review-batch24-scope.md)区分新证明、同行直接输入、论文陈述核对与未递归重读的祖先。原应力平方预算、Ward 幅度、非高斯幅度以及固定纯幂全实网格 OS/Möbius 联合问题继续 OPEN。


## 31. 第二十五批：按可能幂律校准的分数阶障碍

### 31.1 固定参数与正确的删域顺序

[FOC1–35](fractional-obstacle-calibration.md)选定

\[
1<p<\frac32,\qquad\nu=3-p,\qquad s=\nu/2.
\tag{31.1}
\]

\(p\) 是固定探测参数，尚无原 Ising 指数结论。每方向率一的三维 NN Laplacian 记作 \(A=-\Delta\)。全空间谱幂 \(A^s\) 产生对称有限总率 jump kernel

\[
q_s(z)=\frac{s}{\Gamma(1-s)}\int_0^\infty
p_t^{\rm NN}(z)t^{-1-s}\,dt\quad(z\ne0),
\qquad\rho_s=\sum_{z\ne0}q_s(z)<\infty.
\tag{31.2}
\]

主稿自足证明 \(g_s(x)\asymp_p(1+|x|)^{-p}\)、\(q_s(z)\asymp_p|z|^{-3-\nu}\) 及 \(\sup_xp_t^{(s)}(x)\le C_p(1+t)^{-3/\nu}\)。小时间 jump 积分使用额外的 Poisson 至少跳 \(|z|_1\) 次估计，保留一个可积的 \(t\) 因子。经典 semigroup 和 weighted interlacement 构造有明确归属；一维或二维文献公式未替代三维核证明。

有限 \(U\) 中的 generator 是已经构造的 \((A^s)_U\)，其 exit rate 为 \(\kappa_U(x)=\sum_{y\notin U}q_s(x-y)>0\)。它通常不同于 \((A_U)^s\)。在每点以强度 \(u\kappa_U(x)\) 启动独立 killed paths，平衡电荷恒等式给精确避集概率。固定有限测试集后令 \(U\uparrow\mathbb Z^3\)，得到独立障碍边缘律

\[
\mathbb P(\mathcal O_s^u\cap E=\varnothing)
=e^{-u\operatorname{cap}_{g_s}(E)}.
\tag{31.3}
\]

这里 capacity 用非负概率电荷的最小能量定义。embedded walk 的访问 Green 为 \(\rho_sg_s\)，weighted equilibrium 的 vertex mass 恰好消去该因子；(31.3) 中无需再乘 \(\rho_s\)。

### 31.2 同一个完整源的上界和匹配下界

对 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，取 \(D_s^u=\mathbb Z^3\setminus\mathcal O_s^u\)，并令 \(g_{s,D}\) 为全空间长跳 walk 离开 \(D\) 时被杀死的 Green 核。精确路径公式为

\[
W_{s,R}(u)=\int_0^\infty\sum_x w_R(x)
E_x\!\left[w_R(X_t)e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}\right]dt.
\tag{31.4}
\]

二阶 Green 矩与占据能量满足

\[
E g_s(X_t)^2\le C_p(1+t)^{-2p/\nu},\quad
\|I_t\|_2\le C_pt^{2-p/\nu},\quad
\int_0^\infty E e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}dt
\le C_pu^{-\nu/p}.
\tag{31.5}
\]

\(2p<3\) 用于空间求和，\(p<\nu\) 用于时间对积分，\(2p>\nu\) 用于最后时间尾积分。Minkowski 无需不同时间增量独立。与无障碍 \(R^{6-p}\) 方差合成，得到所有实 \(R\ge1\)、\(\alpha>0\) 的

\[
W_{s,R}(\alpha/R^p)
\le C_pR^{6-p}\min\{1,\alpha^{-\nu/p}\}.
\tag{31.6}
\]

若 \(0<\alpha\le R^p\)，取 \(L=R\min\{1,\alpha^{-1/p}\}\ge1\)。大跳 Poisson 概率与截断小跳鞅的最大值估计，使 walk 在 \(c_pL^\nu\) 时间内留在半径 \(L\) 球中的概率有固定正下界；此时容量至多 \(C_pL^p\)、\(uL^p\le1\)，两端原 Gaussian 权重也有正下界。因此

\[
W_{s,R}(\alpha/R^p)
\ge c_pR^{6-p}\min\{1,\alpha^{-\nu/p}\}
\quad(0<\alpha\le R^p).
\tag{31.7}
\]

不将该下界延伸到低于格距的 \(L<1\)。所有 \(u>0\) 另有 \(W_{s,R}(u)\le C_pR^3u^{-\nu/p}e^{-u/(2g_s(0))}\)，没有声称微观指数渐近最优。

### 31.3 与原 NN Ising 的精确联系及未付输入

原 Ising covariance、Gaussian 源、ordered marks 和完整 marked odd-edge 分量 \(S\) 均不改变。确定性删域 NCO 比较先在原模型证明，再对独立障碍条件化，给

\[
E_{Q_R}e^{-u\operatorname{cap}_{g_s}(S)}
\le\mathcal A_R^{(p)}(u)
:=\frac{E V_R^{\rm Ising}(D_s^u)}{V_R}\le1.
\tag{31.8}
\]

这里保留端点之间的 covariance 仍是自由 NN Ising，并未改为 fractional 模型。构造障碍的局部弱极限未被用作无限 Ising covariance 的连续性论据。

条件性非高斯方向需要两个独立的实际输入组：

\[
G(x)\le C_0(1+|x|)^{-p},\qquad
\lambda_R\ge aR^{3-p}\quad(R\text{ sufficiently large real}),
\tag{31.9}
\]

以及某个固定 \(\alpha>0\)、\(0<\theta<1\) 下

\[
\mathcal A_R^{(p)}(\alpha/R^p)\le\theta
\quad(R\text{ sufficiently large real}).
\tag{31.10}
\]

原 Gaussian 恒等式无条件给 \(V_R\asymp R^3\lambda_R\)。在 (31.9) 下，非负电荷能量比较给 \(\operatorname{cap}_G(E)\ge c\operatorname{cap}_{g_s}(E)\)；这不是 signed PSD order。在 \(E\subset Q_{MR}\) 上进一步有

\[
c_R(E)\ge c_{p,C_0,M}\frac{\lambda_R}{R^3}
\operatorname{cap}_{g_s}(E).
\tag{31.11}
\]

令 \(b=\log(1/\theta)/(2\alpha)\)，(31.8)–(31.10) 使原 \(Q_R\) 下容量大于 \(bR^p\) 的概率至少 \(1-\sqrt\theta\)。再用 CT/NSR 的原律全实尺度 containment，先取一个固定足够大 \(M\)，可得固定 \(c,\eta>0\) 的原生事件

\[
Q_R(S\subset Q_{MR},\ c_R(S)\ge c)\ge\eta.
\tag{31.12}
\]

NSR6–7 的 \(E c_R(S)\le2\delta_R-\delta_R^2\) 随后给条件性正第四缺额。这里没有把 \(S\) 与 augmented component 视为同一律，也未据此构造尚不存在的场极限或交换混合矩。

(31.10) 的一项充分但尚未证明的输入是：在无界允许强度集合上，对每个固定 \(\alpha\) 及全部充分大实 \(R\)，

\[
E V_R^{\rm Ising}(D_s^{\alpha/R^p})
\le C_*(\alpha)W_{s,R}(\alpha/R^p),\qquad
\liminf_{\alpha\to\infty}C_*(\alpha)\alpha^{-\nu/p}=0.
\tag{31.13}
\]

先从 liminf 选择一个强度，再取相应全实尺度尾部；不令强度随 \(R\) 偷换。原 Ising 的 (31.9)、(31.10) 或 (31.13) 均未付。

本稿作者 /root 已全文接收 [436 LF 唯一非贡献者独审](../msg/batch25-fractional-obstacle-review.md)，初冻无数学修订；状态版只改两处接收信息，可逆恢复完整冻结。[来源账](../input/batch25-source.json)、[范围记录](../msg/review-batch25-scope.md)与[报告](../output/batch-25.md)保留 NCO/NSR/CT 直接读深及两份 primary 的确切范围，不递归升级祖先审查。接续集中于原相关性响应与原生几何；第 30 节应力缺口及完整非高斯 OS/Möbius 题面继续 OPEN。


## 32. 第二十六批：原源 Gram 能量的实际均匀温度积分

### 32.1 原齐次态、完整源与两个阈值分支

[IT1–30](native-temperature-response.md)保持 \(\mu_\beta^{\mathrm f}\) 为原三维最近邻、零外场、齐次 interaction \(\beta\) 的无限自由态，\(0\le\beta\le\beta_c\)。固定每个实 \(R\ge1\)，在全部温度处使用完全相同的源

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad U_R=\sum_xw_R(x)\sigma_x,
\quad V_\beta=E_\beta U_R^2,
\quad D_\beta=-\kappa_{4,\beta}(U_R,U_R,U_R,U_R),
\quad\varepsilon_\beta=D_\beta/V_\beta^2.
\tag{32.1}
\]

源在每个固定 \(R\) 有界，所有相关矩有限；中间温度不重新归一化或永久截掉 Gaussian 尾部。固定 \(0<\beta_*\le\beta_c\)，以星号表示终点值。存在与 \(R,\beta_*\) 无关的正常数，使所有允许 \(0\le h\le\beta_*\) 满足

\[
\boxed{
\frac{V_{\beta_*-h}}{V_*}
\le\max\left\{
\sqrt{\frac{\varepsilon_*}{\varepsilon_0}},\quad
\left[1+\frac{chV_*}{R^5\varepsilon_*^{2/3}}\right]^{-3/7}
\right\}.}
\tag{32.2}
\]

此处变化方向明确为 \(\beta_*\mapsto\beta_*-h\)，即齐次减小逆温度与每条边的 interaction。第一项是退出 small-deficit 区域的阈值分支；第二项来自在该区域内积分。不能把 max 改成 min。\(h=0\)、\(\beta_*-h=0\) 和阈值等号均包括。\(D_\beta>0\) 由实际 Gram 对角项证明，所有分母有定义；当 \(\varepsilon_*\ge\varepsilon_0\) 时第一项使结论成为合法的单调性上界。

### 32.2 已付的 source-fixed Gram 与原图能量

DSS Corollary 1.3 在同一个有限 ferromagnetic graph 上比较任意 signed external field 的 spin covariance 和零场值。固定非负源 \(U\)，在零场最大点取 field Hessian，得到普通 kernel

\[
K_U(i,j)=-\kappa_4(U,U,\sigma_i,\sigma_j)\succeq0,
\qquad K_U(i,i)=2F_i^2,\quad F_i=E(U\sigma_i).
\tag{32.3}
\]

另以两个固定点源应用同一 theorem，可得逐项 \(K_U(i,j)\ge0\)。这不是任意 pair-space coefficient 的 PSD。相应 unit Gram vectors 满足

\[
K_U(i,j)=2F_iF_j(n_i\cdot n_j),\quad0\le n_i\cdot n_j\le1,
\quad \operatorname{Cov}(U^2,\sigma_i\sigma_j)
=F_iF_j\|n_i-n_j\|^2.
\tag{32.4}
\]

重复 labels 保留；\(i=j\) 的 response 正好为零。取 \(q_i=w_R(i)F_\beta(i)/V_\beta\) 后，\(\sum_iq_i=1\)，真实全源 deficit 给 \(\|\sum_iq_in_i\|^2=\varepsilon_\beta/2\)。无限 Gram 通过固定源有限测试的 PSD 极限构造，Hilbert 向量和由 \(\sum_iq_i=1\) 绝对收敛。

令 \(F_\beta=G_\beta*w_R\)、\(\lambda_\beta=F_\beta(0)\)。原齐次协方差的正谱测度与 Gaussian Fourier 正性、cosh 恒等式给

\[
w_R(x)\lambda_\beta\le F_\beta(x)\le\lambda_\beta,
\qquad V_\beta\asymp R^3\lambda_\beta.
\tag{32.5}
\]

在 \(Q_R=[-\lfloor R\rfloor,\lfloor R\rfloor]^3\cap\mathbb Z^3\) 上有 \(q_i\ge cR^{-3}\)，所以非负 Gram 双和受 \(C\varepsilon_\beta R^6\) 控制。反射边界的有限图 heat kernel 满足 \(p_t^Q(i,j)\le C[(1+t)^{-3/2}+R^{-3}]\)。在时间 \(t=M\varepsilon_\beta^{2/3}R^2\) 用有限 spatial spectral calculus，得到

\[
\sum_{\{i,j\}\in E_R}\|n_i-n_j\|^2
\ge cR\varepsilon_\beta^{-2/3}
\quad(0<\varepsilon_\beta\le\varepsilon_0),
\tag{32.6}
\]

其中 \(E_R\) 是 \(Q_R\) 内无向最近邻边。没有 killed exterior diagonal，没有漏掉边方向因子，也没有假设 \(t\ge1\) 或 Gram rank 有限。由原 source platform 和 (32.4) 得真实 coupling response

\[
T_\beta:=\sum_{\{i,j\}\in E_R}
\operatorname{Cov}_\beta^{\mathrm f}(U_R^2,\sigma_i\sigma_j)
\ge c\lambda_\beta^2R\varepsilon_\beta^{-2/3}
\ge\frac{cV_\beta^{10/3}}{R^5D_\beta^{2/3}}
\quad(0<\varepsilon_\beta\le\varepsilon_0).
\tag{32.7}
\]

NH/GE 的开发归属保留，主稿完整重现了以上必要 Gram 与 spatial 证明。这里源仍覆盖全格点，只有 coupling insertion 限制在 \(E_R\)。

### 32.3 用原未归一化 deficit 积分，无无限体积导数

CJN Theorem 1 适用于包括重复 labels 在内的有限零场 pair-interaction Ising。对同一正源求和再过固定源自由盒极限，得到

\[
0<D_\beta\le D_*\qquad(0\le\beta\le\beta_*).
\tag{32.8}
\]

这只比较未归一化 \(D\)；\(\varepsilon_\beta\) 没有被声称单调。在有限自由盒先对 \(V_\beta^\Lambda\) 作 Gibbs differentiation，GKS 使各无向边 covariance 非负；仅保留 \(E_R\)，沿 \([a,b]\) 积分后再令外盒趋于无穷。固定 \(R\) 时有限 response sum 由 \(2|E_R|\|w_R\|_1^2\) 支配，给

\[
V_b-V_a\ge\int_a^bT_s\,ds.
\tag{32.9}
\]

外体积极限没有穿过全部无限边导数，也不需要 \(V_\beta\) 绝对连续。若 \(V_a>(D_*/\varepsilon_0)^{1/2}\)，GKS 的 \(V\) 单调性与 (32.8) 保证 \([a,\beta_*]\) 全段处在 small-deficit 区域。(32.7)–(32.9) 因而在所有子区间给 \(V_v-V_u\ge c(R^5D_*^{2/3})^{-1}\int_u^vV_s^{10/3}ds\)。

对正的单调函数，通过 partition、\(y^{-10/3}\) 的单调性及 almost-everywhere continuity，得到

\[
V_a^{-7/3}\ge V_*^{-7/3}
+\frac{c(\beta_*-a)}{R^5D_*^{2/3}}.
\tag{32.10}
\]

分割证明保留 jumps 与 singular variation。若 \(V_a\) 已降到阈值以下，则用 (32.2) 的第一项；否则 (32.10) 给第二项。

给定固定 \(0<\theta<1\)，允许的严格下降条件为

\[
\varepsilon_*\le\theta^2\varepsilon_0,
\qquad h\ge C_\theta R^5\varepsilon_*^{2/3}/V_*,
\qquad0\le h\le\beta_*.
\tag{32.11}
\]

满足这些条件才有 \(V_{\beta_*-h}\le\theta V_*\)。一般温度与尺度下，存在这样的 \(h\) 不是自动结论。若在原临界态另有固定 \(a>0\) 的 \(\lambda_{\beta_c,R}\ge aR^2\) 对全部充分大实 \(R\) 成立，并另有 \(\varepsilon_{\beta_c,R}\to0\)，可选择

\[
h_R=C_\theta R^5\varepsilon_{\beta_c,R}^{2/3}/V_{\beta_c,R}
\le C_{\theta,a}\varepsilon_{\beta_c,R}^{2/3},
\tag{32.12}
\]

最终满足 \(h_R\le\beta_c\) 与其余 threshold 条件。这仍是幅度及 small-deficit 两项额外前提下的结论。所有固定源外体积极限先完成，才变动全部实 \(R\)；不需要 growing \(R\) 的统一外体积逼近阈值，也未据此证明原场的全实网格极限。

### 32.4 真正的下一步仍在原相关障碍响应

(32.2) 付出了有限齐次减耦合响应，但尚未建立它与 NCO/WOV/FOC 相关随机删除的任何比较。原 source platform (32.5) 使用平移不变性；successively punctured graphs 不自动具备同一相对下界。实际 star deletion 还使用删除顶点后域中的 surviving-neighbor pairs，这些不是 (32.7) 的原图最近邻边，Gram vectors、\(F_i\) 与其 normalizer 都随剩余图变化。不能乘一个 one-site obstacle probability 就得到真实剩余域响应。

后续需要控制同一个完整 Gaussian 源在实际 joint obstacle geometry 下的剩余域 response，或证明一个保留正确归一化和域律的温度—障碍比较。原 NCO29/FOC7、正容量、非高斯正幅度及第 30 节 signed stress 预算均未因 (32.2) 自动解决。

本稿经唯一非贡献者 /root/batch24_integration 全文核对全部 IT1–30、三个数学 scratch 共 528 LF 与旧 GE review 206 LF，给初冻无数学修订 PASS；作者 /root/native_response_continuation 已实际全文接收 298 LF 审票。DSS/CJN 采用范围、开发归属及非递归来源边界见[来源账](../input/batch26-source.json)、[范围记录](../msg/review-batch26-scope.md)、[报告](../output/batch-26.md)与[完整独审](../msg/batch26-native-temperature-review.md)。作者接收和导航整合不增加票数，原始固定纯幂、全部 Schwartz 混合矩、非高斯 OS/Möbius 联合题面继续 OPEN。


## 33. 第二十七批：实际相关障碍的连续累计响应测度

### 33.1 原临界诱导域、固定探针与完整源

[ORM1–23](obstacle-response-measure.md)中 \(G_D(x,y)\) 始终是原 \(\mathbb Z^3\) 最近邻、零外场、单位耦合 Ising 在 \(\beta_c\) 的诱导子图自由协方差，按有限自由盒递增极限定义；任一端点不在 \(D\) 时扩为零。固定非负非零 \(w\in\ell^1(\mathbb Z^3)\)，记

\[
V_w(D)=\sum_{x,y\in D}w_xw_yG_D(x,y),\quad
V_w=V_w(\mathbb Z^3),\quad
\mathcal V_w(u)=E V_w(\mathbb Z^3\setminus\mathcal O^u),
\quad A_w(u)=\mathcal V_w(u)/V_w .
\tag{33.1}
\]

对角项保证 \(0<\sum_xw_x^2\le V_w\le\|w\|_1^2\)。源非负用于正响应及单调求和，不能省略。每个实 \(R\ge1\) 的全部 Gaussian 源 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 均在范围内。

核 \(k(x-y)\) 固定、对称、非负、平移不变，其有限限制严格正定，\(\gamma=k(0)\in(0,\infty)\)。容量采用非负概率电荷的最小能量倒数，空集容量为零。另明确假设存在独立探针边缘律，对每个 \(u\ge0\) 和有限 \(E\) 满足

\[
P(\mathcal O^u\cap E=\varnothing)=e^{-u\operatorname{cap}_k(E)}.
\tag{33.2}
\]

这项存在性没有由一般正定核自动推出。已付普通 walk 与每个固定允许分数阶探针提供实例；分数阶改变的是独立探针，Ising 相互作用仍为原最近邻。证明不需共同的无限强度轨迹过程。

固定有限窗口 \(J\)，避集律经有限 inclusion–exclusion 确定完整二进制法则，独立强度的集合并给有限 union semigroup。其非负跳率 \(\nu_J(T)\)、\(T\ne\varnothing\)，满足

\[
\sum_{T:T\cap E\ne\varnothing}\nu_J(T)=\operatorname{cap}_k(E),
\qquad
(\mathcal L_J f)(D)=\sum_{T\ne\varnothing}\nu_J(T)
[f(D\setminus T)-f(D)].
\tag{33.3}
\]

这里 \(E\subseteq J\)，总率为 \(\operatorname{cap}_k(J)<\infty\)。Ising 自由体积为 \(J\)，障碍律则是原无限探针在 \(J\) 的限制；跳跃是其实际相关集合。

对有限 \(D\subseteq J\)，按真实跳率累加删除损失，分为至少一个端点被删的部分 \(H_J(D)\)，及两端仍保留时真实自由协方差下降的部分 \(R_J(D)\ge0\)。有序对和重复端点保留，精确两点容量给

\[
c_k(x,y)=\frac{2}{\gamma+k(x-y)}\in[\gamma^{-1},2\gamma^{-1}],
\quad
H_J(D)=\sum_{x,y\in D}w_xw_yG_D(x,y)c_k(x,y),
\quad
-\mathcal L_J V_w=H_J+R_J .
\tag{33.4}
\]

当 \(x=y\) 时容量为 \(1/\gamma\)，只计一次端点删除，保留对角响应为零。取实际障碍均值后，有限体积满足 \(-\mathcal V_{w,J}'=\mathcal H_{w,J}+\mathcal R_{w,J}\)，其中 \(\mathcal R_{w,J}\ge0\)。

### 33.2 临界零磁化支付所有确定性域的固定源逼近

设 \(J_N=[-N,N]^3\cap\mathbb Z^3\)，\(m_N(x)=\langle\sigma_x\rangle^+_{J_N,\beta_c}\) 为原完整盒的 plus 磁化。仅采用 ADS 已建立的 \(m^*(\beta_c)=0\)，故每个固定 \(x\) 有 \(m_N(x)\to0\)，未采用速率。有限单调 heat-bath 耦合控制条件边界场，随后只在非负 plus 场下用 GKS 比较，得到对每个确定性 \(D\) 和 \(x,y\in D\cap J_N\)

\[
0\le G_D(x,y)-G_{D\cap J_N}(x,y)
\le2[m_N(x)+m_N(y)].
\tag{33.5}
\]

由 \(S_w=\sum_xw_x\)、\(t_N(w)=\sum_{x\notin J_N}w_x\)，得

\[
0\le V_w(D)-V_w(D\cap J_N)\le E_N(w),
\quad
E_N(w)=2S_wt_N(w)+4S_w\sum_{x\in J_N}w_xm_N(x)\longrightarrow0.
\tag{33.6}
\]

这是选择障碍分布之前、对所有确定性诱导域一致的 cylinder 逼近，给出可测性。它保持原临界耦合和自由态；每个 \(w\) 固定后用 \(\ell^1\) 支配收敛。对不断增长的 Gaussian 宽度，没有指定共同物理截断、增长阶或归一化误差速率。

在相同强度的同一无限障碍边缘律下比较各自由体积，\(\mathcal V_{w,J_N}\uparrow\mathcal V_w\)、\(\mathcal H_{w,J_N}\uparrow\mathcal H_w\)，且

\[
\sup_{u\ge0}|\mathcal V_w(u)-\mathcal V_{w,J_N}(u)|\le E_N(w),
\qquad
\sup_{u\ge0}|\mathcal H_w(u)-\mathcal H_{w,J_N}(u)|
\le2E_N(w)/\gamma.
\tag{33.7}
\]

每个有限期望是有限避集指数和，因此一致极限连续。不同强度之间无需预先构造共同无限随机过程。

### 33.3 先积分实际保留端点响应，再取体积极限

有限体积先定义

\[
\mathcal I_{w,J_N}(u)=\int_0^u\mathcal R_{w,J_N}(t)\,dt
=V_w(J_N)-\mathcal V_{w,J_N}(u)-\int_0^u\mathcal H_{w,J_N}(t)\,dt .
\tag{33.8}
\]

对每个有限强度上界 \(U\)，(33.6)–(33.7) 给

\[
\mathcal I_w(u):=V_w-\mathcal V_w(u)-\int_0^u\mathcal H_w(t)\,dt,
\qquad
\sup_{0\le u\le U}|\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
\le(2+2U/\gamma)E_N(w).
\tag{33.9}
\]

因此 \(\mathcal I_w\) 连续、非减、\(\mathcal I_w(0)=0\)，且 \(0\le\mathcal I_w(u)\le V_w\)。相应 \(d\mathcal I_w\) 为 \([0,\infty)\) 上非负有限 Lebesgue–Stieltjes 测度，无原点原子或有限正强度原子，总质量至多 \(V_w\)。有限响应测度 \(\mathcal R_{w,J_N}(u)\,du\) 在每个紧强度区间上弱收敛到它。

瞬时 \(R_{J_N}(D)\)、\(\mathcal R_{w,J_N}\) 和跳率均没有被要求随 \(N\) 单调；也没有穿过体积极限的导数。极限测度可以含奇异连续部分，绝对连续性和逐点密度极限均未证明。

无穷体积端点项仍满足 \(\mathcal V_w(u)/\gamma\le\mathcal H_w(u)\le2\mathcal V_w(u)/\gamma\)。于是精确误差为

\[
\boxed{\quad
0\le1-A_w(u)-\frac{\mathcal I_w(u)}{V_w}
=\frac1{V_w}\int_0^u\mathcal H_w(t)\,dt
\le\frac{2u}{\gamma}\quad(u\ge0).
\quad}
\tag{33.10}
\]

### 33.4 实际局部响应与尚未付出的正质量

上述响应含有明确的有限原模型积分。对 \(D\subseteq J\) 的实际删除跳 \(T\)，令 \(C=D\setminus T\)、\(B=D\cap T\)，只把 \(C\) 与 \(B\) 间的原 NN 边的 interaction 设为 \(t\beta_c\)、\(0\le t\le1\)，其余内部边保持 \(\beta_c\)，记相应零场律为 \(\langle\cdot\rangle_{D,t}\)。则

\[
R_J(D)=\beta_c\sum_{T\ne\varnothing}\nu_J(T)
\int_0^1\sum_{\substack{\{x,y\}\ {\rm NN}\\x\in C,\ y\in B}}
\operatorname{Cov}_{D,t}
\left(\left[\sum_{a\in C}w_a\sigma_a\right]^2,\sigma_x\sigma_y\right)\,dt .
\tag{33.11}
\]

无向跨边只计一次；GKS 保证每个加权响应非负，重复 labels 保留。这里图、跨边和保留源均随真实相关删除事件变化。第 32 节的齐次温度 covariance 或全域 source platform，尚未与这些非齐次、变化中的图及源建立下界比较。

完成每个固定源的以上构造后，才让全部实 \(R\to\infty\)。对完整 \(w_R\)、固定同一 \(k\) 及任意预定 \(u_R>0\)、\(u_R\to0\)，(33.10) 给

\[
\liminf_{R\to\infty}\frac{\mathcal I_{w_R}(u_R)}{V_{w_R}}
=\liminf_{R\to\infty}[1-A_{w_R}(u_R)].
\tag{33.12}
\]

不要求强度单调，也不改成整数子列。普通探针取固定 \(\alpha>0\) 的 \(\alpha/R\)；分数阶先固定 \(1<p<3/2\)、其探针及 \(\alpha>0\)，再取 \(\alpha/R^p\)。固定核保证 \(\gamma\) 不随尺度变化。

若存在固定 \(\delta>0\)，使全部充分大实 \(R\) 上 \(\mathcal I_{w_R}(u_R)/V_{w_R}\ge\delta\)，便有 \(A_{w_R}(u_R)\le1-\delta\)。反之，若固定 \(0<\theta<1\) 的 \(A_{w_R}(u_R)\le\theta\) 对全部充分大实 \(R\) 成立，则该响应质量至少 \(1-\theta-2u_R/\gamma\)，最终至少 \((1-\theta)/2\)。这些等价条件没有证明正 liminf 本身。

结合已付 NCO 的确定性删域比较，ORM23 保持原有序 marks、重复物理 marks、完整奇边分量 \(S\) 与原归一化，给 \(E_{Q_R}e^{-u\operatorname{cap}_k(S)}\le A_{w_R}(u)\)。把探针容量分位数转成原生加权容量，仍需 NCO/FOC 另列的源幅度；分数阶还需相应点态幂律输入。严格正响应、正非高斯幅度及 signed stress 预算均未由这一响应重写支付。

作者 /root 明示 /root/stress_route 的先行贡献；唯一非贡献者 /root/batch25_integration 全文核对 255 LF 数学冻结并给 scoped PASS，无数学 R1，作者已实际全文接收 314 LF 审票。导航整合者已完整读取当前主稿、审票与两处可逆状态差异；这次接收不增加独审票。NCO/FOC 直接采用范围及 ADS 仅采用 critical zero-magnetization statement 的读取边界见[来源账](../input/batch27-source.json)、[范围记录](../msg/review-batch27-scope.md)、[报告](../output/batch-27.md)与[唯一完整独审](../msg/batch27-obstacle-response-review.md)，前批提交见[第 26 批发布记录](../output/publication-batch-26.json)。第 32 节的 \(\beta_*\mapsto\beta_*-h\) 统一称为减小逆温度（物理升温）／减耦合，即 decrease in inverse temperature / coupling attenuation；旧 “cooling／降温” 的方向措辞见[术语更正](../msg/temperature-terminology.md)，不改变数学内容、历史冻结或独审票数。 固定纯幂、全实网格、全部 Schwartz 混合矩、非高斯 OS/Möbius 原始联合命题继续 OPEN。


## 34. 第二十八批：iid 顶点稀释的真实均匀减耦合比较

### 34.1 六半边耦合与已归一化 tangent Jensen

[IID1–22](iid-dilution-calibration.md)保持原 \(\mathbb Z^3\) 最近邻、零外场、自由 Ising 律，\(0\le\beta\le\beta_c\)，以及同一个非负 \(w\in\ell^1\)。\(V_\beta(D;w)\) 是诱导顶点域 \(D\) 的实际方差，源只因实际顶点删除而变成 \(w\mathbf1_D\)；\(V_{\beta,\omega}(w)\) 则在全部格点保留原源，只有边 coupling 变为 \(\beta\mathbf1_{\{e\in\omega\}}\)。对 iid 顶点保留 \(D_q\) 与 iid 边保留 \(\omega_p\)，已证

\[
\boxed{\quad
\mathbb E V_\beta(D_q;w)
\le\mathbb E V_{\beta,\omega_{q^{1/3}}}(w)
\le V_{\operatorname{atanh}(q^{1/3}\tanh\beta)}(w),
\quad0\le q\le1.\quad}
\tag{34.1}
\]

每个外部样本图先以其自己的配分函数归一化，再求平均。边删模型中的孤立点仍贡献其原源对角项。\(w=0\)、\(q=0,1\) 及 \(\beta=0\) 均在 (34.1) 的范围内；后面的方差比只用于非零 Gaussian 源。

在全格点每个有向 NN 半边上独立取 \(H_{x,y}\sim{\rm Bernoulli}(r)\)，\(r=q^{1/6}\)，定义

\[
Z_x=\prod_{y\sim x}H_{x,y},\qquad
B_{\{x,y\}}=H_{x,y}H_{y,x}.
\tag{34.2}
\]

各顶点变量使用互不相交的六半边，故 \(Z_x\) 是 iid Bernoulli \(q\)；各无向边使用不相交的两半边，故 \(B_e\) 是 iid Bernoulli \(q^{1/3}\)。两场之间允许相关，但 \(Z_x=Z_y=1\) 必使 \(B_{\{x,y\}}=1\)。有限自由盒边界也保留原六半边定义。先把被删顶点作为零源、零耦合的孤立自旋嵌回盒子，再增加到 \(B\) 边并恢复非负全源，GKS 逐样本给 (34.1) 第一项。

对有限图某条边 \(e=\{i,j\}\)，在仅将此边置零的状态下令 \(a=\langle U_w^2\rangle_0\)、\(b=\langle U_w^2\sigma_i\sigma_j\rangle_0\)、\(r_0=\langle\sigma_i\sigma_j\rangle_0\)。实际归一化消去 cosh 因子，给

\[
V(t)=\frac{a+tb}{1+tr_0},\quad t=\tanh J_e,\qquad
V''(t)=-\frac{2r_0(b-ar_0)}{(1+tr_0)^3}\le0.
\tag{34.3}
\]

GKS 保证 \(r_0\ge0\)、\(b-ar_0\ge0\)，后者使用非负源平方的 spin-pair 展开；重复 labels 和常数对角项保留。对有限个独立随机 tangent 坐标逐次使用条件 Jensen，条件均值为固定的无条件均值，故

\[
\mathbb E V((T_e)_e)\le V((\mathbb E T_e)_e),
\qquad
\mathbb E T_e=p\tanh\beta.
\tag{34.4}
\]

这得到 \(\operatorname{atanh}(p\tanh\beta)\) 的齐次端点。单坐标凹性没有给任意相关坐标的联合凹性，也未把平均配分函数的比当成样本方差平均。

对每个固定外部样本和固定 \(w\)，有限自由盒的 pair correlations 经 GKS 取实际自由态极限。源尾的平方误差至多 \(2\|w\|_1\) 乘被截掉的 \(\ell^1\) 质量；所有样本方差不超过 \(\|w\|_1^2\)。可测性及 bounded convergence 允许再过 disorder 平均，完成全格点 (34.1)。每个固定 \(R\) 先完成这一 passage，没有要求随 Gaussian 宽度增长一致的外体积 cutoff。

### 34.2 完整 Gaussian 源与 IT 的两个阈值分支

固定每个实 \(R\ge1\) 和 \(0<\beta_*\le\beta_c\)，在所有温度处用完全相同的

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad U_R=\sum_xw_R(x)\sigma_x,
\quad V_*=\langle U_R^2\rangle_{\beta_*},\quad
D_*=-\kappa_{4,\beta_*}(U_R,U_R,U_R,U_R),
\quad\varepsilon_*=D_*/V_*^2,\quad
L_R=R^5\varepsilon_*^{2/3}/V_*.
\tag{34.5}
\]

IT 的固定源 Gram 对角论证给 \(D_*>0\)，所以 \(L_R>0\) 有定义。令

\[
A_R^{\rm iid}(u)=
\frac{\mathbb E V_{\beta_*}(D_{e^{-u}};w_R)}{V_*},
\qquad
h_{\beta_*}(u)=\beta_*-\operatorname{atanh}(e^{-u/3}\tanh\beta_*).
\tag{34.6}
\]

由 (34.1) 先比较到实际齐次自由态，再使用 IT3，得

\[
\boxed{\quad
A_R^{\rm iid}(u)\le
\max\left\{\sqrt{\frac{\varepsilon_*}{\varepsilon_0}},
\left[1+\frac{c\,h_{\beta_*}(u)}{L_R}\right]^{-3/7}\right\}
\quad(u\ge0).\quad}
\tag{34.7}
\]

这里 \(c,\varepsilon_0\) 是 IT 的常数，两个 max 分支不可删去。对有限 \(u\ge0\)，\(0\le h_{\beta_*}(u)<\beta_*\)，满足允许的减小逆温度范围；物理方向为升温／减耦合。\(u=0\) 给 \(A_R^{\rm iid}(0)=1\)。这个实际比较已经为 iid 顶点律支付，未延伸至相关障碍。

令 \(a_{\beta_*}=(\tanh\beta_*)e^{-1/3}/3>0\)。IID13–14 从 atanh 的积分给 \(h_{\beta_*}(u)\ge a_{\beta_*}u\) 对 \(0\le u\le1\) 成立。固定 \(0<\theta<1\)，以 IT4 的 \(C_\theta>0\) 定义 \(B_{\theta,\beta_*}=C_\theta/a_{\beta_*}\)。充分条件为

\[
\varepsilon_*\le\theta^2\varepsilon_0,\qquad
0<L_R\le B_{\theta,\beta_*}^{-1},\qquad
u_R=B_{\theta,\beta_*}L_R
\quad\Longrightarrow\quad A_R^{\rm iid}(u_R)\le\theta.
\tag{34.8}
\]

前三项是条件和强度选择，最后一项才是结论：它们给 \(u_R\le1\)、\(h_{\beta_*}(u_R)\ge C_\theta L_R\)，同时保留 \(h_{\beta_*}(u_R)<\beta_*\)。常数 \(a_{\beta_*}\) 不被声称在 \(\beta_*\downarrow0\) 时有统一正下界。

IT13 的 \(\lambda_*=\langle U_R\sigma_0\rangle_{\beta_*}\)、\(V_*\asymp R^3\lambda_*\) 给真实源尺度 \(L_R\asymp(R^2/\lambda_*)\varepsilon_*^{2/3}\)。仅有 \(\varepsilon_*\to0\) 未控制这一乘积。只有在另付原临界幅度 \(\lambda_{\beta_c,R}\ge aR^2\)（固定 \(a>0\)，全部充分大实 \(R\)）以及另假设 \(\varepsilon_{\beta_c,R}\to0\) 后，(34.8) 才最终满足，且 \(u_R=O_{\theta,\beta_c,a}(\varepsilon_{\beta_c,R}^{2/3})\)。这没有证明幂律、幅度或 small-deficit 前提。所有固定源 passage 完成后才变动全部实 \(R\)。

### 34.3 原临界有序源下的基数分位数

本节才固定 \(\beta_*=\beta_c\)、\(V_R=V_*\)。NCO 的原 \(Q_R\) 保持有序 marks prior \(w_R(a)w_R(b)G(a,b)/V_R\)、parity source \(\{a\}\triangle\{b\}\) 与完整 marked 奇边分量 \(S\)，包含重合物理 marks。对每个确定性 \(D\)，采用已付 NCO22 的 \(Q_R(S\subset D)\le V_{\beta_c}(D;w_R)/V_R\)，保留其原完整记录极限输入。独立采样 iid 顶点集，分别对 \(S\) 和 \(D\) 条件化，得到

\[
E_{Q_R}e^{-u|S|}
=E\,Q_R(S\subset D_{e^{-u}})
\le A_R^{\rm iid}(u).
\tag{34.9}
\]

任意可数无限 \(S\) 在 \(u>0\) 时也通过递减有限包含事件给零，\(u=0\) 的包含概率为一。没有把随机删域中的 current 律认作原 \(Q_R\)。

若 \(u>0\)、固定 \(0<\theta<1\) 且 \(A_R^{\rm iid}(u)\le\theta\)，则在 \(|S|\le\log(1/\theta)/(2u)\) 上指数至少 \(\sqrt\theta\)，故

\[
\boxed{\quad
Q_R\left\{|S|>\frac{\log(1/\theta)}{2u}\right\}
\ge1-\sqrt\theta.\quad}
\tag{34.10}
\]

取 (34.8) 允许的 \(u_R\) 时，基数门槛为 \(\log(1/\theta)/(2B_{\theta,\beta_c})\) 乘 \(V_R/(R^5\varepsilon_R^{2/3})\)。这一结论控制原记录的基数；源加权 Ising 容量 \(c_R(S)\) 还取决于几何和其能量分母，未由此获得固定正容量或改善的 Binder 指数。

### 34.4 普通 interlacement 的全局包含路径严格受阻

普通探针采用 NCO 的 \(g=(-\Delta)^{-1}\)，每条有向 NN 边跳率一，killed 算子对角仍为六。IID 的有限 harmonic charge 论证以非负概率电荷定义容量，并给对 \(f=1\) 于有限 \(A\) 的 Dirichlet 上界；能量为所有无向 NN 边上 \((f(x)-f(y))^2\) 的和，外部置零且每条边只计一次。

对全部实 \(L\ge1\)，用 \(Q_L=\{|x|_\infty\le\lfloor L\rfloor\}\) 和 \(f(x)=(1-\operatorname{dist}_\infty(x,Q_L)/L)_+\)。梯度至多 \(L^{-1}\)、相关边数至多 \(CL^3\)。先固定 \(Q_L\) 并通过有限概率电荷 simplex 上的能量一致收敛取 killed-box 极限，得

\[
\operatorname{cap}_g(Q_L)\le CL,\qquad |Q_L|\ge cL^3.
\tag{34.11}
\]

原无限障碍边缘律满足 \(P(\mathcal O^v\cap A=\varnothing)=e^{-v\operatorname{cap}_g(A)}\)。如果固定 \(0\le v<\infty\)、\(0<\rho<1\) 存在任意保持两边缘律的 coupling，使全格点 \(\mathcal O_{\rm iid}^{\rho}\subseteq\mathcal O^v\) 几乎必然成立，则必须有

\[
e^{-v\operatorname{cap}_g(Q_L)}
\le(1-\rho)^{|Q_L|}.
\tag{34.12}
\]

左侧至少 \(e^{-CvL}\)，右侧至多 \(e^{-c[-\log(1-\rho)]L^3}\)，对充分大 \(L\) 矛盾。密度 \(\rho=1\) 则已被有限强度下正的 singleton 避集概率排除。这排除的是普通 interlacement 全局包含任何固定正密度 iid 删除的所有 coupling，不只排除独立采样的 coupling。

因此只匹配一个顶点的保留概率，不能把 (34.1)–(34.10) 当作相关障碍响应。该反证并未排除特定源方差的直接比较或另付前提的有限窗口比较。第 33 节实际保留端点响应的正质量、NCO/FOC 所需严格下降、原生正容量和 signed stress 预算继续未付。

本稿由 /root 与 /root/native_response_continuation 贡献；唯一非贡献者 /root/batch24_integration 全文审查初冻 219 LF 及两份直接数学主源 IT/NCO 共 752 LF，给 scoped PASS、无数学 R1。主作者与 root 已分别实际全文接收 320 LF 审票；本次导航角色没有增加第二票。导航整合另实际全文读取最终 219 LF 主稿与两处状态差异，反向恢复精确数学冻结。来源的 author/reviewer 读深及未重审祖先边界见[来源账](../input/batch28-source.json)、[范围记录](../msg/review-batch28-scope.md)、[报告](../output/batch-28.md)、[唯一完整独审](../msg/batch28-iid-dilution-review.md)，前批真实发布见[第 27 批记录](../output/publication-batch-27.json)。固定纯幂、全实网格、全部 Schwartz 混合矩、非高斯 OS/Möbius 原始联合题面继续 OPEN。


## 35. 第二十九批：真实相关障碍的两份有限奇偶充分证书

### 35.1 原模型、完整源与精确有限匹配

[OP1–21](obstacle-parity-response.md)固定原 \(\mathbb Z^3\) 最近邻、零场、\(\beta_c\) 自由 Ising，所有幸存相互作用保持 \(\beta_c\)。源 \(w\ge0\) 非零且可和，包括所有实 \(R\ge1\) 的完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\)。定义

\[
V_w(D)=\sum_{x,y\in D}w_xw_yG_D^{\rm f}(x,y),\qquad
V_w=V_w(\mathbb Z^3),\qquad
A_w(u)=\frac{E V_w(\mathbb Z^3\setminus\mathcal O^u)}{V_w}.
\tag{35.1}
\]

原 \(V_w\ge\sum_xw_x^2>0\) 是全部归一化的分母；有限保留图上的源允许为零。选一个固定 ORM 合法探针：核 \(k\) 对称、非负、平移不变、有限限制严格正定，\(\gamma=k(0)\) 有限且为正，并另有与 Ising 独立的实际障碍律满足精确有限集避集式 \(P(\mathcal O^u\cap E=\varnothing)=e^{-u\operatorname{cap}_k(E)}\)。核的正定性本身不被当成障碍存在性证明。沿用 ORM 的连续累计保留响应

\[
0\le1-A_w(u)-\frac{\mathcal I_w(u)}{V_w}\le\frac{2u}{\gamma}.
\tag{35.2}
\]

有限 parity 定理归属 peer Ising 3.3.8 的 PM36，OP 在其实际归一化下重建所需部分。对有限自由图 \(E\)、\(K\subset E\)、\(H=E\setminus K\) 及非负源 \(z\)，保留删边的端点顶点。记 \(\varphi_H\) 为 cluster weight 二、edge parameter \(1-e^{-2\beta_c}\) 的 fresh free FK；其源平方是 \(\sum_C(\sum_{x\in C}z_x)^2\)，含全部有序 pair 与对角项。对于 parity 集 \(A\)，先将重复端点按模二消去，令 \(I_A^H\) 表示所有 FK 簇均为 \(A\)-even，\(g_A=\varphi_H I_A^H\)。精确 mixture 权重为

\[
q_K(B)=\frac{t_c^{|B|}g_{\partial B}}{Z_K}
       =P_E^\varnothing(\eta\cap K=B),\qquad
Z_K=\sum_{B\subset K}t_c^{|B|}g_{\partial B}\ge1,\quad
t_c=\tanh\beta_c.
\tag{35.3}
\]

这里 \(P_E^\varnothing\) 是原图无源 high-temperature vacuum。给定一个 fresh FK 配置，把所有 \(A\)-odd 簇的源质量列为 \(a_1,\ldots,a_{2r}\)，包括质量为零者，并取

\[
\mathfrak m_A(\omega;z)=
2\min_{\mathcal P\ {\rm perfect\ matching\ of}\ [2r]}
  \sum_{\{i,j\}\in\mathcal P}a_i a_j,\qquad
\mathcal M_K^E(z)=E_{\eta\sim P_E^\varnothing}
                 E_{\omega\sim\varphi_H}
                 \mathfrak m_{\partial(\eta\cap K)}(\omega;z).
\tag{35.4}
\]

无 odd 簇时成本为零；每个固定 \(E,K,z\) 下两次抽样独立。Increasing parity event 的有限 monotone coupling 给真实下界 \(0\le\mathcal M_K^E(z)\le V_E(z)-V_H(z)\)，不更换 \(Z_K\)、parity prior、fresh FK 图或源质量。其下界性允许成本为零而真实响应为正。

### 35.2 有限观察窗与原全格点 vacuum 的证书

对任意固定确定性有限 \(J\)，令 \(O=\mathcal O^u\cap J\)、\(K(O)\) 为所有接触 \(O\) 的原 NN bonds，\(z_O=w\mathbf1_{O^c}\)。删边图恰为原诱导图 \(O^c\) 加 \(O\) 上的孤立零源顶点。因此有限 parity 下界控制原图删去 \(O\) 后的真实保留端点响应。

固定有限 \(K(O)\) 的全格点 passage 先截成有限源，再取递增自由 FK 外体积极限。源支撑和 \(K(O)\) 端点的联合有限集合上的连接 partition 稳定，精确有限 \(B\subset K(O)\) 权重与 matching 成本随之收敛；最后恢复可和全源。原 vacuum 的局部边模式由同一个 \(q_K\) 极限识别。没有要求无穷 FK 簇不存在，也没有使用无穷 parity matching。

实际全障碍删除至少 \(O\) 中的顶点。丢掉非负 endpoint 项，再使用上述保留响应下界并在同一个实际障碍律下平均，得 OP4：

\[
1-A_w(u)\ge\frac{E\mathcal M_{K(O)}(z_O)}{V_w},\qquad
\frac{\mathcal I_w(u)}{V_w}
\ge\frac{E\mathcal M_{K(O)}(z_O)}{V_w}-\frac{2u}{\gamma}.
\tag{35.5}
\]

原全格点 vacuum 可独立于整个障碍采样；给定 \(O\)，fresh FK 使用其对应删图，并与该 vacuum 独立。这个真空律没有变成原有源 current \(Q_R\)。第一项界定实际总方差损失；第二项才扣去一次 ORM endpoint fee。两项都不需要令 \(J\to\infty\) 或通过随机删域协方差的增长窗口极限。

### 35.3 逐实际有限跳跃的 current-domain 证书

固定自由盒 \(J_N\)，保留 ORM 的真实非负 trace rates \(\nu_N(T)\)，\(\varnothing\ne T\subseteq J_N\)，其总率为 \(\operatorname{cap}_k(J_N)\)。这些是 rate measure，不能归一化成任选的概率 prior。在强度 \(s\) 时取实际 \(D=J_N\setminus\mathcal O^s\)；每次跳跃定义 \(B=D\cap T\)、\(C=D\setminus T\)、\(E_D\) 为 \(D\) 的原 NN 图、\(K_{D,T}\) 为 \(E_D\) 中接触 \(B\) 的全部 bonds，及 \(z_{D,T}=w\mathbf1_C\)。定义

\[
\mathcal B_{w,N}(u)=
\int_0^u E_D
\sum_{\varnothing\ne T\subseteq J_N}\nu_N(T)\,
\mathcal M_{K_{D,T}}^{E_D}(z_{D,T})\,ds.
\tag{35.6}
\]

每个 \(D,T\) 使用当时原保留图 \(E_D\) 的无源 vacuum，独立配上 \(E_D\setminus K_{D,T}\) 的 fresh free FK。此 vacuum 随保留图变化，不能沿用 (35.5) 的全格点 vacuum。源恰为本次保留端点的 \(z_{D,T}\)；若跳跃不碰 \(D\)、去掉全部源、或 parity 集为空，相应成本为零。所有有限图恒等式均允许空图和零源，未除以其可能为零的方差。

对同一个 \(D,T\)，删边后的孤立顶点零源，故 variance difference 正好是 \(\sum_{x,y\in C}w_xw_y[G_D(x,y)-G_C(x,y)]\)。有限 parity 下界、保留原 rates 的求和及有限时间积分给 \(0\le\mathcal B_{w,N}(u)\le\mathcal I_{w,J_N}(u)\)。采用同一个 ORM15/20 误差

\[
E_N(w)=2\|w\|_1\sum_{x\notin J_N}w_x
       +4\|w\|_1\sum_{x\in J_N}w_xm_N^+(x),
\tag{35.7}
\]

其中 \(m_N^+\) 为原临界 plus-box magnetization。于是 OP6 保持精确常数与方向：

\[
\mathcal I_w(u)\ge
\mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w),\qquad
1-A_w(u)\ge
\frac{[\mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w)]_+}{V_w}.
\tag{35.8}
\]

此处先给累计保留响应下界，再用 \(1-A_w\ge\mathcal I_w/V_w\)，没有第二次 endpoint fee。原临界 \(m_*=0\) 的既有输入给 \(E_N(w)\to0\) 对每个固定可和源成立，没有规定速率。只比较有限累计响应与无限累计量；没有把 matching cost、minimizer、trace rate 或 response density 逐点送入无限体积极限，没有证明 \(\mathcal B_{w,N}\) 随 \(N\) 单调，也没有把 ORM 的连续 Stieltjes 响应提升为绝对连续响应。

### 35.4 正下界仍是未付的充分前提

固定同一个 probe 与 \(\alpha>0\)，普通尺度取 \(u_R=\alpha/R\)；分数阶尺度则另固定 \(1<p<3/2\)，取 \(u_R=\alpha/R^p\)。OP20 需要存在固定 \(\delta>0\) 与确定性有限 \(N(R)\)，对全部充分大实 \(R\) 有

\[
\mathcal B_{w_R,N(R)}(u_R)
\ge\delta V_{w_R}
 +(2+2u_R/\gamma)E_{N(R)}(w_R).
\tag{35.9}
\]

这才给 \(\mathcal I_{w_R}(u_R)\ge\delta V_{w_R}\)、\(A_{w_R}(u_R)\le1-\delta\)。逐固定源的 \(E_N(w_R)\to0\) 可以为每个 \(R\) 选择满足指定误差容差的辅助有限 \(N(R)\)；它既不证明 (35.9) 的 matching 正下界，也不保证物理局域性、多项式 cutoff 或 \(R\) 一致收敛。固定正 \(\alpha,\delta\) 不能由随尺度退零的系数代替。

第一份证书同样须另证 \(E\mathcal M_{K(O)}(z_O)\) 的原方差阶正期望。目前两份均未取得这个输入。NCO/ORM 的原接口 \(E_{Q_R}e^{-u_R\operatorname{cap}_k(S)}\le A_{w_R}(u_R)\) 保持原有序 marks、重复物理标签、完整奇边分量与源归一化。即使将来由上述证书取得 probe-capacity 正分位数，NCO/FOC 的原生 source-amplitude 和 pointwise/comparison 前提也仍须分别支付。

### 35.5 两个范围障碍与审查接收

三点诱导路径 \(a-b-c\) 删除中点、源在两端时，原树的无源 high-temperature vacuum 为空，匹配成本为零，真实保留响应却为 \(2w_aw_c(\tanh\beta_c)^2>0\)。所以证书是充分下界，不能在所有有限诱导图上反向等价为真实响应。该有限路径不是原全格点 Gaussian 临界实验。

若可数无穷 odd 簇的质量 \(a_i\ge0\) 可和，则

\[
\inf_{\mathcal P\ {\rm perfect\ matching\ of}\ \mathbb N}
2\sum_{\{i,j\}\in\mathcal P}a_i a_j=0.
\tag{35.10}
\]

先把有限大质量项分别配给足够小的不同尾项，再任意匹配剩余尾项，成本可以压到 \(2\epsilon+\epsilon^2\)。这是下确界，未宣称总能达到零的最小值。零质量 odd 簇也必须保留。该确定性事实不证明实际障碍产生无穷多个 odd 簇，不证明随 parity law 和删图变化的有限窗成本趋零，更不否定实际累计响应有正质量。

主稿由 /root 完成；有限 parity theorem 归属 peer Ising 3.3.8，OC 的固定障碍代入与可数 matching 退化贡献归属 /root/native_response_continuation。唯一非贡献者 /root/batch25_integration 已全文独审，给 scoped PASS、无 R1，作者 /root 已实际全文接收 244 LF、Sections 1–11。本导航整合实际接收最终主稿 235 LF、审票 244 LF 与精确状态差异 35 LF，独立逆验只有 LF3/230 两段变化；不增加审票，也不把来源记录升级为新的祖先全文审查。见[第二十九批报告](../output/batch-29.md)、[唯一完整独审](../msg/batch29-obstacle-parity-review.md)、[来源账](../input/batch29-source.json)、[采用范围](../msg/review-batch29-scope.md)及真实[第二十八批发布记录](../output/publication-batch-28.json)。实际正响应、原生加权容量、固定纯幂、全实网格场极限与全部 Schwartz 混合矩、非高斯性、完整 OS（含 clustering）、分离点正则性及全部 admissible finite-image Möbius/SCT 协变仍 OPEN。


## 36. 第三十批：实际最小匹配下证书的衰减与独立 IT 来源附记

### 36.1 固定原模型、有限障碍及两个实际采样律

[MCD 主稿](matching-certificate-decay.md)固定原临界最近邻零场自由 Ising。有限图论证对每个固定有限 \(\beta>0\) 成立，原实验取 \(\beta=\beta_c\)；常数允许依赖 \(\beta\)，没有温度比较或 \(\beta\downarrow0\) 一致结论。取任意有限 \(O\subset\mathbb Z^3\)、\(D=O^c\)、全部接触 \(O\) 的原最近邻 bonds \(K(O)\)、\(H=E\setminus K(O)\)。图 \(H\) 包含实际诱导保留图及孤立的删除顶点；非负可和源 \(w\) 可为零，记 \(W=\sum_xw_x\)、\(z=w\mathbf1_D\)。

\(\eta\) 使用原全图的无源 high-temperature edge-bit vacuum；有限盒中的未归一化权重为 \(t^{|\eta|}\)、\(t=\tanh\beta\in(0,1)\)，再除以其自身配分函数。\(\omega\) 独立使用删图 \(H\) 上 \(p=1-e^{-2\beta}\)、\(q=2\) 的 fresh free FK。源只进入簇质量，不重加权任何采样律。该 vacuum 不是删图 \(H\) 的 vacuum，也不是原有序 marks 的 \(Q_R\)。

令 \(A=\partial(\eta\cap K(O))\)。全部 \(A\)-odd FK 簇数 \(N\) 有限且为偶数，即使存在无限 FK 簇仍然如此；对这些簇依次赋非负质量 \(a_i=\sum_{x\in C_i}z_x\)。所有 odd 簇均列入，零源质量者也不删除。定义

\[
\mathfrak m_A
=2\min_{\mathcal P\ {\rm perfect\ matching\ of}\ [N]}
  \sum_{\{i,j\}\in\mathcal P}a_i a_j,\qquad
\mathfrak m_\varnothing=0,\qquad
\mathcal C(O;w)=E_\eta E_\omega\,\mathfrak m_A.
\tag{36.1}
\]

peer Ising 3.3.8 的有限 parity 定理及 MCD 的固定源接续给

\[
0\le\mathcal C(O;w)
\le V_E(z)-V_H(z)\le V_E(w).
\tag{36.2}
\]

本批研究这个**下证书自身的上界**。(36.2) 不允许用 \(\mathcal C\) 的上界反向控制真实保留协方差损失。

### 36.2 混合 plaquette、保留标记与真实 odd 簇下尾

单位 plaquette 同时含至少一条 \(K(O)\) 边和一条 \(H\) 边时称为混合，记总数 \(M(O)\)。有限集合的坐标投影 Cauchy–Schwarz 估计给边界等周式；对 \(B=O\cup(O-e_1)\) 的 longitudinal/transverse bond 差分计数进一步给

\[
M(O)\ge2|O|^{2/3}\quad(O\ne\varnothing).
\tag{36.3}
\]

不要求障碍连通、稀疏或接近球形。每个混合 cycle 有位于保留域 \(D\) 的 \(K/H\) 转接标记，翻转整个 cycle 会改变该标记的 \(A\)-奇偶。相反，删除顶点 \(x\in O\) 的所有 incident bonds 都在 \(K(O)\)，原 vacuum 的偶度使其 \(A\)-奇偶恒为偶；不能把删除的零质量点当作免费的 odd 配对者。

有界冲突贪心选择给 \(m\ge c_{\rm geom}M(O)\) 个分离 cycle；其边集及所选标记的 FK 星分别不相交。有限原 vacuum 在固定 cycle-toggle orbit 上分解为独立 bit 权重，每个 bit 两个值的条件概率均至少

\[
a_\beta=\frac{t^4}{1+t^4}>0.
\tag{36.4}
\]

fresh FK 的单边条件关闭概率至少 \(e^{-2\beta}\)，度数至多六的保留标记全部 incident bonds 关闭的逐条件概率至少

\[
\delta_\beta=e^{-12\beta}.
\tag{36.5}
\]

FK 星之间不被假设独立。先对星逐条件迭代 Laplace 界，再使用 vacuum orbit 条件下的独立 parity bits，可令 \(J\) 为局部孤立 odd 标记数，得到 \(N\ge J\) 及

\[
P(N<b_\beta m)\le2e^{-c_\beta m},\qquad
b_\beta=\frac{a_\beta\delta_\beta}{4},\quad
c_\beta=\frac{a_\beta\delta_\beta}{16}.
\tag{36.6}
\]

这里原 vacuum 与 fresh FK 的实际独立采样使两次条件化兼容；MCD20 的同一尾界先对局部 \(J\) 成立，随后才用 \(N\ge J\)。

### 36.3 最小 matching 的平均比较与固定源自由体积

当 \(N\ge2\) 时，均匀随机 perfect matching 让每一对被匹配的概率为 \(1/(N-1)\)。最小成本不超过平均成本，所以

\[
\mathfrak m_A
\le\frac{(\sum_i a_i)^2-\sum_i a_i^2}{N-1}
\le\frac{W^2}{N-1};
\qquad
0\le\mathfrak m_A\le W^2\ \text{在所有 }N\text{ 下成立}.
\tag{36.7}
\]

\(N=0\) 按零成本处理，不出现分母问题；\(N=2\) 的第一步为等式。将 (36.6) 的好坏事件分开，并把有界小 \(m\) 吸收进固定 \(\beta\) 常数，得

\[
\mathcal C(O;w)
\le\frac{C_\beta W^2}{1+M(O)}
\le\frac{C'_\beta W^2}{1+|O|^{2/3}}.
\tag{36.8}
\]

\(O=\varnothing\) 或 \(W=0\) 时 \(\mathcal C=0\)，单独处理。为得到无限体积的实际律，先固定 \(O,K(O)\)、全部所选 cycle、标记星与可和源 \(w\)。原 vacuum 的固定 \(K\) 边际用有限 parity 多项式与自由 Ising moments 表示，分母含空项且至少为一，故固定边际有极限。fresh free FK 的固定边模式有极限；两个有限体积独立律的局部乘积边际使 \(J\) 的尾界通过。

本论证不对无限 vacuum 作 orbit 条件化，不假设全记录 total variation，也不把整个 odd 簇划分、\(N\) 或最小 matching 随有限盒逐点送入极限。极限中 \(A\) 仍有限，质量的可测性由有限路径见证与可数非负和保证；直接对完整源应用确定性 (36.7) 和局部尾界即得 (36.8)。障碍或源随尺度增长之前，须先完成这个固定 \(O,w\) passage。

### 36.4 已证明的实际退化与仍带额外前提的 Gaussian 结论

固定**同一个**非负可和源 \(w\)，对任意有限 \(O_n\)（无需嵌套），

\[
|O_n|\longrightarrow\infty
\quad\Longrightarrow\quad
\mathcal C(O_n;w)\longrightarrow0.
\tag{36.9}
\]

特别地，对确定性无限障碍 \(O\) 及穷尽有限窗口 \(J_n\)，\(O_n=O\cap J_n\) 给 (36.9)。这是实际原 vacuum、随删图正确变动的 fresh FK 与保留源 \(w\mathbf1_{O_n^c}\) 下的有限证书极限；它加强了上一批仅对抽象可数 masses 所作的 unrestricted matching 下确界提醒。它仍不排除选择有效的有限窗口，或取已合法有限窗口下界的上确界；也不证明真实保留响应消失。

对每个实 \(R\ge1\) 的完整 Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\)，一维和的积分估计逐坐标相乘给 \(W_R\le CR^3\)。以原全格点临界 \(V_R=V_E(w_R)>0\)，MCD26 为

\[
\frac{\mathcal C(O;w_R)}{V_R}
\le\min\left\{1,\frac{C_\beta R^6}{V_R(1+M(O))}\right\}
\le\min\left\{1,\frac{C'_\beta R^6}{V_R(1+|O|^{2/3})}\right\}.
\tag{36.10}
\]

若**另行给定**固定 \(a,b>0\)，并在全部充分大实 \(R\) 上同时满足

\[
V_R\ge aR^5,\qquad |O_R|\ge bR^2,
\tag{36.11}
\]

则 (36.10) 才推出

\[
\frac{\mathcal C(O_R;w_R)}{V_R}
\le C_{\beta,a,b}R^{-1/3}\longrightarrow0.
\tag{36.12}
\]

(36.11) 的两个前提均非本批证明；不能把 (36.9) 的固定源极限用于代付它们。这里没有 RI 障碍基数的概率估计、\(\alpha/R\) 强度结论、随机障碍的期望结论或随机律比较。MCD 没有取得 OP20 的正响应预算，也没有否定有限窗口的有效选择或真正响应路线。原 \(Q_R\) 的加权容量接口及其源幅度前提仍在原位置。

### 36.5 与 MCD 无依赖关系的 MS 来源采用

[MS 附记](../msg/it-monotonicity-source-addendum.md)为既有 IT24 的未归一化

\[
D_\beta=-\kappa_{4,\beta}(U_w,U_w,U_w,U_w)
\tag{36.13}
\]

耦合单调性补充 peer Ising 3.3.5 AM59 的完整有限图证明来源。有限铁磁耦合、零场、固定非负源和重复物理标签原样保留；证明处理 root-component current 的实际质量、偶 partition 项与 marked-block 平均，按 sign/monotonicity 交错归纳。固定可和 \(w\) 时用有界源 moments 将端点比较送入自由无限体积；对 Gaussian 源也是逐固定 \(R\) 先行，再取全部实尺度。

MS 不导出 \(D/V^2\) 的单调性，不通过无限体积交换导数，不提供随机障碍比较，不采用 AM22 的高阶 energy 应用，也不把新增 peer 有限证明的完整读取追认为旧 CJN/Shlosman 原文辅助步骤的完整审计。MS 不在 MCD 的数学前件中；MCD 的直接有限 parity 来源仍是 peer Ising 3.3.8 PM36。

MS 的唯一来源采用审票为 /root/batch24_integration 的 212 LF、Sections 1–14 scoped PASS；作者 /root 已实际全文读取并接受全部范围。仅 LF3 状态替换反演为原 72 LF 冻结。这是独立的来源采用审查，给 IT、IID、MCD 的新数学票数均为零。

### 36.6 审查、历史保留与原题状态

MCD 的形成作者为 /root/native_response_continuation；唯一非贡献者 /root 作完整 135 LF、Sections 1–9 scoped PASS，无 R1。审查非盲：root 曾提出调查方向并接收形成中的范围消息，但未提供该稿的形成证明、文本或修补。作者已实际全文接收该审票。本导航整合实际完整读取当前 MCD 288 LF、审票 135 LF、精确状态差异 80 LF，逆验仅 LF3/288 两段变化；又实际读取 MS 当前全部 72 LF、核其唯一状态更新及原 212 LF 来源审票的未变身份。导航不增加 MCD 票，也不把这次接收记成 PM36/AM59 或原 primary 的新全文阅读。

第二十九批历史字节保留。见[第三十批报告](../output/batch-30.md)、[MCD 唯一完整独审](../msg/batch30-matching-certificate-decay-review.md)、[MS 唯一来源独审](../msg/it-monotonicity-source-addendum-review.md)、[来源账](../input/batch30-source.json)、[采用范围](../msg/review-batch30-scope.md)及真实[第二十九批发布记录](../output/publication-batch-29.json)。实际正相关障碍响应、原生加权容量、固定纯幂、全实网格场律及全部 Schwartz 混合矩、非高斯性、完整标量 OS（含 clustering）、分离点正则性与全部 admissible finite-image Möbius/SCT 协变仍 OPEN。


## 37. 第三十一批：实际保留响应测度的局部正下分量

### 37.1 固定源、实际探针与完整测度结论

[LOR 主稿](local-obstacle-response-floor.md)沿用原临界最近邻零场自由 Ising、同一个非负非零 \(w\in\ell^1\)，以及满足 ORM 全部前提的固定探针 \(k\) 与实际相关避集律。\(V_w,A_w,\mathcal I_w\) 的定义和归一化不变；严格正定核本身不被用来替代障碍边缘律的存在前提。令

\[
e=e_1,\quad t=\tanh\beta_c,\quad
c_\beta=\frac{2t^2e^{-12\beta_c}}{1+t^2},\quad
c_2=\operatorname{cap}_k\{-e,e\},\quad
c_3=\operatorname{cap}_k\{-e,0,e\},\quad
\kappa_k=c_3-c_2,\quad
\mathcal L_e(w)=\sum_bw_{b-e}w_{b+e}\le\|w\|_2^2\le V_w.
\tag{37.1}
\]

新增结论是非负 Borel 测度意义的

\[
d\mathcal I_w(u)\ge
c_\beta\kappa_k\mathcal L_e(w)e^{-uc_3}\,du,
\qquad
\mathcal I_w(u)\ge
\frac{c_\beta\kappa_k}{c_3}(1-e^{-uc_3})\mathcal L_e(w).
\tag{37.2}
\]

若 \(\kappa_k\mathcal L_e(w)>0\)，每个正长度强度区间都有严格正保留质量；单点源的 \(\mathcal L_e(w)=0\) 也包括在公式内。因为 ORM 的 endpoint 损失非负，\(1-A_w(u)\ge\mathcal I_w(u)/V_w\)，这里没有额外 endpoint fee。减去 (37.2) 的连续原函数后，余项仍连续且单调；它可以有奇异连续测度，故本批没有证明整个响应绝对连续。

### 37.2 真实单边归一化、局部顺序与限序

peer 3.3.8 PM18–20 的单边公式在这里原样重建：为有限图 \(H\) 添加缺边 \(f=\{a,b\}\)，其新 FK 律在旧边上的密度为 \((1+t\mathbf1_{a\leftrightarrow b})/(1+t g_f)\)，其中 \(g_f=\varphi_H(a\leftrightarrow b)\)。实际方差增量中有非负直接合并项

\[
F_f^H(z)=\frac{2t}{1+t g_f}
\varphi_H[M_z(C_a)M_z(C_b);a\not\leftrightarrow b]
\le V_{H+f}(z)-V_H(z).
\tag{37.3}
\]

这是每个中间图自身已归一化的期望；没有一个共用 FK 样本替代全部图。对实际跳跃 \(D\to C=D\setminus T\)，始终保留源 \(z=w\mathbf1_C\)。先逐个处理删除中心 \(b\in D\cap T\)、两端 \(b\pm e\in C\)，依次恢复 \(\{b-e,b\}\)、\(\{b,b+e\}\)，其余缺边延后。每个中心在自己的首步仍孤立；pendant 边是独立 Bernoulli \(t\)，保留端点的 FK 隔离概率逐条件至少 \(e^{-12\beta_c}\)。所以每个选中的第二步贡献至少 \(c_\beta w_{b-e}w_{b+e}\)，其他增量非负。

对有限窗口的实际未归一化 trace rates，命中中心且避开两端的 rate 正好为 \(c_3-c_2=\kappa_k\)；当前整个三点仍保留的概率为 \(e^{-uc_3}\)。两者给有限响应 \(\mathcal R_{w,J_N}(u)\ge c_\beta\kappa_k e^{-uc_3}\mathcal L_{e,N}(w)\)。先在固定 \([u_0,u_1]\) 积分，再利用 ORM 的

\[
\sup_{0\le u\le U}|\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
\le(2+2U/\gamma)E_N(w),\qquad E_N(w)\to0
\tag{37.4}
\]

和 \(\mathcal L_{e,N}(w)\uparrow\mathcal L_e(w)\)，得到所有区间上的 (37.2)，继而得到完整 Borel 测度不等式。源和强度区间固定在先；没有增长尺度的误差速率，也没有点态响应密度的收敛或绝对连续性假设。

### 37.3 三点容量的约束与实际探针严格性

以 \(\gamma=k(0)\)、\(r=k(e)\)、\(q=k(2e)\)、\(a_k=\gamma+q\)，非负概率电荷的对称最小化给

\[
\kappa_k=
\frac{[a_k-2r]_+^2}{a_k(\gamma a_k-2r^2)}\ge0.
\tag{37.5}
\]

严格正定性保证分母为正，但不自动保证分子为正；当中心的无约束电荷为负时，不能拿全矩阵逆代替 simplex 最小化。一般 ORM 合法探针保留可能为零的系数。

普通 \(k=(-\Delta)^{-1}\) 及每个固定 \(1<p<3/2\) 的 \(k=(-\Delta)^{-(3-p)/2}\) 则有 \(\kappa_k>0\)。LOR 在实际 full-space finite-rate generator 下，从可积 Fourier multiplier 直接证明 \(k(x)\to0\)，并用 \(Q_s k=\delta_0\) 对 pair potential 作严格最大值论证，得到 \(2k(e)<\gamma+k(2e)\)。这不采用 Ising 点态幂律、walk-to-Ising 比较或参数端点一致性，也不改变原 Ising 最近邻边。

### 37.4 真正支付的范围与仍缺的宏观预算

对每个实 \(R\ge1\) 的未截断 Gaussian，

\[
\mathcal L_e(w_R)=e^{-1/R^2}\sum_be^{-|b|^2/R^2}\asymp R^3,
\qquad
\ell_R(u):=
\frac{c_\beta\kappa_k}{c_3}(1-e^{-uc_3})
\frac{\mathcal L_e(w_R)}{V_R}
\le c_\beta\kappa_k u.
\tag{37.6}
\]

故 \(\ell_R(u_R)\) 在普通 \(u_R=\alpha/R\) 或固定分数阶 \(u_R=\alpha/R^p\) 下趋零。这里上界约束的是刚得到的下界表达式，不是真实 \(\mathcal I_w\)、真实方差损失或全部逐边直接合并项。长距离簇源质量乘积仍未控制，ORM 所需固定宏观 \(\delta>0\) 尚未付清。

同一实际格点上，固定 \(w_{-e}w_e>0\)，取有限 \(O_n=J_n\setminus\{-e,e\}\)、\(z_n=w\mathbf1_{O_n^c}\)，先恢复孤立两边路径给真实保留损失至少 \(2t^2w_{-e}w_e\)。MCD 的同源 raw 最小 matching 证书却趋零，故不能与所有这种损失作统一正比例比较。这个例子不否定有效有限窗选择或原标度极限目标，且不作为 (37.2) 的前提。

作者 /root/batch25_integration 已实际全文接收唯一非贡献者 /root/native_response_continuation 的 235 LF scoped PASS，接受全部范围、无 R1。 直接来源和阅读深度保留在[来源账](../input/batch31-source.json)、[采用范围](../msg/review-batch31-scope.md)与[唯一审票](../msg/batch31-local-obstacle-response-review.md)。见[第三十一批报告](../output/batch-31.md)及真实[第三十批发布记录](../output/publication-batch-30.json)。本导航不增加审票。原生容量与源幅度、宏观非高斯性及完整原题继续 OPEN。


## 38. 第三十二批：实际普通障碍下，确定性窗口优化的平均 raw 证书仍衰减

### 38.1 额外幅度假设和准确的优化次序

[RWM 主稿](random-window-matching-decay.md)使用原临界最近邻零场自由 Ising 的完整 Gaussian \(w_R\)、原 \(V_R\) 及 MCD 定义的 \(\mathcal C(O;w_R)\)。后者始终先取原全图无源 vacuum，再独立取实际删图自身的 fresh FK；保留所有 odd 簇，包括零质量簇。障碍是普通 rate-one-per-directed-edge walk 的真实容量避集边缘律，\(P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)}\)、\(g=(-\Delta)^{-1}\)。这些律之间没有替换。

本批仍明确假设而未证明

\[
V_R\ge a_0R^{6-q}\quad\text{对所有充分大实 }R,
\qquad a_0>0,\quad 1\le q<4/3\text{ 固定}.
\tag{38.1}
\]

于是对每个固定 \(\alpha>0\)，在居中立方体 \(Q_N\) 和居中 Euclidean 球 \(B_N\) 的两个族上，

\[
\lim_{\substack{R\to\infty\\R\ {\rm real}}}
\max_{A\in\{Q,B\}}\sup_{N\ge1}
\frac{E_{\mathcal O}\mathcal C(\mathcal O^{\alpha/R}\cap A_N;w_R)}{V_R}=0.
\tag{38.2}
\]

这里 \(N\) 为确定性实半径，可随 \(R\) 改变；sup 在期望外。固定中心、两个指定形状族的范围保留，未把样本内择窗、任意形状或无界个窗口的并集加入结论。\(q\) 是 (38.1) 的幅度参数，与 FK 参数 2 无关。

### 38.2 实际概率输入已经支付

从 ordinary Fourier heat bound、概率电荷的加权 Cauchy–Schwarz 与有限 tent cutoff 得 \(cN\le\operatorname{cap}_g(A_N)\le CN\)。有限 killed equilibrium 的实际非负电荷极限给精确恒等式

\[
\operatorname{cap}_g(G)-\operatorname{cap}_g(F)
=\sum_{x\in G}e_G(x)P_x(H_F=\infty),\qquad F\subset G.
\tag{38.3}
\]

在距内窗至多 \(s\) 的点起步，三个独立坐标在时间 \(8s^2\) 的二、四阶矩和最大值不等式给至少 \(12^{-3}\) 的内向命中概率；整数最近邻距离层以因子 102 递增，得到一个显式 \(\eta>0\) 和两族均有效的薄壳界

\[
\operatorname{cap}_g(A_N)-\operatorname{cap}_g(A_{(1-\varepsilon)N})
\le CN(\varepsilon+N^{-1})^\eta.
\tag{38.4}
\]

这没有采用 Green 空间主项或连续容量极限。选 \(3q/2<r<b<2\)，从内窗开始的前 \(\lfloor N^b\rfloor\) 步，提前离窗概率由平方鞅最大值界控制；单点总访问次数的几何尾和有限首次访问时刻并集界，则使窗内至少 \(N^r\) 个不同访问点的失败概率 \(b_N(\varepsilon)\to0\)，且对所有充分大 \(N\) 一致。

在有限外盒 \(U\)，从每个点按实际未归一化外流率 \(u d_U^{\rm out}(x)\) 发出独立 Poisson 条 walk。命中有限 \(F\) 的轨迹均值恰为 \(u\operatorname{cap}_{g_U}(F)\)。先对命中内窗且具有上述访问点数的轨迹作 thinning，得到正而小的窗口迹概率上界；再固定 \(R,N,\lfloor N^b\rfloor\)，让 \(U\) 增大。只传递有限窗口二进制律，不需要整个轨迹空间的极限或擅自指定入窗分布。

### 38.3 三个尺度区域和不能推出的结论

MCD 与 (38.1) 给递减包络 \(\Phi_R(v)=\min\{1,K_0R^q/(1+v^{2/3})\}\)，另保留 \(\mathcal C(\varnothing)=0\)。对 \(N\le\delta R\) 用小命中概率；对 \(\delta R<N<TR\) 用薄壳界和实际大访问点数概率；对 \(N\ge TR\) 用同一障碍边缘律的嵌套限制及 \(\Phi_R\)，不假设 \(\mathcal C\) 随窗口单调。结果是

\[
\limsup_{R\to\infty}\max_A\sup_N
\frac{E\mathcal C(\mathcal O^{\alpha/R}\cap A_N;w_R)}{V_R}
\le C\alpha\delta+C\alpha T\varepsilon^\eta+e^{-c\alpha T}.
\tag{38.5}
\]

先取所有实 \(R\to\infty\)，再依次 \(\varepsilon\downarrow0\)、\(\delta\downarrow0\)、\(T\uparrow\infty\)。\(q<4/3\) 支付 \(3q/2<r<b<2\)；未证明端点命题为假。\(V_R\ge a_0R^5\) 只是特例，也仍是额外假设。

这个结论排除的是上述量词下的特定平均 raw 证书策略；真实保留协方差损失、ORM 响应测度及当前图上的完整逐边恢复贡献均没有得到衰减上界。它没有证明原生加权容量、幅度、宏观非高斯性或原场极限。本批已取得 /root/batch25_integration 的唯一完整非贡献者 scoped PASS，无数学 R1；两位形成作者 /root 与 /root/batch24_integration 已分别实际全文接收并接受全部范围。本导航及作者接收均不增加独审票。 形成共同作者为 /root 与 /root/batch24_integration；唯一完整非贡献者审稿人是 /root/batch25_integration。见[第三十二批报告](../output/batch-32.md)、[完整独审](../msg/batch32-random-window-matching-review.md)、[来源账](../input/batch32-source.json)、[采用范围](../msg/review-batch32-scope.md)及真实[第三十一批发布记录](../output/publication-batch-31.json)。原题继续 OPEN。


## 39. 第三十三批：实际单源交叠事件已转移，平均净补偿和原 native 响应仍待比较

### 39.1 完整几何上准确的概率密度

[AMT 主稿](actual-mark-event-transfer.md)保留原临界物理折叠 \(q=(\sigma-\theta\sigma)/2\)、\(r=(\sigma+\theta\sigma)/2\)。在完整几何 \(\omega=(D,\eta^q,\eta^t)\) 上，q 的半空间边、t 的半空间及至平面边取 \(2\beta_c\)，t 平面内部边取原 \(\beta_c\)，各计一次。固定有限源 \(w\ge0\) 至少有两个正权点；\(M_q,M_t\) 是同一源在各 sector 完整分量上的质量平方和。实际单源与同时双源 lift 的归一化分别为 \(z_q=EM_q\)、\(Z=EM_qM_t>0\)，另记 \(z_t=EM_t\)。

\[
\frac{dP_{qt}^{\,q}}{dP_q}(\omega,C)
=X=\frac{z_qM_t}{Z}
=\frac{M_t}{(1-\delta)z_t},
\qquad \delta=1-\frac{Z}{z_qz_t}\in[0,1).
\tag{39.1}
\]

X 可为零；未宣称反方向绝对连续。有限 allocation 的准确配分函数权满足 FKG；\(E(Q^2\mid D)\) 随 D 增，而 \(E(R^{2m}\mid D)\) 随 D 减，\(m=1,2\)。条件独立性、opposite FKG 与固定源 free-volume passage 给 \(EQ^2R^{2m}\le z_qER^{2m}\)。条件公平颜色的 Jensen 和非负物理 R 源四阶 Wick 界于是给

\[
E_{\mathbb B}M_qM_t^2
\le EQ^2R^4\le z_qER^4\le3z_qz_t^2,
\qquad E_qX=1,\qquad E_qX^2\le\frac3{(1-\delta)^2}.
\tag{39.2}
\]

没有对有符号物理 Q 源使用非负源 Wick 界。双源事件 E 的同几何存在型投影 \(B_E\) 是正质量完整 t 分量上的可数并，因而 Borel；求和 t 标记后用 Cauchy–Schwarz 得

\[
P_q(B_E)\ge\frac{(1-\delta)^2}{3}P_{qt}(E)^2.
\tag{39.3}
\]

这是对非恒定边缘偏置的实际支付；通常 \(B_E\) 不只依赖 C，所以不能条件于它后仍无代价使用仅按 C 条件化的 FCS exterior law。

### 39.2 条件慢平滑交叠，保留全部实数 mesh

本段仅在额外未证 H2 与混合平方 \(\delta_a\to0\) 下，固定 \(c>0\)、\(1/2<\Delta<3/4\)、非零 \(f\ge0\) 且 \(\operatorname{supp}f\Subset\{x_1>0\}\)。源为 \(ca^{3-\Delta}f(ax)\)。这不是为原题选择或证明了 c、Delta。AMJ 提供实际同时 lift 的 (2,2) 矩测度极限 \(k_-\otimes k_+\)，其中

\[
z_\pm=\tfrac12[Q(f,f)\pm Q(f,\theta f)],\qquad
k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}
\bigl(|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}\bigr).
\tag{39.4}
\]

H2 已包括 c，不另添 \(c^2\)。令 \(m_\pm(u)=\int k_\pm(u,v)\,dv\)，\(\ell=\int m_-m_+>0\)、\(b_0=\iint k_-k_+\ge\ell^2\)。\(4\Delta<3\) 支付所需 L2 可积性。对所标分量的归一化源测度，用平滑核定义实际交叠 Y；先在每个固定平滑尺度用有界连续矩测试，再选择一个足够慢的确定性 \(\epsilon(a)\downarrow0\)、\(\epsilon(a)/a\to\infty\)，使所有实 a 下的一、二阶矩分别趋于 \(\ell,b_0\)。二阶概率界与 (39.3) 给

\[
\liminf_{a\downarrow0}P_{qt,a}\{Y_{a,\epsilon(a)}\ge\ell/2\}
\ge\frac{\ell^2}{4b_0},\qquad
\liminf_{a\downarrow0}P_{q,a}(B_a)
\ge\frac{\ell^4}{48b_0^2}>0.
\tag{39.5}
\]

有限 mesh 的 q/t 源支持互斥；平滑尺度小于格距时 Y 恒零。存在型慢尺度不推出给定幂尺度、任意移动尺度或最近邻接触，也不识别整个联合几何 law 为独立 law。

### 39.3 合法有限净补偿反例与剩余正响应

主稿 AMT24 的十顶点最近邻反射对称诱导图，是一条八环加一对反射叶点。选 q 完整分量 \(C=\{c\}\)，平面观测 \(W=(\sigma_i+\sigma_j)^2\)。叶点精确积分只给常数，所以未补偿删除损失 \(d_W(C)=0\)。实际 FCS exterior 另加正 rung；四个二度点消元给 \(\kappa=\operatorname{arctanh}(\tanh^2\beta)>0\) 及

\[
G_h=\frac{\cosh(4\kappa)-1}{\cosh(4\kappa)+1+2e^{-2h}},
\qquad c_W(C)=2(G_\beta-G_0)>0.
\tag{39.6}
\]

标记事件在真实有限物理/FK law 下有正概率。故每个 \(\beta>0\) 的此有限例满足 \(d_W(C)-c_W(C)<0\)，但它不是原无限平均响应或原题的反例。

实际 FCS 路线需要的仍是原单 q 源 law 下 \(E_{\pi_q}(d_W-c_W)\) 的归一化正下界（AMT30）；原 Gaussian odd-current / ordinary 或 fractional 独立障碍路线则还需把 (39.5) 接到真实 \(\mathcal I_R/V_R\) 的比较（AMT32）。两套源、分量、耦合图与法不同，未被事件转移统一。连续交叠只控制 \(s<3-4\Delta<1\) 的能量，不支付 ordinary 1-capacity 或 fractional \(2\Delta>1\) 的成本；高阶能量期望发散也不证明 a.s. 发散或 capacity 为零。

本批唯一完整非贡献者独审由 /root 完成，scoped PASS、无数学 R1；唯一形成作者 /root/native_response_continuation 已实际全文接收 195 LF 审票及 254 LF handoff，接受全部范围。作者接收与本导航增加零张独审票。 见[第三十三批报告](../output/batch-33.md)、[完整独审](../msg/batch33-actual-mark-event-transfer-review.md)、[来源账](../input/batch33-source.json)、[采用范围](../msg/review-batch33-scope.md)和真实[第 32 批回执](../output/publication-batch-32.json)。原题的固定纯幂全 mesh 场与 Schwartz 混合矩、非高斯、完整 OS/clustering、光滑分离核、完整 Möbius/SCT 继续 OPEN。


## 40. 第三十四批：raw 匹配证书对全部有限障碍一致退零，真实响应方向不反转

### 40.1 原对象、原真空权重与统一估计

[UMT 主稿](uniform-matching-transfer.md)令 \(K(O)\) 为接触有限障碍 O 的全部最近邻边，\(H(O)=E\setminus K(O)\) 保留所有格点，\(z=w_R\mathbf1_{O^c}\)。对有限偶标记 A，\(m_A^H(\omega;z)\) 是全部 A-奇簇源质量的最小完美匹配成本，系数为 2；标记奇簇即使源质量为零仍保留。实际原 vacuum 在有限 K 上的边缘是

\[
q_K(B)=\frac{t^{|B|}\langle\sigma_{\partial B}\rangle_H^{\rm f}}
 {\sum_{B'\subset K}t^{|B'|}\langle\sigma_{\partial B'}\rangle_H^{\rm f}},
\quad B\subset K,\qquad t=\tanh\beta_c,
\quad \sum_Bq_K(B)=1.
\tag{40.1}
\]

分母至少为 1。固定有限 K 的自由体积极限先完成，不能对无限边集合写配分函数比。证书是 \(\mathcal C(O;w_R)=\sum_Bq_K(B)E_{\varphi_H}m_{\partial B}^H(z)\)，不是源偏置 current 的同名量。

UG41 对任意固定 spanning subgraph H 和有限偶 A 给

\[
\sup_H\sup_A\frac{E_{\varphi_H}m_A^H(w)}{G_E(w,w)}
\le\min\!\left\{1,
C_{\rm lin}m\lambda(w)+2M\epsilon(w)
 +\sqrt3\sqrt{e^{-\kappa m}+p_M/\zeta}\right\},
\tag{40.2}
\]

其中 \(\lambda=F_*^2/V\)、\(\epsilon=w_*W/V\)、\(F_*=\sup_x(G_Ew)(x)\)、\(W=\sum w\)、\(V=G_E(w,w)\)，m,M 是任意正整数。\(p_M=P(|C_0|>M)\downarrow0\) 是原全图临界 FK 簇基数尾；\(\tau=e^{-12\beta_c}\)、\(C_{\rm lin}=2/\tau\)、\(\zeta=\tau/4\)、\(\kappa=\tau(1-\log2)/4\)。

小标记端的线性 m 成本来自 PMB 的两个精确簇条件化、奇簇数倒数预算和分数标记计数。大标记端用顺序条件闭星产生单点奇簇，将大簇逐一配给它们；剩余成本由 \(2Mw_*W\) 控制。坏事件由实际 \(E(\sum_C M_w(C)^2)^2\le3V^2\) 支付。未假设 FK 星独立，也未将 matching 最小值视为 bond 单调量。固定有限源/标记先用连接分区稳定传递自由体积，再移除可和源截断，最后才取确定性 sup。

### 40.2 精确 Gaussian 转换和全部实尺度

PB 的 \(g_N(x)=e^{-|x|^2/N^2}\) 在 \(N=\sqrt2R\) 时精确等于本 unit 的 \(w_R\)，其 \(A_N^2\) 精确等于 \(V_R\)。通过经典红外界、临界唯一性与完整协方差的非负谱密度，Gaussian Poisson 公式给 \(F_*=\Gamma_N=\sum_xg_N(x)G_E(0,x)\)。Gaussian 自卷积的格点下界及红外积分给

\[
A_N^2\ge c_GN^3\Gamma_N,\qquad
\Gamma_N\le CN^2,\qquad
\lambda(g_N)\le C/N,\qquad
\epsilon(g_N)\le C'/\Gamma_N\longrightarrow0.
\tag{40.3}
\]

最后一步仅用临界 susceptibility 发散和 \(g_N\uparrow1\)，未添加发散速率或 Ising 位置空间幂律。对 (40.2) 在 m,M 取下确界定义 \(\delta_R\)；固定 m,M 先让全部实 \(R\to\infty\)，再增大 m,M，得到 \(\delta_R\to0\)。每个真实 vacuum 标签都适用同一界；因 \(0\le z\le w_R\)，同一奇簇列表上的匹配最小成本满足 \(m_A(z)\le m_A(w_R)\)。准确的权重和为 1 遂给

\[
\sup_{O\ \mathrm{finite}}\mathcal C(O;w_R)/V_R\le\delta_R\longrightarrow0.
\tag{40.4}
\]

无需有限障碍的基数矩、形状、位置或 RWM32 的幅度假设。图和标签的可数值空间给可测条件核；若它们在 fresh FK 之前选择且条件法准确为 \(\varphi_{H(O)}\)，对应 raw 成本的条件期望也不超过 \(\delta_RV_R\)。要识别成实际证书，vacuum 还须在选 O 后具有 (40.1) 的权重。观察同一 FK 后选择 O/A 或在期望内部取所有选择的 sup，不在此定理内。

### 40.3 尚未支付的是真实保留损失

PMB 与 MCD 的真实 Edwards–Sokal 限制混合证明的方向是

\[
0\le\mathcal C(O;w_R)
\le G_E(z,z)-G_{H(O)}(z,z).
\tag{40.5}
\]

源奇簇的最便宜配对仅记录全响应的一部分。下界一致退零不构成真实响应的衰减上界；下一步应控制完整 parity 倾斜、当前图恢复贡献或其他保留宏观信息的量。第 32 批旧条件命题不修改；其实际游走/容量概率引理也不因证书路线被更强结果覆盖而失效。

本批唯一完整非贡献者独审由 /root/native_response_continuation 完成，scoped PASS、无数学 R1；形成作者为 /root 与 /root/batch24_integration，实际审查接收与来源读深逐项见来源账。作者接收和导航均不增加独审票。 见[第三十四批报告](../output/batch-34.md)、[完整独审](../msg/batch34-uniform-matching-transfer-review.md)、[来源账](../input/batch34-source.json)、[采用范围](../msg/review-batch34-scope.md)及真实[第 33 批发布记录](../output/publication-batch-33.json)。原题的固定纯幂全实 mesh 极限、全部 Schwartz 混合矩、非高斯性、完整 OS/clustering 与 Möbius/SCT 继续 OPEN。


## 41. 第三十五批：实际相关障碍的局部组成已控制，宏观响应比较仍待建立

### 41.1 容量常数和相关性的精确消去

[POP 主稿](protected-obstacle-patterns.md)固定实际普通 rate-one Green \(g=(-\Delta)^{-1}\) 及 \(P(\mathcal O^u\cap A=\varnothing)=e^{-u\operatorname{cap}_g(A)}\)。固定有限非空 \(B\subset\mathbb Z^3\setminus\{0\}\)，令 \(F=B\cup\{0\}\)、\(a=\operatorname{cap}_g\{0\}=g(0)^{-1}\)、\(b=\operatorname{cap}_g(B)\)、\(f=\operatorname{cap}_g(F)\)，要求 \(f-b>0\)。保护占据点指示量为 \(X_x=\mathbf1_{\{x\in\mathcal O^u,\ x+B\text{全局空缺}\}}\)，普通占据量为 \(Y_x=\mathbf1_{\{x\in\mathcal O^u\}}\)。

对固定图样，Green 的离散 Fourier 分解给 \(g(z)=O(|z|^{-1})\)、固定差分 \(O(|z|^{-2})\)；实际平衡测度使容量逆矩阵公式合法。两块容量展开的首项为 \(-2c_Ac_Cg(z)\)。取

\[
d(u)=\frac{fe^{-uf}-be^{-ub}}{ae^{-ua}},\qquad
D_x=X_x-d(u)Y_x,\qquad d_B=(f-b)/a,
\tag{41.1}
\]

则 \(be^{-ub}-fe^{-uf}+d(u)ae^{-ua}=0\) 精确消去协方差的 \(g(z)\) 首项。余项与相交图样的近距离控制共同给

\[
|\operatorname{Cov}(D_x,D_y)|\le Cu(1+|x-y|)^{-2},\quad
|ED_N|\le Cu^2N^3,\quad
\operatorname{Var}(D_N)\le CuN^4.
\tag{41.2}
\]

常数可以依赖固定 B；没有声称其对增长图样一致。

### 41.2 实际正迹支付随机分母

RWM32 中与 Ising 幅度无关的游走部分在 POP 中完整重建。整数距离层的边界命中概率给薄壳容量差；嵌入 walk 的位移与 local-time 几何尾给任意 \(s<2\) 的高概率访问点数。有限 out-flux Poisson 轨迹按良好命中 thinning，固定窗口与步数后再让外盒增大，以有限避集概率的 inclusion–exclusion 传递二进制律。

故对固定 \(\alpha>0\)、\(0<\delta<T\)，\(u=\alpha/R\) 以及中心球/立方体两个族，

\[
\max_A\sup_{\delta R\le N\le TR}P(0<Y_N<N^s)\to0
\quad(0<s<2),\qquad
\inf_{A,N}P(Y_N>0)\ge1-e^{-c\alpha\delta}>0
\tag{41.3}
\]

对所有充分大实 R 成立。选 \(3/2<s<2\)，(41.2) 的均值与方差分别除以 \(N^s,N^{2s}\) 后趋零，遂得

\[
\max_A\sup_{\delta R\le N\le TR}
P\!\left(Y_N>0,\left|X_N/Y_N-d_B\right|>h\right)\to0 .
\tag{41.4}
\]

条件命中版本由 (41.3) 的正下界支付。sup 在每个概率外，这一批没有估计观察同一障碍后选择窗口的样本最大值。每个 \(0<r<2\) 的保护点 \(N^r\) 增长也由选 \(\max(r,3/2)<s<2\) 得到。

### 41.3 正增量的限制、混合小方格和剩余接口

Schur 补给 \(f-b=(1-h_B(0))^2/[g(0)-v^TG_B^{-1}v]\)。若 B 包含全部六个邻居，分子为零；一般正比例不能无条件推广到所有图样。对于 \(B_{\mathrm{mix}}=\{e_1,e_1+e_2\}\)，两点 Green 矩阵严格正定给 \(h_B(0)<1\)，故 \(d_{\mathrm{mix}}>0\)。

每个保护占据点 x 对应唯一正坐标小方格，其中一条边接触 \(\mathcal O^u\cap A_N\)，另一条边两端全局空缺。因此 \(X_N^{B_{\mathrm{mix}}}\le M(\mathcal O^u\cap A_N)\)，即使小方格伸出窗口也合法。得到 M/Y 的下界和 \(N^r\) 增长，不声称 M/Y 等于该常数，也不使用 M 的集合单调性。

此批是相关障碍局部组成的概率定理。要控制原全 Gaussian 方差 \(V_R\) 的固定正比例，仍须把这些图样与真实 retained-response 或完整恢复贡献建立估计。UMT34 的 raw matching 下证书已经一致退零，局部图样数量不使该下证书变成响应上界。

本批唯一完整非贡献者独审由 /root/batch24_integration 完成，scoped PASS、无数学 R1；其历史 RWM32 作者身份与本批独立角色分别披露。各形成贡献和真实作者接收逐项见来源账，不叠加独审票。 见[第三十五批报告](../output/batch-35.md)、[完整独审](../msg/batch35-protected-obstacle-patterns-review.md)、[来源账](../input/batch35-source.json)、[采用范围](../msg/review-batch35-scope.md)和真实[第 34 批发布记录](../output/publication-batch-34.json)。原题的固定纯幂、全实网格场与 Schwartz 混合矩、非高斯、完整 OS/clustering 及 Möbius/SCT 继续 OPEN。


## 42. 第三十六批：同样本窗口最大值已控制，几何计数到响应仍有缺口

### 42.1 确定系数与几何最大值

[APW 主稿](adaptive-protected-windows.md)保留 POP35 的实际 ordinary rate-one 障碍律、固定有限图样和严格容量增量。取 \(D_x=X_x^B-d(u)Y_x\)、\(Z_x=D_x-ED_x\)、\(u=\alpha/R\)。POP 的精确首项消去使外立方体中的绝对协方差行和有界，从而对于每一组确定系数，

\[
E\left|\sum_{x\in Q_{TR}}c_xZ_x\right|^2\le K\sum_x c_x^2.
\tag{42.1}
\]

系数必须先确定。前缀的 dyadic 层分割与平方和给径向最大二阶矩 \(CR^3\log^2(2+R)\)；每个坐标区间拆成至多 \(2(m+1)\) 个 dyadic 块，三维分块与逐层分割给所有坐标矩形最大二阶矩 \(CR^3\log^6(2+R)\)。未中心化均值的最大值为 \(O(R)\)，单独贡献 \(CR^2\)。

### 42.2 共同内核和障碍观察后的选择

矩形比例族要求 \(Q_{\delta R}\subseteq J\subseteq Q_{TR}\)，其条件事件为 \(H_R=\{Y_{Q_{\delta R}}>0\}\)。径向立方体使用同一内立方体；径向球使用内球；合并径向两族使用共同内球。上述命中事件有固定正概率下界。取固定 \(3/2<s<2\)，POP 的正小迹估计给内核占据数至少 \((\delta R)^s\) 的高条件概率；它同时控制所有允许窗口的分母。因此

\[
P\!\left(H_R,\max_J|X_J^B/Y_J-d_B|>h\right)
\le\beta_R+C\{R^{3-2s}\log^\lambda(2+R)+R^{2-2s}\}\longrightarrow0,
\tag{42.2}
\]

其中 \(\beta_R\to0\) 是相应内核正小迹项，未另声称其衰减速率。只要某个全障碍可测选择规则在 \(H_R\) 上取值于允许族，它的坏事件便包含在同一个最大值坏事件中。这里不使用可选停止，也不把确定系数界套到随机系数。原题所需的所有实数尺度均被覆盖；不同 R 间的共同耦合并非本定理的前提。

固定有限多个图样可合并坏事件。每个 \(0<r<2\) 的保护点增长由取 \(\max(r,3/2)<s<2\) 得到。严格正增量的混合图样仍有对每个有限 J 的路径无关单射 \(X_J^{B_{\mathrm{mix}}}\le M(\mathcal O^u\cap J)\)，故这些同时及自适应下界也传给全部混合小方格数。

### 42.3 无命中条件的归一化计数差

对真实相关占据指示量，singleton/pair 避集式给

\[
\operatorname{Cov}(Y_x,Y_y)
=e^{-2u/\gamma}\!\left[
\exp\!\left(\frac{2u g(x-y)}{\gamma[\gamma+g(x-y)]}\right)-1\right]
\le \frac{Cu}{1+|x-y|}\quad(x\ne y).
\tag{42.3}
\]

对角项另用 \(Cu\)，于是 \(E Y_{Q_{TR}}^2\le CR^4\)。结合 \(|d(u)-d_B|\le Cu\)，常系数校正的最大二阶矩仅为 \(CR^2\)。所以对外立方体内全部坐标矩形或正文指定径向族，

\[
E\!\left[\left(R^{-2}\max_J|X_J^B-d_BY_J|\right)^2\right]
\le C\{R^{-1}\log^\lambda(2+R)+R^{-2}\}\longrightarrow0.
\tag{42.4}
\]

式(42.4)不需要内核命中或窗口包含内核；式(42.2)的比例和增长范围仍保留内核条件。此处没有任意子集最大值、总变差比较、增长图样族、跨尺度几乎处处事件或计数测度极限分布。

### 42.4 对原问题的作用和未付接口

现在允许观察实际相关障碍后选择上述几何窗口，而保护比例与计数下界仍能同时保留。这提供了处理随机几何选择的可用估计。它本身没有控制真实 retained covariance loss、原全 Gaussian 方差的正比例响应或 native 幅度；UMT34 中 raw matching 下证书退零也没有因此变成响应上界。

本批唯一完整非贡献者独审由 /root/native_response_continuation 完成，scoped PASS、零数学 R1。Root 与续接作者均已实际全文接收独审及交接记录；各形成与接收角色逐项披露，不叠加独审票。 见[第三十六批报告](../output/batch-36.md)、[完整独审](../msg/batch36-adaptive-protected-windows-review.md)、[来源账](../input/batch36-source.json)、[采用范围](../msg/review-batch36-scope.md)与[第 35 批发布回执](../output/publication-batch-35.json)。原题的固定纯幂、全实网格场与 Schwartz 混合矩、非高斯、完整 OS/clustering 和 Möbius/SCT 继续 OPEN。


## 43. 第三十七批：真实损失已有条件上界，宏观条件预算仍待估计

### 43.1 实际边际密度与两个合法条件增量

[CWC 主稿](conditional-wiring-cavity-bound.md)固定有限删除边 K，令 H=E\K。原真空电流在 K 上的奇标签 B 的真正权重是 \(t^{|B|}g^H_{\partial B}/Z_K\)。完整 FK 法则在 H 上的边际为

\[
\psi_K=(D_K/Z_K)\phi_H,
\qquad D_K(\omega)=\sum_{B\subseteq K}t^{|B|}I_{\partial B}(\omega).
\tag{43.1}
\]

这不是一般递增倾斜的替代法则。Peer 3.3.8 的 GR42/LP43/QF45 为实际密度、全可行标签局部修补和修正 rank 提供已固定、按假设采用的来源。本批对所需数学和自由态传递作完整证明。可行标签的修补均在有限 P(K) 内，\(|P(K)|\le12|K|\)。事件 \(\mathsf Q_K=\{P(K)\text{ 全开}\}\) 包含于 \(\mathsf J_K=\{D_K=d_K\}\)，二者均有正概率，且密度在其上为同一个常数。

设 \(S_H(z)=\sum_{x,y}z_xz_y\mathbf1_{x\leftrightarrow_H y}\)，定义

\[
C^T_K(z)=\phi_H(S_H(z)\mid\mathsf T_K)-\phi_H S_H(z),
\qquad (T,\mathsf T_K)=(P,\mathsf Q_K),(J,\mathsf J_K).
\tag{43.2}
\]

实际完整 FK 边际的关联性给 \(0\le R_K(z)\le\min(C^P_K(z),C^J_K(z))\)。各条件连接差逐项非负，故 C 对非负源单调；\(\mathsf Q_K\subseteq\mathsf J_K\) 不自动排列两个条件期望。修正 rank 保留确定删图分量数项 \(r_K=n_K-k_K-(c_H-1)\)，不能在 H 不连通时删去它。

### 43.2 同一确定分量、一般空腔及原方差费用

若 x,y 在同一确定 H 分量，取一条全开路径与一条确定 H 路径。全开路径在 K 上的边集合 B，可由其保留部分与确定路径的对称差修补；在 \(\mathsf J_K\) 上，每个保留开簇内的对应边界均为偶数。因此全图开路径必已由保留开连接实现。结合完整 FK 的关联性，得到该单分量源的完整损失上界

\[
G_E(z,z)-G_H(z,z)\le\min(C^P_K(z),C^J_K(z)).
\tag{43.3}
\]

一般源还含 fragmentation，不能直接沿用式(43.3)。有限顶点障碍 O 留下唯一无限确定保留分量；将保留源分成 \(z_\infty+z_{\rm fin}\)，则

\[
G_E(z,z)-G_H(z,z)
\le\min(C^P_K(z),C^J_K(z))+2G_E(z_{\rm fin},w).
\tag{43.4}
\]

对任意在 fresh FK 试验前选定的有限 \(O'\subseteq\mathcal O^u\)，完整空域的无限路径仍在保留域中。有限腔概率因而至多 \(1-\theta(u)\)，按原协方差权重 Tonelli 求和给 \(E[2G_E(z_{\rm fin},w)]\le2[1-\theta(u)]V_w\)。原源被直接删去的费用另至多 \(2[1-e^{-u/\gamma}]V_w\)。分母为原 V_w，这两项不需要源振幅假设。

### 43.3 普通障碍连续性与实际无限障碍的传递

本 unit 的 Green 为标准离散 SRW Green 的六分之一，故 \(\operatorname{cap}_g=6\operatorname{cap}_{\rm std}\)，native u 对应标准强度 6u。Sidoravicius–Sznitman 的既有小正强度空域渗流定理适用。精确独立障碍尾并集给下降的 dyadic 强度耦合，其交集逐点为空；连接原点与一个既有无限空域分量的有限路径最终清空。支配收敛及强度单调性由此支付所有实数 \(u\downarrow0\) 的 \(\theta(u)\to1\)。本批不声称速率或 fractional 延伸。

在每个固定源 w，ORM 由原临界 plus 磁化为零及单调自旋耦合给全诱导域统一误差

\[
E_N(w)=2W\sum_{x\notin Q_N}w_x+
4W\sum_{x\in Q_N}w_xm_N(x)\longrightarrow0.
\tag{43.5}
\]

这支付 \(V_w((O\cap Q_N)^c)\downarrow V_w(O^c)\) 及其实际障碍期望。仅未条件化物理协方差使用该近似。令 \(O_N=\mathcal O^u\cap Q_N\)、\(z_N=w\mathbf1_{O_N^c}\)，则

\[
0\le\frac{\mathcal I_w(u)}{V_w}\le1-A_w(u)
\le\mathcal W_w(u)+\epsilon(u),
\quad
\mathcal W_w(u)=\liminf_{N\to\infty}
\frac{E\min(C^P_{K(O_N)}(z_N),C^J_{K(O_N)}(z_N))}{V_w},
\tag{43.6}
\]

其中 \(\epsilon(u)=2[1-\theta(u)]+2[1-e^{-u/\gamma}]\to0\)。无需假定 C 随 N 单调或收敛；没有交换期望与 liminf，也没有无限边全开条件法则。对 w_R 的应用先在每个固定实数 R 完成 N 极限，不预设统一 N(R) 或其速率。

### 43.4 校准和仍缺的正响应

在实际有限 NN 偶周期图上，原始强制开边与条件全开的源平方增量比值严格不等；因而不能将式(43.6)的条件预算替换为 raw opening 增量。原全晶格的两个保留孤立源还给出 C^P=C^J=0 而完整同源损失为正的例子，说明一般有限障碍确实需要空腔费用。该机制沿用 LOR31 的明确来源；它不构成 Gaussian 宏观或低强度平均反例。

现在，若某确定源族的 \(\mathcal W_{w_R}(u_R)\to0\)，式(43.6)强制真实损失与归一化累计响应退零。反向推论只到“正真实损失要求正条件预算”；预算正性本身不支付正损失。局部 P(K) 支撑仍不限制完整 FK 簇的源质量或条件影响，有限能量也未给 uniform 条件概率。因此宏观条件预算、实际正响应、native capacity 振幅和非高斯 Binder 缺口仍待新估计。

本批唯一完整非贡献者独审由 /root/batch24_integration 完成，scoped PASS、零数学 R1。Root 与写作作者均已实际全文接收审票及交接；形成、来源采用和接收各自归属，不叠加独审票。 见[第三十七批报告](../output/batch-37.md)、[完整独审](../msg/batch37-conditional-wiring-cavity-review.md)、[来源账](../input/batch37-source.json)、[采用范围](../msg/review-batch37-scope.md)与[第 36 批发布回执](../output/publication-batch-36.json)。原固定纯幂、全实网格场与 Schwartz 混合矩、非高斯、完整 OS/clustering 和 Möbius/SCT 问题继续 OPEN。


## 44. 第三十八批：空腔费用已有精确一阶结构，条件预算仍待控制

### 44.1 实际轨迹归一化和低强度系数

[FCR 主稿](finite-cavity-first-order.md)固定普通 directed-rate-one 最近邻 walk：\(g=G_{\rm SRW}/6\)、\(\nu_g=6\nu_{\rm SRW}\)，native 强度 u 对应标准强度 \(6u\)。记

\[
q(u)=P(0\text{ 不属于无限空域}),\quad
p_{\rm occ}(u)=1-e^{-u/\gamma},\quad f(u)=q(u)-p_{\rm occ}(u).
\tag{44.1}
\]

DRS 的既有小强度定理给出统一的空域远距离有限簇尾界及大盒命中无限空域分量的界。先在一个固定低强度无标记轨迹云中找到最近的无限空域，再利用独立强度标记清空连接路径所在的随机有限盒。半径与轨迹计数可以相关；dyadic Cauchy–Schwarz、容量和 Poisson 二阶矩直接控制所需轨迹数的期望，从而得到 \(q(u)=O(u)\)。

标准强度下 Sznitman 既有式(39)的定量差商余项给

\[
q(u)=\kappa u+O(u^{3/2}),\quad
\kappa=6\theta_0'(0),\qquad
f(u)=\kappa_{\rm fin}u+O(u^{3/2}),\quad
\kappa_{\rm fin}=\kappa-\gamma^{-1}.
\tag{44.2}
\]

这条余项使用原文的定量估计；仅有 C1 标签本身不够推出该误差率。本批不声称 C∞、解析性或临界强度处正则性。

### 44.2 正有限腔系数与有限容量表达

令 \(\mathcal D_\infty\) 是单条实际双边轨迹使原点占据、或使原点在其补集中只连到有限分量的事件。原点到盒内边界的单轨迹失败事件 \(\mathcal D_L\) 随 L 增大到该事件。固定盒的有限 Poisson 分解给一轨迹主项和 \(O(u^2\operatorname{cap}_g(Q_L)^2)\) 误差。结合低强度有限簇尾界，按指定次序先固定 L、再用随 u 增长的对数窗口，得到

\[
\kappa=\nu_g(\mathcal D_\infty)<\infty,\qquad
\kappa_{\rm fin}=\nu_g(\mathcal D_\infty\cap\{0\notin {\rm range}\}).
\tag{44.3}
\]

有限强度不是由无限测度上的形式求导推出。为证明严格正性，构造真实轨迹访问全部六个邻点而避开原点：singleton 入口律的正电荷、反向条件游走和正向穿孔格点绕行、两端的瞬态逃逸均逐项支付。其正有限强度为 \(\rho>0\)，于是

\[
f(u)\ge e^{-u/\gamma}(1-e^{-\rho u}),\qquad
\kappa_{\rm fin}\ge\rho>0.
\tag{44.4}
\]

设 \(\kappa_L=\nu_g(\mathcal D_L)\)。式(44.2)的余项、有限窗口 Poisson 误差和统一有限簇尾界给全部整数 L 的 \(0\le\kappa-\kappa_L\le C e^{-cL^\eta}\)。每个 \(\kappa_L\) 是有限盒的精确 trace 强度之和，trace 强度由有限集合容量包含排除得到。该表达是证明性公式，没有执行枚举，也没有无限交错求和交换。

### 44.3 原 Ising 方差的一次合并收费

固定有限顶点障碍 \(O'\)，令 \(w_\infty\) 是源在唯一无限确定保留分量上的限制，\(b=w-w_\infty\)。b 同时包含删除顶点和有限保留空腔。原 full covariance 的非负性和 CWC37 的同分量比较给

\[
V_w-G_H(z,z)
\le \min(C^P_K(z),C^J_K(z))
   +2G_E(b,w)-G_E(b,b)
\le \min(C^P_K(z),C^J_K(z))+2G_E(b,w).
\tag{44.5}
\]

对任意在 fresh FK 试验前选定的有限 \(O'\subseteq\mathcal O^u\)，完整空域的无限路径仍是保留域路径，因此每个源点收费的概率至多 q(u)。确定非负源的 Tonelli 求和给 \(E[2G_E(b,w)]\le2q(u)V_w\)。费用按原全图协方差计，没有再为占据源加收 \(2p_{\rm occ}(u)\)。

ORM 的全诱导域统一固定源近似仅用于实际物理协方差的截断传递；它不定义无限全开条件法则。对于同一个 CWC37 预算，

\[
0\le\frac{\mathcal I_w(u)}{V_w}\le1-A_w(u)
\le\mathcal W_w(u)+2q(u).
\tag{44.6}
\]

每个固定 w,u 先取 N 极限；条件增量的逐点 min 留在障碍期望内，其后才取 liminf。没有条件预算的 N 单调性、期望与 liminf 交换或同步截断 N(R) 的速率。

### 44.4 对宏观路线的作用和未付接口

对完整 Gaussian \(w_R\)、\(u_R=\alpha/R\)，所有实数 \(R\to\infty\) 的显式费用为
\(2q(u_R)=12\theta_0'(0)\alpha/R+O_\alpha(R^{-3/2})\)。
这是控制真实损失上界中的消失误差。正有限腔系数不推出正 retained Ising 响应；条件预算 \(\mathcal W_{w_R}(u_R)\) 仍未获得规模一致估计。native 振幅、Binder 正下界、固定纯幂与完整场极限均未支付。

本批唯一完整非贡献者独审由 /root/native_response_continuation 完成，scoped PASS、零数学 R1。Root 与写作作者均已实际全文接收完整审票及交接；形成、接收与整合不增加独审票。 见[第三十八批报告](../output/batch-38.md)、[完整独审](../msg/batch38-finite-cavity-first-order-review.md)、[来源账](../input/batch38-source.json)、[采用范围](../msg/review-batch38-scope.md)与[第 37 批发布回执](../output/publication-batch-37.json)。固定纯幂、全实网格场与全部 Schwartz 混合矩、非高斯、完整 OS/clustering 和 Möbius/SCT 原问题继续 OPEN。


## 45. 第三十九批：几何概率已有逐阶导数，Ising 响应仍无同类结论

### 45.1 真实有限窗口和统一低强度区间

[PWS 主稿](poisson-window-smoothness.md)定义 \(q_L(u)\) 为原点不能在 \(Q_L\) 的空域中到达内部边界的概率，原点占据也计入失败。一个 Poisson atom 是一条完整双向轨迹，保留它对窗口的所有返回；不是把不同 excursion 当作独立轨迹。DRS 给出一个固定 \(b>0\) 和

\[
0\le q(u)-q_L(u)\le A e^{-aL^\eta}
\quad(0\le u\le b,\ L\ge1),
\qquad c_L=\operatorname{cap}_g(Q_L)\le A_0L.
\tag{45.1}
\]

原点占据不属于差事件；差事件正是原点的有限空簇仍到达该内部边界。native u 对应标准 \(6u\)，区间和常数统一覆盖零点。

### 45.2 无零点奇性的有限 Poisson 导数

对总质量 c 的有限 atom 测度及 \([0,1]\) 值观测 F，令 \(a_n\) 为 n 个独立归一化 atoms 的 F 期望。atom law 与 u 无关，因此

\[
p(u)=e^{-cu}\sum_{n\ge0}a_n\frac{(cu)^n}{n!},\qquad
p^{(k)}(u)=c^ke^{-cu}\sum_{n\ge0}(\Delta^ka)_n\frac{(cu)^n}{n!},
\quad |p^{(k)}(u)|\le(2c)^k.
\tag{45.2}
\]

有限窗级数及逐固定阶导数局部一致收敛；对非负实数 u 的界使用 Poisson 权重和为一，故零点也成立。对 \(q_L\) 有 \(|q_L^{(k)}|\le(BL)^k\)。这里没有对无限强度过程作形式求导。

### 45.3 单侧差分、导数识别和所有整数窗口

固定 \(k\ge1\)、\(0<b_0<b\)。有限光滑函数 f 的前向差分给

\[
\|f^{(k)}\|_{[0,b_0]}
\le2^k\|f\|_{[0,b]}h^{-k}
  +kh\|f^{(k+1)}\|_{[0,b]},
\qquad kh\le b-b_0.
\tag{45.3}
\]

将它用于 \(f=q_{2L}-q_L\)，取 \(h=L^{-1}e^{-aL^\eta/(k+1)}\)。式(45.1)和(45.2)使 kth 导数增量由
\(C_kL^ke^{-aL^\eta/(k+1)}\) 控制，沿倍增尺度可和。于是每阶有限窗导数一致收敛。对有限窗的 FTC 等式取一致极限，逐阶识别为 q 的真实导数，并处理零点右导数与不同紧区间的相容性。

从任意整数 L 开始对 \(2^jL\) 重复同一证明，吸收有限个小窗口，得到

\[
q\in C^\infty([0,b)),\qquad
\sup_{0\le u\le b_0}|q_L^{(k)}(u)-q^{(k)}(u)|
\le A_{k,b_0}e^{-a_{k,b_0}L^\eta}
\tag{45.4}
\]

对每个固定 k 和所有整数 L 成立。证明没有假定高阶导数符号或窗口单调性；有序函数 \(q_L\uparrow q\) 的单调性不能传给其所有导数。

### 45.4 有限 signed 系数与固定阶余项

\(q_L^{(m)}(0)\) 精确等于有限 product trajectory measure 上的 m 次 add-one 差分积分。每个有限窗口都绝对可积，式(45.4)给出这些有限 signed 数值向 \(q^{(m)}(0)\) 的收敛与误差。没有把该极限改写成未证明可积的 \(\nu_g^{\otimes m}\) 无限空间积分。

对固定 m，

\[
q(u)=\sum_{j=1}^m\frac{q^{(j)}(0)}{j!}u^j+\mathcal R_m(u),
\qquad
|\mathcal R_m(u)|\le
\frac{u^{m+1}}{(m+1)!}
\sup_{0\le t\le b_0}|q^{(m+1)}(t)|.
\tag{45.5}
\]

有限多个系数可再换成有限窗系数，附加一个伸展指数窗口误差。代入 \(u=\alpha/R\) 得所有充分大实数 R 的固定阶展开；这只是标量函数代入，没有物理共同截断速率。减去解析占据项 \(1-e^{-u/\gamma}\) 后，有限空腔概率继承同样的结论。

### 45.5 仍缺的宏观接口

每个 q_L 整函数不使其无限窗口极限自动解析；本批没有控制阶数增长、复邻域或无限 Taylor 级数。这里的光滑性属于普通障碍的几何概率，也不证明 Ising 响应密度、条件预算导数或场的空间正则性。严格正的第一空腔系数和第38批比较是另外已记录的结果，本批的导数证明没有借用它们作为前提。

本批唯一完整非贡献者独审由 /root/protected_patterns_continuation 完成，scoped PASS、零数学 R1。两位形成作者均已实际全文接收完整审票与交接；审查者兼任文档编辑，文档与接收均不增加票数。 见[第三十九批报告](../output/batch-39.md)、[完整独审](../msg/batch39-poisson-window-smoothness-review.md)、[来源账](../input/batch39-source.json)、[采用范围](../msg/review-batch39-scope.md)与[第 38 批发布回执](../output/publication-batch-38.json)。条件 FK 预算、正宏观保留响应、native 方差幅度、Binder 缺口以及原固定纯幂全实网格的非高斯 OS/clustering/Möbius 极限继续 OPEN。


## 46. 第四十批：部分奇偶饱和，条件增量和系数尾仍须估计

### 46.1 真实分母与同一确定分量

[PPS 主稿](partial-parity-saturation-budget.md)中，有限删除边集 K 的实际保留边 FK 边缘密度为 \(D_K/Z_K\)，真实真空标签权重为 \(t^{|B|}\phi_H(I_{\partial B})/Z_K\)。可行标签在每个确定性 H 分量都具有偶数个边界标记，包括有限分量。选族 \(\mathcal F\) 必须含空标签，并令

\[
d_{\mathcal F}=\sum_{B\in\mathcal F}t^{|B|},\quad
T_{\mathcal F}=\sum_{B\ {\rm feasible},\,B\notin\mathcal F}t^{|B|},\quad
\mathsf E_{\mathcal F}=\bigcap_{B\in\mathcal F}\{I_{\partial B}=1\}.
\tag{46.1}
\]

实际有限 Edwards–Sokal 颜色插入给出两标记分子。对于处在同一确定性 H 分量的两个端点，不可行标签仍为零；在所选事件上，每个所选标签的两标记项都等于 H 连通指示。未选项有系数和上界。对角严格满足 \(N_{xx}=D_K\)，故尾项只乘非对角源质量 Q。

对真正的全 FK 条件期望，分母为 \(d_{\mathcal F}+\tau_{\mathcal F}\)，其中 \(\tau_{\mathcal F}\ge0\)。保留这个分母直到使用其下界，得到

\[
0\le G_E(z,z)-G_H(z,z)
\le C_K^{\mathcal F}(z)+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z).
\tag{46.2}
\]

没有用随机比值的平均替代均值比值，也没有把 \(t^{|B|}/d_K\) 当作真实真空法则。条件增量由未条件化 FK 的 association 保证非负；不假定条件化后的任意法则仍有 FKG。

### 46.2 有限最小值与固定删除极限

令 \(\mathcal B_K(z)\) 为所有有限族选项与旧全开修补选项的最小值。所选族全集给旧 J 选项，仅含空标签给 \((d_K-1)Q(z)\)，因此

\[
0\le\mathcal B_K(z)\le\min(C_K^P(z),C_K^J(z)).
\tag{46.3}
\]

每个选项的核非负，故预算对全部非负可和源定义并单调；损失比较仍限于同一确定性分量。固定 K 后，有限共同修补集和有限路径见证使可行性及标记分割稳定；有限分量也逐一处理。真实柱事件恒等式先通过自由体积极限，再由有限测度唯一性扩展至全部保留边事件。条件分母在该固定 K 下有严格正界。之后才扩大到可和源，并通过有限最小值。没有构造无限饱和条件法则。

### 46.3 完整 ordinary 障碍与一次源费用

有限障碍 \(O'\subseteq\mathcal O^u\) 可依赖整份障碍，但必须先于新 FK 抽样选择。把源限制到删除 \(O'\) 后的无限分量，对其应用式(46.2)，再用预算的全源单调性扩大。原始二次型的精确差是

\[
G_E(w,w)-G_E(w_\infty,w_\infty)
=2G_E(w-w_\infty,w)-G_E(w-w_\infty,w-w_\infty).
\tag{46.4}
\]

完整空域的无限路径在部分删除后仍存在；站点平移不变性与非负源 Tonelli 因而只收取一次 \(2q(u)V_w\)。这一个费用已包含删除端点和有限空腔。论证直接重构，不依赖第38或39批。

ORM 的原临界零自发磁化输入给每个固定源统一于诱导子域的协方差截断误差趋零。于是实际物理协方差先收敛，再将有限预算比较传给**障碍期望之后的标量 liminf**：

\[
0\le\frac{\mathcal I_w([0,u])}{V_w}
\le1-A_w(u)\le\mathfrak B_w(u)+2q(u),
\qquad 0\le\mathfrak B_w(u)\le\mathfrak W_w(u).
\tag{46.5}
\]

有限最小值仍在期望内。这里只传递实际物理量，不声称条件事件或条件预算本身收敛。响应是无原子的 Stieltjes 累积测度，没有由此推出绝对连续性。对全 Gaussian 每个实 \(R\ge1\) 和 \(u=\alpha/R\)，都先完成固定 R 的这些极限；没有共同 \(N(R)\) 速率。

### 46.4 有限严格改善与未付宏观接口

有限自由四边形去掉一条边后的 H 是三边链。取该边两端源，实际损失、新预算、旧 P/J 预算分别为

\[
\frac{2t(1-t^6)}{1+t^4},\qquad
\min\{2t,2(1-t^3)\},\qquad 2(1-t^3).
\tag{46.6}
\]

在 \(t=1/4\)，三者为 \(4095/8224,\ 1/2,\ 63/32\)。同一例中，非空标签的系数质量为 \(1/5\)，真实真空概率为 \(1/257\)。本批以精确有限 Ising 代数校准，没有将严格改善移植成无限临界模型结论。

即使省略系数比例很小，仍须乘 \(Q(z)/V_w\)；实际条件连通增量也是独立的待估费用。一个正的上预算不证明正响应。唯一完整非贡献者独审由 /root/batch24_integration 完成，scoped PASS、零数学 R1；两位形成作者均已实际完整接收审票和交接。文档、接收及导航不增加独审票。 见[第四十批报告](../output/batch-40.md)、[完整独审](../msg/batch40-partial-parity-saturation-review.md)、[来源账](../input/batch40-source.json)、[范围](../msg/review-batch40-scope.md)和[第 39 批发布回执](../output/publication-batch-39.json)。正宏观保留响应、native 幅度、Binder 余量及原始非高斯 OS/clustering/Möbius 极限继续 OPEN。


## 47. 第四十一批：无限空域内的响应与跨分量证书上限

### 47.1 原始协方差的精确定位

[ICRL 主稿](infinite-component-response-localization.md)中，w 是原始确定非零非负可和源，\(V_w=G_E(w,w)\)，\(d_w=\|w\|_2^2/V_w\in(0,1]\)。\(D^u\) 是完整 ordinary 障碍的空域，\(w_\infty\) 限制到其全部无限分量之并。定义总损失 \(\Delta_w\) 与无限空域源的损失 \(L^\infty_w\) 后，逐项使用 \(K_D=G_E-G_D\ge0\) 得到

\[
0\le\Delta_w-L^\infty_w
\le F_w:=1-\frac{E G_E(w_\infty,w_\infty)}{V_w}.
\tag{47.1}
\]

这里是核的逐项非负，不是正半定差矩阵断言。直接删除源与有限空腔源一起收费，保持精确二次型；不能分别上界两个正项后仍保留一个独立的负项。

有限完整轨迹按非空 trace 分类后具有独立 Poisson 计数。对这些计数使用 association，再把有限连接事件递减到无限空域事件，给出 \(P(A_x\cap A_y)\ge\theta(u)^2\)；对角则恰为 \(\theta(u)\)。由此

\[
q(u)\le F_w\le
\varepsilon_w(u):=(2-d_w)q(u)-(1-d_w)q(u)^2\le2q(u).
\tag{47.2}
\]

下界 \(F_w\ge q\) 只属于源费用，不是保留响应下界。全过程不使用无限空域唯一性。

### 47.2 实际累计响应与全部实数尺度

ORM 的真实 correlated-trace 生成元在有限体积先积分。原临界零自发磁化给出的物理协方差近似统一于所有诱导域和 \(0\le r\le w\)，故可用于障碍依赖的源限制。端点项保留单点容量一次，得到

\[
0\le \Delta_w-\frac{\mathcal I_w([0,u])}{V_w}
\le\frac{2u}{\gamma},\qquad
-\frac{2u}{\gamma}\le
\frac{\mathcal I_w([0,u])}{V_w}-L^\infty_w
\le\varepsilon_w(u).
\tag{47.3}
\]

响应是无原子的 Stieltjes 累积测度，这里没有采用或证明一个极限密度。FCR38 的 \(q(u)=\kappa u+O(u^{3/2})\) 使全部费用在 \(u_R=\alpha/R\) 下统一为 \(O_\alpha(R^{-1})\)，而且

\[
\varepsilon_{w_R}(\alpha/R)
=(2-d_{w_R})\kappa\alpha/R+O_\alpha(R^{-3/2}).
\tag{47.4}
\]

对任意所述确定源族，\(\mathcal I/V,\Delta,L^\infty\) 有相同的全实 R liminf 和 limsup。每个固定源和强度先完成物理截断，随后取 R；没有共同 \(N(R)\) 或 Ising 纯幂振幅前提。正宏观下界仍缺。

### 47.3 整个不同分量扇区的统一上界

令 \(\Lambda\) 遍历所有外部连通的有限顶点集，\(S_\Lambda=\mathcal O^u\cap\Lambda\) 是完整 trace。其部分删图只有一个无限分量，有限分量中的每个顶点都属于完整空域的有限分量。令

\[
X_S(w)=
\sum_{\substack{x,y\in S^c\\
x,y\ {\rm in\ distinct\ components\ of}\ S^c}}
w_xw_yG_E(x,y).
\tag{47.5}
\]

该量恰是不同保留分量之间的物理损失扇区，对角为零。同一条逐点上界适用于所有允许窗口，因此

\[
\frac{E\sup_\Lambda X_{S_\Lambda}(w)}{V_w}
\le2f(u)(1-d_w),\qquad
f(u)=q(u)-(1-e^{-u/\gamma}).
\tag{47.6}
\]

上确界在期望内；窗口可以在观察完整障碍后选择。FCR38 给出右侧的一阶 \(2\kappa_{\rm fin}u(1-d_w)\) 与 \(O(u^{3/2})(1-d_w)\) 余项，因此该归一化证书在全实 R 尺度下趋零。对于一般部分选择 \(S\subseteq\mathcal O^u\)，未删除的占据点也可能落入有限分量，故只能使用主稿明确给出的 q 版本。

### 47.4 Peer 联合恢复构造的实际适用范围

按固定 commit 的完整有限图证明采用 peer Ising 3.3.2 的 CS1–6：每个不同补图分量只选一条接到孔的边，保留孔内原耦合。实际 partition factors 是各条 \(\cosh J_i\) 的乘积；约去这些因子后，孔内边际是原自由法则，分量的条件均值为 \(t_i\sigma_{p_i}F_i\)。所有跨分量项来自同一个联合恢复图。

逐点 GKS 比较给出 \(c_{\rm choice}\le X_S\)。固定孔先用有限连接路径稳定端点分割，再取原临界自由体积极限、可和源极限和有限选择最大值，得到

\[
0\le c_S(w)\le X_S(w),\qquad
\frac{E\sup_\Lambda c_{S_\Lambda}(w)}{V_w}
\le2f(u)(1-d_w).
\tag{47.7}
\]

这限制了该构造在本 ordinary 障碍法则中的用途；没有采用或否定 peer 的 CS7–9、原始 current/Q 法则、逆行或变化温度接口，也没有把扇区上界当作总响应上界。各 unit 的贡献只按实际假设、证明和来源采用。

### 47.5 条件预算与接下来真正需要的估计

CWC37 的有限 P/J 条件预算也可使用同一个源费用：

\[
0\le\mathcal I_w/V_w\le\Delta_w
\le\mathfrak W_w(u)+\varepsilon_w(u).
\tag{47.8}
\]

最小值仍在障碍期望内，固定源物理截断的标量 liminf 仍在期望后；没有定义无限障碍的条件饱和事件。本批没有使用 B40 部分饱和或 B39 光滑性为前提。

唯一完整非贡献者独审由 /root/batch24_integration 完成，scoped PASS、零数学 R1；两位形成作者均已实际完整接收审票和交接。文档、接收及导航不增加独审票。 见[第四十一批报告](../output/batch-41.md)、[完整独审](../msg/batch41-infinite-component-response-localization-review.md)、[来源账](../input/batch41-source.json)、[范围](../msg/review-batch41-scope.md)与[第 40 批发布回执](../output/publication-batch-40.json)。当前须控制无限空域源的实际损失或条件增量，才能决定正宏观响应；native 容量、Binder 余量、固定纯幂全实网格标度场、非高斯性及 OS/clustering/Möbius 结论均继续 OPEN。


## 48. 第四十二批：绝对轨迹积分、阶数增长与有限截断

### 48.1 先支付无限乘积空间的绝对可积性

[PAI 主稿](poisson-absolute-influences.md)始终使用实际 ordinary 全轨迹 Poisson 法则。\(F_L\) 表示原点在盒内不能连至内边界，\(F_L\uparrow F_\infty\)，\(\delta_L=F_{2L}-F_L\ge0\)。DRS 在统一低强度区间给出 \(E_u\delta_L\le Ae^{-aL^\eta}\)，其中主动固定严格 \(0<\eta<1\)。非负不等于对插入单调，证明没有作这个替换。

令 \(\mu_{2L}\) 为命中较大盒子的有限轨迹强度，质量至多 \(CL\)。真实有限 Poisson 叠加在 \(h_L=HL^{\eta-1}\) 下，逐项给出

\[
\int E_u\delta_L(\omega+\delta_{v_1}+\cdots+\delta_{v_j})
\,d\mu_{2L}^{\,j}
\le A j!H^{-j}L^{j(1-\eta)}e^{-dL^\eta}.
\tag{48.1}
\]

\(H\) 固定得足够小以保证 \(u+h_L\) 在原始尾界区间。正强度下保留 \(j=0\) 项。先对任一避开窗口的坐标成对消去，再展开三角不等式并积分其余有限质量坐标，得到

\[
E_u\int |K_{m,2L}-K_{m,L}|\,d\nu_g^m
\le Ae^{-dL^\eta}
\sum_{j=0}^{m}\frac{m!}{(m-j)!}
C^{m-j}H^{-j}L^{m-\eta j}.
\tag{48.2}
\]

每个固定 \(u,m\) 上先在实际 \(P_u\otimes\nu_g^m\) 中证明 dyadic \(L^1\) Cauchy，再由全部有限插入子集的点态极限识别完整核 \(K_{m,\infty}\)。任意整数 L 起步得到全部整数窗口的指数型误差；绝对可积后才使用 Fubini。PWS39 的实际导数极限给出

\[
q^{(m)}(u)
=E_u\int K_{m,\infty}\,d\nu_g^m
=\int E_uK_{m,\infty}\,d\nu_g^m.
\tag{48.3}
\]

零强度的无限乘积积分也是绝对的。这里的区间均匀性不声称对不可数 u 共用一个几乎处处集合。

### 48.2 保留细阶数得到 \(1/\eta\) 阶 Gevrey 界

令 \(\rho=1/\eta-1>0\)、\(k=m-j\)。在 (48.2) 的 dyadic 和中保留 \(k!\) 的分母，再对 \(p=\rho m+k\) 的指数最大值估计。主稿证明端点连续的阶乘比界，把所有其余因子吸收到固定常数的 m 次幂，得到

\[
\sup_{0\le u\le b_0}
E_u\int |K_{m,\infty}|\,d\nu_g^m
\le C_0K^m(m!)^{1/\eta}
\quad(m\ge1).
\tag{48.4}
\]

这是所有阶数共同的 \(C_0,K\)，加强了只允许各固定阶常数任意增长的旧结论。Gevrey 阶依赖选定的尾指数；不声称最优，也不声称可取 \(\eta=1\)。

### 48.3 原强度尺度的指数小有限截断误差

对次数 \(n-1\) 的实际无限窗 Taylor 多项式，导数 n 的余项为

\[
|\mathrm{Rem}_{n-1}(u)|
\le C_0(Ku)^n(n!)^\rho.
\tag{48.5}
\]

取 \(n=\lfloor(2Ku)^{-1/\rho}\rfloor\)，在主稿明确的小强度范围中 \(n\ge2\)，给出

\[
|\mathrm{Rem}_{n-1}(u)|
\le C e^{-c u^{-\eta/(1-\eta)}}.
\tag{48.6}
\]

故在每个固定 \(\alpha>0\) 下对全部充分大的实数 R 成立，\(u=\alpha/R\)。使用的是实际无限窗导数，不是把固定阶窗口误差未经控制地推广到增长阶数。没有无限 Taylor 级数收敛的结论。

### 48.4 有限空腔与仍然开放的物理缺口

\(F_L^{\rm cav}=F_L-O_0\) 仍是指标，具有相同的 \(\delta_L\)，因而同一组 \(C_0,K\) 直接适用；这不是把两个绝对范数上界相减所得。占据原点项的实际核给出

\[
f^{(m)}(u)=q^{(m)}(u)-(-1)^{m+1}\gamma^{-m}e^{-u/\gamma}.
\tag{48.7}
\]

只采用 primary DRS 和已发布 PWS39 作为数学输入；B38、B40、B41、B43 不作为前提。低强度空域概率的精细展开不提供原 Ising 响应的导数、幅度或正宏观下界。后者仍须在原始 Gaussian、原始方差和临界耦合下另行证明。

唯一完整非贡献者独审由 /root/batch42_independent_review 完成，scoped PASS、零数学 R1；两位形成作者均已实际全文接收并接受完整审票与交接，root 已全文接收作者回执。文档、接收和导航不增加独审票。 见[第四十二批报告](../output/batch-42.md)、[完整独审](../msg/batch42-poisson-absolute-influences-review.md)、[来源账](../input/batch42-source.json)、[范围](../msg/review-batch42-scope.md)与[第 41 批发布回执](../output/publication-batch-41.json)。原题继续 OPEN。


## 49. 第四十三批：真实更新图上的路径与端点 TV

### 49.1 先保留实际随机流的两份正质量

[SPR 主稿](sequential-path-response-certificate.md)从有限零场铁磁图的 factorial 流权重出发，完整证明 labelled-copy switching，包括孤立点、零源权重及重复标签。对四个互异标记，使用实际无源/四源流对除以无源分区函数平方所得的有限质量。两份交叉划分质量满足

\[
\operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_a\sigma_b)
=m_{xa|yb}+m_{xb|ya}
\ge |m_{xa|yb}-m_{xb|ya}|
=|G_H(x,a)G_H(y,b)-G_H(x,b)G_H(y,a)|.
\tag{49.1}
\]

所有标签重合情形另行证明。协方差是两份正质量之和，行列式是它们的差；不能据此反向控制真实响应。

### 49.2 每条原路径都支付当前分母

长 \(\ell\ge2\) 的原 NN 路径只在原删除集添加内部点，其内部源为零。精确求和得到 \(\tau=(\tanh\beta_c)^\ell\) 及旧自旋密度 \((1+\tau\sigma_a\sigma_b)/(1+\tau G_H(a,b))\)。固定原源 \(z=w1_D\) 的增量是

\[
\frac{\tau}{1+\tau G_H(a,b)}
\operatorname{Cov}_H(M_z^2,\sigma_a\sigma_b)
\ge\frac{\tau}{1+\tau G_H(a,b)}{\cal D}_H(z;a,b).
\tag{49.2}
\]

绝对值必须留在非负源的双和内部。有限路径与有限源先过自由体积极限，再用明确的 \(2WT\)、\(4WT\) 尾界恢复固定可和源；每个实数 R 单独完成这一限序。

写 \(F_a=\sum_xz_xG_H(x,a)\) 和 \(\pi_a=zG_H(\cdot,a)/F_a\)，正质量时有

\[
{\cal D}_H(z;a,b)
=2F_aF_b\,\operatorname{TV}(\pi_a\otimes\pi_b,\pi_b\otimes\pi_a),
\quad
v\le\operatorname{TV}(\pi_a\otimes\pi_b,\pi_b\otimes\pi_a)
\le\min(1,2v),
\quad v=\operatorname{TV}(\pi_a,\pi_b).
\tag{49.3}
\]

零质量时对应项为零。对有限有序路径列表，内部点彼此不交但允许共用旧端点；每一步在真实 \(H_{j-1}\) 上计算，真实方差增量才可望远镜求和。不假设行列式或 TV 随恢复单调。

### 49.3 原无限分量与未支付的宏观条件

每条路径的端点属于同一个原无限保留分量；不同路径可属于不同的原无限分量。构造不会合并原分量，也不会改变原有限分量的自由律。固定原 \(z\) 的恢复增量等于辅助无限分量源的增量。因此对所有合格有限列表取可数上确界，得到可测的 \(B_w,T_w\) 与

\[
0\le T_w\le B_w\le2T_w,\qquad
B_w\le K_H(w_\infty)\le K_H(z)\le V_w,
\qquad
\frac{\mathcal I_w(u)}{V_w}
\ge\frac{E B_w(\mathcal O^u)}{V_w}-\frac{2u}{\gamma}.
\tag{49.4}
\]

源比较依靠逐点 GKS，不是矩阵 Loewner 次序。上确界保留在期望内；无需无限分量唯一性或达到上确界的可测最大列表。ORM 的实际相关障碍法则和先积分后耗尽的响应接口支付最后一步，探针 \(\gamma\) 不与 Ising 相关核混用。

仍需证明的 SPR24 是：存在固定 \(\alpha>0\)，使原 Gaussian、原 \(V_R\) 与全部实数 R 满足

\[
\liminf_{R\to\infty,\ R\ {\rm real}}
\frac{E T_{w_R}(\mathcal O^{\alpha/R})}{V_R}>0 .
\tag{49.5}
\]

它若成立就给正累计保留响应；行列式可能漏掉平衡的两份正质量，故不声称此条件必要。

### 49.4 局部地板与严格校准

物理图度数至多六，条件自旋界给 \(|G_H(a,b)|\le\tanh(6\beta_c)\)。合法两边中心路径由此给一个显式正局部下界 \(L_w\le B_w\)，但原障碍单点占据概率和 Cauchy–Schwarz 仅给

\[
E L_w/V_w\le
\frac{2t^2}{1+t^2}\operatorname{sech}^2(6\beta_c)\,\frac{u}{\gamma},
\qquad t=\tanh\beta_c .
\tag{49.6}
\]

这只是对指定局部下界的上界，不是 \(B_w,T_w\) 或真实物理响应的上界。

主稿的十三点原 NN 高斯例子及其单个无限射线分量延伸，分别算出两个单路径响应之和严格大于它们实际联合部分恢复的响应。另一正方形例子明确采用不同的非负源，行列式为零而协方差为正。三例均按其确定性几何和源范围使用，不被解释为 RI 典型事件或完整全空间损失的反例。

唯一完整非贡献者独审由 /root/protected_patterns_continuation 完成，scoped PASS、零数学 R1；两位形成作者均已实际全文接收并接受完整审票与交接，root 已全文接收作者回执。文档、接收和导航不增加独审票。 见[第四十三批报告](../output/batch-43.md)、[完整独审](../msg/batch43-sequential-path-response-certificate-review.md)、[来源账](../input/batch43-source.json)、[范围](../msg/review-batch43-scope.md)与[第 42 批发布回执](../output/publication-batch-42.json)。正宏观响应、原始非高斯场及共形极限仍 OPEN。

## 50. 第四十四批：完整切口与正端点对响应测度

### 50.1 在实际图上恢复所有原边

[CFR 主稿](critical-full-cut-restoration.md)固定真实有限孔洞 S，完整保留 S 与 D 内部的所有原边。对于待恢复的原边 e 和相同保留源 \(X_D\)，增量精确等于
\[
 \delta_e(A)=
 \frac{t_e\,\operatorname{Cov}_{H_A}(X_D^2,\sigma_{p_e}\sigma_{a_e})}
 {1+t_eG_{H_A}(p_e,a_e)}
 =
 \frac{t_e\,\operatorname{Cov}_{H_{A\cup\{e\}}}
 (X_D^2,\sigma_{p_e}\sigma_{a_e})}
 {1-t_eG_{H_{A\cup\{e\}}}(p_e,a_e)} .
 \tag{50.1}
\]
前后图与各自分母不能混用。按任意完整次序求和就是实际 surviving-pair 损失。对所有次序平均得到权重
\(1/[m\binom{m-1}{|A|}]\)；独立辅助 Bernoulli 切口平均的导数及积分给同一恒等式。这一辅助参数不改变实际障碍法则。

把某条边放在最后，得到 \(d_S\ge m^{-1}\sum_e\delta_e(E\setminus e)\)。偶数长度交替 S/D 路径的精确计算表明，单靠这套一般有限代数不能删掉 \(1/m\)；该例没有宣称反驳原全空间 Gaussian 的平均估计。

### 50.2 严格局部下界与共同正常化

在真实度数至多六图中，保留边的三点 minor 有统一严格正下界。先恢复每个删除点的一条 anchor 边，再恢复余边，得到合法的完整增量下界及其 anchor 平均 \(L_S\)。常数
\[
 c_\star=\frac{2t^2(1-\tanh^2(6\beta_c))^2}{(1+t)^3},
 \qquad t=\tanh\beta_c .
 \tag{50.2}
\]
原普通 RI 的单点占据概率和 \(V_w\ge\sum_x w_x^2\) 却只给
\[
 E L_S/V_w\le6c_\star(1-e^{-u/\gamma}).
 \tag{50.3}
\]
这只是指定局部下界的上界，未界住实际完整响应。

MP130 的有限多端口正常化与交替环估计归功于 3.3.2。本批从有限 switching 重构重复标签也适用的 raw Wick 界，并证明固定有限 S、完整可和源的临界极限。两个 index 矩阵无需 PSD；显式降低切口传输，使谱半径严格小于一，才可支付共同分母及完整环级数。未证明 growing-hole 一致界或该分数的正概率，也未把四阶 cumulant 的产品上界反用成响应下界。

### 50.3 真正的无限删点损失与不同的上确界

对原普通 RI 障碍 \(\mathcal O^u\)、\(S_N=\mathcal O^u\cap J_N\)，完整恢复和 \(d_{S_N}\) 的窗口极限由 ORM 的实际临界一致域逼近支付。先固定原完整可和源 w 和 u；加源尾及定性临界零磁化输入之后才取极限。完整损失和 touching 部分各自单调，但它们的差不被宣称单调。

定义
\[
 \bar d_w(u)=\lim_N E d_{S_N}/V_w,\quad
 \mathcal C_w(u)=\sup_N E d_{S_N}/V_w,\quad
 L_w(u)=1-EV_w(D^u)/V_w .
\]
令
\[
 \tau_w(u)=V_w^{-1}\sum_{x,y}w_xw_yG_{xy}
              (1-e^{-u c_{xy}}),\qquad
 c_{xy}=\frac{2}{\gamma+g(x-y)}\in[1/\gamma,2/\gamma].
 \tag{50.4}
\]
重复端点为 \(c_{xx}=1/\gamma\)。这里 g 是每条有向 NN 边速率为一的普通探针 Green 核，\(\gamma=g(0)\)；不与 Ising 相关核混用。实际窗口极限满足
\[
 L_w=\tau_w+\bar d_w,\qquad
 \bar d_w\le\mathcal C_w\le L_w,\qquad
 0\le\tau_w\le1-e^{-2u/\gamma}.
 \tag{50.5}
\]
上确界保持在期望外，既不替换为 \(E\sup\)，也不默认有限窗口响应单调。

### 50.4 从两点源得到正 Stieltjes 核

写 \(A_{xy}(u)=E[1_{\{x,y\notin\mathcal O^u\}}G_{D^u}(x,y)]\)。
对 x 不等于 y，完整 ORM 作用于 \(\delta_x+\delta_y\) 时，两个对角费用精确相消，从而
\[
 I_{xy}(u)=G_{xy}-A_{xy}(u)
            -c_{xy}\int_0^u A_{xy}(s)\,ds
          =\tfrac12\mathcal I_{\delta_x+\delta_y}(u)
 \tag{50.6}
\]
是连续非降函数；\(dI_{xy}\) 是正无原子 Stieltjes 测度，而 \(I_{xx}=0\)。
真正 surviving-pair 损失 \(d_{xy}=G_{xy}e^{-uc_{xy}}-A_{xy}\) 满足
\[
 I_{xy}=d_{xy}+c_{xy}\int_0^u d_{xy}(s)\,ds,\qquad
 d_{xy}(u)=\int_{(0,u]}e^{-c_{xy}(u-s)}\,dI_{xy}(s).
 \tag{50.7}
\]
证明用连续 BV 乘积法则，允许响应测度有奇异连续部分。\(e^{c_{xy}u}d_{xy}\) 是原障碍条件于端点仍空时的相关损失，因此非降；并非声称未补偿的 \(d_{xy}\) 非降。

完整非负源的正测度求和给 \(\mathcal I_w=\sum_{x,y}w_xw_yI_{xy}\) 及对应测度恒等式。记 \(\mathsf F_w=\mathcal I_w/V_w\)，真实极限满足
\[
 \int_{(0,u]}e^{-2(u-s)/\gamma}\,d\mathsf F_w(s)
 \le\bar d_w(u)
 \le\int_{(0,u]}e^{-(u-s)/\gamma}\,d\mathsf F_w(s),
 \qquad
 e^{-2u/\gamma}\mathsf F_w(u)\le\bar d_w(u)\le\mathsf F_w(u).
 \tag{50.8}
\]
故零点一致；即使 \(\mathsf F_w=o(u)\)，相对比较仍有效。也有补偿非降的 \(e^{2u/\gamma}\bar d_w\) 和一个取值于 \([1/\gamma,2/\gamma]\) 的可测标量速率表示，无需商函数在零点连续。

### 50.5 实际原尺度的剩余条件及法则边界

上确界只有另证的加法界
\[
 |\mathcal C_w-\mathsf F_w|\le\tau_w.
 \tag{50.9}
\]
并未把真实极限的乘法上界赋予 \(\mathcal C_w\) 或一个 MP 下界分数。对原 \(w_R,V_R\)、任意规定的 \(u_R\to0\)、全部实数 R，
\(\bar d,\mathsf F,\mathcal C,L\) 的 liminf/limsup 一致。当前真正未支付的是例如
\[
 \exists\alpha>0:\quad
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
 \bar d_{w_R}(\alpha/R)>0.
 \tag{50.10}
\]
本批给此预算与正累计保留响应的等价，未证明正性。

主稿同时检查严格亚临界磁化率流混合 \(\mathbb Q_\beta^\chi\)：双 vacuum 的根点 singleton 原子至少 \(e^{-12\beta}/\chi_\beta\)。普通 RI 的 root-star 窗口不会只有一个孤立根点，故得到明确 TV 下界及指定方向的绝对连续性失败；未声称互相奇异或排除所有带误差的近似。临界 \(\chi=\infty\) 不能通过令亚临界参数为零得到归一化概率。固定非负电荷下的 Ising-kernel 容量随 \(\beta\) 的比较方向也不能把亚临界正下界直接转移到临界。

唯一完整非贡献者独审由 /root/batch42_independent_review 完成，scoped PASS、零数学 R1。root 与可用恢复作者均已实际全文接收并接受审票及交接，root 已全文接收恢复作者回执。原写作会话不可用，不假定其完成最终版本或审票接收；形成、接收和文档不增加独审票。 见[报告](../output/batch-44.md)、[完整独审](../msg/batch44-critical-full-cut-restoration-review.md)、[来源账](../input/batch44-source.json)、[范围](../msg/review-batch44-scope.md)与[第 43 批发布回执](../output/publication-batch-43.json)。正宏观预算、native 幅度、非高斯场、全部 Schwinger/OS/clustering 与 Möbius 联合命题仍 OPEN。

## 51. 第四十五批：真实邻点对预算与三种距离的分离

### 51.1 精确删星与实际可数孔洞

[CP 主稿](critical-neighbor-pair-response-budget.md)固定原临界最近邻耦合，令 \(t=\tanh\beta_c\)、
\[
 q_6=1+15t^2+15t^4+t^6,\qquad q_4=1+6t^2+t^4,\qquad
 c_-=\frac{t^2}{q_6},\quad c_+=t^2q_4.
\]
有限图中，先证明偶集合 \(A\) 的协方差不超过其全部无序二点协方差之和，系数恰为一。证明中的双倍耦合只属于有限复制分解。积分删去顶点 \(v\) 后，完整星形正常化 \(Q\) 保留在分母；固定 \(z_v=0\) 时，单步响应与删后图中所有实际邻点对的 \(\operatorname{Cov}(U_z^2,\sigma_a\sigma_b)\) 之和落在常数 \(c_-,c_+\) 之间。度数零或一及单源常数平方情形均正确给零。

任意有限或可数 \(S\) 先固定最终源 \(z=w1_{\mathbb Z^3\setminus S}\)，再按每点具有有限前驱的径向顺序逐点删除。每个旧预算项的图与源保持不变，非负预算随前缀增加；固定源的 ORM14–15 一致诱导域逼近把望远镜极限识别为真正临界补域响应。因此
\[
 c_-\,\mathcal B(S;w)\le d_S(w)\le c_+\,\mathcal B(S;w).
\]
有限二源代入又给逐项核界 \(0\le K_F(x,y)\le c_-^{-1}(G_E(x,y)-G_{E\setminus F}(x,y))\le c_-^{-1}G_E(x,y)\)，且对角为零。这是逐项比较，不是协方差差的 PSD 断言。替换有限窗口源与最终源的误差至多 \(2c_-^{-1}\|w\|_1\sum_{x\notin J_N}w_x\)，没有乘上删点个数。

### 51.2 两类短距离贡献可以明确去掉

以下距离均为 \(\ell^1\)，\(\chi_L=\sum_{|h|_1\le L}G_E(0,h)\)。在每个实际删后图中先对四点协方差作两通道上界、再对两点因子作 GKS 上界，最后才对普通 RI 取期望。平移源协方差的 Cauchy–Schwarz 与原边际 \(p_u=1-e^{-u/\gamma}\) 给
\[
 \frac{E\mathcal B_{\mathrm{near},L}}{V_w}\le60p_u\chi_{L+1}.
\]
这里没有独立删点、条件占据率下界或自适应图上的协方差单调性假设。

对任意删点实现，源对近对角块满足
\[
 \frac{\mathcal B_{\mathrm{diag},M}}{V_R}
 \le\frac{\chi_M}{c_-v_R},\qquad
 v_R=\frac{V_R}{\|w_R\|_2^2}.
\]
临界磁化率发散是明确引用的经典输入。完整 Gaussian 的移位重叠
\[
 A_R(h)=e^{-|h|^2/(4R^2)}
          \sum_xe^{-|x+h/2|^2/R^2}
\]
通过全实 \(R\) 的移位 Riemann 和证明 \(A_R(h)/A_R(0)\to1\)，再以固定有限正项部分和证明 \(v_R\to\infty\)。不假定任何临界指数、幅度或 \(v_R\) 的单调性。

### 51.3 剩余正预算的明确形式

令 \(u_R=\alpha/R\)，取
\[
 M_R=\left\lfloor\min(R^{1/4},v_R^{1/6})\right\rfloor\to\infty.
\]
以 \(\mathfrak t_R\) 表示 \(\mathcal B/V_R\) 中同时满足
\[
 \min(|x-v|_1,|y-v|_1,|x-y|_1)>M_R
\]
的真实逐步删点协方差和的期望。CP43–44证明
\[
 0\le\frac{E\mathcal B}{V_R}-\mathfrak t_R
 \le\varepsilon_R
 :=\frac{7500\alpha}{\gamma}R^{-1/4}
   +\frac{27}{c_-\sqrt{v_R}}\to0,
\]
\[
 c_-\mathfrak t_R\le\mathfrak d_R
 \le c_+\mathfrak t_R+c_+\varepsilon_R.
\]
完整方差损失与保留对响应 \(\mathfrak d_R\) 的差另由 \(2\alpha/(\gamma R)\) 控制。于是同一原模型、原源、原方差与全部实尺度上的正 liminf，等价于实际余项 \(\mathfrak t_R\) 的正 liminf。**这一正性仍未支付。** \(M_R\to\infty\) 不意味着三种距离达到固定倍数 \(R\)。

有限 switching 为每个余项提供两配对避连质量，但无限图陈述只使用加权有限自旋协方差极限，不臆造无限 current 全局事件极限。联合距离条件耦合 \(x,y\)，不能写成两个独立截断 profiles 的乘积。TV 仅是充分证书；七顶点图上的真实六循环给 TV 为零而响应严格正的校准，不作原 RI 平均的反例。另一指定有限 cut 证书保留同一顶点集、平方配分函数比与 cut 图自己的两个势，其中平方配分函数比至少为 \(\operatorname{sech}^2(\sum_{\rm cross}J)\)；没有获得低费用且两势足够大的典型 RI 事件。

[唯一完整独审](../msg/batch45-critical-neighbor-pair-response-budget-review.md)覆盖全部559行、CP0–47、CP26a/b/c及所有无编号部分；root与主要作者已实际完整接收并接受。主稿仅第3行状态变化，其余558行与独审初冻相同；中断的旧审阅不计票，形成/接收/文档均不加票。[来源账](../input/batch45-source.json)、[报告](../output/batch-45.md)、[采用范围](../msg/review-batch45-scope.md)与[第44批发布回执](../output/publication-batch-44.json)保留完整边界。B44不是本批数学前提；全部非高斯场、实网格/混合矩、OS/clustering与Möbius结论仍 OPEN。

## 52. 第四十六批：局部热导数、真实 RI 插入和有限正预算准则

### 52.1 真实删星损失与热导数

[TP 主稿](star-thermal-ri-positive-budget.md)令删前图为 \(H\)、删后图为 \(K=H-v\)，固定非负源 \(z_v=0\)，以 \(s\) 同时改变 \(v\) 的全部现存星边。记
\[
 \delta(s)=V_{H_s}(z)-V_K(z),\qquad \tau=\delta'(\beta_c),
 \quad t=\tanh\beta_c,\quad
 q_6=1+15t^2+15t^4+t^6,\quad q_4=1+6t^2+t^4.
\]
有限偶子集展开和 coefficient-one 邻点对协方差界，连同实际两通道 current 提升，给出
\[
 \frac{2(1-t^2)^5}{tq_6q_4}\,\delta(\beta_c)
 \le \tau
 \le \frac{4(1-t^2)}t\,\delta(\beta_c).
\]
左侧提升保留 \(\sinh s\cosh s\)、\(\cosh(s)^dD\) 的正常化以及有序源求和因子；右侧使用分子弹性界及 \(D/q_d\) 的双曲余弦混合单调性，不把系数界误当商的弹性界。度数零或一正确给零。无限诱导图只对有限星局部扰动求导，以有限系数和 \(\ell^1\) 源控制通过极限。

令实际逐点删除的源在查询前为 \(z_i=w1_{H_i-v_i}\)。占据点的总热预算 \(\Theta\) 与纯图删除预算双边可比，全方差望远镜另付适应源端点项。记 \(p_u=1-e^{-u/\gamma}\)，则最终固定保留源的真实响应满足
\[
 \frac{E\Theta}{U_\beta}-2p_uV_w
 \le E d_{O^u}(w)
 \le \frac{E\Theta}{L_\beta}+2p_uV_w.
\]
此处每个单步都是实际更新图；未把它替换为更大的完整图响应。

### 52.2 RI 条件占据的固定前缀证明

设 \(a\sim v\)。在命中 \(a\) 的轨迹族中选最小标签轨迹，按 canonical 首入 \(a\) 截面，在其向前路径开头插入 \(a,v,a\)。该固定长度映射保留 \(v\) 以外的整个占据集合，像测度成本为两次跳转的 \(6^{-2}\)。定义域包括目标本来已占据的轨迹；删去指定前缀给唯一逆，不要求原轨迹没有其他回路。故
\[
 P(v\in O^u\mid\mathcal F_{\mathbb Z^3\setminus\{v\}})
 \ge \frac1{36}\,1_{\{\exists a\sim v:\ a\in O^u\}}.
\]
若六个邻点都空，则目标也空；因此这不是无条件统一正有限能。每条有向边跳率为一时，轨迹强度相对离散跳链乘六，但跳转概率仍为 \(1/6\)。固定有限锚定集合 \(P\) 可用 DFS 回路得 \(6^{-2|P|}\)；没有将这一成本称作随尺度增长图样的统一正常数。

### 52.3 已支付的局部响应与仍未支付的宏观条件

取 \(a=v-e_1,b=v+e_1\)。在 \(v\) 占据而 \(a,b\) 最终空的事件上，有限度数条件场界给出正的邻点对协方差贡献。记
\[
 c_2=\operatorname{cap}\{-e_1,e_1\},\quad
 \Delta=\operatorname{cap}\{-e_1,0,e_1\}-c_2>0,\quad
 C_\beta=\frac{2t^2\operatorname{sech}^2(5\beta_c)}{q_6}.
\]
三点 Schur 补的分母是严格正的 killed Green，分子是避开两个点的逃逸概率平方，故这里的严格性已证明。完整 Gaussian 满足 \(w_R(v-e_1)w_R(v+e_1)=e^{-1/R^2}w_R(v)^2\)，因此
\[
 E d_{O^u}(w_R)\ge
 C_\beta e^{-1/R^2}\|w_R\|_2^2 e^{-uc_2}(1-e^{-u\Delta}).
\]
在 \(u=\alpha/R\) 上，右侧为已支付的 \(R^2\) 量级下界。**该保证下界除以 \(V_R\) 后趋零；实际归一化响应是否趋零未由此决定。**

对有限窗口全部兼容的已占据/已空历史，用 RI void law 的完整 inclusion-exclusion 计算查询占据的联合权重，再乘历史对应的真实热导数，得到有限量 \(T_\Lambda\)。不舍弃交错项，不把历史上的热导数搬到完整图。ORM 误差记为 \(E_N(w)\)，则
\[
 E d_{O^u}(w)\ge \frac{T_{J_N}}{U_\beta}-E_N(w)-2p_uV_w.
\]
因 \(V_w\le V_{J_N}(w)+E_N(w)\)，充分条件为
\[
 \frac{T_{J_N}}{U_\beta}
 \ge(\varepsilon+2p_u)V_{J_N}(w)
    +(1+\varepsilon+2p_u)E_N(w).
\]
此前提若成立就支付 \(E d/V_w\ge\varepsilon\)。本批没有证明其在每个充分大实数 \(R\) 上以同一 \(\varepsilon>0\) 成立，也没有宣称原始非高斯共形目标已解决。采用范围为一张全稿独立 PASS、0 数学 R1；形成与纯文档不计独审票。

## 53. 第四十七批：真实 RI 边界探索与单点热权重趋零

### 53.1 无遗漏的探索与双边预算

[BE 主稿](boundary-bfs-critical-thermal.md)先查询盒 \(J_N\) 的内边界，再从已占据点按确定 FIFO 规则查询未查邻点。每个 RI 占据点都有沿其双无限轨迹通向边界的盒内占据路径，故队列结束后没有隐藏占据点。每个非种子查询前已有 occupied anchor，历史只观察目标点外的 occupation，条件占据概率至少 \(1/36\)。

记 \(F_N=\sum_{\rm nonseed}\tau_i\)、\(\Theta_N=\sum_{\rm nonseed}X_i\tau_i\)，权重与源均使用真实查询前图。有限条件期望给 \(EF_N/36\le E\Theta_N\le EF_N\)。全方差删除望远镜、种子 full-loss 控制及 ORM 域误差给
\[
 \frac{EF_N}{36U_\beta}-E_N(w)-2p_uV_w
 \le E d_E(O^u;w)
 \le\frac{EF_N}{L_\beta}+E_{N-1}(w)+E_N(w)+2p_uV_w.
\]
种子边界账单控制的是 full loss，不再重复添加源费用。取最小有限 \(N(R)\ge\lceil R^2\rceil+2\)，使 \(E_{N-1}(w_R)+E_N(w_R)\le\|w_R\|_2^2/R\)，得到全实数 Borel 选择；不要求其增长率或预算随盒子单调。

### 53.2 一致可积、谱扩散性与仍未付事件

对所有有限盒、满足 \(V_{J_N}(w)>0\) 的非负源和 RI 水平，有限指数超鞅给
\[
 E\exp\!\left[\frac{F_N}{72U_\beta V_{J_N}(w)}\right]\le2.
\]
因此归一化预算不能靠罕见任意大峰支撑正均值。设 \(f_R=F_{N(R)}/V_R\)，原响应的正全实数 liminf 等价于存在固定 \(\varepsilon,p>0\) 使 \(P(f_R\ge\varepsilon)\ge p\) 对所有充分大实数成立。

单点条件方差和有限非负场 GHS（亦可用 DSS 协方差上界）给
\(\delta_{H,v}(z)\le(\sum_xz_xG_H(x,v))^2\)。临界零磁化经 DLR 给 \(G_E(0,x)\to0\)，从而协方差谱测度在原点无原子。完整 Gaussian 的 Fourier 和非负；谱局部化及 \(V_R\ge\|w_R\|_2^2\asymp R^3\) 因而证明
\[
 h_R=\frac{\sup_v(G_Ew_R)(v)^2}{V_R}\longrightarrow0
\]
对全部实数 \(R\) 成立，无需谱密度或幂指数。所有实际历史下 \(\tau_i/V_R\le U_\beta h_R\)。若 \(M_N=\sum_i(X_i-p_i)\tau_i/V_R\)，有限鞅差正交性给 \(EM_N^2\le U_\beta^2h_R\to0\)，且
\[
 P\!\left(\frac{\Theta_N}{V_R}<\frac{F_N}{72\log2\,V_R}-a\right)
 \le e^{-(\log2)a/(U_\beta h_R)},\qquad a>0.
\]
这些估计消除抽样误差，**没有产生固定正概率的宏观预算**。精确有限 cylinder 公式仍须完整保留 signed inclusion-exclusion；诱导路径反例仍禁止用无权 frontier 频率或 pristine 图响应替代实际热预算。

冻结正文、原来源与冻结记录保持不变。当前有界采用及完整新票/真实作者接收见[报告](../output/batch-47.md)、[独审](../msg/batch47-boundary-bfs-critical-thermal-recovery-review.md)、[来源](../input/batch47-source.json)和[范围](../msg/review-batch47-scope.md)。原场的非高斯性、唯一纯幂标度、全 Schwartz 联合矩、OS/clustering 和完整 Möbius/SCT 仍 OPEN。

## 54. 第四十八批：停止式证书与完整尺度区间

[停止式主稿](stopped-bfs-geometric-transfer-candidate-frozen.md)在 proposal 首次达到 \(\varepsilon V_R\) 时包含并执行越界查询，然后停止。令 \(H\) 为命中事件，单步上界 \(\tau_i/V_R\le Uh_R\) 给有限过冲；条件占据下界给 \(E\Theta_{\rm stop}\ge\varepsilon V_RP(H)/36\)。完整方差损失支配该实际部分和，所以
\[
 E d_E/V_R\ge\varepsilon P(H)/(36U)-E_N(w_R)/V_R-2p_u.
\]
种子损失省略为非负项，不额外扣费。互斥首达查询前 histories 的完整概率 \(\rho(A,B)\) 可有限求和；不得舍弃其 signed inclusion-exclusion 项。命中至少需要 \(\lceil\varepsilon/(Uh_R)\rceil\) 次查询。

对 \(\lambda\ge1,1\le r\le R\le\lambda r\)，Gaussian Poisson 和给 \(V_r\le V_R\le V_{\lambda r}\le\lambda^6V_r\)。full-loss 核逐项非负且切口单调，共同 RI 耦合因而给
\[
 E d_E(O^{\alpha/R};w_R)/V_R
 \ge\lambda^{-6}E d_E(O^{\alpha/(\lambda r)};w_r)/V_r-2p_{\alpha/R}.
\]
这项无探索的比较没有域误差，且明确保留网格端较弱强度。

若 \(\lambda>1,r_n=r_0\lambda^n,r_0\ge1\)，在 \(\alpha/(\lambda r_n)\) 的有限停止树上选取 cylinder 家族，使其概率 \(q_n^{\rm cert}\ge q_*>0\) 对所有充分大 \(n\) 成立，并按 ORM 使域误差至多 \(\min\{1/r_n,\varepsilon/(576(\log2)U)\}\)，则全部实数尺度的均值响应 liminf 至少为 \(\varepsilon q_*/(36U\lambda^6)\)。同一源移除包络 \(Q_E(w_{\lambda r},O^{\alpha/r})\) 还给一个可测事件，其概率至少
\[
 q_r-e^{-\varepsilon/(288Uh_r)}
 -1152(\log2)U\lambda^6p_{\alpha/r}/\varepsilon,
\]
且其上所有 \(R\in[r,\lambda r]\) 同时有 \(d_R/V_R\ge\varepsilon/(144(\log2)U\lambda^6)\)。这里 \(q_r\) 是弱强度首达概率；域误差满足前述阈值。比较先在未归一化 full loss 层进行，然后只除一次方差。

**没有找到满足统一正概率前提的证书族。** 该网格充分条件不是同一强度下的等价条件，也不是完整非高斯共形场目标的等价刻画。当前采用及独立新票、作者实际接受、第47批依赖见[报告](../output/batch-48.md)、[来源](../input/batch48-source.json)、[范围](../msg/review-batch48-scope.md)。全部原场目标仍 OPEN。

## 55. 第四十九批：不能只用既往 full loss 吸收前沿外反馈

[有限吸收障碍](frontier-error-absorption-obstruction.md)对 \(C_e=\operatorname{Cov}_H(U_z^2,\sigma_p\sigma_q)\) 与
\(M_e=2F_pF_q-2\sum_i z_iF_iG_H(i,p)G_H(i,q)\)
给出 \(C_e=0,M_e>0\) 的实际诱导路径和环图。过去删点的完整方差损失含端点费用，仍可为零；严格正 restricted Gaussian 版本可使 \(L_{\rm past}/M_e\to0\)。故不存在覆盖这些有限图/源/历史的固定 \(\kappa<1,K<\infty\)，使 \(C_e\ge M_e-E_e,\ E_e\le\kappa M_e+K L_{\rm past}\) 且没有额外余项。

取全实数 \(R\ge1,n=\lceil R^3\rceil\) 的 Gaussian 远尾例，虽然该比值趋零，原单位中的 \(M_e/V_R\le C e^{-R^4}/R^3\to0\)。这明确保留宏观 \(o(V_R)\) 容差的可能性。没有替换完整原模型，没有否定典型RI更新图估计，没有支付第48批正首达概率。

接下来的有效目标应保留可累积的源质量/分离或其他真实几何信息。当前采用及来源范围见[报告](../output/batch-49.md)、[独审](../msg/exploration-frontier-error-absorption-v2-review.md)、[来源](../input/batch49-source.json)、[scope](../msg/review-batch49-scope.md)。原非高斯共形目标仍 OPEN。

## 56. 第五十批：把 pair 响应的源分离写成有限 FK 质量

对实际有限零场图、非负源 \(z\)，[FK主稿](fk-source-mass-response.md)证明
\[
 D_H(u,v)=2\phi_H[Z_{C_u}Z_{C_v}1_{\{u\not\leftrightarrow v\}}]
       +\operatorname{Cov}_{\phi_H}\left(\sum_C Z_C^2,1_{\{u\leftrightarrow v\}}\right).
\]
余项由FKG非负；\(u,v\)可以不是实际边。因此 \(D_H(u,v)\ge2mn\,\phi_H(u\not\leftrightarrow v,Z_{C_u}\ge m,Z_{C_v}\ge n)\)。这可以直接代入已证明的邻点对预算；没有删边因子，也未证明它与完整预算等价。

对实际边 \(e\)，删边后 \(t=\tanh\kappa_e,g^-=G_{H\setminus e}(u,v)\) 给 \(D_H(e)=(1-t^2)(1+t g^-)^{-2}D_{H\setminus e}(u,v)\)，因子至少 \(e^{-2\kappa_e}\)。桥边情形恰为 \(2(1-t^2)A_eB_e\)；同侧源势乘积不能替换跨侧源质量。

未付输入仍是这些源质量/不连接联合事件在实际更新图上的累积下界，或有效利用非负协方差余项。不能通过两个质量边缘事件的FKG乘积、访问数量或与源无关的capacity直接支付。KS任意图点式推广仍是未证条件。见[报告](../output/batch-50.md)、[独审](../msg/batch50-fk-source-mass-response-review.md)、[来源](../input/batch50-source.json)、[scope](../msg/review-batch50-scope.md)。原非高斯共形问题 OPEN。

## 57. 第五十一批：已付 fresh leading 事件与两项转换缺口

在实际第一阶段域 D 上，小完整损失保留至少 cR³ 个盒内高势点。对独立于整个过去的新 RI level θ/R，精确二点容量和二阶矩给统一正条件概率的 R² 级采样。原临界有限盒 φ≥1 进一步给 χ_R≥aR/(12t)，因此采样得到的预增量适应源乘积满足 P_fresh≥kθ V_R，kθ=θca⁴/(768γCw)>0。详见[主证明](actual-domain-fresh-ri-potential.md)与[补充](critical-linear-susceptibility-leading-event.md)。

原 level α/R 可合法分为两个独立 level α/(2R)：第一阶段大损失已给期望响应下界；小损失时上述几何概率已付。未付的是 (i) 二点主项到真实四点 thermal covariance 的转换，(ii) 同一新增量内随后删点引起的图和适应源变化。不得把预增量势当作后续热响应，亦不得把同增量的条件查询当作新独立 RI。

[报告](../output/batch-51.md)、[两对象完整独审之一](../msg/actual-domain-fresh-ri-sampling-independent-review.md)、[补充独审](../msg/linear-critical-susceptibility-fresh-ri-review-addendum.md)、[来源](../input/batch51-source.json)、[scope](../msg/review-batch51-scope.md)。不采用未知指数、原响应或非高斯共形极限；原目标 OPEN。

## 58. 第五十二批：不能用任意图统一上比较丢掉 FK 余项

第50批精确 D=2M+Q 中 Q≥0，但[固定耦合诱导梯子](fk-source-mass-upper-comparison-obstruction.md)给 D/(2M)≥ρ^(-⌊N/2⌋)→∞，ρ∈(0,1)。两个目标始终邻近，原图最大度三；κ固定可取βc。严格正源的扩展依赖随N退化的最小系数，没有得到原完整Gaussian源的反例。

故 M 的源分离条件仍只是充分条件，不能由普遍 Q≤CM 升为必要或等价预算。研究应直接保留非负余项或使用原源/实际域信息；原RI历史上的宏观概率仍未付。[报告](../output/batch-52.md)、[独审](../msg/fk-source-mass-upper-comparison-independent-review.md)、[来源](../input/batch52-source.json)、[scope](../msg/review-batch52-scope.md)。原问题 OPEN。

## 59. 第五十三批：整cut接口绕过顺序比较，留下切断几何

[完整证明](whole-cut-fk-severing-capacity.md)在任意有限实际域H、固定删点C、非负保留源z上给 d=φ(A−T_C)−Cov(T_C,1_BC)/φ(BC)，两项非负。第一项逐配置就是被cut真正切断的源对质量。独立RI对内部pivotal集P_xy的充分事件概率精确为 exp(−u cap{x,y})−exp(−u cap({x,y}∪P_xy))，没有端点独立性假设。

自由诱导盒的两个二次型分别收敛，给实际无限域响应≥有限下界的limsup，随机past时先取每个有限期望再limsup。无需差本身单调、无限pivotal律或无限全闭条件事件。枢轴只是充分事件，全开四环已示范多点cut超出它。

未付输入是V_R尺度的真实切断质量；第51批leading事件尚未桥接到此。见[报告](../output/batch-53.md)、[独审](../msg/whole-cut-fk-severing-capacity-independent-review.md)、[来源](../input/batch53-source.json)、[scope](../msg/review-batch53-scope.md)。原目标 OPEN。

## 60. 第五十四批：已付单轨迹见证与未付真实损失积分

[新证明](isolated-ri-trajectory-leading-witness.md)以cap_g(J_floorR)≤56R控制Poisson hitting-box轨迹均值，再由Campbell截断从第51批并集事件提取成功轨迹型。恰好一条hit-box轨迹且它成功的条件概率≥e^(−56θ)/(8Bθ)，其预增量标记≥ca⁴V_R/(344064γCwBθ)。

实际full-loss在此事件上支配该轨迹有限box trace的损失J_R，并给精确e^(−λ_R)u∫成功型J_R dν接口。盒外云没有被条件化掉，只用完整方差单调性忽略。未证明J_R与leading标记的下比较；不能宣称单轨迹内thermal或图更新问题解决。见[报告](../output/batch-54.md)、[独审](../msg/isolated-ri-trajectory-leading-witness-independent-review.md)、[来源](../input/batch54-source.json)、[scope](../msg/review-batch54-scope.md)。原目标 OPEN。

## 61. 第五十五批：有限热补偿与重复费用

[系数一补偿](thermal-response-loss-compensation.md)对H、K=H−A及保留v，同步变化两图现存star耦合，正current分子按{零、正偶、奇}分类，得到 −mL≤L'≤m coth(s/2)L。原耦合处τ_K≥τ_H−m coth(β/2)·真实此前full-loss，反向τ_K≤τ_H+m·该loss，m≤12。包括被删Gaussian源系数，未把当前域替换为原始响应。

但加权累积费用仍含(Σa_i) L_final；限制Σa_i≤1只得原单点o(V_R)响应的平均，不能生成宏观正下界。下一关键仍是无需反复收费的真实轨迹损失或FK切断几何估计。见[报告](../output/batch-55.md)、[独审](../msg/thermal-response-loss-compensation-independent-review.md)、[来源](../input/batch55-source.json)、[scope](../msg/review-batch55-scope.md)。原目标 OPEN。
