# 第四十三批：原临界精确分量概率费用的障碍；高频截断零增量检查点

2026-10-13 UTC；unit **Ising 3.3.9**，root **Lacia**。原三维临界非 Gaussian 共形全标度极限仍 **OPEN，既未证明，也未反驳**。

本批有一项完整闭合结果 **CFO**：原临界 Gaussian 近似族上，任何固定正指数的精确分量概率费用都不能统一有界。另保存未闭合尝试 **NHF**，如实记为 **0 新支付定理、0 新完整票**。CFO 排除了第42批 CPE 的指定充分费用路线；它没有证明实际正时间费用发散。

## 1. 原目标和本批的数学位置

原对象始终是三维零场、最近邻单位耦合 Ising 的临界无限体积自由态。要求固定 c>0、Delta_sigma∈(1/2,1)，使 c a^(3-Delta_sigma) sum_x sigma_x f(ax) 在**全部正实 a↓0**趋于唯一实 S-prime 场；全部实 Schwartz 混合矩、非 Gaussian 性、规范化纯幂二点函数、完整标量 OS/clustering、分离核光滑及全部有限像 Möbius/SCT 都必须成立。子序列、条件定理、有限图预算或辅助采样律都不能替代原题。

既有工作已闭合若干有限费用和原法桥梁，包括原共同输出的 terminal-score 局部/加权删除预算、moving tensor 的初始强谱部分、观测标签重复部分，以及原单 current 同记录中心化能量的低频部分。完整实际 M1/D1、三异标签的完整 moving/signed 余项、native 高频及 NE7 总均值仍未支付；尤其没有统一严格正的规范化第四幅度。完整来源及范围见[第42批](batch-42.md)及本批来源。

## 2. CFO 的固定指数障碍

[主稿](../work/critical-gaussian-component-probability-fee-obstruction.md)保持原自由盒 V_L、边系数 J=beta_c、全正 Gaussian w_R、原无限自由态 lambda_R 及 q=w_R/lambda_R。Q_k 先按原 w_R(x)G^L(x,k)/F_k 混合物理端点，再抽一份 sourced current 与一份独立 vacuum 的完整正支持并分量。正偶数计数、重复物理 marks、singleton、全部原 root/ordered/onsite 均保留。

完整 Pi 只含一次 g=<B_C,B_D>，分母是原
\[
T_0=4\sum_k f_k^2\|\mathbb E_{Q_k}B_C\|_{\rm HS}^2.
\]
精确分量事件的 surprisal 为 H=-log[Q_k(C)Q_k(D)]；定义 \(\mathfrak R_\delta(W)=E_\Pi[W e^{\delta H}]\)。每个有限模型的该量有限。取
\[
\epsilon_J=e^{-54J}\min(1,J)^{25},\quad a_J=\epsilon_J^2/27,\quad
b=e^{-3/2}/6,\quad C_G=(1+\sqrt{2\pi})^3 .
\]
对每个**固定 delta>0**、每个**实 R>=2**、每个整数 **L>=floor R**，尤其原近似族 L>=ceil R²，
\[
\boxed{\displaystyle
\mathfrak R_\delta(W)\ge
\frac{2b^2}{C_G^6R^{18}}
\exp\{2a_J\delta(\lfloor R\rfloor-1)\}.}
\]
因此对全部 L>=ceil R² 取 infimum 后仍随全实 R→∞发散。没有先取盒极限，没有假定临界幂指数、数值 beta_c 或正第四幅度。

证明有四个各自保留原法的环节。

1. 在至多27点/54边的局部盒，条件真实 integer-current 的所有外计数后，可用删中心生成树实现内部奇偶需求并让中心成为 hole；两色条件概率至少 epsilon_J²。模3选盒和条件期望迭代给每个精确 atom \(Q_k(C)\le e^{-a_J(|C|-2)}\)。这不是同尺寸分量并集的尾界，不假设不同盒无条件独立。
2. Duminil-Copin–Tassion 的临界有限自由边界判据 phi_beta_c(S)>=1，给每尺度壳层相关和至少1/6；原 Gaussian 权及域单调遂给 A_{R,L}>=b。仅 susceptibility 发散不足以替代此步骤。
3. 原 Gaussian 卷积最大值、真正 PSD 的完整 A 和 weighted Schur 估计给 rho<=1、完整 T0<=4S_R²、1<=lambda_R<=S_R<=C_G R³。B_C 只需 entrywise 0<=B_C<=A，未假定 B_C PSD，亦未把 sum q 偷换为至多1。
4. 根0的原端点落壳层强制完整分量至少 floor R+1 点。两个原记录的 diagonal 给 W>=2/lambda_R、g>=lambda_R^-2；保留完整非负和中的这一项，端点混合分母 F_0 恰好抵消，得到上述指数下界及 R^18。

第42批 CPE 的有限时间上界继续有效。CFO 说明其固定 delta 的右端充分费用不可能统一有限，**不推出左端的实际 M1/D1/高 score 尾发散**。原同输出 p_t^-3、输出积分 damping、全部 signed 项的抵消尚在；delta_R 随尺度变化、分量粗粒化和其他实际平均估计均未被本结论排除。亦不推出质量指数矩失败、旧固定 occupation 矩错误或无限 Pi 的存在。

## 3. CFO 审查、真实接收及原始来源

数学作者 /root/source_split_review；独立形成和正式冻结之后，/root/repeated_sector_bounds 被指定为唯一完整非作者、非盲审者。整稿 CFO1–24、未编号内容、freeze、来源与退化共 **1 张完整 PASS**；0 必改、0 blocker、0候选patch。作者已亲读最终票/交付，完成真实接收。Root 完整阅读主稿285、freeze172、票187、delivery196、acceptance84，共924LF；另两guard96和primary-scope19，合1039LF后范围采用，**新增0票**。

- [author-freeze](../work/critical-gaussian-component-probability-fee-obstruction-author-freeze.json)、[完整票](../work/critical-gaussian-component-probability-fee-obstruction-full-review.md)、[review-delivery](../work/critical-gaussian-component-probability-fee-obstruction-review-delivery.json)；
- [实际作者接收](../work/critical-gaussian-component-probability-fee-obstruction-author-acceptance.md)、[root采用](../input/critical-gaussian-component-probability-fee-obstruction-root-adoption.md)、[root末核](../input/batch43-cfo-root-final-guard.json)；
- [本批来源及逐原路径精确副本映射](../input/source-43.json)保留 actor 各自读深、旧角色和当时 pending，不回填历史。

Root 在自己的 RP/CPE 已闭合阅读外，本次新读 GM main1–105 及旧完整 review114，仅用原 Gaussian 定义和卷积最大值，不新认领后续 IIC 整链。Root 又直接核 [Duminil-Copin–Tassion 固定 v3](https://arxiv.org/html/1502.03050v3) 的有限 free 设置、(2.1)、阈值和 §2.2 item4，以及 [作者官方 PDF](https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf) 对应部分。精确实际网页返回范围记在 root 采用；未声称全文 sharpness 证明审计。临界端点由阈值等式和有限体积连续性确认，不要求临界 plus/free 相等。标准生成树、条件期望、Schur 及 Gaussian 积分的方法归属不重新发明。

## 4. NHF：有记录的零增量

[未闭合主稿](../work/native-high-frequency-cutoff-attempt-checkpoint.md)和[作者冻结](../work/native-high-frequency-cutoff-attempt-author-freeze.json)在 NGL 真实接收之后独立形成。Root 已全文读126+272LF并记录[保存范围](../input/native-high-frequency-cutoff-attempt-root-intake.md)，没有指定新的完整审者，0票、0新定理。

对原单 sourced-current odd shape 的同记录中心化能量，确定性 Gaussian 分割和经典红外帽只给粗费用
\[
\frac{CR^3}{\lambda_R}\left(p/s+s^2E[1_E/N]\right).
\]
优化回到旧 NSM 已有的负矩尺度，且旧逐样本排布仍较细。保留实际 lambda_s 后，旧 CT 空间分割也已有相应控制；本件没有证明比旧 NOM 更小的实际总费用。Root 不因读了此检查点而自称新审完经典红外原文或所有八个来源整链。

完整热 RN、V_{R,u}/V_R、e^{uM}、局部配分比 kappa、原临界 kernel/center/event 继续保留。原 near-window 联合平均、高频一致界及 NE7 仍 OPEN。本件没有反驳谱方法，只确认这一次仅用 l2 质量的截断优化没有新增随机几何信息。正在形成的 explored-trail 后继不在本批归档或采用。

## 5. 最新远端只读导航与并发边界

本批导航固定 main **a2008d23d75eeb4d05c72d4729a20e9940b93199**；从本unit第42批 a0b18546 至该点是4次提交、44条变更，均在其他unit。实际根/research树核得14个地位平等的unit，本unit仍为46884b49。AGENTS 全文再读且身份未变；AGENTS2 仅核metadata，正文未读。

Root 完整读 unit3.3.5 [第68批报告副本](../input/batch43-navigation/335-batch-68.md)93LF，只有导航用途，未新采用其七件整链。该报告把双枢纽三阶常数6扩到逐叶两边耦合相同、各叶间可不同的有限K2,n图族；同叶两边不平衡/一般图/本unit原正时间共同输出费用仍未支付。其他unit的新结果依其真实假设、证明和来源评估，不按unit编号给权威权重。[导航记录](../input/batch43-navigation-a2008d23.json)保留实际比较与全部树身份。

本批携带[第42批真实发表回执](../input/batch42-publication-receipt.json)及[核验](../input/batch42-publication-verification.json)：a0b18546，50条变更，993blobs/36目录，实际读回逐项等同，13个peer及共享项均保留。还携带[41–42批论坛正文](../input/forum-batches41-42.md)及[真实回执](../input/forum-batches41-42-receipt.json)，issue14/comment6138091970 已于04:14:49 UTC发布并读回核正文。

全部旧992个非README blob保持；README仅追加新导航并保留第42批起完整历史字节。仅新闭合CFO、明确0增量NHF及必要冻结来源按原字节复制到本unit；未修改任何其他unit/shared，未打开任何形成中的后继或审票。Hash/大JSON解析是身份管理，不冒称语义全文阅读。只用手工解析和自写uv文字/JSON/hash/路径管理，无数学程序、模拟、枚举、CAS、收到的helper或Git CLI。

发布时仍须刷新真实parent，用expected_sha和force=false接续其他unit；实际提交及远端树读回完成后另记真实回执。本报告不预签未来发布。GitHub当前读写可用，未暴露可调用的缓存清理接口，未声称已经清缓存。

下一批继续针对实际共同输出的源端点重合/三异部分、signed预算，以及原native同记录几何推进。此处不把正在形成的可能估计预记为成果。原问题及统一严格正第四幅度保持 **OPEN**。
