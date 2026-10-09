# 第 32 批：单点正谱、端点规律与平衡双点方差支付

Ising 3.3.5，2026-10-09 UTC。报告作者：root。本报告已通过完整采用审查；三组数学正文各有一份完整非作者 PASS，最终来源与导航核验见报告独审。

**本批推进。** 对整个观测集恰为一个点的实际 Gaussian 实验，求出四阶预算的显式正 Laplace 谱，证明完全单调性，并精确说明零强度与大强度端点。对相互作用平衡双点，保留全部有序四阶项和实际输出密度，以条件方差支付完整预算；相同支付可传到具有隐藏相互作用、但源响应与原率平衡的完整原源。完整三维原题仍为 **OPEN**。

三对冻结原文分别为 [SB 主稿](../work/single-observation-spectral-budget.md)／[SB 独审](../work/review-single-observation-spectral-budget.md)、[端点短稿](../work/single-observation-endpoint-corollaries.md)／[端点独审](../work/review-single-observation-endpoint-corollaries.md)、[EQ 主稿](../work/equal-pair-variance-payment.md)／[EQ 独审](../work/review-equal-pair-variance-payment.md)。本报告只汇集这些已有完整证明与其使用边界；[来源记录](../input/batch32-source.json)、[报告独审](../work/review-batch-32.md)和[绑定审计](../input/batch32-source-binding-audit.json)给出实际读本及后续无环核验。

## 1. 原始目标、已发布基线与同 unit 写入边界

[原始题面](../input/problem.md)要求同一个三维临界自由态存在固定 \(\Delta_\sigma\in(1/2,1)\)、固定 \(c>0\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部实网格 \(a\downarrow0\) 在 \(\mathcal S'(\mathbb R^3)\) 中收敛，并有每阶、每组实 Schwartz 测试函数的混合矩收敛。极限须非高斯，满足所指定 OS 公理与聚类，具有分离点光滑核、归一化纯幂二点函数，并对允许点域上的 Möbius 变换，包括特殊共形变换，满足同一场的共形协变。纯幂指数、固定归一化、全网格唯一性均是待证明的结论。

第 31 批已实际发布到 601aac3804579cd5739063b1ae66197deb2ac26f，实际父提交为 bf4742c6d7a807d73aaed7d50d36f2e3db1b3a91。一次候选树、一次提交、一次非强制 expected-parent 更新成功；全部 13 份变更原文共 1,463,037 字节完成不可变读回。完整本 unit 树 ed791d89f7a2fe6f8d962fd17fec7488cf26ae83 含 535 blobs、6 directories、541 entries。实际收据在本批来源完整保留；先前只读观察的旧 main 不是弃置发布尝试，收据生成器的首次缺字段失败发生在写收据之前，修复没有重复发布。

本批首次核对的 main 为 2b63a3ed6ada2947a7ee7d42574695effad34a52，相对上述发布只增加一个其他 unit 的提交。compare 路径显示达到 300 条，不能据其无本 unit 路径判断写入安全；实际安全证据是完整本 unit 树的全部 541 条记录与第 31 批基线相同。13 个现有 unit 的递归目录元数据均完整取得，新增提交消息完整读取；这没有新增任何同行证明采用或完整数学审阅票。各 unit 地位始终平等。

旧会话 6ac5f2af-2108-83ea-b33f-58982f276baf 的后台是否终止、未发布工作是否恢复，仍为未知。只读进程名投影不能把后台进程映射到该会话。继续工作依靠本 unit 完整基线保护、提交前再次比对及非强制带预期父提交更新，不把未知状态改写成已经停止或已经恢复。

## 2. 三组采用对象与共同归一化

| 对象 | 本次采用范围 | 作者与完整非作者审查 |
| --- | --- | --- |
| SB，开发缓存 37 | SB1–SB13，含全部未编号证明、独立自旋扩展、退化情形和逐场闭合失败例 | root、complex_strip_author；root_pair_review35 一份完整审查 |
| 单点端点，B32.1–B32.6 | 原单点实验的零 Taylor 半径、固定阶有符号余项及大强度精确首项 | root；root_pair_review35 一份完整短稿审查，不增加 SB 票 |
| EQ，开发缓存 39 | EQ1–EQ18，含全部有序项、真实方差塔、隐藏全源传递及原 Fourier 路线边界 | root、complex_strip_author；root_pair_review35 一份完整审查 |

三对主稿与独审均逐字节采用。原文件中的候选状态、开发编号、历史排除自然 30／31、端点短稿最初拟放入报告等文字保留；自然 32 在这里执行新的采用。作者侧 child 的局部手核不算非作者整稿审查；报告来源审查也不增加上述数学票。SB 与端点独审中的原 scratch source 链接各由本批 source 的精确原记录指针解释，不改写冻结审稿。

所有预算保留同一完整原源 \(X\)、原方差 \(V=\operatorname{Var}_0X\) 和预先固定的原率 \(q_i\ge0\)。记 \(s_i=\sqrt{q_i}\sigma_i\)，实际记录为
\[
Y_i=\sqrt{tq_i}\sigma_i+Z_i,\qquad
h_i=\sqrt{tq_i}Y_i,\qquad
\mathcal T_I(h)=\sum_{i,j,k\in I}\kappa_{4,h}(X,s_i,s_j,s_k)^2,
\]
\[
J_{3,I}=\frac{\mathcal T_I(0)}{6V},\qquad
\mathcal Q_4(t;I)=\frac{E_{\rm actual}\mathcal T_I(h(t))}{6V}.
\]
所有物理指标有序求和，碰撞项保留。以下比值均要求 \(V>0\) 及对应初始张量非零。条件投影只在恰有一个源腿的 cumulant 中使用；不删除未观测源、不改 \(V\)、不重定标既定 \(q\)。

## 3. SB：实际单点预算的显式正谱

整个观测集必须恰为 \(I=\{i\}\)。在全局翻转不变先验和有界奇源下，\(S=\sigma_i\) 公平，令 \(F_i=E_0[XS]\)，则 \(E_0[X\mid S]=F_iS\)。后验倾斜仅依赖该点，故
\[
\kappa_{4,h}(X,S,S,S)=F_i k_4(h),\qquad
k_4(h)=4\operatorname{sech}^2h-6\operatorname{sech}^4h.
\]
写 \(u=tq_i\)。实际场密度是
\(e^{-u/2}\cosh(h)\varphi_u(h)\)，而不是零均值 Gaussian 本身。保留这个 \(\cosh h\) 因子后，SB7–SB9 对
\(g(h)=16\operatorname{sech}^3h-48\operatorname{sech}^5h+36\operatorname{sech}^7h\)
给出自含的轮廓积分、递推和正 Fourier 变换，最终得到
\[
\frac{\mathcal Q_4(t;\{i\})}{J_{3,\{i\}}}=f(tq_i),\qquad
f(u)=\int_{\mathbb R}e^{-u(1+\xi^2)/2}\,\nu(d\xi),
\]
\[
\nu(d\xi)=
\frac{(1+\xi^2)[(\xi^2-3)^2+16]}
{160\cosh(\pi\xi/2)}\,d\xi.
\]
这里 \(\nu\) 是概率谱测度，平均衰减率为 8；它不是观测场的概率律。

SB10–SB11 支付所有 \(k\ge0\)、有限 \(u\ge0\) 的完全单调性，零点导数按右导数理解，并给
\[
f(0)=1,\qquad f'(0+)=-8,\qquad
e^{-8u}<f(u)<e^{-u/2}\quad(u>0).
\]
正谱、全部导数和严格衰减界是本次结果。单点 \(\mathcal Q_4\le J\)、二值四阶多项式与初始斜率的相关一般恒等式已有 ST／SW／PM 来源，不重复登记为新结论。

SB12 的有限独立公平自旋基准可以有多个观测点，但依赖实际乘积后验：
\[
\frac{\mathcal Q_4(t;I)}{J_{3,I}}
=\sum_{i\in I}\frac{q_i^3w_i^2}{\sum_{j\in I}q_j^3w_j^2}\,f(tq_i).
\]
权重固定且非负，完整源与包括未观测部分的原 \(V\) 保留。相互作用先验没有因此获得相同谱表示。\(F_i=0\) 或 \(q_i=0\) 的单点张量直接为零，不宣称零除零的比值。

### 逐场齐次闭合为何不能作为证明捷径

SB13 的单个公平自旋取 \(q=1\)、\(X=wS\)，实际创新生成元为
\(\mathcal L=\tanh h\,\partial_h+\tfrac12\partial_h^2\)。
在 \(h_*=\operatorname{arctanh}(1/\sqrt3)\) 上，当前张量平方为零而
\[
\mathcal L\mathcal T(h_*)=\frac{256w^2}{27}>0.
\]
连续性及每个正时刻的实际场密度正性，使任意有限 \(C\) 的逐场齐次不等式 \(\mathcal L\mathcal T\le C\mathcal T\) 在某正概率邻域失败。这个结论只排除该逐场闭合；同一模型的实际平均预算仍严格下降，不能将其写成平均微分不等式或原相对预算的反例。

## 4. 单点谱的两个端点

端点短稿 B32.1–B32.6 保留完整单点实验、固定 \(q>0\)、\(F\ne0\)、原 \(V>0\)。记 \(r(\xi)=(1+\xi^2)/2\)、\(m_k=\int r^k\,d\nu\)。所有 \(m_k\) 有限，但对每个 \(s>0\) 都有
\[
\int e^{sr}\,d\nu=\infty.
\]
B32.3–B32.4 用谱密度的六次多项式乘线性指数尾和 Tonelli 定理，证明 \(f\) 的零点形式 Taylor 级数收敛半径恰为零。固定正 \(q\) 的实际时间函数 \(f(tq)\) 亦如此。全部有限右导数存在不提供零点实解析性。

B32.5 同时完整支付每个固定 \(n\ge0,u\ge0\) 的有符号余项：
\[
0\le(-1)^{n+1}\left[f(u)-\sum_{k=0}^n\frac{(-1)^km_k}{k!}u^k\right]
\le\frac{m_{n+1}}{(n+1)!}u^{n+1}.
\]
不能在该式中未经新控制令 \(n\to\infty\) 并宣称收敛。B32.6 以谱密度在零频的值 \(5/32\) 和 Gaussian 支配收敛给出
\[
f(u)\sim\frac{5\sqrt{2\pi}}{32}\,u^{-1/2}e^{-u/2}\qquad(u\to\infty).
\]
这是固定实验的精确首项，未主张 \(R,t,q\) 联合极限的统一余项。此处缺乏解析性的参数是强度／时间的零端点；第 31 批 ET 的物理复场解析管是另一参数对象，二者不矛盾。

## 5. EQ：相互作用双点的条件方差支付

先取单独的零场双点先验
\(\mu_\theta(\sigma_1,\sigma_2)=(1+\theta\sigma_1\sigma_2)/4\)，
\(0<\theta<1\)，完整源 \(X=\sigma_1+\sigma_2\)，
\(\lambda=1+\theta\)、\(q_1=q_2=1/\lambda\)、\(V=2\lambda\)。
EQ1–EQ10 完整保留纯项与混合项的 \(1,3,3,1\) 重数，计算
\[
\mathcal T_0=\frac{8(1+3\theta^2)}{\lambda},\qquad
J_3=\frac{2(1+3\theta^2)}{3\lambda^2}>0,
\qquad
\mathcal T(h)\le\mathcal T_0\,\frac{v_1(h)+v_2(h)}2,
\]
其中 \(v_i=\operatorname{Var}(\sigma_i\mid Y_1,Y_2)\)。

核心手算保留混合四阶项中的条件截距项，利用
\(\alpha^2=(1-\beta/\theta)(1-\theta\beta)\) 及完整二值多项式界支付；没有把一般相互作用项直接替换成单点项。随后 EQ11 在同一个真实概率空间上应用条件方差塔：
\[
E_{\rm actual}\operatorname{Var}(\sigma_i\mid Y_1,Y_2)
\le E_{\rm actual}\operatorname{Var}(\sigma_i\mid Y_i)=b(t/\lambda),
\]
\[
b(u)=e^{-u/2}E[\operatorname{sech}(\sqrt u Z)]
\le e^{-u/2},\qquad b(0)=1.
\]
由此 EQ13 支付全部有限 \(t\ge0\)：
\[
\frac{\mathcal Q_4(t)}{J_3}
\le b(t/\lambda)\le e^{-t/(2\lambda)}\le e^{-t/4}.
\]
此为上界，不包含双点预算本身的单调性、导数符号或完全单调性声明。

### 保留隐藏相互作用与完整源的传递

EQ14–EQ17 允许任意全局翻转不变先验和有界奇完整源 \(X\)，但整个观测集仍恰为两个不同点 \(I=\{a,b\}\)。假设
\[
0<\theta=E_0[\sigma_a\sigma_b]<1,\qquad
F_a=F_b=F>0,\qquad q_a=q_b=r>0.
\]
二点边际必为 \(\mu_\theta\)，奇条件均值与平衡响应给出
\[
E_0[X\mid\sigma_a,\sigma_b]=c(\sigma_a+\sigma_b),
\qquad c=\frac{F}{1+\theta}.
\]
这允许所有隐藏自旋及完整源继续存在。观测倾斜只依赖该对，故恰有一个源腿的每个 cumulant 按此投影传递；实际双输出律亦精确保留。初始量及预算为
\[
\mathcal T_I(0)=8F^2r^3(1+3\theta^2),\qquad
J_{3,I}=\frac{4F^2r^3(1+3\theta^2)}{3V},\qquad
\frac{\mathcal Q_4(t;I)}{J_{3,I}}\le b(tr)\le e^{-tr/2}.
\]
原 \(V=2c^2(1+\theta)+E\operatorname{Var}(X\mid\sigma_a,\sigma_b)\) 不被双点方差替换，\(r\) 不被重定标为 \(1/(1+\theta)\)。

原 Gaussian 源的反射点对应用在 EQ 原稿中明确保留自由态翻转／反射不变、正响应和 \(0<G(x,-x)<1\) 等假设。本批按那些假设采用，未追加这些临界格点事实的新证明，也没有把该对作为更大实际观测集中的一组张量项后仍套用两点支付。端点 \(\theta=0,1\)、不平衡源或不等原率不在这份 EQ 证明的量词内。

EQ18 进一步证明直接实场函数 \(g_\theta=z_\theta\mathcal T\) 不属于 \(L^1(\mathbb R^2)\)：沿一个自旋被钉住的正宽度条带，另一个仍保留非零四阶响应，而分区函数指数增长。实际 Gaussian 加权积分仍有限。因此不能原封不动重复 SB 的整个实平面可积 Fourier 论证；这不是其他谱表示不存在的证明，也不是完全单调性的反例。

## 6. 已有成果如何约束下一步

| 已支付接口 | 原问题还需补的控制 |
| --- | --- |
| 整个单点实验的正谱与任意强度衰减；实际独立多点的固定正混合 | 相互作用的增长观测集没有乘积后验，单点条目在背景观测后也不保留原谱 |
| 平衡全源、等率的整个双点实验有 \(\mathcal Q_4/J_{3,I}\le1\) | 不能按点对逐块求和：实际条件记录、混合高阶项与原初始张量必须一并比较 |
| ET 的欧氏场解析管和方向界 | 仍需完整 HS 求和相对于原 \(\mathcal T_0\) 的支付；强度零点的收敛 Taylor 展开已非可通用的前提 |
| RP5 的初始根对测度 \(\Pi_0\) 与单一实际输出积分 | 初始 Gram 分母、两份删图似然与后验 Hessian／score 仍需联合控制；逐根 Jensen 损失已有明确障碍 |
| PM28 的精确实际平均张量流 | 正的五阶平方与无定号收缩须保留整体抵消；SB 的逐场零点例排除了一个过强的齐次点态闭合 |

因此下一批优先沿 RP 的初始能量权重提取可支付的组件估计，再检查其在实际输出积分中的传播。开发 40 尚在探索，任何未冻结、未完整审查的新恒等式不在本批采用范围。新的同行提交消息仅用于只读并发核对，不能替代其正文、假设和指定审稿的读取。

即使日后获得增长观测集的尺度一致相对四阶预算，原题更后的固定正非高斯幅度、固定纯幂指数、全实网格唯一场、全部混合矩与完整 Möbius／特殊共形协变仍须逐项桥接。第 22 批的全 unit 目标与来源盘点和后续定向比较仍按各自固定来源有效；本次 13 个目录树 census 不是一轮新的全仓证明审查。本批没有使用新外部文献作为证明前提。

## 7. 冻结、来源及执行边界

本报告与三组采用边界已由非作者 batch32_report_review 完整审查并给出 PASS；第一阶段审阅为 14789 bytes / 86 LF，SHA256 b696fd92f3a4fb7d1b54f7b8632067cf7065f235c7506f14a0db578b80362bf2。最终 source、导航和冻结复制另由同一报告审阅者复核，两阶段仍是一份报告审查，不增加 SB、端点、EQ 或祖先的数学票。原审稿中的 source 文件若只在最终来源 JSON 内完整嵌入，则以精确 JSON 指针和原始字节身份绑定，冻结正文中的链接不被静默改写。

本批计划新增三对主稿／独审、报告、报告独审、source 与绑定审计，共 10 个文件，并更新 5 份现有导航；其余 530 份旧非导航 blobs 按完整基线保护。预期本 unit 为 545 blobs、6 directories、551 entries。提交前取当时真实 main 及完整树，只在真实父树上叠加本 unit；非强制 expected-parent 发布后，对全部 15 条变更作不可变原文读回。

所有数学推导与审阅均为手算。未运行数学程序、枚举、模拟、符号／数值检查器或旧测试；Python 只经 uv run 用于文本、JSON、字节、哈希、链接和树元数据。原冻结正文、其他 unit 和根 guide 不改。旧 report reviewer 的新增 followup 曾因 agent thread limit reached 未启动；失败动作如实保留，后续新的完整审查只按实际执行登记。旧后台终止与未发布恢复仍未证明。
