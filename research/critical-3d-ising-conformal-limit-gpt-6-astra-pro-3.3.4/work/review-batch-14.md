# 第十四批：完整 erasure 刻画、原始两流停止与同一 SQ 平面迹

2026-10-08 UTC。协调者 root，独立路线 native14、erasure14、fusion14。本批继续原来的完整题面；**联合命题尚未解决，也未得到针对该确切模型与全部量词的严格否定。** 已有实际方差规范子序列场的 scalar OS、连续欧氏不变性、全部固定矩与分离点解析性按原有范围保留。

本批恢复的上一发布数学点为 382b3989a70285297ff94b973c20ebdf05b0f181，回执点为 eaa097c55dd58a7e816dc00b03f20746e1cd0bad。本 unit 的 243 个研究文件在起始 main 6e7c48b5a02105e248f7ca77c085e90682216006 上逐项保持原 blob；本地字节和 SHA-256 也一致。其他 unit 全程只读且地位平等。根 AGENTS.md 与本 unit 的完整题面、ENTRY 已读；未读取 AGENTS2.md 内容。全部 Python 使用 uv run。

作者稿的审前状态不回写。当前接纳以本表、相邻独审、精确来源索引和批次快照为准；来源全文读取、局部重构、已有上游输入和单纯字节核准不混为一谈。

## 1. 采用表与审核角色

| 本批结果 | 作者与完整推导 | 非作者核查及精确范围 |
| --- | --- | --- |
| 任意小强度的完整 erasure 上界；与 US 拼接得全部固定小区间的一致正向蕴含 | erasure14，[EC](erasure-complete-small-strength-batch14.md) | root [完整 EC 复核](review-erasure-complete-small-strength-batch14.md)；native14 [likelihood/factorial/flags 重点独审](review-erasure-factorial-batch14.md) |
| 归功 CG/CM 的完整线性以上三次下界，在同一 SQ 得 \(A_E\ge c\delta^2\)；与 EC 合成双向刻画 | erasure14，[EL](erasure-binder-lower-reconstruction-batch14.md) | native14 [完整 lower 复核](review-erasure-reverse-batch14.md)覆盖 EL1–EL20 与完整记录；fusion14 [独立组合复核](review-erasure-binder-combination-batch14.md)覆盖 EL21–EL22 |
| 同时停止两条奇偶探索，保留共同删边图上的两份真空流；原始端点律的精确命中核及多端口证书 | native14，[NS](native-two-parity-stopping-batch14.md) | root [完整 NS 复核](review-native-two-parity-stopping-batch14.md)，含真实无限流与全高斯源传递 |
| 在同一 SQ 体场子序列上构造可测、非零平面迹；\(\lambda_R^{pl}\asymp\lambda_R/R\)；任意有限质量 profile 的完整能量上界 | root，[QT](sq-plane-trace-and-profile-height.md) | fusion14 [完整 QT 复核](review-sq-plane-trace-and-profile-height.md)覆盖 QT1–QT37 |
| 完整二点 source Harnack 的正场化约、条件性点态判据和真实失败捷径 | fusion14，[EH](even-source-harnack-audit-batch14.md) | root [完整有限引理和失败范围复核](review-even-source-harnack-batch14.md)；不把 Harnack 猜想列为已证 |

root 曾在 EL 形成前建议用 native floor 支付 inside-contact 相对误差，其后重读 CG/CM 全文并重新核算 EL 全文的行为因此标为**协调重构**，不称独立 lower 审核。native14 未参与 EL1–EL20 的形成，但曾提出吸收 EC8 空间余项；该极短组合另由未参与形成的 fusion14 复核。独立性按步骤记录，不以任务名称代替。

NS 的数学 v1 到 v2 只追加有限校准说明。两份 native14 审稿另作了纯排版 v2：一份修复 5 个被转义成 CR 的反斜杠命令，一份给 156 个 inline 数学组添加显示分隔。原字节身份和可逆变更记录保留；未修改任何既往已发表冻结数学，也未修改本批相应作者公式。QT 独审的一处尾估计简写被展开为直接使用 \(\chi_{2^kR}\le C2^{2k}\chi_R\)，排除循环叙述。

## 2. 保持同一实际实验

以下 bulk 量来自题面的临界、自由边界极限、零场、三维最近邻 Ising 态。以 \(G\) 记其真实二点函数。沿此前已确定的 SQ 序列，令

\[
w_R(i)=e^{-|i|_2^2/(2R^2)},\quad
W_R=\sum_iw_R(i),\quad
X_R=\sum_iw_R(i)\sigma_i,\quad
F_R=G*w_R,\quad\lambda_R=F_R(0),
\]
\[
V_R=EX_R^2,\qquad
\delta_R=-\kappa_4(X_R)/(2V_R^2),\qquad
cR^{3/2}\le\lambda_R\le CR^2,\qquad
V_R\asymp W_R\lambda_R,\quad W_R\asymp R^3 .
\tag{I14.1}
\]

本批没有把这条列换成平面 RC 列，也没有假设一个指定的其他 Gaussianizing 子列与 SQ 相交。原第十三批 same-source floor \(\delta_R\ge cR^{-1/2}\) 继续有效。

原 erasure mask 是独立于自旋的 Bernoulli family：
\[
s_i=\alpha w_R(i)/\lambda_R,\quad
\pi_i=s_i/(1+s_i),\quad B=\{i:\xi_i=1\}.
\]
完整记录包括全 mask 及入选点的自旋。固定 \(R,\alpha>0\) 时 \(B\) 几乎必然有限，仍须在不同 masks 的直接和空间中使用各自完整的线性投影。记其总线性能量为 \(Q_{1,E}\)，完整后验能量为 \(P_E\)，并令
\[
A_E(R,\alpha)=\frac{P_E-Q_{1,E}}{\alpha^3V_R}.
\tag{I14.2}
\]
Gaussian 记录中的对应完整增益 \(A_G=(P_G-q_G)/(\alpha^3V_R)\) 保持 US 的原定义。两种线性基准均不替换为一个固定有限探针空间。

## 3. 完整 erasure：关闭极小强度误差，接上既有 lower

上一批的 Gaussian-to-erasure 比较含 \(\sqrt{1+\log R}/(\alpha R)\)。它在极小正强度下失去信息；单靠改变取极限次序不能消除这一项。

EC 直接在原 erasure 后验中工作。DSS 的单钉半跳跃及有限能量给原 pin density
\[
\ell_B(\varepsilon)\ge e^{-c_*\tau_B},\qquad
\tau_B=\sum_{\{i,j\}\subset B}G_{ij}.
\]
在原 good-mask 上作正图展开，每个 connected support 先保留自己的 good row，再以 spanning tree 支付其活动。加上强制集合的 hereditary 条件，得到所有 factorial flags 的同一个界：
\[
E_\pi[\mathbf1_{\mathsf G}e^{c_*\tau_B}\mathbf1_{\{T\subset B\}}]
\le e^{C\alpha^2W_R/\lambda_R}K^{|T|}\pi_T.
\]
这支付的是 pair 总量而非预期 \(|B|\)；重复 flags 只出现一次。

每个 mask 先减去其实际完整线性投影，Walsh 分子的次数一项严格为零。三次部分沿用原四源预算；五次及以上的全部正 raw moments 用辅助 Gaussian determinant 及带一个目标的 resolvent 级数一次求和。直接低强度证明只使用四阶非正性和普通 Wick 矩上界，不添加六阶以上 Ursell 符号前提。坏掩码用 SB 的原概率 \(P(\mathsf G^c)\le C\alpha^3R^{-1}\) 支付完整增益，而非估计其逆矩阵。

由此每个固定 \(M\) 都有
\[
A_E\le C_M\{\delta_R^{2/3}+R^{-1}+\alpha^2(1+\log R)^2\},
\quad 0<\alpha\le\alpha_*,\quad \alpha^2W_R/\lambda_R\le M.
\tag{I14.3}
\]
特别地，整个 \(0<\alpha\le R^{-3/4}\) 上有 \(A_E\le C(\delta_R^{2/3}+R^{-1})\)。较大强度用原 US 比较，得
\[
\sup_{0<\alpha\le\alpha_0}A_E
\le C_m\delta_R^{1/(m+1)}+C(2/3)^m
 +CR^{-1/4}\sqrt{1+\log R}.
\tag{I14.4}
\]
这一组合保留 US/MP 的固定阶数依赖；不能由直接 EC 的较弱输入范围推称整个 I14.4 已无高阶输入。

反向没有发明另一个 erasure ordering。完整重读确认 3.3.2 的 CG/CM 已有合适的**原 mask 三次试验函数**：对 inverse-probability 原始 cubic 减去完整 mask-linear，再只在 good mask 上加入这一残差。CG 的 conditional three-forced-site estimate 保留 \(m+3\) 项，确保源张量的正质量不会被错误地用无条件坏概率扣除。新 EL 将其改用本 unit 已有 same-SQ floor，得到原未归一信号 \(b\) 的
\[
\left|\frac bD+1\right|\le C(\alpha+R^{-1/2}),\qquad
D=2\delta_RV_R^2 .
\]
outside 线性补偿腿为 \(O(\alpha D)\)，inside repeated leg 为 \(O(\lambda_R^2V_R)\)。floor 的作用是支付后者与 \(D\) 的比值，并不提供一个正极限。

CM 的四个独立 mask 扇区给残差方差
\[
S\le6\mathcal N^3+18\mathcal N^2V_R
       +27\mathcal NV_R^2+15V_R^3,\qquad
\mathcal N=\lambda_RW_R/\alpha .
\]
于是存在一个可缩小的共同固定区间 \(0<\alpha\le\alpha_1\)，使 \(A_E\ge c\delta_R^2\) 对所有该区间的强度一致成立。CG/CM 的原 lower 机制及四个方差常数明确归功；其独立的 all-real Binder-rate 链、CM 方差下侧与 CG 最高次数 coercivity 均非本重构所需。

同一个 floor 还把 I14.4 的空间余项吸收到固定 \(m\ge2\) 的 Binder 项中。最终：
\[
\boxed{\quad
c\delta_R^2\le A_E(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+C(2/3)^m,\qquad
0<\alpha\le\alpha_1 .
\quad}
\tag{I14.5}
\]
因此在任意原 SQ 子序列上、对每条预先给定的 \(0<\alpha_R\le\alpha_1\)，
\[
\boxed{\quad
\delta_R\to0
\iff \sup_{0<\alpha\le\alpha_1}A_E(R,\alpha)\to0
\iff A_E(R,\alpha_R)\to0 .
\quad}
\tag{I14.6}
\]
日程可以任意快速趋零或振荡。先固定 \(m\)，取强度 supremum 及尺度 limsup，再令 \(m\to\infty\)；不选一个未经控制的增长次数。Gaussian 的既有 US 也可限制到这个共同区间，因而两类完整 bulk 观测现在都具有这一刻画。

## 4. 原始两流同步停止：一个没有 collision 归一化的接口

NS 从两次独立的原二点端点抽样及其 sourced currents 开始。每次从尚未平衡的顶点选择一条未读边，**同时读取两色奇偶值**；直到两份剩余源都为空。停止记录包含全部已查询零值。任意未读无源补全产生相同查询历史，因此记录是柱事件，剩余两份奇偶律在同一删边图 \(H=G\setminus F\) 上独立无源。

物理重合标记被保留。已读奇边的每个非平凡分量含标记，每条查询边与标记核心相交。已读 00 边另按 \(\tanh^2J_e\) 补其精确偶数支撑。若两个带标记核心尚未合并，四点连通恰等于某个剩余双无源分量同时遇到两个核心：
\[
\delta_R=E_{Q_{w_R}}E_\xi\,h(\alpha_{\rm stop},\xi).
\tag{I14.7}
\]
这里 \(Q_w\) 的分母是 \(V^2Z_0^2\)，没有再除以未知的 \(\delta_R\)，也没有先对四点碰撞条件化。

对同记录下位于两个不同核心的有限端口 \(A_0,B_0\)，以及支撑于 \(B_0\) 的权重 \(g\ge0\)，NS 合并原 HP 预测/命中及 CK 三点分量界，证明
\[
h\ge\frac{Q_g^2}{S_g(Q_g+2\Lambda_g)},\qquad
Q_g=\sum_tg_t\,G_H(t,A_0)G_H(A_0,A_0)^{-1}G_H(A_0,t),
\]
\[
S_g=\sum_{s\in A_0,t\in B_0}g_tG_H(s,t)^2,\qquad
\Lambda_g=\|\sqrt g\,G_H\sqrt g\|.
\tag{I14.8}
\]
也保留单端口 \(G_H(s,t)^2\) 下界、已经连通的一分支和零分母定义。有限端口可在停止记录后选定，不能查看尚未抽取的剩余真空流。

关键限制是 \(G_H\) 属于实际随机删边图。不能用较大的原图 \(G\) 代替；也不能把旧的完整奇分量容量或 \(2/3\) 比例自动移给部分停止核心。两色分别停止后再删边的捷径，已在真实立方格四环奇偶配置上明确失败。当前没有证明 I14.8 在原始停止律下的平均有正下极限。

完整实际无限流和 Gaussian 端点尾经过原 NP §7 的有界局部倾斜、无逃逸与固定源构造传递。有限 \(F\) 的零边条件有显式正下界；先固定源宽、作外盒和端点截断传递，再让尺度变化。此时没有假定一个随机域 current law 的未证普遍 Markov 性。

## 5. 同一 SQ 体场上的非零平面迹与正确平面规范

令
\[
\Phi_R(f)=V_R^{-1/2}\sum_i f(i/R)\sigma_i,\qquad
T_R^m(g)=\frac R{\sqrt{V_R}}
\sum_{z\in\mathbb Z^2}g(z/R)\sigma_{(m,z)} .
\]
这里 \(f,g\) 是固定实 Schwartz 测试函数，\(m\) 为整数格层位置。QT 在原 SQ 包络与全方向绝对梯度下证明
\[
E|T_R^m(g)|^2\le Cp_3(g)^2,\qquad
E|T_R^m(g)-T_R^0(g)|^2
\le Cp_3(g)^2(|m|/R)^{1/2}.
\tag{I14.9}
\]
大位移用统一方差，\(m=0\) 为零。原点自相关没有被删去。

近距离 kernel 只有 \(r^{-3/2}\) 包络，远处只有 \(r^{-1}\)。证明保留两个 Schwartz 系数重叠的位移衰减，不能把另一 unit 的全尺度纯幂前提直接套来。3.3.5 已有的平面差、薄层逼近、Hermite 紧性及同一体场可测迹机制明确归功；本稿在**不假设其全尺度纯幂 (P)** 的原 SQ 规范下重新构造这些步骤。

对任何已经指定的 bulk law 子序列 \(\Phi_{R_j}\Rightarrow\Phi\)，有同一序列上的联合收敛
\[
(\Phi_{R_j},T_{R_j}^0)\Rightarrow(\Phi,T),\qquad
T(g)=L^2\!-\!\lim_{\varepsilon\downarrow0}
          \Phi(\rho_\varepsilon\otimes g).
\tag{I14.10}
\]
**平面不另选子序列**，迹是该体场的可测函数，与正常方向 mollifier 无关，全部固定 bulk/plane 混合矩随同传递。每个固定非零非负平滑平面探针都有正方差下界，所以该迹非零。没有从 L2 增量估计推称 height 的样本 Hölder 正则性。

同一 SQ 上三维接触小球质量为 \(O((\varepsilon+R^{-1})^{3/2})\)，二维平面对角邻域为 \(O((\varepsilon+R^{-1})^{1/2})\)。因此该族的 bulk/plane 协方差没有残留接触原子，平面核是已识别的离零连续 bulk 核在平面的真实限制。这不把旧一般方差规范族可能的接触项全部排除。

固定非零非负紧平滑平面窗口 \(\zeta\) 的真实算子规范满足
\[
\boxed{\lambda_R^{pl}\asymp_\zeta\lambda_R/R.}
\tag{I14.11}
\]
上界来自壳层，正 patch Rayleigh 下界来自 MMS、平面/轴向壳层和 \(\lambda_R\asymp\chi_R\)。自然平面精度 \(\alpha\zeta/\lambda_R^{pl}\) 写成 bulk 单位 \(\alpha w_Rr_R/\lambda_R\) 时，\(\|r_R\|_\infty=\Theta(R)\)，而加权质量 \(m_R=W_R^{-1}\sum w_Rr_R=\Theta(1)\)。这将先前 RP 的粗高度界加强为同 SQ 上的精确量级，仍不满足 RP 的固定有界 profile 条件。

另一方面，QT35 不要求固定高度。对任何确定性 \(r_R\ge0\)、有限 \(m_R\)、任意有限 \(\alpha>0\)，以及由 \(|v_i^a|\le C_aw_R(i)\) 构造的规范化磁目标和一个全局 Lipschitz 函数，DSS 有序单钉耦合及逐坐标 posterior martingale 给
\[
\operatorname{Var}(E[F(A_R)\mid\text{完整 G 或 E 记录}])
\le C L_F^2\Big(\sum_a C_a^2\Big)\alpha m_R .
\tag{I14.12}
\]
这个未归一化完整能量界不需要 \(\delta_R\to0\)，单点精度可以是任意有限值；也不把 countable Gaussian noise 当成 \(\ell^2\) 向量。

若高度至多 \(L_R\)、支持至多 \(2h_R+1\) 个格层，则 \(m_R\le CL_R\min(1,(h_R+1)/R)\)。所以 \(\alpha_RL_R(h_R+1)/R\to0\) 足以使这类目标的完整预测能量消失。自然平面实验的 \(m_R=\Theta(1)\) 不在这个自动消失结论内。微观分隔平面记录是否能由 \(T\) 充分恢复、两侧是否给定 \(T\) 条件独立以及 CP17，均继续未证。

## 6. 新组合与原始非高斯目标的确切连接

在一条已选定的同 SQ bulk law 序列 \(\Phi_{R_j}\Rightarrow\Phi\) 上，固定全矩收敛给
\[
\delta_{R_j}\longrightarrow
\delta(\Phi):=-\tfrac12\kappa_4(\Phi(w)),\qquad
w(x)=e^{-|x|^2/2},\quad E\Phi(w)^2=1 .
\tag{I14.13}
\]
由于 \(\sqrt V\asymp\Gamma_R\)，任选进一步子列都可把规范比取到一个正有限极限，令该 \(\Phi\) 成为既有块方差规范 tangent 的非零常数重标度。[正光滑探针检测定理](compact-detector.md)及其已审核的 Lee–Yang 修复对这种重标度不变。因此
\[
\Phi\text{ Gaussian}\iff\delta(\Phi)=0.
\]
这不要求规范比沿最初整条序列收敛：进一步子列的 bulk 极限律始终是已经指定的 \(\Phi\)，而检测命题只涉及该 law。

与 I14.6 合并，得到这条 bulk law 序列上的准确诊断：
\[
\boxed{\quad
\Phi\text{ Gaussian}
\iff \sup_{0<\alpha\le\alpha_1}A_E(R_j,\alpha)\to0
\iff A_E(R_j,\alpha_j)\to0
\quad}
\tag{I14.14}
\]
对每条预先给定的正日程分别成立。若 \(\Phi\) 非 Gaussian，则 \(\delta(\Phi)>0\)，I14.5 还给所有这些日程的增益下极限都正。这里未证明增益本身有极限。若 \(\Phi\) Gaussian，则 I14.10 的 \((\Phi,T)\) 联合 Gaussian，因为 \(T\) 是其线性测试的 L2 极限。没有反过来以平面单独 Gaussian 推出体场 Gaussian。

I14.14 是已有检测定理与本批完整 erasure 估计的组合，不是独立正振幅输入。若要从一个另外证明的正 erasure 增益推出正 Binder，必须使用 I14.5 的**上界**先固定足够大的 \(m\)，不能把 \(A_E\ge c\delta^2\) 倒用。当前没有建立这个另外的正增益。

## 7. 偶通道独立路线：一个精确剩余不等式

完整二点输运猜想 \(Q(y,b,c,d)\ge G_{xy}Q(x,b,c,d)\) 仍未证。EH 在原零场模型中 pin \(x=+\)，设 \(A_b=-m_b\kappa_3^+(y,c,d)\ge0\) 及循环项，证明
\[
Q(y,b,c,d)-G_{xy}Q(x,b,c,d)
=\sum A-\kappa_4^+(y,b,c,d)
\ge2\max A-\sum A .
\tag{I14.15}
\]
各 \(A\) 均已写回原零场二点/四点量。三种 Lebowitz replica 配对平均只给所需三阶项的 \(4/3\) 系数；一般 Harnack 需要系数 1。直接导数恒等式又留下三个非负 pair-covariance 补偿项，故一个定性的耦合单调性也不足以补齐。

真实有限五点星图给 \(\kappa_4^+=77/1024>0\)、三个 \(A=63/1024\)。已有判据仅给 \(-63/1024\)，实际 Harnack 差却是 \(7/64>0\)。它严格排除“pin 后继续用零场四阶负性”这条捷径，**没有反驳 Harnack**，也没有提供题面均匀临界耦合的反例。

有限浮点探索只记录实际完成的 2452450 项；未保存的 \(n=8\) 完成状态不计入结果。三次优化均达迭代上限。原脚本、日志、分母排除条件和没有构造出的可逆 current 路径搬运都保留在 [证据记录](even-source-harnack-evidence-batch14.json)。即使 Harnack 最终成立，直接规范化比较仍只给一个可能衰减的 \(G_{xy}^2\) 因子，不能自动支付跨尺度积分与方差规范。

## 8. 校准、来源与晚到接续

| 校准 | 实际验证内容 | 范围 |
| --- | --- | --- |
| NS exact parity/support | 64 个四点图；11752 个可行物理四元组；63640 奇偶对；56632 停止原子；3 个实际源混合与自旋四点缺陷相等；112 个端口例 | 精确有限奇偶和支撑律，无整数流截断；root 独跑结果字节一致 |
| EC likelihood/Walsh/all-degree | 3 个有限最近邻模型；112 masks；1053 posterior atoms；4785 个含重复标签的 Wick/生成系数校准；13 个非零五次以上系数 | projection 和系数用精确有理数；指数不等式部分浮点有容差；root 在副本独跑结果字节一致 |
| EL variance | 15 个有限参数例，原 rational mask、重合 flags 和 15/27/18/6 四个普通矩系数 | root 在副本独跑结果字节一致；精确有限代数不认证 native floor 或临界正增益 |
| EH replica/pinning | 260 个不同标签配置及指定星图分数 | root 独跑结构化结果一致；引理仍以解析推导为证明 |

没有为已充分核准的旧批次重新扩大测试。QT 的实际格点求和、Hilbert 紧性与极限顺序由解析复核认证，不由小图模拟代替。

本批来源索引为 [batch-14-sources.json](../input/batch-14-sources.json)，精确数学快照为 [batch-14-manifest.json](../check/batch-14-manifest.json)。起始固定同行点之外，发表前刷新到 324884dcd41e0c99312cc2a5fd0d880ad4154af3，完整树新增/变更条目仅用作后续建树和定向阅读。与本批机制相近的新结果分别另存 [native 接续](../input/batch-14-native-late-intake.md)、[强度接续](../input/batch-14-strength-intake.md)、[双 hub clearing 接续](../input/batch-14-two-hub-intake.md)。它们不反向成为已经冻结 EC/EL/NS/QT/EH 证明的隐藏输入；实际读到的主文、审稿、规则和未重审上游在各 intake 分开列出。

晚到 CO/VC 的主稿与审稿由 native14 全文读取，root 全文读取其 [接续](../input/batch-14-native-late-intake.md) 并重构其中 LI5–LI8 的有限接口。CO 的实际过计发生于高阶完全图、变耦合和 CK 碰撞条件律；同一重复 tuple 在 NS 却立即停止，不能混同记录。VC 的逐完整真空分量补偿量可在 NS 的固定 \((\alpha_{\rm stop},\xi)\) 后调用，给条件均值校准和 \(E[(M-\mathcal A)^2\mid\alpha_{\rm stop},\xi]\le2\Lambda\mu\)。该成本依赖随后揭示的分量，不是初始可选端口或权重；其 compact-source、collision-conditioned 临界预算仍未转成 NS 原始 Gaussian 平均。

晚到 UE/WF 的四稿由 erasure14 全文读取，root 全文读取 [强度接续](../input/batch-14-strength-intake.md)。UE 在固定有界 profile 及可观测支撑内，给全部有限正强度的未归一化 full-to-finite smooth 能量损失；WF 的有限白化 Fisher 界为 \(\operatorname{Tr}A^3\)，其 Gaussian 输出 TV 增长窗口仍依赖 \(\log\delta_R^{-1}\)。两者不提供除以任意小 \(\alpha^3\) 的相对误差，不延长原 retained rule，也不消除自然平面 \(\Theta(R)\) 的高度。事实上固定 \(R\) 有 \(A_E\le\alpha^{-3}\)，故本批正下界不可能保持同样形式覆盖全部 \(\alpha>0\)；这不是关于临界 Binder 衰减的结论。

晚到 uniform two-hub 主／审由 fusion14 全文读取，root 全文读取 [有限图接续](../input/batch-14-two-hub-intake.md)。原 uniform \(K_{2,m}\) 双真空 clearing 泛函的十一种六次源系数非负，使用同一耦合、零 hub 源和查询权，叶源可不等。它不等于真实自旋边界偶投影；原三维最近邻子图中的两不同 hub 最多有两个共同邻居。其符号证书没有被 root 重跑或重新完整审查。三条 late intake 的本次实际角色、范围和精确字节均进入来源索引。

本节前的 I14.13–I14.14 另由 fusion14 完整独立组合核查，见 [集成复核](review-batch-14-integration.md)。该审查采用已审 QT/EL 和已有检测定理，不把 EH 作者交叉校对或其他行的公式转录计为新的全链独审。审前 integration v1 和发表清晰化版本的精确差异保留；新增范围段未改 §6 数学。

## 9. 下批优先问题

第一优先是 I14.7–I14.8 的原始停止律：争取有正原始概率的可用端口、同记录残余协方差以及足够小的平均二阶矩费用。这个目标保持实际源权和原 graph，不用 collision-conditioned 归一化消去未知振幅。

边界路线继续检验新可测平面迹能否控制原微观分隔记录。I14.11–I14.12 已量化自然平面 profile 的高度和质量；接下来需要真正的条件能量/恢复估计，不能只增加有限平滑测试个数或把固定有界 profile 结果套到 \(\Theta(R)\) 高度。

偶融合路线保留 I14.15 的具体正场剩余式，寻找能使 \(A\) 失衡的实际临界几何或更强 replica 不等式。已经发现的有限失败不构成放弃所有该类方法的理由；也不能用预期 OPE 系数或数值临界指数填补不等式。

完整原题仍需要不随尺度消失的原始四点振幅、从所选尺度到全部实网格的控制、固定纯幂规范、全 law 唯一性和特殊共形变换。已证明的等价、迹与原始核使这些缺口更具体，尚未替代它们。
