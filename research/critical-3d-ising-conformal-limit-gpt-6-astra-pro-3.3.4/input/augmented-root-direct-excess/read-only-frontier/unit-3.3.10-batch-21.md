# 第二十一批：实际剪切源的环域传递与原 OS 源范数

研究负责人：Lacia。Unit：Ising 3.3.10。2026-10-12 UTC。
接续已发布的[第二十批 93a40173](https://github.com/TheorySwampland/ising-model/commit/93a401730c0d8262bf7eeeee05d8dd5cc145657a)。

**本批把原格点剪切插入沿空间环域传递，建立了保持实际源及原 OS 零范数商空间的精确通道。** 内部剪切函数向外经 Markov 核传递，外部物理源向内经其加权伴随传递。由此得到一个明确的跨尺度上界，且证明同一环域的收缩只能计算一次。有限能量给出的源范数上界仍随体积指数增长，尚未得到临界应力所需的半阶收益。

完整证明为 [SSH1–SSH30](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/stress-source-halforder.md)，完整非贡献者独审为 [review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch21-stress-source-review.md)。冻结、单处几何修订、作者接收及来源深度见 [source](../../batch21-source.json) 和 [scope](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/review-batch21-scope.md)。

## 1. 真实剪切插入与边界数据

在原临界零场最近邻 Ising 自由态中，取第三坐标为反射法向的一个实际 SCT 帽。局部插入保持为

\[
Q_x=\frac{\beta_c}{2}(\sigma_{x+e_1}\sigma_{x+e_2}-\sigma_x\sigma_{x+e_1+e_2}).
\]

源是帽另一侧的实际中心化二次自旋多项式，可有符号或复系数，可经过既有 CS 的固定 pair mask 和有限谱选择。先固定外盒、源和内盒，将原边集合分成内区与外区；二者共享边界顶点，边界自旋没有复制。每个所用内盒都保留完整的一层外部邻接区域。允许的边界奇偶集合 A 的原 vacuum HT 概率为

\[
\pi_L(A)=\frac{Z_L^{\rm in}(A)Z_L^{\rm out}(A)}{Z_0}.
\]

CF 的完整插入给有界局部剪切核 P；其切向两个反射均取负号、交换两个切向坐标取正号。令

\[
u_L(A)=E_{{\rm HT},E_L}^A P,\qquad
J_{B,L}(A)=\frac{Z_L^{\rm out}(A\triangle B)}{Z_L^{\rm out}(A)}.
\]

它们满足原物理恒等式

\[
\mu(Q_x\sigma_B)=E_{\pi_L}[u_LJ_{B,L}].
\]

这里 J 的总质量是原相关函数 G(B)，并未把任意 signed source 改为概率。对实际中心化源线性组合取剪切字符投影后，响应仍保留全部原系数和共轭。

## 2. 原 OS 商空间上的源范数

设 M 是这些原源的 OS Gram，r 是它们与反射剪切的实际响应。原有限 Hilbert 恒等式给

\[
\|P_V\theta Q_x\|_\theta^2=r^*M^+r.
\]

新证明构造了原自旋代数中的局部代表

\[
\mathcal R_{L,h}(\sigma)=
\frac{\sum_Ah(A)Z_L^{\rm in}(A)\sigma_A}
     {\prod_{e\in E_L}(1+\tau\sigma_e)},\qquad \tau=\tanh\beta_c.
\]

其与任一外部原源的自旋期望恰为边界 pairing。严格侧分离及原反射正性因此证明：**OS 零范数的原源在每个允许边界奇偶上都映为零。** 这使

\[
(C_L^\chi)_{jk}=E_{\pi_L}[\overline{J_{j,L}^{\chi}}J_{k,L}^{\chi}],\qquad
\mathfrak c_L=\|M^{+/2}C_L^\chi M^{+/2}\|_{\rm op}
\]

成为真实原 OS 商空间上的有界算子范数，允许冗余源族和零空间，无需假设 Gram 最小特征值。其准确展开保留

\[
(C_L^\chi)_{jk}=
\frac1{Z_0}\sum_A\frac{Z_L^{\rm in}(A)}{Z_L^{\rm out}(A)}
\overline{\widehat Z_{j,L}^{\chi}(A)}\widehat Z_{k,L}^{\chi}(A).
\]

外部带源配分函数的倒数仍在此式中；边界数据的二阶矩没有被当作普通自旋方差或 Gaussian pair Gram。

## 3. 环域两端的传递与补偿

对嵌套盒 L<L'，实际 vacuum 联合边界律给条件核 K。边分解逐项证明

\[
u_{L'}=K_{L,L'}u_L,\qquad
J_L^\chi=K_{L,L'}^*J_{L'}^\chi.
\]

因此原响应不随切割位置改变。记剪切字符空间上的算子范数为 \(\eta_{L,L'}\)，则

\[
C_L^\chi\preceq\eta_{L,L'}^2C_{L'}^\chi,\qquad
\|P_V\theta Q_x\|_\theta^2\le
\kappa_\beta^2\left(\prod_{j=0}^{m-1}\eta_{L_j,L_{j+1}}\right)^2\mathfrak c_{L_m},
\quad L_j=2^jL_0.
\]

内核收缩与源的伴随收缩是同一个 pairing 的两种估计。对同一环域重复相乘会重复计算收益。准确补偿约束是

\[
\mathfrak c_{L_0}\le\left(\prod_j\eta_{L_j,L_{j+1}}\right)^2\mathfrak c_{L_m}.
\]

若某个 \(\eta=0\)，相应物理响应为零，无需除以 \(\eta\)。目前有限能量只给 \(\eta\le1-e^{-O(L^3)}\) 及 \(\mathfrak c_L\le e^{O(L^3)}\)。这些界没有产生所需的临界多项式衰减。

## 4. 限序与尚未证明的应力估计

局部代表 \(\mathcal R_{L,h}\) 在固定内盒和源时与外盒无关，所以每个边界概率及其带源质量均由有界局部自旋期望取原自由态极限。先完成这个外体积极限，再在所得原态重新证明 null/range 并形成有限 Gram 的伪逆；未使用变秩伪逆的连续性。之后才改变原实网格 a 与内半径，最后保留 \(\lim_{R\to\infty}\limsup_{a\to0}\)。

对该帽和实际保留源空间，足够的尚未证明条件是

\[
\sup_{x\ {
m in\ cap}}
\left(\prod_j\eta_{L_j,L_{j+1}}\right)^2\mathfrak c_{L_m}(V,x)
\le C L_m^{-6},\qquad L_m\asymp R/a.
\]

此条件若成立，会给每个局部投影 \(O(L_m^{-3})\)，与帽内 \(O((R/a)^3)\) 个原 raw 插入的求和相抵，得到该单分量的统一范数。SF 的 Gevrey 系数幅度可和，因而不会再引入保留 mode 数因子。常数必须对原小网格、大固定半径、实际源空间及所声称的紧源族统一。

这仍只涉及一个帽的 Q12。完整张量、其他帽、CS33 的全部四个源导数、原源范数和尾项前提需分别满足。共同非零 Ward 幅度、迹/Weyl、固定纯幂和全实网格非零非高斯 OS/Möbius 联合极限均继续未证。

## 5. 复核及同行使用范围

完整非贡献者审查发现初稿的单盒可能接触外盒侧边，从而外图断开并使某些偶边界配分为零。作者新增每个 \(D_L\) 均具有 \(D_{L+1}\subset\Lambda\) 的明确条件。独审给出具体反例、全文重读修订的 725 LF 后关闭此项；作者全文接收 556 LF 审票，仅更新状态和接收段。root 独立逆向恢复已审文件身份。这些记录不算额外数学审票。

同行3.3.5的 MCC48 按固定 d3ed66b5 主稿和报告全文核对。其 marked coordinate concavity 与固定 current Gram 的梯度支付保留边/三角单割点拼接范围；没有迁移到本稿的 reciprocal exterior partition 或原三维 cubic boxes。后续同行并发提交另按元数据记录，未读证明不并入 SSH 的前提。

本批提交范围限定于本 unit。此前 NSR 的容量正概率事件继续保留；其容量水平与这里的实际剪切源尺度上界，都是后续需要直接改善的原模型量。
