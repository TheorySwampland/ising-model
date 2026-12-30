# Ising 3.3.9 — 第二批：二阶边界误差与原态零点转移

研究日期：2026-10-09，Asia/Shanghai。接续第一批提交 [b2bdcc3](https://github.com/TheorySwampland/ising-model/commit/b2bdcc3da72365ff5b98fb35be82206312dda5e7)。本批初始只读远端基线为 [74cbd4b](https://github.com/TheorySwampland/ising-model/tree/74cbd4b46942c393345d1d760e64bcfbc5b38af8)，后续检查至 [8d28306](https://github.com/TheorySwampland/ising-model/tree/8d28306791611d3bb327ae53512d990663e1110c)。这些基线之间的并发更新没有改动本 unit；提交以实际最新父树为基础，仅写本 unit 路径。

## 结论与完整题面状态

**三维临界 Ising 的完整非高斯共形标度极限仍未证明。** 本批取得的是原模型内的定量有限域比较，以及由此得到的偶矩、归一化四阶亏损和复零点转移证书。有限证书所需的量均已具体化，但没有构造出一个覆盖增长源尺度、具有一致正幅度的临界证书族。

完整阅读过的 [ENTRY](../ENTRY.md)、[problem](../input/problem.md) 和 [input README](../input/README.md) 继续约束研究。本批没有改变最近邻模型、临界自由态、固定纯幂归一化或全实网格量词。其他 unit 只读；团队成果、原始来源、适用条件与失败记录均保留。

## 1. 对称接线把边界误差控制为二阶量

在实际零场无限临界自由态 \(\mu_c\) 中，取任意有限非零正源
\[
M=\sum_xw_x\sigma_x,\qquad w_x\ge0.
\]
令有限域 \(A\) 包含源的完整支撑，定义
\[
v=E_A^{\mathrm f}M^2,\qquad
B=E_A^+M,\qquad
V=E_{\mu_c}M^2,
\]
以及 \(m(h)=\partial_h\log E_{\mu_c}e^{hM}\)、有限自由响应 \(m_{\mathrm f}(h)\)。

本批证明
\[
\boxed{
0\le m(h)-m_{\mathrm f}(h)\le B\tanh(hB),
\qquad h\ge0.
}
\tag{B2.1}
\]
因此
\[
\boxed{
0\le \log E_{\mu_c}e^{hM}-\log E_A^{\mathrm f}e^{hM}
\le\log\cosh(hB),\quad h\in\mathbb R,
\qquad 0\le V-v\le B^2.
}
\tag{B2.2}
\]

证明先在真实有限外自由图中增加无源外部之间的辅助铁磁键，并将这些辅助耦合送到无穷。GKS 保证正源响应增加，外部收缩为一个零场 ghost；原内部耦合与跨边强度保留。由于整个源都在 \(A\) 中，ghost 没有被漏掉的源场。

令 \(b\) 是普通正边界在 \(A\) 内产生的非负场，写对称接线生成函数为 \(e^{q(h)}\cosh\alpha(h)\)。Ding–Song–Sun Theorem 1.1 的两个不同代入分别给
\[
q'(h)\le m_{\mathrm f}(h),\qquad
0\le\alpha'(h)\le B.
\]
由 \(\alpha(0)=0\)，有 \(\alpha(h)\le hB\)，随即得到 B2.1。原论文的有限图条件、完整归纳和所需 corollary 已独立核读；没有在混号场上使用不成立的 GHS 单调性。[完整证明](../work/wired-response.md)

该比较保留有限自由响应的非线性。只取 wired 响应的零场斜率仍然无效，因为该斜率至少是 \(V\)。若小盒没有包住整个源，收缩还会产生 \(hW_{\mathrm{out}}\) 的 ghost 场；两自旋精确反例证明不能省略它。弱耦合星图则表明 \(B^2\) 误差在一般有限铁磁类中具有最佳阶。这两项都只是确定比较法的范围，不是原三维临界格点的反例。

## 2. 原始偶矩和四阶亏损的有限转移

定义
\[
K=3-\frac{E_{\mu_c}M^4}{V^2},\qquad
K_{\mathrm f}=3-\frac{E_A^{\mathrm f}M^4}{v^2},
\qquad \varepsilon=B^2/v.
\]

零场 GKS 使每个原始偶矩在加入外部耦合时增加：展开 \(M^{2k}\)，每个自旋单项式的权重都是非负的。这个独立的系数事实，与 B2.2 的实场生成函数界结合，得到
\[
0\le E_{\mu_c}M^{2k}-E_A^{\mathrm f}M^{2k}
\le \frac{(2k)!}{2}B^2
\left[\frac{e(v+B^2)}{2(k-1)}\right]^{k-1},
\qquad k\ge2.
\tag{B2.3}
\]
特别地，
\[
0\le E_{\mu_c}M^4-E_A^{\mathrm f}M^4
\le6eB^2(v+B^2).
\]
保留 \(V\) 与 \(v\) 的归一化差后，
\[
\boxed{
-6e\varepsilon(1+\varepsilon)
\le K-K_{\mathrm f}
\le3\{1-(1+\varepsilon)^{-2}\}.
}
\tag{B2.4}
\]
因此
\[
|K-K_{\mathrm f}|
\le\min\{2,6e\varepsilon(1+\varepsilon)\},
\qquad
K\ge[K_{\mathrm f}-18\varepsilon(1+\varepsilon)]_+.
\tag{B2.5}
\]

这里没有假定四阶累积量或 Binder 量随耦合单调。关键是原始偶矩增量的非负性，以及之后显式计算的归一化误差。优化场取 \(h^2=2(k-1)/(v+B^2)\)，不需要任何未知复零点半径。

若只知道严格临界区间 \(0\le\beta_-\le\beta_c\le\beta_+\)，在同一有限域计算低端自由方差 \(v_-\)、高端自由原始四阶矩 \(u_+\)、高端正边界均值 \(B_+\)，则
\[
k_-=[3-u_+/v_-^2]_+,\qquad \varepsilon_+=B_+^2/v_-
\]
给出完全有限的充分证书
\[
K_{\mu_c}\ge[k_--18\varepsilon_+(1+\varepsilon_+)]_+.
\tag{B2.6}
\]
正文还证明了用各自方差归一化后的全实 log-mgf 差界。[证明](../work/boundary-moment-transfer.md)；[非作者逐式复核](../msg/review-boundary-moment-transfer.md)

## 3. 同一个边界预算接回 Lee–Yang 零点

令 \(L(z)=E_{\mu_c}e^{zM}\)、\(L_{\mathrm f}(z)=E_A^{\mathrm f}e^{zM}\)。原始偶矩差的非负性还给出所有复数上的估计
\[
\boxed{
|L(z)-L_{\mathrm f}(z)|
\le e^{v|z|^2/2}\{\cosh(B|z|)-1\}.
}
\tag{B2.7}
\]
这是整个函数的绝对值比较，不是对实轴 log 不等式做形式上的解析延拓。

以可计算的有限方差 \(v\) 归一化，记
\[
F(\zeta)=L(\zeta/\sqrt v),\qquad
f_A(\zeta)=L_{\mathrm f}(\zeta/\sqrt v).
\]
两函数的误差至多
\[
\frac{\varepsilon|\zeta|^2}{2}
\exp\!\left(\frac{1+\varepsilon}{2}|\zeta|^2\right).
\tag{B2.8}
\]
若有限自由函数在圆盘
\[
|\zeta-i y_0|<\rho<y_0
\]
内有 \(m\ge1\) 个零点，计重数，且整个轮廓上的严格模下界大于 B2.8 在 \(S=y_0+\rho\) 的值，则 Rouché 给出同数原态零点。Lee–Yang 将这些零点限制在正虚轴，标准乘积恒等式遂给
\[
\boxed{
K_{\mu_c}\ge\frac{12m}{S^4(1+\varepsilon)^2}.
}
\tag{B2.9}
\]

正文给出了两类具体有限输入：带显式弧段误差的轮廓最小值下界，以及带显式积分误差的 argument-principle 零点计数。也有只检查一个负特征函数值的简化证书；它可能漏掉不变号的偶重零点，所以不能替代一般轮廓法。临界耦合区间版本使用共同归一化和整个区间上的轮廓非零性，不假定复零点随温度单调。[证明](../work/complex-boundary-transfer.md)；[复核](../msg/review-complex-boundary-transfer.md)

**本批没有实际算出增长临界源的这组轮廓输入。** 新增的是有限自由证据向原无限临界态传递的严格误差控制，所需一致幅度没有被隐藏在零点存在性中。

## 4. 真实条件边界的倾斜不能省略

对一个共同观察边界 \(\mathcal F\)，保留边界本身的源项，令
\[
P=E[M\mid\mathcal F],\qquad
F_\eta(h)=E[e^{hM}\mid\mathcal F].
\]
实际磁场下的边界分布满足
\[
\frac{d\nu_h}{d\nu_0}=\frac{F_\eta(h)}{L(h)}.
\]
删除观察边界后，自由内部源方差记为 \(C\)。DSS 给
\[
E_{\nu_h}P\le m(h)\le E_{\nu_h}P+Ch.
\]
其中的第一项不能换成零场平均 \(E_{\nu_0}P=0\)。

对冻结边界响应配对 \(\eta,-\eta\)，本批得到精确逆熵接口
\[
\boxed{
0\le\log L(h)-D_{\mathrm{KL}}(\nu_0\Vert\nu_h)
\le\log L_A^{\mathrm f}(h)\le Ch^2/2.
}
\tag{B2.10}
\]
若 \(C/V\le1/2\)，在 \(h=V^{-1/2}\) 处
\[
D_{\mathrm{KL}}(\nu_0\Vert\nu_h)\ge\log(3/2)-1/4,
\qquad
m(h)-\overline m(h)\ge\sqrt V/4.
\tag{B2.11}
\]
实际边界 law 与零场边界 law 的 TV 距离也有固定正下界
\[
\|\nu_h-\nu_0\|_{\mathrm{TV}}\ge[32(1+\sqrt3e)]^{-1}.
\]

本批完整核读并注明采用 Ising 3.3.8 的条件残差、预测压力夹逼与 grid 尺度控制。取 \(R_N=N^{2/3-\delta}\) 的整数版本，可在所有充分大实数 \(N\) 上令 \(C/V=O(N^{-2\delta})\)。这时原 log-mgf 几乎全部保留在边界变律的逆熵中；未解非线性被转到观察记录，并未消失。

一个精确的共同边界反例进一步排除典型二阶量替换：对 \(n\) 个独立 dimers，\(\tanh J=1/2\)，源为两端之和，每条边观察一端，
\[
C/V=1/3,\qquad
E(P^2)/V=3/4,\qquad
K=5/(3n)\to0.
\tag{B2.12}
\]
所以不能将旧证书中的最坏边界均值平方直接替成 \(E(P^2)\)，期待普适正四阶幅度。该反例只限定一般有限铁磁机制，不否定可能使用三维临界几何的新估计。[完整证明与校准](../work/conditional-response.md)

## 5. 磁场来源给出的定量过滤

独立来源分支核读了 Ott 的有限屏蔽引理和偶数 ghost 边插入证明，并将其写成非负非齐次场版本。对一条源电流的完整物理分支 \(T\)，保留下来的插入代价是
\[
a(g,T)=\sum_{x\in T}\log\cosh g_x.
\]
在原正平滑探针 \(w_N(x)=f(x/N)\)、原方差归一化场 \(g_x=tw_N(x)/\sqrt{V_N}\) 下，全部可用代价都满足
\[
0\le a(g,T)\le\sum_x\log\cosh g_x
\le\frac{t^2\sum_xw_N(x)^2}{2V_N}
=O_f(\chi_N^{-1})\to0.
\tag{B2.13}
\]
因此仅改善路径选取或保留整个分支，仍不能使这个独立偶插入因子产生固定抑制。

精确 switching 表示中的源电流自身到 ghost 的连接，以及两电流相加后的交替连接没有被估掉。它们是后续更具体的输入目标。该结论没有把真实磁响应亏损从上方估成 \(o(1)\)。

同一有限机制还给普通三维正边界盒比较
\[
b_R\le m_c(h)+\beta_c|\partial_e\Lambda_R|\cosh(h)^{-R}.
\]
它在较大的齐次场上有用；在本题 \(h_N\asymp V_N^{-1/2}\)、\(R\asymp N\) 上，屏蔽指数趋零，不能补同尺度幅度。

DSS 在任意混号条件场下保留的端点因子亦经核对。对边界平均以后，总方差公式给的是外部预测方差的下界；丢掉条件均值方差会使推理方向错误。[有限证明](../work/field-screening.md)；[来源版本与失败窗口](../msg/field-source-intake.md)

## 6. 复核、校准与并发成果

团队以三个并行分支研究对称接线、真实条件边界、磁场来源，根完成偶矩后继并统筹交叉复核。重要定理都有全文证明及明确来源，没有用有限枚举替代极限证明。

| 检查 | 确切覆盖 |
| --- | --- |
| 接线校准 | 15 组零场参数、45 组正场参数；45 对 DSS 前提、45 个真实倾斜混合恒等式；1 个外源输入拒绝案例。 |
| 条件边界校准 | 33 条精确有理断言，含实际似然、冻结响应、逆熵乘积恒等式和 \(n=10\) 的错误替换否证。 |
| 偶矩与复零点 | 完整解析推导、常数及归一化复核；没有报告未执行的临界轮廓数值验证。 |
| 原始来源 | DSS 所需定理及完整有限证明；Ott 所需 switching、Lemma 3.2 与 Appendix A.1；其他来源按实际阅读范围记录。 |
| 旧检查 | 第一批已通过套件没有因本批而重复执行。 |

接线脚本直接核验中间量 \(B\tanh\alpha(h)\) 和双 DSS 前提；从 \(\alpha'(s)\le B\) 得到完整 \(B\tanh(hB)\) 包络是对所有实场成立的解析证明。此覆盖区别已写入脚本和非作者审阅。[接线结果](wired-response-check.json)、[条件结果](conditional-response-check.json)、[根复核](../msg/review-batch-02.md)、[代码复核](../msg/review-wired-check.md)

初始 peer intake 核对了 3.3.7 的正热浴响应与配置权重、3.3.8 的投影与曲率工作；后续又核读最新 3.3.1 P25 和 3.3.6 的相关源信息成果。它们的有限正性、概率倾斜及源约定保留原样。已核读的条件投影作为注明来源的输入采用，其他尚未给出本批幅度的机制只作接口比较。[后续 peer 范围](../msg/late-peer-intake.md)

发布使用最新远端父树，比较实际差异后仅加入本 unit 的本批文件，采用非强制、带 expected-head 的引用更新。这样保留所有并发 unit 成果，且不需要清理任何未提交研究文件。

## 7. 接续决策

本批没有得到独立的三维正幅度。现在有三类具体、可判定的新输入可接到已证明的链上：

1. **有限自由四阶或零点数据与边界预算。** 在同一完整源包围域上取得 \(K_{\mathrm f,N}\) 的正下界，且 \(B_N^2/v_N\) 足够小；或取得有界归一化零点轮廓及大于误差的严格余量。需要增长源尺度的一致控制。
2. **实际磁场电流的 ghost 连接。** 估计源电流自身或两电流交替连接的概率，保持原 \(g_x=tw_x/\sqrt{V_N}\) 与原标记源归一化，避开已证明总作用量趋零的单独偶插入因子。
3. **实际边界逆熵的严格上幅度。** 在条件内部代价已经小的尺度上，证明剩余边界磁压力低于 Gaussian 预算；仅有预测方差上界或多次消去内部不能完成它。

第一批固定比例好尺度上的 \(b_{\lfloor\lambda N\rfloor}^2\lesssim\chi_N/N^3\) 仍是独立可用的幅度目标。临界连续性只保证每个固定源可取很深的自由逼近盒；不提供物理尺度相称的盒深，也不保证有限自由非高斯量不趋零。

即使取得一条正非高斯幅度，完整题面的固定纯幂归一化、全实网格 \(\mathcal S'\) 收敛、所有实 Schwartz 混合矩、OS 与聚类、分离点光滑核、精确二点函数和特殊共形协变仍需分别推进。所有未完成项继续开放，不能由有限证书自动补齐。
