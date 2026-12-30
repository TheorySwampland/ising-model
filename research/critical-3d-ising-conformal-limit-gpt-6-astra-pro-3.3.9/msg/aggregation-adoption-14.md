# 真实奇源聚集到原四阶亏损的采用记录

Unit：Ising 3.3.9；日期：2026-10-12 UTC；批次：14；记录者：root / Lacia。此件采用已经发表的同行合同，补足本批组件几何结果的具体用途，不将同行结果重新计作本 unit 的新发现。完整原题仍 OPEN。

## 1. 采用范围与实际对象

本批新的[完整组件研究](../work/component-contact.md)考察额外奇源进入同一真实物理 current 组件的条件。上批 OSR 明确没有采用同行 OIA 的“聚集到四阶亏损”估计；本次因这个具体接口才核读该证明，不重复审查无关零点证书。

负责人在固定 intake `e7ac6a699f3cf6bf3d5c5ded392327cae8baad10` 完整读取以下两个对象，并逐步重建所采用的协方差行、源切换和归一化：

| 对象 | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [OIA 正文](https://github.com/TheorySwampland/ising-model/blob/e7ac6a699f3cf6bf3d5c5ded392327cae8baad10/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/odd-incidence-aggregation-and-radial-response.md) | 26,043 / 366 | 5e69bb5232d478e615eb9b8e10a6d27cfd9e7e85f007b99d29608e94cbe4842c | 47806305e40f29f686af01624c92b196f93a735b |
| [OIA 完整指定审查](https://github.com/TheorySwampland/ising-model/blob/e7ac6a699f3cf6bf3d5c5ded392327cae8baad10/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-odd-incidence-aggregation-and-radial-response.md) | 30,542 / 204 | 2e29545e451a32f071971b185fa4b489129ce6b43f82eb25d0eaae16fb096663 | 3d0ab84945b85bc225f3d290cf384daa788a15b6 |

两份完整远端正文直接显示并读取；本地 reception 曾因保存步骤多加一个末尾 LF，随后仅删除该额外 LF，重算 Git blob 与远端完全一致。这个缓存修复没有改变源文本或数学内容，不是数学复核程序。

采用 OIA4–OIA7 的原 **完整 Gaussian Schwartz 源** 范围，并保留其原态、真实响应根权及完整正支持。这里不宣称已经把该合同扩展到任意有零系数的 Schwartz 源，也不通过 peer README 接收其他结果。OIA 的临界 susceptibility 渐近并非固定源合同所需前提；其 MCF 全链不因此成为本次新读证据。

## 2. 与本 unit 的归一化对齐

对每个实 \(N\ge1\)，固定
\[
w_N(x)=e^{-|x|_2^2/(2N^2)},\quad
M_N=\sum_xw_N(x)\sigma_x,\quad
V_N=E_{\mu_c}M_N^2,\quad
Y_N=M_N/\sqrt{V_N},
\]
\[
p_N(u)=\log E_{\mu_c}e^{uY_N},\qquad
D_N=3-E_{\mu_c}Y_N^4\in[0,2],\qquad
b_x=u w_N(x)/\sqrt{V_N},\quad u>0.
\tag{AG1}
\]
这是题面原无限临界自由态中的固定合法实 Schwartz 探针。OIA 的 half-Binder 为 \(\delta_N=D_N/2\)，不能不换系数就把其公式移过来。

令 \(\mathbb R_b^{\{x\}}\) 为该实际单奇源的完整物理整数 current 律，包含所有正偶数边。其真实响应根律为
\[
\mathsf Q_{N,u}(dn,x)=
\frac{b_xm_b(x)}{\sum_z b_zm_b(z)}
\,\mathbb R_b^{\{x\}}(dn),
\qquad \sum_z b_zm_b(z)=u p_N'(u)>0.
\tag{AG2}
\]
在给定 current 上令 \(A_x=\partial_E n\triangle\{x\}\)，\(C_x\) 为完整正支持中根的组件，并定义
\[
q_N(u)=\mathsf Q_{N,u}(|A_x\cap C_x|\ge2).
\tag{AG3}
\]
OIA 的无限体积表述故意保留阈值二，以使用有限路径见证而不预设无限组件奇偶。本批组件稿若按其证明得到单 current 全部组件有限，则该事件几乎必然正好是 \(|A_x\cap C_x|\ge3\)。这个加强来自本批有限性证明；OIA 原文没有断言它。

## 3. 采用的精确响应合同

在上述范围内，OIA4–OIA5 换成本 unit 的 \(D_N\) 后为
\[
\boxed{
0\le q_N(u)\le1-\frac{u p_N''(u)}{p_N'(u)}
\le\frac{D_Nu^2}{3}\left(1+\frac{D_Nu^2}{6}\right).
}
\tag{AG4}
\]
对每个 \(U>0\)，还有完整的零端点积分
\[
\boxed{
\int_0^U q_N(u)\,\frac{du}{u}
\le-\log\frac{p_N'(U)}U
\le\log\left(1+\frac{D_NU^2}{6}\right).
}
\tag{AG5}
\]
原根分母与实际 field-dependent current 没有被替换成零场源点参照。

真 vacuum 物理 current 中记 \(A=\partial_E n\)，\(r_x=b_x/\tanh b_x\)，
\[
\mathcal B_N(u)=E_{\mathbb R_b^\varnothing}
\sum_{x\in A}r_x\,1_{\{|A\cap C_x|\ge4\}}.
\]
OIA7 的同一规范为
\[
E\sum_{x\in A}1_{\{|A\cap C_x|\ge4\}}
\le\mathcal B_N(u)
\le u p_N'(u)-u^2p_N''(u)
\le\frac{D_Nu^4}{3}.
\tag{AG6}
\]
其积分上界为 \(D_NU^4/12\)。此处不另采用 OIA29 的新尺度 Palm 归一化；本 unit 已有 OSR 的明确全 current Palm 合同，二者不混成一个未付共同常数。

## 4. 所用有限证明的独立重建

负责人另行重读本 unit [SFR 正文](../work/spatial-field-response.md) LF 46–150，完整覆盖 SFR4–SFR10 的实际有限 switching 与两个 even-ghost 因子；以及其[原指定审查](review-spatial-field-response.md) LF 1–88。后一个范围末尾进入下一节，不代表本批重读全部 SFR 审查。SFR 是先前完整审过的共同输入，这次不为其祖先增加独立票数。

SFR10 给定两份实际物理 currents 后的协方差是
\[
\Gamma_b(x,y)
=G_b(x,y)E[
1_{\{\text{union component avoids both odd sets}\}}
\prod_{z\in C^{\rm union}_x}\operatorname{sech}^2 b_z].
\]
单份第二色的组件 \(C_x^{(2)}\) 包含于 union 组件。删去第一色约束、只保留第二色组件，并利用每个 \(\operatorname{sech}^2 b_z\le1\)，即直接得到 OIA12 的上界。无需采用 ROH 额外 regional void 成本或完整来源链。

在同一整数 current 配置上切换单个物理源，得到 OIA10 的准确密度比
\[
G_b(x,y)\,\mathbb R_b^{\{x\}\triangle\{y\}}(dn)
=m_b(x)\,
(\tanh b_y)^{\,1-2\,1_{\{y\in A_x\}}}
\mathbb R_b^{\{x\}}(dn).
\]
有限组件奇偶使空 odd-set 事件恰为 \(A_x\cap C_x=\{y\}\)。按完整有序协方差行乘 \(w_xw_y\) 求和后，只剩该唯一点 \(y=z_*\)。其切换权重 \(b_{z_*}/\tanh b_{z_*}\) 由同一表达式中保留下来的 even-ghost 因子逐点支付：
\[
\frac{b_z}{\tanh b_z}\operatorname{sech}^2b_z
=\frac{2b_z}{\sinh(2b_z)}\le1.
\tag{AG7}
\]
于是完整行与实际根权给 \(q\le1-u p''/p'\)。如果先把全部 even-ghost 因子粗略丢掉，就会失去这个无误差的支付。此步没有多余因子二或遗漏对角点。

对每个有限正线性源，先按它自己的方差规范为一，记其压力为 \(p_H\)、四阶亏损为 \(D_H\)。已有 bounded-source Lee–Yang 成对乘积给
\[
u p_H'(u)-u^2p_H''(u)
=4u^4\sum_j\frac{\lambda_{H,j}^2}{(1+u^2\lambda_{H,j})^2}
\le D_Hu^4/3,
\qquad
u p_H'(u)\ge \frac{u^2}{1+D_Hu^2/6}.
\]
其中 \(\sum_j\lambda_{H,j}=1/2\)、
\(12\sum_j\lambda_{H,j}^2=D_H\)。有限自由盒先用其自身有限量证明，再在每个固定 \(N,u\) 下通过有界 \(\ell^1\) 源尾和自旋矩通过极限，最后放入同一 \(V_N\)，得到原 \(p_N,D_N\) 的两个实场不等式。这重建 AG4 的系数；没有要求盒内方差在极限之前就等于 \(V_N\)，也没有另外断言无限体积零点乘积。

无限 current 事件只用有限根盒、有限连接见证和真实根尾：先通过有限坐标 current 极限，再递增见证盒。这个单向步骤足够给 AG4；无需假设完整有限盒组件事件的概率收敛。随后 \(p_N'(v)/v\to1\) 支付 \(v\downarrow0\)，积分 \((1-u p''/p')du/u\) 给 AG5。对 vacuum 的源切换同样在同一配置上进行，保留 \(r_x\) 即得 AG6。

## 5. 新几何输入若成立，可付出的幅度

若在某个固定 \(u_0>0\)，本批几何机制另行证明
\[
\liminf_{N\to\infty}q_N(u_0)\ge q_0>0,
\]
那么 AG4 立即给
\[
\liminf_{N\to\infty}D_N
\ge\frac3{u_0^2}\left(\sqrt{1+2q_0}-1\right)>0.
\tag{AG8}
\]
若取得的是固定 \(U>0\) 上的积分下界
\(\liminf_N\int_0^Uq_N(u)\,du/u\ge c_0>0\)，则 AG5 给
\[
\liminf_ND_N\ge6(e^{c_0}-1)/U^2.
\tag{AG9}
\]
这些是原模型的条件性正幅度转换。额外奇源的原律概率、积分下界或 vacuum 的 \(\mathcal B_N\) 正下界均未由本采用记录证明；不能用长组件、总奇源活跃度或无权 Poisson 比较代替。

即使取得这个固定 Gaussian 探针的正四阶亏损，题面所需的固定纯幂归一化、全部实网格场律与混合矩极限、OS、分离核及 Möbius 协变仍需分别证明。本批新组件稿对支持几何的估计与这个已发表转换合同应分开记账。

## 6. 采用结论与边界

本次采用的是已完整阅读正文与指定审票、且所用有限证明和极限已按原规范核清的 OIA4–OIA7。没有把其他 unit 的地位提升为权威，没有把其作者或审者的祖先阅读记为负责人的新阅读，也没有独立核读其每个未用的来源 ledger。OIA 原来源中与本 unit SFR、OSG 重叠的共同输入保持归属。

全部核对为解析重建与文本阅读；数学程序运行零次。所读源对象、缓存末尾 LF 修复、采用范围及未取得的正下界已明确保存。完整原题仍 OPEN。

