# 固定 law 子列的配对接触与连通融合界

日期：2026-10-07，第八批。模型始终是题面的三维最近邻、单位铁磁耦合、零场、临界自由态。本文固定一个已经存在的实际场 law 子列；不证明该子列存在，不改变题面的规范，不假定全尺度幂上界 (P)。

本稿复用并独立重建 3.3.4 的 Gaussian 配对接触方法；新的本单元接口是任意指定固定幂 law 子列，以及直接的任意阶排除指定配对的累积量界、近碰撞管质量预算和单偶对点态融合上界。固定读取快照为 [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c)，来源范围在 §12 列明。没有使用已撤回的 ADC actual-spectator 高阶上界。

## 1. 精确输入和结论

固定 \(c_0>0\)、\(\Delta\in(1/2,1)\)，令
\[
 \Phi_a(f)=c_0a^{3-\Delta}\sum_{z\in\mathbb Z^3}\sigma_z f(az).
 \tag{C1}
\]
假定某个已经指定的 \(a_j\downarrow0\) 满足
\[
 \Phi_{a_j}\Rightarrow\Phi
 \quad\hbox{于 }\mathcal S'(\mathbb R^3).
 \tag{C2}
\]
允许 \(\Phi=0\)。不要求 \(a_j/a_{j+1}\) 有界，不作进一步抽取。

由本单元已经复核的 [law 到全矩桥](review-neighbor-moment.md)，(C2) 给全部固定 Schwartz 混合矩和完整 Schwinger 分布收敛，并给同一索引范围上的共同 Schwartz 半范数界。由 [连续平移恢复](translation-restoration.md) 得到完整平移不变性；原生反射及其多项式反射正性由实际有限自由图传到这些矩。由第七批 [全构型解析定理](normal-extension.md)，离对角核有唯一的实解析代表，原格点点核沿同一子列在每个 \(\operatorname{Conf}_n\) 紧集上一致收敛。本稿不重复那一解析证明。

记 \(\mathsf S_n\) 为完整 Schwinger 分布。为避免与固定规范常数 \(c_0\) 混淆，二点接触系数记为 \(b\)。本稿证明：

1. 存在唯一的 \(b\ge0\) 和 \(k\ge0\)，使
   \[
   \mathsf S_2(dx\,dy)
      =dx\,[b\delta_0(d(y-x))+k(y-x)\,dy].
   \tag{C3}
   \]
   其中 \(k\in L^1_{\rm loc}(\mathbb R^3)\)，\(k\,du\) 是正的 tempered 测度，且 \(k\) 在非零点实解析。
2. 若 \(s_n\) 是离对角解析代表，按 Lebesgue 零集任意延拓，\(s_0=1\)，则完整矩测度满足
   \[
   \boxed{\displaystyle
   \mathsf S_n
    =\sum_{\pi\text{ 部分配对}}
       b^{|\pi|}\delta_\pi\otimes
         [s_{|R_\pi|}(x_{R_\pi})\,dx_{R_\pi}].}
   \tag{C4}
   \]
   部分配对由互不相交的标签对组成，包含空配对；奇阶两侧均为零。
3. 每个 \(n\ge3\) 的完整连通分布全局绝对连续：
   \[
   \mathsf U_n=u_n(X)\,dX,\qquad
   u_n\in L^1_{\rm loc}\cap C^\omega(\operatorname{Conf}_n).
   \tag{C5}
   \]
   对任意紧集 \(K\)、指定标签对 \(i,j\)，还有
   \[
   |\mathsf U_n|\bigl(K\cap\{|x_i-x_j|_\infty<\varepsilon\}\bigr)
      \le C_{n,K}\varepsilon^3.
   \tag{C6}
   \]
   对预极限的有符号累积量测度，同一常数可取
   \(C_{n,K}(\varepsilon+a_j)^3\)。这是沿给定 law 子列的一致估计。
4. 第七批任意正四探针检测不再需要 (P) 或额外无接触输入：对任意预先固定的四个非零非负 Schwartz 测试函数，
   \[
   \Phi\text{ 非 Gaussian}
   \iff
   -\kappa_4(\Phi(f_1),\Phi(f_2),\Phi(f_3),\Phi(f_4))>0.
   \tag{C7}
   \]
5. \(k\,du\) 本身是普通正定协方差。正规矩泛函 \(L_0\) 具有多项式反射正性，其 OS 空间与完整 \(L\) 的 OS 空间之间有显式三角酉识别；前移和严格分离的 \(t/2\) 插入被该识别交织。

第 5 项没有证明 \(L_0(\overline P P)\ge0\) 对任意普通多项式成立，也没有证明独立白噪声分解。第 3 项的积分预算和孤立偶对有界性没有给应力融合所需的额外衰减阶。

## 2. 有限图递归，包含任意重复标签

在任意有限零场铁磁 Ising 图上，写
\[
 S_A=\left\langle\prod_{i\in A}\sigma_{x_i}\right\rangle,
 \qquad G_{ij}=\langle\sigma_{x_i}\sigma_{x_j}\rangle,
 \qquad S_\varnothing=1.
\]
此处 \(A\) 是标签集合；不同标签允许取同一顶点。

**引理 2.1。** 对偶数 \(n\ge2\)，
\[
 0\le R_n^{12}:=S_{[n]}-G_{12}S_{[n]\setminus\{1,2\}}
 \le\sum_{j=3}^nG_{1j}S_{[n]\setminus\{1,j\}}.
 \tag{C8}
\]
因而
\[
 0\le S_{2m}\le
 W_{2m}[G]:=\sum_{\pi\in\operatorname{Pair}(2m)}
                         \prod_{\{r,s\}\in\pi}G_{rs}.
 \tag{C9}
\]
更精确地，
\[
 0\le R_n^{12}\le
 W_n^{\neg12}[G]
 :=\sum_{\substack{\pi\in\operatorname{Pair}(n)\\
                         \{1,2\}\notin\pi}}
                         \prod_{\{r,s\}\in\pi}G_{rs}.
 \tag{C10}
\]

先假定所有标记顶点互异、图连通、耦合严格正。以 \(A=\{x_1,\ldots,x_n\}\) 为源的电流中，\(x_1\) 所属分支包含另一个源点。加一条无源电流以后该事实仍成立。有限 switching 恒等式给
\[
 G_{1j}S_{[n]\setminus\{1,j\}}
 =S_{[n]}\,
   \mathbb P^{A,\varnothing}
       (x_1\leftrightarrow x_j
                         \text{ 于 }\mathbf n_1+\mathbf n_2).
 \tag{C11}
\]
每个概率不超过一，而这些连接指标在 \(j=2,\ldots,n\) 的和至少为一。前者给 (C8) 下界，后者给其上界。逐次应用上界得到 (C9)；再代入 (C8) 右侧，按标签 1 的唯一伙伴枚举每个 Wick 配对，得到 (C10)，没有额外重数。

零耦合和不连通图由有限相关关于非负耦合的连续性得到，避免在零分母上定义电流概率。为处理重复标记，对每个标记出现附加一个不同的叶顶点，以耦合 \(K\) 连到对应父顶点。对叶自旋求和给常数 \(2\cosh K\)，故原图边缘分布不变。对互异叶标记应用已证不等式，再令 \(K\to\infty\)；每个被标记的叶自旋趋向其父自旋。于是 (C8)—(C10) 保留所有重复标签，包括全部标记落在同一顶点的情形。

所用初始 identity 是 [Aizenman–Duminil-Copin, arXiv:1912.07973v4, (3.7)](https://arxiv.org/html/1912.07973v4#S3)，这里只用有限 switching 的维数无关内容。固定有限标记后取自由体积极限，就得到本题实际无限自由态的数值不等式；不必构造无限电流条件事件或交换格距极限。

## 3. 正 Schwinger 测度与二点原子

### 3.1 从全部矩收敛到正测度

令 \(q_a=c_0a^{3-\Delta}\)，定义
\[
 \mathsf S_{n,a}
   =q_a^n\sum_{z_1,\ldots,z_n}
       S_n(z_1,\ldots,z_n)\,
       \delta_{(az_1,\ldots,az_n)}.
 \tag{C12}
\]
偶阶是正 Radon 测度，奇阶为零。给定紧集 \(K\subset(\mathbb R^3)^n\)，取非负紧支撑光滑 \(\eta\)，在各坐标投影上至少为一。则
\[
 \mathsf S_{n,a}(K)
   \le \mathbb E[\Phi_a(\eta)^n],
 \tag{C13}
\]
右侧沿给定子列一致有界。共同矩半范数还给大盒质量的统一多项式增长。

因而正测度存在 vague 聚点。每个聚点在紧支撑光滑张量积上等于 \(\Phi\) 的混合矩。固定乘积盒中的连续测试可以由有限张量和一致逼近，(C13) 控制误差；因此所有聚点相同。完整给定子列收敛到正 Radon 测度 \(\mathsf S_n\)，该测度由统一多项式质量界定义 tempered 分布，并与全部 Schwartz 矩确定的完整 Schwinger 分布一致。

对互不相交的标签块，测度张量积保留这种收敛：先核对积测试，再用包含紧集的乘积盒、统一质量界和一致逼近。这里不乘同一坐标中的两个分布。于是 (C8)—(C10) 和 (C9) 分别传为真正的正测度不等式；特别地
\[
 0\le\mathsf S_{2m}
 \le\sum_{\pi\in\operatorname{Pair}(2m)}
                  \bigotimes_{\{r,s\}\in\pi}\mathsf S_2^{rs}.
 \tag{C14}
\]

### 3.2 二点测度的唯一分解

平移不变性与 \(\operatorname{Conf}_2\) 的解析性给
\[
 \mathsf S_2|_{\{x\ne y\}}
       =k(y-x)\,dx\,dy,\qquad k\ge0.
\]
非负性先几乎处处成立，再由连续代表处处成立。在坐标 \((x,u=y-x)\) 中，对任意固定体积为一的紧 anchor 盒 \(A\) 及紧位移盒 \(B\)，
\[
 \int_{B\setminus\{0\}}k(u)\,du
  =\int_{A\times(B\setminus\{0\})}k(u)\,dx\,du<\infty.
 \tag{C15}
\]
右侧受某个紧集上的 \(\mathsf S_2\) 质量控制。故 \(k\) 在原点附近也局部可积；不能由粗略的 \(|u|^{-3}\) 界冒充这一事实。

剩余奇异质量只可能位于 \(D=\{x=y\}\)。把 \(\mathsf S_2|_D\) 沿 \(x\mapsto(x,x)\) 拉回，得到平移不变的正 Radon 测度，故等于唯一的 \(b\,dx\)，其中 \(b\ge0\)。于是 (C3) 成立。选择 \(\eta\in C_c^\infty\)、\(\int\eta=1\)，在完整核上测试
\[
 (x,y)\longmapsto\eta(x)\varphi(y-x)
\]
可见位移测度 \(\mu=b\delta_0+k(u)\,du\) 是 tempered；\(0\le k\,du\le\mu\) 使正规部分同样 tempered。

存在一个直接的预极限位移测度：
\[
 \xi_a=a^3\sum_{z\in\mathbb Z^3}\delta_{az},
 \qquad
 \mu_a=c_0^2a^{3-2\Delta}
                  \sum_zG(z)\delta_{az},
 \tag{C16}
\]
\[
 \mathsf S_{2,a}(dx\,dy)
                 =\xi_a(dx)\,\mu_a(d(y-x)).
 \tag{C17}
\]
对上述 \(\eta(x)\varphi(y-x)\) 测试，(C17) 的值恰为
\(\xi_a(\eta)\mu_a(\varphi)\)，而 \(\xi_a(\eta)\to1\)。所以 \(\mu_{a_j}\to\mu\) 为完整 tempered 分布，也为正测度 vague 收敛，并有每个固定位移盒中的一致质量界。

对 \(\varepsilon>0\)，球面远离位移原点，\(\mu\) 在其上无质量。因此
\[
 b=\lim_{\varepsilon\downarrow0}\lim_{j\to\infty}
       c_0^2a_j^{3-2\Delta}
       \sum_{|z|_\infty<\varepsilon/a_j}G(z).
 \tag{C18}
\]
内层窗口开闭的差在该极限无影响。字面 \(z=0\) 项只有
\(c_0^2a_j^{3-2\Delta}\to0\)，并不推出 \(b=0\)：先取格距极限时，一整团物理距离趋零的不同自旋可能产生接触质量。本文不交换 (C18) 的极限顺序。

## 4. 精确碰撞分层与 Gaussian 配对接触

把 (C8) 传到完整正测度：
\[
 0\le
 \mathsf S_n-\mathsf S_2^{12}\otimes
                   \mathsf S_{n-2}^{\widehat{12}}
 \le
 \sum_{j=3}^n
       \mathsf S_2^{1j}\otimes
                   \mathsf S_{n-2}^{\widehat{1j}}.
 \tag{C19}
\]
右侧每项再用 (C14) 展开上界。每个 Wick 配对中，标签 1、2 位于不同的二点因子。每个二点因子在 (C3) 中都有一个自由 Lebesgue anchor，即使选择原子部分也是 \(b\,dx_i\,\delta_{x_i}(dx_j)\)。独立因子的两个指定坐标的相等要求两个独立 anchor 满足一个三维等式，因而质量为零。正规位移因子不会改变此结论。

在 continuum 正测度上限制到 \(D_{12}=\{x_1=x_2\}\)，得到
\[
 \boxed{\mathsf S_n|_{D_{12}}
       =b\,\delta_{12}\otimes
                     \mathsf S_{n-2}^{\widehat{12}}.}
 \tag{C20}
\]
这里 \(\delta_{12}\) 表示 \(dx_1\delta_{x_1}(dx_2)\)。这一步是先证明测度收敛，再限制极限测度；没有把不连续的格点对角指标直接传过 weak limit。

同一 anchor 论证说明 (C14) 的每个 Wick 因子都不给任何三重碰撞质量：三个相等标签中至少两个属于不同配对因子。故 \(\mathsf S_n\) 的碰撞质量只可能位于互不相交的二元碰撞层。

按精确相等关系分割整个构型空间。对由不交标签对组成的精确碰撞层 \(\pi\)，逐次应用 (C20)，并把剩余标签限制在彼此互异的集合，得到该层的测度
\[
 b^{|\pi|}\delta_\pi\otimes
             s_{|R_\pi|}(x_{R_\pi})\,dx_{R_\pi}.
\]
配对 anchor 彼此相碰或与剩余坐标相碰的集合又是零测集。含有较少指定配对的项，因其余坐标仍有 Lebesgue 密度，对这个更深碰撞层不给质量；含有额外配对的项则集中在别的精确层。于是没有遗漏或重复计数，得到 (C4)。

离对角 (C14) 同时给
\[
 0\le s_{2m}(X)
 \le W_{2m}[k](X)
 :=\sum_{\pi\in\operatorname{Pair}(2m)}
                  \prod_{\{r,s\}\in\pi}k(x_s-x_r)
 \quad\hbox{几乎处处}.
 \tag{C21}
\]
每个乘积使用不交坐标对，\(k\in L^1_{\rm loc}\) 保证它局部可积。正的 tempered 协方差测度还有多项式质量增长，故 \(s_n\,dX\) 是 tempered 正测度。此处未要求一个普通概率 law 实现整个正规层级。

## 5. 直接排除指定配对的高阶累积量界

本节是一个有限图代数结论，与接触分解的生成函数证明相互校验。

对标签集合 \(A\)，定义有限自旋联合累积量
\[
 U_A=\sum_{\rho\in\operatorname{Part}(A)}
          a_{|\rho|}\prod_{B\in\rho}S_B,
 \qquad a_r=(-1)^{r-1}(r-1)!.
 \tag{C22}
\]
所有含奇数块的乘积为零，但下述常数可以对全部分区求和。

**引理 5.1。** 对任意偶数 \(n\ge4\)、任意指定标签对 \(i,j\)，在任意有限零场铁磁图上，包括重复标记，
\[
 \boxed{|U_{[n]}|
          \le C_n W_n^{\neg ij}[G],\qquad
 C_n=\sum_{\rho\in\operatorname{Part}(n)}
                          (|\rho|-1)!
       \le n!\,2^{n-1}.}
 \tag{C23}
\]
常数不是最优值；只有固定阶数的有限性和不依赖图、耦合、标记位置在后文使用。

由对称性取 \(i,j=1,2\)。把 (C22) 的非零项分成两类。如果标签 1、2 位于不同块，逐块使用 (C9)，所得每个完整 Wick 配对都不包含 \(\{1,2\}\)。

若 1、2 位于同一块 \(B\)，在该块使用
\[
 S_B=G_{12}S_{B\setminus\{1,2\}}+R_B^{12}.
 \tag{C24}
\]
\(|B|=2\) 时余项为零；\(|B|\ge4\) 时 (C10) 给 \(0\le R_B^{12}\le W_B^{\neg12}\)。

固定剩余标签 \(\{3,\ldots,n\}\) 的一个偶块分区 \(\tau\)，记其块数为 \(k\ge1\)。所有含有同一首项
\[
 G_{12}\prod_{D\in\tau}S_D
\]
的贡献恰有：把 \(\{1,2\}\) 自成一块的一个项，系数 \(a_{k+1}\)；以及把 1、2 合并进 \(\tau\) 的任意一个块的 \(k\) 个项，各系数 \(a_k\)。总系数严格为
\[
 a_{k+1}+ka_k
   =(-1)^kk!+k(-1)^{k-1}(k-1)!=0.
 \tag{C25}
\]
剩下的余项用 (C10)，其他块用 (C9)，也只产生排除 \(\{1,2\}\) 的完整配对。对每个分区，给定的完整配对至多出现一次；把系数绝对值相加得到 (C23) 的 \(C_n\)。

最后，
\[
 \sum_{\rho}(|\rho|-1)!
 \le\sum_{\rho}|\rho|!
 \le n!2^{n-1}.
\]
右侧计数足够：一个有序集合分区可编码为每块内部递增排列后串接的一个排列，加上 \(n-1\) 个间隙中的切割选择。编码单射，故有序分区数量不超过该数。奇数 \(n\) 的 \(U_n\) 恒为零；\(n=2\) 被排除，因为剩余分区的 \(k=0\) 正是未抵消的 Gaussian 二点部分。

引理 5.1 并未把 \(W_n-S_n\) 用实际低阶矩乘四点缺陷上界。它只使用有效的一标记递归和恒等的分区系数抵消；十次重复一个自旋等历史反例不影响该证明。

### 5.1 有符号测度及总变差如何传递

定义
\[
 \mathsf U_{n,a}
     =q_a^n\sum_{\mathbf z}
              U_n(\mathbf z)\delta_{a\mathbf z}.
 \tag{C26}
\]
这也是把各个不交标签块的 \(\mathsf S_{|B|,a}\) 张量积按 (C22) 求和。故它沿给定 law 子列收敛到完整 \(\mathsf U_n\)。由有限点态 (C23)，
\[
 |\mathsf U_{n,a}|
       \le C_n\mathsf W_{n,a}^{\neg ij}.
 \tag{C27}
\]
右侧是正测度，并沿子列收敛到相应 \(\mathsf W_n^{\neg ij}\)。具体地，
\(C_n\mathsf W_{n,a}^{\neg ij}\pm\mathsf U_{n,a}\)
都是正测度，其极限仍为正测度。因此
\[
 \boxed{|\mathsf U_n|
                 \le C_n\mathsf W_n^{\neg ij}.}
 \tag{C28}
\]
这一步没有假设总变差测度本身 weak 收敛。

右侧不给 \(D_{ij}\) 质量。对每个指定对依次使用 (C28)，\(\mathsf U_n\) 不给任何碰撞对角质量。离对角它由解析的 Schwinger 密度及其不交变量乘积表示，故 (C5) 成立。这也是一条不经 (C4) 生成函数的无接触证明。

### 5.2 近碰撞管中的统一质量预算

令 \(B_R=[-R,R]^3\)，固定 \(R\ge1\)，\(n=2m\ge4\)。给定一个排除 \(\{i,j\}\) 的 Wick 配对，可把含 \(i\)、\(j\) 的两个二点因子分别以 \(x_i,x_j\) 为 anchor。对其余因子任选一个标签为 anchor。在 \(B_R^n\) 上，所有配对位移都落在 \(B_{2R}\)，而 (C17) 给每个预极限因子恰为 \(\xi_a(dx)\mu_a(du)\)。

对 \(0<a\le1\)、\(0<\varepsilon\le1\)，
\[
 \xi_a(B_R)\le(2R+3)^3=:V_R,
\qquad
 \sup_{x\in a\mathbb Z^3}
   \xi_a\{y:|y-x|_\infty<\varepsilon\}
       \le(2\varepsilon+a)^3.
 \tag{C29}
\]
第一条只把整数端点误差留足，第二条来自逐坐标整数计数。再记沿给定子列的有限常数
\[
 M_R=\sup_j\mu_{a_j}(B_{2R})<\infty
\]
（删去有限个 \(a_j>1\)，或把它们单独吸收）。对每个上述配对，其近管质量至多
\[
 V_R^{m-1}M_R^m(2\varepsilon+a_j)^3.
 \tag{C30}
\]
排除指定对的配对数为
\[
 N_n^{\neg ij}=(n-1)!!-(n-3)!!
                         =(n-2)(n-3)!!.
\]
结合 (C27)，得到显式预算
\[
 |\mathsf U_{n,a_j}|
  \bigl(B_R^n\cap\{|x_i-x_j|_\infty<\varepsilon\}\bigr)
 \le C_nN_n^{\neg ij}
        V_R^{m-1}M_R^m(2\varepsilon+a_j)^3.
 \tag{C31}
\]
对 continuum 的 (C28) 用 Lebesgue anchor 做同一积分，得到相应
\(C_nN_n^{\neg ij}V_R^{m-1}\mu(B_{2R})^m(2\varepsilon)^3\) 上界。有限个近管并集可以求和，因此该界还控制最小标签距离小于 \(\varepsilon\) 的全部近碰撞贡献。

对 \(n=4\)，有限 switching 的单配对 Lebowitz 界
\[
 0\le-U_4\le2G_{ir}G_{js},
 \qquad\{i,r\},\{j,s\}\text{ 为任意交叉配对},
 \tag{C32}
\]
可将常数显著缩小；(C31) 的用途在于任意固定阶以及对有符号 \(U_n\) 的总变差控制。

### 5.3 孤立偶对的原格点点态上界

固定 \(\rho,R>0\)。考虑全部物理点落在 \(B_R\)，且除指定 \(\{i,j\}\) 外的所有两点距离至少为 \(\rho\) 的格点构型；指定对可以同点、最近邻，或者以任意速率靠近。第七批的同子列环带界给
\[
 g_a(x_r-x_s)
 :=c_0^2a^{-2\Delta}G(z_r-z_s)
 \le B_{\rho,2R}
 \quad(\{r,s\}\ne\{i,j\}).
 \tag{C33}
\]
故 (C23) 直接给
\[
 \boxed{
 \left|c_0^na_j^{-n\Delta}U_n(\mathbf z)\right|
    \le C_nN_n^{\neg ij}B_{\rho,2R}^{n/2}.}
 \tag{C34}
\]
这包含真实重复标记，并非只在 \(\operatorname{Conf}_n\) 内成立。类似地
\[
 0\le c_0^na_j^{-n\Delta}R_n^{ij}(\mathbf z)
       \le N_n^{\neg ij}B_{\rho,2R}^{n/2}.
 \tag{C35}
\]
当 \(z_i=z_j\) 时 \(R_n^{ij}=0\) 是精确自旋恒等式；(C35) 没有给最近邻 \(z_j=z_i+e\) 的余项趋零，更没有额外 \(a^\eta\) 率。它不授权把固定离对角的解析常数用于应力重整化。

## 6. 完整连通密度及生成函数核对

定义正规矩泛函 \(L_0\) 的 \(n\) 阶核为 \(s_n\,dX\)。由 (C21)，任意有限实 Schwartz 族的正规矩级数被一个正 Schwartz 包络的 Gaussian-order 矩控制，因而在每个有限维复参数紧集绝对收敛。即使只把它当作形式幂级数，以下系数运算也成立。

对 \(f_z=\sum_{\ell=1}^Nz_\ell f_\ell\)，(C4) 恰好等价于
\[
 Z(f_z)
  =\exp\left(\frac b2\int f_z(x)^2\,dx\right)Z_0(f_z).
 \tag{C36}
\]
因 \(Z(0)=Z_0(0)=1\)，两边在零点附近取对数。前面的 Gaussian 因子只贡献二阶累积量。因此对 \(n\ge3\)，
\[
 u_n(X)
 =\sum_{\rho\in\operatorname{Part}(n)}
       (|\rho|-1)!(-1)^{|\rho|-1}
          \prod_{B\in\rho}s_{|B|}(X_B).
 \tag{C37}
\]
每个乘积只用不交坐标块，故全局局部可积且 tempered；在 \(\operatorname{Conf}_n\) 实解析。该公式与 §5 的直接测度证明一致。

特别地
\[
 q_4(X):=-u_4(X)
   =k_{12}k_{34}+k_{13}k_{24}+k_{14}k_{23}-s_4(X)
 \tag{C38}
\]
给完整非负 tempered 测度 \(-\mathsf U_4=q_4\,dX\)。Lebowitz 符号与连续性使 \(q_4\ge0\) 在 \(\operatorname{Conf}_4\) 处处成立，不只是几乎处处。即使 \(b>0\)，完整第四连通分布仍没有接触。

## 7. 任意预定正探针的无额外假设检测

[Lee–Yang 证书](lee-yang-certificate.md) §4 已证明，对实际 Ising law 极限，
\[
 \Phi\text{ 非 Gaussian}
 \iff
 \exists g\in C_c^\infty,\quad g\ge0:
                -\kappa_4(\Phi(g))>0.
 \tag{C39}
\]
其证明用正源 Lee–Yang、Gaussian 剩余因子与有符号包络，不使用被撤回的 actual-spectator 高阶式。

由 (C38)，(C39) 中的严格数值不能藏在对角质量里。因此非 Gaussian 时，\(q_4\) 在 \(\operatorname{Conf}_4(\mathbb R^3)\) 不恒为零。有标签构型空间连通：选取互异且避开初末构型的临时点，再逐点沿避开有限个占据点的路径移动即可。三维删有限点仍道路连通。实解析恒等定理说明 \(q_4\) 不可能在一个非空开集上恒零。

每个非零非负 Schwartz \(f_i\) 在某个开球上严格正。这四个开球的积与 \(\operatorname{Conf}_4\) 有非空开交；其中存在 \(q_4>0\) 的点，连续性给一个 \(q_4\) 与全部 \(f_i\) 均严格正的小开集。其他区域的被积函数非负，且 Schwartz 矩界保证积分有限，故
\[
 -\kappa_4(\Phi(f_1),\ldots,\Phi(f_4))
    =\int q_4(X)\prod_i f_i(x_i)\,dX>0.
 \tag{C40}
\]
反向由 Gaussian 累积量恒等式直接成立，得到 (C7)。

因此第七批 [normal-extension.md](normal-extension.md) §10 中的 (P)／无接触前提可以由本稿替代。任意一个固定非零非负紧支撑探针 \(h\) 已是定性检测器。四个探针可有重叠支撑，也可预定为两个位于正半空间、两个位于负半空间的严格分离几何。

没有统一正幅度随之产生；\(q_4\) 也未被证明在每个指定点构型严格正。锐平面测试和其他低维参数族没有三维开内点，(C40) 不能替代对其迹或薄层极限的额外估计。

## 8. 正规协方差的普通正定性

本节是独立的二点结论，不作为 §§4—7 的必要前提。仅用一个坐标反射，取 \(x=(t,y)\in\mathbb R\times\mathbb R^2\)、\(\theta(t,y)=(-t,y)\)。

### 8.1 线性 OS 空间与正谱

在正半空间紧支撑测试的线性场张成空间上，取
\[
 (F,G)_\theta=\mathbb E[(\Theta F)G].
\]
模去零向量并完备化。横向平移是酉群 \(U_y\)。正向时间平移 \(T_t\) 最初在稠密 smeared span 定义，反射与平移不变性使其对称。

收缩性不预设谱定理。令 \(a(t)=\|\tau_tF\|_\theta^2\)。反射 Cauchy–Schwarz 和普通场的 Cauchy–Schwarz 分别给
\[
 a(t)^2\le a(0)a(2t),
 \qquad 0\le a(t)\le\mathbb E|F|^2.
 \tag{C41}
\]
反复倍增得到
\[
 a(t)\le a(0)^{1-2^{-r}}
                  (\mathbb E|F|^2)^{2^{-r}}.
\]
\(a(0)>0\) 时令 \(r\to\infty\)，\(a(0)=0\) 时直接用第一式，均得 \(a(t)\le a(0)\)，同时证明零空间下降。半群关系和对称性给
\(T_t=T_{t/2}^2\ge0\)。测试平移的矩连续性给强连续性。因此
\[
 T_t=e^{-tH},\quad H\ge0,
\]
并与横向酉群强交换。

### 8.2 有正反射间隔的点向量

固定 \(\epsilon>0\)，用半径小于 \(\epsilon/8\) 的非负单位 mollifier 逼近点 \((\epsilon/2,0)\)。其反射内积只采样非零分离附近的 \(k\)。由连续性，这些向量在 OS 范数下 Cauchy，极限记为 \(v_\epsilon\)。没有定义普通点随机变量。它满足
\[
 \|v_\epsilon\|^2=k(\epsilon,0),\qquad
 (v_\epsilon,T_tU_yv_\epsilon)
                   =k(\epsilon+t,y)\quad(t\ge0).
 \tag{C42}
\]
联立谱定理给有限正测度 \(\nu_\epsilon\)，总质量 \(k(\epsilon,0)\)，使
\[
 k(\epsilon+t,y)
    =\int_{[0,\infty)\times\mathbb R^2}
                  e^{-tE+ip\cdot y}\,d\nu_\epsilon(E,p).
 \tag{C43}
\]
如果该总质量为零，向量及此矩阵元均为零，论证仍有效。

### 8.3 普通正定逼近与移除间隔

定义
\[
 k_\epsilon(t,y)=k(\epsilon+|t|,y).
\]
由 (C43)，
\[
 k_\epsilon(t,y)
    =\int e^{-E|t|+ip\cdot y}\,d\nu_\epsilon(E,p).
 \tag{C44}
\]
对 \(E>0\)，
\[
 e^{-E|t|}
    =\int_{\mathbb R}e^{i\omega t}
             \frac{E}{\pi(E^2+\omega^2)}\,d\omega;
\]
\(E=0\) 时相应频率测度是 \(\delta_0\)。所以 (C44) 是正 Fourier 测度的有限混合，\(k_\epsilon\) 是普通正定函数。

这里不能直接沿用块方差规范稿的大距离 \(1/|x|\) 包络；指定固定幂稀疏子列没有提供那项全尺度界。一个更直接的本单元替代是实际 MMS 单调性。固定 \(t\ge0,y\)，离开原点时，用同子列原格点点值收敛传递坐标单调性，得到
\[
 k(t+\epsilon,y)\le k(t,y).
 \tag{C45}
\]
坐标反射给 \(k(-t,y)=k(t,y)\)，所以几乎处处
\[
 0\le k_\epsilon(t,y)\le k(t,y),
 \qquad k_\epsilon(t,y)\to k(t,y).
 \tag{C46}
\]
\(k\,du\) 是正的 tempered 测度，故每个 Schwartz \(\varphi\) 都满足
\(\int |\varphi|k<\infty\)。支配收敛直接给
\[
 k_\epsilon\longrightarrow k
                     \quad\hbox{于 }\mathcal S'.
 \tag{C47}
\]
没有新生的 \(t=0\) 平面质量。对任意复 Schwartz \(f\)，用其自相关 Schwartz 测试函数传递普通正定二次型，得到
\[
 \boxed{\int\overline{f(x)}k(y-x)f(y)\,dx\,dy\ge0.}
 \tag{C48}
\]
因此
\[
 0\le b\|f\|_{L^2}^2\le
            \mathsf S_2(\overline f,f).
 \tag{C49}
\]
这一步比 \(k\ge0\) 作为密度强；普通正定性来自反射谱，不能只从非负密度推出。

## 9. 正规 OS 空间与严格分离插入

### 9.1 有限三角 Wick 映射

在 smeared field 多项式代数上，定义内在的 pair-contraction 算子
\[
 \mathcal W_b
  =\exp\left[-\frac b2
          \sum_{r,s}
          \left(\int f_r(x)f_s(x)\,dx\right)
          \frac{\partial^2}{\partial X_r\partial X_s}\right].
 \tag{C50}
\]
每个多项式上该级数有限终止；等价地对每个单项式按内部部分配对作有限求和，所以不依赖选择了哪组线性坐标。逆映射是 \(\mathcal W_{-b}\)。

由 (C36) 按系数提取，
\[
 L_0(P)=L(\mathcal W_bP).
 \tag{C51}
\]
若 \(P,Q\) 的测试都严格支撑在同一个原生正半空间，反射后与未反射测试之间的 \(L^2\) 收缩为零。于是
\[
 \mathcal W_b[(\Theta P)Q]
             =(\Theta\mathcal W_bP)(\mathcal W_bQ),
\]
\[
 \boxed{
 L_0((\Theta P)Q)
    =L((\Theta\mathcal W_bP)(\mathcal W_bQ)).}
 \tag{C52}
\]
这给 \(L_0\) 的多项式反射正性。有限三角逆保留同一半空间多项式代数，故
\[
 \mathcal U:[P]_{0,\theta}\longmapsto
                              [\mathcal W_bP]_\theta
 \tag{C53}
\]
是零空间商上的等距双射，并延拓为两个 OS 完备化之间的酉映射。常数真空被保留。

\(\mathcal W_b\) 与共同平移及原生反射交换。因此 (C53) 交织前移收缩半群和所有横向平移酉群；只要各反射使用对应半空间测试，也交织本来合法的原生反射识别。未引入任何非原生反射的正性。

### 9.2 \(t/2\) 插入的共轭与点极限

令 \(\nu\) 为一个单位坐标法向，\(t>0\)、\(y\in\nu^\perp\)，\(P\) 是严格正半空间紧支撑测试的多项式。把旧测试整体移到 \(t\nu\)，并取一个实的、非负径向单位 mollifier \(f_\delta\)，中心在 \(t\nu/2+y\)，半径小于 \(t/8\)。新旧支撑严格分离；因此没有新场和旧多项式之间的接触收缩，单个新场也没有自收缩。故
\[
 \mathcal W_b[X(f_\delta)\tau_{t\nu}P]
          =X(f_\delta)\tau_{t\nu}\mathcal W_bP.
\tag{C54}
\]

在写成商空间算子以前，必须核对零空间下降。由于新 mollifier 关于时间中点对称，
\(\tau_{-t\nu}X(f_\delta)=\Theta X(f_\delta)\)。
把完整被积式共同平移 \(-t\nu\)，得到
\[
 \bigl([Q]_0,[X(f_\delta)\tau_{t\nu}P]_0\bigr)_{0,\theta}
 =
 \bigl([X(f_\delta)\tau_{t\nu}Q]_0,[P]_0\bigr)_{0,\theta}.
\]
若 \([P]_0=0\)，右侧对每个正半空间多项式 \(Q\) 都为零；其张成集稠密，故左侧的新向量也是零。因此每个固定 \(\delta\) 的插入在 OS 商上确实定义，且是稠密核上的对称算子。这个论证只用反射、平移与 OS Cauchy–Schwarz，不假定普通 \(L_0\) 概率正性。

为明确 \(\delta\downarrow0\) 的 OS 点插入不是普通点随机变量，考察两个 mollifier 半径对应向量的 Gram 矩阵。新点与其反射相距 \(t\)，与所有旧点及旧点反射至少有固定正时间间隔。展开旧多项式以后，在几乎每个旧点构型上全部标签互异，\(s_n\) 的解析性给新点位置的连续极限。

每个 Wick 上界项中，凡含新标签的 \(k\) 因子都在固定紧环带上一致有界；剩余因子使用不交旧坐标对，靠 \(k\in L^1_{\rm loc}\) 在旧测试的固定紧支撑上可积。因此同一个可积函数支配所有充分小 mollifier 半径的 Gram 被积函数。支配收敛证明这些向量在正规 OS 范数中 Cauchy。

对 (C54) 使用 (C53) 的等距性，完整 OS 侧的对应向量也收敛，且酉映射交织其极限。若以
\[
 B_{\nu,0}(t,y)[P]_0
    =\lim_{\delta\downarrow0}
              [X(f_\delta)\tau_{t\nu}P]_0
\]
表示这个在紧支撑多项式稠密核上定义的插入，则
\[
 \mathcal U B_{\nu,0}(t,y)
                  =B_\nu(t,y)\mathcal U
 \tag{C55}
\]
在所述核及已构造的点极限上成立。更大的算子定义域、自伴闭包及截止后的增长属于旋转分支的独立证明，不由 (C55) 自动推出。

### 9.3 不得越过的正性边界

(C52) 只涉及反射分离支撑。一般普通积 \(\overline P P\) 的交叉 \(L^2\) 收缩不为零，故不能写成
\[
 L_0(\overline P P)
       =L(|\mathcal W_bP|^2).
\]
即使 (C48) 已证明正规二点普通正定性，也不等于全部正规多项式的普通正性。因此本文不声称存在独立随机场 \(Y,W\) 使 \(\Phi=Y+\sqrt b\,W\)。

若 \(k=0\)，由 (C21) 所有正阶正规核都为零，(C4) 给完整白噪声 Gaussian 矩；\(b=0\) 时进一步退化为零场。上述 OS 酉识别仍成立，正规空间只剩常数；非 Gaussian 检测的两侧同时为假，不出现零分母。

## 10. 常数、规范和进一步子列

本稿的每个常数均可沿最初给定的 \(a_j\) 选定，不需要再抽子列：

| 对象 | 控制输入 | 是否需全尺度 (P) |
|---|---|---|
| \(\mathsf S_{n,a_j}\) 的紧集质量与 tempered 增长 | law 紧性给共同矩半范数 | 否 |
| \(\mu_{a_j}(B_R)\) | 紧支撑 anchor 测试与二点矩收敛 | 否 |
| \(k\) 的固定环带上界与导数 | 同子列二点升级／第七批解析性 | 否 |
| 近碰撞管 (C31) | 排除配对界、两个独立 anchor、\(\mu_{a_j}(B_{2R})\) | 否 |
| 孤立偶对 (C34)—(C35) | 固定外部距离的环带界 | 否 |
| \(b\) 与 \(k\) | 唯一完整二点极限 | 否 |

对任何非零非负 \(\eta\in C_c^\infty\)，(C3) 给
\[
 0\le b\le
       \frac{\mathsf S_2(\eta,\eta)}
            {\|\eta\|_{L^2}^2}.
 \tag{C56}
\]
若研究一个更大的实际紧 law 家族，其正探针矩与相应环带界共同一致，则这里的紧集预算和 \(b\) 上界可共同一致。单个子列的结论本身没有证明不同候选 law 的 \(b\) 相同、连续变化，或统一为零；也没有证明跨不同候选 law 的非 Gaussian 检测幅度有统一正下界。

§§2—7 与 §9 的证明实际上只用一般非负系数 \(q_a\) 的实际自旋场、已有 law／全矩收敛、连续平移、原生反射正性和 \(\operatorname{Conf}_n\) 连续密度。一般规范可定义
\[
 \mu_a=(q_a^2/a^3)\sum_zG(z)\delta_{az},
\]
其余 anchor 计数相同。因而实际块方差规范类也可使用同一接口。固定幂主陈述保留 (C1)，并不以另一规范的紧性代替题面的存在性要求。§8 的正定性还用原格点点值极限继承 MMS；若一般规范分支独立供应该局部升级，同样适用。

## 11. 对原始目标的作用与失败记录

本稿完成的是已有实际 law 候选的接触分类、连通测度控制和正规 OS 接口。它把“某个高阶奇异接触可能藏着非 Gaussian 信号”的顾虑彻底排除；第七批任意正探针检测在指定固定幂子列上因而无额外无接触假设。

保留以下失败或未完成步骤：

- 字面格点自配对项趋零，不能控制所有亚宏观近配对质量；(C18) 的两层极限不能交换。
- \(s_n\) 的离对角解析性不直接提供碰撞尺度一致的解析半径。全阶连通近管 \(O(\varepsilon^3)\) 和孤立偶对 \(O(1)\) 也不提供能把近邻能量／应力插入进一步重整化的正衰减指数。
- (C35) 在字面重复标记上余项为零；最近邻标记还可能只受有界上界控制。尚未得到均匀微观融合系数、算符混合矩阵、迹消除或 Ward 接触。
- 正规二点可以作为 Gaussian 比较协方差；正规高阶矩不因而自动是普通概率 law。
- 任意正体场几何的定性检测，不推出每个低维对称点构型的严格缺陷，也不推出锐平面极限的正幅度。
- 本稿没有制造非 Gaussian 第四正幅度，没有证明固定 \(c_0,\Delta\) 的非零全序列极限或单位 Riesz 二点核，没有单独证明连续旋转或 Möbius 协变。

## 12. 来源与独立核对范围

固定读取仓库快照为 f245ef496b4de1c8fba44871c6b1f1f2afa9163c。其他 unit 仅只读，以下是方法归属而非权威优先级。

| 已读来源 | 固定 blob | 本稿使用范围 |
|---|---|---|
| [3.3.4 contact-removal.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/contact-removal.md) | e3a32559d05ae9c9627b264246d94293fdd4fef3 | 全文；有限递归、精确 pair strata、正规协方差正定和 OS Wick 映射，均重新推导 |
| [3.3.4 schwinger-measure.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md) | e854a54698f3607080dd9816aad6651ba0316af8 | 全文；正测度、全部矩传递及已撤高阶式的边界 |
| [3.3.4 compact-detector.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/compact-detector.md) | 268a782c849f2ef139f05792fa7a538fe0961f46 | 全文；任意正 Schwartz 几何检测的既有方法与无统一反向幅度边界 |
| [3.3.4 rotation-audit.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md) | 34e0a5971969d937d6b81ad37b149f3a8637893c | 仅 §6 完整读取；正规／完整 OS 与严格分离插入的接口 |

原始技术来源 [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) 已重新打开，核对有限 switching (3.7) 和第四 Ursell 表达 (3.11)；本稿不借用该文四维结论，也不使用显示式 (6.44) 的 actual-spectator 版本。原生 MMS 的坐标单调形式已在本单元 [two-point-upgrade.md](two-point-upgrade.md) §3 对该文 §5.1 逐几何核对。

本单元已发表依赖仅为 [全矩桥](review-neighbor-moment.md)、[平移恢复](translation-restoration.md)、[同子列二点升级](two-point-upgrade.md)、[Lee–Yang 证书](lee-yang-certificate.md) 和 [第七批离对角解析定理](normal-extension.md)。§5 的排除指定配对累积量界与全部阶近碰撞预算由本稿重新作有限代数推导，root 已独立核对系数抵消和正测度总变差传递，完整记录见 [review-pair-fusion.md](review-pair-fusion.md)。§§8–9 的正定性与正规 OS 接口另有 [review-contact-transfer.md](review-contact-transfer.md) 逐项独审。两份复核均通过，范围分别保留。
