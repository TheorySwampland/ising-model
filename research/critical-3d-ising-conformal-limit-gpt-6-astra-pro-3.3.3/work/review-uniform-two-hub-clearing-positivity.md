# Uniform two-hub clearing positivity：完整非作者审稿

Adopted in Ising 3.3.3, batch 52. Root read the entire 286-LF author, this entire 281-LF independent review, both source ledgers and all three programs. The independent reviewer executed the full exact checker. Four supplemental-driver filesystem destinations are relocated, with no algorithm changes; [original code and exact map](../input/two-hub-clearing/reviewer-driver-adoption.json). [Frozen original texts](../input/two-hub-clearing/frozen-manuscripts.json).

2026-10-08 UTC。Unit Ising 3.3.3。审稿者：review_native_initial_cost。作者：current_six_degree_continuation。

**判定：PASS。** 对作者冻结 v1 的全部正文、KH1–KH13、十一类系数及边界条件完成独立重建，没有发现必须修正的数学缺口。原始双真空法则上的结论为：对有限 \(K_{2,m}\)，所有边使用同一有限 \(J\ge0\)，叶权 \(f_i\ge0\)，两 hub 的源权与查询率均为零，
\[
B_f(K_{2,m})\ge\sum_{i=1}^m f_i^6.
\tag{RKH1}
\]
这是一项特殊有限图族结论，未证明一般图或原三维临界晶格上的 \(B_f\) 符号、负部尺度预算、native 恢复下界或非高斯共形极限。

## 1. 审稿对象、角色与完整读取

作者冻结正文是 uniform-two-hub-clearing-positivity.md，23,668 bytes / 286 LF，SHA256 78dc6bf3bef8ef29b6157231b8012290b642ef399594643f62ae91c46c436cd9，Git blob d58a48436e9c2f29166a39bce1356927ff86fe1d。完整正文和作者冻结清单均实际读取；所有六项作者冻结 artifact 的 bytes、LF、SHA256、Git blob 均由实际 bytes 重新核对。

作者说明的输入角色准确：root 提出原清除问题方向，并在两个大支持系数出现后要求完整十一类证明；本审稿者没有参与这份稿件的活动计算、KH10、系数表或代码构造。此前的 NI、RP、UE 审稿及 Shlosman 来源核查均是其他对象，不作为本稿的独立数学证据。

本次实际全文读取：

| 对象 | 完整读取范围 | 对本审稿的用途 |
| --- | --- | --- |
| 作者 v1 正文 | 286 LF，KH1–KH13、两张完整表、全部限制与角色说明 | 全部被审内容 |
| theta_symbolic_certificate.py | 全部 176 LF | 精确有理函数与十一系数生成的有限算法 |
| check_theta_clearing.py | 全部 145 LF | 原定义有限图计算、差分取系数及检查边界 |
| 作者 source-identities 和 freeze | 全部 82 LF 和完整冻结 JSON | 逐项实际身份核对 |
| DS 作者与最终审稿 | 全部 224 / 121 LF，经 GitHub plugin 在固定 dc2f081 提交读取 | 原始完整分量分解和删除 kernel；审稿作交叉核对 |
| FS 作者与最终审稿 | 全部 106 / 157 LF，经 GitHub plugin 在固定 6bd025a 提交读取 | 既有 support-four 范围与来源信用 |
| 先前 general_source_probe.py | 全部 89 LF | 代码 ancestry 的真实范围 |
| fixed-511 source intake | 全部 282 LF | 原 \(B\) 接口及既有森林/一般图缺口 |

DS 审稿的首次合并输出在开头来源表少量截断；随后重新读取该表所在第 1–32 行，补齐了全部缺失文字。本文没有把其他作者对 SM/SB、TS、clock 或 switching 原论文的更深阅读当作本审稿者新读。KH 所需的有限分量因式分解在下文直接重建，FS 的定理不作为任何一行系数正性的前提。

完整 4,303-LF 系数 JSON 被实际解析，十一行的原分子、分母、平移式及因式分解由已经逐行读过的 exact 程序全部重新生成并比较。这里不声称逐行人工手展其所有整数。607-LF 检查输出由独立执行重新生成，并与冻结作者输出逐字节一致。精确源身份和读取层级详见 companion source-identities.json。

## 2. KH2：原始法则与完整分量删除

固定有限 loopless 自由零场图 \(A\)，原始 sourceless current 正规化满足
\[
Z_0(A)=2^{-|A|}\sum_{\sigma\in\{\pm1\}^A}
e^{\sum_{e=uv}J_e\sigma_u\sigma_v}.
\tag{RKH2}
\]
把每条边的 exponential 展开为阶乘权重并对 spins 平均即可得到该式；它完整求和所有整数 count，没有 parity-only 代换或 count cutoff。两个独立 currents 的分母是 \(\Xi(A)=Z_0(A)^2\)，没有额外 \(2^{|A|}\) 因子。

令 \(a(C)\) 为诱导 \(C\) 内正 union 连通且两色均无源的总权重。一个完整分量所有跨边的两个 count 均为零；内部与外部权重因式分解，所以
\[
\Xi(A)=\sum_{\pi\in\mathcal P(A)}\prod_{C\in\pi}a(C),\qquad
P_A^{00}(C\text{ 是完整分量})
=\frac{a(C)\Xi(A\setminus C)}{\Xi(A)}.
\tag{RKH3}
\]
这里的概率是“指定集合 \(C\) 为分量”，不是指定根概率除以根数。单点活动是 1。给定 \(C\) 的完整记录，或把该记录求和后只给定顶点集，补集都仍是实际诱导域上的两个 fresh 原始 sourceless currents。对 KH2 内层 \(\Psi\) 重新取该补集 law 正确。

于是按全部可能完整分量求和时，
\[
\Psi_A=\sum_C P_A^{00}(C)\,f(C)\,[V_A-V_{A\setminus C}]^2,
\]
\[
B_f(A)=f(A)\Psi_A-
\sum_C P_A^{00}(C)\,f(C)\Psi_{A\setminus C}.
\tag{RKH4}
\]
初项成立是因为每个物理根恰属于一个完整分量。二次删除不需要假设未说明的一次性独立 partition；DS 的条件因式分解已提供实际 kernel。零源顶点仍是图的一部分，但其查询率为零。

## 3. KH3–KH4：正规化与 connected activities

设 \(q=\tanh^2J\)、\(c=(1+q)/(1-q)=\cosh(2J)\)。一 hub 的每个边是桥，原 sourceless current 在该边只能取偶数，因此一色总权重为 \(\cosh J\)。得到
\[
\Xi_{0,n}=1,\qquad
\Xi_{1,n}=\cosh^{2n}J=(1-q)^{-n}.
\]
对两 hub 图，hub spins 相等时每个叶子的 spin 求和为 \(2c\)，相反时为 2；两种类型各有两个 hub 配置。按 (RKH2) 归一化后，
\[
Z_{0,2,n}=(1+c^n)/2,\qquad
\Xi_{2,n}=(1+c^n)^2/4.
\tag{RKH5}
\]
该计算也覆盖 \(n=0\)，此时两个 hub 独立。

一 hub、\(s\) 个指定叶子连通要求每条 star 边在正 union 中出现。每条边两色偶 count 总权重为 \(\cosh^2J\)，去掉同时为零的权重 1，所以
\[
a_{1,s}=(\cosh^2J-1)^s
=\left(\frac{q}{1-q}\right)^s
=\left(\frac{c-1}{2}\right)^s.
\]
\(a_{1,0}=1\) 正好是孤立 hub。无 hub 的非空连通集合只能是一个叶子，故 \(a_{0,s}=\mathbf1_{\{s=1\}}\)。

如果两 hub 位于不同分量，一个叶子可独立为孤立点、归入第一 hub star、归入第二 hub star，三种活动分别为 \(1,(c-1)/2,(c-1)/2\)。总 partition 权重为 \(c^n\)。如果两 hub 在同一分量，补集只能是孤立叶子。由 (RKH3) 得
\[
\sum_{s=1}^n\binom ns a_{2,s}
=\Xi_{2,n}-c^n=\frac{(c^n-1)^2}{4}.
\]
对右侧 \(c^{2n}-2c^n+1\) 作 binomial inversion，给出
\[
a_{2,s}=\frac{(c^2-1)^s-2(c-1)^s}{4}\quad(s\ge1),
\qquad a_{2,0}=0.
\tag{RKH6}
\]
零叶子例外不能用上述 \(s\ge1\) 式直接代入。作者正确单列。特别 \(s=1\) 给 \((c-1)^2/4\)，与两条桥构成的 path 活动一致。这里始终是实际整数 current 权重恒等式。

## 4. KH5–KH7：协方差及各类方差损失

下列 leaf correlation 均指不同叶子；对角始终为 1。无 hub 时相关为零。一 hub 时两个叶子的条件均值经 hub 相乘，得到 \(q\)。两 hub 时，条件于相同 hub，叶子独立、均值为 \(\pm\tanh(2J)\)；相反 hub 时均值为零。相同 hub 的概率为 \(x/(1+x)\)，其中 \(x=c^m\)。因 \(\tanh^2(2J)=1-c^{-2}=r\)，
\[
g=\frac{rx}{1+x},\qquad
g_-=\frac{rx}{c+x}
\tag{RKH7}
\]
分别是删前和删除一个孤立叶子后的不同叶子相关。故 \(V=(1-g)\sum_i f_i^2+g(\sum_i f_i)^2\)，就是 KH6；\(m=0,1\) 时不存在的非对角项自动为零。

孤立叶子 \(i\) 的分量概率为
\[
\frac{\Xi_{2,m-1}}{\Xi_{2,m}}
=\frac{(c+x)^2}{c^2(1+x)^2}=p_0.
\]
直接从前后方差相减，得 \(f_i^2+2gf_i\sum_{j\ne i}f_j\)，以及所有未删叶子 pair 的 \(2(g-g_-)\) 项，完整等于 \(L_{0,i}\)。后者不能因“只删一个叶子”而遗漏。

删除一个 hub 及叶集 \(T\)，补集相关从 \(g\) 变为 \(q\)；删除两 hub 则补集为独立叶子。因此
\[
L_{1,T}=R_T+2gU-2qU_{T^c},\qquad
L_{2,T}=R_T+2gU.
\tag{RKH8}
\]
每个对角被删项恰为 \(R_T\)。所有存留系数只限制到实际诱导补集；没有把已删系数留给独立 spins。

## 5. KH8：三类原始分量的完整求和

对一个指定 \(T\)，\(s=|T|\)。恰含一个 hub 的分量可选两个 hub 中任意一个，所以在 (RKH4) 中的总集合权重为
\[
\frac{2a_{1,s}\Xi_{1,m-s}}{\Xi_{2,m}}
=\frac{8c^m}{(1+x)^2}
\left(\frac{c-1}{2c}\right)^s
\left(\frac{c+1}{2c}\right)^{m-s}.
\tag{RKH9}
\]
这正是 \(A_0P_p(T)\)。恰含两个 hub 的活动则为
\[
\frac{a_{2,s}}{\Xi_{2,m}}
=\frac{(c^2-1)^s-2(c-1)^s}{(1+x)^2}
=w_1P_r(T)+w_2P_z(T)
\quad(s\ge1).
\tag{RKH10}
\]
这是代数分解，不是两个正概率 ensemble。\(w_2<0\) 被保留到最后系数计算，没有被丢弃或作 stochastic domination。

乘以根权总和 \(W_T\) 与相应平方损失，再加全部孤立叶子项，就是 KH8。代数 Bernoulli 和里多出的 \(T=\varnothing\) 项满足 \(W_\varnothing=0\)，因此 \(a_{2,0}\) 的特殊约定不会产生遗漏。hub 权为零也消除了无叶 hub 分量的查询贡献。KH8 对 unequal、zero 叶权均成立；零权叶子只在 source polynomial 中不出现，仍保留于 \(m,x\) 和分量活动中。

## 6. KH9：实际 star 的补集观测

在 star 上，双 sourceless current 的不同桥边相互独立。一条边在正 union 中缺席的概率为 \(\cosh^{-2}J=1-q\)，故 hub 分量的叶 membership 是独立 Bernoulli-\(q\)。hub 仍无查询权。

未入 hub 分量的叶子是孤立点，删去它的方差损失为 \(f_i^2+2qf_i\sum_{j\ne i}f_j\)。删除 hub 分量后，剩余叶子相互独立，损失为 \(R_T+2qU\)。按 (RKH4) 加权得到 KH9 的两项，系数分别为 \(1-q\) 和上述真实 Bernoulli 分布。没有剩余 hub 时 \(\Psi=\sum_i f_i^5\)，也由每个原始分量为单点直接得到。

## 7. KH10：全部 monomial 与删除碰撞

\(V\) 是叶源二次式，\(\Psi\) 是五次式，\(B\) 是六次齐次式。叶标签可任意置换。以下 \(\alpha\) 用降序 partition 表示同一指定 monomial 的正指数型；其正支持大小为 \(k\le m\)。相同指数的不同物理位置仍逐个计数，不能因对称性少算根的求和。

乘 \(f(A)\Psi_A\) 时，对每个 source 位置 \(i\) 去掉一个指数，得到 \(P_{\beta_i}\)。这是普通乘法，**不带** \(\alpha_i\) 的微分因子。

删除项的 \(W_C\) 只有一次 source 因子。其所选物理位置 \(i\) 已不在补集，故只有 \(\alpha_i=1\) 才能出现。由此逐类得到：

| 删除分量 | 必要标签状态 | 指定 monomial 的贡献 |
| --- | --- | --- |
| 孤立叶子 \(i\) | \(\alpha_i=1\) | \(p_0P_{\beta_i}(c,x/c)\) |
| 一个 hub 加叶集 | 选中标签 \(i\) 被删，其他 \(k-1\) 个 monomial 标签存留 | \(A_0p(1-p)^{k-1}T_{\beta_i}(c)\) |
| 两 hub 加叶集 | 补集 \(\Psi\) 只能含一个五次叶幂 | 仅 \(51\) 型，贡献 \(w_1r(1-r)+w_2z(1-z)\) |

非 monomial 支持的叶子不能直接从原图删除；它们在 Bernoulli 活动和中被完整自由求和。star 的指定 monomial 系数只依赖 \(q\)，而不依赖额外零源叶子的个数，这才允许第二行直接用 \(T_\beta(c)\)。孤立删除则必须保留 \(m-1\)，等价于 \(x/c\)。

在 \(51\) 型，指数 1 的位置是被删查询标签，指数 5 的位置必须存留，故两 hub 项计一次。五个或六个 distinct-label 型没有额外的独立叶补集项。整个初项减去三类后恰为 KH10，没有缺少 source collision、选择根重数、\(\binom mk\) 或 derivative factorial。

## 8. KH11：十一行证书的逐项核对

六的降序 partitions 恰为
\[
6,\ 51,\ 42,\ 411,\ 33,\ 321,\ 3111,\ 222,\ 2211,\ 21111,\ 111111.
\tag{RKH11}
\]
这是全部六次 monomial 支持/重标记类型。对每行，作者写
\[
C_\alpha=\frac{a(c-1)^b(c+1)^d x^e}
 {c^{u_1}(c+1)^{u_2}(1+x)^{u_3}(c+x)^{u_4}}
Q_\alpha(c-1,x-1).
\]
下面是本审稿实际从完整 JSON 和正文表核对的行记录。\(N_Q\) 为非零整数系数数目，min 为其中最小值。所有未出现的整数项为零。

| \(\alpha\) | \(a\) | \((b,d,e)\) | \((u_1,u_2,u_3,u_4)\) | \(N_Q\) | min |
| --- | ---: | --- | --- | ---: | ---: |
| \(6\) | 1 | \((0,0,0)\) | \((0,0,0,0)\) | 1 | 1 |
| \(51\) | 2 | \((1,1,1)\) | \((4,0,2,0)\) | 6 | 2 |
| \(42\) | 1 | \((1,1,1)\) | \((6,0,3,0)\) | 15 | 4 |
| \(411\) | 2 | \((2,0,1)\) | \((6,0,3,0)\) | 15 | 15 |
| \(33\) | 4 | \((2,2,2)\) | \((6,0,3,0)\) | 6 | 3 |
| \(321\) | 4 | \((2,0,1)\) | \((8,1,3,1)\) | 35 | 15 |
| \(3111\) | 12 | \((3,0,1)\) | \((8,0,3,1)\) | 27 | 7 |
| \(222\) | 6 | \((3,0,1)\) | \((6,0,3,0)\) | 12 | 15 |
| \(2211\) | 2 | \((3,0,1)\) | \((8,0,3,1)\) | 27 | 50 |
| \(21111\) | 6 | \((3,1,1)\) | \((8,0,3,1)\) | 23 | 22 |
| \(111111\) | 90 | \((4,2,1)\) | \((8,0,3,1)\) | 15 | 2 |

核对不只检查了整数非负。完整程序从 KH8、KH9 的二次损失多项式开始，针对每个 degree-five \(\beta\) 枚举至多 \(2^5\) 个 formal membership。平方系数按 ordered pair \((\eta,\zeta)\) 求和，故交叉项的因子二被自动正确计算；\(W_T\) 再逐个根相乘。随后逐项执行 KH10，包括 lower-\(m\) 替换和 \(51\) 末项，重新得到全部有理函数分子分母。重新生成结果与冻结 raw numerator、denominator、shifted numerator、positive factorization 每一项一致。

对稀疏代数程序的核查包括：

- 分子是 \(\mathbb Q[c,x]\) 中的有限稀疏多项式，运算均为 Fraction；四种分母因子为 \(c,c+1,1+x,c+x\)。
- 加法先通分，乘法相加分母幂，非零项按指数合并。除法仅用于 monic 线性因子的精确多项式整除，有 remainder 则不约消。
- lower_m 实现 \(x\mapsto x/c\)。它先验证 \(\Psi\) 约分后没有 \(c+x\) 分母；对分子最高 \(x\) 次数 \(k\)，把 \(c^ix^j\) 改成 \(c^{i+k-j}x^j\)，再正确补偿 \(c\) 分母及 \((1+x)\mapsto(c+x)/c\)。
- 平移使用有限 binomial 展开 \(c=1+s,x=1+y\)，不是在有限参数点猜测符号。
- 抽出 \((c-1)^b(c+1)^d x^e\) 与有理公因子后，完整 remainder 的全部非零整数都严格正。

本审稿另写独立正文 table parser：全部 11 行 prefactor/denominator 和全部 11 行、四列整数数组逐项匹配完整 certificate。因而原证明链没有在“程序算出一张表”与“正文印出另一张表”之间留下未核对的转录步骤。

对物理参数 \(J>0\)，\(c>1\)，\(x=c^m\ge1\)；全部分母正，\(s,y\ge0\)。表中每项非负，纯六次行严格恒等于 1。因此完整 source polynomial 至少为 \(\sum_i f_i^6\)。这是 exact rational identities 加有限整数符号证书，不是若干数值测试外推出来的普遍结论。FS 的 support-four theorem 没有替代前九行计算。

## 9. KH12：六 distinct 公式的另一路代数检查

设 \(y=x-1\)，作者的短式有
\[
P=(c+1)y^2+(c^2+2c+3)y+2.
\]
其 bracket 为 \(8(c+1)(1+y)P+c^2(c+1+y)(2+y)\)。按 \(y\) 次数分别展开为
\[
\begin{aligned}
q_0(c)&=2(c+1)(c^2+8),\\
q_1(c)&=9c^3+27c^2+56c+40,\\
q_2(c)&=8c^3+33c^2+56c+32,\\
q_3(c)&=8(c+1)^2.
\end{aligned}
\tag{RKH12}
\]
再置 \(c=1+s\)，四列恰为正文最后一行的
\([36,26,8,2]\)、\([132,137,54,9]\)、\([129,146,57,8]\)、\([32,32,8]\)。这独立确认了 KH12 与完整六 distinct 行的同一性和正因子。

\(21111\) 行是一个指定重复标签的 coefficient，不是把五个候选重复标签相加后的系数；KH10 的逐位置操作和下一节的除五校准都保持了这个区别。

## 10. KH13 与实际执行核查

对任意 homogeneous degree-six 多项式，\(\Delta^\alpha\) 杀掉某个坐标次数小于 \(\alpha_i\) 的项。若总次数恰为六且 \(\sum\alpha_i=6\)，仍能存活的项只能正好是 \(f^\alpha\)，其差分为 \(\prod_i\alpha_i!\)。因此 KH13 没有高阶污染或未说明的无限展开。一个 monomial 未用到的叶权在 evaluator 中设为零，但该叶子仍保留在图中。

全部冻结程序只复制到新的 reviewer 目录执行；作者目录未执行写操作。实际执行结果：

| 核查 | 实际结果 |
| --- | --- |
| 十一符号系数、平移和因式分解 | 全部重生成，精确一致 |
| 一般有限图 evaluator 的原定义系数 | 44 / 44 一致 |
| \(21111,111111\) 直接活动 subset 比较 | 50 / 50 一致 |
| 完整 607-LF 检查输出 | 与作者冻结 bytes 完全相同 |
| 正文 prefactor 行 | 11 / 11 精确一致 |
| 正文整数数组行 | 11 / 11 精确一致 |
| reviewer 补查的端点、低 \(m\)、inactive 叶源 | 6 / 6 原定义与证书一致 |

一般 evaluator 完整枚举每个诱导域的 spin 配置，用 \(\prod_e(1+t_e\sigma_u\sigma_v)\) 求矩。其
\[
\Xi(A)=\left(2^{-|A|}\sum_\sigma\prod_e(1+t_e\sigma_u\sigma_v)\right)^2
\prod_e(1-t_e^2)^{-1}
\]
正好恢复 (RKH2) 的所有 \(\cosh^2J_e\) 因子。connected activity 再由指定最小根所属完整分量的 partition 递推取得。随后按 (RKH4) 计算 \(B\)，没有调用 KH8、KH10 或其正性。因此它给出的 44 项是对活动/normalization/损失公式的有效独立校准。审稿者没有将作者所写 evaluator 冒称为自己独立编写。

原图校准为 \(m=6\) 的 \(t=1/4,1/2,3/4\)，以及 \(m=7,t=1/2\)，每图 30 个对称类 profile、全部 11 类。后一个 specialized activity checker 使用 \(m=6,7,8,12,20\) 和五个 \(t\) 值，完整求和 inactive 叶及补集；其五次 finite difference 对单位叶源计算的是五个 \(21111\) 指定 monomial 的总和，除以五正确，六次差分则直接给 \(111111\)。

补查程序由本审稿者另写，使用已经全文审核的原定义 ExactGraph class。覆盖空叶 \(m=0\)、单叶正耦合、单叶零耦合、\(m=4\) 零耦合不等/零权源、\(m=2,t=1/3\) 不等源、\(m=4,t=2/5\) 含 inactive 叶源。完整程序与 exact 输出一并冻结。有限检查用于排除具体转录和边界实现风险，不代替第 2–9 节的普遍代数证明。

## 11. 所有边界条件与未被证明的扩展

**\(J=0\)。** 所有 current counts 为零，完整分量全是单点；\(V_A=\sum_{i\in A}f_i^2\)，\(\Psi_A=\sum_{i\in A}f_i^5\)，所以 \(B_f=\sum_i f_i^6\)。这可直接证明，无需在取消因子后取模糊的极限。正文有理式的分母在 \(c=x=1\) 也非零，混合行因 \((c-1)\) 因子全部消失。

**\(m=0,1\)。** 空叶且 hub 权为零时 \(B=0\)。一个正源叶子被其自己的任何完整分量删除后，补集再无正源，因此 \(\Psi=f^5\)、\(B=f^6\)，与唯一存在的第六幂行一致。

**\(k>m\)。** 该支持型没有实际不同叶标签，所以在实际 polynomial 中不存在。正文已经显式限定这一点。不能计算一个形式行的正值后声称 graph 拥有不存在的物理标签。所有 fixed-\(\beta\) 操作在实际需要时均有足够叶子；孤立删除保留 \(m-1\ge k-1\)。

**零或不等叶权。** 没有除以任何 \(f_i\)；混合式是全体 coefficients 的多项式。设一部分 \(f_i=0\) 只消去 source monomial，不删除这些顶点或改变 \(x=c^m\)。不等权由 coefficient positivity 直接覆盖。

**hub 权、uniform coupling 与有限域。** hub 权为零同时决定方差没有 hub source 项、generator 没有 hub 查询项，以及空叶 hub 分量的 source mass 为零。加一个 hub 权就改变这些步骤。非 uniform couplings 不再只有 \(m,x=c^m\) 和三种 descendant 图参数，当前表没有覆盖它们。有限 \(J\) 假设明确；没有构造 infinite-volume clearing process，也没有通过格点嵌入把此图族与三维原法则作比较。

## 12. 最终判定与来源信用

完整原始双 current 归一化、connected activities、诱导余域方差、三类根分量求和、十一 monomial 系数、正整数证书、finite-difference 校准和所有实际端点均通过。没有使用任意 current positive association、CJN coupling derivative、Shlosman 高阶符号、Gaussian posterior 替代 law 或未发布的 spectral supplement。

DS1–DS3 的完整分量/核约定和 FS 的已有 support-four 范围已按其实际作者来源信用保留；source index 中 deeper reading 不被继承为新读。作者先前两个大支持系数通过完整前九行一起核验，因而这份判定不依赖一个错误的“只查两个新型即可推广 support-four”推论。

**PASS 只绑定本文首段标明的完整冻结作者 v1。** 后续如作数学或文字改动，应单独说明并检查与本次 exact text 的关系。所有作者、peer、历史 NI/RP/UE/Shlosman 文件保持原状；本次没有 remote write、repository 修改或 Forum 动作。原始三维临界非高斯共形标度极限仍开放。
