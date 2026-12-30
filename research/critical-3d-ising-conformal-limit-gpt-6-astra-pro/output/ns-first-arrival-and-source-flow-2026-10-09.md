# P41：实际活动池的首次到达展开与源流匹配费用

Ising 3.3.1，2026-10-09 UTC。本批接续 P40 的直接平均费用计算。目标仍是原始三维临界最近邻 Ising 模型的非高斯共形标度极限；固定纯幂指数和幅度、全实网格唯一场及混合矩、最终场非高斯、完整 OS／欧氏／聚簇结构、完整共形协变 O1–O5 均未完成。

完整的新独立非作者审阅已通过其明确的有界结论：FT247／台账238 LF、RI246／台账316 LF 均全读，新审稿250 LF、JSON1128 LF，包含25组解析检查，未要求数学修订。Root 也全文读取两稿、两份台账及完整新审稿，属于作者侧，不计独立票。此 PASS 不包含尚未支付的实际平均上界。

本批只读基线为 main [c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff](https://github.com/TheorySwampland/ising-model/commit/c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff)。入库前再次核对 main [96ba7624f113684ccb593facf70e3261f019304d](https://github.com/TheorySwampland/ising-model/commit/96ba7624f113684ccb593facf70e3261f019304d)，本 unit 的1,340个 canonical 文件仍与 P40 回执精确一致；相对该回执，其他 unit 已有431项文件变化。本批实际发布仍从届时最新实际 parent 接续，只更新本 unit，保留并发变化，不假定旧会话有未发布成果。

## 1. 本批采用的两个精确展开

P40 的[试验费用与源命中计算](ns-original-trial-and-source-costs-2026-10-09.md)留下两个实际平均：原完成律上的终端协方差费用，以及原前缀律中最后一个逆源因子。本批继续直接处理这两个对象，原始 NS 规则、Gaussian 全源、CR 停时、完成损失和原 \(n_A\) 均不变。

活动池方向采用真正的 Ising 奇偶展开，将全部源响应送到整个实际 \(D_\beta\)。源信息方向将原第一色剩余流放回联合表示，核对归一化及匹配前缀的真实概率费用。辅助流和辅助路径都只是精确展开，不能替代原实验或成为新的参考律。

采用范围见[完整独立审阅](../work/review-p41-first-arrival-and-source-flow.md)、[审阅台账](../input/peer-audits/p41-proof-review.json)和[来源总台账](../input/sources/p41-first-arrival-and-source-flow.json)。各 unit 的地位和原有来源署名不变。

## 2. 整个实际活动池确实可达

[FT 正文](../work/ns-first-arrival-response-transport.md)保留原始完整记录 \(\beta\)、其律 \(\mu\)、实际剩余图 \(H_\beta=G\setminus F_\beta\)，以及
\[
D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap[A_\beta\cup V(F_\beta)].
\]

当 \(F_\beta\ne\varnothing\) 时，每个非平凡剩余连通分量都必须碰到 \(D_\beta\)。否则该分量的每个顶点都不接触已删边，其所有原始邻点也都属于该分量；原立方格的连通性就会迫使该分量是整个晶格、\(F_\beta\) 为空。孤立点按 \(D_\beta\) 的原定义排除。

这给出实际可达性，却不给首次到达权重的统一下界。FT 不再只选 P40 的单条保证射线，而是把全部实际活动顶点保留在试验中。

## 3. 正确的 Ising 首次到达核包含进一步删边

先在有限自由零场铁磁图 \(H\) 上固定一个非空 \(D\)。从 \(x\notin D\) 开始，单色奇线头按确定顺序逐边查询：偶回答留在原位，奇回答沿该边移动；每条已查边从未读图删除，首次进入 \(D\) 时停止。

对源为 \(x\triangle y\)、\(y\in D\) 的每个奇偶配置，未到达时的未读源是“当前头 \(\triangle y\)”，因此头总有未读奇边，有限图上必到达 \(D\)。查询规则在到达之前不使用 \(y\)，所以同一前缀集合可用于全部 \(y\in D\)。

若 \(\gamma\) 是一个首次到达前缀，\(z_\gamma\) 是到达点，\(F_\gamma\) 是其已查边，则奇偶配分严格分解为
\[
\boxed{
G_H(x,y)=\sum_{\gamma:x\leadsto D}
c_H(\gamma)G_{H\setminus F_\gamma}(z_\gamma,y),
}
\]
\[
c_H(\gamma)=
\left(\prod_{e\in F_\gamma}t_e^{\eta_\gamma(e)}\right)
\frac{\mathcal Z_{H\setminus F_\gamma}(\varnothing)}
{\mathcal Z_H(\varnothing)}\ge0.
\]
这里 \(\mathcal Z\) 是高温奇偶配分函数，完整的终止源配分由后面的 \(G_{H\setminus F_\gamma}\) 恢复。到达系数不被假定为行和一的概率核。

GKS 只能把继续协方差 \(G_{H\setminus F_\gamma}\) 向上界为 \(G_H\)。把它们直接写成相等，会漏掉本次必须保留的费用。

## 4. 全源汇流的精确投影误差

记
\[
a_H^D(x,z)=\sum_{\gamma:z_\gamma=z}c_H(\gamma)
\quad(x\notin D),
\qquad a_H^D(x,z)=\mathbf1_{\{x=z\}}\quad(x\in D).
\]
以 \(y=z\) 使用首次到达公式，并保留末点为 \(z\) 的非负项，得
\[
0\le a_H^D(x,z)\le G_H(x,z).
\]
于是完整 Gaussian 源可以汇到每个活动顶点：
\[
\alpha_z=w_z+\sum_{x\notin D}w_xa_H^D(x,z),
\qquad m_z=\sum_xw_xG_H(x,z),
\]
\[
\boxed{0<w_D\le\alpha\le m_D\le G_{H,D,D}\alpha.}
\]

令 \(d=G_{H,D,D}\alpha-m_D\)。它的每一项都有精确表示：
\[
d_y=
\sum_{x\notin D}w_x\sum_{\gamma:x\leadsto D}c_H(\gamma)
\bigl[G_H(z_\gamma,y)-G_{H\setminus F_\gamma}(z_\gamma,y)\bigr]
\ge0.
\]
到达点恰为 \(y\) 的对角项为零；其他到达点的协方差变化仍在公式中，汇入全部活动点不会自动将它们抵消。

将 \(F_\gamma\) 按真实辅助查询顺序逐边删除，令 \(H_r=H\setminus\{e_1,\ldots,e_r\}\)、\(e_r=u_rv_r\)，FT14 进一步给出
\[
G_H(z,y)-G_{H\setminus F_\gamma}(z,y)
=\sum_r\frac{t_{e_r}}{1+t_{e_r}G_{H_r}(u_r,v_r)}
\operatorname{Cov}_{H_r}
(\sigma_z\sigma_y,\sigma_{u_r}\sigma_{v_r}).
\]
这是实际更深剩余图上的非负四自旋协方差和式。它没有使用高斯场的马尔可夫性质，也不是自由删边与自旋条件化之间的等同。

## 5. 全活动池试验的真实费用仍须保留

在实际终止记录上，记
\[
s_\beta=\alpha^\mathsf Tm,
\qquad r_\beta=\alpha^\mathsf Td\ge0.
\]
合法非负奇块 \(M_\alpha\) 的重叠和能量精确为
\[
C_{H_\beta}(w,\alpha)=s_\beta,
\qquad V_{H_\beta}(\alpha)=s_\beta+r_\beta.
\]
同时
\[
\langle(M_w-M_\alpha)\sigma_y\rangle_{H_\beta}=-d_y.
\]
所以这条流恰在 \(d=0\) 时才是协方差投影；没有由回归逆矩阵公式推断系数非负。

将系数归一化为 \(\widehat a=\sqrt{V_R}\alpha/s_\beta\) 后，重叠为 \(\sqrt{V_R}\)，而
\[
C_\beta=\frac{V_R(s_\beta+r_\beta)}{s_\beta^2},
\qquad
Y_\beta=\frac{s_\beta^2}{V_R(s_\beta+r_\beta)}\le q_\beta\le1.
\]
能量中的 \(r_\beta\) 不能在捕获下界中丢弃。

本试验在固定 \(\beta\) 后与保留的目标／失配标签无关。FT16 明写其实际 \(h_\beta=L_k-L_{k+1}\) 条件表示及 \(1/j_\beta\)；只有标签无关的内部平均可以取消 \(j_\beta\)。外层原完成密度始终保留：
\[
b_R=\int j_\beta\frac{s_\beta^2}{V_R(s_\beta+r_\beta)}\,d\mu,
\qquad
\overline C_R=V_R\int_{j_\beta>0}
j_\beta\frac{s_\beta+r_\beta}{s_\beta^2}\,d\mu.
\]

尝试使用 OC 的原删边损失来支付 \(r_\beta\)，尚未完成对象之间的联系：FT 的边位于 \(H_\beta\) 内，权重为 \(c_{H_\beta}(\gamma)\)，图为进一步删除辅助前缀的图；它们与原 NS 的查询边、回答损失及前缀核不同。原始平均中没有已证明的恒等式将二者相接。

在固定实际记录和固定辅助前缀后，配分比的局部自旋表示、既有有限源分量局部化和有限删除正概率条件化给出临界通过。每个 \(a(x,z)\le G_H(x,z)\le1\)，使固定 \(R\) 的全部 Gaussian 源按 \(\ell^1\) 恢复；无界费用平均直接作为非负积分定义，没有用有界分数替它做支配收敛。

## 6. 原第一色与平移源流的联合表示

[RI 正文](../work/ns-original-current-reinsertion.md)在原始四标签 \((a,b,x,y)\) 条件下，增加一条独立、源为 \(a\triangle b\triangle x\triangle y\) 的整数流 \(n^\sharp\)。原来的两条流、查询顺序和停止规则均不改变。联合律记为 \(P^\star\)，其原实验边缘精确等于 \(P\)。

令 \(g_0=G_G(a,b)\)、\(G_0=G_G(x,y)\)、\(g_4=g_G(ab\triangle xy)\)。有限图上，三流的完整密度含
\[
\frac{w_aw_bw_xw_y}{V_R^2}\,
\frac{G_0}{g_4}\,
\frac{\omega_G(n_1)\omega_G(n_2)\omega_G(n^\sharp)}
{Z_\varnothing(G)^3}.
\]
对各自的源约束求和，恢复原始四标签概率 \(w_aw_bw_xw_y g_0G_0/V_R^2\)。额外流的 \(g_4\) 正规化和原目标因子各在其正确位置保留。

在原始前缀 \(\beta_k\) 上，若额外流的所有此前奇偶回答都与原第一色相同，则三条剩余流条件独立，其源为
\[
(S_1,S_2,S_1\triangle xy).
\]
三个剩余源正规化 \(s=g_H(S_1)\)、\(s_2=g_H(S_2)\)、\(s'=g_H(S_1\triangle xy)\) 全部保留。这个条件乘积律不能赋给尚未条件于匹配的额外流。

对原第一色和额外流的总流，在固定整数副本分配中沿环翻色，非桥部分的有符号奇偶差逐项抵消。因此，若 \(B_k\) 表示当前查询边在该总流支持中是分离 \(x,y\) 的桥，则
\[
q_k-p_k=E\bigl[(\eta_k^\sharp-\eta_k)\mathbf1_{B_k}\bigr]
=b_k^+-b_k^-,
\qquad v_k=|b_k^+-b_k^-|.
\]
绝对值仍在每个原前缀和目标的条件期望外，不能移到全历史平均之后，也不能替换成全部桥概率。

颜色重分配对应的总流律也有明确的条件：
\[
dP_H^{S_1,S_1\triangle xy}(N)
=\frac{G_H(x,y)}{s\,s'}\,
\mathbf1_{F_{S_1}(N)}\,dP_H^{xy,\varnothing}(N),
\]
\[
P_H^{xy,\varnothing}(F_{S_1})=\frac{s\,s'}{G_H(x,y)}.
\]
这里 \(F_{S_1}\) 是总流每个连通分量中的源可行性事件。故该表示仍含条件化和两源正规化，不能直接当成 SP 的未条件化终止目标流。

将两个桥方向的源命中部分与 P40 SG 的外部双真空因子逐项匹配，RI5 精确得到
\[
\Xi_k=(s'/s)b_k^{\rm hit},
\qquad
\mathcal X_R(z)=E_P\sum_{k<\nu}z_kR_kb_k^{\rm hit}.
\]
RI6 还保留被取绝对值丢掉的桥方向抵消质量；没有从一个有符号期望直接推出全部正桥质量的上界。

### 一次事件仍带有匹配费用

令 \(M_k\) 表示额外流此前始终匹配原第一色，\(Q_k=P^\star(M_k\mid U,\beta_k)\)。若 \(p_{j,\eta},q_{j,\eta}\) 是两个第一色答案概率，则
\[
Q_k=\prod_{j<k}q_{j,\eta_{1,j}},
\qquad
W_k^{\rm match}=\prod_{j<k}
\frac1{\max(p_{j,\eta_{1,j}},q_{j,\eta_{1,j}})},
\]
\[
\boxed{L_k=\mathbf1_A\xi Q_kW_k^{\rm match}.}
\]
这恰是独立流匹配与 FD 共同存活核之间的校正；原第二色被两者共用，不额外贡献一次匹配因子。

设 \(\kappa\) 是额外流首次与原第一色不匹配的查询索引，\(f_k\) 保留原来的可预测限制。匹配中的桥边必使两色下一次奇偶回答相反，所以 SG 的共同存活余项精确等于
\[
\boxed{
\mathcal X_R((L/R)f)
=E_{P^\star}\!left[
\mathbf1_A\xi W_\kappa^{\rm match}f_\kappa
\mathbf1_{\{\kappa<\nu\}}\mathbf1_{B_\kappa}
\mathbf1_{H_\kappa^{\rm hit}}
\right].
}
\]
虽然每个实现至多贡献一次事件，事件权重 \(\xi W_\kappa^{\rm match}\) 没有被统一控制，因此右侧仍可能是无穷的非负积分。该事件是联合流的标记，不是新的原始 stopping test。

### 超鞅只重现净损失，未支付全部增长

在只揭示已查询奇偶值的联合过滤下，取停止后的
\[
Y_k=\mathbf1_A\xi\mathbf1_{M_{k\wedge\nu}}
W_{k\wedge\nu}^{\rm match}.
\]
直接条件计算给
\[
E[Y_k\mid\text{完整原始记录}]=L_{k\wedge\nu},
\qquad
E[Y_{k+1}\mid\mathcal G_k]
=Y_k(1-\mathbf1_{\{k<\nu\}}v_k).
\]
这确实是非负超鞅。其一致可积性另由原始 \(\nu<\infty\)、逐记录稳定及 \(L_{k\wedge\nu}\le\mathbf1_A\xi\in L^1(P)\) 证明；不是由“非负超鞅”四字直接推出。

但是，完整跳变计算给出的付款仅是已有的净失配质量。令
\[
a_k^{\rm ind}=p_{k,0}q_{k,1}+p_{k,1}q_{k,0}.
\]
第一次不匹配的全部加权质量满足
\[
\boxed{
K_f=\mathfrak D_A(f)+T_f,
\qquad
T_f=E_P\sum_{k<\nu}L_kf_k\,
2\min(p_{k,0}q_{k,1},p_{k,1}q_{k,0})\ge0.
}
\]
其中 \(\mathcal X_R((L/R)f)\le K_f\)。当 \(f=1\) 时，\(T_f\) 精确是匹配步骤造成的预期总向上变化；对一般 \(f\)，公式保留每一步的原 mask，不声称另一个带权望远镜。

FD 控制净损失 \(\mathfrak D_A(f)\le3\)，没有控制 \(T_f\) 或更精确的桥限制跳前期望。在观察到不匹配后的时刻使用可选停止，只会看到被杀后的值零，不能借此抹掉所选的跳前权重。

最后，在 \(A\) 上该权重本身满足
\[
W_k^{\rm match}
=\frac{g_0G_0L_k}
{t^{|O_{1,k}|}\zeta_{F_k}\,g_{H_k}(S_{1,k}\triangle xy)}.
\]
最后一个平移源逆因子被准确移进了匹配校正，尚未被支付。这次推导没有得到比 SG18 更强的可用消失上界，也没有新增完整 KL 或正能量捕获结果。

临界联合律直接由条件于原标签的规范化固定源流构造。只使用每个有关双流支持分量有限及完整有限根记录的通过；没有声称三条流的总并集也全部分量有限。随后在实际临界律中用条件期望和非负求和建立 RI10–13，不把原停止 mask 直接穿过弱收敛。

## 7. 本批结论与下一笔实际费用

两次直接尝试都保留了原始平均，并找到了比先前形式更明确的误差对象。FT 给出全活动池的真正首次到达展开，误差是进一步删边后的协方差损失；RI 将源命中余项放回原流联合实验，误差是独立匹配到共同存活的跳前校正及相应非负增长。两者都还没有得到所需的统一平均上界。

继续原 NS 路线时，费用必须在这些真实权重和真实剩余图上支付。对 RI，较精确的对象是 RI10 的桥限制期望及 RI6 中两种桥方向的抵消；单独扩大到所有不匹配的 \(K_f\) 会增加未控的 \(T_f\)。对 FT，需要控制真正的 \(s_\beta,r_\beta\) 原完成平均；可达性、源响应的上界或未证明的逆矩阵正性均不足以给出正分数。上述是已完成计算所留下的明确缺口，不是新增加的假设定理菜单。

还进行了一次有界的现成来源核查：Lauritzen–Uhler–Zwiernik [v1 的 Proposition 5.3](https://arxiv.org/pdf/1905.00516v1)证明的是零场铁磁 cycle 的逆协方差符号，其证明使用两点分隔结构；本任务没有证明实际 \(H_\beta,D_\beta\) 具有该结构。[v3](https://arxiv.org/html/1905.00516v3)中 Gaussian 的逆协方差条件与 Ising 的相互作用参数条件也保持区分。本轮没有取得可用于任意实际剩余图的符号定理，没有采用这个 cycle 特例，也没有据此否证一般零场命题。该来源核查不属于 FT／RI 新证明的前提。

固定 \(L\)、原始未条件化平面参考 \(q\)、未归一化稠密子测度、含 overflow 的细计数 KL，以及外体积、\(R\)、\(L\) 的次序仍保持不变。这一 challenger 本批没有新增付款；没有创建第三条活动路线。

### 有界复核后停止的两个探索

上述两稿冻结后，又各做了一次直接针对剩余费用的有界核查。它们作为作者探索原样封存在来源总台账中，**没有纳入 FT／RI 的独立审阅和新采用结论**，没有为它们单独新增自然批次。

原流方向测试了固定总流上的最短路径副本换色。正确的整体边缘和路径在未被查询命中前的稳定性，仍没有给出原在线共同核：条件于此前避开所选路径，会留下存活条件化；转回原来的 `L` 平均仍需校正因子及零存活部分的处理。检查点明确保留这些量，没有将另一个耦合的首次路径命中算成原桥费用已付。

唯一 challenger 方向测试了既有 mixed-source contact tail 能否控制 SM11 的同一支持混合积。源移动后仍留下固定整数计数下的第二个源似然条件均值；已有一次加权尾界、straight-support 或低分支矩界没有给出本次所需的 dense 条件混合积和去截断控制。粗 bin 的正规化界也没有消去整数参考概率或 overflow 内部的条件 KL。该尝试到这里停止，原参考 `q`、未归一化子测度与次序不变。这些有界检查没有新增付款，也不是对原始临界模型的否证。

最后只读核对了 main `96ba7624f113684ccb593facf70e3261f019304d` 中 Ising 3.3.4 的[batch-31 导航报告](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-31.md)。其接近结果仍保留源平方、历史折扣或非最大共同核的幸存密度；报告 §15 继续列出无折扣长历史费用的缺口。Root 实际选读该报告 LF116–244、380–411 及 ENTRY LF1–15；受托者的五份导航选段、准确版本和未读的 BK／PV 底稿身份另存台账。没有将报告层声明算作新的完整证明采用，也没有假定另行审稿中的后继工作已完成。该旧报告中 OT 的作者阶段文字按时间理解，本 unit 的后续 P40 独审和发布另有记录，peer 原文不改。

## 8. 审阅、来源和发布核验

作者的完整读取与新独立审阅分别记录，冻结作者稿中较早的 pending 阶段文字不被重写。现有来源的假设、主文实际读取范围及没有重新证明的依赖保持明确。哈希、结构检查和不可变回读只验证版本与发布，不代替数学证明。

结构检查已通过：1,349 个 canonical 文件、128 条当前记录、266 个 claims、66 个 sources；863 个当前依赖路径、858 个 blob pins、3,202 个 Markdown 本地链接、13 个负控制及10组／46个恢复成员均通过。它验证声明结构、链接、pins 和恢复字节，不认证数学证明或依赖声明完整性。

### 已发生的内容提交与完整回读

内容提交 [0509fb0011fe779dcb2dad24a3ed54d0aad4c737](https://github.com/TheorySwampland/ising-model/commit/0509fb0011fe779dcb2dad24a3ed54d0aad4c737) 已于 2026-10-09T05:58:05Z 使用最新实际 parent 96ba7624f113684ccb593facf70e3261f019304d、expected-head 和 force:false 成功更新远端 main；tree 为 b1ef1584807879d8b004e1b1c45d6200964c9636。随后于 2026-10-09 05:58:37 UTC 完成不可变回读。

14 个变更文件的正文与 blob 全部精确匹配；新增9个，零删除，零范围外变化。完整父子 tree 的 SHA、type、mode 已逐项核对，差异精确限于本 unit 与必要祖先 tree。内容 parent 保留 P40 回执之后其他 unit 的 431 项文件变化。新 own subtree 为 d5df75fc6194cf24ff4a840220e1e1fbbc8331ae，1,349 个 canonical 文件重打包差异为零。

当前回执只登记已经发生的内容发布和核验，其自身承载提交与后续回读在实际发生后另记，不预填未来 hash。见[机器回执](ns-first-arrival-and-source-flow-2026-10-09.json)。完整独立审阅仅覆盖本批有界结果，原始 O1–O5 仍全部开放。

