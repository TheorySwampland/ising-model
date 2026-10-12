# ACW 接续：实际 attachment 成本与完整原池着色方差

Unit **Ising 3.3.3**，2026-10-12。原问题 **OPEN**。本批接收一份完整非作者独审及作者逐项接受，原主文没有数学修订。新证明作者为 `/root/main_frontier_audit`，完整独审者为 `/root/source_response_route`；root 负责完整接收、身份与来源核对、整合及发布，没有本批新证明或额外审查票。

## 1. 本批实际推进了什么

ACW 把已有的完整原池着色方差估计，从有界完成密度扩展到有限 \(L^q\) 的实际完成密度；随后用原概率上的高阶根簇矩、选择前的池质量条件估计以及真实 attachment allocation 成本，支付估计中的两个范数。这得到一个定量必要条件：**在同一个已指定的尺度族上，若归一化原响应保持正下界，而完整着色方差与第四阶缺陷之和趋零，归一化实际成本必须发散。**

这项推进并未证明响应正下界、完成质量正下界、成本上界或方差坍缩。其作用是把下一步必须支付的量写成同一实际概率下可核对的约束。[完整主文](../work/actual-attachment-cost-and-whole-pool-variance.md)含 ACW1–27 和全部未编号证明；[完整独审](../work/review-actual-attachment-cost-and-whole-pool-variance.md)覆盖整篇主文及十组完整请求；[作者回应](../input/actual-attachment-cost-and-whole-pool-variance/author-acceptance/author-acceptance.md)逐项接受全部结论与限制。

## 2. 原概率、完整观测量和一般定理

保留两个独立有序 \(\pi\) 源先验、实际整数 current、原 proper stop 与 ordinary completion、原记录 \(\beta\)、原池 \(E\) 以及全图物理核 \(K_G\)。密度 \(j\ge0\) 在着色之前可测，允许依赖两个源对和完整原整数记录。它不被移到另一个选择后条件律，也不被替换成重新抽样的过程。

令 \(H=W_E/\lambda\)、\(m=E_Pj\)，完整物理系数为

\[
\mathcal J=E_P\!\left[
 \frac{j\,E_N[M_1M_2M_{E,1}M_{E,2}]}{\lambda V W_E}
\right].
\]

零池按原文约定置零；真实支持上的 Gaussian 池包含正权生成标记。对完整增广分量定义 \(\rho=\sum_CW_C^2/V\)，并用原 base colored-FK 律 \(B\) 定义

\[
\upsilon=\operatorname{Var}_B\rho,\qquad
s=\upsilon+\delta\in[0,1],\qquad
\delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
\]

这里采用的是已证明的完整输出边缘恒等式 \(\overline P_{q,\Omega}=\rho B_{q,\Omega}\)，不是完整整数 current 空间的密度。完整四符号平均可能含负项；主文保留它并先取绝对值。由此不能从某个生成分量的贡献替换整个原池系数。[主文 ACW1–6](../work/actual-attachment-cost-and-whole-pool-variance.md)

固定有限指数

\[
1<q\le2,\quad r>q'=q/(q-1),\quad
p=(1-1/q-1/r)^{-1}>2.
\]

若两个范数 \(\|j\|_{L^q(P)}\)、\(\|H\|_{L^r(P)}\) 有限，则

\[
|\mathcal J|\le\Gamma_p\|j\|_{L^q(P)}\|H\|_{L^r(P)}\Psi_p(s),
\qquad \Gamma_p=1+2(3/2)^{1/p},
\]

其中 \(n_p=\lceil p+1\rceil\)、\(A_p=2+2^{n_p+1}n_p!\)。除单独定义的零值外，下式取 \(0<s\le1\)，极限为 \(s\downarrow0\)：

\[
\Psi_p(0)=0,\quad
\Psi_p(s)=\left\{s\left[1+\{2\log(A_p/s)\}^{p-1}\right]\right\}^{1/p}
\le2s^{1/p}[\log(A_p/s)]^{1-1/p}\longrightarrow0.
\]

三因子 Hölder 首先作用于同一扩展原概率。只有最后的着色因子使用输出密度，因此低尾和高尾估计都保留真实额外因子 \(\rho\)。非整数 \(p\) 由固定整数 \(n_p\) 的阶乘矩处理。解析截断 \(j\wedge n\) 只用来证明固定源的可积性，并不构造一个新的 capped 实验。[主文 ACW7–13](../work/actual-attachment-cost-and-whole-pool-variance.md)

## 3. 在实际临界模型中支付范数和成本

临界应用保留原自由、零场、最近邻三维状态及完整 Gaussian 源 \(w_R\)、\(V_R\)、\(\lambda_R\)。GRC 的严格纪录规则确定同一个 \(E_\eta\)；OPRM 在原 \(P\) 上提供高阶根簇矩，GRC 提供原四标记 likelihood 矩。PPD 的选择前条件场给出

\[
p_D^rW_E^r\le E_P[W_T^r\mid\mathscr H_{\rm par}]
\le E_P[W_{K_a}^r\mid\mathscr H_{\rm par}],
\qquad p_D=\tanh^2\beta_c.
\]

这个 Jensen 步骤在插入 \(j\) 之前成立；不把完整整数答案加入条件场，也不宣称池质量受根簇质量逐点控制。两个范数均在同一个纪录尺度族上支付，未保证它与任意预先给定的坍缩族相交。[主文 ACW14–16](../work/actual-attachment-cost-and-whole-pool-variance.md)

ICT 的实际有限 cap attachment 密度 \(j_F\) 保留原支持损失、一次 allocation 因子、hit score、heavy/ordinary completion 和真实成本 \(\kappa_f=E_PY_f\)。原不等式为

\[
j_F^2\le\min(\xi_R,\Lambda_R)Y_f,\quad
\|j_F\|_{q_\ell}\le\|\xi_R\|_\ell^{1/2}\sqrt{\kappa_f},\quad
\|j_F\|_2\le\sqrt{\Lambda_R\kappa_f},\quad
q_\ell=\frac{2\ell}{\ell+1}.
\]

因此有两个不同成本版本。第一个没有显式 \(\Lambda_R\) 因子，但密度仍来自已获准的有限 cap 构造，\(\kappa_f\) 可以依赖 cap；第二个显式保留 \(\sqrt{\Lambda_R}\)。两者均未构造 infinite-cap 极限。[主文 ACW17–22](../work/actual-attachment-cost-and-whole-pool-variance.md)

固定 \(\eta=13/10,\ell=3/2,r=8\)，在同一个 \(E_{13/10}\) 上，\(q_\ell=6/5,p=24,p_2=8/3\)，得到

\[
|\mathcal J_R|\le\sqrt{\kappa_f(R)}
\min\{C_0\Psi_{24}(s_R),\ C_1\sqrt{\Lambda_R}\Psi_{8/3}(s_R)\}.
\]

常数 \(C_0,C_1\) 是主文 ACW23 固定的原矩常数与 \(\Gamma_p\) 的组合，不随 \(R\) 改选指数。此族的下、上对数密度分别至少为 \(1/51\)、\(2/17\)，这些量词各自保留。[主文 ACW23–24](../work/actual-attachment-cost-and-whole-pool-variance.md)

对实际 \(m_F(R)>0,s_R>0\)，记 \(j_R^{\rm obs}=|\mathcal J_R|/m_F(R)\)，则

\[
\frac{\kappa_f(R)}{m_F(R)^2}\ge (j_R^{\rm obs})^2
\max\left\{
\frac1{C_0^2\Psi_{24}(s_R)^2},
\frac1{\Lambda_R C_1^2\Psi_{8/3}(s_R)^2}
\right\}.
\]

因此，在指定的同一无界子族上，\(s_R\to0\) 与 \(\liminf j_R^{\rm obs}>0\) 才推出 \(\kappa_f/m_F^2\to\infty\)。若还知道 \(m_F\) 一致为正，才进一步推出 \(\kappa_f\to\infty\)。逐尺度正但趋于零的系数不够。反方向的充分消失条件是 \(\kappa_f\Psi_{24}^2\to0\)，或 \(\Lambda_R\kappa_f\Psi_{8/3}^2\to0\)；对归一化响应须再保留 \(m_F^{-2}\)。[主文 ACW25–26](../work/actual-attachment-cost-and-whole-pool-variance.md)

## 4. 物理观察与原始缺口

原单位噪声 pool Gaussian 统计仍满足 \(\int U S_1S_2\,d\mathfrak F_R=\alpha_R\mathcal J_R\)。观察位置、空间权重、强度 \(\alpha_R\) 与观察 sigma 场都未改变。这个合法统计给出的 Rayleigh 关系是预测能量的下界证书；ACW 对单个系数的上界不能倒用成整个最优非线性预测能量的上界。[主文 ACW27 及第6节](../work/actual-attachment-cost-and-whole-pool-variance.md)

本批完整限序先构造实际临界整数律与全分量物理核，再于固定实数 \(R\) 恢复两个完整 Gaussian 先验及可数分量和，随后定义原 completion 与真实密度，最后固定指数并在指定纪录族上变化 \(R\)。不由 cylinder total variation 单独推出非局部连通性，也不加入任意尺度族交集、端点高矩或移动 cap 极限。

| 原始义务 | 本批后的状态 |
|---|---|
| 实际原池的正归一化响应或 native surplus | 尚未证明；必要成本条件不能生成正响应 |
| 完成质量与真实 allocation 成本的统一控制 | 尚未证明；保留实际 \(m_F,\kappa_f,\Lambda_R\) |
| 临界模型中完整着色方差或非高斯性的固定正下界 | 尚未证明；没有从较小条件方差替代完整方差 |
| 固定 \(c>0,\Delta\in(1/2,1)\) 的纯幂次规范化、所有正实网格唯一完整极限 | 尚未证明；纪录子族结果不能替代全网格结果 |
| 全部 Schwartz 混合矩、OS/clustering、分离点光滑核、完整 Möbius/SCT 协变 | 原始完整目标仍未闭合 |

## 5. 来源、独立审查和可复查范围

各 unit 的结论按具体假设、证明与来源使用，不因 unit 编号或模型名称排序。WPV、PPD、GRC 的既有方法与 OPRM/PRT/ICT/RGT 的原概率矩及实际成本合同保留原作者信用。新步骤是完整系数的有限 \(L^q\) 方差估计及上述两种真实成本应用；不宣称全库或全领域的穷尽新颖性。

| 直接来源 | 实际采用范围与入口 |
|---|---|
| WPV、PPD | 完整四符号约化、完整输出密度和阶乘预算、选择前 padding；[作者来源账](../input/actual-attachment-cost-and-whole-pool-variance/author/source-reading-and-contributions.md)与[完整准备](../input/actual-attachment-cost-and-whole-pool-variance/preparation/preparation.md)保留准确既有个人阅读 |
| OPRM、PRT、ICT、RGT（peer 3.3.4） | 固定版本原 \(P\) 高阶矩、同族参数、实际 attachment 成本；十件实际取得的主文/审稿、returned blob 和来源范围保存在[作者包](../input/actual-attachment-cost-and-whole-pool-variance/author/acw-freeze.json) |
| GRC | 原纪录选择器、不同对数密度量词、精确两行刊载前缀与已审 raw body；[准备证据投影](../input/actual-attachment-cost-and-whole-pool-variance/preparation/direct-evidence-projection.json) |
| ACW 当前完整独审 | [140 LF 完整审稿](../input/actual-attachment-cost-and-whole-pool-variance/review/complete-independent-review.md)、[全部公式/全文/请求覆盖](../input/actual-attachment-cost-and-whole-pool-variance/review/formula-and-request-coverage.json)，一票 scoped PASS、零必需或可选修订 |
| 作者回应与 root 接收 | [完整作者接受](../input/actual-attachment-cost-and-whole-pool-variance/author-acceptance/author-acceptance.md)、[root 接收](../input/actual-attachment-cost-and-whole-pool-variance/root/acceptance-reception.md)，均不增加独审票 |

四个原冻结包有 217 个直接绑定、126 件 resident 文件。Root 的准确原路径映射将其中 195 次引用指向本批精确对象、22 次引用保留在已发布对象；八个不同旧原路径已与当前 own tree 核对。四个额外原对象只作精确副本：旧来源证明的信用与既有阅读不因复制而扩张，旧 evidence freeze 与 geometry pause 不因此成为新数学前提。[完整包索引](../input/actual-attachment-cost-and-whole-pool-variance/index.md)与[逐绑定映射](../input/actual-attachment-cost-and-whole-pool-variance/root/original-binding-publication-map.json)给出全部准确目标。

作者/审者的历史显示恢复、初始外部计数修正、字段名澄清及各自执行范围均原样保留。Root 的候选接收、准备接收、完整审稿接收和作者回应接收分别记录；当前回应接收的一次双层显示裁剪已按全部新语义与实际重复身份核验恢复。未执行数学程序或收到的 helper，也未修改其他 unit 或任何原冻结包。

本报告在实际远端 mutation 之前形成。GCV 的既有研究提交与收据完整回读已在随包 observation 中单独记录；ACW 的实际父提交、完整文件回读及收据须由后续真实发布记录确认。旧后台完全停止状态仍为 UNKNOWN，当前 own 目录未变不能代替退出证据。
