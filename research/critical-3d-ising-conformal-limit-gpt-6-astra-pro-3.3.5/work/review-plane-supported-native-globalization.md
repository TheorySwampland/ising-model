# PG 完整非作者审查：平面支撑目标的原 native 全时间结论

2026-10-08 18:40 UTC。Ising 3.3.5，第20批。审查者：concurrency_audit。结论：**PASS；冻结 PG1–15 未发现必改数学、归一化、限序或范围问题。**

本审查者不是 PG 作者，未参与 PG 推导。root 在分配审查时已说明 plane-supported 目标、MMSE 和逆谱矩候选，故这是内部、非盲的完整非作者审查，不是外部同行评审。作者为 peer_survey_b 与 root；二者的作者侧回读不计为非作者审查。审查者为既有 TI/NE 以及本批 UP 的作者，这些身份明确保留；UP 不是 PG 的证明前提。本审查不将既有尾机制或此前的作者工作登记为对那些旧稿的新独立复核。

## 1. 精确对象与直接读取范围

完整读取 [plane-supported-native-globalization.md](plane-supported-native-globalization.md) 的七节及 PG1–15，绑定其最终冻结版本：21,276 bytes、236 LF，SHA256 fe061a370f9a8840e00b6859fc13074bbad801b95e2a3cbd56325549b0867c48，Git blob ed63acfbf22cf844a8c213cef2f83195f538f2c9。已独立计算上述身份。早先读到的一份未冻结稿在 PG12 有单反斜线的排版问题；作者已在正式冻结前自行修复，并明确 MNP SQ 不与 RC/NE 列表自动识别。最终版本已再次全文读取，排版问题不再存在，本审查没有修改作者稿。

本轮完整读取了固定 checkpoint f947a5041cab0eba0b5badb1c9fd8c1643704978 中的下列直接源：

| 来源 | 固定身份与读取范围 |
| --- | --- |
| [MNP：mixed-native-natural-plane-process.md](https://github.com/TheorySwampland/ising-model/blob/f947a5041cab0eba0b5badb1c9fd8c1643704978/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/mixed-native-natural-plane-process.md) | 完整 423 LF、33,835 bytes；SHA256 440e75f50741373ba3e12fab499b7f79e4f030ea85a61c37de63649a98323d48；Git blob a2261ae21e0cb1f0cca4e7bab0bb2384f983aad7。从本轮已核身份的 scratch 缓存完整读取，并独立重算文件身份。重点核对 MNP1–16、MNP24–26 及第8节 complete-record/finite-time passage。 |
| [PNP：natural-plane-deletion-moments-batch17.md](https://github.com/TheorySwampland/ising-model/blob/f947a5041cab0eba0b5badb1c9fd8c1643704978/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md) | 通过固定 ref 的 GitHub path fetch 直接读取完整 366 LF；返回 Git blob 6707a5c144a9bd738648740b2611dfca0ed74434。重点重建 NP2、NP4–5 的 bulk 方差、plane operator norm、完整 profile 和统一常数接口。 |

本审查没有新读 MNP 的单独 review，也没有把 PNP 全文读取扩大成其 QT/PC/ID 或外部 primary 祖先已重新证明。PG 采用的是 MNP 的已发表完整 finite-head 定理及其明确前提。NPG 的既有尾机制本审查者此前已完整读取并在 TI/NE 工作中重建；此处重新独立算出 PG 中所需常数。关于 NPC/TQ/MP/VW 的作者 intake，本审查核对其在 PG 中未被用作额外证明前提，不冒称本次重新全文读过那些新稿。

## 2. 原 law、目标支持与 finite-head 输入

PG1 的 \(V=EX_w^2\) 始终是原完整 Gaussian bulk source 的方差。PG2 的
\[
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|
\]
是平面加权协方差算子范数，不能替换为 bulk \(\lambda=(G*w)(0)\) 或简单的平面行和。PNP NP4–5 和 MNP2 使用的正是这个定义，且对所列 compact profile 与指定 full Gaussian profile 均给出
\(W_\zeta\asymp R^2\)、\(\lambda_\zeta\asymp\lambda/R\)。
这些是 MNP 所用既有 SQ 上的常数，不是全实尺度断言。

原 native metadata 仍按 \(w_aw_bG(a-b)/V\) 选择有序物理端点，并保留单条 sourced current 的完整 marked odd component。重复根不删除。PG3 没有把几何改为平面源、augmented sourced-plus-vacuum 分量或 native 的平面交集。metadata 与 fresh spin/noise 的联合独立性也保持。原硬集合可含平面外点，所有正 rate 点仍被 Gaussian 观察，包括原硬集合中的点。

PG4 的系数约束是本定理关键：由于每个保留的 \(\ell_j>0\)，
\[
 \sum_j\ell_j|b_{R,j,i}|\le LR\zeta_R(i)
\]
强制所有 target coefficients 在 \(q_i=0\) 处为零。它还给每个固定 \(R\) 的绝对可和性、去掉常数后的目标有界性，以及后续一坐标振荡界。允许 signed probes 和非线性的固定有限维 Lipschitz 函数，不等于对任意平面函数、完整 posterior law 或观察后选择的目标给结论。

独立对读 PG6–8 与 MNP6、MNP9–15，混合 defect、\(V_a/V\)、auxiliary augmented source law 和 damped gap 均一致。\(C\sim\mathcal Q_a\) 只在已证明的 MNP error 中出现；实际被揭示的仍是 \(S_w\)。因 \(R\zeta_R\le a=w+BR\zeta_R\)，PG4 是 MNP13 的子类，故直接取得 PG8 的
\(15+24\rho T+3\rho^2T^2\) 和 \(1+2\rho T\)。
这里没有漏掉 \(V^{-1}\)：PG 的 \(F_R\) 已含 \(V^{-1/2}\)，PG5 的 covariance 积分不应再除一次 \(V\)。

MNP 的 \(k_R(T)\to0\) 只在其原同 SQ 的指定 \(\delta_R\to0\) 分支上、每个固定有限 \(T\) 成立。其 complete-record damped error 不能自动下放到较小 Gaussian query；PG 正确先采用 MNP 第8节已完成的实际过程，再使用这个 error。没有任意 bad-scale 提取、列表相交或固定 rescaling 后缺陷仍小的隐藏论断。

## 3. PG9–11 的统一估计器和非线性方差

直接代入源校准得
\[
 \frac{R^2\lambda_\zeta W_\zeta}{V}
 \le\frac{R^2(C_1\lambda/R)(C_2R^2)}{c_3R^3\lambda}
 =C_1C_2/c_3.
\]
因此 PG9 的 \(K_\zeta\) 对整条规定 SQ 尾部统一，而非某个固定半径的有限数。这一点支付了后续先 \(R\) 后 \(T\) 的限序。

审查直接展开 PG10 的估计器。将
\(Y_i(T)=\sqrt{q_i}\sigma_iT+B_i(T)\) 代入，信号恰为
\(P_R=R\sum_i\zeta_R(i)\sigma_i/\sqrt V\)；独立噪声方差为
\[
 \frac{R^2}{TV}\sum_{i\in I_R}\frac{\zeta_R(i)^2}{q_i}
 =\frac{R^2\lambda_\zeta W_\zeta}{TV}.
\]
零 profile 点完全省略，没有 \(0/0\) 或未观察的非零系数。countable Gaussian-plane 情形中，信号绝对收敛、噪声平方系数可和，故给的是实际可测 \(L^2\) 估计器。先按有限窗口定义再取 \(L^2\) 极限即可。其预算不以 posterior Gaussianity 为前提。

对 PG4 的 \(F_R\)，翻转单点时
\(|\Delta_iF_R|\le2LR\zeta_R(i)/\sqrt V=\Delta_i(LP_R)\)。
所以 \(LP_R+F_R\) 与 \(LP_R-F_R\) 都是递增自旋函数。给定实际 Gaussian 输出后仍是非负 pair couplings、任意实场的 ferromagnetic posterior，FKG 产生
\[
 0\le\operatorname{Cov}(LP_R+F_R,LP_R-F_R\mid\mathcal G_T)
   =L^2\operatorname{Var}(P_R\mid\mathcal G_T)
     -\operatorname{Var}(F_R\mid\mathcal G_T).
\]
这重建 PG11 的第一步，既不要求 \(F_R\) 自身递增，也不要求它有线性估计器。再平均并增加 \((U,\sigma_S)\) 的条件化，得到两 filtration 的平均 MMSE 都不超过 \(L^2K_\zeta/T\)。仅平均 MMSE 单调被使用，没有声称逐输出的 conditional variance 总是按同样方向比较。

此处 FKG 方差包络与 MNP 有限头所需 GN/DSS 任意场 covariance 上界是不同输入。PG 尾段的这一步可以直接由上述 FKG 计算支付；不能据此把 MNP 中的强 covariance 输入也缩减成 FKG 本身。作者对两者的归属有准确区别。

## 4. PG12 的谱测度与低谱一致性

令 \(u_i=R\zeta_R(i)/\sqrt{q_i}\)。它属于 \(\ell^2(I_R)\)，且
\(\|u\|^2=R^2\lambda_\zeta W_\zeta\)。
在 \(K=\sqrt qG\sqrt q\) 下，\(v=K^{1/2}u\) 的平方范数除以 \(V\) 正好等于 \(\operatorname{Var}P_R\)。因此作者的 \(\nu_R^{\rm pl}\) 是有限正测度，不是隐含归一成概率的测度；不需要目标方差的尺度统一下界。

令 \(\mu_u(E)=\langle u,\mathbf1_E(K)u\rangle\)。谱计算直接给
\[
 \nu_R^{\rm pl}(ds)=V^{-1}s\,\mu_u(ds),\qquad
 \nu_R^{\rm pl}(\{0\})=0,\qquad
 \int_{(0,1]}s^{-1}\nu_R^{\rm pl}(ds)
 =V^{-1}\mu_u((0,1])\le\|u\|^2/V\le K_\zeta .
\]
这避免在整个空间强行定义有界 \(K^{-1}\)。\(K\) 即使有非平凡 kernel 也不妨碍公式成立。由 \(s\le\varepsilon\) 时 \(1\le\varepsilon/s\)，立刻得到
\(\nu_R^{\rm pl}([0,\varepsilon])\le K_\zeta\varepsilon\)。

该不等式还足够排除弱极限的零原子：在 \([0,1]\) 的相对拓扑中对开集 \([0,\varepsilon)\) 用 Portmanteau，得极限测度在该集合的质量至多 \(K_\zeta\varepsilon\)，再令 \(\varepsilon\downarrow0\)。不能只从每个 \(R\) 各自无零原子推断这一结论；PG 真正给出的统一逆矩支付了可能移动到零的谱质量。

协方差最小二乘的实际线性残差为
\(\int(1+Ts)^{-1}\nu_R^{\rm pl}(ds)\)，并由逆矩界不超过 \(K_\zeta/T\)。这是 covariance projection 的代数，不把原 Ising spin prior 换成 Gaussian。这个 supported-target 谱测度也不是 MNP 对 bulk/auxiliary target 的一般谱测度：后者包含未观察的非零系数，不能构造此处同样意义的 \(u=w/\sqrt q\)。PG 对 bulk 零原子和 PH distinct-law 问题没有作越界消除。

## 5. 恢复、两个 filtration 与尾常数

每个 \(i\in I_R\) 都有 \(q_i>0\)，Brownian 强大数性质给
\(Y_i(t)/(\sqrt{q_i}t)\to\sigma_i\)。
可数交集仍为满概率事件。PG4 的绝对可和系数让有限 probe 的极限通过确定性尾控制，随后 Lipschitz 函数 \(F_R\) 也属于 \(\mathcal G_\infty\)。因此两个 posterior 的共同终值确实为 \(F_R\)。此论证只恢复被该目标使用的坐标，不恢复整个含 off-plane 点的 \(\sigma_S\)。

在 \(\mathcal G\) 与 \(\mathcal K\) 各自的 filtration 中，posterior 都有自己的创新 Brownian motion。先分别计算有限终时的 Itô 等距，再令终时趋无穷，得到 PG13 的两个 covariance-square 尾等式，分别等于自身时间 \(T\) 的 MMSE。随后用 \((a-c)^2\le2a^2+2c^2\)，才得到
\[
 \int_T^\infty\mathcal B_F(t)\,dt
 \le2\,\operatorname{mmse}_{\mathcal K_T}(F_R)
    +2\,\operatorname{mmse}_{\mathcal G_T}(F_R)
 \le4L^2K_\zeta/T .
\]
不需要两个 conditional covariance 差的 hard-set 单调性，也没有把它们换成 microscopic trace。

对任一自己的 posterior \(m_t\)，Doob 给
\(\|\sup_{T\le t\le U}|m_t-m_T|\|_2\le2\|F_R-m_T\|_2\)。
再加上 \(\|F_R-m_T\|_2\)，得到
\(E\sup_{t\ge T}|F_R-m_t|^2\le9\,\operatorname{mmse}_{\mathcal F_T}(F_R)\)。
最后将两条过程分别与共同终值 \(F_R\) 比较，用平方三角界，即得
\(36L^2K_\zeta/T\)。这核准 PG14 的常数。较小 posterior 从未被当成较大 filtration 中的鞅。

这两个尾界本身不使用 \(\delta_R\to0\)。其跨尺度统一常数来自 PG9，而不是仅在固定 \(R\) 最终能识别目标这一弱事实。全轴 collapse 则还必须采用有限头的条件输入 PG7。

## 6. 无穷平面、全轴限序和范围

在固定 \(R\) 下，compact/Gaussian 两种 profile 都满足
\(\sum_iq_i<\infty\)、\(\sum_i\sqrt{q_i}<\infty\)。
由 Brownian 最大值的一阶矩，任意固定有限时间窗上
\(\sum_i\sqrt{q_i}\sup_{t\le T}|B_i(t)|<\infty\) 几乎处处，且其期望有限。漂移部分由 \(T\sum_iq_i\) 支付。这给连续 \(\ell^1\) 实场，倾斜密度和正常数下界均良定义，故固定尺度有界目标的两个 posterior 可取连续版本。

有限观察/硬集合 cutoff 的 conditional expectations 在固定时刻 \(L^2\) 收敛，固定坐标的 covariances 同样收敛。PG 中的有界 target 和可和 \(q\) 给有限时间 weighted-square 积分的支配，目标 cutoff 误差由绝对可和系数支付。分别先通过有限终时 Itô 等距，再用终值恢复增加终时，确实得到全尾等式。对于 supremum，先通过有限有理时间网，再增加网和有限终时；连续版本将有理 supremum 识别为完整 supremum。没有未经支付的观察窗投影在全时间上一致收敛假设。

PG15 的第一行将半轴平方 supremum 以两个区间的平方 suprema 之和控制；第二行直接分割非负积分。先固定 \(T\)，让 \(R\) 沿 MNP 的指定同 SQ 小缺陷分支趋无穷，使 \(k_R(T)\to0\)，再令 \(T\to\infty\)。这两个限序足够，未要求 \(k_R(T_R)\) 在随尺度增长的时间上有速率。

最终结论覆盖每个符合 PG4 的 scalar target，允许一个固定有限 list 的 signed plane probes 的 Lipschitz 函数；不等于完整 posterior law 的距离收敛，也不含不受控的无限 target class supremum。它不 globalize MNP 的 bulk 或 auxiliary target，不给完整 hard plane 的恢复，不给正宏观 native 见证，不识别 original output 与其 own matched Gaussian law，也不证明 PH 的增长条件。

完整原 native hard record 可含从不直接观察的 off-plane spins。PG 只使用 supported target 的终值恢复，明确不从 plane 观察写出整个 hard pattern 的零终熵 trace identity。这与本批 UP 对零 rate 硬点的保留不确定性完全相容；后者不是本稿证明所需的新前提。

## 7. 审查结论与执行边界

PG 的新连接是给既有 MNP finite-head 定理补上原自然平面中、目标真正受观察时的统一估计预算和低谱控制，再使用已有 NPG 两过滤尾机制。原 native/source law、方差和 plane precision 都保持，且同 SQ 的附加小缺陷分支只是条件假设，没有证明该分支存在或排除它。

本审查完整覆盖最终 PG1–15 的论证，不仅检查摘要或标签。未发现作者需要修改的数学内容；正式冻结前已解决的排版问题不计为未决项。未改主稿、旧稿、peer、导航或远端，未运行数学枚举、模拟、符号程序或旧 checker。只执行文稿读取、精确文件身份核对，并新增当前审查。原非高斯共形全标度极限的幅度、固定纯幂归一、全实 mesh 唯一性及完整共形协变义务仍未解决。
