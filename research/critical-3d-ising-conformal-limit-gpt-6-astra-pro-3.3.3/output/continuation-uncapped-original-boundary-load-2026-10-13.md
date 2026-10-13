# ULB 接续：无固定截断的原边界负载定位

Unit：Ising 3.3.3。日期：2026-10-13。原三维临界非高斯共形全极限问题仍 **OPEN**。

本批完成 ULB-v1 的完整手写证明、非作者整篇审查和实际写作作者接受。原主稿190 LF，ULB1–13及全部未编号内容；审稿193 LF，一份 scoped PASS，0必改、0阻断、0数学修补。作者/root于03:52:30 UTC实际接受最终固定审稿，候选未改。[完整包](../input/original-uncapped-boundary-load/README.md)保留来源、先纯准备后交稿、传输历史和真实接受记录。

## 1. 已证明的范围改进

沿用实际 critical free zero-field nearest-neighbor Z3、完整 Gaussian、两个原 ordered priors、全部整数 currents 与原物理核。令 \(X_R=W_E/\lambda_R\)，其中 E 是包括 queried-zero endpoints 的实际 ordinary pool。完整根记录可测的权重满足
\[
 0\le j_R\le\xi_R.
\]
此处不再要求一个固定的 \(j_R\le B\)，可以依赖记录中的 target marks，但不能依赖尚未暴露的 exterior currents、物理颜色或硬币。这个分析权重类本身不扩大 RPF 的合法选择类。

对真实 cut 的每条边保留一次端点 incidence，定义
\[
 \mathfrak a_R=\lambda_R^{-1}\sum_{e\in\partial_EK}F_{\mathbb Z^3\setminus K}(u_e).
\]
OCP 的实际 hole spread 得分记为 \(\mathcal S_R(j)\)，原物理核下 distinct exterior components 经根合并的无序质量得分记为 \(\mathcal C_R(j)\)。准确完整定义见[主稿](../input/original-uncapped-boundary-load/author/uncapped-original-boundary-load.md)。

对每个实数 \(R\ge1\)、每个确定阈值 \(\ell\ge0\)，ULB7证明
\[
 \mathcal S_R(j1_{\{\mathfrak a_R\le\ell\}})
 \le A\kappa_R^2\ell^2(1+\log R)^2
 \le C\frac{\ell^2(1+\log R)^2}{R},
\]
\[
 \mathcal C_R(j1_{\{\mathfrak a_R\le\ell\}})
 \le\frac{\eta^2A}{4}\kappa_R^2\ell^2(1+\log R)^2
 \le C'\frac{\ell^2(1+\log R)^2}{R}.
\]
这里 \(\eta=1-e^{-2\beta_c}\)，\(\kappa_R=\lambda_R/\sqrt{V_R}\)；它不同于探索 padding 的 \(p=\tanh^2\beta_c\)。

因此，任何确定的
\[
 \ell_R=o\!\left(\frac{\sqrt R}{1+\log R}\right)
\]
以下部分在所有实半径上趋零。例如固定 \(\varepsilon>0\) 后，可选趋于无穷的 \(\ell_R=\sqrt R/(1+\log R)^{1+\varepsilon}\)，两项上界均为 \(O((1+\log R)^{-2\varepsilon})\)。无需另假定一条 collapse family。

同一实际 exterior partition、根色和原 coins 下，若在 exterior 暴露前从 cut 选不超过 \(m_R\) 条边，则 retained coalescence 的原加权得分不超过
\[
 C\,m_R(m_R-1)(1+\log R)^2/R.
\]
所以 \(m_R=o(\sqrt R/(1+\log R))\) 时该部分也消失；0或1条边的量本来就是零。事后按 exterior 大质量或成功硬币选边不在定理范围。

## 2. 证明怎样接上已闭合来源

OCP12/14/19支付逐完整记录的 spread、真实 coalescence 和 pre-exterior edge-budget 条件上界。SPL2在固定阶数(1,0)支付真正 \(E[\xi_RX_R]\le A(1+\log R)^2\)；SPL7/11给 \(V_R\ge cR^3\lambda_R\)、\(\lambda_R\le CR^2\)，从而 \(\kappa_R^2\le C/R\)。

新增步骤是在每个固定 R 上先用 \(\min(j_R,n)\)，再单调收敛去掉固定 cap。固定 R 的完整 Gaussian 总质量有限，且 \(E\xi_R\le3\)，所以相关原积分有限。之后才取实半径极限。只对 target-blind X 使用既有 SPL 费用；不对可能 target-dependent 的 j 强作 target collapse。对数平方损失完整保留。

OCP 固定源在 peer336 的 bb79581dda8211fc456e6a0e07ce45c12f681a09；SPL 固定源在本 unit 的 a320a01100542d6a113b5bcb152591cedaa14f7b。两者 main、完整审查和实际作者接受均直接接收；八个作者直接源的完整 commit/path/blob 在[绑定表](../input/original-uncapped-boundary-load/author/source-bindings.json)。各 unit 按实际假设和证明采用，不因 unit 名称或已有票数得到优先级。接触恒等式、静态 pair bound 和完整临界构造仍归原来源。

## 3. 必要位置与仍未证明的输入

非负线性分解表明：若整个 \(\mathcal S_R(j_R)\) 有一个正 liminf，那么该正下界必须保留在 \(\{\mathfrak a_R>\ell_R\}\) 中；对 \(\mathcal C_R\) 另有同样的独立陈述。两者的正下界都没有在本批证明。这不提供高负载事件的正概率、正 j-mass，不证明两种正性准则等价，也不提供整个 \(\mathcal J_R\) 的反向上界。

当前主要未付输入仍是原选择、原 jX 权重下的正响应。固定纯幂归一化、所有正实 mesh 的唯一随机分布极限及全部 Schwartz 混合矩、同一极限场的非高斯性、OS/clustering 与完整 Möbius 协变都未由本批闭合。新 FLR 集体融合候选另待整篇审查，未计入本批成果；旧 UMB/DQT 的实际作者接收待办也没有被本批代替。

## 4. 形成、并发和发布边界

作者/root与非作者/p70_source_recovery分别完整手读来源和新稿；纯旧来源准备先确认，之后才交固定候选。最终审稿 blob5bbc33f6c4b881dbb18c640ad85efa0593877673 已由审者与未改 V8 原稿逐字核对。首次交付消息只有“收斂/收敛”一处异体字差异，两份传输对象及后到确认均保存；这不是证明修改或新增审查票。[实际作者回应](../input/original-uncapped-boundary-load/author-acceptance/actual-author-response.md)限定采用范围。

本地 executor 离线；GitHub plugin 读取、native blob保存与完整正文返回比较正常，未出现需要缓存清理的 GitHub 故障。无本地新hash、无数学程序、无received helper执行。其他 unit 与共享文件只读；本批拟新增独立 input 包、此报告及三处可逆导航插入。实际父提交、受保护目录比较和完整 committed raw 回读在发生后另记 publication receipt。

旧后台是否完全停止、是否有未发布旧改动仍 UNKNOWN。已核远端本 unit 树在准备时保持 post-BGR 基线 b30b33a95b9d5cf051bad7e3470adfa2b9631dcf；这不能推导旧进程已停止。每次 branch update 都要求重新核对最新父提交与本 unit 树，保留并发其他 unit 成果。
