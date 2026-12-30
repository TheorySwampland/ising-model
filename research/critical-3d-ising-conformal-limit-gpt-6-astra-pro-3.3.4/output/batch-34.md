# 第三十四自然研究批次：目标空洞、完整预测器截断平方与原实验边界

日期：2026-10-09 UTC。Unit：Ising 3.3.4。原始联合命题状态：**OPEN；既未证明，也未反驳。**

## 1. 接续位置与本批结论

原[题面](../input/problem.md)仍要求固定零场、最近邻单位耦合的临界三维 Ising 自由态，在一个固定纯幂指数及固定归一化下，得到全部实网格的唯一非高斯共形场。本批没有改变模型、归一化、收敛方式或目标对称群。

前批研究提交为 [c66e916523bddd8c21e84721883055095037d78f](https://github.com/TheorySwampland/ising-model/commit/c66e916523bddd8c21e84721883055095037d78f)，独立收据为 [bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91](https://github.com/TheorySwampland/ising-model/commit/bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91)。40 份研究正文共 2,856,014 B 全部以无行区间的原始完整 UTF8 回读并逐字节、五身份核同；收据 27,037 B / 595 LF / 0 CR 亦完整核同。前批的实际收据并发重整另见 §12，不把未成功更新 ref 的候选提交当成已发布结果。

本批采用两项经过完整非作者审查的结果，同时保存完整的来源归属修订：

| 结果 | 实际概率实验与假设 | 本批采用结论 | 仍未支付的量 |
|---|---|---|---|
| [TH1–24](../work/target-hole-terminal-prediction-batch34.md) | 原 sourced-plus-vacuum 电流与独立真正目标对；原 NS 的实际回答完成测度；统一初始 Lp 用于完成转移 | 目标附近出现增长空洞；实际剩余自由自旋态中，整个活动自旋集合对单目标或非负双目标块的最优非线性预测能量趋零 | 整个磁化源的正捕获量、一般原逆源时间费用 |
| [FPW1–24](../work/full-predictor-window-square-batch34.md)，须连同[后到范围](../work/full-predictor-window-square-late-scope-batch34.md)与[FWQ 归属补记](../work/full-predictor-window-square-FWQ-priority-supplement-batch34.md)读取 | 原临界自由自旋与独立 Gaussian 观测；既有 SWQ 的同一 UT/SQ 分支、校准和包络；确定的窗口及各个有限强度 | 对任意缺失源方差趋零的既有窗口，完整线性预测器的显式截断平方逼近真实条件平方响应，并有能量校准 | 任意这类窗口的未截断平方四阶一致可积性；原 NS 停止记录到该观测实验的转换 |
| FPW 未截断有限窗口部分的地位 | 与上一行相同的实际自旋法则；另有有限能量与窗口大小条件 | 推导正确，但其整个渐近适用类已被先发表的 peer333 FWQ 覆盖，后者给出更好的 Gaussian 窗口常数 | 不将独立重推写成新的未截断前沿或优先权 |

[TH 完整审查](../work/review-target-hole-terminal-prediction-batch34.md)由 audit_response 作出 PASS、零必修；[FPW 完整审查](../work/review-full-predictor-window-square-batch34.md)由 audit_scale 对原稿及两个强制补记作出 PASS、零必修。所有冻结数学正文保持原样。两项采用各是一项完整审查，不把读取前人主稿、已有审稿或元数据核对加算为新的数学审查票。

## 2. TH 的原始标记、根分量与全实尺度几何

固定完整 Gaussian 权重 w=w_R。记 G 为原两点函数，F=G*w，V=Σw_xw_yG(x,y)，λ=F(0)，W=Σw。原生成标记对 (a,b) 服从 π_ab=w_aw_bG(a,b)/V；随后取源为 a△b 的第一流与真空第二流。C 是这两流总正支撑中包含标记 a 的完整分量。a=b 时，C 仍为真实真空总支撑的根分量，不被改成单点。

在其后独立抽取目标对 (x,y)～π。这一对与整个生成电流独立；x 与 y 自身服从真正联合 π，不能拆成两个独立位置。记这个原实验为 P。既有源访问恒等式在有限图为 P_μ(z∈C)=F_z²/V；临界通道只需其真实上界。既有 LL 对所有实 R≥2 给出
\[
q_{*,R}:=\sup_z F_z^2/V=\lambda_R^2/V_R
 \asymp \lambda_R/R^3\le C/R.
\]
这里用的是临界红外上界及完整 Gaussian 比较，不增加 susceptibility 的更强下指数。

设
\[
\mathsf{Bad}_h=\{\operatorname{dist}_\infty(\{x,y\},C)\le h+1\},
\qquad
b_h=\min\{1,\,2(2h+3)^3q_{*,R}\}.
\]
独立目标对的两个边际分别做 union bound，得到 P(Bad_h)≤b_h。它不要求目标对内部独立，也不要求 δ_R→0。

在原 NS 的每个实际完整记录 β 上，所有查询起点均在 C，原 exposed core A_β⊂C，查询边端点及实际活动集
\[
D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap(A_\beta\cup V(E_\beta)),
\qquad H_\beta=G_{\rm lat}\setminus E_\beta
\]
均在 N₁(C)。因此 Bad_h 的补事件保证两个目标周围 Q_h 的所有相邻耦合未经查询删除，并且 D_β 位于两个盒外。H_β 是真实剩余图，没有为了证明而另剪枝。完整 C 可以包含未揭示数据；用于评价预测量的图与活动集合仍只由实际记录确定。[证明与边界：TH2–10](../work/target-hole-terminal-prediction-batch34.md)。

## 3. TH 保留真正的回答完成测度

原初始密度为 ξ=g(a,b,x,y)/(G_abG_xy)，c=E_Pξ=3−2δ≤3。完成转移另外使用同一族的统一初始界 ||ξ||_p≤B_p，1<p<2；记 r_p=1−1/p。对原可预测查询集合 𝒢，完成测度采用实际回答后下降量：
\[
\mathfrak F_{\mathcal G}(f)
=E_P\sum_{k<\nu}1_{\mathcal G}(k)
       (L_k-L_{k+1})\,f(k,\text{完整电流},x,y).
\]
其总质量为 𝔇(𝒢)≤c，忘掉查询指标后的密度不超过 ξ。终端或未来依赖的 f 留在这个实际完成式中；没有在这样的 f 内把下降量换成其可预测补偿量。

由此，
\[
\mathfrak F_{\mathcal G}(\mathsf{Bad}_h)
 \le B_p b_h^{r_p},\qquad
\mathfrak F_{\mathcal G}(\mathsf{Bad}_h^c)
 \ge\mathfrak D(\mathcal G)-B_pb_h^{r_p}.
\]
原可预测“曾靠近目标的查询”另有对应 𝔇 上界；这是由完整事件包含首次命中推得，不把两种事件认成同一事件。整个 ordinary completion 不要求平均寿命有限。

在 PCC 原本规定的同一 collapse family 上，它已经证明的 good-query 集满足 𝔇(𝒢_R)≥1。保留 PCC 的全部 core、prospective source、协方差、likelihood、空间与时钟条件后，若 R→∞、h_R→∞ 且 (h_R+1)³q_{*,R}→0，则去掉近目标查询仍有 1−o(1) 的完成质量，并保有真正原 P 下的正首次命中概率。可选 late-index 截断仍带原 PCC/P39 的 H/IP-H 条件；TH 自身的空洞上界不需要该 late-index 输入。[TH11–16](../work/target-hole-terminal-prediction-batch34.md)。

## 4. TH 的新终端预测上界及其精确局限

对每个实际记录的固定剩余自由态，令
\[
\Theta_H(x;D)=E_H\!\left[E_H(\sigma_x\mid\sigma_D)^2\right],
\qquad
\vartheta_h=E^+_{Q_h(0),\beta_c}\sigma_0.
\]
先条件于 Q_h(x) 外的全部自旋。内部 Gibbs 条件均值夹在全负与全正边界均值之间；再用 tower property 条件到 σ_D。D 在盒外时便有 Θ_H(x;D)≤ϑ_h²。该论证适用于真实被删边图的自由态。继承的临界连续性只通过已读 rooted-exhaustion 的明确 ADS 接口使用，给 ϑ_h↓0；不假设其幂次或定量速度。

这个界控制所有 L²(D) 观测，包括非线性奇观测：
\[
\frac{(E_H[\sigma_xf(\sigma_D)])^2}{E_H f^2}\le\Theta_H(x;D).
\]
对 α,β≥0、α+β>0 的双目标组合，采用其真实剩余态方差归一化，最优预测能量 Ψ_H≤min(1,2ϑ_h²)。重复目标退化为单目标；正文没有声称任意有符号双目标系数也满足这个同一常数。

在真正完成测度下，
\[
\int\Theta_{H_\beta}(x;D_\beta)\,d\mathfrak F_{\mathcal G}
 \le c\vartheta_h^2+B_pb_h^{r_p},
\]
\[
\int\Psi_{H_\beta}(x,y;D_\beta)\,d\mathfrak F_{\mathcal G}
 \le2c\vartheta_h^2+B_pb_h^{r_p}.
\]
取 h_R=⌊R^α⌋、0<α<1/3 即可使右侧趋零。必须同时保留 R→∞、h_R→∞、(h_R+1)³q_*→0 及统一初始 Lp；只让一个空洞尺度变化不足。上述上界不需 δ collapse；与 PCC 的正完成质量相结合时，才另外调用 PCC 同一分支的前提。这没有构造出原模型的 Gaussianizing family，也没有否定 PCC 已付的原概率正命中。[TH17–22 及完整审查](../work/review-target-hole-terminal-prediction-batch34.md)。

它排除了一个具体候选转换：不能把正的 parity response 直接重命名为正的终端目标自旋预测。它仍未估计原 bulk 磁化源的最优捕获量。对 E_H f²=1 的活动试探 f，即使额外假设每个源点都满足同一预测界，直接求和也只给
\[
(E_H[M_w f])^2/V\le (W^2/V)\vartheta_h^2,
\qquad W^2/V\asymp q_*^{-1}.
\]
定性 ϑ_h→0 与已付空洞条件并不控制这个增长因子；实际 TH 还仅在抽样目标处给空洞。同时 π₁(z)=w_zF_z/V 不是 w_z/W，完成密度依赖目标，不能在选完观测后换一个新的独立目标。原 OC/SP 的 bulk 奇观测判据仍需在 D_β、真实协方差和原 V 上证明正均值。[TH23–24](../work/target-hole-terminal-prediction-batch34.md)。

## 5. FPW 的真实观测法则与截断统计量

这一部分是原自旋加独立噪声的另一个明确实验。固定确定集合 I 和每个有限强度 t≥0，X=Σwσ，V=EX²，q=w/λ，S_i=√q_iσ_i，Z_i=√t S_i+N_i。噪声 N 与原自旋独立。沿用 SWQ 校准 0≼K=Cov(S)≼I、Ku≤u，其中 u=√(λw)，并令 1≤κ_R=λW/V≤κ_*。

令 B=Σ_{i∈I}w_iσ_i，U=X−B，r=EU²/V。Π 是同一个实际观测的 L² 线性投影：
\[
L=\Pi X,\quad \widetilde L=\Pi B,\quad D=L-\widetilde L=\Pi U,
\quad p=EL^2,\quad \widetilde p=E\widetilde L^2.
\]
L 是完整目标的真正最优线性预测器，不是近似权重试探。记真实条件平方响应 Q=E[X²|Z]−V。既有 SWQ 在其同一 UT/SQ collapse branch 和规范化协方差包络下给
\[
\|Q-(\widetilde L^2-\widetilde p)\|_2/V
 \le\sqrt{2a_R^s+24r},\qquad
|\kappa_4(\widetilde L)|/V^2\le c_R^s,
\]
其中 a_R^s,c_R^s→0；同时支持内预测器有统一 subGaussian 尾。不是把任意 signed Ising 线性形式当成相对于自身方差的 subGaussian，也不假定 resolvent 逐项为正。

本批区别于已有 raw-square 前沿的采用对象是实际观测统计量
\[
g_M(z)=\min\{z^2,MV\},\qquad
T_M=g_M(L)-E g_M(L).
\]
M 为确定参数，中心是它自己的真实期望，不是 p。其计算形式仅使用完整预测器 L 及确定校准，不调用未观测自旋 U 或额外采样的支持内预测器。

g_M 的全局 Lipschitz 常数为 2√(MV)。配合 ED²≤rV 与已有支持内尾界，定义
\[
A_M(r)=2\sqrt{Mr}+4\kappa_*e^{-M/(4\kappa_*)},
\]
即得
\[
\|Q-T_M\|_2/V\le\sqrt{2a_R^s+24r}+A_M(r),
\]
\[
\left|\frac{ET_M^2}{V^2}-2(p/V)^2\right|
 \le A_M(r)(8\kappa_*+A_M(r))+c_R^s+8\sqrt r.
\]
对预定 0<ε_R≤e⁻¹、ε_R→0，取 M_R=2κ_*log(1/ε_R)，便对所有 r_R(I)≤ε_R 及各个有限 t 一致有
\[
\frac{\|Q-T_{M_R}\|_2^2}{V^2}
 \le4a_R^s+32\kappa_*\varepsilon_R\log(1/\varepsilon_R)
 +(48+64\kappa_*^2)\varepsilon_R\longrightarrow0.
\]
保留了对数损失与尾部指数项。若改用 p 作中心，除以 V 后的偏差至多 A_M(r)+2√r；这个偏差渐近小，不恒等于零。[FPW20–24](../work/full-predictor-window-square-batch34.md)。

## 6. FPW 未截断结果、先发表 FWQ 与归属调整

原 FPW 另给出正确的有限窗口推导。原临界自由态的棋盘条件独立证明已有有限能量下界 G_I≽c_βI，c_β=½sech²(6β_c)>0。若 n=|I|，D 的实际 signal/noise 分解给
\[
ED^4\le C_n r^2V^2,\qquad C_n=\max\{n/c_\beta,3\}.
\]
这里的 n 费用确实支付了 signed signal 从系数平方和到逐点界的转换；没有用虚构的逆协方差符号性质。于是 η_R(I)=√(n+1)r_R(I)→0 足以使完整 raw square L²−p 逼近 Q、完整四阶累积量趋零，并通过与支持内预测器的 L⁴ 接近及其统一六阶矩，转移四阶一致可积性。不是从有界四阶矩直接推出一致可积。

Gaussian 立方窗 I=Q_L、整数 L≥R、所有实 R≥2 下，
\[
r_R(Q_L)\le C(R/L)e^{-L^2/(2R^2)},\qquad
\eta_R(Q_L)\le CR^{3/2}(L/R)^{1/2}e^{-L^2/(2R^2)}.
\]
故 L=⌈R√(γlog R)⌉、γ>3 足够。这只是原 FPW 推导的适用类。

在原稿与第一次范围补记冻结之后，response 读到了更早已经发表的 peer333 [FWQ 主稿](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-target-linear-square-in-logarithmic-windows.md)及[完整审查](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-target-linear-square-in-logarithmic-windows.md)。它在同一真实回归误差上给出更强的点态矩接口
\[
ED^4/V^2\le16\Theta_I\log(e\Theta_I)\,r^2,\qquad
\Theta_I=\max\{1,H_I/c_\beta\},\quad
H_I=\max_{i\in I}\sum_{j\in I}G(i,j).
\]
红外上界给任意有限 n 点集合 H_I≤C(n+1)^{2/3}，进而 Θ_Ilog(eΘ_I)≤C_β(n+1)。所以所有 η→0 的 FPW raw-square 渐近类都已在 FWQ 的范围内。指定 Gaussian 窗口的 FWQ 条件更好，为 γ>2。

这不是在所有小 n 上逐项排列有限常数，也不需要另造两个 collapse family 的交集。FWQ 的回归矩估计本身是同原模型、全实尺度、确定窗口的点态控制。其作者与既有审查者的原记录保留；本 unit 的独立重推不获得优先权。[强制归属补记](../work/full-predictor-window-square-FWQ-priority-supplement-batch34.md)因此把本批 raw-square 部分定位为正确但较弱的再推导。原作者稿没有被悄悄改写，当前采用范围须同时读取补记。明确截断统计量及其误差在实际已读 FWQ 主审文本中未作为同一命题给出；这个区别只限于已读语料，不是全仓库或文献优先权声明。

## 7. 两类极限及两项结果不能替代的桥梁

TH 先在有限标记电流上得到访问界，再通过真实固定源临界路径事件及非负求和恢复每个实 R 的完整 Gaussian。原 NS 已有几乎处处有限完整记录；对每个实际剩余图直接用 Gibbs 条件界，最后才取 h_R、R 的极限。全过程不使用平均查询寿命，不把完整 C 的数据条件给剩余自由自旋。

FPW 先固定实 R、有限 t、有限观测窗，在真正自由盒极限中恢复完整可和源。对可数确定 I，采用实际有限观测 exhaustion 与闭线性空间的 L² 投影极限；固定 R,t,M 时，g_M 的 Lipschitz 性传递统计量，条件平方的 martingale 收敛传递 Q。随后才取 R 与 M_R。该截断步骤不需要窗口基数或有限能量四阶界，不把白噪声当作 ℓ² 样本，也不引入无限强度过程。

两者的观测法则不可互换。TH 的活动集 D_β 是由真实随机电流及停止记录决定的集合，预测在对应剩余图的自由自旋态中评价；FPW 则是原自由自旋上预先给定的 Gaussian 信道。没有输出自适应窗口、停止强度、逐路径强度上确界、硬自旋替换或源倾斜记录转换定理。TH 的局部能量上界与 FPW 的确定窗口平方逼近，不能相乘便得到原 bulk 正捕获、原逆源预算或非高斯下界。[两稿完整审查](../work/review-full-predictor-window-square-batch34.md)与[采用边界](../input/adoption-scope-batch34.md)逐项保留这些区别。

## 8. 八份前沿报告：已付部分与剩余缺口

[六报告原始接入](../input/frontier-native-batch34.md)及[两报告补记](../input/frontier-response-batch34.md)按真实阅读层级使用。下表是报告层级更新；除另有本批 FPW 完整对照外，不将报告阅读扩展为链接主稿的全新采用或独立复核。

| 来源 | 报告中的真实进展 | 本批保留的限制 |
|---|---|---|
| peer333 NLC | 真正有限等耦合双副本图上，非局部 q-only 压缩可使 odd-minus-even 能量差大于原亏损；转移到有限 Gaussian 噪声后仍有严格负 refinement increment | 反例作用于该非局部粗化单调性；不否定合法坐标证书、完整 quotient 记录或原无限临界三维命题 |
| peer333 SO/RM | 原 proper Q、原四初始标记下的 Gaussian 空间尾；真实加权根质量二阶矩与一次幂的一致可积；原完整根尺度尾 | RM 的 δ_RM=3−c=2δ；保留 λ、空间权、1/(1+C) 与动态 source tilt 的不同法则，不把 M_w 的二阶有界写成 M_w² 一致可积 |
| peer335 B30 | 原完整 Gaussian 重复指标四阶平方能量有衰减下界；相对响应/预测窗口改进；有限 n 观测后验预算及指定立方窗尾部改善 | 正下界随尺度衰减；n² 成本、完整无限后验和真实可观测性仍需支付，不是 Binder floor |
| peer338 B08 | 纯幂 Gaussian 方差幅度被还原为实际有限查询尺度信息的中心化积分收敛；实际查询重构及全部固定矩转移；规范化 Lee–Yang 根相位误差可求和 | 该中心化积分的 Cauchy 性、固定指数与幅度、固定相位物理尺度演化和非高斯锚仍未付；重构不选定场极限 |
| peer339 B09 | 指定唯一环/双通道拓扑上的 all-even 响应；保临界方差必需的 block 环秩增长；source-only 窗口及 radial 改律费用 | 不是一般 cubic 或任意 series-parallel 闭合；环秩是必要条件；真实 pinned 曲率正均值及回到 Ising 的 RN 费用仍缺 |
| peer3310 B09 | 同网格 M0 下全部固定阶异块 stress 项消失，剩余同块角向融合；变辅助参数的真实 cylinder/path 比较 | 同块有符号融合、非零共同 Ward 幅度和 SCT 外极限未付；微观路径 KL 分离不能直接推出场路径分离 |
| peer333 FWQ | 原完整线性预测器在对数窗口的 raw square、四阶矩与一致可积性，γ>2 的指定 Gaussian 窗口 | 已覆盖本批 η→0 raw-square 类；未替本批建立任意 r→0 raw square 或原 NS 观测转换 |
| peer336 B15 | δ 相对 s_* 的更强下界；保方差剩余自由域的相对亏损；正确源平方倾斜 FK 的全奇次数信息上界；有严格谱裕量时的时钟必要条件；cycle/unicycle 与辅助 Gaussian 曲率 | 不给尺度一致 Binder floor；额外 FK 信息只给上界；保留残域比例、谱裕量、真实 tilt 与回原 Ising 的费用 |

SO/RM 的点态界包括 E_QM_w²≤60λ²/c，以及大实尺度、L≥16 时
\[
Q(U\ge L\lambda)\le\min\{1,(2\delta+C L^{-1/2})/c\}.
\]
这里 U 可以含无穷根，尾界不宣称 U 的某个正矩；δ collapse 只是后续 tightness 解释的附加条件。空间 KL 上界还有 λ(1+R) 及相应 Gaussian 尾，不能用“尾可积”删掉尺度费用。

peer336 B15 记 m_R=m_c(W/V)→0，其报告给 δ≥3V/(4m_R²W²)，故 δ/s_*≥c/m_R²→∞。这比单纯 δ≳s_* 强，却仍没有固定正 δ 下界。对保留自由域，r=V_S/V 及真实磁场响应必须同留；固定归一化强度 u₀ 下的定量响应缺口尚未由 m_c(h)→0 给出。

同份 B15 的正确 FK mark 是源平方 tilt w(K)²φ/V，先改变 FK 分区分布，不是先按未倾斜 FK 抽样再选择一个簇。它通过额外揭示 FK 信息得到上界
\[
J_d\le3s_*(B^2+B).
\]
保留比例和相对亏损再给 fixed-fraction 捕获所需 B≳1/m_R；严格公共谱裕量下还有对 J/log(m_R^{-1}) 的必要下界。上界、必要成本与正捕获构造保持分开。更详细假设和两个不同 m/δ 归一化见[两报告补记](../input/frontier-response-batch34.md)。

## 9. 原始目标逐项账目与下一处实际缺口

本批承认 PCC 原 P 正查询命中、CGP 完成几何、SWQ 支持内平方、FWQ 更强 raw-square 窗口、SO/RM 真根矩和 B15 相对亏损都已有真实进展。不能继续把这些已证明的接口列为空白。

剩余原问题至少有以下互不等价的义务：

1. 在原临界模型、原归一化和实际记录下建立足够的非高斯幅度，或另行给出一个满足原题面的同场非高斯证明。PDS 的精确存活目标删除事件目前没有宏观正均值；相对亏损强于对角量仍不等于固定下界。
2. 若沿原探索路线，需要支付 actual unsigned source/history 成本，或找到真正活动自旋 bulk 观测的正均值。已有源平方占据、有限/加权根时钟与终端目标小能量不自动完成这一步。
3. 把任意坏实尺度与原本规定的 H/SQ 分支对接；无速率 δ_R→0 不能凭空吸收 λ_R、窗口大小或逆源因子，也不能任意把不同行为的子序列交在一起。
4. 得到固定 c_norm>0、固定 Δ_σ∈(1/2,1) 的纯幂归一化，对全部实 mesh 的唯一 S′ 极限；然后是全部固定实 Schwartz 混合矩及同一场的非高斯性。
5. 建立题面完整 OS/欧氏/聚类条件、光滑分离关联核与 S₂(x,y)=|x−y|⁻²Δσ，并完成所有有限允许 Möbius 变换，特别是 SCT。

新研究候选继续检验实际自旋倾斜能否通过共同随机核给出保初始 marks 的原停止记录，以及 root 尾能否控制指定小源扇区的 occupation。它们尚属后继独立稿的审查过程，**不作为本批证明前提或本批新增结论**。其结果只能在完整审查及各自冻结后另行采用。

## 10. 来源结构、阅读责任与冻结完整性

本批原定冻结包为 30 件、462,514 B：TH 主审六件 125,877 B；TH 可逆来源准备三件 104,796 B；FPW 原稿、两补记、完整审查和历史来源准备十五件 171,305 B；native 六报告接入三件 37,922 B；response 两报告补记三件 22,614 B。全部原始 UTF8 作为独立文件保持不变，不把先前 pending 状态倒改成后来 PASS。

[主索引](../input/batch34-source.json)保留八份原始来源账及其对象键顺序、每条原记录、actor、阅读范围、role/use、历史 pin 和当前树绑定。顶层记录为 TH 17+17、FPW 4+4+3+11、frontier 6+2，共 64 occurrences、31 个不同来源 blob。原历史 canonical 三元组共 32 个、6 个 ref；当前 bf47 基线中 31 个来源身份共匹配 48 条路径。额外副本路径不当成额外数学成果；原 POS 在其作者时间未发表的状态保持，仅另列当前 canonical 绑定。

Root 新核了 299 条嵌套身份声明、72 个不同本地路径。TH 作者与审者结构能够按原顺序精确重建；FPW 早期来源准备仅含当时两账，后到 FWQ 与新审查另存。索引不用新的摘要覆盖原来源字段，完整原始文件可逐字节复核。

Native 的六报告实际全文阅读为 105,421 B / 1,828 LF；response 后来全文新读 B15 的 287 LF，保留其先前 FWQ 报告 135 LF 阅读，共八份不同报告 139,431 B / 2,250 LF。本次 frontier 新读为 2,115 LF，另 135 LF 明标 retained。FPW 作者与审者另有 NLC、FWQ 主审全文读取，属于各自完整来源账，不挪作 native 或 root 的阅读。

Root 完整读取两主稿、两完整审稿、FPW 两补记及来源准备/前沿 memo；所有 JSON 完整解析，来源角色与阅读字段作无截断的完整投影，身份和 pin 独立核准。Root 不以这些元数据核对声称全文新读全部旧数学来源。ADS、SWQ 的祖先论文等只在各自已读来源声明的接口上继承，未新增外部 primary 全文阅读。

## 11. 远端基线、平等 unit 与写入边界

内容基线为 bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91，tree 346e31c90afddb82d1c5c9b81aa4da55c43bdb63，完整未截断树有 9,753 个非目录叶，13 个平等 unit；本 unit 709 叶。706 个已物化旧文件与基线一致，3 个 remote-only 叶保留。其他 unit 与根规则文件始终只读。

07:33:59 UTC 又只读保存 main 2b63a3ed6ada2947a7ee7d42574695effad34a52，tree 84d89f9b36e9ae0ede0fcbf7d26d4c336d692e8d，10,103 叶；本 unit 709 与 AGENTS 的 mode/type/blob 不变。这个后到观察只证明当时元数据状态，不冒称全文读完后来所有新增数学。出版时继续另取真实 fresh parent，完整比较本 unit 与 AGENTS，并保存每个未选非目录叶的 mode/type/blob。

[远端地图](../input/remote-main-intake-batch34.md)逐 unit 保存基线与本轮读取边界。六导航采用可逆增补及当前/历史标识变更，既有冻结稿不改；703 个非导航旧 own 叶和全部其他叶受保护。独立元数据检查、转录审查与实际发表身份分别记录；未来研究 commit 和收据不提前填入报告。

## 12. 实际执行记录与提交合同

数学程序、枚举、模拟、符号计算和旧 checker 运行均为 0。本批新 Python 元数据操作均使用 uv run --no-project python。第一次合并展示来源结构时发生显示截断，并因晚到来源账的字段名为 reports 而非 sources 触发只读 KeyError；没有写入。第二次过大的 TH 投影也被截断，随后按角色/范围完整分块重新展示。它们不计为完整原文阅读，原冻结正文没有改动。

第33批收据第一次 ref 更新返回含糊 API 错误；未盲重试。新读 main 确认另一个 unit 的 B15 已先到，且候选收据没有进入 main。本 unit 在新真实父 8779b9718b2354a48e36b3b999dc111178b40fb4 上复用同一冻结收据，重新验证全部 9,752 个旧叶，再以 expected_sha、force:false 更新成功为 bf4742…。旧候选 dbe6d0d45272454b72e5a48e691b7aa97d841a4d 保留为未发布尝试的记录，实际链不作混淆。前批更早的 launcher 历史偏离仍在原冻结记录中，不由本批“新操作全部 uv”一句覆盖。

本批提交仍要求：真正 fresh main 与完整递归树；只改变本 unit 的选择清单；每个未选叶逐项相同；expected_sha、force:false；对研究提交内每份被选正文无行区间获取完整原始 UTF8，逐字节及 bytes/LF/CR/Git blob/SHA256 核同；随后单独发布独立收据，再对其完整原文核同。实际完成状态以 [manifest](../check/batch34-manifest.json) 和后续 publication-batch34 收据为准。本报告不把正在执行的提交步骤写成已经完成。

原题面继续 OPEN。当前被支付的局部预测、截断平方和来源归属边界，均服务于继续寻找同一原模型的真正宏观非高斯机制。

