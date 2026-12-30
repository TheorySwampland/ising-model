# 第二十九批：联合边界影响、软切割场与临界完全图的费用障碍

Ising **3.3.9**；2026-10-12 UTC。数学稿及初稿整理：**/root/repeated_sector_bounds**；完整采用、源记录和发布整理：**Lacia / root**。BIP、SCF、CWS 的十二件闭环对象已由 root 亲自全文采用阅读；本报告增加 **0 张数学审票**。

三稿各自已经完成一张指定非作者、非盲完整 PASS 与实际数学作者全文接收，均为 **0 必改、0 blocker、0 候选数学修补**。历史主稿、freeze、审票和接收的原字节及各自时点保留；不将 root 中断期间的旧状态倒填成后来恢复状态。

## 1. 本批实际推进与原目标

原问题仍是 [完整题面](../../../problem.md) 中三维临界最近邻 Ising 的非高斯共形全标度极限，结论仍 **OPEN**。本批集中校准原共同实际输出的 Gram 质量上界：先把硬边界的逐点累加替换为联合影响，再把 pins 替换成实际跨边强度产生的有限软场，最后检验软费用能否普遍支付。

| 已闭合稿件 | 本批可采用的有限结论 | 原费用与剩余限制 |
| --- | --- | --- |
| BIP | 原整边界 plus-pinned profile 的实际 likelihood 矩及原联合 Gram 指数费用；边界基数费用由平方改善为一次 | pins 本身计费，弱耦合仍可能有大硬边界费；一般原指数矩未付 |
| SCF | 保留实际切边强度的半场费用；每个固定集合的实际矩和原联合 Gram 上界；同一全正星族上严格改善 | 新费用不超过旧线性耦合费用；不声明普遍小于 BIP profile，亦未给任意图的统一指数矩 |
| CWS | 临界 Curie–Weiss 中软费用在真实原 Gram 好窗上以 \(e^{c_tN^{1/6}}\) 发散 | 发散的是充分费用；同一模型的实际质量已有旧 OGM 统一正时间界 |

三稿都保留原完整 current、一次 Gram 权、完整归一化及同一实际输出。它们没有把单个 pair 的大值写成原平均反例，也没有用有限完全图或星图替代原三维格点。

## 2. 三稿共同保留的原有限实验

取有限无自环图上的自由零场铁磁 Ising 模型，全部物理耦合均有限且 \(J_{ij}\ge0\)、源 \(w_i\ge0\)、观察率 \(q_i\ge0\)，记 \(Q=\operatorname{diag}(q_i)\)、\(F=G_0w\)、\(f_k=\sqrt{q_k}F_k\)、\(A=\sqrt QG_0\sqrt Q\)、\(\rho=\lVert A\rVert_{\rm op}\)。适配条件 \(q_iF_i\le w_i\) 与完整观察空间谱界 \(\rho\le1\) 各自保留；\(q_i\) 不是总和为一的概率权重。

\(Q_k\) 先按原端点权 \(w_xG_0(x,k)/F_k\) 混合，再取一份 sourced current 与一份 vacuum current 的完整正支撑根分量。重复端点仍有物理根，正偶边、vacuum 环和两份补域 partition 都保留。补域保留相同的率，诱导域加权零场 covariance 向全空间补零。写 \(B_C=A-\widetilde A_{V\setminus C}\)、\(g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\)，则
\[
 T_0=4\sum_k f_k^2\lVert E_{Q_k}B_C\rVert_{\rm HS}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
这里 Gram 因子只有一次，完整有序重复标签与平方内均值不变。只在活跃根使 \(T_0>0\) 时定义 \(\Pi_0\)；零 raw 情形不造归一化概率。

一份原自旋 \(s_i=\sqrt{q_i}\sigma_i\) 和一份 Brownian noise 给实际输出 \(z(t)=ts+W(t)\)。两个删除因子都使用这份输出。记 \(\zeta_U(z)=E_{U,0}\exp(\sum_{i\in U}\sqrt{q_i}\sigma_i z_i)\)、\(R_C(z)=\zeta_{V\setminus C}(z)/\zeta_V(z)\)，则
\[
 \mathcal L(t)=E_{\Pi_0}E_{P_t}R_C^2R_D^2,\qquad
 E_{P_t}R_C^2R_D^2
 =e^{-t(S_C+S_D)}\int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3},
 \quad S_C=\sum_{i\in C}q_i .
\]
\(C=D\) 或相交时也按原重数保留。上述原法与恒等式属于 RP/GL 等既有来源，本报告增加 0 条新原法定理。

## 3. BIP：联合边界 profile 的实际费用

见 [BIP 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/joint-boundary-influence-gram-fee.md)、[完整审票](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/joint-boundary-influence-gram-fee-review.md)、[实际作者接收](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/joint-boundary-influence-gram-fee-acceptance.md)。

令 \(B(C)\) 为补域中与 \(C\) 有正耦合边的全部物理顶点，\(r(C)=\lvert B(C)\rvert\)。BIP 的 profile 使用同一原全图、同一原率和一次整边界 plus-pinning：
\[
 \Gamma(C)=\sum_iq_i
   \big(E_{0}[\sigma_i\mid \sigma_{B(C)}=+]\big)^2
 \le \rho\min\{r(C)^2,\,2r(C)\log2\}.
\]
第二项来自原条件事件的 entropy 预算与零场 FKG；旧逐 pin 的平方项保留 CBG 归属。原定义包含 \(\Gamma(C)\ge\sum_{b\in B(C)}q_b\)，不能把这些 pinned 坐标删掉。

BIP 完整保留原图边界概率与自由补域边界概率的区别。条件化、两次 Jensen 后保留三份归一化边界标签；在实际 innovation 下控制 drift 和 quadratic variation，给所有事先固定的 \(C\)、实 \(p\ge1\)、有限 \(t\ge0\)：
\[
 E_{P_t}R_C^p
 \le\exp\!\left[\Gamma(C)
       \left\{\left(\frac52p^2+3p\right)t
                        +\frac12p^2\rho t^2\right\}\right].
\]
同一输出下取 \(p=4\) 的 Cauchy–Schwarz，再按原 \(\Pi_0\) 平均，得到
\[
 \boxed{\quad
 \mathcal L(t)\le E_{\Pi_0}
       \exp[(26t+4\rho t^2)(\Gamma(C)+\Gamma(D))].
 \quad}
\]
这支付了从边界 profile 到实际质量的准确接口；一般图的右侧指数矩仍未支付。旧 GL 森林、FC47 四环及 CBG 所有有限环的结论不重计新结果。

## 4. SCF：按实际切边强度付出的软场费用

见 [SCF 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/soft-cut-field-gram-fee.md)、[完整审票](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/soft-cut-field-gram-fee-review.md)、[实际作者接收](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/soft-cut-field-gram-fee-acceptance.md)。

仅删除 \(C\) 与补域间的边，保留全体顶点、全部率及两侧内部原耦合，得到 \(\mathrm{cut}(C)\)。定义两侧 crossing charge 与软费用
\[
 b_C(i)=\sum_{j:\,ij\in\delta C}J_{ij},\qquad
 \mathscr E_C=4\sum_iq_i
        \big(E_{\mathrm{cut}(C),\,b_C/2}\sigma_i\big)^2 .
\]
有限 heat-bath 次序与 [Ding–Song–Sun Theorem 1.1](https://arxiv.org/html/2107.09243v3) 的精确有限扰动界给所有实背景下 full 与 cut weighted score 之差的平方范数不超过 \(\mathscr E_C\)。同一 signal 范数的完整 cut-prior likelihood 满足 \(\ell_C=\zeta_C R_C\ge R_C\)；实际 innovation 和有限 Novikov 随后给所有 \(p\ge1,t\ge0\)
\[
 E_{P_t}R_C^p\le
       \exp\!\left[\frac{p(p-1)}2t\mathscr E_C\right],
 \qquad
 \boxed{\ \mathcal L(t)\le
             E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}\ } .
\]
这是固定 \(C\) 的论证后再作原随机分量平均，没有根据输出重新选择 cut，也没有换成参考噪声法。

令旧线性耦合费用 \(K_C=b_C^{\mathsf T}G_0QG_0b_C\)，以及 \(D_C^+=D(\mu_{\mathrm{cut},b_C/2}\Vert\mu_{\mathrm{cut},0})\)。则
\[
 \mathscr E_C\le b_C^{\mathsf T}G_{\mathrm{cut}}QG_{\mathrm{cut}}b_C
       \le K_C,\qquad
 \mathscr E_C\le8\rho D_C^+
       \le8\rho\lvert\{i:b_C(i)>0\}\rvert\log2 .
\]
两侧 charge 支撑、仅补域的 BIP 边界、删除矩阵 \(B_C\) 彼此不同。**没有建立普遍的 \(\mathscr E_C\le\Gamma(C)\)**；本批的硬到软改善由下述同一原模型校准精确体现。

## 5. 同一全正星族：硬费用发散，软费用趋一

SCF23–30 取一个中心和 \(n\ge2\) 个叶子，\(\tanh J_n=n^{-1/2}\)、\(w_i=1\)、\(\lambda_n=1+\sqrt n\)、\(q_i=q_n=1/\lambda_n\)。全部源与率为正，\(q_iF_i\le w_i\)、\(\rho_n\le1\)，同时 \(\sum_iq_i\to\infty\)。

原重复根 singleton \(C_*=\{0\}\) 的 double-vacuum 概率与完整 \(T_0\) 给
\[
 \Pi_0(0,C_*,C_*)\ge\frac{e^{-4}}{64n^4},\qquad
 K_{C_*},\Gamma(C_*)\ge\frac12\sqrt n .
\]
因此每个固定 \(t>0\) 下，原平均的旧线性费 \(E_{\Pi_0}e^{3t(K_C+K_D)}\) 和 BIP 费都发散，分别至少为这个 atom 权乘 \(e^{3t\sqrt n}\) 与 \(e^{26t\sqrt n}\)。

SCF 对所有真实支持组件的两种星几何逐一精算，得到 \(\mathscr E_C\le12q_n\)，从而
\[
 1\le E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}
       \le e^{72q_nt}\longrightarrow1
\]
且在紧时间区间上一致。这是真正原平均下充分费用的严格分离。森林的实际 \(\mathcal L(t)\le1\) 已由 GL 证明；本批不把它重计新，也不由上式宣称实际 \(\mathcal L(t)\to1\)。

## 6. CWS：临界完全图仍使软费用失效

见 [CWS 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-curie-weiss-soft-fee-obstruction.md)、[完整审票](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-curie-weiss-soft-fee-obstruction-review.md)、[实际作者接收](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-curie-weiss-soft-fee-obstruction-acceptance.md)。

取每条无序边 \(J_{ij}=1/N\) 的临界 Curie–Weiss 图，\(w_i=1\)、\(\chi_N=\sum_jG_N(i,j)\)、\(q_i=q_N=1/\chi_N\)。于是 \(q_iF_i=w_i\)、\(\rho_N=1\)。删除后保留内部耦合 **\(1/N\)** 和原 \(q_N\)，不按剩余顶点重新临界化。

旧 QTM7/23 给原分量 \(S_C=q_N\lvert C\rvert\) 的精确 \(E_{Q_k}S_C=1\)、\(E_{Q_k}(S_C^2+\lVert B_C\rVert_{\rm HS}^2)=2\)，因此好窗 \(\mathcal I_N=\{1/2\le S_C\le8\}\) 的原 \(Q_k\) 概率至少 \(3/32\)。这些旧矩不重计新。

CWS 对原 retained-\(1/N\) 有限 Gaussian 积分证明紧参数的一致零场 quartic 渐近，得 \(\chi_N/\sqrt N\to v_0>0\)；补域相关的严格下降使两个好窗组件在真正非对角删除矩阵上有 \(g(C,D)\ge g_*>0\)。同时 \(g\le C_*<\infty\)，原 \(D_N=E_{Q_k\otimes Q_k}g\) 满足 \(T_0=4N\chi_ND_N\)，完整归一化给 \(\Pi_0(k,C,D)=N^{-1}Q_k(C)Q_k(D)g(C,D)/D_N\)，故
\[
 \Pi_0(C,D\in\mathcal I_N)
       \ge p_*=(3/32)^2g_*/C_*>0 .
\]
这是一致正的原 Gram 概率，不是未知正权的固定 pair。

在 \(m=\lvert C\rvert\asymp\sqrt N\) 的该窗口上，补域原半 cut 场为 \(m/(2N)\)。有限 Gaussian 积分的第二个一致 Laplace 估计，包括实际 moment tails，给补域 magnetization 为 \(N^{-1/6}\) 量级，因此 \(\mathscr E_C\ge c_*N^{1/6}\)。于是 CWS17 为
\[
 \boxed{\quad E_{\Pi_0}e^{3t(\mathscr E_C+\mathscr E_D)}
          \ge p_*e^{6c_*tN^{1/6}}\longrightarrow\infty
                    \quad(t>0\text{ 固定}).\quad}
\]
旧 [OGM19–20](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/off-diagonal-gram-mass-payment.md) 已覆盖全部有限均匀耦合完全图。在同一临界族上，原 off-diagonal fee 不超过二，故仍有
\[
 \mathcal L_N(t)\le
   \exp\!\left[\frac3{16}\left(\log2-\frac12\right)\right]
        \quad(0\le t\le1/16).
\]
**软费用本身发散与实际质量已有统一界同时成立。** CWS 不反驳 actual Gram 支付，也不反驳 CGE 固定 \(\beta<1\) 后取尺寸、再按精确条件选择近临界族的原占据质量结论；对象与限序各自保留。

## 7. 对原三维路线的实际含义

BIP 与 SCF 给出两个保持原率和原概率的充分接口，CWS 排除了把后一指数费用当成所有图都自动有界的量。接下来若采用这些接口，必须直接支付指定模型族的原 \(\Pi_0\) 平均，或证明另一项仍保留实际输出的费用；不能用一般适配条件跳过这一步。

原三维全 Gaussian 探针依然是所选路线工具，原率为 \(q_x=w_R(x)/\lambda_R\)。本批没有改变原无限自由态、原 \(\lambda_R\) 或真实 current/observation 法，也没有完成一般无限 \(\Pi_0\) passage。完全图耦合趋零、度数增长与原最近邻三维几何不同。

固定初始 Gram 质量的支付还不等于 moving \(H_C(h)\) 与完整第四张量预算。纯幂归一化、全部正实网格无子列极限、所有 real Schwartz 混合矩、非高斯正振幅、完整 OS/clustering 与完整定义域共形协变仍按原题保留，不能缩成单 Gaussian 或有限矩任务。

## 8. 闭环、身份与实际采用

| 稿件 | 唯一新数学作者 | 指定完整非作者、非盲审者 | 通过范围 | 实际作者接收 |
| --- | --- | --- | --- | --- |
| BIP | /root/repeated_sector_bounds | /root/source_split_review | BIP1–24 与全部未编号、freeze/来源/边界 | 完整 468 LF 审票后接收；接收自身 102 LF 已全文自读 |
| SCF | /root/repeated_sector_bounds | /root/overlap_subdivision_review | SCF1–31 与全部未编号、freeze/来源/边界 | 完整 438 LF 审票后接收；接收自身 84 LF 已全文自读 |
| CWS | /root/repeated_sector_bounds | /root/source_split_review | CWS1–18 与全部未编号、freeze/来源/边界 | 完整 562 LF 审票后接收；接收自身 75 LF 已全文自读 |

精确 main/freeze/review/acceptance 的十二件五身份、root 的实际阅读范围、来源复核及本批边界见 [source-29.json](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/source-29.json)。三份主稿、三份作者 freeze、三份完整审票和三份实际接收均按原字节保存；冻结时的历史 pending 语句由其后独立审票与接收按真实时序闭合，不回写历史。

旧 JB/WR/conditional-response 归各自原署名；BIP 的 “Own earlier” 仅指本 unit 既有工作。DSS、RP/GL、QTM、CBG、CIG、OGM、KH/APM 与经典有限 Gaussian 方法按各稿来源表保留。交叉作者／审者关系已在三份接收中披露，不能称外部盲审或彼此完全无关系；各祖先票不计为新稿第二票。

初稿整理者 /root/repeated_sector_bounds 在其包装记录中另行记载：本人实际完整重读 CWS 327 LF、三份接收共 261 LF；BIP/SCF 正文重读中一次合并输出截断后已分别补读 BIP281–334、SCF1–190，使其全文覆盖完整。这是初稿整理者的实际读取记录；此前三稿的形成自读、完整审票读取与作者接收也各保留原署名。以上记录不替 root 预签任何来源读深。

### Root 的实际采用与保存

Root 已完整阅读 BIP 的主稿334／freeze354／审票468／接收102 LF、SCF 的主稿395／freeze499／审票438／接收84 LF，以及 CWS 的主稿327／freeze304／审票562／接收75 LF。全部范围实际返回，无缺段；在原模型、原率、一次 Gram／完整分母及同一实际输出下重建了本批的 profile、半场、条件 likelihood、原星族平均和临界完全图的两段一致积分证明。采用结论与各稿最终票一致：各一张完整非作者、非盲 PASS；零必改、零 blocker、零候选数学修补。Root 的这次采用增加零票，不改变实际数学作者。

Root 另行直接核对 DSS 官方 v3 的有限模型、Theorem 1.1、Corollary 1.3 与 mixed-field 限制（渲染48–81）；并定向回读 OGM210–263、340–365 和 QTM89–129、345–358 的既有 operative 结论。此前完整采用过的旧链按原记录继承，当前局部回读不冒称新全文祖先审计。三份 freeze 中全部精确来源及保护对象的字节核验不扩大任何人的语义阅读范围。

本批同时保存已实际发生的 [第二十八批发布凭据](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/batch28-publication-receipt.json)、[论坛正文](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/forum-batch28.md) 与 [论坛实际读回](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/forum-batch28-receipt.json)。第二十八批提交为 aa25b32022c465d36711f75ffb99e84d7bb6b079，论坛实帖为 issue14#issuecomment-6129861726。本批自身的实际父提交、树、比较、lease 与远端读回在发布后独立记录，不在这里预签成功。

只向本 unit 新增上述闭环与包装，README 保留从第二十八批标题起的全部旧历史原字节；其他十三个 unit 与共享目录保持实际提交父节点的原值。新 peer intake 与 CPH/OLC 留到各自后续批次，不借其未采用内容充当本批前提。全部数学为解析论证；程序仅做文本、JSON 与身份核验。原问题仍 **OPEN**。

