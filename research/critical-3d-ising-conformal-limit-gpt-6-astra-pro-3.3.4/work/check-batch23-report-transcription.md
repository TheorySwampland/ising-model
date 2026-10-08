# Batch23 报告转述与边界核对

核对者：audit_response。2026-10-08 UTC。仅 scratch 整合记录；没有修改报告或仓库。本项是已经完整独审的 P／T 与报告之间的转述核对，以及 LC 作者侧的转述核对，**不增加任何数学独立审查票**。LC 的完整非作者审查仍是 audit_scale 已冻结的那一份。

## 1. 对象、角色与实际阅读

核对对象为本 unit 的 output/batch-23.md，绝对路径 /workspace/scratch/8e5a123ef71e/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/output/batch-23.md。最终绑定身份列于本文末节。

报告初稿的全部八节、表格、B23.1–16、筛查记录与发布边界已完整阅读；随后逐段读回 root 的修订，并再次完整阅读当时修订稿。没有把导航、摘要或 hash 检查写成主证明的重新独审。

P 和 T 的主稿及完整非作者审查由本核对者在上一任务中实际完成。它们的结果被采用，不在这里重新投票。LC stage1、保存范围补记与后冻结归属补记为本核对者作者文件；本次只能核对转述是否忠实，不能充当它们的独立审查。没有新读、采用尚未完成的历史 TV 下界或新 query policy。同行 IP 全文及其全部独审未在本次另行读审；报告中 N 的 Q 与 IP 的 K/m 区分，以已明示的两种法则作归一化核对，不扩大 IP 的证明采用范围。

本轮没有执行任何数学程序或重跑旧 checker。另做一次纯文件比较，确认以下 17 个整合副本与原冻结 scratch 字节完全相同：

- P 主稿、P 完整审查；
- T-v1、T-v2、T-v2 完整审查及独立 JSON 版本记录；
- logistic-special-source 目录原有的 11 个冻结文件，包括 stage1、两个补记、代码、结果、完整非作者审查、LD 主稿／review 和身份记录。

整合新增的 LC README 不在这 17 个原文件比较中。完整 manifest、25 项来源表、旧树 424 叶保护、远端 head 和即将发生的发布操作不是此次重新独立执行的对象。本记录不认证尚未发生的远端提交或完整回读。

## 2. 实际指出并已由 root 修正的转述问题

本次核对未修改作者 P／T／LC 主稿；发现的是新报告尚未冻结时的转述问题：

1. **B23.9 漏掉加号。**初稿中 \(t^{-2}\Delta_{xy}\) 与 \(t|W_{xy}|/N^2\) 之间没有加号，会将已证和式写坏。root 已恢复正确的
   \(C_\eta[t^{-2}\Delta_{xy}+t|W_{xy}|/N^2]\)。
2. **共同投影与目标混合矩不应称为等价。**初稿的“共同条件投影或等价的目标分解证书”可能误称 P6 和 P7 等价。已改成共同条件投影，或直接满足较弱的目标分解。共同投影推出两条混合矩；反向没有在主稿中证明。
3. **B23.15 两条上界的归属需要分开。**第一条 \(0\le b_\theta\le\theta\sqrt A\) 已由 peer336 LC23 用同一 FKG tail 给出；第二条是本 LC 的 Cauchy 推论，结合 \(Ed^2=\delta+\operatorname{Var}m\)。已拆开说明，不把整块都归为同行的 tail 证明。
4. **显式列出非负观测 strengths。**报告首次定义合法设计时已增加 \(u_i\ge0\)，与原归一化和单调统计相符。
5. **固定 anchor 阈值。**首次使用支付常数时已明确固定 \(0<\eta<1\)，使后文 \(O(\delta)\) 的常数依赖范围清楚。
6. **B23.10 的目标扇区进入公式。**前句命名 \(\mathcal C_k\)，内层求和改为 \((x,y)\in\mathcal C_k\)，使“每个 predictable sector”的文字与实际等式一致。
7. **非负 logistic strength。**本轮最后提醒首次引入通道时应保留 \(\theta\ge0\)：B23.15 的有符号上界并非对任意负强度成立。该条件在来源和表格中已有，报告现将其统一明确。

T 作者稿 v1→v2 的 \(L\ge0\) 是前一完整独审中提出的范围修订，本报告准确记载其来源。它不是本整合检查额外发现的新证明改动。已知版本记录链接的 .md→.json 装配替换也不计为本核对者新发现的问题。

## 3. P／T 数学转述和两种实际法则

B23.1 的 \(c=3-2\delta\)、\(m_{\rm resp}=2-2\delta+l\)、\(Q(E_{\rm sep})=m_{\rm resp}/c\) 与 \(P(E_{\rm sep})\le l\le\delta\) 对应 N 的原 pre-separation stopped law。Q 从初始 \(\chi_4/c\) 取四标记并改变第一色源，沿原 nominal policy 停在分离 answer 之前或正常停止。它不是支持在分离事件上的 \(Q_{\rm IP}=K/m_{\rm resp}\)。报告没有把未来事件条件化后的 kernel 当作 N 的原逐步 Bernoulli kernel。

B23.2–5 正确保留 canonical A,B 非负、P6/P7 的不同强度、两种 A/B source 分支及 A=B 的零成本边界。P 的系数确为
\[
 2t^{-2}\log(1/\eta).
\]
辅助增强仅作实际相关比值的证明，不重新取样 source 或 original NS history。长偶圈的 gamma 趋零而 zeta=t 是有限真实机制，报告没有将它当作完整 cubic critical prefix 的正频率。

B23.6–9 保留的是任意实际剩余源下的 determinant 恒等式：
\[
 D=(A^2-B^2)(h-\gamma g)+W,\quad
 r|q-p|=t|D|/N^2,\quad
 0\le\Lambda\le t^{-2}.
\]
双向 entropy secant 常数
\[
 C_\eta=\frac{\log(1/\lambda_\eta)}{1-\lambda_\eta},
 \qquad\lambda_\eta=\frac{t\eta}{1+t\eta}
\]
正确，不遗漏 \(q<p\) 分支。B23.8 不需 anchor；B23.9 的统一 KL 系数需要 base source odds 平衡。没有给 shifted-target odds 增加未证条件。\(L\ge0\)、zero mass、q 的端点、A/B 边界及 zero drop 的处理忠实。

有限四圈加叶例中 E 非零而 W=0，确实严格扩大 E=F=0 的代数投影扇区。但其实际 I、canonical I0 和 exact positive-excess 均为零。报告明确指出冗余来自 P 的一般 L1 连续性上界，而不把该例写成 P 精确 residual 的反例。也没有把零成本扇区的存在写成 positive information capture。

B23.10–13 取原 target prior 与 N 的 RN 密度，抵消的是初始 \(G_G(x,y)\)，留下实际 r 权重和原 \(\mu\) 占据平均。逐项检查的系数为：

| 对象 | 原普通损失项 | 原横向占据项 |
| --- | --- | --- |
| 强 source-odds KL | \(C_\eta l/(ct^2)\) | \(C_\eta E_\mu\sum 1_{\zeta\ge\eta}\mathcal A^\perp/(cV)\) |
| 无 anchor 的逐步 TV 和 | \(l/(ct^2)\) | \(E_\mu\sum\mathcal A^\perp/(cV)\) |

两行均保留 nonbridge 查询范围。这里 l 是 ordinary variance loss，不是 first-cut mass。报告没有把局部 TV 和等同于 completed-record TV，也没有采用未审完的 history lower theorem。横向占据平均允许无穷；fixed-source Tonelli 不需要有限平均 lifetime。总体 KL 的 extreme odds 和 H-family 初始矩范围仍单独保留。没有把 H 好尺度的正密度自动改成有界间隙或任意坏序列上的可用相交。

## 4. LC 作者侧转述核对

报告 B23.14–16 保持原 allocation \(\mu\)，没有换成 N 的 Q 或 marked-output \(\nu\)。合法设计仍是 \(M=D_u(G\circ G)D_u\preceq I\)、\(u\ge0\)、\(A>0\) 和非负 logistic 强度。条件均值 \(m_Y=1,d_Y=Yb_\theta\) 以及逐输出 covariance \(b_\theta^2-\delta\) 正确。

各子类的量词与冻结作者稿一致：

- 两个**观测**坐标的 subconvex response 展开允许 source 支持任意大，且支付每个 \(\theta\ge0\)。
- \(v(\delta+\operatorname{Var}m)\le9\delta\) 支付指定 \(\theta=1/3\)；\(\operatorname{Var}m\le8\delta\) 是 \(v\le1\) 下的充分条件，没有被声称对原临界宽源成立。
- 分量 trace 使用真正独立的物理连通分量以及 \(p_B^2\) 归一化；不能将一个连通有环模型随意划块。
- 每个独立分量仅一个非零 source 坐标时 m=1，允许任意有界 odd response。
- 改弱通道保留 trace 成本；没有把该改写说成改进了直接 \(\delta\ge A/\tau_*\) 的数值估计。

指定强度的 LD 下界是 \(b_{1/3}\ge(2/9)\sqrt A\)，所以 B23.16 的 \(4/81\) 正确。counterexample 必须通过 \(A>9\delta\)，但这一 gate 不充分。三观测坐标出现负 cubic Fourier 系数，也不构成实际 positive-covariance 反例。

peer 的两个**源**坐标或 dominant-source theorem 允许任意 bounded odd observer，与本包两个**观测**坐标的定理不同。其长 path nonlinear-bit 反例并没有检验或否定固定弱 aligned statistic。来源比较没有宣称全仓／全文献优先权。

末段的两个 dimer 数值只作法则区分：原 c-gain 为 1/5，marked B-gain 为 4/21，共同 δ=3/16。报告没有提前采用本核对者下一批树／森林定理。

## 5. 执行范围和原问题边界

原 LC screen 的执行记录保持一轮作者成功执行、无独立重跑、无 logistic expectation 求值。图数 17、source 数 70、观测集合 4,890、自旋 atoms 1,232 与保存结果一致。计数也可直接从已记录 fixtures 核对：
\[
 4890=15\cdot4\cdot63+4\cdot255+6\cdot15,\qquad
 1232=15\cdot64+256+16.
\]
所有 source-bearing 分量至多六点，原 operator 条件给每个 \(u_i^2\le1\)，故全部设计事先已有 \(A\le6\delta\)。零 gate-pass 不给未付区域的新证据。A=0 行仅是合法 gate 记录，不能定义归一化 T。这些限制在报告中完整保留。

audit_scale 的完整静态脚本／结果阅读有自己的冻结审查记录。本检查不把其阅读重称为新的程序运行；也不声称 root 逐项重算了全部结果。P／T 无数学程序，hash、copy 和 publication 身份检查不是数学 tests。

报告清楚区分本批实际辅助成果与尚缺的统一正非 Gaussian 幅度、固定纯幂振幅、全部实 mesh 唯一性和完整 Möbius 协变。没有将有限异模型族、local sector 或 source-constrained subclass 升为原 critical cubic 定理。发布段落仍为待执行要求，不预报提交成功。此次整合核对通过，但它既不是新的数学独审票，也不是远端发布回执。

## 6. 最终身份绑定

本文只绑定下列经过最终完整／修订读回的报告；如后续 report 正文再改，需另行记录修改范围和新身份，不得沿用此身份暗称已读。

- 文件：own/output/batch-23.md，绝对路径如 §1。
- 最终版本：17,820 bytes；244 LF；0 CR。
- Git blob：f1e5de1c15c5c1dc675913be73c615fea34b75f6。
- SHA256：cb86ce3c5a0be0c055180c8f83bef177a4b42821e07cab11999a2e116cbfbeb2。
- 阅读顺序：初稿全文；六处修订分别读回；17,802-byte 修订版再次全文；最终仅增加首次 channel 的 θ≥0 后，将该完整段落及 B23.15 再次读回，最后核文件身份。

