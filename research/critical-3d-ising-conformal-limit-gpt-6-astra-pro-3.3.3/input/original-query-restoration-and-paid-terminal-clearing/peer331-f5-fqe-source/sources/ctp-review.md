# CTP 原临界电流三阶矩过限：指定完整审查

Ising 3.3.9；2026-10-12 UTC。审者 `/root/source_split_review`。被审应用的唯一数学作者为 `/root`（Lacia）。本票的准确角色是 **非盲依赖作者、CTP 新应用形成的非贡献者完整审查**：审者是有限前提 QTM 的作者，未向 CTP 作者提供本应用的公式、证明步骤或修补；不能将本票描述为与整条证明链独立的确认。本票产生一张 CTP 应用审票，产生 **零张新 QTM 审票**，也不给 FE／ID／CT 或其他祖先增票。

**结论：PASS，覆盖 CTP1–27、全部未编号证明与范围文字，以及完整作者冻结记录。零项强制数学修改，零项未解决采用阻塞，零项候选修补。** 有限界 14、既有实际 current 律和 CT 的空间包含界均保留原归属。批准范围是原法下第三矩的固定源过限、平方质量的一致可积性及空间截断、实际分量测度的一阶／二阶混合矩过限；没有批准第三矩 UI、正指数矩、逆质量近距能量或原完整场论目标。

## 1. 精确被审对象与真实形成边界

以下两件在审查开始及最终冻结前均按原始字节核对；被审主稿没有改动。

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| critical-current-third-moment-passage.md | 17,672 / 284 / 0 | 04af458defc2b5617151e3a6425c202f9cac869e217f7baa35e7f855fe139f61 | 777f43875e22fcaa91243c75addf1f2bedbebcb4 |
| critical-current-third-moment-passage-author-freeze.json | 7,288 / 158 / 0 | fde41487a41726746455b80ee53acf5471a1a8275034e602943549f5a83bfcb7 | d6c6416dde518f8a8520145dfb5cfb14743a16b9 |

主稿 284 LF 全文按 1–155、156–284 的完整未截断输出实际阅读；冻结 JSON 158 LF 全部字段实际阅读。审者先收到冻结身份，才首次打开 CTP；此前只有任务／状态沟通，没有参与此应用形成。作者冻结中的历史 pending 句保留，审票不倒填为作者先前已接收本票。作者尚须本人全文阅读本票并另外记录实际接收。

本次暂停审者自己尚未冻结的后继高矩草稿。该稿及其未采用探索没有进入 CTP 的前提、验证或判定；本票不据之扩大已支付矩阶。

## 2. 直接来源、实际读取深度与采用合同

QTM 的准确链如下。审者作为其作者已在形成／冻结阶段全文自读主稿与作者冻结，之后亲自全文读 root 的 240 LF 指定非作者票并写成、全文自读 84 LF 实际接收。本次另核对四件精确身份，定点回读主稿 300–446 LF 的 QTM20–25、归属及限制。上述旧链的一个非作者票仍是 root 的那一票；作者自己的本次应用核对不复制这张票。

| QTM 对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| weighted-current-third-moment.md | 29,924 / 446 / 0 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c | d2c2d13b9574f837e7350e869320bfdd1e511b44 |
| weighted-current-third-moment-author-freeze.json | 9,120 / 166 / 0 | 45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de | 7c097fdb17801b8f475dbbe68586c9654bc9f690 |
| weighted-current-third-moment-review.md | 18,723 / 240 / 0 | 0fbc12e303b1ac567ef94f9cf36a4e5c40fa6360bcaabd99c4b47dde4e253db3 | d250e1d21f5105cfa13088205fc750c2783a40de |
| weighted-current-third-moment-acceptance.md | 9,883 / 84 / 0 | 8c2e3f4750837e65a84919e0e502462bf4071e2f50bf70eac4fe88acadedeee3 | 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 |

下列来源使用 `native-short-source-93a401/` 中准确原件，分别核对其字节及 Git 身份。本票实际读深不是作者 §7 的读深转抄。

| 直接来源 | Bytes / LF / CR | SHA256 | Git blob | 本票实际读取与使用 |
|---|---:|---|---|---|
| fixed-source-current-exhaustion.md，FE | 17,033 / 215 / 0 | 58dd809a96a399b0f42c1581ae5a33bbbb29ddf428dbc32ada47bc0e35c550c3 | ad7106aa37f4f4c93936551281544bfd02c55d45 | 全文 215 LF；固定偶源的 local full-count 极限、有限 marked 完整分量及记录 TV。 |
| summable-critical-current-deletion.md，ID | 25,646 / 260 / 0 | 596390e313dfd385e400fd9347f2f2d52f005b02e6d2b34d7a4739b959383ede | 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3 | 全文 1–145、146–260 LF；采用 ID10 的可和 mark 原正测度与 TV，以及 ID13 第一式对原两端点法的辨认。 |
| component-containment-and-reflected-hilbert-tails.md，CT | 20,968 / 243 / 0 | af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c | 2b6493be12992cd915ec327625fee959b443fab1 | 1–145 LF，包含 CT1–9 全部所需证明；145 LF 以后平面部分未读、未采用。 |

三件 operative 原路径绑定主稿所列数学 checkpoint `19160e9dede421565ba20ad4490b228bbfda5ea0`。本票没有另读其各自完整审票／接收，也没有递归全文重审全部论文祖先。FE 采用的 critical free-state 局部收敛、普通临界 infrared 输入和既有反射 screen，CT2 采用的 MMS／ADC sliding-IR 是明确保留的上游定理；本票核对直接证明怎样使用它们，不产生新的全链基础审计。ID 的 generator／deletion 历史虽全文阅读，CTP 新矩不靠其有界率 Taylor 展开取得。

非 operative 范围核对有两项：NSR 当前主稿 `native-spatial-response.md`（40,742 B / 499 LF，SHA256 `37205c561924a868ccb33556cd8b978d5d2ae8bdf85c792f43aee8007aa6c06c`，Git `9c8cc1e49bb6b2d27d25e730c8225e567921865b`）实际读 1–140、270–442 LF，核对原 S／T／C 定义、NSR28 本法质量分位及未付阈值；不是全文读 NSR 及其审票／scope／JSON。`occupied-energy-and-native-prediction-interface.md`（25,116 B / 240 LF，SHA256 `c92ffcf98caf6b4445b0b6f3d16432d2b591d60e5b00381da8aab56fe6d43352`，Git `bf4bbfe71cf89deeeff27189ce5060a77aa0820f`）只读 1–115 LF，确认 WB／OE 等既有分量测度来源和 SQ 范围；没有把其作者读过的四件原证明算成本票的阅读。这两项当前件源于固定 `93a401730c0d8262bf7eeeee05d8dd5cc145657a`。本票没有逆向核对 NSR 已报告无法取回的旧数学 freeze，也没有打开另一作者尚未独审的 native-short-range 新候选。

## 3. CTP1–11：原规范化、有限适配与谱条件

固定任意实际实数 \(R\ge1\)。因为 \(0\le G_c(x,y)\le1\)、\(G_c(x,x)=1\) 且 Gaussian 可和，
\[
1\le\lambda_R\le\sum_xw_R(x)<\infty,\qquad
0<\sum_xw_R(x)^2\le V_R\le\left(\sum_xw_R(x)\right)^2<\infty.
\]
每个物理根有 \(F_R(k)\ge w_R(k)>0\)。这些是固定尺度合法性，不是 critical exponent 或规模下界。

CT4 的 \(F_R(i)\le\lambda_R\) 不要求 covariance 可和。\(G_c\) 为平移不变正定序列，具有有限正谱测度；可和 lattice Gaussian 的 Fourier series 非负，乘该谱测度后得到正测度，故 \(G_c*w_R\) 正定且其绝对值最大在零。二点非负再给所需正号。有限外盒的自由态 GKS 及源限制给
\[
0<F_{R,H}(i)\le\sum_{j\in H}G_c(i,j)w_R(j)\le F_R(i)\le\lambda_R.
\]
因此主稿率确实一直是 \(q_R(i)=w_R(i)/\lambda_R\)，而非某种重新选择的盒率；\(q_RF_{R,H}\le w_R\) 在每个盒逐点成立。

为核谱条件，置 \(f_i=\sqrt{q_R(i)}F_{R,H}(i)>0\)。\(A_H\) 对称且逐项非负，并有 \(A_Hf\le f\)。对任意实 \(u\)，
\[
|u^{\mathsf T}A_Hu|
\le\sum_{i,j}(A_H)_{ij}|u_i u_j|
\le\frac12\sum_{i,j}(A_H)_{ij}
\left(u_i^2\frac{f_j}{f_i}+u_j^2\frac{f_i}{f_j}\right)
=\sum_i u_i^2\frac{(A_Hf)_i}{f_i}
\le\|u\|_2^2.
\]
有限对称矩阵的谱范数于是至多一；不需要额外比较域、不需要本征向量严格正性或维数一致的下界。这里根 \(k\in H\) 的 \(F_{R,H}(k)>0\)，所以 QTM 全部有限假设得到验证。

已接收的 QTM21–22 给原 \(Q_k^H\) 的第三矩 14；QTM23 中继承 RP／DG／CR 的两式给前两矩 1、2。率在 C 上的和就是同一集合函数 \(M_R(C)\)，没有随机改变分母。QTM 更强的五项预算中的无限 \(B_C\) 张量或全域求和在本文并未过限，审票也不代补这一步。由此 CTP11 的三项有限一致界成立，且有限 current 概率使用自己的 \(F_{R,H}(k)\)。

## 4. CTP12–17：实际完整律的固定尺度过限与两端点混合

### 4.1 FE／ID 所提供的记录足够而且法则相同

FE 的固定源输入是两条独立原整数 currents，偶源分别为 \(A,B\)，并保留固定物理 mark 集。其 parity-path 比较给源依赖的有限常数；共享 even-edge padding 只用于证明 sourced support 的逃逸上界，不把目标概率替换为 vacuum 或 FK。local full-count 向量通过有限自旋 reweighting、正 source normalizer 和 count tightness 收敛；固定盒内完整记录加 cemetery 是有限边可测；先取外盒，再将该固定记录截断盒放大，用 FE 的 escape tail 得完整有限 marked-record TV。这里 TV 的对象是 marks、有限分量、两色内部整数记录；不是两条无限 current 的全局配置 TV。

CTP 的固定端点 \(a,k\) 正属于 \(A=\{a\}\triangle\{k\},B=\varnothing\) 的实例。非同点可选择固定有限 parity path，正 normalizer 受该路径积下界保护；同点用空 parity source 但仍保留根 mark。该 vacuum 通道在 FE／ID 与 CTP 中都没有消失。因为 source parity 的两个不同端点必须落在同一正并分量，保留 root 分量也保留两个 marks；同点的 singleton 亦在记录空间内。

### 4.2 原根分母与可和端点截断

对每个固定 \(R,k\)，固定端点处 \(G_H(a,k)\to G_c(a,k)\)，且所有项由 \(w_R(a)\) 控制。因此
\[
F_{R,H}(k)=\sum_{a\in H}w_R(a)G_H(a,k)\longrightarrow
\sum_aw_R(a)G_c(a,k)=F_R(k)>0.
\]
等价地，先把端点限制为有限清单 \(J\)：有限多项有原 unnormalized 权重与完整记录 TV 的收敛；其余所有项的总质量在有限和无限两侧都至多 \(\sum_{a\notin J}w_R(a)\)。这正是 ID10 的有限正测度尾，而不是把 FE 的可能很大源路径常数对所有 a 求和。归一化只在总质量收敛且正之后进行，从而得到 CTP13。

根可任意远，\(F_R(k)\) 可很小；本步骤只需对这个固定根为正。证明没有声称 TV 速度对 \(R,k\) 一致，也没有将这种速度用于数值 14。概率常数来自已在每个盒成立的有限不等式，因此可逐个 \(R,k\) 过限后仍取同一常数。

每个固定 R 的确定界为
\[
0\le M_R(C)^j\le Q_1(R)^j,
\qquad Q_1(R)=\lambda_R^{-1}\sum_xw_R(x)<\infty.
\]
在同一 countable 完整记录空间上使用这个有界函数，TV 立即给 CTP15。比如以 sup-event 定义 TV，误差至多 \(2Q_1(R)^j\,\mathrm{TV}\)。有限 C 的质量使用相同 q_R；即使把有限记录嵌入无限空间，也没有 \(H\)-依赖的 observable 误差。\(Q_1(R)\) 可能增长完全无碍，因为外盒极限在固定 R 完成。无须、也没有预用增长尺度的第三矩 UI。

### 4.3 原两端点法的准确分解

第一端点的边缘就是
\[
\rho_R(k)=\frac{w_R(k)F_R(k)}{V_R},\qquad
\rho_R(k)\frac{w_R(a)G_c(a,k)}{F_R(k)}
=\frac{w_R(k)w_R(a)G_c(k,a)}{V_R}.
\]
条件于同一个 ordered pair 时，两种描述所抽的 sourced／vacuum currents 一致，故其完整 record laws 相同。\(\sum_k\rho_R(k)=1\) 使用的只是 \(V_R=w_R^{\mathsf T}G_cw_R\) 与非负可和性。对非负 \(M_R(C)^j\) 用 Tonelli 便得 CTP17；没有漏掉源权重或把两个端点改为独立抽取。

直接使用 ID10 的双端点系数 \(w_R(k)w_R(a)\) 也合法，因为其总和 \(W_R^2<\infty\)；ID13 第一式明确其为原 ordered-pair-plus-vacuum 法。两条路线均给相同概率，不涉及四源碰撞 conditioning、Gram 偏置或 FK。至此 CTP5 的根及两端点版本、其所有实 R 的一致性均已支付。

## 5. CTP18–21：同一记录的 native／positive 子分量与真实质量尾

在完整 C 的两色整数记录内，第一色的奇数边是其正计数边的子集，而后者是两色正并支持的子集。从物理根取完整 marked component，逐样本得到 \(S\subseteq T\subseteq C\)。不同源端点在第一色 odd graph 的同一个分量；重复 marks 的空源情形也保留 marked root，odd graph 空时为 singleton。边界两色计数全为零，所以 C 内的整数记录足以确定两个完整子分量，没有遗漏会通往 C 外的第一色边。这与本票所读 NSR §2 的原 native 定义一致。

因此 TV 的确定 pushforward 给三集合与记录的联合过限。它从未说这三个集合有同一边缘分布，也没有把加入的 vacuum 放到 native 补域。只因所有 q 非负，才有 \(M_R(S)\le M_R(T)\le M_R(C)\)。

对任意 \(E\in\{S,T,C\}\)，一、二、三次 Markov 分别给 \(K^{-1},2K^{-2},14K^{-3}\)；与概率上界 1 取最小即 CTP19 第一式。在 \(M_R(E)>K\) 上 \(M_R(E)^2\le M_R(E)^3/K\)，故第二式为 \(14/K\)。共同截断 CTP20 使用更大的同记录变量：对 \(x=M_R(C)>K\)、\(0<p<3\)，
\[
M_R(E)^p\le x^p=x^3x^{p-3}\le x^3K^{p-3}.
\]
这给 \(14K^{p-3}\)，完全不使用任何随机集合间独立性。

CTP21 的 Hölder 权重确为 \(3-p\) 与 \(p-2\)：二者非负、和为一，且 \(2(3-p)+3(p-2)=p\)。所以 \(E M_R(E)^p\le(EM_R(E)^2)^{3-p}(EM_R(E)^3)^{p-2}\le2^{3-p}14^{p-2}\)，端点 p=2、3 取已有界即可。以上对根法及 pair 法同样成立，所有实 R 的常数一致。三阶有界仅支付严格低于三阶的 UI；本票不从中声称三阶本身 UI。

## 6. CTP6、22–26：CT 的原法空间尾与平方误差

### 6.1 所采用 CT9 的来源范围和 normalization

CT1–9 的已读证明没有 SQ 或额外指数假设。CT2 在整数半径上的 MMS／sliding-IR 给 \(G(z)\le C\chi_n/n^3\le C\chi_m/(m^2n)\)；取 \(m=\lfloor R\rfloor\ge R/2\)、\(n=|z|_\infty\ge R\)，且 \(\chi_m\le e^{3/2}\lambda_R\)，便有 CT3 的所有大实 R 的远距界。CT4 的 Gaussian 卷积平方完成式给 \(cW_R\lambda_R\le V_R\le W_R\lambda_R\)。这些常数与所有实 R 的取整兼容。

CT6 对 \(b_R=w_R/\sqrt{V_R}\) 的 finite law 先保留未归一化质量。其外源尾由 \(F_R\le\lambda_R\) 与 Gaussian 尾支付；内源在 \(Q_{\lfloor MR/2\rfloor}\)，六面反射与源点的距离至少 MR，CT3 及 \(V_R\asymp W_R\lambda_R\) 给 \(C/M\)。所用同一个 finite-free-graph screen 保留 source-plus-vacuum record 与重复 marks，且 H 必须包含相应 cube 及外顶点边界；没有把有任意内孔的图加入其统一范围。

对该 canonical source，finite escape 的左侧准确等于
\[
\frac{V_{R,H}}{V_R}\,
\mathcal Q^H_R(C\not\subset Q_{MR}),
\qquad V_{R,H}=w_{R,H}^{\mathsf T}G_Hw_{R,H}.
\]
仅在固定 \(R,M\) 后，\(V_{R,H}\to V_R>0\) 与 ID10 的原完整记录 TV 才将它变为 CTP22 的无限 normalized pair probability。主稿忠实保留此历史，不要求 \(V_{R,H}/V_R\) 在全部外图有统一正下界。用于矩过限的每个固定根并没有被擅自赋予同一 escape probability；任意遥远根显然不属于这样的空间统一断言。

### 6.2 Hölder 的指数与同样本截断

设 \(A_{R,M}=\{C\not\subset Q_{MR}\}\)。在 pair 法，对 \(0<p<3\)，
\[
E[M_R(E)^p\mathbf1_{A_{R,M}}]
\le(EM_R(C)^3)^{p/3}P(A_{R,M})^{(3-p)/3}
\le14^{p/3}(C_{\rm CT}/M)^{1-p/3}.
\]
其中一对 Hölder 指数是 \(3/p,3/(3-p)\)，没有把质量与 escape 作独立化。p=2 给 \(14^{2/3}(C_{\rm CT}/M)^{1/3}\to0\)，一致于 \(R\ge R_0\)。如果 \(C_{\rm CT}/M>1\)，该数仍为合法上界；不影响 M 趋无穷，也没有数值最优性主张。

对连续坐标 cube 的 \(f_M=f\mathbf1_{[-M,M]^3}\)，若 C 没有逃出 lattice cube \(Q_{MR}\)，所有保留点 \(x/R\) 都落在 cutoff 内，因此 CTP25 的差为零；否则其绝对值至多 \(\|f\|_\infty M_R(C)\)。这逐样本推导对任何有界 Borel f 成立，不需边界零质量。

写 \(X=\mu_R^E(f),X_M=\mu_R^E(f_M),Y=\mu_R^D(g),Y_M=\mu_R^D(g_M)\)。恒等式 \(XY-X_MY_M=(X-X_M)Y+X_M(Y-Y_M)\) 与 \(E,D\subset C\) 给
\[
|XY-X_MY_M|\le2\|f\|_\infty\|g\|_\infty M_R(C)^2\mathbf1_{A_{R,M}}.
\]
期望再取上界便是 CTP26，包括常数 2 与 \(M^{-1/3}\)。此处 cutoff 可以不连续，因为尚未通过弱收敛测试它；真正测度过限使用 bounded continuous f,g 和连续空间 cutoff，二者没有混淆。

## 7. CTP24–27 与未编号测度论段落：完整重建

### 7.1 narrow 分布极限下的一、二阶期望

固定一个已经存在三测度联合 narrow 分布极限的序列 \(R_j\to\infty\)。有限正测度上的 narrow topology 使 \(\nu\mapsto\nu(f)\) 对每个 bounded continuous f 连续；因此所有有限测试向量及产品由连续映射定理分布收敛。对于任意 E,D，
\[
E|\mu_{R_j}^E(f)\mu_{R_j}^D(g)|^{3/2}
\le\|f\|_\infty^{3/2}\|g\|_\infty^{3/2}
EM_{R_j}(C)^3
\le14\|f\|_\infty^{3/2}\|g\|_\infty^{3/2}.
\]
所以产品是 UI，即使 f,g 有符号也一样。对连续截断 \(y\mapsto\max(-L,\min(y,L))\) 先用分布收敛；L 趋无穷时，以上界同时控制近似序列和极限的尾。得 CTP27 的未截断期望收敛。一阶测试可用第三矩或第二矩直接作同样论证。这里不是从弱收敛直接宣称非有界二次函数的期望收敛。

总质量是 bounded-continuous test 1 的积分。把其立方再用 \(x\mapsto\min(x^3,L)\) 截断，Portmanteau／弱收敛与单调收敛给每个极限测度的总质量第三矩至多 14。对 total C 与 S,T 的同样本支配也能以非负连续测试传递。这只是下半连续的极限矩上界，不给 \(E M_{R_j}(C)^3\to E\mu^C(1)^3\)。主稿这一限制准确。

### 7.2 vague 情形与紧性没有偷渡条件

CTP22 与旧一阶界已经给出足够的 narrow 紧性：对所有大 R，以概率至少 \(1-C_{\rm CT}/M-1/K\)，三个测度都支持在固定 compact cube \([-M,M]^3\)，且每个总质量至多 K。定义该三元集合为 \(\mathcal K_{M,K}\)。有限正测度支持在一个固定紧集且总质量有界的集合在 narrow topology 紧；三重有限直积仍紧。因此三测度 laws narrow 紧，不需要新的源规范化或 QTM 独立证明。

为具体核验主稿关于 vague 极限的短句，可采用下述标准补全。设同一序列已经有联合 vague 分布极限，最初允许它取局部有限正 Radon 测度。上述 \(\mathcal K_{M,K}\) 也是 vague 紧闭集；闭集 Portmanteau 给极限落在它的概率至少 \(1-C_{\rm CT}/M-1/K\)。取递增 M,K 趋无穷，极限三测度于是几乎处处有限。另一方面，原序列 narrow 紧，任意子序列都可再取一个 narrow 收敛子序列，其 vague 像必须等于已经给定的 vague 极限。有限正测度法由一组可数 \(C_c\) 测试决定，故所有这样的 narrow 子序列极限相同；由此该序列也以此有限测度法 narrow 收敛，上一小节适用。

也可完全按主稿所述使用连续空间 cutoff：取 \(0\le\chi_M\le1\)、在 \(Q_M\) 等于一、在 \(Q_{2M}\) 外等于零，随 M 递增趋一。对 \(f\chi_M,g\chi_M\in C_c\) 先用 vague 收敛和同一 \(L^{3/2}\) 界传二阶矩；CTP23–26 的证明对这种 cutoff 给相同的 \(M^{-1/3}\) 误差。极限侧的误差可先对另一个固定 compact cutoff 用相同矩过限，再由 Fatou 送外 cutoff 到无穷；于是双方都可去掉 M。此处不在有质量的 cube 边界使用不连续测试。

因此主稿 vague 段落足以成立，不需要强制修改。但其用法必须保留“同一正确随机测度的联合分布极限”以及原 pair law；不能把 tightness 当作全实 R 唯一极限，更不能把三种正电流测度等同为 signed spin field。所重建 tightness 是明确归属旧空间／质量输入的标准推论，零项新 priority 主张。

## 8. 未编号范围、native 费用与文献边界

CTP §6 对 NSR 的实际结果描述与所读当前 NSR 一致。NSR28 的同一 native law 下事件是 \(S\subset Q_{MR}\)、\(M_R(S)>b_0/\mathcal B_R\)，概率下界 \(\eta_0>0\)；其中 M、\(b_0\)、\(\eta_0\) 固定，而 \(\mathcal B_R\) 可随 R 变化。NSR4 的 capacity level 仍带 \(\lambda_R^2/(R^3\mathcal B_R^3)\)，没有固定正下界。因此“局部化且有质量分位”没有被误报为“固定正容量或 Binder 振幅”。

CTP 显示的近距逆质量量
\[
D_R(S)=\frac{R^3}{\lambda_R|S|^2}
\sum_{x,y\in S,\ |x-y|_\infty<R}G_c(x-y)
\]
在主稿中是未支付目标／后继路线边界，未被拿来证明 CTP5 或 CTP6。本票不另认证未读新候选对 D_R 的 sufficiency 约化，也不把此显示式称为 NSR 新定理。正质量上尾不提供随机逆分母所需控制；Jensen 方向也不允许用 \((E|S|)^{-2}\) 代替 \(E|S|^{-2}\) 作所需上界。S 与 C 的集合包含不使含随机 \(|S|^{-2}\) 的能量单调。主稿三项拒绝推广的范围是准确的。

有限 QTM 的所用删域符号已经由其重复四针恒等式与普通二点 GKS 支付；CTP 新证明只增加适配、实际法 TV、正混合和标量矩／拓扑论证。没有使用 CJN 一般高阶 Ursell 单调性。后继探索发现的 CJN 辅助组合命题风险既不是本应用前提，也不是本应用反例；本票不重新审那篇文献或扩大对主定理的负面结论。

同样，\(\Pi_0\) 的旧矩、观察后含 \(P^{-3}\) 的共同输出 Gram 质量、以及 FK 磁化质量都没有被替换成本票原 \(\mathcal Q_{R,k}\)／\(\mathcal Q_R\)。平方分量测度控制对后续分析有用，但 CTP 没有给它们之间新的比较。完整 Gaussian 探针也没有替代全部 Schwartz 测试、原纯幂规范化或全部实网格 spin field。原临界三维非高斯共形极限的合取仍 OPEN。

作者 §7 的读取声明与其 freeze 都被全文检查，其 source identity 与本票重新计算相符。对其中 root 自己读取了更多 NSR／WB／OE／同伴候选的声明，本票仅保留作者记录，不把那些动作转化为审者自己的读取或独立认证。源中既有审者、实际接收、读深及历史 pending 的身份没有被改名或覆盖。

## 9. 逐号判定表

| 被审公式 | 判定 | 本票核查要点 |
|---|---|---|
| CTP1 | PASS | 完整 Gaussian、原 \(\lambda_R,V_R,q_R\) 与固定临界自由态；正且有限。 |
| CTP2 | PASS | 固定物理根的原 source mixture，分母 \(F_R(k)>0\)，pair source 与独立 full vacuum；重复 mark 保留。 |
| CTP3 | PASS | 原有序双端点权重 \(w_R(k)w_R(a)G_c(k,a)/V_R\)，全概率和一。 |
| CTP4 | PASS | 非负原率对完整 C 求和，是有限和且固定 R 有全域确定上界。 |
| CTP5 | PASS | QTM 的有限 14 经固定 R,k 原 record TV 及正混合传到实际无限律；非新 finite 常数。 |
| CTP6 | PASS | pair 法 CT9 与第三矩的 p=2 Hölder，系数 \(14^{2/3}\)、幂 \(M^{-1/3}\) 正确。 |
| CTP7 | PASS | 准确引用已审 QTM 有限假设，没有正源／根下界或其他隐藏模型前提。 |
| CTP8 | PASS | 外盒只限制源与率，率分母保持无限 \(\lambda_R\)。 |
| CTP9 | PASS | finite GKS 加 CT4 Gaussian 势最大值，含 F 严格正及逐点适配。 |
| CTP10 | PASS | \(A_Hf_H\le f_H\) 逐项成立；所附对称正权 Schur 推导给谱范数。 |
| CTP11 | PASS | 对每盒自己的原 current 及自身 endpoint normalizer 使用旧一／二矩和 QTM 三矩。 |
| CTP12 | PASS | 固定 R,k 的 correlation 收敛与可和支配给原根 normalizer 正极限。 |
| CTP13 | PASS | FE 固定源完整 count-record TV，加 ID10 有限端点清单和原未归一化尾；非全无限 currents 的 TV。 |
| CTP14 | PASS | \(Q_1(R)<\infty\) 只作固定 R 确定控制，未假定 \(\sum q_R\le1\)。 |
| CTP15 | PASS | 同一 bounded 集合函数在固定 R 上由 record TV 传一、二、三矩。 |
| CTP16 | PASS | 实际根边缘及条件律分解，两个 F 因子准确相消。 |
| CTP17 | PASS | Tonelli 正混合保留三项常数，范围为原两端点法。 |
| CTP18 | PASS | 同一完整 integer record 内 S／T／C 的确定包含及质量单调，含空 odd graph 的 marked singleton。 |
| CTP19 | PASS | 三次 Markov 与 \(x^2\mathbf1_{x>K}\le x^3/K\)；根／pair 法均可用。 |
| CTP20 | PASS | \(M_R(C)\) 共同门槛下的低于三阶尾，指数 \(p-3<0\) 方向正确。 |
| CTP21 | PASS | 二、三矩 Hölder 插值权重 \(3-p,p-2\)，端点合法。 |
| CTP22 | PASS | CT9 的全部大实 R 原 pair-law escape；保留 finite \(V_{R,H}/V_R\)，未推广远根。 |
| CTP23 | PASS | \(3/p,3/(3-p)\) 的 Hölder，适用所有 \(0<p<3\) 及同记录子分量。 |
| CTP24 | PASS | 三种实际耦合有限正 component measures，未定义为原 spin field。 |
| CTP25 | PASS | lattice／continuum cube 对应与逐样本尾差，Borel 测试合法，无边界零质量假设。 |
| CTP26 | PASS | 两个乘积差项给常数 2，同法同源的平方空间误差。 |
| CTP27 | PASS | 联合 narrow 分布收敛加 uniform \(L^{3/2}\) 支付二阶混合期望；vague 使用连续 cutoff／旧紧性补全。 |

逐号之外，全文的 Gaussian 非替代性说明、源路径常数限制、第三矩非 UI 警示、CT 有限未归一化历史、tightness 的旧结果归属、native 逆质量与 Gram 未付项、作者／审者实际形成身份、所有 source scopes 与冻结 JSON 均已经纳入本票。这些范围文字没有发现要求修补的数学矛盾。

## 10. 冻结、操作范围与最终采用意见

本票按自然证明单元分段落盘，完成后全文逐段回读，才计算最终身份。主稿、作者 freeze、QTM 四件和三件 operative 来源的 hash 在审查及最终核对中保持上述原值。没有修改任何候选冻结件、接受快照、其他 unit、共享规则或远端 ref，也没有代作者填写接收。

本审查没有运行数学程序、模型枚举、数值扫描、模拟、CAS 或旧 checker；Python 只经 `uv run` 用于文件 Bytes／LF／CR／SHA256／Git blob 的行政检查及本票行内数学定界符的文本排版。该事实是本次工作选择，不是声称仓库存在一般数学程序禁令。已读规则仍为 AGENTS.md blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`；own ENTRY／原 input／problem／README 的已有读取沿用，AGENTS2.md 未读。

**最终采用意见：PASS。** 本票绑定 §1 的 17,672-byte CTP 原稿，零项强制改动，零项未付采用 blocker；不要求改写其数学对象或历史 pending。实际作者 root 应本人全文接收这张票，然后记录已采用的原法／源／尺度／二阶极限范围与未解决项。审者仍是有限 QTM 的作者而不是其新增非作者审者；CTP 是 root 的新应用而不是本票作者的共同作品。后续采用不得把这条依赖作者审查链描述成全证明链互不关联的双重独立证明。


