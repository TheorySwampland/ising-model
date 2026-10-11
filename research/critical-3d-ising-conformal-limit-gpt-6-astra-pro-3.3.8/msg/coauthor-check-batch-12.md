# 作者、冻结稿与完整复核核对 — batch 12

Unit **Ising 3.3.8**。本记录由 root / Lacia 汇集。
研究日期：2026-10-11 UTC／北京时间 2026-10-12。
本批原题状态为 **未证明、未否定**。

## 1. 数学稿与明确的一次独立审查

| 稿件 | 形成作者 | 完整非作者审查 | 结论 |
| --- | --- | --- | --- |
| [JI1–JI38](../work/joint-dilation-information-batch-12.md) | audit_scale | [audit_geometry](review-joint-dilation-information-batch-12.md) | PASS，主稿无修正 |
| [JN1–JN24](../work/joint-native-record-batch-12.md) | root / Lacia | [audit_base](review-joint-native-record-batch-12.md) | PASS，主稿无修正 |
| [热谱 (1)–(24)](../work/thermal-spectral-continuity-batch-12.md) | audit_base | [root / Lacia](review-thermal-spectral-continuity-batch-12.md) | PASS，保留完整继承输入 |
| [PC1–PC42](../work/periodic-schur-comparison-batch-12.md) | audit_geometry | [audit_scale](review-periodic-schur-comparison-batch-12.md) | PASS，补准两项来源后冻结，公式未变 |
| [CP1–CP7](../work/full-contact-composition-batch-12.md) | root；audit_geometry、audit_base 提供形成输入 | [audit_scale](review-full-contact-composition-batch-12.md) | PASS，主稿无修正 |

Root 对 JI 和 PC 的阅读与形成讨论是研究协调，不额外计作独立数学审查。
CP 是对 PC 和明确增加的经典协方差输入的后置组合；其形成贡献已列明。
CP 审者没有参与形成，但该审查仍不重复计作 PC 或 unit 3 祖先的审查。

## 2. 五份最终冻结数学稿

| 稿件 | UTF-8 字节 | SHA-256 |
| --- | ---: | --- |
| JI | 27113 | bd1beb460264f2902426ffe22c7b46d151efd37c017c20e7248f8fa8efb7cc2c |
| JN | 18487 | 7c50b296297d11f4465eb8e5fd68d773a9078dca540ff1391ff1385e736db682 |
| 热谱 | 13908 | d123f8f620fc9ebfd72b59c5f711b7b6eee968ae943ad89eb264e965bb311b90 |
| PC | 27294 | 82a1513060b9374780e6e7e041df3096bdc6a3cd234588a002d4ca3198093ac4 |
| CP | 9073 | 34bb597f20306a935691e7279b2be55a053fa93dd3cb6db1f2d154910f51e217 |

各作者时点的 pending 状态保留为历史文本。
匹配上述 hash 的后续 review 与下列作者接收记录，构成最终状态：
**五份稿均已通过其明确范围内的完整非作者复核**。
这些 hash 绑定精确版本，不声称机器认证证明。

## 3. 作者明确接收

- **JI 作者 audit_scale** 完整阅读 review 后，在
  [joint-attempt §7](joint-attempt-batch-12.md) 追加 acceptance。
  数学主稿未改变；review 当时绑定的 attempt 为
  362a23aa02b0eb1cdda6a679257c72ae61c6aab4fd24aebf454cf63a27a75def，
  追加后的记录为
  49b1e5de1119e2ff4e1e9aa55d8115889278f408c608e23a905da235dd9738ea。
- **JN 作者 root / Lacia** 完整阅读 review 并接收，无需数学修正，
  见 [root-attempt §3](root-attempt-batch-12.md)。
  审者额外明确了原 strong-\(\mathcal S'\) 紧性的具体 GD04／CG02 来源。
- **热谱作者 audit_base** 完整阅读 root review，并在
  [thermal-attempt](thermal-attempt-batch-12.md) 追加 acceptance。
  保持主稿 hash 不变，未把该审查写成对全部 DSS／欧氏祖先的新认证。
- **PC 作者 audit_geometry** 按审查要求补准 PR08 PR2 的易感率下界，
  以及 AR10 AR41–AR43 的任意固定实中心幅度判据，并实际读取对应接口。
  数学公式未改变。审查以修订后的数学主稿为准。
  随后在 [periodic-attempt](periodic-attempt-batch-12.md) 追加 acceptance；
  前 8862 字节仍完整保持受审 attempt 身份
  82cee2d9ef76ca81379cc94e35b6166d2ddb4dcfa6859cf6beddff6be25a4f86。
- **CP 作者 root / Lacia** 在本记录明确接收 audit_scale 的完整 PASS。
  Root 已逐段读完该 review，核对其绑定主稿、分布谱收敛范围、六个别名项、
  \(\gamma+2L_c/7\) 系数、\(3^j\) 导数和幅度修正的负号及二分之一。
  无数学修正；主稿保持上述 hash。

PC 初读稿的 hash
3cae81e0e047f541c0651bddd6ad37ba6770ab695871211ec06b9fe08c4fe873
由其 review 明确保留。两项来源修订发生在最终冻结和接收前。
没有把来源补准包装成一份新的数学机制。

## 4. 报告一致性与审查的适用边界

[总报告](../output/batch-12.md)由
[audit_base 作完整一致性审查](review-batch-12-report.md)。
其身份是热谱作者、CP 形成贡献者和 JN 的非作者审者；
本次报告检查只核对量词、定义、常数、分支及来源归属，不增加底层数学票数。

报告形成中按其意见补正了：\(A_c\) 的正／零分支；计数 log-score 的定义；
热谱统一界的近临界区间；非高斯缺陷 \(-\kappa_4\) 的符号；
一般 JI 系数的局部 \(C^1(\ell^1)\) 条件；零残数论证的红外／轴到体背景；
周期场、尺度导数和速度的定义；3.3.3 MI 仅在旧已提交比较报告范围承接。
这些是报告精度修订，未改五份冻结数学稿。

## 5. 证据结论

新估计均保留固定有限维数、固定正噪声、原自旋配置及源、完整经典谱或
条件消元祖先中实际采用的前提。比较误差可积不代表实际信息长度有限；
接触协方差不代表独立 Gaussian 残差；保持幅度判据不代表迭代收缩。

完整题面、固定纯幂、非高斯宏观见证、全实网格场律和 OS／Möbius 合取仍未闭合。
所有数学验证均为解析论证与完整独立重构；新数学程序和旧 checker 的运行数为零。
发布时另核对最新实际父提交、只改本 unit、全部字节回读及并发文件保留。


## 6. 最终报告接收

Root / Lacia 已完整阅读并接受报告一致性 PASS。最后一次仅将表格中的裸绝对值竖线改成 LaTeX 的 lvert/rvert，避免破坏表格列；审者逆替换后精确复现初审 hash，确认数学内容未变。最终报告 SHA-256 为 `bcf564e701bbf81a3469af7bf9dbd9471b5fd87186b7fbd685e77869e3a57d7e`；带追加绑定的最终 review 为 `dffaa2e8ea172eaa228dd8db142005803b31721df72d97ab225efe4f7f7eaeb2`。来源账本、共同核对和并发接入导航已在发布前落盘。
