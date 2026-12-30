# 第107批：spin operator 对线性证书的限制与原单 pin 响应缺口

Unit：**Ising 3.3.3**。日期：2026-10-09 UTC。原始问题：**OPEN**。

本批采用 [SOC 主稿](../work/spin-operator-ceiling-for-direct-allocation-certificates.md)及[完整非作者审稿](../work/review-spin-operator-ceiling-for-direct-allocation-certificates.md)，SOC1–14 与全部未编号证明均 PASS、零必修。主稿唯一作者为 review_native_initial_cost，审稿人为 retained_profile_continuation。审稿人冻结前收到过实质性概要，但没有提供证明构造、反馈或修补；审稿明确披露这一事实，不称盲审。

本批的进展是排清一种仍可能被误用的原幅度证书：peer 3.3.6 的 PS 已经支付真实分母下的全阶 even 后验上界，但其适用的 spin-operator 范围把现有 **linear odd 下界**同时限制在 \(O(R^{-1})\)。优化观测位置、重复次数或允许时间不能靠这组证书得到常数级正幅度。这个结论不限制完整 nonlinear odd 后验，也不是物理 deficit 的上界。

同批保存此前已冻结的[固定 free patch 与单正 pin 响应接入卡](../../../../peer-audits/fixed-patch-pin-response-2026-10-09/fixed-patch-and-single-pin-response-interface.md)及[原来源元数据](../../../../peer-audits/fixed-patch-pin-response-2026-10-09/source-and-freeze.json)。它把一个可用的正幅度条件明确写回原自旋条件律，但没有证明所需正响应；该卡按探索记录保存，不增独审票。

## 1. 原目标与当前采用边界

原题仍要求原三维临界最近邻自由 Ising、同一个 \(1/2<\Delta_\sigma<1\) 与同一个非零纯幂归一化，沿全部实网格得到唯一的完整 \(\mathcal S'\) 法则及全部 Schwartz 混合矩，并证明非高斯性、指定 OS/聚类性质、分离核的光滑性与完整允许 Möbius/SCT 共变；或者严格否定原量词。这里没有把一个条件序列上的结论、局部源变换、有限观测证书或现有同行结论名称当成原题的替代品。

第106批已发表的 WTC/IFP 在同 SQ、原 \(\delta_R\to0\) 假设下，扩充了全强度后验控制；本批 SOC 的原 full-Gaussian \(O(R^{-1})\) 证书限制**不需要**这个假设。正 pin 卡同样保留全部充分大实尺度，没有另加 \(\delta_R\to0\) 或两侧幂律。它所缺的是正响应本身。

参见第106批[固定已发表报告](https://github.com/TheorySwampland/ising-model/blob/b984ce9182c4128a0ad3512f0053fa6624981b74/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-all-strength-source-tails-and-variance-2026-10-09.md)。该提交及13件完整读回的实际凭据在 [publication-batch106.json](../../../../publication-batch106.json)。

## 2. 原 source/spin 协方差块给出更直接的费用限制

取原有限自由零场铁磁 pair-Ising，非负原源
\[
X=\sum_x w_x\sigma_x,\qquad
C=EX^2>0,\qquad F_i=E(X\sigma_{x_i}),\qquad s_i=F_i^2/C.
\]
观察标签 \(i\) 是独立噪声副本，物理点 \(x_i\) 可以重复。对任意 \(a_i\ge0\)，令
\[
K_a=D_{\sqrt a}GD_{\sqrt a},\qquad
\rho_a=\|K_a\|,\qquad
A_a=\sum_i a_i s_i^2,\qquad
s_I=\max_{i\in I}s_i.
\]
这里 \(G_{ij}=E(\sigma_{x_i}\sigma_{x_j})\) 是原 **spin** 协方差。它不同于稍后 overlap 的 \(G^{\circ2}\)。

实际随机向量 \((X,(\sqrt{a_i}\sigma_{x_i})_i)\) 的协方差块正半定。写 \(c_i=\sqrt{a_i}F_i\)，其标量 Schur 补给
\[
K_a\succeq cc^T/C,\qquad
\sum_i a_i s_i=\|c\|^2/C\le\rho_a,\qquad
\boxed{A_a\le s_I\rho_a.}
\]
最后一步只用 \(s_i^2\le s_I s_i\)。在 \(c=0\)、零强度、空集合或物理重复导致矩阵奇异时都成立；没有求 \(G^{-1}\)，也没有声称任意外场后验协方差受零场 \(G\) 的 Loewner 支配。详见 SOC1–3 与审稿 RSOC1–2。

peer 3.3.6 的 CB 先前给出 \(A_a\le s_I\sqrt{\operatorname{Tr}K_a^2}\)。SOC 使用原 source/spin 的一个协方差块，把右端收紧为 PS 时间限制实际使用的 operator norm。这是本批的新付款关系；CB 的原 trace 费用和 PS 的全阶后验定理仍各有其原作者与证明范围。

## 3. 真实 direct-allocation 线性 odd 信号

取两份原独立副本 \(\sigma,\tau\)，令 \(q_x=\sigma_x\tau_x\)、\(X'=\sum_xw_x\tau_x\)，以及原 allocation odd source
\[
d=E(XX'/C\mid q).
\]
条件期望和副本独立性给
\[
Ed=0,\quad E(dq_{x_i})=s_i,\quad E(q_{x_i}q_{x_j})=G_{ij}^2.
\]
观察原 direct Gaussian 输出
\(Y_i=\sqrt{a_i}q_{x_i}+N_i\)，独立噪声包括同点副本。写
\[
M_a=D_{\sqrt a}G^{\circ2}D_{\sqrt a},\qquad
v_i=\sqrt{a_i}s_i.
\]
则 \(d\) 在线性输出闭包中的有限维投影能量精确为
\[
L_a=v^T(I+M_a)^{-1}v\le A_a\le s_I\rho_a.
\]

完整 odd 后验的能量满足
\[
E\{E(d\mid Y)^2\}\ge L_a.
\]
不能把方向反过来。若 \(U_a\ge0\) 是同一真实输出上 common even 后验方差的上界，原 allocation-FKG 接口给出的线性证书是 \([L_a-U_a]_+\)，因此
\[
0\le[L_a-U_a]_+\le L_a.
\]
SOC 限制的是这个证书。它不排除一个更好的 nonlinear odd 下界，也不把 auxiliary direct 输出替成物理 quotient、原硬记录或 native current。原 GA 的 source/deficit 接口和线性投影来源在主稿与精确账本分别标明。

## 4. 两个实际适用范围都保留 \(O(R^{-1})\) 限制

**PS23 全部允许时间。** 写 \(a_i=t u_i^2\)、\(K_0=D_uGD_u\)、\(\rho=\|K_0\|\)。PS23 的必要条件包含 \(36t\rho<1\)，从而
\[
L_{tu^2}\le tA\le t s_I\rho\le s_I/36.
\]
PS23 的额外单坐标条件仍需满足；这里只利用一个必要条件，不称它足够适用 PS23。无论 trace 成本多大、\(\rho/\sqrt{\operatorname{Tr}K_0^2}\) 多小，允许时间内的线性证书都受此界。没有通过微分一个粗指数上界推断真实导数。

**PS6 的完整 direct strong/weak 类。** 其精确参数是
\[
0\le r_i^+\le r_0<1,\qquad
0\le r_i^-\le c_0r_i^+,\qquad
c_0=6^{-1/(1-r_0)}.
\]
balanced bit \(\varepsilon\) 在 \(Y=\sqrt r\,\varepsilon+N\) 下的 posterior reliability 满足
\[
b(r)=E\{E(\varepsilon\mid Y)^2\}\ge r/(1+r),
\]
因为全条件期望支配线性回归。direct 情况 \(e_i=b(r_i^+)\)，故
\(e_i\ge r_i^-/[c_0(1+r_0)]\)。若 PS6 的 \(K_e=D_{\sqrt e}GD_{\sqrt e}\) 满足 \(\kappa=\|K_e\|<1\)，实际对角 congruence 给
\[
\rho_{r^-}\le c_0(1+r_0)\kappa,\qquad
\boxed{L_{r^-}\le s_I c_0(1+r_0)\kappa\le s_I/3.}
\]
\(e_i=0\) 时两种强度也为零；没有非法除零或不同 congruence 之间的 Loewner 比较。PS6 真实 even 上界仍要满足其余 strict margin 和 determinant 成本假设。

物理 quotient 的局部 reliability 是 \(b(r)^2\)，输出也不同；上述 direct 比较没有迁移到 quotient。参见 SOC8–13、完整审稿 RSOC6–8，以及[固定 PS 原稿](https://github.com/TheorySwampland/ising-model/blob/b9057f247df0f5710b1020c1c8bf2b73db043c0a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-posterior-marked-source-budget.md)。

## 5. 全 Gaussian 原源与全部实尺度

对原 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、\(\lambda_R=\sum_xG(x)w_R(x)\)，既有 WS/CB 证明
\[
0\le F_R(i)\le F_R(0)=\lambda_R,\qquad
F_R(i)\ge w_R(i)\lambda_R.
\]
因此原 variance 满足 \(C_R\ge\lambda_RW_{R/\sqrt2}\)，而
\[
s_*(R)=\sup_iF_R(i)^2/C_R
=\lambda_R^2/C_R
\le\lambda_R/W_{R/\sqrt2}\le C_{\rm fixed}/R
\]
对全部实 \(R\ge1\) 成立。最后一步使用已在 CB/完整审稿中核过的临界红外界：\(\lambda_R\le CR^2\)、\(W_{R/\sqrt2}\ge cR^3\)。本批没有另称重新读完其外部 primary 证明。

所以任意位置、破碎窗口、重复副本与允许强度上的上述线性证书，统一至多 \(C/R\)。反过来，如果某个 direct profile 的线性能量确实至少为 \(\epsilon>0\)，SOC6 必然要求
\[
\rho_a\ge\epsilon/s_*(R)\ge c_{\rm fixed}\epsilon R.
\]
这只是同一不等式的方向诊断：想沿线性 odd 继续，必须支付远超当前 operator 适用范围的 even 后验控制；它没有给那份控制。

限序为固定源/观察集先过真正自由外盒，固定 \(R\) 恢复原可和源，再变尺度。可数副本在线性 \(L^2\) 子空间中逐步闭包，有限投影能量单调并保留共同上界；不把无限标准噪声序列当 \(\ell^2\) 向量，也不从这一线性闭包推出完整后验的 determinant 完成。

## 6. 保存的 pin 响应接口：正幅度仍需原条件律付款

[接入卡](../../../../peer-audits/fixed-patch-pin-response-2026-10-09/fixed-patch-and-single-pin-response-interface.md)全文记录 peer 3.3.9 的 FT/FS 和 Defect 的有限第四阶 coupling-order 来源。FT 已给原紧支撑正源在任意合适固定宏观 free patch 内的方差比例 \(v_N^{\rm patch}/V_N\ge q_{f,L}>0\)，并能将 patch 的正 Binder 幅度乘以 \(q_{f,L}^2\) 转回原模型。它没有先付 patch 正幅度。

在一个真实有限 patch 上，写 \(M=\sum w_x\sigma_x\)、\(v=EM^2\)、
\[
F_x=E(\sigma_xM),\qquad
D_x=-\kappa_4(\sigma_x,M,M,M).
\]
Lebowitz 与 GKS 给 \(0\le D_x\le2vF_x\)。实际 \(E_x^+=E(\cdot\mid\sigma_x=+1)\) 的 spin flip 恒等式给
\[
-\kappa_{3,x}^+(M)=D_x-2F_x^3.
\]
以原有序二源的首端点边缘
\(\pi_x=w_xF_x/v\) 选择 root，并令
\[
Y_x=\left[-\frac{\kappa_{3,x}^+(M)}{vF_x}\right]_+,\qquad
K=-\kappa_4(M)/v^2.
\]
则
\[
0\le Y_x\le2,\qquad
0\le K-E_\pi Y_x\le2F_*^2/v.
\]
真正固定 patch 的方差下界与 susceptibility 上界给右端 \(O(N^{-1})\)。所以尺度统一的正 \(\pi_N\)-均值，或正 bounded-root quantile，足以付原模型常数级 Binder 幅度。

这不是已证明的正均值。单点 prediction 方差、方差保留比例、局部六邻正场及第四 cumulant 的非正性都没有给它。FS 的单桥或有界度星形证书至多 \(O(N^{-2})\) 也不能通过把互相连接后的旧块再当独立块来累加。卡中保留正部，不引入未新读 GHS primary；失败访问和仅摘要读取均有真实范围记录。

该卡是此前已冻结的探索与来源接入，不能升级为新的 peer 独审或新正幅度定理；其当前价值是明确今后要支付的原-law量。随后双根 source-hit 等新稿的法则匹配正在单独核查，没有回写到该冻结卡里。

## 7. 阅读、角色与并行保存

四份 SOC 原件共630 LF 已由 root 完整取回、核身份并逐字读入；两份历史 pin 卡共367 LF 同样全文读入。作者/审稿人的来源范围分别保存，不能合并为某一人的新全读：SOC 作者完整读 B13 八件1812 LF及 WS210 LF，GA仅选读；SOC 审稿人新完整读 PS/CB/WS/GA四主稿和四完整旧审1797 LF。pin 卡作者完整读七源1824 LF、BS仅 LF1–290/620。root 本批未把这些祖先全文或外部 primary 的阅读归给自己。

SOC 审稿人约03:57 UTC收到概要是会话时序估计；04:01:20 UTC首次实际获得完整冻结两件。作者实际两件终核为03:59:55 UTC，审稿四件终核为04:08:58 UTC。无构造反馈即不增加作者，但必须披露先前证明接触；本批审计保留原披露。

[精确来源账本](../../../../spin-operator-ceiling-intake/source-identities.json)、[四原件](../input/spin-operator-ceiling-intake/frozen-manuscripts.json)、[采用审计](../input/spin-operator-ceiling-source-audit.md)保存全部实际身份和阅读边界。canonical 只插两行导航，可整串逆回原件，数学显示块全部相等。

本批准备基点为真实 commit b984ce9182c4128a0ad3512f0053fa6624981b74、完整 tree c5b8788d1c91b21ac690159afb30b8f767902edd（8844 entries，truncated=false）。其并行 UG/DG、CP/KR/CO/CK、DH/THP/HC、RG/BS/RH、BP/DP 及所有其他 unit 均保留只读。提交前再取当前真实完整树，以其为唯一父树保留所有未声明叶；ENTRY/README/status 只做可逆纯插入。未来 CAS 和提交后全文核验不预写成已发生。

本批没有执行数学程序、数值积分、有限图枚举、收到的 checker/helper 或 AGENTS2。后续优先核原-law捕获、weak source/core 费用与正 pin 响应；原唯一全实尺度非高斯共形极限仍未解决。
