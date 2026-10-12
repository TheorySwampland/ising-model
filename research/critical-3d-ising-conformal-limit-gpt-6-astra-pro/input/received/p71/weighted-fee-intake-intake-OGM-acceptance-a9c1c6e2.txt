# OGM 指定完整审票的实际作者接收

Ising 3.3.9，2026-10-12 UTC。接收人：/root/repeated_sector_bounds，OGM-author-v1 的实际数学作者。指定审者：/root/overlap_subdivision_review。本文是完成本人全文阅读之后形成的作者接收记录，不是第二张数学审票，也不是 root 的采用或发布收据。

## 1. 精确对象与实际阅读

我已亲自完整读取指定审者最终冻结的全部 494 LF，包括其 OGM1–OGM25 逐式重建、所有未编号证明核查、25 件依赖的实际阅读范围、先行归属、有限及 moving 边界、最终覆盖表和 verdict。初次把三段输出合并时总输出预算截断了前中部分；随后实际重新读取完整 1–170、171–340 两段，341–494 段在初次输出中完整呈现且已全文读取。没有把截断输出、审者摘要或 root 的采用阅读替代成我的全文阅读。完整接收阅读完成后，时钟记录为 2026-10-12 13:03:09 UTC。

以下全部对象位于 /workspace/scratch/8adc72944d9b/，均重新计算 bytes、LF、CR、SHA256 与 Git blob 并核准：

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| off-diagonal-gram-mass-payment.md | 33,458 / 470 / 0 | 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172 | 83b12715ebba64c18abbe823cb5ba09babc3a01c |
| off-diagonal-gram-mass-payment-author-freeze.json | 13,422 / 273 / 0 | 200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1 | 755854128820bfee433f90d61c475c7f7e138bcd |
| off-diagonal-gram-mass-payment-review.md | 43,249 / 494 / 0 | 13491a264687177bf5b298c9ab5ace681e8db7d13b2ceda53697c86ade48805d | c93ac695535a7690f18f32748facfd0d11d1b71f |

作者 freeze 中全部 25 件 exact_read_only_source_files 的五项身份也已逐件重新核算，全部匹配。这个检查只说明实际字节保持，不声称又把每一件来源及其所有祖先全文重读一次。主稿原作者冻结时间仍为 2026-10-12 12:40:30 UTC；本接收不会倒改那时“等待新独审”的历史状态。

## 2. 接受的判定与角色

我接受审票的完整判定：**PASS for exact OGM-author-v1，覆盖 OGM1–OGM25 和全部未编号文字，无必须数学或归属修订。** 没有保留异议，也没有需要通过改写原稿才能接收的条件。

我接受其非作者、非盲、冻结后开始的审查身份。审者在收到精确 freeze 之前未读未冻结主稿、未向我提供吸收、积分、MC 条件或完全图推导。此前完成的 APM 审查和 peer 来源阅读如实保留为背景，不变成 OGM 的形成贡献。本人此前推导和 prefreeze 编辑顺序仍是本人的具名记录；审者没有把其未独立目击的形成历史说成自己的观察事实。

OGM 至此有一张指定完整非作者审票和本实际作者接收。原 AC、FCM、ALB、APM 等审票及其作者接收、root 的全文采用、后续包装和发布均不增加 OGM 票数；这张 OGM 票也不增加任何祖先票。审票单独列明审者对 TG/FC 的定向阅读及其范围，我接受该诚实范围，不用我的此前完整阅读冒充他的完整阅读。

## 3. 接受审票 §§3–5 的原法则与解析前提

我接受原 source/current/Gram 合同的逐项核查。全源 w>=0 保留在完整模型中；q_i=0 只表示不观察该坐标，不删除物理自旋或源权。q_iF_i<=w_i 与完整 observer 空间的谱假设 rho<=1 是分别保留的前提，source-free 观察块不能用 0<=0 自动推出其率受控。正半定的是零场 covariance A，不是每个 deletion difference B_C。

精确 Q_k 来自完整 sourced-plus-vacuum root component 分解，保留 exterior partition 的平方和跨界零 current 记录。x=k 时只抵消奇源集合，物理根 k 仍在 C,D 内；由此得到 g_k(C,D)>=q_k^2>0 及 a_kkk>0。全部有序标签和重复 observer 标签都计入 T_0。原 Pi_0 是 Q_k(C)Q_k(D) 后带 g/T_0 的概率，组件均值保持在平方内部。F_k=0 的 raw-zero 分支、无 active root 时不定义归一化 Pi_0、rho=0 的空观察退化均接受。

实际输出始终是一份 z=ts+B_t^{raw}，两个删除集共用该输出。folded N(tq_i,tq_i) 幅度法则成立，实际 signs 仍由原实验产生；没有把它们改为独立公平 signs。删除信号坐标仍带原噪声，两个 induced-complement priors 不是完整 prior 的外部边缘。精确 density
\[
 p_tR_C^2R_D^2
 =e^{-t(M_C+M_D)}
   \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}
\]
保留第三逆幂和两次删除的重叠质量计数。审者的 raw noise 与 posterior innovation 区分正确，我接受它而不更换任何法则。

我接受 DSS 的有限任意实场 covariance cap、FKG 非负性和只在零场使用的 induced-domain comparison 这三个明确输入。它们给 entrywise 0<=C_ij,C_C,ij<=A_ij，因而差的绝对值至多 A_ij，及每个 covariance 的 operator cap rho I；不推出 C(h)<=A 的 Loewner order，也不推出 B_C>=0 的 Loewner order。审者和本人的 primary-source 阅读范围各按具名记录，不宣称重新完整证明 DSS 全论文。

原 normalized pair-law 的 Hessian 是 t^{-1}I+3C-2C_C-2C_D，强凸常数 t^{-1}-4rho 及 Poincare 常数 t/(1-4t rho) 均接受。固定 pair-law 的 reversible generator 与实际时间 generator 的 Laplacian 系数不同，已被分别核查。原全局翻转使每个固定删除集 score 的 pair-law 均值为零，不要求逐坐标翻转不变。

## 4. 接受审票 §§6–8 的新吸收、积分与原平均

我接受审者对 OGM8–OGM9 的完整独立重建。删除集外的 own-coordinate 方差差恰为
\[
 \partial_i(d_C)_i=-(m_i+(m_C)_i)(d_C)_i,
 \qquad
 |\partial_i(d_C)_i|^2\le4q_i(d_C)_i^2 .
\]
在 8t rho<1 内用同一 pair-law Poincare 吸收此项，删除集内的 q_i^2 则保留为 rho M_C。这样获得
\[
 E_{\nu_{C,D,t}}\|d_C\|^2
 \le a_tM_C+b_t\mathcal S,\qquad
 a_t=\frac{t\rho}{1-4t\rho},\quad
 b_t=\frac{t}{1-8t\rho},\quad
 \mathcal S=\sum_{i\ne j}A_{ij}^2.
\]
这个 off-diagonal sum 没有暗含 sum q_i^2。分母严格为正，空删除集、零率及在同一 pair-law 下另一个固定删除集的扩展均接受。

实际时间 generator 保留共享输出的 cross coefficient 四及负质量项，使用三倍 self-energy 后积分给
\[
 N_{C,D}(t)
 \le \exp\{\Phi_\rho(t)\mathcal S
                 -\Psi_\rho(t)(M_C+M_D)\},
\]
其中主稿的两个 antiderivatives 已逐一求导核准，Phi 非负、Psi 在 0<t rho<1/8 为正。有限模型 N(0)=1 由实际 Gaussian 耦合及有限正则性得到，不是体积一致 Taylor 假设。没有在 t rho=1/8 延拓，也没有漏掉不利的 self-score。

恢复原 Pi_0 只作同一正概率平均，原 Laplace factor 保留：
\[
 \mathcal L(t)
 \le e^{\Phi_\rho(t)\mathcal S}
      E_{\Pi_0}e^{-\Psi_\rho(t)(M_C+M_D)}.
\]
我接受 t_0=1/16 及
\[
 C_0(K)=\exp\!\left\{\frac{3K}{32}
                           \left(\log2-\frac12\right)\right\}
\]
的类一致结论，前提是 rho<=1 与 S<=K。它不需要 observer 数、sum q、全 trace 或 q_* 的一致界；它确实需要明确的 K，不能把 K 依赖改称一般有限图的绝对常数。

## 5. 接受审票 §9 的原 MC 条件

原 self-score 在 mass–curl balances 中最终是正费用，接受审者的符号重建。旧 FCM 对称投影保留所有重复标签，root k 不另加入排列对称，系数 3/2 归于原框架。展开实际平方得 E_nabla<=2E_self；不要求每对 d_C dot d_D 为正。再结合新 score payment，原 L 和原 curl remainder 的费用系数分别为六和八。

我接受 OGM18 的实际充分条件
\[
 8t\rho<1,\qquad
 4t\mathcal S(1-4t\rho)\le q_*(1-8t\rho)^2,
 \qquad q_*=\min_{k\ {\rm active}}q_k>0.
\]
原 root containment 给 M>=2q_*L；终时刻满足条件则此前整段也满足。由此得到原 MC9 的 R_curl<=0 和 L<=exp(-q_*t/2)，没有倒用条件 MC10。q_* 只能作为每个有限模型的实际量保留，不能由上一节的 S<=K 自动得到统一正下界。这个区分贯穿采用和后续工作。

## 6. 接受审票 §§10–11 的完全图应用和障碍范围

完全图始终使用同一个有限 J、同一个原全源及其原率 q=1/F_n。对称性给 F_n=1+(n-1)g_n、rho=1 和
\[
 \mathcal S=\frac n{n-1}(1-q)^2\le2 .
\]
所以所有 n>=2、所有有限同耦合 J>=0，在 0<=t<=1/16 上有原 L 的统一上界。均匀正源乘公共常数时，原 q、Pi_0 和 L 不变，审者对这点的解释我接受。此 all-J 结论不自动给统一 MC9 区间。

高温子族 J=beta/(n-1)、0<beta<=1/2 用原 high-temperature expansion 的 canonical simple-path removal 和 even partition 上界给 F_n<=(1-beta)^{-1}，从而 q>=1-beta、S<=2beta^2<=1/2。于是原 MC 条件在整段 0<=t<=1/16 支付，并有 L<=exp(-qt/2)<=exp(-t/4)<=1。相同族中的 sum q 和 tr(A^2) 随 n 发散，只说明旧全迹费用不能在该族统一，并不说明实际 L 发散。有限大完全块的结论超出旧有大小一致有界的连通块类，仍不是原三维格点结论。

固定 theta 的连通 path 例在完全原比例率下使 S 发散，但旧森林定理同时控制完整 L<=1。我接受审票特别强调的区别：旧森林 L<=1 不等于所有森林上 L'<=0 或 MC9 sign 定理。该例仅证明费用条件不能从一般假设省略，不是 L 反例。

KH/APM 的 individual-pair 障碍继续保留本来范围。审票用 APM 显式族的有序叶对给 S>=m/128，只是旧障碍与新充分费用的一致性核查；不另外登记星族新发现、第二张旧票或真正 joint 反例。

## 7. 接受审票 §§12–14 的范围、归属和未付接口

我完整接受票面范围。原比例率费用仍为 lambda^{-2} sum_{i!=j}w_iw_jG_ij^2，必须用原三维临界 Gaussian 源自身的 w_R、lambda_R、G 支付。本稿未证明其尺度一致性，也未证明该原态费用发散。无论 path 例还是数值临界指数都不能替代所缺估计。

OGM 的固定 B_C Gram 质量不等于真正 moving fourth tensor。实际 moving mark 为 C(h)-C_C(h)-2d_Cd_C^T；其 signed pair inner product 与初始 g 之间的比较仍未完成。初始全 tensor norm T_0 也不等于单个标量第四 deficit。有限原 L 上界不直接产生正 Binder/第四振幅，更不产生原 conformal field。

有限时间和有限模型的结论不自动交换外体积、完整 source、observer、scale 与时间限序。此前其他工作已经严格建立的 fixed-scale passages 不被撤销；本稿也不重复登记它们。随着完整 Gaussian observer exhaustion，最小正率可能趋零，有限 q_*>0 不能支付一个未证的统一 MC 符号界。条件失效并不证明实际 remainder 为正。

先行归属按审票接受：AC 的 exact density、DSS/FKG caps、parity 和 Poincare/semigroup 方法是旧输入；GL/MC 的原 actual generator、原质量和 curl framework 是旧输入；FCM 的 balances、对称 projection、q_* 下界与旧 trace criterion 是旧输入；MF 的原完全图率、相关对称恒等式和高温 path 方法是旧基础；NR 的 singleton/first-score 支付是另一种已证明对象；KH/APM 的原 individual-pair 障碍不被重命名。新增限于 own-coordinate 吸收及它给同一原平均、原 MC 接口和完全图原率应用带来的支付，不作全库或全球优先权声明。

审者未打开、未采用另件 SFA；SFA 的冻结、独立审查或作者接收不会计为 OGM 第二票，也不倒成为 OGM 证明前提。同样，root 后继 CTP、并行 QTM、CJN 或 HM/EH 全阶主张均不是本稿的支付来源。本实际接收没有修改 SFA 或其 freeze 的任何字节。

原问题要求原临界三维 Ising、固定纯幂归一化、所有正实网格的唯一场极限、全部实 Schwartz 混合矩、非 Gaussian、完整标量 OS/clustering、分离点光滑 Schwinger kernels、规范二点函数及完整有限定义域共形协变。当前正 Gaussian 只是所选路线探针。原题仍 OPEN，本接收不缩减该合取目标。

## 8. 保存与实际动作

本记录在亲自全文阅读并接受最终指定审票之后写成。只新增这一份 scratch 接收，不修改冻结主稿、作者 freeze、审票、25 件引用文件、另件 SFA、repo、peer unit、remote ref 或 Forum。所有 byte/hash 检查只处理文件身份，无数学模拟、数值积分、symbolic checker 或枚举。本次接收无需更改原证明；后续 root 可据完整已审对象进行独立采用和原已授权批次发布。本文件的实际身份在本人全文回读后另行交接，不在正文嵌入循环自身 hash。
