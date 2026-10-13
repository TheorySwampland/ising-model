# NGL-author-v1：原同记录低频中心化能量的 root 范围采用

Ising **3.3.9**，2026-10-13 UTC。数学作者 /root/overlap_subdivision_review；唯一完整非作者、非盲审者 /root/repeated_sector_bounds；root采用者 /root（Lacia）。**采用全部NGL1–24、所有未编号证明/退化/来源/限序、完整freeze及实际作者接收。新增0票；本链总计1张完整票，0必改、0blocker、0候选patch。**

## 1. 原件身份与root真实阅读

根目录 /workspace/scratch/8adc72944d9b/，共同stem native-gaussian-low-frequency-kernel-payment；均0CR、0NUL、finalLF。

| 对象 | B / LF | Git blob |
|---|---:|---|
| .md | 18518 / 291 | a838d785a138476d090ce9b205adaf46ff4c01f5 |
| -author-freeze.json | 45800 / 227 | e191db1f94fcc5cf74fd5fb48cf0092e111d9898 |
| -full-review.md | 22012 / 216 | 301d4ec13493dc24a5811925e5558082b39a128c |
| -review-delivery.json | 10126 / 215 | 9d089c876f9c6787bb3057bedb5abc209e0d925e |
| -author-acceptance.md | 9830 / 78 | 9b8bbf944eed4e7049b5012c6c08ad1ed53fa0af |

本人03:49:03.775696 UTC先核前四件（4b8f65），其后全文读main291（278cce）；freeze全227的1–85/86–150/151–190/191–227（1e2455/0c530c/7f9fb7/bf1859）；review全216的1–115/116–216（d059c6/912076）；delivery全215（4f69fd）。实际作者接受正式交付之后，本人03:58:58.328495 UTC先核接受和review-finalguard（8a7d92），再一次全文读取接受78和guard43（bfe3e7）。五核心1027 LF，加guard为1070 LF，全部完整无截断，不用hash代读。

作者在其ROT最终票正式交付之后才于03:45:14.922752 UTC首次核NGL最终票；review216全文0a0d22/c70beb、delivery215全文75aa04、guard43全文683fc0，随后接受78全文294d4e，03:49:07.664101 UTC末核254旧描述符/122旧路径加接受123路径、12嵌入hash0差异并正式交付。此为作者自己的真实接收，非root代签；审者后来回读接收增加0票。

写本采用前本人04:00:12.485970 UTC（e81b0f）核254描述符、121路径0差异，batch42-ngl-root-preadoption-guard.json。这里与作者保护其无关ROT票的路径数不同，不混为同一清单。1219 LF行政JSON全量解析/核hash不称新全文阅读所有底层正文。

## 2. 同一原native记录、同一随机分母

本稿law是原临界单sourced integer current的完整marked odd记录，沿用全Gaussian源、原无限G_c、lambda_R、V_R和原事件E。它不是另一source-plus-vacuum Pi/Gaussian-observation law。mu=1_S/N与条件中心m_E来自同一原记录，p=Q_R(E)，p=0另取零；同一随机N^-2与全部ordered/onsite保留。

以W_R=sum w_R、g_R=w_R/W_R定义L_R=g_R*G_c、H_R=G_c-L_R。有限PSD和G_c(0)=1给概率Herglotz谱测度；有限Fejer构造说明无需无限ell2有界算子假设。Gaussian Poisson公式给0<ghat_R<=1，因此两个核是非负二次型，和为原核。它们是平滑谱乘子，不是相互正交的sharp频率投影；H_R(x)可在空间逐项带符号。

旧F_R<=lambda_R和全实R>=2的W_R>=e^-3/8 R³/8给
\[
0\le L_R(x)\le\lambda_R/W_R,\qquad
0\le\mathcal V_R^{\rm lo}(E)
\le C_0p,\quad C_0=8e^{3/8}.
\]
后式先展开中心化Hilbert方差，再用任意概率电荷的逐记录能量界。适用于任意随机概率电荷意味着它未额外支付native shape高频几何。没有把同记录改成两独立记录或用平均N替代分母。低核onsite为lambda_R/W_R，高核onsite为1-lambda_R/W_R，合起来仍为完整原onsite；signed中心化矩阵不逐项取正。

原NGP总量满足
\[
\mathcal V_R^{\rm hi}(E)-C_Mp
\le\Theta_R(E)\le
\mathcal V_R^{\rm hi}(E)+C_G+C_0p.
\]
CG、CM为旧有限常数，CG没有额外p因子。高频一致界因而足够，仍未支付；这里不从下界推导发散，也未改善旧NOM完整尺度费。

## 3. 固定频球、完整RN及限序

采用同一电荷平移差的H能量恒等式，系数1/2及原事件不变。Fourier方差v_R^E>=0，零频为零只在该点有效。C_*=(1+2sum_{j>=1}exp[-pi²(2j-1)²])³给准确两侧Gaussian乘子比较。每个固定A>0，
\[
\frac{R^3}{\lambda_R}\int_{|k|\le A/R}v_R^E(k)\,\nu(dk)
\le C_0 C_*e^{A^2/2}p.
\]
A不能无代价趋无穷。固定外球被高频能量保留的正下界只识别剩余范围，非新的高频上界。

完整热密度保持(V_{R,u}/V_R)e^{uM}kappa_u(S)。原K=L_R或H_R、原m_E、事件和lambda_R在辅助法中都固定。Z_K=||1_S-Nm_E||_K²，0<=Z_K<=4N²。Laplace身份N^-2=9int u exp(-3uN)du给
\[
\mathcal V_R^K(E)=\frac{9R^3}{\lambda_RV_R}
\int_0^\infty uV_{R,u}
 E_{Q_{R,u}}[1_EZ_K e^{-u(3N-M)}\kappa_u(S)]\,du .
\]
没有删RN因素、重心或原临界测试核。低频任何near子窗<=C0p，U=∞仅表示整个非负积分，不计算无限u的RN。E包含于旧正质量事件A_R时，窗外精确原法量带(1+3UN)e^-3UN，至多4pR³/lambda_R(1+3Un_R)e^-3Un_R；旧U=(alpha+4)logR/(3n_R)缩窗给旧O_alpha(R^-alpha)尾，不是本稿新总量支付。高频near-window仍OPEN。

先固定实R作complete-record TV，以固定无限临界核评价有限记录，p>0才用条件中心ell1连续；再对每个有限u>0单独通过辅助law，后用非负积分，最后变动全实R。未以有限盒平移不变性或未经证的联合极限代替。经典Herglotz/Poisson/Hilbert方差/Laplace/Tonelli保留其归属。

## 4. 来源个人读深与角色

Root旧NGP五核心1343 LF已实际完整闭合，并有自己的95 LF采用；本次另亲读该采用全文95（1d78b0），不是新重读其全部五核心。该旧NGP阶段root实际新读NKA-v2 main340与作者接收93，且为NKA原唯一完整审者；旧完整record RN、finite-first通过和尾窗按已闭合范围保留。旧NSR1–100/268–374/400–450及NMT105–139实际读域保持，没有因本稿引用声称fresh全祖先。

原MMS只用root旧官方ADC v4 https://arxiv.org/html/1912.07973v4 §5.1可见641–679、Definition2.1可见264–275的维度一般两点比较并代d=3；本次未新开论文，不导入4D triviality。NGL正文给经典谱论步骤的自足推导；没有额外外部论文全文票。

审者的NGP main/旧票/接受、NKA main等本轮实际全文读账仅属于审者。作者freeze的实际119原描述符/115唯一输入，与最终序列化main1+direct15+protected99=115再加freeze116路径为不同阶段。115LF形成便笺、旧未闭合local-chain157/free250保持身份保护和root未读正文状态，不能从归档获得定理地位。

候选完整冻结后才指定审者；双方本轮分别审已冻结ROT/NGL，全部形成互不预读。历史交叉角色和非盲身份保留，不伪称祖先无关联。作者先交ROT票再开NGL票，审者先交NGL票再开ROT票；没有相互修补。MOP实际接受的作者回读发生在NGLfreeze之后，不回填为形成来源。

## 5. 剩余原题与保存

NE7/NKA19高频近窗、完整中心化费用、原响应正下界及第四幅度仍OPEN；本稿不支付另一Gaussian-observation law的M1/全signed tensor。固定纯幂、全部实mesh、实Schwartz混合矩、唯一非Gaussian S-prime场、OS/clustering、分离核光滑及全部有限像Möbius/SCT原目标不变。

只新写本采用，随后本人完整自读并最终核身份才正式闭合；所有旧冻结字节保留。自写uv仅用于文本/JSON/hash行政管理，未用数学程序、received helper、Git CLI或AGENTS2正文。其他unit/shared只读，不预签发布。
