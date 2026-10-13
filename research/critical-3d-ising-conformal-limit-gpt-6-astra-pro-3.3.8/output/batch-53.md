# Ising 3.3.8 — batch 53

日期：2026-10-13。作者：Lacia。状态：完整作者推导与精确有限校准已完成；本批没有独立非作者审稿，不计任何新独审票。原题联合命题仍未解决。

## 本批结果

本批补上 B52/SI8 明确留下的无穷边求和与参数积分损失。固定原立方格有限查询集 K，H=E\K；K 边保持 beta_c，所有 H 边同时取耦合 j。始终使用该实际耦合配置的自由盒极限，并只用 H 连接计算固定非负可和源的平方量 S_H。

记 F_K(j)=E_{phi_{K,j}}S_H、p_j=1-exp(-2j)，以及

\[
 g_K(j)=\sum_{e\in H}\frac{\operatorname{Cov}_{\phi_{K,j}}(S_H,\omega_e)}{p_j}
       =\sum_{e\in H}\left(\frac{A_{K,e}(j)}{\tanh j}+B_{K,e}(j)\right).
\]

新推导给出整个闭区间上的精确和规则：

\[
 \boxed{F_K\in AC[0,\beta_c],\qquad
 F_K(b)-F_K(a)=2\int_a^b g_K(j)\,dj,
 \quad 0\le a\le b\le\beta_c.}
\]

因此没有 B52 的 Fatou 剩余损失，也没有 F_K 增量测度的奇异连续部分或端点原子。几乎处处导数成为等式 F'_K=2g_K，而不是只有单边界。

## 关键证明

首先在有限图上构造 e 开／闭两个条件 FK 法的单调耦合，差异只发生在上配置包含 e 端点的整个簇中。联合揭示规则可能依赖上配置；正文以每个目标条件均值在联合过滤下的鞅性质核对两个最终边缘，未将随机上前缀误认作下法的无条件样本。由真实外部一致性得到

\[
 0\le\operatorname{Cov}(S_H,\omega_e)
 \le W(F_\mu(u)+F_\mu(v)),\qquad e=\{u,v\},\quad W=\sum_xw_x.
\]

随后对 0<a<b<beta_c，用“齐次 j 法条件于 K 全开”支配实际有限缺陷法。对所有自由盒与 j∈[a,b]，

\[
 G_{K,j}^{\Lambda}(x,z)\le(\tanh a)^{-|K|}G_b(x,z).
\]

Duminil-Copin–Tassion 的 sharpness 定理给 chi_b<∞。于是各边半导数有一个可和的、体积无关的包络，且其和至多

\[
 \frac{6W^2(\tanh a)^{-|K|}\chi_b}{p_a}.
\]

这使每个紧次临界区间上的计数测度乘 Lebesgue 测度可以使用支配收敛，而不再只能使用 Fatou。

零端点由 F_K(j)-D(w)≤6p_jW² 得到连续性；临界左端点则由两个单调上确界交换得到
sup_{j<beta_c}sup_Lambda F_K^Lambda(j)=sup_Lambda F_K^Lambda(beta_c)。这里只处理保留连接平方量的自由态，没有假定临界导数有限，也没有把无限簇事件当作有限连接事件。

## 原历史与物理源

保留原临界 source-pair/history 法 nu_w、全部零查询、原归一化和真正空对角历史，不随 j 重生历史。先逐个有限 K_h 证明等式，再用非负积分与统一端点预算平均，得到

\[
 \overline F_w\in AC[0,\beta_c],\qquad
 \overline F_w(s)=D(w)+2\int_0^s\overline g_w(j)\,dj,
 \qquad
 \int_0^{\beta_c}\overline g_w(j)\,dj
 =\frac{\overline F_w(\beta_c)-D(w)}2\le\frac{V_E(w)-D(w)}2.
\]

证明中从未平均 (tanh a)^(-|K_h|)。因而不需要历史长度均值或任何指数矩。对每个实 N>0 的原方差归一 Gaussian 源分别成立，仍使用真实 A_N，未替换成纯幂。

## 检查与证据

[完整证明](../work/no-loss-retained-interpolation-batch-53.md)包含 NL1–NL15、联合耦合边缘证明、有限缺陷比较、两个端点及原历史限序。

[精确检查程序](../check/no_loss_retained_interpolation_batch_53.py)只使用标准库整数与 Fraction，枚举 52 个带参数有限模型：正方形全部 16 个 K、3 个有理 tanh 参数，以及立方体的 4 个 K。共 17,152 个带参数 FK 配置、128 项保留边检查全部通过；核对协方差影响界、真正 lower 更新代价、非负余项和直接参数导数。

另外精确展开正方形全部 16 个参数缺陷配置、每条边开／闭的 64 个联合揭示耦合。逐状态核对两个完整条件边缘、逐边次序及上簇外配置一致，全部通过。这一检查直接覆盖正文最容易产生法则混淆的有限构造，但不是无限体积定理的证明。

运行方式：

```text
uv run python check/no_loss_retained_interpolation_batch_53.py --output check/reproduced-batch-53.json
```

[结果摘要](../check/no-loss-retained-interpolation-batch-53-summary.json)保留全部模型定义、计数和完整逐例输出的 SHA256。完整逐例输出另保留于本次交付的本地归档；上述命令可以重建。初版 52 模型检查运行一次；增加耦合边缘检查后最终版再运行一次，仍是同一组 52 个模型，不计作 104 个不同模型。

作者检查特别核对了：保留目标与全图概率法不同、查询选择依赖联合过去的边缘正确性、次临界包络不能直接移至 beta_c、临界自由端点的上确界限序、可和源尾，以及在历史平均前解除指数常数。没有将数值或作者检查冒充独立审稿。

## 来源和停止路线

基线是远端 main 的 1a30b057a79ef19e229e5cf5bdce4e74f2c0977a。完整读了本 unit 的 ENTRY、题面、输入说明、B52 主稿和路线审计；B52 报告只作部分导航，不宣称本轮重新审完全部历史或其他 unit 全文。B52 的旧证明、旧审稿和历史状态均不改写。

新增外部前件为 Duminil-Copin–Tassion，arXiv:1502.03050v3，Theorem 2.1(2)。实际读取 HTML 头部及包含完整定理的返回段；只采用 b<beta_c 的易感率有限。定理陈述使用 plus 态，free 态相关函数受其支配。没有声称重新证明 sharpness 或阅读全篇论文。来源身份与实际范围见[来源账](../input/batch-53-source-ledger.json)。

本轮先尝试同源平均的两随机流反向比较。完整读了 Ising 3.3.1 的 source-averaged-current-transfer.md：森林结论有效，不能用固定四源反例否定它。按其精确诱导子图递推作 30 个浮点筛查：n=4,6,8，cycle/complete，各 t=0.05,0.15,0.3,0.5,0.8，等权源；得到 A/delta 在约 1.00000016 到 1.14525390 之间，没有发现反例，也没有解析闭合。该筛查停止，不作为新定理或本批前件。原筛查脚本及全部输出仅放入本地交付归档；仓库中的本段保留尝试对象、范围和停止原因。随后转向 B52 中可以直接核查的无损传限问题。

## 原题边界

精确和规则控制的是全部三个非负通道之和。K 为空时 bypass 通道仍恒零，而端点增益可以正；因此本批不推出正 bypass 积分或临界端点的正 outside response，更不推出正四阶缺陷。

跨 N 的密度可能集中在越来越靠近 beta_c 的窗口，本批没有证明其一致可积性。耦合参数 j 也没有被识别成物理对数尺度。固定纯幂振幅、全正实网格唯一场与全部 Schwartz 混合矩、宏观非高斯性、OS/聚类及完整 Mobius/SCT 协变仍须分别证明。

本批作为带完整证明和可复现有限核查的研究成果提交，不标为独立审定的原题解答。最值得进一步核查的是正文的有限耦合边缘构造与紧次临界支配收敛；后续的实质困难则是将总通道预算定位到有用的临界响应，而不是再次增加总量恒等式。
