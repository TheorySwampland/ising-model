# 第57批来源、角色与采用范围：实际探索成本、残余分量与局部总奇边

本批采用 [AQ 作者稿](../work/adaptive-bubble-quantiles-and-local-total-parity.md)及其[完整非作者审稿](../work/review-adaptive-bubble-quantiles-and-local-total-parity.md)。结论针对原碰撞条件 current 律的精确扩充；原始非高斯共形标度极限联合问题仍开放。

## 1. 采用对象和实际角色

current_six_degree_continuation 完成有限停止转移、完整记录极限、全空间平方核 bubble 与分量数推论。root 参与作者侧停止证明和紧支撑观察者/局部总奇边方向，包括所需势函数比较。二者都是作者贡献，root 的采用复核不算独立审稿。

review_native_initial_cost 未参与 AQ 冻结前推导，在完整 v1 冻结后逐式独立重构 AQ1–AQ20 及全部未编号证明、实际概率律、重复源、退化情况和极限顺序，于 2026-10-08T07:41:52.225993+00:00 冻结完整 PASS，无必修数学修正。其之前对 AB、LQ 的独审按精确版本复用，不增加审稿人数。

| 原冻结对象 | 字节 / LF | SHA-256 | Git blob |
| --- | --- | --- | --- |
| AQ 作者 | 23668 / 233 | 67012dbec18b58db497806be2b6b72c34778fe9adb03418c6695109207fe7b0e | d569d931c9eda694c9b552eca4836286d9e47d72 |
| AQ 完整独审 | 36161 / 303 | 383a7b9c216c64eca5f424d175d20ad299e0da7f559310c6fce413ddcbc90d51 | afa276ada7a4b6fc803f38858f8c4c5698ca92f3 |

[原稿及采用差异](adaptive-bubble-quantile-intake/frozen-manuscripts.json)保存两份原文。采用只加标题后的历史说明，数学正文、display 公式、条件与常数保持。作者冻结时 LQ 尚待最终审稿/采用的语句保留原貌；[历史版本绑定](adaptive-bubble-quantile-intake/adoption-bindings.json)将其准确连接到已发布的第56批 LQ，不倒改历史记录。

root 全文读取作者233 LF、作者来源341 LF/冻结50 LF、独审303 LF、独审来源927 LF/冻结356 LF/版本绑定155 LF；输出曾截断的范围已分别重开补齐。作者22项来源、独审冻结42项文件均按实际字节核查，四个 AB/ABR/LQ/LQR 的采用变换另行逆向验证。字节核查不等于新的全文阅读，具体读段和角色见[完整账本](adaptive-bubble-quantile-intake/source-identities.json)。

## 2. 确定条件律之后的有限停止不等式

对象为有限自由、零场、非负有限耦合的 Ising 图，四个物理标记各按同一非负自源抽样。原 pair-pair 正规化是 \(V_f^2\)，全碰撞概率是 \(D_f/(2V_f^2)\)，所有重复标记均保留。

CK 扩充保留原物理四元组和**整个总整数 current 数组**。完整停止记录 \(\alpha\) 含查询到的零；删除所有已查询边但保留顶点后，剩余图 \(H_\alpha\) 上是一对 fresh vacuum current。给定 \(\alpha\)，可选种子是独立 Bernoulli，且独立于这对 remainder。不能再条件化原 \(K\) 或原个别颜色后继续使用同一 fresh-vacuum 陈述。

在初始固定的种子顺序下，完整探索一个分量后删去它全部顶点，后续在真实诱导补域进行；已覆盖种子跳过。设 \(X_i\ge0\) 是新发现分量的观察质量，
\[
b_i=E[X_i\mid\mathcal F_{i-1}]
=\sum_zg_zG_{\mathcal D_i}(t_i,z)^2,\qquad
M_g=\sum_iX_i,\quad \mathcal A_g=\sum_ib_i.
\]
活跃步数 \(N_{\rm act}\) 恰为触及种子集合的不同残余 vacuum 分量数，包含质量为零的活跃分量；它不是种子重数、原整体 \(K\) 的分量数或大直径分量数。

在累计**可预测成本越界之前**拒绝该步，接受指标 \(I_i=\mathbf1_{\{\sum_{j\le i}b_j\le a\}}\) 是可预测的，且 \(\sum I_ib_i\le a\)。非负性和条件期望给
\[
P(M_g\ge m,\mathcal A_g\le a)\le a/m,\qquad
P(M_g\ge m,\mathcal A_g>a)\ge P(M_g\ge m)-a/m.
\]
该证明只要随机种子列表逐记录有限，不要求平均种子数有限，也不要求质量二阶矩。

## 3. 全空间单根 bubble 与实际临界成本

在同一原临界自由态，以 \(\chi_R=\sum_{\|x\|_\infty\le R}G(x)\) 记 susceptibility。既有红外估计和固定尺度比给
\[
\sum_{\|x\|\le cR}G(x)^2
\le C_c\bigl(u+\chi_R/u\bigr)\le C_c\sqrt{\chi_R}
\]
（取 \(u\asymp\sqrt{\chi_R}\)，超过方块时外部和为空）。两份独立零场 spin 的乘积协方差是 \(G(x-y)^2\)，因此平方核正定。方块自卷积的三角权重配合 Cauchy–Schwarz，将中心 bubble 提升为任意平移根的方块和上界。再用完整 Schwartz 观察者的精确整数方块覆盖，得到
\[
B^*_{g,R}:=\sup_t\sum_zg_R(z)G(t-z)^2
\le C_g\sqrt{\chi_R},\qquad
\mathcal A_{g,R}\le C_g\sqrt{\chi_R}\,N_{{\rm act},R}.
\]
普通 GKS 保证任意实际边洞/点洞补域也受该同一全空间上界控制。这是标量平方核行和，不把协方差算子范数 \(\Lambda_R=O(\chi_R)\) 改成 \(O(\sqrt{\chi_R})\)。

每个固定实数 \(R\) 先完成原完整记录的自由外框极限。FE/SX 的可数原记录 TV、CK 在每个有限记录上的类别核及 \(\ell^1\) 观察者尾给逐记录 \(\mathcal A_n\to\mathcal A\)。事件先留 \(\varepsilon\) 余量再用可数 Fatou，避免擅传移动阈值。AB/VC 的固定 \(R\) 二阶上界只用于第一矩 UI，最后得到
\[
\widetilde E_R\mathcal A_{f,R}=\widehat E_RM_{f,R}\le C_f\chi_R.
\]
这不是统一 \(\chi_R^2\) 二阶预算。LQ56 同源正分位与停止不等式进一步给原扩充律下、全部充分大实数 \(R\) 的共同事件
\[
M_{f,R}\ge u_f\chi_R,\quad
\mathcal A_{f,R}>c_f\chi_R,\quad
N_{{\rm act},R}>c_f\sqrt{\chi_R},
\]
其概率一致为正。

## 4. 原源律下的局部总奇边共同分位窗

在 \(f\) 的固定正核心立方体 \(P\) 内选 \(0\le h\le1\)、\(h\in C_c^\infty(P)\)、\(h\ne0\)，使 \(f\ge m_0h\)。源仍是四个 \(f_R\)，只把观察权重改成 \(h_R\)。正锥四阶根 Minkowski 和整数平移覆盖给 \(D(h_R)\asymp D(f_R)\)，而
\(\Phi_{h_R}(f_R)\ge m_0^4\Phi_{h_R}(h_R)\ge c\chi_RD(f_R)\)。
这里源比较是四个 \(m_0\)；对正核心常数观察者的直接下界则数五个因子，不能混淆。

LQ 的 dominated-observer 版本给 \(M_{h,R}\) 的 \(\chi_R\) 正分位。MQ 在原四个 \(f_R\) 与独立观察者 \(h_R\) 下给
\[
\widehat E_R(M_{h,R}-121O_{h,R})_+\le C_{f,h}R=o(\chi_R).
\]
只用已保留的非严格 \(\chi_R\ge cR^{4/3}\)，不另设 SQ 子列或纯幂。结合停止不等式与第一矩 Markov，可在一个概率一致为正的共同事件上同时得到
\[
|B_K\cap P_R|\ge c\chi_R,\quad
c\chi_R\le M_{f,R},\mathcal A_{f,R}\le C\chi_R,\quad
N_{{\rm act},R}\ge c\sqrt{\chi_R}.
\]
这里 \(B_K\) 是**总 current 奇边**所邻接的顶点；不同残余分量不必全在 \(P_R\)，也未证明有大直径或 native 容量。

## 5. 来源与未关闭的主问题

主要机制来自 peer3.3.2 的 CK、VC、SX、MQ 与原 unit 的 OC/MS；不可变 commit/blob 及真实读段均在作者/独审账本。root 在相邻 LQ 接续全文读 LQ、其独审、SX/SXR、MQ/MQR、FM、PC；OC本次只新读235–290，MS只新读1–140。独立 reviewer 新全文读 CK352/CKR158、VC240/VCR179、MQR199与AB190；其 HP 当前与此前合计1–365/474，不宣称全文。其余精确已读全文按相邻 LQ 身份复用，原始 DSS/DLQ 及临界屏障/红外/增长阅读深度保持，未将角色间的阅读记录混合。

第56批 [发布回执](publication-batch56.json)与[论坛交流核验](forum-observation-batches54-56.json)随本批保留。论坛只报告已发布 LQ56、CS55、AB54，正文和 README 已核验；本批没有再次发帖。新 peer332 第46批属于下一轮接续背景，不因远端出现就成为 AQ 前提。

仍需控制 \(E M_R^2\)、\(E\mathcal A_R^2\) 及等价负六阶预算；正分位窗口允许罕见大值。取消碰撞条件时仍有
\(\mathbf Q_R(E_4\cap A)=\delta_R\widehat{\mathbf Q}_R(A)\)，而 \(\inf_R\delta_R>0\) 未证。原单色 native 几何、完整 hard 恢复、Gaussian/erasure 共同 hard 尾为零、固定纯幂全实数网格场/全部 Schwartz 矩和完整非高斯共形/OS联合目标继续开放。
