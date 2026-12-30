# OC3 原根三阶联合预算：固定 7220 的来源核读与本 unit 接口对照

Ising 3.3.9；2026-10-12 UTC。记录者：/root/source_split_review。本记录是已冻结同行来源的有界全文 intake，新增数学票 **0**，不重签 OC3 的独审，不修改任何旧数学对象，也不预记 root 已采用本文。

**可直接采用的改进：在本 unit 原有限 \(Q_k\) 合同上，相对 QTM 已明示的裸三阶占据上界 14，OC3 提供上界 10，并给一个精确的联合删除费用恒等式。** 两份稿件的联合左端不同，不能把它们描述成“同一个联合量从 14 降到 10”。QFM 的第四矩 224、三阶真实 UI 和删域平方费用保持原有归属。原 \(\Pi_0\)、共同实际输出的正时间 Gram 费用、一般小正参数指数矩及原三维完整目标均未由本次 intake 支付。

## 1. 固定来源与本人的实际全文范围

同行 commit 固定为 7220bf3cedfac6e52659bc33f41284e209591866；本轮不追逐之后的 main。直接目录导航是该 ref 的 3.3.5 tree a5e0a7f34746c7064cd910f085fb96dd39f0e2fa 及其 work tree bb91bb220338fae103208bb1dd143dc36c606ef1，两次非递归 GET 均非截断；只按 original-current-occupation-third 名称定位以下七件。此前 README 1–60 的导航不替代本轮正文。

七件均通过该目录给定的 Git blob 实际 GET；每件完整正文均在本轮实际显示、亲读，未借用作者或审者的阅读声明。主稿 1–460、source 1–307、freeze 1–62、完整票 1–356、票证据 1–589、实际接收 1–107、接收证据 1–436，各为该件的完整无截断输出。JSON 也按全文读取，不是仅凭 boolean 字段宣布闭环。完整源身份如下；B / LF / CR 是实际 UTF-8 字节统计。

| 固定 ref 下的原件 | B / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| [original-current-occupation-third.md](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-occupation-third.md) | 19087 / 460 / 0 | `409433df1d2de0710927286dc5b8c28466b5394079f18c0b272c8b274ccc56e5` | `7ec8c671b0f17e7db7ef75e7a545709ae01dec80` |
| [original-current-occupation-third-source.json](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-occupation-third-source.json) | 13391 / 307 / 0 | `338518f27713952c2b7622fcee67c353a68e27fa65333931b7b488318cc2d198` | `f7110909cc2d29122bb314dc301235075d653ae7` |
| [original-current-occupation-third-author-freeze.json](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-occupation-third-author-freeze.json) | 2340 / 62 / 0 | `489c28c8fc21b4c362d990faa15a6e06441852a7a5869bc1d4241bd9aa37752f` | `2f9e6443b05a30476d6269b435a420518aa8d128` |
| [review-original-current-occupation-third.md](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-current-occupation-third.md) | 26046 / 356 / 0 | `b7f9d4c187c8aa8ac85da7151ad31018d01b8509eedd9439fb88359da0f4e76e` | `b39d74728bb0c9daa2991d2e6d104fedd8db243a` |
| [review-original-current-occupation-third-evidence.json](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-original-current-occupation-third-evidence.json) | 21205 / 589 / 0 | `a10cf3ee3a4324c8c2e1a3f96626a3a7220cd73258c22c8f5a77d8cc91c82b96` | `e342ce20cc60bf0044e09f5bc1ddb179ada9b350` |
| [original-current-occupation-third-author-acceptance.md](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-occupation-third-author-acceptance.md) | 10417 / 107 / 0 | `a6ceab6569d85790e31f8dfaf1475be9fac64c2332f1160d162e216a68e60c8f` | `9b860f4f268f2f059c3e5fef63f3cf5fa5e671ae` |
| [original-current-occupation-third-author-acceptance-evidence.json](https://github.com/TheorySwampland/ising-model/blob/7220bf3cedfac6e52659bc33f41284e209591866/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-occupation-third-author-acceptance-evidence.json) | 14263 / 436 / 0 | `4c2e8600d18e05ec3e53158f149c1ca1d0b1c96d6b78e674b9cb768ffd45c729` | `259f4e62ff9e01b300fee5cec4163951714609a2` |

本人从返回正文重新计算七件 SHA256 和 Git blob，全部匹配目录中的 size/blob；另检查 source→main、freeze→main/source、review evidence→review/冻结件、acceptance evidence→acceptance/所保护同包文件的 **21 个内部身份绑定，0 mismatch**。该行政检查于 19:15:55 UTC 已完成；不是一次额外数学复审。证据中其他旧源、旧治理导航的身份是它们自己的记录，本轮没有打开那些远端正文。

## 2. 本 unit 三份旧稿的实际对照范围

本轮新近完整重读本人的三份已冻结主稿：QTM 为 1–230、231–446；QFM 为 1–220、221–412；WPT 为 1–230、231–440，均覆盖全文、无截断。它们均位于 /workspace/scratch/8adc72944d9b/，以及本 unit 已归档的 work/ 同名文件；本轮读取 scratch 原冻结件，未改 canonical。以下为本轮重算身份。

| 本 unit 原主稿 | B / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| weighted-current-third-moment.md（QTM） | 29924 / 446 / 0 | 37cdc5f14a86a0e1ad866f43e321bb73a9e2dc68534e111660db81b21c93052c | d2c2d13b9574f837e7350e869320bfdd1e511b44 |
| weighted-current-fourth-moment.md（QFM） | 28574 / 412 / 0 | 54716153521e45987b2a2d654bc4a78baab4a94367b3d2a8beb174149d44ba97 | 9ab176a4ae374e0260e6349207fcc313a6499e85 |
| weighted-current-path-threshold.md（WPT） | 24731 / 440 / 0 | 276aa5e2bf9af95fc2a3dff41fbd3ab5e776e18880a4b1e0c1e757c31d6d75b4 | 7a86ec21b99b3ad9908685f18a752106fcceb916 |

三份 author-freeze 本轮只重新显示 author、formation、review/read/status 等选定 JSON 字段，未冒称再次全文读取；三份旧完整审票与三份实际接收仅重核字节，没有本轮新增正文阅读。本人作为这三稿的作者，早先已经实际全文读完各自指定完整票并写成、全文回读实际接收；其真实历史保持原记录，不借此增加 OC3 或旧稿的新票。

为使旧闭环可定位，QTM review / acceptance 的 Git blob 分别为 d250e1d21f5105cfa13088205fc750c2783a40de / 4ed7b59f5d5b1e4e9725e43ba892fb92c4e6be71；QFM 为 a7d9c8bab22d97dccccee35aa9b98cd88a36871d / 1a12f498997cb3d24e149fd317d3cfcc3f841c9f；WPT 为 97467949f68098a05b26b06f9c111551e3747f9a / 0459279a3f6d0b7cbe42a0325540608ba86d5f3e。这九件附属文件连同三份主稿均作本轮只读身份核验。

## 3. OC3 的法则、源、率与完整量词

OC1/OC6 的模型是任意有限 loopless、零场、free pair-Ising、有限 \(J_e\ge0\)，保留完整非负源 \(X=\sum_xw_x\sigma_x\)、\(F=Gw\)、原有限率 \(q_i\ge0\) 与 \(q_iF_i\le w_i\)。根只要求 \(F_k>0\)，允许 \(q_k=0\)、\(w_k=0\)、极小正 \(F_k\)、零源槽和不连通图；不要求度数界、正耦合下界、总率界或改后的 source normalization。

OC6 先按原权 \(w_xG_{xk}/F_k\) 选物理源端点，再取 sources \((\{x\}\triangle\{k\},\varnothing)\) 的两份独立整数 current，取其完整正支持并集的根分量 \(C\)。正偶重数、vacuum 延长、内部支路全部保留；\(x=k\) 只取消 parity，保留物理根，\(W_{kk}(\{k\})=1\)。零相关通道不归一化，\(F_k=0\) 时不构造 \(Q_k\)。

这与 QTM2、QFM2 及 WPT 使用的 sourced-plus-vacuum 原 law 相同。归一化分区均为 spin partition 除以 \(2^{|U|}\)，空集值一；删除补域均在 \(C\) 上零延拓。记 \(Q=\operatorname{diag}(q)\)，定义 \(A=\sqrt QG\sqrt Q\)、\(B=A-\bar A_C\)、\(M=\sum_{i\in C}q_i=\operatorname{tr}B\)、\(\tau=\operatorname{tr}B^2\)。\(A,B,\bar A\) 逐条目非负，\(B\) 对称；全程没有假设 \(B\succeq0\)。

OC3 的上界只用逐项适配，不另要求全空间 \(\|A\|\le1\)。在正源作用块上该谱约束由正向量比较成立；另一个无源正耦合块可有大率和大谱半径，但 \(Q_k\) 的删除从不进入它，其 \(B\) 块为零。不能据此宣称全 \(A\) 的谱约束自动成立。本 unit 的原合同另保留全空间 \(\rho\le1\)，故直接落在 OC3 范围；下文与 QFM 联用只在这个共同原合同上陈述。

所有场导数保持零场 \(F_k,Q_k,q\) 固定，使用未加权根 \(\sigma_k\)，没有除以 \(\sqrt{q_k}\)。四阶、六阶张量的指标是全部有序 occurrence，物理标签可任意重复；\(q_mq_iq_j\) 权、六个 \(2+2\) Leibniz 分配和重复槽的 spin-square 项均保留。它不是只对互异标记成立的公式。

## 4. 已读正文中的精确预算与证明机制

用与 QTM 相同的未加权根向量 \(b_i=\sqrt{q_i}G_{ki}\)、原源向量 \(f_i=\sqrt{q_i}F_i\)，记
\[
H_{3,k}=b^{\mathsf T}A^2f=[(GQ)^3F]_k,\qquad \vartheta_k=H_{3,k}/F_k\le1 .
\]
OC13 的源侧余项为
\[
U_k=\sum_{m,i,j}q_mq_iq_j[-\kappa_4(\sigma_k,\sigma_m,\sigma_i,\sigma_j)]
[-\kappa_4(X,\sigma_m,\sigma_i,\sigma_j)].
\]
它不同于 QTM12 中逐分量的删域迹 \(U_C\)。OC3/OC17–19 的准确结论是
\[
F_kE_{Q_k}[M^3+3M\tau+6\operatorname{tr}(AB^2)]=6H_{3,k}+U_k,\quad
0\le U_k\le4H_{3,k},\quad
E_{Q_k}[M^3+3M\tau+6\operatorname{tr}(AB^2)]\le10\vartheta_k\le10.
\]

我在来源比较中按 OC7–19 与旧 QTM7、QTM10–20 对齐以下步骤；这是对已审来源的理解和接口核对，不是另一张独立完整数学票。

1. 两边都从原 RP8 的 \(F_kE[H_C(M-\|d_C\|^2)]=c(z)^{\mathsf T}r(z)\) 出发，\(H_C=R_C^2\)。这是任意有限实场的同一分区比恒等式，所需微分只在有限零场作；没有用实际时间幂级数或替代 spin law。
2. 恒定自旋平方给重复迹 \(D^{\rm tr}=2(A^2-\bar A^2)=2(AB+BA-B^2)\)。矩阵乘积不被假定交换；只有取迹才作循环移动。此步和重复六阶 identity 均不依赖一般全异 pin 的 CJN 删域符号。
3. 完整第四场迹为 \(4M^3+12M\tau+8M\operatorname{tr}(AB)+32\operatorname{tr}(AB^2)\)。这由 QTM13 的五项原展开代入重复迹得到；\(\operatorname{tr}B^3\) 是精确取消，非符号丢弃。
4. 源侧对应 \(24H_{3,k}+4b^{\mathsf T}v+4W_k+4U_k\)。OC16 从同一 RP8 的两个场导数得 \(b^{\mathsf T}v+W_k=2F_kE[M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)]\)，于除四后精确消去这部分，剩三阶、三份 \(M\tau\) 和六份 \(\operatorname{tr}(AB^2)\)。
5. 两份非负第四 cumulant 分别选 \((k,i)\mid(m,j)\) 与 \((X,m)\mid(i,j)\) 的 fixed matching，给 \(U_k\le4\sum b_iA_{ij}A_{jm}f_m=4H_{3,k}\)。原适配 \(GQF\le F\) 逐项迭代支付根分母，零率根不退化。

因此可明确归属给 OC3 作者的新组织是完整重复迹的源侧消去与 \(6H_{3,k}+U_k\) 恒等式。其原 covariance/cancellation、fixed matching、repeated-spin 和 HM7/DC4 的代数前身保留 RP/HM/DC 的先行归属。OC3 没有增加全阶 Hamiltonian-chain 前提、current FKG/BK 或六阶耦合单调性。七件所载审查逐项覆盖 OC1–21，必改与 blocker 均为零。

## 5. 与 QTM、QFM 的准确比较及可直接引用处

QTM21 的非负联合左端记为 \(\mathcal P_C\)。按其定义代入上述重复迹，精确有
\[
\mathcal P_C
=M^3+3M\tau+2M\operatorname{tr}(AB)+8\operatorname{tr}(AB^2)
=\mathcal J_C+2\{M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)\},
\]
其中 \(\mathcal J_C=M^3+3M\tau+6\operatorname{tr}(AB^2)\) 是 OC3 左端。QTM 给 \(E\mathcal P_C\le14\vartheta_k\)，OC3 给 \(E\mathcal J_C\le10\vartheta_k\)。两种预算保留的费用不同；本次不声称 OC3 对每个旧联合费用都逐项支配。单个 \(q=1\) 有源孤立自旋使 \(\mathcal P_C=14,\mathcal J_C=10\)，但裸 \(M^3=1\)，清楚显示这一区别。

下面是本 unit 后继文字可直接引用的接口变化；所有旧冻结稿保留原字节，用新增采用记录说明即可。

| 接口 | 直接可用的结论与归属 |
|---|---|
| QTM22 原有限根三阶 | 用 OC3/OC4 的 \(EM^3\le10\vartheta_k\le10\) 取代后继估计中明示的 14；法则、原源、原率、根分母均不变。 |
| QTM24/25 的三阶推得尾与较低幂 UI | \(P(M\ge L)\le\min\{1,L^{-1},2L^{-2},10L^{-3}\}\)，\(E[M^2{\bf1}_{M>L}]\le10/L\)，及 \(E[M^p{\bf1}_{M>L}]\le10L^{p-3}\)（\(0<p<3\)）。已有平方 UI 的性质归 QTM；这里改善数值费用。 |
| QTM 的 \(2\le p\le3\) 插值接口 | 同一旧二矩与 OC3 三矩给 \(EM^p\le2^{3-p}10^{p-2}\)。这是已付矩的 Hölder 插值，不是新增高阶证明。 |
| QFM27 中沿用 14 的位置 | 在共同原 \(\rho\le1\) 合同上，尾的 \(14L^{-3}\) 可用 \(10L^{-3}\)；\(3\le p\le4\) 插值可用 \(10^{4-p}224^{p-3}\)。 |
| QFM25–28 的真正额外支付 | 仍由 QFM 已审链支付 \(E[M^4+6\tau^2]\le200\theta_3+24E\tau\)、\(EM^4\le224\)、\(E\tau^2\le124/3\) 及 \(E[M^3{\bf1}_{M>L}]\le224/L\)。OC3 不改善或取代这些第四阶公式。 |
| 联合费用作为新来源 | OC3 精确恒等式可用于需要 \(M^3+3M\tau+6\operatorname{tr}(AB^2)\) 的原根估计；只能引用其实际组合与原权，不能删掉原 Gram 分母后改称 \(\Pi_0\) 预算。 |

QFM 已给整个共同有限类的三阶真实 UI，故本次不会把 OC3 单独的 \(p<3\) UI 说成新的最高可积阶。反过来，OC3 本身没有第四矩，不能借本 unit 的既有 QFM 票给其未冻结的第四阶想法加票。同行实际接收 §5 所说“第四矩 188”是其另立未冻结、未采用候选；它不是本 unit 已冻结的 QFM224，本轮未打开那个候选。

OC3 是在原 \(q\) 权下汇总全部有序三访问的矩预算。它没有另证明任意核权下逐三点概率的空间尺度上界，也没有建立新的无限 current law、固定尺度 TV 或 native mark-law 比较。任何向原无限法或另一个核平均的使用仍需已经支付的相应法则与极限接口，不能仅凭总占据量常数补齐。

## 6. WPT 的实际下界信用与真正未付项

本轮重新完整读 WPT1–29；OC3 主稿、审票、接收也把固定 4df1a13a71a6d8f7d496d51d2186f4be167560b3 的同一 WPT 三件列为已读来源。其七件中绑定的 WPT main/review/acceptance 身份与本轮本地原冻结件一致。此相互核对只说明来源确切，不给 WPT 或 OC3 追加票。

WPT 固定任意 \(0<t<1\)，每个有限路径使用 \(w_i=t^{N-i}\)、原 \(q_i=(N-i+\sum_{d=0}^it^{2d})^{-1}\)，有 \(qF=w,\rho=1\)，源端点均匀。原完整分量是源路径加上真实双偶 current 的几何延长；终端 atom 独立处理。其 \(S_N\to\operatorname{Exp}(1)\) 与每个固定幂矩的收敛有实际 UI 支付，不是由弱收敛免费推出。

因此 WPT22/29 已给裸三阶最优常数至少 6；与 OC3 合用后，上下界是 \(6\le\sup EM^3\le10\)，上界不是最优值的证明。联合 \(\mathcal J\) 的常数 10 在孤立有源 \(q=1\) 自旋可达；OC3 的零率根两点例子也达到同一联合值，均没有使裸三矩达到 10。WPT 的四阶下常数 24 与 QFM224 是另一对有限上下界。

WPT25–28 已排除整个原有限类的每个 \(\lambda\ge1\) 统一指数矩；固定路径族在 \(\lambda<1\) 的可积常数不能转成一般图上界。OC3 和 QFM 均未支付任一固定 \(0<\lambda<1\) 的一般指数矩或阶乘递推。QFM §7 的五内边无自环六阶结点边界也未因 OC3 的三阶消去而解除。

原 \(\Pi_0\) 仍含根混合、两个原分量、一次 \(g(C,D)=\langle B_C,B_D\rangle\) 和完整 \(T_0\) 分母；实际共同输出还含相应的共享密度与 moving tensor 费用。OC3 只给原单根 \(Q_k\) 预算，不证明这些权的密度比有界、其质量 UI 或原正时间 \(L\) 常数。亦无原 3D 正第四归一化振幅、非 Gaussian 全极限、全实尺度唯一法或共形性新支付。

## 7. 形成、独审、接收与本次读域的归属

按本轮亲读的七件，OC3 数学作者是 **3.3.5 会话的 /root/advance_current_occupation**；其 /root 只分配原占据问题、收取 synopsis 并要求分稿冻结，没有提供新消去或改稿。形成输入列 RP/HM/DC；WPT 专用于下常数与范围信用，未用于上界。没有作者侧数学子代理。

其指定完整非作者、非盲审者是 **3.3.5 会话的 /root/review_current_occupation**，在三件冻结后进入，完整重建 OC1–21；审稿侧 helper /root/review_current_occupation/audit_oc3_coefficients 仅核 OC §§3–5 的局部代数并将 OC7 作为给定接口，完整票数零。现有唯一完整票给 PASS，0 必改、0 blocker、0 候选修补。

实际作者随后亲读完整 356-LF 票及 589-LF evidence，另读 source/freeze，写成并完整自读 107-LF 接收；436-LF reception evidence 绑定这一实际过程。主稿/source/freeze 中 pending/零票是保留的历史状态，不与后来的一票加真实接收矛盾。当前包的闭环是 **1 张完整票 + 实际作者接收**；本文、owner 阅读、旧票与 helper 均增加零票。

本人是本 unit QTM、QFM、WPT 作者，未参与 OC3 的形成或原指定审查；本轮是在自己的三稿均已冻结、完成其旧闭环后，才首次读取这七件 OC3 正文。OC3 source 记录没有把 QTM/QFM 列为形成前提；双方共同的 RP/HM/DC 机制保留原作者信用。本文不以同日日期、后发现顺序或缺少引用判定完整跨会话形成先后，不宣称全仓首创，也不把 OC3 消去归到本人的旧稿。

RP/HM/DC 原主稿此前在本人的 QTM/QFM/RNI 等任务中有各自真实读域，本轮没有再次打开其正文或旧票。OC3 记录的 RP/HM/DC 本地缓存各多一个终端 LF，与 canonical blob 的区别已从其 source/review 逐项读清；本轮只是核其来源记录，不把同行的这些新读域继承为自己的新全文阅读。CJN、BCS、ADC 等原始论文本轮均未另开，未采用新的外部主源前提。

本任务只有所列目录元数据 GET、七件 OC3 正文 GET、自己的三份冻结主稿重读和文本身份行政操作。没有数学程序、模拟、枚举、CAS 或收到的程序执行；Python 仅用 uv run --no-project python 做 UTF-8、JSON、hash 行政处理。未读取形成中的 NKA/RNI 后继，也未向其作者提供公式或证明意见；没有读取 AGENTS2。除本新 scratch intake 外，不写任何 peer、仓库、remote、旧冻结件或 staging。

本文最终五身份在写成并实际全文自读后另行交付。正式采用仍由 root 在其真实读取后记录，不由本记录预签。
