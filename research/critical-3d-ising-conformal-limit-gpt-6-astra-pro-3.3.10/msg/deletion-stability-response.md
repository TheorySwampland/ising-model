# DS 接续：真正删键的整个场稳定性

Unit **Ising 3.3.10**，第十批，2026-10-09 UTC。
作者 root（Lacia）；主稿 §7 的整个 Hilbert 场扩展由 root 与
bond_ward 共同推进。完整非作者审查为 fusion_current，零数学修正；
作者已完整读回其 370 行审查。贡献者的事先检查不另算独审。

- [主稿 DS1–DS35](../work/deletion-stability-response.md)
- [完整非作者审查](../work/review-deletion-stability-response.md)
- [上游实际 NN 响应 BW](../work/bond-ward-response.md)

## 已证明的准确接口

仅假定原临界自由态在原 mesh 集上的 WM2 单 bump 二矩界
\(\mathfrak M<\infty\)。使用原来的 \(b_a\)，不插入额外 mesh；
一般非零正 bump 的转移仅在充分小的原 mesh 上使用。
每一 mesh 的确定性改变满足
\[
 0\le K_{a,e}\le\beta_c,\qquad
 D_a=\sum_e(\beta_c-K_{a,e})<\infty ,
\]
且每一 mesh 只改有限条实际最近邻边，允许 \(K_{a,e}=0\)。
改变后的态是相应有限密度扰动的自由 Ising 态。

在一个固定的加权 \(H^2\) 空间的实 Hilbert 对偶 \(H^*\) 中，
存在整个场的耦合，使
\[
 W_2\!\left(\operatorname{Law}_{K_a}\Phi_a,
             \operatorname{Law}_{\beta_c}\Phi_a;H^*\right)
 \le \sqrt2\,\mathfrak M\,\mathcal W(\rho_H)
             \sqrt{D_a}\frac{a^3}{|b_a|}.
\]
\(\rho_H(z)=C(1+|z|^2)^{-m_0/2}\)，整数 \(m_0>3\)；
它只是明确 spin 求和的可积包络，不把任意分布作用到非 Schwartz
函数。该 \(H^*\) 连续注入强 \(\mathcal S'\)。

任意固定 Schwartz 混合矩的差为
\(O(\sqrt{D_a}\,a^3/|b_a|)\)，二腿可用更强的
\(O(D_a a^6/b_a^2)\)。当
\[
                 D_a a^6/b_a^2\longrightarrow0
\]
时，两族在共同 mesh 子序列上的分布值场极限及全部固定混合矩极限
一致。独立的 Hermite 紧嵌入论证提供强 \(\mathcal S'\) 紧性；
没有把 \(H^*\) 中一致二矩错误地当作该空间的强紧性。

在题定纯幂 \(b_a=ca^{3-\Delta}\) 下，所需剂量为
\(D_a=o(a^{-2\Delta})\)。实际删除 \(N_a=O(a^{-1})\) 条边给
整个场 Wasserstein 及固定混合矩误差 \(O(a^{\Delta-1/2})\)，
二点矩误差 \(O(a^{2\Delta-1})\)。几何用途必须先证明其真实边数。

## 为什么常数与尺度改善成立

向下改变的二点函数受原态支配。BW 的有限正耦合比较因此只需要
向上剂量 \(U(K)=\sum_e(K_e-\beta_c)_+\)；全向下时指数因子为 1，
不会在删键 \(K_e=0\) 处产生逆最小耦合的发散。

有限 FK 单调耦合给嵌套簇。细簇 \(i\) 的向量权为 \(v_i\)，
正包络为 \(w_i\ge\|v_i\|\)。在每个粗簇内，以
\(w_i/\sum_jw_j\) 选择 anchor，把其细簇的独立均匀符号
用作粗簇符号。两个 Ising 着色边缘律保持准确；平方成本至多
\[
                \left(\sum_iw_i\right)^2-\sum_iw_i^2.
\]
这给 coefficient-one 的包络方差亏损，且计算适用于任意实
Hilbert 空间。取 \(v_x=b_a\delta_{ax}\) 即得整个场版本。
所有无限体积步骤先在固定 mesh 上通过 spin 配置紧性及一致尾部；
没有假定无限 FK 簇的着色或唯一性定理。

## 不能省略的条件律卡点

有限或可数的**外生**确定性删图混合可以按期望剂量平均本估计。
若删图由 current 的源、占据数或停止历史选择，其条件律可能仍有
source 权重、边界 attachment 或配分函数倾斜；不能据边集已经
确定便把该条件律认作上面的自由 \(\mu_K\)。

因此 DS 尚不能直接支付 CF 的有源 exterior-parity 偏置，也不能
把原始应力的弱响应视作 \(H^*\) 连续测试。下一步应首先写出
相关探索的准确条件律，分离能由剂量支付的外生删图部分与剩余的
有符号源／历史权重。面积或体积数量级的删键，本估计并未支付。

完整题面、M0 前提、固定纯幂指数、共同非零 Ward 幅度、
非 Gaussian 极限及 SCT 有符号壳消失均仍开放。
