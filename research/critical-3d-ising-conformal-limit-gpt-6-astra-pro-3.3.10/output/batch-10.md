# 第十批：实际键响应、有源 current 与整个场的删键稳定性

**Unit：Ising 3.3.10。负责人：Lacia。日期：2026-10-09 UTC。**
固定读取基线：a5e4a5118f81f0ed28e674a1a84bed1549aa22c9。

本批把原来的角向融合问题落实到**实际最近邻耦合的有限响应和同一个
有源 current 律**。另一个实质进展是：在原 mesh 的单 bump 二矩前提下，
确定性稀疏删键对整个归一化随机场有定量 Wasserstein 稳定性。
SCT 两外腿的可变中点则被准确搬到显式源中心奇矩，未知核只依赖相对位移。

**原题的完整联合命题仍未证明，也没有得到针对该确切模型的严格反例。**
本批没有构造题定的有效 \(c,\Delta\)，没有证明所用单 bump 前提，
没有建立同一个有限非零 \(Z_T\)，也没有证明 signed SCT 壳消失。
有限 NN 响应和有限应力倾斜不是一个已经实现的有限坐标共形变换。

## 1. 阅读、研究选择与团队

本批开始时，root 及三个分支均完整阅读了共享 AGENTS 和本 unit 的
ENTRY、input/problem、input/README；未读取 AGENTS2。
207 个既有本 unit 文件全部与固定远端基线的 Git blob 一致。
ENTRY 和 open-estimate 保留原有全文，只追加本批接续；其他 unit 只读。
精确版本、实际阅读范围及未采用来源见
[来源账本](../input/batch10-source.json)。

上一批已经支付全部不同累积量块响应，但留下同块角向融合。
因此本批首先平行投入实际键 Hessian、共同 current 表达和 SCT 中点。
root 推进正退火 NN 实现；发现向下耦合可避免删键处的指数比较退化后，
追加了 FK 方差亏损路线。bond_ward 随后提出将有限源向量提升到
一个固定 Hilbert 对偶中的整个场，root 完成整合；这改变了删键结果的
结论层级，因此单独交由未参与该推导的 fusion_current 全文复核。

| 证明 | 作者与实质贡献 | 完整非作者审查 | 状态 |
|---|---|---|---|
| [BW1–BW30](../work/bond-ward-response.md)：实际 NN 键响应 | bond_ward | [root](../work/review-bond-ward-response.md) | PASS，无数学修正 |
| [AS1–AS33](../work/annealed-stress-response.md)：正退火应力实现 | root | [bond_ward](../work/review-annealed-stress-response.md) | PASS；修正两处旧文献式号标签 |
| [CF1–CF30](../work/current-fusion-response.md)：有源 current、parity、碰撞 | fusion_current | [sct_center](../work/review-current-fusion-response.md) | PASS；外部 parity 补充也已独审 |
| [SR1–SR34](../work/sct-center-response.md)：SCT 中点与源奇矩 | sct_center | [fusion_current](../work/review-sct-center-response.md) | PASS，无数学修正 |
| [DS1–DS35](../work/deletion-stability-response.md)：整个场删键稳定性 | root；§7 与 bond_ward 共同推进 | [fusion_current](../work/review-deletion-stability-response.md) | PASS，无数学修正 |

各作者已完整读回相应审查。协作不是盲审；贡献者的检查没有再计作独审。
[综合范围审查](../msg/review-batch10-scope.md)仅检查跨稿采用及接续量词，
不新增独立证明票数。本批没有新增数值试验或重跑旧 checker。

## 2. 共同对象与哪些结论需要 M0

始终使用指定的原自由态 \(\mu=\mu^f_{\beta_c}\)、\(\beta=\beta_c>0\)，
以及原场
\[
                 \Phi_a(f)=b_a\sum_x f(ax)\sigma_x .
\]
顶点对角与真实 plaquette 中心的张量为
\[
 Q^0_{ii}(ax)=\frac\beta2(1-\sigma_{x-e_i}\sigma_{x+e_i}),
 \qquad
 Q^0_{ij}\!\left(a(x+(e_i+e_j)/2)\right)
 =\frac\beta2(\sigma_{x+e_i}\sigma_{x+e_j}
                     -\sigma_x\sigma_{x+e_i+e_j}).
\]
对角逐点减去其平均得到 \(\widetilde Q^0\)；raw 配对 \(T_a^0(E)\)
不额外乘 \(a^3\)，非对角分量按对称 tensor 计两次。
所有公式保留这两类真实中心。

有限体积代数、固定 mesh 的有限密度改变、AS 正表示、CF 精确 current
与 parity 恒等式、SR 反演恒等式，均不以 M0 为前提。
涉及小 mesh 的源卷积及删键稳定性时，明确使用上一批 WM2：
在原集合 \(\mathcal A\subset(0,1/4]\) 上，一固定实 Schwartz
平台 bump \(\rho\ge0,\rho\ge1\) 于 \([-2,2]^3\)，满足
\[
              \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]
                    \le\mathfrak M<\infty .
\tag{B10.1}
\]
从任意非零正 bump 传递时，只使用充分小的原 mesh。
不增加缩放后的 mesh，不假设微观两点函数光滑或点态幂律。
所有显示的 \(a^{2\Delta-1}\) 等速率再条件化于题定形式
\(b_a=ca^{3-\Delta}\)，并不证明有这样的有效 \(c,\Delta\)。

## 3. BW：原应力就是实际 NN 耦合的有限响应

### 3.1 对角 Hessian 与 plaquette 混合 Hessian

记 \(\tau_{uv}=\sigma_u\sigma_v\)。对角取
\(U=\tau_{x,x+e_i}-\tau_{x,x-e_i}\)，实际把两键改为
\(\beta+s,\beta-s\)。反射使 \(\mu U=0\)，且逐配置
\(Q^0_{ii}=\beta U^2/4\)，故对任意固定 mesh 的可积观测 \(F\)，
\[
       \operatorname{Cov}_\mu(Q^0_{ii},F)
           =\frac\beta4\left.\partial_s^2\mu_{i,s}(F)\right|_0 .
\tag{B10.2}
\]
plaquette 依次记 \(A=x,B=x+e_i,C=x+e_j,D=x+e_i+e_j\)，取
\(U=\tau_{AB}-\tau_{CD}\)、\(V=\tau_{AC}-\tau_{BD}\)。
两独立反射使一阶均值及 \(\mu UV\) 为零，且
\(Q^0_{ij}=\beta UV/4\)。因此同一真实四键的混合 Hessian
准确给 \(\mu[Q^0_{ij}F]\)。一般共享顶点的单边混合导数另有
均值乘一阶导数项；BW9 保留它们，未偷换成四自旋 cumulant。

这些也有固定非零小耦合参数的有限差分公式。
对角是两改变律的对称平均减原律；shear 是四改变律的带符号平均。
准确配分函数因子由三值局部变量算出，并以有限能量界保证不退化。
它们是每一局部项各自改变后的真实 Ising 律，不能合并成一个
同时改变整个支撑的确定性耦合场。

### 3.2 有限耦合剂量与新的删键方向

原 spin 四点 pairing 和 switching 给所有非负耦合上的
\[
 0\le\operatorname{Cov}_K(\sigma_r\sigma_s,\sigma_y\sigma_z)
 \le G_K(r,y)G_K(s,z)+G_K(r,z)G_K(s,y),
\tag{B10.3}
\]
包括重复标签。正高温图多项式控制有限耦合改变下的二点函数比，
再用同 mesh 的 WM 平移盒即可得到二场响应的有限总剂量界。

BW 对所有耦合有正下界的版本已闭合；它提示了 DS 的更强方向：
向下耦合可以直接由原态二点函数支配，从而允许真正删键，
且不必为每一条删边付指数代价。稠密应力求和若逐项取绝对值，
仍只给 \(a^{2\Delta-3}\) 的未闭合预算。
有限局部响应公式没有产生所需 Ward 幅度。

## 4. AS：有限应力倾斜的正退火最近邻实现

对有限无迹系数阵列，把同一个 \(T_a^0(E)\) 写为
\(\sum_b w_bq_b\)，其中每个局部 \(q_b=(A_b-B_b)/2\in\{-1,0,1\}\)。
对角使用四条实际 star 边，shear 使用实际 plaquette 的三边生成树；
原第四条 plaquette 物理边仍存在。

为每个块分配独立的二值键噪声副本，令
\(t=\beta/16,\ \kappa=\tanh t\)。有限 Walsh 反演给一个明确多项式
\(L_h(\epsilon)\)，使积分噪声后**准确**得到 \(e^{hq_b}\)。
对于 \(|h|\le\kappa^2/8\)，稿中逐项证明 \(L_h>1/2\)，而非只做
有限阶 Taylor 匹配。所有块叠加时，同一物理边最多承载八个副本，
故每一次噪声实现下
\[
              J_e=\beta+t\sum_{\text{copies at }e}\epsilon
                       \in[\beta/2,3\beta/2].
\tag{B10.4}
\]
当 \(|s|\max_b|w_b|\le\kappa^2/8\) 时，所得正联合律的 spin marginal
恰为
\[
           \mu_s(d\sigma)
             =\frac{e^{sT_a^0(E)(\sigma)}}{\mu e^{sT_a^0(E)}}\mu(d\sigma).
\tag{B10.5}
\]
这是有限振幅、真实 ferromagnetic NN 耦合的**退火**表示。
归一化后噪声 marginal 含各耦合样本的配分函数权重；
不能改成固定先验下的 quenched 归一化 Ising 混合。
各单边的噪声先验分布保持不变，改变藏在不同边的先验相关性中。
个别样本不被断言处在其临界点。

初始噪声 score 的条件期望准确等于 \(T_a^0(E)\)，同时
其条件方差至少为 \(c_\kappa\sum_b w_b^2\)，非零固定光滑系数下
有 \(a^{-3}\) 量级。该创新部分与全部原 spin 观测正交，
所以大的联合 score 方差不是物理 Ward 响应非零的证明。
反过来，表示的存在也不给 Ward 消失。

旧的 \(\prod(1+rq_b)\) 方案保留为失败记录：它有随块数累积的二阶误差；
反复小步还可能让键副本拥塞失去正耦合。AS 的精确局部反演支付了这两个
实现障碍。对 SCT 壳 \(\max|w_b|=O(|p|R)\)，可用 \(s\) 区间随 \(R\)
缩小；没有因此获得外半径一致的有限时间坐标流。

## 5. CF：同一个有源律中的真实角向响应

### 5.1 两边平移、共同 anchor 与不可删掉的 occupation

从有限图经典 switching 公式重新推导，取真实两边 NN 路径
\(\gamma=(r,h,s)\)，外源 \(B=\{y,z\}_{\rm parity}\)。
所有方向共用 first current 无源、second current 有源 \(B\) 的律，
而不是每个角向分量换一次源测度。于是
\[
 -\frac12u_4(r,s,y,z)
 =\frac{G(y,z)}{\beta^2}
       \left\{\mathbb E^{\varnothing,B}
                    [n_en_fH_{\rm anchor}]
                          -\Pr^{\varnothing,B}(D_\gamma)\right\}.
\tag{B10.6}
\]
定义删除事件时保留实际路径、两个 current 及源的奇偶多重标签。
非零 \(D_\gamma\) 强迫两条边的**总 current 数都恰为 1**，
且都来自 first current。它确实局部化了联合删除，但
\(\mathbb E[n_en_fH]\) 的有符号角差仍是主项。
稿中构造了实际有限 NN current 的正概率 sector：
两条联合删除项为零而 occupation 角差严格非零。
它排除的是这个具体删项步骤，不宣称所有可能 pivotal 表示均不可能。

有限体积到原态只对由 spin 恒等式识别的**完整括号**取极限。
不另行假设 occupation 项、联合删除概率或远连接事件各自具有所需
无限体积极限。

### 5.2 shear 已成为有界的 exterior-parity 偏置

给定 current parity 后，各边占据数条件独立，条件均值为
\(\beta\tanh\beta\) 或 \(\beta\coth\beta\)。
对同一有源高温图律，完整 shear 的 parity 变量为
\[
 \mathcal P_{ij}(\eta)=
 \frac\beta4(\coth\beta-\tanh\beta)^2
 \left(
  1_{\partial\eta_\square=\{1,2\}}
   -1_{\partial\eta_\square=\{0,3\}}
 \right).
\tag{B10.7}
\]
对角也有稿内明确的有界 parity 公式；这一步处理的是完整张量，
不是仅凭连通四点符号作绝对值估计。

更关键的是，给定四条 plaquette 边外的 parity 与物理源 \(B\)，
\[
 \partial\eta_\square
  =(B\cap V_\square)\triangle
              (\partial\eta_{\rm out}\cap V_\square).
\tag{B10.8}
\]
因此 (B10.7) 的符号已由外部有源 attachment 决定。
内部整圈 parity 翻转改变两个差因子的符号，却不改变其乘积。
仅加快内部 cycle 混合不能支付未知 shear 响应；
下一项估计必须面向这个外部有源偏置。

### 5.3 真删图规则和准确端点碰撞

令 \(D=\sigma_1\sigma_2-\sigma_0\sigma_3\)，
\(H_\square=(\sigma_0+\sigma_3)(\sigma_1+\sigma_2)\)。
逐配置 \(DH_\square=0\)，故 \(De^{tH_\square}=D\)。
四条等耦合 plaquette 边从 0 恢复到 \(t\) 时，任意 \(DF\)
插入只乘准确配分函数比。这是单 plaquette 的 scalar 规则。
对角 star 则有 \(D_{ij}H_{ij}^2=4D_{ij}\)，与
\(R_{ij}=D_{ij}H_{ij}/2\) 形成非平凡的双曲二乘二混合。
shear 规则不能替代全 tensor 的共同归一化。

CF 另外完整计算外腿恰等于两枚实际融合自旋端点的部分，
保留四种双重端点情况的 inclusion-exclusion 回补。
真实中心的偶 Taylor 取消给
\[
 |\langle E,\mathfrak C_a^{\rm end}\rangle_a|
       \le C\{\mathfrak M a^2+b_a^2a^{-1}\}=O(a^2)
\tag{B10.9}
\]
于题定纯幂。它只删除这些准确端点等式，不删除一般 \(y=z\)、
附近不同点或其余同块融合。与旧 Wick 支付合并后，真正未知的两外腿
角核可进一步限制到该端点集合之外。

## 6. DS：删键稳定性达到整个分布值随机场

在每个原 mesh 上取确定性非负 NN 耦合 \(K_a\le\beta\)，
只改有限条边，允许改为 0；总向下剂量
\[
                     D_a=\sum_e(\beta-K_{a,e}).
\]
它可随 mesh 增大，位置不必留在一个固定宏观紧集。
由 (B10.3) 的单调性，\(G_{K_a}\le G_\beta\)。
一般有上调的 \(K,L\) 只需要向上剂量的指数因子；
全向下时，该因子为 1，精确二场界为
\[
 |\mu_{K_a}[\Phi_a(f)\Phi_a(g)]
                      -\mu[\Phi_a(f)\Phi_a(g)]|
 \le2D_a\mathfrak M^2\frac{a^6}{b_a^2}
                       \mathcal W(|f|)\mathcal W(|g|).
\tag{B10.10}
\]

### 6.1 方差亏损如何产生正确的两个 Ising 边缘律

稿中从有限 FK 权重重证 Edwards–Sokal 着色及单调耦合，
没有借用未读的无限 FK 定理。向下耦合给细簇，原耦合给粗簇。
在一个粗簇内，细簇向量权记为 \(v_i\)，取 \(w_i\ge\|v_i\|\)。
先给细簇独立均匀符号，再以 \(w_i/\sum_jw_j\) 选择 anchor，
将其符号用作粗簇符号。两个着色边缘律都准确保持，且平方成本至多
\[
                    \left(\sum_iw_i\right)^2-\sum_iw_i^2.
\tag{B10.11}
\]
条件于 anchor 后的展开在任意实 Hilbert 空间成立；
按权平均时三次项准确抵消，得到 coefficient-one 的方差亏损。
不同粗簇的差均值为零，所以没有额外跨簇项。

### 6.2 固定空间中的整个场耦合及所有固定矩

固定整数 \(m_0>3\)，令 \(H\) 为 \(C_c^\infty(\mathbb R^3)\)
在范数
\[
 \|f\|_H^2=\sum_{|\alpha|\le2}
         \int(1+|z|^2)^{m_0}|\partial^\alpha f(z)|^2\,dz
\]
中的实 Hilbert 完备化。局部 Sobolev 界给
\(\|\delta_z\|_{H^*}\le\rho_H(z)
=C_{m_0}(1+|z|^2)^{-m_0/2}\)，其单位盒 supremum 可求和。
固定 mesh 的
\(b_a\sum_x\sigma_x\delta_{ax}\) 因而在 \(H^*\) 绝对一致收敛，
是 spin 配置到整个场的强连续映射。
在 (B10.11) 取 \(v_x=b_a\delta_{ax}\)、\(w_x=|b_a|\rho_H(ax)\)，得到
\[
 W_2\!\left(\operatorname{Law}_{K_a}\Phi_a,
             \operatorname{Law}_{\mu}\Phi_a;H^*\right)
 \le\sqrt2\,\mathfrak M\,\mathcal W(\rho_H)
                       \sqrt{D_a}\frac{a^3}{|b_a|}.
\tag{B10.12}
\]
是一个固定 \(H^*\) 中每一 mesh 的**整个场**耦合，不依赖事后选择的
有限探针向量。固定 mesh 的无限体积通过 spin 配置紧性与一致尾部完成；
没有假定无限 FK 簇着色。

\(H^*\) 连续注入强 \(\mathcal S'\)。
一致 \(H^*\) 二矩本身不提供其强紧性，DS 另用原 M0 的 Schwartz
二矩 seminorm 和负 Hermite 空间的紧嵌入证明强 \(\mathcal S'\) 紧性。
原 pairing 给两边所有固定阶矩的一致预算；耦合下逐项 telescope，
只把一个差放入 \(L^2\)，其余用各边缘律的高矩，即得
\[
 |\mu_{K_a}\prod_{j=1}^n\Phi_a(f_j)
                         -\mu\prod_{j=1}^n\Phi_a(f_j)|
          \le C_{n,\mathbf f,\mathfrak M}
                         \sqrt{D_a}\frac{a^3}{|b_a|}.
\tag{B10.13}
\]
二阶仍保留更强的 (B10.10)，奇数阶因 spin reversal 为零。

当 \(D_a a^6/b_a^2\to0\) 时，两族在**共同 mesh 子序列**上的
分布值场极限与全部固定混合矩极限一致；原族若沿该序列收敛，
改变族也收敛到同一个极限。它不证明原族跨不同序列的唯一性。
题定纯幂下，条件为 \(D_a=o(a^{-2\Delta})\)。
实际删除 \(N_a=O(a^{-1})\) 条边的整个场误差为
\(O(a^{\Delta-1/2})\)，二场误差为 \(O(a^{2\Delta-1})\)。
任何曲线路径用途先核对实际边数；面积、体积数量级未被此界支付。

### 6.3 不能把 current 选出的删图自动接上

有限或可数的外生确定性删图混合，可用期望剂量平均 (B10.12)。
由 current 的源、占据数或停止历史选择的图，条件律却可能仍有
source 权重、边界 attachment 和配分函数偏置。
边集已经确定不意味着条件 spin 律就是自由 \(\mu_K\)。
因此 DS 尚未支付 CF 的外部有源符号偏置，也没有把 raw stress
当作 \(H^*\) 连续观测。这个准确条件律接口是下一批优先对象。
即使 CF 的局部删图已经是确定性自由态，DS 的 plain field law
和固定 Schwartz 矩结论仍不自动迁移
\(\nu_0[D\Phi_a(f)\Phi_a(g)]\) 中的微观 shear 记录 \(D\)，
也不迁移对角 companion \(R\)。这与随机选图的条件律问题是两个
独立缺口。CF 的完整 tensor parity 公式也不被当成带连接事件的
connected current 公式的直接条件投影。

## 7. SR：SCT 的可变中点已转成显式源奇矩

两外腿位置为 \(ay,a(y+r)\)，自身中点为
\(m=a(y+r/2)\)，共同壳中心为任意 \(c\in\mathbb R^3\)。
先整数平移外腿到 \(0,r\)，再作格点反演 \(x\mapsto r-x\)；
在原坐标中它是 \(x\mapsto2y+r-x\)。反演保留实际顶点及 plaquette coset，
所以其完整矩、connected 核和 Wick 核分别对该自身中点为偶。
这不要求共同壳中心是合法晶格中心。

令 \(F_R^a\) 为原或 corrected SCT 应变的共同中心 profile；
两者均为奇。准确平移后，源对只看到
\[
       P_dF_R^a(w)=\frac{F_R^a(w+d)-F_R^a(w-d)}2,
                    \qquad d=m-c .
\tag{B10.14}
\]
未知 response kernel 只依赖相对位移 \(r\) 及对应半格点 coset。
源中点依赖全部进入
\[
 M_\alpha(r)=b_a^2\sum_y
     [a(y+r/2)-c]^\alpha f(ay)g(a(y+r)).
\]
对任意固定 \(N\)，整个两外腿壳响应准确写成
\[
 \sum_{\substack{1\le|\alpha|\le2N-1\\|\alpha|\ {\rm odd}}}
       \frac1{\alpha!}\sum_r M_\alpha(r)
                      \mathcal L_{a,r}(\partial^\alpha F_R^a)
             +\mathcal E_{N,a,R},
\tag{B10.15}
\]
余项保留完整积分 Taylor 公式，没有遗漏 ordered source pair 或因子二。

当源紧支于 \(B(c,r_0)\)、\(R\ge4r_0\) 时，系数 raw \(\ell^1\)
由旧 \(O(|p|a^{-3}R^4)\) 改善成
\(O(|p|r_0a^{-3}R^3)\)，余项为
\(O_N(|p|r_0^{2N+1}a^{-3}R^{3-2N})\)。
这些是系数预算，不是未知响应核的界。
在普通 tensor 二矩的既有已审结论下，逐源对的 corrected／uncorrected
差还得到 \(C|p||d|\sqrt a\,R^{-1/2}\) 的物理配对上界；
不能在未支付源对数量前直接求和，也不能当作 connected 核的单独界。

SR 引入一个明确的、**尚未证明受控**的偶 profile response seminorm
\(\mathcal V_{a,R}\)。若另证
\(\limsup_{a\to0}\mathcal V^C_{a,R}\le C_{f,g}R^\kappa\)，
则选 \(2N>\kappa\) 可支付余项的外半径极限；\(\kappa<2\) 时
只需保留一阶源中心矩核。这个前提不由 M0 自动得到。
所有外半径结论保持先原 mesh、后 \(R\to\infty\)。
该 criterion 按上述紧支源使用；一般 Schwartz 源仍需一致的
加权 seminorm 或跨壳尾部估计。固定 mesh 的绝对收敛不支付
取内层 \(\limsup_{a\to0}\) 后的统一截尾。

一阶系数的向量场分解为 cutoff 乘 dilation/rotation，加一个
\(((d\cdot\nabla)\chi_R)K_p\) 的额外 annular 项。
稿内给实际顶点系数非零 witness，证明后者不能代数删除；
没有据此声称其期望非零。一般四个及更多外腿仍有同块六变量及更高项，
不能把两源自身中点的偶性推广到任意观测。

## 8. 来源边界与失败记录

有限 current switching 的外部来源核对到 Aizenman–Duminil-Copin
2020-06-18 作者 PDF 的完整 §§2.1–2.2；本批需要的有限公式另行重证。
该论文的四维结论及无限连接事件连续性条件未搬到三维。
Edwards–Sokal 1988 的元数据和摘要已核实，但 PDF 正文获取没有产生
可读页面；没有把它算作全文阅读。DS 所需有限 FK 恒等式与单调耦合
均在本稿证明。经典 annealed Ising 论文仅作为元数据／摘要层面的背景，
没有声称 AS 的一般退火概念有优先权。

固定基线下，还定向读取 3.3.4 batch34 的 §§1,4,9、
3.3.5 batch32 的 §§5,6、3.3.9 batch09 的 §§1,6。
它们分别涉及 source completion、有限 Gaussian 条件预算和受限图的
协方差／边响应。这里只筛选相关接口，未采用未核对完整假设和证明的
跨 unit 定理，也未把有限或受限图结论扩成任意三维图。

本批保留以下失败或未付步骤：

- 联合删除局部化不消掉 occupation 角差；内部 cycle 混合不改变
  exterior/source 决定的 shear parity。
- 单 plaquette shear 的 scalar 恢复规则不适用于完整对角 tensor。
- 有正局部 NN 实现不等于有限坐标形变，也没有给应力幅度。
- 全场小 Wasserstein 不支付 raw stress 或 source-selected 条件删图。
- SCT 系数半径改善不支付未知核；额外 annular 项不能删除。
- 精确端点碰撞小不代表全部短距离融合已付。

论坛本批提交前的低频 intake 没有新增同议题回复。
需要交流的是准确有源条件律接口；不会等待回复后才继续研究。
论坛采用及发布的实际字节另存提交回执，不把尚未发生的发布当作证据。

## 9. 下一项最值得投入的未闭合估计

首选研究 CF 的 exterior parity/source attachment 条件律：
从实际有限 NN current 探索写出准确权重，辨认哪部分是可由 DS 剂量
支付的外生删图扰动，哪部分仍是必须估计的有符号源或停止历史因子。
局部条件化若确实产生自由删图，才可应用 DS；否则保留其真实权重。
目标是对同一个张量获得实际角向弱响应，而非绝对值总和。

与此并行，针对 SR 的明确偶 profile seminorm 寻找物理响应界，
优先控制一阶源中心矩及其额外 annular 项。
最终仍需同一个有限非零 \(Z_T\) 满足完整原态 Ward，
并对同一张量支付
\[
       \lim_{R\to\infty}\limsup_{a\to0}
       \left|\mu[T_a^0(E^a_{R,c,p})
                           \prod_j\Phi_a(f_j)]\right|=0
\]
的相关 signed SCT 条件及所需源尾部。这里没有把该式标成已证。

固定纯幂、全部实 mesh 的 \(\mathcal S'\) law 与所有实 Schwartz 混合矩、
非零非 Gaussian、scalar OS（含 clustering）、分离点光滑核、
规范二点幂及全部 finite-admissible Möbius/SCT，仍须在指定原模型上
联合建立。接续入口为 [open-estimate §16](../work/open-estimate.md)；
五份交接均在 msg，已完成与未闭合的条件分别保留。
