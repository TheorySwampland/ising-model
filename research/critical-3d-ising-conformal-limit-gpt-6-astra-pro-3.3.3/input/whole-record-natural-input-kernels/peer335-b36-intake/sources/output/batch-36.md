# 第36批：非孤立根的条件漂移、二次得分预算与原模型传递

2026-10-09 UTC。Research unit：Ising 3.3.5。

本批接续第35批已发布的根方差比较；重点是一般有限铁磁图上的指定非孤立根事件，以及这些量在原三维临界自由态完整高斯实验中的传递。

本报告已通过完整采纳审查；MS 与 RM 各有一份完整非作者数学 PASS，最终来源、冻结复制和导航另行核验。

## 1. 原问题与本批推进位置

原始要求仍为 input/problem.md：对三维最近邻、零外场、临界自由 Ising 态，找到固定的 \(\Delta\in(1/2,1)\) 和常数归一化，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数网格 \(a\downarrow0\) 在温和分布空间中收敛，保留所有实 Schwartz 测试函数的混合矩；极限非高斯，并满足原题的正则性、欧氏对称、反射正性、聚类、离对角光滑性、归一化二点函数及完整 Möbius 协变要求。原问题仍然 **OPEN**。

本批有两个层次。MS 把一个指定随机流事件的加权均值写成非负超鞅，并支付其原始平方均值得分。RM 用同一个方差差额控制该超鞅的漂移，得到条件下界；再用正项和的曲率给出二次小时间得分界，最后把这些结论传递到原模型。所得量仍是一阶场导数的时间积分，尚未达到 RP5 的移动 Hessian/Gram 预算。

| 层次 | 本批拟采纳内容 | 精确适用范围 | 保留的缺口 |
|---|---|---|---|
| MS | 非孤立根量的非负耗散系数、条件超鞅与平方均值得分预算 | 有限一般铁磁图、非负全源、真实共同观测 | 不支付任意事件或四阶 Hessian |
| RM 有限图 | 删根与完整边缘的 \(\chi^2\) 支付、\(2\alpha\) 漂移系数、条件传播 | \(q_iF_i\le\alpha w_i\)，有效源支撑单独处理 | 系数锐性仅为有限图漂移锐性 |
| RM 得分 | 同一原始均值的 \(T^2\) 时间积分上界 | 正项和、根方差上界与适配协方差算子 | 不是相对于 \(\mathcal T_0=6VJ\) 的界 |
| RM 原模型 | 固定每个实尺度 \(R\) 后，传递条件恒等式、随机根方差积分因子及得分积分 | 原 Gaussian 权重、原 \(\lambda,q,V,\mathcal Q\)、完整可数观测 | 不主张可数 SDE 或随 \(R\) 一致的流记录 TV 收敛速率 |

## 2. 保留的原始对象

先在有限图 \(\Lambda\) 上，取零外场铁磁初态与非负完整源
\[
 X=\sum_x w_x\sigma_x,\qquad
 V=E_0X^2,\qquad F_i=E_0(X\sigma_i),\qquad
 q_iF_i\le\alpha w_i,\qquad 0\le\alpha<\infty.
\]
记 \(G_{ij}=E_0(\sigma_i\sigma_j)\)。观测率 \(q_i\ge0\)，未观测坐标的率为零。源不随观测集截断。若 \(F_i=0\)，对应正耦合连通分支与源分离，其观测可继续保留在滤过中，但源相关系数为零；不对 \(w_i=0\) 或 \(F_i=0\) 作除法。

对 \(F_k>0\) 的物理根 \(k\)，保留原零场源加真空流的完整根分量律 \(\mathcal Q_k=\mathcal Q_{X,k}\)。源端点 \(x\) 的权重为 \(w_xG_{xk}/F_k\)，重合的物理标记保留。令
\[
 r_C(h)=Z_{\Lambda\setminus C}(h)/Z_\Lambda(h),\qquad
 R_C(h)=r_C(h)/r_C(0),\qquad
 \phi_k(C)=\mathbf1_{\{C\ne\{k\}\}},\qquad
 p_k=E_{\mathcal Q_k}\phi_k .
\]
每个有限域的配分函数都使用归一化计数 \(2^{-|U|}\)；删点同时删去相邻相互作用。补图均值在删除点上延拓为零，物理均值差为
\[
 \delta_i^C=m_i^{\Lambda\setminus C}-m_i.
\]
这里固定的是非孤立根事件 \(\phi_k\)，没有推出任意递增流事件的同类结论。

真实实验只抽取一次原自旋，再观察
\[
 dO_i=\sqrt{q_i}\sigma_i\,du+dB_i,\qquad h_i=\sqrt{q_i}O_i.
\]
所有组件比率共享同一完整输出。下文外层期望都是这个真实实验；\(\mathcal Q_k\) 的均值始终位于平方之内。

## 3. MS：非孤立根的真实漂移与得分支付

记 \(m_i=E_h\sigma_i\)、\(C_{ij}=\operatorname{Cov}_h(\sigma_i,\sigma_j)\)、\(c_k=\operatorname{Cov}_h(X,\sigma_k)\)、\(v_k=1-m_k^2\)，并令
\[
 S_k=w_kr_{\{k\}}^2,\qquad
 A_k=c_k-S_k
     =F_kE_{\mathcal Q_k}(R_C^2\phi_k),\qquad
 a_k=A_k(0)=F_kp_k.
\]
单点分量的系数 \(w_k\) 及上述表示来自既有 NL/NW；指定事件的上界
\[
 0\le A_k(h)\le a_kv_k(h)\le a_k
\]
来自第35批 RV28。MS 在这些原对象上推导新的漂移分解，本节的 MS 恒等式与得分上界无需 RM 的适配假设。

令 \(W_i\) 是真实完整观测的创新 Brownian 运动。有限图上，
\[
 dA_k=\sum_i\beta_{ki}\,dW_i-K_k\,du,
\]
其中
\[
 \begin{aligned}
 \beta_{ki}
 &=\sqrt{q_i}\{\kappa_{3,h}(X,\sigma_k,\sigma_i)
                    -2S_k\delta_i^{\{k\}}\}\\
 &=2F_k\sqrt{q_i}\,
       E_{\mathcal Q_k}(R_C^2\phi_k\delta_i^C),\\
 K_k
 &=q_kv_k A_k+
   \sum_{i\ne k}q_i\{c_iC_{ki}+S_k(\delta_i^{\{k\}})^2\}\ge0.
 \end{aligned}
\]
非负性用的是铁磁 Ising 在任意实场下的 FKG，以及非负源；没有把零场高阶累积量符号移到混合场。有限图上的系数有界，因此此处的局部鞅是真鞅。

于是对 \(0\le s\le T<\infty\)，
\[
 E\left[A_k(T)+\int_s^T K_k(u)\,du\mid\mathcal F_s\right]=A_k(s).
\]
再对 \((a_k-A_k)^2\) 使用 Itô 恒等式并保留非负项，
\[
 E\int_0^T\|\beta_k\|_2^2\,du
 \le a_k(a_k-EA_k(T))\le a_k^2.
\]
除以 \(4F_k^2\)，得到原始组件均值得分的上界 \(p_k^2/4\)。这一步没有使用 \(E_{\mathcal Q}[\delta^2]\) 替代 \((E_{\mathcal Q}\delta)^2\)。

若 \(p_k=0\)，\(A_k,\beta_k,K_k\) 全为零，但 \(c_k=S_k\) 可以非零；若 \(F_k=0\)，只保留未归一化的零恒等式，不定义归一化流律。时间积分可随后令 \(T\uparrow\infty\)，这一单调极限本身不是无限体积传递。

## 4. RM：同一个方差差额支付两项漂移

在有效观察块 \(I_*=\{i:q_i>0,F_i>0\}\) 上，令
\[
 \mathsf C_0=(\sqrt{q_iq_j}G_{ij}),\qquad \rho=\|\mathsf C_0\|_{\rm op}.
\]
对正向量 \(\sqrt{q_i}F_i\) 使用原适配不等式和 Schur 判据，得 \(\rho\le\alpha\)。DSS 的混合实场协方差比较与协方差本身的半正定性给出所有真实场下的算子界 \(\|\mathsf C_h\|_{\rm op}\le\rho\)。这里不主张补图与完整图的协方差差为半正定。

固定场，令 \(\nu\) 为删根 \(k\) 的补图自旋律，\(\pi\) 为完整后验在其余自旋上的边缘律，
\[
 H_k=h_k+\sum_{j\sim k}J_{kj}\sigma_j,\qquad
 r=r_{\{k\}},\qquad
 d\pi/d\nu=r\cosh H_k.
\]
这两个辅助自旋律只用于局部估计。由根的条件方差和总方差公式，
\[
 r^2\{1+\chi^2(\nu\Vert\pi)\}
 =E_h[\operatorname{Var}_h(\sigma_k\mid\sigma_{\ne k})]\le v_k.
\]
对有符号测试向量在 \(\pi\) 下作 Cauchy--Schwarz，得到
\[
 r^2\sum_{i\ne k}q_i(\delta_i^{\{k\}})^2
 \le\rho(v_k-r^2).
\]
其 \(\chi^2\) 方向、参考边缘律及归一化都是公式的一部分。

关键是同一个
\[
 D_k=w_k(v_k-r^2),\qquad
 A_k=D_k+\sum_{x\ne k}w_xC_{kx},\qquad 0\le D_k\le A_k.
\]
利用 \(c_i\le F_i\) 与适配条件，
\[
 K_{\rm cov}\le\alpha(A_k-D_k),\qquad
 K_{\rm sing}\le\rho D_k\le\alpha D_k.
\]
相加而不丢掉共同差额，得到
\[
 0\le K_k-q_kv_kA_k\le\alpha A_k,\qquad
 K_k\le(\alpha+q_k)A_k\le2\alpha A_k.
\]
最后一步对 \(F_k>0\) 使用 \(q_k\le\alpha\)，包括 \(w_k=0\) 时强制 \(q_k=0\) 的分支。

令 \(b_k=\alpha+q_k\)。真实条件传播满足
\[
 e^{-b_k(T-s)}A_k(s)
 \le E[A_k(T)\mid\mathcal F_s]\le A_k(s),
\]
且保留随机根方差可得更精确的
\[
 e^{-\alpha(T-s)}A_k(s)
 \le E\left[e^{q_k\int_s^T v_k(u)\,du}A_k(T)
                \mid\mathcal F_s\right]\le A_k(s).
\]
这不是从零场出发的标量无条件比较的替代写法。

因而 MS 的得分预算改进为
\[
 \mathcal E_k(T):=
 E_{\rm actual}\int_0^T\sum_iq_i
       \left(E_{\mathcal Q_k}[R_C^2\phi_k\delta_i^C]\right)^2du
 \le\frac{p_k^2}{4}(1-e^{-b_kT}).
\]
此处时间因子只出现一次。两自旋、相等源、\(\theta=\tanh J\downarrow0\)、\(q=\alpha/(1+\theta)\) 时，
\(K_k(0)/A_k(0)=2\alpha/(1+\theta)\to2\alpha\)，证明通用漂移系数的锐性；它不是原三维四阶预算的反例。

## 5. 正项和的曲率给出 \(T^2\) 得分界

在缩放场坐标 \(h_i=\sqrt{q_i}z_i\) 上，每个正组件项满足
\[
 \nabla_z^2\log R_C^2
 =2(\mathsf C_{\Lambda\setminus C,h}-\mathsf C_{\Lambda,h})
 \succeq-2\rho I.
\]
正项和的对数 Hessian 另有一个非负的梯度协方差项，因此 \(a_k>0\) 时
\(\nabla_z^2\log A_k\succeq-2\rho I\)。

沿梯度方向积分此下界，再用全场上界 \(A_k\le a_k\)，可得
\[
 \|\beta_k\|_2^2=\|\nabla_z A_k\|_2^2
 \le4\rho A_k^2\log(a_k/A_k)
 \le4\rho a_k(a_k-A_k).
\]
结合条件传播在 \(s=0\) 的结论，令
\[
 \psi_b(T)=T-\frac{1-e^{-bT}}b\quad(b>0),\qquad \psi_0(T)=0,
\]
便得到
\[
 \mathcal E_k(T)\le p_k^2
 \min\left\{\frac{1-e^{-b_kT}}4,\rho\psi_{b_k}(T)\right\}
 \le p_k^2\min\left\{\frac{1-e^{-b_kT}}4,\alpha^2T^2\right\}.
\]
两个独立上界取最小值，不能相乘。\(\rho=0\)、\(a_k=0\)、\(b_k=0\) 均按原零分支处理；没有未说明的零除法。

## 6. 原临界自由态、原 Gaussian 源和完整观测

每次先固定一个实数 \(R\ge1\)，在原临界自由态 \(\mu=\mu_{\beta_c}^{f}\) 中保留
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W_R=\sum_iw_i,\quad X=\sum_iw_i\sigma_i,\quad
 \lambda=\sum_iw_iG(i),\quad q_i=w_i/\lambda,\quad V=\mu(X^2).
\]
DE20/FD22 已证明 \(F_i\le\lambda\)，并已固定这一原始校准。有限自由盒使用同一个 \(q\) 和源的确定性尾近似，不换成盒依赖的 \(\lambda_H\)。

原 \(\mathcal Q_{X,k}\) 及其完整有限标记记录 TV 耗尽是既有 DE Section 6 对 FE/ID 的采纳。本批没有重新发明该流律。也可在原有序端点对加真空实验中，仅条件化第二端点 \(y=k\)；其概率为 \(w_kF_k/V>0\)，余下端点权重恰是 \(w_xG_{xk}/F_k\)。不能同时固定两个端点。

对其几乎必然有限的组件 \(C\)，使用 ID 的真实有限孔洞自由态，定义
\[
 M(h)=\mu(e^{\sum_i h_i\sigma_i}),\qquad
 M_C(h)=\mu_{-C}^{f}(e^{\sum_{i\notin C}h_i\sigma_i}),\qquad
 R_C(h)=M_C(h)/M(h),\quad h\in\ell^1.
\]
它们是归一化自旋期望，满足 \(e^{-2\|h\|_1}\le R_C(h)\le e^{2\|h\|_1}\)。没有无限配分函数之比，也没有把被流组件条件化的原自旋错认成新补图自旋。

固定 \(R,T\)，由于 \(\sum_i\sqrt{q_i}<\infty\)，完整独立 Wiener 参考记录满足 \(h\in C([0,T],\ell^1)\)，且 \(\sup_{u\le T}\|h(u)\|_1\) 有任意固定指数矩。真实完整观测的参考密度恰是
\[
 L_T=e^{-T\sum_iq_i/2}M(h(T)).
\]
这一密度由有限坐标 Gaussian 平移恒等式和原自旋平均得到，保留同一个真实实验；有限盒密度与之在共同指数包络下收敛。

对固定根，\(|\beta_{ki}|\le12W_R\sqrt{q_i}\)、\(0\le K_k\le5W_R\sum_iq_i\) 给出可数尾控制。先逐坐标传递原 \(\mathcal Q_k\) 的均值，再用强 \(\ell^2\) 时间积分收敛传递平方。对任意有限坐标、有限时刻的有界 \(\mathcal F_s\) 测试函数，将有限条件恒等式写在共同参考测度下，再作单调类扩张，得到完整滤过的条件结论。随机积分因子至多为 \(e^{q_k(T-s)}\)，同样可传递。

这个论证传递的是条件恒等式、条件不等式和平方得分积分，没有把有限前缀创新当作完整创新，也不以随机积分的未经证明收敛来宣布一个可数 SDE。所用尾包络随 \(R\) 可以变化；逐个固定 \(R\) 传递一致的最终常数，不等于取得随 \(R\) 一致的外体积阈值或流 TV 速率。

## 7. 原模型中得到的明确估计

现在可取 \(\alpha=1\)。对每个原实尺度 \(R\ge1\)、每个根 \(k\) 及有限 \(0\le s\le T\)，
\[
 e^{-(1+q_k)(T-s)}A_k(s)
 \le E_{\rm actual}[A_k(T)\mid\mathcal F_s]\le A_k(s),
\]
并且
\[
 \mathcal E_k(T)\le p_k^2
 \min\left\{\frac{1-e^{-(1+q_k)T}}4,T^2\right\}.
\]
原完整归一化满足
\[
 \sum_kq_kF_k^2p_k^2\le\sum_kw_kF_k=V,
\]
故
\[
 \frac1V E_{\rm actual}\int_0^T\sum_{k,i}q_kq_i
 \{\kappa_{3,h}(X,\sigma_k,\sigma_i)-2S_k\delta_i^{\{k\}}\}^2du
 \le\min\{1-e^{-2T},4T^2\}.
\]
这是经过单点分量补偿的三阶得分在原 \(V\) 尺度上的绝对预算。补偿项是公式的一部分，不能移除后仍宣称同一结果。对非负可数和使用 Tonelli；对 \(T\uparrow\infty\) 使用已经完成每个有限时间传递之后的单调收敛。

## 8. 与原四阶及共形目标之间的缺口

[RP5](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md) 仍要求原始同输出联合似然之下的移动 Hessian/Gram 平方预算；[CV28](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/cubic-variance-cancellation.md) 仍要求固定正强度时以原 \(J=\mathcal T_0/(6V)\) 为尺度的相对上界。新 \(\mathcal E_k\) 是一阶场导数的时间积分，不是这两个对象。

特别地，不能把 \(O(T^2)\) 得分界直接代入 CV25 的加性余项并宣称余项降阶；CV 的原流实验、三次抵消及所控制的误差对象必须另行识别。MS/RM 也没有推出任意组件事件、任意有效源或全部高阶累积量的符号与相对控制。

本批留待后续的具体接口是：在相同原源和相同外层真实输出下，支付得分再次求场导数产生的 Hessian 项，或证明足以控制原预测残差的相对近似定理。初始点的斜率、单个组件的界及辅助有限图例子，均不能代替正时间、原均值平方、原初始能量分母的预算。

即使该固定强度预算将来成立，仍须完成正的宏观非高斯幅度、固定指数与全网格场收敛、全部混合矩及共形协变的原题要求。第35批的 bubble-square 下界和较大消失强度窗口保持原结论；本批没有提高其量词。

## 9. 来源、审查角色与目录边界

本批拟正式文件为 [MS 主文](../work/nonisolated-root-score-payment.md)、[MS 审稿](../work/review-nonisolated-root-score-payment.md)、[RM 主文](../work/root-mass-relative-propagation.md) 和 [RM 审稿](../work/review-root-mass-relative-propagation.md)。完整冻结来源、阶段记录与实际发布记录将按顺序绑定到 [batch36-source.json](../input/batch36-source.json) 和 [batch36-source-binding-audit.json](../input/batch36-source-binding-audit.json)。

MS 与 RM 各有一张由 gram_pair_review40 完成的完整非作者数学审查票，root 已亲读各最终审稿与来源并核定身份。root 与 complex_strip_author 是实质作者，same_component_moment_check41 是作者侧检查与贡献者；三者均不增加独立数学审查票。后续报告采纳审查与原数学审查分别记录，重复阅读不制造新的人或新票数。

既有 RV/NL/NW、原模型校准 DE/FD、FE/ID 的原流存在与耗尽，都按原证明和实际假设使用。DSS 的有限图任意实场协方差比较、ADC 的有限源双流临界性质与 ADS 的最近邻临界态范围有指定原文阅读记录；不转移四维高斯极限定理，不声称重新证明整篇外部论文。root 的 FE/ID 四份主文与审稿为全文阅读，DE/FD/PM 与官方文献的阅读范围则在个人来源记录中逐项限制；他人的阅读不转借为 root 的阅读。

自然第35批已发布于 56ed875ab096b6dee08cf69cd0dc6506c6b605e7，完整 575 条目、13 个原始发布文件已精确读回。第36批初始只读核对在 2026-10-09 11:27:14 UTC 看到 main 为 61419cb74066e07578bc85bf318059d0393ee1d6；本 unit 完整树仍为 a77fbe48f87051cf0b3fbe2620f520a604dc026c，与实际第35批一致。其他 12 个 unit 地位平等，目录哈希只用于并发核对，不冒充本批重新阅读全文证明。

本批只允许本 unit 中四份新数学主文/审稿、本报告、总审稿、来源与审计八个新文件，以及五个既有导航文件的明确追加或状态段落。其他 unit、指南、人工 STATUS 和冻结原件保持原字节。发布前另行读取最新父提交，完整比较本 unit 基线、验证候选全树及其他子树，再作非强制 expected-parent 更新；失败或不确定时先读实际 ref。

旧会话 6ac5f2af-2108-83ea-b33f-58982f276baf 的后台终止与未发布内容恢复仍为 UNKNOWN。树相等和带父提交比较的写入只保障本次修改范围，不证明旧后台已经停止。本批没有假定旧会话工作已经恢复。

所有数学推导均为纸笔。工具只用于只读来源检索、文本与 JSON、字节/LF/CR/散列/路径/Git 树元数据及获授权发布；没有执行数学枚举、模拟、符号或数值检查程序，也没有重跑历史数学测试。

原问题仍 OPEN。本报告及两组采纳边界已由非作者 gram_pair_review40 完整审查并给出 PASS；第一阶段审稿为18129 bytes／151 LF，SHA256 e4b1bc3b32a198fb145ea63330ab4e447fe5358c9ff687a9f55f740728327f04。最终来源、复制和导航另行核验；报告各阶段不增加 MS、RM 或祖先的数学票，实际发布以其后独立读回记录为准。
