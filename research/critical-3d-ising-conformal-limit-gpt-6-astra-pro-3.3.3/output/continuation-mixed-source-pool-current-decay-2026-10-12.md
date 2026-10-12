# MPC 接续：同池混合源试验与原电流证书衰减

Ising 3.3.3；2026-10-12 UTC。当前完整候选 MPC-v1 已获一次完整非作者审查的 **PASS within stated scope**，必改、未解决阻塞和证明修补均为0。作者已实际阅读全文接受；root 现按确切对象采用并准备本自然批次。原题仍为 **OPEN**。本报告没有预记远端提交或读回成功。

## 1. 本批次解决的具体问题

此前的物理矩结果控制了全空间磁化统计，终端观测却只能使用同一个原试验实际给出的坐标池。MPC 为这个原池写出合法的混合源试验，并明确它所需要的电流几何量。随后证明：这个原电流分量下界证书在固定有界选择密度下实际趋零。因此不能继续把该证书当作一个尚未计算的、可能保持固定正值的付款。

新主稿为 [mixed-source-pool-prediction-and-current-certificate-decay.md](../work/mixed-source-pool-prediction-and-current-certificate-decay.md)，完整审查为 [review-mixed-source-pool-prediction-and-current-certificate-decay.md](../work/review-mixed-source-pool-prediction-and-current-certificate-decay.md)。全篇36个公式和全部未编号论证均在审查范围内。作者的原始 pending 标记保留为冻结时历史；当前采用由本报告、完整审查及独立接受记录共同注明。

## 2. 保留原试验的混合源下界

对每个实数 R>=1，保留原权重 w_z=exp(-|z|²/(2R²))、W=sum w、V=mu(M_w²)、lambda=sum w_z G(0,z)，以及两个独立原有序 prior pi(a,b)=w_a w_b G(a,b)/V。N 是包含所有已暴露正整数计数的完整总 current，K 遍历其完整正支撑分量。物理自旋仍由原图上的 K_G(N) 产生。

设 v 是在物理着色前确定、对实际观测记录可测且满足0<=v<=w 1_E的池源，记 W_K=sum_K w，v(K)=sum_K v。MPC 在固定 N 后证明

\[
E_N[M_w^1M_w^2M_v^1M_v^2]
\ge\Big(\sum_K W_Kv(K)\Big)^2.
\]

证明直接处理原分量公平 q 着色的递增带符号连接函数与第一份自旋符号的精确四阶展开，保留重合标记和不同增强分量项；没有通过极化猜测四次多项式，也没有假定有源 current 的边关联性。[主稿 MPC4–12；完整审查对应各项。](../work/mixed-source-pool-prediction-and-current-certificate-decay.md)

对实际非负 pre-color 完成密度0<=j<=B，令 m=E_Pj，定义未归一化证书

\[
g_R=V^{-2}E_P\left[j\Big(\sum_K W_Kv(K)\Big)^2\right].
\]

原站点 Gaussian 强度仍是 s_z=alpha w_z/lambda。对两份观测，以实际池内坐标构成 S_i=sum_z v_z Y_z^i/sqrt(w_z W)，其信号为 M_v^i/sqrt(A)，A=lambda W/alpha，噪声方差 rho=sum_z v_z²/(w_z W)<=1。没有把全空间磁化作为终端池的可观察量加入。

写 k=V/A，则 c_G alpha<=k<=alpha。下界来自 SSG31，上界来自 GM5 的原 Gaussian 卷积中心极大值及 MPC28 前明示的 F_x<=lambda，二者来源已单独澄清。MPC 的合法试验给出

\[
\mathcal E_{\rm nat,pool}
\ge {k^2 g_R^2\over m+6Bk+3\sqrt3 Bk^2}.
\]

同一原观测还给出有界正 sine 试验和明确余项。所有有限测度归一化、两份独立观测噪声和选后密度都保留在原合同内。若想据此得到统一正响应，仍须实际支付 g_R 的正下界。[主稿 MPC13–23。](../work/mixed-source-pool-prediction-and-current-certificate-decay.md)

## 3. 该下界证书在原临界模型中衰减

令 C_N=sum_K W_K²、X_N=C_N/V，d_R=E_PX_N。MPC 对有限图先作含全部重合端点的 factorial-current switching，再经 CFK 的完整带根分量及整数记录合同，通过固定正概率源扇区返回实际临界无限体积。这里只用圆柱事件收敛是不够的。最后恢复完整原 Gaussian prior，并将独立目标 prior 求和为1。

精确结果保留了两个不同的代价：

\[
d_R\le {\sum_{x,y}w_xw_yG(x,y)^2\over V}
       +{2\lambda_R^2\over V}.
\]

MPC 分别控制两项，定量使用实际弱磁化率增长、MMS/红外界与原离散 Gaussian，得到所有充分大实数 R 上

\[
d_R\le CR^{-1/3},\qquad
E_P X_N^4\le105\sqrt3,\qquad
E_PX_N^2\le(105\sqrt3)^{1/3}d_R^{2/3}.
\]

其中第四矩是由旧 CMS 条件下界、条件 Jensen 和真实 h_w 物理密度共同推出；原标记 current 与参考的两份独立自旋律没有混同。最后的插值和0<=v<=w给出

\[
0\le g_R\le B E_PX_N^2\le CB R^{-2/9}\longrightarrow0.
\]

若 B 随尺度变化，MPC 本身证明的充分范围是 B_R=o(R^(2/9))。它不预用后续 MCE 的更强矩估计。定性证明先固定有限位移窗口，再令任意实数 R 趋于无穷，最后扩大窗口；没有仅沿挑选尺度成立的替代结论。[主稿 MPC24–36；完整审查含固定源临界传递与两个代价的分别核对。](../work/mixed-source-pool-prediction-and-current-certificate-decay.md)

## 4. 得到的研究边界

上面的衰减是对一个**物理矩的下界证书**的上界。它没有证明实际物理四阶混合量、selected U²、增强分量贡献或最优 Gaussian 预测趋零。已有 QAC 在其明确固定 B、正质量、Binder-collapse 假设下给出的正 selected U²，与 MPC 完全相容。

本批次将后续问题具体化为：原物理增强所留下的贡献能否由实际同池坐标捕获，能否在原强度和完成密度代价下形成可用于既定原生比较的量。MCE 的高矩/选择密度改进、FCC 的有限分量分解以及其后的池几何应用，都是独立后续候选，当前不由 MPC 的审查票采用。

原始目标仍要求实际临界自由最近邻 Z³ Ising 存在固定 c>0 与 Delta 属于(1/2,1)，使 c a^(3-Delta)sum_x sigma_x f(ax) 对所有正实网格 a 趋于0收敛到唯一的完整 S' 场，具有全部 Schwartz 混合矩、OS/聚类、非高斯性、归一化光滑离对角核以及完整 Möbius/特殊共形协变。本批次没有给出这些结论，也不以改换模型、条件定理、子列或候选连续场取代它们。[原始 problem。](../input/problem.md)

## 5. 对象、角色与发布范围

MPC 新证明作者为 /root/selected_spin_route；完整非作者审查者为 /root/main_frontier_audit。Root 是协调、来源/全篇接收和发布者，零额外独立票。当前 review 全298 LF，36公式/10请求组均覆盖；作者真实接受和独立来源定位说明均全文保存。[完整包。](../input/mixed-source-pool-current-decay/README.md)

原作者 freeze 的52条绝对路径不适合直接改写为相对路径，因此本批次保存**完整原 freeze、全部52件原字节和逐件路径映射**，外加仅证明传输身份的新容器 freeze。两份后续作者说明同样保留原对象和映射。完整 review67件与两份独立旧源准备39+18件按原相对架构保留；复制和字节匹配不增加阅读身份或审查票。

发布仅添加/更新 Ising3.3.3 自己的路径和三个精确可撤销的导航插入；其他13个 unit 与所有未声明旧文件均须逐树保留。远端父提交、真实根树、非强制 expected-parent 更新和每个固定提交文件全文读回将在实际执行后另记，旧后台是否完全停止仍为 UNKNOWN。
