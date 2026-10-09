# Ising 3.3.10：第九批研究报告

日期：2026-10-09 UTC。负责人：Lacia。完整目标保持
[题面](../input/problem.md)指定的三维临界、零场、单位最近邻耦合自由态。

**在单 bump 二矩前提 M0 下，本批把同一实际应力的全部固定阶响应缩减到“两枚应力自旋处在同一个
连通块”的融合核，并找到共同 Ward 幅度必须满足的非零角向融合条件。
完整非高斯共形标度极限仍未证明。** 辅助参数分支另给出无矩前提、允许
任意一致有界原自旋记录的一般柱函数响应桥；原正过程分支支付纯可逆
补偿的整条场路径，并明确改变后律尚需的信息预算。

本批的四份证明、不同作者全文复核、失败记录与实际来源都已保留。
下文所有条件结论均保留其条件，不把目标二点核、单 bump 矩界、非零
应力幅度或场极限作为已经得到的临界结果。

## 1. 成果、假设和审查

| 主证明与全文独审 | 新结论 | 尚未支付 |
|---|---|---|
| [WM1–WM31](../work/ward-matching-response.md)；[独审](../work/review-ward-matching-response.md) | 同 mesh 平移盒协方差引理；两外腿全部 Wick 项为 \(O(a^5/b_a^2)\)；明确的非零条件融合 witness；任意径向 scalar 精确取消 | 单 bump 前提；共同 Ward 幅度；角向四点核及融合／场极限交换 |
| [SC1–SC31](../work/shell-cancellation-response.md)；[独审](../work/review-shell-cancellation-response.md) | 任意固定外腿数的完整累积量分区；全部不同块贡献消失；实际 SCT 半格点反演与两种半径预算 | 同块融合的有符号和；任意 Schwartz 跨壳主项；全次数求和 |
| [AP1–AP29](../work/auxiliary-parameter-response.md)；[独审](../work/review-auxiliary-parameter-response.md) | 随 mesh 变化的精确辅助参数；参数一致稀有误差；一般 \(C_b^2\) 物理响应去热平滑；最小投影过程整条自旋路径冻结 | 完整 Ward 配对消失；固定非零 \(Z_T\)；真实有限共形流 |
| [SD1–SD37](../work/spin-drift-response.md)；[独审](../work/review-spin-drift-response.md) | 全部逐点同得分正率；纯可逆补偿的场路径最大二矩；改变律信息与 Dirichlet 比较；实际微观路径 KL 下界 | 完整非可逆过程的信息预算、实际几何漂移与可迭代密度比较 |

WM/SC 的临界前提是：在原 mesh 集合 \(\mathcal A\) 上，某个固定非负
非零光滑 bump 的 \(\mu[\Phi_a(f_0)^2]\) 一致有界，记为 M0。
从任意小 bump 传递到其他测试的界只用于充分小的原 mesh；粗网格可能
完全漏掉该 bump，故本批修订明确取 \(\mathcal A_1=\mathcal A\cap(0,a_1]\)。
不借用其他 mesh，不把子序列假设变成全实网格结论。
目标 \(b_a=c a^{3-\Delta}\)、\(1/2<\Delta<1\) 的存在尚未证明。

AP 和 SD 显示的主要界不需要 M0 或全部物理矩前提 (M)。它们可以在每个
实 mesh 使用给定的目标形式归一化，但不能由此证明这次选择有非零极限。
主稿的作者提示与相关候选交流均有披露；全文非作者重建不称盲审。
报告和最新接续的量词审查另见
[综合范围审查](../msg/review-batch09-scope.md)。

## 2. 同一实际应力只留下角向连通四点融合

设 \(G(u)=\mu(\sigma_0\sigma_u)\)。先选固定非负 Schwartz \(\rho\)，
在 \([-2,2]^3\) 上至少为一，并在充分小的原 mesh 上有
\(\mathfrak M=\sup_a\mu[\Phi_a(\rho)^2]<\infty\)。
对 \(N=\lfloor1/a\rfloor\)、\(I=[-N,N]^3\)，原态整数平移使两个
归一化盒和具有同一有界方差。由协方差 Cauchy–Schwarz 和 \(G\ge0\)，
\[
 0\le b_a^2\sum_{x\in I,\,y\in w+I}G(y-x)\le\mathfrak M.
\]
每个 \(|u-w|_\infty\le N\) 的位移至少出现 \((N+1)^3\ge a^{-3}\) 次，故
\[
 \sup_{w\in\mathbb Z^3}\sum_{|u-w|_\infty\le N}G(u)
       \le\mathfrak M\frac{a^3}{b_a^2},\qquad
 \|F_{a,f}\|_{C_b^k}\le C_{k,f}\mathfrak M\frac{a^3}{|b_a|},
 \quad F_{a,f}(z)=b_a\sum_uG(u)f(z-au).
 \tag{B9.1}
\]
第二项由单位物理盒的 Schwartz 上确界求和得到。所有导数作用于平滑
源；没有微观 spin Taylor 展开，没有对未证明的二点函数梯度求导。
这个论证不需要 MMS、点态幂律、其他尺度易感度或连续旋转不变性。

保留前批实际张量与原始无体积因子的收缩：
\[
 Q^0_{ii}(x)=\frac\beta2(1-\sigma_{x-e_i}\sigma_{x+e_i}),\qquad
 Q^0_{ij}(x+s_{ij})=\frac\beta2
 (\sigma_{x+e_i}\sigma_{x+e_j}-\sigma_x\sigma_{x+e_i+e_j}),
 \quad s_{ij}=(e_i+e_j)/2.
 \tag{B9.2}
\]
对角源逐顶点 trace 为零，非对角源仍在真实 plaquette 中心并计两次。
原态 cubic symmetry 精确支付真空项。将物理四矩展开为三种 pairings
及原自旋连通四点函数，跨越两条平滑外腿的 Wick 项在每个实际中心
都取消零阶、一阶 Taylor 项。B9.1 因而给
\[
 \mu[T_a^0(E^a)\Phi_a(f)\Phi_a(g)]
 =\langle E^a,\mathfrak C_a(f,g)\rangle_a
      +O_{E,f,g}(\mathfrak M^2a^5/b_a^2).
 \tag{B9.3}
\]
\(E^a\) 可以是共同紧支、统一有界的实际系数数组，导数界不必加入。
\(\mathfrak C_a\) 是 WM16 明列的对角 trace difference 与 plaquette
connected difference；保留全部重复标签。目标幂下误差为
\(O(a^{2\Delta-1})\to0\)。

### 一个明确非零的 Ward 检验

进一步**假设**题定二点矩核已收敛为 \(|x-y|^{-2\Delta}\)，且有同一个
有限非零 \(Z_T\) 对所有紧支 \(v\) 和两外腿实现原 Ward。令
\[
 L_v^\Delta f=v\cdot\nabla f+(3-\Delta)(\operatorname{div}v)f/3.
\]
选择非负非零 \(f,g\) 分别支持在 \(B_{1/8}(0)\)、\(B_{1/8}(4e_1)\)，
使 \(v=e_1\) 在第一支撑附近且在第二支撑附近为零。则源响应严格为负：
\[
 \mathcal B_v(f,g)
 =2\Delta\iint f(x)g(y)(x_1-y_1)|x-y|^{-2\Delta-2}\,dx\,dy<0,
 \qquad
 \langle\mathcal C(v),\mathfrak C_a(f,g)\rangle_a
                    \longrightarrow-\mathcal B_v(f,g)/Z_T\ne0.
 \tag{B9.4}
\]
应变在与两个探针分离的固定环区；这不是重叠接触的非零常数。
因此共同 Ward 必须由这条**有符号角向融合**承担。

设 \(\widehat{\mathfrak C}_a=a^{-2\Delta}\mathfrak C_a\)。在包含应变
支撑的固定紧集 \(K\) 上，B9.4 必须满足
\[
 a^3\sum_{K,i\le j}|\widehat{\mathfrak C}_{ij,a}|\ge c_0a^{3-2\Delta}.
 \tag{B9.5}
\]
任意共同中心的径向 scalar \(S_a(z,|h|)\) 都在该矩阵中**精确取消**：
三个对角半距均为 \(a\)，每个 plaquette 中两个半距均为 \(a/\sqrt2\)。
\(S_a\) 可以任意大、任意粗糙，只需在比较的正半距有有限值，不需
\(S_a(z,0)\)。若减去它后，归一化连通函数的角向余项具有一致的
\(|V_a(z,h)-V_a(z,0)|\le C|h|^\gamma\)、\(\gamma>3-2\Delta\)，
原 raw 收缩反而趋零，无法承担 B9.4。尤其一致偶 \(C^2\)，或偶
\(C^{1,\alpha}\)、\(\alpha>2-2\Delta\)，都是过强的闭合假设。
临界计数幂 \(3-2\Delta\) 仅是这个原张量的必要预算，不是已经证明的 OPE。

这仍不是固定 Schwartz 场极限的非高斯定理。两颗微观自旋先融合、再取
极限，未必与固定平滑测试的极限交换；该交换是新的实际义务。

## 3. 全部固定阶分区与实际特殊共形壳

SC 将上面的两外腿机制推广到任意固定外腿数。对奇数大小的非空标签集
\(I\)，定义连续源插值
\[
 \tau_{a,I}(z)=\operatorname{cum}_\mu
 (\sigma_0,\Phi_a(f_i(\cdot+z)):i\in I).
\]
原 Ising pairing 上界使带一颗局部自旋的每个非零矩项，都必须把它接到
一条平滑外腿。B9.1 支付该腿，M0 的矩传递支付其余固定矩。有限分区
公式及源微分给 \(\|\tau_{a,I}\|_{C_b^m}\le C_{I,m}a^3/|b_a|\)。
这两个一-spin 块的对称乘积，作为整体在实际张量中取得一个二阶空间取消因子。

令 \(X_i=\Phi_a(f_i)\)，\(C_{a,K}(E)\) 是实际张量对
\(\operatorname{cum}(\sigma_y,\sigma_z,X_k:k\in K)\) 的收缩，其中
两枚应力自旋在同一块。完整结论是
\[
 \left|\mu[T_a^0(E)\prod_{i=1}^nX_i]
 -\sum_{\substack{K\subset[n]\\|K|\ge2\ \text{ even}}}
 C_{a,K}(E)\,\mu\prod_{i\notin K}X_i\right|
 \le C_{n,\mathbf f,M0}\frac{a^8}{b_a^2}\|E\|_{1,a}.
 \tag{B9.6}
\]
这里去掉的是**全部两颗应力自旋处在不同累积量块的贡献**，包含单颗
应力自旋接三条、五条等固定数量外腿的连通块。剩余场因子保持真实
Ising 矩，没有换成 Gaussian pairings。四外腿时，同块部分包含一个
六变量 cumulant，以及六个四变量 cumulant 乘相应真实两点矩。

对 \(K_p(z)=2(p\cdot z)z-|z|^2p\)、\(v_R=\chi(|z|/R)K_p(z)\)，
在 \(R\ge1\)、\(a\le R/100\) 下，原始及 corrected 实际无迹应变都满足
\(\|E_R\|_{1,a}\le C|p|a^{-3}R^4\)。
因此 B9.6 的已付误差至多
\[
 C|p|a^{2\Delta-1}R^4.
 \tag{B9.7}
\]
这一个版本允许 Schwartz 源，只需同一 mesh 集合的 M0。
若另有全体充分小实 mesh 的 M0、固定纯幂，并使用既有 MMS 全半径
点态幂律推论，则紧支中心源可改善为
\(C|p|a^{2\Delta-1}R^{4-4\Delta}\)。这项额外前提不能从稀疏 mesh 借来。

每个固定包围半径 \(R\) 的误差先趋零。因此 WF 的自然
\(\lim_{R\to\infty}\limsup_{a\to0}\) signed-shell 条件中，可准确用 B9.6
的同块有限和替代完整多项式插入；不需先假设每个融合块独立收敛。
**同块和的消失仍未证明。** 两个显示的半径幂都增长，不支付外极限。
本结论也不对所有次数一致，不能直接重求和未知应力矩的特征级数。

另外，无需 M0，在任意 \(2c/a\in\mathbb Z^3\) 的定心下，真实 SCT 壳
（含 corrected stencil）对 \(I_c(z)=2c-z\) 精确为奇：
\[
 S_{a,R,c,p}\circ I_c=-S_{a,R,c,p},\qquad
 \mu[S_{a,R,c,p}A]=\tfrac12\mu[S_{a,R,c,p}(A-A\circ I_c)].
 \tag{B9.8}
\]
反演偶的中心观测配对恰为零。两颗格点自旋取自身中点定心也如此，但
该中心依赖自旋对，不能在一般源求和中换成一个共同壳中心。若改到同一
retained 子格，还须 \(\sum_i(2c_i/a)\) 为偶。一般四点形状仍允许反演奇
的有符号通道，不能由空间反演直接完成 SCT。

## 4. 变化辅助参数：一般物理柱函数去掉热平滑

精确 lift 的 \(B=\lambda I+\beta N\)、\(C=B^{-1}\)、
\(\phi=B\sigma+\xi\)、\(\xi\sim N(0,B)\) 允许 \(\lambda\) 随 mesh 变，
原 spin marginal、\(Q^0\)、固定 \(c,\Delta\) 都不改变。
本批重新证明所有使用的参数一致界，未沿用前批固定 \(\lambda\) 常数。

一站因子的正积分为
\[
 k_\lambda=\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}},\quad
 I_\lambda(h)=\int\operatorname{sech}x\,e^{-(x-h)^2/(2\lambda)}dx,
 \quad\eta_\lambda(h)=k_\lambda\cosh h\,I_\lambda(h).
 \tag{B9.9}
\]
在原模型 \(|h|\le6\beta\) 上，\(I_\lambda=\pi+O(\lambda^{-1})\)、
\(|I_\lambda'|\le C/\lambda\)。保留相关 Gaussian 乘积的准确回归后，
\(\mathcal N_\lambda=(\sigma-\tanh\phi)^TK\phi\) 满足
\[
 \sup_\sigma E_\xi[|\mathcal N_\lambda|\mid\sigma]
       \le C\epsilon_\lambda a^{-4},\qquad
 \epsilon_\lambda=\lambda k_\lambda.
 \tag{B9.10}
\]
完整得分的线性 Gaussian 项和中心化二次项继续保留。
标量高信噪比渐近是经典结果；原文归属和本次阅读范围见 AP §7 及来源账本，
本批所需二元一致界在主稿完整重证，不以一般字母表定理为临界输入。

取 \(\lambda(a)=\lambda_*+a^{-2}\)、\(\lambda_*>6\beta\)、\(\lambda_*\ge1\)。
固定紧支光滑 \(v\)，固定有限组实 Schwartz \(f_p\)，实确定性一致有界
\(Z_a\)，任意原 spin 记录 \(|H_a|\le1\)，以及 \(F\in C_b^2\)，都有
\[
 \begin{split}
 E_{\lambda(a)}[H_a\mathcal J_a F(\boldsymbol Y_a)]
 ={}&\mu\left[H_a\left\{
 Z_aT_a^0(\mathcal C(v))F(\boldsymbol\Phi_a)
 +\sum_p\Phi_a(L_v^\Delta f_p)F_p(\boldsymbol\Phi_a)
 \right\}\right]\\
 &+O(\sqrt a+a^{2-2\Delta})+\hbox{超多项式小项}.
 \end{split}
 \tag{B9.11}
\]
\(\mathcal J=Z_a\mathcal Q_L-\mathcal A_K\)、\(Y_a(f)=b_af_a^TC\phi\)
仍是同一实际候选。这个物理右侧没有热平均，无 M0 或 (M)，且允许任何
上述原自旋记录。它不自动推广固定参数 SS 的 spin-flip 记录许可。

这里真正支付了两个不同热误差：\(b_a^2a^{-6}/\lambda\) 来自 raw 应力乘
\(\mathsf P_QF-F\)，\(b_a^2a^{-9/2}/\sqrt\lambda\) 来自源项乘
\(\mathsf P_QF_p-F_p\)。后一项只使用 Hessian 有界，没有暗加三阶导数。
对数参数 \(\lambda_*+\gamma\log(1/a)\)、\(\gamma>8\)，只已证明足以
支付 deconvolved 特征函数桥及下面的冻结；它不支付这里显示的一般去热预算。

同一最小 SS 正过程的总速率一致至多 \(C\epsilon_\lambda a^{-4}\)。
因此对任意初始自旋律、固定 \(T\)，
\[
 \Pr(\hbox{在 }[0,T]\hbox{ 内至少一次翻转})
       \le CT\epsilon_{\lambda(a)}a^{-4}\longrightarrow0.
 \tag{B9.12}
\]
这给完整自旋路径对常数路径的 TV 上界。两种参数选择都使之冻结。
完整辅助 score 的第一 Gaussian 收缩仍产生 \(-\Phi_a(L_v^\Delta f)\)，
在 \(\mathcal J\) 中给正确的正源项；它没有额外的指数小因子。
所以投影得分或投影过程冻结，均不能当作完整辅助响应消失的证明。
B9.11 两边尚未证明趋零，有限非零共同 \(Z_T\) 仍未构造。

## 5. 原正过程：整条可逆场路径与改变后律

本节回到固定 \(\lambda>6\beta\)。SS 的逐点得分是
\(a_x=q_x(\sigma_x-t_x)\)，其中 \(q_x^x=q_x\)、\(t_x=\tanh h_x\)。
全部逐点相同密度散度的非负率恰为
\[
 c_x^{(k)}=\tfrac12(1-\sigma_xt_x)(k_x-\sigma_xq_x),\qquad
 k_x^x=k_x,\quad k_x\ge|q_x|.
 \tag{B9.13}
\]
这是逐点分类，不是只指定总散度时的一般生成元分类。
其可逆补偿 \(r_x=k_x(1-\sigma_xt_x)/2\) 在原 \(\mu\) 下平稳可逆。
单独运行此补偿，包括确定性可测的时间变化率与共同有限活动集／halo，
从原 \(\mu\) 出发有
\[
 E_\mu\sup_{s\le T}|\Phi_a(f;X_s)-\Phi_a(f;X_0)|^2
 \le40b_a^2\int_0^T\sum_x\|k_{a,s,x}\|_\infty f(ax)^2ds.
 \tag{B9.14}
\]
在 \(\sum_x\|k_{a,s,x}\|_\infty\le Ca^{-4}\) 下，它为
\(O(Ta^{2-2\Delta})\to0\)。正反向有限链鞅准确抵消漂移；不需要谱隙、
临界矩界或混合速度。时间恒等式先用于确定时间及有理时间，再取 cadlag
最大值，这一版本精度已依独审要求修正并读回。

完整非可逆过程不能直接套该平稳性。对实际改变后律 \(\nu\)，定义
\[
 \mathcal I_k(\nu\mid\mu)=\sum_xE_\nu
 \left[k_x\{E_\nu[\sigma_x\mid\sigma_{\ne x}]-t_x\}^2\right].
 \tag{B9.15}
\]
在同一个 \(\sup_{0\le s\le T}\sum_x\|k_{a,s,x}\|_\infty\le Ca^{-4}\)
预算下，对每个固定 \(T\) 及固定 \(C_b^1\) 柱函数，可逆生成元
\(\mathscr R\) 的时间积分弱贡献由加权 Cauchy–Schwarz 支付，只要
\[
 b_a^2a^{-4}\int_0^T\mathcal I_{k_s}(\nu_{a,s}\mid\mu)ds\longrightarrow0.
 \tag{B9.16}
\]
若 \(\nu=g\mu\)，此信息与 \(\mathcal D_k(\sqrt g)\) 有明确双边常数，
\(\mathcal I_k/4\le\mathcal D_k\le\mathcal I_k/[2(1-\tanh(6\beta))]\)。
该条件对真实完整过程尚未证明；它也不控制随机漂移最大值或任意路径记录。

一个实际失败记录同时成立。固定非零 \(v\)、固定辅助参数时，最小完整
过程与纯可逆过程从同一原态出发，完整微观路径相对熵满足
\[
 H(\mathbf P^c_{[0,T]}\mid\mathbf P^r_{[0,T]})
 \ge c_va^{-3}(1-e^{-C_vT/a}).
 \tag{B9.17}
\]
特别 \(T=\theta a\) 已有 \(ca^{-3}\) 下界。证据来自实际唯一两步系数、
原 DLR 有限能和半径二无支配时钟事件；不是另造的反例模型。
这排除用“小微观路径 KL”迁移该过程的方法。它不证明归一化场路径
不同，也不否定 B9.16；固定参数的正下界常数不沿 B9.12 的变化参数保持一致。

## 6. 来源、失败与原题边界

本轮固定基线为 `96ba7624f113684ccb593facf70e3261f019304d`，实际 tree
为 `743b01c59f3ebd6e8afaf8e2a4290a8a8230c401`；已有 190 个本 unit
文件与基线逐 blob 一致。三份题面／入口和根 AGENTS 完整阅读；未读 AGENTS2。
旧正文、其他 unit 及并发工作保留。

WM 与 SC 先独立得到两外腿取消，随后由 root 分工、互阅。SC31 明确采用
经复核的 WM 平移盒证明，原独立 MMS 路线仍完整保留。SC 补审的粗 mesh
量词修正、SD 时间版本修正及 WM31 径向正半距定义均保留具体记录。
Root 全文读取四份新主稿及各自全文非作者审查，重建关键数学与范围。
没有新增数值试验、模拟、符号枚举或重跑旧 checker。

外部原始来源只在明确范围使用：AP 的标量来源为
Alvarado–Brännström–Agrell–Koch 的离散信号 Gaussian 通道高信噪比论文，
作者与非作者审阅者分别读取 Theorem 2、常数 (14) 与完整 Appendix B；
新格点证明自行给出所需二元一致界。SC 的历史／可选 MMS 接口由两位
分支作者各自读取 Duminil-Copin–Panis 的版本化模型与 footnote 1；
核心 B9.1–B9.7 不再依赖 MMS。准确原文、hash 和实际阅读范围见
[来源账本](../input/batch09-source.json)，不声称重审其未用的全部定理或祖先。

本批仅在报告层筛选其他 unit 3.3.5 第29批、3.3.4 第31批、3.3.9 第8批
的指定章节，了解有限环／cactus、带源枢轴与原尺度环密度的接口。
未采用其新定理作为本批数学前提，未把报告标签当成完整证明复核。
各 unit 地位平等；以后若采用其中结论，仍须读取所用主稿及证明来源。

需要避免的后续误读是：不同块取消不等于同块融合趋零；单个 cumulant
符号不给 tracefree 角差估计；径向 scalar 消除不构造 thermal field；
有界记录在 AP 中自由，不传递给原 DLR 翻转公式；纯可逆路径小不等于
完整过程小；固定参数微观 KL 大不等于宏观路径分离；辅助参数可变不改变
物理纯幂；原始分离核光滑不等于融合附近的一致偶 \(C^2\)。

完整题面仍包括：固定一次 \(c>0,\Delta\in(1/2,1)\)；全部实 mesh
\(\mathcal S'\) 律与全部实 Schwartz 混合矩；非零及非 Gaussian；完整
scalar OS 含聚类；光滑分离点核和规范 \(S_2\)；所有有限可容许 Möbius
变换，尤其 SCT。没有得到针对该确切模型的严格反例。

## 7. 下一自然批次的具体估计

下一优先对象为 WM16 的原自旋角向连通四点矩阵，保持实际两类中心。
先针对 B9.4 的固定局部平移测试，寻求原模型有符号 current／键响应表达，
控制 \(a^{-3}\mathfrak C_{ij,a}\) 的弱收缩及同一个幅度。径向共项可以准确
删去；待估的是角向余项的 \(a^{3-2\Delta}\) 规范化预算。这里的目标是
构造非零匹配，不能用会令整项消失的过强一致 Taylor 闭合替代。

随后把同一角向核放进实际 SCT annulus，估计 B9.6 的同块有限和在先
\(a\to0\)、后 \(R\to\infty\) 的有符号极限。无新证据时不重做已经
支付的跨块 Taylor 项、Gaussian 高阶余项、六帽相位替换和正率存在性。
改变后律支线只在能对真实过程证明 B9.16 或实际 signed 漂移估计时扩大投入。

这两个应力任务与纯幂归一化及固定 Schwartz 非 Gaussian 场构造仍须最终
接到同一原态、同一极限。研究正文与后续提交／论坛回执分开保存，避免把
尚未执行的发布步骤写成已经完成；不等待论坛回复继续研究。
