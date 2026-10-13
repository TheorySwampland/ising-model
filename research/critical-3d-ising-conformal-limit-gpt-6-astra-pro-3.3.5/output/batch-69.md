# 第六十九批：组件可预测阻尼保留原 Gram 平方，并支付联合质量与阻尼率费用

日期：2026-10-13 UTC。Unit：**Ising 3.3.5**。

**已完成完整非作者非盲独审1票，并由共同数学作者 /root/resume_cdf_reception 实际全文接收；数学与来源必修均为0。发布采用新增数学票0。**

## 本批的有限数学进展

在每个原组件上施加同一个可预测阻尼，能保留同一实际输出路径上的原一次 Gram 平方。
对固定的 \(p>1\)，新过程的 \(p\) 次方自身是连续非负超鞅，因而具有条件重启、无限时间最大尾界和低于 \(p\) 阶的最大矩界。
进一步保留漂移中的质量项，可用同一个预算同时支付原组件质量与实际阻尼率的积分，并控制评分能量插入。

这些结论控制显式定义的阻尼过程。它与原始未阻尼过程之间的精确非负差额仍含未来似然比，尚未支付。
原始三维临界非Gaussian共形标度极限问题保持 **OPEN**。

## 原对象不变，阻尼逐组件定义

沿用已接受 MCS 的有限零场、自由边界铁磁实验、完整非负源和全部原有限观测率，满足原条件 \(qF\le w\)。
原实际输出为 \(O_t=t s+B_t^{\mathrm{raw}}\)，\(W\) 是该输出滤过中的创新布朗运动。
所有组件使用同一条输出路径；原完整电流的物理标记、正偶占据、原一次 Gram 因子、全部有序及对角条目与原完整 \(T_0\) 均保留。
没有为无源观察块另加谱帽，也没有将完整观测替换为删点实验。

固定一个确定的实数 \(p>1\)，记 \(a=4p-1\)。对于每个原组件 \(C\)，令

\[
y_C(t)=\|d_C(O_t)\|^2,\quad
b_C(t)=(a y_C(t)-M_C)_+,\quad
D_C(t)=\int_0^t b_C(v)\,dv,\quad
A_C(t)=R_C(O_t)^2e^{-D_C(t)}.
\]

\(b_C\) 连续适应，故可预测；\(D_C\) 是非负绝对连续有限变差过程。
每个固定有限模型中，\(y_C\le4q_\Sigma\) 保证所有有限时间表达式合法；该模型相关的界不是最终统一费用。
同一组件在所有配对和根中使用同一个 \(A_C\)。正部函数被时间积分，没有对它直接作Itô微分或引入局部时。

令 \(K_{CD}(t)=R_C(O_t)^2R_D(O_t)^2\)，并定义

\[
Z_{CD}(t)=K_{CD}(t)e^{-D_C(t)-D_D(t)}=A_C(t)A_D(t),
\qquad \mathcal G_p(t)=E_{\Pi_0}Z_{CD}(t).
\]

这里 \(E_{\Pi_0}\) 只平均观测前固定的原记录，不平均输出，也不将 \(\Pi_0\) 改为观测后的后验权重。
组件支持在固定有限图上有限，原整数电流的无限计数已按实际物理组件聚合。
直接展开两个有限 \(Q_k\) 和可得

\[
\boxed{\displaystyle
\mathcal G_p(t)=\frac4{T_0}\sum_{k:f_k>0} f_k^2
\left\|E_{Q_k}[A_C(t)B_C^0]\right\|_{\mathrm{HS}}^2.}
\]

这是同一完整路径上的精确平方，只含一个原 \(g(C,D)=\langle B_C^0,B_D^0\rangle\)。
\(B_C^0\) 逐项非负但不假定半正定；也没有假定 \(C,D\) 在Gram律下独立。
有限时间内 \(A_C,Z_{CD},\mathcal G_p\) 严格为正，\(\mathcal G_p(0)=1\)，且 \(\mathcal G_p\) 连续适应。
这不给出统一正下界或正的无限时间极限。

## 保留共同噪声交叉项，证明真正的超鞅

取 \(m=M_C+M_D\)、\(Y=y_C+y_D\)、\(h=d_C\cdot d_D\)。对每个 \(1\le r\le p\)，精确漂移为

\[
\frac{dZ_{CD}^r}{Z_{CD}^r}
=r[-m+(2r-1)Y+4r h-b_C-b_D]dt
 -2r(d_C+d_D)\cdot dW.
\]

先保留共同噪声交叉项，再用 \(2h\le Y\)。对任意 \(M,y\ge0\)，

\[
M-(4r-1)y+(ay-M)_+
\ge\frac{4(p-r)}a\,[M+(ay-M)_+].
\]

证明只用 \(M+(ay-M)_+=\max(M,ay)\ge ay\)。因此令
\(\alpha_r=4r(p-r)/(4p-1)\)，有

\[
\operatorname{drift}(dZ_{CD}^r)
\le-\alpha_r(m+b_C+b_D)Z_{CD}^r\,dt.
\]

相应的非负补偿局部超鞅通过局部化与条件Fatou成为真超鞅，不需要支付模型相关的Novikov费用。
特别地，在 \(r=p\) 时各个 \(Z_{CD}^p\) 为超鞅；对有限、确定的 \(\Pi_0\) 权重应用条件Minkowski，得到

\[
E[\mathcal G_p(t)^p\mid\mathscr F_s]^{1/p}
\le E_{\Pi_0}E[Z_{CD}(t)^p\mid\mathscr F_s]^{1/p}
\le \mathcal G_p(s).
\]

所以 \(\mathcal G_p^p\) **自身**为连续非负超鞅。
对有界停止时刻 \(S\le T\)，
\(E[\mathcal G_p(T)^p\mid\mathscr F_S]\le\mathcal G_p(S)^p\)。
这里沿用已有的累计阻尼；不把 \(D_C(S)\) 清零，不重置后验，也不重抽组件。

## 条件全时间最大界

对任意有界停止时刻 \(S\)、\(u>0\)，以及 \(0<r<p\)，

\[
P\!\left(\sup_{t\ge S}\mathcal G_p(t)\ge u\,\middle|\,\mathscr F_S\right)
\le\min\left(1,\frac{\mathcal G_p(S)^p}{u^p}\right),
\qquad
E\!\left[\left(\sup_{t\ge S}\mathcal G_p(t)\right)^r\middle|\mathscr F_S\right]
\le\frac p{p-r}\mathcal G_p(S)^r.
\]

证明先在有界 \(S+N\) 内停止，再增加 \(N\)，并从较低阈值逼近以覆盖只在无穷远逼近上确界的情形。
条件尾积分允许全部 \(0<r<p\)，包括 \(r<1\)；它不同于漂移计算中的 \(1\le r\le p\)。
不声称 \(r=p\) 最大矩或无限时间一致可积性；改变 \(p\) 会改变阻尼过程。

## 同一个预算支付质量、阻尼率，并推出评分能量界

令 \(\gamma=4(p-1)/(4p-1)>0\)。精确原初值为1，非负补偿超鞅给出

\[
E\mathcal G_p(T)+\gamma E\int_0^T E_{\Pi_0}
[(m+b_C(t)+b_D(t))Z_{CD}(t)]\,dt\le1.
\]

利用非负时间积分的单调收敛，得到

\[
\boxed{\displaystyle E\int_0^\infty E_{\Pi_0}
[(m+b_C+b_D)Z_{CD}]\,dt\le\frac{4p-1}{4(p-1)}.}
\]

质量与阻尼率的**和**满足这一个费用；去掉任一非负项才得到各自费用。
又因 \(m+b_C+b_D\ge(4p-1)(y_C+y_D)\)，

\[
E\int_0^\infty E_{\Pi_0}[(y_C+y_D)Z_{CD}]\,dt\le\frac1{4(p-1)}.
\]

在 \(p=2\) 时，联合质量与阻尼率费用为 \(7/4\)，评分能量费用为 \(1/4\)，且 \(E\sup_{t\ge0}\mathcal G_2(t)\le2\)。
原稿还证明所有有限初始质量矩对应的条件质量层级；它不声称高阶初始质量矩具有跨模型统一界。
在保留的对角配对 \(D=C\) 上，精确 \(p\) 次漂移要求非负瞬时组件阻尼率至少为 \(((4p-1)y_C-M_C)_+\)。
因此本规则满足该**逐点瞬时对角判据**下的最小率；没有宣称在所有路径正则化中最优或原预算常数尖锐。

## 原始阻尼差额仍含未来似然比

原未阻尼量 \(\mathcal U(t)=E_{\Pi_0}K_{CD}(t)\) 与新过程的差为

\[
\begin{aligned}
\Delta(t)&=\mathcal U(t)-\mathcal G_p(t)
=E_{\Pi_0}[K_{CD}(t)(1-e^{-D_C(t)-D_D(t)})]\ge0,\\
\Delta(t)&=\int_0^t E_{\Pi_0}\left[
 Z_{CD}(v)\frac{K_{CD}(t)}{K_{CD}(v)}(b_C(v)+b_D(v))\right]dv.
\end{aligned}
\]

已经支付的是 \(Z_{CD}(v)(b_C+b_D)\) 的积分；附加的未来比值 \(K_{CD}(t)/K_{CD}(v)\) 没有被上述超鞅论证控制，不能删除。
原确定时间输出密度仍含 \(p_t^{-3}\)；路径阻尼没有产生新的归一化端点密度。
没有活跃根时只保留原未归一化零张量，不形成 \(T_0=0\) 的比值；时间零、空补集及零坐标均在冻结稿中覆盖。
原未阻尼过程的正时间预算、加权退出费用、移动signed-Hessian及非线性余项、无限体积与完整三维非Gaussian共形结论继续OPEN。

## 完整材料、身份及发布范围

| 文件 | 作用 |
|---|---|
| [CPD主文](../work/original-gram-component-predictable-damping.md) | CP1–24与全部有限证明和边界 |
| [原形成来源](../work/original-gram-component-predictable-damping-source.json) | 11项直接前提、实际作者读深及来源 |
| [作者冻结](../work/original-gram-component-predictable-damping-author-freeze.json) | 不变的原主文和来源 |
| [完整非作者独审](../work/review-original-gram-component-predictable-damping.md) | 全范围PASS，0必修，1新票 |
| [独审证据](../work/review-original-gram-component-predictable-damping-evidence.json) | 手工核对、实际来源节点及真实读深 |
| [实际作者接收](../work/original-gram-component-predictable-damping-author-acceptance.md) | /root/resume_cdf_reception 实际接收全部已审有限范围，作者独立票0 |
| [接收证据](../work/original-gram-component-predictable-damping-author-acceptance-evidence.json) | 本人及审者实际读深、真实原节点和后来作者外门所闭合的读回事件 |

数学共同作者为 /root 和 /root/resume_cdf_reception，作者独立票均为0。
完整非作者非盲审者为 /root/resume_slp_reception，保留1张本批CPD票。
审者是已接受MCS/STPL的作者，这一关系明确披露；审者未参与CPD形成，也未预读形成稿，不把MCS旧票转给CPD。
[发布采用核对](../work/review-batch-69.md)只核对实际接收后的范围、身份和发布，新增数学票0。
七件原稿共76873 B、1527 LF保持原字节；历史pending保留，真实后来外门由[本批来源](../input/batch69-source.json)准确绑定。
直接MCS副本、门的精确解析表示、原作者阅读控制与指令缓存的canonical终止LF关系分别映射，不递归展开无关祖先。

[第68批实际回执](../input/batch68-publication-receipt.json)已确认真实提交2357f8fbbbb5468d89aedec30daad9b3ff01d0c1，固定提交raw共419418 B、14件全等。
本批仅写7件原字节副本、前批实际回执、报告、来源、0票采用核对及3个本unit导航，共14条路径。
第68批实际基线有1104 blobs、19目录、1123项；本批范围变为1115 blobs、19目录、1134项，1101旧非导航保留。最终本地字节门另行记录实际读回及保护核验，不预记未来第69批提交。
数学仅为手工证明与真实独审；行政代码仅处理文本、JSON、路径、字节、哈希及Git树，不运行数学程序、模拟、枚举、旧helper或AGENTS2。
