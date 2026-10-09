# NA 接续：局部自然前缀误差与原四点亏损尺度

Ising 3.3.3；2026-10-09 UTC。原始目标仍为 **OPEN**。本报告采用已冻结 NA-v1 及完整非作者审稿；尚未发生的发布、CAS 或远端回读不写成成功。

## 本批实质结论

[原主稿](../work/local-natural-prefix-error-and-deficit-scale.md)及[完整审稿](../work/review-local-natural-prefix-error-and-deficit-scale.md)将 NFK 已付的局部自然输入不相容定量化，同时核对该不相容在原完整 Gaussian 权重下的真实尺度。严格的单前缀差异不能自动提升为宏观误差。

固定实际临界模型与任意固定边序，以互不重叠平铺四边形的原重复物理标记构造至多五次查询的合法见证。设
\[
S_R=\sum_F w_R(a_F)^2w_R(b_F)^2\asymp R^3,\qquad
\alpha_R=\frac1{c_Rg_1}.
\]
保留原 proper-T 记录、最后普通完成答案与两假设的同一名义 policy，得到
\[
d_R=\frac{t}{c_RV_R^2}
 \sum_F w_R(a_F)^2w_R(b_F)^2v_F^2(1-\gamma_F),
\qquad
\frac{k_*S_R}{c_RV_R^2}\le d_R\le\frac{tS_R}{c_RV_R^2}.
\]
其中 t、g_1 固定，v_F 是原真空短查询概率，\(\gamma_F=G_{H_F}(a_F,b_F)\)；统一正常数 \(k_*>0\) 来自真正保留的三边路径、有限能与查询数界。不同面给不同物理标记，不以事件独立性相乘。

任何同一自然输入共同核的误差满足
\[
e_Q+\alpha_Re_P\ge d_R.
\]
忽略输入并按每个标记输出原 P 记录，提供匹配的该扇区上界。因此局部 restricted weighted TV 的最佳量级是
\[
S_R/V_R^2\asymp (R^3\lambda_R^2)^{-1}.
\]
这里的 TV 是事件上确界；各标记纤维的两侧误差有同一总质量，不额外多一个因子二。共同核可使用任意随机化，但必须在两假设中相同并保留物理标记。它是统计核存在性结论，不是实际 selected-spin 重建。

## 为什么局部见证相对原亏损很小

原全四点负核对重标记仍成立，并且
\[
-U_4(a,b,a,b)=2G(a,b)^2,\qquad
\delta_R\ge D_R^{\rm rep}
 :=\frac1{V_R^2}\sum_{a,b}w_a^2w_b^2G(a,b)^2
 \asymp\frac{R^3b_R}{V_R^2}.
\]
这是原有序四标记和的一个实际子集，包含 a=b；没有去掉重标记或重整源分布。精确 Gaussian 平方完成及全实 R 的既有 WS 比较支付最后一个量级。

因此
\[
S_R/V_R^2\le C\delta_R/b_R
 \le C\delta_R/\log R
\]
在足够大 R 成立。对以第一个标记为中心、其余三个点都在无穷范数半径 L 内的原扇区 \(D_L\)，
\[
P_R(D_L)+Q_R(D_L)
 \le C(1+L)^9R^3/V_R^2
 \le C(1+L)^9\delta_R/b_R.
\]
D_L 包含所有真正四点直径不超过 L 的标记，也包含部分直径可达 2L 的标记，二者没有被误认成相同定义。每个条件 TV 至多一，故任意同一输入共同核在此扇区的 restricted error 被相应原标记质量支付。固定 L、或 \((1+L_R)^9=o(b_R)\)，给出 \(o(\delta_R)\)。

该上界允许任意长前缀或整个记录，因为它来自原标记质量，而非有限查询收敛。它仍不控制 D_L 的补集，也不控制乘以未界定完成密度后的误差。正的局部见证不能作为一个尚未证明的 \(\delta_R\) 量级全局障碍。

## 输入、法则与假设没有置换

完整自然 colored-FK 输入 B 保留实际双自旋、q 和 eligible coins 的来源。对任意偶源 C，NA 定义
\[
B_C=\frac{\mathbf1_{\{\text{每个完整 FK 分量与 C 偶交}\}}}{g(C)}\,B.
\]
其正性和归一化来自实际第一 replica 在完整分量上的公平符号条件律。此处只支付一个正输入扩展；没有宣称一般多源 current 的完整 colored-FK disintegration 已成立。重复标记的输入关系来自既有 NFK 的精确单 g 归一化。

所有新尺度结论都使用同一 \(\beta_c\)、原完整 Gaussian 核、原 \(V_R,\lambda_R,b_R\) 与全部实 R≥1；本批不需 H/SQ 或 deficit-collapse 前提。若随后在原 H/SQ 反证链使用它们，仍保留原尺度和同一 collapse 家族，不另选好子序列。本批 \(\delta_R=(3-c_R)/2\)，与 RM/LG 的负四阶累积量归一化相差既有因子二。

## 完整独审与角色

Foundation 是 NA 唯一作者。Root 在接收任何 NA 新公式前，自行完成并冻结 23 件旧源准备，实际独立 fresh 范围为 1810 LF；其中既有 NFK、MPK、WS 全文及 GW/H2/BI 指定段落有明确区分。后续 243 LF 重读完全落在该范围中，不再增加 distinct 数。

Root 收到冻结候选后完整读主稿 201 LF、十项审查请求与贡献/执行账，之后把作者 32 件及独立准备 23 件共 55 件逐身份核验并按原字节归档，最后完成 107 LF 全审。该顺序没有倒写成“首读前即已完成全部字节归档”。审查逐条重建 NA1–17、未编号论证、边界和全部限序，结论为 **PASS，必改 0**。这是 1 票 NA 非作者审查、0 票祖先审查；root 没有给作者新证明或修补。

作者 32 件、完整审稿 63 件与两份 canonical 均保持原串；canonical 没有加行政前缀或改公式。原 source preparation、初次定位/显示问题与角色账原样保留。同名角色只在各自来源会话内解释，不把并发会话的 /root 当作本链 root。

## 三份有界来源接入

[θ 旧源准备](../input/natural-prefix-errors-and-deficit-scale/theta-source-preparation/source-preparation.md)是 NI 对已有成果的去重核对，53 件，fresh 4269 LF、disjoint retained 128 LF、copied unread 258 LF。Root 仅完整读其 91 LF 备忘，不继承这 4269 LF。它说明 H 下已有逆对数 θ 下界；原固定严格增长条件能给 θ 下界，但不能重选 SQ。SCC 的碰撞在四流增广律，LM 是独立 IIC 参考律，均不能把碰撞下界直接变成物理 \(\delta_R\) 下界。GHSC 的归一化量也不与此处 θ 混同。该准备没有新数学票。

[Primary 有界核查](../input/natural-prefix-errors-and-deficit-scale/primary-frontier-check/memo.md)由 transport 完成，7 件可发布账与备忘；8 个外部原返回只记身份、保留在独立缓存，不在本次仓库重复发布。三次强检索共九个查询及指定版本、定理/摘要范围分别记录。Duminil-Copin–Panis 在 3D 的指数存在时上界不支付严格不等式或指数存在；所核 Panis 近临界及相应多点估计有明确 4D/高维适用范围；最近平面场结果亦不转成 3D 结论。Root 完整读 42 LF 备忘，没有据此自称新读全部论文。这个有界结果不是对所有文献的不存在性证明，原目标没有靠检索闭合。

[SSW 已发表来源接入](../input/natural-prefix-errors-and-deficit-scale/ssw-intake/intake.md)由 transport 在 adb560e9319e3dd451c24187cd8e14757efb0d3d / true tree b2f5bf945fd63ff03847a0c6a312e7f1be9faea8 固定读取。主293 LF、审119 LF、报告81 LF，共493 LF；root 完整读 intake 93 LF，不继承祖先 LOC/FH/SG/P45 全文审查。9 个文件的 9 层实际目录路径身份已独立复核，19 次 GET 如实保留。

SSW 将真正单条多源 current 的固定窗口联合律转成原 NS 初段 loss 的无条件消失；第二色真空窗口的依赖保留。它得到全实尺度上存在某个无速率 horizon 增长，而不是任意幂次 horizon 或宏观窗口控制。原 completed measure 中的 early χ 消失；晚期 χ 仍未付。SSW 不依赖 NFK 的自然输入共核可行性，本批没有把两条来源路线偷接。SSW 此处的初始有限测度 Γ 与 MI 的增广差额 Γ 是不同对象。

## 发布边界与下一自然批次

开始准备时实际 main 为 0c7f9cd6f8fe60090d97f31fb9605d104a560dd3，commit.tree 为 c517df940e459cd5072ba3be092e00319349a53a。自上一已验证 HR commit 有 13 个其他 unit 叶子变化，0 个本 unit 变化。该比较只读路径和三份导航，不采用那些未读的新数学。旧同 unit 后台是否全停仍未知，已观察过的并发发布不忽略。

[上一 HR 实际回执](../input/natural-prefix-errors-and-deficit-scale/iic-hit-conditioned-restart-boundary-publication-receipt.json)在本批导航前已原串归档：实际 commit e5b463fdab81ad0e6de160d8142e42d6b302229d，127 次固定提交全文 GET、0 错误/重试，全部 bytes/LF/CR/SHA256/Git blob 及局部原串一致，回读时间 2026-10-09 12:34:29 UTC。其 1 次非强制 expected-SHA 更新与 1 次上传前导航衔接均有实际账；不是预定回执。

本批计划 176 原生冻结文件、2 canonical、9 行政/导航/实际上一回执文件，共 187 个路径，184 新路径、3 处仅插入导航。先复核每个原件与真实当前 parent，再上传、用实际 expected SHA 非强制提交；未声明的所有 mode/type/blob 叶子必须保持。仅在实际成功和全部不可变正文回读后另建本批真实回执。

Root 准备期间有两次本地旧账文件名定位失败，以及一次把已保存 JavaScript 声明误当 eval 返回 callable 的编排失败；均无数学运行、远端写入或原件修改，原错误与修正保留在 source audit/observation。文件名先由 rg 定位后读取，函数按其实际声明执行。普通编排问题不隐去，也不计成数学测试失败。

FKM 固定重复标记的 whole-record 稿171 LF及其完整非作者审稿75 LF已另冻并完整接收，将在下一自然批次采用；本批不借它来支持 NA 的先前证明。一般非重复四标记共核问题由作者与另一位候选前独立准备的审者分别推进。另一条新路线检查原 Gaussian 四点亏损的累计尺度约束，尚无结论。

本轮新数学程序、枚举、随机/符号计算、proof assistant、received helper 和外部消息均为0。元数据脚本仅处理身份、精确归档和发布，不作数学证据。原固定纯幂、全部实网格、唯一非零 S′ 场、全部矩与完整 Möbius 共形性的目标仍 **OPEN**。
