# 第八批：原尺度环密度与增长磁场窗

Unit **Ising 3.3.9**。日期：2026-10-09 UTC。
负责人：root（Lacia）；研究作者：cycle_scale、multi_terminal、patch_response。
完整目标仍以 [problem.md](../input/problem.md)、[input README](../input/README.md)
及 [ENTRY.md](../ENTRY.md) 为准。

**本批得到了两项新的独立尺度控制，并建立了更强的有限图真实响应定理。
三维临界 Ising 的完整非高斯共形标度极限仍未证明，也未被否定。**
新的尺度结论没有假设正的 Binder 幅度、临界指数或一般首零点耦合次序。

最重要的变化是：保留原临界源方差的有限图，必须在源附近保留体积数量级的独立环；
而逐条物理边产生的显式二次四阶增益，即使全部累计，仍然趋于零。
因此下一步的图结构研究必须直接处理大量环及多端点之间的集体响应。
与此同时，真实磁场比较的可控区间已从固定场推进到一个随边界或温度误差缩小而增长的闭区间。

## 1. 本批结果与实际意义

| 结果 | 已证明内容 | 仍未支付的部分 |
| --- | --- | --- |
| 原尺度环密度 CS | 任意深、任意形状的原晶格删边图，若保留固定比例的原源方差，则每个固定源包围窗内的环数至少为 \(cN^3\)；条件森林剩余涨落只有 \(O(1/\chi_N)\) 的原归一化方差 | 大量环之间的集体响应和正四阶幅度 |
| 多端点四阶增益 MT | 已连通图的任意单边有限增量恒等式；两块加恰两桥时，整个方差增量有系数三的平方下界；三桥及原临界八桥反例限定推广范围 | 逐边分解中正 clock 导数余项的宏观下界 |
| 真实磁场窗 PR | 方差损失至多 \(\epsilon\) 时，压力、磁化、易感度及磁倾斜相对熵在 \(0\le t\le\sqrt{\frac12\log(2/\epsilon)}\) 上统一接近 | 固定自由补丁自身的非线性正幅度；本定理要求损失趋零 |
| 小源锐压力 EF | 至多五个非负场位点时，整个实磁场轴上的实际压力差由零场二点变化控制，沿 \(hw\) 至多为 \(h^2(V-v)/2\) | 六个及更多源点所需的偶积响应系数不等式 |

四份完整证明均有非作者全文审查。root 还读完全部新证明，重构关键有限恒等式、
真实场的规范化及原尺度量词。root 对 MT 的贡献和 EF 的作者身份不计作它们的独立复核。

## 2. 原模型、源与规范化

全文使用规定的三维单位最近邻临界无限自由态。令
\[
 G_c(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
 \qquad
 \chi_n=\sum_{x\in\Lambda_n}G_c(x).
\]
对任意固定非零非负 \(f\in C_c^\infty(\mathbb R^3)\)，
\[
 w_N(x)=f(x/N),\qquad
 M_N=\sum_xw_N(x)\sigma_x,\qquad
 V_N=E M_N^2,\qquad n=\lceil N\rceil .
\]
这里 \(N\) 遍历所有足够大的实数。此前已核的原模型输入为
\[
 V_N\asymp_f N^3\chi_n,\qquad
 \chi_n\longrightarrow\infty,\qquad
 \chi_n\le Cn^2,\qquad
 \chi_m\le C(m/n)^2\chi_n\quad(m\ge n).
\]
本批只在这些输入原有的状态和源范围内使用它们，没有新增假定的临界幂律。

有限比较图 \(H\) 的源若被边界截断，则明确取 \(w_N|_H\)。
记其方差为 \(v_H\)、保留比例为 \(q_H=v_H/V_N\)，并统一使用
\[
 D_H=-\kappa_4(M_H),\qquad K_H=D_H/v_H^2 .
\]
实际裸场系数是 \(h w_x\)。最终分别按方差归一化时，
同一数字 \(t\) 对应两种裸场 \(t/\sqrt{V}\) 与 \(t/\sqrt v\)。
没有将这两种比较混同。

## 3. 保留方差要求源附近有体积数量级的环

证明见 [cycle-scale.md](../work/cycle-scale.md)，独立审查见
[review-cycle-scale.md](../msg/review-cycle-scale.md)。

### 3.1 有限图的条件森林压缩

在任意有限自由铁磁图 \(H\) 中，取反馈顶点集 \(S\)：删去 \(S\) 后的真实图
\(F=H\setminus S\) 是森林。以其零场自由二点函数定义
\[
 a_s=w_s+\sum_{\substack{u\in F\\u\sim_H s}}
       \tanh J_{su}\sum_{x\in F}w_xG_F(u,x),\qquad
 L_S=\sum_{s\in S}a_s\sigma_s .
\]
对任意有限实数场向量 \(\mathbf b\)，包括混合正负号的场，
\[
 \boxed{\operatorname{Var}_{H,\mathbf b}(M_w)
 \le V_F(w)+\operatorname{Var}_{H,\mathbf b}(L_S).}
\]

关键是先处理条件后真正出现的混合场。树边上二元条件通道的收缩系数为
\[
 \frac{\sinh(2J)}{\cosh(2b)+\cosh(2J)}\le\tanh J,
 \qquad b\in\mathbb R .
\]
沿唯一树路径相乘即可控制条件方差。将同一反馈自旋在各条边上的作用临时复制为
固定叶子，再逐个翻转，得到
\[
 |\Delta_s E(M_w\mid\sigma_S)|\le2a_s .
\]
于是 \(L_S\pm E(M_w\mid\sigma_S)\) 都是单调函数；对原反馈自旋边缘使用 FKG，
其协方差恰好是两个方差之差。这一步不要求任意有环图在混合场下也服从零场协方差支配。

### 3.2 源局部的权重与环数

在原三维晶格中，令 \(\tau=\tanh\beta_c<1\)，
\(k(z)=\tau^{\|z\|_1}\)。真实森林路径长度不小于晶格距离，所以
\[
 V_F(w)\le C_\tau\sum_xw_x^2,\qquad a_s\le7(k*w)(s).
\]
本批另有一个对所有格点成立的原源行和界：
\[
 \boxed{\sup_{z\in\mathbb Z^3}\sum_xw_N(x)G_c(z-x)\le C_f\chi_n.}
\]
它由 multi_terminal 提出，cycle_scale 和两份非作者审查各自重构。
具体做法是用立方体指示函数的卷积平方覆盖原指示函数，
将卷积写成两个平移块磁化的协方差，再用 Cauchy–Schwarz。
因此外图可以任意深，端点可以远离源，不再需要限定端点处于 \(O(N)\) 窗口。

记 \(\mathcal A(S)=\sum_{s\in S}a_s\)。条件压缩给出
\[
 \boxed{q_H\le C_f\left[\chi_n^{-1}+\frac{\mathcal A(S)}{N^3}\right].}
\]
远反馈顶点的总贡献由
\[
 \mathcal T_\tau(\ell)=\sum_{\|z\|_1>\ell}\tau^{\|z\|_1}
 \le C_\tau(\ell+1)^2\tau^\ell
\]
控制，而不是由外图的顶点数控制。

设 \(\operatorname{supp}f\subset[-s,s]^3\)，取任意固定 \(L>s\)。
令 \(r_{\rm loc}\) 是真实保留图
\(H[\Lambda_{\lceil LN\rceil}]\) 的正耦合环秩，按所有连通分量累计。
在局部每条非树边选一个端点，再把窗外全部顶点放入反馈集，可得
\[
 \boxed{
 q_H\le C_f\left[
 \chi_n^{-1}+\frac{r_{\rm loc}}{N^3}
 +\mathcal T_\tau\!\left(\left\lfloor\tfrac12(L-s)N\right\rfloor\right)
 \right].}
\]
因此，只要 \(q_H\ge q_0>0\)，在相应的所有足够大实数尺度上就必须有
\[
 \boxed{r_{\rm loc}\ge c_{f,q_0}N^3.}
\]
这是源附近真实图的要求，远处无源环不能靠增加全局计数来满足它。

若每个有源连通分量的环秩至多为 \(r_*\)，还有独立的分量估计
\[
 q_H\le C_f(1+r_*)/\chi_n.
\]
特别地，上批完整电流交叠反向比较所覆盖的全部单环附树图，即使有任意多个互不相连分量，
在原规范化下也只能保留趋零的方差比例。

### 3.3 宏观涨落由什么承载

令 \(g_0=E_H(M_w\mid\sigma_S)\)，
\[
 X=M_w/\sqrt{V_N},\qquad Y=g_0/\sqrt{V_N}.
\]
同一个真实零场反馈边缘满足
\[
 E_H|X-Y|^2\le C_f/\chi_n,
\]
\[
 0\le\log E_He^{tX}-\log E_He^{tY}\le C_ft^2/\chi_n,
\]
\[
 |E_He^{zX}-E_He^{zY}|
 \le C_f|z|e^{(\operatorname{Re}z)^2}/\sqrt{\chi_n}.
\]
所以宏观保留下来的磁化可由反馈自旋上的非线性条件均值逼近。
这个 \(Y\) 没有被赋予 Lee–Yang 性质，也没有被换成新的线性 Ising 磁源。

如果几何界迫使 \(q_H\to0\)，真实保留图的证书满足
\[
 0\le D_H/V_N^2=q_H^2K_H\le2q_H^2,\qquad
 \sqrt{V_N}\,\rho_{1,H}\ge\sqrt{2/q_H},
\]
其中 \(\rho_{1,H}\) 是裸场首零点。
这些是保留图在原规范化下的实际限制，不是原无限态四阶缺陷的上界。

## 4. 两桥有正增益，全部微观平方项仍然消失

证明见 [multi-terminal.md](../work/multi-terminal.md)，独立审查见
[review-multi-terminal.md](../msg/review-multi-terminal.md)。

### 4.1 已连通图也有精确单边恒等式

将一条边的耦合增加 \(\Delta J\ge0\)，旧图可含任意环，也可以已经连接这两个端点。
令
\[
 \alpha=\frac{\tanh\Delta J}
 {1+\tanh\Delta J\,G_{uv}},\qquad
 \Delta V=\alpha\operatorname{Cov}_-(M^2,\sigma_u\sigma_v).
\]
二元边权的精确重加权与上批已核有限四阶次序共同给出
\[
 \boxed{\Delta D
 =\alpha\,\partial_{J_{uv}}D_-+3(\Delta V)^2,
 \qquad \partial_{J_{uv}}D_-\ge0.}
\]
四个不同非负源的混合版本保留三个配对的协方差增量乘积；
重复标记与重叠源均保留。

对任意逐边单调路径，
\[
 D_{\rm final}-D_{\rm initial}
 =\sum_k\alpha_k\mathcal R_k+3\sum_k(\Delta V_k)^2,
 \qquad \mathcal R_k=\partial_{J_{e_k}}D_{k-1}\ge0.
\]
不能将中间图再次当作两个独立块。

### 4.2 恰两桥的加强与多桥反例

对两个原先独立的任意铁磁块 \(A,B\)，同时增加恰两条桥，完整联合分母是
\(1+t_1t_2g_Ag_B\)，其中 \(g_A,g_B\) 为原块的端点二点函数。
四阶展开出现一个负项 \(-6t_1t_2c_Ac_B\)。正钉 GHS 给出
\(D_x\ge2F_x^3\)，可以支付这个负项，得到
\[
 \boxed{D_H-D_A-D_B\ge3(V_H-V_A-V_B)^2.}
\]
这比把两次单边增益分别求和再用 Cauchy–Schwarz 强一倍。
对 \(m\ge2\) 条桥先合并前两条，至少得到分母 \(m-1\) 的版本。

同一个“无桥数分母”的强式对三桥已经会失败。
两侧各是内部传输参数 \(1/100\) 的三点链，三条跨桥传输参数为 \(3/4\)，
六点源均为一。完整有理计算给
\[
 D_H-D_A-D_B-3(V_H-V_A-V_B)^2
 =-\frac{62794693722407481}{20002250112500000}<0.
\]
作者给出全部有限多项式，非作者用三列变量独立解析推导并做了一次精确有理核对。

root 还构造了只保留原 \(\beta_c\) 物理边的八桥反例：
两列八个有源端点之间保留八条横边，列内用足够长、内部无源的原临界路径连接。
积分路径后，列内传输参数为 \((\tanh\beta_c)^\ell\to0\)。
原有 \(\tanh\beta_c\ge1/5\) 已足以给出负余量，有限连续性保留其严格符号。
这反驳任意多桥强式，未反驳原增长平滑源的非高斯性。

### 4.3 一个完整逐边方案的尺度成本

全空间行和界给每一步
\[
 0\le\Delta V_k\le C_f\chi_n^2,\qquad
 \sum_k\Delta V_k\le V_N.
\]
因而任意有限原晶格外图、任意逐边次序、任意分步细分都满足
\[
 \boxed{
 0\le\frac{3\sum_k(\Delta V_k)^2}{V_N^2}
 \le C_f\frac{\chi_n}{N^3}\le C_f/N.}
\]
若路径产生至少 \(\varepsilon V_N\) 的方差，其有效增益步数必须至少为
\(c_f\varepsilon N^3/\chi_n\ge c_f\varepsilon N\)。
因此整个显式平方机制本身不能给正的极限幅度。

这没有舍去实际四阶缺陷。剩余项是同图四态 clock 的正协方差：
\[
 \mathcal R_{uv}
 =4\operatorname{Cov}^{\rm clk}
 \left(\operatorname{Re}\left(\sum_xw_xe^{i\theta_x}\right)^4,
                   \cos(\theta_u-\theta_v)\right)\ge0,
\]
也可准确写为
\[
 \mathcal R_{uv}
 =4(F_uD_v+F_vD_u)
   -\kappa_6(M,M,M,M,\sigma_u,\sigma_v).
\]
六阶项可能补偿正项，不能丢弃。
从独立自旋开始，原四阶幅度等于这个累计正响应，加上已证明消失的初值与平方预算。
它标明了下一步的真实目标，但“余项非负”还不是余项有统一正下界。

## 5. 增长真实磁场窗与补丁证书的实际阶数

证明见 [patch-response.md](../work/patch-response.md)，独立审查见
[review-patch-response.md](../msg/review-patch-response.md)。

### 5.1 闭合的增长场窗

对两种耦合及非负源都可比的零场自由铁磁模型，设
\[
 U=M_+/\sqrt V,\quad Z=M_-/\sqrt V,\quad
 q=v/V=1-d,\quad Y=Z/\sqrt q.
\]
原有正源 martingale 着色给 \(E(U\mid Z)=Z\)。
对其非负对称 stop-loss 核
\[
 c(x)=E(U-x)_+-E(Z-x)_+
\]
上批四阶次序新提供
\[
 \int c=d/2,\qquad
 \int x^2c\le d(1+q)/4,\qquad
 c(x)\le |x|^{-1}e^{-x^2/2}.
\]
精确关系
\[
 L_U(z)-L_Z(z)=z^2\int e^{zx}c(x)\,dx
\]
让尾部截断直接控制真实磁响应的前两阶导数。
证明保留 \(L_U(t)\ge\cosh t\) 与 \(L_Z(t)\ge\cosh(\sqrt q\,t)\)
的实轴分母，从而到达一个比旧充分界更大的闭区间。

若 \(d\le\epsilon\)、\(0<\epsilon\le1/2\)，令
\[
 A_\epsilon=\sqrt{2\log(2/\epsilon)},\qquad T_\epsilon=A_\epsilon/2.
\]
以每个模型自己的方差归一化，实际压力 \(p\)、磁化 \(m=p'\)、
易感度 \(s=p''\)、磁倾斜相对熵 \(\mathcal H=tm-p\) 满足
\[
 \boxed{
 \sup_{0\le t\le T_\epsilon}
 \left(|\Delta p|+|\Delta m|+|\Delta s|+|\Delta\mathcal H|\right)
 \le200\left[A_\epsilon^4\epsilon
          +A_\epsilon^2e^{-A_\epsilon/(2\sqrt2)}\right]\to0.}
\]
零损失情形直接使用相等的边缘律，不将零代入对数窗的定义。
本式比较每种真实磁倾斜相对于其自身零场态的相对熵，
不是两种不同模型之间的 KL 散度。

旧 TS26–TS32 已经给出固定场的近线性率和固定阶真实响应收敛；
本批没有重复宣称这部分为新结果。
旧显示模量直接代入 \(t=a\sqrt{2\log(2/d)}\) 只能支付
\(a<(\sqrt3-1)/2\)，新实轴证明可支付 \(a=1/2\)。
这比较的是已证明的充分估计，不声称更大场窗不可能。

对实际含源自由盒，原有 \(d\le C_fN/R\) 立即给
\[
 0\le t\le
 \sqrt{\tfrac12\log\!\left(\frac{2R_N}{C_fN}\right)}
 \quad\text{当 }R_N/N\to\infty .
\]
对真实温度变化 \(s_N=(\beta_c-\beta_N)\chi_n\)，
可代入 \(C_f[N/R+s_NR/N]\) 或无限自由态的 \(C_f\sqrt{s_N}\)。
先固定有限源再穷竭外体积，随后才让实数源尺度和场窗变化。

### 5.2 已完成的源星来源确实还不够

本批完整接续 Defect 的 collective-response-transfer 来源及后继 packet-amplification-budget。
对实际自由补丁，源窗口热导数有
\[
 \sum_{e\in\mathcal E_w}\partial_{J_e}v
 \ge\frac{2d_*}{\sinh(2d_*\beta_c)}
        \left(v-\sum_xw_x^2\right),\qquad d_*\ge1 .
\]
这里 \(d_*\) 是整数度数上界；实际顶点可以孤立。
沿真实源窗口降温还得到明确的方差损失下界。
这个热响应不自动带来非线性正幅度。

同源 source-star 四阶证书为
\[
 \mathcal S(H,w)=2\sum_yw_yF_y^3,\qquad
 D_H\ge\mathcal S(H,w)\ge2v_H^3/\left(\sum_yw_y\right)^2 .
\]
在任何固定、内部遇到原正源平台的实际自由补丁中，上批已证 \(v_H\asymp V_N\)，
因此本批精确求得
\[
 \boxed{
 \mathcal S(H,w)/v_H^2
 \asymp_{f,L}\mathcal S(H,w)/V_N^2
 \asymp_{f,L}\chi_n/N^3\le C_{f,L}/N.}
\]
这是该证书数值的上下两侧估计。上界没有被当作实际 \(K_H\) 的上界。
固定补丁只有正方差比例，未必有 \(d\to0\)，所以也不能自动套用本节增长小误差场窗。

## 6. 至多五个场位点的锐压力定理

证明见 [edge-field.md](../work/edge-field.md)，独立审查见
[review-edge-field.md](../msg/review-edge-field.md)。

对边 \(e=uv\) 和偶数源集合 \(A\)，记
\[
 C_e(A)=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_A).
\]
四个不同场位点时，上批的有限四阶耦合次序给
\[
 C_e(A)\le\sum_{\{i,j\}\subset A}
                   C_e(\{i,j\})G_{A\setminus\{i,j\}} .
\]
这是三个二点乘积逐边微分后的六项；边端点与场位点可以重复。

对至多五个非负场位点 \(Q\)，精确展开
\(\prod_{i\in Q}(1+\tanh h_i\,\sigma_i)\) 后，偶数部分只含二阶和四阶。
按选中的场位点对重组，剩余至多三点，恰好得到完整的子源配分多项式。
保留总分母再积分实际耦合，可证
\[
 \boxed{
 0\le p_+(\mathbf h)-p_-(\mathbf h)
 \le\sum_{\{i,j\}\subset Q}\tanh h_i\,\tanh h_j
                  (G^+_{ij}-G^-_{ij}),\quad |Q|\le5.}
\]
因此沿 \(\mathbf h=hw\)，整个实轴均有
\[
 0\le p_+(hw)-p_-(hw)\le\tfrac12h^2(V-v).
\]
分别按方差归一化后，压力差仍至多为 \(dt^2/2\)。
这里只比较压力，没有对不等式求导以制造磁化次序。

推广到任意正源的一个明确充分条件，是对更高偶数集合仍成立
\[
 C_e(A)\le\sum_{\{i,j\}\subset A}
                   C_e(\{i,j\})G_{A\setminus\{i,j\}} .
\]
六点是第一个尚未由当前四阶输入支付的层级。
这不是普通六阶 Ursell 符号的重述，也不是已证明的全源定理。
将原弥散磁化合成五个块变量会改变二元自旋和二体相互作用结构，不能解除限制。

一次 320 张小图的浮点探索没有发现全源真实场候选式的立即反例；
代码、种子和输出已保存。这个观察没有进入 EF 的证明，也没有被提升为临界证据。

追加研究已经支付两个任意偶源集合的严格子类：
若边的两个端点都在 \(A\) 中，单独端点对项与 GKS 即足够；
若边是任意有限强度的实际桥，两侧源奇偶分解与普通双电流配对界证明该式。
一般含环图的直接三电流尝试仍失败在避免事件的保持上：
额外电流可能重新连接原先分离的端点分量。
恰一个边端点属于 \(A\) 的情形亦未单独闭合。

另有一次直接检查系数本身的 3500 个八自旋样本探测，
采用正整数权重、完整 Walsh 矩和同一正 \(Z^3\) 清分母，未发现反例。
其源固定为六点、边端点位于源外，不能代表任意图或任意耦合。
两个子类及代码已获得分别标明范围的非作者审查，原始输出没有重跑。
详见 [六源归档](../msg/six-source-coefficient.md)、
[完整记录](../work/six-source-coefficient.md) 和
[独立审查](../msg/review-six-source-coefficient.md)。
一般六点系数问题仍保留为下一批可直接接续的有限门槛。

## 7. 来源增量、审查与保存

本批从自己的已发布提交
**b3a200aa61af022da8d17954e05929f73b4c42fa** 接续。
开始时自己的 128 份文件全部匹配，无未提交改动。
首次只读主线为 **3b9e1c32f0f16780ef15d6362e03fcaba241851e**；
相对上批完整递归树有 439 个新增或修改 blob 路径、无删除、无本 unit 改动。
中途刷新至 **ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb**，
又有 44 个新增或修改路径、无删除、无本 unit 改动。
定稿前再刷新至 **c99219c653ec59e334c35ac9db049fac6d330264**，
完整树 9185 项；相对中途树又有 260 个新增或修改路径，
无删除、无本 unit 改动。这最后一轮只做元数据检查，未采用未读的新正文。
这些计数不代表全文阅读或采用全部同伴成果。

新来源的处理有明确范围：

| 来源 | 实际处理 |
| --- | --- |
| Defect collective-response 及其局部证明、独立审稿 | patch_response 全文核读并重构有限真实端点导数；PR 自身另有非作者审查 |
| Defect packet-amplification | 全文读，保留已有任意正包求和障碍，不重复为本批新定理 |
| 3.3.8 pressure-mellin-flow、interface-gain | root 全文读；扩展实数值 Mellin 极限与微观非线性预测没有支付本题的正幅度 |
| 3.3.8 magnetic-dissipation、field-weighted-cut | patch_response 全文读；其显示的条件或缩放范围未补足原临界幅度 |
| 3.3.6 two-terminal-source | multi_terminal 全文读；不同观察实验的源分配结论没有被当作 MT 的前提 |
| 3.3.1 fixed-local-odd-source-ratios | root 中途全文读；固定局部插入和单个远源的定性比值，不能替代随源及删除历史增长的一致界 |
| Camia–El Dakkak–Peccati 2025 磁化尾密度 | 定向阅读原始论文相关章节；二维严谨范围及高维附加假设保留，未采用三维正幅度 |
| Newman 1975 Gaussian correlation inequalities | 仅定位作者目录和引用元数据；未取得全文，不作为六源不等式的输入 |

完整来源对象、阅读范围、未采用的先祖、失败检索及版本差异见
[intake-08.md](../msg/intake-08.md)、
[late-intake-08.md](../msg/late-intake-08.md) 和
[source-08.json](../input/source-08.json)。
一般首 Lee–Yang 零点次序的旧来源缺口仍然保留，没有借本批四阶结果宣称已解决。

四份主稿的独立复核对应为：

| 主稿 | 作者或贡献 | 非作者全文审查 |
| --- | --- | --- |
| CS | cycle_scale；全空间行和来自 multi_terminal | patch_response：PASS |
| MT | multi_terminal；原临界八桥构造来自 root | cycle_scale：PASS |
| PR | patch_response | multi_terminal：PASS，补充度数和零损失端点文字 |
| EF | root | patch_response：PASS |
| 六源追加记录与精确探测 | cycle_scale；root 仅归档并调整脚本输出位置 | patch_response：数学子类与实现分别 PASS，原一般电流式的零配分情形另作限定 |

四个新数学运行分别是作者的六点精确反例展开、非作者的独立解析多项式有理核对、
root 的一次候选式浮点探索，以及追加的六源系数精确整数探测。
最后一项的非作者复核只读实现，不重新执行搜索。没有重跑旧检查程序。
文件身份、控制字符、相对链接与并发发布检查属于保存验证，不当作数学证据。

本批只写本 unit 的新文件及接续 README。所有旧证明、旧测试、失败记录和
其他 unit 内容保留。发布采用最新主线作为父节点并核对本 unit 外的树对象，
发生并发更新时重建同一成果子树，不覆盖同伴提交。

## 8. 下一个有证据支持的研究批次

1. **直接研究体积数量级的环。** CS 已排除“删到单环或局部次体积环数，再直接保留原方差”的办法。
   可用的有限条件接口是实际反馈边缘的方差与磁化响应；其非线性条件均值不能被换成独立或线性源。
2. **支付真实 clock 余项或集体多端点增益。** MT 的六阶补偿明确指出不能被微观平方求和覆盖的部分。
   下一项输入应是原自由补丁上的宏观下界，而不仅是有限导数的非负性。
3. **解决六场位点系数门槛。** EF 已把一个更锐的全实场压力候选推进到可审核的小源定理。
   两个端点重合和实际桥子类已经支付；下一步集中于一般有环图，
   在推广前先证明六点层级或给精确反例，保留真实配分分母和切换事件。
4. **将真实正幅度证书放入已支付的场窗。** PR35–PR36 为原有限盒和真实温度扰动给出了独立控制。
   新来源若提供补丁磁化压低或有界规范化首零点，可以明确检查它是否落在该窗与 FT 方差比例范围内。

这些方向仍服务于原题，而不替代原题。固定 \(c>0\) 与
\(\Delta_\sigma\in(1/2,1)\) 的纯幂规范化、所有实数网格的唯一场极限及全部实
Schwartz 混合矩、正非高斯幅度、完整 OS 与聚类、分离点光滑核、精确二点幂律，
以及包含特殊共形变换的全部允许 Möbius 协变，均仍需证明。
