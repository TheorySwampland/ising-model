# 第十二批研究报告：实际奇数源点、空间磁响应与周期消元

**Unit：Ising 3.3.9。研究日期：2026-10-09 UTC。汇总：root / Lacia。**

## 1. 本批结论与完整目标

本批取得了两种原尺度下一致消失的微观误差，以及一个直接作用于完整候选场的消元定理。

第一种误差来自真实磁场随机流的重复 ghost 占据。它至多为场的平方和，在原临界源规范下是 \(O_f(t^2/\chi_N)\)。因此固定偶数个插入源的实际实验，可以在任意有限原自由图中接回原来的矩加权源列表及其物理 current。

第二种误差来自双随机流中的正偶 ghost 边。完整的空间 connected covariance 可以精确分成保留奇源约束的图形核与一个条件分量成本；两个副本的全部偶 ghost 成本同样是 \(O_f(t^2/\chi_N)\)。这个比较对外盒深度及观察点位置一致。

与此同时，密度 \(1/7\) 的周期保留集允许把其余自旋在实际条件律中积分掉。所得原临界迹律具有显式指数可和的有效相互作用，并存在测试函数无关的有界粗粒化观测。其候选纯幂场与原场在同一概率空间上的差，在一个固定负阶 Hilbert 范数中趋零，覆盖全部实 Schwartz 测试和所有实网格。

这些结果尚未支付非高斯正幅度。奇源计数的非泊松余量与原四阶缺陷仍定量相连；本批没有证明该余量严格保持。第四条支线则证明一个具体方法障碍：单个精确平滑源值可以编码其支撑上的全部自旋，因而未经正则化的条件局部漂移保留大量微观噪声。此障碍不构成原场的 Gaussian 或 non-Gaussian 结论。

[完整题面](../input/problem.md) 仍为唯一目标：

- 指定的三维最近邻、单位耦合、零磁场临界 **自由态**；
- 一个固定 \(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使用原式 \(c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\)；
- 所有实 \(a\downarrow0\)，不取子列的 \(\mathcal S'\) 随机场极限，以及每个有限实 Schwartz 列表的全部混合矩极限；
- 至少一个 **实 Schwartz** 测试的极限变量非高斯；正测试仅是本批优先磁场路线，不是题面新增限制；
- 完整 OS 条件，包括正则性、欧氏不变性、对称性、反射正性和聚类；
- 分离点相关核光滑，精确二点规范 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)；
- 对允许的有限互异点组及其有限像，满足包含特殊共形变换的全部 Möbius 共变。

**完整问题仍 OPEN，未被证明，也未被否定。**

## 2. 可接续成果与审查入口

| 支线 | 新的主要对象 | 作者 | 指定非作者审查 |
|---|---|---|---|
| [OSG：奇数源点气体](../work/odd-source-gas.md) | 实际 ghost 插入边缘律、计数零谱、泊松成对参照、固定偶源扇区 | root | [multi_terminal](../msg/review-odd-source-gas.md) |
| [SFR：空间磁响应](../work/spatial-field-response.md) | 实际双 current 协方差、偶 ghost 消去、空间路径及原尺度窗口 | patch_response | [root](../msg/review-spatial-field-response.md) |
| [PD：周期消元](../work/periodic-decimation.md) | 真实迹律、局部化观测、显式有效势、完整候选场传递 | cycle_scale | [patch_response](../msg/review-periodic-decimation.md) |
| [LSD：局部源漂移](../work/local-source-drift.md) | 固定合法探针编码、条件漂移微观噪声、自然回归余项的 \(L^1/L^2\) 障碍 | multi_terminal | [cycle_scale](../msg/review-local-source-drift.md) |

每份正文有独立的作者交接，保存完整来源身份、实际读域、未采用祖先及失败记录。精确绑定见 [source-12.json](../input/source-12.json)，整合边界见 [assembly-scope-12](../msg/assembly-scope-12.md)，另有 [批次范围审查](../msg/review-batch-12.md)。汇总阅读不额外增加数学审票。

本批没有执行数学程序、模拟、符号扫描或旧 checker。所有新增命题均为解析证明；文件身份、PDF 读取、链接和发布树检查属于来源或元数据工作。前批已支付的 Watson 证书按原冻结身份继承，没有再次运行。

## 3. 原尺度规范：哪些比较已有依据

记原临界自由态为 \(\mu_0\)，零场二点函数为 \(G(x-y)\)。对一个固定非零非负源形状 \(f\)，令
\[
 w_{N,x}=f(x/N),\qquad
 V_N=E_{\mu_0}\left(\sum_xw_{N,x}\sigma_x\right)^2,\qquad
 \chi_n=\sum_{|z|_\infty\le n}G(z),\quad n=\lceil N\rceil .
\]
本 unit 已审的源几何给
\[
 V_N\asymp_f N^3\chi_n,\qquad
 \sum_xw_{N,x}^2\asymp_f N^3,\qquad
 \sup_x\sum_yG(x-y)w_{N,y}\le C_f\chi_n,\qquad
 \chi_n\longrightarrow\infty .
\]
OSG 的原尺度段对固定非负紧支撑光滑 \(f\) 陈述；SFR 采用旧 MW24–MW27 已完整支付的非负 Schwartz 版本。PD 对任意实 Schwartz 测试另写完整源尾证明，不把正源尺度直接用于有号方差。

这里没有已知临界纯幂。\(V_N\) 是诊断磁响应时使用的真实原方差；它不能替代题目要求的一个固定 \(c,\Delta_\sigma\)。PD 最后单独使用原候选纯幂，保留这个区别。

## 4. OSG：实际磁场中的奇数源点与零点机制

### 4.1 从真实配分函数获得插入实验

在任意有限零场自由铁磁图中，取非负有限源 \(a_x\)，置
\[
 X=\sum_xa_x\sigma_x,\quad v=E_0X^2,\quad
 D=3v^2-E_0X^4,\quad L(t)=E_0e^{tX},\quad b_x=ta_x,\quad t\ge0.
\]
每个顶点加一条真实强度 \(b_x\) 的 ghost 边，在扩充图上取一份 sourceless current。令 \(n_x\) 为 ghost 边的整数占据数，\(A=\{x:n_x\ {\rm odd}\}\)。把物理边先求和，得到精确边缘律
\[
 Q_b(n)=\frac{G_H(A)\prod_xb_x^{n_x}/n_x!}{L(t)}.
 \tag{B12.1}
\]
其中 \(G_H(A)=E_{H,0}\sigma_A\)。归一化是实际磁场变换 \(L(t)\)。

先对每个 ghost 边的偶数/奇数占据求和，则
\[
 P_b^{\rm o}(A)=
 \frac{G_H(A)\prod_{x\in A}\tanh b_x}
 {\sum_{B\ {\rm even}}G_H(B)\prod_{x\in B}\tanh b_x}.
 \tag{B12.2}
\]
奇点集合仍有真实空间依赖。经典的条件 Poisson 结构只说明给定 parity 后的边占据分布，不把不同奇点独立化。

### 4.2 独立支付的平方和成本

由于 \(\sigma_x^2=1\)，直接对 \(L\) 作同一场变量的二阶导数给
\[
 E_{Q_b}(n_x)_2=b_x^2.
\]
因此把完整点记录 \(\eta=\sum_xn_x\delta_x\) 换成奇点记录
\(\eta^{\rm o}=\sum_x1_{\{n_x\ {\rm odd}\}}\delta_x\) 的自然耦合满足
\[
 P(\eta\ne\eta^{\rm o})\le\frac12q(b),\qquad
 q(b)=\sum_xb_x^2.
 \tag{B12.3}
\]
在原源规范 \(a_{N,x}=w_{N,x}/\sqrt{V_N}\) 下，
\[
 q(b_N)\le C_f t^2/\chi_n.
 \tag{B12.4}
\]
这是真正独立于未知四阶幅度、外盒体积和路径相交概率的消失误差。概率比较在 \(0\le t\le T_N\)、\(T_N^2=o(\chi_n)\) 上一致成立。

复变换和固定计数矩也有界，但需要不同估计。对固定复圆盘，正文直接控制整个标记生成函数，再用 Cauchy 估计处理矩；没有从 TV 收敛推出无界矩收敛。已支付的充分复场窗口是 \(T_N^2=o(\log\chi_n)\)，不能把较大的概率窗口直接挪到复平面。

### 4.3 奇点计数自身继承 Lee–Yang 零点

有限奇点多项式
\[
 P_u(z)=\sum_{A\ {\rm even}}G_H(A)z^{|A|}\prod_{x\in A}u_x,
 \qquad u_x=\tanh b_x,
\]
通过逐变量 Cayley 映射，应用经典有限多变量 Lee–Yang 定理，全部零点在虚轴。正文处理了零活动点、固定自旋的退化极限和常数多项式。若
\[
 P_u(z)=\prod_\ell(1+\gamma_\ell z^2),\qquad\gamma_\ell>0,
\]
则奇点半计数 \(K^{\rm o}=|A|/2\) **在边缘分布上**等于独立 Bernoulli 变量之和，参数为 \(\gamma_\ell/(1+\gamma_\ell)\)。这不说明奇点的位置独立。

原有的 \(L(z)\) 配对零点乘积又给完整插入半计数 \(K=|\eta|/2\) 的另一份 Bernoulli 表示。两份零谱在有限尺度并不相同。特别是
\[
 EK-\operatorname{Var}K
 =\sum_j\left(\frac{t^2\lambda_j}{1+t^2\lambda_j}\right)^2,
 \qquad L(z)=\prod_j(1+\lambda_jz^2).
\]
固定正 \(t\) 及有界正 \(v\) 时，它与原 \(D\) 定量可比。很多很小的 Bernoulli 参数仍可趋于 Poisson，因此表示本身不是正幅度证明。

### 4.4 完整空间参照与四阶缺陷的双侧联系

构造一个保留真实原二点函数的参照点过程：先取
\(K_G\sim{\rm Poisson}(vt^2/2)\)，每个点对独立依照
\[
 \pi_a(x,y)=a_xa_yG_H(x,y)/v
\]
抽取两个端点，允许重复端点。经典零场 Wick 上界，包括重复源标签，给实际插入律相对于此成对参照的接受概率表示。

记
\[
 \Delta_b=vt^2/2-\log L(t)\ge0.
\]
完整插入点过程的 TV 距离至多 \(1-e^{-\Delta_b}\)，其相对于参照的一侧相对熵至多 \(\Delta_b\)。奇点化另外支付 \(q(b)/2\)。原 Lee–Yang 乘积又给
\[
 \frac{t^4D}{24(1+vt^2/2)}
 \le\Delta_b\le\frac{t^4D}{24}.
 \tag{B12.5}
\]
空集概率给反向估计，甚至只看计数已足够：
\[
 \boxed{
 \frac{e^{-vt^2/2}t^4D}{24(1+vt^2/2)}
 \le d_{\rm TV}\!\left(\mathcal L(K^{\rm o}),
                 {\rm Poisson}(vt^2/2)\right)
 \le\frac{t^4D}{24}+\frac{q(b)}2 .
 }
 \tag{B12.6}
\]
完整奇点过程相对其原二点成对参照满足相同上下界。

因此，在 \(v=1\)、一个固定 \(t>0\) 及 \(q(b_N)\to0\) 下，以下消失命题等价：原第四缺陷 \(D_N\to0\)；完整实际奇点过程趋近同尺度成对参照；奇点半计数趋近 \({\rm Poisson}(t^2/2)\)。这里的参照随原尺度变化，没有选择连续极限核，也没有证明哪一个消失命题成立。

可接续的非高斯任务已具体化：证明实际奇点实验存在固定非泊松余量，或其半计数存在固定下离散度余量。正文只有将这类余量返回原四阶量的定量公式，没有产生余量。

### 4.5 固定偶数源扇区接回原物理 current

对于 \(v>0,t>0\) 和固定 \(k\ge1\)，
\[
 Q_b(|\eta|=2k)
 =\frac{t^{2k}E_0X^{2k}}{(2k)!\,L(t)}
 \ge\frac{(vt^2)^k e^{-vt^2/2}}{(2k)!}.
 \tag{B12.7}
\]
条件于该事件并均匀排列出现的标签，源列表精确依照
\[
 \frac{\prod_{i=1}^{2k}a_{x_i}\,
       E_0\prod_{i=1}^{2k}\sigma_{x_i}}{E_0X^{2k}}
\]
分布；已经抽取的物理 current 的边界恰为列表的 parity。\(k=1\) 就是原二点源对 \(\pi_a\)。

在同一实际 current 上把计数改为奇点，两个条件扇区的对称差只能发生在重复占据事件内。因此，只要奇点扇区概率正，
\[
 d_{\rm TV}(\text{奇点列表及物理 current}\mid |A|=2k,\ 
             \text{原矩加权列表及其 current})
 \le\frac{q(b)}{Q_b(|\eta|=2k)}.
 \tag{B12.8}
\]
这是有限图上包括物理 current 的完整比较，没有添加独立 vacuum。固定 \(k,t>0\)、\(0<v_-\le v\le v_+<\infty\) 才有统一正扇区下界；审查要求将这个上方差界明确写出，已修正。

任意原有限自由子图保持原分母 \(\sqrt{V_N}\) 时，\(v_H\le1\)，但其正下界须由真实保留方差假设给出。无限体积段只构造 count/source marginals 与自旋矩的极限；(B12.8) 的完整物理 current 结论在本文仍为有限图定理。它允许任意有限外盒，但没有借源点边缘收敛凭空得到完整无限 current 的条件分解。

## 5. SFR：实际空间 covariance 与偶 ghost 消去

### 5.1 一个保留实际归一化的双 current 恒等式

在实际有限图、实际非负空间场 \(b\) 中，写
\[
 G_b(x,y)=E_b(\sigma_x\sigma_y),\qquad
 \Gamma_b(x,y)=G_b(x,y)-E_b\sigma_xE_b\sigma_y.
\]
有限 switching 给
\[
 \Gamma_b(x,y)
 =G_b(x,y)P_b^{\varnothing,B_{xy}}(x\not\leftrightarrow g),
 \quad B_{xy}=\{x\}\triangle\{y\}.
\]
将两份 current 的 ghost 数条件积分掉，保留其真实物理边缘律
\[
 R_b^B(n)\propto
 w_J(n)\prod_{i\in\partial_E n\triangle B}\tanh b_i
\]
及完整 \(Q_B(b)\) 归一化。令 \(C_x\) 为两份物理支撑的并中包含 \(x\) 的分量；\(\mathcal A_{xy}\) 为它避开两份强制奇 ghost 集合的事件。该事件上的分量 parity 强制 \(y\in C_x\)，对角另用空源约定。

精确结果为
\[
 \boxed{\ 
 \Gamma_b(x,y)=G_b(x,y)
 E_{R_b^{\varnothing,B_{xy}}}
 \left[1_{\mathcal A_{xy}}
      e^{-2\sum_{z\in C_x}\log\cosh b_z}\right].
 \ }
 \tag{B12.9}
\]
指数中的 2 来自两份 current 都必须没有正偶 ghost 边。奇点与物理分量的依赖全部保留在实际边缘律和事件内。

### 5.2 相对误差和原尺度窗口

定义
\[
 \Gamma_b^{\rm odd}(x,y)
 =G_b(x,y)R_b^{\varnothing,B_{xy}}(\mathcal A_{xy}),\qquad
 d_2(b)=2\sum_z\log\cosh b_z\le\sum_zb_z^2.
\]
则
\[
 e^{-d_2(b)}\Gamma_b^{\rm odd}
 \le\Gamma_b\le\Gamma_b^{\rm odd},\qquad
 0\le\Gamma_b^{\rm odd}-\Gamma_b
 \le(e^{d_2(b)}-1)\Gamma_b.
 \tag{B12.10}
\]
这是一项相对估计，协方差很小或观察点很远时仍成立。还有整个双 current 支撑的自然耦合，失配概率至多 \(1-e^{-d_2(b)}\)。

奇核没有被证明是某个自旋律的 covariance 或 PSD 矩阵。有号观察源的 bilinear 误差须经绝对值源及实际 covariance 的 Cauchy–Schwarz：
\[
 |u^{\mathsf T}(\Gamma_b^{\rm odd}-\Gamma_b)v|
 \le(e^{d_2(b)}-1)
 \sqrt{\operatorname{Var}_0M_{|u|}
       \operatorname{Var}_0M_{|v|}}.
\]
没有从逐项次序推断一般矩阵次序。

对固定非负 Schwartz \(f\)，任意实际原有限自由子图、\(0\le J_e\le\beta_c\) 和 \(0\le w^H\le w_N\)，在
\(b_x=t w^H(x)/\sqrt{V_N}\) 下，
\[
 d_2(b)\le C_f t^2/\chi_n,\qquad
 0\le\frac{v_{H,b}^{\rm odd}(w^H)-v_{H,b}(w^H)}{V_N}
 \le e^{t^2\sum w_N^2/V_N}-1.
 \tag{B12.11}
\]
该窗口同样是 \(T_N^2=o(\chi_n)\)，对外体积一致。它比较的是奇核与实际场方差，未比较实际场方差与零场方差。

若将场改成整块均匀的 \(A_Nt/\sqrt{V_N}\)，成本先是
\(A_N^2t^2|H|/V_N\)，只有 \(|H|\le C N^3\) 才有同样窗口。无限晶格上的真正均匀场没有有限全局平方和预算。

### 5.3 空间路径界与幅度边界

(B12.9) 给
\[
 \Gamma_b(x,y)\le G_b(x,y)
 \exp\!\left[
 -2\min_{P:x\leadsto y}\sum_{z\in P}\log\cosh b_z
 \right],
 \tag{B12.12}
\]
路径包含端点。均匀场 \(q\) 时为
\(G_q(x,y)\operatorname{sech}^{2(d_H(x,y)+1)}q\)。仅在一端施场的真实两自旋边有
\(\Gamma_q(u,v)=\tanh J\,\operatorname{sech}^2q\)，恰好取等；系数 2 和二次小场成本均经过解析核对。

固定 \(q>0\) 后可通过实际自由盒极限得到原无限格点版本。此处不能把总正场 \(G_q\) 换成 \(G_0\)，也不能从固定场渐近取得临界 \(q_N\downarrow0\) 的统一结论。对原规范均匀小场和 \(O(N)\) 分离，现有路径指数仅为 \(O_f(t^2/(N^2\chi_n))\)，不足以产生固定响应下降。

更直接地，对局域规范场，任何物理分量的偶 ghost 成本都不超过 \(d_2(b)\)。故在上述窗口内，仅继续改进偶 ghost 误差不会产生非高斯正幅度。固定损失必须在实际奇约束的图形核中体现。SFR17 保留了条件物理分量的场质量，作为下一步空间估计的精确入口。

无限全 Schwartz 的实际倾斜，先固定 \(N,T\)，再去自由外盒与固定源尾。随后逐个实 \(N\) 选择足够深的实际有限图，得到奇核对原局域倾斜方差的近似。没有外盒深度的定量速率，也没有断言一个独立的无限奇核极限。

## 6. PD：原临界迹律的有效作用量与完整场传递

### 6.1 保留密度 \(1/7\)，积分掉最大度五背景

取
\[
 S=\{x\in\mathbb Z^3:x_1+2x_2+3x_3=0\pmod7\}.
 \tag{B12.13}
\]
每个 \(s\in S\) 的闭星 \(\{s,s\pm e_1,s\pm e_2,s\pm e_3\}\) 划分整座格点。每个 \(Q=\mathbb Z^3\setminus S\) 顶点恰有一个 \(S\) 邻居，故 \(Q\) 的度数为五。删除顶点使原全格点剩余度数至多五时，闭星覆盖内点的计数说明密度至少 \(1/7\)；该最优性仅针对这一删除准则。

旧 MP 已支付严格的 \(\tanh\beta_c<1/4\) 及任意混合实场下度五图的 simple-path covariance 控制。PD 在每个实际 \(S\) 配置下使用这条一致估计，积分掉 \(Q\)。保留律
\(\nu=\mu_0|_S\) 是原临界自由态的真实边缘；临界的远程依赖仍在这个律里。

令 \(g_0(w)=E(M_w\mid\sigma_S)\)，用半径 \(R\) 的实际自由 Q 球和全部邻接保留 pins 定义局部条件均值，得到 \(g_R(w)\)。局部均值不是在少量保留自旋上的另一个条件期望，也不是线性保留自旋场。

### 6.2 不按源总体积支付局部化误差

已有 Q 条件收缩给局部均值误差 \(O(\rho^R)\) 和单 pin 影响 \(O(\rho^{|x-s|_1})\)，其中可取
\(\rho=2499/2500<1\)。两者取小产生完整影响核
\[
 b_R(z)\le C\rho^{\max(R,|z|_1)},\qquad
 \epsilon_R=\|b_R\|_1\le C(R+1)^3\rho^R.
\]
在实际依赖迹律上，若 \(F\) 的半增量被 \(a_s\) 控制，则
\(\ell_a\pm F\) 递增。FKG 因而给
\(\operatorname{Var}_\nu F\le\operatorname{Var}_\nu\ell_a\)。
再用原平移不变律中平移源的 covariance Cauchy–Schwarz，完整卷积尾被 \(\|b_R\|_1\) 支付。

对实源 \(|w|\le W\in\ell^1\)，任意实际有限原自由子图，得到
\[
 E(M_w-g_R)^2
 \le C_*\sum_{x\in Q}w_x^2+\epsilon_R^2 V_c(W).
 \tag{B12.14}
\]
残差 \(M_w-g_0\) 与迹函数正交，故两项不需要独立即可相加。原正源规范下，误差为
\(C_f/\chi_n+\epsilon_R^2\)。固定足够大的 \(R\) 给任意小的固定误差；要由这个界得到消失误差，仍须 \(R_N\to\infty\)。

对于真实非线性倾斜，正文构造四条共同更新的有限 heat-bath 链，将原律与非线性倾斜律分别夹在线性场端点之间。没有假定非线性倾斜仍 FKG。这支付 subGaussian、整个变换及固定混合矩误差。正源的全实压力还满足
\[
 |\log Ee^{hM_w}-\log E_\nu e^{hg_R}|
 \le h^2\!\left[
 \frac{C_*}{2}\sum_{Q}w_x^2+K\epsilon_R V_c(W)
 \right].
\]
一阶磁响应由凸差商和原 GHS 曲率控制另行推出，没有对压力不等式直接求导。没有假定 \(g_R\) 具有 Lee–Yang 性质。

### 6.3 显式指数可和的实际有效势

对每个完整保留配置，Q 系统的局部联合边界影响一致消失，故有唯一条件 Gibbs 律。它只说明被积掉的背景唯一，并不说明临界迹律唯一或快速混合。

通过有限 soft-pin 扰动，实际 trace 单点 log-odds 写成
\[
 \lambda_s(\tau)
 =\frac12\int_{-1}^{1}
   \sum_{j\sim s}\beta_c\,m_j^{s,u,\tau}\,du.
\]
它统一有界，远 pin 的响应指数衰减；原有限配分比的一致极限支付任意保留外配置下的相容 specification。

正文随后直接构造有效相互作用：按字典序把未来 spins 置 plus，令
\(\psi_s=(\tau_s-1)\lambda_s(\tau^{<s})\)，用半径 \(R\) 的过去截断差作相互作用层。对每个保留点，
\[
 \sup_x\sum_{A\ni x}e^{\alpha\,{\rm diam}(A)}
                 \|\Phi_A\|_\infty<\infty,
 \qquad 0<\alpha<-\tfrac12\log\rho.
 \tag{B12.15}
\]
有限 minus 构型的翻转配分比先给精确能量差，再由绝对可和与一致连续性推广到任意外配置，因而识别了实际迹律的边界 specification。不是把某个自由截断势猜作原有限迹律。

该势可取周期、整体反演偶。没有证明每个多体单项式系数非负，也没有证明其范数足够小。局部作用量本身不产生非高斯正幅度。

### 6.4 同一候选纯幂下的全 Schwartz 随机场

闭星分割给测试函数无关的有界观测
\[
 \Psi_{s,R}(\tau)=\tau_s+\sum_{|\delta|_1=1}m_{s+\delta,R}(\tau),
 \qquad |\Psi_{s,R}|\le7.
\]
\(R=\infty\) 时它有统一指数局部逼近；有限 \(R\) 时半径不超过 \(R+2\)。

对任意实 Schwartz \(f\)，把每个闭星内的源权移到中心的精确误差只有
\(f(x/N)-f(s/N)\)。梯度带来的 \(N^{-1}\)、原 \(\chi_n\le Cn^2\) 和完整 dyadic 源尾，使该误差的 subGaussian 参数为 \(O(q(f)^2N^3)\)，其中
\[
 q(f)=\sup_u(1+|u|_\infty)^6(|f(u)|+|\nabla f(u)|).
\]
现在使用题目原候选 \(c,\Delta\)，而非方差规范：
\[
 \Theta_{a,R}(f)=c\,a^{3-\Delta}\sum_{s\in S}f(as)\Psi_{s,R}.
\]
对所有实 \(a\downarrow0\) 和每个固定 \(1\le p<\infty\)，
\[
 \boxed{\ 
 \|\Phi_a(f)-\Theta_{a,R}(f)\|_p
 \le C_{p,c}q(f)
       [a^{3-2\Delta}+\epsilon_R^2a^{1-2\Delta}]^{1/2}.
 \ }
 \tag{B12.16}
\]
\(R=\infty\) 时为 \(O_f(a^{3/2-\Delta})\)。取
\(R(a)=\lceil|\log\rho|^{-1}\log(1/a)\rceil\)（至少为一），则
\[
 \epsilon_{R(a)}\le Ca(1+|\log a|)^3,\qquad
 a(R(a)+2)\longrightarrow0,
\]
同样给消失误差，并使物理作用范围趋零。

PD44 进一步在一个固定负阶 Hermite Hilbert 范数中给平方均值误差。三维 Hermite 基的 \(q(h_k)\le C\lambda_k^5\)，配上 \(\lambda_k^{-16}\) 权后留下可和的 \(\sum_k\lambda_k^{-6}\)。故耦合差在概率中趋于零于 \(\mathcal S'\)，不只是逐个测试估计。

如果其中一族有题面要求的极限律，另一族具有同一律；如果其中一族还有全部混合矩极限，任意固定 \(L^p\) 误差和该族的高矩有界性传递全部这些矩。这个等价接口保留同一个候选 \(c,\Delta\)，但没有证明任何候选确实收敛。

## 7. LSD：精确标量条件化为何仍保留微观漂移

令原 rate-one heat-bath 生成元为 \(L\)，局部 DLR score 为
\[
 D_x=\sigma_x-\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),
 \qquad B_N=-LM_N=\sum_xw_{N,x}D_x.
\]
旧 3.3.2 DS 的明确原格点证明给 score covariance 的有限范围及严格正的零频系数 \(s_D>0\)；本批作者与指定 reviewer 各自在实际采用的 §§1–3 重构这条输入。它不作为本批新发现。

新命题选择一个固定合法探针：
\[
 f_\alpha(u)=\psi(u)e^{\alpha\cdot u},
 \qquad 0\ne\psi\ge0,\quad\psi\in C_c^\infty .
\]
对几乎每个固定 \(\alpha\)，其采样权在每个正整数 \(N\) 和一个满测度的实 \(N\) 集上有理独立。因此精确的 \(M_N\) 值就编码了其所有非零权重处的 spins。该 \(\alpha\) 可任意接近零，探针只选一次；没有每尺度调整源。

源外邻居不能从 \(M_N\) 解码。正文在原无限态中保留它们：若一个正权点有零权邻居，非负光滑 \(f\) 在该零点梯度为零，故这个正权至多 \(C_fN^{-2}\)。所有此类权的平方和为 \(O_f(N^{-1})\)，无需假定边界表面积或零集规则。

写 \(Q_N=\sum w_N^2\)、\(C_N=E[B_N\mid M_N]\)。于是
\[
 E(B_N-C_N)^2\le C_fN^{-1},\qquad
 \operatorname{Var}C_N/Q_N\longrightarrow s_D.
\]
又有 \(E(C_NM_N)=\kappa Q_N\)，其中
\(\kappa=E[1-\tanh^2(\beta_c\sum_{y\sim0}\sigma_y)]>0\)。
最小二乘斜率为 \(\lambda_N=\kappa Q_N/V_N\)。定义
\[
 Y_N=M_N/\sqrt{V_N},\qquad
 \mathcal T_N=C_N/(\lambda_N\sqrt{V_N}).
\]
沿前述好尺度，
\[
 \frac{Q_N}{V_N}\|\mathcal T_N-Y_N\|_2^2
 \longrightarrow s_D/\kappa^2,\qquad
 \|\mathcal T_N-Y_N\|_1\asymp_f\sqrt{V_N/Q_N}
 \asymp_f\sqrt{\chi_n}.
 \tag{B12.17}
\]
第二个结论有独立证明：条件 Jensen、真实 score 尾界和原四阶上界给回归余项的四阶矩至多 \(536Q_N^2\)，再与正二阶量作 Hölder 插值。不是由大 \(L^2\) 范数推断大 \(L^1\)。

然而，对每个 \(\|g\|_\infty\le1\) 的 Lipschitz 测试，
\[
 |E[(\mathcal T_N-Y_N)g(Y_N)]|\le\operatorname{Lip}(g)+1.
 \tag{B12.18}
\]
提取大 \(L^1\) 余项的测试必须越来越剧烈地分辨精确离散源值。故 (B12.17) 不给 Wasserstein 下界，也不否定 Gaussian 极限。它否定的是这一自然局部漂移回归余项在无正则化范数中消失的尝试。

有限 Gaussian 观测噪声的 decoder 结论另有明确最小间隙条件。精确源像的最小间隙 \(d_N\) 只得到指数小的上界，未得到任何有用下界，故不能把编码障碍提升为多项式分辨率的障碍。旧平滑投影、white-noise 和 semigroup 结果保留原归属。真实 carré du champ 与 \(\sum_xw_x^2(1-m_x^2)\) 虽同均值，但不是同一随机量；正文恢复了与 \(M^2\) 配对时的正确区别。

## 8. 来源核读、停止的重复路线与下一入口

### 8.1 本批新的原文读取

OSG 的 Cayley 步采用经典多变量 Lee–Yang contract。root 成功读取 Barry Simon 的 [实际 arXiv PDF](https://arxiv.org/pdf/2111.00650)，其头部为 2111.00650v1；完整核过 §3 有限模型、spin-one-half 范围、PN 定义及 Theorem 3.1。指定 reviewer 另行取得并核对同一相关原文。没有宣称全文或 Lieb–Sokal 的完整历史证明已重新阅读；此前失败的版本化、作者页及出版商路径均记录在 OSG 交接。

SFR 作者实际读取 Ott 的 [1810.06869v2](https://arxiv.org/pdf/1810.06869v2) 中所需 current、switching、Lemma 3.2 与 Appendix A.1。root 的指定 review 独立读取这些相关公式和完整局部证明，并实际查看印刷页 6、10、26。p.6 将严格正偶数类的权重显示为 \(\cosh J\)，而 p.26 条件概率使用正确的 \(\cosh J-1\)；新稿从原始 factorial 权重推导，未采用该局部显示差异。没有把固定正场渐近的未读部分当作临界小场输入。

PD 继承旧 MP 已审的严格 transmission 和 mixed-field proof，未重复 FSS 或 Watson。LSD 的本批新内容是固定探针、原无限源边界和条件回归误差；DLR score 的 coercivity、早先平滑和 white-noise 结果都已归还其来源。

### 8.2 其他 unit 的本批范围核对

数学 intake 固定在 bc175f5bff3d515466877fba44e8a886c1953bf3。root 全文读了 3.3.3 的 Gaussian 混合局部 IIC meeting 主稿及审票、唯一无限 IIC 分量与几乎必然相交主稿及审票，另读 3.3.8 的 magnetic-path-obstruction 主稿及审票，以及 query-zero-batch-09 主稿。

3.3.3 的固定根 reference 几乎必然相交，仍没有原尺度首次相遇半径的统一控制；局部 meeting 的正参数也没有原下界。有限物理源到 IIC 的一侧转移及额外 vacuum 成本须独立支付。OSG 的固定源扇区没有替这些步骤付费。

3.3.8 的固定 summable 正场路径障碍与 \(\ell^1\) 比较保留了源固定后的极限顺序。SFR 的平方和成本比较的是实际场的奇核，不能被解释成把对 \(G_0\) 的 \(\ell^1\) 成本换成 \(\ell^2\)。其 query-zero 工作研究对未改变自旋配置作 importance 查询的观测通道，OSG 则是实际磁场 current 的插入边缘；有限 query Poissonization 的零点障碍不被移植到后者。

LSD 作者完整读了相关 3.3.7 semigroup/configuration-potential 与 3.3.2 score/smoothing 文件；SFR 作者完整核读 3.3.2 homogeneous-field-variance-budget 主稿及审票。谁实际读了哪些内容，由交接分别记录。root 不因收到作者的来源摘要而取得相同读取身份。

### 8.3 证据驱动的后续投入

接下来最具体的正幅度对象，是原规范场中的奇点半计数、实际奇约束下的物理分量以及其相互作用。需要新的尺度信息来证明固定非泊松或非线性余量；仅重复估计偶 ghost 的平方和成本不会解决这个余量。

周期 trace 提供另一条真正保留原场的入口：研究实际诱导作用量及有界 \(\Psi\) 的集体四阶响应。其局部作用量和正确边界已经付清，不必再退回删点后丢失原方差的图。关键仍是可累积的宏观非线性，而不是某个局部多体系数的形式存在。

对局部漂移路线，继续工作必须控制与平滑测试的配对，或选择有实际分辨率的条件化。已证明的精确编码障碍应被保留，避免再把相同的大微观回归范数当成新的非高斯证据。

这些下一入口互不作为对方尚未证明的假设。没有独立正幅度时，零点证书、泊松判据和有效作用量都不能单独宣布完整题面完成。

## 9. 批次、并发成果与发布范围

前一已发布自身批次为 60ba64860e3fa9414f83d673532a0076c490d4d3，自身子树为 276221bef8a376f19c82be0c043e947366f49997，共 217 件。216 件旧非 README 文件保持原字节；本批只更新自身 README 并添加新证明、交接、审查、报告与索引。

初始远端 compare API 返回 223 个文件记录，涉及五个变化研究子树；这不被称为一次新重建的完整 recursive leaf diff，也不是 223 份数学阅读。整合前远端为 0c7f9cd6f8fe60090d97f31fb9605d104a560dd3，root/research 非递归目录显示 3.3.3、3.3.4、3.3.5 自 intake 后继续改变，自身子树和仓库 guide 不变。这些新变化按其精确树身份保留，未从标题新增数学前提。

实际发布以届时最新 main 的完整 root/research 子目录为底，只替换本 unit；使用 expected-head 更新，不强制覆盖。后续提交标识和验证结果保存于实际发布回执，不预写一个尚不存在的 commit。本批不删除并发任务的成果或未提交文件。

原题、假设、来源范围、失败尝试与审查修订都保留在可接续文件中。完整非高斯共形标度极限继续保持 OPEN。
