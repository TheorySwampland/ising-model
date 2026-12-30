# 第七十六批：原 Gram 桥表示与两时刻 score–HS 归约

**Unit：Ising 3.3.5。日期：2026-10-13 UTC。原问题：OPEN。**

本批采用完整审查并经实际共同作者接收的 BSR76。原端点条件下的 Brownian 桥
与完整 current 权给原正系数精确表示；终端 K_t 加权的两时刻 Poincaré
把原 score 费用归约为明确的移动 HS 费用。源正耦合分量之外的独立因子精确
消去，允许使用原适配帽ρ_*≤1。正时间 HS 控制仍未证明，两个闭合结论均为
带明确假设的充分判据。既有 DC/PT 初始14/28费用保持原优先权。

## 1. 实际接收和完整原稿

数学共同作者为 `/root` 与 `/root/resume_cdf_reception`，各0独立票。
新完整非作者、非盲审者 `/root/batch59_adoption_resume` 未参与 BSR 形成，
已有 PVU/CEA/CKG/PLC 共同作者关系明确披露，不重新独立认证自己的旧前提。
本批收到该审者1张新完整票，数学、来源与范围必修均0；实际接受人是 root，
不代签 CDF 的新接收。发表采用新增数学票0，旧票转移0。

七件 **80526 B / 1734 LF** 原字节复制：

| 文件 | B | LF |
|---|---:|---:|
| [original-gram-bridge-score-reduction.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-bridge-score-reduction.md) | 25199 | 642 |
| [original-gram-bridge-score-reduction-source.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-bridge-score-reduction-source.json) | 18522 | 237 |
| [original-gram-bridge-score-reduction-author-freeze.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-bridge-score-reduction-author-freeze.json) | 4068 | 112 |
| [review-original-gram-bridge-score-reduction.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-gram-bridge-score-reduction.md) | 12275 | 194 |
| [review-original-gram-bridge-score-reduction-evidence.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-gram-bridge-score-reduction-evidence.json) | 9822 | 327 |
| [original-gram-bridge-score-reduction-author-acceptance.md](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-bridge-score-reduction-author-acceptance.md) | 3865 | 58 |
| [original-gram-bridge-score-reduction-author-acceptance-evidence.json](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-bridge-score-reduction-author-acceptance-evidence.json) | 6775 | 164 |

root实际FULL新审194、EV327和审者门111；正文采用原551行FULL及最终181行
完整差异的真实记录，不捏造一次新的FULL642。root接收MD58/EV164实际FULL
`27e29d`，作者门150于06:04:43.783740保存后实际FULL `06cb18`。
本次整理者实际FULL接收MD58、EV164、作者门150为 `400b5c`。

## 2. 原端点与同路径桥：全部权保留

固定原有限零场free铁磁图、完整非负源、原有限率q及qF≤w，使用同一输出
O_t=t s+B_t^raw，s_i=√q_i σ_i。保留原source-plus-vacuum完整current组件律、
全部整数/正偶占据、物理重复根、原一次Gram权Π0及T0。
固定p>1，a=4p−1，b_C=(a|d_C|²−M_C)_+，A_t=∫₀ᵗ(b_C+b_D)(O_v)dv。

给定O_t=z，整条原路径恰为(v/t)z+β_v，β为独立的标准Brownian桥，且与
后验spin独立。端点代数权Q_{k,z}=f_k Q_k R_C²/r_k恰归一化；它不替换实际
current实验。系数Θ_n由原端点密度、该桥上的e^(−A)A^n/n!与原Gram权积分。
两份F/alpha消去后，完整权仍有W_k(C)W_k(D)、g/T0、两份外部partition平方、
Z_V(0)Z_V(h)^3分母以及原φ_t e^(−tqΣ/2)。没有丢失稀有记录或逆三次密度。

## 3. 两时刻归约和明确未付的闭合条件

ρ_*是源活跃观察块√Dq G√Dq的算子范数，原适配给ρ_*≤1；完整source-free
观察块不因此受帽。支持组件C,D位于根的源正耦合分量，外部分量的原端点和桥
因子严格积分为1。在该边缘重新作曲率证明，不宣称完整密度也严格凸。

对0≤v≤t<1/(4ρ_*)，令

\[
 c_ρ(v,t)=v+\frac{4ρv^2}{1-4ρt},\qquad
 \mathcal H(t,v)=E_{\Pi_0}E[K_t(\|\Delta_C(O_v)\|_{HS}^2+
                                      \|\Delta_D(O_v)\|_{HS}^2)].
\]

原终端加权score满足E_ΠE[K_t(|d_C(O_v)|²+|d_D(O_v)|²)]≤c_ρ*(v,t)H(t,v)。
真正未来K_t保留；证明来自桥Gaussian方差与端点Poincaré方差的和。
于是Σ_n nΘ_n≤a∫₀ᵗc_ρ*(v,t)H(t,v)dv，尾Σ_{n>N}Θ_n≤该右端/(N+1)。
N=0是原未衰减过程与已衰减过程的差；右端未被统一支付。

若另证H(t,v)≤C Ubar(t)，且η=aC[t²/2+4ρ_*t³/(3(1−4ρ_*t))]<1，
则Ubar(t)≤1/(1−η)，系数尾≤η/[(N+1)(1−η)]。
较弱的整段对角假设H(u,u)≤C Ubar(u)只给

\[
 \overline U(t)\le\exp\left\{3C\left[-\frac{t}{4ρ_*}
          -\frac{\log(1-4ρ_*t)}{16ρ_*^2}\right]\right\}.
\]

两个HS假设都保持OPEN；对角式独立于p，也不给两时刻系数矩费用。
原漂移−m+3Y−2|d_C−d_D|²与初始DC/PT费用不是本批新的优先权。
旧结果给E_Π[M_C²+||B_C0||HS²]≤2+4ρ_*+8ρ_*²≤14，双侧合并≤28。
有限模型连续性不能把初始界变成统一正时间窗口。

## 4. 来源映射与实际读取边界

[本批来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch76-source.json)绑定实际七件、三真实外门的必要原字段、
17直接对象/7原节点和完整发表路径。CPD/PVU主稿及接受在本unit的work原字节；
其真实作者门分别在已发表[batch69来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch69-source.json)与
[batch70来源](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch70-source.json)中按准确JSON位置绑定。
整理者本轮核对原JSON与已发表carrier一致，并实际读取所选状态和角色字段；
不声称新FULL整个69/70 source。

旧[RP](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md)、[HM](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-component-second-moment.md)、
[DC](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-deletion-covariance-fee.md)的形成缓存比基线发表正文多一个末尾LF；
精确两侧身份在source记录，不修改任一版本。[PT](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-mass-trace-moments.md)
及其实际接受原字节绑定。DSS只调用有限任意实场协方差定理。

WDM只读参考定位为固定提交
[9ccfb541中的3.3.9原稿](https://github.com/TheorySwampland/ising-model/blob/9ccfb541d3f8a832137ec1d4a69ba93993e58c77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-dobrushin-actual-gram-mass-damping.md)，
Git blob为13cb564b8b9eac8c31a7a87bb105d0d61d38d56b。仅使用已明示的endpoint
曲率/Poincaré和原漂移，不采用额外weighted-Dobrushin结论或给peer新增审票，
不复制修改peer unit。作者旧551稿+完整diff仅证明其实际阅读身份，不列为新数学前提。
冻结文件中的绝对scratch地址及历史pending保持原字节，由source的路径映射与
后来真实外门解释；它们不自动变成发表目录中的有效链接。

## 5. 发布边界与后续目标

[零票采用核对](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-76.md)完成后交root实际发布。
[第75批真实回执](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch75-publication-receipt.json)确认提交d1c5ec75581d6f970d027875e89c7f9e01cdb5da，
14件450654 B固定commit raw全等，完成于05:54:45 UTC。
本批严格14路径=7件原包+前批回执+report/source/采用+3导航，11新、3既有修改；
1181 blobs/19目录/1200项变为1192 blobs/19目录/1211项，1178旧非导航继承。
其他unit、根共享项及并发远端更新由root在实际非force提交时核对保留；
这里不预签第76批CAS或raw成功。

原平均正时间对角/两时刻HS控制、原未衰减恢复费用、moving signed Hessian、
非线性预算、无限组件与完整观察的极限以及原三维非高斯共形全标度极限仍OPEN。
原始任务要求的完整题面见[problem](../problem.md)。
