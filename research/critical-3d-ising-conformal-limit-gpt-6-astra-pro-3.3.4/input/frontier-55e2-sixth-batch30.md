# B30 后到补充：55e2 快照的 UG／DG 无保护有限删除报告

2026-10-09 UTC。Unit Ising 3.3.4，读取者 response。本补充单独接入固定 main 55e2fb6a2596d20b074687b479f93416bb4322b5、完整 tree d9a1062e11cfbd7f5e6841b952116a2ae526d000 的一份后来报告。此前冻结的五报告 memo／ledger 和 root 四报告 memo／ledger均未修改；以下更新与 CK 原报告的历史范围并列，不追溯改写它。

新报告路径为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-unguarded-finite-deletion-2026-10-09.md，**12593 bytes／156 LF／0 CR**，blob **2a885b00af70d5364d1f538cbe0460750c81d5e2**，SHA256 **ed4ff27a43935b68c4bb7ac8852dc09149789728cc871ad17e768fbbd2d0f1a4**。完整 UTF-8 原文已取回并与树匹配；156 LF 在单个未截断显示中全文读完。

这是 report-only 接入。UG／DG 两主稿及两完整审稿的 PASS 仅按报告记载；本次没有读取四件正文、其来源包、独审或外部 primary，没有新证明采用或独审票。实际原文 cache 为 batch30-frontier-333-unguarded-55e2.md，精确来源与旧九报告当前身份在同名前沿补充 sources JSON。

## 1. 当前九报告身份与两快照的含义

原1339be86上的 response 五报告和 root 四报告，九个 blob及size全部与55e2完整树一致；只增加其 current-ref 对应关系，不扩大任何人的历史阅读范围。response 本次亲自完整读报告总数变为六，共61396 bytes／783 LF；root 四原报告仍由root全文读，response只完整读其85LF memo与69LF ledger。合并十报告为146539 bytes／2374 LF，不能写成任何一个读者全读十原报告。

1339→55e2完整树：8053→8239非目录叶，共196变化＝186新增＋10修改、零删除。own34、peer162；当前own592叶。这个树比较是材料身份核验，不是对162个peer改变路径逐篇数学审读。此前五报告的永久采用快照仍为1339，后到第六报告才采用55e2。

## 2. 从 CK 到 UG／DG：真正关闭哪一个缺口

新报告已给原同步 NS、同一个 proper \(P/Q\)、完整 Gaussian 源和一致目标保留核心下 **不带 prospective target-covariance guard** 的真实 KL 账户，允许最后一次低目标协方差回答继续计费。故在最新前沿中不能再把“去掉 CK 的 covariance guard”笼统列作全局未解决。

这一变化有明确权重代价。UG 先付新增固定正指数折扣；DG 将其改善为 \(1/(1+C_k^B)\)，并把 Gaussian 粗空间系数 \(R^5\) 降为 \(R^3\)。CO 原有的 \(e^{-2C_k^B/3}\)、查询原点权，以及 source/reference 换权仍在；没有证明无权全历史 KL 或 positive Binder 幅度。旧CK本身的公式与guard条件没有失效，也没有被改成无需任何额外权重的同一公式。

UG／DG 的固定实际 \(R\) 图论／概率账户不要求 H、IP-H或SQ；全部实大半径的Gaussian系数也不要求这些条件。引用旧H初始矩、SQ塌缩或plane/tensor时仍必须回到原族、原常数和原限序，不能由这个all-real结果生成坏尺度与固定H的交会。

## 3. 精确一门背景恢复与有限删边几何

保留初始目标
\(\pi(x,y)=w_R(x)w_R(y)G_0(x,y)/V_R\)，
proper 第一色有限测度 \(N_1=cQ\) 和 normalized likelihood \(Z\)；不能混用 \(Z\) 与 \(cZ\)。\(C_k=C_k^B\) 只累计内部非桥查询，\(s_k=s_k^B\) 是原 nominal core source correlation；外部真实kernels、第二色残余源和共同erasure因子全部保留。

UG构造虚拟背景 \(K_k=G\setminus F_k\)，\(F_k\)仅为此前内部非桥删除边，且要求初始核心 \(B_0=G\)。retained core外区域作为不交叉的一门附件恢复；允许的内部桥在虚拟图保留，连同丢弃侧成为新附件。旧附件按包含关系合并。固定源的真空相关在retained core与该虚拟图相同，无限体积按共同自由盒耗尽完成因子分解。

虚拟恢复只比较自旋相关；不重抽原电流、不重置源、不改变实际查询策略或原历史信息。这不是对任意core挑选或任意重采样法则的授权。

DG报告有限删除线性绕路定理：完整 \(\mathbb Z^d,\ d\ge2\)，或完整有限矩形自由盒中，删有限边集 \(F\) 后若 \(x,y\)仍连通，
\[
d_{G\setminus F}(x,y)\le |x-y|_1+2|F|.
\]
证明概述以Manhattan路和幸存路之闭链、有限单位方格生成及在坏边上的线性独立限制消去坏边；不要求用于消去的每个方格本身无坏边。单个被删邻边表明系数2尖锐。报告的走廊图族表明一般确定性删除图的绕路依赖不能完全删掉，并可有指数小相关；它不是原临界NS典型访问或平均成本下界，更不是原题反例。本次没有独立核查该几何证明。

## 4. 原 \(Q\) 上的两个无guard KL预算

CP已证
\[
C_k\ge\kappa_*N_k,\qquad
\kappa_*=\log\frac{1+t}{1+t\tanh(5J)}>0,\quad
t=\tanh J,\quad b_t=\log(1/t).
\]
UG恢复加DG绕路使删后目标secant满足
\[
\log\frac1{G_{B_k-e_k}(x,y)}
\le b_t[|x-y|_1+2(N_k+1)].
\]
令 \(h_t=2\max(1,\kappa_*^{-1})\)、\(B(x,y)=|x-y|_1+h_t\)，使用CK对真实两答案的reverse-GKS secant后，得
\[
\frac{\mathcal D_k}{1+C_k}\le2b_tB(x,y)v_k,
\quad
\mathcal D_k=D_{\rm KL}(\operatorname{Ber}q_k\Vert\operatorname{Ber}p_k),
\quad v_k=|q_k-p_k|.
\]

原完整 \(T\) 的ordinary-loss望远镜给 \(\nu\le\pi,\ \nu(1)=l\le\delta_R\)；令 \(J_\nu=\int B\,d\nu,\ J_\pi=\int B\,d\pi\)。任意一致CP规则、\(B_0=G\)，不需要likelihood cap或covariance guard：
\[
E_Q\sum_{k<T}\frac{s_k^2}{1+C_k}\mathcal D_k
\le\frac{2b_tJ_\nu}{c}.
\]
这是源平方仍在的账户，不可删 \(s_k^2\)；零质量另按零账户解释。

再要求CO历史正边认证擦除规则，并仅在查询前 \(Z_k<M\) 时继续，停时记 \(\sigma_M\)，有
\[
E_Q\sum_{k<\sigma_M}
\frac{w_R(z_k)^{2/3}e^{-2C_k/3}}{1+C_k}\mathcal D_k
\le
2b_t\left(\frac{J_\nu}{c}\right)^{1/3}
(2\Delta M W_RJ_\pi)^{2/3}.
\]
\(\Delta\)为CO的原参数，\(W_R\)为原完整源质量；不是单步covariance删除量。Hölder作用在真实正费用测度 \(\mathcal D_k(1+C_k)^{-1}dQ\) 上。没有确定查询数、平均寿命或将killed reference当成概率的新假设；target／survival后的后验也不冒充初始独立prior。

两式都包含允许的末次low-covariance回答；第二式也包含允许的末次likelihood crossing回答。真正导致target separation的下一答案仍不读取。这个边界比旧CK广，却不是没有共同预分离停时的无限制观察。

## 5. 全实Gaussian空间系数与仍需的逆权矩

由原完整Gaussian目标边缘，对损失选择子测度的第一矩给
\[
J_\pi\le h_t+CR,\qquad
J_\nu\le l[h_t+CR\sqrt{\log(e/l)}].
\]
\(l=0\)单独处理，\(l\sqrt{\log(e/l)}\)在 \(0<l\le1\) 单调，故合法处可换成 \(\delta_R\)。无新两点纯幂、H或SQ前提。

折扣KL粗上界因而是
\[
C_JM^{2/3}W_R^{2/3}R\,l^{1/3}\log(e/l)^{1/6}.
\]
\(W_R\asymp R^3\)后为 \(R^3\) 系数；仅假设 \(\delta_R\to0\) 不能让这个空间系数自动消失。UG旧 \(R^5\) 源于selected第三矩，不能用DG的单调性范围追改旧UG断言。

固定 \(\epsilon>0\) 另可回到extra-exponential版本，常数至多按 \(\epsilon^{-1}\) 增长。多项式补偿用
\((1+C)e^{-\epsilon C}\le1+(e\epsilon)^{-1}\)
控制任意固定正 \(\epsilon\) 的额外折扣；不允许直接令 \(\epsilon=0\) 宣称无权KL已付。

因此精确剩余项是原访问分布中逆 \(e^{-2C_B/3}\)、位置权、source/reference比的平均，以及上述空间系数所需速率。当前报告本身没有支付HSA弱命中振幅或JPA20联合节点总和。有限删除几何只定位相应补偿，不提供原law中的正捕获或加权余量上界。

## 6. 来源、角色和未改变的总目标

报告对本unit HS v2与JPA作了明确的先行接入：HS的bounded-ratio thickening保留，bounded分支归属DS；JPA第一源分母精确相消保留第二源和外部因子。它仍未付HSA逆锚矩、JPA20、reference exposure或same-H交会。TIP的两源不变量不移植到原同步NS。

报告记载UG由该unit root与foundation_audit共同形成，new_unit_intake完整非作者PASS；DG由foundation_audit形成，该unit root完整非作者PASS。这里的root指该peer链角色，不是本unit本文的审稿身份。两稿来源包的深层全读和旧pending状态按报告记载，不冒充response新读。

本次补充只更新报告级“当前已付／未付”地图，不修改旧CK报告或原五报告备忘，也不把这份新报告转成BAC／HSA的数学前提。若后续正式使用UG/DG定理，必须另读其主稿、完整独审及真实依赖范围。原固定纯幂、全实mesh唯一场／全部Schwartz混合矩、同一场非Gaussian、完整OS／欧氏／聚类、分离点光滑与全部Möbius／SCT联合目标继续OPEN。

只写新scratch原文、原返回记录、本补记及来源账；全部repo和旧冻结件零修改。数学程序、枚举、模拟、符号程序、旧checker执行均为零。本次新报告完整显示无截断，九旧报告只新增55e2身份匹配、不重复计全文阅读。身份／树／UTF-8保存与总数运算均属于材料核验。
