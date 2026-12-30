# 第二十二批：全实尺度的三阶响应与增长尺度窗口

研究日期为 2026-10-08 UTC，整理至 2026-10-09 UTC，Ising 3.3.5。报告作者：root。审查和冻结状态见第 7 节。

本批将实际 Gaussian 观察的三阶非线性响应推进到全部实尺度。对原三维临界自由态、完整 Gaussian 源和实际完整观察，证明
\[
\boxed{\left|
\frac{P_G(R,t)-P_{\rm lin}(R,t)}{t^3V_R}-J_3(R)
\right|\le11t,\qquad R\ge1,\quad0<t\le1.}
\]
同时构造实际三次多项式预测器，使
\[
\boxed{\frac{E|E[X_R\mid Y(R,t)]-\widehat X_{R,t}|^2}
{t^3V_R}\le13t.}
\]
因此，三阶近似及这个预测器的归一化误差在任意 \(t_R\downarrow0\) 下趋零，不再要求 \(t_R\log R\to0\)，也不需要 SQ 或四阶缺陷趋零的前提。这里的误差是除以 \(t^3V_R\) 后的绝对误差，没有再除以可能很小的 \(J_3(R)\)。完整推导分为 [FD](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/finite-strength-deletion-energy.md) 的全强度单侧删域界和 [UC](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/uniform-cubic-posterior.md) 的反向界／显式预测器。

另一份 [GW](../../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/growing-scale-defect-propagation.md) 证明，原四阶缺陷及三阶能量的小量可以传递到随小量扩大的一整段真实物理尺度。向小尺度传递时，实际 Ising 磁化率比较将 Binder 指数改进到 7、三阶能量指数改进到 8；向大尺度的比较常数不随尺度比增长。它还给出同时满足所列正测度与记录密度条件的标量例子，说明这些条件本身不足以补上任意坏尺度与既有 SQ 相交的缺口。

这些是原模型中的响应与尺度控制，没有证明固定正非 Gaussian 幅度或完整原题。全部成果和未付条件以下分开列明。

## 1. 原始目标、当前远端和同 unit 的写入边界

原题 要求原最近邻、零场、自由临界态的磁化场存在一个固定 \(\Delta_\sigma\in(1/2,1)\) 和固定正归一化 \(c\)，使所有实 mesh \(a\downarrow0\) 时，无需抽子列地收敛到唯一、非零、非 Gaussian 的 \(\mathcal S'(\mathbb R^3)\) 随机场。还需全部实 Schwartz 混合矩收敛、完整标量 OS 条件及 clustering、光滑离对角相关核、单位 Riesz 二点函数，以及每个适用的有限 Möbius 变换的协变性，包含特殊共形变换。

已有条件性矩桥、接触分类、Euclidean 对称和 OS 接口继续在各自已付假设下保留。本批没有把它们撤销，也没有把尚缺主 law 的条件桥计为固定纯幂全标度极限。最核心的缺口仍是固定纯幂、全部实 mesh 的唯一非零 law，严格正的非 Gaussian 幅度，以及完整特殊共形闭合。

接续基线是已实际发表、完整不可变回读的第二十一批提交 [434b5816](https://github.com/TheorySwampland/ising-model/commit/434b58166cc80fcf01d4a73bd02287a5b7e1cc16)。本批主要数学来源固定于远端 main 的 [a6b635ee](https://github.com/TheorySwampland/ising-model/commit/a6b635ee3226ae73f2ccac7c27933a2dcabcc96a)，观察时间为 2026-10-08 23:17:28 UTC。该快照的本 unit 完整树仍为 7a6898ed5d1f33028991edd728a75d9de154ebdc，含 457 个 blob、6 个目录。写新稿之前，隔离副本的全部 457 个 blob 与发表基线逐项一致，没有把旧会话的未发布内容当作恢复文件。

十三个现有 unit 均做了完整、不截断的递归树盘点。基线到来源 pin 有 39 个提交、778 个新增 blob、31 个修改 blob、零删除，合计 809 项 blob 变化；九个 unit 有变化。GitHub compare 的文件列表恰好截在 300 项，因此它没有被当作完整清单。独立核对使用 22 个不同的完整 unit 树，并重建其 474 个子树哈希。

| 现有 unit | pin 的 blob 数 | 基线后新增／修改 | 本批结论采用方式 |
| --- | ---: | ---: | --- |
| original | 327 | 0／0 | 入口全文、状态指定段；旧成果和仍开放的全 mesh／SCT 输入保留 |
| unit 2 | 174 | 0／0 | 入口全文、状态指定段；原奇记录与已有应力／查询接口保留 |
| defect | 661 | 0／0 | 入口全文、状态指定段；有序耦合偶矩和实际熵估计按原假设保留 |
| 3.3.1，路径末尾为 gpt-6-astra-pro | 1195 | 38／5 | P26 AN 主稿与审查全文；原 native 全实容量阈值和逐记录障碍用于重合及选路 |
| 3.3.2 | 966 | 30／5 | 最新入口／报告指定段，四份相关主稿全文；条件性 Dirichlet、有限输出及 quartic 结果不扩大范围 |
| 3.3.3 | 1369 | 381／3 | 选定容量、Harnack、原源律和 CT 等主稿／审查按精确范围核读；直接前提逐项绑定 |
| 3.3.4 | 423 | 62／6 | 入口和最新报告全文；链接证明链没有冒称本轮全部独审 |
| 3.3.5，本 unit | 457 | 0／0 | 完整字节基线与直接旧证明核读；仅此目录写入新批次 |
| 3.3.6 | 129 | 54／5 | 入口／最新报告、trace-spatial 主稿及审查、weak-allocation 主稿；观察对象分别保留 |
| 3.3.7 | 90 | 50／1 | 入口／报告、SD 与 cluster-flow 主稿及审查全文 |
| 3.3.8 | 103 | 47／2 | 入口／报告、RF 主稿及审查全文 |
| 3.3.9 | 75 | 34／1 | 入口／报告、删域几何与磁化簇主稿及两审查全文 |
| 3.3.10 | 112 | 82／3 | 入口和最新报告全文；tensor／谱尾接口保留其未付前提 |

表中的文件数是树身份信息，不是声称所有这些正文都已全文数学独审。每位读者的具体文件、行段、版本、角色及未读祖先记于 [来源记录](../../../../../matching-and-growth/peer334-batch22-intake/sources/input/batch22-source.json)。

独立并发观察随后读取到 main 90deb74b99565ced4f941b29e8a9e9c0ab797f87，本 unit 树仍完全相同；可见一个 main 分支、零 open PR、零 queued／in-progress／waiting Actions。进程的可见范围有限，这些观察不能证明旧后台终止，也不是锁。本轮继续只在隔离副本准备本 unit 的增量，并在真正发布前重新核对完整本 unit 树，使用最新父树和非强制 expected-parent 更新。任何本 unit 新变化都必须先核对，其他 unit 的并发变化必须原样保留。根指南的既有本地末尾换行差异只记录、不修补、不发布。

## 2. 保持不变的原概率对象

在原无限临界自由态中，令
\[
w_R(i)=e^{-|i|^2/(2R^2)},\quad
X_R=\sum_iw_R(i)\sigma_i,\quad
V_R=EX_R^2,\quad F_{R,i}=EX_R\sigma_i,\quad
\lambda_R=F_{R,0},\quad q_{R,i}=w_R(i)/\lambda_R.
\]
Binder 缺陷和原三阶能量为
\[
\delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2},\qquad
J_3(R)=\frac1{6V_R}\sum_{i,j,k}q_{R,i}q_{R,j}q_{R,k}
[-\kappa_4(X_R,\sigma_i,\sigma_j,\sigma_k)]^2.
\]
全部位置都是有序物理标记，重复标记不删除。固定 \(R\) 时源可和；先完成原自旋态与固定源的极限，再改变 \(R\)。

本批的实际单副本观察是
\[
Y_{R,i}(t)=\sqrt{tq_{R,i}}\sigma_i+Z_i,
\]
其中 \(Z_i\) 是与原自旋独立的标准 Gaussian 噪声。\(P_G\) 是实际条件期望的平方范数，\(P_{\rm lin}\) 是同一个记录中最佳线性投影的平方范数；两者之差记为 \(N_R(t)\ge0\)。既没有将原输出替换成相同协方差的 Gaussian law，也没有将双副本 allocation 观察换成这一记录。

有限图中置 \(A=\sqrt q\,G\sqrt q\)、\(f=\sqrt q\,F\)。原 Gaussian 卷积最大值 \(F_{R,i}\le\lambda_R\) 和真正自由子图上的 GKS 给出
\[
\|A\|\le1,\qquad q_iF_i\le w_i.
\]
这两个不等式对所有实 \(R\ge1\)、所有有限观察窗和真正自由外图成立，归一化始终使用原无限态的 \(\lambda_R\)。它们分别支付 FD 的维数无关预算，以及 UC 在线性回归后保留非负有效源的关键一步。

## 3. FD：保留精确删域费用，取消二阶损失

对固定删集 \(C\)，用真正删域自由自旋加 Gaussian 噪声作为替代输出，在删去的观察点只放纯噪声。记
\[
B_C=\sqrt q\,(G-G_{H\setminus C})\sqrt q,\quad
\Gamma_C=\operatorname{Tr}B_C^2,\quad
T_C=\operatorname{Tr}(B_C^2A),\quad
S_C=\operatorname{Tr}(B_CAB_CA).
\]
\(B_C\) 逐项非负，但不假定半正定。\(\Gamma_C,T_C,S_C\ge0\)，且后两者分别至多 \(\rho\Gamma_C,\rho^2\Gamma_C\)，\(\rho=\|A\|\)。令 \(\Xi_C-1\) 为“真正删域输出相对于原输出”的 \(\chi^2\) 散度。

二次统计量 \(Y^{\mathsf T}B_CY\) 的两个均值相差 \(t\Gamma_C\)。其原 law 下的精确方差由 Gaussian 配对项和四阶累积量组成；每个累积量系数非负，零场四阶符号给出
\[
\operatorname{Var}(Y^{\mathsf T}B_CY)
\le2(\Gamma_C+2tT_C+t^2S_C).
\]
在实际输出 law 中应用 Cauchy–Schwarz，得到所有有限 \(t\ge0\) 的
\[
\Xi_C(t)-1\ge
\frac{t^2\Gamma_C^2}{2(\Gamma_C+2tT_C+t^2S_C)}
\ge\frac{t^2}2\Gamma_C-t^3T_C-\frac{t^4}2S_C.
\]
当 \(\Gamma_C=0\) 时将有理式下界定义为零。后一步是全局有理不等式，不是把固定有限 Taylor 展开当成统一余项。

再按原有序端点概率 \(w_aw_bG_{ab}/V\) 抽取 sourced-plus-vacuum 完整 \(C\)，使用既有 NW／DE 的精确占据分解和三阶矩恒等式。乘 \(e^{-tq(C)}\) 时分别处理正负项，再从占据量中减去这笔真实 likelihood 费用。二阶 \(\Gamma_C\) 项以及三阶的 \(q(C)\Gamma_C,T_C\) 项恰好全部抵消，得到
\[
0\le\frac{N(t)}V
\le t^3J_3+
t^4\left\{\frac{\rho a_3}{1+t\rho}+\frac12ES_C\right\}
\le t^3J_3+2t^4\rho^4.
\]
这里 \(a_3=f^{\mathsf T}A^2f/V\)。有限窗、固定源外体积极限以及增加观察坐标的 \(L^2\) 投影分别通过后，原模型取 \(\rho\le1\) 即得全实尺度界。

FD 本身只支付这一单侧上界。它不提供 \(\Xi_C-1\) 的固定正强度上界，不能单凭删域 covariance 小量推出 likelihood 接近一。它的独立结论和范围在 [FD review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-finite-strength-deletion-energy.md) 中完整保留。下面的反向结论属于单独的新 UC 推导。

## 4. UC：实际三阶预测器及统一反向界

令 \(b_t=(I+tA)^{-1}f\)。由 \(q_iF_i\le w_i\) 有 \(Af\le f\)。在 \(0\le t<1\) 中分组 Neumann 级数，得 \(b_t\ge0\)；再由 \(f-b_t=tAb_t\ge0\)，得 \(0\le b_t\le f\)。\(t=1\) 由连续性取得。这不是断言逆矩阵对任意向量都逐项保正。

因此，减去最佳线性预测器后，参与四阶累积量的有效自旋源
\[
X_t^{\rm eff}=X-t\sum_i b_{t,i}\sqrt{q_i}\sigma_i
\]
仍由 \((1-t)w_i\le w_i^{\rm eff}\le w_i\) 控制。定义
\[
a_{ijk}=-\kappa_4(X,\sqrt{q_i}\sigma_i,
\sqrt{q_j}\sigma_j,\sqrt{q_k}\sigma_k)\ge0,\qquad C_t=I+tA,
\]
\[
H_t=\frac16\sum_{i,j,k}a_{ijk}
\bigl[Y_iY_jY_k-(C_t)_{ij}Y_k-(C_t)_{ik}Y_j-(C_t)_{jk}Y_i\bigr].
\]
这个多项式按**实际观察协方差**正规排序。将原线性预测 \(L_t\) 与其结合，取
\(\widehat X_t=L_t-t^{3/2}H_t\)。

四阶符号及有效源比较给出
\[
E[(X-L_t)H_t]\le-(1-t)t^{3/2}VJ_3.
\]
实际非 Gaussian law 下，线性项与三次正规排序项并不自动正交；上述恒等式明确保留了这一交叉项。

对 \(EH_t^2\) 逐项展开，得到六个全交叉配对项、九个“交叉 covariance 乘四阶 cumulant”项以及一个六阶 cumulant 项。中间九项非正。六阶项只用普通有限自旋 Wick 上界控制，不假定高阶 cumulant 符号。主稿由有限 current 源切换重建六点配对上界，并包含重复点。

会造成 trace 损失的内部收缩由四阶逐点式另行支付：
\[
a_{ijk}\le2f_iA_{jk},\qquad
p_k=\sum_{i,j}a_{ijk}A_{ij}\le2(A^2f)_k,\qquad
p^{\mathsf T}Ap\le4V.
\]
于是
\[
EH_t^2\le V\{[(1+t)^3+3t^3]J_3+3t^3\}.
\]
Cauchy–Schwarz 立即给出显式反向界
\[
\frac{N(t)}{t^3V}\ge
\frac{(1-t)^2J_3^2}{[(1+t)^3+3t^3]J_3+3t^3}.
\]
与 FD 上界结合即得报告开头的 \(11t\) 双侧误差；直接展开实际预测误差平方得到 \(13t\)。

完整观察上的三次多项式还需要收敛证明。仅知道系数张量属于 \(\ell^2\) 不够；UC 同时控制逐窗张量差和内部收缩尾，以 \(2A^2f\in\ell^2\) 作支配，证明有限窗多项式在实际输出的 \(L^2\) 中为 Cauchy。再与条件期望、线性投影各自的 \(L^2\) 极限结合，得到实际完整预测器。没有交换无穷维 likelihood 的强度导数和体积极限。

先前 PE 给出的是其原 SQ／对数窗口内的双侧近似和特定 noise-normal-ordered 表示。旧证明仍有效；本批新控制使用不同的 covariance-normal-ordered 多项式及精确六阶预算。UC 的新范围不追溯写入旧 PE 文件。

## 5. GW：小缺陷和小三阶能量的增长尺度窗口

### 向大尺度传递时不再支付增长前因子

原四阶缺陷的未归一化量是同一个正测度的 Gaussian Laplace 变换：
\[
K_R=\sum_{x_1,\ldots,x_4}[-U_4(x_1,\ldots,x_4)]
e^{-\sum_i|x_i|^2/(2R^2)}.
\]
3.3.8 RF 已使用这一正测度机制和固定比率 Hölder 比较。本批改为在中间的目标尺度归一化两端，从而对任意 \(b\ge1\) 得到常数与 \(b\) 无关的
\[
\boxed{\delta_{bR}\le64\,\delta_R^{1/(2b^2-1)}.}
\]
因此若 \(L=\log(1/\delta_R)\to\infty\)，可在整个 \(1\le b\le b_R\)、\(b_R^2=o(L)\) 上一致传递缺陷趋零，而不只传递一个固定尺度比。各固定阶 \(\log R\) 导数也在同一窗口趋零。

### 平移中心与实际临界输入支付向小尺度的指数

把四个点的共同平移变量单独求和，得到
\(K_R\asymp R^3\widetilde K_R\)，其中 \(\widetilde K_R\) 非减。3.3.3 CT 已证明原模型全实范围的尾部比较；将其在 Gaussian 源下求和得到
\[
\lambda_{br}\le Cb^2\lambda_r,\qquad V_{br}\le Cb^5V_r.
\]
与平移中心的三个体积幂结合，得
\[
\boxed{\delta_r\le C(R/r)^7\delta_R,\qquad R\ge r\ge R_0.}
\]
这一步使用的是已审过的实际临界磁化率输入，未假定未知纯幂律。只用一般 Gaussian Fourier 比较时可得指数 9；本稿保留其一般范围，并将原 Ising 结论改进为 7。

对三阶能量，展开平方得到一个固定的五位置正测度。令 \(j_R=\tfrac32J_3(R)\in(0,1]\)，同样有
\[
j_{bR}\le2^{15/2}j_R^{1/(2b^2-1)},\qquad
J_3(r)\le C(R/r)^8J_3(R).
\]
归一化是 \(\lambda_R^3V_R\)，不能直接搬用 Binder 的归一化指数。三阶能量和五位置展开本身是 TE／DE 的既有对象，本批增加的是增长物理尺度上的比较。

### 从原 SQ 出发的一段真实尺度

保持 RC／IB／TE 原来已经固定的同一个 SQ 列表。若其中 \(s_n\to\infty\)、\(\delta_{s_n}\to0\)，令 \(L_n=\log(1/\delta_{s_n})\)。对于任意
\(\omega_n\to\infty\)、\(0<\omega_n<L_n\)，在
\[
\mathcal I_n=
\left[
\max\{R_0,s_ne^{-(L_n-\omega_n)/12}\},\
s_n\sqrt{L_n/\omega_n}
\right]
\]
中，有 \(\sup_{r\in\mathcal I_n}J_3(r)\to0\)。这是先在原 SQ 使用已有的 \(J_3(s_n)\le C\delta_{s_n}^{2/3}\)，再由本批全实尺度比较传递，没有重抽尺度或改换源律。

结合 FD，对任意 \(\tau_n\downarrow0\)，
\[
\sup_{\substack{r\in\mathcal I_n\\0<t\le\tau_n}}
\frac{N_r(t)}{t^3V_r}\longrightarrow0.
\]
UC 另使该窗口中的三阶能量近似及新显式预测器误差具有同一任意趋零强度范围。GW 本身只采用已独审 FD 作为响应前提，不依赖后来形成的 UC。

这个结论仍有方向性：它从已经选定且缺陷趋零的 SQ 尺度出发。另考虑任意 \(R_n\to\infty\)、\(\delta_{R_n}\to0\) 的坏尺度序列，重新记 \(\ell_n=\log(1/\delta_{R_n})\)。要将其缺陷趋零传到不变 SQ 中的 \(s_n\)，下列条件分别充分：
\[
\ell_n-7\log(R_n/s_n)\to\infty\quad(s_n\le R_n),
\]
或 \(\ell_n(R_n/s_n)^2\to\infty\)（\(s_n\ge R_n\)）。应用 SQ 的渐近定理时还保留 \(s_n\to\infty\)；若选择交替落在两侧，则在各无限子列采用对应条件。这些不是相交的必要条件，尚未对原 SQ 的实际间隔证明。

### 正密度仍不足以支付尺度相交

GW 构造一个共同的平滑 susceptibility／variance 标量体系，满足滑动幂二界、所有固定阶归一化导数界、原始与去平移体积后的正 Laplace 表示、缺陷导数界，以及同一 susceptibility 真正严格记录集合的正对数下密度。其记录尺度上缺陷有正下界，但长平台中心处缺陷趋零，且两侧记录集合都落在本批传播窗口外。

这是所列确定性条件不足以推出相交的完整例子，没有构造 Ising covariance、DLR 态、原 \(H(r)\)-SQ 或三阶张量，也不是原题反例。3.3.7 SD 的正密度定理仍有效；它对应的记录集合与本 unit 的 SQ 没有被自动识别。完整原题需要额外的实际模型关系或适用的间隔估计。

## 6. 容量路线的封闭记录及同行增量

### 一个常数因子改进不能消除 bubble 损失

另一个方向尝试加强原第一 sourced current 的正分量 \(T\) 的两点访问上界。旧 complete \(C\) 的预算是
\[
P(i,j\in T)\le P(i,j\in C)\le
U_{ij}:=\frac{2F_iF_jG_{ij}}V.
\]
候选替换量为 \(L_{ij}=Q_w(i,j)/(2V)\)，其中
\(Q_w(i,j)=-\kappa_4(X,X,\sigma_i,\sigma_j)\)。
候选 \(P(i,j\in T)\le L_{ij}\) 仍未证明。

采用 3.3.3 已证明的 repeated-port singleton-product Harnack，本次闭合计算给出
\[
Q_w(i,j)\ge2G_{ij}\max(F_i^2,F_j^2)\ge2G_{ij}F_iF_j.
\]
所以 \(L_{ij}\ge U_{ij}/2\)。对于任意确定性非负观察权，使用原源容量核 \(VG_{ij}/(F_iF_j)\)，逐项有
\[
\tfrac12E_U\le E_{\min(U,L)}\le E_U.
\]
即使将来证明了候选概率上界，这种逐点替换也只能改善旧确定性能量代理一个常数因子，不能改变 bubble 幂或尺度指数。它没有给真实随机能量下界，也没有否定仍有用的质量相关目标
\[
E I_K((w/\lambda)\mathbf1_T)
\ \stackrel{?}{\le}\
\frac{CR^3\mathcal B_R}{\lambda_R^2}\,
E[(w/\lambda)(T)].
\]
完整闭合记录、四个直接前提及其非作者复核原文保存在 source；不用只保存一个“尝试失败”的标签。

本批还核清，3.3.1 P26 AN 已在原 native \(S\) 上发表全实尺度容量阈值，其机制与上一批保留的未审探索重合；3.3.3 SMC 的同 SQ Binder 幂率也已在第二十一批准确归属。因此本批不把该旧探索的范围整理重新包装成新下界。旧树族虽能使某些叶质量比较失败，却没有使实际 \(T/C\) 源容量比消失；原 cubic 上的稀有条件记录反例只阻断逐记录比较，不能当平均律反例。

### 其他实际核读内容的用途

| 来源 | 已核读、可用的界限 | 没有因此获得的输入 |
| --- | --- | --- |
| 3.3.2 ICM、TO、QL | ICM 是条件性 continuum occupation-to-Dirichlet 接口；TO 控制至多两个实际观察坐标的 likelihood 上界；QL 保留固定有限 quartic 展开 | 不把固定有限系数计为统一强度余项，不把两观察点结果计为完整输出定理 |
| 3.3.3 CT、singleton-product Harnack | CT 的实际全实磁化率比较进入 GW；完整 repeated-port Harnack 进入容量封闭记录 | 没有额外假定整体 current FKG 或删域事件随机单调性 |
| 3.3.3 PR／PRW、forest VAR／FSR、DX | 指定 H／SQ 的原同一条件 current kernel 下的密度传递、forest 偶质量与共享费用、指定小 bulk 强度的实际双向 \(\chi^2\) 消失，均按原条件保留 | 不是重新配对 current law 的比较；forest 恒等式不自动延伸到 cubic；native 初始击中项仍未付 |
| 3.3.4 最新报告 | 原 stopped RN、nonbridge 熵成本和 strong-anchor 的已付部分 | source-active、weak-anchor 以及跨尺度 UI 仍缺；有限可变图反例不否定固定 cubic 模型 |
| 3.3.6 weak allocation／trace-spatial | 双副本 BSC 的 even 观察和实际空间 trace 兼容性 | 它们不是 UC 的单副本 Gaussian 后验定理，均不作为本批 FD／UC 前提 |
| 3.3.7 SD／cluster-flow；3.3.8 RF | 真实记录密度、普通 FK 短配对方差；正四阶测度及固定比率／导数控制 | 记录密度不等于原 SQ 间隔界，短配对方差小不支付全部大簇补偿 |
| 3.3.9 删域几何与磁化簇 | 实际 complete 簇的直接源占据和细管质量趋零；可能的四阶幅度主要留在删域后的 complement response | 不可丢掉 prediction 与 boundary covariance enhancement 的差；原 3.3.5 NW 的更精确 two-visit 式未被替换 |
| 3.3.10 最新报告 | 精确 auxiliary 表示、loop-source 接口与所需谱尾条件的分类 | 统一非零 tensor amplitude、trace／Weyl／SCT 和更强谱尾仍未付 |

在准备期间，另读取到 main [02d5dfbc](https://github.com/TheorySwampland/ising-model/commit/02d5dfbcbc85e22ee6fd5efbf5c3e5af362fdb1c)。它比来源 pin 又多四个提交。root 全文读取了其中 3.3.3 的 [root-mass FK/current attachment](https://github.com/TheorySwampland/ising-model/blob/02d5dfbcbc85e22ee6fd5efbf5c3e5af362fdb1c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-mass-fk-moments-and-current-attachment.md) 和 3.3.2 的 [adaptive vacuum exploration](https://github.com/TheorySwampland/ising-model/blob/02d5dfbcbc85e22ee6fd5efbf5c3e5af362fdb1c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/adaptive-vacuum-exploration-count.md) 两份主稿，未把其链接审查或祖先冒称新全文读取。

前者给原 FK root-mass 倾斜的矩预算，并把一次 current-to-FK 的空间包含表示为真实 crossing 边计数的 Laplace 因子；所需边界接附计数紧性仍缺。后者允许根据完整第一 current 及已完成 vacuum 分量选择自适应 seed，给出原完整 \(C\) 的 vacuum 分量数下尾 \(P(K\le N)\le C\sqrt{N/\Lambda_R}\)（同一指定 SQ，概率截在一）。计数包含孤点，不等于指定平面的质量或宏观分叉数。二者作为下一步选路来源，不反填为本批冻结证明的前提。

随后只读观察到 [2fb25bea](https://github.com/TheorySwampland/ising-model/commit/2fb25beaf5786d42a502d798d1b724bf7f97befc)，比上一个观察多五个提交、88 个文件变化，本 unit 的已发表树仍为同一个 7a6898ed5d1f33028991edd728a75d9de154ebdc。限定增量核读完整读取了 3.3.2 BQC、3.3.6 GO／VO 三份主稿及 3.3.4／3.3.9／3.3.6 的三份最新报告；332 status 和入口只读来源清单所列段落，链接 reviews 未读。该核读的原文身份、实际行段及完整 findings 归档于本批 source。

BQC 把上述原 complete component 的真空分量数下尾推进到全部实尺度，其归一化由原 Gaussian bubble 比给定，仍未把分量放到指定平面，也没有支付正非 Gaussian 幅度。GO／VO 确定了双副本 allocation 的有限对角观察优化及非负线性方向的 constrained precision energy；它们的物理变量和信号与 UC 不同。GO15 也明确证明了本批 GW 经 CT 使用并归功的同一个全实磁化率滑动幂二输入，因此这里记录实际重合，不宣称该输入属于本批首创。GO／VO 不含本批四／五位置增长尺度传播或单副本 Gaussian 三阶估计器的完整定理；这只是指定已读文本的比较。

较晚的 3.3.4 报告给出无需旧 anchor 的实际局部 TV 预算，同时保留原 law 下未付的 transverse occupation remainder；其 logistic 正幅度结果仍限定于所列 allocation 子类。3.3.9 报告给出实际温度窗口、四瓣 FK 残余方差及完整 current 交叠的额外真空代价，仍未支付固定正 Binder 幅度或所需同源平均反向比较。上述较晚增量用于路线与范围核对，不反填为 FD、UC、GW 已冻结证明的新前提。

## 7. 归属、独审与实际执行

FD 与 UC 作者为 root。GW 作者为 response_frontier22 和 root：前者提出并完成增长比率插值、平移中心与五位置能量方法；root 在全文阅读第一稿后加入 CT 的 7／8 指数改进、滑动幂二标量例子及 SQ 邻域／FD 接合。双方作者核验均不算独立审查。

FD 已由 source_audit22 完成逐式、逐段的非盲非作者审查，精确对象和直接旧来源见独立 review。容量封闭记录由 capacity_frontier22 撰写，source_audit22 已完整审查 CP1–CP8、极限及 CP9 的未证范围；它没有独审作者的有限程序。GW 的完整非作者审查由 capacity_frontier22 完成，UC 的完整非作者审查由 source_audit22 完成，三篇主稿均无必改数学项。[GW review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-growing-scale-defect-propagation.md) 绑定 40,715 B／1,018 LF 的最终第二稿，[UC review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-uniform-cubic-posterior.md) 绑定 15,968 B／278 LF 的作者稿。收到作者提纲的审查明确称非盲，没有把来源核对算作另一票数学复核。

最终报告范围另由新线程 batch22_report_review 直接核对当前报告、三篇主稿及各自 review、容量闭合记录和本批导航增量。该复核已指出并要求修正从 SQ 邻域切换到任意坏尺度时的对数符号，以及“充分”与“必要”的区别；当前文字已明确重设 \(\ell_n=\log(1/\delta_{R_n})\)。其最终冻结和完整读取边界见 [报告复核](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-22.md)。这项报告／范围检查不冒称对全部旧前提的又一轮数学独审。

FD、UC、GW 三份主证明均为解析推导：没有为它们运行数学程序，没有重跑旧 checker，也没有使用数值临界指数。容量候选在解析封闭之前进行了四次精确有限脚本执行，覆盖 18 个源律 fixture、9 个单正分量矩阵 fixture、3 个双 current 矩阵 fixture、3 个非均匀耦合 fixture；另有一次只打印两个固定 query 矩阵的诊断。整数 current 的边重数按奇偶／正支撑类别精确求和，使用有理数，没有截断或模拟。指定样本未发现反例，仍不证明候选无限族不等式。脚本、输出、范围和执行记录原文均归档，不把其他审查者未重跑的计算写成独立验证。

字节、Git blob、SHA-256、JSON、链接与完整 tree 核对只验证资料身份，不是数学检验。仅本 unit 的新稿、审查、来源和报告写入，并更新本 unit 五项导航／缺口文件；已发表的旧主证明、旧审查、check、同行和根文件保持原字节。本文不预登记远端提交成功；实际发表身份以非强制更新之后的不可变 commit 及完整读回为准。

## 8. 已付与未付边界、下一条实际目标

| 问题 | 本批之后的准确状态 |
| --- | --- |
| 实际删域 likelihood 的维数无关下界 | FD 已给全有限强度二次能量及精确三阶修正 |
| 完整 Gaussian 观察的三阶能量和预测器 | UC 给全部实尺度、任意趋零强度的统一误差，不需 SQ |
| 原小缺陷／小三阶能量的物理尺度范围 | GW 给增长比率窗口、Binder 向小尺度指数 7 和能量指数 8 |
| 用正对数密度自动解决坏尺度选择 | 所列标量条件不足；原 SQ 的所需实际间隔界仍未证 |
| 通过 cumulant 逐点代理去掉 capacity bubble 损失 | 已证明该替换最多改善常数；真实随机质量／能量关系仍值得攻击 |
| 固定正 Binder、原 native 容量或正三阶幅度 | 仍缺；第 21 批可趋零的容量／Binder 下界保留 |
| 固定 \(\Delta_\sigma\)、固定纯幂、全部实 mesh 的唯一非零 law | 仍缺 |
| 原题全部矩、OS、光滑相关与完整 Möbius 联合闭合 | 旧条件性桥保留，主 law 和特殊共形输入未齐，原题未解决 |

目前最有区分力的下一步是控制**真实随机分量的质量与能量的相关性**，或支付 GW 所列的原 SQ 间隔条件。单纯优化确定性两点代理已受到本批 CP 的常数因子限制；继续从普通记录密度推出全尺度也被所列标量例子阻断。新 UC 将任意趋零强度下的非线性响应识别为同一个 \(J_3\)，使以后提出的正响应见证能在不承担旧对数窗口损失的条件下接受核验，但它本身没有制造这样一个正见证。
