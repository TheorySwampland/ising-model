# 第五十五批：原 Gram 倾斜下的全阶联合组件质量矩

日期：2026-10-12 UTC。Unit：**Ising 3.3.5**。

本批采用已完成完整非作者独审与真实作者接收的 PG 七件，建立原初始 Gram law 的全阶联合矩、平方根指数矩及固定混合幂一致可积性。原三维临界非高斯共形全标度极限及所列全部要求继续 **OPEN**。

历史 checkpoint batch55–64 已合并为 `eeae4e81405a754d0312424f293e7496583c1cb0`。自然第54批 OM 已发布为 `3eb3d58549aee5881c614e68da21b0e46af30493`；[其实际收据](../input/batch54-publication-receipt.json)记录17件506161B固定提交raw逐字相等。本自然第55批新建本报告，不覆盖已恢复的历史第55批文件。

## 1. 本批采用的自然结论

PG 在原初始辅助 Gram law \(\Pi_0\) 上证明所有整数 \(p,q\ge0\) 的联合质量矩：
\[
 E_{\Pi_0}M_C^pM_D^q
 =\frac{\langle c_p,c_q\rangle_{\rm HS}}{T_0}\le D_pD_q.
\]
约定 \(M^0=1\)、\(c_0=P\)、\(D_0=1\)，正阶另定义
\[
 D_n=2^{-n}d_n\quad(n\ge1),\qquad
 d_n=(-1)^n(\operatorname{sech}^4)^{(2n)}(0).
\]
前五项为 \((D_0,D_1,D_2,D_3,D_4)=(1,2,14,188,4016)\)。
这是完整活跃根求和后的原 \(\Pi_0\) 结论；不另宣称逐固定根条件 law 有同常数。
证明、来源与已完成独审分别见 [PG 正文](../work/original-gram-all-component-moments.md)、[来源](../work/original-gram-all-component-moments-source.json)、[独审](../work/review-original-gram-all-component-moments.md)。

## 2. 模型、完整 source 与原 law

适用任意有限 free、零场 pair-Ising 铁磁模型，有限 \(J_e\ge0\)，完整有限 \(w,q\ge0\)。
取 \(F=Gw\)，要求逐坐标 \(q_iF_i\le w_i\)；零边、零率、断开图及重复物理标签均保留。
真实谱帽 \(\|A\|_{\rm op}\le1\) 只在适配活跃块 \(I_*=\{i:q_i>0,F_i>0\}\) 使用。
其中 \(A=\sqrt q\,G\sqrt q\)、\(f_i=\sqrt{q_i}F_i\)，由 \(Af\le f\) 给出该帽。
没有 source 的独立块不贡献原 source tensor；其任意正率不因此获得全图谱帽。
原 \(Q_k=\sum_x w_xG_{xk}Q_{xk}/F_k\)，完整 w 不按 observer 集合截短。
\(Q_{xk}\) 保留 source \(\{x\}\triangle\{k\}\)+vacuum 两整数 current 的完整根组件。
重复 \(x=k\) 仍保根；全部正偶占据及任意整数流保留，零相关渠道依原零分子处理。
令 \(B_C\) 为原带 q 权删除协方差差，\(M_C=\sum_{i\in C}q_i\)，\(g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}\)。
原 \(P_k=2f_kE_{Q_k}B_C\)、\(T_0=\|P\|_{\rm HS}^2\)，在 \(T_0>0\) 时
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
完整 C、D 与全有序活跃 observer 和均保留；Gram 加权后的两组件不假设独立。
\(q_k=0,F_k>0\) 可有裸 Q 渠道，却没有正 Gram 根权；无活跃根时不建立 \(0/0\) law。

## 3. 证明新增费用落在四外端点连通网络

PG14 先在带标号的形式 incidence multigraph 上操作，证明后才赋予物理位点。
圈上必有度至少 4 的因子；选其两个圈端口，圈余部给出不穿该因子的外部连接。
每次 selected-anchor 奇分割将两端口分置两孩子，故两孩子与其余部分仍连通。
两边平行的最短圈也由同一 degree-two 变量连接两孩子，纳入同一证明。
边、内部变量及四外叶数不变，因子顶点增 1，连通圈数 \(\beta\) 恰降 1。
终点四叶树恰有一个 \(U_4\) 核，其余均为 \(U_2\)，不留下 source 之外的闭合 trace。
标量递归 \(K_1=1,K_2=2\) 保留；终点核费用为 2，网络费用遂为 \(\prod_vK_{r_v}/2\)。
selected-anchor 只在度至少 4 时调用；不采用已知失败的任意单 \(U_6\) fixed matching。
原 source 臂的顺序是 \((D_qG)^s w\le w\)，空臂仍包括零率 source 位点。
另三条观察臂才是活跃块上的 \(A^s\) 收缩；根 \(\sqrt{q_k}\) 与 \(f_k\) 转换完整保留。

PG24 对 \(n\ge1\) 的带符号导数 \(\Gamma_n\) 使用全阶删除符号，展开每项非负。
保留一个指定的带标签 partition：一对 i,j 及 \(n-1\) 个指定对角对。
物理标签重复甚至 i=j 时仍只是这一个 partition，不额外乘阶乘；各块贡献一个 2。
因此 \(\Gamma_n\ge2^nf_kE_{Q_k}[M_C^nB_C]=2^{n-1}c_n\)；此处 \(c_n=2f_kE_{Q_k}[M_C^nB_C]\)。
source 两因子的全 Leibniz 系数给 \(\|\Gamma_n\|\le(d_n/2)\|P\|\)，遂有 \(\|c_n\|\le D_n\|P\|\)。
B 仅用对称及逐项非负性质，未当作 PSD；零阶独立用 \(c_0=P\)。
PG27 从原 law 的有限求和精确取得联合矩恒等式，再在完整 tensor 上用 Cauchy–Schwarz。

## 4. 原联合 cosh 预算与固定混合幂 UI

对两个独立选择的参数 \(0\le\eta,\zeta<\pi/\sqrt2\)，正项双级数给
\[
 E_{\Pi_0}\!\left[\cosh(\eta\sqrt{M_C})\cosh(\zeta\sqrt{M_D})\right]
 \le\sec^4(\eta/\sqrt2)\sec^4(\zeta/\sqrt2).
\]
这里“独立选择”指参数可分别取值，不是 \(\Pi_0\) 下组件独立。
\(J_n=\sum_{p=0}^n\binom npD_pD_{n-p}\) 控制 \((M_C+M_D)^n\)。
再取严格更高整数阶，对任意固定非负实数 a,b，\(M_C^aM_D^b\) 在上述有限模型族中统一可积。
这给平方根指数尾的统一控制；小正参数线性 \(\exp(\lambda M)\) 的统一预算继续 OPEN。

## 5. 前提、优先权与独审状态

全阶符号及删除比较采用已合并 AM59 的有限内部证明，固定来源 commit 为 `62990e040e160b802fbe00f9ccb04153aae9182e`。
其归纳由 \(S_{\le m},M_{<m}\) 先推出 \(M_m\)，再推出 \(S_{m+1}\)，不预用同阶待证删除正性。
PG 来源记录保留该前提与旧 E15 selected-anchor 递归的责任；不声称外部论文原证明审计缺口被回填。
PG 的原 \(\Pi_0\) 证明不以 OM 裸 Q 全阶矩作黑箱；本批亦不以第 54 批是否发布作数学前提。
既有 RP／GM／HM 的原 Gram 一阶 2、交叉矩 4、二阶 14、总质量二阶 36 优先权保留。
OC3 的裸 \(Q_k\) 三阶 10 不移作原 \(\Pi_0\) 三阶；PG 的对应三阶系数为 188。
新独审者 MM（/root/advance_matrix_marks）已完成 PG 三件的完整非作者审查：PASS，必修 0，新票 **1**。
root 与 CO（/root/advance_current_occupation）均为实质作者，作者核查及真实接收各新增 **0** 独审票。
review evidence 不另计票，OM／AM59／GM／HM 等历史票不转入 PG；旧 freeze 的原状态不回填。

## 6. 明确保留的目标与七件采用素材

实际正时间共同输出的 \(p_t^{-3}\)、带符号移动 Hessian／四阶 tensor、移动 D 与 \(R_D^2\) 继续 OPEN。
本批不建立无限非局部组件 law；三维临界非高斯共形全标度极限及其全部目标继续 OPEN。
七件均按原字节复制到本 unit 的 work/，原始路径、采用路径、全部身份及检查记录见 [本批来源清单](../input/batch55-source.json)。

| 角色 | 拟采用相对路径 |
|---|---|
| 数学正文 | [work/original-gram-all-component-moments.md](../work/original-gram-all-component-moments.md) |
| 来源 | [work/original-gram-all-component-moments-source.json](../work/original-gram-all-component-moments-source.json) |
| 作者冻结 | [work/original-gram-all-component-moments-author-freeze.json](../work/original-gram-all-component-moments-author-freeze.json) |
| 完整独审 | [work/review-original-gram-all-component-moments.md](../work/review-original-gram-all-component-moments.md) |
| 独审证据 | [work/review-original-gram-all-component-moments-evidence.json](../work/review-original-gram-all-component-moments-evidence.json) |
| 真实作者接收 | [work/original-gram-all-component-moments-author-acceptance.md](../work/original-gram-all-component-moments-author-acceptance.md) |
| 接收证据 | [work/original-gram-all-component-moments-author-acceptance-evidence.json](../work/original-gram-all-component-moments-author-acceptance-evidence.json) |

七件合计 200,215 B、3,828 LF；副本中的历史 pending、零票和本地来源路径原字节保留。

## 7. 本批采用与发布范围

[本批采用核对](../work/review-batch-55.md)核验报告、来源、导航及精确发布范围，不新增PG数学独审票。报告由CO已冻结待整合草案另立本版，root与CO均在作者侧；草案及七件原件不回写。数学内容、来源、独审与接收以[本批来源](../input/batch55-source.json)及其逐件绑定为准。

最终路径集合为11个新文件与3个本unit导航，共14变更；own从945 blobs/19目录/964项变为956 blobs/19目录/975项，942个旧非导航blob原字节继承。其他13个unit及根/共享文件保持原树项。执行时以最新main为父树，成功更新和全部固定raw核验后另立实际收据；不在本来源或报告中预填自己的未来提交。

新增数学事实限于有限零场原Π；实际共同分母、N_CD、移动Hessian、正时间相对张量预算和其后的原三维识别仍需各自证明。本批没有数学枚举、模拟、符号程序或旧测试复跑；程序只作身份、JSON、链接、树和实际发布回读检查。
