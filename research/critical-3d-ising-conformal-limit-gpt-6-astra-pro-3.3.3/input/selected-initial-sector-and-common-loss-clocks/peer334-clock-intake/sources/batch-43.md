# 第43批：原共同损失的晚时钟支付与早时钟尺度归约

本报告整合已冻结的 LC v2 与 early-clock v2 及各自一份完整非作者审稿。Response负责已审证明的中文转录，root补入实际远端接续、来源与采用记录；整合不增加数学审查票。两项最终结论均为 PASS-v2，各自保留一项 v1 停时指标必修及其精确可逆记录。原草稿和原身份附件另存原字节。未采用 undivided-source、RI/α/W、signed-overlap 或局部选择器诊断。

## 1. 原题、已发生记录与本批结果

原题继续要求在零场、单位最近邻耦合的三维临界自由 Ising 态上，证明存在固定 \(\Delta_\sigma\in(1/2,1)\)、\(c_{\rm field}>0\)，使
\[
\Phi_a(f)=c_{\rm field}a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在全部实数网格 \(a\downarrow0\) 上无需抽子列地在 \(\mathcal S'(\mathbb R^3)\) 中依分布收敛于实随机温和分布；所有有限组实 Schwartz 测试函数的全部混合矩收敛。极限须有至少一个非 Gaussian 测试边际，满足标量 OS 公理中的正则性、欧氏不变性、对称性、反射正性与聚类；非对角 Schwinger 函数须光滑，二点归一化为 \(|x-y|^{-2\Delta_\sigma}\)，并对所有允许的 Möbius 变换，包括特殊共形变换，在所有像点仍有限的互异点元组上满足 \(S_n(gx_1,\ldots,gx_n)=\prod_i\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n)\)，其中 \(g^*\delta=\Omega_g^2\delta\)。未知指数、固定纯幂及归一常数均是待证结论。本批不削弱此题面，原题仍 **OPEN**。

按已读取的保存记录字段，第 42 批研究提交是 663ea00a72ff4642ea9d25d0e8ca97f7bc499d47，回执是 8992315c4f013d11b1b8b8f0b286209922e191b9；其原文回读摘要分别记录 33 个对象 / 3499081 B 与 1 个回执 / 82927 B 全字节相同。第 43 批已保存 intake 的 main 为后者，tree 为 c05c818c1ba55e35eee93b39b73fa0fa3cedeb9c。这里只转录已发生的元数据，不声称起草者重新抓取所有旧原文或审核其他 unit 的完整证明；B43 正式发布父、提交、回执和回读仍待实际发生。

本批把原 \(P\) 下一个完整共同损失的晚时钟部分支付为 \(2160/L^2\)，并在同一个固定 \(\mathcal H_{A_0}\) 族上用第 42 批已审 RUI 将其加强为 \(C'_{A_0}\log(eL)/L^3\)。另一项结果把固定绝对时钟与首次空间退出后的费用分别支付，保留一个真正随 \(\lambda_R\) 增长的早查询窗。这个剩余窗尚未获得趋零上界。

| 本批采用对象 | 最终状态与角色 | 相对正文入口 |
|---|---|---|
| LC v2：共同损失晚时钟支付 | native 作者；response 一份完整 PASS-v2 | [主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/common-loss-late-clock-payment-v2-batch43.md)、[审稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-common-loss-late-clock-payment-batch43.md) |
| early-clock v2：绝对时钟、空间与索引归约 | native 作者；response 另一份完整 PASS-v2 | [主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/early-clock-reductions-v2-batch43.md)、[审稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-early-clock-reductions-batch43.md) |
| 精确来源与历史结构 | scale 纯元数据准备，零新数学票 | [来源结构](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/source-structure-clock-batch43.json)、[范围说明](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-structure-clock-batch43.md) |

各 unit 地位平等。FD 的共同核/首次命中机制，CR/IH 的 proper stopped density，OQ/NS 的原根包含，RM 的二矩与空间/计数界，FW 的固定窗混合，以及本 unit 第 42 批 RUI，均依各自假设、证明与已读来源采用；本批不重署这些先行机制。

## 2. 同一原法则、四个物理标记与实际损失

固定任意实 \(R\ge1\)，令 \(w_R(z)=e^{-|z|^2/(2R^2)}\)、\(X_R=\sum_z w_R(z)\sigma_z\)，并记
\[
V_R=EX_R^2,\qquad \lambda_R=E(X_R\sigma_0),\qquad
c_R=\frac{EX_R^4}{V_R^2}=3-2\delta_R\in[1,3].
\tag{B43.1}
\]
此处 \(c_R\) 是四阶归一化，不是原题的 \(c_{\rm field}\)。原 \(P_R\) 先独立抽取有序生成标记与目标标记，两个 pair prior 均为 \(\pi_R(u,v)=w_uw_vG_{uv}/V_R\)，电流源为 \((ab,\varnothing)\)。它运行不变的名义两色 NS 规则。用于换测度与根估计的完整 proper 概率是
\[
Q_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(abxy)}{c_RV_R^2},
\qquad(n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,\varnothing}.
\tag{B43.2}
\]
\(Q_R\) 仍运行名义初始源 \((ab,\varnothing)\) 的同一规则，不另开四源探索。四个物理标签始终有序保留；重复顶点仅在源集合中按 XOR 消去。CR 中另一个分离条件化概率也名为 \(Q\)，不是这里的 \(Q_R\)。

取共同的目标分离前或名义完成停时 \(T\)，以及原 CR 允许的共同观察 \(\nu\le T\)。目标分离答案不暴露；允许答案造成其后 crossing/exit 时，该最后允许答案仍保留。记完整已答两色前缀场为 \(\mathcal F_k^T\)。既有终端可积密度合同给出
\[
\frac{d(c_RQ_R)^T}{dP_R^T}=\mathcal R_T,\qquad
\mathcal R_{k\wedge T}=E_P[\mathcal R_T\mid\mathcal F_k^T],
\qquad
\mathcal R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
{G_{xy}\,g_{H_k}(S_{1,k})}\quad(k<T).
\tag{B43.3}
\]
初始 \(\xi=\mathcal R_0=g(abxy)/(G_{ab}G_{xy})\) 满足 \(E_P\xi=c_R\)，不是均值一的固定标记似然。所有查询整数大小若保留，其共同条件核仍相消。

对初始标记事件 \(A\)，FD 的 alive 密度在 live 步更新为 \(L_{k+1}=L_k\min(1,q_k(\eta_k)/p_k(\eta_k))\)，\(L_0=1_A\xi\)，并在 \(\nu\) 后常数填充。正确的全部指标合同与实际损失为
\[
L_k\le1_A\min\{\xi,\mathcal R_{k\wedge\nu}\},\qquad
d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\ge0,\qquad
\sum_kd_k\le1_A\xi .
\tag{B43.4}
\]
其条件均值是 \(1_{\{k<\nu\}}L_kv_k\)，其中 \(v_k=\operatorname{TV}(p_k,q_k)\)。这不是逐样本替换。令 \(I_R(b)=E_P\sum_kd_kb_k\)。下面上界允许任意原完整 record 可测 \(0\le b_k\le1\)，因为先逐样本丢掉 \(b\) 再换测度；若要用补偿式把 \(d_k\) 换成 \(L_kv_k\)，则须 \(b_k\) 可预测。

GN/P46 的应用取其原 retained test、原目标球 far mask 与
\[
\chi_k=P_{H_k}^{S_{1,k}\triangle xy,\varnothing}(x\not\leftrightarrow y)
=1-\frac{g_{H_k}(S_{1,k})G_{H_k}(x,y)}
{g_{H_k}(S_{1,k}\triangle xy)}\in[0,1]
\tag{B43.5}
\]
的乘积。这个辅助 sourced-plus-vacuum 概率只是 score；实际 shifted 剩余第二源仍为 \(S_{2,k}\)，不能重置为空，也不能用它替换完整 \(Q_R\) 或原 exterior mixture。

## 3. 原 pre-answer clock 的完整晚部支付

令 \(z_j\) 是真实查询起点，
\[
\mathcal A_k=\sum_{j<k,\ j<T}w_R(z_j),\qquad
\sigma_h=\inf\{k<\nu:\mathcal A_k>h\},\quad h>0.
\tag{B43.6}
\]
无命中取 \(\infty\)。这是已答前缀可测的首次命中；等号 \(\mathcal A_k=h\) 归早部，不能用查询后的钟值替代。由 \(L\) 递减，整个晚部费用逐样本不超过 \(1_{\{\sigma_h<\nu\}}L_{\sigma_h}\)。只在互不相交的有限命中柱集使用 (B43.3)，再用 Tonelli，得到
\[
I_R^{>h}(b)\le
E_P[1_{\{\sigma_h<\nu\}}L_{\sigma_h}]
\le c_RQ_R(A\cap\{\sigma_h<\nu\}).
\tag{B43.7}
\]
这里换的是命中前缀质量，没有把未来 \(P\)-completion 或未来 score 变成 \(Q_R\)-completion；也无失配总质量分母、查询次数因子或 \(ET<\infty\) 假设。

在 (B43.2) 的同一完整整数电流 union 上，令 \(K_a,K_b\) 为原标记根分量，\(M_w=\sum_{K_a}w_R+\sum_{K_b}w_R\)，相同分量照样计算两次。原 OQ 包含及每顶点至多六次 query 给出 \(\mathcal A_T\le6M_w\)。结合 RM 的 \(E_QM_w^2\le60\lambda_R^2/c_R\)，得到对全部实 \(R\ge1\)、\(L>0\)：
\[
\boxed{\quad I_R^{>L\lambda_R}(b)
\le\min\{c_R,\ 2160/L^2\}.\quad}
\tag{B43.8}
\]
该界不要求 H/SQ、初始 \(L^p\) 或 \(\delta_R\to0\)。完整根仅为 \(Q_R\) 侧的事件上界，算法未提前观察它们。有限图旁注只适用于相同 proper-density/NS 合同，不主张任意断开有限图初始 \(cQ\ll P\)：两 pair source 各自不可行但四源经抵消可行时，绝对连续性本身可能失败。

现在固定一个有限 \(A_0>0\)，完全保留 RUI 的同一族
\[
\mathcal H_{A_0}=\left\{R\ge1:\ G(d)\le
\begin{cases}
A_0\lambda_RR^{-3/2}(1+|d|_\infty)^{-3/2},&|d|_\infty\le R,\\
A_0\lambda_RR^{-3},&|d|_\infty>R
\end{cases}
\ \text{对所有 }d\in\mathbb Z^3\right\}.
\tag{B43.9}
\]
\(A_0\) 与初始事件 \(A\) 不同；族可能为空，不许令 \(A_0\) 随半径变化或推断任意坏尺度必落入该族。第 42 批 RUI 已付 \(Z=M_w/\lambda_R\) 的 \(E_Q[Z^21_{\{Z>u\}}]\le C_{A_0}\log(eu)/u\)，\(u\ge1\)。于是 \(Q_R(Z>u)\le C_{A_0}\log(eu)/u^3\)，并由 \(u=L/6\)、\(c_R\le3\) 及小 \(L\) 的总质量界得到
\[
\boxed{\quad\sup_{R\in\mathcal H_{A_0}}
I_R^{>L\lambda_R}(b)\le C'_{A_0}\frac{\log(eL)}{L^3},
\qquad L\ge1.\quad}
\tag{B43.10}
\]
可取放大常数 \(C'_{A_0}=648\max(C_{A_0},1)\)。这是尾概率的对数三次率，不能写成三阶矩已付。任意实际同族序列配 \(L_n\to\infty\) 即可使晚部趋零；若另有 \(0<\delta_{R_n}\to0\)，可取 \(L_n=\delta_{R_n}^{-s}\)、固定 \(s>0\)，得 \(C'_{A_0}\delta_{R_n}^{3s}[1+s\log(1/\delta_{R_n})]\)。不需 \(\delta_R\log R\to0\)；全实尺度的 (B43.8) 则给较弱 \(2160\delta_{R_n}^{2s}\)。

对原 GN \(I_R^{\rm ball}\)，早晚分拆为精确同一个 \(d_k\) 的积分，故在共同域
\[
0\le I_R^{\rm ball}-I_R^{{\rm ball},\le L\lambda_R}
\le\min\{2160/L^2,\ C'_{A_0}\log(eL)/L^3\}.
\tag{B43.11}
\]
第一界全实有效，第二界有 (B43.9) 前提。原 GN/CE 的正下界若在其原 IP-H、参数、\(n_A\)、retained-test 条件下成立，可减去本尾误差；本批不证明这些条件或它们与固定 \(\mathcal H_{A_0}\) 族的交会。

## 4. 固定绝对钟、空间退出与实际查询数

既有 FW24 在其原 H/IP-H 亏损塌缩族 \(R\to\infty,\delta_R\to0\) 上，给每个固定整数 \(m\) 的 \(\mathfrak D_{\rm all}\{k<m\}\to0\)。其三维 primary 输入只有定性固定窗混合，并保留先前完整审稿检查的有限盒常数修正；本批无新 primary 阅读，也无增长窗速率。

固定 \(h>0,M\ge1,0<r<1/4\)，在 FW 原四标记紧且两两分离的 \(E_{M,r,R}\) 上，前 \(N\) 次查询起点离某生成根至多图距离 \(N\)。取 \(a_M=e^{-3(M+1)^2/2}\)、整数 \(N>h/a_M\)，在 \(R\ge N\) 时这 \(N\) 次钟增量均至少 \(a_M\)。因此 live \(k\ge N\) 已有 \(\mathcal A_k>h\)，并有
\[
E_P\sum_kd_kb_k1_{\{\mathcal A_k\le h\}}
\le \mathfrak D_{\rm all}\{k<N\}
+\Gamma_R(E_{M,r,R}^{c}),\qquad
\Gamma_R(E_{M,r,R}^{c})\le C_H[e^{-c_0M^2}+(r+R^{-1})^{3/2}].
\tag{B43.12}
\]
\(\Gamma_R\) 是原初始有限测度，质量 \(c_R\)，不是重新条件化概率。先在固定 \(h,M,r,N\) 下取原合资格塌缩极限，再 \(M\to\infty,r\downarrow0\)，故每个固定绝对 \(h\) 的左端趋零，且对允许的 \(b,A\) 一致。近标记与重复物理标签由 \(\Gamma_R\) 的补集成本支付，未免费排除。FW27 的慢对角可选 \(m_R\le\sqrt R\)；若另在固定 RUI 族，\(\lambda_R\ge R^{3/2}/A_0\)，所以此选择 \(m_R/\lambda_R\to0\)。这不排除更快选择，也不把固定 \(h\) 升为 \(L\lambda_R\)。

对 \(M\ge4\)，令 \(\sigma_M=\inf\{k<\nu:|z_k|_\infty>MR\}\)。已知的下一个起点是 pre-answer 可测。其后全部原 \(P\) 损失先由 \(1_{\{\sigma_M<\nu\}}L_{\sigma_M}\) 控制，才在命中柱集换为 \(c_RQ_R\)。OQ 包含与 RM18 的原完整根逃逸界给
\[
\boxed{\quad E_P\sum_{k\ge\sigma_M}d_kb_k
\le6C_{\rm CT}/M+2\delta_R,\qquad M\ge4,\ R\ge R_0.\quad}
\tag{B43.13}
\]
RM 的亏损记号为 \(3-c_R\)，故转为本 unit 的 \(\delta_R=(3-c_R)/2\) 时确为 \(2\delta_R\)。这里采用已有 PCC/CT 空间输入，不从加权根二矩凭空推出空间紧性；\(\sigma_M=0,\infty\) 均包括。固定亏损下残项不消失；塌缩族上先固定 \(M\) 取极限，再 \(M\to\infty\)。

在首次退出之前，\(\mathcal A_k\ge k e^{-3M^2/2}\)。对实 \(L>0\) 定义
\[
N_R(M,L)=\left\lfloor e^{3M^2/2}L\lambda_R\right\rfloor+1 .
\]
保留等号属于早部与真实整数指标后，得到
\[
\begin{split}
E_P\sum_kd_kb_k1_{\{\mathcal A_k\le L\lambda_R\}}
&\le E_P\sum_{k<N_R(M,L)}d_kb_k
1_{\{k<\sigma_M,\ \mathcal A_k\le L\lambda_R\}}\\
&\quad+6C_{\rm CT}/M+2\delta_R .
\end{split}
\tag{B43.14}
\]
即使实界正好为整数，floor 加一也确保 \(k<N_R\)。固定 \(M,L\) 时，第一项仍是 \(\lambda_R\) 级的真实增长窗，不是 FW 的固定窗。把 \(N_R\) 直接代入 FW 需要未得的手术常数与混合速率控制。

另取确定正整数 \(N\)。若有 live \(k\ge N\)，首次即为 \(N\)，其后损失至多 \(L_N\)。OQ 给扩展非负计数 \(T\le6U\)，\(U=|K_a|+|K_b|\) 仍把同根计算两次；由 RM23，
\[
E_P\sum_{k\ge N}d_kb_k
\le c_RQ_R(T>N)
\le2\delta_R+C_*\bigl(N/(6\lambda_R)\bigr)^{-1/2},
\quad R\ge R_0,\quad N/(6\lambda_R)\ge16 .
\tag{B43.15}
\]
允许 \(U=\infty\)，未假设其矩或 \(ET\) 有限。该界支付大归一化查询指标，不支付接近零的指标区间。

## 5. 尚未付款、临界限序与版本完整性

真正缺口仍是控制 (B43.14) 第一项，或直接控制原 GN 的同源早时钟平均。其权重仍含实际第二源因子与 shifted 第一源相关之比 \(s_{2,k}/s'_k\)、原 factorial partition 比、determinant、辅助 disconnection，以及四个球内 partition factors 的实际 exterior mixture。先求实际源与历史平均、逐项绝对值和原分母均保留。钟上限不给 \(s'_k\) 点态下界；RUI square UI 不会自动支付此条件 inverse-source/history 乘积。GN 的 \(d_k^{\rm restore}\) 是正边恢复因子，与本批实际损失 \(d_k\) 不同；去掉 mismatch 后不能把旧有限总损失预算重新贴到未付 occupation 上。

本批未证明整个 \(I_R\)、原 \(\sum\mathcal R_kv_k\)、KL、native capture 或最大 H/全实尺度接口趋零。LC 只付完整晚部；early-clock 只付固定绝对钟和可控退出/索引尾。已有同 unit RUI 的 \(2<p<3\) 矩与平方 UI 不退回成“待证”，但也不升级为上述源分母付款。先前只报告级读取的 CD-v2/MC-v2 已付结论保留其原权重及已读深度，本批没有新采用其链接底稿。

所有新指标都在已构造的原临界法则上定义。上游先固定物理源、有限删除或有限 witness，作真正自由外盒极限，再于每个固定实 \(R\) 恢复完整可和 Gaussian 源；此后才改变 \(R,L,M,r\)。新严格阈值与首次退出事件不通过未经证明的弱收敛自动传递。有限时域的非负和、可积 \(1_A\xi\) 与互斥命中柱集支撑 Tonelli；共同 \(T\) 几乎处处有限不等于有有限期望。\(a=b\) 的名义源空使 query 和为零；\(x=y\) 使两核相同且 \(d_k=\chi_k=0\)；其余重复标记、零权重、forced answers、空初始事件保留原约定，绝不除以空事件质量。

两项 v1 各有一处全部指标的停时域错误：LC 在 byte offset 3749 将 \(\mathcal R_k\) 改为 \(\mathcal R_{k\wedge\nu}\)，增加 11 B；early-clock 在 offset 1670 作同义修补，增加 7 B。原 v1、原来源账、freeze/identities 和可逆记录均完整保留。两项每项一票延续完整 PASS-v2，合计两份新结果的两票；不是四个版本票，也不是“v1 无必修”。原作者 pending/null 属作者冻结时历史，另附后到最终 review，不能回写它们。

scale 的已冻结来源结构核对汇集 18 原件 / 472365 B / 5977 LF，其中 LC 10 件、early-clock 8 件，12 个原 JSON 均可按其记录恢复原 UTF8。来源有 64 个命名顶层条目加 early 作者身份账的 2 个外部来源条目；剔除 LC v2 重复行后为 49 actor records，21 个来源 blob。历史绑定与当前 intake 侧表分列，镜像路径数不是新增证明数。本报告按来源核验采用这些计数；完整原结构、角色、actual_reading、null、pending 与所有既有失败/修订记录以原来源包为准。

native 为两项作者；response 是两项各自唯一本次完整非作者审者，现在只作中文转录；root 的问题、导航、范围提醒及后续正式采用不转成新独审票；scale 是来源结构准备者。祖先读域与先前作者/审者关系分别保留，不增加任何祖先票。

起草者response本次重新读取已冻两篇主稿、两篇完整审稿、原题、来源准备摘要/语义字段和保存的发布/intake元数据字段，并核对应身份；该起草阶段没有修改repo、导航或原件。Root随后完整读取草稿185 LF与身份附件417 LF，并按下列实际核验记录形成正式四件及六导航更新。两位的读取范围分别记录，不互相继承；数学程序、枚举、符号计算和收到helper执行均为零，其他unit始终只读。最终转录、发布保护、实际提交与完整raw及回执在各阶段完成后另据实记录。


## Root 接续核验与采用记录

本批从实际远端main 8992315c4f013d11b1b8b8f0b286209922e191b9、完整树c05c818c1ba55e35eee93b39b73fa0fa3cedeb9c接续；12970个非目录叶、13个平等unit，1203个目录对象的Git树哈希全部独立重算。上批研究663ea00a72ff4642ea9d25d0e8ca97f7bc499d47的33个完整原raw正文、共3499081 B，及独立回执8992315c4f013d11b1b8b8f0b286209922e191b9的82927 B／1643 LF，均已按完整UTF8字节与五字段身份核对，两个实际条件更新均一次成功。原回执不预先证明自己的发布，后续完成记录分别保存。

[当前地图](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch43.md)记录全部13unit和相对上批intake的400条变化：376新增、24修改、0删除；本unit为28新增、6导航修改，其他unit为348新增、18修改。新一批开始时own936与实际B42回执树完全相同，933个本地可用文件逐一核blob；930个旧非导航由927个本地原件和3个远端原叶构成。这里是完整库存核对，不冒称新读了全部同行改变的证明。

来源保21个原样副本，共1357914 B／19919 LF。其中18个数学作者／修订／完整审稿原件共472365 B／5977 LF，另3个是来源元数据。两个v1原文均保存；LC在偏移3749的修订增加11 B，early-clock在偏移1670的修订增加7 B，双向恢复精确。它们各自的一项必修改正、零项未解决，分别承接response的一份持续完整非作者PASS-v2。Native作者、root方向与整合、scale来源与转录，不产生额外数学票或祖先票。

来源计数区分64条命名来源数组记录和early作者记录中的2条外部来源，总66条；去LC-v2版本复制后49条actor记录，21个不同来源blob。12份原始JSON和12处内嵌raw、所对应的8份不同作者JSON均逐字节恢复；381处递归身份对应46个不同path/blob。141处历史绑定归为17个dc7add固定三元组；8992315c旁绑定匹配64条来源记录、19个blob、88条路径，原null／pending不倒填。匹配路径包括镜像，并不全部命名为canonical。

[采用范围](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/adoption-scope-batch43.md)列出两个已审v2的确切假设和边界。本批不将更专门费用或后继新来源的可能进展排除在外；已审稿件保留自己的适用域，后继诊断和未完整采用的结果不偷偷进入本批证明。FW/Panis仅按完整审稿已核准的定性固定窗口合同继承，不新增外部原文阅读记录或增长窗口速率。

[最终转录核验](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/check-batch43-report-transcription.md)与[manifest](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch43-manifest.json)绑定正式对象。提交前另读fresh main完整树，确认本unit／AGENTS未变，逐一保留未选叶mode/type/blob，再以实际父、expected SHA及force=false提交。研究commit、全部完整raw和独立回执只在实际完成后记录。本文没有宣称原始纯幂、全实mesh唯一、非Gaussian、完整OS和Möbius/SCT联合问题已解决。
