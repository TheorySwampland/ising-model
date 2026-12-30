# P38：固定局部源混合与实际第二次查询

本批继续 **Ising 3.3.1** 的原 NS 源信息／active capture 路线，接续 [P37](ns-noninitial-disagreement-and-terminal-energy-2026-10-09.md)。两项具体进展是：核准三维临界 current 的固定局部 IIC 输入，并证明固定奇自旋插入、固定有限删边的相关比值极限；同时，支付原 NS 第二次查询的一类真实远端子情形，精确写出其余合法分支留下的多源比值差。原始三维非高斯共形标度极限的 **O1–O5 仍全部开放**。

完整独立非作者审阅已通过：LM180／作者台账227 LF、SQ257／作者台账219 LF 全文均为 PASS，无需修改冻结作者数学正文；新审稿161 LF、JSON622 LF 另列15组解析检查与16个实际读取依赖条目。此前未完成的审稿草稿未被采用。Panis 的 posted-version 和局部有限盒修正条件属于本次采用范围。

结构检查已通过：1,320 个 canonical 文件、121 条当前记录、251 个 claims、66 个 sources；809 个当前依赖路径、804 个 blob pins、3,129 个 Markdown 本地链接、13 个负控制、10 组／46 个恢复成员均通过。此检查验证声明结构、链接、pins 和恢复字节，不认证数学证明或依赖声明的完整性。

### 已发生的内容提交与完整回读

内容提交 [108d3385d76dc0d59ef731bce770c96f4045f1fd](https://github.com/TheorySwampland/ising-model/commit/108d3385d76dc0d59ef731bce770c96f4045f1fd) 已于 2026-10-09T04:48:44Z 使用最新实际 parent 9d7a97e419f894315d7f5bdb63cc441cda47dfc8、expected-head 和 force:false 成功更新远端 main；tree 为 7d18ce096fb50a51e1ca11fb9614f847eda80a30。随后于 2026-10-09 04:49:11 UTC 完成不可变回读。

14 个变更文件的正文与 blob 全部精确匹配；新增 9 个，零删除，零范围外变化。完整父子 tree 的 SHA、type、mode 已逐项核对，差异精确限于本 unit 与必要祖先 tree。内容 parent 保留 P37 回执之后其他 unit 的 15 项文件变化。新 own subtree 为 2a0154d68fa3dbc45c937a45e043f9d1adc83ff2，1,320 个 canonical 文件重打包差异为零。

当前回执只登记已经发生的内容发布和验证事实，其自身的承载提交与后续回读待实际发生后另记，不预填未来 hash。见[机器回执](ns-local-source-mixing-and-second-query-2026-10-09.json)。原始 O1–O5 仍全部开放。


写入前只读核对远端 main [9d7a97e419f894315d7f5bdb63cc441cda47dfc8](https://github.com/TheorySwampland/ising-model/commit/9d7a97e419f894315d7f5bdb63cc441cda47dfc8)；本 unit 的 1,311 个 canonical 文件仍与 P37 回执精确相同，其间其他 unit 的 15 项文件变化均保留。没有假定旧会话有缺失未发布成果。实际发布仍使用届时最新 parent 和非 force expected-head 更新。

完整证明为 [固定局部奇源比值 LM](../work/fixed-local-odd-source-ratios.md) 与 [实际第二次查询 SQ](../work/ns-second-query-source-disagreement.md)；完整审阅、来源量词与冻结身份分别见 [P38 审稿](../work/review-p38-local-mixing-and-second-query.md)、[review JSON](../input/peer-audits/p38-proof-review.json) 和 [本批来源记录](../input/sources/p38-local-mixing-and-second-query.json)。旧作者稿中的当时待审状态、旧文件名和日期按原字节保留，当前采用结论由这些独立记录覆盖。

## 原目标与当前预算

目标仍是临界零场、单位最近邻耦合、自由无限体积的 \(\mathbb Z^3\) Ising 模型，存在固定 \(1/2<\Delta_\sigma<1\) 和固定正振幅，使固定幂次归一化磁化场沿所有实网格收敛，所有 Schwartz 混合矩收敛；指定极限须非高斯，满足完整 OS、欧氏与 clustering 条件，以及光滑分离点相关函数的完整共形协变，包括特殊共形变换。详见 [原问题](../input/problem.md)。本批局部 current 定理并不自动构造这个最终场。

沿用原四 Gaussian 标记、原记录概率 \(P\)、proper 第一色换源有限测度 \(N_1\)、初始 \(\Gamma=\xi P_U\)、全共同核密度 \(L\) 和 CR 原停止 \(\nu\)。首次失配有限测度仍为

\[
\mathfrak D_A(F)=E_P\sum_{k<\nu}L_kv_k\mathbf1_F,
\qquad 0\le L_k\le\mathbf1_A\min(\xi,R_k).
\]

此前 P36–P37 已支付其总质量、弱源二阶矩和初始查询，保留 \(k\ge1\) 的旧 \(n_A-o(1)\) 质量；沿原 residual answer 延续到终端后，SP 仍只给能量上界。当前需要实际剩余源信息的上界，或真正落在原终端 active 非负锥中的统一正重叠。

## 三维 primary 的确切适用范围

Romain Panis 的 [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2) 于 2025 年 11 月 27 日发布。Theorem 2.5 适用于 \(d\ge3\) 的临界最近邻零场自由 current：固定局部窗口、有限颜色数与误差 \(\varepsilon\) 后，存在足够远的外尺度，使每个非空颜色具有一对“一近一远”源的产品流满足局部／远端事件的**加性**混合界，并对任意远端源位置有一致替换界。Theorem 3.1 给出这些 fixed-local current 分布的无方向依赖 IIC 极限。

这一定理不要求本 unit 的 H/IP-H 选定族；因而也可用于该族。它没有给出三维显式 \(N(\varepsilon,n)\) 速率，也没有声明同一颜色任意多源的统一混合。Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4) 的 Theorem 6.4／§6.2 中定量 logarithmic 版本限于 \(d\ge4\)，未被移用于三维。

来源核查还保留一个具体指标更正：Panis §5 的 (5.23) 印作在 \(\Lambda_m\) 上取连接概率倒数最大值，但该处中间源可位于 \(\Lambda_M\)。正确的有限常数可以取

\[
C_M=\max_{u,v\in\Lambda_M}
\phi_{\beta_c/2}(u\leftrightarrow v)^{-1}<\infty.
\]

该步已经固定 \(r,m\)，又有固定比例 \(m/M\)，所以 \(M\) 也已固定。条件概率不等式与 \(\beta\ge\beta_c/2\) 单调性给出所需上界；随后选择 \(N\) 足够大，由 critical FK 无无穷簇令穿越概率趋零。这个 root 的局部修正单独记录并交非作者核验，没有假称原显示式逐字无误，也没有把所有祖先文献说成已递归独立复证。采用的是明确列出的 posted arXiv 定理及其有限局部后果。

## 固定奇插入：源变换只需有限条边

写 \(t=\tanh\beta_c\)。固定一个奇集 \(A\) 与参考点 \(a\)，选有限边集 \(\tau\) 满足 \(\partial\tau=A\triangle\{a\}\)。对 pair current 的奇偶变量 \(\eta_e=n_e\bmod2\)，有限自由图中的翻转双射给出

\[
\frac{g(A\triangle\{y\})}{G(a,y)}
=\mathbf E^{ay}B_\tau,
\qquad
B_\tau=t^{|\tau|-2|\eta\cap\tau|},
\qquad t^{|\tau|}\le B_\tau\le t^{-|\tau|}.
\]

先在固定远点 \(y\) 下取自由外盒极限，再用 Panis 的局部 current IIC 得到

\[
\frac{g(A\triangle\{y\})}{G(a,y)}
\longrightarrow L_{A;a}
=\mathbf E^{a\infty}B_\tau.
\]

极限与远点趋无穷的方向、序列及所选 \(\tau\) 无关；单个可行奇 monomial 的系数有严格正上下界。任意固定局部奇自旋函数可用有限 Fourier 展开处理，但其有符号线性组合的极限不必为正。局部窗口与翻转边数须先固定；该证明不提供随 NS 记录增长的统一误差。

固定有限删边也能严格处理。令 \(H=\mathbb Z^3\setminus F\)，参考点 \(a\) 在其唯一无穷分量中，并选 \(\tau\subset H\)。删边后的 parity law 等于原 pair parity law 在
\(D_F=\{\eta_F=0\}\) 上的条件律。局部有限重填给出与远端 \(y\) 无关的严格正下界
\(\mathbf P^{ay}(D_F)\ge q_*(F,a)>0\)，因此

\[
\frac{g_H(A\triangle\{y\})}{G_H(a,y)}
\longrightarrow
\frac{\mathbf E^{a\infty}[B_\tau\mathbf1_{D_F}]}
{\mathbf P^{a\infty}(D_F)}.
\]

重填证明显式保留有限映射的多重度；“奇偶为偶”没有被说成“integer current 为零”。若局部源不满足各分量的偶边界可行性，分子在足够远 \(y\) 下恒零；若参考点在有限分量，则远端 pair 分母为零，不能归一化。固定删边图各自有此结论，没有自动产生整个随机 growing-history 族的共同常数。

原格点的平移、反射及全方向极限进一步给出固定 \(z\) 的 \(G(z,y)/G(0,y)\to1\)。于是三局部一远端的 \(U_4/G\) 有极限，但仍含未确定的局部奇插入系数。固定删边后 singleton 系数也须保留，不能强置为 1；“比值存在”并不等于“Wick contrast 消失”。

## 为什么加性混合仍不直接支付宏观同色换源

若同色新增源可由完全位于 outer 区的有限边集 \(\upsilon\) 实现，令 \(j=|\upsilon|\)、\(W=B_\upsilon\)。对 inner 的 \(0\le f\le1\)，精确换源与 layer-cake 积分给出

\[
\mathbf E_{\rm changed}f=\frac{\mathbf E_Q(fW)}{\mathbf E_QW},
\qquad
|\mathbf E_{\rm changed}f-\mathbf E_Qf|
\le\varepsilon\frac{\operatorname{osc}(W)}{\mathbf E_QW}
\le\varepsilon(t^{-2j}-1).
\]

当 \(j\) 预先有界时，这是合法的同色插入推论。若需要连接两个相距宏观距离的远源，\(j\) 随尺度增长，指数因子仍在；三维定性混合未给出可将其抵消的尺度关系。本批明确保留这个损失。

## 普通四阶缺陷的有限删边比较

SQ 先给出一个不依赖 H 假设的普通相关函数比较。有限图上，在固定总 integer current \(N\) 后作带标签边副本分配，四个物理标签要么全在一分量，要么分成两对；兼容 pairing 分别为三种或一种。因此本 unit 的非负 \(U_4=\mathrm{Wick}-g_4\) 可精确写成全四标签相连的正总流和。删除有限边集 \(F\) 只将该正和限制到 \(N_F=0\)，真空 partition 比给出

\[
\boxed{0\le U_{4,G\setminus F}(a,b,x,y)
\le e^{2\sum_{e\in F}J_e}U_{4,G}(a,b,x,y).}
\]

重复物理标签也包含在证明内。固定临界耦合、至多 \(m\) 条删边时常数为 \(e^{2\beta_cm}\)，并可经过固定源、固定删边的自由临界极限。它比较的是普通四阶缺陷；实际 prefix 对每一颜色的限制仍须另外处理。

## 原第二次查询的一类实际支付

令第一次查询为 \(f=(c_0,c_1)\)，原另一生成端点为 \(d\)。取真实子类 \(J\)：第一次第二色答案为偶，且下一次原策略查询发生在 \(d\)，即 \(e=(d,z)\)。在原四标记的固定宏观分离区域 \(E_{M,r,R}\) 上，SQ 保留 exact 第一前缀质量，再作一次单边删除源移动。第一 Wick 配对精确抵消，原格点梯度与完整 Gaussian \(U_4\) 收缩支付其余项，得到

\[
\boxed{\mathfrak D_{\rm all}(k=1,J,E_{M,r,R})
\le C_t\delta_R+C_{H,M,r,t}/R.}
\]

加上原 \(\Gamma(E^c)\) 的既有界，并保持同一 H/IP-H 亏损趋零族与固定 \(M,r\) 后取极限的顺序，即有 \(\mathfrak D_A(k=1,J)=o(1)\)。未假定该子类对具体预设顺序有正占据质量；它为空时结论仍成立。普通有限删边 \(U_4\) 比较不是这一步 source-normalizer 消去的替代品。

## 仍然出现的真实多源分支

按真实预设顶点顺序取 \(r=\min(c_0,c_1)\)、\(s=\max(c_0,c_1)\)。选择合适的首次第一色答案，并令第二色答案为奇，可使残余源成为 \(S_1=\{s,d\}\)、\(S_2=\{r,s\}\)。下一原查询确在 \(r\notin S_1\)，其奇答将产生四个原源与六个换源。

三边 plaquette 路径保证选中首答在两律下都有统一正概率；同一宏观区域内前两步的原 cap 与 guard 也通过。因此这个 common prefix 的**暴露质量**至少为 \(c_t^2\Gamma(E)\)，其中 \(c_t=t^4/(1+t^4)\)。它并非正的失配下界。其下一查询的真实表达式保留

\[
g_H(r,s)\left|
g_H(s,d,r,z,x,y)
-\frac{g_H(s,d,r,z)}{g_H(s,d)}g_H(s,d,x,y)
\right|,
\qquad H=G\setminus f,
\]

以及 SQ16 中明确列出的原 Gaussian 权、\(t\) 因子与归一化。普通 \(U_4\) 删除界或固定三局部一远端比值，单独都没有支付这个量。本批没有证明其必为正、不能趋零，或全部第二次查询都可忽略。

## 本批后的研究判断

已有结果把问题进一步落实到实际有限窗口颜色分配、后续多源 determinant 与原终端合法重叠，而没有改变原问题。局部 source ratio 存在和第二次查询子类支付仍属辅助进展；累计原 \(R_k\)-加权源信息、正 active capture、固定幂次全实网格场极限和完整共形协变都没有因此关闭。

下一步继续核算固定双窗口内的总流分量颜色交换，明确付出另一 marked component 或无标记跨窗分量的进入代价，再比较完整固定前缀分布与逐步共同核失配。这是对本批实际多源缺口的直接尝试，尚未作为本批定理。即使任意固定早期查询都能支付，仍需要增长尺度的定量预算或独立的终端能量见证。

固定 \(L\) 原 plane fine-count KL 仍是唯一 challenger，保留原未条件化 \(q\)、未归一化 dense 子测度及 outer-volume、\(R\)、\(L\) 顺序；本批没有宣称新的 fine-count 熵率。所有其他 unit 继续只读，已有结论按其实际假设、证明和来源判断。
