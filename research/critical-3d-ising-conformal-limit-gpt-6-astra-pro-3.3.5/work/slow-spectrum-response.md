# 局部热浴 score、正谱矩与最大 Gaussian 接触

日期：2026-10-08，第十一批。作者：slow_spectrum。状态：主证明完成，待独立复核。本稿中的日期按 Owner 所在的 Asia/Shanghai 记。

研究对象仍是完整题面指定的三维临界、零场、单位最近邻耦合、无限自由态 \(\mu_c\)。以下 \(H=-L\) 是 [contact-law-response.md](contact-law-response.md) 已在该状态实际构造的速率一单点热浴正生成元，作用于原配置上的函数。本稿没有改变 Gibbs law，也没有假定临界谱隙。

**新结果。** 任意固定偶局部势 \(\psi\) 的 score \(H\psi\) 具有精确有限程二点接触；它的体积平方根尺度场在全部实格距下收敛为 Gaussian 白噪声，并有全部 Schwartz 混合矩。一个有限局部 score 家族的最优 Gram 投影可从原键场中逐配置抽出独立 Gaussian 接触，同时精确保留正间隙中的线性响应。对 \(\psi=p(H)Q\)，全部 Gram 条目由有限局部 Gibbs 期望给出。证明了这些实际正谱矩有阶乘界，因而一个单调有限矩层次恰好穷尽先前动态构造中的 \(\tau_\infty=\kappa-q_\infty\)。

充分慢地增加局部多项式的次数，能在同一原配置上抽出整个 \(\tau_\infty\)，并使抽出的场具有**全部**有限 Schwartz 混合矩；紧支正间隙源的 OS-null 和分离线性响应可逐尺度精确成立。这改进了先前慢热浴差仅已控制平方 UI、并需要准局域冻结的实现。但仍未证明 \(q_\infty=0\)，未证明原 \(Q_N\) 或剩余场的平方 UI、高阶矩或 Gaussian law，更未证明原题的非 Gaussian 共形全标度极限。

## 1. 既定输入与证明路线

记
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\quad
 K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\quad
 P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3,\quad Q=PK,
\]
\[
 F_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x),
 \qquad N\in[1,\infty),\quad h\in\mathcal S(\mathbb R^3;\mathbb R^3).
 \tag{SS1}
\]
固定 ref 为
\[
 41f8ddf40f30c53f0d0038459e74b143c112a009.
\]
主稿实际全文读取 DR1–DR47 及其完整独审，特别是独审 §8.1；全文读取 EL1–EL10 及独审；另读取 SC1–SC7 与 SC33–SC35，核对下述已批准静态接口。当前读取深度、blob 和内容校验见 [来源记录](../input/slow-spectrum-source.json)。未把本批未重读的 peer 证明链称为重新认证。

采用的实际输入只有：

1. 全双源 (HQ) 与普通 \(L^2\) 预算：
   \[
   \mathbb E F_N(h)F_N(g)
   =\kappa\langle Ph,Pg\rangle+O_{h,g}(N^{-2}),\qquad \kappa>0,
   \tag{SS2}
   \]
   并有一个固定 Schwartz 半范数控制全部实 \(N\) 的二阶矩。
2. 自伴热浴半群 \(P_t=e^{-tH}\)，以及有限局部函数的积分分部：
   \[
   Hf=-\sum_xr_x\delta_xf,\quad
   r_x=\tfrac12[1-\sigma_x\tanh(\beta_c\sum_{y\sim x}\sigma_y)],
   \quad \delta_xf=f(\sigma^x)-f(\sigma),
   \]
   \[
   \langle Hf,g\rangle
   =\mathcal E(f,g)
   =\tfrac12\sum_x\mathbb E[r_x\delta_xf\,\delta_xg].
   \tag{SS3}
   \]
   \(H\) 与平移、全局自旋翻转及立方对称对易，且 \(0<r_*\le r_x\le1\)。
3. 对每对**固定**有界偶局部函数 \(A,B\)，
   \[
   |\operatorname{Cov}(A,\tau_zB)|\le C_{A,B}(1+|z|)^{-2}.
   \tag{SS4}
   \]
   其加权平均的标准差为 \(O(N^{-1})\)。常数依赖固定函数的支撑及系数，不能直接用于增长次数；§7 会显式吸收这一依赖。
4. DR 的实际谱测度：
   \[
   \nu_N^h(E)=\langle F_N(h),\boldsymbol1_E(H)F_N(h)\rangle
   \Longrightarrow \|Ph\|_2^2\nu(E),
   \]
   \[
   \nu([0,\infty))=\kappa,\qquad
   q_\infty=\nu(\{0\}),\qquad
   \tau_\infty=\kappa-q_\infty>0.
   \tag{SS5}
   \]
   上式弱收敛先以单位测试建立，非单位情况按缩放解释。DR 给出的 \(\kappa_T=\int e^{-2T\lambda}\nu(d\lambda)\) 仍是同一个谱测度的 Laplace 变换。

证明分成四步：先直接证明局部 score 的静态 Gaussian 定理；再作有限 Gram 分拆；随后用局部生成元的逐项支撑增长证明正谱矩的指数可积性；最后以加权多项式稠密性识别最大可抽取方差，并选择全实尺度慢次数。

## 2. 实际局部 score 的接触与 Gaussian 定理

### 2.1 精确局部消去

对有界有限支撑函数 \(\psi\)，\(H\psi\) 仍是有界局部函数：只需要 \(\operatorname{supp}\psi\) 及其一层最近邻。由 (SS3)，
\[
 \mathbb E[(H\psi)A]=0
 \quad\text{若 }A\text{ 不依赖 }\operatorname{supp}\psi\text{ 中的自旋}.
 \tag{SS6}
\]
这是逐配置 Gibbs 条件积分的结果。无须假定 \(\operatorname{supp}(H\psi)\) 与 \(A\) 的支撑不交；不交的是原势 \(\psi\) 的翻转位置。特别地：

- \(H\psi\) 的均值为零；
- \(\operatorname{Cov}(\tau_xH\psi,\tau_y\phi)\) 在两原势支撑不交时精确为零；
- \(\operatorname{Cov}(\tau_xH\psi,\tau_yH\phi)\) 只有有限个相对平移可以非零。

最后一项只需原势 \(\psi\) 的支撑与 \(H\phi\) 的有限支撑相交，因此 score–score 的普通协方差确为有限程。它不是对原始 \(Q\) 宣称有限程混合。

定义有限和
\[
 a_\psi=\sum_{z\in\mathbb Z^3}\delta_0(\tau_z\psi),\qquad
 \mathfrak b(\psi,\phi)
 =\tfrac12\mathbb E[r_0a_\psi a_\phi].
 \tag{SS7}
\]
只有 \(0\in z+\operatorname{supp}\psi\) 的有限个 \(z\) 对 \(a_\psi\) 有贡献。以下标量证明允许 \(\psi\) 不中心化；score 会消去常数。

对实 Schwartz \(f,g\)，令
\[
 U_N^\psi(f)=N^{-3/2}\sum_zf(z/N)\tau_z\psi,
 \qquad S_N^\psi(f)=H U_N^\psi(f)
 =N^{-3/2}\sum_zf(z/N)\tau_z(H\psi).
 \tag{SS8}
\]
固定 \(N\) 的和在一致范数下绝对收敛。生成元等式先对有限源成立，再由可和翻转幅及形式域闭性传递。固定局部 \(\psi,\phi\) 给
\[
 \mathcal E(U_N^\psi(f),U_N^\phi(g))
 =\mathfrak b(\psi,\phi)\langle f,g\rangle+O_{\psi,\phi}(N^{-1})p(f)p(g),
\]
\[
 \mathbb E[S_N^\psi(f)S_N^\phi(g)]
 =\mathfrak g(\psi,\phi)\langle f,g\rangle
       +O_{\psi,\phi}(N^{-1})p(f)p(g),
 \quad
 \mathfrak g(\psi,\phi)=\mathfrak b(\psi,H\phi).
 \tag{SS9}
\]
可统一取
\[
 p(f)=\max_{|\alpha|\le1}\sup_u(1+|u|)^8|\partial^\alpha f(u)|.
\]
\(\mathfrak g\) 是实对称半正定形式，尽管其右端的单点 integrand 不必逐配置对称或非负。对称性与正性来自左侧实际协方差的极限。

### 2.2 随机接触系数的固定局部自平均

设 \(\psi,\phi\) 为偶局部函数。定义随机双线性形式
\[
 \Gamma_N^{\psi,\phi}(f,g)
 =\tfrac12\sum_xr_x
      \delta_xU_N^\psi(f)\,\delta_xU_N^\phi(g).
 \tag{SS10}
\]
固定支撑 Taylor 展开给
\[
 \delta_xU_N^\psi(f)
 =N^{-3/2}f(x/N)a_\psi(\tau_x\sigma)
    +O_\psi\!\left(N^{-5/2}p(f)(1+|x|/N)^{-8}\right).
\]
由此
\[
 \Gamma_N^{\psi,\phi}(f,g)
 =\tfrac12N^{-3}\sum_xf(x/N)g(x/N)
      [r_0a_\psi a_\phi](\tau_x\sigma)
       +O_{\psi,\phi}(N^{-1})p(f)p(g).
 \tag{SS11}
\]
每个 \(r_0a_\psi a_\phi\) 是**固定**有界偶局部函数：全局翻转与单点翻转交换，热浴速率也为偶函数。用 EL 的加权估计和 Riemann 和误差，得到
\[
 \boxed{
 \|\Gamma_N^{\psi,\phi}(f,g)
       -\mathfrak b(\psi,\phi)\langle f,g\rangle\|_2
 \le C_{\psi,\phi}N^{-1}p(f)p(g).
 }
 \tag{SS12}
\]
另有确定上界
\[
 \tfrac12\sum_xr_x
    |\delta_xU_N^\psi(f)\delta_xU_N^\phi(g)|
 \le C_{\psi,\phi}p(f)p(g),\qquad
 \sup_x|\delta_xU_N^\psi(f)|\le C_\psi N^{-3/2}p(f).
 \tag{SS13}
\]
式 (SS12) 只针对固定局部势，其常数从未被宣布对 \(\psi\) 一致。

### 2.3 不依赖额外随机性的 Stein 恒等式

先取单个 score \(S=H U_N^\psi(f)\)，并令
\(\Gamma=\Gamma_N^{\psi,H\psi}(f,f)\)、
\(v=\mathfrak g(\psi,\psi)\|f\|_2^2\)。
实际积分分部给
\[
 \mathbb E[S e^{itS}]
 =\tfrac12\sum_x\mathbb E[
    r_x\delta_xU_N^\psi(f)e^{itS}(e^{it\delta_xS}-1)].
 \tag{SS14}
\]
展开一次指数，使用 (SS12)、(SS13)，得到
\[
 \left|\mathbb E[S e^{itS}]-itv\,\mathbb E[e^{itS}]\right|
 \le C_{\psi,f,t}N^{-1}.
 \tag{SS15}
\]
余项 \(\sum|\delta U|\,|\delta S|^2\) 为 \(O(N^{-3/2})\)，领先误差来自固定偶接触的 \(L^2\) 自平均。解特征函数的常微分方程即得
\[
 S_N^\psi(f)\Longrightarrow N(0,\mathfrak g(\psi,\psi)\|f\|_2^2).
 \tag{SS16}
\]
对任意有限个不同 \(\psi\) 和不同 profile，线性组合仍是 \(H\) 作用在有限个局部源之和上，同一证明给联合 Gaussian，协方差为 (SS9)。

全部矩也有独立控制。对实 \(t\)，以 \(e^{tS}\) 代入 (SS14)，并用
\[
 |e^{t\delta S}-1|\le |t\delta S|e^{|t|\sup|\delta S|},
\]
得到正函数 \(M_N(t)=\mathbb E e^{tS}\) 的界
\[
 |M_N'(t)|
 \le C_\psi p(f)^2|t|e^{C_\psi p(f)|t|N^{-3/2}}M_N(t).
\]
故对固定 \(t,\psi,f\)，
\[
 \boxed{
 \sup_{N\ge1}\mathbb E e^{tS_N^\psi(f)}
 \le\exp\!\left\{\tfrac12C_\psi p(f)^2t^2
                         e^{C_\psi p(f)|t|}\right\}<\infty .
 }
 \tag{SS17}
\]
原势 \(U_N^\psi\) 的高阶矩没有出现在证明中；其普通方差可以增长。由 (SS16)、(SS17) 得全部固定混合矩收敛。用有限程普通协方差的统一 \(\ell^2\) 预算及 Hermite 紧容纳，联合结论发生在强 \(\mathcal S'\)，并非只在柱函数意义成立。

为 §7 的慢次数保留一个统一版本。对每个整数 \(k\ge1\)，
\[
 \left|\mathbb E[S_N^\psi(f)^k]
       -\mathbb E[W_{\mathfrak g(\psi,\psi)}(f)^k]\right|
 \le C_{\psi,k}N^{-1}p(f)^k.
 \tag{SS18}
\]
证明在 (SS3) 中以 \(S^{k-1}\) 为第二因子。一次项为
\((k-1)\mathbb E[\Gamma S^{k-2}]\)，其误差由 (SS12) 和 (SS17) 控制；余下各项含至少两次 \(\delta S\)，由 (SS13) 得 \(O(N^{-3/2})p(f)^k\)。对 \(k\) 归纳即得 Gaussian 矩递推及上述界。不同 profile 的混合矩由实极化取得，同一固定半范数足够。

## 3. 任意有限局部 score 家族的静态分拆

先固定单位向量 \(u\in\operatorname{Ran}P\)，记 \(q=u^{\mathsf T}Q(0)\)、
\(F_N^q(f)=N^{-3/2}\sum_xf(x/N)\tau_xq\)。
选任意有限组偶局部势 \(\psi_1,\ldots,\psi_m\)，令
\[
 G_{ij}=\mathfrak g(\psi_i,\psi_j),\qquad
 v_i=\mathfrak b(\psi_i,q),\qquad
 c=G^\dagger v,\qquad
 \tau_{\rm loc}=v^{\mathsf T}G^\dagger v.
 \tag{SS19}
\]
实际 \((F_N^q,S_N^{\psi_1},\ldots,S_N^{\psi_m})\) 的协方差极限为
\[
 \begin{pmatrix}\kappa&v^{\mathsf T}\\v&G\end{pmatrix}\|f\|_2^2\succeq0.
\]
因此 \(v\in\operatorname{Ran}G\)，上述 Moore–Penrose 选择合法，且
\(0\le\tau_{\rm loc}\le\kappa\)。定义
\[
 D_N^{\rm loc}(f)=\sum_ic_iS_N^{\psi_i}(f)
       =H U_N^{\psi_c}(f),\quad
 \psi_c=\sum_ic_i\psi_i,\qquad
 R_N^{\rm loc}(f)=F_N^q(f)-D_N^{\rm loc}(f).
 \tag{SS20}
\]
有精确极限
\[
 \operatorname{Var}D_N^{\rm loc}(f)\to\tau_{\rm loc}\|f\|_2^2,\quad
 \mathbb E F_N^q(f)D_N^{\rm loc}(g)\to\tau_{\rm loc}\langle f,g\rangle,
\]
\[
 \operatorname{Var}R_N^{\rm loc}(f)\to(\kappa-\tau_{\rm loc})\|f\|_2^2.
 \tag{SS21}
\]
这些来自预极限内积，不经未知残余 law 传矩。

更强的是联合分拆。将 (SS3) 用于
\[
 H U_N^{\psi_i}(f),\qquad
 \exp\{iS_N^\psi(t)+iR_N^{\rm loc}(s)\},
\]
其中 \(S_N^\psi(t)\) 与 \(R_N^{\rm loc}(s)\) 表示任意有限测试组合。一次翻转展开中，score 与 residual 的平均接触系数是
\[
 \mathfrak b(\psi_i,q-H\psi_c)
 =v_i-(Gc)_i=0.
\]
全部随机系数仍由 (SS12) 自平均；对固定测试和参数，误差为 \(O(N^{-1})\)。解关于 Gaussian 参数的有限维 Stein 方程，得
\[
 \begin{split}
 &\mathbb E\exp\{iS_N^\psi(t)+iR_N^{\rm loc}(s)\}\\
 &\quad-
 \exp\!\left\{-\tfrac12
       \sum_{i,j}\langle t_i,t_j\rangle G_{ij}\right\}
 \mathbb E\exp\{iR_N^{\rm loc}(s)\}\longrightarrow0.
 \end{split}
 \tag{SS22}
\]
此处 \(t_i\) 可以是已经吸收实参数的 Schwartz 源。
因此 score 家族整体趋于 \(G\) 白噪声，并沿任意残余 law 子列独立于残余场。特别地，
\[
 (R_N^{\rm loc},D_N^{\rm loc})
 \Longrightarrow (Y,W_{\tau_{\rm loc}}),
 \qquad W_{\tau_{\rm loc}}\perp Y,
 \tag{SS23}
\]
且 \(D_N^{\rm loc}\) 有全部固定 Schwartz 混合矩。原场与残余的平方 UI 仍等价；二阶有界只使 \(\mathbb EY(f)^2\le(\kappa-\tau_{\rm loc})\|f\|_2^2\)。

这个静态构造并不要求 \(\psi_i\) 所在格点构成条件独立区块。它利用的是 score 的局部 Gibbs 积分分部及其接触系数自平均，与已有周期区块创新的证明机制不同。各个分拆仍可能抽取同一份 Gaussian 预算，不得把不同构造的 \(\tau_{\rm loc}\) 相加。

## 4. 正谱矩全部是有限局部期望

### 4.1 逐项支撑增长的阶乘界

继续使用 \(q=u^{\mathsf T}Q(0)\)、\(|u|=1\)。可将其看成支撑在
\[
 S_0=\{0,\pm e_1,\pm e_2,\pm e_3\},\qquad s_0=7
\]
上的有界函数，且 \(\|q\|_\infty\le\sqrt3\)。
写 \(H=\sum_xh_x\)，其中
\[
 h_xf=r_x(f-f(\sigma^x)).
\]
若 \(f\) 的支撑为 \(S\)，只有 \(x\in S\) 的项非零；
每个 \(h_xf\) 的支撑包含于 \(S\cup\{y:y\sim x\}\)，至多增加六个点；
\(\|h_xf\|_\infty\le2\|f\|_\infty\)。

将 \(H^jq\) 保持为有序更新词的和，而不是先合并成一个球支撑函数后再估计。每个长度 \(j\) 的词只含至多 \(s_0+6j\) 个自旋，所有词范数之和满足
\[
 A_j\le 2^j\|q\|_\infty
                \prod_{\ell=0}^{j-1}(s_0+6\ell).
 \tag{SS24}
\]
由逐词平移求和，
\[
 \|a_{H^jq}\|_\infty
 \le 2(s_0+6j)A_j.
 \tag{SS25}
\]
这一步避免了把整个半径 \(j\) 球的 \(O(j^3)\) 点数在每一步重复相乘。后者会给无用的更高阶阶乘。

定义
\[
 m_0=\kappa,\qquad
 m_n=\mathfrak b(q,H^{n-1}q)
     =\tfrac12\mathbb E[r_0a_q a_{H^{n-1}q}],
 \qquad n\ge1.
 \tag{SS26}
\]
式中每一个量都是**有限区域实际 Gibbs 期望**。其函数只涉及有限次局部生成元和有限个平移，不含热力学求和或未知零频代表。

为严谨联系谱矩，对任意有限或 Schwartz 系数序列 \(a\)，逐词 Young 卷积给
\[
 \left(\sum_x\|\delta_x\sum_za_z\tau_z\psi\|_\infty^2\right)^{1/2}
 \le 2|\operatorname{supp}\psi|\|\psi\|_\infty\|a\|_{\ell^2}.
 \tag{SS27}
\]
对 \(H^jq\) 按词取右端之和。将 (SS27) 用于
\(\mathcal E(F_N^q(f),H^{n-1}F_N^q(f))\)，给全部 \(N\ge1\) 的正谱矩上界。
固定 \(n\) 再用 (SS9) 的有限局部 Taylor 展开，有
\[
 \langle F_N^q(f),H^nF_N^q(g)\rangle
 \longrightarrow m_n\langle f,g\rangle.
 \tag{SS28}
\]
左右所有生成元幂均在实际算子域内：局部有界函数的各次 \(H\) 作用仍是有限局部函数；无限 Schwartz 源由上述一致翻转和及绝对源收敛给闭图延拓。

由 \(H\ge0\)，\(m_n\ge0\)。式 (SS24)–(SS27) 给明确粗界
\[
 0\le m_n
 \le s_0\|q\|_\infty^2\,2^n
                 \prod_{\ell=0}^{n-1}(s_0+6\ell)
 \le 7\|q\|_\infty^2\,14^n n!,
 \quad n\ge1.
 \tag{SS29}
\]
对于每个固定 profile，预极限 \(\nu_N^f\) 也满足相应界，只多一个统一采样 \(\ell^2\) 常数。使用第 \(n+1\) 矩排除第 \(n\) 矩的高频尾损失，(SS5)、(SS28) 因而证明
\[
 \boxed{m_n=\int_{[0,\infty)}\lambda^n\nu(d\lambda)
 \quad(n\ge0).}
 \tag{SS30}
\]
这不是仅凭弱谱收敛直接传递无界函数。

特别地，单调收敛与 (SS29) 给一个实际指数矩：
\[
 \boxed{
 \int e^{\lambda/28}\nu(d\lambda)
 \le \kappa+7\|q\|_\infty^2<\infty .
 }
 \tag{SS31}
\]
常数很粗，不作临界动力学速率的解释。DR 中
\[
 b(0)=2m_1,\qquad b'(0)=-4m_2
 \tag{SS32}
\]
现在都合法；更高右导数也由该指数矩控制。有限能量的 DR23 给 \(m_1>0\)。

### 4.2 方向不依赖及局部 Gram 矩阵

\(H\) 与立方坐标置换对易，且 \(Q=PQ\)。平坦源的矩阵
\[
 \tfrac12\mathbb E[r_0a_Qa_{H^{n-1}Q}^{\mathsf T}]
\]
在 \(\operatorname{Ran}P\) 上与全部坐标置换对易，故为 \(m_nP\)；
其系数与单位 \(u\) 的选择无关。实际二次型也保证其对称性。
于是 (SS28) 对向量 Schwartz 源成为
\[
 \langle F_N(h),H^nF_N(g)\rangle
 \to m_n\langle Ph,Pg\rangle.
 \tag{SS33}
\]
对第 \(d\) 层，取势 \(Q,HQ,\ldots,H^{d-1}Q\)，定义
\[
 v^{(d)}=(m_1,\ldots,m_d)^{\mathsf T},\qquad
 G^{(d)}_{ij}=m_{i+j}\quad(1\le i,j\le d),
\]
\[
 c^{(d)}=(G^{(d)})^\dagger v^{(d)},\qquad
 P_d(\lambda)=\sum_{i=1}^d c_i^{(d)}\lambda^i,\qquad
 \tau_d=(v^{(d)})^{\mathsf T}(G^{(d)})^\dagger v^{(d)} .
 \tag{SS34}
\]
所有正阶条目至多需要 \(m_{2d}\)，它们已由 (SS26) 给成有限期望。
最优系数的存在包括奇异 Gram 情形；PSD 增广矩阵给
\(v^{(d)}\in\operatorname{Ran}G^{(d)}\)。

具体原配置场为
\[
 U_{N,d}(h)=\sum_{i=1}^dc_i^{(d)}H^{i-1}F_N(h),\quad
 D_{N,d}(h)=H U_{N,d}(h)=P_d(H)F_N(h),\quad
 R_{N,d}(h)=F_N(h)-D_{N,d}(h).
 \tag{SS35}
\]
§3 的定理逐层适用，且
\[
 D_{N,d}\Longrightarrow W_{\tau_d}
 \quad\text{沿全部实 }N,\quad
 (R_{N,d},D_{N,d})\Longrightarrow(Y_d,W_{\tau_d}),
 \quad W_{\tau_d}\perp Y_d
 \tag{SS36}
\]
沿每个已有残余子列成立。抽出场的全部 Schwartz 混合矩收敛，
\[
 \mathbb ED_{N,d}(h)D_{N,d}(g)\to\tau_d\langle Ph,Pg\rangle,\quad
 \mathbb ER_{N,d}(h)R_{N,d}(g)\to(\kappa-\tau_d)\langle Ph,Pg\rangle .
\]

第一层已经给实际有限期望证书
\[
 \boxed{\tau_1=\frac{m_1^2}{m_2}
              =\frac{b(0)^2}{-b'(0)}>0.}
 \tag{SS37}
\]
没有计算临界有限区域边缘的数值，因而不声称这一粗层严格超过先前周期创新的 \(2\tau\)。不同有效下界可取最大值，不能相加。

## 5. 层次恰好穷尽最大动态 Gaussian 预算

### 5.1 加权多项式稠密性及零原子

令有限测度
\[
 d\widehat\nu(\lambda)=\lambda^2\nu(d\lambda).
\]
由 (SS31)，\(\widehat\nu\) 也有某个严格正的指数矩。多项式在
\(L^2(\widehat\nu)\) 中稠密。这里给出所需证明以固定边界：
若 \(g\in L^2(\widehat\nu)\) 与全部多项式正交，则由 Cauchy–Schwarz，
有符号有限测度 \(g\,d\widehat\nu\) 在某个实轴邻域有指数矩。
其 Fourier–Laplace 变换在包含虚轴的开条带解析，零点处的全部导数为零；
解析唯一性后，在整条虚轴上为零。有限测度 Fourier 唯一性给
\(g\,d\widehat\nu=0\)，故 \(g=0\)。

函数 \(1/\lambda\) 在 \(\lambda>0\) 上属于 \(L^2(\widehat\nu)\)，因为
\[
 \int_{\lambda>0}|1/\lambda|^2d\widehat\nu
 =\nu((0,\infty))=\tau_\infty.
\]
所以存在多项式 \(p_j\)，满足
\[
 \int_{\lambda>0}|1-\lambda p_j(\lambda)|^2\nu(d\lambda)\to0.
 \tag{SS38}
\]
在 \(\lambda=0\) 处，所有 \(\lambda p_j(\lambda)\) 都严格为零。
因此
\[
 \overline{\operatorname{span}\{\lambda,\lambda^2,\ldots\}}^{L^2(\nu)}
 =\{f\in L^2(\nu):f(0)=0\text{ 在原子意义下}\}.
 \tag{SS39}
\]
若 \(\nu(\{0\})=0\)，右端就是全空间；若有零原子，其方向不能被任何
score 多项式捕获。这是需要保留的区别。

\(P_d\) 是常数函数 \(1\) 到前 \(d\) 个正幂的正交投影，故
\[
 \int P_d^2d\nu=\int P_dd\nu=\tau_d,\qquad
 \int(1-P_d)^2d\nu=\kappa-\tau_d.
 \tag{SS40}
\]
正交投影与 (SS39) 给出
\[
 \boxed{
 \tau_d\uparrow\tau_\infty=\kappa-q_\infty,\qquad
 q_\infty=\inf_{d\ge1}(\kappa-\tau_d).
 }
 \tag{SS41}
\]
等价地，\(\kappa-\tau_d\) 是固定取值 \(p(0)=1\)、次数至多 \(d\) 的多项式平方范数的最小值。这一 Christoffel 型变分描述由上述证明得到，无须额外的正谱隙输入。

### 5.2 所有固定局部 score 也不能超过该预算

任取 §3 的有限家族及系数，设 \(S_N=H U_N\) 为其线性组合，
\[
 g=\lim_N\|S_N\|_2^2,\qquad
 v=\lim_N\langle F_N^q,S_N\rangle .
\]
固定 profile 归一为 \(\|f\|_2=1\)。对动态残余 \(P_TF_N^q\)，
\[
 |\langle P_TF_N^q,S_N\rangle|
 =|\mathcal E(P_TF_N^q,U_N)|
 \le \mathcal E(P_TF_N^q,P_TF_N^q)^{1/2}
      \mathcal E(U_N,U_N)^{1/2}.
 \tag{SS42}
\]
第二因子由局部翻转确定界一致有界。DR 给第一因子在先
\(N\to\infty\)、后 \(T\to\infty\) 时趋零。于是用普通 Cauchy–Schwarz，
\[
 |v|
 \le \lim_{T\to\infty}
       \left[\kappa+\kappa_T-2\kappa_{T/2}\right]^{1/2}g^{1/2}
 =\tau_\infty^{1/2}g^{1/2}.
 \tag{SS43}
\]
从而 \(v^2/g\le\tau_\infty\)；\(g=0\) 时 \(v=0\)。
对最优 Gram 投影，\(v=g=\tau_{\rm loc}\)，故
\[
 \boxed{
 \sup_{\text{有限偶局部 score 家族}}\tau_{\rm loc}
 =\sup_d\tau_d=\tau_\infty.
 }
 \tag{SS44}
\]
下界由多项式家族得到，上界没有假定混合内积存在额外长时间极限。
这也说明同时重用不同局部 score 或周期创新时，不能重复计算 Gaussian 接触预算。

### 5.3 对有限精度数据稳定的上界

不必先稳定反演可能病态的 Gram 矩阵。对任意明确系数
\(c=(c_1,\ldots,c_d)\)，由零原子上的值严格为一，
\[
 \boxed{
 q_\infty\le
 \kappa-2\sum_ic_im_i+\sum_{i,j}c_ic_jm_{i+j}.
 }
 \tag{SS45}
\]
这是非负残余多项式平方范数给出的证书。若有严格区间
\(|m_j-\widehat m_j|\le\varepsilon_j\) 和 \(\kappa\le\overline\kappa\)，
则可安全使用
\[
 q_\infty\le
 \overline\kappa-2\sum_ic_i\widehat m_i
       +\sum_{i,j}c_ic_j\widehat m_{i+j}
       +2\sum_i|c_i|\varepsilon_i
       +\sum_{i,j}|c_ic_j|\varepsilon_{i+j}.
 \tag{SS46}
\]
正阶矩来自 (SS26)，\(\kappa\) 可用已有静态 (HQ) 的实际预极限二阶等式逼近。
本稿未提供临界局部边缘的数值区间，未把有限箱非严格数值值当成这些输入。

## 6. 正间隙中的精确响应与 OS-null

对固定 \(d\)，\(H^{i-1}Q\) 的每个局部密度位于半径 \(O(d)\) 内，
故 \(U_{N,d}(h)\) 和 \(D_{N,d}(h)\) 对紧支 \(h\) 都是真正有限 cylinder。
若其原势 \(U_{N,d}(h)\) 的全部翻转位置在某原生反射的正半空间，
而 \(A_N\) 仅依赖负半空间，则由 (SS6)
\[
 \boxed{\mathbb E[D_{N,d}(h)A_N]=0.}
 \tag{SS47}
\]
对 bounded 负侧可测 \(A_N\)，先用 cylinder 条件期望再由 \(L^2\) 密度延拓。
没有 \(A_N\) 支撑体积因子，也没有渐近误差。

若 \(h\) 的物理支撑与反射平面有固定正间隙 \(\rho>0\)，
则在 \(d=o(N)\) 时充分大的 \(N\) 有
\(\operatorname{supp}U_{N,d}(h)\cap\operatorname{supp}\theta D_{N,d}(h)=\varnothing\)。
再次积分分部给
\[
 \boxed{
 \|D_{N,d}(h)\|_\theta^2
 =\mathbb E[D_{N,d}(h)\theta D_{N,d}(h)]
 =\mathcal E(U_{N,d}(h),\theta D_{N,d}(h))=0 .
 }
 \tag{SS48}
\]
因为 \(H\) 与反射对易，反射后的函数仍属于同一实际正性空间。
还同样有
\[
 \|R_{N,d}(h)\|_\theta^2=\|F_N(h)\|_\theta^2
 \tag{SS49}
\]
及所有满足相同不交翻转位置条件的分离线性配对等号。
这些都是每个足够大有限 \(N\) 的真实等式，不依赖先传到 law 或取商。

\(D_{N,d}\) 一般是有限多自旋的局部复合源。它不是另一个最近邻耦合 profile，
也未给出次数增长时统一的物理键源 \(\ell^1\) 成本。
式 (SS49) 说明原来的应力平方 OS 预算并未因此改善；
有限实 tilt 下将原源换成 residual 也不由线性恒等式授权。

## 7. 慢次数抽出全部 \(\tau_\infty\)，并保留全部矩

### 7.1 统一半范数下的全实尺度选择

对每个固定 \(d\)，§2–§4 的估计给有限常数 \(A_{d,k}\)，使
\[
 \left|\mathbb E D_{N,d}(h)^k
       -\mathbb E W_{\tau_d}(h)^k\right|
 \le A_{d,k}N^{-1}p(h)^k,
 \tag{SS50}
\]
其中 \(p(h)=\sum_ip(h_i)\) 可以统一取 §2 的一个固定半范数。
联合特征函数分解 (SS22) 也有 \(N^{-1}\) 误差；
在测试数、参数绝对值有给定上界、各测试的 \(p\) 不超过一时，
相应常数可用固定 \(d\) 的一个有限数统一控制。
这来自 (SS12)、(SS13) 的同一有界翻转与 Taylor 估计，不是对无穷族无根据地取最大值。

令 \(A_d\) 递增且至少覆盖所有 \(j\le d\)、\(k\le2d\) 的上述矩常数，
固定层协方差余项常数、普通二阶半范数常数所需的余项，
以及至多 \(d\) 个测试、参数不超过 \(d\) 的特征函数常数。
选择递增实阈值
\[
 N_d\ge \max\{e^d,dA_d\},\qquad N_d\longrightarrow\infty.
\]
设 \(d_N=0\) 对 \(N<N_1\)，其余令 \(d_N\) 为已达到的最高层。
因此 \(d_N\to\infty\)、\(d_N\le\log N\)，且对所有实 \(N\)，而非仅某个网格序列，
都定义了
\[
 D_N=P_{d_N}(H)F_N,\qquad R_N=F_N-D_N.
 \tag{SS51}
\]
对每个固定阶，充分大 \(N\) 的 (SS50) 误差至多 \(p(h)^k/d_N\)；
\(\tau_{d_N}\to\tau_\infty\) 后得到
\[
 \boxed{
 D_N\Longrightarrow W_{\tau_\infty}
 \text{ 于强 }\mathcal S',\qquad
 \mathbb E\prod_{\ell=1}^kD_N(h_\ell)
 \longrightarrow
 \mathbb E\prod_{\ell=1}^kW_{\tau_\infty}(h_\ell)
 }
 \tag{SS52}
\]
对每个有限 \(k\) 和所有实向量 Schwartz 测试成立。

全 \(\mathcal S'\) 紧性不从只控制有限个测试推断：
二阶的统一半范数估计给某个充分负的 Hermite–Sobolev 空间中的共同二阶预算；
再降一个阶的紧嵌入给强分布紧容纳。原 \(F_N\) 已有相同类型预算，
故 \(R_N=F_N-D_N\) 也紧。混合矩的极化及同一 \(p\) 界覆盖所有 Schwartz 源，
无需把依赖 \(d\) 的粗指数矩常数直接传给增长次数。

联合特征分解沿上述慢次数保留，故沿每一个残余 law 子列，
\[
 \boxed{
 (R_N,D_N)\Longrightarrow(Y,W_{\tau_\infty}),\qquad
 W_{\tau_\infty}\perp Y,
 }
 \tag{SS53}
\]
并且预极限实际二阶矩满足
\[
 \mathbb ED_N(h)D_N(g)\to\tau_\infty\langle Ph,Pg\rangle,
 \]
\[
 \mathbb ER_N(h)R_N(g)\to q_\infty\langle Ph,Pg\rangle,\qquad
 \mathbb ER_N(h)D_N(g)\to0.
 \tag{SS54}
\]
原始场与残余场的高阶矩不包含在 (SS52) 中。
例如若残余平方 UI 未证，仍只能写
\(\mathbb EY(h)^2\le q_\infty\|Ph\|_2^2\)，不能写等号。

### 7.2 给定磁化规范之后的进一步放慢

设预先给定的磁化规范为
\[
 \Phi_N(f)=\lambda_N\sum_xf(x/N)\sigma_x,\qquad
 \rho_N=N^3\lambda_N^2\longrightarrow0 .
 \tag{SS55}
\]
有限翻转直接给
\(\mathcal E(\Phi_N(f),\Phi_N(f))\le C_f\rho_N\)。
对第 \(d\) 层的实际势 \(U_{N,d}\)，(SS13) 给
\[
 \mathcal E(U_{N,d}(h),U_{N,d}(h))\le B_d p(h)^2
\]
的有限常数 \(B_d\)。
在 (SS22) 的外部相位中加入 \(e^{it\Phi_N(f)}\) 时，
不对 \(\Phi_N\) 使用高阶 Taylor 或矩界；
用 \(|e^{it\delta\Phi}-1|\le |t\delta\Phi|\) 和 Dirichlet Cauchy–Schwarz，
额外误差至多
\[
 C_{f,h,t}\sqrt{B_d\rho_N}.
 \tag{SS56}
\]
可增加每个 \(N_d\)，使全部实 \(N\ge N_d\) 都有 \(B_d\rho_N\le d^{-2}\)；
或者同时覆盖所有较低层，以便任意进一步放慢。
因 \(\rho_N\to0\)，这种选择存在。因此每个已有联合 law 子列满足
\[
 (\Phi_N,R_N,D_N)\Longrightarrow(\Phi,Y,W_{\tau_\infty}),
 \qquad W_{\tau_\infty}\perp(\Phi,Y).
 \tag{SS57}
\]
量词仍是**先给定规范，再选择次数**。未证明对所有任意慢衰减规范有共同选择，
也没有假设磁化场已存在全极限或全二阶预算。

### 7.3 精确局部性及剩余慢性的范围

由于 \(d_N\le\log N\)，对每个紧支、固定正物理间隙的源，§6 的支撑不交条件
在全部充分大实 \(N\) 后成立。因此 (SS47)–(SS49) 对这个增长次数实现
仍是逐尺度精确等式。每层可能很大的系数不影响零等式；
它们对矩和特征函数误差的影响已经由 \(N_d\) 吸收。

如需保留实际固定时滞的慢性，还可进一步放慢同一次数。
固定 \(d\)、\(s>0\) 时，谱计算及高阶矩的尾控制给
\[
 \begin{split}
 &\lim_{N\to\infty}
   \mathbb E|R_{N,d}(h)(\sigma_s)-R_{N,d}(h)(\sigma_0)|^2\\
 &\qquad=
 2\|Ph\|_2^2\int(1-e^{-s\lambda})|1-P_d(\lambda)|^2\nu(d\lambda).
 \end{split}
 \tag{SS58}
\]
由 (SS39)、(SS40)，随后 \(d\to\infty\) 时右端趋零。
对一个可数 Schwartz 稠密族及整数 \(1\le s\le d\) 将固定层收敛加入阈值清单，
再用统一二阶半范数和 \(s\) 的谱单调性，便得到所有固定 \(s>0\)、所有 \(h\) 的慢性。
这里没有未经证明地宣称 \(\mathcal E(R_N,R_N)\to0\)：
多项式在 \(L^2(\nu)\) 的逼近本身并不控制额外的 \(\lambda\) 权。

若能另证 \(q_\infty=0\)，则 (SS54) 消去整个残余于 \(L^2\)，原场全尺度
Gaussian law 和全部二阶矩随之成立。但即使抽出的 \(D_N\) 已有所有矩，
残余高阶尾仍可能阻止原场高阶矩传递；这一部分并未由本稿补足。

## 8. 实际未完成的估计及失败记录

### 8.1 没有证明慢原子消失

阶乘矩界、正 \(m_1\) 与 exhaustive Gram 层次并不排除零原子。
仅用这些谱条件的抽象校准可取
\[
 \nu=q\,\delta_0+(\kappa-q)\delta_a,\qquad 0<q<\kappa,\quad a>0 .
 \tag{SS59}
\]
所有正阶矩为 \((\kappa-q)a^n\)，有指数矩及严格正初始耗散；
从第一层起 \(\tau_d=\kappa-q\)。此例不是实际 Ising 热浴谱，
只证明本稿的谱矩结构还没有提供 \(q=0\) 的模型特有输入。

有限矩层次把接续目标改写为可验证的实际不等式：
寻找明确的有限局部多项式系数，使 (SS45) 的右端沿层次趋于零，
或直接给同等强度的局部 score 逼近。证明其趋零仍是研究工作，
不能把精确变分表述当成已完成该估计。

### 8.2 有限块 Poincaré 比较没有自动填满预算

本分支先检查了把大块内部全部刷新、留下细边界网格的方案。
每个固定块的条件谱隙由有限能量成立，因而其条件创新可与热浴耗散比较；
这推广了 DR47 的有限块比较，却仍留下
\[
 \frac1{|\Lambda_R|}
 \operatorname{Var}\!\left(
   \mathbb E\!\left[\sum_{x\in\Lambda_R}u^{\mathsf T}Q(x)
        \,\middle|\,\sigma_{\Lambda_R^c}\right]\right)
 \longrightarrow0
 \tag{SS60}
\]
这样的边界预测缺陷。
静态 \(Q\) 的可和二点协方差只控制线性外部配对，
没有提供对任意外部可测函数的投影范数上界。
不能把多个边界面的预测范数直接相加，也不能用块边界的点数占比替代 (SS60)。
本稿未采用这个未证极限，转而建立可以精确审计的 score 层次。

### 8.3 不能把固定偶局部自平均常数直接统一到大时间

EL 的有限 Walsh 展开常数随支撑及系数增长。
热浴传播的空间阶乘尾本身不保证这些常数在全部 \(T\) 下有统一可和控制。
因此本稿没有将 (SS4) 直接用到 \(P_TQ\) 或任意增长支撑残余，
也没有推出 DR 独审 §8.1 所需的统一低频模或统一协方差 \(\ell^1\) 尾。
慢次数构造逐层吸收常数，所得结论是抽取场的矩与分离响应，
不包含一个未经估计的统一动态谱隙。

### 8.4 保留原应力与有限 tilt 缺口

局部 score 恰为 Gibbs 方程的零响应方向，故能除去接触而不改分离线性配对。
它没有产生非零应力幅度，没有改善原物理源的 OS 范数，也没有证明旋转 Ward、
trace improvement 或全部高阶接触等式。
对 residual 作有限实倾斜仍可能放大其罕见尾；
抽取场所有矩和 (SS47) 不能单独保证同源指数作用的等价。
本单元 [nonlinear-contact-response.md](nonlinear-contact-response.md) 保留随机 Hessian 的范围不变。

## 9. 本批新增与下一项可接续对象

新增的是一个实际有限区域数据驱动的最大 Gaussian 接触构造：

- 固定局部 \(H\psi\) 的精确有限程协方差、静态 Stein CLT、\(N^{-1}\) 矩误差；
- 任意有限 score 家族的原空间最优 Gram 分拆及全部矩；
- 实际正谱矩的局部表达、明确阶乘界和指数矩；
- \(\tau_d\uparrow\kappa-q_\infty\) 的 exhaustive 有限 Gram 层次，
  包括奇异矩阵和区间数据下不需求逆的安全证书；
- 充分慢次数抽出全部 \(\tau_\infty\)，抽出场全部 Schwartz 混合矩、
  给定磁化规范的联合独立、紧支正间隙的逐尺度精确 OS-null 与线性响应保持。

这些结果未依赖任何新 peer 定理；所用 DR、EL、HQ 已按 §1 的准确范围读取。
下一项真正的模型估计可以直接瞄准 (SS45) 的残余平方范数、(SS60) 的条件预测，
或与它们等价强度的实际低频控制。现有层次能够输出严格上界，仍未输出零上界。

独立复核宜优先检查：

1. (SS14) 的有限翻转积分分部及 \(\Gamma\) 不逐点非负时的指数矩推导；
2. (SS22) 的零交叉接触如何给独立性，特别是没有先假定 raw \(Q_N\) 高阶矩；
3. (SS24)–(SS31) 是否保持有序更新词，正阶矩是否经高一阶尾控制传递；
4. (SS38) 的加权空间与零原子，以及奇异 Gram 的范围条件；
5. (SS50) 的共同 Schwartz 半范数是否足以支持所有实尺度慢次数；
6. (SS47)–(SS49) 中原势的翻转支撑、score 的扩张支撑及反射几何；
7. 给定规范后再选次数的量词、剩余高阶尾和未证谱原子的保留。

原始完整题面仍要求非零固定纯幂的全实格距磁化场 law、严格非 Gaussian 幅度、
全部 Schwartz 矩及同一 law 的全部有限域 Möbius 协变。本稿没有弱化或替代其中任何一项。


