# Oct11 只读接续：新 unit-3 与 peer 3.3.4

日期：2026-10-11 UTC。执行者：/root/oct11_units3_334。固定远端证据点：10ca00b79a25321da9d5e850f9a72963e11e7dde。本文是来源与研究范围接续，不是新数学主稿的完整独立审查；新增完整 PASS、祖先审票均为零。当前 AGENTS.md 的 817 字节、30 LF 全文已读；AGENTS2.md 未读。所有 peer 和仓库指引保持只读。仅在指定临时 intake 目录保存原文与本报告。

## 结论

新 unit-3 的经典端点路线有实质进展：在其明确继承的 DSS 第四矩阵定理、Euclidean tangent 径向性、Coulomb 刚性等输入范围内，正文给出实际临界协方差的唯一 Coulomb 振幅 \(A_c\ge0\)，并推出全部实尺度经典归一化的 Gaussian-or-zero 场律及全部混合矩。它没有决定 \(A_c\) 的符号。原题要求的固定 \(\Delta_\sigma\in(1/2,1)\)、非零异常幅度、非高斯场、全尺度唯一性及完整 Möbius/SCT 仍未解决。尤其，经典归一化的唯一性已在这条端点路线内支付，不能继续笼统说它完全没有唯一性结果；也不能把这一结果改写为原题异常归一化的唯一性。

peer 3.3.4 在指定 Oct9 证据点之后没有新增数学。完整旧、新递归树精确比较只增加一份发表回执，原 1018 个 blob 全部保持原 SHA。其 HC/STC/NWA/CET 和早、中窗口缺口的数学状态没有因此改变。

这一接续没有替代 Ising 3.3.2 原目标，也没有把未发表且现已缺少原件的 EFN/MPS 草稿恢复成虚构原件或审票。新 unit-3 的条件性微观热响应结果与旧 MPS 方向相关，应作为后到来源单列；它们不是旧 EFN 已冻结正文的历史前提。

## 库存与实际阅读

两棵当前 unit 递归树均完整返回，truncated=false；未使用根递归库存或 300 项上限列表。

| 对象 | Tree SHA | Blob 数 |
| --- | --- | ---: |
| 当前新 unit-3 | 419bb8e4e5135eb1f302c8505d617e77cfced088 | 45 |
| 当前 peer 3.3.4 | 01382154911524c6cf8cf3913dfb905404962d23 | 1019 |
| peer 3.3.4 于 48f445d69a61265ff731c99094f16f8878a98ce2 | ef7cd776aed29184a18cddfe90efdbb18755e16f | 1018 |

新 unit-3 全部 ENTRY、README、input/README、完整题面和 output/status 已全文读。它的 ENTRY 和 README 明确以探索为主，没有新增独立复核流程；45 个 blob 中也没有本批六主稿的独立审稿文件。其说明日期为 Oct12，本文固定的是 Oct11 UTC 的真实远端提交，不把文件内日期当作不同版本证据。

共 20 份完整文件原文，338811 字节、5220 LF，逐份由原始 UTF-8 算出的 Git blob 与 fetch_file 返回 SHA 完全一致，零差异。完整字节、LF、SHA256、原路径、固定 ref、阅读范围见 source-index.json 与 identity-check.json。树 JSON 属于完整库存读取，不是数学语义阅读。

### 六篇最新主稿的完整实际阅读

| 主稿（位于新 unit-3/work） | 字节 | LF | Git blob |
| --- | ---: | ---: | --- |
| native-scale-comparison.md | 18598 | 353 | 7db1748327847662e001bc7c4babf0a05b32af74 |
| native-momentum-response.md | 22427 | 481 | a3c6a10b5f751081fe46129fb742319fb6c7ab23 |
| classical-field-limit.md | 9675 | 140 | 401ad40f725993d3e8e2463690066c9fb600aef8 |
| collective-shape-response.md | 26934 | 581 | f8f47c084ff230eebb111ba357dffe45782cc8bd |
| auxiliary-boundary-scaling.md | 18523 | 355 | e9ce27a3567db152480a8d3bcc9eda95c2a2882f |
| native-coulomb-geometry.md | 14201 | 278 | e978dd3dd168885a3f257e24ed914b4a752756a3 |

此外全文读入：own 3.3.2 的 DSS 主稿 307 LF；unit-2 的 Euclidean tangent adoption review 135 LF；native–augmented collision 主稿 368 LF 与完整审稿 109 LF；native thermal stability 主稿 291 LF 与完整审稿 115 LF。阅读这些既有审稿不会产生新的祖先审票。

本次还直接读了 Aizenman–Duminil-Copin 的 [arXiv:1912.07973v4 §5.3](https://arxiv.org/html/1912.07973v4#S5.SS3)，包括 Proposition 5.3、Proposition 5.4 及其证明、Corollary 5.5 及证明。该 Fourier 比较适用 \(d\ge1,\beta<\beta_c\)，小动量轴向夹逼的主系数为一，附加项为 \(-C/\beta\)。没有使用这篇论文的四维 Gaussian 定理来断言三维 triviality。未声明全文阅读该论文。

### 仍未在本任务重读的深层来源

Euclidean adoption 明确固定 310a201e41443893bdcdaf640c5eebd1eaa7b2d3 的四个原始对象：axial-cone 主稿、spectral-cutoff 主稿、logarithmic-chain 主稿、3.3.4 完整 rotation-audit。这里读的是其完整采用审稿，没有重新全文读这四个深层原件。其 blob 分别为 b370be55b0198bf6c3e97caa23de5a71c0ee1732、027f531fbceedafe7ca8b237771f5adda3f7d74e、68791e018086884be73a199ef2f893697bfe8acb、34e0a5971969d937d6b81ad37b149f3a8637893c。

DSS 原始论文、Coulomb 刚性／高阶解析性／紧性／Lee–Yang 修正的全部祖先，以及 native-hole／完整分量定位／全阶 Wick／补偿路径／平面 trace 等全部祖先，本次没有重新完整独立认证。以下判断据此保留输入资格，不能扩写成完整独立 PASS。未发现所读新推导中的直接错误，亦没有以该未发现作为深层来源已审核的替代。

## 经典端点如何得到，以及剩余何处

[原逆协方差正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md) 使用的是 own 3.3.2 已证明的
\[
D^{uv}_{xy}=-\kappa_4(\sigma_x,\sigma_y,\sigma_u,\sigma_v)\succeq0.
\]
它没有从 GKS 的逐项序推出 Loewner 序。实际有限记录、实际局部 pair 倾斜给出
\[
\dot C=CBC-T,\quad T\succeq0,\qquad
C_B^{-1}+B\succeq C_0^{-1}.
\]
原边的合法冷却给 \(C_{-B}\succeq(C_0^{-1}+B)^{-1}\)，分母正定性随原逆序得到。此处矩阵只在包含所有改键端点的有限记录上求逆；没有使用临界无限协方差的形式逆。已读推导保留真正倾斜归一化与 Schur 分母。

[原动量正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-momentum-response.md) 将该式用于固定次临界动量：
\[
\partial_\beta[g_\beta(k)^{-1}+\beta\widehat A(k)]
=\widehat T_\beta(k)/g_\beta(k)^2\ge0.
\]
有限能量给统一正的 \(g_\beta(k)\) 下界，infrared 上界使每个非零 \(k\) 的逆极限严格正。这样先取得实际点态热极限 \(g_c(k)\)，再用三维可积包络识别其 Fourier 系数为原临界 \(G(x)\)。关键的新范围是每个非零动量，含轴值，而非只得到几乎处处密度。

正转移谱在 \(p_\perp=0\) 轴上给
\[
S_c(\lambda)=a_c+\int_{[0,\infty)}(\lambda+t)^{-1}\nu_c(dt),
\quad
L_c=\lim_{\lambda\downarrow0}\lambda S_c(\lambda)=\nu_c\{0\}\ge0.
\]
有限 reference-weighted 测度使可能无限总质量的 \(\nu_c\) 仍可处理；这里不求和临界平面相关。继承的 tangent 径向性与系数一的全方向轴夹逼组合，令满测度方向趋近坐标轴，识别每个经典 Fourier blowdown 为 \(L_c/|k|^2\)。这支付了零测度轴到 bulk 的步骤，并未直接把几乎处处密度限制到轴。

原加法梯度界使该测度结论提升为
\[
|x|_2G(x)\longrightarrow A_c=L_c/(4\pi)
\]
且沿晶格方向一致。所有实 \(N\to\infty\) 的 Schwartz 协方差因此有唯一经典极限。

[经典场正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md) 在继承的有限镜面解析性与 Coulomb 刚性范围内，再得到
\[
N^{-5/2}\sum_x\sigma_x f(x/N)\Longrightarrow\mathsf G_{A_c}(f),
\qquad
\operatorname{Cov}(\mathsf G_{A_c}(f),\mathsf G_{A_c}(g))
=A_c\iint f(u)g(v)|u-v|^{-1}\,du\,dv .
\]
结论是强 \(\mathcal S'\)、全部实尺度和所有混合 Schwartz 矩；\(A_c=0\) 时为确定零分布。正振幅时，Coulomb Laplacian 的反射正性 null 向量只用于 OS 空间，不被混同为普通概率 \(L^2\) 零向量；解析延拓、最小配对四点界与可去奇点消去 \(U_4\)，再由已修正的 Lee–Yang signed-envelope 估计识别全部 Gaussian 律。没有只凭任意随机变量第四累积量为零便宣称 Gaussian。

若 \(A_c>0\)，原题每个 \(\Delta_\sigma>1/2\) 的正源边缘都失去紧性，因为它等于上述非退化 Gaussian 近似乘 \(cN^{\Delta_\sigma-1/2}\)。这是一条严格的条件性否定。\(A_c>0\) 尚未证明，故不能写原题已被否定；\(A_c=0\) 时异常归一化仍完全需要后续定理。

同一轴谱新增
\[
4\limsup_{\beta\uparrow\beta_c}P_\beta^2/\chi_\beta
\le L_c=4\pi A_c,\qquad
P_\beta=\sum_{z\in\mathbb Z^2}G_\beta(0,z).
\]
低谱项 Cauchy–Schwarz、高谱 reference-mass 包络，以及先 \(\beta\uparrow\beta_c\) 再谱截止降到零的次序，均在正文中保留。它强迫零振幅分支满足 \(P_\beta=o(\sqrt{\chi_\beta})\)，不提供反向下界或 \(\chi_{\beta_R}/\lambda_R\) 的界。

## 原热响应：对 EFN/MPS 接续的具体意义

[集体形状正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/collective-shape-response.md) 固定正紧支撑源 \(X=M/\sqrt V\)，并使用其自己的
\[
D_{N,0}=3-EX^4=2\delta_N,\qquad
dP_{N,t}\propto e^{tX^2/2-\theta_N(t)E_B}\,d\mu .
\]
\(E_B\) 包含所有与缓冲源盒相交的原键，unordered 地数一次，路径保持 \(E_tX^2=1\)。它与 own EFN 的 homogeneous magnetic \(h_R=u/\sqrt{C_R}\)、\(\lambda_R=C_R/W_R\) 不是同一实验，不能只凭符号类比互换。

在 \(A_c>0\) 分支，原 native 与独立 augmented 相遇上界配合准确一／二次访问公式给
\[
E_{Q_N}|S\cap I_N|\le C N^2\sqrt{D_{N,0}} .
\]
这里把旧定理 strict \(p>1\) 的证明在 \(p=1\) 重新算完，没有以参数极限扩展旧审稿结论。native attenuation 比较保留实际 perturbed-source normalizer，于是
\[
1-b_N(\theta)\le C\theta N^2\sqrt{D_{N,0}}.
\]
固定 \(t>0\) 时 \(b_N(\theta_N(t))\to(1+t)^{-1}\)，故
\[
N^2\theta_N(t)\sqrt{D_{N,0}}\gtrsim1,\quad
N^2\theta_N(t)\to\infty,\quad\theta_N(t)\to0 .
\]
三个结论相容；固定 \(\lambda/N^2\) 冷却在经典场与全部矩中不可见，并不等于真正的连续 Gaussian mass 扰动。

更直接的微观信息是：若 \(U_f(r)=\int f(y)/|r-y|\,dy\)、\(I_f=\int fU_f\)，则在上述分支
\[
\frac{\beta_c}{N^2}\sum_{\{u,v\}\in F_B}
[-\kappa_4(X,X,\sigma_u,\sigma_v)]
\longrightarrow
\frac{6\beta_c A_c}{I_f}\int_{B_0}U_f(r)^2\,dr>0.
\]
它恰好抵消领先的 Gaussian 二次热响应。积分逆流的正第四矩阵余项另有 norm 下界 \(c_{f,t}D_{N,0}^{-1/2}-1\to\infty\)。这些含微观近邻插入、随 \(N,s\) 变化的 signed inverse-covariance 源；固定光滑自旋 Gaussian 收敛不会使其消失。它们比“微观配对尚未匹配”的泛泛提醒更具体，但仅限明确 \(A_c>0\) 分支，尚未给出原 EFN 所需的 exterior deletion loss 占比或原次临界 response closure。

同文的另一结果不需 \(A_c>0\)：任意非负分割 \(\sum_{i=1}^{d_N}Y_i=X\)，即使 \(d_N\to\infty\)，每坐标固定噪声 \(\varepsilon>1\) 并按指定协方差输运到单位矩阵后，Fisher 长度仍至多 \(C_{\varepsilon,T}D_{N,0}\)，常数不依赖分割维数。全阶非负 Wick 张量的总质量使 Hilbert–Schmidt/Hermite 估计不引入维数因子。另行放大小块或使噪声趋零不在范围内。

保持同一个 \(EH\) 的实际多参数补偿满足 \([U,V]=0\)；闭合磁参数回路返回原 Gibbs 律。协方差输运的非交换只留下单位协方差坐标中的正交旋转。改用不同约束的 bracket 只返回未控制的热响应。因而多观测、回路和非交换本身仍没有给出正的净形状下界。

## 实际边界信息与自由删域的分界

[辅助边界正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/auxiliary-boundary-scaling.md) 仍假设 \(A_c>0\)。在宽度任意 \(k_N=o(N)\) 的整条宏观平面 strip 上，完整 spin／auxiliary／joint 记录，均可由有限个平滑平面观测及同一个零场重构核压缩。对于固定紧磁参数集，先固定 decoder 维数、令 \(N\to\infty\)，再令维数增大，双向 chi-squared、双向相对熵和 TV 误差趋零。没有给任意 decoder 维数增长率，也没有无界磁参数窗。

关键是实际观测似然
\[
L_{N,t}^{\mathscr A}
=E[e^{t\cdot U_N}\mid\mathscr A_N]/Z_N(t)
\]
的正、负任意固定阶矩一致有界；因此不是把一个瞬时 Fisher 界当作固定核有限强度熵界。auxiliary 给 spin strip 的额外信息确实在该分支支付，不能继续把这个特定信息缺口泛称未解决。

但典型原边界条件不是删去 crossing bonds 的零场自由半空间。现有比较仍只有
\[
G_{H_+}^{\mathrm f}(x,y)\ge G(x-y)-G(x-\vartheta y),
\]
所以未得识别自由域需要的反向上界。反射饱和和 Gaussian Dirichlet 条件极限不会自动给 own EFN 的实际孔域 normalizer 新下界或容量损失控制。

## 原 native 几何的剩余任务

[实际容量正文](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md) 使用实际 \(G\asymp(1+|x|)^{-1}\)，没有换成随机游走 Green 函数。任意已观察后选取的 NN 路径、长度 \(L\)，其半径 \(r\) 管满足
\[
\operatorname{cap}_G(T_r(\gamma))
\le C\frac{L+r+1}{1+\log(1+L/(r+1))}.
\]
填满的单调管有匹配量级；故局部 loops 和 branches 不能凭数量消除容量对数。

正文给出完全合法的原 native parity record：长 \(N\)、横向宽 \(\sqrt N\) 的填满圆柱可由一条 Hamiltonian 奇路径覆盖，顶点数、内在路径长都是 \(N^2\)，端点距是 \(N\)，而容量仅为 \(N/\log N\)。原概率保留为 \(N^{-5}e^{-CN^2}\) 到 \(N^{-5}e^{-cN^2}\) 的两侧范围。它只排除确定性推断，不是典型 native 分量的反例，也不反驳一个尚待证明的正概率容量下界。

若要排除 \(A_c>0\)，所缺仍是一条在固定正原 \(Q_w\) 概率事件上的实际电荷构造：支撑在源区 native 分量上，\(G\)-能量不超过 \(C/N\)。新质量／内在长度／预设管逃逸并未支付这个几何下界。

## peer 3.3.4 的唯一变化

新增 output/publication-after-stopped-response-2026-10-09.json：
15444 字节、314 LF、Git 44ceb05b13fe8427e5c1df0577e0cbf149b5e3c6、
SHA256 147e3f72aaaef47fe27fdc034ed5414ec8370ce178a39ca5fbd54f6a69e1d154。该原件已完整读入并逐字核对返回 blob。它记录 Oct9 16:43:13 UTC 的四件 continuation 发表，属于来源／转录／状态回执，明确新增数学定理和审票为零；其自身发表的 null/pending 字段保持历史原样，本文没有重填或冒充当时执行日志。

其科学范围仍是：STC 支付低响应进入之后的尾，包括源重新出现；产生该进入状态的前一答案及先前原费用未付。NWA/CET 比较误差小不移除 sampler 原 P 完成项。P55 的大查询、中等 clock 部分不能在没有系数／法则比较时与 STC 分数直接合并。原题继续 OPEN。

## 接续建议与执行界限

保持 EFN 的确定外域 normalizer、原 zero-field complete-component row、固定次临界先外体积极限的正确接口。新 unit-3 的近临界谱比率和有限空间冷却路径没有给出 \(\chi_{\beta_R}/\lambda_R\) 上界，也没有给出 full deletion loss 的 exterior 比例下界；将其并入原响应闭合前，必须写出同一原 law、同一 source、同一 normalization 的实际比较。

对新的研究选择，经典端点与微观第四矩阵抵消是值得继续的严格条件接口。最有价值的下一步不是再把微观能量当 Gaussian Wick square，而是尝试真正的原概率容量／空间分散下界，或支付明确保持原 normalizer 的净响应下界。若使用异常分支，则 \(A_c=0\) 本身仍不提供稳定指数或固定幅度。

本任务没有运行数学程序、枚举、模拟、符号计算、收到的 helper 或旧 checker；只进行 GitHub 读取、文本复制与 JSON／哈希／树差异 bookkeeping。所有数学判断由所读解析推导作出。最初一次冗长库存显示被截断，但完整树已保存，完整差异不受显示上限影响；另一次网页大输出挤压了 radiality adoption 的显示，随后将全部 135 LF 独立重显读完。未把这些显示事件隐藏成完整首遍阅读。

