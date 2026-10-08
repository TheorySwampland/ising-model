# Ising 3.3.8：第四批研究报告

日期：2026-10-09，Asia/Shanghai；研究时段为 2026-10-08 UTC。

**本批在原模型中建立了真正跨物理尺度的四阶缺陷估计，并将其推广到有符号 Schwartz 探针、联合尺度轨迹和强拓扑场极限。完整题面的联合命题仍未证明，也未被严格否定。** 另两项原模型结果分别加强了接触质量中的边界几何部分，以及两种物理源实验在不同终端网格上的信息比较。固定纯幂振幅、非高斯缺陷的正下界和全序列场律唯一性仍是未解项。

[完整题面](../input/problem.md)、[ENTRY.md](../ENTRY.md) 和 [input/README.md](../input/README.md) 已再次完整阅读。目标始终是规定的三维临界自由、零外场、单位最近邻耦合 Ising 状态；固定存在的 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c>0\)，全部实网格 \(a\downarrow0\)，\(\mathcal S'\) 强拓扑中的全序列依分布收敛及全部固定实 Schwartz 混合矩收敛，非高斯性、完整 OS 公理及聚类、离对角光滑相关核和 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及包括特殊共形变换的完整 Möbius 协变。

## 1. 沿用原参考归一化

令 \(L=a^{-1}\)，沿用已经固定的非负紧支撑光滑参考源 \(\psi\)，其在单位立方体上至少为一：
\[
 M_L(f)=\sum_{x\in\mathbb Z^3}\sigma_x f(x/L),\qquad
 \Gamma_L^2=E M_L(\psi)^2,\qquad
 X_L(f)=\Gamma_L^{-1}M_L(f).
 \tag{B4.1}
\]
此前已经证明
\[
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 \operatorname{Var}X_L(|f|)\le C_f,
\]
及所有预定有限阶数的参考归一化、源剖面和物理尺度导数预算。这些输入允许全部充分大的实数 \(L\)，未假设临界指数或正则变化。[已审的尺度包络与导数证明](../work/fk-transport-batch-02.md)

现在选择一个观察探针
\[
 g(u)=e^{-|u|^2},\qquad
 \delta_L=-\kappa_4(X_L(g)),\qquad
 v_L=E X_L(g)^2.
 \tag{B4.2}
\]
这里 \(0<c_g\le v_L\le C_g\)，但一般 \(v_L\ne1\)。参考归一化仍是 B4.1，未改为每个高斯探针各自方差归一化。本报告的 \(\delta_L\) 对应 RF 证明中的 \(\Delta(L)\)，与缩放维数 \(\Delta_\sigma\) 无关。

## 2. 原四点正测度给出的跨尺度控制

### 2.1 原态的正 Laplace 结构

零场铁磁 Ising 四点不等式给出
\[
 W(x_1,x_2,x_3,x_4)=-U_4(x_1,x_2,x_3,x_4)\ge0.
\]
四个位置允许重合；重合型 \(4,31,22,211\) 的值分别为
\(2,2G_{ab},2G_{ab}^2,2G_{ab}G_{ac}\)。这里使用的是经典四点符号，主来源为 Aizenman–Duminil-Copin 的 [随机流恒等式 (3.6)–(3.11)](https://arxiv.org/html/1912.07973v4#S3.SS2)，没有使用该文四维衰减结论。

因此
\[
 K(L):=-\kappa_4(M_L(g))
 =\sum_{\boldsymbol x}W(\boldsymbol x)
   e^{-R(\boldsymbol x)/L^2},\qquad
 R(\boldsymbol x)=\sum_{i=1}^4|x_i|^2
 \tag{B4.3}
\]
是逆平方尺度 \(L^{-2}\) 的一个固定正测度 Laplace 变换。所有固定尺度上的求和及有限次导数均绝对收敛，且 \(K(L)\ge2\)、\(0<\delta_L\le C\)。

对 \(1<b<B\)，设
\[
 \vartheta=\frac{b^{-2}-B^{-2}}{1-B^{-2}}\in(0,1).
\]
直接对同一个四位置正测度使用 Hölder，得到
\[
 K(L)\le K(bL)\le K(L)^\vartheta K(BL)^{1-\vartheta}.
\]
用已有的固定比例参考方差界归一化后，
\[
 \boxed{c_b\delta_L\le\delta_{bL}
               \le C_{b,B}\delta_L^\vartheta.}
 \tag{B4.4}
\]
这比较两个不同的真实观察尺度，不需要任何辅助网格之间的包含关系。特别是，对每个固定 \(b>0\)，
\[
 \delta_{L_n}\to0
 \quad\Longleftrightarrow\quad
 \delta_{bL_n}\to0.
 \tag{B4.5}
\]
归一化后的 \(\delta_L\) 没有被证明单调。

### 2.2 小缺陷也抑制全部固定阶物理响应

将 B4.3 的正权归一化为概率 \(\nu_L\)，记 \(T=R/L^2\)。一个保留原参考归一化的精确恒等式是
\[
 E_{\nu_L}e^{T/2}
 =\frac{K(\sqrt2L)}{K(L)}
 \le\frac{C_*}{\delta_L}.
\]
将尾积分在 \(2\log(C_*/\delta_L)\) 处分开，得到
\[
 E_{\nu_L}T^j
 \le C_j\left[1+\log\frac{C_*}{\delta_L}\right]^j.
\]
再对高斯权与参考归一化分别求导，得到本批的主要原态响应界：
\[
 \boxed{
 \left|\partial_{\log L}^{\,j}\delta_L\right|
 \le C_j\delta_L
       \left[1+\log\frac{C_*}{\delta_L}\right]^j,
 \qquad j=0,1,\ldots\ \text{固定}.}
 \tag{B4.6}
\]
粗略指数矩上界会丢失右边的 \(\delta_L\)，因此这里的对数尾分割是实际增加的估计。

一阶界给出 Osgood 型控制。令 \(y(t)=\log(H/\delta_{e^t})\ge1\)，则 \(|y'|\le Cy\)。于是对每个紧区间 \(I\subset\mathbb R\)，
\[
 \delta_{L_n}\to0
 \quad\Longrightarrow\quad
 \sup_{t\in I}
 \left|\partial_t^{\,j}\delta_{L_ne^t}\right|\to0
 \quad\text{对每个固定 }j.
 \tag{B4.7}
\]
其结论是固定长度物理对数尺度区间上的传播，未给出无限尺度轴上的可求和衰减。[完整 RF 证明及失效范围](../work/retained-joint-flow-batch-04.md)

### 2.3 转移到保留预测源与随机方差的联合量

对原网格
\[
 \Sigma_r=\{x:\text{至少一个坐标属于 }r\mathbb Z\},\qquad
 \mathcal F_r=\sigma(\sigma|_{\Sigma_r}),
\]
定义
\[
 P=E[X_L(g)\mid\mathcal F_r],\quad
 Q=\operatorname{Var}(X_L(g)\mid\mathcal F_r),\quad D=v_L-Q.
\]
由于探针为正，逐项协方差比较给出 \(0\le Q\le v_L\)，全方差给出 \(EP^2=ED\)。新的保留联合泛函是
\[
 \mathcal J(L,r)=6E(P^2D)-EP^4-3ED^2.
 \tag{B4.8}
\]
它正是保持随机 \(Q\) 的条件高斯化变量 \(P+\sqrt Q\,Z\) 的负四阶累积量。已有胞三、四阶误差和本批的精确展开给出
\[
 \boxed{|\mathcal J(L,r)-\delta_L|
      \le C\varepsilon_{L,r},\qquad
 \varepsilon_{L,r}
 =\left(\frac{\chi_r}{\chi_{\lfloor L\rfloor}}\right)^{3/2}
       (r/L)^{3/2}.}
 \tag{B4.9}
\]
在两个端点任取合法网格 \(r\le\lfloor L\rfloor\)、\(s\le\lfloor bL\rfloor\)，B4.4 与 B4.9 给出二者正部的上下比较，准确的误差和正部写法见 RF27。两网格可以不嵌套。

在一个紧物理尺度区间内固定网格，\(\mathcal J-\delta\) 的全部固定阶导数仍为 \(O(\varepsilon)\)。因此当 \(\delta_{L_n}\to0\) 且 \(r_n=o(L_n)\) 时，\(\mathcal J(L_ne^t,r_n)\) 的全部固定阶导数在区间上一致趋零。结论约束 B4.8 的有符号组合；\(P^2D,P^4,D^2\) 各项分别的变化及随机 \(Q\) 的集中仍待估计。

## 3. 从一个正探针推广到有符号场和整段尺度律

### 3.1 正源包络下的全实频率比较

取原自旋场上的固定实 \(\ell^1\) 源
\[
 F=\sum_xa_x\sigma_x,\qquad H=\sum_xh_x\sigma_x,\qquad
 h_x\ge|a_x|,\qquad \epsilon=-\kappa_4(H).
\]
本批证明存在普适常数 \(C\)，使
\[
 \boxed{\left|Ee^{itF}
  -\exp\!\left(-\tfrac12t^2\operatorname{Var}F\right)\right|
       \le C t^4\epsilon,\qquad t\in\mathbb R.}
 \tag{B4.10}
\]

证明在每个固定源上先做有限自由盒、临界无限体积及 \(\ell^1\) 截断极限。正源的 Lee–Yang 配对 Hadamard 乘积给出
\[
 |\kappa_{2n}(H)|
 \le\frac{(2n)!}{n}\left(\frac{\epsilon}{12}\right)^{n/2},
 \qquad n\ge2.
\]
固定 \(\ell^1\) 自旋源有界，其矩母函数的整个函数阶至多为一，因此在这个固定源乘积里没有遗漏二次 Gaussian 因子；尺度极限里的 Gaussian 因子另行处理。原零点自由输入直接核对于 [Srivastava–Szegedy，Theorem 2](https://arxiv.org/html/1407.5991v1)。

对有符号 \(F=F_+-F_-\)，将
\(\kappa_{2n}(F_++uF_-)\) 作为 \(u\) 的次数不超过 \(2n\) 的多项式。在 \([0,1]\) 的节点都由 \(H\) 控制，然后用 Lagrange 插值延到 \(u=-1\)。系数范数至多 \(12^{2n}\)，从而
\[
 |\kappa_{2n}(F)|
 \le 12^{2n}\frac{(2n)!}{n}
           \left(\frac{\epsilon}{12}\right)^{n/2}.
\]
这给出足够大的解析圆盘；圆盘外以特征函数的绝对值上界补齐，得到全部实 \(t\) 的 B4.10。证明未把 Lee–Yang 直接用于有符号源，也未使用六阶或更高阶的有符号张量正性。

同一个正包络控制有限个源时，极化及矩的分拆公式给出全部固定混合矩与匹配 Gaussian Wick 矩的 \(O(\epsilon)\) 差。协方差精确匹配，奇数阶矩为零。

### 3.2 高斯多项式和任意 Schwartz 源

设
\[
 \Lambda_L=1+\log(C_*/\delta_L).
\]
对 \(h_K(u)=(1+|u|^2)^K g(u)\)，B4.6 的正四点矩预算给出
\[
 -\kappa_4(X_L(h_K))\le C_K\delta_L\Lambda_L^{4K}.
 \tag{B4.11}
\]
因此高斯多项式包络下的有符号源和固定阶尺度导数均得到显式的 \(\delta_L\) 乘对数幂控制。

任意 Schwartz 函数未必被某个高斯多项式全空间控制。为覆盖题面的全部实 Schwartz 源，证明另外在半径 \(2M\) 内截断：截断包络的四阶缺陷至多 \(Ce^{16M^2}\delta_L\)，尾部用更高 Schwartz 半范数得到 \(O(M^{-2N})\)。选择
\[
 M^2=(\Lambda_L-1)/32
\]
后，内部误差为 \(O(\sqrt{\delta_L})\)，尾部给出任意预定逆对数幂。

具体地，构造一个公共平稳 Gaussian 格点场 \(\eta_x\)，协方差是原态的 \(G(x-y)\)，并对全部源和全部尺度共用它：
\[
 Z_L(f)=\Gamma_L^{-1}\sum_xf(x/L)\eta_x.
\]
它精确匹配 \(X_L\) 的全部跨源、跨尺度二点函数。对固定 \(f_1,\ldots,f_m\in\mathcal S(\mathbb R^3)\) 和任意 \(N\)，
\[
 \left|E\prod_{i=1}^mX_L(f_i)
       -E\prod_{i=1}^mZ_L(f_i)\right|
 \le C_{f,m,N}\Lambda_L^{-N},
 \tag{B4.12}
\]
\[
 \left|Ee^{i\sum_it_iX_L(f_i)}
       -Ee^{i\sum_it_iZ_L(f_i)}\right|
 \le C_{f,N}(\|t\|_1+\|t\|_1^4)\Lambda_L^{-N}.
 \tag{B4.13}
\]
常数在指定 Schwartz 有界集上一致，未声称在整个 Schwartz 空间上一致。每个尺度重新独立抽取一个 Gaussian 场会破坏跨尺度协方差，证明不作这种重抽。

### 3.3 物理路径和强拓扑的含义

对紧区间 \(I\)、有限组探针和固定 \(K\)，把原场写在公共锚点 \(R\) 上：
\[
 X_{Re^t}(f)=X_R\!\left(
   \frac{\Gamma_R}{\Gamma_{Re^t}}f(e^{-t}\,\cdot)\right).
 \tag{B4.14}
\]
括号内函数及全部固定阶导数构成统一的 Schwartz 有界族。B4.12–B4.13 因而覆盖联合时间、联合源和有限阶导数记录。

若 \(\delta_{R_n}\to0\)，则在
\(C^K(I;\mathbb R^m)\) 中，
\[
 d_{\rm BL}\!\left(
 \operatorname{Law}(X_{R_ne^t}(f_i))_{t\in I,i},
 \operatorname{Law}(Z_{R_ne^t}(f_i))_{t\in I,i}
             \right)\longrightarrow0.
 \tag{B4.15}
\]
这里未宣称整个路径度量的定量收敛率。对路径导数的联合律，直接把 B4.14 的导数源代入 B4.13；特征函数对时间的导数与路径导数的特征函数是不同的量。独立审稿对此作了明确区分。

统一源半范数预算还能通过谐振子 Hilbert 尺度得到共同紧性：若方差由 \(\|A^m f\|_2^2\) 控制，取 \(n>m+3/2\)，则负 \(n\) 阶范数的二阶矩一致有界；向更弱一阶 Hilbert 空间的紧嵌入给出 \(\mathcal S'\) 强拓扑的紧集。因此，沿任意满足 \(\delta_{L_n}\to0\) 的序列取得的强 \(\mathcal S'\) 场极限都是中心 Gaussian 场，全部固定 Schwartz 混合矩是其 Wick 值。[完整 GD 证明](../work/gaussian-defect-transfer-batch-04.md)

一个直接推论是：对任何已经取得的参考归一化场极限，统一高阶矩给出第四矩的连续传递。该极限为 Gaussian 当且仅当其 \(g\) 探针四阶缺陷为零。正缺陷立即给出非高斯见证；零缺陷通过 B4.12–B4.13 排除隐藏在其他有符号探针中的非高斯性。这个判别没有证明任何一个分支实际出现，也没有选定各子序列的协方差。

## 4. 边界几何部分具有更强的正性和原 FK 下界

沿用原 Edwards–Sokal 联合律，在一个胞
\(C_r=\{1,\ldots,r-1\}^3\) 内，给定实际网格边界 \(\tau\)。令
\[
 b_x=\sigma_x\mathbf1_{\{x\leftrightarrow\partial C_r\}}.
\]
此前已将条件协方差分解为内簇颜色贡献和边界几何贡献。本批继续对全部自旋条件化，得到
\[
 \boxed{Q^\tau=K^\tau+B^\tau+H^\tau,}
 \tag{B4.16}
\]
三个核分别为内簇颜色协方差、给定全部自旋后的独立边硬币协方差，以及硬币平均后的自旋响应协方差。三者都同时正半定且逐项非负，适用于任意混合边界符号。

关键新增事实是
\[
 \beta_x(\sigma)
 =\sigma_x\,P_\omega(x\leftrightarrow\partial C_r\mid\sigma)
\]
关于每个自旋坐标单调增加。若 \(\sigma_x=+1\)，增加自旋只扩大可连通的正自旋子图；若 \(\sigma_x=-1\)，负子图缩小且前置负号反转变化；翻转 \(x\) 自身时值从非正变为非负。实际混合边界 Ising 法则仍满足 FKG，因此 \(H^\tau\) 逐项非负。\(B^\tau\) 的同号位置由条件独立硬币的正关联控制，异号位置则使用互不相交的硬币族。

进一步投影到各独立边硬币的一阶正交分量，给出几何方差的下界。设
\[
 p=1-e^{-2\beta_c},\qquad
 \pi_c=P(\sigma_0=\sigma_{e_1})=(1+G(e_1))/2,
\]
\[
 A_r(u)=E_\phi[|K(u)|;K(u)\subset C_r].
\]
这里 \(A_r(u)\) 是原无限体积 FK 簇完全留在胞内的质量行和。令 \(g_r\) 为周期胞体积 \(r^3\) 归一化后的边界几何方差质量，则
\[
 \boxed{
 g_r\ge\frac{p}{4(1-p)\pi_c}\frac1{r^3}
   \sum_{\{u,v\}\in\partial_EC_r}A_r(u)^2.}
 \tag{B4.17}
\]
边界边的重数保留。系数来自一个精确 pivotal 恒等式：边硬币闭合提供 \(1-p\)，尚未观察的内簇与边界簇颜色相同的概率为 \(1/2\)，随后作带同号事件的 Cauchy–Schwarz。

有限能量已给出
\[
 g_r\ge
 \frac{3p(1-p)^{11}}{2\pi_c}\frac{(r-1)^2}{r^3}>0.
\]
这一直接推论仅为 \(r^{-1}\) 量级，尚无临界质量增长。B4.17 的价值是把另一条接触质量路线落实到原观察法则下具体的边界内簇质量平方和。把它换成自由胞磁化率会改变法则，尚无这样的比较定理。[完整 CL 证明](../work/contact-localization-batch-04.md)

原先的质量加权逃逸量
\[
 \mathcal E(R,T)=E_\phi[|K(0)\cap B_R|;K(0)\not\subset B_T]
\]
仍然未受临界控制。对 \(T\) 作对数平均恰好转为簇半径的质量加权对数矩；几乎处处簇有限不能保证这个矩一致有限。这个失败及与真实物理曲率的参数区别已保存。

## 5. 两个真实物理源实验在不同终端网格上的信息桥

对同一原自旋空间上的实 \(\ell^1\) 场 \(b,c\)，定义
\[
 \mu_b\propto e^{F_b}\mu_0,\qquad
 \nu=\mu_c,\qquad W=F_c-F_b.
\]
记它们在网格 \(\mathcal F_r\) 上的相对熵为
\(I_r=D(\nu_r\Vert\mu_{b,r})\)。对 \(r\mid s\)，定义终态法则下的创新方差
\[
 B_{r,s}^\nu(W)
 =E_\nu\operatorname{Var}_\nu
   (E_\nu[W\mid\mathcal F_r]\mid\mathcal F_s).
\]
对胞预算
\[
 S_j(w)=\sum_C\left(\chi_j\sum_{x\in C}w_x^2\right)^{3/2},
\]
本批证明
\[
 \boxed{
 \left|I_r-I_s-\tfrac12B_{r,s}^\nu(W)\right|
 \le\tfrac23(S_r+S_s)\le\tfrac43S_s.}
 \tag{B4.18}
\]
基准场 \(b\) 可有任意符号和大小；常数仍由源差的胞预算控制。证明使用已审的 [Ding–Song–Sun 任意实外场胞协方差界](https://arxiv.org/html/2107.09243v3) 和终态端点的三阶压力展开。所有条件期望与创新都在同一个 \(\nu\) 下，不能替换为零场平均。

若两个实验来自真实物理源
\[
 F_b=\theta X_L(f),\qquad F_c=\theta X_{L'}(f),\qquad
 L,L'\in[R,BR],\quad r\mid s\le\lfloor R\rfloor,
\]
则 B4.18 的误差至多
\[
 C_{f,\psi,B}|\theta|^3|\log(L'/L)|^3
 \left(\frac{\chi_s}{\chi_{\lfloor R\rfloor}}\right)^{3/2}
 (s/R)^{3/2}.
 \tag{B4.19}
\]
这是两端物理尺度、不同终端网格的真实实验比较。任意有限整除链的熵损失与终态创新方差都在端点望远镜相加，因此不支付层数因子。还得到物理参数 Fisher 信息的网格损失恒等式，以及保留终态网格分布、按基准条件律重建自旋的明确恢复核。[完整 SS 证明](../work/scale-source-response-batch-04.md)

对物理尺度求导后，仍留下
\[
 \partial_\tau(\mathscr I_r-\mathscr I_s)
 =\theta\operatorname{Cov}_{\mu_\tau^\theta}
      (Y_\tau,K_r^0-K_s^0),
 \qquad Y_\tau=\partial_\tau X_{e^\tau}(f).
 \tag{B4.20}
\]
这个有符号协方差尚无耗散符号。信息损失在观察变粗时非负，不能据此推得沿物理尺度收缩。本节相对熵定义在同一个自旋空间上；两个未加源分布场在不同晶格网格上的推前法则可能存在支持奇异，不能等同于 B4.18。

## 6. 与固定纯幂和全序列目标之间还差什么

题目要求的场与 B4.1 的关系是
\[
 \Phi_{1/L}(f)=c\,\Gamma_LL^{-(3-\Delta_\sigma)}X_L(f).
\]
因此，参考归一化下的紧性、跨尺度一致性甚至高斯分支判别，都未替代固定纯幂振幅问题。至少仍须证明
\[
 \Gamma_L=A_\psi L^{3-\Delta_\sigma}(1+o(1)),
 \quad A_\psi\in(0,\infty),\quad\Delta_\sigma\in(1/2,1),
 \tag{B4.21}
\]
并确定相应的两点核形状和归一化常数。

此前的正卷积接触恢复已将真实对数尺度曲率与保留曲率之差控制到带一个对数权的可积误差。这里必须选择满足该误差可积条件的网格日程：例如任取固定 \(p>0\)，在充分大 \(L\) 时取 \(r(L)=\max\{2,\lfloor L/(\log L)^p\rfloor\}\)，并在旧估计中选固定余项阶数 \(N\) 使 \(pN>2\)。曲率先在固定 \(r\) 下定义，再代入 \(r(L)\)；没有对取整网格求导。对这种日程，一个仍未证明的充分条件是
\[
 \int^\infty(1+t)
       |\widehat{\mathcal C}^{\,\mathrm{conv}}_{e^t,r(e^t)}|\,dt
 <\infty.
 \tag{B4.22}
\]
两次积分能据此固定参考振幅；指数落在题目区间仍需额外证明。加权绝对可积只是充分条件，也可以寻求足够的有符号积分抵消。新证明 B4.6 控制四阶缺陷的响应，尚未控制这个二点参考曲率。[既有归约与准确量词](../work/curvature-batch-02.md)

本批的正 Laplace 结构同样不能单独关闭正缺陷分支。在明确的正测度比较例中，
\[
 d\mu(u)=u^{\alpha-1}[1+\eta\cos(\omega\log u)]\,du,
 \quad\alpha>0,\quad0<\eta<1,
\]
其 Laplace 变换乘 \(a^\alpha\) 后仍可具有非恒定的对数周期振荡。该例只是检验“正性、固定比例界、导数有界”的逻辑强度，不是三维 Ising 反例。要证明全序列唯一性，必须进一步控制真实原态保留律或其协方差、累积量在正缺陷区域的长期漂移。

当前按证据排序的后续估计是：

1. 继续在接触恢复后的真实二点尺度曲率中寻找抵消，目标是 B4.22 或能完成两次积分的有符号替代界。
2. 利用 B4.17 的原边界质量平方和及内部边 pivotal 项，研究接触质量相对原磁化率的增长；同时保留原 FK 质量加权逃逸事件。
3. 研究 B4.8 的整体联合响应或 B4.20 的有符号协方差，寻找正缺陷区域的漂移控制。非高斯目标需要对 \(\delta_L\) 建立稳定正下界；本批未证明这一点。
4. 在固定归一化与场律选择闭合后，再处理连续旋转、完整 OS 与聚类、离对角正则性和特殊共形协变。目前这些完整结论仍没有由本批估计推出。

## 7. 范围核对、复核和可复现证据

本批来源 intake 固定在远程提交
\(3a3508a4335e81173eb42b3517cce6b2e4fddad2\)。其他 unit 只读，采用范围逐项记录。unit 3.3.4 的源先验定位依赖其 H-envelope 和 source+vacuum 首分离标记法则，未作为原单副本 FK 质量逃逸界使用。unit 3.3.7 的热浴时间响应与完整图比较例，也没有变成物理膨胀的耗散定理。

unit 3.3.6 新读的六阶符号材料与本 unit 旧反例并无冲突：经典逐位置六阶 Ursell 非负与两个有符号方向标签组成的矩阵正半定是不同命题。本批没有采用未取得完整主源的一般高阶符号证明，也没有重跑旧扫描。新增有限例显示，单个有符号源可以 \(\kappa_4(F)=0\) 但 \(\kappa_6(F)\ne0\)；B4.10 必须用正包络的四阶缺陷，不能换成该有符号源自身的缺陷。

四篇新证明均有完整非作者复核：

| 证明 | 新增结论 | 完整复核 |
| --- | --- | --- |
| [RF](../work/retained-joint-flow-batch-04.md) | 正四点物理流、全部固定导数及不同网格联合量比较 | [RF 审稿](../msg/review-retained-joint-flow-batch-04.md) |
| [GD](../work/gaussian-defect-transfer-batch-04.md) | 正包络到有符号 Schwartz、路径律与强拓扑 Gaussian 分支 | [GD 审稿](../msg/review-gaussian-defect-transfer-batch-04.md) |
| [CL](../work/contact-localization-batch-04.md) | 三个同时正半定且逐项非负的核、原 pivotal/边界质量下界 | [CL 审稿](../msg/review-contact-localization-batch-04.md) |
| [SS](../work/scale-source-response-batch-04.md) | 两种实际源实验的终端网格熵与 Fisher 信息桥 | [SS 审稿](../msg/review-scale-source-response-batch-04.md) |

审稿披露了前置结果作者交叉参与的范围：RF 的新推导由非作者完整复核；GD 审稿人虽是 RF/FT 前置结果的作者，并未参与 GD 的新推导。这里的独立性指团队内部非作者推导核对，不是外部同行认证。CL 全文审稿后仅修复一个 \(\mid\) 排版反斜杠，审稿另记录了逐字反向还原旧稿哈希的核对，没有数学变更。

| 新 checker | 精确断言数 | 校准范围 |
| --- | ---: | --- |
| [retained joint flow](../check/check_retained_joint_flow.py) | 301 | 四点正变换、导数多项式及归一化/协方差范围例 |
| [Gaussian defect transfer](../check/check_gaussian_defect_transfer.py) | 504 | 插值常数、混合累积量极化及有符号零四阶反例 |
| [geometry pivotal](../check/check_geometry_pivotal.py) | 5,824 | 混合边界三核正性、硬币投影、pivotal 系数和边界质量 |
| [scale source information](../check/check_scale_source_information.py) | 249 | 换基准似然、形式素数对数熵恒等式及终态创新望远镜 |
| **合计** | **6,878** | 有限模型的代数校准 |

SS 另有三条明确标注的浮点桥界读数，未计入精确断言总数。所有程序按仓库约定使用 uv run python；已通过且复核未发现新风险的检查没有重复运行。这些有限计算未估计 \(\beta_c\) 或临界指数，普遍原模型结论来自正文解析证明。

[来源账本](../input/batch-04-source-ledger.json) 保存实际读取的提交、blob、SHA256、字节数、采用假设及冻结证明/审稿身份；[尝试与来源记录](../msg/batch-04-attempts-and-source-intake.md) 保存已停止的推理路线和具体原因；[计算说明](../check/README.md) 链接全部保存结果。最终报告另有 [范围复核](../msg/review-batch-04-report.md)。发布身份与实际远程父提交由后续发布回执绑定，研究稿不预填未知提交号。
