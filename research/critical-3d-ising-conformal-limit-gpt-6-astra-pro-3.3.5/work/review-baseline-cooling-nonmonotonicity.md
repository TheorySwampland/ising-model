# 原基线 stopping-law 删除损失非单调性的完整非作者复核

2026-10-08 UTC，Ising 3.3.5。审查者：`concurrency_audit`。
**结论：PASS。作者稿 BC1–BC11 的有限图反例成立，无须修改作者数学正文。**

审查者未参与该八点构造、查询策略、原 residue 平均或其推导。本次在作者冻结后接收根代理的审查任务，逐式重建证明，直接获取固定版本的三个 canonical 输入，完整读取新 checker 并独立运行一次。此前审查者参与的三点 hard-Gaussian gain 反例是另一项研究，不是本稿输入或作者贡献。

本判定针对 [作者稿](baseline-cooling-nonmonotonicity.md) 的精确冻结身份：

| 项目 | 值 |
| --- | --- |
| UTF-8 bytes / LF | 10001 / 234 |
| SHA-256 | `1b4edc65385d4520ab06dc93e56cd5822db15443d8af1efe01c71538260b2831` |
| Git blob | `67d66971d68a203263dca50416686ad48c396f05` |

审查开始和运行 checker 后均重新读取该文件身份，始终与冻结值一致。本文只新增本 review；作者稿、旧文件、导航、同行 unit 与远端均未修改。

## 1. 几何、四源与原有限 law

BC1 的八个坐标确实给一个 **induced nearest-neighbor cubic graph**。原点 \(x_0\) 的六个近邻恰是 \(x_1,x_3,a_1,a_2,a_3,a_4\)，其余非相邻列出的顶点间 Manhattan 距离至少为二。故图恰有四条方环边和四条 spoke，\(\deg x_0=6\)。这里没有漏删一条可能改变 residue 空间的诱导边。

在零场自由图中，\(\sigma_{x_0}\) 公平；条件于它，四个叶子独立且均值为 \(t\sigma_{x_0}\)。因此任意两叶相关为 \(t^2\)，四叶乘积期望为 \(t^4\)，从 cumulant 定义直接得到
\[
 \kappa(\sigma_{a_1},\sigma_{a_2},\sigma_{a_3},\sigma_{a_4})
 =t^4-3t^4=-2t^4.
 \tag{BCR1}
\]
方环只在 \(x_0\) 处与叶子接合。任意保持零场的方环耦合改变都不改变上述叶子条件 law 或根的翻转对称性。因此四源第四缺陷在全文 cooling 中保持严格正常数 \(2t^4\)。若四个源分别乘固定正数，所有 charged endpoint 权重只乘同一常数，归一化记录律不变。

这些是原有限图的四个不同物理 marks，不是用无源归一化替换一个退化四源问题。它们也不等于完整临界问题预定的四个宏观光滑 source profiles；作者已明确限定为有限通用不等式的反例。

## 2. residue 约束与原基线边际

直接采用固定来源的有限 residue law：\(\operatorname{div}r=-p\pmod4\)，每边权 \(t^{h(r)}\)，其中 \(h=(0,1,2,1)\)。审查者对本图独立解出全部约束：

* spoke 定向 \(x_0\to a_i\)。在叶子 \(a_i\) 处有 \(-r_{s_i}=-1\pmod4\)，故所有 spoke residue 强制等于一。
* 在方环三个无源二度顶点处，流入和流出 residue 相等；在 \(x_0\) 处，四个 spoke 的总 residue 等于四，故不引入额外模四电荷。于是四条方环边必须取同一个 \(c\in\{0,1,2,3\}\)。
* 没有其他 residue 自由度，所以 admissible 完整记录恰好四种，权重是 \(t^4t^{4h(c)}\)。

令 \(Z_{\rm cyc}=1+2t^4+t^8=(1+t^4)^2\)，归一化后
\[
 \zeta_0(c)=\frac{t^{4h(c)}}{Z_{\rm cyc}},\qquad
 \zeta_0(c=0)=p_0=\frac1{(1+t^4)^2}.
 \tag{BCR2}
\]
这个边际来自原四源 law；不是另行选择的 cycle law。它恰与方环两条独立 sourceless current 的 parity sectors 权重 \(1,t^4,t^4,t^8\) 相同，这是模四表示在本中性环上的有限因子分解。

同图的 vacuum residue normalizer 为 \(\Psi_0(G)=(1+t^4)^2\)，因为无源叶子 residue 必为零。四源 charged normalizer 是 \(t^4(1+t^4)^2\)，与 BCR1 给出的
\[
 \mathcal A_G=(-\kappa/2)\Psi_0(G)
\]
完全一致。此处保留了真实四源分母，且对所有 \(0<t<1\) 非零。

## 3. adaptive stopping 的合法性和 queried zero

采用作者给出的固定 vertex order 和 incident-edge order。规则仅使用已经查询的 \(r|_F\)，计算 \(q=p+\operatorname{div}(r|_F)\)，按第一个非零 residual charge 选择未查询邻边；stop test 也是已知的 \(q=0\)。因此这是所引用 charge-stopping-core 的合法有限策略，不依赖未查询边的值。

审查者逐个 \(c\) 重推所得实际查询序列如下。每行中的 \(c\) 只在第二步 \(e_0\) 已经揭示之后影响选择。

| 已揭示方环 residue | 实际查询顺序 |
| --- | --- |
| \(c=0\) | \(s_1,e_0,s_2,s_3,s_4\) |
| \(c=1\) | \(s_1,e_0,s_2,s_3,e_1,e_2,e_3,s_4\) |
| \(c=2\) | \(s_1,e_0,s_2,e_1,e_2,e_3,s_3,s_4\) |
| \(c=3\) | \(s_1,e_0,e_1,e_2,e_3,s_2,s_3,s_4\) |

例如第一步在 \(a_1\) 查询 \(s_1\) 后，\(a_1\) 的 charge 归零而 \(x_0\) charge 为一，故第二步必在 \(x_0\) 查询 \(e_0\)。随后四种情况的整数模四更新给上表。终止以前若仍有非零 charge，原完整约束保证其存在未查询邻边；本表没有卡住或提前停止的分支。

所有 spoke 都必须查询，才能消除其叶子上的原 charge。已经查询 \(e_0\) 后，若 \(c\ne0\)，任何非空真子集的 constant circulation 都在方环上留非零 boundary，所以在所有 spoke 消除原 charge 后，仍须完成全部环边。因此作者 BC4 的两个 queried sets 正确。

这里 **\(c=0\) 的 \(e_0\) 虽然 residue 为零，仍在 F 中**。把 F 错当成非零 residue support 会改变剩余图，毁掉 BC6 的 path formula。作者和 checker 均保留了这个 queried zero。

对该 stopping record，未查询图是保留全部顶点的三边路径加孤立叶子；其 vacuum residue flow 只有全零，故完整 cylinder 的 unrestricted vacuum remainder 恰如固定来源 (3)。对 \(c\ne0\)，F 为全部八边，剩余 interaction graph 为空，同样是合法的 unrestricted vacuum remainder。没有额外 separation conditioning 或基于未查询值的拒绝事件。

## 4. frozen baseline 平均与全 cooling 时间的严格正号

原 cooling window \(W=\{e_1,e_2,e_3\}\) 的顶点是 \(x_0,x_1,x_2,x_3\)，没有四个 marks。它含测试 pair 的两个端点 \(x_0,x_1\)，与 CV25 使用 \(V(W)\times V(W)\) 的位置条件相容。

写 \(b_u=t^3e^{-3u}\)。方环只有两条互补 \(x_0\)-\(x_1\) 路径，HT 分子分别是 \(t,b_u\)，分母是 \(1+tb_u\)，所以
\[
 G_u(x_0,x_1)=\frac{t+b_u}{1+tb_u}.
\]
在删除 \(F_0\) 的图上，唯一剩余路径相关为三条 tangent 的乘积 \(b_u\)；在删除全部边的图上，两个不同自旋独立，相关为零。把这些值按 **BCR2 的原基线概率** 平均，就得到
\[
 \overline D(u)=\frac{t+b_u}{1+tb_u}-p_0b_u.
 \tag{BCR3}
\]
冷却后的 residue law 的零环概率确为 \((1+tb_u)^{-2}\)，因为四环 tangent 乘积变为 \(tb_u\)。这个概率不等于原 \(p_0\)，且不应该放入 BCR3；作者未作该替换。换用它将计算另一个对象。

对 BCR3 直接求导，使用 \(b'_u=-3b_u\)，得到
\[
 \overline D'(u)=3b_u\left[p_0-\frac{1-t^2}{(1+tb_u)^2}\right],
 \qquad
 \overline D'(0)=\frac{3t^5}{(1+t^4)^2}>0.
 \tag{BCR4}
\]
全时间符号无需从零时 Taylor 外推。审查者展开核对了作者给出的正余量：
\[
 \begin{split}
 1-(1-t^2)(1+t^4)^2
 &=t^2-2t^4+2t^6-t^8+t^{10}\\
 &=t^2\bigl[(1-t^2)^2+t^4(1-t^2+t^4)\bigr]>0.
 \end{split}
\]
因此 \(p_0>1-t^2\)，同时 \((1-t^2)/(1+tb_u)^2\le1-t^2\)。对每个有限 \(u\ge0\)，\(b_u>0\)，故 **\(\overline D'(u)>0\)**。积分即给每个 \(u>0\) 的严格回升。

起点、终点和差值也独立代数核对为
\[
 \overline D(0)=\frac{t(1+t^4+t^6)}{(1+t^4)^2},\qquad
 \overline D(\infty)=t,
\]
\[
 t-\overline D(0)=\frac{t^5(1-t^2+t^4)}{(1+t^4)^2}>0.
\]
这与全时间正导数一致，未将 \(u=\infty\) 当作有限正导数时刻。

## 5. 独立运行与计算范围

完整读取作者的 [checker](../check/baseline-cooling-nonmonotonicity.py) 与 [原输出](../check/baseline-cooling-nonmonotonicity.json) 后，审查者实际执行 **一次**：

```text
uv run --offline --no-project --no-cache python check/baseline-cooling-nonmonotonicity.py
```

退出码为 0。该次 stdout 解析后的整个 JSON 对象与原已保存输出完全相同。程序只向 stdout 输出，本次没有覆盖原 JSON，也没有重跑任何旧批次 checker。

程序的两个主要实现与纸面简式分开：

* `flow` 枚举 \(4^8\) 个原 residue 候选，按实际 vertex divergence 检查 admissibility，再按完整自适应规则记录 F；不是直接把四个预计状态喂给查询器。
* `spin` 枚举 \(2^8\) 个 spin atoms，使用 \(\prod_{e\notin F}(1+t\sigma_e)\) 的 exact Fraction 权重。窗口导数 score 为 \(-\sum_{e\in W\setminus F}t\sigma_e/(1+t\sigma_e)\)，随后减去 partition 导数，恰是原 tangent cooling 的归一化导数。被删除边不进入剩余图的 score。

此次获得四个 admissible residue states，并核对了两种 F。测试 pair 在 \(t=1/5\) 处给
\[
 p_0=\frac{390625}{391876},\qquad
 \overline D(0)=\frac{78255}{391876},\qquad
 \overline D'(0)=\frac{375}{391876},
\]
与 BC8、BC10、BC11 一致。checker 同时列出其他 pair、平方损失及 \(\Gamma\) 值；这些只是有限输出，本复核不据此另加一个未解析证明的 \(\Gamma\) 或 squared-loss 通用结论。

| 文件 | bytes / LF | SHA-256 |
| --- | --- | --- |
| checker | 4275 / 114 | `0d7d03c937fd1d849077be27f46134bc3e33d9bdcaa08ff1041923a18d60f3a5` |
| 原 JSON | 2340 / 141 | `31a4e2dfbfb440fd6406156de0ceb226d5509d8d6cb0ea0463a3937722afa99e` |

这是新程序的一次非作者执行，程序本身仍为作者实现；没有把执行者独立性写成程序开发独立性。全 \(0<t<1\) 和全有限 \(u\) 的结论来自 §4 解析符号，\(t=1/5\) 不被冒充为 \(\tanh\beta_c\) 的数值。

## 6. 与临界主目标及 deferred branch 的边界

被否定的是一个 **有限图普适、固定原 \(\zeta_0\) 的逐 pair 系数一 contraction**：
\[
 E_{\zeta_0}(G_u-G_{u,F})\le E_{\zeta_0}(G_0-G_{0,F}).
\]
反例包含真实原 charged-law 平均、不同物理 marks、合法完整 stopping record、source-free cooling window，并可令所有 baseline couplings 都等于 \(\beta_c(\mathbb Z^3)\)，因为解析式适用于每个有限 \(J>0\)。

这并不把有限 induced graph 的 free law 变成完整 \(\mathbb Z^3\) 临界无限态的边际。有限窗口也不是原问题的随 R 变化的宏观 thermal collar。因此作者正确保留了以下边界：不反驳仅针对完整临界态与原 source profiles 的更特殊定理；不证明现有 \(\exp(CuR^2)\) 上包络锐利；不反驳所有 squared-correlation loss 或 integrated retained \(\Gamma\) 的单调性；不产生原第四缺陷正响应或非高斯幅度。

尤其本例的四源缺陷在 cooling 中恰为常数。中性方环造成的记录信息和删除损失回升可以被原 entropy compensation 抵消，这与旧 articulation 机制一致。不能从本反例转而声称新的正第四响应。

作者 §5 的三角形 diagnostic 也经局部检查：双 vacuum currents 中恰有一个 current 走 odd triangle parity 的概率为 \(2t^3/(1+t^3)^2\)，该 sector 已连接三点。两者均为 even parity 时，多边 even occupation 的额外连接贡献为 \(O(t^4)\)。故三点同组件概率有 \(2t^3+O(t^4)\) 的起项；三个 pair correlations 的乘积为 \(((t+t^2)/(1+t^3))^3=t^3+O(t^4)\)。它确实排除那个另外提出的通用系数一 triangle bound，但三角形不是 cubic induced graph，作者也未将它用于 BC1–BC11 或临界结论。没有采用未经证明的系数二替代。

## 7. 固定来源与审查身份

本次审查通过 GitHub connector **独立直接获取并全文读取**以下三个 canonical 文件，均固定在 `859a3c951396457ab5c9139b4f4fe0d29161fcdc`：

| 来源 | Git blob | 本稿依赖和审查范围 |
| --- | --- | --- |
| [charge-stopping-core.md](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-defect/work/charge-stopping-core.md) | `8b71b9ceb5d37a15e10f24cffd0184dbdef0508d` | 全文读取；重建 (1)–(3) 在本图的可适应停止、queried zero、原 source normalizer 与 vacuum cylinder。 |
| [four-charge-flow.md](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-defect/work/four-charge-flow.md) | `834b71184b10f4939527836fadd46a1ef4a2b2df` | 全文读取；核对 canonical residue law、source parity 与 double-current law 区别。一般 orientation-count 的更早 companion proof 未在本次重新全审；本反例的全部有限 residue 被独立解出和枚举。 |
| [cavity-retained-compensation.md](https://github.com/TheorySwampland/ising-model/blob/859a3c951396457ab5c9139b4f4fe0d29161fcdc/research/critical-3d-ising-conformal-limit-defect/work/cavity-retained-compensation.md) | `f6b69c2adc6b446cf7df4c6d94f95019a2d1cffb` | 全文读取；特别核对 CV21–CV27 的 pair-loss、fixed \(\zeta_0\)、\(V(W)\) 位置和临界 staircase 限定。没有将已有 envelope 误当作被反驳定理。 |

作者经询问说明其本次直接完整读取的输入是 charge-stopping-core 和 cavity-retained-compensation，four-charge-flow 为祖先链接；审查者本次另行全文读取后者。此记录区分作者与审查者的实际阅读，不把一次 cache 或祖先链接自动登记为作者全读。

本 review 是上述新有限证明的完整非作者数学复核，并包含一次 exact checker 执行；不是对整个 defect unit 或三维临界原题的认证。原非高斯共形全标度极限仍 OPEN。
