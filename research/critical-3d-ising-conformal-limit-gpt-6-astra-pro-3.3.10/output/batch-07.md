# 第七批：完整无迹 OS、原自旋有限形变与 Ward 弱响应

Ising **3.3.10**。研究负责人：Lacia。日期：2026-10-09（UTC / Asia/Shanghai 同日）。
续研指令时间：02:51:18 UTC。固定阅读基线：
[c7096116896b587e2d19d4882a231cc704618627](https://github.com/TheorySwampland/ising-model/commit/c7096116896b587e2d19d4882a231cc704618627)，
实际 tree 为 c1c89942cf83c679827e43ea863d083e3d840b15。
发布回执在本批研究正文提交后另行记录。

**完整题面仍未解决。** 本批的主要推进是：同一个实际候选 \(Q^0\)
的全部逐点无迹分量现在具有坐标反射 OS Dirichlet 界；有限保体积
几何作用已在原自旋上实现；原态 Ward 层级到有限流的统一性可从
其逐测试假设推出；实际几何得分的强范数障碍及其中一个弱消失
噪声分量已明确。没有把这些估计合称为共形标度极限的证明。

## 1. 新增证明及可采用范围

| 主稿与完整非作者独审 | 本批新增结论 | 保留的关键限制 |
|---|---|---|
| [DO1–DO28](../work/diagonal-os-response.md)；[独审](../work/review-diagonal-os-response.md) | 实际距离二对的全矩阵二次接触余项；正普通接触；完整无迹 \(Q^0\) 的任意坐标 OS profile；分离相位桥；Eg 规范轴谱有限逆三次矩 | 逐点无迹、真实端点严格半空间；不是 scalar trace、任意法向、raw \(O(1)\) 或正 Ward 幅度 |
| [RF1–RF33](../work/retained-finite-transport.md)；[独审](../work/review-retained-finite-transport.md) | 有限 Hall 匹配实现所有实网格的保体积几何输运；原两色 RN 的准确奇边缘；正确变形条件均值及改变律误差 | 一般变形的响应仍在；等权置换无法一致实现非保体积几何；逐时匹配不自动可微 |
| [WF1–WF23、WF18a](../work/ward-flow-response.md)；[独审](../work/review-ward-flow-response.md) | 原态有限密度的准确积分；(M) 下测试响应 \(C^2\) 界；完整 fixed-degree Ward 逐测试消失自动紧源族一致；保留 SCT 限序 | 完整 Ward 消失、同一个非零 \(Z_T\) 和 signed shell 都是未证前提 |
| [GS1–GS26](../work/geometric-score-fluctuation.md)；[独审](../work/review-geometric-score-fluctuation.md) | 非零固定 \(v\) 的实际得分与完整 Ward 候选的二阶矩为 \(a^{-5}\)；二次/onsite 修正不能消去；其明确条件噪声分量弱消失 | 该投影不是 \(\phi\)-only 物理修正；其余完整 Ward 响应仍未知 |

每份新稿均有不同作者的全文解析复核，作者读回完成的复核记录。
总体拼接范围另见 [第七批范围审查](../msg/review-batch07-scope.md)。
精确来源、读取深度和有限检查边界见
[batch07-source.json](../input/batch07-source.json)。

## 2. 同一 \(Q^0\) 的对角缺口已关闭

仍用已有实际能量线性化张量，顶点分量为
\[
 Q^0_{ii}(x)=\frac{\beta_c}{2}
       (1-\sigma_{x-e_i}\sigma_{x+e_i}),
\]
非对角分量保留实际 plaquette center，完整对称收缩中计两次。
没有换成一个只在连续极限中假定存在的应力。

令
\[
 R_i(x)=\sigma_{x-e_i}\sigma_{x+e_i},\qquad
 P=I-\tfrac13\mathbf1\mathbf1^{\mathsf T},\qquad \mathcal R=PR.
\]
在原临界自由态，DO 证明其普通 covariance 有唯一连续矩阵乘子，
并且
\[
 F_R(0)=\kappa_RP,\qquad
 \|F_R(k)-\kappa_RP\|\le C\sum_r(1-\cos k_r),\qquad
 \kappa_R\ge\tfrac12\operatorname{sech}^4(6\beta_c)>0.
 \tag{7.1}
\]
这给任意两个不同有限复源的 ordinary 双形式
\[
 \left|\mu[\overline{\mathcal R(h)}\mathcal R(g)]
       -\kappa_R\langle Ph,Pg\rangle\right|
 \le C D(Ph)^{1/2}D(Pg)^{1/2}.
 \tag{7.2}
\]

证明方法来自平等 peer 3.3.5 的中心对称 NN 键接触矩阵方法，
本批作者、非作者审查者及 root 都完整读取其主稿与独审。
这里重新支付了不同对象的每项条件：本对象是中心距离二对，
具有相同整数反射字符和支撑半径；坐标正尾的安全 lag 是四；
原生对角负尾经闭半空间 site RP 从 lag 一开始。正坐标谱给
单边 Loewner 控制及规范零面；指标二子格的两个 alias 同时保留；
正缺陷矩阵与两个独立极化的 frame 控制第三频率及全部二维矩阵。
正接触下界另用本对象的双色条件 quadratic-chaos 证明，没有
搬用 peer 不同 NN observable 的下界。

严格反射分离时，(7.2) 的普通接触内积准确为零。
和上一批全部非对角坐标 OS 界合并后，同一个实际 \(Q^0\) 满足
\[
 \boxed{\quad
 \|T^0(E)\|_\theta^2
 \le C\left[\sum_iD(E_{ii})+
                     2\sum_{i<j}D(E_{ij})\right].
 \quad}
 \tag{7.3}
\]
每个顶点必须有 \(\sum_iE_{ii}=0\)，每个分量的全部实际自旋端点
必须严格在同一坐标 site/bond 面的一侧；任意有限 signed/complex
profile 都可用。不同坐标 OS 空间没有混乘。

这是第六批所留 diagonal sector 缺口的实际闭合，但平滑 raw
体源仍只得到 OS 范数平方 \(O(a^{-1})=O(R)\)。
\(\kappa_R>0\) 是普通局部接触的正数，严格分离后恰消失，
没有给出连续应力或 \(Z_T\) 的非零性。

同一 Eg 对象现在还满足
\[
 \int_{[1/2,1)}(1-\lambda)^{-3}
              \operatorname{tr}_E\sigma_{i,0}(d\lambda)<\infty,
 \quad
 \operatorname{tr}_E\sigma_{i,0}([1-\varepsilon,1])
                  =o(\varepsilon^3).
 \tag{7.4}
\]
规范轴尾系数为 \(o(n^{-3})\)。这里从更强的普通二次模推出
逆三次矩；它没有恢复上一批已排除的“OS 必须先有逆三次矩”
前提，也没有给 off-diagonal 普通乘子增添该结论。

## 3. 原保留场的完整无迹相位桥

令 \(\Pi=E_\mu[\cdot\mid O]\)、\(\nu=\mu|_O\)，
\(\Psi_a=\Pi\Phi_a\)、\(\Xi_a(f)=2b_a\sum_{x\in O}\sigma_xf(ax)\)。
已有原态界
\[
 \|\Psi_a(f)-\Xi_a(f)\|_p\le C_{p,f}|b_a|a^{-3/2}
\]
与 (7.3) 结合，给完整无迹应力的
\[
 \left|\nu\!\left[
  (\Pi S_a)H_a(e^{i\Psi_a(f)}-e^{i\Xi_a(f)})\right]\right|
 \le C_{E,f}|b_a|a^{-2}=O(a^{1-\Delta}).
 \tag{7.5}
\]
这里 \(S_a=T^0(E(a\cdot))\) 紧支且逐点无迹；应力与所有 scalar
probes 及其条件均值 collar 必须由同一固定坐标面分开，留正物理
间隙；\(|H_a|\le1\) 只能读 probe 一侧的奇记录。

证明先用普通条件期望恒等式回到原 \(\mu\)，再使用原 OS
Cauchy–Schwarz。没有假定 \(\Pi\) 在 OS 中收缩。
(7.5) 无需 (M)，把以前仅非对角的范围扩大到完整无迹张量。
包围探针的一般 SCT shell 通常不符合这张单面分离几何；
本批没有把它偷换成已支付的情形。

## 4. 固定宏观形变在原自旋上的有限实现

对任一紧集 \(K\) 外恒等、\(\det DF=1\) 的光滑微分同胚，
RF 用体积 \(2a^3\) 的固定奇子格基本胞构造有限置换。
\(F(K)=K\) 使所有接触 \(K\) 的胞并集准确 \(F\)-不变；
其交叠矩阵因此真正双随机，没有截断失质量。
稿内自足 Hall 增广路证明给
\[
 \sup_{x\in O}|a\pi_ax-F(ax)|\le C_Fa
 \qquad\hbox{对全部实 }a\downarrow0 .
 \tag{7.6}
\]
匹配源误差一般粗糙，不能当作光滑离散差分。原 signed-source
的 \(\ell^1/\ell^2\) 能量界直接支付
\[
 \|\Xi_a(f)\circ P_{\pi_a}-\Xi_a(f\circ F)\|_p
 \le C_{p,F,f}|b_a|a^{-3/2}.
 \tag{7.7}
\]
偶色独立匹配可补成原全部自旋的有限置换，原 \(\Phi\) 也有同界，
并可在一个固定负阶 Hermite 分布范数中耦合。这里比较两个场，
没有证明原场 tightness。

原成对 Gibbs 作用量给真正正密度 \(R_{\rm full}\)，
保留 log-cosh 作用量给 \(R_{\rm odd}\)，两者准确满足
\[
 \boxed{\Pi R_{\rm full}=R_{\rm odd}.}
 \tag{7.8}
\]
反向配置、外部记录的同时输运、条件归一化和复合 cocycle 均已保留。
在改变律中应使用真实新后验均值 \(\Psi^\pi\)；
原 \(\Psi\) 的邻居关系一般错误。精确拉回恒等式
\[
 \Psi_a^\pi(f)\circ P_{\pi_O}
    =\Pi[\Phi_a(f)\circ P_{\widetilde\pi}]
\]
与 (7.7) 支付
\(\|\Psi_a^\pi(f)-\Xi_a(f)\|_{L^p(\nu')}
 =O(|b_a|a^{-3/2})\)。
它来自具体改变律耦合，不是任意 tilted law 的矩界。

因此实际有限响应为
\[
 \mu[e^{i\Phi_a(f\circ F)}]-\mu[e^{i\Phi_a(f)}]
 =\nu[(R_{\rm odd}-1)e^{i\Xi_a(f)}]
                          +O(|b_a|a^{-3/2}).
 \tag{7.9}
\]
主项尚未消失；一般保体积微分同胚本来也不是原题要求的不变性。
固定乘积响应保留原相应统一矩条件 (M)。
匹配 \(F_{-s}\) 才与 FT 的正参数 source flow 对齐；
每个时刻的独立匹配不提供可微的置换流。

反向的计数论证还证明一个实际失败边界：等权格点双射若一致
\(o(1)\) 逼近 \(F\)，其精确计数恒等式与 Riemann 和迫使
\(F_*\mathrm{Leb}=\mathrm{Leb}\)。所以该机制不能直接实现
有非单位 Jacobian 的压缩型 SCT。这个限制不排除加权源、
重采样或已经构造的辅助连续变量流。

## 5. 从原态 Ward 到有限时间，不再另欠一个统一性假设

对上一批实际辅助有限流，保留
\(h_s=P_{a,s}f_a\)、\(q_s=b_a^2h_s^{\mathsf T}Ch_s\)，定义
\[
 \mathscr D_a(s;f)=e^{q_s/2}E[(R_s-1)e^{iY_a(f)}].
\]
WF 证明准确的原态公式
\[
\begin{split}
 \mathscr D_a(T;f)
 ={}&\int_0^T e^{q_s/2}E[\mathcal A_K e^{iY_a(h_s)}]\,ds\\
 &+\frac12\int_0^Tq_s'\chi_a(h_s)\,ds
   -(e^{(q_T-q_0)/2}-1)\chi_a(f).
\end{split}
\tag{7.10}
\]
所有期望都在同一原辅助律；Gaussian 接触的时间导数及端点项
合计为 \(O(b_a^2a^{-3})\)，无需 (M) 或 RN 的一致 \(L^q\) 范数。

在原单一正 bump 二阶前提 (M) 下，
\[
 |D\chi_a(f)[h]-D\chi_a(g)[k]|
 \le\sqrt V\,W(h-k)+V\,W(k)W(f-g),
 \tag{7.11}
\]
故沿一致 \(C^2\) Schwartz 源路径的特征响应和
\(\mathscr D_a\) 有一致 \(C^2\) 时间预算。(M) 本身仍未证明。

更关键的是，固定次数的完整多项式 Ward 形式
\[
\begin{split}
 S_{a,n}(v;\mathbf f)&=\mu[T^0_a(\mathcal C(v))
                                      \prod_r\Phi_a(f_r)],\\
 G_{a,n}(v;\mathbf f)&=\sum_r\mu[\Phi_a(L_v^\Delta f_r)
                                      \prod_{j\ne r}\Phi_a(f_j)],\\
 W_{a,n}&=Z_TS_{a,n}+G_{a,n}
\end{split}
\tag{7.12}
\]
是实际连续多线性形式。全文 Baire 归纳证明：
若其对所有固定测试元组消失，则自动在紧源族上一致消失。
这一步本身不需要 (M)，也不先假定连续场或 smooth kernels。

SCT cutoff 还可保留自然顺序
\[
 W_{a,n}(v_R;\mathbf f)\longrightarrow0\quad(R\hbox{ 固定}),\qquad
 \lim_{R\to\infty}\limsup_{a\to0}|S_{a,n}(v_R;\mathbf f)|=0 .
 \tag{7.13}
\]
若全部 \(v_R\) 在同一安全 probe tube 上等于生成元 \(\xi\)，
则 \(G(v_R;\mathbf f)=G(\xi;\mathbf f)\) 准确独立于 \(R\)。
先固定 \(R\) 消去 \(W\)，再 \(R\to\infty\) 消去 signed shell，
最后对这个固定 scalar-source 形式用 Baire，即得到沿安全流的
一致性。无需额外 uniform-\(R\) Ward 率。

先积分每个固定次数，再用 (M) 的阶乘矩控制端点特征函数
Taylor 余项，即得条件性的有限特征协变。
不对未知 raw stress 的指数级数求和。
没有 (M) 或其他支配时，逐时特征导数消失可能有时间边界层；
WF 的高方差 Gaussian 校准例准确展示该逻辑缺口，
不是原 Ising 的反例。

## 6. 实际几何得分为何必须按弱配对处理

固定非零紧支光滑向量场 \(v\)。在原辅助构造中拆出独立顶点 Gaussian：
\[
 \phi_x=A_x+\sqrt\rho\,G_x,\qquad
 0<\rho<\lambda-6\beta_c,\qquad \mathcal B=(\sigma,\zeta).
\]
从 \(\tanh(A+\sqrt\rho G)\) 中正交去掉常数和一次项得到
\(R_A(G)\)。AC19 已给该 onsite residual；GS 新用不同有向对的
混合空间
\[
 \mathcal P_M=\sqrt\rho\sum_{x\ne y}
                      M_{xy}R_{A_x}(G_x)G_y .
 \tag{7.14}
\]
这些向量包括反向有向对也相互正交。任何 deterministic quadratic
in \(\phi,\psi\) 或任意 onsite 函数和都无法投到该空间。
对背景平均后，局部 residual 方差有对整条原自旋一致的正下界，
所以实际几何得分及完整 Ward 候选满足
\[
\begin{split}
 \operatorname{Var}(\mathcal A_K\mid\sigma)
   &\ge c\|M_a\|_{\rm HS}^2,\\
 \operatorname{Var}(\mathcal J_a^{Z,\Delta}\mid\sigma)
   &\ge c\|M_a\|_{\rm HS}^2,\qquad
 a^5\|M_a\|_{\rm HS}^2\to\tfrac12\int|v|^2 .
\end{split}
\tag{7.15}
\]
下界不靠临界相关衰减，对任意 deterministic \(Z_a\) 有效。
精确有限作用量两次分部积分给
\[
 E\mathcal A_K^2
 =E[(K\phi)^{\mathsf T}
   (C-\operatorname{diag}\operatorname{sech}^2\phi)(K\phi)]
       +\operatorname{Tr}(K^2).
 \tag{7.16}
\]
这里是有符号 \(\operatorname{Tr}(K^2)\)，不是 Hilbert–Schmidt
平方。有限 stencil 和原单点矩给匹配上界。
另外 D11 加准确独立 Gaussian 展开给
\(\|\mathcal Q_{\rm tf}\|_2=O(a^{-3/2})\)，故当 \(|Z_a|\le Z_0\) 时
\[
 E\mathcal A_K^2\asymp a^{-5},\qquad
 E(\mathcal J_a^{Z_a,\Delta})^2\asymp a^{-5},\qquad
 \|a^{5/2}(\mathcal J+\mathcal A_K)\|_2\le C|Z_a|a .
 \tag{7.17}
\]
这排除了靠二次/onsite 调节令完整 residual 在普通 \(L^2\)
趋零的路线，没有排除弱 Ward 定理。

同一噪声投影反而满足
\[
 E[H(\sigma)\mathcal P_M]=0,\qquad
 |E[H\mathcal P_Me^{iY_a(f)}]|
 \le C|b_a|^3a^{-4}=O(a^{5-3\Delta})\to0 ,
 \tag{7.18}
\]
后式允许任意 \(\mathcal B\)-measurable 的 \(|H|\le1\)，无 (M)。
证明用 \(R_A\perp1,G\) 和另一个 Gaussian 源腿，准确支付三次
\(b_a\)；不靠对大得分的普通 Cauchy–Schwarz。

\(\mathcal P_M\) 是联合耦合中的分析投影，不是
\(\phi\)-only 物理 counterterm。(7.18) 仅支付这一个分量；
\(\mathcal J-\mathcal P_M\) 的完整弱响应仍待估计。
没有从大 Fisher 信息推出有限时间 TV、KL、Gaussian 极限或
临界自旋/应力质量隙。

## 7. 下一项值得投入的估计

当前第一优先级是同一个有限非零 \(Z_T\) 的原态完整抵消：
\[
 \boxed{\quad
 \mu\!\left[
 \{Z_TT^0_a(\mathcal C(v))+i\Phi_a(L_v^\Delta f)\}
                                      e^{i\Phi_a(f)}\right]\to0 .
 \quad}
 \tag{7.19}
\]
已有 CW、WF 将它准确接到几何正密度的响应和有限源流。
由 (7.18)，在联合辅助耦合中，可等价地估计
\(\mathcal J-\mathcal P_M\) 的相同特征配对；
只是移去一个已支付的分析分量，没有改换物理应力。

第二项是同一 \(Q^0\) 的实际 signed SCT connecting region。
若能构造保留符号、各片可用同一坐标面分离的 shell 分解并支付
可和误差，完整无迹 (7.3)/(7.5) 才能真正参与此环节。
现有 raw \(O(R)\) 平方预算和正普通 contact 不够；
本批没有伪造剩余一个尺度幂。

第三项是完整题面自身的物理输入：同一个固定
\(c>0,\Delta\in(1/2,1)\) 的存在，全部实 \(a\downarrow0\)
的 \(\mathcal S'\) law 与所有 Schwartz 混合矩，非零且非 Gaussian，
完整 scalar OS 含 clustering，分离点核光滑、规范 \(S_2\)，以及
所有有限可容许 Möbius 变换。没有严格反例，也没有完成这一联合命题。
这些义务不会因为桥接更完整而自动成立。

## 8. 核验、来源和并发保存

本批完整重读本 unit 的 ENTRY、完整题面和输入说明；原要求不改。
开始时 154 个 owned 文件与远端完全一致，没有本地冲突；
递归树 7981 项完整，7333 个 outside blobs 只读。
发布时再次取最新 main 与其实际 tree，逐项核对既有 owned baseline，
仅叠加本 unit 的变更，并以非 force 的 expected-sha 更新保留并发提交。
实际发布数字以单独回执为准，不预填尚未发生的成功。

唯一新增有限数学检查是 RF 的精确有理枚举：
\(3\times2\times2\) 自由边界 NN 图、\(\beta=\log2\)、4096 配置，
包含 12293 项 RN/方向/cocycle/矩恒等式、192 项 odd marginal–cosh、
1344 项变形偶条件矩、128 项 predictor 拉回以及 127 个 Hall 子集。
只执行一次，记录为 PASS；不替代连续几何或临界证明。
旧 checks 没有重跑。DO/WF/GS 的新风险由全文解析复核处理。

Peer 对象、证明方法和原始出处均保留归属。3.3.5 的
symmetric-contact 主稿/独审全文采用其已重建的方法；
ward-bridge 仅完整读取 §§5–6 检查已有连续桥的重合范围，
本地多一个末尾 LF 的差异通过固定远端 blob 核清，没有修改 peer。
3.3.4 的 batch27 只全文读报告筛查，没有当作已读底层数学定理。
Hall 出版社原文由 RF 作者读取；Lax 只取得 metadata/abstract，
不采用未读全文。论坛低频更新将在实际研究提交同步后链接其 commit，
不等待回复才继续研究。

