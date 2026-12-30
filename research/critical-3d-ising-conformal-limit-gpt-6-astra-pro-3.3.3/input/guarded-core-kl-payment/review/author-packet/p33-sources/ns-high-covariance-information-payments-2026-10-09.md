# Ising 3.3.1 — P33：支付高原始目标相关区域的整段信息成本

日期：2026-10-09 UTC。**SA、HC 两份完整数学稿均已通过独立非作者审阅；本文件初次写入时尚未发布。原始 O1–O5 全部开放。**

本批接续 [P32](../../../../core-occupation/p32-intake/sources/output/ns-guarded-information-ceiling-2026-10-09.md) 的原 NS 实际 source-information 路线。P32 已证明 covariance guard 下整段成本有限，并给出同一 H 假设族上的尺度对数上界。本批进一步支付两个明确部分：不增加 H 假设的目标邻接源抵消成本，以及同一 H 假设族上高原始目标相关区域的完整历史成本。后者在假设的 deficit collapse 情形下趋于零，并覆盖原 CR 中不要求目标邻接的全部源抵消查询及一类一般多源配置。

## 1. 原始问题、已有成果与未完成项

原问题 要求对实际三维最近邻临界零场 Ising 模型找到固定 \(\Delta_\sigma\) 和常数 c，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}
       \sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
沿全部实数网格 \(a\downarrow0\) 收敛到同一个非高斯共形场。原范围为 \(1/2<\Delta_\sigma<1\)；已有更窄的必要范围不构成指数存在证明。

| 原义务 | 现有结果的可用范围 | 当前缺口 |
|---|---|---|
| O1：固定纯幂与单一归一化 | 选定尺度、susceptibility 或固定 smear 归一化，以及若目标存在时的必要限制 | 未证明固定指数、固定幅度或消除慢变因子 |
| O2：完整 S′ 收敛与所有 Schwartz 混合矩 | 已核查紧性、非零归一化切向极限及相应子列混合矩 | 未证明规定归一化下无子列的唯一完整极限 |
| O3：同一规定极限场非高斯 | 原 NS 有严格 source-extinction、响应信息下界和多项部分成本支付 | 未给正的临界非高斯幅度；本批仍未支付整个必要信息成本 |
| O4：全套 OS、欧氏不变性及 clustering | 归一化切向极限已有直接欧氏对称、全平面反射正性论证 | 规定完整场尚未构造，全目标的合取尚未建立 |
| O5：分离点光滑层级、归一化 S2、全部 Möbius 协变 | 归一化切向极限已有分离解析矩代表 | 未证明规定固定幂场的特殊共形协变及完整层级 |

详见 [当前计划](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/research-plan.json)。条件定理、局部核算、改策略后的记录法、有限图回归和独立审阅标签，均不能替代上述最终义务。

各 unit 地位平等。开始接续时的 [13-unit 只读图谱](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/continuation-frontier-p26-2026-10-08.md) 及 [P32 有界导航](../../../../core-occupation/p32-intake/sources/input/peer-audits/p32-bounded-peer-navigation.md.txt) 保留各自实际阅读范围。本批对 .3.3.2 的 TIP 作有界但完整的指定来源接入，不声称重新全文审计所有 unit 或所有后续提交。

## 2. 第一项支付：原 NS 的目标邻接源抵消 sector

完整稿：[SA](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-source-annihilation-information.md)，244 LF。沿原 NS 和原 CR 观察时间 \(\nu\)，保留完整 Gaussian 四标记、原 target prior 与实际密度
\[
 R_{1,k}=\frac{g_{H_k}(S_{1,k}\triangle xy)}
                    {g_{H_k}(S_{1,k})G_0(x,y)}.
\]
令 \(U_k=S_{1,k}\triangle xy\) 为实际第一色 shifted source。选择可预测查询：其边 incident to x 或 y，且 \(U_k\) 为空或等于该边的边界。两种情形分别表示某一个可能回答会留下 vacuum shifted remainder；并未提前观察那个回答。

对任意初始标记事件 A，证明
\[
 \boxed{\quad
 \mathcal C_A^{\rm ann,incident}
 \le 12\,\Gamma(A)\log\frac{1+t}{t^2\rho},
 \qquad t=\tanh\beta_c,\quad 0<\rho<1 .
 \quad}
\]
\(\Gamma\) 是 proper 第一色有限测度的初始四点边缘，质量 \(3-2\delta\le3\)，所以无 A 选择的成本至多 \(36\log((1+t)/(t^2\rho))\)。

证明有两个必要步骤。空 shifted source 时，改变后的 odd probability \(q\le p\)，prospective covariance guard 支付原 even probability 下界 \(1-p\ge\rho/(1+t)\)。当 shifted source 为查询边界时，方向相反，\(q\ge p\)，所需原 odd probability 下界为
\[
 p\ge\frac{t^2\rho}{1+t\gamma-\rho(1-t^2)}
       \ge\frac{t^2\rho}{1+t}.
\]
各自使用正确方向的 Bernoulli KL secant。其次，每条查询边只删除一次，固定两个目标最多关联 12 条边；在实际 proper 第一色测度下积分这个逐记录计数即可。没有使用总查询次数的期望、晚时 source-denominator 矩、detour 矩或两色独立替换。

此估计适用于全部固定实数尺度，不要求 H。与旧 CR 的必要对数下界组合时，才保留原 IP-H 及 retained crossing mass 假设。一般非邻接源配置的支付不从这个计数推出。

## 3. 第二项支付：高原始协方差目标承载的完整历史

完整稿：[HC](../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-high-covariance-target-information.md)，318 LF。定义原完整 Gaussian 的
\[
 a_R=\Theta_R/R^3,\qquad
 \pi_R(x,y)=w_xw_yG_0(x,y)/V_R,\qquad
 \varrho_R(x)=w_xF_R(x)/V_R.
\]
这里 \(a_R\) 是有限尺度幅度，未更换原模型或最终场的归一化。

首先，将初始四点测度对生成标记 a,b 求和，三个 Wick pairing 精确给出
\[
 \boxed{\Gamma_{R,xy}\le\pi_R+2\varrho_R\otimes\varrho_R.}
\]
右边是质量三的上界测度；没有把实际 \(\Gamma_R\) 当成乘积概率。

在完全相同的既有 IM-H envelope 上，对
\[
 B_R(u)=\{G_0(x,y)\ge u\},\qquad A_Ha_R<u\le1,
\]
证明
\[
 \boxed{\quad \Gamma_R(B_R(u))
 \le C_H\bigl[a_R/u+(a_R/u)^2\bigr].\quad}
\]
H envelope 把该事件限制在
\[
 1+|x-y|_\infty\le R(A_Ha_R/u)^{2/3}.
\]
同一 envelope 在零点及 \(u\le1\) 保证这个半径至少为 1；因此格点取整、闭阈值以及重合目标的 onsite 质量全部保留。原 pair 的质量用短距离相关函数壳层和估计，得到 \(O(a_R/u)\)；endpoint product 的质量用 Gaussian 边缘上界估计，得到 \(O((a_R/u)^2)\)。

P32 的 GI 已在任意实际 terminal covariance 至少为 \(\rho G_0\) 的原观察时间 \(\sigma\) 上证明
\[
 \mathcal C^\sigma_{B_R(u)}
 \le\int_{B_R(u)}\log\frac1{\rho G_0(x,y)^2}\,d\Gamma_R .
\]
与上面的质量估计结合，
\[
 \boxed{\quad
 \mathcal C^\sigma_{B_R(u)}
 \le C_H\bigl[a_R/u+(a_R/u)^2\bigr]
                   \log\frac1{\rho u^2}.
 \quad}
\]
支付对象是这些初始标记上的**整段实际历史**，包括真正读到的 crossing answer。没有用小事件质量重新归一化，也没有假定 post-answer likelihood 仍不超过 crossing threshold。

## 4. 磁饱和来源与趋于零的实际成本

既有 [磁饱和稿](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md) 的通用式 (6) 是
\[
 \delta_w\ge\frac{3V_w}{4W_w^2}.
\]
本批完整读取并独立核查所用接口。其历史状态仍是明确的 self-review；没有补造旧审阅。所用证明只需 bounded symmetric weighted Lee–Yang、paired product、全零点 Cauchy–Schwarz 与 tilted mean 的确定性上界，不依赖该旧稿后面的 mesoscopic 分离、susceptibility、CJN 或 planar magnetic 结论。

对固定完整 Gaussian，有限截断的 magnetization 误差至多为系数尾质量，二、四阶矩随之收敛；在未除以矩的缺陷不等式中传极限即可。次序保持为固定源截断、outer free volume、固定 R 移除源截断。结合已有 Gaussian 归一化，
\[
                          \delta_R\ge c_0a_R .
\]
这仍是尺度相关的下界，不能读成正的极限 deficit floor。

设在同一 H/IP-H 族上，条件性地有 \(\delta_R\to0\)，写 \(J_R=\log(1/\delta_R)\)。对任意固定 \(q<1\) 的正幂阈值 \(u_R=d\delta_R^q\)，上述完整历史成本变成
\[
 \mathcal C^{\nu_R}_{B_R(d\delta_R^q)}
 \le C_{H,d}\delta_R^{1-q}
       \left[2qJ_R+\log\frac1{\rho d^2}\right]=o(1).
\]
这比所需的 \(o(J_R)\) 更小，但只支付指定初始区域；并未断言存在这样一条 collapse 族。

## 5. 原 CR 的全部源抵消与一般多源证书

令 \(\Lambda_R=\delta_R^{-\theta}\)，\(0<\theta<1\)。GKS 直接给出
\[
 g_H(U)g_H(U\triangle xy)\le G_H(x,y),
\]
从而在实际查询前
\[
 R_{1,k}\ge \frac{g_{H_k}(U_k)^2}{G_0(x,y)^2}.
\]
原 CR 只有在 pre-query \(R_{1,k}\le\Lambda_R\) 时才读取下一回答，所以
\[
 G_0(x,y)\ge g_{H_k}(U_k)/\sqrt{\Lambda_R}.
\]

源抵消时 \(U_k\in\{\varnothing,\partial e_k\}\)，当前图仍含该查询边，故 \(g_{H_k}(U_k)\ge t\)。于是原 CR 中**全部**这种查询都位于初始区域 \(B_R(t\delta_R^{\theta/2})\)，不再需要 incidence：
\[
 \boxed{\quad
 \mathcal C^{\nu_R}_{\rm ann,all}
 \le C_{H,t}\delta_R^{1-\theta/2}
        \left[\theta J_R+\log\frac1{\rho t^2}\right]=o(1).
 \quad}
\]
这个较强结论使用 H-collapse 条件；SA 的 all-real 常数支付保持其独立范围。

更一般地，对固定 \(0\le\alpha<1-\theta/2\)，所有满足
\(g_{H_k}(U_k)\ge\delta_R^\alpha\) 的实际查询，累计成本为
\[
 O_H\!\left(\delta_R^{1-\alpha-\theta/2}
             [(2\alpha+\theta)J_R+\log(1/\rho)]\right)=o(1).
\]
一个具体充分条件是：当前删边图 \(H_k\) 中存在边界等于 \(U_k\) 的有限边集，其长度至多
\[
 L_R=\left\lfloor\frac{\alpha J_R}{\log(1/t)}\right\rfloor.
\]
逐边 GKS 给源相关函数至少为 \(t^{L_R}\ge\delta_R^\alpha\)。这允许一般非空、多源配置；证书必须使用当前保留的边，原晶格上已删除的短路径不能充数。

例如取 \(\theta=1/2,\alpha=1/4\)，相应 high-G 区域的整段成本为 \(O_H(\sqrt{\delta_R}[J_R+\log(1/\rho)])\)，而所选 finite-boundary 证书的长度可达 \(J_R/[4\log(1/t)]\)。这只是具体参数实例，不增加新的典型源几何假设。

## 6. 精确剩余缺口

原 CR 的 core 与 jointly long-and-extreme tail 保留
\[
 \mathcal C_{A,\rm core}^{\nu_R}
 +\mathcal C_{A,\rm tail}^{\nu_R}
          \ge\theta n_AJ_R-O(1).
\]
在 \(B_R=B_R(\delta_R^{\alpha+\theta/2})\) 中，这两个非负分配的和被已付 whole-history cost 支配，因此
\[
 \boxed{\quad
 \mathcal C_{A\cap B_R^c,\rm core}^{\nu_R}
 +\mathcal C_{A\cap B_R^c,\rm tail}^{\nu_R}
          \ge\theta n_AJ_R-O(1)-o(1).
 \quad}
\]
这里 \(n_A\) 一直是原 A 的 crossing mass；没有声称新补集的成功质量与它相等。这是在非负成本中移除已付部分。GI 已在固定 R 证明整体有限，也排除了无穷减无穷。

补集中的每个实际查询都满足小原始目标相关、小 shifted-source correlation，并且没有上述长度的当前图证书。它们的**时间积分平均上界**仍是缺口。P33 没有估计这种补集的频率，没有支付整个 original source-routed core 或 rare-answer 尾，也没有排除 H-family collapse。下一步仍须在这个同一记录法、原权重及原假设族上得到更强的实际累计上界或正的实际捕获证书。

独立 challenger 仍为固定 L、原无条件 plane-count q 下的细计数 KL。其源权重、未归一化 dense 子测度及 outer volume → R → L 次序不变；本批没有新增 fine-count entropy 结论。

## 7. TIP 接入、来源范围与审阅

TIP 固定来源 commit 为 1234c931550c853691e306f335d25ef4360f3d4b。其 .3.3.2 正文 1085 LF、完整 final review 261 LF 已由 root、native 及本 unit 非作者审阅者分别全文读完。source index 250070 B 的全字段及全部内嵌文本由 allocation 全文读取；这不记为 root、native 或本 unit reviewer 对整个 index 的全文阅读。最终 review 比内嵌旧 prefix 多出的 51 LF 也按实际读者分别登记。

TIP 确实已证明新的 first-priority 记录法、proper shifted laws、critical passage 及源质量恒等式。SA 的次应用使用它的独立记录法和 empty-or-pair 不变量，得到整个 source-annihilation sector 的 guarded 常数支付；无 guard 的 normalized overlap local-TV 至多 12，对应 overlap transverse 部分至多 24。这个 24 不是 TIP 的完整 transverse occupation 上界。原 CR 的 capture 不因初始 currents 相同就转移给 TIP。HC 的主证明不依赖 TIP，也不依赖 SA。

本批 [完整独立审阅](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p33-information-payments.md) 共 117 LF，[审阅身份与范围](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/peer-audits/p33-proof-review.json) 共 321 LF，逐一覆盖 SA1–21、HC1–29、全部未编号推论、critical passage 和源使用边界。两稿作者均为 root、native；唯一非作者审阅者为 p26_review。没有数学或来源措辞修订。审阅、作者检查、文件 hash、结构 checker 和发布回读各记实际完成事实，不互相替代。

Root 本批 primary 阅读为官方 Newman–Wu v3 的 weighted-Ising 概述、Definition 6、Theorem 7 陈述及完整 Proposition 13 product 论证，以及 ADS v3、ADC v4 的明确指定片段。没有声称全文审计这些论文，没有把同行或作者的 primary 阅读归给独立审阅者。具体范围、原始不可变身份与历史账本保存在 [P33 总来源记录](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/p33-source-information-payments.json) 及其链接记录。

## 8. 远端连续性、验证与发布状态

本批开始写入前的只读基线 main 为 cce9f458cf4749f9f6a5b2d727e9d521c6702ce5，tree 为 e2fb46dc04ff7840bdff043ed5622e3e23511cc1。own subtree 为 6a20b9db3533caedb7f9bc26a72b7dccadfc14d7，与 P32 receipt c3faf49c7d5bb97fff747c245015a236a4799f15 完全一致；1268 个 canonical 文件无增删改。其他 unit 在这两次快照间的 203 项 blob 变化全部保留。磁盘的可再生 Python cache 不是 canonical 叶，不纳入发布。

只写 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro。每次内容提交和 receipt 提交都须重新读取真正远端父提交，检查 own subtree 和逐文件旧 blob，基于其完整 tree 创建提交，以 expected head 非 force 推进 main。不能用本地物化快照伪造 parent，不能覆盖相同 unit 的并发成果，不能复跑历史集成或 receipt 脚本。

本内容的数学证明无需数值、枚举或模拟程序。结构验证已通过：1281 个 canonical 文件、114 个当前记录、235 个 claim、65 个 source；764 个当前来源路径及 759 个 blob pin，3028 个本地 Markdown 链接、498 个 Markdown 文件，661 条依赖边、840 个声明路径，13 个负控制、10 组／46 项精确恢复材料。它只检查声明依赖、固定源字节、实际文件与链接、负例和恢复组，不构成证明。验证结果已写入 [机器记录](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-high-covariance-information-payments-2026-10-09.json)；内容提交、逐文件 immutable readback、全树差异和后续 receipt 状态只按实际发生的结果登记。

紧邻集成前的再次只读核查 main 为 c09e02d03b9eaff525c1b4a86efbad2700c62493（02:48:52 UTC），own subtree 仍与上述 P32 receipt 完全相同。首次集成在写入前发现报告名与旧报告重名，零文件变更后改用本批独立名称；旧报告未覆盖。最终新增 13 个文件，数学正文与完整审阅字节均保持冻结身份。

当前：两稿已完整独审、待发布。原始 O1–O5 全部开放。

