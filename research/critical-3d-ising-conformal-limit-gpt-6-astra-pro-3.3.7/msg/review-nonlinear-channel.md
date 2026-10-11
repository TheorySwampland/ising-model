# Nonlinear channel：独立审查冻结交接

Unit：Ising **3.3.7**，batch **011**。审查者：**thermal_localization011**。日期：**2026-10-11 UTC**。

**NC v1 全文 PASS，零项必修修订。** 原题仍 **OPEN**。完整解析审查见 [work/review-nonlinear-channel.md](../work/review-nonlinear-channel.md)。

## 1. 本票冻结身份

主审文件已经全文读回，冻结身份为：

- **25210 bytes / 352 LF / 0 CR**。
- SHA256：**7ac1d87e5405676fe96bef4b734ec73a9a04007fe455423eb7dce8c454851091**。
- Git blob：**edd32c7f6ef1a8af0e22f2321dc1fcbccc385696**。

主审覆盖 NC 作者全部七节、634 LF、NC1–NC45、命题/定理 NC1–NC10，以及完整 195 LF 作者交接。十四点 NN 图与 CW 两项有限校准均逐式重建。没有只凭主定理或摘要给附件签票。此交接自身的最终身份在外部冻结回执给出，避免自引用。

所绑定作者两件：

| 文件 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/nonlinear-channel.md | 33012 / 634 / 0 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |
| msg/nonlinear-channel.md | 15466 / 195 / 0 | b38ef5606b1683b6840686c18cbcc97161703fcf40df4e254dd9083d0d4cd573 | 3658b3d2dd9e9c041864ff72c42dd865508e8b83 |

作者两件在源 intake 时实算一次，在主审冻结时又实算一次，身份均未变化。审查者未修改其任何字节。

## 2. 独立性与本次获准范围

本审查者没有参与 NC 的候选、闭形式、棋盘引理、谱结论、十四点图、CW 校准或其修补。此前只负责本分支 TL 的热局部化任务。作者稿冻结后才开始本次 NC 完整审查。

root 提供了 NC §3 的棋盘有限能量引理，属于共同形成者，不能为 NC 给独审票。root 对 SI 的正式审查则是另一个对象的合法非贡献者审查；本票完整读取并采用 SI 输入，但不把该票扩展成 NC 的审查。旧 LS、DP、semigroup 及更远祖先也没有因此新增审查票。

root 指定源 head 为 **10ca00b79a25321da9d5e850f9a72963e11e7dde**。本地是无 .git 的 connector 快照。此次没有重建 Git、重新探测远端、提交或推送；标准 blob 仅为原始文件字节身份。

此次只写：

- work/review-nonlinear-channel.md；
- msg/review-nonlinear-channel.md。

没有改 NC 作者文件、其他 unit、共享汇总、manifest、Git 或 Forum。此前 TL 四件的作者任务与此次审查分开保存和计数。

## 3. 批准的原模型结论

固定原临界无限自由态、\(c>0\)、\(1/2<\Delta<1\)、固定非零 signed 光滑紧支撑严格上半源，沿全部实网格。H2 仍是未证前提。LS 提供正余量和无速率的显式线性逼近；SI 提供同一个实际平面边缘法下的全差平方和。

平面条件重采样以每站点速率一运行。闭形式和保守自伴 Markov 半群被重新构造；其单点条件均值不是二维最近邻模型的局部均值。原三维有限能量给
\(\kappa=\operatorname{sech}^2(6\beta_c)>0\)。
棋盘 DLR 条件方差先在有限独立集外条件化全部三维自旋，再由闭性得到
\[
 \mathcal E_P(F)\le(2/\kappa)\|F\|_2^2,\qquad F\in\mathcal L.
\]

令
\[
 N_a=M_a-L_a,\quad W_a=M_a-Z_a,\quad
 \varepsilon_a=\|L_a-Z_a\|_2\to0,\quad
 \gamma=\min(2\Delta-1,2-2\Delta)>0.
\]
批准的估计是
\[
 \mathcal E_P(W_a)\le C_fa^\gamma,\qquad
 \sqrt{\mathcal E_P(N_a)}
 \le C_fa^{\gamma/2}+\sqrt{2/\kappa}\,\varepsilon_a\to0,
\]
\[
 \|\Pi_{[\lambda_a,\infty)}N_a\|_2
 \le\varepsilon_a+\sqrt{C_fa^\gamma/\lambda_a}\to0
 \quad\hbox{若 }a^\gamma/\lambda_a\to0,
\]
以及
\[
 \langle N_a,P_{t_a}N_a\rangle\to R_\Delta(f)>0
 \quad\hbox{若 }t_a a^\gamma\to0.
\]
最后一条用 \((I-P_t)^{1/2}\) 的 \(L^2\) 收缩比较 \(N_a,W_a\)；没有要求 \(t_a\varepsilon_a^2\to0\)，也没有假造 LS36 的速率。

奇函数的非线性子空间
\(\mathcal D_P\cap\mathcal H_{\rm odd}\cap\mathcal L^\perp\)
上不存在统一正 Rayleigh 下界。它是形式限制断言，不假设该子空间在生成元下不变。另加 Gaussian bulk 极限时，LS46 的固定有限 smooth trace / 固定响应量词仍与慢谱结论相容；不含网格依赖 decoder 的一致性。

## 4. 两个有限校准的完整审查

### 十四点诱导最近邻域

实际图有十四顶点、十六条最近邻边；平面没有中心原点，所有副本间距足以排除额外边。两步消元可以取
\[
 C_\beta=2\sqrt{\cosh(2\beta)},\qquad
 J=\tfrac12\log\cosh(2\beta),\quad \tanh J=\tanh^2\beta.
\]
给定四端点，上、下整个半侧独立。消元后的真实边界权重为 \(\cosh^2(JS)\)；全支撑和置换对称使完整线性投影为 \(\lambda_JS\)。NC28 的三次系数和 NC29 的正方差已按十六态的 \(2,8,6\) 重数重新计算。

独立副本的真实端点采样误差为 \(L^2\) 中的 \(O(m^{-1})\)。有界中心化三角阵列的对数特征函数余项和为 \(O(m^{-1})\)，高阶矩用指标划分与累积量支付；余量对实际 trace 的协方差已逐块精确为零。局部四站点热浴的谱在 \([0,4]\)，NC33 仅在加性子空间使用该界，没有把它错加到全体积算子。

此例中心高度趋零、域为断开小块、极限为二维白噪声型；不满足 H2 或原指定无限态。它仅校准有界能量和固定时记忆。

### 四组 CW 模型

组内二体耦合 \(K/r\)、中心边耦合 \(J/r\) 和统一行和正确。二项众数界与熵函数的两个最大点给自足相位混合证明；中心消元后的有界连续权重给十六点极限。

全部 \(4r\) 点的传递置换对称性与 Gram 正定使共同回归系数确为完整单自旋最优解。实际边缘法半差为 \(O(1/r)\)，每站点单位时钟的能量为 \(O(1/r)\)。三次检测器与残差相减时 \(\lambda_r\) 精确抵消，紧立方体上的连续函数在十六点极限支持恒为零，支付 \(L^2\) 逼近；其能量也直接为 \(O(1/r)\)。

中心的混合矩先以 \(u^2=1\) 和条件独立性化为 \(1,m_r,m_r^2\)，所以组磁化极限足够支付包括中心在内的全部单块联合矩。统一有界性使任意 \(r_m\to\infty\) 都可与 \(m^2\) 副本同时取极限，不需相对增长率。即使分别观察四组 smooth trace，余量仍渐近隐藏；实际时间 \(t_m=o(r_m)\) 保留其正极限方差。

CW 是均值场图。它没有原最近邻几何、三维临界 Riesz H2 或指定无限態。两例都不是完整原题反例，也没有证明原模型 Gaussian 或非 Gaussian。

## 5. 本次实际读源与独立身份

以下身份由审查者实际重算；全部 **0 CR**。读取范围与全文件哈希分列，部分读取不能因计算过哈希而计为全文阅读。

| 文件 | 实际读取范围 | Bytes / LF | SHA256 | Git blob |
| --- | --- | ---: | --- | --- |
| work/nonlinear-channel.md | 全文；又分四段完整复读 | 33012 / 634 | b1900b8670f9261e2fb0ab09d4a1435ea88205d2767199b35debb97e78b136f7 | 835dfc13605f2354484e61d7594826e51b418dac |
| msg/nonlinear-channel.md | 全文 | 15466 / 195 | b38ef5606b1683b6840686c18cbcc97161703fcf40df4e254dd9083d0d4cd573 | 3658b3d2dd9e9c041864ff72c42dd865508e8b83 |
| work/surface-influence.md | 全文；截断补 LF260–322 | 25961 / 322 | cfd136a6ccbb2139cb4f11c1e441de726d205e89eef0512a1da185874e17794b | 7be21d4a949b699b20478e2002b7da42b05fa3c2 |
| msg/surface-influence.md | 全文 | 14657 / 213 | 72569411069d6b522f8f8a4f0604a05095b9c10b1a8b3b898b5f13d5869f93ef | b45e66db9f4f9a1b6341c9cf4e4c58e15b1ac745 |
| work/review-surface-influence.md | 全文；正式 root PASS | 10949 / 155 | a2f521b92aed8f3e168e70d1bcad0ac498f12e16a5dfc40585353996633954e0 | 5c73c79851172bd94b9c7669234adc48bd81302b |
| msg/review-surface-influence.md | 全文 | 3283 / 39 | d48f2f9afec927f63d1d5f1b774c972854636d4237984c565b925f38280a8cf1 | 2a727ff8eb40a8835605a2b02ec1cbb1f9f763b6 |
| work/linear-screening.md | 全文；截断补 LF190–340 | 26713 / 483 | 9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5 | 9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53 |
| work/review-linear-screening.md | 全文，分 LF1–170、171–325 | 19940 / 325 | 5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca | 4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4 |
| work/deletion-prediction.md | 全文，分 LF1–190、191–367 | 20722 / 367 | 700a04e6e0336529753261b648ca3cfce22f3a71ba36a110a164ab23e724ff12 | b3091b4dcfebf6eac226a3df5efbc4a3e0e845b7 |
| work/review-deletion-prediction.md | 全文 | 14777 / 229 | 4de1ff5f7d655f5bfc1d2d911dab5e17f69d6adb7bd25ecc7342bb1f4898db11 | fcdc07dd98ca1216e59e7246740d3c3f0c2c1d02 |
| work/semigroup-stein.md | LF1–140、220–345 | 21567 / 389 | ae100f70e133d9716f984307814af35b4d681bc24aade83461141074d4cf9c22 | c25fbf2a1b291ab8f9a6d9176e3c3a8a5993e35e |
| msg/semigroup-stein-review.md | 全文 | 14169 / 189 | 94b250335bb5cc438093565166215a62e8524348091cb32a412fd30c0ad34b37 | 38533677d54627fdc1169736da072809515431bc |

当前 AGENTS 快照、own ENTRY、input/problem 和 input/README 在本分支 TL 任务起始已全文读取，身份保存在 [TL 作者交接](thermal-localization.md)；此次不是新增一次指南核读。AGENTS2 未打开。

LS 实际采用 LS36、LS39–LS46 及其完整证明/审查的对象和量词。SI 实际采用 SI1/SI27，并核对 signed kernel、全差、镜像平均和全尾。DP 只用有限预测正交观点与 DLR 范围，不用旧 cube/current/IIC 计算；semigroup 只用闭投影形式与自伴谱方法，不用 Stein、零偏、选中时间或 susceptibility 结果。全部这些限制在主审逐项保留。

BS、plane-rank、IF 原主稿和更远的 MMS/Fourier 历史证明没有在本次 NC 独审中新读。所需既有 LS/SI 输入按已读完整主稿及完整正式审查的范围继承；本票没有给这些祖先重授独审票。

## 6. 原始来源、失败与执行计数

NC 独审没有新增外部检索、网页抓取或文献下载。此前本分支为 TL 已读 DSS 原始 PDF https://arxiv.org/pdf/2107.09243 ，确认 v3，读取模型、Theorem 1.1、Corollary 1.3、完整 §2 及推论证明；ADS 原始 PDF https://arxiv.org/pdf/1311.1937 的读取为模型、主定理和 §1.4 的三维最近邻临界连续性适用范围。它们支持这里核查的有限比较和核唯一性接口；没有重新审全部 ADS 随机流长证明。先前 DSS HTML 失败及成功 PDF 的精确回执在 TL 交接保留，不转写成一次 NC 新浏览。

本次有两处显示预算截断：SI 主稿尾段与 LS 主稿中段。补读范围已在上表明确，实际遗漏已全部补齐。无新原文访问失败、无 patch 失败、无数学测试失败，也没有把其他作者记录的成功读取冒认成自己的读取。

**NC 审查新数学程序 = 0；旧 checker 重跑 = 0；模拟 = 0。** 未创建或运行 NC 数学源码/JSON。两例的代数、CLT、CW 相位和形式估计全为解析独审。

本次 NC 的只读元数据 Python 共三次，均经

    uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python

运行，实际 Python **3.12.14**：

1. 读取上表十二个文件，计算 bytes、LF/CR、SHA256、标准 Git blob；
2. 主审全文回读后计算其冻结身份，并再核作者两件未变化；
3. 此交接全文回读后的最终冻结回执，仅核两份审查文件身份。

这些调用只处理字节，不做数学计算；脚本经 stdin 输入，没有生成额外源码或更改旧 pyc。任务衔接时另给 root 回传过 TL 四件的只读元数据，该项属于 TL 作者交接，不算作 NC 数学运行。TL 唯一一次 40146 项 Fraction checker 已在它自己的回执记录，没有在本审查中重复执行。

## 7. 最终处置与剩余缺口

**NC v1 全文接受，零必修修订。** 作者冻结两件保持原样；主审给出完整可复核的每一段推导，不请求作者为文字偏好改写已正确结论。

原模型新增的是：条件于 H2 的正非线性预测余量可以集中到趋零热浴谱，并在无 \(\varepsilon_a\) 速率要求的时间窗口保留全部方差。两项有限模型表明一般铁磁性、有限能量、单调低影响、低阶微观通道及小耗散仍不足以把它送入固定 smooth trace 响应。

当前仍需要原最近邻临界几何的额外信息传递/紧性估计或原 connected 四点严格下界。H2、固定纯幂规范的全实网格原场法则及全部 Schwartz 矩、非 Gaussian、完整 OS/clustering、分离点光滑性及完整有限像 Möbius/SCT 协变均未由这张票关闭。
