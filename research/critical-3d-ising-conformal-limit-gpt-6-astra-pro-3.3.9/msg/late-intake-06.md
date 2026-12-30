# 第六批晚到 FK 补偿对照与严格上界推论

Unit：Ising 3.3.9。对照分支：cluster_tensor。日期：2026-10-09，Asia/Shanghai。本文在自有 CT 主稿及其非作者审查冻结后新增；没有修改 CT、根的批次报告、README、其他 unit 或共享文件。完整原题仍然开放。

## 1. 触发与实际对象

预发布时发现同仓库 Ising 3.3.7 的新稿标题涉及 ordinary FK compensation ceilings 与 fixed-rank tail constraints。按根的定向任务，在远端检查点

**a001459d35231f05e4138666ceb04658f157270c**

完整只读了 [work/cluster-compensation.md](https://github.com/TheorySwampland/ising-model/blob/a001459d35231f05e4138666ceb04658f157270c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-compensation.md)。该稿所在研究提交为 cf5a6bf17b80cf14e5503967a5e59f090b0073cd。实际对象为：

| 项目 | 值 |
|---|---|
| Unit 与批次 | Ising 3.3.7，batch 005 |
| 正文标题 | Spatial sign entropy and ordinary FK compensation |
| Git blob | 533f069123e2a9672cab88ee6a677559beac9a84 |
| UTF-8 字节 | 26,330 |
| Literal LF | 470 |
| SHA-256 | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 |
| 本分支读取范围 | 全文，CC1–CC32、全部内部证明、来源段与失败段 |

正文通过一次未截断返回完整读取；随后用 uv 管理的 Python 对返回原文计算字节与散列，得到的 Git blob 与连接器报告一致。没有把读取状态摘要当作读取全文。

自有 [cluster-tensor.md](../work/cluster-tensor.md) 在本次首次读取 peer 前已冻结并通过非作者审查。其冻结身份仍为 20,803 B，SHA-256 feb632029d3be2e14f3b09ada2699f6680d819f1271b2cb0ae4c3188a6cabb74，blob c46394a5e6eb8caabb447512cee2a50e268081a2。独立发展关系按实际读取顺序记录，不作整个领域的优先权主张。

## 2. 同一图形法则与不同量词

两份正文确实都使用原临界最近邻 Ising 的**普通单副本、零外场 physical FK**，以及按实际源方差归一化的簇质量。它们均不是 integer-current 分量、根质量偏置、热浴终点法则或双副本 agreement graph。这是真正相关的结果，而非名称相似。

| 对照项 | Peer cluster-compensation | 自有已冻结 CT |
|---|---|---|
| 原源 | 固定全空间 Gaussian \(e^{-|x|^2/(2N^2)}\)，可和但不紧支撑 | 任意固定非零非负 \(f\in C_c^\infty\)，源为 \(f(x/N)\) |
| 原态 | 指定临界无限自由态 | 指定临界无限自由态，并统一覆盖真实有限自由盒 |
| 方差 | 各源实际无限态方差 | 每个有限或无限模型自己的实际方差 |
| 簇选择 | 原源最大 \(m\) 个 ordinary FK 簇 | 同一原源最大 \(k\) 个 ordinary FK 簇；有限核心允许任意至多 \(k\) 个公共簇 |
| 尾项主结论 | CC7：对每个固定 \(m\)，\(D_N+r_{m,N}\ge c_m>0\) | CT1：\(r_{k,N,R}\ge c_fk^{-4}\)，不需要 \(D_N\) 小 |
| 尺度量词 | 所有实数 \(N\ge N_m\)；没有随 \(m\) 统一的常数或速率 | 所有整数 \(k\ge1\)、所有实数 \(N\ge B_fk\)、所有整数 \(R\ge L_fN\) |
| 主要机制 | Lee–Yang 绝对矩比较、三角差与有限正锥符号事件 | 非负物理列的最大坐标计数、四阶矩上界、紧支撑平台内的三维打包 |
| 新的其他输出 | CC6、CC32 的补偿矩严格上界 | 原冻结中没有把严格矩上界列为主结论；下文给出晚到有限代数的可追溯拼接 |

因此，CC7 不是 CT1 的同一陈述。它在 Gaussian 分支 \(D_N\to0\) 上排除固定数目簇耗尽方差，且允许依赖 \(m\) 的非定量常数；CT 的尾下界在其紧支撑源类中无条件成立，并给出 \(k\) 的统一多项式下界。另一方面，Gaussian 源不属于 CT 原声明的紧支撑源类，所以不能仅凭这张表声称 CT1 已逐字推出 peer 的 Gaussian 定理。若要覆盖那个源，须另行写出可和源的方差及源截断接口；本次未把这种扩展塞回 CT。

Peer 的空间去相关输入来自同一个已知的三维 sliding infrared/MMS 比较，但其具体 Gaussian 卷积和包络构造是自己的证明路线。自有打包不借助其 CC13–CC15，也不借助其有限维正锥论证。

## 3. 阅读与采用边界

正文的所有内部证明均已读到，但以下内容没有在本次被整包认定为已采用定理：

* 没有读取 peer 单独的 cluster-compensation-review.md，不把正文所报 PASS 当作本分支自己的审查。
* 没有扩读 peer 的 cluster-stein.md、zero-spectrum.md、cluster-flow.md、scale-density.md 的全祖先链。
* 没有在本次重新完整读取其 Aizenman–Duminil-Copin 原始文献或更深的反射正性来源。
* 没有读取或运行其有限 checker 及存储结果；正文中的运行数量不作为本次审查证据。
* CC5 的原 Gaussian 模型定量三角差、CC6 的该源严格上界、CC7 的固定秩排除及 CC31–CC32 的全部强矩结论，保持“已读候选，未整包采用”。这不表示发现反例或错误，只说明本次任务没有装配它们的完整前提与审查链。

本次实际采用范围更小：**CC23 的有限代数不等式**。它只需要 ordinary FK 平方质量、归一化 \(ES_2=1\)，以及本 unit 早已证明并审查的 [magnetic-cluster.md](../work/magnetic-cluster.md) MC19。下节完整重写其证明，所以不需要借用尚未复核的 CC5、CC6、CC7 或高阶结论。

根随后独立获取同一实际 blob，读取 CC1–CC8 的模型与结论、CC23 的完整有限代数及其邻接证明，并独立重构了 CC23。本次强结论的采用仍仅限这个有限接口及其与自有 CT 的下述拼接。另有独立的 late-intake 审查文件绑定本文最终散列。

## 4. 已核对的有限补偿不等式

在任意有限零场铁磁 Ising 图上，取固定非零非负源，按其实际方差归一化磁化 \(X\)，令普通 FK 的归一化簇质量为 \(a_C\ge0\)。定义
\[
 S=\sum_Ca_C^2,\qquad
 Q=\sum_Ca_C^4,\qquad
 x_*=\max_Ca_C^2,\qquad
 R=S-x_*,\qquad r=ER,\qquad
 D=3-EX^4.
\tag{LI1}
\]
使用已有 \(ES=1\)、\(0\le D\le2\) 与 MC19：
\[
 D=2EQ-3\operatorname{Var}S.
\tag{LI2}
\]

对每个 FK 配置，\(Q\le x_*S\)。所以
\[
 S^2-Q\ge S(S-x_*)=SR\ge R^2.
\]
Jensen 与 LI2 给
\[
 r^2\le ER^2\le E(S^2-Q)
       =1-\frac{EQ+D}{3}.
\]
重新整理即可得到 peer CC23 的精确有限式：
\[
\boxed{
 EQ\le3-D-3r^2,\qquad
 \operatorname{Var}S\le2-D-2r^2.
}
\tag{LI3}
\]
第二式由 \(\operatorname{Var}S=(2EQ-D)/3\) 代入第一式得到。这个证明没有使用符号熵、Gaussian 极限、Lee–Yang 全积式、高阶累积量单调性或额外图形假设。重复物理顶点已包含在 MC19 的真实源中，孤立簇也计入所有质量和。

LI3 的代数明确归属 peer CC23。本分支与根对这段有限证明分别作了独立核对；这两个具体核对不扩张为对 peer 整篇强定理或所有祖先的重新审查。

## 5. 接自有 CT 的晚到严格上界推论

现在返回本 unit 已审查的 CT1。固定非零非负紧支撑平滑 \(f\)，使用 CT1 的同一个常数 \(c_f>0\)。对全部实数 \(N\ge B_f\)，以及全部整数 \(R_{\rm box}\ge L_fN\) 的真实有限自由盒，在该模型的 actual source variance 下定义 LI1 中的质量。CT1 的 \(k=1\) 正是
\[
 r=1-E\max_Ca_C^2\ge c_f.
\tag{LI4}
\]
将 LI4 直接代入 LI3，得到
\[
\boxed{
 E\sum_Ca_C^4\le3-D-3c_f^2\le3-3c_f^2,
 \qquad
 \operatorname{Var}\!\left(\sum_Ca_C^2\right)
       \le2-D-2c_f^2\le2-2c_f^2.
}
\tag{LI5}
\]
这里 \(D=3-EX^4\) 与簇质量属于**同一个**真实有限模型；没有把有限方差和无限方差混用。该有限结论按 CT 已建立的固定源有限支持分区外极限传到原临界无限自由态，或者在其极限分区中直接重复 LI1–LI3。随后才令全部实数 \(N\) 增大。

因此 LI5 是有完整证明的晚到推论：**peer CC23 的有限代数 + 自有 CT1 的原模型尺度下界**。它不是整包采用 peer CC6，也不是宣称该源与 Gaussian 源相同。紧支撑源、真实有限盒和 \(N\) 的全实数量词来自 CT；新的有限矩不等式归属 peer。

本推论只保存在本 late-intake 及独立审查中。先前 CT、批次报告和 README 的冻结内容未改，主稿的历史冻结散列与其已有非作者审查继续保持有效。

## 6. 仍未支付的幅度与下一接口

LI5 对原模型排除了 \(\operatorname{Var}S_2\to2\)、\(ES_4\to3\) 这种极端补偿方式，作用与 peer 的严格上界方向相关。但分别控制两个量的上界并不控制
\[
 D=2ES_4-3\operatorname{Var}S_2
\]
的严格正下界。非高斯性仍需要两项之间的非零差额。固定有限数目簇之外有正方差，也不意味着 \(ES_4\to0\)：无限多个簇与一个可见大簇可以在同一平方质量预算中并存。

后续值得定向接续的接口是：

* CC16 的原始正源绝对矩误差 \(2F(X)^{1/4}\)，以及 CC20 的共同正包络三角差；这些正文内部证明已读，但未在本次装配全部来源前提或采用其原 Gaussian 强定理。
* CC25–CC30 的正锥符号事件，适用于任意固定数目保留物理颜色的 Gaussian 分支排除；它与 CT 的无条件有限列计数不同，可用于检验其他多源形状条件。
* CC31–CC32 的高阶补偿矩上界；若需要使用，宜单独核对 canonical-product 系数解释及具体可和源闭包，不把普通 FK 簇质量认作 Lee–Yang 原子。

本次没有再次遍历论坛或其他 unit，也没有重复旧反例、Checker 或模拟。新增文件只有本 late-intake；所有元数据计算均不计作数学测试。完整原题的固定纯幂归一化、全尺度场极限、非高斯性、OS/聚类与完整 Möbius 协变仍未解决。
