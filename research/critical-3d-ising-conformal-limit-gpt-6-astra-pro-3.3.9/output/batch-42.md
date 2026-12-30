# 第四十二批：分量概率费用、完整重复标签与原同记录低频能量

日期：2026-10-13 UTC。Unit：**Ising 3.3.9**；root：Lacia。**原三维临界Ising非Gaussian共形全标度极限仍OPEN，既未证明，也无该原模型的反例。** 本批承接[第四十一批](batch-41.md)，完成三个独立冻结候选的完整审查、真实作者接收及root范围采用。三项结果保持各自原法则和剩余条件，不把局部费用支付当成完整场论结论。

## 1. 本批确切增量

| 候选 | 已证明范围 | 仍需解决 |
|---|---|---|
| CPE | 原实际输出下，分量事件概率控制的分数矩、正指数score删除能量及高终端score尾 | 同一固定正delta的原临界统一分量概率费用；未由上界得到实际费用发散 |
| ROT | 完整源下三个观测标签至少两个重合的全部真实tensor能量及任意有限时间积分 | 三标签全异的部分；没有证明已付部分占非消失比例 |
| NGL | 原单current、同一随机N^-2下，中心化低频能量<=明确常数乘原事件概率；固定A/R频球及完整RN低频子窗 | 原同记录高频和高频near-window，完整NE7/NKA19及原响应下界 |

### 1.1 CPE：高终端score尾的带费用估计

[原主稿](../work/original-component-probability-score-energy.md)、[完整审票](../work/original-component-probability-score-energy-full-review.md)、[作者实际接收](../work/original-component-probability-score-energy-author-acceptance.md)、[root采用](../input/original-component-probability-score-energy-root-adoption.md)。

仍在原完整source-plus-vacuum、原Q_k、一次Gram g、全T0、原Pi和同一次实际输出p^-3下。对原完整分量事件C,D，令H=-log[Q_k(C)Q_k(D)]，并沿用原score U和删除能量D。对固定p>=1/4，
\[
E S_t^p\le
\exp\{p(1-e^{-(4p-1)\rho t})H-p h_p(t)W\},
\quad h_p(t)=\frac{1-e^{-(4p-1)\rho t}}{(4p-1)\rho},
\]
在p=1/4取h_p=t。这里完整rho<=1是明确前提，source-free观察块没有被删去。

对0<delta<=1/4和T<=delta/(16rho)，真实原输出满足
\[
\int_0^T E[S_t e^{\delta U_t/(4\rho)}D_t]\,dt
\le\frac{16\rho}{3\delta}[Q_k(C)Q_k(D)]^{-\delta}.
\]
因此原Pi下高终端score累计尾满足
\[
\int_0^T E_{\Pi_0}E[S_tWD_t1_{\{U_t>K\}}]\,dt
\le\frac{16\rho}{3\delta}e^{-\delta K/(4\rho)}
\mathfrak R_\delta(W),
\]
\[
\mathfrak R_\delta(\Phi)=
\frac4{T_0}\sum_k f_k^2
\sum_{C,D}Q_k(C)^{1-\delta}Q_k(D)^{1-\delta}g_k(C,D)\Phi(k,C,D).
\]
它覆盖TSD/RDE留下的高终端score部分，包括曾越界后返回的原路径，不加停止或过去折扣。但统一尾还需原临界R_delta(W)统一界；当前CPE只给这个有限的带费用结论。后继CFO是另一个已冻结待审候选，本批不打开或采用其正文，亦不回写CPE创建时的历史状态。

### 1.2 ROT：整个重复观测标签扇区

[原主稿](../work/repeated-observation-tensor-actual-payment.md)、[完整审票](../work/repeated-observation-tensor-actual-payment-full-review.md)、[作者实际接收](../work/repeated-observation-tensor-actual-payment-author-acceptance.md)、[root采用](../input/repeated-observation-tensor-actual-payment-root-adoption.md)。

二值s_k²=q_k的准确重复导数、原全实score界和实际posterior mean martingale共同给
\[
\mathcal E_{\rm rep}(t)\le3\eta_0(1+\sqrt{2\rho t/e})^2,\qquad0<\eta_0\le1,
\]
\[
\int_0^T\mathcal E_{\rm rep}(t)\,dt
\le3\eta_0[T+\tfrac43\sqrt{2\rho/e}T^{3/2}+(\rho/e)T^2]
\]
对每个有限t,T>=0成立。完整有序包含排除为3A_rep-2D_diag，恰两标签相同的三个placement全留，三者全同只计一次。source X仍完整，不是只选source endpoint等于根。

这控制TCI四项ZZ、ZY、YZ、YY相加后的实际重复扇区；source onsite、S/g和原共同p^-3保留。mask作用在矩阵条目，不是初始谱投影。全HS能量是重复扇区与三异扇区的非负平方和，后者未付；原临界eta0是否衰减或是否有非消失已付比例也未证明。原全正Gaussian源、原无限lambda_R和q在有限自由立方图满足完整rho帽，全实R>=1常数共同；无限观察法通过未由此获得。

### 1.3 NGL：原单条记录的低频中心化费用

[原主稿](../work/native-gaussian-low-frequency-kernel-payment.md)、[完整审票](../work/native-gaussian-low-frequency-kernel-payment-full-review.md)、[作者实际接收](../work/native-gaussian-low-frequency-kernel-payment-author-acceptance.md)、[root采用](../input/native-gaussian-low-frequency-kernel-payment-root-adoption.md)。

这条law是原单sourced integer current的完整marked odd记录，保留mu=1_S/N、原事件E、p=Q_R(E)、原中心m_E和同一N^-2。以g_R=w_R/sum w_R，L_R=g_R*G_c、H_R=G_c-L_R定义两个PSD forms，得到
\[
0\le\mathcal V_R^{\rm lo}(E)\le8e^{3/8}p
\]
对所有实R>=2成立。Gaussian Poisson乘子在(0,1]，所以这里是平滑频率分解，不是相互正交的sharp投影；高核在空间可带符号。全部onsite与随机分母保留。

每个固定A/R球有C0 C_*exp(A²/2)p的原归一化谱方差界；不能令A无代价趋无穷。原完整热RN仍含(V_{R,u}/V_R)e^{uM}kappa_u(S)，原临界核、中心、事件不换成辅助law自己的量。原低谱任意near子窗<=C0p，窗外沿用旧小尾；高谱near-window仍未付。

已付低频甚至适用于任意随机概率电荷，因而没有新支付native shape高频几何。原完整费用仍夹在V_hi-C_Mp与V_hi+C_G+C0p之间；这没有改善NOM完整尺度费。先固定R的complete-record TV，再每个有限u的辅助通过、非负积分，最后全部实尺度，限序保留。

## 2. 三个真实闭环及来源边界

| 链 | 数学作者 | 唯一完整非作者非盲审者 | root实际五核心/含守卫 LF | root新票 |
|---|---|---|---:|---:|
| CPE | source_split_review | root | 1016 / 1124 | 0 |
| ROT | repeated_sector_bounds | overlap_subdivision_review | 1181 / 1276 | 0 |
| NGL | overlap_subdivision_review | repeated_sector_bounds | 1027 / 1070 | 0 |

CPE的1票就是root已完成的唯一完整审票，本表最后列指后续采用不加票。三链均先完整作者freeze，再指定完整审者，再最终票/delivery、作者本人全文读取实际接收，最后root亲自核读采用。ROT/NGL双方分别先交自己的最终审票，再打开自己候选的最终票；没有形成票或证明交换。0必改、0blocker、0patch，不把历史交叉角色伪称盲审。

Root三采用最终全文自读分别67 LF c8b2fe、64 LF c0a3e1、78 LF 5abc03；04:04:34 UTC实际末守卫分别167、40、123路径0差异。主稿/freeze/最终票/实际接收及所有旧字节原样保存。大JSON只作全量解析/身份核验，不冒称全部底层正文已读。每位actor的真实阅读不互相继承。

Root新来源包括RP补齐166–266、RNI68–222、CPH全284、CCS采用101及主稿部分、NGP旧采用95；既有CCS/RDE/TSD/TCI/NGP/NKA完整闭环按明确原范围复用。官方DSS v3窄读仍为batch41的finite setup/Theorem1.1/Cor1.3和短推导，不冒称重审整篇；NGL经典谱论在正文解析，MMS保留旧官方ADC v4窄读。所有精确对象、保护源和发布映射见[本批来源](../input/source-42.json)。旧未闭合或形成历史只是身份存档，不因复制成为定理。

## 3. 当前远端main与平等unit导航

本批只读导航固定main **32788b3938e140caaa23b3b9cd8ef5a00e78824c**。相对本unit第41批ce1c5e8b，有7提交77路径，完整compare未截断；all14 unit目录同等对待，own仍91812007，AGENTS保持原0f0b092d，AGENTS2仅元数据。详见[导航](../input/batch42-navigation-32788b39.json)。

Root直接全文读取两个报告共172 LF：3.3.5 batch66的72 LF说明均匀K2,n全率三阶常数6及重复槽补偿互异负项；3.3.10 batch48的100 LF给停止证书的全实尺度传递，仍需统一正首达概率。本批没有读完其全部候选/审票/接收，故仅导航，没有新的peer整链采用。它们的地位由假设/证明/来源决定；不以unit编号赋予优先等级。

## 4. 发布与继续推进

第41批实际提交[ce1c5e8b](https://github.com/TheorySwampland/ising-model/commit/ce1c5e8b640780f2c01778a1b8649baa62e2ddd7)，944文件及34目录均经实际远端读回与本地身份核对；该次曾有一次create_blob连接断开，同一不可变blob重试成功，fresh ref正常。没有可用缓存清理接口，也未声称清理缓存。本批fresh plugin读正常，将再刷新最新父提交，用expected_sha和force=false写入，再实际读回；此报告不预称未来成功。

只修改本unit；本批以前943个非README文件保持，README从第四十一批开始的历史原字节保留，其他13unit及共享项取实际最新父提交。没有数学计算程序、数值实验、CAS、模拟、枚举、received helper、Git CLI或AGENTS2正文读取；uv只用于自写文字/路径/时间/JSON/hash/复制管理。

继续针对原实际统一费用、完整三异tensor及原native高频推进，已冻结CFO另审，未闭合形成稿不并入本批。原目标仍要求固定c>0、Delta_sigma在(1/2,1)、全部正实mesh下降、唯一实S-prime非Gaussian场、全部实Schwartz混合矩、规范纯幂两点、完整标量OS/clustering、分离核光滑及所有有限像Möbius/SCT。尤其原规范化第四幅度统一正下界尚未付清，Gaussian探针和有限图估计不缩小原题。
