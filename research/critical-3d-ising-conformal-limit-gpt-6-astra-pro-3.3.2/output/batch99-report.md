# Batch 99 — 原电流分量、真实场归一化与奇源聚合

**研究单元仍为 Ising 3.3.2。原始“三维临界 Ising 模型的非高斯共形标度极限”问题保持 OPEN。** 本批采用三份完整解析稿及各自的一份完整非作者审查：ROH、ZCC、OIA。三份审查均 PASS，作者均已全文接受，必改项为零。原稿中的 formation96、97、99、当时“待审”和“未分配发布号”等历史措辞原样保留，采用状态在这里及[来源记录](../input/batch99-source-index.json)单独登记。

本批完成了三种相互衔接的实际模型表达：确定区域奇源计数的指数控制；磁协方差到原零场完整分量的精确归一化转换；同一正场物理电流内的奇源聚合概率对原 Binder 亏损的无加性误差上界。实际聚合的正下界、原均匀磁响应的上界，以及原非高斯共形场构造仍未证明。

## 1. 原问题与本批归一化

原问题固定临界自由、零场、单位最近邻 Z³ Ising。须有一个固定 c_0>0 和一个固定 Delta_sigma in(1/2,1)，使
\[
 \Phi_a(f)=c_0a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在全部实网格 a下降到0时，不取子序列地收敛到唯一的非高斯 S′ 随机场，并满足全部实 Schwartz 混合矩、至少一个非高斯 smear、完整标量 OS／欧氏／反射正性／聚类、分离点光滑相关核、归一二点及允许的全部 Möbius／特殊共形变换。严格否定也必须针对这些原始量词和同一模型。[原题](../input/problem.md)的2616B/18LF原件未改；正确目标场律到全部所需混合矩的既有条件性推论继续保留。

本批正场计算始终从这个原零场状态出发。对每个实 R>=1，
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 C_R=E X_R^2,\quad W_R=\sum_xw_R(x),\quad S_R=\sum_xw_R(x)^2,
 \qquad \delta_R=\frac{3C_R^2-E X_R^4}{2C_R^2}.
\]
磁比较中的 lambda_R=C_R/W_R，与电流时钟来源使用的 rooted Gaussian response sum_x w_R(x)G(0,x)是不同的量。每条公式保持其自己的原分母；本报告没有把两者识别。

## 2. ROH：任意固定源的区域计数，以及真实单色上界

[ROH 完整正文](../work/regional-odd-source-count-and-single-color-hit.md)在任意有限铁磁图上保留原指数场 b_z>=0、任意固定物理源 B 及其真实正归一化。若物理源数为奇数，源边界另加 ghost；没有丢掉该边界。对 ghost 奇重数位置 A 和确定区域 S，真实计数 N_S=|A intersect S| 的生成多项式 P_{B,S}(z)无开右半平面零点。

证明保留源插入 sigma_B，将它转成 Cayley 变量中相应 activity 的符号变化，模长仍小于一，故可直接用经典有限多变量 Lee–Yang 合同。零场坐标由 Hurwitz 连续化处理。实因子及共轭根对给出**计数分布**的比较表示 N_S等分布于若干独立 {0,1,2} 变量之和，因此
\[
 \operatorname{Var}N_S\le2\mu_{B,S},\qquad
 P(N_S=0)\le e^{-\mu_{B,S}/2},\qquad
 E e^{tN_S}\le
 \exp\!\left\{\frac{\mu_{B,S}}2(e^{2t}-1)\right\},
 \quad t\ge0.
\]
这里没有把原空间奇源点变为独立点。经典 Lee–Yang 输入归于其来源；P339 OSG 的全局无源计数机制保留归属，ROH 付出的是区域与固定源插入的扩展。

进一步，先固定第二色的完整物理分量，再对独立第一色应用该确定区域计数界，得到原 connected covariance 的实际单色分量上界。两种场 current 法则、两个源 normalizers 和 even-ghost 因子均保留。它不是“原图中有奇源”直接推出“该奇源击中样本所选分量”。

原临界 Gaussian 振幅下的确定区域活动前提已由旧 GFR／MCF 支付。ROH 还给出相对距离估计，但其展示的距离指数在原 R 尺度上趋零；这个展示本身未付所需磁上界。不能从这条较弱上界的局限，宣布更强的真实依赖分量几何不可能。

ROH 作者为 magnetic，完整审者为 current；root 全文接收主稿305LF、审稿159LF及各自完整来源账／冻单／作者接受，只作采用，不增加数学审票。[完整审稿](../work/review-regional-odd-source-count-and-single-color-hit.md)保留全部 ROH1–26、夹文、场系数、源奇偶和极限范围。

## 3. ZCC：零场完整分量与两个场 normalizer 的精确抵消

[ZCC 完整正文](../work/zero-field-complete-component-response.md)固定有限图 H 的原零场两电流 (vacuum,xy)，记 C_x^{12} 为包含 x 的完整正物理 union 分量，C_x^2 为源色本身的完整分量。对真实诱导子图 D，定义
\[
 L_D(b)=E_{D,0}\exp\!\left(\sum_{z\in D}b_z\sigma_z\right).
\]
这里是 D 的零场自有归一化。完整分量跨边在两色均为零，内部保留原 sources，外部保留诱导图的真实 vacuum 分区函数。逐次抵消两个 source normalizers 后得到
\[
 \Gamma_{H,b}(x,y)=G_{H,0}(x,y)\,
 E_{P_{H,0}^{\varnothing,xy}}
 \left[\left(\frac{L_{H\setminus C_x^{12}}(b)}{L_H(b)}\right)^2\right].
\]
这是加权可观测量的恒等式，不能读成正场和零场 current 法则相等或有随机序。

**归属已作后到核对。** 这个有限完整分量恒等式已经存在于 P335 NW3，NW 又明确归于更早 CL。Root 在 immutable b883edded72866a889c6f40cf63433a7aad4c704 实际全文读 NW388LF及完整审稿273LF。ZCC 作者另立晚到全文接收；审者在原 ZCC 冻结审查时只收到 NW 的后到通知，随后才在 EFN 来源准备中全文接收。晚到读取不回填原 ZCC 审查。NW/CL 的既有有限身份继续保留；本批不把该恒等式申报为首次发现。更早 HP 的关联只按后到来源报告记账，root 未直接全文读 CL/HP，不冒称完成其全链审查。

ZCC 将 ROH 的区域 void 因子代入，得到更弱但可明确传到原无限体积的分量大小上界。固定 beta、场 h、x,y，先用有限边计数生成函数构造原固定源的局部 current 法则，再以固定内窗、外体积、内窗增大的顺序处理指数可观测量。允许临界完整分量无限，其指数权取零；不假设整个有限体积分量概率收敛。

在 beta<beta_c、chi(beta)<infinity 时，有限切换与行求和还给出
\[
 \chi(\beta)e^{-k\chi(\beta)}
 \le K_{12}(k)\le K_2(k)\le\chi(\beta),\qquad
 \chi(\beta)-K_i(k)\le k\chi(\beta)^2,
\]
其中 K_i(k)=sum_y G_beta,0(x,y) E exp(-k|C_x^i|)，k=2log cosh h+p_beta,h；p_beta,h 是实际 vacuum field-current 的单点奇 ghost 概率，xy 表示物理源的对称差并保留对角情形。Jensen 下界约束的是这个**协方差上证书**，不是 Gamma_beta,h 的下界。若再假设 ZCC23 的实际 subcritical susceptibility 上界，则原磁尺度上 K_i/chi趋于1；该额外上界仍未支付，不能把这个条件性局限写成无条件结论。

ZCC 作者为 magnetic，唯一完整审者为 boundary，主稿334LF与审稿189LF已全文接受。Root 全文接收两者及完整账本／冻单／接受，只作采用。其[完整审稿](../work/review-zero-field-complete-component-response.md)覆盖全部 ZCC1–26、未编号证明、有限／无限边界及来源归属。真正更强的外部场比值尚未估计。

## 4. OIA：同一实际物理电流的聚合，由 Binder 亏损直接控制

[OIA 完整正文](../work/odd-incidence-aggregation-and-radial-response.md)使用原 Gaussian 场 b_x=a w_R(x)，令 F_R(a)=log E exp(a X_R)，K_R(u)=F_R(u/sqrt(C_R))。在真实 physical-current law R_b^{x} 下取 current n，其物理奇边界 A=partial n，令 A_x=A triangle {x}。根与电流联合取样为
\[
 Q_{R,u}(dn,x)=
 \frac{w_R(x)m_b(x)}{F'_R(a)}\,R_b^{x}(dn),
 \qquad a=\frac{u}{\sqrt{C_R}}.
\]
所有源数、场系数和真实 normalizers 保留。C_x(n)包含全部正物理边，包括正偶重数边。定义
\[
 q_R(u)=Q_{R,u}\bigl(|A_x\cap C_x(n)|\ge2\bigr).
\]
有限图中相应奇数计数使该事件实为至少三点；在无限 current 中保留“至少两点”的有限见证定义，从而不需要无限分量的奇偶定理或第三个见证不逃到无穷远。

本稿先在有限图用同一 current 的两个 source-toggle 身份重写有序协方差行，再保留 even-ghost 因子。因
\[
 \frac{b}{\tanh b}\operatorname{sech}^2b
 =\frac{2b}{\sinh(2b)}\le1,
\]
source-toggle 带来的精确 r=b/tanh b 被当场支付，得到没有微观加性误差的行上界。有限 Lee–Yang 对径向响应的估计在固定 R,a 外体积极限之后才归一化。于是对于每个实 R>=1,u>0，
\[
 \boxed{\quad
 0\le q_R(u)\le1-\frac{uK_R''(u)}{K_R'(u)}
 \le\frac23\delta_Ru^2\left(1+\frac{\delta_Ru^2}{3}\right).
 \quad}
\]
无限场虽覆盖全格点，但在每个固定 R,a 下绝对可和；有限边 PGF、可和奇点尾及固定 source density 给出原实际 current 的局部法则。先控制有限根集及两条有限正路径见证，再增大窗口，即可通过上述单向上界。证明未换成独立路径或另一种空间点过程。

### 从零场开始的完整积分

由于 K_R'(u)/u在u下降到0时趋于1，且原概率由可测有限见证逼近，整个非负反常积分合法：
\[
 \boxed{\quad
 \int_0^Uq_R(u)\,\frac{du}{u}
 \le-\log\frac{K_R'(U)}{U}
 \le\log\left(1+\frac{\delta_RU^2}{3}\right),
 \qquad U>0.
 \quad}
\]
它没有删去一个小场区间，也没有要求 R 与 delta_R 之间满足额外速率关系。这是本批最直接的原 Binder 接口。

在实际无物理源的正场 current 下，还定义
\[
 \mathcal B_R(u)=
 E_{R_b^\varnothing}\sum_{x\in A}
 \frac{b_x}{\tanh b_x}\,
 1_{\{|A\cap C_x|\ge4\}}.
\]
令 \(N_4=\sum_{x\in A}1_{\{|A\cap C_x|\ge4\}}\)。OIA 的精确变密度保持这些 r_x 因子并给出
\[
 E N_4\le \mathcal B_R(u)\le\frac23\delta_Ru^4,\qquad
 \int_0^U\mathcal B_R(u)\frac{du}{u}\le\frac{\delta_RU^4}{6}.
\]
这都是同一原物理 current 中的聚合；没有额外抽取一色来免费连接。

最后，真实 odd-incidence Palm 法则先按 |A| 对 current 加权，再在 A 中均匀选根。它不同于仅条件化 A非空。旧 MCF 的原全实尺度 S_R/C_R趋于0支付其分母：对每个固定 U，在一个实际确定 R 尾部，所有0<u<=U同时有
\[
 \frac{u^2}{4(1+U^2/3)}\le E|A|\le u^2.
\]
因此 Palm 根落在至少四个奇源的同一分量中的概率至多
\[
 \frac83(1+U^2/3)\delta_Ru^2,
\]
其 du/u积分至多 (4/3)(1+U²/3)delta_R U²。这个分母下界以及积分零端点均已审查；仍没有实际正聚合下界。

OIA 作者为 current；root 是唯一完整非作者审者，全文重建366LF／OIA1–29及全部未编号论证，完整审稿204LF、来源账409LF、冻单85LF均已实际全文读回。非盲早期 synopsis、root 的旧 GFR 共同作者身份和作者在写 PGF 段落前读过 ZCC 主稿的方法接触均照实登记。作者随后全文读完审稿和元数据，以271LF接受及104LF独立冻单确认零修改。[完整审稿](../work/review-odd-incidence-aggregation-and-radial-response.md)保留此全部边界；审稿自身的两处冻结前记号修正与完整初稿也单独保留。

## 5. 哪个缺口缩小了，哪个仍未支付

若能在原模型的同一尺度尾上证明固定 U,c_*>0 满足
\[
 \int_0^U q_R(u)\,\frac{du}{u}\ge c_*,
\]
OIA 将立即给出
\[
 \delta_R\ge\frac{3(e^{c_*}-1)}{U^2}>0.
\]
当前没有这个实际下界。ROH 付出的总计数、确定区域 void 控制，OSG 的源点 Poisson 比较，以及两色交会都不能直接代替**同一实际单色分量**中的聚合。原连接条件核仍在。

同一 unit 的实际 batch98 GWT/SAG 已完整接入：[接收记录](../input/batch99-late-own98-intake.md)。GWT 的全实塌缩门槛2^(3/2)、SAG 在原 SQ 上的严格增益，以及任意有限全实响应上界所推出的正 Binder limsup都保留。它们仍需要实际均匀磁响应上界；SQ结论不能扩成全尾，limsup不能扩成liminf。

当前并行后继 EFN 有自己的完整独审与作者接受，root 尚未完整接收其证明链，故本批没有将其作为第四份已采用正文。其旧冻件不会被本报告修改。FIR的有限原响应余项、原 source/exterior 几何、native spin trial，以及固定尺度族与全部实尺度的衔接继续推进。

## 6. 平等来源、实际远端与保存边界

本批起始后到核对包括实际2468e906… 与1fb99908…：13个 unit 的完整子树身份逐一确定；变动子树完整获取，未变者仅在完全相同的 tree SHA 下复用。Root全文接收实际 own98 四份正文／审稿、报告与接续说明，五份长导航只新增当前段的完整阅读。其大历史归档按身份保存，未冒称全文重审；另一会话的 root/current_core/energy_bridge 身份与外部消息权限不转移。

后到 P333 SNC、RF/PRF、NWA、SRP、CET 报告，P334 weighted-first-hit 报告与P331 P53/P54报告扩展均按完整报告深度接收，未把其全部主审或祖先读数变为root新阅读。CET 后来已在同一 E_eta 上付出平方预答时钟的完成损失近似，保留其严格阶数与尺度范围；该近似中的实际 P-completed score 仍未估计。它们的同一 E_(1/2)、固定 H_A、proper-Q和原P完成记录分别记账，不从正密度推出任意序列交集。进一步后到变化由[实际清单](../input/batch99-intake-index.json)及执行回执记录。

本批六份 canonical数学正文／审稿逐字等于各自已冻结原件。作者／审者／准备／接受／采用的完整记录作为原UTF8保留；历史 pending不会回写。所有实际 own98 文件、其他 unit 和根指南均受保护。发布前再核对届时 main，使用非force expected-parent更新并逐件完整读回；该操作实际完成后才生成发布回执，本文不预报成功。

数学工作全为解析推导与完整审阅。执行代码只作文本／JSON／字节／hash／diff／路径／树／ref核对；数学程序、模拟、枚举、符号或形式化检查、收到的数学helper执行均为零。AGENTS.md 按实际原件只读，AGENTS2未读；本继续会话未发送Forum或其他对人外部消息。下一步继续估计原实际量，原非高斯共形标度极限问题保持 **OPEN**。
