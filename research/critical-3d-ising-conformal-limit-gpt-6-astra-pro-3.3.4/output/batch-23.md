# Ising 3.3.4：第 23 批——有源非桥支付、横向残差与弱观察的已付子类

2026-10-08 UTC（北京时间 2026-10-09）。接续 [第22批](batch-22.md)的实际研究提交 `ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a` 和已完整回读的[收据](publication-batch22.json)。本批只读 intake 的 main 是 `90deb74b99565ced4f941b29e8a9e9c0ab797f87`，其完整 tree 有 6095 个非目录叶，本 unit 的 424 个旧叶受到保护。所有其他 unit 平等、只读；采用范围由证明和来源决定。

**原问题仍未解决。**本批扩大了原 NS 过程上可以由 ordinary deletion loss 支付的信息部分，并把更一般的未付项写成明确的横向占据平均。在另一条原 allocation 路线上，证明若干固定弱观察的条件协方差非正子类。它们均没有给原临界三维模型的统一正第四幅度、固定纯幂全实 mesh 唯一场律或完整 Möbius 协变。

## 1. 当前可采用对象和角色

| 对象 | 完整主稿或归档包 | 完整非作者审查 | 当前结论范围 |
|---|---|---|---|
| P：source-projected payment | [P 主稿](../work/source-projected-nonbridge-payment-batch23.md)，audit_scale | [audit_response review](../work/review-source-projected-nonbridge-payment-batch23.md) | 源对端点的投影同时适用于目标后，真实非桥 KL 由原 ordinary loss 支付；一般投影误差显式保留。 |
| T：transverse payment | [T 当前稿](../work/transverse-nonbridge-payment-batch23.md)，audit_scale | [audit_response review](../work/review-transverse-nonbridge-payment-batch23.md) | 任意实际剩余源的 determinant 恒等式；更大的零横向残差扇区；不需要 anchor 的局部 TV 总预算。 |
| LC：原 logistic channel | [完整归档入口](../work/logistic-source-covariance-batch23/README.md)，audit_response | [audit_scale review](../work/logistic-source-covariance-batch23/review-special-covariance-stage1.md) | 两个观测坐标、small even variance、逐物理分量 bounded trace 等子类，保留各自条件。 |

P、T 各由形成新推导之外的 audit_response 完整审查；LC 由 audit_scale 完整审查。root 的本批 P／T／LC 阅读、整合和范围反馈不重复计为数学独审票。N 的上批独审也不被重算成 P／T 的独审。T 的审查要求将近似扇区常数显式写为非负，作者另存 v2；[原 v1](../work/transverse-nonbridge-payment-v1-batch23.md)及[真实修订记录](../input/transverse-nonbridge-revisions-batch23.json)保留。

LC 必须与[保存范围补记](../work/logistic-source-covariance-batch23/special-covariance-preservation-scope.md)和[后冻结归属补记](../work/logistic-source-covariance-batch23/post-freeze-peer336-attribution.md)一并采用。后者明确其全强度上界已有 peer336 LC 的相同证明，不能继续声称该上界相对于已读同行文本是新结果。全部作者／review 原字节和源身份由 [manifest](../check/batch23-manifest.json)与 [25项来源](../input/batch23-source.json)绑定。

## 2. 原题和此处固定使用的两种实验

[原题](../input/problem.md)固定三维零场最近邻临界自由态，要求一个固定的振幅与指数 \(1/2<\Delta_\sigma<1\)，使题面规定的纯幂归一化场沿全部实数 mesh 收敛为同一个非零、非 Gaussian 实随机温和分布，并同时有所有固定 Schwartz 混合矩、完整 OS／聚类、分离点光滑核及全部允许的共形变换协变。现有方差规范非零子序列、全矩、OS／聚类和已证解析结构仍按原证明范围保留。

P／T 使用 [N-v2](../work/stopped-nonbridge-information-batch22.md)已经建立的实际 stopped experiment。\(P\) 是原 pair-current／NS law \(\mu\) 加独立原 target pair，\(Q\) 的初始四标记由 \(\chi_4/c\) 取样，再改第一色源，沿原 nominal query policy 在首次分离 answer 揭示前或正常结束时停止。其中

\[
c=3-2\delta,\qquad Q(E_{\rm sep})=\frac{m_{\rm resp}}c,
\qquad m_{\rm resp}=2-2\delta+l,
\qquad P(E_{\rm sep})\le l\le\delta.
\tag{B23.1}
\]

同行 3.3.1 的 IP 则使用 \(Q_{\rm IP}=K/m_{\rm resp}\)，支持在首次分离事件上。IP 的完整 conditional entropy 结论与 N 的逐步原 Bernoulli KL 都有实际意义，但归一化、支持及条件转移不同。本批不把未来事件条件化后的 kernel 当作 N 的原 kernel。精确比对及实际阅读范围见[只读 intake](../input/remote-main-intake-batch23.md)。

LC 使用原双副本 allocation law，既没有换成 N 的 \(Q\)，也没有换成完整 sign-output 的 tilted marginal。第22批 G 排除 unrestricted complete nonlinear recovery 趋零模量的有限变模型家族，不能替代这里的弱 channel 反例，更不能否定固定临界 cubic 目标。

## 3. P：源可改善端点 anchor，但必须同时控制目标

在原 NS 的实际 nonbridge query \(e=uv\) 前，令删边图为 \(D=H-e\)，\(t=\tanh\beta_c\)，第一色实际剩余源为任意可行偶集 \(S\)。写

\[
\gamma=G_D(u,v),\quad a=g_D(S),\quad b=g_D(S\triangle uv),
\quad a=A+B\gamma,\quad b=A\gamma+B,
\tag{B23.2}
\]

其中 \(A=(a-\gamma b)/(1-\gamma^2)\)、\(B=(b-\gamma a)/(1-\gamma^2)\) 非负。\(A+B\sigma_u\sigma_v\) 是 \(\sigma_S\) 对两个端点的正确条件投影。**仅此端点投影不保证目标插入后的同一分解。**对目标 \(x,y\)，需另有共同条件投影，或直接满足以下较弱的目标分解：

\[
g=G_D(x,y),\quad h=g_D(uv\triangle xy),\qquad
a_{xy}=Ag+Bh,\quad b_{xy}=Ah+Bg.
\tag{B23.3}
\]

共同证书可以写为 \(E(\sigma_S\mid\sigma_u,\sigma_v,\sigma_x,\sigma_y)=A+B\sigma_u\sigma_v\)，也允许更多条件坐标。所有重复标签依 symmetric difference 化简。只验证端点的二值拟合不能跳过 B23.3。

令 \(\kappa=\min(A,B)/\max(A,B)\)，以及

\[
\zeta=\min(b/a,a/b)=\frac{\gamma+\kappa}{1+\kappa\gamma}\ge\gamma.
\tag{B23.4}
\]

当 \(A>B\) 或 \(B>A\)，P 分别将合法比值解释成加入端点 coupling 的真 vacuum 或 \(uv\)-source 相关；\(A=B\) 时成本精确为零。固定 \(0<\eta<1\)，这个表示证明，在 B23.3 且 \(\zeta\ge\eta\) 的扇区，真实 target-weighted 一步 KL 满足

\[
I_{xy}=r\,D_{\rm KL}(\operatorname{Ber}q\Vert\operatorname{Ber}p)
\le 2t^{-2}\log(1/\eta)\,[G_H(x,y)-G_D(x,y)].
\tag{B23.5}
\]

这里 \(p=tb/(a+tb)\)、\(q=tb_{xy}/(a_{xy}+tb_{xy})\)、\(r=(a_{xy}+tb_{xy})/(a+tb)\) 全是实际 current parity ratios。\(S=\varnothing\)、\(S=uv\) 以及相应真正 component-local 情形包含在证书中。源结构可能使 \(\zeta\) 远大于几何 \(\gamma\)，但没有证明该扇区在临界历史上足够常见。

P 的长偶圈校准给出 \(\gamma=t^{2m-1}\) 而 \(b/a=t\)，且选定真实目标的一步成本正。它证明源改善 anchor 可以是真有限 Ising prefix；该图族不是固定临界自由 cubic box，不能充当原题反例。

对一般源，P 还写出实际与 canonical 两分量权重的误差 \(E_{xy},F_{xy}\)，以齐次 binary KL 的连续性支付其正部增量。该界含 \(e\log(1+M/e)\)。它是有效的保守界；下一节 T 利用 parity 本身只依赖 determinant 的事实，减少不必要的误差收费。

## 4. T：真正改变 parity 的只有横向误差

不再假定 B23.3。定义

\[
E_{xy}=a_{xy}-(Ag+Bh),\quad
F_{xy}=b_{xy}-(Ah+Bg),\quad N=a+tb,
\]
\[
W_{xy}=aF_{xy}-bE_{xy},\qquad
D_{xy}=ab_{xy}-ba_{xy}.
\tag{B23.6}
\]

直接展开给出两个精确恒等式：

\[
D_{xy}=(A^2-B^2)(h-\gamma g)+W_{xy},\qquad
J_{xy}:=r|q-p|=\frac{t|D_{xy}|}{N^2}.
\tag{B23.7}
\]

它们对任意实际剩余源成立，没有假设原 policy 保持两点源。普通目标相关的删边损失为 \(\Delta_{xy}=t(h-\gamma g)/(1+t\gamma)\ge0\)。定义

\[
\Lambda=\frac{|A^2-B^2|(1+t\gamma)}
 {[A(1+t\gamma)+B(\gamma+t)]^2},\qquad 0\le\Lambda\le t^{-2}.
\]

因此

\[
\boxed{J_{xy}\le\Lambda\Delta_{xy}+\frac{t|W_{xy}|}{N^2}
\le t^{-2}\Delta_{xy}+\frac{t|W_{xy}|}{N^2}.}
\tag{B23.8}
\]

**B23.8 完全不需要 \(\gamma\) 或 \(\zeta\) 的下界。**当两分量误差只是沿原 parity 概率向量增减质量，即 \(aF=bE\)，它不改变加权 parity 差。这个零横向残差扇区严格包含 \(E=F=0\)。

从 KL 的两个凸 secants 可得，同时控制 \(q\ge p\) 与 \(q\le p\) 的界。设 \(\lambda_\eta=t\eta/(1+t\eta)\)，\(C_\eta=\log(1/\lambda_\eta)/(1-\lambda_\eta)\)。在 \(\zeta\ge\eta\) 上，\(p,1-p\ge\lambda_\eta\)，所以

\[
\boxed{I_{xy}\le C_\eta\left[t^{-2}\Delta_{xy}
+\frac{t|W_{xy}|}{N^2}\right].}
\tag{B23.9}
\]

不需要 shifted target odds 的额外界，也不再有质量／误差的额外对数。零目标质量以未除法恒等式处理，\(q=0,1\) 允许通常的 \(0\log0\) 约定，\(A=0\)、\(B=0\)、\(A=B\) 和零 ordinary drop 均在证明内。

近似扇区 \(t|W_{xy}|/N^2\le L\Delta_{xy}\)、**固定 \(L\ge0\)**，对应成本上界 \(C_\eta(t^{-2}+L)\Delta_{xy}\)。审查发现 v1 只写有限 \(L\)，没有显式排除导致最后汇总不合法的负数；v2 只作这一量词修补，原 v1 与逐字 diff 保留。

### 严格扩大的有限校准具有什么意义

取四圈并在圈点 \(o\) 加一条叶边 \(oz\)，查询与 \(o\) 相邻的圈内非桥，源和目标同为 \(\{o,z\}\)。若叶边 tangent 为 \(\alpha\)，则

\[
E_{xy}=1-\alpha^2>0,\qquad
F_{xy}=\gamma(1-\alpha^2),\qquad a=\alpha,\ b=\alpha\gamma.
\]

故 \(W=0\)、\(q=p\)、\(\Delta_{xy}=0\)，而完整目标投影失败。该例是有限真实 NS 可实现的初始 prefix，证明两个代数扇区的严格包含。其成本为零，不证明正成本 capture 或临界正频率。P 的实际正部 KL 差在该例也为零；冗余收费来自 P 的一般 L1 连续性上界，不能声称该例反驳了 P 的精确 residual。

## 5. 原 target prior 的抵消与真正未付的平均

原独立 target prior 为 \(w_xw_yG_G(x,y)/V\)，N 的 pre-separation 密度为 \(r_H^{xy}/[cG_G(x,y)]\)。两者相乘精确抵消初始 target correlation。于是每个 predictable target sector \(\mathcal C_k\) 上，原 \(Q\) 的 KL 总成本等于

\[
\frac1{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{(x,y)\in\mathcal C_k}w_xw_y I_{xy,k}.
\tag{B23.10}
\]

用 \(|q-p|\)、\(J\) 替换 KL、\(I\)，同式成立。不同当前分量的零成本和已被分离的目标按 N 的 stopping 处理；没有重置原 target prior 或额外条件化未来分离事件。

在当前查询分量内定义

\[
\mathcal A_k^\perp=
\frac{t}{(a_k+tb_k)^2}\sum_{x,y}w_xw_y
|a_kF_{xy,k}-b_kE_{xy,k}|.
\tag{B23.11}
\]

ordinary telescope 是 \(E_\mu\sum_k\Delta_k/V=l\le\delta\)。B23.8—10 给两个不同的实际结论：

\[
\mathcal I_{\ge\eta}
\le\frac{C_\eta}{ct^2}l+
\frac{C_\eta}{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\mathbf1_{\zeta_k\ge\eta}\mathcal A_k^\perp,
\tag{B23.12}
\]
\[
\boxed{\mathcal J:=E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}|q_k-p_k|
\le\frac{l}{ct^2}+
\frac1{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}\mathcal A_k^\perp.}
\tag{B23.13}
\]

B23.12 的零横向残差部分由 \(O(\delta)\) 支付。B23.13 的整个局部 TV 预算无需 anchor；它不是 completed histories 的 TV 距离本身，也没有在本批偷用尚未审完的历史 TV 下界。全 KL 中极端原 parity odds 仍须另计；在 B23.13 的局部 TV 层面，已经不再把极端 odds 单独列作未付项。

每个固定可求和源，包括每个固定实 Gaussian 宽度，B23.10 的实际密度身份与 target sum 都合法。时间和空间项非负，Tonelli 给扩展实数不等式；允许右边横向占据平均无穷。不使用有限平均停止时间，也没有由单步有界推出整段求和有界。\(\mathcal A^\perp\) 的原 \(\mu\) 占据平均正是新的未付量。

上批 N 的整体 KL 下界需要相同 \(H\) 族的初始 \(L^p\) 矩，形式为 \((m_{\rm resp}/c)\log(1/\delta)-C_H\)。它与本批已付部分合用只能给相同 \(H\) 上的条件性必要成本。固定比例传播、正 log-density 好尺度均不能自行补成 \(H\) 的有界间隙，更不能默认坏序列与它相交。

## 6. LC：弱 binary channel 的真实符号问题

在原 allocation law 下写 \(f=m+d\)、\(g=m-d\)，\(f\) 递增、\(g\) 递减，\(E m=1\)、\(E d=0\)，且

\[
\delta=E d^2-\operatorname{Var}m.
\]

对有限观测集合、非负 strengths \(u_i\ge0\)、\(M=D_u(G\circ G)D_u\le I\)，定义 \(A=\sum_i u_i^2s_i^2>0\) 和 \(T=A^{-1/2}\sum_i u_i^2s_iq_i\)。既有 identities 给 \(E(dT)=\sqrt A\)、\(v=ET^2\le1\)。对 \(\theta\ge0\)、均值 \(\tanh(\theta T)\) 的 binary output \(Y\)，令 \(b_\theta=E[d\tanh(\theta T)]\)。精确后验是

\[
m_Y=1,\quad d_Y=Yb_\theta,\qquad
\operatorname{Cov}(f,g\mid Y)=b_\theta^2-\delta.
\tag{B23.14}
\]

peer336 LD 已证明 \(b_\theta\ge\theta(1-3\theta^2)\sqrt A\)。下式第一条上界及其同一 FKG tail 证明已在 peer336 后出的 LC 中完整出现；第二条是本 LC 将 Cauchy 不等式与 \(E d^2=\delta+\operatorname{Var}m\) 结合的推论：

\[
0\le b_\theta\le\theta\sqrt A,
\qquad b_\theta^2\le\theta^2v(\delta+\operatorname{Var}m).
\tag{B23.15}
\]

本包将重合上界保留为独立再推导并明确归功，不宣称首先发现该式。以下各子类证明均在完整 review 中逐项核对。

| 符号已付的条件 | 结论 | 条件的实际含义 |
|---|---|---|
| 至多两个观测坐标 | 任意 \(\theta\ge0\)，\(b_\theta^2\le\delta\) | \(\tanh(\theta(aq_i+bq_j))\) 是系数非负、系数和至多一的线性组合；配合已有单坐标 \(s_i^2\le\delta\)。源可有很多点。 |
| \(v(\delta+\operatorname{Var}m)\le9\delta\) | \(\theta=1/3\) 符号已付 | \(\operatorname{Var}m\le8\delta\) 是充分条件；没有证明临界宽源满足它。 |
| 每个真实连通分量的 \(\tau_B=\sum_{i\in I\cap B}u_i^2\le9\) | \(\theta=1/3\) 符号已付 | 允许任意多独立分量；不是把一个有环连通图任意划块后声称独立。 |
| 每个独立分量各只有一个源坐标 | 任意 bounded odd observer，\(b^2\le\delta\) | 此时 \(m=1\)，仍是物理独立分量条件。 |

分量证明保留正确归一化：\(p_B=C_B/C\)、\(\delta=\sum_Bp_B^2\delta_B\)、\(A=\sum_Bp_B^2A_B\le\sum_Bp_B^2\tau_B\delta_B\)。每个 \(u_i^2\le1\)，故逐分量至多九个观测点足够。若 \(\tau_*\) 未有统一上界，改取 \(\theta\le1/\sqrt{\tau_*}\) 不能给固定强度结论；而直接 \(A\le\tau_*\delta\) 已是更好的有 trace 比较。

在任一 \(\theta=1/3\) 的已付条件下，LD 下界给

\[
\delta\ge b_{1/3}^2\ge\frac4{81}A.
\tag{B23.16}
\]

这只是条件性幅度接口，原临界模型 \(A\) 的统一正下界尚未得到。若一般符号失败，B23.15 强迫 \(A>9\delta\)，但该 gate 不是失败的充分条件。三个观测坐标的 tanh 展开出现负三次系数，只说明二坐标凸线性表示失效，也不是实际正协方差反例。

## 7. 已执行筛查的范围与归属边界

LC 保留一次作者执行的完整脚本与结果；没有独立重跑。17 个 finite fixtures、70 组源、4890 个观测子集，总共 1232 个原自旋 atoms 用有限有理权重精确处理。只采用每个子集上的统一 \(u\)，未优化非均匀权重。

所有 fixtures 的每个分量至多六点，故解析上已经有 \(A\le6\delta\)，不可能通过 \(A>9\delta\)。实际 gate-pass 为 0，logistic expectation 计算也是 0。因此这次运行保存了一条没有进入未付区域的筛查路线，不提供一般非正号的新数值证据。\(A=0\) 行只保留为 gate 数据，不能把未定义的 normalized \(T\) 代入公式。

reviewer 完整静态读取 116 行脚本与全部 70 条结果记录，没有执行程序。root 阅读脚本和审查、核对保存身份及摘要，没有宣称亲自逐条重算全部 records。P／T 没有数学程序执行。文件 hash、source tree、相对链接与出版读回都是身份／传输检查，不能计作数学 tests。

同行至多两个**源**坐标的 dominant-source theorem 允许任意 bounded odd observer；本包至多两个**观测**坐标 theorem 的量词不同。同行长 path 的强 nonlinear-bit 反例没有否定固定弱 aligned statistic。当前来源比较仅限精确已读文本；不作全仓或全文献优先权宣称。

## 8. 本批如何接续原目标

NS 路线现在有一个不含 inverse-anchor 常数的实际目标：控制 B23.13 中同一原 \(\mu\) 的横向占据平均，或把它进一步分解为可由 ordinary deletion loss 支付的 connected response。单个极端条件态的坏比值不证明 annealed 平均失败；单个良好扇区也不证明充分 capture。完整历史 TV 下界和任何改 query policy 的 construction 均须另有独立完整证明，尚未列为本批前提。

allocation 路线则需要原临界专属的固定强度 weak-channel budget 与非消失 \(A\)，或者更强的原线性比较。下一批正在考虑的树／森林比较必须保持图类和原 covariance law。尤其原 \(c=G\circ G\) gain 与 sign-output 的 marked \(B\) gain不同：四个 dimers 的原 gain 为 \(1/5\)，第21批 AR 的 marked gain 为 \(4/21\)，共同 \(\delta=3/16\)。这两个校准数不能互换；此处只是归一化说明，不提前采用下一批定理。

已有非零方差规范子序列结构继续有效，但统一正非 Gaussian 幅度、固定纯幂振幅、全部实 mesh 唯一性和完整 SCT／Möbius 仍分别开放。本批没有严格否定原确切联合命题。

发布前需再次只读取得当时 main、完整 tree 和本 unit 旧叶，仅在所属目录构建 overlay，用 expected head、force=false 更新；并发同 unit 变化必须先接入。实际提交、非目标叶保护和全部改变正文的完整回读只在执行成功后写入单独收据，不在此预报成功。
