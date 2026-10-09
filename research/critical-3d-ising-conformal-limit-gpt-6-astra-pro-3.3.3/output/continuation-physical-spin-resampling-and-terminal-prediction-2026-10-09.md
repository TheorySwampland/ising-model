# Ising 3.3.3：可见双自旋似然重采样与终端全池预测

本稿是 LN 自然批次的采用层报告，前缀 `physical-spin-resampling-and-terminal-prediction`。原件已在新导航前逐字归档。接入两份已经完成全文非作者审查的对象：L 是**已审查、仍未闭合的研究 checkpoint**；NPF 是旧 SP/HP 预算的直接覆盖推论及其原先验完成费用应用。两者均不解决原始三维临界最近邻 Ising 非高斯共形标度极限问题。

实际只读preparation的 parent commit 为 `1fb99908b04c69c68ff083776abdfa4c26db736d`，该 commit 的真实 `commit.tree.sha` 为 `3f27cfa40fcdfc1e285e91328f964ab8b4983c03`；上一 SR 批真实提交及完整读回回执为 `dc8d8312aa090ba5af615d7c42a2b614e54ba5b9；input/physical-spin-resampling-and-terminal-prediction/retained-selected-prefixes-and-proper-q-root-moments-publication-receipt.json`。这是实际preparation记录；fresh发布父树另据实际更新，不预填成功。最终 LN commit、tree、CAS 与逐文件读回结果应只在真实操作后写入单独 publication receipt。

## 1. 接入对象与审查状态

| 对象 | 原始包及完整非作者审稿 | 此次采用范围 |
|---|---|---|
| [L：可见双自旋似然重采样](../work/likelihood-resampling-and-unpaid-small-probability-tail.md) | 作者原包 30 件，追加 handoff 4 件，transport 完整审稿包 66 件；[完整审稿](../work/review-likelihood-resampling-and-unpaid-small-probability-tail.md)，PASS，0 必改 | L1–13 的实际正输入、共同核、精确双边误差及未付 conditional source-probability tail；不宣称误差消失 |
| [NPF：终端全池接触与非线性预测](../work/terminal-full-pool-contact-and-prediction.md) | 作者原包 33 件，foundation 完整审稿包 61 件；[完整审稿](../work/review-terminal-full-pool-contact-and-prediction.md)，PASS，0 必改 | NPF1–14 的 genuine-padding 覆盖、原先验终端测试和实际完成密度预算；binary flag 障碍只在其明确比较内成立 |

另单列晚到NWA131的23件限定接入后，六个原生包合计 **217 件**，包括其原本存在的重复归档，不做语义或字节去重。另有 **4 个 canonical 正文映射**：两主稿及两完整审稿。原作者稿中“尚未审查”“checkpoint 未采用”等历史语言逐字保留；当前采用状态由本报告和最终审稿提供，不回写过去。此次只有原本两张完整非作者审票，编辑工作不增加证明、审稿票或祖先票。

## 2. L：实际正输入下的完整似然插值，Q 侧尾部仍未支付

保持原四个有序物理标记 \(U=(a,b,x,y)\)，仅在源集合中取对称差：\(A=a\triangle b\)、\(X=x\triangle y\)、\(C=A\triangle X\)。底层 η 是两个独立的原临界自由自旋副本。给定这两个**完整可见自旋**后，合法边上的独立 coin 参数为 \(1-e^{-4\beta_c}\)。令 \(r_S=\mathbb E[\mathbf1_{F_S}\mid\sigma,\tau]\)、\(g(S)=\mathbb E r_S\)，实际输入是正密度 \(h_A\eta\) 与 \(h_C\eta\)，其中 \(h_S=r_S/g(S)\)。这不是给定 current/history 后的公平着色 overlap 律。

取 \(a_{n,U}=1-(1-r_C)^n\)，共同核以该概率输出新采样的原 \(Q^U\) whole proper-T 记录，否则输出 \(P^U\)。若 \(d_U=\operatorname{TV}(P^U,Q^U)\) 采用 event-supremum 约定，精确条件误差为

\[
e_{P,n}^U=d_U\,\mathbb E_{h_A\eta}[1-(1-r_C)^n],\qquad
e_{Q,n}^U=d_U\,\mathbb E_{h_C\eta}(1-r_C)^n.
\]

这是一个真实统计核，不声称有限算法能判定完整连通性。目标保持整个 proper-T 记录、查询整数幅值及普通完成的末次回答；不读取下一个分离 target 的答案、不条件化成功。重复标记、空源和零误差支路仍在原完整 Gaussian 求和中。

L 的实际进展是保留全部可见似然后的精确误差核算。条件 coin 的乘积关联性支付了正交叉矩 \(B_R^{\rm coin}\le H_R^{\rm GN}\le Z_R\le C R^{-2/3}\)，从而 \(E_{P,n}\le nB_R^{\rm coin}\)。这里条件 Bernoulli 关联性不是 current FKG，且 GN/PSK 的源求和机制保留旧归属。

Q 侧准确未付量是

\[
T_R(n)=\frac1{c_RV_R^2}\sum_U W_4(U)\,\mathbb E_\eta[r_C(1-r_C)^n],
\quad c_R=3-2\delta_R.
\]

它是原 proper-Q **输入自旋实验**的期望，不是原 Q 历史占据或完成加权概率。L10 给出实际可检验的充分条件：若 \(n_RB_R^{\rm coin}\to0\)、\(L_R(\epsilon_R)\to0\) 且 \(n_R\epsilon_R\to\infty\)，则这族核的两个无权误差消失；当前没有支付这组条件。自动计数界 \(T_R(n)\le M_R/(n+1)\)，其中 \(M_R=W_R^4/(c_RV_R^2)\)，与旧大界 \(nZ_R\) 不能同时趋零，因为原模型中 \(M_RZ_R\ge c>0\)。**这只否定两条 majorant 的组合付款，不证明实际误差不消失，更不证明最优物理自旋核有正误差下界。**

每个固定 R 的 \(n\to\infty\) 极限返回旧 PSE sampler；它不给随 R 的统一速率。就本L可见双自旋核而言，共同完成权重下，误差系数乘以 \(\int W\,d|P^U-Q^U|\) 的恒等式仍保留该未付量。无权 TV 小不能直接支付增长的完成权，也没有把 selected physical spin 识别为新采样记录或自旋。

## 3. NPF：原普通完成下的全池覆盖与新采样终端对象

保持 SP 的真实两色 NS 普通完成记录 β、物理 exposed core \(A_\beta\)、查询边 \(F_\beta\) 与终端图 \(H_\beta=G\setminus F_\beta\)。完整可能暴露池 \(E_\beta=A_\beta\cup V(F_\beta)\) 包括孤立顶点。查询到 core 外的边必为 double-even；其 genuine integer-current union padding 独立，参数 \(p=\tanh^2 J\)。

对固定终端测试组件 C，若 C 与 core 相交则命中必然；否则由恰好 b 条 core-to-C 查询边给出命中概率 \(1-(1-p)^b\)。因此真实 padded 命中概率至少是 \(p\mathbf1_{C\cap E_\beta\ne\varnothing}\)。将此直接代入旧 SP9 的精确亏损预算，令 ℓ 为原方差损失、h 为全池 hitting form 除以原 V，得

\[
\mathbb E_μ\ell+p\mathbb E_μ h\le\delta,
\qquad \mathbb E_μ(\ell+h)\le\delta/p,
\qquad 0\le\ell+h\le1.
\]

旧 HP 的完整非线性预测比较 \(q^{\rm full}\le h\) 随即给 \(\mathbb E_\mu\ell+p\mathbb E_\mu q^{\rm full}\le\delta\)。这里的自旋是在终端记录固定后、在实际 \(H_\beta\) 上**新采样的自由零场自旋**。不把一般 nonlinear prediction 的 Bernoulli thinning 当定理；覆盖先作用于更大的真实 current hitting form。HP 的有界坐标包络还给指定 Lipschitz/非单调非奇观测函数的条件均值方差上界，不给所有信息量或观测函数内置 supremum 的控制。

原 target marks 仍取初始 \(\pi(x,y)=w_xw_yG_G(x,y)/V\)。设 \(r=G_{H_\beta}(x,y)/G_G(x,y)\)，u 是可行时在终端图上 pair-plus-vacuum 接触全池的概率；\(r=0\) 时用 cemetery 失败标记 u=1，不定义零分母 current。置 \(z=1-r+ru\)，则 \(u\le z\) 且 \(\mathbb E_\pi z=\ell+h\)。这一实际原先验取消给 \(\mathbb E_Pu\le\delta/p\)，没有重调为终端 pair prior。

任意实际完成正测度 \(\mathfrak F\) 对整个原记录的投影密度 \(j\le B\) 时，NPF13 支付终端 u、z 和 \(\ell+q^{\rm full}\) 的积分，均不超过 \(\min\{\mathfrak F(1),B\delta/p\}\)。CD 的末次 overshoot、普通未来完成、SNC 的固定 bounded sector 及 LH 的 normalized minimum lift 均保留。不能把按新采样终端对象再次筛选后的条件律仍称自由律；那需要扩大空间后的另一个密度界。

当正 LH hit 质量 m 在固定 sector \(\xi\le K\) 下保持正时，旧 auxiliary flag 恒为 1，而丢弃它后新采样的终端原 target 测试成功概率至多 \(\min(1,K\delta/(pm))\)。由此得到的 \((1-K\delta/(pm))_+\) 下界，**仅是这两个 binary flag laws 的 TV 下界**。它不属于原物理自旋实验的最优模拟误差，也不排除其他合法 transport。LH 的 earlier graph、switched source、原第二源因子、exterior factor、target 权与完成分数仍全部未被终端重采样取消。

## 4. 本批之后的准确前沿

L 留下的是原正输入中小 \(r_C\) 的实际 source-probability tail，以及与真实 \(d_U\) 和增长完成权的联合控制。NPF 则说明：正 auxiliary source-hit 质量不能通过上述字面终端重采样直接变成正预测能量；原普通完成下的新自由场全池预测已有小上界。两项不能混合为原 physical selected-spin 条件律的结论。

SRP 和后到 CMT 等结果不倒写成 L/NPF 的冻结前提。NPF 作者明确未读未用 SRP；其审者虽有 SRP 作者角色，也将其排除在 NPF 证明输入外。后续若采用这些来源，须另列新正文、实际读取与语义接口。原编辑阶段没有新读或采用SRP/CMT主稿；root后到NWA另列第5节，不倒写两稿前提或继承他人阅读。

原始正宏观非 Gaussian 幅度、合法 native probe 正下界、selected-spin 条件接口、尺度极限唯一性和共形协变仍 OPEN。下一步应估计实际 conditional source-probability tail 或支付明确的源/图/历史条件律变换，而非重命名未付费用。

## 5. 后到 NWA131 的单独采用：特定全 FK 核的原完成误差已付

[限定接入](../input/physical-spin-resampling-and-terminal-prediction/own131-intake/intake.md)固定于实际远端 `c1ecca5bb95e9095b6492eb96020f989ca8e3f83` / true tree `2724b9a95a7d974824f96b35d153511cee882c05`。foundation 完整新读 NWA 主稿、完整审稿和报告共488 distinct LF，7次固定GET；本root完整读其102LF接入说明，不继承这488LF为root阅读。NWA原完整审票不在本批重计；source-thread `/root` 与本会话同名不等于同一作者或审者身份。

NWA 的输入保留 GN 的完整 colored-FK 信息，包括 Ω。对实际全整数 current，x≠y 时 P^U 与 Q^U 由第一色源奇偶互斥，x=y 时相同；proper-T 的 cQ=RP 不能扩展到这些全current。在 F_C 分支输出新Q、在 F_A\F_C 分支输出新P的统计核给出两项误差正测度，每项无权质量 ε_R≤CR^(−2/3)。这不是在线算法，也没有把真实输入current当成新采样输出。

同一个 actual answered loss 和普通未来完成保留 Σd≤1_Aξ。误差 ν_P、ν_Q 的 ξ 加权总质量分别由 m_R=E_p[fξ] 控制，并且 ξν_Q=cfQ_R≤cQ_R；没有声明 full Q≪P。借原LC14和proper-Q根二阶矩，对固定0≤r<2，完成误差的a^r加权全变差不超过 (1+2/(2−r))2160^(r/2)m_R^(1−r/2)。这是有限完成正测度的全变差，不把可能不等质量的测度除二称概率TV。任意未控增长权和r=2端点未因此支付。

在原SUI的同一E_η上取已许可p∈(1,3/(3−η))，m_R≤C R^[−(2/3)(1−1/p)]；对应r阶时钟误差再乘指数(1−r/2)。特别在同一原E_(1/2)取p=7/6，质量界R^(−2/21)、一阶时钟界R^(−1/21)，不另加H假设、不制造选集交集。这项特定完成误差改善应予采用，不能继续笼统称其完全未付。

该结果不支付 L 的小r_C尾：L只观察双物理自旋，不能读取NWA所用的Ω/source-feasibility分支。更关键的是，NWA21虽给原目标 |I_R−Ĩ_R|≤m_R，Ĩ_R中仍有原P目标项；Ĩ_R→0尚未证明。NPF新采样终端预算也未消去该原目标响应、earlier graph、源因子和历史条件。后到NWA在此单列，不回填任何L/NPF或旧SRP证明前提。

## 6. root 的实际采用与并发记录

上传前fresh复核已观察实际main c25e2dd9b59b8a53287fd802adf69c496131ef8d、true tree 2d1bbabb4da6b61c744f12258e194afc3d7c546a、14767叶；相对已完整验证SR共16叶变化，其中本unit13。仅三处共享导航基线发生冲突，227个新增目标无冲突、0blob已创建。上文及审计中的1fb99908/3f27cfa4仍是首个preparation的真实历史；现基于此fresh远端导航完整原文重新纯插入。旧六份采用/导航正文与元数据已保存到独立before-navigation-rebase目录，217数学来源原件与4canonical不改。新separated-cycle completed-clock正文此刻仅有叶身份，没有被root数学采用，拟待限定全文接入另批处理。最新父树/CAS及完整远端body读回只在实际事件发生后记录。

原217件和4个canonical已先完整逐字归档，连同上一SR真实回执，共222件，导航尚未改动时验证全部freeze。实际preparation为 `1fb99908b04c69c68ff083776abdfa4c26db736d` / true `3f27cfa40fcdfc1e285e91328f964ab8b4983c03`，2026-10-09 15:45:52 UTC，14757叶；相对已完整核验SR提交只有1个其他unit变化，0本unit变化。3次树GET、3次固定导航GET。旧后台完全停机仍UNKNOWN，后续严格从fresh真父树保护每个未声明叶。

root完整接收L主审215LF、NPF主审203LF、后到NWA接入102LF，共520LF；两份十项请求、作者状态/执行史及审查scope也按实际接收。编辑草稿68+54LF及13LF贡献执行账已完整读，后续重复显示不新增distinct阅读。初次错误账本文件名只产生一次只读lookup失败，随后rg定位并完整补读，无未解决语义遗漏。root新增证明0、采用新增审票0；两份已完成独审仍各一票。

原六件编辑草稿保持不改，freeze SHA256 `839be4190b4bb11a4308c0727500175fc0d4dc15f67f792aaf74531ac50c3a78`；编辑包不计217数学来源原生件，不充当新数学前提。当前只是实际准备证据；本LN的CAS和完整body读回在真实成功后另生成回执。原始目标OPEN。
