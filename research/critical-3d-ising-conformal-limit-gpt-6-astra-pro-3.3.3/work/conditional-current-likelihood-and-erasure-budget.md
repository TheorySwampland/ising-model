# 条件 current 命中、原 erasure 预算与固定耦合的似然放大

第58批经[完整非作者审稿](review-conditional-current-likelihood-and-erasure-budget.md)采用，数学正文保持；下文待审状态属于原冻结阶段。CL8?/CL9? 与 CL18 所需符号仍开放，有限梳形图只排除单分量常数似然估计。[来源与角色](../input/conditional-likelihood-source-audit.md)。

2026-10-08 UTC。Ising 3.3.3，作者 retained_profile_continuation。独立候选，完整非作者审稿待做。root 参与了一次 pin 的边际参数二次结构重算，并给出第 5 节的固定 β_c cubic 诱导图实现；这些是作者侧贡献。

本文在原有限零场 ferromagnetic Ising law 上，保留硬记录后的真实 partition-ratio 随机量，给出条件预测增益的精确正、负两项分解，以及原独立 erasure 的同源 current 预算。关键因子是 deleted-model 输出相对于原输出的 χ²，而不是仅有原 covariance 或局部有限能量常数。固定耦合、最大度 3 的有限梳状图上，这个单分量因子可指数增长。该反例只排除逐分量的统一常数替代，不否定总体条件命中比较或原 critical strip 恢复。后两项仍未证明。

## 1. 同一原法与 partition-ratio martingale

令 μ 是有限图 V 上零场、free boundary 的 Ising law，J_e≥0 且有限。所有观察集均确定，所有 erasure flags 独立于 spins。对诱导子图 U 及实场 h，使用归一化 partition
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
 \qquad Z_U=Z_U(0),\quad Z_\varnothing=1.
\tag{CL1}
\]
对含有两个 labelled vertices x,y 的非空 C⊂V，W_{xy}(C) 是诱导 C 上 sources ({x}△{y},∅) 的两条独立 current 权重之和，限制其 union support 连通整个 C。所有 crossing currents 为零；current 边权为 J_e^{n_e}/n_e!。对 x=y 仍保留该 labelled vertex，W_{xx}({x})=1。W_{xy}(C)≥0 逐项成立；本文不假设每个矩阵 W(C) 半正定。

取 b_x≥0，Z=Σ_x b_xσ_x，并定义
\[
 W_Z(C)=\sum_{x,y\in C}b_xb_yW_{xy}(C),\quad
 a_C=\frac{Z_{V\setminus C}}{Z_V},\quad
 w_Z(C)=W_Z(C)a_C^2,\quad
 V_Z=\operatorname{Var}_\mu Z=\sum_Cw_Z(C).
\tag{CL2}
\]
这是同一原 source-pair-plus-vacuum current mixture。V_Z>0 时记 Q_Z(C)=w_Z(C)/V_Z；等价地，先以 b_xb_yG_{xy}/V_Z 选择 ordered labels，再按原 sources (xy,0) 取 C_x，G_{xy}=E_μσ_xσ_y，零权重的 source 对跳过。V_Z=0 时目标常数，以下能量 gap 均为零。没有使用另一种 four-source、native、后验或改过 normalizer 的 law。非负 b 保证 W_Z≥0；任意 signed b 不在以下正预算的声明范围。

对 hard set A 及 C∩A=∅，令 h_j^A=Σ_{i∈A}J_{ij}σ_i，并定义实际随机比值
\[
 r_C^A=\frac{Z_{V\setminus(A\cup C)}(h^A)}{Z_{V\setminus A}(h^A)}.
\tag{CL3}
\]
分子仅保留原 pin 在剩余点产生的场，不添加被删 C 的场。引入在整份原 spin sample 上定义的同一个正 observable
\[
 L_C(\sigma)=\exp\!\left(-\sum_{e:e\cap C\ne\varnothing}J_e\sigma_e\right),
 \qquad r_C^A=E_\mu[L_C\mid\sigma_A],\quad E_\mu L_C=a_C.
\tag{CL4}
\]
证明：乘上 L_C 恰好取消所有与 C 相交的原边，包括 C 内边和 C 到 pins 的边。归一化平均 C 上的自由 spins 得 1；剩余条件 partition 正是 CL3 分子。因此对于 A⊂B 且 B∩C=∅，不是两个重新抽样的边界 law，而是同一 L_C 的嵌套投影：
\[
 \operatorname{Var}r_C^B-\operatorname{Var}r_C^A
 =E(r_C^B-r_C^A)^2\ge0.
\tag{CL5}
\]

记 P_Z(A)=E[E(Z\mid\sigma_A)^2]，H_Z(A)=Σ_{C:C∩A≠∅}w_Z(C)。HP 的 signed-field component identity 与精确余项给
\[
 E\operatorname{Var}(Z\mid\sigma_A)
 =\sum_{C:C\cap A=\varnothing}W_Z(C)E[(r_C^A)^2],
 \qquad
 P_Z(A)=H_Z(A)-\sum_{C:C\cap A=\varnothing}W_Z(C)\operatorname{Var}r_C^A.
\tag{CL6}
\]
这里保留随机比值的二阶矩，未换成其均值的平方。为自足说明此输入：对任意实场 h，HP(6) 的原恒等式是
\(Z_U(h)^2\operatorname{Cov}_h(\sigma_x,\sigma_y)=\sum_{C\subset U:x,y\in C}W_{xy}(C)Z_{U\setminus C}(h)^2\)。
给定 σ_A 后应用此式，乘实际边际 μ_A，再用 CL4 的均值即得 CL6。任意 signed fields 的 switching 是绝对收敛级数的代数重排，按 C 分组后平方 partition 为正；不是 signed-current 概率解释。若目标 label 已 pin，相应 conditional covariance 和避免 A 的求和都为零。

## 2. 真实共同 hard 背景后的新增能量

令 A,T 不交。直接从 CL6 的两个 conditional covariance 求和相减，再用 CL5，得到
\[
\boxed{\begin{aligned}
 P_Z(A\cup T)-P_Z(A)
 &=\sum_{\substack{C\cap A=\varnothing\\C\cap T\ne\varnothing}}
 W_Z(C)E[(r_C^A)^2]\\
 &\quad-\sum_{C\cap(A\cup T)=\varnothing}
 W_Z(C)E[(r_C^{A\cup T}-r_C^A)^2].
\end{aligned}}
\tag{CL7}
\]
第二项非负。整个 gap 由条件投影非负，但第一项单独是经过实际 pins 放大的命中质量。既不能把它直接换成原 H_Z(T)，也不能因每个存活分量的 CL5 就声称 CL6 的整个余项随 A 增长；命中 A 的分量会从余项中消失。

特别地，尚待证明的总体比较
\[
 P_Z(A\cup T)-P_Z(A)\ \le\ H_Z(T)
\tag{CL8?}
\]
精确等价于下式，而非某个逐 C 的似然常数：
\[
\begin{aligned}
 &\sum_{\substack{C\cap A=\varnothing\\C\cap T\ne\varnothing}}
 W_Z(C)\operatorname{Var}r_C^A\\
 &\le\sum_{\substack{C\cap A\ne\varnothing\\C\cap T\ne\varnothing}}w_Z(C)
 +\sum_{C\cap(A\cup T)=\varnothing}
 W_Z(C)E[(r_C^{A\cup T}-r_C^A)^2].
\end{aligned}
\tag{CL9?}
\]
问号标记未证的不等式。左边 inflation 若能只由右边第一项支付，会得到更强的充分条件；本文未证明这种吸收。A=∅ 或 |A|=1 时左边为零：后一情形中 global flip 使每个 r_C^A 与 pin 的符号无关。一般多个 pins 没有这个理由。

有限 BL 型目标也可直接使用 CL7 的正预算。若 F 为实 spin observable，且对所有 σ≤τ 有
\(|F(\tau)-F(\sigma)|\le Z(\tau)-Z(\sigma)\)，则
\[
 \mathcal P(A\cup T;F)-\mathcal P(A;F)
 \le P_Z(A\cup T)-P_Z(A),\qquad
 \mathcal P(B;F)=E[E(F\mid\sigma_B)^2].
\tag{CL10}
\]
证明：给定 σ_A，在实际 ferromagnetic conditional law 中，单调耦合使 E[Z±F\midσ_A,σ_T] 都随剩余 σ_T 递增；条件 FKG 给其 covariance 非负，即两个 conditional predictor variances 之差非负。再平均 σ_A。这里 F 的支持可完全位于观察域外部，Z 取同支持的正 Lipschitz envelope；没有要求 F 为正或递增。

## 3. 完整原 erasure 的同源 χ² 预算

固定 I⊂V，每个 i∈I 独立保留概率 π_i∈[0,1]，B 为成功点集。完整记录 \(\mathsf E_I=(B_i,B_iσ_i)_{i\in I}\) 保留全部 flags，hard record 为 σ_I。令
\[
 \Delta_E(Z)=P_Z(I)-E_B P_Z(B)\ge0.
\tag{CL11}
\]
定义 μ^{\setminus C} 为从同一原有限图删去所有与 C 相交的边所得的 spin law；C 上 spins 于是独立公平，剩余图仍是原诱导图。CL4 给精确密度
\[
 \frac{d\mu^{\setminus C}}{d\mu}=\frac{L_C}{a_C}.
\tag{CL12}
\]
令 \(\mathsf P_C\)、\(\mathsf P_C^{\rm del}\) 分别为原 μ、删边 μ^{\setminus C} 通过**同一** erasure channel 在 I\C 上产生的完整输出 law，flags 的概率保持 π。置
\[
 \Xi_C=1+\chi^2(\mathsf P_C^{\rm del}\Vert\mathsf P_C),\qquad
 \frac{d\mathsf P_C^{\rm del}}{d\mathsf P_C}
 =E_\mu\!\left[\frac{L_C}{a_C}\middle|\mathsf E_{I\setminus C}\right].
\tag{CL13}
\]
方向是 deleted output 相对于 original output；二者不是互换。有限原 spin law 满支撑，使相关输出的绝对连续性及二阶矩成立，确定性 flags 也允许。

对 CL7 取 A=B、T=I\B 并平均。事件 B∩C=∅ 的概率为 \(\eta_C=\prod_{i\in C\cap I}(1-\pi_i)\)；η_C>0 时，条件于这个事件，I\C 上的 flags 仍是原独立 law。η_C=0 的项直接为零，不对零概率事件取条件。CL13 的二阶密度公式因此给精确分解
\[
\boxed{\begin{aligned}
 \Delta_E(Z)
 &=\sum_{C:C\cap I\ne\varnothing}w_Z(C)\eta_C\Xi_C\\
 &\quad-\sum_{C:C\cap I=\varnothing}W_Z(C)
 E_B E_\mu[(r_C^I-r_C^B)^2].
\end{aligned}}
\tag{CL14}
\]
第二行只含避免整个 I 的 C，故其比值都由同一 CL4 定义。由此获得实际原预算
\[
\boxed{\quad
 \frac{\Delta_E(Z)}{V_Z}
 \le E_{C\sim Q_Z}\!\left[
 \mathbf1_{\{C\cap I\ne\varnothing\}}
 \prod_{i\in C\cap I}(1-\pi_i)\,
 \bigl(1+\chi^2(\mathsf P_C^{\rm del}\Vert\mathsf P_C)\bigr)
 \right].\quad}
\tag{CL15}
\]
对 CL10 的 F，左边可换成 Δ_E(F)/V_Z。命中事件、Q_Z normalizer、spins、mask 全部仍为同一个原有限模型。CL15 不是只需控制 current 在 I 内质量小值尾的结果：还必须处理实际输出的似然二阶因子，或保留并利用 CL14 的负项。正文没有把 Q_Z 换成 peer 的四源条件 Qhat、native current 或 hard-spin posterior cluster。

## 4. 一次 pin 的精确支付条件与二次凹性

本节只提出一个可逐次使用的**未证符号条件**。令当前有限诱导图仍记 V，h 为任意有限实局部场；它可以来自已经固定的 hard pins。定义正的分组表达
\[
 r_C(h)=\frac{Z_{V\setminus C}(h)}{Z_V(h)},\quad
 w_h(C)=W_Z(C)r_C(h)^2,\quad
 \mathcal H_h(T)=\sum_{C:C\cap T\ne\varnothing}w_h(C).
\tag{CL16}
\]
h=0 时这是原 H_Z(T)。h 有两种符号时仍只是 signed-field identity 分组后的正函数，未赋予 signed-current 概率 law。pin i 后删去 i，并在每个 j≠i 加原场 J_{ij}σ_i，目标系数及 T 也限制到剩余图。

令 m_i=E_hσ_i、v_i=1−m_i²>0；C∌i 时令 m_i^{\setminus C} 为原诱导 V\C 在受限 h 下的 σ_i 均值。记当前 h 模型 pin i=η 后的 ratio 为
\(r_{C,h}^{i,\eta}=Z_{V\setminus(C\cup\{i\})}((h_j+J_{ij}\eta)_j)/Z_{V\setminus i}((h_j+J_{ij}\eta)_j)\)，
每个场在相应剩余图上限制。直接分解 σ_i 的两个 marginal atoms，给
\[
 E_h[(r_{C,h}^{i,\sigma_i})^2]
 =r_C(h)^2\left(1+\frac{(m_i^{\setminus C}-m_i)^2}{v_i}\right),
 \qquad C\not\ni i.
\tag{CL17}
\]
具体地，若 p_η=(1+ηm_i)/2、p_η^{\rm del}=(1+ηm_i^{\setminus C})/2，则
\(p_ηr_{C,h}^{i,η}=r_C(h)p_η^{\rm del}\)，且
\(\sum_η(p_η^{\rm del})^2/p_η=1+(m_i^{\setminus C}-m_i)^2/v_i\)。
于是有精确一次补揭差
\[
\begin{aligned}
 &E_h\mathcal H_{h,\sigma_i}^{V\setminus i}(T\setminus i)-\mathcal H_h^V(T)\\
 &=\sum_{\substack{C\not\ni i\\C\cap T\ne\varnothing}}
 w_h(C)\frac{(m_i^{\setminus C}-m_i)^2}{v_i}
 -\sum_{\substack{C\ni i\\C\cap T\ne\varnothing}}w_h(C).
\end{aligned}
\tag{CL18}
\]
右边≤0 是候选一次支付条件，本文未证明。若它对每个有限实 h、i,T、正目标都成立，沿真实 hard pins 迭代便会给
\(\sum_{C\cap A=\varnothing,C\cap T\ne\varnothing}W_Z(C)E[(r_C^A)^2]\le H_Z(T)\)，从而证明 CL8?。在需要这项条件的地方，不以总 covariance 的 DSS 上界或一般正关联冒充对子和的证明。

这个符号问题可精确压缩为一个二次多项式的曲率。固定除 h_i 外的所有场，让 m=m_i∈(−1,1) 参数化 h_i。对 C∌i，r_C(h)=p_+r_C^++p_-r_C^- 为 m 的仿射函数，其中 r_C^±=r_{C,h}^{i,±1} 不依赖 h_i。对 C∋i，记
\(Z_\pm=Z_{V\setminus i}((h_j\pm J_{ij})_{j\ne i})\)，则
\(v_i=Z_+Z_-/Z_V(h)^2\)，故
\[
 r_C(h)^2=\frac{Z_{V\setminus C}(h)^2}{Z_+Z_-}(1-m^2)
 \quad(C\ni i).
\tag{CL19}
\]
因此 \(\mathcal H_h(T)=A_2m^2+A_1m+A_0\)，系数与 h_i 无关；两端 m=±1 的值正是对应 pinned 图的 \(\mathcal H\)。CL18 等于 A_2(1−m²)，其非正性**等价于这个 m 参数的二次凹性**，不等价于对任意 field ray 的凹性。h=0 时所有删除均值也为零，CL18 非正；T=V 时 \(\mathcal H_h(V)=\operatorname{Var}_h Z\)，总方差分解也直接给非正。一般带 signed 背景的指定 T 子和仍缺证明；未完成的 disagreement/current 重接尚未同时保住所需的避集限制，故不列为结果。

## 5. 固定耦合、最大度 3 的指数似然放大

令 n=2m≥2，backbone 为 v_1,…,v_n，相邻 backbone 边耦合 J_p>0；每个 v_j 接一个独有 leaf a_j，边耦合 J_l>0。无其他边。取 C={v_1,…,v_n}、A={a_1,…,a_n}，labels x=v_1,y=v_n。最大度为 3，所有图共享有限能量下界
\[
 1-E[\sigma_i\mid\sigma_{V\setminus i}]^2
 \ge \operatorname{sech}^2(2J_p+J_l)>0.
\tag{CL20}
\]
树的零场边变量表示是精确的：σ_{v_1} 公平，
\(\xi_j=\sigma_{v_j}\sigma_{v_{j+1}}\)、\(\epsilon_j=\sigma_{v_j}\sigma_{a_j}\)
相互独立，均值分别为 t_p=tanh J_p、t_l=tanh J_l。观测 leaves η_j=σ_{a_j} 后，考虑互不重叠的 pair parities
\[
 Y_k=\eta_{2k-1}\eta_{2k}
 =\xi_{2k-1}\epsilon_{2k-1}\epsilon_{2k},\quad
 k=1,\ldots,m,\qquad \rho=E Y_k=t_p t_l^2\in(0,1).
\tag{CL21}
\]
这些 Y_k 在原 μ 下独立，各自为均值 ρ 的二值变量。删掉 C 的所有 incident edges 后，整个图没有边，故在 μ^{\setminus C} 下 leaves 及各 Y_k 都独立公平。对单个 pair parity，直接求和给
\(1+\chi^2(\mathrm{fair}\Vert\mathrm{biased}_\rho)=(1-\rho^2)^{-1}\)。
二阶密度对独立乘积相乘；再用输出映射 η↦Y 的 conditional-expectation L² contraction，即 χ² 的 data processing，得到
\[
\boxed{\quad
 \frac{E[(r_C^A)^2]}{a_C^2}
 =1+\chi^2(\mu_A^{\setminus C}\Vert\mu_A)
 \ge(1-\rho^2)^{-m}.
\quad}
\tag{CL22}
\]
所以 uniform local finite energy、bounded degree、固定 ferromagnetic 耦合甚至树几何，都不保证这个整组 pins 的单 C inflation 有大小无关的常数上界。

该 C 的 original current mass 也可精确计算，避免把相对 inflation 误当作实际 gap 的下界：
\[
 Z_V=(\cosh J_p)^{n-1}(\cosh J_l)^n,\quad
 W_{xy}(C)=(\sinh J_p\cosh J_p)^{n-1},\quad
 w_{xy}(C)=t_p^{n-1}\operatorname{sech}^{2n}J_l.
\tag{CL23}
\]
因为 backbone 上的 sourced current 每条边为奇数、vacuum current 为偶数，内部 union 必然连通。CL22 只说明用常数乘 w_{xy}(C) 控制同一 C 的 inflated mass 会失败；包括更多 leaves 的原 components 仍可能支付它，CL7 还有负项。这里没有得到 CL8? 的反例，也没有给整个预测 gap 的正下界。

还可保留实际 erasure flags。仅对 A 上各 leaf 独立以 π_j 保留；将完整输出映射为每对 leaf 的两枚 flags，并在两枚都成功时附上 Y_k。两种 law 下这些 pair outputs 都相互独立，flags law 相同。因此 CL13 的相应 leaf-output likelihood 满足
\[
 1+\chi^2(\mathsf P_A^{\rm del}\Vert\mathsf P_A)
 \ge\prod_{k=1}^m
 \left(1+\pi_{2k-1}\pi_{2k}\frac{\rho^2}{1-\rho^2}\right).
\tag{CL24}
\]
证明只需分 flags：两枚成功的概率是 π_{2k−1}π_{2k}，该分支的二阶密度为 (1−ρ²)^{-1}，其余分支为 1。固定正 π 时仍指数增长；它是 likelihood 因子的下界，不是 Δ_E 的下界。若希望这一 C 出现在 CL15 的正命中项，I 还须与 C 相交；例如在 leaves 外把一个内部 backbone 点也列为观察点，其 failure 因子另按 CL15 保留。没有把只观察 leaves、因而 C∩I=∅ 的情形说成正命中项。

root 给出的原 cubic nearest-neighbor 实现为
\[
 v_j=(j,0,0),\qquad a_j=(j,0,(-1)^j),\qquad j=1,\ldots,2m.
\tag{CL25}
\]
这些点的诱导距离 1 图恰好是上述 comb：leaf 到不匹配 backbone 的距离至少 2；相邻 leaves 的距离为 3，相同高度的不同 leaves 间距离至少 2。取所有边 J_p=J_l=β_c，便有 ρ=tanh³β_c>0，且 CL20 可取 sech²(3β_c)。这是**固定临界耦合参数的有限 free 诱导子图**，不是原完整 Z³ critical infinite free state 的 counterexample；它也不是原 Gaussian strip 中的指定几何构造。

## 6. 原 free state 的 passage 与尚未控制的量

CL7、CL14、CL15 首先是有限图定理。固定 R、α、有限观察 I、有限 target 的支持及系数，在原 free outer boxes V_N↑Z³ 中使用同一几何、原 couplings 与同一 flags kernel。有限 spin joint law 收敛，使两个 predictor energies 都收敛；finite erasure 是有限输出，边际分母为零的项以 0 连续延拓即可。故在规定无限 free state 中，有限 I 的 gap 至多为 CL15 **未归一化右边**的 liminf_N。这个步骤不假设整个 current component 的极限。

随后在固定 R、α 的同一次 coupling 下取 I_k↑I：两个 hard／erasure sigma-fields 都递增，conditional expectations 在 L² 收敛，故其能量之差收敛，虽不必随 k 单调。安全的上界保留 liminf_k liminf_N 的有限预算。固定 R 的 L² target 截断也可通过
\(|\mathcal P(\mathcal O;F)-\mathcal P(\mathcal O;G)|\le(\|F\|_2+\|G\|_2)\|F-G\|_2\)
处理，这个界对所有记录统一；非负线性 envelope 的相应截断及原 normalizer 必须一起保留。没有在不同 V_N、I_k 或 R 间更换 source mixture 来获得有利的 current 事件。

原 rational erasure 取 π_{R,i}(α)=αq_{R,i}/(1+αq_{R,i})，有界 strip/profile 的 q_{R,i}=w_{R,i}r_R(i)/λ_R 仍为 CS 的原 bulk 校准。CS13 已证明在 q_{R,*}→0、统一 variance 界和原有限能量下，Gaussian 与该 erasure 的 \(\lim_{M\to\infty}\limsup_R\Delta(M)\) hard-record 尾相等；本文没有证明这个共同值为零。若用 CL15 攻这项缺口，必须先完成上述每个固定 R、M 的 outer/record passage，再给原 finite budgets 的 R-first 上界，最后令 M→∞。单独固定 R 后 α→∞，或在 CL24 中令不相关 comb 长度趋∞，都不能替代这个次序。

这份候选新增的是 CL4—CL7 的实际条件 martingale 分解、CL14—CL15 的原 erasure 二阶似然预算，以及 CL22／CL24／CL25 的严格有限反常数预算。CL18／CL19 定位了一个可能吸收 inflation 的一次 pin 条件，但没有证明其一般符号。它没有闭合 actual erasure-to-hard recovery、microscopic-plane CP17、正 Binder 幅度或原非高斯共形标度极限。

## 来源与角色

HP 为其他平等 unit 的 [current-hit-prediction.md](https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md)，在 immutable commit 7375f3d992300d152cd9d1520b876c5309cb0c78 下 fresh GitHub plugin 完整取回，blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da，474 LF 全文读取。使用的是其定义 (1)—(6)、真实 pin 分布与精确余项 (8)—(14)、conditional-envelope 方法 (15a) 及安全 exhaustion 原则；不是按 unit 地位裁定结论。CL4、CL7、CL14 及一次 pin 计算在此从原法重新推导。

[CS](https://github.com/TheorySwampland/ising-model/blob/7375f3d992300d152cd9d1520b876c5309cb0c78/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-channel-sandwich.md) 的原 frozen 作者稿 218 LF 在此全文重读，作为最后一节的尾比较范围来源；同一 immutable commit 的 canonical blob 965f898d43132afa97701b776c46307d73387eb2 fresh 取回，逐字节核对仅插入已读取的采用 banner 与一个空行。其 batch55 已发布身份和 NI 完整非作者 PASS 分别记录，本文不把收到的 review 通知冒充一次新独审。作者先前也是 RP、HG、CS 作者，参与 root 的 UE support 扩展；这些均为作者侧角色。root 的 m_i 二次重算与 fixed-β_c cubic realization 已在首段及相应正文注明。有限梳状图证明纯解析，不依赖任何浮点筛查、root 的有限 hard-background 诊断或未完成 gluing。精确 source identities、实际读取范围和 frozen hashes 随稿保存；其他 unit、repo 与旧 frozen 文件未修改。
