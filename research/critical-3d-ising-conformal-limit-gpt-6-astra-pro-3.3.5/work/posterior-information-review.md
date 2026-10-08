# 非作者完整独审：弱微观观察下的完整后验响应

2026-10-08 UTC，第十三批。审稿者 spectral_coercivity；作者 nonlinear_frontier。

**结论：PI1–PI30 在作者声明的原概率律、正线性包络与继承的 NPR 接口内通过。**
本次全文读取最终 [作者正文](posterior-information-response.md)，独立重构了 C4 hybrid 常数、完整后验值的概率尾、全实尺度的固定阶 Wasserstein 比较、随机标量 posterior law、原 native 坐标删除及独立自旋反例。
没有用作者数值积分代替证明，也没有要求更换实际模型。

完整数学审读正文：457 行、29,982 bytes，Git blob 4656527ae25691e86565ca0ab388a40ba92d25e8，SHA256 961bfcd14058a3f50dd540014711788eef9b712747cdb323c327651ed4662ae7。
该次作者来源记录：Git blob 43b1149c1bbde8b75f94f22b2318b5425bc8f582，SHA256 e459d127b24e1264e55fba36b6cbf93958a740e891475200c17be74b4a667b10。
审查完成后，作者仅把首页和末尾两处 pending-review 导航改为指向本独审。逐字逆转这三处替换精确恢复上述数学稿 blob，已用 uv run 核验，没有公式、证明、假设或限制变动。最终发布绑定正文为 457 行、30,132 bytes，blob 3c3de1bf4a74514d440c4248446661dfc439c2c5，SHA256 73119f40e5dda2212a519ba115f9b4c4b5eaddb3a779d884524a27ec3f48d1d8；对应作者 source 为 blob a51655f3f24db3b4296d56328552b7dc3c843038，SHA256 2be9f5d25f6192e4a8c18a5b6bc9641dc82b07239e26e9ec2c01542dd4631d25。
精确读域和文件身份另见 [独审来源](../input/posterior-information-review-source.json)。

## 1. 初稿记录、采用范围与来源信用

首次读取的作者稿为 455 行、29,507 bytes，blob 1ffa2f22e2b254e2d557c18fee43250fb5dd47f7，SHA256 86430f4f232d469f1bfa67fe86d542090e7c67c58ac82426c5849358a4070fab。
首次合并输出有截断，随后定向补读 280–455 行，并在作者最终冻结后再次单独全文读取 457 行最终稿。
并行审读期间作者只新增了 §10 的范围澄清：PI21 控制 \(\sqrt\alpha\) 主阶后验，不控制减去最优线性 score 后假想的 \(\alpha^{3/2}\) 余项。
本次未发现需要修正的初稿数学错误；没有把这项澄清记作发现并修复了一个不存在的数学反例。

本次直接阅读并采用：

- 同行 EG 全部 321 行；采用其有限 binary filter、hybrid background 与 EG10a，独立重建相关计算。EG10a 的 review 参与信用按 EG 原稿保留。
- 同行 GLM 第 1–185 行；只采用有限 GLM1–GLM7 的 likelihood 曲率和双 Poincaré 论证，用于 PI27 的独立自旋校准。后面的 SQ 空间增长链不作为本次输入。
- 本单元 NPR 第 1–180、305–572 行；采用实际有序 pin 耦合、原 native 定义及 NPR8–NPR9、Gaussian convolution 与红外校准。完整重读其 358 行非作者独审，继承其中明确的 NP/HP/NA/SV 范围，没有重新全文审计这些祖先文件。
- 一级 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，有限设定、signed/infinite field 约定、Theorem 1.1/(1.3) 与 Corollary 1.3/(1.4)，本次直接重开相关完整陈述。当前用途只需归一化单 pin 半跳；不声称重新审计整篇 induction proof。

同行 EG/GLM 的独审文件在作者 source 中有准确身份。本审稿者没有把作者对它们的全文阅读冒充为自己的全文阅读；这里依靠本次重建有限论证和上述明确输入。
实际三维红外与普通 Wick 来源继承 NPR 已审范围，非本次新增全论文审计。
固定仓库基线为 70e34b605c38eb19655a9b235adc11d8d1caf010，各采用文件重新计算 blob 并与完整 tree 核对。

## 2. PI3–PI5：非线性半跳与能量比较

有限 pair couplings 非负，原场为零，\(X=\sum_xa_x\sigma_x\)、\(a_x\ge0\)。
在任意既有 hybrid 记录 \(O\) 下，Gaussian likelihood 只增加实单点场，erasure successes 只产生共同 signed pins；absence flags 独立于自旋。
原 pair couplings 没有改变。

在待观察 \(i\) 处保留有限背景，取 DSS 的非负扰动 \(h_i=+\infty\)，其他处扰动为零。
共同已有 pins 可以是任意符号；在这些点 \(h=0\)，所以满足原定理的非重叠无限场条件。
零场参考律在 \(\sigma_i=\pm1\) 下的均值半差恰为 \(G_{xi}\)，包括 \(x=i\) 的值一。
若 \(i\) 已钉住则没有新信息，不取零方差的商。

共同热浴单调耦合给 \(X^+\ge X^-\)，因此对任意 Lipschitz \(f\)，
\[
 |b_{f,i}|
 \le\operatorname{Lip}(f)b_{X,i}
 \le\operatorname{Lip}(f)\sum_xa_xG_{xi}
 =\operatorname{Lip}(f)d_i.
\]
不要求 \(f\) 单调或有界。
这一步不能把正 \(X\) 换成任意 signed 目标并继续使用其真实协方差；作者已明确保留正包络。

因为新增 channel 只依赖 \(\sigma_i\)，条件于 \(\sigma_i,O\) 后的目标分布不再依赖 channel。
任何二值函数都是常数加自旋的一次函数，于是 PI4 是精确完整条件期望恒等式，未截断后验多项式。

令 \(m=E[\sigma_i\mid O]\)、\(v=1-m^2\)，Gaussian channel 的后验自旋能量记 \(M(s,m)\)。
标量线性 predictor 给
\[
 M(s,m)\ge\frac{sv^2}{1+sv}.
\]
在 \(s=\pi/(1-\pi)\) 下，
\[
 \pi v-\frac{sv^2}{1+sv}
 =\frac{\pi v m^2}{1+sv}\le\pi m^2.
\]
另一方面 Gaussian filter 给 \(M'(s)\le v-M(s)\)，从而 \(M(s)\le sv\)。
故
\[
 -\pi s\le\pi v-M(s,m)\le\pi m^2.
\]
这是逐背景 bound；\(b_{f,i},m,O\) 可以相关。

预测 \(\sigma_i\) 时，其他每个 erasure/Gaussian coordinate 分别贡献至多
\(\pi_jG_{ij}^2\) 或 \(s_jG_{ij}^2\)。
从原零均值开始，martingale 正交性给 \(E_Om^2\le2\beta_i\)。
这里必须排除自身 coordinate \(i\)，也不能先条件于 hard native spins 后仍把起始能量当零。
将半跳界逐点放入上述两侧比较，再作 adjacent hybrid telescope，精确得到 PI5。

## 3. PI6–PI11：C4 常数的独立重算

固定相同背景 \(O\)，后验向量都具有形式 \(z+b\Delta\)，其中 \(|b|\le Ld_i\)，且两种 channel 的 \(\Delta\) 条件均值均为零。
不同 channel 不要求存在一个共同逐样本比较。

Erasure 的非零增量为 \(\sigma_i-m\)，概率为 \(\pi\)。
直接对 \(\sigma_i=\pm1\) 求和给
\[
 E\Delta^2=\pi(1-m^2),\quad
 E\Delta^3=-2\pi m(1-m^2),\quad
 E\Delta^4=\pi(1-m^2)(1+3m^2)\le4\pi.
\]
PI8 的符号和系数正确。

Gaussian 的 Bayes 后验为
\(m_t=\tanh(\operatorname{atanh}m+Y_t)\)，
\(Y_t=t\sigma_i+B_t\)。
其 innovation
\(W_t=Y_t-\int_0^tm_u\,du\) 是观察滤过中的 Brownian motion，故
\[
 dm_t=(1-m_t^2)dW_t.
\]
所有系数有界；端点是完整路径的充分统计量。
写 \(\Delta_t=m_t-m\)、\(g(z)=(1-z^2)^2\)。
二阶 Itô 给 \(E\Delta_t^2\le t\)。
又 \(|g'|\le4\)、\(E\Delta_t=0\)，所以
\[
 |E[\Delta_tg(m_t)]|
 \le4E\Delta_t^2\le4t.
\]
三阶 Itô 的系数是三，四阶的系数是六，因此
\[
 |E\Delta_s^3|\le3\int_0^s4t\,dt=6s^2,\qquad
 E\Delta_s^4\le6\int_0^st\,dt=3s^2.
\]
三阶估计保留了 martingale 抵消；不是用绝对三阶矩的 \(s^{3/2}\) 界。

对 \(H\) 在 \(z\) 处展开到三阶，四阶 remainder 至多
\(H_4|b|^4|\Delta|^4/24\)。
常数项、一次项分别精确抵消。
三个余下系数重算为
\[
 \tfrac12 E|\pi v-M|
 \le\tfrac12\pi(2\beta_i+s_i)
 \le\pi(\beta_i+\pi_i),
\]
\[
 \tfrac16\{2\pi E|m|+6s_i^2\}
 \le\pi\left(\frac{\sqrt2}{3}\sqrt{\beta_i}
                       +4\pi_i\right),
\]
\[
 \tfrac1{24}(4\pi_i+3s_i^2)
 \le\tfrac1{24}(4\pi_i+12\pi_i^2)
 \le\tfrac5{12}\pi_i.
\]
依次乘 \(H_2L^2d_i^2,H_3L^3d_i^3,H_4L^4d_i^4\)，得到 PI6 的全部常数。
背景 \(O\) 在相邻 hybrid 实验中具有相同边缘律，所以可求和得 PI7。
用 \(d_i\le d_*\)、总预算 \(D_E\) 得 PI11。
二阶导数有界时 \(H\) 至多二次增长；有限模型中积分无问题，后面的概率尾足以支付极限。

## 4. PI12–PI14：完整后验值的尾与矩

按确定顺序揭示全部 erasure coordinates。
包括 absence flags 后，每步增量仍为
\(b_{f,i}\xi_i(\sigma_i-m_i)\)。
其条件均值零，跳界 \(b=2\operatorname{Lip}(f)d_*\)，条件方差和不超过
\(V=\operatorname{Lip}(f)^2D_E\)。

若 \(|D|\le b\)、\(ED=0\)，则
\(E|D|^r\le b^{r-2}ED^2\)。
配合 \(r!\ge2\cdot3^{r-2}\)，条件指数级数给
\[
 E[e^{tD}\mid\mathcal F]
 \le\exp\left\{\frac{t^2E[D^2\mid\mathcal F]}
                         {2(1-tb/3)}\right\},\quad 0\le t<3/b.
\]
逐步条件化乘起来，再取
\(t=u/(V+bu/3)\)，得到
\[
 P\{|M-E M|\ge u\}
 \le2\exp\{-u^2/[2(V+bu/3)]\}.
\]
正是 PI12 的常数。
零预算或常量目标时 predictor 恒定，退化分支直接解释，不依靠零分母式。

Gaussian channel 可以逐站点串接连续 filters。
在第 \(i\) 段内，给定该段之前的记录及 \(\sigma_i\)，目标条件均值不依赖后来该段的噪声，所以 \(b_{f,i}\) 在该段是常量。
整个目标 martingale 的总二次变差至多
\[
 \sum_i\operatorname{Lip}(f)^2d_i^2s_i
 =\operatorname{Lip}(f)^2D_G
\]
逐样本成立。
指数 martingale 与上述确定 quadratic-variation bound 给 PI13。
此处不需要在 Gaussian outputs 上假定一个独立自旋 prior。

通过 \(E|M|^p=p\int_0^\infty u^{p-1}P(|M|>u)\,du\)，
Bernstein 分母可分别归入 Gaussian 尾和指数尾，给
\(C(\sqrt{pV}+pb)\)；
纯 Gaussian bound 给 \(C\sqrt{pV}\)。
这证明 PI14 对每个实 \(p\ge2\) 的形式。
它是完整后验均值随机值的概率尾；不能改称 raw-spin/Walsh/Hermite 次数尾。

## 5. PI15–PI21：全实尺度、缩放成本与 Wasserstein

NPR 的 Gaussian convolution 身份不需要 \(G\) 可和：有限 Bochner 协方差测度乘以非负 Gaussian Fourier series 即可证明 \(F_N\) 正定，故 \(F_N(i)\le F_N(0)=\lambda_N\)。
\[
 V_N=\sum_rG(r)e^{-|r|^2/(4N^2)}
                  \sum_xe^{-|x+r/2|^2/N^2}
 \ge cN^3\lambda_N
\]
对所有实 \(N\ge1\) 成立，因为内部 theta 和对平移中心有一致下界。
继承的三维红外界给 \(\lambda_N\le CN^2\)，而自相关项给 \(\lambda_N\ge1\)。
所以 \(d_*^2\le C/N\)，没有使用纯幂指数或特选尺度。

令 \(S=\operatorname{diag}(\alpha w_i/\lambda_N)\)。
对正权向量 \(\sqrt w\) 的 Schur 检验给
\(\|\sqrt S G\sqrt S\|\le\alpha\)。
有限窗口上 \(dd^{\mathsf T}\preceq G\)，故秩一算子范数给
\[
 D_G=\|\sqrt S d\|^2\le\alpha.
\]
这是秩一范数估计，不是把一个迹误界为全算子的范数。
再由 \(G_{ij}^2\le G_{ij}\) 得 \(\beta_i\le\alpha\)，且 \(\pi_*\le\alpha\)。
这里只使用粗而全尺度有效的 row bound；没有采用同行 SQ 增长输入。

将 \(H\) 的第 \(r\) 阶导数乘上 \(\alpha^{-r/2}\)，PI11 的三项成本分别为
\[
 C\alpha,\qquad C(N^{-1/2}+\sqrt{\alpha/N}),\qquad
 C/(\alpha N).
\]
因为 \(\alpha\le\alpha_0<1\)，中间第二项被 \(CN^{-1/2}\) 吸收。
因此 PI19 的全实尺度界正确。

若 \(\alpha_N\to0,\alpha_NN\to\infty\)，归一化 erasure 跳界
\(d_*/\sqrt\alpha\le C(\alpha N)^{-1/2}\to0\)。
PI14 同时给任意固定高阶 \(p\) 的一致矩界。
对有限维向量，坐标数固定，故向量的 \(r\) 阶矩在任意固定 \(r>p\) 上一致有界，支付 \(p\) 阶矩 UI。

审查 PI21 时可用如下无指定共同极限的论证：
若两 law 的 \(W_p\) 距离沿一列保持正，先由紧性各取共同进一步子列使二者都弱收敛；
PI19 对固定光滑紧支测试使两个极限相同；
更高固定矩的 UI 使每个弱收敛升级为 \(W_p\) 收敛。
三角不等式矛盾。
因此不需要先证明任何一个 posterior 向量独立收敛，也不需要 \(X_N\) 有标度极限。

这一结论只提供 law-level couplings。
任意预先指定的共享噪声实现不必接近。
归一化是 \(\sqrt\alpha\) 主阶，不是 \(\alpha^{3/2}\) 的 nonlinear regression residual；最终新增澄清正确。

## 6. PI22：随机 \(\mathcal P_1\) 后验 law

设 \(\nu_{\mathsf A}=\operatorname{Law}(X\mid\mathsf A)\)。
tower property 给
\(E\int x^2\,d\nu_{\mathsf A}=EX^2=1\)，而非声称每个随机后验的二阶矩都至多一。

确定集合
\[
 K_M=\left\{\nu:\int x^2d\nu\le M\right\}
\]
在 \(W_1\) 拓扑下紧：
二阶矩控制 tightness，且
\(\int_{|x|>R}|x|d\nu\le M/R\) 一致控制一阶尾；
弱极限以 Fatou 留在 \(K_M\)。
于是 Markov 不等式给随机 law 位于 \(K_M\) 外的概率至多 \(1/M\)。

PI22 令 PI11 的三项都趋零，故固定有限 bounded-Lipschitz tests 的积分向量具有相同的子列 law。
取一个可数的 bounded-Lipschitz 分离族即可确定 \(\nu\)；
在 Polish 空间 \(\mathcal P_1(\mathbb R)\) 中，该连续且单射的可数坐标映射也确定其 Borel law。
结合随机 measure laws 的 tightness，得到作者所述 bounded-Lipschitz 弱接近。

这里比较的是声明的标量目标的整个随机条件分布，未乘 \(\alpha^{-1/2}\)。
它不是实验的 total variation/Le Cam 等价，也不是所有高维场条件 law。
固定强度且采用 SQ 的可选段仍为条件推论；本审查不把 SQ 的祖先链作为新结论。

## 7. 无限窗口、独立几何与 native 删坐标

在固定有限源和 observation window，free outer exhaustion 使有限自旋原子收敛。
Gaussian 后验值是共同有限 Gaussian mixture 的比；目标有界，分母正，积分可由有限 Gaussian density 总和支配。
因此有限 smooth tests 和 posterior moments 的 passage 可直接由 dominated convergence 支付，不需要 optimizer 连续性。

固定 \(N\) 的正可和 Gaussian 源截断误差有确定的 \(\ell^1\) 上界。
之后增加 observation windows，条件期望作 \(L^p\) martingale 收敛。
\(\sum_i s_i<\infty\) 保证 erasure successes 几乎必然有限，但全部 absence flags 仍被记录；完整 Gaussian noise 不需要属于 \(\ell^2\)。
最后才取 \(N,\alpha_N\) 极限。

独立几何 \(C\) 必须同时独立于自旋、bits 和 Gaussian noises。
固定 \(C\) 后只改变确定的 observation set，全部预算不增。
因此可再对其原律积分；不需要将原 current law 换成有限盒 law 来证明本次 channel 比较。
若先观察 hard native spins，则起始单点预测能量变为 \(r_i^{\rm nat}\)，PI10 会增加该项；作者明确记录这条失败捷径。

PI23 的正完整通道 benchmark 也重算无误：
Gaussian coordinate 协方差为 \(I+\sqrt S G\sqrt S\)，故
\(q_{N,G}\ge D_G/(1+\alpha)\)；
加权 Cauchy–Schwarz 给
\[
 \sum_iw_iF_N(i)^2\ge
 \frac{(\sum_iw_iF_N(i))^2}{W_N}
 =\frac{V_N^2}{W_N}.
\]
结合 \(V_N\ge cW_N\lambda_N\)，得 \(q_{N,G}\ge c_{\alpha_0}\alpha\)。
有限线性 spans 单调穷尽闭包，所有 covariance operators 下界为 \(I\)，因此全窗口 passage 不丢 benchmark。

原 \(C_N\) 是保留重复物理 marks 的完整 odd-edge native 记录，不能换成 positive-support augmented component。
在独立的 Gaussian/spin 样本上，同一个完整坐标家族提供真正包含关系
\(\mathcal G_N^{\rm nat}\subseteq\mathcal G_N\)。
hard native spins 加独立噪声产生受限 Gaussian record，是一个 garbling；NPR8–NPR9 因而给 \(P_{N,G}^{\rm nat}\le\theta_N\)。

Pythagoras 精确给
\[
 \mathcal L_N=P_{N,G}-P_{N,G}^{\rm nat}
 \ge q_{N,G}-\theta_N.
\]
附加独立 \(C_N\) 不改变完整 Gaussian posterior 能量。
若 \(\delta_N=o(\alpha_N)\)，则 \(\mathcal L_N\ge c\alpha_N-o(\alpha_N)\)；
另一方面顺序 channel 方差预算给 \(P_{N,G}\le D_G\le\alpha_N\)，
所以“正比例的完整预测留在被删坐标中”确实成立。
\(\delta_N\in[0,1]\)，故在 \(q_{N,G}-\mathcal L_N>0\) 时反解
\(\theta_N=2\delta_N-\delta_N^2\) 得 PI26。
没有新的 \(\mathcal L_N\) 上界，因而没有正 Binder 结论。

## 8. PI27–PI30：反例的独立解析重建

零耦合独立 spins 是实际有限铁磁族，允许 \(J_e=0\)，但不被称为原临界模型的反例。
\(X_n=n^{-1/2}\sum_i\sigma_i\)，\(\pi_n=\tau/n\)，
\(s_n=\pi_n/(1-\pi_n)\)，使
\[
 d_i=n^{-1/2},\quad\beta_i=0,\quad
 D_E=\pi_n,\quad \kappa_s=s_n,\quad T_n=ns_n^2\to0.
\]
有限 GLM 的 \(\phi''(t)\le T_n/(1-s_n\max(t,0))^2\) 及
\(\phi(0)=\phi(1)=0\) 给每个固定实 \(t\) 的 \(\phi(t)\to0\)。
负阶和正阶超过一直接由其定理处理；\(0<t<1\) 也可用凸性上界和
\(\phi(t)\ge t\phi'(0)\) 下界夹到零。
所以全部固定正/逆 likelihood moments 趋一，双向 output/noise entropies 趋零。
这完全是 finite output law 的陈述。

Erasure posterior 的标准化变量为
\[
 U_{n,E}=\tau^{-1/2}\sum_i\xi_i\sigma_i.
\]
单项 characteristic function 为
\(1+\frac{\tau}{n}(\cos(t/\sqrt\tau)-1)\)，
乘积极限是 PI28 的对称 compound-Poisson law。
直接按配对展开四阶矩：
\[
 EU_{n,E}^4
 =\tau^{-2}\{n\pi_n+3n(n-1)\pi_n^2\}
 =\frac1\tau+3(1-1/n).
\]
极限四阶矩为 \(3+1/\tau\)。

Gaussian posterior 的独立 summands 为
\(h_i=\tanh(s_n\sigma_i+\sqrt{s_n}Z_i)\)，均值零。
写 \(Y=s\sigma+\sqrt sZ\)；
\(|\tanh Y-Y|\le C|Y|^3\)，
\(E|Y|^6=O(s^3)\)，故单项余量二阶矩为 \(O(s^3)\)。
独立且中心化使标准化总余量二阶矩恰按 \(O(s^3/\pi_n)\) 相加，而非按绝对值累加。
线性部分为
\[
 \sqrt{s_n/\pi_n}\,n^{-1/2}\sum_i Z_i
 +(s_n/\sqrt{\pi_n})X_n.
\]
第一项方差趋一，第二项二阶矩趋零，得到 PI29。

四阶结论也不靠弱收敛：
\[
 Eh_i^2=s_n+O(s_n^2),\qquad
 Eh_i^4=3s_n^2+O(s_n^3),
\]
因此
\[
 E U_{n,G}^4
 =\frac{Eh_i^4}{n\pi_n^2}
   +3(1-1/n)\left(\frac{Eh_i^2}{\pi_n}\right)^2
 \longrightarrow3.
\]
同时 \(P_G/\pi_n\to1=P_E/\pi_n\)。
相对微观跳幅 \(d_*^2/\pi_n=1/\tau\) 不消失，正好解释为何概率尾的相对小跳条件不能由输出 likelihood 的良好矩替代。

独审未重跑作者 Simpson 积分或精确卷积程序，也不把 mesh discrepancy 当认证误差。
本节全部极限、常数和能量匹配由上述独立解析式核对。

## 9. 最终范围

PI1–PI30 通过。
本次没有修改作者正文；最终范围澄清与本审查结论一致。
新结果控制完整微观观察下的后验值，给实际原 Gaussian 磁化在全实尺度弱信号路径上的固定有限 Lipschitz 后验向量 \(W_p\) 接近，并识别原 native 坐标删除所需的真实恢复缺口。

没有得到 raw-degree/Hermite 尾、有限宏观记录充分性、\(\alpha^{3/2}\) 残余响应比较、native 正预测 witness 或正 Binder 幅度。
也没有由此证明原题的固定纯幂全标度场、全部矩、非高斯性或 Möbius 共形协变。
本审查未修改其他 unit、AGENTS 或 STATUS，未读 AGENTS2，未提交或发论坛消息。

