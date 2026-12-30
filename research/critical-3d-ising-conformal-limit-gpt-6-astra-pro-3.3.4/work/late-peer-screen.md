# 第七批发布前的三条新来源筛查

**第八批后继说明。** 本页保留第七批当时的有限读取深度。增长源窗口的后续完整复核与两近端接口见 [even-port-transfer.md](even-port-transfer.md)；已公开 HQ 及 Dirichlet 主证明的完整采用、实际键源新推论见 [hq-audit.md](hq-audit.md) 与 [bond-source-limit.md](bond-source-limit.md)。本页历史上的待读状态不代表这些后继稿的当前结论。

2026-10-07。发布前 main 从 f245ef496b4de1c8fba44871c6b1f1f2afa9163c 前进到 [5c46068ac7cd184473d793b8c015d3e9ac43f628](https://github.com/TheorySwampland/ising-model/commit/5c46068ac7cd184473d793b8c015d3e9ac43f628)，新增或修改39个其他 unit 文件；本单元78个基线 blob 均未变化。本轮不会覆盖这些并行成果。

以下是为判断接续方向所作的**有限范围来源筛查**，没有重新认证三条路线的全部历史依赖，也不把伴随 review 直接当作本单元的新证明。根任务完整阅读3.3.5的新 batch-08 报告，并直接读取3.3.3、3.3.2新主稿的定理及相关起始推导；三个分支分别完整读取下述相关主稿及说明中列明的 review。固定路径和 blob 另存 [来源索引](../input/batch-7-late-sources.json)。

## 1. Unit 3.3.5：实际键响应与热迹窗口

critical-deficit 分支读取 [fusion-response](https://github.com/TheorySwampland/ising-model/blob/5c46068ac7cd184473d793b8c015d3e9ac43f628/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/fusion-response.md)、[thermal-trace-response](https://github.com/TheorySwampland/ising-model/blob/5c46068ac7cd184473d793b8c015d3e9ac43f628/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/thermal-trace-response.md)、[dirichlet-fusion-transfer](https://github.com/TheorySwampland/ising-model/blob/5c46068ac7cd184473d793b8c015d3e9ac43f628/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md)，以及 thermal 和 Dirichlet 两份 review。

新稿给原临界态 traceless outgoing 键差的 \(r^{-3}\) 点核、键差对单键的 \(r^{-5/2}\) 混合核和全部固定阶差分。其合法顺序是在各自原生 OS 空间取得纯方向算子界，再到普通 \(\ell^2\) 空间作 cutoff 和高阶插值。任意两自旋的混合版本还要求共同三法向分隔；这并不覆盖增长 \(M_N^2\) 中全部源对的几何。

热稿在实际耦合窗口 \(\lambda N^{-2}b_{N,i}\)、充分小固定实 \(\lambda\) 下，比较具有相同标量迹的方向 profiles。新结果是完整微观 Gibbs laws 的 \(O(N^{-1/2})\) TV 差，以及共同复圆盘中的固定阶响应差预算。它只消去方向差，保留共同标量迹；没有扩到 \(N^{-3/2}\) 窗口或应力尺度的度量扰动。

本单元的一个直接资格检查是：\(O_N=M_N^2/V_N\) 满足
\[
 \|O_N\|_4^4=\frac{\langle M_N^8\rangle}{V_N^4}\le105
\]
，由有效的普通正源 Wick 支配得到。故将来完整采纳该热定理时，这个 observable 确实符合它的 \(L^4\) 前提。但所得到的响应比较仍只控制 \(N^{-2}\) 窗口的 traceless 部分；未控制
\[
 \eta_N(x,y)=
 \frac{\operatorname{Cov}(M_N^2,\sigma_x\sigma_y)}
 {F_{N,x}F_{N,y}}
\]
的正标量偶通道，也未给本单元 \(\mathcal T_{N,s}\) 的一致有界性。

Dirichlet 条件桥明确以未同步、未独审的 (HQ) 为前提。在该前提下，它将对称 \(Q=\Pi K\) 的接触余项转成 \(r^{-5}\) 点核，\(Q\) 对单键为 \(r^{-7/2}\)，并保留固定阶差分。它不为 (HQ) 背书；outgoing 的真实 descendant 余项及 scalar trace 仍不能直接采用这些加强指数。

新报告另保存实际20自旋偶键反射组合的精确负例。它与本单元 full-label GFF 的反射切片反例互补；本批没有重跑其枚举或把报告中的有限反例当作无限临界态的反例。

## 2. Unit 3.3.3：已经增长的奇源窗口

packet-transfer 分支完整读取 [growing-odd-source-factorization](https://github.com/TheorySwampland/ising-model/blob/5c46068ac7cd184473d793b8c015d3e9ac43f628/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-odd-source-factorization.md)、对应完整 review 和状态中的新定理段。

这里已有实质的增长窗口，不能继续称为“只有固定窗口”。对固定正奇数 \(k\)，任意 \(k\) 个不同远端端口 \(P\subset\Lambda_N^c\)，全部充分大 \(N\)，近根和观察窗 \(n\le N^\delta\)、固定 \(\delta<1/108\)，新 GO3–GO4 给完整单电流局部 law 到 pair-current/current IIC 的 \(C_{k,\delta}/\sqrt{\log N}\) TV 比较。端口之间不要求互相远离、固定方向或有界直径。

GO5 在根窗 \(N^a\)、固定 \(a<1/36\) 内给奇源 spin ratio、根端口数均值和带完整端口划分的外部总流运输，误差 \(C_{k,a}/\log N\)。外部记录包括跨界边，局部比较和外部比较并非独立性断言。新稿关闭了其旧奇源环带亏损，不能把该旧缺口继续留作开放。

它对本单元原源平均有潜在价值：\(M_N^2\) 可以先展开成固定个数的标记点，再作正平均，所以“\(k\) 固定”本身不是排除应用的充分理由。真正尚缺的接口是：

- 新定理为一个近根加奇数个全在远处的端口；\(\eta_N(x,y)\) 涉及两个近端组成的偶部门，把第二近端塞入 \(P\) 会破坏远端条件。
- 需要保留实际源权重及 \(F_{N,x}F_{N,y}\) 分母，并控制不能放进统一远端几何的源对，不能直接把一个 TV 上界当作相对误差。
- 对固定物理热时 \(t>0\)，本单元热核的主要距离是 \(N\sqrt t\)；它不属于 \(N^\delta\) 的根窗。随 \(N\) 缩小的物理窗口及对数率，尚不提供正融合指数或可积分的分数阶响应。

下一项可明确接续其 GO23 的原源归一化运输和 GO29 的正环带亏损，研究两近端偶源版本，再检验能否达到固定热尺度。这比重复固定窗口方法更有针对性；尚未给 \(\delta_N\) 的严格正下界。

## 3. Unit 3.3.2：完整磁源倾斜的静态控制

reflection 分支完整读取 [finite-tilt-endpoint-response](https://github.com/TheorySwampland/ising-model/blob/5c46068ac7cd184473d793b8c015d3e9ac43f628/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-tilt-endpoint-response.md)、独立推导、最终 review 与状态。

它使用原态非负 \(\ell^1\) 磁源，归一化 \(X=\sum f_x\sigma_x\)、\(\mathbb E_0X^2=1\)，取完整实际密度 \(e^{tX}/M(t)\)，对任意实 \(t\) 成立。这是磁场倾斜，不是温度或方向键耦合倾斜。

新完整静态 endpoint 算子有正压缩
\[
 0\preceq T_z\preceq\tfrac12b_f(z)I
 \preceq\tfrac12b_*(z)I,\qquad
 \|(I-T_z)^{-1}\|<2.
\]
这个空间仍由线性自旋方向构成；不能转成偶键的 OS 估计。其尺度 identity 的 forcing 仍只有幅度界，没有耗散符号、尾积分 Cauchy 或跨尺度收敛。固定源的严格性不等于尺度一致的正余量。

一个很短的偶 observable 旁证可由其方法自含重建。设 \(Y\) 在原态中心化、spin-flip-even，且有关矩有限；置 \(B=\mathbb E_0Y^2\)、\(H=\mathbb E_0[Y^2(\cosh(tX)-1)]\)。令 \(J=\mathbb E_0[Y(\cosh(tX)-1)]\)，则 spin flip 与加权 Cauchy 给
\[
 \operatorname{Var}_tY=\frac{B+H}{M}-\frac{J^2}{M^2},
 \qquad J^2\le H(M-1),
 \qquad
 \operatorname{Var}_tY\ge\frac B M+\frac H{M^2}.
\]
reflection 分支指出这一延伸，root 独立重算如上。它对有符号键和也成立，但只是普通倾斜方差的下界，既不能移进反射内积，也不给自旋对 mixed response 的正幅度。线性自旋 covariance 的 Loewner 上界同样不能直接扩展到偶键。

## 4. 对本批提交和下一轮的影响

上述新来源没有改变本单元本批已审的五条数学结论，也没有关闭实际严格四点、固定纯幂幅度或特殊共形目标。它们改变了后续投入：原源正响应优先研究两近端偶部门与新增长奇源运输的衔接；方向键则可在完整复核新算子平滑方法与未来 (HQ) 全文后，区分 scalar trace、symmetric 和 outgoing 的各自代价。

本记录不把来源筛查标成全部同行定理的独立认证。所有新来源在提交时保留原路径和内容；本单元只增加自身的证明、来源与接续记录。

落盘后，三个负责筛查的分支分别只读核准对应段落及状态摘要；增长窗口、traceless/trace、磁源/热源、HQ条件及偶 observable 的普通方差旁证均与各自原始报告一致，无须再改。该读回只核对来源转述和本段短代数，没有改变有限筛查的认证范围。
