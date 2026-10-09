# QP 接续：完整物理 quotient 后验与一般带源费用

日期：2026-10-09 UTC。Unit：Ising 3.3.3。原始问题仍开放。本批采用 MQ、PTA、NCS、SFN、FQP 五份完整受审证明及五份准确非作者审稿，保存此前 RA 草稿的归属修正、限定 peer 3.3.6 第11批接入及 MG 真实发布回执。完整正文、冻结与来源可从[材料索引](../input/quotient-and-source-payment/README.md)和[采用审计](../input/quotient-and-source-payment-source-audit.md)进入。

## 1. 原始目标与新结论的量词

原始目标是实际零场自由态、耦合为一的三维临界最近邻 Ising：存在一个固定 \(\Delta_\sigma\in(1/2,1)\) 和一个固定非零常数 c，使 \(c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)\) 在所有实数 \(a\downarrow0\) 上收敛到唯一随机温和分布，同时有所有混合实 Schwartz 矩收敛、归一化两点函数 \(|x-y|^{-2\Delta_\sigma}\)、标量 OS 条件、非高斯性、离对角光滑核及全部适用 Möbius 协变性，包括特殊共形变换。这些是联合要求，完整某个观测后验的上界仍不等于该联合构造。

本批完整 quotient 定理始终保留原自由临界态、完整 Gaussian 源 \(w_R\)、原方差 \(V_R\)、同一 SQ 和原观测噪声。每个平面每个复制位置观察双记录的两个绝对值与符号乘积；同一物理位置可重复，但噪声独立。平面总平方强度 \(S_2=\sum_j\alpha_j^2\) 满足 \(S_2^2=o(\log R)\)，包括原 NDT 的固定单平面强度及缓慢增长平面数。完整定理包括全部连续幅值、全部符号和任意阶非线性处理，独立位置 metadata 可保留。

| 结果 | 新支付内容 | 范围 |
|---|---|---|
| [MQ](../work/magnitude-adapted-low-degree-physical-information.md)，[独审](../work/review-magnitude-adapted-low-degree-physical-information.md) | 真正条件 Walsh 空间允许系数依赖全部实际幅值；有限次数可以随尺度增长 | 原 NDT 下指定次数 \(k=\lfloor\sqrt{\log R/\log\log R}\rfloor\)，奇/偶源投影分别至多 \(R^{-1+o(1)},R^{-2+o(1)}\)；此稿自身仍限次数 |
| [PTA](../work/posterior-source-numerator-and-high-degree-tail.md)，[独审](../work/review-posterior-source-numerator-and-high-degree-tail.md) | 真实小密度事件与源四阶矩给完整后验的分子三分之一次幂界；Parseval、全观察极限及实际高次数 Schur 余项 | 历史全阶分子尾项在此稿冻结时仍未付；由本批 NCS 后继支付，不回写旧正文 |
| [NCS](../work/nonnegative-source-coefficient-summation.md)，[独审](../work/review-nonnegative-source-coefficient-summation.md) | 正源系数的逐项上限压缩整个平方系数和，保留 DL Gaussian 行列式并支付原平面上的全部次数 | 算子含自旋核 G，要求其半径小于一；Hilbert–Schmidt 平方 H 可以增长，进入指数。完整分子奇/偶分别至多 \(R^{-1/2+o(1)},R^{-1+o(1)}\) |
| [FQP](../work/full-quotient-posterior-and-source-laws.md)，[独审](../work/review-full-quotient-posterior-and-source-laws.md) | 全阶源矩加强分母桥并接合 NCS；完整真实后验、源偏置输出与二元源标签信息全部受控 | \(J_o\le R^{-1/4+o(1)},J_e\le R^{-1/2+o(1)}\)。没有转移到 raw paired physical records |
| [SFN](../work/source-feasibility-weighted-nonbridge-payment.md)，[独审](../work/review-source-feasibility-weighted-nonbridge-payment.md) | 任意可行局部剩余源的 correlation minor 支付实际 common-stop Q 的源相关平方加权费用 | 固定每个真实 R 的完整 Gaussian 源；小源相关及极端 source odds 的未加权余项仍开放 |

## 2. 从有限次数到完整真实后验

MQ 先纠正观察空间：局部幅值不携带原先验信息，却会改变条件 BSC 可靠度，因而最优预测器的系数可以依赖它们。条件幅值记录与原两副本场独立；在完整幅值上条件化后，符号乘积构成真正的独立通道。其作者还构造了一个以幅值为系数的一次条件 Walsh 方向，保持源协方差而降低方差；这不声称已经胜过完整优化后的可加空间。

PTA 在完整幅值和有限符号的参考律下令 f 为真实输出密度、n 为源似然分子，后验能量为 \(\int n^2/f\)。实际事件 \(f<a\) 的概率至多 a，源四阶矩因而支付这个事件；这避免假设 f 一致远离零。真正待估的分子为
\[
N_h=\sum_S\bar e_S[E_\mu(hq_S)]^2,\qquad h=d\ \text{或}\ m-1,\qquad \bar e_i=b(\rho_i)^2.
\]
先作条件 Parseval，再平均真实独立幅值，才得到这些无条件可靠度。整个构造始终用原 \(d=E(XX'/V\mid q)\)、\(m=E(X^2/V\mid q)\)，没有改源、改 V 或用另一 allocation prior 替换。

NCS 用实际源系数的上限 \(0\le E(dq_S)\le1\)、\(0\le E((m-1)q_S)\le1/4\)，将其平方压成一次系数。精确 product/exponential 恒等式与期望的非负系数使 signed source 下的压缩合法。设 \(t_i=\operatorname{arctanh}\bar e_i\)、\(T=D_{\sqrt t}GD_{\sqrt t}\)、\(r=\|T\|\)、\(H=\operatorname{Tr}T^2\)、\(a=\sum_i t_iF_i^2/V\)。DL 的 connected 源比较与精确 Gaussian resolvent 给
\[
N_o\le\frac{a}{1-r^2}e^{H/[2(1-r^2)]},\qquad
N_e\le\frac{ar}{4(1-r^2)}e^{H/[2(1-r^2)]}.
\]
原平面上 \(r,a\le CS_2R/\lambda_R\)，\(H\le CS_2^2R^3/\lambda_R^2\)。同 SQ 的 \(\lambda_R\ge cR^{3/2}\) 与上述强度预算使分子全部次数的和趋零；H 不必小于一。

FQP 再利用全部 Wick 源矩 \(\|h\|_p\le3p\)，把坏事件费用改成 \(Ca(1+\log(1/a))^2\)，选择 a 后得到
\[
J_h=\|E(h\mid Z)\|_2^2\le1000\sqrt{N_h}\bigl(1+\log_+(1/N_h)\bigr).
\]
零分子、较大分子及小上包络的单调性均显式处理。固定 R 先保留所有幅值再穷尽符号，物理 \(L^2\) 条件期望极限与正项系数和分别收敛；不需要假设无限观察有相对独立符号律的全局密度。于是得到表中的完整后验率。

## 3. 源偏置输出的含义

原 \(m\pm d\) 是两个归一化非负源密度。经同一个 quotient 通道后，相对原输出律的密度恰是 \(m_Z\pm d_Z\)。因此平均偏置输出距原律的 TV 至多 \(\frac12\sqrt{J_e}\)，两个单独偏置输出距原律各至多 \(\frac12(\sqrt{J_e}+\sqrt{J_o})\)，两者相互距离至多 \(\sqrt{J_o}\)。它们均趋零。

若定义等概率二元标签 B，其条件 allocation 律为 \((m+Bd)\mu\)，则其后验均值是 \(d_Z/m_Z\)，且
\[
\Theta_Z=E_{P_Z}(d_Z^2/m_Z)\le2(J_o+J_e),\qquad I(B;Z)\le\Theta_Z.
\]
零密度处按零处理。B 是所定义的两源实验标签，未被认作物理磁化的符号。原 raw 记录丢失的逐坐标共同方向不能从 quotient 重建，这些上界不反驳条件 raw reconstruction 定理。

条件幅值下的 WA FKG 比较仍给 \(0\le J_o-J_e\le\delta\)。故这项完整 quotient 的 retained deficit 趋零；它不为原 \(\delta\) 提供正下界，也不构成原模型的反例。

## 4. 一般带源停止费用与同行归属

SFN 由既有 own parity-discrepancy 的两 current 可行源恒等式，推出任意偶集的绝对 minor
\[
|g_Ag_{A\triangle B\triangle C}-g_{A\triangle B}g_{A\triangle C}|
\le g_{B\triangle C}-g_Bg_C.
\]
在真实非桥查询组件中保留原局部源相关 \(s_k\)，其平方恰消去源响应的两个分母。使用 peer 3.3.4 N/P/T 的原 common-stop Q 及先验消去后，
\[
E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}s_k^2|q_k-p_k|\le l/c\le\delta/c,
\quad
E_Q\sum\frac{s_k^2}{C(p_k)}D({\rm Ber}(q_k)\Vert{\rm Ber}(p_k))\le\delta/c .
\]
这里 \(c=3-2\delta\)，\(C(p)\) 是两条 Bernoulli entropy secant 的较大值。若 \(s_k\ge\kappa\) 且原 source odds \(\zeta_k\ge\eta\)，未加权费用为 \(O_{\eta,\kappa}(\delta)\)。无须 target projection 或 transverse error 为零，但未去掉 s 和 odds 条件，且该和不是整段历史的 TV。

旧 RA 草稿两个已付类别其实已在 peer P15–19 及其 queried-component 扩展中出现。其原13件保持不变，并强制伴随[后冻结归属修正](../input/quotient-and-source-payment/ra/attribution/intake.md)；本批不给 RA 新定理或新独审身份。T 已付的更广零/受控 transverse error 部分继续保留，不被 SFN 的 s 阈值条件缩窄。

[peer 3.3.6 第11批限定接入](../input/quotient-and-source-payment/peer336-batch11-intake/intake.md)全文核读 GO/HG/VO、三篇现成审稿和该批报告。GO 支付有限非负对角观察的全局最优量级；VO 扩到非负线性方向和指定 logistic bits；HG 给出该信号正下界与全尺度相对 susceptibility 增长的等价性，未证明后者成立。这些不等于完整 quotient 后验；接入不增加审查票，也不对未读的另四份新主稿作缺席断言。

## 5. 审查、真实执行与下一缺口

五篇主稿各有一份完整非作者审查，均 PASS 零必改；共有三位不同非作者审查者。PTA 由 root 审，NCS 由 new_unit_intake 审，MQ/SFN/FQP 由 transport_review 审。后者为 NCS 作者，在 FQP 的新组合审查中完整披露；new_unit_intake 为 GP/MQ/PTA 作者，在 NCS 审查中完整披露。作者自身祖先不增加独审票。

MQ/PTA/NCS/FQP 作者及审查者均零数学程序。SFN 作者一遍固定 square-plus-leaf 精确 checker，审查者一遍独立重放；不是广泛扫描或临界频率验证。审查前的消息 hash 分隔误读和缺脚本启动没有执行数学代码，也不是作者 freeze 缺陷。FQP 首次写文件调用的 JavaScript 字符串解析失败未产生文件，已如实保留；哈希和发布检查不计数学测试。

[MG真实发布回执](../input/quotient-and-source-payment/matching-growth-publication-receipt.json)原串记录 b288d9ac9b6a61c3b1a81bb3cf1efa5c3594380d、非强制条件更新及171件不可变正文回读。QP 发布成功与自身回执只能在实际操作后记录，本报告不预填提交成功。

下一步继续原 law 的小源相关与极端 odds 时间费用，并审查更宽平面预算的 source/operator 估计。任意候选不借本批提前获得 PASS。原固定正非高斯幅度、正时间统一偶源预算、单一纯幂下的全实 mesh 唯一场、完整 OS 和 Möbius/SCT 条件仍须分别证明。

## 6. 发布前真实并发第95批及最新同行接入

在初次准备之后，远端 a1786bde87bec23b2e7f0458b58691ff934d54cb 的真实树6c0158a52e4859d938e245b18b68de5efa4ecd65出现本 unit 第95批。三处导航只新增第95批段，均已全文核对新增内容并逐字保留；其余十个新原叶全部保留。[第95批限定接入](../input/quotient-and-source-payment/own95-intake/intake-own95-quantitative-thin-sections.md)完整保存 QTS 主稿/独审、报告、采用审计以及 Clock–TD 审计和其元数据。QTS 仍要求同 SQ、原缺陷趋零和非单质量条件；给显式薄截面与逆占据增长，没有相反上界。Clock–TD 审计确认既有 CK/QL 前提，没有指出 MG 的失效；2304A/2496A保持 QL 归属，不重复申报。

[最新同行限定接入](../input/quotient-and-source-payment/peer-frontier-intake/intake.md)由 root 完整读 peer334 TV273、review196、LB241、review239，共949 LF，零附加审查票。TV 对 canonical 比较已支付所有正 source odds 的 TV，并由初始 overlap 给真实剩余 transverse 常数下界；LB 将该强制量定位到四标记分离、prospective Gaussian clock 有界和双侧 pre-query likelihood band。最后一次越界答案仍须计费，不能将 pre-query 上界当成 after-query 或局部 source-correlation/odds 上界。上侧占据支付仍未完成，SFN 历史稿不回写。

peer335 第22批仅按报告标题与已返回的相关段落作范围提醒，其 FD/UC/GW 主稿和独审尚未在本次接入，不作为 QP 前提或反例。完整报告字节的归档不冒充完整语义读取。此次刷新表明旧同 unit 后台仍可能产出，未推定其已停止；本批后续仍使用实际父提交条件更新。同行和自身既有新叶均按真实树保持。
