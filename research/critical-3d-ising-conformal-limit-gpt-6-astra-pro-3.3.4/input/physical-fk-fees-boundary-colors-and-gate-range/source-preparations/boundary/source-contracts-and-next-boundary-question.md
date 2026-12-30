# 实际边界响应：现有来源合同与下一有界问题

Ising 3.3.4；只读来源准备，2026-10-12 UTC。整理者：/root/explore_activation。本阶段只有来源接收、已有合同对照和研究问题选择，**没有新证明、新候选定理或独立审票**。Root 提供任务和来源导航，没有参与本阶段不存在的新证明。所有 BCO、RRC、RADM、AFN 及其他旧冻结件保持原字节；不接触 GPF。原始三维临界非高斯共形标度极限问题仍 **OPEN**。

## 1. 建议先推进哪个问题

优先研究 **真实选择权重下的边界质量分散**：在指定的原 IRM 完成及同一个 pool gate 上，能否控制 BFV20 已明确的边界平方项与单分量对角费用之间的实际差额，使该已有边界 pair 量保留尺度兼容的正质量？这是待研究的问题，不是本记录宣称的新结论。需要估计的是实际选择与边界几何的关联，不能只证明未选几何好、选择总质量正，或重新推导已有二色恒等式。

BCO21 的固定有限割质量是一个精确的备选充分证书。其颜色费用已经支付，剩余量本身仍未被下述已读来源证明为正。FNC 的 first-current 辅助方差路线要另付 signed comparison，当前不能作为省掉实际选择–几何关联的捷径。这个排序只是基于本轮已读有限来源的研究判断，不是路线不可行性定理，也不是全库优先权判断。

## 2. 原法、原单位与条件化顺序

所有引用先保持原生成有序对与独立目标有序对，二者均来自 \(\pi_w(u,v)=w_uw_vG_G(u,v)/V\)；第一 current 的原源为 \(a\triangle b\)，第二原源为空。重复物理 marks 不删除。Proper prefix 的第二残源可能非空，只有真实 ordinary completion 后才允许使用原完成合同中的真 double-vacuum remainder。完整物理核仍为原两 currents 的 raw fair colors、同色边 \(p_1=1-e^{-2J}\) augmentation 和增强分量的第一自旋 fair signs；外部已积分 base colored-FK 的边参数 \(p_2=1-e^{-4J}\)、genuine queried padding \(p_{\rm D}=\tanh^2J\)、FNC 辅助第一 current 的 \(1-e^{-J}\) coins 互不替换。〔BCO1–3；CFK F2–11；RPF1–3；FNC1–6〕

本记录沿用 BCO 的 \(\lambda_{B,R}=(G*w_R)(0)\)。RPF、BCR、BFV、WPV 在同一 critical Gaussian 合同中写作 \(\lambda_R\) 的正是这个量；它不是 \(V_R/\sum w_R\)。有限任意图只保留其明确的正比较单位与精确矩，不引入 homogeneous Gaussian 统一常数。固定合法密度界记 \(0\le j\le B\)，真实权重为 \(Z=jW_E/\lambda_B\)，有 gate 时为 \(Z_\Lambda=Z1_{\{W_E\le\Lambda\lambda_B\}}\)。未归一积分不除以 \(m=E_Pj\)；零质量不建立归一概率。〔BCO2；RPF1 后范围；BFV2、17–19；WPV2–3、26、30〕

外部条件化使用完整根字段 \(\mathscr K\)：有限 raw 根 \(K\)、两份全部内部整数、完整双零边界与四个 marks。它重建原 trace 和实际 \(j,E\)，随后才将外部积分为真实 \(\mathcal B_{G\setminus K}\)。若再投影到 \(K\)，必须保留 \(\Theta(K)=E_P[Z\mid K]\)。一般非负完整根字段可测权重适用的条件恒等式，不自动取得 RPF 的较窄 parity-selector padding 合同。〔BCR4–5、24–25；RPF13–14；BFV8–17〕

## 3. 四组指定直接来源已经支付的内容

| 来源与本轮主审全读 | 已支付合同 | 对当前正响应问题仍未支付 |
|---|---|---|
| [CFK 主文][CFK] 350 LF／[审稿][CFK-R] 211 LF | F7–11 的原标记 augmented 输出、隐藏 marks 后的 \(\rho\mathcal B\) 与完整物理核；F15–23 在固定源、完整组件、内部整数与闭边界之后恢复 summable prior。F12/F14 给其明确的完整输出矩界。 | \(K\subset C_\Omega(K)\) 的包含只支持其规定的尾转移；不能将 FK 几何下界倒传给原 current 交会。固定源组件有限性没有增长尺度的速率。完整整数记录不以 \(\rho\) 为 vacuum 密度。 |
| [RPF 主文][RPF] 294 LF／[审稿][RPF-R] 200 LF | RPF2 指定 whole-\(\chi\)、minimum-hit 的实际 answered density 为 coarse parity 可测；RPF5–9 在原 padding 条件律上付 \(\mathcal J^\Lambda\ge p_{\rm D}^2\mathcal R^\Lambda\)。RPF13–17 给完整根条件方差恒等式和明确 deficit 误差。 | 根融合是固定核的根系数比较，不是 current-law 或 \(Y_N\) 与真实 \(Z\) 的 covariance 单调性。RPF15 的 \(E[jY_N]\ge m-B\delta\) 不是严格方差超额；RPF20 保留 signed covariance。正 \(m\) 不给正 \(\mathcal R\) 或 \(\mathcal J\)。 |
| [BCR 主文][BCR] 365 LF／[审稿][BCR-R] 161 LF | BCR10–14 精确处理真实 exterior joint、共同 root color、跨边 coins 与不同同色分量 pair。BCR18–22 把根响应分为非负自项、线性项与边界 pair，在原 critical Gaussian 与固定 \(B\) 下前两项有 \(O(BR^{-1/6})\) 上界。BCR12–14 已有二色平方与单分量对角代数。 | 给定未着色外部 augmented graph 后的颜色不独立。BCR24–25 的原 \(\Theta(K)\) 仍与边界 pair 关联；已知正的 completed mass 不支付此加权几何。误差趋零没有给边界项正性。 |
| [FNC 主文][FNC] 336 LF／[审稿][FNC-R] 155 LF | 保持实际 currents／selector，另加第一 current 的正确辅助 FK coins。对指定 coarse-field 权重，FNC7–9 给 \(\mathcal R=\mathcal C+\mathcal M+\mathcal Q\)，\(\mathcal M,\mathcal Q\ge0\)，\(\mathcal Q\le BL_E\sqrt\delta\)，\(L_E=(E_PW_E^2/\lambda_B^2)^{1/2}\)。 | \(\mathcal C\) 是 signed physical-versus-first-current cost，不能丢弃。辅助 parity 字段的 even-edge 参数与完整 integer 字段的强制支持不同。有限不等号校准不等于实际 IRM 平均反例；也不付正 \(\mathcal C+\mathcal M\)。 |

这四组的当前 canonical blobs 与本轮固定公开 ref 相符。各自原 review 的完整范围是来源本身的审查声明；我在此只作直接全文来源接收，给这些来源新增的独立票均为零。CFK、RPF 的更深 primary 链没有重新冒称为本轮全链独审。

## 4. BCO21 的有限割正质量：准确剩余量

BCO12 在真实未着色外部边缘和 \(Z_\Lambda/V_R\) 中定义 \(\mathcal U_R^\Lambda(t)\)：只计两个不同的触边分量、它们的质量乘积，以及由未着色图决定的有限割代价不超过 \(t\) 的事件。BCO14–15 已支付
\[
\mathcal J_R^\Lambda\ge
p_{\rm D}^2p_1^2\ell_{\beta_c}(t)\,\mathcal U_R^\Lambda(t)
\]
所需的颜色、boundary coin 与指定 selector 的 genuine padding 费用。这是 BCO 的既有式子，仍只在其原法、原 \(\lambda_{B,R}V_RW_E\) 分母和同 gate 范围采用。

BCO17–19 给的是该特定颜色割证书 \(\mathcal L_R^{{\rm col},\Lambda_R}\) 与某个固定有限 \(t\) 上正 \(\mathcal U_R^{\Lambda_R}(t)\) 的对应，固定 \(B\) 及指定尺度族均保留。它没有说固定割正质量是实际 \(\Xi,\mathcal R,\mathcal J\) 正性的必要条件。增长割门槛下某个粗化 lower bound 消失，也不成为完整响应上界。〔BCO12–21、23；本轮实际重读范围见来源账〕

因此，这一路径的研究问题仍是：能否在指定原 completed density、原 pool gate、原尺度族上证明某个固定有限 \(t_0\) 的 \(\mathcal U_R^{\Lambda_R}(t_0)\) 保留正质量？当前接收的主审合同没有支付这个下界；此表述不声称全仓库或数学上不存在这样的证明。

## 5. 新接收 BFV：二色代数之后，单分量费用已有精确原预算

本阶段才全文接收 [BFV 主文][BFV] 343 LF 及其[完整匹配审稿][BFV-R] 163 LF。其 base 完整 colored-FK 密度为 \(\rho=\sum_CW_C^2/V\)，记 \(\upsilon=\operatorname{Var}_{\mathcal B_G}\rho\)；这里用 \(\upsilon\) 区别 stopping time。BFV8、11、16–17 已证明
\[
\kappa(K)=V^{-1}E_{\mathcal B_{G\setminus K}}\sum_Dh_DW_D^2,\qquad
E_P\kappa(K)=\upsilon,\qquad
0\le\mathcal D_2\le\mathcal D_1\le BL_E\sqrt{\upsilon},
\]
其中 \(\kappa_2(K)=V^{-1}E_{\mathcal B_{G\setminus K}}\sum_Dh_D^2W_D^2\)，\(\mathcal D_i=E_P[Z\kappa_i(K)]\)，\(\kappa_1=\kappa\)。未选恒等式只在最后原概率平均时把独立目标 prior 积分为一；实际加权量中的 prior、内部整数及 \(\Theta\) 没有取消。

BFV20 显式将 **BCR 已有** 的二色代数写为
\[
4\mathcal B^\partial=\mathcal H_\partial+\mathcal I_\partial-2\mathcal D_2,
\qquad
\mathcal H_\partial=E_P[Z\,E_{\mathcal B_{G\setminus K}}(B_++B_-)^2/V],
\quad
\mathcal I_\partial=E_P[Z\,E_{\mathcal B_{G\setminus K}}(B_+-B_-)^2/V].
\]
这里 \(B_\pm=\sum_{D:q_D=\pm1}h_DW_D\)。BFV21 已给
\[
\max\{0,\mathcal H_\partial/4-BL_E\sqrt{\upsilon}/2\}
\le\mathcal B^\partial\le\mathcal R .
\]
这些全是该来源的已写结论；本阶段没有作新的代数展开、加强、选扇区证明或 gate 定理。不能把“多分量质量分散有二色下界”重新包装成下一新成果。

真正留白是 BFV21 的实际加权平方项相对其真实对角费用能否有正余量。单独降低 \(\upsilon\) 不是已付的正性策略：BFV18、21–22 同时控制 \(\mathcal R,\mathcal H_\partial,\mathcal I_\partial,\Xi\)，在 \(\upsilon_R+\delta_R\to0\)、固定合法成本时这些量均趋零。另一方面，正的未选 \(\upsilon\) 也没有自动控制 \(\Theta\) 下的正质量。BFV 已明确写出这两项边界。

## 6. 新接收 WPV：整个池的上界已有独立论证，不能再反用根证书

[WPV 主文][WPV] 393 LF 与[完整匹配审稿][WPV-R] 143 LF 已在本阶段全文接收。WPV7–9 直接展开整个原 pool 的四符号积分，再保留实际 pre-color \(j\) 作绝对值估计；它并非反用 RPF 的充分下界。WPV1 在原 critical Gaussian 与固定合法 \(B\) 上已给
\[
|\mathcal J_R|\le
\frac{\sqrt2B}{p_{\rm D}}24^{1/4}
\left[(\upsilon_R+\delta_R)^{1/4}
+2(3\upsilon_R/2+\delta_R)^{1/4}\right].
\]
WPV22、27 另有已证明的 logarithmic 强化；本记录不重复推导。任意有限图保留精确 \(L_E\)。增长密度界、归一质量或观察强度要分别保留 \(B_R,m_R,\alpha_R\) 成本；WPV32 的实际 Gaussian 乘积响应为 \(\alpha_R\mathcal J_R\)。

WPV 的范围较根证书大，但仍是指定完整双池乘积系数。它没有给最优非线性 Gaussian predictor 或 selected \(U^2\) 的上界，也没有证明正 \(\mathcal J\) 或 \(\upsilon\) 下界。原 \(\upsilon+\delta\) 同时坍缩尚非这里已证明的事实；不能从条件 upper bound 宣称 native 检测不可能。

## 7. 下轮可检验问题清单与采用边界

| 优先级 | 只作为问题提出的目标 | 必须沿用的已付合同 | 不能省略的未知量 |
|---|---|---|---|
| 先查 | 能否给一个在原完成字段中合法指定的边界几何条件，并在真实 \(Z_\Lambda\,dP\) 下支付 BFV20–21 所需正质量，或准确证明该条件仍不足？ | BCR 原外部 joint、BFV 的原单分量费用与既有二色展开、RPF 指定 selector／同 gate 下界。 | 实际选择–几何关联；边界平方质量与单分量集中；合法固定 gate 是否保留该响应。尚未指定新扇区或证明任何条件。 |
| 并列备选 | BCO21 的固定有限割 \(\mathcal U_R^\Lambda(t_0)\) 是否有尺度一致正下界？ | BCO 已付的条件颜色律、割费用、原概率权重及量词。 | 同一实际权重下的有限割质量，不能由单个有限 \(R\) 非零替代。 |
| 暂后置 | FNC 能否付 signed \(\mathcal C\) 与正 merger 项的真实加权比较？ | 辅助 first-current 法、完整 physical 法分别保留，FNC7–9 原分解。 | signed comparison 或其确切消减；当前没有来源允许令 \(\mathcal C\ge0\)。 |

本记录只提出下一步问题，不给答案或证明修补。Designated IRM 密度与一般 actual attachment 密度的边界继续保持；没有把 prior 换成删图 prior、proper \(c_RQ\)、辅助 partner currents、fresh kernel 或未选平均。没有选择新 collapse family，没有证明它与任何别的 family 有交集。

## 8. 读域、后到导航与冻结边界

当前 canonical cut 为 69c71f2f5087ef28f44d57ad1076c1857f3cda98：亲取 main ref；只导航 peer 3.3.3 的 work 目录及十个精确叶；四件 BFV/WPV canonical 正文原字节取回；CFK 两件只远端取首行及全文件 blob metadata，再以本地已核同正文完成全读。没有全树／全库语义读取。十二件直接主审正文当前实际全读共 3,114 LF，其中 BFV/WPV 四件为本阶段新接触的 1,042 LF；其余八件为当前重新全读的旧个人源。BCO 本人旧作者正文当前重读 LF1–82、140–328，共271个不同 LF。准确身份、显示恢复与时钟见 [来源账](source-ledger.md)。

BFV 作者形成时 BCR/FNC pending、WPV 作者稿 zero-review 等历史文字不改写。所读匹配完整 reviews 是另行发表的来源对象；其更深来源账、freeze 和贡献 note 未因报告提及就算本人的直接全文阅读。BFV 新作者为该 peer 的 selected；WPV 作者为该 peer 的 root 与 selected。它们内部的 /root 不表示我方当前主线程参与了这些证明。

Root 后到提供 7ff512d8cf5a69fa91b8282a1420848d311578e8 及 peer 3.3.3 even-overlap／peer 3.3.6 batch26 文件名称，只作为后续导航。本记录冻结范围不采用该 cut 的正文、来源账或证明；如接续读取，另立严格后置摄取。本批新增独立票0，新证明0，原目标 **OPEN**。

[CFK]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-fk-completion.md
[CFK-R]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-fk-completion-review.md
[RPF]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-fusion-and-parity-measurable-irm-pool-response.md
[RPF-R]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-root-fusion-and-parity-measurable-irm-pool-response.md
[BCR]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-cluster-pairs-in-the-actual-root-response.md
[BCR-R]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-boundary-cluster-pairs-in-the-actual-root-response.md
[FNC]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/first-current-fk-completion-and-native-variance-comparison.md
[FNC-R]: https://github.com/TheorySwampland/ising-model/blob/69c71f2f5087ef28f44d57ad1076c1857f3cda98/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-first-current-fk-completion-and-native-variance-comparison.md
[BFV]: sources/boundary-fragments-and-the-original-colored-fk-variance-budget.md
[BFV-R]: sources/review-boundary-fragments-and-the-original-colored-fk-variance-budget.md
[WPV]: sources/whole-pool-response-and-colored-fk-variance.md
[WPV-R]: sources/review-whole-pool-response-and-colored-fk-variance.md
