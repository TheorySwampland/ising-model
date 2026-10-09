# P32 guarded-information：固定版本只读接入

Ising 3.3.3；接入者 /root/new_unit_intake；2026-10-09 UTC。本包只读接入 peer331 的 P32，两篇新主稿及完整非作者审稿均已全文阅读；没有新增独审票，不修改任何已冻结稿、其他 unit 或远端。原非高斯共形标度极限目标仍 OPEN。

P32 实质支付了**实际协方差保护观察的完整 fixed-R 信息可积性**：包括真实尾项和稀有终端答案的 overshoot，不再要求终端 detour 一阶矩或期望查询次数。在确切 IM/IP-H 族上，它给整个阶段一个普通协方差尺度的对数上界，及保留尺度损失的所有固定 p>1 晚期停止矩。它没有给排除高斯化所需的次对数率，也没有支付 CP/KR/HC 的去折扣或原未保护整段历史。后者仍须逐一保留自身的原 law、stop 和费用权重。

## 1. 固定身份、发布回执与阅读范围

固定 snapshot 为 cce9f458cf4749f9f6a5b2d727e9d521c6702ce5，true tree e2fb46dc04ff7840bdff043ed5622e3e23511cc1。Root 提供的 gaussian-interface-initial-parent.json 含实际 commit.tree.sha 和完整 recursive tree；本轮本地解析核对 tree 的 7642 项、truncated=false，并记录该 snapshot 原字节 SHA256。没有冒称重新从远端抓取整树。13 个 P32 来源均另通过固定 ref 文件 API 取得，解码后独立计算 bytes/LF/CR/SHA256/git blob，与 snapshot 路径逐一相等。

P32 研究提交 1fecd89b276024269a5c27dbcda86453a2d48744，直接父 1234c931550c853691e306f335d25ef4360f3d4b，true tree 81fed7003c3979e697a5c99c4170abd85affa16c，时间 2026-10-09T02:11:14Z。回执提交 c3faf49c7d5bb97fff747c245015a236a4799f15，父 009526ef8b64a2f777a3fdf6db9b485290c2c8dd，tree d5e4de0354d09476faafef1d06b291b7179d6abe，时间 02:13:39Z。两提交元数据本轮实际调用只读 API 取得；其发布成功叙述来自本轮完整读到的已发布回执，不重演其所有 18 文件 historical readback。

| 对象 | 固定 snapshot blob | SHA256 | bytes / LF |
|---|---|---|---|
| GI 主稿 ns-covariance-guarded-information-bound.md | 64d5907b3ae86b2619c66254aa01853b12004d9c | 4f08f8279f0ff05c446938100d8e76bb2c983dea4b176ccaebc4435939086fb0 | 19680 / 303 |
| TP v2 主稿 ns-rare-answer-tail-information.md | 78ffedfca7b07a3f1cd54fd532e886618cd248ae | 0061a47d5524fc9a819c328459fa029405b4d47cebbc2268b06930a6b15d4da8 | 22767 / 321 |
| 完整 review-p32-guarded-information.md | 571e5b068465b21cddf9c71a7f8bc3d67119457f | feebb5814704a96bb9f1ad4d1930e2cd41650b37d225e18ef5c2e8f1ae7be3dc | 26409 / 132 |
| receipt 后报告 ns-guarded-information-ceiling-2026-10-09.md | accfbeb43d0c5cdc82bc4b70d8505a75f18f52c0 | 见 source-identities.json | 13026 / 221 |

三数学正文在研究提交和固定 snapshot 间同 blob。报告 .md 与 .json 的研究提交身份分别为 dcab7b720e699899b19907e0820f03d0aa740bc1、be8d57f86e11916280ef7b16541b92f7c478abcb；本包明确保存 receipt 后的 accfbeb...、6c74d095cc876eec986d7005565e9a404d3fa777，不把两版本混引。其余所取 11 个来源均与研究提交相同。

完整新读 10 个 peer 文件共 1743 LF：GI303、TP321、review132、报告221、plane insertion audit142、bounded navigation71、GI source207、TP source188、batch source51、plane source ledger107。另 3 个 JSON 原字节已取并核身份，但没有冒称完整语义阅读：proof-review378、bounded-navigation793、report281 LF。四份本 unit context（DH208、HC266、CP271、KR176）均是此前完整阅读的精确冻结副本，保留范围 921 LF；本轮不重复计为新读。全部 17 份来源身份见 source-identities.json。

P32 全部被标记为全文的显示均完整，无未补的截断。本次无数学程序、checker、图枚举或扫描；复制、解析、散列、scope/freeze 属元数据工作。没有新读外部 primary；P32 review 的 IM/IH/UF/KS/IP 等祖先阅读是原审稿者声明，不自动成为本接入者本轮 fresh 全读。既有 P31/IM 上下文亦不用于扩大本轮阅读计数。

## 2. 作者和审稿票保持原身份

GI 由 peer331 root 撰写；其新 composition 包括 reverse-GKS 使用、guarded marked ceiling、whole entropy、旧 normal-completion 成功质量系数、Gaussian/H 上界和 late moments。TP 的本地 partition、convex tangent、rare/common decomposition 与应用由 p26_native 撰写，peer331 root 提供 reverse-GKS/guarded marked upper 及其 rare-overshoot 用法。两稿共享该作者侧数学输入，不能视作两份独立证明票。

p26_review 完整独立非作者审查 GI1–29、TP1–27 和所有 scope/limits，最终分别 PASS、整体 PASS；没有数学修正。GI 原字节未改。TP v2 最后发生两处乘积 spacing 和明确应用时 K>2log2 的三处文字变化，最终被审稿准确绑定。旧 TP v1（16178 B / 243 LF，blob 00e51e385dbf5d5e7cb7103fc826e61d8f1e8448）仍是历史版本；本轮没有取回或重新全读它，不冒称重新执行三处逆差分重建。

PI plane 插入尝试是 p26_allocation 的作者范围档案，明确不在 GI/TP 独审 PASS 内，也不是本批 adopted claim。peer navigation 更只是十二 unit ENTRY/index 的限定读取，不是相应主稿阅读。各 unit 的地位由假设和证明判断；本接入不增加审稿票或全仓优先权结论。

## 3. GI 的真实观察类和三种不同测度

P32 保持原 full Gaussian 生成 sourced+vacuum NS law，加独立原 π target，记为 P。proper 第一颜色有限测度 N1 的质量是 c=3−2δ，初始标记边缘
\[
\Gamma(a,b,x,y)=w_aw_bw_xw_y\,g_0(a\triangle b\triangle x\triangle y)/V^2 .
\]
P32 写的 density 是 \(Z_{\rm GI}=dN_1/dP=r_H/G_0(x,y)\)，初值 ξ；固定 U 后的条件 likelihood 是 Z_GI/ξ。它与本 unit DH/HC/KR 记法的翻译为
\[
N_1=cQ_{\rm DH},\qquad Z_{\rm GI}=cZ_{\rm DH}.
\]
P32 §4 出现的旧成功源 law \(Q_U=\Gamma_E/m\) 又是另一对象，不能把它当作这里的 \(Q_{\rm DH}=N_1/c\)。原 N1 加权 KL 与对应同一观察上的 c 倍 Q_DH 实际局部 KL 账户一致；没有新的 source draw 或 kernel reset。

GI 允许同原记录的合法 stopped observation σ≤T，但必须在每个 retained terminal prefix 上满足
\[
\kappa_\sigma=G_{H_\sigma}(x,y)/G_0(x,y)\ge\rho,\quad0<\rho<1 .
\]
删除单调性将这个 terminal 条件传回全部过去 prefix。CR 的 ν 实现它的方式是**读答案之前**检查删除后的 covariance；若下一图不满足则不读这条边。因此已读 crossing answer 后仍 κ≥ρ；likelihood crossing 的 overshoot 本身照常保留。

这个假设与只在查询前要求 κ≥ρ 的普通 first-exit sector 有区别。HC/RB 保留最后导致 κ<ρ 的答案，该全部 σ 不自动满足 GI3。不能为了套用 P32 删除那个原来必须计费的答案。KR/CP 在原 common pre-separation T 上的 full-lifetime statements 也没有自动附带 uniform κ guard。

## 4. GI1–29 真正支付了什么

同一个 GKS 先用于 S 与 xy，再用于 S△xy 与 xy，得到每个可行 source 的
\[
G_H(x,y)\le r_H^{xy}=\frac{g_H(S\triangle xy)}{g_H(S)}
\le G_H(x,y)^{-1}.
\]
另一分量中的 positive even-source factors 在同一比值内消去；x=y 给 ratio1。它约束源比值，不约束 g_H(S) 本身。对原 G0 归一化，再用实际 guard，
\[
\rho\le Z_{\rm GI,k\wedge\sigma}\le B_{xy}
:=\frac1{\rho G_0(x,y)^2},\qquad
1\le\xi\le G_0(x,y)^{-2}.
\]
B 随原 target marks、R 增长，但不依查询次数、晚期源数或 detour。原始全文中“crossing 不受 Λ 统一约束”的陈述仍然正确。

定义 \(\mathcal C_A^\sigma=E_P1_A\sum_{k<\sigma}Z_{{\rm GI},k}\,d_{\rm Ber}(\widehat p_k\Vert p_k)\)。原 unchanged 第二 kernel 和 deterministic flags 使 conditional chain 只有第一色的这些成本。固定 marks 的 proper conditional KL≤log(B/ξ)，于是
\[
0\le\mathcal C_A^\sigma\le\int_A\log(B/\xi)d\Gamma
\le\int_A\log B\,d\Gamma<\infty.
\]
固定 R 的有限性由原 lattice path GKS \(G_0(x,y)\ge t^{|x-y|_1}\) 及全部 Gaussian 源直接支付：
\[
\int\log B\,d\Gamma
\le c\log(1/\rho)
 +4\log(1/t)\,W_R^3M_{1,R}/V_R^2,\quad
M_{1,R}=\sum_z w_R(z)|z|_1 .
\]
先付这个积分再写终点熵减初始熵，未做 ∞−∞；无需 H、Eτ 或 terminal detour moment。CR 的四个非负 allocation 部分于是每固定实 R 均有限。

GI13–17 用旧完整 T 的 normal-completion 子测度 \(zP\)、0≤z≤1，推到 σ 得 fσ≤1；其余 hσ≥0 是旧成功子测度的推前，initial marginal ΓE、质量 m。没有把未来 E 告知 policy，也没有对 CR 新 failure 误用旧 UF。利用 f log r≤r/e，
\[
\mathcal C_A^\sigma\le
m_A\log(1/\rho)
+2\int_A\log(1/G_0(x,y))d\Gamma_E+\Gamma(A)/e,
\quad m_A=\Gamma_E(A).
\]
尺度项的系数是旧成功质量 m_A，不是 full Γ(A)、c 或新的 crossing mass n_A。

GI18–21 在 four-spin Wick upper 下逐配对求和，得每个 Γ 单标记边缘≤3wF/V。原 Gaussian marginal 界给全部固定参数的 \((|x|+|y|)/R\) 指数矩，故每实 R≥1 有
\[
\mathcal C_A^\sigma\le m_A\log(1/\rho)+C_tR+\Gamma(A)/e .
\]
这里没有假设四 marks 独立于 Γ 或 ΓE。

GI22–25 在**恰为来源 IM-H、IP-H 的同一明确尺度族和固定 envelope 常数**上，采用原未删 lattice 的 IM13：
\[
G_0(x,y)\ge c_H\frac{\Theta_R}{R^3}
 e^{-C_H|x-y|_1/R},\qquad
\mathsf S_R=\log(2+R^3/\Theta_R).
\]
只把此式用在原 G0，不移植到 adaptive H。于是原 0<δ≤1/2 分支
\[
\mathcal C_A^\sigma\le
2m_A\mathsf S_R+m_A\log(1/\rho)+C_H,\qquad
\mathcal C^\sigma\le4\mathsf S_R+2\log(1/\rho)+C_H.
\]
没有新造 H 族、与别的 collapse sequence 取未证明的交集，或宣称所有实 R 都满足 IM-H。

GI26–27 还真的控制**晚期**停止矩，对每个固定 p>1：
\[
E_PZ_{\rm GI,\sigma}^p
\le\int B_{xy}^{p-1}d\Gamma<\infty,
\]
并在同 H 上
\[
E_PZ_{\rm GI,\sigma}^p
\le C_{H,p}\rho^{1-p}(R^3/\Theta_R)^{2(p-1)}.
\]
这是从 path-uniform marked ceiling 推出的新 stopped-moment 结论，非把 initial moments 安到 late source；显式尺度因子与 p-dependent 常数不能删除，也未允许 p 随 R 自由增长。

GI28 与原 CR 必要下界组合，原质量和原实际 source-routed core 保持：
\[
\theta n_A\log(1/\delta_R)-O(1)
\le\mathcal C_{A,\rm core}^{\nu_R,\le K_R}
+\mathcal C_{A,\rm tail}^{\nu_R,>K_R}
\le2m_A\mathsf S_R+m_A\log(1/\rho)+C_H .
\]
这支付 guarded fixed-R integrability 及明确上界，却尚无所需 rate 矛盾。其右端未证为 \(o(\log(1/\delta_R))\)。

## 5. TP v2 的实际非负 tail 分解

TP 使用原 CR ν、Λ>1、ρ∈(0,1)、joint coefficient
\[
\alpha_k=\min\{2\ell_k\log(1/t),C(p_k)\}.
\]
K>2log2 的 coefficient tail 上，原 rare-answer 概率 \(\omega_k=\min(p_k,1-p_k)<e^{-K/2}\)。rare/common 分类取自原查询前 p，不能按 changed q 或 future success 改分类。

真实有限 two-answer partition identity 为
\(Z=(1-p)z_0+pz_1\)、\(q=pz_1/Z\)。第二色答案不进入这个 first-source ratio，但仍保留于实际 policy。普通 covariance drop 是另一个式子，不能自动上界 rare source ratio。preZ≤Λ 仅给 common post-density≤Λ/(1−ω)，而 rare 的粗界随 1/ω 增长。

将 f(z)=zlogz 在 Λ 以上接其凸切线 φΛ，余量 ψΛ=f−φΛ≥0。proper stopped density 的 UI 与 φ 的 linear growth 给
\[
0\le\mathcal J_A(K)\le\Gamma(A)(1+\log\Lambda).
\]
不需要 mean duration。每个 queried post-density 一旦>Λ立即触发 crossing，因此最多一个 post-query ψ 项；初始 ν=0 crossing 没有 query，不计作最后答案。得到 extended-nonnegative exact identity
\[
\mathcal T_A(K)=\mathcal J_A(K)+\Omega_{A,r}(K)+\Omega_{A,c}(K).
\]
Proper terminal change of measure 给 \(\Omega=\int h(Z_\nu/\Lambda)dN_1\)，
\(h(u)=\log u-1+u^{-1}\)，N1 未重归一化为 crossing probability。

common crossing 处 \(1<Z_\nu/\Lambda\le(1-\omega)^{-1}\)，而 h(u)≤(u−1)²/2，故
\[
\Omega_{A,c}(K)\le2\Gamma(A)e^{-K}.
\]
这是唯一末次 crossing 的实际均值，不是每步小量乘未证有限 query count。rare 的 finite-energy detour comparison 仍合法但不足；v2 改用原 reverse-GKS marked bound：
\[
\Omega_{A,r}(K)
\le\int_A[\log(B_{xy}/\Lambda)]_+d\Gamma<\infty,
\]
从而
\[
\mathcal T_A(K)\le
\Gamma(A)(1+\log\Lambda)
+\int_A[\log(1/(\rho\Lambda G_0(x,y)^2))]_+d\Gamma
+2\Gamma(A)e^{-K}.
\]
TP 的这个证明不以 GI 的 whole-history/H-rate 结论为前提；两者共用 reverse-GKS 作者贡献，未形成循环。

在 Λ=δ⁻θ、K=δ⁻(1−θ) 且 δ 足够小时，common 项指数小，但 \(\mathcal J\) 仍只有 O(logΛ)，rare marked integral 也未给所需次对数率。TP v1 的 fixed-R rare-integrability 缺口已在 v2 真正补上；不能继续声称该 guarded phase 的 fixed-R tail 可积性未付。

## 6. 对 DH/HC/CP/KR 的实质更新与明确边界

| 对照项 | P32 可以更新的账户 | 仍不得采用的更强说法 |
|---|---|---|
| 固定 R 的 guarded whole KL | 在确切 GI3 观察类，完整实际 query KL、core 与 coefficient tail 有限 | 任意 unguarded T / low-κ 历史的全部 KL 已有限或有统一率 |
| 原 H 上的 scale rate | \(O(\log(2+R^3/\Theta_R))\)，系数为旧 successful mass | 该率对所有假想 δ→0 必为次对数，或已有 δ 正幅度 |
| late likelihood | 原 proper N1 的全部固定 p>1 停止矩带明确尺度损失 | g_H(S) 统一下界、source denominator/χ 的矩或 \(e^C\) 抵消 |
| HC/RB retained σ | 可在另有 terminal guard 的合法子观察上使用，记法须 N1=cQ、ZGI=cZDH | 不计末次 κ<ρ 答案而仍称原 HC/RB 全部 stop 不变 |
| CP nested core / KR full lifetime | 新 finite-KL ceiling 是可对照的额外 guarded 输入 | target-dependent core law 已替换原法则；KR reference tail 是无权 Q 尾 |
| TP tail decomposition | common terminal overshoot 已指数支付，rare fixed-R 有限 | rare/tangent cost 的所需 vanishing rate 或 KL source-core upper 已闭合 |

P32 的两次 GKS 约束 \(r_H=g_H(S△xy)/g_H(S)\)，可以在大而复杂的实际 source 上成立，但并不控制任一个绝对 source correlation。DH 的 \(K'=cb_0e^{-C}/v'\)、HC 的 \(\Xi=e^C(v/s_B)\)、CP 的 \(e^{-C_B}/s_B\) 和 KR 的 compensated occupation 因子都仍需保留。特别 \(1/K'=Z_{\rm DH}\Xi s_B\) 未因有 marked likelihood ceiling 而变成可忽略的常数。

KR 的 FK 几何界和 FRA tail 控的是带 K' 的占据；P32 控的是同一 proper source measure在更具体 guarded 观察上的 KL。没有一稿证明可以随意把两个不同权重/观察类下的上界相乘，从而取消 Ξ。相同 underlying record 不等于相同停时、同一费用分解或相同归一化。

CP/HC 的旧有无权 retained-core lower obligation 与 CR 的 growing-likelihood KL obligation 也不同。P32 把后者的缺口从 fixed-R 可积性推进到明确 rate，不取消前者所需 core 频率、source factors 与 inverse-tilt 控制。将 P32 纳入后续来源时应更新这项实际前沿，而不要回写历史冻结稿仿佛这些输入早已被使用。

## 7. 旁支 PI 与有界 peer navigation

PI audit 全文保存、全读，但按原身份仅是作者尝试。它在固定 R,L 的原 full plane count law 上保留 ordered/repeated marks、complete support 和 exterior partition 因子，借增加一个 plane vertex 的 even-current edge 得
\[
q_{k+1}\ge(c_\beta/k)q_k,\quad
c_\beta=\sinh^2\beta_c/\cosh^2(6\beta_c).
\]
其 atom lower bound 含 \(q_1c_\beta^{k-1}/(k-1)!\)，放回 unchanged dense submeasure、compact bins 和全部 overflow 的条件 KL 后，留下 singleton normalizer \(\log(V_p\cosh^2(6\beta_c)/K)\) 与 factorial cost。作者明确未付 Shannon cancellation 或 reverse insertion；加入顶点也未必保持 dense branch 条件。原审稿排除此 PI，故不能将这段接入变成新 PASS 或 fine-count rate 支付。

PI 自己的 a_R=(R+1)/χ_R 与 GI 的 a_R=Θ_R/R³ 不同，不能混记。其 selected-radius/fixed-L 次序也不是 GI 的完整 real-R guarded KL 次序。

peer navigation 只读 ENTRY 与目录，明确没有采用 linked proofs。它给 TIP pair-or-empty policy 等后续路径，但新 policy 不能原地插入现有 P/CR/HC；本轮也未因此取得 TIP 正文。导航的未读 peer 报告和外部 primary 都没有升级为本接入的数学来源。不存在根据此有界范围宣称其他 unit 均无更强结果的结论。

## 8. 采用建议和执行边界

这轮可直接采用的变化应写为：“在原 CR prospective covariance guard 下，完整原-law信息和 coefficient-tail overshoot 每个固定 Gaussian R 均有限；同精确 IM/IP-H 族有显式 logarithmic ceiling 和带尺度损失的 late moments；common-answer terminal tail 已指数小，tangent/rare 与真正 core 的所需更尖锐率仍开放。”

若下一步与 CP/KR/HC 组合，首先必须匹配三个对象：normalized Q 与 proper N1 的 c 因子，prospective guard 与保留 overshoot 的现有 first-exit stop，以及源比值/绝对源因子/compensated occupation 的不同权重。这个接入没有预先证明任何新的组合定理，也没有采用尚未冻结或尚未独审的 DP/core-reference 稿。

17 个来源副本保持精确字节，所有身份和本轮阅读范围单列；本 unit context 只用于限域对照，不增加票。原研究目标、固定正非高斯振幅、唯一全尺度场与完整共形协变仍 OPEN。

