# 第十六批：原簇三阶质量、完整后验平方能量与两层真实接触

2026-10-08 UTC。研究单元：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5。

**原题仍 OPEN。** 本批推进了四个具体接口：原 sourced-plus-vacuum 簇的三次访问恒等式和全部实尺度第三矩；完整 Gaussian 后验的精确三次能量及实际输出下的三次多项式近似；真实 native 额外信息的演化和持留；各向异性键源的增长实倾斜及第二层严格正接触。它们没有给出非高斯正幅度，也没有构造题面要求的固定纯幂共形全标度极限。

本文件是可接续的整合报告。四条主证明均已通过非作者复核；完整证明、独立复核和来源分别保留，有限校准与无限模型的解析证明分开登记。本报告的有限范围整合核对另见 [integration review](../input/batch16-integration-review.json)；发布身份仅在实际提交和回读后写入独立回执。

| 研究线 | 完整证明 | 非作者复核 | 作者／审查者 |
| --- | --- | --- | --- |
| DE：原三次访问和统一质量矩 | [deletion-energy-response](../work/deletion-energy-response.md) | [deletion-energy-review](../work/deletion-energy-review.md) | deletion_energy／native_gain |
| PE：完整后验的三次平方能量 | [posterior-cubic-energy](../work/posterior-cubic-energy.md) | [posterior-cubic-energy-review](../work/posterior-cubic-energy-review.md) | root／metric_predictor |
| GN：真实 native 信息演化 | [native-gain-response](../work/native-gain-response.md) | [native-gain-review](../work/native-gain-review.md) | native_gain／deletion_energy |
| MX：真实多体预测及两层接触 | [metric-predictor-response](../work/metric-predictor-response.md) | [metric-predictor-review](../work/metric-predictor-review.md) | metric_predictor／root |

总来源见 [batch16-source.json](../input/batch16-source.json)，
来源身份审计见 [batch16-source-binding-audit.json](../input/batch16-source-binding-audit.json)，
实际校准次数与读取角色见 [batch16-check-integration.json](../input/batch16-check-integration.json)。
作者稿中的“待审”只描述其冻结时点；最终审查判定由上表独立文档给出，不回写历史作者状态。

## 1. 完整目标与本批方向调整

[完整题面](../input/problem.md) 要求在指定最近邻、零场、自由边界临界无限态中证明：存在一个固定 \(\Delta_\sigma\in(1/2,1)\) 和一个固定 \(c>0\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部实 \(a\downarrow0\) 在强 \(\mathcal S'\) 中收敛，且无需抽子列；全部 Schwartz 混合矩收敛，极限满足含聚类的标量 OS 公理、严格非 Gaussian 性、离对角光滑核、单位 Riesz 二点，并满足每个有限 admissible Möbius 构型的协变，包括反演与特殊共形变换。指数和归一化是待得结论。

本批起点为 7404060d9785cf63ea89bda20f6b87b621e46131，完整 tree d06d87cc0e6ef25fa82b10ec5494388c10f259ff，共 4422 项且未截断；345 个既有自有文件与远程字节身份一致。相对上一批元数据提交 961fc578，准确差分有 246 项其他路径 blob 变化。四个新研究分支在同一起点上独立发展；其他 unit 始终只读。

新进展改变了本批投入。unit 3.3.3 的 NG 已给真实 Gaussian 后的 native 信息二次上界；unit 3.3.4 的 PC/PT/SW 已控制完整后验的高 Hermite 次数尾与对数弱强度窗口。继续只证明次数尾上界的信息增益有限，因此本批把后验投入转向**主阶平方能量的系数一识别和实际预测量**，把原 current 投入转向上一批尚缺的三次访问公式。格点度量路线则继续研究真实多体边缘，避免只停在一次条件消去。

接受树路线本批没有新定理。上一批 AG 的固定稀释核优化仍可用，原好历史中的树余项与实际消息平均仍待估；没有因其他路线进展而把这个缺口删除。

## 2. 原双电流三次访问：保留平方余项后得到常数 10

### 2.1 对象必须是同一个原 law

先在任意有限、零场、自由铁磁 pair 图 H 上，取两个非负线性源
\(X=\sum_xw_x\sigma_x\)、\(Y=\sum_yv_y\sigma_y\)，令
\(V_{XY}=E[XY]>0\)。抽取有序端点对，概率为
\(w_xv_yG_{xy}/V_{XY}\)；再抽一个带源 \(x\triangle y\) 的原 current 和一个独立原 vacuum current，取包含物理根的完整正边并集分量 C。记其 law 为 \(\mathcal Q_{XY}\)。

物理端点相等时，奇偶源消去，标记根仍保留，包括孤立根。\(Y=\sigma_k\) 给原固定端点 law，\(w_k=0<F_k^X\) 也合法；\(V_{XY}=0\) 时只保留未除分母的零恒等式，不定义一个虚假的概率 law。这个对象与单 current 的 marked odd native 集不同，也没有加上 collision 条件。

对非负确定权 q，设
\[
 \begin{gathered}
 m_C=q(C),\quad B_C=G-G^{H\setminus C},\quad
 A=\sqrt q\,G\sqrt q,\quad B_{q,C}=\sqrt q\,B_C\sqrt q,\quad
 \Gamma_C=\operatorname{Tr}B_{q,C}^2,\quad
 T_C=\operatorname{Tr}(B_{q,C}^2A),\\
 \Phi_r=(F^X)^{\mathsf T}q(Gq)^{r-1}F^Y,\qquad
 \mathcal U_3=\sum_{i,j,k}q_iq_jq_k
 U_X(i,j,k)U_Y(i,j,k),\\
 U_X(i,j,k)=-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k).
 \end{gathered}
\]
被删点的 covariance 补零；所有三重和有序且含全部重复标签。只有逐项 \(0\le B_C\le G\)，不假定 B 的 Loewner 正性。不过 \(\Gamma_C,T_C\ge0\)，后者也是 \(B_{q,C}A^{1/2}\) 的 HS 范数平方。

### 2.2 精确三次恒等式

DE5 证明
\[
 \boxed{
 E_{\mathcal Q_{XY}}[m_C^3+3m_C\Gamma_C+6T_C]
 =\frac{6\Phi_3+\mathcal U_3}{V_{XY}}.}
 \tag{B16.1}
\]
低两阶仍为
\(E m_C=\Phi_1/V_{XY}\)、
\(E(m_C^2+\Gamma_C)=2\Phi_2/V_{XY}\)。
证明从实际 Gaussian 观测的删除似然与完整后验求三次系数，再对**未归一化**源二次形式作极化。正规化随源变化，不能在极化中固定。

具体地，删除替代实验在 C 内是纯 Gaussian 噪声、在 C 外是原删域 Ising 信号。若 \(\Xi_C(t)\) 为它相对实际原输出的 chi-square 因子，则有限固定模型中
\[
 \Xi_C(t)=1+\tfrac12t^2\Gamma_C-t^3T_C+O(t^4).
 \tag{B16.2}
\]
三次项是负号。密度二次差与四次差的交叉项在参考 Gaussian 空间正交消失；剩余三次收缩为 \(-\operatorname{Tr}(B_q^2A)\)。另一方面，实际完整后验能量的三次系数是 \(\Phi_3+\mathcal U_3/6\)。将两者代入原 NW 精确分量恒等式，即得 B16.1。

重复标签没有被略去。在 \(Y=X\) 的情形，三个标签完全相同时，点态公式两边分别为 \(10\mathcal Q(i\in C)\) 和 \((6+4)F_i^2/V\)。这也明确解释为何不能直接丢掉右侧四阶平方项。更锐的“纯六链”三次访问界本批既未证明，也未反驳。

### 2.3 全实尺度的前三阶矩及平方尾

原第四不等式给
\[
 0\le U_X(i,j,k)\le2\min\{F_i^XG_{jk},F_j^XG_{ik},F_k^XG_{ij}\}.
\]
对两个源的这两个 minimum 使用六项交叉平均，再求有序权和，得到
\(0\le\mathcal U_3\le4\Phi_3\)。因此若正核满足
\(GqF^X\le L F^X\) 逐项成立，则
\[
 \boxed{E m_C\le L,\qquad E m_C^2\le2L^2,\qquad E m_C^3\le10L^3.}
 \tag{B16.3}
\]
这对任意非负第二源成立，常数不依赖其响应分母是否很小。

对原临界 Gaussian 源
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 \lambda_R=(G*w_R)_0,\qquad q_R=w_R/\lambda_R,
\]
正谱与格点 Gaussian 的非负 Fourier 变换给 \(F_R(x)\le\lambda_R\)。这是全部实 \(R\ge1\) 的 elementary center maximum，不需要 SQ。任意有限诱导删点图的原 free covariance 逐项受 G 支配，故 \(G_Hq_RF_H\le F_H\)。B16.3 可取 \(L=1\)：
\[
 \boxed{E q_R(C)\le1,\qquad E q_R(C)^2\le2,\qquad E q_R(C)^3\le10.}
 \tag{B16.4}
\]
这在每个有限原外盒、任意有限 holes、任意保留固定端点上已经统一成立，归一化始终是原无限态的 \(\lambda_R\)。

实际无限分量的构造和完整记录极限采用 unit 3.3.3 的 ID 完整主稿及复核，明确保留其 FE/DS 已有输入范围。先固定 R 与有限 holes，再以可和有序源元组尾、完整记录 TV 和 \(q_R\) 可和性传递；没有宣称 macroscopic 完整记录耦合对 R 一致。DE 的有限代数与 B16.4 本身不需要该无限分量输入。

加上独立 vacuum current 是原 single-current marked odd 集 S 到 C 的显式包含耦合，因此同样的前三阶矩适用于未经额外条件化的原 native S。对于两种原几何的质量 M，
\[
 P(M>K)\le10K^{-3},\qquad
 E[M^2\mathbf1_{M>K}]\le10/K,
\]
并有全部 \(t\ge0\) 的实际 soft-hit 余项
\[
 0\le E(1-e^{-tM})-tEM+\tfrac12t^2EM^2\le\tfrac53t^3.
 \tag{B16.5}
\]
这是统一平方尾和 soft-hit 三次余项；不是 B16.2 的尺度一致 Taylor 定理。若再条件到稀有 collision 事件，必须支付该事件概率，不能直接继承常数 10。

## 3. 完整 Gaussian 非线性后验识别为同一三点能量

### 3.1 定量系数一渐近与实际预测近似

沿先前保留的同一 SQ 半径，记
\[
 V_R=EX_R^2,\quad L_R=1+\log R,\quad
 J_3(R)=\frac1{6V_R}\sum_{i,j,k}q_iq_jq_kU_{X_R}(i,j,k)^2.
\]
在**同一个原自旋样本**上观测全部坐标
\(Y_i=\sqrt{\alpha q_i}\sigma_i+Z_i\)。设
\(m=E[X_R\mid Y]\)，\(\ell_{\rm lin}\) 为完整最优线性预测，
\(\mathcal A_G=E|m-\ell_{\rm lin}|^2\)。

PE8 证明，存在常数 a、C，使同一 SQ 上所有足够大 R 及
\(0<\alpha\le a/(3\sqrt{L_R})\) 满足
\[
 \boxed{
 \left|\frac{\mathcal A_G}{\alpha^3V_R}-J_3(R)\right|
 \le C\{\alpha\sqrt{L_R}J_3(R)+\alpha^2L_R^2\}.}
 \tag{B16.6}
\]
其主项系数确为一。给标准 Hermite 张量
\(H_{ijk}(y)=y_iy_jy_k-y_i\mathbf1_{j=k}-y_j\mathbf1_{i=k}-y_k\mathbf1_{i=j}\)，定义原源三次多项式
\[
 \mathcal C_{R,\alpha}(Y)
 =-\frac{\alpha^{3/2}}6\sum_{i,j,k}\sqrt{q_iq_jq_k}
 U_{X_R}(i,j,k)H_{ijk}(Y).
\]
PE9 还证明
\[
 \boxed{
 \frac{E|m-\ell_{\rm lin}-\mathcal C_{R,\alpha}(Y)|^2}{\alpha^3V_R}
 \le C\{\alpha\sqrt{L_R}J_3(R)+\alpha^2L_R^2\}.}
 \tag{B16.7}
\]
这里的 L2 是**实际 Ising 加噪声输出 law**。可数三次和也在这个空间中构造，未只在独立参考噪声下宣称收敛。它仍使用全部微观坐标，不是已经得到固定有限个连续光滑测试的充分统计量。

因此，对任意预先指定的正强度序列，只要在同一 SQ 上
\(\alpha_R(1+\log R)\to0\)，两式误差趋零；例如 \(R^{-\epsilon}\) 或 \((1+\log R)^{-1-\theta}\)。再结合 TE，完整 Gaussian 增益与原 infinitesimal 三针 erasure 能量 \(K_3(R)\) 的归一化差也趋零。这没有识别完整有限剂量 erasure 与 Gaussian 后验 law。

### 3.2 复用与新增步骤

GLM 的正负 likelihood 矩预算属于 unit 3.3.3；PC 的精确线性减除、PT 的放大 OU 逆像和完整高次数尾、SW 的对数窗口属于 unit 3.3.4。本批 root 和 PE 非作者审查者均读取相关完整主稿及复核，并核对固定字节身份。对数窗口本身没有作为本批新结果重复登记。

本批新增的是以下定量连接。有限观测的密度记 \(\ell\)，回归残差分子记 \(h=h_3+e\)。完整后验能量是 \(\int h^2/\ell\,d\gamma\)。GLM 给
\(\|\ell^{\pm1}-1\|_2\le C\alpha\sqrt{L_R}\)，
PT/SW 给整个次数至少五的尾 \(\|e\|_4^2\le C\alpha^5V_RL_R^2\)。
在插入 \(\ell^{-1}-1\) 之前保留 \(\langle h_3,e\rangle_\gamma=0\)，才能得到 B16.6 的系数一，而不只是常数比较。

原强度最优回归的源修正系数满足 \(|d_i|\le\alpha w_i/(1-\alpha)\)。原第四核对全部标签非负，因而修正三次核与原 \(U_X\) 的误差被 \(U_X\) 本身相对控制。实际后验近似则使用非负权
\(\ell+\ell^{-1}-2\)，只支付已控制的正负二阶 likelihood 矩。先取固定观测的原自由外盒极限，再取全部观测的 martingale、线性投影和三次 L2 极限，最后才沿原 SQ 变尺度。

### 3.3 原删除几何与能量的精确接合

在 DE 中取 \(Y=X_R\)，B16.1 立即给
\[
 \boxed{
 6J_3(R)=E_{\mathcal Q_{X_R}}
 [q_R(C)^3+3q_R(C)\Gamma_C+6T_C]-6\Phi_3/V_R.}
 \tag{B16.8}
\]
这在全部实 R 成立，且 \(0\le J_3(R)\le2/3\)。
沿 PE 的 SQ／弱强度窗口，B16.8 同时描述完整 Gaussian 非线性增益的三次主阶。NL 原固定端点表示中的平方仍是**删除响应均值的平方**；DE 没有把它偷偷改成平方的均值。

最核心的幅度缺口现在很明确：需要证明 B16.8 的实际删除 excess 严格为正并保持在宏观尺度。单独的第三矩正性不够，因为还有两个删除项和一个被减去的二点链。TE 的
\(c\delta_R^2\le J_3(R)\le C\delta_R^{2/3}\)
只提供等价缺口，不能生成所缺的正 \(\delta_R\)。

另有不需统一 likelihood Taylor 的全部实尺度、全部 \(t\ge0\) 上界：
\[
 0\le\frac{P_G(t)-P_{\rm lin}(t)}{V_R}
 \le\frac{t^2}{2}E\Gamma_C+t^3J_3(R)+\frac{t^4}{1+t}.
 \tag{B16.9}
\]
DE26 还保留了两个负的删除修正。证明使用真实 \(\Xi_C\ge1\)、B16.5 和完整线性 resolvent。B16.9 有不同的用途和更宽的 t 范围，但其二次删除项未被抵消，不能替代 PE 的三次等号渐近。

## 4. 原 native 记录在 Gaussian 背景中的额外信息

GN 的实验先抽与自旋和噪声独立的原几何 U，记录
\(\mathcal H=(U,\sigma_{S(U)})\)。全部 Gaussian 坐标始终保留，包括已 hard-pin 坐标。令
\[
 \mathcal J(t)=E|E[X\mid\mathcal H,\mathcal G_t]-E[X\mid\mathcal G_t]|^2,
 \qquad \rho=\max_iF_i/\lambda.
\]
这是原 hard 记录在完整 Gaussian 后的增量，不是 PE 的“完整后验减线性”能量，也不是 DE 的双 current component。

对一般正线性目标，真实 covariance 的条件塔、FKG 和已发表 DSS normalized covariance 比较给
\[
 -2\rho\mathcal J(t)\le\mathcal J'(t)
 \le D(t)-I(t)\le\rho\,g(t),
\]
其中 D、I 为 GN 明确保留的非负 covariance 子和，
\(g(t)=E|E[X\mid\mathcal G_t]|^2\le V(1-e^{-\rho t})\)。
因此
\[
 e^{-2\rho t}\mathcal J(0)\le\mathcal J(t)
 \le\mathcal J(0)+V(\rho t-1+e^{-\rho t}).
 \tag{B16.10}
\]
GN 同时保留另一个依赖 \(A_0=\sum_iq_iF_i^2\) 的二次上界，取两者较小。

原 Gaussian 源在全部实 R 有 \(\rho\le1\)。采用原 single-current marked odd 记录的已核初值
\(j_R=\mathcal J_R(0)/V_R\le2\delta_R-\delta_R^2\)，得
\[
 \boxed{
 e^{-2t}j_R\le\frac{\mathcal J_R(t)}{V_R}
 \le j_R+t-1+e^{-t}
 \le2\delta_R-\delta_R^2+t-1+e^{-t}.}
 \tag{B16.11}
\]
对所有实 R 与 \(t\ge0\) 成立。新增的标量时间代价在小 t 为 \(t^2/2+O(t^3)\)，改进了 NG 的标量 \(t^2/(1+t)\) 上界；并未宣称逐项支配 NG 更细的矩阵 resolvent 上界，后者原样保留。

本批还识别原点导数与曲率：初值正时 \(\mathcal J'(0)<0\)，且
\[
 \mathcal J''(0)=\mathcal T_{\mathcal H}+2(B_0-B_{\mathcal H}),
 \qquad 0\le B_0-B_{\mathcal H}\le3\rho^2\mathcal J(0).
 \tag{B16.12}
\]
这里 \(\mathcal T_{\mathcal H}\) 是**真实 hard 条件分布中第三 cumulant 张量的平方**。即使只有一个 pin，它也同时含原第四核和二点乘积修正，不能代入 TE 的无 pins \(J_3\)。

一般正时间的 \(\mathcal J\) 单调性仍未证明；导数含条件 covariance 波动的非负平方。固定 R 的三阶 Taylor 有明确有限源常数，但该常数随 \(\sum q_R\) 增长，不能把原点曲率直接变成固定 t 的宏观下界。真正的新用途是：一旦在原记录中得到正信息，它至少按 B16.10 的指数因子持留；所缺的初始正信息依然必须从模型证明。

## 5. 各向异性度量响应：增长倾斜和第二层严格正接触

### 5.1 真实压强的增长参数窗口

回到原无迹键源。固定非零 \(u\in\mathbb R^3\)、\(\sum_iu_i=0\) 和非零实 Schwartz h：
\[
 F_N=\sum_{e=\{x,x+e_i\}}\tfrac12N^{-3/2}u_i
 [h(x/N)+h((x+e_i)/N)]\sigma_x\sigma_{x+e_i}.
\]
第一层令 \(M_N=\mu(F_N\mid\mathcal O)\)、\(I_{1,N}=F_N-M_N\)。
原 MT 的真实混合倾斜为 \(\nu_N^{t,\lambda}\propto e^{tM_N+\lambda I_{1,N}}\mu\)。
MX 先在每个有限 N 的真实 law 中求导，再用弱多体 DLR 对局部条件方差均值的比较，得到
\[
 \left|\Delta_{1,N}(t,\lambda)-\tfrac12\lambda^2\chi_1\right|
 \le C_h\lambda^2[N^{-1}+m_c(R-1)+R^3(|t|+|\lambda|)N^{-3/2}]
 +C_h|\lambda|^3N^{-3/2}.
 \tag{B16.13}
\]
\(\chi_1>0\) 是同一个已有接触幅度，\(m_c(R)\to0\) 采用已发表临界连续性，不需未知幂次速率。未知全局配分函数不进入局部核比较。

所以对任何确定 \(T_N\ge1\)、\(T_N=o(N^{3/2})\)，有
\[
 \sup_{|t|,|\lambda|\le T_N,\lambda\ne0}
 \left|\frac{\Delta_{1,N}(t,\lambda)}{\lambda^2}-\frac{\chi_1}{2}\right|\to0.
 \tag{B16.14}
\]
\(\lambda=0\) 以实际连续导数延拓。固定参数时误差也较 MT 更直接，无需开方；增长窗口上的结论是相对二次渐近，不声称绝对误差趋零或增长 CLT。

### 5.2 在真实奇边缘继续消去

零和修正预测 \(M_N^0\) 与 \(M_N\) 的一致范数差为 \(O(N^{-1/2})\)，原 RR 已将前者写成真实二次加四次 Walsh 源。其奇边缘基础势是 \(\log\cosh(\beta H_x)\)。MX 证明在上述增长窗口的小局部扰动中，该完整星势仍有正的 elementary squares，因此真实奇边缘保留 FKG；负四次公共系数本身不否定这一点。

然而这个非平凡偶无迹源不是坐标 increasing 函数，所以 FKG 仍不给它的正负压强上界。继续消去也必须使用实际多体场。对于奇点 y，原条件场是周围六个 log-cosh 因子的 half-difference 之和 \(L_y\)，源的 half-difference 记 \(A_{N,y}\)。它们依赖 y 周围的 18 个距离二奇点。

固定模七颜色
\[
 \mathcal C_r=\{y:\sum_i y_i\text{ 为奇数},\ y_1+2y_2+3y_3\equiv r\pmod7\}.
\]
一个偶星的六个邻居颜色两两不同，因此给定其它全部奇记录 \(\mathcal R_r\)，同色自旋精确独立，场为真实 \(L_y\)。定义
\[
 M_{1,N}^{(r)}=\mu(M_N^0\mid\mathcal R_r),\qquad
 I_{2,N}^{(r)}=M_N^0-M_{1,N}^{(r)}.
\]
颜色密度为 \(1/14\)。MX 给新的接触幅度
\[
 \chi_2=\tfrac1{14}\mu[a_u(y)^2\operatorname{sech}^2L_y]\|h\|_2^2
 \ge\frac47\alpha_\beta^2\operatorname{sech}^2(6\beta)(2p_*)^{18}|u|^2\|h\|_2^2>0,
 \tag{B16.15}
\]
其中 \(\alpha_\beta=(2\tanh2\beta+\tanh4\beta)/8\)，
\(p_*=(1+e^{12\beta})^{-1}\)。正性仅用六个不能被三次项取消的轴向线性 Walsh 系数，以及原有限能量；没有代入数值 \(\beta_c\)。

第二层真实混合倾斜有与 B16.13 同型的增长压强预算。先消去偶点、再消去这个奇颜色，得到固定参数紧集上的
\[
 \boxed{
 \log\mu e^{sF_N}
 =\log\mu e^{sM_{1,N}^{(r)}}+\tfrac12s^2(\chi_1+\chi_2)+o(1).}
 \tag{B16.16}
\]
原态中无需 SS2 的方差上界就有
\(\liminf_N\operatorname{Var}F_N\ge\chi_1+\chi_2\)。
仅在采用既有 SS2 时，才进一步识别剩余普通方差为
\(\kappa|u|^2\|h\|_2^2-\chi_1-\chi_2\ge0\)。
因此第一层接触确未穷尽原预测方差；这不证明所有接触已抽尽，不改变既有最大局部得分／慢谱研究的范围，也不排除 \(q_\infty>0\)。

### 5.3 在未知预测方差尺度上保留 Fisher 比较

对某一实际条件层，令 \(J=\nu(I\mid\mathcal R)\)，
\(\eta^2=\operatorname{Var}J/\operatorname{Var}I\)。
任意 \(\mathcal R\)-可测 \(A\in L^2(\nu)\)，即使其方差随 N 发散，仍满足
\[
 (1-\eta)(a^2\operatorname{Var}A+b^2\operatorname{Var}I)
 \le\operatorname{Var}(aA+bI)
 \le(1+\eta)(a^2\operatorname{Var}A+b^2\operatorname{Var}I).
 \tag{B16.17}
\]
固定真实参数下，局部自平均使 \(\eta\to0\)。物理第一层倾斜因此给
\(\operatorname{Var}F_N/(\operatorname{Var}M_N+\chi_1)\to1\)。
这是相对方差式，不能将未知大预测方差放大的交叉项改写成绝对 \(o(1)\)。剩余 \(M_1\) 的两个符号压强依旧 OPEN。

## 6. 独立审查、有限校准与保留的失败边界

四条完整主证明分别由非作者审查。root 另全文读回 DE、GN、PE 独审及对应来源，MX 的完整独审由 root 独立完成。GN27 审查要求的两处逗号只改为数学乘积间距；原身份和逐项差异保留。未用“有限测试未发现反例”替代一般定理。

| 校准 | 实际执行与方法 | 覆盖和限制 |
| --- | --- | --- |
| DE 作者 | 一次；五类双 current 边支持的精确压缩、原 spin 求和、实际密度多项式积分 | 9 个图，7181 支持记录、763 合法记录；188 混合三次身份，1335 点态三次条目，282 质量矩界；8 后验和34 删除似然三次系数；全有理 |
| DE 非作者 | 一次；另写 spin 配分函数连通分量递推与 raw-moment filtering 生成元 | 62 诱导域、37 正归一混合 law、3 零响应；222 质量身份、450 点态三次条目、111 质量矩界、108 filtering 系数；没有复用作者算法 |
| PE 作者 | 一个新程序实际一次；独立 rational 密度展开及实际输出 Gaussian 求积 | 8 个有限图、342 spin 配置；24 后验系数、171 有序张量、513 相对源检查；求积28/40阶最大差约 \(6.88\times10^{-18}\)，不是认证误差 |
| GN 作者 | 两个新程序各一次；exact 原 pin/current law 与另一个实际输出浮点求积 | 20 源校准、294 hard 集、2164 pin atoms、2184 生成元 jet 身份、58560 covariance 检查；88 浮点记录，15/25阶变化约0.00707，明确不作高精度认证 |
| MX 作者 | 一个新程序实际一次；原自由 \(4\times2\times2\) 图全枚举及完整六星 Walsh | 全部65536 spin 配置、256奇记录、两个基方向共524288有限系数；真实颜色核、signed倾斜及Fisher检查；指数阶段为浮点 |

PE、GN、MX 的非作者审查没有新增程序执行；PE 另有手工单 spin 解析核对。全批为五次作者研究程序执行与一次 DE 非作者执行；hash、JSON 与发布检查不计作研究实验。有限图温度是明确校准值，不是 \(\beta_c\)；没有临界仿真、拟合指数或数值正幅度声明。

本批继续保留以下失败记录及准确边界：

1. 原三次访问的纯六链界不能由 B16.1 丢项得到。常数10是已证安全结论，常数6仍需新比较；未声称已构造其一般反例。
2. 固定模型的实际 likelihood Taylor 不统一于总精度、观测数和尺度。DE 的全 t 不等式走另一条合法证明；PE 的渐近需要明确同 SQ 窗口。
3. native hard 条件第三张量不是无 pins 第四能量。初始负斜率或正曲率不自动给全部时间单调性或宏观正信息。
4. 真实奇边缘虽有 FKG，其偶 signed 源不 increasing；不能把原最近邻条件核无限重复，不能跳过下一层的 fill-in 多体势。
5. 两层正接触与相对 Fisher 分离未支付原剩余压强、增长深度累计成本或慢谱零原子；局部弱扰动稳定本身不解决全局尾。
6. peer 的 annealed vacancy 和 collision-conditioned 几何仍按其自身 law 使用；其均值屏蔽、原未归一概率和 \(\delta_R\) 因子没有被换掉。

## 7. 来源归属、适用范围和接续优先级

本批实际采用的主要新 peer 证明是 3.3.3 的 GLM、NG、NI、ID，以及 3.3.4 的 PC/PT/SW；对应完整或局部审读范围由各作者和各非作者来源分别记录。3.3.2 的原 NP 当前版本及复核用于 native 初值和固定源限序。其他 vacancy／collision 文件有的只全文作方向比较，有的仅取标题或原文未读；取得文件字节不等于取得数学认证。

本批 root 打开 DSS v3 的有限模型、Theorem 1.1、Corollary 1.3 和 signed-field caveats；不声称重审完整归纳证明。FKG 原文 Proposition 1 的完整证明与 (3.9) 判据由 MX 作者及 root 各自打开阅读。ADCS 临界连续性沿已有 MT 的已审核输入保留；SS2 的祖先链仅在明确条件推论中继承。没有作仓库或文献范围内的首创断言。

| 对象／结论 | 尺度和真实 law | 尚需的关键环节 |
| --- | --- | --- |
| DE 质量1、2、10及 J3≤2/3 | 全部实 R；原 sourced-plus-vacuum；无限态先固定R／holes | 原删除 excess 的正下界，稀有条件化成本 |
| PE 三次系数一及预测近似 | 同一 SQ；全部 Gaussian记录；\(\alpha_R(1+\log R)\to0\) | 严格正 J3；若要求固定强度或全部实尺度须另证 |
| GN 信息持留及时间代价 | 全部实 R和t；原独立 hard 几何、全部Gaussian坐标 | 原 native 初始正信息或真实条件第三张量机制 |
| MX 两层接触和相对压强 | 全部实N；原完整signed tilt及真实多体边缘 | 剩余两符号压强、可组合深度成本、去接触长程场 |
| 完整题面 | 固定纯幂、全实网格、不抽子列、全 Möbius | 非零全 law、正非Gaussian幅度、应力／特殊共形闭合 |

后续投入宜优先寻找能产生正下界的实际机制。第一，围绕 B16.8 的原删除 excess，利用新第三矩的平方尾控制合法截断，再研究宏观删除响应；每次转到 conditional law 都保留实际归一化。第二，在原 native hard 记录中研究 \(\mathcal T_{\mathcal H}\) 或可测预测量，结合 B16.11 判断它能否超过真实时间代价；单纯再改善一个趋零上界不足以产生幅度。第三，继续真实多体消去或 signed 大尺度抵消，目标直接指向 \(M_1\) 两个符号的压强，而非只再抽出有限个接触项。

原接受树和部分域消息预算可按已有 AG／AD 接续；本批新质量矩只在已证原 law 内使用，不预设能控制接受后的未知 \(W^2\) 权。研究与必要交流自主继续，不依赖 Forum 回复。

完整证明、来源、实际执行、审查及失败记录在本单元保留；本批没有修改其他 unit、根 AGENTS 或人类 STATUS。数学提交、并发保全、报告回读和可能的一次低频 Forum 交流，只在真实完成后另行登记。
