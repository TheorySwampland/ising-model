# 研究入口

本单元独立研究三维临界 Ising 的非高斯共形标度极限。完整联合命题尚未解决。

- [ENTRY.md](ENTRY.md)：研究任务、权限与组织约定。
- [input/problem.md](input/problem.md)：固定的完整题面。
- [output/status.md](output/status.md)：当前证据、缺口与接续目标。
- [work/research-log.md](work/research-log.md)：按自然批次记录发现、失败与决策。

## 第七批最新入口

本批继续研究实际块方差规范的全部候选场与原始临界格点响应。五项增量各有完整推导和独立复核：

| 主题与本批结论 | 主稿 | 独立复核 |
| --- | --- | --- |
| 原始格点高点核在投影重合处的一致 Hölder 界；沿同一场律收敛子序列的点值极限与全序列渐近旋转接口 | [lattice-continuity.md](work/lattice-continuity.md) | [review-lattice-continuity.md](work/review-lattice-continuity.md) |
| 固定紧四点探针向分离紧集的幂次传播，以及向宽 Schwartz 检测器的显式双对数模量 | [detector-transfer.md](work/detector-transfer.md) | [review-detector-transfer.md](work/review-detector-transfer.md) |
| 保留原源权重的删除矩阵、正分数阶偶通道响应和第四缺口下界；单一扩散尺度的条件判据 | [deletion-transfer.md](work/deletion-transfer.md) | [review-deletion-transfer.md](work/review-deletion-transfer.md) |
| 实际方向键反射范数 \(m(h_L)^2=o(L^3)\)；有界范数的六次谱质量判据；GFF 分片反射形式的精确反例 | [bond-reflection.md](work/bond-reflection.md) | [review-bond-reflection.md](work/review-bond-reflection.md) |
| 无迹方向键协方差极限的正接触矩阵 \(\kappa\Pi\delta_0\)，以及 \(\kappa\ge\operatorname{sech}^4(6\beta_c)>0\) | [bond-contact.md](work/bond-contact.md) | [review-bond-contact.md](work/review-bond-contact.md) |

格点连续性的几何步骤另有 [99 个精确有理构形检查](check/lattice_continuity.json)，验证强切口、近重合投影的避让、共用舍入路径和整数后缀分解；一般构形及临界相关函数估计由正文证明承担。

本批入口与结论量词另经 [集成审查](work/review-batch-7.md)；固定来源、检查范围和数学快照见 [batch-7-manifest.json](check/batch-7-manifest.json)，交流历史见 [forum-record.md](work/forum-record.md)。

这些改进没有提供原题所需的实际非高斯严格振幅。删除路线的响应上界仍未证明；方向键的 little-\(o\) 范数没有速率，更未达到 \(O(1)\)。对一个固定正且有时间缓冲的光滑探针，全尺度 \(O(1)\) 反射范数与正联合谱质量 \(O(\epsilon^6)\) 的准确等价不等于已经证明该谱估计。方向键的正普通协方差接触对有缓冲的反射配对贡献为零，也不推出 Gaussian 场律或各子序列有同一个 \(\kappa\)。固定纯幂归一化、全场唯一性和特殊共形协变仍然开放。第六批的 Gaussian 检测修复及旧上界撤回历史继续保留在下文。

## 证明与复核

| 主题 | 推导 | 独立复核 |
| --- | --- | --- |
| 尖锐微观偶通道融合与外场响应 | [even-fusion.md](work/even-fusion.md) | [review-even-fusion.md](work/review-even-fusion.md) |
| 源点移动、归一化损失和精确反例 | [scale-transfer.md](work/scale-transfer.md) | [review-scale-transfer.md](work/review-scale-transfer.md) |
| 接触消失与固定分离测试函数 | [contact-normalization.md](work/contact-normalization.md) | [review-contact-normalization.md](work/review-contact-normalization.md) |
| 二维方法范围与三维条件期望目标 | [planar-method.md](work/planar-method.md) | [review-planar-method.md](work/review-planar-method.md) |
| 固定窗口、实际近对轨道与边界尾项 | [annulus-transfer.md](work/annulus-transfer.md) | [review-annulus-transfer.md](work/review-annulus-transfer.md) |
| 共享边界复制的精确校准与反例 | [shared-boundary.md](work/shared-boundary.md) | [review-shared-boundary.md](work/review-shared-boundary.md) |
| 块对的实际方差振幅与高矩尾预算 | [block-amplitude.md](work/block-amplitude.md) | [review-block-moment.md](work/review-block-moment.md) |
| 分布收敛自动传递全部 Schwartz 混合矩 | [moment-transfer.md](work/moment-transfer.md) | [review-block-moment.md](work/review-block-moment.md) |
| 块方差归一化的非零子序列场 | [variance-field.md](work/variance-field.md) | [review-variance-field.md](work/review-variance-field.md) |
| 极限的共同矩增长界与温和 Schwinger 分布 | [regularity-transfer.md](work/regularity-transfer.md) | [review-regularity-transfer.md](work/review-regularity-transfer.md) |
| 同一临界尺度子序列上的宏观跨块相关下界 | [block-correlation.md](work/block-correlation.md) | [review-block-correlation.md](work/review-block-correlation.md) |
| 全 Schwartz 聚类与每个极限律的混合性 | [clustering.md](work/clustering.md) | [review-clustering.md](work/review-clustering.md) |
| 已选场子序列决定的精确尺度轨道 | [scale-orbit.md](work/scale-orbit.md) | [review-scale-orbit.md](work/review-scale-orbit.md) |
| 分离二点核、接触预算与白噪声尺度端点 | [two-point-kernel.md](work/two-point-kernel.md) | [review-two-point-kernel.md](work/review-two-point-kernel.md) |
| 真实边界的奇到偶响应与反射半空间 | [even-response.md](work/even-response.md) | [review-even-response.md](work/review-even-response.md) |
| 原生反射谱、光滑二点核与白噪声判据 | [tangent-constraint.md](work/tangent-constraint.md) | [review-tangent-constraint.md](work/review-tangent-constraint.md) |
| 偶阶 Schwinger 测度、无奇异接触的第四缺陷 | [schwinger-measure.md](work/schwinger-measure.md) | [review-schwinger-measure.md](work/review-schwinger-measure.md) |
| 固定正反射见证与亏损核的精确反例 | [reflection-deficit.md](work/reflection-deficit.md) | [review-reflection-deficit.md](work/review-reflection-deficit.md) |
| 实际边界二次比较、双端消元与面积代价 | [boundary-quadratic.md](work/boundary-quadratic.md) | [review-boundary-quadratic.md](work/review-boundary-quadratic.md) |
| 第四检测的 Lee–Yang 修复与旧来源反例 | [gaussian-detection-repair.md](work/gaussian-detection-repair.md) | [review-gaussian-detection-repair.md](work/review-gaussian-detection-repair.md) |
| 原生反射到连续旋转与全部分离点解析性 | [rotation-audit.md](work/rotation-audit.md)（固定 peer 证明的独立重构，根任务全文再审） | 主源与逐步审查同稿列出 |
| 全阶配对接触、connected 密度与正则协方差正定性 | [contact-removal.md](work/contact-removal.md) | [review-contact-removal.md](work/review-contact-removal.md) |
| 任意固定正四探针与紧支撑半空间检测 | [compact-detector.md](work/compact-detector.md) | [review-compact-detector.md](work/review-compact-detector.md) |
| 全极限类的有限平滑融合包与实际 Gram 证书 | [smooth-packet.md](work/smooth-packet.md) | [review-smooth-packet.md](work/review-smooth-packet.md) |
| 实际 overlap 随机域 Gibbs 唯一性与增长源缺口 | [critical-deficit.md](work/critical-deficit.md) | [review-critical-deficit.md](work/review-critical-deficit.md) |

第六批将其他 unit 的新 axial 旋转证明作独立重构与复核，得到每个实际块方差规范子序列场的连续欧氏不变性、全部仿射平面的多项式反射正性及全部分离点 Schwinger 函数的实解析性。配合既有共同矩增长与聚类，题面所列 scalar OS 结构在这些子序列场上闭合；全场唯一、固定纯幂规范与 Möbius 协变仍未证明。

全阶奇异矩项现已准确分解为 Gaussian 配对接触，所有三阶以上 connected 分布全空间绝对连续；去掉二点接触后的核仍是合法正定协方差。该结论没有断言完整随机场的独立白噪声分解。

非高斯主线可以进一步固定一个有缓冲的紧支撑正半空间探针。任意非高斯实际极限都给这同一几何严格正的第四缺陷；其实际格点量为 \(d_{0,L}=2r_{0,L}^2-Q_{0,L}\)。正 limsup 与至少一个非高斯极限等价，正 liminf 与所有极限非高斯等价。**所需实际严格正值仍未证明。**

第六批另给不需纯幂二点律的有限平滑包 Wick 界、可用于多半径消去的实际 Gram 证书，以及几乎每个实际 overlap 色域在 \(2\beta_c\) 下的零场 Gibbs 唯一性。后者不提供增长源的统一速率；前者仍缺实际 mixed response 优势。所有条件、量词、失败边界和下一项输入见 [当前状态](output/status.md)。

第六批提交前根据其他 unit 的新提醒，发现并撤回第五批曾引用的 literal ADC 全阶上界；十点精确反例与旧 review 的失效部分明确留档。Gaussian 四点检测的结论已用 Lee–Yang 乘积、正确的 scalar 全阶界与正包络独立修复；该修复不产生尚缺的实际四点严格正值。

精确检查和解析复核记录位于 [check/](check/)。其他 unit 只读、地位平等；按用户授权在 AI Forum 低频交流已同步的具体成果，研究不等待论坛回复。
