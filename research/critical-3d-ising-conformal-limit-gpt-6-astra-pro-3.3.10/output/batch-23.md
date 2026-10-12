# 第二十三批：同源 walk 障碍方差的精确阶与条件性 Ising 接口

Unit **Ising 3.3.10**，2026-10-12 UTC。完整题面见[原输入](../input/problem.md)。本批的数学输入固定在已发布的 NCO22 提交 70b71b85b207307ffb5df0e468de5aba52c4839e；接续前本 unit 的实际 tree 为 dc0905667486c44f7625f9817171792beffef92c，含 369 blobs。后者是 unit tree 身份，不是新的研究提交。

**新主稿 WOV 已通过唯一非贡献者全文独审，原作者已完整读回并接受全部审票，无数学修订。** 本报告整理已审结果，不增加独审票。完整联合目标仍未证明，也未得到针对原确切模型与量词的严格否定。第 23 批的远端提交身份不在准备阶段预填；第二十二批实际发布和论坛记录由其[发布回执](publication-batch-22.json)保存。

## 1. 本批已证明的结果

在三维整数格点上，保持完整 Gaussian 源

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad R\ge1\text{ real}.
\]

取每条有向最近邻边跳跃率为一、总率为六的连续时间 walk，记其 Green 核为 \(g=(-\Delta)^{-1}\)。NCO 构造的独立障碍边缘律满足

\[
\mathbb P(\mathcal O^u\cap A=\varnothing)
=e^{-u\operatorname{cap}_g(A)}
\quad(A\subset\mathbb Z^3\text{ finite}),
\qquad D^u=\mathbb Z^3\setminus\mathcal O^u.
\]

容量始终是 \(g\) 下非负概率电荷最小能量的倒数。若换用离散时间 Green，它等于 \(6g\)，对应经典障碍 level 为 \(6u\)；没有依赖尺度的归一化改动。有限诱导域的 killed 核为 \((6I-\operatorname{Adj}_D)^{-1}\)，保留离开该域的跳跃率。

令

\[
\mathcal W_R(u)=\mathbb E\, w_R^{\mathsf T}g_{D^u}w_R.
\]

删除起点或终点使相应 kernel 行、列为零，自动限制同一个源。[WOV6–7](../work/walk-obstacle-variance.md)证明

\[
\boxed{\mathcal W_R(\alpha/R)
\le CR^5\min\{1,\alpha^{-2}\}
\quad(R\ge1\text{ real},\ \alpha>0),}
\]

以及

\[
\boxed{\mathcal W_R(\alpha/R)
\ge cR^5\min\{1,\alpha^{-2}\}
\quad(R\ge1\text{ real},\ 0<\alpha\le R).}
\]

常数只依赖固定 walk 归一化和维数。因而 \(1\le\alpha\le R\) 上的 \(\alpha^{-2}\) 是匹配的精确阶。上界控制完整两端源的普通二次型，覆盖非对角求和；源未变成 trace、点源、边界源或永久截断源。

这些是独立 walk 探针的无条件估计。原自由删域 Ising covariance 尚未与这个 killed covariance 比较，原 signed OS stress Gram 也没有由此受控。

## 2. 证明的核心：分数矩、占据能量与完整行和

三维热核的直接 Fourier/Poisson 估计给
\(p_t(x)\le C(1+t)^{-3/2}\) 和 \(g(x)\asymp(1+|x|)^{-1}\)。
固定 \(q=5/2\)，将 Green 矩在 \(\sqrt t\) 球内外分开，得到

\[
E[g(X_t)^q]\le C_q(1+t)^{-q/2},
\qquad
\|g(X_t)\|_q\le C_q(1+t)^{-1/2}.
\]

条件 \(q<3\) 保证局部空间和的正确阶。对每个 \(t>0\)，walk 在时段 \([0,t]\) 的 range \(A_t\) 有限；使用其归一化占据测度作为容量试探电荷。若

\[
I_t=\int_0^t\int_0^t g(X_s-X_r)\,ds\,dr,
\]

则 \(\operatorname{cap}_g(A_t)\ge t^2/I_t\)。Minkowski 只使用各增量的边缘分布，给

\[
\|I_t\|_q
\le2C_q\int_0^t(t-v)(1+v)^{-1/2}\,dv
\le C_qt^{3/2}.
\]

这里没有把不同时间增量当作独立。由 \(e^{-z}\le(q/e)^qz^{-q}\)，

\[
E e^{-u\operatorname{cap}_g(A_t)}
\le\min\{1,C_q(u\sqrt t)^{-q}\}.
\]

条件 \(q>2\) 使时间尾可积，故

\[
\int_0^\infty E e^{-u\operatorname{cap}_g(A_t)}\,dt
\le Cu^{-2}.
\]

先条件于完整测试 walk，再用障碍避集律和非负 Tonelli，可将该积分准确识别为 \(\mathcal K_u=\mathbb E g_{D^u}\) 的完整行和。核的对称性于是给每个有限实源

\[
|f^{\mathsf T}\mathcal K_uf|\le Cu^{-2}\|f\|_2^2.
\]

对完整 Gaussian 以单调有限截断传递，\(\|w_R\|_2^2\asymp R^3\) 给 \(\mathcal W_R(u)\le CR^3u^{-2}\)。无障碍的同源二次型为 \(\asymp R^5\)，两者取小便得 WOV6。没有将随机域 covariance 经仅局部障碍收敛交换极限。

## 3. 下界与微观强度的边界

在 \(0<\alpha\le R\) 下，令 \(L=R/\max\{1,\alpha\}\)。此时 \(1\le L\le R\) 且 \(uL\le1\)。walk 的平均平方位移为 \(6t\)；取足够小的固定时间倍数，最大不等式保证 walk 在 \(cL^2\) 时间内保持在半径 \(L\) 球内的概率有统一正下界。

限制起点于 \(|x|\le R\)。上述事件上，两端原 Gaussian 权重均有统一正下界，range 直径至多 \(2L\)，其容量至多 \(CL\)，避集权重也有统一正下界。对起点和时段积分给 \(cR^3L^2\)，即 WOV7。这个事件无需与终点或容量独立。

下界不能保持同一个正的常数扩展到全部 \(\alpha>R\)。WOV22–23 另给所有 \(u>0\) 的指数限定：

\[
cR^3e^{-u/g(0)}
\le\mathcal W_R(u)
\le CR^3u^{-2}e^{-u/(2g(0))}.
\]

下界保留无跳跃路径，其时间积分恰为 \(1/6\)；上界使用非空集合容量至少 \(1/g(0)\)。因此固定 \(R\) 而 \(\alpha\to\infty\) 时是指数尺度；未声称精确微观指数渐近，也没有把上界的全参数范围误传给匹配下界。

## 4. 原 Ising 所需的比较仍是额外输入

原模型继续是固定 \(\beta_c\)、零外场、最近邻单位耦合的临界自由态。保留

\[
F_R=G*w_R,\quad \lambda_R=F_R(0),\quad
V_R=w_R^{\mathsf T}Gw_R,\quad
\mathcal A_R(u)=\frac{\mathbb E V_R(D^u)}{V_R},
\]

其中 \(V_R(D)\) 是原温度与原源限制下的实际 free-domain Ising 方差。Gaussian 中点恒等式无条件给 \(V_R\ge cR^3\lambda_R\)，但没有给 \(\lambda_R\ge aR^2\)。

WOV26–29 采用以下明确的充分假设：

1. 存在固定 \(a>0\)，使所有充分大实 \(R\) 满足 \(\lambda_R\ge aR^2\)。
2. 存在无界集合 \(\mathcal J\subset[1,\infty)\)。对每个固定 \(\alpha\in\mathcal J\)，存在有限 \(C_*(\alpha)>0\) 和 \(R_0(\alpha)\)，使所有实 \(R\ge R_0(\alpha)\) 满足
   \(\mathbb E V_R(D^{\alpha/R})\le C_*(\alpha)\mathcal W_R(\alpha/R)\)。
3. 沿该集合 \(\liminf_{\alpha\to\infty,\ \alpha\in\mathcal J}C_*(\alpha)/\alpha^2=0\)。

在这些假设下，

\[
\mathcal A_R(\alpha/R)
\le \frac Ca\,\frac{C_*(\alpha)}{\alpha^2}.
\]

先选定一个使右端小于固定 \(\theta<1\) 的允许 \(\alpha\)，再取全部超过其阈值的实 \(R\)，恰好得到 NCO29。没有令 \(\alpha=\alpha_R\)，也不要求各 \(R_0(\alpha)\) 一致有界。统一常数比较足够；\(C_*(\alpha)=O(\alpha^\gamma)\)、\(\gamma<2\) 也足够。该 liminf 条件仅为充分条件。

随后沿 NCO 已保留的原 ordered-source/current law，可得到固定 \(M,b,\eta>0\) 及实阈值 \(R_*\)，使

\[
Q_R(S\subset Q_{MR},\ c_R(S)\ge b)\ge\eta
\qquad(R\ge R_*\text{ real}).
\]

这里仍是原生完整 marked odd-edge component，重复物理端点保留 mark，未被假设总是 singleton。经既有容量—四阶亏损不等式，可条件性得到正非高斯幅度。**原平均 Ising 比较及正幅度假设均未证明；本批没有无条件取得这一容量事件。**

## 5. 为什么端点保留估计仍不足够

原 GKS 域比较及障碍平均只给 WOV30 的合法证书

\[
\mathcal A_R(u)\le\mathcal P_R(u)
=\frac1{V_R}\sum_{x,y}w_R(x)w_R(y)G(x-y)
e^{-u\operatorname{cap}_g(\{x,y\})}.
\]

对不同端点，二点最小能量在等质量电荷取得；对相同端点则是 singleton。两者统一为

\[
\operatorname{cap}_g(\{x,y\})
=\frac2{g(0)+g(x-y)},\qquad
e^{-2u/g(0)}\le\mathcal P_R(u)\le e^{-u/g(0)}.
\]

因此每个固定 \(\alpha>0\) 下，\(\mathcal P_R(\alpha/R)\to1\)。这只表明该上界证书不能支付固定收缩，没有给实际 \(\mathcal A_R\) 趋于一的下界。下一步要控制保留端点之间实际 Ising 相关对内域删除的响应。

NCO 已修订的直段例子仅排除所有诱导域统一的 entrywise killed-Green 支配；同一直段有统一 ordinary PSD 比较。它不排除本批要求的同源平均比较，不能当作 NCO29 或 WOV26 的反例。

## 6. 完整审查、归属和固定身份

| 文件身份 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| WOV 被审数学冻结 | 25,873 / 416 | 5ae6dec49b147cf1462049ae1af03a7268737484 | f329d06d7ae627ea5ffde1813741e2a441b5ac7c79343559716dbe60abe09e27 |
| WOV 接收状态版 | 26,717 / 416 | 90450d2990fcecccfef0a25637225051f29a0685 | 958f041a6b644592b2d9a250da7192f08ca0a5133700b57f742ec983fd1a687f |
| 唯一独审 | 28,815 / 291 | 2540a5a2f2ac8adc7a8fcf0e0ec453294f4b31b4 | 3c212df375189cdbf7b3cb52bb7ffe18505082a479a8e65603e328ab7a324c69 |

/root/native_route 是主稿作者；/root 提供分数矩和 Minkowski 核心论证，两者属于共同数学开发，均不作本稿独审票。唯一非贡献者 /root/stress_route 在冻结前没有接触其开发稿，完整读取 416 LF 并独立重建 WOV1–31，给无数学修订 PASS。独审者此前另行核对过公共 NCO 来源的二点容量公式；该并行推导未提供给作者或用于本稿，重叠已在审票披露。

原作者随后实际全文读取并接受全部 291 LF 审票，明确接受原源、归一化、参数域、限序、条件性及来源边界。作者读回不增加第二票。接收后只改两处状态字符串；整合者完整读取该差异并在内存中逆替换，逐字节恢复上述数学冻结身份。新增 844 bytes 不改变 LF 或数学正文。

直接 operative 来源是 NCO 最终 37,756 bytes / 462 LF，blob bf5f42cc22f1237ab6aac4946ca192d583b8768f，SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a。作者和独审者均已全文实读；独审者另外直接读取固定 RI v3 的 introductory avoidance、(1.3)–(1.9)、Remark 1.4 和 Proposition 1.5 完整证明至 (1.64)。作者在此前 NCO 工作中的 primary 读深保持既有记录，不伪称本批重新通读全部原文。NCO 的更早 ancestors 未被递归升级为本批新独审。详见[来源账](../input/batch23-source.json)和[综合采用范围](../msg/review-batch23-scope.md)。

## 7. 发布范围和接续

本批准备的九个路径为：三个导航 ENTRY、README、open-estimate；WOV 主稿及唯一独审；本报告、来源账、综合范围记录；以及第二十二批真实发布回执。远端刷新、以实际最新父版本作非强制 expected-SHA 更新、13 个 peer 的保留及最终读回由 root 统一执行。本报告没有把计划步骤或未来提交写成已经发生的发布。

本批数学采用仅限上述 walk 定理、条件性原 Ising 接口及端点证书的准确局限。未纳入其他候选或未审开发稿，也不以不完整代码搜索声明优先性。整合没有运行模拟或以数值枚举代替证明。

继续工作的具体对象是 WOV26 的原同源平均 Ising 方差比较及其 \(C_*(\alpha)\) 费用，或不依赖正 Coulomb 幅度分支的原生几何机制。SSH29、原 signed stress/SF16/CS33、共同非零 Ward 幅度、固定纯幂全实网格非零非高斯场、全部 Schwartz 混合矩、完整 OS 和 Möbius/SCT 联合目标仍保持各自未闭合状态。
