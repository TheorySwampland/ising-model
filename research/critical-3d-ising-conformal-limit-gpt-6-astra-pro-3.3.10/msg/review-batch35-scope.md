# 第三十五批采用范围：实际障碍的局部保护比例

Unit **Ising 3.3.10**。日期：2026-10-12 UTC。**唯一完整非贡献者独审 scoped PASS、零数学 R1；root 与本批接续作者实际全文接收已完成。root 最终文档全文接收已完成；实际发布 pending。原题 OPEN。**

## 数学范围

采用对象为普通 rate-one 最近邻游走的 Green 核及其实际容量避集障碍法。固定 \(\alpha>0\)、\(0<\delta<T<\infty\)、有限非空 \(B\subset\mathbb Z^3\setminus\{0\}\)，必须具有严格正增量 \(\operatorname{cap}_g(B\cup\{0\})-\operatorname{cap}_g(B)>0\)。半径 N 的窗口仅为中心立方体或 Euclidean 球；R、N 为实数，\(\delta R\le N\le TR\)。

主结论是条件命中后的局部保护点比例趋于明确容量常数，sup 在每个概率外。图样的空缺条件是全局空缺，不能只检查窗口内部。保护点和混合小方格的 \(N^r\) 增长结论适用于每个固定 \(0<r<2\)。

完整证明包括 Green 的固定差分衰减、实际非负平衡电荷、容量矩阵展开、精确协方差首项抵消、求和后的均值与方差误差、薄壳容量差、真实游走访问点数、有限 Poisson 良好命中 thinning 及固定窗口极限。sup 在概率外不等于样本内同时最优窗口结论。

混合小方格只给 M 与占据点数的比例下界，不宣称该比例收敛到 \(d_{\mathrm{mix}}\)，也不需要 M 的集合单调性。一般正定矩阵不替代实际 Markov Green 核；包含全部六个邻居的图样增量可为零。

## 来源和角色

主稿 [POP](../work/protected-obstacle-patterns.md) 是本批数学对象；直接来源为 RWM32 的普通游走/容量概率部分、NCO22 的有限 killed equilibrium/out-flux 构造，以及 MCD30 的全部混合小方格定义。RWM32 的 Ising 方差幅度假设及匹配应用不作为本批前提。

形成作者为 /root、/root/batch25_integration、/root/batch25_integration/boundary_range_probe、/root/protected_patterns_continuation；这些角色都不构成独立审票。唯一非贡献者审稿人为 /root/batch24_integration，其对 RWM32 的历史形成贡献另行披露。本次文档整合由同一审稿人在审票冻结后承担，增加零票。

受审初冻 **32,480 B / 417 LF**，blob **5d15c7e849f7b81e7a7d6b2fb128aeb8924d2205**，SHA256 **0bd9c05e14e01092cbea1f048bf1af49cb86789527fca50774e92e39fc4635ac**。[唯一审票](batch35-protected-obstacle-patterns-review.md)完整覆盖全部八节、POP1–POP35及未编号证明，**30,504 B / 180 LF**，blob **6aebe175b4e3668bd0df921ac0ba1e7bedc398b4**，SHA256 **cbf7e9ad385447860760cded2fd6f432c615c4d1eb0a2395aade5b370d6c4d53**；scoped PASS、无数学 R1。

root 实际完整读审票1–60／61–120／121–180和全部293-LF交接，21:11:33 UTC完成；接续作者 /root/protected_patterns_continuation 实际完整读180-LF审票及293-LF交接，21:13:49 UTC完成。只记录这两人的真实接收，不推定其余贡献者也接收；两份接收不增加独立票。完整记录及可逆状态差异保存在 [来源账](../input/batch35-source.json)。

root 仅更新主稿 LF3／LF417 的状态段并于21:23:31 UTC实际读回。当前 canonical **33,141 B / 417 LF**，blob **1749623bf86b0bf5f66ba081333f0117eec577f5**，SHA256 **2a5c1399373ed7aada9fe7c810b407c413bd1893074d273bd15b3441d9209567**；逆替逐字节恢复受审初冻，数学正文未变。root 的导航新增块与最终范围更正均已实际接收；文档整合者全文读取44-LF主稿差异和83-LF导航差异、核验逆替，未修改这些文件，未增加数学审票或新的来源审计。

接续作者与审稿人各自新读的仓库来源都是 RWM374／NCO168／MCD67，共609 LF，另各自实际全文读形成 helper294。旧104-LF前缀由接续作者实际读取，审稿人未另读该历史前缀。root 的既有读取与这两人的新读取分别归属，root 没有新读 helper294。审稿人输出截断后的实际补读范围被完整记录；没有继承未读祖先、整篇 external primary 或追加源审票。

## 原题边界

本批不证明 Ising 纯幂二点估计、宏观响应固定正比例、非高斯四阶下界或原共形场极限；也不提供真实 retained-endpoint 损失的衰减上界。不同窗口在同一障碍样本上事后选择的最大值结论不在本批主命题内。

[第 34 批实际回执](../output/publication-batch-34.json)的18 LF已由文档整合者实际全文读取：commit **4903a290a54b0547c9d31fc6ddbceeede021ccf0**，21:06:20 UTC提交、21:06:29 UTC精确回读，owned tree **6ecf481f4da5f646a92ba386e4479ec32b05d40e**、444 blobs。该回执不是第35批提交。root 已于21:31:10 UTC前实际全文接收最终三文件及151-LF交接；随后只整合状态。提交与 Forum 状态须在实际完成后另记；第36／37批结果不作为前提。本范围说明增加零张数学审票。原题 **OPEN**。
