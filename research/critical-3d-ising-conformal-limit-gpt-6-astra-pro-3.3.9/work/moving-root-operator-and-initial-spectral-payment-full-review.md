# MOP-author-v1：完整非作者、非盲数学审票

Ising **3.3.9**，2026-10-13 UTC。唯一数学作者：**/root/repeated_sector_bounds**。冻结后指定的唯一完整审者：**/root/overlap_subdivision_review**；指定者：**/root（Lacia）**。

**最终数学判定：PASS。** 本票覆盖 **MOP1–22、全部未编号证明、端点约定、完整 author-freeze 与 author-final-guard、来源与形成范围**。数学必改 **0**，阻断 **0**，候选修补 **0**。仅此 **1 张完整新票**，祖先新增 **0 票**。结论是完整 moving-root 的统一算子界及原完整归一化下一个确定初始谱部分的支付；小初始谱部分、一般实际第一质量、完整 signed 累计量和原正第四振幅仍未支付。

## 1. 精确冻结对象、时序和角色

所有相对路径均以 `/workspace/scratch/8adc72944d9b/` 为根。下列三件均为 0 CR、0 NUL、有 final LF：

| 对象 | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| moving-root-operator-and-initial-spectral-payment.md | 15326 / 352 | 15c31151adfe30d2cf2c02bd9ce71b8edd8f6c270808206073573950bf2f0752 | bbac2095d544449e39975b1ee4d5fc269121946c |
| moving-root-operator-and-initial-spectral-payment-author-freeze.json | 19580 / 382 | e77af81c0742def40a8fd2711ddef4246e46753b084228fe766d867d624d8928 | f61c2ca3facf31e96a5c9726a210450a5604b057 |
| moving-root-operator-and-initial-spectral-payment-author-final-guard.json | 1800 / 60 | 50db5a58dc3888ff08708d79f1c7ec5c51e41bc40597ff0e727d42f3be89322e | b7c0936526af551594f406f588ee8ce2a0a79800 |

作者终检记录的实际时刻为 **02:50:24.943763 UTC**。parent 在该冻结交付之后才指定本人；此前本人没有收到 MOP 形成公式、主稿或修补请求，没有参与其推导，也没有预先接受审者角色。接任务时先把自己的无关 native 形成工作保存为独立 forming checkpoint 并暂停；它尚未作最终自读或冻结，不是 MOP 前提，也不向作者交换其公式。

本人先实际核三件七身份（工具返回 `20500a`），再完整读主稿 **1–190、191–352**（`1b49d7`、`3602c3`），整份 freeze **382 LF**（`71402b`）和 author-final-guard **60 LF**（`4a224b`），均完整返回。作者的 0 票／未指定文字保留其形成时历史；本后续审票不改写这些旧句。

本人是旧 CCS、RSM、GCL、TPL 等独立链的完整审者，同时是另一些 native 稿的作者；与本作者有既存交叉审查关系。此票因此非盲，且不宣称与整个祖先链无关系；但本人确是 **MOP 非作者且无形成贡献者**。本次没有拆票、外包部分新证明、预签作者接收、root 采用或发布。

## 2. MOP1–6：完整原实验、root square 和共同密度

有限自由零场 pair-Ising、有限非负耦合、非负完整源 $X$、固定原率及 $q_iF_i\le w_i$ 全部保持。谱帽是整个 observed 空间上的 $0<\rho=\|A\|_{\rm op}\le1$；不能从某个无源分块的空适配式推出该帽，因此正文把它作为完整空间条件是必要且正确的。源可在零率顶点上非零；求和并未删除这些物理源项。没有活跃根时只留 raw-zero，不构造归一化律或 $T_0^{-1}$。

MOP2 与直接读 RP1–3 的完整 factorial sourced-plus-vacuum 根分量一致。所有正偶数占据、重复物理源及 singleton 保留，有限 $2^{-|U|}$ 自旋 partition 的规格没有丢因子。这里只有有限个分量集合；无界整数 counts 已由原权重求和，并未以 odd-only 或新的支持律替代。

由原 covariance identity $r_k=\operatorname{Cov}_h(X,s_k)=f_kE_QR_C^2$，直接两次求导得到

\[
\nabla R_C^2=-2R_C^2d_C,\qquad
\nabla^2R_C^2=-2R_C^2(\mathsf C-\mathsf K_C-2d_Cd_C^{\mathsf T}).
\]

因此 $T_k=-\nabla^2r_k=2f_kE_QR_C^2H_C$，包括所有重复导数标签。零场 $d_C=0$、$R_C=1$，故 $T_k(0)=2f_kB_k^0$。这独立核准 MOP3–4 的符号、二倍因子和完整初始能量。初值矩阵 $B_C$ entrywise 非负，未假定其 PSD。

每个受支持分量都含活跃根，故 $B_C(k,k)=q_k$，其余 entrywise products 非负，推出 $g_k(C,D)\ge q_k^2>0$。于是 $T_0>0$，且

\[
\sum_k\beta_kE_{Q_k\otimes Q_k}g_k
=\sum_k\beta_k\|B_k^0\|_{\rm HS}^2=1.
\]

MOP5 确为原一次 Gram 概率。并没有断言 $\sum_k\beta_k=1$，后续也不需要这一错误性质。

实际 $O_t=ts+B_t^{\rm raw}$ 使用同一原始自旋及一个 Brownian 记录。其密度因 $\|s\|^2=\sum_Iq_i$ 不依赖自旋而恰为 MOP6。删除图在被删坐标放零信号，其密度仍是相同 z 坐标与 Gaussian reference。由 $p_{C,t}^0/p_t=e^{tq(C)/2}R_C$ 得到显示的 $e^{-t(q(C)+q(D))}(p_C^0)^2(p_D^0)^2p_t^{-3}$。改变到 z 坐标不丢 Jacobian：四个分子密度与三个分母密度合计仍是一个密度。零时刻只用实际零点质量。**MOP1–6 全部通过。**

## 3. MOP7–9：原根上界及 CCS 非中心化 score 输入

严格正的有限 $a_k=E_QR_C^2$ 只归一化原分量和；$\pi_{k,z}$ 不是新的外层实验。原非负源和 DSS 有限实场 covariance 上界给 $a_k\le1$。此外 DSS、有限 ferromagnetic association 和零场 induced-domain comparison 给 

\[
0\le (\mathsf C)_{ij},(\mathsf K_C)_{ij}\le A_{ij},\qquad
0\preceq\mathsf C,\mathsf K_C\preceq\rho I.
\]

后一个结论由绝对值二次型 $v^{\mathsf T}\mathsf Cv\le |v|^{\mathsf T}A|v|\le\rho\|v\|^2$ 等推出，既不是 $\mathsf C\preceq A$，也不是 mixed-field 删除差 PSD。DSS primary 的实际读取范围在 §9；本票没有重证其完整定理。

现手工重建所用旧 CCS4–5。由 $\nabla^2\log R_C^2\succeq-2\rho I$，完整线段积分给

\[
R_C(z+u)^2\ge R_C(z)^2e^{-2u\cdot d_C(z)-\rho\|u\|^2}.
\]

先按原 Q 求和，再用 $a_k(z+u)\le1$、除以正 $a_k(z)$、置 $u=-v/2$，得 MOP8。对固定单位方向 $e$，一维 Gaussian completion 与 Tonelli 给

\[
E_\pi e^{\eta(e\cdot d_C)^2}
\le e^{Y_k}(1-\rho\eta)^{-1/2},\qquad0\le\eta<1/\rho.
\]

在 $\eta=1/(2\rho)$ 用 Jensen 得 $E_\pi(e\cdot d_C)^2\le2\rho Y_k+\rho\log2$。这对每一方向都成立，正是完整非中心化矩阵 MOP9；没有维数网格，也未把条件协方差的上界误用成非中心化矩。旧 CCS 已明确证明后者。辅助一维 Gaussian 只是积分恒等式。这里没有调用 CCS7 的 LSI 或其 $t\rho<1$ 域。**MOP7–9 通过；归属仍为 RP/RNI/CCS。**

## 4. MOP10–13：新完整 moving-root 算子界

保持全部 RP mark 后，$\mathsf M_k=a_k\mathsf J_k$，且

\[
\mathsf J_k=\mathsf C-E_\pi\mathsf K_C-2E_\pi d_Cd_C^{\mathsf T}.
\]

上界可舍去后两项 PSD 矩阵，故 $\mathsf J_k\preceq\rho I$。下界保留全部负号，分别用两个合法帽，得到

\[
\mathsf J_k\succeq-\rho[1+2\log2+4Y_k]I.
\]

令 $c_0=1+2\log2<4$。对所有 $Y\ge0$，

\[
e^{-Y}(c_0+4Y)\le4e^{-Y}(1+Y)\le4.
\]

因此 $-4\rho I\preceq\mathsf M_k\preceq\rho I$，对称矩阵的算子范数至多 $4\rho$，而 $f_k>0$ 给 $\|T_k\|_{\rm op}\le8\rho f_k$。所有符号和常数正确。关键是对根和归一化之后乘回真实 $a_k$；没有把个别组件的 $H_C$ 误当有该帽，也没有取一条 posterior 组件替代整个和。

此证明逐输出成立，既不消耗逆 $a_k$ 矩，也不消耗正时间质量或 $\sum q_i$ 帽，所以“不限制正时间”是实质有效的范围。正文没有声称常数最优。

零场全局最大 $a_k(0)=1$ 给 $\nabla^2a_k(0)=-2B_k^0\preceq0$，独立核准已归 RNI24 的 $B_k^0\succeq0$。另一方面 $B_k^0=A-E_Q\mathsf K_C(0)\preceq A\preceq\rho I$，且 $\mathsf M_k(0)=B_k^0$。这里平均后 PSD 与个别 $B_C$ PSD 明确区分。**MOP10–13 全部通过。**

## 5. MOP14–16：原完整归一化的 signed 收缩支付

对每根的任意有限矩阵，标准 operator–HS 不等式给

\[
\|\mathsf M_kB_k^0\|_{\rm HS}^2
\le\|\mathsf M_k\|_{\rm op}^2\|B_k^0\|_{\rm HS}^2
\le16\rho^2\|B_k^0\|_{\rm HS}^2.
\]

用 **原** $\sum\beta_k\|B_k^0\|^2=1$ 即得 MOP15；没有出现 $\sum\beta_k$ 或维数。点态界直接允许原 $P_t$ 期望和任意有限区间积分。零时刻 $\|(B_k^0)^2\|^2\le\rho^2\|B_k^0\|^2$，故更强的初值 $\rho^2$ 也正确。

把平方恢复为两个独立原 Q 和后，精确是

\[
\sum_k\beta_kE_{Q_k\otimes Q_k}
R_C^2R_D^2\langle H_CB_k^0,H_DB_k^0\rangle.
\]

代入 $d\Pi_0=\beta_kg_k\,dQ_kdQ_k$ 就是 MOP16，没有多一次 $g$、漏掉其倒数或改换 $T_0$。核可有符号；非负性来自完整平方，不来自每记录。实际密度仍为 MOP6。有限 spin/component 和、固定正 partition 与 Gaussian mixture 保证各显示项可积；计入整数 conditional counts 不另增分量族。**MOP14–16 通过。**

## 6. MOP17–20：初始谱投影、非交换及未付余项

$B_k^0$ 是固定有限模型的 PSD 矩阵。定义 $P=\mathbf1_{[\epsilon,\infty)}(B_k^0)$、$J=(B_k^0)^{-1}P$ 意味着只在该谱子空间上取逆；其余包括零特征值方向为零。因此 $P=B_k^0J$、$\|J\|\le\epsilon^{-1}$。对 $\epsilon>\rho$ 投影全零；端点 $\epsilon=\rho$ 也按闭谱区间合法处理。

不用假设 $T_kP=PT_k$：只需 $T_kP=(T_kB_k^0)J$，便有 MOP19 的 $\epsilon^{-2}$ 成本和任意有限时间积分。原 $T_0$ 不随投影重算；投影初值只是 $\sum\beta_k\|B_k^0P\|^2\le1$。

令 $Q=I-P$。HS 交叉项为 $\operatorname{tr}(P T_k^{\mathsf T}T_kQ)=\operatorname{tr}(QP T_k^{\mathsf T}T_k)=0$，所以 MOP20 完全精确。这证明它是原 tensor 的真正非负部分，而不是另一随机事件或另一个采样 law。

同时，正文准确留下 $T_k(I-P)$ 的原完整均值。零或很小的初始特征值不能靠这一谱逆控制；没有证明固定 $\epsilon$ 保留非消失比例，也没有让 $\epsilon\downarrow0$ 免付费用。点态算子帽不能替代任意多方向的 HS trace。**MOP17–20 通过。**

## 7. MOP21：TCI 完整四项、物理端点和 onsite

本式明确额外采用 TCI 的 $q_i>0$ 全图域，因而 $t_a=w_a/\sqrt{q_a}$ 合法；它没有回头缩小前面允许零率的结论。由直接读 TCI26–29，$\omega_{ak}=w_aG_{ak}/F_k$、$Q_k=\sum_a\omega_{ak}Q_{ak}$。$G_{ak}=0$ 的零权通道不求倒数；$a=k$ 仍保留物理双真空根。

在原支持上 $Z_{akC}=\mathbf1_{a\ne k}4\upsilon_{ak}H_{ak}/(G_{ak}R_C^2)$、$Y_{akC}=H_C-Z_{akC}$。核准系数：$t_a\Lambda_{ak}=8f_k\omega_{ak}\upsilon_{ak}/G_{ak}$，故这两个 mark 的原 $2f_kE_{\omega Q}R_C^2$ 平均就是 TCI 的两个真实矩阵部分。MOP 不需单独估计这些倒数。

对每根同一固定矩阵 $L_k=B_k^0$ 或 $P_{k,\epsilon}$，把 $H_C=Z_C+Y_C$ 代入 §5 的有限双和，正好得到 MOP21 的 **ZZ、ZY、YZ、YY 全四项**。所有项仍乘共同 $S_{CD}/g$，端点扩展边缘还是原 $\Pi_0$。没有把四项各自视为非负，或由总和界推出它们的绝对值界。

Onsite $Z=0$、$Y=H$，所以保留整个 onsite；原导数有序与重合标签也全在矩阵范数里。这仅是有固定矩阵插入的四项和支付，不是无插入的完整 TCI29 已支付。**MOP21 通过。**

## 8. MOP22、有限积分和原题界限

GM5 的原无限临界 covariance 与离散 Gaussian Fourier positivity 给 $(G_{\rm crit}*w_R)(x)\le\lambda_R$。这是无限平移不变核的确定性事实；有限图并未被假设平移不变。Gaussian summability 及 $0\le G\le1$ 给有限正 $\lambda_R$。零场 free-domain comparison 因而给 $F_x^V\le\lambda_R$，同一原 $q_x=w_R(x)/\lambda_R$ 满足适配。

对严格正 Schur 向量 $u_x=\sqrt{w_R(x)}$，逐项计算

\[
(A^Vu)_x=\frac{\sqrt{w_R(x)}}{\lambda_R}
\sum_{y\in V}G^V(x,y)w_R(y)\le u_x.
\]

对称非负矩阵的 weighted Schur 界给完整 $\rho\le1$。所以任意有限 free induced cubic graph、所有实 $R\ge1$、所有有限 $T$ 下确有显示的 $16T$ 与 $16T/\epsilon^2$ 上界。没有换为有限盒自己的 $\lambda$，也没有在该有限图内截掉小正源。

这些是有限模型一致常数；本稿不构造无限 $\Pi_0$ 或无限 observation，也不证明谱投影的体積／尺度收敛。MOP 的 $\mathsf M_k$ 是真实 moving Hessian 平均，旧 MC 的 $U_k=E_QR_C^2B_C$ 则保持初始 mark；二者不能互相替代来关闭 MC9、RNI21 或 RSM 的 signed 累计条件。一般正时间 $M_1$ 没有从本稿获界。

原 normalized 正第四幅度、NE7 和完整临界三维 conformal-limit 目标均仍 OPEN；固定 Gaussian 只是原 route 的一个 probe，不能替换全部实 Schwartz、固定纯幂、全实网格、非 Gaussian、OS／cluster 和完整有限像 Möbius／SCT 合同。**MOP22 及全部未编号极限／范围段落通过。**

## 9. 本人实际来源读深、归属和限界

下表均是 **本次本人** 阅读，不继承作者 freeze 所报全读。完整 MOP 三件见 §1。作者 input-baseline 是行政解析／身份核对，未称其所有输入语义全文。所有局部来源的精确七身份另绑定在 delivery；这里给可识别的 Git blob 和实际范围。

| 来源 | 本次本人实际范围 | Git blob / 用途 |
|---|---|---|
| CCS main | 全部 167 LF；`5d80bf` | 0b1750136ea4bbabbe5b8f0e58846d481158d70e；原 conditional 非中心化 score 算子界及其未付 trace |
| CCS actual author acceptance | 全部 82 LF；`400bd5` 完整返回部分 | 3e15bbfdb445df52bc54aa515d12ad7e10783f64；旧真实接收及交叉角色；0 新票 |
| RP main | 1–170 / 266 LF；`43e05b` | 016dbf0d0bddadbda6910aa0f24852657732f497；完整原律、moving identity、T0、一次 g、共同密度 |
| RNI main | 30–120、285–375 / 401 LF；`be0983` | f7bd97afd6de89691fccdbd9423349349b25c9e7；全实根帽、RNI21–24、初始 PSD；未称新全读反例余段 |
| TCI main | 1–90、365–631 / 631 LF；`b88996`、`4edc5a` 的完整指定短段 | 0582c86c02879b2348d112d6e9b3b9e0fe10782e；原设定、全正 q、真实端点／四项／Gaussian 应用；未重审 TCI 中间曲率费 |
| TCI full review | 1–30、275–342 / 415 LF；`73c185`、`400bd5` | 5f99c4b600ea92319a7bc7637eb96911271e9063；真实审者及 operative 接口；不是本人新全文祖先审票 |
| Gaussian-root GM main | 1–110 / 201 LF；`6f056c` | 6f15078051f2ec33aea6da8f1c5ada7d7790233f；只用 GM5 确定性卷积，不采用 IIC 过限为 MOP 前提 |
| AC-v2 main | 265–299 / 431 LF；`6f056c` | 2f6aa32af5e703565a1f52d4289a52457f8b2341；AC17–18 的先求完整和再用 PSD，非本新 moving-root 界 |
| MC main | 180–240、292–340 / 408 LF；`6f056c`、`73c185` | e821fff6a3d7b041b8aca91b6af6fc36631125f3；旧固定 mark curl／MC8–9 与新对象区分 |
| RSM main | 230–275 / 311 LF；完整补读 `73c185` | 1a0b41d865925f753af3441fa7a9a51eb1f84cb4；仍未支付的 actual M1 和 signed 范围 |

另有一次包含公式关键词的 rg 导航返回过长而截断，只记导航，不补成全读；一次并行含 web 的总输出也截断，RSM 必要段已单独补读。TCI main 的 365–390 短段在该次 rg 之前完整返回；TCI review 275–342 与 CCS acceptance 82 在其各自完整返回里均读到尾行。本表不用被截去的搜索命中充数。

我直接重开 [DSS 官方 arXiv v3](https://arxiv.org/html/2107.09243v3)，经受控输出亲读 **48–84、260–277**；对应 finite setup、Theorem 1.1、Corollary 1.3、signed-scaling 警示及 263–267 的有限差商推论证明。工具 refs 为 `turn261view0`、`turn261view1`。我未重新读其完整归纳证明或全文；这里只采用有限 ferromagnetic 任意实场的 entrywise covariance 上界，不推 current-support FKG、PSD 删除序或沿有符号场缩放的单调性。无需归档外部论文宽响应副本。

CCS 的旧完整审票／delivery、RNI review／acceptance、TCI freeze／delivery／acceptance、RP review，以及两个 post-TCI route-history 对象与其 freeze，本次均主要为身份保护；CCS review 另有关键词命中但不记新完整读取。作者的私有旧 curvature checkpoint 没有在本次打开正文，不能算其 theorem 前提。其余嵌入读史只按其声明存在，不转成本人的语义读账。

归属判断：RP 拥有原律和 moving identity，DSS／RNI 拥有 ceiling 与初始 PSD，CCS 拥有 MOP8–9，TCI 拥有两端点 mark。MOP 新的有限组合及其归一化支付与这些实际读到的旧结论不同；operator–HS、Gaussian completion、Jensen／Tonelli、谱投影保留经典归属。本票只在上述明确范围核查增量，不作全库或全球首创判断。作者 freeze 的语义读深是其自身记录，不由本票重新认证工具行为。

## 10. 逐号总判、守卫与正式交付

| 编号 | 核查对象 | 判定 |
|---|---|---|
| MOP1 | 全 observed cap、适配、活跃根与 raw-zero | PASS |
| MOP2 | 原完整 current、partition 规格、重复源 | PASS |
| MOP3 | 删除零延拓、初始 B 与真实 H 的区别 | PASS |
| MOP4 | 完整 RP 根和、ordered/onsite、full T0 | PASS |
| MOP5 | 一次 g、严格根对角、概率质量 | PASS |
| MOP6 | 一个 actual 输出、全率、共同 p^-3、零时刻 | PASS |
| MOP7 | 原和的正归一化、全实 ceiling | PASS |
| MOP8 | 完整线段 Taylor、方向指数界、CCS 归属 | PASS |
| MOP9 | 非中心化矩、Gaussian/Jensen 常数、无维数损失 | PASS |
| MOP10 | 完整 signed 根平均与真实 a 因子 | PASS |
| MOP11 | 两侧矩阵帽及 c0、4Y 系数 | PASS |
| MOP12 | a=e^-Y 消去增长、4rho／8rho f、所有实输出 | PASS |
| MOP13 | 初始平均 PSD、上界 rho、非个别分量 PSD | PASS |
| MOP14 | 固定初始矩阵插入，原归一化 | PASS |
| MOP15 | 16rho² 点态／实际／累计及零时刻 rho² | PASS |
| MOP16 | 原 Pi0 完整 signed square，无绝对值替代 | PASS |
| MOP17 | 谱逆域、零特征值、epsilon>rho | PASS |
| MOP18 | 原投影 tensor 能量和完整分母 | PASS |
| MOP19 | epsilon^-2 费用和全有限时间 | PASS |
| MOP20 | 无交换假设的正交分解，弱谱部分未付 | PASS |
| MOP21 | 全正率 endpoint 域、四项和、onsite、全部倒数 | PASS |
| MOP22 | 原无限 lambda、全正有限 Gaussian、全实 R、未作无限过限 | PASS |

全部未编号论证、来源时序与完整 freeze／author guard 一并通过，没有必须修改的数学或文字范围问题。03:02:16.677781 UTC 的中间行政核查实际比对 freeze、baseline、author guard 的 **49 描述符／25 不同绑定路径**，七身份 0 mismatch；这尚不是本票最终守卫。本票及 delivery 写成后须本人各自全文读回，再做包括作者终检文件和两新件的最终守卫；其真实结果在正式 handoff 给出，不在此预签。

仅写新 scratch 审票和交付记录。未修改作者、旧来源、repo、stage、remote、peer 或共享文件，未读 AGENTS2、他人 forming 候选／审票或运行数学程序。uv Python 仅作自写文本、JSON、路径、时刻和哈希管理。实际作者须在正式交付后本人完整读票并另作接受；root 采用／发布为其后独立动作。原题仍 **OPEN**。
