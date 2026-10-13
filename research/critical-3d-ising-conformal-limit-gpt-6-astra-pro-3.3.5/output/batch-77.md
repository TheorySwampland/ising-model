# 第七十七批：原 Gram 标记混合与帽熵费用障碍

**Unit：Ising 3.3.5。日期：2026-10-13 UTC。原问题：OPEN。**

本批采用经完整独立复核和实际共同作者接收的 MM77 修正版 v2。
保留实际原 current、一次 Gram 与原观察权的标记混合恒等式，明确移动 HS
费用中的平均曲率平方和条件曲率方差；一个完整适配的有限 Curie–Weiss 族
证明特定辅助初始帽熵费用发散。这排除该费用的统一支付，并未否定正时间 HS
目标、原 Gaussian 空间权或三维临界模型的共形全标度极限。

## 1. 实际接受与透明修正

作者为 `/root` 与 `/root/resume_slp_reception`，各0独立票。
新完整非作者、非盲审者为 `/root/resume_cdf_reception`；既往 BSR/CPD 作者、
PVU 审者及同时期 DTH 作者关系明确披露，未参与 MM 新推导形成。
v1 完整审查发现1项范围必修：一般 mark 的局部曲率反例，不能证明实际固定
标记 B_C^0(i,j) 的全局零场最大值比较失败。两作者承认最初放行漏检。
只改这一段后，v2 完整覆盖通过 W1–24 及全部未编号有限结论；剩余数学、来源、
范围必修均0。v1不PASS，v1→v2全过程共1张新完整数学票；本次采用新增0票。

七件 **94424 B / 1914 LF** 原字节复制：

| 文件 | B | LF |
|---|---:|---:|
| [original-gram-marked-mixture-cap-entropy.md](../work/original-gram-marked-mixture-cap-entropy.md) | 16520 | 427 |
| [original-gram-marked-mixture-cap-entropy-source.json](../work/original-gram-marked-mixture-cap-entropy-source.json) | 23294 | 472 |
| [original-gram-marked-mixture-cap-entropy-author-freeze.json](../work/original-gram-marked-mixture-cap-entropy-author-freeze.json) | 4986 | 122 |
| [review-original-gram-marked-mixture-cap-entropy.md](../work/review-original-gram-marked-mixture-cap-entropy.md) | 13200 | 266 |
| [review-original-gram-marked-mixture-cap-entropy-evidence.json](../work/review-original-gram-marked-mixture-cap-entropy-evidence.json) | 14865 | 414 |
| [original-gram-marked-mixture-cap-entropy-author-acceptance.md](../work/original-gram-marked-mixture-cap-entropy-author-acceptance.md) | 3767 | 71 |
| [original-gram-marked-mixture-cap-entropy-author-acceptance-evidence.json](../work/original-gram-marked-mixture-cap-entropy-author-acceptance-evidence.json) | 17792 | 142 |

root实际读新审266、EV414、审门164并作为共同作者接受；不代签 SLP 的接收。
root 对 v2 正文的覆盖来自原 v1 FULL424 加完整16行差异和最终上下文，
不是新一次 FULL427。root 接收EV先FULL142后只有一处70→71文字更正并实际
读回其上下文；作者门保留这一真实区别。作者门于07:00:58.395675 UTC保存后
root实际FULL170。整理者本轮实际FULL最终接受MD71、EV142与作者门170。

## 2. 原标记混合与移动 HS 分解

在原有限零场 free 铁磁图、完整源 w、非负有限观察率 q 及 qF≤w 下，
保持所有有序标签 ℓ=(k,i,j)、物理重复点和原 Π0。对活跃标签定义

\[
 a_{\ell,C}=2f_kQ_k(C)(B_C^0)_{ij},\quad a_\ell=P_{kij},\qquad
 \Xi_\ell(z)=\sum_Ca_{\ell,C}R_C(z)^2,\quad
 \pi_{\ell,z}(C)=a_{\ell,C}R_C(z)^2/\Xi_\ell(z).
\]

零标签保持 raw zero，不形成条件律或对数。Π0 中 C,D 只在固定同一标签和
同一终端 z 后才因子化；它们在未展开的原 Π0 下没有被假定独立。对实际
完整端点密度 p_t，保留一次 Gram 与全部归一化，精确有

\[
 \overline U(t)=T_0^{-1}\sum_\ell\int p_t\Xi_\ell^2,\qquad
 \mathcal H(t,t)=2T_0^{-1}\sum_\ell\int p_t\Xi_\ell^2
                 E_{\pi_{\ell,z}}\|\Delta_C\|_{HS}^2.
\]

记 S_ℓ=Cov_π(d_C)，V_ℓ=E_π||Δ_C−E_πΔ_C||²_HS，则

\[
 E_\pi\|\Delta_C\|_{HS}^2=
 \left\|2S_\ell-\tfrac12\nabla^2\log\Xi_\ell\right\|_{HS}^2+V_\ell.
\]

这两项均需在原 p_tΞ_ℓ²/T0 权下支付，不能丢弃非负条件方差 V_ℓ。
初始时刻 S_ℓ=0，条件曲率方差仍一般非零。初始合并费用归旧 DC/PT，
本批不增加其优先权，也不以固定模型连续性替代统一正时间估计。

## 3. 具体辅助帽熵费用的有限图障碍

原源分量上 ρ=ρ_*≤1，旧帽给 Ξ_ℓ≤c_ℓ=2f_kA_ij 及
∇²logΞ_ℓ≽−2ρI。由沿梯度的二次下界得到旧 RM/NH 估计
|∇Ξ_ℓ|²≤4ρΞ_ℓ²log(c_ℓ/Ξ_ℓ)。本批明确不证明、也不反驳实际固定
B_C^0(i,j) 标记的更强比较 Ξ_ℓ(z)≤Ξ_ℓ(0)。

考虑真正初始标签平方边缘下的特定费用

\[
 \mathcal E_0=T_0^{-1}\sum_{\ell:a_\ell>0}a_\ell^2
                        \log(c_\ell/a_\ell).
\]

取 N≥4 的有限无自环 Curie–Weiss 图，边耦合 β_N/N，β_N=1−N^(−1/3)，
全源 w=1，χ=1+(N−1)g，原率 q=1/χ。于是 qF=w 且完整协方差帽为1。
主稿从 Gaussian 辅助积分和全域 Taylor 余项手证相关与四累积渐近，
完整计算全同、恰两同、全异三类物理标签：T0=8N^(2/3)(1+O(N^(−1/3)))，
全异类占渐近一半平方质量，帽比为 N^(1/3)(1+O(N^(−1/3)))。
其他标签没有删去，最终

\[
 \mathcal E_0=(1/6+o(1))\log N\longrightarrow\infty.
\]

这只否定该特定辅助费用在所有有限适配模型中的统一有界性。
它不是 H(0,0)、H(t,t)、原 Gaussian 空间权或临界三维模型的反例。
正时间平均曲率项和条件方差项、原未衰减恢复与非线性预算仍未支付。

## 4. 来源、历史路径和发表边界

[本批来源](../input/batch77-source.json)携带 v1 审查观察全文和精确16行更正
差异，绑定原身份；从已发表 v2 逆此差异可重构原 v1 正文并核其原哈希。
v1其他行政件保持历史身份，不作为已经通过的数学前提。冻结七件中的原
scratch路径和当时pending均保持原样，由本批准确路径映射与后续真实门解释；
它们不会自动成为发表目录里的有效链接。

必要 BSR 七件已原字节发表在本unit work；其真实作者门在
[batch76来源](../input/batch76-source.json)的 `/external_gates/BSR_actual_author`
按原字段绑定。NH、AGENTS、problem 的形成缓存与规范发表blob差一个末尾LF，
source记录两侧精确身份，不修改任一版本。只读 TMC 说明范围区别，不能被提升
为实际固定 B 标记的全局反例。24直接对象、18必要原节点重放不递归扩充祖先。

[第76批真实回执](../input/batch76-publication-receipt.json)绑定实际提交
7d47200de447c2b42f9a1c10b4cb51718e82e94c，14件433242 B固定commit raw全等，
完成于06:22:20 UTC。[本次零票采用](../work/review-batch-77.md)只核对发表材料。
严格14路径=7件原包+前批回执+report/source/采用+3导航，11新、3既有修改；
1192 blobs/19目录/1211项变为1203 blobs/19目录/1222项，1189旧非导航继承。
实际最新main并发更新、其他unit及根共享项保留、非force提交和固定commit raw
读回由root发布时完成，本记录不预签远端成功。

原正时间对角/两时刻 HS、完整观察极限以及[原始题面](../input/problem.md)
要求的三维非高斯共形全标度极限仍 **OPEN**。
