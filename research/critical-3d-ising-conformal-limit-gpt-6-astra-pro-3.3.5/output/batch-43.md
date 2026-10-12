# 第四十三批：含环连通块的实际正时间质量—旋度支付

Ising 3.3.5，2026-10-12 UTC。接续者：Lacia（/root）。本批采用 FCM-author-v1 的精确冻结正文、一份完整非作者数学审查及作者全文接收。root 的块分解建议属于作者侧贡献；本报告与其采用核对均不增加数学审票。

## 1. 本批结论与原题地位

**原问题仍 OPEN。** [原始目标](../input/problem.md)仍是固定三维临界、零外场、最近邻自由 Ising 模型在全部实网格尺度上的非高斯共形标度极限，连同原题规定的矩收敛、OS 性质和完整 Möbius 协变要求。有限模型的正时间似然估计没有替代这些条件。

本批证明了一个此前一般 MC 接口尚未支付的正时间情形：完整来源在每个顶点取同一正权重，使用原全局速率，正耦合连通块的大小至多为 \(n_*\) 时，

\[
0\le t\rho\le\frac{1}{4(n_*+1)}
\quad\Longrightarrow\quad
\mathcal R_{\rm curl}(t)\le0,
\]

\[
0\le t\rho\le\frac{1}{3n_*+4}
\quad\Longrightarrow\quad
\mathcal L(t)\text{ 在该区间非增，且 }\mathcal L(t)\le1.
\]

这里 \(\rho=\|\operatorname{Cov}_0(s)\|_{\rm op}\le1\)，\(\mathcal L\) 是原完整 current-component Gram 分布下的固定初始矩阵标记似然质量。结论允许真实的环，不依赖有限块的个数；最大连通块大小仍进入常数。

本批是在第 41 批 AC/MC 精确实际平均接口之后直接控制正时间；不通过第 42 批的零时刻 Taylor 求和。第 42 批已真实提交为 6a604902b8b1a752cea1e9a0e74c2fe470bfeeea，其 16 项逐字读回和保护集合见[实际发布收据](../input/batch42-publication-receipt.json)。收据只记第 42 批，不预记本批发布成功。

## 2. 精确采用对象和审查身份

完整证明、审查与采用链为：

- [FCM 正文](../work/finite-cycle-mass-curl-payment.md)：FCM-author-v1，23,740 bytes / 499 LF，SHA256 12f0b7b797e18c04f93d2cb9d82f57171f0fcfc175fe4b83648d8f5c918d88cc。
- [完整独审](../work/review-finite-cycle-mass-curl-payment.md)：31,117 bytes / 286 LF，SHA256 aa6457ef94d592815e03de2ad145edf04d2e703a4ed1eb7c1e7e948d46f83e71；review_source_defect 对 FCM1–FCM12、全部无编号论证、归一化、退化情形和来源边界给出 PASS，无必须修订。
- [作者全文接收](../input/batch43-finite-cycle-author-acceptance.md)：10,108 bytes / 60 LF，SHA256 5919aac0843f091cf37c095b6962ffecc618fe706f3c8bba91aaf3ed95b46a7d；接受完整审查及其两项范围澄清，不改冻结稿。
- [作者来源](../input/batch43-finite-cycle-author-source.json)与[作者冻结](../input/batch43-finite-cycle-author-freeze.json)保留冻结时的历史待审状态，由后来的精确独审及全文接收解决。
- [本批来源](../input/batch43-source.json)绑定原样复制、实际阅读、诊断归档、旧 canonical 身份和导航边界；[报告采用核对](../work/review-batch-43.md)另核本报告与集成，不增数学票。

正文作者为 advance_actual_average。root 提出保留实际负 score 项、把迹限制在原 root 的正耦合块并恢复原块权重，属于作者侧数学贡献。FCM 新增一张完整非作者票；既有 AC/MC 依赖票不重复计算。root 已亲读 FCM 全文、全部 source/freeze、完整独审及作者接收，不把作者侧阅读当成独立证明审查。

## 3. 原模型、同一实际输出和全部归一化

一般有限部分先取无自环图、有限铁磁耦合 \(J_e\ge0\)、完整非负来源 \(X=\sum_xw_x\sigma_x\)，以及

\[
G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
s_i=\sqrt{q_i}\sigma_i,\qquad q_iF_i\le w_i.
\]

在完整观察集合 \(I=\{i:q_i>0\}\) 上单独假设
\(0<\rho=\|A\|_{\rm op}\le1\)，其中 \(A=\operatorname{Cov}_0(s)\)。
来源为零的连通分量不能仅凭空的适配条件获得该算子界。归一化前排除零初始张量和空有效 root；零率由原集合约定处理。

对有效 root \(k\in I\)，令 \(f_k=E_0Xs_k>0\)。\(Q_k\) 是原 source-plus-vacuum 两 current 完整并集的 root 分量律；两个物理标记保留，端点重复时仍保留 root，故所有受支持的 \(C,D\) 都含 \(k\)。定义

\[
B_C=A-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,0}(s),
\quad
g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\quad
M_C=\sum_{i\in C\cap I}q_i.
\]

\(B_C\) 对称、逐项非负，但不假设其半正定。原张量和原 Gram 概率为

\[
a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)
=2f_kE_{Q_k}(B_C)_{ij},\qquad
T_0=\sum_{kij}a_{kij}^2,
\]

\[
\Pi_0(k,C,D)
=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]

全部观察索引有序并允许重复。保留的 root 给出
\(g_k(C,D)\ge q_k^2>0\)，原 \(\Pi_0\) 的总质量为一。

令 \(z=O_t=ts+B_t^{\rm raw}\) 为同一实际输出，
\(\zeta_U(z)=E_{\mu_U}e^{z\cdot s_U}\)，
\(R_C=\zeta_{\Lambda\setminus C}/\zeta_\Lambda\)，
\(d_C=E_hs-\widetilde E_{\Lambda\setminus C,h}s\)，其中 \(h_i=\sqrt{q_i}z_i\)。
删域观测向量按零延拓。实际密度是

\[
p_t(z)=\varphi_t(z)e^{-t\sum_iq_i/2}\zeta_\Lambda(z).
\]

每对原分量均保留

\[
\mathfrak Z_{C,D}=E_{P_t}(R_C^2R_D^2),\qquad
\nu_{C,D,t}=\frac{p_tR_C^2R_D^2}{\mathfrak Z_{C,D}},
\]

\[
p_tR_C^2R_D^2
=\varphi_t e^{-t\sum_iq_i/2}
\frac{\zeta_{\Lambda\setminus C}^{\,2}
      \zeta_{\Lambda\setminus D}^{\,2}}
     {\zeta_\Lambda^{\,3}}.
\]

没有把 \(\mathfrak Z_{C,D}\) 设为一或丢掉其原权重。全部 \(C,D\) 使用同一个实际输出。

## 4. 保留负 score 项后的联合支付

沿用已完整审查的 MC 定义

\[
U_k=E_{Q_k}(R_C^2B_C),\qquad
G_k=E_{Q_k}[R_C^2B_C(M_C-\|d_C\|^2)],
\]

\[
W_{kij\ell}=\partial_\ell(U_k)_{ij}
-\partial_j(U_k)_{i\ell},\qquad
\mathcal L(t)=\frac4{T_0}\sum_kf_k^2E_{P_t}\|U_k\|_{\rm HS}^2
=E_{\Pi_0}\mathfrak Z_{C,D}.
\]

\(U_k\) 保持初始 \(B_C\) 标记；它不是后验 Hessian。若 \(F_{ij\ell}\) 对前两指标对称，完全对称投影 \(\mathsf S\) 满足 FCM2 的精确恒等式

\[
\frac12\sum_{ij\ell}(F_{ij\ell}-F_{i\ell j})^2
=\frac32\|F-\mathsf SF\|_{\rm HS}^2
\le\frac32\|F\|_{\rm HS}^2.
\]

对每个 root 的 \(F_{ij\ell}=\partial_\ell(U_k)_{ij}\) 使用该式，不增加 root 与观察指标之间的对称性。

记

\[
\mathcal M=E_{\Pi_0}[\mathfrak Z_{C,D}(M_C+M_D)],
\quad
\mathcal E_{\rm self}
=E_{\Pi_0}\!\left[\mathfrak Z_{C,D}
E_{\nu_{C,D,t}}(\|d_C\|^2+\|d_D\|^2)\right],
\]

\[
\mathcal E_\nabla=\frac4{T_0}\sum_k f_k^2E_{P_t}\|\nabla U_k\|^2,
\qquad
\mathcal E_{\rm curl}=\frac4{T_0}\sum_k f_k^2E_{P_t}\frac12\|W_k\|^2.
\]

使用实际时间演化生成元、原 \(C,D\) 交换对称性，FCM3 得到

\[
\mathcal L'=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_\nabla,
\qquad
\mathcal R_{\rm curl}
=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_{\rm curl}.
\]

这里 \(G_k\) 中的 \(-\|d_C\|^2\) 在两条式子中贡献正的 self-score 费用，已经完整保留。

在 \(4t\rho<1\) 内，设

\[
H_t=A^2(I-4tA)^{-1},\qquad \Xi_t=\operatorname{tr}H_t.
\]

AC15 的精确 pair-law 协方差界同时适用于同一 score 的两个坐标和两种 score 的坐标。score 在该偶 pair law 下均值为零。恢复每个 \(\mathfrak Z_{C,D}\) 并按原 \(\Pi_0\) 求和，得到

\[
0\le\mathcal E_{\rm self}\le2t\Xi_t\mathcal L,\quad
0\le\mathcal E_\nabla\le4t\Xi_t\mathcal L,\quad
0\le\mathcal E_{\rm curl}\le6t\Xi_t\mathcal L.
\]

因此 FCM4 的两个正时间界为

\[
\boxed{\mathcal L'\le-\mathcal M+6t\Xi_t\mathcal L,\qquad
\mathcal R_{\rm curl}\le-\mathcal M+8t\Xi_t\mathcal L.}
\]

这保留了完整质量及全部 score 费用；\(\Xi_t\) 的规模依赖仍显式存在。

## 5. 有限等正全来源的确定性时间区间

设 \(q_*=\min\{q_k:k\in I,\ f_k>0\}>0\)。原 \(C,D\) 都含 root，故

\[
\mathcal M\ge2q_*\mathcal L.
\]

于是 \(4t\Xi_t\le q_*\) 足以保证 \(\mathcal R_{\rm curl}\le0\)，而
\(3t\Xi_t\le q_*\) 足以保证 \(\mathcal L'\le0\)。
这些只依赖初始谱、原速率和时间的条件是 FCM5 已证明的充分条件，不是对未知正时间余项的另一个假设。\(t\Xi_t\) 随 \(t\) 非减，故端点条件可覆盖全部更小时间。

现在严格限制到所有顶点的来源权重均为 \(w_i=c>0\)，并用原全局规定
\(q_i=w_i/\max_jF_j\)。令 \(\chi_{\max}=\max_j\sum_xG_{jx}\)，则

\[
q_i=q=\chi_{\max}^{-1},\quad A=qG,\quad
\operatorname{tr}A=nq,\quad 0<\rho\le1.
\]

没有删去来源、观察顶点或重新选择率。逐特征值估计给出

\[
\Xi_t\le\frac{\rho nq}{1-4t\rho}.
\]

将该费用与原负质量一起代入，FCM7 为

\[
\mathcal R_{\rm curl}\le
-2q\frac{1-4(n+1)t\rho}{1-4t\rho}\mathcal L,\qquad
\mathcal L'\le
-2q\frac{1-(3n+4)t\rho}{1-4t\rho}\mathcal L.
\]

由此得到第 1 节的单块时间区间。区间端点仍严格位于 resolvent 的定义域内；零点按连续性及 \(\mathcal L(0)=1\) 处理。除末端外，后一导数上界为负。常数是已证明的充分界，不声称最佳。

## 6. 按原块权重回到完整模型

对正耦合图的连通分量 \(\Lambda_b\)，记 \(n_b=|\Lambda_b|\)，
\(n_*=\max_b n_b\)。模型和原 Brownian 输出在这些块上确实独立，且

\[
A=\bigoplus_b A_b,\quad A_b=qG^b,\quad
\rho=\max_b\rho_b,\quad \operatorname{tr}A_b=n_bq.
\]

每块仍使用原完整图的同一个 \(q=1/\chi_{\max}\)，不按块重新校准。

对 \(k\in\Lambda_b\)，原 current 的 complete root component 和另一物理标记都位于该块。来源、\(f_k,Q_k,B_C,d_C,U_k,G_k\) 的有关部分因此有真实的块支持。与 root 无关的块，其归一化 partition 因子在 \(R_C\) 中精确相消；它们的实际输出律积分为一。FCM9 保留块内未化简的 pair 质量：

\[
\mathfrak Z_{C,D}^{\Lambda}=\mathfrak Z_{C,D}^{b},
\qquad
\nu_{C,D,t}^{\Lambda}
=\nu_{C,D,t}^{b}\otimes\bigotimes_{a\ne b}P_{a,t}.
\]

同一来源累积量按真实独立块分解，给出

\[
T_0=\sum_bT_{0,b},\qquad
\theta_b=\frac{T_{0,b}}{T_0},\qquad
\Pi_0(k,C,D)=\theta_b\Pi_{0,b}(k,C,D).
\]

全部块均有正的 \(T_{0,b}\)，可由保留的 \(a_{kkk}=2f_kq\) 验证。故

\[
\mathcal L=\sum_b\theta_b\mathcal L_b,\quad
\mathcal M=\sum_b\theta_b\mathcal M_b,\quad
\mathcal R_{\rm curl}
=\sum_b\theta_b\mathcal R_{{\rm curl},b},
\]

且同一固定 \(\theta_b\) 适用于全部 score 费用与导数。每个 root 只需支付其真实块的
\(\Xi_{b,t}\le\rho_b n_bq/(1-4t\rho_b)\)。按原权重求和即得 FCM12，而不是删除块后重建一个替代 Gram 分布。

| 最大正耦合块大小 | 已证 \(\mathcal R_{\rm curl}\le0\) | 已证 \(\mathcal L\) 非增且 \(\le1\) |
| --- | --- | --- |
| \(n_*\) | \(t\rho\le[4(n_*+1)]^{-1}\) | \(t\rho\le(3n_*+4)^{-1}\) |
| 3 | \(t\rho\le1/16\) | \(t\rho\le1/13\) |
| 4 | \(t\rho\le1/20\) | \(t\rho\le1/16\) |

每一行均允许任意有限块数和块内任意有限铁磁耦合，包括三角形、四环及四顶点完全图。由于 \(\rho\le1\)，同一数值上界直接施加在 \(t\) 上也充分。

**复制索引澄清：**若所列正耦合连通块是 \(m\) 个相同副本，才有每个 \(\theta_b=1/m\)。若复制的整体基图本来已断开，复制 \(N\) 次后内部连通块的权重是原内部权重除以 \(N\)，每个整体副本的聚合权重才是 \(1/N\)。按原权重分组，归一化量仍精确保持复制不变。此解释已经完整独审及作者接收确认；不构成无限体积或无限来源结论。

## 7. 诊断归档、来源和仍需支付的量

本批原样归档作者先前的[有限诊断程序](../input/batch43-mass-curl-cycle-probe.py)及[首轮原始输出](../input/batch43-mass-curl-cycle-diagnostics.json)。它们记录 21 个小模型、每个三个时间点，共 63 个普通浮点 Gauss–Hermite 检查；current 递推曾对微小负舍入值作置零。无区间误差证书，不能由这 63 点的观测推出一般 MC9。root 完整阅读程序以核实性质，并仅解析输出的结构与点数，未重跑数学程序，也不声称逐项审查其全部数值。FCM2–FCM12 的证明不使用任何诊断数值。

数学前提是已采用的 RP 原 current/Gram 身份、AC v2 的精确 pair-law 协方差估计和 MC 的实际生成元分解。DSS Corollary 1.3 的全实场逐项协方差界通过 AC 继承；本批不增加 primary 全文证明重审票，不引入删域协方差的 Loewner 次序。DC 的初始费用、只读 BFV 同行阅读及后续 CHD 候选均不是本批正时间定理前提。

本批推进的是固定初始矩阵标记的原实际似然质量。原目标四阶张量仍含移动矩阵

\[
H_C(z)=\operatorname{Cov}_h(s)
-\widetilde{\operatorname{Cov}}_{\Lambda\setminus C,h}(s)
-2d_C(z)d_C(z)^T.
\]

FCM 没有证明该矩阵在原 \(\Pi_0\)、原 \(\mathfrak Z_{C,D}\) 下由初始 \(B_C\) 统一控制。因此以下缺口仍在：

- 连通三维逼近中 \(n_*\) 增长时，一个统一正时间上的原质量或质量—旋度估计。
- 完整异质原高斯来源和原速率下的相应统一支付。
- 从固定初始标记到实际移动 Hessian 的原相对四阶上界。
- 原题要求的完整非高斯共形标度极限及其全部条件。

独审末段提及尚未支付的 complete-record/fixed-R transfer，按作者已全文接收且审者明确确认的范围，只指 FCM 尚未新增上述固定标记到目标实际移动张量统一上界的传递。它不撤销此前已证明的完整 fixed-R passage 或原相对下界，也不把已付结果重新列成缺口。

第 38 批的十四 unit 平等只读调查继续作为已记录的调查范围；后续新提交或树元数据不自动成为同行证明阅读。本批只新增本 unit 的文件并更新三份导航，保护其余 652 个旧非导航 blob、其他十三个 unit 及共享内容。提交采用届时最新远端父树、非强制预期父检查及全部变更的远端逐字读回；本批收据只在真实成功后另记。
