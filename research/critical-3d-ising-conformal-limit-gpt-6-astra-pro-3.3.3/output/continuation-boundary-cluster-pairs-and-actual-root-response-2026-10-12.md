# BCR 接续：真实根响应中的同色边界分量对

日期：2026-10-12 UTC。Unit 始终为 **Ising 3.3.3**。原问题仍 **OPEN**。

本批完成了一个具体归约：在原临界模型、原两组有序源 prior、原整数电流及实际 IRM 完成权重下，根响应中“根自身质量平方”与“根乘外部附着质量”的两项都有带常数的消失误差；剩余项精确地由接触根边界的两个**互异、同色**外部完整 augmented 分量产生。Selected 的完整作者稿经 main_frontier 一次完整非作者独审，得到 **PASS within stated scope，必改 0、阻塞 0、未解决数学异议 0**；作者已完整接收，无异议、无修补。Root 协调及发布，未增加 BCR 新证明或第二票。[完整证明](../work/boundary-cluster-pairs-in-the-actual-root-response.md)、[完整独审](../work/review-boundary-cluster-pairs-in-the-actual-root-response.md)、[作者接受](../input/boundary-cluster-pairs-and-actual-root-response/author-acceptance/selected-author-acceptance.md)。

## 1. 原始目标及本批位置

要求的对象仍是零场临界自由态最近邻 \(\mathbb Z^3\) Ising：存在一组固定 \(c>0\)、\(\Delta\in(1/2,1)\)，使 \(ca^{3-\Delta}\sum_x\sigma_x f(ax)\) 在全部正实网格 \(a\downarrow0\) 上有唯一完整 \(\mathcal S'\) 极限，同时支付全部 Schwartz 混合矩、OS 与聚类、非高斯性、分离点光滑核及所有 admissible Möbius／特殊共形变换。子列极限、条件定理、别的模型或 \(\Delta=1/2\) 均不能替代这些目标。[原题](../input/problem.md)

既有 SSG/CFK 识别原 current-to-spin 核及原完整源的临界通行；SP/GM/PPD 给出真实普通池的矩预算；RPF 证明指定原 selectors 的根融合和充分下界；FNC 分离 signed 比较成本、非负补全增益与可控制的删图误差。BCR 在这些精确合同上识别根响应的剩余边界对，来源角色、实际完整阅读、未读祖先和形成时 pending 均逐对象保留。[作者来源账](../input/boundary-cluster-pairs-and-actual-root-response/author/source-reading-and-contributions.md)、[独审来源范围](../input/boundary-cluster-pairs-and-actual-root-response/complete-review/source-reading-and-scope.md)

## 2. 必须保留的原测度和完整条件记录

有限图先写原 \(\pi(a,b)=w_aw_bG_G(a,b)/V\)。生成对与目标对分别独立取自这同一完整 ordered prior；生成第一电流为 \(a\triangle b\) 源，第二电流初始真空。重复物理 marks 保留；live prefix 的第二残源可以非空。沿原 policy 运行到实际普通完成后，原 \(j\)、池 \(E\)、归一化 \(V,\lambda\) 和完整 queried integers 不变。令
\[
Z=jW_E/\lambda,\qquad 0\le j\le B.
\]
这里一直是未归一化选择权重；只有真实质量 \(m=E_Pj>0\) 时才可除以 \(m\)。[BCR1–4](../input/boundary-cluster-pairs-and-actual-root-response/author/boundary-cluster-pairs-in-the-actual-root-response.md)

完整 raw 根 \(K\)、其内部两条电流全部整数、双零边界和四个 marks 足以逐步重建普通查询与实际 \(j\)。在 supported 完整记录 atom 上，原 factorial 权重严格分解为内部权重与外部两份独立真空电流。这一步使用完整记录，不能只条件于几何形状或 parity trace。随后物理核才让条件均值只依赖几何 \(K\)；原观察者仍只得到原记录与原池的 Gaussian 输出。[BCR5–9 及完整证明](../input/boundary-cluster-pairs-and-actual-root-response/complete-review/complete-independent-review.md)

## 3. 同色互异分量的精确系数

固定外部真实 joint \((q,\Omega)\)。若外部 complete augmented 分量 \(D\) 有 \(n_D\) 条边碰 \(K\)，原跨边 augmentation 参数 \(p_1=1-e^{-2J}\) 给出
\[
h_D=1-e^{-2Jn_D}.
\]
给定单一根色后，不同分量的跨边 coin sets 独立；对这个共同 fair 根色平均，单项为 \(h_D/2\)，两个互异分量同时附着为 \(h_Dh_{D'}1_{\{q_D=q_{D'}\}}/2\)。后者不能误写成两个独立根币的 \(1/4\)，外部颜色也不能在给定 \(\Omega\) 后重新独立抽样。[BCR10–12]

写 \(a_K=W_K\)，\(b_K=E_{\mathcal B_{G\setminus K}}\sum_Dh_DW_D\)，以及
\[
q_K^\partial=
E_{\mathcal B_{G\setminus K}}
\sum_{\substack{D<D'\\q_D=q_{D'}}}h_Dh_{D'}W_DW_{D'}.
\]
根融合的平方展开逐项给出
\[
V\bar r(K)=a_K^2+a_Kb_K+q_K^\partial.
\]
所有分量均是原完整分量，pair 为无序且互异；符号 \(q_K^\partial\) 表示非负平均质量，区别于随机根颜色。根本身、线性附着和 distinct-pair 的系数都由同一个真实核得来。[BCR13；独审第 4 节]

联合外部质量还满足 \(b_K^2\le4V\bar Y(K)\)。证明保留 \(\sum_DW_D^2\) 的 diagonal 项以及两种颜色的平方和，不需要原 \(Y_N\) 的逐边单调性，也不需要 FNC signed 成本有正号。[BCR14]

## 4. 两项已支付的全实尺度误差

恢复原 \(w_R(z)=e^{-|z|^2/(2R^2)}\)、临界自由态及每个实 \(R\ge1\)。设
\[
q_R=\lambda_R^2/V_R,\qquad
c_p=\sqrt2/p_D,\quad p_D=\tanh^2\beta_c,
\qquad
\theta_R=(105\sqrt3)^{1/6}(2q_R)^{1/3}.
\]
用同一 \(Z\) 定义
\[
\mathcal A_R=E_P[Za_K^2/V_R],\quad
\mathcal T_R^\partial=E_P[Za_Kb_K/V_R],\quad
\mathcal B_R^\partial=E_P[Zq_K^\partial/V_R].
\]
则 \(\mathcal R_R=\mathcal A_R+\mathcal T_R^\partial+\mathcal B_R^\partial\)，各项非负，而且
\[
\mathcal A_R\le c_pB\theta_R,\qquad
\mathcal T_R^\partial\le2c_pB\,315^{1/8}\sqrt{\theta_R},
\]
\[
0\le\mathcal R_R-\mathcal B_R^\partial
\le\varepsilon_R
:=c_pB\bigl(\theta_R+2\,315^{1/8}\sqrt{\theta_R}\bigr)
=O(BR^{-1/6}).
\]
原矩输入及 Hölder／Cauchy 每个常数在完整独审逐式核过；最后速率使用既有原 Gaussian \(q_R\le C/R\)。此误差不需要 Binder 缺额塌缩，也不需要正的选择质量。固定 \(B\) 时沿所有实 \(R\) 消失。[BCR15–20；独审第 5 节]

定义 \(\Xi_R\) 为同一原 \(Z/V_R\) 加权、两个互异同色外部分量同时接触根边界的质量和，但去掉其 \(h_Dh_{D'}\) 因子。于是
\[
p_1^2\Xi_R\le\mathcal B_R^\partial\le\Xi_R,
\qquad
\mathcal B_R^\partial\le\mathcal R_R
\le\mathcal B_R^\partial+\varepsilon_R.
\]
RPF 的合法充分方向进一步给出 \(\mathcal J_R\ge p_D^2p_1^2\Xi_R\)。一个大接触分量并不足够，必须有两个 distinct same-color 分量。BCR 没有证明真实 IRM 权重下 \(\Xi_R\) 的正下界，也不能从这一根路线衰减反推出完整 \(\mathcal J_R\) 或最优 predictor 的上界。[BCR21–23]

## 5. 真实 source weight 和 FNC 组合

有限图中的几何权重仍先保留内部两条整数电流、实际 \(j\)、两个原 ordered pairs，再求和。生成 prior 的 \(G_{ab}\) 只与第一电流 source partition 一次相消，目标 prior 不变；外部两真空给出 \(Z_0(G\setminus K)^2\)。边界对响应的总 normalizer 是原 \(V^2Z_0(G)^2\)，目标 prior 自己的 \(V\) 已在其定义内。在无限临界模型使用实际 \(\Theta_R(K)=E[Z\mid K]\)，不写无限 partition quotient，也不假定有限盒 cap 阈值连续。[BCR24–25]

同一原权重下 FNC 的恒等式是 \(\mathcal R_R=\mathcal C_R+\mathcal M_R+\mathcal Q_R\)，其中 \(\mathcal C_R\) 有符号，\(\mathcal M_R,\mathcal Q_R\ge0\)。因此
\[
-\mathcal Q_R\le
\mathcal C_R+\mathcal M_R-\mathcal B_R^\partial
\le\varepsilon_R.
\]
只有在明确给定固定 \(B\)、固定 corridor 及 \(\delta_R\to0\) 的族上，既有 \(\mathcal Q_R\le c_pB\sqrt{\delta_R}\) 才给出 \(\mathcal C_R+\mathcal M_R-\mathcal B_R^\partial\to0\)。每项采用同一个 gate。FNC 的有限四环负成本校准没有变成临界 \(\mathbb Z^3\) 的负渐近结论。[BCR26–28；FNC 完整已审定批次](../input/first-current-fk-and-native-variance-comparison/README.md)

## 6. 临界通行与真正缺口

采用次序为：固定 marks 与有限 source；完整 current／colored 组件 localization；supported 完整根 atom；固定 hole 双零正概率条件化及外部真实核；每个固定实 \(R\) 恢复两个 summable ordered priors 与全部 Gaussian 权重；最后才让所有实 \(R\to\infty\)。Cylinder convergence 本身不支付非局部完整连接，固定 hole 正概率也不成为 growing-hole 的统一正概率。原实际 selector 在已构造的临界 law 上直接定义。[完整独审第 9 节]

本批已付的是根响应中剩余量的**精确识别和误差控制**。尚需在真实 IRM 选择权重下证明有用的边界对正质量及相应正响应；单独的正 \(m\)、未选择平均或改源模型都不够。BFV 与 WPV 的后续方差预算及 overlap 研究保持各自单独状态，不作为 BCR 新审定结论。原 fixed exponent、全网格唯一性、完整矩／OS／聚类和特殊共形部分仍未解决。

## 7. 完整证据、角色与并发保存

作者包原 46 绑定／47 resident；旧源准备原 89 绑定（27 resident、62 external）／28 resident；独审原 88 绑定（39 resident、49 external）／40 resident；作者接受原 23 绑定（5 resident、18 external）／6 resident。原绝对路径冻结全部保留；[逐项发布映射](../input/boundary-cluster-pairs-and-actual-root-response/root/original-binding-publication-map.json)核实全部 246 个原绑定，其中 177 个映射本批原样 resident，69 个引用本 unit 已发布的相同对象，没有额外复制旧祖先包或扩张旧阅读范围。[完整证据索引](../input/boundary-cluster-pairs-and-actual-root-response/README.md)

Root 完整接收正文、请求、逐式审查、来源／角色和执行范围，并分别记录候选、准备、全审与作者接受；root 包 9 绑定／10 resident。Reviewer 的两次 metadata 失败和五次显示裁剪均按其恢复记录保留；作者接受一次绑定显示裁剪已补齐；本批 root 接收与映射没有 metadata 非零退出或显示裁剪。字节检查不替代数学证明，未执行收到的 helper 或数学程序。

并发核对已确认本 unit 在前次 FNC 收据后保持同一远端子树；其他 unit 的新增提交只作只读元数据观察，未采用其未读新正文。正式发布采用实际最新父提交和 root/research/own tree，保持 13 个平等 peer、共享 research 条目、其余根条目以及本 unit 全部未声明路径；非 force 的 expected-parent 更新结果及固定提交全文核回另由实际 publication receipt 记录。旧后台是否完全停止仍未知，不以树未变化冒称停止。
