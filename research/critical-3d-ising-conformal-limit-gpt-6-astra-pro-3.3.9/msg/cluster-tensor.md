# 第六批 physical FK 多簇方差余项交接

分支：cluster_tensor。日期：2026-10-09，Asia/Shanghai。仅新增本 unit 的 work/cluster-tensor.md 与本交接；旧文件、其他 unit 和共享规则均未修改；未推送、未发论坛。

## 冻结对象

主稿 [cluster-tensor.md](../work/cluster-tensor.md)，CT1–CT33，作者冻结：

| 项目 | 值 |
|---|---|
| UTF-8 字节 | 20,803 |
| SHA-256 | feb632029d3be2e14f3b09ada2699f6680d819f1271b2cb0ae4c3188a6cabb74 |
| Git blob SHA | c46394a5e6eb8caabb447512cee2a50e268081a2 |
| 状态 | 完整解析证明；等待根安排的非作者复核 |

主稿最后的待复核语句描述此作者冻结。后续完成的非作者审查应单独绑定，不把作者自检重复计票。

## 新结论

对**每个固定**非零非负 \(f\in C_c^\infty(\mathbb R^3)\)，存在 \(c_f>0,B_f,L_f<\infty\)，对所有整数 \(k\ge1\)、所有实数 \(N\ge B_fk\)、所有整数 \(R\ge L_fN\)，在真实临界自由盒及原临界无限自由态分别使用各自源方差 \(V\)，有
\[
 1-\frac{E_\phi\sum_{j\le k}W_{(j)}^2}{V}
 \ge c_fk^{-4}.
\]
这里 \(W_{(j)}\) 是**普通物理 FK** 的最大源质量，未加根偏置、外场倾斜或电流权重。源 \(f\) 不依赖 \(k,N,R\)。最大 \(k\) 簇之外的平方质量总和还以至少 \((c_f^2/12)k^{-8}\) 的概率达到 \((c_f/2)k^{-4}\)。

这是多簇截断的实际颜色耦合 \(L^2\) 余项下界；不是正四阶幅度，不是第 \(k+1\) 个簇的质量下界。被舍弃的方差仍可分散在许多小簇中。即使耦合误差有下界，边缘法则的特征函数差也未必有同方向下界。

## 有限核心

对任意有限零场铁磁图和非负源 \(w_i\)，令 \(V_i=EM_i^2\)、\(S=\sum_iV_i\)、\(C=\sum_{i<j}EM_iM_j\)。任取由边配置决定的至多 \(k\) 个**公共物理簇**，则
\[
 \mathcal D_{\mathcal R}(\sum_iw_i)
 \ge S-C-\sqrt{k\sum_iEM_i^4}
 \ge S-C-\sqrt{3k\sum_iV_i^2}.
\]
每个保留簇的非负空间轮廓选一个最大坐标。其他坐标的平方和由该列的交叉乘积和控制；被选最大坐标在至多 \(k\) 个位置上非零。条件 Jensen 和 Lebowitz 分别给
\[
 E Q_{ii}^2\le EM_i^4\le3V_i^2.
\]
这个论证只对物理非负列的数量作计数，不把平均协方差矩阵的普通秩当作该数量。

同一规则可根据更大的源 \(f\) 选择其最大 \(k\) 簇。只要点态 \(\sum_iw_i\le f_N\)，舍弃的 \(f_N\) 平方质量就逐簇大于子源平方质量；不需要每个子源自己的最大簇恰好被保留。

## 原模型尺度

在 \(f\) 的一个固定正平台内放入 \(m=\ell^3\asymp k\) 个等幅小 bump，网格间距为其宽度的 \(D=d_0\ell^2\) 倍，每个宽度为 \(s\asymp N/m\)。原有 sliding infrared 比较给
\[
 V_i\asymp b^2s^3\chi_{\lceil s\rceil},\qquad
 C_{ij}\le C\,b^2s^3\chi_{\lceil s\rceil}
                 /(D\|i-j\|_\infty).
\]
每点的三维格壳和至多 \(13\ell^2\)，故固定取大 \(d_0\) 后 \(C\le S/8\)。再取 \(m\ge12(b_0/a_0)k\)，得到根号项至多 \(S/2\)，所以舍弃原源方差至少 \(3S/8\)。

同一个 susceptibility 比较给
\[
 \chi_{\lceil s\rceil}
 \ge c(s/N)^2\chi_{\lceil N\rceil},
\]
因此
\[
 S/V_N(f)\ge c\,m(s/N)^5\asymp m^{-4}\asymp k^{-4}.
\]
这里全部比较在每个足够大的实数尺度成立。小 bump 中心不作非整数格平移；平台点数的统一下界明确覆盖中心的小数部分。真实自由盒中的小源方差损失由已有六像界控制为 \(O(s/R)\)，外盒深度一次选定，独立于 \(k\)。固定 \(N\) 后先作外自由体积极限，靠有限源诱导分区稳定传递平方质量；随后才变动 \(k,N\)。

## 张量补偿

CT27 给出多源的完整四阶分解：
\[
 \kappa_{ijkl}
 =\operatorname{Cov}(Q_{ij},Q_{kl})
 +\operatorname{Cov}(Q_{ik},Q_{jl})
 +\operatorname{Cov}(Q_{il},Q_{jk})-2ET_{ijkl}.
\]
其中 \(Q_{ij}=\sum_Ca_{iC}a_{jC}\)、\(T_{ijkl}=\sum_Ca_{iC}a_{jC}a_{kC}a_{lC}\)。对方差一正源，CS 与普通混合 Lebowitz 界给 \(ET_{iijj}\le3\rho_{ij}\)，从而
\[
 \operatorname{Cov}(Q_{ii},Q_{jj})+
    2\operatorname{Var}(Q_{ij})\le6\rho_{ij}.
\]
这个交叉控制不自动给单源的严格补偿缺口。

CT30–CT31 把已有 MC19 写成有限 \(k\) 证书：
\[
 K\ge\left[2(1-r_k)^2/k-3\operatorname{Var}Q\right]_+,
\]
从真实有限自由盒转到原态还须支付同盒 \(\Psi(\delta)\)。该证书仍须 **\(r_k\) 上界** 和严格的 \(\operatorname{Var}Q\) 上界。本批新得的 \(r_k\) 下界不能替代这两个输入。

## 阅读与来源边界

完整阅读了仓库 AGENTS.md、本 unit 的 ENTRY.md、input/problem.md、input/README.md；未读 AGENTS2.md。完整阅读所指定的三个前驱正文：

| 自有正文 | 当前 Git blob | SHA-256 |
|---|---|---|
| work/fk-shape.md | 204788830f529a51860a84275b621bda7d6bbf82 | 03274888ac16b74f3f1b2cda9b1a8ebb911b23f6df35b60508c715585efb5176 |
| work/zero-geometry.md | a20fc8fbe9d9116b102681c9838c262c0685ff3e | 72586d2edc5b0c5cf1b610efe0e631e977c99fddd92b313c8e2ba38e986bdf83 |
| work/magnetic-cluster.md | 5cb7c7784b90c07984793fbbf314c85e95acd31e | ea9b4768d93453ca9e121a3185ab8d6b971b9fc9bdc65ffde1ed86f3bab7c702 |

初次并行读三个正文的合并输出被截断；随后分别完整补读 fk-shape 尾部和 zero-geometry 两段，才算完成阅读。未把截断输出计为完整核读。没有重复旧数学检查或校准；source/数学输入按已经通过审查的自有正文采用，不宣称重新读完其所有原始文献。

根提示后，另完整只读 608d4b0 中 Ising 3.3.2 的 work/fk-root-mass-boundary-remainder.md，blob b2aac4ce2837e5819dd7662f3d374d09bf049031，FBR1–FBR31。其观测为固定根的普通 physical FK 簇、root-mass bias 和完整簇围困；本支为未倾斜 FK 的源平方质量，不是同一个概率观测。FBR26 的
\[
 \nu_R(K(0)\subset B_T)
 =(1-\delta_{R,T})E_{\nu_{R,T}^{\rm f}}e^{-L_T}
\]
保留了未控制的 Laplace 因子。CT1 和有限支持分区的外极限并未支付这个因子。该 peer 的单独 nonauthor review 及 CM/FRA 祖先未读；其更远结论未作为本证明前提。新稿 CT33 仅记录接口与适用范围。

## 失败记录与验证

曾考虑直接把有限矩阵秩、每个子源自己的最大簇、单个残差下界或普通耦合误差转为分布误差；均未采用，具体原因写在主稿 Section 8。此前 complete-graph Gaussian 补偿仍有效，没有重新跑该反例。

无数学程序或模拟。唯一执行的 Python 命令通过 uv 计算稿件与来源文件的 UTF-8 字节、SHA-256 和 Git blob 元数据，不作为数学证据。首次 apply_patch 调用因 JavaScript 模板内 Markdown 反引号导致语法错误，没有产生文件；修正调用后成功保存。失败未触及其他文件。

根接下来完整复核本冻结稿。本分支随后按根安排独立复核 vacuum-remainder.md；尚未读取其未完成正文，也未参与作者推导，因此可在作者另行冻结后按全文开始非作者审查。
