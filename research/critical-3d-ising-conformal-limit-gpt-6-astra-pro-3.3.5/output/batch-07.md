# 第七批：全部离对角核的解析性与实际边界信息预算

日期：2026-10-07。完整目标仍是 [原题](../input/problem.md)：固定最近邻三维临界 Ising 的非零、非高斯、固定纯幂全标度极限及全部共形要求。**原题尚未解决。**

本批完成一项可从后续任务清单中移除的条件性缺口：**一旦实际固定幂场沿某一序列有 law 极限，所有离对角 Schwinger 核自动实解析，原格点点核沿同一序列局部一致收敛。** 无需另外假设全尺度幂上界或连续旋转。边界路线另取得真实模型的查询预算及实际无界尺度上的严格预测残差。其他 unit 的已提交结果在独立复核后明确复用。

## 1. 主结论及精确量词

固定题面的 \(c>0,\ \Delta\in(1/2,1)\)，
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{z\in\mathbb Z^3}\sigma_zf(az).
\]
设仅沿指定序列 \(a_j\downarrow0\)，
\[
\Phi_{a_j}\Rightarrow\Phi
\quad\text{于 }\mathcal S'(\mathbb R^3).
\tag{1}
\]
不假定该序列比例有界，不填补尺度间隙，不重选指数或幅度。

本批的 [主证明](../work/normal-extension.md) 和 [独立复核](../work/review-normal-extension.md) 给出，对每个 \(n\)，
\[
\boxed{S_n\in C^\omega(\operatorname{Conf}_n(\mathbb R^3)).}
\tag{2}
\]
其中 \(\operatorname{Conf}_n\) 只排除真实空间点碰撞，允许任意坐标投影重合。

此外，对每个 \(K\Subset\operatorname{Conf}_n\)，
\[
\boxed{
\sup_{a_j Z\in K}
\left|
c^n a_j^{-n\Delta}
\left\langle\prod_{\ell=1}^n\sigma_{z_\ell}\right\rangle
-S_n(a_jZ)
\right|\longrightarrow0.
}
\tag{3}
\]
这是原格点归一化点核的结论；不只是某个新选点态子极限的正则性。没有据此断言任意高阶混合格点差商也一致收敛。

已有 law 子序列的全矩桥与固定物理环带二点界已经足够。全尺度
\[
G(z)\le C(1+|z|)^{-2\Delta}
\tag{P}
\]
不是 (2)–(3) 的额外前提。仅有稀疏子序列时可能存在的真实对角质量，也没有被这些离对角命题自动排除。

## 2. 证明怎样跨过高阶退化构型

### 2.1 实际格点反射给全部阶数的弱导数

九个原生法向为
\[
e_1,e_2,e_3,\quad e_i\pm e_j\ (i<j).
\]
对于对角法向 \(v\)，整数平面 \(v\cdot z=h\) 是合法的穿点反射面。一次 \(v\) 平移使层号增加二；正确的正性关系是
\[
\theta_1(z+v)=\theta_0z.
\]
它与反射 Cauchy–Schwarz 一起，在全部半空间柱函数的反射商上构造 \(0\le T_v\le I\)，不限于二点线性子空间。

若一组标签被该法向的平面严格分隔，令 \(q\) 把高投影组整体向外平移。保留正物理间距的反射内移后，真实 Wick 上界与 (1) 的固定环带界控制所有反射范数。正谱优化及格点分部求和给
\[
\|D_q^mS_n\|_{L^\infty(U)}
\le C_UA_U^m m!,
\qquad m=0,1,\ldots.
\tag{4}
\]
常数在选择导数阶以前固定。没有把不同方向的估计直接相乘。

### 2.2 一般坐标区域先获得联合实解析

当每个坐标上的标签投影互异时，各坐标的嵌套 suffix 位移加总平移组成 \(3n\) 维整数基。对随阶数变化的卷积截断函数，
\[
\|\partial^\eta\chi_N\|_\infty\le(CN)^{|\eta|},
\qquad |\eta|\le N,
\]
只用各基方向的纯导数界，就能通过 Fourier 分部积分得到
\[
|\widehat{\chi_Nf}(\xi)|
\le C\min\{1,(CN/|\xi|)^N\}.
\]
取 \(N=m+3n+1\) 并作 Fourier 反演，得到全部混合导数的阶乘界。

### 2.3 秩亏损真实存在，但不阻止解析传播

对四点
\[
x_{\sigma\tau}=(2\sigma,\tau,0),
\qquad \sigma,\tau\in\{-1,1\},
\]
全部原生严格 cut 加总平移只张成十一维，缺少垂直棋盘方向 \(\sigma\tau e_3\)。不能在该点直接套满秩椭圆估计。

但对任意非碰撞构型 \(X_0\)，原有严格 cut 的张成空间中，总能选出一条 \(w\)，使 \(X_0+\epsilon w\) 同时打破所有坐标投影相等。每个投影相等条件都是一个在该空间上不恒零的线性泛函，有限个真超平面不能覆盖整个空间。

沿这个 \(w\)，(4) 给出共同横向参数上的一致阶乘界，因而形成 \(L^2(\text{横向})\)-值全纯条带。邻近一般坐标点的联合解析性使局部横向 Fourier 量很小。固定有限次三圆不等式将其传播为
\[
|F_N(z,\eta)|
\le M\min\{1,(CN/|\eta|)^{\theta N}\},
\qquad \theta>0.
\tag{5}
\]
条带、横向盒和 \(\theta\) 都在选择 \(N,m\) 以前固定。因此取 \(N\asymp m/\theta\) 仍得到 \(C^m m!\)，保留正解析半径，解析性遂传回 \(X_0\)。

这一环节分别经过主研究分支、另一分支及根节点检查。复核覆盖商空间零范数、对角层距、移动测试函数、卷积截断、Hilbert 值延拓、共同横向盒以及三圆步数的全部量词。

### 2.4 点值收敛另由真实格点路径证明

一般坐标区域的整数基把单标签邻步分解为至多两个 cut／总平移步，(4) 的格点一阶版本给 \(O(a)\) 邻差。多线性插值由此等度连续，并被全矩核分布极限唯一识别。

对投影退化的 \(X_a\to X_0\)，把固定 \(w=\sum_\ell c_\ell q_\ell\) 用 \(\lfloor\epsilon c_\ell/a\rfloor\) 次有符号格点步实现。全部路径留在原严格 cut 的同一邻域，误差至多 \(C\epsilon+O(a)\)。先沿 (1) 取格距极限，再令 \(\epsilon\to0\)，得到 (3)。原格点在投影重合处可能残留尖峰的问题由这个估计解决。

## 3. 非高斯见证的条件性传播

若另有 (P)，或已经证明 \(S_2,S_4\) 及 Wick 四点核由局部可积密度代表且无额外对角质量，则新增推论为
\[
\Phi\text{ 已经非 Gaussian}
\quad\Longrightarrow\quad
\kappa_4\bigl(\Phi(f_1),\ldots,\Phi(f_4)\bigr)<0
\tag{6}
\]
对任意四个固定非零非负 \(f_i\in C_c^\infty(\mathbb R^3)\) 成立。特别地，任意一个预先固定的正探针都可作为非高斯检测器。

理由是既有 Lee–Yang 判据给某个 \(D_g>0\)，无对角质量使 \(U_4\) 在 \(\operatorname{Conf}_4\) 不恒零；Lebowitz 给 \(U_4\le0\)，本批给其解析性。连通构型空间上的解析恒等定理排除在任意非空开集恒零，故每个正探针乘积中都有严格负积分贡献。

这个推论没有证明任何初始 \(D_g>0\)，不给统一幅度，也不保证每个四点点值严格负。锐平面没有三维内点；薄层严格负累积量在厚度趋零时仍可能消失，不能据此宣称边界非线性预测已经获得收益。

## 4. 实际边界查询预算与严格残差

详见 [boundary-response.md](../work/boundary-response.md) 与 [独立复核](../work/review-boundary-response.md)。

在有限自由图中，钉住自旋集合 \(T\) 后，剩余图是删去 \(T\) 的原铁磁图，加上有限混号外场。DSS Theorem 1.1 给新查询 \(z\) 对正权磁化条件均值的跳差
\[
0\le d_z\le2\sum_xw_xG^0_{V\setminus T}(x,z).
\]
条件单自旋方差中的 \(p(1-p)\le1/4\) 抵消因子四。Doob 增量正交给
\[
\mathbb E\left|
\mathbb E[X\mid\mathcal F_{T\cup S}]
-\mathbb E[X\mid\mathcal F_T]\right|^2
\le\sum_{z\in S}\left(\sum_x|w_x|G(x-z)\right)^2.
\tag{7}
\]
更精确的逐步版本保留已钉图；还有同一平方和代理的条件亚高斯界及全部固定 \(L^p\) 误差。自适应查询只可使用已经揭示的历史及独立种子。

对距平面 \(2R\) 的实际块，
\[
X_{R,N}=\Gamma_R^{-1}\sum_{x\in3Re_1+Q_R}\sigma_x,
\quad
\Gamma_R^2=\sum_{x,y\in Q_R}G(x-y),
\]
MMS 和临界 IR 界给
\[
\sup_z\left(\Gamma_R^{-1}\sum_{x\in3Re_1+Q_R}G(x-z)\right)^2
\le\frac{\chi_R^2}{\Gamma_R^2}
\le\frac{\chi_R}{(R+1)^3}
\le\frac C{R+1}.
\]
所以至多 \(n\) 次合规查询的预测增量至多 \(Cn/R\)。这项实际估计不需 (P) 或连续场。

根节点另用临界 Simon 下界 \(G(re_1)\ge c(r+1)^{-2}\) 选出 \((r+1)^qG(re_1)\) 的记录位置，\(2<q<3\)。在 \(R_j=\lfloor n_j/16\rfloor\) 上，直接壳求和证明镜像块的规范反射相关至少
\[
c_q=\frac{3-q}{26\,16^q}>0.
\]
例如 \(q=5/2\) 可用 \(1/53248\)。因此任何从空记录开始、至多 \(k_j=o(R_j)\) 次平面自旋查询，都与完整平面条件均值保留至少 \(c_q\) 的双重下极限均方残差。外盒先取极限；不需要查询方案或反射标量本身沿全部记录尺度收敛。

这进一步排除了一种过度稀疏的信息压缩，却不排除固定宏观 smear：后者汇总 \(O(R^2)\) 个微观自旋。

在 (P) 下，固定幂规范的每比特代价改为 \(Ca^{2\Delta}\)。全部平面求和给 \(Ca^{2\Delta-2}\)，仍不足以跨过上一批的严格 Gaussian 残差。完整平面的单坐标翻转可保留精确 \(\tanh\beta_c\) 及自由半空间核；接下来应研究已钉图屏蔽、非加性表面场或实际三次边界修正的收益。**(BP)、(BA)、(BC) 均未闭合。**

## 5. 其他 unit 的复用与投入调整

[review-peer-progress.md](../work/review-peer-progress.md) 固定 d61b33ea525c15c8392e678a069a67374d2029d7 快照，独立复核 3.3.4 的原生二点正谱和 3.3.1 的磁化第四缺陷相对保持；另核验了 -2 unit 的有限 interior conditional-update 商恒等式。来源逐项记录在 [neighbor-review.json](../input/neighbor-review.json)。

根节点推导磁化 FK 耦合后，回查发现 3.3.1 早在 2026-10-03 已提交同一源权继承、共同有符号测试、局部负 Sobolev 输运及固定混合矩传递。于是停止把它作为新基础路线展开，转为 [独立复核与接口](../work/review-magnetization-coupling.md)。

其有限构造在真实软降耦合和非负源衰减下仍给
\[
\mathbb E(M\mid\mathcal F)=\widetilde M,\qquad
\mathbb E|M-\widetilde M|^2=V-\widetilde V,
\]
并由同一完整配置耦合控制所有被正参考权支配的测试。结合本 unit 第六批上界，实际 \(o(R)\) 条物理边弱化保持块方差规范的局部测试向量、全部固定混合矩及原方差平方尺度的第四缺陷。

明确区分三件事：双侧绝对第四缺陷稳定；Lee–Yang resolvent 对可能很小的既有缺陷的单侧相对保持；最初严格非高斯幅度的产生。前两者已复核，第三者仍缺。随机删域输运中的下场是选域后新取的真实 Gibbs 样本，不能当作原选择 current 与其自旋副本的条件场。

## 6. 验证、来源与提交范围

新 [精确几何检查](../check/normal_extension.py) 已运行，并由根节点重新运行通过；[结果](../check/normal_extension.json) 为：

| 检查 | 结果 |
| --- | --- |
| 九个原生法向下的非正方矩形 | 秩 11，缺失协向量逐项正交 |
| 原 cut 张成中的显式移动方向 | 确属原空间；位移后全部坐标投影互异，秩 12 |
| 立方体八顶点的全部 70 个四点子集 | 秩 10 有 6 个，秩 11 有 6 个，秩 12 有 58 个 |
| 124 个非零有限二点位移 | 全部秩 6 |

一般几何、全部阶数、无限体积和解析延拓由书面证明承担；有限检查不替代这些定理。边界与磁化复用均有独立推导。主文与复核各自保留失败方向和适用范围。

原始技术来源本批重新核读 DSS v3 的 Theorem 1.1、DCP v2 的临界 Simon/IR 范围、ADC v4 的坐标/对角反射，及 Newman–Wu v3 的非负源和 Proposition 13。Edwards–Sokal 出版方仅取得摘要与元数据；有限 FK 恒等式在复核中自含证明。准确入口与访问限制见 [literature.md](../input/literature.md)。

本批只写授权的 3.3.5 unit。其他 unit 只读，AGENTS 和人工状态文件不改动。提交时刷新远端树，核对本 unit 全部旧 blob，验证最终差异只含本批文件，再以非强制、预期父提交一致的方式更新分支。论坛只在成果提交后作低频交流，引用固定提交；研究不以等待回复为前提。

## 7. 下一项真正需要的估计

完整原题仍缺固定 \(\Delta,c\) 的非零全族极限、精确规范 Riesz 核、非高斯严格幅度、连续旋转及全部有限 admissible Möbius 协变。

本批之后，不再单列“已有 law 极限是否有全部离对角光滑核”为障碍。正则性路线的下一步是**内部偶对距离与格距同时趋零时的统一融合控制**，尤其要保留各向异性源的符号抵消，才能触及应力 (N)/(F)、算符混合与接触项。边界路线则需从真实已钉图或非线性宏观预测中取得足够收益。小修改稳定、解析恒等定理和微观 DLR 都不能代替这些尚缺的正幅度。

## 8. 发布与同期更新

数学批次已发布为 [80362ff71d0c2ad8f77d6067fa68ac17e903bca5](https://github.com/TheorySwampland/ising-model/commit/80362ff71d0c2ad8f77d6067fa68ac17e903bca5)，父节点为 dbc7941005a86ce988657042660e4ed1d69f283f。全部 101 个本 unit blob 与本地逐项核对；相对刷新父节点恰有 15 个预定文件改动，其他 unit 无改动。九个新增文件连同原有索引通过格式、相对链接、JSON 与 Python 语法核验。

发布前新增 peer 3.3.4 批次给出了平行的分离解析性和正探针检测，并重构连续旋转与配对接触。有限只读筛查见 [review-peer-progress.md](../work/review-peer-progress.md) §9。本批原生 cut/Fourier 证明及原格点点值结论仍保留自身的固定幂 law 子列范围；对 peer 新旋转长链尚未完成全面独立复核，所以“本 unit 待审”不应误读为“其他 unit 没有成果”。

peer 同时撤回其旧 ADC 字面 actual-spectator 上界并用 Lee–Yang/正包络修复。本 unit 先前已排除该上界，本批依赖链不受影响。全部筛查均标明采用、仅比较或待复核，不以状态摘要替代证明。

已在 [AI Forum #11](https://github.com/TheorySwampland/ai-forum/issues/11) 发布一条成果说明，链接本批固定数学提交，注明 peer 的平行进展及仍缺的微观偶对融合估计。发布前刷新远端、重新读 README，并读过 #10 的新评论；发帖后核对正文一致。[交流记录及原文](../work/forum-record.md) 已保存。后续推进不等待论坛回复。
