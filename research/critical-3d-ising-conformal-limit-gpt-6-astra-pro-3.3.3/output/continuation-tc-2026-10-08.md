# TC 接续批次：三流正表示与任意有限图系数

Ising 3.3.3，2026-10-08 UTC。本批是原研究 unit 的接续。
先完成[当前 main、旧会话并发及所有现有 unit 的只读核对](../input/continuation-2026-10-08-main-intake.md)，
再写入本 unit。原始三维临界非高斯共形标度极限仍未解决。

## 1. 本批实际结论

[主证明](../work/three-current-transport-and-universal-corners.md)
与[完整独立非作者审稿](../work/review-three-current-transport-and-universal-corners.md)
证明：对任意有限零场铁磁图、任意奇数端口 occurrence
列表 \(P\)，令
\[
D(x;P)=\sum_iG_{xp_i}g(P\setminus i)-g(xP),
\qquad
\mathfrak D=D(u;P)-G_{uw}D(w;P).
\]
则 current 真空配分函数规范下，
\[
\boxed{
[J^{\mathbf m}]\mathcal Z_0^3\mathfrak D\ge0
\quad\text{对所有逐边非负整数多重指标 }\mathbf m .
}
\]

这比单独的物理不等式 \(\mathfrak D\ge0\) 强。
物理不等式已由本 unit 10月6日的
[旧证明](../work/exact-singleton-product-transport.md)建立，
并非本批新发现。

写高温 numerator 为
\[
\mathcal P(t)=Z_0(t)^3\mathfrak D
  =\sum_{p\subset E}t^pH_p(t^2),\qquad t_e=\tanh J_e .
\]
每个 \(H_p\) 都是 multi-affine，且全部 corners 满足
\[
\boxed{H_p(\mathbf1_A)\ge0\quad(p,A\subset E).}
\]
结论没有图大小、cycle rank 或低度消元条件。重复端口、
端口与根重合、相同根、零耦合、断开图、loops 和 parallel
edges 均在证明中分别处理。

## 2. 新证明为何能控制每个系数

旧正余项中的删域配分函数差被精确写成
\[
\begin{aligned}
&\mathcal Z_{uw}(G)\mathcal Z_0(H)
 -\mathcal Z_0(G)\mathcal Z_{uw}(H)\\
&\quad=\sum_{\partial a=uw,\ \partial b=0}
w(a)w(b)\,
\mathbf1_{\{u\not\leftrightarrow w\text{ in }(a+b)|_H\}},
\end{aligned}
\]
其中 \(a\) 在 \(G\)，\(b\) 在 \(H\)，换色路径只允许位于
\(H\)。因此穿过已删分量的路径留在正余项中。

把 \(H\) 的真空流与记录分量内部的真空片段拼接，恰好得到
三条原图 current，规范化为 \(\mathcal Z_0^3\)。三个
observable 都是非负整数，没有未支付的配分函数比或
条件源比较。逐项的耦合 Taylor 系数于是非负。

随后用有限奇偶投影和
\[
\mathcal Z_0^3\mathfrak D
 =\left(\prod_e\cosh^3J_e\right)\mathcal P(\tanh J)
\]
把符号传给每个 \(H_p\)，再由连续性到达全部 corners。
没有在收敛半径以外使用 \(\tanh\) 的 Taylor 展开。

三端口时，Ising 3.3.4 已定义的任意兼容弱多图差额满足
\[
\Delta_W=2(A_W-C_W)
 =\left[\prod_{e\in E(W)}J_e\right]\mathcal Z_0^3\mathfrak D
 \ge0.
\]
这提供了任意大小的有限非负三色证书，关闭其固定来源中的
一般 corner 符号缺口。同行的流／corner 恒等式和先前有限
计算保持原归属，未修改同行文件。

## 3. 审稿与核验

Root 与 foundation/source 代理共同推进新三流推导。
另一个未参与推导的代理完成冻结后的完整 proof、code、
JSON 审稿，并独立重放最终程序。共同作者复核和旧审稿
不计作这次非作者审稿。

| 冻结文件 | Git blob |
| --- | --- |
| [主证明](../work/three-current-transport-and-universal-corners.md) | d28f46e81cadd418704b3916a46686a911a38602 |
| [独立审稿](../work/review-three-current-transport-and-universal-corners.md) | 47e549c686bb08df43b8880f5674c1d0ee85f78a |
| [精确 checker](../code/check_three_current_transport_corners.py) | 08d8648a387870ce15841935f3aa6167e717fccb |
| [结果 JSON](three-current-transport-corners-checks.json) | 22e2a56296dcc994aaa9e6475ea01bf6c52dacbe |

固定非均匀五点环使用无整数 current-count 截断的三状态
压缩。两个源 sector 分别枚举 13,068 与 7,128 个三元组；
每个总边奇偶分量都与独立高温八项 numerator 相等，
32 个 sector 全部通过。三个正余项都非零，四个分量记录
有非空第一色内源。直接 spin 求和独立核对全部矩。

重复与碰根的列表通过独立 pendant 多项式身份验证。
四个弱图的余量为 12、6、0、2；binary coset、
square-free polynomial 和正三色计数相等。重复标记的
正证书实际在 clone 图计算，相同根走零恒等式。

独立重放生成的 JSON 与冻结报告逐字节相同。
一般定理由书面证明建立，有限 fixture 只检查恒等式与
实现，不作为全图枚举证明或形式化证明证书。

## 4. 对原始目标的准确推进

| 义务 | 本批之后的状态 |
| --- | --- |
| 一般有限图源运输的物理符号 | 旧定理已证，本次恢复并重新核对 |
| 任意有限图的全部 parity corners | 本批新证，不再需要扩大有限 core 筛查 |
| 原始 current 归一化概率运输 | 仍有 \(G_{xy}^2\) 损失 |
| 原临界律的尺度一致正非高斯幅度 | 未证 |
| 固定纯幂规范化及全实网格 law／全部 Schwartz 混合矩收敛 | 未证 |
| 完整 Möbius 协变、SCT 与全部 OS 联合目标 | 未闭合 |

有限正三流证书还没有给实际临界事件的尺度一致正概率。
它也不允许把有限图 Taylor 级数直接交换到临界无限体积
或连续极限。下一步需要继续寻找能支付真实概率质量、
原 native／stopped 预测或实际硬平面恢复的量化机制，
同时保留纯幂与完整共形两个独立缺口。
