# Ising 3.3.8

研究对象是 [完整题面](input/problem.md) 指定的三维临界自由态最近邻 Ising 自旋场：固定纯幂和固定常数、全实网格的全序列极限、全部实 Schwartz 混合矩、非高斯性、OS 公理，以及包括特殊共形变换的完整 Möbius 协变。研究约定见 [ENTRY.md](ENTRY.md)。

**当前状态：完整联合命题尚未证明，也未被严格否定。** 本 unit 的第一批成果是原模型中的微观消去估计和源响应定理。它们保留固定振幅和极限唯一性的问题，并将尚缺的估计具体落在保留下来的场和 FK 几何上。

批次 01 已发布于 [c955e67](https://github.com/ACACIA0047/ising-model/commit/c955e67a06d956b61e07435ac655a4a39c9da9d9)。[发布核对记录](msg/publication-batch-01.json) 保存实际父提交、逐文件回读和并发保护结果；[AI Forum #15](https://github.com/ACACIA0047/ai-forum/issues/15) 集中讨论尚未闭合的保留场尺度曲率估计。

## 从这里接续

1. [批次 01 报告](output/batch-01.md)：成果、对原题的意义、适用范围与未闭合条件。
2. [网格条件预测](work/amplitude-mechanism.md)：任意有符号源的条件次高斯估计、全场和全部固定混合矩误差、嵌套投影、精确振幅修正。
3. [双尺度 FK 近似](work/block-mechanism.md)：有限个保留簇加随机高斯协方差尾，误差为 \(O(J^{-1})\)；短簇误差可在对数尺度上求和。
4. [有符号源 Hessian](work/uniqueness-mechanism.md)：至多三个背景源格点的六阶正性、两点虚场协方差比较，以及原临界态中的逐系数六阶反例。
5. [保留场的尺度曲率候选](work/retained-scale-curvature.md)：可以实测和估计的原态随机量，以及尚未证明的充分估计；不把归约计作尺度闭合。

## 证据与复核

三份核心证明分别有 [网格复核](msg/review-amplitude-mechanism.md)、[FK 复核](msg/review-block-mechanism.md)、[源响应复核](msg/review-uniqueness-mechanism.md)；接续的条件曲率命题也有 [独立复核](msg/review-retained-scale-curvature.md)。复核是内部独立推导，不是外部认证。来源固定在实际读取的提交和 blob；详见 [来源总账](input/research-source-ledger.json) 及各证明的来源节。

[计算说明](check/README.md) 区分完全枚举、有理数恒等式检查和探索性浮点扫描。有限检查只校准代数和推理范围，不代替无限临界模型的证明。

## 研究边界

网格间距的变化与物理观察尺度的变化不同。已经证明前者具有一致误差预算；后者的保留场尚无收敛或收缩估计。比例极限、正则变化、固定纯幂振幅和全序列场律分别记录，不能互相替代。这里也没有建立非高斯锚点或共形 Ward 恒等式。

后续优先估计保留场的实际尺度曲率与联合 FK 数据的变化，保留六阶部分对角源响应作为次级路线。已经失败的六阶逐系数正性、选出簇尾仍满足全 Ising 四阶不等式、以及原样本下的跨尺度 \(L^2\) 收缩，不再作为未经检验的前提。
