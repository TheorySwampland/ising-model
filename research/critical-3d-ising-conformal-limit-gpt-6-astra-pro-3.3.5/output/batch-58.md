# 第五十八批：原 Gram 法则下质量与协方差迹的全阶联合矩

日期：2026-10-12 UTC。Unit：**Ising 3.3.5**。采用 PT 已经完整非作者独审及真实作者接收的七件冻结成果；原三维临界非高斯共形全标度极限继续 **OPEN**。

历史 checkpoint batch55–64 已合并为 `eeae4e81405a754d0312424f293e7496583c1cb0`。自然第57批已发布为 `e6579f7f35b135e8344dea601653977377e8041e`；[实际收据](../input/batch57-publication-receipt.json)确认14件412359B固定提交raw全部相等。本自然第58批另立报告，不覆盖恢复的历史第58批路径。

本批采用 PT 已冻结七件的有限模型结论：原初始 \(\Pi_0\) 下全部质量／协方差迹混合联合矩、同时正多项式，以及明确的 \(\tau^{1/3}=\|B\|_{\rm HS}^{2/3}\) 指数费用。CO 的完整非作者独审 PASS，必须修订0；RCO 已完成真实作者接收。**PT 只计 CO 的1张独审票；root/RCO 作者与本次发布采用均为0新数学票。** 正时间 actual 预算及原完整问题仍为 OPEN。

## 1. 七件原包与实际接收

| 采用对象 | B / LF | 角色 |
|---|---:|---|
| [PT main](../work/original-gram-mass-trace-moments.md) | 24494 / 587 | 冻结正文 PT1–PT28 与全部证明 |
| [PT source](../work/original-gram-mass-trace-moments-source.json) | 46737 / 694 | 原来源、归属、阅读与保护记录 |
| [PT author-freeze](../work/original-gram-mass-trace-moments-author-freeze.json) | 8802 / 137 | 原作者冻结记录 |
| [CO 完整独审](../work/review-original-gram-mass-trace-moments.md) | 23387 / 484 | 新完整非作者 PASS，数学／来源必修0 |
| [CO 审阅证据](../work/review-original-gram-mass-trace-moments-evidence.json) | 51146 / 744 | 独立性、真实全文范围与证明门核 |
| [RCO 实际作者接收](../work/original-gram-mass-trace-moments-author-acceptance.md) | 11632 / 135 | 写作／共同作者本人完成接收，0新票 |
| [RCO 接收证据](../work/original-gram-mass-trace-moments-author-acceptance-evidence.json) | 43283 / 550 | 接收全文、处置与身份保护 |

七件合计 **209481 B / 3331 LF**，在 work/ 保留原 basename 和相对布局。[本批来源与七件精确清单](../input/batch58-source.json) 逐件绑定原路径、目标路径、B/LF/SHA-256/Git blob。原三件的历史零票／待独审文字不回写，当前状态由后出的真实独审和接收表达。CO 既往 PG／OM 作者角色已披露，不属于 PT 新构造的作者贡献；任何旧票均不转入。

## 2. 完整原模型与初始 Gram 归一化

保持任意有限 loopless、有限非负 pair 耦合、free、零场 Ising 模型，以及完整有限 \(w,q\ge0\)、\(X=\sum_xw_x\sigma_x\)、\(F=Gw\)、原 \(qF\le w\)。原 source、variance 和 rates 不替换。指标放在 \(I_*=\{q>0,F>0\}\)；source-free 独立块及零率行无相关张量贡献，full source 本身不按 \(I_*\) 截断。该活跃块上 \(Af\le f\) 给 \(\|A\|_{\rm op}\le1\)，不对无源独立块声称全图谱帽。

原 source-plus-vacuum 两整数 current 的完整 union 根组件、任意整数和正偶占据、重复 source 的物理根均保留。\(q_k=0,F_k>0\) 的裸 \(Q_k\) 仍有意义；零相关渠道不作除零归一化。令
\[
s_i=\sqrt{q_i}\sigma_i,\quad f_i=\sqrt{q_i}F_i,\quad A_{ij}=E_0s_is_j,\qquad
B_C=A-\widetilde A_{\Lambda\setminus C},\quad M_C=\operatorname{tr}B_C,\quad
\tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2.
\]
B 对称、逐项非负，**不假设 PSD**；\(M_C=\sum_{i\in C}q_i\)。全有序及重复观察标签给
\[
P_{kij}=-\kappa_4(X,s_k,s_i,s_j)=2f_kE_{Q_k}(B_C)_{ij},\qquad
T_0=\|P\|_{\rm HS}^2,\quad
\Pi_0(k,C,D)=\frac{4f_k^2Q_k(C)Q_k(D)\langle B_C,B_D\rangle_{\rm HS}}{T_0}.
\]
这是原初始辅助 law，不是 posterior 组件 law。活跃根 \(g_k(C,D)\ge q_k^2>0\)，全根张量给精确归一化；无活跃根时不形成 \(T_0^{-1}\) 或 \(\Pi_0\)。

## 3. 两路精确系数、同时保留及全混合联合矩

原 RP8／PG 接口固定 \(f,Q,q,w\)，对 \(H_C=R_C^2\)、\(L_C=M_C-\|d_C\|^2\) 的同一次导数保留共同符号。设 \(n=p+2m\ge1,N=n-1\)，把 observed i,j 放在 H 的同一个二块；每个原对角 single 给 \(2M\)，每对原组的两个 cross matching 合给 \(8\tau\)，而 \(-\Delta L_C(0)=2\tau_C\)。

L 零阶一路用 \(p-1\) 个 singles、m 个无序组对；L 二阶一路选恰一个完整原对角组给 L，再用 p 个 singles、\(m-1\) 个组对。两路分别给
\[
\frac{2^n(n-1)!}{(p-1)!m!}\quad(p\ge1),\qquad
\frac{2^n(n-1)!}{p!(m-1)!}\quad(m\ge1),
\]
合为
\[
K_{p,m}=\frac{2^n(n-1)!(p+m)}{p!m!}.
\]
L 的 occurrence 子集和 H 的 partition 唯一确定选项，没有额外 \(\binom{2n}{2}\)；重复物理位置不合并形式标签。不同 p,m 在同一 n 的项族也不交，因此可以同时保留，并非只有逐单项上界。

令 \(d_n=(-1)^n(\operatorname{sech}^4)^{(2n)}(0)\)、\(D_n=2^{-n}d_n\)、\(c_{p,m}=2fE_Q[M^p\tau^mB]\)。原 PG 四叶网络费用 \(\|\Gamma_n\|\le(d_n/2)\|P\|\) 与 \(\Gamma_n\ge K_{p,m}c_{p,m}/2\) 给
\[
F_{p,m}=\frac{d_n}{K_{p,m}}=\frac{D_n p!m!}{(n-1)!(p+m)},\qquad
\|c_{p,m}\|\le F_{p,m}\|P\| .
\]
零阶独立取 \(c_{0,0}=P,F_{0,0}=1\)。原 g 恰付一次、组件均值在平方前，全根张量配对给
\[
E_{\Pi_0}[M_C^p\tau_C^mM_D^u\tau_D^v]
=\frac{\langle c_{p,m},c_{u,v}\rangle}{T_0}
\le F_{p,m}F_{u,v}\qquad(p,m,u,v\in\mathbb Z_{\ge0}).
\]
这里不假设 C,D 在 \(\Pi_0\) 下独立，也不转移为固定根条件定理。

同时定义 \(W_0=1,D_0=1\) 和
\[
W_n(M,\tau)=\sum_{p+2m=n}\frac{(n-1)!(p+m)}{p!m!}M^p\tau^m,\qquad
E_{\Pi_0}[W_n(C)W_r(D)]\le D_nD_r .
\]
W1–W4 是 \(M,\ M^2+\tau,\ M^3+4M\tau,\ M^4+9M^2\tau+6\tau^2\)，费用 \(2,14,188,4016\)。混合检查为 \(F_{0,1}=14,F_{1,1}=47,F_{2,1}=4016/9,F_{0,2}=2008/3\)；这些不是裸 Q 常数，也未声称 sharp。[PT §2–§5](../work/original-gram-mass-trace-moments.md)

## 4. 明确的非负指数域、费用25与10

对 \(m\ge1\)，\(F_{0,m}=2(m!)d_{2m}/[4^m(2m)!]\)。正系数 \(\sec^4\) 级数和精确阶乘比值 \(\prod_{j=1}^m(3m+j)/(m+j)\le3^m\) 给 \((3m)!\) majorant；纯 scalar 的 \(e^x\le5\sum_{m\ge0}x^{3m}/(3m)!\) 再给明确指数费用。令
\[
a_r(\eta)=\frac{3\eta^3}{4r^4},\qquad
B_r(\eta)=1+2\sec^4(r)\frac{a_r(\eta)}{1-a_r(\eta)},\qquad
\eta\ge0,\ 0<r<\pi/2,\ a_r(\eta)<1 .
\]
每个 \(0\le\eta<\eta_*=(\pi^4/12)^{1/3}\) 都可选合法 r；η=0 包含在内。分别 admissible 的参数给
\[
E_{\Pi_0}e^{\eta\tau_C^{1/3}}\le5B_r(\eta),\qquad
E_{\Pi_0}e^{\eta\tau_C^{1/3}+\zeta\tau_D^{1/3}}
\le25B_r(\eta)B_s(\zeta).
\]
双侧乘积来自真实联合矩的正级数，未使用独立性。HS 尾的阈值指数为 \(2/3\)，没有端点或最优半径声明。

质量／迹联合指数必须保留四个非负下界：
\[
0\le\alpha,\beta<\frac{\pi}{2\sqrt2},\qquad
0\le\eta,\zeta<\frac{\eta_*}{2},
\qquad a_r(2\eta)<1,\ a_s(2\zeta)<1,\quad 0<r,s<\pi/2.
\]
此时
\[
E_{\Pi_0}e^{\alpha\sqrt{M_C}+\beta\sqrt{M_D}+\eta\tau_C^{1/3}+\zeta\tau_D^{1/3}}
\le10\sec^2(\sqrt2\alpha)\sec^2(\sqrt2\beta)
       \sqrt{B_r(2\eta)B_s(2\zeta)} .
\]
系数10为平方因子费用4与25的平方根。source 的缩写按 main PT27／freeze 的精确域解释，CO 与作者接收都已明确该非阻塞条件；不扩展负参数或正线性质量指数。PT28 的严格高整数矩还给全部固定非负混合实幂 UI，不构造无限 law。[PT §6–§7](../work/original-gram-mass-trace-moments.md)

## 5. 旧优先权和正时间未付边界

DC5 已支付 \(M^2+\tau\) 加其他正矩阵项的费用14，DC6–7 已有一阶 trace 和总质量平方加双 trace 的费用36；GM／HM 的低阶 mass、PG 的四叶网络／纯 mass 全阶矩与平方根指数保持旧优先权。AM59 的有限内部符号证明、OM 的既有方法保持来源归属；不声称修复外部论文的旧审计缺口。PT 新贡献是一般混合迹幂抽取、同时 Wn、原 Gram 全混合联合矩与明确迹／HS 和质量／迹指数域。

PT 只控制**初始辅助 \(\Pi_0\)**。正时间共同 \(p_t^{-3}\)、inverse Gram、带符号 moving Hessian／score、一般同步钟与完整观察 relative posterior 预算仍未支付。初始 \(\tau\) 不能自动控制正时间 HS 删除差；退出后的似然加权贡献和 \(H/g\) 未由本包解决。SAT 与冻结后的滤波／停时讨论均不是 PT 前提或本次独审结论。正线性 \(e^{cM}\)、\(e^{c\tau}\)、无限非局部组件 law 及原三维临界非高斯共形全标度极限保持 **OPEN**。

## 6. 本批采用、真实阅读与发布范围

root 在本连续会话中实际全文读取 PT 正文587LF、CO独审484LF、RCO作者接收135LF与freeze137LF，分别按身份绑定的无截断分段完成；source694LF、独审证据744LF及接收证据550LF仅实际读取或解析必要证明、来源、归属、决定、参数域和保护字段，不记为root的新全文语义阅读。root另已全文读取准备稿117LF及manifest449LF。RCO作者接收及MM采用预读的阅读属于其本人，不转记root的新阅读。[本批来源](../input/batch58-source.json)绑定实际接收与准备记录。

[发布采用核对](../work/review-batch-58.md)只审最终报告、来源、七件副本、导航及路径集合，0新数学票；CO的PT完整非作者独审仍为1票。root/RCO是数学作者侧，RCO准备和MM发布采用均不增添PT数学票。原三件中的历史pending及准备稿形成时的旧远端上下文保持原字节，后出的实际接收与本报告另行给出当前状态。

本批11新文件与3导航共14变更；own从983 blobs/19目录/1002项变为994 blobs/19目录/1013项，980旧非导航blob按原mode/type/SHA继承。其他13unit及根/共享项保留；执行时取最新main并确认本unit起始树仍等于冻结基线，非force更新。实际收据仅在更新成功及全部固定raw回读后另立，不在报告/source预填未来提交。

下一步将把新获得的初始质量／迹预算用于原实际路径上的可控部分，并单独证明所需的正时间传递或退出后费用。本批没有把这些后续应用写成已完成结论，也没有把不同组件的实际输出改为独立输出。
