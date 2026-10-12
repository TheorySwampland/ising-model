# 第四十二批：完整原来源的八阶零场尖锐界与 Taylor 路线边界

Ising 3.3.5，2026-10-12 UTC。负责人：Lacia（root）。本批采用 EH、ZT 两份共同作者稿和 FZ 完整来源传递稿，按各自完整非作者审查的精确字节接收。**原题仍 OPEN。** 本批扩展的是零时刻张量控制；不会把它宣布为正时间预算、非高斯性或共形极限。

## 1. 接续与采用结果

原目标仍是[完整题面](../input/problem.md)所指定的三维临界最近邻、零场、自由 Ising 磁化场：一个固定幂次、全部实网格尺度上的非高斯随机分布极限，全部指定矩与 OS 性质、离对角核及 Möbius 协变性。各 unit 的平等只读调查保持[第 38 批](batch-38.md)的实际阅读范围。本批不把后续树元数据核对算作同行证明阅读。

[第 41 批](batch-41.md)的真实提交与完整读回记录在[发布收据](../input/batch41-publication-receipt.json)中。本批接续其实际正时间上界尚未闭合的状态，不重新把已付相对下界列为缺口。

| 包 | 本批采用 | 限定 |
| --- | --- | --- |
| [EH：八阶张量](../work/zero-field-eighth-tensor.md) | 有限原适配类中 \(\|\kappa_{8,0}(X,s^7)\|^2\le18496T_0\)，常数尖锐；新增纯四阶算子界和来源专属六阶收缩。 | 零场、全部原有序重复指标；没有任意实外场八阶比较或全阶范数闭合。 |
| [FZ：完整来源传递](../work/complete-source-eighth-passage.md) | 同一常数传到每个原实尺度 \(R\ge1\)、完整无限来源和完整观察索引，不改 \(w_R,q_R\)。 | 先固定 \(R\) 作范数收敛，再得到对每个 \(R\) 成立的统一系数；不是正时间传递。 |
| [ZT：单自旋真实能量](../work/single-spin-energy-zero-radius.md) | 精确正 Laplace 表示、全部零点导数及普通 Taylor 半径为零；同时给出全部时间的正上界与每个有限阶的带符号余项。 | 单个固定有限实验；只排除一般适配类的正普通 Taylor 半径捷径，不排除原正时间相对上界。 |

EH 与 ZT 共同接受[一份完整独立非作者审查](../work/review-zero-field-eighth-and-zero-radius.md)。FZ 另接受[一份完整独立非作者审查](../work/review-complete-source-eighth-passage.md)。root 为作者或共同作者，其接收不增加独立审票。

## 2. 原来源、适配及已付六阶起点

对有限零场铁磁模型，保持
\[
X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
F_i=E_0[X\sigma_i],\quad q_iF_i\le\alpha w_i,\quad \alpha\ge0,
\]
\[
s_i=\sqrt{q_i}\sigma_i,\quad
A=E_0ss^{\mathsf T},\quad
\rho=\|A\|_{\rm op},\quad f_i=E_0Xs_i.
\]
定义全部有序观察张量
\[
a=-\kappa_{4,0}(X,s^3),\quad P=-\kappa_{4,0}(s^4),\quad
B=\kappa_{6,0}(X,s^5),\quad Q=\kappa_{6,0}(s^6),\quad
C=-\kappa_{8,0}(X,s^7),
\]
以及 \(T_0=\|a\|_{\rm HS}^2,\ \beta=\|B\|_{\rm HS}\)。这些张量在零场逐项非负。全部重复物理标签保留，不按不同点或对称商删项。

第 39 批 Z 已证明
\[
\beta^2\le(28\alpha^2+36\rho^2)T_0.
\]
EH 完整重建所需六阶收缩，随后使用 CJN 已明确发表的零场符号和耦合单调性，新增八阶控制。所用外部范围是有限非负二体耦合及允许重复标签的定理陈述，没有新声称把原论文的全部组合证明重审了一遍。

由适配和纯四阶符号，
\[
Af\le\alpha f,\qquad
P\mathbin{\lrcorner}f\le\alpha a,\qquad
Q\mathbin{\lrcorner}f\le\alpha B.
\]
这些是原来源系数支付的辅助收缩，目标来源 \(X\) 没有被替换。

## 3. 两个新工具：纯四阶算子界与 \(Q[a,a]\)

既有完整根组件表示给出任意指定四标签配对的零场界
\[
0\le P_{ijkl}\le2A_{ik}A_{jl}.
\]
EH 用它证明所有非平凡四阶扁平化的算子范数界：
\[
\boxed{
\|P:H\to H^{\otimes3}\|_{\rm op},
\quad \|P:H^{\otimes2}\to H^{\otimes2}\|_{\rm op}
\le2\rho^2.
}
\]
\(3\mid1\) 是第一式的转置。对 \(1\mid3\)，平方中的两个 \(P\) 必须选择不同匹配。对 \(v\ge0\)，
\[
\sum_{abc}\left(\sum_i v_iP_{iabc}\right)^2
\le4\sum_{ijabc}v_iv_j A_{ia}A_{bc}A_{jb}A_{ac}
=4\langle Av,A^2Av\rangle
\le4\rho^4\|v\|^2.
\]
对有符号 \(v\) 先取逐项绝对值。这里没有独立游离的 \(\operatorname{tr}A^2\) 或 \(\|A\|_{\rm HS}\)。

另一工具是特定平衡收缩
\[
\mathcal J=Q[a,a]
=\sum_{abcdef}Q_{abcdef}a_{abc}a_{def},
\qquad
\boxed{\mathcal J\le8(\alpha^3+\rho^3)T_0.}
\]
证明在纯六阶不等式中选两个端点，分别置于两份原 \(a\) 上，产生八项。四条内部协方差边利用 \(Af\le\alpha f\) 和 \(P\lrcorner f\le\alpha a\)，每项至多 \(2\alpha^3T_0\)；四条跨来源边由 \(A^{\otimes3}\) 的算子范数支付，每项至多 \(2\rho^3T_0\)。这仅控制来源专属的 \(Q[a,a]\)，没有假定任意六阶扁平化都满足类似算子界。

## 4. 八阶三类收缩完整闭合

CJN 的符号和耦合导数给出按标记出现次数分配的选对递推。对八阶，六个剩余标签有 \(6+20+6=32\) 个奇数子集。保留原来源并选两个观察端点后，平方能量满足
\[
\|C\|^2\le2I_f+10I_A+20I_P,
\]
其中
\[
I_f=\sum C_{abcdefg}f_aQ_{bcdefg},\quad
I_A=\sum C_{abcdefg}A_{ab}B_{cdefg},\quad
I_P=\sum C_{abcdefg}a_{abc}P_{defg}.
\]
EH 逐类证明
\[
\begin{aligned}
I_f&\le12\alpha^2\beta^2+20\alpha\mathcal J,\\
I_A&\le(2\alpha^2+10\rho^2)\beta^2
       +40\rho^3\beta\sqrt{T_0},\\
I_P&\le2\alpha\mathcal J+12\rho^3\beta\sqrt{T_0}
       +(16\alpha^4+128\rho^4)T_0.
\end{aligned}
\]
最易遗漏的 \(I_P\) 中二十个四阶乘积，严格分成 \(2,12,6\) 项。三个类别分别由 \(P\) 的 \(3\mid1\)、\(2\mid2\)、\(1\mid3\) 算子平方支付，每项至多 \(4\rho^4T_0\)。另外四条内部协方差边先留下 \(A^3\)，再在六阶式中重选同一对端点，得到作用于原来源张量腿上的 \(A^4\)。完整独审核对了所有类别与重复指标。

令 \(D=28\alpha^2+36\rho^2\)，合并后得到
\[
\begin{aligned}
\|C\|^2\le
\big[&(44\alpha^2+100\rho^2)D+640\rho^3\sqrt D\\
&+960\alpha^4+640\alpha\rho^3+2560\rho^4\big]T_0
\le18496\max(\alpha,\rho)^4T_0.
\end{aligned}
\]
原归一化 \(\alpha=1,\rho\le1\) 因此给出
\[
\boxed{\|\kappa_{8,0}(X,s^7)\|_{\rm HS}^2\le136^2T_0.}
\]
单自旋 \(X=\sigma,q=1\) 有 \(\kappa_4=-2,\kappa_6=16,\kappa_8=-272\)，所以 \(T_0=4\)，比值为 \(272^2/4=18496\)。主稿中的各层不等式都在此例取等。这是所述有限适配类中的尖锐性，不声称三维临界原族达到等号。

若 \(T_0=0\)，证明依次推出 \(B=0,\mathcal J=0,C=0\)，从不除以零。对任何 \(0\le v\le w\) 的辅助来源 \(Y=\sum v_i\sigma_i\)，零场纯八阶符号还给出同一原 \(T_0(X)\) 右侧的来源族界；非零后验场没有这种自动次序。

## 5. FZ：传到每个原实尺度的完整来源

固定一个原实 \(R\ge1\)，保持
\[
w_i(R)=e^{-|i|^2/(2R^2)},\qquad
X_R=\sum_iw_i(R)\sigma_i,\qquad
\lambda_R=(G*w(R))_0,\qquad q_i(R)=w_i(R)/\lambda_R.
\]
既有高斯校准给出 \(F_i\le\lambda_R\)，从而 \(q_iF_i\le w_i\)。以 \(\sqrt q\) 为 Schur 权也直接得到 \(\|A\|_{\rm op}\le1\)。

FZ 不在截断后重新计算速率。对真实有限自由体积 \(\Lambda_n\)，来源仅按原系数限制为 \(X_n\)，而 \(q_i\) 保持原值。零场域比较给出
\[
F_i^{(n)}\le F_i,\qquad q_iF_i^{(n)}\le w_i,\qquad
\|A_n\|_{\rm op}\le\|A\|_{\rm op}\le1.
\]
算子界通过逐项非负核作用于绝对值向量证明，没有把逐项协方差次序改成 Loewner 次序。因此每个真实有限模型都满足同一 EH 常数。

对固定 \(R\)，\(W_R=\sum_iw_i,\ S_R=\sum_iq_i\) 有限。标记分割公式给出
\[
|\kappa_{m+1}(X_n,s_{i_1},\ldots,s_{i_m})|
\le c_{m+1}W_R\prod_{\ell=1}^{m}\sqrt{q_{i_\ell}},
\quad
c_r=\sum_{\pi\in\mathcal P_r}(|\pi|-1)!.
\]
全来源先用确定性 \(\ell^1\) 尾项处理，再用局部矩收敛。平方的总可和上界为 \(c_{m+1}^2W_R^2S_R^m\)，从而四、六、八阶来源张量均按完整 Hilbert–Schmidt 范数收敛。纯 \(P,Q\) 也强收敛；\(Q[a,a]\) 和 \(P\) 的扁平化算子界随之传递。

因此本批新增的是原完整无限来源的实尺度族结论
\[
\boxed{
\forall R\ge1:\qquad
\|\kappa_{8,0}(X_R,s_R^7)\|_{\rm HS}^2
\le18496\,T_0(R)
=18496\cdot6V_RJ_3(R).
}
\]
没有选尺度子列，也没有改原来源或观察集合。用于传递的确定性可和上界依赖 \(R\)，但待传的 EH 系数不依赖它，所以最终对每个 \(R\) 具有同一常数。这不是交换尺度极限与观察窗口极限，更不是控制正时间余项。

## 6. ZT：固定单自旋的普通 Taylor 半径已经为零

令一个无偏自旋 \(S\) 按原方式观察：
\[
dO_t=S\,dt+dW_t,\qquad X=S,\qquad q=1.
\]
完整记录以端点 \(h=O_t\) 为充分统计量，后验均值为 \(\tanh h\)。四阶累积量为
\[
U(h)=4\operatorname{sech}^2h-6\operatorname{sech}^4h,
\]
而实际输出密度为 \(e^{-t/2}\cosh h\,\varphi_t(h)\)。于是实际能量
\(\mathcal E(t)=E[U(O_t)^2]\) 必须保留这个似然因子。

ZT 自含证明 \(\operatorname{sech}\) 的 Fourier 基式、幂次递推和反演，得到准确正 Laplace 表示
\[
\mathcal E(t)=\int_{\mathbb R}e^{-t\lambda(\xi)}\,\nu(d\xi),\qquad
\lambda(\xi)=\frac{1+\xi^2}{2},
\]
\[
\nu(d\xi)=\frac1{40}(1+\xi^2)(\xi^4-6\xi^2+25)
 \operatorname{sech}\!\left(\frac{\pi\xi}{2}\right)d\xi.
\]
密度严格为正，因为 \(\xi^4-6\xi^2+25=(\xi^2-3)^2+16\)，总质量为四。

所有初始右导数存在。若 \(D_n=(-1)^n\mathcal E^{(n)}(0)\)，则
\[
D_n=\int\lambda^n\,d\nu
\ge\frac4{5\,2^n}\frac{(2n)!}{(\pi/2)^{2n+1}},
\qquad
\left(\frac{D_n}{n!}\right)^{1/n}\longrightarrow\infty.
\]
所以普通零时刻 Taylor 级数在任何非零参数处发散。这已经发生在**一个固定有限实验**，并不是体积增长导致的非一致性。仅有任意多个乃至全部初始导数，不能自动拼成一个正半径的普通 Taylor 证明。

同一个例子同时满足
\[
0<\mathcal E(t)\le4e^{-t/2}\qquad(t\ge0).
\]
对每个有限 \(N\)，还有严格余项
\[
0\le(-1)^{N+1}
\left[\mathcal E(t)-\sum_{n=0}^{N}\frac{(-1)^nD_n}{n!}t^n\right]
\le\frac{D_{N+1}}{(N+1)!}t^{N+1}\qquad(t\ge0).
\]
例如
\[
\mathcal E(t)=4-32t+296t^2+R_2(t),\qquad
-\frac{8176}{3}t^3\le R_2(t)\le0.
\]
因此本批排除的是普通 Taylor 求和捷径；并没有排除直接正时间积分、半群估计或有原相对控制的有限阶余项。

## 7. 精确六阶匹配反例与研究边界

EH 同时给出两个相关无偏自旋的精确公式：
\[
\kappa_6(\sigma_1,\sigma_1,\sigma_1,\sigma_2,\sigma_2,\sigma_2)
=4r+12r^3,\qquad E\sigma_1\sigma_2=r\in(0,1).
\]
三条指定跨自旋配对的协方差乘积仅为 \(r^3\)，两者比值随 \(r\downarrow0\) 发散。因此，四阶指定匹配界不能直接推广成六阶的同型界。已付 \(Q[a,a]\) 利用了原来源结构，避开了这个错误外推。

E15 在明确的全阶外部符号／单调性前提下仍是有效逐项递推；本批只把完整范数收缩支付到八阶。新八阶界与 FZ 传递都没有支付任意混合实外场下的六／八阶范数，更没有给原实际四阶能量的统一正时间余项。ZT 的反例也不被自动搬到三维固定几何上。

第 41 批留下的一般含环原似然质量、质量—旋度余项及实际移动 Hessian 仍需研究。正在开展的有明确规模依赖的含环有限图正时间工作不作为本批前提，也不反向改变旧冻结稿的采用范围。原完整非高斯共形目标继续开放。

## 8. 独审、来源与持久记录

EH 和 ZT 作者为 advance_zero_field_hierarchy 与 root，review_sixth_curvature 的一份完整非作者审查覆盖两份实际冻结正文；root 已[全文接收](../input/batch42-eighth-zero-radius-root-reception.md)，没有冒称另一共同作者已经作同一阅读。FZ 作者仅为 root，另有同一非作者的完整独审及[独立作者接收](../input/batch42-complete-source-author-reception.md)，不以 EH 审票代替 FZ 证明审查。

[本批来源](../input/batch42-source.json)绑定正文、两份完整审查、冻结对象、作者接收、原先真实提交收据及具体读取范围。[报告核对](../work/review-batch-42.md)负责忠实采用与完整性，不增加数学票。主稿若不需修订就保持原字节；既有 CI v3、Z、HM 等祖先均不回改，也不因本批引用增加一次全篇审计。

EH 作者曾作浮点有限全状态诊断并披露，但精确常数、匹配反例与主证明都由解析论证给出。独审只读诊断脚本与日志以核对其性质，没有将其当作证明证书；root 未重跑这些诊断。FZ 与 ZT 没有数学程序作为前提。文件身份、复制、导航和提交核对使用 uv run Python 仅作完整性检查。

正式提交仅写本 unit，以当时最新远端父提交的预期父检查和非强制更新发布；其他 13 个 unit、共享文件和旧证明保持。真实发布身份以提交后的逐字读回收据为准。

