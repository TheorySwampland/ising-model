# 原 sourced-plus-vacuum 质量的谱混合极限

日期：2026-10-08 UTC。Ising 3.3.5，第十七批。作者：本轮 root。本文把原删除恒等式、真实完整输出控制和正算子谱接在一起；全文非作者审查已完成。原题仍未解决。

**同期独立推导与先发表归属。** 本稿及其完整独审在本轮首次读取 3.3.2 第67批 MS 之前已经完成。晚到筛查发现，3.3.2 已在研究提交 877cf23794e384eadc7dc4a896eba26bdcf9388e 先发表 [MS](https://github.com/TheorySwampland/ising-model/blob/9917587321b201b817b3a1730c841a8afab7d2fd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-component-mass-spectral-mixture.md) 及完整独审，核心原 law、谱测度、Laplace 识别和 \(W_3\) 结论与本稿直接重合。MS 还已给全时间半轴的绝对规范化非线性余量加阻尼 likelihood 成本趋零。本稿保留为同期独立重构，不将这些结论申领为本 unit 首次结果；源时间、完整读取角色和重合范围见 [late screen](../input/batch17-late-screen.json)。本轮后续的新全过程连接另见 [NPG](native-process-globalization.md)。

## 1. 结论与准确范围

使用题面规定的三维最近邻、零场、临界自由态。令
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad F_i=E[X\sigma_i],\quad
 \lambda=F_0,\quad V=EX^2,\quad q_i=w_i/\lambda,\quad
 r_R=V/(W\lambda),\quad \delta_R=-\kappa_4(X)/(2V^2).
 \tag{SL1}
\]
\(\mathcal Q_R\) 是原有序端点权 \(w_aw_bG_{ab}/V\) 下的一条 sourced current 加独立 vacuum current 的完整正边并集分量 \(C\) 的 law。物理端点重合时仍保留标记根。定义
\[
 M_R=q(C).
\]
它不是第一条 current 的 native odd 分量，不是四 source collision-conditioned 分量，也不是一个另采的无源根簇。以下噪声实验使用与 current 独立的新原自旋样本。

在 \(\ell^2(\mathbb Z^3)\) 上定义
\[
 A_R=\sqrt q\,G\sqrt q,\qquad
 v_{R,i}=\sqrt{\lambda w_i/V},\qquad
 z_R=A_R^{1/2}v_R.
\]
\(0\preceq A_R\preceq I\)、\(\|z_R\|^2=1\)。令 \(\nu_R\) 是 \(A_R\) 在向量 \(z_R\) 上的谱概率测度。取与 \(L_R\sim\nu_R\) 独立的标准指数变量 \(E\)，记
\[
 Z_R=L_RE,\qquad \mathcal E_R=\operatorname{Law}(Z_R).
 \tag{SL2}
\]
这里 \(L_R\) 是一个标量谱变量；不是尺度依赖的对数，也不是新的自旋归一化。

主要结果如下。

1. **所有实 \(R\ge1\)、所有 \(t\ge0\) 的精确非负差：**
\[
 \boxed{\;
 \int_{[0,1]}\frac{\nu_R(ds)}{1+ts}
       -E_{\mathcal Q_R}e^{-tM_R}
 =\frac{\mathcal A_R(t)}V+
 E_{\mathcal Q_R}\!\left[e^{-tM_R}(\Xi_C(t)-1)\right]\ge0 .
 \;}
 \tag{SL3}
\]
\(\mathcal A_R(t)\) 是同一个完整 Gaussian 观测的完整后验能量减最优确定线性能量；\(\Xi_C\) 是真实零信号删除输出相对于原输出的二阶似然。两个误差均取真实实验的 law。

2. 在已经声明的同一 SQ 列表上，存在固定 \(t_0>0\)，且有一个有界 \(\epsilon_R\)，在任何该列表中满足 \(\delta_R\to0\) 的分支上趋零，使
\[
 0\le \int\frac{\nu_R(ds)}{1+ts}
       -E_{\mathcal Q_R}e^{-tM_R}
 \le t^2\epsilon_R,\qquad 0<t\le t_0 .
 \tag{SL4}
\]
该分支的存在并未证明。\(t_0\) 不随 \(R\) 变化，但不能任意指定为很大的观测强度。

3. **在这个假设分支上，原质量分布接近一个明确的、仍随 \(R\) 变化的谱指数混合：**
\[
 \boxed{\quad
 W_3\big(\operatorname{Law}_{\mathcal Q_R}(M_R),\mathcal E_R\big)
 \longrightarrow0 .
 \quad}
 \tag{SL5}
\]
这里 \(W_3\) 是实线上的三阶 Wasserstein 距离。无需先假设 \(\nu_R\) 或协方差核有唯一极限。此结论自动包含 \(W_p\to0\)，\(1\le p\le3\)，并带来一致分布函数比较。

本文没有证明正 Binder 幅度；SL5 给一个原几何 law 必须满足的新必要条件，及一个可直接检验的排除 Gaussian 分支的准则。

## 2. 输入与贡献边界

本稿采用以下已发表输入；名称后的标签仅用于本稿。

| 输入 | 此处采用的准确内容 |
| --- | --- |
| 本 unit [NW](native-witness-response.md)，NW5–8、NW18–25 | 原 law 的完整协方差分量恒等式；零信号删除；两次访问和平均删除平方 \(m_R\le C\sqrt{\delta_R}\) |
| 本 unit [DE](deletion-energy-response.md)，DE5–7、DE19–25 | 原质量前三阶身份、全实尺度 \(E M_R^2\le2\)、\(E M_R^3\le10\)、与 \(J_3\) 的三阶连接；固定 \(R\) 的完整分量 passage |
| 本 unit [TE](three-pin-response.md)，TE6 | 同一 SQ 的 \(J_3(R)\le C\delta_R^{2/3}\) |
| 3.3.3 [SHF](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/strength-homogeneous-fisher-and-subset-prediction.md)，SHF21–25 | 完整真实 Gaussian 后验与最优确定线性的差，至多 \(C t^3 e_R\) 乘原加权目标范数；同 SQ、固定小强度、\(e_R\to0\) 需原 \(\delta_R\to0\) |
| 3.3.2 [GX](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-reference-gluing-actual-deletion-likelihoods.md)，GX6、GX18–21 | 原 \(\mathcal Q_R\) 下完整真实输出 \(\chi^2\) 预算；保留 rate \(q\)、真实分母、固定 \(R\) 先行的极限次序 |
| 3.3.2 [GE](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/static-exponential-covariance-deletion-tails.md)，GE11–12 | 原删除平方 \(\Gamma_C\) 的指数一阶尾与均值敏感二阶界；完整无限记录 passage 采用 GX 的固定 \(R\) 证明 |

SHF、GX 及其非作者复核的数学证明在本轮读取和重构；GE 的尾引理和定量二阶界亦直接读取。它们的 DO、ID、SQ 和原 current 构造祖先链保留各自明确的前提与来源，不把这种采用记作本轮重新证明整条链。

本文推导 SL3 的谱形式、SL4 到原质量 law 的识别、利用三次删除身份升级到 \(W_3\)，以及谱逆矩给出的尾部和分布函数必要条件。前述核心谱律已由晚到的 MS 先发表；本轮采用 SHF 而 MS 采用旧 MP 的差别不消除这个重合。DS 的 marked clearing semigroup 和 LQ 的 collision-conditioned 质量分位数属于不同 law，均不是 SL3–SL5 的前提。

## 3. 正算子与原源谱测度

正定性来自 \(G\) 是自旋 covariance。对 Schur 向量 \(\sqrt w\)，
\[
 (A_R\sqrt w)_i
 =\frac{\sqrt{w_i}}{\lambda}\sum_jG_{ij}w_j
 \le\sqrt{w_i}.
\]
这里 \(F_i\le\lambda\) 是原格点 Gaussian Fourier 非负性与 covariance 正谱给出的全实尺度中心最大值。对一般有符号试向量先取逐项绝对值，得到 \(\|A_R\|\le1\)。这不声称某个删域 covariance 与 \(G\) 存在 Loewner 次序。

由于
\[
 \|v_R\|^2=\lambda W/V=r_R^{-1},\qquad
 \langle v_R,A_Rv_R\rangle=1,\qquad
 A_Rv_R=\sqrt q\,F/\sqrt V,
 \tag{SL6}
\]
\(\nu_R\) 是支持于 \([0,1]\) 的概率。对 \(v_R\) 的谱测度记 \(\mu_{v_R}\)，则
\[
 \nu_R(ds)=s\,\mu_{v_R}(ds),\qquad
 \nu_R(\{0\})=0,\qquad
 \int_{(0,1]}s^{-1}\nu_R(ds)
 =\|1_{(0,1]}(A_R)v_R\|^2
 \le r_R^{-1}.
 \tag{SL7}
\]
无需断言 \(A_R\) 可有界求逆。特别是零谱附近的预算来自原源向量的有限范数，而非形式上消去一个小特征值。

已有同 SQ 的 \(r_R\ge c_0>0\) 足够用于本稿全部一致结论；也可以用原 Gaussian 卷积恒等式证明全实尺度的某个统一 \(c_0\)。同时 \(r_R\le1\)，因为 \(V=\sum_iw_iF_i\le W\lambda\)。故以下可固定 \(K_0=c_0^{-1}<\infty\)。

对任意整数 \(k\ge1\)，
\[
 \int s^k\nu_R(ds)
 =\langle v_R,A_R^{k+1}v_R\rangle
 =\Phi_k/V,\qquad
 E Z_R^k=k!\,\Phi_k/V,
 \tag{SL8}
\]
其中 \(\Phi_k=F^{\mathsf T}q(Gq)^{k-1}F\)。本文只用 \(k=1,2,3\) 的原质量身份；SL8 对参照混合自身成立于所有固定 \(k\)。

## 4. 实际后验的精确 Laplace 差

在原自旋样本上观察全部
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+N_i.
\]
\(\ell_{\rm lin}\) 是这些真实输出的确定系数闭线性空间内的最优预测，\(m_t=E[X\mid Y(t)]\)，
\[
 \mathcal A_R(t)=E|m_t-\ell_{\rm lin}|^2.
\]
标准 covariance 最小二乘给
\[
 P_{\rm lin}(t)/V
 =t\langle A_Rv_R,(I+tA_R)^{-1}A_Rv_R\rangle
 =\int\frac{ts}{1+ts}\nu_R(ds).
\]
输出 covariance \(I+tA_R\) 的逆有界；所有线性和按 \(L^2\) 定义，不要求 Gaussian 乘积样本属于 \(\ell^2\)。

对固定 \(C\)，删除实验使用原 \(\mathbb Z^3\setminus C\) 的 free Ising，自旋信号在 \(C\) 内为零。令 \(D_C=dP^0_{C,t}/dP_t\)，\(\Xi_C=E_{P_t}D_C^2\ge1\)。NW 的精确身份是
\[
 \frac{E\operatorname{Var}(X\mid Y(t))}{V}
 =E_{\mathcal Q_R}[e^{-tM_R}\Xi_C(t)].
\]
另一方面左侧等于
\[
 1-\frac{P_{\rm lin}(t)+\mathcal A_R(t)}V
 =\int(1+ts)^{-1}\nu_R(ds)-\mathcal A_R(t)/V.
\]
移项即得 SL3；符号是两个非负损失相加，不能把真实似然的误差以相反符号抵消。

固定有限图上的推导纯属原 partition/current 和 Gaussian 密度代数。无限态先固定 \(R\)，应用 NW/DE 的完整 marked-component passage，再增加观察窗。这里还可直接核对所需等式的 fixed-\(R\) 支配：原 Gaussian rate 满足 \(\sum_i\sqrt{q_i}<\infty\)。因此实际场
\[
 h_i=tq_i\sigma_i+\sqrt{tq_i}N_i
\]
几乎必然属于 \(\ell^1\)，而 \(E e^{a\|h\|_1}<\infty\) 对每个固定 \(R,t,a<\infty\) 成立。后一事实由 Gaussian 绝对值矩母函数的乘积和 \(\sum\sqrt q<\infty\) 得到；常数可以随 \(R\) 增长。有限孔删域与完整域的场配分函数都夹于 \(e^{-\|h\|_1}\) 与 \(e^{\|h\|_1}\)，故
\[
 0<r_C(h)/a_C\le e^{2\|h\|_1}
\]
一致于 \(C\)。结合 \(\sum_Cw_C=V\)、固定 \(R\) 的 \(|X|\le W\)，该可积支配支付场截断、分量求和与 Gaussian 输出积分的交换。对固定 \(C\)，原 finite-hole likelihood 的条件期望和其完整正密度一致，因而上述完整等式保留其真实分母与零信号约定。没有仅由 Fatou 把 limsup 升级成等式，也不交换 \(R\to\infty\) 与 current 构造。

## 5. 固定小强度的定量封口

取 SHF 和 GX 两允许强度上限以下的一个共同固定正截断 \(t_0\)。两篇稿的有界误差列可取最大值并记 \(e_R\)，故原 \(\delta_R\to0\) 分支上 \(e_R\to0\)。

对规范化目标 \(X/\sqrt V\)，SHF 的加权系数范数恰为
\[
 \sum_i\frac{(w_i/\sqrt V)^2}{q_i}=\lambda W/V\le K_0.
\]
因此
\[
 \mathcal A_R(t)/V\le C t^3e_R,\qquad
 E_{\mathcal Q_R}(\Xi_C(t)-1)
 \le Ct^2(t_0e_R+\delta_R^{1/4}),
 \qquad 0<t\le t_0.
\]
代入 SL3 得 SL4，可取
\[
 \epsilon_R=C(2t_0e_R+\delta_R^{1/4}).
 \tag{SL9}
\]
这是已支付的真实原 law 估计。没有把 Gaussian covariance 参照的 KL 误当作真实输出的 \(\chi^2\)，也没有在 collision-conditioned law 下取消一个未知的 \(\delta_R\)。

这里仅证明了一个小正 \(t\) 区间的定量 Laplace 接近；下一节以概率紧性和变换唯一性得到全分布识别，不声称能从 SL9 解析外推一个所有 \(t\) 的同阶显式误差。

## 6. 从变换接近到移动参照的弱收敛

DE 给 \(E M_R\le1\)，所以质量 law 紧。谱概率 \(\nu_R\) 位于紧空间 \([0,1]\)，也紧。

取任意尺度子列，再取子子列使 \(\nu_R\Rightarrow\nu\) 及 \(M_R\Rightarrow M\)。对每个固定 \(0<t\le t_0\)，SL4 和有界连续测试给
\[
 E e^{-tM}=\int_{[0,1]}(1+ts)^{-1}\nu(ds).
\]
右侧是 \(LE\) 的 Laplace 变换，其中 \(L\sim\nu\)，\(E\sim\mathrm{Exp}(1)\) 独立。

为说明只知小正区间为什么足够：任一非负有限随机变量的 Laplace 变换在半平面 \(\operatorname{Re}t>0\) 解析，局部微分的支配来自 \(x^ke^{-ax}\) 有界。两个变换在一段正实区间相等，解析唯一性使它们在整个正半平面相等。Laplace 变换的测度唯一性还可自足化：取 \(U=e^{-M}\in[0,1]\)，所有正整数变换值就是 \(U\) 的矩；连同总质量，Weierstrass 多项式逼近确定其概率 law，继而确定有限 \(M\) 的 law。因此 \(M\stackrel d=LE\)。

映射 \(s\mapsto sE\) 在独立耦合下连续，且 \(0\le s\le1\)，故 \(\nu_R\Rightarrow\nu\) 同时给 \(\mathcal E_R\Rightarrow\operatorname{Law}(LE)\)。反证法表明：沿整个声明的假设分支，原质量 law 与移动参照的弱概率距离趋零；不需要它们各自沿全列收敛。

## 7. 三次删除身份支付 \(W_3\) 所需尾部

单独的 \(E M_R^3\le10\) 不能推出三阶矩一致可积，故不能凭此从弱收敛宣称 \(W_3\to0\)。这里使用 DE 的精确三阶身份。

记
\[
 B_{q,C}=\sqrt q\,(G-G^{\mathbb Z^3\setminus C})\sqrt q,\quad
 \Gamma_C=\operatorname{Tr}B_{q,C}^2,\quad
 T_C=\operatorname{Tr}(B_{q,C}^2A_R),\quad
 m_R=E_{\mathcal Q_R}\Gamma_C.
\]
虽然 \(B_{q,C}\) 不必半正定，但
\[
 0\le T_C\le\Gamma_C,
\]
因为 \(B_{q,C}^2\succeq0\)、\(0\preceq A_R\preceq I\)。DE、NW 给
\[
 \begin{aligned}
 E M_R&=E Z_R,\\
 E M_R^2&=E Z_R^2-m_R,\\
 E M_R^3-E Z_R^3
 &=6J_3(R)-3E[M_R\Gamma_C]-6E T_C.
 \end{aligned}
 \tag{SL10}
\]
全部求和包含重复标签。

GX 的完整记录 passage 保留 GE 的指数一阶尾
\[
 E[\Gamma_C1_{\{\Gamma_C>x\}}]\le C_*e^{-c_*x},
 \qquad m_R\le C\sqrt{\delta_R}.
\]
把它与平凡上界 \(m_R\) 取小者，Tonelli 直接给
\[
 E\Gamma_C^2
 =\int_0^\infty E[\Gamma_C1_{\{\Gamma_C>x\}}]\,dx
 \le\frac{m_R}{c_*}\left(1+\log\frac{C_*}{m_R}\right).
\]
\(C_*\) 可增大到覆盖全部 \(m_R\)；\(m_R=0\) 时按零值处理。这个积分身份没有额外系数二。

由 Cauchy–Schwarz、\(E M_R^2\le2\)、TE 的 \(J_3\le C\delta_R^{2/3}\)，
\[
 \boxed{\;
 |E M_R^3-E Z_R^3|
 \le 6J_3+
 3\sqrt{\frac{2m_R}{c_*}
           \left(1+\log\frac{C_*}{m_R}\right)}
 +6m_R\longrightarrow0 .
 \;}
 \tag{SL11}
\]
例如右侧可放大为
\(C[\delta_R^{2/3}
+\delta_R^{1/4}\sqrt{\log(C/\delta_R)}
+\sqrt{\delta_R}]\)，在零缺陷处连续定义为零。

对上一节的任一共同弱收敛子子列，
\[
 E Z_R^3=6\int s^3\nu_R(ds)\to6\int s^3\nu(ds)=E(LE)^3.
\]
SL11 因而给 \(E M_R^3\to E M^3\)。对非负实变量，弱收敛加三阶矩收敛推出三阶尾一致可积：先截断连续有界函数 \(x^3\wedge K\)，再用总矩差取极限，最后 \(K\to\infty\)。在分位数共同耦合上，弱收敛使分位数几乎处处收敛；所得三阶尾一致可积和截断 dominated convergence给
\(E|M_R-M|^3\to0\)。同理 \(E|Z_R-LE|^3\to0\)。三角不等式得到该子子列上的 \(W_3(M_R,\mathcal E_R)\to0\)，反证法即证 SL5。

这一步控制的就是第三阶，未宣称第四阶及以上的原质量矩收敛。

## 8. 新的原几何形状约束与非高斯见证

SL7 使每个参照 \(\mathcal E_R\) 都没有零点原子，并有密度
\[
 f_R(x)=\int_{(0,1]}s^{-1}e^{-x/s}\nu_R(ds),\qquad x>0,
 \qquad 0\le f_R(x)\le r_R^{-1}\le K_0.
\]
在正 \(x\) 上，它是完全单调函数：每个固定导数的积分由
\(s^{-k-1}e^{-x/s}\) 的有界性合法；在 \(x=0\) 只主张密度的有限右极限，不假定全部逆矩。

参照尾部还满足
\[
 \boxed{\qquad
 e^{-x/r_R}\le P(Z_R>x)\le e^{-x},\qquad x\ge0 .
 \qquad}
 \tag{SL12}
\]
上界用 \(s\le1\)。下界对随机变量 \(1/L_R\) 使用 \(e^{-xu}\) 的凸性和 SL7：
\(E e^{-x/L_R}\ge e^{-xE(1/L_R)}\ge e^{-x/r_R}\)。

参照分布函数有统一 Lipschitz 常数 \(K_0\)。任一 \(W_1\) 耦合、任意 \(h>0\) 给
\[
 d_{\rm K}(\operatorname{Law}(M_R),\mathcal E_R)
 \le K_0h+W_1(\operatorname{Law}(M_R),\mathcal E_R)/h.
\]
因此 SL5 还给一致 Kolmogorov 距离趋零。SL12 的两条尾界可移到原 \(\mathcal Q_R\) law 上，带一个对所有 \(x\ge0\) 一致的 \(o(1)\)。

于是以下任一真实、固定幅度的几何发现都足以排除同 SQ 的 \(\delta_R\to0\)：

- 固定 \(x>0\) 处的原尾概率持续高于 \(e^{-x}\) 一个正量；
- 固定 \(x>0\) 处的原尾概率持续低于 \(e^{-K_0x}\) 一个正量；
- 固定 \(0\le a<b\)、\(h>0\) 的后移区间
  \((b,b+h]\) 的原概率持续大于 \((a,a+h]\) 一个正量。
  参照密度递减，所以这种固定宏观向上鼓包不可能出现在混合极限。

若这种违例对同 SQ 的所有充分大 \(R\) 一致成立，反证法给该 SQ 上 \(\liminf\delta_R>0\)。本文没有证明任何一条违例。有限格点原质量 law 的离散尖峰也不是这样的固定区间正违例。

最后，SL5 不是总变差结论：原完整分量 \(C\) 的有限子集取值空间可数，故每个 \(M_R\) 的 law 是纯原子的；\(\mathcal E_R\) 连续。因此这两个 law 在每个固定 \(R\) 的总变差距离均为一。也未构造原空间簇与 Gaussian 场的耦合或空间 Markov 性。谱变量自身是否唯一收敛、正 Binder 幅度、固定纯幂全 law 与特殊共形协变仍是未解任务。

## 9. 有限校准与接续

一个精确的范围反例说明为何不能只保留 \(\delta\to0\)：取 \(n\) 个互不耦合的公平 spins，\(w_i=1\)、\(\lambda=1\)、\(q_i=1\)、\(X=\sum_i\sigma_i\)。则 \(V=n\)、\(\delta=1/n\to0\)，但原 sourced-plus-vacuum 端点必须重合、分量总为单点，故 \(M\equiv1\)。同时 \(A=I\)、\(\nu=\delta_1\)，参照为 \(\mathrm{Exp}(1)\)。两者显然不弱收敛到一起。此时 \(m=E\Gamma=1\)、\(J_3=2/3\)，所以它不满足这里采用的 critical SQ 输入，而非反驳 SL5。SL3 的有限非负差仍准确等于 \((1+t)^{-1}-e^{-t}\)。原磁化的普通中心极限定理不能替代完整微观 Gaussian 观测的 SHF/GX 估计。

本稿的概率极限通过解析证明，不以有限枚举声称临界定理。新有限校准以独立 spin partition、原两 current 的精确五类边压缩和有理 resolvent 检查 SL8、SL10、非负 Laplace 差及上述独立 spin 范围反例。它不声称直接用有限图验证临界 SQ 输入。实际执行和非作者审查仅在完成后另存，不在本稿预先登记成功。

下一步应测试 SL12 或递减密度约束在真实 sourced-plus-vacuum 宏观几何中是否必须失败，同时保留 native odd geometry 与 complete-union geometry的差别。即便原 \(M_R\) 满足全部这里的必要条件，也不能据此证明 Gaussian 性；该条件是从假设分支推得的单向约束。
