# Ising 3.3.3：第 111 批 CGP 的限定只读接入

接入者 `/root/new_unit_intake`，2026-10-09 UTC。固定 main `53e6c9c0f508a950734a632bd6281966179340a0`，真实 commit tree `2889a71b064fad871d8614d4ee8e162d65281a9d`。这是来源接入，不是 CGP 的另一份独立审稿，也没有新增数学定理。各 unit 按实际法则、假设和证明比较，不作地位或优先性排序。

**结论。** CGP 增加了原始完成路径上失配有限测度的空间与查询次数紧性，并证明 P40 单射线保证所给的特定费用上包络不可能具有统一有限均值。它还精确写出有限图 plus-pin 一点响应的全偶源扇区混合。它没有证明原终端奇自旋响应为零，也没有给出正响应楼板；不能把完成失配测度换成 PCC/RM 的初始四源 Q，也不能借其空间紧性直接支付 HSA/BAC 的弱源辅助幅度。

## 1. 实际取得、原串与版本

本次执行六个固定 ref 的 GitHub file GET：主稿、完整审稿、报告、source-audit、frozen-manuscripts 和 source-identities。每份完整响应保存在 `responses/`；解码原文在 `sources/`。所有 body 与响应内容、固定快照中真实 commit→tree→path 的 blob 和大小逐字节相符。快照是 root 的实际获取，本接入没有将它算成自己的额外远端 GET，也未重新读取整个仓库的语义内容。

| 规范路径（本 unit 内） | Git blob | 字节 / LF |
|---|---|---:|
| work/completed-geometry-and-pinned-response-interface.md | a5116d8553b2e352dd39ca33c15f71061facf322 | 18750 / 218 |
| work/review-completed-geometry-and-pinned-response-interface.md | dd4983647069a4d000ce58100656c812ae699a85 | 22461 / 143 |
| output/continuation-completed-geometry-2026-10-09.md | 0aaa9181e26f69d3a90e4d8b41c6024c0aecf682 | 8859 / 113 |
| input/completed-geometry-source-audit.md | c42f3172486d229380b788e04ab6325e0184b8ac | 3214 / 13 |
| input/completed-geometry-intake/frozen-manuscripts.json | 5eddd0a7dd04b658d0d774ac5f3643668d632be1 | 137806 / 69 |
| input/completed-geometry-intake/source-identities.json | 4a3a441a58304cf9f8fce7b03acad7868a040092 | 76156 / 1668 |

frozen-manuscripts 中六份原串全部提取至 `originals/`，与各自 bytes/LF/SHA256/Git blob 相符；没有执行其中保存的 helper。原作者 v1 主稿是 `0320506f859316a2446bf261248495966e811d55`；采用 v2 主稿是 `64705d1c5ff98e176e422d202cf4f7a8197f5658`；完整 v2 审稿是 `f00fbcaaa9ced6a6b02dedf95489fd39d51fa692`。六件的全部 pins 在 `version-mapping.json`。

规范主稿与审稿各自仅比原串多 LF3–4 的导航及空行；精确删除这两行即得到对应 v2 原文，没有数学排版转换。v1→v2 只改原主稿 LF142 的一个子串，明确 H 的所有现存边均为严格正、有限耦合，零耦合边视为不存在，连通性和非桥按此支撑判断。其余每个字节、全部公式和限序不变。实际差分在 `v1-to-v2.diff`；v1 和其 metadata 均完整保留。

该修订解决了一个真实的有限图适用域歧义。应说“v2 PASS，零剩余必改”，不能抹去 v1 曾被要求修订的事实。作者为 `/root/native_query_intake`，完整非作者审稿人为 `/root/review_native_initial_cost`；其对 v1 的首次获取在作者冻结后，对 v2 的首次获取也在 v2 冻结后。本接入沿用这份现有审稿的归属，不增加票。PCC 是该 CGP 作者的旧稿，PCC 的独立审稿人另为 `retained_profile_continuation`。

## 2. 完成失配测度确实得到什么

CGP1–3 保留临界 cubic 原始全 Gaussian 源、原方差 V、原生成 pair prior π(a,b)=w_a w_b G_0(a,b)/V，以及两条来源为 (ab,0) 的真实 currents。原 nominal NS 运行到普通完成 τ；完整路径和终端记录的原法则记 μ。再独立加入原 target prior π(x,y)，得到 P=μ⊗π。重复物理 marks 不删除。

CGP2 的完成失配有限测度为 d𝔉ᵗᵉʳᵐ=j_β dμ，其中 j_β 是对原 target prior 求和的真实回答减量 Σ 1_{k<ν}1_𝒢(L_k−L_{k+1})。它保留发生分歧的原回答，以及其后不变的原始完成路径。总质量 M≤3。不能在任意终端乘子内把该回答减量替换成可预测补偿子 L_k TV(p_k,q_k)。

逐记录损失和由初始 ξ=g_0(abxy)/(G_0(ab)G_0(xy)) 支配。若对某个固定 1<p<2，在所讨论尺度族上原始 marks 的 Lᵖ 范数统一 ≤B_p，则 r=1−1/p 给出 CGP4：

\[
\mathfrak F^{\rm term}(B)\le B_p\,\mu(B)^r.
\]

这是原路径核总质量为一时的初始 moment 使用，不是某个晚期 residual-source 负矩界。CGP 的无条件几何输入为 CT 原 pair-plus-vac 完整组件逃逸 ≤C_CT/M，以及 PCC14 的原始 P 全时钟 EΣ_{k<τ}w(u_k)≤6λ；它们没有四源 Q 的 1/c 因子。

CGP5–7 因而在真实终端事件 E_{M,B} 上给出

\[
\mathfrak F^{\rm term}(E_{M,B}^{c})
\le B_p(C_{\rm CT}/M+6/B)^r,
\qquad V(F_\beta)\subset Q_{MR+1},\quad
\tau\le e^{3M^2/2}B\lambda_R.
\]

这里 E 要求所有 query origins 位于 Q_{MR} 且全 Gaussian 时钟 ≤Bλ。组件逃逸事件定义在 underlying full-current 空间；没有把完整组件伪称为 parity record 的函数。若另有 M_R≥m₀>0，则固定足够大的 M、B 留下至少 m₀/2 完成失配质量。PCC 在其特定 collapse 与 initial-Lᵖ 前提下可提供相应正质量；CGP 自己没有无条件创造这个前提。终端筛选不因此成为新的 predictable query test，也不删除 crossing answer 或改变已有 late-index/source 标签。

CGP4–12 在每个固定 real R 的既有原临界律内成立；空间/时钟输入可为全实尺度，统一 B_p 与正 M_R 仍按各自实际族保留。选择 M、B 在 R→∞ 之前。不得把条件性的 collapse-family 结论写成全实尺度正幅度楼板。

## 3. 单射线的失败只针对一个上包络

CGP8–12 使用 P40 OT/ST 的同一完成 record、按实际失配损失归一的切片概率 p_β(n)、每个切片的实际 active vertex，以及 actual remaining graph H_β。真实 odd trial 的费用 C_β 保留两边的 m_{Hβ}(z)=Σ_x w_xG_{Hβ}(x,z)；用可保证的一条射线给它一个上包络 U_β，方向是 **C_β≤U_β**。

当 trace 在 Q_{MR} 内时，可用切片数 ≤2MR+3、Σp_n=1 及射线和 ≤1/(1−t)，得到 U_β≥(1−t)²V/(2MR+3)。再以 CGP4 转移空间逃逸，原 completed measure 上

\[
\int j_\beta U_\beta\,d\mu
\ge\frac{(1-t)^2V_R}{2MR+3}
\bigl[M_R-B_p(C_{\rm CT}/M)^r\bigr]_+.
\]

若 M_R≥m₀，固定 M 后该下界为 cR²λ_R→∞。这里不需要全时钟条件，也不需要临界指数或 δ 的衰减率。它排除了“只靠此射线上包络具有统一有界均值”的付款方案。

**不能反转 C≤U。** U 的均值发散没有证明真实 C 发散，更没有证明 odd spin 的正响应不可能。真实 remaining bulk potential 可以比一条保证射线大得多；控制真实 C 或构造别的观测仍是开放方向。均值使用一份 β、原条件切片概率以及两个真实 bulk normalizers；不允许独立重抽第二份 record 来规避相关性。

## 4. 有限 plus-pin 接口保留了什么

CGP13–15 的域为有限连通正耦合支撑 H、nonbridge e 和 D=H−e。D 连通使所除的偶源相关严格正。B_pin 包含 y；对全部偶子集 A 混合，γ_A=g_H(A)/Σ_{C even⊂B_pin}g_H(C)，r_A=g_H(A△xy)/g_H(A)。真实 plus-pinned 一点磁化是 Σ_Aγ_Ar_A。

完整删边响应等于

\[
\frac{\sum_A\gamma_A r_A(q_A-\bar p)}{1-\bar p}
=\frac{\sum_A\gamma_A r_A(q_A-p_A)+\operatorname{Cov}_\gamma(r_A,p_A)}{1-\bar p},
\qquad1-\bar p\ge(1+t)^{-1}.
\]

完整响应非负不意味着每个扇区或 covariance 项非负。单一弱源扇区若 a_A,b_A≤ε 且 r_A≤ΛG_*，其实际带混合权贡献绝对值 ≤(1+t)²εΛG_*。不能删掉 γ_A，仅凭一个强的绝对 parity-kernel 差声称正的一点自旋响应。其他扇区及 signed mixing covariance 尚须控制。

这些是有限局部恒等式；未把其 graph/pins 识别为实际终端观测，未给 adaptive/growing pin 的临界 passage，更未支付 OC 所需 target/bulk overlap。允许 x 已被 pin 时全响应相消只是该恒等式的边界校验，不是实际临界反例。

## 5. 与 PCC、RM、HSA/BAC 的准确关系

| 对象 | 外层与内部法则 | 已付信息 | 不能自动移植的内容 |
|---|---|---|---|
| CGP completed mismatch | 原 (ab,0) 完成 μ，原 target π；密度 j_β 为真实回答损失和 | 初始 Lᵖ→完成失配几何/次数紧性；特定 ray envelope 发散 | jμ 不是 cQ，也不是其自动可用的子测度；terminal multiplier 不可换 predictable compensation |
| PCC 初始完整四源有限测度与 RM proper Q | 四 marks 权重 w_aw_bw_xw_yg(abxy)/V²；除总质量 c 才得 Q，内部 currents (abxy,0) | PCC 完整 killed clock/escape；RM proper Q 的加权根质量二阶及归一高 core 尾 | 相同 source weights 不等于相同 current kernel/完成法则；RM 的二阶界不能无新比较直接用于 jμ |
| HSA/BAC prefix auxiliary amplitude | 原 μ 与 target 系数 w_xw_y/V，每个 prefix 的独立指定 auxiliary (uv△xy,0)；附 exterior feasibility square/source normalizer | HSA 的 χ²B 预算；BAC 的真实一门分支正测度 pushforward、projected-hit 与双阈值付款 | 无 G_0(x,y) target 因子；非概率；额外 source 分母、branch-biased kernel 及 joint weak remainder 不能靠 CGP 空间紧性消去 |

PCC 同时有原始 P 的 PCC14 时钟和另一完整四源 barN=cQ 时钟，应逐式区分。RM 的 Q 时钟终止约定与 PCC 较长 killed horizon 也不能混写。RM-v2 定义 δ_R=3−c_R，而 PCC 定义 δ_PCC=(3−c_R)/2；RM 的放松上界已在单独 v2 中明确。CGP 的几何转移不需要重新选择此归一化，更没有消去 RM 高 core 界中仍增长的 λ_R(1+R)。

HSA9 在原 μ 上的 ν 是 mass≤ordinary deletion loss≤δ 的有限测度，χ 是实际 predeletion hit-source correlation，B=f²/s²；HSA13 付的是 ∫χ²B dν≤δ。BAC13 进一步在真正 one-vertex branch decomposition 下给 Π_*Λ_C=R_xyΛ_B；保留 full-data filter 时有实际 amplitude-biased branch kernel。BAC20–22 付 projected-hit/strong-hit 部分，joint weak-hit amplitude 仍未付。它们与 CGP 共享原 μ 的外层，并不足以识别它们的整套 prefix/target/auxiliary 加权量为 j_βμ。

因此本次来源接入没有发现一条已付 law comparison 可将 CGP5 直接改写成 HSA23/BAC21 的幅度上界，亦没有发现 CGP 否定 RM 或反之。需要的新输入仍须控制实际终端 odd covariance/overlap 或准确的剩余原律加权幅度。原正非高斯幅度、尺度极限唯一性与共形极限合取目标仍 OPEN。

## 6. 实际阅读、边界与执行

本次 fresh 完整数学/采用正文为 CGP218、完整 review143、report113、audit13，共 **487 LF**。第一次合并显示的工具总输出截断落在审稿开头，随后完整补读 review LF1–78 和 LF79–143；不把截断当全读。规范主稿与原串相同部分不重复计阅读。六个 raw 对象均做完整字节身份检查，但历史 metadata 没有据此冒称为全文数学阅读。

为比较另 fresh 选读既有 HSA LF1–163，BAC LF153–209、266–340，RM-v2 LF1–75，共 **370 LF**。这些旧主稿原本均有 retained 全文范围；本次其余不相交 retained 正文为 HSA146、BAC218、RM192，共556 LF；HSA/BAC 完整旧审稿503 LF 为 retained，未加新票。SO 旧接入与其源表用于来源定位，JSON 作元数据核对，不计数学新读。

P40 OT/ST/SG、CT、OC、PCC 等的 CGP 引用及其作者/审稿读取范围已按 CGP 正文与审稿记录；本次未递归新读这些所有祖先，更未借其审稿人的 1167 LF 或另一 root 的 1999 LF 当作本接入的全文范围。RM/SO/CP/HC 等此前作者角色如实保留，本接入未参与 CGP 推导且不提供新审稿票。

本次 **6 个 immutable file GET，0 数学程序，0 received helper，0 Forum，0 外部消息，0 仓库/远端写入**。身份脚本与实际执行次数见 `execution-ledger.md`。新包内路径和 hash 由 freeze 绑定；旧包保持原字节。
