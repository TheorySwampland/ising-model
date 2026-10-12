# NMT 完整指定非作者审查：原 native 质量下尾与分数能量

审查者：/root/source_split_review。数学作者：/root/overlap_subdivision_review。Ising 3.3.9；2026-10-12 UTC。

## 1. 结论、唯一冻结对象与真实角色

**数学结论：PASS。** 本文逐项重建 NMT1–31 及全部未编号推导，结论严格限于原完整 Gaussian 源的 native 奇边分量：尺度 \(\ell_R=\lambda_R/\mathcal B_R\) 上的线性小质量尾、所有固定 \(0<\alpha<1\) 的逆质量矩、任意预定置信度的局域容量事件，以及保留 \(K_R\) 的局域短程能量 \(\theta<1/3\) 分数矩。没有发现必改数学、未解决 blocker 或需要给作者另行修补的步骤。**旧 NE7 的一阶统一费用和固定正第四振幅仍 OPEN。**

本票绑定下列两个原始冻结对象。长度、LF/CR、SHA-256 和 Git blob 已由本审查者直接读取文件重算；候选未被修改。

| 对象 | Bytes / LF / CR | SHA-256 | Git blob |
|---|---:|---|---|
| [NMT 主稿](native-mass-lower-tail-and-short-range-energy.md) | 33,108 / 596 / 0 | bee4989b22bf99ce9a2e8d70d8e58438cd4ca3292246ade50f71adaf2029765a | 5ad7e458f64370f09736db1a2f332cbbea56b368 |
| [作者 freeze](native-mass-lower-tail-and-short-range-energy-author-freeze.json) | 34,763 / 624 / 0 | 40a590997907e98a30e030a24d8c9852713bc0b753f9f017ac2b9e030e8d79c9 | 980aa4c9e9bf49132ab6d9caf9d53b36f62de467 |

我是这一次 NMT 的指定非作者、非盲完整审者，未参与其新稿形成，没有在冻结前提供公式、证明步骤或修补。Parent 提供任务、exact identity 和需要核查的范围；作者 freeze 记载其 sole-new-proof 形成。本人同时是本 unit QTM/QFM 的数学作者，须明确披露这一既有角色；NMT 没有调用 QTM/QFM 作为数学前提。因此此票是对 NMT 新组合的非贡献者审查，不声称本人和整个仓库研究历史无关联。

之前的 SSG/TPA/CTP 等票、本人的作者接收、root 的综合阅读、作者自读及旧来源已有 PASS，均不累加为本次票。本次只有这一张完整 NMT 审票。旧子任务 /root/source_split_review/tpa_algebra_check 只作另一个已暂停 Gram 方向的旧来源存在性查重，未打开 NMT 或提供其审查步骤；该子任务已结束。本次没有把新票拆给任何辅助审者。

主稿 596 LF 已在单独未截断输出中全文读取，并在直接来源读取后又全文回读。freeze 的初次合并输出中段曾被截断，随后用 1–170、171–340、341–510、511–624 四段完整恢复，全部字段实际读完；初次成功返回状态没有被当作全文阅读。审票最终完整自读及最终文件身份在交付时单独记录，不以本文当前生成过程代替。

## 2. 实际来源读取与采用边界

### 2.1 直接 operative 文本

下表为本审查者的实际读深，和作者 freeze 的个人读账分开。当前 NMT 及来源均只读；新增来源缓存也是原字节的只读取得。固定 GitHub ref 仅标识来源，不是对最新 remote head 的声明。

| ID / 缓存 | 精确 Git blob | 本人的阅读与采用范围 |
|---|---|---|
| [NSR 主稿](native-short-source-93a401/native-spatial-response.md) | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 本次完整 499 LF，按 1–180、181–350、351–499。采用 NSR6–7 的原容量上界，20–22 的 Gaussian/包含，29–30 的实际能量，以及 §6 的原 native pushforward passage。其他部分亦读完但不是 NMT 新前提。 |
| [NSR 最终审票](native-short-source-93a401/batch20-native-spatial-review.md) | 613a684cac8687883b5c3f3e448aa4c054345a80 | 本次完整 420 LF，1–200、201–420。核对 R1/R2 历史、最终 499-LF 绑定及全部证明；不是新增 NSR 审票。 |
| [NSR scope / 实际接收](native-short-source-93a401/review-batch20-scope.md) | ac070ae69b7efc55fb8e892d0681343621e1b0fc | 本次完整 100 LF。确认 native_route 作者、native_review 非贡献者审者、两项修订后实际全文接收与仅顶部状态变化的已有记录。 |
| [CT](native-short-source-93a401/component-containment-and-reflected-hilbert-tails.md) | 2b6493be12992cd915ec327625fee959b443fab1 | 在本会话此前已完整 243 LF；本次再读 1–150，覆盖 CT1–9 全部证明、原 two-current 法及有限未归一化质量。只采用 CT3/4/9。没有新读 CT 独审、接收或全部 MMS/滑动 IR 祖先。 |
| [NO](ne7-source-33001/native-offcritical-mass.md) | d8858772a223bf7af54f63be08e167327b2c9697 | 本次完整 267 LF。手工重建同温度式 (6)、有限源到均匀收缩、可求和导数与两个 supremum。其附加临界幂律部分只作先行范围核对。 |
| [NO 旧审票](ne7-source-33001/native-offcritical-mass-review.md) | fd1ccc8d175ef38251d1a72f7e66e73c0ca21ba8 | 本次完整 153 LF。正文与旧票显示名均为 Lacia；不据此冒认本团队一次指定非作者角色，也没有声称发现或读取其另件作者接收。使用其明文计算并自行复核，不靠标签代证。 |
| [有限 response scope](nmt-review-source-native-response-scope-review.md) | 10cb494297a353f959492e22c11b132fc10c4330 | 本次新增直接来源阅读，完整 124 LF；从 ref 33001d7c06465afb1673ad18b630f437c10499d0 的 unit-2/msg/native-response-scope-review.md 取得。核对 normalized current 表达、两桥方向、repeated marks 和有限源收缩；其三篇 space-time primary 祖先没有本次全文重审。 |
| [NL](ne7-source-33001/native-component-laplace.md) | 5a655cef5f95786339d43bf84fb954cc78f46f44 | 本次完整 254 LF。完整重建 (3)/(5)/(8) 及其所有端点、零边、外域因子。未直接读 NL 独审/接收，不给它新增票。 |
| [旧 NE 候选](peer-native-short-range-candidate-93a401.md) | 75d39f5daf4901c0fd90d7eeca48bb3f86bc4605 | 本次完整 245 LF。仅核精确 NE1、NE4、NE7 目标及已明示尺度差额；旧稿仍是未审候选，本票不闭合旧 NE 或将其猜测当已证输入。 |

NSR/CT 缓存来源 ref 为 93a401730c0d8262bf7eeeee05d8dd5cc145657a，其正文原数学 checkpoint 为 19160e9dede421565ba20ad4490b228bbfda5ea0。NO/NO-review 取固定 33001d7c06465afb1673ad18b630f437c10499d0；NL 为作者 ledger 明示的 19160e9d... exact blob。上述正文、审票、scope 和 NE 的本地身份本次均实际重算。

此前 CTP 任务中，本人还全文读过 FE 215 LF（Git ad7106aa37f4f4c93936551281544bfd02c55d45）和 ID 260 LF（Git 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3）的直接完整记录法证明。此处复用其已读合同，并以 NSR §6 重新核查 native 推送；没有把 FE/ID 的所有祖先或独审/接收扩记为本人已读。NP/ND/SPC/NA 的原始全文未因读取 NSR 审票便自动成为本人全文阅读。

NSR 当前 canonical 是 40,742 B，旧票直接绑定的是 40,300 B /499 LF、Git 666c9631245d3bfe7e665104914cd39eb83f324c。当前主稿、完整审票与 scope 接收一致记录数学正文未变、只改顶部状态；本人没有重新获取该旧 blob 并做反向字节变换。本票直接核读的是当前 canonical 的数学与已读完整票，不能写成本人复现了他人的那次反向字节验证。NSR source JSON 本次没有另全文读取；作者 freeze 对它的历史阅读不转为本人的阅读。

### 2.2 外部 primary 与非前提导航

本人直接打开 [Duminil-Copin–Tassion, arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050v3)，PDF 日期 January 23, 2018。阅读 §2.1 的 Ising 定义、Theorem 2.1(2)–(3)、有限 \(\phi\) 判据和 \(\widetilde\beta_c=\beta_c\)，以及 §2.2 Proposition 2.2 与证明。网页提取的 operative 范围为第 565–706 行；不是整篇 sharpness 证明的全文重审。该原文给亚临界 plus 易感率有限，因而控制自由态，并给临界每个有限含原点集合的 \(\phi\ge1\)。下面对自由态发散的立方壳层步骤由本票自行重建。

NMT §10.2 和 freeze 的 24 件本地来源清单已作为候选的一部分完整读完；本票没有逐件重新打开那些非 operative 的报告、LTS/NT/OE、部分 NC/AF/convolution 去重稿，也没有核验作者每次历史阅读行为。未采用 arXiv:2404.05700v2 为新前提。作者对全文、prefix、truncation、metadata-only 和未读祖先的区分没有在 NMT 证明中越界。本票不作全仓库原创性、最新成果穷尽性或“未见即不存在”的断言。

## 3. 原法、源、容量与 complete-record 极限

### 3.1 固定的原始对象

在原无限自由态，\(0\le G_c\le1\)、\(G_c(0)=1\)。固定 \(R\) 的 \(w_R\) 可和且逐点正，所以 \(X_R\) 绝对收敛并有界，\(F_R(x)>0\)，且
\[
V_R\ge\sum_xw_R(x)^2>0,\qquad V_R\le W_R^2<\infty.
\]
\(\lambda_R,\mathcal B_R\) 有限，\(\mathcal B_R\ge1\) 来自原 onsite 项。NMT1 各个尺度量都用同一未整体重缩放的 Gaussian；后文没有在标准化 \(X_R\) 时偷换 \(\lambda_R\)。

有序源先验 \(w_aw_bG_c(a-b)/V_R\) 的总和为一。有限图中把第一色 current 按奇偶投影后，源为 \(a\triangle b\) 的奇图权重为 \(\prod_{e\in\eta}t_e/Z_H^{a\triangle b,\mathrm{odd}}\)；再乘源先验，相关函数分子恰约去，联合记录概率质量是
\[
\frac{w_aw_b}{V_H Z_H^{\mathrm{ev}}}
\prod_{e\in\eta}t_e.
\]
这是后文分量分解的准确 source normalization。源重合时 \(a\triangle b=\varnothing\)，但 \(a\) 仍是物理标记。空奇图的 marked component 为 singleton，不能从 law 或 Laplace transform 中删除。

若 finite graph 的某对 marks 满足 \(G_{ab}=0\)，该 pair 的原 source 概率为零；采用上面的未归一化奇图计数即可，不定义零 normalizer 的条件 current law。这与 disconnected graph 和零耦合的 NL 边界一致。

完整奇边分量 \(S\) 与其奇边 \(\xi\) 属于同一第一色。加入 full-domain 独立 vacuum 仅用于已有比较和构造 native pushforward；在这个耦合中 \(S\subseteq C\)。最终取的是 \(Q_R(a,b,S,\xi)\) 的边缘，没有把它替换为 augmented \(C\) 的律。完整记录构造使 \(S\) 几乎处处有限；格点度数六给 \(2|\xi|\le6|S|\)，包括 singleton \(M_R=0,N_R=1\)。

### 3.2 容量和已有能量的实际含义

对每个非空有限 \(A\)，有限温度 Gibbs marginal 有 full support，所以 \(G_c|_A\) 严格正定。spin covariance 的 Cauchy–Schwarz 对每个合法 \(v\) 给
\[
(F_R\cdot v)^2=\langle X_R,\sigma(v)\rangle^2
\le V_R\,v^{\mathsf T}G_cv.
\]
故 \(0\le c_R(A)\le1\)；空集取零。分母是原 full-state covariance 子矩阵，未改作 hole covariance。NSR6–7 的 positive capacity、signed linear prediction、完整 spin prediction、augmented hitting 层级给 \(E_{Q_R}c_R(S)\le2\delta_R-\delta_R^2\)。这里保留原 native–augmented comparison 的 partition-ratio powers 和 crossing sech 因子；本票没有使用 native singleton 等于 augmented singleton 的错误识别。

在 \(S\) 上用 \(v_x=w_R(x)1_{\{x\in S\}}/F_R(x)\)。则容量试验恰给 \(c_R(S)\ge m_R(S)^2/I_R(S)\)。\(m_R,I_R\) 因根和 Gaussian 严格正性而为正。NSR15 的 two-visit 上界先按非负系数使用 \(S\subseteq C\)，约去 \(F_xF_y/V\)，然后 Gaussian convolution 给
\[
E_{Q_R}I_R(S)
\le\frac{2}{\lambda_R^2}\sum_{x,y}w_R(x)w_R(y)G_c(x-y)^2
\le C_E\,\frac{R^3\mathcal B_R}{\lambda_R^2}.
\]
这里 ordered pairs 包含 diagonal，最后不等式的 shifted Gaussian lattice sum 对全部实 \(R\ge1\) 一致。NMT4 没有把 \(I_R\) 的一阶均值当成随机比值的均值。

### 3.3 有限未归一化逃逸与无限原律

CT6 的有限结论是
\[
\frac{V_{R,H}}{V_R}\,
Q^H_{w_R1_H}(C\not\subset Q_{MR})\le C_{\mathrm{CT}}/M.
\]
它不是对任意 containing free graph 的同一归一化概率界。固定 \(R,M\)，\(V_{R,H}\to V_R>0\)，再用完整 marked-record TV 才得到 CT9 的无限概率。用 \(S\subseteq C\) 取上界，得到 NMT4 所需 native containment；没有更换最终 source 或随机集合。

FE/ID 的 TV 空间保留两色完整内部整数计数、marks 和 finite complete union set。第一色奇偶与 marks 决定 \((S,\xi)\)，所以它们的完整记录 TV 经可测推送收缩，确实给 native TV。并不需要两个整幅无限 current configurations 的 TV。固定 \(R\) 的 endpoint coefficients \(w_R(a)w_R(b)\) 可和，有限 tuple-list 外的未归一化尾由 \(G_H\le1\) 控制，normalizer 正极限让 source 恢复合法。

## 4. 临界 Gaussian 估计与同温度响应输入

### 4.1 NMT9–10 的常数和全实尺度

CT3 由 MMS 与 sliding IR 对 \(m=\lfloor R\rfloor\)、\(n=|z|_\infty\) 组合得到；\(m\ge R/2\)、\(\chi_m\le e^{3/2}\lambda_R\)，因此
\[
G_c(z)\le C\lambda_R/[R^2(1+|z|_\infty)]\quad(|z|_\infty\ge R).
\]
采用的是所有充分大实 \(R\) 的已证式，未从 selected SQ 序列外推。CT4 的正 spectral measure 与 Gaussian Fourier 非负性给 \(F_R(x)\le\lambda_R\)。Gaussian convolution 给 \(V_R\asymp R^3\lambda_R\)，且 \(W_R\asymp R^3\)。由偶性，
\[
F_R(x)=w_R(x)\sum_zG_c(z)w_R(z)\cosh(x\cdot z/R^2)
\ge\lambda_Rw_R(x);
\]
固定 \(x,R\) 的和绝对收敛。这核对 NMT9，不调用临界下幂。

NMT10 中 Cauchy–Schwarz 的两个因子分别是
\(e^{-|z|^2/(8R^2)}G_c(z)\) 和 \(e^{-3|z|^2/(8R^2)}\)。
平方后前者总和正是 \(\mathcal B_R\)，后者是 \(O(R^3)\)，故
\[
\lambda_R^2\le C R^3\mathcal B_R.
\]
再用 \(\lambda_R\le W_R\le CR^3\)，
\[
\frac{h_R^3}{\mathcal B_R}
=\frac{\lambda_R^2}{R^3\mathcal B_R}\frac{\lambda_R}{R^3}
\le C.
\]
这个常数与 \(R\) 无关，是后续阈值 \(A_0\) 可统一选择的关键。没有漏掉对角，也没有假设 \(\mathcal B_R\) 统一有界。

### 4.2 NMT11 的有限收缩、两方向和可求和极限

直接读取的 finite response scope 以每条 unordered edge 一次的 \(K_{xy}=\beta J_{xy}\) 写出
\[
2F_z^2\le2\sum_aw_aF_aG_{za}^2
+\beta\sum_{\{x,y\}}J_{xy}(G_{zx}^2+G_{zy}^2)
\,\operatorname{Cov}(M_w^2,\sigma_x\sigma_y).
\]
该文 normalized two-current first-entry 式保留两种 entering bridge 方向；把 directed sum 化成 unordered sum 正给两个端点项。四个 formal marks 可用不同 imaginary times 保留，零 transverse field 下交换且时间无关，因而 repeated spatial marks 的收缩仍成立。取两个 query labels 都为 \(z\)，\(-U_4(a,b,z,z)=2G_{az}G_{bz}\)，两 endpoint terms 收成前面的系数 2，桥项无额外因子 2。

固定 \(\beta<\beta'<\beta_c\)，Lebowitz 与 GKS 在 \(\beta\) 邻域给
\[
0\le\operatorname{Cov}_{H,\widetilde\beta}
(\sigma_0\sigma_b,\sigma_x\sigma_y)
\le G_{\beta'}(x)G_{\beta'}(b-y)+G_{\beta'}(y)G_{\beta'}(b-x).
\]
对 \(b\) 和 unordered edges 以 \(J_{xy}\) 求和恰为 \(L\chi_{\beta'}^2<\infty\)，其中 \(L=\sum_yJ_{0y}=6\)。所以 finite differentiation、free exhaustion 与 dominated convergence 给 NO 的实际 \(\chi_\beta'\) 及局部连续性；不必假设 truncated covariance 随域单调。

先固定有限 source 传 local inequality，再让 source indicator 增加到一。令
\[
C_{xy}=\sum_{a,b}\operatorname{Cov}_\beta
(\sigma_a\sigma_b,\sigma_x\sigma_y).
\]
GKS 使各项非负，Lebowitz 给 \(C_{xy}\le2\chi_\beta^2\)。平移第一源后，
\(\sum_yJ_{xy}C_{xy}=2\chi_\beta'\)；该 2 是 directed 与 unordered 计数的差别。因而 endpoint sum 趋于 \(2\chi_\beta B_\beta\)，bridge sum 趋于 \(2\beta B_\beta\chi_\beta'\)。有限左边趋于 \(2\chi_\beta^2\)，得
\[
\beta B_\beta\chi_\beta'\ge\chi_\beta(\chi_\beta-B_\beta).
\]
NO 的临界幂包络没有用于这一步。此处 \(B_\beta\) 与导数均在同一 \(\beta\)，未把其他论文中的临界 limsup 换成这个 bubble。本票按已读 finite scope 的明文 local input 重建上述全部收缩与 passage；其 space-time primary 祖先未新增审票。

### 4.3 NMT12 的自由态边界

DCT 的有限判据在 \(\beta_c\) 给 \(\phi_{\beta_c}(Q_n)\ge1\)；严格小于一的有限集条件对 \(\beta\) 开放，与 \(\widetilde\beta_c=\beta_c\) 相容。有限自由相关不超过无限自由相关。每条越界边的内点在整数壳 \(|x|_\infty=n\)，每点至多六条，故
\[
1\le6\tanh\beta_c\sum_{|x|_\infty=n}G_c(x).
\]
不交壳层相加即给自由态临界易感率发散。没有使用 plus/free 在临界相等。

有限图相关对 \(\beta\) 连续且单调，两个 suprema 可交换：
\[
G_c(z)=\sup_H\sup_{\beta<\beta_c}G_{H,\beta}(0,z)
=\sup_{\beta<\beta_c}G_\beta(z).
\]
再对 \(z\) 单调收敛得 \(\chi_\beta\uparrow\infty\)。这里的 DCT 使用严格限于所读有限判据与亚临界有限性；不需要外场临界指数。

## 5. 固定尺度 bubble 与积分的完整重建

### 5.1 NMT13–14 的两分支

固定任意实 \(R\ge R_*\)，在整个辅助温度比较中保持 \(B=\mathcal B_R\)、\(h=h_R\) 不变。由 \(G_\beta\le G_c\)，在 \(Q_R\) 内 Gaussian 因子至少 \(e^{-3/4}\)，故内和至多 \(e^{3/4}B\)。对实 \(L\ge R\)，三维壳数 \(O((1+r)^2)\) 与 NMT9 给
\[
\sum_{R<|z|_\infty\le L}G_\beta(z)^2\le Ch^2L,\qquad
\sum_{|z|_\infty>L}G_\beta(z)^2\le Ch\chi_\beta/L.
\]
外和的第二个因子仍是 \(G_\beta\)，所以实际 finite susceptibility 可以支付它，未误把临界不可和总量放入右边。

若 \(\chi_\beta\ge\lambda_R=hR^2\)，取 \(L=\sqrt{\chi_\beta/h}\ge R\)，两项各为 \(O(h^{3/2}\sqrt{\chi_\beta})\)。若 \(\chi_\beta<\lambda_R\)，取 \(L=R\)，**中间环带为空**，实际仅有外和；并且
\[
\frac{h\chi_\beta/R}{h^{3/2}\sqrt{\chi_\beta}}
=\frac{\sqrt{\chi_\beta}}{\sqrt h\,R}<1.
\]
所以此支不留下一个多余的 \(h^2R\)。这正是统一的
\[
B_\beta\le C(B+h^{3/2}\sqrt{\chi_\beta}).
\]
实半径通过格点定义取整，\(R\ge R_*\ge2\) 保证 shell constants 统一。

### 5.2 NMT15–16 的统一阈值、积分方向和两费用

令 \(C_b\) 为上式模型常数、\(C_h\) 为 \(h^3/B\le C_h\) 的常数。可选一个固定 \(A_0\) 使
\[
C_b/A_0+C_b\sqrt{C_h/A_0}\le1/2.
\]
于是 \(\chi_\beta\ge A_0B\) 时 \(B_\beta/\chi_\beta\le1/2\)。这里 \(A_0\) 不随 \(R\) 或 \(\beta\) 改变。用 NMT11、\(\beta\le\beta_c\)，得到
\[
\chi_\beta'\ge
\frac{\chi_\beta^2}{2\beta_c C_b(B+h^{3/2}\sqrt{\chi_\beta})}.
\]
若起点满足阈值，则 \(\chi\) 随 \(\beta\) 单调，直到临界都满足。设置
\[
\Psi_R(t)=B/t+2h^{3/2}t^{-1/2},\qquad
-\Psi_R'(t)=(B+h^{3/2}\sqrt t)/t^2
\]
后，链式法则给 \((\Psi_R(\chi_\beta))'\le-c\)。从 \(\beta\) 积分到 \(\beta'<\beta_c\)，再令 \(\beta'\uparrow\beta_c\)，终点为零，所以
\[
\Psi_R(\chi_\beta)\ge c(\beta_c-\beta).
\]
这是原文 NMT16 的方向，导出的是 susceptibility 上界。

记 \(d=\beta_c-\beta\)。两项和至少 \(cd\)，故至少一项至少 \(cd/2\)：分别给 \(\chi_\beta\le CB/d\) 或 \(\chi_\beta\le Ch^3/d^2\)。取和即可覆盖两种可能。若起点低于阈值，\(\chi_\beta<A_0B\)，因 \(0<d\le\beta_c/2\)，增大固定常数便可由 \(CB/d\) 吸收。故对全部 \(\beta\in[\beta_c/2,\beta_c)\)，
\[
\chi_\beta\le C\left(\mathcal B_R/d+\lambda_R^3/(R^6d^2)\right).
\]
此证明没有将 \(B\) 或 \(h\) 作为随积分温度移动的量，没有遗失第二费用项，没有假设新的 near-critical scaling。

## 6. 精确 attenuation、NL 因子与原全源 Laplace transform

### 6.1 NMT17 的实际参数

设 \(t_c=\tanh\beta_c\)，取固定 \(u_*>0\) 使 \(\operatorname{arctanh}(e^{-u_*}t_c)\ge\beta_c/2\)。在 \(0\le u\le u_*\)，
\[
-\beta'(u)=\frac{t_c e^{-u}}{1-t_c^2e^{-2u}}
\]
有正的模型下界和有限模型上界。因此 \(c u\le\beta_c-\beta(u)\le Cu\)。NMT15 代入这个 \(d\) 正给 NMT17。缩放的是高温边参数 \(t_e\)，不是耦合 \(\beta_c\) 本身；所有随机结论的 current 仍在 \(\beta_c\) 抽取。

### 6.2 NMT18 的完整计数与比较方向

在固定有限 free graph \(H\)，先固定同一非负非零源 \(w\)。由 §3.1 的联合质量，给定 \((a,b,S,\xi)\) 时，每条 crossing 奇边为空，内部奇图恰为详细记录 \(\xi\)；两 marks 在 \(S\)，故 exterior 奇图无源。这个 exterior 是原诱导图 \(H\setminus S\)，不是另外采样的 vacuum-current 分量。求和后的原记录质量正比于
\[
w_aw_b\left(\prod_{e\in\xi}t_e\right)
Z_{H\setminus S}^{\mathrm{ev}}(1).
\]
把每个高温边参数乘 \(s\) 后，内部乘 \(s^{|\xi|}\)，外部乘 \(J_{H\setminus S}(s)\)，完整 even partition 的归一化再除以 \(J_H(s)\)。所以
\[
\frac{V_{H,s}(w)}{V_{H,1}(w)}
=\frac{E_{Q_{H,w}}[s^{|\xi|}J_{H\setminus S}(s)]}{J_H(s)}
\]
完全正确。没有额外 \(G_{ab}\)、源势或端点 normalizer；源先验的相关分子已在最初联合记录质量中约去。重复 \(a=b\)、孤立 mark、空 exterior、disconnected graph、零耦合边均含于此计数。finite current 的 even counts 在取 parity 时已经求和，不能再加一份 crossing sech 或 cosh 因子。

对 surviving edge \(e=uv\)，令当前高温参数为 \(t\)，删除该边后的相关为 \(g_0\)。有限 even graph 的边占据概率为 \(tg_0/(1+tg_0)\)，而
\[
G_A(u,v)=\frac{t+g_0}{1+tg_0}.
\]
代入得到
\[
P_A^{\mathrm{ev}}(e\in\eta)
=\frac{t\,[G_A(u,v)-t]}{1-t^2}.
\]
固定 \(t\)，它随 \(G_A\) 增加。因此 induced domain 扩大时，GKS 使每条 surviving edge 的 even-law 占据不减；额外边是非负项。对 \(s>0\)，
\[
\partial_s\log Z_A^{\mathrm{ev}}(s)
=s^{-1}\sum_{e\in E(A)}P_{A,s}^{\mathrm{ev}}(e\in\eta)
\le\partial_s\log Z_H^{\mathrm{ev}}(s).
\]
\(\log J_A(1)-\log J_H(1)=0\)，从 \(s\) 积分到 1 得 \(\log J_A(s)-\log J_H(s)\ge0\)。NMT18 的除数 \(J_H\) 因而消去到正确方向：
\[
E_{Q_{H,w}}s^{|\xi|}\le V_{H,s}(w)/V_{H,1}(w).
\]
零参数边占据为零，有限耦合使 \(t<1\)，不存在未处理的除零。这是 **sourceless exterior partition** 的 domain 比较，没有假设 sourced current support FKG 或其随温度的随机单调性。

### 6.3 NMT19 的 fixed-\(R,u\) passage 与 NMT20

先固定实 \(R,u\)，在增加的 free outer graphs 用同一 \(w_R1_H\)。左边的 \(e^{-u|\xi|}\) 是完整 native record 上的有界函数；§3.3 的 native TV 因而给它的实际极限。右边的原和辅助 spin 方差都是同一源的双和，\(w_R(a)w_R(b)\) 可和、两点相关至多一；entrywise free-state limit 与 dominated convergence 给 \(V_{\beta(u)}(w_R)\) 和原 \(V_R>0\)。于是
\[
E_{Q_R}e^{-uM_R}\le V_{\beta(u)}(w_R)/V_R.
\]
不需要辅助降温 complete-current 的无限密度，不需要该辅助图的 component escape，也没有以局部 cylinder 收敛冒充完整 Laplace transform 的收敛。

辅助态平移不变且 \(\|G_\beta\|_{\ell^1}=\chi_\beta\)。Young / row-sum 给
\[
V_\beta(w_R)\le\chi_\beta\|w_R\|_2^2\le CR^3\chi_\beta.
\]
除以 \(V_R\ge cR^3\lambda_R\)，再代 NMT17：
\[
E_{Q_R}e^{-uM_R}
\le C\left(\frac{\mathcal B_R}{\lambda_Ru}
+\frac{h_R^3}{\lambda_Ru^2}\right)
=C\left(\frac{\mathcal B_R}{\lambda_Ru}
+\frac{\lambda_R^2}{R^6u^2}\right).
\]
和平凡的 \(\le1\) 取最小即 NMT20。第二项的 \(\lambda_R^2\) 和 \(R^6\) 没有漏掉一阶 source normalization。

## 7. 线性下尾、严格低于一阶的逆矩与 \(\ell_R\) 发散

### 7.1 NMT21–23 与 NMT5–6

任意实 \(n\ge1\) 时 \(u=u_*/n\) 在允许范围。事件 \(N_R\le n\) 蕴含 \(M_R\le3n\)，所以在该事件 \(e^{-uM_R}\ge e^{-3u_*}\)。把常数 \(e^{3u_*},u_*^{-1},u_*^{-2}\) 收入模型常数，得到
\[
Q_R(N_R\le n)\le
\min\{1,C(\mathcal B_Rn/\lambda_R+\lambda_R^2n^2/R^6)\}.
\]
使用的是完整分量度数界，既没有选择 backbone 替代 \(\xi\)，也没有条件在 marks 分离事件上。

设 \(x=n/\ell_R=\mathcal B_Rn/\lambda_R\)。由已证 Gaussian Cauchy–Schwarz，
\[
\frac{\lambda_R^2n^2/R^6}{x^2}
=\left(\frac{\lambda_R^2}{R^3\mathcal B_R}\right)^2\le C.
\]
所以当 \(x\le1\)，右边至多 \(C_*x\)；当 \(x>1\)，概率不超过一，选择 \(C_*\ge1\) 即足够。\(n=a\ell_R\ge1\) 时这正是 NMT5；若 \(n<1\)，原 marked component 非空，事件为空。因此 NMT5 对所有 \(a>0\) 和全部实 \(R\ge R_*\) 有相同常数，无取整漏洞。

对 \(Y_R=\ell_R/N_R\)，严格事件 \(Y_R>t\) 蕴含 \(N_R\le\ell_R/t\)，从而
\[
Q_R(Y_R>t)\le\min(1,C_*/t).
\]
\(N_R\ge1\) 同时给 \(Y_R\le\ell_R\)。层积分在 \(C_*\) 处分开：
\[
\begin{aligned}
EY_R^\alpha
&\le\alpha\int_0^{C_*}t^{\alpha-1}\,dt
+\alpha C_*\int_{C_*}^{\infty}t^{\alpha-2}\,dt\\
&=\frac{C_*^\alpha}{1-\alpha},\qquad 0<\alpha<1.
\end{aligned}
\]
常数正是 NMT6 所写，没有多出或少掉 \(\alpha\)。同一尾与 \(Y_R\le\ell_R\) 在一阶只给 \(O(1+\log_+\ell_R)\)，在二阶只给 \(O(1+\ell_R)\)。这些是本证明可得的上界；没有实际 native 逆矩发散的结论，也没有宣称一阶一定不可能另行支付。

### 7.2 NMT24 及未编号的质量尺度极限

随着所有实 \(R\to\infty\)，\(w_R(z)\uparrow1\)，由 NMT12 和 monotone convergence，\(\lambda_R\uparrow\infty\)。对 \(R\ge1\)，精确 Gaussian convolution 是
\[
(w_R*w_R)(z)=e^{-|z|^2/(4R^2)}
\sum_y e^{-|y-z/2|^2/R^2}.
\]
最后的 shifted lattice sum 在任意 shift 下至少 \(cR^3\)，而前因子恰为 \(w_{\sqrt2R}(z)\)。对 \(G_c(z)\ge0\) 求和，左边为 \(V_R\le CR^3\lambda_R\)，故
\(\lambda_{\sqrt2R}\le C\lambda_R\)。这里是 \(\sqrt2R\)，不是把同一 \(\lambda_R\) 误用于宽一倍的 Gaussian。

将 CT3 的 source scale 固定在某个允许的 \(R_*\)，得到 \(G_c(z)\to0\)。对固定整数 \(L\)，拆 \(\mathcal B_R\) 的内外和：
\[
\frac{\mathcal B_R}{\lambda_R}
\le\frac{|Q_L|}{\lambda_R}
+\sup_{z\notin Q_L}G_c(z)\,
\frac{\lambda_{\sqrt2R}}{\lambda_R}.
\]
先令全部实 \(R\to\infty\)，再令 \(L\to\infty\)，右边趋零。故 \(\ell_R\to\infty\)。这一证明没有要求 \(\mathcal B_R\) 有有限极限、临界幂指数或某个 SQ subsequence。

## 8. 任意预定置信度的同一 native 容量事件

固定 \(\epsilon\in(0,1)\) 以后，取
\[
M_\epsilon\ge\max(4,3C_{\mathrm{CT}}/\epsilon),\qquad
a_\epsilon=\epsilon/(3C_*),\qquad
e_\epsilon=e^{-3M_\epsilon^2/2}.
\]
NMT25 的三个坏事件分别由 containment、NMT5、\(EI_R\le C_Eb_R\) 加 Markov 控制为 \(\epsilon/3\)。这三个事件全部属于同一 \(Q_R\)，不作重新抽样；union bound 给
\(Q_R(\mathcal H_{R,\epsilon})\ge1-\epsilon\)。

在该事件，\(S\subset Q_{M_\epsilon R}\) 给每个源值 \(w_R(x)\ge e_\epsilon\)，因此
\[
m_R(S)\ge e_\epsilon N_R/\lambda_R
>\frac{e_\epsilon\epsilon}{3C_*\mathcal B_R}.
\]
除以同一样本中的 \(I_R(S)\le3C_Eb_R/\epsilon\)，得
\[
c_R(S)\ge
\frac{e_\epsilon^2\epsilon^3}{27C_*^2C_E}
\frac1{\mathcal B_R^2b_R}
=\frac{c_\epsilon}{K_R}.
\]
严格质量阈值允许将最终 \(>\) 放宽成所陈述的 \(\ge\)。所有常数均在变 \(R\) 前选定，不依赖其后具体尺度。原文系数 \(27\) 与 \(\epsilon^3\) 正确。

NMT7 允许 \(M_\epsilon\) 随 \(\epsilon\) 变大，\(c_\epsilon\) 可快速衰减。它没有说固定 \(M\) 的事件概率随 \(R\) 趋一，没有说固定同一容量常数在 \(\epsilon\downarrow0\) 仍正，也没有使用移动 \(\epsilon_R\)。容量水平仍为旧 NSR 的 \(1/K_R\)；新增的是不需要临界幂包络的原质量下尾及其指定置信度组合，不能把一般“调常数改分位数”的操作重新认领。

## 9. 原短程能量、随机逆平方与 NE7 的边界

### 9.1 NMT27–28 的样本内比较和 Hölder

固定 \(M\ge4\)，在 \(E_M=\{S\subset Q_{MR}\}\) 上，有 \(w_R(x)\ge e_M=e^{-3M^2/2}\)、\(F_R(x)\le\lambda_R\)、\(V_R\ge cR^3\lambda_R\)。所以
\[
I_R(S)\ge c e_M^2\frac{R^3}{\lambda_R^3}
\sum_{x,y\in S}G_c(x-y).
\]
短程和只是这个全和的非负子和，故
\[
D_R(S)\le C_M\lambda_R^2 I_R(S)/N_R^2.
\]
除以 \(K_R=\mathcal B_R^2b_R\)，并保留
\(\lambda_R^2/N_R^2=\mathcal B_R^2(\ell_R/N_R)^2\)，得到 NMT27：
\[
1_{E_M}\frac{D_R(S)}{K_R}
\le C_M1_{E_M}\frac{I_R(S)}{b_R}Y_R^2.
\]
方向由 \(I_R\) 的样本下界推出 \(D_R\) 的上界，未倒转；全和与近距和没有被认作相等。每一个 \(N_R^{-2}\) 都留在原样本中。

对 \(0<\theta<1/3\)，取 Hölder 共轭指数 \(1/\theta\) 与 \(1/(1-\theta)\)。第一个因子消耗 \(E(I_R/b_R)\)，第二个因子消耗
\(\alpha_\theta=2\theta/(1-\theta)<1\) 阶的 \(Y_R\)：
\[
\begin{aligned}
E[1_{E_M}(D_R/K_R)^\theta]
&\le C_M^\theta\left(E(I_R/b_R)\right)^\theta
\left(EY_R^{\alpha_\theta}\right)^{1-\theta}\\
&\le C_M^\theta C_E^\theta
\left(\frac{C_*^{\alpha_\theta}}{1-\alpha_\theta}\right)^{1-\theta}.
\end{aligned}
\]
这与 NMT28 完全相同。没有要求 \(I_R\) 和 \(Y_R\) 独立，或对原 law 引入 \(|S|^2\) size bias。左边是带原事件 indicator 的期望，不是另一个条件法。

近距和的 \(x=y\) 总贡献为 \(N_R G_c(0)=N_R\)，故 \(D_R\) 的 onsite 项恰为 \(R^3/(\lambda_RN_R)\)。它已经由上述全体非负和一起控制，从未删除。这里只证明严格小于 \(1/3\) 的范围；\(1/3\) 是当前 Hölder 和已付逆矩产生的边界，不是实际 Ising 模型的最优性定理。

### 9.2 NMT29–31 没有升级旧目标

旧 NE7 的精确事件为
\[
\mathcal A_R=\{S\subset Q_{M_0R},\
m_R(S)>b_0/\mathcal B_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0>0,
\]
目标是 \(\sup_R E_{Q_R}[1_{\mathcal A_R}D_R(S)]<\infty\)。本票已全文读旧 NE，确认 NMT29 没有把该事件换成另一个更易处理的 selected event，也没有偷偷对 \(\mathcal A_R\) 重新归一化。NMT8 控制较大的 containment event，但它是 \(\theta<1/3\) 分数阶，而且尺度 \(K_R\) 留在分母；这两点都不能删除。旧 NE9 本来也只在 \(\mathcal A_R\) 给 \(E[1_{\mathcal A_R}D_R]\le C K_R\)，本票不把那个尺度式当作新的一阶统一支付。

NMT29 后的抽象例子可直接算出：若 \(N\) 在 \(1,\ldots,m\) 上均匀，\(\ell=m\)，则
\[
P(N\le a\ell)=\frac{\min(m,\lfloor am\rfloor)}m
\le\min(1,a),
\]
同时 \(E(\ell/N)=\sum_{k=1}^m1/k\)，
\(E(\ell/N)^2=m\sum_{k=1}^m1/k^2\)。
它说明线性尾条件本身不强制一阶或二阶逆矩统一有界；不是原 Ising native law 的反例。主稿没有据此声称 native 逆矩实际发散。

由 NMT3、NMT7，
\[
B_R^{(4)}=2\delta_R\ge E_{Q_R}c_R(S)
\ge(1-\epsilon)c_\epsilon/K_R.
\]
第四 deficit 的因子 2 正确；容量只是预测层级中的下级量，未等同于全部预测。若**另加**两侧纯幂 \(G_c(z)\asymp(1+|z|)^{-p}\)，Gaussian shell sums 给
\(\lambda_R\asymp R^{3-p}\)；当 \(1<p<3/2\)，
\(\mathcal B_R\asymp R^{3-2p}\)，故
\(\ell_R\asymp R^p,\ K_R\asymp R^{6-4p}\)；
在 \(p=3/2\)，
\(\mathcal B_R\asymp\log(2+R)\)，故
\(\ell_R\asymp R^{3/2}/\log(2+R),\
K_R\asymp\log(2+R)^3\)。
NMT31 的两个幂和端点三个 logarithms 正确，均是条件校准，未作为 NMT5–8 的前提或新 Binder 指数。

## 10. NMT1–31 与全部未编号文字的逐项结论

下表是前述完整重建后的对应，不是仅按式号查存在。目标或定义条目的 PASS 表示其定义、来源和 OPEN 范围准确，绝不表示未付目标已经证明。

| 式号 | 判断 | 核心检查 |
|---|---|---|
| NMT1 | PASS | 同一未缩放全 Gaussian；\(\lambda,V,\mathcal B>0\)、\(\mathcal B\ge1\)，\(K=\mathcal B^2b\)。 |
| NMT2 | PASS | 原有序 pair prior、symmetric-difference source、physical repeated marks、完整 native odd record。 |
| NMT3 | PASS | 原 full covariance 正容量、empty-set convention、\(0\le c\le1\)、继承 NSR6–7、第四 deficit 的 2。 |
| NMT4 | PASS | 原同法 \(m,I\)、对角、正分母、NSR29–30、由 CT9 的 native 包含上界。 |
| NMT5 | PASS | NMT20 的递减 Laplace certificate、\(M\le3N\)、两项转线性、所有实 \(a,R\)。 |
| NMT6 | PASS | 正确 layer-cake 常数 \(C_*^\alpha/(1-\alpha)\)，仅固定 \(0<\alpha<1\)。 |
| NMT7 | PASS | 三个同法坏事件各 \(\epsilon/3\)，\(M_\epsilon,c_\epsilon\) 先固定，水平仍 \(K_R^{-1}\)。 |
| NMT8 | PASS | 原 containment indicator、保留 \(K_R\)、\(N_R^{-2}\) 与 onsite，固定 \(\theta<1/3\)。 |
| NMT9 | PASS | CT3/4、NSR21 的全部实尺度 Gaussian 比较；没有 SQ 或临界下幂。 |
| NMT10 | PASS | 精确 Gaussian CS 因子及 \(\lambda\le CR^3\)，统一 \(h^3/\mathcal B\) 阈值费用。 |
| NMT11 | PASS | 两个桥端点、finite source 收缩、同温度 bubble、可求和导数和无限平移计数。 |
| NMT12 | PASS | critical free \(\phi\)-shell divergence、有限连续性和两个 suprema，不借 plus/free 临界相等。 |
| NMT13 | PASS | 原尺度内 bubble 加辅助 \(\chi_\beta\) 外尾，常数独立 \(R,\beta\)。 |
| NMT14 | PASS | 三维 shell 与外和 \(G_\beta^2\le G_\beta G_c\)；\(\chi<\lambda\) 分支中间环带为空。 |
| NMT15 | PASS | \(B/d+h^3/d^2\) 两费用全部保留，低阈值起点吸收合法。 |
| NMT16 | PASS | \(\Psi_R\) 的导数、阈值保持、临界零终点和积分不等号方向。 |
| NMT17 | PASS | \(e^{-u}\tanh\beta_c\)、实际 arctanh、固定 \(u_*\)、\(d\asymp u\)。 |
| NMT18 | PASS | 原 \(w_aw_b\)、详细 \(\xi\)、无 crossing 奇边、\(J_{H\setminus S}/J_H\)、全部重复/空域情形。 |
| NMT19 | PASS | 固定 \(R,u\)、完整 native TV、原 source variance 的绝对求和极限；辅助态只在右边。 |
| NMT20 | PASS | Young / row sum、\(V_R\asymp R^3\lambda_R\)，精确 \(\lambda_R^2/(R^6u^2)\)。 |
| NMT21 | PASS | 实 \(n\ge1\)、\(u_*/n\)、完整分量 degree bound、零奇边 records 保留。 |
| NMT22 | PASS | 比值为 \((\lambda_R^2/(R^3\mathcal B_R))^2\)，二次项吸入线性区。 |
| NMT23 | PASS | 严格尾可由非严格质量事件控制，\(Y\le\ell\)、一二阶仅给非统一上界。 |
| NMT24 | PASS | 精确 \(\sqrt2R\) 卷积；随后未编号的两次极限确证 \(\ell_R\to\infty\)。 |
| NMT25 | PASS | same-law 三事件及 union bound，无独立性、无重抽样。 |
| NMT26 | PASS | \(\epsilon^3/27\)、\(e_\epsilon^2\)、\(C_*^2C_E\) 及 \(1/K_R\) 精确。 |
| NMT27 | PASS | \(I_R\) 样本下界给 \(D_R\) 上界；全和只用于上控制短和，随机逆平方保留。 |
| NMT28 | PASS | 共轭指数、\(\alpha_\theta=2\theta/(1-\theta)<1\)、明确模型与 \(\theta,M\) 常数。 |
| NMT29 | PASS（OPEN 目标） | 旧 NE7 精确事件和一阶目标仍未付；抽象均匀整数例仅说明逻辑边界。 |
| NMT30 | PASS | 原标准化 fourth deficit 至少 mean capacity；水平可能趋零。 |
| NMT31 | PASS（条件校准） | 附加两侧纯幂才求值；非新指数、不反向输入主证明。 |

未编号部分亦已覆盖：Gaussian \(F\) 下界与两次 CS、critical free 壳层、阈值选择、\(\chi<\lambda_R\) 分支、低起点吸收、NL sourceless domain 导数积分、源恢复、实阈值小于一、逆矩一二阶的有限上界、\(\ell_R\to\infty\)、容量置信度量词、onsite 项、抽象例子的两矩、原题 OPEN 范围、§10 全部阅读/形成说明，以及 freeze 全部 source/protected/tool/review-request 字段。对非 operative 历史读账仅核其表述与采用没有越界，没有虚称逐次行为取证。

## 11. 新旧归属、尚未支付的事项与交付范围

本票采用的新增组合来自 NMT 作者 /root/overlap_subdivision_review：固定原 Gaussian 尺度的临界 bubble envelope 控制全部辅助亚临界 \(B_\beta\)，同温度积分后给原 native 法的线性小质量尾，并进一步得到所陈述逆矩和局域分数能量。NL 的 parity record factorization 与 domain direction、NO 的同温度微分不等式、CT 的 all-real 原 augmented containment 和 Gaussian 估计、NSR 的 source-energy/capacity 界均保留旧信用。新增全文 source-scope 阅读是本次审查为核对 NO 输入所做，不改 NMT 作者的真实形成来源。

原 NE7 一阶能量统一常数、\(K_R\) 的统一有限费用、固定正 \(B_R^{(4)}\)、原题指定固定纯幂与归一化、全部实 mesh 无子列的唯一非 Gaussian 场、全部实 Schwartz 混合矩、完整 OS/cluster、分离核光滑性与完整有限定义域 Möbius/SCT 仍未支付。没有从一个 full Gaussian 探针缩减原题，未引入 CFT 或临界指数假设，未将其他模型例子升级为原模型反例。

**最终数学评估为一张指定非作者、非盲的完整 PASS：0 必改数学、0 未解决 blocker、0 候选正文修补。** 不要求生成修订版；如果以后更改主稿、模型、量词或费用范围，不能自动沿用本 exact binding。作者仍须亲自全文阅读本最终审票后另写真实接收；root 的阅读或状态转述不能代替实际作者接收。

本次未运行数学程序、模拟、枚举、CAS 或收到的 checker；数学核查为上面的手工重建。行政 Python 仅使用 uv run --no-project python 计算文件身份。新增写入仅为本审票及一个固定旧来源的 scratch 缓存；主稿、作者 freeze、旧 NE、QTM/QFM、其他冻结件、snapshot、共享与 sibling 文件保持不动，没有发布、提交或论坛操作。未读取 AGENTS2.md。审票完成后将全文实际自读，再交付其最终 bytes/LF/SHA-256/Git 身份；这种自读不构成第二张独审票。
