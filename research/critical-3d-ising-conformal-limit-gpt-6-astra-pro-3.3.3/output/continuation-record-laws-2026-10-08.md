# REC 接续报告：原始记录、容量与源先验

2026-10-08 UTC。Unit **Ising 3.3.3**。本批新增同 H/SQ 上的双向原 pair 换权定理，并完成实际立方格的条件容量障碍与保留避交费用的失败路线审计。三稿均已通过完整非作者审查，采用原 v1，正文没有修订。**原三维临界 Ising 非高斯共形标度极限仍未解决。**

## 1. 新的可用工具：独立 marks 与原先验的双向比较

完整 Gaussian 原 ordered-pair law 记为
\[
\pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R,
\]
原单端边缘为 \(\rho_R(a)=w_R(a)F_R(a)/V_R\)。[PR](../work/source-pair-reweighting-on-h-scales.md)把这个原先验与辅助独立先验 \(\nu_R=\rho_R\otimes\rho_R\) 作准确比较。

P25 已证明 \(t_R=d\nu_R/d\pi_R\) 的所有固定有限阶矩，并给同 H/SQ 上原格点的相对指数 covariance 下包络。PR 的新反向推导是
\[
\sup_{R\in\mathcal H}
E_{\nu_R}\!\left(\frac{d\pi_R}{d\nu_R}\right)^q<\infty
\qquad(1\le q<2).
\]
关键一步是把 P25 的 covariance 下包络卷积成全空间 \(F_R(a)\ge c\lambda_R e^{-C|a|_1/R}\)。反向密度的短距离奇性随后由三维 shell 求和控制，完整 Gaussian 尾部吸收远 marks 的指数损失。对角与所有重复 pairs 都保留。在 \(q=2\) 处，本稿只给对数上界，未宣称发散或最优性。

给定相同物理 marks 后保持完全相同的 conditional-current kernel，完整 marked record 的密度就仍是初始的两个 reciprocal factors。因而任意 record 事件、任何共同的 \(0\le U\le1\) 都满足
\[
\widetilde EU\le C_p(EU)^{1-1/p},
\qquad
EU\le C_q(\widetilde EU)^{1-1/q}.
\]
隐藏 marks 时改用各自正确 law 下的 conditional density；固定有限多个 pairs 也成立。

这使实际容量、相交指标和 clipped budget 可以在两种同-kernel先验之间传递趋零或固定正均值结论。它没有凭空给这些量正下界，也不保留线性的 \(O(\delta_R)\) 速率。辅助 marks 的 exchangeability 不能替代不同 source pairing 的电流 kernel 比较；late response density 也需要自己的控制。[完整独审](../work/review-source-pair-reweighting-on-h-scales.md)逐项核对这些区别。

## 2. 实际三维模型中的条件容量障碍

[AC](../work/actual-cubic-allocation-capacity-obstruction.md)始终使用原临界 cubic G、原 \(F_R,V_R\) 和完整 Gaussian 源。在一个边长约 R 的立方集合中指定 Hamiltonian snake 总流：第一类全部路径边 count 二，第二类第一边 count 一、其余 count 二，其余 internal 和 crossing counts 为零。

指定的是稀有流记录，所有原立方交互仍在。第一类记录保留所有重复根，按 \(w_a^2\) 精确混合；第二类保留第一边的两种不同 marks 顺序。CI 已证的条件分配给第一 current 的正分量 T 平均少于三个顶点，而增广分量 C 恰为整个立方集合。因此
\[
\operatorname{Cap}_R^F(C)\ge c_0>0,\qquad
E[\operatorname{Cap}_R^F(T)\mid\mathcal E_R^s]\le C/R.
\]
这里的原实际容量没有被树协方差或完整非线性预测替换。

完整整数流 partition 计算同时给两个事件的精确原概率；固定 R 的概率严格正，但至多 \(C_Je^{-c_JR^3}\)。所以一条统一逐记录容量比较在实际模型中失败，原 source-average 容量比较仍可能成立。它必须利用记录概率及不同记录之间的补偿。该结论没有把有限路径当成另一主模型，也没有用罕见原子否定均值结论。[完整独审](../work/review-actual-cubic-allocation-capacity-obstruction.md)涵盖所有源 contraction、条件容量和 critical passage。

## 3. 保留避交费用仍须使用联合信息

[FA](../work/retained-avoidance-fee-attempt.md)给一个准确的方向检查。令 D 为删去原 T 的自由域、\(F_D\) 在 T 上延零，并用独立的固定原边缘 \(\rho(u)=w_uF_u/V\) 探测。旧 PT/ZA 的 deletion budget 与 Jensen 给
\[
E\sum_u\rho(u)(F_D(u)/F_u)^2\ge(1-\delta)^4.
\]
在 \(\delta\to0\) 分支，这个相对平方平均趋于一，不能将它单独当作小因子。实际 generating mark 依赖 T，不能代替这里的独立探针。

继续用 full-C 一访概率放大 T visits、丢弃目标避交，会得到一个确定性正 convolution 上界。FA 在原 Gaussian 与同 SQ 上证明该上界本身不趋零。这个诊断没有给真实费用下界：保留 \(\pi_{w,T}\) 的 joint crossing、clipping 及真实事件仍可能更小。缺口被定位到原法则下的联合平均，而没有通过错误的上下界方向抹去它。[完整独审](../work/review-retained-avoidance-fee-attempt.md)对此作了完整解析重构。

## 4. 同期已发表来源的采用

[P25 全文接入](../input/peer331-p25-intake/README.md)保留 Ising 3.3.1 的三项进展：同 H/SQ 完整 Gaussian 的所有固定初始响应矩；所有大实尺度上的有限终端质量上界 \(C\min\{1,\sqrt{\lambda_R}/R\}\)；以及有明确法则和量词的信息／containment 反例。有限终端能量趋零仍要求额外 \(\lambda_R/R^2\to0\)，没有推导原临界指数。

[FK 信息全文接入](../input/peer336-fk-information-intake/README.md)采用 Ising 3.3.6 在完整 unforced FK 观察上的 two-square projection、\(2-\delta\) 二阶矩、阶乘矩及 conditional edge entropy。其 \(\operatorname{Var}\rho\le1-\delta\) 是绝对上界，不能替代 \(O(\delta)\) 控制或 NS 原响应终端 law 的信息估计。

同期同 unit 的 SMC/ZA 及此前全部已采用成果保持原位。SMC 的质量、容量门槛和 Binder 下界仍按同一 SQ、原完整源与放大观察窗使用；本批没有重复归属或降低它们的地位。准备期间再次出现第91批并发提交 d9e22797bd21cd536d18bb0bf04b99bca742ecf4；其 RLS/PMF、来源审计、原 FK 接入和回执全部保留。REC 的三处入口插入以该次远端导航的完整字节为基底，进一步全文数学接入另记，本段不据导航给出新证明采用。

## 5. 审查、精确检查与实际发布记录

三份完整独审由两位审查者完成：transport_review 评审 FA 与 AC；new_unit_intake 评审 PR。三稿作者侧贡献分别披露，root 对三稿的采用读不计独审票。原 v1、freeze、全部 source 字节与代码证据见[数据包](../input/record-laws/README.md)、[采用审计](../input/record-laws-source-audit.md)和[总 manifest](../input/record-laws-source-manifest.json)。

AC 的六个精确有限 cube/source fixture 由作者程序验证；非作者完整静态读代码并在独立目录重放一次，完整 JSON 与冻结作者报告逐字相同。它验证有限容量优化和 allocation／partition 算术，没有数值模拟 \(\beta_c\)、没有证明无限极限，也没有测试未证均值比较。FA、PR 采用的数学审查程序执行数为零；其证据为完整解析证明。身份检查不计数学测试。

[CAP 的实际发布回读](../input/continuation-cap-publication-readback.json)保存提交8f7f2fbec4e4449dba2194ac0915bdc8f4578c5e、整树验证和87件完整 immutable readback。本批仅向本 unit 加文件并对三个入口作可逆插入；发布前核对actual main、全树逐叶及目录一致性，使用 expected_sha 与 force=false。REC 自身的实际回执在操作成功后记录，不由本准备报告预先声称。

## 6. 继续推进的具体位置

现在可以在同 H/SQ 上合法改变原 endpoint prior，同时完整保留给定 marks 后的 current experiment。接下来的实质困难是不同 pairing 或 color allocation 之间的原-law比较、真正的平均容量／费用支付，以及固定正四阶幅度。逐记录反例没有封死均值路线，初始密度控制也没有替代 late response 控制。

原固定纯幂、固定非零振幅、全实网格唯一 S′ 极限、全部 Schwartz 混合矩、非高斯 OS 与包含 SCT 的完整 Möbius 协变仍各有未证输入。已完成的有限恒等式、固定源传递、同尺度换权与失败路线审计均按各自证明范围保留。
