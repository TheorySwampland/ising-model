# 第三批：实际应力候选、无条件应变估计与微观形变

日期：2026-10-09（Asia/Shanghai；UTC 2026-10-08）。Unit：Ising 3.3.10。研究负责人：Lacia。

## 1. 本批推进了哪一步

本批从真实四点格点环流的 Gibbs 响应中构造出一个**明确的有界双线性张量 \(Q^0\)**，在原题指定的临界自由态中证明它对任意逐点无迹、有符号张量源的体积一致二阶界。由此，离散应变替换为连续应变的整个张量误差已经无条件为 \(O(\sqrt a)\)。这一步不再需要尚未证明的目标归一化二阶矩或 bubble 小量。

环流到这个候选的剩余差也已变成一个明确可计算的函数：**完整 RN 密度比减去其对数差**。其局部外壳投影在实际 \(\beta_c\) 态中严格非零，并含至少四次自旋的成分。因此直接把指数线性化或把余项删除为纯 core 接触均不可行；它在固定宏观场探针下的消失或重整化仍待证。

另外两项实际形变估计分别说明：密集微观重排可以使完整 Gibbs 记录趋于完全可区分，同时平滑自旋场的差仍有尖锐小量；而原图上的真正最近邻耦合变化，即使消去一个 checkerboard 子格，完整保留记录仍保有固定比例的信息。这两者共同要求后续比较直接针对所需的场观测量和实际响应，清楚区分改图、改有效耦合与纯条件接触。

**完整题面仍未解决。** 本批没有建立固定纯幂的非零全网格场极限、非高斯性、实际完整应力 Ward 恒等式或特殊共形协变。以下“无条件”始终指所列估计在指定原临界自由態中成立，不是指完整共形结论。

| 本批结果 | 已闭合范围 | 仍需的连接 |
|---|---|---|
| 实际环流到明确 \(Q^0\) | 真实非负 pair-coupling 路径、精确双线性应变恒等式、完整张量 \(O(\sqrt a)\) 一致性误差 | 非线性 RN 余项的宏观混合消失或重整化 |
| 实际剪切的有符号估计 | 全部无迹分量的普通方差；非对角剪切的二维谱余项及两个指定法向的真实 OS 范数 | raw 应力 \(O(1)\) 范数、非零 Ward 幅度、第三法向缺口 |
| 密集微观重排 | 实际图端点的 \(O(a^{5/2-\Delta})\) 场差、匹配 \(L^2\) 下界；实际耦合路径的体积阶信息曲率 | 有限物理形变及变化核心律上的可迭代估计 |
| 原耦合的保留记录 | 任意有符号 NN 切向量的 Fisher 下界、非线性双向 KL 比例、局部精确检测探针 | 固定平滑场的响应及应力/迹匹配 |

## 2. 从实际环流获得一个具体张量

完整证明：[loop-action-response.md](../work/loop-action-response.md)。独审：[review-loop-action-response.md](../work/review-loop-action-response.md)。

设 \(\pi\) 是 \(ij\) 平面上一个 elementary plaquette 的有向四周期，约定 \((T_\pi\sigma)_x=\sigma_{\pi^{-1}x}\)。以 Gibbs 指数 \(K=\beta_c\sum_{\{x,y\}}\sigma_x\sigma_y\) 的有限差定义

$$
\Delta_p^+=K(T_\pi^{-1}\sigma)-K(\sigma),\qquad
\Delta_p^-=K(T_\pi\sigma)-K(\sigma),
$$

$$
S_p=e^{\Delta_p^+}-e^{\Delta_p^-},\qquad
D_p=\Delta_p^+-\Delta_p^-.
$$

每条 \(K+s\Delta_p^\pm\)、\(0\le s\le1\)，都是实际非负 pair-coupling 路径；重连边长至多两个格距。两者切向量的有符号差不另外冒充一个允许所有符号的铁磁路径。

由这些实际切向量推得

$$
Q^0_{ii}(x)=\frac{\beta_c}{2}
\bigl[1-\sigma_{x-e_i}\sigma_{x+e_i}\bigr],
$$

$$
Q^0_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)
=\frac{\beta_c}{2}
\bigl[\sigma_{x+e_i}\sigma_{x+e_j}
-\sigma_x\sigma_{x+e_i+e_j}\bigr],
\quad i<j,\quad Q^0_{ji}=Q^0_{ij}.
\tag{B3.1}
$$

对角分量在顶点，非对角分量在真实半格中心，依赖自旋的物理半径至多 \(a\)。\(T_a^0(E)\) 按完整对称张量收缩，非对角分量计两次；没有未经估计把全部位置挪回顶点。

对紧支光滑 \(h\)，令 \(v_h=(\partial_jh)e_i-(\partial_ih)e_j\)。将 \(h\) 放在 plaquette 中心并对其差分得到准确无散度的边流 \(J\)。其相容离散对称应变 \(e^a[h]\) 满足逐顶点 \(\operatorname{tr}e^a=0\)，且

$$
\frac1{2a^2}\sum_p h_pD_p+T_a^0(e^a[h])=0
\quad\text{逐配置成立}.
\tag{B3.2}
$$

这是有限边矩阵恒等式
\(\sum hD=\frac{\beta_c}{2}\sigma^\mathsf T[\mathsf N,\mathsf A_h]\sigma\)
的分量展开。邻接矩阵与反对称边流矩阵固定了符号、对角常数、非对角的双计数和应变中的 \(1/2\)。它不假设连续自旋作用量或连续应力存在。

### 2.1 完整无迹源的原模型估计

令

$$
Q_{ij}(x)=\sigma_x\sigma_{x+e_i+e_j}
-\sigma_{x+e_i}\sigma_{x+e_j},
\qquad
Z_{ij}(x)=\sigma_{x-e_i}\sigma_{x+e_i}
-\sigma_{x-e_j}\sigma_{x+e_j}.
$$

本批分别证明，对任意有限有符号源 \(h\)，

$$
\mathbb E|Q_{ij}(h)|^2\le C\|h\|_2^2,\qquad
\mathbb E|Z_{ij}(h)|^2\le C\|h\|_2^2.
\tag{B3.3}
$$

前者利用坐标 \(e_i,e_j\) 的两个反射奇性；后者利用原生对角法向 \(e_i-e_j,e_i+e_j\)，先在指标二子格的两个 coset 上分别证明，再用普通 \(L^2\) 合并。两种证明均保留滞后一的共享平面自旋，先取得完整切向协方差矩阵的符号，再由两次普通切片及一维 \(G^2\) 可和性完成。**没有相乘两个 OS 商空间。**

因为任意逐顶点无迹源的对角部分可以准确写成两个 \(Z\) 差，B3.3 给

$$
\boxed{\quad
\mathbb E|T_a^0(E)|^2\le C\|E\|_{\ell^2}^2,
\qquad \operatorname{tr}E(x)=0.
\quad}
\tag{B3.4}
$$

这里系数范数保留各分量真实位置和完整张量双计数。\(T_a^0(E)\) 在原立方自由态下准确中心化。

中央差分在各真实位置给
\(e^a[h]-e(v_h)=O_{\mathcal S}(a^2)\)，两端都逐顶点无迹。系数的平方和为 \(O(a^4a^{-3})=O(a)\)，因此

$$
\boxed{\quad
\|T_a^0(e^a[h])-T_a^0(e(v_h))\|_2
\le C_h\sqrt a.
\quad}
\tag{B3.5}
$$

这是本批直接关闭的原模型误差。旧的绝对协方差预算只有
\(C\sqrt{a\mathcal B(C/a)}\)，需要附加 bubble 小量才能消失；新证明用真实无迹抵消去掉了该前提。对外部变量 \(F_a\) 配对时仍有准确代价
\(C_h\sqrt a\,\|F_a\|_2\)，并未由此产生归一化自旋场的统一高阶矩。

完整证明：[shear-spectral-estimate.md](../work/shear-spectral-estimate.md)、[diagonal-shear-variance.md](../work/diagonal-shear-variance.md)。核查实际无限体积来源与谱基础的 [root 审查](../work/review-shear-source-foundation.md) 和 [对角独审](../work/review-diagonal-shear-variance.md) 分别保留适用范围。

## 3. 非线性余项成为明确的动力学义务

定义

$$
\mathcal N_a(h)=\frac1{2a^2}\sum_ph_p
\left[e^{\Delta_p^+}-e^{\Delta_p^-}
-(\Delta_p^+-\Delta_p^-)\right].
\tag{B3.6}
$$

精确恒等式是
\(\mathcal A_a(h)+T_a^0(e^a[h])=\mathcal N_a(h)\)。
再用第二批已经审过的环流/平移源匹配，在实际统一 Schwartz 矩前提 (M) 下，对任意固定、允许重叠的场乘积 \(F_a=\prod_r\Phi_a(f_r)\)，

$$
\left\langle[\mathcal P_a(v_h)-T_a^0(e(v_h))]F_a\right\rangle
=-\langle\mathcal N_a(h)F_a\rangle
+O\!\left(a^2+b_a^2a^{-3}+\sqrt a\right).
\tag{B3.7}
$$

题面 \(b_a=c a^{3-\Delta}\)、\(1/2<\Delta<1\) 使三个显式误差都消失。剩余的 \(\mathcal N_a\) 是一个已经给出完整自旋公式的对象。

### 3.1 为什么不能直接线性化或删除它

固定四个 core 自旋以外的配置，四个外壳场分别为 \(A_0,\ldots,A_3\)，每个由四个不同外邻点相加。设
\(C(A)=\mathbb E[D_p\mid\text{exterior}]\)。
对于一个具体可实现的外壳 \(A=(4,2,0,0)\)，令 \(u=e^{2\beta}>1\)，完整四自旋求和给

$$
C(4,2,0,0)
=\frac{8\beta(u-u^{-1})^3}
{4u^{-3}+5u^{-1}+3u+3u^3+u^5}>0.
\tag{B3.8}
$$

同时 \(\mathbb E[S_p\mid\text{exterior}]=0\)，故
\(\mathbb E[S_p-D_p\mid\text{exterior}]=-C(A)\)。
原模型有限能量保证该外壳事件有严格正概率，因此局部余项的普通 \(L^2\) 范数及一个外壳插入都有明确正下界，适用于实际 \(\beta_c\)，不是只在某个数值测试温度成立。

\(C\) 对循环置换不变、对反射变号、对全局自旋翻转为偶。若它是外壳双自旋作用，组内平均和循环平均后只剩反射偶的二次不变量，矛盾。因此它有至少四次的非零 Walsh 成分。要在给定插值中保持外壳边缘，唯一反项为
\(-\log[Z_s(A)/Z_0(A)]\) 加常数，其切向量不能只靠外壳 pair couplings 完成。

这个下界的插入距离只有固定格距。它没有证明 B3.6 的宏观混合极限非零；也不排除改变条件路径或引入正确多自旋重整化。后续应控制 B3.7 的实际有符号和，不能再用“网格很小”线性化每个 \(O(1)\) 的能量跳跃。

### 3.2 裸幅度与完整应力仍需区分

没有先验证 \(Q^0\) 的 Ward 幅度，便不能要求它的系数必为一。除直接证明 \(\langle\mathcal N_a(h)F_a\rangle\to0\) 外，一个合理的待检验目标是找到同一个与 \(h\)、外源个数及全部 \(f_r\) 无关的有限非零常数 \(Z_T\)，使

$$
\left\langle
\left[\mathcal N_a(h)-(1-Z_T)T_a^0(e(v_h))\right]F_a
\right\rangle\longrightarrow0.
\tag{B3.9}
$$

这只是把允许的幅度重整化写清楚，并非已证明存在 \(Z_T\)。若还需其他明确局域混合项，应连同其系数、支持和全部混合量词给出。即使无散度方向全部闭合，迹/Weyl 接触、纵向部分及 SCT 连接区域仍是另外的原模型义务。

## 4. 同一个非对角剪切的真实反射收益

对 \(Q_{12}\)，B3.3 给有界非负普通协方差乘子 \(F_Q\)。本批进一步证明，存在有界可测非负 \(\kappa(k_3)\) 使

$$
|F_Q(k)-\kappa(k_3)|
\le C[(1-\cos k_1)+(1-\cos k_2)].
\tag{B3.10}
$$

证明使用**同一个实际源**的负坐标 Hausdorff 谱尾、正对角谱尾及指标二子格的两个 alias。坐标 plaquette 的反射锚点位移令安全尾长为五，对角尾长为四。先逐个好 \(k_3\) 构造二维连续代表，再取零纤维；没有任意定义一个尚未构造的零频值。

若 source 的全部自旋端点严格位于法向 \(e_1\) 或 \(e_2\) 的正半空间，B3.10 中仅沿第三轴卷积的项与反射 source **准确不相交**，于是

$$
0\le\|Q_{12}(h)\|_\theta^2
\le C\sum_x\bigl(|h_{x+e_1}-h_x|^2+|h_{x+e_2}-h_x|^2\bigr).
\tag{B3.11}
$$

对同一 OS 空间里的任意外态 \(P\)，混合界为右侧平方根乘 \(\|P\|_\theta\)。因此控制的是实际 source 范数，保留了完整外态；不是把真空一侧消失替代成所有混合插入。

对尺度 \(R=a^{-1}\) 的光滑 raw 体源，其反射平方范数从普通体积阶 \(O(R^3)\) 降为 **\(O(R)\)**。这还不是维数三 raw 应力所需的 \(O(1)\)，也没有非零响应下界。法向 \(e_3\) 时 \(\kappa(k_3)\) 可以连接两侧，当前没有同类结论。对角补充 B3.4 只给普通方差，不把它自动升级为所有法向的 Dirichlet 界。

完整谱证明及独审：[主稿](../work/shear-spectral-estimate.md)、[谱/alias 独审](../work/review-shear-spectral-estimate.md)、[基础与外态审查](../work/review-shear-source-foundation.md)。方法明确保留 unit -2 的协方差切片和 unit 3.3.5 的正转移/alias 来源；本批独立重建其在当前 \(T_{2g}\) 源上的符号与量词。

## 5. 密集微观重排：场差有尖锐小量，完整记录却分离

完整证明与独审：[dense-remeshing.md](../work/dense-remeshing.md)、[review-dense-remeshing.md](../work/review-dense-remeshing.md)。

在固定物理箱内，对 anchors 位于 \(4\mathbb Z^3\) 的 \(N_a\asymp a^{-3}\) 个 plaquette 同时循环置换，记乘积为 \(\Pi_a\)。所有 core 及其二十点邻域互不相交。每个移动自旋只移一格；端点图真实地重连每块十六条边，仍是单位正耦合、与原图同构的有限范围图。

在原临界态上使用准确耦合 \(T_{\Pi_a}\)，得到

$$
\boxed{\quad
\|\Phi_a(f)\circ T_{\Pi_a}-\Phi_a(f)\|_p
\le C_{p,f}|b_a|a^{-1/2}
=O(a^{5/2-\Delta}),\quad p<\infty.
\quad}
\tag{B3.12}
$$

这是比第二批一般局域平均多一阶网格的收益。源
\(j_x=f(a\Pi_a x)-f(ax)\)
在**每个小块分别**总和为零，块内 Poincaré 使其 lattice \(H^{-1}\) 能量至多常数乘其 \(\ell^2\) 能量。结合已审的原态完整 signed-source Gaussian domination，得到 B3.12。全部误差同时在一个固定负阶 Hermite Hilbert 范数中趋零。

选一个固定光滑紧支 \(f\)，使它在该箱邻域等于第一坐标，则每块源向量准确为 \((a,0,-a,0)\)。有限能量和各 core 的条件独立给

$$
c|b_a|^2a^{-1}
\le\mathbb E|\Phi_a(f)\circ T_{\Pi_a}-\Phi_a(f)|^2
\le C|b_a|^2a^{-1}.
\tag{B3.13}
$$

因此这是该实际耦合和固定测试的匹配 \(L^2\) 阶数。它不要求先有目标场或矩界；已有 law 极限可传递，多项式混合矩传递仍需原場统一矩。

另一方面，令 \(\nu_s\) 为原图与重连图的实际凸耦合路径。每点总 incident coupling 始终为 \(6\beta\)。条件于全部 core 外侧，每块四自旋原子概率至少 \(e^{-40\beta}/16\)；一个固定十六点外壳事件提供非零得分。于是

$$
\psi_{N}''(s)\ge\gamma_\beta N,\qquad
\gamma_\beta=32\beta^2e^{-40\beta}(1+e^{12\beta})^{-16}>0.
$$

因此

$$
D_{\rm KL}(\nu_s\Vert\nu_t)\ge\tfrac12\gamma_\beta N(s-t)^2,
\qquad
\operatorname{Aff}(\nu_s,\nu_t)\le e^{-\gamma_\beta N(s-t)^2/8}.
\tag{B3.14}
$$

特别是两端完整配置的 TV 趋于一，尽管 B3.12 的平滑场差趋于零。两端 KL 还准确等于
\(4\beta N[4G(e_1)-G(2e_1)-3G(e_1+e_2)]\)。
这不是有限 SCT：物理位移趋于零，且原態 signed-source bound 尚未在所有中间 \(\nu_s\) 中证明。一般边长 \(M\) 的块内置换只得到
\(C|b_a|M^2a^{-1/2}\)；当 \(M\asymp a^{-1}\) 时不再是小量。

## 6. 原图上的实际耦合变化仍被保留子格看见

完整证明与独审：[metric-source-projection.md](../work/metric-source-projection.md)、[review-metric-source-projection.md](../work/review-metric-source-projection.md)。

这一结果比较的是**同一原始 NN 图上不同的有效耦合**。令 \(K,L\) 在固定正耦合 \(\beta\) 的一个明确小立方邻域内、只在有限边集上不同，并均为同一个参考 Gibbs 态的有限倾斜。把偶子格精确消去，记全部奇子格记录的 law 为 \(\nu_K,\nu_L\)。独立条件求和给实际星形作用 \(\ell(h)=\log(2\cosh h)\)。

对任意有限有符号 NN 方向 \(k\)，完整能量 \(B_k=\sum k_e\sigma_{e_-}\sigma_{e_+}\) 的真实保留得分是 \(M_{K,k}=\mathbb E[B_k\mid O]\)。本批证明一个与支持大小无关的 \(c_*>0\)：

$$
\operatorname{Var}M_{K,k}\ge c_*\sum_e k_e^2,\qquad
\operatorname{Var}M_{K,k}\ge
\frac{c_*}{c_*+6}\operatorname{Var}B_k.
\tag{B3.15}
$$

机制是六邻星的 degree-four/six Walsh 映射对全部六个边方向满秩，且具有明确奇异值下界。不同星最多共享两个保留自旋，108 个相隔色类的条件独立使高次系数无法被其他星抵消。有限能量再把多项式系数下界转成**真实概率测度**中的方差下界。

沿两个实际保留端点的几何密度插值，该机制仍成立。因此双向相对熵满足

$$
\frac{c_*}{c_*+6}D(\mu_K\Vert\mu_L)
\le D(\nu_K\Vert\nu_L)\le D(\mu_K\Vert\mu_L),
$$

$$
D(\nu_K\Vert\nu_L)\ge\tfrac12c_*\sum_e(K_e-L_e)^2,\qquad
\operatorname{Aff}(\nu_K,\nu_L)
\le\exp\!\left[-\frac{c_*}{8}\sum_e(K_e-L_e)^2\right].
\tag{B3.16}
$$

几何密度插值不被误认为线性 bond-coupling 插值。常数不依赖临界混合或矩假设，但只针对该正耦合邻域及同一参考态的有限改变。

还构造了半径三的有界局部保留记录探针 \(R_e\)，精确满足

$$
\mathbb E R_e=0,\qquad
\operatorname{Cov}(R_e,B_f)=\delta_{ef}.
\tag{B3.17}
$$

它通过高次 Walsh 左逆除以实际六自旋条件概率得到，是局部检测函数，不是应力张量。B3.15–B3.17 证明不能仅删除偶子格条件创新噪声便宣布真实有效耦合响应消失。它们也不排除固定平滑场观察丢失这种微观信息，正如上一节已给出不同操作的具体例子。

checkerboard 条件分解和此前特定无迹方向的正下界按 unit 3.3.5 原来源归属；本批新增任意方向的统一有限下界、非线性 KL 比例及局部精确检测。

## 7. 审查、有限核验与来源

本批四个研究方向分别推进，关键结论由非作者分支独立重建；对角追加结果另有第三人审查。所有核验都限定在新出现的易错有限环节：

| 文件 | 核验对象 | 不承担的结论 |
|---|---|---|
| [loop_action_response](../check/loop_action_response.json) | 外壳条件投影、D4 类型、配分函数、双线性应变系数 | 宏观 RN 余项消失 |
| [shear_spectral_estimate](../check/shear_spectral_estimate.json) | 16 个 plaquette 字符配置；真实 12 点 free NN 盒滞后一的完整切向矩阵 | 无限体积谱余项 |
| [dense_remeshing](../check/dense_remeshing.json) | 重连边几何、1,875 个精确条件核概率/方差案例、块电荷与尖锐源 | 中间态临界场或共形输运 |
| [metric_source_projection](../check/metric_source_projection.json) | 星形 Jacobian/Gram、真实双星图 Fisher 矩阵和方差塔、局部探针完整 bond duality | 临界高阶极限 |

前三类及 metric 的代数/方差部分使用整数或 Fraction 精确计算。metric 的非线性熵检查使用 80 位 Decimal，明确不作区间认证；所有一般参数和无限体积结论由解析证明承担。没有无新证据地重跑前两批检查。对角追加直接使用已审协方差引理并重建新几何，不增加重复枚举。

固定读取版本、外部文献、peer 的实际采用范围及未采用方向见 [第三批来源清单](../input/batch03-source.json)。本批重新完整读取了 ENTRY、input/problem.md 和 input/README.md；原题输入保持原 blob。其他 unit 和共享规则只读。每次发布以最新 main 的真实 commit/tree 为基础，用非强制 expected-SHA 更新保留并发成果。

## 8. 下一步与明确停止线

当前最高优先级是 B3.6–B3.9 的**实际非线性混合估计**：校准裸张量幅度，或者构造可检查的额外局域/粗粒化混合，保留外壳反项和完整场源量词。再次证明同一个有限 RN 恒等式不会推动此步骤。

次优先级是针对同一个真实候选改进 signed separated norm 或给出非零混合响应。现有 \(O(R)\) 平方范数仍差一个尺度；第三轴的 \(\kappa(k_3)\) 未受控。迹/Weyl 与 SCT 的连接区域必须和同一张量同时匹配，不能由独立调整迹或无散度环流替代。

形变路线若继续累积微观步骤，应先证明沿变化核心 law 的统一源估计；本批实际信息分离已说明不应把完整配置 TV 接近强加为必要目标。原题固定纯幂二阶矩前提仍是独立未闭合入口，新张量方差只支付它实际使用的应变误差。

所有结果都保留了完整题面的全实网格、固定归一化、全部 Schwartz 混合矩、非高斯性、OS 结构和有限 Möbius 域要求。没有以已得局部上界替代这些最终量词。[最新接续估计](../work/open-estimate.md) 记录下一批可直接接手的对象与判别条件。
