# NRK：原重复物理标记核均值的 root 实际采用

2026-10-12 UTC。Ising 3.3.9。采用人：/root（Lacia）。数学作者：/root/overlap_subdivision_review。唯一完整非作者、非盲审者：/root/repeated_sector_bounds。

**实际采用：NRK1–21、全部未编号证明与完整冻结账中所列范围，按唯一最终整票和实际作者接收采用。新增审票 0；全链只有原审者的一张 NRK 完整票。** 本人已完整阅读五核心 819 LF，并核读下列实际必要来源。没有改候选、freeze、审票或作者接收，也没有以哈希代替语义阅读。本件不预签远端发布。

## 1. 已交付并实际读取的五核心

下列均位于 /workspace/scratch/8adc72944d9b/，0 CR、0 NUL、有 final LF。SHA256 与 Git blob 在 23:17:39.439167 UTC 的本人初核中逐项吻合；随后才开始本次正文读取。

| 文件 | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| native-repeated-mark-kernel-payment.md | 18,930 / 299 | fba45ede7640c1d0185f275ff80c8f4aef7ed544f8af841712032af6be1fa2bf | f6e4d198bdd7843d2caef40c11c4665b3f629e62 |
| native-repeated-mark-kernel-payment-author-freeze.json | 26,420 / 91 | f1122fed935d87a3271cfaba2143914714adb4456a76d842cb29c6f94e83c72a | 825a08abe97059162734fb29a767117d286bd9d7 |
| native-repeated-mark-kernel-payment-full-review.md | 23,262 / 282 | 14cb2802a665305607c7062908cdd22d41445c484d75765c17836a229fb6031b | 9f3bb493fc15ce3014e7722d069fc26ffdedb445 |
| native-repeated-mark-kernel-payment-review-delivery.json | 16,105 / 66 | 0ad89f9e5c7b78ee35d076336c7bdbe91a9fcc150c5abb79bdc82a1ed6b5c2ca | 4770942699cdc6962f7078f42b0cb24d9047d102 |
| native-repeated-mark-kernel-payment-author-acceptance.md | 11,553 / 81 | 0955444d66d3162fea28aceee3d969033a8bd9a4d9e8d0116d4ddaead2930140 | 4ce3660a1c44c6e0a856d1c03084e3686fbbc4cf |

本人的实际新阅读：main 1–160、161–299；freeze 单次全部 91 LF；review 1–150、151–282；delivery 单次全部 66 LF；作者接收单次全部 81 LF。对应工具返回 a34075、577c4e、1b7538、abdfbc、f37764、2e2cc4、49876d 均完整，没有核心正文输出缺段。

作者报告最终冻结自读与 35 路径守卫于 22:58:34.278391 UTC 完成，此后本人指定唯一非作者整审。审者报告最终整票、delivery 自读与 39 路径末核于 23:11:40.178787 UTC 完成，0 mismatch；作者本人随后实际完整读票和 delivery，最终接收自读与 40 路径守卫于 23:14:36.853742 UTC 完成，0 mismatch。23:15:12.409411 UTC 原审者又实际回读接收并核 40 路径，仍 0 mismatch、0 新票。这些是相应人员交付的实际记录，未写成本人替他们执行。

作者与审者的旧 NOM、CCS、GCL、RSM 交叉关系均保留，故不称盲审或整个祖先链毫无关系。本人仅给原目标、公开来源导航与可做窄的真实均值支付范围；没有提供 NRK 形成中的公式、证明或补丁，没有形成中的第二张数学票。

## 2. 采用的数学内容与可复核接口

保留原临界三维无限自由态、完整正 Gaussian 源、原物理 pair prior、一条原整数 current 的完整 odd 根分量及奇边记录。记物理重复事件为 E={a=b}，原局域质量事件为 A_R，N 为同一样本的分量点数。

首先，直接采用 Duminil-Copin–Panis v2 Theorem 1.3 的原态不等式，再用 MMS、红外包络和确定的整数舍入，得到全部充分大实 R 的 lambda_R≥cR^(4/3)。审稿中的壳计数每壳至多三重；L=ceil(sqrt(lambda_R)) 超过求和上限时后段为空，估计仍成立。这里没有假设临界指数存在，也没有选择好尺度子序列。该加权推论保留已发表二点不等式的原始归属，不宣称全球首创。

旧 NCP 的偶完整记录条件根权恰为 w_R(a)^2/W_2(S)。在同一 A_R 记录内用 Gaussian 的固定正下界比较这一真实根权，才得到同一样本的 K_J/N² 上估计；之后仅以 N>n_R 放松余下的一个 inverse N。有限双 vacuum 的经典 switching 只用于非负局部分子，并不把分母改成加大组件的质量。于是，对任意确定非负有限支持核 J，
\[
 E_{Q_R}\left[1_{A_R}1_E\frac{\sum_{x,y\in S}J(x-y)}{N^2}\right]
 \le \frac{C}{n_R\lambda_R}\sum_zJ(z)G_c(z)^2 .
\]
J 不必对称，所有点对保持有序。先固定 R、J，在有限自由盒证明，再经既有完整 marked-record passage 恢复同一无限 Q_R；没有另造无限条件 vacuum 法。

取 J_R(z)=1_{|z|_infinity<R}G_c(z)，乘回原 R³/lambda_R，再用旧 B_R≤C sqrt(lambda_R) 及含 z=0 的三次核和 T_R^(3)≤C(1+log R)，得到
\[
 E_{Q_R}[1_{A_R}1_E D_R]
 \le C\frac{R^3\mathcal B_R\mathcal T_R^{(3)}}{\lambda_R^3}
 \le C R^{-1/3}(1+\log R)\longrightarrow0.
\]
其核 on-site 部分单独为 O(R^-1/3)。这是整段原重复物理 marks 核均值的支付，超出该 sector 概率小的陈述。

旧 NKA 全记录密度 V_Ru/V_R、exp(uM)、局部 kappa_u 与同一样本的 N^-2 热表示全部保留。因为整个重复-marks 非负积分已经支付，任意确定可测热子窗，包括原 near-window，都由同一上界控制；没有使用窗外支付替代窗内估计。

**E 的物理重复与核中的 x=y 不同。** 分出已付的非负 o(1) 后，原不同物理 marks 的均值仍含全部 ordered 对、全部 x=y 与随机 N^-2。它的一致一阶常数、原 NE7/NKA19 总 near-window 均值及原正归一化第四振幅仍 OPEN。没有更换原事件或实验。

## 3. 本人的直接来源阅读账

| 来源 | 本轮本人实际读取 | 用途及限制 |
|---|---|---|
| Duminil-Copin–Panis, arXiv:2404.05700v2 | 可见 HTML 0–429，覆盖 §1 与全部 Ising §2；包括 Theorem 1.3 完整陈述/证明、有限 switching 和 Theorem 1.2 的 Ising 证明。159–180、355–370 两个间隙另明确补齐。 | 直接原论文；不读图像像素，不采用 §3 的完整 phi4/GS 证明，也不继承被引经典祖先全文账。Theorem 1.5 的指数存在前提只核边界，不作前提。正式 URL 为 https://arxiv.org/html/2404.05700v2；未保存宽外部正文缓存或伪造 body hash。 |
| NKA-v2 main，bf702e69f0b7d4ea26a3446945ce555c4b6c69cb | 全 340 LF；初次聚合返回末段被截，285–340 已完整补读（64d019），全部覆盖。 | 原 Gaussian doubling/bubble、有限局部 d、实际全记录 RN 与热积分。本人旧唯一完整审票与真实作者接收沿用既有闭环，本轮不重计旧票。 |
| NCP main，927ae2636b0ccf5376c764bfde22bc1b9783519c | 全 311 LF：1–165 与 166–311；后段首次输出截断，235–285 完整补回（44de39），全部覆盖。 | 完整条件根权与非对角不能免费换根的边界；不重新审其所有祖先。 |
| NSM main，aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 60–145 / 398 LF，0f902b。 | NSM6–7 的 IR/Gaussian 上界；没有称新全文 398 LF。 |
| NMT main，5ad7e458f64370f09736db1a2f332cbbea56b368 | 110–185 / 596 LF，bb6fac。 | NMT9 的原源势与 V_R 比较以及有限/free 边界；未新增整个 NMT 审查。 |
| NSR canonical，9c8cc1e49bb6b2d27d25e730c8225e567921865b | 395–499 / 499 LF；初次返回中段截断，整个范围单独完整补读 985f44。 | §6 fixed-source 完整记录 passage 与限序。其40,742 B canonical与旧数学freeze身份分别保留；本轮没有全文读499 LF或全部 FE/ID/CT 祖先。 |
| input/problem.md，30a1064c0386821a8a3653fa52eb0e8791b92a76 | 全 18 LF，44dc48。 | 原全部量词与耦合/自由态处方未改变。 |

NOM 五核心和 root 采用在第34批已经由本人全文处理，本轮只复核其绑定；NNJC 两核心在第35批本人全文处理，本轮不再冒领新全文。SPB 的本人第35批主稿导航阅读也不构成本次新来源采用。作者或审者单独读过的 NCP/NSM 审票、NSR 前段及全部外部祖先，不通过本采用转为本人的新阅读。

在全部上述阅读完成后，本人于 **23:20:42.524699 UTC** 逐项核 review-delivery 的 36 个 old_objects，加入 review、reviewer input guard、delivery、actual acceptance，共 **40 个不同路径**的七身份，0 mismatch；另交叉核 author-freeze 的 34 个绑定描述符。实际行政记录 batch36-nrk-root-pre-adoption-guard.json 为 14,496 B / 409 LF，SHA256 afee0fb14deeb801eb55e2a73b24777d4c4eb175deaeda2e249cca74b99a3a2d，Git be96a301f21c97c0098ca4233a3f8f2f6c748db4。该 JSON 全部结构已程序核对，但没有把程序遍历409 LF称为语义全文阅读。

## 4. 原题、保存和下一步

固定纯幂归一化、全部正实 mesh 的无子列唯一 S' 场极限、全部实 Schwartz 混合矩、规范化纯幂二点函数、非Gaussian性、完整 scalar OS/cluster、光滑分离核和所有有限像 Möbius/SCT 的原联合命题保持 OPEN；本技术路线不是把它改成只问一个 Gaussian 探针。下一步针对已经明确留下的不同物理 marks 的真实联合平均推进。

本件仅记录真实采用，新增0数学票，0候选修补，0旧件改动。数学均为解析推导；uv Python 只作文本、JSON、路径、时间与七身份核验。未读 AGENTS2，未改其他 unit、共享目录或远端。此稿写定后将实际全文自读，再做读后身份守卫，随后才进入自然研究批次；发布及论坛收据另在真实发生后记录。
