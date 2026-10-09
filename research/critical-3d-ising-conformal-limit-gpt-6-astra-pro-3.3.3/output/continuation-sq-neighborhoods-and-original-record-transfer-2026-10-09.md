# Ising 3.3.3 — 原 SQ 邻域与原始完整记录尺度转移

这是采用层报告；实际preparation与上一LN真实回执已按记录填入，最终提交与读回只在真实操作后登记。本文没有创建新数学定理或新审稿票，原始三维临界 Ising 非高斯共形标度极限仍为 OPEN。

本批采用两份已经完成独立全文审查的稿件。SQE 在不改变原 SQ 列表的条件下，给出其任一固定倍数邻域内每个充分大输入尺度的确定性 selected image。IRI 随后在实际原始 Gaussian 全标记先验下比较完整 marked records，将旧 selected-scale 响应预算转回原输入尺度。两步各有不同的法则合同；标量尺度可比本身不是记录法则相同。

## 1. 四份规范数学正文与五个原生包

| 稿件 | 作者 / 完整非作者审者 | 已审范围 | 原生包文件数 |
|---|---|---|---:|
| SQE-v1 | transport_review / new_unit_intake | 145 LF，SQE1–12 与全部未编号陈述；PASS，0 必改 | 作者 44 + 审稿 88 |
| IRI-v1 | new_unit_intake / foundation_audit | 184 LF，IRI1–16 与全部未编号陈述；PASS，0 必改 | 作者 37 + 审稿 75 |

追加后到CET132限定接入19件后，总计263个原生文件，来自五个冻结包；其中审稿包内保留的作者/准备副本属于其原冻结库存，不去重重写。另四个canonical work路径已保持原数学正文及完整审稿的实际原串：

- work/original-sq-neighborhoods-and-existing-record-scales.md
- work/review-original-sq-neighborhoods-and-existing-record-scales.md
- work/whole-record-gaussian-scale-transfer.md
- work/review-whole-record-gaussian-scale-transfer.md

原作者稿中的历史“待审”语言按冻结原件保留；最终 PASS 来自单独冻结的完整非作者审稿与采用报告，不回写作者时序。实际全部来源身份见[正式来源清单](../input/sq-neighborhoods-and-original-record-transfer-source-manifest.json)；编辑packet-manifest.json中244件为追加CET之前的历史规划，原稿保持，真实提交回执另生成。

## 2. SQE 已支付的尺度关系

SQE 保持 SMC 已有 SQ 记录/准记录整数、原固定常数和 \(R=\lfloor n/16\rfloor\)，以及 PRF 原固定倍数邻域 \(\mathcal U_D\)。旧 SD 的 \(\mathcal E_{1/2}\) 也不重选。通过旧局部 SQ 协方差界、MMS 远场控制和完整 Gaussian 尾求和，SQE5–7 给出同一邻域内的过去尺度 \(3/2\) 预算。

对每个充分大的 \(u\in\mathcal U_D\)，首次达到相应 dyadic running maximum 的原严格记录定义确定的 \(s(u)\)。存在只依固定邻域和原常数的 \(A_D\)，使 \(u/A_D<s(u)\le u\) 且 \(s(u)\in\mathcal E_{1/2}\)。原始输入序列无需删选；重复 image 尺度被允许且对发散输入不可能保持有界。严格 maxima、ties、index zero 和半开区间端点都属于原完整审查范围。

旧 GHSC/PRF 全实对数漂移与 GW backward comparison 给出 input/image 的双向 scalar deficit 比较。这里保留 \(\Xi(R)=\lambda_{\sqrt2R}\) 与 \(\lambda_R\) 的不同宽度；没有把 Gaussian 全源改为截断源。结论只涉及原固定邻域，不证明任意 all-real collapse family 都在该邻域内，也不因 selected set 正密度就强制交集。

SQE 自己只在 image 尺度的实际实验中调用旧 SNC/SUI；其 SQE12 不允许将下标 \(s(u)\) 直接改写为 \(u\)。下一份 IRI 才独立给出完整记录比较。

## 3. IRI 已支付的 whole-record 接口

条件于相同的有序物理四标记 \(U=(a,b,x,y)\)，原 current law、固定 ambient-compatible nominal policy 及普通完成 \(\tau\) 不含 Gaussian 半径。原 proper shifted law 只使用其 proper stop \(T\)，没有延长到 \(T\) 之后。所有碰撞、两色实际 residual sources 和原 second-source 因子保持。

对 \(1\le s\le u\)，IRI4–5 的真实 RN 因子为
\[
 a_{s,u}(U)=\left(\frac{V_u}{V_s}\right)^2
 \exp\!\left[-\frac{s^{-2}-u^{-2}}2\sum_{i=1}^4|U_i|^2\right],
 \qquad dP_s=a_{s,u}dP_u,\quad dN_s=a_{s,u}dN_u,\quad
 dQ_s=\frac{c_u}{c_s}a_{s,u}dQ_u.
\]
这里 \(N_r=c_rQ_r\)，\(c_r=3-2\delta_r\)；归一化 proper \(Q\) 的两个 \(c\) 不能省略。对同一个非负完整记录泛函，原 \(P_u\) 的期望至少是 \((V_s/V_u)^2\) 倍的原 \(P_s\) 期望。GW4 在均匀无限临界态给出此因子至少 \((s/u)^{12}\)；没有对任意剩余图或有限自由盒使用这个 dilation。

转移 completed answer measure 时，必须使用相同的数值 cap、guard、初始 tuple 事件和 score，以及相同的原回答和未来 ordinary completion。\(A_s\) 留在完整原 \(P_u\) 内作初始限制；它不是 \(A_u\)，也不替换原 prior。先转移 full lifetime，再扣除 input 的 SSW \(m_u,e_u\)，不识别 \(m_s=m_u\) 或两个不同自然停时。

因此在同一固定 corridor 的每个原有 collapse family、固定 guard 与发散 cap 上，IRI12 的 bounded-sector input late-response liminf 至少为 \(A_D^{-12}b_*>0\)；IRI13 的 whole-prior 版本至少为 \(A_D^{-12}(2-\log3)\)，其 SUI 参数固定在 \(1<p<6/5\)。这些常数是旧 SNC/PQ/SUI 与新记录比较的明确组合，并非新的 potential 或独占首个 SQ 响应结论。

## 4. 保留的完成与未付界限

IRI14 在 input 法则中直接调用旧 CE/LH 最小 source-hit lift；换源重求和仍须使用 \(w_u\)，不能将 image 的 resummed query-root law 搬到 input。IRI15 直接使用 input 的 \(w_u,V_u\)、实际普通终端图和 SP/CD 合法 trial 合同，保持原正 completed mass 上 \(K\delta_u\) 的终端能量上界。fresh terminal-spin 核不等于 selected physical-spin 条件律。

IRI16 仍保留准确 input FD discard：prospective original-source 项和 \(\Gamma_u(A_s\cap B_u^{\rm mark})\)。该作者稿并没有支付后一个 mark 舍弃费，不能用 image 的 retained test 替换 input 的 test。后继IRM retained-mark候选已另行作者冻结并在独审，本批不采用它作前提，也没有被倒写入 IRI；SRP/CMT/NWA 等后来来源均不反向改变两个作者包的实际来源历史。

正 late response 或正 minimal hit 质量仍未被转换为正合法 native prediction 能量；任意 all-real family 的 placement、原正非 Gaussian 幅度、唯一共形标度极限等原义务保持 OPEN。本文不宣布 late residual 消失、不删掉 second-source 因子、不把微观 fresh-spin 预算识别为完整物理观测后验。

## 5. 归属、接收与实际准备状态

SMC/MMS、SD、GW、GHSC/PRF、SIE/SUI/SNC、SP/NS/PQ/SSW、CE/LH 和 CD 的既有机制按两份原稿保留归属。SQE 的新 bounded-corridor selector proximity 与 IRI 的新 actual marked-record RN 接口分别由各自完整审稿负责；本编辑无新 proof、无新或重复 review vote。

本编辑已实际完整读两份主稿和两份完整审稿，共 500 LF，并完整核两份十项 review request、实际角色/执行账及冻结库存。root实际完整接收SQE145+84、IRI184+87及后到CET intake56，合556LF；不继承本编辑或作者/审者的旧源读数。

实际 parent commit / true tree：实际preparation 3ba6a794ada0b0ca4f7342f55b126a457983c55d / true b68345b419253e51a80efd2eba5b4c112683f169，2026-10-09 16:09:26 UTC；fresh发布父树另据实际事件。上一 LN 实际 receipt：input/sq-neighborhoods-and-original-record-transfer/physical-spin-resampling-and-terminal-prediction-publication-receipt.json；实际commit5417fc26bbf62d00ee62cd27e5f18d907f45f847，230完整body匹配、0错误。当前 commit / true tree / CAS / readback：尚未执行本批CAS与完整远端读回；仅在真实成功后另生成回执。这些是实际准备字段而非预填发表成功；原八件编辑草稿仍保持不改，root只修改采用副本。

## 6. 后到 CET132：原完成误差的二阶时钟支付

[限定接入](../input/sq-neighborhoods-and-original-record-transfer/own132-intake/intake.md)固定实际 `c25e2dd9b59b8a53287fd802adf69c496131ef8d` / true `2d1bbabb4da6b61c744f12258e194afc3d7c546a`。transport 完整新读 canonical377LF、完整审稿115LF、报告95LF，共587distinct LF，9个固定文件GET全部成功；root完整读56LF intake，不继承587LF为自身源全文读取。原CET已完整PASS/0必改一票，本次接入新增审票0。canonical主稿=321B/2LF行政前缀+raw375LF，review与raw完全相同，无数学v2。

CET在固定3/2<γ<3、固定A0的原均匀临界协方差包络族上，给proper-Q每个固定1≤p<2γ/(2γ−3)的根质量矩。保留真实RM two-visit控制、重复观察点的逐样本吸收、分离奇观察点的两条开路与交替偶环；分离后的矩阵只用对称、非负条目、Schur范数及偶次幂，不声称它仍为PSD。CMT的γ=3/2端点另有旧对数机制，不能由发散常数极限代替。

在原同一个SUI E_η，固定0<η<1，CET以γ=3−η同时获得初始p_R下ξ的p0矩（1<p0<3/(3−η)）及proper-Q根矩（q<2+2η/(3−2η)）。两种概率律职责不同，没有从两个正密度集合强制交集。

对NWA指定的完整colored-FK统计核，原回答及ordinary完成后误差分解仍是两项有限正测度，每项质量≤m=E_p[fξ]。CET28只在共同prefix的第一次pre-answer时钟命中事件使用L_k≤R_k与cQ；原P未来完成没有改成Q未来。对于2<q<p_*(η)、0≤r<q、D=3·6^qK，若E_QZ_w^q≤K，则CET31付出

\[\int a^r\,d|\widehat{\mathfrak L}-\mathfrak L|\le\left(1+\frac{q}{q-r}\right)D^{r/q}m^{1-r/q}.\]

这是不必等质量的完成测度的全变差；r=0为2m，m=0单独安全处理。对有界于1+a^r的同一个未来score加2m；只在P支持上原有的score若要延至奇异Q支持，必须明确指定保留同界的可测扩展。q-tail本身不冒充q阶矩。

原E_(1/2)可固定p0=7/6、q=12/5、n=9，二阶时钟r=2的误差速率为R^(−1/63)；另一固定E_(7/8)可取p0=4/3、q=3、n=9，得R^(−1/18)。一般每固定r<4及κ<(4−r)/18可选择相应固定参数和一个E_η；不提供r=4、极限速率或所有参数公用的选集。它确实超出了NWA此前r<2的完成时钟范围。

这项后到支付不使NWA21的模拟后原目标响应趋零，显式核仍有原P-completed score项；也不识别selected physical spin。CET在同E_η的上界不能仅凭本批IRI的单向非负费用下界转移推为原SQ输入上的同一上界。CET的来源没有回填SQE/IRI；其接入对SQE本身没有记录转移的说明与本批另审IRI的限定记录比较各按自身范围成立。

## 7. root 实际接收、原件归档与并发

上传前fresh复核已观察实际main 275cd8091581d33979283ec4f9c8914fe126da52、true tree cd51f71947c6ba2626a4fc0949f17a7cc9113c4d、15017叶；相对完整核验LN共15叶变化，其中本unit13。仅三处共享导航基线冲突，273新增目标无冲突，0blob已创建。上文与审计3ba6a794/b68345b4仍是首个preparation真实历史；现在基于此最新导航完整原文重新纯插入。旧六份采用/导航正文及元数据保存在独立before-navigation-rebase目录，263数学来源原件和4canonical保持。后到visible-domain-energy self-averaging此刻root只知叶身份，尚未数学采用，拟单独限定接入后另批处理。条件CAS和完整body读回仅在真实完成后登记。

原263件来自SQE作者44/审稿88、IRI作者37/审稿75、后到CET限定接入19，共五包。另4份canonical逐字复制主审，0banner。连同上一LN真实回执，在新导航前已stage268件，全部原freeze/库存/字节精确，0导航/远端变更。

实际preparation为 `3ba6a794ada0b0ca4f7342f55b126a457983c55d` / true `b68345b419253e51a80efd2eba5b4c112683f169`，2026-10-09 16:09:26 UTC，15007叶；相对已验证LN仅2个其他unit叶变化，0本unit变化，3树GET+3固定导航GET。完整旧后台退出仍UNKNOWN，随后以fresh真父树验证所有计划基线及未声明叶。

root完整接收SQE主审229LF、IRI主审271LF、CET intake56LF，共556LF；两份十项请求、IRI13LF作者账、SQE作者角色/执行及两审稿相关scope/执行元数据完整接收。编辑草稿64+54LF、贡献执行账和execution JSON亦完整读。root新增证明0、采用新增审票0。IRM198LF作者候选虽另已读，尚在独审，不作为本批前提；已付或未付范围不倒写旧作者稿。

八件原编辑包freeze SHA256 `0751f4024b0371a0bae11d69449611742651a6d59d8bce3bb782cd417f70697a` 保持不改，不计263数学来源件，不构成新数学前提。草稿244件/四包是加入CET前的真实规划；root采用副本统一为实际目录，并移除未核明的祖先修订举例，未改任何数学主审或审稿结论。正式manifest记录实际准备；本批CAS与全文读回另在真实成功后生成回执。原目标OPEN。
