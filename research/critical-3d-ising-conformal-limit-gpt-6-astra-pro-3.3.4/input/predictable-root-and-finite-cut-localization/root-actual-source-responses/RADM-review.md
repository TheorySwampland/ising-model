# RADM-v1 完整独立非作者审查：原始 P 根时钟与 attachment 密度分数次矩

Unit：Ising 3.3.4。审者：/root/explore_activation。解析审查实际完成于 **2026-10-12 07:33:46 UTC**。**结论：PASS，严格限于下述精确冻结稿、采用的来源合同和明示范围。** Mandatory、optional、未决 blocker、此次审查引起的作者修补均为 0。本件是一张 RADM-v1 完整非作者审查票；新增祖先票为 0。它不是对所有祖先重新独审，也不认证后续出版、主线程接收或远端状态。原始三维非高斯共形标度极限问题保持 **OPEN**。

我核对了全部 RAD1–31、全部未编号证明与范围段落、完整作者来源账和 freeze。被接受的新增桥梁是：先把实际 attachment 密度的分数次幂化成合法粗信息费用，再把剩余原损失占用由**同一原始样本**的根时钟支配。由此得到
\[
 E_P j_F^q\le\Delta^{q-1}
 E_P[Z_0\xi^{q-1}W_K(f)^{q-1}]
 \le\Delta^{q-1}E_P[\xi^qW_K(f)^{q-1}],
 \quad 1<q\le2,\quad F_k^q\le f(z_k)^{q-1}.
\]
在 OPRM 的同一严格记录尺度族 \(E_{5/4}\) 上，既有原始 \(P\) 根矩和初始矩使这个接口给出
\[
 \|j_F\|_{3/2}\le
 \Delta^{1/3}C_\xi^{3/5}C_K^{1/18}\lambda_R^{1/3},
 \qquad F_k\le w_R(z_k)^{1/3},
\]
以及 \(H\lambda_R\) 阈值上的实际选中质量尾界。完整空间的原点逃逸、\(\lambda_R P_R(\mathsf H_L)\) 的衰减率、正 native 响应和原始极限结论不在这个 PASS 内。[RADM RAD12、24、26、29–31]

## 1. 精确主体、本人角色与真实审查历程

作者目录为 /workspace/scratch/8e5a123ef71e/resumption-20261012/occupation/post-oprm-attachment-density/。以下三件全部逐字节匹配主线程发送的五项身份；我在本审查新目录 received/ 保留了完全相同的副本。

| 冻结作者对象 | Bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| original-p-root-clock-and-attachment-density-moments.md | 23288 / 308 / 0 | b7aa77e26e44c34eded36427c005723c75c4e931 | 047c0d420f865495ad5214dca4aff29dc4cc859f060a3630939a3d18f5829c97 |
| original-p-root-clock-and-attachment-density-moments-source-ledger.json | 67427 / 1309 / 0 | 30b650e3443d4781702be4802c5e2113e1f7f608 | b8c6a0153ea29601a7cb341a6267c63901052931626b236c184f8e132c530904 |
| freeze.json | 11199 / 209 / 0 | e8ce13721ca93b101458fcdf65db3c44427d0374 | bce40d91e24abd2e69cfcd23ff4f394611ac4f207778af967c2e593bc9fd882b |

RADM 唯一新作者是 /root/explore_occupation。作者账披露 root 只提出这项后置问题并收到状态，没有形成 RAD13–17 或修补新证明；root 对 AGO、AD2、OPRM 的旧贡献仍归那些对象。本人在 **07:22:35 UTC 第一次访问 RADM 文件之前**先调用实际时钟。当时此前没有读取过 RADM 正文、收到过 RADM 推导或给作者发送过该候选的证明、修改建议。此次审查没有向作者提供修补，也没有参与形成新版本。这是非贡献者审查，不是对共同研究背景毫无知识的盲审。

我的旧角色明确保留：MWA 作者，ICT 和 RGT 共同作者，RRC 作者，以及 AGO 的完整独立非作者审者；另外做过来源摄取和作者接收。那些角色不增加 RADM 票数，也不使我成为 RADM 作者。我不能为自己的 MWA、ICT、RGT、RRC 增加独立票。此次新读取 OPRM 的完整正文和完整审稿，并不继承 OPRM 审者的更深祖先读域或增加 OPRM 票。RGT、RRC 均未被作为 RADM 数学前提；新 PRT／root-moment-response-synthesis 候选及审稿没有访问。

| 实际观察时间（2026-10-12 UTC） | 已完成动作；不预记随后动作 |
|---|---|
| 07:22:35 | 首次 RADM 文件访问之前的单独时钟；已确认本人非形成者角色。 |
| 07:23:16.987910 | 三件作者对象接收、副本与五项身份核同。 |
| 至 07:23:25 | 主文 308 LF 和作者 freeze 209 LF 全读。 |
| 至 07:24:20 | 作者来源账 1–430、431–850、851–1309 全读；三件共 1826 LF，无未恢复缺口。 |
| 07:24:59.599071 | 14 件源的原件／作者副本／审者副本身份一致；28 件作者旧件及历史辅助件仅做元数据 guard。 |
| 至 07:25:40 | 此前未全读的 OPRM main 372 LF 和完整 review 211 LF 在本审查中全读。 |
| 至 07:25:59 | JH 147 LF 和 EL 168 LF 作者检查点全读；两者仍是零独审票的来源诊断。 |
| 07:29:36–07:32:24 | 核对本人旧读域记录，完整重读 AGO main、LC main/review、AEV main/review、AD2 main，另重读 ICT、本人旧 AGO review 及 P57 的指定论证范围。 |
| 07:33:33 | P57 main/review 与本人旧完整审查账的五项身份核同并保存相同副本。 |
| 07:33:46 | 全部论证与范围解析检查结束，形成这里的严格范围 PASS；最终文字自读与字节 freeze 另记。 |

作者冻时 07:05:54.680206、作者全 freeze 自读／guards 至 07:06:25，以及其更早源读取和元数据恢复时钟，是**本次完整读到的作者历史声明**，不是我旁观其执行的工具证据。此次审查的观察与这些声明在完整来源账内分开。作者 freeze 中仍保留 pending-review；我不修改这类历史文字。

## 2. RAD1–6：原概率、存活密度与截断损失严格分开

RAD1 的 \(w,\lambda,V\) 是原完整 Gaussian 量，固定实 \(R\ge1\) 时 Gaussian 可求和且 \(V>0\)。RAD2 恰为两份相同有序 pair prior 的乘积，以及给定生成标记后的 \((a\triangle b,\varnothing)\) 两流原概率。目标 \(x,y\) 是独立抽出的**一对**标记，不能把两坐标各自独立化，也没有成为原电流的新源。重合物理槽保留，只有边界作 XOR。[AGO1–2；AD2 §1；LC1–3；OPRM1–3]

RAD3 的 \(K=K_a\cup K_b\) 是完整正整数支撑的原根并集，包含正偶数边和根单点；共享分量只计一次。固定 \(R\) 下 \(W_K(w)\le\sum_z w_z<\infty\)，无须用无权分量有限性。新的时钟证明不使用 \(K_a=K_b\)，也没有把 proper-\(Q\) 根换成原 \(P\) 根。随后原命中概率上界仍采用 AGO／P57 明示的原构造范围，并没有撤去该上游范围。[AGO22–23；LC12；OPRM2–8]

RAD4 现在只使用两个分别有来源的事实：
\[
 L_k\le1_A\xi,\qquad
 \sum h_k^+\le\sum h_k\le Z_0=1_A\min(\xi,\Lambda)\le\xi.
\]
LC4 的存活密度从 \(1_A\xi\) 开始并逐步乘不超过一的原共同核因子；其密度支配在停止后必须写 \(\mathcal R_{k\wedge\nu}\)。AGO3／AEV3 提供这里已经存在的实际截断损失预算。由一个损失总额上界不能推出 \(L_0=Z_0\) 或 \(L_k\le Z_0\)，最终 RADM 已明确不作这一步。本审查也没有重新发明原截断过程；它在上述既有 cap 合同内逐个处理每个 admitted finite cap。[LC4–5及完整 continuing review §1、3；AGO3；AEV3及完整 review §2–3]

所有费用保留 \(h_k^+=1_{\mathscr I_+}1_{k<\nu}(L_k-L_{k+1})\)。原目标分离答案不曝光；导致以后退出的已允许答案按原停止顺序保留。非费用节点可以有正的原 \(h_k\)，只是 \(h_k^+=0\)。强制非分离答案可增加时钟但没有费用损失。若 \(a=b\)，原名义查询为空；若 \(x=y\)，源转换为空、原 mismatch 费用为零；其他重合按同一可行源合同处理。[LC §5；AGO3、§9；AEV2–6]

RAD5–6 的 \(a=m\omega/\varpi\) 保留原 test／attachment normalizer，\(\rho=(1-r)\omega/\varpi\in[0,1]\)。\(\mathfrak t=P_D^C(\mathcal B^+\cap T_L\mid n_1)\) 只是在原物理剩余第一流上求辅助测试概率；辅助源 \(C\) 没有替换实际第二流。实际 completion density \(j_F=\sum h^+a\mathfrak tF\) 已把唯一一个 \(m\) 放在 \(a\) 内。原 \(P\) 的 heavy 混合、第二答案混合、所有已查询整数大小和两份源 prior 原样恢复，不能再插一次 \(p_\eta\)、\(m\) 或损失。[AGO4、7–8、24；AD2.1–3；P57 PJP3–7]

允许的 \(F_k\in[0,1]\) 可依赖原未读电流和以后的 ordinary completion，但必须在后加 physical coloring／noise 之前可测。它不需要可预测。\(E_Pj_F=\mathcal C(F)\le3\) 来自精确原费用恢复，不是重新挑选一个倾斜概率。所有 source-null、\(\varpi=0\) 和排除分支先按原合同置零再作除法；在正支撑分支的分母为正。[AD2 §1；AGO24；PJP5–7]

## 3. RAD7–10：条件投影与同一样本查询原点

RAD7 的抵消是逐样本的：
\[
 h_k^+a_k=1_{\mathscr I_+}1_{\rm heavy}
 L_kq_{{\rm op},k}m_k\rho_k\le L_k\le\xi.
\]
它只抵消一个 \(1-r\)，没有断言 \(a_k\le1\) 或 \(a_k\mathfrak t_k\le1\)。此处尚未把 heavy 事件替成概率；原恢复已经在之后的 \(P\) 积分内包含其概率。[AGO8；AEV3]

RAD8–9 使用准确的 \(\mathcal G^{2,q1}\)：完整实际第二流，所有已查询第一流大小，包括本次边；不包含未读第一流。给定实际合法历史及 heavy 第一答案，未读第一流是相同的 \(\alpha=P_D^A\)，独立于保留真实第二源／第二答案／全部已读大小的另一因子。因此允许把 \(\omega\mathfrak t/\varpi\) 一起平均为 \(\bar d_C\le1\)。不能把未平均的 \(d_C\) 当作不超过一。[AEV4–6及完整 review §3；AGO4–5；PJP4–10]

对任意非负粗可测 \(\phi_k\)，先使用 \(\min(n,\phi_k)\)，对有限界必要时按常数缩放，再用非负单调收敛得到 RAD9 的扩展形式。\(Z_0\) 是初始标记可测，\(a_k,z_k\) 是原已确定历史系数，所以 RAD14 实际使用的乘积符合条件。每个 \(k\) 和 supported history 上分别作条件积分，再由 Tonelli 恢复所有历史、标记和指标；不需要把这些不同粗场宣称为一个过滤。未读第一流的未来事件不能固定在这个投影里。[AGO5、11；AEV6、11]

RAD10 则完全是原样本上的确定性图事实。旧查询中至少一色为奇的边形成从物理 \(a,b\) 出发的根连通历史；非初始名义源必触及这样的旧奇边。一个查询原点在其答案尚未读取、包括将答双零时，已经在这个根历史里。正答案把新边附着在原根历史，不创造无根的 vacuum restart。恢复正第一流已读边及完整实际第二流后，这个历史是同一 \(n_1+n_2\) 正支撑的子图。所以每个 \(z_k\in K\)。[AGO23 的完整证明；LC12及完整 review §5]

每条物理边最多查询一次，每个格点度数为六；因此每点最多成为六次查询原点，给出
\[
 \sum_{k<\nu\wedge N}f(z_k)\le6\sum_{z\in K}f(z)
\]
对任意非负确定 \(f\) 成立，且一个共享根分量无须双计。再将 RAD7 逐项相乘即得 RAD10 第二行。此步骤不是概率换法；LC 在 proper-\(Q\) 下使用过同一确定性机制，不意味着 RADM 取用了其 proper-\(Q\) 根矩。这里没有把完整根事件曝光给停止算法，也没有依靠某个无权平均寿命有限。

## 4. RAD11–17：分数次幂证明逐步核对

在有限指标集上取 \(\gamma_k=h_k^+\mathfrak t_k\)。若 \(\sum\gamma=0\)，则 \(j_{F,N}=0\)；否则由权重 \(\gamma/\sum\gamma\) 的凸性，
\[
 j_{F,N}^{\,q}
 \le(\sum\gamma)^{q-1}\sum\gamma_k a_k^qF_k^q
 \le Z_0^{q-1}\sum h_k^+a_k^q\mathfrak t_k f(z_k)^{q-1}.
\]
这正是 RAD13。\(F_k^q\le f(z_k)^{q-1}\) 在此逐样本使用，允许 \(F\) 依赖整个原完成；不需要 \(F\) 可预测。关键是仍然保留 \(\mathfrak t_k\)，否则下一步不再是同一个物理费用。[RADM RAD11、13]

取期望后的量恰为 RAD14 的 \(\mathcal C\bigl(1_{k<N}Z_0^{q-1}a_k^{q-1}f(z_k)^{q-1}\bigr)\)。原密度贡献一个 allocation，额外 score 贡献 \(q-1\) 个幂，所以投影前总共是 \(m^q\)，不是错算成 \(m^{q+1}\) 或省成一个 \(m\)。用上一节已经核同的粗投影及非负截断得到
\[
 E_P\!\left[Z_0^{q-1}\sum h_k^+(a_kf(z_k))^{q-1}\right].
\]
其中剩余 \(m\bar d_C\le1\) 才在投影之后被上界掉。没有把 \(K\)、命中事件或未来 \(F\) 当作此时的粗系数。[RADM RAD14–15；AGO5、11]

令 \(H_N=\sum h_k^+\)。当 \(1<q<2\) 时，对指数 \(q-1\in(0,1)\) 的有限权重凹性给出
\[
 \sum h_k^+(a_kf(z_k))^{q-1}
 \le H_N^{\,2-q}\left(\sum h_k^+a_kf(z_k)\right)^{q-1}.
\]
当 \(H_N=0\) 单独处理零和；当 \(q=2\) 这是无 \(H_N\) 因子的恒等式，不评估 \(0^0\)。由 \(H_N\le Z_0\)，有 \(Z_0^{q-1}H_N^{2-q}\le Z_0\)。此时才能使用已恢复到原 \(P\) 的逐样本 RAD10：
\[
 Z_0\left(\sum h_k^+a_kf(z_k)\right)^{q-1}
 \le Z_0\xi^{q-1}Q_{f,N}^{q-1}
 \le\Delta^{q-1}Z_0\xi^{q-1}W_K(f)^{q-1}.
\]
这是 RAD16–17 的确切顺序。若错误沿用未冻结草稿的 \(L_k\le Z_0\)，会得到不同中间成本；最终证明用的是有来源的 \(L_k\le\xi\)，因此正确成本为 \(Z_0\xi^{q-1}\)，再以 \(Z_0\le\xi\) 上界。[RADM RAD4、7、10、16–17]

最后 \(j_{F,N}\uparrow j_F\)，所有被使用的费用、和与积分非负，所以单调收敛给出 RAD12，无须有限平均查询数、独立 query 项、任何新的可选停止 UI 或先验有限高矩。在 \(Z_0=0\) 上所有 \(h^+\) 为零，约定 \(Z_0\) 乘扩展量为零，与原零密度一致。一般 \(W_K(f)\) 或右端可以无穷；声明有限右端才证明 \(L^q\) 成立。Gaussian 应用在固定 \(R\) 下的根质量本身有限。RADM 没有以 bare local TV 通过一个非局部根事件；这些比较直接在既有临界完整样本上进行。

以上核对涵盖全部七个新证明显示式 RAD11–17 和其零分支、可测性、截断与极限说明。我没有找到需要作者补写或修改的步骤。

## 5. RAD18–24：真正同法的矩、固定指数与 cap 量词

取 \(f=w\)，\(\alpha=1-1/q\)，则 \(F\le w^\alpha\) 足够；当 \(q\le2\) 时 \(\alpha\le1/2\)，且 \(0<w\le1\)，所以旧 \(F\le\sqrt w\) 也确实被包含。\(W_K(w)=\lambda_R Z_K\) 提取出 \(\lambda_R^{q-1}\)，这就是 RAD18 的幂；根质量没有被暗中视为无权或均匀有界。[RADM RAD18]

OPRM 的完整正文和完整独立审稿在本次审查中新全读并按五项身份核同。其根矩使用原 \(\pi(a,b)\pi(x,y)P^{a\triangle b,\varnothing}\)；原第一 pair 分母通过无除法 switching 后的生成源求和消去，第二 pair 仍是质量一的独立标记。其高矩证明由固定源／有限路径 witness、外体积极限和固定 \(R\) 的 Gaussian 源恢复组成；不是 proper-\(Q\) 根矩直接换法。其原初始 \(\xi\) 矩是标记矩，在附加质量一的原电流核后仍为同一矩。这些是本稿真正需要的同法合同。[OPRM1–8、9–27、28–32及完整 review]

RAD19 的 \(\Xi(R)=\sum e^{-|z|^2/(4R^2)}G_{0z}\)、严格 record、\(j\ge1\)、与历史 \(0\le i<j\) 比较，以及半开 \([2^j,2^{j+1})\) 区间均与 OPRM/GRC 相符。这里 \(\Xi\) 的 Gaussian 宽度和 \(\lambda_R\) 的原定义不同，稿件保留了这一区别；没有把两者当相等。源合同在这个同一 \(E_\eta\) 给出固定 \(s,r\) 的范围
\[
 1<s<3/(3-\eta),\qquad
 1\le r<2+2\eta/(3-2\eta),\qquad0<\eta<3/2.
\]
对 \(\xi^q Z_K^{q-1}\) 用同一概率下的 Hölder；两个 reciprocal exponents 是 \(q/s\) 和 \((q-1)/r\)，其和至多一，余量由常数一补齐。这给出 RAD20–21，无独立性要求。整理得到 \(q(s+r)\le s(r+1)\)，所以正文等价条件正确。所有输入端点严格，所有参数在 \(R\) 变化前固定。[OPRM28–32；RADM RAD19–21]

具体取 \(\eta=5/4,s=5/3,r=6,q=3/2\) 时，\(s<12/7\)、\(r<7\)，且 \(q/s+(q-1)/r=9/10+1/12=59/60<1\)。我同时核了 OPRM 用于该六阶根矩的固定 \(n=27\)：其平方尾指数 \(125/31>4\)，足以积分到第六矩，且不使用尾端点。该 record family 的下 logarithmic density 为至少 \((4/3-5/4)/(3-5/4)=1/21\)。这些根／初始矩和尺度存在性归 OPRM/GRC，不是 RADM 新证明。[OPRM28–32及完整 review；RADM RAD22–23]

将 \(M=C_\xi^{9/10}C_K^{1/12}\) 代入 RAD18，\(q-1=1/2\)，再取 \(2/3\) 次方，得到 RAD24 的
\[
 E j_F^{3/2}\le\sqrt{\Delta\lambda_R}M,\qquad
 \|j_F\|_{3/2}\le\Delta^{1/3}C_\xi^{3/5}C_K^{1/18}\lambda_R^{1/3}.
\]
每个常数指数、\(\lambda\) 指数均一致。这对**每一个已经允许的有限 cap 构造**统一，因为最后只用了 \(Z_0\le\xi\)，且这些矩是同一原完整 \(P\) 的矩，与 cap 无关。它没有构造 \(\Lambda=\infty\) 的过程，没有交换 cap 与 \(\nu\) 的极限；也没有把 \(E_\eta\) 上的界升级到全部实尺度或与任意 deficit-collapse 家族的交集。[RADM RAD18–24]

概率为一的后加物理 kernel 保留 pre-color 边缘及其 \(L^q\) 范数，正是旧 AD2 的接口，不产生新的密度因子。RAD12 在 \(q=2\) 的扩展不等式是合法的，但现有初始矩上端小于二，无法为其联合成本提供这里所称的统一界。AD2 的有限-cap \(L^2\) 是另一条已付合同，不被否认；RADM 也没有证明 \(q>2\) 或固定常数的未缩放 \(L^q\) 界。

## 6. RAD25–29：实际密度尾、命中支撑与空间限制

在 \(\{j_F>B\}\) 上 \(j_F\le B^{1-q}j_F^q\)，所以 RAD25 恰给
\[
 E_P[j_F1_{j_F>B}]
 \le\Delta^{q-1}M_q(R)(\lambda_R/B)^{q-1}.
\]
在 \(E_{5/4}\) 令 \(B=H\lambda_R\)，便是 RAD26 的 \(\sqrt\Delta M H^{-1/2}\)。这是选中质量尾，允许同一类内的 \(R\)、有限 cap 和原完成 score 变化。对小的 \(H>0\) 该上界可能粗于总质量三，但仍正确。它不声称固定 \(B\) 后对所有 \(R\) 的未缩放 \(j_F\) 一致可积，也不是把它改成他源的固定有界选择密度。

RAD27 的支撑在同一样本上成立：每个实际 post-heavy 第一源的顶点通过旧根历史，必要时加上本次真实正奇边，连接到原根；测试命中需要从该源沿同一未读物理第一流到原目标球的有限路径。因此原 \(K\) 没有命中时，所有辅助测试填充的 \(\mathfrak t\) 都为零。这里不把辅助测试 union 当作原 \(K\)，也不需要更强的 old-source persistence 结论代替 post-source 证明。[AGO23及本人旧完整 review §6；PJP5]

由此 \(j_F=0\) 于 \(\mathsf H_L^c\)，而 AGO26／AEV10 已给
\[
 P_R(\mathsf H_L)\le\min\{1,16(2L+3)^3\delta_R\},
\]
其中 \(L\) 是原非负整数 target 半径，\(\delta_R\) 是原第四矩 deficit。最后在已完成的原 \(P\) 积分中对 \(j_F1_{\mathsf H_L}\) 作事件 Hölder，得到 RAD28 的命中幂 \(\alpha=1-1/q\)。没有把这个未读第一流相关的根事件传进 RAD9，也没有让它通过 proper-\(Q\) 密度换法。

对于 \(|z_k|_2\le uR\) 的局部 score，取 \(f=e^{u^2/2}w\)，在该区域有 \(f\ge1\)，在区域外 \(F=0\)，所以 RAD11 在整个样本上成立。根质量恰多出 \(e^{u^2/2}\)，经 \(q=3/2\) 的 \(1/3\) 次幂得到 RAD29。任意另加的原 completed restriction 仍可放在 \(F\in[0,1]\) 中。\(u_R,L_R\) 如随尺度增长，显示的指数和命中成本必须原样保留；充分条件是所述 \(e^{u_R^2/2}\lambda_R b_R(L_R)\to0\)，正文没有证明它。只知道未定速率的 \(\delta_R\to0\) 不能删去增长的 \(\lambda_R\) 与空间成本。

费用比较的方向也正确：\(d_E\le d_C\) 支付最终 bounded excess score；connected 费用只在最终 bounded restriction 上应用一次旧 \(\mathcal K(F)\le\mathcal C(F)+t^{-2}\ell_R\)。没有把普通损失比较用于 RAD14 的无界 score，没有为每个细分区域重复收普通项，也没有给独立定义的 connected／excess density 宣称同样高矩。若把 \(j_F\) 归一化，必须除以真实正质量 \(\mathcal C(F)\)；零质量使 \(j_F=0\) 几乎处处，不能创建一个归一化概率。[AGO §6；PJP21；AD2 §3]

## 7. RAD30–31、既有成果比较及全部剩余边界

我重新核了 ICT27–34 在相同原概率和例如 \(F\le\sqrt w\) 时的旧范围。其 \(q_s=2s/(s+1)\) 随 \(s<3/(3-\eta)\) 给 \(q<6/(6-\eta)\)；\(\eta=5/4\) 时严格小于 \(24/19\)，Gaussian 成本是 \(\sqrt\lambda\)。RADM 不重称这个旧 cap removal 和初始尾界为新增。只用原二阶根输入，RADM 的 Hölder 条件变为 \(q\le3s/(s+2)\)，所以 \(q<9/(9-2\eta)\)，在 \(\eta=5/4\) 为 \(q<18/13\)，并对全部 \(\eta<3/2\) 严格小于 \(3/2\)。因此这里显示的 \(q=3/2\) 确实需要超出旧二阶的根矩。这只是对已核来源合同的比较，不是全库优先权或真密度不可能有更高矩的断言。[ICT27–34；OPRM8、28–32；RADM §6]

为核 RAD30 的分母，我另取回本人过去已完整读过、五项身份相同的 P57 主文和完整审稿，重读 PJP4–6 的直接定义。PJP5 明确给
\[
 \varpi=P_D^{A,C}(\mathcal B^+),\qquad
 E_\alpha\mathfrak t=\varpi f_\lambda,\quad0\le f_\lambda\le1.
\]
在同一原 pre-answer prefix 和 heavy 第一答案条件下，实际完成核的第一因子就是 \(\alpha\)，且它对两种实际第二答案相同。因此 RAD30 的 \(\theta=E_P[\mathfrak t\mid\mathcal F_k^T,{\rm heavy}]/\varpi\) 在正分母上属于 \([0,1]\)，在零分母上沿用零约定。这个结论由直接源的测试包含关系支付；我没有把无独审的 JH 检查点本身当成一个新已审定理。[PJP4–6及完整 review §3；AEV15及完整 review §6]

由 \(\mathcal C(aw)=E_P\sum h^+a^2\mathfrak t\,w\)，先积分实际 heavy completion，再乘它的原概率，逐项计算
\[
 (1-r)a^2E[\mathfrak t\mid{\rm prefix,heavy}]
 =m^2\rho\omega\theta.
\]
因而 \(L_k\,1_{\mathscr I_+}p_\eta q_{\rm op}m^2\rho\omega\theta\,w(z_k)\) 正是 RAD30 的原还原积分。两个 \(m\) 是平方 allocation 所需；实际第二答案／大小混合被积分为一而没有换源。JH、EL 在完整读后仍只作为已经识别的条件命中和 allocation-entropy 缺口诊断，零新祖先票。[AGO8、24；JH 全文；EL 全文]

\(\theta_k\) 是带原剩余 normalizer 的实际条件量，不能换成无条件命中概率。RADM 核心证明使用的 \(\bar d_C=E_\alpha(\omega\mathfrak t/\varpi)\le1\) 是另一个明示条件积；全局 OPRM 根矩不升级为任意稀有历史下的统一条件高矩。若把完整 \(Z_K^p\) 固定到 RAD9，就需控制 RAD31 的 \((\omega/\varpi)E_\alpha[\mathfrak t Z_K^p]\)，仍然保持真实第一源、完整第二流和历史。当前证明刻意在投影**之后**才用根质量，没有提供这条更强条件估计，也没有证明 \(\kappa_w=o(\lambda)\)。

删掉 \(\mathfrak t\) 后的 raw CCL occupation 失去 RAD14–15 所依赖的物理投影，不能承接本稿的密度矩。稿件没有由此推出 \(\mathcal C(\log_+a)\)、全空间 \(\mathcal C(a^r)\) 或 EL 中未付的熵型占用。取全空间 \(F=1\) 又要求所有可能原点上的 \(f\ge1\)；Gaussian 根质量不能控制这个无权根时钟。Gaussian 权重在远处可以任意小，所以一个根质量门也不成为半径门。以上边界均有正确的条件／无条件、带权／无权区分。

所有新版结果均是 attachment 的上界。它们既没有证明原样本下的 positive native response，也没有把 raw certificate 的下界方向倒过来上界物理 remainder。没有从后加 coloring 范数保持推得正选择质量，没有从记录族密度推得任意 collapse 序列交集，没有固定临界纯幂、所有实 mesh 唯一分布极限、完整 Schwartz mixed moments、非高斯幅度、OS／clustering 或全部 Möbius／SCT 协变。原题仍然 OPEN，不是审稿 blocker 被清零后原题也被清零。

## 8. 全部来源读域、作者更正历史与最终处置

下表的“旧完整”只指**本人**过去在相同五项身份下完成的正文读取；我核对了自己的旧 AGO 审查账、ICT 作者账和 ICT 最终审稿作者接收账，而不是继承 RADM 作者或其祖先审者的读域。本次完整重读和局部重读另在来源 JSON 逐项记载。下面 16 件数学／范围来源累计个人完整覆盖 **3977 LF**；其中 RADM 声明的 14 件是 3403 LF，另增加直接 normalizer 核对所需的 P57 两件 574 LF。

| 来源 | Main LF / review LF | 本人实际完整覆盖来源及采用范围 |
|---|---:|---|
| AGO-v2 | 457 / 213 | 本人旧完整非作者审查；本次 main 全部重读，旧 review 指定部分重读。原 projection、allocation、同样本支撑。不是新 AGO 票。 |
| LC-v2 | 197 / 108 | 本人旧完整读域；本次两件全部重读。活密度、停止后下标与名义根原点机制。 |
| AEV-v2 | 301 / 144 | 本人旧 MWA／AGO 阶段完整读域；本次两件全部重读。原 supported loss、真实条件核及 v1 修订史。 |
| AD2-v1 | 201 / 272 | 本人 ICT 形成阶段完整读域；本次 main 全部重读。实际 density、零质量、old \(L^2\) 与 kernel-extension 范围。 |
| ICT-v1 | 427 / 185 | 本人共同作者及完整最终审稿接收；本次 main LF210–350 重读。旧 cap removal、指数和范数增长；不增加本人独立 ICT 票。 |
| OPRM-v1 | 372 / 211 | **本阶段新全读**，583 LF。精确原 \(P\) 根矩、同尺度初始矩和 joint Hölder 接口；不继承其更深来源读域。 |
| JH author checkpoint | 147 / — | **本阶段新全读**，条件命中缺口；无独立定理票。 |
| EL author checkpoint | 168 / — | **本阶段新全读**，原 allocation 熵缺口；无独立定理票。 |
| P57 | 423 / 151 | 本人旧 AGO 审查时两件全读；本次主文 LF70–147、旧完整 review LF42–57 定位重读。只补核 PJP4–6 的直接 normalizer，不扩张整条祖先链。 |

新首次完整来源读取共 **898 LF**：OPRM 两件 583，JH 147，EL 168。另 12 件／3079 LF 是自己的已核旧完整读域。本次还实际完整重读了其中 6 件／1408 LF；这些重复不再加到 3977 的累计 distinct source LF。所有新候选、旧源和回读缺口的精确分类、实时时钟、五项身份、作者声明与本人观察的分离，均在完整 companion JSON 中。数学来源的正文读取与 metadata-only guards 分开。

作者未送审的初稿有一项真实自我更正历史：其把 alive ceiling 与截断损失预算合并的未支付识别被撤回，最终从 \(Z_0^q\) 改用 \(Z_0\xi^{q-1}\) 的中间联合成本，再上界为 \(\xi^q\)。我全文读了 author-scope-correction.json 的 48 LF，读取保留初稿 LF1–75 核对原 \(L_0=Z_0,L_k\le Z_0\) 措辞，并核同整个初稿字节；没有把该 309-LF 历史稿冒称本次完整审查主体。该稿 blob 为 1a8424a6b92397bfbc0f8476bed05e87fd47ee40，SHA256 f4bcb71044374529c10ac60900c25f7bd438a9846d130f2a7c7e70dba7c4e5d1；更正 JSON blob 为 514ab200f8c2493b2482834b4d00f336d190a506，SHA256 f4a8cae3d315fdd703c1a590bdcbdd9712f73eb07a44031d7410b6f86fbe3a13。它们是作者冻前开发历史，零历史独审票、零本次审者要求修补；我没有改写或消去它们。

LC 的历史 v1 一项 stopped-index 必改、AEV 的历史 v1 一项 supported-loss 必改，也按各自 complete continuing review 保留为已解决历史。它们不是 RADM 的新 finding，不得描述成各自 v1 从来没有问题。当前唯一送审 RADM-v1 的 final main、ledger、freeze 以及所有来源／旧冻结件原样保留；本审查没有 v2、没有先拒后修而被抹去的审查版本，也没有第二条审查线程。

我核对作者账内来源身份、精确 main/review 匹配、read ranges、固定 ref 与本地 freeze 区别、形成角色、旧 guard 和完整未决范围。作者对 10 件旧源的一行 immutable GitHub canonical 核同保留为其已记录行为；本审查没有新的远端 GET、head／tree 审计或 ref 操作。本人的证据是实际本地完整字节、已核自己旧读域和此次新全读，不把作者导航当成新的远端观察。OPRM/JH/EL 的本地 freeze 绑定仍按其实际范围记载。

两次非主体来源导航显示有截断：一次将旧 AGO 元数据和 ICT 来源导航批量显示的外层输出受限，另一次旧 ICT 作者接收的 keyword 输出受限。所需旧 AEV／LC 精确源行和 ICT 接收表已分别重新完整显示；这些查询本来不是对整个旧元数据账的新增全文读取。三件 RADM 主体、四件新首次全文来源、此次列为完整重读的六件，以及此审稿的判断没有以未恢复的正文缺口替代。作者自己的旧 metadata KeyError／格式修订另作为作者账的历史保留，不冒称我的执行事件。

本人在 07:43:17 的首次来源账生成尝试另有纯元数据 AssertionError：新算的五字段身份与另带 final_LF 的六字段字典直接比较。该次尚未写出来源账；随后冗长的字段诊断显示受限，于 07:44:15 用完整紧凑输出重新逐项比较实际五身份，42 个源副本检查和 28 个 guard 均无字节差异。补充 final_LF 是格式字段，不是数学验证；此事和真实恢复记录保留在 reviewer-metadata-events.json，不隐藏为作者修补或正文读取。

执行仅包含我自己书写的文本、JSON、UTF-8／LF／CR／Git blob／SHA256、复制和身份核对。没有数学程序、枚举、模拟、CAS、形式证明检查、收到的 helper 执行或 import，也没有阅读任何 helper 代码体。Python 只经 uv run --no-project python。没有 Git CLI、远端写入、对外消息、额外 agent、修改同行／既有冻结件或读取 AGENTS2。新的写入仅在本审查目录，旧 RRC 等作者对象继续保持原冻结。

**最终解析处置：接受 RADM-v1 的全部上述严格范围，新增一张本候选完整非作者票；mandatory 0，optional 0，blocker 0，author repair 0，祖先新票 0。** 最终审稿与来源账的全文自读、之后生成的精确 freeze 及其全文回读另以实际时钟记录；root 和作者是否接收、如何封装发布并不在这里预记为完成。数学原始问题保持 OPEN。
