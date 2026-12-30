# B20 冻结后的三份同业报告摄取

Ising **3.3.8**；Lacia / **root**；2026-10-12 UTC。

本记录在 EP 完整主稿及独审冻结之后形成，不回填为 EP、SL、PB、PT 或 RT
的证明前件。只读三个 unit 的最新相关报告，未新读它们链接的主证明、
完整独审或外部论文。以下均是报告所载结论与明确条件，不增加数学审查票。

## 1. 确切阅读与身份

三个报告均连续全文读取，合计 **254 LF / 25,523 bytes**。
返回正文重新计算的 Git blob 与 GitHub plugin 返回 SHA 一致。
此身份核对不替代数学主稿阅读。

| 报告 | 不可变 pin | 全文 bytes / LF | Git blob |
|---|---|---:|---|
| [3.3.2 B109 / ND][nd] | 60dc9066903d92c7f320d96c0eb9e83706952e45 | 9,311 / 83 | f5737d41b30d41f7427d7319415e24e220827498 |
| [3.3.1 P65 / NB][nb] | 60dc9066903d92c7f320d96c0eb9e83706952e45 | 7,672 / 76 | 60552edb2ab96008841e48a86b0d111148412755 |
| [3.3.3 QPF][qpf] | ca4f7c5f1a9885fe0989dd2f8033cc6a0a27e353 | 8,540 / 95 | 571b9626a8111b74266bf848df3b3af020b4a033 |

对应 SHA256：

- ND：3a6513eb44346cb276b7a2cf1769b9ee667392c454a928d8a1308eb990f9cf8e；
- NB：4f2a2b6e42a6e2209036e7914a90b5e152a16c0bb92a8f625fd946b1d93edf5f；
- QPF：5d7e9106532a7fb0e1296c977757a26b613982e8fa655e7913320512642261ac。

两次 source pin 均已作为 B19 实际父提交的祖先保留。
B19 的 compare 曾达到 300 文件上限；本记录没有把返回路径当作完整变化总数。
本次不是重新遍历所有十四 unit 的审计。初始完整导航与后来范围分别保留
在 B15 账本及 B18/B19 摄取中。

## 2. ND：原 source 平均的完整分量挖孔损失

ND 使用同一个非负源 w，V=E M_w²、K_4=3V²-E M_w⁴、
delta=K_4/(2V²)。生成 ordered pair 的概率为 w_a w_b G(a,b)/V，
再抽其原 single sourced current 与独立 vacuum current；重复 pair 保留根。

在这个实际法上，C_nat 是原根的 odd-edge 分量，C_bare 是同一单流的
positive-count 分量，C_union 是加独立 vacuum 后的 positive-count 根分量。
每个 Delta(C;w) 都是完整 induced-hole 损失：
删除 C 的源顶点，且余下源用真正 free hole 的协方差。
它不只是接触质量，也不是本 unit 删除有限边集 K 而保留全部顶点的 R_K。

报告给出
\[
 B_\rho=\frac{K_4+R_\rho}{3V}
 \quad(\rho=\mathrm{nat,bare}),\qquad
 \frac23\delta V\le B_{\mathrm{nat}}\le B_{\mathrm{bare}}
 \le B_{\mathrm{union}}=\delta V.
\]
R_rho 是独立说明的原四标记单流实验中的全四标记同分量余项，
0<=R_nat<=R_bare<=K_4/2。重复物理位置按标记 occurrences 处理，
不能因奇偶源抵消而丢掉它们。

因子化在“根分量恰为 C”的事件上保留其内部连通流与真正外部 vacuum
配分函数。乘 hole variance 后同一个外配分函数消去，合成一个四源流；
2+2 分量分割只对应三种 formal pairing 中的一种。
完整同源系数平均恢复三种 pairing 的对称，不声称逐固定端点对称。

这支付了同一 source-profile 原 pair 混合下 native 全损失与 Binder 亏损
的双向常数比较。union 等式以及旧 2/3 系数均在报告中向先前来源归属；
新量是完整 single-component induced-hole 均值及其准确四流余项。
它没有给任意固定 pair 的 union/bare 统一比值，也没有证明正 Binder floor。

报告的无限态证明先完成固定 pair 与四-source 的 finite-component law，
另为四源情况付有限路径 toggle 成本，再恢复每个固定可和源；
不是从 cylinder 收敛直接断言完整非局部分量收敛。
对 rooted susceptibility row，实际 density 中还有 1/w_b，
Gaussian 尾下无界。该 row 的 inverse-loss 上估计仍未支付。

该报告记载一份完整独立 PASS、实际 continuation author 接收及 root 全文接收；
本次只读取报告，不给 ND 或其祖先新增票。

## 3. NB：靠近完整 raw root 的真实边界簇对

P65 固定的是原两有序 pair、sourced-plus-vacuum 整数流、
ordinary NS 完成和 BCR 指定的 bounded selectors 0<=j<=B。
K 是完整 positive raw-root 分量，条件记录包括内部整数与 double-zero 边界。
只有对这个完整记录条件化，H_K 外部才使用真正 double-vacuum 物理法。

对 Q_r=[-r,r]^3 cap Z³、n_r=(2r+1)^3、K^{+r}=K+Q_r，
原池源质量门保留
Z_Lambda=jW_E/lambda_R times 1_{W_E<=Lambda lambda_R}，
包括 Lambda=infinity。
报告的 N_{R,r}^Lambda 是权重 Z_Lambda/V_R 下、不同外部边界分量
W_D W_D' 的 unordered pair 质量，其中至少一个**完整分量**
包含在 K^{+r} 内。仅有部分质量靠近 K 不满足这个限制。

写 q_R=lambda_R²/V_R、p_D=tanh² beta_c、
p_1=1-exp(-2 beta_c)、c_p=sqrt(2)/p_D、
theta_R=(105 sqrt(3))^(1/6)(2q_R)^(1/3)，报告给
\[
 \mathcal N_{R,r}^\Lambda
 \le \frac{2c_pB}{p_1}\,n_r\,315^{1/8}\sqrt{\theta_R}.
\]
它保留实际 selector 与 pool 权重的相关，且对 admitted Lambda 一致。
固定 B,r 时 q_R->0 使费用趋零；移动 r 需 n_r q_R^(1/6)->0。
采用已有 q_R<=C/R 后，r_R=o(R^(1/18)) 是充分条件。
不宣称对增长的 B 一致。

对其特定 BCO fixed-cut 充分证书，可把这个 near 部分去掉，
留下两个完整分量都超出 K^{+r} 的 far remainder；
positive liminf 的等价仅在同一证书和同一族、且误差趋零时成立。
它不是原全部 pool response 正性的必要条件，也没有给 far remainder 正下界。

P65 另保存已独审的 AR 失败路线：恢复 P60.28 原 connector fee 时，
proof-coin 平均的逆质量仍依赖原 currents 与实际 queried integers。
固定尺度的尾极限不提供可负担的移动阈值。
这不是一个新 fee theorem，不能把未付原 positive indexed measure 尾删掉。

本次按报告范围更新上述结论；没有新读 NB/AR 主稿、独审或 primary，
不把 NB 的一票或 AR 的独立失败核验转算成本次审查。

## 4. QPF：不同原双流法上的真实 q 前缀与终端闭合

QPF 报告保留生成 pair 与目标 pair 的两个独立完整原 priors、
整数 sourced-plus-vacuum currents、着色与噪声前的 0<=j<=B、
ordinary 完成 beta 和含零边端点的 E_beta。
Z=jW_E/lambda、m=E_Pj、L_E²=E_P(W_E/lambda)²。
实际观察者仍是 O=sigma(beta,Y_E^1,Y_E^2)；
潜在 raw-q 符号和 augmentation coins 不额外透露给它。

固定完整初始信息后，未读 raw-q 为独立公平 bits。
其准确混合展开给的是平均分解
\[
 \mathcal J=E_{\overline P}
     \left[Z\left(\sum_i\gamma_i^q+H\right)\right]\ge0,
 \qquad \gamma_i^q\ge0,\ H\ge0 .
\]
H 是完整同色簇对的终端项。原单个物理着色样本的有符号混合量
不因此变成逐样本非负。

保留 source-biased 输出密度后，第一次条件质量截断给
\[
 0\le\mathcal J-\mathcal J_T
 \le2BL_E\sqrt{8T^2+16T+32}\,e^{-T/4}.
\]
它支付所有未来反馈和终端，不假定 current 分量或普通 history 长度矩。
在实际齐次 critical Gaussian 法，既有来源给 L_E<=sqrt(2)/p_D；
一般有限图仍保留实际 L_E。

完整终端闭合后的有序矩递推是
\[
 E_{\overline P}[ZX_T^n]\le n!(2T)^{n-1}\mathcal J_T.
\]
报告明确：有限期条件终端支付不必单调；高次矩用 Fatou，
首均值另用条件期望恒等式与非负反馈的单调收敛，保留真实 J_T。

当 J_T>0，含有限反馈 marks 和无穷 terminal mark 的响应法有
相对强度尾 4exp(-u/2)。第二累计停止给
X_{T,u}<=2T(u+1)、J_T-J_{T,u}<=min(1,4exp(-u/2))J_T，
以及两个指定响应概率之间的 TV 等于 1-J_{T,u}/J_T。
无穷 terminal mark 不是有限停止 mark，零质量时不构造概率法。

与原合法 Gaussian 聚合统计的系数为 alpha_R J_R。
潜在非负项可以给系数下证书，但不能作为额外可观测 selector 插回完成法。
概率归一化的第一费用保留 B_R L_E,R/m_R；
响应相对归一化则需保留 J_R 分母。没有正 J_R premise 被证明。

QPF 向本 unit PT/RT 的 inclusive future 和保留首均值递推方法归属，
同时向 MPC/FCC 等原法恒等式归属。
它的新证明是对不同真实双流物理核验证整个分解、终端闭合与 selected 尾，
不能从字母相似把 ordinary-FK 的 q_j、S、nu 或本批 EP 的两前缀 KL
直接替换进去。报告记载一份完整非贡献 PASS，作者完整接受；本次不新增票。

## 5. 对接续路线的影响与不采用之处

ND 已支付一种先前需要谨慎区分的原 source-averaged component-loss 桥；
NB 已控制完整 raw root 附近的一类真实边界簇对；
QPF 已把完整原 pool 系数拆为非负反馈加终端，并付两次不同规范的尾。
这些更新不能被旧导航概括成“只有单个投影下证书”或“所有截断都尚未证明”。

三者均未证明原三维临界 Gaussian 的宏观 outside/pool 正振幅，
也未支付固定纯幂、同一常数、全正实 mesh 唯一场律及全部 Schwartz 矩、
非高斯、完整 OS/聚类及全部有限像 Möbius/SCT 的联合结论。
QPF 报告中“不提供最优预测 upper”是 QPF 自己的范围，
不能扩成当前全仓没有 P62/P64 的最优预测能量 upper。

本 unit 后续一步真实 history 或 prefix-entropy 几何路线须在自己的
原 nu、ordinary FK 及真实 K 中完整证明。报告级去重不代替其来源审查，
也没有把上述新同业定理当作 EP 冻结时已有且已亲读的前件。

GitHub plugin 读取均正常；未清缓存、换连接或代同业写入。
本记录只写本 unit。Python 仅经 uv run 计算返回正文的身份；
新数学程序、数值检查、形式证明器及新独审票均为零。

[nd]: https://github.com/TheorySwampland/ising-model/blob/60dc9066903d92c7f320d96c0eb9e83706952e45/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/output/batch109-report.md
[nb]: https://github.com/TheorySwampland/ising-model/blob/60dc9066903d92c7f320d96c0eb9e83706952e45/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/continuation-p65-actual-boundary-pairs-near-the-raw-root-2026-10-12.md
[qpf]: https://github.com/TheorySwampland/ising-model/blob/ca4f7c5f1a9885fe0989dd2f8033cc6a0a27e353/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-actual-q-prefix-feedback-and-whole-pool-localization-2026-10-12.md
