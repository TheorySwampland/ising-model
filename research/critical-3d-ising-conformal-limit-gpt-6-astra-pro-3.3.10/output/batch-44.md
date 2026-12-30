# 第四十四批：完整切口恢复、正端点对响应测度与真实预算

Unit **Ising 3.3.10**；日期：2026-10-13 UTC。

## 1. 本批结论及原问题的位置

本批采用[完整主稿 CFR1–40](../work/critical-full-cut-restoration.md)：把任意固定有限孔洞的全部原切口边逐条恢复，得到真实协方差增量的精确总和；再把有限孔洞窗口极限与原普通 RI 障碍下的正端点对 Stieltjes 响应测度联系起来。设 \(\mathsf F_w(u)=\mathcal I_w(u)/V_w\) 是真正的归一化累计保留响应，\(\bar d_w(u)\) 是真正的无限删点保留对损失，则
\[
 e^{-2u/\gamma}\mathsf F_w(u)\le \bar d_w(u)\le\mathsf F_w(u).
\]
这是 CFR29–35 的乘法比较。即使响应比 \(u\) 小得多，比较仍保持其相对大小；响应为零时，两侧同时为零，不需要作零分母除法。

对原完整 Gaussian \(w_R\)、原方差 \(V_R\) 和所有实数 \(R\to\infty\)，在规定的 \(u_R\to0\)，特别是 \(u_R=\alpha/R\) 下，真实窗口极限、真实累计响应、期望外的窗口上确界及总归一化删点损失具有相同的 liminf/limsup。**它们具有正宏观下界这件事仍未证明。** 本批给出响应路线中不同真实预算之间的精确关系，没有完成原始“三维临界 Ising 模型的非高斯共形标度极限”问题。

[唯一完整独审](../msg/batch44-critical-full-cut-restoration-review.md)覆盖主稿全部481行、CFR1–40及所有无编号证明、校准、来源和法则边界，结论为 **scoped PASS，0项数学 R1**。root与可用恢复形成作者均已实际全文接收并接受审票及交接；root还全文接收了恢复作者回执。原写作会话因工具故障不可用，没有虚构其最终版本或审票接收。形成、恢复、作者接收和本次文档整合均增加零独审票，总数仍为一票。

主稿的数学状态已采用。root 已实际完整接收冻结报告、采用范围和全部文档交接，并完整接收来源账的外层正文及其九份此前已全文读取原记录的确切组成；本次仅作可逆的接收状态更新。第44批远端发布仍待实际执行，不预填完成。

## 2. 原模型、完整源与真实保留对损失

本批原模型始终是 \(\mathbb Z^3\) 上零场、最近邻、全部原边耦合为 \(\beta_c\) 的 Ising 模型。写 \(G^I(x,y)\) 为原自由态相关，
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 V_R=E_{\beta_c}^{\rm f}\Big(\sum_xw_R(x)\sigma_x\Big)^2,\qquad R\ge1\ \text{为实数}.
\]
证明也适用于每个固定非零、非负可和源 \(w\)。源截断只用于证明极限，最终量保留整个 \(w_R\) 和原 \(V_R\)，不假定方差幅度下界。

给定有限孔洞 \(S\)，令 \(D\) 为完整诱导补域。所有源对都按有序对计数。CFR1把总删点损失分为至少一个端点被删除的 touching 项与保留对响应
\[
 d_S(w)=\sum_{x,y\in D}w_xw_y\{G^I(x,y)-G_D(x,y)\}\ge0.
\]
对角项出现在端点删除费用中；端点仍保留时，其相关变化严格为零。每个 \(G_D\) 都是在确定该真实域后取其规范自由态，不是将原 Ising 样本条件于一次障碍实现。

普通探针采用每条有向最近邻边速率为一的 Green 核 \(g=(-\Delta)^{-1}\)，令 \(\gamma=g(0)>0\)。其障碍 \(\mathcal O^u\) 满足
\[
 P(\mathcal O^u\cap B=\varnothing)=e^{-u\operatorname{cap}_g(B)},\qquad
 c_{xy}=\operatorname{cap}_g\{x,y\}
       =\frac{2}{\gamma+g(x-y)}\in[1/\gamma,2/\gamma].
\]
重复端点对应 \(c_{xx}=1/\gamma\)。CFR20保留了这一精确归一化；普通核 \(g\) 与 Ising 相关核 \(G^I\) 不混用。实际有限外通量及二元窗口极限来自[NCO的明确接口][NCO]。

## 3. 完整恢复必须保留每一步的真实正常化

先在有限图证明下面的单边关系，再由CFR14的固定孔洞极限用于原临界规范自由态。固定孔洞时，保留 \(S\) 与 \(D\) 内部的全部原边。设 \(E\) 是所有实际切口边，\(H_A\) 只恢复其中 \(A\subseteq E\)。对待恢复原边 \(e=pa\)，\(p\in S,a\in D\)，写 \(t_e=\tanh J_e\)，并在整个恢复过程中固定 \(X_D=\sum_{x\in D}w_x\sigma_x\)。CFR2–4给出
\[
 \delta_e(A)
 =\frac{t_e\operatorname{Cov}_{H_A}(X_D^2,\sigma_p\sigma_a)}
        {1+t_eG_{H_A}(p,a)}
 =\frac{t_e\operatorname{Cov}_{H_{A\cup\{e\}}}(X_D^2,\sigma_p\sigma_a)}
        {1-t_eG_{H_{A\cup\{e\}}}(p,a)}.
\]
证明直接使用单边 Boltzmann 因子的密度变化。余弦双曲因子消去，显示的标量分母留下；恢复前后的协方差分别配各自的分母。GKS保证每个实际增量非负。

对任意完整排列 \(\pi=(e_1,\ldots,e_m)\)，令 \(A_j=\{e_1,\ldots,e_j\}\)。初始图是完整内部 \(S,D\) 模型的乘积，最终图恰为原图，所以
\[
 d_S(w)=\sum_{j=1}^m\delta_{e_j}(A_{j-1}).
\]
CFR5是逐项在实际更新图上计算的等式。对所有排列平均，指定边的前驱集 \(A\) 权重恰为 \(1/[m\binom{m-1}{|A|}]\)。再以独立辅助参数 \(\theta\) 随机恢复切口边，对有限多项式求导和积分，会得到同一平均恒等式；这个辅助 Bernoulli 参数不改变物理障碍法则。

把指定边放在最后并丢弃其余非负增量，得到
\[
 d_S(w)\ge\max_e\delta_e(E\setminus\{e\})
          \ge\frac1m\sum_e\delta_e(E\setminus\{e\}).
\]
CFR9用偶数长度、交替 \(S/D\) 的有限真实 Ising 路径校准这一 \(1/m\) 费用：只在两端放单位源时，任何末边增量都等于完整响应 \(2(\tanh\beta)^m\)。因此单靠该有限代数不能去掉 \(1/m\)。该例的图和源已明确，不被当作原全空间 Gaussian 平均估计的反例。

## 4. 严格局部下界能支付什么

CFR10利用一条已经保留的真实边 \(pb\)。先删除它，在该图中设 \(c=G_0(p,b)\)、\(z=G_0(p,a)\)、\(v=G_0(b,a)\)。GKS给 \(c\ge zv\)，真实度数至多六给 \(z,v\le r=\tanh(6\beta_c)<1\)。恢复该边后，所需三点 minor 的分子为
\[
 (1+t^2)(c-zv)+t(1+c^2-z^2-v^2),\qquad t=\tanh\beta_c,
\]
从而 minor 至少为 \(t(1-r^2)^2/(1+t)^2\)。三个位置互异、该边已以正耦合保留、物理度数有界，都是这里的实际条件。

对每个孔洞顶点 \(p\)，先恢复一条选定 anchor 边，再恢复该点其余切口边，给出同时合法的完整顺序。保留两项有序源对，随后对 anchor 选择平均，得到 CFR13：
\[
 d_S(w)\ge L_S(w)
 =c_\star\sum_{\substack{p\in S\\k_p>0}}
 \frac{\big(\sum_{a\in B_p}w_a\big)^2-\sum_{a\in B_p}w_a^2}{k_p},
 \quad
 c_\star=\frac{2t^2(1-r^2)^2}{(1+t)^3}.
\]
这里 \(B_p\) 是 \(p\) 的保留邻点集，\(k_p=|B_p|\)，\(k_p=0,1\) 的项为零。

在普通 RI 下，对任何几乎必然有限的 \(S\subseteq\mathcal O^u\)，单点占据概率与 \(V_w\ge\sum_xw_x^2\) 进一步给出 CFR36：
\[
 0\le\frac{E L_S(w)}{V_w}
 \le6c_\star(1-e^{-u/\gamma})\le6c_\star u/\gamma.
\]
这控制的是已经证明的这个局部下界自身的规模。完整响应可以包含其余真实协方差增量；上述式子没有把它们上界为 \(O(u)\)，也没有支付宏观正预算。

## 5. MP130的来源归属和本批实际延伸

[Ising 3.3.2 的 MP130][MP]提供有限多端口的共同正常化和交替环估计。该有限结果的信用完整保留。本批从[有限 switching 的正式接口][AD]重构 raw labelled Wick 界：不同源标签先用连接事件的并集界归纳，重复物理标签则先配对两个相同标签，利用 \(G(x,x)=1\)。没有引入 Defect 中更强的正常化时钟断言。

对于有限实际切口列表，CFR16将完整边因子在内部 \(S\) 上求期望，得到 \(M_t\)，真正的 \(D\) 边缘密度为 \(M_t/\mathfrak D(t)\)，其中 \(\mathfrak D(t)=E_D M_t\ge1\)。完整协方差展开允许共同保留二指标项
\[
 N_2(t;w)=\sum_{i<j}t_it_jG_S(p_i,p_j)
             \operatorname{Cov}_D(X_D^2,\sigma_{a_i}\sigma_{a_j}),
 \qquad d_S(w)\ge \frac{N_2(t;w)}{\mathfrak D(t)}.
\]
共同分母属于整项之和，不能逐项撤去。相同外端点的二指标协方差恰为零。

对零指标对角、非对角项分别为
\(A_{ij}=\sqrt{t_it_j}G_S(p_i,p_j)\)、
\(B_{ij}=\sqrt{t_it_j}G_D(a_i,a_j)\) 的两个矩阵，raw Wick 配对形成交替环。长度 \(2k\) 的环在迹中恰计 \(2k\) 次，丢弃环之间的相容约束只增加非负权重，因此
\[
 \mathfrak D(t)\le e^{\mathscr L(t)},\qquad
 \mathscr L(t)=\frac12\sum_{k\ge1}\frac{\operatorname{Tr}((AB)^k)}k,
 \quad \rho(AB)<1.
\]
两个矩阵不必为 PSD。对合法基础传输 \(0\le q_i\le\tanh J_{e_i}\)，按
\(\gamma_S=(1+\rho(A_0B_0))^{-1/2}\) 同比例降低传输，得到合法减弱耦合和严格小于一的半径，给出 CFR19 的具体证书
\[
 c_{\rm MP}(S;w)=\gamma_S^2e^{-\mathscr L(\gamma_Sq)}N_2(q;w)\le d_S(w).
\]

本批新增的延伸是：在原 \(\beta_c\)，固定有限孔洞、固定有限切口列表与完整可和源，先传递局部自由态矩及源尾，再用谱半径连续性和最终统一小于一的半径传递整个环级数。该结论没有给随尺度增长的孔洞的一致速率或有利出现概率。保留域四阶 cumulant 使产品势项成为联合协方差的上界；本批没有把这个上界改作所需下界。

## 6. 有限孔洞窗口真正收敛到什么

令 \(J_N=[-N,N]^3\cap\mathbb Z^3\)、\(S_N=\mathcal O^u\cap J_N\)、\(D_N=\mathbb Z^3\setminus S_N\)。每个 \(S_N\) 先按固定有限孔洞完成全部切口恢复。随后才在固定完整源 \(w\) 和固定 \(u\) 下令 \(N\to\infty\)。

[ORM14–15][ORM]使用原临界模型的定性零磁化输入[ADS][ADS]和有限单调热浴耦合，证明自由态方差的逼近误差对所有确定诱导域一致。误差只含原源尾以及 \(w_xm_N(x)\) 的可和加权；固定源下的支配收敛足够，没有临界指数或速率。因为 \(D_N\cap J_N=D^u\cap J_N\)，它支付 CFR22–24：
\[
 \bar d_w(u)=\lim_{N\to\infty}\frac{E d_{S_N}(w)}{V_w}
 =\frac1{V_w}E\sum_{x,y\in D^u}w_xw_y
                    \{G^I(x,y)-G_{D^u}(x,y)\}.
\]
有限窗口响应是两个分别增加的量之差；本批不假定这个差单调。

另定义 \(\mathcal C_w(u)=\sup_NE d_{S_N}(w)/V_w\)，上确界在期望外。实际端点避让给
\[
 L_w(u)=1-EV_w(D^u)/V_w=\tau_w(u)+\bar d_w(u),
 \quad
 \tau_w(u)=V_w^{-1}\sum_{x,y}w_xw_yG^I(x,y)(1-e^{-uc_{xy}}),
\]
\[
 \bar d_w(u)\le\mathcal C_w(u)\le L_w(u),\qquad
 0\le\tau_w(u)\le1-e^{-2u/\gamma}.
\]
真实极限与这个上确界是不同对象，CFR24–25保留两者的定义和各自比较方向。

## 7. 正端点对测度及精确 Stieltjes 表示

ORM的适用源类是每个非负非零可和源。它先积分实际有限状态生成元的保留响应，再取一致固定源极限，得到连续非降、从零开始的 \(\mathcal I_w\)。因此其 Stieltjes 测度为正且无原子；证明不要求它有密度。

对 \(x\ne y\)，将完整 ORM 用于 \(\delta_x+\delta_y\)，两个对角方差及对应的单点端点费用精确相消。写 \(A_{xy}(u)=E G_{D^u}(x,y)\)，域外端点按零延拓，CFR27给
\[
 I_{xy}(u)=G^I(x,y)-A_{xy}(u)-c_{xy}\int_0^uA_{xy}(v)\,dv
          =\tfrac12\mathcal I_{\delta_x+\delta_y}(u).
\]
所以 \(dI_{xy}\) 是真正的正测度；正性来自 ORM，而不是仅从几个差值的符号推测。规定 \(I_{xx}=0\)，与重复端点的确切公式一致。

真正静态保留对损失为 \(d_{xy}(u)=G^I(x,y)e^{-uc_{xy}}-A_{xy}(u)\)。代回上式后，完整指数项相消，得到
\[
 I_{xy}(u)=d_{xy}(u)+c_{xy}\int_0^u d_{xy}(v)\,dv,\qquad
 d_{xy}(u)=\int_{(0,u]}e^{-c_{xy}(u-s)}\,dI_{xy}(s).
\]
第二式用连续 BV 乘积法则证明，保留可能的奇异连续响应部分。端点避让概率为 \(e^{-uc_{xy}}>0\)，所以
\[
 G^I(x,y)-E[G_{D^u}(x,y)\mid x,y\in D^u]
    =e^{uc_{xy}}d_{xy}(u)
    =\int_{(0,u]}e^{sc_{xy}}\,dI_{xy}(s)
\]
非负且非降。它条件于障碍避让端点，未对原自旋场施加端点条件。

完整源的绝对可和界和正测度 Tonelli 给出 CFR30：
\[
 \mathcal I_w=\sum_{x,y}w_xw_yI_{xy},\qquad
 d\mathcal I_w=\sum_{x,y}w_xw_y\,dI_{xy}.
\]
实际两点容量的上下界遂给
\[
 \int_{(0,u]}e^{-2(u-s)/\gamma}\,d\mathsf F_w(s)
 \le\bar d_w(u)\le
 \int_{(0,u]}e^{-(u-s)/\gamma}\,d\mathsf F_w(s).
\]
本报告开头的乘法界随之成立。还得到 \(e^{2u/\gamma}\bar d_w(u)\) 非降，以及一个取值在 \([1/\gamma,2/\gamma]\) 的可测标量速率表示。没有据此声称未补偿的静态损失非降，或该商速率在零点连续。

上确界 \(\mathcal C_w\) 则仅有 CFR34 的另行比较
\[
 |\mathcal C_w(u)-\mathsf F_w(u)|\le\tau_w(u).
\]
真实极限的乘法上界不被赋予 \(\mathcal C_w\) 或一个减弱 MP 证书。

## 8. 真实随机流分布的边界

CFR37–40针对的是 MP130/OC126 使用的严格亚临界磁化率行
\[
 \lambda=V_R/\sum_xw_R(x),\quad
 \beta=\beta_c-s/(6\lambda)\in(0,\beta_c),\quad
 Q_\beta^\chi=\chi_\beta^{-1}\sum_yG_\beta(0,y)
                         P_\beta^{\varnothing,\,0\triangle y}.
\]
其根分量是完整正计数联合流分量，保留正偶数计数；它与本 unit 的临界 Gaussian 标记单流奇边分量法则不同。实际局部计数/固定亚临界分量接口保留[EFNR][EFNR]的来源和条件。

\(y=0\) 是权重恰为 \(1/\chi_\beta\) 的双 vacuum 通道。将每个 vacuum 的六条根入射边计数置零，实际流配分函数比至少 \(e^{-6\beta}\)，因此
\[
 Q_\beta^\chi(S=\{0\})\ge e^{-12\beta}/\chi_\beta>0.
\]
其余通道根部奇源条件迫使至少一个入射计数为正。固定根星形局部计数极限足以支付此排除，不需要假定无限路径连通性自动保留。

普通 RI 的根星形窗口不能只有孤立根点。于是与同一窗口上的 \(Q_\beta^\chi\) 比较，单点事件给出 TV 下界 \(e^{-12\beta}/\chi_\beta\) 及指定方向的绝对连续性失败。未条件化普通 RI 另有根占据事件给出的 \(e^{-u/\gamma}\) 下界；条件于根占据只在 \(u>0\) 有定义，不能保留这个第二下界。这里没有声称互相奇异，也没有排除另行支付误差的所有近似。

临界磁化率不可求和，不能令 \(s=0\) 来正常化上述概率。固定非负电荷时，
\(\operatorname{cap}_{G_{\beta_c},w}(S)\le\operatorname{cap}_{G_\beta,w}(S)\)；
因此不能仅靠该比较方向把亚临界容量正下界转成临界正下界。[OC126][OC]的实际 touching 桥只有一个势因子 \(F_0\)，没有自动补出联合响应所需的另一个因子。

## 9. 完整采用、来源与下一项未付条件

数学形成由 root、原写作作者和恢复形成作者分别按[初始来源及接收账](../input/batch44-source.json)中记录的贡献承担。独审者在完整冻结及 root 候选接收之后正式受邀；它此前虽已存在，却没有参与本批冻结前形成。完整审票不是只审若干公式的片段票。

采用后的主稿只在**第3、481行**改变状态；逆向替换这两行就精确回到独审初冻，另外479行完全相同。root和恢复作者都实际接收了完整167行审票及640行 handoff；恢复作者接收回执169行随后由 root 全文接收。原会话没有的接收不会补造。详细身份、来源范围和时序见[采用范围](../msg/review-batch44-scope.md)与[来源账](../input/batch44-source.json)。

来源账精确保留九份必要原串各一次。初始来源内部已有的 RF/PR 两份原文维持各一次，审票全文不再次嵌入，也不递归复制之前整批来源账。原串中的历史 pending 保持原样，后续实际接收和状态采用在外围记录。读取别人的账目不增加本人的原文阅读深度；精确身份校验也不代替实际正文阅读。

[第43批发布收据](publication-batch-43.json)记载 commit c542bdb9310c40ebef6f8e9f65702383b0ffc0a5、commit 时间00:53:59Z、root精确读回00:54:14 UTC。文档整合者实际接收该16行收据，没有重做远端审计；第43批数学不是本批新增前提。整合者已全文读回最终报告235行、范围84行以及整个来源序列化359行，并于01:34:42 UTC全文读回568行文档交接。root于01:37:49全文接收冻结报告与范围，于01:38:34完成整个文档交接、全部来源外层正文和每个原串的元数据接收；九份原记录此前均已实际全文读取，本次另核对逐字节相等。这是明确的组成接收，不声称 root 新一次逐字读完161706字节原始序列化。完整交接原文、真实接收记录及状态变更的精确逆向保留在来源账 root_documentation_reception；第44批发布仍待实际完成。

当前响应路线待证明的具体条件仍可写为
\[
 \exists\alpha>0:\quad
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
 \bar d_{w_R}(\alpha/R)>0.
\]
本批把它与同参数真实累计响应的正宏观条件等价联系起来；实际增量之和中超出已支付局部项的部分仍需定量下界。完整场收敛、全部混合矩、非高斯性、OS/clustering以及Möbius/特殊共形结论还需要各自的证明。原始问题保持 **OPEN**。

[MP]: https://github.com/TheorySwampland/ising-model/blob/0ebc499310b95e17fc3bb117d8ce2483e6ba3da4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/multiport-wick-loop-normalizer-and-response.md
[OC]: https://github.com/TheorySwampland/ising-model/blob/0ebc499310b95e17fc3bb117d8ce2483e6ba3da4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-current-energy-capacity-and-hitting-windows.md
[EFNR]: https://github.com/TheorySwampland/ising-model/blob/0ebc499310b95e17fc3bb117d8ce2483e6ba3da4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md
[ORM]: https://github.com/TheorySwampland/ising-model/blob/4903a290a54b0547c9d31fc6ddbceeede021ccf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/obstacle-response-measure.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[AD]: https://arxiv.org/html/1912.07973v4
[ADS]: https://arxiv.org/html/1311.1937v3

