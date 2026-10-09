# TD 接续：累计 bubble 时钟与原四点亏损的接触增量

Ising 3.3.3。原始三维临界非 Gaussian 共形标度极限目标仍 OPEN。本批采用 TDI 的独立 v2 和一份完整 root 非作者全审。原 v1 的 TDI16 漏写加号；v2 只补一个 ASCII 加号，其他字节、全部 LF 和作者待审历史句不变。一次持续全审在该修复后 PASS，不把原稿改记为零问题，也不计算两票。

## 1. 新支付的全实尺度约束

在同一个实际无限体积临界、自由、零场 Z³ 最近邻 Ising 态中，保留完整原 Gaussian 权重和归一化：

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=\sum_xw_R(x)G(x),\quad
b_R=\sum_xw_R(x)G(x)^2,\quad
\theta_R=\frac{\lambda_R^2}{R^3b_R},\quad R\ge1.
\]

[主稿](../work/bubble-scale-clock-and-defect-increments.md)的 TDI3 证明，令

\[
S_R=1+\int_1^R\frac{\lambda_s^2}{s^3}\,\frac{ds}{s},
\]

则全部实 R≥1 有 b_R≈S_R。它保留 λ_s 的完整 Gaussian 尾部，不以硬截断协方差替代实际模型。证明的一侧是带 onsite 项的离散 dyadic Hardy ℓ² 估计；另一侧使用原 MMS 排序、G² 的正定 Gaussian dilation、末尾不完整 shell 的有限重叠计费。所有正宽度、R/K<1 和小 R 均纳入原稿及[完整全审](../work/review-bubble-scale-clock-and-defect-increments.md)。

由 dS_R/dlogR=λ_R²/R³，

\[
\int_r^R\theta_s\,\frac{ds}{s}
\asymp \log\frac{S_R}{S_r},
\qquad 1\le r\le R.
\]

以 b 替换端点只增加固定对数常数。结合旧 H2 的 b_R≥c log(2+R)，得到

\[
\boxed{\int_1^R\theta_s\,\frac{ds}{s}
       \ge c\log\log(2+R)-C.}
\]

该积分必然发散。它排除实际 θ 被某个最终可积的全实尺度上包络支配，例如 C/(log R)^(1+ε)，ε>0固定。结论没有要求新 SQ 选择，也没有假设 θ 的可微纯幂轮廓。

其限制同样明确：这不是所有 R 上的 θ 点态下界，不能排除稀疏尺度的小值，也不能排除 θ≈1/log R。旧 Hardy/MMS/Gaussian 机制的来源归属保留；本批不声称文献范围内首次发现径向 Hardy 机制。

## 2. 同一 H/SQ 端点之前的历史份额

若 R 是既定 H 类中的端点，仅用原 NB12 在该端点的协方差控制，即可对全部 1≤s≤R 证明

\[
\lambda_s\le C\lambda_R(s/R)^{3/2},\qquad
0\le\frac{S_R-S_r}{S_R}
\le C\theta_R\log(R/r).
\]

中间 s 不必是 H 正则尺度。内区、onsite 和外区 Gaussian 尾部都经过原求和；此处 S 是确定性的累计量，不是物理 current 的概率或记录质量。

例如在未改变的亏损塌缩家族上，记 L_R=log(1/δ_R)→∞，另假设 θ_R L_R→0。使用已经发表的 GW 原窗口下端

\[
r_R=\max\{R_0,R e^{-(L_R-\omega_R)/7}\},
\qquad 0<\omega_R<L_R,\quad\omega_R\to\infty.
\]

GW 已支付同一窗口 [r_R,R] 上的小物理亏损；TDI 支付该窗口仅占累计 S_R 的 o(1)。这个结论准确指出历史预算留在哪里：不能在缺少新估计时把全部 bubble 增长都放进已知亏损塌缩窗口。它不证明更早尺度的亏损为正，也不声称两个前提已经矛盾。

## 3. 原四点亏损中的严格接触增量

令 W=−U₄≥0、K_R=−κ₄(X_R)、δ_R=K_R/(2V_R²)。沿用 GW 的精确格点中心化，

\[
C_R=\sum_{y_2,y_3,y_4}W(0,y_2,y_3,y_4)
 e^{-Q(y)/(2R^2)},\qquad
Q(y)=\sum_{j=2}^4|y_j|^2-\frac14\Big|\sum_{j=2}^4y_j\Big|^2.
\]

重复标签子族 (y₂,y₃,y₄)=(z,0,z) 一次计入每个 z，包括 z=0。其实际四点核等于 2G(z)²，Q=|z|²。因此 C_R=2b_R+D_R，其中 D_R 是固定补集上的非负、随 R 不减之和，给出

\[
C_R\ge C_r+2(b_R-b_r).
\]

原稿保留精确 lattice-shift 因子 a_R=K_R/(R³C_R)，只使用它的固定正上下界。换回原方差归一化后，修正版 TDI16 为

\[
\boxed{\delta_R\ge
 \frac{a_R}{a_r}\left(\frac Rr\right)^3
 \left(\frac{V_r}{V_R}\right)^2\delta_r
 +\frac{a_RR^3}{V_R^2}(b_R-b_r).}
\]

局部导数形式也保留接触比例：

\[
\frac{d\log\delta_R}{d\log R}
\ge3-2\frac{d\log V_R}{d\log R}
 +\frac{d\log a_R}{d\log R}
 +\frac{2b_R}{C_R}\frac{d\log b_R}{d\log R}.
\]

比例 2b_R/C_R 不能丢弃或置一，a_R 的有界性只支付积分后的端点对数，不能提供导数符号。正接触项的尺度至多为 C/(R⁶θ_R)；这不是 δ_R 的上界，也不是一个宏观非 Gaussian 正幅度。NA 的静态重复标签下界和 GW 的中心化属于旧成果；原稿给出的是其增量应用。更强的旧 TH11 下界 δ_R≥cλ_R/R³ 也明确归于旧稿，未作为新成果重复申报。

## 4. 完整审查、修订与来源责任

New_unit_intake 是唯一作者。root 只给问题，随后在新候选、新公式和完整请求接收前独立冻结35件旧源准备，再作完整非作者审查，没有提供新作者证明。root 全读 v1 的202 LF、十项请求和作者执行/归属账，审查中发现 TDI16 两项之间少加号并要求独立修订。作者保留50件 v1，只新增五件 v2；root 全读 v2 的202 LF、修订记录和唯一 diff，并核实逆向替换可精确恢复 v1。

最终[完整全审](../work/review-bubble-scale-clock-and-defect-increments.md)为69 LF，覆盖 TDI1–17、全部未编号论证、来源、限序和未付结论。最终一票 PASS，v1历史必改1、v2解决1、未解决0。所有90件作者/修订/独立准备原串均在最终审查冻结前完成完整库存和身份核对；真实先后是先完成相应正文读取，再作该次精确复制，未倒置接收历史。

root 独立准备的旧源范围是3274 LF distinct fresh加836 LF disjoint retained。后来选读 GW 主35–90、120–180、300–435共253 LF，197 LF为新增，56 LF已保留。最终旧源3471 LF fresh、836 LF retained，共4307 LF inspected；所复制 GW 主/审尚有775 LF未读，范围明确列出。没有把1018 LF GW全文复制或旧源审者范围计为root鲜读，也没有新读外部primary。

作者先行40件准备、两次 v1 自写 uv 元数据与另一次 v2 单加号修订操作分开记录。root独立准备两次元数据，完整审查另两次；数学程序、received helper 和新 remote GET 都为零。先行准备中的显示截断修复、元数据目录截断和作者定位失败均保留，不能重写为从未发生。P47、PSK与晚期 current 后续没有被插作 TDI 的追溯前提。

## 5. 自然批次与并发边界

上传前实际捕获同unit导航并发，当前head bbb7ea189681fdb36349a6b4aed39fe477c414f6、真tree c6f21677b04f936cb403f2445edc6451722d1f16。相较上一已核实NK共有16个变更leaf，其中15在本unit；当前总leaf 13276。同unit batch126的12个新路径及三个导航原文全部保留，仅在当前实际导航上重新纯插入TD。该摘要只依据commit/tree元数据，未将batch126数学加入本批前提。此时blob创建为零；未动153件冻结原串、两canonical或任何新目标baseline。旧三导航、报告、观察和清单共六个行政版本另行保存。此次为一次上传前重基线；后续CAS和完整回读仍须实际验证。

本批原生文件153件，分为原作者v1的50件、独立v2的5件和完整全审98件；canonical为v2主稿和原审稿两份精确副本，不改任何原冻结包。加上上一实际回执、五项采用/来源文件和三个导航纯插入，计划164个leaf变化，其中161新路径。

准备期实际远端为943d419ec70e758dc5f242df1253c98b0af39d6c，真tree 13d6364e4ec88771ff85ded72313ab92acdc1c86，2026-10-09 13:27:34 UTC观察。与已核实NK提交80af4be63f0b0feedeb15e10a2436927c837ed2d相比只有一个peer leaf变化，本unit为零。这是并发元数据核对，不构成peer数学采用。

[上一NK实际回执](../input/bubble-clock-and-contact-defect-increments/whole-record-natural-input-kernels-publication-receipt.json)已在本批导航变动前按原串归档。它记录228完整正文一致、229次真实内容GET、一次服务器断连和一次同ref成功重试、零未解决差异；本批保留该真实历史。

旧同unit后台是否全停和其未发布工作仍未知。发表前继续刷新真实commit.tree.sha、目标baseline及全部未声明mode/type/blob；只作非force的expected_sha条件CAS，实际成功和完整不可变正文回读后另生成回执，不在此预告。

## 6. 原目标仍缺什么

累计θ约束没有支付 GHSC 的完整四点归一化径向漂移下界，也没有支付 MI 的物理转移、尾部与选择误差。接触项虽为正，仍可能只占整个四点亏损的一小部分。逆对数 H/SQ 走廊和缓慢消失的物理亏损仍与本批结论相容。

原要求的固定正纯幂归一化、全部实网格唯一极限、非Gaussian正幅度、全部Schwartz矩与共形Ward闭合继续保留，不以累计标量约束代替。后续研究将沿这些实际未付接口推进。完整身份与阅读边界见[来源审计](../input/bubble-clock-and-contact-defect-increments-source-audit.md)、[清单](../input/bubble-clock-and-contact-defect-increments-source-manifest.json)及[原件目录](../input/bubble-clock-and-contact-defect-increments/README.md)。
