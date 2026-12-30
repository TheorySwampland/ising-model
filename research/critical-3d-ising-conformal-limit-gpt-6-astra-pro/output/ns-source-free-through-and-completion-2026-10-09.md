# Ising 3.3.1 · P49：原始无源贯穿费用与完成电流的源分配

日期：2026-10-09 UTC。当前原始路线仍是 NS 正捕获／源响应费用；固定 \(L\)、不改参考测度的原平面 fine-count KL 是唯一 challenger。

本批得到两个范围明确的结果。第一，原对数半径下，穿过两个目标球且完整分量避开全部辅助源的费用，以 \(O(\delta_R^\gamma\log^4(1/\delta_R))\) 支付。第二，把回答后源分配落实为完整整数电流的条件测度，给出一项确实属于原生成分量邻域事件的可支付子费用，并完整保留未加权分配所需的概率倒数。**含源贯穿余量、未加权回答后源余量及原始 O1–O5 仍未解决。**

## 1. 原始目标与接续基线

要证明的是存在固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使临界最近邻三维 Ising 场
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在全部实网格 \(a\downarrow0\) 上收敛到同一个非高斯共形场。归一化、极限与性质必须属于同一个最终对象。

| 原始义务 | 仍需完成的内容 | 本批后状态 |
|---|---|---|
| O1 | 固定常数与纯幂指数，而非随尺度变化的方差归一化 | OPEN |
| O2 | 全部实网格的唯一 \(\mathcal S'\) 极限及全部实 Schwartz 混合矩 | OPEN |
| O3 | 同一个最终场的非高斯性 | OPEN |
| O4 | 同一最终场的完整 OS、Euclidean 性质与聚类 | OPEN |
| O5 | 分离点光滑层级、指定二点函数及全部 Möbius／SCT 协变 | OPEN |

开始本批时只读核对实际 main [3d1f617](https://github.com/TheorySwampland/ising-model/commit/3d1f617ed4f5f8e54efa9107187ae43bc4a7522c)，tree 为 7fff58f2545481e94a06d916af89bfeccfaccb1a。本 unit 的 c1a6a46870029cb0c60d97bbb333fc002101a212 子树与 P48 完成回执一致，1,408 个 canonical 文件逐个核对相同。完整树有 14,194 个条目，十三个 unit 均保留；P48 回执后的两项同行叶变化也已保留。

前批内容 [39588ef](https://github.com/TheorySwampland/ising-model/commit/39588efc95a6ceb611fa68e3e6131953e4b7754d) 与回执 [0f914b8](https://github.com/TheorySwampland/ising-model/commit/0f914b80b3e993d8549342494d2f4084b1b098fc) 已分别完成全部 14／4 文件的正文、blob、完整父子 tree SHA／type／mode 回读，以及本 unit 零差异重打包。P48 两次过期父节点请求和之后的只读刷新均保留在已发生事实中，没有以未发布提交覆盖 main。

本批只写既有 Ising 3.3.1。所有 unit 以实际假设、证明和来源判断；文件数、批次数和审阅身份不替代证明。

新的[完整独立非作者审阅](../work/review-p49-source-free-through-and-completion.md)已经实际交付：四件精确冻结目标全部新读，35 组解析检查（SFT 14、PAK 18、共同范围 3）通过，未要求数学修改。审阅正文 403 LF、台账 1,586 LF及最终交付记录 527 LF 已由 Root 完整回读。17 项来源身份与 2 项台账绑定另计为 19 项元数据检查。Root 与两位证明贡献者均为作者，只有指定非作者的新完整审阅计作本批独审；旧票、读取与身份核验不增加票数。冻结稿里的历史 pending 状态原样保留，本包装记录实际后续采用状态。

整合前再次只读核对 main [943d419](https://github.com/TheorySwampland/ising-model/commit/943d419ec70e758dc5f242df1253c98b0af39d6c)：完整树 14,506 个条目，本 unit 子树和全部 1,408 文件仍未改变；相对本批初始基线的 277 项同行叶变化全部保留。此次只新增元数据核对，没有把更新的同行证明声明为已读。真正提交时仍重新核对当前父节点。

## 2. SFT：支付完整无源贯穿分量

证明见 [SFT](../work/ns-original-source-free-through-budget.md)，来源见[完整台账](../input/sources/ns-original-source-free-through-budget.json)。

### 同一个原始实验

保留原 full Gaussian \(w_R\)、生成标记 \((a,b)\)、有序联合目标先验
\[
\pi(x,y)=w_R(x)w_R(y)G_0(x,y)/V_R,
\]
原始实际回答费用 \(h_k\)、共同密度 \(L_k\)、CR 停止、FD 双重测试及实际第二源 \(S_2\)。没有把两个目标坐标改为独立分布，也没有替换未来完成核。

使用已存在的对数半径
\[
L_\delta=\left\lfloor\frac{\gamma\log(1/\delta_R)}
 {12|\log t|}\right\rfloor,\qquad t=\tanh\beta_c,\quad\gamma>0.
\]
选中且 Far 的前缀上，原来的 \(G_0(x,y)<\delta_R^\gamma\) 保证两个球分离，完整 incident edge 层都还未查询。此处的界没有推广到 P48 的多项式半径。

令 \(H=G\setminus F_k\)、\(\mathcal B=S\triangle\{x,y\}\)，以及真正的辅助测试 law
\[
\mathbb A_k=P_H^{\mathcal B,\varnothing}.
\]
实际 proper-N1 剩余源仍是 \((\mathcal B,S_2)\)。测试真空不替换它。

令 \(\mathsf D\) 为两目标不连通，\(\mathsf T\) 为仅使用外部边的某个正支撑分量触及两个球。外部整数计数的真实边缘分布记为 \(\Pi_k^{\rm out}\)，其四个球内源配分函数和 GN 的四个条件 current kernels 全部保留。先构造该条件核，再对全局事件积分。

### 完整分量去源与边界求和

\(\mathsf E_0\) 指存在一个**完整两电流分量** \(C\)，触及两个球且 \(C\cap\mathcal B=\varnothing\)。必须填完四个球内电流后检查；仅检查外部分量或仅避开目标不够。

对每个固定的完整分量，有限配分函数分解给出
\[
P_H^{\mathcal B,\varnothing}(K_u=C)
=P_H^{\varnothing,\varnothing}(K_u=C)
 \frac{g_{H\setminus C}(\mathcal B)}{g_H(\mathcal B)}
\le P_H^{\varnothing,\varnothing}(K_u=C).
\]
这是 [Aizenman–Duminil-Copin Appendix A.1](https://arxiv.org/html/1912.07973v4) 的经典局部单调机制，正文重建了本次需要的准确特例。它没有断言整个 sourced-current law 的随机支配。KS／SG 的固定有限源、有限删边、完整有限分量过程负责实际临界传递。

内边界有 \(m_L=24L^2+2\) 个点。完整无源贯穿分量提供两个边界点 \(u,v\)，故
\[
\mathbb A_k(\mathsf E_0)
\le \min\left\{1,\sum_{u\in\partial Q_x,v\in\partial Q_y}
 G_H(u,v)^2\right\}.
\]
同一个 \(H\) 中的完整球内坐标路径和 GKS 给出
\[
G_H(u,v)^2
\le t^{-12L}G_0(x,y)^2
< t^{-12L}\delta_R^{2\gamma}\le\delta_R^\gamma.
\]
该上界在真实外部分布积分后成立，不是逐外部配置的条件上界。

将这个有界前缀评分乘以实际 \(h_k\)，使用 \(E_P\sum h_k\le E_P\xi\le3\)，得到
\[
0\le\mathcal A_R^0
\le3\min\{1,(24L_\delta^2+2)^2\delta_R^\gamma\}
=O_{t,\gamma}(\delta_R^\gamma\log^4(1/\delta_R))=o(1).
\]
这项上界没有使用 H／IP-H、红外估计或新的源相关下界。趋零沿给定的正亏量趋零族理解；没有另行构造这种族。

### 明确留下的原始费用

因为 \(\mathsf E_0\subset\mathsf T\)，且 \(\mathsf T^c\) 强制目标不连通，准确地有
\[
\mathcal I_R^{\rm ball}-J_{0,R}
=\mathcal A_R^0+\mathcal R_R^S.
\]
其中 \(\mathcal R_R^S\) 是 \(\mathsf D\cap\mathsf T\cap\mathsf E_0^c\) 的真实原始完成费用。在这个事件中，每个延续外部贯穿块的完整分量都含源；源奇偶性及目标不连通又强制它包含原来的某个 \(S\) 标记。它仍是辅助分量，尚未变成原生成 \(K\)。

对已付和未付两项，准确前缀系数都是
\[
\frac{w_aw_bw_xw_y}{V_R^2}\,
G_0t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
\mathbf1_{\{k<\nu,\mathcal E,\mathsf{Far}\}}
L_k\frac{s_2}{s'}|\mathfrak d_k|\,a_{j,k}.
\]
去源比较中的内部比值没有消掉这里的 \(s_2/s'\)。\(\mathcal R_R^S\) 尚无趋零上界；本结果也不支付 \(J_0\)，不提供 \(J_0\) 的正下界。

## 3. PAK：源分配与原始完整电流之间的准确关系

证明见 [PAK](../work/ns-post-answer-allocation-original-completion.md)，来源见[完整台账](../input/sources/ns-post-answer-allocation-original-completion.json)。

在实际非桥查询后图 \(D=H\setminus e\) 上，原始 heavy 回答为 \(\eta\)，原第一源成为
\[
A=S\triangle\eta\partial e,\qquad
C=(\partial e\triangle X)\triangle A.
\]
\(C\) 是源分配中的互补测试源。真实第二源仍按原概率取 \(S_2\triangle\zeta\partial e\)。

可区分整数边副本的配色核，把 SHR 的正后源命中质量写为
\[
M^+=g_D(A)g_D(C)\,\varpi,\qquad
\varpi=P_D^{A,C}(\mathcal B^+).
\]
\(\mathcal B^+\) 要求 query roots 不连通且其联合分量命中 \(A\)。原来的外部 \(g_{\rm out}^2\) 变成两个真实外部源配分函数，不能删除。负扇区和无命中扇区也保留，因此正部仍在辅助平均之后：
\[
Y=M^+-M^-,\qquad
\omega=[Y]_+/|\mathfrak d|,\qquad
\mathcal R_R^{\rm post}=E_P\sum h_km_k\omega_k\le3.
\]

### 完整原始条件核

PAK 写出真实第二回答概率及所有已查整数幅度核，保留 double-even 边的真实 \(t^2\) 正支撑概率。把它们与残余 \((A,S_2\triangle\zeta\partial e)\) 电流拼接，边界恰好恢复 \((a\triangle b,\varnothing)\)，并确定原 NS 后续记录和原生成分量 \(K\)。

只额外附上一条 source-\(C\) 测试电流。它与实际第一电流组成分配对；实际第二电流完整保留，测试电流不加入 \(K\)。原始未来条件 law 不变。

设 \(\mathfrak R\) 为这个空间上的真实完成余量测度，\(\mathfrak C\) 为条件于 \(\mathcal B^+\) 的正分配测度。它们的前缀边缘和总质量相同，完整计数测度满足
\[
\frac{d\mathfrak C}{d\mathfrak R}
=\frac{\mathbf1_{\mathcal B^+}}{\varpi},
\qquad
\mathfrak C(\varpi F)=\mathfrak R(\mathbf1_{\mathcal B^+}F)
\quad(F\ge0).
\]
这是真实完成测度的恒等式，适用于未来事件；没有在未来评分里把 \(h\) 换成它的可预测补偿项。零 \(\varpi\)、零余量、heavy tie、重叠／相同／空源及排除的查询均先处理。

### 可付子项与剩余条件化差额

令 \(T_L\) 要求**原第一电流**在 query-root 联合分量内，从 \(A\) 中一点走到目标球。实际 post-answer genealogy 属于原生成 \(K\)，所以
\[
\mathcal B^+\cap T_L\subset\mathsf{Bad}_L,\qquad
\mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L\}.
\]
仅有测试电流或辅助联合支撑路径，不能作这一步识别。

真实子费用
\[
\mathcal P^{\rm attach}_{R,L}
=\mathfrak R(\mathbf1_{\mathcal B^+}\mathbf1_{T_L})
=\mathfrak C(\varpi\mathbf1_{T_L})
\]
因此由原始 cap 支付：
\[
0\le\mathcal P^{\rm attach}_{R,L}
\le\min\{\mathcal R_R^{\rm post},E_P\sum h_k,\Lambda b_R(L)\},
\quad b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
\]
旧对数半径下，最后一项为 \(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\)。

未加权正分配质量仍准确分成
\[
\mathcal R_R^{\rm post}
=\mathcal P^{\rm attach}_{R,L}
+\mathcal U^{\rm RN}_{R,L}
+\mathcal C_{\rm other}.
\]
\(\mathcal U^{\rm RN}\ge0\) 带着 \((\varpi^{-1}-1)\)，\(\mathcal C_{\rm other}\ge0\) 是没有原第一电流附着的其余部分。三项均有限，但后两项尚未支付，也没有证明已付子项保留正质量。单个位置 \(h\omega/\varpi\le L_k\) 不能换成对整个查询占用的费用上界。

## 4. 来源、审阅和后继方向

Root 完整新读了 SFT 正文 263 LF／台账 392 LF，以及 PAK 正文 306 LF／台账 408 LF。本批还新读 SP 的 1–165 LF、KS 全部 146 LF，并直接核对官方 ADC v4 的 current 定义／switching／源 law（286–341）及 A.1 陈述与完整印出证明（1404–1425）。其他作者的来源读取不算 Root 的新读取，旧个人完整读取与本批新读取分开记录。

SFT 的经典完整分量比较在现有 CURRENT 有限恒等式范围内明确重建并署源；本批不把它注册成新的外部定理。PAK 的原始 cap、邻域概率、源分配和重构 ancestry 分别保留 CD／CGN、GN、SG、SP／OC／KS 的归属。

本批还只读完整查看了 3.3.3 的 [NA 正文](https://github.com/TheorySwampland/ising-model/blob/21ef5526a928359cec59b66170d99004c56966b8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-natural-prefix-error-and-deficit-scale.md)及[其审稿](https://github.com/TheorySwampland/ising-model/blob/21ef5526a928359cec59b66170d99004c56966b8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-local-natural-prefix-error-and-deficit-scale.md)。它区分了局部自然输入的精确模拟障碍、局部误差的原始归一化，以及整个局部四标记扇区相对 \(\delta_R\) 的消失比例。Root 没有本批重审全部 H2／NFK／WS 祖先证明，NA 不作为 SFT／PAK 的前提，也不增加本批独审票。

下一步仍直接针对两个实际费用：\(\mathcal R_R^S\) 的含源贯穿和 \(\mathcal R_R^{\rm post}\) 的未加权源分配。分别检查真实颜色路径与条件化差额，保留完整整数计数、实际第二源、原 Gaussian 标记和原始未来 law。两个独立后继作者探索在本批四件冻结目标之外；没有自动采用它们，也没有引入第三条路线。

结构检查已通过：1,417 个 canonical 文件、142 条当前记录、287 个 claims、67 个 sources；977 个当前依赖路径、972 个 blob pins、3,396 个 Markdown 本地链接、13 个负控制，以及 10 组／46 个恢复成员通过。此项核验不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [858d631248beab3d95d620b7bd8f63a357fa3aaa](https://github.com/TheorySwampland/ising-model/commit/858d631248beab3d95d620b7bd8f63a357fa3aaa) 已于 2026-10-09T13:35:31Z 使用最新实际 parent bbb7ea189681fdb36349a6b4aed39fe477c414f6、expected-head 及 force:false 成功更新远端 main；tree 为 92210abaf63a8bc78963c609fcea34706b071764。随后于 2026-10-09 13:37:26 UTC 完成不可变回读。

14 个变更文件的全部正文与 blob 均精确匹配；新增 9 个，零删除、零范围外变化。完整父子 tree 的 SHA／type／mode 逐项核对，差异精确限于本 unit 及必要祖先 tree。内容 parent 保留 P48 回执之后其他 unit 的 291 项叶变化。新 own subtree 为 6251dc209ea0e0d01efd8a26c1936d182cb47b8f，1,417 个 canonical 文件相对该提交重打包差异为零。

四件冻结作者目标和最终独立审稿／台账均按原字节保留，历史 pending 与各作者真实读取范围未改写。采用仅限本批 35 组新独审核定的明确结论：完整无源贯穿费用趋零，完成电流中的原第一色加权附着子项可付。含源贯穿、概率倒数造成的差额和非附着余量仍未支付；后继探索未自动采用。

当前回执只记录已经发生的内容发布和核验，自身承载提交与后续回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-source-free-through-and-completion-2026-10-09.json)。原始 O1–O5 全部开放。

