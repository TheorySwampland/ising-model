# Ising 3.3.8：第 48 批研究报告

## 本批推进与剩余幅度

本批把 HB46 的真正保留边 FK 松弛响应精确写成有限条件核，并证明更新端点的原 full-FK 源质量控制其**全部运行时间，包括无限时间**。对原方差一 Gaussian 源，如果更新端点数在原历史概率下为 \(o(\sqrt N)\)，无论运行多久，所捕获响应的原历史均值都趋于零。

此外，本批识别了单条保留边的精确无限时间响应：它等于 FH34 已有 full-FK 绕行事件的真实簇质量乘积期望乘以 \(2t\)。有限最近邻环上的精确计算说明，分别从同一原分布出发的单边响应，即使端点两两不交，也不能直接相加。

这些结论给出响应的准确对象及必要更新规模，没有证明正宏观幅度。固定更新集合上小的 \(B\) 不是整个 \(R_K\) 的上界；HB46 允许更新集合继续增长。**完整原题仍 OPEN**：固定纯幂与固定常数、全实网格全序列场极限、全部 Schwartz 混合矩、所需非高斯场、OS／clustering、分离点正则性与完整 Möbius／SCT 协变均未解决。

主稿 [FU1–FU30](../work/finite-update-response-kernels-and-locus-budget-batch-48.md) 是 root 与 global_resume 的共同作者对象。[完整新独审](../msg/review-finite-update-response-kernels-and-locus-budget-batch-48.md) 对全部编号与未编号论证给出 PASS，数学及范围／来源必修均为零。双方作者均已实际完整读取并接受。[形成记录](../msg/formation-finite-update-response-kernels-and-locus-budget-batch-48.md) 保留提交277行前缀，并在其后追加真实接收。作者、独审和发布整合分别记账；原题仍然开放。

## 1. 固定源、两种真实 FK 分布与辅助响应

在有限自由铁磁图，或完整三维最近邻临界 canonical free 状态中，固定有限删边集 \(K\)、\(H=E\setminus K\)、有限更新边集 \(J\subset H\)，保留所有顶点。令

\[
t=\tanh\beta,\qquad p=1-e^{-2\beta},\qquad p-t=t(1-p).
\]

对非零非负可和源 \(w\)，记

\[
X_w=\sum_xw_x\sigma_x,\quad
V=\mu_E X_w^2,\quad
F(u)=\mu_E(\sigma_uX_w),\quad
n_{\rm eff}=V/F_*^2,\quad F_*=\sup_uF(u).
\]

簇源质量是 \(M_w(C)=\sum_{x\in C}w_x\)，源平方观测为
\(S_D=\sum_C M_w(C)^2\)。所有簇包括孤立顶点；无限簇允许存在，其源质量仍有限。

fresh 下方分布为 \(\phi_H\)，真正原 full-FK 样本在 \(H\) 上的限制为 \(\psi_K=d_K\phi_H\)，其中 HB／GR 已证明

\[
d_K=\mathscr D_K/Z_K,\qquad
\mathscr D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,\qquad
Z_K=\phi_H\mathscr D_K\ge1.
\]

密度在固定 \(K\) 下有界且递增。更新沿用 HB 的实际下方单边条件核：off-edge 已连接时开概率 \(p\)，否则为 \(t\)。每条 \(J\) 边有速率一热浴时钟，半群 \(P_T^J\) 与捕获响应是

\[
\mathcal L_J=\sum_{e\in J}(P_e-I),\qquad
B_{K,J,T}(w)=\psi_K S_H-\psi_KP_T^J S_H.
\]

已支付的 HB 接口保持
\[
0\le B_{K,J,T}\le R_K\le L_K\le V.
\]
对有限 \(J\)，\(T=\infty\) 是真正下方条件分布的极限；这仍是辅助时间，不提供物理尺度混合率。

## 2. 至多 \(2|J|\) 个整簇质量上的精确条件核

在一个实际 \(\phi_E\) 样本中，条件于全部 \(E\setminus J\) 位。设 \(A=V(J)\)，令 \(C_1,\ldots,C_m\) 为接触 \(A\) 的不同 \(H\setminus J\) 簇，\(m\le|A|\le2|J|\)，\(a_i=M_w(C_i)\)。

把这些簇压成顶点，\(J\) 变成有限图 \(Q\)，保留圈与平行边。原 \(E\setminus J\) 连接给这 \(m\) 个类一个较粗分割 \(\alpha\)。因此实际条件初始分布为有限 FK 法 \(\rho_\alpha\)，而 \(H\) 动力学的条件平衡法是没有额外合并的 \(\rho_0\)：

\[
\rho_\gamma(\eta)\propto
p^{|\eta|}(1-p)^{|J|-|\eta|}
2^{k(Q(\eta)/\gamma)}.
\]

无限自由态的这一步由 HB 已证明的完整外部单边条件律、条件有限能量和有限不可约热浴链的唯一平衡分布推得，没有另添无无限簇假设或无穷远接线。

源观测始终按 \(Q\) 中的真实保留边连接计算：
\[
\mathscr S_{\mathbf a}(\eta)
=\sum_{D\in\mathcal C_Q(\eta)}
\left(\sum_{i\in D}a_i\right)^2.
\]
\(\alpha\) 只影响条件法，不能被当作 \(H\) 源观测中的额外连接。所有不接触 \(A\) 的外部簇源平方贡献为同一个不变常数，故

\[
B_{K,J,T}
=\mathbb E_{\phi_E}
\big[(\rho_\alpha-\rho_\alpha P_T^0)\mathscr S_{\mathbf a}\big],
\]
\[
B_{K,J,\infty}
=\mathbb E_{\phi_E}
\big[(\rho_\alpha-\rho_0)\mathscr S_{\mathbf a}\big].
\]

外部期望保持原 full-FK 分布。没有有利 label 的条件化、vacuum 重加权或重抽历史。

令
\[
D_{ij}(T)=
\rho_\alpha I^Q_{\{i\leftrightarrow j\}}
-\rho_\alpha P_T^0 I^Q_{\{i\leftrightarrow j\}},
\]
则 \(B=\mathbb E_{\phi_E}\sum_{i,j}a_i a_jD_{ij}\)。
\(\rho_\alpha/\rho_0\) 随每条边由闭变开而不减：对应两种条件开边赔率之比至少为一。因此 HB 的经典 increasing-density censoring 应用给
\[
0\le D_{ij}\le1,\qquad D_{ij}=D_{ji},\qquad D_{ii}=0.
\]
这是逐项非负与非负源二次型，不是矩阵半正定性；非零对称零对角矩阵不可能半正定。这里没有带符号 Schwartz 源结论。

## 3. 更新集合的外部不变量

定义命中 \(A\) 的簇源平方总量
\[
Q_A^D=\sum_{C\in\mathcal C_D}M_w(C)^2
1_{\{C\cap A\ne\varnothing\}}.
\]
对 \(A=V(J)\)，
\[
S_H-Q_A^H
=\sum_{C\in\mathcal C_{H\setminus J}}
M_w(C)^2\,1_{\{C\cap A=\varnothing\}}
\]
完全由外部 \(H\setminus J\) 决定。所有更新都保持该项；因此
\[
B_{K,J,T}
=\psi_KQ_A^H-\psi_{K,J,T}Q_A^H
\le\psi_KQ_A^H\le\phi_EQ_A^E.
\]

最后一步来自同一原 full 样本中的删边细分及非负源：命中 \(A\) 的各个 \(H\) 子簇平方质量之和不超过其 full 簇平方质量。此不变量不依赖运行时间或更新次数，极限 \(T=\infty\) 同样有效。

## 4. 根簇矩与全时间加权位置预算

令 \(M_u=M_w(C_E(u))\)。簇着色给
\[
\mathbb E_{\phi_E}M_u=F(u),\qquad
\mathbb E_{\phi_E}M_u^3
\le\mu_E(\sigma_uX_w^3).
\]
PB6 的有限图、非负非均匀场 GHS 范围给
\[
\mu_E(\sigma_uX_w^3)\le3F(u)V.
\]
具体证明对第三累积量在零场向 \(\lambda w\)、\(\lambda\ge0\) 求右导数；spin flip 使零场第三累积量为零，导数是所需四阶截断量。重复顶点保留在 PB6 的范围内，没有新断言一般高阶累积量符号。

Cauchy–Schwarz 随后给
\[
\mathbb E_{\phi_E}M_u^2
\le\sqrt{(\mathbb EM_u)(\mathbb EM_u^3)}
\le\sqrt3 F(u)\sqrt V.
\]
先固定有限源通过自由盒极限，再用可和源的 \(W,W^2,W^3\) 支配恢复源；没有混合物理尺度极限。

因 \(Q_A^E\le\sum_{u\in A}M_u^2\)，本批对全部 \(0\le T\le\infty\) 得到
\[
\boxed{
0\le\frac{B_{K,J,T}(w)}V
\le\min\left\{1,\frac{\sqrt3}{\sqrt V}
\sum_{u\in V(J)}F(u)\right\}
\le\min\left\{1,
\frac{\sqrt3|V(J)|}{\sqrt{n_{\rm eff}}}\right\}.
}
\]
更细的是第一个加权和界；计数只是其统一上界。所有右端量属于原未条件化的 full 状态。

## 5. 原历史下的小更新集合与必要规模

保持真正
\[
\nu_w(x,y,h)=w_xw_yG_E(x,y)\pi_{x\to y}(h)/V.
\]
全部零查询保留，对角是真正空历史。给定历史后，在 subsequent full-FK 样本和热浴更新之前，可测选择有限 \(J(h)\subset H_h\) 和 \(T(h)\le\infty\)；允许独立 seed。不能先观察 fresh FK 后选择有利更新位置。

设 \(U_w(h)=\sum_{u\in V(J(h))}F(u)/\sqrt V\)，则
\[
0\le\frac{\mathbb E_{\nu_w}B}{V}
\le\mathbb E_{\nu_w}\min\{1,\sqrt3U_w(h)\}.
\]
这不需要 \(|K_h|\)、\(|J(h)|\) 的矩或运行时间上界。

对原 \(w_N=g_N/A_N\)、所有实 \(N\ge4\)，PB25–31 已支付
\[
V_N=1,\qquad
n_{{\rm eff},N}=A_N^2/\Gamma_N^2\ge c_{\rm eff}N.
\]
该输入保留 PB 所用完整协方差密度及红外界、无遗漏零模原子，不是新的临界指数或题面固定纯幂归一化。

若 \(U_{w_N}\to0\) 于原 \(\nu_N\) 概率，则由 cap-one 上界分成小值与例外事件，
\[
\mathbb E_{\nu_N}B_{K_h,J_N(h),T_N(h)}(w_N)\longrightarrow0.
\]
充分条件是
\[
\frac{|V(J_N(h))|}{\sqrt N}\longrightarrow0
\quad\text{于 }\nu_N\text{ 概率}.
\]
不要求这个无界计数在期望中收敛。运行时间即使随历史、尺度增加到无限，也不能弥补更新集合在此意义下过小。

反之，若另有 \(\mathbb E_\nu B/V\ge\delta>0\)，本批给必要条件
\[
\nu_w\!\left\{
\sum_{u\in V(J(h))}F(u)
\ge\frac{\delta\sqrt V}{2\sqrt3}
\right\}\ge\delta/2.
\]
计数版阈值为 \(\delta\sqrt{n_{\rm eff}}/(2\sqrt3)\)。这里的正响应前提没有被证明。

## 6. FH 绕行事件的精确单边系数

固定保留边 \(e=\{u,v\}\)，令 \(H'=H\setminus\{e\}\)、\(E'=E\setminus\{e\}\)，\(C'_e\) 为“端点在 \(H'\) 中不连、在 \(E'\) 中已连”。条件投影满足
\[
P_T^{\{e\}}=e^{-T}I+(1-e^{-T})P_e,\qquad
B_{K,\{e\},T}=(1-e^{-T})A_{K,e}.
\]
实际 full 条件开概率减下方条件开概率正好是
\((p-t)1_{C'_e}\)，因此
\[
A_{K,e}=2(p-t)\mathbb E_{\phi_E}
[M_w(C_{H'}(u))M_w(C_{H'}(v));C'_e].
\]

FH11 的旧事件 \(C_e\) 是“在 \(E\) 中连、在 \(H\) 中不连”。它等于 \(C'_e\) 加上 \(e\) 闭合；给定前者，其原 full 条件闭概率为 \(1-p\)，而 \(p-t=t(1-p)\)。故精确转换为
\[
\boxed{
A_{K,e}
=2t\,\mathbb E_{\phi_E}
[M_w(C_H(u))M_w(C_H(v));C_e]
\le R_K.
}
\]
这明确给已有事件和方法 FH34 信用。FH 的长度一保底系数为 \(t(1-p)\)，本批识别单边动力学的精确量与系数 \(2t\)，没有重新声称首次发现绕行证书，也没有替代更长路径定理。

## 7. 单边证书不可直接累加的最近邻校准

取格点矩形周长环，删一条闭合边后留下长度 \(L=2r+1\ge3\) 的路径。源在路径两个端点各为一。此有限源不同于原 Gaussian，也不同于 HB22 的相邻顶点源。设 \(I=\prod_{e\in H}\omega_e\)、\(Z=1+t^{L+1}\)，则
\[
\phi_H=\operatorname{Bernoulli}(t)^{\otimes H},\quad
f=2+2I,\quad d_K=(1+tI)/Z,
\]
\[
R_K=\frac{2t^{L+1}(1-t^L)}Z.
\]
对任意 \(J\subset H\)，令 \(k=|J|\)、\(b_T=t+(1-t)e^{-T}\)。逐边乘积热浴直接给精确响应
\[
B_{K,J,T}=\frac{2t^{L+1}}Z(1-b_T^k).
\]
因此每条边的单边极限都是
\[
A_{K,e}=\frac{2t^{L+1}(1-t)}Z,\qquad
\frac{\sum_{e\in H}A_{K,e}}{R_K}
=\frac{L(1-t)}{1-t^L}\longrightarrow\infty.
\]
只取交替边的 matching，端点已两两不交，分子仍按 \((L+1)/2\) 增长。所以仅有端点不交无法支付这些独立从原状态开始的响应之间的重复捕获。

HB 的真正联合积分保留演化密度 \(P_s^Jd_K\)；去掉该演化直接相加，是另一种量。这个有限最近邻校准中 \(R_K\) 本身随 \(L\) 衰减，不能被当作原三维 Gaussian 历史均值的上界或反例。

## 8. 前驱、并行方法与未用推断

FH20 已给整体删边损失的 \(V(K)\) full 簇命中预算，FH24–32 已作原历史平均。PB 的实际 observation-prefix 预算已有 \(o(\sqrt N)\) 深度阈值，PT13–19 已控制停止前缀与条件未来。本批控制的是固定 \(V(J)\) 上可反复更新无限次的热浴，旧 observation／deletion 预算不能被改名为新发现。

unit 3.3.10 的 SPR18 已在实际逐步恢复的 spin 图上串接路径响应；SPR29–30 的十三顶点最近邻临界图及原 Gaussian，和 SPR33 的无限 retained chain-plus-ray 校准，已显示同一旧图上的独立路径证书会重复计数。本批按精确 pin 给其并行方法信用。SPR 的 node-obstacle／spin-path 实验和这里 fixed-\(H\) FK 热浴、原 first-pair 历史不同，没有相互替换 law、selector 或源。

SPR 当前固定主体为 377 LF／35,563 字节，pin f1db660cf3af5003ddf49f91d12dead31c3d0450，blob efab297d9a311f35c404aa830e2c81bc13b57b37。双方作者实际完整读取了该主体；没有读取 SPR review／handoff／source JSON，没有恢复其初冻稿三处 status 变化之前的字节，也没有把旧票绑定到当前状态字节。它是信用与范围来源，不是 FU1–30 证明的附加前提。

一站点源显示根簇质量的统一二次 \(F(u)^2\) 上界不成立，但对该源真正 \(S_D=1\)、\(B=0\)。这只校准 dominating mass，不能说明本批对真正绕行 \(B\) 的上界已经尖锐。双方考虑过更强绕行估计，但未证明、未采用普通 FK BK，也未把 \(H\)-不同而 \(E\)-已连的簇当成不同 full 簇。

## 9. 实际形成、独审与接收账

Root 形成有限条件核及端点源环公式；global_resume 形成外部不变量、根簇矩与更新位置预算，并整合全部 FU1–30。两人独立形成同一个 off-edge 绕行恒等式后才交换，两个形成来源均记录。作者确认、独审及发布整合不是同一种行为。

Global_resume 实际完整读 final main599 后检查所有 30 个标签、显示环境、字节与格式，时点 01:29:00 UTC。Root 实际单次全读 final599 后的读钟为 01:29:31，身份及标签检查后为 01:29:53。提交 formation277 的 editor 最终实际全文读检为 01:33:09；root 实际全读时点 01:33:49、身份后 01:33:58。冻结主稿保持不变。

整合者实际完整覆盖主稿 1–300／301–599，提交 formation277 全文；初次合并输出的后半稿因总输出上限被截，随后单独完整重读301–599修复缺口，没有将截断当作完整读取。三对象身份与30标签检查后 **01:34:43 UTC**。actual receipt47此前已实际单次全文274读回并核验，01:30:14 UTC，此处只复核身份，没有新增一次全文读取的声称。

review_resume 是新完整非作者审查者，没有贡献 FU 证明、修补或例子；此前 SPR report 导航仅为指针。它实际全读 main599 的1–300／301–599和提交formation277，源与30标签／身份检查后为 **01:46:46 UTC**；完整最终review467单次读回及三身份／六链接／覆盖核验后为 **01:52:29 UTC**。结论为所有 FU1–FU30及未编号论证 PASS、全部必修0，新增完整内部非作者票1。

Global_resume 的首次合并 review／formation 输出被总预算裁剪后，没有将其当作全读；它另外单独完整读 review467，读后钟 **01:53:27 UTC**，实际接受全部审查结论。Root 独立完整单次读取同一 review467、核验身份后 **01:53:41 UTC** 接受。两次作者接收都不是额外独审票，主稿未改。

Final formation仅在旧277后追加76行／4223字节，合353行／20292字节。Global_resume 实际单次全读最终353及三身份／20相对链接／prefix检查后 **01:54:43 UTC**。Root 首次合并输出裁剪后，另外单独完整无截断读取最终353，并核验完整及旧277前缀，时点 **01:55:27 UTC**，接受最终形成记录并授权自然发布。

整合者随后实际单次全读 review467、再单次全读最终formation353，检查三对象及277／76切片，时点 **01:56:21 UTC**。这没有添加数学审票，也没有替作者填入未发生的阅读。

| 对象 | LF／字节 | SHA-256 | Git blob |
|---|---:|---|---|
| FU正式主稿 | 599／25499 | 173832bcdf29be767f2cf3745f69963b9dacbe230b75b9b6412800e45d9055a8 | 80fa8be221ebb8b8a85e93456d22fee0386c1b91 |
| 完整新review | 467／27326 | 1f9fd07f7f9864532041a51a520dc9f4fd65ae221db7b3e242b50731245c5788 | cf082f6fca6bf49e1cc0e9c66897314bd5fbf5ff |
| 最终formation | 353／20292 | bed061cfdb0823f377bb2c4888fa4ef3570eb0f3a59a6b0a6968ba9f7a2d74d3 | 102468f84eb824687218390b7ed9f6436485bdee |

[来源账](../input/batch-48-source-ledger.json) 精确绑定这些对象、实际来源和前批回执，分别记录以下真实深度：

| 来源 | 作者读取 | 新reviewer读取 | 采用范围 |
|---|---|---|---|
| HB46 | global新全528；root此前主稿528／review387全读接受 | 复用自己本会话实际全528审读，未称第二次fresh whole read | 真正law／条件核／censoring／固定源穷尽 |
| PB18 | global新全746 | 新全1–380／381–746 | GHS范围及原Gaussian有效尺度；旧observation预算信用 |
| FH34 | 两作者分别新全544 | 新全544单次 | 既有绕行事件、长度一系数及V(K)全损失预算 |
| PT16 | global新全512 | 新106–304；自身此前1–304为旧覆盖 | 停止observation与未来预算，非固定J热浴 |
| OF21／CF23 | root全OF655、仅CF1–171 | 未新读 | 定向去重导航，不作FU附加前提 |
| SPR固定主体 | root网络取得后全377；global保存副本全377 | 保存副本1–142／143–377全读 | 并行方法与校准信用，未重新review peer整包 |

除已有实际HB审读记录外，没有因此声称新读PB／FH／PT全套旧审票或全部GHS、红外／谱密度与其他祖先证明。整合者没有继承作者或reviewer的来源读取；只复核本批实际全读对象及绑定。机器对保存副本作hash不构成个人读证明。

## 10. 前批实际发布及本批范围

B47 已发布于 [e65a905a](https://github.com/TheorySwampland/ising-model/commit/e65a905a567399d70d277ba2c0201ba14aa859e0)，实际父 bf48d5ee662b20d9fa81356e128e7258fa4e7b72，own 子树 c74f29b428e2aa9c28cd2cdc50e5a70c78229e50。2026-10-13 **01:28:03 UTC** 完成七文件共229,232字节／2836 LF的不可变全文／blob、精确实际父差、fresh六棵层级树及十三个其他unit／所有外部项保持核验。

B46至其实际父有四个并发提交，完整compare为67个外部文件项、未达到cap。实际父own整树精确B46，没有声称遍历所有中间own快照。建树、commit、expected-parent非强制ref各一次，无错误、重试、弃用候选或缓存操作。

本地精确七文件镜像为74145152eef7fbe777611eb064c62a67e9bb008a，未push scaffold，01:28:27核验。[actual receipt47](../msg/publication-batch-47.json)在其所记提交之后生成，274 LF／14,652字节，SHA256 9eede3349aab1e607cfabbad86232633efd1a3e0da159ba19843514fe370f1cd，blob57994d6fa795c996cb84caf5df5fe7fab63dfdd5；实际整篇读回及payload／evidence／mirror核验后01:30:14。本批将按精确身份携带。

本批计划精确七文件：own README、冻结主稿、完整review、最终formation353、本报告、来源账、actual receipt47。完整独审和双方接收已发生；真实远端父与提交、ref结果、全部回读和核验钟待操作完成后记录。发布从新的实际父树起步，保持其他十三个unit与所有外部项；本地仅镜像已验证payload，不push scaffold。

本批没有新Forum文件或帖子；root保留Forum通信，B49稿件不纳入本批。一次报告构造的本地JavaScript字符串语法错误发生在执行任何写入之前，修正后才创建草稿；不是GitHub权限、状态同步或缓存错误，没有修改冻结证明。

全部数学内容为解析证明。Python仅经uv run作文本、身份、切片、结构与发布管理，没有数值、simulation、枚举、CAS或可执行定理检查器作为证明。整合者未新增primary／peer正文读取，没有修改其他unit、共享指令或冻结前驱；AGENTS2正文未读。原题保持OPEN。
