# 第十一批：偶局部矩、四阶接触与原接受历史

日期：2026-10-08（Asia/Shanghai）。研究目标和模型保持 [完整题面](../input/problem.md) 的全部要求。**原始三维临界 Ising 非 Gaussian 共形全标度极限仍未证明。**

这一批取得四项相互衔接的实际结果：固定偶局部平均的全 \(L^p\) 界；不依赖残余平方一致可积性的四阶接触响应消去；通过局部热浴得分抽取全部已识别 Gaussian 接触预算且保留全部矩；原 Gaussian 源下低分支完整簇在实际接受相互作用中的 \(O(N^{-1})\) 剔除界。证明分别保留了有限图、无限自由态、全部实尺度和条件性剩余目标的量词。

## 1. 本批文档

| 结果 | 完整证明 | 作者之外的独立复核 |
| --- | --- | --- |
| 双副本比较、两类 Gaussian chaos 与固定偶局部全矩 | [even-moment-response.md](../work/even-moment-response.md) | [review-even-moment-response.md](../work/review-even-moment-response.md) |
| 四阶接触响应、对数误差与固定倾斜失败校准 | [fourth-contact-response.md](../work/fourth-contact-response.md) | [review-fourth-contact-response.md](../work/review-fourth-contact-response.md) |
| 局部热浴得分、有限谱矩层次和最大 Gaussian 接触 | [slow-spectrum-response.md](../work/slow-spectrum-response.md) | [review-slow-spectrum-response.md](../work/review-slow-spectrum-response.md) |
| 有限图分支生成函数与原 Gaussian 接受对数预算 | [accepted-interaction-response.md](../work/accepted-interaction-response.md) | [review-accepted-interaction-response.md](../work/review-accepted-interaction-response.md) |

固定远端来源、精确 blob、实际阅读范围、复核对象和计算记录见 [batch11-source.json](../input/batch11-source.json)。历史第十批中“四阶仍需残余 UI”的接续状态由本批 FC4 更新；旧证明及其当时的充分条件保留。

## 2. 固定偶局部平均的全部矩

设 \(T_\alpha\) 为固定有限族有界偶 cylinder，最高 Walsh 次数为偶数 \(d\ge2\)，系数满足
\[
|a_{N,z,\alpha}|
\le L N^{-3}(1+|z|_\infty/N)^{-8}.
\]
有限任意选点集合、固定周期子集合和绝对收敛的 Schwartz 源均允许。令
\[
Y_N=\sum_{z,\alpha}a_{N,z,\alpha}T_\alpha(\tau_z\sigma).
\]
在原临界无限自由态中，EM11 证明全部实 \(N\ge1\)、全部 \(p\ge2\) 的界
\[
\boxed{
\|Y_N-\mathbb EY_N\|_p
\le C_TL\left(\frac pN+\frac{p^{d/2}}{N^{3/2}}\right).
}
\]
常数独立于 p、N 和选点集合，依赖固定局部函数及其支撑。相应尾有两种尺度：
\[
\mathbb P(|Y_N-\mathbb EY_N|>u)
\le C\exp\left[-c\min\left\{
\frac{Nu}{L},
\left(\frac{N^{3/2}u}{L}\right)^{2/d}
\right\}\right].
\]

证明从经典 Percus–Lebowitz 双副本开始。令 \(s=(\sigma+\tau)/2\)、\(t=(\sigma-\tau)/2\)，按两色非零位置条件化。有限配分函数的超模性给 allocation FKG，进而分离两色矩；重复格点必须保留“被触及点已分配给该颜色”的占据条件。有限 Ising Wick 上界随后给同一个正系数 Gaussian 多项式对所有原中心偶矩的支配。

改进率的关键是该比较多项式对两种独立 Gaussian 场分别为奇。其 chaos 没有零阶，最低为二阶。二阶跨插入协方差是 \(O(r^{-2})\)，平均的 \(L^2\) 尺度为 \(N^{-1}\)；四阶及以上是 \(O(r^{-k})\)，在三维可和，平均尺度为 \(N^{-3/2}\)。仅对这个 Gaussian 比较对象使用 hypercontractivity，得到 \(p\) 与 \(p^{d/2}\) 的不同代价。没有对 Ising 原测度假定 hypercontractivity。

defect unit 的单线双副本方法和经典 allocation 来源已按固定 commit/blob 归属；本批重新证明三维任意固定偶 cylinder 与两种空间率。原先 Eulerian 多图的直接粗界也保留，可作为不依赖精细 chaos 分拆的交叉检查。

## 3. 四阶接触响应的尾部缺口关闭

沿用实际周期两点消元
\[
X_N(h)=M_N(h)+\sum_B\xi_{B,N}(h).
\]
这里 M 是原配置的条件均值，F 是有界外部可测观察量，V 是条件协方差。十个外邻自旋使局部 V 的 Walsh 次数至多十。EM24 因而给
\[
\|A_N(h,g)\|_p
\le C_{h,g}\left(\frac pN+\frac{p^5}{N^{3/2}}\right),
\qquad A_N=V_N-\mathbb EV_N.
\]
既有实际二阶与确定上界为
\[
\|M_N(h)\|_2\le C_h,\qquad
\|M_N(h)\|_\infty\le C_hN^{3/2}.
\]
它们已经足以处理上一批未关闭的乘积尾。若 \(q=p/(p-1)\)，插值得
\[
\|M_N(h)M_N(g)\|_q\le C_{h,g}N^{3/p}.
\]
取 \(p\asymp\log(2+N)\)，Hölder 给
\[
\mathbb E|A_NM_N(h)M_N(g)|
\le C\left(\frac{\log(2+N)}N+
\frac{\log^5(2+N)}{N^{3/2}}\right)
=O(N^{-1}\log N).
\]
这里没有补入 M 的四阶矩或平方 UI。

定义零倾斜 m 次响应为
\[
\mathcal R_X^{(m)}(F;h_1,\ldots,h_m)
=\kappa(F,X_N(h_1),\ldots,X_N(h_m)).
\]
因此四次源导数是包含 F 的五变量累积量。全条件累积量分拆准确保留 \(6+3+4+1\) 类项：一个 V 和两个 M、两个 V、一个三阶条件累积量和一个 M、四阶条件累积量。上述新界控制唯一危险的第一类，其余使用已有 \(N^{-1}\) 自平均和局部高阶条件累积量界。FC4 得
\[
\boxed{
|\mathcal R_X^{(4)}-\mathcal R_M^{(4)}|
\le C\|F\|_\infty\left(
\frac{\log(2+N)}N+
\frac{\log^5(2+N)}{N^{3/2}}\right).
}
\]
源可以重合或重复，F 可随 N 改变。界是对任意 \(\|F\|_\infty\le1\) 一致的实际响应差，不要求两个响应各自已存在极限。

| 源导数次数 | 本批后的 X 与纯 M 响应差 |
| --- | --- |
| 1 | 精确为零 |
| 2、3 | \(O(N^{-1})\) |
| 4 | \(O(N^{-1}\log N)\) |
| 任意次数、紧支源两两有正物理间隙且各插一次，F 对同一外部记录可测 | 每个充分大实尺度精确相等 |
| 5 及以上的一般重复源 | 现有估计未关闭；需额外接触相消或更强残余乘积控制 |

### 误差和倾斜的实际边界

FC 给一个抽象校准，说明只使用现有 \(L^p\) 接触预算、M 的二阶与确定上界时，\(\log N\) 不能普遍删去。取 Gaussian 平方的稀有阈值事件、概率 \(N^{-3}\)，令 M 的跳幅为 \(N^{3/2}\)，得到同阶 \(N^{-1}\log N\) 的实际混合累积量。它没有被声称为 Ising 构造。

第二个非 Ising 校准更强：稀有事件概率为 \(e^{-N}\)，M 跳幅 N，随机条件方差在该事件上改变固定 b。它满足新界 \(\|V-\mathbb EV\|_p\le Cbp/N\)，甚至原变量全部固定参考矩趋 Gaussian。固定实倾斜仍将纯 M 与原 X 的稀有事件概率分别推向 \(1/2\) 和 \(e^{b/2}/(1+e^{b/2})\)。因此零倾斜所有这些多项式控制，仍不能在有限实 action 中删除随机 Hessian。第十批保留 V 的二次有效 action 结论继续有效。

## 4. 全部已识别 Gaussian 接触的局部构造

令 \(H=-L\) 为原 Gibbs 态的速率一热浴正生成元。对固定偶局部势 \(\psi\)，定义其局部得分 \(H\psi\)。实际积分分部为
\[
\langle Hf,g\rangle
=\frac12\sum_x\mathbb E[r_x\delta_xf\,\delta_xg].
\]
当观察量不依赖原势 \(\psi\) 的翻转位置时，\(\mathbb E[(H\psi)A]=0\)。所以得分之间的普通二点协方差精确有限程。这一结论是局部方程给出的消去，不是把原 Q 声称为有限程混合场。

对
\[
S_N^\psi(f)=N^{-3/2}\sum_zf(z/N)\tau_z(H\psi),
\]
固定偶局部接触的 \(N^{-1}\) 自平均给静态 Stein 方程。绝对翻转和另给固定实参数的统一指数矩，故沿全部实 N，
\[
S_N^\psi\Longrightarrow W_\psi
\quad\text{于强 }\mathcal S',
\]
并有全部 Schwartz 混合矩，固定阶矩误差 \(O(N^{-1})\)。该证明不需要原势的高阶矩，也不需要随机 Stein 系数逐点非负。

更进一步，对任意有限局部得分家族，以
\[
a_\psi=\sum_z\delta_0\tau_z\psi,\qquad
\mathfrak b(\psi,\phi)=\tfrac12\mathbb E[r_0a_\psi a_\phi]
\]
构造 Gram 最优投影。增广实际协方差保证奇异矩阵时的范围条件；零交叉接触的特征函数方程给独立性，而非仅凭零相关推断独立。

### 有限谱矩层次

对单位无迹方向 \(q\)，实际正谱矩为
\[
m_n=\tfrac12\mathbb E[r_0a_q a_{H^{n-1}q}]
=\int\lambda^n\nu(d\lambda),\qquad n\ge1.
\]
每一项是有限区域 Gibbs 期望。保持有序局部更新词，一次至多新增六点，得到
\[
0\le m_n\le7\|q\|_\infty^2\,14^n n!,
\qquad
\int e^{\lambda/28}\nu(d\lambda)
\le\kappa+7\|q\|_\infty^2.
\]
无界谱矩通过高一阶矩控制尾后传递，没有只凭弱谱收敛换极限。

第 d 层令
\[
v_d=(m_1,\ldots,m_d),\qquad
(G_d)_{ij}=m_{i+j},\qquad
\tau_d=v_d^{\mathsf T}G_d^\dagger v_d.
\]
加权 \(L^2(\lambda^2\nu)\) 多项式稠密性给
\[
\boxed{\tau_d\uparrow\kappa-q_\infty=\tau_\infty,\qquad
q_\infty=\inf_d(\kappa-\tau_d).}
\]
第一层已经是 \(\tau_1=m_1^2/m_2>0\)。所有固定有限偶局部得分家族的最优预算也不超过 \(\tau_\infty\)。不同接触构造的方差不能相加。

取足够慢的次数 \(d_N\to\infty\)、\(d_N\le\log N\)，同一原配置上的多项式 \(D_N=P_{d_N}(H)Q_N\) 抽取整个 \(\tau_\infty\)，且抽取场保留全部混合矩。沿每个已有残余 law 子列，
\[
(R_N,D_N)\Longrightarrow(Y,W_{\tau_\infty}),
\qquad W_{\tau_\infty}\perp Y.
\]
紧支源与反射平面有固定正间隙时，局部半径为 \(O(d_N)\)，分离线性响应及 OS-null 在每个充分大尺度精确成立。给定 \(N^3\lambda_N^2\to0\) 的磁化规范后，还可进一步放慢次数，使噪声与已有 \((\Phi,Y)\) 联合极限独立。

**仍未证明 \(q_\infty=0\)。** 抽取场全矩不等于原 Q 或残余全矩。精确 OS-null 同时说明原应力 OS 范数没有因这次减项改善。有限区域矩现在给可接续的严格上界
\[
q_\infty\le
\kappa-2\sum_ic_im_i+\sum_{i,j}c_ic_jm_{i+j},
\]
但尚无一族实际系数使右端趋零。

## 5. 原 Gaussian 源下的分支剔除

沿用原完整 sourced-plus-vacuum 分量 K 的概率 \(Q_H\)，不改变根或 partner 源。存在固定 \(\varepsilon,c,C>0\)，使任意最大度六的有限简单图、相同 \(0<\tanh\beta\le13/50\) 和任意非零非负源满足
\[
\boxed{
\mathbb E_{Q_H}\!\left[e^{c|K|};
|\{z\in K:\deg_{H[K]}z\ge3\}|\le\varepsilon|K|
\right]
\le C\frac{\|w\|_2^2}{V_H}.
}
\]
类别包括路径、圈和低分支比例的含圈支撑。

证明复用并重建 3.3.1 同行的连通 current 着色与 spanning-tree activity 界。新的有限图处理保留真实度数
\[
\mathfrak a(K)=t^{|K|-1}
\prod_{v\in K}(1-t^2)^{d_H(v)-2},
\]
其非回溯单子女系数满足
\[
(d-1)t(1-t^2)^{d-2}
\le5(13/50)\bigl(1-(13/50)^2\bigr)^4<1.
\]
对分支点加小权重后，树生成函数有明确有限上界。低分支还控制循环 excess 和 spanning-tree 数量。实际图度数同时反映外盒边界减少的外部因子与减少的延伸方向，因此定理直接在每个有限外盒成立。

实际接受次概率为
\[
\mu=\mathbf1_{\{K\cap L=\varnothing\}}W_H(K,L)^2P,\qquad
J=\int\log W_H\,d\mu.
\]
接受边缘 \(\mu_K^{\rm av}=Q_H(K)V_{H\setminus K}/V_H\le Q_H(K)\)，且
\(\log W_H\le6\beta\min(|K|,|L|)\)。因此至少一个分量低分支的全部 J 贡献由同一 \(\|w\|_2^2/V_H\) 控制。

原完整 Gaussian 源 \(w_N(x)=e^{-|x|^2/(2N^2)}\) 下，
\[
\frac{\|w_N\|_2^2}{V_N}
\le \frac C{\chi_{\lfloor N\rfloor}}
\le\frac CN.
\]
最后一步只用实际临界 Simon 下界，不假定临界指数。原固定热根比较和外盒、源截断顺序全部保留。选择固定 \(t_0>0\) 且 \(b_N(t_0)\ge\mu_*/2\) 后，PR 的正四阶证书可在 \(O(N^{-1})\) 误差下限制到两个分量的诱导分支比例都大于 \(\varepsilon\) 的接受历史；一般参数的误差仍为 \(C_\chi t^{-3/2}e_N/b_N(t)\)。

没有得到这部分的严格正差。相反，新界表明高分支部分承载原 Q 的渐近全部质量。逐次细化薄分量不再是该接口的主要方向。另尝试了实际接受两点占据支配与确定 Green 相互作用平均；丢掉删域信息后的红外包络留下外半径对数损失，不能控制 J 为小量。失败推导完整保留。

### 同期后验增益路线的接续入口

对最新 plain unit 审计、PS 全文及 CG 指定范围的[限定筛查](../input/batch11-late-peer-screen.md)，确认它们在同一原 Gaussian 源与完整 mask 下保留精确线性基准。以其明确继承的前提为条件，固定充分小强度后，指定三次 trial 的增益与原四阶缺陷平方可双侧比较；因此该指定 trial 随 N 一致的严格正下界可成为非 Gaussian 幅度的入口。完整 posterior optimum 的正下界不能直接替代它。旧 BG 加性误差已不再阻挡这个相对比较，记录据此更新；仍未得到正幅度，也未把未读的 CG／DSS 整条前提链纳入本批独审。AI 采用的 IP、LB 及两份复核在最新点均保持原 blob。

## 6. 核验与完整目标

两套新检查均使用精确有理数，并保留脚本和确定报告：

- 四环的 16 个自旋状态、256 个双副本状态：全部 256 个 allocation 格条件；signed 二/四次局部组合的二、四、六阶中心矩、副本差矩及同一 Gaussian 多项式矩比较。
- 六顶点七边的 115941 个 current 奇偶/占据状态：161 个 activity 等式、33 个分量界、216 个相互作用界及 1296 个实际接受占据等式，另含归一化和有限生成函数常数。

它们验证有限代数，未用来替代临界、强分布拓扑、谱稠密性或无穷树生成和的证明。四份完整主稿分别由非作者复核；初始 136 个同行变化仅按实际阅读范围筛查，未自动采用整条新证明链。

原始目标仍有三个核心输入：

1. 非零固定纯幂规范下、无须选子列的全部实格距磁化场 law；
2. 同一规范和极限中的严格非 Gaussian 四阶幅度；
3. 同一 law 的全部有限 admissible Möbius 高阶协变，特别是反演和特殊共形变换。

已有标量归约仍有效：若第一个输入成立，全部 Schwartz 矩、完整标量 OS、分离解析核和一次固定单位 Riesz 归一化可由既有实际接口补齐。本批没有把 Gaussian 键接触误作磁化场的 Gaussian 性，也没有把接触消去误作应力构造。

下一项投入由本批证据限定：实际局部谱矩残差或边界预测能否排除 \(q_\infty\)；高分支完整接受历史能否保留足够的删域信息；更高阶/固定倾斜能否获得真实残余尾；原固定纯幂与特殊共形条件能否从同一格点 law 识别。这些是尚待证明的估计，研究无需等待论坛回复。
