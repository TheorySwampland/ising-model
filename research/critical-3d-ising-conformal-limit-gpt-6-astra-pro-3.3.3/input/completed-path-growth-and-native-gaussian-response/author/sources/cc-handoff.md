# 组件接触研究交接：实际奇偶边、半耦合条件律及单 current 有限性

Unit：Ising 3.3.9；批次：14；作者：component_contact；日期：2026-10-12 UTC。当前数学 intake 为 `e7ac6a699f3cf6bf3d5c5ded392327cae8baad10`，本 unit 已发表基线为 `58345c9f1b9f4d0b1bf0fc713d33808713947726`（251 个文件）。完整原题仍 **OPEN**。本交接与新稿等待 root 的完整指定非作者审查；作者没有给自己签发独立审票。

## 1. 冻结对象与研究结果

唯一新数学主稿：[work/component-contact.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md)，36,005 Bytes / 489 LF。

- SHA-256：`fb3ab65f9f1097b81bcaa119c3855dd97d26b8256edffd2f1c1fe983e7fc2338`。
- Git blob：`346c3ea2404ebf954a6e28aac260766700c41dd2`。
- 作者已完整逐段回读 LF 1–489；回读后只在两处补出均匀正分母 \(\prod_{e\in P}\tanh J_e\) 和单源组件的阈值二/三等价，均已核对。更早草稿不作为审查目标。

结果分为四项，彼此不能混为一个非高斯结论。

1. **与小场分母无关的实际微观尺度。** 对原物理整数 current，正偶数边集合 \(E_{\rm ev}\) 被独立 Bernoulli\((1-\operatorname{sech}J_e)\) 支配；给定完整奇边集合 \(O\) 时更有精确独立表示 \(E_{\rm ev}=\xi\setminus O\)。在原未删 \(\beta_c\) 最近邻格点上，\(p_e<1/30\)，根偶组件期望大小至多 \(31/25\)，长度 \(r\) 偶边简单路径概率至多 \((6/5)6^{-r}\)。这不是仅对低耦合删边图的结论。
2. **给定实际完整正支持的半耦合条件律。** 写 \(F=\{n>0\}\)、\(D=\partial F\)、物理源 \(B\)，则给定 \(F\) 的偶边 \(\delta\) 权重为
   \[
   \frac{\prod_{e\in\delta}\tanh(J_e/2)\,
          u^{(D\triangle B)\triangle\partial\delta}}
        {W_{D\triangle B}(F,u)},\qquad u=\tanh b.
   \]
   分母 \(W_{D\triangle B}\) 明确保留；它是原场 \(b\)、半耦合 \(J/2\) 模型中的实际有源分母，通常不是 vacuum。
3. **正接触充分几何与其真实阻断。** 原根组件中根调整奇度数集 \(\Theta_C=(D\cap C)\triangle\{x\}\) 的三个相互隔离的奇基数组，借助偶组件局部性产生三个真正 ghost 奇点。误差有无条件 \(O(N^{-2})\) 的对数尺度版本及给定支持的原场版本。相反，若 \(|\Theta_C|=1\)，额外奇点概率至多 \(2\sum_Cb_z^2\)，不论组件多长或含多少圈。
4. **实际单 current 的完整组件有限性。** 在规定的三维临界状态，每个固定非负 \(\ell^1\) 场和有限可容许物理源的完整物理 current，所有组件几乎必然有限。证明包含有限 current+Bernoulli 到 FK 的完整展开、有限奇偶翻转的可积密度、可数全部 ghost 计数记录混合及实际无限律识别。没有推广到 double-current 联合支持或非可求和恒场。

后面仍缺的是 **实际 \(F\) 的分离奇缺陷几何出现频率**。长组件逃逸、有限组件奇偶、点源稀疏或不带原权根的条件概率，都没有支付它。

## 2. 可直接采用的量化合同与精确范围

### 2.1 三种条件/根权必须区分

CC3–CC6 是给定 \(O\) 的条件独立偶数计数；源权 \(u^{\partial O\triangle B}\) 只依赖 \(O\)。因此结论可承受任何关于 \(O\) 及根的额外偏置，包括真正的 vacuum odd-incidence Palm，以及按实际 \(b_xm_b(x)\) 选择根的单源 response mixture。可以允许 \(b_z=0\)，但始终要求所用源的分母为正。

CC7–CC9 是给定**完整正支持 \(F\)** 的另一个条件律。它涉及 \(\Theta=D(F)\triangle B\) 这个通常非空、可能很大的源。主稿没有把它换成无源 Dobrushin 模型，也没有声称独立支配在给定 \(F\) 后仍成立。CC18 的单边例子给出精确反例：真空源、\(u\to0\) 时，在已知该边正的条件下它为偶边的概率趋于一。

对完整物理支持的真实根组件使用所有正奇边和正偶边。偶组件尺度控制不会把这个完整组件改成奇边组件。

### 2.2 原尺度不变的误差与场窗口

对非零非负实 Schwartz 源 \(w_N(z)=f(z/N)\)，始终使用原无限临界态
\[
V_N=E_{\mu_c}\Big(\sum_z w_N(z)\sigma_z\Big)^2,\qquad
b_{N,t}=t w_N/\sqrt{V_N}.
\]
已审 OSR 合同给 \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\)、\(\chi_n\to\infty\)、\(\chi_n\le Cn^2\)，故 \(q_{N,t}=\sum_zb_{N,t}(z)^2\le C_ft^2/\chi_{\lceil N\rceil}\)。

CC22：对确定性 \(O(N)\) 窗口 \(W_N\)，令 \(r_N=\lceil5\log N/\log6\rceil\)，则
\[
\mathbb P(|A_x\cap C_x|\ge3)
\ge \mathbb P(\mathcal G_{3,r_N,W_N})-C_fN^{-2}.
\]
这个加法误差对所有 \(t>0\) 无小场分母损失；对于有限子图保持原 \(V_N\)，也不需 intact core 或 retained-variance floor。无限律版本先在固定 \(N,t\) 构造，之后使用同一常数；没有移动参数热力学交换。

CC23、CC26–CC27：在 \(f\) 的正内部 patch，固定任意 \(\alpha\ge0\)，对全部 \(t\ge N^{-\alpha}\)，取
\[
\widehat r_N=
\Big\lceil(10+2\alpha)\log N/\log(80/51)\Big\rceil.
\]
在几何事件 \(\mathcal G_{3,\widehat r_N,W_N}\) 上，给定 \(F\) 的真实三奇点概率至少 \(1-C_fN^{-2}\)。证明实际保留
\[
\mathbb P(\gamma\subset E_{\rm ev}\mid F)
\le\frac{\prod_{\gamma}\tanh(J_e/2)}{u_zu_y},
\]
由有源 GKS 比值逐项支付两个端点。正 patch 中 \(u_z\ge c_fN^{-5/2-\alpha}\) 来自原 \(V_N\le C_fN^5\)。这里没有上端 \(t\) 限制；小于全部指定幂下端的场只用前一无条件合同。给定 \((F,x)\) 的真实 response-root 合同成立；没有对额外 odd-incidence 条件再宣称 CC23。

CC32–CC33：在 \(|\Theta_{C_x}|=1\) 上，
\[
\mathbb P(|A_x\cap C_x|\ge3\mid F)
\le2\sum_{C_x}b_z^2,\qquad
\mathbb P(|A_x\cap C_x|\ge3,\ |\Theta_{C_x}|=1)
\le C_ft^2/\chi_{\lceil N\rceil}.
\]
因此对 \(0<t\le T_N,\ T_N^2=o(\chi_{\lceil N\rceil})\) 的整个原窗口，该贡献趋零。证明是半耦合模型的 summable path covariance、GHS 及有精确 \(L_Cm_z\) 分母的单 ghost occurrence 概率，不需要原模型磁化下界。长路径、Eulerian 组件、仅有两个奇度点且根为其一的任意带圈组件都属这一阻断类；没有证明这些类在真实律中常见。

### 2.3 几何与有限性接口

\(\mathcal G_{k,r,W}\) 要求存在有限奇基数集合 \(T_i\subset\Theta\cap C_x\cap W\)，且每个 \(T_i\) 与同组件其余 \(\Theta\) 距离大于 \(2r\)。见证可由有限 \(W\) 上预定次序选择，依赖支持和根，不偷用目标 ghost 奇点。控制偶组件后，\(T_i\) 的完整偶组件闭包互不相交，每个闭包通过局部度数和必须带奇数个实际 \(A_B\) 点。vacuum 版本取 \(k=4\)，单源版本取 \(k=3\)。

CC39 的完整单 current 有限性又给单源根组件 \(|A_x\cap C_x|\) 为奇数，故 \(\ge2\) 与 \(\ge3\) 事件几乎处处等同。这个加强只在有限性证明支付后使用，旧 OSR 没有被追写成已经支付这一步。

## 3. 指定审查应重点核对的无限律步骤

请完整审主稿及交接；下面是值得单独追踪的证明接缝，不替代全文审查。

1. **有限 FK 规范。** 无源 current 加独立 Bernoulli\((1-e^{-J_e})\) 的完整正支持并集，边参数为 FK \(1-e^{-2J_e},q=2\)。逐边 spin average 得 \(2^{k(\omega)}\prod_{\omega}(e^{2J_e}-1)\)。原 current 的正偶边没有丢掉。这是 Lupu–Werner 的已知恒等式；主稿独立写全是为锁定规范和传递。
2. **临界边界输入的使用范围。** 只采用已经审过的 \(m^+(\beta_c)=0\)。wired FK 到边界概率等于 plus-box 磁化，free FK 由 wired 支配，先固定半径再增大，推出没有无限 free FK 组件。没有采用磁化速率或外加低温假设。
3. **有限源改边密度的无界部分。** 选择有限 \(P\) 满足 \(\partial P=S\)，逐边 \(2k\leftrightarrow2k+1\)。权比偶时 \(J/(n+1)\)、奇时 \(n/J\)。不能仅靠有限维弱收敛通过这个密度；CC37 的固定边指数矩给统一可积，且 \(G_H(S)\ge\prod_{P}\tanh J>0\)。随后有限坐标重权加有限改边只会合并有限个原有限组件。
4. **全部 ghost 记录混合。** 对固定 \(\ell^1\) 场，按所有有限总计数 \(k\)（不只是 odd set）分解；每项物理源 \(A(k)\triangle B\) 必须偶。全部权由 \(e^{\|b\|_1}\) 控制，远处出现 ghost 的未归一化尾至多 \(e^{\|b\|_1}\sum_{z\notin L}b_z\)，大总计数尾由指数级数支付。固定正 \(\mathcal Z_B(b)\) 支付分母。这个可数混合与实际 OSR finite-edge law 相同，未引入替代 current。
5. **条件组件律的无限传递。** 固定有限 \(C\)、完整内部正支持和零 cut currents，与外部 cylinder 测试相乘时权因子分开；有限体积恒等式逐项通过，monotone class 扩展至完整外部支持。CC39 保证根组件属于可数个有限情形。这样可以在真正的无限根组件上用 CC7、CC32；不需要完整物理边集合的 TV 收敛。
6. **避免超范围。** CC39 对每个固定源成立并允许 countable root mixture / 有限 odd-incidence 偏置；不声称 double-current 并集有限，不声称非零恒场全空间有限，不声称组件直径统一有界。与 OSR 的增长尺度逃逸并不冲突。

## 4. 作者实际阅读与采用的冻结对象

作者完整读当前远端 AGENTS：固定 intake 下 blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`，817 Bytes / 30 LF；**没有读 AGENTS2**。Python 全部使用 uv。以下文件身份由当前本地原样字节计算；LF 指实际读取范围，不以搜索输出冒充全读。

| 对象 | Bytes / 全文 LF | 实际读取 | Git blob |
|---|---:|---|---|
| ENTRY.md | 5,905 / 67 | 全文 | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 |
| input/problem.md | 2,354 / 18 | 全文 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 2,496 / 23 | 全文 | 69e53a77f359b2027ca5153d3973fc1c6820a008 |
| work/odd-source-response.md | 33,942 / 417 | 全文 | b50a61ea386a27f245d00e658379fbb78fa63423 |
| work/odd-source-response-review.md | 31,278 / 391 | 全文 | 9952498776dbdaba751649c6b6fa073c82e86bf7 |
| work/multi-port-budget.md | 33,114 / 513 | LF 1–230 | c61f2228aa7f1c81ebc3e0d18a8ad682bc50abd7 |
| msg/review-multi-port-budget.md | 21,085 / 287 | LF 1–155 | 8d016e955c0ca1390d00fb7e82546e573bc35e39 |
| work/source-audit.md | 15,381 / 225 | 全文 | a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3 |
| msg/review-source-audit.md | 10,772 / 157 | LF 1–125 | b891b1216b887d351e84f043d8758138fa7c8d10 |
| work/current-overlap.md | 15,353 / 238 | 全文 | 2a39967fcbdedaebbd4f9980b56d8ae45b0037d0 |
| work/spatial-field-response.md | 25,922 / 372 | LF 1–125、352–372 | fbbf83d0c3a8588b92fc46051f74888a8629f34d |

相应 SHA-256：

- ENTRY：`3aa0e08aa216d7a380e05b1222dd7e20c742b3cf318e83fcb1edb48d8e5f8ab5`；problem：`331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634`；input README：`f894a8ef63fc2cf26f1d469f4daa3a2276bfa63571f2b41d31eb212a75e6db71`。
- OSR main：`8653ee7b7c29d4bfda98010a8d367cb9bd7b85ad5ca91cf3153aad1068376a18`；OSR review：`cbffb5aa16c44a55b595ea3485c1ec719ea12741d940252287541e3020e1ae93`。
- MP main：`a1e51ad40c4f5eb395ae550f9336ddf2685a62d9194877bca6431d6835461779`；MP review：`c9565f2f5198c15b455d1bbcaf931a5a30c8f675fdcfa46176f2fa125cfe0183`。
- source audit：`97cd7f63af7d640842042426483c16de4d6cd89bc3e02a5722ee964c6ff9bdf4`；其 review：`5954ecbf9eb8c22b921e023880293bcf46b4916e7d797cea25dad2f31d011f42`。
- current overlap：`b36c1f13ad91b72f30bd2d6a603803c230929b299072400a975c45462abd4a14`；SFR：`99e9398587e47b69c1c776364c547d3fee42af1823e280ab8c2f3b6e4d1274af`。

OSR 采用限于实际物理/ghost 源、真实 response root 与 odd-incidence Palm 区分、原 \(V_N\) 尺度和 fixed-\(\ell^1\) finite-edge 构造。OSR 作者交接未读，未假称完整阅读其所有祖先。MP 所读段完整含 MP2–MP13，审查所读段含原 FSS 规范及 \(\beta_c<51/200\) 所需检查；采用已审合同，**没有重跑 Watson 证书或审查程序**。source audit 提供已经采用的 ADCS 临界边界合同，旧审查所读段用于核清范围和压力接口，不被算成此次新读 ADCS 全证明。

Contact/deletion 及其导航命中只作搜索；current-overlap 则确实全文读。此前 peer OIA 缓存只做过定向搜索，没有因此采用其未读证明。SFR 本次误拼过一个本地路径，随后改为真实 spatial-field-response 文件完整读指定末段；错误路径未被用来声称文件或结论不存在。

## 5. 新原始文献、缓存身份与失败记录

### 5.1 Ott 的准确原文

Sébastien Ott, *Sharp Asymptotics for the Truncated Two-Point Function of the Ising Model with a Positive Field*，arXiv:1810.06869，**v2，26 June 2019**。

- 原文 URL：https://arxiv.org/pdf/1810.06869v2
- 实际既有 PDF 缓存：`/workspace/scratch/4c66b6323be0/sfr-ott2019v2.pdf`
- PDF：726,094 Bytes；SHA-256 `a8d7f97a3d798c34f57b75fa44bec6df431022bf31a9b6379c4559fb697e78aa`。
- 提取文本：`/workspace/scratch/4c66b6323be0/sfr-ott2019v2.txt`。
- 实际读取：打印页 6 与 26 全页文字，以及 `sfr-ott-page-06.png`、`sfr-ott-appendix-26.png` 两张同目录页图；完整读 Lemma A.1 陈述与证明。只用条件奇偶 Poisson 边机制；后续无限正恒场混合证明不采用。
- p. 6 正偶权 display 缺 \(-1\) 的旧 SFR 记录已用原始图像再确认；p. 26 A.1 的 \((\cosh J-1)/\cosh J\) 正确。CC 自己从 factorial weights 重新推出所有边比，不使用有该排印问题的 display。
- 本次 arXiv v2 HTML 请求得到 DisabledError；没有假称它是全文成功检索或论文缺失。PDF 采用已有缓存，实际重新算身份并读图，并非本次新下载整篇。

### 5.2 Lupu–Werner 的有限 coupling

Titus Lupu and Wendelin Werner, *A note on Ising random currents, Ising-FK, loop-soups and the Gaussian free field*，arXiv:1511.05524，**v1，17 November 2015**；发表 DOI：[10.1214/16-ECP4733](https://doi.org/10.1214/16-ECP4733)。

- 原文 URL：https://arxiv.org/pdf/1511.05524v1
- 实际新 PDF 缓存：`/workspace/scratch/4c66b6323be0/batch-14-component-contact-source/lupu-werner2015v1.pdf`
- PDF：113,174 Bytes；SHA-256 `5b10f796e392b064f1c8b7a0559f89e9bcf02ca78355108e9d83f68910961eee`。
- 提取文本：同目录 `lupu-werner2015v1.txt`。
- 实际读取完整 §1，含模型、Current+Bernoulli=FK Lemma 及其完整证明：网页文本 LF 11–155，打印页 1–3；另实际查看本地渲染 `lw-page-2.png`、`lw-page-3.png`。
- §2 的 loop-soup/GFF 结论不是任何 CC 前提。网页一次无版本 PDF 返回的页眉实际为 v1；之后直接 v1 URL 新下载并核 hash。
- 猜测的 v3 HTML 端点得到 DisabledError，不据此作版本不存在的结论。网页 screenshot 返回 ImageDisplayed 占位而没有实际可见像素；本交接只把随后本地 view_image 的两张图计为真正图像读取。
- 未把有限 coupling 当作本 unit 新恒等式；新稿完整重建它是为核清实际 \(J\) 和 FK 两倍参数，再接到单 current 的无限性问题。

### 5.3 ADCS

Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius, *Random currents and continuity of Ising model's spontaneous magnetization*, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937)，DOI [10.1007/s00220-014-2093-y](https://doi.org/10.1007/s00220-014-2093-y)。

本次只成功读 abstract/version 页面（其 v3 时间为 29 June 2014），确认 nearest-neighbor \(d=3\) 的临界连续范围；v2 PDF 网页请求 DisabledError。证明前提是 own source-audit 已采用的 \(m^+(\beta_c)=0\)，不是此次摘要充当证明，也没有宣称新读整篇 ADCS。没有从固定正场论文搬入非可求和恒场的 current 有限性。

原始网页与缓存读取使用 PDF 技能；未做 PDF 编辑或用户文稿排版。以上失败均只决定实际读取边界，不作为数学否定证据。

## 6. 探索失败与下一项尚未支付的输入

最初给定正支持和 \(\lceil n_e/2\rceil\) 得到 \(J_e/(2\lceil n_e/2\rceil)\) 的条件奇偶传输。因为原未删 \(J_e=\beta_c<51/200<1\)，确实逐边小于一；但有任意源的分母依然存在。再精确求和正大小后，得到更简洁的 CC7 半耦合模型；旧探索式没有被另算成第二个机制。

直接邻边插入只带局部 \(b_xb_y\) 因子；简单长骨架、source 稀疏或单点 Palm 没有给额外奇源共同附着正概率。CC32 对 singleton adjusted source 类实际给出反向小概率，不是仅说一个旧判据“仍缺”。

下一项值得尝试的是：在真实 response-root 支持法则中，用 \(\Theta_C\) 的奇性组构造至少三个相隔 \(c\log N\) 的奇基数块，并证明其频率有固定下界或原场积分下界。任何进一步树图/分支论证必须处理 \(F\) 对 ghost source 的依赖，不能把附近偶边造成的成对缺陷统计直接当作分离奇组。CC 的偶组件控制已经支付局部搬移成本；未付的是奇图自身的这种复杂几何。

## 7. 额外用途：根已核采用的真实接触到 Binder 合同

在 CC 数学初稿完成后，作者完整读取了 root 本批冻结的 [msg/aggregation-adoption-14.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/aggregation-adoption-14.md)，8,837 Bytes / 156 LF，SHA-256 `4d555865f293a3c4bfccc1768b363f7bddf5e7be692070ade73cb649301c536c`，blob `6770cd6d8ad8c1907568f396652b14d051ab50ea`。这是 root 对已发表 peer OIA main 和完整 review 的实际全读与逐项有限源重建记录；CC 作者没有把 root 的原始读取算作自己的全文原始读取，也没有给该采用记录另签独立完整审票。

该后续合同限于原 **完整 Gaussian Schwartz 源**，按真实 response 根
\[
\mathsf Q_{N,u}(dn,x)
=\frac{b_xm_b(x)}{\sum_zb_zm_b(z)}\,\mathbb R_b^{\{x\}}(dn)
\]
和 \(D_N=3-EY_N^4\) 规范。它给 AG4
\[
q_N(u)\le\frac{D_Nu^2}{3}\left(1+\frac{D_Nu^2}{6}\right),
\quad q_N(u)=\mathsf Q_{N,u}(|A_x\cap C_x|\ge2),
\]
以及 AG5 零端点积分。CC39 使这里的阈值二正好是 CC 三奇点事件。因此若将来在固定 \(u_0>0\) 证明 \(\liminf_N\mathsf Q_{N,u_0}(\mathcal G_{3,r_N,W_N})\ge q_0>0\)，CC22 与 AG8 才会给
\[
\liminf_ND_N\ge
\frac3{u_0^2}\big(\sqrt{1+2q_0}-1\big)>0.
\]
目前前提没有证明。这是已经核读的**条件性后续用途**，不是本稿新得的正 Binder 输入，也不扩大为任意带零系数的 Schwartz 版本。原题其余全量词仍需分别完成。

## 8. 执行与交付边界

数学枚举、仿真、符号程序、旧证书或数学审查程序运行 **零次**；全部论证为解析推导和实际文本/图像读取。Python 仅用于来源获取、文本保存及 bytes/LF/SHA/blob 身份，全部通过 uv；PDF 渲染仅用于真正看原文。

作者只新增本主稿和本交接，没有修改旧正文、旧审票、旧程序、其他 unit 或共享治理文件，没有提交、没有发论坛。并发 trace-amplitude 文件保持原样。两件冻结后按 root 指定将另行完整审查 TA 主稿与交接，仅新增独立 review 文件；那个审查不是 CC 自审的一部分。

原课题的固定纯幂规范、所有实网格场律与全部实 Schwartz 混合矩极限、非高斯见证、完整 OS/clustering、分离点光滑核与完整有限像 Möbius 协变仍全部 **OPEN**。本批可接续贡献是实际局部尺度、精确条件接触机制和单 current 全组件有限性，以及具体失败类与仍缺几何频率。
