# Independent full review of Gaussian comparison for the original pair Gram matrix

Unit **Ising 3.3.10**，第 15 批，2026-10-12 UTC。  
非作者审查者：**/root/critical_screen / Lacia**。  
主稿唯一新证明作者：**/root / Lacia**。

**结论：PASS，适用于冻结版本的 GG1–GG27、全部正文与完整六自旋算术证据。没有必需的数学或文字修改。**

该结论认可固定窗口、原网格上的定量比较，以及在另加 GT10 时的反向判据。M0、正非 Gaussian 幅度、原 signed retained-stress 向量的控制、GT27 与完整共形标度极限仍未支付。该审稿不把条件性比较改成这些未证前提。

## 1. 精确审查对象、独立性与阅读覆盖

### 1.1 冻结身份

审查开始时从本地实际字节重新计算下表的 Git blob、SHA256、字节数和换行数，与父任务冻结清单逐项一致。三个文件均 CR = 0、末尾 LF。

| 对象 | Git blob | UTF-8 字节 / LF | SHA256 |
| --- | --- | --- | --- |
| [主稿](gaussian-gram-response.md) | d906e8b786728b20bac4894ff3d1e52024768598 | 27763 / 618 | a9425fadfaa5a4413c01e764afa0e7df077f76b2812b767bd21ad6a81b75e932 |
| [精确算术程序](../code/check_gaussian_gram_ladder.py) | 5c47909029f6f72eb9d80c569f8f2e9aa5d4c146 | 4069 / 116 | b704f85eaed221aa58554fe12b432a6eb408982c1b7210187dfb1f96134843b8 |
| [作者实际输出](gaussian-gram-ladder-check.json) | 5ef3a8805ec1c0553b78a2ee21929cf58efd144a | 2295 / 192 | 049e366ed11fff240f152da79c6d942028010d3c351c08153314c64674fceaf7 |

冻结清单 /workspace/scratch/85835e247d5d/batch15-gg-freeze.json 已完整阅读。主稿全部 618 LF 按 1–206、207–412、413–618 连续读取；程序全部 116 LF、输出全部 192 LF 连续读取。没有把提纲、搜索片段或状态标签当作正文证明。

本批基线仍为 main 130f3e61688ddd472afa8d188106836ecd306800。本 unit 的 ENTRY 472 LF、input/problem.md 18 LF、input/README.md 23 LF 及 repository guide 30 LF 均在本批完整读过，具体版本已记入 [来源筛查](../msg/batch15-critical-screen.md)。没有读取 AGENTS2 内容。

### 1.2 非作者资格与写入边界

本分支先完成同行来源筛查，随后才收到上述 GG 冻结版本。此前没有阅读 GG 草稿或向根节点提供 GG1–GG27 的推导。来源筛查中的旧定理、路径和适用范围不是本稿新证明贡献；其他并发分支的研究亦未用作本稿输入。

本审查独立展开矩阵、重新核算尺度和组合系数，并用 cycle cosets 核对六自旋证据。没有重跑作者程序或旧 checker；主稿、程序、输出、导航与发布文件均未修改。仅保存本审稿；另按父任务要求修正了来源筛查中一个 NEC blob 的多余字符，该更正不涉及任何数学证明。

## 2. 原对象与全部符号条件：GG1–GG7

### 2.1 归一化和正探针

主稿使用原临界零场 NN 自由态，以及原 mesh set \(\mathcal A\) 上的同一组非零实 \(b_a\)。\(s_a=b_a^2a^{-3}\) 正好等于 GT 的 \(d_a\)，没有更换源场归一化。M0 是一个非负平台测试的二阶上界；不是该归一化已经存在的结论。

M 的固定网格绝对收敛证明适用于 g 及所有有限 W 的包络。因此 GG3 可保留全部有序四标签，包括所有碰撞，先在每个实际 a 上完成求和，再讨论网格极限。M13 的有限 labelled-current 配对递归给 \(D_4\ge0\)，而 Jensen 与 M9/M15 给

\[
 0\le \varepsilon_a(g)
 \le2[\mu X_a(g)^2]^2
 \le2\mathfrak M^2W(g)^4.
\]

这里 \(\varepsilon_a(g)\) 是未除方差的实际第四亏损。只有 normalized Binder 下界、没有相应方差下界时，不能据此取得正 \(\varepsilon_a(g)\)。

\(b_a<0\) 不影响偶次矩和 \(s_a\)；调用 scalar Lee–Yang 时，原自旋反演将其在分布上改成正号。稿件没有假定 signed 任意源也具有 Lee–Yang 零点性质。

固定的 g 处处严格正，只用于固定紧集上的 \(\kappa=\min_{D_*}g>0\)。这是 GG12 的合法常数；当反射面或 SCT 半径趋于无穷时，\(\kappa\) 可以趋零，稿件正确保留了固定窗口限制。

### 2.2 真正的反射形式和任意 pair 协方差

在自由有限对称盒上，合法 bond 反射的跨面因子可按非负系数展开为两半的平方配对；site 反射可先条件于平面自旋，再取两半的镜像平方。由此得到实际 NN RP。固定有限局部观察取自由外盒极限后，这个二次型不等式保留。因此 \(\mathsf C_a\) 与 \(\mathsf K_a\) 的半正定性来自原状态，未借用新的 Gaussian 或删图状态。

另一方面，半正定性本身不能保证每个矩阵元非负。主稿另给 arbitrary-pair GKS 的有限 current 证明，确实填补了这个位置：

- 固定带标签副本的联合多重图 N，其总 boundary 为 \(A\triangle B\)。
- first-color boundary 取 S 时，若每个连通分量对 S 的奇偶条件不满足，分配数为零；若满足，则该仿射 parity fiber 的大小与 S 无关。
- \(S=A\triangle B\) 总可行，取第一色为全部 N 即是一种解；\(S=A\) 的分配数至多等于它。
- 每个带标签着色的共同权重是 w(N)，其计数恢复实际两 current 权重，故 \(Z_AZ_B\le Z_{A\triangle B}Z_\varnothing\)。

除以 \(Z_\varnothing^2\) 即得任意有限偶自旋积的 covariance 非负。重复物理标签按 parity 消去，固定局部自由极限保留该不等式。这个证明不要求 A、B 各自是 NN 边；不能用 DS 的 NN 限定来代替它。

对 \(e=\{u,v\}\)、\(f=\{x,y\}\)，反射不变性给
\(G(\theta u,\theta v)=G(u,v)\)。把实际 centered covariance 展开，恰得

\[
 \mathsf K_a^{\rm G}(e,f)-\mathsf K_a(e,f)
 =s_a^2D_4(\theta u,\theta v,x,y).
\]

M13 给该差的逐元下界零；刚核对的 GKS 给
\(\mathsf K_a(e,f)\ge0\)，于是得到 GG7 的逐元上界。该推导没有遗漏内部 pairing，也没有把两个无关上界相减。

## 3. 无序去对角压缩的 factor \(1/2\)：GG8–GG9

在 ordered tensor space 上，
\(\mathsf L=(\mathsf C\otimes\mathsf C)(I+\mathsf S)\)。
\(\mathsf C\succeq0\)，且 tensor factor swap 与 \(\mathsf C\otimes\mathsf C\) 交换。因此 \(\mathsf L\) 在对称张量上的 eigenvalues 是 \(2\lambda_i\lambda_j\)，\(i\le j\)，在反对称子空间上为零。

对无序 distinct pair 的 isometry

\[
 J\delta_{\{u,v\}}
  =\frac{\delta_u\otimes\delta_v+\delta_v\otimes\delta_u}{\sqrt2},
\]

直接计算四个 ordered entries 得

\[
 \langle J\delta_e,\mathsf L J\delta_f\rangle
 =2\{\mathsf C(u,x)\mathsf C(v,y)
           +\mathsf C(u,y)\mathsf C(v,x)\}.
\]

所以 GG9 的
\(\mathsf K^{\rm G}=\frac12J^*\mathsf LJ\)
完全正确。这里的两倍并不能通过“对称张量”一语省略。

J 的像是坐标意义下的 off-diagonal symmetric subspace，一般不在 \(\mathsf C\) 的特征基中保持不变。因此 \(\mathsf K^{\rm G}\) 是压缩矩阵，其谱一般不是完整的 \(\lambda_i\lambda_j\) 列表。原 Ising 中 \(\sigma_u^2-1=0\)，而 Gaussian 对角平方的中心化变量不为零；把后者补回会改变实际 GT source space。正文和后续谱计数均没有作这种补回。

主稿的有限 Gaussian 解释也正确：原有限自旋 covariance 是正半定矩阵，可定义同 covariance 的 centered Gaussian 向量；其按 \(s_a\) 归一化的 centered quadratic reflection Gram 恰为 \(\mathsf K^{\rm G}\)。此构造不要求原场已经有 Gaussian 极限或 covariance 收敛。

## 4. 原 sampled M0 的尺度核算：GG10–GG14

### 4.1 只使用本次实际网格

对 \(L=\lfloor1/a\rfloor\)，平台 \([-2,2]^3\) 中每个 \(\|z\|_\infty\le L\) 的位移有至少 \(ca^{-3}\) 个可保留自旋 pair。因此

\[
 \chi(L)\le C\mathfrak M\,a^3/b_a^2.
\]

固定几何的跨面距离至少 \(c\eta/a\)。选择固定
\(0<c_\eta\le1/2\) 后，\(m=\lfloor c_\eta/a\rfloor\le L\)，且小 a 时 m 正且与 \(a^{-1}\) 可比。MMS 给

\[
 \|z\|_\infty\ge m
 \ \Longrightarrow\
 G(z)\le G(me_1)
 \le C m^{-3}\chi(m)
 \le C_\eta\mathfrak M\,a^6/b_a^2.
\]

中间一步通过 \(\|w\|_\infty\le\lfloor m/3\rfloor\) 的至少 \(cm^3\) 个格点核对：\(\|w\|_1\le m\)，故 \(G(w)\ge G(me_1)\)。没有使用临近未采样网格，没有插值，也没有假设 \(b_a\) 的幂律窗口。

### 4.2 维数抵消的每一因子

由 \(s_a=b_a^2a^{-3}\)：

\[
 \max_{u,x}\mathsf C_a(u,x)\le C_\eta\mathfrak M a^3,
 \qquad
 \max_{e,f}\mathsf D_a(e,f)\le C_\eta\mathfrak M^2a^6.
\]

\(|I_a|\le C_Da^{-3}\) 给 \(\operatorname{tr}\mathsf C_a\le C\mathfrak M\)。对角 entry 的比较和正压缩给

\[
 \operatorname{tr}\mathsf K_a
 \le\operatorname{tr}\mathsf K_a^{\rm G}
 \le\frac12\{(\operatorname{tr}\mathsf C_a)^2
                         +\operatorname{tr}(\mathsf C_a^2)\}
 \le C\mathfrak M^2.
\]

这里第一步只比较对角 entry，不是声称
\(\mathsf K_a\preceq\mathsf K_a^{\rm G}\)。

为核对 GG12，对每个无序 pair 固定一个 orientation。映射
\((e,f)\mapsto(\theta u,\theta v,x,y)\)
给 GG3 的一个有序四标签子和；不需要先删除其他 labels。所有项非负，且四个 g 因子至少 \(\kappa^4\)。关键比率是精确的

\[
 \frac{s_a^2}{b_a^4}=a^{-6},
 \qquad
 \sum_{e,f}\mathsf D_a(e,f)
 \le\kappa^{-4}a^{-6}\varepsilon_a(g).
\]

于是

\[
 \|\mathsf D_a\|_{\rm HS}^2
 =\sum_{e,f}\mathsf D_a(e,f)^2
 \le(\max_{e,f}\mathsf D_a(e,f))
                      \sum_{e,f}\mathsf D_a(e,f)
 \le C\mathfrak M^2\varepsilon_a(g).
\]

这正是 GG13。即使矩阵有 \(O(a^{-12})\) 个 entries，也没有额外维数因子；使用的是非负源和与最大 entry 的乘积，而非把每个 entry 的小量直接乘全部维数。

\(\|\mathsf D_a\|_{\rm op}\le\|\mathsf D_a\|_{\rm HS}\) 后得到正文的 operator 估计。M0 的上界常数严格正，因为非空小网格、\(b_a\ne0\) 和非负平台的对角贡献已给正方差；所以 GG14 中除以 \(\mathfrak M^2\) 合法。GG14 提供的是“若已证正固定窗口差，则得到正实际第四亏损”的条件性 amplitude certificate，未建立该正差。

## 5. 谱计数和 retained stress 的真实边界：GG15–GG17

对同维实对称矩阵，任意单位向量二次型改变至多 \(\delta_a=\|\mathsf D_a\|_{\rm op}\)。使用同一族子空间取 min–max，可逐个比较排序 eigenvalues，得到
\(|\lambda_j(\mathsf K_a)-\lambda_j(\mathsf K_a^{\rm G})|\le\delta_a\)。

严格 cut 计数的端点已核对：

\[
 N_{\mathsf K_a}(t+\delta_a)
 \le N_{\mathsf K_a^{\rm G}}(t)
 \le N_{\mathsf K_a}(t-\delta_a),\qquad t>\delta_a.
\]

再对 \(\frac12\mathsf L_a\) 的压缩使用同一 variational argument，才得到 GG16 的 product-eigenvalue 上计数。由于 threshold 正，反对称零 eigenvalues 不贡献。这是上比较，没有给 compressed Gaussian eigenvectors 的张量表示，也没有给实际 retained dimension 的下界。

在固定窗口，GG13 确实使
\(\varepsilon_a(g)=o(a^2\zeta_a^4)\)
成为
\(\delta_a=o(a\zeta_a^2)\)
的充分条件。只知道 \(\varepsilon_a(g)\to0\) 不给这个速率。即使误差相对 threshold 很小，sharp projector 仍可能跨过无谱隙的 cutoff；正文用 scalar matrices t 与 \(t+\delta\) 和 strict-cut convention 的反例正确。

GT 的实际 stress vector 是
\(t_e=s_a\mu[T_a^0(H)E_e]\)。
GG 没有比较这个 vector 与任何 Gaussian vector，没有控制其 source derivatives，也没有把复杂的原 tensor 用正矩阵元替换。旧 GT29 的 block-positive rank-one 例子足以说明 trace、entry scale 和小 retained rank 不能单独支付 stress pairing。该旧例并不声称 Ising realization，正文对它的引用范围准确。

每个反射窗口都有自己的 OS space；单窗口谱扰动不能跨不同平面拼成一个新 OS 向量。固定半径的比较也不交换 GT27 所需的 mesh-first、radius-second 限序。

## 6. 六自旋真实 NN 反例与代码：GG18–GG20

### 6.1 图和两个精确展开

代码生成的 sites 是 \(\{0,1\}\times\{0,1,2\}\times\{0\}\)，按 Manhattan 距离一取得七条边，正好是两条三点竖边链和三条横 rung。反射为 \((x,y,z)\mapsto(1-x,y,z)\)，是合法 bond 反射。source basis 只含左边三个 sites 的 01、02、12，无 ordered diagonal 变量。

在 \(t=\tanh\beta=1/2\) 时，cycle space 的维数为 \(7-6+1=2\)。两个四边 squares 及其六边 symmetric difference 给 even polynomial

\[
 P(t)=1+2t^4+t^6,\qquad P(1/2)=73/64.
\]

对每个所需 source parity，选一个固定边集代表后与四个 even subgraphs 作 symmetric difference，得到以下五个 primitive numerator。这个算术核对独立于运行代码：

| 多项式 | 在 t = 1/2 的值 |
| --- | --- |
| \(p_1=t+t^3+2t^5\) | 44/64 |
| \(p_2=2t^2+t^4+t^6\) | 37/64 |
| \(p_3=3t^3+t^5\) | 26/64 |
| \(p_4=t+2t^3+t^7\) | 97/128 |
| \(p_5=t^2+3t^4\) | 28/64 |

cross two-point matrix 的 numerator 是
\(\begin{pmatrix}p_1&p_2&p_3\\p_2&p_4&p_2\\p_3&p_2&p_1\end{pmatrix}\)；
内部三个 correlations 的 numerator 是 \((p_1,p_5,p_1)\)；
four-spin reflection matrix 的 numerator 是
\(\begin{pmatrix}p_2&p_3&p_5\\p_3&p_5&p_3\\p_5&p_3&p_2\end{pmatrix}\)。
全部除以同一个 P，正好得到 GG18 及其后 four-spin 矩阵。

程序的另一展开按所有 64 个 spin configurations 求和。因为 \(e^{2\beta}=3\)，相对于共同常数的 Gibbs weight 正好为 \(3^{\#\mathrm{agree}}\)。其 partition 有独立恒等式

\[
 Z_{\rm integer}
 =2^6(e^\beta\cosh\beta)^7P(1/2)
 =2^6\,2^7\,\frac{73}{64}=9344.
\]

与 JSON 的整数值一致。两个循环都保留全部 parity masks；程序在输出 true 之前实际 assert 全部 64 个归一化 parity correlations 相等。审查核对了算法而没有声称重新运行 128 / 64 枚举。

### 6.2 centered 矩阵和负方向

例如 \(\mathsf K_{01,01}\) 的分子为
\(37\cdot73-44^2=765\)，
\(\mathsf K_{01,02}\) 为
\(26\cdot73-44\cdot28=666\)，
中间对角为 \(28\cdot73-28^2=1260\)。

Gaussian entry 的 denominator 先是 \(146^2=4\cdot5329\)：
\((88\cdot97+74^2)/4=3503\)，
\((88^2+52^2)/4=2612\)，
\((88\cdot74+52\cdot74)/4=2590\)，
\((74^2+52\cdot97)/4=2630\)。
于是得到完整 GG19 三个矩阵，与 192 LF JSON 每个对应分数一致。

对 \(v=(1,-3,1)\)，deficit numerator 的二次型是

\[
 2\cdot2738+9\cdot1352+2\cdot2522-12\cdot1924
 =22688-23088=-400.
\]

所以 \(v^\top\mathsf Dv=-400/5329<0\)，尽管每个 entry 严格为正。

两个 Gram 的 positivity 也不是浮点 eigenvalue 的判断。真实 NN RP 已保证它；还可直接核 cross C 的反对称 eigenvalue 分子 36 与对称块 determinant 2628 均正，实际 K 的反对称 eigenvalue 分子 657 与对称块 determinant 212868 均正。Gaussian K 的 positivity 随 tensor compression 再得确认。

此例是在三维格点中嵌入的有限自由 NN 图、一个明确非临界参数上的例子。它充分否定由一般 Ising sign 与 RP 推出的 universal \(\mathsf K\preceq\mathsf K^{\rm G}\)，但没有证明原无限临界模型的 \(\mathsf D_a\) 必定有负 eigenvalue。正文多处保留了这一范围；最初四循环需要加入 diagonal 变量的失败方案也如实记录，没有拿来作为 GT 反例。

## 7. 反向判据的共同可积控制：GG21–GG24

反向部分新增的输入是原模型的逐点幂界及同一纯幂归一化：

\[
 b_a=ca^{3-\Delta},\qquad 1/2<\Delta<1,\qquad
 G(z)\le C_G(1+\|z\|_\infty)^{-2\Delta}.
\]

它可以作为直接条件保留；只有 M0 在全部充分小实网格上成立且 \(b_a\) 是此固定纯幂时，Bubble Theorem 4.1 才提供该点态界。对 arbitrary sparse mesh set，GG10 的 sampled-radius 推导不能被用于填补所有中间半径。主稿正确区分了两者。

把所有四标签的非负原子质量铺到 \(a^{12}\) 体积的 product cells 后，密度总质量仍精确等于 \(\varepsilon_a(g)\)。逐点 Wick bound 给

\[
 b_a^4a^{-12}=c^4a^{-4\Delta},\qquad
 G(x_i-x_j)\le C a^{2\Delta}
                  (a+|ax_i-ax_j|)^{-2\Delta}.
\]

两个 covariance 恰好抵消 \(a^{-4\Delta}\)。同一分配 cell 内有
\(|y_i-y_j|\le C(a+|ax_i-ax_j|)\)，所以 GG23 的连续 singular majorant 是上界，方向没有反转；即便 \(x_i=x_j\) 也成立。固定 \(a\le1\) 的 Schwartz envelope 在 cells 内统一成立。

每个 Wick summand 分成两个二变量积分。对角附近 \(2\Delta<3\) 保证局部可积，远区由 N > 6 的四个衰减包络控制。因此得到一个真正的 \(H\in L^1(\mathbb R^{12})\)，同时控制尾部和接触，而不是只在 separated points 上成立的估计。

对任意固定 q > 0：

1. 先选固定大 cube，使任何 sampled point 出 cube 的总质量低于 q/2。product cell 相对 sampled point 的位移至多固定倍 a，选 cube 时留出一层固定余量即可。
2. 再选固定 η > 0，使任意两个 first coordinates 相差不超过 \(8\eta\) 的 tuple 总质量低于 q/2。相应 cells 落在宽度增大 \(O(a)\) 的 coordinate-tie bands 内；先取 η、再取 a 足够小后，Lebesgue absolute continuity 可应用。
3. 极限的 tie sets 是有限个 \(\mathbb R^{12}\) 中的 null hyperplanes。H 可积排除了质量集中其上，不需先有连续 limiting correlator。

这比仅删掉全部 pair diagonals 更强且恰当：中位面选择要求四个 first coordinates 都不同。共同可积 majorant 支付了这个更大的例外集合。稿件未把“有限 a 上有 density”误当成 uniform integrability。

## 8. 中位面、原反射网格与六种标签分配：GG25–GG26

保留下来的每个 sampled tuple 都在固定 cube 内，四个 first coordinates 的相邻排序差超过 \(8\eta\)。在第二和第三之间选取 spacing 至多 η 的固定有限网格点 h，可保证每侧恰两个点，并与平面距离至少 \(2\eta\)。这个构造只用坐标排序，不要求 conformal 几何或先存在连续场。

每个 h 的非负紧支撑 \(f_h^\pm\) 可以覆盖对应紧部分上的 g，并让支撑离平面至少 η。取最近 legal bond plane h_a，其误差不超过 a/2。一个固定有界左侧集合 D_h 可同时包含左测试支撑以及所有充分小网格下右测试的真实反射；与平面保持固定 \(\eta/2\) gap。因此 GG4 的真实窗口确实涵盖所有所需 sampled sites，没有把 h_a 换成连续 h 后省掉 stencil 位移。

GG25 的 coefficient vectors 满足

\[
 \|\alpha_{a,h}\|_2^2
 \le2a^6\left(\sum_u |f_h^-(au)|^2\right)^2\le C_h,
\]

右侧 \(\beta_{a,h}\) 同理；反射是一一对应的合法 lattice map。无需对 D_h 的边界作 Riemann regularity 假设。

矩阵行标签经 \(\theta\) 到右侧，列标签留在左侧，所以顺序必须是
\(\beta^\top\mathsf D\alpha\)，主稿顺序正确。每个 unordered pair 的系数有一个 2，故

\[
 s_a^2(2a^3)(2a^3)=4b_a^4.
\]

这恰好恢复左右各两个 distinct labels 的四种内部 orderings；没有多出的 source denominator，也没有漏一个 factor 2。该 pairing 与限制左右各自内部标签 distinct 的完整有序源和相等，不是与包含对角的全部四源和相等。所有 good tuples 已经满足此 distinct 条件。

四个正式标签中选哪两个落左侧共有 \(\binom42=6\) 种。D4 对四标签对称，且每侧测试相同，使这六个扩大的源和相等。对多个平面求和可以 overcount；项非负，所以这个方向只使 upper bound 更宽。加入先前少于 q 的 discarded mass 后确得

\[
 \varepsilon_a(g)
 \le q+6\sum_{h\in\mathcal H}
                     \beta_{a,h}^{\top}\mathsf D_{a,h}\alpha_{a,h}
 \le q+C_{q,g}\sum_{h\in\mathcal H}\|\mathsf D_{a,h}\|_{\rm op}.
\]

D4 不半正定不妨碍最后一步：任意实矩阵都有
\(|\beta^\top D\alpha|\le\|\beta\|_2\|D\|_{\rm op}\|\alpha\|_2\)；
pairing 的非负性来自 entries 和非负系数，而不是 PSD。

同一个 q 先固定 cube、η、有限窗口列表及其常数，随后才取原 mesh limit，再取 q ↓ 0。这正是 GG26 所需的量词，不能改成任意 q(a) 或移动支撑的均匀估计。

## 9. 等价性、Lee–Yang 复用与正替代：GG27

在 M0 与 GG21 下：

- 一个固定处处正 g 的实际第四亏损趋零，通过 GG13 给每个固定窗口的 HS 差趋零。
- HS 差趋零给 operator 差趋零。
- 所有固定 separated coordinate-reflection windows 的 operator 差趋零，通过上述固定 q 的有限分解，再 q ↓ 0，给同一 g 的第四亏损趋零。

反向的窗口类必须是 GG4 的全部此类固定窗口。只有六个特定 distant SCT caps 趋零不满足该前提；主稿明确没有作此缩减。

LY 的复用与这三项完全同 mesh、同 \(b_a\)、同原 covariance。为核对新接口，本轮重读 LY43–433，包括非负 scalar Lee–Yang 输入、offset polarization、compact cutoff、所有固定 Schwartz 矩、entire sources、Hilbert Gaussian comparison 和非 Gaussian converse。LY 当前版本与上批已完整独立审过的 v2 之间，实际完整 diff 只有开头状态增加九行，数学正文逐字不变。

特别地：

1. 高阶 signed mixed cumulants 的消失通过正 offset probes 取得，不假定它们本身有 Lee–Yang 零点性质或高阶逐点固定符号。
2. 任意 Schwartz 测试不必被特定 g 的常数倍控制；先在固定 compact cutoff 上使用 g 的正下界，再用 M0 的 W-tail 移除 cutoff。
3. 每个 a 的 Gaussian comparison \(\gamma_a\) 使用同一 \(Q_a\)。LY 在 \(E_0=H_{2,s}^*\)、\(E=H_{3,s+1}^*\)，s > 3，构造 bounded trace covariance 和共同 tightness；没有先假设 \(Q_a\) 收敛。
4. bounded-Lipschitz 距离只在 LY 指定的共同 Hilbert realization 中调用；没有把它任意改成所有 S′ 距离的数值界。
5. 等价判据是 Gaussian approximation，不证明 covariance limit、全网格唯一 Gaussian law，更不证明非零性。

若沿某序列有 \(\varepsilon_a(g)\ge\varepsilon_0>0\)，固定 \(q=\varepsilon_0/2\) 后，有限列表中的 operator norms 的最大值有正下界。常数可以依赖固定的 model/power 参数、g、\(\varepsilon_0\) 及由它们选出的窗口，不能跨 g 或半径宣称统一。

有限 pigeonhole 只给至少一个固定窗口在一个 subsequence 上保留该下界，不给同一窗口在每个小 mesh 上都保留它。GG27 的文字准确表达了这一区别。对于原目标 moment class 中已给定的非 Gaussian limit，LY21 保证每个固定处处正 g 的实际第四亏损为正，因此确有上述必要谱证书；这不是证明该非 Gaussian limit 或正证书存在。

## 10. 祖先、primary 来源和实际范围

以下当前文件身份经本地字节核算，均 CR = 0。完整阅读与有限采用区分如下：

| 输入 | 当前 Git blob | 字节 / LF | 本次实际读取与采用 |
| --- | --- | --- | --- |
| [GT](gram-stress-response.md) | 83a6ad842895e50aa3177008988a791f42a38f09 | 31551 / 737 | 全部正文，分 1–250、251–500、501–737；合并显示截断的 ending 以 676–737 完整补回。采用实际 basis、normalization、trace、threshold、vector 和未付 GT27 的范围。 |
| [GT 完整独审](gram-stress-response-review.md) | aaac12113c6867fe16cc714a7ad9d6b58502aa68 | 16144 / 325 | 全部 1–325；未以旧 PASS 标签替代本次计算。 |
| [M](moment-transfer.md) | 7bb8d3ce97680dc8e090ef863e077c9bf85d811e | 10791 / 250 | 全部 1–250；同网格整数平移、labelled-current 配对、碰撞、固定 a 绝对收敛和高矩均重新核对。 |
| [Bubble](bubble-from-spin-normalization.md) | eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f | 13714 / 305 | 全部 1–305；新 GG 使用的是单尺度 count、MMS 与完整 Theorem 4.1。未给该稿更远 finite-star / Ward 祖先作第二次全审。 |
| [LY 当前主稿](lee-yang-history-criterion.md) | d52eeb0590d7eadca6c9d28e588f1c6ee11d5e0a | 28233 / 584 | 当前 v2→published 完整 diff；本轮 operative 43–433 全文；上批原 v2 575 LF 已完整独立审阅，数学未变。 |
| [LY 完整旧独审](lee-yang-history-criterion-review.md) | 09acccac95c138aa1a1711ad480c4e07e76401fc | 29564 / 598 | 本分支上批完整审查记录，未改；这不是本批新增的一票 LY 审查。 |
| [SP](source-pair-response.md) | eb56daf5ed8006712e83bbf71421c4c724e27535 | 29306 / 677 | 上批完整主稿与独审已读；当前身份无变化，本轮未无新证据重复全读。GG 的 D4 sign 另由已全读 M13 自足支付。 |
| [SP 独审](source-pair-response-review.md) | e2d647a73b325e4c644873a479074b35169c437a | 32230 / 652 | 同上；不从 GG 扩充 SPν 的 query、q、source law 或 variance denominator。 |
| [DS](deletion-stability-response.md) | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | 26842 / 656 | 本轮只核当前身份，未重新读 DS 正文。GG 的 arbitrary-pair 下界有本稿完整有限证明，未使用 DS 的 NN-only 结论作跨对象替代。 |

GT 的旧数学 freeze 为 eb4bc3c50dbe1e14e845cf8885db0672a2379b7b，31043 B / 729 LF。本轮直接比较 /workspace/scratch/85835e247d5d/batch13-gram-stress-proof-freeze.md 与当前 GT 的完整 diff，确认只有开头状态增加八行，Sections 0–8 未变。LY 的旧数学 freeze 为 25483c6fff153f1bc9fcbee25b72687d334b751c，27710 B / 575 LF，其完整 status-only diff 也已独立核对。

primary MMS 输入取固定的 [Duminil-Copin–Panis 2404.05700v2](https://arxiv.org/html/2404.05700v2)，2025-01-10。本批来源筛查已完整读其 HTML 39–142，包括原 NN 自由态和 norm convention；本次又定位并读取脚注 1 的精确轴单调性及 \(\ell^1/\ell^\infty\) MMS 公式（HTML 63）。这是原稿需要的外部模型输入。新 near-critical lower bounds 和更高维结论不是 GG 的输入；本审查不声称全读 DCP 全文或原 MMS 论文。

LY 所用 Newman 1975 的完整提取文本与 scalar 产品/高斯判据，在本分支上批独立审稿中已实际核对；此次未重新下载或重复全审该原文。当前 GG 没有增加新的 Lee–Yang 版本或 signed-source 假设，故沿用已核的相同 classical 输入。原始 finite RP 和 GKS 的实际几何/组合证明已在本审稿第 2 节核算。

来源筛查中的 AF、SR、FCC 及其他并发新稿不在 GG 的 operative 输入链中。特别是不能把 SR 的 NN 单键界当作本稿 arbitrary-pair 的依据，也不能把 FCC 的正核证书消失当作原应力或本稿正谱差的证据。

## 11. 修改要求与最终边界

没有必需的数学、代码或正文文字修改。主稿保存的四循环失败记录、未采用检索、截断补读与固定版本说明，均与当前证明范围相容。代码与输出只支持有限反例；一般 GG13 和 GG26 的证明来自解析与组合核对，不依赖数值实验。

作者应完整阅读本审稿后，按实际冻结对象记录审查结果。后续 status-only 或发布操作由父任务处理，本分支不修改主稿。

本次认可的新增成果为：在原 sampled M0 与 MMS 下，单个固定正探针对实际无序 pair Gram 的 Gaussian 比较给出无维数损失的 HS 界；加上原逐点幂界，全部固定 separated reflection windows 精确检测该探针亏损及 LY 的 whole-field Gaussian approximation。

以下内容依然未证：原题 M0 纯幂归一化；正非 Gaussian 幅度或正固定窗口谱差；signed stress vector 与 GT27；带完整 source derivatives 的 Ward 控制；共同有限非零应力归一化；全实网格唯一性、光滑离对角核、聚类、OS 到完整有限可容许 Möbius / SCT 的闭合。该 PASS 不替这些前提作担保。

