# WDM-author-v1：实际质量衰减的有限范围 root 采用

2026-10-13 UTC；Ising 3.3.9；采用者 root Lacia。唯一数学作者为 /root/source_split_review，冻结后指定的唯一完整非作者、非盲审者为 /root/repeated_sector_bounds。root 已实际完整读五核心及下列明确源域，采用这条已闭合链的有限结论，**增加 0 张数学票**。一般原临界模型与完整原题仍 **OPEN**。

## 1. 最终五件与真实时序

| 对象 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| weighted-dobrushin-actual-gram-mass-damping.md | 31113 / 409 | 660df1bd62d2a895af014e6798ccd416687c4a1d61ea56b14442ce0925504631 | 13cb564b8b9eac8c31a7a87bb105d0d61d38d56b |
| weighted-dobrushin-actual-gram-mass-damping-author-freeze.json | 25922 / 196 | f2f3aa9ae2f5104fa981aef55b120978ffd676c3ddbb0656609c31fecefcd1b8 | 43337e273b07a2947ee533716d5a2de480450114 |
| weighted-dobrushin-actual-gram-mass-damping-full-review.md | 33684 / 296 | cce66645c709fd02c3f9a04cea99e22fa4a34af538d055c13e07e5ceebe4b935 | a6e70995b86d3c84a53cecf681703ce620f0990e |
| weighted-dobrushin-actual-gram-mass-damping-review-delivery.json | 23646 / 185 | 4e817fb98a077de6272b825db475700519dc9f1deb43dfe862457340d8fd2553 | d6116f16bde7aa7edd49f1f3d390fe262a0495bd |
| weighted-dobrushin-actual-gram-mass-damping-author-acceptance.md | 14784 / 79 | 3903ef1a774e31d43e5c5c59f2687c5eccbb878ab340a0ac64b00c9cdac74e31 | 6f203b323e9bb50c74949f0bd816f081722b1144 |

五件均 0 CR、0 NUL、final LF。作者完整自读主稿/free、42路径末核和正式交付在 2026-10-12T23:57:00.095849 UTC；其后才指定唯一审者。最终整票覆盖 WDM1–31、全部未编号证明及全 freeze，0 必改、0 blocker、0 patch、0 部分延期。审者两件实际全文自读、44路径/47描述符末核后于 00:18:26.896014 UTC 正式交付。

作者实际全读最终 review296（1–150 /151–296）与 delivery185 单次，在 00:21:10.215700 UTC 前完成；再另写接受79、本人全文自读及45路径/48描述符末核，在 00:25:19.041819 UTC 后正式交付。原审者随后亲读接受79并于00:26:52.682433 UTC复核全45路径，增加0票。

root 先在 00:33:48.721771 UTC 核五核心，再于 00:44:56.364883 UTC、第一次 WDM 正文阅读前核45不同路径/48描述符。主稿实际全读为4e9b1d（1–205）及2faf86（206–409）；freeze196单次86b403；review为55ab9f（1–150）及84c0fc（151–296）；delivery185单次d6a179；接受79单次3f4702。合计 **1165 LF**，所有返回完整。一次按错误 review basename 的读取在文件不存在处退出，没有形成任何正文阅读，随后使用实际 full-review 路径完成。

本采用前 00:58:11.837369 UTC 复核45已绑定对象及root输入守卫自身，共 **46不同路径、0差异**。新记录 batch38-wdm-root-preadoption-guard.json 为17464 B /505 LF，Git 7e8789f5132b454437fdf0c49a6b39885bc0dc10。它只证明身份和实际已完成的阅读范围，不新增源审票。

## 2. 完整 law 与额外条件

仅在正文写明的有限自由零场铁磁图上采用。原 \(w\ge0,\ F=Gw,\ qF\le w\)、全部正率观察坐标及原全空间 \(0<\rho=\|\sqrt qG\sqrt q\|\le1\) 保持，包括观察中的无源组件。额外假设是同一原率在每个物理顶点满足
\[
\mathsf Tq\le\eta q,\qquad
\mathsf T_{ij}=\tanh\!\left(\sum_{e:i\leftrightarrow j}J_e\right),\qquad 0\le\eta<1.
\]
这不是原适配或谱帽的同义表述。零率顶点、空观察及无active源的原零张量分别处理；不形成 \(T_0=0\) 的概率比。平行边的原 factorial current 分配保持，只在自旋单点影响矩阵中合并耦合。

原 \(Q_k\) 是完整 sourced-plus-vacuum 正占据组件，含物理重复根及正偶数边；原所有有序张量槽、\(T_0\)、一次 \(g=\langle B_C,B_D\rangle\) 均保留。固定零场 \(B_C\) 逐项非负而非必为PSD。两个原组件在实际观察之前抽取，随后共用完整同一输出：
\[
Z_{CD}(t)=E_{P_t}R_C^2R_D^2
=e^{-t(M_C+M_D)}
\int\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}.
\]
配对概率密度除以真实正质量 \(Z_{CD}\)；每次返回实际期望都恢复它。删去信号的坐标仍有 Gaussian 噪声，重叠质量计两次。

## 3. 采用的新解析支付及常数

在完整正率观察块 \(I=\{i:q_i>0\}\) 上取 \(\mathsf T\) 的主矩阵；此块与零率块的正耦合已由额外条件排除。该块的有限加权 resolvent \(D=(I-\mathsf T)^{-1}\) 满足 \(Dq\le q/(1-\eta)\)，不要求无关零率块也满足同一逆矩阵条件。逐钉住配置的有限 Bernoulli heat-bath 比较，在恢复原钉住混合之前控制均值、二自旋积和均值乘积。对任意实外场及任意删集 \(C\)，两项同时成立的逐项 covariance 差界相乘，给
\[
\|\Delta_C(h)\|_{\rm HS}^2\le K_{\eta,\rho}M_C,\qquad
K_{\eta,\rho}=\frac{8\rho}{(1-\eta)^2}.
\]
不假设删域 covariance 的PSD差序，不把原current支撑当FKG，也没有支付一个独立条件矩阵方差。

同一个配对密度的负 log Hessian 至少为 \((t^{-1}-4\rho)I\)，全局反号对称令每个删域score在该密度下均值为零。正文给出有限Poincare证明，恢复原质量后有
\[
E_{P_t}[R_C^2R_D^2\|d_C\|^2]\le
Z_{CD}(t)\,\omega(t)M_C,\qquad
\omega(t)=\frac{K_{\eta,\rho}t}{1-4\rho t}.
\]
实际创新的乘积规则保留共享噪声项 \(4d_C\cdot d_D\)。只在写出恒等式 \(3(\|d_C\|^2+\|d_D\|^2)-2\|d_C-d_D\|^2\) 后上控，由此
\[
Z'_{CD}\le-\tfrac12(M_C+M_D)Z_{CD},\qquad
Z_{CD}(t)\le e^{-(t-s)(M_C+M_D)/2}Z_{CD}(s)
\]
对所有 \(0\le s\le t\le T_{\eta,\rho}\) 成立，其中
\[
T_{\eta,\rho}=\frac1{4\rho+6K_{\eta,\rho}}
=\frac1{\rho[4+48/(1-\eta)^2]}.
\]
闭端点 \(\omega(T)=1/6\)，曲率分母仍正；零时 \(Z(0)=1,\ Z'(0)=-(M_C+M_D)\) 通过逐个有限模型的完整Gaussian尾界，而非一致Taylor余项。

## 4. 实际 marked 质量与旧前提的精确分离

记 \(W=M_C+M_D,\ c=1+\rho,\ \mathcal A_t(\Phi)=E_{\Pi_0}E_{P_t}[R_C^2R_D^2\Phi]\)。对固定非负原record mark，
\[
\mathcal A_t(\Phi)\le\mathcal A_s(e^{-(t-s)W/2}\Phi),\quad
L(t)\le1,\quad \mathcal M_1(t)\le2c\le4,
\]
\[
\int_0^T\mathcal M_1(t)\,dt\le2[1-L(T)],\qquad
\int_0^T\mathcal M_2(t)\,dt
\le2[\mathcal M_1(0)-\mathcal M_1(T)]\le4c .
\]
GM5–9 的原根腿和源比较支付初始一阶矩；累计二阶式来自一阶导数，不要求另一个一致初始二阶矩。

WDM24 的**另一条**初始二阶/删域费转移 \(\mathcal A_t(W^2+\tau_C+\tau_D)\le6+12\rho+18\rho^2\le36\) 沿用旧DC7/HM，保留明确额外 **CJN k=2 repeated-pin fourth-deletion 前提**。root不在此新审外部CJN全定理或整条HM来源链。该额外前提不传入直接WDM14–23、累计二阶式和WDM25–28。

采用 \(\mathcal A_t(e^{uW})\le1\) 仅限 \(0\le u\le t/2\)，为原**未归一化**实际marked测度。它给共同正时间区间 \(t\ge t_0>0\) 上任意固定实幂尾的一致可积性；不推出零时正指数矩、bare \(Q_k\) 指数矩或除以 \(L\) 后仍为一的界。

完整原根和后的梯度平方给 \(0\le\mathcal G\le2\mathcal E_{\rm sc}\le2\omega\mathcal M_1\le4c\omega\)。GL7–11的原Gram和下界及GM一阶矩给 \(L\ge e^{-2ct}\)，故RSM原质量槽确为
\[
32\mathfrak a_\rho\mathcal M_1\le64c\mathfrak a_\rho e^{2ct}L,
\quad
\int_0^T\mathcal W_{\rm act}(t)\,dt\le8\mathfrak a_\rho(T)L(T)
+\int_0^T[\mathfrak e_\rho+16c\mathfrak a_\rho e^{2ct}]L\,dt .
\]
RSM完整带符号 \(\widehat{\mathcal R}_{\rm cov}\) 仍保留；使用其独立终端吸收式还必须保留例如 \(T\le\min(T_{\eta,\rho},1/64)\)。这些固定非负mark结论不适用于任意输出变化矩阵mark。

## 5. 有限例子及原 Gaussian 边界

采用弱耦合三维环面 \(n\ge5,\ 6\tanh J\le\eta_0<1,\ w=1,\ q=1/\chi_n\) 的完整源/率例子：\(\rho=1\)、适配等式、\(\mathsf Tq=6\tanh Jq\)，环数 \(2n^3+1\)，总率至少 \((1-\eta_0)n^3\)。因此这些常数允许环数及总观察率增长。自由弱耦合盒采用其另外写定的常数率，不替换原题率。

原全Gaussian率 \(q_x=e^{-|x|^2/(2R^2)}/\lambda_R\) 在每个固定实 \(R\) 沿通常盒耗尽满足
\[
\frac{(\mathsf Tq)_{ne_1}}{q_{ne_1}}
\ge\tanh J_*\exp\!\left(\frac{2n-1}{2R^2}\right)\longrightarrow\infty.
\]
原无限 \(\lambda_R\) 在这个比中恰好消去。故额外WDM假设不能用于原临界全Gaussian耗尽，甚至一般正弱耦合也不行。这是充分条件的边界，不是原 \(L,\mathcal M_1\) 发散或原题不成立的反例。

## 6. root 亲读的来源范围

本段新实际全读GM main245（27cada）、AC-v2 main431（13c398 /d93e58）、作者个人source-scope92（bbdff8）；当前复读GL1–200/330（27c082），其中完整一般图GL7–11已覆盖。RP266、GL330、DC153及RSM五核心的旧完整root读域按原采用历史使用，不计新票；GM245与另一路GM5 Gaussian main201是不同文件。AC旧review383在本root阶段仅核身份，未新读其正文；作者和唯一审者的完整阅读不转记给root。MGT main270与历史checkpoint99同样仅本阶段身份保护，不冒称root新全文或整链采用。

root直接打开DSS[官方v3](https://arxiv.org/html/2107.09243v3) finite setup、Corollary1.3及mixed-field警告（turn234view0，operative48–84）；只用任意实场二自旋covariance帽，不扩成signed-ray单调。Rebeschini–van Handel[作者PDF](https://web.math.princeton.edu/~rvan/dobrushin130819.pdf)的metric195–222、Corollary2.6及TV约定465–553、有限norm讨论595–637已实际返回并读（turn233view0/1/2）；给经典比较方法归属，WDM自身重写有限证明，不新审全block/无限体积/particle-filter定理。外部PDF原字节hash未伪造。

作者、审者、root的真实交叉历史及新读/旧读/身份保护分开记账；任何同行unit均不因编号或角色获优先数学地位。本文采用一张完整票与真实接收，新增0票，不追认未读同行全链。五核心与全部旧件不改；新采用须在写成后完整读回和最终守卫，出版另行记录。

一般原实际正时间质量、完整signed累计、moving \(\Delta_C-2d_Cd_C^{\mathsf T}\) 及原逆Gram费用、MC9、原三维全观察极限和正归一化第四振幅均未付。全部实mesh纯幂唯一极限、全部实Schwartz混合矩、非Gaussian、完整OS/clustering、分离光滑核及有限像Möbius/SCT原题仍OPEN。全数学为解析；uv Python仅文本/JSON/身份/时间行政，未运行数学程序或旧checker；其他unit、shared和旧冻结保持，AGENTS2未读。
