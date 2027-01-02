# Ising 3.3.8：第 47 批研究报告

## 本批推进与幅度缺口

本批在原 critical nearest-neighbor Ising 的真实 source-pair 历史、独立 vacuum 限制和 fresh 删图 FK 实验中，证明可行奇偶约束的准确秩依概率趋于无穷。进一步，原 Gaussian 方差一源的全局修复成本恰等于零的概率具有 \(\Theta(\Gamma_N^{-1})\) 阶，因此成本严格正的概率沿全实 \(N\) 趋于一。

同时，本批给出完整立方晶格上的确定删边校准：使用完全相同的原 Gaussian 源和固定删边下的真实 \(q_K,\phi_H\)，秩依概率发散、成本严格正的概率趋于一，可以与成本及真正外部响应都趋于零并存。该校准的删边集是确定选择，不声称原历史通常产生它。两部分合在一起，明确区分“恰零原子的消失”和“固定正阈值上的宏观质量”。

场论层面的剩余任务是原历史下的实际源质量／响应幅度。已有四阶缺损接口需要统一正的响应均值或固定正阈值事件；仅有秩增长和严格正概率趋一不足以支付它。**完整原题仍 OPEN**：固定纯幂、全实网格场极限、全部 Schwartz 混合矩、非高斯场、OS／clustering 和完整 Möbius／SCT 协变均未解决。

主稿 [FI1–FI24、TC1–TC14](../work/fresh-parity-rank-and-tail-calibration-batch-47.md) 将保存的两个 scratch 论证合为新的正式对象。[完整新审](../msg/review-fresh-parity-rank-and-tail-calibration-batch-47.md) 对所有论证给出 PASS、必修 0，当前责任作者已实际全读接受，见[形成与真实接收](../msg/formation-fresh-parity-rank-and-tail-calibration-batch-47.md)。原数学形成、当前重构、独立新审与根编辑接收分别记录；旧 scratch 消息不替代新审。

## 1. 原分布与准确可行秩

令 \(E\) 为三维完整最近邻晶格、\(K\subset E\) 有限、\(H=E\setminus K\)，所有顶点保留。固定临界 \(\beta_c\)，记

\[
t=\tanh\beta_c,\quad p=1-e^{-2\beta_c},\quad
\alpha=\frac{t^4}{1+t^4},\quad
\delta=(1-p)^5.
\]

vacuum 限制与 fresh lower FK 条件独立，前者保留精确权重

\[
q_K(B)=\frac{t^{|B|}g_{\partial B}}{Z_K},
\qquad g_A=\phi_H(I_A),\quad Z_K\ge1.
\]

既有 LP43／QF45 给出可行支持空间 \(\mathcal S_K\) 由单 plaquette 限制向量生成。对固定下方配置，\(A_\omega\) 把 \(K\) 边标签送至其边界在各下方簇中的奇偶。准确秩是

\[
r_K(\omega)=\operatorname{rank}(A_\omega|_{\mathcal S_K})
=n_K-k_K-(c_H-1).
\]

其中 \(n_K\) 是接触 \(V(K)\) 的下方簇数，\(k_K\) 是用全部 \(K\) 边连接这些簇所得有限商图的分量数，\(c_H\) 是确定删图分量数。必须保留 \(c_H-1\) 的修正；这不是不受约束的合并次数。空 \(K\) 时准确秩为零。

QF45 的真实线性纤维界逐配置给出

\[
\alpha^{r_K}
\le\sum_{B\subset K}q_K(B)I_{\partial B}(\omega)
\le(1-\alpha)^{r_K}.
\]

GR42 的全局修复成本为所有有限可行 \(H\) 奇偶修复上的源平方增量下确界。源在所有可能标记端点严格正时，QF45 已证明该成本为零当且仅当标记在每个下方簇中已偶。因此上式成为真实 \(q_K\) 加权零成本概率界。一般带零源只能保留奇偶事件结论。

## 2. mixed 界面的 fresh 孤立与恒等子矩阵

设

\[
\mathcal B(K)=\{v:0<\deg_K(v)<6\},\qquad b(K)=|\mathcal B(K)|.
\]

每个 mixed 顶点可选一个包含异色垂直边对的 unit plaquette，其 \(K\) 限制在该顶点有奇边界。沿用 VI39 的模三分色，在最大颜色类选择 \(n\ge b/27\) 个顶点，其所选 plaquette 顶点集两两不交。

选中顶点 \(v_i\) 的保留星 \(T_i\) 有一至五条边。令 \(J_i\) 表示该星全部闭合。FK 单边条件闭概率至少 \(1-p\)，因此

\[
\phi_H(J_i=1\mid\text{全部 }T_i\text{ 外边})
\ge(1-p)^{|T_i|}\ge\delta.
\]

无限体积版本先在有限自由盒中对非负外部柱函数证明积分不等式，再通过自由柱分布极限和单调类。此处不需要无无限簇或簇体积尾。

各保留星虽不独立，逐次条件下界足以给 \(X=\sum_iJ_i\) 的 Laplace 界：

\[
\mathbb E_{\phi_H}z^X
\le(1-\delta+\delta z)^n,\qquad 0\le z\le1.
\]

若 \(J_i=1\)，下方存在 singleton 簇 \(\{v_i\}\)。把这些 singleton 作为 \(A_\omega\) 的行、相应可行 plaquette 向量作为输入列，得到逐配置恒等子矩阵：对角为一，非对角因 plaquette 顶点不交而为零。故

\[
r_K(\omega)\ge X(\omega).
\]

这个子矩阵是在真实可行支持内构造。删图确定孤立顶点若 \(K\)-degree 为六，不是 mixed 顶点，不会被误计为新的可行约束；因此没有绕开准确秩中的分量修正。

令

\[
a_{\rm F}=\delta/54,\qquad
\gamma_{\rm F}=\delta(1-\log2)/54,\qquad
\lambda_0=\delta\alpha/27.
\]

于是本批固定 \(K\) 的结论为

\[
\begin{aligned}
\mathbb E_{\phi_H}z^{r_K}
&\le e^{-\delta b(K)(1-z)/27},\\
\phi_H(r_K\le a_{\rm F}b(K))
&\le e^{-\gamma_{\rm F}b(K)},\\
\sum_Bq_K(B)\phi_H(I_{\partial B}=1)
&\le e^{-\lambda_0b(K)}.
\end{aligned}
\]

空 \(K\) 的等号和非整数阈值均已处理。最后一式在端点严格正源下等于零全局成本的概率界；它不适用于任意带零 far mask 的双向识别。

## 3. 原历史下的秩增长

保留原方差一 Gaussian 源

\[
g_N(x)=e^{-|x|^2/N^2},\quad
A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad
w_N=g_N/A_N,\quad
\Gamma_N=\sum_xg_N(x)G_E(0,x).
\]

它是原来的方差归一化，不是题面需要的固定纯幂。对每个实 \(N\ge4\)，历史仍为

\[
\nu_N(x,y,h)=w_N(x)w_N(y)G_E(x,y)\pi_{x\to y}(h).
\]

所有零查询保留，对角历史真正为空。每个 \(h\) 条件下分别采 fresh \(\phi_{E\setminus K_h}\) 和独立真实 \(q_{K_h}\)。记 history/fresh 边际为 \(\mathbf U_N\)，三重实际实验为 \(\mathbf J_N\)。

VI39 已证明 mixed 界面的下尾、Laplace 估计、真实对角阶及 Gaussian 输入：

\[
\nu_N(b\le B)\le
\min\{1,C_b(1+B)^2/\Gamma_N\},
\quad
\mathbb E_{\nu_N}e^{-\lambda b}
\le \frac{C_b}{\Gamma_N}
\frac{1+e^{-\lambda}}{(1-e^{-\lambda})^2},
\]

\[
\nu_N(x=y)\asymp\Gamma_N^{-1},
\qquad \Gamma_N\ge c_\chi N^{4/3}.
\]

最后一个 lower bound 保留 VI 经 NG24 所注明的来源，未在本批重新认领为新临界指数估计。

以下记 \(F(\lambda)=(1+e^{-\lambda})/(1-e^{-\lambda})^2\)，即上式已经支付的 Laplace 因子。

把历史按 \(b\le m/a_{\rm F}\) 分开，先使用固定 \(K\) 的 fresh 秩下尾，再作真正 \(\nu_N\) 平均，得到某固定 \(C_r>0\)：

\[
\mathbf U_N(r_{K_h}\le m)
\le\min\{1,C_r(1+m)^2/\Gamma_N\}.
\]

因此准确 fresh 秩在全实 \(N\to\infty\) 下依概率发散；更一般，若 \(m_N=o(\sqrt{\Gamma_N})\)，则低于 \(m_N\) 的概率趋零。它不是 VI39 的 vacuum 边界计数 \(|\partial B|\)。证明不需要 \(\mathbb E|K_h|\) 或 \(\mathbb E r\) 有限。

空对角提供零秩下界，固定 \(K\) 的 Laplace 界提供上界，因而 \(\mathbf U_N(r=0)\asymp\Gamma_N^{-1}\)。本批没有声称零秩事件恰好就是对角。

## 4. 原全局成本恰零原子的阶

原 \(w_N\) 在所有顶点严格正，因此每个有限 \(K_h\) 都满足零成本判据。记实际成本

\[
G_N(h,\omega,B)=
\mathfrak g_{\partial B}^{E\setminus K_h}(\omega;w_N).
\]

真实对角贡献给下界，固定 \(K\) 的指数界经 VI39 Laplace 输入给上界：

\[
\frac{d_-}{\Gamma_N}
\le\mathbf J_N(G_N=0)
\le\min\!\left\{1,\frac{C_bF(\lambda_0)}{\Gamma_N}\right\}.
\]

所以

\[
\mathbf J_N(G_N=0)=\Theta(\Gamma_N^{-1})=O(N^{-4/3}),
\qquad\mathbf J_N(G_N>0)\longrightarrow1.
\]

这些结论控制恰零原子，没有给出任何固定 \(a,p>0\) 使
\(\liminf_N\mathbf J_N(G_N\ge a)\ge p\)，也没有正均值下界。正数可以随尺度趋零；有界高矩同样不能从严格正概率中制造幅度。下面的完整模型校准使这一限制成为具体可验证的几何现象。

## 5. 同一完整晶格内的尾部校准

取 \(U_R=\{x:\|x\|_\infty\le R\}\)，删掉所有至少一个端点在 \(U_R\) 内的边，记为 \(K_R\)。所有内部顶点成为确定孤立分量；所有保留边和可行修复都在外部。精确 mixed 界面是

\[
b(K_R)=6(2R+1)^2.
\]

对任何非负可和 \(w\)，设

\[
T_R(w)=\sum_{x\notin U_R}w_x,\qquad D(w)=\sum_xw_x^2.
\]

每个可行修复只改变尾部簇，其全增量至多 \(T_R(w)^2\)。进一步，fresh 下方与真正 full-FK restriction 的 \(S_{H_R}\) 都落在同一宽度不超过 \(T_R(w)^2\) 的区间内。使用原定义的真正响应，而非由下界消失反推上界，得到

\[
0\le \mathbb E_{q_{K_R}\otimes\phi_{H_R}}G_R
\le R_{K_R}(w)\le T_R(w)^2.
\]

与此同时

\[
D(w)\le V_{H_R}(w)\le D(w)+T_R(w)^2,
\]

\[
V_E(w)-D(w)-T_R(w)^2
\le L_{K_R}(w)\le V_E(w)-D(w).
\]

固定处处正源下，\(T_R\to0\)，但固定 \(K\) 的 FI 界仍令 \(r_{K_R}\to\infty\) 依概率、\(\mathbf P(G_R>0)\to1\)。于是严格正成本可以一致趋零，真实 \(R\) 也趋零；确定孤立内部簇没有被错计为 fresh 可行秩。

## 6. 保留原 Gaussian 源的确定删边族

对每个实 \(N\ge4\)，令 \(R_N\) 是满足 \(R_N\ge N\) 且 \(T_{R_N}(w_N)\le1/N\) 的最小整数。源可和性保证此整数存在；选择先于任何 vacuum／FK 抽样。令 \(K_N=K_{R_N}\)，则

\[
0\le G_N^{\rm det}\le N^{-2},
\qquad 0\le R_{K_N}(w_N)\le N^{-2}.
\]

因为 \(R_N\ge N\)，fresh 秩仍发散，严格正成本概率仍趋一。又由 VI39 真实对角界
\(D(w_N)\le d_+/\Gamma_N\)，得到

\[
1-\frac{d_+}{\Gamma_N}-N^{-2}
\le L_{K_N}(w_N)\le1,
\qquad L_{K_N}(w_N)\longrightarrow1.
\]

这里同时使用原 Gaussian 源、真实 \(q_{K_N}\)、fresh 删图 FK，且真正外部响应趋零而完整方差损失趋一。其作用是校准不同幅度对象和无权重计数的能力边界。**这一节的确定 \(K_N\) 实验不是原 \(\nu_N\) 历史混合。** 本批没有把 \(R\to0\) 或 \(L\to1\) 推给原历史。

## 7. 来源信用、完整新审与下一步

同一 fresh-star 条件有限能量／Laplace 机制已见 unit 3.3.10 的 MCD17–MCD19，MCD20 另结合 vacuum 奇偶来数 singleton odd 簇。本批明确给该并行机制信用；新用法是可行支持上的恒等子矩阵、原历史 \(\Gamma_N\) 级别秩／零成本概率与实际 full-lattice 响应校准。

MCD 固定读取 pin 为 d9ea249ca01a28459682bcc92ef90f91e955cb2f。当前 main 的 blob 是 f85340acad4ebf91fbdb71777301c64b0db878b1，其 review135 指向较早 main 的 blob b0f6b97ae9723bcc3c5920208a81fdf66f039a2d；旧字节未恢复比较，不能把那张旧审票直接绑定到新 status 字节。当前作者完整读取的证明及准确审查对象分别记录，本批不增加 peer 审票。

后续若能在真正 \(\mathbf J_N\) 下证明固定正阈值事件，即可利用 GR42 与既有四阶接口推进非高斯性；所需的是实际源质量和响应幅度。进一步单纯计数 rank 或 defect，不能填上本批已明确的幅度缺口。

## 8. 真实形成、完整新审及实际接收

原 FI／TC 数学形成者为 global_route。global_resume 从实际保存的 FI453、TC238 和旧 checkpoint239 完整读取、重构论证并承担当前数学责任。其角色不被写作独立复核，也未代缺席的旧作者制造新接收。旧 scratch 分别的 PASS 消息只按保存的 checkpoint 归档，未被重建为新的 review 文件。

当前作者完整读取了 QF45 主稿470和review370、VI39主稿877和review687、GR42主稿593和review476，以及固定 pin 的 MCD288和review135，再完成新的合稿。该新726-LF最终主稿实际单次全读、全部38个有序标签和身份／格式核对后，时点为 **2026-10-13 00:53:29 UTC**。提交 formation186 实际单次全读、二身份／16链接核验后时点为 **00:55:27 UTC**。

review_resume 是这份新合稿的完整非作者审查者。它没有形成两组证明或提供重构步骤；新主稿读取覆盖完整 1–260／261–500／501–726，提交 formation186 单次全读，源及标签／身份核验后时点为 **01:08:20 UTC**。其最终424-LF review 全文自读核验后时点由实际接收记录为 **01:11:50 UTC**。结论是 **FI1–FI24、TC1–TC14及所有未编号内容 PASS，必修 0，完整内部非作者票 1**。

global_resume 随后实际完整读取 review 的 1–212／213–424，再读完整未变的 formation186，三对象身份核验后于 **01:12:24 UTC** 接受全部审查结论。仅追加48行真实接收，形成最终234-LF记录，并**实际单次全读最终234行**，身份／格式／链接检查后时点为 **01:13:02 UTC**。旧186行、12,692字节前缀完全保持，主稿和review未改。

| 对象 | LF／字节 | SHA-256 | Git blob |
|---|---:|---|---|
| FI／TC正式主稿 | 726／27368 | 58da4177fff3e4e5376b770d6708d36fea2e6ecb0de7a5d9d6b3ced0b9a021a8 | 1df3b82f9950e3f590d195af3d27b9cc00e62535 |
| 完整新review | 424／24786 | d08202c04663e9e3eed9cba32c8336d47884e4b02f706dc3ba7f483769060993 | dd0e353b6c3be8b14a5f19f1ba3b3a729a0fa315 |
| 最终formation | 234／15314 | a8ef2c2e5803443f59757eda44dc528c6e3281f0ce0e40194726ddae39390778 | da7ba35bc85e6474ede9395dfb8b2938632fd938 |

root 作为研究负责人／根编辑，另实际单次完整读取主稿726、review424、最终formation234，分别在读检后得到 **01:14:07、01:14:22、01:14:30 UTC**，接收整包并授权自然发布。它没有向这次 FI／TC 重构提供数学步骤，不增加独审票，也不替旧 global_route 接受。

整合者 publication_resume 实际完整读取主稿1–250／251–500／501–726及提交 formation186，二身份核验时点为 **01:02:48 UTC**。在实际作者接受后，又单次完整读取最终 review424和最终formation234；三对象及精确旧186／新增48切片核验后时点为 **01:17:54 UTC**。整合者不增加数学审票。

## 9. 来源读取的准确边界

[来源账](../input/batch-47-source-ledger.json) 绑定主稿、审查、形成、报告、旧源和实际receipt身份，并分别记下 actor 的真实范围。

| 已用源 | 当前责任作者新读 | 新reviewer实际范围 | 采用范围 |
|---|---|---|---|
| QF45 | 主稿470、review370均完整 | 主稿470完整，未新读review370 | 真正可行支持、准确秩与纤维、正源零成本准则 |
| VI39 | 主稿877、review687均完整 | 主稿877完整，未新读review687 | mixed packing、原历史下尾／Laplace／对角与既有Gaussian输入 |
| GR42 | 主稿593、review476均完整 | 复用其B46审查中亲自完整读过的593，不称第二次整读 | 真正q／restriction、全局成本、同图真实响应 |
| MCD固定copy | 主稿288、review135均完整 | 主稿288、review135均完整 | 并行fresh-star机制信用，保留old-review目标差异 |

LP／PM／PB／NG／SP／HC的必要声明通过这些实际完整读取的 owned 证明明确采用。当前责任作者和reviewer没有因此声称新读所有底层文献或审查包。根编辑和整合者不继承作者的新源读取为自己的读取。整合者仅复核绑定和已读本批证明，未新读 peer／primary 正文。

B46 的 auxiliary heat-bath 证明与 VB44 均不是 FI／TC 本批证明前提；B46只作为紧邻的真实发布记录出现。旧记录 chronology 不产生优先权主张，也不增数学票数。冻结主稿及提交 formation 的 pending 状态保留其形成历史，由真实新审和后续接收完成最终状态。

## 10. 前批实际发布与本批范围

B46 已真实发布于 [f1db660c](https://github.com/TheorySwampland/ising-model/commit/f1db660cf3af5003ddf49f91d12dead31c3d0450)，实际父54bf7911f170955f641d1b44c909aebf827ea056，本unit子树7ca82b0648fc7147bd502edc56d315a5bd822a8c。**2026-10-13 01:15:18 UTC** 完成7文件共213,485字节／2563 LF的不可变全文／blob回读、精确父差及fresh六树核验；13个peer与root／research外部项全部保持。

B46前有53个并发提交，compare返回300路径达到上限，所以完整外部路径总数未知。其实际父own整树精确等于B45；没有遍历全部中间own快照，也未声称所有中间快照不变。发布严格保持实际父的完整外部内容。一次建树、建提交、expected-parent非强制ref更新，无GitHub错误、ref重试、弃用候选或cache操作。

B46本地精确7文件镜像为7d76c99dd45f7ba661b51635dc916fa7590bd2c8，未push scaffold。[actual receipt46](../msg/publication-batch-46.json) 在发布及镜像后生成，267 LF／13,568字节，SHA-256 b0e26e937a5874d031ead4933ac40d814f66e0df6d9c9942822a89ef71e26918，blob d41a61a37732dd9018f203e3911e95eecfe7ebf4；整合者实际全读并核验与payload／evidence／mirror一致，时点为 **01:17:23 UTC**。收据随本批保存，不在它所记录的B46中。

B46的一次本地准备错误也有实际记录：通用脚本把JSON数学乘积误识为Markdown链接。整合者仅修正scratch helper，令Markdown链接扫描用于.md，同时保留JSON解析、来源／切片绑定，423个Markdown链接预检随后通过。此事不是GitHub访问、权限或缓存错误，也未改动冻结证明。

本批计划精确7文件：own README、FI／TC主稿、完整review、最终formation234、本报告、来源账和actual receipt46。实际远端提交、父、ref和核验时点待发生后记录，不在此预填。发布必须从新的实际父树起步，保持所有其他unit及外部项；本地仅镜像已核验payload，不push scaffold历史。

本批没有新Forum文件或帖子；既有B43论坛事件不重复发布。所有数学检验为解析论证，没有simulation、CAS、模型枚举、数值实验或可执行定理检查器；Python仅经uv run作文本、身份、切片、链接和发布管理。AGENTS2正文未读，其他unit、共享文件和冻结前驱未改。原始完整问题保持OPEN。

