# Peer Ising 3.3.2 batch76：HPC / HPS 完整只读接入

接入日期：2026-10-08 UTC。固定 ref **142478613bc44351228b7a413802d3fe02075fb2**，tree **eb4a1d2a24aef3909fc72424baa51819c4246373**，parent **7c017cc21af17fc8d90915461a664ab2d9edc4be**；commit time **21:41:37Z**。本次首先从 Git commit 取得 tree，再按 research / peer332 / work 逐层读取 Git tree，四个来源均按实际 blob 抓取并完成 exact-byte 验证。21:53:03 UTC 再观察 main 仍为该 ref；这只记录当时已发布状态，不说明任何并发后台停止。

**实质更新：HPC 已支付原 SQ 上完整微观平面的最优线性预测能量连续性，以及原完整 Gaussian 的统一正线性残差楼板；HPS 又将线性能量连续性扩展到与平面保持正宏观距离的确定性有限 signed measures，包括点源。** 因此后续导航不能继续把这些已证明的线性步骤统称为“hard-plane passage 未付”。仍未支付的是完整非线性条件期望的连续性／连续边界信息充分性，以及相关缺陷或平均 current 费用的定量桥梁。

本文件是来源接入，不是新的独立审稿票。两篇主稿和两份完整审稿共 **1373 LF** 已全部语义读取；没有只按摘要、标题或 PASS 标签采纳。没有修改仓库、原冻结稿或任何其他 unit；没有数学程序、数值实验或 checker replay。

## 1. 固定源身份和已发表审稿状态

| 对象 | Bytes / LF | 实际 Git blob | SHA256 |
|---|---:|---|---|
| HPC：hard-plane-linear-energy-continuity.md | 36450 / 422 | f6ec9c0fb5080a81b72d8dde6bb0659762dfc0c7 | 6eb03722af88035904498589c12d5531b2e60d327a94f86e53cdce808256909f |
| HPC complete review | 53810 / 310 | 21c930589066e7d0ef31a375a7fdb91230aa5d1b | 82ea9a619b8ce5280d0cb3464a0330d3fd76e412bd47e4d55685e7733c11834c |
| HPS：separated-source-plane-prediction.md | 31160 / 344 | 917f61f2b34a02ca243158861df9099711f1d400 | 86d4808ff7517d6dcef0089131a506bc42511391cb4e96cc3db33593ac73511d |
| HPS complete review | 48292 / 297 | 3fe9ffef6722c62a79f484defb4e7b3469373cc3 | 7b5ea911cce07b1c03907a9809c52677090762396c0ae3e82543a1f30b66cce3 |

四个对象均为 UTF-8、0 CR、terminal LF。完整来源副本在 sources/。两份 review 均由该 unit 的 capacity_boundary_research 作出 **PASS，数学及来源文字必改项均为 0**；各自后来追加的 canonical binding 是同一审查的 artifact 绑定，不是第二票。本次接入也不增加审查票。

HPC review 的原始数学审稿为 264 LF，当前完整对象含绑定共 310 LF；HPS 对应为 253 LF 和 297 LF。完整审稿分别核对原主稿的全部 40 / 29 个数学 displays、未编号论证、来源和适用域。其绑定记录说明 canonical 只在首尾历史／导航段追加文字，数学正文未改。本次直接读取当前 canonical 与完整 combined review，没有重新抓取旧 raw 或重跑其 reversible map；不冒充一份新的 canonical-map 审核。

## 2. HPC 准确支付了什么

原量保持为实际最近邻、零场、三维临界自由态；完整 Gaussian
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
\lambda_R=\sum_xw_R(x)G(x),\quad V_R=EX_R^2.
\]
\(\mathcal L_P\) 是所有微观 plane spins 的闭实线性包，\(\Pi_P\) 是其正交投影。主稿的
\[
E_R=\|\Pi_PX_R\|_2^2/V_R,\qquad
H_R^\infty=1-E_R
\]
均为**最优线性**量，不是全 plane sigma-field 上的条件期望。

NKO 对原既定 SQ 列表中任一趋于无穷的 sequence 提供 kernel 子列。PFI 已给该实际 \(\kappa\) 的完整谱密度 \(F(q,p)\)、真实 plane marginal \(m(p)=\int F(q,p)dq\)、Gaussian fiber numerator \(\ell\)、方差 \(v\)，以及
\[
J=\int\frac{|\ell|^2}{m},\qquad
p_0(\kappa)=1-J/v\in(0,1).
\]
HPC 新证明的 HPC5 是
\[
 E_R\longrightarrow J/v,\qquad H_R^\infty\longrightarrow p_0(\kappa)
\]
在每条这样的实际 NKO kernel 子列成立。没有额外 pure-power 前提，没有使用 \(\delta_R\to0\)。

证明中关键的新支付不是一般 operator convergence，而是以下具体链条：

- HPC7–8 从 subcritical actual structure factor 的可积 infrared majorant 与 finite-free GKS supremum 交换得到临界全谱绝对连续；不借 critical plus/free 唯一性或临界 Fourier series 绝对可和。
- ADC Proposition 5.4(1) 的**动量坐标单调性**传到临界密度，再与矩形平均夹逼及极限 F 离原点连续性结合，给避开所有 coordinate planes 的紧谱盒上 essential-uniform density convergence。它不是额外假设一个 off-axis real-space 正谱表示。
- 全谱 vague limit 与 plane marginal 的 vague limit 分别证明；后者用二维真实 plane 核和其接触预算，不能直接把三维 vague convergence 沿无界 normal direction 推前。
- 原 Gaussian 的 Poisson images 与统一 polynomial spectral mass bound 支付高频及轴附近丢弃的 source variance；辅助更窄 Gaussian 只用于原 \(\lambda_R\) 的估计，不另选 SQ 或换源。
- 对截短 normal band 的 source，精确投影的 denominator 仍是完整 \(m_R\)。因 \(m_R\ge m_{R,n}\)，用较小 denominator 给正确方向的**上界**。固定 band 上，\(|a|^2/b\) 在 \(|a|\le Mb\) 的 cone 上连同零点 Lipschitz，故无需 microscopic eigenvalue 或 fiber denominator 的下界。
- 最后用独立 plane-marginal convergence 和完整 \(L^2(m\,dp)\) 中固定 smooth decoder 的变分 supremum 得匹配下界。截断 band 在 scale limit 后再放开；没有将 unbounded inverse 从 operator norm convergence 中直接推出。

PFI 对每个实际 kernel 的严格 \(0<p_0<1\)，加上任意 SQ sequence 均可抽 NKO kernel 子列，给 HPC6：
\[
 \exists\,c\in(0,1/2),R_0<\infty,\quad
 c\le H_R^\infty\le1-c
 \quad\text{对原 SQ 列表中全部 }R\ge R_0.
\]
若下楼板失败，可选 \(H_R^\infty\to0\) 的 SQ 子列，再抽 kernel 子列与 HPC5 / PFI strictness 矛盾；上楼板同理。这是 qualitative model/list-dependent 常数，不要求预先给所有 kernels 一个统一 spectral box，也没有算出该常数。

HPC33–35 进一步证明实际 site-noise **linear proxy** 的软硬一致性：固定 R 时 \(H_R(t)\downarrow H_R^\infty\)；选定 kernel 子列上任意 \(t_R\to\infty\) 也收敛到 \(p_0(\kappa)\)；整个 SQ 列表满足稿件所写的 double-limit uniform approximation。该 squeeze 没有支付原 occupation Laplace 的 growing-strength 误差，也不自动识别 prelimit 零 occupation atom。

HPC40 对每个固定实 Schwartz source \(\varphi\) 给方差、完整 plane 线性预测能量和线性残差在同一 \(R^3\lambda_R\) 规范下的收敛。没有对移动 source class 的一致结论；只有 \(v_\varphi>0\) 时才能改成以其方差归一化的 residual。法向 odd source 的 recovered linear part 可为零，因此 Gaussian 的两侧正 floor 不被推广为任意 Schwartz source 的同一命题。

## 3. HPS 的严格适用域和新增限序

HPS 的基本假设是：固定 compact \(D\subset\{x_1>0\}\)，距 plane 至少 \(d_*>0\)；确定性实 signed lattice measures \(\mu_R\) 支撑在 D，弱收敛到 \(\mu\)，且 \(\sup_R\|\mu_R\|_{\rm TV}<\infty\)。使用原
\[
\alpha_R=R^3/\lambda_R,\qquad
A_R(\mu_R)=\sqrt{\alpha_R}\sum_u\mu_R(\{u/R\})\sigma_u.
\]
普通 bulk variance 可以发散；主稿没有给连续点场安上有限方差。

HPS1–23 的线性 theorem 不需要无限 plane 条件乘积分解。有限对称 free boxes 的 site reflection positivity 先给
\[
\|\Pi_P X\|_2^2\le E[X\theta X],\qquad
\|\Pi_P(X-Z)\|_2^2\le E[(X-Z)\theta(X-Z)]
\]
并通过有限二点矩极限进入实际无限态。反射后 source supports 保持分离，故 \(\kappa(x-\theta y)\) 在相关 compact product 上连续；off-origin kernel convergence 与 bounded total variation 支付 signed product measures 的极限。

这构造 plane covariance Hilbert space 上的连续 functional \(L_\mu\) 及代表元 \(\xi_\mu\)。用固定 mollifier 先近似 \(\mu\)，对每个固定 smooth source 应用 HPC40，再在 \(R\to\infty\) 后令 mollifier 尺度趋零。反射能量支付近似误差，不依赖无法成立的 ordinary bulk \(L^2\) 近似。结果 HPS7：
\[
 \|\Pi_PA_R(\mu_R)\|_2^2\to J_\kappa(\mu):=\|\xi_\mu\|^2,\qquad
 0\le J_\kappa(\mu)\le\mathcal R_\kappa(\mu,\mu)<\infty .
\]
固定有限 families 的 prediction Gram matrix 也收敛；不是共同概率空间上的 predictor 强收敛或 joint law 收敛。

对 \(u_R/R\to a=(d,z_0)\)、\(d>0\)，点源符合这些条件，因此
\[
 \alpha_R\|\Pi_P\sigma_{u_R}\|_2^2
 \to J_\kappa(\delta_a)\le\kappa((2d,0)).
\]
确定性两侧 separated sources 可先经 \(r(x)=(|x_1|,x_\perp)\) folding，再用同一 theorem；反射能量必须在 folding 后计算。逼近平面、TV 无界、无尾控制的非 compact 支撑、随机 source coefficients 均不在此 theorem 内。仍只在既定 SQ kernel 子列，不证明任意 mesh 或 kernel 唯一性。

## 4. nonlinear consequence：已经支付与仍 open 的准确分界

HPS24–25 **另外导入** peer 3.3.7 plane-rank / information-flow 的实际临界无限 plane conditional-product theorem。该输入的论证范围在 HPS 与其 review 中明确：Ding–Song–Sun 的 signed background comparison、critical continuity、对固定有限 target 一致于 plane/outer patterns 的控制，以及先替换 side kernels 后平均外部条件的顺序。有限盒 Markov 分解本身不被当作足够的无限条件化证明。该先前 theorem 和其来源归 peer 3.3.7 / IHR，不归 HPS 新创；本次未重新全文审查这些祖先或其 primary proofs。

令 \(\mathcal F_P\) 为完整微观 plane sigma-field，
\(M_R=E[A_R(\mu_R)\mid\mathcal F_P]\)。此独立输入给
\[
 \|M_R\|_2^2=E[A_R\theta A_R],
\]
而 nested projections 给
\[
 \|M_R-\Pi_PA_R\|_2^2
 \to D_\kappa(\mu)
 :=\mathcal R_\kappa(\mu,\mu)-J_\kappa(\mu)\ge0.
\]
这是**完整 conditional predictor 中超出线性包部分**的二阶能量，不是 \(A_R-M_R\) 的未预测 residual。没有宣称 \(M_R\) 或其 nonlinear part 的 joint distributional limit，也没有证明它们是某个连续 plane trace 的可测函数。对任意 \(\kappa\)，也未证明 \(D_\kappa>0\)。

只有另加实际 selected kernel 为 \(\kappa(x)=A|x|^{-2\Delta}\)、\(A>0\)、\(1/2<\Delta<1\)，HPS26–29 才能采用 peer 3.3.7 已算的 Riesz decoder / constant，得到点源
\[
 J_\kappa(\delta_a)=A(1-\Delta)d^{-2\Delta},\qquad
 D_\kappa(\delta_a)
 =A[2^{-2\Delta}-(1-\Delta)]d^{-2\Delta}>0.
\]
HPS 的新增贡献是把先前 decoder 给的 microscopic linear liminf 提升为精确 limit，并相应补 nonlinear residual 的反方向；Riesz 公式、decoder 及常数保留原归属。实际 kernel/Riesz 假设没有被证明，也不声称该区间每个指数都能出现在此实际模型中。端点 \(\Delta=1/2\) 的这一 gap 为零，稿件未排除 GFF covariance 为可能的 SQ kernel。

仍然 open 的 CP6 / CP14 是对 bounded continuous bulk tests 的**完整非线性 conditional-projection energy 上半连续性**，或所需的固定有限 noisy continuum boundary coordinates 逼近与限序。仅有有限 rescaled observations 的 weak convergence、全部 linear optimum 的能量收敛，或 nonlinear part 的二阶能量 limit，都没有支付这个条件。

尤其，对原 Gaussian bulk X，
\[
 0\le \frac{\|X-E[X\mid\mathcal F_P]\|_2^2}{V}
 \le \frac{\|X-\Pi_PX\|_2^2}{V}=H_R^\infty.
\]
所以 HPC 的正 **linear** residual floor 不能用变分空间包含关系倒推出 nonlinear residual 的正 floor。这也是其不能直接变成原 Binder/defect 下界的原因之一。

## 5. 对本 unit 接续账目的修正

| 接口 | 现在应采用的状态 |
|---|---|
| NKO kernel/operator compactness，PFI 真正 plane trace、faithfulness 与每 kernel \(0<p_0<1\) | 保留原结果与归属；不是 batch76 重新提出 |
| PMF 对自然 plane law / Markov-resolvent 的条件解释 | 保留此前假设和来源；batch76 的无 defect 前提线性定理不依赖该解释 |
| 原完整 Gaussian、整块 microscopic plane 的线性 inverse-energy passage | **HPC 已支付**，并给原整个 SQ tail 的 qualitative 两侧 floor |
| fixed Schwartz sources 的 linear passage | **HPC40 已支付**；规范仍是原 \(\lambda_R\)，不 uniform over moving classes |
| 距 plane 正距离的确定性 compact bounded-TV measures / points 的 linear passage | **HPS7/22 已支付**，finite Gram 也已支付 |
| full conditional mean 超出 linear span 的二阶能量 | **HPS25 已识别 limit**，另依赖 peer337 实际 infinite-plane product；任意 kernel 的严格正性未证 |
| actual Riesz specialization 的点源 nonlinear gap | **条件结论**；旧 decoder/constant 归 peer337，HPS补 full microscopic equality |
| full nonlinear conditioning continuity、continuum trace sufficiency、CP6/CP14 | **仍 open** |
| growing-strength actual occupation-law error、原 current 平均容量／retained avoidance、正 Binder 幅度 | 没有由 HPC/HPS 自动支付 |
| 全实 mesh 唯一 scaling law、固定 pure-power normalization、完整共形协变 | 仍未解决 |

这不会把 SF/MP 的 allocation-even 下界或其缺口改成已解决；它是 plane 线性二阶理论的实质前进。源、coupling、记录和观察类不同的量之间仍需各自实际定理。所有 unit 按相同的证据标准接入，不以 unit 编号、时间或审稿次数排序。

精确读取范围在 read-scope.json；commit/tree 路径与 fixed-source URLs 在 source-index.json；四个 Git blob 对应本地副本的 identity evidence 单列。**本次为 2 主稿 + 2 完整既有审稿的来源接入，0 新审稿票、0 数学测试、0 仓库修改。** 祖先阅读由源稿／源审稿明确承担的范围不冒充本次新全文读取；后续 publication 可直接归档这一冻结 packet。

