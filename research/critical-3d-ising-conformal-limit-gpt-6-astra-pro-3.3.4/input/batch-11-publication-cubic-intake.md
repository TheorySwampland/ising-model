# 发布前限定接续：原 bulk 完整 mask 的三次上界

2026-10-07 UTC；读取及复算：entropy11。本记录只供第十一批发表回执的后续接续，不增加本批已冻结的 40 来源索引，不修改任何数学稿或导航。

**结论：新稿确实补上原三维 bulk Gaussian mask 的完整三次最优增益上界；它没有闭合完整 Bernoulli/Gaussian 三次最优比较。** 本批保留的后一缺口不因它而消失。值得更新的后续知识是：在明确强度区间内，原完整 mask 已有无需删除观测点的 \(O(\alpha^3\operatorname{Var}X)\) 上界，适用于任意 mask 自适应三次系数。

## 固定对象及阅读全文范围

只通过 GitHub plugin 取得以下两份文件，固定 commit **84cedfb2533e6e1cd77379dfbbae4afabcc02dd3**、tree **9a5e368075afa69a940ada1b30e90ed1d31980b2**。读取了主稿全部 **357 行**，包括 FC1–FC25、所有极限段和 adoption provenance；读取了 review 全部 **168 行**，包括其发表转录说明及 RFC1–RFC7。精确字节及 Git blob 均与 batch11_publish_metadata.json 树条目一致。

| 3.3.3/work/ 路径 | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [full-mask-cubic-upper-budget.md](https://github.com/TheorySwampland/ising-model/blob/84cedfb2533e6e1cd77379dfbbae4afabcc02dd3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-mask-cubic-upper-budget.md) | 20,201 | ac60d8c3aede45556cffbdf9bb8220de03368ec48bc4d7c3fb6b1077e912d4bd | 870dc3eb7f17766d8f3598a15075a69361208fdd |
| [review-full-mask-cubic-upper-budget.md](https://github.com/TheorySwampland/ising-model/blob/84cedfb2533e6e1cd77379dfbbae4afabcc02dd3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-full-mask-cubic-upper-budget.md) | 18,523 | ecf2810e1ab2cf1823027480e26864372a8470c3680f18155165e7e820797cda | 3c181e85e2ed3bc8946b05532dbde0df1dcf44e4 |

发表文件与其声明的旧冻结作者稿、旧冻结 review 身份并非同一对象；本记录绑定上表实际取得的发表字节。review 的 PASS 标签不代替下述复算。

## 模型、源、强度：与本批平面实验的区别

FC 的 mask 遍及 \(\mathbb Z^3\)，权重为 \(w_N(x)=e^{-|x|^2/(2N^2)}\)，并定义
\[
\lambda_N^{\rm bulk}=\sum_x w_N(x)G(x),\qquad
\pi_x=\frac{\alpha w_N(x)/\lambda_N^{\rm bulk}}
 {1+\alpha w_N(x)/\lambda_N^{\rm bulk}}.
\]
这里的 \(\lambda_N^{\rm bulk}\) **不是** OC/MC/PL 的固定平面窗口谱范数。其已用范围为
\(cN^{4/3}\le\lambda_N^{\rm bulk}\le CN^2\)，不是平面上的 \(\sqrt N\) 至 \(N\) 范围；不可替换符号后把结论直接移到平面实验。

目标 \(X=\sum_x a_x\sigma_x\) 的系数必须是确定的、非负的，并在每个固定尺度满足 \(\ell^1\) 可和性；可随 \(N\) 变化。结果为
\[
0\le\mathcal Q_{\le3}^{B}(X)-\mathcal Q_{\le1}^{B}(X)
\le C\alpha^3 EX^2,\qquad
N/\lambda_N^{\rm bulk}\le\alpha\le\alpha_0.
\]
它包括按原无限态方差归一的完整 Gaussian 磁源；不声称任意 signed source 或任意 odd \(L^2\) target 的同一方差界。完整类允许系数任意依赖全部 realized mask，重复自旋幂先以 \(\sigma_i^2=1\) 化简，三次新增特征为全部无序互异三元组。

所述区间在所有足够大的实数 \(N\) 非空，且 \(\alpha_N=N^{-1/4}\) 最终属于区间。更小的任意正强度不在 \(C\alpha^3\) 结论内。固定 \(N,\alpha\) 时，先有限目标/观测窗下取 free outer volume，再去目标 \(\ell^1\) 截断，最后去观测窗；这些步骤之后才令尺度和强度变化。所有 mask 概率始终用原无限态参数，未按有限外盒重标定。

## 本次真正独立复算的内容

1. **FC6–FC12 的 signed regression 与完整 Schur 上界。** 在 off-diagonal 行和 \(\le q<1\) 的 mask 上，\(C_B=G_B-I\)、\(R_B=(I-C_B)^{-1}\) 给
   \[
   |b|\le R_BF,\qquad F^+\le2R_BF.
   \]
   第四累积量的两个 pairing 通道相乘，按有序互异三元组求和再除六，系数确为 \(4/6=2/3\)。补入非负重复指标后得到
   \[
   \sum_S r_S^2\le\frac8{3(1-q)^2}\|C_BF_B\|^2.
   \]
   配合最高次 Schur 下界，给完整新增投影的上界；没有假定回归系数为正或原 raw Gram 一致可逆。
2. **FC13–FC15 的 exact Bernoulli 平均。** \(FF^T\preceq V_XG\) 给 \(S_F\le\kappa V_X\)，而
   \[
   E\|C_BF_B\|^2
   =\sum_k\pi_k\Big(\sum_i\pi_iC_{ki}F_i\Big)^2
   +\sum_{k,i}\pi_k\pi_i(1-\pi_i)C_{ki}^2F_i^2.
   \]
   真正的 \(\pi_i(1-\pi_i)\) 项被保留，因此预算是
   \((\kappa^3+\beta_{\rm row}\kappa)V_X\)，并非只有 \(\kappa^3V_X\)。
3. **FC17–FC18 的明确接口转换。** 在原 critical IR 与已审易感率输入下，Gaussian 内立方体给 \(\lambda^{\rm bulk}\ge c\chi_{\lfloor N\rfloor}\)；IR 给上界 \(CN^2\)。原 \(G\) 的正定性与离散 Gaussian 非负 Fourier 变换给 \((G*w)(z)\le(G*w)(0)\)。三维平方 IR 在距离 \(N\) 内求和、外侧以 \(CN^{-2}W\) 控制，给统一 bubble 预算 \(CN\)。相应 Schur 转换为 \(\kappa\le\alpha\)、\(\beta_{\rm row}\le C\alpha N/\lambda^{\rm bulk}\)。
4. **FC19–FC23 的没有 forced sites 的 bad-mask 预算。** 局部至少两个其他邻点的事件按 root-neighbor-neighbor 三元组计数，前因子为 \(m=\sum\pi\)，不是 \(m+3\)。far sum 与 root bit 独立，其指数矩给 \(m e^{-cR}\)，\(R=\lceil N^{1/12}\rceil\)。所得四项为
   \[
   CV_X\left[\alpha^3+\alpha^2N/\lambda
   +\alpha^3WR^6/\lambda^3+\alpha W\lambda^{-1}e^{-cR}\right].
   \]
   \(\alpha\ge N/\lambda\) 恰好吸收第二项；其余除以 \(\alpha^3\) 后分别为 \(O(N^{-1/2})\) 和 \(O(N^3e^{-cN^{1/12}})\)。幂次及统一阈值均相符。
5. **完整类和极限。** \(\Delta_B\le V_X\) 对坏 mask 也成立。固定尺度 \(\sum\pi_x<\infty\)，完整 realized mask 几乎处处有限，增长观测窗最终包含它的全部点；故可用 \(V_X\) 主控传递完整投影，无需 optimizer 系数矩界。目标截断的 \(L^2\) 尾由其确定 \(\ell^1\) 尾控制，所有 passage 均保持原源归一化。

未发现新上界演算中的错误。上述为限定范围的输入与演算核对，不冒充所有引用链的新全文审查。

## 保留而未新认证的历史前提

FC2 的 labelled current 输入与 FC3 的 TC Schur 下界使用的 blobs 与本分支先前 OC 审查相同；其原先审查范围保留，本次未重新抓取其他文件。原 critical IR、易感率下界及原自由态结构也是已有输入，本次未再打开一级论文。BG/CG/CM、作者 scratch FR 及他们的 reviews 未在本次追加抓取：已印在 FC 中的 finite algebra 与 good-event 推导如上独立复算；尤其 **FC25 的标量相对下界及 Binder-rate 依赖，仅保留为有归属接口，没有重新认证 CG/CM 全链**。

## 对发表结论与下一程的含义

FC1 是原完整 mask 的上界，不是
\[
\alpha^{-3}\big[
(\mathcal Q_{\le3}^{B}-\mathcal Q_{\le1}^{B})
-(\mathcal Q_{\le3}^{G}-\mathcal Q_{\le1}^{G})\big]\to0
\]
这样的完整最优比较，也未识别 Bernoulli 完整三次系数等于某个 Gaussian tensor norm。即使两边各有 \(O(\alpha^3)\) 上界，也只给同阶控制，不能消除归一化差。它也没有给 \(C\alpha^3B_N^2\) 的相对上界、任意强度结论、degree \(>3\) 尾、完整非线性 posterior 的同阶上界或原非高斯振幅。

后续可复用其 deterministic good-mask signed-response/Schur 引理及 exact Bernoulli row-square 平均；但转到本批平面实验仍需重新核相应 mask 几何、bad-event 和归一化比较。它避免了从小 deletion loss 推断完整多项式最优接近的错误桥梁，值得在下一批作为新输入认真采用。此次仅作发表回执接续，不等待该路线闭合，不更改冻结稿或源索引，无 checker 重跑、无论坛操作。
