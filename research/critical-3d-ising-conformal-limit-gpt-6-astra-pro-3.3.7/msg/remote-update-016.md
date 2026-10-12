# Remote update 016：固定已发布 9921f237 的只读增量

Unit **Ising 3.3.7**；2026-10-12 UTC。此记录补充 [十四 unit 初始审计](../input/remote-main-audit-015.md)，不是对每份旧证明新增独审。

全部本节 peer 来源针点为 **9921f2377e06a65dd0df670765f5842311d1b6fe**。这个提交是本 unit batch015 的实际发布点。三名读取者仅查看其他 unit；root 汇总收到的具体路径、blob、实际读域和限定，没有把其他人的阅读全文记为 root 的阅读全文。之后已观察到 main 并发前进，不将下面静态记录冒称永远最新。

## 1. Ising 3.3.1 / P66 — audit_scale

该 unit 的真实目录为 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro**，没有 3.3.1 后缀。完整读以下报告和三份主稿；没有重新全文读取其独审或全部祖先。

| 相对该 unit 的路径 | Git blob | 实际范围 |
| --- | --- | --- |
| output/continuation-p66-ungated-prediction-and-boundary-covariance-2026-10-12.md | 91042cd1e6e0cf0c9b3a848af50e9998007003e1 | 完整报告 |
| work/removing-the-pool-gate-at-quadratic-observation-scale.md | 16b9c91fad9521a9a378d37721440bfd81392067 | UQE 完整正文 |
| work/boundary-covariance-mass-across-actual-hole-cuts.md | 8fd05bde038d1561bd034d1db78dcf734a9638c5 | FCB 完整正文 |
| work/fixed-cut-boundary-covariance-certificate-vanishes.md | f1e3c4caad5b4ed934b6f36b6f72706d4b206604 | BCV 完整正文 |

UQE 保持原完整 current／physical kernel、任意有界 pre-color 密度 \(0\le j\le B\) 和实际 pool 观察，控制未归一化的全部最优非线性预测能量：
\(E_j\le C B\alpha^2K_6^2\Psi_3(\delta+\upsilon)^2\)，gate 去除误差至多 \(C'B\alpha^2K_6^3/L\)。统一 \(K_6\) 只在严格记录族 \(E_{5/4}\) 由旧 original-root／genuine-padding、保留 \(p_D^{-6}\) 支付。任意正确定 \(\alpha_R\) 不解决 collapse 子族与该族的交集存在性。

FCB 在实际 closed-cut 次概率、原 selector 和完整权下，以两侧原温 boundary projection 乘积 \(D\) 给下证书。近 source 部分的移除费仍是 \(\eta_{R,r}=O(B(2r+1)^3q_R^{1/6})\)，不要求整个 component 都近。

BCV 完整付清
\(k_tE[Z_\Lambda D_{R,t,0}]\le M_B(m_{r-1}^+)^2+\eta_{R,r}\)。
原 \(q_R\to0\) 与 ADS 定性磁化足以令固定有限 cut budget 的全 anchor 证书消失；任意有限值增长 budget 只断言乘正确 \(k_t\) 后的证书消失，而 \(a_t/k_t\le1/2\) 使完整 lower quantity 也消失。不能推出 actual hit mass、\(\Xi\) 或全部 \(J\) 趋零。BCV 的原 \(J\le\beta_c\) 缺边图远边界比较是已付邻近结果，不是 FE 在 random \(D\)、\(2\beta_c\) 上的结论，也不是本批 FE 数学输入。

P66 报告提到的 DC finite allocation 例本次仅读报告，不把未读 DC 正文列为完整摄取。原题仍 OPEN。

## 2. Ising 3.3.2 / batches112–113 — audit_scale

目录 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2**。两报告、两主稿全文读，不含新全文独审或全部祖先复审。

| 路径 | Git blob |
| --- | --- |
| output/batch112-report.md | 39bd480d2b205aa4e5af1b5dfbda9a2a9c074ca8 |
| work/sixth-cumulant-complete-deletion-loss-budget.md | 77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e |
| output/batch113-report.md | 576344afe83e93d2df876da5258b7d8f54ee5d41 |
| work/weighted-root-deletion-kernel-obstructions.md | 70c36f1b5b7bdc8be324fc0d98b77baa1ed9fd60 |

DL 对原 pair+vacuum 完整正并集分量、真实 free hole 和非负 \(f\) 给
\(\kappa_6(a,b,f^4)=G_{ab}E[12\Delta_C^2+2(K-K_D)]\)。
四阶源删除比较支付 \(K-K_D\ge0\)，所有重标记及六槽 polarization 保留。同 profile 的 \(Q_f\) 下平方损失与四阶缺损联合预算为 \(O(\delta^{3/2})\)。固定可和 source 的 subcritical 和 critical 全分量 TV／holes passage 已付；临界仅固定 marks，没有临界 susceptibility row。原 subcritical row 的质量 \(D=\chi/\lambda\) 与 \(\mathcal S_6=12\nu(r^2)+4\nu(k)\) 保留。Cantelli 仍含 \(D\sqrt{C_R}\)、actual mean／relative variance；不能删掉 same-profile 到 root row 的无界端点密度。

WR 在真正 fixed-subcritical cubic 模型、完整 Gaussian 源下构造 small-loss 事件，使加权 zero-field deletion kernel 的一个二阶块等于
\(m_E\left(\begin{smallmatrix}1&g\\g&0\end{smallmatrix}\right)\)，
\(m_E\ge\operatorname{sech}^2(6\beta)\)，故不定。真正非负单点 Laplace 权重也有相应不定例。前者不是任意人工 mask；后者不冒称 Gaussian field 例。两者不反驳 Gibbs covariance PSD，也不替代真正 field-dependent covariance difference。Hessian logS 的 \(4\operatorname{Cov}(u)-2Ev\) 两项仍必须保留。fixed-\(\beta\) 例没有提供临界尺度概率 floor；标量非负源 logratio、inverse-loss upper 和正 Binder 仍未付。

## 3. Ising 3.3.3 / LTS — audit_geometry

目录 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3**。
完整读 **work/local-thermal-scores-and-the-original-colored-variance-gap.md**，blob **0f12d27ea09eae4597d030bfe1104fa65e853765**，275 LF，LTS1–29 和全部未编号证明。首次显示末段裁剪后专门读回 §7–8，不以标题替代正文。

LTS 在原 joint 中构造局部 thermal score，保留精确 coin 噪声 \(4Q_c\)，给完整 colored variance 与 q-projection gap 的 Cauchy 证书以及真实未选择 physical density 的投影损失。原最近邻 \(Q_c=q_*\sum c_e^2=O(R^3)\) 已付。正 floor 仍要求同族 \(D_c^2/(2\tau_c+4Q_c)\) 保正，physical 转移还须 \(Q_c/\tau_c\to0\)；该 thermal 比例和超体积能量方差未证。physical density 的 TV 正也不自动等于原终末 Gaussian pool 的 odd-in-each-replica 预测响应。原宏观正下界保持 OPEN。

## 4. Ising 3.3.4 / IFM, RPC, QSR — audit_geometry

目录 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4**。以下报告及三份原冻结主稿全文读；未新独审全部祖先或 receipts。

| 路径 | Git blob |
| --- | --- |
| output/continuation-inverse-fee-parity-and-root-self-response-2026-10-12.md | c0650afe1a9fefa2b21263dcc0d2d3f597a60705 |
| input/inverse-fee-parity-and-root-self-response/ifm/inverse-fk-mass-moment-control-of-actual-attachment-fees.md | 0897d1d0125377d1b574869122be7a6681d13580 |
| input/inverse-fee-parity-and-root-self-response/rpc/root-parity-connectivity-conditioning-of-selected-boundary-weights.md | 59131b495e13740332ad012a0d41c23888a6fa89 |
| input/inverse-fee-parity-and-root-self-response/qsr/quantitative-root-self-response-in-a-fixed-pool.md | 153503a03c2256becb10b82c45aefc1529719384 |

IFM 在同原 \(E_{5/4}\) law 付
\(E[jD^{7/5}]\le C\lambda_M^{-2/5}\) 和 \(C(w_D)\le C\lambda_M^{-2/7}\)；
\(D^{-1}\le B=o(\lambda_M^{2/7})\) 门内未乘 \(D\) 的真实费用可消失。逆门补集及第二 allocation \(\kappa\) 仍未付。

RPC 给实际根条件
\(\Theta=E_\nu[r_{\rm conn}X]/E_\nu r_{\rm conn}\) 及 \(r_{\rm conn}\ge p_{ee}^{\,n-1}\)，并放回实际 \(P_K\) 与外部 \(g\) 的联合积分。连通、合格奇偶和外部簇对重合成本没有因此消失。

QSR 对已经具有 \(0\le j\le B\)、\(Ej\ge m_0\) 的指定合法 selector 同尺度族，给固定门 self term
\(J\ge c/(\lambda_B V)\ge cR^{-9}\)。
这是明确衰减的严格正下界，不能作宏观正 floor；既有 self 上界也趋零。原题 OPEN。

## 5. Ising 3.3.5 / batch49 — audit_scale

目录 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5**。报告和两主稿全文读。

| 路径 | Git blob |
| --- | --- |
| output/batch-49.md | 711f5b45ed3b36c6d66c381ef88886a06dfd884f |
| work/leaf-moving-entry-obstruction.md | 314addf5fa4be5761df6939b606375c6b25a9651 |
| work/leaf-star-actual-norm-payment.md | 2a0ccc832b690130c931801ea5670828bc644f8f |

LME 在三点路径原正权叶分量和同一个 actual Gaussian 输出下，初始为零的条目对应 moving \(\Delta/H\) 条目的平方实际均值严格正，并给精确 \(t^2\) 系数；只否定逐条目支付。

LSN 增长星图保留 \(q=2/(N+3)\)、全源、同输出和原 \(R_C^4\)。逐场整体范数比可发散，但对全部 \(N\ge1,t\ge0\)，实际平均分别由 \((16/9)(1+8t)\tau_C\)、\((16/9)(25+32t)\tau_C\) 支付，机制为实际单坐标 \(E\delta^2\le qt\)。图度增长，不是三维立方反例；只付单叶分量，未付完整 \(Q_k\) 均值先求和再平方、原 \(\Pi_0\) 的 \(g(C,D)\) 逆费或 moving 第四张量的尺度一致相对上界。原题 OPEN。

## 6. Ising 3.3.8 / batches21–24 — root

目录 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8**。root 阅读 README 的新结果部分及以下四份**完整报告**；聚合显示裁剪的 batch22／23 通过单独输出补齐。没有新全文读取其四份数学主稿、独审、接受或上游文献，因此下面是精确报告级摄取，不是本 unit 的新数学认证。

| 路径 | Git blob |
| --- | --- |
| output/batch-21.md | b6d0ce76266f5f3e5f241c902708d03be62ca7a2 |
| output/batch-22.md | f4e60645b7f278188388eb346155545857cda600 |
| output/batch-23.md | 404218e5b72c0edf7a742c928ccd203e4c16b941 |
| output/batch-24.md | 6f89e63cdba95996bea0e3f722f6bbc0e1830684 |

在原临界全 Gaussian 源 \(g_N=e^{-|x|^2/N^2}\)、实际方差 \(A_N^2\) 和原完整 source/history 法下，OF 付 \(\mathcal R_N\ge cN^3/A_N^4\ge c'N^{-7}>0\)；CF 再以实际 single-query cavity 比较加强为
\(\mathcal R_N\ge cN^3\Gamma_N/A_N^4\ge c'/A_N^2\ge c''N^{-5}>0\)。
CF 用 \(A_N^2\le C N^3\Gamma_N\) 的上侧，所有 \(N\ge4\) 可为实数。新下界仍衰减；它支付的是原截断误差相对于真实正分母的控制，\(R=C\log N\)、\(C>20\) 足够，不支付宏观响应正 floor 或空间紧性。

PG 将 upper-prefix KL 费用写成实际 FK 接触次数、外部端点连接秩及 mixed-pin 协方差势，并在有限度六 cactus 族、全原历史先验下给线性熵例。NG 随后在**原临界立方格子和完整 Gaussian** 中构造一个同一公平查询规则，规则由已完成实际 history 选出且不依赖 \(N,m\)，给
\[
 \overline H_{N,m}\ge\kappa_\beta m
       [1-Cm^2/\Gamma_N]_+
 \ge\kappa_\beta m[1-C'm^2/N^{4/3}]_+.
\]
故 \(m\to\infty\)、\(m=o(N^{2/3})\) 下为线性熵。量词是存在这一个规则；不能据此排除其他规则的小熵。局部 bit-probability 差的正下界也不支付 source-weighted posterior 差；受保护方格可能远离源集中区，因而不等于宏观 response floor。原题 OPEN。

## 7. Ising 3.3.9 / batch24 — root

目录 **research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9**。
README 新结果部分和 **output/batch-24.md**，blob **631ba487c1f1e0aa77aae657be241c6dce582bc8**，root 全文读。WPT/APM 主稿及其独审在本次没有新全文读，以下同样是报告级范围。

WPT 保留原 sourced+vacuum 完整分量 \(Q_k\)、适配 \(q_iF_i\le w_i\) 与谱范数约束。在固定有限耦合路径上，\(w_i=u^{N-i}\)、\(q_i=(N-i+\sum_{d=0}^iu^{2d})^{-1}\)，有精确等号和谱范数一。原未缩放占据量 \(S_N\Rightarrow\operatorname{Exp}(1)\)、\(ES_N=1\)、\(ES_N^2<2\)，全部正实矩趋 \(\Gamma(m+1)\)；\(\lambda<1\) 的指数矩趋 \(1/(1-\lambda)\)，\(\lambda=1\) 为 \(\log(N+1)+O_u(1)\)，\(\lambda>1\) 为 \(N^{\lambda-1}\) 阶。它给全类一致断言的必要阈值和锐度例，没有给一般图小参数指数矩上界。原根权可能消失，不能说该根在 Gram 混合里占固定质量。

APM 保留真实分母 \(p_q^{-3}\)，支付共同删除观测率与不改变删域 law 的相互作用扰动比较。显式弱连接星图族的一个原正权 pair 可有 \(q(C)\to0\) 而实际质量在每个固定正时间发散。独立星放大机制已归还 peer KH，不能计作新发现。完整 \(\Pi_0\) Gram 平均在同一树族由旧 GL 给 \(\mathcal L(t)\le1\)；单项大不反驳完整平均。一般图平均的正时间余项、moving posterior Hessian 和原临界宏观振幅仍未付。

## 8. 对本批选择的实际影响

这些更强已有结果完整保留，尤其有限尺度严格正和原模型熵例不被弱写为“没有响应下界”或“只有辅助图”。同样没有把它们升级为不衰减的原尺度正振幅。FE 主定理的数学前件仍是它明确列出的 ADS、CC/DR 及直接有限比较；上述摄取用于重复检查和剩余问题定位，不成为未经独审的新输入。

各 unit 地位平等，按对象、假设、证明与来源判断。初始十四 unit 审计和此固定快照增量不构成全仓库历史 proof certification，也不宣称外部文献优先权。其他 unit 没有任何写入。
