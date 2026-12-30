# Ising 3.3.1 · P50：源承载穿越的原完成子费用与带符号分配差额

本批采用两项经过新一轮完整非作者审阅的推导。SBA 将源承载穿越的一部分接回真实原第一电流，并支付保留连接概率因子的子费用；SAG 将后回答的逆条件概率费用与一个连接载体作精确比较，比较误差由原普通损失支付。两项仍各有未付的原平均，原始非高斯共形标度极限问题保持 **OPEN**。

## 1. 原题与实际接续点

原题固定零场、单位最近邻耦合、三维临界自由 Ising 态。须证明存在固定常数 \(c_{\rm field}>0\) 与指数 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c_{\rm field}a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
对全部实数网格 \(a\downarrow0\)，无需抽子列地在 \(\mathcal S'(\mathbb R^3)\) 中依分布收敛，且所有有限组实 Schwartz 测试函数的全部混合矩收敛。这个同一个最终场须有非 Gaussian 边际，满足完整标量 OS／欧氏不变／反射正性／聚类要求；非对角 Schwinger 层级须光滑，二点函数为 \(|x-y|^{-2\Delta_\sigma}\)，并对全部允许的 Möbius 变换，含特殊共形变换，满足题定共变式。固定纯幂、全实网格唯一极限、非高斯、完整 OS、全共形五项均未闭合。

本 unit 沿用 [P49](ns-source-free-through-and-completion-2026-10-09.md) 的真实已发布结果。内容提交为 [858d631248beab3d95d620b7bd8f63a357fa3aaa](https://github.com/TheorySwampland/ising-model/commit/858d631248beab3d95d620b7bd8f63a357fa3aaa)，时间 2026-10-09T13:35:31Z；14 个改变对象、9 个新增对象均已逐个回读完整 UTF8 及 blob，并检查完整父子树作用域。回执提交为 [1a44e7cb07fd52bd2a182731f8d1e244a7c3cda9](https://github.com/TheorySwampland/ising-model/commit/1a44e7cb07fd52bd2a182731f8d1e244a7c3cda9)，时间 13:39:46Z；4 个改变对象同样完整回读，13:41:20 UTC 完成验证，两次 own 再打包均为零差异。内容与回执分别保留其前一 own 发布后发生的 291、175 条同行叶变化。

P50 起始只读 main 为 c32d247a473ce3c0b93639282cd39a6ce75cb67a，完整树 14751 个条目、13 个平等 unit；own 1417 个 canonical 文件与 P49 回执一致，另有 33 条同行叶变化。集成前再次只读 main 为 1c3a6cbe255be6c3823fcbd6295b958ee398ffc3（13:54:12Z），树 69b2aef4a8aee5a927ad111e921c33113647fbf8 共 14842 个条目；own 未变，较起始又有 107 条同行叶变化。所有改变的子树均完整取得，未变子树仅在 SHA 完全相同时复用。此库存核对不代表新读了所有同行证明。

本批仅改变 Ising 3.3.1 的既定目录。各 unit 的地位相同，采用程度由实际假设、证明和来源决定。

## 2. SBA：补入目标电流后，保留真实源和连接归一化

[SBA 正文](../work/ns-source-bearing-through-allocation.md) 从 P49 的源承载穿越费用 \(\mathcal R_R^S\) 接续，仍使用原对数目标球半径。固定原前缀，在删除此前查询边后的 \(H\) 上记
\[
X=\{x\}\triangle\{y\},\quad B=S\triangle X,
\qquad s=g_H(S),\quad s'=g_H(B),\quad g=G_H(x,y).
\]
辅助第一电流的源是 \(B\)，并有一个独立真空电流。源承载事件同时要求目标在二者 union 中不连通、存在外部穿越、相关完整分量承载源。此时不能直接重着色成源 \(S\)：固定 total-current 的源可行性会在目标分离分量上失败。

SBA 加入一个仅用于该固定前缀恒等式的独立 \(X\)-电流。两个有源电流之和 \(N\) 的边界成为 \(S\)。固定可区分整数复制边的颜色分配给出精确总电流律
\[
dP_H^{B,X}(N)
=\frac{1}{c}\mathbf1_{\{x\leftrightarrow y\}}
 dP_H^{S,\varnothing}(N),
\qquad
c=\frac{s'g}{s}=R_k\kappa_kG_0(x,y)^2\in(0,1].
\]
这里的 \(c\) 是源分配的连接概率，不是原题的场归一常数，也不是四阶矩比。重着色后的第一电流带有连接倾斜；不能把上式的 \(1/c\) 去掉。

正向所加目标电流、反向所用真空电流及原辅助真空彼此有明确身份。真实第二电流仍以源 \(S_2\) 分布，真实已查询整数大小仍全部保留。反向分配后，只有额外要求同一真实第一电流把源标记接到所选穿越端口，原 genealogy 才能把该端口接回原完整分量 \(K\)。新增的辅助电流不属于 \(K\)。

令 \(a_{\rm rec}\) 为这部分成功接回的辅助概率，\(p_*\) 为实际 heavy 第一答案的概率，\(j\) 为反向核在原完成空间上的评分。正文证明
\[
c\,a_{\rm rec}
=E_{\rm orig}[\mathbf1_{\rm heavy}j],
\qquad 0\le j\le\mathbf1_{\operatorname{Bad}_L},
\]
从而在原 actual \(h\)、原 far mask、原 Gaussian 标记平均下，
\[
\boxed{\quad
\mathcal H_{\rm Far}(c\,a_{\rm rec})
=E_P\sum_k h_k\mathbf1_{\rm Far}p_*j_k
\le\Lambda_R b_R(L)=o(1).
\quad}
\]
这里 \(b_R(L)\) 使用满足端口几何的既有原邻域预算，必要时按正文增大一格。上界不需要额外假设一个正接回比例。

但原费用是无权 \(a_{\rm rec}\)。其精确式仍为
\[
\mathcal H_{\rm Far}(a_{\rm rec})
=E_P\sum_k h_k\mathbf1_{\rm Far}\frac{p_*}{c_k}j_k,
\qquad
\mathcal R_R^S
=\mathcal H_{\rm Far}(a_{\rm rec})
+\mathcal H_{\rm Far}(a_S-a_{\rm rec}).
\]
两项都是有限非负原平均，目前均未得到趋零上界。原系数中的 \(s_2/s'\) 与新增的 \(s/(s'g)\) 都保留。旧 CR 域只能给 \(c\le\delta^{2\alpha}\)；当 \(\alpha>0\) 时这还表明它可能很小，不能据此得到所需下界。

RI 的全局再插入与 matching correction 作为比较来源保留归属；SBA 的固定前缀补入具有不同的条件化法则，未把二者混为同一证明。

## 3. SAG：在实际有符号差额上支付比较误差

[SAG 正文](../work/ns-signed-allocation-gap.md) 固定 PAK 的真实 heavy 后回答源 \(A\) 及互补辅助源 \(C\)，并记翻转查询端点后的另一对源为 \(A',C'\)。正、负扇区系数为
\[
P_*=g_D(A)g_D(C),\quad Q_*=g_D(A')g_D(C'),\quad
|\mathrm{minor}|=P_*-Q_*>0,
\qquad r=Q_*/P_*\in(0,1).
\]
实际前缀系数 \(W\) 保留四个 Gaussian 权重、factorial 比、\(s_2/s'\)、原 \(L\) 和 retained mask。定义非负有限指标测度
\[
\mathcal H(q)=\sum_{\mathcal I_+}W|\mathrm{minor}|q
=E_P\sum_{k<\nu}h_km_kq_k,
\qquad \mathcal H(1)=J_0\le3.
\]
所有等式先在该原指标测度上证明，不先取两条大 Gaussian 载体的绝对值。

令 \(\varpi\) 是正源对的 disconnected/source-hit 概率，\(\varpi_-\) 是负源对的相应不连通概率。令 \(c_{\rm conn}\) 为正源对查询两端连通概率。固定 total-current 的 allocation 在连通扇区保留源可行性，故
\[
c_{\rm conn}=r(1-\varpi_-).
\]
另令 \(M_0\) 为正源对不连通且不 hit 源的未归一化质量，
\[
z=\frac{M_0}{|\mathrm{minor}|},\qquad
\omega=(1-z)_+,
\qquad
\varpi=1-c_{\rm conn}-(1-r)z.
\]
此处 \(c_{\rm conn}\) 与 SBA 的 \(c\) 属于不同图／源／条件空间，本批没有认同它们的恒等式。

通过带符号余项
\[
\zeta_{\rm gap}
=\frac{r}{1-r}(\varpi-\varpi_-)=c_{\rm conn}-rz,
\qquad
\kappa_{\rm gap}=c_{\rm conn}-\omega+\varpi
=rz-(z-1)_+,
\]
得到 \(0\le\kappa_{\rm gap}\le\min(1,z)\)。原普通损失恰支付
\[
\mathcal H(z)=N_{0,\mathrm{active}}
\le N_0\le t^{-2}\ell_R.
\]
必须保留 active 下标：minor 平局时实际 \(h=0\)，但未剪掉的 \(M_0\) 可以为正，故不能把它写成与全部 \(N_0\) 相等。

正负部分在此有限指标测度下分别可积：\(\mathcal H(\zeta_+)\le3\)、\(\mathcal H(\zeta_-)\le t^{-2}\ell_R\)。对任意同一前缀上的 \(0\le f\le1\)，才可合法写出带符号恒等式及其绝对误差。未展开的两个 \(P_*\)、\(Q_*\) 全部载体仍可能各自不可积。

## 4. 原第一色 attachment 与未付连接载体

令 \(T_L\) 表示 PAK 中同一真实第一电流在该 union 内已有源到目标球的路径；
\[
f_L=\frac{P^{A,C}(B_+\cap T_L)}{\varpi}
\quad(\varpi>0),
\]
零概率时按正文取零。\(f_L\) 是固定前缀上的条件概率，实际第二电流和全部 queried counts 未变。

SAG 分别保留
\[
C_{\rm attach}=\mathcal H(f_L\omega),\qquad
U_{\rm RN}=\mathcal H\bigl(f_L\omega(1-\varpi)\bigr),
\]
以及真正可按原邻域事件支付的
\[
B_{\rm attach}=\mathcal H(f_L\varpi)
\le\min\{J_0,\Lambda_Rb_R(L)\}.
\]
这个 \(B_{\rm attach}\) 是原 actual-h 的子费用，但一般不是 \(C_{\rm attach}\) 的子项，不能直接从后者扣除。连接载体定义为
\[
K_{\rm conn}=\mathcal H(f_Lc_{\rm conn})\le3.
\]
它是 disconnected 条件概率与另一个未条件连通概率的乘积；不能把它当作同一对电流同时 disconnected 和 connected 的事件，也不能据此认定目标已进入原 \(K\)。

已审结论是
\[
-t^{-2}\ell_R
\le C_{\rm attach}-K_{\rm conn}
\le\Lambda_Rb_R(L),
\]
以及更精确的单份普通损失预算
\[
\boxed{\quad
\mathcal H\!\left[f_L\left|
\omega(1-\varpi)-c_{\rm conn}\right|\right]
\le t^{-2}\ell_R,
\qquad |U_{\rm RN}-K_{\rm conn}|\le t^{-2}\ell_R.
\quad}
\]
最后一式没有邻域体积误差。它把逆条件化剩余与连接载体在原加权意义下精确联系起来，但 \(K_{\rm conn}\) 仍未付，整个 \(\mathcal R_R^{\rm post}\) 也未付。

## 5. 来源、阅读与采用边界

[新完整审稿](../work/review-p50-through-allocation-and-signed-gap.md) 的目标恰为 SBA 正文 223 LF／账本 257 LF、SAG 正文 429 LF／账本 617 LF，共四件。唯一非作者审者 p42_nonauthor_review 给出 **PASS，41 组分析核验**：SBA 16、SAG 22、共同 3；无必需数学修补、无未解决阻塞、无必需非数学采用注释。Root 与两位贡献者均在作者侧，作者通读不增加独审票。

审者新完整读取四件目标，另新读 RI 246、PAK 306、SHR 322、CGN 193，共 1067 个不同源正文 LF；其余实际旧读取按原记录保留。14 个来源身份与 2 个 main／ledger 绑定合计 16 项仅为元数据检查。9 件 P49 旧作者／审稿及 P50 早期准备原件保持冻结。Root 已完整读取最终审稿 346 LF、JSON 1439 LF、最终交付身份 523 LF，所有最终范围均完整无截断。Root另新完整读 RI 246 LF；首次组合输出的末尾截断已用完整 124–246 重读修复。

源账与历史原件保存在 [P50 来源包](../input/sources/p50-through-allocation-and-signed-gap.json) 及两篇正文各自来源包。作者原件保留探索期和 pending 字样，最终审稿保留其冻结时的发布信息范围；随后实际发生的 P49 发布由本 wrapper 另记，不倒填旧原件。没有数学程序、数值模拟或自动证明。

同行只读 intake 区分深度：root 完整读取 3.3.3 的 SIE canonical 499 LF 与审稿 188 LF，并按主文范围查阅 ADC Theorem 5.6／(5.24) 的 relative IR 陈述；SIE 的 all-real 四阶矩比离 1 的间隙、选定尺度上的初始 overlap 下界保留其原适用域。它不是 Binder 下界，未给任意 Gaussianizing 序列与该尺度集交会，也未识别本算法的 \(n_A\)。其 RA／SD／FVR 祖先没有在本批获 root 新完整通审。3.3.4 第43批仅完整读报告 200 LF，未新读所链接 LC／early-clock 主稿和审稿；报告仍留下 \(\lambda_R\) 级早查询窗。这些 intake 都不进入 SBA／SAG 的证明前提，不增加本批独审票。

两个新结果都先固定可行有限源与有限删除，通过已建立的完整有限分量数据和可数空间 TV 构造临界分配核；再在已经构造的原临界完成法则上评价非局部事件。没有用裸弱收敛传递 disconnected／原 \(K\) 事件，没有断言任意三个或更多电流的 union 有限。每个固定实 \(R\) 下先保留全部 Gaussian 标记、相同标记和空源约定，再谈 \(R\) 极限。

## 6. 当前剩余工作与发布状态

原主路线继续追踪同一 stopped source-response 的真实费用。SBA 尚需处理 \(p_*/c\) 的实际原平均及未接回部分；SAG 尚需支付连接载体或同一物理完成基准上的逆密度超额，以及未 attachment 部分。P51 的第一源路径留色、原第一电流上的完整投影正在单独推进；它们不属于这四件已审目标，不作为 P50 前提或自动组合结论。

原 lower-bound 路径中的假设／IP-H、正 \(n_A\)、retained-test 和 native capture 条件仍按原合同保留，\(J_0\) 没有新正下界。整个 \(I_R^{\rm ball}\)、信息费用上限、同一个最终极限场的非高斯性以及 O1–O5 均未因此解决。唯一 challenger 仍为固定 \(L\)、不换 reference 的原平面 fine-count KL，未增开第三条路线。

结构检查已通过：1,426 个 canonical 文件、144 条当前记录、289 个 claims、67 个 sources；991 个当前依赖路径、986 个 blob pins、3,418 个 Markdown 本地链接、13 个负控制，以及 10 组／46 个恢复成员均通过。它只核声明结构、来源绑定和字节，不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [b205c07d5dbcd9fff75e1f5be864ad7c9b9f17b2](https://github.com/TheorySwampland/ising-model/commit/b205c07d5dbcd9fff75e1f5be864ad7c9b9f17b2) 已于 2026-10-09T14:03:26Z 使用实际 parent 1c3a6cbe255be6c3823fcbd6295b958ee398ffc3、expected-head 与 force:false 一次成功更新远端 main；tree 为 6f932075249c2d78f08595c01e2a68d9315f1041。随后于 2026-10-09 14:04:39 UTC 完成不可变回读。

14 个改变文件的全部 UTF8 正文与 blob 均精确匹配；其中 9 个新增，零删除、零范围外叶变化。完整父子树全部 SHA／type／mode 逐项核对，差异精确限于本 unit 的预期文件及必要祖先 tree。内容 parent 保留 P49 回执以来其他 unit 的 140 条叶变化。新 own subtree 为 53fedac4679e5476d4ff54a85a116ff2c9a39a41，1,426 个 canonical 文件相对该提交再打包为零差异。

四件冻结作者目标与最终非作者审稿／账本均按原字节保留，历史 pending、读取范围和来源归属不改写。采用仅限本批 41 组新独审核定的 SBA 连接加权原完成子费用、SAG 单份普通损失支付的带符号比较。逆连接概率、连接载体及未附着剩余仍未支付；P51 后继没有自动采用。

当前回执只记录上述已经发生的内容发布和核验，自身承载提交与回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-through-allocation-and-signed-gap-2026-10-09.json)。原始 O1–O5 全部开放。

