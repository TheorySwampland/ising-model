# 第十一批磁场支线交接：空间裁剪比较及其尺度预算

Unit：Ising 3.3.9。作者：`patch_response`。日期：2026-10-09。完整目标仍为本 unit 的 [ENTRY](../ENTRY.md)、[problem](../input/problem.md) 与 [input README](../input/README.md)；本批开始已逐字完整重读三份输入及仓库 `AGENTS.md`，未读 `AGENTS2`。上一发布基线为 `ef5a180ba073b5acfea3b8acfe3cb65e88d3256d`，本次其他 unit 只读来源固定在 `3f4424e14234e47fa5fc8c49252d5959a7e515cd`。

## 1. 冻结成果与结论边界

正文：[work/magnetic-window.md](../work/magnetic-window.md)，**21,184 B / 404 LF**，SHA-256 `d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2`，Git blob `e5f3a966d5af1991c197106e07fd68a62fdf6951`。作者已全文自读并重新逐式推导；指定非作者审查人为 `cycle_scale`，本交接冻结时正式审票另待其独立形成。

新增结果是一个明确比较类的定理，不是原临界磁化的线性定理，也没有证明原四阶正幅度。

对实际有限自由图 F、非负源 w 和每个观察点独立选择的阈值 \(s_x\in[0,A]\)，正文 MW5–MW8 证明

\[
 M_F(h)\le\mathcal U_F^+(h)\le\mathcal U_F^0(h),\qquad
 0\le\mathcal U_F^0(h)-\mathcal U_F^+(h)
 \le h\,[v_F(0)-v_F(Ah)].
\]

\(\mathcal U^0\) 是以真实零场 covariance 估计超过阈值部分的最佳上界；\(\mathcal U^+\) 使用同一实际图上的真实均匀正场 covariance。均匀场基点取 \(hs_x\)，源场仍为 \(hw_y\)。正场 covariance 不随增加 coupling 单调，正文没有使用那种顺序。

有限源的 \(\mathcal U^0\) 只需在实际源权重各层取最小值；此离散化不适用于 covariance 随阈值变化的 \(\mathcal U^+\)。若所有正权重相等，最优值是逐点的两端点最小值。这个计算界可直接接入旧 MS10 的真实响应／首零／四阶证书；旧 Lee–Yang 推论明确没有算作本批新结论。

正文 MW12–MW15 的核心预算是

\[
 \min\{hv,\kappa Wm(Ah)\}\le\mathcal U_F^0(h)
 \le\min\{hv,Wm(Ah)\},\qquad
 \kappa=\frac{v}{A W\max_x\sum_{y:w_y>0}G^F_{xy}}.
\]

证明只需把被移走的线性 covariance 写成 \(R_s\le T Q_s\)，而凹性给出磁化截距 \(I_s\ge m(Ah)Q_s/A\)。\(Q_s\le v/T\) 与其补区间的两种情况给完整结论。任意独立逐点阈值、非负 bounded background 加零场线性余项、这些上界的凸组合，都不能降低这一预算；正文不将其扩大到所有空间或边界方法。

对原固定紧支撑正平台源，这给出一个精确场窗：\(h\le a_f\chi_N^{-3/2}\) 时，对所有实际自由 patch 都有 \(\mathcal U^0=h v\)。这里是上界优化返回原线性上界，绝不是实际 \(M_F(h)=hv\)。规范化场参数为 \(t=h\sqrt{V_N}\)，窗宽 \(a_f\sqrt{V_N}\chi_N^{-3/2}\asymp_f N^{3/2}/\chi_N\)。

正文 MW24–MW31 进一步使用真正平移不变 covariance 的 block convolution 与 Cauchy–Schwarz，证明任意非负 Schwartz 源的全空间 row-tail 一致预算。它保留全 Gaussian 源，不把它换成随 N 变化的有限截断：对给定 \(\eta>0,\epsilon>0\)，同类场窗内所有 \(v_{S,N}\ge\eta V_N\) 的真实自由 patch 都满足 \((1-\epsilon)h v_{S,N}\le\mathcal U^0\le h v_{S,N}\)。外体积和源尾在每个固定 N 先处理，随后才让所有实 N 增长。

若在固定 \(t_0\) 上用该裁剪类取得一个固定比例响应下降，则每个成功尺度都须有 \(\chi_N\ge c N^{3/2}\)。单一 homogeneous comparator 的这一必要性已归属于 336 MC14–MC16；本批新增的是它对逐点裁剪、全 Schwartz 尾部和实际保留方差 patch 的稳定性。没有声称原模型中存在违反该必要条件的尺度，也没有说它足以推出幅度。

## 2. 两份新 peer 来源及完整审票

以下各文件均通过 GitHub plugin 在同一固定 ref 读取，正文实际内容的 UTF-8 字节数、LF、SHA-256 和 Git blob 已单独算出并与工具 blob 对上。其他 unit 没有写入。

| 来源、实际读取范围 | 字节身份 | 采用范围 |
| --- | --- | --- |
| 3.3.6 [batch16-magnetic-crossover-boundary.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch16-magnetic-crossover-boundary.md)，作者 `b16_magnetic`；**正文全部 466 LF**，包括 MC1–MC38、来源表与状态。 | 31,130 B；SHA-256 `dd80873419d373b647ff45be5b98b74cb40cb87406c5a330d121484ceba32cc3`；blob `745d0d18dea06c02dfcb33f90e86835889c09a81`。 | MC14–MC16 的小场下界方向及全尺度必要性提供直接研究前沿；原始 lower input 又在 DCT 原文核对。没有采用 MC24–MC26 所依赖的旧 SD current 半径上界。未读取该稿另一个独立审票，故不声称有本支线的新独立审票。 |
| 3.3.2 [scalar-magnetic-envelope-with-uniform-response.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/scalar-magnetic-envelope-with-uniform-response.md)，作者为该 unit 的 `root` 与 `batch85_current_core`；**canonical 正文全部 600 LF**。 | 36,854 B；SHA-256 `cd33e44cd82542616700c75e53099da74e573e15832f180248a274e3e045780b`；blob `9e1052ee6bc9017dd681b7db35f85f705d8caab0`。 | 读核实际有限 CW 块、正规化后的磁场尾估计、零场双峰极限、独立块 Gaussian 化、共同 envelope 和逐点 response。是纯标量信息不足的校准，不是固定 \(\mathbb Z^3\) 反例，也不是 MW 证明的公理。 |
| 3.3.2 [review-scalar-magnetic-envelope-with-uniform-response.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-scalar-magnetic-envelope-with-uniform-response.md)，审查者该 unit 的 `/root/batch85_global_frontier`；**全部 378 LF**，包括末节最终 canonical 绑定。 | 36,285 B；SHA-256 `a66462dddfd3b58df7a2b96a0d7e82cc89ce83c9ea0838dc789a37f798198648`；blob `b1da1584e4559951e1be8ee9deb8f3a06f8e5401`。 | 完整审票的最终判定为 PASS。前段曾绑定 raw blob `5c52725040db44c87c2220a775a83d6079d319dd`；末节明确重读最终正文并说明首末历史行变化。这里读取和计数的是最终正文与整个审票；没有把其提到的另一个 map 或祖先文件计作我新全文核过。 |

336 的整体新增方向包括：真实磁化 crossing、全尺度必要 susceptibility、原 source local-boundary 证书、方差定义半径以及 current 好域事件的接续。它没有给有界规范 crossing、\(W_Rb_{L_R}/\sqrt{C_R}\) 的有界性或正四阶幅度。MC 局部上界的 provenance 又指向本 unit 更早的 real-response；此既有部分没有重新包装成新来源突破。

332 的实际校准相当强：每个 k-spin 块是有限 pair-Ising complete graph，\(\gamma_k=1+k^{-2/5}\)，没有拿硬锁自旋当有限模型。Hubbard density 的尾控制支付了归一化分母，给均匀真实正场上界；共同 \(\mathfrak m\) 是正权 tanh 的混合。组合 \(k_R\asymp R^{5/2}\)、\(n_R\asymp R^{1/2}\) 后源响应在每个顶点完全一致，row bubble 发散，而 \(\delta_R\asymp R^{-1/2}\) 且实际固定规范磁化趋于线性。本文认可其所证明的有限图范围，不用标题或审票代替构造。其图和 coupling 随尺度改变、稠密分块，并没有给出原格点共同 spatial covariance 与 NN 固定耦合。

上述 peer 文件中的 primary 祖先、MR/LC 审票、SD 证明、其他 unit provenance-only 路径，都不因这里完整读过这三份文件而自动增加一个新全文读票。

## 3. 原始文献：实际取得的范围与较弱正确推论

### Duminil-Copin–Tassion

取得 [arXiv:1502.03050v3 PDF](https://arxiv.org/pdf/1502.03050v3) 与 [同版本 HTML](https://arxiv.org/html/1502.03050v3)。PDF 共 23 页，首页日期 2018-01-23，arXiv 版本标识 2018-01-21；不把 HTML 页面额外生成日期当成论文新版本。

`patch_response` 实际读域：HTML 的 Ising Section 2（2.1–2.6），包括模型与临界定义、GKS/current/backbone 预备、Lemma 2.6 完整 Claims 1–2 证明、2.5 的 modified Simon 证明及结案、Prop 2.3 与 2.6。PDF 又定向核模型/场定义、Prop 2.3、Lemma 2.6 的显示不等式及正场极限说明、完整 2.6/Lemma 2.8；打印页 21–22 的截图实际显示并读过。没有声称逐字完整读取全 23 页，也没有重审其引用的 ABF1987、Aizenman1982 和 backbone 祖先全文。

仅采用 small h 的 \(m_c(h)\ge c h^{1/3}\)。PDF printed p.11 的 Prop 2.3 和 p.21 的 2.6 印为所有正 h，不能照搬大场。p.13 Lemma 2.6 的平方导数所给较弱正确量是

\[
 M M_\beta\ge(1-M^2)/\beta,\qquad
 M_\beta\le J_*M M_h.
\]

于是 \(M^2M_h\ge(1-M^2)/(\beta J_*)\)。在 \(\beta_c\) 取足够小 h 使 \(M\le1/2\)，从零积分 \((M^3)'\) 得所需存在常数下界。p.21 将前一式写成额外因子 2，没有用。场规范由 \(J_{x,g}=h/\beta\) 的 current 定义核对，不采用印刷分母的额外 \(\beta\)。这些限定不产生磁化上界，也不改变 336 必要性。

`root` 还独立定向读取相同 PDF 的 2.1 场规范、Prop 2.3、Lemma 2.6 显示式与完整 2.6/Lemma 2.8，确认小 h 和较弱常数版本。root 没有本轮新全文重核 Lemma 2.6 的 current 证明；其截图调用未给实际图像，所以 root 的记录仅作文本检查。该源范围票与 cycle_scale 对 MW 的指定数学审查分开。

### 其他实际检索／未取得项目

本次针对 inhomogeneous field、total magnetization concavity 与 spatial upper response 的两条公开检索定位了 GHS70 元数据、Ding–Song–Sun [arXiv:2107.09243](https://arxiv.org/abs/2107.09243) 与 Siu 的 [1984 学位论文条目](https://thesis.caltech.edu/3726/)。这三个新检索命中均未在本轮取得并采用新的正文定理；没有从标题推断联合凹性或最优均匀场配置。

新打开 Lebowitz74 的 [author-hosted PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf) 返回读取错误。GHS 的有限 pair-Ising、非负外场 covariance 单调范围沿用此前已证明并审过的 [real-response Section 2](../work/real-response.md)，本轮又在 DCT Lemma 2.8 中读到所需 GHS 形式；不把此次失败标记成新的 Lebowitz 原文审读。没有再次检索 Newman 归一化旧链或重跑旧探针。

## 4. 作者检查与下一步

作者逐式检查了 MW1–MW36。检查重点包括：h 与 t 的归一化、有限图源支持与图顶点区别、正场的 connected covariance、每个观察点可独立取阈值、有限层最优化仅限 \(\mathcal U^0\)、零场图单调与正场 field 单调的区别、真实自由 patch 自己的 v、Gaussian 无限源的固定 N 尾部、以及 \(\epsilon\eta V_N\) 转成 \(\epsilon v_{S,N}\) 的方向。MW11 已还原成 raw h 与 own-variance 首零后核过系数。

新代码运行仅为 UTF-8 身份与文内静态检查，没有新增浮点实验或旧枚举复跑。本分支只写这份交接和 [新正文](../work/magnetic-window.md)，不改旧稿、README 或其他 agent 成果，不提交或发布。

值得继续的空间输入是 actual \(\Gamma^S_{A_Nt_0/\sqrt{V_N}}\) 或一个不属于该零场裁剪类的非线性边界估计。MW7 支付这种加强可能获得的最大改善；单独知道 covariance 少了一块仍不足以取代完整上界的截距与剩余项。所有本 unit 的全实网格、固定纯幂规范化、全 Schwartz 场律与混合矩、非高斯性、OS/clustering 和完整共形协变目标继续保留。
