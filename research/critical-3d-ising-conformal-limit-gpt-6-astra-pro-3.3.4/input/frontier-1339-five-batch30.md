# B30 定点前沿：P35／P36 与 EGC／CK／PQC 五报告

2026-10-09 UTC。读取者 response，unit 仍为 Ising 3.3.4。固定远端为 1339be86bcfcfd7ab66ad27e6317414d9e514379，完整 tree 为 3d57c5cce70ae0e0de7e7df6e103ce5e9017a7d1。五份报告均经 GitHub 文件接口按该 immutable ref 完整取回，原 UTF-8 bytes 与完整树的路径、blob、size 逐一匹配；每份正文各在不截断的显示中全文读完。共 **48803 bytes、627 LF、0 CR**。

本文是报告级研究地图，不是五件新数学主稿、独审、来源账或 primary 的完整核验。以下“已付”“证明”“PASS”均指报告所明载的结论与范围；未点击其中新 proof/review/primary 链接，不据报告宣布新增数学独审票或将其作为 BAC／HSA 的新证明前提。各 unit 平等，按对象、条件、限序与来源判断。原始非 Gaussian 共形联合目标仍 OPEN。

## 1. 精确对象与这次新增读域

P331 前缀是 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/；它在仓库中的路径没有字面 -3.3.1 后缀。P333 前缀是 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/。下表均相对于各自前缀；完整 ref/path/URL、SHA256、cache 身份和实际读取范围见 batch30-frontier-response-five-sources.json。

| 报告 | 相对路径 | bytes / 全读 LF | Git blob |
|---|---|---:|---|
| P35／SD | output/ns-retained-source-information-2026-10-09.md | 11733 / 153 | d087f27857817cdf1426b8125129c1689b423e42 |
| P36／FD | output/ns-finite-source-disagreement-2026-10-09.md | 10087 / 111 | f0c6af3bff4c63c8c7ef7dc5fbb9b7647883d9e6 |
| EGC，333第104批 | output/continuation-erasure-gaussian-native-comparison-2026-10-09.md | 8962 / 128 | 2ccfbb7c08c74c6599505b8ed8926a35edacfb18 |
| CK | output/continuation-guarded-core-kl-payment-2026-10-09.md | 8382 / 106 | 9cda7e34c53d324295304c7d09b986452e5eeaa7 |
| PQC，333第105批 | output/continuation-predictable-native-plane-queries-2026-10-09.md | 9639 / 129 | 8bd247db35b498cbc8807c126879166804c87d59 |

另完整读 root 的 batch30-frontier-root-four-memo.md（12526 bytes／85 LF，blob 66602c49b31bb0fd8e59b67a6bf3ab503810771b）及其 sources JSON（3249 bytes／69 LF，blob 3a37e689d153586ad2ede3c6cdcbf2e54461bc9c）。这是 root 对 3.3.10／3.3.6／3.3.8／3.3.9 四报告的读取记录；response 没有全文读这四份原报告。root 的四份原报告共 85143 bytes／1591 LF，故本批合并地图的九报告合计 133946 bytes／2218 LF，但读者角色不能合并成“response 全读九报告”。

结构性对比 a2987e7→1339be86：7807→8053 非目录叶，265 变化＝246 新增＋19 修改、零删除。331为19、333为152、336为32、338为22、339为18、3310为22；本 unit 564 叶完全不变。该完整树比较说明本次两组报告覆盖六个有变动 unit 的选定前沿，不意味着已阅读这六 unit 的全部新增证明，也不追认 B29 冻结后的来源。

## 2. P35：从一个良好回答的 TV 支付到原 KL 补集下界

SD 报告先给有限图任意源行列式支配：
\[
\left|g_D(S)g_D(S\triangle E\triangle X)
-g_D(S\triangle E)g_D(S\triangle X)\right|
\le g_D(E\triangle X)-g_D(E)g_D(X).
\]
\(E=\{u,v\}\) 不必是 \(D\) 中现存边，\(D\) 可不连通，\(S\) 可不可行，重合物理标记按对称差处理；没有除以源相关。报告的证明概述是 factorial-current 总整数流的可区分单位边分配计数与可行性 indicator 差，不主张基础 switching 的新优先权。本次没有展开 SD 主稿逐总流证明。

应用保持原四标记／记录概率 \(P\)、proper 第一色变源有限测度 \(N_1\)、原前缀密度 \(R_k=dN_1/dP\)、初始标记测度 \(\Gamma\)，总质量 \(c=3-2\delta\le3\)。原观察 \(\nu\le T\)，其中 \(T\) 在目标分离答案读取之前／普通完成时停止；完整 Gaussian 权重不改，\(t=\tanh\beta_c\)。若 **至少一个可行原 post-answer 源**在 \(D=H-e\) 上的相关不低于 \(\varepsilon\)，则该可预测查询类 \(B_k\) 满足
\[
E_P1_A\sum_{k<\nu}R_k1_{B_k}|\widehat p_k-p_k|
\le b_\varepsilon=C_t\varepsilon^{-2}l
\le C_t\varepsilon^{-2}\delta,\qquad
C_t=(1+t)^2/t^2.
\]
固定 \(\varepsilon\) 的这条 weighted TV 上界本身不需 H、likelihood cap、covariance guard 或有限平均查询数。它不是该查询类 KL 小的结论。与 P34 的“所有可行回答都良好时 selected KL 上界”是不同支付对象。

报告以只在 \(B_k\) 上取两答案核逐点 min 的辅助存活子测度 \(K\) 保留原 crossing 质量。\(K\le N_1|_A\)，总质量损失至多 \(b_\varepsilon\)，故 \(K(C)\ge n_A-b_\varepsilon\)。alive 前缀一般不是最终存活测度的边缘。\(H(z)=z\log(1+z)\) 的递增凸势避开直接相减可能无穷的原 KL，并以 Fatou 而非未证终端熵 UI 完成比较。

在原 CR／IP-H 族、\(\Lambda=\delta^{-\theta}\)、\(J=\log(1/\delta)\) 下，补集上的 **原 \(P,R_k\) 加权 KL** 有
\[
E_P1_A\sum_{k<\nu}R_k1_{B_k^c}
D_{\rm Ber}(\widehat p_k\Vert p_k)
\ge\theta(n_A-b_\varepsilon)J-C_{p,H}-c/e.
\]
这里 \(n_A\) 仍是原 crossing mass，不是最后筛完的质量。原 law、原权重、原停止与辅助有限测度不可混同。

沿明确的 \(\delta_R\to0\)，充分误差条件是 \(\delta_R\varepsilon_R^{-2}\log(1/\delta_R)\to0\)；\(\varepsilon_R=\delta_R^s,\ 0<s<1/2\) 可用，端点 \(s=1/2\) 未获支持。再按原 HC 移除已有项后，保留 \(\theta n_AJ_R-O(1)-o(1)\) 的成本下界；每个剩余非零成本查询在删后图的 **两个可行原 post-source** 都小，且原 \(G_0<\delta_R^{\alpha+\theta/2}\)。边恢复和 pre-answer cap 还给
\[
g_H(S)\le(1+t)\delta_R^s,\qquad
g_H(S\triangle xy)\le(1+t)\delta_R^{s+\alpha-\theta/2}.
\]
只有 \(s>\theta/2\) 时第二式较 HC 原 shifted-source 门槛更强。不能将 pre 图 \(H\)、post 图 \(D\)、原源与 shifted 源替换。

**地图变化：**“至少一个回答良好”的整段 weighted TV 子类已付，且其补集确有保留原 crossing 质量的信息下界；但剩余两支都弱的整段信息均值上界、原 active 能量捕获仍未证。相关都小不能推出查询稀少、源分母好或原非 Gaussian 幅度。报告声明最终316LF主稿与完整非作者审查 PASS；本次仅记录此报告层状态。

## 3. P36：有限首次失配质量及原记录弱源命中

FD 继续同一个原 \(P,N_1,R_k,\Gamma\) 和 CR 停止 \(\nu\)：首次 \(R>\Lambda\)、原完成或 prospective covariance guard。它把 **每一步** 两答案核都取逐点 min，形成全共同前缀 alive 密度
\[
L_0=1_A\xi,\quad 0\le L_k\le1_A\min(\xi,R_k),\qquad \xi=R_0.
\]
终端共同测度 \(K_{\rm all}\le N_1|_A\) 且 \(K_{\rm all}\le1_A\xi P\)，后者不是 \(P\) 本身。由于只有首次失配计费，有限比较测度
\[
\mathfrak D_A(F)=E_P\sum_{k<\nu}L_k\,v_k\,1_F,\qquad
v_k=\operatorname{TV}(p_k,q_k)
\]
满足 \(\mathfrak D_A(1)=\Gamma(A)-K_{\rm all}(1)\le3\)。初始 \(\xi\) 的可积支配、proper 临界记录的有限终止控制无穷记录质量；不假设平均寿命。

在同一 IP-H 的 \(\|\xi\|_p\le B_p,\ 1<p<2,\ r_p=1-1/p\) 下，
\[
\mathfrak D_A(1)\ge n_A-B_pc^{r_p}\Lambda^{-r_p}.
\]
这利用稀有 crossing 与双支配，不是反用 Pinsker 或“大 KL 推大 TV”。

令 \(Z_k\) 为实际 \(D=H_k-e_k\) 上两种可行原 post-source 相关的最大值。SD 逐节点给 \(R_kv_kZ_k^2\le C_t\Delta\kappa_k\)，故
\[
\int Z^2\,d\mathfrak D_A\le C_tl\le C_t\delta.
\]
\(Z_k\) 是源相关，不是 likelihood，也不是 HSA 的命中子源锚 \(\chi\)。对初始 high-\(G_0\) 区域，直接以 \(\Gamma\) 质量剔除；没有将 HC KL 界改成时间占据界。

当 \(\Lambda_R=\delta_R^{-\theta},\ 0<\theta<1,\ 0\le\alpha<1-\theta/2\)，同 H／IP-H 且 \(\delta_R\to0\) 时，low-\(G_0\)、两支 \(Z<\varepsilon_R\) 的失配质量至少为
\[
n_A-C_t\delta_R/\varepsilon_R^2
-B_pc^{r_p}\delta_R^{\theta r_p}
-C_H\delta_R^{1-\alpha-\theta/2}.
\]
因此 \(\varepsilon_R=\delta_R^s,\ 0<s<1/2\) 保留 \(n_A-o(1)\)。固定 \(K\sqrt{\delta_R}\) 只能保留 \(n_A-C_t/K^2-o(1)\)，固定 \(K\) 的损失不能删除；\(K_R\to\infty\) 可消这一损失，若要求门槛本身趋零还需 \(K_R\sqrt{\delta_R}\to0\)。此有限质量结论不需 P35 的额外对数熵误差条件。

令 \(\sigma_R\) 为原记录首次在 \(\nu_R\) 前命中上述回答前可判定区域。若该区失配质量为 \(m_R\)，
\[
m_R\le E_P[L_{\sigma_R};\sigma_R<\nu_R]
\le B_pP(A\cap\{\sigma_R<\nu_R\})^{r_p}.
\]
当 \(m_R\ge n_0/2>0\)，**原 \(P\) 命中概率确有**
\[
P(A\cap\{\sigma_R<\nu_R\})\ge
(n_0/(2B_p))^{p/(p-1)}.
\]
不能继续写“原律下任何弱源查询命中都尚未有正下界”。但命中可以在时间零，未确定 late 时间、native component、位置、容量或 retained 能量；没有把该弱源事件变成 active 捕获。

**精确未付处：** \(L_k\) 可以远小于 \(R_k\)，有限 \(\mathfrak D_A\) 总质量不控制 \(E_P\sum R_kv_k\)。\(\mathfrak D_A\) 也不是 \(P\) 概率、旧成功响应律或 HSA 的 \(\nu\)。实际临界阈值直接在 proper 记录上定义，保留既定 full Gaussian 限序；H 只在初始 Hölder／high-\(\Gamma\) 剔除使用，没有晚时删图统一相关界。报告称冻结333LF正文 FD1–25及完整独审 PASS，未在本次重新审该证明。

## 4. EGC：独立硬揭示与 Gaussian 观测的完整同剂量比较

EGC 保留原零场自由有限铁磁自旋 \(X=\sum_iw_i\sigma_i,\ w_i\ge0\)、确定非负速率 \(q_i\)，\(F=Gw,\ V=EX^2\)，
\[
A=\sum_iq_iF_i^2,\quad B_i=\sum_jq_jG_{ij}^2,\quad
B=\sup_{q_i>0}B_i,\quad q_*=\sup_iq_i.
\]
独立 native 几何 \(U\) 给初始记录 \(\mathcal H=\sigma(U,\sigma_{S(U)})\)，
\(\eta=\sup_{q_i>0}E(E[\sigma_i\mid\mathcal H]^2)\) 是先平均后取 supremum，不是每个条件历史的小偏置。新自旋／噪声／时钟与几何的独立性保留。

报告用 DSS 单 pin **归一化半跳** 上界，而不从较弱 covariance 界除以小方差。实际混合 Gaussian／指数揭示生成元之差经二元回归给
\[
0\le P_{\mathcal H}^{\exp}(s)-P_{\mathcal H}^{G}(s)
\le A(s\eta+s^2B).
\]
任意有符号条件场、真实 pins 和已 pin 点的零项均保留；这是完整有限剂量，不仅初始导数。本次未读取 DSS primary 或 EGC 生成元证明。

从原有理 mask 概率 \(sq_i/(1+sq_i)\) 再加独立 flag 可精确耦合到指数 mask，损失至多 \(As^2q_*/2\)。因此
\[
-As^2q_*/2\le P_{\mathcal H}^{\rm rat}(s)-P_{\mathcal H}^{G}(s)
\le A(s\eta+s^2B),
\quad
|J^{\rm rat}(s)-J^G(s)|\le A\{s\eta+s^2(B+q_*/2)\}.
\]
native 差值保留上下端点的不对称性，不能多算一份 \(B\)。它是预测能量比较，不是输出律 TV／Blackwell 等价，也没假定 native 增益随剂量单调。

实际 hard set 来自原 ordered pair、一个 sourced current 的完整 marked odd component；不添加 vacuum 或正偶边。辅助 augmented component 只在证明中使用。报告给 \(\eta_R\le2\lambda_R^2/V_R\)。同一既有 SQ 上，bulk \(q=w_R/\lambda_R\) 与自然微观 plane profile 分别有 \(B\le CR/\lambda_R\) 和 \(B\le C_\zeta R\log(2+R)/\lambda_R\)，且 \(A/V_R\le1\)。固定有限剂量比较误差归一后趋零，**这一步不另需 \(\delta_R\to0\)**。平面误差为 \(O_{\zeta,T}(R^{-1/2}\log(2+R))\)。

再使用既有 MNP 的 Gaussian native 结论，才在 **同一 SQ 且原 \(\delta_R\to0\)** 上推出 \(\sup_{s\le T}J_R^{\rm rat}(s)/V_R\to0\)。这里是数值能量的 \(\sup_s\)，没有新增硬记录过程 \(E\sup_s\) 命题。EGC 本身不支付适应性／pruned mask、完整硬平面非线性极限、原 native 正捕获及相对 \(CJ_3\) 预算；特定适应性类的后继 PQC 见第 6 节。EGC 报告的完整非作者 PASS 不在此重复计票。

## 5. CK：真实 guarded KL 与认证核心折扣

CK 在原名义双流 NS、完整 Gaussian 源、原四标记概率 \(Q\) 上工作，\(N_1=cQ,\ R_1=cZ\)。CP 的一致目标保留核心初始 \(B_0=G\)，非桥查询删边核心 \(D=B-e\)，名义投影源 \(A\)。两个实际 post-answer 源的 GKS 比较将 logit 差控制为 \(2\log(1/G_D(x,y))\)，从 Jeffreys 得
\[
\mathcal D_k=D(\operatorname{Ber}q\Vert\operatorname{Ber}p)
\le2\log(1/G_D(x,y))|q-p|.
\]
这不额外要求 parity odds 平衡。

只在 **prospective** 检查 \(G_{H-e}(x,y)\ge\rho G_0(x,y),\ 0<\rho<1\) 通过的查询上，令 \(B_{xy}=\log[1/(\rho G_0)]\)、\(s_k=g_{B_k}(A_k)\)。原 covariance-loss 目标子测度
\(\nu(x,y)=w_xw_yE_\mu\sum_{k<\tau}\Delta_{xy,k}/V\)
满足 \(\nu\le\pi,\ \nu(1)=l\le\delta\)。\(J_\nu=\int B\,d\nu\)、\(J_\pi=\int B\,d\pi\) 后，
\[
E_Q\sum_{k<\sigma}s_k^2\mathcal D_k\le2J_\nu/c.
\]
所以 \(s_k\ge\varepsilon_s>0\) 类的原 KL 付 \(2J_\nu/(c\varepsilon_s^2)\)，源小补集和类频率未付。它已经是真正 KL 支付，不能称仅有 TV。

全实 \(R\ge1\)、不加 H 时，
\(J_\nu\le l\log(1/\rho)+C_tRl\sqrt{\log(e/l)}\)，
\(J_\pi\le\log(1/\rho)+C_tR\)。
恰同原 IM-H 族上以 \(S_R=\log(2+R^3/\Theta_R)\) 改成
\(J_\nu\le l[\log(1/\rho)+S_R+C_H\sqrt{\log(e/l)}]\) 和
\(J_\pi\le\log(1/\rho)+S_R+C_H\)。
\(l=0\) 按零测度，不推广 H 到随机删图，不新造坏尺度交会。

再用 CO **认证连接点擦除**及原查询前 \(Z_k<M\)，按实际费用测度作 Hölder 得
\[
E_Q\sum_{k<\sigma}(w(z_k)e^{-C_k^B})^{2/3}\mathcal D_k
\le(2J_\nu/c)^{1/3}(4\Delta M WJ_\pi)^{2/3}.
\]
源平方经插值消去，但位置权重和核心折扣尚在；这里 \(\Delta,M,W\) 保持 CK／CO 的原参数，不同于单步 \(\Delta_{xy,k}\)。初始辅助空间的独立性不能延续到 survival 或目标依赖核心选择后。无平均查询数／确定时钟的新假设。

最后允许的 likelihood overshoot 仍计费；会使目标 covariance 低于 \(\rho G_0\) 的答案不通过 prospective guard，故不在定理内。不能因此宣称支付原 HC／RB 观察全部费用。P33 full shifted-source、P34 全 \(T\) 两回答良好、AEC 原 NS 证书／cap、TPC 的 TIP 和 CK 的 CP／CO 对象不能互换。原 NS 证书与 TIP 源对不变量也不同。当前缺的是 low-source core、未拆 joint tail、无折扣未加权原 KL 的所需 upper rate；P35 后来的一个好回答 TV 结果不能反向回写 CK 历史采用。

## 6. PQC：强度上限下完整适应性 transcript 的非线性风险

PQC 已超出“只会处理独立 mask”的前沿，但其准入条件实质性很强。免费给出原单 sourced current 的完整 marked odd component、元数据及其中所有新自旋；观察在原平面 \(P=\{0\}\times\mathbb Z^2\)，速率 \(q_{(0,u)}=\zeta_R(u)/\Lambda_R\)，\(\Lambda_R\asymp\lambda_R/R\)，不是 bulk 速率。

逐点策略在给定 **完整自旋及过去** 后的真实事件强度，必须仍为已观测过滤的可预测函数，满足 \(0\le\gamma_i(t)\le a(t)q_i\)，确定 \(S=\int_0^Ta(t)\,dt<\infty\)。没有同时不同点 batch、强制指定点查询或额外无预算通道。仅在较小过滤里平均成立的 intensity 约束不够。

独立 Poisson proposals、uniforms 和 seed 的 thinning 精确重现完整 transcript，保留答案、位置、时间、拒绝 flags 和决策；可由初始 native 记录及独立指数 hit mask 重建，所以任意非线性估计器的预测能量被 \(P_{\mathcal H_R}^{\exp}(S)\) 支配。EGC 只施用于这个独立支配记录，没有换成适应性生成元。有限 \(R,S\) 的全部 proposals a.s. 有限，观察窗去截断先完成。

NDT 的既有非负角多项式 Laplace 逼近与 MNP 真实 auxiliary source 比较给
\[
N_R=\left\lfloor\frac{\log(1/\delta_R)}{136\log7}\right\rfloor,
\quad
\frac{E(X_R-E[X_R\mid\mathcal A_T])^2}{V_R}
\ge1-\frac{P_R^{\rm plane}}{V_R}
-C\left[\delta_R^{1/17}+\sqrt{\frac{1+S}{N_R}}+7^{-N_R}
+\frac SR+\frac{S^2R\log(2+R)}{\lambda_R}\right].
\]
仅在 \(N_R\ge2\) 用此模量；其余半径保留有限剂量与普通风险界。\(P_R^{\rm plane}\) 是全部平面自旋的闭实 **线性** 张成投影能量；只有已支付 nonlinear/native 误差之后，才能将该线性余量用于完整后验风险。

原 \(\delta_R\ge\sum_xw_R^4/V_R^2\ge cR^{-7}\) 是弱有限尺度界，不是正 Binder 常数；它给 \(N_R\le C\log(2+R)\)。同一 SQ、原 \(\delta_R\to0\) 上，任意确定 \(S_R=o(N_R)\)，特别 \(S_R=N_R^\alpha,\ 0<\alpha<1\)，使误差趋零。结合已有 \(1-P_R^{\rm plane}/V_R\ge c_{\rm pl}>0\)，对整个准入策略类的完整后验风险保留同一个正下界。这既不构造该 collapse 分支，也不与之矛盾。

**准入缺口仍在：** \(S_R/\Lambda_R\to0\)，指定点的独立 proposal 命中概率趋零。真正必须查询某个历史选点的 current／NS 探索，不能靠事后附时钟、边际次数或重参数化就获得该上限。未覆盖增长平面数、完整硬平面的非线性余量、原 NS 后期响应权重、native 正捕获／capacity。本报告完整独审状态仅作报告级引用。

## 7. 对 B30 采用和原目标的影响

这五份报告使缺项地图更精确：一好回答的 weighted TV、全共同 prefix 的首次失配有限质量及弱源查询原 \(P\) 命中、guarded 源平方 KL／认证核心折扣 KL、独立硬揭示与 Gaussian 的同剂量比较、严格 intensity 上限类的适应性完整后验风险，都不能再被笼统列作“完全未知”。

但这些接口没有自动支付本 unit 原 HSA 的
\(\int_{\{\chi<\kappa_R\}}B\,d\nu_{\rm rest}\)，也没有证明 JPA20 或坏尺度进入同一固定 \(H\)。特别 P36 的 prospective full-source 最大值 \(Z\)、CK 的名义核心源 \(s_B\)、P33 full shifted-source、HSA 的辅助命中子源 \(\chi=g_C(S\cap U)\) 是不同随机对象；它们的 underlying measure、时域、放大权重和 guard 也不同。任何 transfer 都需新证明，不能用相近名称或 source 小这一共同描述替代。

root 四报告 memo 另记录实际无迹坐标 OS、具体删域 retained bubble、某小场窗口、固定正平台补丁及单环等进展。这里只读取该 memo 和 ledger，不为其链接主证明增加采用深度；四报告原文的全文读者仍是 root。合并九报告是 B30 的 report-only 地图，与 BAC 的作者稿、完整独审及后续真正转录准备分账。

所有报告仍保留原固定临界处方、固定纯幂归一化、全实 mesh 唯一场及全部 Schwartz 混合矩、同一场非 Gaussian、完整 OS／欧氏／聚类、分离点光滑与完整 Möbius／SCT 联合义务。没有任何一份报告给本 unit 宣告原问题解决或反驳的依据。

本任务只读 peer 和旧冻结文件，只在 scratch 新建五原文 cache、原返回内容记录、本 memo 与来源账。没有修改 repo、其他 unit 或已冻审稿；没有运行数学程序、枚举、模拟、数值扫描或旧 checker。UTF-8 保存、blob／SHA256、完整树与计数用元数据操作核验，Python 使用 uv run --no-project python。本次五正文显示均完整，无截断；没有发生失败数学执行或从报告摘要冒称证明全审。
