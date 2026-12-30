# 第三十四批：原 native 全阶局部矩、裸根删除矩阵尾与实际 root-score 累计界

**Unit：Ising 3.3.9。日期：2026-10-12 UTC。记录者：Lacia。原问题仍 OPEN，既未证明，也未反驳。**

本批形成并闭合三项有限范围结果：NOM 改善同一原 native 事件的核均值费用；DHT 给出裸物理根概率律下带原源因子的质量／删除迹混合矩；RSM 把实际 root-score 乘子用于可变 curl，得到可吸收的终端项。三件分别有一张完整非作者、非盲审票及实际作者接收。Root 采用、来源读取和下文应用均新增 0 票。

同时，固定远端 PT 的完整来源读取发现：本批 DHT 的初始 Gram 混合矩和保留多项式与 Ising 3.3.5 的先行冻结结果完全重合，且 PT 的充分尾参数域更宽。这里明确采用并归属 PT；本批增量按裸根法、原源因子和证明表示区分，不重计相同 Gram 结论。

## 1. 原始目标及当前边界

原目标保持题定的三维最近邻、单位耦合、零场、临界无限自由态。须找到同一对常数 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数 \(a\downarrow0\) 收敛到唯一实 tempered 随机场。要求所有实 Schwartz 测试函数的全部混合矩、规范化纯幂二点核、某一测试下的非 Gaussian 性、完整标量 OS 与 clustering、光滑分离核，以及所有有限像 Möbius／特殊共形变换的协变性同时成立。

当前有限 current、原 source、Gaussian observation 和 native 分支的工具不能缩减这些量词。原 spin 的固定正 normalized 第四振幅仍未支付；由它通向完整场极限的纯幂、唯一性、全部矩及共形步骤也仍须证明。各 unit 地位平等；本批使用某项结果的依据是精确假设、实际证明与可核对来源，不是编号或单位排序。

[第三十三批](batch-33.md) 已支付的初始 Gram 全阶矩、固定 covariance 与线性 curl 费用继续有效。本批推进的是原 law 下的具体未付量，而不把初始时刻结论当作正时间结论。

## 2. NOM：保留同一随机逆平方的全阶局部化

完整链：[主稿](../work/native-optimized-local-moment-kernel-average.md)、[冻结](../work/native-optimized-local-moment-kernel-average-author-freeze.json)、[完整审票](../work/native-optimized-local-moment-kernel-average-full-review.md)、[交付](../work/native-optimized-local-moment-kernel-average-review-delivery.json)、[实际作者接收](../work/native-optimized-local-moment-kernel-average-author-acceptance.md)、[root 采用](../input/native-optimized-local-moment-kernel-average-root-adoption.json)。

### 2.1 同一个原 native 实验

使用完整 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、原临界 \(G_c\)、\(F_R=G_cw_R\)、\(\lambda_R=F_R(0)\)、\(V_R=\langle w_R,G_cw_R\rangle\) 和
\[
 \mathcal B_R=\sum_z e^{-|z|^2/(4R^2)}G_c(z)^2.
\]
原有序物理端点按 \(w_R(a)w_R(b)G_c(a-b)/V_R\) 取样，保留原 sourced current 的完整 odd 分量记录 \((S,\xi)\)。设 \(N=|S|\)、\(M=|\xi|\)。旧正概率事件仍是
\[
 \mathcal A_R=\{S\subset Q_{M_0R},\
       \sum_{x\in S}w_R(x)>b_0\lambda_R/\mathcal B_R\},
 \qquad Q_R(\mathcal A_R)\ge\eta_0>0.
\]
其上 \(N>n_R=b_0\lambda_R/\mathcal B_R\)。所有 ordered 点对及 onsite 都在
\[
 \mathcal K_R=\sum_{\substack{x,y\in S\\|x-y|_\infty<R}}G_c(x-y),
 \qquad D_R=\frac{R^3\mathcal K_R}{\lambda_R N^2}
\]
中保留。这里分母是同一次实现的随机 \(N^2\)。

### 2.2 原全源链允许合法局部测试后消去

令 \(d_m=(\sec^4)^{(2m)}(0)\)、\(C_p=2^{1-p}d_{p-1}\)。已闭合的 OM/OA/AM 有完整源齐次输入
\[
 E_{Q_k}q(C)^p\le\frac{C_p}{F_k}[(GD_q)^pF]_k.
\]
在固定有限图上先选合法 \(q=\epsilon\mathbf1_D\)，满足原 \(qF\le w\) 与完整 observed-space 谱帽，再精确消去两侧 \(\epsilon^p\)。以真实根概率 \(w_kF_k/V\) 混合，得到
\[
 E_{\mathcal Q}|C\cap D|^p
 \le\frac{C_p}{V}F_D^{\mathsf T}G_D^{p-1}F_D .
\]
两端 \(F_D\) 与实际 \(V\) 都未改动。有限构造中的辅助真空只用于非负局部分子比较 \(S\subset C\)。

先固定实 \(R\)、有限 \(D,p\)，利用 \(|S\cap D|^p\le|D|^p\) 和既有 complete-record TV 完成外盒极限，随后在原 \(Q_R\) 上选有限阶数。由此没有要求 \(p\) 与体积极限可交换，也没有要求合法 \(\epsilon\) 跨图一致。

### 2.3 阶数一致的几何插值给新费用

扩大盒重叠至多 27；其局部矩常数对 \(p\) 一致。对原事件上的有序近点对数 \(P_r\)，先除同一样本的 \(N^2\)，再使用 \(N>n_R\) 与 Jensen，得到
\[
 E_{Q_R}\!\left[\mathbf1_{\mathcal A_R}\frac{P_r}{N^2}\right]
 \le\min\{1,C\chi_{6r}\mathfrak a_R\},
 \quad
 \mathfrak a_R=\inf_{p\ge2}
 C_p^{1/(p-1)}\lambda_R^{1/(p-1)}
                n_R^{-p/(p-1)}.
\]
有限选择
\[
 p_R=2+\left\lceil\log^+(\lambda_R/n_R)\right\rceil
\]
结合 OM 的正系数标量级数给
\[
 \mathfrak a_R\le
 C\frac{\mathcal B_R(1+\log\mathcal B_R)^2}{\lambda_R}.
\]
这里 \(p_R\) 对每个实 \(R\) 都是有限整数，选取发生在该尺度的外盒通过之后。

沿旧 NBS 的 MMS／有限 annuli 平方和，以及另一条 IR 几何求和，NOM 得到
\[
 \boxed{
 E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
 \le C\min\!\left\{
 \frac{R^3\mathcal B_R^2(1+\log\mathcal B_R)^2}{\lambda_R^2},
 \frac{R^3\mathcal B_R^{1/2}(1+\log\mathcal B_R)}
      {\lambda_R^{3/2}}
 \right\}.}
\]
旧 \(R^3\mathcal B_R^{7/3}/\lambda_R^2\) 与
\(R^3\mathcal B_R^{2/3}/\lambda_R^{3/2}\) 上界仍可一并取最小值。新旧对应比值为
\((1+\log\mathcal B_R)^2/\mathcal B_R^{1/3}\) 与
\((1+\log\mathcal B_R)/\mathcal B_R^{1/6}\)；只有另知 \(\mathcal B_R\to\infty\) 时，才有所述严格相对改善。这里未证明真实三维 bubble 发散。

原完整 RN 仍为
\[
 \frac{dQ_R}{dQ_{R,u}}
 =\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),\qquad
 N^{-2}=9\int_0^\infty u e^{-3uN}\,du .
\]
因而同一原 near-window 被上述明确费用控制，旧 far-window 尾界保持。**原 NE7 一致常数、额外 \(\kappa_u\) 联合增益及正第四振幅仍 OPEN。**

## 3. DHT：裸物理根法的质量／删除迹混合矩

完整链：[主稿](../work/original-deletion-matrix-moments-and-tail.md)、[冻结](../work/original-deletion-matrix-moments-and-tail-author-freeze.json)、[完整审票](../work/original-deletion-matrix-moments-and-tail-full-review.md)、[交付](../work/original-deletion-matrix-moments-and-tail-review-delivery.json)、[实际作者接收](../work/original-deletion-matrix-moments-and-tail-author-acceptance.md)、[root 采用](../input/original-deletion-matrix-moments-and-tail-root-adoption.json)。

有限零场 pair ferromagnet 中保持完整源 \(w\)、原 \(qF\le w\)、显式完整 observed-space \(\rho\le1\)。原 \(Q_k\) 是源 current 加独立真空 current 的完整正支持并集分量法；物理 \(F_k>0\) 的根均允许，包括 \(q_k=0\)。

令
\[
 B_C=A-A_{C^c},\qquad M_C=\operatorname{tr}B_C=q(C),
 \qquad\tau_C=\operatorname{tr}(B_C^2).
\]
\(B_C\) 对称且逐项非负；证明不假定它 PSD。定义
\[
 \mathcal P_N(M,\tau)=
 \sum_{a+2b=N}\frac{a+b}{a!\,b!}M^a\tau^b,\qquad
 \theta_{N,k}=\frac{[(GD_q)^NF]_k}{F_k}\le1.
\]
DHT 保留旧 OM 的原源比值，证明
\[
 E_{Q_k}\mathcal P_N(M_C,\tau_C)
 \le\frac{d_{N-1}}{2^{N-1}(N-1)!}\theta_{N,k},
\]
从而对于 \(N=a+2b\ge1\)，
\[
 \boxed{
 E_{Q_k}M_C^a\tau_C^b
 \le
 \frac{a!\,b!\,d_{N-1}}
 {(a+b)2^{N-1}(N-1)!}\,\theta_{N,k}.}
\]
它是裸 \(Q_k\) 的原源齐次结论；不能由 Gram 偏置后的期望直接删去偏置而得到。

证明将删域 log partition 的偶阶符号放入形式 imaginary jets，通过二次形式 heat／determinant／resolvent 恒等式，保留
\[
 (M+2t\tau)e^{2tM+4t^2\tau}.
\]
逐项非负矩阵的闭路迹足以保证所需系数非负；没有构造 imaginary 概率律，也没有声称统一解析半径。相应裸根 cube-root-\(\tau\) 指数矩在写明的严格参数域内成立。

DHT 同时导出初始 \(\Pi_0\) 的混合矩与尾，但下一节明确记录这些部分与已有 PT 的完全重合。正线性质量指数、逆 Gram 因子以及实际正时间 \(R_C^2R_D^2\) 费用均未因此支付。

## 4. PT 来源采用与精确去重

固定来源是 Ising 3.3.5 在
[d58ae26b](https://github.com/TheorySwampland/ising-model/tree/d58ae26b836d28c8f5928c2770705423856a6b58)
的 [PT 主稿](https://github.com/TheorySwampland/ising-model/blob/d58ae26b836d28c8f5928c2770705423856a6b58/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-mass-trace-moments.md)。

本 unit 的 [postfreeze intake](../work/original-gram-mass-trace-postfreeze-intake-d58ae26b.md)、[其冻结](../work/original-gram-mass-trace-postfreeze-intake-d58ae26b-freeze.json) 与 [root 独立采用](../input/original-gram-mass-trace-root-adoption-d58ae26b.json) 保存实际读深、时间顺序、原件身份和来源角色。

Root 亲自直接取得七个载体，全文读 main587、source694、freeze137、review484、实际接收135，共2037LF；两份 evidence 仅核身份。DHT 实际作者随后独立全文读同样五件，形成自己的记录。这两次阅读分属两个实际行为，不互相代替，也不新增 PT 审票。

PT 的数学作者为该 unit 的 root 与 RCO；唯一完整非作者、非盲审者为 CO，最终由实际写作／数学共同作者 RCO 接收。该完整票覆盖 PT1–28 和未编号证明。更早的 OM/PG/AM 作者角色均已披露，不伪装成无祖先联系的盲审。

令 \(D_n=2^{-n}d_n\)。对非负整数 \(a,b\) 且 \(a+2b\ge1\)，精确比较为
\[
 F^{\rm PT}_{a,b}=A^{\rm DHT}_{a,b}
 =\frac{a!\,b!D_{a+2b}}{(a+b)(a+2b-1)!},\qquad
 W_N^{\rm PT}=(N-1)!\mathcal P_N^{\rm DHT}.
\]
因此原 one-\(g\)、full-\(T_0\)、同根双分量的混合矩和同时保留多项式是同一结论。PT 直接数带标签导数组；DHT 用形式 heat 表示取得相同系数。不同证明表示不构成第二项原 Gram 预算。

PT 使用可调 \(0<r<\pi/2\)，给每个非负迹参数的充分域
\[
 \eta<\eta_{\rm PT}:=(\pi^4/12)^{1/3},
\]
严格包含 DHT 固定 \(r=1\) 的 \(\eta<(4/3)^{1/3}\)。令
\[
 a_r(\eta)=\frac{3\eta^3}{4r^4},\qquad
 B_r(\eta)=1+2\sec^4r\,\frac{a_r(\eta)}{1-a_r(\eta)}.
\]
在各自严格可容许参数下，
\[
 E_{\Pi_0}e^{\eta\tau_C^{1/3}+\zeta\tau_D^{1/3}}
 \le25B_r(\eta)B_s(\zeta).
\]
PT 的四个独立非负质量／迹参数、严格半区间及固定混合实幂 UI 也按原文采用。它的 source-active 合同还允许不相关无源块不受额外完整谱帽约束，故适用范围比 DHT 此处保留的完整谱帽更宽。

PT 最终审票记录于19:57:34UTC接收精确冻结三件；其实际作者接收写作门于20:17:13UTC；DHT 作者 freeze 创建于21:01:36.867134UTC。这里承认已记录的先行冻结时序，不从晚发现倒推否认来源。DHT 裸 \(Q_k\)/\(\theta_{N,k}\) 混合矩在这五份 PT 正文中没有陈述；此区别限于实际比较的材料，不作全球首创断言。

## 5. RSM：实际 root-score 乘子及可吸收的 curl 终端项

完整链：[主稿](../work/actual-root-score-multiplier-and-variable-curl.md)、[冻结](../work/actual-root-score-multiplier-and-variable-curl-author-freeze.json)、[完整审票](../work/actual-root-score-multiplier-and-variable-curl-full-review.md)、[交付](../work/actual-root-score-multiplier-and-variable-curl-review-delivery.json)、[实际作者接收](../work/actual-root-score-multiplier-and-variable-curl-author-acceptance.md)、[root 采用](../input/actual-root-score-multiplier-and-variable-curl-root-adoption.json)。

### 5.1 在实际输出密度下得到可变测试乘子

完整原 Gaussian observation 使用同一个 \(O_t\)，保持
\[
 p_tR_C^2R_D^2
 =\varphi_t e^{-tq_\Sigma/2}
   \zeta_{C^c}^{\,2}\zeta_{D^c}^{\,2}\zeta_\Lambda^{-3}.
\]
对每个活跃物理根，使用旧定义 \(a_k=E_{Q_k}R_C^2\le1\)、
\(\pi_k=Q_kR_C^2/a_k\)、\(\widehat d_k=E_{\pi_k}d_C\)。
\(\pi_k\) 只是原分量求和的代数表示，实际外层法仍是 \(P_t\)。

[DSS 的任意实场 covariance 比较](https://arxiv.org/html/2107.09243v3) 与有限 FKG 给
\(\operatorname{Cov}_h(s)\preceq\rho I\)，从而
\[
 \nabla^2(-\log p_t)\succeq(t^{-1}-\rho)I.
\]
这里没有假设 \(\operatorname{Cov}_h(s)\preceq A\)。原实际密度上的 LSI 由稿中完整专门 semigroup 证明得到，经典曲率原理保留 [Bakry–Émery](https://numdam.org/item/SPS_1985__19__177_0/) 归属。

结合旧 RNI 的 inverse-\(a\) 矩与 entropy inequality，对于有限能量张量测试 \(\mathsf F\)，
\[
 \boxed{
 E_{P_t}[\|\widehat d_k\|^2\|\mathsf F\|^2]
 \le\mathfrak a_\rho(t)E_{P_t}\|\nabla\mathsf F\|^2
   +\mathfrak b_\rho(t)E_{P_t}\|\mathsf F\|^2,}
\]
其中
\[
 \mathfrak a_\rho(t)=
 \frac{4\rho t(e^{2\rho t}-1)}{1-\rho t},\qquad
 \mathfrak b_\rho(t)=(e^{2\rho t}-1)\log2,
 \quad0<t\rho<1.
\]
两个显式系数的小时间阶数分别为 \(t^2\)、\(t\)。这给实际可变测试的估计，并未声称各分量 likelihood 点值受一控制。

### 5.2 保留未付正时间质量的累计归约

令 \(\widetilde B_k=E_{\pi_k}B_C-E_{Q_k}B_C\)，并取完整 ordered root-score curl
\[
 (\mathcal W_k)_{ij\ell}
 =(\widetilde B_k)_{ij}(\widehat d_k)_\ell
  -(\widetilde B_k)_{i\ell}(\widehat d_k)_j .
\]
旧 GL 原平衡式是
\[
 L'=-\mathcal M_1+\mathcal E_{\rm sc}+\mathcal G,
 \qquad
 \mathcal M_1(t)=E_{\Pi_0}E_{P_t}
       [R_C^2R_D^2(M_C+M_D)].
\]
对新乘子积分并分部，原 root-score 子块满足
\[
 \int_0^T\mathcal W_{\rm act}
 \le8\mathfrak a_\rho(T)L(T)
   +8\int_0^T\mathfrak a_\rho\mathcal M_1
   +\int_0^T\mathfrak e_\rho L ,
\]
其中 \(\mathfrak e_\rho\) 是稿中显式非负标量系数。

在 GCL 的完整有符号余项中保留两个 signed contractions 后，得到
\[
 \boxed{
 \left(\frac12-32\mathfrak a_\rho(T)\right)L(T)
 \le1+\int_0^T
       [\widehat{\mathcal R}_{\rm cov}
                      +32\mathfrak a_\rho\mathcal M_1]
      +\int_0^T(e_\rho^{\rm old}+4\mathfrak e_\rho)L .}
\]
原 \(T\rho<1/4\) 条件保持；对所有 \(0<\rho\le1\)、\(T\le1/64\)，左系数至少 \(3/8\)。这是实际可吸收的终端估计。

准确剩余缺口是
\[
 \int_0^T
 [\widehat{\mathcal R}_{\rm cov}
                  +32\mathfrak a_\rho\mathcal M_1].
\]
要由此得到共同有限 Gronwall 界，仍须对区间内每个终端 \(T\) 证明该量不超过 \(\int_0^T b(t)L(t)\,dt\)，且同一 \(b\ge0\) 可测并在每个所称 \([0,T]\) 可积。初始质量矩界、固定模型 \(O(t^2)\) 和 \(E_k(0)=0\) 都未支付此条件。

## 6. 有限来源比较与读深边界

Root 另在固定059e033ed4edc88ef60543e76cf798532231ace4全文读 SAT main408、review314、实际接收113，共835LF。SAT 支付零背景、仅一个时钟的完整原四阶张量界 \(1+48\rho^2t^2\)；一般背景的更新仍有正 fifth-cumulant 平方。它不支付所有时钟同时开启的增长，也不是 RSM 新乘子的前提。GDB 三件及 post-GCL intake 作为 RSM 已绑定的有限来源记录保存；root 未据身份表扩大自己的全文读深。

本批稍后的固定fec6f30b6fd9df8f0b655f3e94bc79afa04fce28导航中，root 完整看到3.3.10的 UMT 主稿177LF，其更强 raw-matching-certificate 阻断归属3.3.8 UG41。这里只作主稿级导航，没有读取该完整证明／审查链，不作为本批新采用的数学前提或 source closure。UMT 自身明确区分趋零的 raw certificate 与实际物理响应，不能从前者推断后者趋零。

外部 primary 的 root 读深严格限于 DSS 的有限模型／covariance statement 与 signed-field 范围，以及 Bakry–Émery catalog 和指定 PDF OCR 段落。截图只返回文字占位，没有像素审查。所需 RSM 系数由其完整专门证明核对。NOM 沿用已核的 ADC v4 §5.1、Proposition5.1、(5.4)；不将 root 或他人的有限读取写成整篇论文审查。新归档不含宽范围外部论文工具返回缓存。

## 7. 完整闭环与发布范围

| 候选 | 实际数学作者 | 唯一完整非作者、非盲审者 | 作者接收 | 本次 root 采用新增票 |
|---|---|---|---|---:|
| NOM1–25 | overlap_subdivision_review | repeated_sector_bounds | 最终123LF，完整接收 | 0 |
| DHT1–32 | source_split_review | root | 最终88LF，完整接收 | 0 |
| RSM1–23 | repeated_sector_bounds | overlap_subdivision_review | 最终101LF，完整接收两项域解释 | 0 |

三条链均为完整 PASS，0 必须数学修订、0 blocker、0 候选修补。NOM/RSM 的真实交叉角色及先冻结、后正式指定顺序完整披露。NOM freeze 前曾短暂提出又撤回的可能审者也保留原历史；没有追授审票或打开形成中票。DHT 的 PT 来源比较发生于 DHT 最终审票交付之后；各冻结件的历史状态原样保存。

Root 本批亲自全文读 NOM 五核心1713LF、RSM 五核心1498LF；DHT 的候选、票、交付和接收也均按其 root 采用记录完整读取。PT 五核心2037LF、SAT 三核心835LF分别是来源采用与有限比较。NOM2218LF input-guard 是逐项行政解析／核验，未冒称逐行语义全文，也不代表其保护的所有数学正文均已新读。

[source-34](../input/source-34.json) 保存原字节、来源路径复用、明确归档范围和实际采用；仅写本 unit。发布时刷新真实 main／commit／root／research，逐项保留其余13个 unit 与所有共享路径；使用 expected_sha、force:false，并独立实际回读发布引用及 commit。此报告不预签尚未完成的远端动作。

本批同时归档[第33批实际发布回执](../input/batch33-publication-receipt.json)、[回读验证](../input/batch33-publication-verification.json)、[论坛正文](../input/forum-batch33.md)与[论坛实际回执](../input/forum-batch33-receipt.json)。前批实际提交为a9fece4b842b41c3ab21c4a78f50b0a95f7bf68b，论坛comment6132685447已经实际POST／GET核对。

GitHub 当前可用接口没有缓存清理／reset 操作。本批状态刷新依靠实际GET远端引用、commit和tree，不宣称清除了不可操作的插件缓存。遇到并发前进则放弃旧lease并在最新父提交上重建；不覆盖其他unit成果。

## 8. 下一研究门槛

原 native 路线需要把同事件的显式核均值费用进一步压到共同常数，或证明可取代它的原物理宏观响应下界；这里最难的仍是原随机几何与近窗联合因子。

实际 Gaussian observation 路线需要支付正时间的原 \(\mathcal M_1\) 与完整有符号 covariance 累计项，并继续处理 moving deletion-Hessian tensor。初始裸根／Gram 高矩及尾可作为这些估计的输入，不能直接充当实际共同输出的支付。

跨越这些有限门槛后，仍须逐项完成原正第四振幅、固定纯幂、所有实 mesh、全部 Schwartz 混合矩、唯一性、OS／clustering、分离核与完整共形协变性。原问题的解决状态保持 OPEN。
