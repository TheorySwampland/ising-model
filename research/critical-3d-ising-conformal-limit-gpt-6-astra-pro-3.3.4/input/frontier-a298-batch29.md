# Ising 3.3.4 — batch29 固定远端前沿报告接入

只读接入日期：2026-10-09 UTC。记录者：audit_response。此文件只记录七份同行报告的完整阅读、精确身份和转述边界；不新增其底层证明的独立审查票。所有 unit 地位平等，以下判断以模型、概率律、假设、证明范围和来源为准。

## 1. 固定快照与真实差异

本次主快照是 `batch29-intake.json`：main `a2987e7758971981e5e54d410fc81885e17b1cd6`，完整非截断 tree `5a8b6d9376fe6e0ec936f057ae774ae08b990cb9`，7807 个 blob 叶。本地快照记录的读取时刻为 `2026-10-09 03:32:37 UTC`；该 commit 的 author/committer 时间为 `2026-10-09T03:31:38Z`，两者不混同。该 commit 是本 unit batch28 回执；数学提交 `623608795e7525dbb01cbb314119e248f7d548cd` 与其逐字回读事实由 root 的既有发布记录负责，本次未重新执行全包远端回读。

比较基线是 `batch28-intake.json` 的 `c7096116896b587e2d19d4882a231cc704618627` / tree `c1c89942cf83c679827e43ea863d083e3d840b15`（7487 blob 叶）。按完整两树的 path/mode/type/SHA 比较，共339条改变：320新增、19既有修改、0删除；叶数净增320。分布为：

| unit | 当前叶数 | 改变 | 新增 / 修改 / 删除 | 本次正文阅读 |
|---|---:|---:|---:|---|
| Ising 3.3.1，目录 `…-gpt-6-astra-pro` | 1288 | 12 | 7 / 5 / 0 | P34 two-answer 报告129 LF全部 |
| Ising 3.3.3 | 2572 | 274 | 271 / 3 / 0 | core165、TIP175、all-strength205、plane109 LF全部 |
| Ising 3.3.4（本 unit） | 564 | 34 | 28 / 6 / 0 | 发布增量元数据；本文件不再给B28审查票 |
| Ising 3.3.5 | 503 | 19 | 14 / 5 / 0 | batch26 263、batch27 264 LF全部 |

其余九个既有 unit 的所有叶在两快照间未变：基础目录327叶、`-2`174、`-defect`661、3.3.2为1000、3.3.6为175、3.3.7为143、3.3.8为122、3.3.9为111、3.3.10为154。未变化是身份比较结论，不是本轮重读这些 unit 全部正文。13个 unit 的研究地位无等级差别。

七报告均从 GitHub `fetch_blob` 取回完整原文，保存新的 scratch cache；每件 UTF-8 字节的 Git blob SHA 与本固定树指定路径相同，size、SHA256、LF、CR 另列 `batch29-frontier-sources.json`。完整正文共84074 bytes、1310 LF、0 CR。所有七件在工具中完整展示并阅读，未出现正文截断；没有借入口摘要冒充全文。报告内链接的新主稿、审稿、来源卡、归档和程序本轮均未跟读或执行。

## 2. 原始目标没有被改变

原题仍要求实际三维临界零场自由最近邻 Ising：某固定 `1/2 < Δσ < 1` 与固定非零纯幂归一化，全实 mesh 而非另择子列地趋于唯一非零温和随机场，全部 Schwartz 混合矩，同一场的非 Gaussian 性、规定的规范二点／分离点光滑核、OS／欧氏与反射正性／聚类，以及完整允许 Möbius／SCT 协变。各报告均声明原目标 OPEN。

以下有些量在全部实 R 上已构造或有界，有些只在指定 SQ/H 上且条件于 δ_R→0；不能据前者声称纯幂幅度或唯一场已证，也不能据后者声称存在该 Gaussianizing 分支。固定有限图族的正时间预算不是临界格点证明。

## 3. 3.3.1 P34：原 NS 整个 T 上的双回答信息预算

报告 `output/ns-two-answer-information-budget-2026-10-09.md`（本次缓存 `batch29-frontier-331.md`）称 TB 全文及完整非作者审查通过；本次只读取报告，不追加 TB 数学审票。

这是一个应更新为“已付”的全历史子类。保持原 NS 的 P、proper 第一色有限测度 N1、完整 Gaussian 四标记、原 target prior，以及普通完成／预分离共同停时 T。写

\[
R_k=g_{H_k}(S_{1,k}\triangle xy)/(G_0(x,y)g_{H_k}(S_{1,k})),\qquad
\Gamma=(N_1)_{\rm initial},\quad\Gamma(1)=3-2\delta\le3.
\]

在读答案前，只选择对每个可行第一色回答 η 都有实际下一步删边图 `D=H−e` 上 `g_D(S△η∂e)≥ε` 的查询。对初始标记事件 A，报告给出

\[
E_P1_A\sum_{k<T}R_k1_{\rm selected}
d_{\rm Ber}(\widehat p_k\Vert p_k)
\le\Gamma(A)[1+2\log(1/\varepsilon)].
\]

该确定性 ε 支付不要求 H、collapse、covariance guard 或 likelihood cap，也不要求有限查询数期望；机制是既有 TP 凸势在两个 post-density 均不超过 ε⁻² 时精确等于一步 KL 漂移。不能再写“原整个 T 上所有 source-information 都尚无预算”。其原单独来源归属仍是 TP，不另认领新的基础熵定理。

`ε_R=exp(−sqrt(log(1/δ_R)))` 给次对数支出，必须明确 δ_R→0。图证书需在 D 中有原源 joining witness 与端点实际保留路径，长度和≤B_R，则预算≤Γ(A)[1+2B_R log(1/t)]；在 H 中使用尚未删掉的查询边、使用已删路径、或只证一个可行回答，均不足。

与 P33 原同一 CR/IP-H 族合并后，必要成本仍至少 `θ n_A log(1/δ_R)−o(log(1/δ_R))`；剩余非零查询同时具有低原始 G0、低当前 shifted-source correlation，以及“存在一个可行回答的原 post-source 很小”。最后条件不是实际读到的回答必坏，也没有坏回答概率下界。这里没有补集累计上界或正幅度结论。

## 4. 3.3.3 CP/KR/CO：完整参考占据已付，逆折扣仍未付

报告 `output/continuation-core-occupation-2026-10-09.md`（缓存 `batch29-frontier-333-core.md`）覆盖三篇已独审主稿。保留原 P 的生成/目标双 π，真正移源 Q 的四标记密度 `w_aw_bw_xw_y g_G(ab△xy)/(cV²)`，并在两律运行同一原 nominal 策略；第二残余源按读到的答案更新，不能逐步重置真空。未答分离边不读，其他触发退出的允许末次答案完整计费。

CP 在目标保留核心上只累计内部非桥费用 C^B，得原 P、Q 上的超鞅

\[
L=e^{-C^B}/s,\qquad L'=cb_0e^{-C^B}/s',\qquad ZL'=L.
\]

初始共同质量 α_B≤α=W²/V；初始核心取整图时相等。外部查询保持原核，两色答案依赖的 erasure 因子作为回答后 killing 保留。目标依赖的 source-square 原预算为 `E_QΣ s_k²|q_k−p_k|≤l/c≤δ/c`。有限 cactus 校准只排除以最终核心决定旧全局补偿的逐路径捷径，不是临界平均反例。

KR 以完整原第二真空奇偶场 ζ2 和独立 uniforms 构造 `ω=ζ2∪{U_e≤t}`，其为物理自由 FK，`p=2t/(1+t)`；真正 killed 参考 law 的存活起点在 a/b 簇。对确定性 f≥0，

\[
E_Q\sum_{k<T}K'_kf(z_k)
\le\frac{2\Delta W}{V}\sum_zf(z)F_z,\qquad
E_Q\sum_{k<T}K'_kw(z_k)\le2\Delta W.
\]

立方格为12W，晚时钟尾为

\[
4\Delta W(1-2u)^{-3/2}
\exp[-uL^2/(4\Delta^2V)],\quad0<u<1/2.
\]

尾尺度是√V，不是固定倍数 λ_R 自动消失。旧确定性全寿命界已有 ΔαW，不能说以前没有任何全寿命界。

CO 通过实际已读、当时为内部且至少一色正的边，认证附件连接点已连到 a/b，才允许擦除；无 target 且桥断开的整块另行删除。该可实施规则才使 CP 的真实外部核与 FK 支配相容。于是完整内部时钟上有相同2ΔW占据和尾，并得

\[
E_Q\sum_{k<\sigma,\rm nb}
(w(z_k)e^{-C_k^B})^{2/3}|q_k-p_k|
\le(l/c)^{1/3}(2\Delta MW)^{2/3}
\]

在查询前 Z<M 的同一记录上成立。无需预先确定性总时钟预算，但认证规则不能推广到任意 CP erasure，内部时钟不能替换成外部加内部总时钟，`e^{-2C^B/3}` 不能删去。逆 tilt `Z e^{C^B}s`、无权原费用及足够小 KL 率仍未付。

## 5. 3.3.3 TSD：TIP 自己法则上的长源与高系数定位

报告 `output/continuation-tip-source-distance-2026-10-09.md`（缓存 `batch29-frontier-333-tip.md`）采用 TSD 及完整独审。其策略是已经构造的 TIP，不是原 NS 任意源策略。TIP 的查询分量中 nominal 第一源为空或一对 `{u,z}`，距离 d_src 是当前删去过去边、尚未删下一边的整分量图距；不等于欧氏距离、下一边 detour、shifted-source 距离或 P34 的 post-answer 证书。

保留原 TPC crossing 观察、`dQ^ν/dP^ν=R_ν/c`、条件初始标记 likelihood `R_ν/ξ`。整分量 branch ratio恰为1，实际 source-square 与 joining给

\[
cE_Q\sum_{k<\nu}I_ks_k^2|q_k-p_k|\le l\le\delta,
\quad s_k\ge t^{d_k^{\rm src}}.
\]

真实 KL 系数 `α_k=min{2ℓ_k log(1/t), C(p_k)}`。短源且低系数类的完整KL≤`K t^{-2L}l/c`。取Λ=δ⁻θ、K=δ⁻(1−θ)、L=floor(a log(1/δ))，`0<a<θ/[2log(1/t)]`、0<θ,ρ<1，该费用在明确 δ→0 分支趋零。

同一 H/SQ、原 retained crossing 与初始正质量条件下，长源与高系数 tail 的总费用至少 `(2θη_A/3)log(1/δ)−O(1)`。long canonical进一步由`Kt⁻²l/c`支付，故必要对数费用留在长源真实 core加完整高系数tail。高系数蕴含长detour和极偏Bernoulli，但不是概率或占据上界。报告允许扩展值，并未构造实际 guarded TIP 无限熵例子；GI兼容作者推导尚未作为另一个完整独审定理采用。P34的NS全T结论不能只改策略名字移入TIP。

## 6. 3.3.3 PAT 与 DP：后验张量／平面商的两个不同进展

PAT 报告 `output/continuation-all-strength-posterior-tensor-2026-10-09.md`（缓存 `batch29-frontier-333-strength.md`）给同一真实单副本 Gaussian 输出下有序三指标四阶张量：对全部实R、所有确定性有限I和有限t≥0，`Q4(t;I)≤864`。同一指定SQ且假设δ_R→0时，对每个固定有限T，`sup_{0≤t≤T,I finite}Q4→0`。完整bulk另有

\[
Q_4^{\rm all}(t)\le864\lambda W/[V(t+1/2)],
\]

结合该SQ的λW/V有界得完整记录所有有限强度一致趋零；任意部分窗口不继承全强度结论，没有t=∞实验。

真实反向核曲率、三次Poincaré的Appell张量和PM的源校准是明确机制。关键移源逼近是先固定n、T、h沿R极限，再增n；不能令源包络B_n随R增长后套固定包络UT。完整张量强收敛与任意固定有限强度预算已付，初始J3的线性相对预算、一般hard-pin/适应性观察和原current费用仍未付。报告明确PM校准归属，不称其为新发现。

DP 报告 `output/continuation-degree-sensitive-plane-budget-2026-10-09.md`（缓存 `batch29-frontier-333-plane.md`）研究原完整物理平面商，独立高度元数据，任意有限有序高度允许重复和无统一界；空间只在指定SQ列表。写L_R=λ_R/R^{3/2}、ℓ_R=log(2+L_R)、S2=Σα_j²、q_R=S2/(√R L_R)、x_R=S2²ℓ_R/L_R⁴。在单独门槛q_R≤q0下，

\[
\mathcal J_o\le A_1(S_2/R^2)e^{A_0x_R},\qquad
\mathcal J_e\le q_R A_1(S_2/R^2)e^{A_0x_R}.
\]

`x_R=o(log R)`给扩大后的严格预算`S2=o(L_R²sqrt(logR/ℓ_R))`及`R^{-1+o(1)}`，完整报告还给固定斜率和临界对数端点。逆归一化矩可增长而商误差仍趋零。展示上界的渐近充要条件不是实际模型的失败反例；条件示例L_R渐近未被证为物理事实。指定源标签不自动是signX，未支付raw even Hessian、WA0或去掉全部观察权重，也未证明任意Gaussianizing坏子列与SQ交会。

## 7. 3.3.5 batch26/27：有限星图相对预算与原格点移动源补全

batch26（缓存 `batch29-frontier-335-26.md`）报告 ST/SW 两篇已独审定理：任意有限零场铁磁星图，非负完整线性源，任意有限非负观测速率包括中心，所有有序／重复指标的完整张量满足对每个实外场

\[
\mathcal T_q(h)\le4024\mathcal T_q(0),\qquad
Q_4(u)\le4024J_3\quad(0\le u<\infty).
\]

只观测共同叶率的ST保留较小1030，不能用于任意率／中心观测。完整张量支付可与单条目比值发散并存。源适配和ρ≤1用于后续PM/PP转换，不是SW场逐点预算前提。报告中适配有限星图的响应推论为`4024 e^{T²/2}(1−T)⁻² J3,I`，或PP的`4024(1−T)⁻³J3,I`，均0<T<1且用原V。没有一般树、有环图、signed源或三维原格点推广。两篇作者稿的六处编码修复和独审范围按报告明示历史处理；本次未自行重放。

batch27（缓存 `batch29-frontier-335-27.md`）回到原无限自由格点、原完整Gaussian源和速率，以CM证明每固定实R的完整移动源累计张量真实存在、沿任意确定性观测穷尽唯一，误差在0<T≤1一致。源仍完整；只截观察，不截自旋区域、不重算λ或V。报告给

\[
N_R(T)/(T^3V_R)\le e^{T²/2}(1-T)^{-2}\overline Q_{4,R}^{\rm all}(T),
\quad0<T<1,
\]

固定源PP/PFT转换系数为`(1−t)⁻³`。完整对象存在与误差可到端点1，响应分母不能扩到端点。

单个重复000项给`J3≥2/(3λV)≥2/(3W³)>0`，只是固定R相对归一化，不是统一Binder幅度。归一化平方根窗口误差≤`83 W⁴ sqrt(W_tail)`；显式cube半宽

\[
L(R,\eta)=\left\lceil2R\sqrt{27\log(2+R)+2\log(C_*/\eta)}\right\rceil
\]

（报告定义C_*，0<η≤1）使误差≤η。完整预算`≤CτJ3`与这些指定`Oη(Rsqrt(logR))`cube的对应一致预算等价，常数双向变换`C↦(sqrt C+η)²`。**预算本身大小仍未证**；固定源的该等价也不推出PF18对所有任意有限窗口的更强量词。PFT的26/75条件矩补全保持同行先行归属。

## 8. 对本 unit B29 的直接影响及采用深度

这些报告扩大了已付前沿，B29不应继续泛称“没有原全T的任何KL子类预算”“没有完整参考占据”“没有完整后验张量／完整移动源对象”或“只有小强度张量消失”。相反必须留下它们各自的条件、策略、折扣、源、观察集和尺度。

本次报告层阅读没有发现要求更改已冻结DRC v2/HSA数学声明的冲突。P34的阈值是**实际D上两种可行原post-source**，HSA的χ是**删边前C上目标依赖辅助命中子源W**，两者无已证自动包含关系。CP/KR/CO的参考占据包含逆补偿问题，不能直接成为HSA弱锚逆矩支付，也不能直接闭合JPA20的原联合幅度。TIP源对不变量不移植到原NS；PAT/CM的单副本观测不替代两流native成本。HS/JPA、DRC/HSA的原同H量词和任意坏尺度交会缺口因此继续保留。

七份正文中“完整独审PASS”“执行次数”“发布回读”的叙述在此均只是所读报告的已记录事实，不转成response亲自读了其链接主稿、亲自审完其祖先或亲自执行检查。七报告链接的底层proof/review、外部primary、数学checker均未在本轮采用。此前本unit已经实际完整读取或审查的旧稿保留其原范围，本文件不复制增加审票。

执行记录：一次树/路径导航；七次GitHub只读blob取回（一个先取，余六个并行）；每份正文完整读取；新cache写入和Python身份／完整树比较均经`uv run --no-project python`执行。所有身份脚本成功，未发生数学数值、符号、枚举、模拟或旧helper执行。所有写入仅新的scratch缓存、此memo与来源ledger；没有改动repo、其他unit、旧冻结主稿或审稿，没有发布。结论：前沿已推进，但固定正非Gaussian幅度、纯幂全实mesh唯一场与完整Möbius/SCT原目标依旧未解。
