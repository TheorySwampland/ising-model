# PRA-v1 完整非共同形成审查：可预测根质量与倒数分配费用

## 1. 结论、对象和角色

**结论：PASS within the exact stated mathematical scope。** 本票接受冻结正文 PRA1–27 以及全部未编号论证所实际证明的结论：在原始双 prior 概率 \(P_R\)、每个已经允许的固定有限实际 cap、同一严格记录尺度族 \(E_{5/4}\) 上，原完成样本的倒数质量加权二次分配费用满足显式 \(O(1+\log\lambda_B)\) 界；由此支付原倒数门内的二次分配费用。整项费用的门外部分、正质量比例、原 native 正响应以及原始共形极限问题仍未支付。

审查人为 /root/explore_activation，候选唯一新作者为 /root/explore_occupation。本次审查开始前，我未接触 PRA 目录、正文或形成公式；实际首次身份访问为 2026-10-12T13:27:43.620878Z，首次正文显示在 13:27:47 UTC。原作者冻结于 13:25:37.760475Z。Root 此前已收到作者形成后的公式；这项已披露的 root 接触不被称为盲态，也不转化为我的冻结前接触或共同形成。

我曾是 AFN、RADM 和 AGO 的完整非作者审者，也是 MWA、RRC、BCO、RPC 的作者、ICT/RGT 的作者或共同作者，并做过 P64 来源接收和后置探索。这些旧角色全部保留。本轮未形成、建议修补或替作者补写 PRA 的新证明；本轮直接来源阅读不产生 AFN、IFM、RADM 或更深祖先的新票。此前的 \(\upsilon\) 探索已独立封存，不是 PRA 的前提或形成贡献。

最终发现清单为：**mandatory 0；optional 1；blocker 0；作者审后修补 0。** 唯一 optional 为 §8 的冻结摘要记号观察 PRA-O1，数学主文无需修补。此票可在作者保持全部冻结字节的情况下接收。报告及来源账实际全文自读、最终冻结和最后守卫分别记录于随附 freeze；本报告不预记 root 接收或出版。

本审查对象严格绑定以下原文件。三者均 CR 0、final LF true；完整五身份另见 source-ledger.json。

| 对象 | 字节 / LF | Git blob | SHA256 |
|---|---:|---|---|
| PRA 主文 | 22603 / 297 | cba5ce8c35f88835d920451daf636b6a3e31e14b | 9ee1d7797d9c4ce93a53b30f665353e233905aafa7987080d5a549a9c274ac14 |
| PRA 作者来源账 | 36468 / 653 | 776b9749ac4c8c67893321c49cef429650bd5b16 | 993f66bab8177ce09994e2a5e8e96bf829fff5c0128a3e1a9b7c8fed7a83692d |
| PRA 作者 freeze | 13544 / 285 | 36757db74320980f905a5fad27dc1debbe72fa49 | 956cf6cde44bc0ac3a946082250ac444d219cc2b197bef402ef488abafe6e833 |

正文位于 occupation/predictable-root-mass-allocation/predictable-root-mass-and-reciprocal-allocation-cost.md。本票覆盖全部 297 LF，不仅覆盖摘要或最终主张。

## 2. 实际阅读、直接来源和来源采用层级

本轮亲自完整读取 PRA 主文 297 LF、作者账 653 LF、作者 freeze 285 LF，共 1235 LF。主文分 1–155、156–297 显示；来源账分 1–220、221–440、441–653；freeze 为 1–285。三件全部读完不晚于 13:28:06 UTC。没有显示裁剪、补读失败或未显示的正文段落。

本轮另亲自完整读取以下六份数学主文及匹配完整审稿，共 1409 LF。这里的“完整”属于我本次实际显示与阅读，不继承作者或 root 的读域；AFN/RADM 是旧完整接触后的本轮重读，IFM 主审是本阶段首次完整亲读。

| 来源 | 本轮完整 LF | 实际完成上界 UTC | 直接采用的合同 |
|---|---:|---|---|
| IFM-main | 267 | 13:29:00 | 原 \(\mathsf D_R\)、同一 \(E_{5/4}\)、原实际第一费用的倒数门预算、实际 cap 与解析截断的区别 |
| IFM-review | 143 | 13:29:11 | 与 IFM 正文匹配的完整非作者审查、形成接触史、已付与门外未付范围 |
| AFN-main | 236 | 13:29:22 | 原双 prior、第一 current 的证明用 FK 完成、\(\mathsf D_R\le A_R^{-1}\)、\(EA_R\le2\lambda_B\)、Gaussian 比较、原完整投影 |
| AFN-review | 234 | 13:29:32 | 上述主文精确冻结范围、旧完整审查与未付边界；我不因此新增一张 AFN 票 |
| RADM-main | 308 | 13:29:44 | RAD7–10 原损失、非负 coarse 投影、查询原点已在根簇内、度数时钟；RAD19–20 初始矩及 RAD30 原二次费用恢复 |
| RADM-review | 221 | 13:30:39 | 主文与历史更正的匹配完整审查，特别是 before-answer 根连通与 \(L_k\le\xi\) |

作者新 sources/ 副本、既有原冻结位置及作者实际使用位置均由字节比较核同；12 个主文/来源账到其六份旧 author/reviewer freeze 的身份绑定也独立核对。旧来源账与旧 freeze 本轮只按 JSON 身份绑定解析，未把这种元数据解析伪称为新增祖先全文语义审查。更深的 FM、OPRM、ICT、AGO、LC、P57 等按上述已审直接合同引用；不继承任何一位旧审者的深读或票。

AFN 两件还经已存 GitHub connector 原回执重新解析：固定 TheorySwampland/ising-model 的 2938750acc8837ad139cbce76a253fb0838974cd，canonical 路径分别在本 unit 的 input/physical-fk-fees-boundary-colors-and-gate-range/afn/ 与 afn-review/。严格 base64 解码前仅移除 400 与 539 个 ASCII 传输空白，完整解码字节与当前亲读正文完全相同。IFM/RADM 使用精确本地冻结绑定，未把 AFN 的提交号强加给它们。本轮远端 GET 为 0，旧回执读取不冒称新的远端当前状态核验。

作者更正记录 55 LF 和回执 schema 恢复记录 82 LF 于 13:34:29 UTC 后实际全文读取；全部五处旧/新行另独立比对。当前完整候选、直接数学源和这两份历史记录合计 2781 LF。715 LF 初始身份账、两份旧回执、六个祖先 freeze 等仅作指定元数据解析，单独记在完整来源账内；没有把这些范围计入 2781 LF。

## 3. 原测度、完成与停止合同：PRA1–8

PRA1 的 \(\lambda_B=F_R(0)\) 与 \(\lambda_M=V_R/W_R\) 必须分开。\(V_R\) 是原 Gaussian 两点二次型，\(\lambda_B\) 是最大行和尺度，二者只有 AFN 已证的 \(\vartheta_0\lambda_B\le\lambda_M\le\lambda_B\)。本票所用 \(\lambda_M\) 始终按 PRA1 的这一明确公式解释。PRA1–2 没有更换原 source/target prior，没有把目标点变成 current source，没有删去物理标签重合。

PRA2 使用 \(\pi(a,b)\pi(x,y)P^{a\triangle b,\varnothing}\)。附加的实际记录、heavy、第二答案和计数、掩码等是总质量一的原概率扩张，因此可把仅依赖原输入的 \(\xi\) 矩和根质量矩沿用到这份 \(P_R\) 上；这不意味着记录与输入独立。这里没有 \(c_RQ\)、tilt、条件新概率或改变 source prior 的步骤。

PRA3 对每个固定已允许有限 cap，沿用 \(k<\nu\le T\)、\(h_k^+a_k\le L_k\le\xi\) 和 \(\sum h_k^+\le Z_0\le\xi\)。审查特别确认没有使用已被 RADM 作者撤回的 \(L_0=Z_0\) 或 \(L_k\le Z_0\)。后续 \(N\) 是公式内非负和的解析截断，不是实际 cap；文中任何 \(N\uparrow\infty\) 均不授权 \(\Lambda\uparrow\infty\)。

PRA4 的 \(A_R\) 是同一原完成样本中两原根 full positive union 的 Gaussian 质量，重合只计一次，保留正偶边和 singleton。证明用 \(\zeta\) 只完成第一 current，概率参数和物理 full coloring 核不同；它只用于 AFN 的倒数变量 \(\mathsf D_R\)，且在进入实际费用前已条件平均。候选没有把它替代原 full physical kernel，也没有宣称 \(K_a=K_b\) 或 current root 等于证明用 FK root。

原根至少包含 \(a\)，Gaussian 权重严格正；所以 \(0<A_R\le W_R<\infty\)，\(\mathsf D_R>0\)，所有后续倒数和对数都有原支持内意义。AFN 的 \(A_R,S_R\le W_R\) 同时给 \(\mathsf D_R\ge(2W_R)^{-1}\)，候选仅在讨论失效费用时使用这个粗界，未把它变成统一改善。目标 prior 仍被完整保留。

PRA5 的 \(EA_R\le2\lambda_B\)、\(F_R(u)\le\lambda_B\)、Gaussian \(\vartheta_0>0\) 来自 AFN 主审合同；\(E\xi^{5/3}\le C_\xi\) 只在同一个 \(E_{5/4}\) 上来自 RADM/IFM。这不是把 \(E\xi\le3\) 当作 UI。所用 Gaussian 和比在全部实 \(R\ge1\) 上成立，因而把该和比用于 \(\sqrt2R\) 无须额外记录尺度族交集。

PRA6 是非负实际积分 \(\mathcal C(G)=E\sum h_k^+a_k\mathfrak t_kG_k\)，\(\kappa_D=\mathcal C(a_kw(z_k)\mathsf D_R)\)。它确实含两次分配；新 score 可无界，所以不能把旧有界 ordinary 比较或第一费用总预算 3 直接套到它上面。作者明确以截断/缩放扩张非负积分，下面的证明也实际保留了这一步。

PRA7 的关键不是给完整 \(A_R\) 宣称可测，而是定义不同的 \(M_k\)：根 \(\{a,b\}\) 与从开始到当前 \(k\) 已选出的查询原点的不同顶点 Gaussian 质量。当前 \(z_k\) 在其答案之前已被选择，故 \(M_k\) 也已确定。重复顶点只计一次，\(a=b\) 只计一次；不包含任何未来查询原点。

RADM 的原 genealogy 合同覆盖“已经选择当前原点、尚未读当前答案”的时点，并覆盖 double-zero 查询。已有旧奇边路径、固定实际第二 current、已读第一整数及实际记录，在 \(\alpha_k\) 的支持内仍被恢复；每个这些原点仍在同一个完成样本的根 union 内。因此 PRA8 的 \(0<M_\circ\le M_k\le A_R\le W_R\) 是该条件支持上的逐样本比较，不是均值推测。没有在零概率历史定义正后验的要求；未使用项按原约定置零。

## 4. 条件投影与调和预算：PRA9–13

本部分是候选新增实质步骤。审查确认其输入没有把全局矩冒充罕见实际历史后的条件矩，也没有要求不同 \(k\) 的 coarse fields 自成一个 filtration。

PRA10 中的 \(\alpha_k=P_{D_k}^{A_k}\) 必须是原 heavy 后的真实剩余第一源律，条件中保留完整实际第二 current 与已读第一整数。这里源集合 \(A_k\) 不是标量根质量 \(A_R\)。原 \(\varpi_k\)、\(\omega_k\)、真实命中分数 \(\mathfrak t_k\) 和 \(\bar d_{C,k}=(\omega_k/\varpi_k)E_{\alpha_k}\mathfrak t_k\le1\) 均未变更。

由于 \(M_k\) 在这个 coarse 条件下固定、每个有支持的完成又有 \(\mathsf D_R\le M_k^{-1}\)，才可得
\[
\frac{\omega_k}{\varpi_k}E_{\alpha_k}[\mathfrak t_k\mathsf D_R]
\le M_k^{-1}\frac{\omega_k}{\varpi_k}E_{\alpha_k}\mathfrak t_k
\le M_k^{-1}.
\]
这里没有先把 \(\mathsf D_R\) 或 \(A_R^{-1}\) 移出条件积分，也没有断言该原后验的倒数期望统一为 \(\lambda_M^{-1}\)。

PRA11 可按作者给出的等价顺序审查：先在完成样本的非负积分内以 \(M_k^{-1}\) 支配 \(\mathsf D_R\)，再把 coarse score \(a_kw(z_k)/M_k\) 用 RAD9 投影。有限解析 \(N\) 时得到
\[
\kappa_{D,N}\le
E\sum_{k<\nu\wedge N}h_k^+m_k\bar d_{C,k}\,
a_k\frac{w(z_k)}{M_k}
\le E\sum_{k<\nu\wedge N}h_k^+a_k\frac{w(z_k)}{M_k}
\le E\!\left[\xi\sum_{k<\nu\wedge N}\frac{w(z_k)}{M_k}\right].
\]
第二步只使用 \(m_k\bar d_{C,k}\le1\)，第三步才使用 \(h_k^+a_k\le\xi\)。最左原积分有两次分配，中间为 \(m_ka_k\)，没有少计一次 \(m_k\)，也没有重乘 heavy 概率、第二答案因子或损失。

对于可能无界的 coarse score，先对该 score 逐项截断，再用 RAD9 的非负扩张；有限 \(N\) 也保证求和次序无额外障碍。所有极限只用非负单调收敛。后面的均值估计给有限结果，不是先假定可积性再反用投影。

PRA12 的度数计算也保持同一样本：原算法每条边最多查询一次，\(\mathbb Z^3\) 的每个顶点最多作为查询原点 \(\Delta=6\) 次。初始根原点的全部贡献不超过 \(\Delta\sum_{z\in\{a,b\}}w(z)/M_\circ=\Delta\)。两根重合时，此等式仍按不同顶点集合解释。

其余不同原点按首次出现排列，权重为 \(v_i\)，累计质量 \(s_i=M_\circ+\sum_{j\le i}v_j\)。某个顶点第一次和以后每次被查询时，分母都至少为 \(s_i\)，因为该顶点的质量已经包含在当前 \(M_k\) 中。因此它的全部贡献至多 \(\Delta v_i/s_i\)，得到 PRA12。若当前原点尚未进入分母，这个关键方向将不成立；冻结定义已正确把它包含在内。

PRA13 的 \(v_i/s_i\le\int_{s_{i-1}}^{s_i}du/u\) 来自区间上 \(1/u\ge1/s_i\)，故总和至多 \(\log(s_n/M_\circ)\le\log(A_R/M_\circ)\)。空查询、只有初始根、重复查询、两根重合以及没有新原点的情形全部在这个证明中覆盖。

有限 \(N\) 的同一样本右边与 \(N\) 无关；令解析 \(N\uparrow\infty\) 就得到 PRA9。即使有无限多可用原点也只用有限 Gaussian 总质量，未引入 \(E\nu<\infty\)、未加权簇体积可积性或原点逃逸估计。实际 finite cap 始终固定。若 \(\xi=0\)，所有相关损失为零，公式无除以 \(\xi\) 的问题。

## 5. 原联合概率下的显式对数均值：PRA14–20

PRA16 正确使用 \(M_\circ\ge w(a)=e^{-|a|^2/(2R^2)}\)，故
\[
1+\log(A_R/M_\circ)
\le1+\log\lambda_B+\log(1+A_R/\lambda_B)+|a|^2/(2R^2).
\]
\(A_R\le\lambda_B(1+A_R/\lambda_B)\) 给前一个对数界。由于 \(\lambda_B\ge1\)，后面以 \(E\xi\le3\) 乘 \(1+\log\lambda_B\) 时没有系数为负的问题。

PRA17 的 \(\log(1+x)\le(5/2)x^{2/5}\) 对全部 \(x\ge0\) 成立：在 \(0<x\le1\) 与 \(x\ge1\) 均有 \((1+x)^{-1}\le x^{-3/5}\)，积分即可。联合 Hölder 的指数严格为 \(5/3\) 与 \(5/2\)，因而
\[
E[\xi\log(1+A_R/\lambda_B)]
\le\tfrac52(E\xi^{5/3})^{3/5}(EA_R/\lambda_B)^{2/5}
\le\tfrac52\,2^{2/5}C_\xi^{3/5}.
\]
该式只消耗根质量的一阶矩，未假设 \(\xi,A_R\) 独立，亦未偷用 OPRM 的高根矩。

PRA18 是原 generating mark 的真实边缘：\(P(a=z)=w(z)F_R(z)/V_R\)。完整 target prior 总质量一，概率记录扩张不改变它。用 \(F_R(z)\le\lambda_B\)、\(V_R=W_R\lambda_M\ge\vartheta_0W_R\lambda_B\) 得到文中的上界。原相同标签和零源情形没有被删除。

PRA19 的常数核对如下：\(t^5e^{-t^2/4}\) 在 \(t=\sqrt{10}\) 取最大值 \((10/e)^{5/2}\)。乘回 Gaussian、再除 \(2^{5/2}\)，给 \((5/e)^{5/2}\)。边缘估计提供一个 \(\vartheta_0^{-1}\)，而把 \(\vartheta_0\) 定义用于 \(s=\sqrt2R\) 给 \(W_{\sqrt2R}/W_R\le\vartheta_0^{-1}\)，总计 \(\vartheta_0^{-2}\)。这只是明确的手工函数求导与代数核查，未执行数值或符号程序。

PRA20 再用同一原概率的 Hölder，得到
\[
E[\xi |a|^2/(2R^2)]
\le(5/e)\vartheta_0^{-4/5}C_\xi^{3/5}.
\]
指数 \(2/5\) 正确地作用在 PRA19 的整个常数上。这里也没有独立性要求或对罕见历史后 Gaussian 边缘的错误推广。

因此 PRA14 的
\[
\mathfrak H_R
=6\!\left\{3(1+\log\lambda_B)+C_\xi^{3/5}
\left[\tfrac52\,2^{2/5}+(5/e)\vartheta_0^{-4/5}\right]\right\}
\]
及 PRA15 的 \(\kappa_D\le\mathfrak H_R\) 常数、指数和量词均正确。常数不依赖已允许的实际有限 cap；这表示每个该 cap 的同一估计，不表示可以移除实际 cap 或修改算法。该结论只在继承的 \(E_{5/4}\) 上声明。

## 6. 真正已付的门内费用与未付补集：PRA21–27

PRA21–22 使用同一完成样本的原门 \(E_{B,R}=\{\mathsf D_R^{-1}\le B\}\)。因为 \(\mathsf D_R>0\)，逐样本 \(1_E\le B\mathsf D_R\) 正确，因而
\[
\kappa_{\le B,R}=\mathcal C(a_kw(z_k)1_E)
\le B\mathcal C(a_kw(z_k)\mathsf D_R)
\le B\mathfrak H_R .
\]
没有把条件事件归一化为新概率，门不必是 coarse 的，实际两次分配与所有 original source priors 均保留。

PRA23 中 \(B_R\) 对每个 \(R\) 是确定且有限的正数；\(B_R(1+\log\lambda_B)/\lambda_B\to0\) 恰好使门内二次费用成为 \(o(\lambda_B)\)。这条新条件不意味着门携带正份额，不控制 \(E^c\)，不改变 inverse gate 的定义。

PRA24 的第一费用界是 IFM20–23 的已付合同，归属正确：\(\mathcal C(w1_E)\le\min\{3,6C_\xi^{3/5}B_R^{7/5}\lambda_M^{-2/5}\}\)。候选没有把它重新记为新定理。若 \(B_R=o(\lambda_M^{2/7})\)，用 \(\lambda_M\le\lambda_B\) 及 \(\lambda_B\to\infty\) 可得 \(B_R(1+\log\lambda_B)/\lambda_B\to0\)，所以两个预算确实适用于同一原实验和尺度族，不涉及另一个族的隐含交集。

PRA25 的例子 \(B_R=\lambda_M^{1/4}\) 给第一费用指数 \(7/20-2/5=-1/20\)；第二费用除以 \(\lambda_B\) 后至多常数乘 \(\lambda_B^{-3/4}(1+\log\lambda_B)\)。两处指数都正确。这仅举出同门同时有两种预算的范围，不证明门在原实际选择密度下有非退化质量。

PRA26 是原非负费用按事件分解，可在扩展实数意义下写出，不作无穷量相减。两个补集都没有被 PRA15 支配：小 \(\mathsf D_R\) 反而对补集折价，不能反向移除它。使用 \(\mathsf D_R\ge(2W_R)^{-1}\) 只能恢复一个带 \(W_R\) 的费用，不能据此声称整个 \(\kappa_w=o(\lambda_B)\)。

PRA27 是 AFN20/IFM26 的原 heavy 恢复式附加同一样本补集指标。\(L_k,1_{\mathscr I_+},p_{\eta_k},q_{\mathrm{op},k},m_k^2,\rho_k,\omega_k\) 保留；\(\theta_{k,>B}\) 把真实 \(\mathfrak t_k\) 和补集事件一起留在原条件期望内，再除原 \(\varpi_k\)。指标小于一和旧真实条件命中合同给 \(0\le\theta_{k,>B}\le1\)，并不提供衰减。

这一步没有用总体命中概率替代逐历史命中，没有先对第二答案/计数缩减后更换第一 current 的剩余源，也没有把 PRA10 的倒数预算误用成不带倒数的 \(\theta_{k,>B}\) 小量。候选在这一界面明确停止，故其新的实际门内进展并未扩大为原全费用结论。

## 7. 逐式覆盖索引与完整性检查

| 编号 | 独立核查结果 |
|---|---|
| PRA1 | Gaussian 定义、\(V,W,\lambda_B,\lambda_M\) 分别保留；正文归一化明确 |
| PRA2 | 原双 prior、目标质量一、全部重合标签与概率记录扩张 |
| PRA3 | 实际固定 cap、\(k<\nu\)、\(L\le\xi\)；未使用旧错误 \(L\le Z_0\) |
| PRA4 | full positive root union、第一 current 证明用完成、正倒数、原样本支持 |
| PRA5 | 直接来源的一阶根矩、Gaussian 比较与同 \(E_{5/4}\) 初始 \(5/3\) 矩 |
| PRA6 | 原非负实际费用；两次分配、无界 score 的截断扩张 |
| PRA7 | 当前原点已选但未答、不同顶点累计量、无未来查询 |
| PRA8 | 同一 coarse 支持内 genealogy、正 \(M_\circ\)、\(M_k\le A_R\) |
| PRA9 | 由投影及调和时钟得到的非负扩展实数界 |
| PRA10 | 实际 \(\alpha_k\)、原 \(\omega/\varpi\)、倒数在积分内先被可测量支配 |
| PRA11 | 有限解析 \(N\)、两次 \(m\)、\(m\bar d\le1\)、最后 \(h^+a\le\xi\) |
| PRA12 | 每边一次、度数 6、initial roots 与重复新原点的不同计数 |
| PRA13 | \(v_i/s_i\) 的积分方向、空和、同一样本终值与 \(N\) 极限 |
| PRA14 | 显式常数 \(\mathfrak H_R\) 的所有指数与因子 |
| PRA15 | 同 \(E_{5/4}\) 的对数界、实际 cap 仍固定 |
| PRA16 | \(M_\circ\ge w(a)\)、\(\lambda_B\ge1\)、对数分拆 |
| PRA17 | 对数幂界、联合 Hölder、仅用 \(EA_R\) |
| PRA18 | 原 generating marginal 与最大行和/平均行和比较 |
| PRA19 | Gaussian 第五矩函数上界与两次 \(\vartheta_0^{-1}\) |
| PRA20 | 联合 Hölder 常数的 \(2/5\) 次幂，无独立性假设 |
| PRA21 | 原完成 inverse gate，未改原概率或选择密度 |
| PRA22 | \(1_E\le B\mathsf D_R\)，门内实际二次费用 |
| PRA23 | 确定有限 \(B_R\)、增长条件与 \(o(\lambda_B)\) 量词 |
| PRA24 | 原 IFM 第一费用归属，\(\lambda_M,\lambda_B\) 的正确方向 |
| PRA25 | \(1/4\) 门的两个不同费用指数 |
| PRA26 | 门内外非负分解，补集没有新支付 |
| PRA27 | 原 heavy、第二答案/计数和真实源律恢复；补集命中率只知 \(\le1\) |

以上索引之外，全部未编号的证明文字、零质量约定、停止与 cap 说明、ordinary 比较边界、来源与形成史、原题 OPEN 声明均已阅读和核查。没有仅凭某个旧审稿的 PASS 取代本轮对 PRA 的逐式判断。

## 8. Findings、作者历史与未决范围

**PRA-O1 — optional，非阻断的冻结摘要记号一致性。** 作者 freeze.json 的 /normalization_and_scope/lambda_M 写成 “C_R/W_R; never identified with lambda_B”，但冻结 PRA 正文没有定义 \(C_R\)，PRA1 及其直接 AFN/IFM 合同明确为 \(\lambda_M=V_R/W_R\)。本票严格绑定 PRA1，未引入另一 \(C_R\) 或改变归一化。建议后续作者接收或出版摘要统一写 \(V_R/W_R\)，并保留当前 freeze 原字节；无需为此修改已冻结候选，也无需数学修补。此项不会改变任何公式、证明、尺度条件或结论；不是新的必要假设。

冻结前作者自行修改了旧主文 LF 57、114、128、238、286：标题措辞；显式写出有限 \(\kappa_{D,R,N}\)；“不增加额外 heavy 概率”的表述；把错误的 IFM24 引用改为实际沿用 IFM20–23；把未发送证明的陈述限于作者自己的可知范围。13:34 后完整读了 55 LF 记录，并在 13:36:47 前独立重建全部五处 diff，完全相符。297 LF 旧全文本本轮只比对差异行，没有冒称重新全文读旧稿。上述均发生在作者 freeze 前，不是本审者修补；编号公式或 bound 变化 0。

作者历史还保留一次 schema 检查失败：起初把不存在的 structuredContent.canonical_path/html_url 当作接口字段，得到 null；后来用原回执 outer repository/ref 与 structuredContent.display_url 正确闭合。82 LF 恢复记录已完整亲读，原 null 账未覆盖；本次独立严格解码并核同，没有重演这一失败。本次审查的工具/显示/身份检查失败为 0，不把作者旧失败删去或改记为本轮事件。

另有作者旧 root 摘要把解析 \(N\) 与实际 cap 混写后的发现与回报，已在作者账内保留。这是原摘要的行政历史，不是对 IFM/PRA 冻结数学正文的更正；我没有为了本轮重开该摘要的来源采用。IFM/RADM 旧审查披露的更早来源更正也保留其旧身份，不新增祖先审查票。

本票接受新增的“可预测不同原点质量 \(\rightarrow\) 原条件倒数支配 \(\rightarrow\) 调和二次费用”步骤。AFN 的完成与第一根矩、RADM 的原查询 genealogy/条件投影/初始矩、IFM 的第一费用 inverse gate 仍分别归原来源。没有全库优先权或不存在其他等价结果的断言。

必须继续保留的未付项是：实际第一费用的 inverse-gate 补集、实际二次费用的补集和整个 \(\kappa_w=o(\lambda_B)\)、门的真实选择正份额或联合非回避、逆因子的 UI、未加权时钟或原点逃逸、任意历史后的条件矩、实际 cap 移除、普通比较的最终校正以及原 native 正响应。原 full physical kernel、原算法、原 source/target prior、原 \(\lambda_B\) 均未更换。

原始问题——三维临界 Ising 模型的非高斯共形标度极限——仍为 **OPEN**。这是一份 PRA-v1 的完整独立非共同形成审查：最终冻结后只新增本候选一票，祖先新增 0 票；一个 optional 记号观察仍随本票保留，mandatory、blocker 与作者审后修补均为 0。

## 9. 执行与冻结边界

本轮仅在 activation/review-pra/ 新写文本、JSON 和身份元数据。Python 仅经 uv run --no-project python 执行自写的路径、文本、JSON、base64 和字节/hash 操作。数学程序、CAS、枚举、模拟、proof checker、received-helper 正文读取/执行/import、Git CLI、远端 GET/写入、外部消息和旧件/其他 unit 编辑全部为 0。队内送达状态消息不等于外部发送。

13:36:47.174332Z 的独立守卫涵盖作者 12 个 freeze 前新对象、作者 freeze 及 28 个已保护旧路径，共 41 个不同路径，五身份及 final LF 差异为 0；12 个源冻结绑定与 2 个 AFN canonical 回执也全部通过。此后最终守卫将重新比较同一 41 路径及本审查新件，并在独立 freeze 中给真实结果，不从较早一次检查推断后续动作已经发生。

数学分析完成于 2026-10-12T13:37:50.766786Z。本报告写定后仍必须亲自完整自读，再完整自读来源账，最后才生成审查 freeze 并全文读回；这些完成时钟只在实际发生后记入 freeze 或最终回执。Root 和作者的后续接收、任何远端发布及原题解决均未预记。
