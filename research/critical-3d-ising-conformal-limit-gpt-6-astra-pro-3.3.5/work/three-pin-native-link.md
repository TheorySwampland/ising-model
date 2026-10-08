# 三针平方能量的原 source-plus-vacuum 删除表示

2026-10-08 UTC，Ising 3.3.5，第十五批。作者：accepted_depth。native_witness 先向 root 提供 fixed-k ordered-source 极化恒等式及其与 TE 的连接；root 独立重推后，将候选与极化方向交给本作者。accepted_depth 完成原 source-law、分区权重、零权重、重复端点与 outer-first 核对及成稿。状态为**作者冻结，最终复核待做**。

输入为未改动的 [NW](native-witness-response.md) 与 [TE](three-pin-response.md)。结论中的几何始终是一条原 sourced current 加一条独立 vacuum current 的完整 union 根分量；它不是一条 current 的 native marked odd component。精确对象与实际读取范围见 [source](../input/three-pin-native-link-source.json)。

## 1. 有限图、完整根分量与归一化

取有限无自环图 \(\Lambda\)，零场 free Ising 耦合 \(J_e\ge0\) 有限。保留 NW 的归一化 partition
\[
Z_U(h)=2^{-|U|}\sum_{\sigma_U}
\exp\!\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
\qquad Z_\varnothing=1,\qquad
a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}.
\]
令 \(G_{ij}=E\sigma_i\sigma_j\)、\(X=\sum_xw_x\sigma_x\)、\(w_x\ge0\)，并固定满足 \(F_k=E[X\sigma_k]>0\) 的 k。于是 \(V=EX^2>0\)。

沿用 NW1–NW3 的 \(W_{xy}(C)\)：诱导图 C 内，两条 current 的 sources 分别为 \(\{x\}\triangle\{y\}\) 和空集，其 union 连通整个 C；两个物理端点必须在 C 中。当 \(x=y\) 时取消的只是 parity source，标记根不消失，且 \(W_{xx}(\{x\})=1\)。没有包含端点的 C 令其权重为零。由于 source 集合对称，\(W_{xy}(C)=W_{yx}(C)\)。

完整分量外的两条 current 都是 vacuum，crossing currents 都为零。因此直接按根分量分解原 current partition 得
\[
\sum_C W_{xy}(C)Z_{\Lambda\setminus C}(0)^2
=Z_\Lambda^{\{x\}\triangle\{y\}}(0)Z_\Lambda(0)
=G_{xy}Z_\Lambda(0)^2.
\tag{NL1}
\]
这里 \(Z^A\) 是相同幂级数权重 \(\prod_eJ_e^{n_e}/n_e!\) 的 source-A partition；对空源 \(Z^\varnothing=Z\)。重复端点也满足 NL1，右边是 \(G_{xx}=1\)，而不是零。

定义
\[
M_{X,k}(C)=\sum_xw_xW_{xk}(C),\qquad
\boxed{\quad
\mathcal Q_{X,k}(C)=\frac{M_{X,k}(C)a_C^2}{F_k},
\qquad \sum_C\mathcal Q_{X,k}(C)=1 .
\quad}
\tag{NL2}
\]
归一化由 NL1 和 \(F_k=\sum_xw_xG_{xk}\) 立即得到。所有项非负，所以这是概率律。

其直接原实验是：先以 \(w_xG_{xk}/F_k\) 选择有序第一端点 x，第二端点固定为 k；再独立抽取 sources \(\{x\}\triangle\{k\}\) 与空集的两条原 current，取含标记 k 的完整 union 分量。若 \(x\ne k\)，source parity 强制 x 也在该分量内。零相关通道 \(G_{xk}=0\) 的端点概率为零，直接省略，不对零 source partition 条件化。若 \(x=k\)，这是保留标记 k 的 double-vacuum 通道，根可以孤立。

## 2. 混合四阶恒等式与两个因子二

将 complement covariance 补零到整个 \(\Lambda\)，置
\[
B_C(i,j)=G_{ij}-G^{\Lambda\setminus C}_{ij}.
\]
原零场 domain comparison 给 \(0\le B_C(i,j)\le G_{ij}\)，不需要矩阵 \(B_C\) 半正定。

**有限连接恒等式。** 对任意 \(i,j\in\Lambda\)，允许所有物理标签重复，
\[
\boxed{\quad
E_{\mathcal Q_{X,k}}B_C(i,j)
=-\frac{\kappa_4(X,\sigma_k,\sigma_i,\sigma_j)}{2F_k}
=\frac{U_X(i,j,k)}{2F_k}.
\quad}
\tag{NL3}
\]
其中 \(U_X(i,j,k)=\sum_xw_x[-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)]\)，与 TE 的符号及未截断源求和相同。

证明时先将 NW18 乘回 V：
\[
\sum_C W_X(C)a_C^2 B_C(i,j)
=-\frac12\kappa_4(X,X,\sigma_i,\sigma_j).
\tag{NL4}
\]
对 \(X_\varepsilon=X+\varepsilon\sigma_k\)、\(\varepsilon\ge0\)，非负源条件仍满足。由于 \(W_{xy}=W_{yx}\)，
\[
W_{X_\varepsilon}(C)
=W_X(C)+2\varepsilon M_{X,k}(C)+\varepsilon^2W_{kk}(C),
\]
\[
\kappa_4(X_\varepsilon,X_\varepsilon,\sigma_i,\sigma_j)
=\kappa_4(X,X,\sigma_i,\sigma_j)
+2\varepsilon\kappa_4(X,\sigma_k,\sigma_i,\sigma_j)
+\varepsilon^2\kappa_4(\sigma_k,\sigma_k,\sigma_i,\sigma_j).
\]
比较这个在所有非负 \(\varepsilon\) 上成立的多项式恒等式的一次系数，得到
\[
2\sum_C M_{X,k}(C)a_C^2B_C(i,j)
=-\kappa_4(X,\sigma_k,\sigma_i,\sigma_j).
\]
除以 \(2F_k\) 就是 NL3。必须先乘回随 \(\varepsilon\) 改变的 \(V_\varepsilon\)；不能把 \(\mathcal Q_{X_\varepsilon}\) 的分母当作常数后直接极化。

另可从 NW3 同样极化得到
\[
\operatorname{Cov}_h(X,\sigma_k)=\sum_C M_{X,k}(C)r_C(h)^2,
\qquad r_C(h)=\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)}.
\]
零场时 \(\partial_i r_C(0)=0\)、\(\partial_i\partial_jr_C(0)=-a_CB_C(i,j)\)。二次微分正好给 \(-2M_{X,k}a_C^2B_C\)，而左边为混合四阶 cumulant，再次核对 NL3 的因子二。有限 partition 的解析性允许重复微分，故 \(i=j\) 或与 k、源标签重合均无需另删项。

## 3. 零权重、重复标签与原几何的边界

当 \(w_k>0\) 时，NL2 是 NW 原有序端点律 \(w_xw_yG_{xy}/V\) 在第二端点等于 k 条件下的分量律。当 \(w_k=0\) 但 \(F_k>0\) 时，NL2 仍由其直接原实验合法定义，却不能说成那个零概率端点事件的条件律。

NW 原混合几何满足精确分解
\[
\mathcal Q_X(C)
=\sum_{k:F_k>0}\frac{w_kF_k}{V}\mathcal Q_{X,k}(C).
\tag{NL5}
\]
这保留了有序端点及原分区权重，没有多出或遗漏一个二倍。用此式平均 NL3，正好恢复 NW18。

若 \(F_k=0\)，NL1 的非负性使每个 \(M_{X,k}(C)a_C^2=0\)；未归一化 NL3 的两边均为零。此时不定义一个以零作分母的 \(\mathcal Q_{X,k}\)。特别地，所有 \(w_k>0\) 的位置都有 \(F_k\ge w_k>0\)，所以后面的三重加权能量不会遇到正权重的未定义 k 通道。

两个重复特征检查是
\[
B_C(i,i)=\mathbf1_{\{i\in C\}},\qquad
\mathcal Q_{X,k}(i\in C)=\frac{F_iG_{ik}}{F_k},
\tag{NL6}
\]
以及 \(B_C(k,j)=G_{kj}\)，因为根 k 总在 C 中。它们分别对应 \(U_X(i,i,k)=2F_iG_{ik}\) 和 \(U_X(k,j,k)=2F_kG_{kj}\)，也涵盖 \(i=j=k\)。

几何 C 保留两条 current 的全部正整数支撑，包含正偶边；它不能替换成一条 sourced current 的 marked odd component，也不能替换成 total-parity support。这种替换会改变 \(W_{xy}(C)\)、complement partition 和原概率律。

## 4. 三点能量表示与实际无限态的安全限序

在有限模型采用 TE 的代数归一化 \(W=\sum_xw_x\)、\(\lambda>0\)、\(r=V/(\lambda W)\)，令 \(b_k(i,j)=E_{\mathcal Q_{X,k}}B_C(i,j)\)。NL3 给
\[
\boxed{\quad
Z(i,j,k)=\frac{2WF_k}{\lambda^2}b_k(i,j),\qquad
6rJ_3=\frac{4W^2}{\lambda^4}
\sum_{i,j,k}\nu(i)\nu(j)\nu(k)F_k^2 b_k(i,j)^2 .
\quad}
\tag{NL7}
\]
求和保留有序三元组及所有 feature collisions；若某 k 的权重为零，该项直接省略。右边是**原删除响应平均的平方**，不是 \(E_{\mathcal Q_{X,k}}B_C(i,j)^2\)。表示虽然指定了 k，但左边四阶 cumulant 对三个特征对称，其他指定针给相同 \(Z\)。

TE 使用的是原无限临界态，所以不能在未构造无限非局部分量律时直接把有限 C 记成无限 C。按 NW 第 8 节的安全做法，固定 R 和 \(i,j,k\)，令 \(\Lambda_L\uparrow\mathbb Z^3\) 为真实 free outer boxes，取原 Gaussian 源的限制 \(X_{R,L}=\sum_{x\in\Lambda_L}w_x\sigma_x\)。用该盒的原 \(\mathcal Q_{R,L;k}\)、\(F_{R,L,k}\)、\(G_L\) 和 \(B_{L,C}\)。

固定 R 的 Gaussian 可和性与原有限自旋矩收敛给
\[
F_{R,L,k}\longrightarrow F_{R,k}>0,\qquad
U_{X_{R,L}}(i,j,k)\longrightarrow U_{X_R}(i,j,k).
\]
因此以下原有限盒平均的极限存在，并且
\[
\boxed{\quad
\beta_{R;k}(i,j):=
\lim_{L\to\infty}E_{\mathcal Q_{R,L;k}}B_{L,C}(i,j)
=\frac{U_{X_R}(i,j,k)}{2F_{R,k}},
\qquad
Z_R(i,j,k)=\frac{2W_RF_{R,k}}{\lambda_R^2}\beta_{R;k}(i,j).
\quad}
\tag{NL8}
\]
\(W_R,\lambda_R\) 始终是 TE 指定的完整无限源归一化。这里证明平均的极限，不借此宣称整个非局部分量 law 收敛。若另采用已经建立、满足所需固定源 localization 的完整无限 component law，才可进一步把 \(\beta\) 识别为那个 law 下的期望。

将 NL8 代入 TE4 即得到原无限态的 NL7，其中 b 换成 \(\beta\)。在固定 R 恢复全部三元组是安全的：将尚不在盒内的 feature 项补零，有限图与无限态的四阶最小上界给 \(0\le U_{X_{R,L}}\le2W_R\)，而三个 \(\nu_R\) 是可和概率权重，故平方也有固定 R 的共同支配。只有这些固定尺度步骤完成后，才沿原 SQ radii 使用 TE5 的 \(K_3-J_3\to0\)。本补充不增加新的尺度序列或交换 current 极限与尺度极限。

## 5. 单边解析校准

取两个点 a,k 和一条边，\(t=\tanh J\in[0,1)\)，原 \(Z_\Lambda=\cosh J\)。

当 \(X=\sigma_k\) 时，\(F_k=1\)，重复源的完整 double-vacuum 根分量恰有
\[
\mathcal Q_{X,k}(\{k\})=1-t^2,\qquad
\mathcal Q_{X,k}(\{a,k\})=t^2.
\]
第一项来自 \(W_{kk}(\{k\})=1\) 和 \(a_{\{k\}}^2=\operatorname{sech}^2J\)；第二项来自 \(W_{kk}(\{a,k\})=\cosh^2J-1\)。于是 \(E B_C(a,a)=t^2=U(k,k,a,a)/2\)。省略孤立重复根会使总质量变为 \(t^2\)，破坏 NL2。

当 \(X=\sigma_a\)、\(t>0\) 时，\(w_k=0\) 而 \(F_k=t\)。第一条 sourced current 必须占据该边，所以 \(\mathcal Q_{X,k}(\{a,k\})=1\)。精确权重为 \(W_{ak}(\{a,k\})=\sinh J\cosh J\)，乘 \(a_C^2\) 得 t。此时 \(E B_C(a,a)=1=2t/(2F_k)\)，核对零源坐标及 NL3 的因子。若 \(t=0\)，\(F_k=0\)，只能保留未归一化零恒等式。

以上是解析校准，不是新的数值筛查。本稿未运行或导入 NW 作者或审稿者的程序，也没有把它们的执行计数记作自己的验证。

## 6. 已得到的连接与未解决的量

NL3 与 NL8 为 TE 的非负三点系数提供了原 source-plus-vacuum 删除响应表示，全部分区权重、端点和限序明确。这使后续几何探索可以直接针对原平均 \(\beta_{R;k}(i,j)\)。

该等式没有给这些平均或其三重平方积分一个尺度一致的正下界。原平均的平方也不能自动升级为真实 Gaussian deleted-output likelihood 的 \(\chi^2\) 控制，更没有把 NW 的 Gaussian covariance 参照变成实际 Ising 输出。native odd geometry 仍是另一原实验。

本稿没有证明或使用 \(\mathcal Q_X\) 的三访问链上界、三阶分量质量矩、指定命中子和曲率符号或 NW17 正漂移预算。没有从这些未证对象推导 \(O(t^3)\) 或其他 remainder。正 Binder 幅度、固定幂次全部实网格场律、所有 Schwartz moments、OS 与完整非高斯共形协变仍待解决。

## 7. 冻结来源和角色

完整新读 NW 主稿 1–388 LF、source 1–358 LF、review 1–273 LF 及 review-source 1–236 LF。采用 NW1–NW3、NW18 的有限分量恒等式和 NW 第 8 节的 outer-first 边界；其他结论只用于划定未证范围。未新读其全部 CL/NPR/NI/PC 祖先，NW review 的 PASS 不是本连接的证明前提。

TE 主稿及 source 已在同批紧前的独立复核中完整直接阅读且字节未变；本补充重新读取主稿 1–111、354–377 LF，核对原源、Z/J 归一化、同 SQ 及条件连续极限范围。新连接不依赖 TE27 的额外 kernel 收敛假设。源记录保存六份实际冻结对象的完整 bytes、LF、Git blob 与 SHA256，清楚区分本批新对象和固定 baseline commit。

上述 native_witness、root 的讨论是本批贡献记录，不是先前仓库中的主证明，也不主张更早公开优先权；采用的数学输入仍是冻结 NW/TE。spectral_coercivity 未参与该连接的提出或推导，担任本稿的独立审稿者。其初稿校对指出极化展开一次项前漏一个加号；本版只修复该数学符号并补全贡献说明，原稿全文与可逆更正记录保存在 source，最终冻结审查另行记录。没有修改 NW、TE、既有 review/source、其他 unit、导航或 repository 指南，也未执行远端保存或提交。
