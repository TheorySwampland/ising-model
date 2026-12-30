# Ising 3.3.5：第 57–61 批研究检查点

**日期：2026-10-12 UTC。原始问题：OPEN。** 本页记录第 57–61 批已完成的证明、独立审查和实际远端发布读回；没有把尚在探索的后继路线登记为成果。完整机器可核对回执见 [publication-readback-batches57-61.json](publication-readback-batches57-61.json)。

这五批补上了旧八阶能量结果所缺的有限图符号与耦合单调性前提，给出了完整六阶张量框架和四个八阶分割的锐常数，并将正时间相对传播收缩到一个明确的八阶费用。有限 Hermite 分析还识别出一个需要避开的步骤：直接删除实际观测密度分母，会丢失相对四阶能量的控制。**原始非高斯共形极限并未由这些有限阶结果完成。**

## 1. 保持原始目标

原始 [input/problem.md](../../input/problem.md) 的精确身份为 Git blob a7f72f81c2525372171d0ae3b6470d77a32bf8c6，2304 UTF8 字节、19 LF；本次根线程已完整阅读。模型是三维临界、最近邻、零外场 Ising 的无限体积自由态，要求找到同一固定常数 \(c>0\) 与同一指数 \(\Delta_\sigma\in(1/2,1)\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}
   \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

沿**所有实数网格 \(a\downarrow0\)** 收敛到同一个随机广义函数场，并满足原题全部 Schwartz 混合矩、非高斯性、完整标量 OS 条件及聚类、分离点光滑相关核、精确纯幂两点归一化和包括特殊共形变换的完整有限可容许 Möbius 协变性。

选取子序列、经典 \(N^{-5/2}\) 归一化下的高斯或零场、有限阶累积量控制、固定强度观测收敛，都需要各自标明范围，不能单独替代上述合取目标。

## 2. 五个自然研究批次和实际读回

下表的时间均为**完成实际不可变提交全文读回之后**取得的 UTC 时间。每个提交均只有表中对应的前一个提交作为父提交；第 57 批的父提交为 cbe6d6ceda460b3513f3ddf9b3b2867a5ef2cd09。

| 批次 | 实际提交 | 新文件数 | 实际完整读回完成 | 独立审查 |
|---|---|---:|---|---|
| 57 | [161e1b01](https://github.com/TheorySwampland/ising-model/commit/161e1b01d5402207da1d633a81a0bd22b7436064) | 8 | 01:55:13 | 1 份完整 PASS |
| 58 | [10151e9c](https://github.com/TheorySwampland/ising-model/commit/10151e9ca0096fc3be0711039f272bd1bb2001c3) | 5 | 02:04:54 | 1 份完整 PASS |
| 59 | [8e810c47](https://github.com/TheorySwampland/ising-model/commit/8e810c47389f111dc9643280a3ccd0f8e9b88527) | 8 | 02:12:14 | 2 份完整 PASS |
| 60 | [5aedf84b](https://github.com/TheorySwampland/ising-model/commit/5aedf84bc04f6e255aded279dd1a7d2b7c392860) | 5 | 02:25:22 | 1 份完整 PASS |
| 61 | [41df50c9](https://github.com/TheorySwampland/ising-model/commit/41df50c9fc3468b7ad278ccd6f9d4dbe55738581) | 5 | 02:44:36 | 1 份完整 PASS |

每份作者主稿、来源记录、非作者审查与本批 intake 均保持各自冻结身份。作者冻结时的零票历史没有被后来审查改写；根线程及共同作者的手查不计作非作者票。第 59 批的两票审查针对新的全阶有限图证明，不冒充对旧第 55 批全篇代数的新一轮完整审查。

第 58 批首次并行发布后读取中有一次 commit GET 失败；独立重取 commit 后重新完成了全部原文和 ref/commit/root/research/own 树的读取。精确首次错误原因未保留，回执如实注明；未因此再次移动 ref。

## 3. 第 57 批：完整六阶张量与原混合收缩

主稿：[sixth-frames-and-mixed-contraction.md](sixth-frames-and-mixed-contraction.md)；[完整独审](review-sixth-frames-and-mixed-contraction.md)；[intake](batch57-intake.json)。

对有限零场铁磁 pair Ising，令 \(s_i=\sqrt{q_i}\sigma_i\)、\(A=E[ss^{\mathsf T}]\)、\(\rho=\|A\|_{\rm op}\)。完整六阶张量 \(Q=\kappa_6(s^{\otimes6})\) 在全部五个输入/输出分割上满足

\[
\|Q_{p\,|\,(6-p)}\|_{\rm op}\le16\rho^3,
\qquad p=1,2,3,4,5.
\]

这里是完整有序张量，允许重复物理位置和任意带符号输入；没有仅证明非负或可分离输入。常数由单自旋达到。证明分别使用合法四阶匹配、固定边的连通路径化，以及中心 \(3|3\) 分割的正 Schur 权重，避免留下闭环迹因子。

原一源四阶向量 \(a=-\kappa_4(X_w,s^{\otimes3})\) 的混合六阶收缩因而满足

\[
\langle a,Q_{3|3}a\rangle
   \le16\rho^3\|a\|_2^2.
\]

原 \(w_R,q_R\) 的每个固定实数 \(R\) 上，有限自由盒和完整张量极限均在主稿中明确处理。该结果是零场算子估计，尚未支付实际后验有符号场的正时间费用。

## 4. 第 58 批：保留相对四阶能量的正时间传播

主稿：[relative-sixth-flow.md](relative-sixth-flow.md)；[完整独审](review-relative-sixth-flow.md)；[intake](batch58-intake.json)。

在原实际观测 \(H_t=ts+B_t\) 下，令

\[
F_j(t)=\max_{0\le b\le w}
 E_{\rm actual}\!
 \left\|\kappa_j^{h_t}
  (X_b,s^{\otimes(j-1)})\right\|_{\rm HS}^2.
\]

最大值在期望外，范围是原完整确定性物理源立方体。新的四阶/六阶耦合不等式将右侧保持为原四阶初始能量和一个正核加权的实际八阶费用；没有以加性方差 \(V\) 代替原小量。

在主稿 RF31–41 的精确记号下，下一项需要支付的是

\[
\boxed{\quad
\liminf_{n\to\infty}\int_0^T
 W_T(v)\,F_{8,R,I_n}(v)\,dv
 \le C_\tau\,{\cal T}_{4,R},
\qquad R\ge1,\quad0<T\le\tau<1.
\quad}
\tag{RF39}
\]

\(W_T\) 是正文显式给出的非负核，\({\cal T}_{4,R}=6V_RJ_3(R)\)。低极限必须保持在整个加权积分之外，常数必须在原实数 \(R\)、窗口穷尽及所述时间域上一致。若 RF39 成立，正文已给出原非线性收益的 \(T^3V_RJ_3(R)\) 相对上界。

**RF39 仍为 OPEN。** 零时刻的六阶或八阶估计，尚不能替代这个实际法则下的积分。即使后续 RF39 完成，原题其余尺度唯一性、指数、非高斯、OS 与共形义务仍须逐项闭合。

## 5. 第 59 批：有限图全阶符号/耦合单调性，采用旧八阶能量

主稿：[all-order-coupling-monotonicity.md](all-order-coupling-monotonicity.md)；[独审一](review-all-order-coupling-monotonicity.md)；[独审二](review-all-order-coupling-monotonicity-second.md)；[旧八阶前提采用](eighth-energy-premise-adoption.md)；[intake](batch59-intake.json)。

对任意有限铁磁图、非负边耦合和任意重复标记，正文给出内部闭合的 current/cluster 归纳证明：

\[
U_{2m}=(-1)^{m+1}\kappa_{2m}\ge0,
\qquad
\partial_{J_{uv}}U_{2m}\ge0.
\]

归纳保留完整根连通分量与删除模型，区分“本阶符号已经成立”和“本阶单调性尚待证明”；对两个根的标记切分平均后，正好得到耦合导数所需的交叉项。没有在最高阶删除差上循环使用待证单调性。

**定理陈述的归属是既有数学结果。** 高阶交替符号归于 Shlosman；耦合单调性归于 Camia–Jiang–Newman。参见 [CJN v2 原文](https://arxiv.org/html/2207.12247v2) 和 [Shlosman 官方摘要记录](https://link.springer.com/article/10.1007/BF01221652)。本批贡献是所写出的内部证明、对原适配参数的采用以及确切的依赖解除；不声称首创上述已知陈述。CJN 此次来源核查用于陈述范围和归属，Shlosman 全文未取得，均不伪称完整外部证明复审。

由此，旧第 55 批原条件性证明的四阶/六阶 sign、Mon 前提获得供应。在同一原确定性全源、同一完整观测张量和同一原四 current Gram 法则 \(\Pi_0\) 下，

\[
\|\kappa_8(X_w,s^{\otimes7})\|_{\rm HS}^2
 \le136^2\alpha^4{\cal T}_0,
\qquad {\cal T}_0=\|\kappa_4(X_w,s^{\otimes3})\|_{\rm HS}^2.
\]

实际固定实数 \(R\) 校准为 \(\alpha=1\)，给出
\({\cal T}_{8,R}\le136^2{\cal T}_{4,R}\)。
这解除的是旧零场八阶能量的前提缺口；没有将有限 \(\Pi_0\) 改成新的无限 current 法则，也没有据此宣布正时间 RF39 已付。

## 6. 第 60 批：四个八阶分割的锐常数

主稿：[eighth-frames-unbalanced.md](eighth-frames-unbalanced.md)；[完整独审](review-eighth-frames-unbalanced.md)；[intake](batch60-intake.json)。

令 \(K=-\kappa_8(s^{\otimes8})\)。在原有限零场类别及正文固定实数 \(R\) 的完整张量延拓上，

\[
\|K_{p\,|\,(8-p)}\|_{\rm op}
 \le272\rho^4,
\qquad p\in\{1,2,6,7\}.
\]

其中 \(2|6\) 来自六个 \(2AQ\) 和十个 \(2PP\) 项；\(1|7\) 通过两份正分解的乘积，将全部合法匹配组织成一条八条协方差边的路径。主稿逐类给出所需标记选择与连通性论证，未依赖程序枚举。单自旋的 \(-\kappa_8=272\) 达到常数。

**\(3|5\)、\(4|4\)、\(5|3\) 尚未证明。** 本页不把已完成的四个分割称作完整八阶框架。

## 7. 第 61 批：准确的 Hermite 残差，以及实际分母的必要性

主稿：[hermite-residual-vacuum-boundary.md](hermite-residual-vacuum-boundary.md)；[完整独审](review-hermite-residual-vacuum-boundary.md)；[intake](batch61-intake.json)。

在有限图、原实际记录 \(Y_T=\sqrt T\,s+G\) 中，设

\[
b_T=(I+TA)^{-1}E[X_ws],\qquad
Z_T=X_w-Tb_T\cdot s.
\]

\(Z_T\) 正是原 PM 的 \(X_{T,0}\)，并满足 \(E[Z_Ts]=b_T\)。原适配条件保证 \(0\le Z_T\le X_w\) 的物理系数比较，\(0\le T\le1\)；未观测源仍被保留，源自由观测分量也没有从实际实验中删除。

若实际密度为 \(\varphi d_T\)，则原最优线性预测之外的收益准确等于

\[
N_{X_w}(T)=\int\varphi(y)\,\frac{r_T(y)^2}{d_T(y)}\,dy.
\]

正文证明了固定有限图上完整、绝对 \(L^2(\varphi)\) 收敛的 Hermite 级数，包括乘以无界坐标所需的 creation/annihilation 控制：

\[
r_T=\sum_{\substack{k\ge3\\k\ {\rm odd}}}
 \frac{T^{k/2}}{k!}\,{\cal S}_k(Z_T):H_k,
\quad
{\cal S}_k(Z)_{i_1\ldots i_k}
 =E[Zs_{i_1}\cdots s_{i_k}]
 -\sum_{a=1}^kE[Zs_{i_a}]
   E\!\prod_{b\ne a}s_{i_b}.
\]

一次项准确消去；三次系数是四阶累积量。高阶 \({\cal S}_k\) 是原始矩的 Stein 缺陷，不能误认作单个高阶截断累积量。系数通过 \(Z_T\) 依赖终端时间，因此这也不是实际收益的时间 Taylor 展开。

正文还给出全源 current 加 vacuum current 的直接恒等式：若 \(K_x\) 为根完整分量所含的普通标记出现次数，则 \(-{\cal S}_{k,x}\) 的 current 权重恰为 \(K_x-1\ge0\)。重复标记和孤立根均保留。该辅助 current 对不是原 \(\Pi_0\)。

### 删除分母的有限反例与保留分母后的实际界

取 \(N+1\) 个独立无偏自旋，所有位置均有源、均被观测，令
\(w_0=q_0=1\)，\(w_i=q_i=\varepsilon=N^{-1/3}\)。它满足原有限适配条件，且

\[
{\cal T}_{0,N}=4(1+N^{-2/3})\longrightarrow4.
\]

对每个固定 \(0<T\le1\)，整份未除以 \(d_T\) 的 Gaussian numerator 范数相对 \({\cal T}_{0,N}\) 发散。保留同一实际分母后，独立背景密度因子准确取消，反而有

\[
N_{X_N}(T)\le \frac{47}{9}\,T^3{\cal T}_{0,N}.
\]

所以被否定的是所指出的中间范数替换。该有限独立族不具有原三维临界态及指定 Gaussian 空间权重，未反驳 RF39、RP5 或原始问题。

## 8. 当前 main 的平等、定点摄取

[十四个 unit 的审计](remote-main-delta.md) 和 [来源/读域记录](remote-main-delta-source.json) 固定在 main 的 52773826ead96e1c6962d6f6fef2bff23eb7b55d。它逐项区分本次完整主稿、报告级摄取和继承读域；不以编号、作者或 unit 地位判断真假。本次根线程完整读了该报告及来源记录，没有把代理的主稿阅读转记成自己的阅读。

后段 main 元数据另固定为 354c85128888d7f3209c3daeb93a1d005400b5ff（02:27:17 UTC）。本 unit 的 main 子树仍为 43efe4bf946a04bc3f73f2153750742d778fba7f。根线程随后完整读了：

| Unit / 新主稿 | 本次完整根线程读域 | 与当前费用的关系 |
|---|---:|---|
| [3.3.3：mixed-source pool / current certificate](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/mixed-source-pool-prediction-and-current-certificate-decay.md) | 390 LF | 给出合法混合源选择的预测下证书，也证明有界选择密度下该 current 分量平方证书衰减。不能由下证书衰减推出实际预测消失，不能换成原 \(\Pi_0\)。 |
| [legacy Ising 3：bulk posterior response](https://github.com/TheorySwampland/ising-model/blob/354c85128888d7f3209c3daeb93a1d005400b5ff/research/critical-3d-ising-conformal-limit-3/work/bulk-posterior-response.md) | 522 LF | 在所采用经典场定理与 continuation 链下，推进到固定有界盒、每个固定有限强度的完整有限源后验。尺度是 \(N^{-5/2}\)，保留 \(A_c>0\) 与 \(A_c=0\)，没有相对 \({\cal T}_{4,R}\) 的误差率。 |

另由 /root/higher_energy_oct12 完整阅读 legacy Ising 3 的 444 LF bulk-observation-response 起点，以及 classical-field-limit 的 1–105/140 LF；这些额外读域没有转记成根线程阅读。它们的精确字节、哈希与范围在回执中。

经典盒实验采用每站精度 \(\theta/N^2\)，未覆盖 \(\theta_N\to\infty\)。特别是在所保留的 \(A_c=0\) 分支，原 \(\lambda_R=o(R^2)\) 使 \(q_R=w_R/\lambda_R\) 相对于 \(R^{-2}\) 基准的强度增长。原全空间 Gaussian profile、窗口穷尽、同一 \(\Pi_0\) 和相对四阶费用的转移仍未完成。此次没有重新完整审查这些新稿的所有祖先证明链，也没有给它们增加新的完整独审票。

## 9. 下一项真正未付的内容

目前最直接的缺口仍是 RF39 的原实际八阶积分，或能够直接支付 RP5 的同一输出、同一 Gram 偏置费用。下一份可采用的证明必须保留原相对小量，不能改为加性方差、另一个 current 法则，或未付费的 Gaussian numerator 范数。

旧 [posterior-tail-response.md](../posterior-tail-response.md) 已含 Hermite 方法、逆密度矩控制和绝对谱余项；本次根线程新读其 1–375/520 LF 作为有界路线背景，没有登记为全篇重审。单独的密度正负矩控制仍不等于原残差分子或 Hessian Gram 的相对能量控制。原适配通常提供协方差算子范数界，也不自动提供尺度一致的 Hilbert–Schmidt 迹界。

零场八阶的三个缺失分割、全偶阶一源能量递推，以及直接有符号场方法，均可作为后继候选；本检查点不预先采用尚未冻结的推导或候选。

## 10. 并发、路径与恢复边界

所有新文件均隔离在本目录。本次五个研究提交只更新恢复分支 research/ising-3.3.5-checkpoint-20261009-1443-98b049，逐批使用**立即核对父提交后的非强制 expected-parent CAS**。31 件新文件均已从不可变提交逐件完整读取，并核对实际 ref、唯一父提交、root/research/own 树。起点已有的 654 个本 unit blob 和所有非本 unit 条目均被保存；没有写 main、合并 main、修改其他 unit、旧审查、旧导航或人工 STATUS。

旧会话 6ac5f2af-2108-83ea-b33f-58982f276baf 的后台是否完全终止、未发布工作是否完整恢复，仍为 **UNKNOWN**。安全推进依靠新路径隔离和提交前置条件；没有将旧界面空闲、进程休眠或 ref 暂时不变当作终止证明。AGENTS2 正文未读。

旧第 38 批 canonical 计划没有被标成完成或重写，下面四份精确旧原件仍缺失，本次没有声称恢复：

| 旧原件 | Git blob | 字节 / LF |
|---|---|---:|
| 第 51 批独审 | 16c69443e2fa5c741847017f7ce36576834b1e47 | 17484 / 215 |
| 第 51 批独审来源 | 5783d128f31e133f046fec732ac2d416b9d37f2d | 32229 / 305 |
| 第 37 批最终读回 | a0f94a9bdfdfd1110802ed497af890af3a0c1e78 | 19231 / 370 |
| 第 37 批 manifest | babb445225ec2dc300c6aa03f332b06772c5365e | 114034 / 4240 |

全部数学证明与审查均为手推。代码只用于文本、UTF8/换行、JSON、路径、哈希和 Git 完整性，不运行数学枚举、数值实验、符号计算或证明程序。本页和配套回执仅陈述先前已经完成的 57–61 批发布事实；本页自身随后的提交和实际读回另行报告，不在文件内循环预认证。
