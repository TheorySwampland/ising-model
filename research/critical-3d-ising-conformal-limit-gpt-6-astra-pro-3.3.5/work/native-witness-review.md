# NW 原 current 删除响应的完整非作者复核

2026-10-08，第十五批。审稿者：spectral_coercivity；作者为 native_witness。
本审稿者没有参与 NW 的写作、推导或冻结前检查。
已完整读取 [NW 主稿](native-witness-response.md) 及其 source，重构 NW1–NW28 全部证明。
结论为 **PASS，限于正文声明的有限模型、原 law、同 SQ 和极限次序**；无必须修改的数学问题。

审读 main：388 LF、21437 bytes，blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132，
SHA256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3。
审读 source：358 LF、22794 bytes，blob 09927b54a6aa6020765d381163598d7aaffb2c55。
读取范围、输入哈希和独立检查见 [审读来源](../input/native-witness-review-source.json)。

新的平均删除协方差预算成立；一般指定命中子和的非正曲率、真实 Gaussian 输出的
chi-square 预算、正 native witness 和原非高斯共形全极限仍未证明。

## 1. 输入、读取及独立性边界

完整读取固定起点 ref 下 CL 主稿；其非作者 review 定向读取 LF 1–175，
覆盖 normalized partition、signed ghost、真实条件 observable、一次 pin 及二次曲率。
由这些明确的有限恒等式重新重构 NW 的 current 输入，
没有登记 HP/CS 等所有祖先为新一次全文审查。
定向读取 HG LF 1–150，核对真正嵌套的是 \((Y,\sigma_I)\supset Y\)，
及 HG9–10 的同支持正 envelope 比较；NW 没有采用 HG 的 DSS 常数去控制新 \(\Xi_C^G\)。
读取 PC 的同 SQ 定义/PC20–22 及其完整 review，
把原 Gaussian 源的 selected-scale 上包络作为明确继承输入；
没有重证该 SQ 的全部 susceptibility/Hardy 历史。
重读本单元 NPR LF 1–194，核对原 native odd record、physical 重复 marks、
独立新自旋样本和有限 native/augmented 比较。

本次没有运行或导入 NW 作者的脚本。
另写独立两 current 支持枚举，见 §10；它与作者通过 partitions 递推 W 的算法不同。
没有另采用新的外部定理作为 NW 前提。

## 2. 原 law、归一化和 signed-field identity

归一化 \(Z_U=2^{-|U|}\sum e^{\cdots}\) 正好等于 zero-field current partition。
一个完整 source-plus-vacuum union 分量 C 外的权重是 \(Z_{\Lambda\setminus C}^2\)，
crossing currents 都为零，因此
\[
 \sum_C W_{xy}(C)a_C^2=G_{xy},\qquad
 \sum_CW_X(C)a_C^2=V.
 \tag{RNW1}
\]
ordered endpoints 的质量为 \(b_xb_yG_{xy}/V\)。
重复 endpoints 取消的是 parity source，而非 physical mark；
\(W_{xx}(\{x\})=1\) 必須保留。零 source partition 的通道质量为零，无需对它条件化。
W 的正性只逐项使用，未推断每个矩阵 \(W(C)\) 半正定。

带实场的 covariance identity 保留常数一。
有限图加一枚 ghost，每个 signed ghost coupling 按幂级数展开；
绝对级数由绝对值耦合支配，固定 total current 的 switching 不改变符号。
磁化乘积对应源分量连 ghost 的部分，相减留下完整 C 避免 ghost，
其外部权为 \(Z_{\Lambda\setminus C}(h)^2\)。
对 \(x=y\) 同样是保留根的真空通道；单点校准
\(\cosh^2h\,\operatorname{sech}^2h=1\) 核对无二倍因子。
故 NW3 对任意实 h 成立，但没有建立 signed-current 概率 law。

## 3. 纯噪声 alternative 与完整 posterior

删域输出的坐标 \(I\cap C\) 是纯 Gaussian 噪声。
将两个输出对同一标准 Gaussian 密度展开，准确得到
\[
 D_C=e^{tq(C)/2}r_C(h)/a_C,\qquad E_{P_t}D_C=1.
 \tag{RNW2}
\]
若把这些坐标换成独立公平 spin 的信号，会多出 cosh 因子，NW5 即不成立。
有限 mixture 密度严格正；固定率、时间下密度比至多按 \(\exp(C|y|+C)\) 增长，
故用到的二阶矩有限。方向是 alternative 相对于原输出。

RNW2 给 \(E r_C=a_Ce^{-tq(C)/2}\)。
将 NW3 的实际 conditional variance 平均，再把每个 second moment 分为均值平方和方差，
恰得 NW7–NW8。减去的项为
\(\sum_CW_X(C)\operatorname{Var}_{P_t}r_C\ge0\)，不可删后仍保持等号。

NW9 亦成立：固定外部 spins，对 C 上均匀自旋求 incident energy 和内部 field
的期望为零。Jensen 使 C 的局部配分因子至少一，故 \(r_C(h)\le1\)。
于是 \(E r_C^2\le E r_C\)，但原 partition 比的代价 \(a_C^{-1}\) 必須保留。

## 4. hard-minus-Gaussian 的负平方项与 pin 次序

仅对 \(C\cap I=\varnothing\)，同一个原 observable
\(L_C=\exp(-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e)\) 满足
\[
 E[L_C\mid Y]=r_C(h),\quad E[L_C\mid\sigma_I]=r_C^I,\quad
 E[r_C^I\mid Y]=r_C(h).
 \tag{RNW3}
\]
末式使用给定 \(\sigma_I\) 后噪声独立于其余 spins。
不是把 \(\sigma(Y)\) 与 \(\sigma(\sigma_I)\) 错认为直接嵌套；
实际先加入 \((Y,\sigma_I)\)，再投影回 Y。正交性给
\[
 E(r_C^I)^2-E r_C(h)^2=E(r_C^I-r_C(h))^2.
 \tag{RNW4}
\]
将避免 I 与命中 I 的 terms 分开，即得 NW10 的两行符号和索引。
HG9–10 的 conditional FKG envelope 适用：给定 Y 后耦合仍非负，
外场任意实，hard predictors 的和差递增。
它保留同支持正 envelope，没有将 exterior 目标移到观察域。

NW16 则先固定独立 native geometry S，再条件于 Gaussian Y，
在实际 \(\mu_h\) 中揭示 \(\sigma_S\)。
此时必须用含 C 内 field 取消项的 \(L_{C,h}\)；正文明确了该项，
故相同 conditional-ratio variance 分解成立。
这与先 hard pins 再 Gaussian 的其他初始预算不是未经证明的交换。

## 5. Itô 补偿及 restricted sum

连续记录的 Bayes 密度给 \(dh_i=q_im_i\,du+\sqrt{q_i}\,dW_i\)。
若 \(i\notin C\)，记 \(d_i=\widetilde m_i-m_i\)，则
\[
 \partial_i\log r_C=d_i,\qquad
 \partial_i^2\log r_C=-2m_i d_i-d_i^2.
 \tag{RNW5}
\]
代入 Itô，对 r 而非 log r 求漂移，所有此类项相消。
若 \(i\in C\)，分子不依赖 \(h_i\)，\(\widetilde m_i=0\)，
原二阶导数为 \(-(1-m_i^2)\)，最终留下 \(-q_i r_C/2\)。
NW11 的负补偿及 \(D_C=e^{uq(C)/2}r_C/a_C\) 的 martingale 形式准确。
删去坐标没有剩余 spin variance 一。

对 \(r_C^2\) 使用 Itô 得 \(\rho_C[\sum_iq_i(d_i)^2-q(C)]\)；
NW12–NW14 和 \((\Xi_C^G)'=E[D_C^2\sum_iq_i d_i^2]\) 因而成立。
固定有限时间，r≤1、d 有界且有限率和，期望与积分合法。

固定其它场，以 \(m_i\) 参数化，存活 ratio 仿射，
命中 i 的 ratio 平方正比 \(1-m_i^2\)，故
\({\cal H}=A_2m_i^2+A_1m_i+A_0\)。
只观察第 i 个 Gaussian 坐标时，
\(dm_i=\sqrt{q_i}(1-m_i^2)dW_i\)，
生成元恰为 \(q_i(1-m_i^2)^2A_2\)。
这核对了 NW14 后的曲率因子，未假定 \(A_2\le0\)。
总和 \(T=\Lambda\) 时 posterior variance 的漂移为
\(-\operatorname{Cov}_h(X,\sigma_i)^2\)，给 NW15。
指定 hit-T 子和没有相同解释，不能以总和符号替代它。
零场初始 \(d_i=0\) 也不能外推到 signed-field 路径。

## 6. native-after-Gaussian 与两个几何律

S 来自一条原 sourced current 的 marked odd component；
C 来自另一独立 source-plus-vacuum experiment。
S 及 metadata 独立于新 spin/noise 样本，条件于 S 不改变 Gaussian 输出 law。
NW16 按原 S、原 C 和原 \(P_t\) 积分，不是 posterior-current law。

原有限比较给 \(E_S{\cal H}_0(S)\le(2\delta-\delta^2)V\)。
normalizer 是原 endpoint mixture；NPR 的 inside-record 因子
\(1-h=sEa^2\)、\(1-\rho=sE(ab)\)、\(0<a\le b\le1\)，
经 Cauchy–Schwarz 和 Jensen 给此比较。
墓地/全部删除情形 \(s=0\) 时两概率都为一，没有零分母。
对 NW12 积分并平均 S 得 NW17。
正漂移预算仍未证；初始 native energy 或 weighted initial magnetization
预算没有控制该时间积分。完整 infinite native record 没有得到新的无前提 passage。

## 7. 四阶删除恒等式与 two-visit 余项

零场使 \(\partial_i r_C(0)=0\)，而
\(\partial_i\partial_jr_C(0)=-a_CB_C(i,j)\)，complement covariance 补零。
在 NW3 微分给
\[
 \kappa_4(X,X,\sigma_i,\sigma_j)=-2\sum_Cw_CB_C(i,j).
 \tag{RNW6}
\]
这证明 NW18；与 \(b_ib_j\) 收缩给 NW19。
对角及与 source 重合的 labels 自然保留。
domain comparison 只证明 \(0\le B_C(i,j)\le G_{ij}\) 逐项，不使用 B 半正定。

初始 \(d_i=0\)、\(\partial_jd_i=-B_C(i,j)\)，
\(\rho_C\) 的扩散系数也为零，故
\[
 (E\rho_C)''(0)=
 w_C\left[q(C)^2+\sum_{i,j}q_iq_jB_C(i,j)^2\right].
 \tag{RNW7}
\]
另一方面 \(c_i=\operatorname{Cov}(X,\sigma_i\mid Y)\) 的 diffusion 为三阶 cumulant，
零场时为零；drift 为 \(-\sum_jq_jc_jG_{ij}\)。
利用 \(P_G'=\sum_iq_iE c_i^2\)，得
\[
 -P_G''(0)=2F^{\mathsf T}D_qGD_qF.
 \tag{RNW8}
\]
两式相等并除 V 给 NW20，非负 q 上的二次多项式恒等式给 NW21。
对角 \(B_C(i,i)=1_{i\in C}\)，左边为 \(2{\cal Q}(i\in C)\)，
还原 \({\cal Q}(i\in C)=F_i^2/V\)，确认因子二。
非对角保留的 \(E B_C(i,j)^2\) 是原 two-visit 上界的精确余项。

## 8. 同 SQ 的弱尾截断与 Gaussian 参照 KL

NW23 用 GKS 对零场偶单项式的 covariance 非负；
X 的非负系数使展开系数也非负。重复标签只把部分单项式化为常数。
所以 \(\bar B\le F_iF_j/V\)，进而
\[
 0\le c(i,j)\le\eta^{-2},\qquad
 \int c\,d\mu_N^{\otimes2}=\eta^2\delta.
 \tag{RNW9}
\]
对原正源 \(0\le\delta\le1\)：前者也从 NW19 非负性得出，
后者由 \(EX^4\ge(EX^2)^2\) 给出。取 \(L=\delta^{-1/2}\) 因而确有 \(L\ge1\)。

单点概率上界 \(CN^{-3}\) 和三维球计数给 K 的 weak-L2 尾。
截断半径小于一时集合为空，涵盖对角原子及 K 的有限最大值。
逐项 \(B_C^2\le G B_C\) 允许
\(\int Kc\le C(L\delta+L^{-1})\)，得 NW25。
点态红外包络给 weak-L3 尾
\(\Pr\{G/a>L\}\le C\min(1,\rho^3L^{-3})\)，
layer-cake 一阶尾矩为 \(C\rho^3/L^2\)；
取 \(L=\rho\delta^{-1/3}\) 给 NW26。
\(\delta=0\) 时 RNW9 直接使 c 几乎处处零。

Gaussian 参照 KL 是 \(-\log\det\) 的二分之一 Bregman divergence。
置 \(D=A_C-A\)，两端及直线插值均至少 I，则
\[
 D_{\rm KL}(N(0,A_C)\Vert N(0,A))
 =\tfrac12\int_0^1(1-s)
   \operatorname{Tr}(A_s^{-1}DA_s^{-1}D)\,ds
 \le\tfrac14\|D\|_{\rm HS}^2.
 \tag{RNW10}
\]
此处 \(t\ge0\) 是 Gaussian channel 时间。
即使 B 不半正定，\(\|A_s^{-1/2}DA_s^{-1/2}\|_{\rm HS}\le\|D\|_{\rm HS}\) 仍成立。
NW27 的 \(1/4\) 正确；Pinsker 只给 Gaussian 参照的 TV，
没有比较真实 Ising Gaussian-mixture 输出的 \(\Xi_C^G\)。
平均 HS 小量没有给真实 likelihood 指数尾或三阶分量质量矩。

## 9. outer-first 极限与完整题面边界

NW28 固定 N 后才让真实 free outer box 增大；
q 始终是无限态给定的 \(w_i/\lambda_N\)。
由 \(G_L\le G\)、\(F_{L,i}\le\lambda_N\) 和充分大 L 时 \(V_{N,L}\ge V_N/2\)，
RNW9 的上界常数一致。
固定 N 的 w 绝对可和，二、四阶 spin moments 收敛，
\(\delta_{N,L}\to\delta_N\)；同一截断估计给所写 limsup。
outer threshold 可依赖 N，不需构造无限 C law 或交换 current/尺度极限。

finite target/observation window 的 hard/Gaussian energies 收敛可由有限 spin mixture 直接核对：
相同 observation kernel 下能量有一致二阶上界，有限 prior atoms 收敛使能量连续。
随后用 L2 contraction 恢复固定 N 的可和目标，
两套 sigma-fields 分别递增，projectors 各自在 L2 收敛。
差值未必单调，保留依次 liminf 正确。
同 SQ 的缺陷参数预算既不证明 \(\delta_N\to0\)，也不是正 Binder 下界。
没有选新子列、假设两侧纯幂，或将其改为题面全部实网格 full law 定理。

## 10. 独立原 current 校准与处理结论

实际执行 scratch 的 batch15_native_witness_review_check.py，
命令为 uv run --offline python batch15_native_witness_review_check.py，结果 PASS。
未读取、导入或运行作者脚本。

独立算法先除去每条边的 \(\cosh^2J\)，准确压缩两 current 的边状态为五类：
双偶不占据权 \(1-t^2\)、双偶占据权 \(t^2\)、仅第一奇权 t、
仅第二奇权 t、双奇权 \(t^2\)，其中 \(t=\tanh J\)。
按两份 parity、完整 union component 及所有 ordered marks 直接求和；
不是截断 current 整数，也不是由方差恒等式递推 W。
全质量与独立 spin partition 枚举的 V 精确一致。

七个 fixtures 为单点、单边、三点路径、三角、四圈、三叶 star 和不连通双边，
包含源零坐标、重复 marks 和零相关通道。
全部使用 Fraction；931 个 pair-support 配置中 169 个满足有关 parity 条件。
检查 71 项 NW18、71 项 NW21、7 项 NW20，
21 个 signed-field covariance 分解、63 个总 filtering generator 恒等式，
以及所有 hard sets 的 70 项负平方恒等式。
三点路径精确还原 \(P_H=1/5\)、hit \(=17/81\)、negative square \(=4/405\)。
这些是实际有限 Gibbs/current 计算，无临界数值或一般 restricted-curvature 符号推断。

作者两项可解析失败也成立。
单 spin 的纯噪声与 BPSK mixture 在正强度时不同，所以 \(\Xi_C^G>1\)，
残余严格大于误删该因子所给的 \(e^{-tq}\)。
三点路径的 ratio 依赖端点乘积；
有限 Gaussian 强度下实际 posterior 对两种乘积都保有正质量，
故 NW10 的相应负平方继续严格正。

未发现需作者修正的数学、归一化或范围问题。
作者曲率筛查的“无正候选”不被本审稿当作证明；
正 native witness、NW17 正漂移平均和 NW6 真实输出 chi-square 控制保持开放。
本审稿不修改主稿，不扩张其定理或出版权限。
