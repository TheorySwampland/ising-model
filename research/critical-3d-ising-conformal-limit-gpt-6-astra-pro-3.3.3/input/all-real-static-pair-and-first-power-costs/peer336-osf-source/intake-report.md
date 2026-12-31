# Peer 3.3.6 B37 OSF：固定原律的外部分量合并合同接收

本报告由 Ising 3.3.3 的 /root/p70_source_recovery 形成，固定来源为 TheorySwampland/ising-model 的 commit 6069f7595c7159faa5e6ecb01a9dc85e15da49ba。**这是完整来源接收，0 份新数学证明、0 张新独立审稿票。** OSF 原作者、原整审者及实际作者接受的身份和范围分别保留；各 unit 按实际假设、证明及来源等同判断。

已接收的实质是：在原 RPF 根响应中，根自身平方与单个外部质量的两项由既有矩界支付为消失余项；剩下一个明确非负的、由实际根合并的不同外部增广分量对质量。它在固定实数尺度有原核下的严格正见证，但 **统一正的原加权宏观下界仍未证明**。这只定位 RPF 的充分根响应路线，不能把整个池的正响应问题等同于该项，也不能把根路线的余项上界改成全池上界。

## 1. 精确来源与实际审查状态

直接固定版本的入口为：

- [OSF 主文](https://github.com/TheorySwampland/ising-model/blob/6069f7595c7159faa5e6ecb01a9dc85e15da49ba/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch37-exterior-coalescence/checkpoint-01-exterior-coalescence.md)。
- [完整非作者审查](https://github.com/TheorySwampland/ising-model/blob/6069f7595c7159faa5e6ecb01a9dc85e15da49ba/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch37-exterior-coalescence/independent-review.md)。
- [实际写作者接受](https://github.com/TheorySwampland/ising-model/blob/6069f7595c7159faa5e6ecb01a9dc85e15da49ba/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch37-exterior-coalescence/author-review-acceptance.md)。

| 对象 | B / LF | 完整 SHA256 |
| --- | ---: | --- |
| 主文，OSF1–11 及全部未编号内容 | 16766 / 168 | a73b53dfadda19a1b9e07c0a4488f72b9552f7bbb1e250e9d1837df317c419f3 |
| 完整非作者审查 | 23296 / 225 | 148c0abfd3233fb023c6557dead141823bea904ebb2dee80ea6a18484cd7bbbe |
| 实际作者接受 | 10679 / 47 | 794c9f7b8663c454382a97d3edf21b74d5bab94dda629b9b3549523f1d811463 |
| 原作者 checkpoint receipt | 10460 / 233 | 4ec9c7860ae765c41781dbfb3abec7fecc16e1ac41b41a0dddba46c2d503af3a |
| 完整审查 receipt | 17817 / 466 | 5f833950cce486cc8791e34de98e2f2f9f6cf78cf1cb66184f75ce2345c1a849 |
| 实际作者接受 identity | 12495 / 295 | b32175a4c2ba4b5490e311aa15e1148f981f91c8d5113f1020ddbf63b61cdf0d |

全部 CR0、末尾 LF。其余四份完整直接载体是作者 ledger 79 LF、作者 manifest 406 LF、审者 ledger 69 LF、原 unit root reception 33 LF。十份全文都已亲读；每份实际本地路径、原固定 ref/path、B/LF/CR/finalLF/SHA256/git blob 均在 [source-identities.json](source-identities.json)。获取记录在 [remote-source-acquisition.json](remote-source-acquisition.json)。

OSF 新证明作者是 peer 3.3.6 的 /root/two_terminal_review，完整非作者审者是该来源会话的 /root/conformal_os_bridge。完整审查给出其全文范围内 PASS：1 张整篇票，0 必改、0 阻塞、0 未决、0 作者或审者补证明；47 LF 接受确为原写作者随后完整阅读整审所得。来源 root 的方向／接收和本次接收各加 0 票。主文头部与原 receipt 的“未审”保留为形成时的真实状态，后到接受另有真实载体，不修改历史。依据：[整审](sources/OSF-review.md)、[接受](sources/OSF-acceptance.md)、[接受身份](sources/OSF-acceptance-identity.json)。

## 2. 原实验、单位与三个不同选择域

取原临界、自由、零场、齐次最近邻 \(\mathbb Z^3\) Ising 律。固定任意实数 \(R\ge1\)，保留
\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
V_R=E M_{w_R}^2,\quad \lambda_R=\sum_z w_R(z)G_c(0,z),\quad
p=\tanh^2\beta_c,\quad \eta=1-e^{-2\beta_c},\quad
\kappa_R=\lambda_R/\sqrt{V_R}.
\]
\(p\) 是真实查询双偶 padding 的正支持概率，\(\eta\) 是原物理核的增广概率；两者不可混同。所有尺度单位均来自原齐次图及完整 Gaussian，不以剩余图的方差或卷积量替换。

\(P_R\) 先独立抽两个有序标记对 \((a,b),(x,y)\)，每对概率为 \(w_uw_vG_c(u,v)/V_R\)，保留全部重复物理标签；随后原整数流的源为 \((a\triangle b,\varnothing)\)。这没有改成 proper \(N_R=c_RQ_R\) 的四点标记有限测度。原 proper 比较的 \(\xi=g(abxy)/(G_{ab}G_{xy})\)、\(c_R=3-2\delta_R\) 仍留在 IRM 的定义及相应分母中，不能借 OSF 消去。

原 nominal NS 流程完成到 ordinary \(\tau\)，原池 \(E\) 包含查询为零的端点。令 \(K=K_a(n_1+n_2)\) 为完整原正支持根分量，按既有有限完整根与 singleton 约定构造，\(A=W_K\)、\(X=W_E/\lambda_R\)。附加的是原完整物理核：原 raw components 上独立公平 overlap 色、原 equal-color 增广硬币、最终 augmented components 上独立公平第一自旋色。记完整增广图为 \(\Omega\)，该扩展为 \(\overline P_R\)，\(U=M_w^1M_w^2/V_R\)，\(r_K=E_N[Uq_K]\)。这里 \(E_N\) 保留完整 precolor 数据，只积分原物理核。[主文 OSF1–2](sources/OSF-main.md)。

| 选择域 | OSF 实际允许的结论 | 不能额外带入的性质 |
| --- | --- | --- |
| 任意有界、非负 precolor \(0\le j\le B\) | OSF4–5 根分解与 OSF7 矩余项上界 | 未给出任意 hidden integer selector 的原 J padding 比较 |
| 再要求完整根记录 \(\mathscr K\) 可测 | OSF8 选中方差恒等式、OSF10–11 的加权外部见证 | 不能把依赖尚未读外部整数或将来颜色的权重提出条件期望 |
| 实际 RPF2 的 \(j^\chi,j^{\min}\)，及其允许的 parity mask | 原 \(J\ge p^2\mathcal R\)，进而 OSF6/9/11 的原标量结论 | 任意整数幅值限制、任意未来 mask、CMU 的一般 uncapped 密度并不自动属此域 |

RPF2 的 \(j\) 来自真实 answered decrements、同一固定 corridor/image、cap/guard、late retained mask 与原 ordinary future；不是 compensator 换到未来 score 上。其可测性利用原整数回答在给定 parity 后具有双方相同的 magnitude 条件律。完整根可测与这一更小的 parity 条件是不同事实，来源没有混用。原有限选择质量 \(m=E_Pj\) 不被改成 1；OSF 所有主响应均未除以 \(m\)。

## 3. 与本人已全文接收的 SP、RPF、GRM 的直接接口

下表是原来源合同接合的接收记录，不是本次新定理。八份 RPF/IRM/GRM/CMU 主文和整审的实际身份与 OSF 原 manifest 中所用八份完全相符。SP 另作为本人已完整接收的原停止／费用合同进行比对。详细全文读域见 [reading-and-roles.md](reading-and-roles.md)。

| 原来源 | 实际原实验接口 | OSF 使用或保留的边界 |
| --- | --- | --- |
| SP2–9 | 原 ordinary 完整整数记录；双流真正终止后在 \(H=G\setminus F\) 的 residual double-vacuum；较粗 parity 条件下双偶 queried padding 独立 Bernoulli \(p\) | 不能在任意 live prefix 将第二残余源重置 vacuum；原 \(E=A_{\bar\beta}\cup V(F)\)，包含零端点 |
| SP8–9 | \(E[1-V_{G\setminus K}(w)/V]=\delta_R\)，以及原查询删除损失与原 vacuum 清除预算之和等于 \(\delta_R\) | 始终同一原 \(V_R\)；不是任何选中 measure 下免费仍等于 \(\delta_R\) |
| RPF4、7–9、13–17 | 原根色响应及实际 root deletion，真实 padding 给 \(J\ge p^2\mathcal R\)，完整 \(K\) 条件下真实外部双 vacuum，选中方差／删除误差 | 只适用其已证明选择域；根路线是充分路线，不是全池全部贡献 |
| GRM10、13 | 全部固定实数尺度的原根第四矩 188，原池第二／第四矩 \(2p^{-2},188p^{-4}\) | 矩阶固定，保留原 ordered prior 与无限齐次 \(\lambda_R\)；不向任意有限删除图套齐次 Gaussian 界 |
| CMU1–5（亦被 GRM 明确采用） | 未选完整 colored-field 边缘为 \(\rho\mathcal B\)，\(E_{\mathcal B}\rho^2\le2\) | 不是 hidden integer joint 的密度，也不是 \(j\)-选中边缘；OSF 先用 \(j\le B\) |
| IRM3、12–18 | 原 all-real 振幅／方差比较；同固定 corridor 与真实保留成本／完成密度；给定 collapse family 下的正质量条件结论 | 未构造 collapse family，也未支付 native 正能量或新的任意实数 family 放置 |

原 Gaussian observer 同 RPF 第 5 节：
\[
(\beta,Y_E^1,Y_E^2),\qquad
Y_z^i=\sqrt{\alpha_R w_z/\lambda_R}\,\sigma_z^i+Z_z^i .
\]
\(\beta\) 是真实 queried integers 及规定 proper history，噪声是原独立标准 Gaussian。OSF 的 \(K,\mathscr D_K,\mathfrak M_K\) 用作潜在物理核内的解析量，不成为新观察信息；没有新增隐藏颜色、外部 raw current 或 root-label oracle，没有更换 seed、确定性剂量 profile 或噪声。OSF 宏观事件也仅保留原 kernel 积分内的一个非负贡献，不重跑 future。

## 4. OSF 实际识别的非负余项

删除实际 \(\Omega\) 中的全部根顶点 \(K\)。\(\mathscr D_K\) 是 \(\Omega\setminus K\) 中与 \(K\) 有实际 open augmentation edge 的不同分量；它们都是根所在实际 augmented component 的外部碎片，overlap 色为 \(q_K\)。设该根增广分量质量为 \(L\)，并记
\[
L=A+\sum_{D\in\mathscr D_K}W_D,\qquad
\mathfrak M_K=\sum_{\{D,D'\}\subset\mathscr D_K,\ D\ne D'}W_DW_{D'}.
\]
此处是**无序不同分量对**。OSF 用同一 outside colors/coins 下的 RPF 删除恒等式，将
\(L^2-\sum_DW_D^2\) 展开为
\(A^2+2A(L-A)+2\mathfrak M_K\)，从而得到
\[
Vr_K=A^2+2A E_N(L-A)+2E_N\mathfrak M_K.
\]
公平根色平均已包含在 \(E_N\) 中；不再乘 \(1/2\)，也没有免费同色 pinning。[主文 OSF3–4](sources/OSF-main.md)。

同一原律下定义
\[
\mathcal R^{(0)}=V^{-1}E_P[jXA^2],\quad
\mathcal R^{(1)}=2V^{-1}E_{\overline P}[jXA(L-A)],\quad
\mathcal C=2V^{-1}E_{\overline P}[jX\mathfrak M_K].
\]
OSF5 给 \(\mathcal R=\mathcal R^{(0)}+\mathcal R^{(1)}+\mathcal C\)，三项非负。原混合全池系数保持
\[
\mathcal T_N=E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2],\qquad
\mathcal J=E_P\frac{j\mathcal T_N}{\lambda V W_E}.
\]
对表中实际 RPF 选择域，OSF6 直接用已有 RPF payment 得 \(\mathcal J\ge p^2\mathcal C\)。这里没有对原全池其他部分给出上界。

## 5. 已支付的消失余项及其真正量词

GRM 的已证明合同给
\[
E(A/\lambda)^4\le188,\qquad EX^2\le2p^{-2},\qquad EX^4\le188p^{-4}.
\]
CMU 的未选完整场边缘给 \(E_{\overline P}\rho\le2\)，其中 \(\rho=\sum_DW_D^2/V\)。OSF 先控制 \(j\le B\)，再对实际联合变量作 Cauchy；不把 \(X,A,\rho\) 假作独立。令 \(c_*=\sqrt{376}/p\)，来源原估计为
\[
0\le\mathcal R^{(0)}\le Bc_*\kappa_R^2,\qquad
E[X^2A^2]\le188\lambda_R^2/p^2,\qquad
0\le\mathcal R^{(1)}\le2Bc_*\kappa_R,
\]
最后一条还使用逐点 \(L^2\le V\rho\)。故 OSF7 是
\[
0\le\mathcal R-\mathcal C\le Bc_*(\kappa_R^2+2\kappa_R).
\]
IRM3 的原齐次比较 \(V_R\ge c_VR^3\lambda_R\)、\(\lambda_R/R^3\le C_0\delta_R\) 使
\(\kappa_R^2\le(C_0/c_V)\delta_R\)。因此在**已经给定的、原定义不变的固定 \(B\) collapse family**上两项分别为 \(O(B\delta_R)\)、\(O(B\sqrt{\delta_R})\)。这些是消失上界；没有反向变成正下界，没有允许 \(B\) 或 corridor 宽度随尺度无限增长。[主文 OSF7](sources/OSF-main.md)。

该结果说明：若 RPF 的充分根路线在这种 family 上承载正 floor，其 \(\mathcal C_R\) 必须承载该 floor。它没有断言原全池 \(\mathcal J_R\) 的任意正 floor 必须从 \(\mathcal C_R\) 而来。

## 6. 选中方差超额与真实删除预算

完整 \(\mathscr K\) 记录保留四标记、有限完整根、两流内部完整整数及完整边界零计数。实际 nominal 查询、ordinary stop、RPF \(j\) 与 \(X\) 都可由它重建。给定受支持的这样的记录，RPF 的外部条件律确为自由 hole \(G\setminus K\) 中两份原 vacuum；这并非在未结束的 adaptive prefix 上强加 vacuum。

令 \(Y_N=E_N[(M_w^1)^2]/V\)、\(v_K=V_{G\setminus K}(w)/V\)，源在删去顶点上置零。来源沿用
\[
\mathcal X=E_P[jX(Y_N-1)],\quad
\mathcal D=E_P[jX(1-v_K)],\quad
\mathcal R=\mathcal X+\mathcal D,\quad
0\le\mathcal D\le\sqrt2Bp^{-1}\sqrt{\delta_R}.
\]
OSF8 因而给
\[
-\sqrt2Bp^{-1}\sqrt{\delta_R}
\le\mathcal X-\mathcal C
\le Bc_*(\kappa_R^2+2\kappa_R).
\]
这接收的是原选中 weighted variance **excess** 的精确界；RPF 的非严格 variance floor 本身不提供严格正 excess。没有假定 answered loss 与物理矩的协方差为正，亦没有改变 SP 的原删除预算。[主文 OSF8](sources/OSF-main.md)。

## 7. 两类下界：实际宏观费用与有限见证

对固定 \(s,t>0\)，令 \(\mathsf E_{s,t}\) 表示实际 \(\mathscr D_K\) 内存在不同分量 \(D,D'\)，各自质量至少 \(s\sqrt V,t\sqrt V\)（容许互换指派）。OSF9 给
\[
\mathcal C_R\ge2stE_{\overline P_R}[j_RX_R1_{\mathsf E_{s,t}}],
\qquad
\mathcal J_R\ge2p^2stE_{\overline P_R}[j_RX_R1_{\mathsf E_{s,t}}].
\]
尚未支付的是右边 **同一原 \(j_RX_R\) 加权期望** 的尺度一致正下界。未选几何概率、辅助 hit、cycle count、有限网络协方差或另一个源律下的事件不能代付。这是充分宏观事件条件，不是对 \(\mathcal C_R\) 或全池响应的充要表征。

OSF10–11 另有固定尺度严格正见证。给定完整有限 \(K\)，取第一坐标极小／极大顶点的指定外邻居 \(u_K,v_K\)。两者不同且不相邻，anchor edges 不同；令 \(F_K\) 为 \(G\setminus K\) 中与它们相接的边，\(h\le12\)。原条件物理事件的费用全部保留：

| 真实条件事件 | 原条件概率下界 |
| --- | --- |
| 两份实际 exterior vacuum 在 \(F_K\) 全为零整数 | \(e^{-2\beta_c h}\) |
| \(F_K\) 上原 augmentation coins 全关闭 | \(e^{-2\beta_c h}\) |
| 两根 anchor 原 coins 成功 | \(\eta^2\) |
| 原三个不同 raw components 的公平色相等 | \(1/4\) |

单 vacuum 的零边概率来自有限 free graph 的 \(Z_0(H\setminus F)/Z_0(H)\ge e^{-\beta_c|F|}\)，随后按固定有限 cylinder 的 free-hole 限序传递。在该事件中 \(u_K,v_K\) 是删除 \(K\) 后的两个不同 singleton augmented fragments，均被根连接。由此来源给
\[
E[\mathfrak M_K\mid\mathscr K]\ge
\tfrac14\eta^2e^{-48\beta_c}w_R(u_K)w_R(v_K),
\]
\[
\mathcal C_R\ge\frac{\eta^2e^{-48\beta_c}}{2V_R}
E_{P_R}[j_RX_Rw_R(u_K)w_R(v_K)].
\]
对固定 \(R\)、完整严格正 Gaussian、\(m_R>0\)，该式严格正；原 RPF 选择域继而有 \(\mathcal J_R>0\)。但 \(\mathcal J_R\) 的有限尺度严格正本来已由 RPF 的 raw-root-square 下界给出；OSF 的新增有限正性对象是余下的 \(\mathcal C_R\)，来源亦未作“首次标量正性”主张。

**端点 Gaussian 权重与 \(1/V_R\) 都在式中。** 根的极端外邻居可处于很小 Gaussian 权重处；局部事件概率的常数下界不消除这两个费用。零质量时不归一化，全部相应未归一响应为零。有限图根充满全图时 \(\mathcal C\) 可为零；本见证只声明在上述无限格点及完整有限根域成立。[主文 OSF9–11](sources/OSF-main.md)。

## 8. 实际合法限序与来源深度

有限 free graph 上先作相同原 kernel 的根删除代数。固定 \(R\) 时 \(W_R<\infty\)，所有源质量和有关多项式质量和受 \(W_R\) 的固定次幂控制；随后在 RPF 已构造的完整 countable graph 内用有限源／分量子和传递。外部条件式先固定一个受支持的有限完整根记录，再用该固定 hole 的实际 vacuum 条件律；新零边事件只用固定有限 cylinder。此后才对完整根记录做可数 disintegration，最后才作既定 scale-family 极限。

不主张 growing-hole 一致限、bare weak convergence 通过动态阈值、新的普通停止收敛、源分母统一下界或新期望寿命。GRM all-real 矩是在其自身原 source／finite positive-path witness／固定尺度构造之后接收；没有把有限盒的 translation invariance 当作可用前提。有限 Gaussian 质量也不单独证明 raw root 几乎处处有限，该事实来自已接收的 RPF 完整构造。

本次完整直接来源深度止于 OSF 十份载体，加实际需要的 RPF/IRM/GRM/CMU 完整 main/review，以及本人既有 SP 完整合同和明确已有的实际接受。更深 CFK、OM、AM59、HC/GW 及 primary paper 只按这些已读直接合同的明示来源边界采用，不声称此次新全文递归阅读。OSF 形成中咨询的 MB 不属最终证明前提；PMS 未亲读的当时接受也不属前提。peer root 的 BSC 接收是另一工作，本报告仅读到 OSF 接受所披露的隔离／历史字段，未接收 BSC 数学主文。

## 9. 形成先后、角色及核验范围

| 来源实际事件 | UTC 时间与本次接收边界 |
| --- | --- |
| 作者 source manifest | 2026-10-12 22:52:30.227336；当时 0 审票 |
| 作者冻结 checkpoint receipt | 22:56:25.011459；原最终全文回读 22:57:30.576482 由后到审稿记录记载 |
| 完整非作者 review receipt | 23:14:20.059442；完整最终 handoff 23:15:26.308267 由真实后到接受记录记载 |
| 实际作者接受形成 | 23:23:59.596720；identity 23:25:30.017860，最终 handoff 23:25:57.307613 由 source root reception 记载 |
| 原 unit root 接收核验 | 23:30:06.522113；它的递归计数不成为本次动作 |
| 固定远端提交 | 2026-10-13 00:03:52Z；本次直接固定 ref 获取，不以当前 main 代替 |

主文原先只有一个 prefreeze 记号澄清，16765→16766 B、LF 不变；本次根据原 receipt 的真实 literal 字段逆向恢复首稿 SHA，再正向回到当前字节。实际接受另有五项纯文字／显示操作，10700→10679 B、47 LF 不变，也按真实 identity 字段双向核回。旧审者的一次 pre-tool JS 文本 parse failure、已恢复的显示截断及旧作者接受的一次写前 metadata 断言失败均保留为其实际历史；不是本次数学修补或执行失败。

本次 12 次 GitHub plugin 只读 GET 均成功：1 commit、1 unit directory、10 完整文件。十份 actual-file Git blob 均等于 plugin returned sha 和该固定 commit 的 changed-file sha。22 个有限旧来源／本人读域证据与既定 SHA 相符；四份核心 JSON 中 67 个可直接映射的完整 path 身份声明逐字段一致。另核 10 组 SHA/blob literal targets 与上述 2 段文本历史，0 差异。[完整身份记录](source-identities.json)。

67 的 schema 口径是带顶层 path 与五项身份字段的实际声明；CMU 的两个 canonical locator 将 path 放在 canonical_request 内，它们的完整元数据已亲读，body 身份由八份直接 source-copy 关系核定，不冒称这里又自动重放了全部六份更早 acquisition record。14 个其他祖先声明出现（7 个不同载体，包括原 protected guard、旧 PMS/CP 读域、review early checkpoint/audit、BSC guard/checkpoint）明确只读声明，未展开递归重核。没有把原作者、原 reviewer 或原 root 的 275／381／653 等计数变成本次自己的核验。

本次对来源的采用根据实际正文、证明域与完整审查／接受，不因尚未展开的历史 guard 人为另造来源否决门槛。OSF main、完整 review、实际 author acceptance 及当前直接依赖已有真实正文并已全文读到。

## 10. 交付后的研究边界

已支付的是同原实验的显式根分解、两项消失余项及有限尺度余项严格正性。仍未支付的是同一实际原 IRM family 上的尺度一致 \(\mathcal C_R\) 或可供原响应使用的其他正下界；OSF 没有构造所述正质量 collapse family，没有由非严格方差界得到严格超额，也没有支付一般 adaptive 累计源转移。

原临界三维 Ising 的固定幂、full-mesh、非 Gaussian 共形标度极限目标继续 **OPEN**。本包不提供新 exponent、Binder 极限、OS reconstruction 或完整共形结论。root 可以将这份已完整接收的 OSF 合同作为来源，并按真正剩余义务安排后续研究；本 actor 没有向另一作者 live positive-response 或 static-pair-sum 路线传递新证明或预审意见。
