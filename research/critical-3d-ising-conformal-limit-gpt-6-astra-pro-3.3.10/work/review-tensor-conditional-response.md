# Independent review: the same tensor after conditional contact subtraction

日期：2026-10-09。复核者：/root/exchange_stress，非本稿作者或本次整合建议者。
全文独立重建 [tensor-conditional-response.md](tensor-conditional-response.md)，TC1–TC27。
已核对实际第三批 \(Q^0\) 的系数与位置；本批刚完成的
[metric-field-response 独审](review-metric-field-response.md) 负责相同奇局域函数配对/Schur 输入。
新的有限短 lag 引理、完整支持宽度、同子格二次创新和 calibrated residual 接口在此另行重建，
不把之前的宽一估计直接延用。

**结论：TC6–TC7、TC18、TC23–TC27 按正文范围通过，无修改请求。**
删除的是同一个 \(Q^0\) 的条件创新在固定平滑场下的响应；
没有删除其显式 retained predictor，也没有建立统一非零 Ward 幅度。
作者新检查输出已读回，范围与分析证明一致；没有重跑前批或本次已无疑点的有限检查。

## 1. 有限短 lag 的整个矩阵补偿

将平稳向量序列中心化，\(C_n=C_{-n}=C_n^T\)。
对每个固定向量 \(b\)，两个标量变量 \(b^TX_0,b^TX_n\) 有相同方差，
普通 Cauchy–Schwarz 给 \(|b^TC_nb|\le b^TC_0b\)。
因此对所有短 lag 都有 Loewner 界 \(-C_0\preceq C_n\preceq C_0\)，
而不需要任何短距离反射符号。

记长 lag 的 \(A_n=-C_n\succeq0\)，\(n\ge N_0\)。
长度 \(L\) 的 Fejér 方差给
\[
2\sum_{n=N_0}^{L-1}(1-n/L)A_n
\preceq C_0+2\sum_{n=1}^{N_0-1}(1-n/L)C_n
\preceq(2N_0-1)C_0.
\]
先固定任意有限尾和，再令 \(L\to\infty\)，得到 TC8。
有限矩阵的迹控制 \(\sum\|A_n\|\)，所以尾 Fourier 级数绝对收敛。
其普通 covariance 乘子非负；上界中的短 lag 部分至多
\((2N_0-1)C_0\)，长尾部分至多 \(2\sum A_n\preceq(2N_0-1)C_0\)。
因此上界正是 \(2(2N_0-1)C_0\)，没有漏掉原 \(C_0\) 或多乘矩阵维数。

矩阵 Parseval 得 TC10，允许不同层有不同切向数组。
第二次切片仍作用于普通方差，因而可用于第一次切片留下的任意单层 source。
这不要求切片后 source 对第二反射不变，也没有把两个 OS 形式相乘。

对固定有限支持的 spin-odd 函数，Walsh 单项式数虽比六邻居空间多，仍只是固定常数。
两个分离的奇数自旋团在每个 perfect matching 中必有跨团二点因子。
原模型实际配对上界与 \(G(y)\le C/(1+|y|)\) 给线核 \(O((1+|n|)^{-1})\)。
有限 source 直径 \(R\) 的线 Schur 和为 \(O(\log(2+R))\)，
不是可和的全线常数。这证明 TC11；不作切片的三维 Schur 和为 \(O(R^2)\)，给 TC12。

## 2. 真实条件预测量与全张量计数

\(Q^0_{ii}(x)\) 的两个端点为 \(x\pm e_i\)，
每个 off-diagonal 单项的两个端点也同色，而且都不同。
在原最近邻图上，给定所有 odd sites 后任意有限 even 集合的条件 law 是乘积。
因此把每个 even spin 替换成 \(m_u\)、odd spin 保持原值，
恰好给每个单项的条件期望。TC4 是准确的局域预测张量，
并非把不同 even spins 的相关性在未条件化的原态中错误分解。

逐顶点 tracefree 条件准确消去 diagonal 常数。
剩余每个无向 pair 的系数从 TC3 直接读出：

- 对 \(\{u,u+2e_i\}\)，中心是 \(u+e_i\)，系数 \(-\beta E_{ii}/2\)。
- 对 \(\{u,u+e_i+e_j\}\)，中心是 \(u+(e_i+e_j)/2\)，系数 \(-\beta E_{ij}\)。
- 对 \(\{u,u+e_i-e_j\}\)，中心是 \(u+(e_i-e_j)/2\)，系数 \(+\beta E_{ij}\)。

后两项的 \(\beta\) 而不是 \(\beta/2\) 来自完整对称张量收缩。
四个方向都保留各自真实半格中心；不存在额外的 pair 二重计数。
对每个 even-even pair，
\(\sigma_u\sigma_v-m_um_v=m_v\eta_u+m_u\eta_v+\eta_u\eta_v\)。
收集到单点时两个线性项各贡献一次，故
\(L_{a,u}=\sum_vk_{\{u,v\}}m_v\) 没有额外 \(1/2\)；
二次项依旧按每个无向 pair 一次求和。这核对 TC13–TC15。

## 3. 完整邻域宽度和两个安全 lag

令 \(v_u=1-m_u^2\)。off-diagonal 第一接触为四个 face-diagonal mean 的交错和乘 \(v_u\)。
坐标 \(i\) 或 \(j\) 的反射分别交换正负项，所以函数为奇。
每个 \(m_{u\pm e_i\pm e_j}\) 再依赖一圈原 NN 自旋，
完整支持在两个法向上的最大偏移为二；\(v_u\) 自身的六邻居支持不会加宽它。
坐标 normal 序列的中面为 \(z_i=n/2\)，
第 \(n\) 层最小端点坐标 \(n-2\ge n/2\) 当且仅当安全地取 \(n\ge4\)。
偶数 \(n\) 使用 site RP，奇数使用 bond RP；\(n=4\) 的共享平面端点可由完整闭半空间 RP 包含。
所以两次 TC10 各付 \(2(2\cdot4-1)=14\)，没有假设短 lag 也为负。

diagonal 第一接触为
\(v_u(m_{u+2e_i}+m_{u-2e_i}-m_{u+2e_j}-m_{u-2e_j})\)。
法向 \(e_i-e_j\) 的 site 反射交换两个轴，法向 \(e_i+e_j\) 则交换轴并同时反向；
对称端点之和使两者都改变函数符号。
完整自旋支持在这两个投影上的最大偏移为三。
在每个指标二 coset 上，normal 平移使投影增加二，
中面为 \(v\cdot r+n\)，最低端点为 \(v\cdot r+2n-3\)。
因此 \(n\ge3\) 足够，\(n=3\) 的闭平面接触同样合法。
每次 slice 因子为十，两 cosets 再以普通平方范数不等式付二。
这些反射保持各自 anchor coset 与另一切向坐标，无需对角半整数 bond 平面。

所有函数族先在完整 \(\mu\) 下平移定义。
随后仅保留 even anchors 是对系数数组置零，合法使用同一矩阵估计；
只在最后利用该和是 odd-record 可测而认同 \(L^2(\mu)\) 与 \(L^2(\nu)\)。
没有给 \(\nu\) 强加并不存在的所有单位格平移对称性。

## 4. Tracefree 主项与真实位置差的预算

收集 even endpoint \(u\) 的全部 axis-length-two pairs，
把 \(E_{ii}(a(u\pm e_i))\) 分解为 \(E_{ii}(au)\) 加实际差值。
主项经 \(\sum_iE_{ii}(au)=0\) 准确化成
\[
-\frac\beta2[E_{11}(au)G^{\rm diag}_{13,u}
              +E_{22}(au)G^{\rm diag}_{23,u}].
\]
四个 face-diagonal partners 的正负号则给
\(-\beta E_{ij}(au)G^{\rm off}_{ij,u}\)。
这重建 TC17 的符号、五个主分量及其系数。

所有被保留的实际差值都为 \(O(a)\)，包含 diagonal 的整格位移与 off-diagonal 的半格位移。
乘以 \(v_um_v\) 后是固定有限范围的 spin-odd 函数。
固定函数的有限 Walsh 基分解使空间变 profile 只改变系数数组，
因此不需要把逐点不同的 observable 假装成同一平稳序列。

主项平方系数和为 \(O(a^{-3})\)，由 TC11 得对数预算。
位置余项平方系数和为 \(O(a^2a^{-3})\)，
由 TC12 另付 \(R^2=O(a^{-2})\)，所以方差为 \(O(a^{-3})\)。
乘 \(b_a\) 后正是 TC18 的
\(|b_a|a^{-3/2}\sqrt{\log(2/a)}\) 范数界。
没有将某个 \(O(a)\) 局部误差未经求和控制就删除。

这一估计只需共同紧支持、统一固定导数和准确的 sampled tracefree 条件，
故正文所述平滑 profile 家族也适用。
第三批 \(e^a[h]\) 可由平移差分公式光滑延拓，所有所需导数一致有界，
其逐顶点 trace 是准确的离散流散度零；连续应变也准确 tracefree。

## 5. 单、双 Bernoulli 接触与任意重叠探针

\(L_{a,u}\)、\(v_u\) 只依赖 odd record，故 TC19 是实际单点 Bernoulli 分部积分。
对场乘积的 \(|J|\) 阶系数确为
\((-1)^{|J|+1}2^{|J|-1}b_a^{|J|}\sigma_u^{|J|+1}\)。
一阶项通过 TC18 及剩余场乘积的真实 \(L^2\) 范数控制；
其余项利用有限 pair 度数和 \(O(a^{-3})\) 支持给 \(O(b_a^2a^{-3})\)，仍需原场矩。

even-even pair 的两个端点不同且原图中不相邻，
给定 odd record 后不仅 \(m_u\) 不依赖 \(\sigma_v\)，两 spin 的条件 law 也独立。
逐个做半差分因而给 TC20 中准确的 \(v_uv_v\sigma_u\sigma_v/4\)。
若先在 \(v\) 翻转的乘积展开中选非空 source 集合 \(K\)，
再在其余场因子中对 \(u\) 翻转，只能选 \(J\cap K=\varnothing\)。
系数的两个符号相乘为 \((-1)^{|J|+|K|}\)，
两个 \(2b_a\) 的幂再除四得到 \(2^{|J|+|K|-2}b_a^{|J|+|K|}\)。
这直接重建 TC21。

一个单独线性场不可能承受两次变化；最低阶为 \(|J|=|K|=1\)，系数正好 \(b_a^2\)。
例如两个场时得到
\(b_a^2v_uv_v[f_1(au)f_2(av)+f_1(av)f_2(au)]\)，没有缺失二倍或额外对角项。
探针可以相同、重叠或任意交错；推导没有使用分离支持。
每个无向 pair 计一次，其数为 \(O(a^{-3})\)，遂得到 TC22。
这项二次创新不能按一个单点条件创新直接忽略，正文给出了所需的独立双接触证明。

对 \(H_a(O)e^{i\Phi_a(f)}\)，\(H_a\) 不随 even flip 改变。
一阶接触的主项是 \(ib_af(au)\)，乘子模长至多一；
双 flip 的两个因子各自模长不超过 \(2|b_af|\)，
所以二次项为 \(O(b_a^2a^{-3})\)，完全无需原场矩。
这证明 TC7 的无 M 版本，并包括任意随 \(a\) 变化的有界 odd-record 乘子。
固定有限联合特征源只需取实线性组合。

## 6. 条件投影的范数与 calibrated residual 的系数

\(\Pi\) 是真实普通 \(L^2\) 正交投影，
故既有逐点无迹张量方差和离散/连续应变差都由收缩直接传到 retained tensor。
这证明 TC23–TC24；没有产生新的 OS 范数或反射谱声明。
预测张量的自旋支持只增加有限一圈，真实分量中心保持不变。

原始精确式为 \(\mathcal N_a=\mathcal A_a+T_a^0(e^a)\)。
因此
\[
\begin{split}
\mathcal R_a^Z-\widehat{\mathcal R}_a^Z
&=\mathcal A_a+T_a^0(e^a)-(1-Z)T_a^0(e)
  -\mathcal A_a-Z\widehat T_a^0(e)\\
&=[T_a^0(e^a)-T_a^0(e)]
 +Z[T_a^0(e)-\widehat T_a^0(e)].
\end{split}
\]
所以 TC26 的应变差系数准确为一。
这不与 [nonlinear-loop-contact](nonlinear-loop-contact.md) (N3) 的 \(1-Z\) 矛盾：
后者将能量项保留在离散 \(e^a\)，本稿将 retained tensor 放在连续 \(e\)，比较对象不同。

用无条件 \(L^2\) 应变差和 TC6 得多项式版本 TC27，保留 M；
对有界 record 乘特征相位，应变配对直接由 \(L^2\) 控制，
TC7 再给完全无 M 的同一比较。\(Z\) 是固定有限幅度，尚未证明它非零或存在匹配值。

## 7. 范围和最终判定

这是实际同一个 \(Q^0\) 的响应等价，不是换成较容易的 NN metric observable。
retained tensor \(\widehat Q^0\) 有完整真实自旋公式、系数、有限支持和半格中心。
余下 \(\mathcal A_a+Z\widehat T_a^0(e(v_h))\) 尚须新的宏观混合估计；
其定义明确，并未被宣称自动为零。

本稿只在原临界 \(\mu\) 与其真实条件 kernel 中工作，
没有把 Q 的同子格 signed pair 视为已经构造的非负耦合形变路径，
也没有在变化的 retained law 中复用原态反射界。
迹通道缺少此处的逐点无迹抵消，不能据本稿删除；
完整 SCT、应力非零性、目标矩前提和全序列场仍未闭合。

自由有限盒到指定自由态的次序、固定网格 Schwartz 尾及一般有界 odd-record 乘子的处理均与
真实条件核相容，没有额外的非柱函数弱收敛假设。
此次独审闭合，无待修改项。
