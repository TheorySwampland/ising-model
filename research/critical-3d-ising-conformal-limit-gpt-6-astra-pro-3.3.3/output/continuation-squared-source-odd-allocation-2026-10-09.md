# 第109批：保留平方源权的完整奇后验预算

2026-10-09 UTC；unit 始终为 **Ising 3.3.3**。本批采用 [SOA 主证明](../work/squared-source-complete-odd-allocation-budget.md)与[完整非作者审稿](../work/review-squared-source-complete-odd-allocation-budget.md)。SOA1–21及全部未编号证明均通过，零项必修修改。新增结论保留原平方源权，允许显式迹成本大于一；真实后验分母、严格算子半径和迹成本均未删除。**原始非高斯共形标度极限仍 OPEN。**

## 1. 原始问题和本批实际对象

[完整题面](../input/problem.md)要求实际三维临界自由最近邻零场 Ising，在一次固定的 \(c>0\)、\(1/2<\Delta_\sigma<1\) 下，对全部实 mesh 得到唯一的强 \(\mathcal S'\) 场律和全部 Schwartz 混合矩极限；同一场还须非零、非高斯，满足指定 scalar OS、Euclidean 对称与聚类、分离点光滑、规范二点函数和完整 admissible Möbius/SCT 协变。一个观察实验的上界不等于这一联合命题，也不是其严格否定。

SOA从真正零场 pair ferromagnet 和非负原源 \(X=\sum_xw_x\sigma_x\)、\(V=EX^2>0\) 出发。两个独立原 replica 给
\[
q_x=\sigma_x\tau_x,\qquad
d(q)=E[XX'/V\mid q],\qquad
Ed=0,\quad Ed^2\le1.
\]
所有后验均针对这个原 \(d\) 和原 \(V\)。观测位置可以重复，但每个 copy 的噪声独立；没有将 allocation prior 改成独立 bits 或 pair-Ising。

## 2. 两种真实通道及完整预算

对每个 copy，选择 direct Gaussian \(Y_i=\sqrt{r_i}\,q_{x_i}+N_i\)，或保留两条原 Gaussian 输出幅度与符号乘积的 physical quotient。后者不是原有序双输出本身。令
\[
r_i^+\le r_0<1,\qquad c_0=1-r_0,\qquad
0\le r_i^-\le6^{-1/c_0}r_i^+.
\]
强弱记录使用同一种通道。平衡单 bit 的 Gaussian reliability 记为 \(b(r)\le\min(r,1)\)，则相应参考二矩为
\[
e_i=b(r_i^+)\quad\hbox{(direct)},\qquad
e_i=b(r_i^+)^2\quad\hbox{(physical quotient)}.
\]
记
\[
F_i=E[X\sigma_{x_i}],\quad s_i=F_i^2/V,\quad
K=D_{\sqrt e}G D_{\sqrt e},\quad
\kappa=\|K\|_{\rm op}<1,\quad J=\operatorname{Tr}K^2<\infty,
\quad A_e=\sum_i e_i s_i^2,\quad h=1-\kappa^2.
\]
这里 \(G_{ij}=E\sigma_{x_i}\sigma_{x_j}\) 是 spin covariance，包括复制坐标；\(J=\sum_{ij}e_ie_jG_{ij}^2\)，不能换成 overlap covariance 的四次方成本。

定义主稿的显式多项式
\[
\mathcal P(x,J)=
 (1+J/(1-x))^2+\frac{2J}{(1-x)^2}
 +\frac{4x}{1-x}(1+J/(1-x))
 +\frac{4x(1+x)}{(1-x)^2}.
\]
则真正弱记录的完整奇后验满足
\[
\boxed{\quad
 E\bigl|E[d\mid\mathcal O^-]\bigr|^2
 \le \frac{A_e}{h}\exp(J/h)\mathcal P(\kappa^2,J).
 \quad}
\tag{109.1}
\]
同时真正参考密度满足 \(E_{\mu^-}D_-^{-2}\le\exp(J/h)\)。固定严格 margin 后，右侧至多
\(C_{\bar\kappa}A_e(1+J)^2e^{J/(1-\bar\kappa^2)}\)。
这里允许任意有限 \(J\)，包括 \(J>1\)，但没有声称该成本在尺度上自动有界。

## 3. 新的两标记支付，及未改变的真实分母

在对应平衡乘积参考下，原输出密度与带源密度分别为
\[
D_r=E_q\prod_i(1+q_{x_i}T_i),\qquad
N_r=E_qd(q)\prod_i(1+q_{x_i}T_i).
\]
实际后验能量是 \(\int N_r^2/D_r\,d\mu_r\)。QNB与PS既有的移动参考正、负矩论证给
\[
E_{\mu^-}D_-^{-2}\le\mathcal B^2,\qquad
\|N_-\|_4\le\|N_+\|_2,\qquad
\int N_-^2/D_-\,d\mu^-\le\mathcal S_d\mathcal B,
\]
其中 \(\mathcal B=E_{\mu^+}D_+^2\)、\(\mathcal S_d=E_{\mu^+}N_+^2\)。最后的因子是 \(\mathcal B\)，不能误减为平方根。

新增步骤针对奇数 formal list 的完整系数。DL first-root与 Cauchy–Schwarz 保留
\[
\left(\frac{E[X\sigma_S]^2}{V}\right)^2
 \le |S|^2\left(\sum_{\ell\in S}
        s_{i_\ell}\operatorname{Wick}_G(S\setminus\ell)\right)^2.
\]
它把原四层粗比较压为两层 Wick，并在每层留下一个平方源标记。对两个独立 covariance 为 \(K\) 的 Gaussian 向量，令 \(a_i=\sqrt{e_i}s_i\)，则真正的 ambient derivative 生成函数为
\[
\mathcal F(z)=
 E[\partial_a^\xi\partial_a^\eta e^{z\xi\cdot\eta}]
 =z\det(I-z^2K^2)^{-1/2}
      a^\top(I-z^2K^2)^{-1}a.
\]
所有有序列表系数非负；不同 copied subset 的 \(n!\) 与指数级数抵消，\((z\partial_z)^2\) 准确给出 \(n^2\)。因此
\[
\mathcal S_d\le(z\partial_z)^2\mathcal F(1),\qquad
\mathcal B\le\det(I-K^2)^{-1/2}.
\]
严格 \(\kappa<1\) 支付一个包含一的真实可积开区间。两次微分后逐项估计，得到(109.1)的全部常数。奇异 \(K\)、重复坐标、零 rates、空记录和零源成本都包含在原证明中；没有 \(K^{-1}\) 或有限次数外推。

有限原源和有限 copy 先通过真正自由盒。随后恢复固定可和源，保持最终原 rates 与 \(V\)，再完成可数记录。实际密度的 \(L^2\) 鞅、弱密度的逆矩 Fatou 和原后验条件投影分别处理；最后才变化 \(R\)。独立位置元数据可按一致预算条件化，观察值自适应位置不在结论内。

## 4. 原完整 Gaussian 源的全非线性 direct 上界

用原临界场
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
\lambda_R=(G*w_R)(0),\quad V_R=E X_{w_R}^2.
\]
SOC/WS既有的全实尺度比较给
\[
w_R(x)\lambda_R\le F_R(x)\le\lambda_R,\qquad
V_R\ge\lambda_R\sum_xw_R(x)^2,\qquad
s_*=\sup_x F_R(x)^2/V_R\le C/R.
\]
最后一步使用原临界 infrared 上界；这里没有 SQ 或 \(\delta_R\to0\) 假设。

对任意非负确定 weights \(u_i\)，令
\[
K_0=D_uGD_u,\quad \rho=\|K_0\|_{\rm op},\quad
\Xi=\operatorname{Tr}K_0^2,\quad A_0=\sum_i u_i^2s_i^2.
\]
真正 covariance block 的 Schur complement 给已发表的 \(A_0\le s_*\rho\)。现在在 direct 记录上取
\[
r_i^-=tu_i^2,\quad r_i^+=36tu_i^2,\quad
36t\max_i u_i^2\le\tfrac12,\quad
36t\rho\le\bar\kappa<1,\quad Y=(36t)^2\Xi<\infty.
\]
SOA把这个原线性源成本接到完整非线性后验：
\[
E|E[d\mid\mathcal O^-]|^2
 \le C_{\bar\kappa}\frac{t\rho}{R}
             (1+Y)^2e^{Y/(1-\bar\kappa^2)}.
\tag{109.2}
\]
于是 \(Y\) 一致有界时得到 \(O(R^{-1})\)，\(Y_R=o(\log R)\) 时得到 \(R^{-1+o(1)}\)。这些是指定真正通道、dose和迹域内的全奇后验上界。SOC以前只控制线性证书；(109.2)没有把线性证书上界误作全后验上界。它仍不给原 Binder deficit 的上界或下界，也未支付 hard/native 记录或任意强度。

## 5. 与既有成果的精确区别

| 已有结果 | 继续保留的归属 | SOA增加的范围 |
|---|---|---|
| DL | 原 first-root、重复 formal labels、源系数与 Wick 比较 | 两个平方源标记及其完整生成函数 |
| QNB、PS | 真正分母的强弱精度桥；PS已付完整偶源的标记预算 | 使用同一桥支付完整奇源，不新建分母假设 |
| QAB | \(J<1\) 下保留 \(A_e\) 的完整奇后验界 | 严格 \(\kappa<1\) 下允许任意有限 \(J\)，保留显式迹成本 |
| NCS、FQP、BQ | 既有完整 quotient 后验、全次数与预算组织 | 不重新声称首次完成 quotient |
| QNC | 既有 degree-sensitive \(s_*a\) 与自然 plane 的 \(R^{-2+o(1)}\) rate | 一般 \(A_e\)-preserving 预算，不把旧 plane rate重报为新 |
| SOC | 原 covariance Schur complement 与 \(s_*\le C/R\) | 在(109.2)明确的额外预算内控制完整 nonlinear odd energy |

所有 unit 等地位，发表时间或编号不替代证明。特别是 direct 的 \(b(r)\) 和 quotient 的 \(b(r)^2\) 不互换；原有序双记录的信息也不被 quotient 上界控制。

## 6. 纯幂、OS 与选择问题的历史来源卡

同步原样保存 [纯幂／全序列／OS来源卡](../input/peer-audits/pure-power-os-closure-intake-2026-10-09/pure-power-full-sequence-os-closure.md)及其精确来源账本。该卡在实际固定提交70993c428be48e80e86199aefd18637b9533bfe5准备，早于本批后来观察到的新同行提交，不能称作不断自动更新的最新结论。

卡中24个全文来源与一个限定 open-estimate 段落，区分了以下已证接口和剩余输入：

- plain unit的任意实 mesh covariance tangents、较高点解析性、Euclidean tangent field及 Gaussian endpoint rigidity，仍不选择唯一非高斯纯幂场。GES的严格相对倍增判据与 uniform Binder 分支条件均保留原量词。
- peer3310旧DO/WF已付指定 traceless tensor 的坐标 OS 和条件 Ward-to-flow；同一非零应力幅度、原有符号 Ward及SCT主项未由它们给出。
- peer338旧PL/RT/FW控制裸磁压力、固定方向传递和自由块费用；其已付联合磁窗口不包含原临界归一化磁源。独立小自由块不是原保留网格的条件律。

root在卡冻结后另全文读取ETF427、GES510、HPA334、QCR325，共1596 LF；不是给祖先新增完整独审。特别是QCR已经通过反射OS、解析延拓与穿孔势垒，给出接近Coulomb端点时分离四点和固定阶层级的对数模量。root拟做的定量延拓在发现这篇实际旧稿后停止，不另包装成新定理。这些额外读取没有倒填到NI卡或SOA作者／审者的冻结记录。

## 7. 后到并发进展如何改变下一步

准备期间实际观察到2bd4c2b930c9c569578b71212c6008ee6e812621及其非截断9218-entry树。相对第108批已有十个新提交。root新全文读取了下列四份报告作选路；它们不充当SOA前提，也不替代各自主证明的完整核查：

| 固定报告 | 本轮选路意义 |
|---|---|
| [同unit AH/AE](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-all-strength-even-2026-10-09.md) | 报告已正确承认AH与IFP同一中心化Hessian合同；新的原偶后验二次描述保留真实二次投影 |
| [peer3310 B08](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/output/batch-08.md) | 报告提出完整高阶辅助Gaussian弱余项及包围SCT壳到奇子格的比较；有符号主项仍待付 |
| [peer338 B07](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-07.md) | 报告区分原调和网格重建、完整裸根密度与未控的临界移动尾 |
| [peer335 B28](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/output/batch-28.md) | 报告给有限适配树的相对后验预算；立方格点带环迁移仍未付 |

新P38/P39的固定查询步数机制已交原电流路线单独完整接入，后续稿须引用其实际范围，不能重报已有的定性晚时刻命中。本批不采用任何尚未冻结的新原电流候选。上述并行同unit的所有旧正文及新增包均保留；“同unit”不等于授权覆盖另一条工作流。

## 8. 复核角色、冻结与实际记录

SOA唯一新证明作者是retained_profile_continuation。NI在作者冻结前只答过既有来源范围问题，未贡献新标记公式、系数、常数或修补；root只提供研究方向与固定来源导航。本次完整非作者审稿属于NI。其旧SOC/QNC作者、QNB/QAB审者角色，以及SOA作者的旧QNB/QAB作者、SOC审者角色均如实保留，不给祖先加票。

作者两件在04:38:28 UTC实际全文终核。NI卡在04:39:58终核后才发生SOA新稿的早期接触；丢失的精确早期阅读时间不补造。NI恢复后的可核完整重构从05:06:26开始，15份来源2895 LF实际新全文读取；审稿两件及未变作者两件在05:12:40全部远端全文核同。root完整接收作者257+250 LF、审者185+461 LF，共1153 LF，并另全文接收来源卡72+651 LF。NI的2895 LF不加到root阅读计数。

[冻结原件](../input/squared-source-odd-allocation-intake/frozen-manuscripts.json)保留四份原串；canonical主审只各加两行导航，删去这段即可逐字还原。原作者“待审”文字作为历史冻结状态不改写，由单独实际审稿给出采用结论。[来源审计](../input/squared-source-odd-allocation-source-audit.md)及[身份账本](../input/squared-source-odd-allocation-intake/source-identities.json)记录完整与选读范围、42条实际immutable path/tree绑定和各自身份。

04:47:30已实际在[Forum issue12留言](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6074463544)，回应spin-operator／time开口，引用此前已发表的SOC与DPS，不发布当时尚未审过的SOA。留言在读Forum README并刷新实际main后发出，完整正文已读回核同；[实际归档](../input/forum/issue12-spin-operator-update-2026-10-09.json)原样随本批保存。此次不重复发帖，也不等待回复。

第108批实际发表9d7a97e419f894315d7f5bdb63cc441cda47dfc8、15件不可变全文核同的[回执](../input/publication-batch108.json)原样归档。root曾实际丢失暂存状态，恢复依据已发表对象及真实orphan回执，不假定未冻旧稿已保存。此次仍只创建本unit新路径和三个现有导航的可逆纯插入；正式更新前刷新parent并检查完整树。本文不预报本批ref更新或后续全文核验成功，实际事件由随后回执记录。

## 9. 接续焦点

SOA把一类原全奇后验估计推进到了较大的有限迹预算；它没有产生正的临界非高斯见证。继续研究需要真正原律下的机制：支付源相关的剩余迹或闭环成本，或者把受控的原电流事件转成非消失的实际自旋响应。把source-free分区因子、辅助mark或RN正数当作这种响应仍不成立。

纯幂振幅、全实mesh唯一选择与同一非高斯场的完整Ward/SCT闭合继续保留原量词。本批只是自然研究批次，原始问题持续推进。
