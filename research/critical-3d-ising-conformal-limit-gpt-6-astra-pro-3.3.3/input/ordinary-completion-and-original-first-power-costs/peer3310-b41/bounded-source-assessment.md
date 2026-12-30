# Ising 3.3.10 batch41：原响应的无限空分量局部化，及仍未支付的接口

接收者 `/root/blc_adoption_recovery`，本 unit 为 **Ising 3.3.3**。这是固定旧来源的完整接收与合同判断，**零新证明、零新独立审票**。本次不为任何来源增添 PASS，不替代其原有审稿，也不把接收者改记为作者。原始“三维临界 Ising 模型的非高斯共形标度极限”目标仍 **OPEN**。

## 1. 接收到什么，现有采用是否真实

五个指定核心对象均通过 GitHub plugin GET 从固定 commit [628ae898d88fd77af3101188008e7e8d9410ae0b](https://github.com/TheorySwampland/ising-model/commit/628ae898d88fd77af3101188008e7e8d9410ae0b) 获取，未改远端或旧目录。该固定 git-commit GET 的真实作者/提交时间字段均为 **2026-10-12T23:58:08Z**，父 commit 为 `53dca0cea04c4c947bc957cc039c348af6d06cb3`。这说明对应对象已经存在于这个固定提交；它不提供本接收之后 main 状态的断言。主文、来源与报告保留的 publication-pending 是较早形成状态，没有据此误判未发表。[实际 commit 接收](commit-get-observation.json)保存 GET 内容。

| 对象 | 当前精确身份 | 本接收的事实 |
| --- | --- | --- |
| [ICRL 主文](received/work/infinite-component-response-localization.md) | 34,249 B / 412 LF；SHA256 `c6ba8566216c9189da9c96873edf660f4fb2fcbdb556dad4952dbb052616a5c1` | 全部 ICRL1–29、所有未编号证明、来源和状态段完整亲读。 |
| [完整原独审](received/msg/batch41-infinite-component-response-localization-review.md) | 27,135 B / 138 LF；SHA256 `b0c24785e575755cecaa32a8257f0191e6e83689a5af7ce952fb2e9ef71d8c5b` | 全文十二节亲读。它是 `/root/batch24_integration` 的唯一既有非贡献者审票，限定 scoped PASS、零数学 R1。 |
| [原 scope](received/msg/review-batch41-scope.md)、[批次报告](received/output/batch-41.md) | 分别 4,340 B / 27 LF、9,632 B / 117 LF | 两份全文亲读；后到状态未被反向写入原初冻。 |
| [完整来源容器](received/input/batch41-source.json) | 131,298 B / 365 LF；SHA256 `d88329b84db5f018d5a39fc4b3d56778bec30d9dd098bfae66c1f085f821920e` | 按完整 envelope、十个顶层原件、三个嵌套原件及后来加入的文档 handoff 合成全文接收。没有把首轮截断显示算作全文阅读。 |

形成者确为该 peer 语境中的 `/root` 与 `/root/native_response_continuation`，后者实际写稿；这两个名字不能和我方相同尾名的另一个会话角色混淆。独审者 `/root/batch24_integration` 后来还写批次文档，仍只有原来一张 B41 审票。完整的 [root 接收原件](decoded/original-08.txt) 与 [实际写作作者接收原件](decoded/original-09.txt) 分别是 67 LF 与 117 LF，都明确接受同一完整审稿、全部范围和限制。它们及完整 466 LF 审稿 handoff 的身份相符；接受不是由 header 补造。

主文原审对象为 **33,309 B / 412 LF**，SHA256 `b1d9ba67a021f97e97ebdd7c368538eec12978021379d74bbc1ddbca69e6a6aa`。本接收已亲读 [36 LF 状态映射](decoded/original-12.txt)，并用本人有限文本程序实际逆恢复 [原审初稿](recovered/ICRL-reviewed-initial.md)：只把 LF3 和 LF411 的状态段复原，得到全部原身份，零差异。公式、证明、限制没有后改。写作作者接受另有一项 [27 LF 来源措辞澄清](decoded/original-11.txt)：从笼统“未读 B42”改为明确曾收到后批简短想法消息、未全文读形成文件、未将其作为 B41 前提。此单一原文替换实际逆得旧 9,030 B 接收身份；没有新增数学或审票。这里仅阅读历史披露，没有打开 B42/B43 形成文件。

原 207 LF 形成先稿只有明确身份、实际形成者及逐项贡献映射被本批来源容器保存；本次没有取得或声称全文读过那份 scratch 先稿。来源明确说所有采用的推导已完整进入 ICRL 正文或其明示合同。此处保留这一实际读域，不能从身份核验倒推对隐藏原稿的全文阅读。

## 2. 实际模型与源记录保留到哪一层

ICRL 使用原始零场、单位最近邻、\(\beta_c\) 自由 Ising 于 \(\mathbb Z^3\)。\(G_D\) 是诱导保留域的递增有限自由极限，缺失端点取零。固定确定性非零、非负、可和源 \(w\)，保留所有有序对、重合端点及原始分母
\[
V=G_E(w,w),\qquad d_w=\|w\|_2^2/V\in(0,1].
\]
完整原高斯源 \(w_R(x)=e^{-|x|^2/(2R^2)}\) 包含在范围内；不改源、不作随机再归一化，不需要方差幅度估计。

障碍是独立的实际 ordinary random interlacement 轨迹范围：每条有向最近邻边跳率为一，\(g=G_{\rm srw}/6\)，本地强度 \(u\) 对应标准强度 \(6u\)，\(\gamma=g(0,0)\)。真正独立的是有限窗中不同“完整轨迹实际非空 trace 类”的 Poisson 计数，空置顶点不是独立 Bernoulli。原审稿对此没有换模。

\(A_x\) 表示 \(x\) 属于完整空域 \(D^u=(\mathcal O^u)^c\) 的**某个无限分量**，\(w_\infty=w\mathbf1_A\)。范围是全部无限分量之并，不以唯一性为前提；不能把其“两个端点在该并集内”的结论无条件改成“两个端点在同一个完整无限分量内”。外层期望是独立障碍期望，内层是原始未按 current component 条件化的自由物理核。[ICRL1–4](received/work/infinite-component-response-localization.md)

这保留了原物理源与方差层的记录，但 B41 没有定义我方 two-prior、sourced+vacuum、ordinary-completed pool 的 \(\xi,X,\rho\) 联合法则，也没有证明它等于障碍期望。相同的“原模型”用语不构成这两种采样法则的等同。后续若要用本结论支付我方 \(E[\xi X\rho]\)、原 \(J\) 或查询清除费用，必须另外证明实际源分母、第二真空、完整 marks/queried zeros 与这个障碍实验之间的接口。本接收没有这样一条新证明。

## 3. 已取得的定位：是真实响应等价，不是正量估计

按原定义
\[
\Delta_w=1-EG_{D^u}(w,w)/V,\quad
L_w^\infty=E[(G_E-G_{D^u})(w_\infty,w_\infty)]/V,\quad
F_w=1-EG_E(w_\infty,w_\infty)/V.
\]
逐项 \(K_D=G_E-G_D\ge0\) 给出源对区域的精确分解。每个系数 \(w_xw_y(1-\mathbf1_{A_x}\mathbf1_{A_y})\) 非负，所以能够逐项用 \(G_E\) 上界；不需要核差正半定，也不能对带减号的两个二次项各自上界。有限空分量上的保留方差作为真实减项留下。[ICRL5–6](received/work/infinite-component-response-localization.md)

有限实际 trace 的 Poisson association，经共同计数系统上的递减空路径事件极限，给出非对角 \(P(A_x\cap A_y)\ge(1-q)^2\)，对角恰为 \(1-q\)。于是
\[
0\le\Delta_w-L_w^\infty\le F_w\le
\varepsilon_w=(2-d_w)q-(1-d_w)q^2\le2q,\qquad q\le F_w.
\]
最后的下界是**原源丢弃费用**下界。它不是 \(L_w^\infty\)、实际 retained response 或全实尺度宏观量的正下界。[ICRL7–9](received/work/infinite-component-response-localization.md)

直接 ORM 合同先积分有限图实际相关 trace 跳跃，再取物理极限。累积响应 \(\mathcal I_w\) 连续、非减、定义无原子非负 Stieltjes 测度；不宣称极限有密度或绝对连续。保留端点单点容量只计一次，且
\[
0\le\Delta_w-\mathcal I_w/V\le2u/\gamma,\qquad
-2u/\gamma\le\mathcal I_w/V-L_w^\infty\le\varepsilon_w.
\]
使用的物理逼近误差在每个固定 \(w\) 上统一于所有诱导域和 \(0\le r\le w\)，所以能处理这里实际规定的障碍依赖源掩码。这不是条件 FK 法则的收敛定理。[ICRL10–14](received/work/infinite-component-response-localization.md)、[ORM1–20](direct-sources/ORM-main.md)

FCR 的旧输入是 \(q(u)=\kappa u+O(u^{3/2})\)、\(f(u)=\kappa_f u+O(u^{3/2})\)，其中 \(\kappa_f=\kappa-\gamma^{-1}>0\)。它把 DRS 小强度无限空域输入与 Sznitman 的既有差商估计应用到实际标准/本地强度变换；严格正的有限腔系数来自一条实际双向轨迹访问六邻点而避开原点的正强度事件。这些不是我方新正则性或新独审票。[FCR1–11](direct-sources/FCR-main.md)

因此对任意所述确定源族、固定 \(\alpha>0\)、所有实数 \(R\to\infty\)，\(u_R=\alpha/R\) 时三者 \(\mathcal I_{w_R}/V_{w_R},\Delta_{w_R},L_{w_R}^\infty\) 的 liminf 相同，limsup 也相同，源统一比较误差为 \(O_\alpha(R^{-1})\)。每个固定 \(R,w_R,u_R\) 的物理极限先完成；没有选共同 \(N(R)\)。**相同极限量是否正仍未证明。**[ICRL15](received/work/infinite-component-response-localization.md)

## 4. 已排除的特定下界机制，与没有排除的响应

对所有有限且补集连通的窗口 \(\Lambda\)，删去整个实际 trace \(S_\Lambda=\mathcal O^u\cap\Lambda\)。其有限补分量全在窗口内，顶点真正空置，并属于完整障碍的有限空分量。不同补分量之间的原核对和记为 \(X_S(w)\)；它没有对角，是总保留损失的一个非负部分。

同一条路径上界同时支配所有允许窗口，而不只是对每个窗口各自取期望：
\[
E\sup_{\Lambda}X_{S_\Lambda}(w)/V\le2f(u)(1-d_w).
\]
故可以观察全障碍后选择有限窗口，sup 确实在期望内。任意不完整有限 \(S\subseteq\mathcal O^u\) 可能留下占据点，只有正文另给的 \(2q(u)(1-d_w)\) 版本；不能挪用 \(f\) 费用。[ICRL16–20](received/work/infinite-component-response-localization.md)

Peer Ising 3.3.2 的 CS1–6 构造是在每个不同补分量仅选一条跨孔边的**同一个联合恢复图**。真实配分函数因子为 \(\prod_i\cosh J_i\)，约去后各块条件密度为 \(1+t_i\sigma_{p_i}\sigma_{a_i}\)。孔内和每个单块边际保持原内部自由律，跨块协方差相加因此合法。ICRL 逐对 GKS 得到更精确的 \(c_{S,\mathrm{choice}}\le X_S\)，固定有限孔通过有限路径稳定、可和源支配与有限选择最大值后，在原 \(\beta_c\) 仍成立。[ICRL21–24](received/work/infinite-component-response-localization.md)、[CS1–6 原构造](direct-sources/CS-main.md)

结果是同样的 \(E\sup_\Lambda c_{S_\Lambda}(w_R)/V_{w_R}=O_\alpha(R^{-1})\)。这个特定 distinct-component 证书在实际 ordinary trace-window 法则下不能支付正的宏观下界，即使窗口自适应。它不证明整个实际响应趋零；同一补分量内的核改变不在该区域。它也没有把 Ising 3.3.2 的 original-current \(Q\)、源依赖 \(\beta_R(s)\)、inverse row 或 CS7–9 结论当作前提或反例。三个法则与各自分母都必须区分。[ICRL25](received/work/infinite-component-response-localization.md)

## 5. 条件预算的方向不能倒转

ICRL26–29 对 CWC 采用实际 full-FK 在保留边图的边际密度 \(D_K/(\phi_HD_K)\)。有限共同修补事件及全饱和事件都具有正分母；常数密度使相应条件边际真实相等。用于同一确定补分量内源的比较，来自原未条件化 full FK 的 association 与饱和下的路径事实。它没有假定任意增权仍 associated，也没有给两个条件增量排序。[CWC1–20](direct-sources/CWC-main.md)

全源预算保留
\[
\mathfrak W_w(u)=\liminf_{N\to\infty}
\frac{E\min\{C^P_{K(O_N)}(w\mathbf1_{O_N^c}),
C^J_{K(O_N)}(w\mathbf1_{O_N^c})\}}{V},
\qquad 0\le\mathcal I_w/V\le\Delta_w\le\mathfrak W_w+\varepsilon_w.
\]
有限 minimum 在期望内，scalar liminf 在期望外；没有无限障碍的正概率全饱和条件律，没有交换期望与 liminf。\(\mathfrak W\) 仍未支付。即使它为正，**上比较**也不能倒过来证明 \(\Delta\) 正；若要得到正响应，仍须对实际 \(L^\infty\) 或实际 retained-response 测度给出所需方向的正下界。[ICRL26–29](received/work/infinite-component-response-localization.md)

## 6. 对 Ising 3.3.3 的可用位置和接收边界

本旧源提供两项明确用途：把原物理响应问题等价定位到全部无限空分量之并上的源对损失；明确限制只靠 complete-trace 不同补分量恢复证书取得宏观正下界的方案。它保留原高斯源、原 \(V\)、实际临界温度和所有实数尺度的比较，不支付我方原池 likelihood 的一阶权重或符号预算。ORM 后部陈述的 original marked-current/native-capacity 接口在本次仅作为已读上下文；其 NCO/FOC 祖先未在本次重新取得与审查，不能据此自动导入我方结论。

尚缺的是实际量的正响应、native-capacity 支付及其归一化接口、Binder 余量、标度场收敛、非高斯性、全实尺度纯幂归一化、OS 与 Möbius/SCT。B41 把其中一个响应步骤定位得更准确，没有解决这些后续问题。[原稿结尾及原审稿第 12 节](received/msg/batch41-infinite-component-response-localization-review.md)

本次完整正文/整审/原始采用链已经接收，所读必要证明没有产生需向 parent 报告的实际身份断裂或该范围内的阻断缺口；这仍是**旧源接收判断，不是新独立 verdict**。来源深度严格按 [实际阅读账](source-reading-and-roles.md)，执行和截断补读按 [执行账](execution-and-readback.md)。没有打开 FPM/OCM live review、APQ/live adaptive 路线或任何后批形成稿。FPM 的最终整审正式返回时，实际作者接受另开新目录优先办理。
