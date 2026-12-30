# 第二十五批：原电流三阶矩、临界过限与实际 Gram 的非对角费用

Unit **Ising 3.3.9**。研究日期：2026-10-12 UTC。本批接续已发布的 [第二十四批](batch-24.md)，其实际提交为 [4df1a13a71a6d8f7d496d51d2186f4be167560b3](https://github.com/TheorySwampland/ising-model/commit/4df1a13a71a6d8f7d496d51d2186f4be167560b3)。只在原 unit 目录内新增证明、审票、实际作者接收和来源记录；其他 unit 和共享文件保持只读。

## 1. 本批结果与原目标的距离

**本批完成原适配电流根分量的普遍第三矩上界 14，并将它准确传到原三维临界无限自由态的所有实 Gaussian 尺度。原分量质量的平方现具有一致可积性及一致空间截断；已存在的三种电流分量测度联合极限可传一、二阶混合矩。**

另一条支路在同一个 actual Gaussian 输出、原 current/Gram 权重下完成一个有限图正时间估计：将全迹中的删域外单点费用吸收后，剩余充分费用为非对角关联平方和。它给增长的完全图类以图大小和有限同耦合无关的原 Gram 质量上界，并在指定高温子族支付原 mass–curl 符号。原三维 Gaussian 源下，该费用的一致界没有由现有读源得到；本批给出精确等价的未付 bubble 上界，并证明删掉单点项并不改变该原态费用的渐近阶。

四个数学单元 QTM、CTP、OGM、SFA 均已完成各自指定完整审读及实际数学作者全文接收。QTM、OGM、SFA 的审读是非作者、非盲审读；CTP 的审者同时是其有限前提 QTM 的作者，准确角色为**非盲依赖作者、CTP 新应用形成的非贡献者审读**。这四张按对象区分的票不是四条彼此无依赖的证明链。

**原题仍 OPEN，未被证明也未被否定。** 原题要求的是固定临界三维最近邻 Ising 自由态、一个固定常数 c>0 和一个固定纯幂指数 Delta_sigma in (1/2,1)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部正实 a downarrow0、无需子序列地在 S' 中收敛，并且所有实 Schwartz 混合矩收敛到同一个实非 Gaussian 场；该场还须满足完整 scalar OS（包括聚类）、分离点光滑 kernels、规范纯幂二点函数与所有有限定义域 Möbius/SCT 协变。当前正 Gaussian 是研究探针；正电流测度也不是这个 signed spin field。[原题](../input/problem.md) 的任何量词都没有被缩减。

| 已完成的对象 | 本批新增控制 | 没有因此得到 |
| --- | --- | --- |
| 有限原 Q_k 的完整 sourced-plus-vacuum 分量 C | E S(C)^3<=14；低于三阶的统一尾界 | 第三矩本身 UI、第四阶或全阶定理、小正参数指数矩 |
| 原临界 Gaussian 源的 Q_{R,k} 与 Q_R | 相同 14 的固定源无限体积过限，所有实 R；同记录 S subset T subset C | 变成四源碰撞法、FK 法或 Gram 倾斜法 |
| 原 pair 法的分量测度 | 二阶质量 UI、平方空间误差 O(M^{-1/3})；已有联合极限的一、二阶混合矩 | 全实尺度唯一极限或原自旋场的全部 Schwartz 矩 |
| 有限原实际 Gram 平均 L(t) | 在 rho<=1、S_off<=K 下 t<=1/16 的一致上界 | 原三维尺度一致 S_off、一般图绝对上界、moving tensor 支付 |
| 原三维确定性 S_off(R) | 与 R^3B_R/lambda_R^2 的双向比较；全迹比值趋一 | S_off 实际发散、有界，或真正 joint-L 反例 |

## 2. QTM：不借一般高阶单调性的普遍第三矩

完整证明、唯一指定审票及实际作者接收分别为 [QTM 主稿](../work/weighted-current-third-moment.md)、[QTM 审票](../work/weighted-current-third-moment-review.md)、[QTM 接收](../work/weighted-current-third-moment-acceptance.md)；原始 [作者 freeze](../input/weighted-current-third-moment-author-freeze.json) 按原字节保留。

### 2.1 概率、适配和根

模型是任意有限、零场、自由边界、有限非负耦合 Ising 图，完整非负源 w 保留。设
\[
 G_{ij}=\langle\sigma_i\sigma_j\rangle,\quad F=Gw,\quad
 A=\sqrt QG\sqrt Q,\quad q_iF_i\le w_i,\quad \|A\|_{\rm op}\le1.
\]
q_i=0 只表示无该观察率，不删除物理源。F_i=0 的观察块不凭 0<=0 自动满足谱约束，后者仍明列。

每个 F_k>0 的物理根使用原端点分布 w_xG_{kx}/F_k，再抽一条源为 x triangle k 的 current 与独立原 vacuum current；C 是其完整 positive-union marked component，内部整数计数和跨边零计数保留。x=k 时只抵消奇源，物理根不消失。第三矩定理允许 q_k=0；不以 sqrt(q_k)F_k 作这一根法的分母。

令
\[
 S(C)=\sum_{i\in C}q_i,\qquad
 f_i=\sqrt{q_i}F_i,\qquad v_i=\sqrt{q_i}G_{ki},\qquad
 \Theta_k=v^{\mathsf T}A^2f.
\]
这里 v 对根是不加权的。由 Af<=f、A^2f<=f 和 v^Tf<=F_k 得 Theta_k<=F_k。原结果是
\[
 \boxed{E_{Q_k}S(C)^3\le14\,\Theta_k/F_k\le14.}
 \tag{25.1}
\]
常数没有用图大小、sum q、最小原端点概率或最小 F 的下界。

### 2.2 关键新增步骤

证明从已有精确实场分量比值出发，保留原 current 法，而不是对另一个归一化法证明矩。记 B_C=A-Cov_{deleted}(0) 的零延拓差。它对称、逐元素非负，**并不假定 PSD**。在零场其 trace 恰为 S(C)。

所需删域四阶差只取重复针的特殊形式：
\[
 D(a,b,j,j)=2(A_{aj}A_{bj}-\bar A_{aj}\bar A_{bj})\ge0.
 \tag{25.2}
\]
这由固定自旋平方和普通二点 GKS 直接得到，不调用一般四阶耦合单调性。配合 root covariance identity 的两次 Laplacian、重复六针恒等式与固定匹配的四阶上界，右侧的四类收缩费用分别为 16、16、8、16，总和 56；左侧保留的三次质量系数为四。

主稿还得到更强的五项非负预算：
\[
 E_{Q_k}\left[
 S^3+4S\tau_C+4\operatorname{tr}B_C^3
       +\frac S2 T_C+2U_C
 \right]\le14\,\Theta_k/F_k.
 \tag{25.3}
\]
其中 tau_C=tr(B_C^2)，T_C 与 U_C 是主稿在 QTM13 前明确定义的重复四针差收缩；其非负性按 entrywise 乘积判断。这个有限增强式不在 CTP 中被擅自搬到无限张量求和。

原一、二矩上界 1、2 保留 DG/RP/CR 归属；新第三矩给
\[
 E[S^2{\bf1}_{S>K}]\le14/K,\qquad
 E[S^p{\bf1}_{S>K}]\le14K^{p-3}\quad(0<p<3).
 \tag{25.4}
\]
这是真正的低阶 UI。前批 WPT 的固定耦合路径 S_N=>Exp(1) 同时说明最佳普遍第三矩常数至少为 6；本批的 14 没有最优性声明。WPT 的小于一参数必要门槛仍在，一般小参数指数矩上界尚未建立。

QTM 不依赖 CJN 的一般高阶 Ursell 单调性。并行后继全阶探索中尚未支付的来源不进入本结果；也没有把一个有限 repeated-pin 恒等式推广为所有更高混合标签的符号定理。

## 3. CTP：原三维无限态、全实尺度与平方截断

完整链为 [CTP 主稿](../work/critical-current-third-moment-passage.md)、[完整应用审票](../work/critical-current-third-moment-passage-review.md)、[实际作者接收](../work/critical-current-third-moment-passage-acceptance.md)、[作者 freeze](../input/critical-current-third-moment-passage-author-freeze.json)。

### 3.1 同一原率通过有限外盒

对原临界自由态的两点函数 G_c，固定每个实际实 R>=1：
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 F_R=G_cw_R,\quad\lambda_R=F_R(0),\quad
 q_R=w_R/\lambda_R,\quad V_R=w_R^{\mathsf T}G_cw_R.
\]
有限 H 只限制 w_R、q_R，**分母保持无限态 lambda_R**。正 Gaussian、有限 GKS 和势最大值 F_R<=lambda_R 给 F_{R,H}>0、q_RF_{R,H}<=w_R；加权 Schur 支付有限谱条件。每盒在其自己的原根法下应用 QTM。

固定 R,k 后，FE 的完整 colored integer-record 收敛与 ID 的可和端点权重给实际记录 TV；原分母 F_{R,H}(k)->F_R(k)>0。质量有固定尺度的确定上界 sum_xw_R(x)/lambda_R<infinity，所以同一个集合函数的前三次幂可直接通过 TV；该确定上界不必对 R 一致。

原两端点法的边缘分解为
\[
 \frac{w_R(k)F_R(k)}{V_R}\,
 \frac{w_R(a)G_c(k,a)}{F_R(k)}
 =\frac{w_R(k)w_R(a)G_c(k,a)}{V_R}.
\]
正混合保留原端点权、原 source-plus-vacuum kernel 及同一常数，故
\[
 \sup_{R\ge1,\ k\in\mathbb Z^3}
 E_{\mathcal Q_{R,k}}M_R(C)^3\le14,\qquad
 \sup_{R\ge1}E_{\mathcal Q_R}M_R(C)^3\le14,
 \quad M_R(C)=\sum_{x\in C}q_R(x).
 \tag{25.5}
\]
没有取 SQ 子序列，没有假设体积阈值对尺度或遥远根一致。

### 3.2 同记录三种分量与空间误差

完整两色记录给第一 current 的 odd/native marked component S、第一 current 的 positive marked component T 与 union C 的实际联合耦合，S subset T subset C。它只给集合和非负质量的支配，不识别三种边缘 law。

CT 的原 pair-law 空间包含界是
\[
 \mathcal Q_R(C\not\subset Q_{MR})\le C_{\rm CT}/M
 \quad(R\ge R_0,\ M\ge4).
\]
其有限前身的左侧有 V_{R,H}/V_R，CTP 在固定 R,M 下先传这个分母，再得上述原无限概率；不把它推广成任意根的位置界。

对 E 属于 S,T,C，Hölder 将 (25.5) 与同一 escape 事件组合为
\[
 E_{\mathcal Q_R}
 [M_R(E)^p{\bf1}_{C\not\subset Q_{MR}}]
 \le14^{p/3}(C_{\rm CT}/M)^{1-p/3},
 \qquad0<p<3.
 \tag{25.6}
\]
p=2 给 O(M^{-1/3})。无需质量和逃逸独立，native 中也不另添 vacuum。

设 mu_R^E=sum_{x in E}q_R(x)delta_{x/R}。对有界 Borel f，在 cube 外截断的积分平方误差至多
\[
 \|f\|_\infty^2\,14^{2/3}(C_{\rm CT}/M)^{1/3}.
 \tag{25.7}
\]
两个有界测试的乘积期望误差至多该式中的常数乘 2||f||||g||。这一步是逐样本不等式，不要求 cube 边界零质量。

若同一原实验的 (mu_R^S,mu_R^T,mu_R^C) 已沿某序列有联合 narrow 分布极限，则所有 bounded continuous 测试的一阶、二阶混合期望收敛。真正支付不有界二次测试的是其 L^{3/2} 一致界，而非弱收敛本身。vague 版本用连续空间 cutoff 和相同尾界；旧空间/一阶界本来也已给正测度 laws 的标准 narrow 紧性，紧性不计为本批新机制，更不等于唯一极限。

## 4. OGM：原共同输出中的非对角费用支付

完整链为 [OGM 主稿](../work/off-diagonal-gram-mass-payment.md)、[完整指定审票](../work/off-diagonal-gram-mass-payment-review.md)、[实际作者接收](../work/off-diagonal-gram-mass-payment-acceptance.md)、[作者 freeze](../input/off-diagonal-gram-mass-payment-author-freeze.json)。AC/GL/MC/FCM 的实际密度、generator、Poincare、mass–curl balances 与投影均保留原归属。

### 4.1 固定 pair 的归一化没有替换原平均

有限模型令 rho=||A||_op<=1、S_off=sum_{i!=j}A_{ij}^2。在原活跃根及原 initial Gram prior Pi_0 下，两个 complete components C,D 共用同一个真实 Gaussian 输出。令 R_C 为原/删域配分函数的准确比值，N_CD=E_{P_t}R_C^2R_D^2。真实密度保留
\[
 N_{CD}(t)=e^{-t(M_C+M_D)}
 \int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
 \tag{25.8}
\]
重叠质量算两次；两个删域 priors 是各自 induced-complement free laws，不是完整 prior 的边缘。证明过程中归一化 nu_CD 只作固定 pair 的解析工具，每次回到原平均都恢复 N_CD 与 Pi_0。

DSS 的任意实场 covariance 上界、FKG 非负和零场删域 GKS 给 pair-law 的强凸常数 t^{-1}-4rho，故 scalar Poincare 系数为 t/(1-4trho)。差 B_C 从来不被假设 PSD。

### 4.2 删域外单点费用被吸收

记 d_C=m-m_C。在未删除的观察坐标，固定自旋平方让 own-coordinate 方差差恰好相消：
\[
 \partial_i(d_C)_i=-(m_i+(m_C)_i)(d_C)_i,\qquad
 |\partial_i(d_C)_i|^2\le4q_i(d_C)_i^2\quad(i\notin C).
 \tag{25.9}
\]
删除集内保留 q_i^2，删域外则在 8trho<1 下由同一 pair-law 的 Poincare 吸收到左侧；其余 i!=j 项才组成 S_off。结果为
\[
 E_{\nu_{CD,t}}\|d_C\|^2
 \le a_tM_C+b_t\mathcal S_{\rm off},\quad
 a_t=\frac{t\rho}{1-4t\rho},\quad
 b_t=\frac{t}{1-8t\rho}.
 \tag{25.10}
\]
未用 signed score 的逐项正号，也未藏入 sum_iq_i^2。

原实际时间漂移给
\[
 (\log N_{CD})'
 \le-\frac{1-7t\rho}{1-4t\rho}(M_C+M_D)
       +\frac{6t}{1-8t\rho}\mathcal S_{\rm off}.
\]
积分到严格 8trho<1 的范围，令
\[
 \Phi_\rho(t)=\frac3{32\rho^2}
 [-8\rho t-\log(1-8\rho t)],\qquad
 \Psi_\rho(t)=\frac{7t}4+\frac3{16\rho}\log(1-4\rho t)>0.
\]
恢复原 Pi_0 得
\[
 \boxed{\quad
 \mathcal L(t)=E_{\Pi_0}N_{CD}(t)
 \le e^{\Phi_\rho(t)\mathcal S_{\rm off}}
       E_{\Pi_0}e^{-\Psi_\rho(t)(M_C+M_D)}
 \le e^{\Phi_\rho(t)\mathcal S_{\rm off}} .
 \quad}
 \tag{25.11}
\]
退化无 active root 的原始零通道不作虚假归一化。非平凡模型 rho>0；零时刻由有限实验连续性处理。

若类中 S_off<=K，则所有 0<=t<=1/16 有
\[
 \mathcal L(t)\le
 \exp\left\{\frac{3K}{32}(\log2-\tfrac12)\right\}.
 \tag{25.12}
\]
这里明确依赖 K；没有宣称一般有限图的绝对常数。

### 4.3 原 mass–curl 条件与增长完全图

将新 self-score payment 代入旧 FCM 精确 balances 和完全对称投影，得到
\[
 \mathcal R_{\rm curl}
 \le-(1-4a_t)\mathcal M+8b_t\mathcal S_{\rm off}\mathcal L.
\]
原 root containment 给 M>=2q_*L，其中 q_* 是该有限实验真实最小 active rate。因此
\[
 4t\mathcal S_{\rm off}(1-4t\rho)
 \le q_*(1-8t\rho)^2,\quad8t\rho<1
 \tag{25.13}
\]
支付原 MC9 sign，并给 L(t)<=exp(-q_*t/2)。有限 q_*>0 不变成完整 Gaussian observation 的统一 rate floor。

对每个 K_n、所有有限同耦合 J>=0 和均匀正源，**始终使用同一有限模型的原处方** q=1/F_n，其中 F_n=1+(n-1)g_n。rho=1 且
\[
 \mathcal S_{\rm off}=\frac n{n-1}(1-q)^2\le2.
\]
于是全部 n,J 在 t<=1/16 有同一个 (25.12) 常数。若 J=beta/(n-1)、0<beta<=1/2，原 high-temperature path estimate 给 q>=1-beta、S_off<=2beta^2<=1/2，使 (25.13) 在整段成立并有
\[
 \mathcal L_{n,\beta}(t)\le e^{-t/4}\le1.
 \tag{25.14}
\]
同一族中 sum q 与 tr(A^2) 均随 n 发散，因此新增吸收在增长的单个连通块上确有作用。完全图的原率、对称相关恒等式和 path 方法归先行 MF；新增的是它们在此原实际 Gram 与 MC 接口的应用。

固定耦合长路径则使 S_off 发散，同时旧 GL 森林定理仍给原 L<=1。故该费用仅为充分条件，失效不是 joint 反例。前批 KH/APM 的逐 pair 放大也保留原范围；正概率的稀有单项不能代替整个原平均。

## 5. SFA：原三维源需要哪一个真正的新估计

完整链为 [SFA 主稿](../work/original-gaussian-off-diagonal-fee-audit.md)、[完整审票](../work/original-gaussian-off-diagonal-fee-audit-review.md)、[实际作者接收](../work/original-gaussian-off-diagonal-fee-audit-acceptance.md)、[作者 freeze](../input/original-gaussian-off-diagonal-fee-audit-author-freeze.json)。这是原态确定性费用审计，不构造新的无限观测法。

对 §3 的原 lambda_R 与 q_R，定义 B_R=sum_xw_R(x)G_c(x)^2（含 onsite 一）。Gaussian completing-square 的精确位移和给
\[
 \mathcal S_R
 =\lambda_R^{-2}\sum_{z\ne0}
 e^{-|z|_2^2/(4R^2)}\Theta_R(z/2)G_c(z)^2,\qquad
 \Theta_R(a)\asymp R^3
\]
对任意实中心、实 R>=1 一致。原正谱宽度比较 B_R<=B_{gamma R}<=gamma^3B_R 与固定正相邻耦合给 B_R asymp B_R-1，故
\[
 \boxed{\quad
 \mathcal S_R\asymp R^3B_R/\lambda_R^2,\qquad
 \sup_{R\ge1}\mathcal S_R<\infty
 \iff B_R\le C\lambda_R^2/R^3\ \text{对所有实 }R\ge1 .
 \quad}
 \tag{25.15}
\]
Poisson 和 Gaussian 宽度比较归 BQC，已有 common-scale convolution 归 NB。普通 Cauchy–Schwarz 只给反向比值下界，不能用来证明这里的上界。

原关键 bubble 已知发散，因而
\[
 \operatorname{tr}(A_R^2)=\mathcal S_R+
       \frac{\sum_xw_R(x)^2}{\lambda_R^2},\qquad
 \frac{\operatorname{tr}(A_R^2)}{\mathcal S_R}\longrightarrow1.
 \tag{25.16}
\]
所以删 onsite 在完全图上有用，却不能单凭此步改变原三维这项确定性费用的渐近阶。这句话不判断 S_R 实际发散或有界。

完整已读 baseline/strict-refinement 与原 IR 输入给 lambda_R asymp chi_floor(R)、lambda_R/R^{4/3}->infinity、B_{sqrt2R}<=CR，故只有
\[
 \mathcal S_R\le CR^4/\lambda_R^2=o(R^{4/3}).
\]
BQC 的 B_R/lambda_R->0 另给 o(R^3/lambda_R)。明确 NB12 common H/SQ envelope 下只得到 O(1+log R)；这些上界均不足以在固定正观察时间支付 (25.12) 的尺度一致常数。

若未付的 (25.15) 上界将来成立，它还必然推出 lambda_R/R^{3/2}->infinity；primary 的 Gaussian bubble 下界 B_R>=c sqrt(log R) 会给必要的 lambda_R>=cR^{3/2}(log R)^{1/4}。这些仅是未付假设的后果，绝不是本批新的无条件 susceptibility 定理。primary 中“若 eta 存在则 eta<=1/2”的条件不能去掉。

## 6. Native 路线的具体未付量

[冻结的 native 短距来源候选](../input/peer-native-short-range-candidate-93a401.md) 只作为后继问题 intake 保存，**没有本批完整非作者审票或采用票**。Root 已全文读它及所需 NSR 原链；不把作者候选中的条件自动记为已付定理。

该路线保留原 native S 的同一质量/空间事件与随机分母，目标为
\[
 D_R(S)=\frac{R^3}{\lambda_R|S|^2}
 \sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y).
 \tag{25.17}
\]
求和有序、含 onsite，随机 |S|^{-2} 位于期望内。候选的未付输入是该量在 NSR 原事件上的期望具有尺度一致上界。它若被严格支付，才可能把已有原 native 质量分位提升成固定正容量/第四幅度。

本批三阶正质量上尾和二阶空间截断不支付这个逆质量近距能量。不能把 native 换成更大的 union 后凭集合包含控制其比值，也不能用平均大小的平方替代随机分母。后继将直接研究这个原法随机量，或寻找原 Gram 权下能保留局部 covariance change 的费用控制，避免继续复写已经不足的确定性上包络。

## 7. 来源、审读与原仓库接续

本批沿用首次只读全 unit 巡检及其后连续来源记录，各 unit 地位相同。结构复查固定 main 从早期 98f37b05873e97ff457be2a0fc96af92c1b45ddc 更新到 33001d7c06465afb1673ad18b630f437c10499d0。后者相对前批实际提交有 11 commits、273 个返回 changed paths，低于 compare 的 300-file 上限；此为结构/标题证据，不是对全部正文的语义阅读。14 个 research unit 的 tree 和 root 共享项均核对；本 unit tree 仍为 2f9b13357ab2f3c8d3ad6e410cb9b2494d54fe1d。发布若遇更新，实际父提交和所有 sibling 保持另由最终收据记录。

核心固定来源和本人读深分别保留在每份主稿、审票、freeze 及 [本批 source ledger](../input/source-25.json)。要点包括：

- Root 已全文读 FE215、ID260，CT 只读包含 CT1–9 的 1–145；没有声称 CT 后半平面 proof 或 FE/ID/CT 各自旧审票全部新读。
- NSR 当前 main499、完整 review420、scope100、source175 与 OE240 由 root 本批实际全文读；旧 NSR raw freeze 曾无法取回，其历史反向恢复不由 root 伪称亲验。NSR 的既有正概率 native 分位保留原范围。
- OGM 的 AC v2/完整审票/实际接收、FCM main/完整审票/实际接收及 GL/MC 直接证明已按具名范围实际读。Root 没有新全文读 MF、NR；OGM 作者及指定审者分别全文读它们并限定采用范围。
- SFA 的 baseline、strict refinement、BQC main 与最终 review、NB main、own IR/intake/magnetic-scale 均由作者和 root 审者各自全文读。未定位的 BQC standalone author acceptance 不补造；NB 完整审票和全部 H/SQ 祖先未新全文读，因此显示 envelope 仍作为精确条件。
- Primary DSS Corollary 1.3、ADC Theorem 5.6 声明范围与 Duminil-Copin–Panis 的相关 setup、Theorems 1.3/1.5/1.8 和 Remark 1.9 按实际打开的段落记录。没有声称本次全文审完全部 primary papers；原 IR 输入使用已有、实际全文读的修正推导。
- [QTM 冻结后的 DL 增量](../input/weighted-current-third-moment-postfreeze-dl-intake.md) 记录新 peer 六阶删除预算：其原 ratio、四次场 jet 和重复标签与 QTM 确有交叠，但被控量是完整 variance/fourth-deficit deletion loss，而非原适配根的第三 occupation 矩。具名记录者全文读 DL 主稿440与报告129，DL审票548仅为metadata；root全文读该74LF intake，没有把其来源读取转记为本人的DL全文读取，也不新增采用票。
- [OGM/SFA 冻结后的叶观测与 weighted-root 来源记录](../input/post-ogm-leaf-weighted-kernel-intake.md) 保存 LSN、LME 和 WRDK 的具体合同。LSN 支付一个指定叶分量的实际 Gaussian 加权范数；LME 否定按原初单个零矩阵元控制 moving 元素；WRDK 给原事件及指定场 Laplace 权下删域核正性的障碍。它们没有支付一般原 Pi_0 的完整 Gram 平均。具名记录者的全文来源、审票、接收及反向映射核验范围逐项列在 intake；root 全文读最终106LF intake，没有新全文读其全部原件或亲验其反向映射。首次接触发生在 OGM/SFA 冻结后；这不判断不同 unit 的实际形成先后或优先权。

所有新采用来自解析证明。此批 root 未运行数学程序；各作者、审者的实际执行记录分别保留，行政 hash/文本处理不是数学验证。没有凭数值指数、有限扫描或来源标题支付一个原三维前提。

## 8. 下一研究批次

自然接续现在有两个具体方向：在有限原 Q_k 下检验更高矩是否能由重复针结构支付，所需一般高阶符号不可默认；以及直接控制原 native 的 (25.17) 或原 Pi_0 下的局部相关变化费用。高阶若闭合，将另经完整冻结、审读和作者接收，不把未冻结计算包装为本批结果。

原先 SOR/TPA/TPS 的同源网络路线、WPT 的指数门槛、KH/APM 的实际逐 pair 障碍及其他 unit 的有效成果均保持各自假设和归属。新的正向有限支付不撤销旧反例，旧不足也不否定完整原题。下一步选择按能否补上原三维缺口判断，不以 unit 名称或审票数量排名。
