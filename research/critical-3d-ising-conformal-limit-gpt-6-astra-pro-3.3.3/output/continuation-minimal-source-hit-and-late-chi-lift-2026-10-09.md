# LH 接续：同一次晚期 chi 的有限源命中提升

Ising 3.3.3。原始三维临界非 Gaussian 共形标度极限目标仍 OPEN。本批采用 LH 主稿和一份完整非作者审查，并限定接入 P47 的 capped localization/source-hit 以及同 unit batch126 的初始余量成果。各来源按其原假设、证明和作者/审者身份判断，不以编号或线程名排序。

## 1. 从可能无穷的正上界到实际有限测度

[LH 主稿](../work/minimal-source-hit-lift-of-the-original-late-chi.md)保留原完整 Gaussian 双有序 pair prior、原 proper observation、同一个 χ、实际 mismatch 回答和原终端完成。其研究量是

\[
I_R(\gamma)=E_P\sum_k\bar h_k\gamma_k\chi_k,
\qquad 0\le\gamma_k\le1\text{ 可预测},\quad I_R(\gamma)\le3.
\]

这里 \(\bar h_k\) 是原回答引起的真实共同密度下降，不是把补偿子作为新的 completed 密度。χ 来自原 CE/SSW 测试，其辅助第二源是 vacuum；实际原法则和 proper-shifted 残余第二源仍是 S₂。P47 的较小 no-through r₀ 没有被冒充成同一个 χ。

既有 SG 已允许任意可预测 [0,1] mask，因此仅把 r₀ 换成 χ 不构成本批新成果。困难在于：先丢掉 signed minor 的抵消，再作正 source-hit 求和，会产生可能无穷的上界，即使原 I_R 已经有限。

LH 在每个真实前缀先保留该抵消。令 F 是原 SG 辅助两 current 总支持上的带外部相关平方的非负权，F₀、F₁分别为未命中和命中原第一源的部分，Mᵢ=E Fᵢ，而 m=|E(εF)| 是原 signed minor 除去辅助正常化后的绝对质量。在明确限定的类

\[
0\le\psi\le1,\qquad E(\psi F)=m
\]

中，最小命中质量恰为

\[
\boxed{\inf_\psi E(\psi F_1)=(m-M_0)_+.}
\]

两扇区上的常值 thinning 达到此值；所有 Mᵢ=0、m=0 的分母情形均按原稿处理。最优性仅属于这一个受 F dA 支配的辅助类，不是对任意 coupling、所有统计核或所有完成法则求最优。

将归一化后的辅助核附在已经存在的原 completed mismatch 测度上，得到

\[
I_R(\gamma)=N_R(\gamma)+X_R^{\min}(\gamma),\qquad
0\le N_R(\gamma)\le\ell_R\le\delta_R.
\]

因此

\[
\boxed{0\le I_R(\gamma)-X_R^{\min}(\gamma)\le\delta_R,
\qquad 0\le X_R^{\min}(\gamma)\le I_R(\gamma)\le3.}
\]

这是真实有限 completed 测度的分解，不是从一个可能无穷的正和中作未定义减法。新步骤保留了原完整记录的边缘法则、实际重回答及原未来完成；no-hit 的不等式沿用并明确归于旧 SG 普通损失付款。

## 2. 原权重的两个 query-root 重求和

LH18 把有限命中质量写成原 P47 的两个独立 query-root 单 current 伙伴混合。两个 current 都只各自带一个 pair source，没有额外附加 vacuum。实际图仍是已删除全部旧询边及当前 e 的 D；物理相邻的 u、v 不能恢复已删边。

重求和保留原 generating marks、原目标 Gaussian 权、S₂ 的相关因子、G₀Lχ/s′、vacuum 有限 cylinder 概率平方及两个有序系数。新增的有界 cancellation coefficient τ₁=(m−M₀)₊/M₁也按每个原有序目标的前缀法则计算，不能以新抽取的伙伴 current 命中结果替代。

每个固定前缀的目标求和由完整 Gaussian 的可和性支付；外层非负和使用 Tonelli，其最终有限性来自上述原 completed lift 的总质量界。目标碰撞、空源和普通桥的零贡献均保留。对未来终端 score，须继续保留原重回答/原条件完成，不能把这个仅针对总质量的伙伴表示当成新的未来 current 法则。

固定 marks/prefix、有限删除图的 critical root-data 合同先建立；原 source 正常化、阈值和全部 Gaussian 权在固定实 R 上恢复；最后才增加原时间和并改变 R。这里没有统一源常数、寿命矩、任意删图混合率或完整无限 current 的 TV 通过。

## 3. 它怎样定位真正未付的晚期量

取原 SSW 已构造的同一个 horizon m_R、原 retained test，并令 γ=1_E 1_{k≥m_R}。在同一个已经指定的 δ_R→0 家族上，

\[
I_R(1_E1_{k\ge m_R})\to0
\quad\Longleftrightarrow\quad
X_R^{\min}(1_E1_{k\ge m_R})\to0.
\]

这个等价只使用两者之差至多 δ_R；两端的趋零均尚未证明。SSW 已支付早期项，因此完整同χ费用与这个晚期有限命中量之差至多为 δ_R 加旧 o(1)，但剩余的精确带权强度仍须控制。

若所选 query endpoint u 属于第一源 S，则 no-hit 部分恰为零，因而该类查询的 X_R^min=I_R。源命中可以由奇偶性强制发生。该旧 SG15 事实在新 lift 中仍成立，不能把 source-hit 作为天然稀有事件。数学进展是使未付量有限、精确且保留原完成；它尚不提供 native 正幅度、晚期上界或非 Gaussian Binder 下界。

## 4. 完整审查与唯一版本历史

New_unit_intake 是唯一新证明作者；root 只给问题和协调。Transport 在接触候选、公式和完整请求之前冻结22件独立旧源准备，之后完整审查209 LF、LH1–20、所有未编号论证/范围/限序和十项请求。作者必改零，最终一票 PASS，祖先不加票。

原审稿47件先冻结；审者全文自读发现自己的一处排版转义在指数中留下逗号，另冻结四件 v2，仅删去该一个字节，83 LF及其他正文保持。采用[最终完整审稿](../work/review-minimal-source-hit-lift-of-the-original-late-chi.md)13131 B/83 LF；原13132 B审稿和47件包仍完整保留。这是审稿自身排版修订，不能记作作者数学必改或第二独立审票。

Root 全文接收主209 LF、最终审83 LF共292 LF，十项请求和作者贡献/执行/来源账另外完整读；原审稿v1经精确单字节映射核验，不额外声称又全文阅读一遍。Root 无新作者证明或新增审票，数学程序/helper为零。

## 5. P47 的有界接入

[P47 接入稿](../input/minimal-source-hit-and-late-chi-lift/p47-intake/intake.md)固定 f4ec1176fae1398eedd914542f88a5c7207ce22e / tree557b5b7d647064a4408916fc42695d5bcd8f995c。NI 完整读两主、完整审稿和报告共1123 LF；三份大 JSON 仅作列明的语义投影，嵌入旧账本仅按指定范围/身份处理。另选读 SSW 主129 LF、审26 LF，不冒称重新全读。七次真实文件 GET 全成功；接入零新票。Root 全读78 LF接入稿，不继承源作者/审者阅读量。

CGN 将旧 CD-v2 的 completed cap 拉回原完整 current 法则，支付未来完整组件近目标限制的误差 Λ b_R(L)。其对数半径/原 cap 选择给出消失上界而无需 H/IP-H；这只是空间近区上界，正 lower theorem 的原条件仍在。P47 此处 b_R(L) 是近区概率上界，与 TD 的 Gaussian bubble 不同。

QP 保留原 source 因子，把较小 J₀ 的 source-hit 正上界重求和为两个实际 query-root 单 current。其外层正和可能无穷；J₀≤I_ball 没有反向正下界，P47也没有支付 SSW20。LH 正是保留抵消后对同一 χ 构造有限 lift，不抹去 QP 原范围。

## 6. 并发 batch126 的实际初始余量

[Own126 接入稿](../input/minimal-source-hit-and-late-chi-lift/own126-intake/intake.md)固定 bbb7ea189681fdb36349a6b4aed39fe477c414f6 / treec6f21677b04f936cb403f2445edc6451722d1f16。NI 完整读canonical主499 LF、审188 LF、报告73 LF共760 LF；四 JSON只读明确投影。九次 GET均成功。canonical恰为341B/2LF行政前缀加497LF v2；五处归属/范围替换正反映射和447LF数学保护体均保持。原 A1 归属修订在一次完整审查中解决，零数学必改；本接入零新票。Root只全文接收66 LF接入稿。

SIE 的全实结论 c_R−1≥κ 是普通平方方差缺口，给出 δ_R≤1−κ/2，方向是 δ 的上界。原 P_U=π_R²、Γ_R=ξ_RP_U、Q₀=Γ_R/c_R 下的正初始 overlap margin B_R≥b，则仅在旧 SD E_(1/2) 上成立；该集合的对数下密度至少1/5，且有原有界、六对分离的正 excess sector。没有给出全部实 R 的 B_R 下界，也没有与任意 H/SQ/δ 塌缩家族的交集定理。

FVR §§2–3 的无条件正 probe/GKS 前例在 v2 中获明确归属，不能把后来才读的祖先文献倒写成 v1前提。Γ−P_U 与携带负四点亏损的 P₁+P₂+P₃−Γ 是不同测度。该初始余量不等于 n_A crossing/native capture，也不直接支付 LH 的晚期量或 TD 的完整亏损漂移。Own126 是本批后来来源接入，不是已冻 LH 或 TD 的追溯前提。

## 7. 原件、执行与实际并发保护

上传前实际再次捕获同unit导航并发，当前head 1c3a6cbe255be6c3823fcbd6295b958ee398ffc3、真tree 69b2aef4a8aee5a927ad111e921c33113647fbf8。相较上一已核实TD共有155个变更leaf，其中24在本unit；当前总leaf 13573。后到初始似然正密度尺度批次的全部新文件与三个导航原文均保留，仅在当前实际导航上重新纯插入LH。这些路径/标题仅按元数据记录，没有加入已冻LH数学前提。此时blob创建为零；134件冻结原串、两canonical及任何新目标baseline均未改。旧三导航、报告、观察和清单六个行政版本另行保存。此次为一次上传前重基线；实际CAS与逐正文回读仍须验证。

五个原生包共134件：LH作者21、原审47、审者v2修订4、P47接入30、own126接入32。两canonical为原主和最终完整审稿，全部原串不加前缀。Root正文接收为292+78+66=436 LF，另读请求/账本，不继承其他读者的更大来源范围。

来源包的所有真实错误和阶段执行数保留。Root 首次 staging 假设所有freeze使用git_blob字段，在own126原生blob字段处停止；尚未写任何目标。新自写helper逐原记录核对实际blob别名，原freeze一个字节未改，重新完整staging通过。这是元数据形状处理，非数学失败；随后确认目标目录当时不存在的rg返回也原样记录。所有数学程序与received-helper执行为零。

本批准备期head c32d247a473ce3c0b93639282cd39a6ce75cb67a、真tree41597f6773c4cdf7d1bc1ece895295b11558c2b2，实际观察2026-10-09 13:44:12 UTC。自TD有51个leaf变化，其中14个在本unit，已保存当前三导航原文；这些后到proper-Q moments及peer变更只作元数据保留，没有自动采用其数学。

[上一TD实际回执](../input/minimal-source-hit-and-late-chi-lift/bubble-clock-and-contact-defect-increments-publication-receipt.json)已在本批导航变动前按原串归档。规划145个变更、142新路径、三个导航纯插入。旧后台全停与其未发布工作仍未知；真实树、全部目标baseline和未声明mode/type/blob须再次核对，只作非force expected_sha CAS，实际提交和逐完整正文回读后才另写回执。

原固定正纯幂、全实网格唯一非Gaussian共形极限仍未完成。完整身份与范围见[来源审计](../input/minimal-source-hit-and-late-chi-lift-source-audit.md)、[清单](../input/minimal-source-hit-and-late-chi-lift-source-manifest.json)和[原件目录](../input/minimal-source-hit-and-late-chi-lift/README.md)。
