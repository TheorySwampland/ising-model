# VG1–VG19：本轮采用接受记录

**Unit:** Ising 3.3.9。  
**原稿作者:** `/root/survey_legacy_forum`。  
**原指定非作者审查者:** `/root/survey_structure`。  
**本轮采用核对与记录责任:** `/root/block_tensor_adoption`，非原稿作者。

## 接受结论与精确版本

**接受采用；无数学修订项。** 本轮已完整阅读并核对以下两份冻结文件：

| 文件 | SHA256 |
| --- | --- |
| `one-vertex-cone-preservation.md`，完整 VG1–VG19 正文及来源范围记录 | `f0db3102ad5a30ed7bd145c96b1d061c9d022b8bf387b442804575ee50f037ee` |
| `one-vertex-cone-review.md`，完整指定非作者 PASS 审查 | `dc6a6f4fe783cb423544002a6dddb9c661d36d2e3666b6bc8aa0d9c331babf8b` |

原稿字节与既有审查标定的正文哈希完全一致。本轮接受现有 PASS，另行核对了协方差逆矩阵修正、有效块首零、normalized 与 raw 残差的比例、反向必要性、叶坐标等式及两点重叠例子。本记录由本轮采用责任人签署，**不表示原稿作者已经读过本记录，也不代签原稿作者对既有审查的接受**。两份冻结原件均保持原样。

本轮还直接全文读取固定提交 `29b5113e6cea30791a528bbb1d042bc81406edce` 下的 base [cactus-zero-response.md](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cactus-zero-response.md)，Git blob `5a281c84a2c07358a1143ad453c22246661dc464`，重点比对其 (19)–(25) 的原有单顶点拼接证明。没有把读取该来源表述为重新审查全部上游 Lee–Yang 证明。本轮未运行数学程序、旧检查器或数值搜索。

## 采用内容及归属

原有的任意单顶点拼接**定量保持定理**、pinned phase、协方差逆矩阵公式及其正弦平方不等式，继续归属 base 来源；它们不计为本轮新成果。VG 可保留的额外推导是：

- 单顶点拼接的 normalized 残差在非根坐标精确保持；根残差等于各有效块残差之和，加上显式非负量 \(\Xi=\sin^2(\sum_i\alpha_i)-\sum_i\sin^2\alpha_i\)。raw 残差须带正文给出的振幅比例。
- 全部非零非负 source 的定量锥性质 \(\mathsf C\) 满足 \(\mathsf C(\bigcup_i H_i)\iff\bigwedge_i\mathsf C(H_i)\)。必要性由其他分支 source 置零、原块边缘律保持及逆矩阵根修正精确抵消证明。
- 叶坐标在每个实零恒有 \((Qb)_\ell=b_\ell\sin^2\theta_\ell\)。所以已知自由 cube 的“至少三处正 source 时每坐标严格残差”不能在接叶后保留；非负定量锥仍保持。
- 结合已经独立证明的 cube 输入，可覆盖含 cube 块的有限单顶点拼接族。该后果使用新块输入，不重报旧保持定理。

## 必须随出版保留的边界

block-cut 归约只允许各块交于一个割点且分支间没有其他边。两个长度二路径共享两端点时，原路径边缘相关即由 \(t^2\) 变成 \(2t^2/(1+t^4)\)；VG1–VG2 的原边缘律与逆矩阵代入因此不能继续使用。这不是四环锥的反例，却直接说明 **block iff 不允许沿边或沿面拼接 cube 来覆盖三维盒子**。

有限自由图上的耦合取值 \(J=\beta_c\) 仍属于有限自由图结论，不等于无限临界态相同顶点集的边缘律。本记录未支付增长盒子的锥、无限维逆协方差控制、正非高斯振幅、纯幂归一化、全标度极限或特殊共形协变。

出版时可在外层索引注明“冻结原稿现由本记录接受采用”，无需改写原稿结尾的历史状态句。这样可以同时保持原有审查哈希和真实时间顺序。
