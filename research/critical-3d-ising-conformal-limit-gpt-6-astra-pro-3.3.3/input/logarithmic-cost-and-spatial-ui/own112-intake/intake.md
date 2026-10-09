# 第 112 批 SWQ：有符号支撑源与近完整观察的限定只读接入

Ising 3.3.3；接入者 `/root/new_unit_intake`；2026-10-09 UTC。固定实际 head `03cb5fa5c338000087be87598de93e48d2e1eb98`，真实 commit tree `c067ffa50e0be40de616cbb4850a408c672e2563`。本包是完整来源接入与合同对照，不是另一张 SWQ 或祖先独审票，不新增数学定理。所有 unit 及并发流按法则、假设和证明判断。

**核心结论。** SWQ 对任意确定观察集 I，以及任意确定有符号目标 b 满足 |b|≤w、supp b⊂I，证明同原 SQ collapse 分支上的全有限强度标量预测、中心化条件方差、偶二次近似与四阶累积量校准。其近完整窗口返回原非负完整目标的部分与 NC/NQ 实质重合；它保留了完整目标最优预测器随机平方的高矩缺口。新 FUI 已在明确的源尾—强度联合预算内补了该平方替换，尚未补无约束全强度版本。SWQ 的任意有符号支撑类、原非负完整目标和任意未被观察支撑的 signed 完整目标，三者不可混写。

## 1. 固定来源、版本与角色

本次六个 immutable file GET 的完整响应和解码 body 均保存。每个 body 与响应 SHA、真实快照 path/blob/size 完全相同。root 已取得的完整快照由本接入只读核对；不算本接入另一次远端 GET，也不表示全文语义扫描整个仓库。

| 本 unit 内规范路径 | Git blob | Bytes / LF |
|---|---|---:|
| work/observation-supported-quadratic-prediction-and-source-windows.md | e84aedb9860394d2237231dd60ce509bdad7ff3b | 25709 / 327 |
| work/review-observation-supported-quadratic-prediction-and-source-windows.md | a684a900b337f5e8d5beef75f9d884e64473611d | 24231 / 153 |
| output/continuation-observation-supported-windows-2026-10-09.md | 5cad996d171d87c0d1ee3b240419543eb0f01857 | 11332 / 152 |
| input/observation-supported-window-source-audit.md | 92d0a1a60ebbd5972b04f48e3f695000470a6bb1 | 4039 / 15 |
| input/observation-supported-window-intake/frozen-manuscripts.json | 1358d09bd7eacf919841bdca54a3b3b086b82d40 | 94911 / 51 |
| input/observation-supported-window-intake/source-identities.json | d5200787edfe93546653ecd30c710c9b32beae31 | 67565 / 1277 |

归档只有 SWQ-v1 的四件：作者主稿 `c5f5b7bd89f056db77ddceb8922a30c146722456`（25262 B / 325 LF），作者 metadata `cdfe54360bb0547d8d437dc7cf2e4db7ff384c0b`，完整审稿 `ad73fa63d7f573168445492619007cafdf6a3abc`（23803 B / 151 LF），审者 metadata `9a2bd8765b7dbad472d742be7d8916ce0ff5c11d`。四件完整原串均在 `originals/`，bytes/LF/SHA256/blob 全验。不存在本归档中的 v2；没有套用前批 CGP 的 v1/v2 历史。

规范主稿和审稿各自只增加 LF3–4 的发布导航及空行；删除这两行即为精确冻结原串。全部映射和删除内容在 `canonical-mapping.json`。原稿过时的候选状态文字保留，采用状态由完整审稿与报告给出。

原件记录 SWQ 作者为该并发流的 coordinating `/root`，reviewer 为 `/root/review_native_initial_cost`（NI）。NI 披露 IFP 作者、UT/WTC 旧审者身份，作者披露 UT 共作者身份。作者实际终核 05:57:27、审者首次新稿获取 05:57:52、四件终核 06:04:03；本接入将这些时间作为其冻结来源记录，不宣称自己见证当时执行。现有完整审稿对 SWQ1–30 及全部 prose/limits **PASS，0 必改**。本接入者是旧 AE 审稿人及新 FUI 作者，不是 SWQ 作者或新增独审者。

## 2. SWQ 新合同的实际法则

始终使用原 cubic 临界自由零场 Ising、完整 Gaussian w、原 V=EX²、λ、q=w/λ 与真实独立 Gaussian 噪声。K=Cov(√q σ) 满足 0≤K≤Id、逐项非负、Ku≤u，u=√(λw)，λW/V≤κ_*。任意新目标 B=X_b 不重新定标；即使 V_b=EB² 很小或为零，分母仍是 V。

I 可为确定有限或可数集；b 可与 I、R 共同确定，但不能根据 spins、noise、输出或 native geometry 选择。真实记录为 O_I(t)=σ(√t S_i+N_i:i∈I)，每个 t 有限且 ≥0。支撑条件给出精确 covariance vector d_b=K_Iu_b，而不是未观察源通常具有的 Π_IKu_b。

SWQ7–8 在 UT1 的既定 SQ 列表、normalized covariance envelope、infrared 输入及所假定 δ_R→0 分支上，统一控制所有上述 I,b,t：非线性减线性误差 n_Rˢ、中心化条件方差 h_Rˢ、偶后验与 L_b²−p_b 的均方误差 a_Rˢ、以及 |κ₄(L_b)|/V² 均趋零；偶能量趋于 2(p_b/V)²。没有证明 collapse 分支存在，也没有把固定 R 的全实尺度标定改成全实尺度渐近结论。

大强度闭合的实质是源确实被观察：t^{-1/2}u_b·Z=B+独立 Gaussian 噪声，误差 ≤λW/t。压缩 resolvent 的真实 vector 同时给 t(t+1)||(Id+tK_I)^{-1}K_Iu_b||²≤||u_b||²≤κ_*V，因此实际 L_b 有统一四/六阶矩。不是由小 L² 误差直接“平方”，也没有假设白噪声样本属于 ℓ²。

## 3. 紧强度张量与 signed 边界

SWQ9–12 把既有 WTC 的实际 reverse-channel transfer 用于带确定校正的 supported signed target；h=1/2 对应常数384。对校正源的 resolvent 作固定次数多项式逼近，UT signed-envelope 合同给

\[
\Theta_R(T)\le768\epsilon_R(B_n,T+1/2)
 +192\left(\frac{T}{1+T}\right)^{2n+2}.
\]

先固定 T,n 再取原尺度极限，再令 n→∞；没有从固定 degree 偷换增长的 degree。真实反向密度、有限场 ceiling 和重复 slots 均保留。采用的是 Cov_h(S_I)≤Id 的绝对向量二次型界，不是一般不成立的 Cov_h(S_I)≤K_I。

IFP 的真实输出 Poincaré 常数 C₁(t)=(e^{2t}−1)/(2t) 只在固定 T 内使用；第二个 B 槽因 supp b⊂I 可精确展开为被观察 S_k 的和，故这一合同确实没有 omitted-source 项。再用已付的大强度 scalar tail 控制其余 t。不能把这一步照搬到完整未支撑目标而将 IFP 的源尾项设为零。

signed 源逐场方差 ceiling 为 |b|ᵀG|b|≤V，并非 V_b。原零场全标记 Lebowitz 核经系数绝对值比较，给 signed 线性形式的绝对 κ₄ 上界；不为 signed κ₄ 断言非正号。SWQ17 的谱矩、SWQ18 的六阶矩平方比较及 SWQ19–21 的固定多项式/大强度两段共同完成二次与能量校准。旧 PAT/AE/WTC/IFP 机制保留原归属。

## 4. 与 NC/NQ 的实质重合及区别

| 接口 | NC/NQ 已有范围 | SWQ 的实际关系 |
|---|---|---|
| 近完整 I 的原完整 X 中心化条件方差 | NC9；原 r_I→0 | 同一结论重合；NC7/19 的确定区间半宽 β_I/2 仍单独保留 |
| 支撑正截源 X_I 的全强度 scalar residual / cumulant | NQ11、NQ19，对所有确定 I | SWQ 推广目标类到任意 signed 系数满足绝对值 ≤w、supp b⊂I |
| 原完整 Q=E[X²|O_I]−V 的 supported-predictor square | NQ6，近完整 I | SWQ26 同类结论重合，并展示 2a_Rˢ+24r 的误差 |
| scalar full-target explained variance p 的能量校准 | NQ7、NQ23–24 | SWQ27 同样可用 full p，但不因此改写随机平方 |
| 任意 signed 支撑目标、任意 I 的 centered variance 与 quadratic approximation | 本次已读 NQ/NC 没有相同全类合同 | SWQ7–8 的真正范围扩展；不要求 I 近完整 |
| 不用 δ-collapse 的原正源 explicit trial-square reconstruction | 所读 NQ/NC 未给相同显式合同 | SWQ28–30 的原法则定量界，非最优预测器随机平方定理 |

SWQ 作者和审者冻结之后才接入 NC/NQ；报告与 audit 已明确其相同 near-complete 成果重合，并记录 NC/NQ 作者 freezes 早于 SWQ。这里无需以发表先后推定正确性或 priority，更不能把后见比较倒写成 SWQ 的原证明输入。NC 的 root+foundation 作者、NQ 的 foundation 作者和 transport 完整审稿各按原串保留，零新祖先票。

具体返回完整目标时，SWQ 只在此处令 B=X_I 为非负截源，r=E(X−X_I)²/V。两个真实预测器仍分开：tilde L 预测 X_I，L 预测 X，均用同一 O_I。它给 |p−tilde p|/V≤2√r，以及

\[
\frac{\|Q-(\widetilde L^2-\widetilde p)\|_2^2}{V^2}
\le2a_R^s+24r,
\qquad\frac{\operatorname{Var}H}{V^2}\le2h_R^s+96r.
\]

这些误差来自原正源的 E[(X−X_I)²(X+X_I)²]≤12rV²，与同记录条件投影、中心化。near-complete 部分不声称可对任意 signed 未支撑目标仅用其可能发生抵消的尾方差复制常数12/24/96。

## 5. 完整目标随机平方与 FUI 的新增预算

SWQ 及 NQ 都明确区分 scalar p 与 random L²。尽管 ||L−tilde L||²₂≤rV，对两平方的 L² 比较仍需高矩；supported spectral vector K_Iu_I 与 full vector Π_IKu 的差别没有消失。SWQ 的历史“尚未支付”边界应保留，而不是按后来 FUI 的预算删改原稿。

本次另对照已独立 PASS 的 FUI-v1：作者主稿 blob `e6733be214fec7c3dc01b64d0b4135b04dd01c21`，完整审稿 blob `2a81e5f418a9da20517380fa0c1a33396764bfb4`。FUI 作者为本接入者，完整 reviewer 为 foundation；其 NQ/AE 作者、NC 共作者角色已披露。这里只沿用该既有 review，不自审、不加票。

FUI4 在每个 real R、每个确定 I 和有限 t 的同一真实律上证明，D=L−tilde L 满足

\[
ED^4/V^2\le16r^2\psi(t),\qquad
\psi(t)=(1+t)\log(e(1+t)).
\]

因此在原同 SQ 上，若 r≤ε_R→0 且 r²ψ(t)≤η_R→0，FUI6 支付 Q 与完整目标最优预测器 centered square L²−p 的均方逼近；FUI16 也支付该预算类的 full-predictor cumulant。预设上限 T_R 的充分条件为 ε_R²(1+T_R)log(e(1+T_R))→0。SWQ 任意快增长有限 t 的 supported 定理不需要该预算；FUI 的 full-target random-square 升级需要，二者不可换范围。

FUI 已补的是 NQ/SWQ 共同残余的一部分，不是其全强度 UI 问题的完全解答。未知的无约束合同仍为：在 r≤ε_R→0、所有有限 t 上，ED⁴/V² 是否统一趋零。不能因 FUI 的上界在某些 t 发散就构造实际 cubic 反例，也没有已付 inverse-M/非负 regression 系数定理可用于删除强度费用。

## 6. SWQ 的全实尺度重建并未补上述随机平方

SWQ28–30 使用真正可观察的 Y=X_I+N_v，而非 L；n=v/V=λΣ_Iw/(Vt)，e=r+n。在每个 real R 和 t>0，不用 SQ 或 δ→0，就有

\[
\|(X^2-V)-(Y^2-EY^2)\|_2^2/V^2\le3(4+n)e,
\]
\[
0\le2(1-\delta_R)-EQ^2/V^2\le3(4+n)e,
\quad |EQ^2/V^2-2(p/V)^2|\le2\delta_R+(16+3n)e.
\]

X−Y 与 X+Y 共享噪声，不能当作独立；各自的正源四矩加 Gaussian 性质再作 Cauchy–Schwarz 足够。它是真实 trial-square 重建与 scalar energy 估计，仍未比较 Y² 和完整最优 L²。也没有给一般 signed 完整目标非正 κ₄；该推导的正源前提须保留。

## 7. 限序、观察与实际剩余

固定 R、有限 t 下，有限自由盒/有限场先行，恢复可和源后完成可数观察；张量另使用 WTC 的26/75强完成，不能用逐坐标收敛替代。所有 sup 是确定参数的期望误差上确界，不是 E sup、输出选择窗口或 hard native record。包含 Q_{L_R} 且 L_R/R→∞ 的确定窗口满足正源 near-complete；固定倍数宏观盒须另送倍数至无穷，自然微观平面不满足此充分条件。

合法再条件化或 source-independent garbling 只会对已付误差作条件投影，并留下相应 conditional quadratic；不使该二次项自动小，不提供一般 allocation quotient / WA0，也不保证 native odd-spin 正响应。原正非高斯幅度、全实 mesh 唯一性、纯幂归一化和共形极限仍 OPEN。

## 8. 阅读与执行账本

Fresh 全文：SWQ327、完整 review153、report152、audit15，合计 **647 LF**，显示均未截断。四件 raw 的相同正文不重复计；作者/审者 metadata 做完整字节验证与限定字段核对，不冒称全部历史数学读取。source-identities 的结构、roles、post-freeze compare 等作限定元数据接入；不借其作者1474 LF、审者1311 LF或 root 的后见1063 LF 为自己的范围。

比较来源 fresh 选读：NQ1–98、198–241（142 LF）；NC1–95（95 LF）；FUI1–95、135–186（147 LF）；FUI-review1–35、106–127（57 LF），共 **441 LF**。NQ99–197（99 LF）、其完整旧审稿138 LF、FUI96–134（39 LF）为已实际 retained 的不相交范围，合计276 LF。NC其余及 FUI-review36–105 不宣称本次全读。精确完整原串、原冻结身份和语义范围分别保存。

本次 **6 immutable GET、0 数学程序、0 received helper、0 Forum、0 外部消息、0 仓库/远端修改、0 新审票**。只执行自写元数据验证/冻结；两次只读定位尝试使用了错误文件名，随后用实际文件列表纠正，未造成修改。实际 Python 次数与命令见 execution-ledger；全部通过 uv run。旧 SWQ/NC/NQ/FUI 及各 review/freeze 保持原字节。
