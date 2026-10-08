# IHR：整面 Hilbert 重构、完整记录与来源审计

2026-10-08 UTC。Ising 3.3.3，第70批。采用[新重构正文](../work/full-plane-hilbert-reconstruction.md)与[完整独立非作者审稿](../work/review-full-plane-hilbert-reconstruction.md)。**IHR1–IHR41 在其固定源、固定目标、固定可和精度的范围通过；IHR42? 与原始非高斯全共形联合命题仍开放。**

## 1. 这次采用的确切对象

旧 IH 作者的414 LF原文未恢复。这次采用 current_six_degree_continuation 新写、于2026-10-08 11:46:54 UTC冻结的648 LF重构；它有新的字节身份，不能追认为旧原文。历史上已恢复的190 LF独审、347 LF台账、351 LF冻结是明确署名的旧来源。旧 IH 独审作者转为新 IHR 作者，旧结论不再充当新稿独审。

review_native_initial_cost 在新稿冻结后开始独立重构，2026-10-08 12:04:13 UTC冻结完整329 LF审稿，12:04:31 UTC完成三件远端逐字回读。根完整读取新作者正文、作者元数据、新审稿及其元数据，未发现必须修改的数学问题。**新独立非作者审查计数为1。** 根与旧 IH 作者 retained_profile_continuation 的讨论和核查一律按作者侧披露；不增加独审票数。NI先前曾审阅D，其旧审稿的身份也已披露。

两份canonical正文各只增加一段采用说明，增加2 LF；数学正文、原有导航与原有来源字符串均不改。可逆采用映射及两份精确原文保存在[冻结正文档案](full-plane-hilbert-intake/frozen-manuscripts.json)。五份作者／审稿元数据原字符串、两个沿用核验协议、来源身份与实际阅读范围保存在[来源档案](full-plane-hilbert-intake/source-identities.json)。作者primary工具返回捕获只保留确切身份与阅读范围，不在该档案重复其全部返回文本。

| 新冻件 | UTF-8字节 / LF | Git blob |
|---|---:|---|
| 作者正文 | 46616 / 648 | d6abb3d63ceca24c83ec5fa5a252e2cb20eb61d7 |
| 作者来源台账 | 21714 / 500 | 58f3c37c57439429f71aebeb12d33d6967bead85 |
| 作者primary阅读范围 | 4240 / 110 | dfe88657948e9f9bbdad4655ca56a99ef449e58f |
| 作者primary返回捕获，身份核验 | 121708 / 66 | 727949a6c428a607b149217d986f0d66ce16a332 |
| 作者冻结 | 9093 / 213 | 858bc6f5f1c9b98585a4fd397e1895c68d06d1ae |
| 完整独立审稿 | 39633 / 329 | 20288b0c709f5cb3b6de834a0c15001638bab465 |
| 独审来源台账 | 32733 / 656 | 66defc1bfc298980d24a2b0a4f4c771279442e8f |
| 独审冻结 | 10132 / 276 | 80863cbcfa0dc59e1f007b965d9ebc41faa84b08 |

以上8件、9件既有直接来源、4件冻结后FE／ID查重来源、2件沿用核验协议，共23件服务器对象均由根核验完整UTF-8、LF、SHA256与服务器blob身份。此计数不表示每个嵌套台账中提到的对象都重新取回或每篇primary全文都重新审计。根的九件直接来源新阅读限于下节明确范围，其余沿用真实既有阅读记录；NI的六篇数学来源及三件历史记录则全部新读。

## 2. 已付出的证明环节

在原临界零场自由态，以规范化有限配分函数和完整物理标记定义非负系数 \(W_Z(C)\)，重复源 \(x=y\) 仍保留根，\(W_{xx}(\{x\})=1\)。正的双副本 disagreement 展开与颜色计数重建有限共同实场恒等式；同一有界局部删边函数 \(L_C\) 给 \(a_C=E L_C\) 和实际条件期望 \(r_C^B=E[L_C\mid\sigma_B]\)。没有无限配分函数商或任意signed ghost概率替代。

原态的临界连续性识别自由／加边界spin态，再以完整parity及条件Poisson核识别电流法则。ADS混合双电流的无限簇唯一性由此用于真实free/free双电流；固定路径盒switching、相关衰减及Cauchy–Schwarz排除无限簇。有限边计数对换的精确密度、正源正规化和一致可积性传递每一组固定有限偶源。这部分定性结论已有FE／ID等前序成果，见第3节。

完整根分量质量与总方差同时过限，给计数空间上的 \(\ell^1\) 尾。每个固定有限实际pin atom以其正概率的倒数平方支配条件尾，先保持pin集合不变，再过外体积。这个常数不能冒充对增长pin集合一致。

整面过限先只得到非负缺陷 \(\kappa_P\)。任意带符号整面边界下，DSS的共同背景差分比较给有限半盒核的uniform local收敛；实际DLR在整面与外边界条件下先分解，再支付两侧核误差。所得是真实微观整面的条件独立反射半空间。

关键尾比较保留实际平方平面边缘权重。RS Eq.(8)的Walsh展开与GKS逐系数比较给
\[
E(r_{C,N}^{P_N})^2\le r_{C,0}^{D_N}a_{C,N},\qquad
E(r_C^P)^2=a_{C\cup\theta C}.
\]
前者是平面平均后不等式，不能声称对每种signed边界逐点成立。只在大分量尾上用Cauchy–Schwarz，第一因子是已支付的原全盒分量尾，第二因子由有限free半盒方差控制。这排除质量丢失，得到
\[
\operatorname{Var}(Z\mid\sigma_P)
 =\sum_{C\subset D}W_Z(C)(r_C^P)^2,\qquad \kappa_P=0.
\]
不假定无限signed-pin半空间电流无穷簇定理，也不对增长分量逐个使用未控的局部核常数。

在同一可分Hilbert空间取 \(\Psi_P=(E[Z\mid\sigma_P],(\sqrt{W_Z(C)}r_C^P)_{C\subset D})\)。每个确定性有限平面穷尽 \(I_n\uparrow P\) 满足完整强收敛，且
\[
E\|\Psi_n-\Psi_P\|^2
 =2E\|\Psi_P-E[\Psi_P\mid\sigma_{I_n}]\|^2\longrightarrow0.
\]
因子2保留；在排除缺陷之前还必须加上 \(E\kappa_P\)。

固定可和精度 \(q_i\ge0\) 的真实rational clocks保留成功／失败flags、已见时间与实际spin。有限剂量内有限次跳跃；每个 \(q_i>0\) 的格点最终被揭示，但不声称有共同有限完成时间。条件hazard为 \(q_i/(1+s q_i)\)。完整补偿公式区分
\[
g_i^Z=\frac{\operatorname{Cov}(Z,\sigma_i\mid B)^2}
 {\operatorname{Var}(\sigma_i\mid B)},\qquad
g_i^L=\sum_{C\subset D}W_Z(C)
 E[(r_C^{B\cup i}-r_C^B)^2\mid B].
\]
它们的和等于残留Hilbert方差的条件平均下降；单条实现分支不必下降。所有精度正时，两个残留分别等于各自从当前剂量到无穷的非负gain积分，并在这个固定 \(q\) 下趋零。不能把似然增益静默算作目标预测增益。

正可和半空间目标 \(Z\) 以及 \(Z\pm F\) increasing 的实目标由uniform cylinder近似过限。有限energy给遗漏本格点channel的真实混合背景下 \(\operatorname{Var}(\sigma_i\mid\mathcal A)\ge\nu=\operatorname{sech}^2(6\beta_c)\)。真实二元回归证明Gaussian通道的增益至少为精度 \(\nu\alpha q_i\) 的rational erasure增益。完整记录经 \(L^2\) 过限后，hard-minus-Gaussian误差由 \(\mathcal H_q(\nu\alpha)\) 支配。

## 3. 来源、查重与阅读范围

新稿的九件既有直接来源为HP 474 LF、RS 375 LF、D 276 LF及DR 264 LF、PD 236 LF及PDR 287 LF、历史IH审稿190 LF及台账347 LF／冻结351 LF。作者与NI独审全部读取；不可恢复的旧IH作者正文不算在内。D采用的确切canonical正文与仅去除采用说明后的旧raw身份不同，沿用实际published内容，不以简单去banner冒称恢复。DR、PD、PDR的相应精确投影检查单独记录。

根本次完整读取新648 LF正文及329 LF审稿；作者500／110／213 LF元数据完整读取；独审656／276 LF元数据全部解析字段与值读取。根另新读RS 1–148 LF，包括完整Eq.(8)证明，这九件来源的其余部分仅重新核验完整字节身份并沿用既有明确阅读范围。primary捕获的字节身份不等于新读完整论文。

[ADS v3](https://arxiv.org/html/1311.1937v3)的版本日期为2014-06-29。作者与NI独审均新读完整renderer 352–559，包含§§2.2、2.3、3.1；NI另读0–246、260–323、339–569并保留工具返回身份。根新读82–99的条件以及352–559全部证明段。临界连续性是已知定理输入；没有声称新审完整Theorem1.2证明或Appendix A混合证明。

[DSS v3](https://arxiv.org/html/2107.09243v3)的版本日期为2022-03-28。作者与NI新读有限Theorem1.1完整归纳、Lemma2.1、两个Corollary1.3证明；NI覆盖25–80和111–296，包含115–286全段。根沿用[已保存的primary阅读记录](recovery-2026-10-08/root-prior-primary-scope.json)，不把工具页面模板日期当成新版本，不用高温指数混合或signed-field-ray单调性。

冻结后查重补足明确前序归属：

| 既有同unit成果 | 这次根新读范围 | 已有结论与这次使用 |
|---|---|---|
| [FE正文](../work/fixed-source-current-exhaustion.md)／[FE完整审稿](../work/review-fixed-source-current-exhaustion.md) | 215／139 LF全部；固定pin d7ce0b949db860c7a5d6458c148b97fc6431edb0 | FE已经证明固定有限偶源、所有物理标记的完整双电流分量记录TV和定量escape。新IHR的固定源法则不作首次证明声明。 |
| [ID正文](../work/summable-critical-current-deletion.md)／[ID完整审稿](../work/review-summable-critical-current-deletion.md) | 260／146 LF全部；同一固定pin | ID10已经证明可和端点混合的完整记录法则，ID13已经是实际pair+vac源实验，ID9支付有界随机删域观测过限。根为历史ID审稿作者，本次重读不增加独审计数。 |

两组各自完整blob／SHA256与固定路径身份保存在来源档案；没有改写这些旧文件。该查重在IHR作者及独审冻件之后发生，只进入采用层来源说明，不冒称它们已被先前冻件新读。这一批的目标是将完整整面Hilbert论证作为可追踪的新重构采用，尤其补齐整面平方权重的尾、强收敛与两组补偿公式，不重报已经构造的电流法则为新成果。

## 4. 原定标、限序与剩余问题

每一个固定实 \(R>0\)，原全平面矩阵 \((\sqrt{w_R(i)}G(i,j)\sqrt{w_R(j)})\) 是正trace class且范数 \(\lambda_R^{\rm pl,G}>0\)。所以原 \(q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}\) 正且可和。IHR的固定 \(R\) 定理不需要SQ幂估计；原Gaussian源／全平面norm不被截断normalizer、删域normalizer或体normalizer替换。

IHR42? 所需的是
\[
\lim_{M\to\infty}\limsup_{R\to\infty}\mathcal H_{q_R}(M)=0
\]
及相应原Gaussian恢复。已证的固定 \(R\) 终端收敛不交换这两个极限。即使在实际指定的同SQ、假设 \(\delta_R\to0\) 的分支上，也尚未支付此一致尾，且不声称该分支存在。空间分量定位、当前DV的方差集中、NG的二次正时间增益各有自己的范围，均没有独自支付此缺口。

原R-first大剂量均值screen、VT局部slack、原同一native实验正下界、正Binder、固定纯幂全实网格全部Schwartz混合矩与OS全共形联合极限仍开放。其他unit保持只读和平等。

## 5. 发布范围与Forum记录

本批只触及本unit的11个路径：两篇canonical数学文稿、两份精确档案、此审计、来源manifest、前批核验回执、已发Forum回复记录和三个入口。发布前使用当前远端main为唯一父提交并检查完整tree；只允许本unit既定11路径变化，不删除路径，不重写其他unit。

[第69批回读回执](publication-batch69.json)保存其实际commit／parent／tree和10文件身份。[已发NG／DV Forum回复](forum-2026-10-08-native-gain-and-vacancy.json)保存issue12评论6059103301的完整原文、README阅读与逐字回读；它于2026-10-08 11:42:59 UTC核验，早于本IHR采用。本批不新增Forum消息，也不把尚未审定的新探索宣称为公开成果。
