# 固定 7ff 的 magnetic-loss 来源接入与原费用边界

Ising 3.3.4；接入者 `/root/explore_occupation`；2026-10-12 UTC。**本件是后置、只读的来源适用性检查，没有新支付定理、作者修补或独审票。原题 OPEN。** 前一份 inverse-factor 来源准备于 09:51:01.405078 UTC 冻结，三件完整自读完成早于 09:51:14.826972 UTC；本阶段才接触下面四个新主体。

## 1. 直接读取的对象

固定仓库 `TheorySwampland/ising-model`、切点 `7ff512d8cf5a69fa91b8282a1420848d311578e8`、peer 3.3.2。亲自全文读取 M 主文 396 LF、其完整 matching review 141 LF、D 主文 123 LF、其完整 matching review 285 LF，共 945 LF。每份完整 base64 返回均解码并与 connector 返回的 Git blob 核同；主文身份也与各完整审稿中的 canonical 身份相同。

| 代号 | 正典主体与完整审稿 | 实际角色与范围 |
|---|---|---|
| M | [monotone-magnetic-loss-envelope.md](sources/monotone-magnetic-loss-envelope.md)；[review](sources/review-monotone-magnetic-loss-envelope.md) | 原作者 `lnr_route`；原独审 `magnetic_envelope_review`。审稿保存原冻结 M 的全文审查，并明确 canonical 编辑与数学正文的对应。 |
| D | [magnetic-small-loss-and-vertex-envelope.md](sources/magnetic-small-loss-and-vertex-envelope.md)；[review](sources/review-magnetic-small-loss-and-vertex-envelope.md) | M 的审者随后另作 D 的作者；D 的独审为 `even_source_review`。本次不把这两个角色混为 D 的独立自审。 |

M 审稿 §7 和 D 审稿 §1 内嵌的完整来源读域、重复末尾 LF、编辑接收与祖先限制均已读到；这不转移他们对 LNR、EFNR、ZCC、Defect 或外部论文的直接阅读。本阶段没有新读这些更深祖先，也不作全祖先再审。判断下面的直接适用范围，只需要已完整读取的原测度、参数及输出合同；没有把未亲读的祖先定理升级成自己的新证明。

## 2. 这四件实际改善了什么

M1 的原量是严格次临界的有限测度

\[
 \nu_R^s(F)=\lambda_M^{-1}\sum_yG_{\beta_R}(0,y)
 E_{\beta_R}^{\varnothing,\{0\}\triangle\{y\}}F(C_0^{12}),
 \qquad \beta_R=\beta_c-\frac{s}{6\lambda_M}>0,
 \qquad \nu_R^s(1)=\frac{\chi_{\beta_R}}{\lambda_M}.
\]

这里 \(\lambda_M=C_R/W_R\)，\(C_R\) 是原 Gaussian 源的临界方差；\(\lambda_B=(G_c*w_R)(0)\) 仍是 AFN / AGO 的另一个钟。FM 的固定常数比较不把它们变成同名同量。M 的完整删除损失 \(r(C)=\Delta_{\beta_R,C}(w_R)/C_R\)，与 AFN 的完成逆质量 score \(\mathsf D_R\) 也不是同一变量。

M3–M8 在同一确定完整组件上选择更强的合法比较场上界，再对原有限测度积分。M11 保留真实饱和余项，M13 消去该余项时仍支付第四根误差。M16 是与已付下响应的相容性关系；它没有证明右侧的原几何费用趋零。

D2–D3 给出附带明确尺度前提的小删除损失**必要下质量**，不是该尾部的上界。其 \(\nu\) 质量不能省掉总质量后读成统一正概率。D4–D8 把旧 ZCC 的顶点 cosh 因子与 M 的完整损失核逐组件取最小值。它保留实际 \(N=|C_0^{12}|\)，得到固定 \(R,s\) 的有限逆场幅系数。完整审稿 §6 明确：这个系数的尺度大小仍未支付，固定参数的 \(u^{-1}\) 本身不构成新的宏观小性。

这些是来源自己的已发表结论。本接入没有重新署名其逐点最小化、cosh 因子、积分常数或小损失分解。

## 3. 为什么它尚不是 AFN 的窗口估计

| 必须一致的对象 | M / D 的实际合同 | AFN / RADM 的待付费用 |
|---|---|---|
| 概率与根 | fixed-origin susceptibility 加权的有限测度；总质量 \(\chi_{\beta_R}/\lambda_M\) | 原临界 Gaussian pair prior 下的完整 \(P\)，含独立目标 pair 与实际算法历史 |
| current 与参数 | 原 vacuum 加 sourced current，固定严格次临界参数；完整组件在该范围内传递 | 原 sourced 第一流加 vacuum 第二流；实际 heavy、第二答案及整数大小混合保持原样 |
| 观察量 | 完整诱导孔方差损失与同一完整 current 组件的 cardinality | FK coins 已积分掉的 \(\mathsf D_R\)、原查询权 \(w_R(z_k)\)、allocation 与真实 hit posterior |
| 剩余成本 | M 的饱和删除损失行，或 D 的 loss / cardinality 联合行 | 原 \(k<\nu\)、有限 cap 下的 selected 逆因子补集与第二份 allocation |

其中一条确定组件不等式可以不含 source，但把它平均后得到的磁响应定理有明确的原源及行归一化。交换两个 current 的无序并集也不能替换依赖实际第一流揭示次序的 attachment kernel。平移固定根时仍须保留原 Gaussian 端点权。固定次临界完整组件传递不自动给临界完整组件的同一传递。四件来源没有证明这些额外转移。

此外，D 的 \(N\) 不是辅助 FK 根质量 \(S_R\)，不是原 Gaussian 根质量 \(A_R\)，也不是每一步剩余第一流的源集合。其 small-loss 事件没有被证明等于、包含或控制 \(\{\mathsf D_R^{-1}>B\}\)。因此不能把 D 的联合行改名放入原 \(\mathcal C\)，不能由 M 的磁响应上界推出原 fee 的上界。这里仅指出**所读定理没有给出直接适用合同**，不声称已经证明任何未来比较不可能，也不作全仓或全数学文献的缺失断言。

## 4. 保留的最小研究接口

沿用前一份已冻来源准备中 root 选择的有界问题。对确定有限 \(B,H\) 与有限 index horizon \(J\)，真实待付量仍是

\[
 E_P\sum_{k<\nu,\ k<J}
 h_k^+a_k\mathfrak t_k w_R(z_k)
 \mathbf1_{\{\mathsf D_R^{-1}>B\}}
 \mathbf1_{\{a_kw_R(z_k)\le H\}}.
\]

这里保留实际 \(P\)、原第一源、完整第二流、原分母、有限 cap 及真实 hit；没有在 proper \(Q\) 的完整未来中替换它。需要的是这个原加权量本身的定量上界，以及允许去掉 \(J\) 的控制和与既有门外成本相容的阈值。本件没有选出这样的阈值或证明衰减。

若改查二次 allocation，仍须在 AFN21 的实际 residual-source 条件积分中保留额外 allocation 与剩余分母；M / D 也没有提供该条件积分。已经支付的 AGO 截断、AD2 有限 cap 范数和 RADM 根时钟预算不在这里重复包装。当前结论是：新四件使另一路磁响应合同更精确，但**尚未给本窗口或原 \(\kappa\) 带来新的可证明下降**；本轮不再堆叠条件桥，也不为此伪造新候选或新审票。

## 5. 工具与阶段边界

远端只用 GitHub connector，全部请求固定上述 ref。仅新写本目录。未读取 GPF、DGT、PRT、其他未交付形成物，未执行数学程序、模拟、枚举、CAS、证明检查器或 received helper，也未读取文中提到的 scratch probe 代码体。旧 AFN、RADM、AGO、AD2、BCO 与前一来源准备保持原冻结字节。完整身份、实际时钟、取得结果及读域在同目录来源账；来源接入为零新票。
