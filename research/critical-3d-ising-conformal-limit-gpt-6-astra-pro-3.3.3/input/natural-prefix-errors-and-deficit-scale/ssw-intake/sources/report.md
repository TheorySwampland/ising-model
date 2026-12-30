# 第125批：分离源窗口与原查询初段的无条件消失

Ising 3.3.3，2026-10-09 UTC。原始目标仍 **OPEN**。本批接在已实际发布并逐字核验的[第124批](../../../../output/continuation-capped-terminal-mismatch-2026-10-09.md)之后；新增一份主稿、一份完整非作者审查，祖先审查票为零。以下每个断言均限于其写明的原临界零场自由最近邻 cubic 模型与真实测度。

## 1. 本批采用的结果

SSW-v1 主稿与[完整审查](../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-separated-source-windows-and-original-prefix-loss.md)给出两个相连的改进。首先，固定有限源数、固定形状的源根窗口彼此远离时，同一条多源随机流在这些窗口的完整整数计数联合律趋于独立的局部 IIC 记录。其次，把这个局部结果在原四标记测度下积分，原 NS 的每个固定初始查询段的首次分歧质量趋零，不再要求旧 H/IP-H 或 deficit-collapse 假设。

SSW1 的对象是一个有全部 \(2r\) 个物理源的 current。每个窗口 \(F_h(z)\) 只含固定立方体内部的边，\(r,h\) 均先固定。令 \(\iota_h\) 为已存在的单源 current IIC 在该窗口的完整计数边缘，则

\[
 \sup_{\min_{i<j}\|z_i-z_j\|_\infty>L}
 \operatorname{TV}\!\left(
  \mathcal L_{\mu_{\{z_1,\ldots,z_{2r}\}}}
  ((n|_{F_h(z_i)})_{i=1}^{2r}),
  \iota_h^{\otimes2r}\right)\longrightarrow0 .
\]

证明使用 LOC 已付的固定奇自旋簇归一化相关分解。有限图上先写精确局部 parity cylinder 公式，包含删除局部边后的配分函数与全部 \(\sinh/\cosh\) 正规化，再把每个局部奇 Walsh 多项式代入 LOC。单对源极限识别每个非负局部概率；不对可能为零的有符号极限值作除法。给定 parity 后，完整整数计数由同一个逐边归一化核补回，因此 TV 结论保留全部计数。固定源的临界自由体积极限先于窗口分离极限。

## 2. 原标记积分及其费用

保留原 Gaussian \(w_R(z)=e^{-|z|_2^2/(2R^2)}\)、\(V_R=\sum_{a,b}w_aw_bG(a,b)\)、\(\pi_R(a,b)=w_aw_bG(a,b)/V_R\)，以及

\[
 d\Gamma_R=\xi\,d(\pi_R\otimes\pi_R),\qquad
 \Gamma_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a,b,x,y)}{V_R^2},
 \qquad \Gamma_R(1)=c_R=3-2\delta_R\le3 .
\]

物理标记的重复与相近扇区均在原总质量中计算。令 \(\mathcal S_L\) 表示四标记两两相距大于 \(L\)，\(A_R=\sum_z w_R(z)^2\)、\(N_L=(2L+1)^3\)。SSW13 证明

\[
 \Gamma_R(\mathcal S_L^c)
 \le 6N_L\,\frac{A_R}{V_R}
       +12N_L\,V_R^{-1/2}.
\]

这里使用 Lebowitz 的三个配对上界和实际 \(\pi_R\) 的端点边缘；跨配对标记的费用由自旋 Cauchy–Schwarz 给出。只需原临界 susceptibility 发散即可使固定 \(L\) 的右端消失。已付 SG 下界还给出全实 \(R\ge1\) 的 \(V_R\ge cR^{13/3}\)，从而两项分别为 \(O_L(R^{-4/3})\) 与 \(O_L(R^{-13/6})\)。这些是可用于本估计的下界，并非已识别的临界指数。

在每个实际固定 tuple 上，比较的是 \((ab,\varnothing)\) 与 \((ab\triangle xy,\varnothing)\) 两条真实原/shifted 双流，使用同一原名义 NS 规则。共同的第二色完整窗口联合律直接张量加入；无需假定它在窗口之间独立，也没有改动实际历史中的第二色源。

## 3. 查询编号及完成测度

对每个固定 \(m\)，旧 FH 已付的在线共同质量不等式给系数 \(2m\)，原名义源传播把前 \(m\) 个查询及其 prospective edge 局限在根 \(a,b\) 周围的固定窗口。把实际停止旗标、最后一个越界答案和 absorbing padding 都看作同一记录函数后，SSW15 得到

\[
 \mathfrak D_A^R\{k<m\}
 \le 12m\,\varepsilon_{m+1}(L)
       +6N_L\,A_R/V_R+12N_L/\sqrt{V_R}.
\]

先固定 \(m,L\) 令全部实数 \(R\to\infty\)，再令 \(L\to\infty\)，所以每个固定初段的质量都消失。该上界对初始事件 \(A\) 以及原实验允许的确定性 cap/guard schedules 一致。系数 \(2m\) 沿用在线耦合估计，没有改成整段最优耦合的单一 TV。

进一步存在一个确定性的全实参数选择 \(m_R\to\infty\)、\(m_R\le\sqrt R\)，满足 \(\mathfrak D_A^R\{k<m_R\}\le1/m_R\to0\)。它由对所有实 \(R\ge R_j\) 有效的固定 \(j\) 阈值构造，不依赖假设某个 collapse 子列存在。本批没有给出 \(m_R\) 的增长率，也未证明任意预先指定的增长查询段。

对 P45/BFA 的实际原侧 answered completion \(\mathcal H_{\mathcal E}\)，任何完整未来记录上的分数 \(0\le F_k\le1\) 均满足
\[
 \mathcal H_{\mathcal E}(F\,1_{\{k<m_R\}})=o(1).
\]
证明先以非负性去掉未来分数，再只对可预测的查询编号限制使用条件补偿。因而 P45 的原
\(\chi_k=1-g_{H_k}(S_{1,k})g_{H_k}(x\triangle y)/g_{H_k}(S_{1,k}\triangle x\triangle y)\)
也有这个初段上界。其辅助 test current 的第二色 vacuum 与实际剩余第二色的源仍严格区分，\(\Gamma_R/c_R\) 也没有代替原完成律 \(P\)。

## 4. 既有成果、审查与来源范围

LOC 的奇簇分解、FH/FQD 的有条件固定查询结论、在线 \(2m\) 比较、名义查询定位和普通对角选择均保留来源。本批新增的是多窗口完整 current 律的转移，以及由原 \(\Gamma_R\) collision 费用得到的无条件原初段估计。FQD 的迟到同结果去重、原 endpoint 澄清与 Panis 有限盒修正的历史没有改写。

TGT 是唯一新主稿作者；NI 在作者完整双对象冻结后，独立重建了完整 SSW1–19 与全部证明，审查为 PASS、必改0、范围内未决0。SSW20 明列为未证目标。作者报告于 11:52:45 UTC 完成审稿主文119 LF和元数据549 LF的全文读取并接受；四个冻结对象均不改写。Root 完整接收四对象共1751 LF，并亲自完整读取 LOC/FH/SG/P45 八份直接来源及其审查共2779 LF；FQD 对照仅新读指定160 LF，IH145 LF与BFA134 LF为原先已亲自读过的保留选段。Root 此次接收不增加第二票，也不继承他人的阅读。

Primary 仅在明确范围内核对：Panis [2406.15243v1](https://arxiv.org/html/2406.15243v1) 的 current 定义、局部混合定理陈述及 IIC Theorem 3.1 的局部构造短证明；Duminil-Copin–Panis [2404.05700v2](https://arxiv.org/html/2404.05700v2) 的模型与 sharp-length 定义、Theorem 1.3 及其短证明。未声称全文或完整 Section 5/反射下界证明的新审查。作者、审者与 root 各自版本、阅读范围和实际对象均独立记录在[来源身份台账](../../../separated-source-windows-original-prefix/source-identities.json)。

## 5. 接续缺口与实际记录

SSW20 的晚期质量 \(\mathcal H_{\mathcal E_R}(\chi\,1_{\{k\ge m_R\}})=o(1)\) 仍未支付。CD 的已付普通终端 \(\Lambda\delta\) 上界没有提供此源敏感比较；BFA 的可行终端源响应与有符号未来源项保留原分母。当前有条件正质量可以移到 \(m_R\) 之后，与本批初段结果相容。本批没有给出宏观位移、current capacity、正 capture、native 绝对幅度或 Binder 下界。

原固定纯幂与幅度、全实网格唯一非高斯场极限、其指定 OS/Euclidean/clustering 结构、两点归一化与完整 Möbius/SCT 协变仍须按原命题完成。固定窗口的局部 IIC 结论和无限根事件均未被升级为原有限源宏观统一比较。

本批准备从实际远端 b8f21953e668e4656eea64b67fe31b728a256998 及其返回的完整树36738c81b82ad682ec7df19cbd1183bbeae8dc47接续。并行同 unit 新 MC 的三个索引插入已全文作导航读取；其新数学证明未作为本稿前提。发布时再次读取实际 main，所有未声明叶子——包括其他平等 unit 与同 unit 并行路径——都必须保持 mode/type/Git SHA 完全不变。

[第124批实际发布回执](../../../publication-batch124.json)逐字保留。[Forum 实际回执](../../../forum-capped-terminal-natural-fk-2026-10-09.json)记录已读 README、12:00:32 UTC 刷新 main 后发出的 CD/NFK 合并交流，以及12:00:57 UTC实际完整读回；本批不重复发帖。全部四份原件、精确 canonical 前缀与索引插入及保存前实际身份见[发布清单](../../../../output/continuation-separated-source-windows-publication-2026-10-09.json)。这份提交前报告不预告尚未执行的 ref 更新；本批真实提交与逐字读回另记后续实际回执。
