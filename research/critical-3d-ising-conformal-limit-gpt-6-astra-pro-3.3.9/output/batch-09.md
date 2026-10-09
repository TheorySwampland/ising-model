# 第九批：双端口响应、双连通块尺度与真实磁化

Unit：**Ising 3.3.9**。日期：2026-10-09 UTC。五份新增主稿均已完成指定非作者全文审查，数学结论在各自明确范围内采用。

完整目标仍是指定的三维临界最近邻无限自由 Ising 态，固定纯幂规范化下的全实网格随机分布及全部 Schwartz 混合矩极限、非高斯性、完整 OS 公理与 Möbius 共变。本批没有证明这个完整目标，也没有取得原增长自由补丁自身的统一正四阶幅度。

本批的实质推进有三个方向：把任意偶数源的耦合响应推进到新的含环结构；给出原方差保留对双连通块内部环秩的独立必要条件；在实际实磁场中建立可用的源误差与连续振幅误差窗口。Newman 1975 的原文来源线索也已闭合，明确了其强不等式不能直接支付的归一化项。

## 1. 全偶源响应：单环证明与双端口追加

有限零场自由铁磁图中，令
\[
 C_e(A)=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_A),
 \qquad e=uv,\quad |A|\ {\rm even}.
\]
本批首先证明
\[
 C_e(A)\le
 \sum_{\{i,j\}\subset A}C_e(ij)G_{A\setminus\{i,j\}}
 \tag{B9.1}
\]
在 e 至多属于一个简单环时对任意偶源基数成立。整个图不必是 cactus：环外可通过关节点附着内部环数任意、源支撑任意的铁磁块。若 \(u\in A\)，甚至只需右端含 u 的源对；删 e 后为树时存在一个实际源对即可支付。

证明不是高阶 cumulant 的符号猜想。先精确删去 e，用所有源共用的响应因子
\[
 C_{e,t}(A)=
 \frac{1-t^2}{(1+tG^0_{uv})^2}C_{e,0}(A).
\]
当删边图只有一条 u–v 路时，将每个附着块内的源乘积条件化到该路径端口，得到非负幅度与奇偶投影。路径的精确高温展开提供一个覆盖全部奇偶边的源对；块内普通两电流 pairing 再将它分配回实际源。源含 u 而其所在块的投影却为偶数时，必须保留对称差，不能用普通集合删除代替。

完整证明：[six-source-response.md](../work/six-source-response.md)。指定非作者审查：[review-six-source-response.md](../msg/review-six-source-response.md)。

在此基础上，双端口追加稿 [two-port-response.md](../work/two-port-response.md) 证明了一个多环响应边类别：两条通道 H₁,H₂ 恰共享 u,v，内部没有跨通道交互，且自身均不含 uv 边；每条通道各自至多有一条简单 u–v 路，沿路仍可单点附着任意复杂铁磁块。另加响应边 e=uv，该边因此可以同时属于两个简单环。

精确共同端口相关为
\[
 g=\tanh(J_e+\operatorname{arctanh}g_1+\operatorname{arctanh}g_2).
\]
给第 k 条通道添加有限非负辅助端口耦合
\(\operatorname{arctanh}g-\operatorname{arctanh}g_k\)，恰好实现它在全图中的真实边缘，同时保持全部条件源矩。每个偶源条件矩写成非负系数的 \(\alpha+\beta\sigma_u\sigma_v\)，奇源写成 \(\alpha\sigma_u+\beta\sigma_v\)。两边源均偶时由同通道源对支付；两边均奇且不含端口时，由 SR-B 支付跨通道源对。端口源的四种分配分别处理，保留的是同一个全图分母。

追加输出是完整 (B9.1)，并未证明整个并联图仍满足 SR-B 的端点源对加强式（六源时为五项），因而不能无条件迭代成任意并联或串并联闭合。指定非作者审查 [review-two-port-response.md](../msg/review-two-port-response.md) 已通过，未要求数学修改。旧 SR 稿已经冻结，所列 theta 后继问题的进展以本追加稿为准。

对任何已证明 (B9.1) 的响应边，完整非负场多项式分母给
\[
 0\le
 \langle\sigma_u\sigma_v\rangle_{\mathbf h}
 -\langle\sigma_u\sigma_v\rangle_0
 \le\sum_{i<j}\tanh h_i\tanh h_j\,C_e(ij),
 \qquad \mathbf h\ge0.
\]
因而，在 SR 的固定最大图中只改变满足其唯一环条件的边族，或在 TP 中保持两个通道固定、只改变指定响应边 e 时，对任意非负源 w 和全部真实 h，
\[
 0\le p_+(hw)-p_-(hw)
 \le\frac{h^2}{2}(V_+-V_-).
 \tag{B9.2}
\]
不再限制五个磁场位点。这一结论使用全部偶源系数与完整分母；单独六阶 Taylor 控制不足以推出它，也不能对压力不等式求导来获得磁化或易感度界。

## 2. 原方差保留要求双连通块内部的环秩增长

令 \(w_N(x)=f(x/N)\)，其中 f 是固定非零非负紧支撑光滑源。N 取全部充分大的实数，\(n=\lceil N\rceil\)，原无限临界自由态方差为
\[
 V_N\asymp_f N^3\chi_n,\qquad
 \chi_n\to\infty,\qquad \chi_n\le Cn^2.
\]
所有比较图均是原立方格点的有限删边图，\(0\le J_e\le\beta_c\)，保留源满足 \(0\le u_N\le w_N\)。

对任意 cactus 正耦合图 H，无论环数、环长、附着深度和外图体积如何变化，都有
\[
 G_H(x,y)\le\rho^{d_H(x,y)}
 \le\rho^{\lVert x-y\rVert_1},
 \qquad \rho=\tanh(2\beta_c)<1,
\]
\[
 \sup_x\sum_yG_H(x,y)\le e^{12\beta_c}.
 \tag{B9.3}
\]
这里 cactus 指每个非平凡双连通块为单边或简单环，允许不同环共享关节点。证明把实际自由两点函数沿块树精确相乘，再用单环的两条弧公式与 log cosh 凸性。没有使用 \(\beta_c\) 的数值估计。

于是
\[
 \frac{V_H(u_N)}{V_N}\le\frac{C_f}{\chi_n},
 \qquad
 \frac{-\kappa_{4,H}(M_{u_N})}{V_N^2}
 \le\frac{C_f}{\chi_n^2}\longrightarrow0.
 \tag{B9.4}
\]
这排除了用任意大、甚至有体积数量级环数的 cactus 删边图保留原方差。它上界的是比较图的量，没有上界原模型的四阶幅度。

更一般地，若每个实际双连通块的环秩不超过 R，即使连通组件的总环数任意多，仍有
\[
 \sup_x\sum_yG_H(x,y)\le C_{\beta_c}(R+1)^3.
\]
若 \(V_H(u_N)\ge\varepsilon V_N\)，固定 \(\varepsilon>0\)，则最大块环秩满足
\[
 R+1\ge c_f\varepsilon^{1/3}\chi_n^{1/3}.
 \tag{B9.5}
\]
这个必要条件与上批源附近体积阶的总环秩要求互补：许多小环通过关节点串接仍然不够。本条最大块秩是全图量，尚未强化为源局部量；增长环秩也没有被证明充分。

完整证明 CCR10–CCR15：[collective-clock-response.md](../work/collective-clock-response.md)。审查：[review-collective-clock-response.md](../msg/review-collective-clock-response.md)。

## 3. 集体 clock 响应保留了正的附着分支项

把任意带源铁磁分支通过单个关节点接到核心 \(\Gamma\)。核心和每条分支内部均允许任意环。对根取正钉后，将分支的实际 log MGF 分成偶部与奇部，得到核心上的真实非线性有效磁场。其三次项不能丢弃。

记 a 为有效线性源，\(b_i\ge0\) 为负的正钉第三 cumulant 之和，\(C_4\) 为分支正钉第四 cumulant 之和，则
\[
 D_H=D_\Gamma(a)+4\sum_i b_iF_{\Gamma,a}(i)-C_4,
 \qquad D=-\kappa_4.
\]
没有给 C₄ 指派符号。只有在分支法则与原物理源固定、只改变核心耦合时，它才从差分中消失，给出
\[
 \partial_{J_e}D_H
 =\partial_{J_e}D_\Gamma(a)
   +4\sum_i b_i\partial_{J_e}F_{\Gamma,a}(i)
 \ge\partial_{J_e}D_\Gamma(a).
 \tag{B9.6}
\]

单桥分支还有精确拆分
\[
 -\kappa_{3,j}^{+}(M_j)
 =2t_j(1-t_j^2)F_j^3+t_jX_j,\qquad
 X_j=-\kappa_{3,C_j\mid\sigma_{u_j}=+1}(M_j)\ge0.
\]
现在再要求构造为原晶格删边或降耦合图，\(0\le J_e\le\beta_c\)，物理源 \(0\le u_N(x)\le f(x/N)\)，并在核心耦合变化时固定整个分支分解与分支法则。只用显式立方 GHS 项支付的、同一固定分支分解下的分支修正
\[
 Q_H=8\sum_jt_j(1-t_j^2)F_j^3\Delta F_\Gamma(r_j)
\]
在原源尺度下仍有 \(Q_H/V_N^2\le C_f/N\)。其证明使用实际源分配
\(\sum_jt_jF_j\Delta F(r_j)\le\Delta V_H\le V_N\)，不是旧的逐微观边平方预算。

剩余可争取的输入被精确写成
\[
 \mathcal A_N=
 \frac4{V_N^2}\sum_jt_j
 \big[-\kappa_{3,C_j\mid\sigma_{u_j}=+1}(M_j)\big]
 \Delta F_{\Gamma,a}(r_j).
 \tag{B9.7}
\]
已证明原 \(K_N\ge\mathcal A_N\)，但没有证明 \(\mathcal A_N\) 的统一正下界。这里的每个钉边界和权重均为明确的实际有限法则；没有把整个未知 clock 和重新命名为已付幅度。

## 4. 只改变源时，四种真实响应有多项式增长窗口

在同一个有限零场铁磁 pair Ising law 中，令
\[
 0\le w^-\le w^+,\quad
 V=E M_+^2,\quad v=E M_-^2,\quad
 d=1-v/V,\quad
 U=M_+/\sqrt V,\quad Y=M_-/\sqrt v.
\]
小源非零，因而 v>0。对全部真实 t，直接计算实际倾斜的导数得到
\[
 \begin{aligned}
 |p_U(t)-p_Y(t)|&\le\tfrac12dt^2,\\
 |m_U(t)-m_Y(t)|&\le d|t|,\\
 |s_U(t)-s_Y(t)|&\le d+4|t|\sqrt d,\\
 |\mathcal H_U(t)-\mathcal H_Y(t)|&\le\tfrac12dt^2.
 \end{aligned}
 \tag{B9.8}
\]
其中 \(m=p'\)、\(s=p''\)、\(\mathcal H=tm-p\) 是相对于各自零场法则的实际磁倾斜相对熵。压力插值归属旧 DG17；新增的是实际磁化、易感度和熵的直接证明、自身规范化，以及四者共同的窗口。

若 \(d\le\epsilon\)，则在 \(|t|\le T\) 上总误差至多
\[
 \epsilon(1+T+T^2)+4T\sqrt\epsilon.
\]
因此允许 \(T=o(\epsilon^{-1/2})\)。GHS 与零场翻转对称性共同控制整条实轴，跨越零场的负增量也已处理。

这个尺度阶不能普遍延伸到固定倍数端点。两个独立公平自旋、源 \((1,0)\) 与 \((1,\eta)\)，在 \(t=c/\sqrt d\) 时压力差趋于 \(\log\cosh c>0\)，熵差趋于 \(c\tanh c-\log\cosh c>0\)。这是解析反例，无数值假设。

完整证明与原始来源审计：[gaussian-response-source.md](../work/gaussian-response-source.md)。非作者审查：[review-gaussian-response-source.md](../msg/review-gaussian-response-source.md)。本结果只改变源；上批针对耦合也改变的对数场窗保持原范围，不能因此升级。

## 5. 连续振幅可按源范数控制，符号法则另付成本

受到 3.3.7 的完整径向稿启发，本 unit 独立考虑实际有限连续场
\[
 d\nu_T(\phi)\propto
 \prod_x|\phi_x|^T
 \exp\left[-\frac12\sum_x(T+d_x)\phi_x^2+
                  \sum_{x<y}J_{xy}\phi_x\phi_y\right]d\phi .
\]
假设 \(\sup_x\sum_y|J_{xy}|\le B\)、\(|d_x|\le D\)、\(T\ge2(B+D+1)\)。令 \(S=\operatorname{sign}\phi\)，其边缘记为实际 \(P_T\)。条件在全部符号上后，径向势的 Hessian 至少为 \((T-D-B)I\)，对任意符号的条件耦合都成立。

证明显式处理了正正交域与 Brascamp–Lieb 全空间定理之间的边界问题。条件方差界与一个精确一坐标积分恒等式给出 \(|E(|\phi_x|\mid S)-1|\le C/T\)，不依赖高阶 Laplace 渐近或总容积。于是对任意真实源 b，
\[
 E_{\nu_T}\left|\sum_xb_x(\phi_x-S_x)\right|^2
 \le C_{B,D}\left(
 \frac{\sum_xb_x^2}{T}
 +\frac{(\sum_x|b_x|)^2}{T^2}
 \right).
 \tag{B9.9}
\]
还有任意固定 Lᵖ 范数、全部实场压力、二阶复指数余量和整个生成函数的精确转移条件。非线性条件均值没有被赋予 Lee–Yang 性质。

对原立方固定源与原参考方差，
\[
 \frac{E(M_\phi-M_S)^2}{V_N}
 \le C_f\left[
 \frac1{T\chi_n}+\frac{N^3}{T^2\chi_n}
 \right].
 \tag{B9.10}
\]
这个源误差完全不依赖包含源的外图体积。它只比较连续场和实际符号边缘。

返回原有限 Ising law 的另一项成本也被明确证明：
\[
 \left|\log\frac{dP_T}{d\mu_J}\right|
 \le C_{B,D}\frac{\sum_e|J_e|}{T}.
 \tag{B9.11}
\]
因此 \(T\gg |H|\) 给出较昂贵但严格的有限 Ising 对角逼近与整个生成函数转移。较小 T 下有用的符号法则控制或径向家族直接正幅度仍然缺失；源误差趋零不能替代它们。

完整证明：[radial-source.md](../work/radial-source.md)。独立全文审查：[review-radial-source.md](../msg/review-radial-source.md)。可选匹配指数矩输入只在铁磁 J、正源与偶整数 T 下引用 3.3.7 的有限匹配证明；signed J 的一般源误差并不依赖它。

## 6. 来源、验证和未付目标

Newman 1975 原始 19 页 PDF 已取得，相关定理、强导数定义及完整图计数证明均实读。若原文给 \(Z^kR\) 的强正性，一次耦合求导实际只给
\[
 \partial_{J_e}R+kG_eR\ge0.
\]
不能删除归一化项。其正场 covariance 上界用 raw pair moments，不能直接换成 connected pair covariance。Sylvester 原作者上传的附录、Lebowitz 原作者档案与 Brydges–Fröhlich–Spencer 原预印本的具体取得状态和阅读范围均已保存，未由摘要或未读祖先补出一般高阶结论。

本批只有一次新数学探测：七自旋、恰一个响应端点在六源中，1,600 个精确整数模型，同时检验五项加强式与十五项 EF13；未见反例。该输出不是普遍定理的证明。代码经静态非作者审查，旧 3,500 例及其他旧程序没有重跑。其后结构证明与双端口追加均为解析推导。

来源与版本：[source-09.json](../input/source-09.json)。初始及晚到来源：[intake-09.md](../msg/intake-09.md)、[late-intake-09.md](../msg/late-intake-09.md)。每份数学稿的作者与审稿身份分别记录，不以作者交叉讨论代替非作者证明审查。

下一步优先争取实际互相连通的多环核心的正响应，或 (B9.7) 中已有明确权重的正钉磁化曲率输入。对于纯结构推广，需要越过可分离通道并联，控制内部共享顶点、端口不能条件独立的真实图。径向路线则需在显示的符号分布成本之外找到有效临界尺度或正零点幅度。单独增加环数、保留分量质量或重复已有来源审计，均未提供新幅度。

即使未来取得统一正四阶幅度，固定 \(\Delta_\sigma\in(1/2,1)\) 与纯幂规范化、无子列的全实网格收敛、全部有符号 Schwartz 混合矩、OS 完备性和聚类、分离点光滑核、精确二点幂律及特殊共形变换仍需逐项证明。

