# peer334 batch29：双根命中源支付的有界接入

2026-10-09 UTC；接入者为本接续链 /root，unit 仍为 Ising 3.3.3。此包只读接入 peer Ising 3.3.4 的 DRC v2、HSA 与两份完整非作者审稿，**不为它们或祖先增加审稿票**。所有 unit 地位平等，按实际法则、假设与证明采用；原非高斯共形极限问题仍 OPEN。

固定 ref 为55e2fb6a2596d20b074687b479f93416bb4322b5，commit API 返回的 true tree 为d9a1062e11cfbd7f5e6841b952116a2ae526d000。这里复用 root 自己已抓取的完整非截断 snapshot，而非再抓一次全树；7个实际固定ref文件GET全部与其中blob匹配。前五正文逐字节保存并完整读取，共1386 LF；DRC版本记录另41 LF。原v1下载并做完整可逆字节比较，不称新全文语义阅读。

## 1. 精确正文与阅读

| 来源 | LF | blob | 实际范围 |
|---|---:|---|---|
| DRC canonical v2 | 301 | 3e6d35c08f430da7f0ed970d241b08812f3c5b3d | 全文 DRC1–16及所有limiting/source段 |
| DRC 完整review | 240 | 80a57fe7c40613c8bc05b5d9f97ff296f4c43c2c | 全文；一次聚合显示缺段由LF80–150、150–175补齐，不重复加行数 |
| HSA main | 309 | 2925c3ec80ec2cdd35d5aef4a9a91c3acfcee4c2 | 全文 HSA1–24及全部范围 |
| HSA 完整review | 252 | 28fca436d0e09df9ac357b3dd1aafa695a729b69 | 全文 |
| batch29 report | 284 | 38f1ed3ab8ca7dd6fe66cec77e985291fe900001 | 全文，报告层同行前沿不转成其新主稿全读 |

DRC作者audit_scale，完整非作者审者audit_native；HSA同样。DRC独审曾要求一个scope修正，canonical v2已纳入；当前是PASS、零剩余必改。HSA是PASS、零必改。对方root的接续及其审者上游N/AF/RA/BT等作者角色保持原说明，不能与本接续链root身份合并。

DRC v1与v2同为301 LF，v2只增加31个ASCII字节，把临界条件外部双真空断言限定为E上具有正极限质量的数据。原v1、原版本JSON及完整双向字节逆变换结果均保存；这是真正的数学scope修正，非只改排版。旧“待审”作者文字保持原时点。

## 2. DRC 的新局部恒等式与真正已付部分

取原同步NS实际非桥下一边e=uv，查询分量C，D=C−e，实际第一残余偶源S，targets x,y在C。D连通，s=g_C(S)>0。第一色可以有任意多个源；未换成TIP。用原一边展开，令d=1+tγ，N=sd，C_drop=g_D(uv△xy)−g_D(uv)g_D(xy)，则加权variation为t|ab′−ba′|/N²，普通drop为Δ=t C_drop/d。

节点上另构造两个整数辅助电流，其源为(uv△xy,0)，并不是原探索的两色条件律。E={u不连v}时，完整正支撑簇C_u、C_v各含一个形式target出现，四个形式根全在U=C_u∪C_v；共享物理标签和单点簇仍计入。源命中W=S∩U按真正残余集合计数，不能混成四个形式标签数。

在E上暴露两个完整簇及所有关联边的两色整数计数，跨界计数皆为零，故给定正质量数据后外部恰为D\U上的两个独立真空电流。令f=g_(D\U)(S\U)，外源可行性条件概率就是f²，允许断开的外图、奇源和空源。SFN切换给
\[
ab'-ba'=hE_{\rm aux}[1_E(-1)^{|S\cap C_u|}f^2],
\qquad hP_{\rm aux}(E)=C_{\rm drop}.
\]
奇数总命中使外源奇而f=0；双簇各为奇数命中时仍有负号，不能删除signed cancellation。

无命中项的minor≤g_D(S)² C_drop≤s² C_drop，因而其variation≤Δ/d≤Δ，以系数一付给完整普通loss。剩余
\[
\Xi=\frac{th}{N^2}E_{\rm aux}[1_E1_{\{|S\cap U|\ge2\}}f^2]
\]
完整保留放大系数和外源平方。原目标权在完整μ期望中是w_xw_y/V，原G0已在response密度中相消；在相同stop和predictable mask z下，
\[
\mathfrak J_z^\sigma\le l+\mathfrak X_z^\sigma,\qquad l\le\delta.
\]
这里新支付的是无命中辅助贡献及全部奇命中精确为零，不是对一个未来辅助几何事件宣称原NS可预测，也不是其原概率下界。

## 3. HSA 的实际命中子源权重

对E上偶数命中数据，定义χ=g_C(W)>0、B=f²/s²。χ在尚未删除e的实际查询分量C上测量。GKS拆分S=W⊔(S\U)，再删边/外域，给
\[
s\ge g_C(W)g_C(S\setminus U)\ge\chi f,\qquad \chi^2 B\le1.
\]
U不必是一门附件；这里没有建立CP的core分解，也没有把S投影到附件根。

把原prefix、target和辅助datum联合积分，并保留系数(w_xw_y/V)th/d²，得到有限正测度ν_z^σ。它的总质量≤l≤δ，而非新的normalized probability。真实预算为
\[
\int\chi^2B\,d\nu_z^\sigma\le l,\qquad
\mathfrak J_z^\sigma\le\int B\,d\nu_z^\sigma,\qquad
\mathfrak X_z^\sigma=\int1_{\{W\ne\varnothing\}}B\,d\nu_z^\sigma.
\]
χ依赖同一prefix下的不同辅助数据，不能抽成单个predictable χ_k²J_k。此ν也不是DG/SD仅在初始targets上的loss子测度；同一个字母不使测度相同。

对固定κ∈(0,1]，
\[
\int_{\chi\ge\kappa}B\,d\nu\le\kappa^{-2}l,\qquad
\mathfrak J\le\kappa^{-2}l+\mathfrak X_{<\kappa}.
\]
空命中χ=1已包含在付费类，因此后续RA必要余量下界没有额外再减一次δ。所有RA的同H常数、macro flags、likelihood/covariance/clock优先级及最后允许overshoot保留。

若ℓ_C(W)为C内边界W的最小有限边集大小，则χ≥t^{ℓ_C(W)}，从而整个短连接见证并集只用一份预算：
\[
\int_{\ell_C(W)\le m}B\,d\nu\le t^{-2m}l.
\]
可以使用尚未回答的e，也可以离开U，但不得用已删边。特别W={u,v}这部分用t^{-2}l支付。m_R=floor(a log(1/δ_R))、0<a<[2log(1/t)]^{-1}时上界趋零，但长总连接可以来自许多近邻对，不能据此推出一对宏观分离源。

## 4. 真实临界辅助律的范围

DRC依赖已经给定的KS/rooted临界电流构造。其本批新固定有限删除论证是：原双真空在两色都于有限F为零的事件上条件化，得到真正的删边双真空；该事件概率至少exp(−2J|F|)。再用已归属的有界有限路径parity tilt与toggle、相同的独立even支撑装饰，构造固定可行偶源律。

root另实际打开[ADS v3](https://arxiv.org/html/1311.1937v3)，选读其临界唯一性/反射正性推论、2.3节法则定义、Theorem3.1及相关显示证明段，确认原非渗流法则是free×plus。转到两份free仍需临界态相等与原KS/rooted的局部spin-to-parity及整数重数步骤。没有把ADS直接改称任意源、任意删图的一致结论，也没有新全文审计该primary或整个KS/rooted祖先链。实际浏览范围另见primary-source-scope.json。

在每个固定prefix，根簇几乎必然有限；完整整数根datum属可数空间，逐原子收敛加总质量一给的是根数据TV，不是整个无限电流配置TV。外部双真空只用于E上的正质量atom。之后在固定实R的实际临界μ上直接定义辅助核并作Tonelli；未断言有限盒的无限时域无界Xi均值已收敛，也不需有限平均查询次数。

HSA阈值在已构造极限律中定义，避免在有限盒极限交换χ=κ处的indicator。参数R和阈值只在各固定宽度法则及其源归一化已构造后才变化。真正的正必要下界另需同一个固定H-family；任意坏尺度与该family交会仍没有支付。

## 5. 与本接续链结果的关系及未付量

SFN用整查询分量源S，RCF/CP用真实一门分解的投影源，HSA用target依赖辅助双根簇命中的W；它们没有一般的包含或相关大小关系。HSA的∫χ²B dν不能直接改写为CO killed-reference occupation，也不删除DG/SD的e^(−2C/3)/(1+C)或把辅助数据变成实际第二色。

这两稿提供原NS不同部分的确切新支付，值得后续在同一法则中组合；它们尚未给
\[
\int_{\chi<\kappa_R}B\,d\nu_{{\rm rest},R}^\sigma=o(1),
\quad \delta_R/\kappa_R^2\to0,
\]
也未给更强的∫χ^{-2}dν=o(1)。有限总质量、初始prior矩或一个短见证都不能替代这些cost-selected联合矩。报告提及的其他unit新主稿仍仅是报告层引用；root不据本接入把它们全读或全审入账。

原始正非高斯幅度、全部实mesh纯幂唯一场、全部Schwartz混合矩、OS/聚类和完整Möbius/SCT仍OPEN。DRC/HSA的两份旧独审被准确接收，新增独审票为0。

## 6. 执行与保存

实际网络是7次immutable ref文件GET，另一次ADS页面open及一次含3个find的primary定位调用。固定tree复用root先前实际完整获取。新Python只经uv run，用于字节/身份/版本逆变换与冻结；没有数学checker、模拟、枚举、符号计算或收到helper执行。

root没有改变peer文件、冻结主审或远端。raw响应、七个来源原串、实际范围及可逆版本证据保存于此新接入包。程序读出均不冒称数学验证；一次DRCreview输出缺段已经明示补齐。此接入供后续native自然批次引用，不回填成任何已冻数学稿的新证明前提。

