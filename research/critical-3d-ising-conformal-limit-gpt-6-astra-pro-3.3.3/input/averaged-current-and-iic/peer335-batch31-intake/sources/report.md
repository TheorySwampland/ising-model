# 第 31 批：欧氏复管与原根对后验预算

Ising 3.3.5，2026-10-09 UTC。报告作者：root。本报告已完成正文采用审查；ET 与 RP 两份主稿各有一份完整非作者 PASS，最终来源与导航核验见报告独审。

**本批推进。** 将有限 Ising 模型的复解析控制从物理坐标的加权求和区域推进到欧氏虚部管，得到无观测数的方向／算子界；将实际后验四阶张量平方写成由初始能量精确归一化的根对平均，支付两个明确的逐根接口，并证明一个中间 Jensen 支付不能仅靠所给分量质量矩上界完成。完整原题仍为 **OPEN**。本批没有得到原三维尺度一致的相对四阶预算，也没有将有限图结果当作无限非局部分量律的构造。

完整正文与审稿分别见 [ET 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/euclidean-tube-source-bounds.md)、[ET 独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-euclidean-tube-source-bounds.md)、[RP 主稿](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md)、[RP 独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-root-pair-posterior-budget.md)。来源记录保留原始冻结身份、实际阅读范围、同行比较及上一批真实发布收据；[报告独审](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-31.md)与[绑定审计](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch31-source-binding-audit.json)构成后续无环验证。

## 1. 原始目标和已完成发布的基线

原始题面要求同一个三维临界自由态存在固定 \(\Delta_\sigma\in(1/2,1)\)、固定 \(c>0\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)
\]
沿全部实网格 \(a\downarrow0\) 在 \(\mathcal S'(\mathbb R^3)\) 中收敛，并对每阶、每组实 Schwartz 测试函数给出混合矩收敛。极限还要非高斯，满足完整指定的 OS 公理与聚类，具有分离点光滑核和固定纯幂二点函数，并对允许点域上的 Möbius 变换，包括特殊共形变换，满足同一场的共形协变。这些要求的合取没有被弱化。

第 30 批已真实发布到提交 554c225a37d738fe91c235387fdd20f64f05e7fe，实际父提交为 03cb5fa5c338000087be87598de93e48d2e1eb98。非强制 expected-parent 更新成功，13 份变更原文共 1,292,853 字节完成不可变读回；完整 own tree 为 4172adc408a88f9cdf5aff54839c8d34aeb4c714，含 527 blobs、6 directories、533 entries。其真实收据被本批来源完整保留，不从候选树身份倒推发布成功。

第 31 批首次远端核对在 06:38:42 UTC，main 为 bf2cccad2f78ffd78dd3220c8c25c2377d2be93a。相对已发布第 30 批增加两个其他 unit 的提交、29 条路径；完整本 unit 树仍逐项相同。旧会话后台是否完全停止、未发布工作是否恢复，仍均为未知。目录／提交元数据不构成所有当前 unit 的新全文证明阅读。

## 2. 本批采用对象与审查地位

| 对象 | 自然批号／开发缓存 | 实际作者与完整非作者审阅 | 本次采用范围 |
| --- | --- | --- | --- |
| ET：欧氏无零点管 | 自然 31／缓存 34 | root、scale_review24；complex_strip_review 完整 PASS | ET1–ET20 及全部未编号推导、退化情形、例子和范围 |
| RP：原根对表示 | 自然 31／缓存 35 | root、complex_strip_author；root_pair_review35 完整 PASS | RP1–RP10 及全部未编号定义、密度、极化、归一化、积分和星图论证 |
| NC／NQ 比较 | 自然 31／缓存 36 | scale_review24 完整读取两对同行主稿／指定独审 | 同一原实验的条件近完整窗口接口；没有增加同行数学审阅票 |
| SWQ 比较 | 自然 31／缓存 38 | root 完整读取同行 canonical 主稿 327 LF、独审 153 LF | 有符号受支持源和真实平方重建接口；没有增加同行数学审阅票 |

四份 ET/RP 主稿与独审均按冻结字节原样采用。历史正文中的开发编号、作者候选状态、排除自然 30 及“后续批号未定”等字样是当时记录；本报告才执行自然 31 的采用，不重写历史。ET 中旧 “SL” 指 spectral-component-mass-law，不能读成第 30 批新 repeated-slice 主稿。RP 独审保留的 scratch source 相对链接由本批来源内的精确 source 映射解释，不改写冻结独审。

报告本身只汇集下列已审命题及有来源的适用性比较，不提出新的短证明组。元数据检查、作者自检、阅读既有独审和本报告独审，均不增加 ET/RP 或祖先的重复完整审阅票。

## 3. ET：实方向不受限的欧氏虚部管

在有限零场 pair-ferromagnet、有限非负耦合、有限确定性观测集 \(I\) 和固定 \(q_i\ge0\) 上，保留 \(s_i=\sqrt{q_i}\sigma_i\)、\(A=\operatorname{Cov}_0(s)\)、\(\rho=\|A\|_{\rm op}\)。物理复场写成
\[
z=h+D_{\sqrt q}\theta,\qquad h\in\mathbb R^{\mathcal V}.
\]
虚部实际是 \(D_{\sqrt q}\operatorname{Im}\theta\)。DSS 的任意实场逐项协方差界与绝对向量二次型给出 \(\operatorname{Cov}_r(s)\preceq\rho I\)；没有使用一般不成立的 \(\operatorname{Cov}_r(s)\preceq A\)。ET4 支付
\[
\frac{|Z(h+D_{\sqrt q}\theta)|}
 {Z(h+D_{\sqrt q}\operatorname{Re}\theta)}
\ge 1-\frac{\rho}{2}\|\operatorname{Im}\theta\|_2^2.
\]
故 \(\rho\|\operatorname{Im}\theta\|_2^2<2\) 是无零点开管，闭内管 \(\rho\|\operatorname{Im}\theta\|_2^2\le1\) 的分母至少为 \(1/2\)。实部完全不受限。零 \(\rho\) 情形意味着全部相应 \(q_i=0\)，直接处理，不除以 \(\sqrt\rho\)。这是新的几何形式，未主张它普遍包含旧物理坐标 \(\ell^1\) 条带或逐点改善其常数。

对原非负源 \(w\)、确定性 \(0\le a\le w\)，令 \(F_i=E_0[X_w\sigma_i]\)、\(f_i=\sqrt{q_i}F_i\)。旧 CS 的非负双副本分子在任意虚部仍可先取模比较，再在内管除以分母。ET7–ET11 由此给出
\[
\|\operatorname{Cov}_{h+D\theta}(s)\|_{\rm op}\le4\rho,\qquad
\|\operatorname{Cov}_{h+D\theta}(X_a,s)\|_2\le4\|f\|_2,
\]
\[
\|\kappa_{4,h}(X_a,s,s,s)\|_{\rm inj}\le16\rho\|f\|_2,\qquad
\|\kappa_{5,h}(X_a,s,s,s,s)\|_{\rm inj}\le108\rho^{3/2}\|f\|_2.
\]
高阶一般式保留 \(4r^r\rho^{r/2}\|f\|_2\) 和各方向范数；独立辅助复变量允许方向重复，单一方向重复时还可用 \(r!\)。这里的 injective／多线性算子范数没有被换成完整 Hilbert–Schmidt 范数。

在逐项适配 \(q_iF_i\le w_i\) 下，旧 UC/PM/CM 等源—Schur 代数支付 \(\|f\|_2^2\le V_w\)，并在 \(I_*=\{q_iF_i>0\}\) 上给 \(\rho_*\le1\)。零 \(F_i\) 坐标仅从源张量的函数依赖中剔除；实际自旋／噪声法则保留。此步是旧代数的明确应用，不登记为新的 Schur 引理。

### 两个已证明的使用边界

ET15 的 \(P_n(z)=\sum_jz_j^2\) 及其向量版本在单位欧氏球上一致有界，但二阶导数的算子范数为 2、HS 范数为 \(2\sqrt n\)。所以单凭无维数解析范数界不能完成全部系数平方求和；该例不否定额外 Ising 分子结构可能有用。

ET16–ET17 的独立双 spin、\(w=(\epsilon^2,1)\)、\(q=(1,\epsilon)\) 使
\[
\rho=1,\quad \|f\|_2^2=\epsilon^4+\epsilon,\quad
\mathcal T_0=4(\epsilon^4+\epsilon^3).
\]
因此粗标量支付 \(\rho^2\|f\|_2^2\le C\mathcal T_0\) 无统一常数；但这个家族实际有逐场 \(\mathcal T_q(h;a)\le\mathcal T_0\)。失败的是所指定的中间支付，不是实际相对预算。

实际输出参数为 \(\theta(u)=us+\sqrt u Z\)，始终是实向量，故每次实现都在管内。ET19–ET20 中 \(u|I|+u^2\operatorname{tr}A\) 是从零点作直接位移估计的代价；它不是“输出离开管”的概率，也没有支付原尺度统一的 HS 平方。

## 4. RP：保留均值平方的初始根对测度

以下 RP 恒等式限于有限无自环图、有限非负耦合、非负源和固定非负率。RP 采用旧 NW/NL 的源加真空双电流之完整 union root component。重复端点只取消 parity source，标记根仍留在分量中。归一化分区函数为 \(2^{-|U|}\sum e^{H+h\cdot\sigma}\)，空集分区函数为 1。原根律 \(Q_k\)、源 \(X=\sum w_x\sigma_x\)、原 \(V\) 与固定 \(q\) 全部保留。

记 \(R_C(h)=r_C(h)/a_C\)，\(\delta^C=m-\widetilde m^C\)，\(B_{C,h}\) 为全图与诱导补图协方差之差，删去位置补零。令
\[
\mathsf B_C=D_{\sqrt q}B_{C,0}D_{\sqrt q},\qquad
\mathsf H_C(h)=D_{\sqrt q}[B_{C,h}-2\delta^C(\delta^C)^{\mathsf T}]D_{\sqrt q}.
\]
RP1–RP2 的任意实场微分恒等式给出
\[
\mathcal T_q(h)=4\sum_kq_kF_k^2
 \|E_{Q_k}[R_C(h)^2\mathsf H_C(h)]\|_{\rm HS}^2,\qquad
\mathcal T_0=4\sum_kq_kF_k^2\|E_{Q_k}\mathsf B_C\|_{\rm HS}^2.
\]
所有物理指标有序求和，包含全部碰撞。关键期望在平方内。

在每个有效根 \(q_kF_k^2>0\) 下，先取 \(C,D\) 独立服从 \(Q_k\)，再令
\[
g_k(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS}\ge q_k^2>0,\qquad
\Pi_0(k,C,D)=\frac{4q_kF_k^2}{\mathcal T_0}Q_k(C)Q_k(D)g_k(C,D).
\]
RP3 证明这恰为概率测度。其归一化是初始张量能量，权重后的 \(C,D\) 不再声称独立；\(\Pi_0\) 是辅助初始测度，未替代后验分量律或实际输出律。没有有效根时张量直接为零，不定义这些比值。

### 一个实际输出密度中的精确预算

令 \(P_t(dy)=p_t(y)\,dy\) 为原 \(Y_i=\sqrt{tq_i}\sigma_i+Z_i\) 的输出律。\(p_{C,t}^0\) 仅是辅助删图 likelihood：诱导补图的 Ising 信号加删去坐标的零信号纯噪声。所有密度定义于同一 \(\mathbb R^{\{q>0\}}\)。RP4–RP5 得
\[
\frac{\mathcal Q_4(t)}J=E_{\Pi_0}\Psi_{k,C,D}(t),\quad
\mathcal Q_4(t)=\frac{E_{P_t}\mathcal T_q(h(t))}{6V},\quad
J=\frac{\mathcal T_0}{6V},
\]
\[
\Psi_{k,C,D}(t)=
\frac{e^{-t(q(C)+q(D))}}{g_k(C,D)}
\int\frac{(p_{C,t}^0(y))^2(p_{D,t}^0(y))^2}{p_t(y)^3}
\langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle_{\rm HS}\,dy.
\]
四个商分母与一次真实期望中的一个 \(p_t\) 相消，留下三次分母。不能改为两个独立输出期望。初始核满足 \(\Psi(0)=1\)；后验核可能有符号，有限积分存在。原分母 \(6V\) 未改。

## 5. RP 已支付的接口与被排除的捷径

NW21 先乘回会随源变化的 \(V\)，再对 \(X+\varepsilon\sigma_k\) 极化，给出 RP6。逐项适配下，RP7 对每一个 \(F_k>0\) 的固定根支付
\[
E_{Q_k}q(C)\le1,\qquad
E_{Q_k}\big[q(C)^2+\Gamma_C(q)\big]\le2,\qquad
\Gamma_C(q)=\|\mathsf B_C\|_{\rm HS}^2.
\]
固定 \(h,q\) 极化 NW15 则给出 RP8 的实际加权 score 抵消：
\[
E_{Q_k}\!\left[R_C(h)^2
\{q(C)-\sum_iq_i(\delta_i^C(h))^2\}\right]
=\frac1{F_k}\sum_iq_i
\operatorname{Cov}_h(X,\sigma_i)\operatorname{Cov}_h(\sigma_k,\sigma_i)\ge0.
\]
该式只在保留 \(R_C^2\) 的原分量平均后成立，未声称逐分量控制，也未替换成零场质量矩。两项极化的新推导与旧 NW/NL 输入的来源、随源变化的归一化，都由完整 RP 独审手核。

RP9–RP10 的有限星图选 \(\theta=N^{-2}\)、中心源 \(w_0=\theta\)、叶源 1，\(\lambda=1+N\theta^2\)、\(q=w/\lambda\)。在明确指定的原中心根 \(Q_0\) 下，
\[
\frac{E_{Q_0}\|\mathsf B_C\|_{\rm HS}^2}
 {\|E_{Q_0}\mathsf B_C\|_{\rm HS}^2}\ge\frac N9,
\qquad
E_{Q_0}e^{s q(C)}
\le e^{5s/4+(e^s-1)/8}\quad\text{每个固定 }s\ge0.
\]
所以这些共同质量矩／指数矩上界不能支付统一逐根 Jensen 损失。此结论没有扩展到全部根、完整精确矩序列的任意泛函、实际总 \(\mathcal Q_4/J\)，更不是原三维格点模型的反例。RP5 的联合似然、初始 Gram 分母和后验 Hessian 收缩仍须共同处理。

## 6. 平等读取的同行接口：NC、NQ、SWQ

本批定向比较固定于 Ising 3.3.3 的 d52d55600b8c7fb810ba9b6d0dac05c7bffeb707（NC/NQ）和 03cb5fa5c338000087be87598de93e48d2e1eb98（SWQ）。它们确实保留原单副本 Gaussian 实验、完整 Gaussian 源、原 \(V,\lambda,q=w/\lambda\)，不是只研究别的 allocation 模型。

| 已读接口 | 实际条件与支付 | 对当前缺口的边界 |
| --- | --- | --- |
| NC1–NC20 | 在指定 UT/PAT SQ、协方差／红外输入、假定 \(\delta_R\to0\) 分支和确定性近完整窗口下，全有限强度中心化条件方差控制；保留直接正源协方差区间 | NC7 由实际四阶预算推出方差控制，不能反向使用；固定强度绝对收敛没有相对于 \(J\) 的速率 |
| NQ1–NQ26 | 全源平方后验由窗口内源最佳线性预测器的中心化平方逼近；高阶矩支付明确 | 随机平方不能未经第四矩／一致可积控制替换成全源最佳线性预测器的平方 |
| SWQ1–SWQ21 | 同一条件分支上，对每个确定性、有符号、\(|b|\le w\)、支持在实际观测集内的源，保留原 \(V\) 的全强度结论；使用 WTC 真实反向密度、UT envelope 和既有多项式／矩机制 | 受支持 covariance vector 为 \(K_Iu_b\)；不等同一般部分记录的全源向量 \(P_IKu\)，也没有支付 \(J\)-相对张量 |
| SWQ23–SWQ30 | 明确同记录源尾方差常数，及无需 deficit-collapse 的全实 \(R\)、有限 \(t>0\) 真实平方重建界 | 近完整结论与先冻结 NC/NQ 重叠，NC 的直接区间在该处更细；强观测重建接口仍未处理 RP 的两份删图先验 |

近完整条件是 \(\operatorname{Var}(X-X_I)/V\to0\)，不是观测数多或遗漏点比例小。条件分支的存在尚未证明；所有有限强度覆盖依照各稿先固定强度上限取尺度极限、再送上限至无穷的量词。SWQ28–SWQ30 的独立全实界另按其原量词使用。

同行的实际反向 channel density 是实质输入，但与 RP 的两份诱导补图 likelihood 不是同一密度对象。删除观测而保持原先验，也不同于 RP 的诱导补图先验加零信号。已读结果没有给 \(p_C^2p_D^2/p^3\)、\(g_k^{-1}\) 或 \(\Pi_0\)-加权抵消的现成比较；不据此断言后续组合不可能。

NC/NQ 两对正文及指定审稿由 scale_review24 完整读取，共 713 LF；root 完整读取其比较、source、freeze。SWQ canonical 正文与指定独审由 root 完整读取，共 480 LF；其相对早期冻结稿仅有两行导航插入，原作者／审稿字符串均逐字节核对。没有将 metadata fetch、完整树目录或读取审稿判词计作新证明票。dev36 source 中 “two polarized payments” 的短语只按其实际 RP1–RP7 阅读范围解释，不添加 RP8 阅读或审查。

## 7. 下一步的具体数学任务

第一条可继续的路线是 RP5：保留初始均值平方和一个实际输出积分，寻找联合 likelihood 与 Hessian／score 的可积分抵消。RP7 的质量矩和 RP8 的单分量加权抵消可以作为准确接口，但其向 \(\Pi_0\) 联合权重的传递尚须证明。仅作 Jensen 或分别放大两个删图分母，会抛掉本批特意保留的初始能量结构。

另一条路线是在 ET 的欧氏解析结构中保留更多初始张量信息，支付 HS 求和与原 \(\mathcal T_0\) 的联系。泛函球上界和粗标量 \(\rho^2\|f\|^2\) 已有明确失败例，不能把它们写成隐藏假设。

原题更后的固定非零非高斯幅度、固定纯幂指数、全网格唯一极限、完整混合矩和 Möbius／特殊共形协变仍各有缺口；即使取得当前相对预算，也须按既定桥接命题逐项继续，不能宣布原问题自动解决。开发 37 的新探索及任何后到 Brownian-flow 建议不属于本批采用或审查对象。

## 8. 冻结、执行与发布边界

报告全部正文、ET/RP采用边界、同行比较与前次真实收据已经非作者 batch31_report_review 完整核对并给出 PASS；第一阶段审查为 14785 bytes / 114 LF，SHA256 ee65272a62409be116c4de030dbaa44bbf4466cd734ec9ab5da8a8aaff442074。没有必须修正项。最终 source／导航／逐字复制另由同一非作者作完整性复核；两阶段是一份报告审查流程，不增加 ET、RP 或同行完整数学票。

本批仅计划新增 ET/RP 两对主稿／独审、报告、报告独审、来源与绑定审计，共 8 个文件，并更新 5 份现有导航；其余 522 个旧非导航 blobs 按完整基线保护。自然提交前再次取真实 main、commit、root、research 和完整 own tree，发现同 unit 差异即停止覆盖；只在实际父树上叠加本 unit，非强制 expected-parent 发布并对全部 13 条变更作不可变原文读回。

未运行数学程序、枚举、模拟、数值或符号验证器，未运行旧 checker。Python 只经 uv run 用于文本、JSON、字节、身份、链接和树完整性；没有执行同行附带 helper。旧冻结正文、其他 unit、根 guide 均不改。所有失败与真实修复动作保留于 source，不能用树相等推断旧后台已终止或旧未发布内容已恢复。
