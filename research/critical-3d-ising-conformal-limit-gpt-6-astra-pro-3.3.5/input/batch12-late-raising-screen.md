# Batch 12 late screen: signed raising 与实际张量倾斜范围

2026-10-08。审阅者 nonlinear_frontier；应 root 的发布前请求作限定核对。读取 checkpoint 为 `29b0c25b8764898bb24a2923ecec48dee1841edc`。本记录不修改已冻结的 NPR、DC 或其复核稿；不是对新 SR 的全部旧依赖链重新认证。

## 1. 结论先行

**SR 没有提供把本批 DC 推出临界逐边弱化区域的模型估计，也不改变本批已证／未证边界。** 它新增的是实际零场 signed pair-Ising *观察边际自身*的第一层 raising 算符范数界；这不是虚构的比较模型观测量，但其输入仍保留 \(|\kappa_e|\le J_e\)，还要求参考模型在观察集上的协方差行和 \(q<1\)。其明确的临界无限体积应用取 \(J=\beta_c\)，因此仍在 DC 的 coupling domination 区域内。[SR，§1–2；REV，§2–4]

形式上选更大的正参考 J 可以支配新的增强边，且如果另外证明其观察 Gram 行和，就能使用 SR 的有限第一层结论。该稿没有给出这种新参考在原纯无迹倾斜下所需的统一空间控制。即使只有有限观察集的行和得到控制，仍不足以产生 DC 所需的、全格点加权偶局部接触作用的 \(O(N^{-2})\) 方差。[SR，SR5–SR10、末段 fixed-set passage；独立逻辑核对见 §4]

两个 polynomial-square 例精确表明：改变测度可以生成原参考图不支配的新边，或者直接生成四体相互作用。它们支持 DC 对实际物理 pair law 和有效外部 Q law 的区分，没有反驳 DC 的实际倾斜证明。SR 也明确不关闭一般三层、所有 pinning、五阶回归修正或原非 Gaussian 幅度。[SR，§4–5；REV，§6–7]

## 2. 固定来源与读取范围

| 标记 | 固定来源 | Git blob |
|---|---|---|
| SR | [signed-raising-bound-and-polynomial-tilt-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/signed-raising-bound-and-polynomial-tilt-obstruction.md) | `c2a2dcf82d1a8f1eaec92fb1e22a44562fa063b2` |
| REV | [review-signed-raising-bound-and-polynomial-tilt-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-signed-raising-bound-and-polynomial-tilt-obstruction.md) | `29e2e7ba16a028ea53690dd642ec3a7508506819` |

本次完整阅读两篇实际正文：SR1–SR19、所有范围与 provenance 段；REV 全部七节。完整字节由 GitHub plugin 在固定 ref 获取，保存在相邻 scratch author/review 文件；重新计算的字节数、SHA-256 和 Git blob 见 [JSON](batch12-late-raising-screen.json)。

这里核对的是新结果的对象、有限代数与原批次的逻辑连接。SR 引用的 paired-defect PSD theorem、RY raw-flag theorem、HF Hessian、FS/CJ 全部回归链没有因此被本审阅者新采纳为无条件前提。它们在 SR/REV 中的来源与角色被保留；没有只凭 REV 的 PASS 标签自动认证这条旧链。

defect 的 clock 作者 `4b31d0e121b4678328a042b8ca4518afc62bb4b0` 与其复核 `ea7d2b39e8d9b95ac7eef359b0dc595babf773ef`，本审阅者已在本批 DC 独审中实际读过同一字节，并重建有限 normalized C4 比较。本次不追加新的一级文献核验，也不宣称重审了 SR 的 DSS 原始链。新 SR 的相邻 manifest 本次未打开；其中数据仅在 REV 的读录中见到，不列为本次已读文献。

## 3. 新定理实际控制什么

SR 使用实际观察边际 \(\nu_\kappa\) 的 raw-degree 空间
\[
V_i=\operatorname{span}\{\sigma_S:S\subset B,\ |S|\le i\},\qquad
E_i=V_i\ominus V_{i-1}.
\]
raising 算符由这些实际 \(L^2(\nu_\kappa)\) 投影定义。为避免与 DC 的 log contact action 同字母混淆，此处把它的 commutator 记作 \(\mathsf K^{\rm raise}_{uv}\)，把 DC 的作用记作 \(\mathcal K^{\rm contact}_N(t)\)。

在零场 signed pair 模型、有限图、有限非空观察集 B 上，若
\[
|\kappa_e|\le J_e,\qquad
q=\max_{i\in B}\sum_{j\in B,\ j\ne i}G^J_{ij}<1,
\]
SR6 给
\[
\left\|\mathsf K^{\rm raise}_{uv}\big|_{E_1(\nu_\kappa)}\right\|
\le \frac{3+q}{1-q}G^J_{uv}.
\tag{LS1}
\]
隐藏顶点允许存在；q 条件只在 B 上。左端确实使用 signed *实际边际*的范数，不是参考 \(G^J\) 范数。

本次独立核算了这一步的有限代数。若 \(h=a\cdot\sigma\)，零场对称使 \(E_1\) 恰为线性自旋空间，且
\[
\langle h,\mathsf K^{\rm raise}_{uv}h\rangle_\kappa
=G^\kappa_{uv}\|h\|_\kappa^2
+\sum_{i,j}a_ia_j\kappa_{4,\kappa}(i,j,u,v).
\tag{LS2}
\]
给定 SR 明示继承的两项比较
\[
|\kappa_{4,\kappa}(i,j,u,v)|\le D^J_{uv}(i,j),\qquad
0\preceq D^J_{uv}\preceq2G^J_{uv}G^J,
\]
取 \(|a|\)、再用
\(\lambda_{\min}(G^\kappa)\ge1-q\) 与
\(\|G^J\|_{\rm op}\le1+q\)，确实得到 LS1。这里没有 signed 四阶切片的 PSD 宣称，也没有 \(G^\kappa\preceq G^J\) 宣称。

若删去 q 条件，SR10 剩下
\[
G^J_{uv}\left(1+\frac{2\|G^J\|_{\rm op}}
{\lambda_{\min}(G^\kappa)}\right).
\]
有限 full support 只保证分母正，不能保证随观察集或尺度增长仍有统一下界。因此它不是无假设的临界一致界。

这一结果控制的是第一 raw-degree 层上的 commutator，以及由它得到的第一层混合框架常数 \(L_1\le c_qq\)。它没有给出任意 degree 的 even local moments，没有关于 \(\mathcal K^{\rm contact}_N(t)\) 的空间协方差衰减，也没有比较两个不同倾斜测度的相对熵。

## 4. 与纯无迹有限物理倾斜的关系

DC 的实际耦合为
\[
\kappa_{N,t}(e)=\beta_c+a_{N,t}(e),\qquad
a_{N,t}(e)=\sum_jt_jb_{N,j}(e).
\]
要直接用原临界参考 \(J_e=\beta_c\)，SR 和 DC 都要求
\[
|\beta_c+a_{N,t}(e)|\le\beta_c
\quad\text{逐边成立}.
\tag{LS3}
\]
SR 的 signed 字样允许负的物理耦合，不会允许超过参考 J 的正增强边，也没有把支配条件换成总和或平均条件。

对于 DC 的纯无迹物理源，已有精确等式
\[
\sum_ea_{N,t}(e)=0.
\]
LS3 又要求每个 \(a_{N,t}(e)\le0\)。绝对可和后可知全部为零。因此 DC42 关于“非零纯无迹源不能进入原临界弱化区域”的论证原样成立。SR 中的 reciprocal 或 polynomial tilt 都不改变这条逐边代数。

更大的参考例如
\[
J_{N,t}(e)=\beta_c+|a_{N,t}(e)|
\]
当然形式上满足 \(|\kappa_{N,t}(e)|\le J_{N,t}(e)\)。但此时需控制的是新的 \(G^{J_{N,t}}\)，不是原 \(G_c\)。原有由正自由态单调性获得的 \(G_J\le G_c\) 不能用于这个增强参考。SR 没有证明新的全空间红外包络，也没有证明原随机观察集下所有必要的 q、Gram 或高层条件。

一个清楚的可接续充分接口是：若能另证对该增强参考及所需自由体积、所有尺度与参数有
\[
G^{J_{N,t}}(x,y)\le
\frac{C}{1+|x-y|_\infty}
\tag{LS4}
\]
且常数统一，那么 DC 已有同一 Gaussian 多项式和两-chaos 求和可应用于实际 \(\mu_{N,t}\)，从而重新获得接触集中及后续 entropy 结论。共同参考需同时控制所使用的中间物理路径；例如上述绝对值参考也支配 \(s a_{N,t}\), \(0\le s\le1\)。

**LS4 是这里说明依赖位置的条件接口，本次没有证明它，SR 也没有提供它。** SR 的固定 B 行和只控制一个有限主块；它不蕴含全空间 LS4。甚至某个特定有限 B 的 q 得到控制，也只会给 LS1，不能直接估计十个外部自旋的偶 degree-\(\le10\) 局部作用在全空间求和后的方差。另一条可能路径是直接证明实际倾斜下接触局部和的集中，但新 SR 尚无该结果。

## 5. Reciprocal 并未变成临界双侧 tensor tilt

当所有顶点均被观察，\(B=V\) 且 \(|V|=n\)，pair law 的 reciprocal 确实是 \(\nu_{-\kappa}\)。raw-flag 对偶把 \(E_1\) 换成 \(E_{n-1}\)，并保持同一 \(|-\kappa|\le J\) 支配输入。因此 SR13 是合法的近顶层结果。

它有三个范围条件：

- q 要在整个有限参考图上成立。
- 对一般 proper observed marginal，reciprocal 通常含多体作用，不能直接写成同图的 \(-\kappa\) pair law。
- \(n=4\) 时的 \(E_3=E_{n-1}\) 是特例；这个系统没有五个不同站点的 feature。

因此 reciprocal 不能提供一般临界观察边际的三层框架界，也不能把 DC 的 \(t\mapsto-t\) 纯无迹物理变形纳入原参考 domination。它改变的是有限 raw flags 及 reciprocal law；它不是本批所需的临界有限源 tilt 参数域扩张。

## 6. 两个中间测度失败例及对本批的影响

SR14 从四个独立对称 spins 出发，
\[
p=\sigma_1\sigma_2\sigma_3+a\sigma_1\sigma_2\sigma_4,\qquad0<a<1.
\]
直接相乘得
\[
p^2/Ep^2=1+c\sigma_3\sigma_4,\quad c=2a/(1+a^2)>0.
\]
新的 pair 耦合为 \(\operatorname{arctanh}c>0\)，不能由原来 J=0 的比较图支配。原 raising 算符仍为零，Hessian 的 lower-coefficient 修正恰抵消 \(E[p^2\sigma_3\sigma_4]=2a\)。故这是一次错误中间比较的反例，不是新正物理响应或 raising 下界。

SR15 的五自旋版本给
\[
p^2/Ep^2=1+c\sigma_2\sigma_3\sigma_4\sigma_5.
\]
所有不同点的二点函数仍为零，而相应两 bond 的 covariance 为 c。其 log density 的四体 Fourier 系数为 \(\operatorname{arctanh}c\ne0\)，所以它不属于这五个变量上的 pair 类。另加隐藏变量和另一比较图不被排除，但那也不会自动保留旧 J 或 q 控制。本次直接核算这两个代数，不运行新的枚举。

这些例子对本批的含义如下：

| 本批论证 | 是否受影响 | 原因 |
|---|---|---|
| DC signed even-local all-p theorem | 无冲突 | 应用于真实 pair law 且保留逐边比较条件；没有对 \(p^2\nu\) 作未验证替换 |
| DC 外部 P/Q entropy | 无冲突 | 首先在实际物理 \(\mu_{N,t}\) 下证明 K 集中，再用精确密度比比较 Q；不把有效 Q 当成 pair 模型 |
| DC 纯无迹双侧有限倾斜仍未闭合 | 保持未闭合 | 新稿不提供 LS4 或直接实际倾斜接触集中 |
| NPR 真实自旋揭示收缩 | 无冲突 | NPR 用共同 pins 下的有序 heat-bath coupling 与正包络，不依赖 pin 后的零场四阶符号 |
| 原 native 非线性正 witness | 保持未证 | SR 不给随机记录的正预测能量、完整 degree tail 或五阶修正的一致代价 |

SR17 的 pin 后四阶符号失效提醒，同样不能替代对具体证明的检查。NPR 的 pin 处理允许任意共同外场，其单调耦合论证不使用 SR 的零场 raw-parity identity。DC 的 pair sources 保持零场；局部 K 虽由条件 kernels 构成，其总体 moment comparison 也没有施加任意磁场。

## 7. 原始目标及后续记录

SR 明确保留
\[
\|h_{5,B}\|_2^2
\le \|S_3^{-1/2}H_{35}\|_{\rm op}^2\,
\|P_{E_3}X\|_2^2
\]
中的真实 cross operator。第一层结论没有控制该一般 cubic/fifth 算符，也没有消去旧 CJ 估计的 \(M^2\)。它的独立-spin 例的 correction 为零，不能作为 \(M^2\) 必需性的下界。[SR，SR18–SR19；REV，§7]

因此本批可以保留新进展作为有明确假设的有限 first-layer 工具，以及 two-point/degree 信息不足以支持 polynomial change of measure 的失败记录。没有据此修改冻结的 NPR 或 DC 主张，没有从 reviewed 标签导入全部旧链，也没有新增原临界非 Gaussian 幅度、full-mask degree tail、应力 Ward 或共形极限结论。
