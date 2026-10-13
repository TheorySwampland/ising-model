# CPE-author-v1：真实作者接收后的 root 范围采用

Ising **3.3.9**，2026-10-13 UTC。数学作者 /root/source_split_review；唯一指定完整非作者、非盲审者及本范围采用者 /root（Lacia）。**采用全部 CPE1–23、未编号证明和限制、完整作者 freeze 及最终实际作者接收；本采用增加0票。CPE总计仍只有原先1张完整审票。** 有限的带费用估计成立，原临界族的统一费用界未由它证明。

## 1. 实际读取、对象与闭环

全部对象以 /workspace/scratch/8adc72944d9b/ 为根，共同 stem original-component-probability-score-energy。均0 CR、0 NUL、final LF：

| 对象 | B / LF | Git blob |
|---|---:|---|
| .md | 20485 / 275 | 1f69fdf518d40265cf4474f111c388e692089810 |
| -author-freeze.json | 13791 / 292 | 7245f4e14741a1e980f441c5446a847a8dc8acec |
| -full-review.md | 16800 / 151 | 979ab6222da6b7b3d0c9ea689e27232cf97d0def |
| -review-delivery.json | 8988 / 232 | c0c7e92fa3236066cfcc04f871fc6ccd2ceeddd9 |
| -author-acceptance.md | 9837 / 66 | 240003356aec52a06cecb2526a0545755f760fd8 |

本人首次核作者三件在03:42:24.407197 UTC（2c7d64），随后实际完整读取 main 1–150 /151–275（d59b9a /40c680）、freeze292（7a83be）、author-final59（eeef90）。最终审票151本人全文自读50d315 /b5d986；delivery232全文78daec；review-final49全文d06afa。03:48:10.710995 UTC末核162路径、170描述符0差异后正式交作者。完整范围0必改、0blocker、0候选patch，无分段票。

作者正式报告在亲核后单次全文读取最终review151（93d946）、delivery232和guard49（da3031），再全文自读其新接受66（d700a2）；03:53:08.829092 UTC末核197描述符、165路径0差异后交付。这些是作者自己的实际行为，不转记为root执行。

收到正式接受后，本人于03:58:58.328495 UTC亲核其SHA256 633d269519e0a79239d49f63b06e38a21cb788af62510b45112d13ddac08e63d（8a7d92），再单次全文读取66 LF（d69009）。最终五核心合计1016 LF，加两份守卫108 LF为1124 LF，全部按上述阶段实际完整读毕；没有以hash替代语义阅读。

写本采用前的真实守卫为 **04:00:12.459980 UTC**（e81b0f），521描述符、165路径全部身份匹配，记录 batch42-cpe-root-preadoption-guard.json。该大JSON只作行政解析与身份核验，不冒称其1659 LF或全部祖先正文新全文阅读。

## 2. 原法则与全部有限结论

完整原source-plus-vacuum current、原物理marks、根端点混合、完整观察空间的rho帽、一次Gram g、全T0、原Pi和同一次实际输出的p^-3全部保留。Q_k(C)指完整分量事件概率；H=-log[Q_k(C)Q_k(D)]是该事件的surprisal，不是整数current配置熵或切口熵。source-free但有观察率的块不被假装不存在；rho<=1是明确完整前提。

采用原分量根概率上界和半凹score界 U<=rho(H-log S)。对于固定p>=1/4，实际innovation生成元满足
\[
\mathcal L S^p/S^p=-pW+p(4p-1)U-2p^2V.
\]
设kappa_p=(4p-1)rho，h_p(t)=(1-exp(-kappa_p t))/kappa_p，零分母取t。有限模型的真实期望满足
\[
E S_t^p\le
\exp\{p(1-e^{-\kappa_pt})H-p h_p(t)W\}.
\]
这是所有有限t的带事件概率费用估计。分数幂的可微性先由固定有限模型的有界score因素保障，没有预用跨模型统一界。

对0<delta<=1/4、T<=delta/(16rho)，取a(t)=delta/(4rho)+4t及Y=S exp(aU)。正指数乘积的下漂移与前式给EY_t<=exp(delta H-3Wt/4)，积分后
\[
\int_0^T E[S_t e^{\delta U_t/(4\rho)}D_t]\,dt
\le\frac{16\rho}{3\delta}[Q_k(C)Q_k(D)]^{-\delta}.
\]
于是任意K>=0的终端高score删除能量乘上exp[-delta K/(4rho)]。完整混合项、曲率与正二次项均按原式处理；在每个固定t应用固定指数r=1-rho a(t)，没有对变动幂假造微分公式。它既不停止路径，也不插入过去路径折扣，故覆盖越界后返回与未返回的终端分布。

对静态非负mark Phi按原Pi作Tonelli，准确费用为
\[
\mathfrak R_\delta(\Phi)=
\frac4{T_0}\sum_k f_k^2
\sum_{C,D}Q_k(C)^{1-\delta}Q_k(D)^{1-\delta}g_k(C,D)\Phi(k,C,D).
\]
Phi=W时支付原实际M1和累计D1的带费用上界，以及TSD/RDE所余高终端score尾。若另有同一个固定delta的原临界统一费用界，才可得到相应统一尾；该前提没有包含在本采用结论中。小delta不能任意随尺度改变后仍当作同一常数窗口。

## 3. 来源、角色和后继边界

本人的CPE审票已逐一登记个人来源读域：RP的batch41实际1–165与本次166–266（f39e0d）合为全266；RNI本次68–222（4df6ce）及旧285–375为部分新读。CCS旧五件完整640 LF闭环保留，本文前阶段新读其root采用101（185626）及主稿1–88（21c179）；batch41另有全主稿167（ced957）。CPH全284（40e36f /1994e5）只是比较，不导入Chen–Eldan全定理。RDE/TSD已闭合范围保留。

官方DSS v3 https://arxiv.org/html/2107.09243v3 的个人直接阅读复用刚前batch41：turn262view0返回25–89中实际有限setup/Theorem1.1/Cor1.3的48–84，turn262view1返回229–305中短推导263–286。没有声称重审整篇或完整归纳证明。HM的可选CJN二阶数字不构成本稿必要前提。每位作者／审者保有自己的读账，不互相继承，也不回填CGMI旧RP身份-only历史。

本票指定发生在作者完整冻结和正式交付之后。Root先收到冻结后摘要，故明确非盲；未参与CPE形成、未看形成稿、未给修补证明。作者的后来CFO是另存独立候选，在CPE票首次打开前已有独立草稿；它不属于CPE本票、本采用或本批的已审数学范围。其后继摘要已收到、另审已指定，但本人尚未读正文，更未采用。旧CPE“费用未付”字段保留创建时真相。

## 4. 未付目标与保存

没有由CPE证明原临界统一R_delta(W)、无条件一般M1、瞬时D1一致可积、全signed/moving tensor或无限观察法通过，更没有正第四幅度。固定纯幂、所有实mesh、所有实Schwartz混合矩、唯一非Gaussian S-prime场、OS/clustering、分离核光滑性、全部有限像Möbius/SCT的原题仍 **OPEN**。

只新写本采用。所有作者冻结件、唯一完整票、delivery、真实接收、来源与历史形成字节保持。只用自写uv文本/JSON/身份管理及手工解析，未运行数学程序/received helper/Git CLI，未读AGENTS2，其他unit/shared只读。写完须本人实际全文读回并最终核身份才正式闭合；不预签未来提交或下一候选结论。
