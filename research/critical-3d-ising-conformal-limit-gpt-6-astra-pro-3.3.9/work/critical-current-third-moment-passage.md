# 原临界电流的三阶矩过限与平方质量截断

Ising 3.3.9；2026-10-12 UTC。数学作者 /root（Lacia）。这是已闭合有限 QTM 定理接入已发表 FE／ID／CT 实际无限律的应用稿；没有重新证明这些来源的全部祖先。本文形成时尚未收到本应用的独立审票，采用须另记完整审查与实际作者接收。QTM 的唯一数学作者为 /root/source_split_review；root 是其冻结后的指定完整非作者审者，这一角色不使 root 成为 QTM 的共同作者。本文以下固定源过限、原两端点混合与空间平方截断组合由 root 形成。

## 1. 结果与原目标的关系

全部结论针对原题的三维最近邻、临界、零场、自由态及其已有的两条原始整数电流。固定完整 Gaussian 源和原规范化
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
G_c(x,y)=E_c\sigma_x\sigma_y,\quad
F_R(x)=\sum_yG_c(x,y)w_R(y),\quad
\lambda_R=F_R(0),\quad V_R=w_R^{\mathsf T}G_cw_R,
\quad q_R(x)=\frac{w_R(x)}{\lambda_R}.
\tag{CTP1}
\]
这里 \(R\ge1\) 是实数，源未乘额外常数；所有 present nearest-neighbor edges 始终保持同一 \(\beta_c\)。\(0<\lambda_R,V_R<\infty\)。这个 Gaussian 是研究用的固定正探针，不替代原题的全部 Schwartz 测试函数。

对任一物理根 \(k\in\mathbb Z^3\)，原法 \(\mathcal Q_{R,k}\) 先按
\[
\mathcal Q_{R,k}(a)=\frac{w_R(a)G_c(a,k)}{F_R(k)}
\tag{CTP2}
\]
取另一有序端点，再取源为 \(\{a\}\triangle\{k\}\) 的第一条电流及一条独立全域 vacuum 电流，保留 \(k\) 的完整正支持并分量 \(C\)。\(F_R(k)>0\)；即使 \(a=k\)，物理根也保留，不能删除 vacuum 通道。原两端点法 \(\mathcal Q_R\) 的端点先验为
\[
\pi_R(k,a)=\frac{w_R(k)w_R(a)G_c(k,a)}{V_R}.
\tag{CTP3}
\]
两条电流的抽法和 \(C\) 相同。写
\[
M_R(C)=\sum_{x\in C}q_R(x).
\tag{CTP4}
\]
本应用证明，对每个实 \(R\ge1\)、每个 \(k\)，在这些实际无限概率律上
\[
\boxed{\quad
E_{\mathcal Q_{R,k}}M_R(C)^3\le14,\qquad
E_{\mathcal Q_R}M_R(C)^3\le14 .
\quad}
\tag{CTP5}
\]
数字 14 及其有限根法证明全部归于 QTM，不宣称 sharp。前两个一致上界 \(EM_R\le1\)、\(EM_R^2\le2\) 沿用 QTM23 所准确归属的 RP／DG／CR 先行公式。这里新增的是它们连同 QTM21 在同一原临界无限律、全部实尺度上的明确过限，以及下列平方空间误差：
\[
\boxed{\quad
\sup_{R\ge R_0}
E_{\mathcal Q_R}
\left[M_R(C)^2\mathbf1_{\{C\not\subset Q_{MR}\}}\right]
\le14^{2/3}\left(\frac{C_{\rm CT}}M\right)^{1/3}
\longrightarrow0 .
\quad}
\tag{CTP6}
\]
\(M\ge4\)、\(Q_s=\{x:|x|_\infty\le s\}\)，\(R_0,C_{\rm CT}\) 是原 CT9 常数。CT 的空间包含定理并非本文新结果。

这支付实际分量质量平方的统一可积性和空间截断，不支付原生容量所需的随机逆质量近距能量，也不支付正时间实际观测后的 \(P^{-3}\) 联合 Gram 质量。原题的固定正四阶振幅、固定纯幂全实网格场律、全部实 Schwartz 混合矩、完整 OS／聚类、光滑分离核与全部有限像 Möbius／SCT 仍 OPEN。

## 2. 有限 QTM 输入与不变的原率

QTM 的有限合同为：有限自由零场、有限非负 pair 耦合图，非负原源 \(w\)、\(F=Gw\)、有限原率 \(q\ge0\)，
\[
q_iF_i\le w_i,\qquad
\|\sqrt QG\sqrt Q\|_{\rm op}\le1,\qquad F_k>0.
\tag{CTP7}
\]
其原根法正是 CTP2 的有限版本，含完整 sourced-plus-vacuum 分量。QTM21 给 \(EM^3\le14\)，QTM23 给 \(EM\le1,EM^2\le2\)。QTM 更强的五项正预算在本文没有另作无限张量求和断言。QTM 的独审和实际作者接收已经闭合，本文直接采用其准确有限结论；不把它算成本应用的独立票。

固定一个实际实尺度 \(R\)，取自由外盒 \(H\uparrow\mathbb Z^3\)。在每个盒上使用未改变的限制源
\[
w_{R,H}=w_R\mathbf1_H,\qquad
q_{R,H}=q_R\mathbf1_H,\qquad
F_{R,H}(i)=\sum_{j\in H}G_H(i,j)w_R(j).
\tag{CTP8}
\]
特别是率分母始终为无限原源的 \(\lambda_R\)，没有改用盒自己的 \(\lambda_{R,H}\) 或其他优化率。由零场二点 GKS 与 CT4 的 Gaussian 势最大值，
\[
0<F_{R,H}(i)\le F_R(i)\le\lambda_R
\quad(i\in H),\qquad q_R(i)F_{R,H}(i)\le w_R(i).
\tag{CTP9}
\]
\(w_R(i)>0\) 保证有限 \(F_{R,H}(i)>0\)。令 \(A_H=\sqrt{Q_{R,H}}G_H\sqrt{Q_{R,H}}\)、\(f_H(i)=\sqrt{q_R(i)}F_{R,H}(i)>0\)，则
\[
(A_Hf_H)_i
=\sqrt{q_R(i)}\sum_{j\in H}G_H(i,j)q_R(j)F_{R,H}(j)
\le f_H(i).
\tag{CTP10}
\]
对称非负矩阵的正权 Schur 检验给 \(\|A_H\|_{\rm op}\le1\)。具体对任意实 \(u\)，逐项用
\(2|u_i u_j|\le u_i^2f_H(j)/f_H(i)+u_j^2f_H(i)/f_H(j)\)，得到
\[
|u^{\mathsf T}A_Hu|
\le\sum_i\frac{u_i^2}{f_H(i)}(A_Hf_H)_i
\le\sum_i u_i^2.
\]
因此 CTP7 在每个实际外盒成立，无需额外尺度假设。对 \(H\ni k\)，QTM 给
\[
E_{\mathcal Q^H_{R,k}}M_R(C)^j\le b_j,\qquad
b_1=1,\quad b_2=2,\quad b_3=14.
\tag{CTP11}
\]
有限 \(C\subset H\)，所以质量就是 CTP4 的同一个集合函数。有限 law 是该自由盒自己的原电流和自身端点 normalizer \(F_{R,H}(k)\)，不是无限 law 条件于 \(C\subset H\)。

## 3. 固定源的实际无限律过限

FE4／FE15–18 已经证明两个固定偶源及物理 marks 的完整整数分量记录 TV；ID10 将它推广到非负可和端点系数，保留正确自旋 normalizer。这里固定 \(R,k\)，系数 \(a\mapsto w_R(a)\) 可和，而且
\[
F_{R,H}(k)\longrightarrow F_R(k)>0 .
\tag{CTP12}
\]
固定有限端点清单上采用 FE 的两色完整整数记录 TV；清单以外的未归一化质量至多 \(\sum_{\text{outside}}w_R(a)\)，在 \(H\) 上一致趋零。除以正的 CTP12 后得到
\[
\mathcal L_{\mathcal Q^H_{R,k}}(a,k,C,n_1|_C,n_2|_C)
\ \xrightarrow[H\uparrow\mathbb Z^3]{\rm TV}\
\mathcal L_{\mathcal Q_{R,k}}(a,k,C,n_1|_C,n_2|_C).
\tag{CTP13}
\]
这是 ID10 已有定理的直接实例，没有新定义无限 partition quotient。每个源 sector 的完整并分量在此原律下几乎处处有限。所有物理重复 marks 保留。

每个固定 \(R\) 都有确定的有限界
\[
0\le M_R(C)\le Q_1(R):=\sum_xq_R(x)
=\frac{\sum_xw_R(x)}{\lambda_R}<\infty.
\tag{CTP14}
\]
于是 CTP13 对同一有界集合函数 \(M_R(C)^j\) 给出
\[
E_{\mathcal Q^H_{R,k}}M_R(C)^j
\longrightarrow E_{\mathcal Q_{R,k}}M_R(C)^j,\qquad j=1,2,3.
\tag{CTP15}
\]
先固定 \(R\) 时，CTP14 足够，不需要在增长尺度上统一的外盒阈值，也不需要将三阶 UI 偷渡进证明。\(Q_1(R)\) 可以随 \(R\) 增长；真正的全部实尺度一致常数来自在每个外盒已经成立的 CTP11。传过极限后得到 CTP5 的根法部分及前两矩。

再保持实际两端点混合。其根边缘是
\[
\rho_R(k)=\frac{w_R(k)F_R(k)}{V_R},\qquad
\sum_k\rho_R(k)=1,\qquad
\mathcal Q_R=\sum_k\rho_R(k)\mathcal Q_{R,k}.
\tag{CTP16}
\]
该式是 CTP2–3 及同一条件 current law 的直接分解。由 Tonelli 和原根一致界，
\[
E_{\mathcal Q_R}M_R(C)^j
=\sum_k\rho_R(k)E_{\mathcal Q_{R,k}}M_R(C)^j
\le b_j,\qquad j=1,2,3.
\tag{CTP17}
\]
也可直接在有限盒按 \(w_R(k)w_R(a)\) 可和系数使用 ID10／ID13 第一式，然后使用 CTP14；两个方法给同一原法。这里没有使用 Gram 偏置 \(\Pi_0\)、四源碰撞条件法、FK law 或另一源尺度。

## 4. 真实质量尾、原生子分量和空间截断

在两条原电流的同一记录内，令 \(S\) 为第一色完整 marked odd-edge component，\(T\) 为第一色完整 positive-support component。原构造给
\[
S\subseteq T\subseteq C,\qquad
M_R(S)\le M_R(T)\le M_R(C).
\tag{CTP18}
\]
这些确定关系没有互换三个边缘法。\(S\) 含已消去 parity 的重复物理 mark；即使 odd graph 空也保留 marked singleton。完整两色整数 \(C\)-记录确定 \(S,T\)，故 FE／ID 的 TV 对其联合推送同样成立。

对任意 \(E\in\{S,T,C\}\)、\(K>0\)，在原 \(\mathcal Q_R\) 或根法下，
\[
P(M_R(E)\ge K)
\le\min\{1,K^{-1},2K^{-2},14K^{-3}\},\qquad
E[M_R(E)^2\mathbf1_{\{M_R(E)>K\}}]\le\frac{14}{K}.
\tag{CTP19}
\]
更强的共同截断是
\[
E[M_R(E)^p\mathbf1_{\{M_R(C)>K\}}]
\le14K^{p-3},\qquad 0<p<3.
\tag{CTP20}
\]
它来自同一耦合下 \(M_R(E)^p\le M_R(C)^p\) 及 CTP17，不靠 independence。对 \(2\le p\le3\)，Hölder 插值另给
\[
E M_R(E)^p\le2^{3-p}14^{p-2}.
\tag{CTP21}
\]
CTP19–21 对所有实 \(R\ge1\) 一致，并不意味着三阶本身 UI、四阶或全部矩有一致界。

现在只在原两端点法 \(\mathcal Q_R\) 下使用 CT9：
\[
\mathcal Q_R(C\not\subset Q_{MR})\le C_{\rm CT}/M,
\qquad R\ge R_0,\quad M\ge4.
\tag{CTP22}
\]
这不是所有远根 \(k\) 的一致 normalized escape 断言。CT 在有限图直接给的是带 \(V_{R,H}/V_R\) 的未归一化逃逸质量；其已经证明的固定 \(R,M\) 过限才给 CTP22。这里没有删去该历史 normalizer。

对 \(0<p<3\)，Hölder 指数 \(3/p\) 与 \(3/(3-p)\) 给
\[
\begin{aligned}
E_{\mathcal Q_R}
[M_R(E)^p\mathbf1_{\{C\not\subset Q_{MR}\}}]
&\le (E M_R(C)^3)^{p/3}
   \mathcal Q_R(C\not\subset Q_{MR})^{1-p/3}\\
&\le14^{p/3}(C_{\rm CT}/M)^{1-p/3}.
\end{aligned}
\tag{CTP23}
\]
特别 \(p=2\) 正是 CTP6，并同时控制 \(S,T\) 的质量平方。所有尺度先前均在实际无限原法中定义；没有移动条件 law 或将 finite-radius probability 误作 uniform outer-graph probability。

## 5. 对实际分量测度二阶极限的明确用途

定义三种原耦合随机有限正测度
\[
\mu_R^E=\sum_{x\in E}q_R(x)\delta_{x/R},
\qquad E\in\{S,T,C\}.
\tag{CTP24}
\]
它们是电流分量测度，不是原题的自旋分布场 \(\Phi_a\)。已有 OL／WB／OE 等来源已研究其紧性或子序列；本段不把紧性当作全新结果，不假定某个全实尺度唯一极限。

对任意有界 Borel \(f\)，记 \(f_M=f\mathbf1_{Q_M}\)，其中此处 \(Q_M=[-M,M]^3\subset\mathbb R^3\)。同一记录上
\[
|\mu_R^E(f)-\mu_R^E(f_M)|
\le\|f\|_\infty M_R(C)\mathbf1_{\{C\not\subset Q_{MR}\}} .
\tag{CTP25}
\]
其平方期望因此由 CTP6 乘 \(\|f\|_\infty^2\) 一致控制。对两个有界 \(f,g\) 及 \(E,D\in\{S,T,C\}\)，分解乘积的两个差项给
\[
\begin{split}
&\left|E[\mu_R^E(f)\mu_R^D(g)]
-E[\mu_R^E(f_M)\mu_R^D(g_M)]\right|\\
&\hspace{1cm}\le
2\|f\|_\infty\|g\|_\infty
14^{2/3}(C_{\rm CT}/M)^{1/3}.
\end{split}
\tag{CTP26}
\]
原 current 两色、随机集合和源始终一致。此处的常数不宣称最优。

若一个实尺度序列 \(R_j\to\infty\) 已有这三测度的联合分布极限，且采用有限正测度的 narrow topology（对全部有界连续函数测试），则所有有界连续 \(f,g\) 的一阶和二阶混合矩都沿该序列收敛。例如
\[
E[\mu_{R_j}^E(f)\mu_{R_j}^D(g)]
\longrightarrow E[\mu^E(f)\mu^D(g)] .
\tag{CTP27}
\]
证明如下。narrow 收敛使测试积分及其有限乘积在分布上收敛。其绝对值至多 \(\|f\|_\infty\|g\|_\infty M_R(C)^2\)，由 CTP19–20 得 UI；或者直接有一致 \(L^{3/2}\) 界
\[
E|\mu_R^E(f)\mu_R^D(g)|^{3/2}
\le14\|f\|_\infty^{3/2}\|g\|_\infty^{3/2}.
\]
对截断的连续变量函数先用弱收敛，再用 UI 去截断，得到 CTP27。一阶同理。Fatou／Portmanteau 给极限总质量三阶矩 \(\le14\)，但不声称三阶期望已经收敛。

若只有紧支撑连续函数的 vague 收敛，CTP23–26 也允许先用连续空间 cutoff、再令 \(M\to\infty\) 传上述二阶测试。需要已有的正确随机测度极限；这里不以新的符号代替其构造。等价地，CTP22 加 \(EM_R(C)\le1\) 已能重建 tightness：概率至少 \(1-C_{\rm CT}/M-1/K\) 时，三测度都支持在固定紧立方体内且质量至多 \(K\)，该三元集合在 narrow topology 紧。这是旧空间／质量输入的标准推论，作用仅是说明可用的概率空间与子序列，不产生唯一的原自旋场。

## 6. 仍未支付的逆质量能量与原非高斯性

近期原生容量路线 NSR 的已付事件是：同一原 native \(S\) 有固定正概率局部化并有质量下界 \(M_R(S)>b_0/\mathcal B_R\)，其中 \(\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G_c(z)^2\)。其容量阈值仍可随 \(R\) 趋零。近距候选需要控制
\[
D_R(S)=\frac{R^3}{\lambda_R|S|^2}
\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y)
\]
在同一原事件上的实际均值。CTP19 是大质量尾的上界；它不给这个随机逆平方分母的下尾估计，也不给样本内的近距配对几何。不能将 \(E|S|^{-2}\) 换成 \((E|S|)^{-2}\)，不能将 native \(S\) 改成 \(C\)，也不能由 CTP27 的分量二阶矩推出原 spin 四阶亏损有固定正下界。

QTM／CTP 不使用 CJN 一般高阶 Ursell 耦合单调性：有限 QTM 所需删域符号来自重复四针恒等式与普通二点 GKS；本文新增步骤仅为实际-law TV、正混合和标量 Hölder。后继全阶探索的文献风险不被当作本文的新前提或反例。一般小正参数的质量指数矩、正时间观测的实际联合 Gram 质量及原完整场论目标均保持其原未解决状态。

## 7. 作者实际读取、来源身份与审查请求

root 在形成本应用前已经全文读 QTM 主稿 446 LF、作者冻结 166 LF，完成并全文读本人的指定非作者审票 240 LF，再全文读实际作者接收 84 LF。四件精确身份依次为：

| 对象 | Git blob | SHA256 |
|---|---|---|
| QTM 主稿 | d2c2d13b9574f837e7350e869320bfdd1e511b44 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c |
| QTM 作者冻结 | 7c097fdb17801b8f475dbbe68586c9654bc9f690 | 45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de |
| QTM 完整指定审票 | d250e1d21f5105cfa13088205fc750c2783a40de | 0fbc12e303b1ac567ef94f9cf36a4e5c40fa6360bcaabd99c4b47dde4e253db3 |
| QTM 实际作者接收 | 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71 | 8c2e3f4750837e65a84919e0e502462bf4071e2f50bf70eac4fe88acadedeee3 |

对下列直接 operative 外部 unit 主稿，本轮实际读取为 FE 全文 215 LF、ID 全文 260 LF、CT 第 1–145／243 LF（包括 CT1–CT9 及完整 escape 证明；后续平面部分未读）。均按数学 checkpoint 19160e9dede421565ba20ad4490b228bbfda5ea0 的原路径取得或从本会话 exact 原件缓存取得，并重新计算 Git blob：

| 来源 | 固定 Git blob | 采用范围 |
|---|---|---|
| [FE][FE] | ad7106aa37f4f4c93936551281544bfd02c55d45 | 固定偶源、完整两色整数分量记录、finite-source TV；源路径常数不转作 uniform scale 常数 |
| [ID][ID] | 51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3 | ID10 可和端点原 normalizer 与完整记录 TV、ID13 第一式；未借其 deletion generator 支付新高矩 |
| [CT][CT] | 2b6493be12992cd915ec327625fee959b443fab1 | CT4 Gaussian 势上界和 CT9 全实原两端点完整分量 escape；保留 CT6 的有限未归一化质量历史 |

root 没有在本轮另读 FE／ID／CT 自己的完整审票／接收或递归阅读其所有论文祖先；其必要主文证明与明确前提按上述范围直接阅读。前述 QTM 有一张实际完整新审票，不替这些旧来源增票。使用的是这些准确陈述和可重建的主文，不以 PASS 标签取代来源。

NSR 当前主稿 499 LF（blob 9c8cc1e49bb6b2d27d25e730c8225e567921865b）、完整审票 420 LF（613a684cac8687883b5c3f3e448aa4c054345a80）、scope 100 LF（ac070ae69b7efc55fb8e892d0681343621e1b0fc）、source JSON 175 LF（ff6f4be1dfca8c92eededa037c66bc99e27aac1f）均已本轮全文读取，来源为固定 93a401730c0d8262bf7eeeee05d8dd5cc145657a。其数学 freeze 的旧 blob 404 限制保留在 intake，不冒称 root 做过该旧件逆向字节验证。NSR 的 FE／ID／NP／ND 祖先阅读不自动变成 root 的阅读。

另全文读了 occupied-energy-and-native-prediction-interface.md 的 240 LF（blob bf4bbfe71cf89deeeff27189ce5060a77aa0820f），据其真实源边界保留 WB／OE／NP 先行结果，不声称全文新读其中四件原始证明。overlap_subdivision_review 的 peer-native-short-range-candidate-93a401.md 245 LF 也已全文读；其 NE5 约化与 NE7 未证候选不是本文 CTP5／CTP6 的证明前提，尚无针对该稿的新独审票。本文不宣称全仓库或全球首次性。

指定审查应逐式重建 CTP1–27，特别核对：无限 \(\lambda_R\) 在有限盒不变；有限谱约束；原根分母和两端点混合；TV 对同一个有界质量函数的固定 \(R\) 过限；大尺度一致性不是外盒阈值一致性；CTP22 仅属原两端点法；Hölder 指数；对子分量及 narrow/vague 二阶极限的准确范围。若本应用由 QTM 作者审查，须明确其为有限前提的作者、本文新应用形成的非贡献者，属于非盲依赖作者审查，不能描述成与整条证明链完全无关联的独立确认。

本文仅新写 scratch；没有编辑任何冻结数学件、其他 unit、共享规则或远端 ref。没有运行数学枚举、数值扫描、CAS、模拟或旧 checker；行政 Python 仅经 uv 作 UTF-8／LF／CR／哈希检查。AGENTS.md 已读不变 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a；AGENTS2.md 未读。实际 freeze 与后继回读另记，pending 历史不倒填。

[FE]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
