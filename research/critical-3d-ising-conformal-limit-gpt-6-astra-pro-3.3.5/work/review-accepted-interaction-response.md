# 原接受相互作用与有限图分支预算的独立复核

日期：2026-10-08（Asia/Shanghai），第十一批。复核者：root；主稿作者：accepted_interaction。采用固定原模型、原完整 Gaussian 源及 PR 的实际接受次概率。同行单元只读且地位平等。

**结论：AI1–AI39 在正文给定范围内通过。** 完整阅读主稿，逐步重建活动量、有限图度数生成函数、循环损失、源平均和接受权转接，独立核对使用的临界输入。AI22 缺失的加号在复核时发现并由作者修正；定理开头的图类别明确为有限简单图。这两项修正不改变推导。最终主稿 21,556 bytes，Git blob a47a6371f109c67a4e20d37ed7e4e600166f5905，SHA256 284f5abd20c4bb65c0e72d0d5fbd64f5869bfdc54059aa4cfdcc4f7a05ca6f38。

批准的新增结论是：任意最大度不超过六的有限简单图、任意非零非负源、相同耦合满足 \(0<t=\tanh\beta\le13/50\) 时，低诱导分支比例完整分量的大小指数矩由 \(C\|w\|_2^2/V_H\) 控制。实际临界原 Gaussian 源下，这给接受对数相互作用的 \(O(N^{-1})\) 可剔除部分，覆盖全部实尺度及规定的外盒顺序。没有批准原严格四阶缺陷、全场极限或共形性。

## 1. 已阅读的来源与认证范围

全文阅读本批 [accepted-interaction-response.md](accepted-interaction-response.md) 及 [来源记录](../input/accepted-interaction-source.json)。既有 PR 的有限分量与接受恒等式按第十批已独审接口复用；本次重新核算其中 AI 采用的公式，不声称再次认证 PR 以外的全部旧证明链。

在固定提交 41f8ddf40f30c53f0d0038459e74b143c112a009 下，全文阅读 3.3.1 同行以下四份文档并对照其已记录 blob：

| 文档 | Git blob | 本次采用范围 |
| --- | --- | --- |
| induced-path-likelihood-budget.md | 67f769c0e42446e0d7588eb2cda35a109cc77cef | IP11–IP15 的严格临界耦合证书；其余仅用于核对量词与归属 |
| review-induced-path-likelihood-budget.md | 5554d3cb3e88f5d0a7934b8f49a2440b49dfca12 | 归一化、解析尾及先前独立精确算术的审查记录 |
| low-branching-support-budget.md | 8450dac03f86b39b0cc15fcb72c76109187a8665 | 完整 LB1–LB27；重建 LB5–LB6，核对分支类别归属与无限 majorant 的失败范围 |
| review-low-branching-support-budget.md | 6906014d0c88afa40a6e1c670bdbaa9ecea71487 | 完整读取；未将其 plane 源或选定尺度结论变为本稿前提 |

主稿作者另外阅读全文的 LM、contact-count 及其来源，阅读记录由作者负责；root 本次不把这些文档记作另一次完整独审。下面重新构造的有限活动量证明不依赖那些文档的完整结论。

一级来源直接读取：

- [Fröhlich–Simon–Spencer 原论文](https://math.caltech.edu/SimonPapers/65.pdf)，Section 2 Hamiltonian、Theorem 3.1 的 (3.1)–(3.3)，及其 Ising 非零场说明。原文本每条无序边只计一次；质量界中的系数为 \(1/(2\beta)\)。本次截图接口未提供可独立使用的图像证据，归一化以可读取原文及该定理推导核对。
- [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2)，模型与自由极限定义、(1.6) 的红外实空间上界和 (1.7) 的临界 Simon 下界。仅采用 \(c(1+|z|)^{-2}\le G(z)\le C(1+|z|)^{-1}\) 这两个三维不等式，不假定指数 \(\eta\) 存在。

## 2. 原根、partner 与实际接受量

令 \(F_x=\sum_aw_aG_H(x,a)\)、\(V=\sum_xw_xF_x\)。源平均根概率为 \(\nu(x)=w_xF_x/V\)。对每一个给定 partner \(a\)，switching 一目标公式是
\[
G_H(x,a)\,\mathbb P^{xa,\varnothing}(x\leftrightarrow z)
=G_H(x,z)G_H(z,a).
\]
对原 partner 权重求和得 AI3。重复标记 \(a=x\) 给真空双 current 根连通概率 \(G_H(x,z)^2\)；此通道未丢弃，空奇偶源也没有被当作不存在的根。

给定第一分量 \(K\) 后，实际接受实验的第二根接受因子为 \(F_y^D/F_y\)，其中 \(D=H\setminus K\)。它与
\[
Q_D^y(u\in L)=G_D(y,u)F_u^D/F_y^D
\]
相乘，恰得到 AI4 的被积式。已删根和零势通道总贡献为零，没有隐含零除法。删域两点单调性给占据上界，无需 current support 的 FKG。对原 \(\nu\otimes\nu\) 求和，两个占据势分别成为 \(F_z^2/V\) 与 \(F_u^2/V\)，证明 AI5。它不推断完整分量独立或总变差趋零。

## 3. 相互作用上下界和直接平均的失败

对不交 \(K,L\)，
\[
W=\frac{Z_HZ_{H\setminus(K\cup L)}}
        {Z_{H\setminus K}Z_{H\setminus L}}.
\]
把 \(K\) 从原图分离的 Boltzmann 因子至多 \(e^{\beta b_H(K)}\)。在 \(H\setminus L\) 的真空配分函数保留 \(K\) 与余图之间零 current 的正子级数，得到相反方向的乘积下界。相除即 \(\log W\le\beta b_H(K)\)，对称交换得最小值。

下界的 KL 直接边贡献是 \(\int_0^\beta\tanh s\,ds=\log\cosh\beta\)，其余矩形混合项由 GKS 非负。AI6 的两端方向正确，且 \(\log W\le6\beta\min(|K|,|L|)\) 对最大度六成立。

AI7 放宽外部邻点条件得到正确定核。逐项应用 AI4 确实在实际接受次概率中控制 J，没有漏掉 \(W^2\)。红外包络给 \(F_N(z)\le CN^3/(N+|z|)\)，而
\[
\sum_u (N+|u|)^{-2}(1+|z-u|)^{-2}
\le C(N+|z|)^{-1}
\]
由近原点、近 \(z\) 与余下三块求和得到。最后剩下 \(\sum_{|z|\le R}(N+|z|)^{-3}\)，为 \(O(1+\log(R/N))\)。AI10 正确显示该包络没有产生小量；增长的上界不说明实际 J 发散。

## 4. 活动量及边界度数的重新计算

固定连通诱导图 \(H[K]\)，写 \(n=|K|\)、\(\ell=n-1\)、\(m=\ell+g\)。有 \(M\) 个带标签边单位的连通总 current 的 incidence matrix 秩为 \(n-1\)。实现规定第一 current 奇偶源的着色数为 \(2^{M-n+1}\)，合并阶乘后产生 AI14 的 \(2^{-\ell}\)。单点和重复端点也包括在内。

对正连通支撑的 spanning tree 求和只会过计数。固定 \(g\) 条非树边 current 后，树上奇偶解唯一。树边正偶权 \(\cosh(2\beta)-1\) 小于奇权 \(\sinh(2\beta)\)，故上界为
\[
2^{-\ell}\tau(H[K])e^{2\beta g}\sinh(2\beta)^\ell.
\]
这就是 AI15，没有假设实际支撑本身是树。

内部和跨边分别保留任意偶 current 给 AI16。跨边数必须是
\[
b=\sum_{v\in K}d_H(v)-2m;
\]
边界点不能换成度六。独立化简为
\[
\begin{aligned}
&(\sinh\beta\cosh\beta)^\ell
e^{2\beta g}\cosh(\beta)^{-2(m+b)}\\
&\quad=(1-t^2)^2(1-t)^{-2g}
t^{n-1}\prod_{v\in K}(1-t^2)^{d_H(v)-2}.
\end{aligned}
\]
AI17 的指数正确。孤立点 \(d=0,n=1\) 的因子恰相消；\(d=1,2\) 的图边界也未遗漏。

AI18 把每条占据边的同奇偶权记作 \(\sinh^2\beta\)，异奇偶权记作 \(\sinh\beta\cosh\beta\)。给定异或边集，连通支撑的偶子图空间大小为 \(2^{g_A}\)。这与 AI14 是两种独立的有限表达。

## 5. 生成函数、循环损失与源求和

非根顶点单子女方向的总系数满足
\[
(d-1)t(1-t^2)^{d-2}\le
5q(1-q^2)^4=:\lambda<1,\qquad q=13/50.
\]
先在 \(d=1,\ldots,6\) 取最大，再用 \(t\le q<1/3\) 的单调性，均正确。\(a(v)\le A=(1-q^2)^{-2}\) 也覆盖 \(d=0\)。

深度递归分别处理零子女、单子女、多子女；子女使用不同邻点槽位，放宽远处重复只增加正生成和。正文的常数给
\[
T^{(m+1)}
\le uA+u\lambda B_*+uA\zeta(1+qB_*)^5
=u\lambda B_*+\tfrac54uA\le B_*.
\]
最后由 \((1-u\lambda)B_*\ge3A\) 成立。根允许六个槽位，另付有限 \(C_{\rm root}\)。抽象非单射树没有被解释成真实 current 概率。

诱导图度和给 \(g\le2B+1\)，含纯圈 \(B=0,g=1\)；spanning-tree 数至多 \(\binom{n-1+g}{g}\)。二项式生成式给 AI27。每个带根顶点集内选一棵确定树，删边不增加无根分支数，有至少两个子女的点至多 \(B+1\)。因 \(\zeta<1\)，这给 AI28 正确的下界方向。单射带根树确定原顶点集，故不同 K 不产生额外不可控重数。

源和用 \((\sum_{z\in K}w_z)^2\le n\sum_{z\in K}w_z^2\)，再以该 z 为根应用 AI24。总指数为
\[
\alpha+\alpha-8\alpha+
\varepsilon[\log(1/\zeta)+2\log D]\le-5\alpha.
\]
余下 \(n e^{-5\alpha n}\) 有界。AI29 完成有限图一致定理，不需要分量远离外盒边界，也没有交换无穷图极限与无界大小支撑族。

路径旁式 AI30 亦单独核算：非初始链段行和至多 \(\lambda\)，首步和端点仅给固定权常数。根在长度 \(\ell\) 路径中的位置给 \(\ell+1\)，源 Cauchy–Schwarz 再给 \(\ell+1\)，得到 \((\ell+1)^2\lambda^\ell\)，不需要平移对称。

## 6. 原 Gaussian 接受量、两步律和极限次序

源平均第一接受边缘恰为
\[
\mu^{\rm av}(dK)=Q_H(dK)V_{H\setminus K}/V_H\le Q_H(dK).
\]
第二边缘相同。至少一个分量低分支时，AI6 的最小大小由该分量大小控制。AI29 指数矩直接给 AI32 的 J 界；P 的界只用原 Q 两边缘和并集界。

对 \(\rho\le D_\rho\nu\otimes\nu\)，比较在根抽样前进行，其余条件核和原 partner 保留。实际顺序删除概率满足 \(\mu=(V_D/V)\mathsf P_2\)，差质量为原 \(\delta_H\)，故 AI34 额外的 \(\delta_H\) 必须保留。

原 Gaussian 源分子为 \(O(N^3)\)。分母按差变量重排，仅取 \(|z|_\infty,|x|_\infty\le\lfloor N\rfloor\)，权重乘积有统一正下界，得到 \(V_N\ge cN^3\chi_{\lfloor N\rfloor}\)。临界 Simon 下界按三维壳层求和给 \(\chi_L\ge cL\)，故 AI35 是全部实 \(N\ge1\) 的 \(e_N\le C/N\)。无需指数存在、选定尺度或 Riesz 核。

每个有限 \(H_M,w_{N,S}\) 已有一致定理。先 \(M\to\infty\)、再 \(S\to\infty\) 时，右侧仅通过实际二阶矩收敛；左侧 J 保留上极限。热根 PR27 比较在固定 N 的充分后尾应用，得到 AI36；没有定义无限簇配分函数商或假定 J 全极限存在。

AI37 的差非负且有同一误差预算。接入 \(r\ge[h-2J]_+\) 得 AI38–AI39。固定热参数且 \(b_N(t)\) 有既定正下界时，误差为 \(O(N^{-1})\)。高分支括号仍需真正的模型估计。

## 7. 临界常数与有限检查的边界

无序单位边 convention 下，FSS 给 \(\beta_c\le I(3)/2=W/6\)。IP 解析尾重新核算为
\[
\sum_{n>N}p_{2n}\le\frac{(3\pi)^{3/2}}{16\sqrt N}.
\]
有限返回步整数公式由三坐标正负步计数与 Vandermonde 恒等式推出。IP 主稿及独审记录 \(N=1024\) 精确求和小于 \(751/500\)，加有理尾 \(1023/17920\) 小于 \(39/25\)，故 \(\beta_c<13/50\)。本次采用已独立核对的有限算术证书，没有声称再次运行该 1024 阶计算。

全文阅读本批精确脚本及报告。六顶点七边、\(e^\beta=5/4\) 下，占据/奇偶边枚举与偶子图 activity 公式分别核对 161 个 activity 等式、33 个分量界、216 个相互作用界及 1296 个接受占据等式，另核对归一化与接受边缘。Fraction 比较承担有限代数；展示的 \(\alpha,\varepsilon\) 小数仅作量级说明，严格生成函数使用符号定义和有理 \(\lambda<1\)。

有限计算不认证临界极限，也不替代树生成和、外盒次序和一级输入的证明。迁移到本 unit 的 check 目录时保留原脚本字节；其输出按脚本自身同目录路径生成，故可直接复现。

## 8. 不批准的扩张与接续判断

以下推断没有得到批准：

1. 由低分支族质量小，推断全部接受 J 小；
2. 去掉接受因子后，第二步删域分量仍有相同 \(O(N^{-1})\) 控制；
3. 把允许重复和任意侧枝的抽象树 majorant 发散当作实际诱导树矩发散；
4. 把原 Gaussian 源换成选定分离源、plane 源、IIC 或四 current 增强事件；
5. 没有估计高分支括号，直接从 AI39 形式得到严格正四阶幅度。

路线调整是停止依靠枚举更多低分支薄分量寻找主要非 Gaussian 质量。AI29 与 AI35 表明该部分在原 Q 中本来就是 \(O(N^{-1})\)。接续应保留两个分支比例均有固定正下界的真实完整分量，并估计实际接受权中的相交收益与配分函数成本。原题全部目标仍未解决。
