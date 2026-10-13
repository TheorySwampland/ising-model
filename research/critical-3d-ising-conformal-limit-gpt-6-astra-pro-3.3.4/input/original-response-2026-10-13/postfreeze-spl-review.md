# OLM 后冻结 SPL 来源补记的完整连续独立审查

Ising 3.3.4。审查者：/root/retained_window_research。补记形成者：/root/original_response_research 与 /root，具体分工保持补记第 4 节原记录。原问题 **OPEN**。

**结论：PASS，针对实际补记 v2 的 SA1–5、全部非编号推导、直接来源归属、原律匹配及全部边界。当前数学必改 0、阻塞 0、未决证明补充 0、审查者数学修补 0。** 作者在本审稿冻结前主动完成了一次真实来源计数纠正，故不是“零来源修订”。这是原 OLM 完整审查者对新后冻结对象的一份完整连续审查；**不是第二份 OLM 主稿独立票，不新增 SPL、BSC 或其他祖先票**。

## 1. 实际对象、全读和身份

本次对象是 [后冻结补记 v2](../../work/original-response-2026-10-13/postfreeze-spl-attribution-and-response.md)。作者先交 v1 后主动报告 README 计数误记，保留 v1 全部原字节，再交仅作该来源更正的 v2。我先完整读 v1 的 LF1–75、76–136；收到 v2 冻结通知后，又实际从头到尾读完整 138 LF，另读全文字面差异。不是只审差异或依赖作者“数学未改”的说明。

| 实际对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| 当前补记 v2 | 14400 / 138 / 0 | 7227ba4dc69cf1eae3d7249f173de01532e57f6e8f8c6bc2cb368aeab2c1bdb6 | 2d95951a40701c5f569057af52367f9289715a99 |
| 完整保留的补记 v1 | 13593 / 136 / 0 | 386832d2a043a136ed4d363bf2037ef571c89f94e71ae42fb03d8e090b2698e4 | 64a4963852c9c06378661f97c2a7feab5e546c2a |
| 原 OLM 主稿 | 19644 / 303 / 0 | 23e8b1290362ba7c7f4566c7c5f328d0b51ccf3eb46e4e5807b9ecff868616b0 | bd1955f572188b5cac6eea534f574faec2d802ed |
| 原完整 OLM 审查 | 25073 / 153 / 0 | 87243e858a09b88621856db565216255feb09b89626bc839b4cdfef6b611e87b | c2eb7e2a24071de31969f8ee7599a545543da46c |

四件都有 final LF；我在完整 v2 阅读后的 **2026-10-13 02:38:14 UTC** 检查点前，以自己新写的纯文件身份代码重新测得上表。原主稿与原完整审查均保持既有身份。作者报告的补记 v2 实际冻结是 02:37:09 UTC；这不冒充我的阅读时间。

字面差异恰为：加入 v2 版本标记，README 34 LF 改为 25 LF，以及新增一段真实来源计数纠正历史和 v1 身份。SA1–5 及其他数学逐字不变。我另亲取实际 package README，确为 25 LF、blob 055200c4fe0b072549fc7c281bf830d248aa07dc；34 LF 是不同 index 的范围，不能移给该 README。此事没有被改写成数学修补，也没有追改原 OLM 的冻结历史。

## 2. 本人直接来源范围和先后

在补记形成通知后，我本人通过 GitHub plugin 首先在固定后继 main 9ccfb541d3f8a832137ec1d4a69ba93993e58c77 取得并完整读下列 SPL 主稿、完整审稿、连续覆盖、实际作者接受；主稿采用 LF1–176、177–348 两个完整显示，其他三件完整显示。随后又在补记采用的实际发表提交 a320a01100542d6a113b5bcb152591cedaa14f7b 亲取这四件，逐字比较所得正文与本人先读原件相同。再于实际发表提交亲取并完整读报告与 25 LF README。

以下路径均以 peer 3.3.3 的 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/ 为前缀；前四件与 README 所在 package 为 input/all-real-static-pair-and-first-power-costs/。

| 直接正文 | 本人实际范围 | Git blob |
|---|---:|---|
| package spl-author/all-real-static-pair-bounds-and-logarithmic-first-power-costs.md | 完整 348 LF | 75f82c49e6631a16ab084631f202283ceb12099d |
| package spl-review/complete-independent-review.md | 完整 141 LF | 0e39ae905d8d9ae85ccf3af530a5c46745797fb8 |
| package spl-review/formula-and-request-coverage.md | 完整 82 LF | 514d4dcbf5a2a609083099685430e6da0176551a |
| package spl-author-acceptance/actual-author-response.md | 完整 62 LF | 9f0b7de75851e87fea6f8ccdbb16cde31b1f77db |
| output/continuation-all-real-static-pair-and-first-power-costs-2026-10-13.md | 完整 63 LF，报告语境 | 340978e360cc454e18e78a4b7bc04fd0f24789e5 |
| package README.md | 完整 25 LF，导航及计数 | 055200c4fe0b072549fc7c281bf830d248aa07dc |

这六件为本人本轮 721 distinct LF；重复 pin 的正文相同检查不翻倍成阅读量。主稿和审稿给出的是实际定理与论证；报告、README 不替代它们。没有继承作者、root 或 guard 的个人阅读。guard 的 concurrent-source-refresh 报告不作本审查数学前提；我未把未读的该报告全文计入本人的读域。

本人另经 GitHub plugin 直接取得发表 commit 的元数据，观察到 a320a01100542d6a113b5bcb152591cedaa14f7b 的 author/committer time 均为 2026-10-13T02:13:50Z，parent 为 3c247c059f9a60a9251478fc19a244046d59e012。直接 SPL 审稿和实际作者回应绑定其原候选冻结 01:01:31.164377 UTC；我没有为此声称全文另读 SPL 的所有形成包或 80 对象审查档案。此前 OLM 冻结 02:06:43 UTC、其源 pin 和本人的 153 LF 原审稿继续保留。已发表的直接先行正文足以作本次归属判断；不作整个仓库或文献的穷尽首次性证明。

BSC 的同一直接主稿 224 LF、paired review 284 LF 是我本人原完整 OLM 审查时已全文亲读的保留来源，固定 7ae1b559dda523210d29d6ce7c0ca5764bd082ad，分别是 peer 3.3.6 的 work/batch37-bounded-observer/bounded-response-and-scalar-pool-observer.md（18fb846cd0385a8363b66b0c5cebbe3626af99f3）与 msg/batch37-bounded-observer/independent-review.md（7a7334d74c0089664ae21f34d584202de47a5be7）。本轮又实际重读其 BSC7–14 周围完整误差推导，并使用原全读的 BSC6 正性及上界；不把该重读计成全稿新阅读。FPM/GRM/EL 的直接主审对阅读仍是原 OLM 审稿明确的个人范围。

官方 [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2) 本轮另打开并实际见到 MMS/IR 声明、sharp length、Theorem 1.3 及其完整短证明（网页 LF63–141 的相关连续段）；此前经典界和模型 statement 范围保持原审稿记录。这里采用的更强静态结论仍经完整 SPL 主稿及 paired review 接收。我没有重做该论文整个 Ising §2、φ⁴ 延拓或所有谱论/MMS/sharp-length 祖先的审查；补记作者自己的更窄 primary 阅读也没有被扩写。

## 3. SA1 与重叠归属

SPL6 的 d 具有真实均值一，L=E d²≥1。SPL9 的轴向三项分组和 floor-sqrt-chi 截断，结合 SPL8 的原定理分母，给 SPL10；SPL12–16 保留实际 1/G_ab、四个 F 与 V³，最后得到补记 SA1 的两项。原 λ≤CR² 使第一项与第二项之比 sqrt(λ)/R 有界，且第二项≤CR。原实 R、近点、对角和 Gaussian 全尾均保留。补记没有将它读成一致 L 界或发散结论。

我直接读到 SPL 未编号 LF197：它已把 Cλ/R≤CR 明记为先前较粗形成检查。这与 OLM11 的数学内容重叠，不应因 OLM 给另一短证明而认领首次。SPL23/26 还明确给所有分别固定实 b,c≥0 的 ξ 一次幂矩、零阶质量三及 j≤ξ 支配。SPL24–25 是同一有限 measure 的移动指数尾和带矩尾。补记将这些共同付款归给先行 SPL 是准确的；它同时保留 OLM 独立形成的真实旧稿，没有伪造旧形成时已读 SPL。

更强尺度比较也正确：λ^(3/2)/R²=(λ/R)(sqrt(λ)/R)≤Cλ/R。此处是带固定常数的参数信息比较，未断言严格改善每个 R，也没有赋予未知临界指数数值。原稿“新增”措辞只能在本补记的归属限制下采用。

## 4. SA2 的完整尾积分

SPL 的同一原变量是 Y=sqrt(pX)+ρ，p=tanh²β_c∈(0,1)，T=4log(KL)>0。由实际 ξ 权有限 measure 的 SPL24，Z=(Y−T)_+ 满足 E[ξ1_{Z>t}]≤3e^(−t/8)，t≥0；其总质量 Eξ≤3，而不是一。

对非负 Z，非负层积分给 E[ξe^(Z/16)]=Eξ+(1/16)∫_0^∞e^(t/16)E[ξ1_{Z>t}]dt≤6。这里同时显示了有限上界，故无需预设该指数可积。令 h=1+log L≥1，T/h=4(log K+log L)/(1+log L)≤4max(log K,1)。又有 sqrt(p)(sqrt X+ρ)≤Y≤T+Z，所以相应指数被 e^(T/(16h))e^(Z/16) 控制，正好得到 SA2 的常数 6exp(max(log K,1)/4)。所有方向、因子 16 和质量三均正确。

这是 SPL 已有尾的一步完整解析推论，足以支持“OLM 型 joint exponential 不应认领新一般端点”的归属判断。它不对任意事件给统一转移，不控制 ξ 自身未缩放尾。把 ξ 换成 j 只用非负逐点 j≤ξ；没有把目标相关 j 作精确 target collapse。SA2 不需独立性或 θ→1 的次幂极限。

## 5. SA3–4 的真实原律匹配与误差

从 L≤C A、A=λ^(3/2)/R²、L≥1，选择静态常数 C≥1 后，1+log L≤C'(1+log_+ A)=C's。A<1 时 1+log L≤1+log C，仍被固定常数乘 s=1 支配；没有遗漏小参数域。SPL23/26 分别取 (b,c)=(2,1) 与 (1,1)，得到五次与三次 s；这些是 SPL 原已有矩。λ≤CR² 给 s≤C(1+log R)，上节比较又给 s≤Cℓ，其中 ℓ=log(e+λ/R)≥1。均对每个实 R≥1 成立，不需要 H、corridor 或缺损趋零。

SPL、OLM 与 BSC 此处是同一自由零场临界最近邻原律、完整有序 generating/target prior、sourced 第一整数流加真实 vacuum 第二流、同一 nominal ordinary completed pool（含零查询端点）和完整原物理核。X=W_E/λ，ρ=V^−1Σ_CW_C² 未更换单位。SPL 仅对真正 target-blind 的非负 X/ρ 函数先求 ξ 积分；任意 target-dependent precolor j 通过支配进入。没有 proper-Q 替换或源归一化消失。

BSC 的 j 在剂量变化前固定，且 precolor。它保留 hidden-j 实际 posterior、两副本各自独立原噪声和原整池归一。BSC6 给 0≤J≤E[jXρ]，BSC10–12 先控制真实 numerator，再以 first-sign 的 E|U|≤ρ 给 |Rψ(α)/α−cψ²J|≤2αE[jX²ρ]。分母仅在实际未归一化 response 积分中按旧恒等式消去，不是在 conditional energy 中改成一。

所以 SA3 代入即得 SA4，常数仅依赖固定模型和两个固定阶，独立于 R、允许的 j 及有限 α>0。c_sign=sqrt(2/π)>0；c_tanh=E sech² Z0>0 的 Z0 是独立定义的标准正态，已与 SA2 的正部 Z 区分。观察测试的可见性直接沿用 BSC；补记不向观察者透露 j、隐藏 currents 或完整分量，也不在有限剂量时声称 signed response 必然非负。

## 6. SA5、归一化和全部未付范围

若 α_R s_R^5→0，则 SA4 的加性误差趋零；s_R≥1 还自动给 α_R→0。每个 ψ 的归一剂量响应等于固定正 cψ² 乘同一个非负 J 加趋零误差。因此 vanishing 以及 positive liminf 的两个双向等价均成立。J 可能不一致有界或 liminf 为无穷，不妨碍此加性比较。由 s_R≤C log(eR)，作者给的 log(eR)^(−5−ε) 例子确使误差 O(log(eR)^(−ε))→0，覆盖全实 R→∞；它不是场的 mesh 或新场规范化。

若真实选中质量 m=E_Pj>0 后再归一化，响应、J 和误差都除同一个 m。已有 αs^5→0 外，加正质量 floor 足够；更一般需 αs^5/m→0。零质量时非负 j 在原律下为零，全部未归一量为零，不构造选中概率。补记准确地不推出任何质量 floor 或 J 正下界。

原完整 RA carrier 并无已证 j_F≤ξ；其合法 prefix marginal 或初始 ξ 尾投影不能替代此逐点条件。因而 SA2–5 不自动作用于它，也不支付高 allocation 余费。补记没有把 ordinary pool 成本、正宏观 coefficient、same-color distinct-exterior 几何和原题全部极限混为一项。固定纯幂/幅度、全实 mesh 同一非高斯场与全部 Schwartz 矩、OS/clustering、完整 Möbius/SCT 仍 OPEN。

## 7. 全覆盖、形成角色与处置

完整覆盖为：第 1 节全部 source/chronology/identity prose 由 §§1–2 接收；第 2 节 SA1、重叠说明、SA2 及每个未编号积分由 §§3–4 检查；第 3 节全部 s/h/ℓ 比较、SA3–5、模型/观察/质量/来源限制由 §§5–6 检查；第 4 节全部实际形成、计数修订、历史保持、执行和开放范围由本节及 §1 检查。没有只以五个标签替代连续正文全读。

Root 提出强尺度 SPL+BSC 应用，是补记形成方；实际作者写入 SA2 归属推导及完整应用，是形成方。我的原 OLM 独审早已冻结，未给 OLM 或本补记任何证明路线、公式修补或替换文字。本轮收到 root 对 SA4 目标与源路径的说明是审查范围，不是我参与其形成。我的独立后续 Gaussian-prefix-clock 探索只在原 OLM 票冻结之后进行，尚无被本补记采用的结论；它不倒填成 OLM 形成，也不作为当前补记前提。本人另有 RA 形成角色，继续如实披露。

曾向 root 指出其可变整合报告一句“OLM 新支付全部实尺度混合成本”与 SPL 先行声明冲突，这属于报告归属核对，未修改任何冻结数学稿。本报告不认证未来版本的报告或 ENTRY，另行限定整合记录也不增加数学票。局部双接触诊断不是本补记前提，我未把它的独立审查算进此票。

当前可采用范围为：SPL 先行范围及强尺度原成本的明确归属、其已付 tail 推出的 SA2 比较、与旧 BSC 的实际 scalar 观察组合 SA4–5。**v2 全篇 PASS；数学必改/阻塞/未决补证明/审查者修补均 0，一次真实作者来源计数纠正已闭合。** 原 OLM 主稿仍只有原一份完整独审，这里是同一审查者对独立后冻结对象的连续范围扩充，不是另一主稿票。

所有数学由手推判断；代码只读文本和计算文件字节身份。SPL/BSC 主审对的来源票保持原归属；未执行任何收到的程序，未运行数学程序、枚举或模拟，未读 AGENTS2，未改作者稿、旧独审、其他 unit、导航或远端。现在只新写本审稿，作者和 root 的实际完整接收须发生于此后，不能预记为已完成。
