# 第五批：固定幂紧性、二点局部升级与真实源簇响应

日期：2026-10-07。研究单元：critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5。

**本批完成三个可接续的证明接口；原题尚未解决。** 所有结论仍针对 [完整题面](../input/problem.md) 指定的最近邻、零场、临界自由态。有限图结论另明确其范围；没有以更换模型、子序列、高斯极限或相似变换协变代替原题。

本批接续 [第四批](batch-04.md)。第四批已提交为 95e6785cea30754d20d4e212bbdf3a82e15affae，包含必要指数界、真实方差规范的辅助同极限、共同平移 Ward 估计、全矩桥接与 Lee–Yang 证书。第五批把其中若干条件进一步削弱，并将单 current 路线接回原模型的物理耦合响应。

## 1. 结果与仍待证明的输入

| 本批已经证明 | 适用条件 | 尚未证明 |
| --- | --- | --- |
| 强 \(\mathcal S'\) 固定幂紧性与同幂二点上界等价 | 固定最近邻临界自由态，固定 \(c>0\)，\(0<2\Delta<3\)，全尺度 | 原题开区间中可行幂次存在、非零性和全序列唯一性 |
| 全阶 Riesz–Wick 上界、同步碰撞预算、完整标量聚类 | 上述全族紧性及任一实际 law 子极限 | 高阶离对角光滑性与混合应力接触控制 |
| 二点离原点等度 Lipschitz、涂抹到局部一致点态升级 | 实际 MMS 与正谱；全族幂上界，或另述的同尺度稀疏版本 | 精确规范 Riesz 极限本身；不同 law 子序列的相同识别 |
| 真正源簇命中删域和开启物理边的响应下界 | 有限零场铁磁图，所用两源相关严格正 | 三维临界宏观平均删域响应的严格正下界 |
| 一般图增强占据反向比较失败 | 固定正耦合的有限树枝，长度趋大 | 该反例不判断完整临界 \(\mathbb Z^3\) 的几何 |

这里“条件接口已证明”与“条件已在原模型中建立”分别记录。后三节给主要公式，完整推导和复核见第 5 节索引。

## 2. 固定幂紧性不再与二点上界分开处理

设

\[
\Phi_a(f)=c\,a^{3-\alpha/2}\sum_x\sigma_xf(ax),
\qquad \alpha=2\Delta\in(0,3).
\]

在固定模型中，以下四项等价：

1. \(0<a\le1\) 的场族在强 \(\mathcal S'(\mathbb R^3)\) 中紧；
2. 一个固定非负 \(f_0\in C_c^\infty\)、在单位盒上 \(f_0\ge1\)，其 \(\Phi_a(f_0)\) 全族紧；
3. 中心盒磁化方差 \(\Gamma_R^2\le CR^{6-\alpha}\)；
4. 所有格点上 \(G(x)\le C(1+|x|_\infty)^{-\alpha}\)。

必要方向使用正磁化的四阶矩界、Paley–Zygmund、盒重叠计数和 MMS。充分方向由格点单元估计给

\[
\mathbb E|\Phi_a(f)|^2
\le C\,p_4(f)^2,\qquad
p_4(f)=\sup_u(1+|u|)^4|f(u)|.
\]

这个估计包括同一格点的二点质量。对 \(H=-\Delta_u+|u|^2+1\) 的 Hermite 负阶 Hilbert 空间，有统一 \(H^{-5}\) 二阶矩；其有界球在 \(H^{-6}\) 中相对紧，后者连续嵌入强 \(\mathcal S'\)。这给实际分布空间紧性，充分方向不仅是一组有限维估计。

结合第四批使用的临界 bubble 发散，原题任何这样的紧族必有

\[
\frac12<\Delta\le\frac34.
\]

这是必要范围，未构造其中的指数。红外上界只给边界 \(\Delta=1/2\) 的实际紧性，且未保证极限非零。

### 不必先识别精确二点等式

只要上述等价条件成立，任一 law 子极限的完整二点分布就有非负密度，且

\[
S_2(u,v)\le C|u-v|^{-\alpha}.
\]

完整矩由已经独立复核的铁磁矩桥接传递；有限格距的全阶 Gaussian 支配给

\[
0\le S_{2n}(u_1,\ldots,u_{2n})
\le C^n\sum_{\pi}\prod_{\{i,j\}\in\pi}|u_i-u_j|^{-\alpha}.
\]

对于固定有界区域 \(B_R^{2n}\)，还有真正的预极限预算

\[
S_{2n,a}\!\left(
B_R^{2n}\cap
\{\min_{i<j}|u_i-u_j|\le\epsilon\}
\right)
\le C_{R,n}(a+\epsilon)^{3-\alpha}.
\]

该式允许碰撞窗口与格距同时缩小，包含重复格点标签。所有有限阶标量核因此没有额外对角测度，局部属于 \(L^p\)、\(1\le p<3/\alpha\)。二点衰减上界同时触发已有的完整 Schwartz 聚类证明。

这一步削弱了第四批的前提：标量碰撞和聚类可以先于精确 Riesz 等式完成。它不取消应力 Ward 中的 delta 接触，也不构造点态复合算符。

## 3. 二点分布极限可以严格升级

对真实临界最近邻二点函数，本批证明不依赖幂律的差分界

\[
\boxed{
|G(x\pm e_i)-G(x)|
\le\frac{10}{|x|_\infty}
G(\lfloor |x|_\infty/4\rfloor e_1),
\qquad |x|_\infty\ge3.
}
\]

一个通过最大坐标方向的对角 MMS 反射，将任意坐标的一步差分夹在同一个主方向的反射差中。谱步骤使用的是

\[
w_k=G(ke_1)+G(ke_1+b)
=\int_{[0,1]}\lambda^k\,d\nu_b(\lambda),
\qquad \nu_b\ge0.
\]

横向向量 \((\delta_0+\delta_b)/\sqrt2\) 使其成为正二次型。没有把单独的非轴向相关序列误当作正谱对象；临界端点由自由态相关的单调极限与谱测度紧性处理。

若全尺度二点幂上界成立，\(g_a(ax)=c^2a^{-\alpha}G(x)\) 的多线性插值在任意离原点紧集上等度 Lipschitz。由此：

- 分离涂抹二点若收敛到单位 Riesz 核，插值就在这些紧集上一致收敛到 \(|u|^{-\alpha}\)；
- 这进一步给全部角向的 \(G(x)=c^{-2}|x|_2^{-\alpha}(1+o(1))\)；
- 沿一个已有 law 子序列，即使尚未识别精确二点核，也有沿该序列唯一识别的离对角局部 Lipschitz 代表。

证明先固定两个分离光滑探针，取格距极限，再缩小探针宽度。没有使用随格距变窄而未经控制的测试函数。

**任意稀疏序列另行处理。** 同一序列上每个固定正探针的方差界，可以直接控制固定物理环带，并给沿该序列的局部升级。这不填补尺度间隙，也不单凭它排除额外近对角质量。全族条件下的无对角质量结论来自第 2 节的共同预算。

现有结论只有局部 Lipschitz 控制；它不是格点差商收敛或高阶 \(C^\infty\) 正则性。

## 4. 从物理响应返回真正单 current

设有限零场铁磁图 \(G\)，不同源 \(a,b\)，且 \(G_{ab}^G>0\)。令 \(n\sim\mathbb P_G^{ab}\)，\(C=C_n(a)\) 为真正的单 current 源簇。对不含源点的顶点集 \(D\)，已经证明

\[
\boxed{
\mathbb P_G^{ab}(C\cap D\ne\varnothing)
\ge1-\frac{G_{ab}^{G\setminus D}}{G_{ab}^G}.
}
\]

核心分解是

\[
\mathbb P_G^{ab}(C=S)
=\frac{k_{ab}(S)Z_\varnothing^{G\setminus S}}{Z_{ab}^G}.
\]

它使源簇外部成为真正的无源 current。Ising GKS 给 \(\log Z_\varnothing\) 的边超模性，再由非负耦合的单调性补上两个删域边集并集遗漏的 \(S\)–\(D\) 边。这里不用 current FKG；固定顶点集、相接耦合置零的规范也排除了孤立顶点因子的混淆。

### 单边响应直接控制源簇开边

对 \(e=\{u,v\}\)，复核进一步加强为

\[
\boxed{
\mathbb P_G^{ab}(n_e>0,\ u,v\in C)
\ge1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^G}.
}
\]

其右侧精确等于

\[
\frac{\sinh K_e}{\cosh K_e-\sinh K_eG_{uv}}\,
\partial_{K_e}\log G_{ab},
\qquad
\partial_{K_e}\log G_{ab}
=\frac{G_{abuv}}{G_{ab}}-G_{uv}.
\]

分母至少为 \(e^{-K_e}>0\)。这是原 Ising 物理耦合的能量响应，不是辅助表示中遗漏接触项后的形式等式。端点占据下界随之成立。

### 非高斯性还差一个宏观平均

对两条独立真正源 current，条件于第一个完整源簇 \(C_1\)，有

\[
q_{ab\mid cd}^{\mathrm{true}}
\ge\mathbb P(C_1\cap C_2\ne\varnothing)
\ge\mathbb E_G^{ab}[1-R_{cd}(C_1)],
\]

其中 \(R_{cd}(S)=G_{cd}^{G\setminus S}/G_{cd}^G\)，若 \(S\) 含 \(c\) 或 \(d\)，比值定义为零。

最后的 q 下界也可以从 ADC 的增强簇删域恒等式与域单调性得到。本批新增证明更具体地控制了中间的真实单簇相交事件，没有把已有四点公式作为新发现。

需要继续估计的是：四个固定分离宏观正探针取样后，右侧的平均是否具有严格正的标度下界。这个下界一旦与实际标量矩极限及两个非零涂抹协方差合用，就接到第四批的非高斯四点证书。**宏观平均下界仍未证明。** 每个固定格距先取自由外盒极限；随机删域的期望不能凭逐个确定域的相关收敛交换，准确的双重 liminf 输入见 [open-estimates.md](../work/open-estimates.md) 的 (D)。

一条固定耦合树枝给

\[
h_{ab}(u)=(1-\operatorname{sech}K)^m,\qquad
A_{ab}(u)=(\tanh^2K)^m,
\qquad
\frac{h_{ab}(u)}{A_{ab}(u)}
=(1+\operatorname{sech}K)^{-m}\to0.
\]

因此一般图上的增强占据常数反向比较失败。它没有反驳完整临界 \(\mathbb Z^3\) 的任何占据命题，却说明不能在缺少证据时强迫真实源簇具有增强簇的一阶体积量级。两簇分别访问同一个宏观区域，也不足以推出它们彼此相交。

## 5. 证明、独立复核与复现

| 主稿 | 独立复核 | 本批重点 |
| --- | --- | --- |
| [power-tightness.md](../work/power-tightness.md) | [review-power-tightness.md](../work/review-power-tightness.md) | 强拓扑、对角单元、全阶同步碰撞及聚类 |
| [two-point-upgrade.md](../work/two-point-upgrade.md) | [review-two-point-upgrade.md](../work/review-two-point-upgrade.md) | 正谱对象、常数 10、反射边界情形与稀疏量词 |
| [single-current-occupancy.md](../work/single-current-occupancy.md) | [review-single-current-occupancy.md](../work/review-single-current-occupancy.md) | 共享删边、源簇外分解、开边加强、真实交叉与外盒顺序 |

根节点另逐步核对了三个主稿。复核中保留了原证明与修正理由；第四批文件只增加新结果的交叉入口，没有悄然改写其原有条件或复核历史。

本批报告、入口、待证清单、日志、文献增补及旧稿交叉入口又经一次独立的发布前范围审阅；全族与稀疏、紧性与非零性、两种 current 事件、随机域外盒顺序均通过核对。

新增精确检查：[single_current_occupancy.py](../check/single_current_occupancy.py)；[结果](../check/single_current_occupancy.json)。在本单元目录运行：

    uv run python check/single_current_occupancy.py

使用 \(K=\log2\)，把全部 current multiplicity 精确聚合为零、正偶数、奇数三种状态，权重为 \(1,1/4,3/4\)。四个图包括三维单位立方体，共核验 25 条边与 82 个不含源的非空删点集，全部有理运算通过。另有树枝公式及独立手算三角形 \(G_{ab}=15/19\)、删边损失 \(68/125\)、源簇开边概率 \(7/10\) 的核对。

这次有限核验不涉及 multiplicity 截断，也没有把 \(K=\log2\) 当作临界参数或进行有限尺寸外推。

## 6. 来源适用范围

[input/literature.md](../input/literature.md) 的 L19–L20 补记正谱与删域定位，L26–L29 记录新近 current 来源。只使用已核读的一手来源：

- Duminil-Copin–Panis，[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)：最近邻 MMS、临界 bubble 发散、反射差分范围。
- Aizenman–Duminil-Copin，[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)：正二次型谱、switching 与增强删域恒等式。只移用维数无关的格点结构。
- Hansen–Kjær–Klausen，[CMP 406, 124 (2025)](https://link.springer.com/article/10.1007/s00220-025-05297-3)：经典奇偶分解以及严格超临界、无源的一臂下界。
- Hansen–Klausen，[arXiv:2603.28520v2](https://arxiv.org/html/2603.28520v2)：2026-08-17 版本的唯一性和 ratio weak mixing 仍要求严格超临界，有限 bulk sources 版本也如此。
- Hansen–Klausen，[arXiv:2607.07616v1](https://arxiv.org/abs/2607.07616v1)：仅核验摘要的双 current 拓扑端数结论；它不提供临界单源簇访问量级。

这些来源没有被组合成未经证明的临界宏观正下界。其他 unit 继续只读、地位平等；本批沿用已固定出处并独立复核的矩桥接，没有新增外单元前提。

## 7. 完整目标与下一批入口

原题还需要：开区间内的正确固定幂和规范常数、非零全序列 law 极限、连续旋转与完整 OS 条件的共同实现、精确规范二点核、所有高阶离对角光滑性、严格非高斯性，以及包括特殊共形变换在内的全部有限 admissible Möbius 协变。

在应力路线中，真实 N/F、完整 \(T_{2g}\) 剪切源、局部算符混合、迹与 virial 控制、接触和无穷远尾项仍未关闭。共同平移的消失估计与标量无对角质量不能代替这些局部任务。

下一步有两个已经具体化的标量入口：其一是同幂二点上界与非零规范识别，其二是真实随机源簇的宏观平均删域响应。它们与各向异性 N/F 保持并行地位，按新估计的强弱调整投入。全部缺口和准确量词已更新到 [接续估计](../work/open-estimates.md)，研究过程与提交批次见 [ledger.md](../work/ledger.md)。
