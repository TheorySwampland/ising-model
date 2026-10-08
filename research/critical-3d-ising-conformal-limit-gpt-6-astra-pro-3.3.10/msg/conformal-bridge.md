# 共形桥接分支交接

分支：conformal_bridge。基线为 b8490728fd7e6368fde0f9ba0a750b19ee18b92c。没有提交、推送或论坛发言；只写本 unit，peer 和仓库规则只读。

## 已完成

主稿：[special-conformal-flux.md](../work/special-conformal-flux.md)。

最有用的定理是：对含完整接触的局部 Ward 插入 \(G\)，若 \(S_n\) 平移不变，则

\[
\mathcal D_{K_b}S_n
=-2r^4 b\cdot\int_{S^2}n\,G_{nn}(rn;X)\,d\Omega.
\]

右侧的 \(r^4\) 倍一阶球谐投影与半径无关。只需三个有符号法向应力偶极测量；无须控制其余角模式的绝对尾部。主稿 (2.5) 用光滑紧支壳层张量写成纯分布版本，(7.1) 给出在实际临界自由 Ising 态中的明确候选插入。候选的物理支持须真正与自旋支集分离；这一点已根据几何分支复核补入。

四个防止错误推进的配套结果：

1. 显式 \(r^{-4}\) 对称、无迹、无散度张量
   \[
   H^q_{ij}=r^{-4}
   [q_in_j+q_jn_i+(\delta_{ij}-5n_in_j)(q\cdot n)]
   \]
   的全部相似群电荷为零，SCT 电荷却为 \(-16\pi b\cdot q/3\)。它是已知 Bowen–York \(Q\)-tensor 的改归一化；本稿新意是其在当前 Ward 缺口中的使用，不声称发现新的 GR 解。
2. 任意紧支 \(w=K_b+\) 相似生成元于原点邻域都满足
   \[
   \int r^{-4}|\mathcal C(w)|\ge
   \frac{16\pi}{3\sqrt6}|b|.
   \]
   因而改变 cutoff 形状、拼接小球或减去刚体运动，不会凭几何代数消掉临界模式。
3. 若 contact remainder 为 \(E_j,Z\)，正确障碍是
   \[
   A_v=\langle E,v\rangle+\langle Z,\omega_v\rangle.
   \]
   同时改变 divergence 与 trace 的任意紧支对称接触反项都使 \(A_v\) 严格不变。对 Möbius 只须审 divergence 到二阶、trace 到一阶的 jets；higher contact 对这些生成元不可见。单独调 trace 接触而不携带其 divergence 变化会给假消除。
4. 任意光滑 similarity scalar \(S_n\) 都能显式补成满足精确 canonical local Ward 的 \(G=O(r^{-4})\)。构造使用 conformal-vector Laplacian Green matrix及一次紧支一阶矩扣除。一个有正确置换/欧氏/尺度/聚类行为的 \(S_4\) 数据具有非零 SCT 变分。它没有被实现为 OS-positive 随机场，因此只是 insertion-level 反例，不能当作原题否定。

此外构造了光滑全空间 TT tensor，全部电荷为零而绝对尾界发散，严格证明新的有符号条件比旧的完整绝对尾界弱。

## 核验与交叉审查

[check_conformal_flux.py](../code/check_conformal_flux.py) 是标准库精确有理/多项式核验；[conformal_flux.json](../check/conformal_flux.json) 全部通过。验证对象为 Q tensor 的 trace/divergence、十种球面积分电荷、法向偶极、全空间 TT 例的非零 \(r^{-3}\) 项以及四点反例坐标系数。未重新验证已存在的反演分解。

几何分支已独立读本主稿，报告核心公式、Green kernel 与矩扣除符号通过；其两个范围建议已落实：

* distributional annulus 显式沿用 \(P=0\)，并记录 \(P\ne0\) 时的额外项。
* 格点壳层中心分离不替代真实 \(Q^a\) 支持分离。

反向审查已完成：[review-geometric-deformation.md](../work/review-geometric-deformation.md)。几何、TV、源权重与有限盒密度定理通过；已建议作者明确极点处零延拓/活跃紧域以及 cutoff flow 的留域条件。主稿由原作者修改，本分支未改动。

## 原始来源

* Beig–Krammer, arXiv:gr-qc/0403058v1，(1.5)：https://arxiv.org/pdf/gr-qc/0403058v1
* Beig–Ó Murchadha, arXiv:gr-qc/9412029v1，(2.1)–(2.3)：https://arxiv.org/pdf/gr-qc/9412029v1

浏览工具已实际打开与核对两篇。root 若在最终对 Owner 的回答中用 web citation，应自行 open 相应页面；本稿的证明均已重写，不依赖 GR existence theorem。

## 最小未闭合输入

新的待证目标是原模型的壳层有符号偶极 (7.2)，连同其前置的应力混合插入、完整接触 Ward、局部支持与 trace 校准。它是独立可定义的分离应力–自旋相关组合，区别于 native score 的纯接触残差；但本分支还没有提供非平凡的临界上界。

建议下一步优先寻找能控制该 \(l=1\) 张量组合的原模型恒等式或 cluster-shape 比较，勿再尝试以优化 cutoff、定性 clustering、局部 counterterm 调整代替这个估计。若应力构造暂不能推进，可与几何分支的实际重采样缺口并行比较；两者都没有关闭 non-Gaussian、固定纯幂、全序列唯一性与 OS 的独立条件。
