# 第十四批：真实非高斯信息、能量平方响应与温度链

Unit **Ising 3.3.8**。Lacia / root 汇编。研究日期：2026-10-12 UTC。

**原始完整联合命题仍未证明，也未被严格否定。** 本批把若干原模型中的量真正联系起来：固定正噪声下的双向非 Gaussian 信息与正源四阶亏损平方可比；该信息进一步由原两源查询历史的实际删边方差损失刻画。另一方面，原严格次临界能量响应获得无分支的平方温度预算；正探针的双温度比较提升到同一可数温度链的最大估计。最后，一项定量观察尺度障碍说明：已付的 HC 比较窗口仍处在通常 susceptibility-volume 规范退化的区域。

四份主体分别为 [NI](../work/information-response-batch-14.md)、[SR](../work/spectral-response-batch-14.md)、[GR](../work/geometry-response-batch-14.md)、[OE](../work/thermal-observation-escape-batch-14.md)。证明、指定非作者审查、作者接收和精确身份分别记录；报告整合不增加独立证明票。并发 main 中与本批局部能量窗口重叠且更强的成果，已单独归回其实际来源。

## 1. 原始目标与接续基线

[完整题面](../input/problem.md)要求原三维单位耦合、零磁场、最近邻铁磁 Ising 的无限体积**临界自由态**。需要同一固定 `c>0` 和 `Delta_sigma` 属于 `(1/2,1)`，使

\[
 \Phi_a(f)=c a^{3-\Delta_\sigma}
             \sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

沿**所有正实网格** `a` 趋零，在强 `S'(R^3)` 中收敛为同一个随机分布，并且任意有限实 Schwartz 列表的所有混合矩同时收敛。该极限必须有严格非 Gaussian 探针，满足含聚类的完整标量 OS 公理，分离点 Schwinger 函数光滑，二点严格规范成 `|x-y|^(-2 Delta_sigma)`，且对题面允许的全部有限像 Möbius 变换协变，包括特殊共形变换。

本批不改变这些量词。以下方差规范

\[
 \phi(u)=e^{-|u|^2},\qquad
 A_N^2=E_c\left(\sum_x\phi(x/N)\sigma_x\right)^2,
 \qquad
 \widehat\Phi_N=A_N^{-1}\sum_x\sigma_x\delta_{x/N}
 \tag{B14.1}
\]

仍未识别为一个固定常数乘一个固定纯幂。已知方差规范下的紧性、矩传递或条件尺度判据，都不自动成为题面的固定规范全序列结论。

上一批数学提交为 [0f8ace0e](https://github.com/TheorySwampland/ising-model/commit/0f8ace0e664aa5fcf6bf42a5e83f1f3c744fe222)，完整回读后回执提交为 [7a276a33](https://github.com/TheorySwampland/ising-model/commit/7a276a339091868c85669915d3cac791dc50d80d)。本批从仓库接续，不假定旧会话未提交内容保存。先固定当前 main [63a39a23](https://github.com/TheorySwampland/ising-model/commit/63a39a234d604e289221b6c7de66893e6e23f8b2)，完整核对十四个 unit 子树，摄取五个变化 unit 的当前正文和报告。其余九个目录不变，仅沿用此前真实阅读范围。

初始 compare 恰返回 300 个路径，不能当作完整文件差异。全部十四项另以两端目录身份核对。形成后再次读取 [354c8512](https://github.com/TheorySwampland/ising-model/commit/354c85128888d7f3209c3daeb93a1d005400b5ff)，三项并发提交的 219 路径清单完整；重新核对目录后确认仅 plain-3 和 3.3.3 改变。本批仅写 3.3.8，实际发布父提交还须在发布时再次确认。

## 2. 各 unit 的成果与当前缺口

各 unit 地位平等。下表以已读证明的前件和实际对象判断，不按编号、模型名或报告中的通过标签排序。“继承”表示目录未变，未把旧局部阅读升级为新的全文审查。完整路径、blob、阅读范围见[十四 unit 摄取](../msg/concurrent-intake-batch-14.md)和三份[原能量](../msg/read-only-audit-base-batch-14.md)、[尺度信息](../msg/read-only-audit-scale-batch-14.md)、[几何](../msg/read-only-audit-geometry-batch-14.md)审计。

| unit | 当前已付内容与采用边界 | 原题仍需的新估计 |
| --- | --- | --- |
| plain base | 继承尺度比、正则变化与固定振幅的分层判据；本批另读原 pointwise 上界来源。 | 实际尺度比收敛与有符号振幅积分。 |
| plain-2 | 继承切场欧氏性、分离解析、反射正性；本批完整读有限响应范围、同温 susceptibility 收缩和有限非均匀热衰减。 | 全序列选择、非 Gaussian 下界、SCT；严格次临界结果的临界一致性仍逐项支付。 |
| plain-3 | 新 marked-edge Gram 与 ratio dispersion、临界能量曲率和 homogeneous defect 窗口。后置完整摄取还给实际局部能量 `o(N^4)` 的两分支合并、新热谱窗口和移动 pole 约束。 | 尚未选定 classical 残数分支；热参数与真实空间 dilation 不同；实际 crossover 信息与场尺度选择仍有缺口。 |
| defect | 继承任意有序耦合的全偶阶 Wick 增量及重复标记范围。 | 有序耦合不等于物理伸缩；未付宏观体场非 Gaussian 下界。 |
| 3.3.1 | 继承实际第二 current 条件投影和已查询并集 split；本批完整重读 finite arbitrary-observer NB2 作为 SR 输入。 | 带真实权重的 hidden-first-current 中段成本。 |
| 3.3.2 | 继承正 classical 分支热窗口证书、全删除 normalizer 逆损失与四阶误差。 | 真实 occupation 和所需 row 上界，证书仍不是 Binder floor。 |
| 3.3.3 | QAC 在明示固定密度、正质量和 collapse family 上已付正 selected moment；ACM、FFB、TPG 分别给实际条件响应和 fresh reference 控制。后置 MPC 已证明原 raw-current 质量证书衰减。 | 增强分量额外贡献、原 natural posterior 与实际终端 Gaussian 池的有符号比较；不能把 fresh 后验替换成 natural 完成核。 |
| 3.3.4 | 继承 generating marks 的实际 split、原有限临界 cell kernel。 | 未被 marks 捕获的部分、真实未来 score 加权 occupation。 |
| 3.3.5 | 继承真后验绝对 Hessian 预算和四阶缺陷尺度传播。 | 相对初始 normalizer 与实际好尺度相交；绝对预算不选定幅度。 |
| 3.3.6 | 继承有限非负磁强的真实边界比较及其分母。 | 比较半径的增长率、固定比例尺度控制和非 Gaussian 正下界。 |
| 3.3.7 | AP 支付原条件自旋核、共同实际平面和有限 aperture 响应；小 aperture 稳定后果另需 H2。RO/TS 只按报告范围归位。 | 宏观 aperture 与完整 boundary 半径代价；不能由有限核唯一性推出场极限唯一性。 |
| 3.3.8 | 本批真实 KL／posterior／有符号熵响应、无分支能量平方预算、可数正源温度链及 HC 观察窗口障碍。 | 实际物理尺度 covariance 收敛与相对长度、固定纯幂、非 Gaussian 正下界和完整 OS／Möbius。 |
| 3.3.9 | CC 支付微观偶边条件律及完整单 current 有限性；TA 保留真线性 trace、其条件均值与全部响应项。MUI/TE 按报告范围。 | separated response-root 会合、实际迭代尺度控制；原线性 trace 已有 Lee–Yang，非线性条件均值场则未获同一性质。 |
| 3.3.10 | SP 精确连接原两源全部查询历史和四阶删边损失；PV 支付固定有限键导数；GT 支付被舍弃应力子空间响应。 | growing-volume 的有符号应力和保留子空间实际 pseudoinverse 预算；固定键微分不能无成本求和到全部物理应力。 |

两处新的路线归位尤其影响后续判断。QAC 已修复的 selected moment 不能仍列为同一假设 family 上的缺项；MPC 的 raw-current 平方质量证书则已经被证明趋零，不能仍把“它是否有固定正下界”当作待付希望。MPC 尚未控制证书上方的 selected 物理矩、增强贡献或最优预测。这与 QAC 相容。详见[后置 MPC 摄取](../msg/postfreeze-scale-intake-batch-14.md)。

## 3. 真实非 Gaussian 信息的平方律

主稿：[NI1–NI66](../work/information-response-batch-14.md)。指定完整非作者审查：[NI review](../msg/review-information-response-batch-14.md)。

在同一个真实零场 Ising 态中，取固定有限向量 `X_i=sum_x c_i(x) sigma_x`，每个系数由同一个非负可和 `r` 支配。令

\[
 Y_h=\sum_xr(x)\sigma_x,\quad H=EY_h^2\le H_0,
 \quad \Delta_h=3H^2-EY_h^4,\quad d=\min(1,\Delta_h).
\]

这是**绝对**四阶 cumulant 亏损，不除以 `H^2`。固定任意正定 Gaussian 噪声 `D`，只要求 `d_-I<=D<=d_+I`，令 `p` 为原 `X+G_D` 密度，`C=EXX^T`，`Sigma=C+D`，`gamma=gamma_Sigma`。允许 `C` 奇异，噪声可小但固定；常数不声称对消失噪声一致。

两向真实信息满足

\[
 \boxed{D_{\rm KL}(p\Vert\gamma),\quad
        D_{\rm KL}(\gamma\Vert p)\le Kd^2.}
 \tag{B14.2}
\]

若 `K^(4)` 是原联合第四 cumulant 张量，则在 `Delta_h` 小时，两向有**同一个**首项：

\[
 \boxed{
 D_{\rm KL}^{\pm}
 =\frac1{48}
   \big\|(\Sigma^{-1/2})^{\otimes4}K^{(4)}\big\|_F^2
       +O(\Delta_h^{5/2}).}
 \tag{B14.3}
\]

这里对所有有序 tensor 指标求和。因子 `1/48` 来自第四 Hermite 的 `4!` 正交配对和 KL Taylor 展开的 `1/2`，不是一维公式的无证明套用。

证明的关键是把局部级数与全局尾分开支付。仅对**非负**源使用 Lee–Yang，再以带明确随阶数增长常数的插值／极化得到 signed 和 complex 混合 cumulant。Gaussian 卷积的复积分移到 `eta=Sigma^-1 y` 后，二次项准确匹配；在任意固定倍数的对数增长窗口内，真实 density ratio 有四阶 Hermite 展开。窗口外则由 Jensen 得到真实密度的下界和 `|log(p/gamma)|<=K(1+|y|^2)`，与实际 sub-Gaussian 尾一起支付两向 KL。没有假定全局 chi-square 距离在小噪声下有限。

若正包络本身是一个被观察坐标，还得到反向下界。对任意正源 `Y`，方差 `H_Y`、绝对亏损 `Delta_Y`、该坐标噪声方差 `v>0`，

\[
 D_{\rm KL}^{\pm}
 \ge \frac{e^{-1}\Delta_Y^2}{4608(H_Y+v)^4}.
 \tag{B14.4}
\]

用正源的零点乘积在一个固定低频上比较 cosine，再以 TV 与 Pinsker 得到此式；不需要 `H_Y` 的额外正下界。未观察的 envelope 只提供上界，不能把它的亏损当作每个更小 signed probe 的信息下界。

## 4. 实际非线性预测与完整协方差漂移

令 `W` 是由同一个 `r` 支配的另一固定 Ising 源向量，`U=X+G_D`，`B=E[WX^T]Sigma^-1`。本批还证明

\[
 \boxed{
 E|E[W\mid U]-BU|^2\le Kd^2,
 \qquad E|\nabla\log(p/\gamma)(U)|^2\le Kd^2.}
 \tag{B14.5}
\]

条件期望始终取原联合自旋与 Gaussian 噪声的实际后验。减掉的是 Gaussian linear conditional mean；普通预测能量即使在 Gaussian 情况也不必消失。两个矩阵 `C,D` 不必交换，证明只求逆 `Sigma` 和固定正 `D`。

对真实物理参数 `t=log N`，把 `V=partial_t X` 也置于同一个方差有界正包络下，得到精确有符号熵导数

\[
 \boxed{
 \partial_tD_{\rm KL}(p_t\Vert\gamma_t)
 =E\left[
  \{E[V\mid U]-E[VX^T]\Sigma^{-1}U\}
       \cdot\nabla\log(p_t/\gamma_t)(U)\right],
 \quad |\partial_tD_{\rm KL}^{+}|\le Kd_t^2.}
 \tag{B14.6}
\]

`dot C=E[VX^T+XV^T]` 完整保留。若把 B14.3 的首项记为 `Q_4`，还有 `partial_t D_KL^+=dot Q_4+O(Delta_h^(5/2))`，其中

\[
 \dot Q_4=
 \frac1{24}\dot K^{(4)}:A^{\otimes4}:K^{(4)}
 -\frac1{12}K^{(4)}:(A\dot C A)\otimes A^{\otimes3}:K^{(4)},
 \qquad A=\Sigma^{-1}.
\]

第二项不能因为“相对 Gaussian”而删掉。Gaussian covariance score 通过精确一、二阶矩匹配消去积分中的对应项，随后真实 continuity identity 给 B14.6；这并不假设 covariance 恒定。导数首项的证明重新支付了真实 derivative 的尾，未对一个仅有一致上界的余项直接求导。反向 KL 的相同导数展开未被本稿声称。

现有 JI 的原 normalizer 导数与 tile bound 使上述条件适用于每个固定有限实 Schwartz 列表及其真实 dilation 速度，覆盖所有充分大实 N。它们是实际信息的估计，但还不是 RL13 的**物理相对 score 平方根长度**。NI 给出一个精确校准：在固定 `J=0` 两个独立 Ising 自旋上缓慢旋转二维源，covariance 和两向 KL 均恒定，物理 Fisher 能量可积，但四阶矩振荡、联合律没有极限。它只否定这一一般推理捷径，明确不属于题面的临界单位耦合尺度路径。

## 5. 信息与原两源查询历史的连接

采用 3.3.10 已完整读过的 SP 主稿与指定审查，取 B14.1 的正标量 `X_N=widehat Phi_N(phi)`，方差恰为一。原两源历史的 prior 是

\[
 \nu_N(x,y,h)=A_N^{-2}\phi(x/N)\phi(y/N)G_c(x-y)
                    \pi_{x\to y}(h).
\]

它是总质量一的真实正概率法；`K_h` 包括**每一条零查询边**和奇 trail。固定源完成先于固定 N 的可和源混合，不假定平均 lifetime 有限。令 `C_{N,K}` 为删掉这些键后的实际 free Ising 方差，仍用原 `A_N` 规范，定义

\[
 L_N=E_{\nu_N}[1-C_{N,K_h}],\qquad 0\le L_N\le1.
\]

这个 deleted Ising law 不是原自旋 posterior。SP 已付的恒等式给

\[
 \Delta_N=3-E_cX_N^4=3L_N+\epsilon_N,
 \qquad 0\le\epsilon_N\le C(q_a^2+a^3),
 \quad q_a=A_N/N^3,\quad a=N^{-1}.
 \tag{B14.7}
\]

源访问与 wrong-first-hit 成本 `q_a^2`、重复物理标记成本 `a^3` 分开保留。SP 的正 bump 方差条件在此实际规范下取 `rho=e^12 phi` 即支付；未给未证的异常纯幂规范填入同一条件。原红外上界给 `q_a^2<=CN^-1`。于是对每个固定 `v>0`，

\[
 \boxed{
 c_vL_N^2\le D_{\rm KL}^{\pm}(X_N+\sqrt vG)
 \le C_v(L_N+q_a^2+a^3)^2
 \le C_vL_N^2+C_vN^{-2}.}
 \tag{B14.8}
\]

KL 的参照 Gaussian 是方差 `1+v`；左、右箭头均指与这个匹配 Gaussian 的两向 KL。若实际亏损小，还得到

\[
 D_{\rm KL}^{\pm}
 =\frac{(3L_N+\epsilon_N)^2}{48(1+v)^4}
       +O_v((3L_N+\epsilon_N)^{5/2}).
 \tag{B14.9}
\]

这给一个具体原模型对象：要保持可见的非 Gaussian 信息，需要原历史造成持续的方差损失。反过来，若损失趋零，固定正噪声下的信息随之趋零。本批并未证明哪一种实际发生。查询步数大只是一种必要成本，不能替代 `L_N` 的正下界；固定键响应定理也没有控制 `L_N` 随整个物理尺度的有符号变化。

## 6. 无分支的原能量平方响应

主稿：[SR1–SR35](../work/spectral-response-batch-14.md)。完整非作者审查：[SR review](../msg/review-spectral-response-batch-14.md)。

固定 `0<beta_*<=beta<beta_c`，以每条无向最近邻键一次的约定，`p(beta)` 是每点 log partition，`chi_beta=sum_x G_beta(x)<infinity`。本批在两个未选定的 classical 振幅分支上均证明

\[
 \boxed{
 0\le p''(\beta)\le C\sqrt{1+\chi_\beta'/\chi_\beta},
 \qquad
 [p''(\beta)]^2\le C[1+\partial_\beta\log\chi_\beta].}
 \tag{B14.10}
\]

这里 `p''` 是 bond-energy susceptibility；若采用含 `beta^2` 的 specific-heat 约定，需要保留该显式因子。

原 marked-edge DSS Gram 与 correlation-ratio dispersion 来自 plain-3。本批的新选择是全空间**可和**权重 `H_u=sqrt(G_beta(u-a)G_beta(u-b))`，其质量与同温度完整 `chi_beta` 可比。一个 marked edge 的全 spin-pair covariance row 记为 `A_i`，全 energy row 记为 `B_i`，正确方向计数是 `sum_i A_i=chi'_beta`、`sum_i B_i=p''`。近场花费 `CR`，远场由同一个加权 barycenter 花费 `CA_i/(R chi_beta)`。优化 R 即得 B14.10，无须假设任何临界相关指数。

同一个实际 energy covariance kernel 先对有限支撑 signed 键源给出下界与上界，再按中心化能量和的 `L^2` 延拓覆盖所有 `ell^2` 键源；每个 momentum 的连续三乘三 Fourier 矩阵也满足

\[
 \operatorname{Var}\sum_e b_e(\sigma_e-E\sigma_e)
 \le C\sqrt{1+\chi_\beta'/\chi_\beta}\sum_e b_e^2,
 \quad
 0\preceq\widehat{\mathsf E}_\beta(k)
 \preceq C\sqrt{1+\chi_\beta'/\chi_\beta}\,I_3.
 \tag{B14.11}
\]

这控制原能量谱，不声称 Fourier 随温度单调。compact subcritical 区间的 Lebowitz 可和包络支付所有有限盒到无限态及微分 passage。

温度积分给

\[
 \int_{\beta_1}^{\beta_2}[p''(b)]^2db
 \le C\left[\beta_2-\beta_1+
             \log\frac{\chi_{\beta_2}}{\chi_{\beta_1}}\right].
 \tag{B14.12}
\]

另采用 plain-2 同温度有限响应收缩和既有 `chi_(beta_c-epsilon)<=C epsilon^-2`，本批组合出

\[
 \boxed{
 \int_{\beta_*}^{\beta_c-\varepsilon}[p''(b)]^2db
 \le C[1+\log(\varepsilon_0/\varepsilon)],
 \qquad
 \forall\alpha>0:\ 
 \int_{\beta_*}^{\beta_c}(\beta_c-b)^\alpha[p''(b)]^2db<\infty.}
 \tag{B14.13}
\]

分部积分边界明确处理。无权临界平方积分、有限临界 `p''`、确定的 susceptibility 指数均未被证明。两个 pressure Bregman 增量的和还由 `Ch^(3/2)[h+log(chi_2/chi_1)]^(1/2)` 控制；这是 pressure density，不是无限 homogeneous spin laws 之间未定义的 likelihood。

### 局部能量窗口的并发归属

SR 的另一部分在 `A_c>0` 前提下独立推导了实际局部 cooling path 上的 `N^3+N^4 mathfrak D_N^(1/4)` 方差上界及完整 spin-law 两向 KL／TV。形成后读取的 plain-3 crossover-energy-response **(17)–(21)** 已有同一窗口；其更广路径和零振幅 bubble 分支还给无分支 `sup Var E_N=o(N^4)`，从而固定 `theta=t/N^2` 的全自旋 KL／TV 趋零。

这部分明确作为独立推导和本 unit 内组合保留，**不列为相对最新 main 的独有成果**。其更强并发前提未回填 SR 冻结证明。详见[后置原能量摄取](../msg/postfreeze-native-intake-batch-14.md)。真实 variance crossover 的增长参数成本、物理 dilation 相对长度及非 Gaussian floor 仍未因此支付。

## 7. 同一个可数温度链上的正探针最大控制

主稿：[GR](../work/geometry-response-batch-14.md)。指定完整非作者审查：[GR review](../msg/review-geometry-response-batch-14.md)。

在有限图上，对一条有序耦合链采用嵌套 FK 配置。每次正源质量为 `R_C` 的粗簇形成时，按旧子簇质量 `R_A/R_C` 选取旧簇的公平颜色；零质量簇另有固定一致规则。跳过中间层后，祖先选择概率望远镜，仍是同一个端点颜色核。因此正源磁化 `M_r` 对**完整旧颜色历史**成为 martingale。

固定 `0<=beta_-<=beta_+<=beta_c`、非零非负 `r` 属于 `ell^1(Z^3)`，并取任意预先给定的可数 `T` 包含端点且包含于 `[beta_-,beta_+]`。有限温度链与有限 free volume 的共同紧致构造、确定性 `ell^1` 源尾和 cylinder test 的 monotone class 延拓，给原无限 free Ising 态的一份共同 coupling。于是

\[
 \boxed{
 E\sup_{\beta\in T}|M_r^\beta-M_r^{\beta_-}|^2
       \le4[V_{\beta_+}(r)-V_{\beta_-}(r)],
 \quad
 E\sup_{\beta\in T}|M_r^\beta-M_r^{\beta_+}|^2
       \le9[V_{\beta_+}(r)-V_{\beta_-}(r)].}
 \tag{B14.14}
\]

常数不随所取温度数增长。物理 N 没有被选子序列；仅构造 coupling 使用有限盒紧致子列。没有宣称所有实 beta 上的 càdlàg 过程或未定义的不可数 supremum。

对一个固定非零非负 Schwartz `f`，取充分大实 `N`、`0<=h_N<=beta_c/2`，用原 `A_N` 规范；`T_N` 是预先给定、包含两个端点且落在 `[beta_c-h_N,beta_c]` 的可数集合。既有 HC 给

\[
 E\sup_{\beta\in T_N}
 |\widehat\Phi_N^\beta(f)-\widehat\Phi_N^c(f)|^2
 \le9\frac{V_{c,N}(f)-V_{\beta_c-h_N,N}(f)}{A_N^2}
 \le C_f\min\{1,\sqrt{h_N\chi_{\lfloor N\rfloor}}\}.
 \tag{B14.15}
\]

固定高阶最大差矩由 Doob 和原正源 Wick 上界支付，当 `h_N chi_floorN->0` 时也趋零；原观测本身的高阶最大矩只是一致有界。coupling 可依赖 N、固定 f 和可数 T；未付多个不同正源同时成为 martingale。

同一份 coupling 对所有由同一 r 支配的 Hilbert 系数仍有 TC 式**成对**二次矩上界，但一般 signed 源有真实漂移，不能直接套 Doob。两相邻自旋的 signed probe `sigma_1-sigma_2` 方差 `2(1-tanh J)` 随 J 下降，排除了它沿增大耦合方向成为平方可积 martingale。该反例只否定这一 martingale 升级，不否定所有其他最大估计。任何令每个单点自旋都成为该方向 martingale 的构造也会因二值极端性而冻结全部自旋，无法改变 Ising 边缘律。

## 8. 保留临界方差的 HC 窗口仍低于通常观察尺度

主稿：[OE1–OE19](../work/thermal-observation-escape-batch-14.md)。完整非作者审查：[OE review](../msg/review-thermal-observation-escape-batch-14.md)。

为区分原临界截断量和冷态完整量，记

\[
 C_N=\sum_{\|x\|_\infty\le\lfloor N\rfloor}G_c(x),\quad
 \chi(\beta)=\sum_xG_\beta(x),\quad
 \beta=\beta_c-h\ge\beta_*,\quad h>0,\quad\varepsilon=hC_N.
\]

原 scalar Lebowitz 响应精确给 `chi'<=6chi^2`，临界 divergence 因而给 `chi(beta_c-h)>=(6h)^-1`。原正 Stieltjes 比较同时给 `C_(RN)<=K R^2 C_N`，同一个 K 对全部充分大实 N 和全部 `R>=1` 一致。真实 susceptibility endpoint 概率

\[
 P_\beta(X=x)=G_\beta(x)/\chi(\beta)
\]

满足

\[
 \boxed{P_\beta(\|X\|_\infty\le RN)\le6KR^2\varepsilon.}
 \tag{B14.16}
\]

对任意固定 `eta` 属于 `(0,1)`，令 `xi_beta(eta)` 为该概率的半径分位数。若 `epsilon<=eta/(12K)`，则

\[
 \boxed{\xi_\beta(\eta)
       >\sqrt{\frac\eta{12K}}\frac N{\sqrt\varepsilon}.}
 \tag{B14.17}
\]

离散半径严格取整在正文与审查中处理。因此 `h_N C_N->0` 时，完整 susceptibility 比 `C_N` 大无穷倍，端点质量逃出每个固定倍数 N。固定非零 Fourier 参数还满足

\[
 0\le E_\beta e^{iq\cdot X/N}
 =g_\beta(q/N)/\chi(\beta)
 \le C\varepsilon\max(1,|q|^{-2}),
 \tag{B14.18}
\]

保留 `q!=0` 和所在 torus cell 的量词。非负性来自原 covariance 正定性，没有使用错误的 Fourier 温度序。

这也有整场后果。采用通常完整 susceptibility-volume 规范

\[
 \Psi_{\beta,N}=[N^3\chi(\beta)]^{-1/2}
                    \sum_x\sigma_x\delta_{x/N},
\]

本批在固定负 Hermite Hilbert 范数 `E_5` 中证明

\[
 \boxed{E\|\Psi_{\beta,N}\|_{E_5}^2\le C\varepsilon.}
 \tag{B14.19}
\]

逐点评价由同一个可和多项式包络控制，正 covariance 支付全部双和；`E_5` 连续嵌入强 `S'`。所以在该 HC 窗口中，整个场在强 `S'` 的律趋向零，每个固定总阶 n 的实 Schwartz 混合矩绝对值还有 `O(epsilon^(n/2))` 上界。

另一方面，HC 正在同一个窗口保留原 critical variance：

\[
 \frac{V_{\beta_c-h_N,N}(\phi)}{A_N^2}\longrightarrow1,
 \qquad
 \frac{A_N^2}{N^3\chi(\beta_c-h_N)}\longrightarrow0.
 \tag{B14.20}
\]

固定一个严格次临界 beta 后再令 N 无限大，同一个 Gaussian 源的方差除以 `N^3 chi(beta)` 则趋向正数 `integral phi^2`。这个固定 beta 的真实卷积极限并不一致覆盖 HC 三角窗口；不能先做冷却比较，再未经一致估计就把固定次临界的大体积结论带回临界模型。

OE 没有证明原场非 Gaussian，也没有否定其他规范或其他三角路径的 Gaussian 极限。并发 native-critical-rate 的新条件 `hN^2 sqrt(delta_N B_N/N)->0` 可比 HC 窗口更宽；OE 仅分析已经明示的 `h C_N->0`，不能扩大成所有可能热窗口的排除定理。单源与任意联合场的共同 envelope 量词也在后置摄取中单独保留。

## 9. 形成、审查与来源边界

| 主稿 | 形成者 | 指定完整非作者审查 | 审后接收／整合记录 |
| --- | --- | --- | --- |
| NI：真实信息与原历史损失 | audit_scale | audit_base | [information-attempt](../msg/information-attempt-batch-14.md)保留作者冻结；作者会话中断后的负责人全文接收另记 root-attempt，不冒称原作者审后接受 |
| SR：能量平方响应 | audit_base | root | [spectral-attempt](../msg/spectral-attempt-batch-14.md) |
| GR：可数温度链 | audit_geometry；root 独立共同形成 | audit_base；原指定 scale 因会话连接中断未留下最终票，不计通过 | [geometry-attempt](../msg/geometry-attempt-batch-14.md)及 root 记录 |
| OE：观察尺度障碍 | root | audit_geometry | [root-attempt](../msg/root-attempt-batch-14.md) |

root 对 GR 的独立重得是形成贡献，不能计作该稿的非作者票。root 要求 SR 作者将其已形成的临界端点推论写全，不等于形成该证明；SR 的初稿与修订全文按各自身份区分。NI 原理来自作者对真实 mixed cumulants 与 global tails 的完整推导，采用 SP 时明确保留已读主稿、已读指定审查与未本轮重开的祖先边界。

[作者与审查总核对](../msg/coauthor-check-batch-14.md)记录最终冻结 SHA256、每份审票身份、作者或负责人接收和 GR 的零质量／large-N 澄清。NI 原作者连续连接中断后没有留下审后接收；root 完整读其最终主稿和完整非作者审票，以负责人身份接受本批采用，不把这一整合接收说成原作者回执或额外独立票。[来源账本](../input/batch-14-source-ledger.json)把正文、来源、阅读范围和已知限制绑定到实际版本；[报告范围审查](../msg/review-batch-14-report.md)仅检查本报告没有扩大任何前件，不增加主证明票。正文头部的 pending 若保留，是作者冻结时的历史状态，最终采用状态由匹配 hash 的完整审票与上述明确角色的接收决定。

所有数学推导均为解析证明。本批新数学程序 **0**、旧 checker 重跑 **0**；Python 仅作文本身份、静态引用和发布清单核对，不能充当数学证明。原始文献中未成功打开的全文没有列作本批新证明输入。其他 unit、仓库规则和共享文件均未修改。

## 10. 原题还缺什么，以及据此选择的下一关

| 原题要求 | 当前最强可用接口 | 尚需支付 |
| --- | --- | --- |
| 固定指数、固定常数，无慢变漂移 | 原 variance scale、Stieltjes 正性、尺度比／振幅判据 | 实际 signed amplitude primitive 的收敛，且得到 `Delta_sigma` 在所需开区间 |
| 所有实网格的同一场律 | 方差规范紧性，RL13 的 covariance endpoint 加相对长度判据 | 真实 critical covariance 收敛与物理 relative-score 平方根长度，或另一实际唯一性机制 |
| 全部原规范 Schwartz 混合矩 | 正源 Wick 控制、方差规范下的矩转移 | 固定纯幂规范及同一全序列律的选择，不能只给子序列或变化的幅度 |
| 非 Gaussian 极限 | NI 把真实信息连接到 SP 的实际删边方差损失 | `L_N` 或其他原宏观 connected 四点量的持续正下界；raw-current 证书已不足 |
| 完整 OS、聚类、分离点光滑性 | 各已识别切场上的反射正性／解析性及条件接口 | 同一原目标场、所需正则性和聚类全部量词的闭合 |
| 完整 Möbius，尤其 SCT | 原 signed stress／保留 Gram 子空间等精确归约 | 实际 extensive stress cancellation、原 UV 规范与 Ward／SCT 极限；固定键导数不够 |

本批的下一关已有更具体的原模型表述：研究 **同一原查询历史造成的方差损失及其随物理尺度的有符号响应**，并追踪增强分量在真实 posterior 中留下的可观察部分。B14.8 表明该损失直接控制固定正噪声下的非 Gaussian 信息；PV 又说明逐键微分的绝对总和不足，必须保留归一化和 cancellation。仅得到熵值或熵导数的有限预算时，应回到真实联合 score，而不能把 scalar entropy 当成联合场的 Cauchy 距离。

热路线也继续保留，但其用途已具体化：SR 提供原 energy response 的可积预算，GR 提供同一正源温度链，OE 明确 HC 窗口的观察尺度限制。任何把这些工具接到空间 dilation、真实 variance crossover 或完整 conformal 场的步骤，都需要写出并支付额外的尺度一致估计。上述缺口未闭合前，原题状态保持 **OPEN**。
