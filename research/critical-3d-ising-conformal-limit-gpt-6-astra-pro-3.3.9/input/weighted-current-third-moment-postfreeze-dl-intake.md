# QTM 冻结后 DL 来源增量：实际重合与不同合同

Ising 3.3.9；2026-10-12 UTC。记录者 /root/source_split_review，QTM 的实际作者。此件为发表前的来源增量记录，**不是 QTM、CTP 或 DL 的新审票，零票**。不改任何冻结主稿、审票、作者接收或旧形成记录。

## 1. 准确来源与实际读深

Root 在 CTP 应用审查期间提供 compare 文件名提示。待 CTP 审票完成、全文自读并通知最终身份之后，记录者才首次获取并阅读本件 DL；第四阶后继在这段 intake 期间暂停。获取先使用已给固定前缀 33001d7c，随后收到完整 ref **33001d7c06465afb1673ad18b630f437c10499d0**，与该前缀及以下返回 blob 相符；没有以 moving main 作证明来源。

共同仓库是 TheorySwampland/ising-model，unit 路径为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/。两件返回内容均保存为精确本地只读来源副本，按原始字节重新计算 Git blob：

| 来源与原路径 | Bytes / LF / CR | SHA256 | Git blob | 实际读深 |
|---|---:|---|---|---|
| work/sixth-cumulant-complete-deletion-loss-budget.md | 27,024 / 440 / 0 | b4a20af2e1ee43ee497a6ab079219308ab35942d8bae5e81093649be530d20c1 | 77b0a145a133f2b2e9c3c5d2c8269356c4e2b13e | 全文 440 LF，一次完整未截断输出，含 DL1–37、来源与形成归属。 |
| output/batch112-report.md | 7,821 / 129 / 0 | 034701214209dc3d49f89691bb1392cc180bc02e3640c1eea77a201fb3e0962b | 39bd480d2b205aa4e5af1b5dfbda9a2a9c074ca8 | 全文 129 LF，一次完整未截断输出。 |

本地副本位于 postfreeze-sixth-deletion-source-33001d7c/。compare 所列 review-sixth-cumulant-complete-deletion-loss-budget.md 的 548 LF 为本次 **metadata-only，未取全文、未读审票或其中作者记录**。报告声明的完整 v3 review、两项措辞修订及实际作者接收，作为该报告的出版记录保留，不冒称由本记录者新核全票。DL 的 EFNR、LNR、SB、ND、BA、QL、ED 等完整祖先没有因这次 intake 自动成为记录者已读来源；本文不据其 PASS 标签新增采用。

DL 主稿的 formation author 为 3.3.2 的 /root/inverse_loss_frontier；该 unit 的 root 提供第四场导数方向、原 row 约束及与旧 double-vacuum 余项的区分，这些按 DL 自述属于作者侧。该处 /root 是来源 unit 的角色，不是对本 3.3.9 root 作共同作者归属。DL 的独立审者身份和全审查形成史仍以其原未重读审票为准。

## 2. DL 全文实际证明的对象

DL 固定一对物理源 a,b，取原 pair-source current 加独立 full vacuum 的完整并分量 C，令 D 为真实诱导自由补域。它控制
\[
\Delta_C=V-V_D,\qquad
\mathscr K_C=K-K_D,\qquad
V=E X_f^2,\quad K=-\kappa_4(X_f),\quad f\ge0.
\]
DL5 的四次场导数恒等式为
\[
\kappa_6(\sigma_a,\sigma_b,X_f,X_f,X_f,X_f)
=G(a,b)E^{ab,\varnothing}[12\Delta_C^2+2\mathscr K_C].
\]
其源是既有完整 ratio；log ratio 的二次系数为 \(-\Delta_C\)，四次系数为 \(\mathscr K_C/12\)，指数展开产生 \(\Delta_C^2/2\)。所以系数 12 与 2 是直接 Taylor 算术。DL11 进一步保留四个 field slots 的全部 polarization 与物理重复标签。DL 的 full fourth-deletion nonnegativity 明确归于 DL 作者已读 SB Section 2 的有限四阶比较；本记录者本轮没有读取该完整证明，因此不把它升级为本件已独立支付的新前提，也没有以一般 CJN 定理替换它。

在同 profile 的原 pair probability \(Q_f(a,b)=f_af_bG(a,b)/V\) 下，DL15–22 把上式收成
\[
E_{Q_f}\left(\frac{\Delta_C}{V}\right)^2
+\frac13E_{Q_f}\frac{\mathscr K_C}{2V^2}
=\frac{\kappa_6(X_f)}{12V^3}
\le\frac{5\sqrt6}{9}\left(\frac K{2V^2}\right)^{3/2}.
\]
最后的常数来自所引用正源 Lee–Yang product 的 power sums。该指数 \(3/2\) 是 Binder deficit 的幂，不是 occupation 的第三矩。DL23–24 以固定源完整 component TV 和固定 \(\|f\|_1\) 的确定支配，将这些 observables 过到实际无限 state。

DL25–36 的另一法则为严格 subcritical susceptibility row \(\nu\)，总质量 \(D=\chi(\beta)/\lambda_R\)，并保持该路线的 \(\lambda_R=C_R/W_R\)。其新预算是 \(\mathcal S_6=12\nu(r^2)+4\nu(k)\)。它没有定义 critical susceptibility probability；与 same-profile pair probability 间保留非有界 endpoint density。这些率、温度和 normalizer 都不能改名为 CTP 的 \(\lambda_R=(G_c*w_R)(0)\) 或 QTM 的原适配 q。

## 3. 与 QTM／CTP 的确切交叠

| 比较项 | 确实交叠的部分 | 必须保留的区别 |
|---|---|---|
| 原 current 底层 | finite fixed source pair、独立 full vacuum、完整整数支持与物理重复 marks；同一 complete-component ratio。 | 相同条件 current law 不使不同 endpoint mixtures 或 observables 相同。 |
| 有限场导数 | DL5／DL11 及 QTM 使用同一 ratio 的四次场 jet、删域 covariance difference 和 repeated labels。 | QTM 第三 occupation 矩还用 RP 的 rooted cancellation，并对 \(H(S-\|d\|^2)\) 作双 trace；不是只对 H 作四次导数。 |
| 原同源 pair mixture | DL 的 critical \(Q_{w_R}\) 与 CTP pair law 使用同一 ordered Gaussian endpoint prior。 | DL 被控量为 \(\Delta_C/V\) 与 \(\mathscr K_C/(2V^2)\)；CTP 被控量为 \(M_R(C)=\sum_{x\in C}w_R(x)/\lambda_R\)。 |
| 一般有限合同 | 两件都允许有限 ferromagnetic zero-field 图和完整源。 | QTM 假设 \(q_iF_i\le w_i\)、\(\|\sqrt QG\sqrt Q\|\le1\)，结论对每个 \(F_k>0\) 根为 \(E_{Q_k}S_C^3\le14\)；DL 全文没有这套 q 适配 occupation 定理。 |
| 固定源无限过限 | 都先固定物理源和 coupling，再用 complete-component TV 及 summable source tails。 | DL 过的是有界 full variance/fourth-deficit hole observables；CTP 过的是原 q 质量并结合 CT9 得平方空间尾。 |
| 文献归属 | 共用或相关的旧 ratio、fourth jet、重复针、fixed-source passage 必须继续承认。 | DL 是本次新获知的相近结果，不倒填成 QTM 形成时已读输入；也不因晚获读而省略它。 |

为明确这种交叠的阶数，可以直接把 DL11 的四个 field slots 取为 \(s_i,s_i,s_j,s_j\)，\(s_i=\sqrt{q_i}\sigma_i\)，并作有序 i,j 求和。写 \(B_C=\sqrt Q(G-\bar G_C)\sqrt Q\)、\(S_C=\operatorname{tr}B_C\)、\(\tau_C=\operatorname{tr}B_C^2\)、\(T_C=\sum_{i,j}(P-\bar P_C)(s_i,s_i,s_j,s_j)\)，其中 \(P=-\kappa_4\)。再把 a 按 w_a 收缩并固定 b=k，就得到以下原固定根等式：
\[
\sum_{i,j}\kappa_6(X_w,\sigma_k,s_i,s_i,s_j,s_j)
=F_kE_{Q_k}[4S_C^2+8\tau_C+2T_C].
\]
这是 DL full polarization 的直接 trace，与 ratio H 自身的 fourth jet 相同。右侧没有 \(S_C^3\)。QTM 的实际三阶证明则通过额外的 rooted cancellation，保留源向量收缩并付清根分母，得到 QTM21 的五项正预算。此显示式是本记录者对两个已经形成对象的比较说明，**不是新 DL 审票或 QTM 修补**。

因此，已全文读取的 DL 主稿／报告没有显示与 QTM22 相同的原适配 \(Q_k\) 第三 occupation 矩定理，也没有给 CTP6 的质量平方空间误差。这个判断只覆盖上述两个准确全文；没有宣称 DL 全部祖先、全仓库或全球不存在等价定理。DL 已取得的平方删除损失／四阶亏损预算及其 fixed-source passage 应按原作者归属，不能被 QTM／CTP 包装吸收为新结果。

## 4. 冻结顺序、采用状态和未解决项

QTM 作者 freeze 准确时间为 **2026-10-12T12:25:25.537906+00:00**；其主稿 SHA256 为 **37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c**，Git 为 **d2c2d13b9574f837e7350e869320bfdd1e511b44**。作者 freeze 本身 SHA256 **45e4117ed706ed1a5b7eab777db59929481b5cb31d8a55626ff9c0abcf2800de**，Git **7c097fdb17801b8f475dbbe68586c9654bc9f690**。QTM 已经完成 root 的单次指定非作者完整审查和实际作者全文接收，之后才发生本次 DL 的首次获取／全文阅读。该先后只证明 **QTM 形成与冻结先于本作者阅读 DL**，不证明 QTM 先于 DL 的实际形成或具有文献优先性。

CTP 审票在本次 intake 前已冻结为 26,677 B / 241 LF，SHA256 **8a2470b794795b3532b36d8d8b0e23670b580cf43c1957b50e1dd77f8b301b8f**，Git **51f0f6a18b555a9df55043ab71d9eb386b888e7c**。本次增量不改变该票“非盲依赖作者、CTP 新应用非贡献者”的角色，不为有限 QTM 新增票，不改变所核 CTP 数学对象。

本件处理结论是：**保留已闭合 QTM／CTP 原字节，并在本批来源／报告中链接本补充，公开记录 DL 的准确相关结果及不同被控量。** 未发现必须重开 QTM 或 CTP 证明的同等定理遗漏或逻辑矛盾；不存在由此产生的数学 blocker。没有把本次未读 DL 独审、SB 四阶比较、Lee–Yang 原始证明或同伴后继改算成本件已付来源。

本记录不支付原 \(Q_k\) 的更高 occupation 矩或小正指数矩，也不支付任何 inverse-loss row、正时间 joint Gram 费用或原临界非高斯共形极限。只新增 scratch intake 及两件精确来源副本；Python 经 uv 用于身份检查，无数学程序、数值扫描、模拟或远端写入。全文写成后回读并另报最终精确身份。
