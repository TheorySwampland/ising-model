# 完整独审：原 rooted 两电流律的统一三阶占据矩

Ising **3.3.9**；2026-10-12 UTC。指定审者：Lacia /root。本文是一张完整、非作者、非盲数学审票，最终绑定下表中的 QTM 主稿与作者冻结。**判定：PASS QTM1–25、全部未编号证明及其明确有限范围；0 必改数学问题，0 未解决阻塞，0 候选修补。** 一般小参数指数矩、实际完整 Gram 预算与原三维共形标度极限仍 OPEN。

## 1. 精确对象、实际全文阅读和角色

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| weighted-current-third-moment.md | 29,924 / 446 / 0 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c | d2c2d13b9574f837e7350e869320bfdd1e511b44 |
| weighted-current-third-moment-author-freeze.json | 9,120 / 166 / 0 | 45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de | 7c097fdb17801b8f475dbbe68586c9654bc9f690 |

两个对象位于 /workspace/scratch/8adc72944d9b/。收到作者冻结身份后，审者实际完整读取主稿 1–225、226–446 两段，均为无截断输出；随后完整读取作者冻结 166 LF。全部九节、所有 QTM 编号、未编号说明、来源与形成记录都已读到。实际重算两个对象及九个直接来源的 bytes、LF、CR、SHA256、Git blob，均与冻结表相同。阅读编号清单、收到摘要和计算文件身份均不替代正文阅读。

唯一新数学作者是 /root/source_split_review。审者分配原法则高矩问题，提供文献标题和 exact blob 导航，收到作者形成后的摘要；没有提供双迹、重复钉点符号、56 的收缩、根分母消去或任何修补，也没有编辑候选。审查中的以下重建均发生于冻结后。它是一次实际非作者、非盲审查。旧 GM/HM 作者、WPT 的既有审查和其他代理的方向交流不会增加本文票数；根节点后继采用与作者接收也不增票。

## 2. 通过的合同与覆盖表

结论使用零场、自由边界、有限非负 pair 耦合的任意有限 loopless 图；完整原源 \(w\ge0\)、有限率 \(q\ge0\) 满足 \(q_iF_i\le w_i\)，并保留正文已有的谱约束。被积量为原 sourced-plus-vacuum 完整根分量上的 \(S_C=\sum_{i\in C}q_i\)。根只要求 \(F_k>0\)，可以有 \(q_k=0\)。

| 覆盖 | 实际检查重点 | 处置 |
|---|---|---|
| QTM1–4、§1 | 原源和率；source-free 块；未加权根向量；逐项适配支付 \(\Theta_k/F_k\) | PASS |
| QTM5–7、§2 | ghost 有限 current 恒等式、完整彩色切换、重复根、全实场解析延拓、RP8 的独立重建 | PASS |
| QTM8–10、§3 | 零延拓、GKS 二点删域序、固定配对第四界、仅重复钉点的 \(D_C\) 符号 | PASS |
| QTM11–13、§4 | 每个带标签 Leibniz 项、两次 Laplacian、五个非负余项、单自旋系数 | PASS |
| QTM14–17、§5 | 重复自旋六阶恒等式、第二／第四迹导数、源向量上界 | PASS |
| QTM18–20、§6 | 完整四组乘积项，\(16+16+8+16=56\)，不付体积迹 | PASS |
| QTM21–22、§6 | 原 \(4F_k\) 除法、正预算和三阶矩、混合矩及三次矩阵迹 | PASS |
| QTM23–25、§7 | 旧一二矩归属、真实平方 UI、尾界、实数阶插值和未付高阶范围 | PASS |
| §§8–9、作者冻结、未编号文字 | 先行 GM/HM、实际读深、形成角色、有限法则与原题区别 | PASS within the stated record |

通过的最强有限式是

\[
E_{Q_k}\left[
S_C^3+4S_C\operatorname{tr}B_C^2+4\operatorname{tr}B_C^3
+\frac{S_C}{2}T_C+2U_C\right]
\le14\,\frac{\Theta_k}{F_k}\le14,
\qquad \Theta_k=v^{\mathsf T}A^2f.
\]

这些是原 \(Q_k\) 期望，未改成 \(\Pi_0\) 或观测后法则。下面记录足以核查全部系数、符号和来源范围的独立检验。

## 3. 原概率、root 退化与向量比较

QTM2 的 \(W_{xk}(C)\) 使用两条完整整数 current，外部两份 vacuum 给 \(Z_{\Lambda\setminus C}(0)^2\)。原端点先验是 \(w_xG_{xk}/F_k\)，没有用率、候选集合或磁场重新加权。源端点相同只取消 parity boundary，物理 root 仍在；孤立重复根内部权一正确。零概率源扇区在未归一化和中贡献零，无须除以零。

正耦合连通分量之间自旋律因子化，相关为零；同一正耦合连通分量内，有限正路径的高温展开给严格正二点相关。因此 \(F_k>0\) 的根必在有正源的分量，原 \(Q_k\) 也不能进入另一无源分量。无源块里的率在正文中保持，未任意删除观测；该块的 \(f,v\) 和所有相关删域差都为零，故没有隐藏的源费用。

审者重新计算
\[
(Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
\le\sqrt{q_i}\sum_jG_{ij}w_j=f_i.
\]
所有比较逐项进行，不需 \(F_i>0\) 后再除法。由 \(A\ge0\) 逐项，\(A^2f\le f\)；又
\[
v^{\mathsf T}f=\sum_iq_iG_{ki}F_i
\le\sum_iw_iG_{ki}=F_k.
\]
所以 \(0\le\Theta_k\le F_k\) 确实成立。这里 \(v_i=\sqrt{q_i}G_{ki}\) 的根自旋没有乘 \(\sqrt{q_k}\)，因而 \(q_k=0\) 时不会丢掉根或出现 \(1/\sqrt{q_k}\)。全局谱约束保留在声明内，而这部分实际证明由适配向量关系直接支付，不从 \(\sum q_i\le1\) 或矩阵 PSD 删域序推出。

## 4. QTM5–7 的完整有限重建

对正 physical field，ghost 的归一化零场 partition 是 \(Z_\Lambda(h)\)：先固定 ghost \(+1\) 或 \(-1\)，两项由整体自旋翻转相等，再对 ghost 的两个值平均。不会产生额外的二倍或顶点因子。

固定总 current 多重图，将每条重边变成可区分的复制边。每一种红蓝着色的共同基础权为 \(\prod_eJ_e^{N(e)}/N(e)!\)，给定两种颜色计数后的 binomial 数恢复 \(1/(n_1!n_2!)\)。若 root 与 ghost 在完整总图中连通，选择仅依赖总图的 path 并翻转其颜色，是同一条 path 上的 involution，源分配从 \((x\triangle k,\varnothing)\) 变成 \((x\triangle g,k\triangle g)\)。反向扇区必然有 \(k\)-to-\(g\) 连接，故被减部分恰是 \(G_h(x,g)G_h(k,g)\)。

未连接 ghost 的根分量为某个物理集 \(C\)。内域是原 \(W_{xk}(C)\)，所有跨界计数为零；含 ghost 的外域给两个准确 partition。按原 \(w_x\) 求和并保留零场 \(F_k\) 得
\(\operatorname{Cov}_h(X,\sigma_k)=F_kE_{Q_k}R_C(h)^2\)。
这也涵盖 \(x=k\)：左边为 variance 相关的重复标签情形，ghost switch 仍按 retained root 进行。仅需未归一化 current 和，因此没有零源归一化困难。

所有实场下有限 partition 严格正，双方都是整块实场空间上的 real analytic 函数；在正象限的恒等式延拓到连通的全实空间合法。这一步没有给负 ghost coupling 指派概率。新证明只在零场取有限阶导数，也不需要一个随体积一致的复场解析半径。

独立检验零延拓后的对角式：
\[
B_h^C(i,i)=\mathbf1_C(i)-2m_i\delta_i^C+(\delta_i^C)^2.
\]
若 \(i\in C\)，右边变成 \(1-m_i^2\)；若不在，变成完整与补域 variance 之差。两种情形一致。

对 \(K=\log Z\) 的 \(K_{ii}+K_i^2=1\) 沿独立标签 \(X,k\) 两次微分，恰得
\[
(\partial_i^2+2m_i\partial_i)\operatorname{Cov}_h(X,\sigma_k)
=-2\operatorname{Cov}_h(X,\sigma_i)\operatorname{Cov}_h(\sigma_k,\sigma_i).
\]
同一算子作用于 \(H=R_C^2\) 给 \(2H[(\delta_i^C)^2-\mathbf1_C(i)]\)：其中 \(4m_i\delta_i^C\) 两项准确抵消。按 \(q_i\) 求和即得 QTM7，原 \(Q_k,F_k\) 完全未随场求导。物理标签碰巧相同仍是同一有限方向微分，系数二不变。

## 5. 需要的删域符号确实只涉及重复钉点

零场 free-domain GKS 给 \(0\le\bar A_C\le A\) 逐项；删点的零延拓保证 \(B_{ii}=q_i\mathbf1_C(i)\)。因此 \(B\) 对称、逐项非负，但可以不为 PSD。

由刚重建的 QTM5，用单自旋作辅助源并在零场两次微分，
\[
-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
=2G_{ab}E_{Q_b^{(a)}}[G_{cd}-\widetilde G_{\Lambda\setminus C}(c,d)].
\]
正通道中括号位于 \([0,G_{cd}]\)；零通道先按原未归一化和处理，其 cumulant 也为零。这样 QTM9 的固定配对界由有限恒等式和二点 GKS 得出，重排任一配对及对非负线性自旋 observables 求和均合法。辅助单自旋源只证明确定性 cumulant 界，没有替换本任务的 \(w\)。

对重复加权自旋，\(\sigma_j^2=1\) 的确定性项在四 cumulant 中取消：
\[
\kappa_4(Y_1,Y_2,s_j,s_j)
=-2\operatorname{Cov}(Y_1,s_j)\operatorname{Cov}(Y_2,s_j).
\]
补域的 \(s_j^2=q_j\mathbf1_{\{j\notin C\}}\) 仍是常数，故同样取消。这就给
\[
D_C(a,b,j,j)
=2[A_{aj}A_{bj}-(\bar A_C)_{aj}(\bar A_C)_{bj}]\ge0.
\]
当四个同一 pin 都被删除，结果是 \(2q_i^2\)，没有误认独立自旋第四 cumulant 为零。

在 QTM13 中 \(T_C=\sum D(i,i,j,j)\) 及 \(U_C=\sum B_{ui}D(u,i,j,j)\) 的每个 \(D\) 都具有这对重复 \(j\)-pin。故正文不需要一般全异四点删域单调性 HM6；它也没有宣称证出该更强结论。这个限定是本票独立核查过的实际证明依赖。

## 6. 双 Laplacian 的五项正预算

令 \(H=R_C^2\)、\(L=M-\|d_C\|^2\)。零场整体自旋翻转给 \(H,L\) 偶、\(d_C\) 奇，故一阶和三阶不应出现的项均消失。逐个带标签微分给
\[
H_{ab}=-2B_{ab},\quad
H_{abcd}=2D_{abcd}+4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),
\]
\[
d_{u,a}=B_{ua},\quad d_{u,abc}=-D_{uabc},\quad
L_{ab}=-2(B^2)_{ab},
\]
\[
L_{abcd}=2\sum_u(B_{ua}D_{ubcd}+B_{ub}D_{uacd}
+B_{uc}D_{uabd}+B_{ud}D_{uabc}).
\]
最后一式的系数二来自分配到平方两因子的 \(1+3\) 和 \(3+1\) 两种；标签重合后不能删掉这些重数。独立核查全部两次迹得
\[
\Delta H=-2M,\quad\Delta L=-2\tau,\quad
\Delta^2H=2T+4M^2+8\tau,\quad\Delta^2L=8U,
\qquad\tau=\operatorname{tr}B^2.
\]

完整 product formula 为
\[
\Delta^2(HL)=M\Delta^2H+\Delta^2L
+2(\Delta H)(\Delta L)+4\sum_{ij}H_{ij}L_{ij}.
\]
这里 \(H(0)=1,L(0)=M\)。代入后，\(M\Delta^2H\) 的 \(8M\tau\) 与两个 Laplacian 的 \(8M\tau\) 合并；Hessian 内积贡献 \(16\operatorname{tr}B^3\)。因此
\[
\Delta^2(HL)
=4M^3+16M\tau+16\operatorname{tr}B^3+2MT+8U.
\]

\(\operatorname{tr}B^3=\sum_{i,j,u}B_{ij}B_{ju}B_{ui}\ge0\) 依靠有序条目非负，未使用特征值的正性。所有项均具有已经核实的符号，所以提取 \(4M^3\) 或分别保留混合项的方向正确。单自旋的 \(q\operatorname{sech}^4(\sqrt q\,z)\) 第四导数为 \(56q^3\)，正文五项的系数和 \(4+16+16+4+16=56\) 一致；这个手算只作一致性核对，完整多点 Leibniz 展开已另行给出。

## 7. 六阶重复自旋与没有体积迹的 56 收缩

在有限 log generating function 中给四个奇线性 observable 各自独立标签，对 \(K_{jj}+K_j^2=q_j\) 作四次标签微分。零场只保留大小为一和三的两种分配，各自互换给二倍，因而
\[
\kappa_6(Y_1,Y_2,Y_3,Y_4,s_j,s_j)
=-2\sum_{\nu=1}^4
\operatorname{Cov}(Y_\nu,s_j)
\kappa_4(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,s_j).
\]
四个方向不必对应四个不同物理点。该有限恒等式也适用于 \(q_j=0\)；全部两侧为零。它不从一般全阶 Ursell 定理借符号。

对任一非负线性 \(Y\)，令 \(\gamma_m=\operatorname{Cov}_0(Y,s_m)\) 和
\(P^Y_{mij}=-\kappa_4(Y,s_m,s_i,s_j)\)。固定配对界给
\(P^Y_{mij}\le2\gamma_iA_{mj}\) 或 \(2\gamma_jA_{mi}\)。
代入上式的四个方向 \((Y,s_m,s_i,s_i)\)，得到三项
\[
4\gamma_jA_{mi}A_{ij}
+4A_{mj}\gamma_iA_{ij}+4A_{ij}P^Y_{mij}.
\]
前两项各自在 \(i,j\) 求和后为 \(4(A^2\gamma)_m\)；最后一项至多 \(8(A^2\gamma)_m\)。这就独立核准
\[
\Delta r^Y(0)=-2A\gamma,\qquad
0\le\Delta^2r^Y(0)
=8A^2\gamma+4\Big(\sum_{ij}A_{ij}P^Y_{mij}\Big)_m
\le16A^2\gamma.
\]

对 \(v(z)^{\mathsf T}r(z)\) 两次取迹，零／四、四／零、Laplacian 交叉和 Hessian 内积四组分别给
\[
16\Theta_k,\qquad16\Theta_k,\qquad8\Theta_k,\qquad16\Theta_k.
\]
第三组准确等于 \(2(-2Av)^{\mathsf T}(-2Af)=8\Theta_k\)。最后一组在两个非负 cumulant 因子中选不同固定配对：
\[
4\sum_{mij}P^{\sigma_k}_{mij}P^X_{mij}
\le16\sum_{mij}v_if_jA_{mj}A_{mi}
=16v^{\mathsf T}A^2f.
\]
这里矩阵对称性和原有序求和均保留；未把任一 \(A\) 改成 \(\operatorname{tr}A^2\)，也没有对单 root 要求正下界。四组都是非负，合计给
\(0\le\Delta^2\Phi_k(0)\le56\Theta_k\)。

## 8. 三阶矩、混合费用与实际 UI

两次迹可以通过原 \(Q_k\) 期望：有限图只有有限个根分量集合，所有有限实场函数可微，所取阶数固定。原 QTM7 的 \(F_k\) 不依赖场。左侧五项正预算等于右侧上述导数，除以原 \(4F_k>0\)，故 QTM21–22 完整通过。

特别是
\[
E_{Q_k}S_C^3\le14\,\Theta_k/F_k\le14,\qquad
E_{Q_k}[S_C\|B_C\|_{\rm HS}^2]\le7/2,\qquad
E_{Q_k}\operatorname{tr}B_C^3\le7/2.
\]
最后两项来自系数四的正子项，而不是对每个 component 的点态比较；也不把它们换为原 Gram law 的期望。所有相关率为零时，精确预算两侧为零，除数仍只需 \(F_k>0\)，无额外 raw-zero 归一化。

正文 QTM23 的一二矩是旧 RP7 及 rooted DG/CR 信息。审者在本记号中另核：零次取 QTM7 给 \(F_kES=v^{\mathsf T}f\)；一次 Laplacian 的两侧是
\(-2F_kE[S^2+\operatorname{tr}B^2]\) 和 \(-4v^{\mathsf T}Af\)。
因此其等式、常数一和二均准确，但不计作新的低阶定理。

对 \(R>0\)，三次 Markov 与已付一二矩给正文尾界。实际平方尾满足
\[
S^2\mathbf1_{\{S>R\}}\le S^3/R,\qquad
E[S^2\mathbf1_{\{S>R\}}]\le14/R\longrightarrow0.
\]
这确实支付了跨全部合法有限概率空间的平方 UI，超出“第二矩统一有界”的单独结论。\(2\le p\le3\) 的 Hölder 指数为 \(3-p,p-2\)，两者和一，得到 \(2^{3-p}14^{p-2}\)；\(0<p<3\) 的尾部用 \(S^p\le S^3R^{p-3}\) 在 \(S>R\) 上同样正确。

该证据不给三阶本身的 UI，也不给四阶、全部阶数递推或任一正指数矩。WPT 已审路径族的三阶极限六只提供最优常数的下界；本票不称 14 最优，也不从固定阶导数推断正时间或指数级数的统一收敛。

## 9. 实际直接来源与先行归属

本轮审者在完整 QTM 形成后读取了以下三个旧主稿的全部正文，输出均完整：

| 来源 | Bytes / LF | Git blob | 本轮采用方式 |
|---|---:|---|---|
| RP，peer_alb_upstream/root-pair-posterior-budget.md | 15,923 / 266 | 016dbf0d0bddadbda6910aa0f24852657732f497 | 全文；原法则、RP7/8、均值平方与后验边界 |
| GM，occupation-reference-initial-gram-component-mass.md | 14,343 / 245 | 3a623935503eca062a0d958073babdc5ca7c5ee9 | 全文；GM5–9 及作者角色、原 \(\Pi_0\) 一阶范围 |
| HM，occupation-reference-gram-component-second-moment.md | 22,820 / 386 | e49e6d0194262ef4b723a353cd68af2b90aeeeb9 | 全文；HM4、7–11 的先行有限结构及其原 \(\Pi_0\) 二阶范围 |

GM/HM 的 source 和独审／实际作者接收包没有由审者在本轮全文读取。它们是这份新证明的明确先行数学来源，不因读主稿就获得新的独审票；需要的有限公式已在主稿和本票中完整重建。它们的结论分别是 Gram 加权一二矩，正文未把此次原 \(Q_k\) rootwise 三矩或完整双迹公式声明为其既有结论。这个查重判断限于实际读到的文本，不是全仓或全球优先权证明。

持续会话中审者已全文读取 ALB main493、complete-review297、actual-author-reception58，canonical blobs 依次为 3f4efc6588e650fe86d9045d9a61c4f114cc09f0、d5297b8af1d29678f74aa3f7d76c14fdbf9846ad、cde7a61ce498c955576af8161b2184b99620b412。本票只复用其原有限合同，不据此声称所有 RP/NL/NW 祖先均由审者全读；本轮新增 RP 全文阅读如上单列。

own DG/CR 的实际既有阅读范围仍是 WPT 审票记录的 DG1–215 与 §8、CR1–280，包含所需完整 DG5／CR4 有限证明，不改称本轮重读两篇全文。其 blobs 是 6588e76bc55a0061e3d1ac96c1085ee57b11a698 与 e2b41cef0960af10d93c5560c8de8d2f83509f8d。有限零场二点 GKS 自由域比较是本新证明保留的普通铁磁比较前提；本票没有新审该定理全部原始文献。

WPT 的 exact main440、complete-review132、actual-author-reception78 已由本审者完整读取，并已在本 unit 第24批 4df1a13a71a6d8f7d496d51d2186f4be167560b3 发布。三者 blobs 分别为 7a86ec21b99b3ad9908685f18a752106fcceb916、97467949f68098a05b26b06f9c111551e3747f9a、0459279a3f6d0b7cbe42a0325540608ba86d5f3e；本轮核准原字节未变。QTM 只使用其下界常数六和指数参数至少一的障碍，未让旧票替代本票。

作者对 proper-four-mark Q、CRB、AM、MCE 的阅读范围是其具名来源记录；审者没有把这些作者行为算成自己的新全文读。审者先前读 MCE 主稿的实际范围也只是不同 law 导航，没有在本文使用其证书尾界。QTM 不以这些不同分布为前提，故没有发生概率法则迁移。HM 的 CJN 外部前提不在 QTM 的实际证明依赖中；本票未新打开或假称全审 CJN 组合证明。

## 10. 原题、方法与最终处置

这是一项一般有限图的原完整根分量矩定理，可供正确源和归一化下的后续尾部截断使用。它没有构造或辨识无限体积的完整 current 分量律，没有替原临界态支付尺度一致的正第四亏损，也没有把 \(Q_k\) 的矩上界转换成原 \(\Pi_0\) 或同一实际输出 \(P^{-3}\) 核的上界。原固定纯幂、全实网格唯一场、全部实 Schwartz 混合矩、非 Gaussian、完整 OS／聚类、光滑分离核和完整有限像 Möbius／SCT 协变合取目标保持 OPEN。

审者未运行数学程序、数值实验、枚举、CAS、模拟或旧 checker。证明检验是上面的有限 exact identities、带标签计数、逐项比较与解析尾估计。Python 仅经 uv 作原文本、长度、控制字符和内容身份检查；这些行政动作不算数学证书。第24批作者程序历史未被重跑，也不是本文新三阶矩的证据。

本文只新建于 scratch。主稿、作者冻结、WPT、直接来源缓存、已发布本 unit 和其他 unit、共享文件及远端均不因审查而修改。AGENTS 的已读不变 blob 为 0f0b092d419aeb62b1cccce22a8c66929b38e05a；AGENTS2 未读。写毕后将全文回读本文并对保护对象核准身份，再向实际作者交付本票精确冻结身份。

**最终处置：PASS 全部 QTM1–25 及未编号正文，0 必改数学问题、0 未解阻塞、0 原稿修补。** 一张指定非作者、非盲完整票。实际作者仍须亲自读完这一精确最终审票并另存接收，后继采用才可登记完整链；旧 pending 文字保留其冻结时含义，不倒填或回写。
