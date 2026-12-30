# C4D v2 实际数学作者对完整审票的接收

Ising 3.3.9；2026-10-12 UTC。实际数学作者和接收人：/root（Lacia）；指定完整审者：/root/repeated_sector_bounds。

## 1. 实际全文接收与结论

我已亲自阅读最终审票的全部 **380 LF**，以 LF1–190、LF191–380 两次未截断返回完成，实际完整阅读不晚于 **2026-10-12 14:17:02 UTC**。这不是根据审者的状态消息或摘要作接收。我逐项对照 C4D1–26、全部未编号推导、来源、版本与角色说明，**接受这张完整非作者、非盲 PASS：v2 当前零必改数学、零未解决 blocker，接收阶段零正文修补。** 无异议、无保留修补要求。

本接收不构成另一张独审票；作者自读、root 对其他稿的审查、旧来源的完整票和本批综合阅读都不增加 C4D 的票数。主稿与 freeze 的预审历史状态不倒写。采用状态由本最终审票和真实作者接收承接。

## 2. 精确绑定与必须保留的 v1 历史

接收时我直接重算以下五件的 bytes、LF/CR、SHA256 与 Git blob，均符合各原对象。另按 v2 freeze 的记录重算全部 13 件来源，全部匹配。哈希核验只证明字节一致，不把这些来源自动记成今天重新全文阅读。

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| [v2 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-current-fourth-moment-and-deletion-square-v2.md) | 22,823 / 373 / 0 | 17abce070fa78c515063739a5ffb2ba55c9bd5695f2c2faa3fd61e219b19701f | e62b83ade1ab2e403894fc1f5cbbf1f2c6847295 |
| [v2 作者 freeze](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/critical-current-fourth-moment-and-deletion-square-v2-author-freeze.json) | 15,309 / 250 / 0 | e4a79ca1deaccd184c8ae49665b588233995ebad2e5222742e8bda5e967fc09e | a27796ae2f7b09ee5095a417ef7064b8bd7b5de1 |
| [最终 v2 完整审票](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/critical-current-fourth-moment-and-deletion-square-v2-review.md) | 36,516 / 380 / 0 | 9c7b4d0940faa8a6f05374e671c44b1e004c9bdc05478a6357f8cb29a18bc2fd | 652818751372981550bba03d2ae2a65c28aabdc4 |
| [保留的 v1 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/critical-current-fourth-moment-and-deletion-square.md) | 22,284 / 371 / 0 | 1d0daaa4448ae93b8c34b69c6f09f8187f1b87082da07dc17b77392e8dc72bcc | 32e54f4c758b0386e004974fca0177c3734c3148 |
| [保留的 v1 freeze](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/input/critical-current-fourth-moment-and-deletion-square-author-freeze.json) | 13,234 / 221 / 0 | eadc549fee5b998348e53cbb89c755f01451ebf889b895da4b33813bc0545afa | f0144271e7838fbafa962693689d02094545c770 |

必须明确：v1 冻结后，我在重新读 OGM3 的原 Gram 定义时自行发现，未付范围段把 Gram 权写成了 g²/T0。这是错误记号，不是可以忽略的另一种约定。原定义为
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\mathrm{HS}},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
我在审者给出最终票之前主动通报并另存完整 v2。审者没有提供我的修正文字。v2 新增版本经过并改正该范围段，C4D1–26 的数学与证明未变，31 个 display 数学块逐字相同；审者对完整 v2 重新审查。

因此正确历史是：**一次作者在冻结后的记号自纠；保留 v1 两件；v1 零完整 PASS；v2 一张完整 PASS；实际接收 v2。** 不能写成 v1 原样无修补通过，也不能把 v2 的完整审查缩记为补丁审查。将来发布时四件 v2 链和两件 v1 历史都应保留各自确切身份。

## 3. 各项数学及原法合同的实际接收

| 条目 | 实际接受的内容及边界 |
|---|---|
| C4D1–3 | 固定原三维临界自由态；完整未再缩放 Gaussian，lambda_R=(G_c*w_R)(0)，q_R=w_R/lambda_R；原 sourced-plus-vacuum 根律与有序 pair 混合；真实自由补域协方差和删除坐标零延拓。所有物理重复 marks、正偶电流与完整整数记录保留。B 只有条目非负，不宣称 PSD。 |
| C4D4 | 原每个根及原 pair 的 E M⁴<=224、E tau²<=124/3。前者是非负四次方上界；后者由共同预算的 248/6 得到，不能错写为224/6。 |
| C4D5–7 | 有限外盒只限制源和率，率分母仍用原无限 lambda_R；有限概率则用真实有限 F_(R,H)、V_(R,H)。严格正有限 Gaussian 给正权 Schur；适配和谱合同逐项成立。使用已闭合 QFM26/28 与先行 RP 的一次迹恒等式，保留 theta_1、theta_3。 |
| C4D8–10 | 对每个固定有限记录 C，真实全域与固定洞自由耗尽给条目收敛，q_iq_j 可和给 HS 收敛；A 的算子范数、f/v 的 l² 和正 F_k 同时收敛。完整记录 TV 与随盒改变的被积函数分开控制，先固定 R,k，不宣称 sup_C 或 sup_R 的外盒一致性。 |
| C4D11 | 对实际无限原根律传递全部强预算。E[M⁴+6(tau−2)²]<=200 theta_3+24；E[M⁴+6tau²+24M²]<=200 theta_3+48 theta_1；E[M²+tau]=2 theta_1。 |
| C4D12–13 | 原 pair 权 rho_R(k)=w_R(k)F_R(k)/V_R，不是 Pi0。正混合给 psi_r=f^T A^r f/V_R，0<=psi_r<=1；同三行预算只把 theta_r 替为 psi_r。保留原 V_R，无额外端点、重复标签或外盒因子。 |
| C4D14 | 原 pair 删除均值 E B_ij=−kappa_4(X_w,X_w,s_i,s_j)/(2V_R)<=f_i f_j/V_R，含重复指标。身份归属已有 NW18/GE2；本应用核对实际无限实现。GKS 给其上界，并不单独创造该 current 身份。 |
| C4D15–18 | tau_out=||B−P_(MR)BP_(MR)||²_HS 是至少一个观察坐标在外的费用，和分量自身逃逸不同。逐项 B²<=AB、旧 pair 均值、Af<=f 给 E tau_out<=2lambda_R W_out/V_R；Gaussian cosh 下界 V_R>=lambda_R sum w_R² 给全实尺度 Ce^(−M²/4)。不宣称远根的一致空间逃逸。 |
| C4D19 | 1<=p<2 的 L¹–L² 插值给原 pair E tau_out^p<=(Ce^(−M²/4))^(2−p)(124/3)^(p−1)。p=2 只有统一界，既不由此推出其空间趋零，也不推出 tau² 的 UI。 |
| C4D20 | 同一完整记录的 native S、第一色正分量 T、两色并集 C 满足 S⊂T⊂C，质量用同一个 q_R。对 p<4 的原质量尾为224 K^(p−4)，三阶为224/K。3<=p<=4 的14^(4−p)224^(p−3) 插值保留已有三矩常数信用。 |
| C4D21 | 仅在原 pair 法上合用旧 CT 逃逸和四矩，得到224^(p/4)(C_CT/M)^(1−p/4)。平方空间误差为O(M^(−1/2))、三阶为O(M^(−1/4))。有限逃逸原本带V_(R,H)/V_R，须先正确过限，不是每个外盒归一化概率的无条件同常数界。 |
| C4D22–24 | 三种原正分量测度仍在同一实验中。截断混合积用逐项替换，保留次数m因子。任何已经取得的 joint narrow 极限下，m<=3 的混合有界连续测试积有L^(4/m)一致控制，故可传矩。vague 情形须结合连续紧支撑 cutoff 与已有质量/空间 tightness。无全实尺度唯一性或原 spin 场替代。 |
| C4D25–26 | 同一样本中2sqrt(6) M²tau<=M⁴+6tau²，故E M²tau<=124/sqrt(6)。a+2b<=4 的 E M^a tau^b<=224^(a/4)(124/3)^(b/2) 为原 raw-law Hölder；严格内部有某r>1矩而UI，边界只给期望上界。 |

我接受审票对未编号推导的完整核查。特别是有限正权 Schur 只在本稿严格正限制源下使用，不能升级成所有 source-free 观察分量上的适配必然给谱界。无限 B 核的共同主控只在固定 R 可和；R 变化时它可以增长。由有限 QFM 的无尺度常数先得到每个 R 的真实无限结论，之后才取所有 R 的上确界。

随外盒的期望分解使用
\[
 \left|\int g_H\,dQ_H-\int g\,dQ\right|
 \le2\|g_H\|_\infty d_{\mathrm{TV}}(Q_H,Q)
     +\int|g_H-g|\,dQ .
\]
我接受审票指出的一般 TV 原理已有 ID9 先行归属；本稿具体新工作是证明这里的无限观察 HS 核满足所需逐记录收敛及固定尺度共同界。完整分量整数记录 TV 不是两个整幅无限 current 配置空间的 TV，也不把有限律当成无限律的盒内条件法。

我接受审票对 Gaussian 观察尾的区分：一个局域 C 仍可影响远处补域协方差，故 tau_out 不等于带分量逃逸 indicator 的 tau。所有有序坐标和对角项都在其非负和内；union bound 的2允许两坐标皆在外时重复上计。没有为去掉远观察坐标而改变原实验的率。

对于已有极限的三阶混合矩，我接受真正的 L^(4/m) UI 证明与连续 cutoff 条件。四矩有界只给极限四矩至多224，不能冒充第四矩期望收敛。得到的是原正分量测度的条件过限结论；原 Ising 有符号分布场和全部 Schwartz 混合矩仍是另一个目标。

## 4. 先行成果、实际阅读和形成角色

我接受审者的来源账，但其个人读取不复制成我的新读取。原作者的真实读深仍是 v2 freeze：QFM四件、CTP四件、FE/ID与GE主稿的实际完整阅读；CT只在已读LF1–145中采用CT1–9；OGM完整旧链的前轮阅读与本次原Gram段重读。未读的GE独审/NW两件、各来源更深祖先，不因本次接收变成我的全文审查。

QFM 的有限第四质量矩、删除平方共同预算、重复钉点收缩来自 /root/source_split_review。root 对 QFM 是冻结后的完整非作者审者；该身份不能把 QFM 的数学发明权转给我。CTP是我先前的已闭合三矩过限稿，本次确实把同法用途推进到三阶UI与观察坐标尾。FE/ID 的原记录构造、有限洞与可和源 passage，CT 的 all-real escape 与 Gaussian 界，GE2/NW18 的原 pair 均值均保留先行归属。

GE 在其明确 Gaussian/SQ、有限外盒和观察窗口顺序下已有更强静态高矩、指数尾及相关UI。这些不是未付事项，也不是本稿的新发现。C4D 全实尺度估计使用较少的尺度条件，未把 GE 的 SQ envelope 偷换成无条件全实输入。一般高阶 CJN 单调性、正时间响应或上游整篇原始文献的新全文独审不在本应用前提中。

本稿新增解析推导由我形成。审者 /root/repeated_sector_bounds 在冻结前没有打开C4D或提供证明步骤；其旧OGM作者身份已披露。其另件TCP由他形成而由我作冻结后完整审查，这是团队内真实交叉角色，不能描述成彼此完全没有历史关联。TCP和NMT不是C4D前提，C4D的接收也不给它们额外票。

## 5. 随采用保留的未付事项

原有限接口的Pi0权只有一次Gram内积g。即使原Q根律或pair律的absolute tails已经趋零，若T0同时趋零，也没有由此支付相对T0的原张量截断。两删域密度、同一实际输出的P^(−3)、moving covariance与mean-inside-square配置均未因静态四矩自动受控。

本稿不新增一般无限Pi0的正归一化或正时间构造，不给任意实际观测t的统一likelihood预算，不给原native能量的随机|S|^(−2)短程费用，不给固定正原spin第四振幅。GE已付的限定静态合同继续有效，但其条件不可删除。

原始问题仍为OPEN：固定c>0与Delta_sigma∈(1/2,1)的纯幂归一化、全部实mesh无子列的唯一非Gaussian场、全部实Schwartz混合矩、完整OS/cluster、分离核光滑性、原二点规范化以及完整有限定义域Möbius/SCT协变。原全Gaussian探针没有把原任务缩成只考察一个测试函数。

## 6. 文件保护与接收完成程序

本次接收只创建这一件新scratch文稿。C4D两版主稿和freeze、最终审票、13来源及其他冻结件不改；不改peer units、共享文件、own snapshot或remote，没有论坛操作。数学核查为全文阅读与解析对照；Python只以uv run --no-project python做文本及bytes/LF/CR/SHA256/Git身份核验，没有运行数学模拟、枚举、CAS或旧checker。

生成本文件后，我实际完整回读其最终全部文字，再给出确切身份；该完成事实由后继交接或本批来源记录记载，不在冻结文件中追加自指哈希。将来如改模型、率、量词、主稿数学或费用范围，必须另作对应审查，不能自动沿用这张绑定v2的完整票。
