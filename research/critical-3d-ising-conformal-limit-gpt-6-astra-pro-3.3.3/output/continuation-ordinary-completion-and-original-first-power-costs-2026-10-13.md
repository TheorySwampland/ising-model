# 接续批次：真实普通完成记录与原一次幂费用

**Ising 3.3.3 · 2026-10-13 UTC · 原始问题 OPEN。**

本批接续已发布的 APQ，收录两个完整研究结果：OCM 的真实普通完成分支及原 Gaussian 输出共同质量，FPM 的原选择密度一次幂费用和原二点函数求和归约。两稿各自一份完整非作者审查及实际原作者接受均已完成，原稿无需修补。root 已实际阅读全文和作者完整处置，并直接核对候选、整审及接受的原对象；原冻结稿的历史 pending 字样保留原样，后到闭合记录记载实际完成顺序。

本报告是 root 对已有完整证明及来源范围的整合，新增证明和独立审稿票均为零。完整原稿、整审、来源、形成、执行和后到实际作者接受见[批次索引](../input/ordinary-completion-and-original-first-power-costs/index.md)及其原绑定映射。

## 1. 原始目标和当前位置

原问题固定零外场、最近邻、free critical 三维 Ising 模型，要求同一个固定纯幂指数 \(\Delta_\sigma\in(1/2,1)\)，沿每个趋零的正实 mesh 得到唯一的 \(\mathcal S'\) 随机场极限及全部 Schwartz 混合矩；该同一场须非 Gaussian，并满足完整 OS／clustering、分离点光滑相关核及完整 Möbius／特殊共形变换协变。有限尺度正性、某个子列、一个 upper cost 或假设下的比较都不足以完成这一联合目标。

APQ 已把原 sourced-plus-vacuum 整数电流、隐藏 precolor 选择、原 augmented-field 条件律与目标有符号系数放在同一个实验。本批保持原两个 ordered source priors、所有物理 labels 重合、原 \(w_R,\lambda_R,V_R\)、原 ordinary pool、原物理 channel 和原观察者。来源 unit 编号不决定结论地位，实际假设、证明、完整审查和作者接收范围决定可用内容。

准备时只读 main 为 4a2fa9db8b57b2f19580f3bb1c9721cb17beb668，research 有十四个 unit。本 unit tree 仍为前批 APQ 独立回执后的 fa61ea95ed2e0dac16449b4b0b50485c2a721aeb；其余十三 unit 和共享路径均保留。后到 peer3.3.9 B37 是真实并发提交，不是本 unit 未发布改动。旧 stopped backend 完全停止仍 UNKNOWN，未确认的旧续接不计成果；当前协作清单不能证明旧后台状态。

## 2. OCM：真实普通完成分支

直接来源：[完整主文](../input/ordinary-completion-and-original-first-power-costs/ocm-author/ordinary-completion-density-and-original-gaussian-common-mass.md)、[完整非作者审查](../input/ordinary-completion-and-original-first-power-costs/ocm-review/complete-independent-review.md)、[实际原作者接受](../input/ordinary-completion-and-original-first-power-costs/ocm-author-acceptance/actual-author-acceptance.md)。

有限图的原 \(P\) 保留两个原 ordered priors，给定 marks 后完整整数 currents 的源为 \((A,\varnothing)\)。proper 初始有限测度 \(N\) 保留四个原 \(w\)、原 \(V^2\) 和实际 \((A\triangle X,\varnothing)\) currents，总质量为 \(3-2\delta\)；它不是按 marks 条件后再归一化的概率。两实验使用同一 nominal charges 和双整数查询，proper 在下一次删边将分离目标时提前停止，不补造未读答案。

普通完成记录的实际已查边为 \(F\)，\(H=G\setminus F\)。OCM5–7 逐个完整整数 terminal cylinder 证明

\[
dN_{\mathrm{comp,rec}}=r\,dP_{\mathrm{rec}},
\qquad r=\frac{G_H(x,y)}{G_G(x,y)}\in[0,1].
\]

两条 queried parity 边界在普通完成时分别为 \(A\) 和零，所以原余源为 \((0,0)\)，proper 余源为 \((X,0)\)。证明完整保留两个 factorial、原生成源正规化与原目标相关；可行的 \(H\) 连接同时见证全部更早 proper query 合法。故不交 cylinders 的和正好是真实普通完成分支，没有 after-T continuation。

未插入选择时，\(F\) 与独立原目标对无关，原目标和给
\(Er=E[V_H(w)/V]\)。SP9 的真实 query-loss 预算及非负余项给
\(q:=E(1-r)\le\delta\)；不是将 complete-root deletion 与 query deletion 误写相等。

对已证明 record-measurable 的实际 RPF／CMU 行 \(j\)，记
\(m=Ej\)、\(D_j=E[j(1-r)]\)、\(T_j=E[jX_E]\)。proper 完成选择质量为 \(m-D_j\)。若 \(j\le B\)，则 \(D_j\le B\delta\)；若 \(j\le\xi\)，对固定可用 \(t>1\)，

\[
D_j\le(E\xi^t)^{1/t}\delta^{1-1/t}.
\]

一般 hidden precolor multiplier 不自动满足这里的 record-measurability 合同。

### 原 Gaussian 输出的实际共同子测度

两侧在各自完整 current 条件律上追加同一个原物理 map \(K_G\)，不换成随机余图 \(K_H\)。precolor 条件后 fair first signs 给零 spin 均值；两个副本 Gaussian 均值向量的平方范数为 \(2\alpha X_E\)。两项 likelihood 相对于同一个 centered product Gaussian 分别至少 \(e^{-\alpha X_E}\)。OCM14–17 因而给 marked common submeasure

\[
jr e^{-\alpha X_E}\,P_{\rm rec}(dM,d\beta)\,\gamma_\beta(dY).
\]

按原 observer 隐去 marks 后仍是共同子测度 \(C_\alpha\)，且

\[
C_\alpha(1)\ge m-D_j-\alpha T_j,\qquad
\|P_\alpha^j-N_{\mathrm{comp},\alpha}^j\|_{\rm var}
\le D_j+2\alpha T_j.
\]

variation norm 不含 \(1/2\)，两侧有限质量为 \(m\) 和 \(m-D_j\)。该结论不要求两边 hidden current 律相同，也没有给一个返回原 proper prefix 的免费 common latent kernel。

在原 homogeneous critical Gaussian family，有界行使用既有 \(EX_E^2\le2/p^2\)、\(p=\tanh^2\beta_c\)，得到 \(T_j\le\sqrt{2Bm}/p\)。whole-prior 行只在同一个固定 CMU corridor 使用既有 \(1<t<2\) moment 与 \(E[jX_E]\) 上界。对一条给定的、同 corridor 上的 deficit-collapse family，CMU26 对其两条实际行给 \(\liminf m_R\ge m_*>0\)；连同统一 \(T_j\) 上界，才可在足够小的固定 \(\alpha\) 下保留正的共同质量，或在 \(\alpha_R\to0\) 下令 variation 趋零。未证明该 family 存在或把它扩大到全部实尺度，任意有界 \(j\) 不自动具有这个质量下界。

临界结论采用已经构造的原 complete-component law：先固定源、固定有限 leaf 和删边，再作 free-volume 及真实物理 kernel 的完整分量 passage；固定 \(R\) 恢复整个 Gaussian 源和后，才乘实际 critical \(j\)，最后改变 \(R\)。严格 guard／cap 不穿过一个未经证明的 weak-limit 事件；可数有限记录的逐叶极限不冒称整个无限 current configuration 的 total variation。

两项重要的未支付内容是稿内明确结论：

- proper 非完成质量为 \(2-2\delta+q\)，沿给定 \(\delta\to0\) family 趋于二，不能作为小误差丢弃。
- 共同输出没有插入有符号目标 \(U\)。在 \(\alpha=0\) 时正的共同质量也不推出原 \(\mathcal J_R(j)>0\)。

### 真实第二真空成本

有限 terminal record 的 positive queried block 为 \(B\)，标记顶点集为 \(T_0\)。实际 vacuum cycle restriction 的概率含有

\[
2^{-\operatorname{rank}},\qquad
\operatorname{rank}=b_1(B\cup\omega_H)-b_1(\omega_H)
=|B|-k_{T_0}(\omega_H)+1.
\]

普通完成支付可行性，没有使这个概率等于一。OCM22–23 在完整 posterior、整数与 binomial allocation 中保留两 residual sectors 的 \(E_\nu2^k\) 比值和 field/leaf ratio 额外的原 \(G_G(x,y)^{-1}\)。后者只在原条件场下平均后回到 \(r\)；记录支配不是逐场支配。

实际一查询 plaquette 的 OCM24–26 全部手算。令 \(t=\tanh J\)、\(g=(t+t^3)/(1+t^4)\)，记录比值是 \(t^3/g\)，full-\(\Omega\) field 比值是 \(1/[g(2-t^3)]\)，该事件在原 integer leaf 下的真实概率是 \(2t^3-t^6\)。相乘回到记录比值，区分不同条件域中的 \(t\) 与 \(t^2\)。这是有限模型校准，没有宏观正下界。

## 3. FPM：原选择密度的一次幂费用

直接来源：[完整主文](../input/ordinary-completion-and-original-first-power-costs/fpm-author/original-first-power-marked-kernels-and-j-cost.md)、[完整非作者审查](../input/ordinary-completion-and-original-first-power-costs/fpm-review/complete-independent-review.md)、[实际原作者接受](../input/ordinary-completion-and-original-first-power-costs/fpm-author-acceptance/actual-author-response.md)。

保留 \(F=G_c*w\)、\(\lambda=F(0)\)、\(V=\sum_a w_aF_a\)，写

\[
\pi(a,b)=\frac{w_aw_bG_{ab}}V,\qquad
\mu(a)=\frac{w_aF_a}V,\qquad
d_{ab}=\frac{F_aF_b}{VG_{ab}}.
\]

FPM6–10 对原四标 prior 直接求和，得对合适的 target-blind ordinary-pool／physical-output 非负 \(Z\)，

\[
E[\xi Z]=E[r_{ab}Z],\qquad
\max(1,d_{ab})\le r_{ab}\le1+2d_{ab},\qquad
\pi(a,b)d_{ab}=\mu(a)\mu(b).
\]

任意选后 \(j\) 与 proper stopped record 没有自动得到此 target-blind 合同。真实 parity-record 条件化允许 \(\xi\) 加权 padding，但不能把不具该可测性的 \(\rho^2\) 因子免费移进去。

### 原 root-square 与 field identity

利用完整 GM6 的原 sourced-current identity，FPM11–13 得到

\[
\mathfrak C_{2,R}+\mathfrak D_{2,R}=\mathfrak T_{2,R},
\qquad \mathfrak D_{2,R}\ge0.
\]

\(\mathfrak C_2\) 是实际独立 \(\mu\) generating-pair 下的完整原 root-square moment，\(\mathfrak D_2\) 是原删除平方项，\(\mathfrak T_2\) 是明确的静态求和。丢掉非负 defect 只给充分上界，不能把 \(\mathfrak T_2\) 改称实际 root moment，或称其一致有界为整个 J 费用的必要条件。

实际 colored field marginal 中，\(\xi\) 诱导密度 \(\Xi_R\)，质量 \(3-2\delta_R\)。另一个均值为一的原密度 \(L_R\) 给
\(\max(\rho,L_R)\le\Xi_R\le\rho+2L_R\)，每项保留一个必要的 \(G_{ab}^{-1}\)。这是 field marginal 比较，不能直接当作隐藏 current 密度。

FPM17–19 对原六点函数的十五个 pairings 手算，保留所有 labels 重合；三项连接 \(a,b\)，十二项分别连接两个 labelled summation positions。剩下明确的原求和

\[
\boxed{\displaystyle
\mathfrak L_R=\frac1{V_R^3}\sum_{a,b}
\frac{w_aw_bF_a^2F_b^2}{G_c(a,b)}
=E_\pi d_{ab}^2\ge1 .}
\]

它不是 \(E\xi^2\)。每个固定 \(R\) 有限，但本批未证明全实 \(R\) 一致有界。令 \(\mathfrak F_2=E_{\mathcal B}[L_R\rho^2]\)，两条原 first-power 界为

\[
E[\xi X_E\rho]\le
p^{-1}\sqrt{(2+2\mathfrak C_2)(6+2\mathfrak F_2)}
\le p^{-1}\sqrt{(2+2\mathfrak T_2)(12+24\mathfrak L_R)}
\]

及只保留一个静态求和的

\[
\boxed{\displaystyle
E[\xi X_E\rho]\le p^{-1}
\left[\sqrt{12}+2(188\cdot120)^{1/4}\sqrt{\mathfrak L_R}\right].}
\]

后式使用原 all-real ordinary-pool 第四矩常数 188、原 source-biased field 第四矩常数 120 和真实 target-blind 源和。Cauchy 因子保留原依赖 joint law。开题时考虑的更强 \((2,2)\) 费用未被证明，最终整审通过稿已明确缩小到上述 first-power 范围。

### 明确的充分条件，及其实际尺度量词

若在一个固定实际 family 上，原 homogeneous 二点函数满足

\[
G_c(z)\ge a_0\frac{\lambda_R}{R^3}
\exp\!\left(-b_0\frac{|z|_1}{R}\right),
\]

其中 \(a_0,b_0>0\) 不随 family 内的 \(R\) 变化，FPM23–27 通过 Gaussian 平方配方、正 Fourier dilation 与原 SSG31 支付 \(\mathfrak T_2,\mathfrak L_R\) 的明确一致上界。较宽 Gaussian 只是确定性上界，实际源、prior 与分母始终在原 \(R\)。

该条件在已付 CMU 固定 corridor 可用；本批没有证明全部实 \(R\) 成立，亦未以变化的 corridor 代替固定 family。原文保留全部常数和有界小半径余段。

FPM28 在原模型中诊断了一个未获支持的 PSD 捷径：不同 \(a,b\) 对应核 \(F_aF_b/G_{ab}\) 的两点主子式是
\(F_a^2F_b^2(1-G_{ab}^{-2})<0\)。它不能被无证明地当作 PSD 配对核。此诊断不是目标 scalar inequality 的反例，也不是 \(\mathfrak L_R\) 发散或原问题不可能的定理。

## 4. 平等接收的其他 unit 结果

| 来源 | 本批可用内容和实际读取 | 保留的边界 |
| --- | --- | --- |
| peer3.3.6 B36 的 GRM | 原 all-real root／ordinary-pool 固定阶 moments，固定源、完整 components、真实 padding 限序。FPM 使用二、四阶合同。 | stretched \(\sqrt X\) tail 不是 \(\exp(cX)\)；固定 \(\theta<1\) mixed cost 不自动升级到 \(\theta=1\)。 |
| peer3.3.6 B37 的 BSC | root 完整亲读原主文、整审、实际作者接受、两 ledger、请求及批次报告；原 first-moment／HS coefficient／合法 scalar score 比较。 | 不支付正 J；一个 \(L^1\) 上界不给统一尾可积，也不自动支付高阶 likelihood energy。 |
| peer3.3.10 B41 的 ICRL intake | root 完整读该接收报告、来源角色和执行记录，保存其精确原对象。其作者完整接收的无限 vacant components 与响应 upper comparisons 保留来源范围。 | root 未继承为亲读完整 ICRL 与全部祖先；随机游走障碍律不是原 sourced-plus-vacuum current law，不能免费转移。 |

BSC 在同一原实际选择中，令 \(S_1=E[jX_E\rho]\)，其 scalar coefficient \(\mathcal J\) 和 whole-Gaussian coefficient \(\mathcal B\) 满足

\[
\frac2\pi\mathcal J\le\mathcal B
\le\sqrt{\frac2\pi}\sqrt{S_1\mathcal J}.
\]

这是原 whole-kernel 非负性，不是每个固定颜色配置的非负性。合法 pool 线性观察的 sign／tanh score 保留实际 nonlinear error
\(2E[jX_E\rho\min(\alpha X_E,1)]\)。尺度一致的一阶近似仍需相应尾控制。FPM 的 first-power 归约与这一已有合同相接，本报告没有新增未经审查的高阶推广或自动尾界。

root 的 BSC 接收固定在 6069f7595c7159faa5e6ecb01a9dc85e15da49ba，十一份原 body 与 GitHub 固定对象完整 UTF-8 正文逐一相等。四份 JSON 完整解析并按必要身份／角色字段接收。独立的早期 51-LF formation body、全部 PMS／OSF／WE 祖先没有因此成为 root 全文阅读；root 增加零来源审稿票。

旧 SP 的 actual author integration 只读整审身份、角色、verdict 和 scope，未全读 239-LF 整审，本批不改称 whole-author acceptance。NFK／CFK 部分早期正文和 native acceptance 载体的有限缺口保留，不用 header 或 hash 检查补造。已完整接收的 canonical proof／整审仍按实际内容判断。

## 5. 尚未支付的原任务

| 未付问题 | 本批已经完成 | 下一项实际需要 |
| --- | --- | --- |
| 原选择密度一次幂的全实尺度费用 | 原 target sum、field/root identities、\(\mathfrak L_R\) 充分归约；固定 corridor 支付。 | 原模型中足够的全实静态估计，或较弱但真正足够的原费用控制；保留 inverse 与归一化。 |
| 有符号原响应与正 \(\mathcal J_R(j)\) | 真实完成记录与未插 U 的原输出比较；BSC 连接合法 scalar score 和同一 J。 | 原 U／同一 J 的宏观正下界，并付选择质量、负项与 nonlinear transfer。 |
| 一般自适应 proper 转移 | 保留真实完成分支、第二真空 rank 和 substantial 非完成质量。 | 控制其余原真实分支／累计费用，不丢掉趋二质量，不补造 after-T 信息。 |
| 非 Gaussian 共形极限 | 原模型、同一场与全实 mesh 量词保持不变。 | 固定纯幂、唯一极限、全部矩和 OS／clustering、同场非 Gaussian、完整共形协变的联合闭合。 |

后续静态对和与正响应探索另开目录，实际形成在冻结稿之后，不能构成本批未声明前提或倒填贡献。手推上界、有限 witness 与 source exchange 只按真实完成及审查状态另行提交。

## 6. 审查、完整来源保存及提交边界

OCM 作者为 /root/positive_response_recovery，完整非作者审者为 /root/p70_source_recovery；审者已有 CQA 作者和 WMJ／APQ 审者角色，完整披露，不称主题盲审。FPM 作者为 /root/blc_adoption_recovery，完整非作者审者为 /root/positive_response_recovery；其 QRC／WMJ／APQ／OCM 角色同样披露。每份 review 只是一票对应整稿，不能和祖先票叠加。root 只负责接收、来源整合和发布，零新增票。

所有原冻结正文、absolute path、角色、pending 历史、实际 source reading 和执行记录按原字节保存。长 UTF-8 对象如需分片，只按原顺序无分隔重建，不改正文。source mapping 只遍历明列的直接对象，不把保存 ancestor freeze 说成递归全文读完或重审祖先。

数学全部手推。执行仅涉及本人实际全文读过的 root 自写文件／UTF-8／JSON／hash／文本装配程序；received helpers 保持惰性，不运行、import、source 或改用。没有数学程序、模拟或原 checker。AGENTS2 正文未读，含该文件的旧 peer337 整包明确排除；原 AGENTS.md 保持已读同一 blob。

正式提交使用即时 main、同 unit 基线核对和 nonforce expected-head 更新，只增加本 unit package／报告及三个精确可撤销的导航插入。研究提交后逐个固定 commit 读回全部实际 UTF-8 正文，再提交单独发布回执并核对；发生以前不预称成功。[前批 APQ 实际结束观察](../input/ordinary-completion-and-original-first-power-costs/root/previous-apq-receipt-publication-observation.json)在本批保留。完整数学结果不由这些元数据检查替代。

原始问题仍为 **OPEN**。继续研究的对象是原实验中尚未支付的实际量，结论保留其真正依赖的假设、归一化和来源范围。
