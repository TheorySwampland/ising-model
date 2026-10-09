# 第44批：原共同损失的无 H 绝对 Gaussian 时钟

Ising 3.3.4。本报告采用已冻结 AC v2 及其一份完整非作者审查。Response负责中文转录，root在实际读取主稿、审稿、来源及草稿后接入本批来源核验、固定远端intake和已完成B43发布记录；整合不新增数学审查票。原作者、审者及来源准备的pending/null保留原字节，实际采用和当前匹配另行记录。发布父、条件更新及完整raw读回只在实际完成后记录。

本批已付的是：在原完整 Gaussian、原 P 完成法则及原共同损失下，每个固定绝对时钟窗口的费用沿所有实 R→∞ 趋零，不再需要旧 EC 输入的 H/IP-H 或 deficit-collapse 条件；还能覆盖比 SSW 已选定慢查询窗更慢的确定性时钟。尚未支付指定的 Lλ_R 早窗，也未闭合原始问题。

采用主稿：[AC v2](../work/unconditional-absolute-clock-completion-v2-batch44.md)；完整非作者审查：[AC 审稿](../work/review-unconditional-absolute-clock-completion-batch44.md)。两者及全部作者版本、来源和冻结记录按原字节装配；[来源索引](../input/batch44-source.json)列正式路径、五字段身份及实际读取范围。

## 1. 原始目标保持完整

原题固定最近邻、单位耦合、零外场的三维临界自由 Ising 无限体积态。须证明存在 Δσ∈(1/2,1) 和 c*>0，使
\[
\Phi_a(f)=c_*a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
在 a↓0 全网格尺度、不抽子列地于实温和分布空间 S′(R³) 收敛；对每个 n≥1 及全部实 Schwartz 测试函数，所有混合矩均收敛且极限有限。极限须满足标量 Osterwalder–Schrader 正则性、欧氏不变性、对称性、反射正性和 clustering，并至少有一个非 Gaussian 测试场。

此外，非对角 n 点函数须光滑，二点函数规范为 |x−y|^(−2Δσ)，并对 R³∪{∞} 的每个 Möbius 变换 g，在输入各点互异有限、各输出也有限的精确域满足各点 Ω_g^(−Δσ) 权重的协变关系；这包括特殊共形变换。本文的有限初始质量 c_R 与题目归一常数 c* 无关。本批没有证明这些存在性与一致性义务，原题状态仍为 OPEN。

## 2. 原 P、未归一 Γ 与完成损失

对每个固定实 R≥1，在上述已构造的平移不变临界自由态中取
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
X_R=\sum_z w_R(z)\sigma_z,\quad V_R=E X_R^2,\quad
\pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R}.
\tag{B44.1}
\]
P 的四个有序物理标记服从 π_R⊗π_R；实际两电流的源为 (a△b,∅)。它采用由这些源初始化的原确定性 nominal 两色政策。T 是原消源或目标首分离答案揭示前的停时；ν≤T 是原 CR 细化，并保留原定义实际允许的 crossing answer。这里只覆盖既有契约允许的确定性 cap/guard schedules，不能任加一个未来条件化停止规则。

令 g(abxy) 表示按物理重复次数消去后的四源相关，则
\[
\xi_R=\frac{g(abxy)}{G(a,b)G(x,y)},\qquad
\Gamma_R=\xi_R(\pi_R\otimes\pi_R),\qquad
\Gamma_R(1)=c_R=\frac{E X_R^4}{V_R^2}\le3.
\tag{B44.2}
\]
Γ_R 是有限初始标记测度，绝非已除以 c_R 的 proper 四源先验；下文没有用 proper Q 替换原 P。所有物理重复标记均保留，只在源边界作对称差。全晶格正耦合使所用有限源相关为正；不能据此声称任意断开有限图上的所有源比都有定义。

对原允许的初始标记事件 A，共同存活密度 L 从 L_0=1_Aξ_R 出发，在 ν 后冻结。实际非负损失及其预测补偿为
\[
d_k=1_{\{k<\nu\}}(L_k-L_{k+1})\ge0,\qquad
\sum_kd_k\le1_A\xi_R,\qquad
E_P[d_k\mid\mathcal F_k]
=1_{\{k<\nu\}}L_k\operatorname{TV}(p_k,q_k).
\tag{B44.3}
\]
这个条件期望恒等式不是逐路径替换。若使用停止后延拓的 likelihood 上界，索引须为 k∧ν；旧 LC/EC 已修复的停时域错误没有在本批重新引入。

## 3. 已有 SSW 输入及其真实定量范围

peer 3.3.3 的 SSW14–17 已证明，原无权共同损失
\[
\mathfrak D_{\rm all}^R\{k<m\}
:=E_P\sum_{k<m}d_k\big|_{A={\rm all}}\longrightarrow0
\quad\text{对每个固定整数 }m\ge1
\tag{B44.4}
\]
沿全部实 R→∞ 成立。它是完整原共同损失的结论，不仅是一个特殊 χ 加权项。它同时控制 A 限制及原完成记录上任意 0≤b_k≤1 的费用；未来可测 b_k 必须先用逐路径非负性去掉，然后才能作预测补偿。统一性仅在该来源允许的确定性 schedules 内。

SSW 还选出一个确定性整数 m_R，最终满足
\[
m_R\longrightarrow\infty,\qquad m_R\le\sqrt R,\qquad
\mathfrak D_{\rm all}^R\{k<m_R\}\le\frac1{m_R}.
\tag{B44.5}
\]
这是按全实尺度阈值选出的同一个窗，无已知增长率，不是任意指定的增长窗。有限初段可取 m_R=0，该处不写 1/m_R。SSW 的局部 current、碰撞和临界易感性前提保留原主稿及完整审稿的采用边界，AC 不另认领它们的证明或 primary 阅读。B44.4–5 不要求 H/IP-H、δ 坍缩或正捕获假设。

## 4. 从 SFC 上边际得到原生成标记的统一尾

取 C_j=j+[−1/2,1/2)^3，f(u)=exp(−|u|²/2)，整数 M≥1，并记
\[
a_j=\sup_{u\in C_j}f(u),\qquad
\tau_M=e^{3/2}\sum_{|j|_\infty\ge M}a_j\downarrow0,\qquad
Y_{R,M}=\sum_{|z|_\infty>MR}w_R(z)\sigma_z.
\tag{B44.6}
\]
这里尾块指标是 ≥M，不偷换为另一来源使用的 >M。SFC5–9 的全晶格上自旋边际估计给出
\[
\|Y_{R,M}\|_2\le\tau_M\sqrt{V_R},\qquad
\pi_R\{|a|_\infty>MR\}
=\frac{E[Y_{R,M}X_R]}{V_R}\le\tau_M
\quad(R\ge1).
\tag{B44.7}
\]
确切常数来自取 Rj 的最近整数点 q：块内 |z−q|₂≤√3R，块指示函数≤e^(3/2)w_R(z−q)。用非负两点函数、整数平移不变性和 Minkowski；先有限块，再由可和块范数取 L² 极限。该步骤只用 SFC 的上边际，不需要 fresh-spin 删除核、Q 平均、相关衰减率或 H 包络。

四点配对不等式把 Γ_R 支配于 ab|xy、ax|by、ay|bx 三种独立 pair 概率之和。每种配对里，任一命名生成标签 a 或 b 均有相同的单端点边际，故
\[
\Gamma_R\{\max(|a|_\infty,|b|_\infty)>MR\}
\le6\tau_M.
\tag{B44.8}
\]
此处不除 c_R，不假设 Γ_R 的四端点独立，也不要求目标标记的宏观紧致限制。物理重复标签同样包括在配对不等式内。这是对全部实 R≥1 的原标记尾界。

## 5. 真正 pre-answer clock 的绝对窗口付款

令 z_j 为实际查询原点，定义
\[
\mathcal A_k=\sum_{j<k,\ j<T}w_R(z_j),\qquad
I_R(h;b)=E_P\sum_k d_kb_k1_{\{\mathcal A_k\le h\}},
\quad h\ge0,\quad0\le b_k\le1.
\tag{B44.9}
\]
b_k 可读原 P 完成记录的未来部分，包括原 GN/CE 的 χ 特例；其辅助电流法则、源分母及完成规则没有被删掉或改动。这里只按 b_k≤1 付款。

固定整数 M,m≥1，R≥m。在两生成根均处于 MR 立方体时，前 m 个实际已回答查询的原点均处于 (M+1)R 立方体：初始 nominal 荷在 a,b，后续新荷只能出现在已查询边的端点，距离每答至多增一。该归纳保留两色 nominal 集合，也容许偶数答案。因此
\[
w_R(z_j)\ge\alpha_M:=e^{-3(M+1)^2/2}
\quad\text{对这些前 }m\text{ 个实际答案}.
\tag{B44.10}
\]
若 k≥m 且 d_k 非零，则 k<ν≤T，其前 m 答确已存在，故 A_k≥mα_M。早窗包含等号，所以排除它需要严格的 mα_M>h。好根事件只剩 k<m；坏根事件用一次总损失上界，不再乘查询次数。由此得到
\[
\boxed{I_R(h;b)\le
\mathfrak D_{\rm all}^R\{k<m\}+6\tau_M,
\quad R\ge m,\quad m\alpha_M>h.}
\tag{B44.11}
\]
先固定 M，再选整数 m>h/α_M，令全部实 R→∞，最后 M→∞，得到
\[
\boxed{I_R(h;b)\longrightarrow0
\quad\text{对每个固定 }0\le h<\infty.}
\tag{B44.12}
\]
此处无 H/IP-H 或 deficit-collapse 条件。已冻结 EC 的旧 FW 条件结论仍照其历史范围保留；本批是采用新 SSW 输入后消去那些额外条件，不倒写旧稿为更强证明。

## 6. 特定慢窗以下的增长 clock

保留 B44.5 的原确定性 m_R。对确定性 h_R≥0，若 h_R/m_R→0，则 q_R=m_R/(h_R+1)→∞。最终可取
\[
M_R=\left\lfloor\sqrt{\log q_R/3}\right\rfloor-1\longrightarrow\infty,
\quad
m_R\alpha_{M_R}\ge\sqrt{m_R(h_R+1)}>h_R,
\]
且最终 R≥m_R、M_R≥1。于是
\[
\boxed{I_R(h_R;b)\le\frac1{m_R}+6\tau_{M_R}\longrightarrow0.}
\tag{B44.13}
\]
floor、严格不等式及初段 m_R=0 的排除均保留；没有把全实尺度断言改成有利子列。本批采用的定性 SSW 结论没有给出 m_R 的定量下界，故不能据此支付指定 h_R=Lλ_R，其中原定义始终是 λ_R=E[X_Rσ_0]；条件 h_R=o(m_R) 也不是更大窗必然失败的必要性结论。

## 7. 限序、角色、版本及仍未付项

所有估计先在每个固定 R 的临界全晶格自由态和完整可和 Gaussian 源中成立。SSW 自身的固定有限源/窗口及临界自由盒过限按已审接口采用；新增分块计算在已经平移不变的全态中进行。正标记和以 Tonelli 在固定 R 恢复，spin 尾以可和系数和 L² 极限识别，不能将 R→∞ 与一个未证明的增长删域极限交换。总初始损失质量≤c_R≤3，无需 ET 有限。

重复标记不删除：a=b 时没有 nominal trace，x=y 时源核相同、共同损失为零；空 A 费用为零，不作条件概率归一。强制支持答案可增加时钟但不产生损失。一般有限断开图的不可行源不在全晶格源比正性论断内。

native 独立形成 AC；root 本轮提出源范围/时钟问题和 scope，没有新 AC 推导公式的作者声明。root/native 的早先 SFC 形成贡献另行保留。response 在作者冻结后才接触 AC 证明，完成唯一新非作者审查；此前 SFC、EC、LC 的审者身份不构成新增祖先票。SSW 的 TGT 作者及 NI 完整审查归属原样保留，各 unit 不因编号改变地位。

AC v1 LF121 曾将同名 λ_R 误定义为 V_R/Σw_R。审者提出一项必要的源/记号范围修订，作者仅替换该定义为 E[X_Rσ_0]，保留 v1 三件和 v2 四件及完整可逆记录。AC1–15 和其余主稿字节未变。最终结论是 PASS-v2，必修 1、已解决 1、未决 0；同一继续完整审查票 1，额外版本票及祖先新票均为 0。这不是纯排版修订，也不是 v1 零修订通过。

本批仍未给出 Lλ_R 早窗、源逆量/外部与历史乘积、完整响应费用、正捕获或坏 δ 序列与 H 族的交会合同。正响应可能位于这些绝对早窗之后。没有产生尺度一致正非 Gaussian 幅度、固定纯幂规范、全网格 field/moment 极限、完整 OS 联合条件或 Möbius/SCT 协变证明，原题仍 OPEN。

Response的原草稿仅作已审证明转录，在其起草阶段未写仓库、未改冻结件，未增加数学票。Root已完整读草稿154 LF和身份附件295 LF，并完成下面的来源、实际远端接续及正式装配核验；各人的实际读域分别记录。本文不采用后继QSW定量候选为前提，不据通信状态填入发布成功。所有数学程序、收到的helper执行、其他unit与冻结原件改写均为0；Python仅经uv作字节、树、JSON及文本元数据处理。


## 8. 实际远端接续、来源与采用核验

本批固定intake为cf505f3da82a9d25ed1f59cec2486e23faaa219a、tree36337548c68fe28828faaf16171c17a39f6db4a0。完整树有13543个非目录叶、13个地位平等的unit，1268个目录对象Git哈希已全部重算。[接续地图](../input/remote-main-intake-batch44.md)逐unit列库存与599项叶变化；它不是对所有变化正文的重新数学审查。

B43研究c32d247a473ce3c0b93639282cd39a6ce75cb67a已发布，33个完整原UTF8正文共4761756 B与本地逐字节一致。首次文件接口对两份超过1 MB的文件返回正确SHA但空正文，首轮验证失败；原响应与失败历史保留。随后按已发布树的不可变blob SHA读取两份完整原文，连同其余31份全部恢复精确，无仓库重写或研究提交重试。独立回执cf505f3da82a9d25ed1f59cec2486e23faaa219a的68149 B／1432 LF也已完整原文核验；两个条件更新各一次成功。本批不是从旧会话未发布内容推断接续。

本unit的964个远端叶与B43实际回执树完全相同；961个本地可用文件逐一核blob。958个旧非导航为955个本地原件加3个远端原叶，全部保护。其他unit只读，AGENTS原blob保持；发布前另取fresh main完整树并核同一unit是否有新改动，以实际父和expected SHA、force=false更新。

本批保14个原样副本，共1233175 B／20880 LF：10个数学作者／版本／完整审稿原件304247 B／3319 LF，来源准备3件和当前旁绑定1件。七份原JSON、11处内嵌raw对应五份不同原JSON均逐字节恢复。240处身份对应26个path/blob，包含9处历史预冻结三CR身份：依作者记录的三处偏移重构，不把它当当前文件身份。v1到v2仅LF121、byte9825的原lambda定义替换，净少3 B，双向恢复精确。

来源口径为37条命名数组记录，加2处同一作者的LC定义补充声明，共39次声明；去12条v2复制和1次同作者重复后26条actor记录，13个来源blob。110处历史绑定对应10个固定8992315c／dc7add三元组。当前旁表另核39次声明、26条actor、13个blob全部匹配，共45个不同路径、135次路径匹配；镜像不统称canonical，30处原来源null及准备包当前null都不倒填。

Root新读SSW主293 LF／审119 LF、SFC主152 LF／审91 LF，保留此前EC及LC完整实际读域。Response的677 LF新读和224 LF保留读域、Native的其他来源阅读属于各自原账；元数据准备与root没有继承未读的六份报告/NFK或更深primary正文。SSW的原作者及完整审者角色不更改；本批仅AC的一份持续完整PASS-v2，版本、祖先、整合及元数据均不加票。

[采用范围](../input/adoption-scope-batch44.md)、[最终转录](../work/check-batch44-report-transcription.md)及[manifest](../check/batch44-manifest.json)分别绑定本批实际完成的阶段。来源与报告中的未来字段保留各自成文时状态，研究提交、完整raw及独立回执在实际完成后追加。固定纯幂、全实mesh唯一、非Gaussian、完整OS与Möbius/SCT原始联合问题仍OPEN。
