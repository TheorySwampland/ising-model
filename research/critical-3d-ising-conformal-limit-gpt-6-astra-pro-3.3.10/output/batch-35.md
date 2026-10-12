# 第三十五批：实际容量障碍的局部保护图样比例

**Unit：Ising 3.3.10。日期：2026-10-12 UTC。状态：唯一完整非贡献者独审 scoped PASS、零数学 R1；root 与本批接续作者已实际全文接收。最终文档已由 root 完整接收并完成状态整合；第 35 批实际发布 pending。原始问题继续 OPEN。**

## 1. 主结论和明确常数

[POP 主稿](../work/protected-obstacle-patterns.md)使用每条有向最近邻边跳跃率为 1、总率为 6 的普通连续时间游走，\(g=(-\Delta)^{-1}\)。实际障碍法由有限集避集律
\[
 P(\mathcal O^u\cap A=\varnothing)
 =e^{-u\operatorname{cap}_g(A)}
\]
确定。所有概率都在这个相关障碍法下计算。

固定有限非空图样 \(B\subset\mathbb Z^3\setminus\{0\}\)，令 \(F=B\cup\{0\}\)、\(\gamma=g(0)\)，并要求严格容量增量
\[
 \kappa_B=\operatorname{cap}_g(F)-\operatorname{cap}_g(B)>0,
 \qquad d_B=\gamma\kappa_B\in(0,1].
\]
保护事件为 \(x\in\mathcal O^u\) 且 \(x+B\) 中每一点全局空缺，指示量记 \(X_x^B\)；普通占据指示量记 \(Y_x\)。对中心窗口 \(A_N\)，\(X_N^B,Y_N\) 为相应计数。固定 \(\alpha>0\)、\(0<\delta<T<\infty\) 和 \(h>0\)，在 \(u_R=\alpha/R\) 下，
\[
 \max_{A\in\{Q,B\}}\sup_{\delta R\le N\le TR}
 P\left(Y_N>0,\left|\frac{X_N^B}{Y_N}-d_B\right|>h\right)
 \longrightarrow0 .
\]
这里 \(Q_N=\{|x|_\infty\le N\}\)、\(B_N=\{|x|_2\le N\}\)；窗口符号 \(B_N\) 与固定图样 B 分开。R、N 都取实数，sup 在概率外。命中概率在这个尺度区间有统一正下界，所以还得到条件于命中的比例收敛。对每个 \(0<r<2\)，命中而保护点数小于 \(N^r\) 的概率也一致趋零。

## 2. 协方差的首项如何抵消

主稿从离散 Fourier 表示直接证明
\[
 g(z)=O((1+|z|)^{-1}),\qquad
 g(z+v)-g(z)=O_v((1+|z|)^{-2})
\]
对每个固定 v 成立。通过有限 killed Green 的平衡电荷和外盒极限，先取得实际非负平衡测度，再采用容量矩阵逆公式。

相隔 z 的两个固定有限集合，其并集容量等于各容量之和减去 \(2c_Ac_Cg(z)\)，余项 \(O(|z|^{-2})\)。避集协方差因此具有可精确消去的首项。记 \(a=\operatorname{cap}_g\{0\}\)、\(b=\operatorname{cap}_g(B)\)、\(f=\operatorname{cap}_g(F)\)，取
\[
 d(u)=\frac{fe^{-uf}-be^{-ub}}{ae^{-ua}},
 \qquad D_x=X_x^B-d(u)Y_x .
\]
这个选择使 \(be^{-ub}-fe^{-uf}+d(u)ae^{-ua}=0\)，消去长程协方差中的 \(g(z)\) 首项，给出
\[
 |\operatorname{Cov}(D_x,D_y)|
 \le \frac{Cu}{(1+|x-y|)^2},\qquad
 |ED_x|\le Cu^2,\qquad
 \operatorname{Var}\Big(\sum_{x\in A_N}D_x\Big)\le CuN^4.
\]
这使用实际有限集合的联合避集概率，不假设障碍点独立。

## 3. 分母的高概率下界与极限顺序

将误差除以占据点数，需要实际正迹的下尾控制。主稿完整重建 RWM32 中与 Ising 幅度无关的游走证明：边界逃逸的整数距离层迭代给薄壳容量差；平方鞅最大值和单点重返几何尾给任意 \(0<s<2\) 的访问点数；有限外流 Poisson 轨迹按良好命中事件 thinning。

固定窗口、强度和步数后，才将外盒送至无穷。所传递的是有限窗口的二进制避集法，无需预设整个轨迹空间极限或无代价指定入窗分布。结果为
\[
 \max_A\sup_{\delta R\le N\le TR}
 P(0<Y_N<N^s)\longrightarrow0,\qquad 0<s<2.
\]
取 \(3/2<s<2\)，均值误差除以 \(N^s\) 为 \(O(R^{1-s})\)，方差除以 \(N^{2s}\) 为 \(O(R^{3-2s})\)。Chebyshev、上述真实分母下界及 \(d(\alpha/R)\to d_B\) 完成比例结论。没有使用 RWM32 的额外 Ising 方差幅度假设。

## 4. 严格增量与混合小方格

令 \(v=(g(b))_{b\in B}\)、\(G_B=(g(b-c))_{b,c\in B}\)、\(h_B(0)=v^TG_B^{-1}\mathbf1\)。Schur 补给
\[
 \kappa_B=
 \frac{(1-h_B(0))^2}{\gamma-v^TG_B^{-1}v}.
\]
分母严格为正。若 B 包含原点的全部六个邻居，则 \(h_B(0)=1\)，增量为零；本批没有宣称每个有限图样都具有正比例。

对于 \(B_{\mathrm{mix}}=\{e_1,e_1+e_2\}\)，两点矩阵和 Green 的严格正定性给 \(h_{B_{\mathrm{mix}}}(0)<1\)，故 \(d_{\mathrm{mix}}>0\)。每个保护占据点 x，唯一锚定小方格 \(\{x,x+e_1,x+e_1+e_2,x+e_2\}\)：一条边接触障碍，另一条边的两个端点全局空缺。该映射单射，即使规定空缺的邻点在窗口外也成立。因此，对 MCD30 中计数所有方向的混合小方格数 M，
\[
 X_N^{B_{\mathrm{mix}}}\le M(\mathcal O^{\alpha/R}\cap A_N).
\]
这给条件命中后的 \(M/Y_N\) 下界 \(d_{\mathrm{mix}}-h\)（任意 \(0<h<d_{\mathrm{mix}}\)）及 \(N^r\) 增长，\(0<r<2\)。只给比例下界，不声称 M 的比例极限等于该常数，也不使用 M 随障碍集合增大的单调性。

## 5. 来源、独审和原题位置

直接来源为本 unit 的 [RWM32](../work/random-window-matching-decay.md)、[NCO22](../work/native-capacity-next.md) 的有限 out-flux 构造，以及 [MCD30](../work/matching-certificate-decay.md) 的混合小方格定义。主稿内完整写出 Fourier、实际平衡、容量展开、协方差抵消和正迹概率证明。[来源账](../input/batch35-source.json)与[采用范围](../msg/review-batch35-scope.md)区分每位作者和审稿人的实际读深；此前源审票不替代本批独审。

形成贡献者为 /root、/root/batch25_integration、其 boundary_range_probe 子代理和 /root/protected_patterns_continuation。唯一完整非贡献者审稿人为 /root/batch24_integration，其此前 RWM32 作者身份另行披露；其在本批独审后整理这三份文档，不增加第二张票。

受审初冻为 **32,480 B / 417 LF**，blob **5d15c7e849f7b81e7a7d6b2fb128aeb8924d2205**，SHA256 **0bd9c05e14e01092cbea1f048bf1af49cb86789527fca50774e92e39fc4635ac**。唯一 [完整审票](../msg/batch35-protected-obstacle-patterns-review.md) 为 **30,504 B / 180 LF**，blob **6aebe175b4e3668bd0df921ac0ba1e7bedc398b4**，SHA256 **cbf7e9ad385447860760cded2fd6f432c615c4d1eb0a2395aade5b370d6c4d53**；全部八节、POP1–POP35及未编号证明均 scoped PASS、零数学 R1。

root 已实际完整接收审票1–60／61–120／121–180及293-LF交接，完成钟 **21:11:33 UTC**；接续作者 /root/protected_patterns_continuation 实际全文接收审票180 LF及交接293 LF，完成钟 **21:13:49 UTC**。两人均接受全部实际分布、严格增量、限序、概率外确定性 sup 和局部结论范围。没有宣称其余两位形成贡献者也完成审票接收。

root 此后只更新主稿 LF3／LF417 的两处状态段，实际读回完成于 **21:23:31 UTC**。当前 canonical 为 **33,141 B / 417 LF**，blob **1749623bf86b0bf5f66ba081333f0117eec577f5**，SHA256 **2a5c1399373ed7aada9fe7c810b407c413bd1893074d273bd15b3441d9209567**；精确逆替恢复上述受审初冻，数学修改为零。导航新增块及最终范围更正已由 root 实际读回；本文档整合者全文读取两份可逆差异记录并核验逆替，未修改主稿或导航，也未将文档接收算作新的来源审计或独立票。

接续作者本次实际读取 RWM374、NCO168、MCD67，共 **609 LF** 仓库来源，另全文读形成 helper294和旧前缀104 LF；审稿人另独立新读同样的609 LF仓库范围和 helper294 LF，未新读旧前缀。审稿人的一次合并输出截断，已用 RWM191–374和NCO全部所列范围完整补读。root 的既有来源阅读按历史保留，未把接续作者或审稿人的这些新阅读算作 root 的新阅读；root 未新读 helper294。没有新外部 primary-paper fetch，也不声称完成原 interlacement 轨迹空间或其他祖先的整篇审计。

这是实际容量障碍的局部组成定理。局部保护点或混合小方格的数量，尚未与完整 Gaussian 权重下的宏观保留响应建立所需比较。第 34 批的 raw 最小匹配证书退零不能反转成真实响应的衰减上界；本批也没有提出这一反转。固定纯幂、全实 mesh 场及全部 Schwartz 混合矩极限、非高斯性、完整 OS/clustering 与 Möbius/SCT 继续 OPEN。

上一批 [第 34 批实际回执](publication-batch-34.json) 记录 commit **4903a290a54b0547c9d31fc6ddbceeede021ccf0**，21:06:20 UTC 提交，21:06:29 UTC main 精确回读；owned tree **6ecf481f4da5f646a92ba386e4479ec32b05d40e**，444 blobs。该18-LF回执已由本批文档整合者实际全文读取。

**本批的唯一独审、上述两份完整接收及 root 最终文档接收均已完成。** root 于21:31:10 UTC前实际全文读取最终报告94 LF、来源账1268 LF、采用范围33 LF和文档交接151 LF；随后只做本报告、范围及来源账的状态整合，增加零张审票。第35批实际发布与远端回读仍待执行。 精确主稿状态和导航差异由来源账记录，不预填未来提交、远端回读或 Forum 成功。第 36／37 批成果不作为本批前提。
