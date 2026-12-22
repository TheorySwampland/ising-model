# 第三十二批：真实普通随机游走障碍下，确定窗口的原始匹配证书统一退零

日期：2026-10-12 UTC。Unit：**Ising 3.3.10**。完整原始问题：**OPEN**。

本批将 MCD 的确定性障碍基数上界接到真实 ordinary random-interlacement 避免律上。在一项明确且尚未证明的方差幅度假设下，证明：即使按尺度确定性地优化居中立方窗或欧氏球窗的半径，原始 vacuum / fresh 删图 FK 最小奇簇匹配证书的归一化期望仍趋于零。完整证明见 [RWM 主稿](../work/random-window-matching-decay.md)，唯一 [非贡献者独审](../msg/batch32-random-window-matching-review.md) 为 scoped PASS，无数学 R1；两位形成作者已各自实际完整接收。

## 1. 准确对象、额外前提与结论

保留原三维零场、单位最近邻耦合 Ising 的固定有限临界逆温度及 free-exhaustion 状态。每个实数 \(R\ge1\) 使用完整源
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
U_R=\sum_xw_R(x)\sigma_x,\qquad V_R=\langle U_R^2\rangle,\qquad W_R=\sum_xw_R(x).
\]
普通 walk 的每条有向最近邻边跳率为一，Green 核为 \(g=(-\Delta)^{-1}\)。独立障碍采用实际有限集合避免律
\[
P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)}.
\]
这一定标保留原 out-flux 强度，容量定义只用非负概率 charge。

对有限障碍 \(O\)，删除全部 incident bonds，令 \(H(O)=E\setminus K(O)\)。证书 \(\mathcal C(O;w_R)\) 抽取原完整图的无源 vacuum，并以其真边际标签 \(A=\partial(\eta\cap K(O))\) 配上独立 fresh free FK–Ising 法 \(\varphi_{H(O)}\)。全部 \(A\)-奇簇均参与最小 perfect matching，包括零源质量簇；簇质量来自同一 retained source \(w_R\mathbf1_{O^c}\)。源没有改变这两个抽样 law 或其归一化。[MCD30](../work/matching-certificate-decay.md) 已给出
\[
0\le\mathcal C(O;w_R)
\le\min\left\{V_R,\frac{C_{\beta_c}W_R^2}{1+|O|^{2/3}}\right\},
\qquad\mathcal C(\varnothing;w_R)=0.
\]

**本批的额外假设**是存在固定 \(a_0>0,\ R_0<\infty,\ 1\le q<4/3\)，使全部实数 \(R\ge R_0\) 都有
\[
V_R\ge a_0R^{6-q}.
\]
这里的 \(q\) 是幅度假设中的指数，不是 FK 的参数。\(q=1\) 包含额外 \(V_R\ge a_0R^5\) 的分支；本批没有建立这项或其他许可 \(q\) 的下界。

记 \(Q_N=\{x:|x|_\infty\le N\}\)、\(B_N=\{x:|x|_2\le N\}\)，半径 \(N\ge1\) 可取任意实数，中心固定为原点。RWM5 证明，对每个固定 \(\alpha>0\)，
\[
\boxed{\quad
\lim_{R\to\infty,\ R\ {\rm real}}
\max_{A\in\{Q,B\}}\sup_{N\ge1}
\frac{E_{\mathcal O}\mathcal C(\mathcal O^{\alpha/R}\cap A_N;w_R)}{V_R}=0.
\quad}
\]
上确界位于障碍期望之外。半径可以随 \(R\) 确定性变化；没有交换为样本最大值的期望。被冻结并受审的主结论没有加入全部平移的上确界、有限窗口并集、任意形状或自适应选窗。

## 2. 本批实际支付的容量和范围估计

RWM6–11 从普通 walk 的 Fourier heat 核与有限 equilibrium 重构
\[
cN\le\operatorname{cap}_g(A_N)\le CN
\]
及嵌套有限集合的精确壳差
\[
\operatorname{cap}_g(G)-\operatorname{cap}_g(F)
=\sum_x e_G(x)P_x(H_F=\infty),\qquad F\subset G.
\]
容量上界由 tent cutoff 的 Fourier Cauchy–Schwarz 得到；下界用 uniform charge、热半群的 \(\ell^2\) 收缩与对角 heat bound。没有借用 Green 空间主项、精确容量缩放常数或另一个未经证明的变分等价。

薄壳是新的实际几何输入。RWM12–17 用独立坐标在时间 \(8s^2\) 的二、四阶矩和 maximal bound，得到至少 \(12^{-3}\) 的统一进入内窗概率；整数距离层 \(s,102s,\ldots\) 无最近邻 overshoot，可逐层使用 strong Markov。欧氏球通过明确的平方距离估计处理。于是存在 \(\eta>0\)，对两族、全部实数 \(N\ge4\) 和 \(0<\varepsilon\le1/2\)，
\[
0\le\operatorname{cap}_g(A_N)-\operatorname{cap}_g(A_{(1-\varepsilon)N})
\le CN(\varepsilon+N^{-1})^\eta .
\]

范围估计使用固定参数 \(3q/2<r<b<2\)。令
\[
m_N=\lfloor N^b\rfloor,\qquad
\ell_N=\lfloor N^{b-r}/2\rfloor,\qquad
b_N(\varepsilon)=\min\left\{1,\frac{m_N}{\varepsilon^2N^2}
+(m_N+1)\varrho^{\ell_N-1}\right\},
\]
其中 \(0<\varrho<1\) 为普通嵌入 walk 的返回概率，公式用于充分大的 \(N\)。从任一 inner-window 起点出发，前 \(m_N\) 步留在 outer window 并访问至少 \(N^r\) 个点的概率至少 \(1-b_N(\varepsilon)\)。第一坏项是 early-exit 的 maximal bound，第二项是每点总 local time 的几何尾与有限首次访问时刻的 union bound。对每个固定 \(\varepsilon>0\)，
\[
\sup_{N\ge M}b_N(\varepsilon)\longrightarrow0.
\]
这支付了真实高概率范围，没有用范围均值替代概率，也没有假定不同点的 local times 独立。

## 3. 真实 Poisson 轨迹与统一半径优化

在固定 \(u,N,\varepsilon,m_N\) 后，选足够大的有限外盒 \(U\)。从各点以强度 \(u\,d_U^{\rm out}(x)\) 发出真实 killed walks。[NCO22](../work/native-capacity-next.md) 的原有限 out-flux 构造及本稿重构给出：hit \(F\) 的轨迹数均值严格为 \(u\operatorname{cap}_{g_U}(F)\)。首次 hit inner window 后用 strong Markov；外盒足够大保证随后 \(m_N\) 步不会先遭外盒 killing。good 轨迹数经真正 Poisson thinning 获得下界。

只在这些参数固定后令 \(U\uparrow\mathbb Z^3\)。固定窗口的全部避免概率通过 inclusion–exclusion 决定有限 binary law，因而 RWM26 在实际 obstacle marginal 下给出
\[
\begin{aligned}
P(0<|\mathcal O^u\cap A_N|<N^r)
&\le e^{-u\operatorname{cap}(A_{(1-\varepsilon)N})(1-b_N)}
-e^{-u\operatorname{cap}(A_N)},\\
P(|\mathcal O^u\cap A_N|<N^r)
&\le e^{-u\operatorname{cap}(A_{(1-\varepsilon)N})(1-b_N)} .
\end{aligned}
\]
第二行保留空障碍；第一行的差用于中尺度，不能将其替换成单独 no-good 概率后仍声称同样结论。没有构造新的全轨迹极限过程。

由 \(W_R\le CR^3\) 与额外幅度前提，证书除以 \(V_R\) 有递减上包络
\[
\Phi_R(v)=\min\{1,K_0R^q/(1+v^{2/3})\},\qquad \Phi_R(0)=1.
\]
真实空障碍的证书仍为零。固定 \(0<\delta<1<T<\infty\) 后，三个半径范围分别支付：

| 确定半径范围 | 实际使用的估计 | \(R\to\infty\) 后的统一费用 |
|---|---|---|
| \(1\le N\le\delta R\) | 空障碍证书为零；hit 概率至多 \(u_R\operatorname{cap}(A_N)\) | \(C\alpha\delta\) |
| \(\delta R<N<TR\) | 正而小的 trace 概率差、薄壳界、均匀 \(b_N\to0\)、\(R^qN^{-2r/3}\) | \(C\alpha T\varepsilon^\eta\) |
| \(N\ge TR\) | 在同一实际 obstacle subset 下比较 \(\Phi_R(|O_N|)\le\Phi_R(|O_{TR}|)\)，用半径 \(TR/2\) 的 good-hit 界 | \(e^{-c\alpha T}\) |

大窗口比较只用上包络的递减性；实际 matching certificate 没有被假定随删除集合单调。因 \(q-2r/3<0\)，全部大基数余项趋零。先沿全部实数 \(R\to\infty\)，再 \(\varepsilon\downarrow0\)、\(\delta\downarrow0\)、\(T\uparrow\infty\)，完成统一结论。

## 4. 对原题的贡献和保留的缺口

本批在额外幅度前提下排除了这两确定窗口族的 averaged raw 最小匹配证书给出固定正比例。真实 retained covariance loss 可以大于这个下证书；因此证书退零没有支付真实响应上界，也没有排除原问题所需的宏观正响应。

尚待证明的任务包括 RWM4 的方差幅度、原 native/相关障碍下的正宏观 retained response，以及固定纯幂全实网格场极限、全部 Schwartz 混合矩、非高斯性、完整 scalar OS/聚类和完整 Möbius/SCT 协变。\(q=4/3\) 的端点不在本证明中；参数区间关闭不代表端点命题被否定。逐边实际恢复费用和修改后的可观测量也没有被本批的衰减上界统一排除。

## 5. 唯一审查、来源与真实发布边界

形成作者是 /root 与 /root/batch24_integration。唯一非贡献者 reviewer /root/batch25_integration 实际完整审查初冻 Sections 1–8、RWM1–RWM32 及所有未编号论证；其审票为 **26,345 B / 186 LF**，blob **1337c0916d7813da43c95fcd3bd865a6f088be29**，SHA256 **edcebe1f484b8810a15ab922dd6efb90e5e2c42530a11bb47b23b2b8b157001a**。两作者各自实际全文读取全部审票与 169-LF handoff；/root/batch24_integration 的读后接收时间为 20:12:11 UTC，root 为 20:12:30 UTC。这些接收与整合均为零新增数学票。

主稿初冻 **28,311 B / 374 LF**，blob **a9c728d00c2eb822c4a28bdbf9acb19e60954344**；最终 canonical **29,528 B / 374 LF**，blob **2638515d74b36dd7f67c2e896dd1945b41756339**。只有 LF3、371 两处状态段变化，严格逆替可逐字节恢复受审初冻；数学与审票均未改。[来源账](../input/batch32-source.json)永久保留完整 SHA256、两处 exact old/new、贡献者与 reviewer 各自真实读域；[采用范围](../msg/review-batch32-scope.md)约束最终采用。

直接数学来源只有原 [NCO22](../work/native-capacity-next.md) 的普通避免律／有限 equilibrium／out-flux passage 和 [MCD30](../work/matching-certificate-decay.md) 的实际证书及确定有限障碍上界。审者另有对 PM36 的有界来源核对；它不变成本稿作者的新全文阅读。初冻后只读 peer 更新限于已固定的导航／报告，不作 RWM 前提或新票；第 33 批及后续数学未采用。

上一批真实发布是 [31 的回执](publication-batch-31.json)：commit **0acc2201db77f7135287e407847aa3467cb3b3fb**，19:46:16 UTC 提交、19:46:27 UTC main 精确回读。本报告不预记第 32 批 commit、远端回读或 Forum 发帖。所有其他 unit 与共享路径保持只读；原题 **OPEN**。

## 6. 发布前的新只读来源更新（不改 RWM 初冻）

root 在后续 fresh main 2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc 完整读取了同伴 3.3.8 的 [UG41 报告](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-41.md)。该报告给出更广的最小匹配退零声明：对所有 canonical free spanning 删图与所有有限偶标记，在 fresh FK 期望外取上确界；原 Gaussian 由两个已列源比值趋零满足条件，不需要本批额外的方差纯幂幅度。报告仍明确区分最小匹配下证书和实际上层 merger 响应。

这项新摄取的准确层级是完整报告；UG 主稿、独审及其与本 unit 原始 C 的完整对应正在下一研究批核验。它不替换 RWM 的实际证明、不扩大冻结 RWM5 的量词、不增加审票。本批保存其独立的 ordinary-walk 薄壳与真实 range 推导；后续研究按核验后的更广结果调整路线，不把已有同伴结论当成本 unit 的新发现。
