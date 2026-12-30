# 固定10173：原始分量的诱导分支计数来源核查

日期：2026-10-07 UTC。Unit：Ising 3.3.3。固定同行 Ising 3.3.2 提交 [10173f6d](https://github.com/TheorySwampland/ising-model/commit/10173f6da9822239a11dcdd6f6ded08fa3e7d2cf)。root 只读读取以下三份全文，重算其从明确输入出发的有限及极限推论。同行目录未改动，亦未以其结论标签替代公式核查。

## 1. 固定对象和实际读取

| 文件 | 字节 / 行 | Git blob |
|---|---:|---|
| [source-component-branch-count.md](https://github.com/TheorySwampland/ising-model/blob/10173f6da9822239a11dcdd6f6ded08fa3e7d2cf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/source-component-branch-count.md) | 22109 / 333 | 11e8ee9ddaf392f50a941578ab65c5f25ada32b5 |
| [review-source-component-branch-count.md](https://github.com/TheorySwampland/ising-model/blob/10173f6da9822239a11dcdd6f6ded08fa3e7d2cf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-source-component-branch-count.md) | 20313 / 182 | ad6489d3321ae2549e8531297452e713e1272032 |
| [source-component-branch-supplement.md](https://github.com/TheorySwampland/ising-model/blob/10173f6da9822239a11dcdd6f6ded08fa3e7d2cf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/source-component-branch-supplement.md) | 12418 / 234 | 51247c0a2d77de1a76ff5bf0d5b19d71fab75505 |

四个实际下载文件还包括其275行 source-index；四份缓存的字节、SHA256和Git blob均已重算匹配。完整三份证明的读取与元数据核验是不同范围：没有把读取source-index等同于重新全文审核它所列的所有上游论文。完整精确身份见随附 verified-source-metadata.json。

BN的主要输入是3.3.5的AI2原有限图低诱导分支活动预算，以及3.3.2已发表的WC原源加权clock。root 本次全文读BN、非作者审查及贡献记录，但没有在本次新读全部482行AI源或331行WC源；其直接复核范围在同行RBN §§2–3明确列出。原活动／IP温度证书、WC清空恒等式和既有严格χ增长保持原有归属和审查链。以下结论的采用保留这些明确输入，不自称新增完整历史primary审查。

root 同期直接重读普通unit的 white-source-occupation.md 开头及无条件free-graph screen (7)–(11)，blob61fdeddfa35fc7f014c18f5e737ce4c904ee103a；又读Unit2 msg/plane-vacuum-clearing.md的(1)–(4)、完整(31)–(36)和ordered passage、(53)–(54)，blobf858933975587f6cb144c791107958c9fa82beb7。它们也独立核对了BN使用的完整分量穷尽，没有采用white tangent。

## 2. 同一真实测度中的有限连接

有限最大度6图、统一0<tanhβ≤13/50耦合、任意非零非负源w，令F=Gw、V=wGw、W=Σw、m=maxw、s=V/(mW)、e=Σw²/V。恒等式es=Σw²/(mW)≤1保持源乘常数不变。

原Q选择有序端点(x,y)，权w_xw_yG(x,y)/V，再取源为x△y与空集的两条原始完整电流。x=y sector和所有真空附件均保留。b(K)数的是完整顶点集诱导图H[K]中度≥3的点；某条诱导边的电流可以为零。

对A={b(K)≤ε|K|}，credited AI2给E[e^{c|K|};A]≤Ce，因而P(A)、E[|K|;A]均≤Ce。credited WC给Z=M_w/(ms)的Laplace≤1/(1+t)及P(Z≤a)≤ae^{1−a}。A外 b>ε|K|≥εM_w/m，直接得

\[
Q(b\le\varepsilon a s)\le ae^{1-a}+Ce,
\qquad
E e^{-tb/(\varepsilon s)}\le\frac1{1+t}+Ce\min(1,t/s).
\]

第二式的误差来自A上正差≤min(1,t|K|/s)，因此在t=0确实消失。并未对一个常数误差不等式求导。源占据恒等式EM_w=Σ_z w_zF_z²/V≥V/W与同一坏类一阶界还给Eb≥ε(s−Ce)，允许左侧为无穷。

## 3. 负矩、对数、原始单点原子

对r>0，以Gamma积分表达E[(εs/(1+b))^r]。0<r<1时主项≤Γ(1−r)，误差≤Ce(εs)^r；s≥1用es≤1，s<1直接用s/(1+b)≤s。因此r<1范围有与图及源无关的上界。r>1用1/(1+t)≤1/t给Cs^{r−1}；r=1只给C log(2+s)。所有积分非负，Tonelli顺序合法。

完整分量为{x}只能来自相同端点，故

\[
Q(|K|=1)=\frac1V\sum_xw_x^2
\left(\frac{Z_{H\setminus x}}{Z_H}\right)^2,
\quad ce\le Q(|K|=1)\le Q(b=0)\le Ce.
\]

Z为归一spin／空源current partition，隔离spin因子为1；两条current给外比值平方。补充稿直接积分中心spin给更强cosh(6β)^(−2)下常数，正文较粗e^(−12atanh(13/50))也正确。因真实零原子有正质量，去掉+1的任何正阶负矩都无穷；不能统一t删除Laplace误差。

WC的分数负矩还给E logZ≥−γ_E。有限图logZ可积，Gaussian全源时log正部由M≤W控制、负部由任一r<1的负矩控制。由A外b>εM/m及A上的log损失≤log⁺(ε|K|)，得到

\[
E\log(1+b)\ge\log(\varepsilon s)-\gamma_E-Ce.
\]

这是下界，左侧可为正无穷；没有引入∞−∞。审查已修正confidence措辞：每个η有自己的固定c_η>0；未证明一个固定c使概率趋1。

## 4. 原Gaussian全源与所有实尺度

先固定N和有限源截断，再取真实free outer boxes。固定完整顶点集事件由内部及所有crossing counts确定；finite-count TV传递其原子，六面反射screen使完整分量顶点集紧，进而其countable finite-set law在TV下收敛。指数observable先截顶再单调收敛。局部电流弱收敛本身不足。

固定N后去源截断，端点律正是全律条件于两个端点都在截断内，TV距离1−V_{N,L}/V_N；同一个固定pair kernel不能增大TV。源质量的误差逐分量≤Gaussian源尾和。于是先建立完整全源law再重跑Laplace和矩推导，不把移动整数阈值穿过原子。

全部大实N上s_N=V_N/W_N≈χ_floorN，严格χ增长给s_N/N^(4/3)→∞，e_N=o(N^(−4/3))。Gaussian和的精确比值e_Ns_N→2^(−3/2)，因此Q_N(b=0)和全部低诱导分支密度类均≈1/s_N。r>1的regularized负矩上下阶数均为s_N^(r−1)，r<1的比较余项消失；r=1仍只有常数下界与log上界。没有正方向的尾紧性结论。

## 5. 固定N的无穷均值确实属于原模型

root 直接打开[Duminil-Copin–Panis 2404.05700v2](https://arxiv.org/html/2404.05700v2)，核对(1.1)–(1.3)模型／free state、Theorem1.3的陈述以及完整Theorem1.8证明(1.35)–(1.41)。三维critical bubble发散是无条件结论。其短证法用两次Cauchy–Schwarz和MMS；若bubble有界，(1.13)迫G(ne₁)≥cn^(−3/2)，再与轴向平方的harmonic发散冲突。采用Theorem1.3作为既有primary输入，未声称本次重新审查Section2或修复其梯度表示的历史链。

对每个固定N，原F_N(z)≥G(z)因为w_N(0)=1，故occupation加Tonelli给E_Q|K|=ΣF_N²/V_N=∞。低分支类的|K|均值却有限，A外b>ε|K|立即给Eb=∞。这与完整分量几乎必然有限一致，不能由此推断随N的分布不紧。

本次primary检索读取标识为turn206view0、turn207view1–2、turn208view0–1；稳定URL及实际段落范围已在上段列明。没有将网页检索标识当成论文版本哈希。

## 6. 对接续方向的影响

该结果给的是同一原始单分量内的全局诱导分支数，不给分支的位置、occupied-current分叉、两分量实际接触或accepted interaction的正差。即使全局分支量大且均值无穷，仍未控制SH的平面接触量或相应自由半空间响应。不存在从b(K)的负矩直接替换plane-contact负矩的已证映射。

低分支accepted预算的更快o(N^(−4/3))继承全部原比较系数，特别是根密度D_ρ与固定heat time的t^(−3/2)/b_N(t)；两步历史还保留原δ_N项。本intake不把它们删除。

BN1–BN26及贡献稿的必要推论在其明确输入下未发现数学阻断。它们可支持把注意力集中到高分支的真实配对平均，同时保持原始正四点幅度、固定纯幂全场F、条件边界恢复及完整SCT开放。SH或DS均不以该新BN结果作为已证明的额外振幅输入。
