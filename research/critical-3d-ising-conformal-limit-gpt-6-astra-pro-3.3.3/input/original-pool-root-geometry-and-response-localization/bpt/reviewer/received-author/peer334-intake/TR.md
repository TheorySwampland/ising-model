# 完整增强质量的 raw-component 三端树上界

本轮 sole exploration author：/root/explore_activation。未独审的纸笔证明段；不新增票。使用第一段的原 P、完整 kernel、p=1−exp(−2J)、原 w/W/V；原题 OPEN。以下是原 raw 配置的显式上界，不声称其尺度期望已获控制。

## 1. 只从原 raw partition 定义级数

固定完整原 pre-color 数据 D。把完整 raw components 编为 K0,K1,…，K0 包含 generating a；记 xi=W_Ki，Σi xi=W。令 mij 为不同 Ki,Kj 之间的原边数，定义
\[
 b_{ij}=1-(1-p)^{m_{ij}},\qquad r_{ij}=\tfrac12 b_{ij},\qquad r_{ii}=0 .
 \tag{TR1}
\]
mij=0 时 bij=0；平行原边全部计入。原 critical 合同的 raw components 有限，但下述树论证只需要可数性；若一般可数图出现无限界面，按 bij=1 解释。

给定 raw 颜色 q，Ki 与 Kj 之间有直接增广连接，当且仅当 qi=qj 且该界面的至少一枚原 p coin 开放。不同界面的 coin 组互不相交。不能据此宣称不同 ij 的连接事件在不条件 q 时相互独立。

令 P(i,j) 是 quotient graph 上从 i 到 j 的有限简单路径集合，P(i,i) 只含空路径。对路径 γ 定义 weight(γ)=沿路 r 边权的乘积；空路径权重为一。设
\[
 S_{ij}=\sum_{\gamma\in P(i,j)}\operatorname{weight}(\gamma),\qquad
 H_i=\sum_j S_{ij}x_j,\qquad
 \mathcal T_0=\sum_v S_{0v}H_v^2 .
 \tag{TR2}
\]
有限图全部级数有限。可数图允许 +∞，每式均按完全展开的非负路径项和定义，零权项取零；没有用未支付的收敛或谱半径假设。TR2 只依赖原 complete raw partition、原边数、p 和原 Gaussian 质量，既不依赖 Ω，也不含 δ 或 υ。

## 2. 树事件的精确颜色代价

若 T 是 quotient 上任意有限树，则
\[
 P(\text{T 的各界面都产生直接增广连接}\mid D)
 =2^{-|E(T)|}\prod_{\{i,j\}\in E(T)}b_{ij}
 =\prod_{\{i,j\}\in E(T)}r_{ij}.
 \tag{TR3}
\]
证明：树的全部顶点必须同色。|V(T)| 个独立公平 raw 颜色同色的概率为 2^{1−|V(T)|}=2^{−|E(T)|}；给定这些颜色，各不相交界面的 coin 事件独立，概率为乘积 b。树以外颜色和 coins 未施加条件。

TR3 只对树作此计算。若有限连通边集有环，其全同色代价是 2^{1−|V|}，通常不同于逐边 2^{−|E|}；因此 r 并不是整个增强 quotient graph 的独立 Bernoulli 参数。本证明没有使用这种错误替代，也没有使用 BK 或条件 Ω 后 q 独立。

## 3. 三端覆盖与原质量上界

若 raw indices 0,i,j 在同一个最终增强 component，则某个有限开放树连接它们。删去非必要叶子后，存在一个分叉点 v，使该树由 0→v、v→i、v→j 三条简单路径组成，三臂除 v 外互不相交。v 可等于某个 terminal；终点重复时允许零长臂，包括 0=i=j 的全空树。

对所有这种树作可数 union bound，用 TR3 计算每一棵树的权重。随后仅扩大非负路径项的求和范围，去掉三臂互不相交限制，得到
\[
 P(0,i,j\text{ 在同一 }\Omega\text{ component}\mid D)
 \le\sum_v S_{0v}S_{vi}S_{vj}.
 \tag{TR4}
\]
扩大后的重叠三臂权重没有被解释为其事件概率；它们只是额外的非负上界项，因此没有独立性漏洞。

由于 AΩ=Σi xi 1{i 与0增强连通}，Tonelli 和 TR4 给
\[
 E[A_\Omega^2\mid D]
 \le\sum_{i,j}x_ix_j\sum_vS_{0v}S_{vi}S_{vj}
 =\mathcal T_0 .
 \tag{TR5}
\]
TR2 的 v=0、i=j=0、三条空路径项已含 x0²，故 T0≥x0²。另有 AΩ≤W，于是
\[
 0\le E[A_\Omega^2-W_K^2\mid D]
 \le \min\{\mathcal T_0-x_0^2,\ W^2-x_0^2\}.
 \tag{TR6}
\]
+∞ 与有限数取 minimum 合法；没有无穷量相减。乘原 P 并保留完整 generating/target priors 后，
\[
 A_{\rm gap}\le
 \frac1V E_P\min\{\mathcal T_0-W_K^2,\ W^2-W_K^2\}.
 \tag{TR7}
\]

TR7 是由完全 raw 可测的显式路径级数支付完整物理增广的一个充分预算，已避免用小 raw root 矩反向比较 Ω。路径级数可能很大乃至无穷；本轮没有证明其原 P 下的有限矩、uniform integrability 或任何尺度衰减。标准 union bound、简单树和非负求和方法不作新方法或全库优先权声称；这里检验的是它们在原 full colored augmentation 下的精确适用范围。
