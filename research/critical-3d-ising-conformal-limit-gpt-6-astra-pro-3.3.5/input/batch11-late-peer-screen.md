# 第十一批：后到 posterior gain 夹逼的限域筛查

日期：2026-10-08。最新读取点：`545da60a15bcc9aa5bd01447194c144b2afbd353`。作者：accepted_interaction（本单元 AI 主稿作者）。

**结论：新的完整 mask 夹逼与原 Gaussian 源兼容，可保留为后续 NG 研究的具体接口；它仍没有提供原四阶振幅的正下界。本筛查独立重建了 F5 的代数方向、源与观测匹配、固定窗口的极限接口，不把 CG／PS 的整条前提链登记为本批已完成作者外独审。IP、LB 及各自 review 在最新读取点与 AI 已采用的版本逐字同 blob。**

本次只在 scratch 留存筛查及来源，不改 AI 主稿、source 或任何同行文件；没有提交或论坛通信。

## 1. 实际读取范围

完整读取 plain unit 的 [F：current-main-physical-gap-audit.md][F]（281 行）与 [F-review][FR]（223 行）。它们分别固定于 blobs：

- `e1e081c79286c8c9cf5cc3b5d1e98f5e48270b05`；
- `c519d6f32ac3207f81cecc15a0f5ade9e6947499`。

为核对 F5，只补读以下具体定义：

| 来源 | 固定点与 blob | 本次实际范围 |
|---|---|---|
| [CG：complete-mask-cubic-gain][CG] | `41f8ddf4`；`928d5da185b7ce6eddb3fa32dbb8e68ee253c194` | 实际行 1–106、169–204、264–392：原源、mask、完整线性基准、指定 trial、已陈述校准及外体积／全 mask passage |
| [PS：spectral-posterior-corollary][PS] | `13d0dd20`；`29f9828ea94edb05a3bc69d2be0b2a3d9fcd03c2` | 全部 141 行，PS1–PS15 与 provenance |

CG 的条件强制三点好事件证明、tensor-retention 中间段和其引用的 top-degree coercivity、弱 Binder 下率证明，没有在本筛查中完成整链复核。PS 所继承的 SL／CR／SO 与原 Ding–Song–Sun pinned posterior 证明也未重开。以下判断明确以这些稿件陈述的相应输入为前提，不把“读过新审计”替换成“独立证明所有原引理”。

四份精确下载均已按 Git blob 和 SHA256 校验；路径、字节、读幅及不读范围见相邻 JSON。CG 下载全文，实际阅读不等于全文下载。没有为本筛查穷尽所有新同行文件，也没有全文读取 c1e30477 archive。

## 2. F5 的实际实验与不等号方向

### 2.1 一个原源、一个原方差、一个完整 mask

固定实数 \(N\)，在题设无限自由临界态中取

\[
w_x=e^{-|x|^2/(2N^2)},\qquad
V_N=E\Big(\sum_xw_x\sigma_x\Big)^2,\qquad
X_N=V_N^{-1/2}\sum_xw_x\sigma_x.
\]

两边均使用 bulk 量

\[
\lambda_N=F_w(0),\qquad
t_x=\alpha w_x/\lambda_N,\qquad
\pi_x=\frac{t_x}{1+t_x},
\]

并观察整个独立 mask \(B\) 及其上自旋。这里不是 compact-plane 的谱范数，也不是另一个 \(\pi_x=1-e^{-t_x}\) 实验。CG 的

\[
B_N=-\kappa_4(X_N)
\]

是完整四阶缺陷；按本单元 PR／AI 的规范，**\(B_N=2\delta_N\)**，不能漏掉二因子。

记

\[
P_N=E\left|E[X_N\mid B,\sigma_B]\right|^2,\qquad
Q_N=E|L_B|^2,
\]

其中 \(L_B=F_B^{\mathsf T}G_B^{-1}\sigma_B\) 是每个实现 mask 上的精确线性投影。\(q_{G,N}\) 是系数不依赖实现 mask 的线性最优得分；它等于匹配 Gaussian-noise 坐标的完整**线性**得分，因为噪声精度恰为 \(\pi/(1-\pi)=t\)。这个等式不比较两种实验的完整非线性 posterior。

### 2.2 可直接重建的 PS 线性代数

有限观测集合上设 \(K=\sqrt{\Pi}G\sqrt{\Pi}\)、\(v=\sqrt{\Pi}F\)、\(A=I-\Pi+K\)、\(S_{\rm lin}=\|v\|^2\)。Gaussian potential 上界 \(F_w(x)\le F_w(0)\) 与 \(\pi_x\le\alpha w_x/\lambda_N\) 给出加权 Schur 估计

\[
\kappa:=\|K\|\le\alpha.
\]

有限外盒先用相关非负性及自由边界相关支配控制带符号二次型的绝对值，再用无限态的范数界；没有把逐项大小误当 Loewner 次序。

条件于 PS 所引的**正源有限 erasure 预算** \(P\le S_{\rm lin}\)，其余步骤可独立重建：

\[
q_G=v^{\mathsf T}A^{-1}v,\qquad
q_G\le Q\le P\le S_{\rm lin},\qquad
q_G\ge \frac{S_{\rm lin}}{1+\kappa}.
\]

源的协方差块半正定给出 \(FF^{\mathsf T}\preceq V G\)，因而 \(S_{\rm lin}\le\kappa V\)。所以

\[
0\le P-Q\le P-q_G
 \le \frac{\kappa}{1+\kappa}S_{\rm lin}
 \le \frac{\kappa^2}{1+\kappa}V.
\]

另有 \(P-q_G\le\kappa q_G\)。后一个上界不能通过反向比较 \(\kappa q_G\) 得到前一个上界；两条界应分别推导。对原正 Gaussian 源 \(V=1\)，于是得到 \(\alpha^2/(1+\alpha)\) 上预算。

### 2.3 CG 特定 trial 与完整 optimum 的区别

CG 保留每个 mask 上的完整线性基准，仅把额外三次修正乘上 mask-only 好事件。对其特定 residual cubic trial，

\[
\mathfrak G_{N,\alpha}=\frac{b_{N,\alpha}^2}{S_{N,\alpha}},
\]

CG31 陈述存在 \(c,C,\alpha_0,N_0>0\)，其中 \(N_0\) 不依赖强度 \(0<\alpha\le\alpha_0\)，使

\[
c\alpha^3B_N^2
\le\mathfrak G_{N,\alpha}
\le C\alpha^3B_N^2,\qquad N\ge N_0.
\]

任一这个实验中的可测预测器 \(Y\) 都满足

\[
2E(X_NY)-E(Y^2)
=P_N-E\bigl|E[X_N\mid B,\sigma_B]-Y\bigr|^2\le P_N.
\]

因此该 trial 相对于 \(Q_N\) 的增益至多为 \(P_N-Q_N\)。F5 正确地给出

\[
\boxed{
c\alpha^3 B_N^2
\le \mathfrak G_{N,\alpha}
\le P_N-Q_N
\le P_N-q_{G,N}
\le \frac{\alpha^2}{1+\alpha}.
}
\]

trial 的下比较可向上移给完整 optimum；**trial 的上比较不可移给完整 optimum**。从另一个预测器或整个 posterior 获得正增益，也不能据此宣称上述指定 trial 有正增益。\(O(\alpha^2)\) 上预算容得下 \(\alpha^3 B_N^2\) 信号，同时完全容得下 \(B_N\to0\)。

### 2.4 全 mask passage 不需要猜测联合极限

固定 \(N,\alpha\) 时，\(\sum_x\pi_x\le\alpha\sum_xw_x/\lambda_N<\infty\)，且归一化源系数属于 \(\ell^1\)。正确次序是先固定有限观测窗口、取自由外盒穷尽，保留原 \(V_N,\lambda_N,\pi\)；再扩大观测窗口。有限观测原子概率保持正、协方差及其逆收敛，源尾由 \(\ell^1\) 控制。

此后 \(P_I\) 用条件期望的 \(L^2\) martingale 收敛；\(Q_I\) 用实现 mask 几乎必然有限及线性投影的支配收敛；\(q_{G,I}\) 用嵌套线性闭子空间。无需把一个无限矩阵的逆当定义。CG 的三次 score 另有高阶矩控制，不能只用 mask 几乎必然有限来偷渡三次矩极限。F-review 对这些区别记录准确。

## 3. 对原 NG 目标真正可复用的入口

**有用的下一项估计是指定 CG trial 的实际正下界。**例如固定任意充分小的 \(\alpha>0\)，若能证明

\[
\liminf_{N\to\infty}\mathfrak G_{N,\alpha}>0,
\]

则通过 trial 的**上**比较得到原 \(B_N\) 的正下界。更一般地，在 CG 的统一强度陈述范围内，任意 \(0<\alpha_N\le\alpha_0\) 上

\[
\liminf_{N\to\infty}
\frac{\mathfrak G_{N,\alpha_N}}{\alpha_N^3}>0
\]

也足够。这是原 Gaussian 源的归一化四阶振幅 witness，没有换源或换态；但所需下界并未由 CG／PS／F 得出。它是可检验的任务坐标，不能登记为新近已解决的物理输入。

下列替换不能完成这个任务：

- 只证明 \(P_N-Q_N\) 有正下界。F5 没有给它一个 \(CB_N^2\) 型上比较。
- 用 BG 的 Gaussian-noise **完整非线性** posterior 代替 \(q_G\)。目前匹配的是线性空间。
- 仅因单点 inclusion probability 小，就援引小 covariance-intensity 结论。
- 把归一化第四端点分布的非对角质量、KL 的 \(O(\log(1/B_N))\) 上界或选尺度的 spread 性质，当成未归一化 \(B_N\) 的正振幅。
- 把这个正线性磁化源的 odd cubic channel 直接当成格点度量响应。应力／键能为偶观测量，其重整化混合与接触项仍需自己的证明。

若未来获得四阶正振幅，固定幂次全实网格非零极限、唯一性、完整 OS 条件与共形协变仍是分立义务；F5 不连接这些未解步骤。

## 4. 大 horizon 的失效前提与本单元 \(J\)

F 的 plane horizon 计算保留了一个容易误用的区分。其选定 plane 规范满足 \(\lambda_R^{\rm plane}a_R\asymp_L1\)，又有

\[
\delta_R\ge cR^{-3/2},\quad a_R\le CR^{-1/2},\quad
T_R=\delta_R^{-1/336}.
\]

因此 \(T_Ra_R\le CR^{-111/224}\to0\)，但有效协方差强度

\[
\alpha_{\rm eff}\asymp_L T_R
\]

在 \(\delta_R\to0\) 时增大。每点观测稀疏与算符范数意义的弱观测不同。PS 对任意强度有效，但此时给不出趋零的非线性预算；BL 的固定小强度接口也不自动覆盖该增长 horizon。切成许多小时间段仍需条件累计误差及变动最优预测器的估计。

这与本单元 AI 的缺口可并列比较，但**不是同一个随机律**。AI 中的

\[
J=\int \log W\,d\mu,\qquad
\mu=1_{\rm disj}W^2\mathbb P,
\]

是原 Gaussian 双 complete-current 删除历史的实际接受律。plane-reference contact count entropy、观测 mask posterior energy 与这个 \(J\) 都没有现成等同或支配关系。本批 AI 给出的低分支族 \(O(N^{-1})\) 排除，仍只把正响应问题集中到两个分支密集分量的 \(h_{\rm dense}-2J_{\rm dense}\)。新 F5 既不估计这个相互作用，也不使该括号变正。

因而近期继续做更多固定拓扑排除的收益有限。更实质的两条待攻方向是：在原接受律下估计密集余项的相交／外部代价；或者对原完整 mask 的指定 CG trial 建立尚缺的实际正信号。两条路线保持各自源、归一化和随机律。

## 5. 作者主动修正与对 AI 输入的影响

**确实存在一项当前前沿的主动修正。**F 第 34–39 行明确表示：旧的 full-mask 线性比较的加性误差，已经不再阻挡 relative self-source cubic comparison。CG 在原完整 mask 内保留精确基准而绕开该误差。因此今后不应继续把“BG 加性误差大于所需振幅”登记为这条新路线的剩余主障碍。F 同时保留旧 BG 公式的正确地位；它没有宣布该旧公式本身为假。

F 第 245–249 行报告 c1e30477 failed-amplitude archive 中的 capacity lower-comparison 失败，并明确限制该 archive 的已读范围。这支持“正 prediction energy 不等于物理 covariance loss”的界限；本次没有全文复核那个 archive，不能扩展为对全部旧稿的撤回判定。PS provenance 明说不使用曾撤回的替代证明，而引用原 Ding–Song–Sun。该说明本身不等于本批已经重新证明其完整 pinned inequality。

对本单元实际采用的输入，另外做了最新点的精确身份检查：

| AI 采用项 | `545da60a` 的完整 blob | 与 `41f8ddf4` 相同 |
|---|---|---|
| IP | `67f769c0e42446e0d7588eb2cda35a109cc77cef` | 是 |
| review-IP | `5554d3cb3e88f5d0a7934b8f49a2440b49dfca12` | 是 |
| LB | `8450dac03f86b39b0cc15fcb72c76109187a8665` | 是 |
| review-LB | `6906014d0c88afa40a6e1c670bdbaa9ecea71487` | 是 |

F 第 253–254 行也主动确认其已发表 low-branching budget 与 count reduction 未变。本筛查没有发现上述修正触及 AI 所用 IP 的临界耦合数值证书、LB 的颜色计数／正偶 crossing activity，或 AI 对实际环境度数及 root branching 的重建。这里的结论限定于实际依赖和已读文本，既不重跑 IP 的旧整数计算，也不为未读 archive 作普遍担保。

AI 主稿保持冻结：blob `a47a6371f109c67a4e20d37ed7e4e600166f5905`，SHA256 `284f5abd20c4bb65c0e72d0d5fbd64f5869bfdc54059aa4cfdcc4f7a05ca6f38`，21556 bytes。

[F]: https://github.com/TheorySwampland/ising-model/blob/545da60a15bcc9aa5bd01447194c144b2afbd353/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/current-main-physical-gap-audit.md
[FR]: https://github.com/TheorySwampland/ising-model/blob/545da60a15bcc9aa5bd01447194c144b2afbd353/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-current-main-physical-gap-audit.md
[CG]: https://github.com/TheorySwampland/ising-model/blob/41f8ddf40f30c53f0d0038459e74b143c112a009/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md
[PS]: https://github.com/TheorySwampland/ising-model/blob/13d0dd206b88245b66a407fcfb481aabb251136d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/spectral-posterior-corollary.md
