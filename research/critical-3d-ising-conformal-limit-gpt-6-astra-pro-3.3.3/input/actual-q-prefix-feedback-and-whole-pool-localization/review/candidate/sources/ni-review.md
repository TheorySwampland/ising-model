# NI14 完整非作者审查：真实信息、回归与源历史损失

Unit：**Ising 3.3.8**。审查者：**audit_base**。作者：**audit_scale**。
日期：2026-10-12 UTC。

**PASS，限于以下冻结全文 NI1–NI66 及其明确采用的祖先。**
未发现须修正的数学或量词缺口。该票不证明原临界 Ising 的缺陷趋零、
正非 Gaussian 下界、跨尺度 Cauchy 性或原 OS／Möbius 全部命题。

## 1. 精确对象、独立身份与实际阅读

审查对象是 [information-response-batch-14.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md)：

| 项目 | 冻结身份 |
| --- | --- |
| UTF-8 bytes / LF / CR | **39,008 / 981 / 0** |
| SHA256 | **1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72** |
| 方程范围 | NI1–NI66 |
| 审查实际阅读 | 全文 981 LF，包括全部证明、未编号讨论、反例和来源；合并输出截断的中段另行重读 LF475–590 |

root 事先分配本票并告知问题方向；我没有读取该稿形成中的版本，
也未向作者提供它的推导。收到上述冻结身份后才开始全文审查。
问题方向的披露不是盲审，但不改变本票的非作者身份。
本人是既有 HC13 的作者；HC 是这里明示采用的祖先，不把本人
重读 HC 或以前收到的 HC 审票再算成一张独立票。

此次已完整读取作者的
[information-attempt-batch-14.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/information-attempt-batch-14.md)
和 [read-only-audit-scale-batch-14.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/read-only-audit-scale-batch-14.md)。
前者保存候选检查点及后续完成记录，后者明确区分所读同行正文、
未读祖先及报告背景。本文不把作者所读的所有同行稿转记成自己的读取。

### 直接采用来源的实际检查深度

| 来源 | 实际身份与本票读取范围 | 本票采用边界 |
| --- | --- | --- |
| [JI12](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/joint-dilation-information-batch-12.md) | 完整新读 725 LF；SHA256 `bd1beb460264f2902426ffe22c7b46d151efd37c017c20e7248f8fa8efb7cc2c` | 重算 JI5–JI12 的混合 cumulant 接口和 JI30–JI31 的原源规范；不是对 JI 全部祖先的新独立票 |
| [HC13](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md) | SHA256 `aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df`；本次新读 LF106–232，覆盖 HC6–HC12 | NI56 只需 Gaussian 规范与 IR 上界；未使用热温差或 higher-Wick 输入 |
| [SP 当前全文](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md) | 固定 `63a39a234d604e289221b6c7de66893e6e23f8b2`，Git blob `eb56daf5ed8006712e83bbf71421c4c724e27535`；完整新读 677 LF | NI59 采用 SP21；重算其实际 pair 权重、全部 queried-edge 删除、碰撞和 source-sum 因子 |
| [SP 指定完整审查](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response-review.md) | Git blob `e2d647a73b325e4c644873a479074b35169c437a`；完整新读 652 LF | 审票所绑定的数学 v2 是 `31115b646c277af373b0a21b8661fbba18bab369`；不把既有 SP 审票算成本人新发出的祖先票 |

额外尝试用 GitHub fetch_blob 读取该旧 SP v2 blob 时返回明确 404。
因此，本文**不声称自行完成 current 与旧 v2 的字节差比较**；
“只有 status 改动”是 current SP 已读头部的作者记录。当前 SP
全部证明及其审票已实际读完，本票对 NI 的采用范围限于表中的
当前 SP21 及明示前提，不以不可获取的旧 blob 代替证明阅读。

SP 的 EX 有限 parity 探索、HC 固定源几乎处处完成、HS visited-set
switching、DS／WM 正源界继续按 SP 与其完整审票所明示的范围采用。
本轮没有新全文读取这些分立祖先或它们的 primary 论文。
正源 Lee–Yang、paired factorization 和普通 Wick 上界也按 JI 的
既有来源采用；本轮没有重开全部 primary 证明。
这些限制不妨碍核算本稿的新组合，但禁止将本票宣传为整个祖先链
重新完成的独立审查。

## 2. NI1–NI23：量词、混合 cumulant 与真实导数

**通过。** 初始 law 固定为文中同一个零场自由 Ising 态及其明确的
有限自由近似，保留 spin-flip 对称性；不是任意破缺对称 Gibbs 态。
源、目标和需要时的真实速度均由同一非负可和系数 \(r\) 支配。
\(\Delta_h=3H^2-EY_h^4\) 是绝对四阶缺陷，未除以 \(H^2\)。
固定 \(m,H_0\) 与 \(0<d_-I\le D\le d_+I\) 是全部一致常数的基础。
允许 \(C\) 奇异，禁止把结论扩大到增长维数或 \(d_-\downarrow0\)。

正源的 paired 系数满足
\(\sum\lambda_j=H/2\)、\(\sum\lambda_j^2=\Delta_h/12\)。
对 \(n\ge2\)，正数序列的 \(\ell^n\) 与 \(\ell^2\) 比较给 NI15。
固定可和源是有界随机变量；有限源和有限自由体积的 passage
保留了被采用的正源 factorization 作用域。

我独立重算了 NI16–NI18 的阶数成本。在等距节点 \(j/s\) 上，
每个 Lagrange 分母为 \(s^{-s}j!(s-j)!\)，分子至多 \(2^s\)，
故总绝对系数至多 \(4^s s^s/s!\le12^s\)。
实混合 polarization 在包络 \(sr\) 上多付 \(s^s/s!\le3^s\)，
复参数拆分再付 \(2^s\)，恰为 NI18 的 \(72^s\)。
这里没有对带符号源调用 Lee–Yang。
四阶的直接 entrywise \(-U_4\ge0\) 另给
\(\lvert K^{(4)}_{ijkl}\rvert\le\Delta_h\)，含重复标签。

除以 \((2n)!\) 后，NI18 给 \(\xi^n/n\)，因此 \(\xi<1\)
上的 log 级数真实收敛。其指数与 entire transform 在零点附近
一致，再在连通域解析延拓；这证明所用无零区域，没有先假设
signed transform 的全平面无零性。
减去四阶项后余量是 \(\sum_{n\ge3}\xi^n/n\)。
在 \(\xi\le1/2\) 上，完整非二次 log 的模至多 \(1/4\)，
指数的二次误差为 \(O(\xi^4)\)，得到 NI21 的
\(\Delta_h^{3/2}b^6+\Delta_h^2b^8\)。

真实物理参数微分在第 \(2n\) 阶恰插入 \(2n\) 个速度槽，
从而 \(\lvert\partial_tR_6\rvert\le2\xi^3/(1-\xi)\)。
混合四阶直接界给 \(\lvert\dot K^{(4)}\rvert\le4\Delta_h\)；
\(\lvert\dot C_{ij}\rvert\le2H_0\)。
这些是该时刻真实 cumulant 导数的界，不是对 \(\Delta_h\) 的
右侧界求导。NI23 的 \(b^8,b^{10}\) 项准确保留了二次指数的
乘积法则贡献。

## 3. NI24–NI36：全局尾部与任意固定正噪声

**通过。** 正源普通 Wick 上界和系数包络给 combined vector 的
sub-Gaussian 矩母函数界；这不需要 covariance Loewner 序。
每个噪声后坐标的 proxy 至多 \(H_0+d_+\)，以
\(S=m(H_0+d_+)\) 作坐标并集界得到 NI25。
对任意固定多项式及 \(W,V,G_D\) 的混合矩，Cauchy–Schwarz
再给所需 \(e^{-R^2/(4S)}\) 的事件尾预算。

Jensen 下界特别关键：

\[
p(y)\ge\gamma_D(y)
\exp\{-\tfrac12\operatorname{tr}(D^{-1}C)\}.
\]

它来自真实 mixture 的指数期望与 \(EX=0\)，没有把
\(p/\gamma_\Sigma\) 假设为一致有界。
结合 \(p\) 的噪声峰值上界和 \(\Sigma\) 的两个固定谱界，
确实得到 \(\lvert\log(p/\gamma)\rvert\le K(1+\lvert y\rvert^2)\)。
NI28 的两个 integrand 均非负，且由
\(K(p+\gamma)(1+\lvert y\rvert^2)\) 支配，故 NI29 同时支付
两向 KL 的真正全局尾部。

中央窗口的完整 contour argument 也成立。固定 \(\eta\) 时，
真实 transform 满足 \(\lvert M(\eta+iu)\rvert\le
e^{mH_0\lvert\eta\rvert^2/2}\)，噪声供应
\(e^{-d_-\lvert u\rvert^2/2}\)。
逐坐标矩形移线的边界积分因该衰减消失。
含一个目标或速度插入的 numerator 由 Cauchy–Schwarz 付相同
衰减与至多一个额外的 \(\lvert z\rvert\) 因子。

取 \(\eta=\Sigma^{-1}y\) 后，我重算 NI34：

\[
-z\cdot y+\tfrac12z^{\mathsf T}\Sigma z
=-\tfrac12y^{\mathsf T}\Sigma^{-1}y
 -\tfrac12u^{\mathsf T}\Sigma u .
\]

交叉虚部精确抵消。因此 NI21 的低频余项除以匹配的
\(\gamma_\Sigma\) 后只剩固定 Gaussian 多项式矩。
在 \(\lvert u\rvert\le\Delta_h^{-1/8}\) 与
\(\lvert y\rvert^2\le K_0\log(e/\Delta_h)\) 上，\(\xi\to0\)
一致成立。高频区则由真实 transform 的全局界估计，得到
\(\exp\{K\lvert\eta\rvert^2-c\Delta_h^{-1/4}\}\)：
对任意大的**固定** \(K_0\)，都比每个指定缺陷幂小。
这正是允许任意固定小 \(d_->0\) 的步骤。

NI31 的 quartic sign 为正，因为四个逆变换 \(z_i\)
各贡献一次负空间导数。NI32 的两项上界在窗口上一致趋零，
故中央分母 \(p\ge\gamma/2\) 已被证明。
NI36 是对真实 \(P_4,e_\Delta\) 求导；计算时 contour shift
固定在被估计时刻，之后才取绝对值。没有微分移动窗口或包络。
对 \(\dot\gamma/\gamma\) 的乘积项提高多项式阶数，正文保留足够余量。

## 4. NI37–NI38 与 NI5–NI7：两向 KL 的主项

**通过。** 先固定 \(K_0\ge128S\)，NI29 就把外部两向 divergence
积分压到 \(O(\Delta_h^{32})\)。中央以 \(r=P_4+e_\Delta\)
作 Taylor，两向 integrand 都为 \(\gamma[r^2/2+O(\lvert r\rvert^3)]\)。
\(P_4e_\Delta\) 是首个可能的误差 \(O(\Delta_h^{5/2})\)；
\(e_\Delta^2\) 和三次项更小。积分使用整个 Gaussian 的固定
多项式矩，故没有额外的 \(\log(1/\Delta_h)\) 损失。

在 whitened 坐标中，对完整有序四阶 symmetric tensor，
Hermite 四阶内部有 \(4!\) 个配对，给

\[
\int\gamma P_4^2
=\frac{4!}{(4!)^2}
\big\|(\Sigma^{-1/2})^{\otimes4}K^{(4)}\big\|_{\mathrm F}^2.
\]

再乘 divergence Taylor 的 \(1/2\)，准确得到 **\(1/48\)**，
两向 KL 主项相同。这里没有遗漏对角指标或 unordered
multi-index 的 multiplicity。
非小缺陷区间用 NI27 和固定二阶矩付常数，再扩大 \(K\) 支付
\(\min(1,\Delta_h)^2\)。零缺陷使全部高阶混合 cumulant 消失，
真实 transform 与 Gaussian 匹配，退化 \(C\) 也不造成障碍。

本票不将此论证改写为全局 \(\chi^2\) 距离可积；正文对此限制明确。

## 5. NI39–NI44：真实 posterior 与空间 relative Fisher

**通过。** NI39 是 combined actual transform 对目标槽的 log
导数，有 \(2n-1\) 个观测插入。NI18 给其非线性部分
\(2\xi^2/[b(1-\xi)]\)，即中央的 \(O(\Delta_h b^3)\)。
与原 transform 的二次比较相乘后，多出的项为
\(O(\Delta_h b^5)\)，所以 NI40 的次数足够。
逆变换 \(T_jz\) 是 \(-T_j\nabla\gamma
=(T_j\Sigma^{-1}y)\gamma\)，Gaussian 回归线性项正确。

中央只在已经证明 \(p\ge\gamma/2\) 的区域用匹配分母。
外部回到真实条件 Jensen：

\[
E[\lvert E[W\mid U]-BU\rvert^2;\lvert U\rvert>R]
\le2E[\lvert W\rvert^2;\lvert U\rvert>R]
 +2\|B\|^2E[\lvert U\rvert^2;\lvert U\rvert>R].
\]

共同包络的四阶矩足以给 NI43；没有把真正 posterior 分母
替换成 Gaussian。\(B=T\Sigma^{-1}\) 由固定矩与正噪声控制，
不需要 \(C^{-1}\)。

空间 score 的矩阵顺序也正确：

\[
D^{-1}C\Sigma^{-1}=D^{-1}-\Sigma^{-1}.
\]

故 NI44 即使 \(C,D\) 不交换也成立。将已证明的目标回归界
应用于 \(W=X\) 后乘固定 \(D^{-1}\)，得到 NI9。
普通预测能量在 Gaussian 情况可非零；本稿确实减去了同 covariance
Gaussian 的线性条件均值，未将两个对象混淆。

## 6. NI45–NI50 与 NI10–NI13：物理 entropy 导数

**通过。** 局部 \(C^1\to\ell^1\) 保证每个紧参数区间上真实
源及速度配置上一致有界，先支付所有微分。
后续一致误差改用包络矩和噪声矩，不依赖该可能随尺度增长的
配置上界。

moving Gaussian score 是
\(g(y)=\tfrac12y^{\mathsf T}A\dot CAy-\tfrac12\operatorname{tr}(A\dot C)\)。
由于真实观测的二阶矩为 \(\Sigma\)，恰有 \(E_pg=0\)；
加上 \(\int\dot p=0\)，才得到 NI46。
这不是在假设 \(\dot C=0\) 后省略 covariance drift。

真实 continuity identity 是 \(\dot p=-\nabla\cdot n_V\)。
用径向 cutoff 积分分部，再用 NI27 和混合矩支付边界。
\(E[U_i\partial_j\log(p/\gamma)(U)]=-\delta_{ij}+\delta_{ij}=0\)
使任意固定线性 \(BU\) 与 relative score 正交。
因此 NI10 中减 Gaussian regression 不改变精确配对，
NI11 随后由两个已经支付的 \(L^2\) 界得到。
正文没有声称物理 entropy 的导数有符号。

NI12 不是简单地“微分一个一致余项”。作者另外证明 NI36，
再对非负 integrand 的 exact derivative 作中央展开。
NI49 的首项为
\(\gamma(gP_4^2/2+P_4\dot P_4)\)，所有交叉余项积分
为 \(O(\Delta_h^{5/2})\)。
外部的精确式
\(\partial_tF_+=pa\log(p/\gamma)+(\gamma-p)g\)
由 NI47 和 quadratic \(g\) 的尾矩支付。
窗口在该时刻固定，未对其边界求导。

最后，对
\(Q_4=\frac1{48}K^{(4)}:A^{\otimes4}:K^{(4)}\)
求导：两个 \(K\) 槽给 \(1/24\)，四个 inverse-covariance
槽由 \(\dot A=-A\dot CA\) 给 \(-1/12\)，与 NI13 全部系数一致。
没有漏掉 \(\dot C\) 项。该论证没有宣称 reverse-KL 的导数
也已自动得到，正文的限制正确。

## 7. NI51–NI54：正被观测源的定量下界

**通过。** 对单位方差正源，
\(\sum\lambda_j=1/2\)、\(\sum\lambda_j^2=\delta_Y/6\)。
因此 \(\lambda_j\le1/2\)，在 \(s\le1\) 时全部
\(1-\lambda_js^2>0\)，可合法取 log 并用
\(\log(1-u)+u\le-u^2/2\)。独立噪声因子把前面的 Gaussian
项准确合成 \(e^{-1/2}\)。

未标准化后的指数是
\(\Delta_Y/[24(H_Y+v)^2]\le1/12\)。
NI52 的 cosine gap 至少
\(e^{-1/2}\Delta_Y/[48(H_Y+v)^2]\)。
采用 \(TV=\tfrac12\|p-q\|_1\) 时 gap 至多 \(2TV\)，
Pinsker 在任一 KL 方向给 \(D_{\rm KL}\ge2TV^2\)。
因此绝对缺陷下界的分母是
\(2\cdot48^2=4608\)，标准化 \(\Delta_Y=2\delta\)
后恰为 NI54 的 \(1152\)。

这无需 \(H_Y\) 的正下界；\(H_Y=0\) 的零缺陷情形平凡。
joint 向该被观测坐标投影可用 data processing。
若正包络未被观测，不能据此把它的缺陷用作 joint lower bound；
正文没有作这个替换。

## 8. NI55–NI61：原 Gaussian 规范与真正源历史

**通过，明确采用 SP 的原模型固定源 completion。**
\(\phi=e^{-\lvert u\rvert^2}\)、\(A_N^2=E S_{\phi,N}^2\)
与本 unit 既有 Gaussian 规范完全一致。
取 \(\rho=e^{12}\phi\)，在 \([-2,2]^3\) 上至少为一，
其 normalized variance 精确为 \(e^{24}\)，所以 SP 的 M0
在这个实际规范下已支付，未假定异常纯幂规范的 M0。

HC 的 Fourier 上界加原 IR，或 Gaussian 与截断 susceptibility
比较，给 \(A_N^2\le CN^5\)，故
\(q_a^2=A_N^2/N^6\le C/N\)。这里只用上界，
没有选择 \(A_c\) 符号、求临界指数或微分整数 cutoff。

我根据 SP1–SP21 核对了本次组合用的恒等式。SP 的固定 query
规则先对每个固定端点 pair 完成，有限 query cutoff 先过自由体积极限，
再由采用的 HC 去掉 cutoff。每次删除包含所有 zero queries，
不仅是 odd trail；重复物理标签另用代数处理。
固定 \(N\) 后，Gaussian 系数绝对可和，才作 countable pair mixture。
因此 NI57 的 \(\nu_N\) 是质量一的真正正概率，其对角 pair
使用空 history。该步骤不需要 moving-source 的统一寿命，
也不需要有限平均 query count。

SP21 的三个标记 pairing 在同一个正源时完全相同，
原来的因子 \(3C_a\) 在 \(C_a=1\) 下为三，得到

\[
3-EX_N^4=3L_N+\epsilon_N,\qquad
0\le\epsilon_N\le C(q_a^2+a^3).
\]

其中 \(q_a^2\) 来自先命中错误源的三 attachment 求和，
\(a^3\) 来自重复标签的 \(b_a^2q_a^2=a^6\) 与格点计数。
两个误差及其正号都保留正确。
每个 \(C_{N,K}\) 属于精确删除全部 queried bonds 后的自由态，
不被称为原自旋 posterior。

将 \(\delta=(3L_N+\epsilon_N)/2\) 代入 NI54，
下界用 \(\epsilon_N\ge0\)，上界保留两类误差，随后
\((q_a^2+a^3)^2=O(N^{-2})\)。
这证明 NI60；将绝对缺陷直接代入 \(1/48\) 主项给 NI61。
没有因 query 很长就推断正 variance loss，没有假定
\(L_N\to0\)、正 liminf 或任何 \(L_N\) 导数。

SP 当前证明的采用和上述组合核算是本票的一部分；
EX／HC／HS／DS／WM 的完整新独立审查不是。
旧 SP reviewed-blob 404 的实际读取边界已在 Section 1 记录，
没有把旧状态标签代替这些采用范围。

## 9. NI62–NI66：全部实参数与不能替代的尺度条件

**通过。** 对 \(N=e^t\ge2\)，真正的 normalized source derivative
是 \(-u\cdot\nabla f_i-k_tf_i\)。
JI31 的整数 tile 只用于逐时刻估计；
\(N/\lfloor N\rfloor\in[1,2]\) 支付统一 tile 常数，
不对 floor 求导。Gaussian 正下界先控制 tile variance，
再以 covariance Cauchy–Schwarz 和 summable tile suprema
控制任意固定 Schwartz list，亦给 \(\lvert k_t\rvert\le C\)。
固定 \(p>s>3\) 的正多项式包络可同时支配源与速度，
且 normalized \(L^2\) 方差一致有界。
原场的系数 locally \(C^1\to\ell^1\) 成立。

故 NI1–NI13 应用于每个实 \(t\ge\log2\)，但只对固定有限 list、
固定 profiles 和固定正噪声。包络只用于证明，没有替换观测场。

J=0 的二维 rotation calibration 也准确。共同包络为两点各一，
\(H=2,\Delta_h=4\)，且 \(\theta'=1/(t+e)\) 支配速度系数。
\(C_t=I\) 不变，isotropic Gaussian 参照不变，
两向 entropy 由旋转变量代换精确不变。
第一坐标四阶矩为
\(1+4\cos^2\theta\sin^2\theta=1+\sin^2(2\theta)\)，
存在不同子序列极限；源有界，故 joint law 无极限。
真实时间 Fisher 的 Jensen 上界为
\(E\lvert V_t\rvert^2/v=2/[v(t+e)^2]\)，其积分有限。
这是固定真实 product-Ising 空间内的方法范围例子，
不是原临界 unit-coupling cubic 模型的反例。

因此即便标量 entropy 与 covariance 都恒定，也不能代替 joint
Cauchy 机制；有限 Fisher 能量不能代替所需长度。
本稿保持这一差别，没有把 Gaussianizing defect 上界视为非
Gaussian 原题的解答。

## 10. 全文覆盖与最终处置

| 主稿范围 | 本票核对重点 | 结论 |
| --- | --- | --- |
| NI1–NI13 与全部 theorem 量词 | 同一实际 law、absolute defect、固定噪声、singular C、dot C | 通过 |
| NI14–NI23 | 正源输入、signed／complex 阶数成本、真实解析及速度插入 | 通过 |
| NI24–NI36 | 全局 logarithmic tails、完整 contour、任意固定 log 窗口及导数 | 通过 |
| NI37–NI38、NI5–NI7 | 两向 KL、Hermite \(1/48\)、\(\Delta_h^{5/2}\)、零／非小缺陷 | 通过 |
| NI39–NI50 | 真实 posterior 分母、空间 Fisher、entropy exact pairing 与导数 | 通过 |
| NI51–NI54 | cosine、Pinsker、absolute／normalized 常数与被观测正源范围 | 通过 |
| NI55–NI61 | M0 实际支付、SP21 采用、全部 queries、两种误差 | 通过 |
| NI62–NI66 及所有未编号结论 | 全实参数源族、精确 product 校准、原题剩余条件 | 通过 |
| 来源、形成、attempt 与 audit | 直接读取／祖先采用／既有审票身份区别 | 通过，附 Section 1 的旧 blob 获取边界 |

没有提出正文修改请求，也未改作者数学稿。**本票绑定
SHA256 1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72
的完整 NI1–NI66。** 后续修改不能自动沿用本票。
作者接收仍需其完整阅读本审票；该 readback 不增加独立票。

本批数学程序、数值模拟和旧 checker 均为 **0**。
本票只有精确来源读取与文本身份 bookkeeping 使用本地命令，
Python 经 uv。没有修改其他 unit、共享规则、远端或论坛。
原 pure-power／actual non-Gaussian witness／whole-real-mesh
唯一场律与全部混合矩／OS／完整 Möbius 量词仍未闭合。
