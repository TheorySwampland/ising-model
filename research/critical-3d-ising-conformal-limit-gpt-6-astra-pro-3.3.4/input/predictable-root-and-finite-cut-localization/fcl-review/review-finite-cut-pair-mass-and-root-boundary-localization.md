# FCL-v1 完整非作者独立审查

审查人：/root/explore_occupation。唯一候选作者：/root/frontier_review。Unit：Ising 3.3.4。日期：2026-10-12 UTC。所审为正式交付、冻结后才首次接触的 FCL-v1；作者的旧草稿仅作真实形成历史接收。

## 1. 结论与精确范围

**结论：PASS within the exact stated scope。必改 0；可选修订 0；阻塞 0；作者修补 0。** 本报告完整覆盖 FCL1–16、所有未编号证明、支持与退化情形、原法与积分顺序、全实尺度量词，以及作者 freeze 的全部九项请求。它构成一份新的 FCL 完整非共同形成审查；新增祖先票为 0。本文不预记 root 接收、作者接收或远端发表。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

精确主稿为 [finite-cut-pair-mass-and-root-boundary-localization.md](received/finite-cut-pair-mass-and-root-boundary-localization.md)，17546 B / 278 LF / CR 0，Git blob `1d299994d8053360d9b82b65d9fb3834127435eb`，SHA256 `58dd886dd5c98fb70bd2327d745304f64dc5fa42425c579c78dab898c334f4a8`。其 [完整作者来源账](received/finite-cut-pair-mass-and-root-boundary-localization-source-ledger.json) 为 28194 B / 562 LF / CR 0，blob `953f4781ed01fa879a8d837b63b36e1d688bac79`，SHA256 `c605eb970133254bf0c0c00a9bb8ce258891182f61256736454b0320fc8064d7`；[作者 freeze](received/freeze.json) 为 14155 B / 321 LF / CR 0，blob `ae674a2d86d891d7685edcb78eda97f19f35ec34`，SHA256 `04fc8b9b87e5d34b319fcc9ad1b155273dcc4db1d4255be9c18253ea27872b95`。三件均以 final LF 结束，作者冻结时间为 13:18:04.774511 UTC。

所通过的新结论是同一个 BCO12 原加权量的几何定位：
\[
0\le\mathcal U_{R,\le M}^{\Lambda}(t)
\le\frac{2c_pB315^{1/8}}{p_1\sqrt{V_R}}
\left(\frac{M(1+t)}6\right)^{3/2}.
\]
固定有限 \(t\)、固定 \(B\) 时，\(M_R=o(V_R^{1/3})\) 使这个解析部分消失。被保留的大根边界积分没有获得小尾界或正下界。小的下界证书部分不成为实际 pool 响应、最优预测或 selected \(E_NU^2\) 的上界。[FCL4–5、13、15–16、§7]

## 2. 真实角色、首次接触与完整来源

我的 PRA-v1 已在本审查开始前完成形成、冻结、自读和交付，其最后 41 路径守卫时间为 13:26:07.179441 UTC。FCL 首次实际正文访问是 **13:28:02.716781 UTC**。此前只收到 FCL 将在 PRA 交付后送审的行政消息，未见候选正文、公式或新证明，也未向作者提出推导或修补。当前没有把 PRA 的任何数学结果用作 FCL 前提。

本人以前完整读取过 BCR 来源，并是 BCO 的完整非作者审者；这些既往角色如实保留，但不构成 FCL 共同形成，也不新增 BCR/BCO 票。本人对 AFN、IFM、RADM、其他 attachment 工作的作者角色及 QSR 等审查属于各自对象。主题和旧来源已知，因此不称主题盲审。Root 在 FCL 作者冻结前收到过初始和强化后的结论，并提出域与外箱边界核查要求；作者完整形成账保留这些非盲接触，未把 root 记作独审者。[作者账 formation_history、nonblind_contact；作者 history]

三件作者核心共 **1161 LF** 均已亲自全文读完。最初合并返回中，作者账中段被裁剪且 freeze 文本被省略；随后完整恢复作者账 LF170–295 及 freeze LF1–321，于 13:28:26.497992 UTC 前完成全部核心阅读，未把第一次裁剪显示当作全读。最终主稿 278 LF 无裁剪。

四件直接来源也在本轮分别全文重读，共 **1017 LF**；没有继承 FCL 作者或其他审者的阅读：

| 直接源 | 本轮完整范围 | 五身份中的 Git blob | 直接用途 |
|---|---:|---|---|
| [BCR main](sources/BCR-main.md) | 1–365 | `0e24bf5a671649e37ac7e7d18f29f3251c197035` | 原 law、指定 selector、完整根字段、真 exterior、\(T_h\) 与原矩 |
| [BCR full review](sources/BCR-review.md) | 1–161 | `e516379876b2a71d5358a9f16118a023600bf822` | 完整匹配主稿、原矩和 fixed-hole／完整源合同的审查范围 |
| [BCO main](sources/BCO-main.md) | 1–328 | `eb69bd48d821d8b898b9794ecf67932244188051` | 有限 component-union cut、可测实现者、同一 \(\mathcal U\) 与限序 |
| [BCO full review](sources/BCO-review.md) | 1–163 | `d580cd4e9d07aab704d4fe8893d07441b47f60d1` | 原条件颜色／joint、无限条件化、原选择权重和证书非结论 |

BCR 两份正文与本人的旧精确副本、原住留副本、既有 `e2b23524f92a8807ac1993f75d6ca8f174e81fa8` connector 回执重新逐字节绑定；本轮自行解码全部 base64 body，检查 repository、ref、canonical path、URL、blob 与完整正文。BCO 两份正文另由本轮 **两次完整 GitHub connector GET** 在固定 `2938750acc8837ad139cbce76a253fb0838974cd` 重新绑定；新完整回执存入本审查目录。它们与作者／审者旧冻结正文完全一致。没有把任一旧 cut 称作当前 main，也没有把 remote body 的字节比较另算成一轮语义全读。

CFK、RPF、PPD 等更深输入只按这四件完整正文中明示、相互匹配的 operating contracts 采用。本轮没有新增其深层正文阅读或独审票；我以前读过它们的事实不被扩张成现在的再次全读。WB 两件只纳入作者 freeze 的字节守卫，未语义读取，不是本证明前提。作者 opening 16 LF、强化历史 39 LF、旧稿 259 LF 和 source-copy metadata 65 LF 另共 **379 LF** 全文读完，范围与数学直接源分开。

## 3. 原法、指定权重和完整根字段

FCL1 的 \(\lambda_R\) 是 \(\lambda_{B,R}=(G*w_R)(0)\)，\(V_R=\mu(M_{w_R}^2)\) 是原 homogeneous critical free state 的方差。它不是 \(V_R/W_R\)，也不是其他 attachment／FK 质量归一化。原 \(P\) 先取生成 ordered pair，第一 current 源为 \(a\triangle b\)、第二 current 为 vacuum；另取独立原目标 ordered pair。重复物理 marks、对角源与零 prior 分支均保留。[BCR1、15、§9；BCO1、11]

\(K\) 是完整 raw positive-union 根，包含生成 marks；其有限性与完整记录是已构造源合同，不从无限体积局部奇偶性凭空推出。\(\mathscr K\) 保留全部有限根顶点、内部两份整数、双零边界和四 marks。原 \(j\)、\(E\)、\(Z_\Lambda\) 的重建用这个完整字段：内部查询读保存 integers，跨根边查询读保存双零。这里不需要、也不声称 \(E\subseteq K\)。原 pool 的外部查询端点仍按 BCR 记录重建。[BCR2–5；BCO2]

FCL2–4 只采用 BCR3 指定的 whole-\(\chi\)/minimum-hit selectors 及其已准许 restrictions、固定 \(0\le j\le B\) 与原 deterministic pool gate。完整根信息可测的 \(1_{\{d(K)\le M\}}\) 只作非负积分的解析分割；该项没有被交给观察者，也没有取得新的 parity-padding 合同。故不需将该 indicator 误称为一个已获 padding 权利的新 selector，更不能把我另一个 actual attachment density 自动放入这里。[FCL2–4；BCR3–5；BCO2、15]

在 supported 完整根 atom 上，源都在 K 内，双零边界才使实际外部变成独立双 vacuum。后接的是原核的限制，所得 \(\mathcal B_{H_K}\) 保留完整 \((q,\Omega)\) joint。这个完成后的条件化不替换 live prefix 的残余 source，也不把原第二 current 在所有历史上置空。[BCR5、§9；BCO3、§5]

## 4. 无限格点的有限等周步骤

FCL6 没有偷偷引用另一等周常数。对有限 S，三个坐标投影指标 \(f(x,y),g(x,z),h(y,z)\) 在 S 上的乘积为一。先在 \((x,y)\) 上使用 Cauchy，再对每个 \((x,y)\) 的 z 和使用 Cauchy：
\[
\left[\sum_z g(x,z)h(y,z)\right]^2
\le\left[\sum_zg(x,z)^2\right]\left[\sum_zh(y,z)^2\right].
\]
将右端对 x、y 分开求和，得到 \(|S|\le\sqrt{P_1P_2P_3}\)。全部和有限；没有交换未经控制的无限求和。

沿一个坐标方向，每条非空有限纤维至少有一条从最小点往外的边和一条从最大点往外的边。不同纤维、不同方向分别计数，故全物理边界至少 \(2(P_1+P_2+P_3)\)。AM–GM 和投影界给
\[
|\partial_{\mathbb Z^3}S|\ge6(P_1P_2P_3)^{1/3}\ge6|S|^{2/3}.
\]
这核实 FCL7 的常数 6，包括不连通 S 和空 S；所数为全格点最近邻物理边，不是 \(\Omega\) 的开边。

对实际有限 \(K\) 与有限 \(S\subset\mathbb Z^3\setminus K\)，每条从 S 出发的全格点边，其另一端或者仍在 \(H_K\)，或者在 K，二者互斥。因此
\[
\partial_{\mathbb Z^3}S=\partial_{H_K}S\,\dot\cup\,E(S,K),
\qquad |E(S,K)|\le d(K).
\]
这就是 FCL8。它不要求 S 连通，也不要求 S 只含触边分量。若先在任意有限外箱中删根，尚有出外箱的物理边；主稿明确没有删除这项、没有宣称同常数的任意有限盒定理。其实际用法直接发生在已构造无限律上，因而此处没有有限盒遗漏边界的缺口。[FCL §3、§7]

## 5. 共同有限 cut 覆盖的独立核查

首先 \(n=|\mathcal D_\partial|\le d(K)\)：为每个触边分量取一条根跨边，不同分量不可能取到同一条边，因为其外端点属于唯一完整分量。这只是有限批完整分量的计数，未按全部 exterior 分量个数收费。

BCO8 的 separator 是完整 \(\Omega\)-分量组成的**有限顶点集**，恰包含指定 pair 中的一个端点分量。两分量有限、图局部有限，取其中一个即保证候选非空且 cut 有限；整数最小值存在，固定可数次序给仅图可测的实现者。这与 FCL 所需的真实域吻合。[BCO8；BCO review §5]

我用已选 cuts 的 membership signatures 重建 FCL §4 的细分：两分量同组，当且仅当对每个已选 \(S_i\) 的内／外标签完全相同。如果仍有合法 pair 同组，取其 BCO8 separator 加一列标签。该 pair 的标签不同，故至少一个非空组被真分开；旧标签不变，组不会合并。起始有 n 个标签对象、至多 n 个非空组，故最多 \((n-1)_+\) 步。\(n\le1\) 或无合法 pair 时直接取空 cut 族，符合正文的端点约定。

结束时，每个合法 pair 至少在一列标签上不同。那一列对应的 \(S_i\) 包含该 pair 的一个**完整分量**，所以并集 \(S_*\) 至少覆盖该端点分量。不是从代表点包含关系推出完整分量包含；关键是每个 separator 原本就是完整分量并集。无需 cuts 两两不交、无需只含触边分量，也无需每个 pair 都恰好被一次 cut 分开。

所有 \(S_i\) 有限且个数有限，所以 \(S_*\) 有限。一条出 \(S_*\) 的 H 边，至少出某个包含其内端点的 \(S_i\)，从而
\[
|\partial_{H_K}S_*|\le\sum_i|\partial_{H_K}S_i|\le t(n-1)_+,
\quad |\partial_{\mathbb Z^3}S_*|\le d(K)+t(n-1)_+\le d(K)(1+t).
\]
再用 FCL7 即 \(|S_*|\le[d(K)(1+t)/6]^{3/2}\)。这完整核实 FCL9，尤其大 cut 集合可能包含非触边分量、cuts 重叠和 \(t=0\) 都不影响证明。既有可数枚举经有限次选择、细分、并集仍可测；最终积分只需这个确定的 d、t 上界。

## 6. 无序 pair 质量与真实 exterior 平均

每个合法 pair 至少有一端落在覆盖集合中的触边分量族。于是其 \(W_DW_{D'}\) 被“覆盖族总质量 × 全触边族总质量”计到至少一次。若两端都覆盖，右侧可多计；右侧另有对角项，这些全为非负。故不需要错误的 \(1/2\) 系数。不同完整分量不交且 \(w_R\le1\)，覆盖族总质量至多 \(W_{S_*}\le|S_*|\)，得到 FCL10。该推法是上界，始终不把删除 distinct 或颜色条件当作正下界。

\(T_\partial\) 和 \(T_h\) 都只依赖 K 与未着色 \(\Omega\)。触边时 \(n_D^\partial\ge1\)，所以原恢复根的 \(h_D=1-e^{-2\beta_c n_D^\partial}\ge p_1\)。同一 joint 的 Ω marginal 与 joint 期望一致，逐点 \(T_\partial\le T_h/p_1\)，再用 BCR14 的
\(E_{\mathcal B_{H_K}}T_h^2\le4V_R\bar Y(K)\)，便得
\[
E_{\mathcal B_{H_K}^{\Omega}}T_\partial
\le\frac2{p_1}\sqrt{V_R\bar Y(K)}.
\]
这核实 FCL11。没有重新抽取独立 exterior colors；没有把 cross-root \(p_1\) 换为 exterior 双自旋构造的 \(p_2\)。\(\bar Y(K)\) 成为几何函数发生在完整 \(\mathscr K\) 条件化之后，未声称原 j 与内部 integers 无关。[BCR9–14；BCR review §3–4]

## 7. 原权重矩与精确常数

FCL12 的第一式由 \(Z_\Lambda\le B W_E/\lambda_R\) 与原未选后 pool 矩直接得到：
\[
E_PZ_\Lambda\le B\sqrt{E_P(W_E/\lambda_R)^2}
\le \sqrt2 B/p_{\rm D}=c_pB.
\]
第二式为同一原 \(P\) 的 BCR19：完整字段可测性给 \(E[Z\bar Y]=E[ZY_N]\)，原 pool 二阶矩与 \(E_PY_N^2\le\sqrt{315}\) 经 Cauchy 给 \(c_pB315^{1/4}\)。用 \(0\le Z_\Lambda\le Z\) 保留同一 gate。这里没有假定 \(Z\) 与 \(\bar Y\) 独立。[BCR16、19；BCR review §5]

先对固定 \(\mathscr K\) 的真实 exterior 平均使用 FCL10–11；再乘原 \(Z_\Lambda/V_R\)。在 \(d\le M\) 上只把确定的递增函数 \([d(1+t)/6]^{3/2}\) 放大到 M。剩余积分是
\[
E_P[Z_\Lambda 1_{\{d\le M\}}\sqrt{\bar Y}]
\le\sqrt{E_PZ_\Lambda}\sqrt{E_P[Z_\Lambda\bar Y]}
\le c_pB315^{1/8}.
\]
这是对有限非负测度 \(Z_\Lambda dP\) 的 Cauchy；没有将相关均值相乘，也没有按 \(E j\) 或 \(E Z\) 作除法。与条件均值中的 \(2/(p_1\sqrt{V_R})\) 合并，恰给 FCL13／FCL5 的常数。\(B\) 只出现一次，原 \(\lambda_R,V_R,W_E\) 位置保持不变。

## 8. 全实尺度、退化情形和限序

FCL14 的第一步使用原铁磁两点函数非负及对角等于一：\(V_R\ge\sum_z w_R(z)^2\)。在坐标立方体 \(|z_i|\le\lfloor R/\sqrt3\rfloor\) 中，\(|z|^2\le R^2\)，所以每个 \(w_R(z)^2\ge e^{-1}\)。对所有 \(x\ge0\)，\(2\lfloor x\rfloor+1\ge x\)：\(x<1\) 时显然，\(x\ge1\) 时由 \(2x-1\ge x\) 得到。因此稿中 \(e^{-1}R^3/(3\sqrt3)\) 对全部实 \(R\ge1\) 成立，无须整数尺度或纯幂临界指数。

固定 B 和有限 t，FCL5 的剩余尺度因子正是常数乘 \((M_R/V_R^{1/3})^{3/2}\)。故 FCL15 的严格小 o 条件充分，同一个 \(\mathcal U\) 与实际大边界部分相差一个趋零非负数。\(\Lambda_R\) 可为任意已经指定的 deterministic 原 pool gates；没有为了结论重新选择有利尺度族，也没有把两份不同保留族相交。FCL16 取 \(M_R=aV_R^{1/3}\) 只给显示的边界尺度费用；它不证明尖锐性，也不在该边界尺度自动给消失。

逐尺度有限 t 的主界本身可以代入不同 t 值，但作者没有将固定 t 的 FCL15–16 冒称为任意增长 \(t_R\) 的趋零定理。\(B=0\)、零选择质量、\(M=0\)、\(t=0\)、\(n=0,1\)、空合法 pair、空覆盖以及 \(\Lambda=\infty\) 均合法；零质量从未归一化。非空有限 K 在全格点的物理边界至少为 6，故 \(M=0\) 的左端也确实为零；空 exterior 作为退化约定给零 pair 和。

固定 R 下 \(W_R<\infty\)，\(\mathsf P\le W_R^2/2\)、\(Z_\Lambda\le BW_R/\lambda_R\)，所以原有限／可数非负分解和条件积分有固定尺度支配。先用 BCR／BCO 已构造的原完整律、固定完整根和 fixed-hole exterior，再对实际有限 S、K 使用全格点几何，最后才是 R 限序。这里没有在有限外箱中推无外边界项的随机 separator 界后强行过极限，没有全无限配置 TV 或 growing-hole 统一正条件概率假设。[FCL §7；BCR §9；BCO §5、§9 及完整 reviews]

## 9. 逐编号和全部请求判定

下表各行共同构成一份完整 FCL 票，不按公式数重复计票。

| 编号 | 主文 LF | 判定 | 独立核对要点 |
|---|---|---|---|
| FCL1 | 20–32 | PASS | 原 \(P\)、两 priors、原 \(\lambda_B,V_R\)、三个参数与重复 marks。 |
| FCL2 | 34–42 | PASS | 指定 j、原 pool gate、完整字段可测和物理根边界。 |
| FCL3 | 44–54 | PASS | 同一未着色 exterior marginal、有限 component-union 最小 cut、distinct 无序 pair。 |
| FCL4 | 56–71 | PASS | 原非负积分的准确二分，不新增观察或 padding selector。 |
| FCL5 | 73–83 | PASS | 原临界无限律逐尺度、有限 M/t、精确常数及大边界余项。 |
| FCL6 | 87–101 | PASS | 两次有限 Cauchy 得坐标投影乘积界。 |
| FCL7 | 103–111 | PASS | 每条纤维两边、三方向和 AM–GM，常数 6。 |
| FCL8 | 113–123 | PASS | 全格点边界严格分割；任意有限外箱不省外边界。 |
| FCL9 | 125–147 | PASS | n≤d；有限细分≤(n−1)+；完整端点覆盖、并集边界与体积。 |
| FCL10 | 149–163 | PASS | 覆盖总质量乘触边总质量；允许上界多计，不丢合法 pair。 |
| FCL11 | 167–179 | PASS | 真实 joint／Ω marginal；原 p₁ 与 \(T_h\) 二阶矩。 |
| FCL12 | 181–193 | PASS | 原 pool 矩和 BCR19；同 gate；B 一次、相关性保留。 |
| FCL13 | 195–212 | PASS | 先 conditional exterior、后原 \(Z_\Lambda dP\) Cauchy，分母和常数正确。 |
| FCL14 | 216–224 | PASS | 原正相关对角下界、全实 Gaussian cube 常数。 |
| FCL15 | 226–236 | PASS | 固定 B/t、任意已指定 gates／无界实族、严格 o 条件、实际余项。 |
| FCL16 | 238–249 | PASS | 边界尺度显式 limsup；不宣称最优或自动趋零。 |

| 作者 freeze 请求 | 判定与报告位置 |
|---|---|
| 1：全稿、原 measure／selector／分母与限序 | PASS；§1、§3、§7–8。 |
| 2：两次 Cauchy、纤维和全格点等周常数 | PASS；§4。 |
| 3：每步真细分、至多 n−1 个 cuts | PASS；§5。 |
| 4：完整端点分量覆盖、并集边界和大小 | PASS；§4–6。 |
| 5：真实 \(T_h\)、p₁、原权重 Cauchy | PASS；§6–7。 |
| 6：零质量、小 n、空集合、零 M/t/B、无限 gate | PASS；§5–8。 |
| 7：固定 t/B、原尺度族和严格量词 | PASS；§8。 |
| 8：大边界余项、原响应和观察范围 | PASS；§1、§3、§8、§10。 |
| 9：来源身份、pending 历史、强化与非盲接触 | PASS；§2、§10 及完整来源账。 |

全部未编号正文连续覆盖 LF1–17、18–84、85–124、125–164、165–213、214–250、251–260、261–278，并集为全 1–278。定义、支持、可测选择、真实条件化、完整源次序、来源归属、尝试未付和原题边界均没有遗漏。

## 10. 形成史、守卫和仍未支付的内容

作者初稿为 259 LF，使用每个 pair 的一个小分量再乘触边分量数，给充分范围 \(M_R=o(V_R^{1/5})\)。该旧稿和 39 LF 强化账已全文接收并保持原字节。作者在第一次整稿自读后自行形成共同 cut 覆盖，将当前范围加强为 \(o(V_R^{1/3})\)，发生于独审前；不是本审查提供的修补。两次结论均曾向 root 披露，原时间窗口和没有更细消息时钟的事实保留。旧稿未取得过独审票；本票只绑定当前 278 LF 主稿。

BCR 作者标题中的 RPF/FNC pending 是当时历史，完整匹配审稿后来接收来源审查的事实另存，不回填旧作者先验。BCR 审者声明曾只读一个 helper 代码体，这是其自身读取行为；本人未读取、执行或导入该 helper，也不继承它的更深文献、其他报告或大量 manifest 读域。BCO 的既有完整审查是我的旧票，本次再读只是精确来源接收，不增旧票。

本轮唯一显示故障是初始作者三核心合并返回的裁剪／省略，已按 §2 完整恢复。没有数学 finding、失败数学实验、作者修补、候选字节修改或被隐藏的候选版本。自身 metadata 未有非零退出；源作者与旧源审者的故障不混为我的本轮故障。

13:30:41.842013 UTC 已核作者 16 绑定加 freeze 共 17 路径，差异 0。13:35:21.440736 UTC 完成扩大到 42 旧路径的身份绑定，含作者全部冻结对象、四直接来源相关旧副本／冻结、两个 BCR archived 回执及我的 PRA 全部 13 冻结对象；差异 0。该较大守卫只证明绑定路径未变，不是全仓库守卫，也不代表 WB 或 PRA 在本审查中被作数学输入。最后报告／来源账／freeze 全文自读与最终守卫将在实际完成后记录，未预写未来成功。

所有新写入限于 occupation/review-fcl；作者、其他 unit 和旧冻结件不变。Python 仅自行编写的 uv 文本／JSON／路径／复制／base64／哈希元数据。数学程序、CAS、枚举、模拟、证明检查器、received-helper 代码体阅读／执行／import、Git CLI、远端写入均为 0。本轮仅两次明确固定 ref 的只读 GitHub connector GET；沒有接触未正式交付形成物或向作者交换证明。

最终仍未支付的是原实际 \(\mathcal U_{R,>M_R}^{\Lambda_R}(t)\) 的正质量或小尾界、选择与大根边界几何的相关性、固定 cut 证书正性、其余 cut 和 pool 分量、native conversion，以及原问题要求的固定纯幂、唯一 full-mesh 非高斯共形极限。若既有固定 cut 证书在同一原族上有正下界，当前结果只说明它不能由上述小 d 扇区承载；不会从 \(E_Pj>0\) 自动制造大 d 正响应。**Exact-scope PASS；原题 OPEN。**
