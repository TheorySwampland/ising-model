# 原孔三 pin 四源稿 v2：非贡献者完整独立审查

Unit：Ising **3.3.7**，batch **013**。日期：2026-10-12 UTC。审查者：**/root/hole_geometry013**。作者：**/root/four_source013**。

**结论：PASS，严格对应下列 v2 冻结对象。** 已全文读取并独立重建正文全部十节、定理 AF1–AF7、公式 AF1–AF40、单 pin 解析反例及作者 handoff。v1 有一项必须修正的除法定义域遗漏，作者已自行修为 v2，审者核实唯一主稿补丁并全文复审最终版本。不能将本批记录成“零必修”，也不能把本票自动移至其他字节版本。

这是一组原三维临界最近邻自由 Ising 态中的精确有限 pin 恒等式，以及在明确 H2 包络下的尺度比较。它没有证明原量 \(\liminf_{a\downarrow0}\mathfrak E_a>0\)。本票另核对 root 提出的已审 BS 第 7 节定理 BS4 与 AF17 的组合：在 H2 加 Gaussian bulk 法则极限分支，\(\mathcal K_a\to0\) 且 \(\mathfrak E_a\to0\)。这个组合不补出其前提、不构造场极限，也不给旧 BS 增发独立审票。**完整原题仍 OPEN。**

## 1. 最终对象、修订历史与审查独立性

路径均相对本 unit。普通 blob 采用原始字节的
\(\operatorname{SHA1}(\text{“blob ”}\Vert\text{十进制字节数}\Vert\mathrm{NUL}\Vert b)\)，没有写 Git 对象。

| 最终 v2 对象 | Bytes | LF | CR | SHA256 | 普通 blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/aperture-four-source.md | 33454 | 562 | 0 | 3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2 | 68b3d2b25ca79d05ca621799108ea1ebcde2562a |
| msg/aperture-four-source.md | 12785 | 144 | 0 | 03095bca829fe3df6b4903de294eacaddfc577f2e3224606fe0f74010489c18a | bccb071dff9c8f2db9ecb2dd5d0994d1250485a2 |

审者先全文读 v1：主稿 33442 B / 562 LF / 0 CR，SHA256 为 6f9611954a9771d23222903925283d85f32ab8feb765515f1c524c4e43556bdb，blob 为 2e1dc4b2689b28671d6bd1063194b88535b51058；handoff 10936 B / 122 LF / 0 CR，SHA256 为 791a259e8ebe7205269e998c4707114a0fc71c456e1ef4b86699a2b4e254a660，blob 为 8b79a9bce458cdb248959cae65a926ab36793488。

**唯一必修。** 定理 AF5 对任意 \(d_1,d_2,d_3\) 成立，但 v1 的 AF34 只要求三者支撑不交。任一 \(d_r=0\) 时，所写除法下界为 \(0/0\)。审者具体报给 root 和作者，未替作者修改证明。v2 将 AF34 前条件句从“若三个 \(d_r\) 的格点支撑互不相交”改为“若三个 \(d_r\) 均非零且其格点支撑互不相交”。于是分母至少为 \(\prod_r\|d_r\|_2^2>0\)。任一零探针时 AF32 两边仍同为零，定理 AF5 的原范围保留。

独立字节核验显示：新条件句出现恰一次，旧条件句出现零次；将该句逆向恢复后，主稿的 bytes/LF/CR/SHA256/blob 五项精确还原上述 v1。故主稿没有其他隐藏差分。v2 handoff 第 8 节如实记录这一项必修、两版身份与精确补丁。随后最终主稿按 LF1–281、282–562 重读；handoff 在一次合并输出截断后，单独完整读取 144 LF。

审者未参与 AF 候选、Gram、四源比较、Gaussian 观测或余项证明的形成。此前本审者形成了另一个 HG 分支，已冻结并交给其他非贡献者审查；它不是 AF 的前提，本票不采用也不认证 HG。对 AF34 的边界反馈属于独立审查反馈。第 10 节的 BS 组合由 root 提出，审者独立核验后单列，未归入 AF 作者形成。

## 2. 模型、条件核和假设边界：AF1–AF5

全部对象都在题面原态 \(\mu_{\beta_c}^{\mathrm f}\) 上，最近邻耦合、零场和固定归一化不变。\(K\) 是事前确定的有限 retained pin 集；AF3 对应孔为 \(P\setminus K\)。特别，三个 retained pin 并非“三个小孔”。一般 \(U\) 是上半空间实、奇、有界 cylinder，故 \(EU=0\)；有限线性 bulk 源是后续尺度结果的特例。

对有限 \(K\)，有限能量给全部 \(2^{|K|}\) 模式正概率。若 \(v^{\mathsf T}Cv=0\)，则 \(v^{\mathsf T}X\) 在全部模式为零，逐个翻转坐标即得 \(v=0\)。因此 \(C\) 正定，\(b=C^{-1}g\) 有定义。正交关系
\[
 E(U-b^{\mathsf T}X)X=g-Cb=0
\]
及 \(N_K=E(R_K\mid X)\) 都是实际加权 \(L^2(\mu)\) 投影。

本次采用同一会话中已全文读过的 [AP 正文](aperture-response.md) 与其[完整非贡献者审查](review-aperture-response.md)：原无限条件核、反射后的全平面条件独立和真实孔预测损失恒等式已经支付。具体由
\[
 \mathcal C_P(U,U)=E(U\,\theta U)
 =\|E(U\mid \tau_P)\|_2^2
\]
及条件投影给
\(\mathcal C_P-\mathcal C_{P\setminus K}=\|M_K\|_2^2\)。
再从 \(M_K\) 中减去其在线性 span\(\{X_i\}\) 上的正交投影，得到 AF3。没有从任意 Gibbs 态的形式 DLR 直接声称无限两半独立。

AF1–AF3、AF6–AF10、AF20–AF40 的有限恒等式不需要 H2。尺度部分 AF11–AF19 使用的是明确假设的二点上包络 AF4，而非已证明三维指数存在。源 AF5 在每个固定实 \(a>0\) 上有有限支撑，且与整个平面有固定正物理距离；因此本文需要的有限求和和有界性均成立。第 10 节组合使用更强的完整 H2 协方差收敛，不能以 AF4 的上包络代替。

## 3. 实际八模式 Gram 和接触项：AF6–AF10

三个 pin 的翻转对称边缘法由四个偶字符 \(1,X_1X_2,X_1X_3,X_2X_3\) 完全确定。逐字符 Fourier 反演给
\[
 8\mu(X=\eta)=1+\rho_{12}\eta_1\eta_2+
 \rho_{13}\eta_1\eta_3+\rho_{23}\eta_2\eta_3.
\]
对带 \(U\) 的有号模式测度，只保留三个一次字符与三次字符，故 AF8 的条件均值分子为 \(\sum g_i\eta_i+m\eta_1\eta_2\eta_3\)，分母恰是上述实际正权重。没有公平产品法替换。

奇函数空间维数为四。令 \(q=E(XX_1X_2X_3)\)，它的坐标顺序确为 \((\rho_{23},\rho_{13},\rho_{12})\)。\(q^{\mathsf T}C^{-1}X\) 是三次字符的一次线性投影，故
\[
 H=X_1X_2X_3-q^{\mathsf T}C^{-1}X,\qquad
 EH^2=1-q^{\mathsf T}C^{-1}q=v.
\]
若 \(v=0\)，四个 Boolean 奇字符在全部八模式上出现线性关系，与全支撑及其线性独立矛盾。因此 \(v>0\)。\(N_K\) 是这个四维奇空间中与三个一次字符正交的向量，必为 \(\alpha H\)。

又因 \(ER_KX_i=0\)，
\[
 E(R_KH)=E(R_KX_1X_2X_3)=\Gamma_R,\qquad
 \alpha=\Gamma_R/v,\qquad \|N_K\|_2^2=\Gamma_R^2/v.
\]
把 \(m=EUX_1X_2X_3\) 代入，
\[
 \Gamma_R=m-b^{\mathsf T}q,\quad
 \Gamma=m-g^{\mathsf T}q,\quad
 \Gamma_R-\Gamma=b^{\mathsf T}(C-I)q.
\]
第 \(\ell\) 个坐标的两个非对角项均为 \(\rho_{\ell j}\rho_{\ell m}\)，产生 AF7 的因子二。\(b\) 无须逐坐标非负，\(\Gamma_R\) 无须继承原 raw cumulant 的符号。

重复指标也独立展开核查：\(X_i^2=1\) 使四阶矩项 \(E(R_KX_j)\) 与配对项 \(E(R_KX_j)EX_i^2\) 正好抵消，余下
\[
 \kappa(R_K,X_i,X_i,X_j)
 =-2E(R_KX_i)E(X_iX_j)=0.
\]
包括 \(i=j\) 的三次重复。将 \(R_K\) 换回 \(U\)，分别得到 \(-2g_iC_{ij}\) 和 \(-2g_i\)，吻合 AF10。这个结论只消除同一物理自旋的重复标签，不能处理不同点在宏观上靠近的奇性。

## 4. 屏蔽和空间平均的全部尺度：AF11–AF19

\(\|C-I\|_1\le2\rho<1\) 给 Neumann 逆界；对称性同时给 \(\lambda_{\min}(C)\ge1-2\rho\)。于是
\[
 0\le q^{\mathsf T}C^{-1}q\le\frac{3\rho^2}{1-2\rho},\qquad
 |\Gamma_R-\Gamma|\le2\rho^2\|b\|_1
 \le\frac{2\rho^2\|g\|_1}{1-2\rho}.
\]
这验证 AF11 的三个界。靠近 \(\rho=1/2\) 时写出的粗下界可能为负，但实际 \(v>0\) 已另证；主稿只在小网格 \(v\ge1/2\) 时使用倒数。

三个 pin 的物理位置属于固定紧集并两两至少相距 \(\delta\)，因此原二点包络给 \(\rho_a=O(a^{2\Delta})\)。每个 pin 到 bulk 支撑也有固定正距离；每个相关为 \(O(a^{2\Delta})\)，而源绝对系数和为 \(O(a^{-\Delta})\)。故
\[
 \|g_a\|_1=O(a^\Delta),\quad
 \varepsilon_a:=\Gamma_{R,a}-\Gamma_a=O(a^{5\Delta}),\quad
 1-v_a=O(a^{4\Delta}).
\]
有限自由盒四源公式先取固定源极限后，连接概率上界一给
\[
 |\Gamma_a|\le
 2G(z_{a,2},z_{a,3})\sum_x|ca^{3-\Delta}f(ax)|G(x,z_{a,1})
 =O(a^{3\Delta}).
\]
signed \(f\) 已通过绝对系数支付。全部常数对给定分离紧集内的三元组一致。

能量差精确拆为
\[
 \frac{(\Gamma_a+\varepsilon_a)^2-\Gamma_a^2}{v_a}
 +\Gamma_a^2(v_a^{-1}-1).
\]
交叉项是 \(O(a^{8\Delta})\)，其余平方项及 Gram 校正至多 \(O(a^{10\Delta})\)。因此未归一化误差 \(O(a^{8\Delta})\)，除以 \(a^{6\Delta}\) 后为 AF14 的 \(O(a^{2\Delta})\)。全实网格与一致三元组量词均保留。

AF15–AF19 要求固定非零非负 \(f,h_1,h_2,h_3\)，三个平面支撑有固定正距离。于是
\[
 k_a=-a^{-3\Delta}\Gamma_a\in[0,B],\qquad
 W_a=a^6\sum w_a\longrightarrow W=\prod_r\int h_r>0.
\]
由四点多线性，三个平面系数给 \(c^3a^{6-3\Delta}\)，再乘原单三元组累积量的 \(a^{3\Delta}\)，故
\[
 \mathcal K_a=c^3a^6\sum w_ak_a.
\]
另一方面逐三元组的 AF14 乘 AF16 的权重，得到
\(\mathfrak E_a=a^6\sum w_ak_a^2+O(a^{2\Delta})\)；
误差乘的是 \(W_a=O(1)\)，没有额外 \(a^{-6}\)。

设 \(Q_a=a^6\sum w_ak_a\)，\(S_a=a^6\sum w_ak_a^2\)。加权 Cauchy–Schwarz 和点态 \(k_a^2\le Bk_a\) 分别给
\[
 Q_a^2\le W_a S_a,\qquad S_a\le BQ_a.
\]
代入即是 AF17，两侧 \(c^6,c^3\) 因子正确。

正 liminf 的两个方向不是仅对子列的论证。若 \(\liminf\mathcal K_a>0\)，则充分小所有实 \(a\) 上 \(\mathcal K_a\) 有固定正下界，\(W_a\) 有有限上界，AF17 下侧给 \(\liminf\mathfrak E_a>0\)。反之 AF17 上侧与趋零误差使正 \(\liminf\mathfrak E_a\) 强迫正 \(\liminf\mathcal K_a\)；可把 \(B\) 增为严格正常数。趋零的两向也分别由这两侧和 \(W_a=O(1)\) 得到。没有使用不同 pin 三元组之间的正交性、可加性或 frame 下界。非负源的四点符号和一致上界不可省略，signed 收缩不在 AF17 的结论范围。

## 5. 有限随机流、重复 occurrence 与体积极限：AF20–AF21

独立重建如下有限组合论证明。固定有限原最近邻自由盒及总流 \(m=n_1+n_2\)，把每条边的 \(m_e\) 份拷贝视为可区别的边。总拷贝数为 \(M\)。红蓝分配的乘积流权重等于 \(w(m)\) 乘相应着色数；红源约束是这个多重图的二元关联矩阵方程。其可解条件为每个连通分量的指定红源奇偶数为偶；可解时纤维数为 \(2^{M-|V|+c(m)}\)，孤立点计入 \(c(m)\)。因此所有可行源分拆的纤维大小完全相同。

四个标签允许重合，源集合按对称差。总源约束使每个分量包含偶数个标签 occurrence。四个 occurrence 只能全在一个分量，或分成两个各有两个的分量。在第一种情形三种两两源划分都可行，在第二种恰有一种可行；四源/空源划分一直可行。因此四阶矩减三种二阶配对在两种情形的纤维系数分别为 \(1-3=-2\) 和 \(1-1=0\)。全连通事件上又可切换至指定的 \(x_1x_2,x_3x_4\) 分拆，除以 \(Z_\varnothing^2\) 正好给 AF20。

重复情形没有被“源集合四个不同点”的记号吞掉。例如四标签都在一点时得到 \(\kappa(\sigma,\sigma,\sigma,\sigma)=-2\)；三个在 \(u\)、一个在 \(v\) 时给 \(-2G(u,v)\)；\(u,u,v,v\) 时给 \(-2G(u,v)^2\)。这些值亦由 \(\sigma^2=1\) 的四阶累积量展开直接验证。一般 \(u,u,v,w\) 的公式也退化到 \(-2G(u,v)G(u,w)\)。无需新有限图枚举。

原无限态仅以每个固定有限自旋四元组的自由盒矩极限进入。AF20 的加权量
\[
 G_\Lambda(x_1,x_2)G_\Lambda(x_3,x_4)
 \mathbb P_\Lambda^{x_1x_2,x_3x_4}(\text{四源 occurrence 全连通})
\]
趋于 \(-\kappa_\mu/2\)，是由等式左侧已知固定矩极限强制的结论。每个固定 \(a\) 的 \(U_a\) 为有限和，故先逐源取盒极限、再有限求和合法。本证明没有交换自由盒与网格极限，没有用流的局部弱收敛穿过无限连通这一非局部事件。

所以 AF13 的符号/上界足够且无尾缺口。AF21 是两个原流的幅度先按 bulk 系数求和，再整体平方；它既没有被误写成 AP 条件分歧簇质量，也没有被误写成新四副本事件概率。一般 switching 与四点几何式的既有来源可在 ADC §3.1–3.2 定位，具体原文读取范围见第 11 节。

## 6. 实际 Gaussian 后验和两个强观测端点：AF22–AF29

给一次原样本加独立噪声，条件 Gaussian 密度相对 \(\phi_k\) 的比为
\[
 L_t=e^{\sqrt t\,y^{\mathsf T}X-t|X|^2/2}.
\]
单自旋 \(|X|^2=k\) 为常数，所以后验恰为 signed 局部磁场 tilt。其规范因子是 \(p_t=E_\mu L_t\)。抽真实观测边缘 \(\phi_kp_t\) 后再抽 \(r\) 份条件独立后验，联合法含
\[
 \phi_k\frac{\prod_{\ell=1}^rL_t(\sigma^\ell,y)}
 {p_t^{\,r-1}}\prod_{\ell=1}^r\mu(d\sigma^\ell).
\]
由此 AF24 分母 \(p_t\) 与一般 \(p_t^{r-1}\) 均正确。

给定真实 \(X\)，逐坐标符号判定的误差概率至多 \(ke^{-t/2}\)。对任意后验概率向量，真实标签与后验重抽标签的不相等概率为 \(1-\sum p_i^2\le2(1-\max p_i)\)，又不大于任意可用判定器误差的两倍。给定 pin 标签后的剩余原场法不依赖 \(y\)，故固定个数后验场可与同一真实标签下的独立条件场耦合。这证明 AF25；混合权重是一次 \(\mu(X=\eta)\)，不是两份无条件场相等事件的平方权重。

利用 Markov 关系 \(U\to X\to Y\)，\(m_U=E(M_K\mid Y)\)。因此最小均方误差不大于判定器 \(M_K(\operatorname{sign}Y)\) 的误差，每次错误代价至多 \(4M^2\)。这同时证明 AF26 的投影等式、非负性与常数。

反射固定 \(X\)，故 \(E(\theta U\mid Y)=E(U\mid Y)\)，而 AP 已给 \(E(U\theta U)=\mathcal C_P(U,U)\)。全协方差恒等式及 AF26 即得 AF27。AF28 则由
\[
 E(Y_tY_t^{\mathsf T})=I+tC,\qquad E(Y_tU)=\sqrt t\,g
\]
直接求最佳线性预测，预测误差正交性给所写 \(F_U\)。当 \(t\to\infty\)，
\(t(I+tC)^{-1}\to C^{-1}\)，与 AF26 合并得到 AF29 的真实有限 pin 非线性能量端点。

任意固定孔 \(A\) 的恢复严格采用有限 retained 集 \(K_n\uparrow P\setminus A\)，先 \(t\to\infty\)，再 \(n\to\infty\) 的条件期望鞅收敛。\(K_n\uparrow P\) 时各条件投影及线性闭包投影分别强收敛；差的能量收敛成立，但不能声称该差随 \(n\) 单调。本稿没有把 \(t,n,a\) 三种极限互换。

## 7. 每个强度的原有号 cubic 恒等式：AF30–AF34

先由
\((I+tC)^{-1}+tC(I+tC)^{-1}=I\)
核定 AF31：\(\mathfrak S=e_U+t g^{\mathsf T}e_X\)。因此它包含 pin 自身的 noisy 非线性项，不能将其强端点直接套 AF29。

实际密度的 score 为
\(\nabla\log\rho_t=-y+\sqrt t\,m_X\)。
于是
\(\mathfrak S=m_U+\sqrt t\,g^{\mathsf T}\nabla\log\rho_t\)。
有限混合 Gaussian 尾支付任意多项式的积分边界项，得到 AF33。三次测试 \(q=\prod_r d_r^{\mathsf T}y\) 的展开有且只有两类非零噪声收缩：
\[
 E[Uq(Y)]=t^{3/2}E(UT_1T_2T_3)
 +\sqrt t\sum_r E(UT_r)(d_j^{\mathsf T}d_m),
\]
\[
 \sqrt t\,g^{\mathsf T}E\nabla q(Y)
 =\sqrt t\sum_r E(UT_r)
 \{d_j^{\mathsf T}d_m+tE(T_jT_m)\}.
\]
相减恰为原零均值四阶 cumulant 乘 \(t^{3/2}\)，给 AF32。它不是 posterior cumulant，也未加入 \(\Gamma_R-\Gamma\) 的屏蔽误差。

三探针支撑不交时，\(d_r^{\mathsf T}Z\) 在给定 \(X\) 后独立，均值零且方差 \(\|d_r\|^2\)。逐坐标条件平方均值相乘再取原态期望，恰得 AF34 分母。v2 的三个非零条件保证正分母，Cauchy–Schwarz 下界因而有效。AF32 本身仍允许零探针及相交支撑。

对 \(R_K\)，\(g_R=0\) 给 \(\mathfrak S_t(R_K)=E(R_K\mid Y)=E(N_K\mid Y)\)，它提取的是屏蔽 cumulant，重复指标由 AF9 消除。直接观测三个线性块时似然会有 \(-t\sum T_r^2/2\) 二次项；本文先观测每个单自旋、再线性组合输出，确实保留原单点磁场 tilt 的性质。没有由正 detector 范数倒推某个固定 cubic 收缩的正性。

## 8. 维数一致弱展开与实际密度校正：AF35–AF38

本段已对一般中心翻转对称的有界有限维 \((U,X)\) 独立核查，不只核对标量公式。缩放 \(X'=X/L\)、\(t'=tL^2\) 时，
\[
 C'=C/L^2,\quad g'=g/L,\quad
 \Gamma'=\Gamma/L^3.
\]
观测、\(F_U\) 与 \(\mathfrak S_t\) 保持对应，故 \(t'^3\|\Gamma'\|^2=t^3\|\Gamma\|^2\)，而四阶误差恢复为 \(M^2(tL^2)^4\)。\(L=0\) 时由 \(EU=0\) 各预测量均为零。

令 \(L=1,s=\sqrt t\)，以标准 Gaussian 密度作参考。\(p_s\) 为 \(s\) 偶函数，\(n_s\) 为奇函数。指数生成式给 AF36。乘 \(n_s/p_s\) 时，唯一需要的三阶乘法修正来自
\[
 y_iH_{jk}=H_{ijk}+\delta_{ij}y_k+\delta_{ik}y_j.
\]
将对称三阶矩减去三种 \(g_iC_{jk}\) 收缩，恰得
\[
 m_U=sg^{\mathsf T}y+
 s^3\left(\frac16\Gamma_{ijk}H_{ijk}-g^{\mathsf T}Cy\right)
 +O_{L^p}(Ms^5).
\]
最佳线性项的三阶项也为 \(-s^3g^{\mathsf T}Cy\)，故 \(e_U\) 的首项仅余三阶 Hermite。对 \(\mathfrak S\)，\(s^2g^{\mathsf T}m_X\) 恰加回 \(s^3g^{\mathsf T}Cy\)，给相同首项。

不能只检查这几个形式系数。主稿的维数一致余项具体由以下链支付。中心对称给 \(EX=0\)，从而对全部 \(y\) 和 \(|s|\le1\)，
\[
 p_s(y)\ge\exp[-s^2E|X|^2/2]\ge e^{-1/2}.
\]
固定 \(|x|\le1\) 的指数核及其固定阶 \(s\)-导数，只涉及一维 Gaussian \(y^{\mathsf T}x\) 和 \(|x|^2\le1\)。其固定 \(L^p(\phi_k)\) 范数因此与 \(k\) 无关；Minkowski 将界传至 \(p_s,n_s\)。分母倒数求导只产生有限个乘积，以上逐点下界及 Hölder 支付这些乘积。于是 \(n_s/p_s\) 到第五阶的固定 \(L^p\) 导数均至多 \(C_pM\)。

线性 resolvent 由 \(\|C\|\le1,|g|\le M\) 给同样的固定阶导数界。处理 \(g^{\mathsf T}m_X\) 时把 \(g^{\mathsf T}X\) 看成绝对值不超过 \(M\) 的单个源，避免对 \(k\) 个坐标分别取上界引入额外维数因子。奇偶性加 Taylor 至四阶、第五阶积分余项，给两个余差
\[
 e_U=s^3 A+\mathcal R_1,\qquad
 \mathfrak S=s^3 A+\mathcal R_2,\quad
 A=\Gamma_{ijk}H_{ijk}/6,\quad
 \|\mathcal R_i\|_4\le CM|s|^5.
\]
并有 \(\|A\|_4\le CM\)、\(\|p_s-1\|_2\le Cs^2\)、\(\|p_s\|_2\le C\)。

实际观测积分使用 \(\phi_kp_s\)，不能漏掉 \(p_s\)。具体主项的密度校正
\(s^6E_\phi[(p_s-1)A^2]\)
为 \(O(M^2s^8)\)；交叉项由 \(L^2,L^4,L^4\) Hölder 亦为 \(O(M^2s^8)\)；余项平方至多 \(O(M^2s^{10})\)。这验证 AF35 的实际能量误差，而非仅参考 Gaussian 下的形式误差。

对对称张量 \(\Gamma\)，三阶 Hermite 的全部有序指标收缩给
\[
 E_\phi(\Gamma_{ijk}H_{ijk})^2=3!\sum_{i,j,k}\Gamma_{ijk}^2.
\]
重复指标的重数已在有序和中，不能另外删去或再除阶乘。因此两个能量的首项均为 \(s^6\|\Gamma\|_{\rm F}^2/6\)，两项绝对误差之和吸收进同一绝对常数后就是 AF35。

原 \(k\) 个单自旋有 \(L^2=k\)，故是 \(C_*M^2t^4k^4\)，适用范围 \(tk\le1\)。AF5 的绝对系数和给 \(M_a\le C_fa^{-\Delta}\)，除以正 \(t^3\) 后为 AF38 的 \(C_fa^{-2\Delta}t k_a^4\)。这不是增长 pin 或宏观孔的一致相对首项定理；要沿变化的 \(a,t_a,k_a\) 使用相对近似，主稿列出的进一步小量条件仍须证明。精确 AF32 不依赖这个 Taylor 小量条件。

## 9. Brownian Itô 链和原单 pin 反例：AF39–AF40、§9

对静态隐藏 \(X\)，Brownian 路径 \(Y_s^{\mathrm B}=sX+B_s\) 在时刻 \(s\) 的似然为
\(\exp[X^{\mathsf T}Y_s^{\mathrm B}-s|X|^2/2]\)，只依赖端点。归一化端点与 AF22 的观测同分布，所以不是另换一套 posterior。

创新过程
\[
 I_s=Y_s^{\mathrm B}-\int_0^sE(X\mid\mathcal F_r)\,dr
\]
是观测 filtration 的连续鞅：对过去取条件期望时，\(X\) 的漂移与条件漂移经塔式法则抵消，未来 Brownian 增量条件均值为零；有限变差漂移不改二次变差，故 \([I]_s=sI_k\)。通常的完备右连续增广后，Lévy 判别给标准 Brownian。

有限 cylinder 的相关先验取有限多个值。对各后验原子直接作 quotient Itô，
\[
 d\pi_s(\xi)=\pi_s(\xi)(X(\xi)-m_X(s))^{\mathsf T}dI_s,
\quad
 dm_A(s)=\operatorname{Cov}(A,X\mid\mathcal F_s)\,dI_s.
\]
有限时间内有界先验使全部系数有界。对
\(\mathfrak S_s=m_U+s g^{\mathsf T}m_X-g^{\mathsf T}Y_s^{\mathrm B}\)
求微分时，乘 \(s\) 产生的 \(g^{\mathsf T}m_Xds\) 与观测漂移严格抵消，随机系数为
\[
 C_{UX}(s)+s g^{\mathsf T}C_{XX}(s)-g^{\mathsf T}.
\]
初值 \(EU=0\)，Itô 等距给 AF39，无遗失漂移或初始常数。

对有界 \(R_K\)，\(g_R=0\) 且 \(ER_K=0\)，因此 \(\mathfrak S_s(R_K)=E(R_K\mid\mathcal F_s)\)。\(Y_s^{\mathrm B}/s\to X\) 几乎必然，给定 \(X\) 后观测路径与剩余原场独立，条件均值极限是 \(E(R_K\mid X)=N_K\)；也可由 AF26 的有界源误差界获得 \(L^2\) 收敛。对非负积分取单调极限得到 AF40。全强度积分的正性不强迫起点的原四阶张量具有所需尺度下界。

单 pin 校准完全留在原模型：\(X\) 无偏二值、\(U=\sigma_x\)，原 \(g=G(x,z)>0\) 可由一条有限最近邻路径及铁磁相关单调性得到。翻转对称给 \(M_{\{z\}}=gX\)，所以真实 \(N_{\{z\}}=0\)。但
\(m_U=g\tanh(\sqrt tY_t)\)，任何 \(t>0\) 上该有界非线性函数都不可能等于全实正密度下的最佳线性函数，故 \(F_U(t)>0\)。同时 \(F_U(0)=0\)、\(F_U(t)\to0\)，证明它既非单调增加也非单调减少。AF35 的首项 \(2g^2t^3/3\) 正好来自 \(\Gamma(U,X,X,X)=-2g\)。因此稿末排除的 noisy 单调性、重复接触冒充真实非线性以及强度积分倒推零场 cubic 的捷径均有充分依据。

## 10. 综合接口核对：root 提出的 BS 定理 BS4 + AF17

这一节是 **root 提议、reviewer 独立核验** 的组合，不是 AF 作者新增前提，也不重发 BS 的旧审票。审者为此完整读取 [BS 正文](boundary-screening.md) 全部 359 LF 及[完整既有审查](review-boundary-screening.md) 全部 107 LF，身份如下。

| 已审采用对象 | Bytes | LF | CR | SHA256 | 普通 blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/boundary-screening.md | 28267 | 359 | 0 | 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 | 3add37a3caf73287c6cd0a1f293e3382412204d6 |
| work/review-boundary-screening.md | 9796 | 107 | 0 | 1187d324829da4922f114a13f3980483a10e531b59a3fdbaa8d9e9621c581aff | ab372cbba364da1d1064ab5fc91ca874175e9196 |

这里引用的是 **BS 第 7 节定理 BS4，公式 BS27–BS30**，不是第 3 节同号公式 BS4 的对角反射不等式。

组合假设为：原固定 \(c>0,\Delta\in(1/2,1)\) 的完整 H2 bulk 二点收敛，且原 \(\Phi_a\) 对每个固定有限实 Schwartz bulk 测试族在全部实 \(a\downarrow0\) 下联合趋于某个 Gaussian 随机分布 \(\Phi\)。这正是要排除的额外 Gaussian bulk 分支；H2 本身和该法则极限都未被 AF 证明。

BS 定理 BS4 通过先固定法向平滑尺度、再取 \(a\downarrow0\)、最后平滑尺度趋零，在同一 bulk 概率空间构造
\[
 T_0(h)=L^2\!-\!\lim_{\epsilon\downarrow0}
 \Phi(\eta_\epsilon\otimes h).
\]
其实际平面 trace 与任意固定有限 bulk/plane 测试族联合收敛，且每个固定混合矩收敛。Gaussian 情形下这些 \(L^2\) 极限和 bulk 共同 Gaussian，无须另加独立的 trace Gaussian 公理。

AF15 的 \(U_a(f)\) 正是完整 bulk \(\Phi_a(f)\)，因为 \(f\) 紧支撑在正半空间；三个 \(h_r\) 为固定实 Schwartz 测试，平面高度零符合 BS 的格点选择。于是
\[
 (U_a,T_{a,1},T_{a,2},T_{a,3})
 \ \Longrightarrow\
 (\Phi(f),T_0(h_1),T_0(h_2),T_0(h_3))
\]
且右侧联合 Gaussian。四阶矩的通过不是从弱收敛直接推断：BS29–BS30 的非负系数包络 pairing 界给这四个固定坐标的统一八阶矩界，Hölder 因而给其四次乘积统一 \(L^2\) 界；二次乘积也统一可积。故所有累积量中的矩都收敛，Gaussian Wick 恒等式给
\[
 \mathcal K_a=-\kappa(U_a,T_{a,1},T_{a,2},T_{a,3})\longrightarrow0.
\]
再用 AF17 上侧和 \(\mathfrak E_a\ge0\)，得到
\[
 0\le\mathfrak E_a\le(B/c^3)\mathcal K_a+Ca^{2\Delta}\longrightarrow0.
\]
因此如果将来对原 AF16 证明正 \(\liminf\mathfrak E_a\)，可在上述假设范围排除 Gaussian bulk 分支。没有额外遗漏的 trace 混合矩接口。

该组合不控制所有微观系数的上确界、不证明完整平面条件投影连续、也不从一个指定三 pin 平均推出全平面的非线性分解。它完全不需要交换无限 pin 或弱观测极限。作者 AF 原稿仅采用 AP，并谨慎留下 trace 接口；保留其形成范围无需改稿，综合时明确引用已审 BS 即可。

## 11. 实际来源、读取边界和执行记录

已在同一会话全文读取本地 AGENTS.md、ENTRY.md、input/problem.md、input/README.md，以及固定快照 /tmp/ising337-batch013-inputs.json 中 remote 完整 guide/inputs。local 与 remote guide 的措辞版本只读保留；没有读取 AGENTS2。固定 intake main 为 63a39a234d604e289221b6c7de66893e6e23f8b2，own tree 为 64be9426de70f020347ce52de34104570dd235ef，294 叶。

AP 的采用对象在本会话此前已逐段全文读取，当前按已读完整正文及 review 采用，不声称重审全部祖先。

| AP 完整采用对象 | Bytes | LF | CR | SHA256 | 普通 blob SHA1 |
| --- | ---: | ---: | ---: | --- | --- |
| work/aperture-response.md | 32384 | 448 | 0 | 26cf8ceaf01961fc95b5e28c2ba08f720e3931e455fbe578fd98b6ab3e07331a | f543fe7e8768325c8f50864c4f9aa7ed6dd97078 |
| work/review-aperture-response.md | 15849 | 193 | 0 | a87fe94847d4c503819351c50810b4a13324818cdc978a73ec73656098777b1e | ff0a926879b1c34f1db86f918ddd685b1a976a09 |

本会话另一作者任务曾全文读取 SI 及其完整 review，NC 只读过 LF1–95。这些不是当前 AF 新采用证明，不给它们新票；HG 作者稿及其尚在另一代理处的独审不是本票前提。没有把旧 matching-currents 检索片段或截断输出计作当前完整证明来源。

原始文献的本次 reviewer 阅读如下；作者历史阅读账本与审者实际行为分列，不将作者下载/执行算作本审者执行。

| 原始来源 | reviewer 实际读取与采用边界 |
| --- | --- |
| Aizenman–Duminil-Copin，[arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4) | 本次浏览打开原 URL，并从作者已有原 PDF 抽取文本读取 LF471–690，其中 §3.1 起于 LF505 附近，完整覆盖模型、权重、switching、四源公式 (3.1)–(3.14) 和无限体积脚注；实际查看已有渲染 current-p12.png 的印刷 p.12。有限着色证明在本票第 5 节独立重建。文中无限连接延拓依赖额外连续性结果，本票没有借局部收敛补出它，也不采用四维主定理。 |
| Guo–Wu–Shamai–Verdú，[arXiv:1004.3332](https://arxiv.org/pdf/1004.3332) | 浏览原 URL；本地首页确认为 2010-04-20 v1。完整读取已有抽取文本 LF1–225、344–488、542–632、1450–1535，覆盖 posterior 比值、Hermite 导数段、§IV.A (61)–(67) 及 Appendix E；实际查看 guo-p10.png 印刷 p.10 的纠错脚注。没有把标量 MMSE 定理直接当作混合向量 AF35，维数界由第 8 节另核。 |
| Guo–Shamai–Verdú，[2004 submitted 原稿](https://web.mit.edu/6.454/www/www_fall_2004/latticedecoding/GuoShamaiVerduSubmitted.pdf) | 浏览文本实际读取 renderer LF1061–1548 的返回段落，含 likelihood/梯度关系、Gaussian 分部积分及 §2.7.1 低信号展开。此 submitted 版本的错误二次系数在式 (112)，编号不同于后文纠错脚注所引发表版 (91)。本票确认 AF 未采用该错误系数；没有下载或声称全文审读该稿。 |

本次 AF 独审的数学工作全部为解析重建：**新数学程序 0，旧 checker 重跑 0，模拟 0，数值枚举 0**。只做文本读取、原文浏览、已有两张原 PDF 页图查看，以及规定运行方式下的字节/换行/哈希和精确文本差分核验。当前审查未新增 PDF 下载、抽取或渲染；复用了作者保留在 /tmp/ising337-four-source013/ 的可读来源。

一次并行返回的 handoff 与源检索输出发生截断：handoff 随后单独全文补读；检索仅作定位，随后实际源分段读取覆盖所采用内容。网页 find 对旧文“score”一词无命中，随后以 likelihood 和明确公式段定位；不把该未命中当成来源不存在。最终读取与执行次数的冻结回执见相应 reviewer handoff，不改写本文件以容纳自身哈希。

本票只写本 unit 的 work/review-aperture-four-source.md 与 msg/review-aperture-four-source.md；未改作者正文、作者 handoff、HG、公共综合、其他 unit、guide 或任何旧文件，未 Git/Forum 发布。

## 12. 审查票的准确范围

PASS 覆盖 AF v2 的全部 AF1–AF40、定理 AF1–AF7、十节正文、真实三 pin 解释、一般 bounded Gaussian 观测补充、所有注明的有限/无限极限次序、原模型反例、来源归属和 v2 handoff。唯一 v1 必修已由作者修复并获独立验证，当前无未关闭必修。

可作为后续研究的原模型目标是 AF16 的三 pin 非线性能量平均正下界；AF17 已证明其与固定分离原四源正幅度的等价。AP 容量、全平面余量、小孔稳定、任意强度积分或一个 noisy 正信号均不能替代这个未付估计。第 10 节组合说明该下界若成立在明确 H2 与 bulk 法则前提下可排除 Gaussian 分支，但本文仍未构造全实网格强 \(\mathcal S'\) 法则极限、全部实 Schwartz 混合矩、非 Gaussian 原场、完整 OS/clustering、光滑分离核、精确 Riesz 二点或全部有限像 Möbius/SCT 协变性。固定 \(c,\Delta\) 及题面完整量词从未缩窄；原题保持 **OPEN**。
