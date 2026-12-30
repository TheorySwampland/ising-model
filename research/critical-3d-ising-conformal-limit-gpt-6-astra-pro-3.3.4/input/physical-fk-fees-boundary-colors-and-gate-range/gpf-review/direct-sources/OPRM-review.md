# OPRM-v1：原 P 双源 Gaussian 根质量矩的完整非作者审查

Unit：Ising 3.3.4。审查者：/root/frontier_review。候选共同作者：当前 /root 与 /root/explore_occupation。作者冻结时钟为 2026-10-12 05:56:05 UTC；本线程真实首次读取时钟为 2026-10-12 05:58:45 UTC。

**结论：PASS，严格限于冻结稿实际陈述的范围。mandatory 0，optional 0，blockers 0，作者修订 0。** 此为本候选一条新的完整非作者审查，新增祖先票为零。旧 ICT 审查票没有移用于 OPRM；作者自读、来源摄取及接收本审稿均不另添票。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

本审查覆盖全部 OPRM1–32、全部未编号推导、序言、十个正文节、来源/归属/执行声明，以及完整作者来源账和冻结回执。分析完成于真实时钟 2026-10-12 06:03:35 UTC；最终交付物的全文自读、五项身份及最终冻结时钟由同目录 freeze.json 记录，不在本正文预填未来接收或出版状态。

## 1. 精确主体、身份与独立性

三件作者原件的共同目录为 /workspace/scratch/8e5a123ef71e/resumption-20261012/occupation/original-p-root-moment-exploration/。本线程将其逐字节复制到自己的 candidate-v1/，原件未作任何改动。

| 对象 | Bytes / LF / CR | Git blob SHA1 | SHA256 |
|---|---:|---|---|
| original-p-two-source-gaussian-root-moments.md | 26121 / 372 / 0 | 41e5d8f7738f737a0c23a4773cadcfdc95efb780 | 73dc4f884b1cf06153e8256afe636d809001f9d59a512c8f947e72deb2f27734 |
| original-p-two-source-gaussian-root-moments-source-ledger.json | 36005 / 595 / 0 | 3fb58f1c01e78e9be6d86e32e8eab48ce8dbf60d | 79171a679291a2930741c6c3ff56940f2fd8b906a587335cfb5a46b5b6e8ba86 |
| 作者 freeze.json | 8060 / 201 / 0 | efdf5a3ffd75b9adbcee0766cdb0de01e169774c | 4990528e54e15c3cc5d5166eea1c385f1b01967a50e3c19bfc5e9d529e39cb6c |

在作者冻结之前，本线程只收到保持非作者、等待正式冻结的行政消息，没有收到 OPRM 新公式、提纲、证明或修复请求，也没有参与形成。当前两位作者的贡献史已完整读取：root 的路线、一条开放路径归一化、双根平方常数及极限次序贡献，与 occupation 的来源核读、完整推导和联合矩写作，均是作者行为。旧源中历史演员名为 root 并不等于本次当前 root；来源原有作者与审稿者也没有变成本次票的共同审查者。

实际候选阅读范围为主文 LF1–140、141–280、281–372；作者来源账 LF1–200、201–400、401–595；作者 freeze LF1–201。三件均为完整语义阅读。初始三件五项身份全部匹配；复制或哈希操作没有被计作语义阅读。

## 2. 六个直接来源的实际完整阅读与 raw 绑定

本次固定来源提交为 76ceb465a295f60f4cd03e9441ae3df6f8499cb2。对六条精确路径分别作只读 GitHub connector 查询，返回各完整 canonical blob SHA；本地来源五项身份与作者账、connector SHA 均吻合。没有把它表述为新的当前 main 全树审查。来源共同前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/。

| 直接来源 | 完整 LF | 本次实际使用的范围 |
|---|---:|---|
| [CET main][CET] | 377 | 一般 \(\gamma\) 包络、有限无除法 switching、普通配对与偶环、临界固定源构造；其高矩本身仍属 Q |
| [CET 完整 review][CETR] | 115 | 完整核读其源律、正式位置、掩码谱界、路径收缩与极限说明；没有取得新的 CET 票 |
| [GM main][GM] | 201 | 采用 GM5 的齐次行界及 GM6 的固定物理源二次命中上界；后续 IIC 结论只读以限定范围 |
| [GM 完整 review][GMR] | 114 | 完整核读，特别是 GM6 的有限多项式极化、重合源和 observer 对角处理 |
| [GRC main][GRC] | 369 | 原严格记录族、上下对数密度、含零位移的完整包络及原标记律似然矩 |
| [GRC 完整 review][GRCR] | 137 | 完整核读原概率、记录参数、on-site 支付和严格端点；Q 根矩与 completed-error 结论未换成 P 根矩 |

六件合计 1313 LF、136253 bytes，均在本轮亲自全文读取，完成于真实时钟 06:01:00 UTC 前。GRC 两件此前已有本线程个人完整阅读；本次又完整重读，既不继承作者读域，也不重复制造祖先票。精确逐段读域、每件五项身份、旧个人阅读和本次新增阅读的关系在完整 source-ledger.json 中逐项列明。

CET canonical 为 26381 B / 377 LF，其首两 LF 是 321 B 的出版前缀；余下原稿为 26060 B / 375 LF，blob fef9943d2f828fe6548cfde64ea40a41921308d0，SHA256 a2e1ccf24c95fcfcac5e2ef0cb581a8b515418841c93d9187212dd111d7111db，与 CET review 的实际主体完全一致。GRC canonical 为 28323 B / 369 LF，首两 LF 前缀为 335 B；余下 27988 B / 367 LF，blob 8446450998210312479edbe531ea356ed31ba6d4，SHA256 280422f2b177321c2ea9b682a6224660576ed0c87d5b8af46ea4ab160dd9110e，与 GRC review 主体一致。GM canonical 与其 review 指认的 15140 B / 201 LF 原稿逐字相同，没有出版前缀。三项均实际重算并检验 prefix + raw = canonical；raw 尾段没有另算一件数学全文阅读。

既有 review 提到的各自作者 metadata、source packet 和更深 primary 原文，没有因此成为本次的新完整阅读。所需的固定源局部构造、有限二命中及记录/似然定理通过上述完整直接主文和完整 review 采用；其 FE/CQT、CT/RP/ADC、QOM/CMT、SG/SD/SUI/DCP 祖先契约和归属保留，不声称新审了那些完整祖先或外部整篇论文。

## 3. 全部编号式的逐项审查索引

下表是完整审查覆盖索引；后续各节给出实际推导核查，不以编号清单代替数学分析。

| 式 | 判断及核查要点 |
|---|---|
| OPRM1 | PASS：同一齐次临界自由态，完整 Gaussian、原 \(\lambda\) 与 \(V\)，各非负和在固定 R 有限 |
| OPRM2 | PASS：采用齐次行界与 Gaussian 比较，\(G_{aa}=1\) 支付 \(\lambda\ge1\)，不用于随机洞 |
| OPRM3 | PASS：有序 \(\pi_R\) 质量恰为一，重合端点保留，\(V>0\) |
| OPRM4 | PASS：第二 pair 独立取标记；条件 currents 始终是 \((a\triangle b,\varnothing)\)，非 Q |
| OPRM5 | PASS：完整正计数支撑、singleton、重叠的两种计数方式及 \(Z_K\le Z_w\) 均明确 |
| OPRM6 | PASS：A 与 \(\gamma\) 固定、所有位移和外尾保留，允许尺度族为空 |
| OPRM7 | PASS：\(h,\beta>0\)，奇数 n 的 \(m_n,\alpha_n,p_*\) 代数正确，严格避开 \(\gamma=3/2\) |
| OPRM8 | PASS：原 P 一命中及 GM 二命中积分支付 \(1,2,2,8\) 四常数 |
| OPRM9 | PASS：近点、分离 n 点及对角吸收得到真实二阶尾；双根不要求相连 |
| OPRM10 | PASS：一固定奇阶支付一固定 p，严格 \(p<p_*\)，低阶由二阶矩支付 |
| OPRM11 | PASS：有限无除法 switching 正确，空源、重合和不可行扇区合法；临界只取所需上界 |
| OPRM12 | PASS：GM6 固定物理源二命中上界，重合范围完整，无 IIC 换律 |
| OPRM13 | PASS：原 \(\pi_R\) 恰抵消一次 \(G_{ab}\)，得到绝对位置 observer 的 \(F_u^2/V\) 和 \(2F_uF_vG_{uv}/V\) |
| OPRM14 | PASS：\(\sum wF=V\) 和 \(F\le\lambda\) 支付一、二阶；交换 a,b 合法 |
| OPRM15 | PASS：distinct-near 与 exact diagonal 分离，\(D_a\le M_a\) 为逐样本事实 |
| OPRM16 | PASS：Gaussian overlap 与壳和抵消 \(R^3\lambda\)，\(\epsilon R<1\) 时近点和严格为空 |
| OPRM17 | PASS：内壳、亚格距和完整外 Gaussian 尾均支付 \(\lambda^2\epsilon^{-\beta}\) |
| OPRM18 | PASS：observer 真正在实际根分量，源重合许可，完整分离事件定义正确 |
| OPRM19 | PASS：两个 \(n+1\) 槽偶自旋因子，只有原 V；目标 pair 仅对此不依赖它的 observable 积掉 |
| OPRM20 | PASS：有限齐次协方差掩码矩阵，对称且逐项非负，不预设半正定 |
| OPRM21 | PASS：加权行界给全部实特征值绝对值界，只取偶次 trace，单调放大有限 observer 集 |
| OPRM22 | PASS：一条开放路径给 \(V\lambda^\ell\)，j 个偶环给余下因子，正式槽权重没有合并 |
| OPRM23 | PASS：有限 \((n!!)^2\) 配对和、\(j\le(n-1)/2\) 及一次 V 抵消得到原 P 分离矩 |
| OPRM24 | PASS：坏 pair 联合上界逐样本成立，不因子化随机分量 |
| OPRM25 | PASS：只在正大质量事件上先吸收、再除幂、后取期望，无未知高矩的循环使用 |
| OPRM26 | PASS：确定 \(\epsilon(L)\) 使两项等幂，已覆盖所有 \(\epsilon R<1\) 情形 |
| OPRM27 | PASS：非负 Tonelli 的精确积分恒等式，低阈值与高阈值分别支付且端点严格 |
| OPRM28 | PASS：精确 GRC j≥1 严格记录及半开区间，参考索引从零开始 |
| OPRM29 | PASS：GRC 的正上对数密度和同一族完整包络，无另选交集 |
| OPRM30 | PASS：下对数密度只在 \(\eta<4/3\)，没有与上密度交换 |
| OPRM31 | PASS：本稿新 P 定理应用到 GRC 包络；任一固定有限阶与 \(p<10\) 的两类密度量词正确 |
| OPRM32 | PASS：同一原 P 下的普通广义 Hölder，原标记边缘律未变，零指数与 slack 合法，无独立性或条件历史结论 |

## 4. 真正的原 P 律、完整根分量和低阶矩

固定 R 时 \(0<w_z\le1\)、\(W_R<\infty\)、\(0<G_{ab}\le1\) 且 \(G_{aa}=1\)。因此 \(V\ge\sum_a w_a^2>0\)，原 \(\pi_R(a,b)=w_aw_bG_{ab}/V\) 是概率。完整 P 同时保留 \((a,b,x,y)\)，给定四个标记后的两条 currents 的源只有 \((a\triangle b,\varnothing)\)。M 的定义只使用 a,b 和这两条 currents，因此此 observable 可先对 \(\pi_R(x,y)\) 求和得到一。此消去没有对一般依赖目标标记的 score 作独立性宣称；OPRM32 又保留了完整四标记律。[CET, §6；GRC, §6]

根分量由完整 \(n_1+n_2\) 的正计数支撑定义。即使某边为正偶数，仍在支撑中；孤立根也给非空 singleton。任一根质量 \(M_z\le W_R\)，不要求无权分量有限。\(M_a+M_b\) 对共用分量计两次，根并集质量只计一次，给出 \(Z_K\le Z_w\)。交换 a,b 保持原有序先验及条件源集合不变，故两根边缘质量同律；这没有假设其分量独立、互异或在极限中必相连。

有限 switching 对 \(B=a\triangle u\) 给一命中上界；GM6 去掉非负补图协方差平方给二命中上界。这些均先固定全部物理标签，再取无限临界上界，包含 \(a=b\)、\(u=v\) 和 observer 与任意源重合。乘上实际先验之后，一次且仅一次 \(G_{ab}\) 抵消，分别得到
\[
 P_R(u\in K_a)\le\frac{F_u^2}{V},\qquad
 P_R(u,v\in K_a)\le\frac{2F_uF_vG_{uv}}{V}.
\]
这里 u,v 是绝对格点 observer，不是 GM 后续将根平移到零的 IIC observer。GM review 中的有限二次多项式极化对非重合 a,b 提取 uv 系数，对 \(a=b\) 直接取单点源；其对角平方恰也是命中指示，解释了二命中公式的重合常数。原稿准确采用其上界，没有采用无限补图平方恒等式或 IIC 二阶质量结论。[GM, GM5–6；GMR, §§2–3]

非负求和及 \(\sum_u w_uF_u=V\) 于是给出
\[
 E_PM_a\le V^{-1}\sum_u w_uF_u^2\le\lambda,\qquad
 E_PM_a^2\le\frac2V\sum_{u,v}w_uw_vF_uF_vG_{uv}\le2\lambda^2.
\]
交换两根后用 \((M_a+M_b)^2\le2M_a^2+2M_b^2\)，得到 \(E_PZ_w^2\le8\)；一阶为二。四个常数在所有实 R≥1 成立，并不需要包络族。作者明确把这些列为旧固定源机制的原先验直接推论，归属合适。

## 5. 有限 switching 与一侧临界极限

在有限自由图中，若 \(F_B\) 表示每个完整总计数分量含偶数个 B 源，则原无除法身份是
\[
 g(A)P^{A,\varnothing}(F_B)=g(B)g(A\triangle B).
\]
右侧没有额外 \(g(\varnothing)\) 分母，因为当前 g 已除以零源 partition。对固定总整数 current 作颜色 switching，B 能成为第一色边界的充要条件恰是每个总支撑分量 B-even；在允许的颜色切换间 factorial 权重求和保持。空源恒等式和有限不可行扇区均在无除法形式中有意义。[CET, CET13；CETR, §4]

奇数 n 时，令 \(A=a\triangle b\)、\(B=a\triangle u_1\triangle\cdots\triangle u_n\)。全部 observers 与 a 连通时，B 的 \(n+1\) 个正式发生次数处于该根分量，故为偶数。物理重合只作模二抵消，不破坏该充分条件。此论证所需的是根事件包含于 \(F_B\)，并不把两事件等同。

原稿的无限体积步骤比直接传递完整分量弱，且足够：先固定各源与各 observer，固定容纳它们的有限边集合 C，用“所有 observer 经 C 内有限路径连到 a”的局部事件。在每个更大自由外箱中，它包含于完整根事件，故有限上界成立。先使外箱增大，采用已发表固定源局部整数计数 total variation 及固定自旋相关收敛；再令 C 增大。任何有限组全局连接都有有限的共同见证路径，所以这些局部连接事件单调增加到实际完整根事件。只需非负单调极限，无须全分量 total variation、分量有限性或颜色 kernel 极限。[CET, §9；CETR, §10；GM, §§2、6]

OPRM12 的有限图上界可作同一单侧极限，因此没有依赖 GM 后续 IIC 或无限随机补图的连续性。随后先取有限非负源/observer 和，再在固定 R 恢复所有 Gaussian 尾。OPRM19 的无除法总和被 \(W_R^{n+2}\) 支配；除以固定正 V 合法。R 的变化始终在这些步骤之后，不平均依赖移动源的路径常数。后面的矩阵是已经构造出的齐次临界 G 的有限子矩阵，并非有限构造外箱或自适应洞的协方差。

## 6. distinct-near、完整 Gaussian 尾和掩码泡图

对角 \(D_a=\sum_{K_a}w_u^2\le M_a\) 是逐样本的真实格点事实。distinct-near 和只计 \(0<|u-v|_\infty\le\epsilon R\)，故当 \(\epsilon R<1\) 时严格为零。将对角保留给后面的吸收步骤，避免出现尚未支付的尺度余项。

Gaussian 平方配方给
\[
 S_R(d)=e^{-|d|_2^2/(4R^2)}
 \sum_u e^{-|u-d/2|_2^2/R^2}\asymp R^3e^{-|d|_2^2/(4R^2)}.
\]
移位中心的格点 Gaussian 和在所有实 R≥1 上有统一上下界。[CET, CET9；CETR, §3] 在 \(\epsilon R\ge1\) 时，包络和三维壳数给近位移和至多 \(C\lambda\epsilon^{3-\gamma}\)。原 P 二命中上界只有 \(2F_uF_vG_{uv}/V\)；以 \(F\le\lambda\)、\(V\ge cR^3\lambda\) 积分，\(R^3\) overlap 与壳和额外的 \(\lambda\) 恰被 V 抵消，得到 \(E_PP_\epsilon^\circ\le C\lambda^2\epsilon^h\)。CET 的 Q 二命中中另一个项没有被误搬入或用于 P。

平方核的 inside-R 和为
\[
 C\lambda^2 R^{2\gamma-3}
 \sum_{\epsilon R<\rho\le R}\rho^{2-2\gamma}.
\]
\(\gamma>3/2\) 使它在 \(\epsilon R\ge1\) 时至多 \(C\lambda^2\epsilon^{-(2\gamma-3)}\)。当 \(\epsilon R<1\)，对角仍被排除，和从 \(\rho=1\) 开始且有界；\(R^\beta\le\epsilon^{-\beta}\) 支付剩余因子。外部用包络第二分支 \(G\le A_0\lambda R^{-3}\) 及完整 Gaussian 位移和，得 \(C\lambda^2\)。这验证了全部 \(\epsilon\in(0,1]\) 的 OPRM17，却没有给未经截断泡图一个 R 无关界。

## 7. 两个偶自旋因子、一条开放路径和精确 V

把 §5 固定源不等式乘原 \(\pi_R(a,b)\) 后，原先验中的 \(G_{ab}\) 抵消，右侧正好有 \(g(b\triangle u_1\triangle\cdots\triangle u_n)\) 和 \(g(a\triangle u_1\triangle\cdots\triangle u_n)\) 两个 \(n+1\) 槽因子，所有 a,b 的 Gaussian 权重保留。这独立核合 OPRM19 的 V 正规化，没有从 proper Q 的 \(cV^2\) 借一个矩或后续概率。

普通重复标签 Wick 支配合法：若两个正式槽物理位置相同，将这两个自旋消去，且完整配对和含把它们直接配在一起的项，权重 \(G_{zz}=1\)。其余非负配对项只增大上界，迭代到普通偶数不同物理标签的配对界即可。因此每个因子有 n!! 个正式配对，不丢失碰撞源的 Gaussian 系数。[CET, §3；CETR, §4]

一对配对的并图在正式位置上有且仅有两个度一顶点 a,b；每个 observer 度二且各有两种颜色各一条边。有限图的两个度一端点必须位于同一个开放路径上；其余分量都是交替偶环。路径两端即使物理值相同，也仍是两个正式槽，不能合并成一个重新计数的环。每个环至少用两个 observers，n 为奇数使路径使用奇数个 observers，至少一个。因此 \(j\le(n-1)/2\)。平行匹配边是长度二的合法偶环。

有限掩码矩阵 T 对称逐项非负。令 \(v_u=\sqrt{w_u}>0\)，则 \(Tv\le\lambda v\)。逐项求和原稿的二项不等式得到
\[
 |z^TTz|\le\sum_{u,v}T_{uv}|z_u||z_v|
 \le\sum_u z_u^2\,v_u^{-1}(Tv)_u\le\lambda\sum_u z_u^2.
\]
于是每个实特征值绝对值不超过 \(\lambda\)，偶次 trace 至多 \(\lambda^{2k-2}\operatorname{Tr}T^2\)。\(\operatorname{Tr}T^2\le B_R^{>\epsilon R}\) 保留全部 \(w_uw_v\) 权重。这里不要求 T 半正定，也不采用奇次 trace 界。增加有限 observer 集的极限是非负闭合步行和的单调极限。[CET, CET14–15；CETR, §4]

去掉开放路径及各分量之间的分离限制、仅保留每个环上相邻分离，会增加非负和。含 \(\ell\) 个内部 observers 的路径依次求端点和，每次用 \(F\le\lambda\)，最后一条边留下恰好 V，故至多 \(V\lambda^\ell\)。零内部 observer 的边和也是 V，虽然这里实际路径至少含一 observer。j 个偶环总共含 \(n-\ell\) 个 observer，给 \(\lambda^{n-\ell-2j}B^j\)，因此总量是
\[
 V\lambda^{n-2j}B^j
 =V\lambda^n(B/\lambda^2)^j.
\]
这是 OPRM22 所需的一条路径因子；每个正式位置仍有一个 Gaussian 权重，物理碰撞不使该乘积失效。将有限 \((n!!)^2\) 项求和、用截断泡图、\(\epsilon\le1\) 和 \(j\le m_n\)，再除以 OPRM19 的同一个 V，得到 OPRM23 的原 P 分离矩。此为候选新增律专属论证的关键闭合处。

## 8. 对角先吸收、二阶尾和严格高矩

每个有序 n-tuple 若不分离，至少含一对相等或 distinct-near 的 observer。对 \(\binom n2\) 对作联合上界，其余 n−2 个槽仍在同一实际根分量中求和，恰给 OPRM24。这里没有将随机事件或质量因子拆成独立期望。

只在 \(M_a>L\lambda\)、\(L\ge2N_n\) 上操作。由 \(\lambda\ge1\)，\(N_nM_a^{n-1}\le M_a^n/2\)。先吸收到左侧，再在这个正质量事件上除以 \(M_a^{n-2}\)，得到
\[
 M_a^2\le2S_\epsilon^{(n)}/(L\lambda)^{n-2}
       +2N_nP_\epsilon^\circ .
\]
除以 \(\lambda^2\) 后才取期望，分别用已支付的分离 n 点和近点一阶和，得到 OPRM25。未使用待证 \(E M_a^n\) 来支付自身。低 L 的有界区间由全实二阶矩单独支付。

确定 \(\epsilon=L^{-(n-2)/(\beta m_n+h)}\) 使两项都成为 \(L^{-\alpha_n}\)。此选择不对 R 作额外限制，亚格距情形已经处理。双根的逐样本平方尾不等式来自 \(s+t\le2\max(s,t)\) 及 \(\max(s,t)>L/2\)，交换根后的单根尾足够；\(1\le L<2\) 仍由 OPRM8 支付。由此得到 OPRM9 的两个尾之和。

写 \(t=n-2\)，\(\alpha_n=th/(\beta t/2+3/2)\)，因 \(h,\beta>0\) 随奇数 n 严格增加到 \(2h/\beta\)。对任意固定 \(2<p<2+2h/\beta\)，选一固定奇数 n 使 \(\alpha_n>p-2\)。Tonelli 将 \(Z^2(p-2)\int_0^Zt^{p-3}dt\) 积分，精确给 OPRM27。小 t 区间有二阶矩；大 t 区间指数为 \(p-3-\alpha_n<-1\)，故积分收敛。所有选择在 R 变化前固定，不声称 p 的端点、n 一致常数或 \(\gamma=3/2\) 的极限。\(Z_K\le Z_w\) 使并集版本直接成立。

## 9. 原记录族、密度量词和同 P 联合矩

OPRM28 与 GRC3 逐字保留同一规则：j≥1，和所有较早 i=0,…,j−1 比较严格记录，取 \([2^j,2^{j+1})\)。GRC 给上密度 \((3/2-\eta)/(3-\eta)\) 对一切固定 \(0<\eta<3/2\)，并只在 \(\eta<4/3\) 给下密度 \((4/3-\eta)/(3-\eta)\)。它给同一个确定族每个实尺度的完整两分支包络，含零位移。半径一的记录比较支付 on-site，不能用旧 \(\eta<1\) 版本无说明外推。[GRC, GRC3–9、§3；GRCR, §§2–4]

以 \(\gamma=3-\eta\) 代入本稿刚证明的 P 定理，得到 \(p<2+2\eta/(3-2\eta)\)。这里采用的是 GRC 的包络，绝非将 GRC11 的 Q 高矩更名成 P 高矩。任意一固定有限 p 可选择某个固定 \(\eta<3/2\) 达到正上密度；任意一固定 p<10 可选择 \(\eta<4/3\) 达到正下密度。族依赖 p 是允许并已明示的，不能推出一族同时承载所有趋近端点的选择，也不能推出与指定 deficit-collapse 族相交。

例子无需程序：\(\eta=5/4\) 给 \(h=5/4,\beta=1/2,p_*=7\)；下密度为 \((1/12)/(7/4)=1/21\)。n=27 给 \(m_n=13\)，
\[
 \alpha_{27}=\frac{25(5/4)}{13/2+5/4}=\frac{125}{31}>4,
\]
故以一个固定有限奇阶支付原 P 的六阶根矩。这是严格内部阶，不是第七阶端点或随 R 增长的 n。

联合式的 \(\xi_R=g(abxy)/(G_{ab}G_{xy})\) 只依赖四个原标记，其 P 边缘仍是 \(\pi_R\otimes\pi_R=p_R\)。GRC 的原标记高矩供给 \(1<p_0<3/(3-\eta)\)；OPRM 的根矩供给固定 \(1\le p_1<p_*(\eta)\)。对 \(q/p_0+r/p_1\le1\)，在这同一个概率 P 中作广义 Hölder，余下指数用常数一，得到
\[
 E_P[\xi_R^q Z_K^r]
 \le (E_P\xi_R^{p_0})^{q/p_0}
      (E_PZ_K^{p_1})^{r/p_1}.
\]
为零的指数直接省略对应因子；实际 \(\xi\ge1\) 且根并集含正 Gaussian 权重，亦无未定义的零幂。等号边界 \(q/p_0+r/p_1=1\) 合法；高矩输入的端点仍严格。此推导不需要独立性，不导出固定源条件矩或稀有历史条件矩，也未把 \(E_p\xi\le3\) 冒充一致可积性。[GRC, GRC10–11、§5；GRCR, §5]

## 10. 未支付输入、归属、来源故障及最终判断

结果控制的是 \(W_K/\lambda_R\) 的原先验平均矩。它不控制未归一化 \(W_K\) 的增长常数，不自动使 \(\lambda_R\) 乘命中概率趋零，也没有给出物理 attachment/excess fee 所需的 source、hit posterior、剩余分母和联合成本。任意 exploration 的原 queried origins、允许的 \(k<\nu\)、原 proper stop 仍需保留；稿件没有据此改停时或转移后续 P law。

主文 §10、序言及完整来源账对这些边界一致：没有新的 common-loss closure、native physical response、Binder floor、all-real 纯幂归一化、唯一非高斯场或共形/OS 极限。GM 的 IIC 根矩与独立双 IIC overlap diagram、CET/GRC 的 proper-Q 或 completed approximation 结论都没有被搬作这些未支付量的证明。原题仍开放不是本稿内部证明缺口的掩饰，而是其范围明确限于新增的原 P 归一化根矩定理及联合矩接口。

归属按实际使用保留：GM6 及 CT/RP/ADC 祖先支付固定源二命中；CET 保留一般 \(\gamma\) 截断成本及 QOM/CMT 配对、偶环、重复 observer 吸收框架；GRC 及 SG/SD/SUI/DCP 祖先支付精确记录族和原似然矩。OPRM 的新增是完整原 P 两源归一化和一条路径的证明及其 P 后果；没有声称发明 switching、Hölder、记录计数或全面文献优先权。各 unit 的名字、地位、旧票数没有用于替代假设核查。

本次来源显示有两项可复现的显示缺口：CET-review 首次 LF56–115 聚合显示中段裁切，已重新完整读 LF56–80、81–100、101–115；GRC-review 首次 LF91–137 聚合显示中段裁切，已重新完整读 LF91–105、106–120、121–137。没有将被裁切输出计为完整阅读；恢复后六件直接数学正文/复核全部无缺口。候选三件读取无裁切。没有未解决身份、正文访问或 raw 主体绑定故障。

作者账列明的 13 件旧冻结对象和 2 件导航 metadata 另作了字节身份检查，全部匹配；没有将其全文数学算入本次读域。作者自身以前的动作、失败、修正及自读时钟是其已披露历史，本线程没有倒填为亲历。最终回执将再次守卫作者三件、六件来源与本线程副本；审查不修改任何这些对象。

全部数学核查为书面分析。实际工具操作仅为只读 connector、实际时钟、sed/rg 文本显示以及本线程自写 uv Python 的文本、JSON、复制和字节哈希管理。未运行数学程序、模拟、枚举、CAS、形式检查器，未执行/import 收到的 helper，未用 Git CLI、未读 AGENTS2，未作远端/ref/peer 写入。新文件仅在本线程 review-oprm/。

**最终分析判断：OPRM-v1 的全部 32 编号式与未编号论证在其精确源契约下通过。mandatory 0；optional 0；blockers 0；修稿 0；新增 OPRM 完整非作者票 1；新增祖先票 0。** 作者或主线程仍须亲自全文接收实际冻结三件；本审稿不预记该未来行为，也不使阅读本审稿的人自动继承我的直接来源阅读。

[CET]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/separated-cycle-moments-and-completed-clock-transfer.md
[CETR]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-separated-cycle-moments-and-completed-clock-transfer.md
[GM]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md
[GMR]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-root-mass-in-the-original-current-iic.md
[GRC]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-growth-and-completed-clock-powers.md
[GRCR]: https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-susceptibility-growth-and-completed-clock-powers.md
