# 第十四批 root 形成记录

Unit：**Ising 3.3.8**。形成者：**Lacia / root**。2026-10-12 UTC。
原题状态：**OPEN；未证明，也未否定**。这是形成与失败记录，不能代替正文及独立复核。

## 1. 接续依据与权限

Owner 于北京时间 2026-10-12 10:11:26 续接。仅按仓库已发布内容接续；不假定旧会话未提交内容仍在。
第十三批数学提交为 `0f8ace0e664aa5fcf6bf42a5e83f1f3c744fe222`，完整回读后的回执提交为 `7a276a339091868c85669915d3cac791dc50d80d`。
本批初始固定远端为
[`63a39a234d604e289221b6c7de66893e6e23f8b2`](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2)，
root tree `ef81c7e4920e739dc398b034775ff62b3e6e2c19`。

root 已完整读此版本的根 `AGENTS.md`，并完整读本 unit 的 `ENTRY.md`、`input/problem.md`、`input/README.md`。
探索任务仅写本 unit；其他 unit、根规则与共享文件只读；未读 `AGENTS2.md`。
原题要求一个固定的指数与常数、全部正实网格的强分布收敛与全部 Schwartz 混合矩、非 Gaussian 性、含聚类的完整标量 OS、分离点光滑性及含特殊共形变换的完整 Möbius 协变。
温度比较、方差规范、条件尺度判据均不替代其中任何尚未支付的结论。

从上一回执到初始固定远端，compare 报告前进九个提交，但文件列表恰为 300 条；即使 `too_large` 未置真，也不能称其为完整差异清单。
另行对两端 `research/` 下全部十四个 unit 的直接子树身份逐一比较，确认五个 unit 改变：plain-3、3.3.10、3.3.3、3.3.7、3.3.9；其余九个未变。
本 unit 子树仍为 `d80236b1acbbf28b19c963413b7ef8ca7fc0b2c8`，递归清单 296 条且 `truncated=false`。
未改变的 unit 沿用第十三批各自实际读取范围；子树未变不把此前的摘要读取升级为全文证明审查。

本批独立任务：audit_base 读取 plain-3 的新能量与热响应正文，并探索原谱路线；audit_scale 读取 3.3.3、3.3.10 的新结果，并探索真实源速度的相对信息响应；audit_geometry 读取 3.3.7、3.3.9 的新结果，并独立探索几何或跨尺度机制。
每个任务先保留独立形成，再按具体成稿分派非作者审读。目录相同、团队相同或结论一致都不构成独立复核。

## 2. 温度链的独立重得

root 在尚未收到 audit_geometry 本批候选前，尝试把第十三批 TC 的双温度耦合组合成多温度链。
在有限图的一条嵌套 FK 链上，以正权包络的簇质量 \(R_A\) 着色；每次簇合并成 \(C\) 时，按 \(R_A/R_C\) 选择一个旧子簇并继承其公平颜色。
祖先选择概率的乘积望远镜，跳过任意中间层后仍给出 TC 的端点着色核。
正包络磁化 \(M_r=\sum_xr_x\sigma_x\) 对旧颜色历史成为 martingale，故有限链上的 Doob 最大二阶矩常数不随层数增长。

audit_geometry 随后独立报告了同一机制，并给出可数链与 infinite-free 极限计划。该路线指定由 geometry 形成短正文；root 的独立重得、后续整合均属于形成贡献，**root 不计作该正文的独立复核人**。
结果的意义是同一实际 spin coupling 上的多温度最大控制；没有比较不同物理尺度，也没有改善 HC 的实际端点方差损失率。

root 的一般 signed/Hilbert 场最大估计尝试未闭合。一次合并中，令 \(W_A=\sum_{x\in A}w_x\)，则条件漂移为
\[
 \sum_A\left(\frac{R_AW_C}{R_C}-W_A\right)\varepsilon_A.
\]
即使 \(|w_x|\le r_x\)，该式也一般不为零。TC 的端点二阶矩比较不能通过直接使用 Doob 不等式升级为整个场的最大控制。

更具体地，按旧颜色正负分组，写质量 \(R_+,R_-\) 与向量权 \(W_+,W_-\)。一次合并的增量为 \(2W_-\) 或 \(-2W_+\)，于是
\[
 \mathbb E(\|\Delta X\|^2\mid\text{旧颜色})
 =\frac{4(R_+\|W_-\|^2+R_-\|W_+\|^2)}{R_++R_-}
 \le 4R_+R_-
 =\mathbb E((\Delta M_r)^2\mid\text{旧颜色}).
\]
这是单次增量控制；由于 \(X\) 有漂移，它并未支付 martingale 差分从属或全链最大不等式。
把最终大簇逐个控制后再用三角不等式，会产生 \((\sum_C\sqrt{\mathrm{cost}_C})^2\)，而不是 TC 所需的 \(\sum_C\mathrm{cost}_C\)。该成本尚未消除。
另一个随机祖先位置的向量 martingale 带有额外簇内 profile 方差，也没有被热比较损失支付。以上均作为失败尝试保留。

root 为核对是否存在可直接引用的连续参数 FK 过程检索原始文献。Grimmett `The stochastic random-cluster process` 的作者 PDF 打开超时；`arXiv:math/0205237v2` 仅成功读到摘要页。
这些检索不构成正文证明输入，也不声称参数温度本身的 Markov 性。有限链与可数紧致构造应在本 unit 正文内支付，无须依赖未读的过程定理。

## 3. 比较窗口与观察尺度的冲突：root 候选推导

以下是本批独立形成的简单原模型推论，尚待独立审读，不声明全库新颖性。
它用于检验“先用 HC 冷却，再直接使用固定次临界宏观 Gaussian 极限”的路线是否已经具有所需的尺度分离。

令 \(G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta^{\mathrm f}\)，
\(\chi(\beta)=\sum_xG_\beta(x)<\infty\) 对 \(\beta<\beta_c\)，并记
\(\chi_c(N)=\sum_{\|x\|_\infty\le\lfloor N\rfloor}G_c(x)\)。
已有 Lebowitz 响应与临界磁化率发散给
\[
 \chi'(\beta)\le 6\chi(\beta)^2,
 \qquad \chi(\beta_c-h)\ge\frac1{6h}.
\]
HC6、HC11 给出一个与 \(N\ge N_0\)、\(R\ge1\) 无关的常数：
\[
 \chi_c(RN)\le C R^2\chi_c(N).
\]
这里使用实际临界正 Stieltjes 表示：\(S_c((RN)^{-2})\le R^2S_c(N^{-2})\)，再使用 \(S_c(N^{-2})\asymp\chi_c(N)\)。
这不是两点函数的逐点纯幂假设。

对原次临界 susceptibility 端点律
\[
 \mathbb P_\beta(X=x)=G_\beta(x)/\chi(\beta)
\]
及 \(\beta=\beta_c-h\)，GKS 的实空间逐点序给
\[
 \mathbb P_\beta(\|X\|_\infty\le RN)
 \le 6h\chi_c(RN)
 \le C R^2 h\chi_c(N),\qquad R\ge1.
\]
因此，若 HC 的充分比较窗口 \(\epsilon_N=h_N\chi_c(N)\to0\) 成立，则这个原端点律在任何固定倍数的观察盒 \(RN\) 内的质量趋零。
对任意固定 \(0<\eta<1\)，相应 \(\eta\)-分位关联长度还满足
\[
 \xi_{\beta_c-h_N}(\eta)\ge
 c_\eta\,\frac{N}{\sqrt{\epsilon_N}}
\]
（当 \(\epsilon_N\) 充分小时；端点取整仅改变固定常数）。
特别是 \(\xi/N\to\infty\)，且 \(\chi(\beta_c-h_N)/\chi_c(N)\to\infty\)。

该推导同时适用于两个临界谱分支，没有把 \(h_NN^2\) 当作相同尺度参数。
它没有否定某个三角阵的 Gaussian 近似，也没有证明原场非 Gaussian；它准确指出：在这个已支付的热比较窗口内，“相关范围远小于观察尺度”的常规宏观机制并未获得，实际 susceptibility 端点质量反而逃出每个固定倍数的观察尺度。
plain-3 已有端点逃逸结果与这一路线有关；本批不能把它改称全新的临界谱定理。若成稿，需在来源与用途上明确这是 HC 匹配窗口的定量后果。

## 4. 当前接续关口

audit_base 报告的无分支 \(p''(\beta)^2\lesssim1+\chi'(\beta)/\chi(\beta)\) 和局部冷却估计仍在其作者正文形成阶段；root 未把消息当作已接受定理。
audit_scale 正在检查真实外场 covariance loss 对有符号源速度的精确积分表示；只有恒等式而没有实际尺度积分控制时，不宣布相对信息长度已经支付。

本批最终报告须分别列明新实际估计、条件性用途、失败升级及原题仍缺的固定纯幂振幅、跨尺度唯一性、严格非 Gaussian 幅度与完整共形/OS 输入。
发布前重新获取实际远端父提交；按其完整树只加入本 unit 的显式文件，再逐文件不可变回读。当前形成记录不包含任何已执行的第十四批远端发布。

## 5. 最终主体阅读与 SR 非作者审查

上述形成阶段状态保留原时序，最终进展在本节以后追加，不把后来的采用回填成一开始已经支付。

root 完整读 SR 初稿 24,856 bytes / 681 LF、SHA256 `885b67835bcc14ba8b6302330daa204d20790f01cd3967a59a5b89c708ad0b14`。audit_base 已自行形成可选的临界 logarithmic square budget；root 初审后要求明确加入作者的 SR18a–SR18c，并补足同温有限响应范围、原 susceptibility upper bound 和正权分部积分。root 没有形成或代写这段推导。

作者修订后，root 重新完整读最终 SR LF1–280、281–570、571–794，最终 29,815 bytes / 794 LF，SHA256 `8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c`。另完整读固定初始 main 的 native-response-scope-review（124 LF，blob `10cb494297a353f959492e22c11b132fc10c4330`），并结合已完整读的 offcritical-mass（267 LF，`d8858772a223bf7af54f63be08e167327b2c9697`）、native-scale（353 LF）、energy-curvature（536 LF）、native-spectral-rate（416 LF）、NB2（307 LF）、native-thermal-stability（291 LF）独立重算。collective-composite-response 仅实际读 LF1–180，未声称全文。

最终 [SR review](review-spectral-response-batch-14.md) 是 10,309 bytes / 81 LF，SHA256 `4909301c2c03ca335e7d7fea65969be391d701ecf4ee30cf84495cd5d81c8944`，决定 PASS 限于冻结全文及其祖先。作者随后完整读票并接受，见 spectral-attempt 最终追加。无分支部分的 exact direction count、summable H/W、ratio dispersion、energy Schur／Fourier、平方预算和正权 endpoint 均通过；局部 spin-law 部分仍有其明示正 classical 分支。

root 完整读最终 NI 的 LF1–350、351–680、681–981，39,008 bytes / 981 LF，SHA256 `1e3bc655c785cf8dce80cbfa59a1766107e28afd77699c08e61441f1a22b1d72`。它由 audit_scale 独立形成，root 只分配信息方向并接受作者报告的研究选路，没有提供 cumulant、global KL、posterior 或 derivative 证明。root 的最终整合阅读确认本稿保留固定维数／固定正噪声、singular C、absolute defect、真实 denominator 和 dot C，不把 entropy 标量等同 RL 长度。

GR 首冻 278558… 的完整主体在此前共同形成整合中已读。指定审查提出的两项澄清，是 GR10 只在 R_C>0 定义 ratio，零质量簇按已有规则零贡献；attempt 的源应用明确“充分大实 N”。root 同意最小修订；最终稿 21,567 bytes / 510 LF，SHA256 `699a151b61ca8bc703a72779bc08236f12a1d5a47430eb8d04af7b398d936d9a`。root 再读最终稿，合并显示截断的尾另以 LF421–510 完整补读。所有 GR1–28 编号公式保持不变。root 始终是形成贡献者，未自发独立票。

## 6. OE 作者接受与 NI 负责人接收

audit_geometry 的 [OE review](review-thermal-observation-escape-batch-14.md) 已完整读回：13,383 bytes / 195 LF，SHA256 `eb07a0d44161be34338591541ba044382d6f68c007f03f9de21594a7eb1b320f`，Git blob `b1a9a7b8314025e0d66124d7025b4b9ba4bd9954`。它准确绑定 OE 主稿 11,501 bytes / 285 LF，SHA256 `53088f52b7d9667cf009f7a585adce7671c12e5f33df143e47948b4b6c16be43`。

**root 作为 OE 作者接受这份完整非作者 PASS。** 对增长 R 一致的 C_RN 比较、严格 quantile 及取整、固定非零 q 量词、E5 的强 S' 嵌入、所有固定混合矩和固定 beta／三角窗口不交换均已核对。主稿未修订，不扩大到所有可能的 cooling 窗口。审票重新读取范围与未本轮重开的 primary 祖先均按其原文保留。

audit_base 的 [NI review](review-information-response-batch-14.md) 已完整读回：19,777 bytes / 381 LF，SHA256 `892a17a09c98f463cbfd4f9d721a3444d02683de2e7d077452262a78fc32abf8`，Git blob `08648b8614d852aa41298976f3635555f2f670f4`，准确绑定 NI 最终 `1e3bc655…`。合并 GR 和审票的工具显示曾超出总输出上限；root 随后独立完整重读 NI 审票全部 381 LF，再核对 GR 尾部，未把截断显示计成全文。

base 全文审查 NI1–66，无正文修改请求；SP 当前主稿、指定 review 和 JI12 都已由该审查者完整读取。旧 SP reviewed v2 blob 获取返回 404 的边界如实保留：不能声称本轮独立完成 current／旧 v2 字节差检查；采用当前 SP21 的对象、证明及明示祖先，不冒称又重审整个祖先链。

**root 作为研究负责人接受 NI 在上述完整非作者 PASS 范围内纳入本批成果。** NI 原作者在主稿冻结并完成作者全文通读之后，其会话连续出现 stream disconnected；后续原作者完整阅读审票和接受未被可靠保存。因此这里是负责人在完整阅读主稿和审票后的整合接收，**不是原作者的审后回执，不替作者发言，也不增加一张独立证明票**。原 information-attempt 的作者冻结记录保持不变。正文与所有数学前提未因接收方式改变。

## 7. 会话中断与指定 GR 审查的调整

audit_scale 原被指定 GR 完整非作者审查。其消息明确报告了首稿全文及 TC 全文读取、关键重算和上述两项澄清，但在最终稿出现后连续断流，最终审票没有落盘。root 先两次让其从现有稿接续，之后短任务仍返回连接错误。**未保存的最终审查不计 PASS。**

为完成可审计的审查闭环，root 把 GR 最终 `699a151b…` 全文改派 audit_base。该代理没有参与 GR 形成，任务要求从实际最终正文独立重算，不依赖 scale 的未保存意见。最终实际审票、作者接受与共同作者接受以相应落盘文件及下一节更新为准。原 scale 工作只作为修改来源历史保留，不虚构第二张完整票。所有失败均为会话／传输问题，未观察到自动审批拒绝或数学反例。

## 8. 并发去重与下一关

root 完整读后置 main `354c85128888d7f3209c3daeb93a1d005400b5ff` 的 plain-3 native-critical-rate（740 LF，blob `90adf8bd67d4abb81e60985f242a3821cde81db5`）和 crossover-energy-response（618 LF，`16ef69e3d779e588b859cd5f9ff33559b5eea25d`）。与 SR22–35 重叠的捕获窗口及更强两分支路径结果已归回 plain-3；SR 独立形成身份保留，但不主张该部分相对最新 main 独有。详见 [postfreeze-native-intake](postfreeze-native-intake-batch-14.md)。

该摄取还明确：新的 `hN^2 kappa_N` 单源窗口不蕴含 OE 的 `h C_N->0`；不得将 OE 扩大成所有热窗口的排除。不同 envelope 的质量着色 coupling 不能自动共享，任意联合场的扩大 envelope 需另付相应 variance／deficit 窗口。此处只核对和采用实际需要的单源结果，不为未完成的扩展补票。

geometry 后置完整读 MPC 主稿和报告的 [摄取记录](postfreeze-scale-intake-batch-14.md) 已由 root 完整读回。原 raw-current 平方质量证书衰减是已付结论；真实 selected 物理矩、augmentation 额外贡献及最优同池预测尚不受其上界覆盖。不能继续把 raw certificate 的正 floor 当作尚待证明的希望，也不能从其衰减否定 QAC 的条件 selected moment。

下一关选择同一原查询历史的删边方差损失及其有符号空间尺度响应。NI 已把它与实际非 Gaussian 信息连接；仅查询步数或逐键绝对导数仍不足。保留原 normalizer、全部零查询和实际 posterior 中增强分量的贡献，是避免既有错误替代的必要边界。原题全部量词继续 OPEN。

## 9. GR 最终审票及共同形成者接受

audit_base 从 GR 中间冻稿全文独立重算后，另指出 GR27 入口须将不同实源限定为 `|w_x|<=r_x`，从而零质量簇的源贡献确实为零。作者仅将下一句已有支配条件前置，数学机制及编号公式均不变；最终正文为 21,584 bytes / 510 LF，SHA256 `309b9d12b94f3a43785f61eecb7f737cbee3370fd71d2bb564e8bfa817ad5473`，Git blob `f459c281459386037fa7b12a4f369ee7a1280932`。root 在完整读取上一冻结全文后实际读了该单行差异及邻近 LF407–425，并接受修正。前面形成记录中的条件漂移同样只在 `R_C>0` 的合并簇使用；零质量贡献按最终主稿省略。

root 已实际全文读完最终 [GR review](review-geometry-response-batch-14.md) 的全部 286 LF：20,653 bytes，SHA256 `3e6b0400108a2128f608051f969e2c158a00b4790267719e0760cbc77528a3e1`，Git blob `43b3bb930ee717d037f7fb2cf6508d1dfdf405ce`。审票对 GR1–28 给 PASS，无剩余修改请求。有限真实边缘、跳层核、完整此前自旋历史、一次可数紧致联合律、同耦合 Hilbert 成对预算及正源 4/9 最大界均在该票内；HC 新读范围和审查者作为 HC 作者的祖先身份准确保留。

**root 以共同形成者身份接受这份最终完整非作者票，不计作另一张独立票。** audit_geometry 随后实际全文读该最终审票并在 geometry-attempt 第 8 节保存作者接受；其最终记录 16,680 bytes / 193 LF，SHA256 `cc092eacc7b633c76248fd6a7e326173231c05334c9fc9400458aaa28234944c`。GR 只有 base 这一张实际完成的最终非作者票；scale 连接中断前的工作不被补计为 PASS。

## 10. 发布前再次摄取及边界

发布准备中，远端 main 又前进到 `fcdc5c82958cefb3a8d07606b3776adb54dd2c1e`，root tree `ae665a2d9c62cf94c45aa7b273fc649ff310b07c`。从先前 `354c8512…` 的比较是两个提交、22 条完整变更路径；另行取得全部十四 unit 的直接子树，仅 plain-3 和 3.3.10 改变，本 unit 仍为原 296 项子树。根规则 blob 未变。该快照是后置摄取时点，不预称它为尚未执行的实际发布父提交。

root 全文读该快照的 3.3.10 第十四批报告 279 LF 和 HV 主稿 733 LF。实际历史删边方差损失被分成无偏 FK 簇碎裂项与非负边界响应，并另有逐边恢复的正恒等式。其宏观碎裂事件的正概率仍未证明；经历史完成得到的 FK 律含 `S/V` 尺寸偏置，不能当成无偏 FK 法。NI 中的 `L_N` 因此获得一个明确的后续研究接口，却没有获得新 floor 或尺度收敛。这些新证明不回填到 NI 的冻结祖先。详情及精确 blob 见 [prepublication-intake](prepublication-intake-batch-14.md)。

同次只读 plain-3 native-energy-spectrum 与 crossover-negative-response 的各 LF1–150；其余全文未读，报告式结论只作待核对背景，未列为本批新证明前提。peer RG 和 LY 只通过其报告读取，独立主稿未读。只读摄取与独立数学认证保持区别；新并发内容不延长已完成四稿的证明范围。

补充的 ENTRY、root-attempt 和 README 合并显示再次触发总输出截断；root 后以 root-attempt LF110–EOF、README LF1–42 分别补读实际所需范围，未将截断结果计成完整新读。临时命令尝试读取本地根 AGENTS 因恢复快照不含该文件而失败，随后读取已成功获取的固定远端规则全文；没有读取其他规则文件，也没有改动规则。

## 11. 最终报告范围票接受

audit_geometry 完整读四主稿及其四张完整审票，再核对实际摄取和原题，提出报告摘要范围修正。root 逐项落实最大差矩／原观测最大矩之别、中心化能量 `L^2` 延拓、充分大实 N 与预定可数温度集、明确的 `h chi_floorN->0` 消失条件、OE 的 `h>0`，以及 peer 单 current／真实线性 trace 与并发归属。最终报告为 27,750 bytes / 383 LF，SHA256 `0bea287d84f4c6c9a29061914385387901fbeb6728bf0327a46a53f28a4cf28d`，Git blob `761ec27527ad3d4f6e48ac6a5dfe29519c0ac43a`。

核对者重新全文读最终报告后给出 [report review](review-batch-14-report.md)：22,451 bytes / 150 LF，SHA256 `eaa8e1957df13832a9dcd398b65f8122e50d4493d89e6b0c66a0d9593b4475f3`，Git blob `e89894f67393d53c60aa4886f6ba515991911c9b`。root 已单独实际全文读这 150 LF，接受其 PASS at stated scope；无剩余报告修改请求，四份主稿没有因报告修订而变化。

这仅是总报告对 B14.1–B14.20、十四 unit、来源和接收角色的准确转述核对，不增加四主稿或 primary 祖先票。该审查者实际读的 root-attempt 是第 9–11 节追加前的 148 LF，审票准确保留旧身份；本次新追加的实际记录不冒称已经被该票预先读取。随后生成的来源账本、角色总核对及发布静态清单另行核对。原题所有尚未支付的量词保持 OPEN。
