# 第十批：原配置接触减项、非线性响应与真实四点缺陷

日期：2026-10-07。研究对象始终是原题指定的三维、零场、单位最近邻耦合、临界无限自由 Ising 态。完整目标见 [problem.md](../input/problem.md)。本批起点为远端 `713d2ff2239603eeda2f7e7d6db992c04ad1352b`，本 unit 的 139 个既有文件与上一批记录一致；其他单元保持只读、地位平等。

**本批取得了原配置上的 Gaussian 接触减项、实际耦合的高阶接触公式，以及把增强交叠转成原四点响应所需的准确概率预算。原始非 Gaussian 共形全标度极限仍未证明。** 新结果均附完整证明和作者之外的独立审查；有限图恒等式、实际临界估计、条件证书和失败推断分别标明。

## 1. 已完成的结果与实际用途

| 结果 | 本批最强结论 | 仍需保留的边界 |
| --- | --- | --- |
| 可逆接触减项 | 在同一原配置上构造趋向独立白噪声的减项，平方 UI；剩余预算为实际动力谱零原子 | 未排除慢原子，未识别完整偶键场 law |
| 非线性局部消元 | 任意阶条件接触公式；分离源各插一次的精确保持；二次随机 action 的外部边际 TV 误差 O(N⁻³ᐟ²) | 随机 Hessian 不能直接换成常数；四阶比较仍需残余尾 |
| 固定偶局部混合 | 临界固定 even cylinder 协方差 O(r⁻²)，接触自平均和二、三阶响应差 O(N⁻¹) | 常数不对增长支撑或一般准局部近似一致 |
| 张量谱与源成本 | 有限短程 Hessian 消除不能同时保留零频源；自然逆二阶截断普通方差 ≍M³ | 一般增长支撑 Gram 回归仍开放；固定紧源仍只有 O(N) 平方 OS 预算 |
| 真实正响应 | 接受律／顺序两步完整簇律与独立增强律的 TV 恰为交叠概率；原响应 ≥[交叠−2接受对数成本]₊ | 接受成本的小量和原热根律下的交叠正下界均尚未证明 |

五份主稿及五份审查如下：

- [contact-law-response.md](../work/contact-law-response.md)；[独审](../work/review-contact-law-response.md)。
- [nonlinear-contact-response.md](../work/nonlinear-contact-response.md)；[独审](../work/review-nonlinear-contact-response.md)。
- [even-local-mixing.md](../work/even-local-mixing.md)；[独审](../work/review-even-local-mixing.md)。
- [tensor-spectral-response.md](../work/tensor-spectral-response.md)；[独审](../work/review-tensor-spectral-response.md)。
- [positive-response-transfer.md](../work/positive-response-transfer.md)；[独审](../work/review-positive-response-transfer.md)。

## 2. 接触减项已落到同一原配置

沿用实际中心方向键
\[
 K_i(x)=\frac{\sigma_x\sigma_{x+e_i}+\sigma_x\sigma_{x-e_i}}2,
 \qquad P=I-\frac{\mathbf1\mathbf1^{\mathsf T}}3,
 \qquad Q=PK,
\]
以及接触尺度
\[
 \mathcal Q_N(h)=N^{-3/2}\sum_xh(x/N)^{\mathsf T}Q(x),
 \qquad N\ge1\text{ 为任意实数}.
\]
上一批已经证明普通 HQ 接触余项、强 S′ 紧性，以及每个候选 law 中的正 Gaussian 卷积成分。此次读取 peer 3.3.4 的完整 `contact-law-control` 后，复用了其固定周期条件投影与确定创新强度 τ；该结果及其两份互不相邻区块创新仍归属于原作者。

本批新构造是实际单点 heat-bath 半群 P_T。它由有限更新集、局部 DLR detailed balance 与传播路径的阶乘尾得到，临界性不妨碍任意固定时间的存在和可逆性；不假设动态遍历或谱隙。对固定 T，路径创新
\[
 I_{N,T}(h)=\mathcal Q_N(h)(\sigma_T)
                  -P_T\mathcal Q_N(h)(\sigma_0)
\]
具有确定协方差 τ(T) 的条件 Gaussian 极限。关键步骤是每次翻转振幅 O_T(N⁻³ᐟ²)、可预见二次变差以 O_T(N⁻¹ᐟ²) 自平均、以及对任意起点可测因子成立的条件特征函数估计。固定 T 的创新还具有所有固定 Schwartz 混合矩收敛。

随后选择确定、足够慢的整数 T_N→∞，且 T_N≤log(2+N)，得到原配置上的精确等式
\[
 \boxed{\mathcal Q_N=R_N+D_N,\qquad
 R_N=P_{T_N}\mathcal Q_N,\quad
 D_N=(I-P_{T_N})\mathcal Q_N.}
\]
沿全部实尺度，D_N 在强 S′ 中趋于无迹白噪声 W_{τ∞}，每个 D_N(h)² 一致可积；沿任何剩余场 R_N 的 law 子列，
\[
 (R_N,D_N)\Rightarrow(Y,W_{\tau_\infty}),
 \qquad W_{\tau_\infty}\perp Y.
\]
如果预先给定磁化规范 λ_N 且 N³λ_N²→0，还可进一步放慢同一时间选择，使白噪声独立于每个已有的整个磁化—残余联合 law。这里不构造原题磁化极限，也不声称所有衰减速度共用一个时间选择。

从路径创新传回原配置不能直接略过。精确误差是
\[
 E|I^-_{N,T}-D_{N,T}|^2
 =2\bigl(\|P_T\mathcal Q_N\|_2^2
          -\|P_{3T/2}\mathcal Q_N\|_2^2\bigr).
\]
先尺度趋无穷、再时间趋无穷后才消失；原配置差的方差中则出现 T/2。独审专门重算了这两组时间，慢对角也覆盖每一级的所有较小整数时间，所以没有把结论偷偷限制到一个 mesh 子序列。

### 2.1 剩余问题已成为实际慢谱与尾控制

存在单个有限正测度 ν，使
\[
 \kappa_T=\kappa-\tau(T)=\int e^{-2T\lambda}\nu(d\lambda),
 \qquad \nu([0,\infty))=\kappa,
\]
\[
 q_\infty=\nu(\{0\}),\qquad
 \tau_\infty=\kappa-q_\infty\ge2\tau>0.
\]
ν 是实际 heat-bath 生成元在这些涨落测试下的谱极限，不是另选的辅助 Gaussian 模型。最后的不等式由有限区块的条件 Poincaré 与同一半群比较得到，覆盖 peer 已有的两份周期创新；没有推广为临界全空间谱隙。

若 q∞=0，则原偶键接触场全尺度 Gaussian law 与二阶 UI 可以闭合。若 q∞>0，尚不能判断残余是否 Gaussian，也不能判断平方 UI 是否失败。准确地，
\[
 \{\mathcal Q_N(h)^2\}\text{ UI}
 \quad\Longleftrightarrow\quad
 \{R_N(h)^2\}\text{ UI}.
\]
残余 law 的方差只有 ≤q∞||Ph||² 的已证上界，不能未经 UI 写等号。即使 q∞=0，所有更高原始矩仍需额外控制。

独审还检查了一个可能的快捷证明。P_T 与空间平移对易确实给演化谱 0≤F_T≤F_Q；即使局部动态松弛成立，积分谱质量趋零也不能阻止缩向零动量的正高度。一个二阶抽象谱族保留正慢原子的反校准已保存，明确不作为 Ising 反例。可用的新估计是演化协方差的绝对 ℓ¹ 尾对 T 一致紧，或对全部 T 一致的原点连续模，再配合局部松弛。现有静态 r⁻⁵ 只控制原始 Q，不给整个 P_TQ 轨道的这种一致性。

### 2.2 分离响应的范围

对紧支撑源与另一侧观测量之间的固定正物理间隙，传播尾使 D_N 的线性配对超多项式趋零。P_TQ 准局部，必须先在原正半空间内局部化为有限 cylinder，再使用实际 RP；这样 D_N 的平方 OS 范数也超多项式趋零。任意预先固定的幂次规范保持此性质。

因此普通接触噪声可被实际减去，同时保留这些分离线性数据。它没有产生分离响应的正幅度，也没有改善原始应力候选 O(N) 的平方 OS 预算。R_N 通常是非线性准局部复合观测量，指数化它会改变耦合源，有限 tilt 的等价性需另行处理。

## 3. 实际局部消元的非线性接触已逐阶写出

本批复用同一个有限周期双点区块投影，写
\[
 X_N=M_N+\sum_e\xi_{N,e},\qquad
 M_N=E[X_N\mid\mathcal F_N],
\]
给定外部后各 ξ 独立且中心化。源系数来自准确的中心键到前向边实现，未再次去迹。其每块振幅 O(N⁻³ᐟ²)，Schwartz 加权块数 O(N³)。

定义局部条件累积量 C_N^{(m)}，即逐块 m 阶条件累积量之和。对固定 m≥2，
\[
 \|C_N^{(m)}(h_1,\ldots,h_m)\|_\infty
 \le C_m N^{3-3m/2};\qquad C_N^{(2)}=V_N.
\]
外部精确有效 action 是
\[
 t\cdot M_N+K_N(t),\qquad
 K_N(t)=\sum_e\log E[e^{\xi_{N,e}(h_t)}\mid\mathcal F_N].
\]
每个固定有界实 t 区域中，保留到二次项得到真正外部边际的全变差误差 O(N⁻³ᐟ²)；保留三次项，误差为 O(N⁻³)。这是逐配置 log-density 余项及 normalizer 比较，完全不需要假定 M_N 有尺度一致的指数矩。

**二次项必须是随机的 V_N。** 参考态下 V_N 自平均，即使加上原场所有多项式矩收敛，都不允许在有限实 tilt 中把它换成常数。稿中保留了概率 N⁻²、条件均值跳幅 2log N 的抽象校准：参考态全部固定矩收敛，V_N 的 L² 误差甚至 O(N⁻¹)，但固定实倾斜会放大罕见事件，留下不同外部概率。该校准不是对实际 Ising 坏事件存在性的断言。

### 3.1 全阶分拆规则及分离插入

对外部有界 F，定义 D_B：单元素块为对应 M_i，较大块为 C_N^{(|B|)}。则精确地
\[
 \operatorname{cum}(F,X_1,\ldots,X_m)
 =\sum_{\pi\in\mathcal P([m])}
    \operatorname{cum}\bigl(F,(D_B)_{B\in\pi}\bigr).
\]
这是从条件生成函数直接取每个源标签一次的系数所得。若各紧支撑源彼此有正物理距离，则同一区块不能触及两个源，所有混合接触块消失。因此每个分离源各插一次时，全部矩和连通响应在充分大尺度**精确**保持。重复同一源或重叠源仍会产生局部接触，不能推广这个等号。

二阶比较恰为 Cov(F,V₁₂)；三阶新增三个 cum(F,V_{ij},M_k) 与一个三次接触。由于 M 的均值为零，三变量项只需普通 L²。四阶第一次出现 (V−EV)M_kM_l，这就要求残余平方 UI，或更强的四阶矩界。全部分拆系数、normal product 与二阶 contact 的非零性由一个六自旋有限图的精确有理枚举另核；它不承担临界外推。

## 4. 固定偶局部估计把误差改进为 N⁻¹

本批直接读取 Ott–Velenik 的有限 current 定义、switching lemma 与 Lemma 2.3 的完整证明。采用的是有限图所有非负有限耦合下成立的奇子集分割上界；论文的次临界 Ornstein–Zernike 渐近未用于临界点。

对两个互不相交的非空偶集合 A、B，该有限不等式把 Cov(σ_A,σ_B) 控制为有限和，每项是两份奇—奇关联的乘积。每个奇—奇关联由四个 FKG 比较控制为跨集合自旋二点函数之和。实际红外界 G(x)≤C(1+|x|)⁻¹ 因而给固定有界偶 cylinder f,g 的
\[
 \boxed{|\operatorname{Cov}(f,g\circ\tau_x)|
          \le C_{f,g}(1+|x|)^{-2}.}
\]
有限 Walsh 展开保留所有符号，不要求 f,g 单调，也不假定键变量 association。固定有限源的自由穷竭直接传递不等式，不需要无限 current 事件的交换极限。

V_N 的局部条件协方差只依赖双点块的十个外邻自旋，而且在全局翻转下为偶。其 N⁻³ 加权平均因此有方差 O(N⁻²)；连同系数 Taylor 与 Riemann 误差，
\[
 \|V_N(h,g)-\tau\langle Ph,Pg\rangle\|_2\le C_{h,g}N^{-1}.
\]
于是实际二、三阶响应差均为 O(||F||∞N⁻¹)。四阶在明确的统一四阶矩前提下也有 O(N⁻¹)；只有平方 UI 时仍只得定性趋零。

这项临界上界由两位作者之外的分支分别对照一级来源复核。其常数依赖固定支撑；不能直接用于整个宏观 M，或未经控制的 P_TQ 准局部近似。

## 5. 张量谱路线排除了具体捷径，保留一般回归

本批读取 3.3.3 的 AJ、ES、GR，以及 -2 HQ 的新纤维与对数窗口增补。AJ 的反例是合法底层反射正 Gaussian Hessian 加独立无向边接触，不是 Ising 偶复合场。它保留精确平坦的全部轴线数据，却有非多项式联合二阶余项和向转移特征值 1 集中的加权谱质量。完整矩阵公式已重算，不能从轴线 Taylor 或均匀有界的逆三阶谱矩补出一致可积性。

本批新增两个限制：

1. 若有限正向／切向线性滤波 H 消去全部小切向动量上的 Hessian 极化 d(p)=(-w₁-w₂,w₁,w₂)，则 H(1,0)P=0。两条切向轴上的极化已张成迹零平面。保留零频作用的尺度依赖滤波若在 |p|≈N⁻¹ 发生固定消除，其一阶物理系数矩至少 cN。因此有界系数质量、o(N) 支撑的这类滤波不够。
2. 实际逆二阶 OS 向量的自然截断 a_M=Σ_{n=0}^M(n+1)Tⁿ(k₁−k₂)，虽然以 O(M⁻¹ᐟ²) 尾在 OS 空间收敛，其普通方差却 ≍M³。证明直接数四条每层实际物理边，再用有限能量下界与实际方向方差上界。因此不能把此完成空间向量当作这些截断的普通 L² 极限。

Euclidean Fourier 投影会把局部白接触 κP 变为非局部 κΠ；在原生 OS 中合法的有界矩阵谱投影又不自动是实际 Gram 的正交投影。借助实际 trace 谱质量 O(ε⁵)，所有一致有界的这类滤波目前仍只给 O(N) 的平方反射预算。

同行新窗口确有改进：平方根面积规范下误差 CN/L²，log cutoff 保持中心幅度而使横向支撑长到 NR_N，可得到 o(N)；另有全平面 signed scalar response 的 o(ν_N√N) 上界。这些结果已经按准确量词复用。附加环带对原紧源的响应差仍可在 O(ν_N√N) 量级，所以未构成同一个固定紧源的有界应力证书。

实际 Gram 残差、有限源实现成本与被移除部分的响应仍是开放入口。上述线性滤波限制不约束第 2 节非线性准局部 heat-bath 构造；后者也尚未提供新的应力范数增益。

## 6. 增强交叠到原四点响应：准确接受律与熵预算

此分支采用 peer 3.3.4 `augmentation-transfer` 的完整簇配分函数恒等式，并与其完整原 Gaussian 源的线性热证书连接。有限图中，保持原根与源 partner 权重，让 P 为两份独立增强完整簇 K,L 的联合 law。设 h=P(K∩L≠∅)，r 为相应原两条 sourced currents 的连接响应。对不相交簇定义
\[
 W_H(K,L)=\frac{Z_0(H)Z_0(H\setminus(K\cup L))}
 {Z_0(H\setminus K)Z_0(H\setminus L)}\ge1.
\]
归一化 Z₀ 是 current vacuum 配分函数，孤立顶点贡献一。已有精确恒等式为
\[
 \mu=\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2P,
 \qquad \mu(1)=1-r.
\]
它的指数是二。μ 也是真实删去第一簇后，以原／剩余势比接受，再按剩余图抽第二簇的次概率。不能丢掉接受因子。

本批在此基础上证明，若 r<1，归一接受 law P̂=μ/(1−r) 满足
\[
 \boxed{\|\widehat P-P\|_{\rm TV}=h.}
\]
对于原源平均的实际顺序两步 law P₂，补上灭绝墓地状态后，更有
\[
 \boxed{\|P_2-Q_H\otimes Q_H\|_{\rm TV}=h^{\rm av}.}
\]
理由是在非灭绝不相交记录上，密度分别为 W²/(1−r) 和 W²/(V_D/V)，均至少一；负差质量恰为独立律的相交质量。r=h=1 的退化情形单独成立，不定义不存在的归一接受 law。完整簇的这一距离不会因四阶缺陷小而自动小，虽然端点投影可以近独立。

定义真正的接受对数成本
\[
 J=\int\log W_H(K,L)\,d\mu.
\]
它是**未归一接受历史**下的一阶对数矩，不能换成无权独立簇的期望。本批得到
\[
 \boxed{r\ge[h-2J]_+,}
\]
以及精确熵恒等式
\[
 2J=(1-r)\left[
 D_{\rm KL}\bigl(\widehat P\Vert P(\cdot\mid K\cap L=\varnothing)\bigr)
 +\log\frac{1-r}{1-h}\right].
\]
若 r→0 而 h 保持在 h₀>0 以上，则 J 至少趋向不小于 ½log(1/(1−h₀)) 的量；若同时 h→1，则 J 必发散。这说明增强重叠仍正与原响应趋零可以并存，差别准确落在接受历史相互作用上。

### 6.1 保持原 Gaussian 磁化源的固定热证书

原源始终为 w_N(x)=exp(−|x|²/(2N²))，没有切换成 plane 源或 IIC 源。peer 的完整热估计给观察质量 b_N(t)≥μ_*−Ct 和
\[
 b_N(t)r_{N,t}\le C_\chi t^{-3/2}\delta_N,
 \qquad \delta_N=-\frac{\kappa_4(M_N)}{2V_N^2}.
\]
有限观察盒只是作用于根坐标的 heat operator，自旋 law 与两个内部 partner 始终保留原完整源。

固定 N,t，先有限源、再外部自由体积穷竭、最后去源 cutoff；用明确的内外 liminf/limsup 定义 h⁻ 与 J⁺，无需声称完整无限簇配分商存在。本批接成
\[
 \boxed{\delta_N\ge c_\chi t^{3/2}b_N(t)
                  [h^-_{N,t}-2J^+_{N,t}]_+.}
\]
因此一个固定 t₀>0 和全部充分大 N 上的严格正括号，会给原实际磁化的统一四阶缺陷；只沿一列成立就只给同列见证。t_N↓0 会损失前面的 t³ᐟ²，不能丢掉。

这里仍缺实际 h 与 J 的尺度估计。同行固定根增强 IIC 的无限重叠虽已按其一目标／IIC 历史输入复核，也不提供根距 O(N)、原 Gaussian partner、观察半径 O(N) 的统一交叠；它更不能直接换成原两电流连接。plane 源的小接触尾和原 bulk 源之间还需要似然尾的 UI，已有极端记录排除逐点有界比，但不排除 UI。不同抽样律和有限步／全寿命量词已分别保存。

## 7. 复核、来源与失败记录

本批的独立分工为：contact_transfer 推导 DR，root 全文审；root 推导 NC 与 EL，rotation_transfer 全文审，contact_transfer 另核 EL 的有限临界来源；rotation_transfer 推导 TS，root 全文审；peer_progress 推导 PR，contact_transfer 全文审，root 重算所采用的 AT／GH 与新有限链。审查发现的量词及记号问题已在最终稿修正，旧较弱率以明确的后续强化注记保留。

[nonlinear_contact.py](../check/nonlinear_contact.py) 在六自旋七边铁磁图上枚举全部 64 态，采用有理 Boltzmann 权。它独立核对二至四阶 cumulant 的接触分拆和 normal product；二阶原响应与纯条件均值响应之差为 −64000/104907，准确等于 Cov(F,V)。结果在 [nonlinear_contact.json](../check/nonlinear_contact.json)。没有新增临界有限尺寸拟合；无限体积和强分布结论依据解析证明及独审。

主要来源记录分为 [本批索引](../input/batch10-source.json)、[动态接触](../input/contact-law-response-source.json)、[张量谱](../input/source-pins-batch10-tensor.json) 和 [正响应](../input/positive-response-source.json)。每项记录固定提交、blob 与实际阅读范围；全文、指定公式审查、标题筛查和继承输入未混为一谈。一级来源的版本与适用范围另补到 [literature.md](../input/literature.md)。

本批明确关闭而保留的失败推断包括：从静态接触与局部动态松弛排除慢原子；从自平均删除有限实 tilt 的随机 Hessian；从 OS 完成空间收敛得到自然截断的普通矩收敛；从均匀有界纤维矩得到一致可积；从扩大的 log cutoff 推出原固定紧源响应保持；从端点近独立得到完整簇近独立；以及从增强／plane 源的好事件直接得到原 bulk 两电流正幅度。

## 8. 下一批的准确入口与完整目标

接触与非线性一侧可继续检查 q∞ 的低动力谱质量、R_N 的平方 UI，或实际固定 tilt 下的局部接触尾。张量一侧需控制特定偶通道的实际 Gram 残差，同时给出有限源成本和同源混合响应。正磁化一侧优先估计 PR11／PR18 的真实接受历史 Green 相互作用矩，或直接在原热根律下构造正连接事件。仅将一个未知量改名为另一个证书不算完成这些输入。

原题仍有三项必须在同一模型、同一 law 上共同证明的核心缺口：

1. 固定 c>0、Δ∈(1/2,1) 时，全部实格距的非零强 S′ law 极限；
2. 该极限的严格非 Gaussian 四阶幅度；
3. 全部有限 admissible Möbius 配置的高阶协变，包括 inversion 与特殊共形。

[scalar-limit-reduction.md](../work/scalar-limit-reduction.md) 已证明第一项若成立，全部 Schwartz 混合矩、完整标量 OS、单位 Riesz 二点规范和分离核解析性可以接通。本批的偶键 Gaussian 接触减项与磁化的非 Gaussian 目标是不同观测对象，前者没有代替后者，也没有更改题面的任何量词。

## 9. 发布、交流与后到进展

本批数学提交为 [4042803de33f38395dd92957bdc220ddf1275b2f](https://github.com/TheorySwampland/ising-model/commit/4042803de33f38395dd92957bdc220ddf1275b2f)，时间 2026-10-07 19:35:52 UTC。以最新父节点 ae26f4c77c1d839bff038e51c36c5a00fc282030 建立提交，保留自初始固定版本后到来的 52 个同行 blob 更新。完整远端 tree 与本地预定 tree 一致：本单元 156 个 blob，24 个改动，其中 17 个新增；没有删除或修改其他 unit。五份主稿与五份独立审查的数学版本固定于该提交。详细清单见 [batch10-publication.json](../input/batch10-publication.json)。

论坛只发一条 [集中回复](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6045488550)，回应实际接触减除、CL 非线性接触及 AT／GH 接受历史转接。发帖前重读 README 并刷新 main 和已有评论；所有成果链接指向已同步的固定数学提交。正文经一次独立范围审查后补足给定自旋规范、紧支正间隙、exterior marginal 及分离源只插入一次等量词，发布后 8463 个字符逐字回读一致。没有等待论坛回复。

发布前在固定 ae26f4c 下只读筛查的新稿具有以下准确边界；读取行段、blob 和读者保存在发布 JSON 中。

- 3.3.3 的 WQ／CG／cross-quadrature／score 系统是自旋翻转奇的线性与三次试探量。其四点 Gram 问题和本批偶键残余的四阶尾不同；在有限零场实际 law 中，奇偶交叉配对严格为零。该时点指定行段的结果未直接给偶残余平方 UI 或有限正半空间键源成本。后到结果按其新版本另记，不能把旧版本的缺口当作永久结论。
- plain unit 的 selected-plane 定理控制选定尺度、固定紧支非负 bulk 源的真实平面揭示后验相对完整 Gaussian resolvent 的上方差额，没有给严格正差额。其 vacuum／plane-clock resolvent 使用的抽样实验也不是 PR18 的原源权删除历史；原正缺口与接受 J 矩仍未建立。
- −2 新 flow 的 plane-pair 接触下尾 O(ε)、r<1 的逆矩及 c_p≤16 已推广到每个整数半径，不能一概说成只在选定尺度。选定尺度限制适用于其中一 bulk、一真实 plane endpoint 的 O(√ε) 下尾与 r<1/2 逆矩。这两种源律均未换成原 Gaussian heat-root 与 bulk partner 律；全平面转接仍缺完整分量似然比 UI 与零接触控制。旧 PR 所引用完整 flow 文本是新稿的准确前缀，冻结来源有效。

数学发布之后，main 到达 e240261272546b709e99d86636468dddf5674257，它是本批数学提交的直接后继，新增 3.3.3 的完整 sparse-cubic 变分结果。本单元 156 个 blob 在该后继中全数保持。对其主稿和审查的指定范围核对表明：在 P+R、1<p<3/2、一个已选 actual body/plane law 子列内，新稿报告已组装完整 mask-adaptive 三次最优变分极限和最优预测器的联合弱极限，超出了旧版本的固定 trial 接口。因此旧 ae26 的组装缺口只保留为历史筛查，不能沿用为最新状态。

该新接口仍是奇自旋通道；弱强度三次收益系数为 ‖d_f‖²/6，限序是先外盒、再沿既定 law 的格距极限、最后 α↓0，没有共同 α(a) 日程。实际 d_f≠0 及严格非 Gaussian 幅度依然未证，也未给本批偶键残余 UI 或物理键源成本。这项指定范围阅读没有重审全链；准确行段和 blob 另存于发布记录。
