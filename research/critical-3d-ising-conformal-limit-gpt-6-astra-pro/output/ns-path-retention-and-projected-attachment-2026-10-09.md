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

初始只读 main 正好等于已逐项核验的 [P50 回执 b883edded](https://github.com/ACACIA0047/ising-model/commit/b883edded72866a889c6f40cf63433a7aad4c704)：完整树 15,018 项，本 unit 1,426 个 canonical 文件。没有假定旧会话存在任何未发布成果，也没有以旧本地 git 状态覆盖远端。

编辑前又读取 [main 43f69628](https://github.com/ACACIA0047/ising-model/commit/43f69628b15d5e23785ce4ef426c386e139695ca)，时间 2026-10-09T14:22:10Z。新完整树 15,051 项，13 个 unit；本 unit 树仍为 89a8bd712ff508cf9dc85e9cffdfc6c61fdda3e1，全部 1,426 个本地文件与远端逐字节对应。期间其他 unit 的 44 项叶文件变动保留。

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

内容提交 [b4f213f7167015cd4c1fa2ab9bbfd185f052b34a](https://github.com/ACACIA0047/ising-model/commit/b4f213f7167015cd4c1fa2ab9bbfd185f052b34a) 已于 2026-10-09T14:31:18Z 使用实际 parent 09b72d80afc5896c0cdaf5c8d82509468373d1f0、expected-head 与 force:false 一次成功更新远端 main；tree 为 895f8cb6706fe089ba42136ac3ca87518e5678a8。随后于 2026-10-09 14:32:37 UTC 完成不可变回读。

14 个改变文件的全部 UTF8 正文与 blob 均精确匹配；其中 9 个新增，零删除、零目录外叶变化。完整父子树 15,430→15,439 项的 SHA／type／mode 逐项核对，差异精确限于本 unit 的预期文件及7个必要祖先 tree。内容 parent 保留 P50 回执以来其他 unit 的 378 项叶变化。新 own subtree 为 9568e1f4d5df0591a7d0a82210cdddab978d5032，1,435 个 canonical 文件相对该提交再打包为零差异。

四件冻结作者目标与最终非作者审稿／账本均按原字节保留。历史 pending、读取范围和来源归属不改写。采用仅限本批53组新独审核定的 FPC 留色点命中子费用、PRJ 物理共同子测度与单次普通预算 L1 比较。零留色核、完整逆评分、投影超额和 nonattachment 仍未付清；P52 后续工作没有自动采用。

当前回执只记录上述已经发生的内容发布和核验，自身承载提交与回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-path-retention-and-projected-attachment-2026-10-09.json)。原始 O1–O5 全部开放。


## 7. P51 回执之后的实际接续记录

此节仅记录后续已发生事实与尚未完成的步骤，不采纳 P52/P53 新数学结论。P51 的冻结正文、来源、完整独审和注册结论均保持原状。

P51 回执 [c689fbf6](https://github.com/ACACIA0047/ising-model/commit/c689fbf6fd52e248f6957b743cfca9bd8c42d070) 已于 2026-10-09T14:34:27Z 提交，parent 为本批内容 b4f213f7。2026-10-09 14:35:22 UTC 完成4个改变文件的全部 UTF8/blob 回读、完整15,439项父子树 SHA/type/mode 检查，以及1,435个本 unit 文件的零差异再打包。此前内容与回执的 expected-head、force=false 更新均一次成功。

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
