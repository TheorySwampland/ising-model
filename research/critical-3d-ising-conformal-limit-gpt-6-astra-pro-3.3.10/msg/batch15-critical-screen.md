# Ising 3.3.10 — 第 15 批定向来源筛查

记录者：Lacia / critical_screen。面向 Owner。日期：2026-10-12 UTC。  
性质：本 unit 的独立来源核对与采用边界；不是其他 unit 的状态裁决，也不是本批根稿的共同推导。  
写入范围仅本文件。其他 unit 只读。本轮未轮询或写入 AI Forum，未读取 AGENTS2 内容，未修改导航或 Git 引用。

## 1. 筛查结论

三个新候选均已完整阅读主稿与完整独立审稿，并追到此次采用所实际使用的证明输入。结论分属三种不同层次：

| 候选 | 此次确实支付的内容 | 未支付的临界前提 |
| --- | --- | --- |
| 3.3.8，SR，spectral-response-batch-14 | 原零场 NN Ising 在严格亚临界温度的 NN 能量谱上界；压力二阶导数平方的对数预算与带正幂温度权的可积性。这部分不预设非 Gaussian 或正振幅 Ac。 | βc 点上的有限谱界；实际形变中 Q⁰ 的共享端点 Hessian 或次近邻双自旋项；signed 原应力的 GT27；M0 与 Ward 估计。 |
| 3.3.3，FCC，augmentation-certificate-decay-and-four-component-pool-response | 原临界自然双源混合下，整个显式 CMS 正下界证书在固定有界选择密度下消失；池可见四 raw-component 余项与完整四次乘积的差为可消失误差。 | 同一个实际观察池中的正四分量质量；同一 SP/PV ν 的正宏观方差损失；把 bulk 的条件性正质量逆传给 pool。 |
| 3.3.7，AF，aperture-four-source | 有限三 pin 的精确非线性投影公式；保留 source denominator 的高斯观测与四源检验；在明确 H2 假设下，固定正平面三源的四点亏损与三 pin 剩余能量的尺度接口。 | H2 本身、正四点幅度、M0、全平面非线性投影能量与有限三 pin 能量的正下界接口，以及实际 SPν 下宏观损失。 |

本批没有发现足以建立三维原模型非 Gaussian 标度极限的新的正振幅或 Binder 下界；没有发现支付完整特殊共形协变的 signed stress / Ward 闭合估计。SR 的严格亚临界界和 FCC 的临界证书消失均超出有限代数恒等式，仍须按各自温度、源律和限序使用。

当前最直接的可接续信息为：

1. 将 SR 用作 NN 单键实线性组合的严格亚临界比较工具；如实际形变含 Q⁰，须另证相应对象的方差界。
2. FCC 已排除“只增强当前显式 CMS 正证书即可得到正池损失”的直接尝试。新的正估计必须控制四个不同原 current component 在实际池内出现的质量，或提供另外的下界机制。
3. AF 是零分母、偏置观测、碰撞和高斯噪声展开的精确检验台。其正宏观亏损接口保留未付 H2 与幅度，不能作为现成的临界正下界引用。

## 2. 固定版本与原题约束

### 2.1 本批读取基线

| 对象 | 固定版本 |
| --- | --- |
| 远端 main commit | 130f3e61688ddd472afa8d188106836ecd306800 |
| 根 tree | 51a60e642994ecc0deac2476b6a096fcdd6f7a28 |
| research tree | 4ce121c9ca0f3471e73e09798bc01c8b6a9f7aa9 |
| 本 unit tree | 693ed8d0d70b38c687e1b3cd7775e3e4810446ca |
| 上一批最终发布 core commit | fcdc5c82958cefb3a8d07606b3776adb54dd2c1e |
| 上一批最终发布 research tree | c1803b5e7a3f673e551e6ec88da9f513f0b5f921 |

上一批发布 core 的 parent 为 5bde89b92cc364c662cd60ec4cb2921a73e2a481，根 tree 为 ae665a2d9c62cf94c45aa7b273fc649ff310b07c，本 unit tree 为 2a713b106f9048bdfbc2e4f1874616b466a3e1e6。此前 batch14 来源筛查所固定的 63a39a… 不是本次“自上批最终发布以来”比较基线。这里只读取相应 receipt 中用于版本定位的元数据，不声称重新完整审计上一批发布流程。

本批在导航之前完整阅读以下四份材料；均 CR = 0，均有末尾 LF：

| 材料 | Git blob | UTF-8 字节 / LF | 实际阅读 |
| --- | --- | --- | --- |
| ENTRY.md | 8633b7b257526c0bf5c3981cff29df5024cd8a23 | 36731 / 472 | 1–240，241–472 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 2354 / 18 | 1–18 |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | 2303 / 23 | 1–23 |
| 批次远端仓库 guide 的本地精确副本 | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | 817 / 30 | 1–30 |

Guide 副本位置为 /workspace/scratch/85835e247d5d/batch15-remote-repository-guide.md。父任务已核对本 unit 本地 298 个文件与固定 owned tree 全部匹配；本记录不把该父任务核对冒充本分支独立重复核对。

### 2.2 原模型和成功条件保持不变

目标仍是三维最近邻、零外场、临界温度的自由无限体积 Ising 状态。归一化须为存在一个固定 c > 0、一个固定 Δ ∈ (1/2,1) 的纯幂 b_a = c a^(3−Δ)。成功需涵盖所有实 a ↓ 0，不是选取子列；需得到 S′ 上的随机场与所有实 Schwartz 测试函数的混合矩极限，并证明非 Gaussian、OS 性质、聚类、离对角光滑核、归一化 Riesz 二点核，以及题面全部有限可容许 Möbius 变换，特别是特殊共形变换。

以下来源中的严格亚临界温度参数、自然方差 V_R、根质量 λ_R、H2、Ac、Gaussian 分支 G、Binder 缺陷趋零，均不自动替换题面归一化或解决 M0。来源的新命题必须在原假设和原对象上成立后才能进入本 unit 的证明链。

## 3. 有界导航、真正的新叶子与未采用候选

先读取非递归根 tree 与 research tree，再读取四个确有变化的 peer 的有界子树。所有 tree 回复均明确 truncated = false。未对整仓库作巨大递归枚举。

| Peer | 上一批最终发布时 tree | 本批 tree | 旧 / 新条目数 |
| --- | --- | --- | --- |
| classic unit 3 | e11a8f47d37051640521d273d6238b1ce44ac7f3 | bbcfaca3220980c8ce1f1e4f2207b812918a2b75 | 77 / 82 |
| 3.3.3 | aff1fd55b3f9519fa1dd13a6b1fa75b5c3cee849 | 767770f307091563892500d5c1f4d8d5a0048e4e | 11326 / 11801 |
| 3.3.7 | 64be9426de70f020347ce52de34104570dd235ef | cd0503bd4c44f5460d1f4fff02863dcae1e29b6c | 299 / 318 |
| 3.3.8 | d80236b1acbbf28b19c963413b7ef8ca7fc0b2c8 | 28cb5a2efde7b7161f16f92f53348fc163accca3 | 296 / 320 |

README 只用于候选选择，实际阅读范围与完整数学阅读区分如下：

| README | Git blob | 实际可见并读取的行 |
| --- | --- | --- |
| classic 3 | b6f31ead42febf39954c435f840f39335c703f1b | 1–50 |
| 3.3.3 | e0aff7d6fa5494d3b7dea662fa5b7603b58fbce5 | 1–90 |
| 3.3.7 | 3137dc7e346784f6044859e34748f540a14fc762 | 1–50 |
| 3.3.8 | 45f65dab245789a636341bf18fc0f7ffab13f40c | 1–48 |

初次合并显示被截断的 README 前缀已单独补读到上表范围，不把未显示部分算作阅读。

classic 3 的七个变化叶子含五个新 work 文件：

| 文件 | Git blob | 字节 |
| --- | --- | --- |
| connected-clock-component.md | 8a6cc31ecb773c752dd83dc6e4957bb3faf3efc5 | 11963 |
| connected-clock-response.md | 5cf6f5450eeb95f8d33e8fbf4faa097850083b8d | 13185 |
| energy-observation-response.md | 05737f48de0574673c3165f1da002d1f03d4451e | 31488 |
| quantitative-fusion-response.md | 2367b1d61fa7b9eca7c5a98cdf6be6d59fce52f4 | 21823 |
| thermal-matrix-response.md | e672ef4ea3998b153ade33c90c8c46ad939f2987 | 31077 |

其 README 所述 Ac 分支与 connected-clock 响应尚保留正响应或有效占据输入；该有界 tree 中未找到与上述新稿成对的独立审稿。本分支止于导航，未完整阅读这些新数学正文，故不采用其定理。

3.3.3 的 429 个变化叶子中，新的 work 数学主稿/审稿对为 FCC 与 MCE。MPC 在上一批最终发布时已经存在且 blob 未变；此次完整读取 MPC 是 FCC 的实际祖先核对，不能把 MPC 的旧临界消失结论记作本批新发现。MCE 只经导航得知涉及高矩、尾部及随尺度增长的选择密度代价，未完整读其数学与独审，不采用。

3.3.7 的 20 个变化叶子含 AF、HG、PK 及审稿。HG 的稀疏平面孔与 H2 条件性容量控制不等于连续宏观 SPν 的损失；PK 明确保留 H2 与 Gaussian 分支 G。两者仅作导航判断，未完整读取，未采用。3.3.8 的 25 个变化叶子中优先 SR；information、geometry、thermal-observation 等新稿只经导航，不从噪声比较或降温逃逸的标题推出原 ν 下正损失。

其余 peer 没有新的 tree，本轮未重新筛查。上一批 CMS / GAS / CCL 不因状态标签重复核查；此次重读 CMS 有具体新证据，即 FCC 对其整个显式证书的新增估计。

## 4. 选定主稿、独审与实际读取账

以下 URL 固定到具体 commit，blob 与相应有界 tree 或已固定来源副本核对。表中所有项目均完整读取实际数学正文；均 CR = 0、末尾 LF。独审内容也完整阅读，未以 PASS 标签替代证明。祖先的“全文”不等于无条件采用其全文所有分支，采用范围另见后文。

| 键 | 固定读取位置 | Git blob | 字节 / LF | 实际覆盖 |
| --- | --- | --- | --- | --- |
| AF | [aperture-four-source.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/aperture-four-source.md) | 68b3d2b25ca79d05ca621799108ea1ebcde2562a | 33454 / 562 | 全文 |
| AFR | [review-aperture-four-source.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-aperture-four-source.md) | 686cda4f3811d3c9ab79c10855bbc93c0e49050a | 29901 / 352 | 全文 |
| SR | [spectral-response-batch-14.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/spectral-response-batch-14.md) | fd01985a27519c316b13a74247adcda4ba8fd0cc | 29815 / 794 | 全文 |
| SRR | [review-spectral-response-batch-14.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-spectral-response-batch-14.md) | 0e9edd7d95d7b54f27cebfa3e28b0e77cd019393 | 10309 / 81 | 全文 |
| FCC | [augmentation-certificate-decay-and-four-component-pool-response.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/augmentation-certificate-decay-and-four-component-pool-response.md) | 09b9d37763014f644685a5c5b5d214c4178e4ace | 25935 / 301 | 全文 |
| FCCR | [review-augmentation-certificate-decay-and-four-component-pool-response.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-augmentation-certificate-decay-and-four-component-pool-response.md) | e0103cafbfcab3ac5bc6c0bc3004c6a4ea050ba8 | 30618 / 288 | 全文 |
| NSC | [native-scale-comparison.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) | 7db1748327847662e001bc7c4babf0a05b32af74 | 18598 / 353 | 全文 |
| FSR | [native-response-scope-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-2/msg/native-response-scope-review.md) | 10cb494297a353f959492e22c11b132fc10c4330 | 6573 / 124 | 全文 |
| NOM | [native-offcritical-mass.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md) | d8858772a223bf7af54f63be08e167327b2c9697 | 11715 / 267 | 全文 |
| FWRR | [native-weighted-response-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-2/msg/native-weighted-response-review.md) | 3763daf2032f02e1246153c59d6ccecb490828e5 | 5082 / 59 | 全文 |
| MPC | [mpc-main.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/mpc-main.md) | 9944565c63581cc78e7e9cae5fb3650603d08706 | 35224 / 390 | 全文 |
| MPCR | [complete-independent-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/complete-review/retained-own-evidence/mpc-review/complete-independent-review.md) | bf284df18fecfa470aa3a4590b44dc49e803f31e | 31209 / 298 | 全文 |
| CFK-MAIN | [cfk-main.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/cfk-main.md) | bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a | 26387 / 350 | 全文 |
| CFK-REVIEW | [cfk-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/cfk-review.md) | 07bd84d90ebf07038b6f313ba83ec99fc6174f55 | 21413 / 211 | 全文 |
| TFK | [colored-cluster-nonpercolation.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md) | 8dfdf81a30e2053922c3c384df079fff39ef6fc7 | 21538 / 365 | 全文 |
| TFKR | [colored-cluster-nonpercolation-review.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/msg/colored-cluster-nonpercolation-review.md) | a5b5cfe2dcd8c5deba50066b1b211aa9e52355dd | 25066 / 163 | 全文 |
| CMS-MAIN | [cms-main.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/cms-main.md) | b751da2f3e8f6d27a6cdde3df8d01a06be11a5ed | 22534 / 233 | 全文 |
| CMS-REVIEW | [cms-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/cms-review.md) | 1c36a6318d4cf39d91bd36fb48ebcbc53fd76ef8 | 34316 / 207 | 全文 |
| SSG-MAIN | [ssg-main.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/ssg-main.md) | b2be1b6e26c1d06df062bf8b198a75efac35821f | 38355 / 421 | 全文 |
| SSG-REVIEW | [ssg-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/ssg-review.md) | 73f402f612cca607eded085a40a31e9600db883c | 41439 / 261 | 全文 |
| SG-MAIN | [sg-main.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/sg-main.md) | 4e52753101323f8d104c95965d2e9829aebdff97 | 9815 / 202 | 全文 |
| SG-REVIEW | [sg-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/sg-review.md) | 22771a99697143861cf82558d14db4f56ecc305f | 8468 / 164 | 全文 |
| GM-MAIN | [gm-main.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/gm-main.md) | 6f15078051f2ec33aea6da8f1c5ada7d7790233f | 15140 / 201 | 全文 |
| GM-REVIEW | [gm-review.md](https://github.com/TheorySwampland/ising-model/blob/130f3e61688ddd472afa8d188106836ecd306800/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/moments-and-four-component-response/fcc/author/sources/gm-review.md) | ceb78ce7dd4c5d6444e8fcf3f187f56ae5095edb | 18212 / 114 | 全文 |

三个新完整主稿/独审对的阅读块为：

- AF：1–200，201–400，401–562；AFR：1–175，176–352。
- SR：1–200，201–400，401–600，601–794；SRR：1–81。
- FCC：1–160，161–301；FCCR：1–150，151–288。

主稿内容指纹：AF 的 SHA256 为 3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2；SR 为 8340e57cc6974816b80c019f1321c4cd0b0d92a4efc10bdbbfb38b63bbc0895c；FCC 为 87df3bba44528c8fd59e8b8869d4f9fbc03f65b89ef89d8d695c7d22407d0a1e。Git blob 与字节/LF 为本记录的主要版本定位。

## 5. AF：有限 pin 非线性、四源与噪声密度

### 5.1 原状态、投影与零模式

AF 使用原临界零场 NN Ising 状态。平面 P = {0} × Z²，U 是实奇有界 cylinder，X 是预先固定有限 pin 集 K 上的自旋向量。记 C = E XXᵀ、g = E XU、b = C⁻¹g、R = U − bᵀX、N = E(R | X)。固定有限 K 的 C 可逆性来自有限能量和全部 pin 模式正概率；不是无限平面协方差算子的有界逆命题。

三 pin 时，令 ρ_ij = E X_i X_j，q = (ρ_23,ρ_13,ρ_12)，H = X_1 X_2 X_3 − qᵀC⁻¹X，v = 1 − qᵀC⁻¹q。实际八模式的全支撑保证 v > 0，并给出

\[
 \|N\|_2^2=\frac{\Gamma_R^2}{v},\qquad
 \Gamma_R=\kappa(R,X_1,X_2,X_3)
 =\Gamma+2\sum_\ell b_\ell\rho_{\ell j}\rho_{\ell m},
 \quad \Gamma=\kappa(U,X_1,X_2,X_3).
\]

分母来自实际 pin 模式概率，模式概率为
\(2^{-3}(1+\sum_{i<j}\rho_{ij}\eta_i\eta_j)\)。
不能改成独立 fair pins 后保留相同 posterior 分子。重复 pin 的剩余累积量为零，是 E(RX_i) = 0 的结果；原 U 的重复 pin 累积量一般为 −2 g_i ρ_ij，不能直接删除碰撞。

AF3 中 aperture 组合的更上游 AP 主稿和独审本分支未读。上述有限投影代数可独立采用；无限 aperture 的投影分解不在本轮采用范围。

### 5.2 条件性尺度接口

AF4 明确假设逐点 H2：
\(G(x,y)\le C(1+|x-y|)^{-2\Delta}\)，Δ ∈ (1/2,1)。
这是未付输入，不是从题面已有 M0 或二维结果推出的事实。

在固定 bulk-plane 距离、三 pin 两两宏观分离的设置下，AF 的
\(U_a=c a^{3-\Delta}\sum f(ax)\sigma_x\)、
\(T_a(h)=c a^{2-\Delta}\sum_{P}h(ax)\sigma_x\)
满足 ρ = O(a^(2Δ))、g = O(a^Δ)、Γ_R−Γ = O(a^(5Δ))、v = 1+O(a^(4Δ))、Γ = O(a^(3Δ))。据此，稿内误差控制为

\[
 \left|a^{-6\Delta}\|N\|_2^2
       -(a^{-3\Delta}\Gamma)^2\right|\le C a^{2\Delta}.
\]

对三个固定非零、非负、两两不交的平面测试源及非负 bulk f，令 K_a 为负四点累积量，E_a 为对应三 pin 剩余能量的非负加权和，W_a 为权重质量。逐点令 k = −a⁻³ΔΓ，则 0 ≤ k ≤ B，W_a → ∏∫h_i > 0，且

\[
 E_a=a^6\sum w\,k^2+O(a^{2\Delta}),\qquad
 K_a=c^3a^6\sum w\,k,
\]
\[
 \frac{K_a^2}{c^6W_a}-Ca^{2\Delta}
 \le E_a\le \frac{B}{c^3}K_a+Ca^{2\Delta}.
\]

因此，在该假设和固定正源设置内，正 liminf 与消失可双向传递。稿件没有建立其中任何正下界。此式也没有把所有三 pin 子空间变为正交 frame，故不能把求和所得 E_a 认作全平面的总非线性投影能量。

### 5.3 电流、噪声与 signed 边界

AF20 的四源 switching 在完整 allocation fiber 上进行，公式
\(-\kappa_4=2G_{12}G_{34}\mathbb P(\text{四个 occurrence 连通})\)
保留碰撞。无限自由体积通过加权振幅与局部矩极限传递；不能只凭局部弱收敛直接传递一个全局连通事件。

固定 K 的观测 \(Y=\sqrt t X+Z\) 使用
\(L_X(y)=\exp(\sqrt t\,y\cdot X-t|K|/2)\)、
\(p(y)=E L_X(y)\)。
两 replica 的密度是 \(\phi(y)L_{X^1}(y)L_{X^2}(y)/p(y)\)，r replica 的分母是 p^(r−1)。这里的一个 p 与 source normalizer 都不能遗漏或多除一次。t → ∞ 的识别结论是固定 K 的结论；误差可由 |K|e⁻ᵗᐟ² 控制，未给出增长 K 与大噪声参数的可交换极限。

线性噪声投影为
\(\ell=\sqrt t\,g^\top(I+tC)^{-1}Y\)。
其剩余能量趋向上述 pin 剩余能量；噪声 score 的三次检验给出 t^(3/2) 倍的原四点累积量。AFR 已明确要求 AF34 的检验分母排除零向量；当前完整版本增补三个检验方向均非零，并在相应正源断言中保留不交支撑。因此当前版本可按这些量词使用，不能沿用未修复版本的无条件比值。

固定有限维、|X| ≤ L、|U| ≤ M、tL² ≤ 1 时，AF35 的首个非线性项为
\(t^3\|\Gamma\|_F^2/6\)，余项受 \(CM^2(tL^2)^4\) 控制。这一 Hermite / 密度展开完整保留分母。若 pin 数 k 增长，则 L² = k；对宏观 U_a，M 可达 O(a⁻Δ)，相对余项含 \(a^{-2\Delta}t k^4\) 的代价。固定 K 的正确展开并不支付宏观增长支撑的均匀误差。

Brownian 观测的滤波导数确实给出平方协方差积分；此积分没有提供零外场三次 score 的固定正下界。单 pin 示例的 N = 0 而有限噪声非线性能量暂为正，也说明“有噪声下存在正响应”不能替代 pin 极限剩余能量的正性。

采用边界：有限 pin 公式、固定维噪声密度与有明示 H2 的条件性正三源接口。AP、BS 的完整上游数学未读；AFR 对 H2 + Gaussian 分支下全平面消失的组合引用不作为本批新结论采用。AF 没有给出 signed Ward 测试的正核替代，更没有把其平面源律变成 SP/PV 的 ν。

## 6. SR：严格亚临界 NN 能量谱界

### 6.1 原对象与 marked PSD 输入

SR §§2–5 在原零场、齐次 NN 模型、β ∈ [β_*,βc)、β_* > 0 上证明，未预设 Ac 或 Gaussian 分支。每条无向 NN 边按三个正坐标方向恰计一次，
\(\varepsilon_{x,i}=\sigma_x\sigma_{x+e_i}\)。
p 是每点 log partition function，不含额外 β 除数；χ 是同温度有限 susceptibility。

固定两个标记 a,b，矩阵
\(Q^{ab}_{uv}=-\kappa_4(\sigma_u,\sigma_v,\sigma_a,\sigma_b)\)
半正定。此次已查 Duminil-Copin–Serafin–Sorensen 原文 Corollary 1.3 及其证明：任意实外场下 a,b 的协方差不超过零场值，因此对任意 signed 外场方向，在零场极大点取有限体积解析 Hessian 得到 Q ≽ 0。标记碰撞包含在同一导数公式中。该结论不声称沿 λg 的协方差单调；原文 Remark 1.4 正好否定这种额外推广。

GKS、Lebowitz、IR/MMS 给出非负能量协方差、marked 和的绝对支配，以及
\(G_\beta(x,y)\le G_{\beta_c}(x,y)\le C/(1+|x-y|)\)。
微分和无限和交换先在一个严格亚临界紧温度区间内用更高的 \(\bar\beta<\beta_c\) 支配，再取极限，不在 βc 点直接交换。

### 6.2 Gram 比较保留比值项

记

\[
 A_i=\sum_{u,v}\operatorname{Cov}(\varepsilon_{0,i},\sigma_u\sigma_v),
 \qquad
 B_i=\sum_{x,j}\operatorname{Cov}(\varepsilon_{0,i},\varepsilon_{x,j}).
\]

A_i ≤ 2χ²，χ′ = Σ_i A_i，p″ = Σ_i B_i；源指标和 NN 边方向的计数没有额外 factor 2。

对一条固定 NN 标记边 (a,b)，设
\(H_u=\sqrt{G_{ua}G_{ub}}\)、\(r_u=\sqrt{G_{ua}/G_{ub}}\)。
NN 路径下界以 tanh β_* 控制 r_u 上下界，并使 H_u 与 G_ua 可比、ΣH_u 与 χ 可比。由 Q 的 Gram 表示得到单位向量 v_u，精确式为

\[
 \operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v)
 =H_uH_v\left(\|v_u-v_v\|^2+
                 \frac{(r_u-r_v)^2}{r_ur_v}\right).
\]

第二个比值项不能丢掉。把 z_u = (v_u,r_u) 与 H 权重重心比较，得到加权离差受 A_i/χ 控制。空间近区用 IR 平方的球和，远区用 Gram 离差，给出

\[
 B_i\le C\left(R+\frac{A_i}{R\chi}\right).
\]

文中还保留一般 bubble profile 的版本；优化近远半径得到

\[
 (p''(\beta))^2\le C\left(1+\frac{\chi'(\beta)}{\chi(\beta)}\right).
 \tag{SR15}
\]

### 6.3 谱界与端点预算的真实范围

能量协方差非负，Schur 行和给任意有限实 NN 单键系数 b_e：

\[
 \operatorname{Var}_\beta\!\left(\sum_e b_e\varepsilon_e\right)
 \le C\sqrt{1+\chi'/\chi}\sum_e b_e^2 .
 \tag{SR16}
\]

相应三个方向的 Fourier 能量矩阵连续、半正定，并在每个 k 受同一上界控制。这允许 b_e 带符号，仍只涉及 NN 单键线性组合。主稿没有给 Q⁰ 的共享端点 Hessian、次近邻双自旋或一般多自旋插入的相同界。该 β 依赖系数在 β ↑ βc 时可以发散。

积分直接给

\[
 \int_{\beta_1}^{\beta_2}(p'')^2\,d\beta
 \le C\!\left(\beta_2-\beta_1+
             \log\frac{\chi(\beta_2)}{\chi(\beta_1)}\right).
 \tag{SR18}
\]

端点细化另外使用完整 finite first-entry response 输入。将其在原同温度状态下正确收缩，得到
\(\beta B_\beta\chi'\ge\chi(\chi-B_\beta)\)，其中 \(B_\beta=\sum_xG_\beta(0,x)^2\)。
IR 的近区与远区分割给 B_β ≤ C√χ。结合 χ ↑ ∞，得到 χ′ ≥ cχ^(3/2)，积分方向是

\[
 \chi(\beta)\le C(\beta_c-\beta)^{-2}.
\]

该式是粗上界，不是临界指数等式。代回可得
\(\int_{\beta_*}^{\beta_c-\epsilon}(p'')^2
 \le C[1+\log(\epsilon_0/\epsilon)]\)，
故对每个 α > 0，
\(\int_{\beta_*}^{\beta_c}(\beta_c-\beta)^\alpha(p'')^2<\infty\)。
未得无权积分有限或 βc 的点态 p″ 有限。SR19 的对称压力 Bregman 上界只控制相应温度区间的压力差，不等同于全局 RN 密度上界。

这部分的 operative 祖先 NSC、FSR、NOM、FWRR 均完整读取。经典 NEC 的 aaba91fafbab81553cf285d028b683d4db32dd2c / 20999 B / 536 LF 在 batch14 已全文阅读，本批没有无新证据再次全文阅读；SR 正文重新给出的 Gram 核心推导已按本批全文核对。

FSR 使用任意有限自由铁磁图及非负边权 K_e；first-entry 项保留边两个端点，系数为一。其收缩式为

\[
 2F_z^2\le 2\sum_a w_aF_aG_{za}^2
 +\sum_{\{u,v\}}K_{uv}(G_{zu}^2+G_{zv}^2)
       \operatorname{Cov}(M_w^2,\sigma_u\sigma_v).
\]

重复物理点通过形式上分开的 marks 保留，δ ↓ 0 后恢复经典模型。NOM 中同温度 susceptibility 收缩先固定 β，以有限 w_R ↑ 1，再取原状态极限，避免把带截断源的协方差替换成非局部未定义量。NSC 的有限矩阵 Loewner 逆比较和其限制均已读；本批未从中推得临界无限矩阵逆有界。

### 6.4 单独保留的 Ac 分支

SR §6 的局部降温分支另外假设 Ac，使用全支撑正 envelope 的 V_N ≍ N^5 与相应 D_N → 0。在原触及 cube 的全部边（含跨边界边）上施加
\(Q_\theta\propto e^{-\theta E_N}\mu\)。
native window、marked 势下界、raw D_s 的耦合单调性与有限占据预算构成该分支的输入。文中得到

\[
 \operatorname{Var}_{Q_\theta}(E_N)
 \le C(N^3+N^4D_N^{1/4}),
\quad
 a_N=N^{-1}+D_N^{1/4},
\]
\[
 D_{\rm KL}(Q_\theta\Vert\mu)
 +D_{\rm KL}(\mu\Vert Q_\theta)
 \le C(\theta N^2)^2a_N .
\]

稿件保留 θN²√D_N 的 window 约束和 N⁻¹ 项。raw 四点亏损在耦合下可比较不意味着 normalized Binder quotient 同样单调。此次 SR 正文和独审虽全文读取，但 Ac / native-spectral-rate 的完整祖先未在本分支重新读全，因此本批采用重点限于无 Ac 的 §§2–5；§6 仅登记为明确条件分支，不能给原 SPν 的正损失背书。

## 7. FCC：整个 CMS 证书消失与四分量池余项

### 7.1 原双源律、已查询历史与物理补全

原有序 source pair 分布是
\(\pi_w(a,b)=w_aw_bG_{ab}/V\)，\(V=E_\mu M_w^2\)。
生成 marks 的分布为 π_w，target marks 是独立同分布的 π_w；生成 source current 为 (a△b,∅)。保留所有有序碰撞和空 source 的情形。

ordinary 完成历史 β 包含实际 marks、两条整数 current 的答案与实际查询边集 F_β。观察池 \(E=A_\beta\cup V(F_\beta)\)。残余图 H = G∖F_β 的 vacuum 补全须恢复
\(N=z^1+z^2+m^1+m^2\)，再用原物理图上的 K_G(N)。不能换成 fresh H 核 K_H，不能把原 π_w 改成残余图的 π_H。

选择权 j 是非负、precolor / current 可测并有固定界 B 的密度。在已定义的 OC / LH sector 内，实际 decrement 与归一化 auxiliary hit 产生此类界，但这不把 j 变成整概率空间的全局事件，也不把未来 compensator 当作当前已知量。一般 j 必须同时保留在 Bayes 分子与分母中；只有真正 record 可测的因子可以约去。

### 7.2 补全核与新上界

N 的 raw current components K_i 包含孤点，各有质量 \(a_i=\sum_{K_i}w\)。在原 K_G(N) 中先取独立 fair q_i，同色间按原参数补加边得到 Ω，再按 augmented component 取独立 spin sign。两 replica 的物理输出仅在 reference η 下独立；自然混合由实际 h_w 偏置，不能在该偏置后重用独立 replica 假设。

令
\(C=\sum_i a_i^2\)，
\(A=E_N(\sum_D A_D^2)=E_N(M_w^1)^2\)，
\(A_D=\sum_{i\subset D}a_i\)。
恒有 0 ≤ C ≤ A ≤ W²，W = Σw。设 P_ij 为两 raw components 经 Ω 连通概率，d_i = Σ_{j≠i}a_jP_ij。CMS 的完整显式正证书是

\[
 L=C^2+4J+4T,\quad
 J=\sum_{i<j}P_{ij}a_ia_j(a_i^2+a_j^2-a_ia_j),\quad
 T=\sum_i a_i^2d_i^2.
\]

FCC 的真正新增有限估计为

\[
 0\le L\le 8CA-3C^2\le 8CA.
 \tag{FCC8}
\]

核对方式：J ≤ Σ_i a_i³d_i ≤ C(A−C)；对 T 先作 Jensen，再按 augmented component 分组给 T ≤ CA。该上界针对一个已知正下界证书，不是对完整条件四次乘积的上界。

### 7.3 原临界、所有实尺度上的证书消失

使用全支撑正 Gaussian 权 \(w_R(z)=e^{-|z|^2/(2R^2)}\)，原 V_R 和 \(\lambda_R=\sum_z w_R(z)G(0,z)\)。不把 V_R 改为题面已经存在的纯幂方差。

MPC 已有且本批追证的输入是
\(X=C/V\)：EX → 0、EX⁴ ≤ 105√3、EX² → 0。FCC 新控制增强质量 \(Y=A/V\)：EY² ≤ √315。后者由条件 Jensen、自然密度的 L² 界 ≤ √3，以及原状态的八阶矩配对上界 105V⁴ 得到。因此

\[
 e_R=E(XY)\le 315^{1/4}(EX^2)^{1/2}\longrightarrow0,
\]
\[
 \frac{E[jL]}{V^2}\le 8B e_R\longrightarrow0
 \quad(R\to\infty,\ R\text{ 为全部实尺度},\ B\text{ 固定}).
 \tag{FCC12}
\]

这一结论不假设 Binder 缺陷趋零或原标度极限存在。它确实排除了用整个当前 CMS 显式证书取得固定正质量的办法；因为 L 原本只是下界，L → 0 不能推出 \(E[jE_N U^2]\to0\)，也不能推出实际观察能量消失。

### 7.4 四个不同 raw components 与 actual pool

对于 0 ≤ v ≤ w 且 precolor 可测的子权，b_i = Σ_{K_i}v。记
\(T_N(w,v)=E_N[M_w^1M_w^2M_v^1M_v^2]\)。
令 \(f_{ij}=q_i1_{\{K_i\leftrightarrow K_j\text{ in }\Omega\}}\)、f_ii = q_i。固定补边 coins 后，f_ij 是 q 的递增奇函数；独立 fair q 的关联性给 E f_ij f_kl ≥ 0。这里没有假定 q 在给定 Ω 后仍独立，也没有声称每个实现的乘积都非负。

稿中 R_N(w,v) 保留四个不同 raw component 的项，以及在两个 augmented component 间由 H_D = A_DB_D−Σ_{i⊂D}a_ib_i 构造的正项。完整代数核对给

\[
 0\le T_N(w,v)-R_N(w,v)\le10CA.
 \tag{FCC16}
\]

误差按含对角的项 2CA、四种 raw 指标重合 4CA、spin variance 的 c_D 部分 4CA 分配。少于四个 raw components、零质量和孤点均按该公式处理。所谓“四 component”是恢复后的原 current component，不是新抽四对源，也不是增加 observer 已知信息。

取 \(v=w1_E\) 为实际历史可测池权，记
\(\kappa=V^{-2}E[jT_N(w,v)]\)、
\(r_4=V^{-2}E[jR_N(w,v)]\)。
在同一原双源历史律下，

\[
 0\le\kappa-r_4\le10B e_R\longrightarrow0.
\]

此式明确识别了一个可能支付宏观池能量的正量，尚未给出 r_4 的正下界。

### 7.5 高斯观察与方差分母

原 Gaussian channel 为
\(Y_z^r=\sqrt{\alpha w_z/\lambda}\,\sigma_z^r+Z_z^r\)。
合法 pool statistic
\(S_r=\sum_E v_zY_z^r/\sqrt{w_zW}\)
只用 β 和两份池内观察，不公开 N、q、Ω。记
\(\mathcal A=\lambda W/\alpha\)、
\(\rho=\sum v_z^2/(w_zW)\le1\)、
\(k=V/\mathcal A\)。
若 m 是所选 sector 的总质量，则原分母保留为

\[
 \operatorname{Energy}\ge
 \frac{k^2\kappa^2}{m+6Bk+3\sqrt3\,Bk^2}
 \ge\frac{k^2r_4^2}{m+6Bk+3\sqrt3\,Bk^2}.
\]

m = 0 分支需按零贡献定义，不在零质量 sector 上写未经定义的比值。分母来自两份噪声展开的全部项，使用 kernel 平均后的非负多项式比较；不能以逐点 \(|M_v|\le|M_w|\) 替代，后者对 signed spin 和不成立。

有界正 sine observable 还给
\(2\int UF_t\ge e^{-t^2}t^2kr_4-(\sqrt{31185}/3)Bt^4k^2\)。
六次混合矩的界用加权 AM–GM 和实际 h_w 的矩代价，不用不成立的逐点绝对值比较。

SSG31 的 Gaussian 比较下界和 GM5 的 Fourier 上界分别给 \(c_G\alpha\le k\le\alpha\)。MPC 历史引用中的上、下界来源定位在此次核对中区分清楚。若能另证正 r_4，并固定 B、控制 α，可得到与 α²、α 对应的能量和响应尺度；当 α ↓ 0 时，不能宣称未归一化的能量仍有固定正底。

QAC 下的 bulk 正质量只在明确的 Binder 缺陷趋零分支与正 sector 质量下成立。QAC 完整上游未在本分支重新读全，故本记录只登记 FCC 的条件性用法，不把它作为新的已证临界非 Gaussian 事实。更关键的是 \(R_{\rm pool}\le R_{\rm bulk}\) 只有上界方向；LH 的 auxiliary hit 不保证 pool 包含所需 marks。bulk 正不能反推 pool 正，full/pool 的比较也不等于 native/fresh 的额外损失。

## 8. FCC 关键祖先：实际核对到的原模型传递

### 8.1 MPC 的 raw component 消失

完整 integer-current allocation switching 给

\[
 Z^{a\triangle b}Z^\varnothing\,
 P^{a\triangle b,\varnothing}(x\leftrightarrow y)
 =Z^{a\triangle b\triangle x\triangle y}Z^{x\triangle y}.
\]

所有物理碰撞，包括 x = y 与空 toggle，保留。除以 source partition 后再乘原 π_w(a,b)，恰好消去一个 G_ab；独立 target π_w 在未选择的期望中积分为一。由此

\[
 E C_N=V^{-1}\sum_{x,y}w_xw_yG_{xy}
                E_\mu(M_w^2\sigma_x\sigma_y).
\]

四点配对保留两条 crossed 项：
\(E(M_w^2\sigma_x\sigma_y)\le VG_{xy}+2F_xF_y\)，
其中 \(F_x=\sum_yw_yG_{xy}\le\lambda\)。所以

\[
 EX\le B_G(w)/V+2\lambda^2/V .
\]

SG 的已证弱下界 χ_N ≥ cN^(4/3)、IR 的 G(x) → 0、SSG 的离散 Gaussian 下界 V ≥ c_GλW，足以得到 λ_R → ∞ 和 λ_R/W_R → 0。对固定 L 分割近远区：
\(B_G/V\le |B_L|/(c_G\lambda)+\epsilon_L\)、
\(\lambda/W\le |B_L|/W+\epsilon_L\)。
先 R → ∞，后 L → ∞，得到所有实 R 上的 EX → 0。更强的 susceptibility 精化并非本证明所需。

由 X² ≤ E_N U²、X⁴ ≤ E_N U⁴、自然密度 L² ≤ √3 和原八阶矩配对上界，得到 EX⁴ ≤ 105√3，再以 Hölder 得 EX² → 0。非负 w 是核心条件；没有将其推广到一般 signed 原源。MPC 可量化的旧幂次界仍属旧结果；本轮不把 FCC 中固定 B 的新结论未经计算改成随 R 任意增长的 B_R 版本。

### 8.2 CFK：source normalizer 与真实无限体积 current

有限体积 current–FK 补全保留 raw isolates 和原 NN 耦合。两 current 的 total 在同色图 H(q) 上对应参数 2J，原 coins 概率 1−e⁻²ᴶ 产生参数 1−e⁻⁴ᴶ 的 FK2 边。reference B 的两物理 spin 边际独立；marked 输出使用一个正确 source 分母。

隐 marks 密度可写为
\(\rho=C^{-1}\sum_D W_D^2
 =E_B[X^2/C\mid q,\Omega]\)，
满足 L² 界；物理密度
\(h_w=E_B[\rho\mid\sigma^1,\sigma^2]\)。
零条件纤维按零贡献处理，重复生成 marks 所属 component 保留。这给自然混合所需 h_w，而不是将自然混合直接认作独立双 spin law。

固定有限边集的 current 概率生成函数是有界局部 spin 观测的比值，分母是固定 G_ab > 0。路径下界和第一矩控制给局部 tightness，概率生成函数确定原自由无限体积 current 分布。此阶段还不足以传递全局连通事件；下一步骤补足。

### 8.3 TFK：先 fixed-root 完整簇，再增大源

TFK 在积分掉受约束的隐藏变量后，对 plus-color 边际证明统一双侧有限能量。强制开启一条 plus 边的映射包含端点改色和有限邻边清除，至多 11 条相关边、至多 2¹³ 个前像；关闭边有单独单射下界。该有限能量结论属于积分后的 plus 边际，不属于保留全部隐藏约束的 joint law。

局部上下界通过 martingale 传到全外部条件。stationarity 与有限能量允许使用 Burton–Keane 的至多一个无限簇定理；不用预设 ergodicity。先用有限局部路径得到 distinct x,y 的 plus 连通上界 G(x,y)/2，再以空间平均平方和 G(x) → 0 排除正无限簇概率；minus 由颜色对称处理。

因此固定有限组 roots 的完整 typed clusters 是有限的。完整有限簇的 atom 是局部可判定事件，所有 atom 的极限总质量为一，故得到该可数状态空间的 total variation 收敛。这不是全无限配置的 TV 收敛。

借 CFK 的 L² 密度控制，current 的 fixed-root 出球概率由 reference cluster 出球概率控制。限序必须是：固定源和有限 roots，外部体积 → ∞，再球半径 → ∞。完整 current atoms 包括内部所有整数答案及关闭边界；如此才把 finite-volume switching 的全局 x↔y 事件传到原无限体积 current。

为抽取一个指定生成 source sector (a,b)，可先选对这些 marks 有正权的辅助有限源，再利用 fixed-source sector 的正极限概率和联合完整簇 TV，最后除以该概率。结果不依赖辅助源系数。固定可和源的 cutoff 有原 marked-space TV 代价；两份独立 source priors 同时截断时保留两份正则化因子。顺序为固定 source 的外部极限、固定 R 的全 Gaussian 源恢复、最后所有实 R → ∞。未得到增长 R 的均匀簇尾界或任意自适应 finite-volume 停止时的无条件连续性。

### 8.4 完整阅读与有限采用的进一步划界

CMS、SSG、SG、GM 的主稿与独审均完整读完。此次各自采用的 operative 内容为 CMS 的完整显式证书和有限 moment 控制；SSG 的原历史/物理观察定义、自然源密度与 Gaussian 比较下界；SG 的弱 χ_N ≥ cN^(4/3)；GM5 的简单 Fourier 比较上界。

GM 的 Gaussian w 可和且正定，G 有非负谱测度，因此 F = G*w 正定而 |F(y)| ≤ F(0) = λ；其非负性由 G,w ≥ 0 保证。这个证明已从正文/独审核算。GM 的更大 IIC 结论需要 AR / CT 等祖先，本轮未追这些 IIC 部分，不予采用。SG 独审还讨论更强的严格 susceptibility 增长；相应新主稿未在本轮阅读，所以只采用本次已完整读到的弱下界。

CMS 的 ordinary bubble / loss 中另外引用的 IH、OC、LH、NPF 证明链未在本轮重新完整阅读，不从它们推出新 SPν 下界。FCC 对固定 current 可测有界 j 的新增证书消失不依赖该未读链；涉及具体 ordinary policy 的结论保持它们原定义。TFK 的其他 four-mark / sparsity 结论虽正文可见，其非本次 operative 祖先没有继续展开，不在本轮采用范围。

## 9. 经典原文与实际读取边界

只把 primary technical sources 用于数学输入。下表区分原文完整证明输入、原文局部读取和导航；PDF 解析行是工具提取文本行，不冒充 PDF 页码。

| 原文 | 固定版本与实际阅读 | 此次用途与边界 |
| --- | --- | --- |
| [Duminil-Copin–Serafin–Sorensen](https://arxiv.org/pdf/2107.09243v3) | 2107.09243v3，2022-03-28，13 页；提取行 0–250 与 890–941。初始截断的 110–250 已补齐。 | Corollary 1.3 任意外场 covariance 的零场极大性及其完整证明；由有限解析 Hessian 独立取得 marked PSD。没有声称完整读完该论文全部定理证明。 |
| [Björnberg](https://arxiv.org/pdf/1205.3385) | PDF header 确认为 1205.3385v2，42 页；提取行 0–245 及 2850–3220。 | Lemma 3.1、finite switching 和 (64)–(68) 的完整 first-entry 证明；保留进入边的两个端点与局部几何。论文全局 torus 使用范围不自动变成有限任意图结论，下一项核对其局部表示域。 |
| [Björnberg–Grimmett](https://arxiv.org/pdf/0901.0328) | PDF header 0901.0328v2，2009-06-24，52 页；行 30–65、450–696、729–952、1290–1454；另外 find 输出实际可见 2976–3107 与 3215–3580。 | §3.1 的一般有限图、删间隔域及有界可变非负 λ,δ,γ；Theorem 3.1 的表示设置；Lemma 3.3 的完整局部分解及证明；§4 一般域范围与 (5.10) 双向 entering-edge 计数。未完整阅读整篇，也未读 3108–3214 间隙。 |
| [Duminil-Copin–Panis](https://arxiv.org/html/2404.05700v2) | v2，2025-01-10；HTML 行 39–142 全部，初始截断 52–62 已恢复。 | 原零场自由 NN 状态、临界 susceptibility、MMS/IR、sharp length 定义、Theorem 1.2 的陈述，以及 Theorem 1.3 从 (1.14)–(1.19) 的完整推导。Theorem 1.2 的全文 reflected-current 证明不在本轮原文全文阅读范围。 |
| [Burton–Keane](https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf) | 6 页；完整提取文本行 0–166，按 0–98、99–166 阅读。 | finite energy 定义与 Theorem 2 的 stationary 范围、bond 扩展、不预设 ergodicity。完整提取文本已读；部分 OCR 展示公式缺失，因此不声称逐页视觉复核全论文数学。TFK 自身的具体 finite-energy 映射、原模型和非局部传递已经独立核对。 |
| [Kamijima–Sakai](https://arxiv.org/pdf/2501.06592) | 恢复的无版本 URL 对应 PDF header 为 2025-09-01；34 页。仅 header 和 Lemma 4.1 的导航片段。 | 未完整读取其 (4.15)–(4.19) 证明，不作为另一个已全审的 operative 原文。FSR 的 finite 输入通过上述 Björnberg / Björnberg–Grimmett 实际范围核对。 |

原文使用的正负条件分别保留：DSS 的任意 signed 外场可用于 Hessian PSD；Lebowitz 对正权磁化矩和 FCC Gaussian 权的配对上界仍只在非负源展开中使用。这两种“允许 signed”的位置不能互换。

检索和读取失败如实登记：1205.3385v2 的版本化 PDF / abs、2501.06592v2 的版本化 PDF、0901.0328v2 的版本化 PDF 初次回复 DisabledError；Cambridge qimfinalUS.pdf 回复 502。随后仅作有界 primary URL 恢复，1205 / 0901 的无版本 PDF header 确认了实际版本。失败 URL 不算已读。没有使用检索中出现的第三方数学转述来替代原文输入。

初次批量源稿读取后，UTF-8 计数辅助代码因 V8 无 TextEncoder 抛错，但 fetched 原文已存储；随后改用 Unicode code point 字节计数并逐项核对，不把该元数据故障误报成来源下载失败。没有因此重复索取全部源稿。

## 10. 失败方向与本 unit 接口账

| 欲采用的跳步 | 当前证据 | 保留的失败或未付项 |
| --- | --- | --- |
| AF 的正三源公式直接给三维非 Gaussian | 三 pin 精确正平方与条件性 H2 加权接口成立。 | H2 与 K_a 的正 liminf 均未付；full plane 能量不是这些非正交三 pin 子空间的简单总和。 |
| 固定有限噪声下 positive response 推出 pin 或宏观 positive loss | AF 的 p 分母和固定 K 极限已精确。 | 可能只有有限噪声非线性；K 增长带来 t k⁴ 与 U 的尺度代价；不存在该推断的统一正界。 |
| SR 的 signed b_e 直接覆盖 signed 原形变应力 | SR16 正确涵盖任意有限实 NN 单键系数。 | Q⁰ 的共享端点 Hessian / 次近邻项、contact 合并、βc 极限与 GT27 均没有出现在该定理对象中。 |
| 带正幂温度权的 p″² 可积性推出临界 p″ 有界 | 对数预算与所有 α > 0 的带权积分正确。 | 无权积分与点态临界界仍缺；不能交换 β ↑ βc 与空间/形变极限。 |
| CMS 原 raw-square 消失后，增强显式证书可提供正常数 | FCC 证明整个 L ≤ 8CA，固定 B 下 E(jL)/V² → 0。 | 该特定证书路径已被新估计封闭；L 是下界，消失不能推出完整能量消失。 |
| bulk 四分量正质量推到 actual pool | FCC 精确识别 R_pool，且 T_pool−R_pool 是 o(1)。 | R_pool ≤ R_bulk 的方向无法反转；LH hit 不是四 raw-components 入池。 |
| 改 source prior / residual kernel 获得较易的正概率后回传 | 原 π_w、j、整数 record、K_G(N) 均已有精确恒等式。 | π_H、fresh K_H、遗忘已查询答案或多除 source normalizer 改变实验，必须另证传递代价。 |
| fixed-root cluster TV 允许所有增长支撑极限 | CFK/TFK 充分支持固定源、固定 roots 的非局部 current 连通传递。 | R 随体积增长的统一 tail、任意 adaptive stopping 的 TV 与完整无限配置 TV 均未证明。 |

与本 unit 的 SP/PV 连接时，ν 必须继续是原已查询历史下的实际 source-pair 混合；query 全量、原 q、所有整数答案、原 V 的方差分母不能删改。本轮三候选没有提供这些全部条件下的正宏观方差损失。FCC 仅在一个已经保留该类 source normalizer 的相邻实验中识别了明确的正四分量池目标；用它支付本 unit ν 仍需建立真实实验之间的接口。

本轮没有把新的技术上界误报为 M0 纯幂归一化、非 Gaussian 见证的正幅度、OS–Möbius 的极限交换或特殊共形 Ward 闭合。对这些原题前提维持未闭合状态。

## 11. 保存与接续

本分支的来源筛查正文至此冻结候选范围。所有数学采用均限定在完整读取并实际核对的内容，部分读取和未读分支已逐一登记。后续若有原模型正池质量、βc 点态谱界、Q⁰ 新对象界或 source-preserving 损失下界的真正新证据，再对相应版本补读；不因其他 unit 的状态更新无新证据重复验证。

本分支未参与本批根稿的新数学推导，预留完整非作者复核。收到确切冻结 blob 后，另按父任务指定文件保存审稿；本来源筛查不替后续新稿作结论。


