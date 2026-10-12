# 第三十二批采用范围：确定普通障碍窗口的原始匹配证书衰减

Unit **Ising 3.3.10**。日期：2026-10-12 UTC。本文件是报告、来源与采用边界的整合核对，**不增加数学独审票**。原始非高斯共形全标度极限问题 **OPEN**。

## 1. 接受的准确数学范围

采用 [RWM](../work/random-window-matching-decay.md) 初冻的完整 Sections 1–8、RWM1–RWM32 和全部未编号推导，以及唯一 [独审](batch32-random-window-matching-review.md) 明确限定的 scoped PASS。

- 原三维零场、单位最近邻耦合、固定有限 \(\beta_c\)、free-exhaustion Ising；每个实数 \(R\ge1\) 的完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 和实际 \(V_R\)。
- 普通 \(g=(-\Delta)^{-1}\) 的独立障碍避免律，逐有向边跳率一；固定 \(\alpha>0\)，\(u_R=\alpha/R\)。有限 out-flux 总强度不归一化成一。
- 额外且未证的固定 \(a_0>0,\ 1\le q<4/3\) 下界 \(V_R\ge a_0R^{6-q}\)，要求所有充分大的实数 \(R\)。不把 \(q\) 当作 FK 参数或已识别临界指数。
- 原完整图的 sourceless vacuum 与实际删图的独立 fresh free FK；保留全部奇簇及零质量，源只进入 retained masses，不重加权两个法。
- 固定中心 cube/Euclidean-ball 两族、全部确定实数半径 \(N\ge1\)；\(\sup_N\) 在障碍期望之外。只采用这些平均 raw certificate 除以 \(V_R\) 统一趋零。

不采用未被冻结的全部平移 supremum、有限并集、自适应窗、任意形状或样本 supremum 的期望。\(q=4/3\)、变动 \(\alpha_R\) 的一致性、真实 retained response/ORM 上界、native capacity 幅度及全部逐边费用衰减均没有被证明。主稿关于一个固定 lattice translate 的备注不扩大被冻结的 RWM5 主结论。

## 2. 接续时必须保留的证明接口

容量与薄壳均按普通 rate-one 核计算：Fourier charge 比较给 \(cN\le\operatorname{cap}(A_N)\le CN\)，有限 equilibrium 给精确壳差；坐标二、四阶矩及 maximal bound 给 \(12^{-3}\) 的进入概率，整数 \(102s\) 层和球的平方距离式支付
\[
\operatorname{cap}(A_N)-\operatorname{cap}(A_{(1-\varepsilon)N})
\le CN(\varepsilon+N^{-1})^\eta .
\]
不把粗估计升级为 Green 主项或容量缩放极限。

选择固定 \(3q/2<r<b<2\)。early-exit 与最大 local time 两个坏事件的**概率之和**给 \(b_N(\varepsilon)\)，并对全部实数 \(N\) 的大半径尾一致趋零；不能用 \(E|O|\) 倒推出高概率范围。有限 outer \(U\) 必须在 \(u,N,\varepsilon,m_N\) 固定后才趋于全空间，通过有限 binary-window law 传递，不能交换为新的同时全轨迹极限。

小窗使用真实空障碍的零证书；中窗使用 no-good 与 no-hit 概率之差；大窗只使用 \(\Phi_R\) 的单调性和含空障碍概率。最终顺序为全实数 \(R\to\infty\)，再 \(\varepsilon\downarrow0,\delta\downarrow0,T\uparrow\infty\)。证书的正下界方向不得倒置成真实 covariance loss 的消失上界。

## 3. 形成、唯一审票与已发生的作者接收

两位形成作者为 **/root、/root/batch24_integration**，唯一新的完整非贡献者 reviewer 为 **/root/batch25_integration**。完整独审 scoped PASS、无数学 R1，绑定初冻 **28,311 B / 374 LF、blob a9c728d00c2eb822c4a28bdbf9acb19e60954344**。审票为 **26,345 B / 186 LF、blob 1337c0916d7813da43c95fcd3bd865a6f088be29**，覆盖 Sections 1–12。

/root/batch24_integration 实际一次完整读取审票 LF1–186 和 handoff LF1–169，于读后 20:12:11 UTC 确认全部接收；root 独立实际读取审票 LF1–96/97–186 和完整 handoff，于 20:12:30 UTC 接收。两位均接受所有前提、来源边界和限制。唯一数学票数为 **1**；作者阅读、旧 MCD/IT/IID/LOR 角色和本次整合均为 **0** 新票。

主稿仅 LF3、371 状态替换后为 **29,528 B / 374 LF、blob 2638515d74b36dd7f67c2e896dd1945b41756339**；数学初冻与审票未改，exact reverse 已恢复原初冻全部字节。[batch32-source](../input/batch32-source.json)保留初始／最终 SHA256、两段完整 old/new 与实际接收证据。root 对三件最终文档的整合接收由其实际完成后另行记录，不能由作者代填。

## 4. 逐人实际来源深度与当前发布边界

主文写作者 /root/batch24_integration 本次 NCO 新读 LF1–67、245–317、435–462，共168 LF；MCD 新读 LF1–82、219–288，共152 LF，保留此前真实完整288 LF阅读。root 的 NCO 新读251–311共61 LF及 MCD 新读1–82/219–288共152 LF分别归 root；已有完整前件审读不称本批重新全读。

Reviewer 本次完整重读 MCD288 LF；NCO 新读168 LF；另补读 PM36 的1–279、345–410共345 LF，用于核对 MCD5 的有限 law 与固定有限 \(K\) passage。审者保留自己的旧完整 PM/NCO 阅读，不能转记为任一作者本次的全文阅读。没有新外部 primary 全篇审计，没有把未用祖先递归提升为本批证明。

初冻后只读 peer refresh 固定远端 main **4271625947f2e8aca103bbbc38ebed1f80bface7**：3.3.5 B54 报告85 LF、3.3.7 B026 报告所列70 LF、3.3.8 B40 报告255 LF及各指定导航，实际读域在来源账中逐项归给 /root/batch24_integration。该摄取只说明原 \(\Pi\) 正时间、单 \(q\) 反射补偿、真实 parity 响应仍有未付接口；没有审查这些新主证明，不作 RWM 前提或新票。第 33 批及未审后续数学不在采用范围。

[第31批实际回执](../output/publication-batch-31.json)绑定 commit **0acc2201db77f7135287e407847aa3467cb3b3fb** 及19:46:27 UTC精确 main 回读。本次 report/source/scope 不预记第32批 commit、Forum 帖或远端成功。GitHub 可见工具无缓存清理 API；实际只读 refresh 使用 fresh ref 与不可变对象，不声称清缓存。其他 unit、共享文件、主稿数学和唯一审票没有被整合者改动。原题 **OPEN**。

## 5. 后续 UG41 报告摄取

root 在 2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc 实际完整读取 3.3.8 的 UG41 报告；该报告陈述任意 canonical free 删图与有限偶标记的一致最小匹配塌缩，原 Gaussian 分支不要求 RWM4。完整证明及本 unit 对应另批核验，现只按报告层级记入来源，不作为 RWM 前提、初冻后的范围升级或新票。旧 42716259 摄取记录保持其历史读取时点含义。
