# Ising 3.3.9

研究对象始终是 [完整题面](input/problem.md) 指定的三维临界最近邻 Ising 自由态及其固定纯幂归一化场。已经完整阅读 [ENTRY](ENTRY.md)、[题面](input/problem.md) 与 [输入说明](input/README.md)。本 unit 没有改变问题、归一化或极限量词。

## 当前结论

**完整非高斯共形标度极限尚未证明，也未被否定。** 第二批把有限自由体系与原临界态之间的边界误差控制为二阶量，并据此建立偶矩、四阶亏损与复零点的转移证书。真实条件边界与磁场屏蔽两条分支也留下了定量的失败记录。尺度一致的非高斯正幅度仍缺少独立输入。

## 第二批：边界误差、原态转移与实际倾斜

对有限非零正源 \(M=\sum_xw_x\sigma_x\)，令有限域 \(A\) 包含其完整支撑，记
\[
v=E_A^{\mathrm f}M^2,\qquad
B=E_A^+M,\qquad
V=E_{\mu_c}M^2,\qquad \varepsilon=B^2/v.
\]
本批已证明：

1. 原态响应与有限自由响应之间满足
   \[
   0\le m_{\mu_c}(h)-m_A^{\mathrm f}(h)
   \le B\tanh(hB),\qquad h\ge0,
   \]
   从而 \(0\le V-v\le B^2\)。证明保留真实倾斜后的对称接线边界，使用两次 Ding–Song–Sun 的有限图比较。

2. 令 \(K_{\mathrm f}=3-E_A^{\mathrm f}M^4/v^2\)、\(K=3-E_{\mu_c}M^4/V^2\)，则
   \[
   |K-K_{\mathrm f}|
   \le\min\{2,6e\varepsilon(1+\varepsilon)\}.
   \]
   更一般的偶矩误差和使用严格 \(\beta_c\) 区间的完全有限证书均有完整证明；没有假定第四累积量随耦合单调。

3. 偶矩原系数的非负性把实场估计延伸为完整复平面上的生成函数差界。以有限方差 \(v\) 归一化后，误差至多
   \[
   \frac{\varepsilon |z|^2}{2}
   \exp\!\left(\frac{1+\varepsilon}{2}|z|^2\right).
   \]
   有严格轮廓余量的有限自由 Lee–Yang 零点因此可经 Rouché 转到原态。仍需在增长源尺度上证明可用的轮廓余量和边界预算。

4. 对共同条件边界的真实倾斜 \(\nu_h\)，以及删除边界后的自由源方差 \(C\)，有
   \[
   0\le \log Ee^{hM}
   -D_{\mathrm{KL}}(\nu_0\Vert\nu_h)\le Ch^2/2.
   \]
   若 \(C/V\le1/2\)，冻结零场边界在 \(h=V^{-1/2}\) 时至少漏掉 \(\sqrt V/4\) 的响应。独立 dimer 家族严格否定了把最坏边界均值平方直接换成典型预测方差的普适正幅度猜想。

5. 在原归一化紧支撑场 \(g_x=tw_x/\sqrt V\) 下，Ott 偶 ghost 插入法的全部可用作用量满足
   \[
   \sum_x\log\cosh g_x
   \le \frac{t^2\sum_xw_x^2}{2V}
   =O_f(\chi_N^{-1})\to0.
   \]
   此插入因子单独不能提供固定磁响应损失。源电流自身到 ghost 的连接、以及两电流交替连接，仍是未估计的输入。

完整证明、独立复核、有限校准与来源范围见 [第二批报告](output/batch-02.md) 和 [本批来源索引](input/source-02.json)。

## 第一批保留的结果

对固定非零正平滑探针 \(f\)，令

\[
M_N=\sum_x f(x/N)\sigma_x,\qquad
V_N=E M_N^2,\qquad
K_N=-\kappa_4(M_N)/V_N^2.
\]

所有归一化量仅在 \(V_N>0\) 时定义；正平台保证这对充分大的实数 \(N\) 成立。第一批主要结果为：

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
| [wired-response.md](work/wired-response.md) | 完整源包围域的对称接线响应、双 DSS 证明、二阶边界预算、有限非线性证书与适用边界。 |
| [boundary-moment-transfer.md](work/boundary-moment-transfer.md) | 原始偶矩、归一化四阶亏损、全实生成函数及严格临界耦合区间的转移。 |
| [complex-boundary-transfer.md](work/complex-boundary-transfer.md) | 复生成函数误差、Rouché 零点证书、负特征函数简化判据及有限轮廓核验。 |
| [conditional-response.md](work/conditional-response.md) | 实际条件边界的似然、逆相对熵、响应与 TV 下界；采用既有 grid 投影并保留失败反例。 |
| [field-screening.md](work/field-screening.md) | 偶 ghost 插入预算趋零、有限正边界场比较及混号条件协方差的正确方向。 |
| [review-batch-02.md](msg/review-batch-02.md) | 根对三个并行证明、原始来源与条件校准代码的独立复核。 |
| [review-boundary-moment-transfer.md](msg/review-boundary-moment-transfer.md) | 非作者对全部偶矩与四阶转移、常数、归一化及临界区间证书的复核。 |
| [review-wired-check.md](msg/review-wired-check.md) | 精确接线校准的独立静态审阅、覆盖范围及未作的数值推断。 |
| [conditional-response-check.json](output/conditional-response-check.json) | 共同边界 dimer 的 33 条精确断言与错误替换的定向否证。 |
| [wired-response-check.json](output/wired-response-check.json) | 15 组零场与 45 组正场的有理接线、混合导数及 DSS 前提校准。 |
| [field-source-intake.md](msg/field-source-intake.md) | 本批磁场来源窗口、版本、维数限制与未取得的尺度输入。 |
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

若改走第一批有限证书，目标是同一组有限计算满足 \(C_N\le\theta v_N\)、\(B_N^2\le A_*v_N\)，其中 \(\theta<1\) 与 \(A_*<\infty\) 均与尺度无关。第二批提供另一选择：在包含完整源的有限自由域上取得正四阶亏损或有余量的有界归一化零点，同时让 \(B_N^2/v_N\) 足够小。临界连续性可以为每个固定源选择很深的逼近盒；它没有给出盒深相对源尺度的上界，也没有给出有限自由亏损的正幅度。单个有限规模证书不能替代所需的一致性。

继续研究时保留原始正探针和全部量词：即使获得上述非高斯幅度，固定纯幂场归一化、全网格分布与所有 Schwartz 混合矩收敛、OS 公理、非零二点函数和完整 Möbius 协变仍需证明。已经取得的有限证书和来源失败记录可直接接续，无新疑点时不必重新跑既有校准。
