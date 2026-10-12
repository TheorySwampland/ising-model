# 第五十四批：原 current 根组件的全阶占据矩与平方根指数尾

日期：2026-10-12 UTC。Unit：**Ising 3.3.5**。

## 本批结论

本批采用 [OM 完整原稿](../work/original-current-all-occupation-moments.md)、另立的 [AM59 内部前提采用附注](../work/om-am59-premise-adoption.md)、[完整非作者独审](../work/review-original-current-all-occupation-moments.md)及[真实作者接收](../work/original-current-all-occupation-moments-author-acceptance.md)。对原完整 source-plus-vacuum 整数 current 根组件，证明所有固定阶占据质量矩的统一上界，并得到平方根指数矩与各固定正幂的一致可积性。

原始问题仍是 [problem](../input/problem.md) 规定的三维临界 Ising 模型、固定纯幂归一化、全部正实网格、唯一非高斯共形全标度极限及所列矩与场论性质。**原始全题继续 OPEN。** 本批有限零场结论不支付实际观测后的共同密度和移动张量预算。

Checkpoint 历史 batch55–64 已在 `eeae4e81405a754d0312424f293e7496583c1cb0` 合并。上一自然批 OC4 已发布为 `7abdd9eddb7560b6db0ef054dec9b9a90190e72c`；[第53批实际收据](../input/batch53-publication-receipt.json)是在 14 个文件、398628 B 固定提交 raw 全部逐字相等后形成。本批编号54是现有自然批的接续，不改写已恢复的历史批次。

## 原模型、原 law 与全阶界

设有限无自环、零场、free 两体铁磁图的所有耦合有限且非负。保留完整非负源与原 rates：
\[
 X=\sum_xw_x\sigma_x,\quad G_{ij}=E_0\sigma_i\sigma_j,
 \quad F=Gw,\quad q_i\ge0,\quad q_iF_i\le w_i.
\]
对物理根 \(F_k>0\)，使用原两整数 current 的 source\((\{x\}\triangle\{k\})\)+vacuum 并图根组件 law
\[
 Q_k=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}Q_{xk},
 \qquad M_C=\sum_{i\in C}q_i.
\]
零相关渠道不作除法；重复源端点保留指定根，所有正偶 current 保留。允许 \(q_k=0\) 的有效根。没有截断源、改率或额外总质量帽；不在无关的无源连通块上强加谱帽。

定义
\[
 H_{n,k}=[(GD_q)^nF]_k,\qquad
 d_m=(-1)^m\left.\frac{d^{2m}}{dh^{2m}}\operatorname{sech}^4h\right|_{h=0}.
\]
采用的全阶定理是
\[
 \boxed{\ E_{Q_k}M_C^n\le C_n\frac{H_{n,k}}{F_k}\le C_n,
 \qquad C_n=2^{1-n}d_{n-1},\quad n\ge1.\ }
\]
最后一步只用 \(GD_qF=G(qF)\le F\) 的非负迭代。

| 阶数 | 本批通用公式 | 与既有结果的关系 |
|---:|---:|---|
| 1 | 1 | 保留原一阶界 |
| 2 | 2 | 保留原二阶界 |
| 3 | 14 | 原 [OC3](../work/original-current-occupation-third.md) 的10更强，继续采用10 |
| 4 | 188 | 与独立采用的 [OC4](../work/original-current-occupation-fourth.md) 同值；其较小前提范围保留 |
| 5 | 4016 | 本批新增第五阶支付；OM §9另给仅用CJN k=2范围的证明 |
| 任意固定 \(n\) | \(2^{1-n}d_{n-1}\) | 常数与图、耦合、根、源尺度和观测坐标数无关 |

## 连通收缩、标签系数与前提责任

OM 由 RP 的原分量生成元恒等式开始：\(F_kE_{Q_k}(H_CL_C)=S_k\)，其中 \(H_C=R_C^2\)、\(L_C=M_C-|d_C|^2\)，零场的原 \(Q_k,F,q\) 在微分时固定。

源侧形成连通双端点网络：内部每个指标度数为2，携带一次原 \(q_i\)；其余节点为偶阶 Ursell 因子。沿外部连通路径选取两个锚点，对一个高阶因子使用 E15；两个锚点落在不同子因子，已有外部路径保证每项仍连通。每次拆分令 \(\sum(r-1)\) 严格下降，最后成为一条原 source 链，费用由 \(H_{n,k}\) 支付。不存在与源脱离的自由 trace，也没有采用任意固定六阶 matching 上界。

带标签 Leibniz 分配的总系数是 \(d_{n-1}\)。组件侧的有符号零场展开各项非负，保留 \(L_C(0)=M_C\) 和指定的 \(n-1\) 对标签，得到 \(2^{n-1}M_C^n\)。重复物理坐标不会删除这些标签项；每个指定分拆只计一次，没有额外阶乘。两侧合并即得上述 \(C_n\)。

全阶符号与耦合单调性可由已合并的 [AM59 内部有限证明](../work/restart-2026-10-12-0118/all-order-coupling-monotonicity.md)支付。新采用附注与本次独审重建其非循环顺序：已知 \(S_{\le m},M_{<m}\) 先证 \(M_m\)，再证 \(S_{m+1}\)；根平均与交换互补通道后系数恰为1。原稿对 Camia–Jiang–Newman、旧 E15 及先前工作的署名与来源说明原样保留。这是已有定理的内部来源，不宣称首次发现该定理，也不改判先前单独审计的论文辅助断言。

**采用时必须保留 OM28 的 \(r\ge2\) 使用域。** 重复自旋恒等式来自对 \(s_t^2=q_t\) 的正阶微分；若误用 \(r=1\)，左边为 \(q_t\)，右边为空和。OM实际高阶用途为 \(r=3,4,5\)，一阶质量由 OM16/RP8 的零阶等式单独处理。这一使用域已由独审提出并被作者明确接收，无需改写冻结原稿。

第五阶的较小前提分支先精确展开所有重复八阶、十阶因子，再对已知非负的低阶乘积施加不等式；组件侧的重复六阶、八阶删除差同样先还原。源费用64256与指定配对16给出4016。该分支没有提前借用待证的高阶符号。

## 平方根指数矩与尾部

令 \(0\le\eta<\pi/\sqrt2\)、\(z=\eta/\sqrt2\)。正项求和给出
\[
 E_{Q_k}\cosh(\eta\sqrt{M_C})
 \le 1+\frac{\tan^2z}{3}-\frac43\log\cos z,
\]
且右端的两倍控制 \(E_{Q_k}e^{\eta\sqrt{M_C}}\)。这是对标量 \(\sec^4z\) 收敛级数作两次积分，Tonelli用于非负矩级数；没有对观测时间作形式 Taylor 展开。

每个固定 \(p>0\) 取整数 \(n>p\)，即有
\[
 E_{Q_k}[M_C^p\mathbf1_{M_C>L}]\le C_nL^{p-n}\longrightarrow0.
\]
因此本批补足原 \(Q_k\) 下所有固定正幂的一致可积性。固定允许的正 \(\eta\) 还给 \(Q_k(M_C\ge L)\le B_\eta e^{-\eta\sqrt L}\)。不宣称常数最优，也没有推出任意固定正参数的线性指数矩 \(E e^{\lambda M_C}\) 上界；[WPT原路径结果](../input/batch52-peer-wpt-main.md)及其优先权保持独立。

## 审查、保存范围与下一缺口

本次 OM 完整非作者数学独审为 `/root/review_current_occupation` 的 **1 张 PASS**，必须修订项为0；作者 `/root/advance_current_occupation` 已真实全文读完新审稿与证据并写成接收。`/root` 为 OM 实质共同作者，计0独审票；OC3、OC4、AM59、旧 E15 与其他 unit 的旧票均不转为 OM 新票。[本批采用核对](../work/review-batch-54.md)只核报告、来源和发布范围，计0新增数学票。

[来源清单](../input/batch54-source.json)绑定原OM三件、AM59采用三件、新独审两件及作者接收两件，共10件精确副本。形成时的 pending、零票和外部前提文字保持为历史记录；后续采用由独立新件承载。上一批实际收据随本批新增。其余只新增本报告、来源、采用核对，更新本 unit 的三个导航文件；最终17变更由实际路径集合推导。其他13个unit与根/共享文件全部保留。

本批只采用有限零场原 \(Q_k\) 的结论。原 once-Gram 倾斜 \(\Pi\) 的联合矩另有独立候选，未作为本批前提。实际共同输出 \(p^{-3}\)、\(N_{C,D}\)、移动删除 Hessian、正时间相对张量预算、后续空间尺度与非高斯共形识别继续 OPEN。下一步保持原实验及完整权重，继续审查这些接口所需的可积性和实际演化估计。

本批没有数学枚举、模拟、符号程序或旧数学测试复跑；程序只用于身份、JSON、导航链接、树范围与实际发布回读。
