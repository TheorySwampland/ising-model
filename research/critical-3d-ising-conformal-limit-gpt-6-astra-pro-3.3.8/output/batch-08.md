# 第八批：原物理尺度信息、有限查询与临界移动根的相位稳定

Unit **Ising 3.3.8**。日期：2026-10-09 UTC。组织与汇编：**root / Lacia**。
研究分支：response08、capacity08、zeros08。

**完整联合命题仍未证明，也未被严格否定。** 本批推进了三项原模型估计：
真实磁源实验的物理尺度信息；有限原自旋查询的必要预算和定量保留；
临界归一化下移动零点测度及第一零点的格内相位误差。
其中固定纯幂的优先路线已得到一个精确接口：Gaussian 源的纯幂幅度
收敛，当且仅当有限真实查询实验中的一个中心化尺度信息积分收敛。
后一个收敛性尚未建立。

本批所有自旋均来自题面指定的无限体积、临界、零外场、自由态、
单位最近邻三维 Ising 模型。随机查询只增加与自旋及未知参数独立的
位置抽样；它不删边，不改变原相互作用，也不把观测到的自旋设为独立。
实际磁源实验始终是这个原态的真实可和源倾斜。

## 1. 主要结果与接续入口

| 结果 | 已支付的原模型结论 | 尚未支付的关键项 |
| --- | --- | --- |
| [PR：物理尺度信息](../work/physical-response-batch-08.md) | 精确尺度速度恒等式、幅度优化后仍正的累积 Fisher 信息、真实记录中的纯幂幅度积分充要判据 | 中心化积分的长期有符号抵消、固定指数和幅度 |
| [CR：自适应查询预算](../work/capacity-record-batch-08.md) | 任意参数无关、自适应、可停止的原自旋查询，其 KL 和 Fisher 信息由逐查询的原响应平方预算控制 | 固定临界查询倍数下的一般最优重建行为 |
| [RQ：有限随机查询保留](../work/random-query-reconstruction-batch-08.md) | 一份有限记录近似整个强 Schwartz 对偶场和全部固定混合矩；全实磁参数 KL 损失及同一条件核重建 | 被保留的原场自身的全序列极限选择 |
| [ZT：临界移动根相位稳定](../work/moving-zero-tail-batch-08.md) | 归一化根测度、固定非零窗口逐根及逃逸第一零点的可求和中心相位误差 | 固定中心下随物理尺度的移动根尾演化及非高斯正底 |

四份证明各有一份完整非作者复核。证明角色和版本见第 8 节，
实际失败路线见[总尝试记录](../msg/batch-08-attempts-and-source-intake.md)。
本报告汇编已冻结证明；它不增加独立数学认证的票数。

统一记
\[
 \chi_n=\sum_{\|x\|_\infty\le n}E_0[\sigma_0\sigma_x],
 \qquad n_*(L)=\frac{L^3}{\chi_{\lfloor L\rfloor}}.
\]
采用此前已经复核的原模型输入
\[
 c n^{4/3}\le\chi_n\le Cn^2,\qquad
 \Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},
 \qquad cL\le n_*(L)\le CL^{5/3}.
\]
\(\Gamma_L\) 始终由既定参考函数 \(\psi\) 的原方差定义。
这些是比较和辅助归一化；它们没有建立固定纯幂。
所有尺度结论按各命题的下界适用于实数 \(L\)，没有只在整数网格上
证明后直接宣称全实网格成立。

## 2. 从真实物理尺度速度到固定纯幂幅度

### 2.1 精确原模型速度与累积下界

为研究一个具体的必要幅度，定义
\[
 S_L=\sum_x e^{-|x|^2/L^2}\sigma_x,\qquad
 A(L)=\sqrt{E_0 S_L^2},\qquad Y_L=S_L/A(L).
\]
这个 Gaussian 源的 \(A(L)\) 是新的辅助记号，不替换题面的固定常数，
也不重定义既定 \(\Gamma_L\)。它满足 \(A^2\asymp\Gamma_L^2\)，
但二者的比值收敛并未在本批对任意参考函数证明。

令 \(t=\log L\)，
\[
 k(t)=\partial_t\log A(e^t),\qquad
 Z_L=\partial_{\log L}Y_L,\qquad s(t)=E_0Z_{e^t}^{\,2}.
\]
归一化的直接微分给出 \(E_0Y_LZ_L=0\)。
PR 从已复核的不同宽度 Gaussian 协方差恒等式出发，保留其混合
尺度导数的误差，得到
\[
 \boxed{s(t)=3-k(t)+\tfrac12 k'(t)+e(t),\qquad
 |e(t)|\le C e^{-c e^{2t}}.}
 \tag{B08.1}
\]
这里不是对一个点值误差形式上求导；所需混合导数由 TP 的原始
Poisson 公式支付。实际 \(k,k'\) 有界，且 \(0\le k\le3\)。

结合经原文和同伴修正证明核对的全比例二点比较，PR 得到
\[
 \frac12\log(M/L)-C
 \le\int_{\log L}^{\log M}s(t)\,dt
 \le\frac32\log(M/L)+C,\qquad M\ge L\ge2.
 \tag{B08.2}
\]
如果固定起点再令终点趋于无穷，既有 \(\chi_L\) 的绝对下界还给出
长期平均的上界 \(5/6\)，下界仍为 \(1/2\)。
这个 \(5/6\) 不能替换为每一个任意远端区间上的统一上界。
B08.2 是积分结论，不是每个尺度都有正下界。

### 2.2 磁场幅度优化后，尺度信息仍然保留

考虑真实两参数实验
\[
 d\mu_{t,\theta}
 =\frac{e^{\theta Y_{e^t}}}{E_0e^{\theta Y_{e^t}}}\,d\mu_0.
\]
对任意奇观测量 \(W\)，两份独立的原态样本和同时自旋翻转给出
\[
 \operatorname{Var}_{\mu_h}W
 \ge (E_0e^{S_h})^{-2}E_0W^2.
\]
对 \(Y,Z\) 的每个实线性组合应用此式，并用正源的原态次 Gaussian
界，得到真正的协方差矩阵下界
\[
 \operatorname{Cov}_{\mu_{t,\theta}}(Y,Z)
 \succeq e^{-\theta^2}
 \begin{pmatrix}1&0\\0&s(t)\end{pmatrix}.
 \tag{B08.3}
\]
这不是从逐项上界推断矩阵上界。

令 \(I\) 为该真实实验的 Fisher 二次型，允许幅度切向量自由调整，
\[
 J^{\rm full}(t,\theta)=\inf_a I^{\rm full}_{t,\theta}[(1,a)].
\]
原物理切向量是 \(\theta Z+aY\)，因此
\[
 \boxed{J^{\rm full}(t,\theta)\ge
          \theta^2e^{-\theta^2}s(t).}
 \tag{B08.4}
\]
PR 进一步证明，原真实网格和适当有限查询记录都只损失一个可和的
Fisher 预算。对固定非零有界 \(\theta\)，其长期尺度积分至少保留
\(\tfrac12\theta^2e^{-\theta^2}\) 的平均下界。
任意有界且远离零的 \(C^1\) 幅度路径也不能消除这一累积响应。

对固定足够大的比例 \(M/L\)，PR 还在同一观测空间和同一原态条件
重建核下证明实际源实验之间的 Hellinger、总变差和双向 KL 下界。
即使优化另一个端点的有界幅度，固定非零源仍保留区分能力。
这是同一个原自旋样本上的不同物理源实验；它与重新缩放后的场律
可以收敛完全相容。

### 2.3 纯幂幅度的精确充要积分

对任意候选 \(\kappa\)，B08.1 给出
\[
 \boxed{\frac{A(L)}{L^\kappa}\longrightarrow A_\infty\in(0,\infty)
 \iff
 \int_{t_0}^{T}[s(t)-(3-\kappa)]\,dt
 \text{ 有有限极限}.}
 \tag{B08.5}
\]
端点项 \(\tfrac12[k(T)-k(t_0)]\) 已保留。
正向由 \(k'\) 有界和幅度对数的 Cauchy 性推出 \(k\to\kappa\)；
反向解
\[
 b'-2b=-2F,\qquad b=\log A(e^t)-\kappa t,
\]
并用实际有界斜率排除 \(ce^{2t}\) 齐次解。所得
\[
 b(t)=2\int_t^\infty e^{-2(u-t)}F(u)\,du
\]
证明幅度收敛，且自动推出斜率收敛。没有额外假设一个未知有效指数
已经收敛。

题面的 \(\kappa=3-\Delta_\sigma\) 对应中心化量 \(s-\Delta_\sigma\)。
因此 B08.5 是固定纯幂问题的一个原模型必要测试。它没有选出
\(\Delta_\sigma\)，也不单独固定任意参考函数的幅度或整个二点核。

## 3. 把幅度测试保留在有限原自旋记录中

### 3.1 精确的零源 Schur 损失

对一个固定的真实记录 \(U\)，令残差矩阵为
\[
 E_0\operatorname{Cov}_0((Y,Z)\mid U)
 =\begin{pmatrix}a&b\\b&d\end{pmatrix}\succeq0.
\]
如果 \(a<1\)，其实际幅度优化后尺度信息满足
\[
 j_U(t):=\lim_{\theta\to0}\frac{J^U(t,\theta)}{\theta^2}
 =s(t)-d-\frac{b^2}{1-a},\qquad
 0\le s-j_U\le\frac{d}{1-a}.
 \tag{B08.6}
\]
项 \(b^2/(1-a)\) 是真实幅度回归的代价，不能略去。
零源极限在每个固定尺度先取；没有与无限尺度积分交换。

### 3.2 每个固定倍率区间只需有限查询

取 \(R_j=2^jR_0\)，\(R_0\ge2\)。在整个
\([R_j,2R_j]\) 中固定同一抽样分布
\[
 \pi_{R_j,x}=\frac{w(x/R_j)}{\sum_yw(y/R_j)},\qquad
 w(u)=(1+|u|^2)^{-s_0},\quad s_0>3/2.
\]
抽取
\[
 N_j=\left\lceil R_j^{5/3}(1+j)^p\right\rceil,\qquad p>1,
 \tag{B08.7}
\]
个独立位置，记录位置及其原自旋。重复位置可缓存，所以不同实际
查询数不超过 \(N_j\)。抽样法则不获知区间内未知的真实 \(L\) 或
\(\theta\)，也不随它们微分。

RQ 的配置条件风险矩阵与 PR 的 Gaussian 源导数包络给出
\[
 E_0\operatorname{Cov}_0((Y,Z)\mid U_j)
 \preceq C\varepsilon_j I_2,\qquad
 \varepsilon_j=\frac{n_*(R_j)}{N_j}
 \le C(1+j)^{-p}.
 \tag{B08.8}
\]
所有概率和条件协方差都包含这份独立位置随机性。该结论不是每一个
固定位置实现都有效，也不是把抽样自旋改为独立。

由 B08.6，
\(\int|s-j_{\rm fin}|dt<\infty\)，其中每个区间使用自己的固定记录。
因此得到本批面向固定纯幂的主要新接口：
\[
 \boxed{\frac{A(L)}{L^\kappa}\to A_\infty\in(0,\infty)
 \iff
 \lim_{T\to\infty}\int_{t_1}^{T}
       [j_{\rm fin}(t)-(3-\kappa)]\,dt
 \text{ 存在且有限}.}
 \tag{B08.9}
\]
这里 \(t_1\) 取在 \(C\varepsilon_j\le1/2\) 的固定初始截断之后。
每个区间只用 \(N_j=o(R_j^3)\) 个原自旋查询，位置分布具有
非紧支撑；“少于体积阶”是计数结论，并未把全部查询限制在盒内。
最终不完整区间和可数区间端点也已处理。

这个接口把精确振幅问题放到一个有限真实观测实验中，并没有降低
其中心化抵消要求。单纯证明 \(j_{\rm fin}\ge0\)、平均有界或正的
累积作用，都不能证明 B08.9 右端收敛。

## 4. 原自旋查询预算的下界与定量保留

### 4.1 任意自适应查询的绝对信息预算

CR 对有限混合自旋固定事件，在原图上保留全部相互作用，把交界边
精确写成剩余图上的任意实场。Ding--Song--Sun 的有限模型协方差
定理、有限能量和自由盒极限随后给出
\[
 0\le\operatorname{Cov}_{\mu_h^{A,\eta}}(\sigma_x,\sigma_y)
 \le G(x-y),\qquad
 b_v(y)=\sum_xG(x-y)|v_x|.
\]
同一参数无关算法可以依次自适应选址、重复查询及停止。
对其含独立种子的完整记录 \(T\)，
\[
 \boxed{D(\nu_h^T\Vert\nu_k^T)
 \le C_H E_h\sum_{j\le\tau}b_{h-k}(Y_j)^2.}
 \tag{B08.10}
\]
右端是第一个真实源下的历史分布，重复查询贡献零。
有界原似然比的条件鞅支付整个可数记录的极限；
无须暗中要求停止时间有有限期望，只是右端可能为无穷。
Fisher 信息另有精确的分数鞅平方增量分解。

CR 的有限块方差与平移块协方差 Cauchy--Schwarz 论证，自含地给出
任意位置的源包络
\[
 \sup_y\sum_xG(x-y)|f(x/L)|\le C_f\chi_{\lfloor L\rfloor}.
\]
它不假设点态径向幂律或任意平移盒的相关和在原点最大。
因此对有界参考磁源参数，平均查询数 \(N\) 的记录满足
\[
 I_T\le C\frac{N}{n_*(L)},\qquad
 D(\nu_\theta^T\Vert\nu_\eta^T)
 \le C(\theta-\eta)^2\frac{E_\theta\tau}{n_*(L)}.
 \tag{B08.11}
\]
同一个策略覆盖固定物理比例区间时，平方增量还保留真实
\(|t-u|\) 及幅度系数；没有端点常数误差取代小尺度增量。

对既定正参考源 \(X_L\) 且 \(E_0X_L^2=1\)，B08.11 推出任意
非线性预测器的最优均方误差
\[
 \inf_{\widehat X(T)}E_0(X_L-\widehat X)^2
 \ge [1-C E_0\tau/n_*(L)]_+.
 \tag{B08.12}
\]
正负固定磁源在原全实验及标量 \(X_L\) 实验中具有一致正总变差。
如果两个真实倾斜下均有
\(\max_{\pm}E_{\mu_{\pm\theta}}\tau=o(n_*(L))\)，记录丢失这份
测试能力。因此任何不知道未知源符号的共同 Markov 后处理也有正
重建误差下极限。仅有 B08.12 中的零源查询期望小，不能代替这两个
源下的查询预算。
这超出了某个特定线性点预测器的失败。

B08.12 排除 \(N=o(n_*)\)；它没有证明每个成功算法都必须
\(N/n_*\to\infty\)。后一个更强必要命题仍未建立。
无限点记录的有限加权响应也需要另证。

### 4.2 配置条件无偏抽样支付全实参数熵损失

RQ 在每个原自旋配置上作重要性抽样。给定源向量
\(X_i=\sum_xa_i(x)\sigma_x\)，令
\[
 \widehat X_i=\frac1N\sum_{\ell=1}^N
           \frac{a_i(J_\ell)}{\pi_{J_\ell}}\sigma_{J_\ell}.
\]
配置条件下有精确关系
\[
 E_J\widehat X=X,\qquad
 E_J[(\widehat X-X)(\widehat X-X)^{\mathsf T}]
   =\frac{\mathsf A-XX^{\mathsf T}}N,\quad
 \mathsf A_{ik}=\sum_x\frac{a_i(x)a_k(x)}{\pi_x}.
 \tag{B08.13}
\]
有界重要性权重同时给出配置条件次 Gaussian 误差矩阵 \(E\)。
利用这个比无条件小误差更强的性质，比较以 \(X\) 和
\(\widehat X\) 为充分统计量的辅助倾斜，得到所有有限实向量
\(\theta,\eta\) 上
\[
 \boxed{0\le D(P_\theta\Vert P_\eta)
             -D(\pi_\theta^U\Vert\pi_\eta^U)
       =D(P_\theta\Vert K_\eta\pi_\theta^U)
       \le\tfrac12(\theta-\eta)^{\mathsf T}E(\theta-\eta).}
 \tag{B08.14}
\]
这里 \(P_\theta\) 是包含独立查询位置的真实原磁实验，
\(K_\eta=P_\eta(\,\cdot\mid U)\) 是其实际条件核。
证明保留真实 \(\pi_\theta^U\) 的条件熵平均，没有代入辅助记录法则。
无须附加一个随 \(|\theta|^2\) 指数增长的前因子。

令 \(\eta=0\) 给出整族共用、独立于未知参数的 \(K_0\)。
投影回原自旋配置后界仍成立。证明的是正向重建 KL；
没有声称在所有实参数上自动得到同样的反向重建 KL。
另由条件均值最优性得到更尖锐的 Fisher 矩阵损失
\[
 0\preceq I^{\rm full}-I^U
 \preceq\frac{\mathsf A-E_\theta XX^{\mathsf T}}N
 \preceq\mathsf A/N.
 \tag{B08.15}
\]

### 4.3 一份有限记录近似整个强 Schwartz 对偶场

使用第 3 节的多项式尾抽样包络，同一有限点测度
\[
 \widehat{\mathcal X}_L
 =\frac{W_L}{N\Gamma_L}\sum_{\ell=1}^N
       \frac{\sigma_{J_\ell}}{w(J_\ell/L)}\delta_{J_\ell/L}
\]
同时估计所有 Schwartz 探针下的原参考归一化场。
RQ 在一个带多项式空间权重的 \(H^{-h}\)，\(h>3/2\)，中证明配置
一致的平方误差界
\[
 E_J\|\rho(\widehat{\mathcal X}_L-\mathcal X_L)\|_{H^{-h}}^2
 \le C\varepsilon_L,\qquad \varepsilon_L=n_*(L)/N.
 \tag{B08.16}
\]
这里 \(\rho(u)=(1+|u|^2)^{-m}\)，权重满足
\(m>3/2,\ 2m-s_0>3/2\)。精确 Hilbert 方差公式先保留
原场范数的减项，然后才取上界。
Sobolev 对偶与有界 Schwartz 集上的乘子控制将它送到强
\(\mathcal S'\) 拓扑。全部固定 \(L^p\) 误差和原矩包络又给出每个
固定混合矩 \(O(\sqrt{\varepsilon_L})\) 的转移。

例如 \(N(L)=\lceil L^{5/3}\log L\rceil\) 已足以使全部这些误差
趋零，而且 \(N=o(L^3)\)。这是一份记录近似整个场，并非每个测试
函数另选一次样本。它将既有极限转移到查询场；它自身不选择极限。

### 4.4 临界查询倍数中的有限 Gaussian 噪声

对正参考源采用最优标量抽样
\(\pi_x=a_x/\sum a_x\)，记 \(B=\sum a_x\)，\(E_0X^2=1\)。
只保留查询到的符号而不保留位置时，给定 \(X\) 的符号恰为独立
Bernoulli 样本，成功率为 \((1+X/B)/2\)。
这是随机位置抽样的条件性质，未改变固定格点自旋的依赖。

若 \(N/B^2\to q\in(0,\infty)\)，则在任何原标量收敛子列上，
\[
 (X_L,\widehat X_L-X_L)
 \ \Longrightarrow\ (X_\infty,G_q),\qquad
 G_q\sim N(0,q^{-1}),\quad G_q\ \text{与 }X_\infty\text{ 独立}.
 \tag{B08.17}
\]
全部固定混合矩也收敛。证明直接控制条件特征函数的三阶余项，
没有引入自旋独立近似。
Gaussian 卷积的单射性还给出两个标量全实尺度法则是否收敛的等价性，
但并不提供未知原标量法则的收敛证明。

未归一化的第四累积量误差是 \(O_q(B^{-2})\)。
写 \(D_X=-\kappa_4(X)\)（因 \(E_0X^2=1\)），以及
\(D_{\widehat X}=-\kappa_4(\widehat X)/(E_0\widehat X^2)^2\)，则
\[
 D_{\widehat X}=\left(\frac{q}{1+q}\right)^2D_X+o(1).
\]
这是加性误差；当原缺陷可能趋零时，不能将它除以 \(D_X\)。
已知噪声保留未知非高斯缺陷的痕迹，没有产生一个原本未证明的
非高斯正底。

抽样阶数 \(n_*=L^3/\chi_L\) 的背景已明确归功于
Galicza--Pete 的既有稀疏重建研究。本批新增的是原无限临界源、
自适应查询预算、配置条件全实参数熵损失、整场和物理尺度接口，
不把这个阶数本身重新算作发现。

## 5. 临界移动零点尾：相位部分已可求和

### 5.1 直接工作在实际临界归一化中

ZT 对
\[
 X_{L,c}=\Gamma_L^{-1}
          \sum_xe^{-|x-c|^2/L^2}\sigma_x,\qquad
 F_{L,c}(z)=E_0e^{zX_{L,c}}
\]
使用同一既定 \(\Gamma_L\)。这里的中心 \(c,c'\in\mathbb R^3\)，
整数平移取商后是格内相位；后述复中心仅用作证明工具，最终相位
估计不是对整个复中心空间取上确界。其方差在两个固定正常数之间。
若裸源 Lee--Yang 乘积参数为 \(\lambda_j^{\rm bare}\)，本批参数为
\[
 \lambda_j=\lambda_j^{\rm bare}/\Gamma_L^2,\qquad
 F_{L,c}(z)=\prod_j(1+\lambda_jz^2).
\]
因此 \(\lambda_j\asymp1\) 正是此前未被固定裸根密度极限覆盖的
\(\lambda^{\rm bare}\asymp\Gamma_L^2\) 移动窗口。

### 5.2 复中心估计与随阶数增长的矩预算

将 Gaussian 中心延拓到 \(c=u+iw\)，使用全纯平方而非模平方，
其绝对值由
\(\exp(|w|^2/L^2)e^{-|x-u|^2/L^2}\) 控制。
普通 GKS 偶矩正性、自旋翻转和标量源指数界支付复中心生成函数
增长。优化整数周期 Fourier 移线高度
\(y\asymp L\sqrt{\log L}\) 后，在任意固定复圆盘上得到
\[
 \sup_{c,c'}\sup_{|z|\le A}|F_{L,c}(z)-F_{L,c'}(z)|
 \le C_Ae^{-c_A L\sqrt{\log L}}.
 \tag{B08.18}
\]
无零公共小圆盘上的对数与 Cauchy 估计进一步给出所有阶数
\[
 |S_m(L,c)-S_m(L,c')|
 \le C\,m(4K)^m e^{-cL\sqrt{\log L}},
 \qquad S_m=\sum_j\lambda_j^m.
 \tag{B08.19}
\]
误差常数与 \(m\) 无关，显示的指数因子则被完整保留。
这一步才使后面的增长阶数合法。

### 5.3 归一化根测度、重根与逃逸第一零点

令
\[
 \Pi_{L,c}=\frac1{S_1(L,c)}
                  \sum_j\lambda_j\,\delta_{\lambda_j},
 \qquad \operatorname{supp}\Pi_{L,c}\subset[0,K].
\]
自含的 Jackson 核多项式逼近，连同 Chebyshev 系数预算，
将 B08.19 变为
\[
 \boxed{W_1(\Pi_{L,c},\Pi_{L,c'})
              \le \frac{C}{L\sqrt{\log L}}.}
 \tag{B08.20}
\]
未归一化有限测度另行支付 \(S_1\) 总质量差。
对每个固定 \(a>0\)，将根按大小及重数排序，只要某一端的第 \(j\)
个根至少为 \(a\)，就有
\[
 |\lambda_j(L,c)-\lambda_j(L,c')|
       \le\frac{C_a}{L\sqrt{\log L}}.
 \tag{B08.21}
\]
平滑计数和整数性使重根也成立，不要求简单根或根间距。
这个断言并未证明固定非零窗口一定存在根。

第一根可能趋于零。ZT 使用 MR 已复核的实际下界
\(\lambda_1\ge cL^{-5/3}\) 和增长阶数
\(m(L)\asymp L/\sqrt{\log L}\)，控制功率和对最大根的相对识别。
对第一零点高度
\(\widehat\alpha_1=\lambda_1^{-1/2}\)，得到
\[
 \boxed{
 \sup_{c,c'}\left|\log
     \frac{\widehat\alpha_1(L,c)}{\widehat\alpha_1(L,c')}\right|
 \le C\frac{(\log L)^{3/2}}{L}.}
 \tag{B08.22}
\]
这支付了第一零点逃出固定复圆盘的情况，没有交换两个未经控制的
阶数极限。

B08.20 和 B08.22 沿几何尺度可和；中心误差在一致端点的 dilation
cocycle 中还精确望远镜相消。由此排除了一个具体干扰项：
格内中心相位不会形成不可和的跨尺度误差。

剩余核心是固定相位下
\[
 (v_{L,0},\Pi_{L,0})\quad\text{和}\quad
 \log\widehat\alpha_1(bL,0)-\log\widehat\alpha_1(L,0)
\]
如何随 \(L\) 演化。现有结论仍允许根质量在临界归一化下向零
集中，以及由此产生的 Gaussian 部分；没有证明移动尾的非零唯一
极限或非高斯锚点。

## 6. 已停止或严格限域的路线

本批保留了具体失败记录，避免以后把未支付步骤重新用作前提。

1. **逐查询相对收缩。** 如果先揭示一个紧支撑源的所有非零系数
   位置，只剩最后一个原自旋未查，最后一查会消除全部正残差。
   因而不能对每一步断言残差只按 \(C/n_*(L)\) 的比例减少。
   CR 证明的是绝对信息预算。
2. **正 Fisher 作用推出熵或幅度收敛。** PR 的真实熵导数是
   \(\partial_tH=\theta^2\operatorname{Cov}_{\mu_{t,\theta}}(Y,Z)\)；
   每个固定尺度它为 \(O_t(\theta^4)\)，而 Fisher 作用为
   \(\theta^2s(t)+O_t(\theta^4)\)。两者不同，前者仍可能有符号
   抵消；没有从 B08.4 得到 B08.9 的收敛。
3. **固定裸根密度或固定阶矩控制临界尾。** 固定裸参数窗口没有
   覆盖 \(\Gamma_L^2\) 移动窗口；固定阶 Rouché 论证也不足以
   相对定位可能逃逸的第一零点。ZT 用增长阶数预算只消除了相位
   问题，没有声称完成物理尺度选择。
4. **高阶 Ursell 耦合单调性。** CJN 的相关辅助图不等式存在
   本次核对的反例；这不是其主单调性命题已被否定。最终 ZT 不以
   该有缺口的证明为前提。Shlosman 原文全文未取得，只有摘要和
   同伴作用域材料，因此也未成为新采用的证明输入。
5. **周期点容量与线容量的更强判据。** 未完成的容量候选和完整
   无限记录问题留在 CR 尝试记录，没有推广具体 SP 线性方案的
   必要阈值为任意非线性记录定理。

以上均为本批实际遇到的障碍或限域，不是用比较模型反驳题面的
原最近邻模型。没有运行新的数学程序，也没有重跑既有 checker。

## 7. 来源、并发研究与完整题面

本批开始完整重读仓库规则及本 unit 的 ENTRY、完整题面和输入说明。
远端接续固定在提交
[96ba762](https://github.com/TheorySwampland/ising-model/commit/96ba7624f113684ccb593facf70e3261f019304d)；
完整非截断树含 9,722 项。与上批回执相比的 486 个非树变更路径
全部在本 unit 之外。本批不修改其他 unit；发布时另以实际最新父树
保留这些及之后的并发成果。

新同伴材料中，3.3.7 的径向零点类别、3.3.9 的删边循环复杂度、
3.3.3 的共同前缀响应、3.3.4 的 pivotal 存活支付仅作前缀筛查，
没有凭此前缀采用定理。PR 另对 3.3.2 的完整尺度 germ 稿和
完整方差密度复核进行全文阅读，只采用其 Gaussian 全比例重叠
机制及固定 Fourier 域的修正证明。
两份保存阅读副本末尾比远端多一个 LF，已逐字节核对删除这一个
字节后精确恢复远端 blob，来源账本分列两种身份。

原文阅读集中于实际所需部分：ADC 的第 5.3 节与附录 A.3、
Ding--Song--Sun 的有限模型、任意实场协方差推论及其完整推导、
Galicza--Pete 的相关定义和抽样证明。ADC 的已标出的 Fourier
体积因子与横向谱质量问题按修正后的实际证明处理，未直接采用
有问题的印刷式。没有声称新读完所有这些论文的全部内容，也没有
无新疑点重跑全部旧前件。

完整题面各部分状态如下。

| 题面要求 | 本批提供的接口 | 状态 |
| --- | --- | --- |
| 固定 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c>0\) | Gaussian 幅度的真实速度及有限查询积分充要判据 | 未选择指数或幅度；任意参考与二点核仍需桥接 |
| 所有实网格、无子列的强 \(\mathcal S'\) 法则 | 一份有限查询场与原参考归一化场的强拓扑误差 | 原法则全序列唯一性未建立 |
| 全部固定有限实 Schwartz 混合矩 | 查询误差的全部固定矩及联合转移 | 原极限矩选择未建立 |
| 非高斯性 | 临界根窗口的相位稳定、有限查询噪声下第四缺陷转移 | 宏观第四缺陷正底未建立 |
| 全套标量 OS、含聚类及欧氏不变性 | 保留既有有限尺度与条件极限结构 | 联合目标仍未闭合 |
| 分离点光滑核、标准二点归一化 | 新二点物理尺度必要测试 | 所需完整核构造与选择未建立 |
| 包括特殊共形变换的全部有限像 Möbius 协变 | 本批未新增共形识别定理 | 未建立 |

## 8. 证明与完整非作者复核

| 稿件 | 作者／共同贡献 | 完整非作者复核 | 最终证明 SHA256 |
| --- | --- | --- | --- |
| CR | capacity08、root | [response08：PASS](../msg/review-capacity-record-batch-08.md) | 489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b |
| RQ | root | [capacity08：PASS](../msg/review-random-query-reconstruction-batch-08.md) | 9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652 |
| ZT | zeros08 | [root：PASS](../msg/review-moving-zero-tail-batch-08.md) | dbbf0af9116af325da2a17d31e61e55ffcfff7126821589404fe3f91f7bbec4a |
| PR | response08 为核心作者；response08 与 root 共作第 7.2 节接口 | [zeros08：PASS](../msg/review-physical-response-batch-08.md) | 445df2f3ab415f840ccaee23afbb5f28ecc896a8b895c56a4c0eec1abbc1e42d |

Root 对 CR、RQ、PR 接口的再检查是作者检查，不计独立票。
Root 对 ZT 的审稿是非作者复核；root 同时是 MR 前件的共同作者，
因此另外读取并保留该前件的完整非作者评审证据。
PR 的新 RQ 接口另外经过 RQ 完整独审以及 zeros08 对最终增补的
逐项重算，没有把旧核心的 PASS 自动扩展到新应用。

[共同作者和汇编检查](../msg/coauthor-check-batch-08.md)、
[报告范围复核](../msg/review-batch-08-report.md)、
[精确来源账本](../input/batch-08-source-ledger.json) 分别记录作者
责任、忠实汇编及冻结身份。它们不重复计算底层证明的独立性。
所有复核是本研究团队内的非作者解析核对，不是外部认证。

## 9. 下一批的具体数学任务

优先寻找原模型的一个新估计，使 B08.9 中
\[
 \int_{t_1}^{T}[j_{\rm fin}(t)-\Delta]\,dt
\]
具有 Cauchy 性，或给出能够选择 \(\Delta\) 与积分常数的等价机制。
现有正性、均方速度下界和有限记录损失已经充分明确；单纯再次证明
这些性质不会推进这个有符号问题。

移动零点分支则固定中心，直接研究
\((v_{L,0},\Pi_{L,0})\) 的物理尺度差及第一零点 cocycle。
已支付的格内相位可以安全剥离，之后必须在原模型中获得新尺度
估计，才能谈临界尾的非零性、幅度选择或全序列唯一性。

有限查询机制提供了可保留这些候选量的真实实验和明确预算。
尚未证明的非高斯锚点、全 Schwartz 联合选择、OS 与共形识别仍按
完整题面的要求保留，不由上述必要或等价归约替代。
