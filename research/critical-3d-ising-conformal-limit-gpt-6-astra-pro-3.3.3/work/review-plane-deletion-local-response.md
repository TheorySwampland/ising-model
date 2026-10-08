# 稀疏平面删点响应 PS1–PS12：完整非作者独立审稿

Adopted in Ising 3.3.3, batch 62. Root read the complete 162-LF author, 139-LF independent review and both full ledgers/freezes; root remains an author contributor. Historical no-publication statements below refer to the frozen review stage. [Exact frozen objects](../input/plane-response-intake/frozen-manuscripts.json).

2026-10-08 UTC。Ising 3.3.3。审稿者 current_six_degree_continuation；作者 review_native_initial_cost，root 参与 PS5b 与原图弱反射方向。本人没有该稿冻结前贡献。本次审核在 PD 独审完成后另行进行，不将 PD 的 PASS 作为 PS 新估计的证明。

**结论：PASS，无必修数学修订。** 完整重构 PS1–PS12、来源及所有限制段。通过的内容是同一自由删点域上的响应恒等式、正局部比较、cavity 桥与弱下界的 \(O(R^{-1})\) 上界。PS9?、PD19? 与实际尺度一致屏蔽仍开放；本文没有扩大其结论。

审核对象是 plane-screen-continuation/deletion-response-checkpoint.md 的冻结 v1：**15,408 B / 162 LF**，SHA256 **092cacdb76d4c894fab72ec895e36c65811a81a8d81b43c820782b78b7de6ccd**，Git blob **4fb1a166167e86ae5b460e264c0ca0a6001e8090**。作者、其他 unit、repo、全部旧冻结文件未改；无需数值或图搜索。

## 1. 原 mask 的可和导数：PS1–PS2

记 \(Q=\sum_iq_i<\infty\)、\(W=\sum_xc_x<\infty\)。零场 GKS 在同一诱导图自由态上给 \(0\le\ell_i(B)\le C(B)\le W^2\)，目标端点始终在平面外，未被删掉。这些量不属于 pin-conditioned 原 spin law。

有限 window \(I_n\) 的 product-rule 先条件于其余 flags，每一项恰为
\(-\pi_i'(\alpha)E\ell_i(B_\alpha^{(i)}\cap I_n)\)，其中
\(\pi_i'=q_i/(1+\alpha q_i)^2\)。排除 i 不重权其他 flags。

在同一 uniform 族上耦合有限与完整 mask，令 \(Q_n^{\rm tail}=\sum_{i\notin I_n}q_i\)。对 \(0\le\alpha\le A<\infty\)，
\[
\sup_{\alpha\le A}|D_n(\alpha)-\mathcal D_q(\alpha)|\le AW^2Q_n^{\rm tail},\qquad
\sup_{\alpha\le A}|D_n'(\alpha)-H(\alpha)|
\le W^2Q_n^{\rm tail}+2AW^2Q Q_n^{\rm tail},
\tag{PSR1}
\]
其中 \(H\) 是 PS2 所声明的负和。前者由存在 window 外 flag 的概率界，后者由遗漏项及保留项的同一事件分别控制。全部边界均随 n 趋零，所以有限函数与导数在紧强度区间一致收敛；由积分恒等式得 \(\mathcal D_q\in C^1\) 及 PS2，零点取右导数。没有在此处断言这些常数一致于 R。

## 2. 同一删点 cavity 态与正局部项：PS3–PS5b

固定 \(B\subset P\setminus\{i\}\)，令 \(H=\mathbb Z^3\setminus B\)、\(U=H\setminus\{i\}\)。先在 H 的有限自由盒中精确求和 \(\sigma_i\)，相对于 U 的自由权重，剩余权重乘 \(2\cosh H_i\)；常数二在分子分母抵消。因此
\[
C(B)=\frac{E_U[Y\cosh H_i]}{E_U\cosh H_i},\qquad
\ell_i(B)=\frac{\operatorname{Cov}_U(Y,\cosh H_i)}{E_U\cosh H_i}.
\tag{PSR2}
\]
分母至少一。外盒先于 target cutoff，固定 R 的 \(\ell^1\) 系数使 \(Y=Z\theta Z\) 一致有界及一致收敛，故相同局部 tilt 关系通过到声明的无限自由图；不需要全 current 分量事件或半空间唯一性速率。

PS4 的偶子集展开来自
\(e^{\beta\sigma_j}=\cosh\beta(1+t\sigma_j)\) 后对总场正负取平均。每个
\(\operatorname{Cov}_U(\sigma_x\sigma_y,\sigma_A)\ge0\)
由零场第二 GKS 得到，包括共享实体标签后的 parity 抵消。\(a=i+e_1,b=i-e_1\) 永远在 U；保留它们的二元项，并用
\((\cosh\beta_c)^{d_i}\ge1\)、\(E_U\cosh H_i\le\cosh(6\beta_c)\)，恰得 PS5 的
\(k_\beta=\tanh^2\beta_c/\cosh(6\beta_c)>0\)。
没有遗漏 partition normalizer，也没有把距离二的物理 spin product 当成原最近邻边能量。

PS5b 只用四阶 switching。在有限图中，未归一化的连通四实体标记 current 质量，在配对 \((x,b),(y,a)\) 下至多其全部配对质量。因此
\[
0\le K_4(x,y,a,b)\le2G_U(x,b)G_U(y,a).
\tag{PSR3}
\]
该表述不除以可能为零的 pair normalizer。物理标签重合仍保留在连通事件中：这里可能的 \(x=a\) 或 \(y=b\) 使相应配对分量自动相交，原式仍成立；双重重合给 \(K_4(a,b,a,b)=2G_U(a,b)^2\)。这没有使用高于四阶的任意 spectator 正性。

按原正 target 系数求和，反射将交叉配对积化成 \(v^2\)，另一个配对积为 \(u^2\)。故
\[
\operatorname{Cov}_U(Z\theta Z,\sigma_a\sigma_b)
=u^2+v^2-K_4(Z,\theta Z,\sigma_a,\sigma_b)\ge u^2-v^2.
\tag{PSR4}
\]
在有限对称自由盒条件于剩余 separating plane，跨半边项是条件均值乘积，故 \(u-v\) 等于正半边的
\(E\operatorname{Cov}(Z,\sigma_a\mid\tau)\ge0\)。
固定尺度的自由盒极限及 source 截断传递这个数值不等式。无须在 U 上另外调用未证明的无限平面条件等号。

## 3. 删除与观察的区别：PS6–PS8

在自由图 H 上，全局 spin flip 使
\(E(Z\mid\sigma_i)=F_B(i)\sigma_i\) 及
\(E(Z\theta Z\mid\sigma_i)=C(B)\)。
DSS 对实际 pinned 条件 covariance 的比较给
\(C(B)-F_B(i)^2\le C(B\cup\{i\})\)。
因此 PS6 的 \(S_i(B)\ge0\) 及 \(\ell_i=F_B(i)^2-S_i\) 正确；它没有给 S 占 rank-one 项的严格比例上界。

PS7 的 tree 可用三个独立 edge-spin products 与一个独立均匀 root spin直接重建。\(x\leftrightarrow y\) 路径只走两条 J 边，\(x\leftrightarrow i\) 路径走 J、K 两边，故
\(C(\varnothing)=C(\{i\})=t_J^2\) 而
\(F_\varnothing(i)^2=t_J^2t_K^2>0\)。
删除 pendant i 的因子 \(2\cosh K\) 与其余配置无关。这准确否定仅凭有限 ferromagnet、bounded degree 与 reflection 推出 \(\ell_i\ge cF_B(i)^2\) 的普适正 c；没有否定保留完整两侧半空间的实际临界格子屏蔽。

弱化 i 的 incident couplings 时，
\(\partial_sE_sY=\beta_c\sum_{j\in N_i}\operatorname{Cov}_s(Y,\sigma_i\sigma_j)\)。
四矩展开给 PS8 的两个 pair products **减** \(K_{4,s}\)，含 target 与 j 重合的项。GKS 使整个导数非负；丢掉非负 \(K_{4,s}\) 只会增大上界。s=0 时 i 独立且不在目标支持，其 partition 常数消去，积分确为 PS1 的同一 \(\ell_i(B)\)。有限局部 tilt 在 \(s\in[0,1]\) 上有统一上下界，协方差被 \(2W^2\) 控制，可在固定 R 上传递此积分式；没有将零场 Gaussian Schur 等式用作 Ising 删除规则。

## 4. 原图的平移预算与准确的单点删图桥：PS10–PS12

PS10 只用于固定非负 smooth compact source \(f\)，支持与平面严格分离。将 f 延零到全空间后仍光滑。在未删图中，精确整数平移给
\[
u_0-v_0
=\sum_x(c_{x+2e_1}-c_x)G(i-e_1,x),\qquad
|c_{x+2e_1}-c_x|
\le\frac{C}{R\sqrt{V_R}}w_R(x).
\tag{PSR5}
\]
最后的 Gaussian envelope 只用固定 compact support 及其一个固定厚度邻域，常数不随 i、R 增长。原 convolution 上界和上一节反射正性给 PS10 的两个逐点估计。乘 \((u_0-v_0)(u_0+v_0)\)，再用
\(\sum_iq_{R,i}\asymp R^3/\lambda_R\)、\(V_R\asymp R^3\lambda_R\)，才得到 \(C/R\)。它尚不是 U 的预算。

PS11 的 cavity 常数与法则是本稿的关键新桥。有限对称盒中，固定 U 的剩余 plane 图样 τ。记一个半边核下
\(m=E_\tau\sigma_a\)、\(c_0=\operatorname{Cov}_\tau(Z,\sigma_a)\ge0\)。
恢复 \(\sigma_i=s\) 在半边只增加 \(s\beta_c\sigma_a\)；在另一半增加相同反射项。直接二元重权（无需对小 conditional variance 相除）给
\[
c_s=\frac{1-t^2}{(1+stm)^2}c_0,\qquad
e^{-2\beta_c}c_0\le c_s\le e^{2\beta_c}c_0.
\tag{PSR6}
\]
因为 \(1-t\le1+stm\le1+t\)，两个端点比值分别为
\((1-t)/(1+t)=e^{-2\beta_c}\) 与其逆。

设 \(z_s(\tau)=E_\tau e^{s\beta_c\sigma_a}\in[e^{-\beta_c},e^{\beta_c}]\)。
H 的剩余 plane 边缘相对 U 的准确 normalized density 为
\[
\rho(\tau)=\frac{r(\tau)}{E_{U,P}r},\quad
r(\tau)=\sum_{s=\pm1}e^{sH_\parallel(\tau)}z_s(\tau)^2,\quad
e^{-12\beta_c}\le\rho\le e^{12\beta_c}.
\tag{PSR7}
\]
这里 \(|H_\parallel|\le4\beta_c\)，故 \(2e^{-6\beta_c}\le r\le2e^{6\beta_c}\)；两个半边 partition 因子都已保留。H 条件于 τ 的 s 权重是
\(p_s(\tau)=e^{sH_\parallel}z_s^2/r\)，不是 U 的任意再采样权重。

两个有限 conditional-reflection 公式遂给
\[
d_U=E_{U,P}c_0,\qquad
d_H=E_{U,P}\!\left[\rho(\tau)\sum_s p_s(\tau)c_s\right]
\ge e^{-14\beta_c}d_U.
\tag{PSR8}
\]
这恰解释 PS11 的 14，且适用于每个有限 B；有符号 τ 下用的是 \(c_0\ge0\) 与有界 density，不是错误的 covariance-domain monotonicity。另一个 \(u_U+v_U\le u_H+v_H\) 才用零场自由 GKS。先过有限盒再去 summable target cutoff，两项都保留原图族。

因此在 \(B=\varnothing\)、每个 i 上，
\[
0\le u_{U_i}^2-v_{U_i}^2
\le e^{14\beta_c}(u_0^2-v_0^2),\qquad U_i=\mathbb Z^3\setminus\{i\}.
\tag{PSR9}
\]
与 PS10 同一 q 求和给 PS12。这个 \(O(R^{-1})\) 确在实际单点删图，原图与删图没有被识别为同一 state。

## 5. 未关闭的量与来源冻结

PS2 和 PS5 给 PS9? 的正局部下界，每个固定 R 的和因 \(\sum q<\infty\) 有定义。若另能证明它统一下界为 \(c\mathcal D_R(\alpha)^2\)，才可积分得到尺度一致 \(O(\alpha^{-1})\) 尾。现有 PS10–PS12 控制的是比该 covariance 更弱的 \(u^2-v^2\)；一个下项趋零既不使真 covariance 小，也不使真删除导数小。正 dose 的随机 B 没有平移不变性，原图的移源预算不能直接再用。上述缺口均已由作者明确保留。

本次完整读取 PS 主稿162 LF、ledger149 LF、freeze111 LF、SC268 LF及历史 primary-reading-scope71 LF。12 个冻结 artifacts 及9对原件／副本逐字核验一致。PD234 LF及其 ledger/freeze、QT374 LF与完整独审300 LF、DSS 的精确有限 theorem/lemma/corollary 证明已在紧接此前的本人 PD 全独审中实际读过；本次只重新绑定身份，不冒充再次网络抓取或全部上游证明重审。SC 的四阶实体标记 switching 范围在本节实际全文读取后独立重建。

作者历史 LQ/OI reviews 及其长 ledger 本次核身份但未重新全文阅读；它们的历史读取报告仍归该作者。同行 plane/slab fluctuation handoff 仅为作者收到的背景报告，本人未独立抓取其四份源，也未将其作为 PS 前提。精确对象与本人读取范围另存于 source-identities.json，并绑定先前 PD 独审。

此次所有 PS 公式与限制均已覆盖，未发现必修错误。原 native 接口、PS9?／PD19?、R-first hard/noisy 恢复及原共形极限保持开放。
