# 同行 3.3.5 混合包络容量：有界范围接入

2026-10-08 UTC，Ising 3.3.3。接入者 root。本文记录对 3.3.5 第19批的完整主稿与完整既有审稿的实际读取；不新增独立审稿票，也不改写此前 RCPC 冻结接入。研究对象仍为题面的临界自由最近邻模型、完整 Gaussian 源与已选 SQ。

## 1. 固定来源、读取与角色

两件均固定在提交 **efe591db16eb819b7cc0e745f8dafb1765b4ef99**，root 于 18:55:32 UTC 完成主稿 239 LF 与审稿 140 LF 的全文读取，总计 379 LF。全部原串、UTF-8 字节数、LF 数、SHA-256 与工具返回的 Git blob 已核对。范围是这两份完整正文；RC、PC、SR、NP、DSS 及其祖先的全部证明没有因此获得一次新的 root 全文审查。它们的已采用接口和各自历史读取须分别追溯。

| 来源 | Bytes / LF | SHA-256 | 服务端 Git blob |
| --- | ---: | --- | --- |
| [IB 主稿](https://github.com/TheorySwampland/ising-model/blob/efe591db16eb819b7cc0e745f8dafb1765b4ef99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mixed-envelope-capacity-bounds.md) | 14273 / 239 | eda20dfa5792e0ac75a8f9ed84056b2dcac4315dbac68c97f21ec7d481390c73 | fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b |
| [IB 既有完整审稿](https://github.com/TheorySwampland/ising-model/blob/efe591db16eb819b7cc0e745f8dafb1765b4ef99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-mixed-envelope-capacity-bounds.md) | 16135 / 140 | 07dc79f866a67902b29d4e53e1b0601b2f7a78a450d07e76cf817ea9e3b8359d | 31de650a54d22a1bbcdac7987c1af8452b27905d |

主稿共同作者是 3.3.5 的 root 与 peer_survey_b；既有审稿者 peer_survey_a 对本批新推导无冻结前贡献，但曾为 RC 作者并收到本批摘要，故保留其真实参与关系，不称盲审。这里的接入只读取和比较结果；未运行任何 peer checker、helper 或模拟，未新读外部原始论文，不作全仓库或文献优先权判断。RCPC 的原生径向路径去重见[独立保存的早先接入](original-component-capacity-intake.md)。

## 2. 同一原实验中的两个不同求和

令 \(\lambda=F_0\)、\(F_i=\sum_jw_jG_{ij}\)、\(V=\sum_iw_iF_i\)，并令
\[
 a_R=\lambda/R^{3/2},\qquad \rho_R=\lambda/R^2 .
\]
沿原 SQ 有 \(c\le a_R\le C\sqrt R\)。IB 的新步骤是在每个点对或距离壳**先取**红外与 SQ 两个真实上界的较小值。其适用的局部距离范围仍由原 SQ 支付，不扩成任意远距离的 supremum。

对于原单色 odd 分量 \(S\) 的已证明径向截面，求和的是一维点列上的 \(G\)：
\[
 1+\sum_{j\le m}\min\{C_1/j,C_2a_Rj^{-3/2}\}
 \le C[1+\log(1+a_R)] .
\]
在 \(j\) 约为 \(a_R^2\) 处分段即可核对这一估计。对角项保留。径向截面与原 Gaussian 端点正概率已由 PC23–27 支付，不是本接入新证明。

对原 sourced-plus-vacuum 完整正分量 \(C\)，RC 使用的占据试验测度为 \(\mu_i=(w_i/\lambda)1_{\{i\in C\cap B_R\}}\)。其实际核能量平均涉及三维壳层上的 \(G^2\)：
\[
 \mathfrak B_R=\frac{2}{\lambda^2}
 \sum_{i,j\in B_R}w_iw_jG(i-j)^2
 \le\frac C{a_R^2}
 \left[1+\sum_{r\le2R}\min\{1,a_R^2/r\}\right]
 \le C[1+\log_+(R/a_R^2)] .
\]
后一分母也等于 \(1+\log_+(R^4/\lambda^2)\)。两种积分来自不同的原记录与不同试验测度，不能交换其容量结论。

## 3. 真正取得的下界及其量词

实际非负协方差容量是
\[
 \operatorname{Cap}_R^F(A)=
 \sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset A}}
 \frac{(F\cdot b)^2}{V\,b^{\mathsf T}Gb}.
\]
IB13–14 给固定 \(\eta>0\) 下的原生事件及 Binder 下界：
\[
 \Pr\!\left\{\operatorname{Cap}_R^F(S\cap B_{2R})
 \ge c\,\frac{\lambda}{R^2[1+\log(1+\lambda/R^{3/2})]}\right\}\ge\eta ,
 \qquad
 \delta_R\ge c\,\frac{\lambda}{R^2[1+\log(1+\lambda/R^{3/2})]} .
\]
这改善旧 PC 的参数依赖，且保留 \(cR^{-1/2}\) 的下界。事件概率固定为正并不使容量阈值固定为正。在允许的参数范围内，该阈值仍可趋零：\(a_R\) 有界时为 \(R^{-1/2}\) 量级，\(a_R\asymp\sqrt R\) 时为 \(1/\log R\) 量级。

IB18 对完整 \(C\) 给另一个固定正概率事件：
\[
 \operatorname{Cap}_R^F(C\cap B_R)
 \ge \frac c{1+\log_+(R^4/\lambda^2)} .
\]
其概率至少为原 RC 质量常数 \(p_0/2\)。若另有 \(\rho_R\) 一致正下界，这条完整分量容量就有固定正阈值；这一额外输入目前未被此文证明。点集包含 \(S\subset C\) 只允许容量向上单调，不能将 \(C\) 的下界直接下传给 \(S\)。这些结论不使用 \(\delta_R\to0\)，但也没有排除该假设分支，或为任意坏尺度与 SQ 提供选择桥梁。

## 4. 同一占据测度的双边平均能量

IB19 明确采用既有 SR12 的原两次访问界，物理重复标签也保留：
\[
 \frac{F_iF_jG_{ij}}V
 \le\Pr_{\mathcal Q_R}(i,j\in C)
 \le2\,\frac{F_iF_jG_{ij}}V .
\]
乘以实际能量核并逐项求和给
\[
 \tfrac12\mathfrak B_R\le E I_R^F(\mu)\le\mathfrak B_R .
\]
因此，如果实际 \(\mathfrak B_R\) 发散，仅改这条两次访问估计的常数不能使**同一**占据测度的平均能量一致有界。这里没有证明 \(\mathfrak B_R\) 发散，也没有给最优随机容量上界。更好的试验测度、非平均能量控制或新的原模型空间估计仍可研究。

## 5. 对本 unit 下一步的约束

本批 CIC 支付的是分离核心盒内的原期望时钟质量与初始响应。IB 支付的是两个不同原记录的更强但仍可消失的容量阈值。两者都没有控制 CIC19? 的后期响应高度，也没有完成完整 \(C\) 到可用原生记录的容量转移。后续应检查实际电流分量的条件结构、后期高响应质量与真正原概率的容量事件，而不是重复已发表的径向路径求和。

本接入没有新增数学假设或独立审稿票；原始非高斯共形标度极限联合命题仍开放。
