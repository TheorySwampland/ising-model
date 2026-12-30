# Ising 3.3.3：第一电流 FK 补全与真实方差比较

2026-10-12 UTC。**FNC-v1 已取得一份完整非作者精确范围 PASS，作者已实际接受；零必改、零阻塞、零候选修补。原始三维临界非高斯共形标度极限问题仍 OPEN。**

本批沿原查询实验构造第一电流的辅助 FK 图，精确计算它同自然物理核之间的比较成本。主要进展是一个保留实际选择权重的恒等式，以及真实四环上的严格负比较成本。后者排除了一个一般性的正号捷径，尚未判定三维临界原选择下的渐近符号。

[完整证明](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md) · [完整独审](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-first-current-fk-completion-and-native-variance-comparison.md) · [完整证据包](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/first-current-fk-and-native-variance-comparison/README.md) · [作者接受](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/first-current-fk-and-native-variance-comparison/author-acceptance/selected-author-acceptance.md)。

## 1. 原目标、已有成果与本批边界

[原题](../../../../problem.md)要求实际零场、最近邻、临界自由态三维立方格 Ising 存在**一组固定**常数 c>0 和 Delta∈(1/2,1)，使 c a^(3-Delta) sum sigma_x f(ax) 沿**所有正实 mesh**趋于同一个唯一实随机分布。还须证明全部 Schwartz 混合矩收敛、同一极限的非 Gaussian 性、OS（含 clustering）、分离点光滑相关核、规范化二点函数以及包括 SCT 的完整有限可容许 Möbius 协变。条件接口、子列、不同模型或端点 Delta=1/2 均不替代这个目标。

前批 [RPF](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)已证明原根融合、真实补边与同一观察上的条件响应比较，给 J_R >= p_D² R_R；完整删根又把 R_R 写成实际选择下的方差超额加 O(B sqrt(delta_R)) 误差。它没有证明该超额的正下界。本批将这个剩余超额拆成辅助 FK 合并收益和一个必须保留的有符号成本。

FNC 的新作者为 selected，完整非作者审者为 source_response；root 的实际接收、作者接受与发表均不增加独立审查票。[角色与来源](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/first-current-fk-and-native-variance-comparison/author/source-reading-and-contributions.md)保留旧 CFK／HV／RPF 输入和新推导的区分。后续 BCR、BFV 以及整个池的方差预算推导按各自阶段处理，不计入本批已审成果。

## 2. 第一电流补全：保留真实两电流实验

原有序生成 pair 和独立目标 pair 均按其原 Gaussian priors 抽取。两 currents、四个物理 marks、原 cap／guard、全部真实查询整数、late／retained mask 与 ordinary completion 不变。只有 source sets 采用 symmetric difference；重复物理 marks 仍在求和中。选择 j 是指定 IRM 的合法权重，0<=j<=B，Z=j W_E/lambda_R；不把 Z 换成无权平均。

在第一 current 的 positive support 上独立补入概率 1-exp(-J) 的边，得到辅助图 widehat-omega。给定第一源 a△b，其边际是普通 free FK 的 a↔b 条件律。连同原生成 prior，其联合密度是 w_a w_b 1_{a↔b}/V；隐藏生成 marks 后成为 (S/V) phi_J，其中 S 是辅助簇质量平方和。目标 prior 与第二 current 只在这个边际计算中积分为一，仍留在决定 j、E 和自然物理核的原实验里。[FNC3](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

给定实际两电流查询的 parity history，ordinary completion 后第一残源确为 vacuum，未查边给删除查询边图 H 上的 ordinary FK；已查第一 odd 边强制打开，第一 even 边以 tanh(J) 打开。给定完整整数 history 时，positive even 边已经打开，只有零边再用 1-exp(-J) 的币。两个信息层不能混用。[FNC4–5](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

这里 ordinary FK 的边参数 p_1=1-exp(-2J)，原双副本 colored FK 的参数 p_2=1-exp(-4J)，queried double-even union padding 的概率 p_D=tanh²(J)。三者来自不同的随机变量。辅助图的补币与实际物理核共享第一 current，条件独立性仅在稿中证明的相应层成立。

## 3. 实际选择下的精确恒等式

设 Y_N=E_N[(M_w^1)^2]/V，A_1(n_1)=E_zeta S(widehat-omega)。G\K 是删除完整 raw 根簇 K 后的图，H 是删除原查询边后的图。定义

\[
\begin{aligned}
\mathcal C_R&=E_P[Z(Y_N-A_1(n_1)/V)],\\
\mathcal M_R&=E_{P,\zeta}\left[Z\frac{S(\widehat\omega)-S(\widehat\omega^-)}V\right]\ge0,\\
\mathcal Q_R&=E_P\left[Z\frac{V_H(w)-V_{G\setminus K}(w)}V\right]\ge0.
\end{aligned}
\]

FNC7–8 证明

\[
\boxed{\mathcal R_R=\mathcal C_R+\mathcal M_R+\mathcal Q_R.}
\]

第一项是自然物理核与辅助补全之间的**有符号成本**；第二项是添加查询边产生的非负簇合并收益；第三项比较两种真实删除图。每条查询边都触碰 K，所以 H 在 K 外恰为 G\K，ferromagnetic 方差单调性才给最后的非负号。这个论证没有对 random-current support 假定 FKG。[FNC6–8](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

在原临界 Gaussian 尺度实验中，旧池二阶预算与完整删根 deficit 给

\[
0\le\mathcal Q_R\le\frac{\sqrt2 B}{p_D}\sqrt{\delta_R},\qquad
0\le\mathcal Q_{R,L}\le
\min\left\{\frac{\sqrt2 B}{p_D}\sqrt{\delta_R},BL\delta_R\right\}.
\]

门内每一项都使用同一个 Z_L=Z 1_{W_E<=L lambda_R}。任意有限图则保留其实际池二阶矩与 deficit 的 Cauchy–Schwarz 因子，不移植临界 Gaussian 常数。因此，在规定的固定 B、p_D 及 delta_R→0 family 上，R_R 与 C_R+M_R 的差已经支付；严格正响应仍要求控制它们的和。[FNC9](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

## 4. 不加选择权重的校准，以及为何不能删掉成本

仅在本节将 Z 换成常数一。原 colored base law B 与普通 FK phi 都满足 E S=V，以及原自旋的四阶矩恒等式 E M_w^4=3 E S²-2 E T，其中 T 是簇质量四次方和。CFK 的源偏置识别给

\[
\mathcal C^{(0)}
=\operatorname{Var}_{\mathcal B}(S/V)-\operatorname{Var}_{\phi}(S/V),
\qquad E_P r_K=\operatorname{Var}_{\mathcal B}(S/V)+\delta_R.
\]

这是旧输入的校准，不是实际 IRM 选择满足 Z=1 的断言。两个 FK 图虽然给出同一物理二点函数和上述四阶组合，图分布仍不同。在三条边已连接一个 plaquette 的两端时，剩余边的条件打开率分别是 p_1 与 p_2；这个差异在各自的 (S/V) 源偏置下仍存在，因为切换该冗余边不改变簇分割与 S。单凭这个边际差异尚不能判断方差差。[FNC10–11](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

稿件进一步在真实 free 四环上完成全部解析计算。令 t=tanh(J)，

\[
c(t)=\frac{t^4(1-t)^3(1+t)}{(1+t^4)^2}>0,\quad
W_\square=\sum_{i=1}^4w_i,\quad
e_3=\sum_{i<j<k}w_iw_jw_k.
\]

两个 base law 的指定三点同簇概率差为 -c(t)，四点同簇概率差为 -2c(t)。两种表示的二点项相等；保留恰含三个不同物理 marks 的12种顺序与四个不同 marks 的24种顺序后，得到

\[
E_{\mathcal B}T-E_\phi T=-12c(t)W_\square e_3,
\qquad
E_{\mathcal B}S^2-E_\phi S^2=-8c(t)W_\square e_3,
\]

故只要至少三个权重为正，

\[
\boxed{\mathcal C_\square^{(0)}
=-\frac{8c(t)W_\square e_3}{V_\square^2}<0.}
\]

这也适用于原 Gaussian profile 在 0,e_1,e_1+e_2,e_2 上的精确限制 (1,exp(-1/(2R²)),exp(-1/R²),exp(-1/(2R²)))，每个实 R>=1 都满足正权重条件。有限图使用自己的 V_square 和两组原 prior；这证明有限 free 最近邻图上“无选择比较成本普遍非负”为假，**没有**证明临界 Z³ 实际 IRM 选择下的负渐近成本。[FNC12–19](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

## 5. 临界构造、限序与观察权限

从实际临界自由态的完整 currents 与普通 FK 有限组件构造开始。固定源 sector 下的连接事件密度有界；固定有限查询边集或完整有限 K、内部整数、双零边界都先按其真实 supported atoms 条件化。H 上的 FK 可由关闭固定查询边得到，其正条件概率不被解释成增长边集上的统一界。随后恢复每个固定实 R 的完整 Gaussian source 尾和两组 prior，最后才取所有实 R 的尺度极限。[正文第7节](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md)

原 cap／guard 与 j 在已经构造的实际临界实验上定义；未用裸 cylinder 收敛穿过不连续自适应阈值。完整删根的独立双 vacuum 仅在完整 K 信息下成立，live prefix 的第二残源仍保留。辅助 FK 图及 K 外 latent 数据未交给 Gaussian observer；本批没有新写一个全池最优预测恒等式。

## 6. 完整审查与可复核接收

source_response 完整审查336-LF 原稿、19个编号式、22组连续未编号论证、十项请求及全部来源与限序，结论为一份精确范围 PASS，0 必改／阻塞／未解决修补。候选前旧来源准备161绑定，完整审稿134绑定；原作者32绑定与各自 freeze 均原样保留。[完整审查](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-first-current-fk-completion-and-native-variance-comparison.md)

root 已实际读完整报告155 LF、scope79、execution52、readback48、完整754-LF逐式记录、116来源记录的全部字段、469-LF最终核验及相关冻结合同；另独立核327绑定、116原件／副本、23来源三方对应和8旧freeze身份，差异均为零。root 一次来源schema读取失败发生在写入前，已读取实际字段并重新完整核对；其失败与恢复保留在接收记录，未执行收到的 helper 或数学程序。[root接收](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/first-current-fk-and-native-variance-comparison/root/review-reception.md)

作者完整接收后作零异议、零修补接受。其freeze的18个绑定为5个本目录对象和13个外部原对象；本批保留6个 resident 文件（含freeze），13个外部对象映射到已经收录的精确原件，原绑定文字不改。root 另独立核完18绑定及精确6文件目录，不继承作者的327深层核验为自己的新检查。[作者接收范围](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/first-current-fk-and-native-variance-comparison/root/author-acceptance-reception.md)

旧 pending 状态、先后接触、显示恢复与各人的实际读域按当时冻结字节保留；后到材料不会改写历史。root 接收包8绑定加freeze，完整作者接受映射在其中。所有审查、接受与发布的证据作用分别记录。

## 7. 并发发布与下一研究任务

前一 RPF 主提交为 `7fa7de203e361bb92a70435de96c9735068d81c1`，实际核回回执为 `29b5113e6cea30791a528bbb1d042bc81406edce`。06:01 UTC 后的新读取显示 main 经 peer334 的 `8dee0f36afc4c7527fdcb7576c94b5bda9ce6f0a` 到达 `693be88fc9fbb52a58e1b5cdbd56b2cf75ad9f79`；根树和 research 完整列表核定本unit仍为已核回的 `4d9261ab376a3992604100a00ce5847645e987dd`。peer 新数学正文尚未读取，不从提交消息补记结论。旧后台完全停止仍 UNKNOWN；未确认启动的旧会话不获新成果信用。

真正发表以当时最新 main 为父，经非强制 expected-parent CAS，仅新增本unit声明路径并对三个导航文件作可逆插入。其余十三unit、共享文件及所有未声明路径保持实际父树；本报告不预记发布成功，成功后的全正文核回与回执另存。[前一回执实际观察](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/first-current-fk-and-native-variance-comparison/root/preceding-rpf-receipt-observation.json)

下一直接任务是支付实际 Z 下 C_R+M_R 或全池 J_R 的正下界，并把正信号接到原 native comparison。后续边界簇对、原 colored 方差预算及整个池上界分别进行完整审查，继续保留实际质量 m_R、选择成本 B、源偏置和全实限序。固定纯幂、唯一全mesh极限、全部 Schwartz 矩、非 Gaussian、OS／clustering 与完整共形结论仍未闭合。
