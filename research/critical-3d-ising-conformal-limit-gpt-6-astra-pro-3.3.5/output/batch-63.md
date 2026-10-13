# 第六十三批：原 Gram 似然的负质量补偿、正有限停止窗口与一般 p 矩

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。
本批采用 **MCS** 已完成独审和真实共同作者接收的七件成果。
原“三维临界 Ising 模型的非高斯共形全标度极限”仍为 **OPEN**。

## 1. 本批推进及原问题的位置

MCS 在原共同实际观察中保留似然幂次漂移的负质量项。
对每个确定实数 \(p\ge1\)，令 \(c_p=p(4p-1)\)；
以补偿后的 \(J_t-mt/(4p-1)\) 定义新的预算停止时间，得到条件停止 \(p\) 矩界。
正预算的补偿窗口不早于旧 \(J\) 预算窗口；旧窗口有限且预算严格正时，新窗口严格更晚。

更关键的是零预算时另行定义首次**正时间**回返
\[
\sigma_p^+=\inf\{t>0:J_t-mt/(4p-1)\ge0\}.
\]
在每个固定有限模型、每个原合法活跃配对条件下，
\[
0<\sigma_p^+<\infty\quad\text{a.s.},\qquad
\mathbb E[K_{t\wedge\sigma_p^+}^{\,p}\mid U]\le1
\quad\text{对所有有限 }t\ge0.
\]
这与把预算 \(b=0\) 代入允许 \(t=0\) 的普通首达定义不同，后者立即停止。
这里的 \(p\) 是预先固定的确定参数，\(\sigma_p^+\) 随 \(p\) 而变；
没有声称同一个停止时间同时满足所有不同 \(p\) 的界。

这给出非平凡的有限模型随机窗口，以及固定 \(p>1\) 时停止似然族的一致可积性。
它没有提供模型统一的确定正窗口、停止时间矩或原未停止加权退出尾。
原完整 moving Hessian、原正时间相对四阶预算及三维完整目标仍未闭合。

## 2. 原模型、实际七件及审查归属

保留有限无自环、零场、自由边界、有限非负 pair 耦合的原铁磁图，
全部原非负源 \(w\)、\(F=Gw\)、全部有限观测率 \(q\) 和原适配 \(q_iF_i\le w_i\)。
原 source-plus-vacuum 两条整数 current 保留正偶占据、完整根组件及重合物理端点。
原初始 \(\Pi_0\) 只含一次完整 Gram 权和完整 \(T_0\)，所有有序与对角项均保留；
两个组件使用同一原实际观察，初始配对记录 \(U\) 独立于原自旋和未来 raw Brownian。
活跃根是 \(q_k>0,F_k>0\) 的根；没有活跃根时原 raw Gram 量为零，
不构造除以 \(T_0=0\) 的归一化概率或活跃配对停止时间。

原全正 Gaussian 选择仍是
\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
\lambda_R=\sum_{x\in\mathbb Z^3}w_R(x)G_{\mathrm{crit}}(0,x),\qquad
q_x=w_R(x)/\lambda_R,\qquad R\ge1\text{ 为任意实数}.
\]
本批不换归一化、不重调有限域率，也不删掉原被观察的内部或 source-free 坐标。
一般模型的结论使用上述原适配；不为无关 source-free 观察块补入未声明的谱帽。

已接收七件共 **231766 B / 3000 LF**，CR/NUL 均为0且全部有末尾 LF。
七件已逐字节复制到本 unit 的 work，全部原件保持不变。
精确原件、真实接收门及发布路径见 [本批来源](../input/batch63-source.json)；
[发布采用核对](../work/review-batch-63.md)由真实共同作者完成，新增0张独立数学票。

| 文件 | Bytes | LF |
|---|---:|---:|
| [MCS 正文](../work/original-gram-mass-compensated-stopping.md) | 21739 | 462 |
| [原来源](../work/original-gram-mass-compensated-stopping-source.json) | 73949 | 805 |
| [作者冻结](../work/original-gram-mass-compensated-stopping-author-freeze.json) | 6675 | 143 |
| [完整非作者独审](../work/review-original-gram-mass-compensated-stopping.md) | 19266 | 396 |
| [独审证据](../work/review-original-gram-mass-compensated-stopping-evidence.json) | 87891 | 745 |
| [真实共同作者接收](../work/original-gram-mass-compensated-stopping-author-acceptance.md) | 6231 | 93 |
| [接收证据](../work/original-gram-mass-compensated-stopping-author-acceptance-evidence.json) | 16015 | 356 |

共同数学作者是 **/root** 与 **/root/resume_slp_reception**。
唯一新的完整非作者 MCS 审查由 **/root/resume_cdf_reception** 给出，数学及来源必修均0，
计 **1 张 MCS 独立数学票**。实际作者接收、此报告和发布采用核对均新增 **0 票**。
该审者是另一份 RSC2 的共同作者，这不构成其参与 MCS 形成；两件的身份不混同。
SLP、PT 及其他前驱审票均不转移。

审者已实际读完最终独审正文和 evidence，随后建立真实外部门：
7700 B / 195 LF，SHA256
aafbdad9d4cb78cd6ba5429a37788cc64d4a6bc4b38f2e6584719f936b4ac691。
root 再以共同数学作者身份实际阅读、接受，完成新接收正文和 evidence 的最终全文读回，
于 **2026-10-13 02:04:31.125012 UTC** 建立作者最终门：
6188 B / 173 LF，SHA256
eaaddff2e5a1e0b136a05b95f65bc0579576f4e67a239e6f8fbe91ade7dff858。
原 source/freeze/evidence 的 pending 仅表示各自保存时的历史状态；
本批确有后续外部门，不套用旧批次“未知旧交接”的说明，也不改冻结五件。

## 3. 接受的有限数学结论

令 \(K=R_C^2R_D^2\)、\(d_C=\mu-\widetilde\mu_{V\setminus C}\)、
\(Y=\|d_C\|^2+\|d_D\|^2\)、\(h=\langle d_C,d_D\rangle\)、
\(J_t=\int_0^tY_s\,ds\)、\(m=M_C+M_D\ge2q_k>0\)。
相同创新噪声上的精确相对幂次漂移是
\[
a_p=-pm+p(2p-1)Y+4p^2h
\le-pm+c_pY,\qquad c_p=p(4p-1).
\]
有限 \(q_\Sigma\) 的 Novikov 界只验证每个固定有限模型的有限区间鞅合法性，
不是模型类的一致费用；不假设 \(h\ge0\)，也不假设删除差矩阵半正定。

对初始可测有限预算 \(b(U)\ge0\)，设
\[
\sigma_{p,b}=\inf\{t\ge0:J_t-mt/(4p-1)\ge b(U)\}.
\]
补偿过程虽非单调，但连续首达及有界条件 optional sampling 给
\[
\mathbb E[K_{t\wedge\sigma_{p,b}}^{\,p}\mid U]\le e^{c_pb(U)}.
\]
与旧能量首达的窗口比较依赖保留的负质量项。普通 \(b=0\) 的 \(\sigma_{p,0}=0\)；
第一节的正时间规则是另行定义的 \(\sigma_p^+\)，不能混为同一规则。

零场及 score 连续性给 \(J_t=o(t)\) a.s.，活跃配对的 \(m>0\) 给严格负的初始斜率。
递减的确定延迟首达列在通常完备、右连续滤过中收敛为停时 \(\sigma_p^+\)，因而它严格为正。
固定有限全支撑信号字母表使原后验及每个补图后验沿同一实际输出分别识别其可用信号；
补图先验无需等于原先验的外部边缘。
于是 \(Y_t\to m\)、\(J_t/t\to m\)，补偿过程最终斜率严格为正，
证明 \(\sigma_p^+<\infty\) a.s.。这个有限性是每个固定模型的陈述。

固定 \(p>1\) 时，单位停止 \(p\) 矩给停止似然族跨这些有限模型、跨有限 \(t\) 一致可积。
每个固定模型中 \(K_{t\wedge\sigma_p^+}\to K_{\sigma_p^+}\) 几乎处处且在 \(L^1\) 中收敛，
并有 \(\mathbb E K_{\sigma_p^+}^p\le1\)。没有声称 \(L^p\) 收敛或可积停止时间。

PT 的既有预算按 \(c_p\) 精确缩放。
设 \(\eta_*=(\pi^4/12)^{1/3}\)、\(a_r(\eta)=3\eta^3/(4r^4)\)、
\(B_r(\eta)=1+2\sec^4(r)a_r(\eta)/(1-a_r(\eta))\)。
纯 trace 预算
\(b=b_0+(\eta\tau_C^{1/3}+\zeta\tau_D^{1/3})/c_p\)
在 \(b_0\ge0\)、\(0\le\eta,\zeta<\eta_*\)，
各 \(0<r,s<\pi/2\) 且 \(a_r(\eta),a_s(\zeta)<1\) 下支付
\(25e^{c_pb_0}B_r(\eta)B_s(\zeta)\)。
混合预算
\(b=b_0+u_C\sqrt{M_C}+u_D\sqrt{M_D}+v_C\tau_C^{1/3}+v_D\tau_D^{1/3}\)
在 \(b_0\ge0\) 及
\[
0\le u_C,u_D<\frac{\pi}{2\sqrt2c_p},\qquad
0\le v_C,v_D<\frac{\eta_*}{2c_p},\qquad
a_r(2c_pv_C),a_s(2c_pv_D)<1
\]
及各 \(0<r,s<\pi/2\) 下支付
\[
10e^{c_pb_0}\sec^2(\sqrt2c_pu_C)\sec^2(\sqrt2c_pu_D)
\sqrt{B_r(2c_pv_C)B_s(2c_pv_D)}.
\]
全部非负下界及严格上端点保留。它们是已接收 PT 的应用，不是本批新全阶组件定理，
也不证明正线性质量或 trace 指数矩。

## 4. 必须保留的原未停止缺口

确定时刻的原共同密度仍为
\[
p_tK_t=e^{-tm}(p^0_{C,t})^2(p^0_{D,t})^2/p_t^3.
\]
配对依赖的停止端点不自动具有 \(p_\sigma\) 密度，
停止平均不自动成为同一输出处的组件均值平方。
Hölder 支付的是
\(\mathbb E[K_{t\wedge\sigma}\mathbf1_{\{\sigma\le t\}}]\)，
而原确定时间的
\[
\mathbb E[K_t\mathbf1_{\{\sigma\le t\}}]
\]
仍未支付。小的未加权退出概率不能替代这个原权重。

moving \(H/g\)、完整四阶张量、MC9/AC23、统一正时间相对四阶费用及
无限体积/原观测/current/mesh 极限交换仍 OPEN。
有限随机窗口不改变原题要求的固定纯幂规范、全体实 Schwartz 联合矩、
全实 mesh 唯一非高斯分布极限、OS/RP/clustering、分离点光滑性及完整特殊共形协变。

## 5. 真实前批回执、基线与发布范围

[第62批实际回执](../input/batch62-publication-receipt.json)记录提交
65c6f4b487d8ce703c6769507f4d3dcadda83d1b，14件545672 B于
2026-10-13 02:46:43 UTC完成固定提交raw精确回读。
本批不可变基线使用该提交，own树为
307945ae9b39aad34f721fe8ed9958a7ec70072f。
前批回执14件已与本地原件和该基线树逐项比对；这里没有冒称本作者另做一次远端读取。

本批七件原样副本、前批回执、报告/来源/0票采用核对及三份导航，
总计 **14路径 = 11新文件 + 3导航替换**。
own从1038 blobs/19目录/1057项变为1049 blobs/19目录/1068项；
1035个旧非导航blob的mode/type/SHA原样继承，恢复的旧checkpoint及其审查记录亦保留。
其他13个unit、根与共享项不进入本批修改范围。
冻结七件Markdown的6个相对链接均在同一work目录中解析，无需改写旧文本。

实际更新前仍由root刷新最新main，只有本unit起始树仍等于上述基线时，
才以最新父提交作预期值进行非force更新，继承其余并发改变。
本报告不预记第63批CAS或raw成功；实际完成后另立真实回执。
原三维非高斯共形全标度极限仍OPEN。
