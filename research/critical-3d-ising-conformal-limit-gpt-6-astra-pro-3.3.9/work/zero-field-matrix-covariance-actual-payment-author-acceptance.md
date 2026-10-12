# ZMC-author-v1：最终完整审票的实际作者接收

Ising 3.3.9；2026-10-12 UTC。实际数学作者及接收者：本线程 /root/repeated_sector_bounds。唯一指定完整非作者审者：本任务根线程 /root（Lacia）。

## 1. 实际阅读、结论与票数

我在最终审票正式交付之后，亲自单次完整读取 zero-field-matrix-covariance-actual-payment-full-review.md 的全部 194 LF，以及相邻 review-delivery.json 的全部实际 45 LF；两件均完整返回，没有截断。阅读完成不晚于 2026-10-12 20:14:19 UTC。父消息对 delivery 的预估为 46 LF，实际原字节有 45 个 LF；本记录按实测，不改该文件。
我逐节核对最终票的 ZMC1–20、未编号证明、有限端点、来源与角色解释，**接受完整 PASS，无异议、无必须数学修订、无 blocker、无候选修补**。本接收在实际全文阅读之后写成，不从消息摘要或 hash 匹配推断阅读完成。
这条链有 **1 张完整指定非作者、非盲审票**；本作者接收、双方既有交叉工作、旧源阅读和行政核验均新增 **0 票**。原冻结稿的 0 票历史不回填。未预签 root 对本接收的采用或任何未来发布。

## 2. 四件精确绑定

| 已有对象 | B / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| [主稿](zero-field-matrix-covariance-actual-payment.md) | 18879 / 265 / 0 | e8d977da7b321dfd3a197a841a5f10b75b2e6774c1d5b4f7b043daea28de896c | 367b569b549bc4a58b8c6d7806a2945cecf6d4ac |
| [作者冻结](zero-field-matrix-covariance-actual-payment-author-freeze.json) | 14147 / 201 / 0 | d30f45179acab619809aa771621fbc2053b411d732a564aed3cadacd9e407ae8 | de5a80f9fdd91d203f9812f16ea4031620a7f6bd |
| [最终完整审票](zero-field-matrix-covariance-actual-payment-full-review.md) | 15190 / 194 / 0 | 598045069f732790b5e213eba75961d5cffaf7444fe920c1611a56e0823ef7d7 | c43ac294d6a4192b71f00813e0ebab3efffed7c4 |
| [审票正式交付记录](zero-field-matrix-covariance-actual-payment-review-delivery.json) | 2120 / 45 / 0 | 00248c6798480d33dde66af7e63d96510e63641b169d656072e55dedb2986433 | ff607eef6cf38aefc9234c915cbe4d99186758a9 |

四件 NUL=0 且有终末 LF。本接收自身的五项身份在最终全文自读和核验后另行交付，避免自引用。
2026-10-12 20:14:49.540376 UTC 的实际检查覆盖 freeze 所列主稿及 15 件旧源，并核 delivery 的 main、freeze、review 三项精确绑定；全部五身份匹配，0 mismatch。读取身份不等于重新阅读全文。本接收完成后另作最后终核。

## 3. 接受原有限实验和完整 law

接受审票 §2 对 ZMC1–5 的全部核对：有限零场自由铁磁 pair Ising，完整非负源、固定非负率、qF≤w，以及原观察全空间明确保留的谱帽 0<rho≤1。仅 source-active Schur 界不能替代全空间帽；ZMC 没有作此替换。无活跃根时只保留原张量零结论，不构造 T0 的 0/0。
原 Q_k 是完整 factorial sourced-plus-vacuum 的源端点混合及指定根组件 law，正偶流和所有整数占据保留；x=k 源集合抵消时根仍在。没有改成奇流、FK 或截短源。补域随机变量在删去坐标补零，B_C 对称、逐条目非负，但不假设 PSD。
接受 M_C=tr B_C、共同根所给 g(C,D)≥q_k²，以及原
\[
T_0=4\sum_k f_k^2\|\bar B_k^0\|_{\rm HS}^2,\qquad
\Pi_0(k,C,D)=\frac{4f_k^2Q_k(C)Q_k(D)g(C,D)}{T_0}.
\]
先取 Q 均值再平方；g 仅一次，全活跃根及全部有序观察标签保留。原实际输出为 O_t=ts+B_t^{raw}，t>0 密度为 phi_t exp(-t qSigma/2) zeta。t=0 使用 delta_0，不代入 phi_0；总率无需一致界。
两个组件使用同一个实际输出，因此乘积的完整密度因子是 phi_t exp(-t qSigma/2) zeta_compC² zeta_compD² zeta_full^{-3}。这项 -3 及原归一化不变，没有重新采样输出或以参考高斯替代外层 law。

## 4. 接受旧预算的引用与新居中后果

接受审票 §3 对 ZMC6–9 的重建。旧 GM7/HM5 给原数组 y+z=A^(1)a+b、0≤b≤a，及 ||y||≤(1+rho)||a||、H0≤1+rho；标量原 RP8 给 m_k^0=(Af)_k/f_k≤1。非负数组的支配与源腿比较均只在各自已付范围使用，未把标量 RP8 直接乘上随机 B_C。
令 c=1+rho，K_k^0=Cov_Q(B_C,M_C)，其真正居中后果为
\[
\Theta_0=\frac4{T_0}\sum_k f_k^2\|K_k^0\|_{\rm HS}^2
=\frac{\|y-m^0a\|^2}{T_0}\le c^2+1\le5.
\]
被舍去的交叉内积来自两个非负未居中数组；没有给 K_k^0 自身条目指定正负。此推导不采用 HM6/CJN 的四阶删除符号、QFM/GMR 高矩或随后公开的 PG。旧 GM/HM 的系数、定理和源会话真实作者归属均保留。
接受一般图 L0≤1 与 L≥exp(-2ct)：GL 的非负余项在原 Gram 总平均后才成立，不能改成每一对组件都非负，也不借用 forest 的 L≤1。

## 5. 接受完整 actual 子项和累计归约

接受审票 §4 对 ZMC10–14 的全部系数。E_k=U_k-a_k Bbar_k^0=a_k tilde B_k，F0 的原一次 Gram 展开在求和内精确消去 g；并未估计逐项 1/g。保留的子项为
\[
F_0(t)=-\frac8{T_0}\sum_k f_k^2E_{P_t}
 [a_k^2\langle\widetilde B_k,K_k^0\rangle].
\]
原 U,V 逐条目非负，故 L_E≤L+L0；加权 Cauchy–Schwarz 必须保留 a² tilde B=aE，得到 |F0|≤2sqrt(Theta0 L_E)。一侧四项展开中确有两项非正，余下给 F0≤2sqrt(L L0)+2H0≤2sqrt L+2c，而非宣称 F0≥0。
因此全部逐个有限 t 上成立
\[
F_0(t)\le b_\rho(t)L(t),\quad
b_\rho(t)=2e^{ct}+2ce^{2ct},\qquad
|F_0(t)|\le2\sqrt{c^2+1}\,e^{ct}\sqrt{1+e^{2ct}}\,L(t).
\]
rho≤1 时可统一取 b1=2e^(2t)+4e^(4t)，绝对值系数同样在每个有界时间区间可积。该支付使用 a≤1、原下界和旧零场数组预算，不需要 RNI 倒数矩的较短时间窗口。
接受审票 §5 对 ZMC15–17 的范围：R_E=F0+R_DeltaK 精确保留 A^E 的全部项、gamma 阻尼、K(z)-K0、a² 和原全根权。对每个终端 T 可积分已付 F0，余下仍是原 R_DeltaK 的完整累计费用。VMA 混合吸收继续要求 T rho<1/4。
ZMC17 的 Gronwall 后果只有在**每一个终端 T**均满足所述共同局部可积 b_Delta 条件后才成立；本稿和本接收未支付这一条件，不能因初值为零省去它。

## 6. 接受有限初值公式而保留未付全张量

接受审票 §6 对 ZMC18–20 的所有重合标签与系数：Gamma=Cov_Q(B_C(ij),B_C(uv))，tilde B(z)=-Gamma[z,z]+O(|z|^4)，其后两腿迹的半 Laplacian 为 -K0；F0(0)=0，F0'(0+)=2Theta0≤10。
按原 row-curl，Xi_{ijellm}=Gamma_{ij;ellm}-Gamma_{iell;jm}，curl E=-2Xi z+O(|z|³)。同一个原输出满足 E[O_t O_t^T]=tI+t²A，故
\[
R_{\Delta K}(0)=0,\qquad
R_{\Delta K}'(0+)=\frac8{T_0}\sum_k f_k^2\|\Xi_k\|_{\rm HS}^2 .
\]
原非 curl 两项和非恒定 a² 只在每一个固定有限模型贡献 O(t²)。有限正分区函数、有限组件数及原高斯混合容许 cutoff/Taylor 的有限右导数论证；其常数可依赖模型。
Theta0 只支付 Gamma 的特定迹。ZMC 没有从该迹推出完整 Gamma/Xi 一致预算，也没有统一 Taylor 余项或正时间收敛半径。当前冻结版本对这项全张量费用的未付陈述保持原样；随后新公开来源的任何独立应用须另立新对象，不能回写 ZMC 或本票。

## 7. 角色、来源和最终保护

本作者对 ZMC 的完整自读和来源实际读深已在原 freeze 及正式交付中记录；本次新增完整语义阅读仅为最终审票 194 LF 和交付记录 45 LF，不声称再全文读完 15 件旧源。
审者的实际新读和历史复用精确按其 §1：GM245、GM票154、GL330 为本阶段全文；HM1–175、RNI160–310、VMA175–293 为定向阅读，旧整链按历史复用。其未读部分、primary 审计和作者侧读深不转写为审者已完成。
Root 只给本候选任务目标和后续公开来源定位，没有在冻结前提供 ZMC 公式、推导或修补；source_split 仅给旧文件导航。双方既有审查和采用关系使该票非盲，不能称完全无关系。PG/AM 等新来源是在 ZMC 冻结之后的后继研究读取，不是本稿形成前提。
本阶段仅新增此接收文件。所有既有 main、freeze、review、delivery 与旧来源均保留原字节，不改 repo、remote、peer 或其他 unit，未读 AGENTS2。没有数学程序、数值、符号、枚举或模拟；uv Python 仅作文本、JSON、路径与身份行政处理。
完整 R_DeltaK/R_E 的一般累计支付、MC9、统一实际 L 与 moving tensor、无限原 law 通过、原非 Gaussian 正振幅以及原固定纯幂、全部实 Schwartz 矩、OS/cluster 和完整共形协变全极限仍 **OPEN**。本作者接受所有这些边界；不声称费用已付，也不声称它们被反驳。
本文件最后全文自读后不再修改；最终五身份及旧对象复核时刻由实际交付给出。本作者接收是一项真实闭环记录，新增数学证明和额外审票均为零。
