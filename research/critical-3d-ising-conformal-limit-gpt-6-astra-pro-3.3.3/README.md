# 三维临界 Ising：从格点模型到共形协变

从 [ENTRY.md](ENTRY.md) 开始；确切联合命题见 [input/problem.md](input/problem.md)，已证结果与原题缺口见 [output/status.md](output/status.md)。本 unit 独立研究实际临界最近邻模型，其他 unit 地位平等、只读。原始问题尚未解决。

## 本批新增：反射响应与尚缺的配对补偿

[反射多点响应](work/reflected-multipoint-response.md)保留了实际反射几何中的精确正性。令 \(u\) 与奇数源集 \(P\) 位于镜面同侧、\(\theta u\) 为反射点，则
\[
0\le g_{uP}-g_{\theta uP}
\le\sum_{p\in P}(G_{up}-G_{\theta u,p}).
\]
通过自由盒穷尽，这给出实际临界模型在所述同侧几何下的带符号比较；相邻反射点、远源距离至少 \(m\) 时，右端至多为 \(C_\kappa |P|m^{-1-\kappa}\)。对于穿过格点的镜面，已核对的原始反射 switching 还把相关函数之比精确写成一份有源电流折叠后命中镜面的概率。普通电流组件的有限性足以识别其无限体积极限，未假设折叠组件有限。

较强的配对加权上界
\[
g_{uP}-g_{\theta uP}
\stackrel{?}{\le}
\sum_{p\in P}(G_{up}-G_{\theta u,p})\,g_{P\setminus\{p\}}
\]
仍未证明。两个均匀最近邻有限图已经排除了源重数的固定单调方向：双星图与单位立方体给出相反的 \(\Omega_u-\Omega_{\theta u}\) 符号，且相关函数比值都离开对应两点比值的凸包。高温多项式因式分解使这两项结论对每个 \(J>0\) 成立；这些有限自由图没有被当作全格临界态的反例。

对三个远源 \(P=\{a,b,c\}\)，记 \(\{q,r\}=P\setminus\{p\}\)。精确折叠 \(\eta=(\sigma-\theta\sigma)/2\)、\(\tau=(\sigma+\theta\sigma)/2\) 将缺口写成
\[
\kappa_4(\eta_u,\eta_a,\eta_b,\eta_c)
\stackrel{?}{\le}
-\sum_{p\in P}\operatorname{Cov}(\eta_u\eta_p,\tau_q\tau_r).
\]
Lebowitz 的支持集 FKG 机制经真实 matching 耦合核查后，确实证明每个混合协方差非正；纯 \(\eta\) 四阶累积量却可以为正，尚缺上述定量补偿。[原始文献审读](work/reflected-ursell-literature-audit.md)另证明根跨面边的精确消去，以及仅一条跨面桥位于标记点时的四点上界。桥位于未标记点时，问题精确化为任意有限非负场 Ising 的中心化 singleton–odd-product 不等式。已核查的复制变量恒等式只给出补偿系数 \(4/3\)，所需系数为 \(1\)。

反射正性的法向谱估计保留了完整尺度分母；更一般的切线多点正则性明确归于 plain unit 的已有证明。本批没有由导数界推出特殊共形响应为零。完整证明、[交叉复核](work/review-reflected-multipoint-response.md)及[精确检查](output/reflected-multipoint-response-checks.json)一并保存。

## 远端源重数的外部表示

[源重数响应](work/source-multiplicity-response.md)从实际电流法则中控制了一个新的部分。令 \(P\) 为 \(k\) 枚奇数远源，\(K_x\) 为 \(n_0+n_{xP}\) 中与近根 \(x\) 连通的远源数。对窗口 \(W\)，令 \(M_W^{x,P}\) 统计所有接触窗口、却不含近根的组件所含远源数。新的排根 switching 证明给出
\[
E M_W^{x,P}\le
2\sum_{z\in\partial_{\rm in}W\setminus\{x\}}
\sum_{\{s,t\}\subset P}\omega_{st}(xP)
\frac{G_{zs}G_{zt}}{G_{st}}.
\]
这里没有近根与远源的配对项，所以已有 \(\kappa<1/3\) 桥界可直接应用。若 \(W=\Lambda_R\)、远源在 \(\Lambda_L\) 外，误差至多为 \(C_\kappa R^2\binom{k}{2}(L-R)^{-\kappa}\)，无需各远源彼此分离到相同尺度。

把窗口内部边删去、保留穿过边界的边，并把窗口接触端连接起来，可得到明确的外部读数 \(\widehat K_W\)。逐配置恰有 \(\widehat K_W=K_x+M_W^{x,P}\)；整个远源连接划分发生误合并，当且仅当 \(M_W^{x,P}>0\)。因此该外部表示已有定量误差，而近根组件本身可以伸展到任意远处。

对窗口内部的相邻源移动 \(u\to v\)，既有有界奇偶插入 \(\Psi_e\) 给出新的精确约化
\[
\boxed{
\Omega_v-\Omega_u
=\frac{\operatorname{Cov}_{Q_{uP}}(\Psi_e,\widehat K_W)}{f_v/f_u}
+E_{Q_{uP}}M_W^{u,P}-E_{Q_{vP}}M_W^{v,P},
\qquad \Omega_x=E K_x.
}
\]
其中 \(f_x=\langle\sigma_x\sigma_P\rangle\)、\(Q_{xP}=\mu_\varnothing\otimes\mu_{xP}\)，且 \(f_v/f_u\ge G_{uv}>0\)。余项已有上述格点幂界。剩余问题是明确的局部量与外部读数的协方差，以及其在共形方向上的带符号抵消。该协方差尚未得到所需估计；全部原题目标仍保持未解。完整证明、计数核、源归属和[交叉复核](work/review-source-multiplicity-response.md)同时保存。

## 当前核心

[退火删域与源响应](work/annealed-domain-mixing.md)及新的[可调谱插值](work/adaptive-spectral-regularity.md)已从实际三维临界最近邻模型证明：对每个固定 \(0<\kappa<1/3\)，有统一桥概率界

\[
\frac{G(z-s)G(z-t)}{G(s-t)}
\le C_\kappa\min\{\|z-s\|_\infty,\|z-t\|_\infty\}^{-\kappa}.
\]

它不要求两枚远源的距离可比，也不预设目标临界指数。结合源簇外的电流交换，固定窗口内的远端双源电流分布在总变差中趋近无源分布；结合先平均、后混合的删域恒等式，固定窗口内移动一枚源对归一化四点连接通道的影响趋零，相应的单边 occupation 全局协方差也趋零。

同一谱插值也将两点函数的相对一步界提高到 \(C_\kappa\|x\|_\infty^{-\kappa}\)。源电流与无源电流的观察窗口因而可以增长为 \(r=\lfloor m^\alpha\rfloor\)，其中任意固定 \(0<\alpha<1/6\) 均有总变差收敛。这仍未给出共同远源的外部源变更混合速率，或共形方向的一阶抵消。

[完整根簇记录的加强](work/panis-annulus-rate-audit.md)把同一耦合扩展到固定根集所见的整个单电流连通簇，误差不依赖所观察簇的空间延伸。它直接改写了混合证明中的跨环比较，同时明确留下无源跨环概率的未定量衰减。

这些结论尚未消除宏观特殊共形响应。[有界删域表达式](work/bounded-domain-conformal-response.md)仍给出明确的带符号目标；[一阶关口审查](work/first-order-conformal-gap.md)区分逐点速率与弱 Ward 恒等式所需的额外抵消。另一份[配对缺陷证明](work/paired-defect-contraction.md)把四阶累积量写成正压缩算子，并在明确极限假设下将分离四点协变写成有限 Möbius 变换的算子交织关系。该交织关系仍未证明。

## 源移动、完整根簇与尚缺的返回通量

[源差异路径耦合](work/parity-discrepancy-source-coupling.md)直接在两份独立有源电流的总支撑上选路，按每条边的精确计数比例转移一单位电流。标准 switching 机制给出正确的整个电流边缘分布，且只有所选路径上的计数改变。因此外部总变差由两枚近源能否在窗口内连通控制，不再要求无关的真空闭路避开环带。其代价也已精确保留：辅助总电流等于无源／近双源实验在远端伙伴被命中的事件下的条件分布；不能删掉这个稀有条件化。

同一耦合把四源通道的移动差写成取值于 \([-1,1]\) 的带符号枢轴运输量。整体有界性不提供特殊共形方向的零值，也不允许把随机路径逐边取绝对值后无限求和。原生双 IIC 的窗口连通给出这条独立电流耦合的明确充分条件；它比外部边缘混合本身更强，三维中的所需估计仍未建立。

[任意有限偶数枚远源](work/multiple-remote-source-records.md)则已有定量进展：完整单电流根簇记录的总变差由带实际源连接权重的两点桥和控制。若观察球半径为 \(r=m^\alpha\)、源数为 \(O(m^\gamma)\)，则任意固定 \(\alpha+\gamma<1/6\) 给出收敛，无需远源彼此按同一尺度分离。

[奇数边界源的精确替代式](work/odd-port-ratio-obstruction.md)进一步分离了多点响应中尚未受控的部分。一般有限铁磁模型里，多点源比值未必在对应两点比值的凸包内，逐项取绝对值也不能补救。正确公式是一个两点比值的凸平均，再乘以两种源部门中“源簇所含远端源数量的期望”之比。已有两点幂界控制前者，后者仍需额外的源连接信息。三个边界源的定性零阶连续性已经由此前退火比较得到；本次没有将它重新列为未知。两个有限非均匀反例及带权身份都有精确有理数检查和独立复核。

对尚缺的真空项，[原始文献通量审查](work/review-vacuum-return-flux.md)重建了 EGPS Lemma 6.1，明确 backbone 的首次到达切分及 mixed-domain switching，并得到三维跨环上界
\[
v_0(n,R)\le |\partial\Lambda_n|
\inf_{0\in S\subset\Lambda_{R-n-1}}
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
\beta_cG_S(0,u)G(v,0).
\]
这里 \(G_S\) 是所选有限自由域中的相关函数。该确定通量的三维衰减仍待证明；文献中的高维好区域结论不能直接移植。完整独立复核与源假设随推导保存。

## 实际接触场与 Ward 响应的新进展

[向量接触白噪声](work/vector-contact-white-noise.md)证明：实际临界模型的归一化 DLR 平移接触密度 \(J_i\)，在 \(a^{3/2}\sum_x f(ax)J_i(x)\) 下沿全部实数网格收敛为协方差严格正的三分量白噪声。恢复平移接触所需的 \((2a)^{-1}\sum_x f(ax)J_i(x)\) 则不紧。白噪声的领先独立性仍留下 \(a^{5/2}\) 阶的自旋接触响应。[局域代数推导](work/contact-ward-stress-obstruction.md)还精确定位了该原始密度的最低四自旋极向量部分；旧 unit 已有的六阶紫外阻碍保持明确归属。

[有界特征函数 Ward 公式](work/characteristic-ward-tangents.md)把这项响应放到任何**已经存在的**自旋切线上。若 \(X_a=d_a\sum_x\sigma_x\delta_{ax}\) 沿某子列收敛，标准 Ising 配对界与紧性便[自动给出](work/automatic-spin-tangent-moments.md)全部固定 Schwartz 矩的一致界与收敛，且 \(d_a=O(a^2)\)。因此不必另外预设本批 Ward 计算的矩界或白噪声独立性条件。对光滑局部生成元，已经得到
\[
\lim_a\mathbb E[W_{A_a(v)}e^{iX_a(g)}]
=i\mathbb E[U(T_vg)e^{iU(g)}],
\]
以及配置逐点的 \(O(a)\) 离散误差。这里 \(T_v\) 中的权重仍是选定参数，尚未识别为临界标度维数。

[Boolean Ward 交换式](work/boolean-ward-consistency.md)也经过精确有限代数和独立复核：非导子余项必须保留；其适当光滑插入趋零。有界特征函数版本沿上述任意切线同样为 \(O(a)\)。这使响应的交换关系闭合，但右边的特殊共形方向导数仍待证明为零。原题的固定纯幂全极限与非高斯性均未由这些辅助场结果得到。

后续[磁化率预算](work/susceptibility-tangent-budget.md)采用原始 unit 早已证明的 \(\chi_N/N^{4/3}\to\infty\)，在完整复核其来源与量词后，将任意已有切线的归一化进一步收紧为
\[
d_a=o(a^{13/6}),\qquad d_aa^{-3/2}=o(a^{2/3}).
\]
相应单生成元、接触及组合交换式的离散余项改善为 \(o(a^{7/6})\)。这是相对于同一格点场上连续测试算子的误差，没有主张自旋切线收敛的速度；连续共形响应的零值仍未得到。旧磁化率定理和其原参考归一化推论保留明确归属。

## 证明与复核

| 主题 | 完整推导 | 独立复核 |
|---|---|---|
| 反射单流、带符号多点界、均匀有限反例与配对补偿缺口 | [reflected-multipoint-response.md](work/reflected-multipoint-response.md)、[reflected-ursell-literature-audit.md](work/reflected-ursell-literature-audit.md) | [review-reflected-multipoint-response.md](work/review-reflected-multipoint-response.md) |
| 非根远源组件、明确外部划分及有界局部响应 | [source-multiplicity-response.md](work/source-multiplicity-response.md) | [review-source-multiplicity-response.md](work/review-source-multiplicity-response.md) |
| 旧严格磁化率增长在任意切线上的归一化与 Ward 预算 | [susceptibility-tangent-budget.md](work/susceptibility-tangent-budget.md) | [review-susceptibility-tangent-budget.md](work/review-susceptibility-tangent-budget.md) |
| 奇数边界源两种失效捷径、带权替代及剩余簇乘数 | [odd-port-ratio-obstruction.md](work/odd-port-ratio-obstruction.md) | [review-odd-port-ratio-obstruction.md](work/review-odd-port-ratio-obstruction.md) |
| 正支撑源移动耦合、精确条件化与有界枢轴响应 | [parity-discrepancy-source-coupling.md](work/parity-discrepancy-source-coupling.md) | [review-source-switching-couplings.md](work/review-source-switching-couplings.md) |
| 任意有限偶数枚远源的完整根簇记录比较 | [multiple-remote-source-records.md](work/multiple-remote-source-records.md) | [review-source-switching-couplings.md](work/review-source-switching-couplings.md) |
| 真空 one-arm 出界通量的原文重建与三维变分界 | [review-vacuum-return-flux.md](work/review-vacuum-return-flux.md) | [review-vacuum-return-flux-independent.md](work/review-vacuum-return-flux-independent.md) |
| 任意已有自旋切线的有界特征函数 Ward 响应与交换式 | [characteristic-ward-tangents.md](work/characteristic-ward-tangents.md) | [review-characteristic-ward-tangents.md](work/review-characteristic-ward-tangents.md) |
| 切线上的自动 Schwartz 矩界、整函数源变换与归一化预算 | [automatic-spin-tangent-moments.md](work/automatic-spin-tangent-moments.md) | [review-automatic-spin-tangent-moments.md](work/review-automatic-spin-tangent-moments.md) |
| 实际向量接触白噪声、非紧接触归一化及最低四阶部分 | [vector-contact-white-noise.md](work/vector-contact-white-noise.md)、[contact-ward-stress-obstruction.md](work/contact-ward-stress-obstruction.md) | [review-vector-contact-white-noise.md](work/review-vector-contact-white-noise.md) |
| 精确 Boolean Ward 交换与光滑多项式插入误差 | [boolean-ward-consistency.md](work/boolean-ward-consistency.md) | [review-boolean-ward-consistency.md](work/review-boolean-ward-consistency.md) |
| 任意小于三分之一的统一桥界、相对正则性与增长观察窗 | [adaptive-spectral-regularity.md](work/adaptive-spectral-regularity.md) | [review-adaptive-spectral-regularity.md](work/review-adaptive-spectral-regularity.md) |
| 退火删域、统一桥逃逸、远源局部分布与单边零阶响应 | [annealed-domain-mixing.md](work/annealed-domain-mixing.md) | [review-annealed-local-response.md](work/review-annealed-local-response.md)、[review-uniform-bridge-escape.md](work/review-uniform-bridge-escape.md) |
| 完整根簇记录的总变差比较及剩余跨环概率 | [panis-annulus-rate-audit.md](work/panis-annulus-rate-audit.md) | [review-panis-annulus-rate-audit.md](work/review-panis-annulus-rate-audit.md) |
| 无条件相对一步界与有界取整稳定性 | [microscopic-rounding-stability.md](work/microscopic-rounding-stability.md) | [review-microscopic-rounding-stability.md](work/review-microscopic-rounding-stability.md) |
| 缓冲边界连接记录、无界 occupation 截断及一阶缺口 | [port-buffer-occupation-response.md](work/port-buffer-occupation-response.md)、[first-order-conformal-gap.md](work/first-order-conformal-gap.md) | [review-port-buffer-response.md](work/review-port-buffer-response.md)、[review-first-order-conformal-gap.md](work/review-first-order-conformal-gap.md) |
| 配对四阶缺陷的正压缩与条件共形算子表达 | [paired-defect-contraction.md](work/paired-defect-contraction.md) | [review-paired-defect-contraction.md](work/review-paired-defect-contraction.md) |
| 固定奇场在导数归一化下的非紧性／匹配分类 | [fixed-odd-derivative-matching.md](work/fixed-odd-derivative-matching.md) | [review-fixed-odd-derivative-matching.md](work/review-fixed-odd-derivative-matching.md) |
| 单条源路径、枢轴改进、路径平均的支撑障碍 | [current-endpoint-response.md](work/current-endpoint-response.md) | [review-current-paths.md](work/review-current-paths.md)、[review-bounded-domain-response.md](work/review-bounded-domain-response.md) |
| 两组路径及无源簇桥接 | [simultaneous-current-paths.md](work/simultaneous-current-paths.md) | [review-current-paths.md](work/review-current-paths.md) |
| 有界删域响应、有限共形约化及混合分母 | [bounded-domain-conformal-response.md](work/bounded-domain-conformal-response.md) | [review-bounded-domain-response.md](work/review-bounded-domain-response.md)、[review-bounded-domain-mixing.md](work/review-bounded-domain-mixing.md) |
| 允许系数及支撑随网格变化的双线性向量 | [running-bilinear-vector-bound.md](work/running-bilinear-vector-bound.md) | [review-running-bilinear.md](work/review-running-bilinear.md) |
| 最小四自旋极向量与文献匹配假设 | [virial-source-audit.md](work/virial-source-audit.md) | [review-virial-sector.md](work/review-virial-sector.md) |
| 消失积分向量中的非零局域导数接触 | [contact-product-check.md](work/contact-product-check.md) | [review-contact-product.md](work/review-contact-product.md) |

## 来源与计算

[仓库读取记录](input/repository-audit.md)、[旧路线逐项审查](input/prior-route-audit.md)、[并行局域奇场审查](input/concurrent-unit-audit.md)及[本次增量读取](input/concurrent-refresh-34b8d279.md)保留了确切提交、Git blob、假设和实际阅读范围。固定局域奇场的核心投影明确归于 plain unit 的旧证明；本 unit 不将复用结果重复记为新增。原始文献的版本与公式位置保存在各推导中。

随后对新并行提交的[源路径与局域投影](input/concurrent-refresh-793310d.md)、[原始缺陷控制随机孔洞](input/peer-defect-hole-793310d-review.md)也作了固定快照核查；各实验的源权重、条件化代价和继承假设保持明确。

本轮在 [21bffd256553 固定快照](input/concurrent-refresh-21bffd256553.md)继续核对 DLR 白噪声、接触插入、高斯平滑、带符号尺度响应及热扰动材料。已有的辅助白噪声与正探针尾界不选择原题自旋极限；新的谱界保留其实际临界输入，不把这些独立路线的条件结论并入无条件证明。

接触和 Ward 批的[来源清单](input/boolean-ward-source-audit.json)另固定了 plain unit 的既有 Ward 证明、3.3.2 的标量白噪声和 pro unit 的配对／矩升级机制，并列出实际临界遍历性与强分布空间连续性定理的使用范围。

对 e31752d27c01 的[原生路径容量审查](input/concurrent-refresh-e31752d27c01.md)保留另一 unit 的正确全尺度缺陷下界、原始源权重和独立增广实验。该下界仍可衰减；审查另外证明仅有很多路径顶点不足以提供不消失缺陷，所需的是原生法则下的空间分散或相关能量控制。

随后对 [6a32221c2060 的定向审查](input/concurrent-refresh-6a32221c2060.md)核对高斯接触、严格加权径向增长和原生容量的主链。其增强的全尺度缺陷下界仍可消失。实际阅读范围和未审来源链分开记录；本 unit 的新归一化预算只依赖其中复用的更早磁化率定理。

本次对 [80c8e183d047 的固定端点容量审查](input/concurrent-refresh-80c8e183d047.md)进一步核对完整源归一化、两个定向访问项、自由盒穷尽及固定宏观分离 mask。另一 unit 的主结论通过核查；在明确两侧幂包络下，分离缺陷下界仍为 \(N^{1-p}\)，尚不足以保证非高斯极限。审查保留原始 native 法则下达到容量 \(N^p\) 的具体空间质量分布充分条件，没有把该条件当作已证的路径性质。

对 [eb6beb3e95d5 的增广接触审查](input/concurrent-refresh-eb6beb3e95d5.md)核对了全部五份新增材料，并独立重建森林的首失败边分解、原始源权重及方块接触多项式。森林与指定串联块上的对数模成立；固定耦合、四个不同端点的路径族排除一般有限图上的固定通道常数比较。实际临界源平均中的四流接触能否以趋零模控制两流物理缺陷，仍待证明。这项审查没有重跑 peer 已保留的 1,066 个通道检查，也没有把两电流外部读数替换成四电流实验。

十份可重跑的整数／有理数检查保存在本 unit。[反射检查](output/reflected-multipoint-response-checks.json)核对两个八点图、所有正耦合的高温多项式，以及九点镜面图全部 \(3^{10}=59{,}049\) 个完整计数类别；32 个反射源身份与 32 个带折叠不变量的身份均通过，单次复核重放逐字节一致。[新源重数检查](output/source-multiplicity-response-checks.json)完整核对非根界、明确外部划分及 29,952 个局部核转移；复核重放输出逐字节一致。[奇数边界源反例](output/odd-port-ratio-counterexamples.json)枚举全部 32／64 个自旋配置，并独立核对五点图的高温展开。[源 switching 检查](output/source-switching-checks.json)验证完整计数类别、带标签颜色纤维、精确条件化、远源权重及正偶计数捷径。[Boolean Ward 与接触代数](output/boolean-ward-structure-checks.json)检查全部四点环 Walsh 基底、七点星配置及极向量变换。既有 [退火删域与电流耦合](output/annealed-domain-checks.json)、[配对缺陷与矩阵序](output/paired-defect-contraction-checks.json)、[四面体代数](checks/virial-tetrahedra.json)、[单路径与删域比值](output/current-path-checks.json)及[同时路径与无源桥接](output/simultaneous-current-path-checks.json)保留。它们验证有限公式；临界无限体积估计另有证明，没有由有限枚举推断临界指数、非高斯性或共形极限。
