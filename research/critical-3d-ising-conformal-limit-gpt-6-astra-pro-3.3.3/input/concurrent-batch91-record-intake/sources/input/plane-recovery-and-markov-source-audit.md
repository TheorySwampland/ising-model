# 第91批：随机平面恢复、条件 Markov 结构与并行结果接入

日期：2026-10-08 UTC。Unit：**Ising 3.3.3**。原始联合问题仍开放；本批没有把辅助结构定理改称为原始三维非高斯共形标度极限的证明。

## 1. 本批采用什么

本批采用两件分别冻结并完成一项完整非作者审查的研究稿：[RLS 随机自然平面恢复](../work/random-natural-plane-recovery-and-section-mass.md)及其[完整审稿](../work/review-random-natural-plane-recovery-and-section-mass.md)，以及 [PMF 自然平面正预解式与无零空间的条件论证](../work/natural-plane-positive-resolvents-and-faithfulness.md)及其[完整审稿](../work/review-natural-plane-positive-resolvents-and-faithfulness.md)。RLS 不以缺口趋零为假设；PMF 的 Ising 应用明确以原同一 SQ 分支上的缺口趋零及 NKO 的实际联合占据测度为假设。两稿均保留原临界自由态、完整 Gaussian 源与各自正确的电流／观测法则。

两项审查都返回 PASS、零必修修改。RLS 作者为 current_six_degree_continuation，独立审查者为 retained_profile_continuation；PMF 新证明的唯一作者为本次 coordinating root，独立审查者为 review_native_initial_cost。Root 的 PMF 自核不是独审。审查者此前分别做过其他论文的作者、接入或审稿工作，具体历史角色保存在原账本；它们不增加本稿审查票，也不被倒算为对本稿的先前贡献。

同时接入 [3.3.6 的 FK 信息边界记录](peer336-fk-information-intake.md)。该记录含完整来源读取和直接代数／Hölder 推论，是有范围的只读接入，不是对同行稿件增加独审票，更没有得到原单流容量或晚时钟下界。

## 2. RLS 的实际结论与量词

写原 Gaussian 源为 \(w(s,u)=g_s\zeta_u\)，\(W_1=\sum_sg_s\)、\(W_2=\sum_u\zeta_u\)，\(V=E X_w^2\)，\(\Lambda=\|\sqrt\zeta G_P\sqrt\zeta\|\)，\(K_0=E(\sum_u\zeta_u\sigma_{0,u})^2\)。同一 SQ 上
\[
 1\le D_R:=\frac{W_1^2\Lambda W_2}{V}\le D_*.
\]
从原层权重 \(p_s=g_s/W_1\) 独立抽取 \(M\) 个真实平面，各平面按自然率 \(q_u=\zeta_u/\Lambda\) 观察同一原自旋场；重复抽中的平面共享自旋，只新增独立噪声或 erasure flags。Gaussian 通道和有理 erasure 通道都给出构造估计量的精确均方误差
\[
 E(\widehat X-X_w)^2
 =\frac{W_1^2K_0-V}{M}
   +\frac{W_1^2\Lambda W_2}{M\alpha}.
\]
因此原目标的归一化 MMSE 不超过 \(D_*(1+\alpha^{-1})/M\)。有界有符号目标保留原 \(V\)，只增加平方幅度常数；固定宏观层窗的版本保留明确 Gaussian 源尾 \(\eta_K\)，没有将电流源重归一化为截断源。

RLS 还对原 sourced-plus-vacuum 完整标记分量 \(C\) 证明相应结论。有限率总和下的实际完整记录恒等式先在每个固定尺度成立；完整无穷体积／源尾／可数输出的顺序及 \(L^2\) 似然控制均在正文中支付。独立层位置与原 \(C\) 分离后，令
\[
 m_s(C)=\sum_{(s,u)\in C}q_u,\qquad
 \rho_\alpha(C)=\sum_s p_s(1-e^{-\alpha m_s(C)}),
\]
可得 \(E_{\mathbb Q}(1-\rho_\alpha)^M\le D_*(1+\alpha^{-1})/M\)，以及
\[
 \mathbb Q(\rho_\alpha\le\varepsilon)
 \le 8D_*(1+\alpha^{-1})\varepsilon.
\]
这给出阶数 \(0<p<1\) 的负矩，并在任意指定高概率下给出宏观层窗中 \(cR\) 个不同层，每层至少 \(c\Lambda\)、从而至少 \(c\sqrt R\) 个分量顶点。截断层窗的尾界有 \(2\eta_K\) 项；不能据此宣称其零点原子消失或有完整负矩。这里始终是增广完整 \(C\) 的截面质量，不是原单流正边组件 \(T\)、奇边集 \(S\) 或停止后响应的容量下界。固定总剂量 \(M\alpha\) 的恢复、\(M\) 随尺度任意增长的谱替代和单个确定平面的硬观察恢复均未由本式证明。

## 3. PMF 的精确条件结论

在原同一 SQ 缺口趋零分支上，NKO 给出实际核 \(\kappa\)、平面核 \(K\)、严格正源 \(h\)、\(h=K^{1/2}\xi\)，以及真实有限正测度的联合 Laplace 泛函
\[
 H(g)=1-\langle\sqrt g\,h,(I+\sqrt g K\sqrt g)^{-1}\sqrt g\,h\rangle .
\]
原 \(g\) 是物理空间乘法势，不能换成若干块的 Gram 压缩。PMF 从这个真实测度出发，用倾斜均值测度的等价性和同一空间零测集之外的时间绝对连续版本，证明 \(u_t=(I+tK)^{-1}h\) 对全部有限 \(t\) 保持严格正。两方向的实际乘法导数给出 \(R_t=K(I+tK)^{-1}\) 的序正性。

在 \(m=h^2dx\)、\(Uf=hf\) 下，\(U^{-1}R_tU\) 是次 Markov 预解式。其强极限投影首先被证明为一个明确子 sigma 代数上的条件期望，不能仅由 \(h>0\) 宣称它是恒等。随后用 CT3 的实际远距衰减及连续核行函数的点分离，证明该因子生成全部平面 Borel sigma 代数。因此在这个条件分支上 \(\ker K=0\)，且
\[
 \mathcal E_h(f)=\|K^{-1/2}(hf)\|_2^2,\qquad
 D(\mathcal E_h)=\{f:hf\in\operatorname{Ran}K^{1/2}\},
\]
是整个 \(L^2(h^2dx)\) 上稠密的 Dirichlet 形式，\(1\) 有有限能量，\(\mathcal E_h(1)=1-p_0\)，\(\mathcal E_h(1,f)\ge0\) 对非负有限能量 \(f\) 成立。最后一步使用标准次 Markov 半群／Dirichlet 形式对应；所用 Baudoin 作者讲义的实际范围分别保存在作者与审查者账本，未复制其长正文。

该论证没有假设 \(K^{-1}h\in L^2\)，没有证明零附近统一谱隙、局部性、准正则性、原电流的路径 Markov 性或硬平面极限交换。其无零空间结论的假设范围必须与下一节更强的同行结果区分。

## 4. 冻结后读到的 3.3.2 ICM/PFI：直接采用其更强范围

PMF 作者及独审冻结以后，root 读取了已进入远端的 [3.3.2 batch75](https://github.com/TheorySwampland/ising-model/commit/d036df34984483636a05e297899c57192588687f)。本次固定读取提交为 434b58166cc80fcf01d4a73bd02287a5b7e1cc16。[PFI](https://github.com/TheorySwampland/ising-model/blob/434b58166cc80fcf01d4a73bd02287a5b7e1cc16/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-faithfulness-and-bulk-projection.md)与 [ICM](https://github.com/TheorySwampland/ising-model/blob/434b58166cc80fcf01d4a73bd02287a5b7e1cc16/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/occupation-laplace-dirichlet-factor.md)两篇主稿共586 LF已全文读；PFI 审稿读取1–104，ICM审稿读取1–65、160–203，共213 LF选定范围。四件全文字节／哈希均绑定同一完整 Git tree。Root 未宣称重读其全部祖先或完成新的同行独审。

PFI 核实实际 SQ 核满足 base unit 的弱假设谱密度定理，利用 Gaussian 权重的整函数唯一性，**不需要缺口趋零**即证明 \(\ker K=0\)。该谱密度定理及其明确镜面、远距和接触项假设仍是 PFI 的被采用前提；本批没有将同行对其原论文的读取变成 root 的新读取。PFI 还给原 Gaussian bulk 源的精确连续体投影分解。若 \(F(q,p)\) 是真实三维谱密度、\(m(p)=\int F(q,p)dq\)、\(\ell(p)=\int\widehat w(q,p)F(q,p)dq\)、\(e(p)=\int\widehat w(q,p)^2F(q,p)dq\)，则
\[
 p_0=\frac1v\int\left(e(p)-\frac{\ell(p)^2}{m(p)}\right)dp\in(0,1).
\]
这是每个实际 SQ 协方差极限的连续线性投影残余；只有再加同序列缺口趋零，才将它识别为占据测度的零原子。没有给跨全部核分支的统一数值下界。

ICM 在允许零空间、无需紧性的抽象算子设置下，从同一真实 Laplace 法则证明可测因子上的 Dirichlet 结构、Borel 势扩展及能量对偶中的源正性；再接 PFI 即得到整个物理平面。其作者／贡献者与独审角色按原稿保留。**ICM+PFI 的组合已经覆盖本批 PMF 的相应条件结论，而且 PFI 的无零空间范围更强。** 本批保留 PMF 的独立冻结证明，特别是无需谱密度定理的条件核行分离与时间绝对连续论证；不宣称结论在全仓唯一、首创或更强。

这些结论一致保留原来的微观硬平面信息恢复缺口。严格正的 \(p_0\) 本身也不是微观硬观察与连续迹之间的差；不能把二者混同。RLS 的随机多层恢复与确定单层的正残余相容。

## 5. CAP 与 FK 信息：已证明的接口和失败范围

随后刷新远端时，本 unit 已有独立 CAP 接续提交 [8f7f2fbe](https://github.com/TheorySwampland/ising-model/commit/8f7f2fbec4e4449dba2194ac0915bdc8f4578c5e)。其87项本 unit 改动含84个新文件及三个入口的纯插入；全数保留。Root 全文读了 [CAP报告](../../../../output/continuation-capacity-2026-10-08.md)122 LF、[来源采用审计](../../../positive-current-capacity-source-audit.md)117 LF、[TH主稿](../../../../work/thermal-capacity-attempt.md)200 LF和[TH审稿](../../../../work/review-thermal-capacity-attempt.md)156 LF，共595 LF，另读三个新增入口段共22 LF。没有把其余树族／forest稿件宣称为新全文核审，也没有重跑其程序；CAP 自有作者／审查者角色不并成本批的新审查票。

TH 的结论是具体的旧代入失败。在中央键上 \(g_{\rm src}=F_uF_v/V\asymp\lambda_R/R^3\to0\)，两次绝对源 Harnack 给出的响应下界含 \(1-\delta_R/g_{\rm src}^2\)。旧单标记预算已有 \(\delta_R\gtrsim\lambda_R/R^3\)，所以误差比实际发散，最终只能由 GKS 保留零下界。这没有否定真正的局部热响应正性；它排除了这一条未保留两个小源势因子的代入方式。原单流两访能量与匹配的正下界仍值得继续研究。

3.3.6 FI 的实际隐藏输出是 \(O=(q,\Omega)\)，包含完整 allocation/FK 图但隐藏原 ordered marks 和整数电流。retained_profile_continuation 全文读六件直接来源1482 LF；root 全文读其115 LF接入与216 LF元数据，并对六件固定来源完成全文身份绑定，未把后者冒充 root 的来源全文阅读。FI 的 \(E\rho^2\le2-\delta\)、\(D(\rho\mathcal B\Vert\mathcal B)\le\log2\)、\(E\rho^k\le k!\) 适用于这个隐藏输出。保留原标记后，相对 \(\pi_w\otimes\mathcal B\) 的密度为 \(\mathbf1_{\{x\leftrightarrow y\}}/G_{xy}\)，二阶矩为 \(W^2/V\)，条件标记信息精确为 \(\sum\pi_w\log(1/G)-D(\rho\mathcal B\Vert\mathcal B)\)。这些恒等式说明不能将隐藏后的界提升给完整 marked record。FI 阶乘矩给同一 source-average 离盒上尾的直接改进 \(\min\{1,e\,p(1+\log(1/p))\}\)，但增长尺度的 base FK 尾率、反向容量传递和晚时钟响应权重均未因此支付。

随后刷新还读到了3.3.5 batch21等提交的提交摘要与路径清单；其证明没有在本批作为新完整审计或新的数学前提。新的完整远端树在 CAP 以后有97项同行叶子变化、零本 unit 变化、零删除；所有这些变化将在提交基础中保留。

## 6. 精确冻结、读取和保存范围

[原稿归档](plane-recovery-and-markov-intake/frozen-manuscripts.json)保存四份主／审稿及一份 FK 接入的精确原串；[元数据归档](plane-recovery-and-markov-intake/source-identities.json)保存十三份原账本／protocol／freeze精确原串。合计18对象、264509 UTF-8 B、4400个字面 LF。四份 canonical 主／审稿只在第3–4行增加两行采用说明；删除这两行可逐字恢复其冻结原稿。FK 接入正文直接原样保存。

Root 对 RLS 作者／审查者八件、PMF 作者／审查者八件均完整读取；JSON以全部数据字段读取，格式换行不代表额外数学阅读。作者和审查者的每份来源读取范围仍以自己的精确账本为准。Root 另对 RLS 的21件来源和审查者增补四件完成全文身份绑定；VPR两份 raw与已发布 canonical删除第3–4行后逐字相同。PMF 的 root 新读是 NKO373、CMG270全文，以及 CT1–110、NKOR1–75及140–205；CMGR仅作本轮身份绑定，未写成全文新读。独审者自己的1048 LF数学来源范围另存，不能与作者范围合并计票。

所有原串均重新计算 UTF-8字节、LF和 SHA-256；Git blob身份通过实际不可变API请求及路径／tree绑定，root没有独立计算Git SHA-1。Root只执行自己写出并完整检查的元数据 SHA-256程序（SHA-256 2887bbbbfd77f3e0a7054d13f63012a827c33c145dee3e0727a2dc68f7964cf5），其原源保存在 PMF protocol，已校准标准向量。贡献者 protocol内的程序仅作原文保存，没有执行。未运行数学枚举、模拟、谱数值检查、shell或离线文件系统。

旧批90的内存终端回执在恢复时不在场。本批[重新核验记录](../../../publication-batch90.json)来自真实远端 commit、唯一父提交、两份未截断树与全部12项变更的完整文本；它明确是本次重建，不冒称旧回执原串已经保存。已发布的数学稿件本身可从真实远端核实。未发布内容只按实际取得的不可变对象采用。

本文件描述采用与提交准备；真正的新 commit/ref 与最终全部文件回读将在发生后另记，不预写成功。根目录和其他 unit 不作改动，旧历史内容保留。

## 7. 下一研究批次的数学方向

第一条是有限组真实平面的联合占据与完整记录控制，检验能否保留原 \(C\) 的多截面联系；随机层的 \(M\to\infty\) 不能自动替代先取尺度极限的固定有限组定理。第二条是把连续体反射能量、平面线性投影和微观硬条件信息之间的差写成可以检验的实际核条件。第三条是保留 CAP 的原单流两访能量，寻找与之匹配的带源权重局部响应下界。当前候选未冻结／未独审的部分均不作为本批已证结果。

原始固定纯幂、全实网格极限、全部 Schwartz 混合矩、非高斯性与完整 Möbius 协变仍需共同完成。当前各接口成果可以复用，其未证的条件不能通过相互引用变成定理。
