# 第四十批：部分奇偶饱和与显式系数尾项

Unit **Ising 3.3.10**，2026-10-12 UTC。**本批数学已采用：唯一完整非贡献者独审 scoped PASS、零数学 R1；两位形成作者均已实际完整接收。主稿只改两处状态，数学及审票保持冻结。** 最终报告、范围与交接的 root 全文接收，以及来源新字段和已读原件的精确合成接收已完成；本批远端发布仍待实际写入与读回。原题 **OPEN**。

## 1. 本批得到的改进

[主稿 partial-parity-saturation-budget.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/partial-parity-saturation-budget.md)允许只要求一部分可行奇偶标签饱和。所选条件对应自身的真实连接增量，被省略的确定系数质量则产生额外费用。对固定有限删边集 \(K\)，令 \(H=E\setminus K\) 保留所有顶点；源 \(z\ge0\) 可和，并在应用损失定理时支撑于同一确定性 \(H\) 分量。本批证明
\[
0\le G_E(z,z)-G_H(z,z)
\le C_K^{\mathcal F}(z)+
 \frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z),
\qquad
Q(z)=\sum_{x\ne y}z_xz_y.
\]
这里 \(C_K^{\mathcal F}\) 是真实删图 FK 在所选奇偶条件下的连接增量，分母始终来自实际完整 FK 试验。对有限多个选择取最小值并保留旧的修补边全开选项，得到新预算 \(\mathsf B_K\)，且
\[
0\le\mathsf B_K(z)\le\min\{C_K^P(z),C_K^J(z)\}\le\|z\|_1^2.
\]
这一预算定义与点态支配对所有非负可和源成立；同源损失比较仍有上述单一确定分量限制。有限方形证明预算可以严格改善；没有据此断言原三维临界模型中的宏观严格改善。

## 2. 原始真空法则、可行标签与真正条件分母

PPS1–6 固定原临界零外场、unit NN 耦合自由态，\(t=\tanh\beta_c\)，有序对与对角项均保留。令 \(I_A\) 表示每个 \(H\) 开簇均含偶数个 \(A\) 标记，\(\mathcal B_K\) 为在每个确定性 \(H\) 分量内都有偶数边界标记的标签 \(B\subseteq K\)。这些标签恰好具有有限 \(H\) 修补路径，证明包括有限确定分量。

同一有限局部修补集 \(P(K)\) 可修补所有可行标签，并有 \(|P(K)|\le12|K|\)。全开事件记为 \(\mathsf P_K\)；它就是 CWC37 的 \(\mathsf Q_K\)。真实法则为
\[
D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B},
\quad d_K=\sum_{B\in\mathcal B_K}t^{|B|},
\quad Z_K=\phi_H D_K,
\]
\[
d\psi_K=\frac{D_K}{Z_K}\,d\phi_H,
\qquad
q_K(B)=\frac{t^{|B|}\phi_H(I_{\partial B})}{Z_K}.
\]
\(q_K\) 是完整真空限制后的标签法则。辅助系数分布 \(t^{|B|}/d_K\) 只衡量系数尾项，不能代替它。

选取含空标签的族 \(\mathcal F\subseteq\mathcal B_K\)，定义
\[
d_{\mathcal F}=\sum_{B\in\mathcal F}t^{|B|}\ge1,\quad
T_{\mathcal F}=d_K-d_{\mathcal F},\quad
\mathsf E_{\mathcal F}=\bigcap_{B\in\mathcal F}\{I_{\partial B}=1\}.
\]
事件递增且包含 \(\mathsf P_K\)。FK 单边条件开概率至少 \(t\)，所以每个固定 \(K\) 都有 \(\phi_H(\mathsf E_{\mathcal F})\ge t^{|P(K)|}>0\)，未假定边独立。

PPS7–11 用实际有限 Edwards–Sokal 自旋染色试验，得到带两标记的分子 \(N_{xy}\) 及完整连接的积分恒等式。两端点在同一确定分量时，不可行标签仍为零；在所选饱和事件上，每个已选标签的分子恰为原 \(H\) 连接指标。未选标签贡献最多为其系数，对角线则精确满足 \(N_{xx}=D_K\)。因此尾项只乘 \(Q(z)\)。

完整 FK 的正关联把未条件化二次和控制在真正条件二次和下。令 \(s_{\mathcal F}\) 为删图条件下的非对角连接和，\(\tau_{\mathcal F}=\phi_H(D_{\rm tail}\mid\mathsf E_{\mathcal F})\ge0\)，实际比值满足
\[
\frac{\phi_H(N_{\rm off}(z)\mid\mathsf E_{\mathcal F})}
 {d_{\mathcal F}+\tau_{\mathcal F}}
\le
\frac{d_{\mathcal F}s_{\mathcal F}+T_{\mathcal F}Q(z)}
 {d_{\mathcal F}+\tau_{\mathcal F}}
\le s_{\mathcal F}+\frac{T_{\mathcal F}}{d_{\mathcal F}}Q(z).
\]
这里没有把随机分母换成其均值，也没有要求 \(D_K\) 在部分饱和事件上恒定。所有关联性均来自未条件化的真实 FK 法则。

## 3. 有限优化、全源定义与限序

PPS12–15 对固定 \(K\) 的有限个标签族及旧全开选项取最小值。满族恢复旧密度饱和增量 \(C_K^J\)；只有空标签的族不施加条件，给出粗上界 \((d_K-1)Q(z)\)。每个条件增量的二点核非负，\(Q\) 的非对角系数也非负，因此有限最小值对非负源仍单调。这个事实允许后来把单一分量源扩大为整个保留源，而不扩大损失定理本身的适用范围。

固定 \(K\) 后，先把有限源、共同修补集和全部相关点的有限路径见证放入自由盒。标记点之间的极限开连接都有有限路径见证，故单调自由体积下有限标记的连通分割最终稳定。带标记积分恒等式先对柱事件通过，再由有限测度唯一性扩展；正条件分母在该固定 \(K\) 极限中保留。之后才移除可和源截断。没有得到随 \(K\) 增长的统一条件概率或共同截断速率。

最优族可以依赖障碍和确定源，但必须在新的 quenched FK 抽样前选定。有限晶格边集与有限族形成可数集合，固定顺序破除平局即可保证可测性；没有允许观察新簇后再选条件事件。

## 4. 实际普通障碍与单一合并源费用

PPS16–19 固定确定非零非负可和源 \(w\)，分母 \(V_w=G_E(w,w)\) 始终不变。对有限顶点障碍 \(O'\)，令 \(w_\infty\) 为唯一无限确定保留分量上的源，\(b=w-w_\infty\)，\(z=w\mathbf1_{O'^c}\)。同分量损失定理及预算的全源单调性给
\[
0\le V_w-V_w(O'^c)
\le\mathsf B_{K(O')}(z)+2G_E(b,w).
\]
这里用到的完整展开包含 \(-G_E(b,b)\)，最后用 \(G_E(b,b)\ge0\) 放宽上界；\(b\) 同时收集删点与有限保留分量源。

普通 RI 每条有向 NN 边速率一，总速率六，\(g=G_{\rm srw}/6\)，native \(u\) 对应标准 \(6u\)。令 \(q(u)\) 为原点不属于任何无限完整空域分量的概率。任意可测、几乎必然有限且在新 FK 之前选定的 \(O'\subseteq\mathcal O^u\)，均保留完整空域中的所有无限路径。逐点包含关系与平移不变性、Tonelli 给 \(E[2G_E(b,w)]\le2q(u)V_w\)，所以只收一次合并费用：
\[
0\le1-\frac{EV_w(O'^c)}{V_w}
\le\frac{E\mathsf B_{K(O')}(w\mathbf1_{O'^c})}{V_w}+2q(u).
\]
这一步不要求障碍选择与完整场独立。可数有限障碍和 \(\mathsf B_K(z)\le\|w\|_1^2\) 保证期望有定义，即使随机有限障碍没有确定大小上界。

## 5. 完整障碍的响应比较与未付尾项

PPS20–25 采用 ORM27 的实际累计保留端点响应 \(\mathcal I_w\)。真实有限窗口轨迹迹率给相关删域生成元，先积分，再利用原临界零磁化所支付的固定源、全诱导域一致物理近似。所得累计响应连续、非减、对应无原子 Stieltjes 测度；没有假设无限体积响应密度或绝对连续性。

取 \(O_N=\mathcal O^u\cap\Lambda_N\)，只对物理协方差使用上述近似，定义
\[
\mathfrak B_w(u)=\liminf_{N\to\infty}
 \frac{E\,\mathsf B_{K(O_N)}(w\mathbf1_{O_N^c})}{V_w}.
\]
逐障碍有限最小值在期望内，标量 liminf 在期望后。与相同源、修补集和分母下的 CWC37 旧预算 \(\mathfrak W_w\) 相比，
\[
0\le\frac{\mathcal I_w(u)}{V_w}\le1-A_w(u)
\le\mathfrak B_w(u)+2q(u),
\qquad 0\le\mathfrak B_w(u)\le\mathfrak W_w(u).
\]
没有把条件 FK 法则送到无限饱和事件，也没有交换期望与 liminf。完整 Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) 对每个实数 \(R\ge1\) 均可应用，包括 \(u_R=\alpha/R\)；固定 \(R\) 的自由体积与物理障碍截断极限先完成。没有得到 \(N(R)\) 速率，也没有使用 B38 一阶结论或 B39 光滑性作为前提。

若已选系数质量至少为 \((1-\varepsilon)d_K\)，仅能推出
\[
\frac{T_{\mathcal F}}{d_{\mathcal F}}\frac{Q(z)}{V_w}
\le\frac{\varepsilon}{1-\varepsilon}\frac{Q(z)}{V_w},
\qquad 0\le\varepsilon<1.
\]
这个式子没有支付 \(Q(z)/V_w\)，也没有支付另一个真实条件连接增量。对随机障碍选择的族，两项都必须在原障碍法则下平均后再取规定的 liminf；本批没有给出使它们宏观变小的族或估计。

## 6. 精确有限改善及来源状态

PPS26–29 的例子是有限四点 NN 方形、自由边界、齐次 \(\beta>0\)；删去一边后余图为三边路径，源为该边两端点之和。直接有限 Ising 展开给 \(G_H(a,b)=t^3\)、\(G_E(a,b)=(t+t^3)/(1+t^4)\)。在 \(t=1/4\) 时：

| 量 | 精确值 |
| --- | --- |
| 原同源损失 | \(4095/8224\) |
| 优化部分饱和预算 | \(1/2\) |
| 两个旧完整修补增量 \(C_K^P,C_K^J\) | 均为 \(63/32\) |
| 非空标签的辅助系数质量 | \(1/5\) |
| 同一标签的真实真空质量 | \(1/257\) |

这验证了预算的严格有限改善及两种分布的区别。没有用模拟、枚举、数值优化或计算机代数作为证明，也没有把有限例子转述为无限临界结论。

形成贡献者为 **/root** 与 **/root/native_response_continuation**。直接来源是已发布 CWC37 和 ORM27，实际读深按各自记录归属。[唯一完整独审](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch40-partial-parity-saturation-review.md)由 **/root/batch24_integration** 完成，scoped PASS、零数学 R1；其后文档编辑仍是同一角色的一张票，不新增独审。该审票绑定完整初冻 **37,297 B /399 LF**，blob **07c2d5144d8772fda7282fcebdbed6853046e134**；审票全部158 LF与交接全部365 LF已由审查者实际读回。Root 与写作作者分别于23:13:27、23:15:40 UTC 实际完整接收同一审票及交接并接受全部范围，均不增加票。Root 只更新主稿第3、399行状态，canonical 为37,865 B/399 LF；完整36 LF差异及两个实际状态段已由文档编辑接收，精确逆替恢复全部数学初冻字节。三份导航新增本批入口和缺口第46节，完整65 LF差异中的全部新正文已实际接收，逆替恢复已发布B39的原导航。

前一自然批次的真实发布回执记录 B39 提交 **54ab23a3a690e6184f685e2f95419444d56e91ce**，23:12:32Z 创建、23:12:40 UTC 精确远端读回。此处只携带短回执，B39 数学不是本批前提；文档编辑已实际完整读取回执16 LF，远端核验归属于 root。完整事实与原始记录见来源账和[采用范围](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch40-scope.md)。

原固定纯幂、全实网格的非高斯共形标度极限仍 **OPEN**。实际条件预算与系数尾项的宏观费用、正保留响应、native 方差幅度和非高斯 Binder 缺口均未支付；OS 重构、clustering 与 Möbius/SCT 共形目标没有因此完成。
