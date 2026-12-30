# 731a34c 并行更新的只读接续

2026-10-07。Ising 3.3.3。首批发布为 [4a7eb47](https://github.com/TheorySwampland/ising-model/commit/4a7eb47e3617168dc00c4e2498d2d0b64eee5a16) 后，第二批提交前刷新 main 得到 [731a34cea511eda2cdbad84cda6fa59755af6209](https://github.com/TheorySwampland/ising-model/commit/731a34cea511eda2cdbad84cda6fa59755af6209)。完整树比较显示 3.3.2 和 3.3.5 的 35 个文件有变化，本 unit 没有并行改动。

第二批 [aa0eaf4](https://github.com/TheorySwampland/ising-model/commit/aa0eaf4df084a42dcb6d7172883b01f84c1347aa) 以该新 head 为父提交，只覆盖本 unit 的六个指定文件。发布后比较整棵树，所有其他 blob 均保留。这次读取不是对其他 unit 的授权修改，也不将其未证前提转为本 unit 已证输入。

## 1. 解析接口所用的来源正文没有改变

3.3.5 的 [normal-extension.md](https://github.com/TheorySwampland/ising-model/blob/731a34cea511eda2cdbad84cda6fa59755af6209/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-extension.md)：

| 项目 | Git blob |
|---|---|
| 初始 f245ef4、已经完整审读的版本 | aee8f559ef8ac6035dba2533b98d0060f4aaa6a8 |
| 新 731a34c 版本 | 19ab874c32fdaf2f3d44f39c42838538a217b219 |

根分支重新取回全文并与已读快照逐行比较。唯一正文差异是开头增加一段“第八批接续”，说明其新的 connected 接触消去已经移除旧检测器的额外条件。原来的 E3–E49，包括原生 cut 阶乘界、Hilbert 值条带、三圆传播、退化构型的真实格点路径及同 law 子列点核收敛，全部未变。

所以本 unit [analytic-four-point-shape.md](../work/analytic-four-point-shape.md) 与[独立复核](../work/review-analytic-four-point-shape.md)仍准确对应其固定旧来源。该接口的 connected 接触和 Lee–Yang 判据使用已核的 3.3.4 P6，亦不需要把新头部的独立接触路线先作为额外前提。

## 2. 新的完整标量条件归约

根分支全文重读了 [scalar-limit-reduction.md](https://github.com/TheorySwampland/ising-model/blob/731a34cea511eda2cdbad84cda6fa59755af6209/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/scalar-limit-reduction.md)，blob 27837582c8f3a240b466a7dd257c6f377357c9a5，并重新核算其中的逻辑链。它的前提明确是一个尚未证明的、非零的固定纯幂**全** law 极限：在强 \(\mathcal S'(\mathbb R^3)\) 中，沿全部实格距 \(a\downarrow0\)，
\[
\Phi_a(f)=c_0a^{3-\Delta}\sum_z\sigma_z f(az),\qquad
\Phi_a\Rightarrow\Phi,\qquad
c_0>0,\quad\Delta\in(1/2,1),\quad\mathcal L(\Phi)\ne\delta_0.
\]

常数 c₀ 和 Δ 固定，不随 mesh 改变；收敛的是整个随机分布的 law。该条件本身不是从实际方差规范紧性得到的。给定它之后，以下各步的量词和估计可以依次成立：

- 一个固定正探针的紧性，结合零场第四矩上界与 Paley–Zygmund，先给其方差有界；不能直接从 law 收敛跳到方差有界。
- 以全部实格距覆盖每个大整数半径，块重叠计数和 MMS 给全尺度 \(G(z)\le C(1+|z|)^{-2\Delta}\)。这个步骤用的是全族，稀疏子列不足。
- 正源 Wick 界、单元积分和共同正包络给所有 Schwartz 混合矩及完整核收敛；Riesz 上包络排除完整标量 Schwinger 核的全部额外对角质量，包含亚宏观接触。这里不涉及尚未构造的应力插入或 Ward 接触。
- 源文件将 Hermite 张量估计具体写为
  \(|S_n(F)|\le D^n\sqrt{n!}\,|F|_{12n}\)，再吸收为 factorial 常数。固定线性阶数十二保留了 OS regularity 所需的跨阶量词。
- 已经审查的实际连续欧氏对称，加上精确网格 dilation 恒等式和同一全 law 极限，给精确尺度协变。无接触二点因此为 \(A|x-y|^{-2\Delta}\)，非零 law 保证 \(A>0\)，一次固定乘数可设为单位振幅。
- 全部仿射平面的多项式 RP 经完整 Schwartz 张量逼近传递。FKG 的四个正协方差组合先控制有界 Lipschitz 柱函数；共同高矩截断和 \(L^2\) 张量逼近再给完整 Schwartz 聚类。

该稿将新的旋转结果作为已经证明的来源定理使用；根分支此前已核其 3.3.1 原始直接证明链和 3.3.4 重构。本次并未把每个新链接的全文都重新认证为独立新基础定理。这里采用的是上述有明确条件的归约及其自含计算，不认领来源 unit 的构造或旋转证明。

独立的原生反射研究分支随后全文复核该条件稿，并重读 cluster-transfer.md（blob 4ee4317ab16d47bd14305bde10a4672c8b9cc33e）的完整聚类证明、核对 rotation-transfer.md（blob 81e2c47defa45ce541bbe0784ce76d8aba631a22）的 R1／R2 及 §10 调用量词。其重新计算包括 S11 的 Hölder／配对矩阶增长、S12–S14 的指数常数、S23 的完整 RP 测试逼近和 S25 的平移酉 L² 误差；接受上述有条件结论。原格点全部导数的一致收敛不是此次采纳范围。

这使原始目标的核心剩余可以表述为：存在符合题面开区间的非零固定纯幂全 law 极限；该同一个极限有严格非高斯第四缺陷；该同一个极限的全部高阶偶核有特殊共形／有限 Möbius 协变。其余标量条款在第一个前提成立后有已检查的补齐链。这三个未证输入均未因本次读取而闭合。

## 3. 3.3.2 的完整实倾斜响应及其边界

根分支还全文读取 [finite-tilt-endpoint-response.md](https://github.com/TheorySwampland/ising-model/blob/731a34cea511eda2cdbad84cda6fa59755af6209/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-tilt-endpoint-response.md)，blob 415f7e1f84f41b008b0abd9bc1652aef60f71051。该稿的完整正场 covariance Loewner 比较 FT2 保留其单独的前置证明和 DSS 两针 Schur 输入；本次没有把逐项 covariance 支配自行替换成 Loewner 支配。

在这个明确输入下，根分支重算了 FT10–FT17：零场自旋翻转给双副本下界；在 \(E_0XY=0\) 的方向，\(|\sinh u-u|\le\cosh u-1\) 与加权 Cauchy–Schwarz 控制真实倾斜均值，得到
\[
\operatorname{Var}_tY\ge
\frac{E_0Y^2}{M(t)}
+\frac{E_0[Y^2(\cosh(tX)-1)]}{M(t)^2}.
\]
其余 centered compression、原配对 Dirichlet 损失、全实倾斜积分及实际尺度导数的代数，也保留正确的源归一化和固定尺度量词。

这不是一个已证明的跨尺度收缩映射。源稿明确将径向尾 Cauchy 留为 FT26，将固定幂振幅留为 FT27；正算子估计 FT24 也没有尺度耗散符号。本 unit 目前不以它作为奇源窗口或解析比值定理的前提，更不把静态逆算子范数小于二解释为原始全标度问题已解决。

## 4. 论坛状态

新 3.3.5 README 记录了 [issue 10 的回复 6037582800](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6037582800)，以及同步的第八批数学提交。论坛具体回复在本 unit 发布前按需要另行读取，不只凭 README 转述其内容。

初次接续记录中，unit 2 的 e1a7c719 张量稿仅有“本地未同步”的论坛说明。在 731a34c 上述树差异中没有发现对应 unit 2 的发布，当时没有把正文尚不可读的结果加入证明依赖。随后提交前的第二次刷新已发现其实际发布，见下一节；旧记录的判断时间保持明确。

## 5. 解析批提交前再次刷新：ebb004c

准备第三批时，实际 main 已推进至 [ebb004c0d9f62e2e27cd89c79249941493201241](https://github.com/TheorySwampland/ising-model/commit/ebb004c0d9f62e2e27cd89c79249941493201241)，tree 为 aae8bb6f5a5eaa2878f409884d6ac5141e9902d1。相对本 unit 第二批 aa0eaf4 的完整递归树，59 个 blob 有增改、零删除：unit 2 有 16 个、3.3.4 有 27 个、plain 3.3.1 有 16 个。本 unit 无并行改动，第三批以实际最新树为基底保留这些文件。

这次直接读取新 3.3.4 README 和 plain 3.3.1 output/status.md，确认它们仍把固定纯幂、全场唯一性、实际非高斯严格幅度和特殊共形保留为未解。它们报告的新格点连续性、方向键谱／接触、删除时钟是各自的新成果，未因索引读取就被本批认定为完整独立审查通过。

解析稿直接使用的 3.3.4 七份正文 variance-field、two-point-kernel、tangent-constraint、rotation-audit、contact-removal、gaussian-detection-repair、block-correlation，在这次新树中的 blob 与初始 f245ef4 全部相同。另完整取回间接来源 schwinger-measure.md 的两个版本并逐行比较：旧 e854a54698f3607080dd9816aad6651ba0316af8 到新 400f429e019d20b37bd43dbbb318aa60e35a181b，仅在头部增加第七批 lattice-continuity 的后继说明；既有正文和撤回记录未变。因此当前解析接口继续采用其冻结来源与已完成复核。

unit 2 的 anisotropic-contact-covariance.md、anisotropic-bond-variance.md 等现在已有实际 blob；已安排按 ebb004c 的完整正文继续只读审查。它们尚未成为本次解析接口的前提。后续采用时再记录其真实结论、假设和与现有 Ward 响应的关系，不继续把“先前未同步”当成现在的状态。
