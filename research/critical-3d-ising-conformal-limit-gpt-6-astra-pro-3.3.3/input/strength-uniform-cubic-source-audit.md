# 同一高斯源三次界的全正强度扩展

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[FA1–FA8](../work/strength-uniform-binder-cubic.md)及[完整独立复核](../work/review-strength-uniform-binder-cubic.md)通过。复用 Ising 3.3.1 已发表的 factorial far-row 估计，结合本 unit 先前 BCU 的细化回归预算，去掉同一高斯源定理的强度下限。同行 factorial 估计及其全实尺度坏mask应用保留同行归属。

## 1. 结论和原始对象

原临界free无限态、w_x=exp(−|x|²/(2N²))、X=Σw_xσ_x、W=Σw_x、λ=E[Xσ₀]、V=EX²，原独立概率π_x=(αw_x/λ)/(1+αw_x/λ)均不变。全部absence flags保留；Δ为完整原mask下所有raw次数≤3的最优投影能量减去完整线性最优值，允许任意mask依赖系数。

令δ_N=−κ₄(X)/(2V²)，ℛ仍为原BCU的χ_n/n^(4/3)严格record集合。存在α₀>0、N₀、C，后两者独立于α，使

\[
0\le\frac{\Delta_{N,\alpha}}{\alpha^3V}
\le C(\delta_N^{8/13}+N^{-1/2}),
\qquad N\in\mathcal R,\quad N\ge N_0,\quad 0<\alpha\le\alpha_0.
\]

因此任意快速趋零的α_N也允许。它不是全实尺度Binder界，不保证ℛ与预先指定的Gaussianizing序列相交，也不是一般不同正target的全强度三次定理。α=0没有除法意义。该结果只有上界；正归一三次增益或正四阶振幅仍未给出。

## 2. 阶乘余项为什么恢复全部三次强度

独立ξ_j、0≤a_j≤1/s、Z=Σa_jξ_j且EZ≤α。令b_j=e^(sa_j)−1、A=Σp_jb_j≤(e−1)sα。精确非负余项

\[
H_2=e^{sZ}-1-\sum_j\xi_jb_j
=\sum_{|J|\ge2}\prod_{j\in J}\xi_jb_j
\]

每个J都用不同指标。sh≥3时，Z≥h蕴含H₂≥e^(sZ)/2。若α≤h/[2(e−1)]，则

\[
P(Z\ge h)\le A^2e^{A-sh}
\le(e-1)^2s^2\alpha^2e^{-sh/2}.
\]

可数情形用非负子集展开和A有限传递；没有假设抽象Σp_j有限，也不将阈值事件的单调极限与严格不等号混淆。通常的e^(sZ)−1−sZ含单指标项，不能替代这里的factorial余项。

实际原mask以L=ceil(N^(1/12))、s=L/C₀、h=η/4使用该引理；η=sech²(6β_c)/2给固定原相关row阈值q₀=1−η/2。固定root以外far row的概率≤Cα²L²e^(−cL)，再乘root自身的原π并求和。near部分必须至少另选两个不同点，成本也是三次α。因此所有大实N、所有0<α≤α₀，原完整坏mask概率满足

\[
P(\mathsf B)\le C\alpha^3\left[
\frac{WL^6}{\lambda^3}+\frac{WL^2}{\lambda}e^{-cL}\right].
\]

不强制预选额外坐标，不重定义mask分布。原row阈值保持不变。

## 3. 必须重新使用细化good-mask证明

BCU18–BCU23的完整good-mask推导自身对全部正α≤α₀成立。source和outside mean平方分别为Cα³Vδ^(8/13)、Cα⁵Vδ^(8/13)；outside同指标collision保留单个π_ℓ，得到Cα⁴λ²；inside重号用U(i,i,j,k)=2G_ijG_ik和weighted bubble得到Cα³WN²/λ。该证明仅用原π≤αw/λ、固定row阈值、同高斯源张量估计及同record尺度。

由此重新拼接得到

\[
\frac\Delta{\alpha^3V}\le C\left[
(1+\alpha^2)\delta^{8/13}+\alpha\lambda/W+(N/\lambda)^2
+WL^6/\lambda^3+(WL^2/\lambda)e^{-cL}\right].
\]

W≈N³、cN^(4/3)≤λ≤CN²依次控制余项为CN^(−1)、CN^(−2/3)、CN^(−1/2)和CN^(11/6)e^(−cN^(1/12))。共同N尾部上得到FA主结论。这里从完整good-mask论证重算，不能从旧总上界里减掉一个旧bad-mask上界。

同行FB14准确保留了旧FC一般正target中α²N/λ的good-mask限制。FA调用的是另一个已经证明的同Gaussian-source BCU细化公式，所以与同行的限定完全一致；没有把阶乘估计独自说成一般FC的全强度改进。

## 4. 完整读取、极限和发布范围

author与root都全文读固定23d8f4eb的同行FB277行及其review168行。author全文读已发表995e3259的BCU311行；root保留先前完整BCU304作者及304行非作者复核、精确发表diff，本次直接重读全部BCU18–BCU23。root全文读新FA211行并独立重算FA1–FA8，完整读回其109行独审。各source的commit、blob、bytes、SHA256和实际范围见[manifest](strength-uniform-cubic-source-manifest.json)。没有将历史primary审计重新描述为本次全篇读取。

所有量先在规定无限态定义。固定有限source／observation时先穷尽free外盒，再以高斯确定性尾去掉source截断。固定N、α下原完整mask几乎处处有限，扩大的观测窗最终包含整个选中集合，所以投影空间和原good indicator最终准确一致；0≤Δ_B≤V允许dominated convergence。之后才沿ℛ取N极限及任意α_N>0。没有声称外盒收敛速率对α一致，也没有交换零强度端点。

采用仅更新状态、澄清历史scratch缓存位置并附来源记录；FA公式与证明不变。原BCU只加后继链接，旧公式和冻结出处不变。[第37批完整发布回读](publication-batch37.json)记录固定源FE已经实际发表的提交和完整树。本批准备远端0d8319c9，相较前批出现7个提交、51个peer路径，own路径无差异；发表前刷新并保留所有同行更改，只非强推本unit九个文件。

尚待解决的是同一实际尺度上的正振幅、完整posterior次数尾及CP17、固定纯幂全场F和完整SCT。其他unit地位平等，所有同行源码保持只读。
