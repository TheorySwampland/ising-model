# Third-batch final scope review

日期：2026-10-09，Ising 3.3.10。
Reviewer: /root/reflection_stress.
Reviewed report: [output/batch-03.md](../output/batch-03.md).

**最终结论：通过，集成读回已关闭。** 已读回更新后的 loop L21a/L25 和报告 B3.9 的共同幅度量词；报告与所链接证明在已证强弱、符号和条件范围上相符。本次是第三批集成范围审查，不是重新开展研究，也不重复已通过的有限 checks。

完整读取了第三批报告和 metric-source-projection 主稿，并核对本分支已完整审过的 dense-remeshing、shear-spectral-estimate、diagonal-shear-variance，以及 loop 的真实候选、精确应变、非线性余项接口。本审查不以报告文字替代各独立证明记录。

## 1. 无条件估计与 (M) 的边界

报告正确地区分下列范围：

- B3.3–B3.5 是指定原临界自由态上的实际 ordinary covariance 结果，无需 field-law existence、固定幂矩前提或非高斯性。逐点 trace 为零与真实分量位置是 B3.4–B3.5 的必要输入，报告均保留。
- B3.5 与外部变量配对的准确代价是 \(C_h\sqrt a\,\|F_a\|_2\)。报告没有把这一步变成无条件的全部归一化场混合矩估计。
- B3.7 明确依赖实际统一 Schwartz 矩前提 (M)。其新 \(\sqrt a\) 误差不再要求 bubble 前提，但移除 bubble 不等于移除外态矩控制。
- 代入题面 \(b_a=c a^{3-\Delta}\)、\(1/2<\Delta<1\) 时，
  \(b_a^2a^{-3}=c^2a^{3-2\Delta}\to0\)，与另外的 \(a^2,\sqrt a\) 一同消失。这个计算只处理已经列出的误差，不控制 \(\mathcal N_a\) 本身。
- B3.12–B3.13 的实际 endpoint field difference 不需原场 tightness 或 (M)。已有 law limit 可通过同一耦合转移，多项式混合矩传递仍要求原场统一矩，报告明确写出。
- metric 的 Fisher、KL 与局部探针常数依赖固定正 \(\beta\) 及明确小耦合邻域，但不依赖支持大小、临界 mixing 或 field moments；这不声称任意远离该邻域的耦合都具有同一常数。

因此“无条件”在报告中没有扩大成完整三维临界共形结论。

## 2. B3.9 幅度重整化的符号

记 \(T=T_a^0(e(v_h))\)、\(P=\mathcal P_a(v_h)\)、\(N=\mathcal N_a(h)\)，并始终对同一外态配对。B3.7 给
\[
\langle(P-T)F_a\rangle=-\langle NF_a\rangle+o(1).
\]
因此对固定候选幅度 \(Z_T\)，
\[
\langle(P-Z_TT)F_a\rangle
=-\langle[N-(1-Z_T)T]F_a\rangle+o(1).
\]
所以 B3.9 的 \(N-(1-Z_T)T\) **符号正确**；若写为 \(N-(Z_T-1)T\) 则会错误。

B3.9 只被列为待证目标，报告未断言已经存在有限非零幅度。为避免逐探针调参解读，本审查建议明确这里是同一个与 \(h\)、外源数量及其测试函数无关的 \(Z_T\)。root 已采纳，最终报告已直接读回核实；这项量词澄清没有改变 (B3.9) 的符号或数学结论。

即使此目标对全部允许的无散度方向闭合，仍未支付 trace/Weyl、纵向部分、非零连续 tensor 或有限 SCT 连接区域。报告保留了这些独立义务。

## 3. OS 结果只属于指定法向和同一真实空间

B3.10 中的 counterterm 是 \(\kappa(k_3)\)，不是一个已证常数。谱的零频代表只在几乎处处固定 \(k_3\) 上先完成二维构造，报告没有越过例外纤维。

B3.11 只应用于 \(Q_{12}\) 的法向 \(e_1,e_2\)，且要求全部 source 自旋端点严格在正半空间。此时第三轴卷积不能连接原、反射 anchor supports，所以它准确消失。法向 \(e_3\) 可能被该卷积连接，报告正确保留其缺口。

后续 mixed bound 是同一 OS Hilbert 空间中的 source 范数乘真实外态范数，允许全部外态，但不对外态范数作无条件统一上界。这与第二批 vacuum packet 的半导数估计有明确区别。

对角新增结果只给普通 covariance 方差；报告没有把它误写成全部法向的 Dirichlet 范数。raw smooth body source 的已证 OS 平方范数是 \(O(R)\)，没有以接触项正性、source normalization 或未知下界把它变为 \(O(1)\)。

## 4. 三种操作没有混在一起

**原临界模型的 observables。** \(Q_{ij}\)、\(Z_{ij}\) 和 \(Q^0\) 的对角自旋对仍在同一个原 NN Gibbs 态下求期望。把两个旧自旋作距离二或对角配对只是选择 observable，不表示加入对应 couplings。

**实际有限图重连。** loop 与 dense-remeshing 的 permutation 把原 NN 图变成与其同构的有限范围图；其线性 convex paths 保持所有 pair couplings 非负，但会出现原格点中的非 NN 边。B3.12 的强场比较是端点推前与原态的明确 coupling，不适用于尚未审定 Gaussian domination 的全部中间图律。两条真实路径切向量的有符号差也没有被冒充为任意双向参数下都铁磁的一条新路径。

**原 NN 图上的耦合改变。** metric 的 \(K,L\) 保持同一 NN 边集，只改变有限个有效耦合，并从同一个参考 Gibbs 态作有限 tilt。其 geometric retained-density interpolation 不等于实际 linear bond-coupling interpolation；报告明确区分。原态可能选为规定的临界自由态，但 deformed \(K,L\) 不被声称仍处于临界曲面。

完整 odd record 保留微观信息，和另一操作下固定 smooth spin observables 的差趋零并不矛盾。前者不否定后者，更不反证 conformal covariance；报告的比较只针对恰当对象。

## 5. 非线性余项、局部检测及有限 checks 的强弱

B3.8 的 shell witness 与至少四次 Walsh 成分是固定格距的实际局部结论。报告没有将它升级为 B3.6 的宏观混合不消失，也没有声称任何可能的 pair-coupling 路径都不可用；它只排除给定路径中的直接指数线性化和无代价 core-contact 删除。

metric 的 \(R_e\) 是半径三、依赖指定耦合与实际条件核的 bounded local odd-record function。B3.17 的完整 bond duality 不等于应力或连续 Ward identity；报告明确保留这个区别。

密集重排的 sharpness 仅针对指定 coupling 和一个固定 smooth test，不是所有测试、所有 couplings 或 Wasserstein 最优率。其块宽 \(M\asymp a^{-1}\) 时，上界不再消失；报告没有把微观置换累积成有限 SCT。

检查表准确限制了有限枚举的用途。尤其 metric nonlinear entropy 的 80 位 Decimal 没有被当作 interval certificate；一般参数、无限体积与临界范围由分析证明负责。

## 6. 最终集成读回

初次读取时 loop 稿仍保留旧 L21 与旧 L25 的 bubble 版本。现已完整读回该稿更新的 §§4.1–5：旧 L21 明确保留为历史绝对协方差路径；新 L21a 使用 D11 的真实无迹 signed 方差、逐顶点 trace 为零及自然位置的 \(O(a^2)\) stencil error，准确给无条件 \(\sqrt a\)。更新后的 L25 明确另用矩条件供应 \(\sup_a\|F_a\|_2<\infty\)，误差已变为 \(O(a^2+b_a^2a^{-3}+\sqrt a)\)。没有把“L21a 无条件”扩大成“L25 无矩前提”。

本审查没有改动第三批报告、其他作者主稿或数学结论。唯一提出的 \(Z_T\) 全部探针共用量词澄清已由 root 实施。没有尚未关闭的强弱、符号或操作类型纠正要求；其余个别正在落盘的 review 链接由 root 的最终结构检查负责，不影响本次已完成的数学范围审。

