# 欧氏复外场 tube 的完整非作者数学审查

2026-10-09 UTC。Ising 3.3.5，development 34，完整独审一票。审查者：/root/complex_strip_review。作者为 /root 与 /root/scale_review24；审查者未参与本稿构造，也未修改冻结正文、作者来源记录或作者 freeze。本票与已经完成的 CS32、重复切片 SL33 两张票分别计数。原始三维临界 Ising 非高斯共形全标度极限问题仍为 **OPEN**。

**结论：PASS，限于冻结稿明确陈述的有限图解析结论。** 已完整读取并审查 ET1–ET20、所有未编号证明、两个限制例子、实际输出公式与结论范围。没有发现需要修订正文的实质证明缺口。通过的内容是欧氏虚部无零点 tube、复 covariance 的算子界及源方向 cumulant 界；没有通过任何无限观测张量平方预算、相对于原零场预算的统一支付式或原尺度极限定理。

本票的规范主稿链接为 [Euclidean tube main](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/euclidean-tube-source-bounds.md)，建议规范审查路径为 work/review-euclidean-tube-source-bounds.md。development 34 不等于自然发表批次 34；作者 freeze 明确排除自然批次 30，目前没有给本稿分配新的自然发表批次。

## 1. 精确冻结对象与读取边界

以下三个完整原始对象是本票的唯一稿件身份。每个对象均重新核对 UTF-8 字节数、LF、SHA256、Git blob 与 CR；CR 均为零。

| 对象 | 字节 / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| batch34-euclidean-tube-audit.md | 12869 / 199 | 04621feceb2c5276884ff7673070b58ecd3719d3a6c74dcf8769780b5a96d648 | d4b62f5ddb37f05ceff284345ccad40131c8105c |
| batch34-euclidean-tube-audit.source.json | 13248 / 273 | 6ea6daf81b673ceb90064901c490637ae0a2a19062ef89811ce5c0eb06f40d42 | f168bec2def8edd70ec4a9af6f8bdba6b9cacf68 |
| batch34-euclidean-tube-freeze.json | 8157 / 175 | 872011cae680c986f50cd462cc099f2b7a58aaccb14169bfabf91a156068a628 | 166d4fe707328bd87817f61713ee3f284f7741d0 |

主稿 1–199、作者 source 1–273、freeze 1–175 均完整读取，无截断部分冒充全文。freeze 绑定的十四个本地记录，以及另行绑定的 source 和 freeze，共十六个不同对象全部核对；十四条既有身份与 source 身份均一致。source 描述 05:44 尚未 freeze 的早期状态，05:57 freeze 冻结相同字节，属于明确记录的时间顺序。

本轮 fresh 数学读取 own CS 1–316，覆盖本稿实际使用的有限模型、真实实验、全部复分子/Cauchy 证明及 CS25 的场坐标消去。CS 完整 376 LF 的前次独审仍是此前的一票，不把本次部分重读登记为另一张 CS 全文独审。CS 的精确输入为 22708 B / 376 LF，SHA256 af6be114f0b5f1fb2401c7fe914737f3223253f4d3378cf1e45062612b54424b，blob ff136a0a577de9481053fc67fe3b29cbef1c0608。

另 fresh 读取 UC 1–108、旧 SL 1–115、CM 1–115、FD 218–247、RC 1–116、PM 293–316，并独立重构其中本稿采用的 covariance-block、正 subeigenvector 和 weighted Schur 步骤。六个完整原始文件都在 immutable commit 0e618aac9bc9d9567b46f627d9ea60d309b55c55 freshly fetch，与上述本地对象全文字节一致；全文字节比对不算全文数学审查。

**旧 SL 明确指 [spectral-component-mass-law.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/spectral-component-mass-law.md)，blob 3a8fa049793897350c4c9f2b9411784ffc50a7d3。它不是 development 33 的 original-repeated-slice-response.md。** 本票只核对旧 SL §3 的 source/Schur 用法，未采用其谱质量极限定理，也没有新增一张旧 SL、UC、CM、FD、RC 或 PM 的全文审查票。

## 2. 外部原始定理：采用范围正确

本轮直接重新打开 Ding–Song–Sun 的 [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)，读取版本头 24–42、有限图设置与 Theorem 1.1/Corollary 1.3/Remarks 1.2、1.4 所在 42–84，以及 263–267 的短微分推导。版本头为 28 March 2022；HTML 动态日期未作版本日期。

该 Corollary 1.3 对有限铁磁 pair-Ising 图、任意非均匀实场给
\[
 \operatorname{Cov}_r(\sigma_x,\sigma_i)\le G_{xi}.
\]
将 Theorem 1.1 的非负扰动取为单点 \(a\delta_i\)，除以 \(2a\) 再令 \(a\downarrow0\)，正好得到该 covariance 比较。稿件只需有限实场，属于其陈述范围；不需要树图、非负基场或小场。没有采用混号场射线上的单调性。完整 induction proof 及整篇文章未重新审查；此处按准确范围采用已发表定理。

实 covariance 非负另由下述正 replica 分子在实场直接推出，因此 ET 的下界不依赖把上面的比较反向使用。该定理只给逐项比较；稿件也没有声称 \(\operatorname{Cov}_r(s)\preceq A\)。

## 3. ET1–ET5：坐标、实 covariance 与无零点区域

零场有限自由 Ising law 具有全局 spin-flip 对称性，所以 \(E_0s=0\)、\(A=D G_I D=\operatorname{Cov}_0(s)\)，并且 \(A_{ii}=q_i\)。\(A\) 是实对称非负定矩阵，逐项非负。\(I\) 保留全图的观测边缘分布；没有换成 \(I\) 上的自由边界模型。

物理复场是 \(h+D\theta\)。若 \(b=\operatorname{Im}\theta\) 且 \(r=h+D\operatorname{Re}\theta\)，则虚部是 \(Db\)，特征函数的随机变量恰为 \(S=b\cdot s\)。因此这里的欧氏范数施加在标准化参数 \(\theta\) 上；没有漏掉或重复乘上 \(\sqrt q\)。

对实 \(b\)，逐项 covariance 比较给
\[
 b^TC_rb\le |b|^TC_r|b|\le |b|^TA|b|
 \le\rho\|b\|_2^2.
\]
加上 \(C_r\succeq0\)，这证明 ET3 的 \(0\preceq C_r\preceq\rho I\)。这一步合法地先取绝对值再用算子范数，不从逐项次序推出错误的 \(C_r\preceq A\)。

有限配分函数之比为 \(E_r e^{iS}\)。乘以单位模常数 \(e^{-iE_rS}\) 不改模长，而
\[
 |E_r e^{i(S-E_rS)}|
 \ge E_r\cos(S-E_rS)
 \ge1-\tfrac12\operatorname{Var}_rS
 \ge1-\tfrac12\rho\|b\|_2^2.
\]
这完整证明 ET4。居中的相位只用于逐点模界；证明不要求它作为 \(\theta\) 的函数解析。

故 \(\rho>0\) 时 \(\rho\|\operatorname{Im}\theta\|_2^2<2\) 无零点；内层闭 tube \(\sqrt\rho\|\operatorname{Im}\theta\|_2\le1\) 的相对分母至少为 \(1/2\)。实部可以任意大。闭 Cauchy 轮廓的像是有限维紧集，并包含在具有严格余量的开无零点区域内；其附近配分函数不为零，所用 covariance quotient 确实解析。这不是在零点边界上形式使用 Cauchy。

## 4. ET6–ET8：正分子与复双线性范数

为避免与对角矩阵 \(D\) 混淆，在本节把两副本的 disagreement set 记为 \(\Gamma\)。由
\[
 N_{xi}(z)=\tfrac12\sum_{\sigma,\tau}
   (\sigma_x-\tau_x)(\sigma_i-\tau_i)W_z(\sigma)W_z(\tau)
\]
出发，设 \(t=(\sigma-\tau)/2\)、\(\eta=(\sigma+\tau)/2\)。在 \(\Gamma\) 上只有 \(t\) 非零，在 \(\Gamma^c\) 上只有 \(\eta\) 非零；这与有序副本对一一对应，没有额外的二倍数目。

同域边产生 \(2Jtt\) 或 \(2J\eta\eta\)，跨越 \(\Gamma,\Gamma^c\) 的边恰好抵消，外场仅留下 \(2z\eta\)。前面的差乘积给 \(2t_xt_i\)。因此包括 \(x=i\) 在内，
\[
 N_{xi}(z)=2\sum_{\Gamma\supset\{x,i\}}
             K_\Gamma(x,i)Z_{\Gamma^c}(2J,2z).
\]
零场 doubled-coupling 高温展开中，\(K_\Gamma\) 的每一项系数非负，边集奇度条件为 \(\{x\}\triangle\{i\}\)；重合时是空奇度集合。这验证系数、跨边、重合指标和正性来源。

对任意虚部，有限 partition sum 的三角不等式给
\[
 |Z_{\Gamma^c}(2J,2z)|\le
 Z_{\Gamma^c}(2J,2\operatorname{Re}z).
\]
先求和得到 \(|N_{xi}(z)|\le N_{xi}(\operatorname{Re}z)\)，再用无零点界相除。这一分子不等式本身无 strip 或 tube 前提；没有假定 complex covariance 非负。实场分子非负则同时证明实 covariance 的非负性。

解析 covariance 的分母是 \(Z(z)^2\)，取模后为 \(|Z(z)|^2\)。ET5 的 \(1/2\) 相对分母恰好产生系数 \(4\)，得到 \(|\operatorname{Cov}_z(s_i,s_j)|\le4A_{ij}\)。对任意复 \(u,v\)，
\[
 |v^T\operatorname{Cov}_z(s)u|
 \le4|v|^TA|u|
 \le4\rho\|v\|_2\|u\|_2.
\]
最后一步对两个可能不同的向量使用通常算子范数 Cauchy–Schwarz。复双线性上确界通过把测试向量换为共轭，与通常复矩阵算子范数相同；covariance 的定义没有因此变为带共轭的 covariance。

对确定的 \(0\le a\le w\)，逐项 smear 给
\[
 |\operatorname{Cov}_z(X_a,s_i)|
 \le4\sqrt{q_i}\sum_x a_xG_{xi}\le4f_i.
\]
求绝对平方和即可得 \(\|g_a(\theta)\|_2\le4\|f\|_2\)。这是对原 \(w,F,f\) 的界，不以 posterior variance 或 \(a\) 的新归一化替代 \(V_w\)。零 source 或 \(f=0\) 的情况也保持零解释。

## 5. ET9–ET11：多方向 Cauchy、重复指标与常数

对实基点 \(\theta_0\)、非零复方向 \(d_1,\ldots,d_r\)，取独立辅助变量半径
\[
 R_\ell=(r\sqrt\rho\|d_\ell\|_2)^{-1}.
\]
由于 \(\|\operatorname{Im}(\zeta d)\|_2\le|\zeta|\|d\|_2\)，整个乘积闭盘的像都在内层 tube。辅助变量每个只微分一次，Cauchy 系数是 \(\prod_\ell R_\ell^{-1}\)，其 multi-index factorial 为一。

把 ET7 的标量函数逐个积分，得到 ET9 的
\[
 4\rho\prod_{\ell=1}^r R_\ell^{-1}
 =4r^r\rho^{1+r/2}\prod_\ell\|d_\ell\|_2.
\]
把 ET8 的向量对任意复单位 \(u\) 取双线性测试，再同样积分，得到 ET10 的 \(4r^r\rho^{r/2}\|f\|_2\)。复向量对偶上确界精确还原 \(\ell^2\) 范数，故向量 Fréchet 导数形式不产生额外 \(\sqrt{|I|}\) 因子。

有限 Ising 的外场微分插入对应的 \(d_\ell\cdot s\)，所以积分得到的是所写的 cumulant。方向重合、线性相关或同一物理标签重复出现，都不改变独立辅助变量的 factorial。若全部是同一方向，改用一个半径 \(1/(\sqrt\rho\|d\|_2)\) 的变量并取 \(r\) 次导数，确实得到 \(r!\) 代替 \(r^r\)。

对 sourced 界分别取 \(r=2,3\)，系数为 \(4\cdot2^2=16\) 与 \(4\cdot3^3=108\)，\(\rho\) 次数分别为 \(1\) 与 \(3/2\)。这证明 ET11 对三个、四个单位 observer 方向的 injective norm。物理基场 \(h\) 可在观测集外非零，所有实基场均受同一零场 \(A\) 控制。

若某一方向为零，multilinearity 直接给零。若 \(\rho=0\)，由 \(A_{ii}=q_i\) 知所有 rates 为零，因此 \(D=s=f=0\)，配分函数恒为 \(Z(h)>0\)，所有 observer cumulant 为零。该分支先处理，不代入含 \(1/\sqrt\rho\) 的半径。

## 6. ET12–ET14：源适配、有效坐标与原 law

适配假设 \(q_iF_i\le w_i\) 与 \(F_i\ge0\) 直接给
\[
 \|f\|_2^2=\sum_{i\in I}q_iF_i^2
 \le\sum_{i\in I}w_iF_i
 \le\sum_{x\in\mathcal V}w_xF_x=V_w.
\]
最后一步保留全图原 source。无需另假设 \(\rho\le1\) 才能证明 ET12。一般情况下，实向量 \(u\) 的 covariance Cauchy–Schwarz 给
\[
 |u^Tf|^2\le V_w\,u^TAu\le V_w\rho\|u\|_2^2;
\]
再对单位 \(u\) 取上确界即得未适配时的 \(\|f\|_2^2\le\rho V_w\)。这重构了 UC8 的实际用法。

在 \(I_*=\{q_i>0,F_i>0\}\) 上 \(f_i>0\)，逐项正性与适配给 \(A_*f\le f\)，正是 ET13。ET14 的 Schur 试向量取实 \(x\) 已足以求实对称矩阵范数；将
\[
 2|x_ix_j|\le x_i^2f_j/f_i+x_j^2f_i/f_j
\]
乘以 \(A_{ij}\)，对有序 \(i,j\) 求和，并用对称性合并两项，即得
\[
 |x|^TA_*|x|\le
 \sum_i x_i^2(A_*f)_i/f_i\le\|x\|_2^2.
\]
所有被除的 \(f_i\) 均严格正，故 \(\rho_*\le1\)。对复向量的同一结论使用绝对平方，或者由实对称谱定理直接延伸。

稿件明确只对 \(I_*\) 得到这个结果。对于 \(F_i=0\) 的正 rate，适配并不限制其大小，也不能据此宣称全 \(I\) 的 \(\rho\le1\)。CS19 使带这种 observer 标签的源第四 tensor 分量为零；CS20–25 还给
\[
 \partial_{h_\ell}\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)=0
 \quad(F_\ell=0)
\]
于每个实场。沿单一实坐标积分，说明该 tensor 作为场的函数不依赖这些坐标。这里消去的是函数的自变量，保留同一原自旋与噪声 law，没有替换观测实验或另取独立先验。

因此，对有效坐标重新应用 ET1–ET11，其他物理场坐标仍可作为任意实基场保留。内层欧氏 tube 半径至少一，两个 sourced injective 界至多 \(16\sqrt{V_w}\)、\(108\sqrt{V_w}\)。这不需要额外的 complex-field 观测删除定理。若 \(I_*=\varnothing\)，源 tensor 全零，直接采用空坐标空间，不在空集 Schur 向量上做除法。

本节所用 algebra 已存在于 UC8–9、PM17、CM4/CM10；原 Gaussian rate 的 Schur 用法存在于旧 SL §3、FD23，适配关系在 RC5/RC10 中已有。所读精确区间支持这些归属。本票不通过这些文件的其余谱律、容量或无限记录结论作为 ET 的隐藏前提。

## 7. ET15：解析算子界不能自动控制全部系数平方

对 \(P_n(z)=\sum_jz_j^2\)，有 \(|P_n(z)|\le\sum_j|z_j|^2\le1\) 于复欧氏单位球，且 Hessian 是 \(2I\)。其双线性算子范数为 \(2\)，Hilbert–Schmidt 范数为 \(2\sqrt n\)；坐标单位向量给算子范数下界，全部 \(n\) 个对角系数给 HS 范数。

对 \(H_n(z)=(z_j^2)_j\)，
\[
 \|H_n(z)\|_2^2=\sum_j|z_j|^4\le\|z\|_2^4,\qquad
 D^2H_n[d,e]=(2d_je_j)_j.
\]
后者的算子范数为 \(2\)，其系数 tensor 仅在输出和两个输入标签全相同时等于 \(2\)，故 HS 范数仍为 \(2\sqrt n\)。\(H_n\) 确是 holomorphic cubic potential 的梯度，重复标签未被移除。

这两例足以否定通用的维数无关解析算子范数到 HS 范数转换。它们不是 Ising tensor 的反例，也不排除利用额外 entrywise replica 结构得到更强结果。稿件保持了这一限制，未把一般解析例子偷换成原模型的不存在定理。

## 8. ET16–ET17：两自旋支付反例的准确结论

两独立零场自旋具有 \(G=I\)。取 \(w=(\epsilon^2,1)\)、\(q=(1,\epsilon)\)、\(0<\epsilon\le1\)，则 \(F=w\)，两坐标分别满足 \(q_iF_i\le w_i\)，且 \(\rho=1\)、\(\|f\|_2^2=\epsilon^4+\epsilon\)。

独立性使 mixed-coordinate joint cumulant 为零；零场单自旋第四 cumulant 为 \(-2\)。原有序三指标和只剩 \(i=j=k\)，从而
\[
 \mathcal T_q(0;w)=4\sum_iq_i^3w_i^2
 =4(\epsilon^4+\epsilon^3).
\]
所以 \(\rho^2\|f\|_2^2/\mathcal T_q(0;w)\sim(4\epsilon^2)^{-1}\to\infty\)。两者对每个 \(\epsilon>0\) 都有正分母，未用零预算作除法。这仅否定所写标量支付式的统一常数。

另一方面，实场单自旋均值 \(m\) 给 \(\kappa_4=-2(1-m^2)(1-3m^2)\)。令 \(x=m^2\in[0,1]\)，多项式 \(1-4x+3x^2\) 的最大值为 \(1\)、最小值为 \(-1/3\)，故其绝对值不超过一，得到 ET17 的绝对界 \(2\)。

实场下两自旋仍独立。因此对每一个确定场和每一个 \(0\le a\le w\)，
\[
 \mathcal T_q(h;a)=
 \sum_iq_i^3a_i^2\kappa_{4,h_i}(\sigma_i)^2
 \le4\sum_iq_i^3w_i^2=\mathcal T_q(0;w).
\]
先有逐场不等式，才能对原实际输出求期望。故该例本身满足相对 tensor 预算，不能用它否定所追求的原实际 \(Q_4/T_0\) 控制；稿件没有这样使用。

## 9. ET18–ET20：实际 Gaussian 参数与位移界

本节沿用 CS 的原零场先验和独立标准 Gaussian 噪声。观测为 \(Y_i=\sqrt u\,s_i+Z_i\)。Gaussian likelihood 中的 \(-u\sum_is_i^2/2=-u\sum_iq_i/2\) 与自旋无关；其线性场是
\[
 D\sqrt u\,Y=D(us+\sqrt u\,Z)
 =u q\,\sigma+\sqrt{uq}\,Z.
\]
这验证 ET18 的 \(h(u)=D\theta(u)\)，而不是把 \(\theta(u)\) 本身当成物理场。前面任意实基场的解析定理也适用；ET18 的精确实验式取原零场先验。

每个实际 \(\theta(u)\) 均为实向量，故始终在虚部 tube 内。样本 norm 大不导致离开 tube。因为 \(Z\) 与原自旋独立且中心化、\(E\|Z\|_2^2=n\)、\(\|s\|_2^2=\sum_iq_i=\operatorname{tr}A\)，
\[
 E\|\theta(u)\|_2^2=un+u^2\operatorname{tr}A.
\]
该计算不要求不同自旋独立。零 rates 若保留在 \(I\)，对应的纯噪声参数仍计入 \(un\)，公式依然精确但物理位移界可能不最优。若只用 \(I_*\)，所有向量、trace 与 \(n\) 同步限制，结合前节函数独立性即可在同一个实验上使用。

在每个实参数上，\(K_a(\theta)=\kappa_{4,D\theta}(X_a,s,s,s)\) 对方向 \(d\) 的导数是第五 cumulant 插入 \(d\cdot s\)。ET11 给统一的 tensor-valued derivative 算子界
\[
 \|DK_a(\theta)[d]\|_{\mathrm{inj}}
 \le108\rho^{3/2}\|f\|_2\|d\|_2.
\]
沿实线段积分，先逐样本得到 Lipschitz 界，再在同一 spin-plus-noise 空间取 \(L^2\) 范数，精确给出 ET20。这里没有互换未经控制的无限 tensor 和、没有使用另一 Gaussian law，也没有把 injective norm 当成 HS norm。

\(u=0\) 时两边皆零；\(\rho=0\) 时源 observer tensor 已在前面直接归零；\(V_w=0\) 时有限零场的 \(V_w\ge\sum_xw_x^2\) 迫使 \(w=a=0\)。全文没有需要除以 \(V_w\) 或原零场 tensor 预算的 theorem 步骤。所有退化分支均无需额外正性假设。

## 10. 结论范围、未采用的邻近材料与总覆盖

ET 的成果可在有限模型中对任意实基点重复应用。它没有证明有限观测 exhaustion 的 HS 平方总和界，也没有把 \(\rho\)、\(\|f\|\) 对原 \(\mathcal T_q(0;w)\) 的支付补齐。实际参数总在 tube，与直接位移估计仍含 \(un+u^2\operatorname{tr}A\) 完全相容。围绕原点使用某个复球的 Taylor 证书仍需控制该证书的位移范围；实部无界的 tube 不是无穷 Taylor 收敛半径的证明。

稿末的 geometric/directional sharpening 在本票中仅指新增欧氏虚部和方向/算子控制。它不表示所有 rates 下新 tube 包含旧物理 \(\ell^1\) strip，也不表示新常数逐点压倒旧界；正文没有陈述这种集合包含定理。本票不增加这一更强解读。

peer339 PR/EF、peer336 特定 allocation mixture 及其历史比较文件，本轮只核对作者 freeze 所绑定的精确身份；未重新完整读其数学正文，也未把窄关键词导航作为独审。它们不是 ET1–20 的数学前提，相关新颖性排查仅为作者准确限定的历史说明。本票不做仓库外或仓库内全部工作的优先权断言。

| 已审范围 | 结论 |
| --- | --- |
| ET1–ET5 与未编号 covariance/tube 步骤 | PASS：物理坐标正确，逐项到 \(\rho I\) 合法，居中特征函数给严格无零点余量。 |
| ET6–ET8 与完整分子/复范数步骤 | PASS：正 replica 系数、跨边抵消、重合标签、先分子后分母与无共轭定义均正确。 |
| ET9–ET11 与重复方向、零方向、\(\rho=0\) | PASS：独立辅助 Cauchy、\(r^r\)/\(r!\)、16/108 与向量对偶均正确。 |
| ET12–ET14 与有效坐标及来源归属 | PASS：原 source norm、正 subeigenvector、Schur 限定与同一原 law 的函数消去成立。 |
| ET15–ET17 与两个未编号限制论证 | PASS：一般解析 HS 障碍和特定 scalar-payment 反例各在准确范围内。 |
| ET18–ET20 与实际输出、Taylor 及退化说明 | PASS：实际实参数、精确二阶矩和 injective 位移界成立，未支付原完整 HS 预算。 |
| 全文前言、结论与研究作用域 | PASS：有限解析增量；原三维目标仍 OPEN，未新增尺度极限定理或全局优先权断言。 |

本票通过冻结的完整 ET 主稿，计 **一张完整非作者独审票**。没有执行数学程序、枚举、模拟、符号计算、求积或旧 checker；仅使用解析推导以及文件字节、LF、SHA256、Git blob、JSON 等元数据核对。仅新建本审查及其 companion source 两个 scratch 文件，未修改任何作者冻结稿、既有审查、canonical、其他 unit、仓库或远端文件。
