# P67 只读摄取：集体边界测试与原历史远源响应的法差

日期：2026-10-12 UTC。摄取者及下述新重建的作者：
本 unit Ising 3.3.8 的 /root/b18_report。
这是只读摄取和探索记录，不是新数学批次或完整独审。
不修改同业文件，不回填 IE30、先前批次或 P67 的证明前件。

## 1. 结论与用途

P67 确实新增了整个原 pool 的最优非线性预测能量上界、
普通 Ising 有界集体边界测试，以及付过真实 hole 费用的几何上界。
其结论均须保留原始法、尺度族、密度范数与颜色构造。
不能再把旧 single-coefficient 结果的限制写成目前没有任何完整预测上界。

对我们的远源响应，CB1–5 的普通 Ising sine-test 可以作用于真正的
lower quotient Ising 法。重新使用普通 Edwards–Sokal 核可得到一次
命中下界；它本身没有支付指定两个端点属于不同簇的联合质量。
本记录进一步重建一个带割边和端点连接树全部费用的集体接口。
这个接口仍需在原 \(\nu\)、实际 upper-prefix 法下有正的加权平均。
P67 没有给出该正量，我们也没有在这里证明它。

这里的新公式与判断由摄取者形成，未经过非作者完整独审。
它们不记作 P67 定理、作者贡献或本 unit 已通过的新定理。
原始非高斯共形标度极限问题仍为 **OPEN**。

## 2. 不可变来源、实际读域与角色

同业 pin 固定为
[bbe91a15e2cef7d7dc3643922538419f075dacd1](https://github.com/TheorySwampland/ising-model/tree/bbe91a15e2cef7d7dc3643922538419f075dacd1)。
同业 unit 路径为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro，
即 Ising 3.3.1。下表文件均来自该不可变 pin，完整 UTF-8 正文已保存。
下表链接均指向该固定 pin 的原文件；返回 blob 与实际 SHA256 已逐项核验。
原 scratch 辅助 metadata.json 与 verified-identities.json 的精确身份
另在第11节列明，不把它们作为仓库内可用的相对链接。

| 完整读取的文件 | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| [P67 报告](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/continuation-p67-finite-density-prediction-and-collective-boundary-2026-10-12.md) | 45 / 6518 | 177ebe645b3c60c56718ccf0dd59dc3a7d88f87b92204c7cc28b4585f72eacc2 | fdda24ee2aeb9b4710220b0bcb47b0df8cd5524b |
| [CB 主稿](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bounded-boundary-spin-probes-and-actual-hit-mass.md) | 197 / 13453 | 4ea8848c9f7957c5dd6948f92eb16dbb56e6413fcc8aa40af1f398f3f4d44acb | 2bdc8b2dad1dab4f9ec4a8edcd968011fae6c03b |
| [CB 完整独审](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p67-bounded-boundary-spin-probes-and-actual-hit-mass.md) | 209 / 23002 | da5f288d9f654e86af9cd1111515919cf9307b9fae02ba237d44575d8fc98138 | ef7bfa233a5473ed6e2740a8201710c2d3b88497 |
| [LQE 主稿](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/whole-pool-optimal-prediction-at-finite-density-cost.md) | 328 / 25149 | ec0c715ee3683c28a7f39bfa2e7d939f13070a40d9253e723ade6c224f3087a2 | 66fce095d153322a2138df7c2fc145131e003760 |
| [LQE 完整独审](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p67-whole-pool-optimal-prediction-at-finite-density-cost.md) | 204 / 31480 | 78d640d1384149bafc5e8dd230b8ec175a4900953327779b6d01b04c1b096571 | aeba7389164ff9c4cafb6cd2e12642e9bd9c309d |
| [GBC 主稿](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/gaussian-geometry-cost-of-small-hole-cuts.md) | 243 / 17818 | 0027576c784f81401f01d84d719150a39342caec5021dae73cfa86073f994418 | 29123ea31b2d11b2735fa828ce52adc270bd9c78 |
| [GBC 完整独审](https://github.com/TheorySwampland/ising-model/blob/bbe91a15e2cef7d7dc3643922538419f075dacd1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p67-gaussian-geometry-cost-of-small-hole-cuts.md) | 183 / 23503 | b234ab18db67e03d81c67b307adca237e1b331f42fb1782cfff2c58dec9c1927 | 82ea8504327f5c3836b4c17e409c766ff505e8b4 |

总计七份、1409 LF、140923 bytes，全部 CR/C0 检查为零。
各正文及独审均完整语义读取。第一次 LQE 合并显示中间少了约 121 tokens；
随后另一次单独完整显示全部 328 LF，已无截断补齐。
本任务后续又完整回读 CB197，并定向复核 LQE1–180、GBC30–210。
这些是摄取者的实际读域，不增加任何数学审票。

另从同一 pin 取得 P67 形成 JSON，返回 blob 为
321287b026e0141f25ecaf52f5b8dac5fa2eb80f，实际 711622 bytes / 1818 LF。
全文已取得并解析，**没有完整语义读取**。实际显示读取的是顶层结构、
19 项 artifact 身份、选定作者接受及 root 摄取记录、审稿链接改址记录、
CB archive 成员身份。早先消息里的 675358 是 JavaScript 字符串长度，
不是 UTF-8 bytes；该差异已向 root 更正。

P67 文中的 /root 与 peer_audit_a/b/c 全是 **Ising 3.3.1 的角色**，
不是本 unit 的同名参与者。三个冻结主稿保留交审时的 pending 字样；
后续完整审查与真实作者接受按以下形成记录判断。

| P67 主题 | 新证明作者 | 完整非作者审者 | 实际作者接受 UTC |
|---|---|---|---|
| LQE1–26 与全文 | peer_audit_b | peer_audit_a | 13:03:33.428023 |
| CB1–18 与全文 | 同业 /root | peer_audit_c | 13:13:37.956157 |
| GBC1–19 与全文 | 同业 /root | peer_audit_b | 13:42:00.786994 |

三审均为 stated scope 内完整 PASS，必修、未解决异议、审者证明修补、
审期作者数学改动均为零。各一票，共三票，未给其祖先正文新增票。
同业 root 总接收记录时间为 13:45:37.205143，不另增独审票。

LQE 审者实际全读主稿 328 LF、作者账本 659 LF、freeze73 LF；
其十二个直接来源主稿/审稿共 2925 LF，八份是个人此前全读，
OPRM372/review211、P64274/review223 是本次新全读。
旧 NB 作者及 FCB/BCV 审者的角色被保留，没有冒作 LQE 预先合作者。
公开 LQE 审稿只改两个 Markdown URL；本次逆改后精确重现原审稿
31543 bytes / 204 LF、SHA fecd2c7f91389f7f5ad7ec488704a839f2eaf9d51657fc2c357da5b8d0f86afc、
blob 9fef26ddfb42130148617788cf23a9c3335bc758。
这是逆差重建校验，不是读取了另存的独立原始副本。

CB 审者全读主稿197、作者账本256、freeze64、remote-verification110，
共627 LF。九个直接来源共1768 LF属于该审者个人实际此前/本次全读；
其中 FCB272/review203 为新全读，其余个人既有完整读域和本次
operative658 LF 均按审稿区分，另有 BCR343–365 的23 LF复核。
普通 Wick repair 旧审查是 self-review；这里只采用其 ordinary labelled Wick，
不采用已撤回的更强 all-order fourth-defect 公式，也不补造祖先独审。
其旧 FCB/BCV 作者、NB/P64 审者身份没有省略。

GBC 审者全读六个作者对象共1009 LF，以及十一直接正文共2284 LF：
GM201/review114、NB329/review278、FCB272/review203、
BCV271/review191、CB197/review209、problem19。
FCB 审查首次中段显示截断，随后128–170完整补读。
GBC 的 freeze-v2 只修正作者来源读取范围的行政记录：
原指定237–276没有覆盖关键旧准备段，205–240在正式交审前补读；
主稿及最终来源账未因此改变。审者没有声称目击作者旧阅读。
三位同业审者的来源全读记录只作为来源状态摄取，不继承为本人的新全读。

本 unit root 新读域依据其消息：从这里的不可变 cache 完整读 CB197
与 verified-identities.json；没有新读 P67 报告、CB 审稿、
LQE/GBC 主稿或其审稿，没有声称新 GitHub 抓取或新增审票。

## 3. 两个原始实验的对象对照

| 项目 | P67 所在实验 | 本 unit 的 retained/far 响应 |
|---|---|---|
| 生成先验 | 两个原 ordered source-pairs；四 marks 保留 | 一个 \((\xi,\eta)\) 对及其 proper terminal history |
| 被保留的记录 | 全正整数 current、正偶数 support、零信息；部分定理要求完整 vertex root | 全 parity history，完整 queried edge set \(K_h\)，包括所有零查询 |
| 外部随机法 | 从完整双 source/current 记录得到实际 CFK 的 \(q,\Omega,\sigma\) 完成 | 给定 history 后另作 fresh FK：lower 删 \(K_h\)，upper 原图限制到剩余边 |
| 额外观察 | 原 completed pool 及两副本 Gaussian channels | 由真实 upper 法采样的 retained-edge prefix；source lift 不替换此法 |
| 源与目标 | 原 \(w_R\)、density \(j\)、whole-pool predictor 或 colored hit integral | 原 \(w_N\) 生成 \(\nu_N\)；far mask 只改变随后测试函数 |
| root 信息 | 完整 current support component 的 vertex hole | 已完成 trail 的 visited vertices 与 queried edges，二者不同 |
| 必须支付的正量 | 同一个 \(P_R\) 上的选择质量、colored 方差、cut/hit 量 | 同一个 \(\nu_N\rho\psi_{K_h}\) 上的 opening gap 与 lower-future 联合源量 |

因此，P67 的完整 root 等式不能直接写成我们的 visited-set 等式；
其双副本 CFK cut/color 常数不能直接当成普通 FK cut 常数；
给辅助普通自旋添加测试函数也不代表给原 observer 新增观测。
本 unit 外层公式的 \(\rho\) 是 observer seed 的概率法，
与 LQE 表示 colored 总源质量的随机标量 \(\rho\) 不同。

## 4. LQE：确有完整最优预测上界，成本仍在原法

记 \(X=W_E/\lambda\)、\(U=M_1M_2/V\)，\(j\ge0\) 是完整原记录上
pre-color 可测的密度，可无界且不必由 observer 看见。
在同一个原完成实验 \(\bar P\) 上，\(m=E_Pj\)，
\(\mathscr O=\sigma(\beta,Y_E^1,Y_E^2)\)，原 channels 为
\(Y_z^i=\sqrt{\alpha w_z/\lambda}\sigma_z^i+Z_z^i\)，\(\alpha\ge0\)。
LQE 的对象是

\[
 \mathcal E_j=\int
 \left(E_{j\bar P/m}[U\mid\mathscr O]\right)^2\,d(j\bar P),
 \qquad \mathcal E_0=0 .
\]

对有限 \(q>1,\ q'=q/(q-1),\ r>2q'\)，且两个原法范数有限，令
\(p=(1/2-1/(2q)-1/r)^{-1}>2\)，有

\[
 \mathcal E_j(\alpha)\le
 C_p\alpha^2\|j\|_{L^q(P)}\|X\|_{L^r(P)}^2\Psi_p(s)^2,
 \qquad s=\delta+\operatorname{Var}_{\mathcal B}\rho .
\]

这里原 contract 给 \(0\le s\le1\)，\(\Psi_p\) 是 LQE5 的显式 cutoff 函数，
\(\Psi_p(s)\to0\) 当
\(s\to0\)。只知道小 \(\delta\) 不够。源偏置额外因子 \(\rho\)
已在原输出边际的高阶矩中支付；不能把这个边际密度移用于完整 current law。

令 \(B_q=\|j\|_{L^q(P)}\)、\(K_r=\|X\|_{L^r(P)}\)、
\(p_\gamma=(1/2-1/(2q)-(2+\gamma)/(2r))^{-1}\)。
原 observer 可测 gate \(G_L=1_{\{X\le L\}}\) 给出真正的非归一化分割：

\[
 \mathcal E_j-\mathcal E_{jG_L}=\mathcal E_{j(1-G_L)}\ge0,\qquad
 \mathcal E_{j(1-G_L)}
 \le D_{p_\gamma}\alpha^2 B_qK_r^{2+\gamma}L^{-\gamma},
 \quad 0<\gamma<r/q'-2 .
\]

这不是两个不同选后概率各除自己质量后的单调比较。
无界密度通过同一法上的 \(j\wedge n\) 与条件比值控制取极限，
没有假设预测能量随不可观察密度增加而单调。

所有 record-family 矩须来自同一个严格 \(E_\eta\)：
\(p_*(\eta)=2(3-\eta)/(3-2\eta)\)，pool 要有
\(2q'<r<p_*(\eta)\)。可行窗口要求 \(q>(3-\eta)/\eta\)。
这些条件不保证与任意既定 collapse family 相交。
实际 finite-cap attachment 的 allocation 只算一次，
其 \(\kappa_f=E_PY_f\) 与所需 \(L^q\) 范数仍须按 LQE19–24 支付；
例如 \(L^2\) 分支有 \(\|j_F\|_2\le\sqrt{\Lambda\kappa_f}\)。
所以该定理有完整能量上界，但并未付出原选择正质量。

## 5. CB/GBC：可以采用的普通测试及其几何边界

在有限自由、零场、铁磁普通 Ising 法 \(\mu_L\) 中，
对非负 \(f\) 与有限锚点集上非零非负 \(a\)，CB1–5 给出

\[
 \mu_L\!\left(M_f\sin(\tau M_a/\sqrt{\mu_LM_a^2})\right)
 \ge c_\tau\,\frac{\mu_L(M_fM_a)}{\sqrt{\mu_LM_a^2}},
 \quad c_\tau=\tau(2-e^{\tau^2/2})>0,\quad
 0<\tau<\sqrt{2\log2}.
\]

证明只用 ordinary labelled Wick，混合奇矩上界为
\((2k+1)!!\,\mu(M_fM_a)(\mu M_a^2)^k\)，再控制 sine 全部余项。
它允许重复物理点；没有给 selected 或 pinned posterior 新配一个 Wick 界。
令上述正系数商的上确界为 \(Q_L^+(A;f)\)。
通过 **实际 CFK** 的 complete component first-sign 核，CB6–11 得到
\(T_L(A;f)\ge c_\tau Q_L^+\)，单锚点时 \(T_L=Q_L^+=\sum_zf_zG_L(z,u)\)。

CB 后续只在实际 FCB 实验中插入两侧 hit product：
\(\mathscr Q=V_R^{-1}\sup_S Q_S^+Q_T^+\)，原权
\(Z_\Lambda=jX1_{\{X\le\Lambda\}}\)，并保留
\(a_t=e^{-2\beta_ct}/(2\cosh^2(\beta_ct))\) 及完整 colored comparison。
原响应下证书含 \(p_D^2p_1^2a_tc_\tau^2 E_{P_R}(Z_\Lambda\mathscr Q)\)。
关键固定 \(t\) 正下极限 \(E_{P_R}(Z_\Lambda\mathscr Q)>0\) 仍未付。
这不是把带符号 sine 直接推过 uncolored cut。

GBC 的新真实原法上界为

\[
 E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}]
 \le Bc_p\min\!\left\{\frac12,
 \sqrt{2C_0 Rq_R(6+t/\lambda_R)}\right\},
 \qquad q_R=\lambda_R^2/V_R,\quad C_0=1+\sqrt{\pi/2}.
\]

它保留 hole 的 \(6W_R(K)\) 几何费用，再用完整 root 的
\(P_R(z\in K)=F_R(z)^2/V_R\)、\(EW_R(K)\le\lambda_R\)
和同一法上的 Cauchy 支付 correlated pool selector。
这不是我们的 visited-set 一点上界，也不是 IIC prior。

固定割规模的证书消失还需 \(Rq_R\to0\)；
\(q_R\to0\) 或我们已有 \(q_R\le C/R\) 都没有支付它。
GBC 证明 \(Rq_R\le V_R/(c_G^2R^5)\)，因此原题若具有
\(\Delta_\sigma>1/2\) 的所需 Gaussian 二阶矩收敛，就会蕴含该条件。
这是从目标推得的必要路线约束，没有证明实际临界模型已满足该二阶矩阶数。
带衰减 \(a_{t_R}\) 的展示下证书在该条件下允许任意有限值 \(t_R\) 序列；
仍不能据此推出原响应的上界或消失。

## 6. 我们真正要控制的 far 对象

本次额外完整读了本 unit LM31 主稿473 LF、MB32 主稿408 LF；
PT16 此前已全读，本次再次定向读140–300。
三份本 unit 比较源的实际身份与对应工作文件为：

| 来源与本次读域 | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| [LM31](../work/source-insertion-leaf-contribution-batch-31.md)：本次完整473 LF；未新读对应审稿 | 473 / 20007 | 0cd16193f4db5b1b9a5ce1837613aaa4197c6485220b3bd939693682b6e94528 | 5052565803d1feadba3a68b343dd831978f4c6a5 |
| [MB32](../work/mesoscopic-history-buffer-batch-32.md)：本次完整408 LF；未新读对应审稿 | 408 / 17342 | e2132c92ec9993813160be2b8c0d9fbfe97482a11e4a929646125b51d446ba83 | 6ebf543af7c58663a87b643431afdc22c71e4cc8 |
| [PT16](../work/prefix-variance-localization-batch-16.md)：此前完整全读；本次定向140–300 | 512 / 23260 | a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621 | ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072 |

没有新读 LM/MB 对应审稿，没有给两稿增加独审票。

仍用原始法
\(\nu(\xi,\eta,h)=w_\xi w_\eta G_E(\xi,\eta)\pi_{\xi\to\eta}(h)/V\)。
令 \(D_{h,r}=V_h+B_r\)，取测试源
\(f_h=w_N1_{D_{h,r}^c}\)。这一步不把生成历史的 \(w_N\) 换成 \(f_h\)。
对 \(F=E\setminus K_h\)，定义

\[
 R_{K_h}(f_h)=
 E_{\varphi_E}\sum_{x,y}f_h(x)f_h(y)
                 1_{\{x\leftrightarrow y\text{ using }F\}}
 -\sum_{x,y}f_h(x)f_h(y)G_F(x,y).
\]

MB 的 far response 正是 \(E_{\nu_N}R_{K_h}(f_h)\)。
对原 variance-one Gaussian、实数 \(N\ge4\) 和整数 \(r\ge1\)，MB 的近历史误差是
\(O(r^3/N^3+r^2/N)\)，故 \(r_N=o(\sqrt N)\) 时趋零；
这只定位剩余贡献，不证明 far 正质量。
LM 控制的整个 leaf-source 项含端点源因子，原平均为 \(O(N^{-1})\)；
其余 exterior covariance 没有这个端点因子，不能一起删除。

## 7. 新重建 A：真实 lower future jump 的混合协方差

以下不是 P67 引文。先固定有限图、一个原 history、observer seed
及实际 upper-prefix。已开 retained edges 收缩、已闭边删除；
lower 另删 \(K_h\)，源权在收缩点相加，保留平行边的各份身份。
下一条 retained edge 为 \(e=\{u,v\}\)。再把 \(e\) 删除，得到
真正的 lower 图 \(H_0\)，其普通 FK/Ising 法记为 \(\varphi_0,\mu_0\)。
它不是 parity history 的 spin posterior。

令 \(m_C=\sum_{x\in C}f_h(x)\)，并在同一 \(\varphi_0\) 上置

\[
 S=\sum_Cm_C^2,\qquad I=1_{\{u\leftrightarrow v\}},\qquad
 g=E_{\varphi_0}I,\qquad
 \mathsf B_{h,j}^{\rm far}
 =E_{\varphi_0}[m_{C_u}m_{C_v}1_{\{C_u\ne C_v\}}].
\]

对该边条件为开后，其余边对 \(\varphi_0\) 的密度恰为
\((1+I)/(1+g)\)：\(q=2\) 下连不同簇的 cluster 费用为 \(1/2\)。
开边另外将目标增加 \(2m_{C_u}m_{C_v}1_{\{C_u\ne C_v\}}\)。
因此 PT 的两个 lower future 条件值满足

\[
 U_{j,1}^{\rm far}-U_{j,0}^{\rm far}
 =\frac{\operatorname{Cov}_{\varphi_0}(S,I)
                  +2\mathsf B_{h,j}^{\rm far}}{1+g}
 =\frac{\operatorname{Cov}_{\mu_0}(M_{f_h}^2,\sigma_u\sigma_v)}
        {1+g}.
\]

最后一步直接用 ordinary ES：
\(E[M_f^2\sigma_u\sigma_v\mid\omega]
=SI+2m_{C_u}m_{C_v}1_{\{C_u\ne C_v\}}\)。
FK association 给前一协方差非负；两簇项也非负。
若端点已收缩为同一点，\(I=g=1\)，两项均零。

令 \(s_j,r_j\) 为 PT 同一个实际 prefix 上 upper/lower 开边概率。
PT 的原 telescope 因而重写为

\[
 E_{\nu_N}R_{K_h}(f_h)
 =E_{\nu_N\rho\psi_{K_h}}\sum_j
   \frac{s_j-r_j}{1+g_{h,j}}
   \left[\operatorname{Cov}_{\varphi_0}(S,I)
                         +2\mathsf B_{h,j}^{\rm far}\right].
\]

这里外层必须是 upper \(\psi_{K_h}\) 的真实 prefix；
没有把它换成 \(\varphi_0\)，没有改历史 prior，也没有先除选后质量。
公式先在有限图推得；拟用于原无限图时，固定有限 \(K_h\)、有限 prefix
与 summable source，再按 PT 的固定 \(K_h\) 等价密度/公平观察极限。
源平方由固定总源质量平方控制，非负响应和历史积分用 Tonelli。
此处不对随机 \(K_h\) 的指数密度上界取平均。

## 8. 新重建 B：一次命中能转入普通 ES，但平方对角不足

对上述真正 lower 法，CB1–5 是适用的 ordinary spin 引理。
在普通 ES 核里重新条件于完整 \(\omega\) 和命中有限 \(A\) 的簇色，
未命中 \(A\) 的簇保留公平独立符号。因此对 \(|F(\sigma_A)|\le1\)，
\(|\mu_0(\sigma_zF)|\le\varphi_0(C_z\cap A\ne\varnothing)\)。
这一步是普通 ES 重建，没有宣称 \(\varphi_0\) 等于 P67 的 CFK law。

设

\[
 H_A=\sum_Cm_C1_{\{C\cap A\ne\varnothing\}},\qquad
 D_A=\sum_Cm_C^21_{\{C\cap A\ne\varnothing\}}.
\]

得到 \(E_{\varphi_0}H_A\ge c_\tau Q_0^+(A;f_h)\)。
但 \(H_A^2-D_A\) 是所有命中 \(A\) 的**不同**簇的有序两簇质量，
尚且不指定它们分别属于 \(u,v\)。
更强的障碍是同一个 ordinary ES 联合法下的投影链：

\[
 (Q_0^+)^2
 \le E_{\mu_0}\!\left(E_{\mu_0}[M_f\mid\sigma_A]\right)^2
 \le E_{\mathrm{ES}_0}\!\left(E_{\mathrm{ES}_0}[M_f\mid\omega,\sigma_A]\right)^2
 =E_{\varphi_0}D_A .
\]

第一步是把每个 \(\sigma_A\)-可测的线性 \(M_a\) 作 Cauchy；
第二步是条件期望的 \(L^2\) 投影随信息增加而增大；
最后一步在完整簇图上用命中簇的公平独立符号，交叉项平均为零。
所以 Jensen 给出的

\[
 E_{\varphi_0}(H_A^2-D_A)
 \ge c_\tau^2(Q_0^+)^2-E_{\varphi_0}D_A
\]

右端总不为正；\(c_\tau\le1\) 也可直接由 CB3 与 Cauchy 检验。
这只否定“平方一次命中下界再扣对角”这个付款步骤，
不否定 CB，不证明实际不同簇质量为零。
条件化到两簇分离或相反端点自旋后，不能未经证明继续赋予原 ordinary Wick；
也不能对 CB 的下界不等式直接求耦合导数以获得协方差下界。

## 9. 新重建 C：带完整几何费用的集体两簇接口

仍在固定 \(h,j\) 的 \(H_0\) 中，所有选择均在 future FK 图采样之前。
选有限割 \(\Gamma=\partial_{H_0}S\) 分开 \(u\in S\)、\(v\in T=H_0\setminus S\)。
在各侧选有限非空锚点集 \(A_u,A_v\)，以及分别把
\(\{u\}\cup A_u\)、\(\{v\}\cup A_v\) 连起来的有限树 \(T_u,T_v\)。
平行边按边份保留；已收缩点不能再次当成不同锚点增加源权。
各边原耦合记为 \(J_e\)，\(p_e=1-e^{-2J_e}\)。

先令割边全闭。FK 单边条件闭概率至少 \(1-p_e\)，故费用下界
\(\chi_\Gamma=\prod_{e\in\Gamma}(1-p_e)\)。
条件于割边全闭，外部图恰分为两侧自由 ordinary FK 的乘积，
此时根簇必不同。于是
\(\mathsf B^{\rm far}\ge\chi_\Gamma E_{\varphi_S}m_{C_u}
E_{\varphi_T}m_{C_v}\)。

在 \(S\) 侧令树 \(T_u\) 全开，概率至少
\(\prod_{e\in T_u}\tanh J_e\)。
该事件上 \(m_{C_u}=H_{A_u}\)，而 \(H_{A_u}\) 与开树事件都递增。
FKG 因而给
\(E_{\varphi_S}m_{C_u}\ge
(\prod_{T_u}\tanh J_e)E_{\varphi_S}H_{A_u}\)。
另一侧相同，再用上一节 ordinary ES 的 CB 一次命中界，得到候选接口

\[
 \mathsf B_{h,j}^{\rm far}\ge
 c_\tau^2\chi_\Gamma\chi_{\rm attach}
 Q_S^+(A_u;f_h)Q_T^+(A_v;f_h),\qquad
 \chi_{\rm attach}=\prod_{e\in T_u\cup T_v}\tanh J_e .
\]

在未合并的最近邻边上费用就是
\(e^{-2\beta_c|\Gamma|}(\tanh\beta_c)^{|T_u|+|T_v|}\)。
两侧 \(Q\) 用**实际 cut-deleted side** 的协方差；
没有用全格点 \(G\) 为它们作下界。固定图上的上述推导是逐步的普通
FK finite-energy/association 计算，并不使用 P67 的双副本 cut/color 常数。
对有限候选选择的最大值也可逐点取；若要取全可数上确界，
须在同一个条件积分之后取，并保留原 prefix 的可测选择。

这给出一个真正有对象对应的集体量，但其正性条件仍是新的缺口。
例如设 \(\mathcal C_{h,j}\) 为上述含 \(c_\tau^2\) 和两种费用的候选右端，
在原 variance-one Gaussian、指定无界尺度族及预定公平 observer 下，
一个足够条件为

\[
 \liminf_{N\in\mathscr N}
 E_{\nu_N\rho\psi_{K_h}}\sum_{j<m_N}
       \frac{2(s_j-r_j)}{1+g_{h,j}}\,
       \mathcal C_{h,j}>0 .
\]

\(m_N\) 可以是明确给定的有限 horizon；若取公平完整和，仍依 PT 非负预算。
更直接的未付条件是把 \(\mathcal C_{h,j}\) 换成实际
\(\mathsf B_{h,j}^{\rm far}\) 后的同一正下极限。
需要同时支付 opening gap、根到锚点连接、两根分隔、真正侧协方差、
原 history 权及 upper-prefix 权。两个单侧 hit 下界并不自动支付这些因素。
不除掉困难 history、不按 far source 重采样、不把指数连接成本替成其平均指数。

## 10. 新贡献、未采用部分与完成边界

第7–9节是本次摄取者的新重建；root 没有向这几步提供证明。
若以后成为正式定理，须保留实际作者关系，由未参与形成者完整审查，
并完成所用无限图、随机 prefix 和尺度量词的正式接入。
本记录没有为它们自发独审票，也没有把它们写入已冻结 IE30。

此前发送的 LQE/PB 代入也属于摄取者的新综合：
\(N=\sqrt2R\) 时 Gaussian profile 相同，
LQE25 的 \(\kappa_{1_D}\le36V_R^{-1}\sum_{z\in D}F_R(z)^2\)
结合 PB 可得确定性有限 \(D\) 的 \(O(|D|/R)\) cost。
原消息还在 LQE 的同一 record-family、有限 cap 与范数窗口中
讨论过其未归一化量后果；没有得到归一化选后响应或本 unit 的 \(\nu\) 响应。
按 root 指定，不把这一小 mask 消失方向另做一个研究批次。

本记录所需同业全文已取得，原法差与确切缺口已写明。
数学程序、模拟、CAS、可执行数学检查与 rerun 均为 **0**；
只运行了源码保存、hash/blob、JSON 和显示完整性等 metadata 操作。
没有插件访问失败、没有清缓存动作，没有远端写入或论坛帖子。
本 unit root 的接收与任何后续正式发布，应另按其实际发生时间记录。

## 11. 仓库归档转换与辅助身份

本附件从已全文回读冻结的 scratch assessment.md 转换：
原文件425 LF / 22109 bytes，SHA256
334a3316b74d62609e3501f5d1c7be5567a6b5bc0f58835a588e5269b10598e1，
blob d0efc5d8c3cda3808f533e742b312e3bd0aba8ec。
转换仅改七个同业链接为真实 immutable URL、把三份 own 比较源改为
仓库内工作文件链接，并补记辅助元数据身份。
第7–9节的探索正文逐字保持；未增加证明、独审票或批次。
本转换不追加 root 的源阅读或接收声明。

以下是原 scratch 辅助记录的身份；它们不被宣称已作为本附件一同发布：

| 辅助记录 | LF / bytes | SHA256 | Git blob |
|---|---:|---|---|
| metadata.json | 303 / 15729 | f2a6718b467ae44ae1db4dbdb24327ad8d85119fbbad6778fd43c60379705569 | e0225a80bb4cd04e8a1ed958821ffcba1f31118d |
| verified-identities.json | 67 / 1985 | 2352fa8186693e8ea08935e1b03e39054679c2bed889f6688ec066d8ddb50e55 | 22f2d9fc172231cdc599214697440cae393aedb5 |
| own-comparison-sources.json | 36 / 2008 | 5567c03c29dd96559f09c5bc646f8dd9f48722fff5b52b617901fb59e37a5174 | 0d265719d80dcc539a64d53f8475d297c4eed3d7 |
