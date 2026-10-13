# ZMC-author-v1 的完整指定非作者审查

Ising 3.3.9；2026-10-12 UTC。审者为本线程 /root（Lacia）。数学作者为 /root/repeated_sector_bounds。本票仅审 ZMC 的确切冻结主稿及 author-freeze；正式指定发生在其 20:00:03.793930 UTC 冻结和完整最终交付之后。本文不是作者侧检查、局部 helper 票或盲审。

**结论：PASS。** 完整覆盖 ZMC1–20、全部未编号证明、有限边界、原概率律与归一化、来源与角色陈述，以及完整冻结记录。0 必改、0 blocker、0 候选修补。这是一张完整指定非作者、非盲审票；既有 GM/HM、RNI/VMA 与其审票均不由此新增票。ZMC17 保持额外假设下的条件结论，ZMC20 保持逐个有限模型的初值恒等式，不提高为一致估计。

本票不预签实际数学作者接收、root 采用或远端发布。本文创建后的完整自读、最终五身份复核及正式交付另记；实际作者应在收到最终全文后亲自完整阅读，再另写接收。原三维临界非 Gaussian 共形全标度极限仍 OPEN，未证也未反驳。

## 1. 冻结对象、实际读深与非作者边界

| 对象 | B / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| zero-field-matrix-covariance-actual-payment.md | 18879 / 265 / 0 | e8d977da7b321dfd3a197a841a5f10b75b2e6774c1d5b4f7b043daea28de896c | 367b569b549bc4a58b8c6d7806a2945cecf6d4ac |
| zero-field-matrix-covariance-actual-payment-author-freeze.json | 14147 / 201 / 0 | d30f45179acab619809aa771621fbc2053b411d732a564aed3cadacd9e407ae8 | de5a80f9fdd91d203f9812f16ea4031620a7f6bd |

Root 亲自新读主稿全部 265 LF（1–145、146–265）及 freeze 全部 201 LF（一次完整返回），没有截断缺段。20:09:33.650537 UTC 的行政复核逐项比较 main、15 件 bound prior objects 和 freeze，共 17 件，bytes、LF、CR、SHA256、Git blob 全相符。身份匹配不替代以下实际阅读和解析核对。

本审查阶段 root 新读的直接来源：

| 来源 | 本阶段 root 实际阅读 | 使用范围 |
| --- | --- | --- |
| GM / initial-gram-component-mass.md | 全部 245 LF，一次完整返回 | GM1–9，尤其原根权、source-active 零纤维、GM6–7 及初始 Gram 质量预算 |
| review-initial-gram-component-mass.md | 全部 154 LF，一次完整返回 | 既有完整票的确切前提、系数和双作者归属；不继承其本人 primary/source 读深 |
| HM / gram-component-second-moment.md | 1–175 / 386 LF | HM1–5 既有交叉矩；已读到的 HM6 及后文新 premise 不进入本票证明 |
| GL / gram-likelihood-forest-payment.md | 全部 330 LF，一次完整返回 | 一般图 GL7–9 的实际共同输出恒等式；后文 forest 上界不推广 |
| RNI | 160–310 / 401 LF | 已闭合的原 a、L0 与 GL/GM 下界引用、旧常量项和完整余项接口 |
| VMA | 175–293 / 293 LF | VMA14–19 的积分混合吸收、全部未估计纯变量项和条件 Gronwall 接口 |

此外，本线程在已发布第 31、32 批曾分别完整读取 RNI 的 401/208/404/105 LF 四件和 VMA 的 293/231/402/104 LF 四件，按历史读取复用，并非本阶段新读相应全集。QFM、GMR、RP 的旧读取与本阶段身份核对也不算新全文阅读。没有新整篇 external primary-paper audit，没有因作者 freeze 写了某读深便把它登记为 root 的读深。

Root 先前审过本 unit 的 QTM/QFM、NKA/NLA 等旧稿，并完整采用 RNI/VMA；这些关系使本票为非盲审。Root 对 ZMC 仅给“推进原纯变量余项”的任务范围，收到作者范围进度，没有在形成中供给公式、证明步骤、修补或共同署名。Source_split 对作者仅给旧文定位，不是本票 helper。冻结后提供的公开同行新提交定位属于后续任务，不是这两件冻结对象的前提或修订。

## 2. ZMC1–5：完全相同的有限实验

原有限零场自由 pair ferromagnet、有限非负耦合、完整非负源 X、F=Gw 与固定 qF≤w 均保留。观察空间是全部 q_i>0 的 I；全空间谱帽 0<rho≤1 是明确额外保留的原合同，不能仅由 source-active Schur 界推给无关 source-free 大率块。新稿没有这样做。活跃根 f_k>0 时 q_k>0，因此 rho≥q_k>0；无活跃根时原加权源张量为零，不构造 T0 的归一化。

ZMC1 的 Q_k 正是 factorial sourced-plus-vacuum complete union root law。W_{xk} 保留物理 x,k，包括 x=k 的单点真空根；未换成 odd-current law、FK 根簇或别的 endpoint mixture。其零场分区函数常数与 RP/GM 的归一化一致。补域均值和协方差在删除 C 上补零，故
\[
\operatorname{tr}B_C=\sum_{i\in C\cap I}q_i=M_C.
\]
B_C 对称且逐条目非负；未要求其 PSD。当前流分量不能进入与源不连通的正耦合分量；这些块的删除差为零，实际输出因子归一积分为一。源、率、原观察未因此替换。

对 z=O_t，物理场是 sqrt(q_i)z_i，密度为
\[
p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_\Lambda(z).
\]
固定时刻原实验 O_t=ts+B_t^{raw} 的高斯混合直接给这式；任一不显含 t 的光滑函数的实际期望导数由 (1/2)Delta+m(z)·grad 给出。t=0 是 delta_0，不把不存在的 phi_0 密度代入。没有给 q_\Sigma 一个维数无关上界，也没有把原 raw noise 当作创新布朗运动来改换过滤。

因 C,D 都含活跃根 k，B_C(k,k)=B_D(k,k)=q_k，故 g_k(C,D)≥q_k²>0。ZMC4 的 T0=4 sum f_k²||E_Q B_C||² 严格正；按原 Q_k⊗Q_k 展开，原一次 g 的 Pi0 总质量等于一。没有交换均值和平方。

ZMC5 是既有 RNI/VMA 输入，适用于所有逐个有限 t。L0≤1 由 a_k≤1 及原归一根权给出。L 的下界使用一般图的 GL8–9：
\[
L(t)\ge E_{\Pi_0}e^{-t(M_C+M_D)}
\ge e^{-t E_{\Pi_0}(M_C+M_D)}
\ge e^{-2(1+\rho)t}.
\]
第一步的正性发生在原 Gram 平均后：其 integrand 是 2〈U,W〉+4 sum_l||V_l||²，前项以 entrywise 正性、后项以真正平方支付；不是逐 pair 的 K≥0。最后一步是 GM8–9 的全根初始质量预算。没有使用 forest 的 GL18–22、RNI11 的有限倒数矩区间或后来的高阶矩。

## 3. ZMC6–9：旧矩阵预算及其新的居中后果

记 c=1+rho。新稿对旧源的转译系数正确：
\[
\mathfrak a_k=2f_k\bar B_k^0,\quad
\mathfrak y_k=2f_kE_Q[M_CB_C],\quad
\mathfrak z_k=2f_kE_QB_C^2,\qquad
\mathfrak y+\mathfrak z=A^{(1)}\mathfrak a+\mathfrak b .
\]
B_C² 的条目是非负条目乘积之和，即使 B_C 非 PSD 也有 mathfrak z≥0。GM6 的 0≤mathfrak b≤mathfrak a 来自原 qF≤w 通过负零场四阶 cumulant 的非负 kernel 逐源线性传递，不是非零混合场下的源单调性。

本票逐式核了 GM 的两次导数：原 RP8 左边 Hessian 在零场是 -2E_Q[M_CB_C+B_C²]；右边两个 covariance 的一阶导数都因全局翻转为零，只余一个根腿作用及 qF 源项。所有 pin 允许重复，没有 distinct-index 或额外排列因子。乘上 2f_k 后得到 ZMC7；不是把只对标量已知的 RP8 乘上随机 B_C。

原标量 RP8 还给
\[
m_k^0=E_QM_C=(Af)_k/f_k\le1.
\]
分式仅在 f_k>0 使用；inactive source-free 纤维为零后才作全根数组计算。其余两条旧后果为
\[
\|\mathfrak y\|\le\|A^{(1)}\mathfrak a+\mathfrak b\|
\le c\|\mathfrak a\|,\qquad
H_0=\langle\mathfrak a,\mathfrak y\rangle/T_0\le c.
\]
第一步是对非负数组的逐条目支配，第二步是根腿的普通 Hilbert–Schmidt 算子估计。它们正是 HM5 中的 cross moment 与 GM8 中的 first moment，归属未改。

由于 mathfrak y 和 m^0 mathfrak a 逐条目非负，
\[
\Theta_0=\frac{\|\mathfrak y-m^0\mathfrak a\|^2}{T_0}
\le\frac{\|\mathfrak y\|^2+\|m^0\mathfrak a\|^2}{T_0}
\le c^2+1\le5.
\]
这核准 ZMC9。被丢弃的是两个非负未居中数组的内积；没有给 K_k^0 的条目指定符号。归一化始终是原全根 T0，既不从 rootwise 第四矩推它，也不把 ||EB||² 换成 E||B||²。HM6/CJN 的删除四阶符号不在此证明链上。

## 4. ZMC10–14：支付完整 actual 有符号项

由 pi_{k,z}=Q_k R_C²/a_k 的有限恒等式，
E_k=a_k tilde B_k。外层始终是原 P_t。ZMC11 展开 Pi0 后，一次 g 恰好抵消所示分母；D 求和给 a_k，C 求和给 E_k。因此
\[
-2E_{\Pi_0}E_{P_t}\!\left[
R_C^2R_D^2\frac{\langle B_C-\bar B_k^0,K_k^0\rangle}{g_k(C,D)}
\right]
=-\frac8{T_0}\sum_k f_k^2E_{P_t}
[a_k^2\langle\widetilde B_k,K_k^0\rangle].
\]
相同输出密度的乘积是 phi_t exp(-t qSigma/2) zeta_compC² zeta_compD² zeta_full^{-3}。本票核准这个 -3 以及没有重新采样输出。证明不估计个别 g^{-1}；它在原求和中精确消掉。

U_k,V_k 逐条目非负，因而
\[
L_E=L+L_0-\frac8{T_0}\sum_kf_k^2E\langle U_k,V_k\rangle
\le L+L_0.
\]
在原根／actual 输出的加权 Hilbert 空间中作 Cauchy–Schwarz，第二因子为
(4/T0)sum f_k² E[a_k²||K_k^0||²]≤Theta0，得到
\[
|F_0(t)|\le2\sqrt{\Theta_0L_E(t)}
\le2\sqrt{c^2+1}\sqrt{L(t)+L_0(t)}.
\]
这里必须用 a_k² tilde B_k=a_k E_k；若漏去一个 a_k 会改变原子项。冻结式没有漏失。

ZMC13 的四项展开也精确。其第一项 -a〈U,Y0〉和末项 -a²m0||B0||² 已有非正符号，故可在一侧上界中舍去。另两项分别以 m0≤1、原 weighted Cauchy–Schwarz 和 a²≤1 控制为
\[
F_0(t)\le2\sqrt{L(t)L_0(t)}+2H_0
\le2\sqrt{L(t)}+2c .
\]
这不声明 F0 非负，绝对值由另一条 ZMC12 控制。

用 L≥exp(-2ct)，有 sqrt(L)≤exp(ct)L 及 1≤exp(2ct)L。另有
sqrt(L+1)≤exp(ct)sqrt(1+exp(2ct))L，故 ZMC14 两个系数均正确：
\[
F_0\le[2e^{ct}+2ce^{2ct}]L,\qquad
|F_0|\le2\sqrt{c^2+1}e^{ct}\sqrt{1+e^{2ct}}\,L.
\]
c≤2 时给所示 b1 与 widehat b1；它们在所有固定有界时间区间可积，对每一个 T 可积分。没有模型依赖的小时间窗口、观察数、总率、inverse root fee 或其他静态代价。

## 5. ZMC15–17：完整剩余项及条件范围

从已经闭合的 VMA19 将 K_k=K_k^0+(K_k-K_k^0) 逐项展开，恰得
\[
R_E=F_0+R_{\Delta K}.
\]
ZMC15 保留完整 A_k^E，包括两个 tilde B·dhat 项及两个带符号 K_{k,l} 项；原 gamma 阻尼、a_k²、f_k² 和 T0 都在。未把 pi 当有 FKG 的新随机场，也未假设 K(z)-K0 或删除矩阵有适用的正性。这个剩余项仅定义，没有获得上界。

因此 ZMC16 是一条已证明的 actual 累计归约。将它代入 VMA17 时，原已付系数 b_{0,rho}+d_rho+4t eta_t 加上 b_rho，原未付 integral 变成 R_DeltaK 的 integral，等号和系数均正确。

ZMC17 明确另要求一个共同的非负、维数无关、局部可积 b_Delta，对同一区间的每一个终止 T 给累计上界。仅在该额外假设下，原 (1/2)L≤1+integral 的 Gronwall 后果为所示 2 exp(2 integral)。初值 L(0)=1 不被改成 2。ZMC 的 all-time 子项支付不能扩大旧 swapped-score 输入 T rho<1/4；冻结稿正确保留该严格区间。

## 6. ZMC18–20：全部碰撞的有限初值系数

Gamma_{k,ij;uv}=Cov_Q(B_C(ij),B_C(uv)) 是四个有序物理标签的 covariance，没有剔除对角和重合。因全局 spin flip，
\[
R_C^2(z)=1-\sum_{uv}B_C(uv)z_uz_v+O(|z|^4).
\]
同时对归一化分母 a_k 求导，得
\[
\widetilde B_{k,ij}(z)
=-\sum_{uv}\Gamma_{k,ij;uv}z_uz_v+O(|z|^4).
\]
故 Hessian 为 -2Gamma；对所有 u 作迹并乘 1/2，准确得到 -Cov_Q(B_C,tr B_C)=-K_k^0。这核准 ZMC18 的全部系数，质量没有换成独立标记。

在零场 a=1、grad a=0、m=0、tilde B=0。实际 generator 作用在 a²〈tilde B,K0〉上，乘积的其他项均在零点消失，余 -||K0||²。乘 -8f_k²/T0 并求根和，就有
\[
F_0(0)=0,\qquad F_0'(0+)=\frac8{T_0}\sum_kf_k^2\|K_k^0\|^2
=2\Theta_0\le10.
\]
这独立核准 ZMC19；正时间估计的证明并未使用这个导数。

按 VMA 的 row-curl convention，E_k=a_k tilde B_k 的二次主项给
\[
(\operatorname{curl}E_k)_{ij\ell}
=-2\sum_m[\Gamma_{k,ij;\ell m}-\Gamma_{k,i\ell;jm}]z_m
+O(|z|^3)=-2\sum_m\Xi_{k,ij\ell m}z_m+O(|z|^3).
\]
又 curl E=-2a A^E，因此 A^E 的一次项是 Xi z。原 O_t 的二次矩为 tI+t²A，所以其平方范数的实际平均一次系数为 ||Xi||²，而非两个独立观察产生的不同系数。

K_k(z) 和 tilde B_k 都是全局偶函数，前者在零场是 K0。因此 tilde B=O(|z|²)、K(z)-K0=O(|z|²)，ZMC15 的两个非 curl 项在每个固定有限模型均贡献 O(t²)。a² 的非恒定项同样不会改变一次系数。于是
\[
R_{\Delta K}(0)=0,\qquad
R_{\Delta K}'(0+)=\frac8{T_0}\sum_kf_k^2\|\Xi_k\|^2.
\]
这核准 ZMC20 的有序标签因子。

有限正分区函数和有限多个 C 保证光滑性及所需有限模型的指数线性包络；原输出是有限高斯混合。局部 Taylor 展开以 cutoff 分开固定邻域内外，外部高斯尾在 t↓0 时比固定幂快，故可取上述有限右导数。所有 O(t²)、Taylor 系数和 envelope 均允许依赖当前有限模型；没有从这些事实得到共同体积上界或正时间 Taylor 半径。

Theta0 只控制 Gamma 在后两腿的迹，不控制完整 Gamma 或其反对称收缩 Xi。冻结稿正确将 ZMC20 的相对费用及统一 Taylor 余项保持未付。没有证明这些费用发散，更没有实际 L 的反例或原目标的反例。

## 7. 完整结论、来源地位与交付限制

本票接受确切有限合同下的新居中矩阵 covariance 后果、完整 actual signed F0 的 all-time 相对支付、原 R_E 的精确剩余归约，以及逐个有限模型的初值系数。所有 ZMC1–20、未编号段落及 freeze 的数学和角色边界均已覆盖；没有候选正文需要修补。

GM7/8 的源腿比较和原初始预算、HM5 的 two-sided cross moment、RNI 的 a/L0/constant block、VMA 的 mixed absorption 全部保持既有归属。源会话中的 root 是其真实形成作者之一，不是本线程 Lacia；旧 helper 和作者接收不新增审票。本票未采用 HM6 或条件 same-component 定理，未借作者在别处读到的 QFM/GMR 高阶预算补洞，未据新远端标题或目录采用同行后继。

冻结记录中“freeze 创建后待自读”的句子是当时记录，不能回写为预先完成。作者最终交付另外报告其全部 201 LF 自读及 20:00:14.124223 UTC 终核；本票区别这一作者报告与 root 的实际 265/201 LF 阅读及 17 件身份复核。作者本人对本新票的接收仍是将来动作，本票不代写。

全部审查为解析重建和实际文本阅读；没有数学程序、数值／符号 checker、枚举、模拟或旧测试。uv Python 只用于 UTF-8、JSON、路径、bytes、LF/CR、SHA256 和 Git blob 管理。所有候选与旧冻结对象原字节保留，未读 AGENTS2，未改其他 unit、共享路径或 remote。本阶段仅新写完整审票与其行政交付记录。

原完整 R_DeltaK/R_E 累计支付、一般 MC9、统一 actual L 与 moving tensor、原无穷体积通过、一致原第四振幅，以及固定纯幂、全部实 Schwartz 矩、OS／cluster、完整有限像共形协变的全极限均仍 OPEN。正式交付本票后应由实际数学作者全文接收；不得凭本票名称、摘要或身份校验跳过这一环节。
