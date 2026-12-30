# P37：初始失配的消去与原终端能量核查

本批接续 [P36](ns-finite-source-disagreement-2026-10-09.md)，仍为 **Ising 3.3.1**，仍研究同一个原始三维临界 NS 实验。新增的两项已审结论是：在原 H/IP-H 假定的亏损趋零族上，初始查询的首次失配质量为 \(o(1)\)，因而旧的保留质量可定位到至少第二次查询；同时，首次失配能够沿原答案及原 NS 后续过程延续到真正终端，并具有由原预测预算支付的终端能量上界。**原始 O1–O5 全部开放。** 本批没有给出正的 active energy capture，也没有证明任意固定多个查询都可消去。

完整独立非作者审阅已通过：OC 的 245 LF 全文与 167 LF 作者 ledger、ID 的 302 LF 全文与 226 LF 作者 ledger 均为 PASS，无需数学修订。两份冻结作者材料原有的待审措辞按历史原样保留；当前采用状态由独立审稿和来源记录单独标明。作者核查、完整非作者审阅、结构检查和远端字节核对分别记录。

结构检查已通过：1,311 个 canonical 文件、119 条当前记录、247 个 claims、65 个 sources；799 个当前依赖路径、794 个 blob pins、3,105 个 Markdown 本地链接、13 个负控制、10 组／46 个恢复成员均通过。此检查验证声明结构、链接、pins 和恢复字节，不认证数学证明或依赖声明的完整性。

### 已发生的内容提交与完整回读

只读核对确认远端 main 已包含与本批内容精确一致的提交 [3b9e1c32f0f16780ef15d6362e03fcaba241851e](https://github.com/TheorySwampland/ising-model/commit/3b9e1c32f0f16780ef15d6362e03fcaba241851e)，实际 parent 为 70993c428be48e80e86199aefd18637b9533bfe5，tree 为 1a95d13f176e68b42e29f5660b0551a36da7642e，提交时间为 2026-10-09T04:24:04Z。发现已存在的相同内容后，没有重复提交或覆盖它；随后于 2026-10-09 04:32:14 UTC 完成不可变回读。

14 个变更文件的正文与 blob 全部精确匹配；新增 9 个，零删除，零范围外变化。完整父子 tree 的 SHA、type、mode 已逐项核对，差异精确限于本 unit 与必要祖先 tree。内容 parent 保留 P36 回执之后其他 unit 的 224 项文件变化。新 own subtree 为 f3043d7b4f2f543cab5a70fb6ead1fcf8de991ed，1,311 个 canonical 文件重打包差异为零。

内容在 main 的存在、parent/tree 身份与全部字节回读已经直接观察。运行状态刷新后，原内容 ref 更新调用的直接回执未保留，所以此处不另行声称该调用结果。当前回执只登记已发生的事实，其自身的承载提交和后续回读待实际发生后另记，不预填未来 hash。见[机器回执](ns-noninitial-disagreement-and-terminal-energy-2026-10-09.json)。原始 O1–O5 仍全部开放。


本批开始写入前，只读核对实际远端 main [b984ce9182c4128a0ad3512f0053fa6624981b74](https://github.com/TheorySwampland/ising-model/commit/b984ce9182c4128a0ad3512f0053fa6624981b74)；本 unit 的 1,302 个 canonical 文件与 P36 回执全部一致，复核时其间其他 unit 的 214 项文件变化均保留。未假设旧会话有任何未发布成果。发布时另取最新实际 parent，并使用非 force 的 expected-head 更新。

两份完整证明分别为 [初始源失配 ID](../work/ns-initial-source-disagreement.md) 与 [原终端延续 OC](../work/ns-original-completion-energy-audit.md)，完整审稿为 [P37 独立审阅](../work/review-p37-initial-and-completion.md)，逐稿身份和来源范围见 [review JSON](../input/peer-audits/p37-proof-review.json)。本批原始来源、只读同伴核查与尚未采用的 challenger 尝试保存在 [完整来源记录](../input/sources/p37-initial-and-completion.json)。

## 保留同一个原始问题与实验

原命题要求临界、零场、单位最近邻耦合的 \(\mathbb Z^3\) 自由无限体积 Ising 态，存在一个固定指数 \(1/2<\Delta_\sigma<1\) 和固定正振幅，使固定幂次归一化的磁化场沿所有实网格收敛为实 tempered field，所有 Schwartz 混合矩收敛；该指定极限非高斯，满足完整标量 OS、欧氏不变性与 clustering，并有光滑分离点相关层级及包括特殊共形变换在内的所要求 Möbius 协变性。已建立的条件接口、方差归一化子序列或有限源恒等式均按各自范围使用。完整目标见 [problem](../input/problem.md)。

本批仍记原 Gaussian 生成对／current 律为 \(\mu\)，独立目标对先验为 \(\pi\)，原记录律为 \(P\)，proper 第一色换源有限测度为 \(N_1\)。初始四标记测度为 \(d\Gamma=\xi\,dP_U\)，总质量 \(c=3-2\delta\le3\)。沿用 CR 的原 crossing-first／终止／prospective covariance guard 顺序，停止为 \(\nu\)，旧 crossing 质量为 \(n_A\)。不更换查询顺序、物理源、目标标记、Gaussian 权或停止条件。

P36 的全共同核有 alive 密度 \(L_k\le\mathbf1_A\min(\xi,R_k)\)，其有限首次失配测度为

\[
\mathfrak D_A(F)=E_P\sum_{k<\nu}L_kv_k\mathbf1_F,
\qquad v_k=\mathrm{TV}(p_k,q_k).
\]

它的总质量不超过 \(3\)，保留 \(n_A\) 减去已支付的初始 Hölder 误差。实际两种可行 post-original 源关联的最大值 \(Z\) 满足 \(\int Z^2\,d\mathfrak D_A\le C_t\delta\)。这些是本批输入，不是新证明的物理概率律。

## 初始查询为什么可以支付

第一次实际查询 \(e=(c,v)\) 必与原生成对的一端 \(c\) 相邻，另一端为 \(d\)。在删除此边的图上，两列原源／换源关联分别为 \((a_0,b_0)\)、\((a_1,b_1)\)。恢复这条边的线性变换矩阵是

\[
\frac1{1+t\gamma}
\begin{pmatrix}1&t\\t&1\end{pmatrix},
\qquad t=\tanh\beta_c.
\]

其行列式使两个删除边归一化因子精确抵消。将 TV 乘以原四标记有限质量后，得到原格点上的表达式

\[
\Gamma,v_0
=\frac{t}{1-t^2}\frac{w_cw_dw_xw_y}{V_R^2}
\left|g(v,d,x,y)-\frac{G(v-d)}{G(c-d)}g(c,d,x,y)\right|.
\]

这是逐标记权重的记号；真实 \(\mathbf1_{\{0<\nu\}}\) 只在求非负上界时去掉。将 \(g_4\) 写成三项 Wick 配对减去本 unit 的非负缺陷 \(U_4\)，直接配对项完全抵消，剩余项由原两点函数的一步空间差和两个非负 \(U_4\) 项支付。

所需空间差是实际原格点的**加性梯度界**：当 \(m=|z|_\infty\ge2\) 时，

\[
|G(z\pm e_i)-G(z)|
\le \frac{16}{m}G(\lfloor m/4\rfloor e_1).
\]

ID 用一个有限二点横向测试的正谱测度及 MMS 对角反射自含重构该界；临界自由态通过有限盒与温度两个单调上确界交换获得。原始依据是 Aizenman–Duminil-Copin 的 [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4)，具体为 MMS／Proposition 5.1 及 Proposition 5.3 的有限横向测试陈述。没有使用有争议的相对梯度式、任意横向向量的统一质量界或四维主定理。

在所有四标记位于固定 \(MR\) 盒内、六对距离均至少 \(rR\) 的宏观区域 \(E_{M,r}\)，原 H 包络与 IM 下界使空间差项的总和为 \(C_{H,M,r}/R\)。完整 Gaussian 的四阶缺陷收缩为 \(2\delta_RV_R^2\)；邻点源平移仅需至多十二种端点／方向选择，并保留权重比。于是

\[
\mathfrak D_{\rm all}(k=0,E_{M,r})
\le A_t\delta_R+\frac{C_{H,M,r}}R,
\quad A_t=\frac{t(24e+2/t)}{1-t^2}.
\]

宏观区域的补集仍由原 \(\Gamma\) 支付：

\[
\Gamma(E_{M,r}^{c})
\le C_H\left[e^{-cM^2}+(r+R^{-1})^{3/2}\right].
\]

重复标记与 onsite 项包含在此界内。在明确假设 \(\delta_R\to0\) 的同一 H/IP-H 族上，先固定 \(M,r\) 并令 \(R\to\infty\)，再令 \(M\to\infty,r\downarrow0\)，得到

\[
\boxed{\mathfrak D_A(k=0)=o(1)}.
\]

对可随 \(R\) 变化的任意初始事件 \(A\) 仍成立；没有给出这组迭代限之外的统一显式幂次速率。

## 初始命中与非初始失配须区分

P36 的弱源区域本来就可能在时间零命中。ID 进一步证明，在同一假定亏损趋零族上，其原 \(P\) 首次命中时间 \(\sigma\) 满足 \(P(\sigma=0)=1-o(1)\)：初始两支 post-original 源都不超过 \(G(a-b)/t\)，而初始高关联、crossing 与 guard 的失败概率各有既有预算。

这与 \(\mathfrak D_A(k=0)=o(1)\) 相容。前者是原概率下的区域命中，后者是辅助有限比较测度下的答案失配。由此可剔除初始失配而保留真正非初始的质量：对固定 \(0<s<1/2\)，

\[
\mathfrak D_A\{k\ge1,\ G_0<\delta_R^{\alpha+\theta/2},\ Z<\delta_R^s\}
\ge n_A-o(1).
\]

若旧 \(n_A\ge n_0>0\)，原记录在至少第二次查询前命中该区域的概率至少为
\((n_0/(2B_p))^{p/(p-1)}\)。这里的命中测试是同一记录的可预测观测。没有证明 growing delay、宏观查询距离，或对任意固定 \(m\) 都有前 \(m\) 次失配质量趋零。后续真实查询在已删图上可能带有多源；原格点梯度与原四阶 Wick 收缩不能直接替代这些比值。

## 沿原答案延续到终端：得到的是能量上界

OC 保留首次失配的原侧 residual answer，其条件概率为 \((p_k-q_k)_+/v_k\)，然后按原条件 NS 过程延续到完整终端 \(\beta\)。在原完整记录上定义

\[
\mathfrak F_A(f)
=E_P\sum_{k<\nu}(L_k-L_{k+1})f(k,\beta,x,y).
\]

实际下降量的条件均值为 \(L_kv_k\)，所以其**可预测前缀边缘**正是 \(\mathfrak D_A\)。任意终端函数里面必须保留实际下降量；不能把它改成可预测补偿量后仍声称相同终端律。终端推前密度是 \(\mathbf1_A\xi-L_\nu\)；在任意可预测失配子区域 \(E\) 上，终端密度仍在 \([0,\mathbf1_A\xi]\) 内。

令真正终端已删图与 active pool 为 \(H_\beta,D_\beta\)，沿用 SP 的相对丢失能量 \(\ell_\beta\) 与最优非负 active 线性捕获 \(q_\beta\)。同一个原预测预算给出

\[
0\le\ell_\beta+q_\beta\le1,
\qquad E_\mu\ell+t^2E_\mu q\le\delta.
\]

用初始 \(\|\xi\|_p\le B_p\)、\(r_p=1-1/p\)，OC 因而证明

\[
\int(\ell+q)\,d\mathfrak F_{A,E}
\le B_p(\delta/t^2)^{r_p}.
\]

其阈值版本也由同样的初始支配支付。最优非负锥逼近的相对剩余误差恰为 \(1-\ell-q\)。因此，在假定的亏损趋零族上，即使保留了 \(n_A-o(1)\) 的失配质量，其原终端延续也主要落在小捕获、大剩余误差的记录上。这个结论并不构成物理反例，也没有制造亏损趋零族；它说明“失配质量为正”本身还没有供应正能量见证。

若能为这些实际终端记录选择合法非负 active trial，并证明其实际归一化平方重叠均值 \(b>0\)，则点态 \(Y_a\le q_\beta\) 与 SP 给出

\[
\delta\ge t^2(b/B_p)^{1/r_p}.
\]

本批没有证明这样的统一正 \(b\)。零场翻转对称性还表明，偶自旋观测不能直接产生奇磁化的一阶预测；外加的失配 coin 或 parity 记录并不是 residual spin 的观测，不能据此把源比值直接解释成合法奇自旋信号。

## 只读同伴核查与 challenger 的有界尝试

本批保留一次固定远端的十二个其他 unit 导航核查，以及 .3 的 CK 全文定点阅读。各 unit 地位平等；导航没有被升级为完整证明审计。CK 的实际余图 source-square 折扣仍保留，局部 KL／TV 转换带目标 logarithmic secant。记录明确指出未折扣 late source KL 与正 active capture 仍缺支付。其完整依赖 CP／CO 未作本批全文核查，因此不作为 OC／ID 的新证明前提。精确 pin、原文字节和逐文件实际阅读范围见本批来源记录。

固定 \(L\) 原 plane fine-count KL 仍是唯一 challenger，保留原未条件化 \(q\)、未归一化 dense 子测度与 outer-volume、\(R\)、\(L\) 顺序。单独作者尝试 PL 写出了从真实奇源 current 均匀抽取一条路径后的精确 vacuum completion 回权；该权含路径 multiplicity 与 normalizer。实际 cubic plaquette 翻转显示，直接丢掉回权会留下指数小 normalizer，无法用绝对 vacuum \(G^2\) 界支付所需的相对均值。该尝试为 **author-only、未独审、未采用**，不在 OC／ID PASS 内，也没有获得原 fine-count 熵率。它保存了具体尝试与失败处，没有增加一条研究路线。

## 仍需解决的原始缺口

| 原始义务 | 本批后的准确状态 |
|---|---|
| O1：固定幂次与振幅 | 开放；未证明指定指数或正振幅存在。 |
| O2：所有实网格的场与混合矩极限 | 开放；原归一化、唯一性与全部混合矩收敛仍需完成。 |
| O3：指定最终场非高斯 | 开放；非初始失配与原终端延续已经支付，实际源信息上界或统一正 active overlap 仍缺。 |
| O4：完整 OS、欧氏与 clustering 结合 | 开放；既有切片结果仍保持其归一化和子序列范围。 |
| O5：完整共形相关层级 | 开放；光滑分离点层级、归一化两点函数及 SCT 协变仍未同时完成。 |

下一步继续同一原 NS 路线，针对实际第二次及后续查询的多源／已删图 determinant，或直接构造 OC 所需的原终端合法正 probe。新的固定局部混合文献核查属于后续研究，尚未作为本批定理输入；不得把每色一近一远的混合定理默认为同一色任意多源定理。所有历史冻结稿和其他 unit 保持原样。
