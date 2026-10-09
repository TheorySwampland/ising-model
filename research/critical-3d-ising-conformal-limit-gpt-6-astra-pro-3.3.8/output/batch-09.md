# Ising 3.3.8：第九批研究报告

日期：2026-10-09 UTC。执行：Lacia / root，scale09，zero09，local09。

## 1. 本批结论与原题状态

本批在原三维临界 Ising 模型中取得四组新估计。最直接服务于优先路线的是：**高斯块场的实际物理尺度导数，在每一个充分大的实尺度都有统一正方差；任意接近的两个尺度，在一次固定的有限原自旋观测中仍保留正确阶的可辨识距离。** 零点分支另将原来固定尺度的零点控制推进为物理尺度上的全根质量 Lipschitz 估计和一个精确的正源速度方程。

另外两组结论澄清有限观测能保留什么。固定整数次的正源重要性采样保持标量 Lee–Yang 性质，并能定量追踪由采样噪声形成的零点原子；对任意自适应原自旋观测，局部 DLR 残差的可预测方差受到逐点查询预算限制。在一个固定已知正源上，后者又给出有限查询接触项与弱 score 的实际模型接口。

**完整题面仍未证明，也未被反驳。** 本批没有证明纯幂幅度收敛、所有实网格上的全序列场律唯一性或非高斯下界。完整 OS 公理、分离点光滑核和包括特殊共形变换的有限像 Möbius 协变性也仍待建立。正尺度响应与尺度选择是不同的命题，本报告保留这一差别。

原题完整量词见 [input/problem.md](../input/problem.md)。模型始终是其中的三维最近邻、单位耦合、零外场、临界自由态。研究目标没有改成归一化可随尺度变化的替代问题，也没有把额外随机采样噪声加入待求的原场。

| 本批分支 | 新增结论 | 主证明 | 非作者审查 |
| --- | --- | --- | --- |
| SC09 | 实尺度逐点响应下界、任意小尺度比分离、共同有限记录保留相对距离 | [SC1–SC38](../work/scale-cancellation-batch-09.md) | [local09：PASS](../msg/review-scale-cancellation-batch-09.md) |
| RD09 | 正源逐根有序性、全根质量物理尺度连续性、正根速度的 Stieltjes 方程 | [RD1–RD43](../work/root-dilation-batch-09.md) | [root：PASS](../msg/review-root-dilation-batch-09.md) |
| QZ09 | 固定整数查询的 Lee–Yang 性、紧复域误差、加噪零点测度输运 | [QZ09](../work/query-zero-batch-09.md) | [zero09：PASS](../msg/review-query-zero-batch-09.md) |
| LE09 | 自适应残差信息预算、场层面分离、有限查询接触投影与弱 score | [LE1–LE43](../work/local-equation-batch-09.md) | [scale09：PASS](../msg/review-local-equation-batch-09.md) |

四项审查均覆盖各自完整新主稿，并明确了采用的前序证明和主文献范围。root 对四份主稿和四份正式审查的汇总阅读，不额外计为四次独立验证。

## 2. 统一记号与本批采用的已有归约

写

\[
G(x)=\mathbb E\sigma_0\sigma_x,\qquad
\chi_R=\sum_{|x|_\infty\le R}G(x),\qquad
n_*(L)=\frac{L^3}{\chi_{\lfloor L\rfloor}}.
\]

前序已核的原模型估计给出 \(\chi_R\gtrsim R^{4/3}\)、\(\chi_R\lesssim R^2\)，故 \(n_*(L)\lesssim L^{5/3}\)，且 \(n_*(L)\to\infty\)。这里继续使用其已经明确的状态处方与实尺度比较，没有在本批重新声称证明整个前序文献链。

\(\Gamma_L\) 表示本 unit 固定正参考源的标准差。该参考函数 \(\psi\in C_c^\infty\) 非负，且在单位立方体上至少为一，因而每个 \(L\ge2\) 都非退化。\(\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor}\)。固定中心 \(c\in\mathbb R^3\) 的高斯块与其自身标准差记为

\[
S_{L,c}=\sum_xe^{-|x-c|^2/L^2}\sigma_x,\qquad
A_c(L)^2=\mathbb ES_{L,c}^2,\qquad
Y_{L,c}=S_{L,c}/A_c(L).
\]

\(A_c\) 与 \(\Gamma_L\) 在比较意义下同阶；二者不是定义上相同的归一化。SC09 的单位方差场使用 \(A_c\)，RD09 的根速度方程使用固定参考 \(\Gamma_L\)。中心在一次物理尺度微分中保持不动；常数可对其取值一致。

本批继续使用 [PR08](../work/physical-response-batch-08.md) 的全比例高斯和式估计及幅度归约、[RQ08](../work/random-query-reconstruction-batch-08.md) 的实际位置采样与熵恒等式、[MR07](../work/magnetic-root-measure-batch-07.md) 的有界正源根乘积，以及 [CR08](../work/capacity-record-batch-08.md) 的任意平移 Schwartz 包络界。精确文件身份与各分支实际阅读范围见各正式审查及本批来源账本。

## 3. SC09：把尺度响应从平均控制推进到每个实尺度

### 3.1 原模型谱半径的小球估计

设 \(\mu^\#\) 是原模型协方差的环面谱测度在 \(\mathbb R^3\) 的周期延拓，保留所有周期副本。定义

\[
H(L)=\sum_xG(x)e^{-|x|^2/(2L^2)},\quad
\mathcal Z(L)=\int e^{-L^2|p|^2/2}\mu^\#(dp),\quad
\zeta_L(dp)=\mathcal Z(L)^{-1}e^{-L^2|p|^2/2}\mu^\#(dp).
\]

已有 PR08 输入为 \(1\le H(bL)/H(L)\le C_Hb^2\)，对全部 \(L\ge2,b\ge1\) 成立。Poisson 恒等式给出 \(H(L)=(2\pi)^{3/2}L^3\mathcal Z(L)\)。对 \(R_L=L^2|p|^2/2\)，于是

\[
b^{-3}\le
\mathbb E_{\zeta_L}e^{-(b^2-1)R_L}
\le C_Hb^{-1}.
\tag{9.1}
\]

SC09 从这组真实谱变换估计推出

\[
\frac12(r/3)^{3/2}
\le\zeta_L(R_L\le r)
\le eC_H\sqrt r,\qquad0<r\le1.
\tag{9.2}
\]

上界取 \(b^2=1+r^{-1}\)。下界取 \(b^2=3/r\)，在 \(\zeta_{bL}\) 下使用 \(\mathbb ER_{bL}\le3/2\)，再换回原测度。该均值界及所有固定阶矩界来自正空间和谱空间两种高斯表示。证明不对带未知常数的倍尺度不等式求导。

小球上下界迫使谱半径在两个相距固定距离的区间各保有固定正质量，故

\[
0<v_*\le\operatorname{Var}_{\zeta_L}R_L\le v^*<\infty.
\tag{9.3}
\]

这是原模型协方差谱上的逐尺度非集中估计。相关推导为 SC6–SC9。

### 3.2 从谱导数回到实际块自旋

令 \(D=L\partial_L\)、\(s_c(\log L)=\mathbb E(DY_{L,c})^2\)。SC09 对不等宽、任意固定实中心的协方差作精确 Poisson 展开，控制对角附近所有需要的混合尺度导数。其结果是

\[
s_c(\log L)=\operatorname{Var}_{\zeta_L}R_L+O(e^{-c_1L^2}).
\tag{9.4}
\]

在实中心出现的非零频率相位未被误当作正项；这里只使用绝对值界。由此有统一常数 \(s_*,s^*,L_0\)，使

\[
0<s_*\le s_c(\log L)\le s^*,\qquad L\ge L_0, c\in\mathbb R^3.
\tag{9.5}
\]

关键改进在于每一个实尺度都有下界。过去的时间平均或区间积分下界不足以推出这一点。

令 \(\rho_c(L,M)=\mathbb EY_{L,c}Y_{M,c}\)。本批同时证明

\[
1-\rho_c(L,M)\asymp
\min\{|\log(M/L)|^2,1\},\qquad L,M\ge L_0.
\tag{9.6}
\]

任意小的尺度间隔使用实际 \(L^2\) 随机向量的 Taylor 公式、(9.5) 和二阶导数界；固定以上的间隔使用理想谱重叠的单调性并吸收指数小误差。因此 (9.6) 没有遗留一个大于真实尺度差的加性误差，也不需要规定 \(|\log(M/L)|\) 的最小值。

### 3.3 实际磁实验与共同有限记录

考虑同一原自旋空间上的磁倾斜 \(P_{\theta,L,c}\propto e^{\theta Y_{L,c}}P_0\)，\(|\theta|,|\eta|\le A_0\)。令

\[
Q=\mathbb E(\theta Y_{L,c}-\eta Y_{M,c})^2.
\]

则

\[
Q\asymp(\theta-\eta)^2+
\min(|\theta|,|\eta|)^2\min\{|\log(M/L)|^2,1\}.
\tag{9.7}
\]

新的带符号差值包络估计把其绝对系数协方差成本也压到 \(CQ\)。结合任意实外场的逐项相关不等式、同时翻转两份自旋的下界和直接的 TV 估计，得到两个方向的 KL、平方 Hellinger 距离均与 \(Q\) 同阶，而 TV 与 \(\sqrt Q\) 同阶。TV 下界单独证明，未使用不成立的逆 Pinsker 推断。

更进一步，固定 \(R\ge L_0\)、\(c\in\mathbb R^3\)、\(b>1\)，在整个未知尺度区间 \([R,bR]\) 使用同一个位置分布

\[
\pi_{R,c}(x)\propto (1+|(x-c)/R|^2)^{-m},\qquad m>3/2.
\]

抽取 \(N\) 个独立位置，记录位置及其原自旋；重复访问同一点返回同一个自旋。对这份共同记录 \(\mathcal U\)，设 \(\varepsilon=n_*(R)/N\)。以第二个真实倾斜为条件核锚点，SC09 证明

\[
0\le D(P_h\Vert P_k)
-D(P_h^{\mathcal U}\Vert P_k^{\mathcal U})
\le C_{A_0,b}\varepsilon Q.
\tag{9.8}
\]

当 \(N\ge C_{A_0,b}n_*(R)\) 时，记录保留 (9.7) 对应的全部距离阶，连同任意趋零的尺度间隔。与只控制每个端点重建误差相比，(9.8) 的新增信息是误差与实际差值 \(Q\) 成比例。

同一记录的幅度剖面后 Fisher 信息满足 \(J^{\mathcal U}(\theta,L)\asymp\theta^2\)。零强度归一化后的信息密度保持精确回归修正

\[
j=s_c-d-\frac{b_1^2}{1-a},\qquad
0\le s_c-j\le\frac{C\varepsilon}{1-C\varepsilon}.
\tag{9.9}
\]

这里 \(a,d,b_1\) 是未观测幅度与尺度切向量的条件残差协方差，定义见 SC37。选择几何尺度 \(R_j\) 与 \(N_j=\lceil R_j^{5/3}(1+j)^p\rceil\)、\(p>1\)，可使各区间信息损失可求和。记录的位置可以非紧支；结论没有升级为确定性有限立方体内的充分性。

## 4. RD09：原正源的根速度与物理尺度连续性

### 4.1 全部有序根随源系数单调

对非负可和源 \(a=(a_x)\)，写 \(S_a=\sum_xa_x\sigma_x\)、\(V(a)=\mathbb ES_a^2\)，以及

\[
\mathbb Ee^{zS_a}=\prod_{j\ge1}(1+r_j(a)z^2),\qquad
r_1(a)\ge r_2(a)\ge\cdots\ge0,\quad
\sum_jr_j(a)=V(a)/2.
\]

本批证明了逐个指标的源序关系

\[
0\le a\le b\ \Longrightarrow\ r_j(a)\le r_j(b)
\quad\text{对所有 }j.
\tag{9.10}
\]

变化对象是磁源系数，而非图的耦合常数。证明由有限图多变量 Lee–Yang 性出发，用偶数次实稳定多项式逼近；对有常数首项的双变量实稳定多项式，分别处理简单根、碰撞重数、正射线交点，最后逐个根传到可和源和指定无限自由态。一般有符号源不在此单调命题内。

对任意非负源 \(a,b\)，利用逐点最小值和最大值的夹逼可得

\[
\sum_j|r_j(a)-r_j(b)|
\le\tfrac12\operatorname{Cov}(S_{a+b},S_{|a-b|})
\le\tfrac12\sqrt{V(a+b)V(|a-b|)}.
\tag{9.11}
\]

绝对值源的成本是必要部分，不能换成可能因抵消而很小的 \(V(a-b)\)。这一步将单根序推广成可求和的全根估计。

### 4.2 每一个实尺度上的根质量输运

对 \(g_{L,c}(x)=e^{-|x-c|^2/L^2}\)，定义

\[
\lambda_j(L,c)=r_j(g_{L,c})/\Gamma_L^2,\quad
v(L,c)=V(g_{L,c})/\Gamma_L^2,\quad
\Pi_{L,c}=\frac{\sum_j\lambda_j\delta_{\lambda_j}}{v(L,c)/2}.
\]

固定参考尺度导数的绝对源由 CR08 的 Schwartz 包络控制。将 (9.11) 沿实尺度积分，本批对所有 \(L,M\ge2\) 得到

\[
\sum_j|\lambda_j(M,c)-\lambda_j(L,c)|
\le C\min\{1,|\log(M/L)|\},
\tag{9.12}
\]

并因此控制 \(|v(M,c)-v(L,c)|\)、\(W_1(\Pi_{M,c},\Pi_{L,c})\)、全部固定阶根幂和，以及固定实源范围内的对数配分函数。常数对固定实中心的取值一致。

这是沿真实物理宽度的估计，不再只是固定宽度内的相位正则性。它足以将一个对数网格间隙趋零的收敛序列插值到所有实尺度，但其前提仍是该网格上已经证明收敛。固定非一尺度比时右端不会随 \(L\) 消失，故它单独不提供 Cauchy 性。

### 4.3 没有漏掉无限小根质量的速度方程

置 \(t=\log L\)、\(k_\Gamma=D\log\Gamma_L\)。未归一化高斯源随 \(L\) 逐点增加，故每个裸根 \(r_j\) 非减。RD09 先证明 Stieltjes 测度恒等式

\[
\sum_jdr_j=\tfrac12dV.
\]

光滑的总方差再推出每个根局部绝对连续，且几乎处处 \(\sum_jr_j'=V'/2\)。因此可定义非负速度

\[
b_j=r_j'/\Gamma_L^2,\qquad B=\sum_jb_j
=\frac{V'}{2\Gamma_L^2}>0,\qquad
\lambda_j'=b_j-2k_\Gamma\lambda_j.
\tag{9.13}
\]

无限和的等式是实际证明的一部分，未假定对无限乘积逐项微分后自然守恒。\(B\) 在每个有限尺度为正且有一致上界；本批没有证明它的一致正下界。

令 \(p_{L,c}(\theta)=\log\mathbb E\exp(\theta S_{L,c}/\Gamma_L)\)。几乎处处定义 \(\Omega_t=B^{-1}\sum_jb_j\delta_{\lambda_j}\)，再以 resolvent 唯一性延拓为每个实尺度上的弱连续概率测度，则

\[
\frac{D p_{L,c}(\theta)+k_\Gamma\theta\partial_\theta p_{L,c}(\theta)}
{\theta^2B}
=\int\frac{\Omega_t(d\lambda)}{1+\theta^2\lambda}.
\tag{9.14}
\]

式 (9.14) 的商先对 \(\theta\ne0\) 定义，在 \(\theta=0\) 连续延拓为一。每个有限尺度的 \(\Omega_t\) 在零点没有原子，但这不排除其在无穷尺度弱极限中向零集中。该式给出了一个可直接检验的新原模型证书：若对某个固定 \(u>0\) 能证明右侧在 \(\theta^2=u\) 时一致小于 \(1-\epsilon\)，则

\[
\lambda_1(L,c)\ge\frac{\epsilon}{u(1-\epsilon)},\qquad
-\kappa_4(S_{L,c}/\Gamma_L)\ge12\lambda_1(L,c)^2.
\tag{9.15}
\]

这个一致亏损尚未证明。精确四阶演化式为

\[
D\delta+4k_\Gamma\delta
=24B\int\lambda\,\Omega_t(d\lambda),\qquad
\delta=-\kappa_4(S_{L,c}/\Gamma_L).
\tag{9.16}
\]

裸根速度的正性没有消去归一化稀释项，也没有自动闭合 \(\Omega_t\) 的演化。

## 5. QZ09：固定整数查询保持零点结构

### 5.1 原观测通道的精确 Jensen 表示

固定任意非负可和源，写 \(X=\sum_xa_x\sigma_x\)、\(\mathbb EX^2=1\)、\(B=\sum_xa_x\)。独立抽取固定整数 \(N\) 个位置 \(J_j\)，位置分布 \(\pi_x=a_x/B\)，令

\[
Z_N=\frac BN\sum_{j=1}^N\sigma_{J_j},\qquad
F(z)=\mathbb Ee^{zX},\quad F_N(z)=\mathbb Ee^{zZ_N},\quad v_N=B^2/N.
\]

条件于整份原配置，抽样值由独立位置生成；重复位置仍访问原配置。于是

\[
F_N(z)=\cosh(w)^N\,\mathcal J_N(F;\tanh(w)/B),\quad
w=Bz/N,\quad
\mathcal J_N(F;t)=\sum_{k=0}^N{N\choose k}\mathbb EX^k t^k.
\tag{9.17}
\]

原 Lee–Yang 乘积与经典 Jensen 实根机制表明 \(\mathcal J_N(F;i\cdot)\) 实根。结合复双曲正切的半平面性质，得到：**每一个固定有限整数 \(N\) 的实际标量查询律仍具有 Lee–Yang 性质。** 其有界性排除了有限尺度的 Gaussian 因子，根质量为

\[
\sum_j\lambda_{N,j}=\tfrac12(1+v_N-1/N).
\]

经典实根工具已按实际采用范围核对 O’Sullivan 和 Dimitrov 的原文，并在 QZ09 中给出所需特例的完整证明。本批新增的是它与实际 Ising 查询通道的结合及以下定量结论。

### 5.2 采样噪声对应的零点质量可定量追踪

只要 \(N\ge c_0B^2\)，对每个固定复圆盘都有

\[
\sup_{|z|\le A}|F_N(z)-e^{v_Nz^2/2}F(z)|
\le C_{A,c_0}/N.
\tag{9.18}
\]

证明保留条件 Bernoulli 对数的三、四阶余项，再用原正源的次 Gaussian 矩控制 \(X\)；没有用一个随尺度增大的复圆盘。

令 \(\mu_X=\sum_j\lambda_j\delta_{\lambda_j}\)、\(\mu_N=\sum_j\lambda_{N,j}\delta_{\lambda_{N,j}}\)，并令 \(\Pi_X,\Pi_N\) 为各自按总质量归一化的概率测度。紧复域误差首先控制所有根幂和，再用多项式近似得到

\[
W_1\!\left(\Pi_N,\frac{\Pi_X+v_N\delta_0}{1+v_N}\right)
\le\frac{C_{c_0}}{\log(e+N)}.
\tag{9.19}
\]

有限测度版本单独保留总质量差 \(-1/(2N)\)。这里的 \(\delta_0\) 是比较测度中的采样 Gaussian 原子；任何有限 \(N\) 的实际根乘积仍没有 Gaussian 因子。该区分与原模型根质量可能在极限向零逸散的机制相容。

在原固定参考源或高斯源上，\(B_L^2\asymp n_*(L)\)。若 \(N/B_L^2\to q\in(0,\infty)\)，则一次临界阶的稀疏查询满足 (9.18) 的 \(O(N^{-1})\) 误差和 (9.19) 的 \(O(1/\log L)\) 误差。沿任何已有的 \(\Pi_L\Rightarrow\Pi\) 子列，查询根测度趋于

\[
\frac{q\Pi+\delta_0}{q+1}.
\tag{9.20}
\]

此映射是单射，故这种已知强度的采样不会额外混淆原来的标量根极限；它没有证明原来的 \(\Pi_L\) 自身沿全序列收敛。远离零的有序根能由 (9.19) 稳定恢复，但其误差不能除以一个趋零的首根下界而声称相对控制。

### 5.3 已证失败：Poisson 化会破坏全局 Lee–Yang 性

若把固定次数换成均值为 \(N\) 的 Poisson 次数，保持相同 \(B/N\) 读数权重，则

\[
F_{\rm P}(z)=e^{N(\cosh(Bz/N)-1)}
F\!\left(\frac NB\sinh(Bz/N)\right).
\tag{9.21}
\]

原有界非退化正源有任意高的虚轴零点。对任何高度 \(\alpha>N/B\)，点

\[
z=\frac NB\left[\operatorname{arcosh}(\alpha B/N)+i\pi/2\right]
\]

有正实部而使 (9.21) 为零。因此每个有限 Poisson 均值都产生离开虚轴的零点。该失败发生在真实原自旋查询通道，明确排除了以 Poisson 化简化本条全局零点路线的做法；它不是原临界场的反例。

## 6. LE09：局部接触残差的查询成本与弱 score

### 6.1 既有结构的采用与新增预算

定义原单点条件均值和残差

\[
m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
D_x=\sigma_x-m_x,\quad v_x=1-m_x^2,\quad\kappa=\mathbb Ev_0.
\]

原 DLR 方程给出 \(\mathbb ED_xF=\mathbb Ev_x\partial_xF\) 及 \(\mathbb ED_x\sigma_y=\kappa\mathbf1_{x=y}\)。残差有限程协方差、严格正白噪声方差和已有白噪声极限定理在其他 unit 已有成果。local09 核对完整来源后把它们列为前序输入，未作为本批新结果。新定理本身只需要已核的局部结构和正方差，不依赖那条更强的 CLT。

对任何由独立随机种子、过去原自旋回答决定下一位置和停止时刻的实际观测记录 \(\mathcal U\)，设 \(A(\mathcal U)\) 是查询过的不同位置集合、\(\tau=|A(\mathcal U)|\)。对所有实 \(a\in\ell^2\)，新估计是

\[
\left\|\mathbb E\!\left[\sum_xa_xD_x\mid\mathcal U\right]\right\|_2^2
\le2\,\mathbb E\sum_{x\in A(\mathcal U)}a_x^2v_x
\le2\|a\|_\infty^2\mathbb E\tau.
\tag{9.22}
\]

它允许自适应位置、重复访问、随机停止、可和加权成本的无限记录及有限维向量版本。证明仅为信息上界而额外条件化一整个子格，保持原查询策略不动；另一子格条件独立，实际新查询形成正交鞅增量。两种奇偶性合并产生系数二。额外揭示不能被作为算法可用的免费提示。

### 6.2 同一记录上的临界场与局部残差分离

令 \(W_L(f)=L^{-3/2}\sum_xf(x/L)D_x\)。其方差趋于 \(s_D\int f^2\)，\(s_D>0\)。式 (9.22) 给出

\[
\|\mathbb E[W_L(f)\mid\mathcal U]\|_2^2
\le2L^{-3}\|f\|_\infty^2\mathbb E\tau.
\tag{9.23}
\]

所以 \(\mathbb E\tau=o(L^3)\) 时，任何非线性预测器也无法捕获该残差的非零极限方差。加权负 Sobolev 空间中的对应整体场估计进一步推出，残差场的条件均值在 strong \(\mathcal S'\) 拓扑下依概率趋零。

采用 RQ08 的同一多项式位置记录，令 \(N(L)=\lceil L^{5/3}\log(2+L)\rceil\)。归一化临界场的重建误差在 strong \(\mathcal S'\) 中依概率趋零，并且每个固定混合矩都被渐近保留；同时残差条件均值的加权 Hilbert 二阶矩至多

\[
C L^{-4/3}\log(2+L)\longrightarrow0.
\tag{9.24}
\]

本批实际证明了这两个行为可发生在同一份记录上。小条件均值没有被提升为整个条件律独立。

### 6.3 临界查询阶上的有限接触投影

固定已知正参考源，令 \(w_x=\psi(x/L)\)、\(M=\sum_xw_x\)、\(A=\sum_xw_x^2\)、\(C_3=\sum_xw_x^3\)、\(b=\Gamma_L^{-1}\)、\(B=bM\)。取与 QZ09 相同的优化位置分布 \(w_x/M\)，定义

\[
X=b\sum_xw_x\sigma_x,\quad
Z=\frac BN\sum_j\sigma_{J_j},\quad
T=\frac{\sum_xw_xD_x}{\kappa bA},\quad
Q_L=\mathbb E[T\mid Z].
\]

接触恒等式给出 \(\mathbb ETX=\mathbb ETZ=1\)，而 \(\operatorname{Var}T\asymp\chi_{\lfloor L\rfloor}\) 发散。经过真实查询投影，方差却满足有限尺度双边界

\[
\frac1{1+(B^2-1)/N}
\le\mathbb EQ_L^2
\le\frac{2NC_3}{\kappa b^2A^2M}.
\tag{9.25}
\]

对 \(h\in C_b^2\)，新弱插入式为

\[
\begin{aligned}
|\mathbb E[T h(Z)]-\mathbb Eh'(Z)|
\le{}&C_\psi\left(N^{-1/2}+
\sqrt{\chi_{\lfloor L\rfloor}/L^3}\right)\|h'\|_\infty\\
&+\left(B/N+bC_3/A\right)\|h''\|_\infty.
\end{aligned}
\tag{9.26}
\]

这里保留了实际重复次数 \(K_x\) 的 \(\mathbb EK_x^2\)，没有把重复自旋当作新的独立自旋。局部系数涨落由 FKG 的有界函数振荡比较及 CR08 的平移包络控制。

若 \(N/B^2\to q\in(0,\infty)\)，误差为 \(O(\sqrt{\chi/L^3})\le O(L^{-1/2})\)，无需假设这个比值本身的收敛速度。沿任意 \(X_L\Rightarrow X_\infty\) 子列，旧 RQ 通道给出

\[
Z_L\Rightarrow Z_\infty=X_\infty+q^{-1/2}G_0,
\]

其中 \(G_0\) 为独立标准 Gaussian。设其正光滑密度为 \(p_q\)，\(s_q=-p_q'/p_q\)，则任何联合子子列极限满足

\[
\mathbb E[Q_\infty\mid Z_\infty]=s_q(Z_\infty),\qquad
\frac q{1+q}\le\int s_q^2p_q\le q.
\tag{9.27}
\]

此处精确结论是条件均值等于 score。现有证明没有排除 \(Q_\infty\) 在给定 \(Z_\infty\) 后仍有额外涨落，因此没有证明 \(Q_\infty=s_q(Z_\infty)\) 或强 score 收敛。

## 7. 哪些结论确实使用同一份观测

| 实际记录 | 可同时使用的本批结论 | 必须保留的条件 |
| --- | --- | --- |
| 固定 \([R,bR]\) 的共同多项式位置分布，记录位置和回答 | SC09 任意小尺度距离与 Fisher 信息；LE09 通用残差预算 | 位置分布不随未知尺度变化；查询数达原生量级的大常数倍 |
| RQ08 整体场重建用的多项式位置分布，例如 \(N=\lceil L^{5/3}\log(2+L)\rceil\) | strong \(\mathcal S'\) 与混合矩重建；同一记录的局部残差条件均值依概率消失 | 整体场重建需 \(n_*/N\to0\)；残差消失还需 \(\mathbb E\tau=o(L^3)\)，本处由 \(N=o(L^3)\) 保证 |
| 固定已知正源的优化分布 \(a_x/B\)，保留标量读数 | QZ09 标量 Lee–Yang 与零点输运；紧支参考源上的 LE09 弱 score 接口 | 分布依赖已知源和尺度；不是 SC 的共同未知尺度记录 |

上述 LE 残差预算及 QZ Lee–Yang 结论在原零源律下使用；SC 比较的是同一记录在各真实磁倾斜下的分布。共享记录不会把零源 DLR 残差命题自动推广到任意磁倾斜。

因此在紧支固定参考源上，QZ 与 LE 的标量结论能够合并：同一个有限整数读数保持 Lee–Yang 性，且其接触投影满足 (9.26)，临界查询极限符合 (9.20) 和 (9.27)。目前没有证明一个共同未知尺度记录同时具备上述所有性质。

## 8. 固定纯幂与全序列唯一性还缺哪一步

对中心固定的高斯块写 \(t=\log L\)、\(k(t)=D\log A_c(L)\)。PR08 的归约结合 SC09 的实中心误差控制给出

\[
s_c(t)=3-k(t)+\tfrac12k'(t)+r(t),
\qquad r(t)=O(e^{-c_0 e^{2t}}),\quad c_0>0.
\tag{9.28}
\]

对候选块幅度指数 \(\kappa_*=3-\Delta_\sigma\)，相应精确积分关系为

\[
\begin{aligned}
&\log\frac{A_c(e^T)}{e^{\kappa_*T}}
-\log\frac{A_c(e^{T_0})}{e^{\kappa_*T_0}}\\
&\quad=-\int_{T_0}^T[s_c(t)-(3-\kappa_*)]dt
+\tfrac12[k(T)-k(T_0)]+\int_{T_0}^Tr(t)dt.
\end{aligned}
\tag{9.29}
\]

在已有的 \(k,k'\) 一致界下，PR08 的论证将有限正幅度极限归约为居中有符号原函数的收敛；证明必须处理 (9.29) 中的端点项。SC09 使 \(s_c\) 及足够晚的有限记录 \(j\) 每点为正，且两者误差可求和，**但尚未使居中积分成为 Cauchy**。

本批对既有 TP05 振荡协方差例进行了一个新的假设检验：取其 \(\alpha=3/4\)，正且正定的比较协方差不仅符合旧输入，也满足新用的全比例界 \(H(M)/H(L)\le C(M/L)^2\)。因此它通过本批谱小球、速度下界和重叠结论的两点层面，而纯幂幅度仍有非恒定周期因子。这不是原模型反例；它说明现有这些两点正性、正定性与谱控制，仍不足以推出所需的有符号抵消。

RD09 的方程 (9.14) 则把可尝试的原模型新增输入具体化为源响应测度 \(\Omega_t\) 的约束。需要能够排除它持续向零集中，或控制它随尺度的偏差累计；目前的正性、总质量守恒和 Lipschitz 正则性尚未提供这样的稳定性。QZ 的可逆采样极限与 LE 的弱 score 同样没有选择原来的 \(X_\infty\)。

后续优先投入据此调整为两个相联方向：从实际正源导数中寻找 (9.14) 的尺度一致 resolvent 亏损或更强的分布控制；将真实 DLR 接触插入与相邻尺度的带符号差值结合，寻求能约束 (9.29) 的累计项。任何相应主张都需要新增原模型估计，不能把已证明的有限记录可辨识性改写为全序列极限唯一性。

## 9. 来源、审查、失败记录与接续方式

本批起始从 main 的完整递归树固定到 `2b63a3ed6ada2947a7ee7d42574695effad34a52`，树未截断。相对上一批回执，有 756 个非树路径变化；本 unit 和 AGENTS.md 均无变化。其他 unit 仅按需要读取，并保持同等研究地位。后续提交前会再次检查并保留全部并发变化；实际提交与复核记录见本批发布回执。

重要来源边界如下。

- SC 采用的全比例输入经 PR08 的小域 Fourier 修复使用 Aizenman–Duminil-Copin；没有照抄原文中不适合一般横向质量的归一化或错误尺度前因子。Ding–Song–Sun 用于任意实外场的逐项截断相关上界，不是未经证明的协方差矩阵序。
- RD 使用 Ruelle 的多变量 Lee–Yang 结构。root 独审另外重建了所需单位圆盘 Asano 特例，避免仅依赖 OCR 丢失的符号。原文截图工具只返回占位文本，没有声称完成图像阅读。
- QZ 采用经典 Jensen 实根工具的明确范围，保留原证明及文献链接。公开来源记录只保存身份、范围和检索元数据，不复制完整论文。
- LE 的标量 DLR 结构、正白噪声方差及前序白噪声成果来自 3.3.2 的完整源稿；3.3.3 的向量稿用于核对重合范围。通用查询预算与有限接触投影为本批新增。只读了前缀的其他文稿不作为定理前提。

审查修订共有一处实质量词收紧及四处纯排版修复。QZ 的紧支源从任意非负光滑函数改为本 unit 已固定、在单位立方体正下界的参考源，使所有 \(L\ge2\) 的归一化确实非零；其核心标量结论不变。SC 补三个 TeX 反斜线；LE 将一个控制字符改为字面 `\frac`。最终审查均绑定修改后的主稿字节身份。

明确保留的失败或未完成提升包括：纯幂的居中累计抵消；\(\Omega_t\) 的统一离零质量；归一化根序由裸根正性自动推出；对趋零首根直接使用绝对误差得到相对误差；全有符号 Lee–Yang 无零分支的凸性；Poisson 化保持全局 Lee–Yang；稀疏记录的小残差条件均值推出整个条件律独立；弱 score 的条件均值识别升级为强 score 收敛；将两种不同位置分布拼成一个共同未知尺度实验。最后几项已有具体失败机制或证明边界，不作为待默认成立的捷径。

本批所有数学检查都是解析推导。**新数学程序执行数为零，旧 checker 重跑数为零。** 源文件字节、LF、SHA256、Git blob、链接及发布读回校验属于可追溯性检查，未计入数学独立验证。

接续入口：先读本报告第 8 节，再读 [SC09](../work/scale-cancellation-batch-09.md) 的源差值和共同记录部分、[RD09](../work/root-dilation-batch-09.md) 的全根速度与 (RD31)，按需要接入 [LE09](../work/local-equation-batch-09.md) 的实际接触插入。完整尝试与来源范围见 [批次记录](../msg/batch-09-attempts-and-source-intake.md)、四份作者日志、四份审查及 [来源账本](../input/batch-09-source-ledger.json)。
