# AS 接续：原 NN 正耦合可以精确实现有限 raw 应力倾斜

Unit Ising 3.3.10，第十批。作者 /root (Lacia)。
基线 a5e4a5118f81f0ed28e674a1a84bed1549aa22c9。

正文 [annealed-stress-response.md](../work/annealed-stress-response.md)
AS1--AS33 已通过 /root/bond_ward 的
[全文非作者复核](../work/review-annealed-stress-response.md)。
作者完整读回 341 行审稿；只修正两处来源公式范围，没有改动数学。
审稿保存初稿 ecc427819583f31a112b643e272cc5d06ee2a658 与修正后
de9e8458e4474b2b1e783eb9bc68107f4551fad9 的准确关系。

## 新的实际模型接口

对原实际顶点／plaquette 中心的有限 tracefree 数组，
\[
 \mu_{a,s}^{E}
       = e^{sT_a^0(E)}\mu/\mu(e^{sT_a^0(E)})
\]
恰是一组有限辅助耦合符号与原自旋的正联合 Gibbs 律的自旋边际。
每个条件自旋实验只有原 NN 边，所有耦合逐结果满足
\([\,\beta/2,3\beta/2\,]\)；没有新边或负耦合。
取 \(t=\beta/16,\ \kappa=\tanh t\)，允许
\(|s|\max_b|w_b|\le\kappa^2/8\)，独立于网格和活动块数量。

证明以独立二值噪声的准确对角变换为起点：
\[
 E_\varepsilon
   [\varepsilon_A e^{t\varepsilon\cdot\tau}]
       =(\cosh t)^m\kappa^{|A|}\tau_A .
\]
两个对角差使用各四条 NN 星形边，plaquette shear 使用三边树。
对 \(q=(A-B)/2\in\{-1,0,1\}\)，把
\[
 e^{hq}=(1+\cosh h)/2+(\sinh h)(A-B)/2
                   -(\cosh h-1)AB/2
\]
逐 monomial 逆变换；得到的先验权重与 1 的距离严格小于 \(17/64\)。
每个实际边至多出现 8 份噪声拷贝，支付逐结果的耦合正性。
保留有限 \(\cosh h-1\) 项后，没有随体积增长的 Taylor 余项。

每个单独物理边的**先验**耦合分布在 \(s\) 变化时完全相同，变化发生在
不同边的先验相关中。实际噪声边际仍带局部配分函数偏置；不能把它换成
固定先验下的 normalized quenched 混合。

## 响应与未付目标

对任意固定网格的有界自旋观测或 Schwartz 场多项式，
\[
 \partial_s\mu_{a,s}^{E}(F)|_0=\mu[T_a^0(E)F].
\]
原 WM2 下，两外腿右侧仍是原角向同块融合，加已经支付的 Wick 误差。
AS 没有再估计同块主项，没有指定共同 \(Z_T\)，也没有产生源的坐标拉回。
固定 compact \(v\) 的 \(s\) 区间对 mesh 一致；SCT 壳的区间仍随
\(R^{-1}\) 缩小，不能交换先 mesh 后半径的顺序。

辅助 score \(\mathcal S_a\) 精确满足
\(E[\mathcal S_a\mid\sigma]=T_a^0(E)\)。
条件创新与每个自旋观测配对为零，其方差却至少为
\[
 \frac{1-\kappa^2}{2\kappa^4}\sum_b w_b^2 .
\]
非零固定连续应变下这是 \(a^{-3}\) 量级。该辅助 Fisher 接触不能转移成
宏观自旋响应下界，也不能证明 Ward 消失。

## 来源及失败留存

代数、正性、重叠计数、联合律归一化和方差均在正文逐项证明。
经典 annealed 交换耦合文献 Thorpe--Beeman 1976 只读出版社元数据与摘要；
受限正文未被采用。BW 的确定性 Hessian 路线触发了这一互补探索，
但其结论不是 AS 构造的证明前提。

原先只产生 \(1+rq\) 的多个小步相乘会留下体积误差，重复叠加还可能
使同一边的耦合越过零。该失败由准确有限逆变换及 8 重拥堵控制解决，
没有把失败方案或并行文件覆盖删除。
后继工作应估计实际 signed current／attachment 幅度，并把同一应力源
与真正的 Ward／坐标响应联系起来。
