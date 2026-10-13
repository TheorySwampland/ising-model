# NIP-author-v1：原内部路径核预算的实际 root 采用

2026-10-13 UTC；Ising 3.3.9；采用者 root Lacia。唯一数学作者为 /root/overlap_subdivision_review；唯一完整非作者、非盲审者为 root。本文在真实作者完整接收最终票后另写，采用已完成的 NIP1–25、所有未编号证明与明确范围，**增加 0 张数学票**。原题仍 **OPEN**。

## 1. 实际闭环及最终五件

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| native-interior-path-kernel-budget.md | 21570 / 340 | 608cfcfb070de5915870d476337a05a8497c258c70a16754607a5452839a273b | 6714cf2b01a529aeeff39308680e5aae55745e76 |
| native-interior-path-kernel-budget-author-freeze.json | 53357 / 156 | 2c859b33d31763b7d509339f9609a8126893672ffbe407a8dbdbdedb8b999899 | 23374fedd4482edea0a7f93d4f94ddbdf1217678 |
| native-interior-path-kernel-budget-full-review.md | 16112 / 128 | f495c1c651957495dc8226e3c741b42eadcea34c83872af7f60f0eda1e5180e9 | fb746cf2678c90aa0644a122ed8d2333f043a235 |
| native-interior-path-kernel-budget-review-delivery.json | 32199 / 219 | 4db0532df19fce15481406158735b612cb2ddcba5c190cc9178e9f02a5468b36 | c106ec9628cf52ea589d7aca694f0d575c8c6b2a |
| native-interior-path-kernel-budget-author-acceptance.md | 11784 / 81 | 3a1c2ae23b35eaaacbb06b5271b289afb912cd4c3bb826213b5c51289596a443 | 38f220c629188a5cb3b917014dfef6da119eeade |

五件均 0 CR、0 NUL、final LF。作者在 00:29:53.719446 UTC 完整自读两件、89 路径末核并正式交付后，root 才指定自己为唯一整审者。此前 root 没有读形成正文、给公式或修补；旧 NNK / NKA-v2 审者和 NRK 采用者的历史角色已在最终票中披露。

root 的完整主稿读回为 c48862（340 LF）；freeze 为 812016（1–70）、29e574（71–115）、7d3bee（116–156）。两件最初身份核验在 00:33:48.721771 UTC；完整 89 输入核验在主稿阅读之后、freeze 正文阅读之前的 00:35:34.761231 UTC。这个实际顺序保持原样，不倒写成所有守卫先于第一段正文。

root 最终票 128 LF 自读为 10a61b；delivery 219 LF 全读为 c2d216（1–120）、9c0d6e（121–219）。00:43:35.825250 UTC 的 93 路径末核后才正式交付。整票覆盖 NIP1–25、全部未编号、完整 freeze、来源与量词；0 必改、0 blocker、0 patch、0 部分审查延期。

实际作者随后核四核心，亲读最终票 128 LF 与 delivery 219 LF，再新写接受 81 LF；本人最终全文自读及 94 路径、8 个嵌入核心 hash 的末核于 00:47:42.073428 UTC 完成，0 差异，然后正式交付。root 在 00:55:37.943770 UTC 核新接受的七身份（063960），再单次完整读 81 LF（429112，无截断）。至此 root 实际完整读过的五核心合计 **924 LF**，不是仅收到 PASS 摘要。

本采用前 00:58:11.832246 UTC，root 按旧最终守卫的 93 描述符重核，并纳入新接受与该守卫自身，共 **95 不同路径，0 差异**。新行政记录为 batch38-nip-root-preadoption-guard.json（34394 B / 962 LF；Git 7e4b0e1d44b387bd58016a7bbfdcadb202c4ee74）。这些行政身份不等于 95 件新语义阅读。

## 2. 采用的有限支付

保持原全正源的有序端点 prior、原两源整数 current、原 odd 完整组件 \(S\) 与 \(N=|S|\)。有限连通简单图（无自环）、有限正耦合、\(0<w\le1\)、窗内 \(w\ge m>0\)、任意实阈值 \(n>0\)、原 \(A=\{S\subset\Omega,\ N>n\}\) 及确定 PSD 且逐项非负核 \(K\) 全部保留。

对元素为非空有向简单路径的有限去重路径族 \(\Gamma\)（允许空族），事件 \(E_\Gamma\) 要求实际有序端点匹配且路径每条边已在原 odd 图内。若
\[
L_\Gamma(v)=\sum_{\gamma\ni v}w_{a_\gamma}w_{b_\gamma}\tau^\gamma
\le A_\Gamma w_v^2\quad(v\in\Omega),
\]
则采用 NIP5 的完整原分母估计
\[
E_Q\!\left[1_A1_{E_\Gamma}\frac{K(S)}{N^2}\right]
\le\frac{A_\Gamma}{m^2nV_w}
\sum_{v,y\in\Omega}w_v^2K(v,y)G_H(v,y)^2 .
\]

证明只删除实际占据的源路径，保留残余避边指示、准确 \(\tau^\gamma\) 和共同完整零源 partition。原 \(S\) 是所有触及该路径的完整残余组件之并，含孤点；先用 PSD 的 Hilbert 空间 Cauchy–Schwarz 保留 \(N^{-2}\)，再根和。路径 union 是非负上界。只有完成这些步骤后，才从共同原零源 law 的非负分子丢弃避边指示，并在最后借双 vacuum 连接得到 \(G_H^2\)。任何新增辅助组件大小都不进入原分母。

空路径族、单点无边图、空窗、零核、奇异核、非整数阈值与核 onsite 均在最终完整票的适用域内。物理重复 marks 与核的 \(v=y\) 是不同事项。

## 3. 原三维路径分支及剩余

每对不同有序端点选去重后的至多六种坐标顺序路径。长度 \(\ell\) 对固定顶点的负载计数为 \(48(\ell+1)\binom{\ell+2}{2}\)，故任何固定 \(0<\tau<1\) 都有有限
\[
C_\tau=48\sum_{\ell\ge1}(\ell+1)\binom{\ell+2}{2}\tau^\ell
=48\!\left[\frac{1+2\tau}{(1-\tau)^4}-1\right].
\]
这不是高温小耦合假设。取原 Gaussian 探针、原临界核的完整 PSD 主矩阵、原窗与阈值，先固定每个实 \(R\) 完成自由盒耗尽，再用已付 NRK / NNK 原估计，得到
\[
E_{Q_R}[1_{A_R}1_{E_{\rm rect}}D_{R,\alpha}]
\le C R^{-1/3}(1+\log R),
\qquad
E_{Q_R}[1_{A_R}1_{E_{\rm rect}}D^{\rm on}_{R}]
\le C R^{-1/3}.
\]
有限盒内 \(V_{R,H}\)、所有 Gaussian 端点通道和 \(G_H\) 保持真实值；不假设有限盒平移不变，不把硬截断核宣称 PSD。

同时 \(Q_R(E_{\rm rect})\le C/\lambda_R\)。这是新均值估计之外单独证明的概率事实；不能用小概率代替含原随机分母的核支付。正确的新分支是 \(E_{\rm new}=E_{\rm rect}\cap\{|a-b|_1>1\}\)，其余一般分离事件为 \(E_{\rm rem}=E_{\rm rect}^c\cap\{|a-b|_1>1\}\)。结合已付重复与全部相邻 marks：
\[
E[1_{A_R}D_{R,\alpha}]
=E[1_{A_R}1_{E_{\rm rem}}D_{R,\alpha}]+\varepsilon_R,\quad
0\le\varepsilon_R\le C R^{-1/3}(1+\log R),
\]
而 \(Q_R(A_R\cap E_{\rm rem})\ge\eta_0-C/\lambda_R\)。剩余的原完整均值仍未受控。

采用完整 RN 的同一非负分支热积分及任意确定可测子窗上界，保留 \(V_{R,u}/V_R\)、原记录、质量、删域因子和 \(N^{-2}=9\int_0^\infty ue^{-3uN}du\)。不推广到额外任意无界权。全部简单路径虽覆盖一般分离事件，其裸负载尚无一致预算；不能把丢掉避边或选择权后的裸路径和直接换成两点函数。

## 4. 来源、票数与后续边界

root 审票形成前的新实际语义读域为主稿340、freeze156、NNK main313及冻结后才打开的旧41 / 新64 LF 两份路径 checkpoint，共914 LF；最终审票和 delivery 的347 LF自读、真实接受81 LF另按实事记录。NNK 五核心799 LF、NRK五核心819 LF及 NKA 旧完整审者读域只沿用原历史，不重复计新票。作者 freeze 的13项来源/历史/有限导航与74项身份保护不被扩成87件新数学阅读。

本采用确认一张完整非作者票加真实作者接收；作者、审者、采用者的阅读与贡献各自独立记账。全部冻结原件保持，后续出版按原字节复制并另建绝对源路径映射。本文自身的最终完整读回及末核须在写成后真实完成，出版也另待真实发生。

原 NE7 / NKA19 总均值、一般分离事件的原非消失响应与正第四振幅仍未付。固定纯幂归一化、全部正实 mesh 的唯一实 \(S'\) 极限、全部实 Schwartz 混合矩、非 Gaussian、规范化纯幂二点核、完整 OS / clustering、分离点光滑核与全部允许有限像 Möbius / SCT 仍是同一原题。没有把有限路径支付改成原问题的完成声明。数学检查全为解析；uv Python 仅行政文本、JSON、身份与时间；其他 unit、shared 和旧文件未改，AGENTS2 未读。
