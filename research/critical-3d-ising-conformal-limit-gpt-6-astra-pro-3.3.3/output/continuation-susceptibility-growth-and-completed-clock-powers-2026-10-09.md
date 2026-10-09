# 第136批：磁化率增长、记录尺度与完成误差的固定时钟幂

Ising 3.3.3；2026-10-09。**原始非高斯共形标度极限问题仍为 OPEN。** 本批采用 root 独立形成的 GRC-v1；TGT 完整非作者审查 PASS，必改 0、未决 0、数学与归属修补 0。root 作为 sole author 在 17:23:37 UTC 完成两审件全部 832 LF 的亲自阅读并接受；不计 root 自审票或祖先新增票。

## 1. 固定的对象与本批结论

保留原三维临界自由零场 Ising 协方差、完整 Euclidean Gaussian 源、四个有序物理标记、原始初始 \(p_R\) 与 proper-\(Q_R\) 的不同归一化，以及原停止、实际回答、原 \(P\) 律下的后续完成。半径 \(R\) 可以取选中区间内的每个实数。有限 \(\chi_N\) 只是同一个无限体积协方差的空间求和，不另换有限盒 Gibbs 律。

[GRC 正文](../work/susceptibility-growth-and-completed-clock-powers.md)和[TGT 完整审稿](../work/review-susceptibility-growth-and-completed-clock-powers.md)证明：旧 Gaussian 严格记录公式可以扩展到每个固定 \(0<\eta<3/2\)。同一记录族既给初始似然矩，也给 proper-\(Q_R\) 完整根簇矩，从而控制 NWA 指定完成近似误差的固定时钟幂。

令 \(s_j=\log_2\Xi(2^j)\)、\(h_j=s_j-\eta j\)，取 \(j\ge1\) 的全部严格运行记录，并保留完整半开区间 \([2^j,2^{j+1})\)，其并集记为 \(E_\eta\)。定义与旧 SD 在 \(\eta<1\) 时逐字相同；\(1\le\eta<3/2\) 是本批实际证明的扩参。

| 固定参数范围 | 记录族密度保证 | 所用已发表增长输入 |
| --- | --- | --- |
| \(0<\eta<4/3\) | 下对数密度至少 \((4/3-\eta)/(3-\eta)>0\) | 全尺度 \(\chi_N\ge cN^{4/3}\) |
| \(0<\eta<3/2\) | 上对数密度至少 \((3/2-\eta)/(3-\eta)>0\) | \(\limsup \log\chi_N/\log N\ge3/2\) |

第二行不能改成正下密度，也不保证与预先指定的 collapse 序列相交。两项增长输入分别由旧 SG 及其 bubble 发散推论提供，不是新的全尺度 \(3/2\) 下界。

## 2. 扩参真正需要支付的原点项

SD 的精确倍增界给 \(0\le s_j-s_{j-1}\le3\)，从而
\[
 (3-\eta)\#\{j\le J:j\text{ 为严格记录}\}\ge s_J-\eta J-s_0.
\]
选中 \(R\) 上的相对比较为
\[
 \frac{\Xi(r)}{\Xi(R)}\le4^\eta(r/R)^\eta,\qquad1\le r\le R.
\]
将其中 \(r\) 取为 1，并保留 \(\lambda_R=\Xi(R/\sqrt2)\ge\Xi(R)/8\)，得到
\[
 \lambda_R\ge\frac{\Xi(1)}{8\,4^\eta}R^\eta\quad(R\in E_\eta).
\]
这支付了 \(G(0)=1\) 的归一化项；旧全尺度 \(\lambda_R\ge cR\) 本身不足以扩展到 \(\eta>1\)。

同一族上形成完整的 CET 协方差包络，\(\gamma=3-\eta\in(3/2,3)\)，包含原点、内区、外区与全部 Gaussian 尾。SUI 的环带和轴向谱割线论证在此重建，只使用轴向 delta 测试的正谱表示，不假设任意非轴向标量协方差具有正谱测度，也不将该包络施于随机删边图。

## 3. 两个原概率律上的矩与完成误差

令 \(\xi_R=g(A\triangle X)/(g(A)g(X))\)。有序标记中的物理碰撞全部保留，XOR 只用于源集合。\(E_{p_R}\xi_R=c_R\in[1,3]\)，proper-\(Q_R\) 的标记先验为 \(p_R\xi_R/c_R\)。

在固定 \(E_\eta\) 上，
\[
 \sup_{R\in E_\eta}E_{p_R}\xi_R^{p_0}<\infty
 \quad\left(1<p_0<\frac3{3-\eta}\right),\qquad
 \sup_{R\in E_\eta}E_{Q_R}Z_w^q<\infty
 \quad\left(0\le q<2+\frac{2\eta}{3-2\eta}\right).
\]
第二项直接应用已完整审查的 CET 一般 \(\gamma\) 定理。\(Z_w=(M_a+M_b)/\lambda_R\) 使用真实双整数 current 的完整正支撑，包含正偶重边和孤立根；共享根簇按两个根各计一次。

NWA 完整 current 误差在乘入实际 answered-loss kernel 后分为 \(e_P+e_Q\)，各自质量至多 \(m_R=E_{p_R}(f_R\xi_R)\)。旧 \(E_{p_R}f_R=O(R^{-2/3})\) 和上述原先验矩给 \(m_R=O(R^{-\beta_0})\)，\(\beta_0=(2/3)(1-1/p_0)\)。只在首次可观察时钟命中柱事件上应用 proper 似然转移；后续完成始终保留原律。若 \(q>\max\{2,r\}\)，则
\[
 \int a^r\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 =O\!\left(R^{-\beta_0(1-r/q)}\right).
\]
原 \(P\) 部分使用尾积分，proper-\(Q\) 部分使用实际 \(q\) 矩；没有把尾界冒充同阶矩，也没有用全 current 的 \(Q\ll P\)。

## 4. 可直接使用的固定参数后果

对于每个预先固定的有限 \(r\ge0\) 与 \(0<\kappa<1/3\)，可以先固定一个 \(\eta,p_0,q\)，使某个正上对数密度族满足
\[
 \int(1+a^r)\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|=O(R^{-\kappa}).
\]
若要求正下对数密度，则可取每个 \(0\le r<10\) 和 \(0<\kappa<4(10-r)/135\)。这些参数均先于 \(R\) 固定；不包含端点，不声称一族同时支持全部极限参数。

一个无需临界端点的例子是 \(\eta=5/4,\ p_0=3/2,\ q=6,\ r=2\)：下对数密度至少 \(1/21\)，CET 固定奇数阶 \(n=27\) 已足够，并得到
\[
 \int(1+a^2)\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|=O(R^{-4/27}).
\]

## 5. 来源、独立性与仍缺少的物理环节

旧 [SD](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md)保留记录公式和运行最大值论证的归属；旧 [SG](../../critical-3d-ising-conformal-limit/work/susceptibility-bound.md)与[采用审查](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md)保留增长输入；[SUI](../work/initial-gaussian-likelihood-moments-on-positive-density-scales.md)、[CET](../work/separated-cycle-moments-and-completed-clock-transfer.md)、[GN](../work/general-mark-overlap-and-gaussian-record-approximation.md)与[NWA](../work/natural-input-approximation-and-original-completed-loss.md)保留各自原先验积分、一般包络根簇定理、自然输入及完整误差恒等式。RA/STB 的较早增长应用亦按实际读到的范围记账，不宣称穷尽优先权。

root 自身完整来源范围为 13 件、2429 LF，其中本轮新读或重读 1310 LF、此前亲自全文读过并保留 1119 LF。TGT 自身本轮全文读了同 13 件 2429 LF；双方的 primary 选读和旧作者/审者身份分别列账，不相互继承。原两作者件和完整两审件共四个冻结原件全部保存；规范正文只加两行采用前缀，原稿不改。

后冻 [IC 报告](continuation-input-retention-and-native-prediction-contrast-2026-10-09.md)属于另一个已发表进展，报告已全文读到；其 SQ 邻域、collapse 条件与原输入费用不自动等同这里的记录族。正在另行检查其完整来源量词，不将待读来源回填为 GRC 前提。

本批仍不能支付 NWA21 的原 \(P\)-completed 物理响应、native odd capture、余域源/外部归一化、\(\lambda_R\) 大小时窗中的原 current 混合、Binder 正下界或全实数尺度上的固定幂归一化。也未证明唯一全网格极限、非高斯性及完整共形/OS 结论。工作继续围绕这些实际缺口推进。

完整[来源与采用账](../input/susceptibility-growth-and-completed-clock-powers/source-identities.json)、[作者正文原件](../input/peer-audits/susceptibility-growth-and-completed-clock-powers-2026-10-09/author-main.md)及[B135 真实发布回执](../input/publication-batch135.json)随批保存。预提交清单记录实际父树与非强制 expected-parent CAS 计划；真实发布事件在发生并核验后另记，所有未声明叶子必须保持原样。
