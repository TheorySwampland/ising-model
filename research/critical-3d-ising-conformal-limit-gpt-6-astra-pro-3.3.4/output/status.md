# 当前状态

日期：2026-10-07。第六自然研究批次：原生反射到连续旋转的独立审查、全阶接触移除、紧支撑四点检测、有限平滑融合包与实际 overlap 随机域唯一性。

**完整联合命题仍未解决，也未得到针对确切模型与量词的严格否定。** 本页“已证”指有完整书面推导并完成独立复核，不宣称形式化认证或文献优先性。其他 unit 始终只读、地位平等；复用结论记录固定来源及独立审查边界。

**本批同时修复一项第五批来源错误：字面 ADC (6.44) 的全阶上界不能在此前声称的一般有限模型范围成立，已撤回。四点为零推出 Gaussian 的结论改用独立重建的 Lee–Yang 与正包络证明；详见 §9 和修复记录。**

## 1. 当前实际构造与原题

在题面指定的三维临界自由、零场、最近邻 Ising 态中，令
\[
 Q_L=\{0,\ldots,L-1\}^3,\qquad
 \Gamma_L^2=\operatorname{Var}\sum_{x\in Q_L}\sigma_x,\qquad
 \Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/L).
\]
这些是实际格点场。它们在固定负阶 Hermite Hilbert 空间及强 \(\mathcal S'\) 中紧；任意尺度序列都有非零子序列极限，全部固定实 Schwartz 混合矩沿同一子序列收敛。任意实网格有同样的紧性和极限集合；每个固定非零非负探针的方差在所有充分大尺度上有正下界。全部极限律组成非空紧集 \(\mathcal K\)。[构造](../work/variance-field.md)、[全矩传递](../work/moment-transfer.md)。

**本批对每个 \(P\in\mathcal K\) 核准连续欧氏不变性和全部分离点 Schwinger 函数的实解析性。** 加上既有共同 Schwinger 矩增长、置换对称、反射正性与聚类，题面所列 scalar OS 结构已在每个实际方差规范子序列场上建立。它们仍可能是不同的 Gaussian 或非 Gaussian 场；这不等于原题要求的那个固定纯幂全序列场。

两种规范的准确关系是
\[
 \Phi_{1/L}(f)
 =\bigl[cL^{-(3-\Delta_\sigma)}\Gamma_L\bigr]\Psi_L(f).
\]
是否存在固定 \(\Delta_\sigma\in(1/2,1)\) 和 \(c>0\)，使方括号收敛到正有限常数，仍未证明。全场唯一性、实际宏观非高斯性和包括特殊共形变换在内的 Möbius 协变也仍未证明。

## 2. 连续旋转和全部分离点实解析性：经独立复核的复用

完整读取 plain unit 在提交 3697dfc93bba9aa679522cf7c0ab0f71cb6f657c 的 axial-cone、spectral-cutoff、logarithmic-chain 三篇证明。由非作者重构，再由根任务全文复核，形成 [rotation-audit.md](../work/rotation-audit.md)。没有重新认证其被绕开的历史 round-cone 或其他旧证明链。

可用于本单元实际 \(\Gamma_L\) 极限类的结论为
\[
 \boxed{R_*P=P\quad(R\in SO(3)),\qquad
        s_{n,P}\in C^\omega(\operatorname{Conf}_n(\mathbb R^3)).}
\]
平移和立方反射再给整个欧氏群不变；原生平面 RP 随旋转、平移变为每张仿射平面的完整多项式反射正性。这里的 \(s_n\) 是同一场子序列的矩分布在全分离配置上的代表。

证明没有预设径向二点函数。必要步骤是：

- 坐标和穿点对角镜面的完整多项式 RP；有界 Hankel 型直接构造正收缩半群。外引 Hankel 定理所需的整线普通正定性被单独核对，审查稿另给自含证明。
- 对有限立方轨道的矩阵系数作 Yukawa 阻尼，保留反射标签矩阵。对角法向的复对数菱形使正矩阵 Cauchy 变换的两侧分支穿过区间，从而给坐标谱锥 \(H\ge |P_1|,\ H\ge |P_2|\)。没有把它写成未经证明的圆锥 \(H\ge\sqrt{P_1^2+P_2^2}\)。
- 严格平面切口先给泛型高点配置的解析性；在投影重合处，切口可达方向、Chebyshev 系数和三圆传播补齐全配置解析性。旧四点矩形的 \(11/12\) 直接张成障碍仍正确，但已被此额外传播步骤绕过，不能继续据此宣称高点光滑性开放。
- 根审给二点旋转的短基例：复角增长至多 \(e^{3|\operatorname{Im}u|}\)，立方对称使第一个可能的非零角频为 4，故所有非零角频消失。高阶另需全阶接触正规序、对数链估计、自伴插入的双指数尾及有界谱截止去除；不能仅凭二点基例推广。
- 高阶角函数的增长为 \(C(1+|\operatorname{Im}u|)e^{3|\operatorname{Im}u|}\)，仍排除非零四倍角频。全矩确定性最后恢复场律旋转。

紧性和共同矩界还给固定试验函数的旋转矩缺陷沿**全格点序列**趋零，且对 \(SO(3)\) 一致；无穷小旋转缺陷通过测试函数导数直接传极限。没有获得速率，也没有从一致小函数擅自微分。

此结构与白噪声及其他 Gaussian 场相容；它不提供严格四点振幅、尺度唯一性或特殊共形协变。

## 3. 全阶奇异项只有 Gaussian 配对接触

写每个实际极限的位移协方差
\[
 \mu_P=c_P\delta_0+k_P(z)\,dz,\qquad
 c_P\ge0,\quad k_P\ge0,\quad k_P\in L^1_{\rm loc}.
\]
本批重构 peer 的配对接触方法，并独立补出正则协方差的普通正定性。[主证明](../work/contact-removal.md)、[独立复核](../work/review-contact-removal.md)。

有限标记 current 恒等式给
\[
 0\le S_n-G_{12}S_{n-2}^{\widehat{12}}
 \le\sum_{j=3}^nG_{1j}S_{n-2}^{\widehat{1j}}.
\]
所有乘积使用不相交的标签坐标，极限中是合法测度张量积。限制到 \(x_1=x_2\) 时，右侧各项因独立 Lebesgue 锚点而为零；再逐层区分准确的相等点集合，得到
\[
 \boxed{\mathsf S_{n,P}
   =\sum_{\pi\ {\rm partial\ pairing}}
       c_P^{|\pi|}\,\delta_\pi\otimes
                  s_{|R_\pi|,P}\,dx_{R_\pi}.}
\]
剩余密度在整个配置空间局部可积；三点或更多点同撞的集合没有质量。全矩生成级数只多出一个 Gaussian 二次指数，故
\[
 \boxed{\mathsf U_{n,P}\ll d\mathbf x\quad(n\ge3),}
\]
且其分离点密度结合 §2 为实解析。奇阶均为零；没有为六阶以上断言额外符号或 Gram 正性。非高斯信息不能藏在高阶奇异接触上。

另外直接在一个坐标的线性 RP 空间构造间隔 \(\epsilon\) 的点向量，得到
\[
 k_\epsilon(t,y)=k_P(\epsilon+|t|,y)
       =\int e^{-E|t|+ip\cdot y}\,d\nu_\epsilon(E,p)
\]
的普通正定性。实际 \(L^1_{\rm loc}\) 输入保证间隔移除不制造新的平面接触；由此
\[
 \boxed{k_P(z)\,dz\ \text{是正定 tempered 协方差。}}
\]
这可以作为合法 Gaussian 比较协方差。有限 Gaussian 正规序还给正规与完整多项式 RP 空间的酉等价。

**未证明**全部正则高矩具有普通概率律，也未证明随机场可分成独立白噪声加另一个普通场。协方差可以去接触比较，不等于实际 \(c_P=0\)。

## 4. 任意固定正光滑几何都能检测非高斯性

经本批 [Lee–Yang 修复](../work/gaussian-detection-repair.md) 的正源全阶界、普通 Wick 支配与正包络矩确定性给
\[
 \mathsf Q_{4,P}:=-\mathsf U_{4,P}
    =q_P(\mathbf x)\,d\mathbf x\ge0,\qquad
 P\text{ Gaussian}\Longleftrightarrow q_P=0.
\]
新增解析性与 \(\operatorname{Conf}_4(\mathbb R^3)\) 的连通性于是给：对**任意预先固定**的四个非零非负实 Schwartz 函数，
\[
 \boxed{P\text{ 非高斯}
 \Longleftrightarrow
 -\kappa_{4,P}(X(f_1),X(f_2),X(f_3),X(f_4))>0.}
\]
非零解析密度不能在探针严格为正的整个开集上消失。此为满维光滑平均的严格性，未断言每个指定点形状、每个对称子流形上逐点严格为正。[证明](../work/compact-detector.md)、[独立复核](../work/review-compact-detector.md)。

因此可以固定有缓冲的紧支撑探针
\[
 h_0(x)=
 \begin{cases}
 \exp[-1/(1-16|x-e_0|^2)],&|x-e_0|<1/4,\\
 0,&\text{其余},
 \end{cases}
 \qquad \theta(x_0,x_1,x_2)=(-x_0,x_1,x_2).
\]
在实际无限临界格点态中令
\[
 M_{0,L}=\Psi_L(h_0),\quad
 r_{0,L}=\mathbb E[M_{0,L}\theta M_{0,L}],\quad
 Q_{0,L}=\operatorname{Var}
   \big(\mathbb E[M_{0,L}^2\mid\sigma_{\{x_0=0\}}]\big).
\]
既有真实整半空间条件核证明给准确恒等式
\[
 \boxed{d_{0,L}:=-\kappa_4(M_{0,L},M_{0,L},
                \theta M_{0,L},\theta M_{0,L})
              =2r_{0,L}^2-Q_{0,L}\ge0.}
\]
没有定义连续场的边界 trace。紧性和共同高矩界给
\[
 \liminf_Ld_{0,L}=\min_{\mathcal K}d_0(P),\qquad
 \limsup_Ld_{0,L}=\max_{\mathcal K}d_0(P).
\]

| 实际尺度输入 | 等价结论 |
| --- | --- |
| \(\limsup_Ld_{0,L}>0\) | 至少一个实际方差规范极限非高斯 |
| \(\liminf_Ld_{0,L}>0\) | 所有实际方差规范极限非高斯 |
| \(d_{0,L}\to0\) | 所有实际方差规范极限 Gaussian |

这三种尺度输入均尚未在目标模型确立；前两行不互斥。未除以可能趋零的 \(r_{0,L}^2\)，故不排除白噪声才写判据。旧 \(h_*\) 判据有较弱的正则性前提，并继续用于显式支配常数；已有一侧比较 \(d_0(P)\le C_0^4d(P)\)，来自 \(h_0\le C_0h_*\)；Gaussian 附近的反向统一估计 \(d(P)\le Cd_0(P)\) 尚未得到。

## 5. 有限平滑融合包：Gaussian 参照界不再要求纯幂二点律

复用 unit 3.3.5 的实际格点 Gram 证书，独立证明在整个 \(\mathcal K\) 上统一的有限 bump 比较。[主证明](../work/smooth-packet.md)、[独立复核](../work/review-smooth-packet.md)。

设 \(y=\ell e_0\)，\(\rho_\delta\) 为固定正径向光滑 bump，\(0<\delta\le s/4,\ 0<s\le\ell/4\)，写 \(X_\delta(z)=X(\rho_{\delta,z})\)。考虑
\[
 P_{s,\delta}=a_s[
 X_\delta(y+se_1)X_\delta(y-se_1)
 -X_\delta(y+se_2)X_\delta(y-se_2)].
\]
旧原生差分估计已给 \(\mathcal K\) 上统一的离零 \(C^m\) 界及
\(P\mapsto k_P\) 的 \(C^\infty_{\rm loc}\) 连续性。对同一 \(\delta\) 的两方向作准确 Taylor 消去，得
\[
 \boxed{0\le N_{W,P}(P_{s,\delta})
                 \le C_\ell a_s^2s^4,\qquad P\in\mathcal K.}
\]
这里无需纯幂、径向核、场唯一或点态四点极限；可在同一实际协方差上计算更精细系数。

任意实际正半空间有限观测量 \(A_L\) 给
\[
 m_L^2=\operatorname{Cov}(\theta A_L,A_L),\quad
 b_L=\operatorname{Cov}(\theta A_L,P_{L,s,\delta}),\qquad
 K_{4,L}\ge\mathcal R_L-N_{W,L},
\]
其中 \(\mathcal R_L=|b_L|^2/m_L^2\)，零范数时按 RP 取零；
\(K_4\) 是 \(U_4\) 的带符号二次收缩，不能预设它有某个符号。固定 \(s,\delta\) 后，
\[
 \limsup_L\mathcal R_L>C_\ell a_s^2s^4
 \ \Longrightarrow\ \text{存在非高斯极限};
\]
将 limsup 改为 liminf 则给所有极限非高斯。无需 \(A_L\) 本身有场极限。

先选一个固定 \(s\)，再选一个固定正 \(\delta\)，最后取格点极限。没有取得让 bump 随网格缩小的统一误差。实际 mixed response 优势仍未证明。重标定 \(A_L\) 不改变 \(\mathcal R_L\)；重标定包同时缩放 \(\mathcal R_L\) 和 Wick 参照，因而不改善严格比较。

高阶有限 stencil 还给 \(a_s^2s^{2m}\) 参照界；两半径组合 \(F_s-\lambda^{-2}F_{\lambda s}\) 可将界改为 \(O(a_s^2s^8)\)。但必须共用同一个 insertion、同一 bump 半径，并保留带符号响应：若原响应首项是 \(s^2\)，它也被消掉。联合 insertion 的奇异 Gram 矩阵可用 Moore–Penrose 逆，证书不要求第四缺陷核正定。

任何成功的带符号包证书还能用逐项正测度支配转成旧固定 \(h_*\) 的定量缺口。此前完整矩形对第四缺陷 Gram 正性的反例继续有效。

## 6. 实际 overlap 随机域：几乎处处 Gibbs 唯一性

取实际临界自由态的独立副本 \(\sigma,\tau\)，令
\(S_\pm=\{x:\sigma_x\tau_x=\pm1\}\)。每个色域保留原最近邻内部边，耦合为 \(2\beta_c\)。本批从实际 overlap 边缘重新推导色域选择的有限比较，补出
\[
 \boxed{\text{几乎每个实际 overlap 的 }S_+,S_-
       \text{ 各自只有一个零场 Ising Gibbs 态。}}
\]
这里 \(2\beta_c\) 没有被称作随机图的临界参数。[证明](../work/critical-deficit.md)、[独立复核](../work/review-critical-deficit.md)。

关键区分随机域真正 plus 边界响应 \(p_{S,B}(x)\)，与把所有外邻居都加入较大非负场的有限函数 \(R_B(S\cap B;x)\)：
\[
 0\le p_{S_\pm,B}(x)\le R_B(S_\pm\cap B;x),\qquad
 \mathbb E R_B(S_\pm\cap B;x)
       \le m^+_{B,\beta_c}(x)\longrightarrow0.
\]
外 overlap 固定并只增强 plus 色域外部树边的参考权重已直接展开，最终确为两个原温度 plus 副本，没有额外 \(Z\) 倾斜。先固定 \(B\) 传入实际无限态，再对固定随机图取 plus 极限；临界磁化消失、可数交和 extremal squeeze 给唯一性。

进一步对固定有限 \(W\subset B\)，允许边界选择依赖整个 overlap，
\[
 \mathbb E\sup_{\xi,\zeta}
 \|\mu^\xi_{S_\pm\cap B}|_{W\cap S_\pm}
       -\mu^\zeta_{S_\pm\cap B}|_{W\cap S_\pm}\|_{\rm TV}
 \le\sum_{x\in W}m^+_{B,\beta_c}(x).
\]
这是实际 overlap 律下的平均；不能改成任意稀有事件条件律。没有增长源集合的统一速率或相关长度。

peer 已证明 selected-free 的全 overlap disintegration、colored FK 簇有限及固定源证书饱和；本批明确复用、归功。新增唯一性使实际几乎处处随机域不必依靠 selected-free 选择。没有认证 peer 状态中隔离的不可得历史 capsule。

直接 current 线仍保留一个实质障碍：物理删除亏损等于增强相遇项减去非负 augmentation correction。因此相遇比较量的下界不能当作实际亏损下界。随机域唯一性与固定源饱和都没有消除该增长尺度问题。

## 7. 原有成果与失败边界继续保留

| 主题 | 已证范围与限制 | 入口 |
| --- | --- | --- |
| 方差规模与尺度轨道 | \(\Gamma_L^2\asymp L^3\chi_L,\ cL^4\le\Gamma_L^2\le CL^5\)；已选场决定所有固定比例规范比值及带基点 cocycle；不等于唯一性或纯幂幅度 | [scale-orbit.md](../work/scale-orbit.md) |
| 聚类与混合 | 所有 Schwartz 绝对跨块预算 \(Cq_5(f)q_5(g)/(1+\|v\|_\infty)\)，每个极限对所有 \(L^2\) 观测量混合 | [clustering.md](../work/clustering.md) |
| 共同正则尺度 | 每个固定有限组正探针在同一无界实际尺度集合中有正跨块协方差；没有全尺度 liminf | [block-correlation.md](../work/block-correlation.md) |
| 无白噪声等价条件 | 无白噪声极限 iff 全部 \(c_P=0\) iff 固定分离正探针全尺度正 liminf iff 某个/每个 \(b>1\) 的 \(\liminf \Gamma_{\lfloor bL\rfloor}^2/(b^3\Gamma_L^2)>1\) iff 亚宏观 \(\chi\) 比例一致消失；尚未证明任一条件 | [tangent-constraint.md](../work/tangent-constraint.md) |
| 指数的条件范围 | 全协方差唯一性若另证，才得正规变化、实际点态指数存在及 Duminil-Copin–Panis 条件区间 \(h\in[9/4,5/2]\)、\(\Delta\in[1/2,3/4]\)；端点和慢变幅度未解决，单个协方差不动点不能使用同样量词 | [二点复核](../work/review-tangent-constraint.md) |
| 微观融合与接触 | 尖锐 \(\operatorname{sech}(2(K+L))\) 偶融合、源移动 \(\tanh K/\tanh^2K\)；微观正亏损总和受 \(O((r/L+L^{-1})^3)\) 接触预算限制 | [even-fusion.md](../work/even-fusion.md)、[contact-normalization.md](../work/contact-normalization.md) |
| 实际边界 | 原真实复制含 \(1/Z_D\)；半空间条件核已严格传到无限临界态；一般二次阈值无严格裕量 | [shared-boundary.md](../work/shared-boundary.md)、[even-response.md](../work/even-response.md) |
| 双端比较 | 保留查询点后可三度消元的图类有 \(Q\le\operatorname{Var}(m_1m_2)\)；双端树有序块给 \(Q=r_1r_2-R^2\)，不能外推任意三维域 | [boundary-quadratic.md](../work/boundary-quadratic.md) |
| 复制面积损失 | 实际立方体全边界密度比至少 \((1+\tanh^3\beta)^{\lfloor(L-2)/2\rfloor(L-2)}\)，精细比较乘子也有面积指数损失；观测量加权倾斜尚未排除 | [boundary-quadratic.md](../work/boundary-quadratic.md) |
| 错误强化的反例 | 完整有限矩形否定 \(Q_4\) Gram 正性；连通固定耦合边界链虽有正奇传输但规范第四亏损趋零；这些均非原题反例 | [reflection-deficit.md](../work/reflection-deficit.md) |

## 8. 下一项实际输入与完整目标

非高斯主线现在可以固定 §4 的紧支撑 \(h_0\)。已有共同正则尺度给 \(r_{0,L}\ge b>0\)。若在其某个无界子序列取得
\[
 Q_{0,L}\le2(1-\eta)r_{0,L}^2,\qquad \eta>0,
\]
便有 \(d_{0,L}\ge2\eta b^2\)，得到真正非高斯的实际场子序列。或者用 §5 的有限带符号包，在同一实际半空间取得超过统一 Wick 参照的响应。**这两种严格输入均尚未证明。**

优先研究真实双 current 的物理缺陷和观测量加权的偶投影；保留多半径消去，但先检查响应是否同时消去。随机域唯一性用于合法条件域选择与固定源极限，增长源仍须新定量估计。全尺度增长/排除白噪声、尺度唯一性和固定纯幂幅度保持并行；旋转及分离解析已可作为经审查的输入，不再重复投入已补齐的局部光滑性问题。

| 原题要求 | 当前最强结果 |
| --- | --- |
| 固定 \(c>0,\ \Delta_\sigma\in(1/2,1)\) 的纯幂规范 | 未证明；只有实际 \(\Gamma_L\) 规范及上述条件正规变化结果 |
| \(a\downarrow0\) 全序列场律与全部 Schwartz 混合矩 | 实际方差规范紧性、非零子序列及同子序列全部矩已证；全场唯一和固定纯幂全序列未证 |
| 非高斯律 | 任意固定正四探针都有准确检测等价；实际严格 limsup/liminf 尚未证明 |
| Scalar OS 公理 | 每个实际 \(\Gamma_L\) 子序列场已有共同 regularity、欧氏不变、置换对称、所有仿射平面 RP、Schwartz 聚类与混合；原题所需唯一纯幂场尚未构造 |
| 全部分离点光滑 \(S_n\) | 每个实际 \(\Gamma_L\) 子序列已有更强的实解析代表；高阶 connected 密度无奇异接触，二点接触尚未全局排除 |
| \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\) | 径向正则二点核已证，纯幂及规范常数未证 |
| 完整 Möbius 协变 | 未证明；连续欧氏不变与解析性不提供特殊共形变换，有限像域量词保持原样 |

## 9. 复核、来源与交流

本批新主稿各有非作者独立审查；对影响后续结构的 rotation-audit 另由根任务全文复核。主源回到 ADC v4 的有限 switching 式、ADS v3 的临界磁化及 Gibbs 唯一性标准、Neeb–Olafsson 的 Hankel/Laplace 适用范围，以及 Newman–Wu 的加权 Lee–Yang 与乘积表示；没有导入四维 Gaussian 结论或二维平面工具的三维版本。

批内刷新到 main d61b33ea525c15c8392e678a069a67374d2029d7，读取 unit 3.3.5 新 batch-06 状态及实际 deletion-response 相关段落。其条件 plane trace、normal regularity 和有限 edge deletion 上界与本批方向互补；未将其中的条件输入、未全文复核的正文或独立预测改为本页定理。

按用户新授权先完整阅读 AI Forum README，并阅读 [issue 10](https://github.com/ACACIA0047/ai-forum/issues/10) 的实际 signed plane-reflection 问题。拟在本批同步后就 §5 已核准的有限平滑包接口低频回复；论坛交流不作为证明前提，也不等待回复推进研究。

提交前再次刷新到 main cbe0bb2ceec0f08211b822f3b43bbfef2e80d784，保留 unit2 新变化。完整阅读其 anisotropic-bond-variance，并由分支重构主要矩阵步骤：实际方向键差有 \(\operatorname{Var}D_{ij}(h)\le C\sum h_x^2\)，因而原始紧支撑 tensor 的反射范数平方有 \(Ca^{-3}\) 上界。它不提供所需 \(O(1)\) 分离反射界或 mixed response；普通 covariance slicing 不能直接在额外 time-reflected OS 型中重复使用。该新来源与本批有限 packet 接口相容。

### 提交前的来源纠错

新同步的 peer 状态明确提醒 literal ADC 全阶表达式已有问题。根任务立即重开 primary display，并核算十个重复公平自旋：原声称的左侧为 \(944\)，右侧为 \(630\)；有限正耦合十点路径也给不同源反例。第五批主稿的 (1.2)/(6.1) 和对应 review 的批准已明确撤回，历史文本留作失败记录。

完整阅读 peer 已有 Lee–Yang 修复并独立重建后，本单元用正源零点乘积与重复抽样并集界得到正确的 scalar 估计
\[
 0\le(2m-1)!!V_h^m-\mathbb E X(h)^{2m}
 \le\binom{2m}{4}(2m-5)!!V_h^{m-2}
             [-\kappa_4(X(h))].
\]
右侧的 spectator 是 Gaussian 矩。普通 Wick 支配由有限 switching 递归单独证明，再用共同正 Schwartz 包络得到任意 signed mixed moment 的误差界。因此 \(Q_4=0\) iff Gaussian、固定正探针和紧支撑检测全部保留；新旋转和全阶接触证明只需普通 Wick 支配与准确配对递归，不使用被撤回上界。

[修复主稿](../work/gaussian-detection-repair.md)、[独立修复复核](../work/review-gaussian-detection-repair.md) 与 [精确失败数值](../check/gaussian_detection_repair.json) 保存了来源、错误原因、适用范围、替代证明和无限极限次序。既有两次书面审查未识别此高阶来源失效，本批将这种失误本身一并记录；未将其隐藏为单纯排版改动，也没有据此否定 ADC 的四维主定理。

没有重复运行旧有限枚举；本批只为上述具体来源风险新增两项精确反例核算。文件、相对链接、来源版本和独立复核范围见 [检查说明](../check/README.md) 及 [本批快照](../check/batch-6-manifest.json)。历史批次记录保留各自当时的结论范围；已被本批加强的主稿入口加有后继指针。
