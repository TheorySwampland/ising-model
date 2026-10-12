# NOM-author-v1：原 native 全阶局部矩与核均值的完整非作者审查

2026-10-12 UTC；Ising 3.3.9。唯一完整审者：/root/repeated_sector_bounds。新候选唯一数学作者：/root/overlap_subdivision_review。正式指定者：/root（Lacia）。

**结论：PASS，覆盖 NOM1–25、全部未编号证明、整个作者 freeze、来源与角色范围。必须数学修订 0，未决阻断 0，候选修补 0。** 本文是一张完整非作者、非盲审票，逐条判定不拆成 25 张票；不新增任何祖先票，不预签实际作者接收或 parent 采用。

新上界确实作用于原临界 native 记录的同一事件、同一核和同一个随机逆平方：
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
\le C\min\left\{
\frac{R^3\mathcal B_R^2(1+\log\mathcal B_R)^2}{\lambda_R^2},
\frac{R^3\mathcal B_R^{1/2}(1+\log\mathcal B_R)}{\lambda_R^{3/2}}
\right\}.
\]
它是带明确尺度费用的均值支付，不是原 NE7 的一致常数。近窗的一致费用、原正第四振幅及完整非 Gaussian 共形极限仍 OPEN。

## 1. 精确对象、实际全文与真实角色

以下两件均位于 /workspace/scratch/8adc72944d9b/，NUL 为 0，均有终末 LF。

| 冻结对象 | B / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| native-optimized-local-moment-kernel-average.md | 22,896 / 390 / 0 | f87908057b66d55e66cde12dc6f6e350ef697ed907c64b0ee3141520adbe276b | fe114cffc76425a5d4bdb79090b584ea2e20247b |
| native-optimized-local-moment-kernel-average-author-freeze.json | 38,441 / 711 / 0 | 63998da0538afd3b9af0e086f3080056c5a672faba5f8bd2a1cc892c9944518f | e7075480a267ae5799a169de15907048799db546 |

我在正式指定后首次核对上述两件，初核时刻为 21:18:34.550559 UTC；随后本人实际完整读主稿 1–205、206–390 和 freeze 1–245、246–490、491–711，各段完整返回。形成本票时，又完整回读主稿 1–205、206–390。完整阅读包括所有公式、未编号推理、来源表、形成顺序、保护集合、限序和 OPEN 字段。冻结表的身份核验不被当作来源正文阅读。

Root 的正式指定发生在作者最终冻结及 21:16:55.534839 UTC handoff 之后。我此前没有打开 NOM 形成中稿，没有提供 NOM 的新公式、选阶数、证明步骤或修补。本次是冻结后首次进入该证明的完整审查。

作者 freeze 如实保存了另一项时间事实：root 曾在等待期间提出 source_split_review 作为可能的未来审者，随即在 NOM freeze 前明确撤回；没有发生对该人的正式指定或形成稿传送。这不等于“从未提过任何名字”。本票采用这个完整时序，不改冻结稿中的历史，也不追授那次提议为一张审票。

我与作者及 parent 有既往合作。我是 RNI、VMA、ZMC、GCL 等旧候选的数学作者；本 NOM 作者曾为其中 GCL 及本人的其他工作做完整非作者审查。本人也曾审查 root 的 C4D 应用和 source_split_review 的 CGE。正在另由 NOM 作者审查的 RSM 是我的新候选，与 NOM 分别冻结、分别计票。上述交叉角色不构成 NOM 形成贡献，但使本票不能称为对全部历史均无关系的盲审。

本票没有打开 RSM 的形成中审票或向其提供审查形成建议；RSM 的两件最终对象只作不变性保护，不是 NOM 前提。Parent 对 OM、AM59、NLA/NBS/NKA 的阅读或采用也没有自动成为我的阅读。本文 §10 单列本人此次实际读深。

## 2. NOM1–5：原实验、原事件和准确结论

固定的是题定三维最近邻、零场、临界无限自由态及每条边的原 \(\beta_c\)。对每个充分大实 \(R\)，完整 Gaussian \(w_R\) 的幅度、尾部和原 \(F_R,\lambda_R,V_R,\mathcal B_R\) 均不改变。固定 \(R\) 时，\(w_R\in\ell^1\)，\(0\le G_c\le1\)，且 \(G_c(0)=w_R(0)=1\)，所以所用源量有限、归一化严格正、\(\mathcal B_R\ge1\)。

原物理 marks 是有序的，概率为 \(w_R(a)w_R(b)G_c(a-b)/V_R\)。其后只有原 sourced current；最终记录是根的完整 odd-edge 分量 \(S\) 及其内部奇边 \(\xi\)。辅助真空只会在有限局部分子的比较中出现。物理 marks 重复时，奇源抵消但根保留；非空 even odd-edge 图仍可能出现。仅空奇边记录对应带根单点，故 \(N=|S|\ge1\)。

NSR28 已支付的固定原事件恰为
\[
\mathcal A_R=\{S\subset Q_{M_0R},\ \sum_{x\in S}w_R(x)>b_0\lambda_R/\mathcal B_R\},
\qquad Q_R(\mathcal A_R)\ge\eta_0 .
\]
本人新读 NSR 的实际条件量推导与 §6，核对这里没有以 native 的均值下界代替其正概率事件。该事件的 constants 原样继承。在这个同一事件上，只有 \(w_R\le1\) 被用来推出 \(N>n_R=b_0\lambda_R/\mathcal B_R\)。

原 \(P_r,\mathcal K_R\) 都计有序点对。严格格点距离给 \(P_1=N\)，原核的 onsite 恰为 \(N\)，而 \(\mathcal K_R\le N^2\)。所以 \(0<D_R\le R^3/\lambda_R\) 在每个固定尺度成立。不能把 \(P_r/N^2\) 当作物理 marks 的条件律，也不能以一个重新抽样的 counting pair 代换它。

NOM3 的 \(a_{p,R}\)、\(\mathfrak a_R\) 只依赖原确定性二点数据和有限整数阶数。取 infimum 不改变实验，也不依赖某个实际样本。下文证明中的常数确实对 \(p\) 一致，所以该 infimum 合法，无需证明其被某个整数达到。

NOM4–5 是带原事件指标的均值上界。条件均值的版本只能除以真实 \(Q_R(\mathcal A_R)\ge\eta_0\)，保留相应常数；本票不把它扩大为去掉事件的同费用界。以下证明也不假设真实 \(\mathcal B_R\) 发散、固定临界幂或正第四振幅。

## 3. NOM6：旧 OM 的完整齐次输入已经具备所需范围

本人完整读 OM 主稿 732 LF、OA 前提采用附注 146 LF、OM 最终完整审票 377 LF 和实际作者接收 156 LF，并完整读 AM59 主稿 341 LF。所采用的是 OM2/17 的实际 source-homogeneous 不等式
\[
E_{Q_k}\left(\sum_{i\in C}q_i\right)^p
\le \frac{C_p}{F_k}[(GD_q)^pF]_k,\qquad p\ge1 .
\]
其中 \(Q_k\) 是先以 \(w_aG_{ak}/F_k\) 抽端点，再采原 sourced current 和独立 full-domain vacuum、保留完整正支持并集根分量的 law。它不依赖导数试验率 \(q\)。重复物理 marks、正偶数 counts、零试验率根和所有 \(F_k>0\) 的根均在旧合同内。

NOM 保留 \(q_iF_i\le w_i\) 及完整 observed-space 谱帽 \(\|\sqrt{D_q}G\sqrt{D_q}\|\le1\)。这是与 OM 接收所列有效范围相容的更窄应用，未借 source-active 压缩跳过需要控制的块。

### 3.1 OM 源链而非只有 \(C_p\) 的均匀上界

OM 的精确 \(\Delta_q^{p-1}\) 展开保留根和源的 \(H_{p,k}/F_k\)；旧连通网络的内部顶点有两个标签 incidence，每个被求和的内部点带一份 \(q\)。沿外部根到源的 Euler trail 选择同一偶 cumulant 的两次访问作为 anchors，再作旧选锚分裂，外部路径保持连通，复杂度 \(\sum(r_f-1)\) 严格下降。最终链就是 \((GD_q)^pF\)，不是局部源或重新归一化的链。

全部同号项允许只保留产生 \(2^{p-1}(\sum_{i\in C}q_i)^p\) 的指定配对部分；左侧标量收缩常数是 \(d_{p-1}\)，故 \(C_p=2^{1-p}d_{p-1}\)。这一过程先给完整齐次不等式，之后才可能用适配放松 \(H_{p,k}\le F_k\)。NOM 没有提前作后一松弛，因而确能消去局部试验率。

### 3.2 OA/AM59 的前提地位和非循环性

原 OM 冻结文本中的外部全阶条件状态保持历史原样；OA 单独采用 AM59 的内部有限图证明来支付其符号、删域比较和选锚接口。不能仅以原 OM 标题或一个外部论文名字宣称无条件。

我核对 AM59 的有限原 current 系数及 marked-root 平均步骤：先展开完整偶标签 partition polynomial；在已知低阶符号/单调性的阶段，除了包含指定 \(v\) 的块，其他块只用已付低阶非负性。对该标记块使用由原 cumulant 符号给出的上界，再用相同根对的较低阶 component identity 收缩。分别按根位置平均及交换两个 coupling endpoints 后，互补块系数合成一。这给当前阶 coupling monotonicity，然后才得到下一阶符号及删域非负性。

因此采用链没有把当前阶待证 monotonicity 放回自身前提。重复标签按 occurrence 计，零边耦合和 coincidence 的恒等式保持旧源范围。本人对该必要有限链的核对不是一张新的 AM59 或 OM 完整祖先审票；AM59 的两张既有票本次仅核身份，不能冒称本人重新全文审过它们。

旧常数序列、OM18 的标量级数与原 OC3 更强的三阶常数 10 保留归属。NOM 不使用 OM28 的重标签公式另作证明，也不越过该式在原完整接收中明确保留的 \(r\ge2\) 范围。

## 4. NOM7–10：合法局部测试、原根混合及 finite-to-native

### 4.1 每个有限图上先合法应用，后精确消去

有限全图的严格正 \(w\) 保证每个 \(F_i\ge w_i>0\)。对非空有限 \(D\)，存在 \(\epsilon>0\) 同时满足
\(\epsilon F_i\le w_i\)（\(i\in D\)）和 \(\epsilon\|\mathsf G_D\|\le1\)。对 \(q=\epsilon\mathbf1_D\)，全 observed covariance 的非零块正是 \(\epsilon\mathsf G_D\)；这里 \(\mathsf G_D\) 是完整图相关矩阵的主子矩阵。

两侧的齐次次数均为 \(p\)，并且逐矩阵乘法给
\[
[(GD_q)^pF]_k
=\epsilon^p g_{k,D}^{\mathsf T}\mathsf G_D^{p-1}F_D.
\]
合法应用 NOM6 后消去 \(\epsilon^p\) 即得 NOM7。根不必在 \(D\) 内，不出现 \(q_k\) 的分母。空 \(D\) 单独取零；不对空矩阵的最大行和作未定义运算。

原根概率是 \(w_kF_k/V\)。混合 NOM7 时仅取消原 \(F_k\)，再用 \(\sum_kw_kG(k,i)=F_i\)，精确得到
\[
E_{\mathcal Q}|C\cap D|^p
\le \frac{C_p}{V}F_D^{\mathsf T}\mathsf G_D^{p-1}F_D .
\]
这是 NOM8，保留了原 \(V\) 和两端的实际 \(F_D\)。不使用 uniform root、不把 \(w\) 截成局部 source，也没有改变 current 耦合。

矩阵逐项非负，\(\mathsf G_D^{p-1}\mathbf1\le L_D^{p-1}\mathbf1\)。以 \(F_D\le F_*\mathbf1\) 两侧上界，给 NOM9 的系数恰为 \(C_pF_*^2|D|L_D^{p-1}/V\)。额外乘数是一，不藏随 \(p\) 增长的常数；\(p=1\) 时矩阵零次幂也正确。

### 4.2 固定的有界局部分子足够通过

固定实 \(R\)、有限 \(D\) 和有限整数 \(p\)，再取 free 外盒 \(H\) 耗尽。每个盒使用自己的 \(G_H,F_{R,H},V_{R,H}\) 及未改幅的 \(w_R|_H\)。添加独立 vacuum 给同一构造中的 \(S_H\subseteq C_H\)，仅用于非负分子 \(|S_H\cap D|^p\) 的上界。

完整 marked native record 的实际 TV 是 NLA/NKA 已采用的旧合同。本人核到 NSR §6 的确切说明：FE/ID 的完整 marked integer record 及 summable endpoint mixture 通过后，其 native pushforward 也通过；不是两个全无限 current 的 TV。NOM 只需要这个旧合同，并没有重新证明所有 FE/ID 祖先。

对固定 \(D,p\)，局部量被 \(|D|^p\) 确定控制。因此 TV 直接给其期望收敛，无需全空间占据的高矩 UI。右侧的有限相关矩阵、固定 Gaussian 势坐标和实际方差由自由态收敛与绝对求和通过；\(V_R>0\) 使分母合法。

旧 CT4/NSR20 的 \(F_R\le\lambda_R\)、\(V_R\ge cR^3\lambda_R\) 给 NOM10。本人另外核读 CT 的直接 Gaussian 证明：正谱测度乘以 Gaussian 非负 Fourier series 给 \(F_R\) 在零处最大；平方完成后的平移 Gaussian 格点和有统一 \(R^3\) 下界。由此 \(C_0\) 确实独立于 \(p,D,R\)。

最终 \(Q_R\) 没有额外 vacuum，原 \(N^{-2}\) 从未换成 \(|C_H|^{-2}\)。对固定 \(u>0\) 的辅助论证只能使用其自己的 \(G_u,F_{R,u},V_{R,u}\)。NOM 的新原均值上界直接在临界 law 中证明，没有借辅助法更换原核。

## 5. NOM11–14：几何系数对全阶一致

令 \(m=\lceil r\rceil\)，\(1\le r\le2R\)。边长 \(m\) 的 base cubes 分割格点，边长 \(3m\) 的扩大盒对任一点重叠至多 27 次。扩大盒内位移小于 \(3m\le6r\)，所以局部行和至多 \(\chi_{6r}\)。

只选择与固定 core \(Q_{M_0R}\) 相交的 base cubes。其个数乘每个扩大盒体积至多 \(C_{M_0}R^3\)，包括 \(m\) 接近 \(R\) 的情形，因为 \(m\le2R+1\le3R\)。逐盒应用 NOM10 并求有限和，得到
\[
E X_{p,r}\le C_1C_p\lambda_R\chi_{6r}^{p-1},
\]
且 \(C_1\) 不依赖 \(p\)。没有出现临界全空间 \(\sum_xF_R(x)^2\) 的有限性前提。

在原事件上，每个有序近点对的第一个点位于所选某个 base cube，第二个点在对应扩大盒内。所以 \(P_r\le\sum_ja_j^2\)，\(a_j=|S\cap\widetilde B_j|\)。对 \(p>2\)，Hölder 的两个指数为 \((p-1)/(p-2)\) 和 \(p-1\)，精确给
\[
\sum_ja_j^2
\le(\sum_ja_j)^{(p-2)/(p-1)}
    (\sum_ja_j^p)^{1/(p-1)}
\le(27N)^{(p-2)/(p-1)}X_{p,r}^{1/(p-1)}.
\]
当 \(p=2\) 时直接使用 \(\sum a_j^2=X_{2,r}\)，没有 \(0^0\) 问题。

必须先除同一实现的 \(N^2\)：指数变成 \(N^{-p/(p-1)}\)。然后在 \(\mathcal A_R\) 用 \(N>n_R\)，对原 law 的 \(X_{p,r}\) 用 Jensen，才得到 NOM13。事件可以从这个非负上界中删除，但没有对被条件化 current 再应用 OM。

最后 \(27^{(p-2)/(p-1)}\le27\)、\(C_1^{1/(p-1)}\le\max(1,C_1)\)，给同一个 \(p\)-independent 常数。与逐样本 \(P_r/N^2\le1\) 合并是 NOM14；取确定性 infimum 证明 NOM4 的点对部分。所有空间与质量因子保持同一样本，不需要任何独立性。

## 6. NOM15–18：显式有限选阶与所有实尺度

OM18 的实际正项标量级数在 \(0\le\eta<\pi/\sqrt2\) 内成立。它是旧 \(C_p\) 的系数恒等式，不是以实际 current 质量分布的某个上界反推系数，也不是观察时间级数。

在 \(\eta=1\) 处，有限正数 \(K_{\rm sc}\) 给 \(C_p\le K_{\rm sc}(2p)!\)。对整数 \(p\ge2\)，
\[
(2p)^{2p/(p-1)}
=4p^2(2p)^{2/(p-1)}\le64p^2,
\]
因为 \(p\le2^{p-1}\) 及 \(2^{2/(p-1)}\le4\)。因此 NOM16 中的 \(64\max(1,K_{\rm sc})p^2\) 足够，未用数值计算或渐近 Stirling 近似。

置 \(y=\log^+(\lambda_R/n_R)\)，\(p_R=2+\lceil y\rceil\)。这是每个固定实 \(R\) 上的有限整数，且 \(p_R\le y+3\)。若 \(\lambda_R/n_R\ge1\)，则
\((\lambda_R/n_R)^{1/(p_R-1)}=\exp[y/(1+\lceil y\rceil)]\le e\)；
若比值小于一，该因子不超过一。代入 \(a_{p,R}=C_p^{1/(p-1)}n_R^{-1}(\lambda_R/n_R)^{1/(p-1)}\) 即得 NOM18。

最后仅用 \(\lambda_R/n_R=\mathcal B_R/b_0\)、\(\mathcal B_R\ge1\) 和固定 \(b_0>0\)，把 \([1+\log^+(\mathcal B_R/b_0)]^2\) 控制为固定倍数的 \((1+\log\mathcal B_R)^2\)。常数可以依赖原事件的 \(b_0\)，不能依赖 \(R\)。

这里的量词次序很关键：先对任意固定 \(R,D,p\) 完成 free-box 通过；在所得原 \(Q_R\) 上有对每个有限 \(p\) 的不等式；随后才选 \(p_R\) 或取 infimum。不涉及 \(p\to\infty\) 与外盒极限交换，也不要求 \(\epsilon\) 有跨图正下界或 TV 阈值对 \(p,D,R\) 一致。Ceiling 仅处理阶数，没有把 \(R\) 限制成整数或选定子序列。

## 7. NOM19–23：完整核求和、onsite 与改善的准确含义

### 7.1 既有 MMS 平方和和新全阶输入

本人完整读 NBS 主稿、最终票和实际接收，并重建其确定性求和。正确 primary 定位为 ADC v4 §5.1、Proposition 5.1、(5.4)；原 NBS 旧段号的澄清已正式接收。NOM 使用的正确定位不需要再修补候选。

在三维，MMS 给 \(|y|_\infty\ge3|x|_\infty\Rightarrow G_c(x)\ge G_c(y)\)。对整数 \(d_z\ge1\) 在 \(Q_{\lfloor d_z/3\rfloor}\) 平均，其点数至少 \(d_z^3/27\)，包括 \(d_z=1,2\)。于是 shell 内 \(G_c(z)\le27\,2^{-3j}\chi_{2^{j+1}}\)。

NBS 的有限 annuli Cauchy–Schwarz 以体积平方根 125 得卷积系数 \(2^{-3(j-k)/2}\)；两次有限几何和给 \(25^3(1-2^{-3/2})^{-2}\)。在最大半径 \(12\cdot2^{J_R}<12R\) 内，原 Gaussian 权至少 \(e^{-108}\)，故平方和被固定倍数 \(\mathcal B_R\) 控制。该论证不假设全空间 \(G_c\in\ell^2\)，没有乘以尺度数量。

所有非零 ordered 位移 \(<R\) 都落在一个半开 dyadic shell；NOM19 另保留准确 onsite \(N\)。所调用半径 \(2^{j+1}<2R\) 均在 NOM14 的范围内。先除同样本 \(N^2\)，应用 NOM14，再以 \(\chi_{2^{j+1}}\chi_{12\cdot2^j}\le\chi_{12\cdot2^j}^2\) 求有限和，得到
\[
E[\mathbf1_{\mathcal A_R}\mathcal K_R/N^2]
\le n_R^{-1}+Ca_{p,R}\mathcal B_R .
\]
这就是 NOM20，取 infimum 后 onsite 仍显式为 \(n_R^{-1}\)。

### 7.2 第二条 IR 上界没有越过半径区间

旧 IR 包络与 \(\chi_{6r}\le Cr^2\)，配合 NOM14 的 cap，先应用于上面的有限 kernel shells，然后才把得到的非负数值上界延长为无限几何级数。NOM21 并不要求对 \(r>2R\) 再调用未证明的点对式。

onsite 用 \(P_1=N\) 及固定 \(\chi_6\) 给 \(\min(1,Ca_{p,R})\)。非零 shells 给
\(\sum_{j\ge0}2^{-j}\min(1,Ca_{p,R}2^{2j})\)。
若 \(a_{p,R}\ge1\)，整个和有固定上界；若 \(a_{p,R}<1\)，在 \(2^j\le a_{p,R}^{-1/2}\) 两侧分开，各为 \(O(\sqrt{a_{p,R}})\)。内部固定 \(C\) 只改变总常数。这证明 NOM21，常数仍对 \(p\) 一致。

分别取两个上界的 infimum，利用平方根在非负数上的连续单调性，再乘回 \(R^3/\lambda_R\)，就得到 NOM4。代 NOM18 后，onsite 成本
\[
R^3/(\lambda_Rn_R)=b_0^{-1}R^3\mathcal B_R/\lambda_R^2
\]
由 \(\mathcal B_R,L_R\ge1\) 吸收到 \(\mathcal F_R^{\log}\)。第二支正好为 \(\mathcal U_R^{\log}\)，故 NOM5 完整通过。

### 7.3 旧费用合并、条件严格改善与近对密度

NOM22 的两个比值分别为 \(L_R^2/\mathcal B_R^{1/3}\) 与 \(L_R/\mathcal B_R^{1/6}\)。两条旧界与两条新界都作用于同一个原事件期望，选择确定性最小值合法，只需取四个固定常数的最大值。

若另有 \(\mathcal B_R\to\infty\)，两个比值均趋零。设它们的最大值为 \(\varepsilon_R\)，则每条新费用至多对应旧费用的 \(\varepsilon_R\) 倍，故新两者最小值也至多旧两者最小值的 \(\varepsilon_R\) 倍。这只核准所声称的条件比较；NOM 没有证明真实三维 bubble 发散，更没有把费用变化推成实际期望的下界。

NOM23 由 NOM18 与 \(\chi_{6r}\le Cr^2\) 直接得出。旧 \(\lambda_R\ge cR\)、\(\lambda_R\le CR^2\)、\(\mathcal B_R\le C\sqrt{\lambda_R}\)、\(\mathcal B_R\ge1\) 给
\[
c\,\lambda_R^{1/4}/(1+\log\lambda_R)
\le s_R^\log\le CR,\qquad s_R^\log\longrightarrow\infty .
\]
本人核到 NKA13 的自由态 shell 判据、Gaussian completion 和 IR 分区证明，不从一个数值临界指数代入这些界。固定 \(r_R=o(s_R^\log)\)、\(r_R\ge1\) 最终有 \(r_R\le2R\)，所以原事件的该计数密度期望趋零。它不等于原物理 marks 的条件分离定理。

## 8. NOM24–25：同一原随机逆平方的完整 RN 与近窗

本人完整读 NKA-v2 主稿、最终审票和实际接受。固定 \(R,u>0\) 时，\(\beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)\) 是全局降耦合的实际亚临界参数，非 Gaussian observation time。辅助 marks 有自己的 \(G_u,V_{R,u}\)。

有限盒按奇偶求和后，完整 native 记录概率为
\[
w_aw_b(\tanh\beta)^M\,d_{\beta,H}(S)/V_{\beta,H}.
\]
未列且触及 \(S\) 的边都为偶，外部 odd 图是 induced complement 的 even 图。共同 cosh 因子已在 integer-current marginal 中准确取消，没有丢 crossing 因子。固定有限 \(S\) 时，
\[
d_\beta(S)=(\cosh\beta)^{|\mathcal I(S)|}
E_{\mu_\beta^{\rm free}}e^{-\beta\sum_{e\in\mathcal I(S)}\sigma_e}
\]
是原自由态的有界局部可观测量，且 \((1+\tanh\beta)^{-|\mathcal I(S)|}\le d_\beta(S)\le1\)；不是无限 partition quotient。

临界 complete-record TV 是上文准确保留的旧输入。辅助法固定 \(R,u>0\) 时用亚临界 \(\chi_u<\infty\) 得 \(F_{R,u}\in\ell^2\)；有限盒添加 vacuum 的 singleton 上界及 \(V_{R,u,H}\ge1\) 给组件逃出有限 \(D\) 的概率不超过 \(\sum_{x\notin D}F_{R,u}(x)^2\)。有限 \(D\) 内 complete records 有限，因此逐记录概率通过和紧性给真实辅助 TV。不能把这个 \(\ell^2\) 性质回填到临界 \(F_R\)。

两种原 native 法具有共同正的 compatible finite-record 支撑，所以 RN 方向准确为
\[
\frac{dQ_R}{dQ_{R,u}}=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S).
\]
这里只对完整有限记录换法，未声明两个全无限 current/spin 法相互绝对连续。有限 \(u>0\) 是实际密度的范围；零耦合的 \(u=\infty\) 端点不用于这一步。

对同一实现 \(N\ge1\)，\(9\int_0^\infty ue^{-3uN}du=N^{-2}\)。乘上原 \(\mathbf1_{\mathcal A_R}\mathcal K_R\) 并应用上述密度，准确给 NOM24 的 \(9R^3/(\lambda_RV_R)\)、\(uV_{R,u}\)、\(e^{-u(3N-M)}\kappa_u\)。把核单独换为 \(N\) 就恢复原 onsite。

临界事件、核、\(\lambda_R,n_R\) 都保留在辅助期望内。记录集可数，概率关于 \(u\) 为有限盒可测概率的逐点极限；Tonelli 只用非负性。固定 \(R\) 时左侧不超过 \(R^3/\lambda_R\)，所以整个积分有限。限序仍为固定 \(R,u\) 的实际 free exhaustion，随后可数记录上的积分，最后变化全部实 \(R\)。

旧窗口 \(u_R^{(a)}=(a+4)\log R/(3n_R)\to0\) 不变。窗外旧精确式是
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R(1+3u_R^{(a)}N)e^{-3u_R^{(a)}N}]
\le C_aR^{-a}.
\]
其证明保留随机 \(N\)，用 \(N>n_R\) 和 \(D_R\le R^3/\lambda_R\)。NOM25 的近窗是同一非负积分的一段，故不超过已独立支付的 NOM22 总均值。这是新实际均值界的合法应用，不是把旧恒等式本身重记为新估计。没有额外支付 \(\kappa_u\) 的联合增益或近窗一致常数。

## 9. 每条命题与全部未编号范围的判定

下表每行都属于这一张完整票。

| 条号 | 核定 |
|---|---|
| NOM1 | PASS：原临界自由态、完整 Gaussian、全部大实尺度和有限正归一化。 |
| NOM2 | PASS：原有序物理 marks、完整 odd record、原固定事件、同样本 \(N\)、onsite 与 ordered 核。 |
| NOM3 | PASS：旧 \(C_p\) 及确定性 \(a_{p,R},\mathfrak a_R,L_R\)，不引入新实验。 |
| NOM4 | PASS：两条原事件上界；所有常数对阶数一致后再取 infimum。 |
| NOM5 | PASS：显式有限选阶给两套对数费用，onsite 成本完整吸收。 |
| NOM6 | PASS 作为已闭合 OM/OA 的准确齐次输入；完整 source 链未丢。 |
| NOM7 | PASS：合法小局部率先应用后精确消去；根可在 \(D\) 外，空 \(D\) 单列。 |
| NOM8 | PASS：实际 \(w_kF_k/V\) 根混合，原双端 \(F_D\) 和 \(V\) 保留。 |
| NOM9 | PASS：完整相关的局部行和，额外系数不随阶数增长。 |
| NOM10 | PASS：固定 \(R,D,p\) 的有界局部分子经原 native TV 通过；最终 law 不加 vacuum。 |
| NOM11 | PASS：全实半径的有限覆盖、重叠 27 与 \(p\)-uniform 块总费用。 |
| NOM12 | PASS：同一样本的 Hölder；\(p=2\) 端点直接处理。 |
| NOM13 | PASS：原 \(N^{-2}\) 的精确指数、原事件的 \(N>n_R\)、无独立性 Jensen。 |
| NOM14 | PASS：原 law 点对界及 cap；统一常数允许确定性 infimum。 |
| NOM15 | PASS 作为旧 OM18 的正系数标量恒等式，非观察时间级数。 |
| NOM16 | PASS：正系数与解析阶乘界给显式 \(64\max(1,K_{\rm sc})p^2\)。 |
| NOM17 | PASS：每个实尺度的有限整数 \(p_R\)，包括比值不超过一的端点。 |
| NOM18 | PASS：原 \(\mathcal B_R/b_0\) 控制选阶，限序无交换。 |
| NOM19 | PASS 作为已付 NBS 的 MMS/有限平方和，采用正确 primary locator。 |
| NOM20 | PASS：同一核、同一 \(N^{-2}\)、正确有限 shells，onsite 保留。 |
| NOM21 | PASS：先在合法有限半径应用，再延长数值上界；两侧几何和与 onsite 正确。 |
| NOM22 | PASS：四个有效费用同事件合并；严格改善仅在明确附加 bubble 条件下。 |
| NOM23 | PASS：原计数密度的增大分离尺度；不当作物理 marks 的条件分布。 |
| NOM24 | PASS：旧原完整 RN、准确源归一化、随机逆平方和实际无限限序。 |
| NOM25 | PASS：原近窗的明确费用上界；窗外旧结论及额外联合增益的未付范围不变。 |

所有未编号证明和 freeze 字段也纳入审查，尤其包括严格正有限源、零试验率根、重复标记、空集合、正偶数 counts、\(p=1,2\)、实 \(r,R\) 的 ceiling、infimum 不必达到、有限盒边界、Gaussian 尾、条件概率因子、dyadic 临界半径、可测性与非负积分、source-active 与完整谱帽的区别、来源时间顺序和所有 OPEN 量词。

## 10. 本人实际来源读深与先行归属

下表是此次 NOM 审查中本人实际阅读，不复制候选作者或 parent 的账。OM/OA/AM 文件位于 occupation-om-source-bf341866/bf341866/3.3.5/；其他路径按本目录及 guard 绑定。

| 来源及精确 Git blob | 本人此次实际阅读 | 使用与边界 |
|---|---|---|
| NOM main fe114cffc76425a5d4bdb79090b584ea2e20247b / freeze e7075480a267ae5799a169de15907048799db546 | 全 390 / 711 LF，范围见 §1；main 后又完整读一次。 | 全部新证明和完整形成/source/freeze 范围。 |
| OM main 453bb1a9849a4697717470f5b80b214584a3deb8 | 全 732 LF：1–245、246–490、491–732。 | 原 \(Q_k\)、全齐次源链、网络拆分、常数及 OM18；不将祖先另计新票。 |
| OM full review f5421a282fc618dfeedcb1967af6c61d3d0ad188 / actual acceptance f1378b74cc9ac5a3f8aeada80063a906e81f48eb | 全 377 LF（1–210、211–377）/ 全 156 LF。 | 核已有完整闭环、谱范围、旧条件历史及 OM28 端点。 |
| OA 8d0cb20cb517c0cd73184615addf13ec83e37b85 | 全 146 LF。 | AM59 内部证明实际支付 OM 前提的独立采用附注。 |
| AM59 main 46c8717eda97e0b68b39a30870c454fee9cbeb36 | 全 341 LF：1–185、186–341。 | marked-root 平均和非循环有限归纳；其两票、source、intake 本次仅 metadata，不冒称新全文。 |
| NLA main 018c5a34bb1233ad2653db6148e46eaf0c5826d5 | 全 386 LF：1–205、206–386。 | 先行第四阶局部化、原 law 通过、分块与旧 \(\mathcal U_R\)。 |
| NLA full review 0474356ada5c027e83ae592e3098c876b4c004b8 / acceptance 478e8793a74145f48da36344a0b43def28493522 | 全 188 / 106 LF。 | 既有一票和真实作者接收，未新全审 QFM 祖先。 |
| NBS main 1c8daa0310d0975e3e34ff39c5711f098faf5790 | 全 322 LF：1–185、186–322。 | MMS、有限平方和、旧 \(\mathcal F_R\) 及原 RN 应用。 |
| NBS full review 0b83745d1f8a17c2077e7fb5a59b2d05c043e5b8 / acceptance dd7394c55fb9597a618a4aee60cbc8dbe4171cc0 | 全 402 LF（最终完整补读 1–205、206–402）/ 全 124 LF。 | 首次混合输出曾截断，未计其未显示部分；上述补读均完整。正确 MMS §5.1 定位与原闭环。 |
| NKA-v2 main bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 全 340 LF：1–180、181–340。 | 完整原记录、全局辅助法、RN、实际积分、原 scale bounds 与窗外支付。 |
| NKA-v2 full review c5be069b06de9dbef49f4dc2e69d3a0d2856c432 / acceptance 693c19c593ecdb55f45d78967f9973ccb67676d1 | 全 272 LF（1–155、156–272）/ 全 93 LF。 | 原临界输入与辅助紧性的区别、限序、已付与未付范围。 |
| NSR canonical 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 新读 1–130、270–405、400–499，共这些实际范围，非全文。 | 三种组件区别、原 singleton/两点合同、NSR28 同一事件及 §6 complete-record TV。未新全文审 FE/ID/NP/ND。 |
| CT published 2b6493be12992cd915ec327625fee959b443fab1 | 新读 1–150 / 243 LF。 | 原 law 定义、CT2/4 及 Gaussian 直接证明、有限未归一 containment 与全实应用；未读后段 Hilbert 应用。 |
| NSM aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 新读 1–115、275–325 / 398 LF。 | 原 normalized 核、IR/全实 Gaussian 上界、旧费用不能当均值下界。 |
| NMT 5ad7e458f64370f09736db1a2f332cbbea56b368 | 新读 110–185 / 596 LF。 | 原 Gaussian 比较、自由态临界有限-size shell 判据、亚临界 finite susceptibility 的已采用接口。其 NO 主体不作新前提。 |

官方 primary 的本次实际读取来自 https://arxiv.org/html/1912.07973v4 ：完整看到 641–680 的 §5.1 / Proposition 5.1 / (5.4)，并单独完整显示 260–286 的模型条件，其中 (2.2) 对 bounded Ising spins 直接成立；另直接核到 809–871 范围中的 Theorem 5.6 / (5.24)、\(d>2,\beta\le\beta_c\) 范围及其证明开头。后者不是整篇 IR 证明或整篇论文审查。检索附带的四维主定理片段未被采用，也未把原工具返回当作已验证全文 HTML/PDF 字节。

OM 的齐次全阶矩、OA/AM59 的有限前提支付、NLA 的四阶局部测试与 native 通过、NBS 的有限 square-sum、NKA 的完整 RN/窗外结果、CT/NSR/NSM/NMT 的原输入均保持原作者和旧审票归属。本 NOM 的新增组合止于全阶局部分子、阶数一致插值与确定的有限选阶。没有本次新远端全库搜索，不作全库或全球首创断言。

其余 OM/OA source/freezes、AM59 reviews/intake/source、NLA/NBS/NKA freeze/delivery、NCP 比较主稿以及 protection manifests 在本票只作身份或候选范围核对；没有把未新读的正文称为全文。PG/GCL 的原 Gram-law theorem 不是 NOM 前提，不能移入 native。外部 CJN、Shlosman、原始 MMS 论文及 FE/ID 的完整祖先本次没有新全文读取。

## 11. 完整 freeze、保护核验和交付门槛

我已完整读 711 LF freeze 的全部字段。作者创建时的 0 票、未采用及待后继审查状态保留为当时历史，不用本票倒改。本文也不把作者或 root 已读某源的记录转换成本人阅读。

21:27:21.327003 UTC，本人按 author freeze 中明确允许的有限 metadata 字段重建保护集合：30 个 direct-source descriptors、三个既有 preservation manifests 的指定字段及其自身、额外 GCL 旧闭环对象、候选和 freeze。该集合有 154 个不同路径；再另保护 RSM 两件，共 331 个描述符、156 个不同路径，重复身份冲突 0、五身份 mismatch 0。

新行政 guard 是 /workspace/scratch/8adc72944d9b/native-optimized-local-moment-kernel-average-review-input-guard.json：
74,573 B / 2,218 LF / 0 CR，SHA256 e99440b13a1161a03319d8fe75aaf5abe17a1e5b06973767bca24ef5c21200ea，Git blob 4fcd0392391ede7f5964e4a28751192b581d7db4。
它完整行政解析并逐字节核验每条绑定，不是对 156 个对象正文的语义阅读，也不声称本人逐行全文阅读了这个纯 metadata 表。

既有 batch33-source-archive-mapping-draft.json 虽有旧文件名 draft，本次只按 NOM freeze 已明确绑定的冻结行政字段使用。未探索其他 forming draft 或任意递归路径。所有旧正文和 manifest 保持原字节；不改 repo、remote、peer、stage、共享规则或任何 frozen 件。AGENTS2 正文未读，未运行数学程序、CAS、数值扫描、枚举或模拟；uv Python 仅用于 UTF-8、JSON、行数、时间与 byte/hash 行政核验。

本票写成后须本人完整自读最终全部字节，随后重核所有绑定对象，再写并全文读取独立 review-delivery.json。实际完成的范围、时刻与最终五身份由该后继记录和正式消息给出，不在此处预签尚未发生的动作。作者必须在最终交付后亲自完整读取本票，再单独形成实际接收。

## 12. 最终范围

**PASS：一张完整非作者、非盲票；0 必须数学修订，0 blocker，0 候选修补。** NOM 支付了同一原 native 事件的全阶局部矩、保留随机逆平方的点对和核均值上界，以及精确原 near-window 的相同显式费用。完整谱帽、全 Gaussian、全部大实尺度、physical marks 和 onsite 均保留。

原 NE7 一致均值、近窗一致常数、额外 \(\kappa_u\) 联合增益、正 normalized 第四振幅仍未证明。这个 native 实验也不是共同 Gaussian 实际观察输出下的 \(L(t)\) 或 moving tensor；本票不从这些新界推出其支付。完整原题仍要求固定纯幂、全部实 mesh、所有实 Schwartz 混合矩、唯一非 Gaussian tempered field、OS/cluster、光滑分离核及完整有限像 Möbius/SCT。当前 Gaussian 路线不改变这些量词。
