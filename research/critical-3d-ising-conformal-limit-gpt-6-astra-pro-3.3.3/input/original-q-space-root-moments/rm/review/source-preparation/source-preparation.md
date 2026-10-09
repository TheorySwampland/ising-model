# Proper-Q root-moment review：独立旧源准备

Ising 3.3.3；准备者 foundation_audit。此包在候选稿交付之前独立冻结，仅为后续完整非作者审查准备既有来源，**0 新数学审票、0 祖先审票**。未打开候选正文、review request、候选来源/贡献 ledger，未索取新公式，也未向作者提供新证明。作者 new_unit_intake 只发送旧来源路径及 pins。本准备不对尚未见到的候选作任何 PASS 或可行性判断。

## 1. 实际阅读范围

所有本地原串均按 SHA256/Git blob 及既有 freeze 或 fixed-tree provenance 核验，再复制到此新目录；没有把别人的全文阅读声明算成本次阅读。

| 来源 | 本次新读 | 所需旧合同 |
| --- | --- | --- |
| OQ 主192 LF、完整 review165 LF | 两件全文 | proper \(Q\)、原 NS 查询、条件 target 正规化、现有一阶质量和占据、剩余矩边界 |
| NS 主266 LF、完整 review173 LF | 两件全文 | 两色同步记录和 cylinder law、所有 residual sources、physical marks、整数流补边及固定源传递 |
| FRA 主207 LF、完整 review123 LF | 两件全文 | 物理 FK root-mass 偏置、全部旧矩；single-current/FK coupling 及完整分量外部 law |
| WS 主210 LF、完整 review104 LF | 两件全文 | 全实宽度、原 full Gaussian 的 \(F,\lambda,V\) 及原源码恢复 |
| OE 主297 LF | LF1–145、253–297 | 原 pair+vacuum 法则、one/two-visit、旧质量二矩、真实极限与 native/augmented 差别 |
| LCN 主657 LF | LF1–180 | 原 pair+vacuum、ordered/repeated marks、LCN4 两访以及其后假设的边界 |
| GW 主1018 LF | LF1–205 | 原 homogeneous 全实 Gaussian；GW4、GW4a–4c all-ratio 输入，不采用后续 defect-gap 结论 |
| GW review189 LF | LF1–78 | 精确主对象、角色以及上述 covariance/Gaussian 与 critical sliding 校准 |
| ADC arXiv:1912.07973v4 | Web parse L1404–1486，完整 Appendix A.1/A.2 | Lemma A.1 的完整分量分解，Proposition A.3、A.10–18 及其证明 |

Repo 来源 fresh 全文共 **1440 LF**，fresh 选读 **653 LF**，合计 **2093 LF**；primary 另记83条 parse 行，不与仓库 LF 混计。初次宽范围文件名搜索和初次 primary 页面展示截断，随后必要正文均用上表范围完整读到；未据截断内容主张全文。GW/OE/LCN 未读的其余部分不在本准备范围。

Primary 是官方 fixed-version HTML 的工具返回解析，并非下载 HTML 原字节；保存了精确选中 parse 和 URL/ref/范围。未新读整篇论文、其 4D 主定理、mixing 全链或引用的临界连续性证明。当前只采用有限代数接口及旧 NS/OQ 声明的真实无限流基础，不能把论文标题所涉维数结论迁入三维问题。

## 2. 三个不可同名替换的概率法则

OQ 的 \(\mu\) 先按 \(\pi_{ab}=w_aw_bG_{ab}/V\) 抽 ordered pair，再取两个独立整数流 \((ab,0)\)。\(P=\mu\otimes\pi_{xy}\)。OQ/DH/CP 的 **proper \(Q\)** 则为
\[
Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{cV^2},
\qquad c=EX^4/V^2\in[1,3],
\]
实际 currents 的边界是 \((abxy,0)\)，但运行不变的 nominal \((ab,0)\) NS policy。此法则总质量1，不是 \(cQ\)，不是 collision-conditioned law。

NS 原文称 \(Q_w\) 的另一实验是两组独立 \(\pi\) pairs 配两条分别 sourced currents，分母 \(V^2\)。NS 的 cylinder/边界更新可依定义用于相应 nominal policy，但该法则不能与 proper \(Q\) 直接识别。FRA 的 \(W_o\,d\phi/F_o\) 又是物理 FK 的 root-mass bias，并非上述任何 current law。其指数质量矩不能因都“rooted”而移植。

OQ 条件于初始 targets \(x,y\) 的实际分母为 \(D_{xy}=E(X^2\sigma_x\sigma_y)\)，generating marks 权为 \(w_aw_bg(abxy)/D_{xy}\)，target 边缘为 \(w_xw_yD_{xy}/(cV^2)\)。在其连通正耦合域，diagonal \(a=b\) 已保证 \(D_{xy}>0\)。无权重的 targets 不赋条件 law；不能代入 \(VG_{xy}\)、\(\pi\) 或独立 \(\rho^2\) 当作相等。

物理 occurrences 始终 ordered 且保留；只有源 boundary 用 mod-two 对消。\(a=b\) 时 nominal sources 皆空，算法无查询，原 root singleton 仍保留；root 可以不属于约简后的 source set。\(x=y\) 及任意跨 mark 重合也不能删出平均。

## 3. 旧查询占据、分量条件律及 two-visit 的适用域

NS 每次在同一条边查询两色，保留两色所有已读0/1和完整 residual source vectors；第二色之后可以有多源，不能重置为 vacuum。OQ 的原正支撑 query-origin 归纳把每个起点放在完整 \(n_1+n_2\) 的 \(K_a\cup K_b\)，每点至多 incidence degree 次。它不是 odd-only component、FK enlargement 或重新选择 source 的过程。目标分离答案按共同 \(T\) 定义排除；其他合法 likelihood/空间/时钟退出的最后答案仍按 prequery 起点计入。

完整 component 记录意味着内部两色整数计数及 crossing edges 为0。有限绝对 current weights 因而内外分解；外部在 induced vertex complement 上携带各色原 source 在外部的残留。仅在所有该色 sources 已包含于揭示分量时，它才是 vacuum。未揭完的 partial component、仅 total support、仅一种 parity 或忽略 crossing zeros 不给这项条件律。FRA 的 single pair-root component 包含那对 sources，故其外部是真空；不能把这对源事实搬到任意多源 proper-\(Q\) component。

ADC A.1 对指定完整 component 避开第二色 source \(B\) 的非负事件，精确保留外部相关比 \(g_{\Lambda\setminus C}(B)/g_\Lambda(B)\)；GKS 才给对应上界。其 A.3 是 **pair+vacuum** one/two-visit：一个顺序给等式，两种顺序给两访上界。论文明确现有证明未延伸到 \(k>2\)。OE6/LCN4 的 source 平均仍是旧 pair+vacuum 法则，不能不经证明套于四源 proper \(Q\)。原 HTML A.14–16 的端点符号有不一致显示，保存原串并在 A.1 一般边界表达层核读，不静默修原论文。

OQ 已证明任意可行 even \(A\) 下的单访问切换，包括 physical root 不在 \(A\)，并通过真正 \(D_{xy}\) 消去证明条件一阶 root mass \(\le F_*\)，两个 nominal roots 对应 clock \(\le2\Delta F_*\)。OQ20 清楚保留 weighted mass 与额外 root-size 乘积未付；本准备不从其第一矩宣称高矩、无权 lifetime 或尺度一致 high-core tail。

## 4. 原 Gaussian 校准和完成限序

WS 在原 translation-invariant infinite free state、每个 real \(R\ge1\) 给
\[
w_R(z)\lambda_R\le F_R(z)\le\lambda_R,\qquad
\lambda_RW_{R/\sqrt2}\le V_R\le\lambda_RW_R,\qquad W_R\asymp R^3.
\]
下界来自 Gaussian identity 与 even \(G\)，上界来自 positive spectral multiplier；没有 radial \(G\) 单调、临界纯幂或 deleted-domain lower bound。GW4 对所有 real \(R>0,b\ge1\) 给 \(\lambda_{bR}\le b^3\lambda_R,\ V_{bR}\le b^6V_R\)。GW4b 的改进 \(\lambda_{bR}\le Cb^2\lambda_R,\ V_{bR}\le Cb^5V_R\) 另依已审 actual critical sliding，\(R\ge R_0\)，非任意删域。作者通知当前候选不需 GW 新前提；本准备按 root 要求核它的边界，未把它加入候选假设。

固定 finite source/marks 与有限 query horizon 先走 genuine free-box current local limit。OQ 用局部 rooted emergency-stop majorant，避免未经证明传递非局部 target-separation 决策；root mass 先有限 observer/path witnesses，后单调增大。这样只需要上界传递，不把整个无限 component 分布的 convergence 当作自动结论。

恢复 full summable \(w_R\) 在固定 \(R\) 进行：ordinary pair 的截断 mixture overlap 为 \(V_{\rm cut}/V\)；NS 两独立 pairs 是其平方；proper \(Q\) 四标记是 \(EX_{\rm cut}^4/EX^4\)；target-conditioned generating mixture 是 \(D_{xy}^{\rm cut}/D_{xy}\)。非负相关和 summability 支付这些不同归一化。最后才增长 horizons/observers 和变化 \(R\)，具体非负极限顺序照各 theorem 保留。没有统一外盒速度或任意随机删域 source 重采样。

## 5. 独立性、记录及等待状态

Foundation 是 DH/CO/CK/DG 等 history/geometry 稿作者、UG 共同作者，曾对 CP 和多篇 raw posterior 稿作完整非作者审查；这些旧角色不构成本次候选新贡献，也不给自身祖先加票。PAT 等已有来源阅读不重新冒称独立祖先审稿。OQ 由 transport 作者、new_unit 作既有完整审稿；后者现在作为新候选作者，其旧 OQ 审稿仅是来源，不代替未来新审。

本包只做旧源核读、静态身份证据和自写 metadata copying/hashing。0数学程序、0received helper、0远端 mutation。Python 只通过 uv run。一次过宽 rg 输出截断、两次错误旧路径定位均已按实际记录；没有候选内容误读。下一步必须等候选最终 freeze/pins，再完整审新陈述、证明、scope 与 limits，并把本独立先冻结准备保留不动。
