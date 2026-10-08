# 第十六批集成：完整奇支撑成本、真实分量方差与平面响应

2026-10-08 UTC。协调与集成：root。本文件汇总新证明、实际完整复核、有限计算与失败边界；最后的导航／来源转录由[独立集成审读](review-batch-16-integration.md)另行绑定。作者稿保留其冻结时的待审标签，采用以精确版本的最终非作者审稿为准。**原始完整联合命题仍未解决，亦未被严格否定。**

本批最直接的变化是：更换为完整 marked odd-union 的原始停止记录后，预测成本的原始均值已经与第四缺陷双向可比。同时，真实分量删除下的方差比较可在三 junction 胞腔树与任意图的至多两 seed 情形证明；自然平面的微观信息和宏观线性预测分别有新的严格估计；偶 source Harnack 则化成保留权重的有限连通计数比较。这五条结果各有明确边界，尚未组成原题的证明。

## 1. 任务、固定对象与本批角色

[完整题面](../input/problem.md)仍是唯一目标：固定单位耦合、零场、临界自由边界三维最近邻 Ising 态；存在固定纯幂 \(c a^{3-\Delta_\sigma}\)、\(\Delta_\sigma\in(1/2,1)\)，使全部实数 \(a\downarrow0\) 上无子序列地收敛为非高斯随机温和分布，并同时满足全部 Schwartz 混合矩、scalar OS（含 clustering）、分离点光滑核、规定的二点规范及包含特殊共形变换的完整 Möbius 协变。已有实际方差规范的 SQ 子序列结果不替换这些量词。

本批旧基线为数学提交 9ef3511d45c2f1bf62955e80a83684c4ecdfa8df 与回执提交 82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04，共 298 个研究文件及一个占位文件。起始完整 main 为 dd00d5dfbfb0e0529e90ae11a09eb07062a8cdaa，中途核准为 d7ce0b949db860c7a5d6458c148b97fc6431edb0；第一次发表准备刷新为 7404060d9785cf63ea89bda20f6b87b621e46131。其他 unit 与根规则只读。旧 292 个非导航研究文件维持原字节，只允许六个旧导航更新。真实 commit/ref 更新及并发保护由发生后的回执记录，不由本稿预先声称。

| 新主稿 | 主要形成者 | 完整非作者审稿 | 角色说明 |
| --- | --- | --- | --- |
| [CP v3](complete-parity-native-cost-batch16.md) | native16；root 提出两项记录／限序校正 | [fusion16 完整独审](review-complete-parity-native-cost-batch16.md) | root 的全读与两次校正属作者侧贡献 |
| [CV v3](three-port-component-cloud-variance-batch16.md) | root | [native16 完整 v2 独审与 v3 绑定](review-three-port-component-cloud-variance-batch16.md) | v3 只澄清最少删一端口的情形，13 个显示式不变 |
| [MD v2](plane-local-information-decoupling-batch16.md) | plane16 | [fusion16 完整独审](review-plane-local-information-decoupling-batch16.md) | v1 已形成后才接入 DV；旧 MD1–21 与 §1–6 原字节保留 |
| [LR v1](plane-output-linear-response-budget-batch16.md) | plane16 | [root 完整独审](review-plane-output-linear-response-budget-batch16.md) | root 是旧 QT 作者与 PC 审稿者，该祖先不算新的独立票 |
| [FC v1](even-source-flow-corners-batch16.md) | fusion16 | [root 完整解析与一次精确复跑](review-even-source-flow-corners-batch16.md) | 计数范围、早期 unsigned 错误及修复均保留 |

五份主稿均已完成各自的完整非作者复核。native16 的最终集成审读核对采用、相互接口、精确导航差分与实际记录；其 CP 作者及 CV 审稿角色仍披露，不将集成再算作 CP 独立证明。plane16 的导航建议仅作只读定位与范围核对，不算新数学独审。

## 2. CP：新完整奇支撑成本与原始第四缺陷

仍从同一非负源 \(f\) 抽两次原始有序二点源对，分母 \(V_f^2\)，不除以碰撞概率。定义
\[
 \delta_f=-\frac{\kappa_4(\sigma_f)}{2V_f^2}
 =Q_f(\mathcal E_4).
 \tag{B16.1}
\]
新的规则完整探索包含全部物理标记的 \(\eta_1\cup\eta_2\) 分量；两色都为奇的边必须跟进。每条 incident edge 同步读两色值，包括全部零值。最后已查两色限制各自具有完整 prescribed boundary，余图是删除所有已查边的真实 \(H\)。其任意两条无源 parity 都是合法且唯一的 cylinder completion，剩余原始整数电流恰为两个独立真空；已查 00 边的总正支撑 padding 概率为 \(t_e^2\)。

这与旧 NS 的最小 boundary-balanced 停止不同。新已查正支撑若已合并全部标记，令成本为一；否则在真实双真空余图逐次读完整分量，首次命中另一端口集合即停，失败才删除真实分量。每步记实际命中概率 \(p_i\) 与同一余图上全部目标自旋的线性预测能量 \(q_i\le p_i\)。令 \(\mathcal C^{cp}\) 为到达步骤的 \(q_i\) 和，\(L^{cp}\) 为初始完整记录下的条件均值。

unit 2 的三配对注入及同行 PB 的 pairing-invariant 加权版本，提供完整单色 marked odd components 相交的原始质量至少 \(2\delta_f/3\)。这个常数与注入归功原来源。本批新增的是上述相交必落在新停止规则的已合并分支，因此
\[
 \frac23\delta_f
 \le E_{Q_f}\mathcal C^{cp}=E_{Q_f}L^{cp}\le\delta_f,
 \qquad
 \frac23\delta_f\le E_{Q_f}(\mathcal C^{cp})^k
 \le\frac{k!+2}{3}\delta_f,
 \quad
 \frac23\delta_f\le E_{Q_f}(L^{cp})^k\le\delta_f.
 \tag{B16.2}
\]
这里 \(k\ge1\) 固定，\(0\le L^{cp}\le h\le1\)，实现值 \(\mathcal C^{cp}\) 不被当作逐记录概率。阶乘上界来自旧 FH 的自适应首次成功 hazard 递归。设已合并概率为 \(\gamma\)，则 \(2\delta/3\le\gamma\le\delta\)，未合并部分只余 \(\delta-\gamma\le\delta/3\) 的平均命中质量；同样改善首成功捕获的矩预算和指数上界。

实际临界 passage 必须先固定物理 tuple，保留 **TOTAL** 正支撑 \(\operatorname{supp}(n_1+n_2)\) 中至多两个完整 marked components、两色内部整数计数及全部零 crossing；只保留两个单独颜色的 rooted components 不足。有限 total record 决定新 closure 和其一层 collar，并容纳后续每个到达分量。固定 tuple 的一致可积性使用通用 \((2k)!\)，不能先用依赖三配对平均的强化常数。之后才作有限同源混合、固定实 \(R\) 的完整 Gaussian 源尾，最后改变 \(R\)。CP v2/v3 正是这两处 root 校正，全部 26 个显示块未变。

因此在每个实际实尺度，完整 Gaussian 源的新成本原始平均与 \(\delta_R\) 双向相当；\(\delta_R\to0\) 与新成本原始平均消失等价。**这没有证明任一原始平均有正下限，也不把同一比较赋给旧 NS 成本或一般余图的 \(p_i/q_i\)。**

PB/JW 已有的 total-odd、total mass、full cloud cost 与两个旧条件均值五元窗口，可保留同一个原始 coarse 记录和独立 compatible lift，再加入原生相交及 \(\mathcal C^{cp}=L^{cp}=1\)，原始质量至少 \((2p/3)\delta_R\)。旧 full-cloud cost 不是新首次命中成本，两个旧均值也不成为相交条件下的新条件均值。回到原始律仍带 \(\delta_R\)。

## 3. CV：只比较真正出现的分量删除

CV 的图是至多三 junction 的任意内部 cell，经 cell/junction incidence forest 相接；所有 seed 与非零 observer 都在 junction。全局无源电流在各 cell 上恰独立无源，终端 partition 取 join 得全局连接。不要求每个任意删点域都具有完整随机支撑单调性。

若一个连通集合从 junction 出发并进入一个 cell，路径必经过该 cell 的 junction。因此真实 junction 分量触及的每个 cell 至少失去一个 junction，至多余两个终端。两个存活终端的连接只有一个 Bernoulli 参数，原始双真空中恰为 \(G(u,v)^2\)；GKS 比较真正删点前后的二点函数即可耦合其 partition。独立 cell 耦合加 join 给这类 admissible 删除后的命中均值不增。较大图的两个存活终端允许经后来删除的第三 junction 相连，不误改其 marginal。

令 \(M\) 为全部 seeded 真空分量的 observer 总质量，\(\mu=EM\)，\(A\) 为逐分量发现的可预测质量和，\(S\) 为同一个 seeded 分量内有序 observer 对质量。读完整 \(C_z\) 后余图仍是原始双真空，精确展开为
\[
 EM^2=S+\sum_zg_zE\!\left[
  \mathbf1_{\{C_z\cap T\ne\varnothing\}}
  \mu_{H\setminus C_z}(T\setminus C_z)\right].
 \tag{B16.3}
\]
插入实际分量删除均值比较，得 \(\operatorname{Var}M\le S\)。继承并独立核对的三点同分量上界和真实 covariance Gram 估计，再给
\[
 \operatorname{Var}M\le S\le2\Lambda\mu,
 \quad E(M-A)^2=S-E\sum_i m_i^2\le2\Lambda\mu,
 \quad\operatorname{Var}A\le8\Lambda\mu.
 \tag{B16.4}
\]
\(\Lambda\) 是确定原图上 weighted Ising covariance 的算子范数；没有将协方差差矩阵当作 Loewner 非负。forest 的常数一与四为既有机制。CF 的有序分量接口、BT 的较强 hereditary 充分条件、ST 的原 cell factorization 均归功同行；CV 新增的是只需对实际 admissible 分量删除作比较。

另一个 v2 新推论完全不需 cell 结构：**任意有限图，实际几何 seed 集至多两点，任意非负 observer**。B16.3 中指示量为一时，删除该分量后至多剩一个 seed。单 seed 的均值为 \(\sum g_wG(t,w)^2\)，GKS 足够控制它。因此同样得到 B16.4。不能从实际多 seed 集合任意挑两个代表后仍声称控制旧 \(M\)。

该有限定理没有识别原临界残余图处于此类的正概率，也没有凭条件方差控制支付原始停止记录上 \(E[\mu(\text{record})^2]\) 的额外预算。cell 内部可以有复杂环，但有环 incidence 商图、非 junction observer、只删 private 顶点而保留全部终端均不能直接套用。

## 4. MD：完整平面输出与确定微观配置的信息窗口

保留同 SQ 的实际自然平面精度 \(q_{R,i}=\zeta(i/R)/\lambda_R^\zeta\)，\(\lambda_R^\zeta\asymp\lambda_R/R\)。将当前尺度 QT10 与固定一个旧 SQ 半径所得全距离 \(G(u)\le C/(1+|u|)\) 相乘，平面求和给出无对数的新界。若 \(d=|x_1|\)，
\[
 b_R(x):=\sum_{i\in P}q_{R,i}G(x-i)^2
 \le C
 \begin{cases}
 [R(1+d)]^{-1/2},&d\le R,\\
 R(1+d)^{-2},&d\ge R.
 \end{cases}
 \tag{B16.5}
\]
估计保留距离 \(d\) 处整块二维初始圆盘；没有把它错算成单壳。特别是 \(\sup_xb_R(x)\le CR^{-1/2}\)。这不是新全实尺度平方行定理，也没有证明整个平面双和 \(\sum q_iq_jG_{ij}^2\) 消失。

在任意给定有限硬钉背景、任意真实 Gaussian/erasure hybrid 下，DSS 半跳仍以原 \(G(x-i)\) 控制。正交 reveal 增量给单自旋 posterior 均值方差上界 \(\alpha b_R(x)\)。硬钉后的原 prior 方差至少 \(\nu=\operatorname{sech}^2(6\beta_c)>0\)；二元 KL 上界与逐个硬 prefix 的互信息链式法则给
\[
 I(\sigma_{K_R};Y^C_{R,\alpha}\mid\sigma_S=\eta)
 \le\frac{\alpha}{\nu}\sum_{x\in K_R}b_R(x)
 \le C\alpha |K_R|R^{-1/2},
 \qquad C\in\{G,E\}.
 \tag{B16.6}
\]
固定尺度先有限 outer spin atoms，再完整输出的条件期望／有限字母熵极限。常数对任意指定有限 pin pattern 一致；不假定软观测后所有 prior variances 仍下界为 \(\nu\)。

对预先确定的 \(K_R\)，\(\alpha_R|K_R|=o(\sqrt R)\) 使完整原始输出与该配置的联合律趋于乘积；若每一点都距平面至少 \(\epsilon R\)，充分窗口改善为 \(o(R)\)。不允许观察后挑选已成功揭露的 spin。含 \(\Theta(R^2)\) 或 \(\Theta(R^3)\) 个格点的固定宏观 smear 不在此目标窗口内。

对完整 Gaussian profile 的原点目标，硬记录能量为一、软能量至多 \(\alpha b_R(0)\to0\)，故每个固定强度后的 scale-first 微观残差极限确切为一；随后增大强度仍为一。固定 \(R\) 先让强度无穷则残差为零。这加强旧 PC 的正下界，但不反驳固定宏观 trace sufficiency。

晚到同行 DV 的完整 main/review 由 plane16 和 MD 非作者审稿者分别全读。其 receiving-activity influence、normalized partition-tilted vacancy law、mask 方差与 \(\rho\)-calibrated mean 接口属于同行；MD 只将 B16.5 代入已证接口，得到
\[
 \operatorname{Var}_{\widehat\Pi_{\alpha,R}}\mathscr C_B
 \le\frac{C\alpha\lambda_R/R^3}{1-C'\alpha R^{-1/2}},
 \qquad
 |\mathcal D_{\rho\alpha,R}-\mathcal A_{\alpha,R}|
 \le C\alpha^2R^{-1/2}.
 \tag{B16.7}
\]
第一式要求分母为正；独立 mask 的方差没有此分母。校准均值差在预定强度区间 \(0\le\alpha\le A_R=o(R^{1/4})\) 一致消失。它不证明共同均值为零，不是随机路径上的 supremum 集中，也不替换 DV 更宽全尺度声明。

## 5. LR：整个确定系数线性部分已收敛，非线性部分仍需估计

令 \(Z_R=\Phi_R(f)\) 为固定非负 strict-half-space smear，\(\mathsf K_R=\sqrt qG^{pl}\sqrt q\)、\(v_R=\sqrt q\,\operatorname{Cov}(Z_R,\sigma_P)\)。Gaussian 原坐标与 erasure 坐标 \(\sqrt{\alpha q_i}B_i\sigma_i/\pi_i\) 的 covariance 都为 \(I+\alpha\mathsf K_R\)，目标 covariance 都为 \(\sqrt\alpha\,v_R\)。所有 failure flags 保留，其中心化坐标与整个线性空间及目标正交。因此
\[
 L_R(\alpha)=\alpha\langle v_R,(I+\alpha\mathsf K_R)^{-1}v_R\rangle
 \tag{B16.8}
\]
恰为两个原始记录的**全部坐标、确定系数闭线性 span**最优能量。此处不是旧 EC/EL 的 \(Q_{1,E}\)：后者允许线性系数依赖整个 mask，通常属于更大预测类。“完整”指 LR 声明的全部原始坐标都已取尽，不能跨稿偷换基准。

补足 PC 算子极限之外的 \(L^2\) 向量极限后，在同一个已经选定的 bulk-law 子序列，
\[
 L_R(\alpha)\longrightarrow
 L(\alpha)=\alpha\langle v,(I+\alpha\mathsf B)^{-1}v\rangle,
 \qquad
 0\le P_C(R,\alpha)-L_R(\alpha)
 \le\frac{\alpha^2}{1+\alpha}\|v_R\|^2.
 \tag{B16.9}
\]
前一收敛统一于固定紧强度区间；后一估计给两种完整非线性输出相同的小强度首阶，不证明固定正强度下完整后验收敛。源离平面的固定距离、cell 面积因子和 Gaussian tail 都保留。\(L(\infty)\) 是由极限 trace 线性生成空间预测目标的能量，至多为完整 trace 条件能量 \(P_T\)；联合 Gaussian 候选时才相等。

有限 Gaussian 实验中，\(\xi=\sqrt Q\sigma\)，\(O_s=s\xi+B_s\)，\(r_t=(I+t\operatorname{Cov}\xi)^{-1}\operatorname{Cov}(Z,\xi)\)。最佳 terminal 线性 predictor 为 \(r_t\cdot O_t\)。残差 Doob 鞅在中间时刻必须保留 \((t-s)E[\xi\mid O_s]\) 校正。Itô 等距给出
\[
 P_G(t;Z)-L(t;Z)
 =\int_0^t E_{\rm original}
 \left\|\operatorname{Cov}_{h_s}
     \bigl(Z-(t-s)r_t\cdot\xi,\xi\bigr)-r_t\right\|^2\,ds .
 \tag{B16.10}
\]
每个 field 和 output weight 都是真实原实验，任意有限强度有效。目标修正通常有符号；没有删图、current-law 倾斜或 escort。标准 Bayes innovation 机制与同行 JD 的重合明确归功；JD 的 current-weighted covariance-deletion 矩阵漂移是不同预算，初始非正导数不支付这里的正时间积分。

在实际完整平面，固定 \(R,t\) 先过自由外体积，后耗尽观察窗口；只以两种能量的极限定义整项非负积分之极限，不宣称积分核收敛或交换时间／临界极限。PC28 对本目标恰等价于仍开放的
\[
 \lim_{t\to\infty}\limsup_R[P_G(R,t)-L_R(t)]
 \le P_T-L(\infty).
 \tag{B16.11?}
\]
Gaussian 候选下右端为零；一般候选不能删除 trace 自身的非线性允许量。MD 的小型微观配置估计没有控制这个宏观全平面向量积分。

完整全平面与固定半空间线性目标下，同行 PD 的实际无限微观平面条件乘积律还给
\[
 P_H(R)=E[Z_R\theta Z_R]\longrightarrow H=E[\Phi(f)\Phi(f\circ\theta)],
 \qquad X=H-P_T
 =E\,\operatorname{Cov}(\Phi(f),\Phi(f\circ\theta)\mid\mathcal T)\ge0.
 \tag{B16.12}
\]
PD main/review 由 plane16 和 root 分别全文读取；其证明先统一支付外边界误差才得到条件乘积。新应用使此子类的硬能量 limsup 成为实际极限；没有证明 \(X=0\)，没有逐 trace 配置的条件 covariance 符号声明。B16.11? 即使成立，也只把共同 soft/hard 尾识别为 \(X\)，仍需独立证其为零。

## 6. FC：三色高温角点与两个带权连通计数

对偶 source Harnack 的八项高温多项式，按每条边指数的 parity 分组并取平方变量的多仿射角点。强边允许全部四种 \(\mathbf F_2^2\) 电流值；弱边只允许三个非零值。收缩强边后保留弱 loops、平行边及重合标记，得到
\[
 B_{p,A}=4^{r(A)}\Delta_W,\qquad
 \Delta_W=2(\mathcal A_W-\mathcal C_W),\qquad
 \partial E(W)=y\triangle b\triangle c\triangle d.
 \tag{B16.13}
\]
\(\mathcal A_W\) 对 \(\partial F=\varnothing\) 的 first-color 子图求和，权为 \(2^{r(E\setminus F)}\)，条件为 \(y,b,c,d\) 在补图同分量；\(\mathcal C_W\) 将边界改为 \(x\triangle y\)，条件改为 \(x,b,c,d\)。计数来自第二颜色二元 affine coset 的可行性，四个 formal occurrences 可在物理顶点重合。兼容 degree boundary 不可省略。

若弱图为 forest，\(\mathcal A_W,\mathcal C_W\in\{0,1\}\)，唯一 \(x\)-\(y\) 路径的恢复给 \(\mathcal C_W\le\mathcal A_W\)，故 \(\Delta_W\in\{0,2\}\)。一般有环 \(W\) 的 \(\mathcal A_W\ge\mathcal C_W\) 仍未证明，角点非负也只是全耦合 Harnack 的充分证书。

三个失败步骤保留：不兼容 degree boundary 的负计数不属定理范围；合法 forest 上附加某些异色约束会使受限八项差为负，不能任意保留这些限制归纳；theta 三路径例中 \(\mathcal A_W=\mathcal C_W=7\)，朴素删除 first-color \(x\)-\(y\) 路径却把权重六挤入容量四的同一目标，不是可用注入。它们没有被当作原始 Harnack 或临界模型的反例。

最终程序完成 928 个“原高温式／强边流式／二元 coset 式”精确校准，以及全部 2,129,920 个指定简单弱图：七点 32,768 个、八点 2,097,152 个，五个标记均不同、\(A=\varnothing\) 的 square-free 子族，没有负值。**这不是 \(K_7/K_8\) 全耦合全角点检验，也不是一般符号证明。** 即使一般 Harnack 成立，已有跨尺度归一化仍支付 \(G_{xy}^2\) 损失，临界正振幅不会自动随之成立。

## 7. 实际验证、来源深度与失败保存

CP 检查器解析求和全部整数 current magnitudes，只枚举精确有理 parity 与 \(t^2\) padding。五个 fixture 包含 5,160 个 physical-parity states、5,112 个停止 cylinders、14,739 个 padding atoms；lollipop 的 16 个 cylinders 有非平凡未查询 vacuum parity 空间。独立 reviewer 仅完整复跑一次，输出与作者 6,572-byte 结果逐字相同。各 fixture 的 \(\mathcal C\) 与 \(L\) 矩碰巧相同，不能宣传成广泛测试了非平凡 adaptive cost 波动；一般矩由完整 FH 解析重构承担。

FC 早期 C++ 除数为 unsigned，可能把负结果错误解释；该搜索无效输出保留。修正成 signed 后重跑所有 screen，最终程序还先运行已知负／零／正预检。root 全读 Python、C++、结果和修复 diff 后只完整复跑一次，输出与最终 5,969-byte 结果逐字相同，整数上界低于 \(2^{63}\)。早期输出、修复、完整 histogram 及压缩结果过程均保存，不将失效搜索算作符号证据。

CV、MD、LR 的新不等式与限序由解析复核承担，没有数值“验证临界极限”；旧枚举不重复运行。CP 两次完整文本映射、CV 的 CV13 插入及 v3 单句澄清、MD 接入 DV 前后完整快照均可正逆恢复。作者侧接受审稿只作身份绑定，不再算独立票。

[plane intake](../input/batch-16-plane-source-intake.md)、[plane source ledger](../input/batch-16-plane-source-ledger.json)、[CP 最终源账](../input/native16-cp-final-source-ledger-batch16.json)和[CV 审稿源账](../input/native16-cv-review-source-ledger-batch16.json)记录每个读者实际范围。CP/PB/unit 2、CV/CF/BT/ST、MD/DV、LR/PC/PD/JD 的读取和依赖分开。Root 对 OC/AV 只读完整 main 而未全读 companion review，作筛查不新增独立采用；LC main 全读，joint review 未读。native16 晚到 NR main 全读、review 仅 1–100，作为后续线索，非 CP/CV 前提。Klausen 2022 primary PDF 的 root 读取仅到 rendered lines 0–206，保留历史问题表筛查，不宣称当前文献状态或完整审计。

发表准备时新增的[完整平面 Hilbert 接续](../input/batch-16-late-plane-intake.md)由 plane16 全文读 IHR main 650 LF、完整 review 331 LF、采用层 source audit 101 LF后形成；root全文读该接续与源账，核对其尾比较和范围，不冒称新读 IHR 两篇全文。IHR 在固定非负半空间目标、固定可和正 profile 下，支付原平方平面权重的分量尾，得到真实条件 component 展开无缺陷、增广 Hilbert 向量强收敛以及分别的目标／似然 erasure gain 积分。固定源律的较早 FE/ID 归属、RS/HP/D/PD 输入和新重构／新独审角色保留。其 \(\kappa_P=0\) 不是 B16.12 的 \(X=0\)，似然残差也不是 B16.8 的线性能量；全文 Hilbert residual 尾消失仅是目标 hard-minus-soft 尾零的充分条件。IHR42? 和 PC28 分别涉及硬—软与软—迹，所需 \(R\)-一致尾仍未支付。该接续不改五份已冻结主稿，不将固定尺度完备性冒充原题宏观恢复。

[总来源索引](../input/batch-16-sources.json)保存精确源缓存、旧基线、完整起始树、可逆恢复的后续树差分、所有实际角色及版本；[manifest](../check/batch-16-manifest.json)绑定数学文件。只读路径元数据、状态标签、抓取但未阅读的正文不算采用。发表阶段的后续并发变化由真实回执记录并完整保留，不追写本稿制造提前阅读。

## 8. 下一步投入与尚缺目标

原生方向优先寻找新 \(\mathcal C^{cp}\) 的原始正均值机制。双向比较移除了“新成本可能比实际缺陷另小很多”的问题，但成本一的粗窗口仍只占 \(O(\delta_R)\) 原始质量。需要在这一原始归一化下取得不随尺度消失的下界，不能重复条件窗口／去条件乘 \(\delta_R\) 的循环。CV 在满足实际结构时控制条件方差；使用前必须检查真实 seed、observer 与余图，再单独支付记录条件均值。

平面方向优先研究 B16.10 的正时间 response 和高模贡献，保留原输出权及有符号修正目标；或者对 PD 删除屏争取真实均值尾。完整线性部分和硬能量的振荡问题在声明的子类已处理，下一步应面对非线性尾或平均条件 covariance。微观配置独立、有限测试收敛、空位方差集中各自不能代替这一估计。

偶通道方向保留一般 \(\mathcal A_W\ge\mathcal C_W\) 的组合探索，避开已失败的异色归纳和未经容量核对的删路径注入。即使解决计数符号，还要设计不会沿尺度积累 \(G^2\) 损失的原三维传递机制。森林与有限符号屏不承担三维临界几何。

已建立的实际方差规范子序列、全部固定 Schwartz 混合矩与相应 scalar OS 结构按原范围保留。尺度无关原始正四点缺陷尚未取得；固定纯幂、全部实 mesh 唯一非高斯场及完整 Möbius 协变仍须在同一对象上建立。本批留下可接续证明、精确预算和可复核失败，没有将它们提升为原题结论。
