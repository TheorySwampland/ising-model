# OGM-author-v1：原 actual Gram 质量的完整指定非作者审查

Ising 3.3.9，2026-10-12 UTC。审者：/root/overlap_subdivision_review。数学作者：/root/repeated_sector_bounds。本票是非作者、非盲、冻结后开始的完整数学审查。

## 1. 判定与精确绑定对象

**PASS：精确 OGM-author-v1 的 OGM1–OGM25、全部未编号证明、退化情形、来源声明及范围段落，在下文明确的继承有限 Ising 前提下通过。没有必须修改的数学或归属问题。**

通过的核心是：在不改变原完整 source-plus-vacuum current 法则、原 Gram 概率或实际共同 Gaussian 输出的条件下，利用删除集外的 own-coordinate 方差恒等式吸收原先的对角 trace 费用，得到带明确 off-diagonal 费用的正时间上界。若一个有限模型类满足 \(\rho\le1\) 与 \(\mathcal S\le K\)，则 \(t_0=1/16\) 和只依赖 \(K\) 的 \(C_0\) 控制原 \(\mathcal L(t)\)。本票同时通过稿中保留实际 \(q_*\) 的 MC9 充分条件，以及使用同一有限耦合下原比例率的完全图应用。

这不把 \(\mathcal S\le K\) 从假设中消去，不证明一般有限图的绝对 joint 上界，不支付原三维临界 Gaussian 源的尺度一致费用，也不把固定初始矩阵的 \(\mathcal L\) 识别为 moving fourth tensor。原正第四振幅及原 all-real-Schwartz 非 Gaussian conformal-limit 合取目标仍未由本稿解决。

全部冻结对象位于 /workspace/scratch/8adc72944d9b/：

| 对象 | Bytes / LF / CR | SHA256 | Git blob SHA1 |
| --- | ---: | --- | --- |
| off-diagonal-gram-mass-payment.md | 33,458 / 470 / 0 | 010fbe8794ed4482507d10467ee5faf95a454bd8a61b2f6954ecf5236b098172 | 83b12715ebba64c18abbe823cb5ba09babc3a01c |
| off-diagonal-gram-mass-payment-author-freeze.json | 13,422 / 273 / 0 | 200e99248aee3b004aa482081dd78f9842e0eedd05964a8e6af690f49553eeb1 | 755854128820bfee433f90d61c475c7f7e138bcd |

作者冻结时间为 2026-10-12 12:40:30 UTC。我实际重算上述身份，完整读取主稿 1–250、251–470，并为逐式核对再次读取前 250 行；作者 freeze 的 273 LF 全文亦已读取。作者最后两项 prefreeze 编辑及回读顺序保留为其具名声明；我审查的是最终全部实际字节，没有仅接受改动摘要或由作者的回读代替本人的全文阅读。

本票只增加 **一张 OGM 完整非作者票**。既有 AC、FCM、ALB、APM 票、作者接收、根的接收或发布不增加本票数量，也不因本票而增加祖先票。冻结主稿和作者 freeze 均未修改；本票的最终身份在完整回读后另行交接，不在文件中嵌入自身循环 hash。

## 2. 独立性、实际阅读和来源身份

我接受指定审者角色后保持非形成状态，在收到上述精确冻结身份之前未打开 OGM 主稿、其依赖记录或作者声明，未给作者提供吸收、积分、MC 或完全图的证明步骤。此前对 APM 的完整审查及对其他 peer 文件的只读 intake 是已披露背景，不是 OGM 的形成贡献。另存的 native-short-range 候选未被修改或用作本稿前提，未读并行的未冻结三矩候选。本票整理时收到另件 original-gaussian-off-diagonal-fee-audit.md 的冻结消息，未打开该稿或其 freeze，未作为前提；其独立审查不在本票内。

本 continuation 的 own ENTRY.md、input/problem.md、input/README.md 及根 AGENTS.md 已在前序任务完整读取；AGENTS.md 的规则 blob 为 0f0b092d419aeb62b1cccce22a8c66929b38e05a。没有读取 AGENTS2.md。此次仅写这一份新 scratch 审票，未修改 repo、其他 unit、peer 缓存、旧 proof/review/reception、remote ref 或 forum。

以下为**本审者**的实际范围。所有 25 件文件的 bytes、LF、CR、SHA256 和 Git blob 均按作者 freeze 的精确路径重新计算并匹配。身份核验并不等于正文阅读。表中“此前全文”指本同一 continuation 已实际完整读过、这次保留并复核身份的来源；“本次全文”指此次 OGM 审查新完成的全文读取。源作者或旧审者自己读过的祖先，不因其表述而成为我的全文阅读。

本次 AC v2 主稿读 1–220、221–431，完整 AC 审票读 1–200、201–383，AC 接收读全 83 LF；MC 主稿读 1–220、221–408；FCM 主稿读 1–250、251–499，完整审票读全 286 LF。FCM 接收首次输出的中段有截断，我另实际读取 20–45 补齐，最终覆盖全部 60 LF。MF 305 LF、NR 175 LF 与 APM 实际接收 62 LF 均本次完整读取。未把 MF 或 NR 的主稿阅读扩称为其审票/接收阅读，亦未把 MC 主稿阅读扩称为另读完整 MC 审票。

表中路径相对于 /workspace/scratch/8adc72944d9b/，所有正文均为只读。完整原始路径亦保留于上述 273-LF 作者 freeze 的 exact_read_only_source_files 数组。

| 路径 | Bytes / LF | SHA256 | Git blob | 本审者实际阅读与采用范围 |
| --- | ---: | --- | --- | --- |
| peer_alb_upstream/root-pair-posterior-budget.md | 15,923 / 266 | 58a07c1d99e17b5ab0afa396c79b827fa08987cefa3ac94c9b82f77ca62c5bcf | 016dbf0d0bddadbda6910aa0f24852657732f497 | 此前全文 266 LF；本次身份复核。原 current/Gram 合同继承，未新读全 switching 祖先。 |
| peer_alb_upstream/actual-pair-score-contraction-v2.md | 21,578 / 431 | 4d0f85b02f5d723ef4ae915b8c8581fd2061c619daf3420f0f2aa3f46d450030 | 2f6aa32af5e703565a1f52d4289a52457f8b2341 | 本次全文 431 LF；exact density、covariance/Poincare 输入直接核查。 |
| peer_alb_upstream/gram-likelihood-forest-payment.md | 21,137 / 330 | dc9e2fcbc454e4f38090eb37d77bf210d470fa53bd3bd6ee7408d2e7a7a6d5c2 | 3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b | 此前全文 330 LF 并重建 forest proof；本次身份复核。只按森林范围使用 L≤1。 |
| peer_alb_upstream/mass-curl-likelihood-interface.md | 18,005 / 408 | 56e7af73395f242df954f30fa9e7b7b1423c5c630826563c02b429c9e0eab0a8 | e821fff6a3d7b041b8aca91b6af6fc36631125f3 | 本次全文 408 LF；generator、curl remainder、MC9 及条件 MC10 直接核查；未新读另名 MC 审票/接收。 |
| peer_joint_upstream/review-actual-pair-score-contraction.md | 33,863 / 383 | 5895f3264bcb380a60bdb5e40f76c08746306948f7ce5be1de07492fb1136f7e | a453caf9a53d56d981ca1da9a1005de1452bff70 | 本次完整 383-LF 审票；既有 AC v2 票的数学和范围，非 OGM 票。 |
| peer_joint_upstream/batch41-actual-pair-score-author-acceptance.md | 7,658 / 83 | d80e83e50c37598ef2b3eff2a2470ad303b4dce7f99f98c2000f8d4060b6520d | 941fb644d6680ec526319a6736db97b8ffab1989 | 本次全文 83 LF；实际作者完整接收证据，非新增票。 |
| peer_joint_upstream/finite-cycle-mass-curl-payment.md | 23,740 / 499 | 12f0b7b797e18c04f93d2cb9d82f57171f0fcfc175fe4b83648d8f5c918d88cc | c5699e20b860b65556ef1c549832879bf32ce3d7 | 本次全文 499 LF；原 balances、projection、trace/block 范围直接核查。 |
| peer_joint_upstream/review-finite-cycle-mass-curl-payment.md | 31,117 / 286 | aa6457ef94d592815e03de2ad145edf04d2e703a4ed1eb7c1e7e948d46f83e71 | a7006ae0f300c85d4da7a8f21b5c6ef330fc3d29 | 本次完整 286-LF 审票；既有 FCM 票及全部 scope，非 OGM 票。 |
| peer_joint_upstream/batch43-finite-cycle-author-acceptance.md | 10,108 / 60 | 5919aac0843f091cf37c095b6962ffecc618fe706f3c8bba91aaf3ed95b46a7d | 6b0ab46f1c218899e2ac7e7e46def368682b7c5c | 本次全文 60 LF，中段截断由另读 20–45 补齐；实际接收及 fixed-scale 解释。 |
| peer_alb_reference/actual-magnitude-leaf-bridge.md | 28,662 / 493 | b4400e54db9bed08ecfa766231e6488c273d8264ae899311c7a035834e33d169 | 3f4efc6588e650fe86d9045d9a61c4f114cc09f0 | 此前全文 493 LF；本次身份复核。原 folded amplitudes/共同输出约定。 |
| peer_alb_reference/review-actual-magnitude-leaf-bridge.md | 32,903 / 297 | ad49bd29128c0070c8503e32da5e28fd0f1272ffbfb34557450d5cd1373d48f0 | d5297b8af1d29678f74aa3f7d76c14fdbf9846ad | 此前全文 297 LF；本次身份复核，不增加旧 ALB 票。 |
| peer_alb_reference/batch46-alb-author-acceptance.md | 10,434 / 58 | 32a808246e34e52f23d325a8c6c74bd8968b1512e8504643a619835cde6b98cd | cde7a61ce498c955576af8161b2184b99620b412 | 此前全文 58 LF；本次身份复核，既有作者接收。 |
| peer_joint_upstream/mean-field-native-mass-gap.md | 22,162 / 305 | 040679c3fbb5cd93313e2ab46d016a845315ffe6cadcbe0b517fe854f07fb88a | 256e5d1b548e9b562d443330f314ee0646072369 | 本次全文 305 LF；只采用 MF2、MF10 与 MF16 前的对称相关恒等式，其他定理不作前提。 |
| peer_joint_upstream/nonisolated-root-score-payment.md | 12,945 / 175 | c574858b75beda33fa54587c08da0e7305a7c35ebcbb8e5737a74db23fbf8796 | 0bd5a2f7cdee955ebfb49ad40c380ffbffed1434 | 本次全文 175 LF；仅查重，其 singleton/first-score 定理不作新前提；未读其另名审票/接收。 |
| peer_fc47_reference/triangle-block-current-domination.md | 30,956 / 528 | 7cf9f21f99c166ccc5096eda6752857f90e7c076c0483ca816e8fb0877b5484f | c78de06b3c39c4261075b62ac9912fb92f8b5626 | 此前仅身份与关键词导航，非全文；本次仅身份复核。 |
| peer_fc47_reference/review-triangle-block-current-domination.md | 36,107 / 369 | e09c213ced1c0ae3e2fa00fdca6b993338941085a11b25767b502add3032ad04 | a70062c8a71ffdd5423cc40f41e757cea98fe0d1 | 此前定向读 1–32、168–215、281–293、364–369，非全文；本次仅身份复核。 |
| peer_fc47_reference/triangle-block-current-domination-author-acceptance.md | 8,118 / 56 | 6afd89fee24ab4db8ba3e2b87a24a0140501b3c847f5ead8bc273d68e6b3e051 | d524dab52a41c6dd1f224439e7ca64d0388da799 | 此前全文 56 LF；本次身份复核，不将作者接收扩称 TG 主稿全文阅读。 |
| peer_fc47_reference/four-cycle-current-domination.md | 36,237 / 604 | f9f819279f162b36b3e9a3c3f66ba55249cd135a7d47b7d801c93be08b6bb1cf | 738ebd9e701914d40cd3644722b098d3dcb59938 | 此前读 506–604（§§10–11，FC50–FC57），非全文；本次身份复核。只作已明示图类边界。 |
| peer_fc47_reference/review-four-cycle-current-domination.md | 39,967 / 442 | 89398e9a8c6811469fb93e8e566b4e880c332423dc2a641f1141a5f4e1986094 | e17b7608d4da2af7170850af3b74830ac402157a | 此前读 1–35、277–360、427–442（中段曾另补齐），非全文；本次身份复核。 |
| peer_fc47_reference/four-cycle-current-domination-author-acceptance.md | 10,523 / 64 | 1f2304228c09fc8306b94ac0072dfb68e72613c5109ad7a80e612fa7a0317edd | b2c6d51523d0da6a7b392de757c76bdd17dfdd17 | 此前全文 64 LF；本次身份复核，不增加旧 FC 票。 |
| peer_joint_upstream/mass-truncation-kernel-obstruction.md | 19,037 / 319 | fb4b9150af9ef633b9783d87c341812a54a8e740916e6db4540172c3667b018d | 1ef076b7b482cf292b887e88fffdd1e751031a5e | 此前全文 319 LF；本次身份复核。原比例率/individual-pair 障碍及归属。 |
| peer_joint_upstream/review-mass-truncation-kernel-obstruction.md | 19,891 / 166 | 964b79891b627d7f51818133fb598f89591048d83b8303f7670a824c312d34b6 | f44854206ebcdcbe1ef02c1edf994aeb90433892 | 此前完整 166-LF 审票；本次身份复核，不继承未定位的另名作者接收。 |
| actual-pair-mass-obstruction-v3.md | 36,613 / 502 | aa6d2c97423f4b75f409ef86d55977a054e8fe270b596bdb914c2f424e1bcbc4 | a58ef5bc76e30d552bd4012a3f9f957e4f5a2368 | 此前完整独立审查全部 502 LF；本次身份复核，不增加第二张 APM 票。 |
| actual-pair-mass-obstruction-review.md | 39,075 / 388 | da0c4a07ff3be033b88c9d284dd14a72447ff7f68981291072ef29d28325cab0 | 1c8891e710887ed1cfa19d1adc08895c02baabfd | 本人既有完整 388-LF 审票，全文回读过；本次身份复核。 |
| actual-pair-mass-obstruction-acceptance.md | 11,161 / 62 | 12e691a3d534ff49cd314ea5ad49a1f40b08ece5edffeba84cfbd9c003a4df2f | 599afb7a79dc7249119b70b750390d55bc0f07bc | 本次全文 62 LF；实际作者对原 APM 完整票的接受、KH 归属及原率范围。 |

此外，我本次直接打开 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，实际核读其有限模型、Theorem 1.1、Corollary 1.3 及 mixed-field monotonicity 限制，所用声明位于渲染行 48–84。采用的唯一非初等 primary-paper 输入是有限任意实场下的二点 truncated covariance 上界；没有完整重审该论文的归纳证明、推广自旋类或更高 cumulant 定理。有限 ferromagnetic FKG 非负性与零场诱导域比较继承为明确前提。该 primary statement 的范围足够覆盖本稿的每一个有限诱导 complement。

作者 freeze 对其 TG/FC 等全文阅读的记录是作者的具名记录；我的定向旧阅读按表保留。RM、SL 的有限 locator 及其未读余段未成为本票前提，CJN/HM6/EH/QTM 方向亦均不作为支付来源。全部数学核对来自下文解析重建，没有运行数值 quadrature、spin/current enumeration、simulation、symbolic checker 或其他数学程序。Python 只经 uv run --no-project python 用于文件身份和文本表格处理。

## 3. OGM1–OGM3：原模型、物理根和完整 Gram 权

有限零场 free Ising 模型保持全源 \(X=\sum_xw_x\sigma_x\)，其中 \(w_x\ge0\)，包括所有未被观察的源顶点。仅观察坐标取 \(I=\{q_i>0\}\)；零率不会删除原模型的自旋或改写源。矩阵 \(A=\sqrt QG\sqrt Q\) 限于这个完整 \(I\)。它是零场协方差矩阵，故对称、PSD、逐元素非负且 \(A_{ii}=q_i\)。因此 \(q_i\le\|A\|_{\rm op}=\rho\)。

适配 \(q_iF_i\le w_i\) 与全空间 \(\rho\le1\) 被分别声明，这是必要且正确的范围。若一整个被观察连通块没有源，适配在其中可能为 \(0\le0\)，不能据此限制其率。OGM 没有作这种错误推断。有限平行边合并也不产生 current 多重性问题：固定总占据 \(n\) 的卷积权等于 \((J_1+J_2)^n/n!\)，端点奇偶和 positive-union 连通性均保持。

在当前归一化下，\(Z_U(0)\) 是 sourceless current 权之和，不带额外 \(2^{|U|}\)。两份 current 的完整 root component 分解给继承的精确式
\[
 Z_\Lambda(0)^2G_{xk}
 =\sum_{\substack{C\subseteq\Lambda\\x,k\in C}}
       W_{xk}(C)Z_{\Lambda\setminus C}(0)^2 .
\]
不同端点必须处于同一第一 current 支撑分量，因为每个支撑分量内奇度顶点数为偶数；它们因而处于同一 union component。固定完整 union component 后，所有跨界 current 边的占据为零，内部为 \(W_{xk}(C)\)，外部两份 sourceless sums 给平方的 exterior partition。乘 \(w_x\)、求和并除以 \(F_kZ_\Lambda(0)^2\) 即得 OGM2 的概率归一化。

当 \(x=k\) 时只有奇源集合抵消，物理根没有消失；\(G_{kk}=1\)，singleton \(W_{kk}(\{k\})=1\) 的分解仍有效。故每个 active root 的全部原支持 \(C,D\) 都包含 \(k\)。零场 domain comparison 给 \(B_C\) 对称且逐元素非负，删除后的 zero extension 则给
\[
 (B_C)_{kk}=q_k,\qquad
 g_k(C,D)\ge q_k^2>0,\qquad
 a_{kkk}=2f_kq_k>0.
\]
这里的重复标签是真实的多次导数/物理观察标签，没有被删去或除以排列因子。

RP 的场 covariance 分解在零场作两次 \(z\)-导数，给 OGM3 的 \(a_{kij}=2f_kE_{Q_k}B_{C,ij}\)。将这个**组件均值本身平方**并对全部有序 \(k,i,j\) 求和，即得到 \(T_0\) 与 \(\Pi_0\) 的总质量一。原 \(Q_k\otimes Q_k\) 后面还带 \(g_k(C,D)\) 的 Gram 权，不能把已经归一化的 \(\Pi_0\) 当作独立组件乘积法则；本稿没有这样使用。

若 \(F_k=0\)，原非负 current 源和为零，所有对应非负系数均为零，任何实场下正的 ratio 因子不会使其变为非零，响应亦为零，无须除以 \(F_k\)。没有 active root 时，不形成 \(T_0\)-归一化或 \(\Pi_0\)。若 \(\rho=0\)，由 \(A_{ii}=q_i\) 得 \(I\) 为空，已属于退化情况。没有遗漏一个需另外取极限的非平凡 \(\rho=0\) 模型。OGM1–OGM3 通过。

## 4. OGM4–OGM5：同一个 actual 输出及其第三逆幂

给定原自旋，\(z=ts+B_t^{\rm raw}\) 的密度为
\[
 \varphi_t(z-ts)
 =\varphi_t(z)\exp\{z\cdot s-t\|s\|^2/2\}.
\]
因为 \(\|s\|^2=q_\Sigma\) 是确定数，原自旋平均给 \(p_t=\varphi_te^{-tq_\Sigma/2}\zeta_\Lambda\)，Bayes 条件均值为 \(m(z)\)。这一步没有把原 Brownian noise 称为其 innovation。

物理场 \(h_i=\sqrt{q_i}z_i\) 的条件分布确为 \(N(tq_i\sigma_i,tq_i)\)。取绝对值后的条件分布不依赖该自旋符号，且各噪声坐标独立，所以所有幅度具有文中所说的独立 folded \(N(tq_i,tq_i)\) 法则。实际 joint signs 仍由原实验给出；没有独立公平 sign 的替换。两个删除集共用这一个实际输出。

在原完整坐标空间中，删除信号在 \(C\cap I\) 上为零，但噪声仍存在，故
\[
 p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}\zeta_{\Lambda\setminus C},
 \qquad
 R_C=e^{-tM_C/2}\frac{p^0_{C,t}}{p_t}.
\]
因此
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tq_\Sigma/2}
       \frac{\zeta_{\Lambda\setminus C}^2
             \zeta_{\Lambda\setminus D}^2}{\zeta_\Lambda^3}
 =e^{-t(M_C+M_D)}
       \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
四个 ratio 分母只被一份实际密度抵消一次，留下第三逆幂。质量是 \(M_C+M_D\)，公共顶点按两次删除计数；不能换成 \(M_{C\cup D}\)。两个 induced-complement priors 也不能换为原 prior 的外部边缘。所有系数、平方与指数均与 OGM5 相同。

有限 spin sums 和固定阶导数具有 exponential-linear envelopes；零场对称给 \(\zeta_\Lambda(z)=E\cosh(z\cdot s)\ge1\)。与 Gaussian tails 合用，保证固定有限模型的全部积分及所需时间/空间导数合法。等价地可对 ratio 作 cutoff 后用实际 generator，再令 cutoff 去除。\(z\to0\) 的有限模型 Gaussian coupling 给 \(N(0)=1\) 及零端点连续性；这不声称任何体积一致的 Taylor 余项或全级数收敛。OGM4–OGM5 和其未编号正规性段落通过。

## 5. OGM6–OGM7：完整 pair-law 曲率与 Poincare 常数

先在每个实际实场的完整模型使用 DSS 上界和 FKG 非负性，再在每个 induced complement 使用同一上界，最后只在零场使用 domain comparison，得到所有 entries 位于 \([0,A_{ij}]\)。所以
\[
 |\partial_j(d_C)_i|
 =|\mathsf C_{ij}-(\mathsf C_C)_{ij}|\le A_{ij}.
\]
不是把两项绝对值相加所得的 \(2A_{ij}\)，也不是 mixed-field deletion order。对任意有符号向量 \(v\)，每个单独协方差 \(K\) 满足
\[
 0\le v^TKv\le |v|^TK|v|\le |v|^TA|v|
 \le\rho\|v\|^2.
\]
这证明 \(K\preceq\rho I\)，没有证明 \(K\preceq A\) 或 \(B_C\succeq0\)。

对 OGM5 的精确密度取对数 Hessian，normalizer 是 \(z\) 的常数，故
\[
 \nabla^2V=t^{-1}I+3\mathsf C-2\mathsf C_C-2\mathsf C_D
 \succeq(t^{-1}-4\rho)I.
\]
负号与系数来自完整 ratio，不能从换过法则的 replica Hessian 借用。令 \(c_t=t^{-1}-4\rho>0\)。实际已全文读取的 AC v2 及完整审票给有限 Langevin/semigroup 证明：generator 是 \(\Delta-\nabla V\cdot\nabla\)，其噪声系数为 \(\sqrt2\)，曲率保证
\[
 |\nabla P_uf|^2\le e^{-2c_tu}P_u|\nabla f|^2,\qquad
 \operatorname{Var}_\nu f
 =2\int_0^\infty E_\nu|\nabla P_uf|^2du
 \le c_t^{-1}E_\nu|\nabla f|^2.
\]
有限 spin Hessian 有界、drift globally Lipschitz，强凸 Gaussian 尾及 cutoffs 支持这些步骤。系数因而恰为 \(\kappa_t=t/(1-4t\rho)\)，不是其二倍或一半。本稿只用于有界光滑 scores；这里不需要 AC 的更强 entrywise resolvent。

所有零场 induced zeta 在同时 \(z\mapsto-z\) 下为偶函数，pair-law 亦偶，而每个固定 deleted set 的 score 为奇函数。其 \(\nu\)-均值为零，包括一个与构成 \(\nu\) 的 \(C,D\) 不同的固定删除集。没有逐坐标反射对称假设。OGM6–OGM7 通过。

## 6. OGM8–OGM9：对角导数的吸收是实质新增步骤

在加权坐标 \(z_i\) 下，未删除自旋恒有 \(s_i^2=q_i\)。若 \(i\in C\)，deleted mean/variance 经 zero extension 为零，因此
\[
 \partial_i(d_C)_i=q_i-m_i^2,\qquad
 |\partial_i(d_C)_i|^2\le q_i^2.
\]
若 \(i\notin C\)，两模型的该二次自旋值相同，方差中的 \(q_i\) 相消：
\[
 \partial_i(d_C)_i
 =(q_i-m_i^2)-(q_i-(m_C)_i^2)
 =-(m_i+(m_C)_i)(d_C)_i.
\]
由于两 mean 的绝对值均不超过 \(\sqrt{q_i}\)，得到
\[
 |\partial_i(d_C)_i|^2\le4q_i(d_C)_i^2.
\]
此恒等式及其方向不需要两个 means 或 score 的任何符号比较。

固定同一个 normalized pair-law，置 \(e_i=E_\nu(d_C)_i^2\)、\(r_i=\sum_{j\ne i}A_{ij}^2\)。由零均值与 scalar Poincare，
\[
 e_i\le\kappa_t(q_i^2+r_i)\quad(i\in C),\qquad
 e_i\le\kappa_t(4q_ie_i+r_i)\quad(i\notin C).
\]
在 \(8t\rho<1\) 下，\(4\kappa_tq_i\le4t\rho/(1-4t\rho)<1\)，所以
\[
 e_i\le\frac{t\,r_i}{1-4t\rho-4tq_i}
 \le\frac{t\,r_i}{1-8t\rho}\quad(i\notin C).
\]
没有在非正分母上作除法。删除集内保留较小的 \(\kappa_t\)，再用
\[
 \sum_{i\in C\cap I}q_i^2\le\rho M_C,\qquad
 \sum_{i\in I}r_i=\mathcal S,\qquad
 \kappa_t\le\frac{t}{1-8t\rho},
\]
便得到精确 OGM9：
\[
 E_{\nu_{C,D,t}}\|d_C\|^2
 \le\frac{t\rho}{1-4t\rho}M_C
       +\frac{t}{1-8t\rho}\mathcal S
 =a_tM_C+b_t\mathcal S.
\]

这一步没有把 \(\sum_iq_i^2\) 隐藏在 \(\mathcal S\) 内：后者只含有序 \(i\ne j\)。删除集外的对角费用确实被吸收到 \(e_i\) 左侧；删除集内的费用仍以 \(M_C\) 显示，下一步用原负漂移支付。给 \(D\) 或任意其他固定 deleted set 逐坐标重复同一论证即得所述扩展。空删除集的 score 为零；零率只不出现在 observer sums，没有额外除法。OGM8–OGM9 及全部扩展通过。

## 7. OGM10–OGM12：实际时间漂移、保留质量和完整积分

本段的实际 expectation generator 是
\[
 \mathscr L=\tfrac12\Delta+m\cdot\nabla,
\]
来自原 \(O_t=ts+B_t^{\rm raw}\) 的 Itô 公式及 \(E[s\mid O_t]=m(O_t)\)。它与上一段固定时刻 pair-law 的 reversible generator 不同。由于 spins 的平方固定，
\[
 \Delta\zeta_\Lambda=q_\Sigma\zeta_\Lambda,\qquad
 \Delta\zeta_{\Lambda\setminus C}
       =(q_\Sigma-M_C)\zeta_{\Lambda\setminus C},
\]
在 quotient 的 Laplacian 中展开并消去共同项给
\[
 \mathscr LR_C=-\tfrac12M_CR_C,\qquad
 \nabla R_C=-R_Cd_C,\qquad
 \mathscr LR_C^2=R_C^2(\|d_C\|^2-M_C).
\]
乘积规则的 cross term 是 \(\nabla R_C^2\cdot\nabla R_D^2\)，故系数恰为四：
\[
 \frac{N_{C,D}'(t)}{N_{C,D}(t)}
 =E_\nu\{\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D\}
       -(M_C+M_D).
\]
这里用的是同一输出及被恢复的 \(N_{C,D}\)。未把一个 signed cross score 假定为非负，也未把原 generator 换成含另一个 Laplacian 系数的 semigroup。

用 \(4u\cdot v\le2(\|u\|^2+\|v\|^2)\) 和两份 OGM9 得
\[
 (\log N_{C,D})'
 \le -(1-3a_t)(M_C+M_D)+6b_t\mathcal S,
 \qquad
 1-3a_t=\frac{1-7t\rho}{1-4t\rho}>0
\]
于 \(0<t\rho<1/8\)。因此旧 self-score 的正贡献没有漏掉；它和 cross score 总共付出三倍 self-energy。

独立对稿中两个 antiderivatives 求导得
\[
 \Phi_\rho'(t)=\frac{6t}{1-8t\rho},\quad
 \Phi_\rho(0)=0,\qquad
 \Psi_\rho'(t)=\frac{1-7t\rho}{1-4t\rho},\quad
 \Psi_\rho(0)=0,
\]
其中
\[
 \Phi_\rho(t)=\frac{3}{32\rho^2}
                  [-8\rho t-\log(1-8\rho t)],\qquad
 \Psi_\rho(t)=\frac{7t}{4}
                  +\frac{3}{16\rho}\log(1-4\rho t).
\]
虽然 \(\Psi_\rho\) 公式含负的 logarithm 项，其导数在整个规定区间为正，所以 \(t>0\) 时确实 \(\Psi_\rho>0\)。\(\Phi_\rho\ge0\) 同理由正 integrand 成立。所有 denominators 位于其奇点之前；没有在 \(t\rho=1/8\) 作 endpoint 延拓。

从 \(\varepsilon>0\) 积分，再由有限模型 \(N(\varepsilon)\to1\) 令 \(\varepsilon\downarrow0\)，即得 OGM12：
\[
 N_{C,D}(t)
 \le\exp\{\Phi_\rho(t)\mathcal S
                  -\Psi_\rho(t)(M_C+M_D)\}.
\]
这已是附加明确费用下的 individual-pair 估计，适用于解析段落中的任何固定 \(C,D\)，没有借原 pair 概率的小或大替代证明。OGM10–OGM12 通过。

## 8. OGM13–OGM14：返回原 \(\Pi_0\) 的正时间上界

恢复概率之前，对每个原支持 pair 的估计已经完成。由于原 \(\Pi_0\ge0\) 且总质量一，直接使用它平均给
\[
 \mathcal L(t)
 \le e^{\Phi_\rho(t)\mathcal S}
       E_{\Pi_0}e^{-\Psi_\rho(t)(M_C+M_D)}
 \le e^{\Phi_\rho(t)\mathcal S}.
\]
保留的 Laplace factor 是原权下的 factor；没有换为另一个组件质量法则，没有把 \(Q_k(C)Q_k(D)\) 或 \(g/T_0\) 丢掉，也没有作 Jensen 把 mean-square 换成 second moment。展开后仍是
\[
 \mathcal L(t)=\frac4{T_0}
       \sum_kf_k^2E_{P_t}\left\|E_{Q_k}(R_C^2B_C)\right\|_{\rm HS}^2.
\]

若 \(\rho\le1\)、\(\mathcal S\le K\) 且 \(0\le t\le1/16\)，integrand \(6s/(1-8\rho s)\) 随 \(\rho\) 增大，故
\[
 \Phi_\rho(t)\le\Phi_1(1/16)
 =\frac3{32}\left(\log2-\frac12\right).
\]
于是恰得
\[
 C_0=\exp\left\{\frac{3K}{32}
                         \left(\log2-\frac12\right)\right\}.
\]
这个类一致结论不需要 \(q_*\) 的一致正下界，不需要控制 observer 数、\(\sum_iq_i\)、\(\operatorname{tr}A^2\)，也不需要每个原 current atom 概率的一致下界。它明确需要 \(\mathcal S\le K\)，不能把 \(K\) 依赖改称无条件绝对常数。OGM13–OGM14 通过。

## 9. OGM15–OGM18：原 mass–curl 充分条件与更强的衰减

OGM15 的 \(\mathcal M,\mathcal E_{\rm self},\mathcal E_\nabla,\mathcal E_{\rm curl}\) 与已全文读的 MC/FCM 定义逐项一致。将 \(\mathsf G_k=E_Q[R_C^2B_C(M_C-\|d_C\|^2)]\) 与 \(U_k\) 相乘展开，使用原 pair weight 在 \(C,D\) 交换下的对称性，给
\[
 \frac4{T_0}\sum_kf_k^2 E_{P_t}
       [2\langle U_k,\mathsf G_k\rangle]
       =\mathcal M-\mathcal E_{\rm self}.
\]
因此真正的 exact balances 是
\[
 \mathcal L'=-\mathcal M+\mathcal E_{\rm self}+\mathcal E_\nabla,
 \qquad
 \mathcal R_{\rm curl}
       =-\mathcal M+\mathcal E_{\rm self}+\mathcal E_{\rm curl}.
\]
尤其 \(-\|d_C\|^2\) 在 \(\mathsf G_k\) 内最终变为两条式子中不利的正 self-energy。稿中这个符号正确，未用 posterior covariance 的 scalar supermartingale 擅自删除矩阵 mark 后的 score。

对任意 \(F_{ij\ell}=F_{ji\ell}\)，平均所有六个 permutations 因第一对对称性并成三个：
\[
 (\mathsf SF)_{ij\ell}
 =\tfrac13(F_{ij\ell}+F_{i\ell j}+F_{j\ell i}).
\]
逐标签重排证明其值完全对称且与所有完全对称 tensor 的内积等于原 \(F\) 的内积，所以它是 orthogonal projection。若 \(N=\|F\|^2\)、\(c=\sum F_{ij\ell}F_{i\ell j}\)，则三对 cross terms 都等于 \(c\)，故
\[
 \|\mathsf SF\|^2=(N+2c)/3,\qquad
 \tfrac12\sum(F_{ij\ell}-F_{i\ell j})^2
       =N-c=\tfrac32\|F-\mathsf SF\|^2\le\tfrac32\|F\|^2 .
\]
这核准旧 FCM2 的 \(3/2\)，保留所有重复 observer labels，不要求 root \(k\) 与其他指标对称。对 \(F=\nabla U_k\) 的应用合法，因为固定 \(B_C\) 对称；没有把 \(U_k\) 认作真实 posterior Hessian。

从 \(\partial_\ell U_{kij}=-2E_Q[R_C^2B_{C,ij}(d_C)_\ell]\) 展开其平方，恢复原 positive pair masses，得到
\[
 \mathcal E_\nabla
 =4E_{\Pi_0}[N_{C,D}E_\nu(d_C\cdot d_D)]
 \le2\mathcal E_{\rm self}.
\]
左边作为实际 squared gradient 非负，不要求每对的内积非负。projection 给 \(\mathcal E_{\rm curl}\le(3/2)\mathcal E_\nabla\le3\mathcal E_{\rm self}\)，而 OGM9 给
\[
 \mathcal E_{\rm self}
 \le a_t\mathcal M+2b_t\mathcal S\mathcal L.
\]
因此五行 OGM17 逐项为
\[
 \mathcal L'\le-(1-3a_t)\mathcal M+6b_t\mathcal S\mathcal L,\qquad
 \mathcal R_{\rm curl}\le-(1-4a_t)\mathcal M+8b_t\mathcal S\mathcal L
\]
及上面的三个 energy bounds。所有原 normalizers 留在每一行，常数六、八包含 self-score 贡献。

有限非平凡模型的 \(q_*=\min_{k\ {\rm active}}q_k>0\)，而原 root containment 给
\[
 \mathcal M\ge2q_*\mathcal L,\qquad
 1-4a_t=\frac{1-8t\rho}{1-4t\rho}>0.
\]
所以充分条件 \(8b_t\mathcal S\le2q_*(1-4a_t)\) 等价于
\[
 8t\rho<1,\qquad
 4t\mathcal S(1-4t\rho)\le q_*(1-8t\rho)^2.
\]
这是 OGM18，恰好保证 \(\mathcal R_{\rm curl}\le0\)，即 MC9 的原 sign。没有把 MC 的条件 MC10 倒用来证明 MC9。

该条件还给 \(8b_t\mathcal S\mathcal L\le(1-4a_t)\mathcal M\)，因此
\[
 \mathcal L'
 \le-(1-3a_t)\mathcal M
       +\tfrac34(1-4a_t)\mathcal M
 =-\tfrac14\mathcal M\le-\tfrac12q_*\mathcal L.
\]
左右端关于时间的单调性也正确：\(4t\mathcal S(1-4t\rho)\) 的导数为 \(4\mathcal S(1-8t\rho)\ge0\)，而 \(q_*(1-8t\rho)^2\) 在规定区间下降。终时刻满足条件便覆盖之前整段，积分给 \(\mathcal L(t)\le e^{-q_*t/2}\)。在零时刻 scores/curl 为零，\(N=\mathcal L=1\)，原 remainder 为 \(-\mathcal M(0)\)，endpoint 无遗漏。

OGM15–OGM18 的全部等式、充分条件、时间顺序和衰减结论通过。这里 \(q_*\) 的费用不能由 OGM14 的较弱 \(\mathcal S\le K\) 条件自动消去；两个结论的前提不同。

## 10. OGM19–OGM23：完全图始终使用同一参数的原比例率

固定每个有限 \(K_n\)、\(n\ge2\)，所有边给同一有限 \(J\ge0\)，全源 \(w_i=1\)。spin permutation symmetry 给同一个 \(g_n\ge0\) 和
\[
 F_n=1+(n-1)g_n,\qquad
 \lambda=F_n,\qquad q_i=q=1/F_n.
\]
这是该同一有限模型的原处方，不是热力学 susceptibility 极限，也不是另一个耦合的 \(q\)。其适配为等式 \(qF_i=w_i=1\)。\(A=qG\) 非负、PSD、行和一，故有 eigenvalue 一且 \(\rho=1\)。所有 roots active，原 \(Q_k\)、\(T_0\)、\(\Pi_0\) 合法。

由 \(q[1+(n-1)g_n]=1\) 得
\[
 qg_n=\frac{1-q}{n-1},\qquad
 \mathcal S=n(n-1)q^2g_n^2
       =\frac n{n-1}(1-q)^2\le2 .
\]
这里 \(n(n-1)\) 是全部有序 off-diagonal entries。\(1\le F_n\le n\) 足够支撑这个上界，无需 sharpness。代 OGM14 的 \(K=2\) 给 OGM20 的
\[
 \mathcal L_{n,J}(t)
 \le\exp\left\{\frac3{16}\left(\log2-\frac12\right)\right\},
 \qquad 0\le t\le1/16,
\]
一致于 \(n\) 及所有有限同耦合 \(J\ge0\)。当 \(J=0\) 时模型本来就是独立 spins，亦包含于此结论。对 \(J>0,n\ge5\)，positive-coupling graph 是一个完整的 \(n\)-vertex 二连通块，既不在旧边/三角/chordless 四环的单顶点拼接类，也不在 size 一致有界的 FCM connected-component 类内。OGM 没有对这个 all-\(J\) 类自动声称一致 MC9 区间；其 \(q=1/F_n\) 可以趋零。

若将常数全源改为任意 \(w_i=c>0\)，则 \(F_i=cF_n\)、\(\lambda=cF_n\)，同一原处方仍给 \(q_i=1/F_n\)。\(Q_k\) 中公共 \(c\) 消去，\(f_k^2\) 和 \(T_0\) 同乘 \(c^2\)，所以 \(\Pi_0,\mathcal L\) 不变。这核准开头“uniform positive sources”的范围，没有引入源的空间改形。

高温子族另固定 \(0<\beta\le1/2\)，取 \(J=\beta/(n-1)\)。OGM21 的 finite path bound 可以直接从原 high-temperature expansion 重建：对任意边集 boundary \(\{i,j\}\)，选一条由它包含的 canonical simple path \(\pi:i\to j\)；去掉这条 path 的边后 boundary 为空，余边集避开 \(\pi\)。边集到 \((\pi,\text{余边集})\) 的映射是单射，权重分成 \(\prod_{e\in\pi}\theta_e\) 与 even remainder 权。其 remainder sum 被原全部 even partition 从上控制，除以同一 full even partition 得 OGM21。重复端点的 \(G_{ii}=1\) 另计，不作 path 除法或再加一遍。

本子族每行 \(\sum_j\theta_{ij}=(n-1)\tanh[\beta/(n-1)]\le\beta\)。将所有 self-avoiding paths 的总权放大为全部 walks 的总权得到
\[
 F_n\le1+\sum_{\ell\ge1}\beta^\ell=(1-\beta)^{-1},\qquad
 q\ge1-\beta,\qquad
 \mathcal S\le2\beta^2\le1/2.
\]
该推导使用的原 couplings 在所有 susceptibility、rate、current、actual-output 与 Gram objects 内一致；没有借 MF 特定近临界序列的渐近 formula 支付另一个模型。于是
\[
 \sum_iq_i=nq\ge n(1-\beta)\to\infty,\qquad
 \operatorname{tr}A^2\ge\sum_iq_i^2
                 \ge n(1-\beta)^2\to\infty.
\]
这只说明旧 trace coefficient 在同一个 growing connected family 上不一致，并非 actual L 发散。

最后，在 \(t\le1/16,\rho=1\) 时 \(a_t\le1/12\)、\(b_t\le1/8\)。所以
\[
 8b_t\mathcal S\le1/2\le2/3
          \le2q_*(1-4a_t),\qquad q_*=q\ge1/2.
\]
OGM18 全区间有效，给
\[
 \mathcal R_{{\rm curl},n}(t)\le0,\qquad
 \mathcal L_n(t)\le e^{-qt/2}\le e^{-t/4}\le1.
\]
这是 OGM23，含零 endpoint。稿中没有把这个只到 \(1/16\) 的指数界延伸到全时间。OGM19–OGM23 的同参数、原权、常数与图类声明全部通过。

## 11. OGM24、KH/APM：费用不是必要条件，也没有与旧障碍冲突

取 connected \(n\)-vertex path、固定 \(\theta=\tanh J\in(0,1)\)、全源一。free zero-field tree law 可由 uniform root spin 与独立 edge spin products 表示，故恰有 \(G_{ij}=\theta^{|i-j|}\)。原比例率为 \(q=1/\chi_{\max,n}\)，其中
\[
 \chi_{\max,n}\le1+2\sum_{\ell\ge1}\theta^\ell
       =\frac{1+\theta}{1-\theta}.
\]
因此 \(qF_i\le1\)、\(\|qG\|_{\rm op}\le1\)、\(q\ge(1-\theta)/(1+\theta)\)。仅计算每条边两向的相关平方便给
\[
 \mathcal S_n\ge
 2(n-1)\theta^2\left(\frac{1-\theta}{1+\theta}\right)^2\to\infty.
\]
方向和 ordered multiplicity 均正确。旧 GL 的森林定理同时给此家族完整 \(\mathcal L_n(t)\le1\)；它不是 \(\mathcal L'\le0\) 或 MC9 的一般森林 sign 定理。OGM24 只诊断新充分费用，不能据它判 general L 反例或认为 OGM 的条件是必要条件。

已完整审查的 APM v3 明确保持原 Gram 支持的 individual pair mass 发散，但其显式每个有限模型是 tree，完整 L 仍由 GL 控制；KH 的原比例率/moving-kernel 障碍亦保留自身范围。本稿没有削弱那些结果。作为对 OGM12 的定量一致性核查，APM 显式族的每个双叶星有两条有序 leaf-pair entries，\(\theta=1/2\)、\(q_{\rm leaf}=1/4\)，因此 \(A_{uv}=(1/4)(1/2)^2=1/16\)。\(m\) 个星只这部分就给 \(\mathcal S\ge2m(1/16)^2=m/128\)，确实不满足一致费用 cap。

稀有但正 Gram atom 的 pair mass 仍可以发散，OGM12 的右边也允许随这项费用增长；由正 atom 本身不能推出完整平均发散。OGM 采用的新增正向支付既没有删掉 normalizer，也没有修改 KH/APM 的归属和原比例率差别。以上仅为旧障碍与新条件的审查一致性说明，不另登记一个星族或新的旧结果票。

## 12. OGM25、原三维源和完整目标的边界

原 prescribed rates 若是 \(q_i=w_i/\lambda\)，由定义直接给
\[
 \mathcal S=\lambda^{-2}\sum_{i\ne j}w_iw_jG_{ij}^2.
\]
OGM25 没有把 \(\lambda\) 替换为方差、某个 component 的 susceptibility 或重新优化的率归一化，也没有丢掉任何 off-diagonal pair。若要用在原临界三维 Gaussian 源，必须用其 prescribed \(w_R,\lambda_R\) 及原 critical free-state \(G\) 支付这同一费用；本稿没有给出这样的尺度一致估计。预期数值指数不能充当前提，path 的反例也不能证明原三维这项费用发散。后续若从其他精确原态估计支付它，是新增来源/极限核查，不是修改本票的 finite deductions。

OGM14 的正时间 L 上界与 OGM18 的 MC9 条件必须分开。前者在费用 cap 下不需要 rate floor；后者的充分条件仍有实际 \(q_*\)。沿越来越完整的 Gaussian observation set，最小正率可以趋零，因此“每个有限模型 \(q_*>0\)”不是完整 observation 的统一 sign 支付。充分条件失效亦不是实际 remainder 为正的证明。

更重要的是，fixed-matrix quantity 使用 \(B_C=A-\mathsf C_C(0)\)，而真正 posterior fourth tensor 使用
\[
 H_C(z)=\mathsf C(z)-\mathsf C_C(z)-2d_C(z)d_C(z)^T.
\]
已全文读的 RP/AC/MC identity 为
\[
 \frac{E_{P_t}\|\kappa_{4,h}(X,s,s,s)\|_{\rm HS}^2}{T_0}
 =E_{\Pi_0}\left[
       \frac{N_{C,D}(t)}{g_k(C,D)}
       E_{\nu_{C,D,t}}\langle H_C,H_D\rangle_{\rm HS}\right].
\]
OGM 控制了其 likelihood 部分，但没有比较这个 signed moving inner product 与初始 \(g\)。\(T_0=\sum_{kij}\kappa_{4,0}(X,s_k,s_i,s_j)^2\) 也不等于原标量第四 deficit \(-\kappa_4(X)/(2V^2)\)。所以不能把 OGM20 或 OGM23 直接命名为原正第四振幅定理。

全部新结论是 finite statements。若将它们用于固定尺度的原 full source、无限 lattice 或 complete observation，需要按同一原法则证明所需逼近/收敛并控制费用，不能仅凭 finite uniform constants 交换尺度、体积、observer exhaustion 与时间的顺序。主稿第 429 行的范围句明确没有撤销其他工作已经严格建立的 fixed-scale passages；本票亦不撤销或重复登记那些结果。

原 input/problem.md 的要求仍是原 \(\mathbb Z^3\) nearest-neighbor、zero-field、critical free state 的一个固定 \(c>0\) 和固定纯幂指数 \(\Delta_\sigma\in(1/2,1)\)，全体正实网格而非只沿子序列的唯一场极限、全部实 Schwartz 混合矩、非 Gaussian、完整 scalar OS/clustering、分离点光滑 Schwinger kernels、规范二点函数及完整有限定义域 Möbius/SCT covariance。正 Gaussian 是当前路线的固定探针，不缩减全部 Schwartz 要求。OGM 的有限上界没有被提升为这个合取目标；原题仍为 OPEN。

## 13. 先行归属、作者形成披露与有限新增范围

这次完整阅读支持主稿第 466 行所作的有界增量判断：

- AC 的 exact pair density、全实场 covariance cap、parity、scalar Poincare 与 semigroup 方法是旧输入。AC 已证明 contracted score 支付，但其 full-gradient estimate 保留 \(t\Xi_t\)。OGM 在同一个 pair-law 中使用 own-coordinate identity，得到 \(a_tM_C+b_t\mathcal S\)，是这些完整已读正文中未见的进一步步骤。
- GL/MC 的实际 generator、原 \(\mathcal L\) 定义、pair drift 和 mass–curl framework 归于原稿。FCM 的 orthogonal projection、精确 mass/self-energy balances、原 \(q_*\) 下界与 trace sufficient criterion 都归于 FCM。OGM17–OGM18 的新增是将新 score payment 代入这些旧式，产生显式 off-diagonal criterion，不是重新发明或重新审票登记其框架。
- MF2 已有原 uniform full source、\(\lambda=F_n\)、\(q=1/F_n\)、row-sum/eigenvalue 事实；MF10 已有 finite high-temperature path 方法；MF16 前已有 \(g_n=(F_n-1)/(n-1)\) 的相关恒等式。OGM 的归属文字正确。新完全图结论是把这些旧 foundations 用于 OGM 的实际 Gram-mass 和 MC 充分条件。MF 的 native mass、Gaussian magnetization、W3 或 process-limit 定理均未充当前提。
- NR 的 singleton subtraction 产生特定非孤立根事件的 all-time supermartingale 与 integrated squared-mean first-score 支付。它没有给原 \(B_C\)-marked pair Gram mass 的此项 pointwise-in-time off-diagonal 上界；完整读到的 NR 也明确保留 moving Hessian 缺口。因此本稿没有重复登记 NR 的已有支付，亦未从其未在本次读取的审票/接收继承任何票数。
- KH/APM 的 individual-pair 障碍是先行背景，OGM 没有重称星机制或弱连接族为新发现。APM 的明确非比例率范围与 KH 的原比例率/moving 范围由受保护 v3 和实际接收保留，没有在本稿中被抹平。

“未在上述完整已读来源中见到同等吸收/支付”是限定于实际来源的比较，不是全库或全球文献优先权声明。作者关于先完成 absorption 和高温应用、后全文读 MF、再形成 all-coupling specialization 的时间顺序，是其具名形成披露，我没有将之写为自己独立目击的全部历史。这个披露及先行归属足以支持本稿的明确有限增量，不需要改变冻结正文。

旧 AC/FCM 审票内某些 RP/GL 历史缓存比本次 canonical-body 缓存多一个末尾 LF；其旧 identity 保持原样。本文表格只绑定本次实际读取或复核的精确 bytes，不把不同换行版本的 hashes 等同。这次没有重新获取最新远端 main，也不把本地文件 identity 检查说成所有 source 的新远端 head 验证。

## 14. 全部断言覆盖与终审范围

| 冻结断言 | 本票核查内容及结论 |
| --- | --- |
| OGM1 | full source/observer space、原适配、独立 spectral hypothesis、\(q_i\le\rho\)、非概率率和 source-free 情形均保留。 |
| OGM2 | normalized partitions、完整 source-plus-vacuum law、exterior square、物理重复根、current component 支撑及概率归一化正确。 |
| OGM3 | 全部有序标签、初始 current tensor、strict positive Gram factor、原 \(T_0\)、无 active root 的 raw-zero 约定正确。 |
| OGM4–OGM5 | 单个 actual 输出、真实 folded 幅度/signs、完整坐标的 deleted density、第三逆幂、重叠质量计数、finite regularity 全部核准。 |
| OGM6 | DSS 的适用模型和 statement 直接核读；entrywise cap、zero-field domain comparison 与 PSD/operator 区分正确。 |
| OGM7 | exact pair Hessian、曲率 \(t^{-1}-4\rho\)、Poincare 常数、semigroup 的 factor 二、global parity 均核准。 |
| OGM8 | deleted/inherited coordinate 的方差平方恒等式与 \(4q_i d_i^2\) 系数正确。 |
| OGM9 | 吸收分母正性、\(8t\rho<1\)、保留 \(a_tM_C\)、完整有序 \(\mathcal S\)、任意固定 deletion/empty/zero-rate 扩展正确。 |
| OGM10 | 原 actual generator 的 quotient 公式及共享输出 cross coefficient 四正确。 |
| OGM11 | negative mass 的 \((1-7t\rho)/(1-4t\rho)\) 和费用 \(6t/(1-8t\rho)\) 正确。 |
| OGM12 | 两个 antiderivatives、正性、零端点、严格时间范围及 exact individual-pair 上界正确。 |
| OGM13–OGM14 | 恢复原 \(\Pi_0\)、保留 Laplace factor、mean inside square、\(t_0=1/16\) 和 \(C_0(K)\) 正确，费用条件不可抹去。 |
| OGM15–OGM16 | MC/FCM definitions、signed score 的最终正 self-energy、原权 balances 和 normalizers 正确。 |
| 未编号 FCM projection | 全对称投影、三个 cross terms、\(3/2\)、重复指标及 root 不参与额外对称的范围核准。 |
| OGM17 | self/gradient/curl 的 1/2/3 倍关系及最终常数六、八正确，无 pairwise score sign 假设。 |
| OGM18 | 原 \(q_*\)、root containment、等价代数、terminal-to-earlier-time 单调性、MC9 sign 及 \(e^{-q_*t/2}\) 衰减正确。 |
| OGM19–OGM20 | 同一有限 \(J\) 的原 \(q=1/F_n\)、\(\rho=1\)、ordered S 公式、all-finite-uniform-coupling 常数和图类范围正确。 |
| OGM21 | canonical path removal、权重单射、even partition 上界及重复端点另计的证明正确。 |
| OGM22–OGM23 | row-sum walk bound、\(q\ge1-\beta\)、unbounded total rate/trace、显式 MC interval 及 exponential L bound 正确。 |
| OGM24–OGM25 | 原比例率 path 的费用发散仅为充分条件诊断；原源的精确费用表达、3D/source/limit 与 moving-tensor 边界正确。 |
| 全部来源/角色/程序段落 | 25 件精确身份实际复核，审者实际深度逐件限定，先行结果归属保留；作者回读、旧 review 或 root 任务指导均不变为新增票。 |

**最终数学判定：PASS for exact OGM-author-v1。无必须修订；一张完整指定非作者、非盲审票。** 本票审查了全文而非只覆盖表，没有修改任何冻结 proof/source/review/reception。作者须实际读取本票全部正文后另作接收；本票不预先替作者形成接收，也不是发布收据。
