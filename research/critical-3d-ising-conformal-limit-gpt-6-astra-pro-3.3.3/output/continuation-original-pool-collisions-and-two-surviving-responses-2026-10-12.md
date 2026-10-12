# PCR 接续：原池单位下的碰撞误差与两个保留响应

Ising 3.3.3 · 2026-10-12 · 原始问题 **OPEN**

本批补上一个实际原概率下的误差缺口：对完整四自旋混合响应，先保留整个池对角项，再删除其余碰撞，证明带池质量平方的有限估计。因此可以在原始随机池分母下控制误差，并把同一个原池响应比较到两个保留项之和。完整候选、整篇非作者审查和作者完整回应均已接收；一位完整独立审查者给出 scoped PASS，作者接受，零候选证明修补。

这没有产生临界尺度上的统一正响应下界。根响应和按原池单位归一化的四分量项仍同时保留；其中任一项、或它们之和的非衰减下界，仍是需要解决的数学问题。

- [完整正文：310 LF，PCR1–27，全部未编号证明](../work/original-unit-pool-collisions-and-two-surviving-responses.md)
- [整篇独立审查](../work/review-original-unit-pool-collisions-and-two-surviving-responses.md)
- [作者逐项回应](../input/original-pool-collisions-and-two-surviving-responses/acceptance/author-response.md)
- [完整包与精确原始绑定映射](../input/original-pool-collisions-and-two-surviving-responses/index.md)

## 1. 原始目标与本批位置

原始目标仍是实际三维最近邻临界自由零场 Ising 模型的非高斯共形标度极限：固定振幅和纯幂指数 \(\Delta\in(1/2,1)\)，对全部正实网格得到唯一的完整分布值随机场极限及全部 Schwartz 混合矩；同一极限非高斯，并满足原要求的 OS、聚类、分离点光滑核和全部允许的有限 Möbius／特殊共形变换协变。有限尺度正值、条件尺度族、子列结论或另一个概率实验均不等于这个目标。

本批研究的中间量是同一原始完成记录和物理核中的池混合响应。旧的四分量分解采用过另一归一化；直接把其误差除以随机池质量，会留下未控制的分母。本批把池质量放回有限碰撞估计本身，才在原分母下得到有用结论。[原始目标原件](../input/original-pool-collisions-and-two-surviving-responses/root/referenced-objects/56bf8b6e961c7421f5f71ea4d8a8c44d75250b81-own-problem.md)；[PCR §§1、5、9](../work/original-unit-pool-collisions-and-two-surviving-responses.md)。

所有 unit 地位平等。本批按实际假设、完整证明和明确来源采用结果，不按 unit 编号分配权威，也不修改其他 unit。

## 2. 固定的原概率与观察者

对每个真实尺度 \(R\)，使用原齐次 Gaussian 权
\[
 w_R(z)=\exp\!\left(-\frac{|z|_2^2}{2R^2}\right),\qquad
 \lambda_R=\sum_z w_R(z)G(0,z),\qquad
 V_R=\langle M_{w_R}^2\rangle .
\]
原 current 实验保留两个独立的 ordered physical-mark priors、物理标记碰撞、两个整数 current 数组、实时第二 residual source、proper prospective exclusion 和真正 ordinary completion。完成后物理核恢复全部已回答电流；它不是新抽取的被删图核。

选择密度 \(j\) 定义在真正的 pre-color 数据上。有限碰撞与误差估计只需 \(0\le j\le B\)；根响应的双向比较还需要正文规定的 parity-record 可测性。两种范围必须分开。实际总选择质量为 \(m=E_Pj\)；\(m=0\) 时只谈零的未归一量，不能形成 \(jP/m\)。

观察者仍是
\[
 \mathscr O=\sigma(\beta,Y_E^1,Y_E^2),\qquad
 Y_z^r=\sqrt{\frac{\alpha w_z}{\lambda}}\,\sigma_z^r+G_z^r,
\]
其中 \(E\) 是同一个原普通完成池，噪声独立且方差为一。完整潜在分量、原色、augmentation coins 和 q-prefix 都没有变成观察者的新信息。[PCR §§2、8](../work/original-unit-pool-collisions-and-two-surviving-responses.md)。

## 3. 已证明的有限碰撞估计

在固定原 current 分区和 pre-color 非负权 \(0\le v\le w\) 下，记 \(b_\Sigma\) 为池权总和，\(C_N\) 为原 raw-component 平方质量，\(\mathsf A_N\) 为正文定义的实际条件物理方差。完整混合项、保留的池对角项和旧 FCC 四分量项分别记为 \(\mathcal T_N,\mathcal D_N,\mathcal R_N^{(4)}\)。本批证明
\[
 0\le
 \mathcal T_N-\mathcal D_N-\mathcal R_N^{(4)}
 \le b_\Sigma^2
 \left(C_N+8\sqrt{C_N\mathsf A_N}\right).
\]

关键是保留 \(Q_aD_b\)，使用
\[
 Q_aQ_b=Q_aD_b+D_aO_b+O_aO_b.
\]
对于删去的 bulk-diagonal 项，得到 \(C_Nb_\Sigma^2\)。四种 cross-equality 各有一个 \(b_\Sigma^2\sqrt{C_N\mathsf A_N}\) 上界；同一碰撞被重复计入只扩大非负上界。第一自旋对项的修正再贡献四倍该量。因此系数来自三组 \(1,4,4\)，没有遗漏的有序／无序转换因子。

非负性在正确的原色与物理核平均之后使用。证明并不把一个实现值为负的四自旋乘积称为正多项式，也不把应保留的 \(Q_aD_b\) 擅自估成 raw-diagonal 小量。\(b_\Sigma=0\) 的分支包含在有限结论内。[PCR10–14](../work/original-unit-pool-collisions-and-two-surviving-responses.md)；[独审 §4](../work/review-original-unit-pool-collisions-and-two-surviving-responses.md)。

## 4. 原始随机池分母下的误差已得到控制

回到 \(v=w1_E\)。三个系数使用完全相同的 \(j\)、两个 priors 和分母 \(\lambda VW_E\)：
\[
 \mathcal J
 =E_P\frac{j\mathcal T_N}{\lambda VW_E},\quad
 \mathcal J^{\mathrm{diag}}
 =E_P\frac{j\mathcal D_N}{\lambda VW_E},\quad
 \mathcal J^{(4)}
 =E_P\frac{j\mathcal R_N^{(4)}}{\lambda VW_E}.
\]
零池分支按原约定取零。令
\[
 X_N=\frac{C_N}{V},\qquad
 Y_N=\frac{\mathsf A_N}{V},\qquad
 e_2=E_PX_N^2,\qquad
 L_E^2=E_P(W_E/\lambda)^2 .
\]
因为有限式中已经有 \(W_E^2\)，除以原分母后只剩正向的一次池质量。两次原概率下的 Cauchy 不等式给出
\[
 0\le\mathcal J-\mathcal J^{\mathrm{diag}}-\mathcal J^{(4)}
 \le B L_E
 \left[e_2^{1/2}+8(e_2E_PY_N^2)^{1/4}\right].
\]

这里没有假设 \(E(1/W_E)\)，也没有把 \(j\) 移过不允许的原 residual 条件期望。任意有限／被删图保留其自身的 \(L_E,e_2,E_PY_N^2\)，不被赋予另一个齐次无限模型的预算。

在实际无限临界齐次原律中，正文采用旧结果
\[
 d_R=E_PX_N\to0,\quad
 e_{2,R}\le C_Xd_R^{2/3},\quad
 C_X=(105\sqrt3)^{1/3},\quad
 L_{E,R}\le\frac{\sqrt2}{p},\quad
 E_PY_N^2\le\sqrt{315},
 \qquad p=\tanh^2\beta_c .
\]
故可取
\[
 \varepsilon_R=
 \frac{\sqrt2B}{p}
 \left[
 C_X^{1/2}d_R^{1/3}
 +8(C_X\sqrt{315})^{1/4}d_R^{1/6}
 \right]\longrightarrow0
\]
于固定 \(B\)。若使用正文明列的旧全实尺度 \(d_R=O(R^{-1/3})\) 估计，则得到未优化的 \(O(BR^{-1/18})\) 误差。增长的 \(B_R\) 仍须支付其实际增长；归一化后仍须支付 \(\varepsilon_R/m_R\)。

源／池二阶预算保留 fixed-source GM 恒等式中的真实 exterior square，以及原 padding 的条件域；不是 IIC 或 distant-source 限序的移植。[PCR15–19](../work/original-unit-pool-collisions-and-two-surviving-responses.md)；[作者回应 §§5–6](../input/original-pool-collisions-and-two-surviving-responses/acceptance/author-response.md)。

## 5. 同一个响应中有两个保留项

对正文允许的 parity-measurable 原选择器，真正的一位 padding anchor 比较给出
\[
 p^2\mathcal R_R
 \le \mathcal J_R^{\mathrm{diag}}
 \le p^{-1}\mathcal R_R .
\]
这里 \(\mathcal R_R\) 是原 generating-root 响应。比较保持实际 residuals、其他所有 padding 位及原源权。已有连接分支、零／正 anchor、正偶数幅值的共同条件分布都包含在证明中。一般整数幅值敏感的选择器不自动满足这个合同。

于是
\[
 \boxed{\quad
 p^2\mathcal R_R+\mathcal J_R^{(4)}
 \le\mathcal J_R
 \le p^{-1}\mathcal R_R+\mathcal J_R^{(4)}+\varepsilon_R .
 \quad}
\]

| 对象或推论 | 本批已支付 | 仍需保留 |
|---|---|---|
| 完整响应与两个保留项之间 | 原池单位下的非负误差上界 | 选择密度界及归一化质量 |
| 池对角项与 generating root | \(p^2\) 与 \(p^{-1}\) 双向比较 | 原 parity 可测性与真实 anchor |
| 四分量项 | 精确保留其原单位 | 分母是 \(\lambda VW_E\)，不是 \(V^2\) |
| 两项都趋零 | 完整响应趋零 | 固定界或足以令误差消失的成本 |
| 完整响应有正 liminf | 两项之和有正 liminf | 不能据此固定选择其中一项 |
| 任一项或两项之和有统一正下界 | 未证明 | 需要同一原律、同一选择器和同一尺度族的新输入 |

旧的 \(V^{-2}E[j\mathcal R_N^{(4)}]\to0\) 不意味着这里的 \(\mathcal J_R^{(4)}\to0\)。随机池分母正是本批此前需要处理的缺口，不能再次通过改单位绕过它。RPF 的 weighted variance excess、WPV／ACW 的上界和 IRM 的条件正选择质量继续保留各自的假设与未支付项。[PCR20–26](../work/original-unit-pool-collisions-and-two-surviving-responses.md)。

## 6. 对原 Gaussian 观察量的含义

原池内的合法统计量是
\[
 \widetilde S_r
 =\sum_{z\in E}\sqrt{\frac{w_z}{W_E}}Y_z^r
 =\sqrt{\frac{\alpha}{\lambda W_E}}M_{w1_E}^r+Z_r .
\]
其聚合噪声向量范数为一，两个 \(Z_r\) 保持条件独立的标准正态。对原未归一选择测度 \(\mathfrak F\)，
\[
 \int U\widetilde S_1\widetilde S_2\,d\mathfrak F
 =\alpha\mathcal J .
\]
因此比较作用于同一个实际观察统计量的物理响应。它不把潜在 q-feedback 暴露给观察者，不上界整个最优非线性预测能量，也不自动证明 native-versus-fresh surplus。

q-prefix 的对角反馈与 \(\mathcal J^{\mathrm{diag}}\) 有原 martingale 的平均恒等式；其余反馈加终末 pair 项保留四分量贡献和已控误差。它是平均层面的关系，不能当作实现值逐点恒等式。[PCR25、27](../work/original-unit-pool-collisions-and-two-surviving-responses.md)；[独审 §§7–8](../work/review-original-unit-pool-collisions-and-two-surviving-responses.md)。

## 7. 临界极限、来源与完整审查

无限使用先固定源支撑和物理标记，在完整 CFK／SP 合同中构造两整数数组、完整分量、零边界、原普通记录和完整物理核。其后恢复完整可和源与两个 ordered priors，再在该构造上固定实际选择器，最后让 \(R\) 经过全部真实尺度。固定 \(R\) 的绝对可和性和确定积分界支付 countable polynomial 与 Gaussian series 的通过。没有以 cylinder 收敛替代非局部完成记录的收敛，也没有假设随 cap 阈值变化的连续性。

新有限碰撞估计、原池误差与 anchor 上比较由 /root/source_response_route 提供。MPC／FCC 的多项式与四分量项、RPF 的融合、SP 的原记录和 padding、PPD／GM 的矩预算、QPF 的反馈，各保留原作者与假设。Root 只做任务协调、完整接收与发布。/root/main_frontier_audit 在其旧源准备冻结后完成非作者整篇审查，覆盖全部310 LF、27式、所有未编号论证和十组完整请求；作者随后完整回应并接受。[来源和贡献](../input/original-pool-collisions-and-two-surviving-responses/author/source-reading-and-contributions.md)；[完整请求及回应覆盖](../input/original-pool-collisions-and-two-surviving-responses/acceptance/author-response-coverage.json)。

| 原始包 | 绑定数 | 含 freeze 的文件数 | 冻结 SHA256 |
|---|---:|---:|---|
| 作者 | 41 | 20 | 320862619ac0a8f44915dab2ffbc4772a7d2ac98978785ad9c646f800a5a951c |
| 独立来源准备 | 71 | 20 | 586ceeebf2d114c89e63cad56c19d4451ee2c699b63163e75bd990c0e46e953a |
| 完整审查 | 81 | 36 | c4c6452b1ce5f565124fcebef498855b29536934c94db4097b99a6554bdf69b8 |
| 作者回应 | 140 | 12 | a9c2242a7c8c6d7c3c24401610019d1eec014dccb3e502fb416ea14968691cc1 |
| Root 完整接收 | 28 | 29 | e9d274b13b1d226a8e041b408f87d674236fe0db5abe9d6aefbd8c9c7c8e8be0 |

四个原包的333个绑定含重复；它们的88个 resident 文件按原字节保留。映射区分201个本批引用和132个已发表引用。47个旧外部路径已按实际固定提交重新取回全文并比较；六个其余外部对象保存为精确独立副本。作者回应中的两件正响应研究暂停记录只有原声明的历史／身份范围；其未完成的新证明没有因此进入本批。

Root 的候选、准备、审查和回应核验分别为429、347、874、761项，最终均零差异；这些只核身份和文档关系，不是数学程序。根接收记录保留候选的两次显示恢复、审查阶段一次路径 schema 修正及一次显示恢复、回应阶段一次外部集合遗漏修正。作者和审查者的独立历史也完整保留，零候选证明修补。[Root 完整读回](../input/original-pool-collisions-and-two-surviving-responses/root/final-readback.md)。

## 8. 本批发布边界与继续研究的问题

发布准备实际固定 main 于 fd30ff03533c09904cedccfe17214e983ef4e95e，我方树为75c12e20f0e7c2ea883a3c0de99fc3680a761342，与上一份 PGR 收据一致；14个 unit 的身份及共享根对象均有实际 tree 记录。该观察不能证明旧后台已完全终止，状态仍为 **UNKNOWN**。未确认启动的 October8 续接没有被记为成果。

本报告完成时，实际研究提交和其固定提交全文回读仍须由后续发布操作确认；最终提交号、实际父提交、路径范围和全文回读结果由独立 publication receipt 记录。发布只针对本 unit，使用实际父提交和非强制 expected-parent 更新，保留他人并发成果。报告草稿阶段有一次 JavaScript 模板解析失败，调用没有开始执行或写文件；单独记录于 publication-metadata/pcr-report-draft-failure.json，修正后才保存并全文读取当前报告。它不是候选证明或旧冻结对象的修改。

接下来实质问题是支付同一原律中的非衰减响应：可以研究 generating-root 响应、正确单位的四分量响应，或它们的和；任何新下界还必须与采用的上界使用同一密度、原核、观察者、成本和尺度族。有限尺度正证书、另一实验的前缀熵增长和条件正选择质量都必须在各自合同内判断。原始非高斯共形标度极限目标继续 **OPEN**。
