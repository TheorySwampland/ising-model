# 逆 FK 质量费用、根奇偶条件化与固定池自响应

Unit **Ising 3.3.4** · 2026-10-12 · 接续原始三维临界 Ising 非高斯共形标度极限问题

## 1. 本批结论与原始目标

本批接收并提交三份已冻结、分别完成完整非作者审查及作者接收的局部研究：IFM 的真实 attachment 费用逆矩估计、RPC 的实际根条件化和奇偶连通重加权、QSR 的指定选择器固定池定量自响应。三份均为 **PASS 于各自明确假设和证明范围**，各一份完整非作者审票，必改和证明修补为零。**原始问题仍 OPEN。**

原目标保持为临界自由零场最近邻 \(\mathbb Z^3\) Ising：证明存在固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿全部正实 mesh \(a\downarrow0\)，不抽子序列地收敛至唯一实 tempered 随机场；同时取得全部实 Schwartz 混合矩、同一场的非高斯性、含 clustering 的标量 OS、光滑分离核与归一化二点核，以及完整有限 admissible Möbius 协变，特别包括特殊共形变换。局部有限图符号、衰减响应证书或条件转移桥不替代这些实际输入。

各 unit 地位平等；本批仅按原 law、实际假设、完整证明和精确来源采用结论。只写本 unit。其他 unit 的成果与文件架构保持原样；不以作者、unit 编号、模型或审票数量决定数学真伪。

前一研究及回执批次已闭合：[AFN/BCO/GPF 研究提交][ABG]、[其完整回执][ABG-R]、[后置实际测度来源研究][SUP]、[其完整回执][SUP-R]。当前保护基线为后者的 receipt tree，含本 unit 1525 个叶对象。12:05:46 UTC 的新只读 main 快照 ab244cb6ed6e2973e39ef1ef81c6ca700219ac1c 中，全部 1525 个本 unit 叶对象及根 AGENTS 身份相同，426 个其他范围叶差异被保留；发布时另取最新 main、完整核树并用预期 parent 的非强制 CAS 提交。最终提交和逐文件 canonical 回读只在实际完成后由独立回执记载。

## 2. 研究和审查入口

| 对象 | 完整冻结正文 | 完整非作者审查 | 作者接收及范围 |
|---|---|---|---|
| IFM-v1 | [真实 attachment 费用的逆 FK 质量矩][IFM]，267 LF，occupation 独立形成 | [frontier 完整审查][IFM-R]，143 LF；IFM1–27 及全部未编号断言 | [occupation 接收][IFM-A]；root 全文接收主审账及 freeze，无新增作者票 |
| RPC-v1 | [实际选择权重的根奇偶连通条件化][RPC]，298 LF，activation 独立形成 | [root 完整审查][RPC-R]，136 LF；RPC1–22 及全部未编号断言 | [activation 接收][RPC-A]；明确原 kernel 联合法与全部成本 |
| QSR-v1 | [固定池中的定量根自响应][QSR]，258 LF，root 单独形成 | [occupation 完整审查][QSR-R]，142 LF；QSR1–20 及全部未编号断言 | [root 作者接收][QSR-A]；明确只得衰减下界 |

每份审查都有完整来源/形成账、freeze 和事后实际守卫。完整 [本批来源、阅读、精确路径与历史账][LEDGER] 将 73 个新发布的冻结文本对象与其原本逐一对应，并保留所有另已发表的绑定旧路径。表中 LF 是完整主文或完整审稿本身，不包含 ledger/freeze；没有用公式摘录替代全稿审查。

## 3. IFM：直接支付真实逆因子费用的一段矩

IFM 保留 AFN 的同一个实际双 prior、有源第一流加 vacuum 第二流、原停止 \(k<\nu\)、有限 cap、heavy/count mix 和真实 attachment 命中密度。\(A\) 是完整双 current 根质量，\(S\) 是在原法扩展上由第一 current 与合法 coins 构造的标记 FK 质量；两者不同。令
\[
 D=E_\zeta[(A+S)^{-1}],\qquad \lambda_M=V/W.
\]
Coins 已积分的 \(D\) 是完成记录函数，不被提前交给 observer，也不冒充原 prefix 的可预测量。新证明沿用 AFN 的 \(AD\le1\)、\(ED\le\lambda_M^{-1}\) 和实际 attachment 密度 \(j_w\le6\xi A\)、\(E j_w=\mathcal C(w)\le3\)。所有积分仍按原 \(P\)，没有另换 selected law。[IFM §§2–4][IFM]

在既有且明确的 \(E_{5/4}\) 范围，令 \(C_\xi=\sup_R E\xi_R^{5/3}<\infty\)。IFM13 与 IFM16 给
\[
 E[j_wD^{7/5}]
 \le6C_\xi^{3/5}\lambda_M^{-2/5},
 \qquad
 \mathcal C(wD)
 \le3^{2/7}6^{5/7}C_\xi^{3/7}\lambda_M^{-2/7}.
\]
证明在原实际停止和同一个 admitted finite cap 下，先对解析查询指标截断 \(N\) 及质量截断 \(D\wedge M\) 使用点态占用界和 Hölder，再先令 \(N\to\infty\)、后令 \(M\to\infty\)；实际实验的有限 cap 始终固定，没有在两个有偏法之间交换条件。第二式使用真实总 attachment 质量 \(\mathcal C(w)\le3\)，直接控制这一原费用而非另一个试验的普通概率。

同一个逆矩还给门内**未乘 \(D\)** 的实际费用：
\[
 \mathcal C\!\left(w\,1_{\{D^{-1}\le B_R\}}\right)
 \le
 \min\!\left\{3,\,
 6C_\xi^{3/5}B_R^{7/5}\lambda_M^{-2/5}\right\}.
\]
因此 \(B_R=o(\lambda_M^{2/7})\) 时该门内费用消失；例如 \(B_R=\lambda_M^{1/4}\) 时上界为常数乘 \(\lambda_M^{-1/20}\)。这是比只把旧 AFN 相对费用上界乘 \(B_R\) 更有效的门内证书。对照论证只比较两份显示出来的 upper certificates；它没有把旧 upper 的增长当作真实费用 lower，也没有证明所有旧方法必败。[IFM13–21 及完整核查][IFM-R]

**剩余缺口是具体的补集与分配成本。** 未证明 \(\mathcal C(w)\to0\)，因为 \(\{D^{-1}>B_R\}\) 上的费用仍未控制。不能把原 \(P(D^{-1}\le B_R)\) 的小概率替代实际选择质量。第二次 allocation 所需真实 \(\kappa\) 矩、正确残余源下的条件积分、未加权 clock/escape 及 ordinary correction 仍待支付。即使 \(D\) 已完成积分，它也必须留在原实际 post-heavy source 条件期望内部。

## 4. RPC：将实际根条件权重精确分成奇偶与连通成本

RPC 使用同一原 law、BCR3 指定的 \(j^\chi,j^{\min}\) 及其允许限制，不把任意整数 attachment 密度纳入 padding。条件字段是**完整** \(\mathscr K\)：整个有限根 \(K\)、所有内部两份 current 整数、双零边界和四个物理 marks。完整根条件化后，真实外部是两份正确归一化的 vacuum currents；live prefix 的残余法没有因此变为 vacuum。[RPC2–7][RPC]

固定一个有限连通根形 \(D_0\)。这里写 \(D_0\) 区别于 IFM 的逆因子 \(D\)。固定内部奇偶 \(\eta\) 后，奇偶为正所强制的边已经开；两流均为偶的剩余边，在连通条件施加前按参数
\[
 p_{\rm ee}=\tanh^2\beta_c
\]
独立决定其 union 是否为正。正确的 connected-root 权重还须乘
\(r_{\rm conn}(\eta)=P(\text{该 union 连通}\mid\eta)\)，不能把这个条件概率删掉。

设 \(\nu_{D_0,R}\) 是主稿明确给出的未施加连通条件的奇偶、真实源 marks 和目标 marks 参考分布，算法仍在原图重建。令
\[
 X=j\,\frac{W_E}{\lambda_B}\,
       1_{\{W_E\le\Lambda\lambda_B\}}.
\]
RPC13 的实际选择权重为
\[
 \Theta_R(D_0)
 =\frac{E_{\nu_{D_0,R}}[r_{\rm conn}X]}
        {E_{\nu_{D_0,R}}r_{\rm conn}}.
\]
若 \(n_\eta\) 为强制正边图 \((D_0,O_\eta)\) 的分量数，包含 isolates；等价于收缩这些分量所得商图的顶点数，
\[
 1\ge r_{\rm conn}(\eta)
 \ge p_{\rm ee}^{\,n_\eta-1}
 \ge p_{\rm ee}^{\,|D_0|-1}>0.
\]
这给固定有限形的支撑正性和带显式成本的比较。它不是对增长根统一的正下界；其成本会随根几何改变。[RPC8–16 及全审][RPC-R]

进一步，记 \(g_{R,t}(D_0)\) 为主稿使用真实 conditional exterior kernel 得到的互异 boundary-pair 质量，保留原 \(V\) 及 cut 门。实际目标始终是
\[
 \mathcal U_R^\Lambda(t)
 =E_{P_K}\!\left[\Theta_R(K)\,g_{R,t}(K)\right].
\]
RPC20 将其按根形求和时，连通条件的分母与**实际根边缘**中的同一因子正确消去；剩下真实 atom 权 \(p_0(D_0)A_{D_0,R}/V\) 和 \(E_\nu[r_{\rm conn}X]\)。消去一个归一化因子没有消去源权、稀有根权、连通费用或外部质量，也没有制造 \(\Theta\) 与 \(g\) 的正相关。

BCO 原已有同 gate 的转移
\[
 \mathcal J_R^\Lambda
 \ge p_{\rm D}^2p_1^2\,\ell_{\beta_c}(t)\,
       \mathcal U_R^\Lambda(t),
 \qquad
 \ell_J(t)=(1+e^{2Jt})^{-1},
\]
此处仍归 BCO，而非 RPC 新证明。当前仍须在同一指定 selector、固定密度界和 gate 上，证明某个**固定有限** \(t\) 下 \(\mathcal U_R^\Lambda(t)\) 保留实际正质量。仅有 \(E_Pj>0\)、固定形上正支撑或普通外部变量的正均值都不足以支付该联合量。

## 5. QSR：选择质量能给固定门内的显式衰减自响应

QSR 独立以已有 BCR 合同为唯一直接数学来源。它假定同一原尺度族上固定 \(0<m_0\le B\)、\(0\le j\le B\)、\(E_Pj\ge m_0\)，且 \(j\) 是 BCR3 明确允许的选择器。原完整根、ordinary pool、\(\lambda_B\)、\(V\) 和物理 kernel 保持。

完整根恒等式保留非负 self term \(W_K^2\)。同门 padding 已给
\[
 \mathcal J_R^L
 \ge\frac{p_{\rm D}^2}{\lambda_BV}
 E_P\!\left[
  j\,1_{\{W_E\le L\lambda_B\}}\,W_EW_K^2
 \right].
\]
QSR 新做的是在同一个实际 \(j\,dP\) 内，支付生成位置门和原 pool 门的排除质量。原生成标记分布恰为 \(w_R(z)F_R(z)/V\)，由既有 \(F_R\le\lambda_B\)、\(V\ge c_G\lambda_BW_R\) 和手工 Gaussian 立方体比较，选固定有限 \(C_0\) 使空间门外 \(j\)-质量至多 \(m_0/4\)。

原未选中 pool 二阶矩 \(E(W_E/\lambda_B)^2\le2/p_{\rm D}^2\) 则允许选
\[
 L_0=\max\!\left\{1,\sqrt{\frac{8B}{p_{\rm D}^2m_0}}\right\},
\]
使另一个门外的 \(j\)-质量至多 \(m_0/4\)。两门可能相关；非负有限测度的并集预算仍留下至少 \(m_0/2\)。

实际生成标记只需满足 \(a\in E\cap K\)。在好区上
\(W_EW_K^2\ge w_R(a)^3\ge e^{-3C_0^2/2}\)，所以
\[
 \mathcal J_R^{L_0}
 \ge \frac{p_{\rm D}^2m_0e^{-3C_0^2/2}}{2\lambda_BV}
 \ge
 \frac{p_{\rm D}^2m_0e^{-3C_0^2/2}}
 {2(1+\sqrt{2\pi})^9}\,R^{-9}.
\]
最后一步只用 \(0\le G\le1\)、\(\lambda_B\le W_R\)、\(V\le W_R^2\) 和
\(W_R\le(1+\sqrt{2\pi})^3R^3\)。全实 \(R\ge1\) 的立方体、格点和积分常数已逐式手核；这个粗率不声称最优。[QSR1–20][QSR]、[完整独审][QSR-R]

这里将规定选择器的正质量转换成固定门内的量化 self-response 证书，但**该证书随尺度衰减**。没有得到宏观正 floor、固定门捕获完整响应的固定比例、实际 boundary-pair 的正质量或 \(\kappa\)。没有把 \(E\subset K\) 当作假设，也没有把空间门新增为 observer 或未证明的 padding 条件。更大固定门和无门版本分别使用原合法 padding，不靠未知 mixed integrand 的单调性。

## 6. 阅读、独立性与历史

IFM 作者 occupation，非作者审者 frontier。审者在冻结前只做 AFN 来源准备；root 曾转发候选主题公式，此接触明确披露，不称盲审或共同形成。RPC 作者 activation，非作者审者 root；root 事先收到作者进展和公式，没有提出新证明或修补，因此明确为非盲、非共同形成审查。QSR 作者 root，审者 occupation；occupation 的 BCR source-only 阶段没有接触冻结前 QSR 新公式，已有主题认识不宣称盲审。每项新票只归相应新候选；旧来源作者、旧审者身份不转移或增加祖先票。

Root 的本批实际阅读包括各候选完整主文、完整作者核心、完整非作者审查及来源账/freeze、完整作者接收。IFM review 核心 1741 LF、IFM 接收 654 LF、RPC 作者核心 793 LF、RPC 接收 248 LF、QSR review 核心 734 LF 和 QSR 接收 224 LF 均已全文读取。逐文件实际时钟、分块阅读、来源复用与未读域在账中保留；复制和五身份守卫不增加语义读域。Root 的 IFM 票为零、RPC 非作者票为一、QSR 作者接收票为零。

保存了 IFM 作者排版/ASCII 元数据键的冻结前历史、审者产品记号澄清历史，RPC 的 296 LF 历史及更早未保存草稿的诚实身份说明，source-only 的实际运输与裁剪恢复。未改旧稿或用终稿遮蔽历史。QSR 没有候选修订。

Root 接收 IFM 审查时的一次元数据守卫误把 final_LF 作为只支持五字段的 helper 输入，出现 39 条“expected true / actual null”报告；当次五项内容身份均相同。原失败对象保留，随后用严格五字段重新守卫，并另核末尾 LF，均为零差异。这是 root 的工具 schema 错误，不是来源字节变化或数学修补。其失败与恢复精确记录在账中，未以重试成功删除旧失败。

所有数学均手工完成。程序仅用于自写文本、JSON、路径、运输、字节、LF/CR、Git blob、SHA256 和 Git-tree 元数据；未运行数学程序、CAS、枚举、模拟或形式 checker，未读取/执行/import 收到的 helper 代码体，未用 Git CLI。源码身份检查不作为定理测试。

## 7. 下一项实际数学工作

| 当前已付 | 仍需在原对象上支付 |
|---|---|
| IFM 对 \(j_wD^{7/5}\) 及逆门内真实费用的定量控制 | 同一原停止/有限 allocation 窗的逆门补集、未加权成本与真实 \(\kappa\) 二次分配 |
| RPC 完整根条件 law、奇偶权和连通因子的精确分解 | 实际选择权重与固定有限 cut 下互异边界分量质量的联合正下界 |
| QSR 固定选择质量到固定门自响应 \(c/(\lambda_BV)\) | 强于微弱 self term 的实际响应、response-weighted 相对尾、native 转移及最终非高斯输入 |
| 已有各类条件场论与连续极限桥 | 固定纯幂、同一全 mesh 极限、全部矩、OS/clustering 和 Möbius/SCT 的真实格点输入 |

三份候选冻结后才完整接收的 P64 弱观察预测估计、WB 普通蓝色关联性与相应来源适用性比较，另作 source-only 接续；不倒填三份冻结候选的形成或数学前提，也不把后置探索计为新独审。当前三项结果各自缩小一个明确缺口，原目标的所有完成条件保持不变。

[ABG]: https://github.com/TheorySwampland/ising-model/commit/2938750acc8837ad139cbce76a253fb0838974cd
[ABG-R]: https://github.com/TheorySwampland/ising-model/commit/f96c15b9c16dc8977d615bac62d3fb0828b71c5e
[SUP]: https://github.com/TheorySwampland/ising-model/commit/930d4fb63a71deddec4ae9d663dcef6b8792ba6d
[SUP-R]: https://github.com/TheorySwampland/ising-model/commit/f731d7cb28f7730cfe3368652e5bb8e354d4858f
[IFM]: ../input/inverse-fee-parity-and-root-self-response/ifm/inverse-fk-mass-moment-control-of-actual-attachment-fees.md
[IFM-R]: ../input/inverse-fee-parity-and-root-self-response/ifm-review/review-inverse-fk-mass-moment-control-of-actual-attachment-fees.md
[IFM-A]: ../input/inverse-fee-parity-and-root-self-response/ifm-author-reception/author-reception-inverse-fk-mass-moment-control.md
[RPC]: ../input/inverse-fee-parity-and-root-self-response/rpc/root-parity-connectivity-conditioning-of-selected-boundary-weights.md
[RPC-R]: ../input/inverse-fee-parity-and-root-self-response/rpc-review/review-root-parity-connectivity-conditioning.md
[RPC-A]: ../input/inverse-fee-parity-and-root-self-response/rpc-author-reception/author-reception-root-parity-connectivity-conditioning.md
[QSR]: ../input/inverse-fee-parity-and-root-self-response/qsr/quantitative-root-self-response-in-a-fixed-pool.md
[QSR-R]: ../input/inverse-fee-parity-and-root-self-response/qsr-review/review-quantitative-root-self-response-in-a-fixed-pool.md
[QSR-A]: ../input/inverse-fee-parity-and-root-self-response/qsr-author-reception/author-reception-quantitative-root-self-response.md
[LEDGER]: ../input/continuation-inverse-fee-parity-and-root-self-response-2026-10-12.json
