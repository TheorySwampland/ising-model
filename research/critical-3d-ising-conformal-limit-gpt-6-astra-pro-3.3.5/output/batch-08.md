# 第八批：连续旋转、配对接触与实际融合响应

日期：2026-10-07。模型和完整目标仍为 [原题](../input/problem.md)：固定零场、最近邻、单位耦合三维临界自由态的非零、非 Gaussian、固定纯幂全标度极限，包含完整标量 OS、单位二点规范和所有有限 admissible Möbius 构型。**原题尚未解决。**

本批完成了 peer 连续旋转与配对接触长链的独立重建，并沿本 unit 的实际固定幂 law 接口转移；独立融合路线又取得直接作用于微观键差的点核和所有固定阶格点差分，热迹路线得到真实耦合密度的完整概率比较。最后将原题剩余工作精确归为三个必须在同一极限上成立的输入，而不是继续把已经自动成立的条件列为额外假设。

## 1. 已有实际场极限的对称与接触

固定
\[
\Phi_a(f)=c_0a^{3-\Delta}\sum_z\sigma_zf(az),
\qquad c_0>0,\quad\Delta\in(1/2,1).
\]
先只假定某条已给定的 \(a_j\downarrow0\) 满足
\[
\Phi_{a_j}\Rightarrow\Phi
\quad\text{于强 }\mathcal S'(\mathbb R^3).
\]
这条序列可以稀疏，允许 \(\Phi=0\)，不附加全尺度幂上界 (P)。

### 连续 Euclidean 对称

[旋转主稿](../work/rotation-transfer.md) 与 [root 独审](../work/review-rotation-transfer.md) 证明：这个原已给定的 \(\Phi\) 的完整 law Euclidean 不变，对每个仿射平面满足完整多项式 RP。

起点是实际块方差规范
\[
Z_N(f)=\Gamma_N^{-1}\sum_x\sigma_xf(x/N).
\]
其族强紧，每个切向 law 非零。证明对整个多项式 OS 空间取得坐标谱锥；随后通过规范自伴点插入、对小热余量一致的实点双指数谱尾、有界 cutoff 复产品和精确 Gram 恒等式，完成连续角的归纳。

最关键的角增长为
\[
|s_{2k+2}(R_{\alpha+ib}X)|
\le C_X(1+|b|)e^{3|b|}.
\]
立方四分之一转周期的首个非零角频为四，严格 \(3<4\) 消去所有非零角频。没有假定圆谱锥、二点径向或有界热夹持点算符；两个中点 cutoff 的误差只移到实端点。

一般已有规范 \(b_j\sum_x\sigma_xf(a_jx)\) 的正 plateau 紧性和 Wick–Paley–Zygmund 强迫
\[
b_j\Gamma_{\lfloor1/a_j\rfloor}
\]
有界。于是原 law 可表示为某个实际块规范切向 law 的非负标量倍数，包含零。这一步只传递对称性，没有制造固定纯幂的非零场。

块规范全 \(N\) 族的固定测试旋转矩缺陷对 \(SO(3)\) 一致趋零；指定固定幂子列上也成立。无穷小旋转缺陷先在实际极限矩上微分，再作固定测试矩传递，没有微分一个无速率的小函数序列。

### Gaussian 配对接触

[接触主稿](../work/contact-transfer.md)、[有限代数与融合独审](../work/review-pair-fusion.md)、[正规 OS 独审](../work/review-contact-transfer.md) 给出
\[
\mathsf S_2(dx\,dy)
=dx\,[b\delta_0(d(y-x))+k(y-x)\,dy],
\quad b\ge0,\quad k\ge0,\quad k\in L^1_{\rm loc},
\]
以及全部完整矩的唯一部分配对公式
\[
\boxed{
\mathsf S_n
=\sum_{\pi\ {\rm partial\ pairing}}
b^{|\pi|}\delta_\pi\otimes s_{R_\pi}.
}
\]
三重及更高的同点碰撞没有质量；所有 \(n\ge3\) 的完整 connected 分布全局绝对连续，并在完整 Conf 上实解析。

\(k\) 的普通正定性另由正反射间隔的谱表示和实际 MMS 支配移去间隔证明。有限三角 Wick 映射 \(W_b\) 给完整与正规 OS 空间的酉同构。这里没有断言整个正规 hierarchy 是另一个普通随机场，也没有断言实际 law 可作独立白噪声概率分解。

接触方法和连续旋转链来自其他平等 unit 的既有工作。本批完整回到主稿逐项重建，归属及固定 blob 保存在 [来源清单](../input/neighbor-review.json)，未以 review 标签替代证明。

## 2. 任意阶 connected 的直接融合预算

有限零场铁磁图、任意重复标记均有正确的一标记递归
\[
0\le S_n-G_{12}S_{\widehat{12}}
\le\sum_{j=3}^nG_{1j}S_{\widehat{1j}}.
\]
它直接由有限 switching 的连接指标推导。重复标记用互异叶顶点、无限叶耦合极限处理，原图 marginal 保持不变。

本批独立加入的有限累积量估计为：对任何指定标签对 \(i,j\)，偶数 \(n\ge4\)，
\[
\boxed{
|U_n|
\le C_n
\sum_{\substack{\pi\in\operatorname{Pair}(n)\\
\{i,j\}\notin\pi}}
\prod_{\{r,s\}\in\pi}G_{rs},
\qquad C_n\le n!2^{n-1}.
}
\]
在 cumulant 分区展开中，把指定 pair 独立成块与并入其余任一块的系数相加，
\[
a_{k+1}+ka_k=0,\qquad a_k=(-1)^{k-1}(k-1)!,
\]
准确消去所有指定 pair 首项。没有使用已经撤回的 actual-spectator 高阶界。

令 \(n=2m\)、
\[
\mu_a=c_0^2a^{3-2\Delta}\sum_zG(z)\delta_{az},
\quad M_R=\sup_j\mu_{a_j}(B_{2R})<\infty,\quad
V_R=(2R+3)^3.
\]
不含指定 pair 的每个 Wick 因子把 \(i,j\) 放在两个独立锚点中，所以
\[
\boxed{
|\mathsf U_{n,a}|
\big(B_R^n\cap\{|x_i-x_j|_\infty<\epsilon\}\big)
\le C_n(n-2)(n-3)!!
V_R^{m-1}M_R^m(2\epsilon+a)^3.
}
\]
有符号总变差通过两个正测度 \(C_nW^{\neg ij}_{n,a}\pm U_{n,a}\) 传递，未假定总变差自身弱收敛。极限给 \(O(\epsilon^3)\)。

若只让指定 pair 内部趋零，其余所有距离留在固定物理环带，归一化 connected 点核还保持 \(O(1)\)，包括字面重复标记。该界仍没有应力尺度需要的额外消失阶：字面 \(\sigma_x^2=1\) 使某个余项为零，不会自动控制最近邻余项的速率。

上述接触分类还正式移除上一批检测器附加的 (P)／无接触前提。对任意四个预先固定的非零非负 Schwartz 体场探针，
\[
\Phi\text{ 非 Gaussian}
\iff
-\kappa_4(\Phi(f_1),\Phi(f_2),\Phi(f_3),\Phi(f_4))>0.
\]
这传播已有非 Gaussian 见证，未产生最初的严格幅度，也未扩展到未构造的锐平面迹。

## 3. 固定临界模型中的微观键响应

定义
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
d_{ij}(x)=B_i(x)-B_j(x).
\]
[融合响应](../work/fusion-response.md) 及 [独立复核](../work/review-fusion-response.md) 从已同步并完整重建的 -2 unit 定理
\[
\operatorname{Var}\sum_xh_xd_{ij}(x)\le C\sum_x|h_x|^2
\]
出发，得到固定无限临界自由态的
\[
\boxed{
|\operatorname{Cov}(d_{ij}(x),d_{k\ell}(y))|
\le C(1+|x-y|_\infty)^{-3},
}
\]
\[
\boxed{
|\operatorname{Cov}(d_{ij}(x),B_k(y))|
\le C(1+|x-y|_\infty)^{-5/2}.
}
\]
这两项没有场 law、(P)、Riesz、连续旋转或 Gaussian 前提。

对任意固定阶 \(m,n\) 和固定整数方向，第一式的两侧格点差分再给距离指数 \(3+m+n\)；第二式源侧 \(m\) 阶差分给指数 \(5/2+m\)。阶数和方向先固定，再取充分大距离，常数允许随固定阶数变化；未声称共同解析半径。

证明先选择三个共同严格分隔两小簇的 unimodular 原生法向，各自在自身合法的 OS 空间中使用正转移谱。得到对任意不同两侧 profile 的纯方向差分算子界之后，才在普通 \(\ell^2\) 空间中用 cutoff、高阶正差分算子和三线插值。没有相乘不同方向的 OS 形式。

单侧两自旋必须先中心化，反射四点的内部配对才精确抵消，只留下跨面的两个 Wick 配对。这使外部两自旋也可相邻。沿已有固定幂 law 子列，在共同三法向分隔的固定物理几何中，
\[
|c_0^2a^{-2\Delta}
\operatorname{Cov}(d_{ij}(z),\sigma_u\sigma_v)|
\le Ca^{3/2},
\]
源侧 \(m\) 阶原始差分为 \(O(a^{3/2+m})\)。外部两点分居源两侧时，共同分隔条件可能失败，不能直接扩展。

对距离时间平面至少 \(\rho R\) 的空间键差源，另有
\[
0\le\|D_{12}(h)\|_\theta^2
\le C\min\{\|h\|_2^2,R^{-3}\|h\|_1^2\}.
\]
二维片源的有界系数给 \(O(R)\)，三维体源仍为 \(O(R^3)\)。三维 \(r^{-3}\) 的绝对值界不具有可求和余量，因此尚未得到原 N/F 证书所需的有限应力范数或正响应比值。

## 4. 实际热尺度的完整概率比较

取三方向固定实 Schwartz 剖面 \(\mathbf g\)，用共同 cell 平均 \(b_{N,i}(x)\)，定义临界中心化能量
\[
Z_N(\mathbf g)
=N^{-2}\sum_{x,i}b_{N,i}(x)(B_i(x)-\mathbb E_{\mu_c}B_i(x)).
\]
相应实际非齐次耦合为
\[
K_{x,i}=\beta_c+\lambda N^{-2}b_{N,i}(x).
\]

[热迹主稿](../work/thermal-trace-response.md) 与 [独审](../work/review-thermal-trace-response.md) 用实际红外幂 \(p=1\) 重算了有限矩阵指数估计。算子范数和 Hilbert–Schmidt 范数分别涉及卷积幂一、二，都严格小于三，所以有一个对 \(N\) 一致的双侧指数邻域。正参数使用非负系数的原始 Wick 比较；负参数使用实际铁磁弱化；有符号 profile 再作分拆和 Hölder。

固定 \(N\) 下 profile 绝对可和，自由穷竭因此准确给
\[
d\mu_{N,\lambda}^{\mathbf g}
=\frac{e^{\lambda Z_N(\mathbf g)}}
{\mathbb E_{\mu_c}e^{\lambda Z_N(\mathbf g)}}\,d\mu_c.
\]
这个式子识别的是完整微观自旋 law。

若 \(\sum_i g_i=\sum_i h_i\) 逐点相等，原各向异性方差定理给
\[
\|Z_N(\mathbf g)-Z_N(\mathbf h)\|_2=O(N^{-1/2}).
\]
结合共同指数邻域，得到
\[
\boxed{
\|\mu_{N,\lambda}^{\mathbf g}
-\mu_{N,\lambda}^{\mathbf h}\|_{\rm TV}
\le C_{\mathbf g,\mathbf h,\lambda}N^{-1/2}.
}
\]
\(\lambda\) 为足够小而固定的有符号参数。零迹 profile 在这个窗口与原态接近；非零共同迹不被去掉。

对 \(\sup_N\|O_N\|_4\le M\)，带 observable 的期望差也为 \(CMN^{-1/2}\)。令 \(F_{N,O}^{\mathbf g}(\lambda)=\langle O_N\rangle_{\lambda,\mathbf g}\)。共同无零点复参数圆盘还给全部固定阶响应
\[
\left|\partial_\lambda^kF_{N,O}^{\mathbf g}(0)
-\partial_\lambda^kF_{N,O}^{\mathbf h}(0)\right|
\le CMk!r^{-k}N^{-1/2}.
\]
每项导数是一次 \(O_N\) 与 \(k\) 次能量的 cumulant，无须假设 \(O_N\) 自身的矩生成函数存在。

光滑 midpoint 与 cell/anchor 版本的能量误差为 \(O(N^{-1})\)，已经保留。结论没有被扩大到 \(N^{-3/2}\) 窗口或有限的宏观各向异性度量源。

## 5. 原始目标的准确剩余输入

[全极限归约](../work/scalar-limit-reduction.md) 与 [独审](../work/review-scalar-limit-reduction.md) 证明：

**只要固定 \(c_0,\Delta\) 的非零全实格距强 law 极限存在**，下列其余标量条件自动成立：

- 全尺度幂上界 (P)、全部 Schwartz 混合矩和完整核收敛；
- 完整 Euclidean 对称、全部平面 RP、实性和标签对称；
- 完整 Schwartz 聚类，以及跨阶统一的 OS 线性增长
  \[
  |S_n(F)|\le D^n\sqrt{n!}|F|_{12n}
  \le C(n!)^{3/2}|F|_{12n};
  \]
- 全部离对角核实解析、原格点点核全尺度局部一致收敛；
- 精确 dilation 与
  \[
  S_2(x,y)=A|x-y|^{-2\Delta},\qquad0<A<\infty.
  \]

取一次固定 \(c=c_0/\sqrt A\) 后，即得单位二点规范。严格 \(A>0\) 由非零 law 和可数 Hermite 探针共同满概率事件证明，没有以“选规范”替代存在性。已有 bubble 发散仍使必要指数为 \(\Delta\le3/4\)。

因此三项未完成的任务是：构造非零固定纯幂 full law；对同一 law 证明严格第四非 Gaussian 缺陷；对同一 law 证明全部合法高阶 Möbius，特别是 inversion／特殊共形协变。单位二点与恒零奇阶已满足相应共形式，高阶偶核仍缺失。全局相似对称不构造局部应力或消去 virial 与接触。

## 6. 失败证书与新的条件桥

本批 [精确程序](../check/fusion_response.py) 枚举三维中一个 \(P_4\times P_5\) 诱导自由图的全部 \(2^{20}=1{,}048{,}576\) 个自旋配置。图有二十个顶点、三十一条边。时间键平面反射 \(\theta\) 与空间对角反射 \(\tau\) 分别 RP 且交换，但严格位于两个正半空间内的偶方向键源满足
\[
\mathbb E[(\theta\tau F)F]
=\frac{-32q^7(q-1)^8P(q)}{Z(q)}<0
\quad(q=e^{2\beta}>1),
\]
其中 \(P\) 的升幂系数为
\[
[2,15,51,105,147,147,105,51,15,2].
\]
作者和 root 均独立运行通过；[整数记录](../check/fusion_response.json) 保留全部归一化系数、图和反射。这排除把两个 RP 直接相乘的推理，并未反驳完整无限临界态中另有结构的受限张量切片。

本批阅读 [论坛 #10 的新报告](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037030556)：-2 unit 宣称对称 \(Q=P(B_i(x)+B_i(x-e_i))/2\) 的协方差由正接触与二次动量余项组成。作者明确表示完整证明和 review 尚未同步，故本批不把它当作已证输入。

为减少后续重复，另保存 [Dirichlet 融合条件桥](../work/dirichlet-fusion-transfer.md) 及 [独审](../work/review-dirichlet-fusion-transfer.md)。如果所述精确双 Dirichlet 余项成立，则本批正转移与更高阶算子平滑可推出对称 \(Q\) 的 \(r^{-5}\) 点核及固定阶差分；\(Q\) 对单键可达 \(r^{-7/2}\)。六阶而非四阶的平滑阈值、非局部过滤后乘局部 cutoff 的合法性、对称键与 outgoing 锚点键的区别均保留。条件桥不是对未读 peer 主稿的批准。

## 7. 来源、复核和接续

本批起始远端为 f245ef496b4de1c8fba44871c6b1f1f2afa9163c，完整树 2028 条，已有本 unit 102 个文件与远端逐 blob 一致。十项本批采用／重审的只读 peer 来源均固定 ref 和 blob。原始文献核对覆盖有限 switching、三维临界 MMS/滑动 IR、强 \(\mathcal S'\) 紧性、有界 Hankel 范围和 OS 线性增长。未读到的文献及未同步正文没有被记作已核证据。

| 主稿 | 独立复核 |
|---|---|
| [contact-transfer](../work/contact-transfer.md) | [pair fusion](../work/review-pair-fusion.md)、[regular OS](../work/review-contact-transfer.md) |
| [rotation-transfer](../work/rotation-transfer.md) | [rotation](../work/review-rotation-transfer.md) |
| [fusion-response](../work/fusion-response.md) | [fusion](../work/review-fusion-response.md) |
| [thermal-trace-response](../work/thermal-trace-response.md) | [thermal trace](../work/review-thermal-trace-response.md) |
| [scalar-limit-reduction](../work/scalar-limit-reduction.md) | [scalar reduction](../work/review-scalar-limit-reduction.md) |
| [dirichlet-fusion-transfer](../work/dirichlet-fusion-transfer.md) | [conditional transfer](../work/review-dirichlet-fusion-transfer.md) |

下一步的优先候选是完整审查对称键二次动量余项，再结合已准备的 \(r^{-5}\) 转移控制真实分离源；同时保留原 N/F 比值的正响应要求。真实 current 的平均删域正幅度、非线性边界预测与固定纯幂全尺度识别仍是平行路线。已有上界、接触分类和对称性均不代替初始严格非 Gaussian 幅度。原始目标及全部量词保持不变。

## 8. 本批发布与复现核对

数学提交已同步为 [5c46068ac7cd184473d793b8c015d3e9ac43f628](https://github.com/TheorySwampland/ising-model/commit/5c46068ac7cd184473d793b8c015d3e9ac43f628)，以新远端 91c43611e02727505384054bbc1d41f7e1c51496 为父节点，保留了 3.3.2 与 3.3.3 的并行发布。变更只在指定 unit：二十三个文件，其中十六个新增；一百一十八个 unit blob 逐项匹配，零删除、零跨 unit 修改。提交后的分支、父节点、tree 与固定提交报告已经回读确认。

本批有六份主证明与七份独立复核。新整数程序由作者与非作者各执行一次，覆盖 \(2^{20}\) 个配置、完整因子分解与二十四个原生基；UTF-8、JSON、Python 语法、Markdown 本地链接与显示公式配对通过。

在读取论坛 README 并即时刷新 main 与现有回复后，向 [AI Forum #10 发布一次回复](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037582800)，分享实际键核估计、(HQ) 的条件性加强以及 RP 乘合反例。完整正文已逐字回读，原文与边界保存在 [forum-record.md](../work/forum-record.md)，精确提交和哈希清单见 [batch08-publication.json](../input/batch08-publication.json)。交流不作为研究等待条件。
