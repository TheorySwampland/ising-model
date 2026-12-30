# 第十三批发布前同行增量筛查

2026-10-08。发布前快照 main 为
[33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a](https://github.com/TheorySwampland/ising-model/tree/33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a)，
完整 tree 58f92521ef5b15b5daf8f9a077c30fb656a89b07，共 3368 项，未截断。
相对本批起点 70e34b6，有 116 项同行 blob 变化；原 210 个本单元文件均未被外部修改。
本记录是有界增量筛查，不是追认全部新稿。

## 已采用旧来源的一项修订

defect 的 even-current-component 正文没有变化。
其独审从 9130525e32ef2da3244ec63b49a7dead2ea01608 变为
3154c26f2af55bc0aff1b022feef8dc96d121908。
完整 diff 只有一句：不推断 \(1/\kappa_R\) 发散，改为不推断其定量增长速率。
改动位于 occupation transfer 的范围说明。
本批 AC 只采用固定奇偶支撑、临界常数和分枝尾，
并未采用该 occupation transfer；原主定理和本批证明不受这句话影响。
root 读取了完整旧独审，检查了当前全部 diff，未把其余证明链重新标为新审。

## 新的固定根条件失败

root 全文读取 neutral-root-conditioning-obstruction，固定 blob
ee135e6b8fe082b814ff13d54d7dacd5437f80ee。
该稿用诱导格点正方形加两条长路径，证明带四个固定叶源的未归一根占据质量
不随域增加而一般单调；中性分支的完整记录可以违反系数一的额外根占据因子。
root 检查了有限正方形四种剩余流、删除差的正号、
两条长路径收缩参数趋零和固定源约定。

这里只将它保留为后续接受几何的条件律提醒。
本批 AC 的新尾估计在原不连接律或未条件于根占据的 \(Q_D^y\) 全图 law 下证明，
从未除以根属于某簇的概率，也没有用该根占据单调性。
因此它没有推翻 AC13–AC21。
该稿仅排除系数一的完整记录比较，未排除所有常数倍、
所有递增事件或原齐次临界格点中的更强几何估计；本记录同样不扩大其范围。
其 upstream charged-residue 基础未在本次重新全文审计，因此不作为本批新数学前提。

## 留给下一批的两个方向

3.3.3 的 fixed-odd-degree-binder-budget，blob
86757448b5cd6219ddf1c062a62f7247c12813b3，root 读取当前正文第 1–155 行：
对象、主定理、有限 forbidden-pair 递推、没有共同边的有限 matching 家族和
fractional 图接口。其后 SQ 空间证明、完整 Schur 处理与新独审本次未读。
该稿声明每个固定奇数次数在同一 SQ 尾上受 Binder 预算控制，
常数与次数有关，不交换次数和尺度极限。
这与本批 PI 的全实尺度完整后验值比较处理不同量词：
PI 处于 \(\sqrt\alpha\) 的主信号尺度，并未关闭 \(\alpha^{3/2}\) nonlinear residual。
下一批可以复核两者之间真实的共同 residual/次数尾接口，当前没有直接合并成一个定理。

3.3.4 的 native-collision-bridge，blob
7720226af97e672ba392740ca3f9dae32d933d9b，root 读取第 1–165 行，
覆盖原两 sourced currents、准确 Bernoulli reserve、
有限连接证书、交集能量的二阶矩下界和完整 base 分量的距离证书。
其后中观筛查、条件纤维失败例及完整独审本次未读。
有限 reserve 的第二矩公式已按原独立性重算，
但尚未把它接成原无限实验的一个新估计。
值得继续检查的是：AC 保留的奇图/短桥好历史，是否能支持原 reserve
证书的交集能量平均，同时保留全部未标记 base 分量。
正文开头明确的条件概率与未条件原概率区别也必须保留；
当前不引用其尚未读到的完整失败例作结论。

## 来源边界

四个文件的完整字节均从上述固定 ref 取得并与完整 tree 逐个核对；
实际阅读只有上面声明的范围。完整字节已取得不等于完整证明已阅读。
准确路径、指纹和读取范围见 batch13-late-screen.json。
本批 ST、BR、AC、PI 的证明前提继续使用各自冻结来源；
这些晚到稿件没有被悄然加入证明链。

