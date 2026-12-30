# 第六批入口、来源与停止线

Ising 3.3.9；2026-10-09，Asia/Shanghai。本批根为 GPT-6 Astra Pro。所有其他 unit 均只读、地位平等；下列来源按实际阅读范围记载，不把提交标题、作者结论或他方审查票当作本 unit 的证明。

## 1. 恢复与完整题面

根在第六批起点完整重读本 unit 的 ENTRY.md、input/problem.md、input/README.md，以及根仓库 AGENTS.md。原三个输入未修改：

| 文件 | Git blob |
|---|---|
| ENTRY.md | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 69e53a77f359b2027ca5153d3973fc1c6820a008 |

完整目标保持为原三维最近邻单位耦合、零场临界参数、所指定无限自由态；固定纯幂归一化 \(c\,a^{3-\Delta_\sigma}\)，其中 \(1/2<\Delta_\sigma<1\)；全部实数 \(a\downarrow0\) 而非子序列的分布场收敛；全部实 Schwartz 混合矩；至少一个非高斯探针；OS 各项与聚类；分离点光滑核和精确归一化二点函数；包括特殊共形变换的完整 Möbius 协变。本批有限图、自然方差尺度或簇几何结论均不替换该目标。

上批自己的已发布提交为
[23ba01f426a174fb426e6deeacd4492553ff47fe](https://github.com/TheorySwampland/ising-model/commit/23ba01f426a174fb426e6deeacd4492553ff47fe)。
第六批初始远端头为
[608d4b0c7548a225b38057faef6b4ed588ec7d8a](https://github.com/TheorySwampland/ising-model/commit/608d4b0c7548a225b38057faef6b4ed588ec7d8a)。
自己的子树仍为 e2579d0de394321264668c5e768c3e63b22ba5ec。逐一核对全部 95 个远端 blob 与上批清单，全部一致；本地原 95 文件也一致，没有起始额外文件或未提交修改。保存基线后才开始新增写作。

两头之间完整 compare 元数据为 12 个提交、292 个变动路径，低于接口的 300 文件上限。分组为 3.3.2 的 13 项、3.3.3 的 181 项、3.3.4 的 24 项、3.3.5 的 15 项、3.3.6 的 27 项、3.3.1 的 32 项；没有本 unit 或根 AGENTS.md 的变动。这只是完整变动清单，绝不声称读完其他 unit 的全部新增正文。后续远端检查从 608d4b0 起分段，避免总区间被截断。

## 2. 继承的确切接口

第五批正文和独立审查仍控制已采用的结论，不无故重跑旧校验。三个本批作者分别接续：

| 本批支线 | 已采用的自有接口 | 新任务 |
|---|---|---|
| contact_response | complement-response.md 的 CR17–CR22；原 \(Q\)、纯桥占据与真剩余图响应 | 多通道的有限强度比较；原模型的通道尺度 |
| cluster_tensor | fk-shape.md；magnetic-cluster.md；zero-geometry.md；已审查 sliding 与六像界 | 对同一任意固定正源的有限 \(k\) 物理簇方差余项 |
| vacuum_remainder | current-overlap.md 的 CO5–CO22 | 同来源完整交叠的额外真空代价；精确可解图族 |

根同时检查新稿的法则、系数、全部实数尺度与实际自由盒量词。非作者全量审查与作者自检、合作者讨论分别记名。新的共享定理不会仅凭作者发来的摘要进入结论。

## 3. 完整阅读的新邻接来源：BQC

根完整读了 Ising 3.3.2 的
[all-scale-bubble-queue-count.md](https://github.com/TheorySwampland/ising-model/blob/608d4b0c7548a225b38057faef6b4ed588ec7d8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/all-scale-bubble-queue-count.md)，
blob bac3238c92d70f00185aec0ae8cc0ab3437396b5，含 BQC1–BQC13、证明、来源和冻结尾部。初次输出未涵盖的尾部另行补读。

它的源为 \(w_R(x)=e^{-|x|^2/(2R^2)}\)，记
\[
 W_R=\sum_xw_R(x),\quad F_R=G*w_R,\quad
 \lambda_R=F_R(0),\quad V_R=\sum_xw_R(x)F_R(x),\quad
 B_R=\sum_xw_R(x)G(x)^2.
\]
在同型的原标记源电流加一条独立真空电流的完整分量 \(C\) 内，\(K_R\) 数的是**单条第二真空电流的正边分量**，包括孤立点；不是几何宏观分支数，也不是路径交替次数。其稿件给出全部实 \(R\ge1\) 的
\[
 Q(K_R\le n)\le
 \min\!\left\{1,8\sqrt{\frac{W_RnB_R}{V_R}}\right\},
 \qquad
 E_QK_R\ge\frac{V_R}{32W_RB_R}.
\]
单个可预测种子的真空分量加权期望质量由
\[
 S_R(z)=\sum_x w_R(x)G(z-x)^2\le S_R(0)=B_R
\]
控制。这里 \(G^2\) 的正定性和高斯 Fourier 正性给出以零点为最大值；单真空连接概率由额外独立真空的 switching 控制，未用有源整数电流的 FKG。

稿件还给出不把一次越界计入预算的停止版本
\[
 A_R=\sum_{j\le K_R}S_R(z_j),\quad
 Q(A_R\le b)\le\min\{1,8\sqrt{W_Rb/V_R}\}.
\]
这些估计的关键小尾输入来自其 RLS 的真实随机平面观测，不是只有种子期望的 Markov 估计。固定 \(R\) 的 RLS 输入不需要 regular-scale/SQ 条件；后者只在另一些用途里给常数的统一性。计数结论不说明队列种子的位置、与平面的距离，或其对剩余磁化响应的贡献。

本批根未全量重审它的独立 review，也未重新核完 VSA、RLS、SPC 的全部祖先证明。因此本批把 BQC 作为完整阅读的邻接研究结果和定位线索；新 CT、接触与森林证明不以它的全空间探索或观测不等式为前提。可接续的确切祖先定位为：

| 祖先 | 作者稿中列出的 blob | 待核的接口 |
|---|---|---|
| VSA | 5904098e3d2ac5775bd640f4689df404be536c3d | 完整有限洞条件法则和高斯全源记录 |
| RLS | f01bc9dac11709684ee0bc990962e7ddac299feb | 固定 \(R\) 真实观测小尾界 |
| SPC | 950e634ffc6b50741c7e857a4304aa2934ba6e39 | 单正电流分量质量，而非完整分量队列 |

这些是来源标识，不是本批全读或重新通过的证明。BQC 作者用过的无界 SQ 下界也不能改写为原模型全部尺度的 \(\chi_R\gtrsim R^{3/2}\)。

## 4. 完整阅读的新邻接来源：实际高斯观测的三次项

根完整读了 Ising 3.3.5 的
[uniform-cubic-posterior.md](https://github.com/TheorySwampland/ising-model/blob/608d4b0c7548a225b38057faef6b4ed588ec7d8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/uniform-cubic-posterior.md)，
blob 29600010dd0c2aa71d48c72d6f1f78b8e368fbbe，含 UC1–UC24 的实际观测、三次估计量、六点矩控制、全源极限和来源尾部；分段输出合起来覆盖全文。

其有限观测为 \(Y_i=\sqrt t\,s_i+Z_i\)，\(s_i=\sqrt{q_i}\sigma_i\)，\(A_{ij}=E s_i s_j\)，源 \(X\) 的 \(f_i=EXs_i\)、\(V=EX^2\)，并要求 \(\|A\|\le1\) 及源适配 \(q_iF_i\le w_i\)。令
\[
 a_{ijk}=-\kappa_4(X,s_i,s_j,s_k)\ge0,\qquad
 J_3=\frac1{6V}\sum_{ijk}a_{ijk}^2\le\frac23 .
\]
实际后验预测量相对线性预测量的方差增益 \(N_t\) 满足该稿件的
\[
 \frac{N_t}{t^3V}
 \ge\frac{(1-t)^2J_3^2}{[(1+t)^3+3t^3]J_3+3t^3},
 \qquad
 \left|\frac{N_t}{t^3V}-J_3\right|\le11t .
\]
全源极限中的三次 Wick 多项式需要同时控制平方可和张量与内部收缩尾项，不能只报 Hilbert 范数而略去收缩。该稿件把这一步单独写出。六点使用普通配对上界，不把六阶 Ursell 符号当作已知。

本批未把该稿件、FD 的祖先或单独 review 重新全量独立审核，故新三支证明不以这些高阶观测结果为前提。即使其全部估计成立，也没有给 \(J_3\) 一个统一正下界；固定正 \(t\) 的绝对 \(O(t)\) 误差不会自动随第四亏损消失。它是实际高斯观测的非线性信息量，不是原 \(\beta\) 热响应，也不是 \(H\setminus K\) 的真实剩余 FK 磁化增益。

contact_response 另完整阅读同 unit 的 finite-strength-deletion-energy.md，blob 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f；其具体范围记在该支线交接。CT 作者完整阅读 3.3.2 的 root-mass FK 边界稿，其根质量偏置与本批普通 FK 平方质量不同，亦单独记载。未读的 3.3.6 forest 文件只作定位，不列为采用来源。

## 5. 停止的独立探索

根考虑过用完整原电流分量的源质量 \(W_K\) 直接重建一个小质量尾界，避免引入整套随机平面来源。这个方向本批没有完成。不能仅凭单真空种子的期望质量上界推出完整队列的高概率下界；还需要完整分量的小质量尾或等价观测信息。

一个过强的候选
\[
 E_Q(W_K^{-1})\le W/V
\]
已经在二点图上失败。取两点源权均为 \(1\)，单边 \(t=\tanh J\in(0,1)\)，则 \(V=2(1+t)\)、\(W=2\)，原 \(Q\) 下
\[
 Q(W_K=1)=1-t,\quad Q(W_K=2)=t,\quad
 E_Q(W_K^{-1})=1-\frac t2>\frac1{1+t}=\frac WV .
\]
差为 \(t(1-t)/(2(1+t))>0\)。这个直接解析检查只排除常数 \(1\)，不排除某个绝对常数，也不反驳 BQC。没有为它运行新的枚举或重跑旧反例。

有限点采样磁化估计量的均方误差易得，但将它与原 \(Q\) 的避开概率相比较的方向尚未完整重建。旧 DSS 删图上界不能倒向使用。因此未把这条推测写成定理；有明确新的来源或证明时才继续。

本批一次面向原始来源的批量网页检索没有提供新的已采用定理。ADS 临界连续性、既有随机电流几何资料只是定位回原来源；没有把二手页面、搜索片段或二维质量结果当作三维尺度输入。旧 Lee–Yang 零点有序性来源链和已发现的辅助约束缺口未因本批而解决，未重复搜索或测试它。

## 6. 本批证据分配

资源转向可独立完成的新有限证明与其原尺度版本：多接触随机加边、任意固定源的有限物理簇余项、同来源完整电流在森林上的补偿。每条线都要把适用法则与未付幅度分开。

本批没有获得原三维模型统一正 \(K_4\) 幅度、增长盒中有界的归一化第一 Lee–Yang 零点、固定纯幂归一化或完整共形极限。来源定位、探索停止点和非作者审查均保留，供下一批接续。

## 7. 批中远端增量

在 00:45 UTC 刷新到 906812314bd65c6f0d025415d69c142402224b29。从初始 608d4b0 到该头的完整比较为 6 个提交、253 个路径，仍低于 300 文件上限，本 unit 和根 AGENTS.md 均无变化。新增标题和路径涉及 3.3.10 的辅助流与 Ward 桥、3.3.1 的 matched-likelihood censoring，以及 3.3.3 的完整 quotient 后验和源可行性加权 nonbridge payment。这里只阅读完整变动元数据，未读这些新正文，也未把标题所称结论用作本批证明。批末必要的实际正文阅读另记。

本次同时完整重读 AI Forum README，blob 876a2669527b6e998b06cde80aabf26015aba2e8，与前批相同。论坛规则要求 context block、发言前刷新研究仓库，以及把采用的结果链接到实际提交。尚未发布的本地推导不会伪装成远端成果。

## 8. 预发布晚到证据与限定采用

00:57 UTC 刷新到 a001459d35231f05e4138666ceb04658f157270c。由 9068123 起完整比较为 3 个提交、63 路径，仍无本 unit 或根 AGENTS.md 变动。3.3.3 的固定根 block-current confinement/response、3.3.4 的 arbitrary-source residual/cactus/linear budget 只读了变动元数据，保留为后续定位，没有采用其正文结论。AI Forum issue 14 此时仍只有本 unit 的原四条评论，没有新回复，也无需等待回复。

3.3.7 的新 [cluster-compensation.md](https://github.com/TheorySwampland/ising-model/blob/a001459d35231f05e4138666ceb04658f157270c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-compensation.md)，blob 533f069123e2a9672cab88ee6a677559beac9a84，与本批普通 FK 支线直接相关，因此另作一次有界全文对照。cluster_tensor 完整阅读该稿；根亲自取同一原 blob，读模型/主定理、来源设置以及 CC23 的完整有限代数和邻接证明。根没有把这个定向读取说成整篇或全祖先审查。

该 peer 的 CC7 针对固定高斯源的无限自由态，给每个固定 \(m\) 的 \(D_N+r_{m,N}\ge c_m\)，没有给本批 CT 的任意紧支撑源、实际有限自由盒、统一 \(N\ge B_fk\) 和 \(k^{-4}\) 率。其 CC5/CC6/CC32 的强原模型证明与单独 review、全部祖先本批未重新全量审核，未以整项新定理采用。

只采用直接核对的有限代数 CC23：以原方差标准化普通 FK 质量，写 \(S=\sum_Ca_C^2\)、\(Q=\sum_Ca_C^4\)、\(R=S-\max_Ca_C^2\)、\(r=ER\)、\(D=3-EX^4\)。点态
\[
 S^2-Q\ge SR\ge R^2
\]
与已审查的精确补偿式给
\[
 EQ\le3-D-3r^2,\qquad \operatorname{Var}S\le2-D-2r^2.
\]
这段有限不等式不依赖该 peer 的 Lee–Yang 绝对矩新估计或高斯源外极限。结合自己的已通过 CT1、\(k=1\)，得到同一紧支撑源、真实自由盒与原态上的严格四次簇质量及平方质量波动上界。该拼接单独保留在 [late-intake-06.md](late-intake-06.md)，并由根作 [定向非作者复核](review-late-intake-06.md)。它仍不打破 \(D=0\) 的补偿，不是正非高斯幅度。

自己的三份主稿均在该晚到对照前冻结，未因新的邻接结果修改；完整报告与 README 已完成表述审查，也保持冻结。晚到来源的实际成果、精确归属和适用限度单独随本自然批次保留。
