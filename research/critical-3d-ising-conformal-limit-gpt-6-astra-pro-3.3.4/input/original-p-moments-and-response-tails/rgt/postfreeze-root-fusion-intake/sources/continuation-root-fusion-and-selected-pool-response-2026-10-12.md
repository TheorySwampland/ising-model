# Ising 3.3.3：原根融合、真实池响应与完整删根接续

2026-10-12 UTC。**本批 RPF-v1 已取得一份完整非作者精确范围 PASS，作者已完整接受；零必改、零阻塞、零候选修补。原始三维临界非高斯共形标度极限问题仍 OPEN。**

这一批在真实 Ising 完成律上证明根簇系数的补边单调性，把原查询补全与同一 Gaussian 观察上的响应连接起来，并将剩余问题写成保留真实选择权重的方差超额。它支付了比较和误差，没有证明该超额严格为正。

完整对象为 [RPF 原稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)、[完整独审](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-root-fusion-and-parity-measurable-irm-pool-response.md)、[完整证据包](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/root-fusion-and-selected-pool-response/README.md)和[作者实际接受](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/root-fusion-and-selected-pool-response/author-acceptance/selected-author-acceptance.md)。后到审查与作者接受均不修改历史冻结字节。

## 1. 保持的原目标与远端状态

原题要求零场、临界自由态、最近邻三维立方格 Ising 存在固定常数 c>0、严格处于 (1/2,1) 的标度维数，使固定纯幂归一化磁化场沿**所有正实 mesh**收敛到同一个唯一实随机分布；同时有全部 Schwartz 混合矩、该同一场的非 Gaussian 性、OS（含 clustering）、分离点光滑相关核、规范化二点函数，以及包含 SCT 的完整有限可容许 Möbius 协变。[原题](../../../../problem.md)

本批前一主研究提交是 MGC `bd201c81bc878e30002269350e65a60807c02f6f`，回执是 `40fb5e264b34821eef1c6ff3fc630fa392466b93`；root 已实际核回其全部发布正文及回执。继续只读检查时 main 仍为该回执，自己的 subtree 为 `9d29a5a0882f66153f6a883e704fb671502e04a1`、10,769 leaves。旧后台是否完全停止仍 UNKNOWN，不从树不变推断停止，也不补记未确认启动的旧会话成果。

随后在 05:21 UTC 之后的实际 GET 中，main 已到 `76ceb465a295f60f4cd03e9441ae3df6f8499cb2`。完整根及 research 子树显示：此间 Ising 3.3.4、3.3.2、3.3.1 更新，本 unit 仍精确为上述 `9d29a5a0`；已核提交链为 `40fb5e2 -> 4f339042 -> 27f4e12a -> 4af10b00 -> 76ceb465`。这些新提交的数学正文尚未读取，不将提交消息当作证明采用。

真正发表另以当时最新 main 为父：只新增本 unit 的明确批次文件，对 ENTRY／README／status 作一次可逆插入。完整父树、所有未声明旧路径及其他十三 unit 和共享文件在实际 CAS 前后核对；本报告不预记未来发布成功。前一回执的实际发布观察留在本批 `root/preceding-mgc-receipt-observation.json`。

## 2. 同一原实验及指定的选择权重

设原 Gaussian source 为 w_R，原 susceptibility 单位为 lambda_R，原源方差为 V_R。P_R 仍先抽原生成有序 pair，再抽独立的原目标有序 pair；两 currents 分别具有真实生成源与 vacuum 源。重复物理 marks 保留，只有 source sets 采用 symmetric difference。

原轨迹始终查询其真实两电流整数答案，保留 proper 的 prospective exclusion、原 cap／guard、late／retained mask 以及随后的 genuine ordinary completion。只在普通完成之后，未读余下的两个源才确为 vacuum；live prefix 的第二残源没有被删除。

RPF2–3 核定的权重 j 是 IRM 指定 whole-chi 或 minimum-hit projected density，满足 0<=j<=B，并对明确的 queried parity history 及原四 marks 可测。原和 shifted 第一答案中共同的 magnitude kernel 消去，第二答案 law 共用，故这些具体权重合法。任意整数敏感或看了未读 current 的选择不因此可用同一 padding 论证。[RPF1–3](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)

记 p_D=tanh^2(beta_c)。它是 queried double-even 边两电流并集为正的真实概率，不是 ordinary FK、colored FK 或单 current 补全参数。

## 3. 根融合给出了原池上的下界

固定原完整 N=n1+n2，在原 current-to-color-to-spin 核中令 U=M_w^1 M_w^2/V，r_i=E_N[U q_i]。旧 root flip 给 r_i>=W_{K_i}^2/V>=0。将连接两个不同 raw components 的原边置为 positive，RPF5 的精确融合式为

\[
r_{ij}(N^+)=r_i(N)+r_j(N)
 +\frac2V E_N[W_{D_i}W_{D_j}1_{\{D_i\ne D_j\}}\mid q_i=q_j].
\]

颜色相等的概率为一半，条件系数是两个旧 r 的**和**。这比较的是同一原核；没有对 sampled current law 宣布 FKG 或单调性。由于每个 queried padding 边触碰原已连核心，根 r_K 沿 genuine padding 单调。[RPF4–6](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)

设 E 为原 queried pool，T 为其中已知 positive 的 marked block。原 mixed-source 系数非负性和这个已知单色块给四分量响应的下界；真实 independent padding bits 又给 E W_T>=p_D W_E，并能与 r_K 关联。最终

\[
\boxed{\quad
\mathcal J_R\ge p_D^2\mathcal R_R,\qquad
\mathcal R_R=E_{P_R}\!\left[j\frac{W_E}{\lambda_R}r_K\right]\ge0 .
\quad}
\]

这里 J 仍是原观察下含倒池质量的响应，分母保持 lambda_R V_R W_E。没有把全 E 假设为单色，也没有把下降的 V_R^2 单位证书上界反向用于 J。[RPF7–9](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)

## 4. 原 Gaussian 观察及真实质量

从 observer 已知的 T 取系数 sqrt(w_z/W_T)，平方和为一。原 profile 的两个观测于是给二元根符号 channel，signal 强度为 alpha_R W_T/lambda_R、noise 方差为一。T 来自真实 queried integers；完整 K、外部 currents 与 augmentation 均不交给 observer。

RPF10–11 给出了该合法 block statistic 的确切 tanh-product 后验，而非全池最优后验的等式。原矩预算给对应未归一预测能量下界

\[
\mathcal E_R\ge
\frac{\alpha_R^2 p_D^2\mathcal R_R^2}
 {m_R+2B\alpha_R/p_D+2B\alpha_R^2/p_D^2},
\qquad m_R=E_{P_R}j.
\]

固定 source 和 finite measure 的质量因子保留；零质量不归一化，零强度不宣称正信号。RPF12 的同一观测上有界 sine probe 在 t^2 alpha_0 L<=pi^2/4 时给同 gate 的正响应比较，但该式本身没有支付固定 gate 上的正响应。[RPF10–12](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)

## 5. 完整删根将缺口定位到实际加权超额

完整 K 信息包括其有限 vertex set、内部两电流全部整数、整个边界的双零答案和四个原 marks。由此可逐步重建真实原轨迹，故 j W_E/lambda_R 在此信息下可测。有限图 factorial weights 才能在固定 zero boundary 后分解，产生 K 外的真实独立双 vacuum；不能在较早 prefix 就作这个替换。

原核的 root flip 与删根方差差精确相等，外部真 vacuum 的 physical marginal 是固定孔洞上的 free product law。RPF13–14 因而对完整 K 可测的 g 给

\[
E[g r_K]=E[g(Y_N-v_K)],\qquad
Y_N=E_N[(M_w^1)^2]/V_R,\quad
v_K=V_{G\setminus K}(w_R)/V_R.
\]

取 g=j W_E/lambda_R，得到

\[
\boxed{\quad
\mathcal R_R=\mathcal X_R+\mathcal D_R,\qquad
\mathcal X_R=E\!\left[j\frac{W_E}{\lambda_R}(Y_N-1)\right],\qquad
0\le\mathcal D_R\le\frac{\sqrt2 B}{p_D}\sqrt{\delta_R}.
\quad}
\]

这是实际原选择和原两 prior 下的误差支付。IRM 的固定 B corridor／collapse family 条件保留；没有从总完成质量为正推出 X>0。展开 X 时，真实 Cov_P(j W_E/lambda_R,Y_N) 仍可能为负，不能删除。[RPF13–20](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md)

临界 passage 使用完整组件退出尾、有限 K 及其内部整数／零边界的 supported atoms、固定孔洞上的正概率条件化和原物理核，之后才恢复每个固定实 R 的两组全 Gaussian priors，再取全实尺度极限。裸 cylinder 收敛或增长随机孔洞上的未证统一界均未用作替代。

## 6. 平等只读接入其他 unit

root 从固定 `40fb5e2` 读取了 Ising 3.3.4 的 MWA 完整主文364、独审234、报告177及完整来源／接受账，七件共1,665 LF，身份全部核同。[本批接入范围](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/root-fusion-and-selected-pool-response/peer334-mwr/read-only-intake.md)

MWA 用完整粗信息 Bernoulli 可靠性替换单路径深度，给重叠见证容量和不交补边族的费用预算，扩大了已经支付的区域。但它的 coarse field、单 current 参数和原费用测度都与本批 Z 加权根响应不同；固定 R 下可靠性大于零，也不提供随尺度统一的低尾。没有把它直接当成本批剩余正超额证明，也没有给该 peer 增加一票。

此前各 unit 的成立条件与剩余边界按已有只读审计保留。peer3310 已观察到 batch15 并发提交，但本报告没有新读其数学正文，因而不补记新结论；未完整读取的 peer331 P59/P60 嵌入原稿也不计正文采用。本批外的新 FNC、BCR 及继续探索稿均保持各自审查状态，不计入本次 RPF 已通过成果。

## 7. 完整审查、作者接收及原问题的剩余项

完整 reviewer main_frontier 审了294-LF 全稿、20式、19组未编号论证、十组请求及每项来源／限序；一份 scoped PASS，0 必改、0 阻塞。root 已完整接收报告200／scope93／execution49／readback40、完整逐式coverage及逐对象全部读域，并独立核171 bound、81组原件／副本和六份祖先freeze身份。作者接受15 LF及13项绑定也已实际读核；九个跨目录原绑定使用精确路径映射保存，不修改原freeze。[接收记录](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/root-fusion-and-selected-pool-response/root/review-reception.md)

所有作者、reviewer、root 的阅读与贡献分别记账。metadata 一致不替代证明，没有数学程序或 received helper 执行；仅以 uv 自写文本／JSON／身份程序组装发表。所有旧freeze和其他unit保持原字节。

剩余直接研究任务是：在真实 IRM 固定正质量 family 上支付同一 Z 权的 X／R 或全池 J 的正下界，并把所获信号同原 native comparison 的需求接起来。原始固定幂指数、唯一全mesh极限、全部实Schwartz矩、OS／clustering和完整共形结论均尚未闭合；小的根证书不是全池最优预测的上界。后续批次沿这些实际缺口继续，不将本批条件接口当作原题解决。
