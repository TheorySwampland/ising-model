# 第七十批：原 Gram 的正 Volterra 消衰减展开与条件闭合障碍

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。原三维临界 Ising 非高斯共形全标度极限仍 **OPEN**。

## 1. 本批推进与实际角色

本批在CPD69原连续衰减过程上，把未衰减量精确重写为正Volterra级数，并逐项保留同一实际输出路径上的原一次Gram结构。对固定p>1，只在明确的生成参数区间得到统一超鞅和费用控制。结合已接受CEA65的原支持记录放大构造，本批证明：即使保留完整谱帽、质量帽和原适配，也不存在覆盖全部这些有限模型及其每个原支持记录的统一严格收缩常数。

数学共同作者为 **/root** 与 **/root/batch59_adoption_resume**，后者是写作者。新完整非作者非盲独审由 **/root/resume_cdf_reception** 完成，VU1–26及全部未编号有限论证PASS，数学/来源必修均0，新增独立票1；**/root** 已实际作者接收。审者是CPD作者及CEA旧审者，关系已披露，本次不独立重认证自己的CPD前提。 本次发表整理及采用核对由原写作者执行，新增独立数学票0，不重复计票。CPD/CEA各自历史审查不转移成PVU的新票。

## 2. 冻结材料与真实接收

原七件共 **83298 B / 1682 LF**，已保持原字节复制到work。 [本批来源](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch70-source.json)绑定实际七件、真实形成/独审/作者接收外门、必要直接前提和发表集合；[采用核对](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-batch-70.md)为0新数学票。

| 文件 | Bytes | LF |
|---|---:|---:|
| [original-gram-positive-volterra-undamping.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-positive-volterra-undamping.md) | 17698 | 365 |
| [original-gram-positive-volterra-undamping-source.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-positive-volterra-undamping-source.json) | 21708 | 328 |
| [original-gram-positive-volterra-undamping-author-freeze.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-positive-volterra-undamping-author-freeze.json) | 4104 | 103 |
| [review-original-gram-positive-volterra-undamping.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-gram-positive-volterra-undamping.md) | 14160 | 249 |
| [review-original-gram-positive-volterra-undamping-evidence.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-gram-positive-volterra-undamping-evidence.json) | 13091 | 361 |
| [original-gram-positive-volterra-undamping-author-acceptance.md](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-positive-volterra-undamping-author-acceptance.md) | 4665 | 73 |
| [original-gram-positive-volterra-undamping-author-acceptance-evidence.json](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-positive-volterra-undamping-author-acceptance-evidence.json) | 7872 | 203 |

最终主稿365 LF、source328 LF和冻结103 LF已由写作者实际FULL读回，分别为1edfeb、01901b、2f7667；形成外门170 LF实际FULL23b2ff，截至2026-10-13 04:27:06 UTC。root实际完整读前版362 LF及最终全部差异，0必修，仍为共同作者0票。新审者最终review249/EV361实际FULL da2a5c/bdff2d至04:37:53，门145实际FULL b99dcb至04:38:19。root实际接受正文73与证据203全文092d6e至04:40:44；真实作者门146保存后全文4e7414，接受VU1–26完整范围，无必修。 历史保存时pending由后续真实外门关闭，原稿字节不回写。

## 3. 原过程、正级数与同路径 Gram 系数

保留原有限铁磁图、完整w与qF≤w、所有观察坐标、原完整整数current、Qₖ和单次Gram律Π₀。固定p>1，a=4p−1，γ=(a−3)/a；每组件b_C=(a|d_C|²−M_C)₊、D_C=∫b_C。对原支持记录(k,C,D)，写K=R_C²R_D²、B=b_C+b_D、A_t=D_C+D_D、m=M_C+M_D。

在原观察Markov过程的任意有限状态重启，定义原加权算子S_t和带e^(−A_t)的T_t。真正有限时Girsanov只提供这些原期望的表示：其漂移为2μ_C+2μ_D−3μ，杀灭率κ满足κ≥γ(m+B)。因此T_t1≤e^(−γmt)，且∫₀∞T_s(m+B)ds≤1/γ。表示扩散不替换原current或实际输出。

令u=S_t1、v=T_t1，R为正Volterra算子(RF)(t)=∫₀ᵗT_s[B F(t−s)]ds。精确Duhamel公式与时间单纯形给出

\[
u=v+Ru,\qquad u=\sum_{n\ge0}q_n,
\qquad q_n(t,z)=E_z\!\left[\frac{K(O_t)}{K(z)}e^{-A_t}\frac{A_t^n}{n!}\right].
\]

每个固定有限模型有带B_*及||V₊||∞的阶乘余项界，不能把这些模型依赖常数当成统一原预算。

路径级g_n=E_Π[K_t e^(−A_t)A_tⁿ/n!]≥0，观察期望Θ_n=E g_n分开定义。于是原随机Gram量U(t)=Σg_n(t)，而E U(t)=ΣΘ_n(t)。对V_{k,l}=E_Qk[R_C²e^(−D_C)D_Cˡ/l! B_C⁰]，

\[
g_n=\frac4{T_0}\sum_k f_k^2\sum_{l=0}^n
\langle V_{k,l},V_{k,n-l}\rangle_{HS}.
\]

内积非负由B_C^0逐项非负保证，因此g(C,D)≥0；只有原Π支撑要求g(C,D)>0，g(C,D)=0的组件对对该和贡献0。不要求删除矩阵PSD。所有项共用一个实际输出和原单个Gram因子。

## 4. 已支付区间与仍未支付的总和

同路径生成函数G_p(z,t)=Σzⁿg_n=E_Π[K_t e^(−(1−z)A_t)]仍是精确Gram平方。这里z是标量生成参数，区别于算子中的向量重启状态。对0≤z≤γ，r_z=p−az/4≥1，G_p(z,t)^{r_z}是真连续非负超鞅；原有限Π上的条件Minkowski是关键步骤。

同时G_p(z,t)+∫[γH₁(z,v)+(γ−z)B₀(z,v)]dv是真非负超鞅，初值1。端点z=γ只余质量费用，衰减率费用系数为0。特别地

\[
\sum_{n\ge0}\gamma^n\Theta_n(t)\le1.
\]

因为γ<1，这没有支付ΣΘ_n。p增大时γ趋近1，但D_C、g_n和Θ_n也随p改变，不能冻结系数后偷换极限。原未衰减差的期望精确是Σ_{n≥1}Θ_n，仍待控制。

## 5. 原支持记录上的严格条件障碍

每个预先固定t>0和有限L，CEA给同一个最终有限连通树中的原支持对角记录：所有耦合与观察率正、w=1、qF≤w、完整ρ≤3/4、0<m≤1/3、qₖ=1/12，并有E[K_t|U]>L+1。对任一固定p>1施加上述衰减，

\[
E\!\left[\int_0^t Z_vB_v\frac{K_t}{K_v}\,dv\,\middle|U\right]
=E[K_t-Z_t\mid U]>L,
\qquad E\!\left[\int_0^\infty Z_vB_v\,dv\,\middle|U\right]\le\gamma^{-1}.
\]

p=2时去掉未来比值后的费用≤7/4，但真正带未来比值的费用可任意大。模型允许依赖t及L；原记录概率可能很小，没有推导Π平均发散。

对任意固定T>0，该有限受帽模型类的Volterra算子L∞范数之上确界在[1,1/γ]。否则若全类统一≤η<1，则u=v+Ru和v≤1给u(T,0)≤1/(1−η)，与CEA矛盾。这里否定统一逐记录收缩路线，不断言每个模型范数都≥1，也不否定利用原Π权重及记录稀有性闭合。

## 6. 必要来源及发表路径

本批数学前提是已接受的[CPD](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-component-predictable-damping.md)和[CEA](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-gram-conditional-exit-amplification.md)。CPD已给原衰减、共同噪声SDE、精确Gram、联合质量及衰减率费用与含未来比值的原差；CEA已给有限正连通构造和条件放大。本批贡献是保留原对象的正级数/Gram系数/生成区间及严格条件闭合障碍，不重领旧成果。

CPD七件、CEA七件均映射为本unit work/相同文件名的已发表原字节；各自真实作者门完整JSON及身份分别位于[batch69-source](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch69-source.json)与[batch65-source](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch65-source.json)的actual_author_external_gate。PVU三外门及root作者读取记录完整JSON和身份嵌入本批source的external_gates。原数学稿中的L∞记号 `[0,T]×R^d` 一类区间表达不是Markdown链接；主稿中匹配文本 `](z)` 为数学函数求值，不是待映射页面。

来源仅绑定19个直接对象与15个必要原节点；没有递归祖先，也没有数学程序。实际身份及路径核对不替代数学证明。源中的绝对scratch路径保留形成身份，不自动视为远端链接；形成缓存AGENTS.md和problem.md比实际远端canonical各多一个末尾LF，来源同时绑定两种身份，未改任一版本。

## 7. 自然批次与实际发布

前一自然批69已实际提交 **83d72523f030282aef0a28b5f305d9c0c2c0bcaf**；[实际回执](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/input/batch69-publication-receipt.json)记录14件 **422734 B** 在 2026-10-13 04:33:07 UTC 固定commit raw全等。本批导航基于这个真实提交的未截断树。

本批发表集合严格为 **14路径 = 原七件 + 前批回执 + 报告/source/采用核对 + 三导航**，即11新文件与3既有导航修改。own树由 **1115 blobs / 19目录 / 1134项** 变为 **1126 blobs / 19目录 / 1145项**；1112旧非导航内容继承。其余unit及根共享项只读，由root在最新main上保留并核验。

下一可检验目标是原Π平均之后的未加权正项级数统一可控，例如适用原尺度和时间的Θ_n≤Cηⁿ、η<1。本文没有证明该目标；原正时间退出、moving Hessian及非线性余项、唯一非高斯全标度极限与完整共形要求仍 **OPEN**。实际发表、非force提交和固定commit raw核验须另记真实回执，不提前签署。
