# Ising 3.3.9

研究对象始终是 [完整题面](input/problem.md) 指定的三维临界最近邻 Ising 自由态及其固定纯幂归一化场。已经完整阅读 [ENTRY](ENTRY.md)、[题面](input/problem.md) 与 [输入说明](input/README.md)。本 unit 没有改变问题、归一化或极限量词。

## 当前结论

**完整非高斯共形标度极限尚未证明，也未被否定。** 第一批完成了原模型真实磁响应的比较链、完全有限输入的四阶缺陷证书，以及固定比例比较半径在许多实数尺度上的控制。尺度一致的非高斯正幅度仍缺少独立输入。

对固定非零正平滑探针 \(f\)，令

\[
M_N=\sum_x f(x/N)\sigma_x,\qquad
V_N=E M_N^2,\qquad
K_N=-\kappa_4(M_N)/V_N^2.
\]

所有归一化量仅在 \(V_N>0\) 时定义；正平台保证这对充分大的实数 \(N\) 成立。本批主要结果为：

1. 对任意有限正源，有限内图给出的方差下界 \(0<v\le V\) 和有限正边界盒的响应上界 \(U(h)\) 产生原无限自由态证书
   \[
   K\ge \left[\frac6{hU(h)}-\frac6{vh^2}\right]_+ .
   \]
   若有限零场数据给出 \(U(h)\le B+Ch\)、\(C\le v/2\)，则具体取 \(h=3B/v\) 得到 \(K\ge2v/(15B^2)\)。

2. 对任意 \(0<\eta<2/3\)，存在固定 \(\lambda>0\) 和下对数密度至少为 \(\eta\) 的实数尺度集 \(\mathcal E\)，使局部响应斜率 \(C_{\lfloor\lambda N\rfloor}(N)\le V_N/2\)，从而
   \[
   K_N\ge c_f\frac{\chi_N}{N^3b_{\lfloor\lambda N\rfloor}^2},
   \qquad N\in\mathcal E,\quad N\ \text{充分大}.
   \]
   这里 \(b_R=\langle\sigma_0\rangle^+_{\Lambda_R,\beta_c,0}\)，
   \(\chi_N=\sum_{\|x\|_\infty\le\lfloor N\rfloor}G(x)\)。
   计数方法采用并注明了已有 regular-scale 框架；该结论没有给出最终全尺度控制。

3. 在原无限自由态中独立证明了局部生成函数的热力学压力支配，并保留了固定归一化磁场、纯幂和正则变化三种明确充分判据。对应三维压力幅度假设尚未建立。

完整证明、限度、来源和研究决策见 [第一批报告](output/batch-01.md)。

## 阅读入口

| 文件 | 内容与地位 |
| --- | --- |
| [real-response.md](work/real-response.md) | 原正源响应上界、Lee–Yang 下界、截距与斜率优化、全尺度定性放大、四点分离预算。 |
| [finite-response-certificate.md](work/finite-response-certificate.md) | 证书输入完全有限化；方差下界的替换方向及有限外盒到原态的极限顺序。 |
| [magnetic-scale.md](work/magnetic-scale.md) | 固定比例半径的实数好尺度定理；诊断自适应小半径的幅度失配。 |
| [source-audit.md](work/source-audit.md) | 独立压力证明；原始文献适用范围；未取得全文的 Newman、Shlosman 等来源线索。 |
| [review-real-response.md](work/review-real-response.md) | 独立复核与备选推导。 |
| [review-magnetic-scale.md](msg/review-magnetic-scale.md) | 最终尺度证明的完整独立复核及快照哈希。 |
| [review-source-audit.md](msg/review-source-audit.md) | 压力证明、有限证书和定义域的独立检查。 |
| [finite_response.py](check/finite_response.py) | 有理权重精确枚举与严格对数区间验证；运行方式见批次报告。 |
| [finite-response-check.json](output/finite-response-check.json) | 精确检查结果及全部 120 个真实磁场记录。 |
| [review-finite-check.md](msg/review-finite-check.md) | 代码静态复核、两处必要区间方向加强、一次针对性复跑与覆盖局限。 |
| [peer-intake.md](msg/peer-intake.md) | 并发成果的完整证明核读；原磁场源与条件颜色域源的适用边界。 |
| [source-index.json](input/source-index.json) | 采用的题面、peer 证明快照及外部来源状态。 |
| [zero-mechanism.md](msg/zero-mechanism.md) | 零点方向的试探、无结论记录、优化与复核过程。 |

## 可接续问题

优先在固定比例半径上争取

\[
b_{\lfloor\lambda N\rfloor}^{\,2}
\le A_*\frac{\chi_N}{N^3}
\]

沿无界好尺度子集的一致常数，或建立另一个确实减少原正源归一化磁响应的上界。此输入加上本批定理会产生正四阶幅度。临界连续性只给 \(b_R\downarrow0\)，不提供所需的同尺度比较。

若改走有限证书，目标是同一组有限计算满足 \(C_N\le\theta v_N\)、\(B_N^2\le A_*v_N\)，其中 \(\theta<1\) 与 \(A_*<\infty\) 均与尺度无关。单个有限规模证书不能替代这一一致性。

继续研究时保留原始正探针和全部量词：即使获得上述非高斯幅度，固定纯幂场归一化、全网格分布与所有 Schwartz 混合矩收敛、OS 公理、非零二点函数和完整 Möbius 协变仍需证明。已经取得的有限证书和来源失败记录可直接接续，无新疑点时不必重新跑既有校准。
