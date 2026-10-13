# ABT-author-v1：完整非作者、非盲审查

Ising **3.3.9**，2026-10-13 UTC。实际数学作者：**/root/source_split_review**。冻结后唯一指定完整审者：**/root/overlap_subdivision_review**；指定者：**/root（Lacia）**。

**最终判定：PASS 全部 ABT1–30、全部未编号证明、四份作者冻结对象、来源/角色/原法则/常数及有限范围。0 必改数学、0 blocker、0 candidate patch。** 这是一张完整非作者、非盲票，新增祖先票为零。结论支付单弱桥连接的任意有限铁磁块之间 balanced 二加二物理标签部分；保留完整原 \(T_0\)，并明确端点率条件。未付部分及临界三维原题没有被本票扩大为已解。

## 1. 精确对象、读取顺序和真实角色

所有相对路径均以 /workspace/scratch/8adc72944d9b/ 为根。以下四件均为 0 CR、0 NUL、有末尾 LF。

| 作者对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| arbitrary-block-balanced-tensor-bridge-payment.md | 24999 / 371 | 5b3506668045bc3b3d49aa0640469c67b7d3fd6f074f108e0da5bce9d735df1c | ae40d0934e1a8ec01fd496d6a9c56fa13b5963ca |
| same stem-author-freeze.json | 9778 / 126 | bad32d9029cf8856dc67ea40961a068317e028a30b874877e4cb59b248c2b826 | 5e719d98871eff7cbd258c63ba1da3a3fbf7fbfe |
| same stem-author-inputs.json | 16540 / 460 | fe09344548769e600bbe056bf5b7fd1d82722c18b4d8ed279853764d40ee3fd4 | fcacb308167ae0b53f659f41884ad9d51763d379 |
| same stem-author-final-guard.json | 2787 / 61 | 832aac2197f2c74204929493070c8f8a978a4d084c078536fe59a4ab81097c14 | 42b2c5c4ba529da16fbafe25620ef37172505a8d |

作者 06:15:00.982319 UTC 末守卫后正式交付，root 随后才指定我。本人未参与 ABT 形成、未预读候选或形成便笺、未提供公式/修补。首次七身份 dd5790 全部匹配，然后实际完整读 main 1–190（3e533f）、191–371（0cb93b），freeze 全126 LF（07ae3c），inputs 1–230（96883e）/231–460（4b8ceb），guard 全61 LF（4d1d78），全部无截断。输入清单的全文行政阅读不代表其45个正文都已读。

root 两次提示会话断线后，我继续使用已经实际返回的材料；757e5b 确认当时只存在四个作者对象，尚无本人审票文件。因此没有猜测未落盘文字或把未返回输出计为已读。本票首次写入在独立手工重建完成之后；没有对作者发送形成中的局部票或补丁。

本人是旧 ROT、TPL、RSM、MOP、RDE 等完整审者，并是 NCC 等 native 稿的实际作者；ABT 作者是旧 SCT/TCI/NCC 审者和 FBT/WDM 等作者。彼此另有真实旧交叉审查，均不冒称与整个祖先链无关系。本人不是 FBT/SCT 的原审者。本张只审 ABT 的新形成，**1 张完整票、0 张祖先票**。本人暂停的 native 形成稿与刚闭合 GTR 审票不构成 ABT 前提，旧字节保持；审查中收到的 GTR 接收身份只登记收到，没有新读其正文或纳入本票。

## 2. 原有限合同、block 比较和 balanced 定义：ABT1–6

原图由不交 \(A,B\) 和唯一跨边 \(uv\) 组成，内部可任意有限、强耦合、有环或不连通；跨边 \(\epsilon=\tanh J_{uv}\in[0,1/4]\)。全部原 \(w\ge0,q\ge0\)、\(qF\le w\) 和整个 observed space 的 \(\rho\le1\) 保留。零率 source 坐标没有从 \(X\) 丢弃，source-free observed 块没有从 norm 丢弃。实际 \(O_t=ts+B_t^{\rm raw}\) 是同一个原自旋样本和全部原噪声；创新 Brownian 与 raw noise 的角色不混同。

\(\|s\|^2=\sum q_i\) 为常数使 posterior 场正是 \(\sqrt q\,z\)，无遗漏的时间依赖自旋权。完整 tensor \(-\kappa_4(X,s_i,s_j,s_k)\) 的零时 ordered square 是原 \(T_0\)。有 active root 时 \(T_{kkk}(0)=2F_kq_k^{3/2}>0\)；没有 active root 时，非负源和正耦合连通分量分解使所有 raw source channels 为零，不除 \(T_0\)。

切边后只用于证明的零场两块满足 entrywise \(G_A,G_B\le G\) 的对应子矩阵。故 \(\rho_A,\rho_B\le\rho\)，且 \(F_x^A\le F_x\)，所以原同一 \(q\) 满足 \(q_xF_x^A\le w_x\)。port 的 source covariance \(F_A\le F_u\)，反向亦同。对任意单位向量 \(r\)，协方差 Cauchy–Schwarz 给
\[
|\operatorname{Cov}_{A,0}(\sigma_u,r\cdot s_A)|^2
\le\operatorname{Var}(\sigma_u)\operatorname{Var}(r\cdot s_A)\le\rho_A,
\]
故 \(a_A^2\le\rho_A\)，同理 \(a_B^2\le\rho_B\)。\(\rho_A=0\) 意味所有 \(q_i=0\)（对角即 \(q_i\)），该块没有 observed coordinate，相应混合 tensor 为零，不用除以零的半群参数。

三 distinct observations 跨 cut 时 singleton-side observation 唯一；source 选其同侧且不等于该 observation，确使四个物理点两边各二个。majority 侧两点本来 distinct，source 不会与它们重合。source 求和仍在每个 tensor entry 的平方里面，包括 unobserved source。此选择不条件化一个新端点 law。SCT 给原 \(\zeta_{\rm src}\in[0,1]\)；\(\Gamma\) 是显式原完整 \(T_0\) 下的系数，暂不称其自动有界。**ABT1–6 通过。**

## 3. 有界梯度 posterior 的维数无关导数界：ABT9–13

### 3.1 实际 harmonic equation

对固定有限自旋 observable \(Y\)，记指数分母 \(Z\)、分子 \(N=E_0[Y e^{z\cdot s}]\)。两者都满足 \(\Delta N=(\sum q_i)N\)、\(\Delta Z=(\sum q_i)Z\)。对 \(f=N/Z\) 直接微分即
\[
\tfrac12\Delta f+\nabla\log Z\cdot\nabla f=0,\qquad \nabla\log Z=m.
\]
所以 ABT9 使用的是原 observation innovation 的同一 generator。\(Y\) 可 signed，有限自旋保证其有界；不要求高阶 cumulant 有符号。

DSS 的 finite arbitrary-real-field pair covariance 比较与 spin association 给逐条目 cap，协方差自身 PSD 再给 \(0\preceq C(z)\preceq\rho I\)。这里不能声称 \(C(z)\preceq C(0)\)。本人本轮直接核过官方 Corollary1.3 声明和其从 Theorem1.1 推出的短证明，来源范围见§10；没有把它扩为高阶导数 monotonicity。

### 3.2 反向 Poincaré 的方向与 Hilbert 范数

在固定有限模型，\(m\) 有界且全局 Lipschitz，导数 flow \(J_r\) 满足 \(\|J_r\|_{\rm op}\le e^{\rho r}\)。对 Hilbert-valued \(g\)，链式法则、Jensen 及 \(\|Dg\,J_r\|_{\rm HS}\le\|Dg\|_{\rm HS}\|J_r\|_{\rm op}\) 给
\[
\|DP_rg\|_{\rm HS}^2\le e^{2\rho r}P_r\|Dg\|_{\rm HS}^2.
\]
此处没有把 Hilbert 维数乘进去。对 \(\frac12\Delta\) 的 carré du champ 直接微分 \(P_s\|P_{r-s}g\|^2\) 给原文 variance integral，系数恰为1。

再以 \(P_{r-s}g\) 为测试、时间 \(s\) 使用上式，得到
\[
P_s\|DP_{r-s}g\|_{\rm HS}^2
\ge e^{-2\rho s}\|DP_rg\|_{\rm HS}^2.
\]
积分后左边等于 variance，且不超过 \(\|g\|_\infty^2\)，因此
\[
\|DP_rg\|_{\rm HS}\le
\sqrt{\frac{2\rho}{1-e^{-2\rho r}}}\,\|g\|_\infty.
\]
这核准 ABT11 的不等式方向、常数和 dimension-free Hilbert extension。应用者是有界的有限-spin 函数，不需要扩张到任意无界 \(g\)。

### 3.3 二阶与三阶

令 \(v=\nabla f\)，微分 \(Lf=0\) 给 \(Lv=-Cv\)，于是
\[
v=P_rv+\int_0^rP_s(Cv)\,ds.
\]
若 \(\sup|v|\le a\)，则 \(\sup|Cv|\le\rho a\)。用刚证的梯度平滑界并取 \(r=\log2/(2\rho)\)，有 \(c_r=2\sqrt\rho\) 和
\[
\int_0^r c_sds
=\sqrt{2/\rho}\operatorname{arcosh}(\sqrt2)=d/\sqrt\rho.
\]
\(d<2\) 来自 \(\cosh(\sqrt2)\ge2>\sqrt2\)。故 \(c=2+d<4\)，得到 \(\|D^2f\|_{\rm HS}\le c\sqrt\rho\,a\)，即 ABT12。

再令 \(H=D^2f\)，完整微分给
\[
LH=-CH-HC-(v\cdot\nabla)C.
\]
最后一项来自 \(\sum_l v_l\partial_{ij}m_l\)；三阶 cumulant 的对称性使其正是 \((v\cdot\nabla)C_{ij}\)，不能遗漏或改为零。

在指定 \(z\) 仅把 \(b=v(z)\) 当常向量。对 observable \(b\cdot s\)，其 posterior gradient 在所有场 \(y\) 都是 \(C(y)b\)，范数不超过 \(\rho|b|\)。已证明的二阶界遂给
\[
\|(b\cdot\nabla)C(z)\|_{\rm HS}\le c\rho^{3/2}|b|
\le c\rho^{3/2}a.
\]
没有对随 \(y\) 变化的 \(v(y)\) 错当常量。其余 \(CH,HC\) 各至多 \(c\rho^{3/2}a\)，故 \(\|LH\|_\infty\le3c\rho^{3/2}a\)。再将 Dynkin/平滑论证用于 matrix-valued \(H\)，得
\[
\|DH\|_{\rm HS}\le c(2+3d)\rho a<32\rho a.
\]
这就给 ABT10 两界。三阶的 HS 范数包含全部 ordered 三指标，不是只对一个方向的 operator norm。

固定有限模型的全部 posterior derivatives 有界，使 Dynkin、smooth flow 和局部 cutoffs 合法；微分 forcing integral 的 \(c_s=O(s^{-1/2})\) 可积，避开 \(s=0\) 后普通微分成立。没有把尚待证明的统一高阶界用于初始正则性，也没有要求 \(\sum q\) 有界作为最终常数。零梯度或零观察维数情形直接为零。**ABT9–13 及其全部未编号证明通过。**

## 4. 原切块实际能量与小时间：ABT14–18

port mean \(f=E_z\sigma_v\) 的 gradient 由全场比较逐条目控制于原零场 row，所以 \(\sup|\nabla f|\le a_B\)。零场 spin flip 使 \(f\) odd，\(D^2f\) odd，原实际 output density even。\(D^2f\) 各条目在该法下均值为零。

固定 \(t>0\)，实际 density 为 \(\varphi_t e^{-t\sum q/2}\zeta(z)\)，故其负 log Hessian 至少 \((t^{-1}-\rho)I\)。严格 \(t\rho<1\) 时，reversible proof diffusion \(\Delta-\nabla V\cdot\nabla\) 的梯度收缩及积分 variance 给 Poincaré 常数 \((t^{-1}-\rho)^{-1}\)。这是另一个用于证明泛函不等式的 diffusion，不是把实际 law 换成 ABT11 的 \(P_r\)。实际 Gaussian mixture 的尾部和有界测试导数允许 cutoffs。按条目相加、使用 ABT10 三阶 HS 界，得到 ABT14 的 \(1024\rho^2a^2t/(1-\rho t)\)，以及独立的 \(16\rho a^2\) cap。\(t=0\) Hessian 为零。

对 \(A\) 中 full restricted source，逐条目
\[
0\le(b_A)_i\le\sqrt{q_i}F_i^A,\qquad
0\le(v_A)_i\le\sqrt{q_i}G_A(u,i).
\]
因此 \(b_A\cdot v_A\le\sum_iG_A(u,i)q_iF_i^A\le F_A\)。这里用的是切块继承的完整 source adaptation，绝没有假定 point source 也满足 adaptation。\(0\le c_A\le F_A\) 同样由非负权求和得到。

posterior \(E(X_A\sigma_u)\)、\(EX_A\)、\(E\sigma_u\) 都是原切块实际 martingales；减去后两者的完整 Ito product 给 \(Lc_A=-b_A\cdot v_A\)。故
\[
E c_A(O_T)^2-F_A^2
=\int_0^T E\|H_A\|^2dt-2\int_0^T E[c_A b_A\cdot v_A]dt.
\]
终端差非正，乘积至多 \(F_A^2\)，给 ABT16 的 \(2TF_A^2\)；不是把终端项无根据地抹掉。

port row \(v_B=\nabla b\) 满足 \(dv_B=H_BdW-C_Bv_Bdt\)。全场 row envelope 使 \(E\|v_B(T)\|^2\le a_B^2=\|v_B(0)\|^2\)，从而
\[
\int_0^T E_B\|H_B\|_{\rm HS}^2dt
\le2\rho_BT a_B^2.
\]
ABT10 又给全时点 \(16\rho_Ba_B^2\)。若 \(t\le1/(2\rho)\)，则 \(1-\rho_Bt\ge1/2\)，ABT14 给 \(2048\rho_B^2a_B^2t\)。因此 ABT18 的两系数是 \(16\cdot2=32\) 及 \(2048\cdot2=4096\)，后者用 \(\int tE_A\|H_A\|^2\le T\int E_A\|H_A\|^2\)。其闭端点 \(T=1/(2\rho)\) 完全合法，不碰 Poincaré 奇点。

这些仅是切块真实辅助期望，稍后必须通过原先验恒等式进入原 interacting expectation；目前没有假装两块在原 law 下独立。**ABT14–18 通过。**

## 5. 四项桥导数、真实先验消项和常数：ABT19–23

展开唯一桥 Boltzmann 因子给原文 exact partition 式，\(D=1+\epsilon ab\ge3/4\)。只有 \(\log D\) 同时依赖两块，故它承担该四 cumulant；内部其他 log partition 的 mixed derivatives 为零。

先在 \(X_A,s_i\) 微分后得到
\[
\epsilon bH_A/D-\epsilon^2b^2c_Av_A/D^2.
\]
再在 \(B\) 两次微分：\(b/D\) 的一、二阶导数是 \(D^{-2}\)、\(-2\epsilon aD^{-3}\)；\(b^2/D^2\) 的为 \(2bD^{-3}\)、\(2(1-2\epsilon ab)D^{-4}\)。链式法则即产生 ABT20 的全部四项、tensor product 顺序、负号和系数2。source 方向先在全部 finite-spin 场中取导数，故包含零率 source 而不需要 \(1/\sqrt{q_x}\)。

四个系数绝对值依次不超过 \(2\epsilon,5\epsilon^2,5\epsilon^2,10\epsilon^2\)：可分别用 \(16/9<2\)、\(128/27<5\)、\(128/27<5\)、\(768/81<10\)。这些是全实场上界，不能在保留 \(D\) 的原式中直接将两块期望分解。

零场独立参考块的 port mean 为零，所以原先验恰为
\(\mu_A\mu_B(1+\epsilon\sigma_u\sigma_v)\)，normalizer 为1。对分别 even 的 \(f_A,g_B\)，在某一块同时翻转其全部自旋和原噪声，使输出反号，额外 port spin 反号；于是含它的单块期望为零。桥修正因此精确消失，原 interacting actual expectation 等于两个 cut-block expectation 的乘积。这是原先验身份加 parity，不是原 posterior 的独立性。

ABT20 先逐项系数上界再用四项平方不等式，系数成为 \(16,100,100,400\)。\(H_A,H_B\) 是 odd，平方 even，\(c_A,v_A,v_B\) even；取点值 cap 后剩下的分别 even 因子均可用上述 exact cancellation。因此 ABT22 的四个积分都是原 interacting expectation 的合法上界。

第一项用 ABT18 后分别为 \(512\epsilon^2 F_A^2\rho_Ba_B^2T\) 和 \(65536\epsilon^2 F_A^2\rho_B^2a_B^2T^2\)。其余三项依次至多
\[
200,\quad200,\quad400
\]
倍的 \(\epsilon^4F_A^2\rho_Ba_B^2T\)，分别用了 \(a_B^4\le\rho_Ba_B^2\)、\(a_A^2\le\rho_A\le1\)。和为800，没有内部维数、耦合或总率因子。交换两块得对应 \(K_B\) 式。**ABT19–23 通过。**

## 6. 标签计数、source collision 和最终两界：ABT7–8、24–25

先允许 source 等于 singleton observation，得到 \(G_{\rm bal}\)。base \(K_A(i;j,k)\) 已对 ordered \(j,k\) 求和，限制 \(j\ne k\) 只减小平方和。singleton 在观察 triple 中恰有三种位置，故 factor3，不是额外再乘2或6。把两种块方向相加给 ABT24 与 \(\Gamma\) 的原文定义；small-time 用各自 \(\rho_A,\rho_B\le\rho\)。

要删除的 source 项是 singleton \(r\) 的 \(\mathcal U_{rij}\)，由 cumulant 对称性将其移到 source-onsite slot，没有改变 \(w_r\) 或任何 \(q\)。每个 ordered observation triple 只有这一项，不是 SCT 的三项 source-collision sum。按三种 singleton 位置，平方和至多为 \(3\|\mathcal U\|^2\)：两方向限制覆盖的是同一个全 \(r\)-sum 的不交子集，不能再加一倍。于是
\[
\mathcal F^{\rm bal}=G_{\rm bal}-U_{\rm bal},\qquad
B_{U_{\rm bal}}\le3\zeta_{\rm src}T(1+\sqrt{4+\rho T})^2.
\]
SCT14 在同一个原完整图、原 source/rates/输出和 \(T_0\) 下适用；没有将切块的 SCT denominator 当成全图 denominator。

在同一 actual output、时间、ordered-entry 的 \(L^2\) Hilbert 空间取 Minkowski，两个范数之和分别给 ABT7 和 ABT8 的 \(\sqrt3\) 因子，平方后为3；全部显示常数和 \(\Gamma,\zeta_{\rm src}\) 因子准确。source 求和后的 signed cross 未从恒等式中擅自删除，而是被这个明确 norm inequality 控制。

ABT8 的 \(\epsilon^2\) 接口项由 \(T\) 改为 \(T^2\)，但其 \(\epsilon^4T\) 与 collision 项仍在；它不意味着整个 \(B_{\rm bal}=O(T^2)\)，也不保证在允许区间每一点都数值小于 ABT7。freeze 已明示这一范围。两界不是 homogeneous 倍数的 balanced 初始能量传播。

\(\epsilon=0\) 时实际 mixed cumulant 为零；粗上界 collision 部分可不显示该取消，不是矛盾。\(T=0\) 两界为零；空观察块、zero-cap 块、零 source restriction 直接零项，未除 \(F_A,F_B,a_A,a_B\)。**ABT7–8、24–25 与全部端点说明通过。**

## 7. 原 port fraction 与非空的大图类：ABT26–27

零场 \(\sigma_u^2=1\) 和 spin flip 给 \(-\kappa_4(X,\sigma_u,\sigma_u,\sigma_u)=2F_u\)，所以 \(\mathcal T_{uuu}(0)=2F_uq_u^{3/2}\)。\(u\ne v\) 的这两个 entries 是完整 ordered \(T_0\) 中不交项，故 \(\zeta_{\rm port}\le1\)。

当且仅当此节要求 \(q_u,q_v>0\) 时，逐项比较 \(F_A\le F_u,F_B\le F_v\) 得
\[
\Gamma\le
\max\left\{\frac{\rho_Ba_B^2}{4q_u^3},\frac{\rho_Aa_A^2}{4q_v^3}\right\}
\frac{4F_u^2q_u^3+4F_v^2q_v^3}{T_0}.
\]
这就是 ABT27；\(F_u=0\) 则 \(F_A=0\)，保持 raw inequality，不另取 \(F\) 的倒数。若 ports 原率 \(\ge q_*>0\)，\(\rho_Ba_B^2,\rho_Aa_A^2\le\rho^2\) 给 \(K_{\rm port}\le\rho^2/(4q_*^3)\)。并未用两条对角替换完整归一化。

大图例取 \(w_u=w_v=1\)、其他所有源严格正且总和不超过1，\(F_x\ge w_x>0\)，在模型创建时取固定 \(q_x=w_x/F_x\)。这是该有限模型的原率，后续 output expectation 中不重新适配。令 \(v=\sqrt q\,F>0\)，则
\[
\sqrt Q\,G\sqrt Q\,v=\sqrt Q\,GQF=\sqrt Q\,Gw=v.
\]
非负矩阵对严格正 \(v\) 的加权 max-norm 比较给谱半径不超过1；已有 eigenvalue1 和协方差 PSD 给完整 \(\rho=1\)。\(F_u,F_v\le\sum w\le3\) 使 ports \(q\ge1/3\)，故 \(K_{\rm port}\le27/4\)，与两块大小及内部强耦合无关。

这个类并不暗含总率界：加入孤立正小源点可有其 \(q=1\)。强耦合三角形的 tanh interaction matrix 若 \(2\tanh J>1\)，其主子矩阵 Perron 根大于1；任何严格正 \(q\) 都不能满足 WDM 的 \(Tq\le\eta q,\eta<1\)。因此允许 internally cyclic 且不满足那个额外条件的例子真实存在；本稿没有借用 WDM 的整体支付。

但这是明确随有限图选择的源/率族。固定临界 Gaussian 的 \(\lambda_R\to\infty\) 会使固定 port \(q\to0\)，且一般 cubic box 不具有单边 cut；这里无统一替代。**ABT26–27 及例类证明通过。**

## 8. 完整原 current/Gram 与 signed 范围：ABT28–30

本轮直接核 RP1–155 的 finite partition 接口。支持的 source endpoint 上
\[
-w_a\kappa_4(\sigma_a,s_k,s_i,s_j)
=2f_k\omega_{ak}E_{Q_{ak}}[R_C^2(H_C)_{ij}].
\]
没有 \(q_a^{-1}\)，所以 unobserved source 保留。\(G_{ak}=0\) 的 channel 仅 raw zero；\(a=k\) 取消 parity 但仍是物理标记的 double-vacuum 根。原 \(Q\) 包含正偶电流，非 odd-only 分量。

乘上 deterministic balanced entry mask **在 source mean 内部**选择，然后 source/component 平均后平方，正是 ABT29 的第一个式。两份 source/current records 的 product 展开由一次 \(g\)、完整 \(T_0\) 的 \(\bar\Pi_0\) 表示，\(g\) 只在同一恒等式中取消。共同 active root 使 \(g\ge q_k^2>0\)。\(\bar\Pi_0\) 的 marginal 保持原 \(\Pi_0\)，没有以 selected endpoint 的概率再归一化。

率加权 \(H_C\) 是 full covariance 减 deleted covariance 再减两倍 score square，complement 坐标 zero-extension。两次 mask 可以不同，不要求 masked pair inner product 非负；被支付的是完整相加之后的 tensor square。插入同一 output 的 \(R_C=e^{-tM_C/2}p^0_{C,t}/p_t\)，得到原质量 damping 和共同 \(p_t^{-3}\)，删除坐标仍留 pure noise。任何 \(H=Z+Y\) 展开均保留 \(ZZ,ZY,YZ,YY\)，没有给四个 absolute terms 或 inverse-\(g\) moment 分别支付。

balanced 与 source-complement 能落在同一个 observation entry，故不正交。ABT30 是同一 path-time Hilbert 空间的 Cauchy–Schwarz，含精确系数2；\(B_{\rm unbal}\) 包含三加一及四点全在一块等全部剩余 four-distinct source 项，仍未付。重复观察与 source collisions 维持 ROT/SCT 原归属。多个重叠 bridge 不能免费选边相加或丢 source-sum crosses。**ABT28–30 通过。**

## 9. 真正增量与未付目标

ABT 超过旧 FBT 两 dimer / disconnected sum 的内容，是 bounded-gradient posterior 的 uniform 二/三阶 HS 控制、适配 source-port 的实际能量和任意内部块的 balanced 累计费用，以及在明确 port-rate 条件下以旧原 diagonal fraction 支付接口系数。exact weak-edge differentiation 和 even-factor cancellation 仍归 FBT；SCT 的 onsite 支付、RP 的 current/normalization、DSS pair cap 和 classical semigroup 方法不计新发明。

所有估计是有限图、原实际 expectation 的非齐次 upper budget。它们不自动覆盖剩余物理标签、多个重叠接口、一般 \(M_1\)、完整 moving tensor、原 native \(\Theta/NE7\) 或正概率响应下界。没有 infinite current/output/\(\Pi_0\) 的构造或过限，也没有用有限统一常数交换 scale/source/volume limits。

原临界三维固定纯幂归一化、全实 mesh、全部实 Schwartz mixed moments、同一非 Gaussian 场、OS/clustering、完整 Möbius/SCT 和正归一化第四幅度仍 OPEN。这里有限例类中的 source 可以随图变化，不冒充固定 Gaussian 原态应用；也不把一个已付 sector 的上界当成它保有非消失质量的下界。主稿、freeze 对这些限制均准确。

## 10. 本人真实来源读深、归属和行政边界

以下只记本轮本人实际读域；每件精确七身份在 delivery 中绑定。作者过去自读、FBT reviewer 的来源阅读、旧 SCT 本人历史读取不能被复制为本轮新读。

| 来源 | 本轮实际读取 | 使用范围 |
|---|---|---|
| four-distinct-tensor-weak-bridge-transfer.md，988f27dc2c283fe2f78cfc0b7cb58c9d65252f06 | 全254 LF，2cd0b8 | exact bridge 与 actual parity，核旧图类边界 |
| FBT full-review，cf8b1beda352635179833ea51866db2f1a44cad5 | 全286 LF，39a52b | 实际闭合的具体证明与归属；不增祖先票 |
| FBT author-acceptance，483cfd5b365c8656d2e2f34bbff997d7f94cba31 | 全64 LF，82e1ac | 同 exact objects 的真实作者接收，非替代新证明 |
| source-onsite-and-collision-tensor-payment.md，1561d3421c1fa378729bf50a4b9ce41f0bab0a21 | 1–250 /378，4c5e6a，部分 | SCT4 cap、SCT14 source-onsite、碰撞和残余 |
| SCT full-review，4701f96f83a11ae5dcb9553f7db4572979acba43 | 1–173 /249，121d1a，部分 | operative actual row/payment/normalization |
| SCT author-acceptance，d9486185b50db45779be36f1cc6f6e9c07f2bfe9 | 全77 LF，89039e | 同对象实际接收与零率/原 signed 范围 |
| peer_alb_upstream/root-pair-posterior-budget.md，016dbf0d0bddadbda6910aa0f24852657732f497 | 1–155 /266，8ada9c，部分 | finite endpoint、完整 current、\(2f_k\)、一次 \(g/T_0\) 与共同密度 |
| weighted-dobrushin-actual-gram-mass-damping.md，13cb564b8b9eac8c31a7a87bb105d0d61d38d56b | 1–70（61e413）、145–200（a42d67），部分 | WDM2 的额外条件、WDM15 cap 和 finite Poincaré 范围；不采用 WDM 整体支付 |
| 作者 manifest 其余 old chains、UC/CV、THC、JSC/其他旧探索与作者 forming checkpoint | 本轮 identity-only | preservation / declared history，不语义打开形成稿，不自动采用其 theorem |

本轮另直接打开官方 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)。首返回 turn307view0 的 operative 阅读为 L48–81（finite setup、Theorem1.1、Corollary1.3 及非单调性警告）；第二返回 turn309view0 的 operative 阅读为 L263–286（corollary 的短 derivative proof 与另一推导）。两次返回另显示的 induction 片段不记成完整 Theorem1.1 证明或全篇阅读。仅采用 finite arbitrary-field pair covariance 这个准确范围，未移植高阶符号。未保存或拟归档整段论文 web-return；delivery 只记录 URL、检索 ref 和实际范围。

ABT11 的 classical variance/gradient 和 ABT14 的 strongly-convex Poincaré 在冻结稿已给所需有限证明，本票按§3–4手工重建，不依赖未经阅读的新经典定理。作者对 TPL、Gaussian checkpoint、UC/CV 的 bounded deduplication 是其真实历史声明；本人未复制该范围或扩大成全库/全球首创结论。

06:28:37.906694 UTC，6a5806，本人对作者 inputs 的全部45个不同路径核七身份，0 mismatch，包括仅身份保护的 forming checkpoint；没有执行其内容。加四候选对象、本人隔离历史及已冻 GTR 三审者件的最终保护随后写入 delivery。最终完整自读 review/delivery、全输入末守卫、guard 全读与终核之后才正式交付作者和 root；这些未来动作不在本段预签。

## 11. 全部覆盖和结案条件

| 编号 | 本票核查位置 | 判定 |
|---|---|---|
| ABT1–6 | 原法、full norm/source、cut 比较、balanced 定义及原 fraction，§2 | PASS |
| ABT7–8 | 同 actual Hilbert-space 合并与严格 small-time 含义，§6 | PASS |
| ABT9–13 | harmonic equation、反向 variance、二/三阶 HS、forcing 与正则性，§3 | PASS |
| ABT14–18 | actual symmetric Poincaré、source adaptation、终端项、两能量，§4 | PASS |
| ABT19–23 | exact bridge、四项导数、真实先验 parity、全部系数，§5 | PASS |
| ABT24–25 | ordered 计数、三种 singleton 位置、source collision 扣除，§6 | PASS |
| ABT26–27 | 完整 denominator、port fraction、全正大图类及限制，§7 | PASS |
| ABT28–30 | 原 endpoint/current/一次 Gram、全 signed 与未付 cross，§8 | PASS |

所有未编号、来源/形成历史、端点与有限范围、四份作者记录同时纳入唯一整票。没有为使结论成立增设原稿之外的假设，未修改候选或请求作者共同补证。只写本新 scratch review、delivery 和行政 guard；不改旧件、peer/shared、repo/stage/remote，不读 AGENTS2。数学全部手工；uv Python 仅自写文本/JSON/路径/时间/身份，没有 mathematical program、CAS、模拟、枚举或 received helper。真实作者接收及 parent 采用须后续本人完整读取，本票不代签。
