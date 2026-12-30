# 第四批交接：非线性环流的保守 contact 与有限原型退出线

日期：2026-10-09。作者 /root/exchange_stress。
基线 [3a3508a](https://github.com/TheorySwampland/ising-model/commit/3a3508a4335e81173eb42b3517cce6b2e4fddad2)。
主稿：[nonlinear-loop-contact.md](../work/nonlinear-loop-contact.md)。
新检查：[脚本](../check/nonlinear_loop_contact.py)、[精确输出](../check/nonlinear_loop_contact.json)。
主体及新增 (N11a) 已由 /root/weyl_contact
[独立复核通过](../work/review-nonlinear-loop-contact.md)，本分支冻结；
未提交、未发布、未改第三批主稿或索引。

## 真正新增的接口

始终保留统一应力幅度 \(Z\)，研究 \(N_p^Z=S_p-ZD_p\)，
而不是先假定 \(Z=1\)。其正确归一化和与 open-estimate (9.6) 相差
\((1-Z)[T^0(e^a)-T^0(e)]\)，已由第三批无条件 \(O(\sqrt a)\) 应变界支付。

给定 core 外部和四点旋转轨道 \(\mathcal O\)，条件 law 是最多四项的真实 Gibbs 权
\(e^{\beta A\cdot s}/\mathcal Z_{\mathcal O}\)。写 \(\Pi\) 为此保守 heat-bath，
\(C_p=\Pi D_p\)、\(K_p^Z=S_p-Z(D_p-C_p)\)。
它保留总磁化，\(\Pi K=0\)，且每个第一源系数准确为
\[
B_{p,k}^Z=\Pi(K_p^Z\sigma_k)
=(1-Z)(m_{k-1}-m_{k+1})-\frac Z\beta\partial_{A_k}C_p,
\qquad \sum_kB_{p,k}^Z=0.
\]
这是有限配分函数可计算的公式，\(Z=1\) 时只有 \(-\beta^{-1}\nabla_A C\)。

对任意固定重叠 Schwartz 场乘积，在 M 下，正确 \((2a^2)^{-1}\) 体积涂抹后的接触抽除为
\[
\begin{aligned}
\langle\mathcal M_a^Z(h)F_a\rangle
={}&-\frac Z{2a^2}\sum_ph(ac_p)\langle C_pF_a\rangle\\
&+\frac{b_a}{2a^2}\sum_{p,r,k}h(ac_p)
[f_r(ap_k)-f_r(ac_p)]
\left\langle B_{p,k}^Z\prod_{s\ne r}\Psi_a(f_s)\right\rangle
+O(b_a^2a^{-3}).
\end{aligned}
\]
高阶碰撞已全部支付；两个主项的宏观混合抵消仍未证明。
证明用“外部源 + 中心采样值乘 core 总磁化”作精确不变基准，
每次源变化 \(O(|b_a|a)\)，保留真实四点采样而不删除未支付的泰勒体积误差。

按 root 与无矩特征接口对接的建议，主稿紧接新增 (N11a)：
对 \(F_a=e^{i\Psi_a(f)}\)，同一公式第一行为 \(-Z\sum h\langle C F_a\rangle/(2a^2)\)，
第二行为 \(ib_a\sum h\,[f(ap_k)-f(ac_p)]\langle B_k^ZF_a\rangle/(2a^2)\)，
高接触误差仍 \(O(b_a^2a^{-3})\)，**完全不需 M**。
这是由模长一的基准相位展开及换回真实相位直接得到，覆盖全部固定有限联合特征源。
多项式 (N11) 的 M 前提继续保留；两个主项均未删除。

## 两个严格的新障碍

**一个 \(Z\) 不能逐外壳清空 affine 第一 jet。**
取一个负 core 自旋的旋转轨道，外场 \((m,0,0,0)\)、\(m=2,4\)。
二者 \(C_p=0\)，但第一接触向量是 \((0,b_m^Z,0,-b_m^Z)\)，其中
\[
b_m^Z=\frac{2(1-e^{-2\beta m})-4Z\beta m}{3+e^{-2\beta m}}.
\]
所需校准值分别为 \(\rho_m=(1-e^{-2\beta m})/(2\beta m)\)，
相差 \((1-e^{-4\beta})^2/(8\beta)>0\)。
这些外场均由实际十六点外壳实现；有限能量还给统一于 \(Z\) 的实际下界
\[
\|B_{p,1}^Z\|_2\ge
\frac{(1-e^{-4\beta})^2}{2(3+e^{-4\beta})}\,p_\beta^{10},
\qquad p_\beta=(1+e^{12\beta})^{-1}.
\]
故不能把“幅度校准后只剩高阶碰撞”当作已闭合原型。

**任意有限空间 primitive 都有统一半径退出线。**
全正背景仅在 \((0,0,0),(0,1,0),(1,0,1)\) 放三个负自旋，
完整十个 anchors 的解析表给
\[
\sum_p S_p=-4\sinh^2(2\beta),\qquad \sum_pD_p=0.
\]
所以所有 \(Z\) 的 \(S-ZD\) 都不能是有限支持局域场的逐配置散度，
也不能是二次或更高空间差分。实际 Gibbs 几乎处处恒等式同样被有限能量排除。
若候选 \(q_i\) 的支持在半径 \(R\ge2\) 立方体内，则其残差
\(r=S-ZD-\sum_i(q_i-\tau_{-e_i}q_i)\) 满足
\[
\|r\|_2\ge
\frac{4\sinh^2(2\beta)}{(2R+4)^3}
p_\beta^{(2R+3)^3/2},
\]
统一于幅度与所有候选系数。

两个障碍只针对实际微观原型；都不排除有符号宏观混合抵消、允许 DLR/contact 的表示、
扩大 core 后有定量预算的近似表示，或一个从宏观响应校准的非零统一 \(Z_T\)。

## 核验和复核重点

新精确检查全部通过：十行缺陷表；3750 个实际轨道条件 law；11250 个保守接触零均值；
45000 个第一 jet 的 \(\beta\) 多项式系数；3750 个常量场导数消去；
300 个完整三源展开；两个幅度 witness 的完整向量。
没有重跑第三批检查，没有用有限温度核验代替所有 \(\beta>0\) 的正文证明。

独审优先检查 (N8) 的 \(\beta\) 因子与 RN 方向、(N11) 的不变源与替换预算、
(N12) 对 affine 源的确切检测、(N19) 支持立方体及有限能量指数。
这些检查现已全部闭合；新增 (N11a) 的无矩相位展开也已完成窄补审。
本分支另完成 [metric-field-response 全稿独审](../work/review-metric-field-response.md)，
核对双反射末端对数、实际 midpoint 预算、重叠接触和 fixed-record 非线性范围，未发现待修改项。
推荐接续是直接估计 (N11) 两个显式主项的联合混合响应，
或扩大 core 时同时追踪其第一 jets、系数和支持半径；不再试图仅用固定半径纯空间 primitive 吸收余项。
