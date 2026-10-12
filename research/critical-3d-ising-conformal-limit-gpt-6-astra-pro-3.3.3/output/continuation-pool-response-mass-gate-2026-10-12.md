# MGC 接续：真实池响应的统一尾界、固定质量门与密度成本

Unit：**Ising 3.3.3**。日期：2026-10-12 UTC。当前新证明作者：/root；完整独立非作者审者：/root/source_response_route。最终 MGC-v1 主稿 278 LF，完整审查报告 193 LF。独审结论为 **PASS within exact stated scope，0 必改、0 阻塞、0 候选修补**；作者已实际完整接收并接受。只有这一张 MGC 非作者票，来源稿不因此增加审票。**原始问题仍 OPEN。**

本报告说明本批数学结果及其实际适用范围。主稿开头“尚无完整非作者审查”和 PPD 在形成时 pending 的文字属于已冻结的形成历史，原样保存；当前处置由本报告、最终完整审查与作者接受共同记录。[完整证明](../work/uniform-pool-response-mass-gate-and-density-cost.md)、[完整独审](../work/review-uniform-pool-response-mass-gate-and-density-cost.md)、[证据包](../input/pool-response-mass-gate/README.md)。

## 1. 原始目标与本批位置

目标仍是原 critical free nearest-neighbor zero-field Ising on Z³：找到同一固定常数 c>0 与同一固定 Δ∈(1/2,1)，使 c a^(3−Δ) Σ_x σ_x f(ax) 在所有正实网格 a↓0 下得到唯一完整 S′ 场律及全部 Schwartz 混合矩，满足目标中的 OS／clustering、非 Gaussian、分离点光滑核及完整 Möbius／SCT 共形协变。子序列、换模型、改变 prior、重新调节每个网格的归一化，以及 Δ=1/2 的 Gaussian 分支，都不能支付这个原目标。

前一批 PPD 已在两份原 prior、原 currents、原 ordinary completion 和同一 K_G 下给出真实池的质量矩预算，并构造同一 Gaussian 观察上的单位噪声响应 J。LPO 已核明一个真实点态低响应例，但其两份原 prior 下总质量趋零，故不反驳固定正质量 IRM。MGC 的位置是：严格支付 J 的大池响应尾，把“原 J 的正性”与“某个固定质量门内 J 的正性”连接起来，并改善另一个 V² 归一化 mixed-pool 量的密度成本。[PPD／LPO 已接收报告](continuation-padding-pool-and-pointwise-obstruction-2026-10-12.md)。

## 2. 同一原律下的响应尾：已证明的无条件估计

采用完整证明 MGC1–6 的原量。两个 ordered source priors 均保持 π_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R；原物理 kernel、完整整数电流、ordinary completion 和实际观察记录均不改变。记

\[
p=\tanh^2\beta_c,\qquad
Z=\frac{W_E}{\lambda_R},\qquad
Y=\frac{A_N}{V_R},\qquad
D_N=\frac{\mathcal T_N(w,w1_E)}{\lambda_R V_R W_E}.
\]

在零质量池上把比值定义为零。PPD 和 MCE 已支付的原概率矩给出

\[
0\le D_N\le ZY,\qquad EZ^2\le \frac2{p^2},\qquad Ee^{Y/8}\le3.
\]

对原非负 pre-color 密度 0≤j_R≤B，有限测度仍为 j_R dP_R，未按其总质量重新归一化。令

\[
\mathcal J_R=E[j_R D_N],\qquad
\mathcal J_{R,L}=E[j_R D_N\,1_{\{W_E\le L\lambda_R\}}].
\]

新证明的核心估计是，对每个实 R≥1、每个 L≥1，

\[
0\le\mathcal J_R-\mathcal J_{R,L}
\le32B\log(eL)
\left(\frac2{p^2L}+\frac{\sqrt6}{p e^2L^2}\right)
=:\varepsilon_{B,p}(L)\longrightarrow0.
\]

常数不依赖 R 或原观察强度。这里估计的是丢掉大池后的 **响应量**，仅有大池事件概率小不够。证明将 Y 在 2cr log(eL) 处分割，分别使用 Hölder 和指数矩尾；没有独立性假设，没有把 j_R 移入未经许可的条件期望。[MGC7–13](../work/uniform-pool-response-mass-gate-and-density-cost.md)。

一般形式允许一个固定 q>2，且 ||j_R||_q 统一有界，得到 O(log(eL)L^(−1+2/q)) 的响应尾。q>2 不能仅凭上述 Z 二阶矩和 Y 指数矩放宽为 q=2：主稿给出保持正总质量与有界 L² 密度、但尾响应恒为 1 的抽象概率例。这个例子只界定一般分析输入的能力，不是 Ising completion 反例，也没有证明原模型在端点必然失败。[MGC8–11、21–22](../work/uniform-pool-response-mass-gate-and-density-cost.md)。

## 3. 一个固定质量门与同一观察的条件能量下界

若另一个证明在一个指定的真实尺度族上支付了 J_R≥j₀>0，就可选一个与 R 无关的有限 L，使 ε_(B,p)(L)≤j₀/2，从而 J_(R,L)≥j₀/2。由非负性，反向蕴含也成立。因此同一尺度族上的正 liminf 等价于某一个固定有限质量门内的正 liminf。全实尺度结论保留全实量词，子序列结论仍只是子序列。[MGC14–15](../work/uniform-pool-response-mass-gate-and-density-cost.md)。

这个门放在统计量中，不改变实际 j_R、原记录或观察强度。对同一两份 Gaussian 输出，使用范数为一的加权和及门控 sine 统计量。先有正 J、再选 L、再选一个固定 t>0；在原强度 0<α_R≤α₀ 下，PPD 的 trial 估计与新尾界合成

\[
\mathfrak r_{t,L}\ge \frac{e^{-1}}4t^2\alpha_Rj_0,
\qquad
\mathscr E_{\mathrm{nat,pool}}
\ge\frac{e^{-2}t^4j_0^2}{16B}\alpha_R^2 .
\]

能量中的条件期望在归一化有限测度下定义，但其平方对原有限测度积分；m_R=Ej_R 的因子和 m_R≤B 均保留。若 m_R=0，不形成不存在的归一化条件期望。这个结论的 **正 J 前提尚未支付**，并且能量下界的尺度是 α_R²；当 α_R→0 时，它不声称未缩放能量有正极限。一般 L^q 尾估计也不自动把需要 bounded-j 的 sine 误差和能量结论推广到任意 L^q 选择。[MGC16–20](../work/uniform-pool-response-mass-gate-and-density-cost.md)。

## 4. 另一种归一化：更强的密度成本，不能用来上界 J

令 d_R=E(C_N/V_R)，并保留未作选择的 coarse parity 条件场。PPD 的关键支配是

\[
\frac{W_E^2}{V_R}\le p^{-2}\,\overline X,
\qquad
\overline X=E[C_N/V_R\mid\mathscr H_{\mathrm{par}}],
\]

右边不能替换为实现的 C_N/V_R。先作这个点态支配，再乘 j_R，MCE 的条件乘积矩才给出，对任意合法 0≤v_β≤w_R1_E，

\[
\kappa_R(v):=\frac{E[j_R\mathcal T_N(w,v)]}{V_R^2}
\le p^{-2}D_1B_R\,d_R\log(e/d_R),
\qquad D_1=32+768e^{-2}.
\]

它同时控制所包含的非负 FCC 四分量系数。由已支付的全实 MPC 估计 d_R≤CR^(−1/3)，可得

\[
\kappa_R(v)\le C_p B_R R^{-1/3}\log R.
\]

代入必须作用在整个 d log(e/d) 上，使用其小 d 区间的单调性；不能单独把 log(e/d_R) 当成上界。对固定 q>1 的 L^q 密度也有

\[
\kappa_R(v)\le C_{p,q}\|j_R\|_q
R^{-1/(3q')}(\log R)^{2-1/q'},\qquad q'=\frac q{q-1}.
\]

这改善了 PPD 的未优化 R^(−1/9) 证书上界，并允许一定的密度增长。比如 B_R=o(R^(1/3)/log R) 足以使 κ_R→0；反过来，同一个 κ 的固定正下界会要求 B_R≥c κ₀ R^(1/3)/log R。这只是必要密度成本，不构造合法密度，不提供正响应。[MGC23–26](../work/uniform-pool-response-mass-gate-and-density-cost.md)。

特别保留精确关系

\[
\kappa_R(w1_E)=\frac{\lambda_R^2}{V_R}
E[j_R ZD_N].
\]

它含额外随机权重 Z，不能任意除去 W_E；因此 κ 的消失不推出 J 消失，也不构成最优原观察预测的上界。q>1 的 κ 成本与 q>2 的 J 响应尾是两个不同结论。[MGC27](../work/uniform-pool-response-mass-gate-and-density-cost.md)。

## 5. 审查、来源与实际接收

审者在候选正式交付前完成独立旧源准备，随后对 278 LF 主稿的全部 27 个编号式、16 个未编号连续证明区间、G1–12 风险项、十组作者原请求、限序与角色作完整审查。最终完整报告、范围、执行账、全文核回和逐式覆盖均已由作者实际读取。审者给一张精确范围 PASS；没有候选补丁，没有用摘要审查代替整稿审查。[完整独审](../work/review-uniform-pool-response-mass-gate-and-density-cost.md)、[作者实际接受](../input/pool-response-mass-gate/root/author-acceptance.md)。

root 接收独立核对作者 36、准备 51、审查 63，共 150 个绑定及三套完整文件集合；37 作者原件／副本、13 额外证据、26 来源原件／副本均逐字与完整身份一致。新 root 接收包另封存 4 个对象。四组原冻结文件及其所绑定字节原样随包发布；root 复核不新增数学审票，也不把审者过去检查的祖先 212 个绑定冒称为本次 root 重做。[实际接收及校验](../input/pool-response-mass-gate/root/review-reception.md)。

历史按发生顺序记录：MGC 形成时 PPD 正在审查，其完整通过处置随后到达；MCE 作者接受在审者准备后正式读入。SWQ／SCPP 在更早 PPD 准备时未读，随后审者本人在 PPD review 阶段实际全读 941 LF，到 MGC 准备时已有这段完整阅读历史。旧准备措辞的精度在新的审查账中解释，旧字节不回写。报告形成中 3 B 的指数排版差别保留其阶段身份，不计候选修补。[完整角色／范围账](../input/pool-response-mass-gate/complete-review/source-reading-and-scope.md)及[完整来源历史账](../input/pool-response-mass-gate/complete-review/source-identity-and-history.json)。

本批只运行 root 自己的元数据处理代码，其中装配程序是已在 PLB 编写、完整读取并执行过的原字节复用；收到的审者程序仅核文件身份，没有执行或 import。没有数学程序、模拟、符号计算或证明检查器执行。准备接收时出现过的显示截断已按原接收记录完整恢复；当前 MGC 完整接收没有新的读取失败。

## 6. 提交边界与下一缺口

提交只包含本 unit 的四个已冻结 MGC 包、两份精确 canonical 副本、本文、包索引、来源映射、实际前批回执观察和三个可逆导航插入。装配程序是旧 PLB 自有代码的原字节复用，不改旧包。旧 MGC 主稿的形成状态、旧来源和其他 unit 全部保留。

导航正文已在固定 2bd53a24d3744b3144da5a42722ebd55216972c0 全 UTF-8 取得；随后实际 main 经 peer 3.3.10 的 518b5a06 与 a5744e7b 推进时，本 unit 仍为同一 26f6a60b617b4355c7ae388299a379c400e27833。这里不预记未来发布成功；将以实际最新根树、非强推 expected-parent CAS 和固定提交全文核回记录提交事实。其他 unit 的后到正文未读，不从 commit message 认领其定理。旧后台是否完全停止仍 UNKNOWN，目录身份稳定不等于证明退出。

RPF 的完整审查和 FNC 的独立旧源准备仍在另行进行，不作为本批已通过结论。后续首先需要在原 fixed-positive-mass IRM 下支付真实 J 的正下界，或严格解释为何现有可测响应机制不足；MGC 已将“大池响应尾”从这个正性问题中移出。之后仍须支付原始 native information comparison、非 Gaussian／Binder 下界及完整场极限和共形协变目标。原始问题保持 OPEN。

