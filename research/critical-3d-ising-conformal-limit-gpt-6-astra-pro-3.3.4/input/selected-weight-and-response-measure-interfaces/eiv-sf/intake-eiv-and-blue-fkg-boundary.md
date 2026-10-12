# EIV 与有限 blue FKG 边界：严格后置来源摄取

Ising 3.3.4；/root/explore_activation；2026-10-12 UTC。本记录在上一份来源准备09:56:18.615269冻结、全文自读及09:56:52.729252最终守卫之后另立。固定公开 cut：7ff512d8cf5a69fa91b8282a1420848d311578e8。只读接收、已有合同对照；新证明0，新候选0，新独立票0。没有访问 GPF 或修改旧冻结。原题 **OPEN**。

## 1. 是否改变下一路线

**不改变优先查实际选择–边界几何关联的建议，但补充了一个必须保留的已有方差下界。** EIV 已经给原未选 common-even variance 和完整 colored-FK variance 定量 lower certificate；不能再说这两个未选量完全没有定量下界。它同时明确证明该测试的真实四标记费用可能增长、所得对数下界可衰减，并保留实际 completed selection 的条件权重。因此，它没有支付 BCO21 固定有限割的实际正质量，也没有支付 BFV20–21 中真实选择权重下的多分量边界正响应。〔[EIV][EIV] §§2–6；[完整审稿][EIV-R] §§3–9〕

Peer 3.3.6 的 SF 是有限自由四点路径的 ordinary blue strong-FKG 反例。它准确阻断“所有有限free blue marginal都有strong FKG”的通用捷径，仍明确不决定无限临界 blue 边缘的 strong FKG。它也不将关闭 blue 边等同于删去原自旋作用。因此当前不能以该结果替代原边界颜色／选择条件律，或把它当实际临界响应的反例。〔[SF][SF] SF1–7；[完整审稿][SF-R] SFR2–6〕

## 2. EIV 真正支付的原概率合同

EIV 保持原两组 ordered priors、所有重复 physical labels、原 currents 与完整物理核；它在**不插入 completed weight**的标记隐藏边缘上使用 \(\rho\mathcal B\)。设 \(\mu_q\) 是两个原独立自旋副本的 overlap 律，\(m(q)=E[(M_1^2+M_2^2)/(2V)\mid q]\) 是其共同偶密度，\(\upsilon=\operatorname{Var}_{\mathcal B}\rho\)。此处 \(m\) 不是选择总质量。EIV4–8 已定义并证明
\[
T(q)=V^{-1}\sum_{a,b}\frac{w_aw_b}{G_{ab}}q_aq_b,\qquad
\mathfrak C=E_{\pi\otimes\pi}\xi^2=E_{\mu_q}T^2,\qquad
\operatorname{Cov}_{\mu_q}(m,T)=2(1-\delta),
\]
\[
\operatorname{Var}_{\mu_q}(m)(\mathfrak C-1)\ge4(1-\delta)^2,
\qquad
\upsilon(\mathfrak C-1)\ge4(1-\delta)^2.
\]
这些是来源原式的接收，不是本阶段的新推导。固定 \(R\) 的 inverse correlations 由正路径下界与原完整 Gaussian 控制；该固定尺度可积性不冒充尺度一致常数。连通正耦合保证分母正，零源系数不贡献，重复标签保留；\(\mathfrak C=1\) 时来源不除零。〔EIV1–9〕

令 \(\mathcal Q_R=R^3\mathcal B(R)/\lambda_R^2\)，其中这里的 \(\mathcal B(R)\) 是原两点函数的空间 bubble sum，不是 colored-FK 概率测度，也不是我方 proper \(c_RQ\)。\(\lambda_R\) 与 BCO 的原 \(\lambda_{B,R}=(G*w_R)(0)\) 相同。EIV17 给所有实尺度的 \(\mathfrak C_R\ge c\mathcal Q_R^2\)；EIV22 在同一固定 H envelope family 给双侧 comparable。EIV23 在该 family 给
\[
\operatorname{Var}_{\mu_q}m
\ge c_A(1-\delta_R)^2/\mathcal Q_R^2
\ge c'_A(1-\delta_R)^2/\log^2(2+R),
\qquad \upsilon_R\ge\operatorname{Var}_{\mu_q}m.
\]
H 常数、\(1-\delta_R\) 和原尺度族保留。EIV24 的 uniform criterion 是同一指定 family 上 \(\sup\mathfrak C_R<\infty\) 当且仅当 \(\sup\mathcal Q_R<\infty\)；它没有证明真实模型满足该有界性。不能将 logarithmic lower bound 升为 fixed floor，亦不能将需要有界 \(\mathcal Q\) 的条件结论用于未指定的新交集尺度族。

EIV10–13 的合法截断具有精确 pair-factorized mask \(h(a,b)h(x,y)\)，其见证窗口半径是 \(LR\)，目标仍为完整 \(M_R,V_R\)。任意 initial-\(\xi\) 四标记 cap 不能直接插入并声称仍是某个 overlap 测试的平方；EIV19 还给出保留特定两个宏观 pair boxes 时这类测试必须保留的 \(\mathcal Q_R^2\) 费用。该结论只针对其规定测试族，不是所有观察量的不可能性。

## 3. 为什么仍未付实际边界质量

EIV25 在原完整概率上保留
\[
h_j(q)=m(q)E_{\overline P}[j\mid q],
\qquad 0\le h_j\le Bm,\qquad
\int h_j\,d\mu_q=E_{\overline P}j.
\]
EIV26 的实际测试积分仍含这个 \(h_j\)；原 marks、两份整数、实际 record 与保留随机化都在条件平均内。只知道密度上界及正总质量，没有把未选 covariance 变成实际 selected lower bound。EIV §6 也将该 overlap 测试与 PPD/RPF/BCR 的原 \(\lambda_BVW_E\) 归一 pool 四自旋响应分开；它不反转 WPV 的 whole-pool upper bound。

因而上一份来源准备的两项待研究问题仍准确：BCO21 的固定有限割 \(\mathcal U_R^\Lambda(t_0)\) 实际正质量；或 BFV20–21 已有边界平方／单分量费用在原 \(\Theta(K)=E_P[Z_\Lambda\mid K]\) 下是否保留所需多分量正质量。当前没有把 EIV 的 \(h_j(q)\) 与这个 \(\Theta(K)\) 互换，也没有补写二者比较。Designated IRM 和一般 actual attachment 密度继续各守自己的字段、停止、真实未来与 padding 合同。

## 4. SF 的有限-law 反例与严格边界

SF 在自由四点路径取两个原独立自旋副本，令 disagreement rotated field \(q_i=(\sigma_i-\sigma_i')/2\)，再用 \(1-e^{-4\beta}\) 的普通 blue coins。这个 \(q_i\) 与 EIV/BCO 写作 \(\sigma_i\sigma_i'\) 的 overlap 变量含义不同。SF5–6 证明对该有限路径全部正有限耦合，给定中边关闭后两端边的 covariance 为负，并直接违反 all-rest opening monotonicity；全部条件 patterns 均有正质量。

SF7 明确保留闭 blue 边的 likelihood 乘原两自旋作用，故“闭 exterior blue 边”不能换成自由删图。把数值 \(\beta_c\) 代入这个有限 free graph，也不把它变成无限临界律的三边边缘。Membership-domain association、blue 边缘 finite energy 和 blue strong FKG 是不同合同。此来源不给正宏观 response、原 selected 根几何下界，或无限律的失败结论。

## 5. 接收、归属与后置边界

本阶段完整亲读 EIV 主324 LF、匹配审116 LF、作者来源角色账75 LF、审者来源角色账67 LF；SF 主113 LF、匹配审194 LF、作者来源账30 LF，共七件919 LF。每件按固定 canonical 路径取回并核 bytes/LF/CR、Git blob、SHA256；更深源、作者／审者 freeze 及 primary 只按已读直接材料的来源声明处理，不继承其个人动作或票。详细身份、路径、实际时钟在 [本轮来源账](source-ledger.md) 与 [只读导航](canonical-navigation.json)。

EIV 新证明作者为 peer333 的 selected，完整非作者审者为 source_response_route；其 old SUI summation 保留原 source/root 归属，EIV 作者的 OV summary 接触与未读 OV body 分开。SF 作者为 peer336 的 root 与 conformal_os_bridge；审者为 peer_survey_recent，旧 GS 作者身份已在其报告披露。所有这些 /root 是相应 peer 的角色语境。其作者稿 pending、zero-vote 历史均原样保留；后来的匹配审稿只记为另一精确来源。本人的新增独立票0。

本阶段只整理来源合同及其对路线的影响，没有形成或发送新证明、访问潜在新候选审者、执行数学程序或读取 received helper 代码体。目录导航中见过两个 helper 文件名，未取内容。上一份69c71来源准备九件保持不动；没有将本次EIV/SF读域回填。原始非高斯共形标度极限问题仍 **OPEN**。

[EIV]: sources/even-overlap-variance-and-the-original-four-mark-cost.md
[EIV-R]: sources/review-even-overlap-variance-and-the-original-four-mark-cost.md
[SF]: sources/batch26-blue-fkg-boundary.md
[SF-R]: sources/batch26-review-blue-fkg-boundary.md
