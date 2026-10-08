# 下一项实际模型估计：范围、归一化与退出标准

日期：2026-10-09。与 [第一批报告](../output/batch-01.md) 配套。本文件保留未闭合条件，不把连续 Ward 假设或重新表述的共形性计作已证原模型估计。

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

证明其趋零需要实际源输运抵消或真正的不均匀网格粗粒化比较。简单格点置换被密度障碍排除；零耦合响应没有证明 (5.1) 或 (5.2)。原 native unit 已有相应源输运表述，本批不把再次写出 (5.2) 当成新的动力学推进。

## 6. 对完整题面的剩余条件

尚未在本 unit 内贯通：题面固定纯幂归一化下的全网格场与全部混合矩；非零性、非高斯性及 OS 条件；所需分离点光滑核与完整 Möbius 有限变换的域；实际应力、迹与特殊共形响应。内部已有场极限与正则性工作可以逐项按其真实规范化和量词接入，不能只因题名或摘要而采纳。

对下一批的退出标准：至少提供一个此前未得的原模型临界上界、一个与实际 $Q^a$ 直接连接的闭合 Ward 构造，或一个能改变研究方向的严格障碍。若只能从上述条件出发重述共形结论，应记录缺口并转向其他实际估计，避免无新证据的重复核验。
