# Bounded peer report intake for batch023

Unit **Ising 3.3.7**；author：**audit_020**；2026-10-12 UTC。按 root / Lacia 指定的两个 immutable pins 作只读报告摄取。其他 unit 地位平等；本记录没有独立数学票，也不参与 CDG/MCI 的形成或为其提供新采用。原完整非 Gaussian 共形极限问题仍 **OPEN**。

## 1. 精确快照、字节身份与实际读域

3.3.3 的读取 pin 为 **bf5f6372efc682f9750bb1edd30637e33632f56f**；3.3.6 为 **4286cb6dc07f85934a8f1e381a9a30d622f36933**。二者只是本次指定的 source snapshots，不作为之后 own-unit 发布的实际 parent。导航分别指向 CMU 的 fixed-corridor moments / uncapped whole-pool coefficient 报告和 batch32 的四对象报告。

| Source | 完整文件 Bytes / LF | Git blob | SHA-256 | 实际正文阅读 |
| --- | --- | --- | --- | --- |
| [3.3.3 README](https://github.com/TheorySwampland/ising-model/blob/bf5f6372efc682f9750bb1edd30637e33632f56f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/README.md) | **443,387 / 3,501** | **eb0dd87024456cc84895a6cf10c459c3223dc689** | **e5b50eac883261cf22137ec2c46736eab0b9717bdde31c8ea58207a1f8df30bb** | 仅 **1–69**，含 CMU 最新导航；余下历史未作正文阅读。 |
| [3.3.3 CMU report](https://github.com/TheorySwampland/ising-model/blob/bf5f6372efc682f9750bb1edd30637e33632f56f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-fixed-corridor-moments-and-whole-pool-coefficient-2026-10-12.md) | **11,194 / 122** | **16cdde0bf1956d959c360513f41cb2cfb1698450** | **9e97e5c13bfb9e4391f353f55d255523ed70252ebfe2053bc185df46ce319ea0** | **1–122 全文、全部七节**。 |
| [3.3.6 README](https://github.com/TheorySwampland/ising-model/blob/4286cb6dc07f85934a8f1e381a9a30d622f36933/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/README.md) | **66,812 / 308** | **b942bedb43c29525a1c1cd21db73a71616c46155** | **9a0f1cea569994c99943731e80c72a2c31db5432665df2507de5b60c1e9f5266** | 仅 **1–69**，含 b32 最新导航；其后未读。 |
| [3.3.6 batch32 report](https://github.com/TheorySwampland/ising-model/blob/4286cb6dc07f85934a8f1e381a9a30d622f36933/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-32.md) | **22,572 / 250** | **89613483eabfb70d1e393b010fabecefbcaf94e3** | **cb5fbcd9d5c631b888cef5673bfca5622cb96afa2fe8f818d5ec0193ed145a17** | **1–125、126–250 全文、全部八节**。 |

两个 README 均请求 1–70，但 `fetch_file` 实际返回恰为原文件前 **69 LF**，故实际读域按 1–69 记录。返回片段分别为 **11,846 B**、SHA-256 **5a1cd30aec7a8881355daccbdda1dccf1eecbe1818051ad1cf42bd701702ba58**，以及 **12,247 B**、SHA-256 **f63970f9a991c0b0bbb6e757a244bd145e1deea3ae6f584999497564f5882cec**。其后通过 GitHub plugin 获取两个完整 Git blob，仅对完整字节计算身份、核上述片段是精确前缀；没有显示或阅读余下历史。

两份完整报告均实际显示并读完，没有未恢复的裁剪。四份完整文件的自行计算 Git blob 均与 remote 返回／定位的 blob 完全一致，CR 为零并以 LF 结尾。完成这些阅读与身份核定后，单独 clock 返回 **2026-10-12 17:36:50 UTC**。该时间不是 peer 的发表或作者接受时间。

## 2. CMU：同一固定走廊的原矩与无固定 cap 系数

以下均是完整 CMU 报告所陈述的结果，正文／独审尚未在本次打开。对象保持原临界自由零场 NN 状态、完整 Gaussian 源、两组独立有序原标记先验及 sourced-plus-vacuum 整数电流。实际池包含查询零边端点与孤立点。\(\lambda_R,V_R,W_R\) 保持各自原单位；\(\xi_R\ge1\)、\(E_{P_R}\xi_R=3-2\delta_R\le3\)，所以 \(\xi_R\) 不是均值一的 density，报告也没有换用 proper 四源概率。

固定 **一个 \(D\ge1\)** 和 IRM 已构造的 **同一走廊 \(U_D\)**。报告通过 IRM 包络在原走廊支付 OPRM 根矩、实际池矩及 GRC 似然所需估计：对每个分别固定的有限 \(p\ge1\)，\(E_{P_R}(Z_R^p+X_R^p)\le C_{D,p}\)；对每个 \(1<t<2\)，\(E_{P_R}\xi_R^t\le C_{D,t}\)。扩展原律的混合矩通过 Hölder 保留同一 law。没有 \(t=2\) 端点、所有阶共同常数、池指数尾、随尺度增长的 D 或走廊外全尺度一致性。似然下界使用原 \(G\)，不适用于随机删边图；没有将 strict-record 集与另一尺度族偷取交集。

对 pre-color 完整原数据可测的 **\(0\le j_R\le\xi_R\)**，报告定义完整同池系数 \(\mathcal J_R(j)\) 及实际质量 \(m_R=E_{P_R}j_R\le3\)。写 \(s_R=\operatorname{Var}_{B_R}\rho_R+\delta_R\in[0,1]\)，则对每个固定 **\(0<\kappa<1/2\)**，
\[
0\le\mathcal J_R(j)\le C_{D,\kappa}s_R^\kappa
[1+\log(A_\kappa/s_R)]^{1-\kappa},
\]
零点按连续值零解释。无需另有固定逐点 \(j\le B\)，但 \(j\le\xi\)、固定走廊和严格指数仍在。其非负性属于完整物理核平均，不能断言每份固定色场的四符号展开逐点非负；这个系数上界也不是最优非线性 Gaussian predictor 的上界。

同律固定截断 \(j^{B,L}=j1_{\{\xi\le B,X\le L\}}\) 的质量和系数损失均受 \(C_{D,\theta,n}(B^{-\theta}+L^{-n})\) 控制，\(0<\theta<1,n>0\) 分别固定。**若给定**同走廊 \(R\to\infty,\delta_R\to0\) 家族，报告用既有 IRM/LH 接口给两种指定实际选择的正质量下限，固定 B、L 可以先选；它没有证明该 collapse 家族存在。规范化系数继续支付 \(1/m_R\)。在同一 \(\delta_R\to0\) 且质量有下界的家族上，正归一化响应要求完整色场方差有正下极限；响应与色场方差的正下界均未由本报告取得。

报告明确留下原外部连接、inverse-fee、宏观有用池质量、完整色场方差下界及 fresh-prediction 比较。有限尺度衰减正证书不能支付正极限响应。未读的主文为 `work/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md`，并未读其独审、作者接受五包、IRM/OPRM/GRC/WPV/BFV 等祖先正文。报告中的一票 PASS、280 LF/27 式覆盖和来源 freeze 表保留为该报告的具名接收记录，不成为本次新票或原文阅读。

## 3. Batch32：四种不同的已报告进展

| 对象 | 报告给出的条件和可用结论 | 保留的缺口与限制 |
| --- | --- | --- |
| **HC** | 有限自由零场 ferromagnetic graph、完整 induced sectors 的 native coupling \(2J\)。构造含原分区与 splitting 因子的 exact current/overlap covariance identity。实际正概率嵌套 K4 supports \(\{12\}\subset\{12,34\}\) 的 full-graph coloring test 从 \(61/80\) 降到 \(58/80\)，精确差 \(-3/80\)。 | 反驳把该 test 当 support-increasing 的步骤；没有证明 native covariance 为负，也没有证明 whole-law domination 失败。不是丢掉原图中 current support 外边后的另一 kernel。 |
| **CN** | 指定 actual critical free law，有限局部 pair-strength 变动且最终强度有限非负；实际 \(\mu_\theta\propto e^{H_\theta}\mu_0\)。调用完整 GS conditional-sector 前件识别 canonical free native state，付有限窗口 kernel 的 joint cylinder/vector/mixed-moment 和 countable-product weak passage。Borel common-root association、相应 pinning 和固定测试的 finite-star order 保持其原条件。 | 不要求所有确定 induced domains 唯一；不声称 TV 或未知共同概率空间上的 \(L^1\)。一般 nonseparating disjoint-pair native sign 仍开；固定物理尺度后增窗的 tail 没有 critical scaling 的统一速率。删掉 cubic 一条 pair 不会自动满足 separator 假设。 |
| **TG** | 两个有限 free original graphs 具有有限非负强度，只交于 \(\{u,v\}\)、指定边不重合且无其他 cross edges。压缩外图的原 coupling 是 \(L=\operatorname{arctanh}h_2\)，native parameter 须为 \(\tanh(2L)=2h_2/(1+h_2^2)\)。报告计算正 retained-path baseline、精确 terminal covariance remainder 与 finite strictness；保留真实 exterior posterior \(1+kz\)。在有限 theta 上，**指定 terminal kernel** 与每个 pair kernel 协方差非负。 | 不是未加权独立 posterior 的 variance。已有 TT terminal increment 继续归旧来源；没有得到任意 theta 上任意两个内部 disjoint pairs 的普遍正性，更没有正的 scaling response floor。 |
| **KR** | NN subgraphs 的每个有限子图之每个 block cycle rank 至多 k，有限强度 \(0\le J\le J_*\)，canonical free state。对 signed finite/\(\ell^2\) tests 有二次型界 \(L(d,J_*)(k+1)^d\sum f_x^2\)，包括单独的 independent-spin 端点。实际三维临界 Gaussian 源 \(\Lambda_R=C_R/N_R\to\infty\)，保留图的重算 free native 质量受 \(L_\beta(k+1)^3N_R\) 控制。 | 该复杂度是 block cycle rank，不是 treewidth。任意 adaptive selector 若 \((k+1)^3=o(\Lambda_R)\)，保留比例趋零；非负 weighted families 支付相应 expected cubic-rank cost。没有原 unrestricted response 上界、signed-family 结论、有用 growing-rank family 的存在性，或把所选重算 kernel 认成选择后的新物理 conditional expectation。 |

KR 的 all-real \(\Lambda_R\to\infty\) 使用原 susceptibility 无界与单调性；报告没有把正的 extended \(\limsup\chi(n)/n^{3/2}\) 改成全尺度 \(n^{3/2}\) 下界。报告同时保留 \(EF_\infty=C_R/2\)，所以低复杂度质量损失分别以 \(C_R\) 和 \(EF_\infty\) 归一化时极限为 \(1/2\) 和 1，不能混同两分母。

HC/CN/TG/KR 的四份主文、四份完整独审、实际 author-reception packets、GS/TT 等前件及完整 source archive 均未在本次打开。四票 PASS、零 required corrections 和各人的来源读取只是 report 的具名记录。本次没有独立核算 K4、native passage、theta 系数或 cycle-rank 证明，也没有运行报告来源中的 checker。

## 4. 概率律、旧 peer 摄取与共同缺口

两份新报告的符号和 normalizers 都保留各自含义。CMU 的两原有序先验／整数电流试验，与 batch32 的两独立 original replicas native kernel，以及 own3.3.7 的一配置物理反射 fold，是分别定义的对象；本摄取不识别它们或转移独立性。Batch32 对 own DBM/FPO 的描述也明确保留这一差别：FPO 的 signed constant-one 反例不成为该 native kernel 的负协方差。

Batch32 内部的 peer-intake 另有其旧 pin 和读取分工。本次没有新读它声称的十三份 peer source bodies，也不将其中较早的 3.3.2 限定类摘要当作之后 CP/RV/MO 的最新范围。CMU 报告里的旧后台 UNKNOWN 和两报告中的发布准备文字保留历史语境；引用当前指定 immutable blob 不表示本次重新核了 peer 的全部 Git 发布 receipt。

共同仍缺的是实际原临界源与观察者家族上的正响应量、相应选择／归一化／增强成本，以及固定纯幂、全部实 mesh 的唯一非 Gaussian \({\cal S}'\) 极限、规定 Schwartz mixed moments、OS/clustering、平滑分离核和完整 Möbius/SCT。CMU 的系数上界、HC 的机制反例和 KR 的低复杂度障碍均未关闭这些缺口。CDG/MCI 形成、其数学审票及后续023整合范围检查都不属于本记录。

## 5. 执行和文件边界

全部 peer 读取只通过 **GitHub plugin** 的只读 `fetch_file` / `fetch`，均绑定上述 pins/blob。完整 README 字节仅流入 metadata 计算，没有新增 peer 本地副本或改写 peer 路径。所有 Python 通过 **uv run**，只作文本／字节／Git-blob／SHA-256 计算；一次 metadata 会话标识保存失败后，改用明确 stdin 完成四份匹配核定，没有以失败结果作身份依据。没有数学程序、simulation、enumeration、CAS、formal prover 或旧测试。

本次只创建 **msg/remote-update-023.md**；写入前确认该文件不存在。Own 已冻结数学对象、022 scope、其他 unit、root/shared 和原输入均未改动，AGENTS2.md 未读；没有 Git/ref 更新或 Forum 行动。正式交付前将实际全文读回本记录，再在文件外报告最终 bytes/LF/blob/SHA-256 和读后时钟；不预记新的数学采用或发表。
