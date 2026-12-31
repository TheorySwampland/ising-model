# 远端 main 各 unit 的研究审读与接续依据

Ising 3.3.4，接续批次 20，2026-10-08 UTC。合并整理：Lacia / `audit_response`；分工审读：`audit_native`、`audit_scale`、`audit_response`。本文件属于 3.3.4 的输入记录，没有修改同行 unit。它合并三份本轮只读备忘，并补入本 unit 的实际批次 19 状态；研究结论不按 unit 编号、创建时间或作者身份排序。

**初始审读快照为远端 main `af963525edfaa99e6a50b92c84ebebe627a43117`。** 主体与初始来源表固定于此快照。末节另记发布前 `78f6b73a64659dce9db4ea8d816ecd09305727e4` 的限定补充，不能把后到文件倒填为起点已经核读的输入。后一个快照中，3.3.6 已完成实际无限 current component coloring 的接口，3.3.10 已有第一批成果；这两项更新不能继续被列成全局未完成或仅初始化。

Owner 已说明旧会话末轮没有正文回答。本轮从远端文件核对，不假定旧会话有未发布数学成果。起点本 unit 的 ENTRY 仍以批次 18 为首条，而远端已有批次 19 主稿与交接；以下以实际文件内容为准。root 的发布前检查另报告本 unit 361 个既有 blob 未发生并行变化；这个后续仓库状态检查不扩大数学审读范围。

## 1. 原始问题：必须共同成立的义务

本 unit 的[完整题面][OWN-PROBLEM]固定如下模型。取三维整数格点上的最近邻铁磁 Ising 模型，单位耦合、零外场、临界逆温度 \(\beta_c\)，并取自由边界盒耗尽得到的无限体积态 \(\mu_{\beta_c}^{\mathrm f}\)。目标是证明存在**同一个固定** \(\Delta_\sigma\in(1/2,1)\) 和 \(c>0\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]

完成下列联合要求。也允许针对这个确切模型和全部量词给出严格否定；本次所见材料没有给出这种否定。

| 义务 | 原题的完整要求 | 当前审读所见边界 |
|---|---|---|
| 固定规范 | 一个固定纯幂与有限非零常数 \(c\)，指数在指定开区间内 | 方差规范、上下幂界、慢变因子、条件性 exponent/amplitude 判据均不能自动提供该常数 |
| 完整随机分布极限 | \(a\downarrow0\) 的全部实网格在 \(\mathcal S'(\mathbb R^3)\) 中依分布收敛，无须抽子列 | 受控子列、tightness、两个保留近似之间误差小，不自动给完整 law 唯一性 |
| 全部混合矩 | 每个 \(n\ge1\) 和每组实 Schwartz 函数的混合矩收敛到有限极限矩 | 一致矩界可支持后续转移；它本身不证明这些极限都存在且相容 |
| 非高斯性 | 至少一个实 Schwartz 探针 \(\Phi(f)\) 非 Gaussian | 对实际 Ising 极限可借正源第四缺陷、正确规范的 Lee–Yang 零点等证书；尺度一致的正幅度尚未取得 |
| Scalar OS | 正则性、欧氏不变性、对称性、反射正性与聚类 | 已有部分有限或子列转移；完整指定极限的全部公理仍须接通。尤其聚类不可用形式谱陈述代替 |
| 分离点核 | 所有离对角 \(n\) 点函数光滑，并有 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\) | 原模型点态幂、固定二点幅度与所需正则性的联合结论尚未由本次材料闭合 |
| 完整共形 | 所有 Möbius 变换及所有无极点的有限分离元组满足下式 | 平移、旋转、缩放或局部 Ward 形式不自动包含特殊共形；应力接触与远场电荷仍需原模型控制 |

共形要求的准确公式是

\[
S_n(gx_1,\ldots,gx_n)=
\prod_{i=1}^n\Omega_g(x_i)^{-\Delta_\sigma}S_n(x_1,\ldots,x_n),
\qquad g^*\delta=\Omega_g^2\delta.
\]

这里 \(g\) 遍历 \(\mathbb R^3\cup\{\infty\}\) 的 Möbius 变换；每个 \(x_i\) 与 \(gx_i\) 都有限且元组分离。Precision A 明确包含特殊共形及其有限域。把变换限制为普通 \(\mathbb R^3\) 上处处定义的共形微分同胚，只会检验相似群，达不到题面。

三个分工都完整读了各自四个 unit 的 `input/problem.md`；本次合并又完整读了本 unit 题面。数学义务一致，题档 blob 因各自引言、来源记录等不同而不必相同。以下所有可用输入均须保留原来的模型、source、概率律、尺度集合和极限顺序。

## 2. 13 个 unit：平等状态与实际阅读深度

下表是一张研究导航，不是完成度评分。每个结果仍以本文件后文的假设和固定来源为准。“全文”只修饰明确列出的文件，不能扩成整个 unit 的历史证明链。

| Unit（目录简记） | 初始快照中最有用的已核内容 | 关键尚缺 | 实际阅读边界 |
|---|---|---|---|
| plain：`critical-3d-ising-conformal-limit` | 实际 susceptibility 的全尺度增长改进；规范 cocycle；有符号尺度 drift | 极限指数、固定幅度积分、完整 law drift | ENTRY、题面、input README 全文；五篇列明主证全文；长 status 仅当前节和定位搜索 |
| `critical-3d-ising-conformal-limit-2` | 实际轴向对数增益；纯幂二点的标量 gate；第四缺陷角距离与 corrector 上界 | 原 source 路径的真实长度/累计损失、尺度与 Ward 误差 | ENTRY、题面、input README 全文；三篇列明正文全文；长 status 仅选段 |
| Defect | 合法 allocation/FK 查询中的四臂 partner-response 证书 | 原偏置查询律下所需 arm 频率或同一查询的正 overlap | ENTRY、题面全文；legal-query-arm-response 全文；drift 只核定义与合法律；较新 entropy/AS 仅状态 |
| Ising 3.3.1：`…-gpt-6-astra-pro` | 原 NS 寿命尾；终端 fragment 的同账户预算；唯一首分离的原 kernel/源比恒等式 | 晚查询 source amplification 与实际 stopped capture | ENTRY、题面全文；QH、FB 主证；SE/SP/KS 在本批后续 SRB 审查中另全文读；祖先不整链重审 |
| Ising 3.3.2 | 真正 spin prediction 与删除的差；自然平面 occupation measure 及 \(s<1/2\) 容量 | augmented→native/physical prediction 转移与端点对数损失 | 题面全文；巨大 ENTRY 只当前及相关历史节；PB/NPM 证明主体直接核读；未将 status 全取回记为全读 |
| Ising 3.3.3 | 任意有限图的三 current Harnack/corner 正表示；single-current positive component 上界；source-height 障碍 | 原临界晚响应的有限高度质量与空间相遇 | 题面全文；长 ENTRY 只当前及相关历史节；TC/PT/RHC/CIC 主体核读；SC/vacuum-switch 仅入口级 |
| Ising 3.3.4（本 unit） | 批次 19 精确单边响应、整块三端口无源压缩及误差预算 | 非消失第四幅度、平方 transport 损失与全局义务 | 本次 ENTRY、题面、input README、batch19 输出及 ER 主稿全文；较早 SR/NP/CGF 等只按入口记录，不另称新审 |
| Ising 3.3.5 | 同 SQ 的 plane-supported 全时间 collapse；Lee–Yang 刚性；完整条件 Ward 桥 | 正 witness、实际应力/contact/trace 和特殊共形远场控制 | ENTRY/题面/input README 全文；PG/Lee–Yang/Ward 全文；NE 仅 §§2–6，UP 仅报告，open-estimates 仅末段 |
| Ising 3.3.6 | 原 source current coloring 与 allocation 的精确律；whole-union even 修正；原 collar 响应增益 | 起点 CC23 尚保留 actual infinite coloring；**后到 F 稿已补上**。宏观第四幅度仍缺 | 起点 ENTRY/题面/input README、README/status/msg 与三主稿全文；后到范围单列末节 |
| Ising 3.3.7 | 同源 Lee–Yang \(D^{-1/4}\) 阈值；半空间信息；Riesz Gaussian boundary 无限秩 | 实际临界 exponential-square 上界与 boundary-sufficiency 转移 | ENTRY/题面/input README 及所列三正文全文 |
| Ising 3.3.8 | 实际 grid 条件化、FK head/Gaussian tail 的可求和去除误差；retained curvature gate | 保留模型在物理尺度间的比较与衰减 | ENTRY/题面/input README 与四篇主证及 batch 输出全文 |
| Ising 3.3.9 | 原态真实磁场上/下响应、有限输入证书与实数好尺度 | 同尺度 plus-boundary 与 bulk fluctuation 的幅度比较 | ENTRY/题面/input README、README 和四篇主证全文；未运行其校准 |
| Ising 3.3.10 | 起点只有 ENTRY 与 input 初始化 | 起点没有研究主稿；**后到 batch01 已有 DLR/几何/SCT 条件接口** | 起点三输入文件全文；后到仅 batch01 报告全文，不声称主稿全审 |

审读者 `audit_native`、`audit_scale` 的原备忘在此作为有明确角色和范围的合并输入。合并者没有因为读了两份备忘而自称新读了其中所有主证。对 PB/RHC，原读取输出只截断了末尾历史或来源文字附近，证明主体已核；本表保留这个有限边界。Root `AGENTS.md` 已完整读，blob `a25aef365903faa0f4faed1f8b6255385620b25d`；未读 `AGENTS2.md`。

## 3. 实际尺度与固定规范

### 3.1 Plain unit：增长改进不等于规范收敛

令 \(G\) 为原无限临界自由态二点函数，\(q(n)=G(ne_1)\)，\(\chi_N=\sum_{x\in B_N}G(x)\)。这是无限态 kernel 的部分和。已核主证给

\[
cN^{4/3}\le\chi_N\le CN^2,
\qquad \chi_N/N^{4/3}\longrightarrow\infty
\]

沿全部整数尺度成立，但后一个结论没有速率。关键是 DCPP shell 输入与滑动红外比较；bubble divergence 只提供至少 \(3/2\) 的增长指数 limsup，不能变成全尺度 \(N^{3/2}\) 下界。固定正平滑源的方差与 \(a^{-3}\chi_{1/a}\) 可比，因此其方差规范满足相应幂界和 \(b(a)=o(a^{13/6})\)。这些可支付 source 截断或投影误差，不能识别指数。[P1][P2]

规范比 \(r_a(\lambda)=b(a)/b(a/\lambda)\) 是精确 cocycle。若指定的二倍、三倍方差比均收敛，可推出 regular variation \(b(a)=a^\kappa\ell(1/a)\)，在该条件下有 \(9/4\le\kappa\le5/2\)。还须 \(\ell\to A\in(0,\infty)\)，才得到固定纯幂常数。有符号误差级数收敛是准确幅度 gate；绝对可和只是较强充分条件。两个几何网格上的 law 收敛也能条件性地消除 dilation orbit，但这两个前提尚未证明。[P3]

几何 scale drift 使用 \(A=-x\cdot\nabla\)、归一 covariance form \(Q_t\)，得到

\[
k'(t)=Q_t(A\psi,A\psi)+Q_t(\psi,A^2\psi)-2Q_t(\psi,A\psi)^2.
\]

极限指数、\(\int(k-\kappa)dt\) 的幅度、确定测试族上的 characteristic-functional drift 是三项不同任务。实际 current-Hessian 上界及重复边 \(\partial_e^2G=-2G_e\partial_eG\le0\) 都是 thermal 导数，不能替代这些有符号几何任务。[P4][P5]

### 3.2 Unit −2：更强轴向增长与可传递的缺陷角

直接核读的轴向结果是

\[
\frac{N^2q(N)}{\log N}\to\infty,
\qquad
\frac{\chi_{2N}-\chi_N}{N\log N}\to\infty.
\]

它不等于 regular variation。另稿把 \(q(n)\sim An^{-p}\)、\(1<p<2\) 与 full Schwartz 二点纯幂极限作等价化约，\(c=A^{-1/2}\)；等价中的 uniform isotropy/tangent-radiality 沿用明确采用的旧定理，本次未重审其全部证明。标量渐近本身没有得到。[U2A][U2B]

对 variance-one 正源，\(\delta=(3-EX^4)/2\)，corrector 满足

\[
\mathcal E\le\frac{\delta(1-\delta)}{2(1+\delta)}.
\]

两正源还满足

\[
|\arcsin\sqrt{\delta_f}-\arcsin\sqrt{\delta_g}|
\le\sqrt2\arccos E[XY],
\quad
\delta_g\le2\delta_f+\pi^2(1-E[XY]).
\]

这需要原 source 路径的 covariance-angle 长度或累计损失；Gaussian-width 路径的该预算没有证明。其导数仍有有符号 cross-Dirichlet 项，不能换成正平方。[U2C]

该 unit 的选段 status 还报告 endpoint Gaussianity、较广的子列 OS/欧氏性质及 plane/thermal/deletion 进展。本次不把这些 status 陈述升级成整条新审。尤其据其所述 endpoint theorem，非 Gaussian 候选需严格 \(\Delta_\sigma<3/4\)；这是额外已采用结果所给限制，不改写原题 \((1/2,1)\) 的量词。[U2S]

### 3.3 Ising 3.3.8：已控制去除，未控制留下的物理尺度变化

实际 spacing-\(r\) grid 条件化保留原 spin law。DLR/DSS 在任意有符号已钉边界下给 residual 的条件 sub-Gaussian proxy \(\chi_r\sum w_x^2\)。归一 source 的固定 \(L^p\) 误差是 \(O(\sqrt{\chi_r/\chi_L})\)，混合矩误差是 \(O(\chi_r/\chi_L)\)；强 \(\mathcal S'\) 转移另用加权负 Sobolev。\(r\le L^{2/3-\eta}\) 给全实尺度速率，临界 \(r\le CL^{2/3}\) 仍有无速率消失。嵌套投影的正交性支付全部层数，规范变化是趋零 coboundary。[R1]

实际共同 FK 耦合中保留最大的 \(J\) 个 cluster vectors，把余下独立符号换成带**完整随机跨尺度 covariance** 的 Gaussian，光滑测试及固定矩误差为 \(O(1/J)\)。小 cluster 删除成本也可和；这只证明近似误差可和，未证明保留近似自身为 Cauchy。保留对象仍有大 cluster vectors、随机 cross-scale covariance 与 \(\Gamma_{2N}/\Gamma_N\)。选择后的 tail 不能自动套用完整 Ising source 的第四符号。[R2]

另有至多三个正背景点的六阶符号，但不能 coefficientwise polarization；真实两点反例系数 \(8g(1-g)(3g-1)\) 在远点 \(g<1/3\) 时为负。retained curvature 的去除误差可积，剩余充分 gate 是

\[
\int_1^\infty(1+\log L)|E\mathcal H_L|\,\frac{dL}{L}<\infty.
\]

目前仅有保留统计量有界，无所需衰减。该 gate 即使闭合，也仍须另付完整 law、非 Gaussian 与特殊共形。[R3][R4]

## 4. 原 current、实际查询和预测转移

### 4.1 Ising 3.3.1：首分离已无重复，源比分母仍在

QH 在原无额外加权 NS law 下给

\[
\mu_L(\tau>s\Theta_L)\le\min(1,Cs^{-1/2}),
\]

且 \(q<1/2\) 阶寿命矩一致有界，不需要 SQ 或小 Binder 假设。响应加权的 QH16 控制的是被选 prefix 超时质量，不能解释成改变权重后完整寿命的同一尾界。[N1]

FB 把最终实际余图中每个 component 的原固定 source 质量分成普通损失与保留方差，以实际 anchor correlation 的正试探同账户支付；finite-fragment spectral radius 可以进入系数，唯一无限 component 的 \(b=1\) 项也保留。它证明必要限制，不证明某类 fragment 或 active capture 有正质量。[N2]

最直接的新接点是 FB21、FB23–24。每个被分开的 target pair 只在第一条真实 remaining-graph bridge 上计数。原 kernel 的全部 cross-cut 成本至多 \(V\ell\)，而原 source response 在这一刻等于

\[
\frac{g_H(S\triangle x\triangle y)}{g_H(S)}.
\]

这是非负 source-inserted ratio，可能很大，不能称为正 spin law 的方差。SE 的 forbidden-branch recurrence、SP 的 \(E\ell\le\delta\)、KS 的 killed-source 尾取消保留原 marks 与两色 law，并在固定完整 Gaussian 尺度成立。小的晚期 island 未必带原 mark，不能重新使用初始 singleton 的归一抵消。[N2][N3][N4][N5]

### 4.2 Ising 3.3.2：spin prediction 与 augmented occupation 分别有进展

PB 先在确定图定义真正 spin projection \(P(C)\)、free vertex-deletion loss \(L(C)\) 与 \(B(C)=P-L\ge0\)，再按原 pair-plus-vacuum law 平均，得到 \(\Pi=\delta+b\)、complete-component collision \(\Theta=\Pi+s\)，\(b,s\ge0\)。真正 prediction/native 转移可能比支付所有 augmented excess 弱。集体 loop 校准排除 \(b\le\varepsilon(t_{\max})\delta\)、\(\varepsilon(t)\to0\) 的 blanket 版本，没有排除固定常数 \(b\le C\delta\)，也没有证明三维 critical 版本。[A1]

NPM 在其**同一指定 SQ**、原 bulk-source 完整 component law 和自然平面规范上，无须 \(\delta\to0\) 已有实际正 occupation measures 的 tightness、正局部强度、二阶界、near-diagonal bound 及每个 \(s<1/2\) 的有限能量和正概率 \(s\)-capacity。这个容量不是 physical spin prediction 或 native capacity。\(s=1/2\) 的 logarithm 未消失。再加 \(\delta\to0\) 才得到与 moving scalar spectral exponential laws 的固定测试匹配；不预设一个跨尺度共同 spectral process。[A2]

所以即便今后证明 \(b_R\le C\delta_R\)，仅和当前 \(c/\log R\) 端点容量组合也不能给正 Binder liminf。实际 source 传递与端点损失须同时处理。

### 4.3 Ising 3.3.3：一般有限 Harnack 已闭合，临界放大未闭合

TC 对任意有限铁磁图、任意 odd occurrence list 给三 current 正表示；耦合 Taylor 系数、parity projection 和 multiaffine 化推出全部高温 Bernstein corners 非负。Pendant cloning 处理重复 ports，零边、平行边等有明确范围。\(|P|=3\) 正是本 unit 原 S6.2，故超过六顶点/rank-four 的一般有限符号缺口已经由同行结果闭合。其一般物理 Harnack 本身还有更早本 unit 来源，不能把 TC 或本次 intake 当作首次证明。归一 collision transport 仍付 \(G_{xy}^2\)。[T1]

PT 把可控制的 first-current 集合从 odd native core 扩到该**单一 current 自己的完整 positive component**，有 prediction/collision 上界 \(2\delta_{wv}-\delta_{wv}^2\)，并给真正固定尺度临界和 summable-source passage。独立 vacuum 接上的额外部分仍不受该上界控制；含 vacuum 的大 component 下容量不能倒传给 single current。[T2]

RHC 把晚 query response height 的未抵消 inverse source partition 明确写出。实际固定耦合长 cycle 可以有良好初始高度与 component tail，却在合法 nonbridge query 上产生指数大的 response，阻止 blanket 高阶矩/UI。CIC 在原同 SQ 的四个分离 core boxes 中支付 source-pair 频率及初始高度，但需要的**晚查询有限高度质量**仍未得到。原格点 MMS 不能直接套到随机删边余图。[T3][T4]

SC/shared-source affinity 与 vacuum-domain switch 的新主稿在 native 审读中只有入口/陈述级信息；此处只登记方向，不作为已全文审过的新前提。

### 4.4 Defect：合法查询的局部正响应仍需要频率

这里的 allocation-plus-FK source-cluster law 与 NS 不同。合法历史先揭 allocation，再揭可用 plus bonds，保留原 association 给 \(\alpha_t,d_t\ge0\)，并有 source-cluster drift 的精确平均。全文核读的 legal-query-arm-response 在一个实际 unobserved isolated-minus pivot 和四个不同 connectors 的事件上给可支付的 child response；eligible plus-edge child density 的分母也保留。[D1][D2]

source-bias 上界消掉 no-alternate-plus-route 成本，导出 unchanged squared-bias source-query law \(\Pi\) 下

\[
\delta\ge\frac{J}{q_{34}}\min(a_\beta^6,c_\beta)E_\Pi Z.
\]

原分离 source 几何有 \(J\asymp\log R\)；缺的是大约 \(q_{34}/\log R\) 级的实际 arm 频率。没有把所有 pivot 无权相加，也没有 policy-uniform response 下界。较新双源 entropy 与 AS 比较在本次仅有状态信息；它们不自动支付 NS source ratio。

### 4.5 本 unit 批次 19：精确局部响应与无源压缩

远端批次 19 主稿的实质是：固定其余耦合，\(g=G_{xy}\)、\(D=Q(y,b,c,d)-gQ(x,b,c,d)\)，则 \(D/(1-g^2)\) 关于 \(g\) 精确仿射且斜率非负。三个非负源的 contraction 与固定实 Gaussian 尺度的实际 local tilt 均有效；原 \(D\) 本身不单调。[E1][E2]

无 source 的任意大 interior 经至多三个 terminals 与保留图相接时，可以精确积分成非负 pair interactions。对只能近似的 retained marginal，\(\Omega=\operatorname{osc}R\) 给 \(TV\le\tanh(\Omega/4)\) 和 source-Harnack 差的绝对误差 \(36\tanh(\Omega/4)\)。归一 current 比较还须除二点乘积。该误差不是免费的宏观相对误差。[E1]

批次 18/19 的有限 certificate 与计算在本次只据 ENTRY/batch19 说明其历史范围，未重跑旧 screen，也不把作者算法互验改记为非作者审稿。本次接续首先采用 TC，停止为一般有限 Harnack 再做更大 core 枚举；保留 ER 的精确响应与 source-free compression 作为不同的可用输入。较早 SR/NP/CGF 的完整主证没有因本次合并而获得新的整链审核。

## 5. 真实磁化、Lee–Yang 与 current coloring

### 5.1 Ising 3.3.9：保留原态的实磁场证书

对固定非零有限正源 \(M=\sum w\sigma\)，记 \(V=EM^2\)、\(D=3V^2-EM^4\)、\(K=D/V^2\)、\(W=\sum w\)。真实 tilt 为 \(e^{hM}\)。原无限自由态的响应上下界是

\[
\frac{Vh}{1+Dh^2/(6V)}\le m_w(h)\le Wb_R+hB_R(w).
\]

右侧保留 plus 比较盒的边界磁化 \(b_R\) 与 free-box 二点 slope \(B_R\)，不是把原态换成该 free box。\(B_R\le V/2\) 时得到 \(K\ge V/(8W^2b_R^2)\)。有限输入 \(v\le V\)、\(U(h)\) 还给

\[
K\ge\left[\frac6{hU(h)}-\frac6{vh^2}\right]_+.
\]

若 \(U(h)\le B+Ch\)、\(C\le v/2\)，取 \(h=3B/v\) 即得 \(K\ge2v/(15B^2)\)。关键仍是尺度一致幅度。[M1][M2]

对固定非零正 compact smooth profile \(w_N(x)=f(x/N)\)，每个 \(\eta<2/3\) 都有固定 \(\lambda\in(0,1)\) 与下对数密度至少 \(\eta\) 的**实数**好尺度集 \(E\)，使 slope 不超过 \(V_N/2\) 并有

\[
K_N\ge c_f\frac{\chi_N}{N^3b_{\lfloor\lambda N\rfloor}^2},\qquad N\in E.
\]

未证明的是 \(b_{\lfloor\lambda N\rfloor}^2\le A_*\chi_N/N^3\) 在其中无界子集上一致成立。定性 \(b_R\downarrow0\) 不够。不同稿的好尺度集不可自由交集；这里也没有 eventual all-scale 或 bounded-gap 结论。自适应半径 \(R\asymp\sqrt{\chi_N}\) 的较强所需输入已有明确损失，不应继续当作同尺度充分比较。[M3]

DLR/FKG 另给原态压力上界 \(\log Ee^{hS_B}\le|B|P(h)\)。若在固定归一磁场可证明 Gaussian pressure 有固定正损失，便得到正 \(K\)；相应压力幅度或 regular variation 前提仍未证。部分 Newman/Shlosman 原文的获取/审读不完整，未作为本次新增一级定理。[M4]

### 5.2 Ising 3.3.7：等价阈值与边界秩

对 variance-one symmetric Lee–Yang variable，\(D=3-EX^4\)，零谱给

\[
c_-D^{-1/4}\le Ee^{X^2/2}\le c_+D^{-1/4}.
\]

下界阶数归功旧 CJN，稿件新化上界及 crossover；upper extremizer 是更一般 Lee–Yang law，未声称为 finite Ising。故实际同源 \(Ee^{X_R^2/2}\) 的一致上界与正第四缺陷下界等价，但该上界本身没有得到。另加 rank-one Curie–Weiss interaction 产生的 law 不能替代原模型。[Z1]

实际半空间条件均值的二阶信息精确等于 \(G(2Re_1)\)，mutual information 的余量由趋零 plus-boundary magnetization 控制；没有新速率或固定幂。Riesz covariance 假设下的 plane prediction 计算说明 Gaussian boundary 需要无限 rank，但只能从试探 predictor 得到最优预测的下界、nonlinear remainder 的上界。还缺实际 lattice plane 信息到连续 channels 的 sufficiency 转移，不能倒用这个不等号证非 Gaussian。[Z2][Z3]

### 5.3 Ising 3.3.6：精确原律与必须保留的 even correction

两实际 replicas 的 \(P=(X+Y)/2\)、\(Q=(X-Y)/2\)，allocation \(q=\sigma\tau\) 的 law 为 \(\mu\)。令

\[
f=2E(P^2\mid q)/C,\quad g=2E(Q^2\mid q)/C,
\quad m=(f+g)/2,\quad d=(f-g)/2.
\]

原第四缺陷满足

\[
\delta=1-Efg=Ed^2-\operatorname{Var}(m).
\]

全 allocation 查询有精确非负 telescope；完整条件 factorization 的临界 passage 使用 actual colored-FK nonpercolation 和 full scan，不是形式交换无限条件独立。该式没有自动给同一查询的正乘积。[C1]

CC 按原 ordered marks \(w_xw_yG_{xy}/C\) 抽 sourced-plus-vacuum currents，对**全部 complete positive-support components** 公平染色，包括孤点和重复 marks。输出恰为 \(m\mu\)，marked sign 固定为正/负时输出为 \(f\mu,g\mu\)。全整数 multiplicity 与 partition factors 保留。\(Em^k\le k!\)，且

\[
\delta=E_\mu[m^2r(q)^2]-\operatorname{Var}_\mu m,
\quad r(q)=E(S\mid q).
\]

whole-union 的二点连接是

\[
\mathcal Q_w(u\leftrightarrow v)
=G_{uv}^2+\frac{G_{uv}}C\operatorname{Cov}(X^2,\sigma_u\sigma_v).
\]

第二项既不是 marked component occupation，也不是另一实验的 scalar augmentation correction。起点 CC23 只证明 fixed-source coloring output/固定点事件的极限识别，保留 actual infinite-component construction；**末节所列后到 F1–23 已补上这个接口**。本批 MR/MS 的较弱有限观测使用仍有效。[C2]

Endpoint 主证在原 source-excluding collar 和四个分离正 probe 下，把已有每边响应与真实 \(O(R^3)\) 边数结合，得 \(\sum_e\Lambda_{R,e}\ge cR^{-6}\)，更精确为 \(cR^4h_R^5\)，以及 \(R^{-23}\) 级**对数第四响应**。它不是 Binder \(\delta\) 的正下界。尺度依赖的整体幅度乘法不改变对数响应，故绝对四点幅度仍未支付。轴向 completely-monotone 反例也排除仅凭轴向 RP/包络推出 \((g_n-g_{n+1})\gtrsim g_n/n\)；完整空间反射结构仍可能提供不同输入。[C3]

## 6. 平面观测、实际应力与完整 Möbius

### 6.1 Ising 3.3.5 的 supported 目标和固定场刚性

PG 保留 MNP 自己的同一 SQ、原 bulk-source odd native core 和 plane rates，且被预测目标的每个非零系数都支撑在正 observation rate 上。有限组 signed probes 的 Lipschitz 函数有统一预算 \(\kappa\le K_\zeta\)，从而 large-time tail 为 \(O(1/T)\)，不需要小缺陷；再和同 SQ、\(\delta_R\to0\) 的 finite head 结合，先 \(R\) 后 \(T\)，得到全半轴 collapse。逆谱一阶矩还控制 moving zero atom。[F1]

这不覆盖 bulk/auxiliary target、完整后验 law 或原输出相对自身 matched Gaussian 的桥。NE 仅 §§2–6 新核，UP 仅报告核读；不同 SQ 未被默认视为可无损相交。[F4][F5][F6]

Lee–Yang 主稿在实际 Ising field limit 上把非 Gaussian 与某正 compact probe 的正第四缺陷、正确规范第一零点不逃无穷等价化，并给 Gaussian Wick 误差。scalar 版本更直接：若 variance-one source 的 \(\delta\to0\)，则其 mgf 满足 \(|M(z)-e^{z^2/2}|\le\delta|z|^4e^{|z|^2/2}/12\)，故趋 Gaussian。这是实际 Ising/Lee–Yang closure 的刚性，不能推广成任意场的“第四矩等于三即 Gaussian”。[F2]

### 6.2 旧绝对尾桥与它的保留义务

Ward 主稿证明原最近邻 bond stress 的固定幅度 smear 有接触级不紧性，除方差下界外还有 characteristic anti-concentration；这允许 contact-renormalized 插入或不同构造，未否定 spin-field 原题。DLR score 有精确 translation contacts，但不能逐配置写成所提 finite-range translation-covariant stress divergence。[F3]

其完整条件桥还要求同方案的 stress insertions、translation residual、trace/Weyl contacts 或严格 virial improvement、thermal/mixing 与特殊共形的无穷远控制。旧的充分条件包括

\[
R\int_{R<|z|<2R}|G_{ij;n}(z;\mathbf x)|\,d^3z\to0.
\]

在这些条件下才得到全部 conformal Killing Ward 和 admissible Möbius 域。plain clustering、constant anisotropy 或 contact variance 都不能直接付这条尾。**后到 3.3.10 batch01 报告把连续 Ward 前提下的剩余 SCT 条件缩小为有符号第一球谐电荷；该报告不是本次已全文复审的主证明，详见末节。**

### 6.3 Ising 3.3.10 在初始快照的准确地位

在 `af963…` 它只有 ENTRY 与 input 初始化，提供实际 lattice deformation、stress/Ward、virial 与特殊共形方向，没有新增 theorem 可采。这个历史判断仅限该快照。发布前新 batch01 已出现，不能在当前交接中继续说该 unit 没有研究成果。

## 7. 对 3.3.4 接续选路的约束

据以上已核证据，以下是可执行的研究判断，而非新的数学定理。

1. **停止重复一般有限 Harnack 枚举。** TC 已闭合符号和 universal corners；仍有价值的是 ER 的精确响应、带原 source 的条件系数、以及能补偿归一 \(G_{xy}^2\) 损失的实际几何估计。
2. **在实际律中给出绝对正量。** 原 NS 的首次分离、同一 source 的真实磁化、current coloring 的 marked-sign 推断是不同但可明确的接口。每条都保留自己的 normalizer、被隐藏的信息和 even correction。
3. **把增长、正幅度和全尺度区别开。** susceptibility 增益、local removal、finite-height 或 logarithmic response 都可能有用，但没有一个自动给固定纯幂或正 Binder liminf。即使先得到 selected-scale 非 Gaussian witness，完整 law/moment limit 仍须另证。
4. **把特殊共形接回原 lattice。** 后到应力偶极目标比旧绝对尾充分条件弱，但 canonical contacts、实际 stress/virial 匹配和原模型的有符号电荷消失仍未闭合。不能把辅助 Gibbs 几何校准的 \(TV=o(1)\) 当成 spin-source 重采样不变性。

本批新的 MR/MS/RL、source-ratio、magnetic/transport 等数学文件另存主稿和审稿。它们不倒灌为本次起点的远端既有成果。所有 unit 地位平等；一个新结论只有在其假设、证明、来源与本目标相容时才成为采用输入。

## 8. 初始固定来源与阅读账

下列入口表和主证表的 ref 统一为 `af963525edfaa99e6a50b92c84ebebe627a43117`。路径均相对 `TheorySwampland/ising-model`，链接固定到该 commit；Git blob 标记具体字节。表中列出的读取范围来自三份分工备忘及本次明确补读，不按“取回文件”推断“全文审证明”。

### 8.1 入口与题面身份

所有下列题面均由指定分工完整读。本 unit 三个输入由合并者完整补读。ENTRY 的全文/选段范围以 §2 为准。

| 目录（均位于 research/） | ENTRY.md：固定链接 / blob | input/problem.md：固定链接 / blob |
|---|---|---|
| critical-3d-ising-conformal-limit | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/ENTRY.md) · `930df29060f4650074d6f27b4e6dd4d45d2e23c4` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/input/problem.md) · `394eb642294ab182b7ed544644fef22d957211ee` |
| critical-3d-ising-conformal-limit-2 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/ENTRY.md) · `a1cbced8d807075742fc7687635cae64e345461c` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| critical-3d-ising-conformal-limit-defect | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-defect/ENTRY.md) · `2381502b31664e3daaa8b4863a1ce13f61bb7eb8` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-defect/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/ENTRY.md) · `875310badc345498ec752723fe42ea4451c51a30` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/problem.md) · `4a6a2f6738b61b798c5d465cd6825d38d4a90976` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/ENTRY.md) · `db71c17d9b88883d526bd76647c872c447b15618` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/problem.md) · `f6353098d2c237c8bab5945f08eb0496ab962083` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/ENTRY.md) · `706feab4f0c4128581586e27477fc268113f86d7` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/problem.md) · `56bf8b6e961c7421f5f71ea4d8a8c44d75250b81` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/ENTRY.md) · `1b4163e82bb6860ccc1bb7adf70a4e61d0a29262` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/problem.md) · `05f5558eacac9fbf8c89bb1f9a1a89151d61dd6c` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/ENTRY.md) · `d7bcac123b47e817c69def182f33dc059b869f98` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/problem.md) · `a7f72f81c2525372171d0ae3b6470d77a32bf8c6` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/ENTRY.md) · `65f2d2b305d4a224114d4f7c773b742b21bfe6e0` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/ENTRY.md) · `347462557b94dbc2fe74460f361b75fd25f2c179` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/ENTRY.md) · `c411bc3b5a7f939a50d693eaf7897f673f6dc794` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/ENTRY.md) · `8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10 | [ENTRY](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/ENTRY.md) · `7a8b7b249a7e897d84b64d965d703ac78646c30c` | [problem](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/input/problem.md) · `30a1064c0386821a8a3653fa52eb0e8791b92a76` |

各 input README 的全文读取按 §2 的明确分工保留；3.3.1/3.3.2/3.3.3 在该快照没有独立 `input/README.md`，不虚记其阅读。本 unit [input/README.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/README.md) 的 blob 是 `6ebecf4eb711c24bccfb3e41208bcb186ccf8925`，本次全文读其既有来源记录，未因此重开其中列出的全部历史来源。

### 8.2 实际主证、报告与选段来源

| ID | 固定路径 | Git blob | 实际读取范围 |
|---|---|---|---|
| P1 | [research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) | `4e52753101323f8d104c95965d2e9829aebdff97` | audit_scale：全文主证 |
| P2 | [research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | `291f4e8547cb2201c2b0be9a8de993ea032d4d8b` | audit_scale：全文主证 |
| P3 | [research/critical-3d-ising-conformal-limit/work/normalization-flow.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/normalization-flow.md) | `f67c441c9b0a2f28a74af4de1fc033bdf0d80a59` | audit_scale：全文；旧 tangent/radiality 等不整链新审 |
| P4 | [research/critical-3d-ising-conformal-limit/work/scale-drift.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/scale-drift.md) | `c941d30cb3f6ca78f80802a151e8628919466b88` | audit_scale：全文主证 |
| P5 | [research/critical-3d-ising-conformal-limit/work/current-hessian-bound.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/current-hessian-bound.md) | `1f532fed21c335683b4dd328e2196a79e020b79b` | audit_scale：全文主证 |
| PS | [research/critical-3d-ising-conformal-limit/output/status.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/output/status.md) | `47527ef89da61ebafb61ac5aa8d2ebc2e842a565` | audit_scale：初始状态、gate/source 更正、末段及 heading 搜索；非全文 |
| U2A | [research/critical-3d-ising-conformal-limit-2/msg/scale-conformal.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/msg/scale-conformal.md) | `7e046e6a8e8854b555cdbad012a044fcaa3a04ae` | audit_scale：全文；采用的旧 tangent-radiality 未完整重构 |
| U2B | [research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md) | `0a0d1e4c64b273769ea159a0fe6bb0673b133044` | audit_scale：全文主证 |
| U2C | [research/critical-3d-ising-conformal-limit-2/msg/endpoint-schur-corrector.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/msg/endpoint-schur-corrector.md) | `12f95767dd4b2a8f2e3b6719808085492b148764` | audit_scale：全文主证 |
| U2S | [research/critical-3d-ising-conformal-limit-2/output/status.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/output/status.md) | `e1b24161794976b857dc94eba9ab78d1aff7f92e` | audit_scale：开头、规范/gap、当前末段和定位搜索；非全文 |
| D1 | [research/critical-3d-ising-conformal-limit-defect/work/source-cluster-exploration-drift.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-defect/work/source-cluster-exploration-drift.md) | `7ac75b8d50756a03f73ec3972a1c5a08d038149f` | audit_native：实际定义与合法 source-cluster 查询律；未称全文 |
| D2 | [research/critical-3d-ising-conformal-limit-defect/work/legal-query-arm-response.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-defect/work/legal-query-arm-response.md) | `99dc1ef6ecf3ff8326bdd1104fee8ab569b2bb3c` | audit_native：全文主证 |
| N1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md) | `8f7e27a10a849f86b5114e1ab324b4561f67bd7d` | audit_native：全文 QH 主证 |
| N2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md) | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` | audit_native：全文主证；audit_response 在 SRB 审查中亦全文读 |
| N3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md) | `856a4607086825f041d1aa055ded9d78caf8a3f5` | audit_response：本批 SRB 审查中全文 SE1–25；不重审其所有祖先 |
| N4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md) | `4a6364627a0be2342d4c55373f211c8c0470926e` | audit_response：本批 SRB 审查中全文 KS1–11；未新审全部 ADS |
| N5 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md) | `53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5` | audit_response：本批 SRB 审查中全文 SP1–19；mixed-deletion 祖先按该文引用 |
| A1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/prediction-boundary-collective-loop-cost.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/prediction-boundary-collective-loop-cost.md) | `b3441f980238beaf1e1d6c2eb121acb93831e04e` | audit_native：完整证明主体；末尾历史/来源文字输出曾截断 |
| A2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-occupation-measures.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-occupation-measures.md) | `2b249ccc73fcafde0c29a4ff00b9e5a721e856c4` | audit_native：全文主证 |
| T1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/three-current-transport-and-universal-corners.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/three-current-transport-and-universal-corners.md) | `d28f46e81cadd418704b3916a46686a911a38602` | audit_native：全文；audit_scale 在独立 intake 中全文并重构 |
| T2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md) | `5586b35a10d8bdb0cb18f779bf27400ae2d91c76` | audit_native：全文主证 |
| T3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-response-height-and-cycle-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-response-height-and-cycle-obstruction.md) | `5ec7d83fb4d4006a296903558e04a773675be2ee` | audit_native：完整证明主体；末尾历史/来源文字输出曾截断 |
| T4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sq-core-calibration-of-the-extinction-clock.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sq-core-calibration-of-the-extinction-clock.md) | `c6ee9bc1eceb40dfe330f7fa7e90efeeac721cc9` | audit_native：全文主证 |
| E1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/terminal-response-batch19.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/terminal-response-batch19.md) | `a363480c6e6c62ad31aa9d6beea3bedc4d41527f` | audit_response：全文 ER1–15；本次未重跑 batch18/19 checker |
| E2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-19.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-19.md) | `b41022886c3bd73833b07f5de3c8ac02cac90f78` | audit_response：全文批次报告 |
| F1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-supported-native-globalization.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-supported-native-globalization.md) | `ed63acfbf22cf844a8c213cef2f83195f538f2c9` | audit_response：全文 PG1–15 与 fixed-R completion |
| F2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lee-yang-certificate.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lee-yang-certificate.md) | `49002fa8abde6ef58caf730b8a9673da1a57ae89` | audit_response：全文，包括 scalar Gaussian 刚性 |
| F3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md) | `012ba182ac3aca7fd27f89137657ab0c60225f9a` | audit_response：全文；外部文献祖先未整链重审 |
| F4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-late-entropy-source-separation.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-late-entropy-source-separation.md) | `abd0191be522147fce6f2a3a04bdc6153f17d2f0` | audit_response：仅 §§2–6；未把开头定义记为完整读取 |
| F5 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/open-estimates.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/open-estimates.md) | `971ff669c5ca6430419ebf5a2735046c31a14841` | audit_response：原题表、§§4.45–4.53 与展示的末段；非全文 |
| F6 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-20.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-20.md) | `262bd3b5de6ff7da0e0107664f83514b1f0a608a` | audit_response：全文报告；UP 主稿未新审 |
| C1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md) | `a80f73033dfcb39047a21e33364d5980e2d33ef0` | audit_response：全文主证 |
| C2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md) | `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8` | audit_response：全文 CC1–23；HJK 原论文未新全文审 |
| C3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/endpoint-bridge.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/endpoint-bridge.md) | `0a47f7ea4b7534683f74cdd52d0ea964d841a6a4` | audit_response：全文 E1–16 |
| C4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/status.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/status.md) | `18ca43ce4addaaefb3e59091d3c62b3892db949c` | audit_response：全文状态；不扩为未列主证全审 |
| C5 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/README.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/README.md) | `bffe66ae7491dc96055e3548e28f8feb60478b7e` | audit_response：全文导航 |
| C6 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/research-direction.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/research-direction.md) | `489460f6406b92fdfc47aa640b989e3ce9851b37` | audit_response：全文方向记录 |
| Z1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md) | `ecd02474ac8f227c4202eaf30dd589d060e99367` | audit_scale：全文主证；CJN 下界来源归功保留 |
| Z2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md) | `aa38b75deb4bfb22ef40f08631ab311bac009acb` | audit_scale：全文主证 |
| Z3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/plane-rank.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/plane-rank.md) | `4d54bc88620c9ebbe0c6eba40e25a2620169cbd4` | audit_scale：全文，包括文内证明与 Riesz 假设 |
| R1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md) | `0641ddbb052f865b888ba03927bf1573dc36a0a0` | audit_scale：全文主证 |
| R2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md) | `3eeeb80cd3f9976475420511e74f457bc04d7798` | audit_scale：全文主证 |
| R3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniqueness-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniqueness-mechanism.md) | `973a988c798eb9390104755457d54eef96bdff42` | audit_scale：全文主证 |
| R4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-scale-curvature.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-scale-curvature.md) | `bab269c5f52f72b9d95ba7b04d0d0f6a11fff5bd` | audit_scale：全文主证 |
| M1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md) | `11da5317724ca6acf22f66e39651bbfabae14733` | audit_response：全文主证 |
| M2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/finite-response-certificate.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/finite-response-certificate.md) | `25df66318b1d17c7136b63f7eabeb71d50bece4a` | audit_response：全文主证；checker 未复跑 |
| M3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-scale.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-scale.md) | `2840ecb199fa9f0b4e8c5d84b4e55bf4c5f85095` | audit_response：全文主证 |
| M4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/source-audit.md](https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/source-audit.md) | `a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3` | audit_response：全文；未自行新采用未读的 Newman/Shlosman 原文 |

## 9. 发布前限定补充：78f6b73 的 current/FK 与第一批应力成果

后到快照是 `78f6b73a64659dce9db4ea8d816ecd09305727e4`（该 commit 记录时间为 2026-10-08 20:21:56 UTC，并非本轮执行刷新的精确时刻）。本节由 `audit_response` 定向读取，不代表重新审读此时所有 13 个 unit。原始 `af963…` 来源副本未改，后到原文另存临时 `peer-late/78f6b73a64659dce9db4ea8d816ecd09305727e4/` 并复算 Git blob。下表既记录报告，也记录实际打开的主稿和 review。

| ID | 后到固定路径 | Git blob | 实际读取范围 |
|---|---|---|---|
| L1 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md) | `bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a` | audit_response：全文 F1–23、限序和来源；独立重构关键 tail；root 后亦全文读 |
| L2 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md) | `07bd84d90ebf07038b6f313ba83ec99fc6174f55` | audit_response：全文独立 review；Defect 原稿未在此新全文审 |
| L3 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md) | `2aacf2854237eb8ffd88b0677d99776a76f84f69` | audit_response：结果、§§1–6、§8/审查状态；§7 证书及独立 review 未新读 |
| L4 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-05.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-05.md) | `0a148437b9d7b3f9aaf23a806ce34a30d87fb086` | audit_response：全文报告 |
| L5 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-01.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-01.md) | `43090be8241860c5e27f3715061fa559489a719d` | audit_response：全文报告；全部 underlying 主稿/review/checker 未新审 |
| L6 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md) | `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8` | audit_response：latest 身份核对，与初始 C2 完全同 blob；未另计一次全文 |
| L7 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md) | `d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a` | audit_scale：全文 374 行 NKO1–27；旧 SQ/NPM 祖先与独立 review 未新整审；合并者读 addendum |
| L8 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-002.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-002.md) | `e1b9c265a876e38ca6fd2d09e1cd0208dd300d92` | audit_scale：全文 282 行报告；四篇主稿/review/checker 未新读；合并者读 addendum |
| L9 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-source-localization-continuation-2026-10-08.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-source-localization-continuation-2026-10-08.md) | `78feb647b98ac3450005eb8892d69c60aab074ea` | audit_native：全文输出摘要；主证未 fresh 审；合并者据该有范围报告 |
| L10 | [research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-cp-2026-10-08.md](https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-cp-2026-10-08.md) | `57938bf7513db6d52775d9ef283e1e575dde531c` | audit_native：全文输出摘要；主证未 fresh 审；合并者据该有范围报告 |

### 9.1 Ising 3.3.6：实际无限 component coloring 已补上

F1–23 主稿与对应完整非参与 review 均全文读；合并者另重构了关键 tail 与 complete-record passage。其有限 law 仍是原 ordered same-source pair、一个 sourced current 与一个独立 vacuum current。对原 complete components 公平染色后，总整数 current 在 agreement graph 上条件为 \(2J\) 的单 current；再加独立 Bernoulli edges，参数为 \(1-e^{-2J_e}\)，得到 base colored-FK 参数 \(1-e^{-4J_e}\)。这一步没有加第三个整数 vacuum current。[L1][L2][L4]

原 pair、color 和 FK 三个相关因子精确抵消，hidden-mark FK output 对 base \(\mathcal B\) 的密度是

\[
\rho=\frac1C\sum_{D\in\mathcal C(\Omega)}\Bigl(\sum_{x\in D}w_x\Bigr)^2
=E\left(X^2/C\mid q,\Omega\right).
\]

故 \(E\rho^2\le3-2\delta\)，fixed-sign 密度二阶矩至多 \(3-\delta\)，并有相应 entropy/高阶矩上界。这里是完整 allocation-FK output 的自己的界；不能仅凭投影把较小的 \(Em^2\le2-\delta\) 常数转移给它。

对固定有限 roots \(T\)，current component 由耦合 FK component 包含，因此

\[
\mathcal Q_w(C_T(N)\not\subset B_L)
\le\sqrt{3-2\delta}\,\mathcal B(E_{T,L})^{1/2}.
\]

关键顺序是先用有限边 generating functions 确定原无限 integer current law，再在固定 \(L\) 传递**局部 first-exit event**，然后用准确匹配的 colored-FK nonpercolation 令 \(L\to\infty\)。完整有限 current components、全部内部整数与闭合边界是可数 local atoms；极限质量和为一给 fixed-root complete-record TV。实际无限 current 的公平染色于是合法且等于 CC23 的 \(m,f,g\) 输出。这确实补上旧 CC23 主稿保留的 component-level 接口。[L1][L2]

固定 summable source 再由原 mark law 的精确截断

\[
\|\mathcal Q_w-\mathcal Q_{w\mathbf1_A}\|_{TV}=1-C_A/C
\]

恢复，不把无限 support 当成固定 finite root set。先外盒、再去 source cutoff、最后才改变物理 source scale。未给 growing-scale cluster-tail 速率或正宏观 response。

F 的 critical 输入是其精确绑定并已另审的 Defect colored-FK nonpercolation；本节读了 F 主稿和独立 review 对该输入的模型/证明核对，**没有重新阅读全文审 Defect 原稿或 ADTW/HJK 一级论文**。F 也明确归功 3.3.3 FE/ID 更早、更广的 qualitative current-record/summable-mixture 完成，不主张首次证明。

### 9.2 共同 even variance 与 augmentation correction 不能互换

NC 比较稿的结果、§§1–6 及 §8/审查状态直接读取；§7 三点有限证书只读 batch05 的数值报告，未运行其程序，也未读独立 NC review。主稿保留所有 forced-color likelihood 的诱导图 partition factors，并给 opposite-color overlap 为 disjoint partition ratio，same-color overlap 另有不可删去的权。

在固定耦合、只给两端 source weight 的真实 free path 上，\(t=\tanh J\)、\(T=t^L\)、\(p=(1+t^2)/2\)、\(v=t^2/p\)，有

\[
\delta=\frac{1+3T}{2(1+T)},\quad
\mathcal C=A-\delta=\frac{L(1-t^2)T^2}{2(1+T)^2},\quad
\operatorname{Var}(m)=\frac{v^L-T^2}{(1+T)^2}.
\]

所以 \(\operatorname{Var}(m)/\mathcal C\to\infty\)。这是原 same-source mixture、包括 repeated marks 的精确区别；它排除所有 finite universal constant 的 \(\operatorname{Var}(m)\le K(A-\delta)\) blanket 比较。它没有排除 \(\operatorname{Var}(m)\le K\delta\) 或 \(K A\)，更不是完整 critical cubic/smooth bulk source 的反例。[L3][L4]

### 9.3 对本批 MR/MS/RL 的影响

latest `current-color-source.md` 的 blob 仍是起点 `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8`，本节通过 connector 重新核对了身份。MR/MS/RL 的有限观测与真实 replica 推论继续使用同一未改输入，不要求更改其已冻结数学结论；MR 的纯排版修订另有原字节归档与独立比对。F 提供更强的实际无限 component 实现，故本批集成与以后工作**不得继续把该实现本身列为全局 open gate**。仍未支付的是 macroscopic marked-sign/response 的定量条件与共同 even fluctuation，而不是 fixed-source 完整记录存在性。

### 9.4 Ising 3.3.10：后到 batch01 已有三条明确结果

这里只全文读 [batch01 报告][L5]，没有全文审其所链接的主稿、独立 review 或 checker，所以下列为带准确前提的报告级输入。

报告给七点星全部六族 even polar-vector 函数的完整有限分类，并经实际单点 DLR 分成两个双自旋平移差和四个接触残量。接触核是线性空间，不是对任意局部乘法封闭的理想。维数二 smear 的混合插入消失可由一个正 bump 的归一二阶界和窗口 \(a^{5/2}\ll|b_a|\ll a^2\) 推出；报告没有证明题面纯幂下该二阶界，也没有证明实际 virial 余项具有七点支持和一致有界系数。维数四 Ward score 不能套用维数二的消失。[L5]

有限无极点 Möbius 的弦长恢复与两步局部尺度校准把每条辅助耦合误差降为 \(O(a^4)\)，固定宏观区域的整个 Gibbs law 的 TV 误差为 \(O(a)\)。这控制的是几何采样/辅助 thermal 误差；原 spin source 的 \(\Phi_a(U_gf)\) 与 \(\Phi_a(f)\) 比较仍未证明。[L5]

在已经构造对称 stress 并满足准确 divergence/trace contacts 的条件下，SCT 剩余电荷只读

\[
r^4\int_{S^2}n\,G_{nn}(rn;X)\,d\Omega
\]

的三个有符号分量。报告以 shell 平均处理分布 stress，并给守恒、无迹、相似群零电荷而 SCT 电荷非零的 \(r^{-4}\) tensor 及 cutoff 障碍。这把旧的全部绝对尾充分目标缩小为有符号第一球谐目标，但没有在原 Ising 模型证明它消失，也没有构造所需实际应力。[L5]

### 9.5 Ising 3.3.2 与 3.3.7：保留算子和真正动力学 response

以下合并 `audit_scale` 的 publication-time addendum。合并者全文读该 addendum；它不等于合并者另读了所有同行主稿。[L7][L8]

3.3.2 的 NKO1–27 主稿由 `audit_scale` 全文读。它在**已有 SQ radii 的进一步子列**上，用 additive coordinate-gradient estimate、近对角 Schur 小量和 Gaussian tail 控制，得到共同 \(L^2(\mathbb R^2)\) 上实际正平面算子的 operator-norm 收敛，以及原完整 Gaussian source 向量的强收敛。未把奇异 kernel 当成 Hilbert–Schmidt，也未从弱算子收敛直接推出逆或范数收敛。只有再加同一子列 \(\delta_R\to0\)，才通过既有 NPM 得到由 limiting kernel 决定的 occupation Laplace functional。这个 measure-law 唯一性是**给定该 kernel**的条件性唯一性；kernel、本体 spin field、所有 SQ 或全实尺度均未因此唯一。零 measure atom 与非 Markov/local 的 inverse-form 边界保留。[L7]

3.3.7 的 batch002 由 `audit_scale` 全文读报告，四篇新主稿、reviews、checker 未新读。报告给实际 spin/mark/site/time 的正律与

\[
3-EY_f^4=-3\operatorname{Cov}(T_f,Y_f^2)+2B_f,
\quad ET_f=1,
\quad B_f\le\|a\|_\infty^2.
\]

在 growing Gaussian source 上 \(B_f\to0\)，但需要的原态负 covariance 幅度未估计。\(\mathcal Q_f(T\le t)\le t\sum a_i^2\) 意味着 \(t=o(\chi_N)\) 的时间 cutoff 留下的质量消失；此时间不是 Euclidean OS 时间。报告还保留 killed-walk、polynomial 与 dual-gauge 三条转移失败的范围，不能凭相同 endpoint marginal 就把动力学隐藏历史与 current history 耦合。[L8]

### 9.6 Ising 3.3.1 与 3.3.3：来源高度和共同记录的后到范围

以下由 `audit_native` 在同一 `78f6…` 下全文读取两份**输出摘要**后报告；合并者没有新读其所链接主证。它们不作为本批已冻结 SRB 等结论的新前提。[L9][L10]

3.3.1 P25 摘要报告 full-source 初始 \(p\)-矩在其 H/SQ envelope 下受控；finite terminal components 的原 \(\rho\)-质量有全实尺度 \(C\min(1,\sqrt{\Theta_L}/L)\) 上界。要使该项消失仍需 \(\Theta_L/L^2\to0\)。终端信息的 path 校准与 actual critical 六-query 非 containment 说明仅靠终端记录不替代晚 source-height 控制。[L9]

3.3.3 后到 CP 摘要报告 SC/VS 在实际 critical 固定 \(R\) 的共同记录 passage，并有

\[
\delta\le\overline b_C\le A=\delta+2\varepsilon-D,
\qquad D\ge\varepsilon^2/(1-\delta)
\]

在原文分母允许的范围内；边界退化按原文处理，本次不自行延伸。仍需实际成本 \(O(\delta)\) 或正 capture。这些摘要级进展既没有取消一般 late-height 障碍，也没有证明一个宏观正第四幅度。[L10]

此次列明的后到 unit 都有应计入的进展。完整 non-Gaussian conformal-limit 联合命题在这些后到报告和已读 F/NC 中仍明确开放；本文件不因吸收后到接口而跳过固定幅度、完整 law/moment、实际 stress 和 Möbius 义务。

[P1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md
[P2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md
[P3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/normalization-flow.md
[P4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/scale-drift.md
[P5]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/work/current-hessian-bound.md
[PS]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit/output/status.md
[U2A]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/msg/scale-conformal.md
[U2B]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md
[U2C]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/msg/endpoint-schur-corrector.md
[U2S]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-2/output/status.md
[D1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-defect/work/source-cluster-exploration-drift.md
[D2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-defect/work/legal-query-arm-response.md
[N1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-extinction-query-horizon.md
[N2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-fragment-budget.md
[N3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md
[N4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md
[N5]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/single-stop-prediction-budget.md
[A1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/prediction-boundary-collective-loop-cost.md
[A2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-occupation-measures.md
[T1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/three-current-transport-and-universal-corners.md
[T2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md
[T3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-response-height-and-cycle-obstruction.md
[T4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/sq-core-calibration-of-the-extinction-clock.md
[E1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/terminal-response-batch19.md
[E2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-19.md
[F1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-supported-native-globalization.md
[F2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lee-yang-certificate.md
[F3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md
[F4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-late-entropy-source-separation.md
[F5]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/open-estimates.md
[F6]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-20.md
[C1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md
[C2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md
[C3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/endpoint-bridge.md
[C4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/status.md
[C5]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/README.md
[C6]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/research-direction.md
[Z1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md
[Z2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md
[Z3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/plane-rank.md
[R1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md
[R2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md
[R3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniqueness-mechanism.md
[R4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/retained-scale-curvature.md
[M1]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/real-response.md
[M2]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/finite-response-certificate.md
[M3]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-scale.md
[M4]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/source-audit.md
[L1]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md
[L2]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md
[L3]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md
[L4]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-05.md
[L5]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-01.md
[L6]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md
[L7]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md
[L8]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-002.md
[L9]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-source-localization-continuation-2026-10-08.md
[L10]: https://github.com/TheorySwampland/ising-model/blob/78f6b73a64659dce9db4ea8d816ecd09305727e4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-cp-2026-10-08.md
[OWN-PROBLEM]: https://github.com/TheorySwampland/ising-model/blob/af963525edfaa99e6a50b92c84ebebe627a43117/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/problem.md
