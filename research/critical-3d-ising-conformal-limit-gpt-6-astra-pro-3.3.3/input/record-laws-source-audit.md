# REC 采用审计：实际记录与原源先验

2026-10-08 UTC。Unit **Ising 3.3.3**。本批接续[确切题面](problem.md)，采用三份原 v1 及三份完整非作者审稿。正向新增输入是同 H/SQ 上的双向原 pair 先验换权；另外两稿给实际模型中有明确边界的条件障碍及失败路线诊断。原非高斯共形标度极限仍开放。

## 1. 对象、作者与独审

| 稿件 | 实际采用与完整非作者审查 | 作者侧贡献 |
|---|---|---|
| [PR：同 H/SQ 原 pair 双向换权](../work/source-pair-reweighting-on-h-scales.md) | [PR 完整审稿](../work/review-source-pair-reweighting-on-h-scales.md)，new_unit_intake，PASS | root 主推导；foundation_audit 先指出 forward common-kernel lifting |
| [AC：实际立方总记录容量障碍](../work/actual-cubic-allocation-capacity-obstruction.md) | [AC 完整审稿](../work/review-actual-cubic-allocation-capacity-obstruction.md)，transport_review，PASS | new_unit_intake 主推导；root 提供 cosh partition 稀有概率界 |
| [FA：保留避交费用的失败路线](../work/retained-avoidance-fee-attempt.md) | [FA 完整审稿](../work/review-retained-avoidance-fee-attempt.md)，transport_review，PASS | foundation_audit 主推导；new_unit_intake 提供 Jensen 加强；root 提供原律问题与旧标量对齐 |

三稿均无必改项，正文采用字节完全等于相应完整审稿绑定的 v1。冻结稿中的 pending-review 历史状态没有改写。三项审查来自两位不同审查者；当前 root 对三稿都有作者侧角色，全文采用读取不增加独审票。前置去重没有为 PR 提供候选推导，审查 PR v1 后发生的另一后继稿作者工作也不追溯更改该独审的角色。

当前 root 全文读三稿与三份完整审稿；AC 审稿一次合并输出的前部被截断，随后单独重读 raw LF 1–68 补齐。FA、PR 审稿的全体数学与范围正文完整显示。完整冻结对象、原代码和阅读 ledger 按[数据包说明](record-laws/README.md)保存。

## 2. PR 的实际正向输入

原完整 Gaussian 源下
\[
\pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R,\quad
\rho_R(a)=w_R(a)F_R(a)/V_R,\quad
\nu_R=\rho_R\otimes\rho_R.
\]
P25 已证明 \(t_R=d\nu_R/d\pi_R\) 的所有固定有限阶矩，并给原格点的全空间尺度相关指数下包络。PR7 由该下包络得到 \(F_R(a)\ge c\lambda_R e^{-C|a|_1/R}\)，再用同一个 H 包络和 Gaussian 尾证明反向密度
\[
r_R=d\pi_R/d\nu_R,\qquad
\sup_{R\in\mathcal H}E_{\nu_R}r_R^q<\infty
\quad(1\le q<2).
\]
在 \(q=2\) 处，本稿只给 \(C[1+\log(2+R)]\) 上界，既未证明实际发散，也未证明该范围最优。所有有序及重复 marks 保留，所有尺度都来自原有同一 H/SQ 接口。

若给定每个物理 pair 后使用完全相同的 conditional-current kernel，完整 marked record 的 RN 密度仍恰为初始 \(t_R,r_R\)。Hölder 因而控制任意完整 record 事件和 \(0\le U\le1\)：
\[
\widetilde EU\le C_p(EU)^{1-1/p},\qquad
EU\le C_q(\widetilde EU)^{1-1/q}.
\]
隐藏 marks 后两个方向各在正确 law 下取 conditional expectation，矩界通过 Jensen 保留。固定有限多个 pair 也成立，常数可依赖 pair 数量。

这支付两种相同 kernel 实验之间的趋零与固定正均值传递。它没有改变 capacity 中的原 \(G,F,V\)，没有保留线性 \(O(\delta_R)\) 速率，没有比较不同 pairing 的 sourced-current kernel，也没有支付额外的 late response 密度。P25 的已证输入完整归属该 peer；PR 的新反向估计和 lifting 应用限于这里。

## 3. AC 的原模型与罕见概率

在原实际临界自由态、所有实 \(R\ge1\) 及完整 Gaussian 源上，选择覆盖 \(K_R=[-\lfloor R\rfloor,\lfloor R\rfloor]^3\) 的物理 Hamiltonian 路径。指定总 counts 在路径上为二，或在第一边为一、其余为二，并令其余内部及 crossing counts 为零。所有立方交互仍存在；只有稀有 current 记录的 counts 被指定。

在前一记录中，所有可行 marks 为 \(a=b\in K_R\)，条件权重为 \(w_a^2/\sum_{K_R}w^2\)；后一记录中为第一边的两种有序方向。原 source contraction 消去 \(G_{ab}\) 的 sourced normalization。CI18–20 的实际 binomial allocation 给各允许根 \(E|T|<3\)，而 \(C=K_R\)。原 G/F 正容量满足
\[
\operatorname{Cap}_R^F(C)\ge c_0,\qquad
E[\operatorname{Cap}_R^F(T)\mid\mathcal E_R^s]
\le3\lambda_R^2/V_R\le C/R.
\]
完整 feasible marks 已在这同一 fiber 内求和。

整数 current partition 给记录的准确原概率；P25／FE 的有限孔洞机制保留每个固定 R 的严格正概率。保持路径 even counts 又给
\[
Z_{K_R}\ge(\cosh J)^{|K_R|-1},\qquad
P(\mathcal E_R^s)\le C_J e^{-c_JR^3}.
\]
因此 AC 否定统一逐记录容量比较，但这些事件对任何有界原平均的贡献仍极小。原均值容量比较 AC21 未证、未被反驳。路径核、树的 nonlinear predictor 等式、四个宏观分离 marks 均未代入该结论。

CI 的分配机制、unit 2 的固定-total／固定-sector 四流障碍，以及 P25 changed-four-source 正圆柱方法各归其已有范围。AC 的不同增量是实际 two-source current、实际完整 cubic G/F 容量、完整可行源 contraction 与明确原概率成对出现。

## 4. FA 的两个精确失败步骤

令 T 是第一 sourced current 的完整正分量，\(D=G\setminus T\)，\(F_D\) 在 T 上延零。固定原边缘 \(\rho(u)=w_uF_u/V\) 与记录独立地探测时，逐记录有
\[
\sum_u\rho(u)(1-F_D(u)/F_u)=1-V_D/V.
\]
旧 PT 与 ZA 给右端均值不超过 \(2\delta-\delta^2\)。Jensen 得
\[
E\sum_u\rho(u)(F_D(u)/F_u)^2\ge(1-\delta)^4.
\]
这不能换成记录自己的 generating mark；后者就在 T 上，\(F_D(a)=0\)。结论保留零 deleted variance、零源权重与固定可和源极限。

如果再在 ZA 的 unclipped crossing count 中丢弃 target avoidance、用 \(F_D\le F\) 并把 T visits 放大为 full C visits，则得到正上界中的确定性量
\[
\mathfrak D_R(M)=V^{-2}
\sum_{u\in Q_{MR},\,y}F_u^2F_y^2G(u-y)^2.
\]
原 Gaussian 尾及 Cauchy 在一个固定大盒给 \(\mathfrak D_R(M)\ge c\lambda_R^4/R^6\)，同一已采用 SQ 上因此不趋零。这个事实只否定所述 upper proxy 的消失；真实 count、clipped budget、保留 \(\pi_{w,T}\) 的更强量和真实费用都可能更小。

SC/CP 与 ZA 的旧标量关系 \(A-\delta=\varepsilon_{\rm ZA}+(\theta_T-\delta)\)、\(0\le\theta_T-\delta\le\delta-\delta^2\) 沿用 CAP 的接入，不作为 FA 新定理，也不识别不同逐记录事件。

## 5. 代码、来源与发布边界

AC 作者 checker 在完整 2×2×2 cyclic cube、三种有理 \(e^J\) 与两种有限 Gaussian restriction 上计算精确 Fraction spin law 和正容量，覆盖六个 graph/source fixture。216 次容量优化、6912 次 marked-component 计算、486 个 tail 检查、12 个 partition 比较及原 counts 由代码和冻结报告逐项记录。作者运行两次，第二次补充计数 metadata；独审在独立目录只重放一次，生成 6614 字节报告与作者冻结报告完整相同。这是相同代码的独立执行，没有被记为另一独立实现。

FA 与 PR 各自采用的证明／审查任务没有数学数值或符号程序执行。身份检查和迁移不计数学测试，root 没有为了发布另跑这些数学程序。未采用的后续探索不属于三稿的这些执行计数。

新增 [P25 接入](peer331-p25-intake/README.md)全文读取三主稿和一份覆盖三稿的完整独审，采用初始全 Gaussian 矩、带显式 \(\lambda/R^2\to0\) 前提的有限终端局部化，以及严格界定的终端信息／containment 障碍。[FK 信息接入](peer336-fk-information-intake/README.md)全文读 FI 主稿和独审；其绝对上界 \(\operatorname{Var}\rho\le1-\delta\) 没有支付小缺陷 common allocation variance。两项都不增加本批独审票。原祖先和外部文献的未重新全文阅读部分明确保留。

本批同时保存 [CAP 的实际87件完整回读](continuation-cap-publication-readback.json)。初次准备基底为 main 6e676e9385cdc5ba0a14698efe336568d360dde1，完整树35b01fb3cfd321a4947c72a3222dea071b28dcb6；当时相对CAP的86件变更均在其他unit，本unit入口仍精确为CAP版本。

2026-10-08 21:16 UTC 的再次只读核对发现本 unit 第91批已于21:14:53发布为 d9e22797bd21cd536d18bb0bf04b99bca742ecf4，完整树5e177b531388286541010dc352cb8ef586ec7f17，共5615个条目。相对CAP共有174件叶对象变更，其中本unit的13件为10个新文件及三个导航纯增加；没有删除。最终 REC 准备改用第91批导航的精确完整字节作三处可逆插入，不把旧后台视为已经停止。RLS、PMF、原FK接入、全部原metadata和第90批回执均按远端原树完整保留；本段核对范围是实际commit、完整tree与新导航内容，对第91批证明不增加全文独审票。进一步的完整数学接入单独记录。

发布前仍需再次核对actual main，并只向本unit增加文件及对三个入口作可逆插入；任何并发advance都须保留。成功commit/tree及全文件回读只在实际完成后另记，本文不预填未来成功。

当前仍须支付原 source-average 中 source-pairing kernel 的比较或另一真实容量／费用估计，进而取得固定正非高斯幅度。固定纯幂振幅、全实网格唯一极限、全部混合矩、OS 与完整 Möbius 协变也仍分别开放。
