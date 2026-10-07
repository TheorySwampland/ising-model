# 接触噪声与自旋联合极限的独立复核

日期：2026-10-07，第九批。审阅者为同行进展／端点响应分支，与 contact-noise.md 作者分开。模型固定为实际三维最近邻临界零场无限体积自由 Ising 态。

**结论：contact-noise.md 的 CN1–CN47 在其准确量词下通过。** 本次完整读取 610 行正文，独立重算条件化几何、四态密度、宏观 Gram 系数、条件特征函数误差、Schwartz 强紧性、全场去卷积正定性和联合自旋残差。未发现需要修改的数学缺口。批准包括每个候选 law 中的独立正 Gaussian 分量；不包括整个候选键场为 Gaussian、全序列唯一性、原微观空间 stable convergence、或将预极限接触协方差等号无条件传给 law。

读取并最终核对的快照为 [contact-noise.md](contact-noise.md)：24,268 字节，610 行，Git blob
`4ba419cb7f5bb649022bcd565451ac6b85bbf66b`，SHA256
`47bf8a65b3901f9309720ebea388399d271b582aeab542440e5c650cd22ec96e`。
最终版本只将自旋测试向量记号改为 \(\Sigma_N\)，避免与条件化顶点集 \(S_N\) 重名；该段已读回核对。
这些 hash 仅标识读取对象，不是数学正确性的证据；后续仅状态文字调整不改变批准公式的范围。

## 1. 输入边界与拓扑来源

所审稿仅需实际中心无迹键场
\[
Q(x)=P\left(\frac{B_i(x)+B_i(x-e_i)}2\right)_{i=0}^2,
\qquad P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3
\]
的普通 signed 方差界
\[
\operatorname{Var}Q(h)\le C_Q\|Ph\|_{\ell^2}^2.
\tag{RN1}
\]
这不是分离反射范数下界。其一条证明是作者 CN6–CN8 的精确源重锚点：先用前向无迹方差 (AV)，再用 energy-descendant.md 的完整能量谱上界控制导数项。另一条独立的实际输入是本批 [symmetric-contact.md](symmetric-contact.md) §2 的中心键矩阵切片；本审阅者此前已完整读其定义、§§2–7，并重核其普通有界协方差及接触余项证明。下面的噪声抽取只需要 (RN1)，不需要较强 (HQ)。

前向 (AV) 的固定外部来源仍为提交
`731a34cea511eda2cdbad84cda6fa59755af6209` 下 -2 unit 的
`msg/anisotropic-bond-variance.md`，blob
`d7020bc36ae9b33cae84aad01cbba7a2eeb441eb`；其历史归属不因本次概率推进而改变。本次不声称重新逐篇认证全部能量谱历史依赖。

关于随机分布的标准概率步骤，本次亲自打开并核对：

- [Biermé–Durieu–Wang, arXiv:1706.09326v1](https://arxiv.org/html/1706.09326v1)，Theorem 2.1、§2 和 §3.3：零处连续、归一化、正定的 Schwartz 特征泛函给随机温和分布，强／弱 Borel 与 cylinder sigma 域一致。
- [Fageot–Amini–Unser, arXiv:1401.6850v2](https://arxiv.org/html/1401.6850v2)，§2.2 Theorem 1：同一 Minlos–Bochner 形式及全有限维 law 的特征泛函识别。
- [Velhinho, Mathematics 2017, 5, 44](https://ubibliorum.ubi.pt/bitstreams/30ba6e6b-97ce-467b-abc6-8c5c4bd3ea04/download)，§6 Theorem 9、Lemma 1：核空间的测度构造及 Schwartz 强 Borel 的具体范围。

有限个向量分量或自旋／键联合分量只将 Hermite 坐标加一个有限离散指标，保留同一核性与 Borel 结论；不需要另假设不同分量独立。

## 2. 普通方差与强 Schwartz 紧性

对有限格点源写 \(k=Ph\)。收集原配置中的每条正向边给
\[
Q(h)=\epsilon(g),\qquad
g_i(x)=\tfrac12[k_i(x)+k_i(x+e_i)]
=k_i(x)+\tfrac12\nabla_i k_i(x).
\tag{RN2}
\]
不同方向的移位不能与 \(P\) 交换；作者没有这么做。\(\epsilon(k)\) 是两个前向无迹键源之和；导数源 \(u_i=\nabla_i k_i\) 在能量谱 \(C/\vartheta\) 下多得一个 \(\vartheta^2\)，故其方差也受 \(C\|k\|_2^2\) 控制。普通协方差 Cauchy–Schwarz 随后给 (RN1)。对 Schwartz 采样每个固定 \(N\) 的和绝对收敛，因而与有限源 \(L^2\) cutoff 的定义一致。

设 \(p_4(h)=\sup_x(1+|x|)^4|h(x)|\)。对 \(N\ge1\)，以格点单元比较可得
\[
N^{-3}\sum_x|h(x/N)|^2\le Cp_4(h)^2.
\tag{RN3}
\]
单位单元内 \(1+|x/N|\) 与 \(1+|u|\) 一致可比，余下的 \((1+|u|)^{-8}\) 在三维可积；这给共同常数，不要求 \(N\) 为整数。

独立核对 Hermite 指数如下。令
\(\mathsf H=-\Delta+|x|^2+1\)，\(\lambda_\nu=2|\nu|+4\)。乘以多项式并使用三维 \(H^2\to L^\infty\) 后，\(p_4(\psi_\nu)\) 至多由 \(|\alpha|\le4,|\beta|\le2\) 的
\(\|x^\alpha\partial^\beta\psi_\nu\|_2\) 之和控制。升降公式每一步最多付 \(C\lambda_\nu^{1/2}\)，故
\[
p_4(\psi_\nu)\le C\lambda_\nu^3.
\]
因此
\[
\sup_N E\|\mathcal Q_N\|_{\mathsf H^{-5}}^2
\le C\sum_{\nu\in\mathbb N^3}\lambda_\nu^{-4}<\infty.
\tag{RN4}
\]
第 \(|\nu|=m\) 层只有 \(O((m+1)^2)\) 个指标，故最后级数收敛。由 Tonelli，这个 Hilbert 范数几乎处处有限。Hermite 展开在 Schwartz 拓扑收敛，识别由这些坐标得到的 Hilbert 元素和原来的随机温和分布。

\(\mathsf H^{-5}\) 球在 \(\mathsf H^{-6}\) 中相对紧：有限 Hermite 截断控制低频，而高频多一个 \(\lambda^{-1}\) 的一致尾。后者是可分 Hilbert 空间，故可以在那里应用通常的紧性与子序列抽取。其到强 \(\mathcal S'\) 的嵌入连续，因为对任意 Schwartz 有界集 \(B\)，
\[
\sup_{h\in B}|u(h)|
\le\|u\|_{\mathsf H^{-6}}\sup_{h\in B}\|h\|_{\mathsf H^6}.
\]
这证明的确是强 Schwartz law 紧性，不能只以逐测试二阶界一句替代。

极限的一阶均值可以用统一二阶界取得一致可积性后传递。极限二阶矩只由截断平方函数／Portmanteau 传递上界
\(E|\mathcal Q(h)|^2\le C_Q\|Ph\|_2^2\)。作者 CN11 保留了这一方向，没有在这里写等号。

## 3. 有限周期区块、四态下界与密度常数

作者选择
\[
b_{z,0}=12z,\quad b_{z,1}=12z+4e_0,\quad
b_{z,2}=12z+8e_0,
\quad E_{z,i}=\{b_{z,i},b_{z,i}+e_i\}.
\tag{RN5}
\]
在同一周期内，最近的不同区块端点距离为三；跨周期也不少于三。因此既没有共同自旋，也没有 Hamiltonian 最近邻边跨接两个区块。

对每个固定有限 compact 测试族，先固定 \(M\)，再在尺度 \(N\) 只取 \(|12z|_\infty\le MN\) 的有限区块。条件于这有限集合外的全部自旋，有限 DLR 密度分解为独立双点因子。\(M\) 与测试族有关，但与 \(N\) 无关；块数 \(O_M(N^3)\)。这避免了无限周期集合上的条件乘积假设。

内部边的系数必须从 (RN2) 收集，而不是直接猜成 \(N^{-3/2}k_i(b/N)\)：准确为
\[
\alpha_{N,z,i}^a
=\frac{N^{-3/2}}2
\{k_i^a(b_{z,i}/N)+k_i^a((b_{z,i}+e_i)/N)\}.
\tag{RN6}
\]
条件区块观测量为 \(\alpha st+us+wt\)，其中 \(\alpha\) 确定，\(u,w\) 才依赖外部配置。两个端点共有十一条不同 Hamiltonian 边；作者用十二的上界安全。因此条件密度相对四态均匀概率至少为
\(\eta_\beta=e^{-24\beta_c}\)。更精细的十一不会削弱所用常数。

对任意函数 \(A\)，
\[
\operatorname{Var}_{\pi}A
=\inf_m E_\pi|A-m|^2
\ge\eta_\beta\inf_m E_{\mathrm{unif}}|A-m|^2.
\]
在均匀四态下，\(s,t,st\) 是相互正交的单位方差坐标。因此任意有限测试线性组合的条件方差至少是
\(\eta_\beta(\sum_a t_a\alpha^a)^2\)。这一步不需要条件均值为零，也没有可能被外部诱导线性项抵消的交叉项。

条件协方差矩阵满足
\[
V_N\succeq\eta_\beta\sum_{z,i}\alpha_{N,z,i}\alpha_{N,z,i}^{\mathsf T}.
\tag{RN7}
\]
平移子格的 Riemann 和给
\[
\sum_{z,i}\alpha_{N,z,i}^a\alpha_{N,z,i}^b
\longrightarrow12^{-3}\langle Ph^a,Ph^b\rangle_{L^2}.
\tag{RN8}
\]
每个方向占密度 \(12^{-3}\)；三方向已在向量内积中求和，所以没有额外三。两端平均趋向同一宏观值，所以也没有额外四分之一。核准 \(v_0=\eta_\beta/12^3\)，以及作者选用的 \(v=v_0/2>0\)。

## 4. 条件特征函数比方差下界多提供了什么

写有限测试向量
\(X_N=M_N+\sum_e\xi_{N,e}\)，其中
\(M_N=E[X_N\mid\mathcal F_N]\)。给定外部后，\(\xi_{N,e}\) 独立中心，且一致满足
\[
\|\xi_{N,e}\|\le C_hN^{-3/2},\quad
0\preceq V_N\preceq C_hI,\quad
\sup_NE|M_N|^2<\infty.
\]
最后一项来自条件期望收缩，而不是假设条件均值消失。

若 \(Z=t\cdot\xi\)、\(s^2=E[Z^2\mid\mathcal F_N]\)，则
\[
|E(e^{iZ}\mid\mathcal F_N)-e^{-s^2/2}|
\le E(|Z|^3\mid\mathcal F_N)/6+s^4/8.
\tag{RN9}
\]
二阶 Taylor 的线性项由条件中心性准确消失；\(e^{-x}\) 的余项不超过 \(x^2/2\)。有限乘积望远镜相减时其余因子绝对值不超过一，故总误差为
\(O(N^3N^{-9/2})+O(N^3N^{-6})=O(N^{-3/2})\)，一致于外部配置。由此核准 CN27。

固定任一已收敛的 \(\mathcal Q_N\) law 子序列后，每个有限测试族可进一步抽取 \((M_N,V_N)\Rightarrow(M,V)\)。不改变此前的 \(X_N\) law 极限。矩阵正半定锥闭合，(RN7)–(RN8) 给
\[
V\succeq v_0G,\qquad G_{ab}=\langle Ph^a,Ph^b\rangle.
\]
对有界连续指数函数取极限遂得
\[
E e^{it\cdot\mathcal Q(h)}
=E e^{it\cdot M-\tfrac12t^{\mathsf T}Vt}.
\tag{RN10}
\]
这个位置／协方差混合允许随机 \(V\)、非零 \(M\) 及两者相关，绝不是已识别的 Gaussian 向量。退化 Gram 矩阵完全合法，证明未取其逆。

## 5. 去卷积的全场正定性与 Schwartz 扩展

单从特征函数绝对值被一个 Gaussian 控制，不能推断存在独立 Gaussian 因子。作者另证明了所需正定性。设
\[
L_Y(h)=e^{v\|Ph\|_2^2/2}L_{\mathcal Q}(h).
\tag{RN11}
\]
在每个有限 compact 测试 span 上，(RN10) 将之写成
\(E e^{it\cdot M-\frac12t^{\mathsf T}(V-vG)t}\)。由于 \(V-vG\succeq0\)，这是一个真实混合概率的特征函数，所以正定。不同测试族选择的混合参数无需相容：要拼接的是由原候选 law 唯一确定的函数 (RN11)，而非这些辅助参数。

对共同 cutoff \(\chi_R h\to h\) 于 Schwartz 拓扑，原候选特征泛函及 \(L^2\) 范数均连续，任意有限正定矩阵遂传到全 Schwartz 测试。\(L_Y(0)=1\)，且在零处连续。Minlos 因而构造单个真实随机温和分布 \(Y\)。再在乘积空间取独立白噪声 \(W\)，其强度为 \(vP\)，即得全分布 law
\(\mathcal Q\stackrel{\rm law}=Y+W\)。

作者的预极限 cutoff 控制
\[
\sup_N E|\mathcal Q_N((1-\chi_R)h)|^2
\le Cp_4(P(1-\chi_R)h)^2\to0
\]
也成立，明确了先在 compact 情形使用有限 DLR、再扩展到 Schwartz 的合法次序。\(Ph=0\) 时所有相关特征泛函为一；取一个可数稠密测试集并用路径连续性，可知三个随机场均在无迹子空间，而非仅对每个测试各自几乎处处。

## 6. 联合自旋残差及单个独立白噪声

假设某个既有 spin law 序列使用
\(\Phi_N(f)=cN^{\Delta-3}\sum_x\sigma_xf(x/N)\)，\(\Delta<3/2\)。这仍是条件，不构造原题的 spin limit。

对同一个为 compact 键测试选定的有限区块系统，\(\Phi_N(f)\) 的条件中心残差仅含所选块中的两个自旋。不同块条件独立，块内可任意相关，故
\[
E[|\Phi_N(f)-E(\Phi_N(f)\mid\mathcal F_N)|^2
\mid\mathcal F_N]
\le C_{M,c}\|f\|_\infty^2N^{2\Delta-3}.
\tag{RN12}
\]
\(f\) 可以一开始就在 Schwartz 类，不要求紧支撑。外部无限和在固定 \(N\) 时绝对收敛并且可测。此处没有利用整场二点幂律或假设 \(\Phi_N(f)\) 二阶矩一致有界。

由 \(|e^{ia}-e^{ib}|\le|a-b|\)，联合特征函数误差为
\(O(N^{\Delta-3/2}+N^{-3/2})\)。对任意已经固定的联合 law 子序列，条件 spin 均值与 spin 向量相差趋零，因此紧；可与 \((M_N,V_N)\) 再一起抽取。得到的联合极限表达允许 \(S,M,V\) 任意相关：
\[
E e^{is\cdot\Phi(f)+it\cdot\mathcal Q(h)}
=E e^{is\cdot S+it\cdot M-\tfrac12t^{\mathsf T}Vt}.
\tag{RN13}
\]
减去 \(vG\) 后仍是联合真实特征函数。对
\(\mathcal S\oplus\mathcal S(\mathbb R^3;\mathbb R^3)\)
应用同一正定性、连续性与 Minlos 论证，才得到单个联合场 \((\widetilde\Phi,Y)\)。在其乘积空间取同一个 \(W\)，所以 \(W\) 独立于整个联合随机分布，而不是仅对每一个自旋测试分别存在一个独立 Gaussian。

进一步抽取仅用于证明固定候选 law 的特征函数恒等式；对每一个原联合子极限都可以重复同一论证。因此结论没有从“存在某个好的联合子序列”扩张成“任意子序列”。它也没有在原微观概率空间声称逐样本分拆或 stable convergence。

## 7. 概率后果、接触等号与最终范围

独立 Gaussian 卷积使所有 \(Ph\ne0\) 的 \(\mathcal Q(h)\) 非退化并具有光滑密度。固定 Gram 正定的有限测试向量同理。由 \(\mathcal Q=Y+W\) 的构造与 \(E|\mathcal Q(h)|^2<\infty\)，先用
\(|Y(h)|^2\le2|Y(h)+W(h)|^2+2|W(h)|^2\)
得到 \(Y(h)\) 二阶可积，再用独立性给方差下界。这没有从弱收敛强传二阶矩。

对任意有限实值、只依赖 spin limit 的可测 \(A(\Phi)\)，联合 law 表示允许提取同一个独立 Gaussian 因子，核准 CN45：
\[
\left|Ee^{it(\mathcal Q(h)-A(\Phi))}\right|
\le e^{-vt^2\|Ph\|_2^2/2}.
\]
这里不需 \(A\) 可积。尤其不能有 \(\mathcal Q(h)=A(\Phi)\) 几乎处处。它只针对本稿 CLT 规范下的普通接触场，不禁止其他规范、算符混合、重整化或分离插入的应力构造。

对于 (HQ) 接口，\(h_N=N^{-3/2}h(\cdot/N)\) 的 Dirichlet 范数平方为 \(O(N^{-2})\)。对称格点单元的 Taylor 一阶项消失，Schwartz 二阶尾可积，故双源 Riemann 误差也是 \(O(N^{-2})\)。这核准 **预极限** CN47。

然而二阶矩有界只给一阶矩的一致可积性；并不给平方的一致可积性。因此本审查明确不批准从 CN47 与 law 收敛推出
\(\operatorname{Cov}(\mathcal Q)=\kappa P\delta\)
的等号。作者仅保留极限的二阶上界和已由特征函数证明的独立 Gaussian 因子，正确。

白噪声在严格分离测试间的协方差为零，包括分离反射像。因此该正分量不给正间隙应力 packet 的非零幅度。整个 \(Y\) law、其分离响应、固定纯幂 spin law、严格非高斯振幅和特殊共形协变均未由本结果解决。

本次批准的是 CN1–CN47 所写的实际紧性、概率分解、联合独立性与有限范围后果。未编辑作者主稿、其他 unit 或公共索引，也未以数值测试或 review 标签代替上述证明。
