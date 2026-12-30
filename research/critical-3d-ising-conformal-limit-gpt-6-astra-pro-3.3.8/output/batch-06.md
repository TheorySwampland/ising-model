# Ising 3.3.8：第六批研究报告

日期：2026-10-09 UTC。研究范围为本 unit 的完整题面。
本批来源固定于远端提交
[ba331f4](https://github.com/TheorySwampland/ising-model/commit/ba331f4cfc94aa2237281fbc65d2e5bcce6d911d)。
论文主体、来源与失败机制均保存在本 unit；其他 unit 只读。

## 1. 当前结论与完整目标

**完整联合命题仍未证明，也未被严格否定。** 本批推进了五组原模型
跨尺度或跨距离估计，并构造了一个反射正的二值自旋比较法则，
明确排除一条仅靠正性固定振幅的路线。最直接的新结构是：
高斯磁源的中心平均压力除以椭球体积，具有精确的矩阵形状单调性；
其分数阶 Lee--Yang 零点矩密度沿全部实尺度存在可识别的
扩展实数极限。这个极限允许为无穷，不能误写成目标随机场的全序列极限。

本 unit 的目标没有改变：
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
           \sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad \tfrac12<\Delta_\sigma<1,\quad c>0 .
\]
这里的原状态是三维最近邻、单位耦合、零磁场临界自由态。
指数与常数只可固定选择一次；要求全部实 \(a\downarrow0\)，强
\(\mathcal S'\) 上的法则收敛及每一固定组实 Schwartz 函数的全部混合矩，
非高斯性，包含聚类和 Euclidean 协变的完整 OS 条件，
分离点处光滑的关联核、标准二点核，以及所有有限像点的完整
Möbius 协变，包括特殊共形变换。
完整约束见 [题面](../input/problem.md) 与 [ENTRY](../ENTRY.md)。

已经固定的径向非增紧支撑参考 \(\psi\) 及
\[
 \Gamma_L^2=E_0M_L(\psi)^2,\qquad
 X_{L,c}=\Gamma_L^{-1}\sum_xe^{-|x-c|^2/L^2}\sigma_x
\]
继续使用。辅助磁源、中心平均与零点统计都没有替换这一参考归一化。

| 原题要求 | 本批实际推进 | 仍缺的原模型输入 |
| --- | --- | --- |
| 固定纯幂振幅 | 压力给出逐点 \(\Gamma_L\)--方程状态接口；传递谱给出任意阶距离增益 | 匹配的上下渐近及固定振幅；无条件的小磁场定量输入 |
| 跨尺度一致性 | 精确椭球序、正压力生产、有限磁强与四阶响应的可相加预算 | 临界磁窗中的响应控制，原尺度轨道的收敛或收缩 |
| 全序列唯一性 | 零点矩密度沿全实尺度及任意全长大椭球有扩展实数极限 | 归一化场法则和全部矩的全序列选择 |
| 非高斯性 | 原网格有严格非线性预测；有限磁场弹性有严格六阶贡献 | 宏观四阶缺陷正底；微观正贡献不能直接补足 |
| 完整 OS 与 Möbius | 未改变要求，没有新增完整极限证明 | 连续 Euclidean 对称、聚类、分离核正则性与完整共形协变 |

## 2. 压力的精确椭球序与分数阶零点密度

完整证明：[pressure-mellin-flow-batch-06.md](../work/pressure-mellin-flow-batch-06.md)，
记作 **PL**。共同贡献：
[pressure-mellin-contribution-batch-06.md](../msg/pressure-mellin-contribution-batch-06.md)。

### 2.1 用真实协方差获得精确形状顺序

对正定矩阵 \(Q\)，定义裸磁源和原状态压力
\[
 Y_{Q,c}=\sum_xe^{-(x-c)^TQ^{-1}(x-c)}\sigma_x,\qquad
 p_{Q,c}(u)=\log E_0e^{uY_{Q,c}},
\]
\[
 \bar p_Q(u)=\int_{[0,1]^3}p_{Q,c}(u)\,dc,\qquad
 F_Q(u)=\frac{\bar p_Q(u)}{\sqrt{\det Q}} .
\]
中心平均是对数压力的平均，不能解释成随机中心混合法则的对数矩母函数。
磁化强度 \(u\) 是裸源系数，归一化磁强为 \(\theta=u\Gamma_L\)。

令形状切向为 \(\dot Q=2Q^{1/2}AQ^{1/2}\)，并在导数中固定
物理晶格中心 \(c\)。PL7--PL12 直接计算得到
\[
 (D_A-\operatorname{tr}A)\bar p_Q(u)
       =\int_0^u\bar W_{A,Q}(s)\frac{ds}{s},
\]
其中
\[
 W_{A,Q,c}(u)=\sum_{x,y}h_xh_y
       \operatorname{Cov}_{\mu_h}(\sigma_x,\sigma_y)
       [Q^{-1/2}(x-y)]^TA[Q^{-1/2}(x-y)] .
\]
当 \(A\succeq0\) 时，真实磁源法则下的 FKG 正性使右侧非负。
原整数平移使中心项具有周期，积分后中心 Hessian 精确为零。
由此得到
\[
 \boxed{Q_0\preceq Q_1\quad\Longrightarrow\quad
                 F_{Q_0}(u)\le F_{Q_1}(u).}
\]
矩阵可以不交换。没有使用协方差亏损的矩阵正性，也不需要
批次 05 的非线性中心指数误差来替代这个精确平均。

### 2.2 全部正磁强的 Mellin 积分支付零点尾部

固定 \(Q,c\) 时，\(Y_{Q,c}\) 有确定的有限绝对上界。
原有限图 Lee--Yang 定理经两次紧集一致/Hurwitz 极限传递，
结合指数型增长界，得到
\[
 E_0e^{zY_{Q,c}}=\prod_j(1+\lambda_j(Q,c)z^2),\qquad
 \lambda_j>0,\qquad 2\sum_j\lambda_j=\operatorname{Var}_0Y_{Q,c}.
\]
固定源没有二次 Gaussian 指数因子；这不排除某个未来标度极限中出现该因子。
经典因子分解归属 Newman 1975，完整参数与原态传递在共同贡献中核对。

对每个 \(1<p<2\)，令
\[
 C_p=\frac{\pi}{p\sin(\pi p/2)},\qquad
 \mathcal M_p(Q)=
 \frac1{\sqrt{\det Q}}\int_{[0,1]^3}\sum_j\lambda_j(Q,c)^{p/2}\,dc.
\]
PL15--PL18 证明
\[
 \mathcal M_p(Q)=\frac1{C_p}\int_0^\infty F_Q(u)u^{-p-1}\,du<\infty
 \quad\text{（每一固定 }Q\text{）},
\]
并对每条处处可微的 Loewner 递增路径 \(Q_t\) 给出精确的正协方差生产预算
\[
 \mathcal M_p(Q_1)-\mathcal M_p(Q_0)
 =\frac1{pC_p}\int_0^1\frac{dt}{\sqrt{\det Q_t}}
             \int_0^\infty\bar W_{A_t,Q_t}(s)s^{-p-1}\,ds .
\]
端点分别由小磁强的二次界和大磁强的线性界支付。
\(p/2<1\) 时仅有 \(\sum\lambda_j<\infty\) 不足以推出分数阶可和，
因此这个完整 Mellin 步骤是必要的。

### 2.3 用原有限程结构识别全序列极限

令 \(\phi(h)\) 是原耦合下均匀外场的每点热力学压力差，磁场约定为
Gibbs 指数中的 \(h\sigma_x\)。PL20--PL25 从删边能量界、
DLR 边界比较、介观分块与源的 \(\ell^1\) Lipschitz 界重建
\[
 F_{L^2Q_*}(u)\longrightarrow
 P_\infty(u):=\int_{\mathbb R^3}\phi(u e^{-|y|^2})\,dy
\]
对每个固定 \(u>0,Q_*>0\) 成立。
证明不用临界关联长度、混合率或小磁场指数。

形状单调性进一步给出
\[
 F_{r^2I}(u)\le F_Q(u)\le P_\infty(u)
 \quad\text{若 }\lambda_{\min}(Q)\ge r^2 .
\]
因此无需限制长短轴比例。随后用单调收敛与 Tonelli 得到
\[
 \boxed{
 \lim_{\lambda_{\min}(Q)\to\infty}\mathcal M_p(Q)
 =\frac{p\sin(\pi p/2)}{\pi}
       \left(\frac{\pi}{p}\right)^{3/2}
       \int_0^\infty\phi(h)h^{-p-1}\,dh
 \in(0,\infty].
 }
\]
这是一个可明确识别的全序列标量极限。它有限，当且仅当
\(\int_0^1\phi(h)h^{-p-1}dh<\infty\)。
大磁场端已经支付，小磁场端仍承载原临界困难。
用凸压力的几乎处处导数还可将积分写成
\(p^{-1}\int_0^\infty m_{\rm th}(h)h^{-p}dh\)，无须引入额外的磁化态选择。

最近邻条件二自旋计算还给出严格的微观生产：
\[
 \mathcal M_p(M)-\mathcal M_p(L)
       \ge a_{\beta_c,p}(L^{-2}-M^{-2})/2,\qquad M\ge L\ge1.
\]
常数在 PL30--PL32 显式给出。这一贡献在大尺度对数轴可积，
没有被当作临界长距离生产。

### 2.4 固定参考振幅的直接接口

原归一化零点满足 \(\lambda^{\rm bare}=\Gamma_L^2\lambda^{\rm norm}\)。
令 \(\bar J_p(L)\) 为归一化分数阶零点矩的中心平均，则
\[
 \boxed{\mathcal M_p(L)=\Gamma_L^pL^{-3}\bar J_p(L).}
\]
因此新单调量包含未知的 \(\Gamma_L\)，并未消除纯幂振幅问题。

PL37 提供了更直接、可同时用于所有 \(L\ge2,u>0\) 的原模型不等式：
\[
 \boxed{
 \log(1+\tfrac12v_*\Gamma_L^2u^2)
       \le\bar p_L(u)\le L^3P_\infty(u),\qquad v_*>0 .
 }
\]
左侧由正 Lee--Yang 乘积及固定参考的方差下界得到。
这是逐点不等式，允许随后选择 \(u=u(L)\)；
没有把固定 \(u\) 极限非法交换成联合极限。
例如，若另有原模型估计 \(P_\infty(u)\le Au^r\) 在
\(0<u\le u_0\) 成立，其中 \(A,u_0>0\)、\(1<r\le2\)，则
\[
 \Gamma_L\le
 \sqrt{2(e-1)/v_*}\,A^{1/r}L^{3/r}
 \quad\text{对 }L\ge\max\{2,(Au_0^r)^{-1/3}\}.
\]
这项条件性端点界允许 \(r=2\)，也不要求
\(\mathcal M_r^\infty\) 有限。所需小磁场上界本批没有证明，
更没有由此取得匹配下界或固定振幅。

若仅作为量词检验而假设 \(\phi(h)\sim Ah^r\)，则 Mellin 密度在
\(p<r\) 有限、在 \(p\ge r\) 发散；不能把候选临界端点当作自动可积。
本批没有从这种积分发散推断 \(\log L\) 收敛率。

## 3. 原网格上的严格非线性预测

完整证明：[interface-gain-batch-06.md](../work/interface-gain-batch-06.md)，
记作 **IG**。

首先，对实际有限胞外边界 \(O\)，将每个三自旋观测投影到
**全部边界自旋**的线性空间，并记余项为 \(Z_B\)。
其 bulk 响应精确等于
\[
 A_{\cdot B}=U_{C,B}-G_{C,O}G_{O,O}^{-1}U_{O,B}.
\]
所有 Wick 二点项抵消，而 \(O\) 上的重复自旋接触必须保留。
真实 Gram 矩阵 \(\mathsf V=E[ZZ^{\mathsf T}]\) 给出
\[
 A\mathsf V^{-1}A^{\mathsf T}\preceq N,
\]
其中 \(N\) 是非线性预测相对于最佳线性预测的协方差增益。
于是批次 05 的原 FK 内簇协方差上界加强为
\[
 K\preceq
 \left[\left(T-A\mathsf V^{-1}A^{\mathsf T}\right)^{-1}+D_r\right]^{-1}.
\]
IG16 保留非交换矩阵的确切正修正，IG17 给出与全边界面能量竞争的共同预算。
这些四点项属于自旋预测，不能重新命名成 FK 几何余项的下界。

更具体的原模型结果在真实间距二网格上成立。设
\(H=(2\mathbb Z+1)^3\)，\(P_2S=E[S\mid\mathcal F_2]\)，
\(\Pi_2S\) 为全部已揭示自旋的无限线性闭包投影，则对任意有限实源
\[
 \boxed{
 \operatorname{Var}(P_2S_a)-\operatorname{Var}(\Pi_2S_a)
 \ge c_{\beta_c}\sum_{x\in H}a_x^2
 }\qquad
 \left(S_a=\sum_xa_x\sigma_x,\ a_x\in\mathbb R\right),
\]
\[
 c_\beta=
 1280(1+e^{12\beta})^{-6}
 \left[\frac{\tanh(6\beta)-3\tanh(2\beta)}{32}\right]^2>0.
\]
证明用到六邻域真实条件均值的二十个非零三次 Walsh 系数。
将活跃邻域联集的补集固定后，邻域点同属一个无边二分子格，
其实际条件律为乘积；不同中心的邻域至多共享一个自旋。
去掉局部仿射部分后的余项由此正交，任意有符号源不能抵消该增益。
有限能量再把 uniform Walsh 距离转成原条件律下的统一下界。

高斯源通过 \(\ell^1\) 截断进入这一结论。高斯宏观源下，
已证明的下界为 \(cL^3/\Gamma_L^2\)，
与 \(1/\chi_{\lfloor L\rfloor}\) 同阶，趋于零。
**趋零的是这个下界；没有证明整个非线性 excess 趋零。**
也没有获得随网格间距增长而保持强度的版本，
因此非高斯宏观缺陷正底仍未解决。

## 4. 任意阶距离增益，以及反射正性仍不足以固定振幅

完整证明：[radial-curvature-batch-06.md](../work/radial-curvature-batch-06.md)，
记作 **RT**。

对原临界自由态的任意有符号横向平面源，
\(K_n(x,y)=G(n,y-x)\) 有正的 \([0,1]\) 传递谱。
证明使用原最近邻传递矩阵的正定张量分解，并用自由边界相关的单调、
共尾穷竭得到指定的无限自由态；没有换成未经核对的边界极限。
对所有整数 \(n>m\ge0,\ k\ge1\)，
\[
 \boxed{
 0\preceq(-1)^k\Delta_n^kK_n
 \preceq
 \frac{(n-m)^{n-m}k^k}{(n-m+k)^{n-m+k}}\,K_m ,
 }
\]
\[
 |\Delta_n^kG(n,z)|
 \le\left(\frac{k}{e(n-m)}\right)^kG(m,0)
 \quad\text{对所有横向位移 }z.
\]
真实横向 Gaussian 平滑也满足同宽度的完全单调层级，
对任意实平滑宽度的常数一致且无中心采样误差。
这是原距离方向的可用正则性估计。
各向同性放大同时改变横向谱测度，不能据此删掉那部分尺度导数。

为检验振幅路线，RT 构造正的 massive lattice Green 质量混合，
质量密度为
\[
 s^{-a}[1+\eta\cos(\xi\log s)],\qquad \tfrac12<a<1,\quad0<\eta<1.
\]
再对对应 Gaussian 场取符号并作独立有偏翻转，得到一个二值自旋法则，
同时保留平移和立方对称、全局自旋翻转、统一有限能量、
柱函数聚类、正协方差和正谱、红外上界，以及坐标 site/bond
和格点对角平面的完整反射正性。
非线性 arcsine 余项通过 \(\ell^3\) 到 \(\ell^1\) 的实际估计支付。

该比较的源方差有非恒定对数周期振幅，幂次落在原题开区间内。
对已经固定的 \(\psi\)，预先选足够小的非零 Mellin 频率，
同样能保证其振幅振荡；没有替换参考源来制造反例。
但比较法则被近邻相关严格排除于原模型：
其近邻相关可取小于 \(\tanh\beta_c\)，而原状态必不小于该值。

所以这一构造限制的是方法的充分性：仅追加这组反射正性、
聚类与有限能量性质，仍不能固定纯幂振幅。它没有否定原 Ising 题面，
也没有宣称保留所有 Ising 相关不等式、原 DLR 规范或随机流结构。

## 5. 有限磁强与零场四阶响应之间的相加约束

完整证明：[magnetic-dissipation-batch-06.md](../work/magnetic-dissipation-batch-06.md)，
记作 **MD**。沿用批次 05 的实际压力、熵亏损 \(F=R,E\)，
\(\delta_L=-\kappa_4(X_L)>0\)，\(k_L=\partial_{\log L}\log\Gamma_L\ge0\)。

定义原 Lee--Yang 坐标的六阶/四阶比
\[
 \xi_L=\frac{\sum_j\lambda_{L,j}^3}{\sum_j\lambda_{L,j}^2}
       =\frac{\kappa_6(X_L)}{20\delta_L}.
\]
MD8 和 MD14--15 给出
\[
 \frac{\delta_L}{6v_L}\le\xi_L\le\sqrt{\delta_L/12},
 \qquad
 4-\frac{\theta\partial_\theta F_L}{F_L}
       \asymp_A\theta^2\xi_L\quad(0<|\theta|\le A).
\]
这支付了批次 05 曾舍去的严格正磁弹性项。
原尺度比较由此加强为
\[
 F_M(\theta)\ge
 (M/L)^3(\Gamma_L/\Gamma_M)^4F_L(\theta)
 \exp\!\left\{c_A\theta^2\int_L^M k_u\xi_u\frac{du}{u}
                         -C_Ae^{-c_A L}\right\}.
\]
所有端点仍是实尺度，磁强固定，未知归一化显式保留。

再将有限磁强的分离响应 \(q_F\) 与零场四标记响应
\(q_4=3T_4/\delta\) 相减，得到
\[
 \int_L^M(q_{4,u}-q_{F,u}(\theta))\frac{du}{u}
 =\int_L^M k_u\mathfrak g_{F,u}(\theta)\frac{du}{u}
                  +O_A(1),
\]
余项的上界独立于尺度比 \(M/L\)，正文给出精确端点与指数误差。
若整个区间均有 \(\delta_u\ge\delta_0>0\)，左侧至少按
\(c_A\theta^2\delta_0\log(\Gamma_M/\Gamma_L)-C_A\) 增长。
正缺陷子列不够替代这一整区间假设。

这个预算揭示有限磁场所需的累计分离响应变化；
有界的是带符号的积分余项，不是绝对总漂移。
它与可能的非高斯尺度不变状态相容，没有凭此取得唯一性或产生矛盾。

正磁场协方差的矩阵顺序分支在有界探索后停止：
13,104 个精确有限矩阵决定与 14,000 个非认证浮点矩阵筛查未发现反例，
但均不构成原模型定理。
直接查阅的 Sylvester 1983 摘要和 Lynn--Lee 2018 正文
将更强的联合磁化凹性列作猜想；这一历史来源不足以断言 2026 年的
完整文献状态。混号场的确切二自旋反例也没有被用来反驳正场候选。

## 6. 磁化加权切边：可用联合窗口与真实压力损失

完整证明：[field-weighted-cut-batch-06.md](../work/field-weighted-cut-batch-06.md)，
记作 **FW**。这一补充直接检查 PL 固定裸磁强的热力学步骤
能向哪个联合 \((L,u)\) 窗口推进。

### 6.1 原模型中的场依赖切边界

对非负外场 \(h\)，GKS 与 GHS 使每条耦合边的压力差导数满足
\[
 0\le\partial_{K_{xy}}\{\log Z_K(h)-\log Z_K(0)\}
       \le m_{K,h}(x)m_{K,h}(y).
\]
积分并通过固定 \(\ell^1\) 源的自由态穷竭，可在原无限图实际边界上得到
\[
 \boxed{
 0\le p_{\rm full}(h)-p_{\rm cut}(h)
 \le\beta_c\sum_{xy\in D}m_{{\rm full},h}(x)m_{{\rm full},h}(y)
 \le\beta_c\sum_{xy\in D}(Gh)(x)(Gh)(y).
 }
\]
这一步没有对任意混号条件边界施加正场 GHS。
无限删边集合的右侧可能为无穷，有限预算不会由形式求和自动产生。

令 \(M(u)\) 是原均匀正场的自由态磁化。源替换误差也可按 \(M(u)\)
加权，均匀自由 \(r\) 盒的表面误差则满足
\[
 0\le\phi(u)-r^{-3}p^{\rm f}_{B_r}(u)\le3\beta_c M(u)^2/r.
\]
由此，FW15--18 支付了一个真正的联合小场相对极限。
定义 \(\chi_{\rm eff}(u)=M(u)/u\)。对每个满足
\(\chi_{\rm eff}(u(L))=o(L)\) 的正函数 \(u(L)\)，沿所有实 \(L\to\infty\)，
并对有界中心一致，
\[
 \boxed{
 \frac{L^{-3}p_{L,c}(u(L))}
      {\int_{\mathbb R^3}\phi(u(L)e^{-|y|^2})\,dy}\longrightarrow1 .
 }
\]
误差归一到 \(\phi(u)\) 后由
\(C_R[\beta_c\chi_{\rm eff}(u)/r+r/L]+Ce^{-R^2/16}\)
控制，可选 \(\chi_{\rm eff}(u)\ll r\ll L\)。
例如 \(u(L)=L^{-\alpha}\)、\(0<\alpha<1\) 无需假设磁化指数即可覆盖。

### 6.2 临界归一化窗口的障碍已被定量识别

对 \(u=\theta/\Gamma_L\)，FW24 用真实磁源的导数、cosh 下界及 GHS
得到
\[
 \chi_{\rm eff}(\theta/\Gamma_L)\ge c_T\chi_{\lfloor L\rfloor},
 \qquad 0<\theta\le T.
\]
本 unit 既有且已独立审计的原模型估计
\(\chi_n\ge cn^{4/3}\) 因而给出
\(\chi_{\rm eff}(\theta/\Gamma_L)/L\ge c_TL^{1/3}\)。
所以以上充分联合窗口确实排除了临界归一化强度，
没有被误报成原场构造的闭合步骤。

还可以证明自由小块近似在这里会发生真实损失。
把所有跨 \(r\) 块的边删去，保留各块零场自由 Ising 法则的独立乘积，
其压力满足
\[
 p_r^{\rm blocks}(\theta g_{L,c}/\Gamma_L)
       \le C\theta^2\frac{\chi_r}{\chi_{\lfloor L\rfloor}},
 \qquad
 p_{L,c}(\theta/\Gamma_L)\ge\log(1+c\theta^2).
\]
故
\[
 \boxed{
 \frac{p_r^{\rm blocks}(\theta g_{L,c}/\Gamma_L)}
      {p_{L,c}(\theta/\Gamma_L)}
 \le C_T\frac{\chi_r}{\chi_{\lfloor L\rfloor}} .
 }
\]
若该 susceptibility 比趋零，小块压力占原压力的比例趋零，
对每个固定 \(\theta>0\) 切边损失有严格正的下极限。
例如，利用既有 \(\chi_r\le C(r+1)^2\)，
每个 \(r(L)\le L^{2/3-\varepsilon}\)、\(0<\varepsilon<2/3\)
都给出 \(O_T(L^{-2\varepsilon})\) 的压力比。

这是原临界模型中实际比较法则的失败判据；它不依赖已知临界指数，
也不是非高斯判据。前批保留网格记录及其非线性预测的构造没有删去
这些跨胞依赖，与这里的压力损失并不冲突。

## 7. 证据、复核和接续

五份主体的数学角色及完整非作者复核如下：

| 正文 | 数学贡献 | 完整非作者复核 |
| --- | --- | --- |
| RT | radius06 | [magnetic06 的完整复核](../msg/review-radial-curvature-batch-06.md) |
| IG | interface06 | [radius06 的完整复核](../msg/review-interface-gain-batch-06.md) |
| MD | magnetic06 | [interface06 的完整复核](../msg/review-magnetic-dissipation-batch-06.md) |
| PL | root；magnetic06 提供压力 Mellin 接口与共同计算 | [interface06 的完整复核](../msg/review-pressure-mellin-flow-batch-06.md) |
| FW | radius06 主证；root 提供切边候选、应用方向与既有尺度接口提示 | [magnetic06 的完整复核](../msg/review-field-weighted-cut-batch-06.md) |

PL 的共同作者检查另存，不能计为非作者票。
PL36 的常数记号与适用尺度在复核中被明确修正，
随后新增的 PL37--38 也逐式补核；没有把旧稿的结论无条件套到新哈希。
RT 仅修正了一处公式中两个漏写的反斜线，数学内容未变。
精确身份和各人的真实阅读范围见
[第六批来源账本](../input/batch-06-source-ledger.json)。

本批新 IG 检查一次执行，通过 **673 条精确有理数断言**，
涵盖边界四点接触、实际 Gram、非交换修正、局部 Walsh 系数、
偏置乘积距离及共享单自旋的正交性。
矩阵搜索单列为失败路线的记录，不并入正结果的认证数量。
全部主体结论依靠完整解析证明与相应非作者复核；
673 条断言是额外的有限精确校准。
本批没有重复执行旧检查。

当前来源刷新发现上一批回执之后 332 个非树路径变化，本 unit
与共享 AGENTS 均未改变。对新 peer 稿的阅读按完整阅读与
优先级/范围筛查分别记录；没有把标题、摘要或未核对的依赖当作新前提。
论坛 README 已重新完整阅读，交流保持低频，并只链接实际已发布版本。

后续投入应围绕三个具体缺项：

1. 将 PL 的原压力比较推进到临界磁窗中的定量控制。FW 已支付
   \(\chi_{\rm eff}(u)=o(L)\) 的相对联合窗口，并证明其条件不能覆盖
   \(u\sim\Gamma_L^{-1}\)；小自由块在部分介观网格有真实压力损失。
   零点矩可能在端点发散，需要控制实际源窗口的流入、流出，
   不能直接假设归一化分数阶矩一致有界。
2. 在原 DLR、随机流或 FK 几何中取得随网格增长的非线性/界面增益。
   IG 的局部严格正性已支付，但 \(L^3/\Gamma_L^2\) 的微观下界
   不能自动累积成宏观正底。
3. 控制 MD 中有限磁强与零场分离响应的实际差，或控制 RT
   中横向谱测度随原物理尺度的变化。仅重复传递正性、
   普通 Laplace 凸性或有限正矩阵扫描，不会补足这个输入。

具体失败、来源范围、共同作者与复核角色保存在
[尝试记录](../msg/batch-06-attempts-and-source-intake.md)。
本报告只归纳已说明的证明及剩余估计，不将全序列标量密度结论
提升为完整非高斯共形场的构造。
