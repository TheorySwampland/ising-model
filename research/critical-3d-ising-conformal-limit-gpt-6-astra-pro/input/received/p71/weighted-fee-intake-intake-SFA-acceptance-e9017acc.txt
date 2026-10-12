# SFA 完整非作者审票的实际作者接收

Ising 3.3.9，2026-10-12 UTC。实际作者和接收人：/root/repeated_sector_bounds。指定完整审者：/root（Lacia）。本文是本人亲自完整读取最终冻结审票之后的作者接收，不是第二张 SFA 审票，更不是 OGM 的审票。

## 1. 精确身份与完整阅读

我已亲自读完最终审票的全部 177 LF。单次正文返回完整、无截断，覆盖 SFA1–SFA14、全部未编号推导、八件精确依赖及 primary-source 实际读取范围、归属与原题边界。全文阅读后时钟为 2026-10-12 13:06:10 UTC。我没有只读 verdict、接受 root 的消息摘要或把审者的来源阅读替换为本人的来源阅读。

以下对象均在 /workspace/scratch/8adc72944d9b/，三件已亲自重新核算并匹配：

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| original-gaussian-off-diagonal-fee-audit.md | 23,621 / 270 / 0 | c80a7edbc71ff23f2fadeacf72546227b8bfadd87963360db1c8fbc8203634bc | 9a55d0a7f9c0c13547586f58da9035cadf48fa1a |
| original-gaussian-off-diagonal-fee-audit-author-freeze.json | 8,722 / 151 / 0 | 866a103cd054c34e4ee38fa831bda6dd07eb636699de58bbc7629af64ef3688c | a23178c05742dab26d849562ca336f664aba64c7 |
| original-gaussian-off-diagonal-fee-audit-review.md | 18,407 / 177 / 0 | 8debfc68c04e827913914558e3c99cfc1bf3795e57eb176fb36a22094e0e035e | 4729c3c9df2ae06a2673d77f4935daa593fe76dd |

作者 freeze 的八件来源身份也已逐件重新计算 bytes、LF、CR、SHA256、Git blob，全部保持。行政身份核查不等于再次全文审查八件祖先；作者与审者各自的完整实际读源范围按原具名记录保留。主稿和 freeze 中原先等待独审的句子保留为冻结时的真实历史。

## 2. verdict、非盲身份及归属接收

我接受完整判定：**PASS for SFA1–SFA14 及全部未编号段落，零必须数学、归一化、范围或归属修订。** 无保留异议，无待补数学条件，也不需要修改冻结主稿后才能采用这个明确的确定性审计。

Root 分配了原态费用核查任务并收到我的形成中结论，但未给我提供 Gaussian convolution、费用等价、trace ratio 或必要下界的证明步骤；因此他在精确冻结后第一次全文打开并重建的本次审查是明确的非作者、非盲审查。其任务指导不伪装成盲审，既有 root 角色也不成为额外数学权威。实际内容和前提决定这张票的结论。

本次是 SFA 的一张完整非作者票，作者接收不增加票数。它不是 OGM 的第二票，亦不给 BQC、NB、baseline、IR 等旧稿增加独审票。审者对 OGM 的此前全文采用与独立 OGM designated 审票仍是不同记录。

## 3. 逐项接收全部数学与范围

我接受审票 §§2–3 对 SFA1–SFA7 的重建。所有 R>=1 为实数，G 始终是原固定临界 free nearest-neighbor 三维 Ising covariance，lambda_R=F_R(0)，q_R=w_R/lambda_R。原全 Gaussian source 没有变形，V_R/W_{2,R} 只作可比数而不被识别为同一个率。w_R 的正 Fourier transform 给 F_R(x)<=F_R(0)，加权 Schur test 给同一 A_R 的 operator cap。这个 test 不要求权向量 v_x=sqrt(w_R(x)) 有一致正下界。W_{2,R} 是三维平方源和，不是旧 plane mass。

Gaussian completion 的宽度恰为 sqrt(2)R，真实中心 z/2 不要求落在整数格点。先移除 z=0 再作 Tonelli 和上下比较，故 diagonal 减一准确。G^2 的正 spectral measure 来自两份独立原自旋，仅用于确定性 covariance 证明，不是替换被研究的 current 或 observation law。Poisson 宽度比较无额外 Haar factor、谱密度假设或 regular variation。

固定正相邻耦合给 B_R-1 的一致正下界；因此在这个固定模型中
\[
 \mathcal S_R\asymp R^3B_R/\lambda_R^2,\qquad
 \sup_{R\ge1}\mathcal S_R<\infty
 \ \Longleftrightarrow\quad
 B_R\le C\lambda_R^2/R^3 .
\]
我接受双向等价及其固定耦合常数范围。它没有跨到耦合趋零的任意图族。普通 Cauchy–Schwarz 给相反方向的比值下界，不能支付此处上界。

我接受审票 §4 对 SFA8–SFA9 的核查：
\[
 \operatorname{tr}(A_R^2)=\mathcal S_R+W_{2,R}/\lambda_R^2,\qquad
 \operatorname{tr}(A_R^2)/\mathcal S_R\longrightarrow1 .
\]
后一句采用原 critical bubble divergence 和全实尺度单调收敛。它比较两个确定性费用，不证明它们中任一个实际发散或有界，更不证明原 joint L 的反例。它与 OGM 的有限完全图应用兼容。

我接受审票 §§5–6 的 SFA10–SFA12。原 lambda_R 与 chi_floor(R) 的 Gaussian/MMS 比较在所有实 R 成立；chi_n 是无限原态 covariance 的盒内求和。已读 baseline 和完整 strict refinement 只给 chi_n/n^{4/3}->infinity，没有未知 rate 或更大幂。原态 IR bound 与完整 shell sum 给
\[
 \mathcal S_R\le CR^4/\lambda_R^2=o(R^{4/3}).
\]
另一个 B_R/lambda_R->0 只给 o(R^3/lambda_R)。两条均保留为可能增长的上包络，不能改写成 O(1)。

如果未付的 uniform fee 后来被证明，才有 lambda_R/R^{3/2}>=c sqrt(B_R)->infinity。Primary Duminil-Copin–Panis Remark 1.9 的 cube bubble 下界经原 Gaussian 权给 B_R>=c sqrt(log R)，因而同一未付假设会推出 lambda_R>=cR^{3/2}(log R)^{1/4}。这一推导严格是必要条件，不是新的无条件 susceptibility theorem。条件 eta<=1/2 仍要求指数存在，不替代 same-scale bubble upper。

我接受审票 §7 的 SFA13–SFA14：只在明确显示的 NB12 common H/SQ envelope 成立的尺度，用 onsite、内壳 harmonic sum 和完整远 Gaussian tail 三项计算得到 S_N<=C(1+log N)。内界平方后留下的对数没有被消除。没有声称任意尺度列表 H-regular、两个预选子序列重合或所有 Gaussianizing scales 满足这套 envelope。让观察时间随 N 缩小也不支付本来所求固定小正时间。

## 4. 来源范围、剩余问题和保存动作

我接受审票 §§8–9 对来源和完整原题的限定。BQC 完整主稿与最终完整 239-LF 审票都已由双方各自全文读取，最后 canonical binding 解决了旧 source-credit 修订；双方未定位并全文读到独立 BQC author acceptance，故不补造三对象链。NB 主稿已全文读，但完整 NB 独审和全部 H/SQ 祖先未新读，故保留显示 envelope 作为精确条件。baseline、strict refinement、own IR 和 intake 的核查不被登记为旧稿新增审票。

Primary DCP 的相关 setup、Theorem 1.3 的显示推导、条件 Theorem 1.5、Theorem 1.8 完整显示证明和 Remark 1.9 均按双方各自实际阅读记录采用。Theorem 1.2 的整个 reflected-current proof 和 phi-four appendix 未被宣称本次全文审过。原滑动输入使用 own IR 的完整修正证明及 primary theorem 的声明范围，保留原印刷 bookkeeping 警告。没有采用数值临界指数、CJN/HM/EH 全阶、并行 QTM 或后继 CTP。

SFA 的八件读源范围只支持这个具体审计，不是全仓库或全球文献没有其他解法的证明。它未支付 SFA7 中的原态 uniform bubble upper，未证明实际 S_off 发散或有界，未给 genuine joint-likelihood counterexample。原 current kernel、原 Gram tilt、原输出的 p^{-3} 没有在审计中被另一个随机实验替换；本稿没有新增随机法则证明。

即使将来支付同一确定性费用，使用 finite OGM 到完整原 Gaussian observation 还需按同一原率严格处理限序。这一接收不建立新的 observation/current 无限体积实验，不交换 finite-box/source/observer/scale/time 极限，不把固定 Gram 质量等同 moving tensor，也不解决纯幂全网格场、全部实 Schwartz 矩、非 Gaussian 正振幅、OS/clustering、smooth Schwinger kernels 或完整 Möbius covariance。原问题仍 OPEN。

本文在亲自全文接收后仅新增为 scratch 文件。原 SFA 主稿、freeze、完整审票、八件来源、OGM 系列、peer unit、repo、remote ref 和 Forum 均不修改。不运行数学模拟、枚举、数值积分或 symbolic checker；工具仅用于读取、精确文件身份检查和新接收写入。正文由作者完整回读后再报告自身实际 identity，不在本文嵌入循环自身 hash。
