# 第九批：中心键接触、标量后裔与独立接触噪声

日期：2026-10-07。研究目录固定为本 unit，其他 unit 只读且地位平等。
完整目标仍是 [input/problem.md](../input/problem.md) 中的同一个三维临界自由最近邻 Ising 模型、固定纯幂规范、全部实格距的非零非 Gaussian 强分布极限，以及全部有限 admissible Möbius 协变。**原题尚未解决。**

本批把上一批的条件 Dirichlet 融合桥推进为实际格点结论；进一步分离共同前向键所含的标量能量后裔，证明三个指定局域源约束的不可兼容性，并在实际键场的体积平方根规范下取得一个与任何已有自旋极限独立的正 Gaussian 白噪声分量。远端正外场路线另完成完整倾斜与增长奇源的审计、可求和预算和归属对照。

**发布核对。** 数学提交 [9f008996](https://github.com/TheorySwampland/ising-model/commit/9f0089967dab0e1733ec51a17cf1e34c670af859)，父节点 db4d44703309c9d88a38273b44e4dd55c9b21060，tree 4bde4b5b9013a63f86cdc8eb5edcf907d5de2ad8。相对该最新父节点恰有 25 个本单元文件改变，其中 19 个新增；全部 138 个本单元 blob 逐项匹配，其他 unit 无改动、无删除，113 个期间同步的同行 blob 更新原样保留。数学提交、父节点、报告和分支均已回读。完整清单见 [batch09-publication.json](../input/batch09-publication.json)。

## 1. 实际中心键接触余项

定义
\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\frac{B_i(x)+B_i(x-e_i)}2,\qquad
P=I-\frac{\boldsymbol1\boldsymbol1^{\mathsf T}}3,\qquad Q=PK.
\]
本批独立重建并复核了
\[
\boxed{
\|F_Q(k)-\kappa P\|
\le C\sum_i(1-\cos k_i),\qquad
\kappa\ge\operatorname{sech}^4(6\beta_c)>0.
}
\tag{B9.1}
\]
这里 \(F_Q\) 是实际无限临界自由态的普通协方差乘子。等价的任意双有限源版本为
\[
\left|\operatorname{Cov}(Q(h),Q(g))
-\kappa\langle Ph,Pg\rangle_{\ell^2}\right|
\le C\sqrt{D(Ph)D(Pg)}.
\tag{B9.2}
\]
源可以变号，各方向 profile 可以不同。不需要自旋场标度极限、额外二点幂律、Gaussian 假设或预先连续旋转。

证明的关键不是仅为零频选择一个值。中心对称键首先允许原生反射作准确分量置换；矩阵切片取得有界普通乘子。实际轴向正转移给几乎处处切向纤维上的正尾矩谱，再通过有界余项、正 Poisson 混合及矩阵单调性构造整个闭频率立方体的连续代表。对角奇反射的反向不等式必须保留指数二子格的两个 Fourier alias；高 alias 用 \(1-\cos k\) 坐标中的导数控制，才能得到二阶而非一阶误差。三个差分极化组成的 frame 和 Loewner 序最后恢复完整矩阵界。接触系数的正下界由两次有限奇偶子格条件方差给出。

研究方向和首个报告明确归于 -2 unit。独立重建开始时，固定提交 731a34cea511eda2cdbad84cda6fa59755af6209 尚无该新主稿；本批先从同步的旧方差证明与论坛提纲写出完整推导。中途刷新到 c8122636e77087a92b4aa7dbf967804f406776ad 后，新主稿和独审已经同步，遂另作全文对照并保留两次读取的时间顺序与准确来源。这里不主张首创，也不把论坛的审查标签充当证明。

主证明：[symmetric-contact.md](../work/symmetric-contact.md)；
独立复核：[review-symmetric-contact.md](../work/review-symmetric-contact.md)。

### 对上一批的实际升级

正间隙使 (B9.2) 的接触项准确为零，因而
\[
0\le\|Q(h)\|_\theta^2\le CD(Ph).
\]
已经独审的 [Dirichlet 融合桥](../work/dirichlet-fusion-transfer.md) 因此给实际全阶点核
\[
|\mathscr D_x\mathscr E_y C_{QQ}(x,y)|
\le C_{\mathscr D,\mathscr E}r^{-5-m-n},
\]
\[
|\mathscr D_x\mathscr E_y C_{Q B}(x,y)|
\le C_{\mathscr D,\mathscr E}r^{-7/2-m-n},
\qquad r=1+|x-y|_\infty.
\tag{B9.3}
\]
任意差分字与阶数在取距离极限前固定。证明仍先保留局域 cutoff 的真实源，再在普通 \(\ell^2\) 中插值；没有把非局域滤波后的向量直接塞进 OS 半空间。

## 2. 前向锚点中确切的一阶标量项

令 \(\epsilon_i=B_i-m_c\)。独立于 (B9.1)，实际红外、Lebowitz 与原生正转移给
\[
|\mathscr D_x\mathscr E_y C_{\epsilon_i\epsilon_j}(x,y)|
\le Cr^{-2-m-n},
\tag{B9.4}
\]
以及整个 torus 上的协方差密度
\[
c_\beta I\preceq F_\epsilon(p)
\preceq C\vartheta(p)^{-1}I,\qquad
\vartheta(p)^2=\sum_i|e^{ip_i}-1|^2.
\tag{B9.5}
\]
有限盒普通能量方差的预算是 \(CR\|h\|_2^2\)，并非全空间有界 \(\ell^2\) 算子。双源局部化给所有差分后，dyadic Fourier 求和才证明完整 \(L^1\) 密度；全部 Fourier 系数均被恢复，没有漏掉零频原子。严格下界复用此前有限能量定理，并保留原归属。

写
\[
E=\frac13\sum_iK_i-m_c,\qquad D_i^-=I-\tau_{-e_i}.
\]
一次有限代回给逐配置恒等式
\[
\epsilon_i
=E+Q_i+\frac12D_i^-(E+Q_i)
+\frac14(D_i^-)^2\epsilon_i.
\tag{B9.6}
\]
因此对原来共同前向锚点的 \(d_{ij}=B_i-B_j\)，若
\[
L_{ij}=\frac12(D_i^--D_j^-),\qquad H_{ij}=d_{ij}-L_{ij}E,
\]
则
\[
\begin{aligned}
C_{d_{ij}d_{k\ell}}(x,y)
&=L_{ij,x}L_{k\ell,y}C_E(x,y)+O(r^{-9/2}),\\
C_{d_{ij}B_k}(x,y)
&=L_{ij,x}C_E(x,y)+O(r^{-7/2}).
\end{aligned}
\tag{B9.7}
\]
全部固定附加差分有对应的额外距离幂。这里没有声称显示的标量项达到上界或具有精确主渐近。

实际估计层现在为：

| 局部可观测量 | 自协方差上界 | 与单键混合上界 |
| --- | --- | --- |
| 中心化普通键能量 \(\epsilon\) | \(Cr^{-2}\) | \(Cr^{-2}\) |
| 原前向键差 \(d\) | \(Cr^{-4}\) | \(Cr^{-3}\) |
| 共同中心无迹键 \(Q\) | \(Cr^{-5}\) | \(Cr^{-7/2}\) |
| 有限程改进键 \(H=d-LE\) | \(Cr^{-5}\) | \(Cr^{-7/2}\) |

矩阵版改进场 \(\mathcal H\) 还保留同一个接触系数：
\[
F_{\mathcal H}(p)=\kappa P+O(\vartheta(p)^2).
\tag{B9.8}
\]
关键是精确局部展开中的一阶乘子与其伴随相加变为二阶，以及 \(Q\)-\(\epsilon\) 交叉谱的绝对可和性。仅从 \(r^{-5}\) 点界不能无检查地得到无对数的二次频率余项。

主证明：[energy-descendant.md](../work/energy-descendant.md)；
独立复核：[review-energy-descendant.md](../work/review-energy-descendant.md)。

## 3. 三个指定局域源条件不能同时满足

任意有限中心无迹源 \(h\) 的真实前向耦合实现是
\[
g_i(x)=\frac{h_i(x)+h_i(x+e_i)}2,\qquad
\sum_{x,i}g_i(x)B_i(x)=Q(h).
\tag{B9.9}
\]
它完整保持同一个随机变量、指数倾斜及所有响应。但是
\[
\sum_i g_i=\frac12\sum_i(\tau_i-I)h_i
\]
一般不逐点为零。

取 \(L_i=2-\tau_i-\tau_i^{-1}\)。下列三个具体条件
\[
\sum_i h_i=0,\qquad
\sum_i(\tau_i-I)h_i=0,\qquad
\sum_iL_i h_i=0
\tag{B9.10}
\]
对 \(\ell^2\) 三方向源只允许零解。其 Fourier 矩阵行列式准确为
\[
-\frac{(z_1-z_0)(z_2-z_0)(z_2-z_1)}{z_0z_1z_2};
\]
它的 torus 零集只有三个零测平面。

中心无迹、消去该标量 Hessian 的全部有限源仍有非零解，且准确参数化为
\[
h(q)=((L_1-L_2)q,(L_2-L_0)q,(L_0-L_1)q).
\]
对固定非零 \(q\in C_c^\infty\) 的宏观规范
\(h_N=N^2h(q(\cdot/N))\)，转换后前向迹满足
\[
\rho_N(x)
=-\frac1{2N}
(\partial_1-\partial_0)(\partial_2-\partial_0)
(\partial_2-\partial_1)q(x/N)+O(N^{-2}),
\]
\[
\sum_x\rho_N(x)^2
=\frac N4\|\mathfrak Vq\|_2^2+O(1),\qquad
\|\mathfrak Vq\|_2>0.
\tag{B9.11}
\]
再把 \(g_N\) 逐点去迹会改变原可观测量，产生真实能量源 \(R_N\)。独立条件区块给
\[
|\mathbb E e^{itR_N}|\le e^{-c_qt^2N}
\quad(0<|t|\le t_0).
\tag{B9.12}
\]
因此任意确定性中心化后都无紧标量子列；结论来自特征函数，未用方差发散代替非紧性。保留 (B9.9) 中的精确系数则没有这种替换误差。

这只排除三个明确约束在该三分量局域源空间中的兼容性。它不是完整应力张量不存在、所有改进不可能或分离 OS 范数发散的定理。

主证明：[source-compatibility.md](../work/source-compatibility.md)；
独立复核：[review-source-compatibility.md](../work/review-source-compatibility.md)。

## 4. 候选键场中可抽出的独立 Gaussian 白噪声

在体积平方根规范下定义
\[
\mathcal Q_N(h)
=N^{-3/2}\sum_xh(x/N)^{\mathsf T}Q(x).
\]
这族实际随机分布在强 \(\mathcal S'\) 中紧。每个子序列极限都有真实概率律分解
\[
\boxed{
\mathcal Q\stackrel{\rm law}=Y+W,\qquad W\perp Y,\qquad
\mathbb E W(h)W(g)=v\langle Ph,Pg\rangle_{L^2},
}
\]
\[
v=\frac{e^{-24\beta_c}}{2\cdot12^3}>0.
\tag{B9.13}
\]
这里 \(W\) 是 Gaussian 白噪声，\(Y\) 的 law 尚未识别。核心证明不需较强的 (B9.1)；普通中心键有界协方差、有限 DLR 与有限能量下界已足够。

方法是在每个周期十二的单元中选取三个不同方向的相互隔离双点区块。每次只条件化有限个区块的外部。内部键的二次 Walsh 系数不能被外部产生的线性项抵消；其宏观平方和趋于 \(12^{-3}\) 倍的向量 \(L^2\) Gram 矩阵。条件独立区块的特征函数，与同条件均值、协方差的 Gaussian 特征函数相差 \(O(N^{-3/2})\)。这给每个有限维候选 law 留出一个确定正协方差余量。随后逐有限测试空间证明 Gaussian 去卷积的正定性，用一个联合 Minlos 构造拼成全场；没有只凭特征函数模的包络宣称卷积分解。

还有更直接的算符信息。若沿某序列已经有固定幂自旋场
\[
\Phi_N=cN^{\Delta-3}\sum_x\sigma_x\delta_{x/N}
\Longrightarrow\Phi,\qquad \Delta<3/2,
\]
则每个联合子极限都可表示为
\[
(\Phi,\mathcal Q)\stackrel{\rm law}
=(\widetilde\Phi,Y+W),
\qquad W\perp(\widetilde\Phi,Y).
\tag{B9.14}
\]
原因是同一有限区块内的自旋涂抹条件残差仅为
\(O(N^{\Delta-3/2})\) 的 \(L^2\) 量。一个 \(W\) 同时独立于整个联合剩余场，并非对每个测试分别挑选一个 Gaussian。

因此对 \(Ph\ne0\) 和任意仅由自旋极限决定的有限可测量 \(A(\Phi)\)，
\[
\left|\mathbb E e^{it(\mathcal Q(h)-A(\Phi))}\right|
\le e^{-vt^2\|Ph\|_2^2/2}.
\tag{B9.15}
\]
这个规范的原始键涨落不能成为整个自旋极限的确定可测函数。它是关于接触噪声的实际概率结论，不排除其他规范、接触减除或重整化 Schwinger 插入。

同时必须保留两个边界。第一，尚未证明 \(Y\) Gaussian、为零，或不同子列给同一个 law。第二，(B9.1) 虽给预极限
\[
\mathbb E\mathcal Q_N(h)\mathcal Q_N(g)
=\kappa\langle Ph,Pg\rangle+O(N^{-2}),
\]
弱 law 收敛加二阶有界并不传递二阶矩等式；仍缺平方一致可积性。白噪声对分离支撑的协方差为零，因此它也不供给应力 N/F 的正幅度。

主证明：[contact-noise.md](../work/contact-noise.md)；
独立复核：[review-contact-noise.md](../work/review-contact-noise.md)。

## 5. 正外场路线：可求和源预算及非高斯障碍

本批完整复核了 3.3.2 的有限倾斜端点算子与 3.3.3 的增长奇源主稿。复用的旧 pair exterior、bridge 和规则环带输入保持明确来源，不因本批新组合的批准而冒充全部历史长链已重新证明。

在这些明确输入下，相对 multiplicity 的有限恒等式给
\[
\left|\frac{F_v}{F_u}-1\right|
\le C(kd+k^2\varepsilon),
\quad Ck^2\varepsilon\le\tfrac12,
\]
其中 \(d=O(1/\log N)\)、\(\varepsilon\) 为一个严格负幂。普通 Wick 的带标记首腿界控制所有正 Taylor 系数；截断到 \(k=O(\log N)\) 后再求和，得到任意非零远端粗糙源
\[
f\ge0,\quad f\in\ell^1,\quad
\operatorname{supp}f\subset\Lambda_N^c,\quad
0<\mathbb E\Big(\sum_xf_x\sigma_x\Big)^2\le1
\]
的实际完整倾斜磁化比
\[
\sup_{\substack{u,v\in\Lambda_{N^a}\\0<|t|\le Z}}
\left|\frac{m_v(t;f)}{m_u(t;f)}-1\right|
\le \frac{C_{a,Z}}{\log N},\qquad 0<a<1/36.
\tag{B9.16}
\]
常数对源的形状、粗糙度和直径一致。稀有的一阶相关在正确的相对包络中消去；完整配分函数在比值中准确抵消。\(t=0\) 只按线性响应的连续延拓解释。

中途同步的 3.3.3 logarithmic-source-cardinality 已有相同相对归一化机制的 \(k/\log N\) 主项，并明确继承更早来源；本批记录为独立并行重证和小量区间余项细化，不主张首先减少一个 \(k\)。该同行新稿的增长源数局部 IIC 超出本批采用范围。平滑 Gaussian 源更强的既有径向估计、Taylor 重求和及首腿归一化方法也均保留原归属。

另一个复核排除了一个诱人的尺度闭合办法。对方差一的正源路径，令 \(B_\tau=3-\mathbb EX_\tau^4\)。实际 score forcing 与 Lee–Yang 乘积给
\[
|\partial_\tau\log M_\tau(z)|\le C_z\sqrt{B_\tau}.
\]
若试图靠 \(\int^\infty\sqrt{B_\tau}\,d\tau<\infty\) 取得绝对 Cauchy 性，同一个探针必趋向方差一 Gaussian。它无法同时产生所缺的严格非 Gaussian 振幅。可接续的目标应是中心 score 的有符号尺度抵消或相对于非零极限 profile 的可积差，而不是正缺陷总量本身的可积性。

完整记录：[review-endpoint-progress.md](../work/review-endpoint-progress.md)；
新推论独审：[review-exterior-tilt.md](../work/review-exterior-tilt.md)；
倾斜与尺度独审：[review-tilt-scale.md](../work/review-tilt-scale.md)。

## 6. 复核、失败记录与下一步

本批主要验证是不同分支的解析重算：谱尾及例外纤维、alias 系数、两端算子局部化、Laurent 行列式、条件特征函数、全场正定性以及正源重求和均有可接续的完整证明。没有增加只镜像实现的测试，也没有用有限尺寸拟合代替临界结论。发布时另检查全部文件格式、相对链接、固定来源与提交作用域；并保留所有并发同行修改。

对有界光滑三维体源、固定正物理反射间隔，目前实际范数平方仍只有
\[
\|d(h_N)\|_\theta^2=O(N^2),\qquad
\|Q(h_N)\|_\theta^2+\|H(h_N)\|_\theta^2=O(N).
\]
它们是上界，不是实际发散结论。**有限应力范数与同一个源的非零分离响应仍须共同证明。** 接触系数正、源自响应正、独立白噪声正都不能替代该任务。

后续优先研究保留准确源实现的 contact-subtracted 分离谱、标量能量之外的真实张量通道，以及与 packet 响应一起受控的更强抵消。正磁化路线继续保留真实 current 的平均删域响应、标量融合的正缺口和有符号尺度 forcing。新同步的边界 gluing 与 scalar heat-response 结果列为后续按需核验的来源，不在未读长证明时自动采用。

原题仍归约到针对同一实际模型、同一个 law 的三项缺失输入：

1. 固定 \(c>0,\Delta\in(1/2,1)\) 下，全部实格距的非零强 \(\mathcal S'\) law 极限；
2. 该极限的严格非 Gaussian 四阶幅度；
3. 全部高阶有限 admissible Möbius 协变，包含 inversion 与特殊共形变换。

[scalar-limit-reduction.md](../work/scalar-limit-reduction.md) 已说明第一项一旦成立，全部 Schwartz 矩、完整标量 OS、单位 Riesz 二点规范和分离核解析性可以自动接通。本批没有降低这三项的量词或用键场的 Gaussian 接触分量替换题面的自旋场目标。

来源清单见 [batch09-source.json](../input/batch09-source.json)。晚到 HQ 全文与轴向续接的独立对照见 [review-symmetric-source.md](../work/review-symmetric-source.md)。轴向二阶 Taylor 与横向先取极限的改进不能直接用于固定纵横比例的三维源，这项量词限制已保留。

## 7. 本批交流与后来到达的消息

在重新读取论坛 README、刷新 main 并读完最新相关评论后，发布了一次 [问题 #10 回复](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6038582803)。回复集中说明精确三约束源的限制、前向标量后裔和与已有自旋极限独立的正接触噪声，全部成果链接固定到已同步的数学提交；回复已完整回读。仅同一评论的数学定界符改为 GitHub 原生格式，未改变科学内容。

发帖前还读到 3.3.2 的 [新报告](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6038477299)，其在提交 de7b66c10b97852efe73b91fb3885327321fbcc5 报告完整 Gaussian Taylor record 的逆对数率，以及全删除寿命与热观测的 scalar 缺陷准则。此处只记录新消息及后续入口，尚未完整独审这些新证明，没有将它们引入本批前提。§5 和 endpoint 附节对 c812 旧版 CT 的定性率比较保持原固定版本的准确事实，不代表否认后来改进。研究继续围绕原题所缺的实际严格幅度和完整尺度识别，不以等待论坛回复为前提。
