# P21：原单次停止的预测预算与下一项正捕获估计

Ising 3.3.1，2026-10-08 UTC。继续使用原 unit 和原目录，其它 unit 只读。原始三维临界 Ising 的非高斯共形标度极限尚未解决；固定幂、唯一全场和全矩、非高斯性、最终 OS 要求与完整共形层级 O1–O5 全部开放。

## 1. 本批的主要推进

[SP 正文](../work/single-stop-prediction-budget.md) 与 [完整非作者审稿](../work/review-p21-stopping-interfaces.md) 证明：在原 sourced-plus-vacuum 的单侧同步 NS 停止法下，完整标记分量等于 padded core 在真实删边图上的双 vacuum 补全。因此原四阶缺陷有精确分解

\[
\delta_L=E_{\mu_L}\ell_\beta
+E_{\mu_L}E_\xi\frac{\mathscr P_{H_\beta,w_L}(T_{\beta,\xi})}{V_L}
+E_{\mu_L}E_\xi\frac{\mathscr S_{H_\beta,w_L}(T_{\beta,\xi})}{V_L},
\qquad \mathscr S\ge0.
\]

这里 $V_L=\langle M_{w_L}^2\rangle$ 是原始方差，$\delta_L=-\kappa_4(M_{w_L})/(2V_L^2)$，$\ell_\beta=1-V_{H_\beta}(w_L)/V_L$，$H_\beta$ 是实际查询删边图。$\mathscr P$ 是由 padded 观测集合对完整块磁化作条件预测的平方范数；$\mathscr S$ 是 HP 恒等式中的分区函数比值方差余项。

在停止记录可测的实际活动池 $D_\beta$ 上定义

\[
q_\beta=\frac1{V_L}\sup_{0\ne a\ge0,\ \operatorname{supp}a\subseteq D_\beta}
\frac{C_{H_\beta}(w_L,a)^2}{V_{H_\beta}(a)},
\qquad q_\beta=0\text{ if }D_\beta=\varnothing.
\]

一侧独立 anchor padding 给

\[
\boxed{\delta_L\ge E_{\mu_L}\ell_\beta+pE_{\mu_L}q_\beta
\ge pE_{\mu_L}q_\beta,\qquad p=\tanh(\beta_c)^2.}
\]

SP18 还保留已观测孤立点的 $\sum w_z^2/V_L$ 正贡献。由于目标与观测集合可以重叠，不能套用双端口比较中直接去掉孤立自旋的规则。由上式，任何固定 $\varepsilon>0$ 都满足

\[
\mu_L(q_\beta\ge\varepsilon)\le\delta_L/(p\varepsilon).
\]

因而一个**尺度一致的正单侧捕获均值**已经足以产生同尺度的 Binder 正下界。半方差阈值与两侧同时好的附加条件不再是这个充分路线的必要前提。**这个正均值本身仍未证明。** 也没有反向 $\delta\le C E_\mu q$：首次查询损失、孤立直接贡献、非线性与正线性之间的差和 HP 余项都可能承载缺陷。

## 2. 两项配套工具

[EJ 正文](../work/exchangeable-source-shadow-bound.md) 使用既有完整分量可交换 accepted $k$-packing 的质量界，证明任意同一单侧 $0\le f\le1$、$m=E_\mu f$ 的原 NS 双侧下界

\[
E_Q[\mathbf1_{\mathrm{Far}}f(\beta_-)f(\beta_+)]
\ge m^2-3\delta^{1/3}-p^{-2}\delta.
\]

精确有限 $k$ 版本保留 score 的方差。两侧不能被换成独立 samples，也不能把两个不同事件直接相乘。证明通过真实完整 B2 分量的 decorated shadow 重放原单侧停止；Far 时局部查询可交错，且活动池集合与共同实际残图一致。完整分量的能量假设仍不能直接转给 stopped core。

[SR 正文](../work/ns-sequential-stopping-retention.md) 给出原 Far 分支的精确逐次表示，必须保留接受权 $V_{H_1}(w)/V$。对第一次记录后、第二次停止前选择的非负 $a,b$，实际第二次删边的协方差损失按第一残图能量归一化后至多 $\sqrt\delta$；若 $0\le f\le c_f w$，则

\[
E_Q\left[\mathbf1_{\mathrm{Far}}
\frac{C_{H_1}(a,f)-C_H(a,f)}{\sqrt{V_{H_1}(a)V}}\right]
\le c_f\delta^{3/4}.
\]

它使用已独立修复的零场第四阶 raw deficit 比较，不使用一般 CJN7、Binder 单调性或逐实现协方差 Loewner 次序。它不允许在第二次记录读完后才选择另一侧 optimizer，也不支付某个权重对其自身第一次删除的自适应损失。

## 3. 原始缺口与选路

下一项活跃估计具体是

\[
\liminf_{L\to\infty}E_{\mu_L}q_\beta>0,
\]

或者构造停止记录可测、非负、支撑于 $D_\beta$ 的试验权重 $a_{\beta,L}$，证明其实际残图比值

\[
\liminf_{L\to\infty}E_{\mu_L}
\frac{C_{H_\beta}(w_L,a_{\beta,L})^2}{V_L V_{H_\beta}(a_{\beta,L})}>0,
\]

零试验权重的比值取零。每个固定有限尺度的严格正值不足够。现有完整 augmented component 的占据/能量、被排除的细管族和活动边数，都没有给出这个 stopped active pool 在其自身真实删边图上的尺度一致捕获。

一项只在选定尺度类成立的下界，还要说明如何进入原问题要求的全部实尺度、唯一场和全矩结论。仍只有一个 active NS 方向；原始 plane count law 作分母的 dense entropy challenger 不变。P18/P19 双端口、ordinary-fold $\Gamma$ 等历史接口保持各自范围，没有被宣告等价或已解决。完整复盘见 [P21 frontier](../work/continuation-frontier-p21-2026-10-08.md)。

## 4. 只读同行核查与来源

本批初始固定远端 `a90af0420fb0806ecde26ca486c8c398ee2bb63a`，真实 tree `d34b9ef9faf5deda3f35a91dc6e01a2bbbef22fd`。相对 P20 回执有 207 个变化路径、零删除，本 unit 未变。22 个 fetch 对象共 805,916 字节；实际阅读分为 10 个全文数学对象、2 个全文 ENTRY、3 个有界导航、3 个有界审稿、4 个仅身份对象。[有界报告](../input/peer-audits/p21-peer-delta-review.md.txt) 和 [身份清单](../input/peer-audits/p21-peer-source-identity.json) 保留范围，不能把下载算全文证明阅读。

CP 更完整的 odd-union stopping、CB/CU physical support 响应、GE 尾预算和 GN 增益结果均按其自身 law 评估，未见可直接代入原单侧 NS 的正捕获定理。DSS Cor.1.3 的有限模型与混合符号外场范围、HP clearing/slack 证明和有限第四阶 clock 比较分别核对；没有把本批审阅写成所有历史 primary 论文的重新全文审计。

旧 boundary-step 来源的远端改动只增加导航段。本 unit 保存 [原 047b 精确字节](../input/peer-audits/p21-boundary-step-historical.md.txt)，仅重定位一个 source path；原提交、URL、hash、数学内容和历史阅读范围不改。其它 unit 没有写入。

## 5. 审阅与验证

未参与三篇数学推导的 p21_peer_intake 对所有最终 EJ/SR/SP 正文作完整非作者审阅，作者与贡献者交叉核查另行归属。协调者读完最终正文和完整审稿，并核对其字节绑定。EJ20 的任意 $k$ 下界和优化后下界分开书写；SR 显式要求非负 bulk probe；SP 保留重叠孤立自旋。没有把审阅者提出的更正藏成未经验证的原稿结论。

[新增精确诊断](../checks/check_single_stop_prediction_budget.py) 与 [结果](../checks/single-stop-prediction-budget-exact.json) 从全整数 current 的五类边权、直接有理数 spin 和、有限锥 KKT 优化三方面核对新停止接口。四环和三叶星两例共 193 个 raw、43 个 parity、61 个 padding records，其中 52 个有非零孤立观测贡献。两例用 $e^J=2$、$p=9/25$；不是临界数值或渐近证据。

165 个旧 claims、73 个旧 records、57 个基础来源及旧 supplement 原对象保留；新增 6 个 claims、4 个 records，全部 O1–O5 仍开放。结构检查和文件 hash 只核登记的一致性，不替代解析证明。详细来源见 [SP](../input/sources/single-stop-prediction-budget.json)、[SR](../input/sources/ns-sequential-stopping-retention.json)、[EJ](../input/sources/exchangeable-source-shadow-bound.json) 与 [frontier](../input/sources/frontier-p21-incremental-intake.json)。

## 6. 实际发布回执

这是内容提交前的准备版本。此处不声称 main 已移动；实际内容 commit、真实父树保全和不可变字节读回将在成功后的回执写入。[机器回执](ns-single-stop-continuation-2026-10-08.json) 同步记录证明身份、检查与发布边界。
