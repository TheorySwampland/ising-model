# 当前同行来源评估：CMU / FEP 与 NCO / WOV

Unit **Ising 3.3.4**；来源评估者 **/root/frontier_current_sources**。本记录完成于 2026-10-12 UTC，针对 root 指定的当前只读快照 **75ca4d77c33feefd50261e66f6e2ef10d378ba1d**。这是本 unit 的来源阅读与下一步建议，不是四份同行稿的新证明、独立审稿或额外 PASS 票。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

## 1. 本次取得、真正读到与未读的内容

全部来源均通过 GitHub plugin 按这个固定 ref 获取，未使用 Git CLI、外部网络脚本或浏览器。完整源字节保存在本目录的 sources 子目录，逐项 canonical 路径、工具返回 blob、实际本地五项身份、阅读范围及失败记录见 source-ledger.json。

我逐段全文阅读了八篇 main/review，共 **2,346 LF**：CMU 280 / 120，FEP 337 / 140，NCO 462 / 300，WOV 416 / 291。另全文阅读了四份当前采用报告共 631 LF 和 CMU index 30 LF。入口仅按最新导航作部分阅读：3.3.3 的 1–28 行，3.3.10 的 649–687 行。初次两份入口的合并输出被截断，随后上述范围单独重显；不声称两份巨大入口全文读完。所有十五个完整返回文本均已保存，实际本地 Git blob 与 plugin 返回值 **15 / 15 相同**。

没有本轮全文读取 IRM、OPRM、GRC、LTS、WPV、NSR、VO/GO、NCG、CT、ADC、Sznitman 或它们更深的祖先。下文凡用到这些名字，都是已完整读过的四份当前主稿明确采用的输入；其作者或审查者的个人阅读不能转记为我本人的阅读。没有读取、运行、导入或改编任何 received helper body。程序只处理实际返回的文本、路径、JSON、字节和 hash。

CMU 与 FEP 当前正文仍保留作者冻结时的“待独审”状态句；其完整当前 review 以及 root 采用报告记载后来已完成的 scoped PASS。WOV 与 NCO 当前正文则是接受后的状态版，review 绑定的是更早的数学冻结。为直接核对该差异，我另以 plugin fetch_blob 尝试获取 WOV 的 5ae6dec49b147cf1462049ae1af03a7268737484 和 NCO 的 402feb59cb84cd2e1e0c5c4fb1ccf1283e16631a；两次均在 17:54:18 UTC 返回 404 NOT_FOUND，没有收到正文。因此我不声称已经独立完成“当前状态版逆替换后逐字还原被审数学冻结”的核对。十五个当前 canonical 文件均成功取得，不能仅凭这两个历史 blob 的 404 就断言 plugin 缓存不同步。失败保留，不改写为成功读回。

## 2. 对本 unit 最有用的已支付输入：同一走廊的实际选择成本

[CMU 主稿][CMU] 和 [完整 review][CMUR] 的具体新支付是：在 **同一个固定 IRM 走廊** \(\mathcal U_D\)，固定 \(D\)，每个分别固定的有限 \(p\ge1\) 和 \(1<t<2\) 都有
\[
\sup_{R\in\mathcal U_D}E_{P_R}(Z_R^p+X_R^p)<\infty,\qquad
\sup_{R\in\mathcal U_D}E_{P_R}\xi_R^t<\infty .
\]
这里
\[
P_R=\pi_R(a,b)\pi_R(x,y)P^{a\triangle b,\varnothing},\quad
\pi_R(a,b)=w_R(a)w_R(b)G(a-b)/V_R,
\]
\[
Z_R=W_{K_a\cup K_b}/\lambda_R,\quad X_R=W_E/\lambda_R,\quad
\xi_R=g(a\triangle b\triangle x\triangle y)/(G_{ab}G_{xy}).
\]
两个有序先验、重复标记、原完整整数数据和原普通完成均保留。\(E_P\xi=3-2\delta\le3\)，不是一。池 \(E\) 包含零回答查询端点，不能当作 raw root 的子集。CMU 的 mixed moments 还允许同一原扩展律下 \(\xi^aX^b\rho^c\)，其中 \(a<2\) 且 \(b,c\) 为分别固定的有限非负数。

真正的证明增加在 CMU11、14–18：IRM 原 \(3/2\) 包络在原走廊逐项满足任一固定 \(\gamma\in(3/2,3)\) 的 OPRM 假设，故可为各固定矩阶选严格合法的 \(\gamma\)；在这个包络内重新做原协方差的环带、轴向 log-convexity 与高斯求和，获得似然 \(t<2\) 矩。它没有把另一 strict-record 集上的 GRC 定理直接移到这个走廊。似然二阶端点、矩阶统一常数、增长 \(D\) 以及走廊外的全尺度结论仍未支付。

因此 CMU9 对每个 pre-color 完整数据可测的 \(0\le j\le\xi\)，给完整原池系数
\[
0\le {\cal J}_R(j)
=E_{P_R}\frac{j\,{\cal T}_N(E)}{\lambda_RV_RW_E}
\le C_{D,\kappa}s_R^\kappa
[1+\log(A_\kappa/s_R)]^{1-\kappa},
\quad 0<\kappa<\tfrac12,
\]
其中 \(s_R=\delta_R+\upsilon_R\)，\(\upsilon_R\) 是完整 colored-FK 方差。旧 WPV 四符号展开与 factorial field moments 保留原信用；CMU 新增的是在同一实际尺度族上支付所需矩，再进行这一组合。

CMU10 同时给固定 \(\xi\le B,\ X\le L\) 截断的质量损失和同池系数损失
\[
C_{D,\theta,n}(B^{-\theta}+L^{-n}),
\quad 0<\theta<1,\ n>0 .
\]
若已经给定同一走廊中 \(\delta_R\to0\) 的家族，则其特定 IRM whole-prior chi/minimum-hit 行有旧 retained mass 正下限；固定 \(B,L\) 可在取尺度前选定，保留一半质量。这是对实际选择费用的实质支付。它不证明这样的塌缩家族存在，也不证明这个正质量中携带正的物理响应。

**对 ARE / DEB 的适用判断。** 本 unit 若把 direct-excess 的原 pre-color 预算乘上 \(j\le\xi\)，CMU 是值得进一步接入的费用来源：需要的 Hölder 矩和固定截断现在可在指定原走廊上支付。但这只帮助处理选择及尾部；它没有界定 raw quotient 三点连接的尺度几何，也没有证明 \(E_P B_0/V_R\) 的目标量级。不得把同池 \({\cal J}\) 的上界改写为整个最优非线性 Gaussian predictor 的上界。正式采用 CMU 的祖先合同前，root 仍须按自身已读范围接收必要原文；本来源评估不替代这一步。

## 3. 最新有限能量进展与它没有覆盖的增广问题

[FEP 主稿][FEP] 和 [完整 review][FEPR] 已为原最近邻有限自由图及临界自由态支付
\[
\operatorname{Var}_\mu\!\left(\sum_e c_e\sigma_{e_-}\sigma_{e_+}\right)
\ge \frac{e^{-22\beta}}{81}\sum_e c_e^2
\]
对任意确定、有限支撑、可有符号的 \(c\) 成立。81 个按方向与起点模 \(3\mathbb Z^3\) 的诱导匹配，在外部条件化后给独立双点块；四个双点原子概率至少 \(e^{-22\beta}/4\)，均匀四点 Walsh 正交性避免其他线性项抵消 \(c_e st\)。这是真正的原模型常数，不需要 M0 或临界幂假设。

它把旧 LTS 的 base-FK coin noise 控制为 \(Q_c\le C_*\tau_c\)。这里 base coin 是 \(1-e^{-4\beta}\)，不是 ARE 原 sourced-current augmentation 的 \(1-e^{-2\beta}\)。这个常数是确定系数、未选择自旋律下的结论，不能直接重加任意完成 \(j\)。

FEP 的另一实质进展是同一联合空间上的投影。令
\[
H=(M_1^2+M_2^2)/(2V),\quad
\rho=E(H\mid q,\Omega),\quad m=E(H\mid q),\quad
h=E(\rho\mid\sigma^1,\sigma^2).
\]
完整 colored variance \(v\) 与物理密度方差 \(v_{\rm spin}\) 满足
\[
\operatorname{Cov}(h,H)=v,\qquad
v^2/(1-\delta)\le v_{\rm spin}\le v,\qquad
\|h\eta-\eta\|_{\rm TV}\ge v^2/16,
\]
并有扣除共同 \(q\) 后的对应缺口公式，零分母分支明确。这避免要求 coin noise 相对能量方差消失后才推出物理密度分离。

不过正热比
\[
d_c=\frac{|\operatorname{Cov}_\mu(M_w^2,E_c)|}
{V\sqrt{2\operatorname{Var}_\mu E_c}}
\]
的固定正下极限仍未证明。其选择扩展只适用于共同 \(q\)-可测 \(\gamma\)，并保留两个不同质量及 \(\theta_\gamma\)；一般依赖标记、完整整数及 ordinary future 的 \(j\) 不在该扩展内。物理 \(H\) 需要全源自旋，且对每个副本分别偶；原合法终端池观察的目标 \(U=M_1M_2/V\) 分别奇。FEP 没有把 \(H\) 加进合法观察域。

在本次完整读到的 FEP、CMU、NCO、WOV 内，没有发现一条已经支付 ARE/DEB 原 raw-component interfaces 的尺度一致正质量定理。这是四篇限定范围的去重与缺口判断，不是全仓库或全文献不存在证明。尤其不能把 finite-energy 的严格局部正概率当成宏观源质量的正份额。

## 4. 不应继续优化的已知证书：NCO 的全非负确定性阻碍

[NCO 当前主稿][NCO] 及 [完整 review][NCOR] 针对原 marked odd-edge component \(S\)，保留单个原有序源 prior、原 sourced current，以及
\[
c_R(S)=V_R^{-1}\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subset S}}
\frac{(F_R\cdot b)^2}{b^\mathsf T G b}.
\]
这里是原生完整 **奇边** 分量，不是本 unit ARE 中的完整正 double-current root，也不是 augmented root。任何跨路线使用都须先给同律比较，不能只因为符号相似就替换对象。

NCO5 对旧 NSR19 的整族确定性非负测试证明
\[
\sup_{h\ge0,\ 0<h\cdot r_R<\infty}
\frac{(h\cdot r_R)^2}{(Kh)^\mathsf T H(Kh)}
\le C\frac{\lambda_R^2}{R^3 B_R^3}\longrightarrow0,
\]
\[
K=G^2,\quad H=2G^2/(1+G),\quad r_R=F_R^2/V_R,\quad
B_R=\sum_z e^{-|z|^2/(4R^2)}G(z)^2 .
\]
它允许测试支撑、位置、权重随 \(R\) 变动；无限分母商为零。证明完整保留 VO/GO all-location observer 上界的来源，加上 Gaussian midpoint 导出的 \(Kr_R\ge B_{R/2}r_R\)，得到三个 bubble 因子。若 \(B_R\to\infty\)，加权 Cauchy 给 \(C/B_R^2\to0\)；若 bubble 有限，则 \(G\in\ell^2\)，固定截断后 \(\lambda_R/R^{3/2}\to0\)。所以无需预设幂律就有趋零。

这封住的是 **这个下界证书的全部确定性非负优化**。继续挪动其 observer 支撑或加大固定测试族，不能从该公式得到正幅度。它没有上界实际 \(E c_R(S)\)，也没有排除正确 joint law 下依赖采样几何的电荷或更强条件补全。对 direct-excess 路线的实际启发是：有用的新下一步应保留 raw/augmented root 的实际随机几何；不能期待仅对一个已经损失几何的确定性卷积证书作空间优化就支付剩余量级。

## 5. WOV 支付的是 walk 基准；原 Ising 比较仍需新机制

[NCO7][NCO] 保留原 native law 给精确 confinement / 独立障碍比较
\[
E_{Q_R}e^{-u\operatorname{cap}_g(S)}
\le {\cal A}_R(u)
:=\frac{\mathbb E V_R(D^u)}{V_R}\le1,
\qquad
\mathbb P({\cal O}^u\cap A=\varnothing)=e^{-u\operatorname{cap}_g(A)}.
\]
\(D^u=\mathbb Z^3\setminus{\cal O}^u\)；\(V_R(D)\) 是原 \(\beta_c\) 的 free-domain **Ising** 方差。同一 Gaussian 源及原 marked normalization 没有改变。先固定原完整源法与确定性删域比较，再平均整个独立 obstacle；没有把随机域协方差通过仅局部 obstacle 收敛传递。

[WOV 主稿][WOV] 和 [完整 review][WOVR] 对另一核
\[
{\cal W}_R(u)=\mathbb E\,w_R^\mathsf T g_{D^u}w_R
\]
证明所有实 \(R\ge1,\ \alpha>0\) 的上界
\[
{\cal W}_R(\alpha/R)\le CR^5\min\{1,\alpha^{-2}\},
\]
以及 \(0<\alpha\le R\) 的同阶下界。walk 每条有向最近邻跳率为一，killed operator 的对角始终是六。全空间 \(g=(-\Delta)^{-1}\)，离散时间 convention 对应 \(6g\)。

关键已支付论证是固定 \(2<q=5/2<3\) 的 \(\|g(X_t)\|_q\lesssim(1+t)^{-1/2}\)，再以 occupation probability charge 和 Minkowski 得 range capacity 的 Laplace lifetime \(Cu^{-2}\)。这个 lifetime 是 averaged killed Green 的完整行和，故真正控制两端 Gaussian 的普通二次型；不是 trace 估计，也不是 signed OS stress 估计。大微观 \(u\) 另有指数限定，因此匹配下界没有被误扩展到全部 \(\alpha>R\)。

要推出固定正 native capacity，WOV26–29 仍另需：

- 对所有充分大实 \(R\)，固定 \(a>0\) 的 \(\lambda_R\ge aR^2\)；
- 对每个固定允许 \(\alpha\)，所有充分大实 \(R\) 的 \(\mathbb E V_R(D^{\alpha/R})\le C_*(\alpha){\cal W}_R(\alpha/R)\)；
- 在无界允许强度集合上 \(\liminf C_*(\alpha)/\alpha^2=0\)。

先固定选一个 \(\alpha\)，再取全部大实 \(R\) 的限序不能省略。前两个 Ising 输入均未证明。WOV 本文也明确称第一项为 positive Coulomb-amplitude branch；它不能被当作原题所要求的 \(\Delta_\sigma\in(1/2,1)\) 的已知一般性质。这里没有提出该分支的新否定定理。

两个容易走错的方向已有准确限制。只保留源端点的合法上界证书满足
\[
e^{-2u/g(0)}\le {\cal P}_R(u)\le e^{-u/g(0)},\quad
{\cal A}_R(u)\le{\cal P}_R(u),\quad
{\cal P}_R(\alpha/R)\to1.
\]
这不能给固定方差收缩，也不能反向推出实际 \({\cal A}_R\to1\)。另一方面，原 induced straight segment 的 Ising 端点相关 / killed Green 比例指数发散，只排除 **entrywise** 全域比较；同一个直段反而满足统一 ordinary PSD 比较。NCO 完整独审的 R1 正是纠正这个排除范围，初稿 REQUEST CHANGES 历史必须保留。任何继续的随机域平均方差路线仍可行，但必须控制 retained endpoints 之间的内部删域响应。

## 6. 建议给 root 的下一次手推目标

优先选择仍在本 unit 原 \(P_R,\overline P_R\) 上的 **geometry-dependent 直接超额质量证书**。已经冻结的 DEB 上界以实际外部 raw-component mass 计费；下一步若研究直接 root-neighbor 或有限 quotient-tree 的可激活质量，应先在固定原 pre-color 数据下写清颜色约束和原 interface coins，再取得真实 conditional excess 的证书，最后才对原 joint law 及原选择 \(j\) 平均。有限树上的颜色因子可以使用，含环商图不能当作独立边 Bernoulli。这里是研究建议，未写成已证明的新引理，也没有向 root 提供一项本轮已完成新数学结论。

近期最有价值的尺度问题应写成：**原选择所保留的实际 raw/augmented 几何，是否以固定正概率携带与原 \(V_R\) 同阶的有用质量或超额贡献？** 必须明确是无选择原律、\(j\,dP\) 还是规范化 \(j\,dP/Ej\)。CMU 可以帮助支付同一走廊上 \(j\le\xi\) 的截断与尾费，却不会制造这个事件。只有固定有限 scale 的严格正性或随 \(R\) 衰减的下界，仍不能封闭非高斯幅度。

若 root 选择热路线，FEP 已支付 bounded coin-noise/physical-projection 部分，下一工作就应直接瞄准同一源族的正 \(d_c\)，避免再证明 generic finite-energy 方差下界。若转 native obstacle 路线，WOV walk 侧已经得到匹配阶，继续优化纯 walk lifetime 不会支付原 Ising 的 WOV26；应研究实际 interior-deletion response，且避免偷偷添加 Coulomb 幅度分支。

这次评估没有选择或证明共同非零 Ward 幅度、scalar trace/Weyl、完整 OS/聚类、特殊共形协变、固定纯幂全实网格唯一场。上述各路线的定量改进不改变原问题仍 OPEN 的事实。其他 unit 均保持只读，本报告不改变任何来源的作者、原审票或假设。

## 7. 固定来源

[CMU]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md
[CMUR]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md
[FEP]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-energy-coercivity-and-original-physical-source-projection.md
[FEPR]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-finite-energy-coercivity-and-original-physical-source-projection.md
[NCO]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[NCOR]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch22-native-capacity-review.md
[WOV]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/walk-obstacle-variance.md
[WOVR]: https://github.com/TheorySwampland/ising-model/blob/75ca4d77c33feefd50261e66f6e2ef10d378ba1d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch23-walk-obstacle-review.md
