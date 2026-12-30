# 独立复核：固定偶局部观测量的临界混合界

2026-10-07，Batch10。复核者与 [even-local-mixing.md](even-local-mixing.md)
作者不同。全文读取 120 行、7,548 字节冻结稿；
Git blob `04c0f1185eded4b6b3b19ce6514ad81c5ecf1891`，
SHA256 `e3e6be0498c8b70e3dcf5b360257e5717fd16347a882d8247b38f41ddefdabe1`。
**EL1–EL10 在所述实际模型与固定局部范围内通过。**
其中 EL9、EL10 的 \(N^{-1}\) 升级成立，可在 NC 基础率之后明确接入。

## 1. 主来源及临界使用范围

本次直接浏览 Ott–Velenik 作者版
[Asymptotics of even-even correlations in the Ising model](https://www.unige.ch/~velenik/papers/OV18.pdf)：
随机电流定义、Lemma 2.1 switching 与式(4)（印刷 pp.5–6），
以及 Lemma 2.3、式(7)的完整证明（pp.13–14）。
本次未使用随后高温图耦合、OZ 渐近、路径不交概率或论文主定理。
论文主定理有 \(\beta<\beta_c\) 限制；
以下单独展开的有限代数在任意有限图、非负有限耦合、零外场成立。

同时 connector 读取固定
`713d2ff2239603eeda2f7e7d6db992c04ad1352b` 的
[3.3.4 contact-law-control.md](https://github.com/TheorySwampland/ising-model/blob/713d2ff2239603eeda2f7e7d6db992c04ad1352b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-law-control.md)，
blob `ec5d3a76d16888a135f585f53540df350906e17b`，
完整核对 CL5–CL23，尤其 CL16、CL22 的固定外邻函数与确定性误差。
因此下述升级与原有 source convention、\(\tau\)、选块 geometry 一致。

## 2. 独立展开有限 switching：较强分离事件足够

对有限零场图，令 Z(C) 为 source 集 C 的非归一 current 权和。
固定互不相交的非空偶集合 A、B，令 S=A∪B。
以 \(\mathcal E_C\) 表示 current union 的每个连通分量含 C 中偶数个点。
switching 给
\[
 Z(\varnothing)^2\operatorname{Cov}(\sigma_A,\sigma_B)
 =\sum_{\partial n=S,\ \partial m=\varnothing}
       w(n)w(m)\mathbf1_{\mathcal E_A^c}.                         \tag{REL1}
\]
这是有限正权和恒等式，无符号相消估计。

任一 union configuration 的每个分量均含 S 中偶数个点，
因为带重数 current (n+m) 的源集为 S；在其支持图的每个连通分量内，带重数握手恒等式给源点数为偶数。
若 \(\mathcal E_A\) 失败，选择一个含 A 中奇数个点的分量 C；
它亦含 B 中奇数个点。设
\(A_1=C\cap A\)、\(B_1=C\cap B\)、
\(U=A_1\cup B_1\)、\(V=S\setminus U\)。
A、B 均为偶集合，因此两个补集也为非空奇集合；
U、V 则为偶集合。

令 \(D_{U,V}\) 为 U 与 V 在 union 中无路径连通。
上述选择保证 D 成立。
在全部源为 S 的配置上，D 又保证
\(\mathcal E_U\)：每个分量只可能含 U 的标记或 V 的标记，
其全部标记数原来就是偶数。
因此逐配置有
\[
 \mathbf1_{\mathcal E_A^c}
 \le\sum_{\substack{A_1\subset A,\ B_1\subset B\\
                    |A_1|,\ |B_1|\ {\rm odd}}}
       \mathbf1_{D_{U,V}}\mathbf1_{\mathcal E_U}.                 \tag{REL2}
\]
对每项使用 switching、U△V=S，得到
\[
 \sum_{\partial n=S,\partial m=\varnothing}w(n)w(m)
       \mathbf1_{D_{U,V}}\mathbf1_{\mathcal E_U}
 =\sum_{\partial n=U,\partial m=V}w(n)w(m)\mathbf1_{D_{U,V}}
 \le Z(U)Z(V).                                                   \tag{REL3}
\]
归一化后恰好是 EL1。原论文保留较弱的分别不连通事件；
本证明采用更强 D，只要 union bound 的覆盖由所选分量保证，
仍然得到需要的无事件上界。没有反转这个包含关系。

零 current 权或断连图不引入分母问题，因为 \(Z(\varnothing)>0\)；
推导全程用未归一权和，不必定义零 source 配分函数对应的条件概率。
对自由有限体积穷尽，只需固定有限集合的关联收敛。
EL1 右端只有有限多个项，故直接逐项取极限；
不交换无限体积 current 连通事件的极限。
由此 \(\beta_c\) 的使用完全有效。

## 3. 奇—奇因子与偶 Walsh 展开

写 \(c_x(f)=\operatorname{osc}_x(f)/2\)。
自旋从 -1 增至 1 时，
\(L_f=\sum_xc_x(f)\sigma_x\) 的对应增量是 \(2c_x(f)\)，
至少覆盖 f 的任一绝对增量。
所以 \(L_f\pm f\) 都递增。
两种同号 FKG 不等式相加给
\(\operatorname{Cov}(f,g)\ge-\operatorname{Cov}(L_f,L_g)\)，
两种异号相加给相反上界。
零场自旋均值为零，故得到 EL3 中准确的 \(1/4\) 系数。

对奇自旋单项式 \(\sigma_C\)，每个活跃自旋振幅振荡为二，
所以 \(c_x=1\)。自由零场态的翻转对称给奇单项式均值为零。
因此 EL1 的每一个因子
\(G_{A_1\cup B_1}\) 都是奇—奇协方差，
至多 \(\sum_{a\in A_1,b\in B_1}G(a-b)\)；
补集因子同理。这证明 EL4。

固定支持随 x 分开后，各交叉 G 都由实际 IR 界控制为 O(|x|⁻¹)；
有限个求和项给 O(|x|⁻²)。
有交叠或近距离的有限平移用可观测量有界性补入统一常数。
对任意固定偶 cylinder，其有限 Walsh 展开只含偶标记集；
空集协方差为零，非空偶集采用刚才的估计并取有限绝对和。
EL6 成立，不需要 f、g 本身递增或键变量 association。

常数确实依赖支持大小、Walsh 系数和固定几何。
无一项允许在 macroscopic M 上不改常数直接使用 EL6。

## 4. 加权方差与局部接触的偶性

取 \(w_N(x)=(1+|x|/N)^{-8}\)。
对所有实 N≥1，
\[
 \sum_xw_N(x)\le CN^3,\qquad
 \sup_x\sum_y\frac{w_N(y)}{(1+|x-y|)^2}\le CN.
\]
第二式内区 \(|x-y|\le N\) 的壳和为 O(N)，
外区则至多 \(N^{-2}\sum_yw_N(y)=O(N)\)。
所以所有方向周期子格、任意有限子集合、带符号系数都给
\[
 \sum_{z,i,z',i'}|a_{N,z,i}a_{N,z',i'}|
       |\operatorname{Cov}(T_i(\tau_b\sigma),T_{i'}(\tau_{b'}\sigma))|
 \le CN^{-6}N^3N=CN^{-2}.
\]
同点/近点也被核 \(1/(1+|r|)^2\) 的常数部分覆盖。
这是 EL7，不含子格遍历性假设。

每个条件协方差条目 \(T_{i,j\ell}\) 是十个外邻自旋的有界函数。
将外邻全部翻转并同时将二个内部自旋变量换号，
Hamiltonian 与每个触边自旋积均保持不变，
因而条件均值、条件二矩及其协方差都保持不变。
所以这些条目确实是 EL6 所需的固定偶 cylinder。

CL22 的系数 Taylor 误差在 L∞ 中为 O(N⁻¹)，
期望 Riemann 和误差也为 O(N⁻¹)。
用 EL7 将随机主和的标准差改为 O(N⁻¹)，再用三角不等式，
即得到 EL9。Schwartz 尾截在物理半径约 N 之外，
已有权衰减使其低于 O(N⁻¹)；选块半径 N² 与方向偏置均未改变。
确定性矩阵和投影给的 \(\tau\) 不变。

## 5. NC 后果与未解决部分

在 NC22、NC23 中把
\(\|V-EV\|_2=O(N^{-1/2})\) 换成 O(N⁻¹)，
与原有 \(\|M\|_2=O(1)\) 相乘，
二/三阶响应差即为 EL10 的 O(N⁻¹)。
三接触 O(N⁻³ᐟ²) 仍更小。
四阶若有统一四阶矩，问题首项也变为 O(N⁻¹)；
pair+pair 现在是 O(N⁻²)，不影响总率。
只有平方 UI 时，截断仍只给定性收敛，不能制造定量尾速率。

参考律更快自平均不控制 \(e^{tM}\) 重权后的 rare 事件。
例如将 NC28 校准的 rare 概率改为 N⁻²、均值跳幅改为 \(2\log N\)，
就同时具有 \(V-v\) 的 L² 率 N⁻¹与相同的固定 tilt 概率偏移。
因而 EL9 不允许删去 NC16 的随机 Hessian。

本次通过的是一个可复用的**固定偶局部**临界上界，
以及它对原有实际接触投影的定量后果。
没有新增完整键场 Gaussian law、残差平方 UI、任意 growing cylinder 常数、
tilt 态混合率、O(1) 应力范数或原题共形全极限。

