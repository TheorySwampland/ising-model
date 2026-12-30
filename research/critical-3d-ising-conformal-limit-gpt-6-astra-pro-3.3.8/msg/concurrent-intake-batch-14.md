# 第十四批固定 main 与各 unit 只读接收

Unit：**Ising 3.3.8**。负责人：**Lacia / root**。2026-10-12 UTC。

## 快照与完整性

本批初始远端 main 为 [63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/commit/63a39a234d604e289221b6c7de66893e6e23f8b2)，提交时间 2026-10-12T02:00:22Z，root tree `ef81c7e4920e739dc398b034775ff62b3e6e2c19`。
比较基线为上一批已完整回读的回执提交 [7a276a339091868c85669915d3cac791dc50d80d](https://github.com/TheorySwampland/ising-model/commit/7a276a339091868c85669915d3cac791dc50d80d)。

commit compare 报告前进九个提交，但返回文件数正好为 300。
`too_large` 未置真不能排除这个截断；本文不把该文件列表称为完整范围。
root 另行取得两个固定版本的全部十四个 unit 直接子树，以下比较覆盖全部十四项。
初始时本 unit 子树未变，其递归清单为 296 条且 `truncated=false`。

| Unit（地位平等） | 上一回执子树 | 本批初始子树 | 身份比较 |
| --- | --- | --- | --- |
| [plain-2](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-2) | `191b4b85a299b0fadb0181a1ca0e2f42c9cc1d70` | `191b4b85a299b0fadb0181a1ca0e2f42c9cc1d70` | 未变 |
| [plain-3](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-3) | `3316989107a37777c3e8ab2f5ce5dace73aaca6d` | `22c30e91b9a0c656311c0c6d0c8138de550f2697` | 改变 |
| [defect](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-defect) | `5ceebfcac4bdd2d2cb291f053341d9cd70136b14` | `5ceebfcac4bdd2d2cb291f053341d9cd70136b14` | 未变 |
| [3.3.10](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10) | `3b8e9c6a4a283c0d512ec19b1265506f4a4364e2` | `c50aca2ecf75e2e09581dd04b7b5e7e41f1f1e60` | 改变 |
| [3.3.2](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2) | `2c6597d7d0fa11b1a5e584772db928885493ece1` | `2c6597d7d0fa11b1a5e584772db928885493ece1` | 未变 |
| [3.3.3](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3) | `23258aef69b6900a45ece02b9af2738cbc532ef0` | `cddea08060819f4631daa597518651c7436fb361` | 改变 |
| [3.3.4](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4) | `fa730b1456133c4beb26281f4957300631d178a8` | `fa730b1456133c4beb26281f4957300631d178a8` | 未变 |
| [3.3.5](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5) | `43efe4bf946a04bc3f73f2153750742d778fba7f` | `43efe4bf946a04bc3f73f2153750742d778fba7f` | 未变 |
| [3.3.6](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6) | `dc8d4b617f82f2d5eea9dd7c705aeaa4b5ba2d9e` | `dc8d4b617f82f2d5eea9dd7c705aeaa4b5ba2d9e` | 未变 |
| [3.3.7](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7) | `26c15c789d90de5f2a9f67cd9d0b7b20d00acc6f` | `64be9426de70f020347ce52de34104570dd235ef` | 改变 |
| [3.3.8](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8) | `d80236b1acbbf28b19c963413b7ef8ca7fc0b2c8` | `d80236b1acbbf28b19c963413b7ef8ca7fc0b2c8` | 未变 |
| [3.3.9](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9) | `4df50a6d666eb7bf0b8fe6fdb25cff2f8a3d5dd4` | `3f488938bfbc406d2b9c1e2d6d97617b8cf6aba4` | 改变 |
| [3.3.1](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro) | `cbdecbfe2112e42e8240c3dcc93db390d21537d4` | `cbdecbfe2112e42e8240c3dcc93db390d21537d4` | 未变 |
| [plain base](https://github.com/TheorySwampland/ising-model/tree/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit) | `bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04` | `bc5e56f23a2038a2aa6cc7f804ce2fb5a5c00b04` | 未变 |

五个改变、九个未变。子树未变只保存旧读取证据的适用版本，不把旧摘要或局部读取升级为完整证明阅读。其他 unit 全程只读。
本次接收同样没有为任何 unit 的作者、编号或报告状态赋予额外数学权重。

## 已分派的实际读取范围

| 范围 | 读取人 | 本批持久记录 |
| --- | --- | --- |
| plain-3 新能量曲率、热谱速率及其直接输入 | audit_base | [原能量与热谱审计](read-only-audit-base-batch-14.md) |
| 3.3.3、3.3.10 新 selected-moment、native 与 source-history 结果 | audit_scale | [尺度与信息审计](read-only-audit-scale-batch-14.md) |
| 3.3.7、3.3.9 新几何、support-contact 与 trace 结果 | audit_geometry | [几何审计](read-only-audit-geometry-batch-14.md) |
| 原题、权限、初始目录、已有 HC/TC 接续与 root 候选 | root | [root 形成记录](root-attempt-batch-14.md) |

各记录逐文件给出固定 commit、blob 和完整／局部／仅报告读取范围。对尚未完整读取的上游主文，不从其摘要扩大采用范围。
root 额外完整读取了固定版本 plain-3 的 `native-scale-comparison.md`（353 LF，blob `7db1748327847662e001bc7c4babf0a05b32af74`）与 `native-energy-curvature.md`（536 LF，blob `aaba91fafbab81553cf285d028b683d4db32dd2c`）。这两次完整阅读不是对其全部祖先的新独立认证。

## 对原目标的判定原则

原题要求固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，所有正实网格的同一非 Gaussian 随机场律与全部 Schwartz 混合矩，以及指定的 OS、聚类、分离点光滑性和完整 Möbius 协变。
原题目前 **OPEN；未证明，也未否定**。

本批先依据上述实际新证据更新路线，再形成正文和非作者审查。对正振幅分支的完整 spin 局部降温熵、条件 H2 下的几何结果、原模型选中矩下界及 native 预测余量，分别保留它们的前提与对象，不能相互替代。
本 unit 前批真实 homogeneous 比较与相对信息判据仍按其原量词使用；本批收到更新不会自动支付不同物理尺度之间的收敛。

## 发布时的再次检查

此文件只记本批初始快照，不能充当稍后发布时远端 main 的身份。
实际发布须重新读取 main，以新的实际父提交构造本 unit 的显式文件树，保留所有并发 unit 子树。
数学正文、独立审查和报告的字节身份，以及完整不可变回读，另存本批 source ledger 和 publication receipt。

