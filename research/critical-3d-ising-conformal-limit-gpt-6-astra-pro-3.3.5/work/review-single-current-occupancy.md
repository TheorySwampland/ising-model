# 真实单电流删域响应下界的独立复核

日期：2026-10-07。复核 [single-current-occupancy.md](single-current-occupancy.md) 的有限图证明、随机删域接口及精确核验实现。

**结论：数学主体通过独立复核，可以冻结。** 删点集二点损失确实给真正单电流源簇的命中下界；删边响应还控制该边在真实源簇中开启的概率。证明没有假定 current 的 FKG 或任意域随机单调性。作者已补齐 \(a\ne b\)、\(Z_A^G>0\) 的比值定义范围，并已纳入本次复核提出的源簇开启边加强。没有剩余阻断性修正。

本稿检验的是有限图定理及其已明确的有限外盒量词。完整三维临界格点中的宏观平均删域响应正下界仍未证明。

## 1. 源和无源配分函数的共同规范

固定有限简单图 \(G=(V,E)\)，非负耦合 \(K_e\)，两个不同源点 \(a,b\)，且 \(Z_{ab}^G>0\)。无源 current 配分函数为
\[
Z_\varnothing^G
=\sum_{\partial n=\varnothing}\prod_e\frac{K_e^{n_e}}{n_e!}
=2^{-|V|}\sum_{\sigma\in\{-1,1\}^V}
e^{\sum_eK_e\sigma_{e_-}\sigma_{e_+}}.
\tag{R1}
\]
每个孤立顶点对 current 配分函数的因子是 \(1\)，因为它不引入边 multiplicity。在自旋表达中，孤立顶点的求和因子 \(2\) 恰被 \(2^{-|V|}\) 抵消。

因此删点可统一解释为：保留原来的全部顶点，将与删点相接的边耦合置零。这样 \(G\setminus S\)、\(G\setminus D\) 等各图的 \(Z_\varnothing\) 使用同一规范。若改用未除 \(2^{|V|}\) 的自旋配分函数，则必须另外跟踪删去顶点的因子；作者采用的 current 规范避免了这项歧义。

源 current 的每个支持分量包含偶数个奇度点。所以当源集为 \(\{a,b\}\) 时，源簇 \(C_n(a)\) 必然包含 \(b\)。这使第 3 节的所有源簇集合都满足 \(a,b\in S\)。

删域后允许 \(Z_{ab}^{G\setminus D}=0\)。此时相关函数比值的分子为零，相关未归一化源簇和也为零；不能另外定义一个分母为零的删域源测度。主稿 (4.5) 已采用这一正确解释。

## 2. 源簇分解与共享边

### 2.1 真正单簇的外部确实是无源 current

令 \(k_{ab}(S)\) 为 \(G[S]\) 上边界为 \(\{a,b\}\)、支持连通全部 \(S\) 顶点的 current 权重和。事件 \(C_n(a)=S\) 强迫所有从 \(S\) 到 \(V\setminus S\) 的边 multiplicity 为零；每条这种边的未归一化权重是 \(1\)。

因此内部和外部权重独立分解为
\[
\mathbb P_G^{ab}(C=S)
=\frac{k_{ab}(S)Z_\varnothing^{G\setminus S}}{Z_{ab}^G}.
\tag{R2}
\]
外部 current 没有源，故在该条件下其分布就是删域的无源 current。这里的条件是完整真实源簇的顶点集合，不是任意几何外盒，也不是一个额外添加的无源样本。

### 2.2 \(\log Z_\varnothing\) 的超模性适用于共享端点的边

对固定顶点集，
\[
\partial_{K_e}\log Z_\varnothing
=G_{e_-e_+}\ge0,
\]
\[
\partial_{K_e}\partial_{K_f}\log Z_\varnothing
=\operatorname{Cov}(\sigma_{e_-}\sigma_{e_+},
                     \sigma_{f_-}\sigma_{f_+})\ge0.
\tag{R3}
\]
后一项是 Ising 的 GKS，不是 current 的正关联。

可从本次直接重读的 [ADC, Lemma 3.3、式 (3.6)](https://arxiv.org/pdf/1912.07973v4) 独立核验所需 GKS：切换恒等式中的指示函数不超过 \(1\)，故对任意源集合有
\[
Z_AZ_B\le Z_{A\triangle B}Z_\varnothing.
\]
除以 \(Z_\varnothing^2>0\) 得相应自旋单项式协方差非负。共享端点由对称差自动处理，零耦合边界也合法；不需要除以可能为零的有源 \(Z_A\)。

对两个边集 \(F_1,F_2\)，以交集为固定底图，将两组不相交的新增边耦合分别乘以 \(s,t\in[0,1]\)。对 \(\log Z_\varnothing\) 的 \(s,t\) 混合导数是带非负系数的 (R3) 之和，积分后得到
\[
Z_\varnothing(F_1)Z_\varnothing(F_2)
\le Z_\varnothing(F_1\cap F_2)Z_\varnothing(F_1\cup F_2).
\tag{R4}
\]

对不相交的 \(S,D\)，取
\[
F_1=E(G\setminus S),\qquad
F_2=E(G\setminus D).
\]
则
\[
F_1\cap F_2=E(G\setminus(S\cup D)),
\]
但
\[
F_1\cup F_2=E(G)\setminus E(S,D).
\tag{R5}
\]
所以必须在 (R4) 后再用 \(\partial_{K_e}\log Z_\varnothing\ge0\)，把遗漏的 \(S\)-到-\(D\) 边加回。这才得到
\[
\frac{Z_\varnothing^{G\setminus S}}{Z_\varnothing^G}
\le
\frac{Z_\varnothing^{G\setminus(S\cup D)}}
     {Z_\varnothing^{G\setminus D}}.
\tag{R6}
\]
主稿已经明确这一步，没有把并集误写成完整边集。

## 3. 删域命中下界

假设 \(D\cap\{a,b\}=\varnothing\)。对避开 \(D\) 的源簇 \(S\) 使用 (R2)、(R6)，
\[
\begin{aligned}
\mathbb P_G^{ab}(C\cap D=\varnothing)
&=\frac1{Z_{ab}^G}
\sum_{\substack{S\subseteq V\setminus D\\a,b\in S}}
k_{ab}(S)Z_\varnothing^{G\setminus S}\\
&\le
\frac{Z_\varnothing^G}
     {Z_{ab}^GZ_\varnothing^{G\setminus D}}
\sum_{\substack{S\subseteq V\setminus D\\a,b\in S}}
k_{ab}(S)Z_\varnothing^{G\setminus(S\cup D)}\\
&=\frac{G_{ab}^{G\setminus D}}{G_{ab}^G}.
\end{aligned}
\tag{R7}
\]

最后一个求和正是 \(G\setminus D\) 的未归一化源簇分解：\(S\) 与 \(D\) 不相交时，内部图 \(G[S]\) 和相应 \(k_{ab}(S)\) 没有变化。于是
\[
\boxed{\quad
\mathbb P_G^{ab}(C\cap D\ne\varnothing)
\ge1-\frac{G_{ab}^{G\setminus D}}{G_{ab}^G}.
\quad}
\tag{R8}
\]
GKS 保证右侧在 \([0,1]\)。若删去 \(D\) 断开源点，右侧是 \(1\)，与所有源路径必须经过 \(D\) 相容。

限制在任意集合族 \(\mathcal E\) 的同一项和，还给主稿的带 \(G_{ab}\) 权重的受限源簇比较。这是一个特殊限制事件不等式；它没有推出全部 current 事件的域随机单调性。

## 4. 删边损失控制真正源簇中的开启边

对 \(e=\{u,v\}\)，记
\[
p_A=\mathbb P_G^{ab}(n_e>0),\qquad
p_0=\mathbb P_G^\varnothing(n_e>0),
\]
\[
r=\mathbb P_G^{ab}(n_e>0,\ u,v\in C),\qquad
s=\mathbb P_G^{ab}(C\cap\{u,v\}\ne\varnothing).
\]
开边一旦触到源簇，两个端点都在源簇，所以这一定义的 \(r\) 与作者最初的“开启且触及源簇”完全相同。

### 4.1 外部开启概率的比较

当两个端点都不在 \(C\) 时，条件于 \(C=S\)，边 \(e\) 属于删域无源 current。其开率是
\[
\mathbb P_H^\varnothing(n_e>0)
=1-\cosh K_e+\sinh K_eG_{uv}^H.
\tag{R9}
\]
这可以由 \(n_e=0\) 的权重与单边高温展开直接验证。GKS 给 \(G_{uv}^H\le G_{uv}^G\)，故外部开率至多 \(p_0\)。于是
\[
p_A\le r+p_0(1-s).
\tag{R10}
\]

因 \(s\ge r\) 且 \(r\le\min\{h_{ab}(u),h_{ab}(v)\}\)，
\[
p_A-p_0
\le r-p_0s
\le(1-p_0)r
\le(1-p_0)\min\{h_{ab}(u),h_{ab}(v)\}.
\tag{R11}
\]
中间的 \(r\) 加强已由作者采纳为 (5.6a)。

### 4.2 两个规范比值与物理响应

令 \(G\setminus e\) 只把该边耦合置零。则
\[
1-p_A=\frac{Z_{ab}^{G\setminus e}}{Z_{ab}^G},
\qquad
1-p_0=\frac{Z_\varnothing^{G\setminus e}}{Z_\varnothing^G}.
\]
所以
\[
\frac{p_A-p_0}{1-p_0}
=1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^G}.
\tag{R12}
\]

对任意 \(Z_A^G>0\)，单边展开的两个方程组成矩阵
\[
\begin{pmatrix}Z_A^G\\Z_{A\triangle\{u,v\}}^G\end{pmatrix}
=
\begin{pmatrix}\cosh K_e&\sinh K_e\\
\sinh K_e&\cosh K_e\end{pmatrix}
\begin{pmatrix}Z_A^{G\setminus e}\\
Z_{A\triangle\{u,v\}}^{G\setminus e}\end{pmatrix}.
\]
其逆矩阵只需把两个 \(\sinh\) 项变号。因此
\[
\frac{Z_A^{G\setminus e}}{Z_A^G}
=\cosh K_e-\sinh K_e\frac{G_{A\triangle\{u,v\}}}{G_A}.
\tag{R13}
\]
作者已将该式限定于分母非零的源集合。

代入 (R12)，得到
\[
1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^G}
=
\frac{\sinh K_e}{\cosh K_e-\sinh K_eG_{uv}}
\left(\frac{G_{abuv}}{G_{ab}}-G_{uv}\right).
\tag{R14}
\]
分母至少为 \(e^{-K_e}>0\)，括号由 GKS 非负，并恰等于
\[
\partial_{K_e}\log G_{ab}.
\]
重复标签按对称差处理，故 \(e\) 接到源点时同样有效。

结合 (R11)–(R14)，完整加强为
\[
\boxed{\quad
\min\{h_{ab}(u),h_{ab}(v)\}
\ge r
\ge1-\frac{G_{ab}^{G\setminus e}}{G_{ab}^G}.
\quad}
\tag{R15}
\]
这不是把无源或簇外边的开启概率冒充源簇边概率。

## 5. 有限能量、枝图与一个明确核验

给定 current 的奇偶子图 \(\eta\)，各边 multiplicity 独立；奇边必开，偶边开率为
\[
p_e=1-\operatorname{sech}K_e.
\]
所以支持可按 \(\eta\cup\omega\) 构造，其中 \(\omega\) 是独立 Bernoulli 边集。这验证作者的源版本分解、确定路径下界及相邻占据比较。条件于其余边后，剩余一条边的奇偶性已被源约束确定；其开率为 \(1\) 或 \(p_e\)，所以相邻比较不使用 current FKG。

在树的源主路径外接长度 \(m\) 的枝，枝上奇偶性全部为偶，各边独立。真正单 current 的枝端占据为 \(p^m\)；加独立无源 current 后，每条枝边的并集开率为
\[
1-\operatorname{sech}^2K=\tanh^2K.
\]
因此比值为
\[
\frac{p^m}{(\tanh^2K)^m}
=(1+\operatorname{sech}K)^{-m}.
\]
该反例对每个固定正耦合都指数趋零。删除树枝不改变主路径的自旋二点函数，故删域响应可以为零而真实占据仍为正；(R8) 是下界，不是恒等式。

精确脚本使用 \(K=\log2\)，三个状态 \(n=0\)、正偶数、奇数的权重为 \(1,1/4,3/4\)，已经把各自无限 multiplicity 级数求和。全图乘以 \(4^{|E|}\) 后作整数枚举，不是 multiplicity 截断。

一个可以手算对照的例子是三角形，源为一条边的两个端点。令 \(t=\tanh K=3/5\)，则
\[
G_{ab}=\frac{t+t^2}{1+t^3}=\frac{15}{19}.
\]
删除源边后相关为 \(t^2=9/25\)，所以删边损失为 \(68/125\)。奇偶子图只有源直边与绕行两边两种，概率分别为 \(5/8,3/8\)，故源边在真实源簇中开启的概率为
\[
\frac58+\frac38\cdot\frac15=\frac7{10}.
\]
这直接核对了
\[
\frac{68}{125}\le\frac7{10}\le1
\]
及其事件含义，与现有报告一致。

已检查 [single_current_occupancy.py](../check/single_current_occupancy.py) 和 [报告](../check/single_current_occupancy.json) 的源奇偶、零边删域、簇搜索与分母定义。报告覆盖四图、25 条边、82 个删点集，并保留了 (R15) 的源簇边概率。本复核没有新增大规模枚举；一般结论由前述证明承担。

## 6. 随机源簇删域与真实四点事件

令四个源点互异、两条真正源 current 独立，\(C_1=C_{n_1}(a)\)、\(C_2=C_{n_2}(c)\)，且两种源测度都存在。给定 \(C_1=S\)，第二条 current 的分布仍为原图上的 \(\mathbb P_G^{cd}\)。

若 \(S\) 含 \(c\) 或 \(d\)，两簇必相交，定义 \(R_{cd}(S)=0\) 正确。否则对第二条 current 用 (R8)，得到
\[
\mathbb P(C_1\cap C_2\ne\varnothing\mid C_1=S)
\ge1-R_{cd}(S).
\]
取期望，
\[
\mathbb P(C_1\cap C_2\ne\varnothing)
\ge\mathbb E_G^{ab}[1-R_{cd}(C_1)].
\tag{R16}
\]
两条源簇相交蕴含联合支持中 \(a\) 与 \(c\) 连通，因此进入精确四点公式的真实事件概率至少为 (R16)。反向包含没有被使用；联合支持还可以通过交替的其他分量连通。

本次也直接重读 [ADC, Lemma A.1 及式 (A.7)](https://arxiv.org/pdf/1912.07973v4)。若 \(\widetilde C_1=C_{n_1+n_0}(a)\) 为增强源簇，该恒等式给真实四点事件概率
\[
q^{\mathrm{true}}=\mathbb E^{ab,\varnothing}
[1-R_{cd}(\widetilde C_1)].
\]
因为 \(C_1\subseteq\widetilde C_1\)，Ising 删域单调性使
\[
R_{cd}(\widetilde C_1)\le R_{cd}(C_1),
\]
故同一最后下界亦从既有增强删域恒等式得到。作者对其归属的说明正确；本稿新增证明的更具体内容是中间的真正单簇相交事件本身满足 (R16)。

只证明两簇分别命中同一个确定宏观区域，不等于证明两簇相交。作者将删域取为另一条完整真实源簇并先条件化，避开了这一常见错误。

## 7. 外盒与标度量词的最终核查

对确定有限删集 \(D\)，有限盒相关函数的自由体积极限存在，因而 (R8) 给相应有限盒命中概率的 \(\liminf\) 下界。这并不单由局部弱收敛自动成为无限 current 连通事件的下界：命中可以经过任意远的路径，相关事件不是一个固定有限 cylinder。

对随机 \(C_1\)，逐个固定删域的相关收敛更不足以交换 \(\mathbb E[1-R_{cd}(C_1)]\) 与外盒极限。作者明确要求固定宏观尺度下有限外盒的一致下界或相应 \(\liminf\)，这正是安全的待证输入。

四源取样权重也已经补齐：在每个有限外盒中使用该盒的二点函数定义 \(\pi_{ij,a}\)；固定 \(a\) 时紧支撑的源位置集合有限，其相关权重及非零归一化分母随外盒收敛。真正 \(q\) 可通过精确四点相关比值取外盒极限。随后才令格距趋零。

因此宏观平均删域响应的严格正下界一旦另行证明，确可接到已有四点非高斯证书；本稿没有证明这个平均下界，也没有用整空间二点幂律替代随机孔洞域相关估计。

本次独立复核的外部数学核对限于实际使用的有限 switching/GKS 与 ADC 删域恒等式。作者另列的新文献范围不作为以上证明的额外前提。所有主证明、范围澄清及加强均已与最终作者稿对照，无剩余修正。
