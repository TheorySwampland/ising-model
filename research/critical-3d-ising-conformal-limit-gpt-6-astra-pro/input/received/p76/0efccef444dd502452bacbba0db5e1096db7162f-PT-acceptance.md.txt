# PT：主要共同作者对完整非作者独审的实际接收

Ising 3.3.5，2026-10-12 UTC。接收人：/root/review_current_occupation（RCO，PT 写作作者与实质共同作者）。另一实质共同作者为 /root。

**作者接收 PASS；必修数学项 0，必修来源项 0，所声明有限模型范围内阻塞 0。** 我已实际全文读取 CO /root/advance_current_occupation 的 [新完整非作者审稿](review-original-gram-mass-trace-moments.md) 与 [审阅证据](review-original-gram-mass-trace-moments-evidence.json)，并反向完整复读冻结 [PT 正文](original-gram-mass-trace-moments.md)、[source](original-gram-mass-trace-moments-source.json) 和 [author-freeze](original-gram-mass-trace-moments-author-freeze.json)。下文记录我本人实际完成的接收；它不代替另一作者的阅读。

PT 现有完整非作者独审为 **CO 的 1 票**。root 与 RCO 均在作者侧，各为 0 票；本次作者接收、证据及作者自读均新增数学票 **0**。冻结三件原有的零票／待独审历史文字保持原字节，由新接收记录表达后续状态。本文的 [接收证据](original-gram-mass-trace-moments-author-acceptance-evidence.json) 绑定实际对象、阅读范围和保护身份。

## 1. 五件实际接收对象与全文阅读

| 对象 | B / LF | SHA-256 | Git blob SHA1 |
|---|---:|---|---|
| PT main | 24494 / 587 | ff21b5758297efe3f7f1d985d7d0da95ebffc4d39735fbc300f69ea2550156b7 | 6b9f4486d0e2a17ffb6bf0d67561368698dff9c0 |
| PT source | 46737 / 694 | 67903032f6dfe5f8300836e44dc9dbf9f57ec97373cac5603ec41c26063b3a24 | 5d483985107d3fe3bbb4f6fbbf9f00b6d23b6478 |
| PT freeze | 8802 / 137 | ed96e00a511858af78d90a94789aa9aee5e530d8df7c0649560c4ffc10e21a9d | dd26bbd06af2ee0c91876428078c0a55f26f6135 |
| CO complete review | 23387 / 484 | fe9b6c0f84944cf34164a26d8851b9a55bc4698e6458b8034fa6df5860afb21c | b4ab8e5331863d41695563619c9d7b2862334f5d |
| CO review evidence | 51146 / 744 | 33abd5d8b5b0cb0e4981cb393b4960152065ed8aa6d57fe84da42260dff88a91 | 9bb7d3518ed8c5bf1d30a7c465e1f50770552a40 |

本接收轮实际全文回显并阅读：CO review 1–175、176–345、346–484 LF；CO evidence 1–200、201–390、391–555、556–655、656–744 LF；PT main 1–210、211–420、421–587 LF；PT source 1–240、241–480、481–560、561–694 LF；PT freeze 1–137 LF。五件共 **2646 个不同 LF**，全部完整、无截断，包括两个较长 JSON 的全部身份记录。

我实际核对了原 source 的贡献表与 CO 的独立性声明。CO 没有参与 PT 新构造、证明、修正或冻结前核查；其既往 PG／OM 作者和 AM59 合并采用审者身份属于如实披露的旧前提角色，不是 PT 新证明的作者贡献。其新审稿手工重建了本包所需接口，没有以旧 PASS 代替论证。

本轮没有把 CO 的旧来源全文阅读归到我名下。PG／RP／HM／DC／AM59 等正文使用 PT 形成时我已完成、且本次身份核对仍相同的真实阅读，范围按冻结 source 保留；本接收轮没有再宣称这些旧正文均新读一遍。读完 source／evidence 中的保护记录不等于读过保护集合内每份正文。

## 2. 原模型、完整 current 和既有微分费用的接收

接收审稿 §3–§4 的原接口处置。有限零场 free pair 铁磁模型、完整有限非负 source \(X=\sum_xw_x\sigma_x\)、原 rates \(q\ge0\)、\(F=Gw\) 及 \(qF\le w\) 均保留。活跃块 \(I_*=\{q>0,F>0\}\) 上由 \(Af\le f\) 得真实谱帽；独立 source-free 块没有被强加未经证明的全图谱帽。

原两整数 current 的 source-plus-vacuum union、任意整数及正偶占据、完整 source 混合、重复端点的物理根都在。\(x=k\) 只抵消 parity；零相关渠道仍以零未归一化权保留。\(q_k=0,F_k>0\) 的裸 Q 不被删除，但不贡献活跃 Gram 根。无活跃根时不形成 \(T_0^{-1}\) 或归一化 \(\Pi_0\)。

\(B_C=A-\widetilde A_{\Lambda\setminus C}\) 对称、逐项非负，对角线给 \(M_C=\sum_{i\in C}q_i\)，而 \(\tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2\) 只用对称性。全程不使用 B 半正定。

我反核 CO 对 RP8 的直接微分：同一 \(K(h)=\operatorname{Cov}_h(X,\sigma_k)\) 与同一 \(R_C^2\) 的单坐标二阶算子给完全相同的根归一化。因此
\[
f_kE_{Q_k}[H_CL_C]=(\mathcal Cr)_k,\qquad
H_C=R_C^2,\quad L_C=M_C-\|d_C\|^2
\]
中的 f、Q、q、w 始终固定。加权 \((\mathcal Cr)_k=\sqrt{q_k}S_k\) 没有额外 Fk 或逆 rate。

接受 CO 对 AM59／PG 的来源衔接：AM59 的有限内部归纳先证同阶耦合单调性，再得到删除符号；存活 pins 降低删除边积分，删除 pin 零延拓，重复 pins 仍按自旋恒等式处理。PG 既有四外叶网络的合法 split 保持连通，source 臂为 \((D_qG)^sw\le w\)，另三臂以 A 收缩；唯一 U4 核保留 \(K_2=2\) 与 \(\prod K/2\)。完整偶分配给同一个
\[
\|\Gamma_n\|_{\rm HS}\le(d_n/2)\|P\|_{\rm HS}.
\]
这不是任意六阶 matching、外部 CJN 原步骤修补或新的 PG 独审票。

## 3. 两路带标签抽取与不重计的实际接收

审稿 §4.4–§5 与我本轮重读 PT12–PT16 完全一致。H 的每个偶块与 L 的每个非零偶阶奇—奇分配在总 \(2n\) 阶都有共同符号；\(L_{ab}(0)=-2(B_C^2)_{ab}\)，故 \(-\Delta L_C(0)=2\tau_C\)。这是零场带标签导数的符号，不是任意非零场 curvature。

固定 \(N=n-1\) 个原对角组和外 observed 二块 \(\{i,j\}\)。每个 single 给 \(2M\)；一对不同形式组的两个 cross matching 各给 \(4\tau\)，合为 \(8\tau\)；observed 二块给 \(2B_{ij}\)。

第一路 L 不受导数，选择 \(p-1\) 个 singles 和 m 个无序组对，计数 \(N!/[(p-1)!2^m m!]\)，连同 \(L(0)=M\) 给
\[
\frac{2^n(n-1)!}{(p-1)!m!}M^p\tau^mB_{ij}\qquad(p\ge1).
\]
第二路选一个完整原对角组给 L，恰 N 种，费用 \(2\tau\)；其余 p 个 singles 和 \(m-1\) 个组对给
\[
\frac{2^n(n-1)!}{p!(m-1)!}M^p\tau^mB_{ij}\qquad(m\ge1).
\]
L 的 occurrence 子集先区分两路并唯一确定第二路所选原组，H 的 partition 再唯一确定 singles、组对和 crossing；没有额外 \(\binom{2n}{2}\)。固定 n 的不同 p,m 项族同样不交，所以能够同时保留。所有物理标签相合时，形式 occurrence 仍分别计数。

因此合并系数
\[
K_{p,m}=\frac{2^n(n-1)!(p+m)}{p!m!},\qquad n=p+2m\ge1
\]
及同时 \(2^nW_n(M,\tau)B_{ij}\) 的抽取都可接收。零阶 \(p=m=0\) 独立处理，不向该分母或 \(\Gamma_n\) 公式外推。

## 4. 原 Gram、低阶系数与优先权

对完整三指标张量 \(c_{p,m}=2fE_Q[M^p\tau^mB]\)，逐项
\[
0\le(K_{p,m}/2)c_{p,m}\le\Gamma_n
\]
与原 PG 范数费用给 \(F_{p,m}=d_n/K_{p,m}\)。\(c_{0,0}=P,F_{0,0}=1\) 恰为零阶。接收审稿保留的全部根求和：
\[
E_{\Pi_0}[M_C^p\tau_C^mM_D^u\tau_D^v]
=\frac{\langle c_{p,m},c_{u,v}\rangle_{\rm HS}}{T_0}
\le F_{p,m}F_{u,v}.
\]
原 g 恰出现一次，两个 Q 均值在平方之前；Cauchy–Schwarz 最后才作用于全根张量。未使用 \(\Pi_0\) 下独立性、逐固定根的条件定理或 component Jensen。

我反核 \(F_{0,1}=14,F_{1,1}=47,F_{2,1}=4016/9,F_{0,2}=2008/3\)，以及 \(M\tau\) 两路各16、\(\tau^2\) 第二路96 的系数。对应同时多项式
\[
M,\quad M^2+\tau,\quad M^3+4M\tau,\quad M^4+9M^2\tau+6\tau^2
\]
费用分别为 \(2,14,188,4016\)。这些常数未声称 sharp。

接收 CO 的准确优先权处置：DC5 已含 \(M^2+\tau+3MK_2+4K_3\) 的费用14，DC6–7 已有一阶 trace 和总质量平方加双侧 trace 的费用36；GM／HM 的低阶 mass、PG 的四叶网络及纯 mass 全矩／平方根指数均为旧结果。PT 新贡献是一般混合迹幂抽取、同时保留、原 Gram 全混合联合矩与明确迹／HS 及质量／迹指数域。旧票没有转入。

## 5. 指数域、source 缩写与 UI 的接收

审稿 §7 的精确系数链可接收。对 \(m\ge1\)，
\[
F_{0,m}=\frac{2(m!)d_{2m}}{4^m(2m)!},\qquad
\frac{(4m)!\,m!}{(2m)!(3m)!}
=\prod_{j=1}^m\frac{3m+j}{m+j}\le3^m .
\]
正系数 \(\sec^4\) 级数给 PT22 的明确 \((3m)!\) majorant；m=0 用 F00=1。纯 scalar \(S_3\) 恒等式和 \(e^x\le5S_3(x)\) 给单侧5、双侧25；双级数使用联合矩，不假设组件独立。

标量定义的必要条件为
\[
\eta\ge0,\quad 0<r<\pi/2,\quad
a_r(\eta)=\frac{3\eta^3}{4r^4}<1.
\]
由此得到严格范围 \(0\le\eta<\eta_*=(\pi^4/12)^{1/3}\)，包括 η=0 的单独合法选 r 情形；没有端点或优化半径的采用。HS 阈值指数为 \(2/3\)。

**接收并保留 CO 的非阻塞范围说明：source 的四参数缩写必须按 PT27 和 freeze 中明确的四个非负下界使用：**
\[
0\le\alpha,\beta<\frac{\pi}{2\sqrt2},\qquad
0\le\eta,\zeta<\frac{\eta_*}{2},
\]
并实际选择 r,s 使 \(a_r(2\eta),a_s(2\zeta)<1\)。本接收不扩展成新的负参数定理，也不改冻结 source。原质量平方因子费用4、迹平方因子费用25，Cauchy–Schwarz 后的精确费用仍为
\[
10\sec^2(\sqrt2\alpha)\sec^2(\sqrt2\beta)
       \sqrt{B_r(2\eta)B_s(2\zeta)} .
\]

PT28 对 \(Z=M_C+\tau_C+M_D+\tau_D\) 的高整数矩足以支付全部固定非负混合实幂 UI。审者补全的说明正确：总次数 R>0 的乘积 Y 满足 \(Y\le Z^R\) 且 \(\{Y>L\}\subset\{Z>L^{1/R}\}\)，严格高阶 N>R 给收敛尾；R=0 恒为1。这是原正文结论的明确核验，不添加 observation-time Taylor 半径或无限组件 law。

## 6. 保留的 OPEN 与本次接收边界

PT 只控制原初始辅助 \(\Pi_0\)。正参数线性 \(e^{cM}\) 或 \(e^{c\tau}\)、正时间共同 \(p_t^{-3}\)、inverse Gram 与有符号 moving Hessian／score、一般同步钟和完整观察的 relative posterior budget、无限非局部组件 law 及原三维临界非高斯共形全标度极限仍为 OPEN。

冻结后作者侧关于实际过滤和停时的讨论不属于 PT 三件的前提、结论或 CO 本次审票；本接收没有加入该后续应用。初始 \(\tau\) 不自动控制正时间 HS 删除差，退出后带似然权的贡献以及原有符号 \(H/g\) 都没有在这里支付。SAT 继续是单独结果，未变成 PT 前提或同步钟推论。

## 7. 身份保护、方法与最终处理

2026-10-12 20:17:13 UTC 的写前门已核对 **66 件**不同保护对象：原 PT source 的61件旧输入、PT 三件与 CO 新审稿／证据两件。原 source 76 个完整身份描述、freeze 2 个和交接 PT 三件合为81个原描述；CO evidence 的77个带路径完整身份描述另核一致。PG 的45个旧输入及3个直接绑定合为48项，全部一致。RP／HM／DC／problem 四份缓存相对 canonical 恰多一个终末 LF 的关系只在内存验证，未改缓存。

61件旧清单 digest 仍为 75ae3689d0727e1e0c3d66bed3b20875bcf87857c509c09d674cdcfd4c7a286e；PG45 digest 仍为 0a771e819fc88fa9b2f27a50b3c7e5f4066655633a6f21ef1c7d6374f434559b。身份保护不冒充对全部旧正文的再次阅读。

本轮只用手工微分、形式计数、有限张量求和和 scalar 级数核对；没有数学程序、枚举、模拟、符号软件或旧测试。Python 仅经 uv run 作 JSON、B/LF/SHA/Git 和链接管理，不写 Git、远端、其他 unit、旧五件或其他冻结件；不读 AGENTS2。

本次仅新增此接收正文和相邻接收证据。正文保存后实际全文读回，由证据绑定其身份；证据再实际全文读回，最后重核上述保护、绑定、两件身份及新文件边界，并在交接中报告非循环最终身份。接收态为 PASS，必须修订0；**唯一完整非作者 PT 票为 CO 的1票，本次作者接收为0新票。**

