# 第五十一批 v2：theta 图较小矩阵标记的精确正曲率证书

Ising 3.3.5，2026-10-12 UTC。

**本批采用已完成完整独立非作者 PASS 与真实作者接收的 THS-author-v1。** 在第50批反例使用的同一九点 theta 图上，常数与删根树路径命中标记对“八个环场相等、短路径中点场任意”的整个有限实场切片具有严格正曲率量；其固定非负线性组合具有非负曲率量，非零组合严格正。原固定初始矩阵条目 \(B_C(j,k)\) 和固定 \(D\) 的完整有序 Gram 标记 \(g(C,D)\) 属于这一正锥。

证明包含解析归一化与有限精确计算证书：九个原源端点、37个标记，共333项恒等式，全部系数在 \(\mathbb Q(\sqrt5)\) 内重建。没有用浮点采样代替全切片结论。**原三维非高斯共形全标度极限仍 OPEN。**

**第二版修正范围：** [首版采用审稿](../work/review-batch-51.md)发现发布树计数多1；原首版方案的749个旧blob加23个新文件应为772个blob、778个含目录条目，不是773/779。首版报告/source/审稿均保留。计入本次另版报告/source/diff/复审后，实际最终清单为27个新文件加3导航，共30个变更；776个blob、6目录，共782项。[精确修订diff](../input/batch51-revision-v2.diff)保存全部报告/source/导航差异。THS数学正文、系数、程序、原独审及作者接收均不改字节，仍只有一张完整数学票。

## 1. 采用包与原始目标

采用文件为[正文 THS1–20](../work/theta-uniform-slice-hitting-curvature.md)、[原来源](../work/theta-uniform-slice-hitting-curvature-source.json)、[原冻结清单](../work/theta-uniform-slice-hitting-curvature-author-freeze.json)、[完整独审](../work/review-theta-uniform-slice-hitting-curvature.md)和[主要作者接收](../work/theta-uniform-slice-hitting-curvature-author-acceptance.md)。[本批来源](../input/batch51-source-v2.json)给出原路径与精确归档路径的对应、阅读边界、全部对象身份及复现记录；[本批采用核对](../work/review-batch-51-v2.md)不新增数学票。

[原题](../input/problem.md)要求对三维临界最近邻 Ising 的原场，以固定 \(c>0,\Delta\in(1/2,1)\) 的幂归一化，获得不取子列的全实网格唯一非高斯极限、全部指定混合矩、OS/欧氏/反射正性及完整 Möbius/SCT 共形协变。本批没有完成从有限原电流、原实际输出预算到该极限的通行。

本批接续的是一个具体选路问题。[第50批 TMC](../output/batch-50.md)已经否定任意有限图上“所有固定非负递增组件标记都具有非负单坐标曲率”的推广；其 all-eight-cycle 标记没有被识别为原 \(B/g\)。THS 对同图上真正进入原矩阵预算的较小标记类给出受限正面结论。全局固定标记支配 D 与单坐标曲率 C 是不同命题，本批也不把 TMC 当作 D 的反例。

## 2. 精确量词与原电流

图是八环
\[
0-1-2-3-4-5-6-7-0
\]
加边 \(08,48\)。根 \(a=0\)，更新坐标 \(i=8\)，全部耦合
\[
J_0=\operatorname{arsinh}(1/2).
\]
只令 \(h_0=\cdots=h_7=H\)、\(h_8=s\)，其中 \(H,s\) 为任意有限实数。没有把八个环场改为八个独立实参数。

\(Q_{xa}\) 是原完整 source-plus-vacuum 电流并集的根分量律，含全部无限整数占据及重复端点 \(x=a\)。记
\[
R_C(h)=
\frac{Z_{V\setminus C}(h)/Z_V(h)}
     {Z_{V\setminus C}(0)/Z_V(0)},\qquad
U^\phi_{xa}(h)=E_{Q_{xa}}[R_C^2\phi(C)].
\]
原曲率量为
\[
\mathcal G^\phi_{xa,i}
=E_{Q_{xa}}\!\left[
 R_C^2\phi(C)
 \{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}\right].
\]
固定其他场时，
\[
\mathcal G^\phi_{xa,i}
=-\frac12(1-m_i^2)^2\frac{d^2U^\phi_{xa}}{dm_i^2}.
\]
因此非负曲率量对应 posterior mean 坐标的凹性；不是 \(h_i\) 坐标的凹性。

删去根0后是路径 \(1-2-3-4-5-6-7\) 加叶 \(4-8\)，共有36个无序端点确定的非空树路径，包含8个 singleton。对每条路径 \(P\) 定义
\[
\phi_P(C)=\mathbf1_{\{C\cap P\ne\varnothing\}}.
\]
**对每个 \(x\in\{0,\dots,8\}\)、每个 \(\phi\in\{1,\phi_P\}\) 和每个有限 \(H,s\)，均有 \(\mathcal G^\phi_{xa,i}>0\)。**

## 3. 为什么原 \(B/g\) 确实属于所证标记类

此处 \(G\) 是原零场相关矩阵，\(b_C(j,k)=G_{jk}-G^{V\setminus C}_{jk}\)，删除相关作零延拓。对不含根的树路径 \(P_{jk}\)，令
\[
r_{jk}=\prod_{e\in P_{jk}}\tanh J_e,\qquad
c_{jk}=G_{jk}-r_{jk}\ge0.
\]
零场树相关及零场 domain comparison 给出精确式
\[
b_C(j,k)=c_{jk}+r_{jk}\phi_{P_{jk}}(C).
\]
重复指标有 \(r_{jj}=1,c_{jj}=0\)。含根条目取 \(r=0,c=G\)；更一般删根森林中跨分支条目也只剩常数。这里用的是条目比较，没有要求删除矩阵半正定。

原 \(B_C(j,k)=\sqrt{q_jq_k}\,b_C(j,k)\)。对固定支持内的 \(D\)，完整有序 Gram 为
\[
g(C,D)=\sum_{j,k}q_jq_kb_C(j,k)b_D(j,k)
=\gamma_D+
 \sum_{j,k\ne a}q_jq_kb_D(j,k)r_{jk}\phi_{P_{jk}}(C),
\]
其中
\[
\gamma_D=\sum_{j,k}q_jq_kb_D(j,k)c_{jk}\ge0.
\]
非对角的两个次序、所有重复标签和根行列均保留；活跃根 \(q_a>0\) 时，根对角项给 \(\gamma_D\ge q_a^2>0\)。

固定非负非零源 \(w\) 的原混合系数 \(w_xG_{xa}/F_a\) 不依赖场，故上述结论直接传到原 \(Q_a\)。不需要改写 \(w\)、\(q\)、\(F\) 或重新归一化源通道。在 \(q_jq_k>0\) 时条目曲率严格正；零速率造成的退化只给零值。活跃根的固定 \(D\) Gram 曲率严格正。

允许的配对顺序是先固定 \(D\) 求曲率，再乘同一场下 \(Q_a(D)R_D^2\) 求和。因此本批还给
\[
\sum_{C,D}Q_a(C)Q_a(D)R_C^2R_D^2g(C,D)
\{\mathbf1_{i\in C}-(m_i-m_i^C)^2\}\ge0.
\]
这只是固定根、固定更新坐标、指定场切片的配对不等式；没有对随场移动的 \(R_D^2\) 再作“固定标记”微分，也没有声称它是整个 pair 对象的二阶导数。

## 4. 从原曲率到完整正系数证书

令 \(X=e^{2H}>0,z=e^{2s}>0,\lambda=e^{J_0}=(1+\sqrt5)/2\)。每个域的规范化分区写为
\[
Z_D(h)=e^{-H|D\cap K|-s\mathbf1_{i\in D}}P_D(X,z),\qquad
P_D=2^{-|D|}\sum_\sigma
 \lambda^{\sum_{e\subset D}\sigma_e}
 X^{N_+(\sigma|_{D\cap K})}z^{\mathbf1_{\sigma_i=+}}.
\]
原 \(2^{-|D|}\) 规范化在 half-partition 中继续保留。写 \(P_V=A+zB\)；当 \(i\notin C\) 时写外部 \(P_{V\setminus C}=a_C+zb_C\)。正文精确导出
\[
\mathcal G^\phi_{xa,i}
=\frac{4z^2L_{x,\phi}(X)}{G_{xa}(A+zB)^4},
\]
其中 \(L\) 的正项来自 \(i\in C\)，负项是 \(i\notin C\) 的
\((a_CB-b_CA)^2\)，全部原 \(W_{xa}(C)\)、外域分区平方与 \(X^{|C\cap K|}\) 保留。整个分母严格正；任意有限更新场 \(s\) 没有被删掉。

连通总电流的 edge-copy 染色给系数 \(2^{1-|C|}\)。在 \(J_0\) 下，边的缺席、正偶、奇三态把无限占据精确求和为 \(1,1/2,\sqrt5/2\)。结合二分部源奇偶性，缩放后的原权为非负整数；这不是把占据截断到0、1、2。

原电流、四个 half/full partition 因子的统一缩放给
\[
\overline L_{x,\phi}
=\frac{2^{58}}{(\sqrt5)^{\epsilon(x)}}L_{x,\phi}.
\]
全局 spin flip 使 \(\overline L(X)=X^{32}\overline L(1/X)\)。根在每个分量内使0次系数为零，互反性再给32次系数为零；不要求1次和31次也为零。因此
\[
\overline L(X)
=c_{x,\phi}X^{16}
 \sum_{n=0}^{d}
 (A_n+B_n\sqrt5)Y^n,\qquad
Y=X+X^{-1}-2=4\sinh^2H\ge0,
\]
其中 \(d\le15,c_{x,\phi}>0,A_n>0,B_n\ge0,B_0=0\)。

[完整系数文件](../input/batch51-ths-certificate.json)包含333个 source/mark 索引及113个互异 primitive 多项式，合计1581对整数。全部 constant term 严格正，故不是只证明有限个 \(H,s\) 采样点。

| 精确校验 | 结果 |
|---|---:|
| 原源 × 标记 | \(9\times37=333\) |
| 独立重建后逐项相等的 \(X\) 系数位置 | \(333\times33=10989\) |
| 互异且全部被索引使用的 primitive 表 | 113 |
| 存储整数对 | 1581 |
| primitive 次数分布 | 10:1，11:7，12:28，13:39，14:32，15:6 |
| 最小 primitive 正常数项 | 1202111550 |

正 content 只有 \(2^{23},5\cdot2^{23},25\cdot2^{23}\)，分别出现129、172、32次。完整独审用规范化 spin sums 的卷积反演重建原连通电流权，再以 \(X^{16-n}(X-1)^{2n}\) 直接展开给定表，独立于作者的三态枚举与互反基递推。正文的代表性14对整数和九个源行统计也全部核对。[新独审执行证据](../input/batch51-ths-independent-review.json)与[新 harness](../input/batch51-ths-independent-review.py)保留原始字节。

## 5. 复现与来源边界

[仓库内复现入口](../check/reproduce_batch51_ths.py)只读取本 unit 的两份已固定身份文件：[完整系数](../input/batch51-ths-certificate.json)和[不同算法 verifier](../input/batch51-ths-conditional-verifier.py)。从本 unit 目录运行，例如：

~~~sh
uv run python -B check/reproduce_batch51_ths.py --output-dir /tmp/ths-reproduction-new
~~~

输出目录必须尚不存在且位于本 unit 外。程序保留断言，使用精确整数/有理数运算，不导入作者 generator/helper 或旧浮点模型，不覆写冻结结果。root 本批实际执行的完整结果与两份输入身份记录在本批 source 中；这项检查验证归档后的可运行性，新增数学票为0。

原 verifier 输出中的历史作者侧状态与阅读记录保存在单独标明的 replay 中，不冒充本次运行者的人工阅读经历。[独审原 replay](../input/batch51-ths-independent-replay.json)与旧条件检查输出逐字相同是算法模板的结果，不使旧条件检查得到完整独审票。完整独审的角色、实际阅读和本轮新增检查由其独立审稿及新结果记录。

主要数学作者为 advance_matrix_marks；root 对森林路径式、正锥和完整有序 fixed-D Gram 扩展有已披露的共同作者贡献。review_leaf_norm_final 完成一张完整非作者 PASS，主要作者实际全文接收。原 uniform_slice_audit 条件核对、作者接收、root 接收及报告核对均不新增数学票。

系数 JSON 完整被程序解析和逐系数验证，不等于有人逐位人工读完10380行。历史浮点诊断与大展开输出保留身份和原始字节，但不是本批符号证明的输入。冻结 source 中的 pending 状态保持原时刻，不回写历史。

## 6. 仍须推进的原缺口

本批没有证明八个环場任意独立变化、其他根/更新坐标、一般耦合、质量或删除标记产品。路径命中标记的乘积满足带负系数的包含排除式，因此本次正锥结论没有自动产品闭包。

它也没有在原九维实际 Gaussian-mixture 输出上积分，没有付清 \(\Pi_0\) 平均、inverse-Gram、moving deletion matrix 或原完整第四张量相对上界。后续实际平均须保留同一输出、原 \(R_C^2R_D^2\)、每个 \(N_{CD}\) 和完整 \(p_t^3\) 分母。有限正面切片不能充当几乎处处的实际输出估计。

下一步继续对一般场的真正 \(B/g\) 标记寻找解析结构，同时推进原组件质量的高阶预算；任何新候选须另立稿件和独审。本批没有采用并行未审稿，也没有改写其他 unit。

[第50批真实收据](../input/batch50-publication-receipt.json)记录前次提交774e457522af712e2ed4eb56d7d2cbe8f9341ff6及13个变更文件的逐字回读。本批发布仍须基于实际最新父树，仅新增本 unit 文件及三导航，并在成功后逐字读取全部变更文件；不预写已发布状态。
