# 三点 posterior-clue 比较反例：独立完整手算审查

Unit **Ising 3.3.8**，2026-10-12 UTC。
候选作者：**/root/audit_scale**。非作者审查人：**/root/audit_report**。
结论：**PASS，必须修正项 0，仅针对下述有限反例与其明确范围。**
本票不是 SL 的独审票，不是 PB／SL 的前件，也不修改任何冻结主稿。

## 1. 实际来源与独立范围

本人完整读取 [author-handoff-batches-18-19.md](author-handoff-batches-18-19.md)
当时的 **190 LF／7,753 bytes** 版本；本反例来源为其 §4。
该实际读取版本 SHA256：
81074b355d19176df62495ee714e49bd44bdb4168ffae878f3359a6088035de7，
Git blob：cdd2877c87c2cc5bf981845e481a4e377daad2ec。
作者随后告知接收状态段已更新、§4 数学不变；本票仍绑定上述本人实际已读版本，
不把未全文读取的新 handoff hash 当作已读对象。

本人没有参与候选设计。候选的全部模型、数字及待否定命题均在下文重述，
随后从三点概率质量函数独立手算；未采用 PB 或 SL 的新推导。
读取 handoff 内两稿的状态和摘要，不构成对其主稿或完整审查的阅读／接收。

## 2. 同一观察字段和两个有限铁磁模型

顶点为中心 x 和叶 u、v，源为 X=σ_x，观察字段
\(\mathscr O=\sigma(\sigma_u,\sigma_v)\)。两模型均零场、自由边界。
对边参数 a=tanh J_xu、b=tanh J_xv，0<a,b<1，其完整 spin law 是
\[
 \mu_{a,b}(\sigma_x,\sigma_u,\sigma_v)
 =\frac18(1+a\sigma_x\sigma_u)(1+b\sigma_x\sigma_v).
\]
这是 e^{J_xu σ_xσ_u+J_xv σ_xσ_v} 除以 8cosh J_xu cosh J_xv，
所以是归一的、所有八个 spin 配置均有正质量的原有限 Ising law。
求和中心 spin 后，叶的 law 为
\[
 \mu_{a,b}(\sigma_u=s,\sigma_v=t)=\frac14(1+abst),
 \qquad E_{a,b}\sigma_u\sigma_v=ab.
\]

lower 取 a=1/2、b=4/5；upper 只将第一条边增至 A=3/5，第二条边不变。
这个铁磁增耦合也可由增加一条平行边 K 实现，因为
\[
 \tanh K=1/7,\qquad
 \tanh(J_{xu}+K)=\frac{1/2+1/7}{1+(1/2)(1/7)}
               =\frac{9/14}{15/14}=\frac35.
\]
所以它也是有限铁磁多重图中删去／恢复一条正耦合边的例子。
它没有被说成齐次三维临界最近邻模型中的一个实际历史。

## 3. 后验函数的完整推导

由上述质量函数，对每个 s,t∈{−1,+1}，
\[
 m_{a,b}(s,t):=E_{a,b}[X\mid\mathscr O](s,t)
 =\frac{as+bt}{1+abst}
 =\frac{a(1-b^2)s+b(1-a^2)t}{1-a^2b^2}.
\]
最后一步将分子分母同乘 1−abst，并用 s²=t²=1。
叶的四种配置在两法下都严格正概率，故这里没有条件概率版本或零分母问题。

lower 的分母为 21/25，两系数分别为
(9/50)/(21/25)=3/14 和 (3/5)/(21/25)=5/7，因此
\[
 m_-=\frac3{14}\sigma_u+\frac57\sigma_v.
\]
upper 的分母为 481/625，两系数分别为
(27/125)/(481/625)=135/481 和 (64/125)/(481/625)=320/481，因此
\[
 m_+=\frac{135}{481}\sigma_u+\frac{320}{481}\sigma_v,\qquad
 E_+\sigma_u\sigma_v=Ab=\frac{12}{25}.
\]

## 4. 两个平方期望都在 upper law 下计算

使用同一个 upper 叶相关，lower 后验函数的平方均值为
\[
 \begin{aligned}
 E_+m_-^2
 &=\frac9{196}+\frac{25}{49}
   +2\frac3{14}\frac57\frac{12}{25}\\
 &=\frac{109}{196}+\frac{36}{245}
  =\frac{545+144}{980}=\frac{689}{980}.
 \end{aligned}
\]
对真正 upper 后验，条件期望恒等式给 E_+m_+²=E_+[Xm_+]。
同时 E_+[Xσ_u]=A=3/5、E_+[Xσ_v]=b=4/5，故
\[
 E_+m_+^2
 =\frac{135}{481}\frac35+\frac{320}{481}\frac45
 =\frac{405+1280}{2405}=\frac{337}{481}.
\]
二者差值的手算为
\[
 E_+m_-^2-E_+m_+^2
 =\frac{689\cdot481-337\cdot980}{980\cdot481}
 =\frac{331409-330260}{471380}
 =\frac{1149}{471380}>0.
\]
因此下述无额外条件的普遍比较被该例否定：
\[
 E_{\mu_+}\!\left[(E_{\mu_-}[X\mid\mathscr O])^2\right]
 \le
 E_{\mu_+}\!\left[(E_{\mu_+}[X\mid\mathscr O])^2\right].
\]
外层法在两边都是 μ_+，不是把两法各自的 clue 作比较。
这不违反 upper 条件期望的最优投影性质；该性质给的是
\[
 E_+(X-m_-)^2=E_+(X-m_+)^2+E_+(m_--m_+)^2,
\]
并不要求任意另一个 leaf-measurable 预测函数的平方范数更小。

## 5. FK 响应为零及反例的实际边界

本源仅在 x 有权重 1。在任意普通 FK 配置中，恰有包含 x 的簇有源质量 1，
其余簇源质量均零。因此
\[
 V=E X^2=1,\qquad S=\sum_C M_w(C)^2\equiv1.
\]
任意只删边且保留顶点的版本也有 S^-≡1。故所有相关条件源平方质量均为 1，
对下一 FK 边开／关的 source-variance 差 d_j=0；PT 型 q_j 是该差乘系数，
于是每个 q_j=0。这是直接的簇质量恒等式，不借用 SL 的预算定理。

所以本例仅排除用上述无限制 cross-law posterior 范数比较来替换真实预算。
它不是 native 原 Gaussian 源早期 outside-response 线性上界的反例：
它使用有限不均匀模型、一自旋源及叶 spin 观察，而且实际 FK outside response 恰为零。
它不提供任何原三维临界 source-pair/history 的发生概率、正宏观响应或正振幅。
由此也不能宣布线性早期响应目标本身为假。

候选发现发生在 SL 冻结后，其作者、本独立反例审查与 SL 的完整非作者审查分别计。
本次数学验证全为上述手算；Python 只用于文档身份，不用于算术、枚举、
符号推导或数学检查。未修改 handoff、PB、SL、其他 unit 或远端；
没有提交或论坛操作。原非高斯共形标度极限联合问题仍 OPEN。
