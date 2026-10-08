# 独立复核：串联细分、任意局域平均与实际位置场

日期：2026-10-09。复核者：reflection_stress 分支。对象：
[series-decoration.md](series-decoration.md)，root 第二批主稿。
复核者完整阅读主稿，独立重建 source compensation、Poincaré–\(H^{-1}\)、
条件 Ising 回归、三个误差项以及固定负阶 Hermite 范数。未修改作者文件。

**判断：本复核范围已经闭合。** SD1、SD8–SD22 及 SD23–SD30 的实际 Ising 应用成立，
保留其明确量词。作者已经采用并展示 SD15 的无限格点变分证明，
并以 SD33a 明确指定旧自旋混合矩的响应，排除了未指定随机耦合的逐样本导数解释。
复核者已读回这两处修订，均正确。后增 SD33b 的 characteristic-functional response
包含本分支的推导贡献，故不计入本人的独立复核范围；它另由 weyl_contact 独立审查。
本复核不将一个格距内的变化升级为有限特殊共形变换。

## 1. Gaussian domination 的来源范围与系数

独立查阅了 FILS 原始预印本的 §4：
[IHES P/78/224](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1978-1980/P_78_224/P_78_224_web.pdf)，
Gaussian domination 定义 (4.11)、Proposition 4.5 和 Theorem 4.6。
其 site-shift 定理适用于此处的共同 Ising 单自旋先验和偶周期最近邻格点。
Prop 4.5 还把正耦合的一般 bond shifts 化到 site gradients；主稿只用后者，
不需要采用额外推广。

另核对 Biskup [math-ph/0610025](https://arxiv.org/pdf/math-ph/0610025) §5.2，
Theorem 5.6、(5.27)–(5.29) 的完整零总荷指数矩，而非只截取其二阶红外结论。
该文作为常数约定的交叉检查，原始定理的来源仍是 FILS。

主稿采用每条无向边一次的约定，故
\[
 -{\beta\over2}\sum_e(\nabla\sigma-\nabla h)^2
 =-{\beta\over2}\|\nabla\sigma\|^2
   +\beta\langle Lh,\sigma\rangle
   -{\beta\over2}\|\nabla h\|^2.
\]
代入 \(Lh=tj/\beta\) 正得
\[
 E e^{t j\cdot\sigma}
 \le \exp\!\left[{t^2\over2\beta}\langle j,L^{-1}j\rangle\right].
\]
常数由此直接确定；文献中 ordered-edge 或 normalized walk 的常数不能照抄。

独立核读 ADS
[arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)
的 Theorem 1.2、Corollaries 1.4–1.5 和 Appendix B Proposition B.1：
它们确实给最近邻三维 \(\beta_c\) 的零自发磁化及唯一 Gibbs 态。
Appendix A Proposition A.1 给 plus 态的局域 mixing。
因此 periodic torus 的任意局部子极限与题面的自由态相同。
没有引入未证的三维临界指数或标度极限。

## 2. 非零总荷：必须去掉零模，但主稿已经支付

对有限 \(j\)，令 \(Q=\sum j\)、
\(j_R=j-Q\rho_R\)，其中 \(\rho_R\) 是大立方体的概率权。
主稿用的 Fourier 分割是
\[
 \mathfrak E(q)\le C\{\varepsilon\|q\|_1^2
                  +\varepsilon^{-2}\|q\|_2^2\}.
\]
三维低频积分 \(\int_{|k|\le\varepsilon}|k|^{-2}\,dk\) 为 \(O(\varepsilon)\)，
故取 \(\varepsilon=R^{-1}\) 得 \(\mathfrak E(\rho_R)=O(R^{-1})\)。
在这个非负二次型中 Cauchy–Schwarz 给
\[
 |\mathfrak E(j_R)-\mathfrak E(j)|
 \le 2|Q|\sqrt{\mathfrak E(j)\mathfrak E(\rho_R)}
       +Q^2\mathfrak E(\rho_R)\to0.
\]
不需要把交叉项声称为 \(O(R^{-1})\)；显示的趋零已足够。

由 zero critical magnetization 和 mixing，
\(\rho_R\cdot\sigma\to0\) 于 \(L^2\)。
其绝对值至多一，而 \(\|j_R\|_1\le2\|j\|_1\)，
所以固定 \(j,t\) 的指数有共同确定性界，可以传递整个 mgf。
这是合法地得到 SD8 的步骤，不能仅以三维 Green 函数有限而丢掉 torus 零模。

对 \(\ell^1\) 源的延拓也成立。SD6 取 \(\varepsilon=1\) 给
\(\mathfrak E(q)\le C\|q\|_1^2\)，因而 \(\ell^1\) 截断尾的能量趋零；
自旋和本身在固定 \(a\) 下有确定性的绝对收敛。

## 3. 局域 averaging 的准确变分证明

对 row sums 为一、column sums 至多 \(\kappa\)、range \(M\) 的非负核 \(A\)，
将 \(x\) 所在 side-\(M\) 立方体扩大成 side-\(3M\) 连通块 \(Q^*\)。
直接比较 \(h_x,h_y\) 与 \(h_{Q^*}\)，或使用主稿的两块均值分解，
都给
\[
 \sum_{x,y}A_{xy}(h_y-h_x)^2
       \le C(1+\kappa)M^2\|\nabla h\|_2^2.
 \tag{V1}
\]
endpoint 项分别使用 row 与 column budget；相邻块平均值之差用
discrete cube Poincaré，扩大块重叠数是维数决定的常数。
不要求 \(A\) 平移不变或 microscopically smooth。

令 \(q=(A^T-I)f\)，\(f\) 有限支持。准确的 dual identity 是
\[
 \langle q,h\rangle=\sum_{x,y}f_xA_{xy}(h_y-h_x).
\]
因此 Cauchy–Schwarz 和 V1 给
\[
 |\langle q,h\rangle|
 \le C\sqrt{1+\kappa}\,M\|f\|_2\|\nabla h\|_2.
 \tag{V2}
\]
可直接使用无限格点变分公式
\[
 \mathfrak E(q)^{1/2}
 =\sup_{h\in c_c,\ \|\nabla h\|_2>0}
       {|\langle q,h\rangle|\over\|\nabla h\|_2}.
 \tag{V3}
\]
Fourier Cauchy–Schwarz 给 V3 的一个方向。反向可取
\(h_\varepsilon=(L+\varepsilon)^{-1}q\)；
先在 \(\ell^2\) 中截断为有限支持（\(\nabla\) 是 \(\ell^2\) 上有界算子），
再令 \(\varepsilon\downarrow0\)。谱积分给
\(\langle q,h_\varepsilon\rangle\to\mathfrak E(q)\)、
\(\|\nabla h_\varepsilon\|_2^2\to\mathfrak E(q)\)。
这就证明 SD15。

**已实施修订。** 初稿 SD15 的“可以先周期化到 torus”路径不是必要依赖。
任意非平移不变 \(A\) 的周期化须另检查 column budget；
作者已将正文改为 V3 的完整无穷格点证明，复核者读回确认。
SD14 对本来定义在 torus 上、满足相同 row/column 条件的核仍成立。

## 4. SD19 的三个误差分别成立

误差必须按主稿 SD20 的 \(N,D,R\) 分开，因为它们使用不同结构：

| 项 | 已核实的机制 | 尺度 |
|---|---|---|
| 条件噪声 \(N\) | 给定原 \(\sigma\) 后独立，\(\zeta\) 的区间长度至多 \(2C_0\)，条件 Hoeffding | \(C|b_a|a^{-3/2}\) |
| 平均差 \(D\) | V2–V3 与完整 signed-source mgf | \(C|b_a|M a^{-3/2}\) |
| 实际位置差 \(R\) | \(aM\le1\) 给 \(|\delta_x|\le CaM p_8(f)(1+|ax|)^{-8}\)；列和与 range 把它转成同型 signed source | \(C|b_a|M a^{-3/2}\) |

特别是 \(R\) 不必零总荷。SD12 从 full mgf 给其所有有限 \(L^p\)，
避免对带符号且微观粗糙的 source 误用逐项 Wick 正性。
conditional noise 不要求其与原 \(\sigma\) 独立。
Theorem 4.1 的逐测试误差本身确实不需要原场的统一矩或紧性。

## 5. SD21 确实得到共同的分布拓扑

Hermite 下标 \(\nu\in\mathbb N^3\)，\(|\nu|=m\) 的个数为 \(O((1+m)^2)\)。
若 \(p_8(e_\nu)\le C(1+|\nu|)^{s_0}\)，则
\[
 \sum_\nu(1+|\nu|)^{-2(s-s_0)}<\infty
 \quad\hbox{当 }s-s_0>3/2.
\]
因此 SD21 给同一个负阶 oscillator Sobolev 空间中的 \(L^2\) 收敛。
例如用 weighted Sobolev embedding 与 oscillator 的坐标/导数估计，
可以取某个固定整数 \(s_0\)；不需要其最优值。

固定 \(a\) 下，bounded sampling displacement 确保任何紧集只含有限个采样点
（计 multiplicity），总数有多项式增长，所以各个场已是 tempered distribution。
SD21 的有限期望级数给其差几乎处处属于上述 Hilbert 空间；
Hermite 展开在 Schwartz 空间收敛，保证该 Hilbert 向量与原分布一致。
该空间连续嵌入强 \(\mathcal S'\)，故结论确实超过逐个测试函数的收敛。

已有原场 law 的传递合法。SD22 的多项式矩传递则另外需要原场在
Hölder 使用阶数上的统一矩；主稿已经明确保留，未由小耦合误差凭空产生那些矩。

## 6. 真正 Ising 细分、端点与响应量词

独立重算两端条件和：
\[
 \sum_{\tau=\pm1}e^{K_1\sigma_x\tau+K_2\tau\sigma_y}
 =2\cosh K_1\cosh K_2(1+uv\,\sigma_x\sigma_y).
\]
\(uv=\tanh\beta_c=t\) 时，原端点 Gibbs 权恰恢复。
每个新自旋只接自己的两个旧端点，故给定旧自旋后的独立性是精确的。
以 finite free box 的内部边细分，递增穷竭得到指定原自由态的边缘；
没有更换原模型的边界条件。

条件均值的两个系数
\[
 A={u(1-v^2)\over1-t^2},\qquad
 B={v(1-u^2)\over1-t^2},\qquad
 q={u+v\over1+t}
\]
及解出的
\[
 u^2={t[1-(1-t)\theta]\over t+(1-t)\theta}
\]
均正确。对 \(\theta\in(0,1)\)，\(t<u,v<1\)，对应耦合有限且严格正；
\(q\ge2\sqrt t/(1+t)\) 使 normalized auxiliary spin 统一有界。
\(\theta=0,1\) 会使其中一个耦合趋于无穷，不能不加说明地包含在有限耦合命题。
当前主稿已经使用开区间；任意接近端点仍不破坏场误差的常数。

实际位置 \(a(x+\theta_xe_1)\) 与条件均值采用同一个 \(\theta_x\)。
column sum \(1-\theta_y+\theta_{y-e_1}\le2\) 正确。
场只计一个 calibrated new spin per old cell 的 convention 已明确，
没有把增加顶点后自然出现的倍数幅度吞进未说明的规范常数。

### §6 已明确的 response

令
\[
 Y_a(s,f)=E[\Psi_a^{\rm dec}(f)\mid\sigma]
 =b_a\sum_x f(z_x)
       [(1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1}].
\]
对一致有界 \(\dot\theta_x\)，在固定 \(a\) 下逐项求导给
\[
 \begin{split}
 \partial_sY_a
 ={}&b_a\sum_x\dot\theta_x f(z_x)
                     (\sigma_{x+e_1}-\sigma_x)\\
 &+b_a a\sum_x\dot\theta_x\partial_1f(z_x)
                     [(1-\theta_x)\sigma_x+\theta_x\sigma_{x+e_1}].
 \end{split}
 \tag{V4}
\]
第一项是 SD10，第二项是 SD12 加 column budget，故
\[
             \|\partial_sY_a(s,f)\|_p
             \le C_{p,f}|b_a|a^{-3/2}.
 \tag{V5}
\]
对任何固定的旧自旋 observable \(H(\sigma)\)，
\[
 \partial_sE[\Psi_a^{\rm dec}(f)H]
       =E[(\partial_sY_a)H],
\]
再用 Hölder 即可。主稿 SD31 的 conditional score 和显式 \(q^{-1}\) 导数
合起来正是 V4；只保留 score 会误含 uncalibrated amplitude 的变化。

V5 是一个清楚可证的实际 field response；修订后的 SD33a 正是此式
对 fixed old-spin observable 的配对及 Hölder 界，已读回确认。
它不等于在未规定的共同随机路径上逐样本微分 \(\tau_x(s)\)。
若要声称全部新自旋多项式或 characteristic functional 的参数导数，
应另外展示条件乘积的微分及其新插入接触项，不能单由 SD33 略去。
作者后增的 SD33b 采用这类另行推导；因本分支参与发现，该块交由另一分支独审，
本记录不把贡献者自检当作独立复核。

## 7. 对原题的限度

原题 \(b_a=c a^{3-\Delta_\sigma}\) 下，
\(\epsilon_a=cM_a a^{3/2-\Delta_\sigma}\) 正确；
两种 SD35 条件等价。
对于 \(M_a\asymp a^{-1}\) 的有限物理位移，现有预算不消失。
这不是实际响应的下界，也不是 SCT 的反证。
逐次重新选 core 的 law 没有已证的 homogeneous nearest-neighbor 形式，
所以不能把 range-one 的精确 decimation 无限次复用而忽略变化的 core。

本复核支持其为一项新的、可接续的实际图形变控制：
局域微观 representatives 的差在所有有限 \(L^p\) 和一个共同分布 Hilbert 范数中趋零，
并保持原题指定的态和归一化。
它没有建立固定纯幂全族极限、非高斯性、原始应力或有限 Möbius 协变。
