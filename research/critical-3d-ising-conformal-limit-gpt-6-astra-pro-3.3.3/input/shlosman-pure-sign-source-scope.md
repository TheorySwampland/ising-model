# Shlosman 纯零场混合偶 cumulant 符号：原始来源、重复标签与读取缺口

第53批保存此230-LF来源范围报告及条件重复标签证明。Root 已全文读取，并另核官方出版摘要；完整原证明访问缺口保持。下文无发布／scratch等语句为原冻结阶段的历史事实。[采用角色与来源](hard-boundary-and-peer-source-audit.md)。

2026-10-08 UTC。Ising 3.3.3。只读来源核查者：review_native_initial_cost。任务由 root 指派。本文是新的来源范围记录，不修改既有 NI、RP、UE 作者或审稿，不修改其他 unit，也不发布。

## 1. 结论与证据等级

**本次不能签发“已完整审过 Shlosman 原证明”的结论。** 已直接读取 1986 年 CMP 论文的 Springer 官方摘要与出版元数据，确认论文宣布纯 Ising 偶 Ursell 函数的交错符号，并说明证明使用 random-current 表示与组合论。完整八页正文、Theorem 1 的全部模型设定和组合证明未成功取得；官方摘要本身不能充当任意有限图、任意非负非均匀 pair 耦合的逐条假设核对。

本次已完整读取 3.3.4 第十三批 OP 正文及其对应独立审稿。两者都明确把 Shlosman 符号保留为已有文献输入，没有声称重新审核其完整原证明。其引述不构成本次的原始证明证据，也没有冒充这种证据。

**重复物理标签本身可以合法处理。** 第 4 节从有限正耦合附加叶子给出精确 cumulant 比例；第 5 节重建 OP2 的纯局部磁场导数递推。它们都不调用 CJN 的耦合导数结论。附加叶子法在每个固定有限耦合下已经精确成立，无需令耦合趋于无穷。OP2 的正确范围是 \(m\ge2\)，二阶重标记必须单列为 \(\kappa_2(\sigma_i,\sigma_i)=1\)。

| 待核查事项 | 当前可签发的状态 |
| --- | --- |
| Shlosman 原始论文存在、出版身份与摘要的交错符号声明 | 官方原始出版页已直接核对 |
| 原 CMP Theorem 1 的完整假设 | 未取得，不能声称逐条完成 |
| 原 CMP 八页完整证明 | 未读到，明确保留访问缺口 |
| 3.3.4 OP 及对应审稿的来源边界 | 两篇全文已读，边界准确 |
| 从任意有限 pair 铁磁图上的 distinct-label 符号扩展到任意 formal list | 两种独立代数证明完成，条件前提明确 |
| mixed-spin 符号与 CJN coupling monotonicity 的区分 | 已核对，没有替换 |
| 新的高阶增长或 Binder 指数结论 | 本任务不构造、不认证 |

这个访问缺口不是 Shlosman 定理的反例，也不是对 OP 的错误判决。后续可以继续将其列为清楚注明的已发表文献输入；若要升级为“本批完整原始证明已审核”，必须先取得正文并补齐第 7 节的项目。

## 2. 精确 peer 对象与实际读取范围

固定发布提交为 382b3989a70285297ff94b973c20ebdf05b0f181，tree 为 7fe419cb86e9f6428225dbd776c7e989cdb8bea2。这是本次读取的发布版本。OP 正文自己记录的研究起始 checkpoint 是 3e02da8521761cc4eb9cde1e75f6026c16565fb2；二者用途不同，没有混用。

### OP 正文

[fixed-odd-positive-source-audit.md](https://github.com/TheorySwampland/ising-model/blob/382b3989a70285297ff94b973c20ebdf05b0f181/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/fixed-odd-positive-source-audit.md)

- 31,717 bytes，394 LF。
- SHA256：bff3395a9092b6df6f73ed7cc7a3d7d62de184e78d68b655004f59ecfb8b29e5。
- Git blob：e5e536b6dbc6c1cd04536f0403010415a3d68a77。
- 本任务前段经 GitHub plugin 实际全文读取全部 394 LF；冻结前又复读第 1–135 行，核对 OP1、OP2 和原实验上下文。完整读取不等于对所有 OP 新结果作第二次独立认证。
- §2 区分 Shlosman pure Ursell sign 与 CJN coupling derivative；§4 在正源 contraction 前使用每个 formal spin tensor 项的统一符号；§6 的正源解析余项另有 Lee–Yang/Herglotz 来源。
- §2 已准确披露 Project Euclid 安全检查及原 Shlosman 全文未重新审核。

### 对应独审

[review-positive-source-combinations.md](https://github.com/TheorySwampland/ising-model/blob/382b3989a70285297ff94b973c20ebdf05b0f181/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-positive-source-combinations.md)

- 9,716 bytes，178 LF。
- SHA256：2f7d8b612b3920c85bbaa6433e6df921d951827ae1c1dd6b405cd3fd3c66a2ea。
- Git blob：bfe67e1dc7e5d7efad83079483e87aeb9eb3de9c。
- 本任务完整读取 ROP1–ROP6；冻结前再次全文读取全部 178 LF。
- 审稿明确限定于 OP §§4、6 的新组合，并明确没有重新打开或声称全文审核 Shlosman、CJN induction 或原 Lee–Yang 文献。
- ROP2 把 mixed pure-spin sign 作为 contraction 前提；没有对 projected residual 直接使用该符号。

本地两份 peer 副本由 plugin 返回的原始 UTF-8 内容保存，实际读回的 Git blob 与 plugin 一致。它们是证据副本，没有改写 peer 文件。本任务没有扩展读取 FO、RH、BQ 或 CJN 的全部历史证明；OP 对这些来源的陈述不能升级为本核查者逐篇重读。

## 3. 原始出版来源与实际访问结果

### S86：所引 CMP 原始论文

S. B. Shlosman, *Signs of the Ising model Ursell functions*, Communications in Mathematical Physics **102**(4), 679–686 (1986)，DOI [10.1007/BF01221652](https://doi.org/10.1007/BF01221652)。

[Springer 官方出版页](https://link.springer.com/article/10.1007/BF01221652)已直接打开，工具提供 199 行页面；直接核对了标题、作者、卷页、摘要、参考文献和日期。官方页列出的 issue date 为 December 1986，received 为 1 June 1985。摘要给出的符号为
\[
(-1)^{k+1}U_{2k}\ge0.
\]
它与 OP1 的 \((-1)^{m-1}\kappa_{2m}\ge0\) 有相同符号；两指数相差 2。摘要把证明路线归于 Aizenman random-current 表示与组合论。以上只是摘要声明的核对，不是读取到完整 Theorem 1。

官方页本次只提供 subscription preview，没有展开有限顶点集、非均匀 \(J_{uv}\)、外场、重复标签或极限的全部假设。

| 入口 | 本次结果 |
| --- | --- |
| [Project Euclid 原 PDF](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-102/issue-4/Signs-of-the-Ising-model-Ursell-functions/cmp/1104114545.pdf) | 打开后为 iframe；正常打开其公开跳转显示 additional security check，没有获得正文 |
| [Springer PDF](https://link.springer.com/content/pdf/10.1007/BF01221652.pdf) | 抓取超时；出版页显示订阅预览 |
| Project Euclid legacy article / legacy download | 未返回可读正文 |
| 官方 ADS 候选档案 1985CMaPh.102..679S | web 不可读；正常直接下载返回 HTTP 403；没有 PDF bytes |
| 对已索引 PDF 尝试标准 screenshot | 工具未识别为可截图 PDF，没有读到页图 |

搜索曾显示原 Euclid 扫描开头及一个 Theorem 1 的不完整片段。这是索引片段，不是完整正文读取；本文不以它补齐假设或证明。ADS 的年份标识没有被用来更改 Springer 官方出版年份。

**本次没有原 CMP PDF 的 bytes、SHA256 或 Git blob 可以提交；来源清单对应字段为 null。** 不用访问错误页的哈希冒充论文身份。

### S87：另一个作者原始出版文本

Math-Net 的作者目录和原出版条目列出：

S. B. Shlosman，*Representation by random graphs and signs of the Ursell functions*，Dokl. Akad. Nauk SSSR **292**(5), 1074–1077 (1987)，Math-Net [dan8262](https://www.mathnet.ru/rus/dan8262)。

该官方档案列有四页全文 PDF，并给出收到日期 21.10.1985。原文俄语题名为“Представление через случайные графы и знаки функций Урселла”。[PDF 地址](https://www.mathnet.ru/links/91ef4ab31e539412eb8cb192d55400f6/dan8262.pdf)在搜索中可见开头的 cumulant 定义；直接打开、官方另一语言入口和正常下载本次均失败，下载返回 HTTP 502。未读到完整四页，也没有 PDF bytes。

S87 是作者本人的另一个原始文本，不是 S86 的八页正文。本次不把它当作已读原证明，也不以其存在等同于核验 S86 的范围。

### 来源使用纪律

CJN coupling derivative 没有用于证明本文任何符号；CJN 对 Shlosman 的转述也没有被当作原证明。第三方书目镜像只用于寻找原始入口，没有被当作定理证据。所有失败均记录为访问事实，不解释为论文数学内容的缺陷。没有尝试绕过安全检查或订阅限制。root 要求停止重复尝试后，不再进行额外检索或下载。

## 4. 重复物理标签：有限叶子法的完整重建

这一节是独立代数核对。前提明确为：

> **Distinct-S 前提：** 在每个有限零场 Ising pair 铁磁图、任意有限非负耦合下，对两两不同的 \(2m\) 个顶点，混合 cumulant 具有 \((-1)^{m-1}\) 符号。

Distinct-S 的完整原始证明没有由本次源读取获得。本节证明从该前提到有重复物理标签的结论；不循环使用待扩展结论。

令 \(V\) 有限，\(\sigma_v\in\{-1,1\}\)，
\[
\mu_J(\sigma)=Z_J^{-1}
\exp\!\left(\sum_{\{u,v\}\subset V}J_{uv}\sigma_u\sigma_v\right),
\qquad 0\le J_{uv}<\infty.
\tag{S1}
\]
取任意 formal list \(x_1,\ldots,x_{2m}\in V\)，容许物理位置任意重复。对每个 formal position \(\ell\) 引入全新叶子顶点，spin 为 \(\tau_\ell\)，只增加边 \((x_\ell,\tau_\ell)\)，耦合固定为任意有限 \(K_\ell>0\)。

对每个给定的原 spin 配置，求和全部叶子恰为
\[
\prod_{\ell=1}^{2m}
\sum_{\tau_\ell=\pm1}e^{K_\ell\sigma_{x_\ell}\tau_\ell}
=\prod_{\ell=1}^{2m}2\cosh K_\ell.
\tag{S2}
\]
所以原 \(\sigma\) 的 marginal **精确不变**。条件于原 spins，各叶子独立，并且
\[
E[\tau_\ell\mid\sigma]=t_\ell\sigma_{x_\ell},
\qquad t_\ell=\tanh K_\ell>0.
\tag{S3}
\]
于是每个 formal subset \(A\) 都满足
\[
E\!\left[\prod_{\ell\in A}\tau_\ell\right]
=\left(\prod_{\ell\in A}t_\ell\right)
E\!\left[\prod_{\ell\in A}\sigma_{x_\ell}\right].
\tag{S4}
\]
这里没有把 cumulant arguments 合并；这是普通 moment 的等式，允许物理 spin 重复。

应用 labelled partition 的 cumulant 定义
\[
\kappa(Y_1,\ldots,Y_n)
=\sum_{\pi\in\mathcal P([n])}
(-1)^{|\pi|-1}(|\pi|-1)!
\prod_{B\in\pi}E\!\left[\prod_{\ell\in B}Y_\ell\right].
\tag{S5}
\]
每个 partition 项中，每个 formal position 恰出现一次，因此
\[
\kappa(\tau_1,\ldots,\tau_{2m})
=\left(\prod_{\ell=1}^{2m}t_\ell\right)
\kappa(\sigma_{x_1},\ldots,\sigma_{x_{2m}}).
\tag{S6}
\]
左边是增广有限零场非负 pair 模型中不同顶点的 cumulant；乘数严格正。Distinct-S 立即给出
\[
(-1)^{m-1}\kappa(\sigma_{x_1},\ldots,\sigma_{x_{2m}})\ge0.
\tag{S7}
\]

该方法合法处理任意重复次数、全重合标签、孤立原顶点和零原耦合；唯一调用的深层符号输入是 Distinct-S。无需 strong-coupling limit、CJN coupling differentiation、空间嵌入或新的 volume exhaustion。增广图仍须落在原 distinct 定理的图类中；因此不能用一个只覆盖固定 lattice 邻接结构的未核对声明自动代替 Distinct-S。

## 5. OP2 的完整递推重建与二阶基例

令
\[
F(h)=\log\sum_{\sigma}
\exp\!\left(\sum_{\{u,v\}}J_{uv}\sigma_u\sigma_v+\sum_v h_v\sigma_v\right).
\]
只用 \(\sigma_i^2=1\)，在所有有限 \(h\) 上都有
\[
\partial_i^2F=1-(\partial_iF)^2.
\tag{S8}
\]
这是局部磁场导数恒等式，与对 pair 耦合求导不同。

固定 \(m\ge2\) 与 formal list \(\mathbf x=(x_1,\ldots,x_{2m-2})\)。把 \(\prod_{\ell=1}^{2m-2}\partial_{x_\ell}\) 作用于 (S8)；由于至少求了两次导数，常数 1 的导数为零。按 formal positions 作 Leibniz 展开后在 \(h=0\) 取值。零场全局 spin-flip 对称性使奇数阶 cumulants 消失，只保留 \(|A|\) 为奇数的项：
\[
\kappa_{2m}(i,i,\mathbf x)
=-\sum_{\substack{A\subset[2m-2]\\|A|\ {\rm odd}}}
\kappa_{|A|+1}(i,\mathbf x_A)\,
\kappa_{2m-1-|A|}(i,\mathbf x_{A^c}).
\tag{S9}
\]
这就是 OP2。即使 \(\mathbf x\) 中还有 \(i\)，或有其他重复物理标签，按 formal subsets 求和也保留正确 Leibniz 重数；不能改成不同物理顶点的子集和。

两个因子的阶数都是至少 2、至多 \(2m-2\) 的偶数。分别记为 \(2a,2b\)，则 \(a+b=m\)。强归纳的两个符号给出乘积符号 \((-1)^{m-2}\)，外面的负号再给 \((-1)^{m-1}\)。没有重复的 \(2m\)-list 用 Distinct-S；有重复的 list 选择一对重复位置，用 (S9) 降至严格低阶。按阶数归纳即覆盖全部 formal lists。

**二阶必须单独写出。** 若 \(m=1\)，没有额外导数，(S8) 右侧的常数 1 不能删除。在零场
\[
\kappa_2(\sigma_i,\sigma_i)=1.
\tag{S10}
\]
OP2 若脱离高阶语境被应用于 \(m=1\)，右侧空和为零，会出错。当前 OP 后续定义及对应审稿均以 \(m\ge2\) 进入高阶部分，因此这是引用时应显式补上的范围限定，没有据此判定 OP 高阶结果失效。

全重合且零 pair 耦合时也不能声称 cumulant 消失。一个对称独立 \(\pm1\) spin 有
\[
\kappa_4(\sigma,\sigma,\sigma,\sigma)=-2,\qquad
\kappa_6(\sigma,\sigma,\sigma,\sigma,\sigma,\sigma)=16.
\tag{S11}
\]
这些值由 \(\log\cosh h\) 的导数或 (S9) 直接得到，恰与交错符号相符。把普通产品 \(\sigma_i^2=1\) 提前合并成 cumulant argument 不合法。

## 6. 所需模型范围与可独立补齐的连续性步骤

### 有限非负 pair 耦合

若原 distinct 定理覆盖任意有限顶点集上的严格正 \(J_{uv}\)，则零耦合可用 \(J_{uv}+\varepsilon\downarrow J_{uv}\) 补齐：有限 partition function 始终为正，所有有限 moments 连续，固定阶 cumulant 是它们的有限多项式，闭的符号不等式保留。缺边和不连通图由同一步处理。

这只补齐“严格正到非负”的边界，不会把固定最近邻／平移不变耦合类扩展成任意 pair 图。原文究竟从何种图类出发须读到模型定义；当前官方摘要不能回答。任意有限非负实数耦合不等于任意符号耦合，反铁磁边没有进入前提。

### 零场与无条件 law

(S9) 的 parity 删项使用零场 spin-flip 对称性。一般外场和条件于已揭示 spins 后的 law 不能未经另证直接套用。单个带场 spin 已显示差异：令 \(t=\tanh h\)，
\[
\kappa_4(\sigma)=-2(1-t^2)(1-3t^2),
\]
当 \(t^2>1/3\) 时它为正。这一直接计算说明零场四阶负号不会自动延伸到任意条件场。本文不把 NI 中的 signed-pin DSS 比较引入此处。

OP §4 需要的是先对原纯 spin tensor 使用符号，再与非负 source 权重收缩。对 signed projected residual 或任意带符号 source，逐项绝对值等于同一个 scalar cumulant 的步骤不能从纯 spin 符号自动得到。本核查不据此推导新的高阶预算。

### 固定 list 与原 free-volume 极限

一旦有限图的符号作为外部输入成立，对固定有限物理 list，若零场 free finite-volume laws 按 cylinder moments 收敛，则每个固定 joint cumulant 由 (S5) 连续通过极限。这是固定 list 的极限，不涉及无限阶、随体积增长的标签族或交换无穷 cumulant 展开。

对于固定绝对可和 source，先有限支撑截断，再利用 \(|\sigma_x|=1\) 的确定尾界处理固定阶 moments 和 cumulants。这给出可独立核对的 passage，不要求高阶常数在阶数上一致。没有在此导出增长改善，也没有把一般无限体积对称 Gibbs 混合态一概等同于指定的 free-volume limit。

## 7. 尚需补齐的原始证明审核

要将此来源从“外部已发表定理”提升为本 unit 新完成的完整原始证明审核，尚需实际取得 S86 全文，并完成：

1. 读到模型和 Ursell 定义，核对 finite graph、二体耦合非负、零场、spin 规范和 distinct / repeated 参数约定；如只写严格正，明确采用第 6 节连续性。
2. 逐段读取 Theorem 1 的完整陈述与全部证明，不只摘要或搜索片段；核对 partition normalization、current sources、组合系数和符号约定。
3. 对证明引用的组合引理及适用图类逐项重建，明确哪些在文中证明、哪些需另读前引文献；任何 source switching 条件不能由猜测补齐。
4. 将原文 distinct-label 范围与第 4 或第 5 节接好，明确二阶基例；不调用 CJN coupling derivative 修补原始来源链。
5. 冻结实际读取的 PDF bytes、页数、SHA256、Git blob 及准确阅读页码。若使用作者 S87 另文提供证明，按其真实文本独立记录，不宣称已读 S86 的缺失八页。

当前没有实现这些步骤所需的完整正文。所有原文身份缺失字段按缺失记录，不伪造读取范围，也不把摘要宣称转写成自己已验证的证明。原三维临界 Ising 非高斯共形标度极限未由本任务解决；本任务只澄清一项已被使用的外部符号输入及其形式标签边界。
