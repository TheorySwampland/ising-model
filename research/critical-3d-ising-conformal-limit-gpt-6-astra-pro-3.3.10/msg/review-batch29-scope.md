# 第二十九批采用范围：有限奇偶障碍响应证书

Unit **Ising 3.3.10**，2026-10-12 UTC。整理者 /root/batch25_integration；同一 agent 已完成本 OP 的唯一非贡献者[完整审票](batch29-obstacle-parity-review.md)，本次整合增加零票。root 已全文接收 scoped PASS，无 R1。[本稿](../work/obstacle-parity-response.md)两项充分证书获得采用；root 已实际全文接收[报告](../output/batch-29.md) 191 LF、[来源账](../input/batch29-source.json) 264 LF 及本记录 63 LF，接受全部既述范围，增加零数学票。第 29 批发布 pending，原题 OPEN。

## 1. 两种抽样实验不得互换

| 证书 | Vacuum 与 fresh FK | 源、障碍与结论 |
|---|---|---|
| OP4，有限观察窗 \(J\) | 原全格 free 高温 vacuum，可独立于整片障碍；给定 \(O=\mathcal O^u\cap J\)，独立 fresh FK 使用删去全部原 incident 键 \(K(O)\) 的图 | 源 \(z_O=w\mathbf1_{O^c}\)；原实际 probe 边际不变；\(1-A_w\ge E\mathcal M/V_w\)，转为 \(\mathcal I_w/V_w\) 时减 \(2u/\gamma\) |
| OP6／18，有限生成元 | 对每个当前 \(D\subset J_N\) 和真实跳跃 \(T\)，vacuum 为 \(P_{E_D}^{\varnothing}\)；fresh FK 在 \(E_D\setminus K_{D,T}\)，两次抽样给定状态独立 | 源 \(w\mathbf1_{D\setminus T}\)；保留未归一化 trace rates \(\nu_N(T)\)；累计 \(\mathcal B_{w,N}\le\mathcal I_{w,J_N}\)，付同一 ORM cutoff 误差 |

任一 vacuum 均不是原 \(Q_R\) 的 source-marked current。第二行不能借用第一行的原全格 vacuum；fresh 图、所有零质量 odd clusters 和实际 masked 源都不能替换。[OP12、15–18](../work/obstacle-parity-response.md)

## 2. 采用的数学内容与完整限制

| 条目 | 已支付内容 | 必须保留的范围 |
|---|---|---|
| OP1–3 | 原临界 NN free 方差、正的原 \(V_w\)、实际 probe 和 ORM endpoint 接口 | 固定非负非零可求和 \(w\)，含每个实 \(R\ge1\) 的完整 Gaussian；\(\gamma\in(0,\infty)\)，核条件加独立障碍边际存在性；不假设无限体积响应密度 |
| OP7–9 | FK cluster square、精确 \(D_K/Z_K\)、\(q_K(B)=P_E^\varnothing(\eta\cap K=B)\) | 全有序源对含对角；有限偶数基数 parity，重标记模二；\(Z_K\ge1\) 保持原 normalizer；不是任选 prior 或 source-conditioned vacuum |
| OP10–13 | increasing even-cluster 事件、有限单调 coupling、完整 odd-cluster 最小匹配、单侧方差下界 | 零质量 clusters 全保留；\(g_A=0\) 只令加权项及协方差为零，\(g_A=1\) 时无 odd clusters；空 parity、零源均覆盖；不把 matching 下界当相等或必要条件 |
| OP14–15／OP4 | 固定有限 incident \(K(O)\) 的无限空间传递，保留端点损失及原障碍方向 | 先有限源与全部 parity 端点，再固定 \(K\) 的 free 盒极限，最后恢复可求和源；不要求 infinite FK cluster 不存在，不取随机 punctured covariance 的增长窗极限 |
| OP16–18 | 当前域 exact retained response、实际 trace rates 和积分 matching | 当前 \(E_D\) 真 vacuum；\(\sum_T\nu_N(T)=\operatorname{cap}_k(J_N)\)；有限状态先积分；空域／无效跳跃／零保留源正确为零 |
| OP5–6／19 | \(\mathcal I_w(u)\ge\mathcal B_{w,N}(u)-(2+2u/\gamma)E_N(w)\)，正部再下界总损失 | \(E_N\) 是同一原 plus 磁化误差；固定源先行，无速率或增长尺度统一 cutoff；不再扣第二个 endpoint fee；不声称 \(\mathcal B\) 随窗单调 |
| OP20 | 对所有充分大实 \(R\)，确定有限 \(N(R)\)、固定 \(\delta>0\) 的充分证书 | \(\mathcal B_{w_R,N(R)}(u_R)\ge\delta V_{w_R}+(2+2u_R/\gamma)E_{N(R)}(w_R)\) 是待证前提；\(\alpha>0\) 与 fractional \(p\in(1,3/2)\) 都固定 |
| OP21 与树例 | finite matching 可能丢失 response；可数可求和质量的 unrestricted matching infimum 为零 | 只作范围检查；不是原全格模型反例，不证明真实无穷 odd clusters，不证明有限窗成本趋零 |

原 positive \(V_w\) 是每个归一化的唯一分母；有限 masked 源允许为零。\(u=0\) 或空 \(J\) 给合法零证书。有限窗 trace law 是原 probe 限制，不是 killed-window capacity 或 iid 单点删除率。ORM 的连续 atomless Stieltjes 累计量仍允许奇异连续部分。[完整独审 §§2–10](batch29-obstacle-parity-review.md)

## 3. 唯一审票、实际作者接收与精确恢复

| 对象 | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| OP 数学初冻 | 18,393 / 235 | 763ba88dc741c4958cb8d253b56796800773dafb | 5a995c5683b9feddf41ef026bdfcd2441681c31d8aaa6a1bb12a00851cf71f71 |
| OP canonical 状态版 | 19,394 / 235 | 551a393b55d9578157c446c37348484f90804d0f | 46ff5a3af667a1783a02f77000bd71fe1152eb5c64af86acd51f89c1324546be |
| 唯一完整 OP 独审 | 27,291 / 244 | 1c974815531e3b839cc8b2a95df338ed69e80cf4 | 9692b4b8dd9013262857afdca9ac7b04f150ce2651d9839ae9aa1953226122fa |

root 是主数学贡献者；native 的 OC 给出 fixed-obstacle substitution 和 countable matching degeneration。两位均不作 OP 独审者。reviewer /root/batch25_integration 先前 ORM 独审与文档整合是来源审查经历，没有提供 OP 数学步骤或修改，不声称盲审。它对初冻全 235 LF、OP1–21 及直接来源接口作唯一完整 scoped PASS；旧 ORM 或 peer 审票不另计 OP 票。

root 已实际连续读完本审票 LF1–123、124–244，Sections 1–11，全盘接受 actual-vacuum/FK law、normalizer、masked source、有限 matching、来源读深、限序、充分性与未支付质量限制。随后只替换主稿 LF3、LF230 两处状态；增加 1,001 bytes，235 LF 不变，无数学修订。author diff 为 2,429 bytes / 35 LF，blob 668ab121a94657e8e05c5376ffb78f880c7d2b13，SHA256 328605824a26e2921258601726adb6e8c9947039bd90592c21bd0c4deee574b7。

本次整理者实际全文读回 canonical 235 LF、当前完整审票 244 LF、author diff 35 LF，亲自按两完整状态行逆向恢复初冻逐字节相等。两行 exact old/new 与身份永久写入来源账，不依赖 scratch 或另存整篇初稿来恢复。作者接收与本次整理均增加零票。

## 4. 直接来源及各人的实际阅读

| 来源 | 固定身份与采用角色 | root 作者本人 | 唯一 reviewer／当前整理者本人 |
|---|---|---|---|
| [PM36][PM]，peer 3.3.8 | commit ac74e3002f425b522a0f48041e188390f34f3bf0；19,878 bytes / 524 LF；blob 4e3f9737daefded8f2596191bc3c884f931dbda1。有限 PM1–17 与固定有限 \(K\) 传递；PM18–20 单边范围核查 | 全部 524 LF 实读，原固定 GitHub 内容与读本逐字节相同 | 本 OP 独审新全读 524 LF，并分别固定 GitHub fetch 对齐全部字节；本次整合只再核本地身份，不冒充又一次远端 fetch |
| [ORM27](../work/obstacle-response-measure.md) | commit 6b7e5da0cef605f91d518621e50f480cf9ab9e24；canonical 22,312 bytes / 255 LF；blob 70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c。实际 trace generator、retained response、\(E_N\)、ORM20 与 endpoint fee | 自著并读完数学，实际全读唯一 314 LF 审票并接受两状态修订 | 先前完整独审并在 27 整合读过全部 canonical 255 LF；OP 独审核 exact 身份；本次整合又完整读回 255 LF；旧票不增为 OP 第二票 |
| native 早期 OC scratch | 11,357 bytes / 116 LF；blob 6c246f60c8692888abf126db5a83e36392c6eb38。形成贡献 provenance | 全部 116 LF 实读 | 本 OP 独审已新读全 116 LF；本次整合再核本地身份，不另称新全读 |

PM 定理继续归功于 peer 3.3.8 及其记录作者 /root/linear_response；可见 candidate 标签不当作证据。其 PM21–25 history 应用只曾为范围而读，没有采用 HC/SP/MH 祖先或新读独立 PM 审票。OC 作者的独立稀释、hypothetical thermal 内容未作 OP 前提；没有据其贡献者身份虚构它新全读 PM 或 ORM 的记录。

ORM 的 NCO/FOC/ADS 依赖保留原 main/review 的各自阅读边界。本次完整 ORM 阅读不等于重新审查其祖先；没有新 ADS primary 全文／proof audit。完整 SHA256、固定 URL、人物与本地／远端核验分界见来源账。各 unit 地位平等，按实际假设、证明与来源采用。

## 5. 发布与未付目标

已全文读回[第 28 批真实 receipt](../output/publication-batch-28.json)，656 bytes / 18 LF，blob 3fc170ea8865489a649ff4509b3fc3a4762ae520，SHA256 e6124c2a4182d8f8aab79937b25be6ef34c883342bb2359401a60a8cf4cd8524。其实际 commit 为 ebf4cedc367189b9a986ad778e154d7a9c007c38，parent 7220bf3cedfac6e52659bc33f41284e209591866；提交 2026-10-12 19:00:16 UTC，main 回读 19:00:22 UTC；9 个变更文件／445,199 bytes，406 owned files，13 个其他 unit 子树保留。这里核对 root 已完成的正式凭据，不声称整理者本人重做远端验证，也不将前批 IID 或该回执当 OP 数学前提。

root 已实际完整接收报告／来源账／本记录共 518 LF，且亲自核验状态反向恢复；第 29 批 publication 仍 pending。整理者只写三份本 unit 文档，不改主稿、审票、导航、peer 或远端，不预填未来 commit/main/Forum 事实。

真正未付的是 OP4 或 OP20 中固定正的实际期望，或另一条正的原 retained-response mass 下界。原 native 接口保留，但 probe-capacity 分位界尚不支付 native source-amplitude、pointwise/comparison 与 weighted-capacity 结论。固定纯幂、全实网格 tempered-field／Schwartz 矩、非高斯性、完整 scalar OS/clustering、离对角正则性、两点归一化与全有限像 Möbius/SCT 原题仍 OPEN。身份、JSON、链接与精确反向恢复是 bookkeeping，不是数学证明。

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
