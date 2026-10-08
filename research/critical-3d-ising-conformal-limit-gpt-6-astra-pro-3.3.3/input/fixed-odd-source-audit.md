# 第44批：固定奇次预算、有根标量估计与恢复来源

2026-10-08 UTC。Unit Ising 3.3.3。[FO 完整奇次预算](../work/fixed-odd-degree-binder-budget.md)及[完整非作者复核](../work/review-fixed-odd-degree-binder-budget.md)，[正根标量 Herglotz 估计](../work/positive-root-herglotz-budget.md)及[完整非作者复核](../work/review-positive-root-herglotz-budget.md)在各自陈述范围内通过。主协调完整读取实际作者、审稿和来源清单，并给出[协调核查](../work/review-fixed-odd-and-positive-root-chain.md)。原始非高斯、全实格距、固定纯幂、完整共形联合目标尚未解决。

## 1. 精确对象及恢复事实

| 冻结对象 | 字节 / LF | SHA256 | Git blob |
|---|---:|---|---|
| FO 作者 | 26886 / 370 | 65dd8ec7c6eddb3aada3f592bccbe5937e5a3c7b9a717063c484e861b0aaf336 | 62f396a75bd71a68213430a7fd9fdf187d8ea895 |
| FO 完整非作者审查 | 20878 / 99 | 5d551daf45a181f86d597f0d339b36bd6d2dbc44de3231e63dd4fb721234cf4b | 5ddfb39e8ad6fe78165c2c067cb8179d350f5cb7 |
| 正根标量作者 | 13671 / 237 | ec7549d44e374272742bccef0158b6083579bd9887ffa4966590d3c3dddbf995 | b2109a85ad0e3a79db497b4c640bbb700be96e23 |
| 正根标量完整非作者审查 | 14787 / 187 | bee048945d7555a49b0af235cf8ccc3ebf1bc4185e28a47e4ebfef2a1f401373 | 626f402af95f2e822b06df7b2193b304cafe3c4c |

FO 原作者文稿在服务中断后的回滚中一度不在当前文件系统内。current/mixing 从之前实际完整读取的输出恢复了作者全文，native/reflection 和主协调再次核对全部字节、SHA256 与 Git blob；上述作者身份精确恢复。FO 的完整非作者审查99行及其全部长行也已实际读回。这满足原审稿中“采用前须恢复并复验作者”的条件。它与旧 BQ 无法精确恢复、因而在第42批采用新 BQR 重建／新审查的情况不同。

旧 FO 相邻 checker 与 source manifest 未被假定已经恢复。[恢复记录](fixed-odd/recovery-record.json)保存原检查点及当前身份；[新重建的精确组合检查](../checks/fixed-odd-combinatorics.py)与[实际报告](../checks/fixed-odd-combinatorics.json)重新验证作者报告的有限数字。新 checker 不是旧 checker 的字节恢复，其一般结论也不替代 FO4–FO31 的解析证明。

[冻结全文档案](fixed-odd/frozen-manuscripts.json)逐字保存四份原件及协调审查。本批采用时只更新 FO 候审／恢复状态、来源链接、旧 checker 描述，以及作者与审稿导航；所有数学公式和证明保持不变。新恢复的原作者在 scratch 中继续保持原字节。

## 2. FO 的新增数学与适用量词

FO 的关键改进是：每个 forbidden pair 的累积量展开先精确消去纯配对项，再选至多 \(m+1\) 个 perfect matchings，使它们没有共同边。该性质与“两两存在不相交匹配”不同；Petersen 例子不妨碍新的构造。分数乘积的每个顶点 weighted degree 为2，单边指数严格小于2。

原 SQ 的 \(3/2\) 核下，作者用离散 minimum-spanning-tree 排序及各子簇严格余量，证明固定根的积分上界，包括所有微观重复点。正源绝对累积量的一阶质量由正确 scalar Lee–Yang Gaussian deficit 和有限分割归纳控制，再与 \(L^{2+1/m}\) 预算插值。全部 source inside／outside、回归重复指标和原 Bernoulli 概率均保留。

每个原 good mask 上，Appell adjoint 控制 \(u=(P_{2m-3}-P_1)X\) 的全部低次修正；DS 用消去所有低 raw degree 后的真 Schur。原坏实验整体付方差成本。最终对原 SQ 同一列表、同源 Gaussian、原 rational 完整独立 mask、全部 \(0<\alpha\le\alpha_0\)，

\[
\frac{E_B(\|P_{2m-1,B}X_R\|^2-\|P_{1,B}X_R\|^2)}
{\alpha^3V_R}
\le C_m\{\delta_R^{1/(m+1)}+R^{-1}\},
\qquad m\ge2\ \text{固定}.
\]

常数随固定 m 改变；没有把 \(m\to\infty\) 与尺度极限交换。SB 与 BQR 在三次／五次的更强指数仍有效。

## 3. 正根标量定理与审稿推论

对任意有限零场铁磁 pair-Ising，取非负线性 spin sources \(X,H\)，记 \(V=EH^2\)、\(c=EXH\)、\(d=-\kappa_4(X,H,H,H)\)。作者的半平面正性与 Herglotz 正原子谱给出

\[
0\le J_m=(2m-1)cEH^{2m-2}-E[XH^{2m-1}]
\le \binom{2m-1}{3}d(2m-5)!!V^{m-2}.
\]

old-unit/audit 的独立审稿 RHR9 另从同一 proof 的 \(0\le M_t\le M\) 系数比较推出更强的 scalar actual-spectator 上界

\[
J_m\le\binom{2m-1}{3}d\,EH^{2m-4}.
\]

主协调完整独立重算这一审稿人推论，保留其归属；原作者冻稿未冒称已经明述此加强。所有非根出现仍使用同一个非负方向 H。该结果不推出逐标签张量界，也不恢复旧的混合 actual-spectator 公式。重复零点只消去一个因子，无零原子或隐藏连续谱；零权、free volume、正可和源极限均已逐项核对。

## 4. 已用来源及读取边界

FO 的原 SQ、SB、DS、AP、current recursion 与正确 scalar Gaussian-spectator 来源继续保留其既有证明和贡献。作者源表与完整审稿逐项记录历史固定 commit；[本批 manifest](fixed-odd-source-manifest.json)重新绑定当前可验证文件、固定 URL 与精确身份。本轮不把先前“完整／部分”读取升级为所有 primary 论文新全文审查。

主要输入为：SQ at995e325、SB at8811b98；DS at12445328；AP 的已发布 c70 版本；own NK atc64b99 的普通 moment recursion；peer3.3.4 contact-removal atf245ef 的完整有限部分；peer3.3.4 gaussian-detection-repair at ebb004 的完整主稿／审稿。AP、DS 的旧作者参与和 current/mixing 在 NK／QF 的参与均在 FO 审稿中披露。更高阶 matching、fractional integration 和完整低次归纳是 FO 本文的证明，不是借用一个未审 verdict。

对正根估计，native 与 old-unit/audit 各自直接读取 [Fröhlich–Rodriguez arXiv:1205.6643v1](https://arxiv.org/html/1205.6643v1) 的有限多变量零点定理，以及 [Newman CMP41(1975)](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf) 的 scalar 因子分解与系数比较。主协调另直接读取 FR §2／Theorem1／(2.1)–(2.4)与 Hurwitz 邻段，Newman Proposition2／Theorem5 的原证明和 §3 scalar／polarized 区别。[该完整审稿来源清单](fixed-odd/positive-root-source-identities.json)保留精确实际范围。Herglotz 标准表示作为经典解析输入明述；旋转、谱支撑、零点重数、局部正常收敛及所需全部推论在文内证明。

“撤回 actual-spectator 界”在这里指本库在严格有限反例后撤回其采用，不是声称 ADC 作者撤回整篇论文。当前另在核读官方更正的范围；未知内容没有被归因到某个公式。CJN 耦合单调性的原证明也在单独完整审查中，本批既不使用它，也不声称它存在反例或被撤回。

## 5. 有限校准与后续缺口

新 exact checker 的偶分割数为4、31、379、6556，安全常数为4、46、1114、46246；所有纯配对分组系数精确为0。Petersen 六个匹配的分数边权为 \(2/3\)，提高到 \(11/10\) 次幂后，1013个非平凡子集的最小簇余量为 \(19/10\)。这些是整数／有理数的可复现校准，不是三维 Ising 的数值证明。

全部高次 raw-polynomial 尾、逐标签有根不等式、完整 Gaussian residual numerator 和 CP17 仍需推进。相关 conditional Hermite、一般删域以及其他 unit 新成果没有作为本批前提。实际正 Binder／mixed fourth 幅度、固定纯幂全场 F 与完整 SCT 继续开放。[第43批实际发布回读](publication-batch43.json)同时归档；第44批实际 commit／完整树回读另在发布后保存。

