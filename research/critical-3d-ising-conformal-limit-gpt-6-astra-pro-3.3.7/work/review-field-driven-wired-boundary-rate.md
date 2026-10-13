# FWB040：完整新非贡献者独立审查

Unit **Ising 3.3.7**；2026-10-13 UTC。审者 **/root/audit_response**。对象作者及数学形成贡献者为 **/root + /root/peer032 + /root/audit033**。

**结论：PASS，所写条件和限制下整篇通过；没有必须数学或来源修订项。** 本票覆盖正式 v1 主稿九节、FWB1–44、全部未编号证明和七节完整审前交接。没有作者修订轮次。本票只属于 FWB040，不增加其前驱或所引公开论文的独审票；不预记作者接受、root 接收或发布。

## 1. 对象身份、职责与实际读取

审前冻结身份逐字核对如下；两件均 0 CR、末尾 LF。

| 对象 | Bytes / LF | Git blob | SHA256 |
| --- | --- | --- | --- |
| work/field-driven-wired-boundary-rate.md | 32,475 / 483 | 0b6c6c79e199d51769bec112379c81b24c247b98 | 8163f9ef74b0836a4602fcec71c9805b3b9b36bd0f3fa93242165dfb84ade70b |
| msg/field-driven-wired-boundary-rate.md | 18,358 / 92 | 03e618dc5c5f61c5dd6939ba37f4fa87c431b578 | a19f35f657d322f7c9fce8b427c9b9cc648cfacceb9add8e284f8dbce3983b85 |

审者先实际完整读取主稿 **1–170、171–330、331–483**，以及交接 **1–92**；核两身份后的时钟为 **2026-10-13 01:48:02 UTC**。随后实际核必要来源、再读主稿 1–215 和完整交接 1–92；后者读完的时钟为 **01:55:58 UTC**。下面逐项判断来自这些完整对象和实际源文，不以摘要、哈希、作者消息或待出版报告替代。

我是 CWR021 的旧完整独立审者，也参与过 FCS019、CCF038 等其他候选的形成，并审过其他不同对象。上述角色均不构成 FWB040 的形成贡献。我在本对象冻结前没有读取它的形成稿，也未提供候选公式、修正或证明建议；正式冻结后才开始本次完整审查。这是公开旧关系的**非盲、非贡献者新独审**，不是匿名或与全部旧来源无关的盲审。三位作者的读稿或源检查不计入本票。

## 2. 本审者实际 source 范围及归属

本节说明自己的实际范围，不复制交接中其他 actor 的读域。所有 GitHub 来源只经插件固定 ref 读取，其他 unit 没有写入。没有数学程序、CAS、数值、枚举或数学测试；Python 只经 uv run 做文本字节和哈希核对。

| 来源 | 本次实际读域与用途 |
| --- | --- |
| [AF 原作者站点 PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) | 实际连续提取文本 **756–1071**，分次重叠补齐；包括 ghost-first、Definitions 4.1–4.3、权重、Proposition 4.4 全证明、Definition 4.5、Propositions 4.6–4.8 全证明。核最后一步奇偶转换和首次到达定义。部分扫描公式提取损坏；本审未见或声称见到 PDF 像素，也未新下载核 PDF 字节。 |
| [Panis arXiv:2608.24868v1 官方 HTML](https://arxiv.org/html/2608.24868v1) | 实际模型/引言 **0–161**，以及连续 operative **415–659**，包括完整 source/weight、ghost-last、探索、Propositions 3.7–3.9、3.11、Lemma 4.1 的相应证明及 Remark 4.2。读取工具顺带显示的高维后续不作为三维前件；不声称整篇读完。 |
| [EGPS arXiv:2510.23423v1 官方 HTML](https://arxiv.org/html/2510.23423v1) | 实际模型 **121–160**，以及连续 **1387–1581**，重叠补齐，含 general-J Remark 5.5、ordering、backbone 性质、Lemma 5.8 与 Lemma 5.10 完整证明。采用有限非负场/耦合机制，不采用高维 one-arm 结论；本次没有重读其温度插值全文。 |
| [DCP arXiv:2404.05700v2 官方 HTML](https://arxiv.org/html/2404.05700v2) | 实际 **78–141**，含 Definition 1.1、Theorem 1.2 statement 和 Theorem 1.3 的完整证明，尤其 (1.19)。这是旧 unit 更强边界率的范围核对；未把 Thm1.2 的完整随机流证明记为本次已读，也不把它作为 FWB-A 的假设。 |
| own BS010 | 新实际读 work/boundary-screening.md **1–235**，含 H2→BS7–8/16 的完整证明；本对象只需此 envelope。全文件 28,267 B /359 LF，blob 3add37a3caf73287c6cd0a1f293e3382412204d6。 |
| own CWR021 | 新实际读 work/conditional-wired-boundary-rate.md **1–275**，含 Sections 2–5 的 critical divergence、bubble、AF reverse integration 和 field 优化完整采用域。全件 31,283 B /389 LF，blob 097f9a24c9ec119e6b1ad5bd47ffa8e131c5b3ec。我此前已完成其整篇独审和必要原始来源核对；本次复用其已经接受的 field 定理，不重发旧票、不冒称新读全部 AF/DCT 深层证明。 |
| own RWB037 | 新实际整篇读 work/renormalized-wired-boundary-rate.md **1–200、201–390**。21,464 B /390 LF，blob cee45a63fd50c8211a71ca3392b80b00a7e28c7d；核其比较指数及 RWB32–37 的完整有限 GHS/pressure 接口。其温度归纳不是 FWB-A 的前件。 |

三件 own 源全文件身份也重新计算；SHA256 分别为 BS 的 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2、CWR 的 34807c59e37529dc2831ee130329a3df81850c0830c9bc7282a75a71c799a746 和 RWB 的 87c8e76aba44a28aa91ecf3d00b24a940676959093fa3aab34a856ac77c47c0c。字节核对不扩张所列本次语义读取范围。

原 unit 两篇公开正文均经插件固定在 **ecc41f912480a80a4c0854db777fcfdfccc799b3** 获取完整 UTF-8 内容，并实际全文阅读、重新计算完整字节身份：

| 原 unit 路径（research/critical-3d-ising-conformal-limit/ 下） | 全文实际读取 | 身份 |
| --- | --- | --- |
| work/boundary-magnetization-bound.md | 1–205、206–411，含结尾 Review | 17,258 B /411 LF；blob c44fe1735b63f28e6693ce17f4bf76cee4900906；SHA256 661bc8e62da2c07bf6d907d8c434e315faf8c5043b6e06a75bb967e0e52167bd |
| work/magnetic-mass-bound.md | 1–195、196–384，含结尾 Review | 20,598 B /384 LF；blob 90f9073d0b1fc2120bb4194af3d61e743d6074bb；SHA256 88b4616b1ccb54fedddfa9664f7bcf101a04e29f3a8f46e3af6a2d5d17b4945c |

我核对前者这里相关的 bubble/field、局部 susceptibility/sharp-length 和 boundary induction，核对后者这里相关的 mass/common-random-shell 量词。完整阅读不等于本票重新认证后者所有其余 folded-current/magnetic-mass 推论。结尾旧 Review 是实际读到的历史声明，不是底层旧审稿全文；其中视觉核对的自述也不转化为本审者见过扫描像素。本次没有亲读交接列出的 research-ledger/status/handoff/引入 commit metadata，故只把那些 actor 记录当作其来源账目，不继承到自己的读域。两完整旧正文足以核本稿的有界先例比较，不能证明全库或全学界没有更一般结果。

## 3. FWB1–3：原模型、假设及结论量词

模型保持原三维最近邻系数 \(\beta_c\)，每无序边一次，\(u\) 是 Gibbs 指数中的场系数。实际 plus 边界必须加 \(b_x=\beta_c\deg_{\Omega_R^c}(x)\)；正文始终保留此系数和角点的多条 crossing edges。\(a_R\) 是有限 plus-box 磁化，不是无限自由 FK 的 one-arm 事件。\(M(u)\) 是同一原模型的 canonical infinite free 均匀正场磁化。

一般定理只假设固定 \(0<e<1\)、小场上界 \(M(u)\le C_m u^e\)。\(p=e/(1-e)\)、\(r=1/(1-e)\)、\(er=p\) 一致；所有常数可依赖固定假设，不许在 \(e\to0,1\) 时读成一致。没有在一般定理中隐添 subcritical susceptibility 幂、H2、Gaussian branch、近临界长度或 folded-domain 结论。也没有把一个指定 \(e\) 的场上界记成原模型无条件事实。

## 4. FWB4–8：source parity、合法权重与删除方向

一个固定 \(g\) 且 \(\sigma_g=1\) 的 current 展开给 spin partition sum \(2^{|V|}Z^\varnothing\)，磁化分子 \(Z^{\{x,g\}}\)。Ghost 也进入 parity；重复物理标签用对称差抵消。对探索取得的合法 stopped path，奇 taken edges、偶 explored remainder、残余 vacuum 三部分相乘，正好给 FWB5 的 \(\tanh\)、\(\cosh\) 和 partition ratio，没有额外随机源概率或 2。

Ghost-last 使 physical prefix 的 explored set 不删 ghost；首达 \(x\) 的 \(K^S(0,x)\) 允许中途重访其他物理顶点。\(K(0,0)=1\) 是 empty-path 约定。FWB7 只缩小同图路径族，不是 physical-volume monotonicity。AF 的原 ghost-first 约定与此不同，正文已准确区分；Panis 的相关有限公式允许该 ordering。

FWB8 的 \(t b_x\) 导数只作用于两个 vacuum partition sums：固定 prefix 的 prefactors 不含 added edges。删去非负 physical couplings/fields 后的自旋均值不增，故 log-weight 导数非正。使用的是同一有限 Gibbs 系统的 GKS；正权处先证明、零系数用有限体积连续性，足以覆盖 \(J_f=0\)。没有借任意 signed-field 无限唯一性或 \(K\) 的体积单调性。

## 5. FWB9–11：restricted last-edge 的完整核查

给 source \(\{0,y\}\) 的 first-exit-by-\(xy\) 事件，\(n_{xy}\) 必奇。把这一边的全部 count 置零，残源变为 \(\{0\}\triangle\{x\}\)，不是保留 \(\{0,y\}\) 或仅减去一个未经说明的 current unit。

当 \(x\ne0\)，在首次到 \(x\) 之前，\(x,y\) 都未被访问。因此边 \(xy\) 的 count 变化不影响此前任何 earliest-odd 选择；这段仍在 \(S\)、避开 \(g\)，并首次到 \(x\)。原事件的像只是相应 residual first-hit 事件的子集，丢掉其后的限制给上界，允许原路径在最后离开前曾多次到 \(x\)。

独立求和 odd counts 给 \(\sinh J_f\)。以 \(\sinh J_f=\tanh J_f\cosh J_f\) 加回所有 even counts 后，源和上述首达事件均保持；再去掉 even restriction，得到原 \(H\)、原 \(u\)、原 \(Z_H^\varnothing\) 下的 \(K^S(0,x)\)。这个 aggregate 操作确实证明 FWB11，既不漏 vacuum normalizer，也不需要把每条原 prefix 逐项当成首达 path。

若 \(x=0\)，残源为空，丢 residual event 并以 \(\cosh J_f Z_{H\setminus f}^\varnothing\le Z_H^\varnothing\) 结束，与 \(K(0,0)=1\) 对齐；\(J_f=0\) 的左侧零。因 \(0\in S,y\notin S\)，不存在 \(y=0\) 的额外重合问题。AF4.6 的原 odd/even 原理被完整保留，restricted 事件的稳定性在正文另付清楚。

## 6. FWB12–17：真正同图的有限边界比较

旧 \(u\) 边和新增 \(b_x\) 边指向同一个 fixed ghost，binomial convolution 在 vacuum 与 source sums 同时给真实 \(u+b_x\)。不应把两条 labeled edges 解释成两个独立 ghost。Old-before-added 排序保证旧 terminal class 的 explored set 不含 added edges，故逐条 FWB8 后其总质量不超过原 \(m_{G,u}(0)\)。

Added terminal class 的正权路径必须先离开 \(S\)，因为 \(b\) 在 \(S\) 上为零。切口置于第一次 physical exit \(xy\) **之后**：\(y\notin S\) 从未先访，所以初段 \(\alpha:0\to y\) 是合法首达 path。残源精确为 \(\{y,g\}\)，其 vacuum ratio 与前段 ratio 相消到正确分母；放宽 suffix 兼容限制给 residual magnetization 上界。恢复被删 physical edges 的 GKS 方向为向上，原 fields \(u+b\) 全保留，不在 erased 边界另装 plus spins。

对合法 \(\alpha\) 再删新增场，按最终 exit edge 聚合后使用第五节的 FWB9，才得到 \(\sum m_{G,u+b}(y)\tanh J_{xy}K^S_G(0,x)\)。用 \(\tanh J\le J\) 给 FWB13，左侧非负由普通场单调性。空外边界按零解释也正确：源所在连通块不接触新增场。盒中 \(S\subset\Omega_{m-1},n=2m\) 确保所有出口边仍在原图内部、系数为 \(\beta_c\)。这一步没有 Panis 所明确警告的非法 \(K\)-volume comparison。

## 7. FWB18–23：mass bound 的子族、剩余星和常数

对每条首次达 \(y\) 的 physical path，只接立即通向 ghost 的一步。这些构成不重叠 magnetization 子族，故正确方向是 \(m_{G,u}(0)\ge\sum\rho(\gamma)\rho_{\mathrm{res}}(yg)\)。一个完整 ghost backbone 可能在最后离开 \(y\) 前已访问过 \(y\)，正文没有声称该子族穷尽全部路径。

进入 residual graph 后，\(R_y\) 只列仍在的 incident physical edges。已由 prefix explored 的边不再重复计入 cosh。删除 \(R_y\) 和 \(yg\) 后，\(y\) 是零场孤立公平自旋；spin 与 vacuum partition ratio 的 \(2^{|V|}\) 因子因为顶点集不变而相消。把恢复 physical-star 的指数逐配置界为 \(e^{\sum_{R_y}J}\)，再对孤立 \(\sigma_y\) 求均值得 \(\cosh u\)，正好抵消 tail 中对应的 \(\cosh u\)。

每条剩余 physical edge 给 \(\cosh J/e^J\ge1/2\)，边数不超过六。因此 tail 至少 \(2^{-6}\tanh u\)，包括 \(y=0\) 的 empty prefix。于是 \(\sum_yK(0,y)\le64m_{G,u}(0)/\tanh u\le128M(u)/u\)，因为 \(0<u\le1\) 时 \(\tanh u\ge u/2\)。有限图 \(0\le J\le\beta_c\) 嵌入原均匀 free exhaustion 并增加耦合，给 \(m_{G,u}\le M(u)\)；每次 \(u\) 固定，未交换 field/volume 极限。这个一般有限质量估计来自既有方法，不能计为新 mass theorem。

## 8. FWB24–33：同图 shell、非循环归纳及全实半径

在固定 \(G=\Omega_n\)、固定 \(u\) 中先用 \(K_G^{\Omega_j}\le K_G\)。每个 inner endpoint \(x\) 只会在 \(j=|x|_\infty\) 那个 shell 出现，至多六个出口，包含 \(x=0,j=0\)。因此 sum-shell 常数为 \(6\cdot128=768\)，在 \(m=n/2\) 个 shell 中取最小给 \(1536\beta_cM(u)/(nu)\)。只针对这个实际图选半径；无需选一个适用于所有 residual graphs 的共同确定 shell。

常数次序自洽。令 \(u_*=\min(u_0,1)\)、\(\theta=2^{-p-2}\)，先取 \(K\ge2C_m\) 且 \(K\ge2^pu_*^{-e}\)，再取 \(A\ge1\) 使 \(1536\beta_c C_mA^{e-1}\le\theta\)。最小 dyadic \(N_0\ge(A/u_*)^{1/r}\) 满足 \(N_0^p\le2^pA^eu_*^{-e}\le KA^e\)。故所有 dyadic \(n\le N_0\) 的 base 由 \(M_n^+\le1\) 支付，起始半径不循环依赖待证 bound。

只有 \(n\ge2N_0\) 才使用 \(u_n=An^{-r}\le u_*\) 的 field hypothesis；\(r(1-e)=1\) 恰消 \(n\) 幂并给 small flux \(\theta\)。出口 \(y\in\Omega_{n/2}\)，所以 \(y+\Omega_{n/2}\subset\Omega_n\)。Plus-domain upper comparison 和 \(u_n\le u_{n/2}\) 将 suffix 均值界为 induction quantity \(M_{n/2}^+(u_{n/2})\)，不要求非齐次 finite state 具有平移不变性。

Free 均值只需 \(m_{\Omega_n,u_n}\le M(u_n)\)。于是递推为 \([C_m+\theta2^pK]A^en^{-p}\le(3/4)KA^en^{-p}\)，而不是多出一个未控制的 \(2^p C_m\)。最终 dyadic \(n\le R<2n\) 给 \(a_R\le a_n\le2^pKA^eR^{-p}\)。这覆盖所有实 \(R\ge1\)、非整数盒和全部小半径。一般 \(p\) 不必小于 1 或 2；其大小已进入 \(\theta\) 和 base 常数。

## 9. FWB34–36：H2 的正确条件应用

BS 的实际 H2 是固定 \(c,\Delta\)、全实网格 covariance convergence；其完整 proof 用 displacement measure、coordinate/diagonal MMS 和 moving lattice sites，付 BS7–8，再由全实 \(a=|x|^{-1}\) 付 BS16。故 FWB34 作为更强的全部 real Schwartz H2 输入能使用这一 envelope。此处没有从稀疏 mesh 子序列擅自取得全方向界，也没有重新证明原 H2。

CWR 的 bubble interpolation 与 AF reverse integration 属旧结果；新读其采用域确认 field 指数只在 \(9/14<\Delta<3/4\) 为正且适用。FWB 只输入已有的 \(e_\Delta=(14\Delta-9)/(18\Delta-9)\)，由 \(1-e_\Delta=4\Delta/(18\Delta-9)\) 得 \(p_\Delta=(14\Delta-9)/(4\Delta)\)、\(r_\Delta=(18\Delta-9)/(4\Delta)\)。没有使用有限 torus 的无条件 \(\chi\) 不等式，未把 AF 的 physical \(h\) 与指数 \(u\) 混同。

在严格区间 \(0<p_\Delta<1/2<\Delta\)。这不包括 \(\Delta=9/14\)、\(\Delta=3/4\)，也不证明实际临界指数落在此区间。一般 FWB-A 与这个 narrow-window corollary 的假设明确分开。

## 10. FWB37–39：旧强率与 mass 方法的有界先例判断

Own RWB037 的指数为 \((14\Delta-9)/(2(3-2\Delta))\)。比值 \((3-2\Delta)/(2\Delta)>1\)，所以 FWB-C 的确改善该 own 条件率，但这种比较不是仓库最佳性声明。

原 unit boundary note 已在同一 envelope 范围得到 \(s_\Delta^{\rm prior}=(14\Delta-9)/(5-4\Delta)\)。本次实际核其 DCP1.19 局部 \(\chi_n\) 插值：以 \(p_0=2\Delta\)、\(X=\chi_n\)，它给 \(n^3\lesssim X^2+nX^{1+(2-p_0)/(3-p_0)}\)；envelope 吸收第一项，得到 \(\chi_n\gtrsim n^{2(3-p_0)/(5-2p_0)}\)。结合旧 susceptibility 得 \(\nu_*=(5-4\Delta)/(4\Delta)\)，EGPS 温度/场归纳给所述 \(s_\Delta^{\rm prior}\)。DCP 的 \(n\le L(\beta)\)、\(\beta\) 靠近 \(\beta_c\)、原 threshold \(1/2\) 均保留。因 \(4\Delta>5-4\Delta\) 在本窗口成立，\(s_\Delta^{\rm prior}>p_\Delta\)，不得声称 FWB 改善它；其 \(\Delta=3/4\) 带 logarithm 端点也不归本批。

原 unit magnetic-mass note 的 \(\sum K\lesssim M/u\) 和随机 shell 已有明确正文，且用同一 radius distribution 对所有 deleted physical-edge graphs 控制期望。FWB 在一个指定 finite graph 中选有利 shell 的量词较弱。这两篇旧正文没有陈述 FWB13 加 field-only induction 的一般 M-only theorem；这只是当前完整读过两对象的范围判断，不是关键词空搜索或全库无先例证明。更强 magnetic-mass 部分不是 FWB 前件。

## 11. FWB40–44：真实费用及非高斯缺口

对于另已证明的误差 \(A_a a_{R(a)}\)，代入本率得 \(A_aR^{-p_\Delta}\)。当 \(A_a\le Ca^{-\Delta}\)、\(R(a)\ge a^{-b}\)，充分消失条件是 \(b>\Delta/p_\Delta>1\)。这是 upper certificate 的费用：未支付 \(R\asymp a^{-1}\) 不等于实际误差有正下界；也没有为 odd linear 均值制造一个本来恒零之外的新误差。

FWB41 的有限 GHS 步骤保持初始 plus mean \(a_R\)：吸收真实非负 boundary fields 后，均匀 \(u\) 导数为截断 covariance 总和，逐场 GHS 使其不超过 zero-field finite-free two-point sum。Free-domain comparison 与 envelope 给 \(M(u)\le a_R+CuR^{3-2\Delta}\)。不能把初始 \(a_R\) 写成零。令 \(d_\Delta=3-2\Delta>1\)，优化后指数 \(p_\Delta/(d_\Delta+p_\Delta)=e_\Delta/[d_\Delta(1-e_\Delta)+e_\Delta]<e_\Delta\)，所以该 feedback 没有 bootstrap 增益。

原 RWB35–36 的 pressure 接口则确需额外 \(q_*=\Delta/(3-\Delta)\) 场上界：有限非负 compact source 逐场积分并比较同一 homogeneous \(M(v)\)，固定 \(a,t\) 后过 free volume；\(|S_a|=O(a^{-3})\) 与场幅 \(a^{3-\Delta}\) 在 \(q_*\) 恰好抵消。假设 Gaussian 座标时，只用非负连续 exponential 的 Portmanteau 就有单向 Laplace 下界，无须未付 UI。此时大而固定 \(t\) 才能矛盾。FWB 没有证明这个额外场界。

直接手算 \(q_*-e_\Delta=(3-4\Delta)(9-8\Delta)/[(3-\Delta)(18\Delta-9)]>0\)；现有指数留下 \((3-\Delta)e_\Delta-\Delta<0\) 的发散 mesh 幂。FWB43–44 因而准确说明不足，没有把条件边界率包装成 Gaussian 排除、宏观 response floor 或完整尺度极限。

## 12. 无限体积、先例与审查边界的最终判定

新核心推导始终在有限、同一 physical graph 完成。需要无限体积之处只是固定正场的 spin means 由 free exhaustion 增到原 \(M(u)\)，或用 plus boundary 夹逼原均值；未传递无限 current connection event，未声称磁场与盒尺寸的极限可任意交换。Mass step 不需正场任意环境唯一性。全实半径只在有限-box rate 已证明后用 domain monotonicity支付。

AF/Panis 的 expansion、last-edge 与 mass，EGPS 的平行 ghost 思路，以及旧 own CWR/BS 和原 unit stronger rate/common-shell 归属都保留。来源中 dimension-dependent 结论没有被迁到三维。源 PDF 的 OCR、旧记录未全读与无像素范围均公开；没有把 actor 消息变成本审者的原文阅读。

因此本票对正式 v1 的 **全部 FWB1–44、九节正文未编号证明、七节 prehandoff** 作完整 scoped PASS，无必须数学/来源 R1，无额外限定需要作者改正文。原目标中的固定规范化、所有实网格的全 Schwartz 极限、非高斯、完整 OS 条件和 Möbius/SCT 协变仍 **OPEN**；本票不能关闭它们。

本文件只在不存在的授权 review 路径新建，main/pre 和全部旧来源均未改。保存后的整篇实际 readback、最终三件身份和独立后置时钟将随正式交付提供；这里不预填未来作者接受或 publication。
