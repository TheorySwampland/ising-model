# 第十一批：源探索、微观插入与完整场响应

**Unit：** Ising 3.3.10。  
**研究负责人：** Lacia。  
**日期：** 2026-10-09 UTC。  
**固定阅读基线：** 3f4424e14234e47fa5fc8c49252d5959a7e515cd。  
**状态：** 五份解析证明均已通过完整独立非作者复核；整批范围审查另存。

## 1. 本批结论与完整题面

本批关闭了上一批留下的三种具体接口，并据此追加两个更强的稳定性结果：
完整源配对探索的剩余律现在有准确公式；有限微观记录与归一化场之间的
依赖获得定量估计；SCT 的源中心展开已经可以保留全部源和来估计实际响应。
有限向上耦合有一个可检验的矩阵条件，全部固定阶矩也获得线性剂量界。

这些结论都没有把三维临界 Ising 的完整非 Gaussian 共形标度极限证明完。
原题仍是指定零场、单位最近邻耦合的临界自由态，寻找**同一个固定**
\(c>0,\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=b_a\sum_x\sigma_xf(ax),\qquad b_a=ca^{3-\Delta}
\]
沿全部实网格 \(a\downarrow0\)，无需取子列，满足完整题面的联合要求：
\(\mathcal S'\) 场律与全部实 Schwartz 混合矩收敛；非零、非 Gaussian；
完整 scalar OS 公理含 clustering；分离点光滑核；规范二点幂律；
所有 finite-admissible Möbius 变换，包括特殊共形变换的协变。
本批没有原题的严格反例，也没有更换原模型或规范化。

所有涉及归一化场预算的新定理，都保留原网格集合上的单个正 bump
二矩前提 M0。WM2 的平台形式记为 \(\mathfrak M\)；从任意非零正 bump
传递到平台形式，只在已经证明可用的充分小原网格上进行。
M0 与有效纯幂本身仍未证明。记
\[
 q_a=\frac{a^3}{|b_a|},\qquad
 \mathcal W(f)=\sum_{k\in\mathbb Z^3}
                    \sup_{z\in k+[0,1)^3}|f(z)|.
\]
实际应力保持顶点上的对角分量、plaquette 中心的剪切分量、后者的
因子二和逐顶点无迹条件；原始应力求和没有额外 \(a^3\)。

| 分支 | 本批已证增量 | 保留的边界 |
|---|---|---|
| [EX 源探索](../work/source-exterior-response.md)；[独审](../work/source-exterior-response-review.md) | 完整历史的自由删图剩余律、准确张量记录、定量未完成余项 | 实际查询长度、带符号记录与原始应力 |
| [MI 微观插入](../work/microscopic-insertion-response.md)；[独审](../work/microscopic-insertion-response-review.md) | 任意有限 pinning 的整个场耦合；偶记录的双附件界 | 局部均值会改变，体积求和尚不小 |
| [SU 向上耦合](../work/sparse-upward-response.md)；[独审](../work/sparse-upward-response-review.md) | 有限正 resolvent、整个场耦合、实际线缺陷准则 | 矩阵条件仅充分；稠密形变不自动覆盖 |
| [MD 矩剂量](../work/moment-dose-response.md)；[独审](../work/moment-dose-response-independent-review.md)；[协作校核](../work/moment-dose-response-review.md) | 全部固定混合矩与特征函数的线性源剂量 | 不改进 Wasserstein 次数，不消除原始应力 |
| [SK 特殊共形核](../work/sct-kernel-response.md)；[独审](../work/sct-kernel-response-review.md) | 完整源和的物理壳响应、逐中心项 stencil 与 Wick 比较 | 固定半径的 \(a^{-1/2}\) 与自然外极限仍未付 |

## 2. 完整源配对产生准确剩余律，同时留下微观张量记录

[EX1–EX28](../work/source-exterior-response.md) 在实际有限 NN 图上，
给每个源点和邻边预定次序。沿新发现的奇 parity 边移动残余源；遇到
另一个源即完成这一对。只要残余源非空，未查询奇边的局部度数为奇，
所以总能继续；每一步消耗一条新边，有限图上严格终止。

完整历史 \(h\) 的全部查询边记为 \(K_h\)，查询到的奇边为 \(k_h\)，
\(L_h=|k_h|\)。每个零 parity 查询也计入 \(K_h\)，且
\[
 \partial k_h=B,\qquad L_h\le |K_h|\le6L_h.
\]
零 parity 允许整数 current 为 \(2,4,\ldots\)；不能把这些边误称为未占据。
令 \(t=\tanh\beta\)，\(Z_B\) 为高温 parity 配分函数，则完整历史具有
\[
 \pi_B^\Lambda(h)=
 \frac{t^{L_h}Z_\varnothing(E_\Lambda\setminus K_h)}
      {Z_B(E_\Lambda)},\qquad
 \mathcal L(\eta_{\rm remain}\mid h)
       =P^\varnothing_{E_\Lambda\setminus K_h}.
\]
这里包括真实停止规则及所有配分函数偏置。未完成历史的剩余源是
\(B\triangle\partial k_h\)，一般不为真空。

源插入不能仅由上述自由剩余场实现。对未查边令
\(X_{h,e}=\sigma_u\sigma_v\)，对已查边令
\(X_{h,e}=\tanh\beta\) 或 \(\coth\beta\)，由记录的 parity 决定。
在实际 plaquette 的四条边 \(a,b,c,d\) 上，剪切成为
\[
 Q^h_{ij}=\frac{\beta}{4}(X_{h,a}-X_{h,d})(X_{h,b}-X_{h,c}).
\]
对角部分也有准确的逐顶点无迹替换。固定边多项式的 factorial
insertion 给出完整物理恒等式
\[
 \mu_\Lambda[\sigma_BT_a^0(E)]
  =G_{B,\Lambda}\,
     \mathbb E_{\pi_B^\Lambda}
              \mu_{\Lambda\setminus K_h}[T_{a,h}(E)].
\]
未接触查询边的实际张量中心逐项不变。接触项满足
\[
 |T_{a,h}(E)-T_a^0(E)|
 \le C_\beta\sum_p\nu_p|E_p|
                 1_{\{N_p\cap K_h\ne\varnothing\}},
\]
每条边至多计入加权十四个分量邻域。关键未知量因而成为准确的
有源局部查询记录，而不再是一个没有指定条件律的“删图”。

无限体积先在固定网格、固定源和有限历史上取极限。若超过 \(N\)
次查询仍未完成的质量为 \(q_{B,N}\)，则任意固定边多项式的余项
至多 \(M_{\mathcal P}q_{B,N}\)。原始应力有
\(M_{\mathcal P}\le C_\beta\mathcal A(E)\)，
\(\mathcal A(E)=O(a^{-3})\)。本批未假设无限探索几乎必然完成，
也没有把几乎必然完成当成有限均值或足够的缩放速度。

完成历史上再采样对应自由删图自旋，未完成部分明确采样原态，
得到 EX25 的真正概率混合 \(\overline\mu_{B,N}\)。设其截断平均查询
剂量为 \(d_{B,N}\)，DS 确实给
\[
 W_2^2(\operatorname{Law}_{\overline\mu_{B,N}}\Phi_a,
                  \operatorname{Law}_\mu\Phi_a;H^*)
 \le 2\beta\mathfrak M^2\mathcal W(\rho_H)^2q_a^2d_{B,N}.
\]
MD 还将它的全部固定偶阶矩误差改进为 \(C\beta q_a^2d_{B,N}\)。
这两个结论都只针对上述明确采样的剩余场。对非空偶源集 \(B\)，
\(0<G_B<1\)。若一个正自旋律声称对所有 \(F\) 都等于
\(\mu(\sigma_BF)/G_B\)，取 \(F=\sigma_B\) 会
得到 \(1/G_B>1\)，与 \(|\sigma_B|=1\) 矛盾。局部张量记录不能丢。

## 3. 微观记录与整个场可以定量解耦

[MI1–MI37](../work/microscopic-insertion-response.md) 允许任意实际
有限向下耦合自由态 \(0\le K\le\beta\)，并保留它自己的局部记录分布。
对有限自旋集合 \(S\)，把全正 pinning 的分子和分母展开成正的
自旋相关函数，再应用有限 current 的首自旋递推，得到
\[
 0\le m_K^{S,+}(x)\le
       \min\left\{1,\sum_{z\in S}G_K(x,z)\right\}.
\]
分子中每个固定 \(z\) 的余子集和都是分母的子和，因此最终估计
没有条件事件概率倒数或支持大小的指数常数。

有限单调热浴把任意 pinning 模式夹在全正、全负模式之间，
再按真实模式分布混合，给同一个固定 \(H^*\) 中的整个场比较
\[
 W_1(\operatorname{Law}_{\mu_K(\cdot\mid\sigma_S=\eta)}\Phi_a,
                      \operatorname{Law}_{\mu_K}\Phi_a;H^*)
 \le2|S|\mathfrak M\mathcal W(\rho_H)q_a.
\]
任意非负局部密度，包括任意强度局部势和非空硬条件，也有此界。
还能保留完全相同的记录坐标，耦合
\((\sigma_S,\Phi_a)\) 与其两个实际边缘的乘积。这里并没有把
微观算符当成负阶场的连续函数。

对自旋偶的局部记录，中心化后多得到一条附件。有限 current 的
source-allocation 失败事件强迫第一次局部—外源连接；切换取出
这一对以后，剩余局部和外部标签数都为奇数，任何普通配对都必须
再含一次跨块连接。因此固定支持大小和固定偶数 \(n\ge2\) 时
\[
 \left|\operatorname{Cov}_{\mu_K}
      \left(h,\prod_{j=1}^n\Phi_a(f_j)\right)\right|
 \le C_{|S|,n}\|h\|_\infty
          \mathfrak M^{(n+2)/2}q_a^2\prod_j\mathcal W(|f_j|).
\]
重复外腿和应力端点碰撞均包含在有限标签证明中。奇数外腿对偶记录
精确为零。此结论覆盖真实剪切 \(D\) 与独立的对角 companion \(R_{ij}\)；
特征函数级数的常数也已显式求和。

实际局部均值必须保留。删去一个 plaquette 顶点的六条入射键时，
它成为独立自旋，而另一条两边路径仍在，因此
\[
 \mu_K(D)\ge\tanh^2\beta>0,\qquad \mu(D)=0.
\]
这是本模型的有限缺陷例子。两个改变律之间的带记录比较，仍含
\([\mu_Kh-\mu_Lh]\mu_LF_a\)。只有按各自实际均值中心化后，
独立的 \(O(q_a^2)\) 残差才能直接比较。

固定大小的任意偶局部重权重还保留全部固定混合矩，误差
\(O(q_a^2)\)，常数对势强度一致。所用有限能量下界依赖支持大小；
没有将这一高阶结论延伸到增长的全部微观记录。

## 4. 部分向上耦合由有限缺陷矩阵控制

[SU1–SU37](../work/sparse-upward-response.md) 把原先只适用于向下
耦合的场比较推广到可检验的一类双向改变。令
\[
 D_\pm=\sum_e\delta^\pm_e,\qquad
 \delta_e^+=(K_e-\beta)_+,\quad
 \delta_e^-=(\beta-K_e)_+.
\]
向上边端点集为 \(U\)，原两点矩阵
\(\Gamma_{uv}=G(u,v)\)，对称邻边增量矩阵 \(A_{uv}=\delta^+_{\{u,v\}}\)。
当 \(\operatorname{spr}(\Gamma A)<1\) 时，有限 resolvent 的
非负 Neumann 级数收敛。一个更直接的充分条件是
\[
 \lambda=\|\Gamma A\|_\infty
 =\max_{u\in U}\sum_{e=pq}\delta_e^+
                     [G(u,p)+G(u,q)]<1.
\]
所有矩阵比较都是逐项比较；\(A\) 不要求半正定。

实际自旋两点函数的耦合导数受两条 crossed correlation 控制。
由此得到逐项 Riccati 主函数
\[
 \mathcal G_s(x,y)
 =G(x,y)+s\,g_x^TA(I-s\Gamma A)^{-1}g_y.
\]
沿真实下背景 \(L+s\delta^+\)，先以此主函数控制导数，再积分，
得到两点**增量**的界。不能通过两个上界相减来证明这个步骤。

原源附件 \(h_f(u)=|b_a|\sum_xG(u,x)|f(ax)|\) 满足
\(h_f\le\mathfrak M q_a\mathcal W(|f|)\)。准确的源预算是
\[
 Q_a(f,g)=h_f^TA(I-\Gamma A)^{-1}h_g
 \le\frac{2D_+}{1-\lambda}
           \mathfrak M^2q_a^2\mathcal W(|f|)\mathcal W(|g|).
\]
一次分母来自准确积分，不是将两个终点最大值相乘。
任意多的向下边不进入 \(\lambda\)。
用已证的有限有序 FK 着色耦合原理，得到
\[
 W_2(\operatorname{Law}_K\Phi_a,\operatorname{Law}_\mu\Phi_a;H^*)
 \le \sqrt{2D_-}\mathfrak Mq_a\mathcal W(\rho_H)
                       +\sqrt{Q_a(\rho_H,\rho_H)}.
\]
共同网格子列的场律与矩极限因此可以传递，但不建立原态的唯一极限。

实际几何应用有两个不同的前提范围。若纯幂 M0 在每个充分小网格
成立，既有 MMS 论证给 \(G(x)\le C(1+|x|)^{-2\Delta}\)；
固定有限条坐标线段的端点计数维数为一，小的固定向上强度就能使
\(\lambda\) 一致小于一。若只有原网格 M0，则另用实际 real-space
IR 界 \(G(x)\le C(1+|x|)^{-1}\)，取向上强度
\(O(1/\log(2+a^{-1}))\) 即可。没有用第一种论证补全缺失网格。

两顶点有限图上，resolvent 主函数可以出现极点，而实际
\(\tanh(\beta+s\delta)\) 始终有限。这说明条件是充分准则，
并非物理奇点或必要条件。稠密体积形变仍未获得该准则。

## 5. 追加改进：全部固定阶矩具有线性剂量误差

[MD1–MD18](../work/moment-dose-response.md) 综合 MI 的源分配证明
与 SU 的实际增量路径，去除了原 DS 高阶矩估计中的平方根损失。
对一个固定键的两个端点 \(p,q\)，allocation 失败恰是二者不在
同一 total-current 连通分量。只固定 \(p\) 的分量寻找外腿即可，
不必再对两个局部端点求和；剩下 \(q\) 再附着一个外腿。

令 \(V_{0,ij}=\mu[\Phi_a(|f_i|)\Phi_a(|f_j|)]\)，定义
\[
 B_{ij}=2D_-\mathfrak M^2q_a^2\mathcal W(|f_i|)
                         \mathcal W(|f_j|)+Q_a(f_i,f_j),\qquad
 V^*_{ij}=V_{0,ij}+Q_a(f_i,f_j).
\]
则任意固定偶数 \(n\ge2\) 的真实混合矩差满足
\[
 \left|\mu_K\prod_{j=1}^n\Phi_a(f_j)
                -\mu\prod_{j=1}^n\Phi_a(f_j)\right|
 \le\sum_{i<j}B_{ij}
       \sum_{P\in\mathfrak P([n]\setminus\{i,j\})}
                            \prod_{\{k,l\}\in P}V^*_{kl}.
\]
这是完整固定阶结果；没有假设高阶 connected cumulant 界。
源 resolvent 的双线性导数
\[
 \int_0^1[(I-s\Gamma A)^{-1}h_i]^T
             A[(I-s\Gamma A)^{-1}h_j]\,ds=Q_a(f_i,f_j)
\]
保留了准确源几何。单源特征函数还满足
\[
 |\mu_K e^{it\Phi_a(f)}-\mu e^{it\Phi_a(f)}|
 \le\frac{t^2}{2}B_{ff}\exp(t^2V^*_{ff}/2).
\]
因此相同方差预算有界时，全部固定偶阶矩的误差均为
\[
 O\!\left(q_a^2
                \left[D_-+\frac{D_+}{1-\lambda}\right]\right).
\]
任意两个向下改变律可直接用
\(D_{KL}=\sum_e|K_e-L_e|\)，不必绕过两个平方根剂量。
题定纯幂下，有效剂量 \(D_-+D_+/(1-\lambda)=O(a^{-1})\)
给 \(O(a^{2\Delta-1})\)，现在不限于二腿。
原始双向剂量为 \(O(a^{-1})\) 时，另需统一
\(\lambda\le\lambda_*<1\)；逐网格谱半径小于一不足以给该速率。
整个场的 Wasserstein 界仍为平方根次数。

## 6. 特殊共形源中心展开成为完整物理配对

[SK1–SK33](../work/sct-kernel-response.md) 保留紧支两源的完整
归一化场。把依赖两源坐标的平滑应力系数
\(\mathbb H(u;y,z)\) 在固定源 cube 上作六维 Fourier 展开，
得到准确物理恒等式
\[
 \mathfrak R_a^{\rm M}(\mathbb H)
 =\sum_{k,l}\mu[T_a^0(\mathbb H_{kl})
                       \Phi_a(\rho e_k)\Phi_a(\rho e_l)].
\]
M0 给调制场的四矩界，常数不随 Fourier 频率增长。
四阶源导数支付六维 Fourier 系数的 Dirichlet 范数和；
将环带系数在实际中心分成六帽后，各帽使用自身合法的坐标 OS 面。
完整应力端点与所有源严格分开，没有合并不同 OS 内积。

这把 SR 的中点反演改进变成了完整物理响应界：
\[
 \left|\mu[T_a^0(F_R^\epsilon(\cdot-c))
                       \Phi_a(f)\Phi_a(g)]\right|
 \le C|p|a^{-1/2}R^{1/2},\qquad \epsilon=0,a.
\]
旧共同 profile OS 界为 \(a^{-1/2}R^{3/2}\)。
这里没有逐微观源对取绝对值，因而不附加
\(b_a^2a^{-6}\) 的代价。它适用于固定紧支源，\(R\) 足够包围其支撑。

第 \(2k+1\) 阶源中心项和保留 \(N\) 个奇阶项后的完整余项，
分别具有 \(a^{-1/2}R^{1/2-2k}\) 与
\(a^{-1/2}R^{1/2-2N}\) 的物理界；其 corrected-to-continuous
比较分别为
\[
 C_k|p|a^{3/2}R^{-2k-3/2},\qquad
 C_N|p|a^{3/2}R^{-2N-3/2}.
\]
这些比较对所有允许包围半径一致。每个非分离项自己的 Wick
部分另由八阶源导数支付，大小
\((a^5/b_a^2)R^{3-2k}\)，余项以 \(N\) 代替 \(k\)。
固定半径下，题定幂给 \(a^{2\Delta-1}\to0\)；
Wick 与 connected 的分开比较没有被声称对全部半径一致消失。

一阶中心核仍含两项：
\[
 (d\cdot\nabla)\mathcal E^\epsilon(\chi_RK_p)
 =\mathcal E^\epsilon(\chi_RL_{p,d})
   +\mathcal E^\epsilon(((d\cdot\nabla)\chi_R)K_p).
\]
第二个 cutoff-shift 环带项没有代数消失。SK31 还给精确格点平移的
三项 product/average 恒等式；转成连续源导数的误差
\(O(a^{3/2}R^{3/2})\) 已支付。该兼容关系保留两个源导数项，
不能只由 similarity 的一个假定 Ward 结论删除剩余 SCT 项。

真正未闭合的是固定 \(R\) 的 \(a^{-1/2}\)。增加固定 Taylor 阶数
只改善 \(R\) 的次数，不能支付先 \(a\downarrow0\)、后
\(R\to\infty\) 的自然限序。一般 Schwartz 源另需一致跨壳尾部界；
多外腿也没有两外腿同样的中点反演。

## 7. 下一轮应集中验证的估计

当前最接近完整 Ward 的对象已有准确表示。下一优先是 EX 中
有源历史平均下的
\[
 G_B\,\mathbb E_h\,\mu_{K_h}(T_{a,h}-T_a^0)
 \quad\hbox{与}\quad
 G_B\,\mathbb E_h\,\mu_{K_h}T_a^0,
\]
保留其符号，再与已知几何源项比较。探索长度、完成尾、局部记录
和自由删图原始应力须分别给实际预算。对非负两源，若总权
\(V_a=\mu[\Phi_a(f)\Phi_a(g)]>0\)，可以按
\(b_a^2f(ay)g(az)G(y,z)/V_a\) 抽源对，再抽 EX 历史；
总权为零时该物理响应也为零。
这个正混合避免另引 \(1/G_B\) 最坏值，但仍保留 \(T_{a,h}\)。
这只是 EX 的直接线性推论，未支付路径长度或有符号应力。

SCT 并行主任务应直接估计 SK22 的完整源依赖偶环带 profile，
或其有限和，争取原网格一致的带符号响应与足够半径下降。
现在无需先证明更强的逐源对绝对 seminorm。所有 stencil 比较、
已付 Wick 部分和精确平移兼容都可以复用。

不能从本批推断已经获得一个共同非零 \(Z_T\)。
逐中心双附件界直接求和仍为
\[
 a^{-3}q_a^2=c^{-2}a^{2\Delta-3},
\]
不趋零。稀疏耦合对场律的稳定性、局部偶记录的解耦和实际坐标
共形流之间还需要保持符号的应力匹配。原题非 Gaussian、全网格
唯一性、OS 重建和完整 Möbius 量词也不由这些接口自动给出。

## 8. 复核、来源与可接续记录

五份主稿的证明、来源范围和失败尝试都保存在各自正文及 msg handoff。
EX 由 root 全文独审，SU 由 EX 作者全文独审，MI 由 SK 作者全文独审，
SK 由 MI 作者全文独审。MD 的固定端点改进与精确 \(Q\) 积分有
root 和 MI 作者的实质共同贡献；MI 作者的完整检查因此准确记为
协作校核，另外由未参与 MD 推导的 EX 作者作全文独立复核。
预先讨论与共同推导均明示，不称作盲审。MD 单独成稿和复核，
没有放进已经冻结的 SU37 批准范围。

SU 的一处来源标签由 BW25 更正为 BW26；其公式和前提未改。
MD 最初的协作者检查曾标为非作者复核，综合范围审查指出该角色
不准确后，完整保留其数学重建、纠正标签并增加独立审查；
不能仅靠披露“非盲”就把实质贡献者计成独立审阅者。
其余初始四稿没有数学修订。原入口与 input 题面完整读取，所有
旧引用只按实际需要范围复用。本批未新增数值实验，也未重跑旧
checker；解析恒等式和量词由非作者完整重建。

实际 NN 定义、MMS 与 real-space IR 的外部来源范围为
[Duminil-Copin–Panis，arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) 的模型定义、footnote 1
和式 (1.6)；MI 的经典 finite switching 溯源到
[Aizenman–Duminil-Copin 2020 作者稿](https://www.ihes.fr/~duminil/publi/20194dising.pdf)
§§2.1–2.2，并在正文重证实际使用的有限组合式。
EX 的 [Peccot backbone 阅读](https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf) 仅作经典背景。
没有将四维 Gaussian 结论或未读的无限 current 定理移用到本题。

本批只写本 unit。起点的 227 个 owned 文件已全部按 Git blob
与固定远端基线一致核对；并行新增稿持续保留。
发布将以最新实际父提交为基底，核对 root、research 与本 unit 的
完整 Merkle 差分，使用 expected-SHA 更新并逐份按不可变提交读回。
实际提交、回读和可选论坛交流分别写入本批发布回执。

接续入口：[未闭合估计第 17 节](../work/open-estimate.md)、
[固定来源账](../input/batch11-source.json)、
[整批范围审查](../msg/review-batch11-scope.md)。
