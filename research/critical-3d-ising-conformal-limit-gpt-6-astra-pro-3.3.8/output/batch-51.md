# 批次 51：保留观测导数与真实耦合路径响应预算

日期：2026-10-13 UTC。Unit：Ising 3.3.8。

**原始非高斯共形标度极限问题仍为 OPEN。** 本批证明真正 retained-edge 单边响应由保留观测期望的导数控制，最佳系数为 \(\tanh j/2\)，并将它积分为真实参数法下的累计预算。有限齐次图族表明 full Ising 方差导数及其端点增益不能在一般有限图上替代保留观测的对应量。原模型的正宏观响应仍未支付。

**RD1–RD27 与全部未编号推导通过一份新的完整内部非作者独审；RD28 始终是 UNPROVED target。** 数学及来源范围必修均为零，两位共同作者已实际完整接收该 review。审查 RD28 的范围标记不构成对其不等式的证明。

## 1. 完整对象与真实审查链

- [RD 主稿](../work/retained-derivative-and-coupling-path-budget-batch-51.md)：552 LF／24,554 B，SHA256 9c5c3bd4597e3870399cd51ba5216dde6272137890d675398fb2d628becdd415，blob d19e2736c9c3bf32fb5b3ab3e1a826b96f842968。
- [新完整独审](../msg/review-retained-derivative-and-coupling-path-budget-batch-51.md)：472 LF／26,635 B，SHA256 7652850cc8db74592a8741907c452971cc0aa416a5f3b366df00904ba6a55cf5，blob ef886f6b52ecb18ca64d1717e2c13859a635c460。
- [最终形成](../msg/formation-retained-derivative-and-coupling-path-budget-batch-51.md)：342 LF／17,566 B，SHA256 5b877efd500e31cb0e3ddddf62c4f62183f2918356590e559db4cc933e534cbe，blob ee2b90e5a32eccd4699365d48e840bebd38ae210。
- [来源账](../input/batch-51-source-ledger.json)记录精确来源、角色、实际阅读范围与前批发布。

形成记录保留独审对象的原 274 LF／13,955 B 前缀，SHA256 3cba243ff8f794b9cf5c7437ff2f9580f8018c9190173a4cea7518d61a201131，blob 5ae1473581734a377a73da59385e5ed01d5804f0；仅追加真实收审 68 LF／3611 B，SHA256 bbf9081580ba0552ac1642557c4e99831ad4a2e3378949aac609bacfbea34ea5。冻结稿与旧前缀中的 pending 语句保留其真实历史时点。

## 2. 精确单边实验与保留导数

有限自由、零场铁磁图 \(E\) 上，固定删边 \(K\)、\(H=E\setminus K\)、非负源 \(w\) 与保留边 \(e=\{u,v\}\)。仅改变它的耦合 \(j>0\)，其余图、耦合和源都固定。设
\[
t=\tanh j,\qquad p=1-e^{-2j},\qquad p-t=t(1-p).
\]
\(\varphi_j\) 是 full FK，\(\psi_j\) 是其 \(H\) 限制，\(\bar\varphi_j\) 是真实 full-law 的 off-\(e\) 边际。后者一般不是自由删边 FK。令 \(\theta\) 表示端点在 \(E\setminus e\) 中相连，\(\eta\) 表示在 \(H\setminus e\) 中相连。对保留簇源质量，
\[
\Delta_H=2M_{H\setminus e}(u)M_{H\setminus e}(v)(1-\eta),\qquad
S_H=S_0+\omega_e\Delta_H.
\]
full 条件开边概率 \(q=t+(p-t)\theta\)，lower-\(H\) 刷新则用 \(t+(p-t)\eta\)。因 \(\eta\le\theta\) 且 \(\eta\Delta_H=0\)，真正单边全时间响应恰是
\[
A_e=\psi_jS_H-\psi_jP_\infty^{\{e\}}S_H
=(p-t)E_{\bar\varphi_j}[\Delta_H\theta].
\]
这个质量位于 \(H\)-distinct／full-off-\(e\)-connected 的 bypass 扇区，不能换成 full-\(E\)-disconnected 扇区。

有限 FK score 微分与条件协方差恒等式给
\[
\frac{d}{dj}(\psi_jS_H)
=\frac2p\left\{
E_{\bar\varphi_j}[q(1-q)\Delta_H]
+\operatorname{Cov}_{\bar\varphi_j}(m,q)\right\},
\qquad m=E_{\varphi_j}[S_H\mid\omega'].
\]
\(q\) 递增；用同一个均匀随机数耦合条件边位，完成的配置有序且 \(S_H\) 递增，故 \(m\) 递增。这里不假设 \(\Delta_H\) 本身递增。真实 off-\(e\) 边际继承 full FK association，使协方差项非负。保留 \(\theta=1\) 扇区后，
\[
\boxed{\quad A_e\le\frac{\tanh j}{2}\frac{d}{dj}(\psi_jS_H).\quad}
\]
源和观测图固定，导数只改变其真实概率法。若 \(R_j=\psi_jS_H-\varphi_{H,j}S_H\)，右边等于 \((t/2)(R'_j+V'_{H,j})\)；未另有符号控制时不能丢去 \(R'_j\)。

## 3. full 方差预算为何不是同一个接口

对固定自旋源 \(X=\sum_xw_x\sigma_x\)，
\[
V'_E(j)=\operatorname{Cov}_{\mu_j}(X^2,\sigma_u\sigma_v)
=\operatorname{Cov}_{\varphi_j}(S_E,I^E_{uv})
+2E_{\varphi_j}[M_E(u)M_E(v);u\not\leftrightarrow_Ev].
\]
第一项由 association 非负，不能把导数错误地写成只有 disconnected 项。PB6 的有限 GHS 对非负 \(h_d\) 下任意、可重复三标签的三阶导数成立；该导数在零场为零，其零点右导数非正。有限解析性据此给四阶 cumulant 非正，展开并按非负源求和得到已有类型的 full 方差预算
\[
2E_{\varphi_j}[M_E(u)M_E(v);u\not\leftrightarrow_Ev]
\le V'_E(j)\le2F_E(u)F_E(v).
\]
PB6 提供的是 GHS 原输入，四阶右导数推导在本稿中明确完成。这个不等式没有识别或控制前节 retained bypass 的同一质量；将其上界直接套到 retained 导数会更换观测量。

## 4. 固定最终耦合的精确分离与最佳系数

图有端点 \(u,v\)、\(m\) 个内部点 \(x_i\)，一条保留边 \(e=\{u,v\}\) 和每个 \(u-x_i-v\) 两边支路；所有支路耦合固定 \(\beta>0\)，仅 \(e\) 从 \(j\) 变化。源仅在两端为 1，内部点源为零，仍全部保留。置
\[
\tau=\tanh\beta,\quad a=\operatorname{arctanh}(\tau^2),\quad
g_m(j)=\tanh(j+ma).
\]
精确求和内部自旋得到端点有效耦合 \(j+ma\)。因此
\[
V_E=2+2g_m,\quad V'_E=2\operatorname{sech}^2(j+ma)\to0,
\qquad A_e=R_m=p(1+g_m)-2t\to2(p-t)>0.
\]
保留导数则趋于 \(4(1-p)\)，乘 \(t/2\) 正好趋于 \(2(p-t)\)，故系数渐近最佳。在 \(j=\beta\) 时每一条现存边都具有同一个固定正耦合；这已经否定图上一致有限常数 \(A_e\le C(\beta)V'_E\)。除以 \(V_E\to4\) 后分离仍在；没有对变化分母求导。

准确 vacuum 法也可完整算出。isolated \(H\) 内部点要求正标签在每条支路上选两边或不选；若选奇数支路，端点标记为 \(\{u,v\}\)。令 \(s=\tau^2\)，
\[
C_{\rm even/odd}=\frac{(1+s)^m\pm(1-s)^m}{2},
\qquad q_{\rm odd}=\frac{tC_{\rm odd}}{C_{\rm even}+tC_{\rm odd}}.
\]
奇标签的真实修复成本是 \(2(1-\omega_e)\)，偶标签成本为零，因此
\[
E_QG=2(1-t)q_{\rm odd}=R_m=A_e.
\]
分离不依赖几何证书松弛。该族的端点度数增长且包含三角形，明确不属于原临界立方格及其原历史的例子。

## 5. 沿真实参数法的累计预算

固定有限 \(J\subset H\)，取每条 \(j_e(s)\) 非减 \(C^1\) 路径。每个 \(s\) 使用那个参数处的实际 full FK 法；链式法则与非负速度给
\[
\sum_{e\in J}\frac{2j'_e(s)}{t_e(s)}A_e(s)
\le\frac d{ds}(\psi_sS_H).
\]
积分后，
\[
\boxed{\quad
\int_a^b\sum_{e\in J}\frac{j'_e(s)}{t_e(s)}A_e(s)\,ds
\le\frac12[\psi_bS_H-\psi_aS_H]\le\frac12V_E(b).
\quad}
\]
观测仍是固定保留图的 \(S_H\)。这不是把同一旧法上分别计算的单边证书相加；FU48 的旧法非加性校准保持有效。

无奇异表达为
\[
A_e(s)/t_e(s)
=(1-p_e(s))E_{\bar\varphi_{s,e}}[\Delta_{H,e}\theta_e],
\qquad0\le A_e/t_e\le W^2/2,\quad W=\sum_xw_x.
\]
两个 distinct 簇质量和至多 \(W\)，所以 \(\Delta=2ab\le W^2/2\)。固定有限路径的 \(\sum_e\int j'_e\) 有限，支付逐路径 integrability。

## 6. 固定源无限自由态与零耦合起点

无限体积仅限原临界最近邻自由 FK，固定有限 \(K,J\)、固定可和非负源、有限坐标从不超过 \(\beta_c\) 的耦合单调恢复到 \(\beta_c\)。对每个固定 \(s\)，自由盒单调耦合、有限路径见证与源尾控制，使 full-minus-\(e\) 和 retained-minus-\(e\) 连接指标、补事件以及簇质量收敛。条件边法用 off-edge cylinder tests 和 monotone class 识别；无限簇不被排除。

共同的 \((W^2/2)\sum_ej'_e(s)\) 支配允许传递**有限盒积分不等式**及两端观测。没有交换无限体积极限与导数，也不要求为全部实 \(s\) 同时构造一个单调配置耦合。

零耦合通过真实有限改边密度处理。以原临界 full 自由法为参考，
\[
L_{\mathbf j}(\omega_J)=
\prod_{e\in J}
\left(\frac{p_e}{p_c}\right)^{\omega_e}
\left(\frac{1-p_e}{1-p_c}\right)^{1-\omega_e}.
\]
有限盒的 cluster factor 精确抵消。固定 \(J\) 的 all-closed 参考事件有正概率，且其上每个因子至少 1，给归一化分母的正下界。有限边乘子有界并连续至 \(p_e=0\)，cylinder tests 在无限自由极限识别整个改边法，进一步支付 bounded measurable observables 的连续性。这个下界没有被说成随 \(|J|\) 一致。

把路径在 \(\epsilon>0\) 截底，得到绝对连续正路径，导数几乎处处为 \(j'_e1_{\{j_e>\epsilon\}}\)。原非负非减坐标的零集上导数几乎处处为零；无奇异公式、有限源支配和端点连续性使 \(\epsilon\downarrow0\)。零处的 \(A_e/t_e\) 是该连续延拓，不是计算 \(0/0\)。

## 7. 原历史、显式种子和端点校准

先按原 proper \(\nu_w\) 抽历史，保留全部零查询和真实空对角历史；随后在 fresh FK 前可测选有限 \(J_h\) 和上述路径。每个历史上先得到积分不超过同一个 \(V/2\)，再 Tonelli：
\[
E_{\nu_w}\int_a^b\sum_{e\in J_h}\frac{j'_{h,e}}{t_{h,e}}A_{h,e}\,ds
\le\frac12E_{\nu_w}[\psi_{h,b}S_{H_h}-\psi_{h,a}S_{H_h}]
\le V/2.
\]
不要求 \(E|K_h|\) 或 \(E|J_h|\) 有限。参数处的 fresh-FK 法变化，原历史 prior 从未重生。若选择还用独立种子，必须明写 \(\nu_w\otimes\lambda\) 及相应期望，不能让 \(E_\nu\) 暗含种子平均。原 Gaussian 在每个实 \(N>0\) 的预算为 \(1/2\)，这不是全实尺度极限或正幅度结论。

沿同一支路图让 \(j:0\to\beta\)，令 \(b_m=\tanh(ma)\)。精确积分为
\[
\int_0^\beta A_e(j)/t_j\,dj
=\frac{2b_m}{1-b_m}\log\frac{1+\tau}{1+b_m\tau}\to p_\beta,
\qquad
\frac12[V_E(\beta)-V_E(0)]
=\frac{\tau(1-b_m^2)}{1+b_m\tau}\to0.
\]
保留端点半增益同样趋于 \(p_\beta\)，从而精细端点预算最佳；full 方差端点增益也不能以图上一致常数替代它。积分和极限全部来自明确双曲函数、分式分解与固定区间支配，无外部随机图渐近定理。

## 8. RD28 的未证明状态

RD28 显示的更强目标为
\[
E_{\varphi_E}[M_H(u)M_H(v);
u\leftrightarrow_Ev,\ u\not\leftrightarrow_Hv]
\le C F_E(u)F_E(v).
\]
**本批未证明，也未反驳这个目标。** 支路族中 \(F_E(u)=F_E(v)=1+g_m\to2\)，所以该目标的右边不会随 full 方差导数消失。RD10 的 full-disconnected 预算不能替代 RD28 的 retained-distinct／full-connected 扇区。即使另行支付该上界，原历史正 bypass 质量仍须新的下界输入。

## 9. 形成信用、源范围与实际阅读

global_resume 形成真实 off-edge covariance 分解、conditional mean 单调性、最佳导数界、支路图族及其准确 \(E_QG=R=A_e\)。root 明确未先形成该图族，后来核验不转移初始信用。root 给出耦合路径后果、固定源盒积分方案、有限向下改边范围及原历史应用；global 完成有限密度连续性、截底路径和无计数矩 Tonelli。root 后来给出有限 \(m\) 精确对数积分，global 核验并合稿。两位皆为作者，独审只有 review_resume 一票。

[PB18](../work/pinned-prefix-budget-batch-18.md) 供应有限非负场 GHS；[GR42](../work/geometric-parity-repair-response-batch-42.md) 供应准确 vacuum、几何成本与原 proper-history 契约；[FU48](../work/finite-update-response-kernels-and-locus-budget-batch-48.md) 供应真正 retained-edge heat bath 及旧法非加性。HB46 和 RE49 是 reviewer 的额外源准备，不冒充 RD7 的隐藏新前提。数学结论按明确假设及证明采用，不按 unit 身份排序。

global 复用 PB 全746（01:17:17），新读 100–225 与 65–101；复用 GR 全593（02:24:18／02:24:29）与 FU 全599（01:29:00）、后来 130–390（01:43:07），以及已实际完整接受的 FUreview467。root 复用 PB1–260、FU全599及其真实收审，另有自己的 primary GHS 读取。DI258 与 CP274 scratch 精确身份及各人互读在 formation 保存，整合者和 reviewer 未读取这些 scratch 正文。

reviewer 在源准备中实际新读 PB50–225、518–595、665–746，HB1–185，FU1–245／245–465，RE1–270／270–475，时钟02:46:02；GR593复用其本人 B50 全读。其直接 [CGN PDF](https://arxiv.org/pdf/1205.6610) 显示 v5、6 March 2015，完整 operative Theorem3.6 的 extracted1818–1822及1815–1823上下文、header0–25读检02:45:47。root 独立成功打开同源、全显示1685–2193并单独核header，末次时钟02:46:58。两者不声称完整45页、原1968 GHS证明或PDF字节hash，不采用该论文的二维极限；global未继承这些 primary 阅读。被导航的 spin-cluster BK 定理不作本批 retained-FK 前提。

| 实际完整动作 | 完成后的 UTC |
|---|---|
| global 最终 main552 单次全文及身份 | 02:55:06 |
| root 最终 main552 单次全文／身份 | 02:56:04／02:56:24 |
| global submitted formation274 全文 | 02:57:59 |
| root submitted formation274 全文／身份 | 02:58:19／02:58:25 |
| reviewer 主稿1–280／281–552与原formation274全读检 | 02:59:26 |
| reviewer 最终review472单次全文、三身份／27项及RD28范围／7链接核对 | 03:05:21 |
| root 完整review472全文／身份后接受 | 03:05:43／03:05:53 |
| global 完整review472及三身份后接受 | 03:06:10 |
| global finalformation342全文读检 | 03:07:11 |
| root finalformation342初合并输出截断后，单次全342重读／full和274prefix身份 | 03:08:13／03:08:23 |
| publisher 分别单次全读main552、review472、finalformation342并核三身份／分片 | 03:09:17 |

root 首次合并 formation 输出的截断不计完整阅读，修复完成后才授权发布。整合者未新读 PB/GR/HB/FU/RE、primary或peer正文，旧的实际来源阅读只按原时点复用；metadata不扩大阅读范围。本报告不增独审票。

## 10. 发布边界与上一批真实凭据

B50 已发布于 [f8ea9dfb](https://github.com/TheorySwampland/ising-model/commit/f8ea9dfbcc0791137960a367d979620e11c20d64)，实际父7522ac5c07feafe879060c46b5e66605389c88a9，own树fa0b470113d98c51c91e6254c9f26a465f7aad03。九文件260,868 B／3281 LF，02:51:31 UTC完成全部不可变正文／blob、实际父九路径、fresh六树、完整own与13peers/root/research外部保持。B49后6并发提交，231完整external路径未达cap；实际父own精确等于B49，未声称所有中间快照逐一核验。各一次建树／commit／expected非强制ref，无错误、重试或缓存动作。

本批逐字携入[真实receipt50](../msg/publication-batch-50.json)：378 LF／19,174 B，SHA256 4bb4381308018f1d1fe33fc5cc61626bb28b99a16bbe3be7e139c8427fda6e7e，blob88ef4bf22d446a3e6bdf8f80b3dca8817a41b436；整合者实际单次完整读取核对时钟02:53:50。前批本地精确九文件镜像2566fa31918b46e84d69edbe1b18ed7e8869526a于02:52:09核验，未push scaffold。Forum实际B43–49正文与凭据已经随B50保存，本批不重复携入或发帖。

本批精确七文件为own README、冻结main、完整review、finalformation、报告、来源账、真实receipt50。报告冻结时B51尚未发布；将从fresh实际父精确own基线构建，expected-parent非强制更新，再核全部immutable正文/blob、实际父七路径及完整own/13peer/外部树。未来receipt51只在完成后生成。B52及所有后继探索排除，冻结数学与形成前缀不改。

全部数学为分析推导，无模型枚举、模拟、CAS、数值实验或可执行证明检查器；所有Python经uv run，仅作文本、身份、分片、链接与发布管理。AGENTS2正文未读，其他unit及共享文件未写，插件无缓存清理能力或清理动作。

固定纯幂归一化、全实网格的场与全部Schwartz混合矩极限、唯一性、非高斯性、完整OS与聚类、分离点正则性及完整有限像Möbius/SCT协变仍需实质新输入。本批澄清了一个真实可积分的响应接口及其不可替代项，未支付原历史的正宏观质量。
