# P22：源响应损失、临界停止尾项与原始正下界

Ising 3.3.1，2026-10-08 UTC。本批沿用原目录，仅修改本 unit。各 unit 按假设、证明与来源判断，不因序号或最新提交获得更高地位。本文是研究复盘；数学正文的完整非作者审阅另行记录。

## 1. 原题和已经到达的位置

[原题](../input/problem.md) 仍要求自由、零场、最近邻单位耦合的三维临界 Ising 模型，在一个固定常数和一个固定幂指数的归一化下，沿全部实网格尺度趋零而不选子列，得到唯一的温和分布场极限及全部实 Schwartz 混合矩；该场非高斯，满足完整标量 OS 要求，并具有互异点光滑、二点函数归一化、包含特殊共形变换的全部 Möbius 协变层级。原题 SHA-256 为 `a9ead482a2ef0c25ef98f852dd90d1cfd8eb54ab8d0c89c5160ae47b522c8139`，本批完整复读并保留其字节。

| 义务 | 已有成果的真实范围 | 本批后的缺口 |
| --- | --- | --- |
| O1 固定幂 | 必要指数限制及若干正则尺度选择。 | 固定幂、固定振幅和去掉慢变因子仍未证明；条件性的 \(\Delta<3/4\) 不是存在定理。 |
| O2 唯一完整场与全矩 | 方差归一化的非零切向极限、紧性及沿子列的 Schwartz 矩。 | 原题归一化下无子列的唯一完整极限仍未建立。 |
| O3 非高斯性 | 精确四阶缺陷、单次停止预测预算和实际概率律下的若干充分证书。 | 尺度一致的原始正四阶振幅或另一实际非高斯见证仍缺。 |
| O4 最终 OS 条件 | 已有适当归一化切向场的欧氏对称、所有平面反射正性及相应继承接口。 | 原题指定最终对象上的完整联合要求仍缺。 |
| O5 共形相关层级 | 分离点代表和条件性约化。 | 特殊共形协变及指定幂归一化下的完整层级仍缺。 |

本批推进 O3 的一个真实停止接口，不宣称任何一项义务闭合。原八个 unit 的范围地图由 [P17 调查](continuation-frontier-p17-2026-10-08.md) 及后续逐批增量承接；本轮没有把所有旧文件重新全文审计一遍。

## 2. 本轮先只读核查的增量

相对 P21 回执 `c28f45f1520154b881a02c5977641a8b776c82d5`，初始只读检查固定在 `42a93351bbfe71597aa3662f395f7f532351c130`，由真实 commit 对象取得 tree `5c542ec533c4739a7d53ad71019c7d9d6dca8876`。完整树未截断；31 个变化路径、零删除、本 unit 零变化，其中 defect 19、3.3.3 十二。现有 281 处 peer pins、179 个不同路径在此检查点无漂移。

[有界同行报告](../input/peer-audits/p22-peer-delta-review.md.txt) 与 [逐对象身份](../input/peer-audits/p22-peer-source-identity.json) 保留真实范围：31 个完整获取对象，共 1,606,068 字节；10 个全文数学对象、1 个局部导航、20 个仅身份核验对象。全文数学对象是五份主稿及其五份完整 review。全文获取不等于全文数学阅读。协调者完整阅读冻结的增量报告；主稿和各自原始祖先的具体阅读由报告逐项署明。

| 同行新增结果 | 保留的进展 | 尚未给出的原 NS 输入 |
| --- | --- | --- |
| defect 源簇探索漂移 ED | 在真实 allocation/plus-cluster 探索中给出非负漂移及与原四阶缺陷可比的有界证书。 | 大的源信息量还没有强迫 partner response；该探索法则不是 NS 法则。 |
| defect 条件信息 PCF | 完整四 spin parity 下给出严格 Fisher 信息损失；明确排除 cooling 后继续重用旧 critical conditional kernel 的方案。 | 不排除匹配或其它自适应 kernel，不下界 NS 捕获。 |
| defect rung 补偿 RC | 保留外部 rung 响应与原归一化的支付关系，改善稀疏 sector 上界。 | 未证明其余 signed contribution 或原宏观响应为正。 |
| 3.3.3 热/空位响应 LT | 普通有限图的正响应分子、有限 fan 缩放及真实退火 vacancy 响应的常数比较。 | 局部常数不能无代价地覆盖整段 NS 查询；实际热响应的宏观正下界仍缺。 |
| defect 整平面运输 WWP | 对完整物理平面建立无限总质量权下有限 cost 的耦合及统一对数运输速率。 | 原无权 entropy、absolute continuity 与原 NS 正均值仍缺。 |

WWP 对完整平面确有实质改善，不应继续只把它描述为旧固定 strip 结果。其加权 cost 控制与当前保持原参考分布的无权 entropy challenger 仍是不同命题。LT 是后续局部比较的可用工具；本批 SE/KS 证明并不靠把其 vacancy law 换成 NS law 来成立。

## 3. 真实 NS 查询中的两色损失

取原 \(G\)-加权有序源对、第一色 sourced current、第二色独立 vacuum current，同步逐边查询到两组剩余奇边界都为空。源和目标都是原非负 \(w\)，\(V=\langle M_w^2\rangle_G\)，\(\delta=-\kappa_4(M_w)/(2V^2)\)。\(H_k\) 是查询时的实际剩余图，\(S_{j,k}\) 是该色真实剩余源集。定义
\[
 R_{j,k}=\sum_{x,y}w_xw_y
 \frac{\mathcal Z_{S_{j,k}\triangle x\triangle y}(H_k)}{\mathcal Z_{S_{j,k}}(H_k)}.
\]

[SE 正文](ns-two-color-source-extinction.md) 证明：这是带非负损失的超鞅。某条查询分支的原源分区函数可以为零，而改源后的分子仍正；这部分必须保留为损失 \(\mathcal L_{j,k}\)，不能当作 \(0/0\) 消去并声称鞅。记累计损失 \(\mathcal X_j=\sum_{k<\tau}\mathcal L_{j,k}\)，停止图为 \(H_\beta\)，\(\ell_\beta=1-V_{H_\beta}(w)/V\)。在连通初图上有
\[
 \boxed{\frac{E_\mu\mathcal X_1}{V}=2-2\delta+E_\mu\ell_\beta,
 \qquad \frac{E_\mu\mathcal X_2}{V}=E_\mu\ell_\beta\le\delta.}
\]

因此小缺陷时第一色有约 \(2V\) 的平均累计响应，第二色的总损失恰是这一次完整停止查询造成的方差损失。第二色在查询中可以产生非空剩余源，不能在每步重新设为空源。重复端点也保留在原混合律中。

只有查询边是**当时剩余图的桥边**才有此损失。若桥边 \(e=uv\) 切出 \(U\ni u,W\ni v\)，令 \(r_j=|S_j\cap U|\bmod2\)，并令 \(B_{j,U}=(S_j\cap U)\triangle r_j\{u\}\)，另一侧同理，则
\[
 \mathcal L_j(e)=2t^{1-2r_j}
 F_{U;B_{j,U}}(u)F_{W;B_{j,W}}(v),\qquad t=\tanh J.
\]
这里 \(F_{U;B}\) 是保留实际偶源分区函数比值的非负 potential；它不是可以随意改成空源的普通协方差。若两色在两侧的 \(B\) 都相同，才得到 \(\mathcal L_1\le t^{-2}\mathcal L_2\)。于是两侧源描述不相同的桥边承载
\[
 \frac1V E_\mu\sum_{\text{两侧源描述不相同}}\mathcal L_1
 \ge 2-(1+t^{-2})\delta.
\]
这是带权质量下界；其权重可随尺度变大，不能读成一个事件概率、桥边数量、复杂几何或正捕获下界。

SE 还将它连到普通删边响应。若 \(\Delta_k=V_{H_k}(w)-V_{H_{k+1}}(w)\)，桥边有 \(\Delta_k=2tF_U(u)F_W(v)\le\mathcal L_{2,k}\)，且
\[
 E_\mu\sum_{\text{非桥查询}}\Delta_k
 =E_\mu\sum_{\text{桥查询}}(\mathcal L_{2,k}-\Delta_k).
\]
这把非桥查询的真实方差费用精确记在后续桥边的第二色源响应放大量中。比较方向是下界；目前没有反向估计支付第一色。

## 4. 临界停止尾项已经逐项处理

[KS 正文](killed-source-critical-passage.md) 给出无限临界图的固定尺度证明。旧 [critical-rooted](critical-rooted-exhaustion.md) 已有固定路径的带密度 parity 翻转及完整固定根簇的全变差局部化，本批明确引用而不重算其优先权。ADS 的 critical uniqueness、free/plus current 非渗流输入保持原陈述；由临界自旋态相等转到两条 free current，不能直接把 ADS 的 free-times-plus 法则称成任意 sourced law。

对固定 \(a,b,x,y\)，分别改变第一色或第二色的初始源，再按原始 charges 驱动同一查询规则；若原源完成权变零就终止改源实验。查询始终落在改源 odd union 中触及原 \(a,b\) 的有限簇的邻接边上，因此这个实验几乎处处有限。其存活质量恰是原未停止响应尾项，含精确的初始改源归一化。由此证明该尾项趋零，而不假设无界响应一致可积或 \(E\tau<\infty\)。

源平均后是可求和的四重原权重，故先固定标记和有限目标、取自由外盒极限，再在固定实 \(L\) 恢复完整 \(\ell^1\) Gaussian window，得到每个固定真实 \(L\) 的两色精确预算、桥边式和普通删除平衡。没有给出随 \(L\) 增长的一致停止尾速率。

不连通初图另有初始缺失项 \(I_G=2(V^2-\sum_CV_C^2)/V\)，第一色公式须减去 \(I_G/V\)。本题初始 free boxes 连通，所以该项为零；随机停止后的残图仍可不连通，不能删掉其分量约束。

## 5. 为什么还没有正捕获，以及下一项真正估计

SE 的整族长路径解析计算给出，同一原始源混合律下
\[
 q_\beta\le C_t/(N+1)\quad\text{逐记录成立},\qquad
 \delta_N\le C_t'/(N+1),\qquad
 E\mathcal X_1/V\longrightarrow2.
\]
同一个合法首桥记录上的两色响应比还可至少为 \(e^{-1/2}t^{-(N+1)}\)。这排除一般图上只凭大的累计源响应推导正捕获的路线；它不是三维临界反例，也没有排除利用真实三维几何的比较。

继续活跃的原始充分目标不变：
\[
 \liminf_{L\to\infty}E_{\mu_L}q_\beta>0,\qquad
 q_\beta=\frac1{V_L}\sup_{a\ge0,\,\operatorname{supp}a\subseteq D_\beta}
 \frac{C_{H_\beta}(w_L,a)^2}{V_{H_\beta}(a)}.
\]
零试验向量的比值取零。P21 已证明 \(\delta_L\ge E\ell_\beta+pE q_\beta\)，\(p=t^2\)。P22 将一个新的可能比较靶点精确定位到源描述不相同的剩余图桥边：若能在原三维尺度上把该带权质量以尺度一致常数付到 \(E(\ell+q)\)，便得到原四阶正振幅；**该支付估计尚未证明**。长路径说明它必须使用三维临界信息，不能只是任意图恒等式。

取实际 \(D_\beta\) 上保留 potential 的非负试验权重，可以把候选写成可操作的矩比。它仍缺该 stopped set 的 retained-potential 质量下界；完整 augmented component 的占据只提供某些分母控制，不能填进这个分子。相关 [试验备忘](retained-boundary-trial-memo.md) 作为有界研究记录，不登记成新的正下界定理。

三个领域继续分清：原完整分量、原停止 active set，以及经过改源归一化的响应。SR 可以支付第二次删除，不能支付该试验自身的第一次自适应删除；EJ 可以比较同一 score 的两侧质量，不能产生单侧正均值。本批没有恢复已搁置的多条 active 路线。原参考不变的 dense entropy 仍是一个不同的 challenger；WWP 的新增加权工具被记录，但没有改换它的原无权目标。

## 6. 审阅与有限诊断

两篇最终数学稿分别由 retention 和 root 推导，双方交叉核查披露为贡献者核查；peer-intake 未参与推导，承担 [完整非作者审阅](review-p22-source-extinction.md)，并将最终文件身份绑定在 [审阅清单](../input/peer-audits/p22-math-review-identities.json)。复盘、来源身份和有限诊断都不替代该证明阅读，也不构成形式化验证或全篇文献新颖性认证。

[全新精确诊断](../checks/check_ns_source_extinction.py) 以独立有理数自旋和核对 parity 枚举。三例覆盖带尾四环、带对角线四环、不连通双边，共 408 条 parity trajectories、306 个不同 stopped records；缓存去重后 132 个正灭绝分支。两色预算、桥边因子、非桥费用平衡和不连通初始缺失项均通过。[结果](../checks/ns-source-extinction-exact.json) 明确不检查全整数 current padding，不是 \(\beta_c\) 数值实验，不证明一般图或无限临界结论。长路径是另一个整族解析证明，不与这三例混算。

原题、旧数学正文、旧 claim 对象、旧来源和其它 unit 均保留。实际内容提交、真实父树保全和全部不可变文件回读，只在成功后由发布回执记录。O1–O5 全部保持开放。
