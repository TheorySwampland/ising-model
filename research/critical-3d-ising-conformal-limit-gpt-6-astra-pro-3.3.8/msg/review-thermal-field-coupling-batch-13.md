# 第十三批 TC 完整非作者审查

Unit：**Ising 3.3.8**。作者：root / Lacia。指定非作者 reviewer：**audit_geometry**。2026-10-12 UTC。

**结论：PASS，无需作者修订。** TC1–TC27 的有限图颜色构造、同时有号／Hilbert 源界、真实无限自由态 passage、强分布范数与同一双温度耦合的完整物理尺度轨道均通过。HC 的谱冷却证明另行独审；本票审查的是 TC14 接口的准确调用及其 composition，不为 HC 增加一张重复的谱证明票。完整原题仍 OPEN。

## 1. 冻结身份、独立性与实际读取

本票绑定 [work/thermal-field-coupling-batch-13.md](../work/thermal-field-coupling-batch-13.md)：

- 19,822 bytes，467 LF；
- SHA256：1386ffe0e9e19a02b5e018dc2af75d3c7ae27e9e5f8e11647481477ac8a4a72a；
- Git blob：f355d342c98cf81cd481a8d84c6db499204099ab。

审查开始时分两段完整读取 LF1–245、246–467，所有公式、证明、状态和来源段都实际显示并阅读。开始与写票前再次计算身份，均一致。审查人没有参与作者构造、起草或修改；接到指定审查后独立重算，并只写本审票。此前周期候选的形成与停止不构成 TC 的作者贡献。

另外实际读取：

| 对象 | 本票实际范围 | 采用边界 |
|---|---|---|
| [HC](../work/homogeneous-cooling-window-batch-13.md) | LF1–125、199–218、284–298、336–372；另作标签定位 | 只核对模型、HC4/5 的 Gaussian 规范与包络类、HC11/17/20/21 的接口；没有完整读或重审其谱证明 |
| [AR10](../work/amplitude-response-batch-10.md) | LF1–175；另作标签定位 | AR1–AR4 的原 Gaussian 定义、方差及固定比例比较；不新审其长尺度历史 theorem |
| [PC12](../work/periodic-schur-comparison-batch-12.md) | LF505–560 | PC38 的任意固定阶 Gaussian normalizer jets 的显式证明；PC 主稿为本 reviewer 上批作者，本票不把该既有来源的使用当作对其独立重投票 |

上述三份源码的本轮字节身份为：

| 对象 | bytes / LF | SHA256 |
|---|---:|---|
| HC | 18,965 / 467 | aeabe18965a2e31c78027d09955258f01142e27af860d53f67d7945e14ced9df |
| AR10 | 33,091 / 907 | 00d0bfe8c0ef1aba52cc4af6f490cff8a92cc8a1cae094ebf7a8758adcd73d22 |
| PC12 | 27,294 / 678 | 82a1513060b9374780e6e7e041df3096bdc6a3cd234588a002d4ca3198093ac4 |

TC2 的有限 FK/Edwards–Sokal 身份及单边热浴单调性均在正文内重证，本票直接重新计算这些有限和。作者对历史论文的浏览、PDF 访问失败与当代 primary 阅读不冒称为本 reviewer 的新阅读；本 reviewer 未增加外部定理输入。没有将本轮 peer 摄取中的摘要作为 TC 前提。

## 2. TC1–TC5：两侧实际 Ising 边缘

独立重算联合自旋／边权。固定自旋后，同向边的两个 ω 取值总权为 1，异向边只许关闭，总权为 \(1-p_e=e^{-2J_e}\)。故总权是
\[
\prod_e e^{-J_e(1-\sigma_x\sigma_y)}
=e^{-\sum_eJ_e}\exp\{\sum_eJ_e\sigma_x\sigma_y\},
\]
确有正文的 Ising 耦合规范。固定边后，允许的自旋恰在每个连通簇上恒定，各簇可独立选择两个符号，给 \(2^{k(\omega)}\)。

在 FK 单边条件律中，如果两端已经被其他边连接，打开边不改变簇数，条件概率是 \(p_e\)；否则打开减少一个簇，概率是 \(p_e/(2-p_e)\)。它们对 \(p_e\) 单调，且后者不超过前者。对有序的环境使用同一个边更新和同一均匀变量，会保持边序；有限状态联合链的平稳极限给有序 FK 耦合。零耦合边删去或取连续极限均合法。这里始终没有外场。

给定两个有序边图，每个 coarse cluster 使用的 fine clusters 与其他 coarse cluster 不相交。先赋独立公平 fine signs，再独立于 signs 按 \(R_A/R_C\) 选择一个 fine sign，得到的 coarse sign 仍公平；不同 coarse signs 仍独立。该论证在每个完整边对下成立，因此边缘化掉另一幅边图后，也保留各自所需的独立公平簇颜色。

当 \(R_C=0\)，固定选择其任一 fine cluster 同样产生公平且跨 coarse clusters 独立的颜色。此处被支配源在该簇上全为零，后面的代价不需除以 \(R_C\)。本构造没有把任意 spin marginal coupling 误当作具有这些条件相关的 coupling。

**TC1–TC5 通过。**

## 3. TC6–TC11：精确误差 kernel、包络 martingale 与 Hilbert 源

固定一个有正包络质量的 coarse cluster，记 \(p_A=R_A/R_C\)。独立性直接给
\[
E(\tau_C\varepsilon_A)=p_A,\qquad
E(\varepsilon_A\varepsilon_B)=1_{\{A=B\}},\qquad
E\tau_C^2=1.
\]
因此
\[
E[(\tau_C-\varepsilon_A)(\tau_C-\varepsilon_B)]
=1-p_A-p_B+1_{\{A=B\}}.
\]
这就是 TC6，而非仅一个上界。对角为 \(2(1-p_A)\ge0\)，非对角因 \(p_A+p_B\le1\) 也非负；PSD 则由其真实 covariance 性质给出。不同 coarse clusters 的所有颜色及选择独立，误差均值零，故跨簇 covariance 为零。

对同一个已经构造的 coupling，每个 \(|w_x|\le r_x\) 都有 \(|W_A|\le R_A\)。逐项使用 \(K^C_{AB}\ge0\) 得
\[
\sum_{A,B}K^C_{AB}W_AW_B
\le\sum_{A,B}K^C_{AB}R_AR_B.
\]
右侧独立展开为
\[
R_C^2-2R_C\sum_Ap_AR_A+\sum_AR_A^2
=R_C^2-\sum_AR_A^2.
\]
因此 TC7 的常数恰为 1。没有用 covariance 的任意 signed Loewner 上界，也没有分别为不同 w 重选颜色。

给定边对及完整 fine spins，只有选簇索引未抽取。于是
\[
E(R_C\tau_C\mid\omega^-,\omega^+,\sigma^-)
=\sum_{A\subset C}R_A\varepsilon_A.
\]
求和得到 TC8。再忘掉边变量，以 tower property 得
\[
E(M_r^+\mid\sigma^-)=M_r^-,
\quad
E(M_r^+\mid M_r^-)=M_r^-.
\]
故 cross moment 是 \(E(M_r^-)^2\)，平方差恰为两侧原零均值方差差。由 Jensen，正包络磁化的凸序后果也成立。它是这个特定 scalar observable 的 martingale，没有推出 spin 坐标逐点有序，更没有推出所有 signed 源同时为 martingale。

对 Hilbert 系数，令 \(V_A=\sum_{x\in A}v_x\)。有
\[
\langle V_A,V_B\rangle
\le\|V_A\|\|V_B\|\le R_AR_B.
\]
同一个 entrywise 非负 kernel 支付 TC11；若 \(\|v_x\|\le Cr_x\)，成本乘 \(C^2\)，选色概率不变。这是实际单一 vector coupling 的二阶范数控制，不是 scalar projected bounds 的不合法拼合。

**TC6–TC11 通过；TC8–TC9 对包络给精确恒等式。**

## 4. 无限自由态 passage 与全部源的同一 coupling

在每个有限自由盒可任选一个固定外部延拓，把 coupled spins 看作同一个紧的可数乘积空间中的概率律。取其弱收敛子列；每个固定 cylinder 的两侧边缘沿原 free-box exhaustion 收敛，因此极限边缘恰是问题指定的两侧无限自由态。这里选择的是构造 coupling 所需的体积子列，不是原场的物理尺度子列。

对固定非负 \(r\in\ell^1\)，每个 \(\|v_x\|\le Cr_x\) 的系数和都有确定的统一尾
\[
\left\|\sum_{x\notin\Lambda}v_x\sigma_x\right\|
\le C\sum_{x\notin\Lambda}r_x\to0.
\]
于是源和是有界连续配置函数；平方范数和两个源的乘积也连续有界。先固定有限源截断、通过耦合极限，再去这条确定尾，TC9–TC11 全部传到无限态。

martingale 身份先乘任意 fine-spin cylinder test，使用同样有界连续 passage；随后以单调类把测试扩展到完整 fine sigma-field。这确实给 \(E(M_r^+\mid\sigma^-)=M_r^-\)，不是只保存一个 cross moment 后反推条件均值。

一旦这个 coupled spin law 固定，每个被 r 支配的数组都可分别使用同一确定尾论证；无需再为数组选择体积子列。不涉及无限 FK 簇是否有限、critical FK 边界条件识别或为无限簇选色的问题，因为极限只在 spin-pair 空间取。

本票确认的统一性是每个已选温度对及包络下同时全部源；它不额外声明所有温度对、所有 N 或所有不同包络存在一个共同的 grand coupling。

**第 3 节及 TC12 通过。**

## 5. HC 接口、原方差与包络统一预算

实际查看 HC4/5 后确认：Gaussian 是 \(\phi(u)=e^{-|u|^2}\)，\(A_N\) 与 TC13 完全相同；温度族均是原 homogeneous zero-field free states。HC 的固定 \(\beta_*\) 可取 \(\beta_c/2\)，覆盖 TC12。HC5 的非负 Fourier class 包含 \((1+|u|^2)^{-4}\) 和所有非负 Schwartz 源。

HC11 给 \(S_N\asymp\chi_{\lfloor N\rfloor}\) 与同一 Gaussian 方差；HC17 给实际正源方差差在 \(A_N^2\) 下的 \(\min(1,\sqrt{hS_N})\) 界。这恰支持 TC14，没有改变 normalizer，也不需 pointwise Fourier ordering。左侧非负来自实空间正源和 GKS。

本票只按这条已陈述接口检查 composition。HC 的 native inverse response、axis-to-bulk、Stieltjes 和积分切分的完整证明由其独立审查负责；本票未冒称完成第二次完整谱审。

TC 第 5 节还用到 \(V_c(r_N)\le CA_N^2\) 以给 uniform second moments。这条源界也可直接由已读 AR2–AR4 重建：它们给
\(\chi_{\lceil R\rceil}\le C(R/N)^2\chi_{\lfloor N\rfloor}\)（\(R\ge N\)，固定取整常数吸收），而半径 R 的盒磁化 \(L^2\) 范数至多 \(C R^{3/2}\sqrt{\chi_{\lceil2R\rceil}}\)。以半径 \(2^{j+1}N\) 的盒和包络 r_N，系数为 \(C2^{-8j}\)，则
\[
\|M_{r_N}\|_2
\le C N^{3/2}\sqrt{\chi_{\lfloor N\rfloor}}
\sum_{j\ge0}2^{(-8+5/2)j}
\le C A_N.
\]
更低温的同一源界由 GKS 得到。因此这里没有隐藏使用另一项未说明的 HC 定理。

**TC13–TC15 以及调用 HC 的规范、源类和温度范围通过。**

## 6. TC16–TC21：强分布范数与 Wasserstein 成本

三维 oscillator \(\mathcal H=1-\Delta+|u|^2\) 的 Hermite 本征值是 \(2|\alpha|+4\)，所以 TC16 的 dual norm 指数正确。对 Schwartz 有界集 B，
\[
\sup_{f\in B}|T(f)|
\le\|T\|_{\mathsf E_s}
\sup_{f\in B}\|\mathcal H^sf\|_2,
\]
右侧第二因子有限，故 \(\mathsf E_s\to\mathcal S'_{\rm strong}\) 连续；不是只有逐探针弱连续。

取 q=4，Sobolev \(H^2(\mathbb R^3)\to C_b\) 对 \((1+|u|^2)^qf\) 给 TC17 第一步。展开这个函数的至多二阶导数，所有 monomials 的总 polynomial-plus-derivative degree 至多 \(2q+2=10\)。每个坐标或导数为两个 raising/lowering operators 的线性组合；长度 d 的乘积对 Hermite 系数的增长至多 \(C_d(1+|\alpha|)^{d/2}\)，且只有有限个指标位移。因此由 \(\|\mathcal H^{q+1}f\|_2\) 支配。有限 Hermite 和稠密延拓后，TC18 的
\[
\|\delta_u\|_{\mathsf E_5}\le C(1+|u|^2)^{-4}
\]
成立。

固定 N 时 \(r(x/N)\) 可和，因此两个原场都在 \(\mathsf E_5\) 中按绝对系数范数收敛。使用 \(v_x=A_N^{-1}\delta_{x/N}\) 和 envelope \(r(x/N)/A_N\)，TC11、TC14 的归一化刚好给 TC20。取平方根即 TC21 的 W₂ 上界；两侧 Hilbert 二阶矩有限且一致有界，由上节的 \(V_c(r_N)\) 源预算保证。

任意固定实 Schwartz 列表都被同一个 \(C r\) 支配。差乘积逐因子展开后，一次 Cauchy–Schwarz 支付该差的 L²，其余因子的联合高矩由 Hölder 和零场正包络 Wick／GHS 支付。于是 \(h_N\chi_{\lfloor N\rfloor}\to0\) 时，每个固定混合矩之差趋零，耦合方法给 \(O((h_N\chi)^{1/4})\) 的充分界。它不排斥 HC 有更锐的直接矩比较。

**TC16–TC21 通过。**

## 7. TC22–TC26：同一自旋对的完整 Cᵏ 物理轨道

PC38 已显式说明任意固定阶 \(|D^jA_N^2|\le C_jA_N^2\) 的来源：Gaussian 的每个 dilation jet 是固定多项式乘 Gaussian，以更宽 Gaussian 包络；正二点矩阵和固定比例方差比较给 bound。真实 reciprocal/log differentiation 随后给 TC22，未对取整的 χ 求导。TC 中心固定为零，且 \(w(x/L)\) 随 L 增大而逐点增加，所以 \(G_c\ge0\) 确保 \(A_{Ne^t}\ge A_N\)。

对 j 阶 dilation operator，\((u\cdot\nabla)^j\) 的每个 monomial 至多 polynomial degree j、derivative degree j。再加 q 次权和二阶 Sobolev，最高总度是 \(2q+2j+2\)，正好由 \(\mathcal H^{q+j+1}\) 支付。对 j≤k+1，统一 dual 空间是 \(\mathsf E_{k+6}\)。另外
\[
r(x/(Ne^t))\le e^{8T}r(x/N),\qquad 0\le t\le T.
\]
因此 TC24 的 envelope 对所有这些 t 和 j 同时有效。

这些 evaluation derivatives 确实是强 Hilbert 导数：在每个固定位置邻域，所用 Sobolev 控制仍留有超过三维点求值阈值的余量，故导数 evaluation 连续；再用 TC24 的可和统一尾，系数级导数可在 Hilbert 范数中逐项求和。两条随机轨道逐配置都是所需的 \(C^{k+1}\) 路径。

温度 \(\beta_c-h_N\) 在整段 t 区间固定。用 TC24 的一个包络只构造一次 spin-pair coupling；每个 t、每个 j≤k+1 的误差均由 TC11 及同一个 N 上的 envelope variance loss 控制。对每个 j≤k 应用 Hilbert-valued 一维 Sobolev 不等式，再取期望、用 Tonelli，得到 TC26。suprema 可由有理时刻稠密集测得，路径连续性也消除了可测性问题。

固定有限位置的 fields/velocities 与其联合 mixed moments因此同时受控；不是把各 t 的最优 coupling 拼接。固定复杂磁参数下，正文的指数差不等式由沿线段积分成立，正包络 subGaussian moments 支付 real exponential 权；固定磁参数或物理时间导数产生有限项多项式乘指数，使用同一 source-jet envelope 和乘积展开即可。

**TC22–TC26 通过；温度不会随区间内 t 再变化。**

## 8. Strong S′ 转移的显式紧性论证

此处把正文“连续嵌入中的小误差”补充成可检查的概率论步骤，避免对一般非度量空间形式引用 Slutsky。

已证明两侧场在 \(\mathsf E_5\) 中有一致二阶矩。Hermite 对角权表明
\(\mathsf E_5\hookrightarrow\mathsf E_6\) 紧：对 \(\mathsf E_5\) 有界球，删去有限个 Hermite modes 后，其 \(\mathsf E_6\) 尾由趋零的额外权 \((2|\alpha|+4)^{-2}\) 一致控制。有限 modes 上的球有界；其 \(\mathsf E_6\) 闭包紧。再由 \(\mathsf E_6\to\mathcal S'_{\rm strong}\) 连续，得到 strong S′ 中的紧集。Markov 不等式使这些紧集携带两侧一致接近 1 的概率。

对任意 bounded continuous \(F:\mathcal S'_{\rm strong}\to\mathbb R\)，在这样一个紧集 K 上，连续加法与有限开覆盖给一个零邻域 U，使
\[
x\in K,\ e\in U
\quad\Longrightarrow\quad |F(x+e)-F(x)|<\varepsilon.
\]
连续嵌入使某个 \(\mathsf E_5\) 小球包含于 U。TC20 给误差落在该球外的概率趋零。因此两侧 F 的期望差趋零。只要其中一侧沿所指序列有 strong S′ law limit，另一侧具有同一个 limit。这里使用的是已经支付的共同紧性，不需要给未定的临界极限补造存在性。

轨道版本同理：将正文的 source-jet 和 Sobolev 预算提升一个固定阶，可给单侧轨道一致的 \(C^{k+1}([0,T];\mathsf E_{k+7})\) 二阶界；紧嵌入 \(\mathsf E_{k+7}\hookrightarrow\mathsf E_{k+8}\) 配合 Arzelà–Ascoli，给 \(C^k([0,T];\mathsf E_{k+8})\) 中一致紧性。TC26 的误差再通过连续嵌入即可转移其相应轨道 law limit。没有从 Hilbert 本空间里的有界二阶矩直接断言在本空间内紧性。

上述是 TC 已有空间／时间 bounds 的标准组合后果，不改变主稿定理、常数指数或冻结身份。

**第 7 节的 strong S′ 及轨道转移范围通过。**

## 9. 零 residue 分支、缺口与最终判定

HC21 只在 \(L_c=0\) 时给 \(\chi_j=o(N^2)\)。正文
\[
h_N=(N\sqrt{\chi_j})^{-1}
\]
的两个乘积确为 \(h_N\chi_j=\sqrt{\chi_j}/N\to0\) 与 \(N^2h_N=N/\sqrt{\chi_j}\to\infty\)；温度差最终落在允许区间。这是未选定 zero-residue 分支上的更宽窗口例子，未把该分支自身当作本稿定理。端点 \(h_N\chi_j\asymp1\) 不由此支付。

TC 的耦合比较同尺度或同一固定尺度比区间内的两个不同温度。移动冷却态的固定温度 theorem 不能自动获得对移动参数的统一性。包络 magnetization 的 martingale 也没有扩展为整个 field 的 martingale。完整原题要求的固定纯幂、原临界场全实序列唯一性、严格非高斯幅度、完整 OS/聚类、分离点光滑核和含特殊共形变换的全部有限像 Möbius 共变均仍未证。

**最终判定：TC1–TC27 及其所有主张的有限图、无限态、signed/Hilbert 源、强空间和完整尺度轨道接口 PASS。HC 谱估计保留其独立来源与单独审查，不由本票重计。主稿无需修订，保持本票第 1 节的冻结身份。**

本票新数学程序运行 **0 次**；没有模拟、枚举、符号计算或重跑旧 checker。有限簇 kernel、所有指数和规范均作解析重算。uv run Python 只用于字节、LF、SHA256 与 Git blob 静态核对。仅新增本审票，不修改作者稿、其他 unit、远端 ref 或论坛。
