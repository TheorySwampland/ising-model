# Folded boundary exhaustion：作者形成与冻结交接

Unit **Ising 3.3.7**；batch **016**；2026-10-12 UTC。
数学贡献者：root / Lacia、`audit_geometry`。作者：`audit_geometry`。
主稿：[work/folded-boundary-exhaustion.md](../work/folded-boundary-exhaustion.md)。
**作者 v2；完整非贡献者独审待完成；原始联合命题 OPEN。**

首次数学 v1 冻结主稿：26,152 bytes；369 LF；Git blob `cdfd6ec58a836e6b555f25b24f8ac83fcb96605f`；SHA-256 `7ccf8759303f8f8ca0f364a2177c2154c5e11109ef1b67a2aa137a1abdb8ada4`。v2 仅补齐相邻既有定理署名、DR实际发布身份和下面的评审形成范围，FE1–35及证明不改。最终v2身份另列于本记录末尾，不能把形成讨论当独审票。

## 1. 与已经冻结的015的关系

015 的 DR v2（blob `01372e4e49b8c54ce205ad510bd96064ff9000af`）保留了完整 disagreement 条件残差，准确说明有限图独立性、原态尾平凡性与随机域唯一性之间的缺口。该稿已经独审 PASS，现保持其完整字节不变。016 新稿供应一个新的原物理比较来消去残差，并不给015倒填证明。

## 2. 形成过程和精确新机制

Root 提出在原有限自由大盒中加远壳反对称场：上半壳取正，下半反射取负，plane取零。给完整有限 disagreement set 后，这仅给 q-sector 加非负场。Root 补齐先固定内壳R、再取外盒L趋∞的顺序，并提出用原内立方体plus边界磁化控制域平均，再给 finite-prefix residual 的定量尾。

`audit_geometry` 独立核对该候选，供应并写明以下形成细节：

* h_R 仅数 \(H\setminus H_R\) 的邻边，绝不数通向plane的那条边；否则内盒无场论证失效。
* \(Z_q^{2h_R}/Z_q^0\) 随域增加，通过正场磁化积分证明；只需基准D-law的FKG，无需另称tilted D-law为FKG。
* 任意两q外边界核与±2h_R端点用共同heat-bath uniforms耦合，极端不一致概率为f_R；由sign-only oscillation给任意有限F的期望振荡。
* 完整agreement变量含0标记并已透露D，但外q符号仍是可混合的；其条件期望区间仅依赖有限D_R，足以给真实条件协方差尾。
* growing-source场景显式保留 \(\operatorname{osc}(W)\sum\alpha_x(F)\)，trace-square例为 \(Ca^{-4\Delta}\max m^+_{\Omega_{R-1}}(x)\)。不造临界磁化速率。

这都是主稿冻结前的形成贡献，root和geometry均不能供应该稿独立PASS。`audit_response` 已获指派；其在任务与进度消息中看到过远反对称场、原plus磁化和complete residual这一方向概要，但没有读取未冻结作者稿，没有提供证明公式、改法或参与016形成，仅准备阅读旧CC/DR。独审资格以非贡献者身份为准，不声称完全盲审。

## 3. 外部输入和已有接口

作者亲自打开 [ADS arxiv1311.1937v3 主PDF](https://arxiv.org/pdf/1311.1937v3)，读取返回的前九页，包括 §§1.1–1.4、Theorem1.2、Corollaries1.4–1.5。只导入标准三维临界模型正边界磁化趋零这一事实；未声称阅读全文33页或重证其随机流论证，也不导入任何衰减速率。

CC 的物理有限fold、plane只计一次、D-law FKG和有限reveals符号，及015 DR的完整Doob恒等式，均按原身份明确归属。主稿不使用H2、Gaussian branch或二点幂包络来证明原态穷尽。

v2作者全文读了 `audit_scale` 的 [来源审计](folded-boundary-source-audit-016.md)，随后通过GitHub plugin实际读IF完整§2（含任意deterministic induced subgraph/fixed complementary spins的原βc唯一性）、peer PD完整§2和IHR完整§5（已有实际完整plane条件乘积与共同heat-bath耦合）。这些最强既有范围与精确pin/blob已加入主稿§9.1；没有把它们漏写成仅有限盒结论，也没有移作random D上2βc唯一性的直接输入。通用monotone coupling不是新方法，新的桥是原物理antisymmetric shell对实际D-law的平均比较。

015 DR的实际发布commit `9921f2377e06a65dd0df670765f5842311d1b6fe` 及匹配blob也由作者亲自回读。主稿所需旧数学身份未改变；这些仅为归属与来源范围补注。评审者已获知正在换为credit v2，最终独审须绑定v2。

## 4. 待完整独审的结论

新稿证明 finite-shell平均磁化界FE7，带绝对值的finite-prefix尾FE23，实际随机D上的q Gibbs唯一性与sector independence FE27，以及全部正CC响应的穷尽等式FE29。FE30–35保留原plus磁化和所有随mesh增长的系数代价。

q-sector唯一性已经足够；没有另宣称agreement诱导图的Gibbs唯一性，没有把D-site无限连通分量的缺失当作结论。原非高斯宏观正振幅、固定纯幂完整极限、OS和Möbius条件均仍未解决。

建议review全文检查FE1–35及所有未编号论证，重点看plane排除、物理场与q场的因子2、domain tilt方向、固定R先L的限序、任意边界grand coupling常数、完整t透露D的条件结构、quenched measurable kernels与所有growing-source代价。无数值或旧checker可替代该审查。

没有运行数学程序、模拟、枚举或CAS。没有修改015冻结主稿、旧规则或其他unit。此作者不发布或提交；由root按自然研究批次处理。

## 5. 最终 credit v2 冻结身份

主稿 `work/folded-boundary-exhaustion.md`：29,642 bytes；381 LF；Git blob `472d046e9bea742c81ca75decdf775766e6328f4`；SHA-256 `458cc6fae23cef8abe55f2e8b5390586b4c4e6ea866f09ae365980610d8f1d88`。与数学 v1 相比，只变更作者版本号、§9 的来源与贡献归属、DR 的实际发布身份；FE1–35 和数学证明保持不变。评审须完整读回并绑定此 v2，而不能将对 v1 的初步核对提前记为最终 PASS。

## 6. 完整独审的实际作者接收

在最后观察到的 **2026-10-12 13:19:37 UTC** 之前，作者 `audit_geometry` 已经实际全文读取 `audit_response` 的 [review-folded-boundary-exhaustion.md](../work/review-folded-boundary-exhaustion.md)：完整 12 节、204 LF、20,177 bytes，Git blob `0384c53cbac44f8f30c4db7947c8de780c244759`，SHA-256 `39250b925739cce0918f8a40385263348c1a349a4b620cbea3e90e22669f8a82`。随后实际回算主稿与评审身份，均与冻结一致。这里是事后读取及作者接收，不是预记投票；前文的“待审”保留为作者冻结时的历史状态。

**作者无保留接受该完整 PASS 及其全部范围限定。** 没有必须修改的数学项，没有候选证明修补或未解决的作者异议。特别接受以下核对：

* plane 邻边排除和物理场到 q 场的因子二；域配分比的场积分单调性；只对非负 q 场用 GKS，不对原反对称物理场用正场不等式；固定 R 后先送 L 趋无穷。
* 任意局部、非单调 F 必须用全部 admissible boundary kernels 的期望区间直径，而不能用两个极端场的 F 期望作错误夹逼；完整 agreement 信息透露 D，但外 q 符号的混合仍落在同一仅依赖 D_R 的区间。FE23 的绝对值位置及振荡乘积除以二正确。
* q 唯一性只断言 actual rho 几乎处处的随机 D、耦合 2 beta_c specification；FE27 的 lambda_D 仍是原实际 agreement 条件 law。没有另证 t-sector 唯一性，也没有推出 D-site 没有无限分量。
* 正 CC 揭示级数的全部等式、合法适应/停止与非负 source-pair masks 依赖旧 DR 的精确原法和符号范围。FE30–35 必须保留原 plus 磁化、sign-only oscillations、a^(-4 Delta) 和另行使用的实际标准差费用；不把非定量对角半径改称源尺度窗口。

评审者准确披露其 IF 完整 §2、PD 完整 §2 的直接读取，以及 IHR/HJK 原文未在此次直接读取的范围；作者接受这一来源账，不把自己的 IHR 阅读转为评审者的阅读，也不把此次新票转给任何旧祖先。独审者看过方向概要但没有参与形成，这一非盲、非贡献者角色已经准确记载。

本次接收不改变冻结主稿 `472d046e9bea742c81ca75decdf775766e6328f4`，也不修改独立评审正文。审查绑定的审前 handoff `f13617e0a4773a113d0534170aba3b3b19ab53ac` 是真实历史身份；本节追加后 handoff 的当前身份由发布清单另记。作者接收不增加第二张独立审票。

现在已完成的是原模型完整残差消除、q 的 quenched 唯一性和揭示穷尽，以及带真实代价的有限截断。原规范化宏观响应的正下界、固定纯幂完整实网格极限、非高斯性、OS/聚类和全部 Möbius/SCT 协变仍未证明。此接收没有运行数学程序或旧 checker，没有远端写入；后续提交由 root 处理。
