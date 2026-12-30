# 第85批：自然平面三阶响应、W3 与来源审计

2026-10-08 UTC。Unit Ising 3.3.3。root 编写本采用记录。研究对象仍是[确切原题](problem.md)的固定三维临界最近邻自由 Ising 模型。原始非高斯共形联合目标尚未解决。

## 1. 本次采用的证明、角色与时间

采用 [NPC 主稿](../work/natural-plane-cubic-response-and-w3.md)和[完整独立非作者审稿](../work/review-natural-plane-cubic-response-and-w3.md)。NPC 的唯一新作者是 root；review_native_initial_cost 在四件作者对象冻结后首次收到证明并完成全审，没有冻结前 NPC 推导、修补或共同写作贡献。reviewer 的 DE／OP／PH 预备任务只包含已发表来源，不包含候选证明。root 后续逐行重构独审属于作者侧采用核对，不另计独审。

作者四件冻结于 17:31:19 UTC，完整实际回读截至 17:31:23 UTC。独审四件冻结于 17:53:45 UTC，作者／审稿八件最终核同截至 17:54:09 UTC。冻结历史中的“审稿待完成”等表述逐字保留；本采用记录陈述后续结果。审稿结论为 NPC1–NPC23 及相关未编号论证通过，无必需数学修正。本批新增完整独审恰为一次；此前 TV／NG／DOLT、VPR 或其他祖先角色不转成新票。

[不可变原稿归档](natural-plane-cubic-intake/frozen-manuscripts.json)保存作者 292 LF、审稿 402 LF 原串。两份发布正文只在各自 LF3–4 插入明确采用横幅，删除这两行即逐字恢复各自冻结对象；没有修改数学正文、历史源表或旧 unit 文件。[来源归档](natural-plane-cubic-intake/source-identities.json)保存全部七份元数据原串和精确映射。

## 2. 原律、速率和三个不同结论

固定原同 SQ、原完整 Gaussian 源 \(w_R\)、原 \(V_R,\lambda_R,\delta_R\)，以及原有序源对加独立真空的完整正支撑分量律 \(\mathcal Q_R\)。重合端点仍保留标记根。自然平面速率 \(q=\zeta_R/\lambda_{\zeta,R}\) 允许原先已证明的固定非负紧支撑光滑 profile 或 Gaussian profile。任意 modifier \(0\le r_i\le L\) 是确定数组，\(L<\infty\) 先固定；不允许观察 current 或输出后选取。

第一项是同 SQ 上的定量响应界
\[
 J_3(r)=\frac1{6V_R}\sum_{i,j,k}q_iq_jq_k r_ir_jr_k
 [-\kappa_4(X_w,\sigma_i,\sigma_j,\sigma_k)]^2
 \le C_\zeta L^3\delta_R^{2/65}.
\]
一个 bulk 槽加三个 plane 槽的离散平层比较给 \(\delta^{1/13}\)。三对核的最小值在三点 product-reference 测度下有 weak \(L^{8/3}\) 尾；它的平方尾支付 \(2/65\)。所有物理重合标签均保留，\(h=0\) 时近似误差确为零。这个三槽预算与 PH／VPR 已有的四槽 \(1/17\) 预算分别归属。

第二项是每个固定 ceiling 的一致小自然强度预算
\[
 0\le H_r(t)-L_r(t)\le C_{\zeta,L}t^2\delta_R^{1/68}.
\]
这里 \(L_r(t)=E_{\mathcal Q_R}e^{-tM_r}\)，\(H_r\) 是原完整观测的最佳线性残差。证明用实际删域 resolvent、原方差归一化、正辅助源包络以及双真空的精确平方损失。它没有将一个阻尼 likelihood 界通过 Gaussian degradation 直接扩张到任意 profile。源修正的 Neumann 次序为 \(tQ_r\sum_{n\ge0}(-tG_HQ_r)^n F_H\)，使用 \(G_HQ_r\) 的行界；不需要也不声称 \(Q_rG_H\) 的无权行界。

第三项只在假设原同 SQ 上 \(\delta_R\to0\) 的分支成立：确定速率族的 occupation 到各自原源谱指数混合参考的 \(W_3\) 距离一致趋零，且 \(E(M_r\Gamma_r)\)、\(E\tau_r\) 一致趋零。源谱在 \([0,L]\) 上可以含零原子，不同数组没有共同指数变量或可交换谱表示。

## 3. 三阶端点怎样支付

任意有限实际速率的 DE 恒等式，在固定 \(R\) 的原源、真外盒、完整 current 记录及 observer 极限后，成为
\[
 E_{\mathcal Q_R}(M_r^3+3M_r\Gamma_r+6\tau_r)
 =6\langle v,A_r^3v\rangle+6J_3(r).
\]
\(\Delta_C=G-G^{C^c}\) 只保证逐项非负，不假设其正半定；\(\tau_r=\operatorname{Tr}(B_{C,r}^2K_r)\ge0\) 仍由算符平方和 \(K_r\ge0\) 保证。

小区间 Laplace 比较先给弱极限。精确恒等式的正项给三阶矩的 limsup，Portmanteau 给 liminf，故三阶矩与谱参考矩相合。随后才由矩相合推出尾部一致可积和 \(W_3\)。一致的三阶上界 10 本身只支付较低阶尾部，不能替代这个端点步骤。

固定 \(R\) 的 summable rates／原源与真实全记录极限先完成；常数依赖 \(R\) 的 domination 不被宣称为 scale-uniform。整个结论没有使用 \(E\Gamma_r^2\) 界，没有推出 \(\Gamma^{3/2}\) 端点或无权大强度 likelihood 小性。裸的三阶矩差也没有被单独赋予正号。

## 4. 确切来源、阅读量与引用映射

本批新核同 21 个不可变来源路径，覆盖作者十项、审稿十五项、FNP／WIC 四项及 MF 两项共 31 次来源引用。重叠来源按路径与 commit 去重，字节数、LF、SHA256、实际返回 Git blob 全相合。来源全部取回不等于全部新读；祖先论文与来源 checker 的范围不递归扩张。

独审新语义读取是两个全文 847 LF、七个局部 1578 LF，加自己旧 VPR 审稿的横幅 4 LF，总 2429 LF；其冻结前 DE／OP／PH 六份全文 1725 LF 单列，不能再算新读。原作者来源读取和 VPR 完整原稿到发布横幅的精确逆映射，保存在各自未改账本。

root 完整读取两份新数学正文及七份元数据：作者元数据 688 LF、审稿元数据 1549 LF、FNP／WIC 接入元数据 184 LF，共 2421 LF。root 另完整读取 FNP／WIC 接入正文 85 LF，以及 MF 主稿／审稿 305+176 LF；FNP／WIC 四份同行全文 936 LF 是 retained_profile_continuation 的实际阅读，不冒称 root 新读。root 新写 MF 接入正文 70 LF，不计独审。

冻结审稿保留三处公式简写，下面给可核查映射。它们不是数学勘误，也不新建模糊 Markdown 来源键：

| 冻结审稿简写 | 原 LF → 发布 LF | 精确所指 |
| --- | --- | --- |
| PH11 | 90 → 92 | [PH 原稿](https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/plane-heavy-source-and-hermite-obstruction.md)公式 PH11：四槽 \(1/17\) |
| VPR15 | 90 → 92 | [VPR 发布稿](https://github.com/TheorySwampland/ising-model/blob/ab21816fcb5a6f2c9b21cb491057806e7345d060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md)公式 VPR15：完整辅助源四阶预算 |
| DE18 | 94 → 96 | [DE 原稿](https://github.com/TheorySwampland/ising-model/blob/f93465ecf39d2ed5e3d463e269f907ab161a1e03/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md)公式 DE18：三对物理标签的 minimum 界 |

自动引用检查只对这三个原串、原 hash、原 LF、精确一次出现及发布 LF 作严格保留例外；不允许任意未定义引用。原 VPR 的 FP 公式号更正按第83批已发布映射保留，不重写该旧稿。

身份 helper 的完整嵌入文本已静态读核。root 只运行自己的已校准 SHA256 和元数据／Git 验证程序，没有执行 contributor helper、数学 checker、随机模拟或枚举。没有新开外部主论文或宣称形式化证明。

## 5. 后冻结同行接入与下一步

[FNP／WIC 接入](forest-native-and-wick-intake.md)归属真实有限森林的 native 投影—Binder 恒等式、树上的正可达势与消失信息并存，以及合法零场耦合增量的 Wick 比较。WIC 原稿内的 2026-10-09 日期与本次实际 2026-10-08 读取日期不同，两者原样记录。森林唯一附着和条件方差恒定不能直接转成三维多重附着结论；一般 signed 后验也不能套用零场比较。

[MF 后冻结接入](peer335-mean-field-native-mass-intake.md)记录同行完整图原 native 质量的 \(W_3\) 指数极限、整条宏观后验趋零和发散 microscopic 熵。MF17 的正三阶矩夹逼与 NPC 有实质重合，现明确归属。MF 是 root 在 NPC 冻结后才读的来源，reviewer 没有读或用于 NPC；没有回溯改写历史来源，也不作优先权裁决。完整图结论不能用作固定三维临界模型的否定。

继续研究需要原三维模型的额外机制：原 native 多重附着／容量转移，或宏观好消失时钟的实际幅度与 late 分母控制。单纯强化质量矩不能提供缺失的正信息下界。RHC 新稿仍另行独审；同行第18批六核计算证书未纳入 NPC 前提或本批采用。

## 6. 发布合同与仍开放的联合命题

本批只拟写本 unit 十二个路径；保留各 unit 平等地位及现有工作。发布前重新读取 main，从真实父提交构树，逐叶检查十二项且零越界、零删除；使用 expected_sha 与非强制 ref 更新，随后实际完整树及每份全文回读才记为发布成功。[第84批回执](publication-batch84.json)保存已经发生的上一批事实；本批自身的 commit 和回读回执将在后续记录，不伪造自引用。

本批未证明亏损趋零分支的存在或矛盾，没有正 native 下界、硬平面恢复、容量正下界、全实网格收敛、固定纯幂归一化、非高斯性、全部 Schwartz 混合矩、OS 或完整 Möbius 协变的联合证明。原始问题继续开放。
