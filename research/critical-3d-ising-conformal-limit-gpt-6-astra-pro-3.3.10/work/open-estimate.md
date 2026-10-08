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
