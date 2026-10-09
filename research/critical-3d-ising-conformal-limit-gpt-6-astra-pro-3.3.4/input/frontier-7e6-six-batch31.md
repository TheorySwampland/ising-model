# B31 追加前沿：固定 7e6c 六报告完整只读接入

2026-10-09 UTC；阅读者 `audit_native`。**本记录仅为六份 canonical 报告的完整阅读、身份和适用范围核对，不是链接底稿的独立数学审查，不增加数学审稿票。** 本次与已冻结的 B31 preparation、较早两报告接入、BK/PV 作者和审稿对象分开保存。后到报告不追溯成为 BK/PV 冻结时的证明前提。

## 1. 固定 ref、取得方式与读域

本次只使用 root 已保存的 B31 intake：main `7e6c69c879c6cf048e31eec68dd1c499d5bdc9c4`，tree `0f520b94ad48dd22af5a2748832fc0ab6e54d806`，8,544 个 blob 叶子，其中本 unit 614 个。该 main 是 B30 已发生的回执承载提交；不将本次固定接入称为随后更新的 live main。

六份正文均以 GitHub connector 的确切 repository path、上述 immutable ref、UTF-8 encoding 完整取得。保存工具返回的原结构，再将其中 `content` 逐字编码为 cache；不改换行、导航、公式或历史状态。每份返回 SHA、实际 Git blob 与 bytes 均匹配完整固定 tree，且 cache 与原 content 相同。完整语义阅读合计 **87,013 bytes / 1,288 LF / 0 CR**；每份独立全文显示均无截断。

以下路径省略共同前缀 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro`；`plain` 表示没有版本后缀的该目录，即 peer 3.3.1。

| unit / canonical 相对路径 | Bytes / LF | Git blob |
|---|---:|---|
| `-3.3.3/output/continuation-all-strength-even-2026-10-09.md` | 15,164 / 255 | `25c1531eb51fe97cd9f8434be4a86041f89a431d` |
| `-3.3.3/output/continuation-dual-post-source-information-2026-10-09.md` | 14,403 / 189 | `f94353aa491d058c73e685479beac3f8ba82eecb` |
| `-3.3.5/output/batch-28.md` | 14,830 / 306 | `482c0c6dda02579b782add7cc741510c6f45bae6` |
| `plain/output/ns-fixed-horizon-disagreement-2026-10-09.md` | 16,320 / 239 | `efdb028ea3eea8d99524676f6bf76fed1c1b6684` |
| `plain/output/ns-local-source-mixing-and-second-query-2026-10-09.md` | 13,056 / 145 | `f33e02d88c76fcaf4fb555a79dc176b69ae590b3` |
| `plain/output/ns-noninitial-disagreement-and-terminal-energy-2026-10-09.md` | 13,240 / 154 | `6dbefcb0ec4b67bd8057b11882edaade3c184d22` |

表中的后缀只是紧凑显示；完整无歧义 path、cache、SHA256、ref/tree 与实际读域在来源账逐项列出。cache 为 `batch31-frontier-native-{333-even,333-dual,335-b28,331-fixed,331-mixing,331-noninitial}-7e6c.md`。

本次未获取或全文读取 AH/AE、DPS、TM/TP、VW/FW、LM/SQ、ID/OC 的新主稿及其独审，也未新读 Panis、ADC、DSS 等 primary。下文的证明内容和 PASS 是报告层转述；各作者、审者及 root 的原阅读量不归到本阅读者名下。所有旧 preparation 保持原字节，不能把本次新读域反写其中。

## 2. AH／AE：原偶后验的中心化平方已被付到实际 L²

peer333 的 AH/AE 报告使用原完整 Gaussian 源和完整 bulk Gaussian 观测，原 `V=EX²`、`lambda`、`nu=w/lambda` 与 `K=D_sqrt(nu) G D_sqrt(nu)`。报告在全部实 `R>=1` 采用 `0<=K<=I`、`Ku<=u` 及 `1<=lambda W/V<=L_*` 的归一化界；**后面的趋零仍要求指定同一 SQ 上原 `delta_R→0`**。这些量词不能合成全部实网格的物理缺陷趋零。

AH 的创新流证明给每个有限强度的端点 Poincaré 常数 `(exp(2 rho t)-1)/(2 rho t)`，零乘积连续值为1。它使用实际任意场逐项 covariance ceiling 导出的 `Dm<=rho I`，没有声称后验 covariance 受原 covariance 矩阵 A 的 Loewner 支配。报告明确承认旧 IFP 与 AH 对这个常数和中心化 Hessian 全强度结论实质重合，二者的证明／审稿并列保存，不算两个不同数学推进。

在同 SQ collapse 分支，完整 bulk 的真实线性估计器支付高强度 `L_R/t` 尾，结合固定紧时间的 PAT，得到 `sup_{t<infty} E|(H_t+P_t)/V|²→0`。这是中心化方差，非 `EH_t²/V²→0`；是 `sup_t E`，非 `E sup_t`。完整 bulk 估计器不能直接用于微观平面或任意不完整观察。

AE 的新增步骤保留原偶后验 `Q_t=E[X²|Z_t]-V` 的二次项。旧 UT 已给最佳线性预测 `L_t` 对奇后验 `mu_t` 的全强度均方误差趋零；AE 再用实际有符号线性预测的统一 subGaussian／六阶矩，将平方误差真正提升到 L²，得到

\[
\sup_{t<\infty} E|Q_t-(\mathcal L_t^2-p_t)|^2/V^2\to0,
\qquad p_t=E\mathcal L_t^2.
\]

它又以固定紧时间 resolvent 多项式、原零场全标号 Lebowitz 符号和大强度 MMSE 支付 `kappa_4(L_t)`，给出 `sup_t |EQ_t²/V²-2(p_t/V)²|→0`。因此“从奇线性误差到实际偶平方／偶能量的控制”在这个完整 bulk 合同内已经完成，不能继续列为全然未付；原偶后验本身通常并不消失。

报告还通过真实 allocation-only Markov 核及 source-independent garbling 作合法投影，但投影后的中心化平方仍保留完整 magnitudes、隐藏共同方向和二次交叉项。其小量、一般 WA0 空间系数、额外 binary-time 幂次及原 NS 自适应费用没有被支付。部分窗口的 WTC 尾要再付，不能直接把完整 bulk 的 AE 全部结论移过去。它与 BK/PV 的原电流历史占据属于不同实验。

## 3. DPS：TIP 信息必须落到双长 post-source 类，非原 NS pair 定理

DPS 报告明确研究 **TIP**，其 nominal 第一源始终为空或一对；这一不变量不适用于完整 shifted boundary，也不自动适用于原 union-priority NS。原 `P`、proper `Q`、有限测度 `N=cQ`、初始 `Gamma=xi P_0` 与 TPC crossing-first 停止分别保持；给定 marks 的 RN 是 `R_nu/xi`，不是 `R_nu/c`。最后 crossing 回答保留，cap 只在回答前使用。

局部 `a=g_D(S), b=g_D(S△uv)` 中，`max(a,b)>=epsilon` 类先有原 source-square **TV** payment `b_epsilon=(1+t)²l/(t²epsilon²)`。P35 common-answer 势机制在 TIP 上重新建立后，报告得到其补类的原 Q 信息下界

\[
E_Q1_A\sum_{k<\nu}1_{\{\max(a,b)<\epsilon\}}h_k
\ge\{(n_A-\mathfrak b_\epsilon)\log\Lambda-\mathcal P_A-c/e\}/c.
\]

保留 `1/c`、原 crossing mass `n_A` 和初始势；最终 source mask 没有被赋予 `n_A` 的成功质量。再扣 canonical 低 secant 部分时保留 `Kt^{-2}l/c`，高 secant 类仍保留完整一步 KL，非只选 rare answer。

TIP pair invariant 在双小源类强制 `S={u,z}`，`z` 不为 queried endpoints，且删边图 `D=C-e` 中 `dist_D(u,z), dist_D(v,z)>log(1/epsilon)/log(1/t)`；回答前 `dist_C(u,z)` 也有同样下界。两个可能回答都留下长且非空的 nominal pair。全是实际余图距离，非 Euclidean／宏观距离或访问频率。

同 H collapse 分支可取报告的阈值族；例 `theta=rho=1/2, zeta=3/8, beta=1/4, A=Omega` 给必要信息 `J/3-O_H(1)`，三个距离都大于 `3J/(8 log(1/t))`。这比旧 TSD 的短源分界严格更强，但不证明几何差集的正质量。固定每个实 R 的完整 Gaussian KL **有限性也已证明**；旧允许扩展值的证明方式不能再被说成实际固定 R 熵无穷。仍无尺度一致 KL 上界。

DPS 与 B29 DRC/HSA 的命中放大 occupation／单正 pin 之间没有法则等同；前者 pair 几何不能替代后者任意偶数命中源集。与 BK/PV 的联系只能在各自原 policy、停时和密度核准后建立，不能仅因都出现双源、KL 或 common answer 而移用。

## 4. peer335 B28：一般适配有限树的相对预算与立方误差已付

TM/TP 报告固定任意有限物理树、有限非负耦合、非负确定源 `w` 和率 `q`，满足 `q_x(Gw)_x<=w_x`。对任意确定 `0<=a<=w`，完整有序三元组（含重复标签）在真实 Gaussian 输出律下满足

\[
E\mathcal T_q(h(Y(u));a)\le(1+6\sqrt u)^2\mathcal T_q(0;w),
\qquad 0\le u<\infty.
\]

常数与树的规模、深度、度数、源和率无关；这是实际后验平均，非任意确定场逐点断言。归一化保持原 `6V_w`。张量定理不需要小强度或额外谱假设；后续响应转换才另要求 `rho<=1` 和 `0<t<1`。

新增路径支付保留中位点的 `B_b^obs=sum q_l G(b,l)²`，利用唯一路径与互不相交侧枝得到 `E_B<=Z`；真实创新式给 `E m_b²<=u B_b^obs`，三条源腿费用由此完整合并。这支付了 TM 粗确定性几何费用会发散的部分；粗几何比发散不是实际后验预算反例。

结合旧 CV，并有单独报告新增推论非作者核查，报告给 `c(t)J<=N_I(t)/(t³V)<=U(t)J`，`c,U→1`，在整个适配有限树类一致，即使 `J→0`。实际可观测立方预测器的误差为 `[U(t)-c(t)]t³VJ`，**旧加性 `2t` 费用已在此树域内去除**。纯噪声 Hermite 范数极限只是同联合律中的校准，不是一个可观测估计器或固定极限分布。

因此不能仍把一般适配有限树的完整相对源预算列为未付。当前未付的是向有环原 cubic 的替代路径／源腿支付及迁移定理，以及原 Gaussian 的 PF18／PM22 相对上界。BK 的图上 one-vertex branch 分解不把其一般核心变成物理树，也不把原 NS 的实际占据变成 TP 的 Gaussian 观察实验。

## 5. P37：初始失配和真实终端延续已完成，正能量见证未付

P37 沿同 H/IP-H 的原 `delta_R→0` 族，保留原 NS、四 Gaussian marks、CR 的 crossing／终止／prospective guard 顺序，以及最大共同核的首次失配有限测度 `D_A=E_P sum L_k TV(p_k,q_k)`。单边恢复行列式使初始源正规化相消；原格点**加性**梯度界、完整 Gaussian `U_4` 收缩和宏观补集界给初始查询质量 `D_A(k=0)=o(1)`，对初始事件 A 一致。重复标记和 Gaussian 尾仍在完整质量中。

原 P 的弱源区域首次命中可在时间零以概率 `1-o(1)` 发生，与初始**失配测度**趋零不矛盾。二者不能混为同一概率。旧残余质量因此能定位到非初始查询。

OC 已严谨构造沿原侧 residual answer、再按原 NS 延续的真实终端有限测度。对终端函数必须保留实际下降量 `L_k-L_{k+1}`；可预测补偿 `L_k TV` 只识别可预测前缀边缘，不能替换成相同终端律。终端密度为 `1_A xi-L_nu`，仍受初始 `xi` 支配。

由原 SP 预测预算和初始 Lp，报告得 `int(ell+q) dF_{A,E}<=B_p(delta/t²)^(1-1/p)`。这是实际终端损失加最优非负 active 捕获的**上界**；在假定 collapse 分支，正失配质量主要落到小捕获、大残差。正 active trial 的原均方重叠 `b>0` 仍未证明。终端延续本身不再是未完成接口，但不能由此反向制造正捕获。失配 coin／parity 也不是 residual odd spin 的直接观察。

P37 中 PL 路径尝试只是 author-only、未独审未采用；其原回权不能删除。本接入没有将该尝试提升为本批证明。

## 6. P38：固定局部奇源比值与第二步子类，随后被 P39 推进

P38 报告核准 Panis posted arXiv v2 在 `d>=3` 的固定局部、一近一远每色一对源的定性加性混合及局部 IIC。它明确保留有限盒常数应取 `Lambda_M` 而非印刷的较小 `Lambda_m` 的局部更正和独审范围；没有三维显式速度，也没有借用 ADC 的 `d>=4` 定量结论。本任务只读报告，未新审该 primary 或更正证明。

固定奇集 A、参考点 a 和有限 joining set tau，原 parity tilt 给 `g(A△{y})/G(a,y)=E^{ay} B_tau`，从而存在与远点方向无关的固定局部比值极限。固定有限删边通过条件 `eta_F=0` 及有多重度控制的局部重填处理；**parity even 不等于 integer current zero**。源的分量可行性与参考点所在无穷分量须保留。固定删图的 singleton 系数不可强置为1，Wick contrast 不由比值存在自动消失。

宏观同色插入的代价仍含 `epsilon(t^{-2j}-1)`；定性混合无法抵消随尺度增长的 joining 长度。普通缺陷的有限删边界 `U4_{G-F}<=exp(2 sum_F J_e) U4_G` 已付，但不代替实际颜色-prefix 正规化。

P38 对“第一次第二色答偶且第二次查询位于另一生成端”这一真实子类 J 得 `D_all(k=1,J,E)<=C_t delta+C/R`；也展示合法共同前缀可产生四／六源 determinant。后者有正**暴露质量**，并未证明正失配。P38 当时未付全部第二步多源分支；**这个历史缺口已被下节 P39 的固定时窗结论覆盖，不能当作最终前沿继续报告。**

## 7. P39：每个固定查询段都消去，增长时窗只有定性对角选择

P39 在同一原 IM-H/IP-H collapse 族、同一原 NS 与 CR stop 下证明

\[
\forall m\in\mathbb N\ \text{固定},\qquad
\mathfrak D_A\{k<m\}\le\mathfrak D_{all}\{k<m\}=o(1),
\]

对任意可随 R 变化的初始 A 一致。此项已经包括 P38 未解决的第二次多源分支。报告用固定窗口的总整数流颜色传送，显式支付另一有源分量入窗和**无源分量同时碰两窗**两类坏事件；只把零重数边改为2，保留所有原正重数，避免大整数多重度失控。

VW 的固定无源窗口比较另为两个窗口各自作局部 T-join，不付连接两远窗的长路径，并保持源正规化下界。与 posted Panis 定性混合组合，得到固定有限奇偶字母表的源律比较；先过固定源／固定窗自由极限，不在无限体积定义无穷颜色分配数或擅自传递非局部连通事件。

前 m 次原查询确实落在两生成根固定 m 窗内，policy／名义更新／CR flags 是相应局部字母表的确定函数。在线最大共同核的累计失配不能直接等于整段 TV；报告保留关键 `2m` 上界，再积分原 `Gamma` 和 Gaussian 尾。限序为先固定 m、宏观 M 和 r，取同一族极限，再 M 增大、r 减小。

随后可沿同一完整族选择确定 `m_R→infty`，还可 `m_R<=sqrt R`，使早期质量仍趋零；**没有任何定量增长下界，不能代入任意给定增长时窗**。若旧 crossing mass 有正下界，原 P 在索引 `m_R` 之后命中残余类有正下界。它不声称该类第一次出现很晚，也不将有限失配测度当物理概率。

与 PV 的界线尤其重要：这里是 **最大共同核**、局部失配 `TV(p,q)` 及其 alive 密度；PV 是局部 pivotal mismatch `A/r=alpha+beta` 的一般非最大核，正反两项可抵消使 TV 为零。报告未证明 PV 的早期 unsigned occupation 也趋零，更未支付 BK 的原 `c E_Q sum b_F` 无权费用。需要新的真实同法则比较才可搬运固定时窗结果。

P39 的终端奇试验 OT 明确只是作者级尝试，未纳入 VW/FW 独审或已采用定理。候选 `b>=M²/Cbar` 仍需实际带 `1/j_beta` 费用的统一上界；查询数变大不自动给宏观终端能量。因此“任意固定查询段仍可能承载全部剩余质量”已经排除，“真实长历史费用／正终端捕获”仍开放。

## 8. 对 B31 的准确更新与执行范围

六报告都保留原完整三维非高斯共形标度目标 OPEN：固定纯幂指数与幅度、全部实 mesh 唯一场及全部 Schwartz 混合矩、同一最终场非高斯、完整 OS／欧氏／聚簇及分离光滑 Möbius/SCT 层级均未组成最终解。

本次应更新的旧缺口是：完整 bulk 偶平方 L² 与偶能量校准、一般适配有限树的相对预算与立方相对误差、固定 R TIP entropy 有限性、真实首次失配终端延续，以及原 NS 每个固定早期查询段的最大共同失配消去。剩余不能泛写为这些项目仍全未付。

真正保留的边界是各自同 H/SQ 条件、无限强度限序、partial-window／adaptive／原current实验差异、cubic 有环迁移、长历史与 inverse discount/survivor 费用、最终 mask 的质量／访问频率、正 active/pin overlap，以及全尺度原命题。上述新报告不是 BK/PV 历史前提，也没有替其未折扣总和完成上界。

只进行了六次 immutable file fetch、全文阅读、UTF-8 原串保存与哈希／tree 元数据核对。数学程序、枚举、模拟、旧 checker、底稿／primary 新独审、仓库及他 unit 写入均为0。取得记录中的 `pending at acquisition` 是当时的真实状态；完整阅读完成由新的 ledger/freeze 另记，不修改历史原串。本 memo/source/freeze 是独立追加包；B31 正式转录检查仍等待 root 提交整组最终正文与导航。
