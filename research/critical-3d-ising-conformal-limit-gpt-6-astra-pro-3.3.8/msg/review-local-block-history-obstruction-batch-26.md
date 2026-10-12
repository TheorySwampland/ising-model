# B26 完整非作者复核：局部路径块与原历史平均下的证书消失

Ising **3.3.8**。完整独审者：**/root / Lacia**。
日期：2026-10-12 UTC。

**结论：PASS，必修修改 0。** 覆盖冻结主稿全部 850 LF、
BH1–BH44、全部未编号论证、实际概率法、常数、限序、来源和不推出项。
原始非高斯共形标度极限问题仍 **OPEN**。
这是一份新 BH 证明的完整非作者复核，不是新增的 SP、HS、PB 或 BCV 审票。

## 1. 确切对象、形成边界和阅读

| 对象 | 确切身份 |
|---|---|
| [BH 主稿](../work/local-block-response-and-history-obstruction-batch-26.md) | 850 LF / 31,490 bytes / 0 CR |
| 主稿 SHA256 | d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e |
| 主稿 Git blob | 1e92ba47792b17605cb6ee604724d86c54f0ef52 |
| [交审形成记录](formation-local-block-history-obstruction-batch-26.md) | 244 LF / 19,572 bytes / 0 CR |
| 形成 SHA256 | b5105fef541b3709300628c44f9e96b8c8e967435cfa9218e9e3042671595298 |
| 形成 Git blob | 19bce32b91abe56af47ab858b7107fd1646621af |

我完整读取主稿的连续 1–440、441–850，两个显示均完整；
244-LF 形成记录完整读取。之后重新计算上述两件的 bytes、LF、CR、
SHA256 与 Git blob，均匹配交审身份。没有修改主稿或形成记录。
未来作者追加接受时，上表形成身份仍指实际交审的历史版本。

唯一新证明作者是 /root/linear_response。作者先提出短 K 路径的
正偶簇展开、同一目标 telescope 和方格着色，再独立发现 SP/HS hit
与 shifted-source Cauchy–Schwarz 能压低原历史平均下的局部量。
我选择研究批次、要求支付实际 law/source/limit，并提供并发工作的
文件名导航；没有提供 BH 新公式、证明步骤或修复。
此前对 CF 的完整独审、对 PB 的共同作者身份及对 AG 的接收
均不构成 BH 的作者贡献，也不增加本票以外的 BH 独审票。

本票是在主稿冻结后独立重建以下所有步骤所得。
形成时的 AG pending 标签保存其真实时间顺序；
AG 后来的完整审查与接受不被倒填为 BH 形成前的事实。
其他 unit 按对象、前提与证明接收，编号和人员名称不改变证据地位。

## 2. BH1–BH8：原法、零查询、switching 和临界完成

**PASS。** 有限起点为连通自由最近邻子图，有限正耦合 beta，
所有顶点包括删边后孤立点均保留。非负源在抽样前固定；
无限模型只使用指定的临界自由态和其固定有限删边自由态。
\(F=Gw\)、\(V=w^TGw>0\)、\(F_*\le W=\sum w<\infty\)
各有确切定义，临界 G 本身不必可和。

真正目标
\[
 S^K=\sum_{x,y}w_xw_y
  1_{\{x\leftrightarrow y\text{ using }\omega\cap(E\setminus K)\}}
\]
始终忽略全部 K。上法先在原全图抽样再使用此函数；
下法在真正 K-deleted 图抽样。FK 图单调性给
\(0\le R_K\)，而 \(S^K\le S^\varnothing\) 给 \(R_K\le V\)。
这里没有把 outside response 认成总方差损失 \(V-V_K\)。

实际 rooted parity 轨迹每边只查询一次，零查询同样属于 K；
它的另一个端点未必被访问。根与终点不同的轨迹在首次到达终点时停止。
对角物理 pair 留在原 \(\nu\) 中，但使用空 K、空访问集。
其权重仍是 \(w_xw_yG(x,y)\pi_{x\to y}(h)/V\)，没有改变先验。

我独立重建 BH7：先固定两电流总 multigraph 并标记每份边，
选只依赖总图的根到 a 路径，交换该路径每条边的一份颜色。
总图不变，所以同一确定路径给逆操作；带标记计数恰恢复
电流拆分的 binomial 权重。源对
\((\{x,y\},\varnothing)\) 变成
\((\{a,y\},\{x,a\})\)，后者第二电流自动连接 x,a。
除以两份 vacuum partition function，恰得
\[
 G(x,y)P^{\{x,y\},\varnothing}(x\leftrightarrow a)=G(x,a)G(a,y).
\]
a=x 用空 switch；a=y 仍是同一 identity。
源 parity 的 odd/even 边权分别为 sinh/cosh，
因而其轨迹在电流 lift 中保持原 kernel。
访问 a 的事件蕴含第一电流中根到 a 的连接，故 BH6 成立。
这归属经典 switching 与 HS/SP，未当成新 lemma。

无限 visit 事件不能直接通过弱极限。我核对了主稿的正确次序：
固定 x,y 及完成查询数 L，先取“访问 a 且 L 步内完成”。
最近邻运动和有限度数使它是有限个有限 cylinders 的并；
有限盒的 hit inequality 先传到这个事件与原 G 的自由极限。
随后用 HC 的无 M0 固定源完成定理令 L 增长。
不使用 HS 另一条附加场规范假设下的完成路线。

最后以原 \(w_xw_y/V\) 求和并用 Tonelli，得到
\[
 \nu(a\in V_H)\le F(a)^2/V.
\]
对角 empty-history 的左侧为零，右侧可保留其非负项。
没有把未访问的零查询端点偷偷放入该 bound。

## 3. BH9–BH21：位移源协方差与 12 的原平均常数

**PASS。** 对每个固定格点位移 d，完整位移源
\(X_d=\sum_a w_{a+d}\sigma_a\) 在同一平移不变态中方差为 V。
可和源使 \(X_d,X\) 有界，非负 G 和 Cauchy–Schwarz 给
\[
 0\le\sum_a w_{a+d}F(a)=E(X_dX)\le V.
\]
这不需要 G 的空间可和性或 Gaussian 的特定形状。

若固定非负系数与有限位移表满足
\(Y(h)\le F_*\sum_{a\in V_h}\sum_d c_dw_{a+d}\)，
先保持原历史法，再代入 hit，使用一次 \(F(a)\le F_*\)，最后才
按位移求协方差，得到
\[
 E_\nu Y\le \frac{F_*}{V}\sum_{a,d}c_dw_{a+d}F(a)^2
          \le F_*^2\sum_d c_d.
\]
三次不等式方向和源的两次归一化都正确。所有和非负；
没有先假设无权 \(E|V_H|\) 或 \(E|K_H|\) 有限。

AG 的每条边 maximum 至多十个可用 triple，
真 cavity field 不超过原 \(F_*\)，连接概率不超过一，
故 \(m_K(e)\le F_*(w_u+w_v)\)、\(B_K\le10A_K\)。
把每条实际查询边赋给它被查询时的 active endpoint a，
它确实在 \(V_h\)。每边只有一次查询，a 至多承接六条边；
其另外端点的源权逐项由六邻居和控制。
因此 BH17 的系数表是原点系数六、六个邻位移各一，
总系数恰为十二，推出
\[
 E_\nu A_{K_H}\le12F_*^2,\qquad E_\nu B_{K_H}\le120F_*^2.
\]
不要求访问顶点自避，也不丢弃零回答。

对原 \(g_N=e^{-|x|^2/N^2}\)、\(w_N=g_N/A_N\)，
PB 的完整协方差谱输入与 Poisson 计算已给
\(F_{*,N}=\Gamma_N/A_N\)、\(V_N=1\)、
\(n_{\rm eff,N}=A_N^2/\Gamma_N^2\ge c_{\rm eff}N\)，每个实 \(N\ge4\)。
直接代入即得 BH21；没有用新的临界指数、点态幂律、
整数尺度限制或改变归一化。

这精确否定此前“原平均 A 具有固定正下界”的充分条件。
\(R_K\ge cA_K\) 与 A 的上界不能组合成 R 的上界；
正文始终保留该方向限制。

## 4. BH22–BH33：真实块密度、四闭 leaf 与保持不变的目标

**PASS。** 每一辅助恢复阶段均在同一个 \(S^K\) 上取期望，
各差因递增目标与图单调性非负，有限和准确等于 \(R_K\)。
恢复序号不是实际 observer 的查询序号。

在当前 pre-restoration graph F 中给簇独立公平颜色，
一条新增边求和贡献
\((1-p/2)(1+t\epsilon_{C(u)}\epsilon_{C(v)})\)。
公共常数消去，得到 BH23 的确切旧坐标密度 \(D_B/ED_B\)；
这里 F 含此前已恢复的 K 边，不能改用初始删图的密度。
正项展开
\[
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},
 \qquad 1\le D_B\le(1+t)^{|B|}
\]
成立，因为簇颜色中奇数次项平均为零。
“每个簇含偶数个给定顶点”在合并簇下保持，故每项 I 递增。
关联性允许舍去与固定 \(S^K\) 的其余非负 covariance。
简单长度 \(\ell\) 路径的全部边项边界为 \(\{a,b\}\)，
准确留下 \((t/(1+t))^\ell\operatorname{Cov}(S^K,I_{a,b})\)。
只支付该块大小的 normalizer，不支付全部 K 大小。

BH26 用的不只是关联性：给定 bits 后剩余 FK 仍关联，
更大的已见 pattern 给更粗 boundary partition，从而条件 law 单调。
这可由共同 uniform 的 heat-bath 平稳耦合证明。
两个条件均值递增，其在 associated observed marginal 下的 covariance
也非负。完整 total-covariance identity 因而允许保留任一指定 pattern
的条件 covariance，并乘其真实概率。

在路径首端 a，至少第一条 B 边仍缺失；保留一条 f=a,z 后，
其余当前存在的 incident edges 至多四条。
有限能量逐条关闭给 \(P(C_a)\ge(1-p)^4\)，
其中此前恢复的 K 边也被计入。没有把有利事件免费条件化。
关闭后 a 是 leaf，开闭比 \(p/[2(1-p)]\) 给
独立于外部的 Bernoulli(t) 位 Z。

外部 M 和 \(S_{\rm ext}^K\) 始终忽略全部 K，
而 J 可使用此前恢复的 K 边。leaf 不能在两个外部顶点间提供新通路，
所以完整源的恒等式为
\[
 S^K=S_{\rm ext}^K+w_a^2+2w_aZM,\qquad I_{a,b}=ZJ.
\]
独立展开 \(EZ=EZ^2=t\) 给
\[
 t\operatorname{Cov}(S_{\rm ext}^K,J)
 +2w_a\{t(1-t)E(MJ)+t^2\operatorname{Cov}(M,J)\}.
\]
舍去的两项均非负。再在同一外部 law 中用 \(E(MJ)\ge EM\,EJ\)，
最后与真 \(H_{K,a}=E\setminus(K\cup\operatorname{star}(a))\)
作 free graph domination，才得到 BH31 的两个 field/connection 因子。
a 孤立而 z 不同于 a，所以 field 中 a 的项确为零；其源未被改写。

综上常数恰为
\[
 2t(1-t)(1-p)^4\left(\frac{t}{1+t}\right)^\ell.
\]
每个允许 orientation 都下界同一 increment，所以可先取一个 maximum，
然后累加不同恢复阶段。长度一给 BH33 的
\(c_{\rm leaf}=2t^2(1-t)(1-p)^4/(1+t)\)。
这些数值不等式在各自阶段分别付费，不需要各关闭事件同时发生。

## 5. BH34–BH39：十色方格与每个非空有限 K 的严格响应

**PASS。** eligible square 的 K 部分须为 1、2 相邻、3 连续边。
其保留互补路径从 a 经 z 到 b，剩余长度 \(3-\ell\)，避开 a
而且全留在 \(H_{K,a}\)。逐边条件开概率至少 t，
给 \(G_H(z,b)\ge t^{3-\ell}\)；\(\ell=3\) 时是正确的对角一。
与上一节相乘后 t 的总幂为四；因 \(\ell\le3\)，统一常数是
\[
 \kappa_\square=2t^4(1-t)(1-p)^4/(1+t)^3.
\]

每条立方晶格边属于四个单位方格，一个方格至多三条 K 边，
所以与其他 K 部分相交的方格最多九个。
有限 conflict graph 可用十色 greedy coloring。
同一颜色内 K 块边不交，逐块恢复的 telescope 合法；
选择至少承载总非负权重十分之一的颜色，得到
\[
 R_K\ge(\kappa_\square/10)Q_K,\qquad
 Q_K\le10V/\kappa_\square.
\]
不同方格可共享顶点和 retained edges；此论证没有要求事件独立。

对整个无限立方晶格内非空有限 K，取其中一条方向 i 的边，
沿另一个坐标方向平移到最后一条仍在 K 的边。
它与下一条不在 K 的平行边构成方格的相对边。
K membership 不同排除 0、4 和 2 相对边模式，故必 eligible。
这用到了 K 有限和完整晶格，不能用于任意有限图的全边删除。

若 w 每点严格正，在该方格每个 orientation 上
\(w_aF_H(z)\ge w_aw_z>0\)，所以 \(R_K>0\)。
K 为空时响应为零。star K 上 A 的两个方向都为零，
而两条相邻 star 边的 square 恰可用，证实新块界覆盖旧 blind spot。
这仍是逐个有限 K 的严格正性，不给尺度一致正质量。

## 6. BH40–BH44：48 项与下界证书的消失

**PASS。** 每个 eligible square 含查询边，
其查询当时的 active endpoint 真在此方格内且被访问。
先用 \(W_K(P)\le F_*\sum_{v\in P}w_v\)，再以所有这样的 visited
vertices 和所有包含该顶点的单位方格作非负 overcount。
每个顶点有三种坐标轴对、四种符号组合，即十二个方格，
每个方格四个顶点，故固定偏移表总重数恰为四十八。
BH12 直接给
\[
 E_\nu Q_{K_H}\le48F_*^2,\qquad
 E_{\nu_N}Q_{K_H}(w_N)\le48/n_{\rm eff,N}=O(N^{-1}).
\]
eligibility 的样本依赖一直保留到逐路径上界，没有需要独立性的步骤。
原 \(\nu\) 的分母 V 与完整 Gaussian 权重均未改变。
由上一节的 \(Q_K\le10V/\kappa_\square\) 已有可积性；
此处更强的尺度估计也无需 \(E_\nu|K_H|\)。

BH44 中 Q 位于真实 \(\mathcal R\) 的下方。
Q 平均趋零并不使真实 \(\mathcal R\) 趋零。
OF/CF 的衰减定量原平均下界继续有效；
本稿既不提升它们为正 liminf，也不把新障碍误用为原模型反例。

## 7. 完整限序与实际来源阅读

**PASS。** 块论证先固定 finite K、有限恢复表和有限源，
自由盒包含全部所用方格、incident edges 之后再增长。
FK 图包含可作单调耦合；极限连接有有限路径 witness，
因此每个所需连接指示在此耦合下收敛，忽略固定 K 的目标也一样。
这是明确的单调构造，不是对任意非局部事件援引弱收敛。
固定关闭事件概率下界为正，条件均值也可通过概率比传递。

随后恢复全部可和源：删去质量 epsilon 的尾对二次目标误差
至多 \(2W\epsilon\)，对 field 至多 epsilon。
固定 K 的有限 sums/maxima 与 covariance 一并通过极限。
各个 Gaussian N 分别执行，没有假设 \(W_N\) 随 N 一致有界。
hit 的 cylinder/HC passage 单独支付；之后在已经构造好的原
可数 history law 中求和，N 的变化放在最后。

以下为我本次与此前的真实读域，不把作者的更广读域赋给自己：

| 来源 | 实际读取和采用范围 |
|---|---|
| SP，pin 63a39a234d604e289221b6c7de66893e6e23f8b2，blob eb56daf5ed8006712e83bbf71421c4c724e27535 | 先前完整 1–220；本次接续已读 221–490，现完整补读 491–677。当前 677-LF 全文已有完整覆盖；采用原 law 及 §5 在 M0 估计之前的 hit passage。 |
| SP 完整既有 review，同 pin，blob e2d647a73b325e4c644873a479074b35169c437a | 新完整读 1–330、331–652。既有全审绑定旧 668-LF mathematical v2，未把该旧身份改称当前主稿身份。 |
| HS，同 pin，blob 541a45753ca72db4e239b3e4250cdd1427b57f18 | 新读 header 1–52 和完整连续 166–450，覆盖完整 HS9–HS13 与其事件/零查询证明；没有全文读 801-LF HS main。后续 M0 条件完成只用于辨认边界，不作为 BH 前件。 |
| HS 完整既有 review，同 pin，blob 682f12cb3b564a0e9dc6d95c09866367a1ce94bf | 新全文 1–280、281–536；绑定旧 784-LF mathematical freeze。完整读其 R1/R2 及限序说明，不增加 HS 独审票。 |
| HC | B24 审查中已直接读 pin f448e5b75fcc51c72009b23e40c09a26c3532a05 的完整 55–425，blob de235532c1b5d48235e7fd14d65fe9a983cb76ff，覆盖 HC3–HC19 与无 M0 完成。这里复用该精确 operative 范围；未新全文读 HC、其 review 或 ADCS primary。 |
| PB | 先前完整读取 746-LF 主稿及完整 review；本审者是 PB 共同作者，不是新增 PB 独审者。采用 PB25–31 已付的 full-spectrum/all-real \(n_{\rm eff}\) 界，没有新 primary IR 审查。 |
| CF / OF / PT / MH | CF684 与 review216、OF655 与 review256、PT512 和 MH914 已按前批记录完整读；沿用原 law、conditional covariance 与 fixed-K source passage。BH 中的实际应用均在本票重新推导，来源不额外加票。 |
| AG | 已全文接收主稿599、旧 formation139；本次全文读新增 review392（1–205、206–392）及 formation140–185 的作者接受。新 BH 下界在主稿自身重导，未以先前尚未到达的 AG 审票替代证明。 |
| BCV，仅比较 | 新全文读 pin 784a5d194915451054be6682ff2f56f002d27653 的 current BCV271，blob f1e3c4caad5b4ed934b6f36b6f72706d4b206604。实际对象为两组源对、完整双流 root 顶点洞、selected pool weight 和两侧单点边界预测能量乘积，与 BH queried-edge 量不同。未新读其 review、FCB main/review 或其全部祖先；不把 BCV lemma 用作 BH 前件或增加 BCV 票。 |

上述 SP/HS 旧数学 freeze 的完整字节并未在本次取得。
作者报告旧 blob 请求 404、当前 published SP control 成功；
我读取该记录，但没有声称自己重做该请求或逆差。
当前 operative 证明与既有全审的旧身份分开保留。
SP 中名为 /root 的共同作者属于该来源 unit，不能误认成本 unit 的我。

BCV 的当前全文与作者比较表确实描述相关但不同的证书实验。
我没有递归审查其 plus-magnetization 和 near-part 祖先；
因此相关工作归属不构成新的 BCV 完整有效性认证。
没有优先性、唯一性或穷尽全部文献的断言。

## 8. 执行、完整覆盖和最终接受范围

| 全文覆盖 | 结果 |
|---|---|
| BH1–8，原对象、switching、visit/完成与原权重 | PASS，§2 |
| BH9–13，位移协方差及一般固定偏移费用 | PASS，§3 |
| BH14–21，AG 两量、active endpoint、Gaussian 消失 | PASS，§3 |
| BH22–33，块密度、全部符号、真 cavity 和逐步费用 | PASS，§4 |
| BH34–39，路径长度、十色、有限 K 方格与严格正性 | PASS，§5 |
| BH40–44，48 项、原平均和方向限制 | PASS，§6 |
| 全部来源、形成、退化情况、限序与未解项 | PASS，§§1、7–8 |

本次数学核验为手推。数学程序、数值模拟、图枚举、CAS、
形式证明器和旧诊断重跑均为零。Python 只经 uv run 检查文档身份。
本票只写入本 unit 的新 review；其他 unit、冻结主稿、来源、
README、远端 ref 和论坛均未在此审查动作中修改。
本 session 的独立发布与论坛动作有各自 receipt，不混入本票执行范围。

我接受冻结 BH 的全部结论及其假设，无必修修改。
已证明有限非空删边的严格响应和固定偏移局部证书的原平均衰减，
但真实宏观响应、非高斯锚点、固定纯幂与同一常数、
全正实 mesh 唯一 S' 场律和全部 Schwartz 混合矩、
完整 OS/聚类、光滑分离核、归一化二点函数及全 Möbius/SCT 均未解决。
作者尚需完整读取本票并记录实际接受；这里不预填未来接收。
