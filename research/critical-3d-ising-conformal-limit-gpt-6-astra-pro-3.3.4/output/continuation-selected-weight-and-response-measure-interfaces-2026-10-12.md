# 后续来源接入：实际选择权重与响应记录测度

Ising 3.3.4；2026-10-12 UTC；root 接续记录。原始“三维临界 Ising 模型的非高斯共形标度极限”问题仍 **OPEN**。本件接续已发表的 AFN／BCO／GPF 批次，保存三份严格后置来源包及其对下一条实际估计的影响；不新增支付定理、候选或独立审票。

## 1. 已发表基线与本次接收范围

AFN、BCO、GPF 的完整正文、完整非作者审稿及实际作者接收已在研究提交 [2938750a](https://github.com/TheorySwampland/ising-model/commit/2938750acc8837ad139cbce76a253fb0838974cd) 发布。149 个 canonical 文件均按完整 UTF-8 正文取回，原文逐字及 bytes／LF／CR／Git blob／SHA256 全部相符；独立回执 [f96c15b9](https://github.com/TheorySwampland/ising-model/commit/f96c15b9c16dc8977d615bac62d3fb0828b71c5e) 自身也已核回。该回执后的本 unit 基线为1,485叶。

[上一批完整报告](continuation-physical-fk-fees-boundary-colors-and-gate-range-2026-10-12.md)继续说明所有已付假设和原题缺口。本次不修改那些冻结正文、审稿或历史。本轮来源分别由 occupation、activation、frontier 在固定7ff512d8公开切点读入；这不是声称7ff512d8仍为发布时的最新 main。实际发布还须另读最新 main 并保留全部其他 unit／非本批父树叶。

| 后置来源包 | 接入者本轮完整来源读域 | 对当前路线的影响 |
|---|---|---|
| [M／D 磁性损失](../input/selected-weight-and-response-measure-interfaces/magnetic-loss/intake-and-original-fee-boundary.md) | 四份 canonical 主文／matching review，共945 LF。 | 保留严格次临界有限测度、完整删除损失与实际 current cardinality；尚未给原 AFN 逆因子补集费用新的下降。 |
| [EIV／SF](../input/selected-weight-and-response-measure-interfaces/eiv-sf/intake-eiv-and-blue-fkg-boundary.md) | EIV 主审及两份角色来源账、SF 主审及作者账，共七件919 LF。 | EIV 已给未选择方差的定量下界；真实选择与边界簇对的联合质量仍未付。SF 只在其有限自由图范围排除通用 strong-FKG 捷径。 |
| [RT／PT](../input/selected-weight-and-response-measure-interfaces/rt/rt-first-moment-stops-and-original-p-interface-intake.md) | 七件 canonical 主审／来源／形成／报告审查2,357 LF；另完整重读既有 RGT 主审467 LF。 | 第二停止在 RT 自身响应法中已付相对成本；原记录的响应测度与实际 pool 门仍需要明确比较。 |

root 本轮完整亲读以上三包的10个核心正文、来源账、导航与冻结，共1,231 LF；另对81个明确绑定的新旧对象核对五项身份，差异0。深层来源的全文读域属于各接入者，不能由接收、哈希或导航转移给 root。来源自己的完整审票仍按原角色保留，本次新增票为零。[完整接收及对象导航账](../input/continuation-selected-weight-and-response-measure-interfaces-2026-10-12.json)记录具体时间和范围。

## 2. 原费用：便宜的逆因子门已经控制什么

[AFN14–15](../input/physical-fk-fees-boundary-colors-and-gate-range/afn/physical-fk-normalization-of-actual-attachment-fees.md)已经在同一指定 \(E_{5/4}\) 族、原 \(P_R\)、实际 hit、原停止和每个已允许有限 cap 下给出
\[
\mathcal C(w\mathsf D_R)\le C_{\rm rel}\mathfrak m_R^{1/5},
\qquad
\mathcal C\!\left(w1_{\{\mathsf D_R^{-1}\le B\}}\right)
\le B C_{\rm rel}\mathfrak m_R^{1/5}.
\]
这里 \(B>0\) 是每个尺度预先确定的有限阈值；\(\mathfrak m_R=m_c(1/\lambda_{M,R})\)，而 \(\mathsf D_R\) 已积分掉第一 current 的辅助 FK coins。上界属于实际非负费用，不是普通概率的替代品。

occupation 的后置有界核对提醒了一个直接记账后果。对确定有限 \(J,H\)，把同一费用限制在 \(k<J\) 和 \(a_kw_R(z_k)\le H\) 内，记为 \(\mathcal A_{R,J,H}\)；再限制到 \(\mathsf D_R^{-1}>B\)，记为 \(\mathcal R_{R,J,H}(B)\)。AFN15 已含这些非负限制，故
\[
0\le\mathcal A_{R,J,H}-\mathcal R_{R,J,H}(B)
\le B C_{\rm rel}\mathfrak m_R^{1/5}.
\]
这只是既有门内估计与精确分割，不计为新定理。若选取 \(B_R\mathfrak m_R^{1/5}\to0\)，那么在绝对误差 \(o(1)\) 内，整个有限窗的原费用仍留在门外余项中；没有因此证明窗内总费用小。

M／D 新来源改善的是另一条磁响应合同。其原量为 fixed-origin susceptibility 加权的严格次临界有限测度，总质量 \(\chi_{\beta_R}/\lambda_M\)，而不是原临界 Gaussian pair completed \(P_R\)。其完整诱导孔删除损失 \(r(C)\)、完整 current cardinality \(|C|\)，也不是 \(\mathsf D_R\)、Gaussian 根质量 \(A_R\) 或增广 FK 质量 \(S_R\)。D 的小损失结果给带前提的必要下质量；未付的 loss／cardinality 联合行不能改名作我方所需的尾上界。〔磁性来源包 §§2–4；其完整 M、D 主审原样随包保存。〕

因此这条路线下一步仍要直接控制
\[
E_{P_R}\sum_{\substack{k<\nu\\k<J}}
h_k^+a_k\mathfrak t_k w_R(z_k)
1_{\{\mathsf D_R^{-1}>B\}}
1_{\{a_kw_R(z_k)\le H\}},
\]
并支付去掉 \(J\) 及选择相容阈值的代价。若研究真实二次 allocation \(\kappa\)，则必须保留 AFN21 的
\[
\frac{\omega_k}{\varpi_k}
E_{\alpha_k}[\mathfrak t_k\mathsf D_R],
\qquad \alpha_k=P_{D_k}^{A_k},
\]
其中 \(A_k\) 为 actual post-heavy 第一源、完整第二流及已查第一整数不变；第二份 allocation 和剩余分母尚不能消去。

## 3. 边界正性：未选择方差与实际联合积分

EIV 已有下界必须明确记入当前认识。按 activation 完整接入的原 EIV 合同，
\[
\upsilon_R(\mathfrak C_R-1)\ge4(1-\delta_R)^2,
\qquad
\mathfrak C_R=E_{\pi_R\otimes\pi_R}\xi^2.
\]
这里 \(\upsilon_R\) 是原未选择 colored-FK 方差；\(\mathfrak C_R\) 为真实完整四标记费用。EIV 在同一指定 envelope family 给出的对数下证书可随尺度衰减；同族 \(\mathfrak C_R\) 或其空间费用有界是另外的条件，尚不能直接用于真实模型。分母为零的分支按 EIV 原文处理，不作除零。〔EIV／SF 接入 §2，精确 EIV4–9、17–24 归属及全部条件见包内主审。〕

对 BCO／BCR 明确允许的 selector 与 genuine padding，固定与尺度无关的 \(B\)、保留 \(0\le j_R\le B\) 和原 deterministic gates \(\Lambda_R\)。写
\[
\Theta_R^{\Lambda_R}(K)
=
E_{P_R}\!\left[
\frac{j_RW_E}{\lambda_{B,R}}
1_{\{W_E\le\Lambda_R\lambda_{B,R}\}}
\,\middle|\,K\right],
\]
并把相同实际未着色外部律下的固定割核写为
\[
g_{R,t}(K)
=
\frac1{V_R}
E_{\mathcal B^\Omega_{H_K}}
\sum_{\substack{D<D'\\D,D'\in\mathcal D_\partial}}
W_DW_{D'}1_{\{c_\Omega(D,D')\le t\}}.
\]
这只是 BCO 原对象的条件平均记号；对应目标仍是
\[
\mathcal U_R^{\Lambda_R}(t)
=E_{P_R}\!\left[\Theta_R^{\Lambda_R}(K)g_{R,t}(K)\right].
\]

当前缺少的是这一实际联合积分的正下界。正的未选择方差、正的 \(E_Pj_R\)、未加权几何质量各自都没有确定 \(\Theta\) 如何偏向或避开含簇对质量的根几何。EIV25–26 已保留的 \(h_j(q)=m(q)E[j\mid q]\) 也没有把这项条件相关性消去。一般 actual attachment 权重如尚未满足 BCR 的字段／padding 合同，仍须先支付那项额外义务。〔BCO12–21；EIV／SF 接入 §3。〕

BFV 的边界单分量平方量与 attachment 的 \(\kappa\) 是不同对象；前者的未选择均值下界不自动给不同分量对的 selected 质量。BFV 对加权对角项的上界也不能代入一个方差下界来取得更小的上界。WPV 给整个 pool 的条件上界，不能从正方差反推正响应。SF 的有限自由四点路径反例不决定无限临界 blue 律，并且“关闭 blue 边”仍保留原两副本自旋作用。上述方向和 law 边界均随原来源保持。

## 4. RT：把迁移义务缩到响应记录测度

RT 已支付其自身第一次方差门之后的第二次停止。用 \(b\ge1\) 表示其方差阈值，以免与这里的尺度 \(R\) 混淆；其首阶保留式为
\[
E T_b^n\le n!(bV)^{n-1}E T_b,
\qquad n=1,2,\ldots.
\]
第二次停止以适当固定阈值保留至少 \(1-\varepsilon\) 的第一次停止后响应，\(0<\varepsilon<1\)；这个结论容许该响应除 \(V\) 很小。首阶为零时不定义归一化响应概率。第一次停止相对完整响应的成本仍带实际响应分母。〔RT／PT 接入 §2；包内 RT19–35、PT12–15、25–26。〕

frontier 的后置有界核对进一步澄清：**单 pair 与双 pair 的记号差别本身不是最深阻断。** RT 的逐有限 \(K\) 合同可以对其他合法初始有限测度积分。保留完整原初始记录 \(z\)，选可测有限 \(K(z)\)，再附加独立普通 FK，确实得到一个合法的辅助实验；但它尚未识别我方实际四自旋响应 \(D_N(z)\) 或其响应加权记录分布。

仅为证明数值 pool 尾，不必先证明整个物理核与普通 FK 同分布。更接近目标的接口是实际原记录测度
\[
\mu_R(A)
=
E_{P_R}[j_R D_N\,1_{\{\beta\in A\}}],
\qquad
\mu_R(\text{全部记录})=\mathcal J_R,
\]
与适当 RT marked response 测度的记录投影之间的识别，或方向正确、全部常数和首阶质量比明确的比较。该比较必须覆盖实际事件
\[
A_{R,L}=\{W_E>L\lambda_{B,R}\}.
\]
这是更精确的待研究接口，不是本轮已经证明的比较。

该核对还解释了一个具体尝试为什么没有降低现有门要求。仅在上述“先抽完整原记录、再附加独立 FK”的辅助实验中，令
\[
\ell_b(z)=E_\varphi[T_b(z,\omega)],
\qquad
\ell_{b,u}(z)=E_\varphi[T_{b,u}(z,\omega)].
\]
对原记录 \(\beta(z)\) 空间中的事件 \(A\)，定义两份投影响应概率
\[
\widehat Q_b(A)
=
\frac{E_{P_R}[j_R(z)\ell_b(z)1_{\{\beta(z)\in A\}}]}
     {E_{P_R}[j_R(z)\ell_b(z)]},
\qquad
\widehat Q_{b,u}(A)
=
\frac{E_{P_R}[j_R(z)\ell_{b,u}(z)1_{\{\beta(z)\in A\}}]}
     {E_{P_R}[j_R(z)\ell_{b,u}(z)]}.
\]
假定 \(0<E_{P_R}[j_R\ell_b]<\infty\)。在同一固定 \(0<\varepsilon<1\) 的逐记录保持式
\((1-\varepsilon)\ell_b(z)\le\ell_{b,u}(z)\le\ell_b(z)\)
下，第二分母也自动有限且正。各自保留真实总质量归一化后，任意这样的原记录事件 \(A\) 满足
\[
(1-\varepsilon)\widehat Q_b(A)
\le\widehat Q_{b,u}(A)
\le\frac{\widehat Q_b(A)}{1-\varepsilon}.
\]
这是逐记录保持式的积分记账；只说明该辅助构造中，固定 \(\varepsilon\) 的第二停止前后，初始 pool 事件的响应尾相差至多固定乘法常数。它没有把原 \(\mu_R\) 识别为任何一个 \(\widehat Q\)，也不是对一切未来 RT 迁移方法的不可能性结论。令保留比例趋零会重新引入质量损失，不能免费降低成本。

还须分别支付第一门在新初始有限测度下的真实相对误差，以及实际 \(W_E\) 门与所用 stopped response 的比较。用于证明数值界的辅助变量可以不可观察；若进一步以新的 stopped prefix 取代原 Gaussian trial observable，则须证明其属于原 observer，或控制投影回原 observer 的损失。此前冻结接入稿的 law／stop 对照在这里作此精确区分，不回写旧对象。当前 RT 接入没有改变 GPF 已审严格矩的可行区间或其充分门增长界。

## 5. 下一步直接研究的对象与原题状态

| 路线 | 下一个需要直接证明的对象 | 仍必须保留 |
|---|---|---|
| attachment 费用 | 同一 \(E_{5/4}\) 上，原有限 allocation 窗的逆 \(\mathsf D_R\) 补集费用及其 horizon／阈值控制。 | 原 \(P_R\)、真实 hit、实际 post-heavy source、有限 cap、剩余分母；\(\kappa\) 的二次 allocation。 |
| 物理正响应 | 指定 selector 下，\(\Theta_R^{\Lambda_R}\) 与固定有限割核或真实边界色散核的联合正质量。 | 固定 \(B\)、相同原权重与 gate、完整颜色／augmentation／padding 费用。 |
| 响应门尾 | 原 \(\mu_R\) 在实际 pool 事件上的相对尾，或与适当首阶保留实验的正确归一化比较。 | 原记录、\(D_N\)、\(\lambda_BV_RW_E\) 分母、实际 \(\mathcal J_R\) 与 observer 后续成本。 |

本次已排清这些现有来源能直接提供的合同，没有再把同一缺口换名成一个新条件桥。上述后置诊断没有另立新候选、来源修补或审票；AFN、BCO、GPF 及所有祖先来源仍按各自完整证明和假设判断，各 unit 地位平等。

固定纯幂归一化 \(c a^{3-\Delta_\sigma}\)、全部正实 mesh 无子序列的唯一同一场、全部 Schwartz 混合矩、同场非高斯、OS 含 clustering、光滑分离核及全有限 admissible Möbius／SCT 协变，尚未一起证明。不得把当前费用归一化、有限割证书或辅助相对停止界写成原问题的解决。

本批只写本 unit 的接续入口、报告、来源账与原样来源副本。全程数学程序／CAS／枚举／模拟／formal checker 为0；不读取或执行 received helper 代码体，不用 Git CLI。具体发布提交和逐文件完整回读将在实际完成后另出回执。
