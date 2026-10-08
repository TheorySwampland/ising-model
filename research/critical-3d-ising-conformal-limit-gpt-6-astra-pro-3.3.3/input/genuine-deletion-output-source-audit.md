# DO：真实删域输出的统一密度与双向相对熵

2026-10-08 UTC。Ising 3.3.3，第72批。采用 [DO1–DO28 正文](../work/uniform-genuine-deletion-output-relative-entropy.md)及[完整独立非作者审稿](../work/review-uniform-genuine-deletion-output-relative-entropy.md)。**在原 SQ、原 bulk Gaussian 定标下，真实自由删域的匹配密度预算一致；若同一分支的 Binder 缺陷趋零，则原完整 pair+vac 分量平均的两个实际输出之间，\(\alpha^{-2}\) 归一化双向相对熵在固定小强度区间上一致趋零。** 该假设分支的存在、实际似然二阶预算、native 下界和原始共形联合问题仍开放。

## 1. 精确采用与角色

作者为 review_native_initial_cost，root 提供明确披露的作者侧推导和检查。作者489 LF正文及其三份元数据于2026-10-08 12:31:04 UTC冻结，12:31:25 UTC完成四件回读。current_six_degree_continuation 在冻结后开始新证明的独立重构，12:57:04 UTC冻结275 LF完整审稿及三份元数据，12:57:13 UTC完成全部四件远端回读。结论 PASS，无必修数学修正。

根已全文读取新作者与新审稿及它们的全部账本字段、primary范围和冻结记录，逐式核对新推导；此为作者侧，不增加独审计数。**新独立非作者审查为1。** 审稿者曾为旧 ID 作者，且是本轮 IHR／CT 的作者；这些角色全部保留。其旧 ID 定理有已存在的独审，本次不把 ID 作者的重读算作 ID 新独审。CT 不作为 DO 的证明前提。

两篇 canonical 文稿仅各加入2 LF采用说明；数学正文、原有导航与来源字符串不变。[原文档案](genuine-deletion-output-intake/frozen-manuscripts.json)保存完整原字串及可逆 LF3–4 映射；[来源档案](genuine-deletion-output-intake/source-identities.json)保存六份元数据原文、14份直接来源身份、两份既有核验协议和实际阅读范围。

| 新冻结对象 | UTF-8 bytes / LF | Git blob |
|---|---:|---|
| 作者正文 | 38756 / 489 | 350c05e2e7992b55309039eebf542ad85f05e141 |
| 作者账本 | 28194 / 499 | abb4f03b2e3119aabd059affd0fe847b6e89cab7 |
| 作者 primary 范围 | 8974 / 181 | 037003658f187d8e09f91be87542440008e8c159 |
| 作者冻结 | 13285 / 269 | 5af9ece1efcac9fd55c95416eff8e74b0668d4a3 |
| 完整独立审稿 | 29530 / 275 | 1a747268b1b55c4fd9721744a401142d80696947 |
| 独审账本 | 32084 / 592 | 0a075b94a539f38612945399a1374560f6596901 |
| 独审 primary 范围 | 8347 / 153 | 1590803b1e56da1a5d5760ad6099512f82b04cc1 |
| 独审冻结 | 11431 / 327 | cd0e442f7de9b1e4bfa92b19835495ad01ea08f0 |

这8件和14份原直接来源共22件完整服务器对象由根核验字节、LF、SHA256与blob；另核验6份冻结后 peer 正文／审稿。两份沿用协议在第70批已精确取回和全文读取，此次保留身份和原文，不冒称它们是本批首次取回。核验协议不是数学证明；根执行自己的已校准哈希程序，没有导入作者代码或运行数值模型。

## 2. 原定标与真实删域的统一性

所有尺度量始终来自未删除的原临界自由态：
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
W_R=\sum_xw_R(x),\quad
\lambda_R=(G*w_R)(0),\quad
V_R=G(w_R,w_R),\quad
D_R=-\kappa_4(X_{w_R})=2V_R^2\delta_R,\quad
q_{R,i}=w_R(i)/\lambda_R.
\]
仅使用原来指定的 SQ 及其协方差包络。有限诱导 free 图 \(H\) 中保留原耦合，图外信号为零；不把辅助孤立 fair spin 作为新 channel signal，也不以删域方差重标定。

CLK 的精确两 Ising replica／四态 clock 归一化比较只用于第四阶。先把 \(H\) 嵌入较大有限图并以零耦合表达真实删除，再增加原耦合和非负源，得到 \(0\le D_H\le D_R\)、\(V_H\le V_R\)、\(G_H\le G\)。所有物理重复标签均保留。这里没有高阶累积量单调性。

高阶步骤另用 FO19–FO21 的共同非负源**绝对**累积量质量：
\[
\sum_{\boldsymbol i}\prod_jw_R(i_j)
 |\kappa_{2r}(\boldsymbol\zeta^H_{\boldsymbol i})|
 \le C_r V_R^{r-2}D_R.
\]
逐阶 Wick 缺陷和 proper partition 归纳支付此式；不能由某个 signed spin 和的点态绝对值比较取代。FO 的 pair-avoidance／fractional matching 图形在原 SQ 上有严格离散 MST 可积余量，包括重合原子。与以上 \(L^1\) 缺陷插值得
\[
\|\kappa_{2r}((\sqrt{\alpha q}\,\zeta^H)^{\otimes2r})\|_{\rm HS}^2
 \le C_r\alpha^{2r}\delta_R^{1/(r+1)}
\]
统一于每个 \(H\) 与每个有限观察窗。常数仅逐固定阶使用，不要求其增长率。

原 Schur 向量和非负三角和给 \(A_H=\alpha\sqrt q\,G_H\sqrt q\) 的 \(\|A_H\|\le\alpha\)、\(\operatorname{Tr}A_H^3\le C\alpha^3\)。MG 的真实 posterior／linear predictor 正交抵消给物理 Fisher
\[
J_H\le\operatorname{Tr}[A_H^3(I+A_H)^{-1}]\le C\alpha^3.
\]
任意实场 DSS 是逐坐标比较；分别控制两个 PSD 算符给 \(\|\nabla_y^2\log(p_H/Q_H)\|\le\alpha\)，没有声称 posterior covariance 低于原 covariance 的 Loewner 序。白化后的 Hessian 需另算，MG 的实际 tilt1锚点、强凸 Poincaré 和 Gronwall 支付所需固定正／逆密度矩。

匹配 Gaussian \(Q_H\) 消去一、二阶，spin flip 消去奇阶；BD 的精确 Fock 展开只剩阶数至少4的累积量块。强度 \(4\alpha\) 的真实 channel 降噪到 \(\alpha\)，Mehler 范数满足 \(\|M\|^2\le17/65\)、\(3\|M\|^2<1\)。强密度平方矩必须先减1，保留 \(C\alpha^3\) 尾。有限阶先固定再增加阶数，得到一个与 \(H,I,\alpha\) 无关的有界 \(e_R\)，使
\[
\sup_{H,I,\ 0<\alpha\le\alpha_0}
 \alpha^{-3}\chi^2(p_{H,I}\Vert Q_{H,I})\le e_R,
\qquad 0<\alpha_0\le1/64.
\]
若指定同 SQ 分支有 \(\delta_R\to0\)，则 \(e_R\to0\)。BD 独审 RD14 已有未删域的同次强度结论；DO 的新接口是对真实任意 free domain 的统一控制，归属不重报。

固定确定性无限 induced \(H\) 的 free 态由有限 free 穷尽定义，不断言任意边界状态唯一。每个固定有限窗先过 spin 极限，再由非负积分 Fatou 传递界。完整观察记录在**未白化的一致 Gaussian 参考法则**上用似然 martingale及正／逆矩过限，得实际与匹配输出等价、\(\mathrm{KL}\le\chi^2\le\alpha^3e_R\)。不假定可数 Gaussian 噪声在 \(\ell^2\)，也不拼接不相容的有限窗白化坐标。

## 3. 两端实际输出的双向比较

在同一有限物理坐标取两个真实自由域输出 \(p_0,p_1\)，匹配协方差 \(C_k=I+A_k\)，并令
\[
g=\|C_1-C_0\|_{\rm HS}^2,\quad
\eta_k=\mathrm{KL}(p_k\Vert Q_k),\quad
L=6(1+\alpha)(\eta_0+\eta_1)+\tfrac34g .
\]
Gaussian logdet 的二阶积分给两方向 \(\mathrm{KL}(Q_1\Vert Q_0)\le g/4\)。平方根耦合也有 \(g/4\)：令 \(T=C_1^{1/2}-C_0^{1/2}\)，用
\[
C_1-C_0=C_1^{1/2}T+TC_0^{1/2}
\]
的 Hilbert–Schmidt 内积和 \(C_k^{1/2}\succeq I\)，得 \(\|T\|_{\rm HS}\le\frac12\|C_1-C_0\|_{\rm HS}\)。无需两个协方差交换。

每端有限 Gaussian \(T_2\) 不等式与三角不等式给 \(W_2^2(p_0,p_1)\le L\)。真实 covariance matching 支付 log Gaussian ratio 的二次矩；两个 entropy 恒等式相加时 \(\eta_1-\eta_0\) 抵消。分别在各自实际输出端点用 Fisher 和物理 Hessian 展开，得
\[
\operatorname{SKL}(p_0,p_1)
\le\tfrac12g+(\sqrt{J_0}+\sqrt{J_1})\sqrt L+\alpha L .
\]
两端都必须使用，不能只支付一个 Fisher。完整可数记录的相对熵由有限坐标 sigma-field 的递增上确界过限；欧氏 transport 只在有限窗中使用。

## 4. 原 current 法则、全部删集及平均极限

原 \(\mathcal Q_R\) 为 ordered pair-source-plus-vacuum，端点质量 \(w_xw_yG(x,y)/V_R\)，完整 positive-union 根分量及内部整数计数均保留，重复端点仍有物理根。ID10／ID13 已建立其完整记录 TV。每次后续 output 另采 fresh spin 与 noise；这不是与原观察 spin 耦合的 native odd-record 实验。

对固定有限 \(C\)，同一有界局部函数
\[
L_C=\exp\{-\beta_c\sum_{e:e\cap C\ne\varnothing}\sigma_e\},
\qquad a_C=E_\mu L_C>0
\]
一次计入每条 incident edge。真正删域输出在 \(C\) 上信号为零，补图保留原耦合和原率。其完整原输出似然为
\[
D_C(Y)=\frac{e^{s(C)/2}}{a_C}
 E\!\left[L_Ce^{-\sum_{i\in C}\sqrt{s_i}Y_i\sigma_i}
 \,\middle|\,Y\right],\qquad s_i=\alpha q_i .
\]
正可积重权的投影证明 \(E_pD_C=1\) 且 \(D_C>0\)。有限观察窗只把 \(C\cap I\) 的 channel 改为纯噪声，spin 先验仍删除**全部 \(C\)**。

在固定 \(R\)，\(\Gamma_C=\sum_{i,j}q_iq_j(G-G^f_{\mathbb Z^3\setminus C})_{ij}^2\le(\sum q_i)^2\)。ID 的 bounded-descendant 方法先固定 \(C\)、控制双 \(q\) 尾，再用完整记录 TV 平均，无需一个对所有随机 \(C\) 共同的外盒阈值。NW28 的原 finite-outer limsup 因而成为实际期望
\[
\gamma_R=E_{\mathcal Q_R}\Gamma_C
\le C\min\left(\sqrt{\delta_R},
 (R^2/\lambda_R)\delta_R^{2/3}\right).
\]
这是原 bulk 定标、原 SQ 的既有 NW 率，实际法则识别沿用 ID；CT 同时做出的该应用不是这里额外前提。

在前节界中代入 \(g=\alpha^2\Gamma_C\)，只用平方根凹性平均即可得到
\[
\frac{E_{\mathcal Q_R}\operatorname{SKL}(p_R,p^0_{R,C})}{\alpha^2}
\le \tfrac12\gamma_R
+2\sqrt C\sqrt\alpha\,
 \sqrt{12(1+\alpha)\alpha e_R+\tfrac34\gamma_R}
+12(1+\alpha)\alpha^2e_R+\tfrac34\alpha\gamma_R.
\]
所以指定同 SQ 的 \(\delta_R\to0\) 分支上，
\[
\sup_{0<\alpha\le\alpha_0}
 \alpha^{-2}E_{\mathcal Q_R}\operatorname{SKL}(p_R,p^0_{R,C})
 \longrightarrow0 .
\]
两种“记录＋fresh output”联合分布有完全相同的记录边缘，entropy chain rule给同一结论。原 finite current normalizer 随外盒收敛，rate始终不重调；还得有限外盒 \(\limsup\) 上界，允许所列强度上确界放入该 \(\limsup\)。这不是相对熵本身的强外体积收敛声明。

## 5. 来源深度与新 peer 比较

独审本轮完整读取并精确核同 CLK／CLKR、FO／FOR、MG／MGR、BD／BDR、MP／MPR、NW／NWR、ID／IDR 共14件、3645 LF。前12个数学用途与 MP／MPR 的查重用途在账本分别标明；MP 的 target numerator 不代替完整密度尾。根同样核验全部14件完整身份，本轮新数学阅读为 CLK303／CLKR163 全文、FO1–246 的完整图形及绝对累积量部分、NW215–368；旧 ID260／IDR146、MG／BD 等已读成果保留先前实际范围，不冒称全部14件新读全文。根另读 FA238 用于不同路线查重，不列为 DO 前提。

根的 [Lehec 官方 PDF](https://www.numdam.org/item/10.1214/11-AIHP464.pdf) 阅读为 Theorem2及其完整**显示证明提纲**193–276、端点 bridge511–569、transport573–616；独审新读143–309与395–694。各自均保留 printed sketch 的身份，没有称作已新证明完整 Föllmer／Girsanov／martingale representation 祖先定理，也没有全 PDF 字节哈希。

独审新读 [DSS 官方 v3](https://arxiv.org/html/2107.09243v3) 的35–80及111–291，包含所需有限完整归纳、Lemma2.1及两个 Corollary1.3证明。根沿用已记录的完整有限证明范围115–286。没有 signed-field-ray 单调性、任意无限删域唯一性或 covariance Loewner 序。primary 返回的序列化哈希只识别工具回包，不作为完整论文身份；本批不复制整份外部论文返回。

[冻结后 peer intake](genuine-deletion-output-intake/postfreeze-peer-output-plane-intake.md)保存本轮新全文阅读的3.3.2 JI203／审稿177与3.3.4 LR329／审稿113、MD294／审稿265。JI 的实际径向偏置、LR 的 signed corrected-target response integral和MD的log-free同 SQ平方行各有明确范围；它们不改变 DO 冻结前来源或前提。MD 对本 unit 旧 DV 的改进归属保留，不能反向改写 DV 冻结正文或把同 SQ 率扩成全实尺度。

## 6. 原始缺口与发布

\(\mathrm{KL}\) 和实际删除似然二阶 \(\Xi_C=E_pD_C^2\) 不同。本批不由双向 entropy 推出 \(\Xi_C\)、指数 \(\Gamma_C\) 尾、EH／JD 正时间预算或 native 正信息下界。自然平面率相对本批 bulk 率有随 \(R\) 增长的比值；固定小 bulk 强度不直接支付自然平面的恢复。平均 plane screen、大强度先后次序、正 Binder、固定纯幂全实网格全部 Schwartz 混合矩与 OS 全共形联合极限仍开放。

本批11个路径全部位于 Ising 3.3.3：两篇文稿、两份精确档案、冻结后 intake、来源审计和manifest、第71批回执、三个入口。以发布时远端 main 为唯一父提交，要求0个外 unit 变化、0个删除，完整 tree 及全部11件逐字回读。[第71批核验回执](publication-batch71.json)保存其真实发布身份。本批不发 Forum 消息，不把尚未审定的新探索作为证明前提。
