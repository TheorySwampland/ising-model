# Ising 3.3.1 — P51：原第一色路径的留色子费用与物理投影

日期：2026-10-09。接续原临界三维 Ising 非高斯共形标度极限问题。**O1–O5 全部仍为 open。**

本批在同一个原 stopped NS/source-response 实验中得到两项严格推进。FPC 把输入第一色的源路径保留到原真实第一色，以原目标点命中预算支付一个有明确系数的子费用。PRJ 把条件辅助命中费用投影到完整原电流空间，支付其与原物理测度的最大共同子测度，并把两种投影费用的差控制在一次普通损失预算内。两者的超额费用尚未付清。

## 1. 原问题、远端依据与接续范围

原模型是临界最近邻三维 Ising。目标仍是找到固定常数 \(c>0\) 和固定指数 \(\Delta_\sigma\in(1/2,1)\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

在所有实数网格 \(a\downarrow0\) 上趋向同一个随机温和分布，并满足原任务的全部结构。

| 原义务 | 必须证明的内容 | 当前状态 |
|---|---|---|
| O1 | 固定纯幂归一化、固定指数与非退化极限 | open |
| O2 | 所有实网格的唯一同一 \(S'\) 极限及全部实 Schwartz 混合矩 | open |
| O3 | 该同一个最终场的非高斯性 | open |
| O4 | 该同一个最终场的完整 OS、欧氏结构及 clustering | open |
| O5 | 光滑分离点层级、指定二点函数、全部 Möbius/SCT 共形协变 | open |

初始只读 main 正好等于已逐项核验的 [P50 回执 b883edded](https://github.com/TheorySwampland/ising-model/commit/b883edded72866a889c6f40cf63433a7aad4c704)：完整树 15,018 项，本 unit 1,426 个 canonical 文件。没有假定旧会话存在任何未发布成果，也没有以旧本地 git 状态覆盖远端。

编辑前又读取 [main 43f69628](https://github.com/TheorySwampland/ising-model/commit/43f69628b15d5e23785ce4ef426c386e139695ca)，时间 2026-10-09T14:22:10Z。新完整树 15,051 项，13 个 unit；本 unit 树仍为 89a8bd712ff508cf9dc85e9cffdfc6c61fdda3e1，全部 1,426 个本地文件与远端逐字节对应。期间其他 unit 的 44 项叶文件变动保留。

所有 unit 地位平等。已有结论按实际假设、完整证明与明确来源判断。此前各 unit 的原目标清点和只读阅读深度继续保留；本次新树清点不冒充对每个 unit 全部正文的新阅读。仅修改 Ising 3.3.1 的既有目录。

## 2. FPC：输入源路径与精确留色概率

正文：[原第一源路径留色](../work/ns-first-source-path-colour-retention.md)，来源：[FPC 记录](../input/sources/ns-first-source-path-colour-retention.json)。

保留原 pre-answer 图 \(H=G\setminus F\)、真实两色查询整数计数、残余源 \(S,S_2\)、原完整外部条件分布和 [SFT](../work/ns-original-source-free-through-budget.md) 的源携带 through 事件 \(E_S\)。补充 \(X=\{x,y\}\) 源电流只用于固定前缀着色核；原第二色电流及其真实来源不被替换。

在原辅助断连事件上，输入第一色中包含 \(x\) 和 \(y\) 的两个有限分支各含奇数个 \(S\) 源。因此各自存在第一色到 \(S\) 的路径。先在输入第一色选择最短简单 \(x\to S\) 物理路径，再按固定规则选择每条边的一个输入副本。选择核一直保留在逆向公式内部。

增加独立 \(X\) 源电流后，总边界变成 \(S\)。精确总电流换测度系数是

\[
\frac{d\mathsf L_{B,X}}{d\mathsf L_{S,0}}
=\frac{\mathbf1_{\{x\leftrightarrow y\}}}{c_{\rm FPC}},
\qquad
c_{\rm FPC}=\frac{s'g}{s}\in(0,1],\quad B=S\triangle X.
\]

在相关有限总电流分支 \(W\) 上，输出第二色是齐次二进制循环空间的均匀元。把选定副本路径 \(\Gamma\) 全留在第一色的概率恰为

\[
2^{-d_\Gamma},\qquad
d_\Gamma=b_1(W)-b_1(W\setminus\Gamma).
\]

图的顶点和孤立点都保留。输出原第一色还须满足真实 heavy 查询位；这一位在剩余循环空间上是线性泛函，故联合概率为

\[
\psi_\Gamma=2^{-d_\Gamma}\vartheta_\Gamma,\qquad
\vartheta_\Gamma\in\{0,\tfrac12,1\}.
\]

这里的联合 heavy 留色概率，与原 Ising 查询的 heavy 答案概率 \(p_*\) 不同。即使 \(p_*>0\)，也不能丢掉 \(\vartheta_\Gamma=0\) 的输入质量。

逆向构造从真正的原 \(S,S_2\) 两色剩余电流出发，加入互不混同的辅助真空，保留原全部计数，并恢复同一输入选择核。对正文所定义的整个前缀积分 \(a_f\) 与真实电流评分 \(j_f\)，

\[
c_{\rm FPC}a_f
=E_{\rm original}[\mathbf1_{\rm heavy}j_f],
\qquad
H_{\rm Far}(c_{\rm FPC}a_f)
=E_P\sum_k h_k\mathbf1_{\rm Far}\,p_*j_f.
\]

当 \(f=1\) 时，成功留色路径接回原已查询源谱系，严格推出真实目标 \(x\in K\)。由 [SP](../work/single-stop-prediction-budget.md) 的完整 \(K\) 缺口恒等式和 GKS，原有序 Gaussian 目标对满足

\[
P_{\rm full}\{x\in K\ \text{或}\ y\in K\}\le\delta_R.
\]

在乘未来事件前先使用 [CGN](../work/ns-capped-target-neighbourhood-error.md) 的原逐样本 cap，得到

\[
H_{\rm Far}(c_{\rm FPC}a_{\rm path})
\le \Lambda_R\delta_R
=\delta_R^{\,1-\theta}=o(1).
\]

此界不需要 IP-H，也没有球体积 \(L^3\) 因子；它支付的恰是带 \(c_{\rm FPC}\) 的有界留色子费用。

完整源携带费用仍为

\[
\mathcal R_R^S
=H_{\rm Far}(a_{S,0})
+E_P\sum_k h_k\mathbf1_{\rm Far}\,
   \frac{p_*}{c_{\rm FPC}}j_{f_{\rm inv}},
\qquad
f_{\rm inv}=\frac{2^{d_\Gamma}}{\vartheta_\Gamma}
\quad(\vartheta_\Gamma>0).
\]

两个非负项有限，但尚无趋零估计。逆因子必须留在输入依赖的路径核内；有界评分的付款不能用于这个无界评分。有限 double-rail 着色算例只校准秩与留色概率，未声称它在临界三维原 Gaussian 平均中有正质量。

## 3. PRJ：投影到完整原电流，支付共同子测度

正文：[原第一色投影 attachment](../work/ns-original-first-current-projected-attachment.md)，来源：[PRJ 记录](../input/sources/ns-original-first-current-projected-attachment.json)。

此处在 post-answer 图 \(D\) 工作。\(A\) 是真实 heavy 第一色源，\(C\) 是独立辅助测试源；真实第二色源仍单独保留。令 \(P=g_D(A)g_D(C)\)、\(Q<P\)、\(r=Q/P\)。SAG 的有限正 mismatch 测度满足 \(H1=J_0\le3\)。

以原完整两色电流、全部查询整数计数及真实第二答案混合构造 indexed 物理基测度 \(\mathsf M_R\)。对每个实际第一色电流 \(n\)，只积分辅助 \(C\) 源测试，得到 \(t_{\rm hit}(n)\in[0,1]\)；其第一色均值是 \(\varpi f_L\)。条件测试核在零概率分支先置为零密度，再使用任意归一化 fallback。

三种费用在同一个原物理空间上的精确密度为

\[
d_C=\frac{\omega t_{\rm hit}}{\varpi},\qquad
d_U=\frac{\omega(1-\varpi)t_{\rm hit}}{\varpi},\qquad
d_K=\frac{c_{\rm PRJ}t_{\rm hit}}{\varpi}.
\]

其中 \(\omega=(1-z)_+\)、\(z=M_0/(P-Q)\)，而 \(c_{\rm PRJ}\) 是辅助 \((A,C)\) 两电流的查询端点连接概率。它与 FPC 的 \(c_{\rm FPC}\) 属于不同源、不同图和不同分布。

对任意非负原物理评分，上述投影是测度恒等式。每个完整密度积分有限且不超过 3；没有从有界均值推出点态密度界。正密度给出真实第一色从其源到目标球的路径，接回实际查询计数后推出同一个原 \(K\) 命中目标邻域。

因此固定 \(\mathsf M_R\) 和固定 \(d_X\mathsf M_R\) 的最大共同子测度恰为

\[
d\mathsf P_X=\min(1,d_X)\,d\mathsf M_R,\qquad
d\mathsf E_X=(d_X-1)_+\,d\mathsf M_R.
\]

直接使用原 cap 与目标邻域界得到

\[
\mathsf P_X(\Omega)
\le\Lambda_R b_R(L),\qquad
b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
\]

最大性仅针对这两个已经指定的物理测度。原 [PAK](../work/ns-post-answer-allocation-original-completion.md) 的已付 attachment 测度包含于 \(\mathsf P_C\)，所得增益 \(G_R\) 满足 \(0\le G_R\le\Lambda_Rb_R(L)\) 及 \(U_{\rm RN}-E_C=G_R\)；尚无正增益下界。

普通 no-hit 项保留完整源系数后满足 \(H(z)\le t^{-2}\ell_R\)。[SAG](../work/ns-signed-allocation-gap.md) 给出

\[
H\!\left[f_L|\omega(1-\varpi)-c_{\rm PRJ}|\right]
\le t^{-2}\ell_R.
\]

利用非负数 \(u,v\) 的精确恒等式

\[
|\min(1,u)-\min(1,v)|
+|(u-1)_+-(v-1)_+|=|u-v|,
\]

在同一物理基测度上得到

\[
\|p_U-p_K\|_{L^1(\mathsf M_R)}
+\|e_U-e_K\|_{L^1(\mathsf M_R)}
=\|d_U-d_K\|_{L^1(\mathsf M_R)}
\le t^{-2}\ell_R.
\]

这是两种差合计的一次预算，无额外因子 2，无 TV 半系数歧义，也无半径误差。\(K_{\rm conn}-E_K=P_K\) 已付；**\(E_K\) 本身仍未付清**。更早的 nonattachment 费用也未由本批解决。

## 4. 审稿、来源与极限顺序

[新完整独立审稿](../work/review-p51-path-retention-and-projected-attachment.md) 和 [审稿记录](../input/peer-audits/p51-proof-review.json) 对四件精确冻结目标给出 PASS：FPC 正文 440 LF、来源 626 LF；PRJ 正文 477 LF、来源 704 LF。53 组分析核验分为 FPC25、PRJ25、共同边界3，无必需数学修补或开放审稿 blocker。

root 与两名研究贡献者属于作者侧；唯一独立审稿者没有提供候选或数学修补。17 项声明源身份、2 项作者绑定和1项 canonical 同字节副本共20项元数据核对，另有18项历史文件保留检查。这些核对、作者阅读和旧审稿均不增加独立审阅票。

root 完整读了四件冻结作者文件，以及最终审稿正文397 LF、JSON1633 LF和交付472 LF。审稿者自己的实际阅读范围在原记录中单独保留：完整 prefinal JSON 加全部最终状态/身份变更，不被改写成其未声称的另一种阅读行为。冻结原稿的 pending/exploration 历史文字不被回填；后续实际采纳与发布由外层记录注明。

新近完整读了 SP278 LF，另读 CGN26–82、SAG1–78。既有 SG、KS、SFT、PAK、SBA、SAG、RI 的本人完整阅读按先前记录复用；未把源身份检查算成新全文阅读。另读 CR1–210 只供后续初始侧探索，不作为本批前提。

临界构造使用已核准的固定有限源、固定删边和完整有限根数据 TV 构造；先得到临界测度与条件着色核，再评价完整外部事件和原 \(K\)。没有把无限体积配分比、裸 cylinder 收敛或任意四电流并集有限性作为捷径。所有实 \(R\) 的完整四标记 Gaussian 和保留在原实验中，先完成固定 \(R\) 求和，再取正缺口族极限。

本批没有新增外部定理。既有 CURRENT 来源仍限于 [Aizenman–Duminil-Copin 原文](https://arxiv.org/html/1912.07973v4) 的已记录有限电流、switching 和相关 complete-component 范围；未声称阅读全文或新增三维标度结论。

## 5. 只读同行 intake 与剩余研究

新只读了 peer333 的 LH 正文209 LF及审稿83 LF，固定在 commit 08753d5a57d1e92311360a254564a8b954fa8340。LH 为完整原 masked \(\chi\) 构造最小 source-hit lift，支付 no-hit 部分，并保留 hit 部分和同一 late mask。其整体 \(\chi\) 费用与本 unit post-source/no-through 费用不同，不能互换。完整正文与审稿按各自作者及范围判断，不构成本批新增独审票或 FPC/PRJ 前提。

P50 的 SIE 选尺度初始 overlap 与 peer334 B43 报告继续按实际读取深度保留。SIE 没有给出每个 Gaussianizing 子序列都会命中的结论；本批不预先采纳尚在研究的 \(n_A\) 比较。

接下来的同路线工作是对输入依赖逆留色核作真实第一电流计数汇总，并估计 \(E_K\) 超额的实际 source/connection 结构。P52 后续作者稿须接受另外一次完整独立审查，不是本批四目标的一部分。原 fixed-\(L\)、不改参考律的 original-plane fine-count KL 仍是唯一 challenger；没有新增第三路线或假设菜单。

全部来源、历史原字节和接续信息见 [P51 总记录](../input/sources/p51-path-retention-and-projected-attachment.json)。原场存在性、唯一性、非高斯性与完整共形协变并未由局部费用恒等式自动得出。

## 6. 结构核验与发布

结构检查已通过：1,435 个 canonical 文件、146 条当前记录、291 个 claims、67 个 sources；1008 个当前依赖路径、1003 个 blob pins、3,447 个 Markdown 本地链接、13 个负控制，以及 10 组／46 个恢复成员均通过。它只核声明结构、来源绑定和字节，不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [b4f213f7167015cd4c1fa2ab9bbfd185f052b34a](https://github.com/TheorySwampland/ising-model/commit/b4f213f7167015cd4c1fa2ab9bbfd185f052b34a) 已于 2026-10-09T14:31:18Z 使用实际 parent 09b72d80afc5896c0cdaf5c8d82509468373d1f0、expected-head 与 force:false 一次成功更新远端 main；tree 为 895f8cb6706fe089ba42136ac3ca87518e5678a8。随后于 2026-10-09 14:32:37 UTC 完成不可变回读。

14 个改变文件的全部 UTF8 正文与 blob 均精确匹配；其中 9 个新增，零删除、零目录外叶变化。完整父子树 15,430→15,439 项的 SHA／type／mode 逐项核对，差异精确限于本 unit 的预期文件及7个必要祖先 tree。内容 parent 保留 P50 回执以来其他 unit 的 378 项叶变化。新 own subtree 为 9568e1f4d5df0591a7d0a82210cdddab978d5032，1,435 个 canonical 文件相对该提交再打包为零差异。

四件冻结作者目标与最终非作者审稿／账本均按原字节保留。历史 pending、读取范围和来源归属不改写。采用仅限本批53组新独审核定的 FPC 留色点命中子费用、PRJ 物理共同子测度与单次普通预算 L1 比较。零留色核、完整逆评分、投影超额和 nonattachment 仍未付清；P52 后续工作没有自动采用。

当前回执只记录上述已经发生的内容发布和核验，自身承载提交与回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-path-retention-and-projected-attachment-2026-10-09.json)。原始 O1–O5 全部开放。


## 7. P51 回执之后的实际接续记录

此节仅记录后续已发生事实与尚未完成的步骤，不采纳 P52/P53 新数学结论。P51 的冻结正文、来源、完整独审和注册结论均保持原状。

P51 回执 [c689fbf6](https://github.com/TheorySwampland/ising-model/commit/c689fbf6fd52e248f6957b743cfca9bd8c42d070) 已于 2026-10-09T14:34:27Z 提交，parent 为本批内容 b4f213f7。2026-10-09 14:35:22 UTC 完成4个改变文件的全部 UTF8/blob 回读、完整15,439项父子树 SHA/type/mode 检查，以及1,435个本 unit 文件的零差异再打包。此前内容与回执的 expected-head、force=false 更新均一次成功。

之后执行服务返回 409 environment_offline / Environment is not connected。P52 最终审稿的首次写入和最后最小只读探测均在创建进程前失败，没有发生新终审文件的保存或保存后回读。GitHub 连接仍可使用；这次接续记录通过该连接保存。此为执行环境故障，不是审批拒绝。

### P52：四件作者冻结稿仍待完成交付和采纳

| 目标 | 字节 / LF | Git blob |
|---|---:|---|
| AGG 正文 | 20084 / 298 | 6b406edb0f885bc52b9c1c5d5dc4689eb9c6d4a4 |
| AGG 来源账本 | 28477 / 471 | 822f05d20f1cb8f593063a0a39b6232874f71ee3 |
| EXL 正文 | 17600 / 286 | c8dd2339027baa209a0bcf6a3347c1524606ba6b |
| EXL 来源账本 | 26512 / 557 | 82c8f874551b45674c7d971f05acfcf7093458ec |

这些稿件在环境故障前已成功写入并由作者冻结，后来通过独立审稿者最后一次成功身份核对；本记录没有把它们重构成已发布证明。完整文件名、SHA256、实际读取范围和两件已冻结第一对准备记录都在机器回执的新接续字段中。

AGG 对真实第一色全部计数的精确汇总保留正确 heavy 总电流律，完整归一化只还原原正输入质量；其零核质量和密度正超额仍未支付。EXL 的作者稿给出低连接区域与高连接区域插入 \(\omega\) 的单次普通预算分解，并把未付量局部化到近乎必然连接区域；剩余真实条件核及全时钟占用没有趋零估计。

独立审稿者已完成四件目标的完整本人阅读和50组分析（AGG22、EXL25、共同3），在所声明范围内未报告具体数学阻断。但三件最终审稿交付尚未保存、全文回读或冻结，不能计为最终审稿票。root 已全读 AGG 正文298行；AGG账本及EXL两件的完整本人阅读仍待完成。P52 没有注册或采纳新 claim。

### P53：保存完整未审初始侧草稿

通过可用的 GitHub 接口，从作者已完成的新缓存保存了360行、25099字节的初始侧草稿，blob 为 ece6c0daaefea9a6fe8baeb1cc433bf931bf21fd，SHA256 为 e29adeede8101d6e13d760b5b7e6715191fb98d0e713db721ca33a2f1e757309。root 已全文回读并核对身份；原文连同其精确来源记录保存在机器回执的接续字段中。它是新作者稿的原文存档，尚未成为注册结论；已另外安排针对该稿的新完整独审。

这份草稿把 SIE 实际选定尺度上的有界初始事件接回原 CR crossing 质量，推导无需初始 IP-H 的 \(n_A\) 正下界和条件信息对数下界；另给出原宏观目标 \(G_0\le C_\vartheta\delta_R\) 的比较，使全部旧 \(\gamma<1\) 参数的标记条件成立。它保留原四 Gaussian 标记、proper stopped law、原第二色和全部查询计数。选定尺度集尚未证明与任意 Gaussianizing 序列相交，后段原费用也未支付。

只读 LH 的后续作者比较则确认：附加于已存在完成记录的辅助命中核，尚不能支付 EXL 所需的共享真实第一色条件核。这项比较没有注册成新的付款结论。

### 恢复和接续顺序

先重新只读当前远端 main，核对本 unit 及其他 unit 的新变动。离线前本地报告和回执不包含此后通过 GitHub 保存的接续字段，不得直接覆盖当前远端。只有重新核实 P52 四件作者稿及准备记录仍存在且符合精确身份，才继续缺少的本人阅读、最终审稿保存／回读／冻结、结构核验及自然研究批次提交；不假定任何未发布字节仍可读取。

本次只补充现有报告与机器回执，不改数学原稿、旧审稿、注册表、依赖关系或文件清单。原 uv 检查仍是其注明时间的 P51 检查；环境离线期间没有声称重新运行本地 checker 或零差异打包。新接续提交自身的完整正文、blob和整棵父子树将在实际更新后另行核验，不预填未来结果。原始 O1–O5 全部开放。

## 8. P53：有界初始扇区的原始 crossing 信息费用（新审已完成）

本节是在第7节实际检查点之后形成的新记录。P53 的一个完整作者目标（含来源账，共360 LF）已经取得新的完整非作者审稿：**36个分析组全部 PASS，无必改项或未决稿内数学问题**。Root 已全文阅读作者稿及320、1208、158 LF三件冻结审阅记录，并在2026-10-09 15:27:17 UTC接受其下述限定数学范围。作者不提供独立票；他 unit 的旧审稿也不计作本次新票。

完整作者原文仍保存在本报告 JSON 的第7节原始档案中；本次新增三件审阅全文、逐件字节身份、root 实际阅读范围和来源比较。冻结稿中的历史“待审”“仅缓存”措辞保留，其后发生的审阅和传输由后来的记录说明。**P52 的未保存终审仍未完成，不能从 P53 的通过推得 P52 通过。**

执行环境仍离线，本批只更新原有这两件 output 文件。计划、文件集合和生成索引的正式整合仍等待 ENTRY.md 所要求的实际文件物化与维护检查；这里没有把远端树清单当作该检查，也没有声称运行了本地数学程序。

### 8.1 已证明的原始测度比较

模型、源和归一化保持原样：临界自由、零场、最近邻三维 Ising；完整 Gaussian 权重 \(w_R(z)=e^{-|z|^2/(2R^2)}\)，\(V_R=E M_R^2\)，\(\delta_R=(3V_R^2-E M_R^4)/(2V_R^2)\)。四个物理标记仍按原来的两个独立有序对先验取样，重复标记保留。初始有限源测度是 \(\Gamma_R=\xi_R P_{U,R}\)，总质量 \(3-2\delta_R\)，没有重新归一化成概率。

对实际初始事件 \(A\)，若其上 \(\xi_R\le K_A<\infty\)，记
\[
 e_A=E_{P_{U,R}}[(\xi_R-1)1_A].
\]
使用旧 CR 的同一观察规则：先判 crossing（包括初始和到达终止时），再判原终止，随后在下一次回答前判 prospective covariance guard；造成 crossing 的回答及 overshoot 都保留。若 crossing 的实际第一源质量为 \(n_A\)，则
\[
 n_A\ge e_A-\Lambda\delta_R
       \left(1+\frac1{1-\rho}\right).
\]
只要 \(n_A>0\)，其初始标记熵由 \(K_A/n_A\) 控制。减去的只是有限的初始熵；历史条件熵可以为无穷，证明没有作无穷减无穷。

在同一原始 \(P\)、同一完整记录上，实际 predictable Bernoulli KL 费用满足
\[
 \mathcal C_A^\nu
 =E_P\!\left[1_A\sum_{k<\nu}R_{1,k}
              d_{\rm Ber}(\widehat p_k\Vert p_k)\right]
 \ge n_A\log(\Lambda/K_A)-\Gamma_R(A)\log2.
\]
cross/failure 分解只付有限的二元标记熵，零质量分支不归一化。此式没有把另一个 current 实验的费用代入原始费用。

### 8.2 同一个 SIE 尺度集上的具体后果

沿用 SD/SIE 已建立的同一个实际尺度集 \(\mathscr E=\mathcal E_{1/2}\)，其下对数密度至少 \(1/5\)。SIE 的固定宏观初始事件
\[
 A_R=\Omega_R\cap\{\xi_R-1\ge d/2\}
\]
满足 \(\xi_R\le K_\xi\) 及 \(e_{A_R}\ge d/2\)，其中 \(d,K_\xi\) 固定。于是旧参数 \(\Lambda_R=\delta_R^{-\theta}\)、\(0<\theta<1\)，在该尺度集上的充分小正缺陷处给出
\[
 n_{A_R}\ge d/4,\qquad
 \mathcal C_{A_R}^\nu
 \ge\theta n_{A_R}\log(1/\delta_R)-3\log(2K_\xi).
\]
这是一个有明确尺度域的原始信息费用下界，并未证明该尺度集内存在缺陷趋零序列。

另一个实际初始比较使用已有 GN9 的全实数结论
\[
 q_*(R)=\lambda_R^2/V_R\le8\delta_R,\qquad
 \lambda_R=\sum_z w_R(z)G(z).
\]
由 MMS 及完整 Gaussian 求和，在固定宏观间距 \(|x-y|_\infty>\vartheta R\) 上，
\[
 G(x-y)\le C_\vartheta q_*(R)\le C_\vartheta\delta_R.
\]
因此对旧 FD 的每个固定允许指数
\(\gamma=\alpha+\theta/2<1\)，充分小缺陷时都满足其严格初始标记测试
\(G(x-y)<\delta_R^\gamma\)。后续 prefix source 测试仍须按其自身证明处理，初始比较不代替后续测试。

### 8.3 归属与后来只读核对

本批不把已有机制重新申报为本 unit 独有贡献。来源、假设和证明决定采用范围：

| 已有成果 | 实际作用与范围 |
|---|---|
| SD / SIE | 同一严格记录尺度集、宏观初始事件和有界正 excess；来源事件未改名为 crossing 质量。 |
| GN9 / MMS | 原始完整 Gaussian 的 \(q_*\le8\delta\) 与宏观两点控制所需比较。GN9 不是 P53 的新机制。 |
| CR / IH / UF / KS | 原始 proper stopped density、原始 crossing/guard、正常终止及 entropy chain；保留各自临界极限与来源范围。 |
| SUI（3.3.3，已发表） | 同一 \(\mathcal E_{1/2}\) 上整个初始先验的每个固定 \(1<p<6/5\) 矩界，是已有的更强全先验初始控制替代。P53 不声称首次或唯一去掉 H 型初始假设。 |
| SNC-v2（3.3.3，后来只读核对） | 已给有界初始扇区的原始 late bounded-response/LH 下界；其 SNC14 明确保留 FD 高 \(G_0\) 标记丢弃项。与本稿初始界的组合属于后续单独工作。 |

Root 在发布前全文读了 SUI 252 LF及其107 LF审稿、SNC-v2 177 LF及其79 LF审稿。SUI 的两行发布 wrapper 剥离后与其审稿所绑定的250 LF冻结作者稿逐字同身份。另直接读了 ADC v4 Appendix A.3 的轴向谱表示及其所展示的有限管证明，只取单点 transverse test。新读来源用于明确归属和后续接口，没有改写 P53 冻结稿或把这些旧审稿增加为 P53 的独立票。

- [SUI 主稿及明确的尺度、矩范围](https://github.com/TheorySwampland/ising-model/blob/1c3a6cbe255be6c3823fcbd6295b958ee398ffc3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/initial-gaussian-likelihood-moments-on-positive-density-scales.md)
- [SNC-v2 及其原始有界响应接口](https://github.com/TheorySwampland/ising-model/blob/2468e9062e999a97f9db1f9009a05db08338ca61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/selected-initial-excess-and-original-late-cost.md)
- [ADC v4 的所用原始输入](https://arxiv.org/html/1912.07973v4)
- [DCT v3 的临界有限集输入](https://arxiv.org/pdf/1502.03050v3)

### 8.4 剩余原始缺口与本次保存范围

正的下对数密度不保证任意实际缺陷趋零序列进入 \(\mathscr E\)。本批也没有付掉原始晚期 KL、完整 bounded-response、物理 projected density excess 或 source-bearing exterior 费用；它更没有构造固定纯幂、全部实数网格的唯一非高斯共形场。**O1、O2、O3、O4、O5 全部保持 OPEN。**

原始 NS stopped capture/source-response 继续作为唯一主路，固定 \(L\)、不变参照的原平面 fine-count KL 继续作为唯一不同 challenger。P54 的尺度转移和 P55 的有限查询费用在各自新审通过前均不在本节提前采用。

此前实际检查点已发布为 [13f43115](https://github.com/TheorySwampland/ising-model/commit/13f43115dbbd07afcdcc68eaa1a04f1192674067)，其两件全文、blob及完整父子树于15:05:24 UTC核准。该真实回执已经纳入本次 JSON。当前预发布只读核对以c1ecca5b为父状态：本 unit 的1435件正式文件仍与该检查点相同，之后472项 peer 叶变化保持在新父树中。此次拟写范围仍恰为本 output 的 MD/JSON 两件；新提交的实际回读结果只在操作发生并核验后记录。

## 9. P54：同一实际末次记录区间的四次幂缺陷比较

P54 最终 v3（276 LF，含来源账）已完成**一个完整非作者新审、28个分析组全部 PASS**。Root 已全文读最终作者稿、268 LF审稿、822 LF审阅账和186 LF最终身份记录，在2026-10-09 15:42:10 UTC接受其限定标量范围。本 JSON 保存两版作者原文及全部三件新审原文；先前 v2 与所有冻结历史措辞保持原样。

### 9.1 实际记录结构给出的比较

继续使用同一个 \(\mathscr E=\mathcal E_{1/2}\)。令
\[
 h_j=\log_2\Xi(2^j)-j/2,\qquad
 \Xi(r)=\sum_z e^{-|z|^2/(4r^2)}G(z).
\]
若充分大的 \(R\notin\mathscr E\)，取 \(j=\lfloor\log_2R\rfloor\)，令 \(i=i(R)\) 为不超过 \(j\) 的最后一个**严格**记录。则对整个实际上一记录区间 \(s\in[2^i,2^{i+1})\)，
\[
 V_s\ge c(s/R)^{7/2}V_R,\qquad
 \boxed{\ \delta_s\le C(R/s)^4\delta_R.\ }
\]
证明保留真实记录索引与半开端点：\(h_i\ge h_j\) 给出 \(\Xi\) 的 \(1/2\) 次幂比较；原始方差另带体积三次幂。方差比较平方后是七次幂，再由完整四点共同平移求和扣回分子三次幂，得到四。后来与最大值相等的点没有被提升成新的严格记录。已经属于 \(\mathscr E\) 的 \(R\) 无需作这次反向转移。

### 9.2 已有结果的归属与未付尺度缺口

常数一的全正实数方差六次幂、缺陷十二次幂、四点共同平移分子三次幂以及一般反向九/七次幂，均已由 **3.3.5 的 GW4、GW10–14** 给出；P54 v3 明确按已有机制重证。其一般窗口/记录缺口问题也已有 GW15–19 的表述。Root 直接读了所用短证明、归一化和对应审稿范围；最终新审另完成了 GW 主稿1018 LF及旧审稿189 LF全读。各自阅读范围分别记账，旧 GW 的 PASS 不计作 P54 新票。

- [GW 原证明与明确的原始尺度域](https://github.com/TheorySwampland/ising-model/blob/2b1af5fde9312997a3d5032061f80518014943d8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/growing-scale-defect-propagation.md)
- [GW 原审稿及所绑定的 v2](https://github.com/TheorySwampland/ising-model/blob/2b1af5fde9312997a3d5032061f80518014943d8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-growing-scale-defect-propagation.md)

由本稿使用的线性下增长与二次上增长，目前只得到
\[
 2^{i(R)}\ge cR^{1/3}.
\]
它保证上一记录尺度最终也趋于无穷，却只把缺陷上界变成 \(CR^{8/3}\delta_R\)，不能由 \(\delta_R\to0\) 推出该上界趋零。

更精确地，对固定诊断窗口，
\[
 \mathscr E\cap[R\delta_R^{1/8},R]\ne\varnothing
 \quad\Longleftrightarrow\quad
 R\delta_R^{1/8}<2^{i(R)+1}.
\]
等号不够，因为记录区间右端不包含在内。若该交集实际非空，同一上一记录区间可取到 \(\delta_s\le C\sqrt{\delta_R}\)。仍未付掉的量是
\[
 \delta_R\left(\frac{R}{2^{i(R)}}\right)^4.
\]
本稿没有证明它沿任意实际缺陷趋零序列趋零，也没有把它增加为原问题的新假设。不同尺度的条件 current 历史、第二源、查询整数 counts 与完成核始终没有相互替换。

### 9.3 主路回到原始费用

P53/P54 所得是选定尺度上的初始信息比较和标量转移界。接下来的工作继续针对原始 \(P/\mathsf H\) 的物理 attachment 与 retained-response 费用，尤其查询索引已大、Gaussian 加权时钟仍小的中段；进一步初始矩、标量构造或另选尺度集不能代替这个付款。P55、P56 在本节仍未提前采用。

P53 的实际提交 [ab0810cb](https://github.com/TheorySwampland/ising-model/commit/ab0810cb7fc809063e09eac4687c1f383a82cbab) 已于15:38:16 UTC完成两文件全文和完整父子树核验，472项并发 peer 叶改动全部保留；其真实回执现在已纳入 JSON。本批仍仅使用原有两件 output，正式索引整合等待实际文件维护门恢复。**O1–O5 全部保持 OPEN。**

## 10. P55：实际完整 current 上的有限查询付款

P55 的作者正文423 LF和来源账837 LF，已完成**一次针对两件完整目标的独立新审，42个分析组全部 PASS**，没有本范围内必需的数学修订。Root 全文读完作者两件、353 LF审稿、874 LF审阅账和278 LF最终身份记录，于2026-10-09 16:04:16 UTC接受以下限定结论。配套 JSON 的本节记录保存这五件完整冻结原文；历史“当时待审/未传输”措辞没有回写。

### 10.1 同一个实际完成样本给出的有限段界

保留原始 critical free Ising law、四个有序完整 Gaussian 标记、CR停止规则和实际末次许可答案。写
\[
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\},\qquad
 J_{0,R}\le3,\quad \ell_R\le\delta_R,\quad t=\tanh\beta_c.
\]
对同一固定尺度的任意有限 \(\Lambda>1\)、整数 \(L\ge0\)、确定整数 \(J\ge0\)，
\[
 \begin{aligned}
 \mathcal C_{\rm attach}^{<J},\ \mathcal R^{\omega,<J}
 &\le\min\{J_{0,R},J\Lambda b_R(L)\},\\
 \mathcal K_{\rm conn}^{<J}
 &\le\min\{J_{0,R},J\Lambda b_R(L)+t^{-2}\ell_R\}.
 \end{aligned}
\]
这里是三个已经定义的物理费用；\(\mathcal K_{\rm conn}=\mathsf H_R(cf)\) 中的 \(cf\) 仍是两个条件概率的乘积，不能解释为同一 pair 同时连接和不连接。

关键是先在完整原始 current 上使用
\[
 h_\lambda=L_kq_{\rm op}(1-r),\qquad
 \rho=\frac{(1-r)\omega}{\varpi},\qquad
 h_\lambda\frac{\omega}{\varpi}=L_kq_{\rm op}\rho,\quad0\le\rho\le1,
\]
并保留零分支约定。然后才把各合法前缀及实际 heavy 答案还原到同一个完整样本。条件完成核始终是
\[
 \Pi_\lambda^{\rm orig}
 =\sum_{\epsilon=0}^1p_\epsilon^{(2)}
 Q_{\lambda,\eta,\epsilon}\otimes
 P_D^A\otimes P_D^{S_2\triangle\epsilon\partial e}.
\]
\(Q_{\lambda,\eta,\epsilon}\) 保留全部已查询边的真实奇偶条件整数幅度，包括正的偶数计数；后续记录由这些同一 current 产生。辅助的 \(P_D^C\) 只用于测试，并未取代真正第二色。

每次被测试的第一色路径都已把一个原始 rooted source 接到目标球，故其条件命中核满足
\[
 0\le \mathfrak t_\lambda(n_1)
 \le1_{\{\operatorname{dist}_\infty(\{x,y\},K)\le L\}} .
\]
在完整样本上，\(k<J\) 最多只有 \(J\) 项，且许可查询前 \(L_k\le\Lambda\)。这给出 \(J\Lambda b_R(L)\)。没有把实际损失 \(h_k\) 在未来事件中替换为其可预测补偿量，也没有要求平均查询寿命有限。

连接项另用一次普通损失：保留全部源因子后，
\[
 M^0\le g_D(A)^2\,{\rm CEX},\qquad
 g_D(A)\le s/t,\qquad
 \mathcal W_\lambda M^0\le t^{-2}\,d{\rm Loss}_\lambda .
\]
由 \((c-\omega)_+\le z\) 才得到上面的 \(t^{-2}\ell_R\) 修正。两个彼此独立的上界合成 minimum；并未断言“attachment 加修正”本身小于 \(J_{0,R}\)。

### 10.2 一个明确增长的查询段与既有时钟尾

保持旧的 \(L_\delta=O(\log(1/\delta_R))\)、\(\Lambda_R=\delta_R^{-\theta}\)，其中原参数满足 \(0<\theta<1\)。对任意固定
\[
 0<a<1-\theta,\qquad J_R=\lfloor\delta_R^{-a}\rfloor,
\]
上述早段误差为
\[
 O\!\left(\delta_R^{1-\theta-a}\log^3(1/\delta_R)\right),
\]
连接项再加 \(t^{-2}\delta_R\)。它们沿一条**实际指定**的正缺陷趋零族趋零；本批没有构造这样的族，也没有给旧 SSW 的定性窗口补上一个未证明的速度。

3.3.4 的既有 LC14 在同一个实验上给出晚时钟界。其尺度和时钟准确为
\[
 \lambda_R=\sum_z w_R(z)G(0,z),\qquad
 \mathcal A_k=\sum_{j<k,\ j<T}w_R(z_j).
\]
对三个费用，\(\mathcal A_k>B\lambda_R\) 的部分各不超过
\[
 \min\{c_R,2160/B^2\}.
\]
这里分别应用于有界原始 score \(m\omega f\)、\(mcf\)、\(m e^\omega\)。最后一个是物理正部密度在实际第一色上的精确条件平均，满足 \(0\le e^\omega\le1\)；并非把可能无界的物理密度直接塞入 LC。

所以三个费用均可分成已付的 \(k<J_R\)、已付的大时钟尾，以及仍未付的
\[
 \boxed{\quad k\ge J_R,\qquad \mathcal A_k\le B\lambda_R.\quad}
\]
等号留在中段。中段继续带完整 \(\mathcal W_\lambda\mathsf P\)、\(s_2/s'\)、\(\rho c\mathfrak t_\lambda\)、真实第二源和删边图。它等于有界损失平均而有限，并不因此趋零；时钟上界也不自动给出所需的查询次数上界。

### 10.3 来源核对与接下来的实际问题

PAK 已有 allocation fraction 和无限累计未付的说明；SAG 已有带源归一化的普通损失修正；PRJ 已有相同物理第一色投影；GN/CGN 已有真实目标邻域和 Gaussian 校准；LC 已有时钟尾机制。P55 的新增范围是把这些系数还原到实际完整样本后所得的确定有限查询付款及其明确增长窗口。旧审阅票均未计入这一次新审。

本批也完成了对并发成果的有界只读核对。Root 亲自全文读了以下四件，共675 LF，逐件绑定1fb99908的不可变版本：

- [3.3.3 SRP-v2：同一选择集的保留前缀](https://github.com/TheorySwampland/ising-model/blob/1fb99908b04c69c68ff083776abdfa4c26db736d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/selected-scale-high-correlation-and-retained-prefixes.md)及其[完整审稿](https://github.com/TheorySwampland/ising-model/blob/1fb99908b04c69c68ff083776abdfa4c26db736d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-selected-scale-high-correlation-and-retained-prefixes.md)。
- [3.3.4 加权首次命中与窗口覆盖](https://github.com/TheorySwampland/ising-model/blob/1fb99908b04c69c68ff083776abdfa4c26db736d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/weighted-first-hit-and-window-coverage.md)及其[完整审稿](https://github.com/TheorySwampland/ising-model/blob/1fb99908b04c69c68ff083776abdfa4c26db736d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-weighted-first-hit-and-window-coverage.md)。

SRP 已在同一 SD 选择集和同一 SIE 有界初始事件上支付 SNC 留下的 mark-mask 费用，并给出保留响应、辅助最小命中及既有时钟/空间定位。此前 BRM381 候选中的主要保留窗口推论由此已有来源，本 unit 不再把它冻结、送审或提交为新的 P56 定理。SRP 明确保留额外 Far 条件的费用，也没有把辅助 \(I_\chi/LH\) 的正质量识别为这里的物理 attachment 或 native 正下界。

3.3.4 的加权首次命中式保留 \(\theta_k=L_k/\mathcal R_{k\wedge\nu}\)，其关键首次命中输入 HC7 仍未证明。已付源平方项不能直接消去低源相关部分；固定 H 族上的数值障碍只排除一种粗上界证书。其 APC 覆盖结论同样只限已有确定分离窗口，不是否定原始付款问题。

接下来的研究继续控制上框中的实际费用，检验保持原始完成测度的逐查询耦合和 remaining-current 几何。新探索尚未形成被采用的定理。原始 NS stopped capture/source-response 仍为唯一主路，固定 \(L\)、不变参照的原平面 fine-count KL 仍为唯一不同 challenger；**O1–O5 全部保持 OPEN。**

P54 的实际提交 [77453009](https://github.com/TheorySwampland/ising-model/commit/774530093802677e08d492c5ec25f0545c382bdd) 已于15:48:44 UTC核准两文件全文及完整父子树；166项并发 peer 叶变化全部保留。该实际回执现已纳入 JSON。本批继续只更新原有两件 output；执行环境仍离线，实际文件维护门尚未运行，正式文件集/计划索引整合保持待办。P52 未交付的作者目标与旧审查也仍未被采用。

## 11. P56：原目标边界的分裂费用（2026-10-11 接续）

本批完成了 P56 冻结作者稿的重新接收、全新独立审读与数学采纳。**原始 O1–O5 仍全部 OPEN。** 新结果控制原始第一流的一个明确子费用，覆盖所有查询索引，也覆盖 P55 留下的中间窗口。

### 11.1 本次接续的真实远端依据

重新只读核对的 main 为 `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`；当前 research 有 14 个 unit。本 unit 的完整树仍为 P55 已核验的 `21a10c8b0370feba978ba7edcfcf1296fa7509e3`，1435 个现有文件没有同 unit 并发变化。新的 AGENTS 已完整读取，AGENTS2 正文未读。

P55 实际提交是 `3ba6a794ada0b0ca4f7342f55b126a457983c55d`，时间 2026-10-09T16:08:48Z，父提交 `5417fc26bbf62d00ee62cd27e5f18d907f45f847`。本次重新取回该提交元数据与当前两件完整输出，确认其真实身份。其先前已经观察到的两文件提交及完整验证回执，连同本次新读范围，归入 JSON 的 `p56_reviewed_research_delivery.previous_actual_publication`；未把历史验证动作重新标为本次运行。

P56 的两件原作者对象可从实际 Git blobs 原样取回。旧会话报告过的三件审稿对象本次均返回 404，旧缓存也不可取；旧 PASS 消息不计作审稿证据，没有重造丢失正文。新 reviewer 对相同作者原文从头审读，形成三件全新的审稿全文和身份账。

### 11.2 实际审读与不变的作者原文

| 对象 | UTF-8 字节 | LF | 实际 Git blob |
|---|---:|---:|---|
| 作者正文，BSP1–BSP21 | 29962 | 390 | `9c8df07389d996e318dc113b8d3bfd1679980ec1` |
| 作者来源账 | 22633 | 296 | `1bfdc58740f4b2e32fb27af3aaa054851909ebf9` |
| 新非作者完整审稿 | 32561 | 389 | `080d1bebfa1851055f3dd45df8994b23e3e80f29` |
| 新审稿逐项账 | 39018 | 840 | `33c6de23ff9725366fec458478d7e0957cedb0f5` |
| 新最终身份回执 | 6776 | 197 | `6e503544aafda3181526c38cc9754e520ad65311` |

五件全文均为 0 CR、保留末尾 LF，完整 raw 与 SHA256 归档在配套 JSON 的本批字段。root 本次重新逐行读完全部五件，在 2026-10-11 22:36:14 UTC 接收。新 reviewer 为 `/root/p56_recovery_nonauthor_review`：两个作者目标、40 个检查组 PASS、**一票**独立审读；root 与原两位贡献者仍为作者，不另计票。

作者稿里的历史 pending 与传输前状态原样保留。后来的审稿、真实传输和当前采纳记录分别提供，不回写历史原文。新审稿三件经一次授权的 unattached tree 传递，root 独立全量回读其 blobs，并核准完整 root/research 边界与 own 递归树：恰三个新传递叶、零旧叶修改、零外部子树变化；这一步没有 commit 或 ref 更新。

### 11.3 支付的是原始两侧目标分裂子费

保留 P55 的原始物理测度、同一个实际 heavy 回答、完整真实第二流及所有已查询整数计数。设
\[
a_\beta=1-\operatorname{sech}\beta_c>0,\qquad t=\tanh\beta_c.
\]
\(\mathsf T_{2,k}\) 表示：在删掉当前边后的**第一流正支撑**中，\(u,v\) 分属两块，且两块都与原目标球并集 \(Q_L(x)\cup Q_L(y)\) 相交。两块可以碰到同一个球；这个测试不改变查询规则。

对原有三个物理费用，同时得到精确正计数比较
\[
\mathcal X^+
 =\mathcal X^{(\eta=1)}
   +a_\beta\mathcal X^{(\eta=0)}
 \ge a_\beta\mathcal X.
\]
这里密度与 \(\mathsf T_2\) 不依赖当前边的幅度，所以可以先积分这个幅度。正费用又迫使删边后的第一流 \(u,v\) 不连通；正计数部分因此就是**剩余第一流正支撑**的物理桥边部分。删除物理边时移除它的全部整数副本，不把这一桥性质误推到恢复所有旧查询边后的图。

在恢复同一个完整原样本之后，固定
\[
 Z_L^K
 =\bigl(\partial_{\rm in}Q_L(x)\cup
         \partial_{\rm in}Q_L(y)\bigr)\cap K,
\]
其中 \(K\) 仍由原始两流生成。每个 Far 且发生两侧目标分裂的正计数查询，都使有限集合 \(Z_L^K\) 在剩余第一流中的连通类数增加一。故全历史计数至多 \((|Z_L^K|-1)_+\)，不需要平均查询寿命。

顺序是证明的关键：先对不含当前幅度的测试积分，再恢复原完成律，最后按完整样本固定 \(Z_L^K\)。这个未来集合没有被当作可预测条件，也没有在幅度积分时被错误地固定。

GN 已有的原 \(K\) 单点访问恒等式与全 Gaussian 校准给出
\[
 E|Z_L^K|\le (48L^2+4)q_*,
 \qquad q_*=\lambda_R^2/V_R\le8\delta_R,
 \qquad L\in\mathbb Z,\ L\ge1.
\]
目标对与原生成样本独立；没有假设两个目标坐标互相独立。于是对任意原可预测 \(0\le b\le1\)，
\[
\boxed{\begin{aligned}
 \mathcal C^{(2)}(b),\ \mathcal R^{\omega,(2)}(b)
 &\le a_\beta^{-1}\Lambda(48L^2+4)q_*,\\
 \mathcal K^{(2)}(b)
 &\le a_\beta^{-1}\Lambda(48L^2+4)q_*+t^{-2}\ell_R .
\end{aligned}}
\]
普通损失只计一次，且没有乘 \(a_\beta^{-1}\)。\(L=0\) 时边界项改为 \(2q_*\)；各费还可与原总质量 \(J_0\le3\) 取最小值。

保持既有 \(L_\delta=\lfloor\gamma\log(1/\delta_R)/(12|\log t|)\rfloor\)、\(\Lambda=\delta_R^{-\theta}\)、\(0<\theta<1\)，该上界在任何给定的正缺陷塌缩族上为
\[
 O\!\left(\delta_R^{1-\theta}\log^2(1/\delta_R)\right)
   +t^{-2}\ell_R=o(1).
\]
这一论证不构造塌缩族，也不改变半径、cap、停止或源法则。

### 11.4 保留下来的原始缺口

有限源分量的奇偶性同时证明：每个正费用查询前后，旧源和新源都已由真实第一流连到目标球。因此 Boolean 源附着 \(Y_k\) 在这些查询上满足 \(Y_k=Y_{k+1}=1\)。这只定位这一 Boolean 量的支撑，不否定其他可能的势能论证。

未支付的 BSP21 仍是原中间窗口内 \(\mathsf T_2^c\) 上的真实费用。其完整系数保留四个 Gaussian 权、\(\zeta_{F+e}^2\)、\(s_2/s'\)、原 \(G_0L_km_\lambda|\mathfrak d|\)、连接概率 \(c\) 与 \(\varpi^{-1}\) 条件积分。至多一个查询端的第一流分量碰球时，或者见证位于 \(U\) 内另一第一流分量时，已付的目标划分计数不增加。其重复费用没有小量上界；没有声称这一补集或已付子集具有正质量。

### 11.5 同行归属、下一步与维护边界

只读接入发现，3.3.3 的 IRM 已完整覆盖先前未冻结的 corridor/retained-mark 构想，因此不把该构想作为新 P57 证明。CGL/CD/GN/本 unit CGN 的完整原样本 cap 与目标访问机制继续按原来源引用。新 Ising 3 的较强原模型结论正在按实际证明追溯；其有效的 DSS 矩阵输入和零场 raw-fourth 修复范围不会被误列成旧缺口。

下一作者批次研究 P55 密度对未知第一流的条件积分、真实完整第二流与第一流已查询计数上的可测接触，以及实际两流并支撑的分裂。这里尚未采纳 P57。主路线仍为原 NS stopped capture/source-response；唯一不同挑战路线仍为 fixed-L、原平面、参考测度不变的 fine-count KL。

本批继续只更新这两件已有输出，完整作者与新审稿原文均在 JSON 内。执行环境此前离线且没有观察到恢复，因此未运行本地一致性检查，未声称零重打包或正式 plan／文件集索引集成。所有同行与根目录保持只读，历史字段及旧 MD 前缀保持不变。

## 12. P57：真实第二流上的投影与并支撑分裂费用

本批采纳了 PJP1–PJP26 的两个明确增量：对真实第二流及已查询第一流计数作条件投影，支付其中可见的目标接触；再支付剩余真实两流并支撑中的双侧目标分裂。与 P56 的第一流分裂及 P55 的早段／晚时钟支付合并时，普通损失只使用一次。**原始三维非高斯共形标度极限及 O1–O5 仍全部 OPEN。**

### 12.1 当前远端与完整审读

P56 已实际提交于 [a9267e3553d208cf02e785578b6c74ebf267cee6](https://github.com/TheorySwampland/ising-model/commit/a9267e3553d208cf02e785578b6c74ebf267cee6)。该两文件提交的完整真实回执归入本批 JSON；此前的字段与文字原样保留。

本次完整 14-unit 只读摄入后，继续核对了 8284982b8cb7176ea2bd65167e7e32e64022c8e9 之前新出现的数学／完整审稿；提交准备时的最新远端边界为 3df166c47f986fbdf7bb29fec75be152fd57a14a。其他 unit 的新增提交均保留；本 unit 仍为已发布 P56 树 e84505280a79d5331ae5479c3723904266ea65d5，1435 个既有文件没有同 unit 并发改动。各项按实际阅读者、原件和读域记入 JSON；最新边界核对不冒充后来每项数学都已全文摄入，未把他人的阅读改记为 root 新独审。

P57 的作者正文 423 LF、来源账 521 LF、独审报告 151 LF、逐项审稿账 725 LF、最终身份回执 186 LF，五件实际原文均已完整取回并逐段阅读。root 于 2026-10-11 23:11:18 UTC 接收，正文和来源账保持冻结时每个字节不变。新独审为 /root/p56_recovery_nonauthor_review：两个作者目标、15 个检查组覆盖 PJP1–26、零必改项、**一票**新独立审读；root、旧共同推导者和本次作者仍为作者侧。

完整五件 raw、SHA256、实际 Git blob、作者／审稿角色及每次读域均嵌入本批 JSON。历史 pending 和传输前状态不被倒改；它们之后的实际审读、传递与采纳由独立记录说明。各次 unattached 传递均只涉及指定的本 unit 新对象，没有 commit 或 ref 更新；最终发布只修改现有两件输出。

### 12.2 支付可见接触，保留完整真实第二源

固定原 legal prefix 与实际 heavy 第一回答后，P55 的真实完成核可重排为
\[
 \Pi_\lambda^{\rm orig}
 =P_D^A\otimes\Upsilon_\lambda .
\]
第二因子包含完整真实第二流、它的真实第二回答混合，以及第一流在全部已查边和当前边上的整数计数。三个物理密度 \(d_C,d_K,d_E\) 只依赖 \(D\) 上尚未知的第一流，故
\[
 E_{\Pi_\lambda^{\rm orig}}
 [d_X\mid N_2,\ N_1|_{F_k\cup\{e_k\}}]
 =\bar d_{X,\lambda}\le1.
\]
这是上述数据上的条件平均界；没有把未平均的物理密度说成点态不超过 1。

令 \(\mathsf V_k\) 为原 roots 在
\[
 \operatorname{supp}_+(N_2)
 \ \cup\ \operatorname{supp}_+(N_1|_{F_k\cup\{e_k\}})
\]
中连接到 \(Q_L(x)\cup Q_L(y)\) 的事件。此图含原已查 odd genealogy，且是原完整两流支撑的子图，所以 \(\mathsf V_k\) 蕴含原生成组件 \(K\) 命中目标邻域。先作合法的条件投影，再用既有 CGN/CGL 完整样本 cap 和 GN 邻域界，得到全查询索引的
\[
 \mathcal C(\mathsf V),\
 \mathcal K(\mathsf V),\
 \mathcal R^\omega(\mathsf V)
 \le \Lambda b_R(L),\qquad
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
\]
这个子费用不需要普通修正项。未来第一流查询所揭示的信息依赖未知 \(D\) 上的第一流，不能放入这个条件投影的数据中。

### 12.3 真实并支撑分裂与一次普通损失

\(\mathsf T_{\Sigma,k}\) 表示删掉当前边后的真实 \(n_1+n_2\) 中，两个查询端不连通且各自的组件都碰到目标球并集。它使用实际第二源 \(T_\epsilon\)，并允许两组件碰同一个目标球。

固定两种实际奇偶回答后，当前两幅度之和为正的概率在 00 分支是
\[
 1-\operatorname{sech}^2\beta_c=t^2,
 \qquad t=\tanh\beta_c,
\]
其余分支是 1。先仅积分这两幅度，随后恢复原完整样本，最后固定目标内边界与原 \(K\) 的交集，才能按剩余并支撑中的有限连通类数收费。每个相关正计数桥边删除使该类数增一。于是
\[
 \mathcal C(\mathsf T_\Sigma),\
 \mathcal R^\omega(\mathsf T_\Sigma)
 \le t^{-2}\Lambda s_Lq_*,
 \quad q_*=\lambda_R^2/V_R\le8\delta_R,
 \quad
 s_L=\begin{cases}48L^2+4,&L\ge1,\\2,&L=0.\end{cases}
\]
这里 \(L\) 是原整数半径。条件投影没有被误用于依赖未知第一流的分裂事件；随机 \(K\) 也没有在幅度积分时被错误地固定。

与 P56 的第一流双侧分裂 \(\mathsf T_1\) 合并，设
\[
 \mathsf I=\mathsf V\cup\mathsf T_1\cup\mathsf T_\Sigma,\qquad
 \varepsilon_R(L)=\Lambda b_R(L)
 +(a_\beta^{-1}+t^{-2})\Lambda s_Lq_*,
 \quad a_\beta=1-\operatorname{sech}\beta_c .
\]
则
\[
 \mathcal C(\mathsf I),\ \mathcal R^\omega(\mathsf I)
 \le\varepsilon_R(L),\qquad
 \mathcal K(\mathsf I)\le\varepsilon_R(L)+t^{-2}\ell_R .
\]
各项还可与原总质量 \(J_{0,R}\le3\) 取最小值。三个事件可重叠；不要求第一流分裂与并支撑分裂互相包含。

进一步把早段 \(k<J\)、晚时钟 \(\mathcal A_k>B_{\rm clk}\lambda_R\)，以及中间窗口中的 \(\mathsf I\) 合成整个 Paid 区域。先支付整个区域上的 \(\mathcal C\)，再对它应用一次既有 \(\mathcal K-\mathcal C\) 比较，得到
\[
 \boxed{
 \mathcal K\le\mathcal K_{\rm rem}
 +J\Lambda b_R(L)+\min\{c_R,2160/B_{\rm clk}^2\}
 +\varepsilon_R(L)+t^{-2}\ell_R .}
\]
\(\mathcal K_{\rm rem}\) 是原中间窗口与 \(\mathsf I^c\) 的交集上的同一真实费用。上述切分没有改变原停止。保持已有对数半径、\(\Lambda=\delta_R^{-\theta}\)、\(J=\lfloor\delta_R^{-a}\rfloor\)、\(0<a<1-\theta\) 及 \(B_{\rm clk}\to\infty\)，误差在给定正缺陷塌缩族上趋零；可见项为 \(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\)，分裂项为相应的 \(\log^2\) 量级。没有构造这样的塌缩族。

### 12.4 后继工作保留的精确缺口

PJP25–26 的剩余式仍包含完整的四 Gaussian 权、原 heavy 系数、\(s_2/s'\)、真实第二回答混合、所有 queried counts，以及
\[
 f_{{\rm rem},\lambda}
 =\frac{1}{\varpi_\lambda}
 E_{\Pi_\lambda^{\rm orig}}
 [\mathfrak t_\lambda(n_1)\mathbf1_{\mathsf I_\lambda^c}].
\]
不能将它换成只对第一流平均的事件概率。不可见区域内的原根到目标路径需要未知第一流正边；可能只有一侧第一流组件碰球，也可能真实并支撑通过第二流连接两端，这些情形尚未得到小量支付。

冻结后，3.3.4 已发布并完整独审的 [PLR](https://github.com/TheorySwampland/ising-model/blob/8e916b8b1513238a9345c6706d15fd8a8243c99e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-attachment-low-response-tail.md) 提供另一项可直接接续的支付。它使用原 \(m\le r_0\le\chi\) 与 P55 的精确平均 score，证明每一种物理费用在首次 live \(\chi\le\eta\) 后的整个尾部至多 \(c_R\eta+\ell_R\le3\eta+\delta_R\)，允许源再出现。入口产生的前一回答仍保留。该结果属于 3.3.4；不倒填为 P57 冻结稿的证明前提，也不新增其祖先审票。后继待估对象因此集中在上述中间补集、且尚未首次进入低响应的区间。

随后发布的 3.3.4 NPR 已把 PLR 与 P56 第一流分裂的补集组合，并保留一次普通修正；这一组合归其原作者。其 DPL 也确实条件于完整真实第二流及 cell 外第一流整数，给出有限图受保护核心的方格附着与容量界，常数为 \(1-\operatorname{sech}J/(1+\tanh^2J)\)。两稿及两份完整独审已由 root 全文核对。DPL 没有任意未来物理得分或前缀占用的结论；P57 的具体增量是这里的物理密度投影、可见费用支付和实际并支撑分裂支付，没有对“观察真实第二流”这一宽泛做法提出独占新意。同行历史 pending 原稿头由其后来已发布的完整审稿与采纳记录说明。

另一项去重已确认：SD/FD 的 one-good prospective source 支付及其固定 both-weak 补集，本来已经进入本费用的 retained mask。再次添加同一源阈值不会产生新缩减，不把旧支付改记为新成果。3.3.3 新 MSB 的命中源子集 \(W\) 与本费用的全残余源 \(S\) 也不混同。

终端双真空条件分解与交换已作为作者侧探索核对；它们尚未提供命中条件下整笔物理费用的统一可积性，亦未支付稍后才变可见之前的等待费用。这些探索没有被采纳成新的支付定理。原始正捕获、全部源费用、同一极限场的非高斯性与完整共形协变仍未证明。

### 12.5 来源与维护边界

完整 14-unit 来源图、Ising 3 的实际经典场／热窗口证明及其已读祖先边界、DSS 有效矩阵输入、零场 raw-fourth 修复，以及新 EFNR、PLR、NPR、DPL、MSB、3.3.7 三组、3.3.8 五组和 3.3.9 四组推导的精确来源均在 JSON 中分别记账。同行的条件性全场或信息长度结论保留其条件；没有按 unit 地位给结论排序，没有修改任何同行文件。

本次仅追加这两件已有输出。执行环境仍无已观察到的恢复证据，未运行本地一致性检查，也未声称正式 plan／文件集索引已集成。完整冻结原文可从 JSON 取回。主路线继续是原 NS stopped capture/source-response；唯一不同挑战路线保持 fixed-L、原平面、参考测度不变的 fine-count KL。


## 13. P58 — 原物理命中费用中的有限正偶数补边

### 13.1 接续状态与冻结原文

本节接续已实际发布的 P57 提交 [1b38d4e](https://github.com/TheorySwampland/ising-model/commit/1b38d4ebb9f7b68b0d786e7058ede220de569afe)。P57 当时只修改本 unit 的两件已有输出；其完整实际提交、非强制 expected-head 更新与两件全文回读收据现另存于本 JSON 的 P58 记录，不修改 P57 冻结包中的历史 pending 文字。

P58 作者正文为 593 LF、47,113 bytes，来源账为 905 LF、50,669 bytes；两者于 2026-10-12 00:10:46 UTC 冻结。root 已从不可变 Git blob 重新取得全部原文并逐件核对身份、全文阅读；未从旧会话摘要重造冻结文本。作者为 root 与 current_other_units_intake，两人均无独立审票。

完整非作者审查已完成并由 root 全文核验后接受：最终采用 v2 scoped PASS，覆盖 PEF1–39、全部未编号论证和完整来源账；作者稿修补 0、未解决的范围内问题 0，一张连续独立审票。v1 审查文字曾将辅助根集合误写成单侧分量、混淆外部 source-allocation 因子与真实完成信息，并有条件化和符号定位不准确；root 指出后，审查者按原作者定义重核相关论证并修正。两份作者原文均未改变。JSON 完整保留未获最终接受的 v1 三件原文以及最终 v2 三件原文，修订不增算审票。最终原文为主审稿 347 LF、审计账 1,704 LF、身份收据 263 LF；root 已逐件全文阅读并核对实际 blob。scoped PASS 只接受这里明确写出的费用界与限序，不代表原目标已经解决。

这里仍只追加两件已有输出，完整作者稿和最终审稿原文嵌在 JSON 内。新 work／input 逻辑名是冻结包的检索标识，尚未新增为当前 main 的正式文件。当前 ENTRY、plan 与文件集索引的集成状态保持明确记录。

### 13.2 可以补哪些边，以及所付的是哪一笔费用

继续使用原临界三维自由零场模型、原 ordered Gaussian marks、原 NS 查询与停止、真实第二回答及全部已查询整数计数。辅助测试流的源仍是 \(C\)，真实第二流的源仍是 \(T_\epsilon\)，两者不互换。记
\[
 a_\beta=1-\operatorname{sech}\beta_c,\qquad
 \epsilon_{\rm split}=a_\beta^{-1}\Lambda s_Lq_*,
 \quad q_*=\lambda_R^2/V_R\le8\delta_R .
\]
这里 \(s_L=48L^2+4\)（\(L\ge1\)），\(s_0=2\)。第一流两端组件均碰到原目标球的分裂费用 \(\epsilon_{\rm split}\) 已由 P56 支付。

对任意固定有限边集 \(\Gamma\)，在第一流的全部外部整数计数及 \(\Gamma\) 奇偶值给定后，内部幅度有独立且分别归一化的奇／偶核。偶边为正的概率正是 \(a_\beta\)，奇边必为正。因此
\[
 \Pr(\forall f\in\Gamma,\ n_f>0
       \mid n_{\Gamma^c},\eta_\Gamma)
 =a_\beta^{\,\#\{f\in\Gamma:\eta_f=0\}}
 \ge a_\beta^{|\Gamma|}.
\]
这是对 CCL 已有临界有限 cell 外部条件核方法的具体应用。先完成固定有限计数的临界极限，再以单调类扩展到全部外部信息；没有给无限外部原子赋正概率，也没有把“零计数改成 2”的确定映射当成有统一似然比的换测度。

P58 的具体新比较固定一组至多 \(M\) 个候选补边集，每个至多 \(r_{\rm f}\) 条边。证书必须同时保留原辅助命中，并把第一流变成上述已付分裂。将原命中中存在至少一个合格证书的条件比例记为 \(g(n_1)\in[0,1]\)，则 PEF19–25 给出
\[
 \boxed{
 \mathcal C(bFg)
 \le M a_\beta^{-r_{\rm f}}\mathcal C(b\mathsf T_1)
 \le M a_\beta^{-r_{\rm f}}\epsilon_{\rm split},
 \qquad 0\le F\le1.}
\]
\(g\) 是原实际完成空间中的分数限制，内含原命中分母；辅助事件没有被改称真实第二流事件。原 \(\varpi^{-1}\)、四 Gaussian 权、\(s_2/s'\) 与外部 source-allocation 因子始终保留。

证明在每个外部条件纤维中先把原额外限制 \(F\) 与资格 guard 上界为 1，再使用全正幅度核。因此即使 \(F\) 依赖完整未来整数记录也适用；没有假设该记录或这些 guard 在补边后不变。偶数补边只保证原奇偶查询政策和相应 nominal 停止不变。超额费用用既有 \(\mathcal E\le\mathcal C\) 支付，\(\mathcal K-\mathcal C\) 的普通修正留到整块 paid 区域上只应用一次。

### 13.3 两组具体证书与固定尺度穷尽

从查询端点 \(u,v\) 出发的两条简单路径，允许零长度，**不限制路径终点**，总长至多 \(r\)，其候选数至多 \(2(r+1)5^r\)。只保留边都在原辅助并支撑内、补边后第一流发生双侧目标分裂的证书，便得到
\[
 \mathfrak B_{\rm path}(r)
 =2(r+1)(5/a_\beta)^r\epsilon_{\rm split}.
\]
不把终点预先要求为目标点，是为了允许短补边接上已经很长的第一流正支撑臂。

第二组只补一条边，候选池取 \(Q_P(u)\cup Q_P(v)\) 的关联边，故
\[
 \mathfrak B_{\rm pool}(P)
 \le12(2P+1)^3a_\beta^{-1}\epsilon_{\rm split}.
\]
半径 \(P\)、路径总长 \(r\) 与原目标半径 \(L\) 各有独立含义；没有相互替换，也没有假定两组资格独立。

PEF27a 进一步证明：**先固定 \(R\)**，再令 \(r\to\infty\)，路径族的原命中分数 \(g_r\) 增至 1，三种物理费用均满足
\[
 \mathcal X(1-g_r)\longrightarrow0,\qquad X=C,K,E.
\]
这里确实使用了 SG 的固定有限源双流组件有限性，而非三流或四流并支撑有限性。辅助双流分裂后，两根有限组件的源奇偶使它们分别含一个实际目标；沿这些有限路径补边就得到某个有限证书。

该极限没有给出对 \(R\) 一致的速度。因此它不能直接推出 \(r=c\log(1/\delta_R)\) 已覆盖几乎全部费用，更没有证明有统一正质量被新证书覆盖。

### 13.4 与原中间时段的精确组合

来源 \(A\) 距目标至多 \(L+q\) 的前缀 collar 记为 \(\mathsf N_q\)。其三种费用的界
\[
 \mathcal X(b\mathsf N_q)\le\Lambda b_R(L+q),
 \qquad b_R(s)=\min\{1,16(2s+3)^3\delta_R\},
\]
是 P57 已有根可达性、物理投影和实际 loss cap 的直接推论，明确不重记为新机制。正文还给出了同一真实第二流上的有限正偶补边比较，但该短路／图距离 cutoff 已被这条较强 collar 界覆盖。

令 \(b_{\rm pre}\) 保留原 \(k\ge J\)、中等查询时钟以及首次 live \(\chi\le\eta_0\) **之前**的窗口。入口产生的前一回答没有移入之后的低响应尾部。令 P57 的
\(\mathsf I=\mathsf V\cup\mathsf T_1\cup\mathsf T_\Sigma\)，\(g\) 为上述两组证书联合的原分数，则精确剩余限制是
\[
 F_{\rm rem}=b_{\rm pre}\mathbf1_{\mathsf I^c}
                  \mathbf1_{\mathsf N_q^c}(1-g),\qquad
 F_{\rm all}=1-F_{\rm rem}.
\]
PEF32–36 保持同一完成样本并证明
\[
 \begin{aligned}
 \mathfrak B_R={}&J\Lambda b_R(L)
   +\min\{c_R,2160/B_{\rm clk}^2\}
   +c_R\eta_0+\ell_R+\epsilon_R(L)\\
   &+\Lambda b_R(L+q)
    +\mathfrak B_{\rm path}(r)+\mathfrak B_{\rm pool}(P),\\
 \mathcal C(F_{\rm all}),\mathcal E(F_{\rm all})
   &\le\min\{J_{0,R},\mathfrak B_R\},\\
 \mathcal K(F_{\rm all})
   &\le\min\{J_{0,R},\mathfrak B_R+t^{-2}\ell_R\}.
 \end{aligned}
\]
其中 \(\epsilon_R(L)\) 是 P57 的既有三事件支付，低响应尾界属于 PLR。普通修正既不乘补边常数，也不因付多个重叠区域而重复相加。

在正文明确假定的正缺陷塌缩族上，保持原 \(L=O(\log(1/\delta))\)、\(\Lambda=\delta^{-\theta}\)。取
\[
 \begin{gathered}
 q=\lfloor\delta^{-b_{\rm n}}\rfloor,\quad
 P=\lfloor\delta^{-b_{\rm p}}\rfloor,\quad
 0<b_{\rm n},b_{\rm p}<(1-\theta)/3,\\
 r=\lfloor c_{\rm f}\log(1/\delta)\rfloor,\quad
 c_{\rm f}\log(5/a_\beta)<1-\theta ,
 \end{gathered}
\]
连同既有 \(J\)、时钟及 \(\eta_0\) 选择，上述 paid 误差趋零。原文完整写出的 \(\mathcal K(F_{\rm rem})\) 仍未付小；没有构造这样的塌缩族，也没有把这个上界当作原场非高斯性的证明。

### 13.5 冻结后的同行结果与后续路线

在固定 [354c851](https://github.com/TheorySwampland/ising-model/commit/354c85128888d7f3209c3daeb93a1d005400b5ff) 上，root 又完整读了 3.3.4 的 [AEV v2](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-unread-edge-activation-budget.md) 与其 [完整审稿](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-physical-unread-edge-activation-budget.md)。它在“全部真实第二流＋已查询第一流计数”的粗信息上，选择最少未读边数 \(d\)，使原根 \(a/b\) 可连到目标。其已有结论是
\[
 \mathcal X(b\,a_\beta^d)\le\Lambda b_R(L),\qquad
 \mathcal X(b\,\mathbf1_{\{d\le M\}})
 \le\min\{J_{0,R},a_\beta^{-M}\Lambda b_R(L)\}.
\]
该特定区域的 \(\mathcal K\) 直接界无需普通修正。AEV 先积分未必有界的原密度，再恢复保留支持指标的实际 \(h_k^+\)，最后使用同一完成样本上的总 cap；没有把粗信息的条件均值界错误地推广到含未读第一流数据的更细信息。

AEV 的有限可测证书选择不付候选数，是已经存在的具体结果。其 v1 在支持指标恢复处的缺陷由作者在 v2 修复，完整审稿通过 v2，仍只是一张连续审票。P58 独审核对了本稿在同类 collar 推导中原先已保留的零延拓，未发现相同遗漏。这次同行 intake 不倒填成 P58 冻结证明的前提，也不新增同行独审票。


3.3.2 的 [OSMP](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/one-sided-current-mass-payment.md) 及其完整审稿也经 root 全文阅读。它在同一原物理律上建立目标连接 Gaussian 质量势：正第一计数的单侧桥删除，恰好损失非目标侧的质量 \(m_R(C_-)\)。以原 generating 双流的 two-visit 界校准该势，既有双侧分裂加 \(m_R(C_-)\ge\varepsilon\lambda_R\) 单侧区域的 \(C,E\) 费用分别至多
\[
 a_\beta^{-1}\Lambda s_Lq_*(1+2/\varepsilon).
\]
同一个 score 的 \(K\) 再加一次普通修正。这里的“双侧／单侧”采用 OSMP 自己的编号，不能把其 \(\mathsf T_1\) 与本节 P58 的双侧 \(\mathsf T_1\) 混同。轻小片段与两端均未碰球的第三组件命中仍未付。这是另一项已读、已审的同行支付，没有倒填进 P58 的冻结组合。

本轮委派的完整来源 intake 还读了 3.3.3 的 MPC、TPG 及其全部所需完整审稿历史。MPC 的同一 terminal pool 预测下界所用 raw-current 证书，在固定有界选择 \(j\le B\) 下满足 \(g_R\le CBR^{-2/9}\to0\)；这不证明真实预测消失。TPG 的 natural full-bulk 与 fresh terminal-pool 之差涉及观察集合改变；同一个 fresh kernel 也有这类 full/pool 差，不能把它当成原非高斯余量。plain Ising 3 的两篇 native-energy／complete-posterior 主文则在其原有 energy、classical-amplitude 与 continuation 输入下给出进一步推导，但本批没有独立审稿；其 classical 端点或方差归一化子列结论不补足原纯幂、唯一极限与非高斯目标。JSON 分别记载委派全文、root 全文、报告导航和未递归阅读的边界。

在另一个固定截止 [616b36b](https://github.com/TheorySwampland/ising-model/commit/616b36be8a1000eefd7804b2d2df73892d1fe91a)，委派 intake 完整读了 3.3.3 的 MCE、FCC 两篇主文、完整非作者审稿及作者接受记录。MCE 将同一 raw-current 证书的有界选择成本加强为 \(g_R\le C B_R R^{-1/3}\log R\)，并给出原概率指数矩及**已知**原 \(L^q\) 密度范数下的成本。FCC 则将整个 CMS 显式下证书上界为 \(8C_NA_N\)，并证明真实混合四矩与四不同原分量余项之差至多 \(10C_NA_N\)。它们没有给出原未截断 physical density／\(\xi\) 的该范数，也没有证明 P58 的未付命中被这些量支配。四个质量展开位置尚未与 NS 的第三分量命中建立对应；下证书趋零仍不能上界完整物理预测。两份来源 scoped PASS 各按其完整形成角色记录，本次 intake 新增审票为零。

后继 P59 的全新正文及来源账现已冻结并交独立审查。它研究更细的辅助双流条件记录，通过保持补边选择不变的纤维分割，将原命中分数比较到已付分裂；保留原归一化，并将有限能量、记录选择和免候选数的已有思路归属 AB／AEV。P59 的核验与采用另成自然批次，本 P58 不预先采用其结果，也不宣称其包含 P58 或 AEV 的全部区域。旧未上传草稿已丢失，新稿按重新撰写处理，没有假称恢复其字节或存在未发布冻结成果。

原 NS 的统一尺度尾部、完整源费用、正捕获与非附着余项仍然未解决。主路线继续为原 NS stopped capture/source-response；唯一挑战路线仍是 fixed-\(L\)、参考测度不变的原平面 fine-count KL。所有 O1–O5 保持 OPEN。本次没有本地执行恢复证据，未运行一致性检查、数学程序或形式化验证；字节与 Git 树检查只核验保存内容和写入范围。

## 14. P59：记录选择的正偶数补边与原命中费用比较

本批采用重新撰写、实际冻结的 P59 正文和完整来源账。root 与 current_ns_peer_intake 为共同作者；p59_nonauthor_review 在没有参与方向、证明、措辞或修复的情况下，完成一次连续、范围明确的独立复核。它覆盖 P59.1–32、全部未编号推导及完整来源账，结论为 stated adopted-source scope 下 PASS；强制问题、未解决的范围内问题及作者修订均为零。root 已全文阅读实际保存的五件对象，核验身份绑定及两个传输树的完整写入边界，于实际 2026-10-12 03:49:58 UTC 接受。root 的作者阅读不算独立审票，同行来源的既有审稿不算新祖先票。

前一自然批次 P58 已实际发布为 [daa9de8](https://github.com/TheorySwampland/ising-model/commit/daa9de820bce9fc90b2a2e055a5bd7ec77c19199)，父提交为 130f3e61688ddd472afa8d188106836ecd306800，提交时间 2026-10-12T03:42:57Z。远端引用与实际提交在 03:43:14 UTC 核验。它只修改本 unit 的两件已有输出，没有新增、删除或修改其他 unit 文件。本批 JSON 保留其全部旧字段和历史状态，并追加这份实际回执；没有事后改写 P58 当时的 pending 记录。

### 14.1 冻结对象与读取范围

以下路径是归档对象的逻辑路径；本次不创建这些 canonical work/input 文件。五件原文完整、逐字嵌入同名 JSON 的 p59_reviewed_research_delivery.exact_frozen_archives，不能把摘要当作完整论文或审稿。

| 冻结对象 | Git blob | UTF-8 bytes / LF |
|---|---|---:|
| work/p59-record-selected-positive-even-connectors.md | 4379105f2fca339ea84494994905730105d98b4c | 36557 / 466 |
| input/sources/p59-record-selected-positive-even-connectors.json | 629929d03de81d01bb7fc2dfd6c6b3e2cc5742f0 | 32773 / 819 |
| work/review-p59-record-selected-positive-even-connectors.md | 4625ef1795447db79736ca3f4a128ad4113bb7eb | 27892 / 187 |
| input/peer-audits/p59-record-selected-positive-even-review.json | 28325b558719f3ddbb156d4f160f56ac693a14bb | 28063 / 220 |
| input/peer-audits/p59-record-selected-positive-even-review-identities.json | 28cd3a5ac7b0cb6a906df6e44f54600b41fba197 | 6678 / 249 |

所有对象均为零 CR、末尾 LF；JSON 另存每件完整 SHA256、作者及复核者的实际全文读取范围、root 的接受记录。独审新读十六件来源正文或审稿，共 3814 个不重复 LF，其中十三件全文、三件明确部分阅读，并包括所用七份完整审稿。SG 只读 LF1–165，AB 只读 LF1–88 与 264–329，FPC 只读 LF1–244 与 268–363；AB 和 FPC 的完整所用审稿均已读。更深 KS/ADS、CK／临界 spin、GN/SP、PAK/PRJ 与 P57 链条保持声明的继承范围，未声称递归重审。

旧未上传 P59 草稿丢失后，本批按全新替代稿冻结；没有恢复旧字节、旧审票或旧会话未发布成果的主张。作者与独审各自的 unattached 传输树仅传输准确对象，均以旧 P57 树为容器；它们不是可覆盖最新 main 的发布树。

### 14.2 在命中发生前确定补边选择

固定原索引 \(\lambda\)，保留第一流 \(\alpha_\lambda=P_D^A\) 及辅助流 \(\beta_\lambda=P_D^C\)。这里 \(\beta_\lambda\) 不是实际第二流。令
\[
 \mathscr R_\lambda
 =\sigma\!\left(\mathfrak b_f,\ n_f\bmod2,\
       \mathbf1_{\{\mathfrak b_f=0\}}n_f:\ f\in D\right).
\]
此记录确定完整辅助双流正支撑，以及查询两根的两个完整辅助分量。\(U\) 始终是这两个完整分量的并；原事件 \(T_L\) 是从 \(A\cap U\) 出发、留在同一 \(U\) 中的第一流路径命中 \(B_L\)。没有将其改成查询根自己的分量或丢弃外部源平方因子。

补边候选在所有有限根分量的 \(\mathcal B^+\) 记录上定义，先于施加 \(T_L\)。SG 的临界有限两源分量构造和实际源的对称差保证所需有限连接；局部计数 TV 本身不被当作有限完整分量的证明。对退化标签、零长路径及无效记录使用正文的明确约定。

两族候选均取辅助根分量内部的有限路径对。已有第一流奇数边，以及辅助流为零而已知第一流为正的边，成本为零；辅助流为正而第一流为偶数的边成本为一，隐藏的正偶数边也计算在内。按成本、长度和固定可数顺序选取，得到 \(\Gamma_j\) 与 \(\kappa_j=|\Gamma_j|\)。

目标 \(\mathsf F_1\) 为两侧第一流根分量都命中 \(B_L\)。目标 \(\mathsf F_G\) 再并入 GAS 的单侧命中、另一侧含固定原根 \(a/b\) 区域。在固定分裂辅助分量内，
\[
 \mathsf F_G=
 [H_u\cap(H_v\cup A_v)]\cup[H_v\cap(H_u\cup A_u)] .
\]
这个并集随第一流支撑增加而保持成立；GAS 的单侧部分单独并不具有该单调性。两族候选的包含关系给出 \(\kappa_G\le\kappa_1\)，没有推出它们包含 AEV 或 P58 的别种证书。

### 14.3 不变的条件分组消除候选数代价

对每个固定有限集合 \(F\)，事件 \(\{\Gamma_j=F\}\) 只需辅助流、\(F\) 外第一流计数及 \(F\) 上奇偶信息。任意改变这些被选中边的偶数幅度都不改变记录和选中的 \(F\)。CCL 的固定计数向量临界极限与两次单调类延拓，给出这里所需的有限条件偶数阶乘核；可数多个 \(F\) 可共用一个零测集。

设
\[
 a_\beta=1-\operatorname{sech}\beta_c.
\]
在每个这样的条件分组上，全部被选边同时为正的概率为 \(a_\beta^{|F|}\)。原命中在该组内可由填正后的事件比较，而填正强制得到指定已付目标。逐组求和使用互不相交的分组，因此没有对全部候选取并集产生的数量因子：
\[
 \begin{aligned}
 E_{\alpha_\lambda\otimes\beta_\lambda}
   [\mathbf1_{\mathsf E_\lambda}a_\beta^{\kappa_j}]
   &\le P_{\alpha_\lambda\otimes\beta_\lambda}
       (\mathsf E_\lambda\cap\mathsf F_j),\\
 a_\beta^r P_{\alpha_\lambda\otimes\beta_\lambda}
       (\mathsf E_\lambda,\kappa_j\le r)
   &\le P_{\alpha_\lambda\otimes\beta_\lambda}
       (\mathsf E_\lambda\cap\mathsf F_j),
 \end{aligned}
 \qquad \mathsf E_\lambda=\mathcal B^+\cap T_L .
\]
证明未对无限计数配置取正概率原子，也未使用错误的统一“加二”似然比。有限能量、按记录选择证书与免候选数的思路已有 AB／AEV 成果；本批增加的是此特定辅助记录上的不变分组、原命中传输以及 BSP／GAS 目标接口。

AEV 的“全部真实第二流＋已查询第一流”粗信息，与这里的辅助记录并非字面上的嵌套信息。放进共同扩大的物理空间后，新增未读第一流信息不能自动继承 AEV 的粗条件界。本批使用自己的条件分组证明，不作这种替换。

### 14.4 返回原测度后的支付

以原辅助命中概率 \(\mathfrak t_\lambda(n)\) 定义
\[
 \begin{aligned}
 g_{r,j,\lambda}(n)
 &=\frac{\beta_\lambda[
       \mathbf1_{\mathsf E_\lambda}\mathbf1_{\{\kappa_j\le r\}}]}
       {\mathfrak t_\lambda(n)},\\
 g_{\exp,j,\lambda}(n)
 &=\frac{\beta_\lambda[
       \mathbf1_{\mathsf E_\lambda}a_\beta^{\kappa_j}]}
       {\mathfrak t_\lambda(n)} ,
 \end{aligned}
\]
在分母为零处先赋零。这是原物理样本上的有界第一流分数。原密度中的命中分母精确消去；真正第二流和全部查询整数计数仍保留在原核中，只因这些分数不依赖它们，才在这一步积分为一。

沿用 BSP／GAS 的
\[
 \varepsilon_{\rm split}=a_\beta^{-1}\Lambda h_Lq_*,
 \qquad q_*=\lambda_R^2/V\le8\delta_R,\qquad
 \iota_1=1,\quad\iota_G=2 ,
\]
对正文允许的原索引限制 \(q\)，得到
\[
 \begin{aligned}
 \mathcal C(qg_{r,j}),\ \mathcal E(qg_{r,j})
 &\le\iota_j a_\beta^{-r}\varepsilon_{\rm split},\\
 \mathcal K(qg_{r,j})
 &\le\iota_j a_\beta^{-r}\varepsilon_{\rm split}
       +t^{-2}\ell_R .
 \end{aligned}
\]
指数分数 \(g_{\exp,j}\) 的界删去 \(a_\beta^{-r}\)。普通修正不乘补边成本，也不因并用多个区域而重复计入。对任何已经付费的原物理分数 \(U^{\rm old}\)，取 \(q=1\) 的新分数 \(g\)，再用
\(V^{\rm paid}=1-(1-U^{\rm old})(1-g)\)，即可由正性得到
\(\mathcal C(V^{\rm paid})\le\mathcal C(U^{\rm old})+\mathcal C(g)\)。
旧分数即使依赖实际第二流和未来查询，也是在新界完成之后使用该不等式；不能将它固定在补边条件核内部。

### 14.5 可支付的成本窗与仍未支付的精确余项

在正文明确假定的正缺陷塌缩族上，保持原 \(L=O(\log(1/\delta_R))\) 与 \(\Lambda=\delta_R^{-\theta}\)。若
\[
 r_R=\lfloor c_\kappa\log(1/\delta_R)\rfloor,\qquad
 0<c_\kappa<(1-\theta)/|\log a_\beta|,
\]
则已付部分为
\[
 O\!\left(
 \delta_R^{1-\theta-c_\kappa|\log a_\beta|}
 \log^2(1/\delta_R)\right)=o(1).
\]
这没有改变物理停止规则、查询期限、源律或原半径，也没有构造这样的塌缩族。固定 \(R\) 时，\(g_{r,j}\) 在费用支撑上递增至一，故三类有限费用 \(\mathcal X(qg_{r,j})\uparrow\mathcal X(q)\)。在 \(\mathfrak t=0\) 的整个完成空间上不能宣称该极限为一。

仍需控制的是
\[
 \begin{aligned}
 \operatorname{Tail}_{R,j}(r;q)
 &=\mathcal C(q(1-g_{r,j}))\\
 &=\sum_{\lambda\in\mathscr I_+}
   \mathcal W_\lambda|\mathfrak d|\,q_\lambda
   \frac{\omega_\lambda}{\varpi_\lambda}
   E_{\alpha_\lambda\otimes\beta_\lambda}
      [\mathbf1_{\mathsf E_\lambda}\mathbf1_{\{\kappa_j>r\}}].
 \end{aligned}
\]
它保留完整原源分母和物理权重。固定 \(R\) 后令 \(r\to\infty\) 可使它趋零；当 \(R\) 同时变化且 \(r\) 被上述对数窗限制时，本批没有给出统一尾界。尚无 \(\kappa_j\) 与欧氏长度、查询数、Gaussian 时钟、源大小、AEV 深度或 collar 的可用比较，也没有统一正捕获比例或额外正费用的断言。

### 14.6 下一项原测度问题

下一批 P60 研究未命中目标的第一流分量质量，检验能否直接支付 OSMP 留下的一部分双端未命中区域。其作者形成、冻结、完整独审和采用另行记录；本 P59 不采用未完成的 P60。

原 NS stopped capture/source-response 仍为主路线；唯一挑战路线保持 fixed-\(L\)、参考测度不变的原平面 fine-count KL 及原极限顺序。统一加权尾部、完整源费用、正捕获、非附着余项，以及原题 O1–O5 均保持 OPEN。本次只追加两件已有输出；formal ENTRY／plan／catalog 保持 P51，完整文件集维护待可执行环境恢复后完成。没有本地执行恢复证据，未运行一致性检查、zero-repack、数学程序或形式化验证。字节、JSON 与 Git 树核验只说明准确保存和写入范围。

## 15. P60：目标未连接分量的截断质量支付

本批保留原 NS 停止实验、实际源、Gaussian 权重及其归一化，在同一原测度下扩大可支付的物理分数。P60 已完成冻结正文与来源账的全文作者检查，以及一份新非作者完整审阅；研究范围内采用，O1–O5 仍全部 OPEN。正式 ENTRY／plan／catalog 仍为 P51，完整物化与既有一致性检查尚未执行。本节及同名 JSON 的 `p60_reviewed_research_delivery` 保存完整成果；没有新增 canonical work/input 路径。

上一批实际发布是 P59，提交 [66db65ab170ca7b90a0975f4200100c215edb10d](https://github.com/TheorySwampland/ising-model/commit/66db65ab170ca7b90a0975f4200100c215edb10d)，提交时间 2026-10-12T03:55:35Z，父提交 `daa9de820bce9fc90b2a2e055a5bd7ec77c19199`。root 在 03:55:47 UTC 实际回读 commit 和 ref；原有 root/research/own 完整范围为 7/15/1455，仅两个既有输出叶改变，旧 JSON 27 字段与旧 Markdown 816 LF 前缀保持。完整实际回执归档在本批 JSON；旧 P59 组装时的 pending 记录保留其历史语义，没有改成事后预知成功。本 P60 的发布将在组装全文读回后另行验证，本节不预填自己的 commit 或成功状态。

### 15.1 精确作者对象、独立审阅与来源深度

作者为 `/root` 与 `/root/current_ns_peer_intake`。冻结作者对在审阅后没有更改。下列逻辑路径用于识别归档内容；五份精确原文完整嵌入同名 JSON，未作为本次 main 中的新文件建立。

| 对象 | 精确 Git blob | UTF-8 bytes / LF | SHA256 |
|---|---|---:|---|
| P60 正文，`work/p60-target-free-component-mass-payment.md` | `203517a7055ce2837c21d5b926fdf3bc3db213d2` | 32,292 / 423 | `a9093cd4a79aeb9f18338d78f4ce5e1307cda8827db20f5069e0b9d6243404f8` |
| P60 来源账，`input/sources/p60-target-free-component-mass-payment.json` | `c92b8be43d5fcbb66f2dcf67b2cee06b2ccd8fed` | 21,210 / 500 | `3e11f474731c17709702696efa7e7c485fcfbc7b0b16995f1c88a7c5cc7aa932` |
| 完整审阅正文，`work/review-p60-target-free-component-mass-payment.md` | `f427cdc4a56f2f43fcddbacf40536c2e0bffbde2` | 34,543 / 228 | `eb8af1abc1a694f7b772e535231a00e71aecfd8242a6648de880b4bd0045caa1` |
| 完整审阅账，`input/peer-audits/p60-target-free-component-mass-review.json` | `401afad9016b700ac3fe32dc5f5d39f756d5b2b6` | 31,795 / 1,184 | `bc15bf83dea6d3b5278aef2468c9a4cbeed4bb05c8912928b9e27bd8d099b664` |
| 审阅全文自读后身份回执，`input/peer-audits/p60-target-free-component-mass-review-identities.json` | `1d3f435d9ec1f6c760ba25b433dfca083a0eee89` | 6,076 / 178 | `7816dc6744bd774b232cdb5b0912d3bbc5b4273651c8703bbc8b101a21e7fdff` |

五个对象均为 0 CR、末尾有 LF。root 实际取回全文，重算 bytes、LF、SHA256 与 Git blob 身份，并逐一全文阅读正文、来源账和三份审阅对象。root 对精确对象与审阅的采用完成于 **2026-10-12 04:15:34 UTC**。

新非作者 `/root/p60_nonauthor_review` 在收到冻结稿前只准备来源，没有提供 P60 的公式、方向、证明、措辞或修补。其 R01–R36 覆盖全部 28 个编号公式以及未编号论证、完整来源账与操作边界；结论为限定范围 PASS，0 必改、0 未解决的范围内问题。计 **1 个连续 P60 非作者票、0 祖先新票**；root 的作者采用不另计独立票。审阅者报告实际三份上传原文的完整自读、身份及范围核验完成于 2026-10-12T04:09:05.651Z；这作为其自身动作回执记录，root 另行核验实际对象。

审阅者直接完整读了 FJA、BSP、SG、OSMP 四份正文及 BSP、OSMP、P59 三份使用中的完整审阅；P59 正文只读 LF1–186、267–421，共 341/466 LF。八份来源正文的实际语义阅读共 2,456 LF。P59 仅提供可选的有界命中归一化分数、补边成本和余项定义，其支付定理不是本 P60 上界的前提。ADC、KS、GN、SP、PAK、PRJ 等更深原文未被这位审阅者新读；相关接口保持所声明的来源继承，不把前人亲读记为自己的亲读。上述独审也不覆盖冻结后的候选探索或同行导航。

作者与审阅者各自的未挂接传输都基于旧 root `1500132ea9fd72c06d2d4c18f2bfff30e13b45f0`。root 核验作者传输恰新增两叶、审阅传输恰新增三叶，旧叶和其他 unit 不变；这两个旧基树均不作为当前 main 的替换树。本批继续采用从新读远端基底追加两个既有输出的方式。

### 15.2 新增的支付区域

保留原 Gaussian 权重与 rooted 归一化
\[
 w_z=e^{-|z|_2^2/(2R^2)},\qquad
 m_R(C)=\sum_{z\in C}w_z,\qquad
 \lambda_R=\sum_z w_zG_0(0,z),\qquad
 q_*=\lambda_R^2/V_R\le8\delta_R .
\]
这里的 \(\lambda_R\) 不是 \(V_R/\sum_z w_z\)。全部四个原有序标记及其重合情况均保留；目标对 \((x,y)\) 具有原联合分布，其两坐标不被视为独立。

在删除当前查询边后的第一流中，令 \(\mathsf T_j\) 表示两根分量不连通，且恰有 \(j\) 个分量命中 \(B_L=Q_L(x)\cup Q_L(y)\)。这是 BSP／OSMP 的编号。若只有一侧命中，\(C_-\) 表示未命中侧；若两侧均未命中，用 \(C_u,C_v\) 表示两根分量。

固定 \(0<\varepsilon\le1\)，取
\[
 s_\varepsilon=\varepsilon\lambda_R,\qquad
 f_\varepsilon(m)=\min\{m/s_\varepsilon,1\},\qquad
 \Delta_\varepsilon(m,n)=f_\varepsilon(m)+f_\varepsilon(n)-f_\varepsilon(m+n).
\]
\(0\le\Delta_\varepsilon\le1\)。新阈值分数为
\[
 F_\varepsilon^{\rm new}
 =\mathbf1_{\mathsf T_2}
  +\mathbf1_{\mathsf T_1}\mathbf1_{\{m_R(C_-)\ge s_\varepsilon\}}
  +\mathbf1_{\mathsf T_0}
     \mathbf1_{\{\min(m_R(C_u),m_R(C_v))\ge s_\varepsilon\}} .
\]
正文证明的包含关系是精确等式：
\[
 F_\varepsilon^{\rm new}
 =F_\varepsilon^{\rm OSMP}
   +\mathbf1_{\mathsf T_0}
      \mathbf1_{\{\min(m_R(C_u),m_R(C_v))\ge\varepsilon\lambda_R\}} .
\]
两项处在不相交的分裂区域。新增区域此前未被 OSMP 的目标连接质量势支付；这里没有断言该新增区域在实际费用测度下具有正质量。

### 15.3 一个共同样本上的质量势同时支付三个区域

正计数比较完成后，恢复完整原 generating 双流样本，记其原分量为 \(K^{\rm orig}\)。令
\[
 Z=K^{\rm orig}\cap Z_L(x,y),\qquad
 Z_L(x,y)=
 \begin{cases}
 \partial_{\rm in}Q_L(x)\cup\partial_{\rm in}Q_L(y),&L\ge1,\\
 \{x,y\},&L=0 .
 \end{cases}
\]
BSP 的原源路径持久性、SG 的实际查询源关系
\(S_{1,k},S_{2,k}\subset\mathcal C_k\subset K^{\rm orig}\)，以及 Far 条件，保证非零原命中费用必有 \(Z\ne\varnothing\)。这包括命中路径位于第三个第一流分量的情形；没有把辅助双流分量换成 \(K^{\rm orig}\)。

设 \(\mathscr P_k\) 为剩余第一流在 \(K^{\rm orig}\) 内的分量划分，保留孤立点。定义
\[
 \Xi_{k,\varepsilon}
 =\sum_{\substack{C\in\mathscr P_k\\C\cap Z=\varnothing}}
      f_\varepsilon(m_R(C)),
 \qquad
 0\le\Xi_{k,\varepsilon}
 \le\frac{m_R(K^{\rm orig})}{\varepsilon\lambda_R}.
\]
它统计未连接目标的分量的截断质量。该可数非负和由 Gaussian 可和性控制，不要求先给出分量个数上界。与已有的目标连接类数 \(N_k(Z)\) 合并，删除一条正第一流桥时：

| 删除后的两侧 | \(N_k(Z)\) 的增量 | \(\Xi_{k,\varepsilon}\) 的增量 |
|---|---:|---:|
| 两侧都命中 \(Z\) | \(1\) | \(0\) |
| 只有一侧命中 \(Z\) | \(0\) | \(f_\varepsilon(m_R(C_-))\) |
| 两侧都未命中 \(Z\) | \(0\) | \(\Delta_\varepsilon(m_R(C_u),m_R(C_v))\) |

所有增量均非负。在正第一计数的 Far 查询处，命中 \(B_L\) 与命中这个固定 \(Z\) 等价，因此上表恰好支付
\[
 F_\varepsilon^{\rm sat}
 =\mathbf1_{\mathsf T_2}
  +\mathbf1_{\mathsf T_1}f_\varepsilon(m_R(C_-))
  +\mathbf1_{\mathsf T_0}\Delta_\varepsilon(m_R(C_u),m_R(C_v)),
 \quad 0\le F_\varepsilon^{\rm new}\le F_\varepsilon^{\rm sat}\le1 .
\]
沿同一完整样本累加，得到
\[
 \mathbf1_{\{Z\ne\varnothing\}}
 \sum_{k<\nu}
   \mathbf1_{\mathsf{Far}_{k,L}}
   \mathbf1_{\{N_{e_k}^{(1)}>0\}}F_{\varepsilon,k}^{\rm sat}
 \le (|Z|-1)_+
   +\mathbf1_{\{Z\ne\varnothing\}}
       \frac{m_R(K^{\rm orig})}{\varepsilon\lambda_R}.
\]
先证明有限期限，再用非负单调收敛；没有加入查询寿命矩。原源仍可继续连接目标，故此势增量不被解释为 Boolean 附着的消失。

### 15.4 原计数、完整系数与预算

两个分数在正计数比较之前只依赖删除查询边后的第一流、目标及前缀，不依赖查询边的当前幅度，也不使用 \(K^{\rm orig}\) 或 \(Z\)。因此 BSP 的真实奇偶阶乘核给出
\[
 \mathcal C_R^+(F;b)
 =\mathcal C_R^{(\eta=1)}(F;b)
   +a_\beta\mathcal C_R^{(\eta=0)}(F;b)
 \ge a_\beta\mathcal C_R(F;b),\qquad
 a_\beta=1-\operatorname{sech}\beta_c .
\]
随后才恢复真实第二流、所有查询整数计数和同一完整样本。对原系数使用
\[
 h_\lambda d_C
 =L_kq_{1-\eta}\widehat\rho_\lambda\mathfrak t_\lambda,
 \qquad 0\le\widehat\rho_\lambda\le1 ,
\]
并在恢复后使用 \(L_k\le\Lambda\) 与上面的路径级估计。没有把未来 \(K^{\rm orig}\) 固定在幅度条件核内，也没有假定可能无界的 \(d_C\le1\)。完整 \(\mathcal W_\lambda\)、\(s_2/s'\)、实际 heavy 答案及原辅助源平方因子都保留。

OSMP 已有的原两次访问估计，经其声明的 ADC 与 GN/SP 输入，给出
\[
 E_\mu\!\left[m_R(K^{\rm orig})\mathbf1_{\{y\in K^{\rm orig}\}}\right]
 \le2\lambda_Rq_* .
\]
因
\(c_L=48L^2+4\)（\(L\ge1\)）且 \(c_0=2\)，原有序标记平均后
\[
 E|Z|\le c_Lq_*,
 \qquad
 E\!\left[m_R(K^{\rm orig})\mathbf1_{\{Z\ne\varnothing\}}\right]
 \le2\lambda_Rc_Lq_* .
\]
故对原允许的可预测限制 \(0\le b_\lambda\le1\)，\(F_\varepsilon^{\rm new}\) 及更大的 \(F_\varepsilon^{\rm sat}\) 均满足
\[
 \begin{aligned}
 \mathcal C_R(F;b),\ \mathcal E_R(F;b)
 &\le B_{R,\varepsilon}
   :=a_\beta^{-1}\Lambda c_Lq_*
       \left(1+\frac2\varepsilon\right),\\
 \mathcal K_R(F;b)
 &\le B_{R,\varepsilon}+t^{-2}\ell_R .
 \end{aligned}
\]
这是**同一个** \(N+\Xi\) 预算，常数仍为 OSMP 原阈值预算的 \(1+2/\varepsilon\)。没有把新增部分的质量成本再加一次。仅新增的 \(\mathsf T_0\) 加权或阈值分数，其 \(C,E\) 成本至多
\(2a_\beta^{-1}\Lambda c_Lq_*/\varepsilon\)；普通修正对整份 \(K\) 分数只加一次，且不乘这些常数。

OSMP 拥有质量势、真实计数比较、完整原系数恢复与原两次访问预算的既有论证。P60 的具体延伸是不含固定目标边界的第一流分量截断质量势；它与原目标连通类计数合用，将双端均未命中、且两侧质量均达到阈值的子区域纳入同一个费用上界。更深的 ADC、KS、GN/SP 原始证明保持已声明的继承范围；不能继承来源审阅者的亲读范围或增加祖先审票。

### 15.5 变尺度余项仍然明确保留

在正文明确假定的正缺陷塌缩族上，保持原
\(L=O(\log(1/\delta_R))\)、\(\Lambda=\delta_R^{-\theta}\)，并取
\(\varepsilon_R=\delta_R^a\)，其中 \(0<a<1-\theta\)。已付部分满足
\[
 B_{R,\varepsilon_R}
 =O\!\left(\delta_R^{\,1-\theta-a}\log^2(1/\delta_R)\right)=o(1).
\]
这仅选择分析分数，没有改动物理实验，也没有构造塌缩族。剩余的阈值分数恰为
\[
 F_\varepsilon^{\rm rem}
 =\mathbf1_{\mathsf T_1}
       \mathbf1_{\{m_R(C_-)<\varepsilon\lambda_R\}}
  +\mathbf1_{\mathsf T_0}
       \mathbf1_{\{\min(m_R(C_u),m_R(C_v))<\varepsilon\lambda_R\}} .
\]
在正费用支撑上 \(F_\varepsilon^{\rm new}+F_\varepsilon^{\rm rem}=1\)，阈值等号归已付侧。固定 \(R\) 时，Gaussian 点权重为正，令 \(\varepsilon\downarrow0\) 可耗尽费用；这不提供所需的变尺度轻分量尾界。

P60 也写出与 P59 的精确组合，但只使用其有界比值定义。对任意原完成样本分数 \(0\le H^{\rm old}\le1\)，剩余量是
\[
 \begin{aligned}
 &\mathcal C_R\!\left(
 H^{\rm old}(1-g_{r,G})F_\varepsilon^{\rm rem};b\right)\\
 &=\sum_{\lambda\in\mathscr I_+}
 \mathcal W_\lambda|\mathfrak d|b_\lambda
 \frac{\omega_\lambda}{\varpi_\lambda}
 E_{\Pi_\lambda^{\rm orig}\otimes\beta_\lambda}\!\left[
 H_\lambda^{\rm old}F_{\varepsilon,\lambda}^{\rm rem}
 \mathbf1_{\mathsf E_\lambda}
 \mathbf1_{\{\kappa_G>r\}}\right].
 \end{aligned}
\]
若旧分数依赖真实第二流或查询计数，这些因素必须继续留在完整 \(\Pi_\lambda^{\rm orig}\) 内。新阈值分数可在已经证明的预算之后乘任意旧分数；没有把这些未来限制塞回正计数比较。

### 15.6 后续检验没有被计作另一项新定理

冻结后继续检查了两个候选。为区别 P59 的整数补边阈值，记原源乘积比给出的相对失配为
\(d_{\rm rel}=1-\mathsf Q/\mathsf P\)，并令 \(0<\eta_0<1\)。它满足
\[
 d_{\rm rel}d_C\le\min(1,d_C),\qquad
 \eta_0\,\mathbf1_{\{d_{\rm rel}\ge\eta_0\}}d_C\le\min(1,d_C).
\]
右侧已属 PRJ23–24 的最大物理子密度支付。这是对既有结果的适用性核对，不能再算新的支付机制。很小的相对失配仍不能上界未受控的原查询累积量；共同存活权重 \(L\) 也不能替代原 \(P\) 或 proper-\(Q\) 的 KL 权重。

对轻分量，若 \(\mu<s\le M\)，则 \(\Delta_s(M,\mu)=\mu/s\)；若 \(M+\mu\le s\)，则增量为零。因此把该势提升为完整事件的支付，仍留下 \(s/\mu\)。这是精确代数边界，没有声称构造出正概率反例。SG 的源关系没有提供统一质量下界，第二颜色选择的查询也不能被假定为第一颜色源查询。

另一个“命中目标或积累质量”的有限连通见证，可作为 P59 不变条件分组方法的直接应用。它仍只给出另一个截断分数，没有统一的变尺度补边成本尾。上述探索均未形成新稿、独审票或 P61 批次；本 P60 的冻结作者对象保持不变。

### 15.7 冻结后的同行核对与原目标状态

同行成果按其假设、论证与可核实来源评估。冻结后委托的只读接收没有参与 P60 证明，也没有增加独审票或 adopted premise；root 读了完整接收报告，没有把接收者的原文阅读当作自己的原文亲读。

对 Ising 3.3.3，接收者在 P59 的实际 main 上核对了完整子树，并完整读了较早的 RCD、LCF 两份正文及各自完整审阅。相对前次 `616` 检查点，当前树只多一份发布回执，未出现更晚的分析正文或审阅；该新增回执正文未读。RCD 给出固定内部窗口、固定奇数外端口族下的局部原密度比较，常数随窗口和端口参数变化；它不提供任意 NS 删除域、原物理费用权重或增长窗口所需的一致尾界。LCF 的观测时间截断依赖其明确假定的两点幂律上界，正极限能量还需要同一子序列的 Riesz 前提；这两个前提均未被该稿证明。RCD 的使用中审阅有成稿贡献，不能登记为新的非作者票；LCF 的来源审阅身份按其原账记录，也未在接收时重新投票。

对 Ising 3.3.7、3.3.8、3.3.9，只新读了各自完整 ENTRY 和 README 的完整当前导航部分（包括相邻旧导航至 LF65），没有新开分析正文或审阅。它们当前导航分别明确保留：原模型正三钉／条件波动见证、原查询历史的正宏观损失及共同场相对信息长度、实际响应根律下的正分离频率。导航报告的条件转换和具体未付前提均保留；未把正偶边的局部路径尾直接当作本 unit 原源加权的补边成本尾，也未把导航中的 PASS 当作亲读后的新票。三份历史 README 的未读尾部不计为全文阅读。


上述同行接收分别以 04:01:42、04:08:07 UTC 的实际观测为界。发布基底复查在 04:17:56 UTC 又发现 [413e4ac79b8680607212e3304f6a9dd8f13594e0](https://github.com/TheorySwampland/ising-model/commit/413e4ac79b8680607212e3304f6a9dd8f13594e0)，其提交时间为 04:17:31 UTC，父提交为上述 P59。root 实际核验只有 3.3.3 的 research 子树改变，本 unit 的完整 1455 条目子树仍为 `14fc55bf099c652255405d19bea2411b009d24fb`。本批采用该新基底保留同行更改。新提交说明中的 PPD-v1 与 LPO-v1 已另行委托只读接收；此处只记录提交说明和目录事实，尚未把其新正文或审阅作为本 P60 前提，也未追溯扩大先前接收范围。

本批 JSON 保存两轮接收的逐文件 blob、字节与行数、实际阅读范围、时间和限制。主路线仍为原 NS actual stopped capture/source-response；唯一 challenger 仍为固定 \(L\)、不更换参照、保留原极限次序的原平面 fine-count KL。没有引入第三路线。

| 原始目标 | 本批后状态 |
|---|---|
| O1：固定 \(c>0\)、\(\Delta\in(1/2,1)\) 的纯幂归一化 | OPEN |
| O2：全实网格唯一 strong-\(\mathcal S'\) 场极限及所有实 Schwartz 混合矩 | OPEN |
| O3：同一极限场非高斯 | OPEN |
| O4：完整标量 OS、Euclidean、反射正性及 clustering 合取 | OPEN |
| O5：光滑分离点归一化相关层级及完整 Möbius／SCT 协变 | OPEN |

P60 没有支付所有原物理命中，没有给出新的正捕获下界，也没有完成 attachment／nonattachment、整场 TV/KL 或原共形极限问题。后续实质性缺口是上述**原费用测度下、随尺度变化的轻分量／大补边成本联合余项**，以及独立需要的原模型正响应。

## 16. P61：原完成测度上的大池响应尾与固定可见质量门

P61 接续 P60 的原 NS 实际捕获／源响应路线，形成了**大终端观测池响应尾**的明确估计：把一个另行证明的未门控正响应下界保留在同一个原实验中的固定质量门内。冻结后核对到同行 3.3.3 已发布 MGC，其主要尾界、固定门与条件能量结论同本批实质重合，范围还更广。因此本批保存可核验的推导和独审闭环，但不把这项重合重复计作新缺口突破。原 NS 带权轻子分量／大连接子余项，以及正响应本身，仍需单独证明。

### 16.1 精确对象、前批回执与采用状态

P60 已实际发布为 [1f116f46](https://github.com/TheorySwampland/ising-model/commit/1f116f46b893c741ed77602dbefca0c3b858e5ab)，根侧在 2026-10-12 04:20:45 UTC 完成实际 commit/ref 回读。随后主线 [2bd53a24](https://github.com/TheorySwampland/ising-model/commit/2bd53a24d3744b3144da5a42722ebd55216972c0) 只新增同行 PPD/LPO 发布回执；P60 内容被保留。P61 的 JSON 附录保存这项 P60 实际回执，不改写旧包装层在组装时的“发布待完成”历史状态。

本批作者为 /root 与 /root/current_ns_peer_intake。根侧完整自读并于 04:41:41 UTC 冻结以下原文；实际两对象完整字节回读于 04:42:02 UTC 匹配，完整范围核对于 04:42:13 UTC 完成。

| 作者对象 | 精确 Git blob | 字节／LF | SHA256 |
|---|---|---:|---|
| P61 主稿 | 83c2a37699855810c436911484e559c991af6571 | 17,437／227 | 30cf27fd20d454e2d12d804f2c48cb3de3fb8a22ed97c3e3b19cfa9f58dda4ae |
| 来源／贡献账 | ab5c653ae5a88be8bc5953cb359913ea7cc67940 | 24,328／575 | 208b377468dbf6a1dc9d94ba5b9ca3c5a96c43ff294fff3441791abcde41bb19 |

独立审阅者 /root/p60_nonauthor_review 在候选交付前完成来源准备，未参与 P61 形成；之后全文审阅 227 LF 主稿与 575 LF 账。其结论为**限定范围内 PASS，0 必改、0 阻塞、0 作者修补，1 项非阻塞范围说明 C1**。下面三件最终审查对象也已由根实际取得、核对身份并全文阅读：

| 独审对象 | 实际 Git blob | 字节／LF |
|---|---|---:|
| 完整独审报告 | 494c76bc3084c30deba5c2bbc36cae9c942ee389 | 31,333／149 |
| 完整审查账 | d24986cdaa42bb898da1b574541adf713014ad55 | 48,968／1,446 |
| 随后形成的自读回执 | c9c85f9ade92da7fde572d63e9b12442faa22e0e | 10,389／247 |

审者于 05:07:30.868 UTC 完成其实际三对象全文读回和最终核对。根于 05:06:52 UTC 完成 1,842 LF 审查材料全读、05:07:14 UTC 完成全部身份／范围／交叉绑定核对，并在收到审者最终交付后于 **05:09:30 UTC 采用**。C1 明确采用旧 IRM 指定保留族已有的 \(B=K\)，见下文；不需要改动任何冻结作者字节。共同作者于 05:04:09 UTC 完成两份冻结作者原文的 802 LF 全读，单列为冻结后自读，不回填旧账的未读标记。

这只是一张新的 P61 非作者审票；根和共同作者的读回不加票，也不增加祖先票。完整的五份冻结原文、来源／形成层级和实际回读记录保存在本批 JSON 包装层。所有原文冻结时的“尚未审阅／采用”、尚未上传或后续核验待完成表述保留原样，后续真实完成事件由包装层记录。

### 16.2 输入属于同一个原概率空间

对每个真实 \(R\ge1\)，使用原 Gaussian 权重 \(w_z=e^{-|z|^2/(2R^2)}\)、原 \(\lambda_R=\sum_z w_zG(0,z)\)、原 \(V_R=\mu(M_w^2)\) 和两份独立的有序先验 \(\pi_R(a,b)=w_aw_bG(a,b)/V_R\)。保留重合物理标记、原带源／真空整数流、实际查询计数、原 proper stop 与普通完成，以及完整原图物理核 \(K_G(N)\)。

观测者原记录为 \(\beta\)，原池为 \(E=E_\beta\)，其可见质量为 \(W_E=\sum_{z\in E}w_z\)。取
\[
 X=\frac{W_E}{\lambda_R},\qquad
 Y=\frac{A_N}{V_R},\qquad
 A_N=E_{K_G(N)}[(M_w^{(1)})^2].
\]
这里 \(Y\) 是潜在条件物理方差，仅用于证明；它没有加入观测。\(X\) 也不是 MCE 的 \(C_N/V_R\)。

[PPD 主稿](https://github.com/TheorySwampland/ising-model/blob/2bd53a24d3744b3144da5a42722ebd55216972c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/genuine-padding-pool-mass-and-response-certificate-decay.md) 的 PPD19 和 [MCE 主稿](https://github.com/TheorySwampland/ising-model/blob/2bd53a24d3744b3144da5a42722ebd55216972c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/current-certificate-exponential-tail-and-density-cost.md) 的 MCE21 已分别证明
\[
 \mathbf EX^2\le A_p:=\frac{2}{p^2},\qquad
 \mathbf Ee^{Y/8}\le1+\sqrt3<3,\qquad p=\tanh^2\beta_c.
\]
两个期望都属于同一个原始未选择完成法。使用它们不需要 \(X,Y\) 独立，也不需要重采样选择后的 padding。

对实际预着色密度 \(0\le j_R\le B<\infty\)，保持未归一化测度 \(d\mathfrak F_R=j_R\,d\mathbf P_R\)，其中 \(B\) 跨 \(R\) 固定。令
\[
 T_N=E_{K_G(N)}
 [M_w^{(1)}M_w^{(2)}M_{w1_E}^{(1)}M_{w1_E}^{(2)}],
 \qquad
 \Phi=\frac{T_N}{\lambda_RV_RW_E}.
\]
PPD11–12 的旧物理核比较给出 \(0\le\Phi\le XY\)。这是对完整物理核积分后的非负比较，不是逐个自旋配置的符号替换。原 Gaussian 实验中 \(W_E>0\)；形式零池项设为零。

### 16.3 本批冻结推导的明确尾界

令 \(M>0\) 为确定的无量纲池质量门，不同于 NS 的几何尺度 \(L\)，并记
\[
 \mathcal J_R=\mathbf E[j_R\Phi],\qquad
 \mathcal J_{R,M}=\mathbf E[j_R\Phi\,1_{\{W_E\le M\lambda_R\}}].
\]
P61 证明
\[
 \boxed{\quad
 0\le\mathcal J_R-\mathcal J_{R,M}
 \le B\Psi_p(M),\qquad
 \Psi_p(M)=16\log(e+M)
 \left(\frac{A_p}{M}+\frac{\sqrt{3A_p}}{e+M}\right).
 \quad}
\]
因此，尾响应对所有真实 \(R\ge1\) 以及同一固定 \(B\) 下的全部原密度统一趋零，显式速度为 \(O_p(B\log(e+M)/M)\)。

证明只需一个确定阈值 \(h\ge16\)。由于 \(y^2e^{-y/8}\) 在 \(y\ge h\) 上递减，
\[
 \mathbf E[Y^2 1_{\{Y>h\}}]\le3h^2e^{-h/8},\qquad
 \mathbf E[X1_{\{X>M\}}]\le A_p/M.
\]
先在非负积分中保留原密度并使用其实际 \(B\) 上界，再分割 \(Y\le h\) 与 \(Y>h\)，应用 Cauchy 得
\[
 \mathcal J_R-\mathcal J_{R,M}
 \le B\,\mathbf E[XY1_{\{X>M\}}]
 \le B\left(\frac{hA_p}{M}+\sqrt{3A_p}\,h e^{-h/16}\right).
\]
取 \(h=16\log(e+M)\) 即得上式。没有使用池质量的四阶矩或指数矩，也没有把潜在 \(Y\) 变成额外观察或选择条件。

若实际仅有 \(B_R<\infty\)，该计算只给 \(B_R\Psi_p(M_R)\) 的原样成本。必须另证它趋零，不能把无界原 NS 费用密度自动放进固定 \(B\) 的结论。

### 16.4 原有界观测量中的条件正响应

若另行证明某个规定的无界真实尺度族上
\[
 \liminf_{R\to\infty}\mathcal J_R\ge j_*>0,
\]
则先选**一个固定有限** \(M\) 使 \(B\Psi_p(M)\le j_*/4\)，再令 \(R\) 增长，即得最终 \(\mathcal J_{R,M}\ge j_*/2\)。因此在这一固定有界密度类内，“未门控响应有正下极限”和“存在某个固定可见质量门保留正下极限”等价。这里的前提仍是响应，不是完成事件质量。

保留原观察 \(Z_z^{(i)}=\sqrt{\alpha_Rw_z/\lambda_R}\sigma_z^{(i)}+\zeta_z^{(i)}\)，\(0\le\alpha_R\le\alpha_0<\infty\)，以及原范数为一的池统计量
\[
 S_i=\sum_{z\in E}\sqrt{w_z/W_E}\,Z_z^{(i)}.
\]
PPD26–27 已构造
\[
 F_{u,M}=\tfrac12[1+1_{\{W_E\le M\lambda_R\}}\sin(uS_1)\sin(uS_2)]
 \in[0,1],
\]
并证明
\[
 r_{R,u,M}:=2\int U_RF_{u,M}\,d\mathfrak F_R
 \ge e^{-u^2}u^2\alpha_R\mathcal J_{R,M}
       -BM^2\alpha_R^2u^4,\qquad
 U_R=M_w^{(1)}M_w^{(2)}/V_R.
\]
本批沿用这一原统计量和全部噪声成本。若 \(\alpha_0>0\)，选取固定
\[
 0<u^2\le\min\{1,e^{-1}j_*/(4BM^2\alpha_0)\},
\]
便得到最终 \(r_{R,u,M}\ge e^{-1}u^2\alpha_Rj_*/4\)。原条件投影能量相应至少为
\[
 \mathscr E_{R,\mathrm{pool}}
 \ge \frac{e^{-2}u^4\alpha_R^2j_*^2}{16B}.
\]
原 \(m_R=\mathbf E j_R\le B\) 在投影比较中按原样保留；正响应前提保证 \(m_R>0\)。若 \(\alpha_R\to0\)，这些式子不能读成未缩放的统一正下界。

### 16.5 来源、限序与剩余研究问题

PPD 的真实 padding、二阶池预算、门控统计量及其误差式，MCE 的全部高矩／指数矩，以及更早 CFK/FRA 的相关方法均保持旧归属。本批在形成时推导了它们在同一原池响应上的明确尾比较；后来公开的 MGC 已给出实质相同的比较，不重复认领新的机制或突破，也不宣称全局新颖性或优先权。[PPD 完整审阅](https://github.com/TheorySwampland/ising-model/blob/2bd53a24d3744b3144da5a42722ebd55216972c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-genuine-padding-pool-mass-and-response-certificate-decay.md) 和 [MCE 完整审阅](https://github.com/TheorySwampland/ising-model/blob/2bd53a24d3744b3144da5a42722ebd55216972c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-current-certificate-exponential-tail-and-density-cost.md) 都已在根侧全文读取；这不增加来源审票，也不继承其更深原始文献阅读。

固定 \(R\) 时，先使用来源已经构造的原无限体积完整电流／物理核和恢复完毕的完整 Gaussian 先验，再在该概率上使用指定 \(j_R\)。保留 PPD 已接受的 N1 精确化：可数坐标与有限记录不表示所有无限配置构成可数集合；也不能凭记录 TV 收敛传递任意变化的完整电流密度。建立统一估计以后，才选择固定 \(M\) 并让 \(R\) 变化。

截至来源账记录的 2bd53a24 公开边界，MGC/RPF 只有后续候选的主题／接触史提及，未暴露可读取的分析正文或候选冻结绑定。这个历史检查不涉及未公开草稿。其后 MGC 已公开，当前去重判断由下述实际全文读取更新；旧时间戳和冻结前来源账原样保留。LPO 只作为原完整核和归一化边界的背景；其正概率单答配置不供应固定正的 \(\mathcal J_R\)，更不供应原 NS 的加权费用比较。

冻结后的旧源核查进一步缩窄了密度问题：[IRM 主稿](https://github.com/TheorySwampland/ising-model/blob/2bd53a24d3744b3144da5a42722ebd55216972c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-input-retention-on-sq-corridors.md) 175–184 行及其[完整审阅](https://github.com/TheorySwampland/ising-model/blob/2bd53a24d3744b3144da5a42722ebd55216972c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-input-retention-on-sq-corridors.md) 77–79 行，已经给出既定分离像扇区 \(A_{s(u)}\) 上的 \(\chi\)／最小命中完成投影密度 \(j_u\le1_{A_s}\xi\le K\)。其固定 \(K\) 来自旧扇区，虽数值 cap 增长仍然有效。对这个精确保留族，固定密度预算已经支付，不应再次列作新缺口。全先验 IRM16 和一般原加权费用没有由此获得统一 \(K\)。

根侧在 P61 冻结后完整读取 IRM 主稿 198 LF 和现有整审 95 LF，记录为旧源范围澄清；它不改写 P61 冻结前阅读账，也不增加任何来源审票。IRM 的正最小命中总质量仍不证明 \(\mathcal J_u\) 的正下界。

接下来的实质缺口是证明原 \(\mathcal J_R\) 的统一正值，尤其是该既定有界保留族中的带原权重物理响应；另须保留原 NS 费用与物理响应之间尚未证明的比较。对一般未截断费用，其密度预算也仍需处理。P60 的原轻子分量／大连接子加权余项没有被这一终端池尾界支付。主路线仍为原 NS 实际停止捕获／源响应，唯一挑战者仍为固定 \(L\)、原参考不变的原平面细计数 KL；没有新增路线。

### 16.6 冻结后新发布的同行结果

本批审阅期间，远端又发布 3.3.10 第十五批与 3.3.4 MWA。根在 04:49:40 UTC 对固定 7ba29d5e 的完整 root／research 边界核对，确认相对 P61 作者基线仅这两个 peer 子树变化，本 unit 和 3.3.3 子树保持不变。P61 作者／独审对象不依赖这些后来读取的结果，完整摄取范围另外保存在 JSON 中。

[MWA 主稿](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-multi-witness-reliability-budget.md) 及其[完整审阅](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-physical-multi-witness-reliability-budget.md)已在根侧分别全文读取 364／234 LF。它把既有单见证折扣提升为完整粗数据可靠性 \(\rho^{\rm MWA}\)，并对原 \(C,K,E\) 三费分别证明
\[
 \mathcal X(b\rho^{\rm MWA})\le\Lambda b_R(L),\qquad
 \mathcal X(b1_{\{\rho^{\rm MWA}\ge u\}})\le u^{-1}\Lambda b_R(L).
\]
粗数据包含完整实际第二流和全部已查询第一流整数；先平均未读第一流密度，再作原样本上的 supported-loss 支付。其 Bernoulli 比较参数是 \(1-\operatorname{sech}\beta_c\)，不同于本批池二阶预算里的 \(\tanh^2\beta_c\)。重叠 Gram 能量及不交缺失边见证给出可靠性下界；没有证明原剩余中存在足够见证。后续结合 P60 时，须先由非负性舍去其他未来限制，再应用这个粗投影；不能保留隐藏第一流条件来套用它。低可靠性原加权尾的一致消失仍待证明，本批没有另立或采用新的并集定理。

[3.3.10 第十五批报告](https://github.com/TheorySwampland/ising-model/blob/a5744e7b90d11f8c6264ebe5dc76ca064a8a2bc5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-15.md)已在根侧全文读取 332 LF；专门的只读摄取者还全文读取 MH／GG 主稿、现有完整独审及相关来源边界。MH 在其实际单源对历史与 FK 外边实验中证明无历史大小损失的正预算 \(Q_K^{\rm out}\le2V\)，其宏观条件质量正下界仍未证明。GG 在 sampled M0／MMS 下控制原无序对 OS Gram 与同协方差 Gaussian Gram 的差；反向检测另需同一纯幂与逐点幂界，正谱差和正第四亏损仍待证明。该 Gaussian Gram 不是原电流物理核 \(K_G\)，MH 的条件 FK 实验也尚无与本 unit 双源加权费用的确切比较。CS 仅记录报告中的方向和未付项，没有引入第三路线或继承其代码验证。

**MGC 的实质重合。** 随后固定 main [40fb5e26](https://github.com/TheorySwampland/ising-model/commit/40fb5e264b34821eef1c6ff3fc630fa392466b93) 显示同行 3.3.3 在 [bd201c81](https://github.com/TheorySwampland/ising-model/commit/bd201c81bc878e30002269350e65a60807c02f6f) 于 04:50:40 UTC 发布了 [MGC 主稿](https://github.com/TheorySwampland/ising-model/blob/bd201c81bc878e30002269350e65a60807c02f6f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/uniform-pool-response-mass-gate-and-density-cost.md)及其[完整独审](https://github.com/TheorySwampland/ising-model/blob/bd201c81bc878e30002269350e65a60807c02f6f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-uniform-pool-response-mass-gate-and-density-cost.md)。根在 05:04:56 UTC 前完成这两个实际对象的 278／193 LF 全读及哈希核对。MGC13–20 已在同一原概率、原完整物理核和 bounded \(j\) 条件下，以同样的 PPD 二阶池矩和 MCE 指数矩证明大池响应尾、一个固定质量门及条件 \(\alpha_R^2\) 能量下界。P61 只采用了不同的显式截断阈值和常数；不能据此算作另一个新研究缺口的解决。

MGC 还给出固定 \(q>2\) 的原 \(L^q\) 密度响应尾推广、抽象 \(L^2\) 端点例子，以及另一 \(V_R^2\) 归一化混合池矩的 \(d_R\log(e/d_R)\) 成本与全实 \(R^{-1/3}\log R\) 率。这些额外结果属于 MGC，未加入 P61 冻结定理。MGC 的原稿／独审所载形成时间作为来源历史保留，不作优先权裁判；其正 \(\mathcal J_R\)、native 比较与原题仍未证明。P61 独审在根通知这项新公开信息前已冻结，未读取 MGC 正文；当前重合核对属于根的冻结后整合，不改写其审查范围或增加来源票。

**实际附着密度的新二阶成本。** 远端 [4f339042](https://github.com/TheorySwampland/ising-model/commit/4f339042683a6c843c8ff6849b2c0599a6320911) 又发布 AGO／AD2。根已全文读取 [AD2 主稿](https://github.com/TheorySwampland/ising-model/blob/4f339042683a6c843c8ff6849b2c0599a6320911/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/attachment-density-second-moment-and-certificate-cost.md) 201 LF 及其[完整独审](https://github.com/TheorySwampland/ising-model/blob/4f339042683a6c843c8ff6849b2c0599a6320911/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-attachment-density-second-moment-and-certificate-cost.md) 272 LF。它保留实际完整流密度 \(j_F=\sum h_k^+\mathfrak a_k\mathfrak t_kF_k\)，在 \(F_k^2\le f(z_k)\) 和有限 \(\kappa_f=\mathcal C(\mathfrak a f)\) 下证明
\[
 E_P[j_F^2/Z_{0,R}]\le\kappa_f,\qquad
 \|j_F\|_2^2\le\Lambda\kappa_f.
\]
这里 \(Z_{0,R}\) 是原受支持损失的初始上界，\(\Lambda\) 是原 cap，零初始质量时商取零；下式 \(c_R=\mu(M_w^4)/V_R^2\)。这确实为实际载体支付了一个此前没有的二阶范数成本，不能继续笼统描述为“完全没有范数预算”。但其 AGO 输入在 Gaussian 包络下给 \(K_R=12c_R\lambda_R\)，空间扇区再带 \(e^{s^2/2}\)；固定初始质量扇区只替换 \(\Lambda\)，不固定 \(K_R\)。它没有全空间 \(F=1\) 的有限成本，也没有 \(q>2\) 或 \(L^\infty\) 界。

因此该结果已能带着实际增长成本应用 MCE 的 \(X_N^2\)、\(X_NY_N\) 证书界，却不能直接满足本批固定 \(B\) 或 MGC 固定 \(q>2\) 响应尾的假设。成本平衡、初始尾和正响应仍需证明。MGC 的 \(L^2\) 端点例子只说明这些抽象矩输入不足，不是原 Ising 模型的反例。AGO 更深直接证明的阅读层级另记于只读摄取，未继承其祖先或程序执行。

上述同行各自的独审与形成身份按其原记录保留；根和摄取者的读取不增加来源审票。它们扩展了可用的条件接口，未完成原题。

O1 固定纯幂归一化、O2 唯一全实网格 strong-\(\mathcal S'\) 场及全部实 Schwartz 混合矩、O3 同一场非高斯、O4 完整标量 OS／Euclidean／反射正性／聚类、O5 光滑分离归一化层级及完整 Möbius/SCT 协变，**全部仍为 OPEN**。

本批仅追加本 unit 两个既有 output 归档。正式 ENTRY／plan／catalog 保持 P51；未运行不可用的完整文件物化、consistency checker 或 zero-repack。完整字节及范围回读不被宣称为那些未执行的检查。
