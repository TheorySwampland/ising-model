# Complete noncontributor review of MSIL022 v2

2026-10-12 UTC；Ising **3.3.7**。Reviewer：**peer032**。被审对象数学贡献者：**root / Lacia + audit_020**。本审查员未参与 MSIL 的 v1 或 v2 形成。

**结论：PASS；没有必须修改的数学、归一化、极限或范围事项。** 本结论绑定下面的完整 v2 作者对象，不是 v1 的旧票、补丁审查、MSC 的追加票或 MIO 审票。作者对本审稿的实际阅读与接受尚未发生，不能预记。原问题仍 **OPEN**。

## 1. 冻结的完整对象与审查域

| 对象 | Bytes / LF | Git blob | SHA256 |
| --- | --- | --- | --- |
| [MSIL v2 正文](marked-source-limit-intensity.md) | **30,560 B / 454 LF** | **6b59d7bc65b2c553458e852c708a47cd6912fc72** | **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4** |
| [MSIL v2 审前交接](../msg/marked-source-limit-intensity.md) | **26,016 B / 189 LF** | **fd89e2589de827786c4e36f689905d1135e687b7** | **cef1b6f595958bb30f1c8efc7dab11bf835823fe4513591973be65bf0bdfc83d** |

两文件进入审查时均实际计算并匹配以上身份；CR = 0、其他 C0 控制字节 = 0，末尾 LF。正文实际全文读取 **1–115、116–230、231–345、346–454**；交接实际全文读取 **1–65、66–130、131–189**。没有裁剪后未补读的区段。审查覆盖全部八节、**MSIL1–34、Theorems MSIL-A/B/C**、全部未编号证明、来源、v1/v2 形成记录和范围限定。

本文给出新 v2 的完整独立核查。各关键推理在下文实际重算或检查，不仅依据作者交接或结论摘要。正文和审前交接的最终身份会在审稿实际全文读回后再次核定，并在交付消息中报告本审稿自身身份和读后 clock；不在文件里制造自指哈希或预记未来作者动作。

## 2. 实际来源读取、缓存身份与本审查员的旧角色

以下五份旧源本次均实际重新计算 bytes/LF/blob/SHA256，全部匹配表中冻结身份。本次采用同一会话已经完成的原文阅读，并对直接调用点作了精确新读；旧全文阅读与新有界读取分开列明。此处不宣称重新全文审遍所有旧稿，也不声称本任务作了新的 GitHub remote retrieval。

| 旧源 | 精确身份 | 本审查员的实际读域和用途 |
| --- | --- | --- |
| [FCS019](folded-cluster-source-law.md) | **37,217 B / 422 LF**；blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**；SHA256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be** | 此前 MSC 独审中全文 **1–125、126–250、251–345、346–422**；本次新读 **1–100、168–224**。核 actual physical source law、global denominator、ordered/repeated marks、finite complete-component mass one、reverse ES 与固定源外体积 passage。原 response/compensation 的完整旧阅读继续只用于范围核对。 |
| [FSC017](folded-sector-completion.md) | **22,279 B / 232 LF**；blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**；SHA256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892** | 此前全文 **1–120、121–232**；本次新读 **126–218**，包括 FSC14 与 FSC16–20 完整原-law/FK/coloring 识别及有限簇论证。 |
| [MSC021](marked-source-capacity.md) | **29,176 B / 372 LF**；blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**；SHA256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6** | 此前作为其完整独审者，全文读 **1–130、131–255、256–372**；本次新读 **250–340**，包含旧 regularized-energy passage、完整 §6/MSC26–28 deterministic covering proof、scope。仅该确定性 lemma 是 MSIL33 的直接几何前件。 |
| [BS010](boundary-screening.md) | **28,267 B / 359 LF**；blob **3add37a3caf73287c6cd0a1f293e3382412204d6**；SHA256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2** | 此前实际读 **1–51、52–169、170–225**；本次新读 **17–51、159–169**。核全实 mesh H2、原固定模型和 BS16 的历史 envelope 范围；其 off-diagonal/plane 估计不是 MSIL 新证明前件。 |
| [PK013](positive-kernel.md) | **35,888 B / 605 LF**；blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**；SHA256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548** | 此前实际读 **1–111**；本次新读 **32–53**。核 PK4 的 H2 归一化及 H2 与 G 的不同前提。没有采用后续 Gaussian 条件核定理。 |

本审查员的已完成 MSC review 是另一个对象，blob **afa0b21b29d98da4a4209cf5da611d6b728b294a**；它原已排除 deferred intensity/non-determinism 延伸。MSC 作者最终接受段 **121–134** 在本次之前的 MIO 任务开始时已实际读过，其最终 handoff 为 **19,236 B / 134 LF**，blob **e297eec7197fa5f7d755c613ac6ae8d6d3de37a3**，SHA256 **b336b5ee4087422f8da146cd05c91464af3e0e00d196421e0aa3801ba2a7bb07**。该记录现在只确认旧 MSC 的已完成范围，不为 MSIL 增加一票。

Peer032 还分别是 DBM/CWR/MIO 作者贡献者及 FQE 独审者。这些是不同对象。**MIO 正式作者冻结以后才首次打开本 MSIL v2**；未读其历史 v1，也未参与 v1/v2 形成。MIO、DBM、CWR 或 FQE 都没有被采用作 MSIL 的证明前件。本审查不是 blind-review 声明，而是公开旧角色后的新非贡献者审查。相似 mark 代数和共同旧来源不被隐瞒，也不把某个旧审查或作者身份变成新票。

本次没有新增外部论文或书页读取。所需 classical energy-to-dimension 方向已在新读的 MSC26–28 中完整证明；本次实际核的是这个证明，不是凭其来源表假装重新读了原书。作者交接所记 FCS 的旧审稿/接受及 immutable publication provenance 属于其历史记录，不被提升为本审查员此次亲自完成的远程操作或外部阅读。

## 3. 原 law、complete component 和 exact finite pair intensity：通过

MSIL1–7 始终保持原三维 NN、单位耦合、零场、临界自由态 \(\mu\)。其 q 是同一物理配置的 antisymmetric reflection variable，membership prior 是该 \(\mu\) 的实际 \(\rho\)。FSC14/20 只在同一 \(D\) 条件下分解两 sector；没有换成独立 replica prior 或无条件独立 q/t 几何。源 \(w_{a,x}=ca^{3-\Delta}f(ax)\) 使用固定非负非零 \(f\)。

FSC 的活动 q 边指数耦合为 \(2\beta_c\)，agreement HH/HP 为 \(2\beta_c\)、PP 为 \(\beta_c\)；MSIL 的 \(G\) 仍是原物理 \(\beta_c\) 两点函数。其调用 FSC 的是全 \(\rho\) 测集上的规范自由 FK、有限 complete components 与 fair coloring，不是任意确定 \(D\) 的无限域断言，也不把 site-induced component 当有限 FK component。

有限正源有 \(z_a=\mu Q_{w_a}^2>0\)，由原 finite energy 或 FCS 的既定 source-support 论证保证。FCS17 的归一化是全局 \(z_a=E_{\mathbb B}\sum_CW_{a,C}^2\)，故 \(\pi_a(C)=W_{a,C}^2\mathbb B(E_C)/z_a\) mass one，且正概率被选簇的源质量不为零。完整簇可超出 \(S_a\)，但 \(\nu_a\) 是其中源部分上的质量一概率 measure，支撑于同一 compact \(K=\operatorname{supp}f\)。

逐 marks 展开给
\[
E_{\pi_a}\nu_a\otimes\nu_a
=\frac1{z_a}\sum_{x,y}w_{a,x}w_{a,y}
\left(\sum_{C\supset\{x,y\}}\mathbb B(E_C)\right)\delta_{(ax,ay)}.
\]
平方簇质量的抵消精确，不需要任何均匀簇大小估计。给定 active connected pair，它所属 complete component 唯一且几乎处处有限，因此括号为 \(\mu(q_xq_y)\)。在 \(x=y\) 仍为 q 活动概率 \([1-G(x,\theta x)]/2\)。没有把 absent repeated mark 计成 1，也没有删除对角或换成 factorial pair measure。所有 complete events 并不全局互斥，正文只在已固定 pair 后使用唯一性，正确。

有界 signed pair test 按正负分解合法。MSIL9 的 signed \(\alpha,\beta\) 只是同一非负源 law 的测试，并不建立 signed source probability。外体积顺序确由 FCS §4 支付：固定源与有限 \(C\) 的 cylinder probabilities 收敛、正 \(z\) 的固定源收敛、极限可数 atom mass one 后有限 atom 截断给 TV passage。随后才改变 \(a\)；MSIL 没有通过局部收敛偷传无限连接或 growing component。

## 4. 反射展开、H2 和 continuum normalization：通过

参数范围精确是本稿的 **\(1/2<\Delta<1\)**，不同于 MIO 的 \(<3/4\)。设 \(p=2\Delta\in(1,2)\)。MSIL10 与 BS H2/PK4 一致：固定 \(c,\Delta\)、所有实 compact smooth tests、全部正实 \(a\downarrow0\) 的 normalized Riesz covariance；没有慢变修正、稀疏 subsequence 或附加 Gaussian G。

\(Q_a^-(g)=[\Phi_a(g)-\Phi_a(\theta g)]/2\)。独立展开交叉 covariance 的四项后，反射对称性使两个同侧项相等、两个跨侧项相等，故
\[
\mu[Q_a^-(g)Q_a^-(h)]\to
\tfrac12[Q(g,h)-Q(g,\theta h)].
\]
因此 \(z_a\to z=\frac12\iint ff\,\kappa_\Delta\)，而 \(M\) 的密度为 \(ff\,\kappa_\Delta/(2z)\)，两个因子 \(1/2\) 均正确。H2 已固定 \(Q\) 的系数，不能再在极限密度乘 \(c^2\)；正文保持这一约定，有限源中则保留 \(c\)。

K 离 plane 的距离 \(d_0>0\)。\(|u-\theta v|\ge2d_0\)，反射项无同侧 collision 奇点；\(p<3\) 使同侧奇点可积。对 \(u,v\) 在正源 upper region、\(u\ne v\)，距离平方差 \(4u_1v_1>0\)，所以 \(\kappa_\Delta>0\)。源在开球上严格正，故 \(0<z<\infty\)，且 displayed M 非负、质量为 1、对六维 Lebesgue 测度绝对连续。没有未记录的 contact measure。

## 5. Product tests 到全部连续 pair tests：通过

MSIL15 对 \(\alpha,\beta\) smooth near K 给出了 H2 可直接调用的等式；\(f\alpha,f\beta\) 延拓后仍是合法 compact upper tests。这里不要求 \(\alpha,\beta\) 非负，不改变 \(\pi_a\)。

正文用 finite smooth partition 而非点态 lattice asymptotic 付出连续测试延拓。对 \(F\in C(K^2)\) 和 \(\varepsilon>0\)，选 finite \(\delta\)-ball cover，并取非负 smooth bumps，其总和在 K 的邻域严格正。将每个 bump 除以总和，得 \(\chi_i\ge0,\sum_i\chi_i=1\)。该除法只需在 K 的邻域有定义；\(f\chi_i\) 可在其外延拓零，紧支撑光滑性保持。

\[
F_\delta(u,v)=\sum_{i,j}F(u_i,u_j)\chi_i(u)\chi_j(v)
\]
是 finite product sum。各非零系数只涉及距相应中心小于 \(\delta\) 的点，两坐标 uniform continuity 给 \(\|F-F_\delta\|_\infty\le\varepsilon\)。两概率 measure 的积分误差各至多 \(\varepsilon\)，故 \(\limsup|M_a(F)-M(F)|\le2\varepsilon\)。先固定该 finite approximation 过所有实 mesh 极限，再令 \(\varepsilon\downarrow0\)，得到完整 MSIL-A。Marginal convergence 由 \(F(u,v)=\alpha(u)\) 立即跟随。

此证明没有使用 \(E_\Delta\)、BS pointwise asymptotic、near-diagonal lattice bound 或分布碰撞乘积。Exact probability mass one 是误差一致控制的关键。H2 的全实 mesh 量词未在此被弱化。

## 6. 任意随机测度 law 极限、Borel intensities 与第一密度：通过

K 非空 compact metric，故 \({\cal P}(K)\) 也是 compact metric；\(\lambda_a\in{\cal P}({\cal P}(K))\) 沿任意 mesh sequence 有 law-convergent subsequence。选任何一个已有收敛 subsequence 及其极限 law 后，将 \(\nu\) 取为该空间上的 identity random measure 即可；不需要原跨 mesh probability coupling。

对 \(F\in C(K^2)\)，\(\eta\mapsto\int F\,d\eta\,d\eta\) bounded continuous：对有限 product sum 是两个弱连续积分的乘积，再用 uniform approximation 控制所有概率 measure。于是 law convergence 与 MSIL-A 给 \(E(\nu\otimes\nu)(F)=M(F)\)。随机 measure kernel 对 Borel set 的积分可测，所取期望定义 finite Borel measure；compact metric 上相同 continuous integrals 唯一识别该 measure，故不是仅在 smooth product tests 上的形式恒等式。

一旦 \(E[\nu\otimes\nu]=M\) 为 Borel measure equality，任何 bounded real Borel \(h,k\) 的 MSIL19 都合法，无需另抽 subsequence 或声称 bounded Borel evaluations 对弱拓扑连续。这个区别在正文证明顺序中保持正确。

第一密度
\[
m_1(u)=\frac{f(u)}{2z}\int_Kf(v)\kappa_\Delta(u,v)\,dv
\]
非负并为 M 的实际 marginal。对每个 \(u\in K\)，\(K\subset\overline B(u,D_K)\)，所以舍弃非负反射减项、用 \(f\le M_f\) 后
\[
m_1(u)\le
\frac{M_f^2}{2z}\int_{|v-u|\le D_K}|v-u|^{-p}\,dv
=\frac{M_f^2}{2z}\frac{4\pi D_K^{3-p}}{3-p}=B_0.
\]
原式常数和次方正确。非零 smooth f 的支持有正体积、正直径；在 f 正处密度正，在其余位置延拓为零无问题。MSIL16/19 识别的是所有 limit laws 共同的前两级平均 measure/covariance，不识别完整 law。

## 7. 固定光滑小球方差与 mesh 次序：通过

选 \(f\ge b_0>0\) 的原 upper ball，固定 \(0\le\psi\le1\)、\(\psi\not\equiv0\)、compact support 于 unit ball，\(h_r(u)=\psi((u-u_0)/r)\)。该 test 的支持在 K 内，且 \(b_\psi>0\)、\(0<J_{p,\psi}<\infty\)。后者只需 \(p<3\)，不需要 envelope。

由 \(m_1\le B_0\)，均值上界为 \(B_0b_\psi r^3\)。第二平均 measure 的同侧项用 \(f(u)f(v)\ge b_0^2\)，变量代换给 \(r^{6-p}\)；被减的反射项须取上界，用 \(f(u)f(v)\le M_f^2\) 与 \(|u-\theta v|\ge2d_0\)，给
\[
E\nu(h_r)^2\ge
\frac{b_0^2J_{p,\psi}}{2z}r^{6-p}
-\frac{M_f^2b_\psi^2}{2z}(2d_0)^{-p}r^6.
\]
再减去均值平方的上界，确得 MSIL23 的 \(A r^{6-p}-B r^6\)，其中 \(A>0\)、\(B=B_2+B_0^2b_\psi^2>0\)。反射项不是第二个同侧奇点，符号和两项的上/下界方向都正确。

因 \(p>0\)，固定 \(r\le\min\{R_0,(A/(2B))^{1/p}\}\) 给 \(\operatorname{Var}\nu(h_r)\ge A r^{6-p}/2>0\)。这些常数只由同一 f、\(\Delta,z,\psi\) 确定，故一份固定 smooth witness 适用于每个 subsequential law。正方差排除的是其为 deterministic probability measure 的 Dirac law。

固定 r 以后，\(h_r\) 与 \(h_r\otimes h_r\) bounded continuous，MSIL-A 给完整所有实 mesh 的 variance 收敛，继而最终下界 \(A r^{6-p}/4\)。正文没有将这一阈值当作 r 的 uniform mesh rate，没有令 \(r=r(a)\)，没有将 geometric source-mass variance 变成原 spin-smear variance、pivotal response 或删除减补偿 floor。

## 8. 允许无穷的期望能量恒等式：通过

在一个任意但固定的 limit law 上，定义 \(I_s(\eta)=\int|u-v|^{-s}\,d\eta\,d\eta\)，\(s>0\)，对角取 \(+\infty\)。这首先是 extended nonnegative Borel integral，尚未假定其有限。

对每个有限 L，\(k_{s,L}(u,v)=\min\{L,|u-v|^{-s}\}\) 在 K² 上连续，包括对角附近已截平为 L 的区域。因此 MSIL16 对它给
\[
E\iint k_{s,L}\,d\nu\,d\nu=\iint k_{s,L}\,dM.
\]
取递增整数 L 即足够；先在每份 measure 内、再在 limiting probability space 上应用 monotone convergence，得到允许 \(+\infty\) 的
\[
E I_s(\nu)=\iint|u-v|^{-s}\,dM
=\frac1{2z}\iint ff\,|u-v|^{-s}\kappa_\Delta(u,v)\,du\,dv.
\]
非负性支付 Tonelli，不需要 uniform integrability，也不先假定期望有限。Lebesgue-null diagonal 的 density 值可任意指定；M 对角零质量确保这一约定不影响积分。其余区域的 \(\kappa_\Delta\) 是非负真实 difference kernel。

此处实际顺序是：先识别 limit law 的 Borel pair intensity，再在那个 law 上增加截断。它**没有**声称有限 mesh 的未正则化 energies 收敛：每个 \(\nu_a\) 本来是 atomic probability，未正则化 \(I_s(\nu_a)\) 对任何 \(s>0\) 都无穷。该事实与 MSIL27 的有限 strict limiting expected energies 完全兼容。正文没有偷换这两项或调用旧 MSC 的 lattice regularization 来掩盖缺口。

## 9. 精确有限/无穷期望阈值及所有常数：通过

令 \(d_*=3-p=3-2\Delta\in(1,2)\)。对 \(0<s<d_*\)，正文先用 \(0\le\kappa_\Delta(u,v)\le|u-v|^{-p}\)，再逐 u 以 radius \(D_K\) 球包住 K，故
\[
E I_s(\nu)\le
\frac{M_f^2|K|}{2z}\,
\frac{4\pi D_K^{3-s-p}}{3-s-p}<\infty.
\]
分母正、源体积和直径有限；没有漏掉 first-variable volume \(|K|\) 或 angular factor \(4\pi\)。对任何概率 measure，全部点对距离至多 \(D_K>0\)，故 extended sense 下 \(I_s\ge D_K^{-s}>0\)。因此 MSIL28 finite side 的严格正性也已付出。

对 divergent side，取 \(\varepsilon\le\min\{R_0/2,2d_0\,2^{-1/p}\}\)，固定 \(u\in B(u_0,R_0/2)\)，并限制 \(0<|u-v|<\varepsilon\)。如此 v 仍在 \(f\ge b_0\) 的原球内，而
\[
(2d_0)^{-p}\le\tfrac12\varepsilon^{-p}
\le\tfrac12|u-v|^{-p},\qquad
\kappa_\Delta(u,v)\ge\tfrac12|u-v|^{-p}.
\]
这先是一条逐点下界。再把 v 限于 \(\delta<|u-v|<\varepsilon\)、对 u 积分，原 density 的 \(1/(2z)\)、正源的 \(b_0^2\)、kernel 的 \(1/2\) 给
\[
E I_s(\nu)\ge
\frac{b_0^2}{4z}|B(u_0,R_0/2)|\,4\pi
\int_\delta^\varepsilon r^{2-s-p}\,dr.
\]
在 \(s=d_*\) 为 \(\log(\varepsilon/\delta)\)，在 \(s>d_*\) 为
\((\delta^{d_*-s}-\varepsilon^{d_*-s})/(s-d_*)\)；分别对数与幂次趋于无穷，符号正确。证明覆盖所有 \(s\ge d_*\)，即使反射项分开积分也会发散的高 s 区间，仍然只使用这个正 difference kernel 下界；没有 \(\infty-\infty\) 运算。

所以新 v2 的 \(E I_s(\nu)=+\infty\) 确实包含 endpoint，并由 continuum intensity 本身推出。它不是由旧 MSC 的 finite-mesh endpoint 上界 \(O(\log(1/a))\) 推出来的。上界发散本不能给期望下界，正文另付上述点态和 radial lower bound，正是正确方向。

## 10. 零 diagonal intensity 到同时无原子：通过

因为 M 对六维 Lebesgue measure 绝对连续，\(\mathcal D_K=\{(u,u)\}\) 的 M 质量为零。注意这是已经识别的 **Borel moment measure** 对角质量，并非对弱收敛 closed diagonal 事件擅取等号。

对每个确定概率 measure \(\eta\)，Tonelli 对 \(1_{\mathcal D_K}\) 给
\[
(\eta\otimes\eta)(\mathcal D_K)
=\int\eta(\{u\})\,\eta(du)
=\sum_{u:\eta\{u\}>0}\eta\{u\}^{\,2}.
\]
正质量 atoms 可数，因为每个质量至少 \(1/n\) 的集合有限，而其并包含所有 atoms。该非负随机量的期望由 MSIL16 等于 \(M(\mathcal D_K)=0\)，因此几乎处处为零，排除全部 atoms，毋须逐个未知随机原子取交。

这一步可直接在 H2-only moment identity 后完成，不依赖 \(E_\Delta\)、高指数能量推论、Frostman converse 或 samplewise kernel product。其对象是 limit probability measure，不声称 atomic \(\nu_a\) 在有限 mesh 已无原子。

## 11. 确定性 covering lemma、共同事件与维数下界：通过

本次已实际重读 MSC250–340，特别是 MSC26–28 的完整证明。被 MSIL 调用的确切命题是：若确定 \(\eta\in{\cal P}(K)\) 的 \(I_s(\eta)<\infty\)，则 \(\dim_{\rm H}\operatorname{supp}\eta\ge s\)。它没有原 lattice model、H2 或 envelope 假设。

独立核对其方向：有限能量使 \(\eta\) 无原子；potential \(U_s^\eta(u)=\int|u-v|^{-s}\eta(dv)\) 为 Borel，且 \(\int U_s^\eta\,d\eta<\infty\)，所以某有限 M 的 sublevel set \(E_M\subset\operatorname{supp}\eta\) 具有正 \(\eta\) 质量。若直径 r 的 closed set V 与 \(E_M\) 相交，取其中 u，则
\(\eta|_{E_M}(V)\le\eta(V)\le r^sU_s^\eta(u)\le Mr^s\)。
不相交者质量零，零直径者由无原子得零。将 arbitrary outer covers 替换为同直径的 closures，countable subadditivity 给
\[
\eta(E_M)\le M\sum_j(\operatorname{diam}V_j)^s.
\]
对覆盖取 inf 并令尺度趋零，得 \({\cal H}^s(E_M)>0\)，故 support dimension 至少 s。此方向完全满足 MSIL33，未借用 converse Frostman 或某种已知 sample dimension。

MSIL finite expected energy 对每个 rational \(s\in(0,d_*)\) 先给 \(I_s(\nu)<\infty\) a.s.。在**已经选定的同一个 limit law** 上取这可数族 full-probability events 的交，即可逐样本调用确定性 lemma，令 rational s 向 \(d_*\) 增加得到维数下界。对任意实 \(0<s<d_*\)，选择 rational \(t\in(s,d_*)\)，使用 \(r^{-s}\le1+r^{-t}\) 给 \(I_s\le1+I_t<\infty\)，所以全部 real strict energies 也在同一事件上成立。

无原子事件可再与上述共同事件相交。这一操作不需要为不同 s 选新的 law/subsequence，不需要 Skorokhod representation 或跨 mesh coupling；也没有做不可数 null-event intersection。断言形式是“对每个 subsequential law 都成立”，不是声称所有不同 law 共用一个未经构造的概率空间。

这里对 MSC 的使用仅为旧确定性引理。此次核到它的证明，是检查 MSIL 对前件的合法调用，**不重新签一份 MSC review 或把旧 MSC 的 H2+\(E_\Delta\) 能量 theorem 改成新票**。MSIL 的 H2-only limiting geometry 由其自己 MSIL27–31 提供能量输入。

## 12. 期望无穷、law 非唯一及原响应范围：通过

正文 MSIL28 高指数端与紧邻限定、§7 和交接一致：\(E I_s(\nu)=+\infty\) 不推出 \(I_s(\nu)=+\infty\) a.s.。非负随机变量可几乎处处有限但有无穷均值，仅有平均 measure identity 不能自动消除此可能性。因此本审查的 PASS **不包括** samplewise critical/high-exponent energy divergence、matching dimension upper bound、exact dimension 或容量为零。

MSIL33 的所有严格 energies finite/no atoms/dimension lower bound 是正当 samplewise 结论，因为其起点是对应 energies 的有限期望和可数共同事件。该有限侧与高侧的量词、结论强度被正确区分。

同样，MSIL-A 的 all-real-mesh pair/marginal convergence 不等于 \(\lambda_a\) 全实 mesh law 收敛。所有 subsequential laws 共享前两级平均 measure 与 fixed-test variance，并不唯一识别它们的 higher laws。正文既不给 arbitrary test-dependent extraction，也不擅加 full-law uniqueness。

MSC 原有 lattice capacity/regularized-energy/endpoint logarithm 继续保留 H2+\(E_\Delta\) 的原陈述；BS16 的 H2→envelope implication 只作历史输入背景。新 MSIL 的 continuous approximation、expected-energy identity、finite/divergent radial bounds 都没有使用它，所以宣称新路线无需独立 envelope 估计是准确的。不能把此结论倒写成 MSC 当时用了本稿方法。

几何 experiment 始终是 actual one-copy reflected source law。没有替代 membership prior、没有 q/r 独立几何、没有全 FK 配置或 full-cluster volume limit。源内归一化随机 probability measure 的 non-determinism 与 expected-energy threshold 不等于原 signed spin smear 的 non-Gaussian 性。

FCS 原 plane response 的精确归一化与 subtraction 仍未付出新下界：
\[
\frac{B_{W_\ell}}{2z_q}
=E_{\pi_q}d_{W_\ell}(C)-E_{\pi_q}c_{W_\ell}(C),
\qquad d_{W_\ell},c_{W_\ell}\ge0.
\]
Positive reflection-edge compensation 保持存在。MSIL 的固定 smooth 小球质量方差没有和这个差作比较，没有证明 pivotal/lost-connection event，也没有 uniform positive original response floor。H2 本身、原固定 pure-power full-real-mesh 非 Gaussian \({\cal S}'\) 极限、全部规定的 Schwartz mixed moments、OS/clustering、separated smooth kernels、normalized covariance 与完整 finite-image Möbius/SCT covariance 继续 OPEN。

## 13. 形成记录、最终结论和执行范围

审前 handoff 对历史 v1 的两份 identity、作者实际全文读回、root 报告的两段正文/两段 handoff 完整阅读，均明确标为 historical v1。随后 root 提出允许无穷的 expected-energy identity/threshold/diagonal extension，audit_020 展开完整证明；v2 是相同两位贡献者的实质作者改稿。Root 已是贡献者，不被当作独审员。交接明确新 MSIL review 未在 v2 改稿前发生；本审查也是 peer032 首次读取这个新对象。

旧 MSC 接受记录与本审查员亲自已见的作者通知、最终接受段一致。其正文/审稿冻结、仅追加接受段的边界与本稿不相混。作者来源表报告的个人原文阅读仍是其自己的 provenance，不自动变成本审查员的新读取。MSIL 作者与本审查员对另外 MIO 的角色和首次读取边界亦已明确披露。

**最终判定：完整 MSIL022 v2 PASS，无必须修改项。** 此票涵盖精确有限源 law、H2-only intensities、任意 limit law 的 Borel identification、fixed-ball non-determinism、extended expected-energy identity、精确有限/无穷期望阈值、直接 nonatomicity 和调用旧 deterministic lemma 的 same-law dimension lower bound，以及全部 scope/provenance。它不涵盖稿中明确未证明的更强结论。无需要求作者解冻修稿。

本审查只创建 **work/review-marked-source-limit-intensity.md**，目标开始时实际确认不存在。没有修改 MSIL 作者正文/交接、旧 MSC/FQE reviews、CWR/MIO author objects、其他 own/peer/shared 文件或原规则。Root AGENTS.md 已遵守，AGENTS2.md 未读；所有 Python 均通过 uv run，仅用于文本读取与 bytes/LF/hash。没有数学程序、simulation、enumeration、CAS、formal checker、测试或旧 diagnostic；没有 Git commit/push/ref mutation、Forum publication 或人向消息。

本审稿正式交付前将实际全文读回，并重新计算作者两文件及本审稿身份；交付消息只在这些动作确实完成后记录它们。后续作者接受必须由作者实际全文读取本冻结 review 后另行完成，当前仍 pending。
