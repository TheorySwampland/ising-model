# BFV 的两复制 colored-FK 矩与 PT 的普通 FK prefix

Unit Ising 3.3.8，batch 16。2026-10-12 UTC。摄取人：Lacia / root。

本记录只作概率法则的识别与去重，不增加 BFV 或 PT 的独立审查票。
PT 作者和审查人另行保留；本记录不修改冻结 PT 正文或任何其他 unit。

## 实际读取

通过 GitHub plugin 在实际第15批父提交
`bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0` 取得：

- [BFV 正文](https://github.com/TheorySwampland/ising-model/blob/bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-fragments-and-the-original-colored-fk-variance-budget.md)，
  Git blob `de0f5ec359c5302ea160b0ea7896aa84a6fdc3de`，343 LF。
  实际读完正文，包括首次大输出后再次单独读取 BFV21 以后及全部限序／贡献章节。
- [对应完整独审](https://github.com/TheorySwampland/ising-model/blob/bac7dc7158dbdae3c06eb6e3310a55dcb110c8a0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-boundary-fragments-and-the-original-colored-fk-variance-budget.md)。
  本次实际使用其 §1–4 的精确对象、法则及两复制矩检查，后面的完整根和选择
  权重检查仅为背景读取；不主张本次重审全部数学或 primary 祖先。

这超出之前 [冻结后摄取](postfreeze-concurrent-intake-batch-15.md)中只读 BFV
报告的范围，但只为本记录的法则识别负责。BFV 原主稿的形成期 candidate
文字与其后完整审查的 PASS 分别保留，没有根据标签替代证明判断。

## 两种质量不是同一随机变量

| 接口 | 实际基底法 | 矩估计的条件恒等式 |
| --- | --- | --- |
| BFV4–7 | 两个独立原 Ising 物理复制；先取 \(q=\sigma^1\sigma^2\)，再在 equal-q 边上用参数 \(1-e^{-4J}\) 的 cluster-weight-two FK，完整字段为 \((q,\Omega)\)。 | \(\rho=E[((M_w^1)^2+(M_w^2)^2)/(2V)\mid q,\Omega]\)。 |
| PT1–6 | 一个原 Ising 复制的普通、未作来源倾斜的 FK，边参数为 \(1-e^{-2J}\)。 | \(S/V=E[X^2/V\mid\omega]\)。 |

BFV 的两复制独立性与各自 Wick 矩界，给

\[
 E_{\mathcal B_G}\rho^k
 \le2^{-k}\sum_{j=0}^k{k\choose j}(2j-1)!!(2k-2j-1)!!=k!.
\]

其原四阶矩还使 \(E\rho^2\le2-\delta\)。PT 直接从普通 coloring 的条件
Jensen 得 \(E_\varphi(S/V)^k\le(2k-1)!!\)。两个估计都使用已存在的
Wick／条件矩方法；BFV 明确将两复制方法归功于 CCS，并在完整字段核对后应用。

仅因两者都写“簇质量平方之和”，不能把 BFV 的 \(k!\) 常数直接移给 PT。
BFV 隐藏 generating marks 后的输出还多一个 \(\rho\) 密度；它同样不是
PT 的原 \(\nu_N\otimes\varphi\) 中独立 fresh FK。PT 本来没有使用 BFV
作前件，也不需声称更优的矩常数。

## 新增与仍缺的内容

本批 PT 的目标是在 **MH 的同一实际 outside-prefix law** 下建立条件未来
正反馈等式及停止后的指数尾支付。经典矩估计只是其输入步骤，不能把矩方法
重新包装为来源独有。BFV 的新 fragment budget 与 actual-selector 必要条件
则在其完整 colored-current 输出实验中成立，并未给 MH 的条件未来停止式。

两条路线都仍未给原宏观响应的正下界。BFV 中正 \(\upsilon\) 的必要条件、
PT 中对稀有大方差前缀的上控制，都不能反向变成一个已证明的非高斯锚点。
本记录仅识别这条边界，没有生成新的原模型定理。
