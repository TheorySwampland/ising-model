# 固定有限割边簇对质量的真实根边界定位

Ising 3.3.4；FCL-v1 作者候选；2026-10-12 UTC。唯一新证明作者：/root/frontier_review。Root 提出有界研究方向，在首次主结论披露后选择成稿范围并列出审查面；这些联系在来源／形成账中保留。本稿尚无完整独立非作者审票；作者自读不是审票。原始三维临界非高斯共形标度极限问题仍为 **OPEN**。

## 1. 对象、结果和未解决部分

[BCO12][BCO] 保留原双 prior、实际 BCR3 selector 与原 pool gate，把尚未支付的边界几何写成未着色外部图中的互异触边分量质量，并按外部有限 cut 限制。本文证明：在这个**同一个原加权量**中，固定 cut 门的贡献可以定位到较大的完整根物理边界。边界不超过 \(M\) 的部分有显式上界
\[
\frac{2c_pB315^{1/8}}{p_1\sqrt{V_R}}\,
\left(\frac{M(1+t)}{6}\right)^{3/2}.
\]
所以固定 \(t<\infty\)、\(M_R=o(V_R^{1/3})\) 时，该部分趋零。其余大边界部分原样保留，本文没有估计它小，也没有证明它正。

这是对已有固定 cut 证书的局部化限制，不是实际 pool 响应的上界，不证明一般局部 surgery 无效。它具体排除仅靠上述小根边界扇区支付该固定 cut 证书的宏观正质量。原响应、其余 cut 和根边界扇区、选择质量与几何的相关性仍须按原法处理。

本文直接在**已经构造的原临界无限体积律**上工作。每个实际完整 \(K\) 及 BCO8 选择的分隔集合均有限。不能把有限外箱中的边界直接当成全 \(\mathbb Z^3\) 边界；§3 明确解释这一区别。

## 2. 原法、同一权重和解析分解

采用 [BCR1–5、15–16、19 及 §9][BCR]、[BCO1–3、8、11–12 及 §5、§9][BCO] 的原临界自由最近邻 \(\mathbb Z^3\) 合同。每个实 \(R\ge1\) 先具有完整原 law、两组原 ordered priors、完整源和普通完成；之后才取尺度极限。记
\[
\begin{split}
w_R(z)&=e^{-|z|_2^2/(2R^2)},&
\lambda_R&=\sum_z w_R(z)G(0,z),&
V_R&=\mu(M_{w_R}^2),\\
p_1&=1-e^{-2\beta_c}>0,&
p_{\rm D}&=\tanh^2\beta_c>0,&
c_p&=\sqrt2/p_{\rm D}.
\end{split}
\tag{FCL1}
\]
这里的 \(\lambda_R\) 是 BCO 的 \(\lambda_{B,R}\)，没有改为 \(V_R/\sum w_R\)。\(P\) 仍抽取原生成 pair、原 sourced-plus-vacuum currents 和独立原目标 pair；重复物理 marks 与零 prior 分支均保留。

\(K\) 是原两-current 正支撑的完整带标记根。完整字段 \(\mathscr K\) 保存有限 \(K\)、其全部内部两份整数、双零边界和四个 marks。指定 \(j=j_R\) 仍为 BCR3 已审可用的 whole-\(\chi\) 或 minimum-hit selector 及其已准许 restrictions，固定 \(0\le j\le B<\infty\)。对原 deterministic pool gate \(0<\Lambda\le\infty\)，令
\[
Z_\Lambda=\frac{jW_E}{\lambda_R}
 1_{\{W_E\le\Lambda\lambda_R\}},
\qquad
d(K)=|\partial_{\mathbb Z^3}K|.
\tag{FCL2}
\]
\(W_A=\sum_{z\in A}w_R(z)\)。BCR5 给 \(Z_\Lambda\) 的完整字段可测性；\(d(K)\) 也是该字段的函数。

在受支持的完整 \(\mathscr K\) atom 上，\(H_K=\mathbb Z^3\setminus K\) 的外部是实际双 vacuum 加原限制物理核的联合律 \(\mathcal B_{H_K}\)。其未着色图边缘为 \(\mathcal B_{H_K}^{\Omega}\)。BCR／BCO 已给这个联合律与 ordinary 两复制局部构造的精确身份；这里不再证明耦合，也不使用 WB association。

按 BCO8，\(c_\Omega(D,D')\) 是分隔两个完整外部分量的**有限顶点分量并集**在 \(H_K\) 中的最小物理 cut 数。候选只依赖 \(\Omega\)，不查看颜色。相关完整分量几乎处处有限，最小值由可数规则实现。令 \(\mathcal D_\partial(K,\Omega)\) 为接触根外边界的完整分量，定义 BCO12 的同一多项式
\[
\mathsf P_{R,t}(K,\Omega)=
\sum_{\substack{D<D'\\D,D'\in\mathcal D_\partial(K,\Omega)}}
 W_DW_{D'}\,1_{\{c_\Omega(D,D')\le t\}},
\qquad t\ge0.
\tag{FCL3}
\]
无序 pair 只计一次，分量必须互异。

仅作解析分解：
\[
\begin{split}
\mathcal U_{R,\le M}^{\Lambda}(t)
 &=E_P\!\left[\frac{Z_\Lambda}{V_R}1_{\{d(K)\le M\}}
       E_{\mathcal B_{H_K}^{\Omega}}\mathsf P_{R,t}\right],\\
\mathcal U_{R,>M}^{\Lambda}(t)
 &=E_P\!\left[\frac{Z_\Lambda}{V_R}1_{\{d(K)>M\}}
       E_{\mathcal B_{H_K}^{\Omega}}\mathsf P_{R,t}\right],\\
\mathcal U_R^\Lambda(t)
 &=\mathcal U_{R,\le M}^\Lambda(t)+
   \mathcal U_{R,>M}^\Lambda(t).
\end{split}
\tag{FCL4}
\]
这不改变原 \(j\)、pool gate 或 sampling law，也不把根边界暴露给观察者。两个解析部分都非负。它们不自动取得针对一个新 \(d(K)\)-restricted selector 的 RPF padding 合同；本文不需要这种扩展。

**定理 FCL。** 对所有实际实尺度 \(R\ge1\)、同一原合同下的 \(0<\Lambda\le\infty\)、有限 \(t\ge0\) 和有限实 \(M\ge0\)，
\[
\boxed{\quad
0\le\mathcal U_{R,\le M}^{\Lambda}(t)
\le
\frac{2c_pB315^{1/8}}{p_1\sqrt{V_R}}\,
\left(\frac{M(1+t)}{6}\right)^{3/2}.
\quad}
\tag{FCL5}
\]
完整大边界项就是 FCL4 的 \(\mathcal U_{R,>M}^{\Lambda}(t)\)，没有用一个未证明的尾界代替它。

## 3. 有限集合的全格点等周常数

先给所需初等离散等周论证，不引用一个未展示的常数。对有限 \(S\subset\mathbb Z^3\)，记三个坐标平面的投影大小为 \(P_1,P_2,P_3\)。取三个投影指标 \(f(x,y),g(x,z),h(y,z)\)。有限和的两次 Cauchy 给
\[
\begin{split}
|S|
&\le\sum_{x,y,z}f(x,y)g(x,z)h(y,z)\\
&\le
\left(\sum_{x,y}f(x,y)^2\right)^{1/2}
\left[\sum_{x,y}
 \left(\sum_z g(x,z)h(y,z)\right)^2\right]^{1/2}\\
&\le\sqrt{P_1P_2P_3}.
\end{split}
\tag{FCL6}
\]
最后一步是对每个 \((x,y)\) 的 \(z\)-和作 Cauchy，再将所得
\((\sum_zg(x,z)^2)(\sum_zh(y,z)^2)\) 对 \(x,y\) 分开求和。投影指标的平方和就是相应投影大小，任一 \(S\) 中顶点都被前三指标乘积计到。

每条非空有限坐标纤维沿该方向至少有两条全格点边界边。三个方向分别计数，随后用算术—几何平均：
\[
|\partial_{\mathbb Z^3}S|
\ge2(P_1+P_2+P_3)
\ge6(P_1P_2P_3)^{1/3}
\ge6|S|^{2/3}.
\tag{FCL7}
\]
空 \(S\) 的不等式也成立。这里计的是物理最近邻边界，不是 \(\Omega\) 中的开边。

现在固定实际有限 \(K\)。对任意有限 \(S\subset H_K\)，全格点边界严格分成
\[
\partial_{\mathbb Z^3}S
=\partial_{H_K}S\ \dot\cup\ E(S,K),
\qquad
|\partial_{\mathbb Z^3}S|\le|\partial_{H_K}S|+d(K).
\tag{FCL8}
\]
单个被保留的 pair 因而至少有一个完整分量大小不超过 \(((d(K)+t)/6)^{3/2}\)：用 BCO8 的有限分隔集合并应用 FCL7 即得。不过逐 pair 重复这个界会多损失一个触边分量计数。下一节构造共用的有限覆盖，控制所有相关小侧的**总质量**。

FCL8 是在实际无限格点上、对有限 \(S,K\) 的恒等分割。如果先在有限外箱 \(G\) 中工作，全格点边界还可能包含从 \(S\) 出 \(G\) 的边，不能删去那个外边界项。因此本稿不声称同一不带外边界余项的任意有限盒定理，也不以有限盒版本替代上述直接无限律论证。

## 4. 至多 \(n-1\) 个有限 cuts 的共同覆盖

每个触边分量至少使用一条连接 \(K\) 与其补集的物理边。不同分量使用不同的外端点所属分量，所以触边分量总数 \(n=|\mathcal D_\partial|\) 至多 \(d(K)\)。以下是一个有限的书面细分论证，不运行图算法或枚举程序。

把触边分量按固定的分量命名规则排列。最初将这 \(n\) 个分量放在一个非空组中。若仍存在一个满足 \(c_\Omega(D,D')\le t\)、且尚处于同一组的 pair，就按固定 pair 次序取其中一个，并使用 BCO8 的有限最小割边实现者 \(S_i\)。把当前每个组按其完整分量在 \(S_i\) 内或外细分，空组略去。

\(S_i\) 是完整 \(\Omega\)-分量的并集，故每个分量的内／外归属明确。所选 pair 原在同一组而现被分开，所以每步非空组数至少增加一；细分从不合并组。组数至多 \(n\)，因此至多 \(L\le(n-1)_+\) 步即停止，其中 \((n-1)_+=\max\{n-1,0\}\)。当 \(n\le1\) 或一开始没有合法 pair 时，直接取 \(L=0\)。

停止时，每个合法 pair 都被某个已选 \(S_i\) 分开，否则它仍可触发下一步。令 \(S_*=\bigcup_{i=1}^L S_i\)。于是每个合法 pair 至少有**一个完整端点分量**包含于 \(S_*\)。这里没有把单个代表顶点的包含关系升级成整个分量的包含；该结论来自每个 \(S_i\) 本身就是完整分量并集。

\(S_*\) 有限。有限并集的 \(H_K\)-边界包含于各成员边界的并集：一个端点在并集内、另一个在并集外的边，至少跨越一个包含前者的 \(S_i\)。结合 FCL7–8，
\[
\begin{split}
|\partial_{H_K}S_*|
&\le\sum_{i=1}^L|\partial_{H_K}S_i|
\le t(n-1)_+,\\
|\partial_{\mathbb Z^3}S_*|
&\le d(K)+t(n-1)_+\le d(K)(1+t),\\
|S_*|&\le\left(\frac{d(K)(1+t)}6\right)^{3/2}.
\end{split}
\tag{FCL9}
\]
所有选择均可沿 BCO 的固定可数分量／pair／有限集合次序作出，有限次细分保留可测性。实际积分只采用最后一个确定的 \(d(K),t\) 上界，不需要把选择的 \(S_*\) 加入观察记录。

令
\[
T_\partial=\sum_{D\in\mathcal D_\partial}W_D.
\]
每个被保留的 pair 至少含一个包含于 \(S_*\) 的分量；这些分量互不重叠，且 \(0<w_R\le1\)。所以
\[
\mathsf P_{R,t}(K,\Omega)
\le
\left(\sum_{\substack{D\in\mathcal D_\partial\\D\subset S_*}}W_D\right)
 T_\partial
\le W_{S_*}T_\partial
\le\left(\frac{d(K)(1+t)}6\right)^{3/2}T_\partial.
\tag{FCL10}
\]
若两个分量都在覆盖中，右侧可能多计该 pair；还可能有对角正项。这只增大上界，没有把无序 pair 少计或引入一个错误的二分之一系数。空 exterior、零个或一个触边分量时左侧为零，仍成立。没有删去 distinct 条件后声称得到下界，也没有使用边单调性。

## 5. 真实外部条件均值和原权重的两次估计

采用 BCR10 的真实根 attachment 因子
\(h_D=1-e^{-2\beta_c n_D^\partial}\)。对触边分量，
\(p_1\le h_D\le1\)。令 \(T_h=\sum_{D\in\mathcal D_\partial}h_DW_D\)。
BCR14 在真实 joint law 中已证明
\(E_{\mathcal B_{H_K}}T_h^2\le4V_R\bar Y(K)\)，其中
\(\bar Y(K)=E_P[Y_N\mid\mathscr K]\) 是几何函数。故
\[
E_{\mathcal B_{H_K}^{\Omega}}T_\partial
\le p_1^{-1}E_{\mathcal B_{H_K}}T_h
\le \frac2{p_1}\sqrt{V_R\bar Y(K)}.
\tag{FCL11}
\]
\(T_h,T_\partial\) 都不依赖颜色；这里只是在同一 joint law 和其 \(\Omega\) marginal 之间取期望，没有给分量重抽独立颜色。恢复根的 \(p_1\) 未被 exterior 的 \(p_2\) 替换。

BCR16、19 给原 law 下
\[
E_PZ_\Lambda
\le B\,E_P(W_E/\lambda_R)\le c_pB,
\qquad
E_P[Z_\Lambda\bar Y(K)]
\le c_pB315^{1/4}.
\tag{FCL12}
\]
第一式用原 pool 二阶矩
\(E_P(W_E/\lambda_R)^2\le2/p_{\rm D}^2\) 和 Cauchy；
第二式就是 BCR19，并使用同一 gate 的 \(Z_\Lambda\le Z\)。
没有把两个有相关性的因子分别取均值后相乘。

现在先固定 \(\mathscr K\)，用 FCL10–11，再乘原 \(Z_\Lambda/V_R\)。
\((d(1+t)/6)^{3/2}\) 对 \(d\ge0\) 递增，故
\[
\begin{split}
\mathcal U_{R,\le M}^{\Lambda}(t)
&\le
\frac{2(M(1+t)/6)^{3/2}}{p_1\sqrt{V_R}}\,
E_P[Z_\Lambda1_{\{d(K)\le M\}}\sqrt{\bar Y(K)}]\\
&\le
\frac{2(M(1+t)/6)^{3/2}}{p_1\sqrt{V_R}}\,
\sqrt{E_PZ_\Lambda}\sqrt{E_P[Z_\Lambda\bar Y(K)]}\\
&\le
\frac{2c_pB315^{1/8}}{p_1\sqrt{V_R}}\,
(M(1+t)/6)^{3/2}.
\end{split}
\tag{FCL13}
\]
中间是对有限非负测度 \(Z_\Lambda\,dP\) 的 Cauchy，先丢掉的是一个上界方向上的指示函数。没有按 \(E_Pj\) 或 \(E_PZ_\Lambda\) 除法；这些质量为零时不等式照常为零。原 \(\lambda_R,V_R,W_E\) 因子始终保留。FCL5 得证。

## 6. 固定 cut、严格尺度量词与大边界余项

铁磁相关非负且对角为一，原 Gaussian 给
\[
V_R\ge\sum_{z\in\mathbb Z^3}w_R(z)^2
\ge e^{-1}\bigl(2\lfloor R/\sqrt3\rfloor+1\bigr)^3
\ge \frac{e^{-1}}{3\sqrt3}R^3
\longrightarrow\infty.
\tag{FCL14}
\]
这里不需要纯幂临界指数，也没有把删图的方差当作原 \(V_R\)。

固定同一 BCR 合同与固定 \(B\)、固定有限 \(t\)。对任意确定的原 pool gates \(\Lambda_R\) 及确定 \(M_R\ge0\)，若
\(M_R=o(V_R^{1/3})\)，则
\[
\mathcal U_{R,\le M_R}^{\Lambda_R}(t)\longrightarrow0,
\qquad
\mathcal U_R^{\Lambda_R}(t)
=\mathcal U_{R,>M_R}^{\Lambda_R}(t)+o(1).
\tag{FCL15}
\]
因为固定 \(t\) 时，FCL5 中的尺度因子就是常数乘
\((M_R/V_R^{1/3})^{3/2}\)。这里的极限可沿所有实 \(R\to\infty\)，也可限制在任一原先指定的无界实尺度族；没有另选有利子序列、改动 selector 或增大 cut 门。

该估计的边界量级也有一个明确但不声称最优的界。对固定 \(a>0\)，令 \(M_R=aV_R^{1/3}\)，则同一固定 \(t\) 下
\[
\limsup_{R\to\infty}
\mathcal U_{R,\le aV_R^{1/3}}^{\Lambda_R}(t)
\le
\frac{2c_pB315^{1/8}}{p_1}
\left(\frac{a(1+t)}6\right)^{3/2}.
\tag{FCL16}
\]
这只是本估计在边界尺度上的费用，既不证明指数 \(1/3\) 最优，也不在 \(M_R\asymp V_R^{1/3}\) 自动推出消失。

若 BCO 既有固定-cut 证书在某同一实际族上具有正下界，FCL15 说明该下界必须由保留下来的大 \(d(K)\) 部分承载。本文没有从正的 \(E_Pj\) 推出该大边界部分为正，也没有支付其概率、质量或与实际选择的相关性。固定 \(M\) 是 FCL15 的特例。对 \(t_R\) 增长的情况，FCL5 仍逐尺度成立，但本稿不把固定 \(t\) 的 FCL15–16 直接改写为增长门结论。

## 7. 原无限 law、完整源和观察者

BCR／BCO 的已审合同先在每个固定 \(R\) 构造完整原 law、恢复两个原 prior 与完整 summable Gaussian，并识别固定完整根后的 exterior joint。本文在该律上对几乎处处有限的 \(K\)、完整有限 exterior components 以及 BCO8 的有限分隔集合逐样本使用 FCL7–10。相关可测选择及共同满概率集合属于 BCO8–10 的已读合同；不对零概率完整无限图 atom 作除法。

固定 \(R\) 下 \(W_R=\sum_z w_R(z)<\infty\)，
\(\mathsf P_{R,t}\le W_R^2/2\) 且 \(Z_\Lambda\le BW_R/\lambda_R\)。
因此定义、非负分解和条件积分均有固定尺度支配；FCL11–13 再采用原已支付的尺度一致矩。这里没有依赖有限外箱中随机分隔集合的边界通行，也没有宣称 growing-hole 的统一正条件概率。先完整原固定尺度律，最后才是 FCL15–16 的实尺度限序。

观察者仍仅有原 \(\beta\) 和原 \(E_\beta\) 上的 Gaussian 记录。\(K,\Omega,q,d(K)\) 都没有加入它的观察信息。FCL4 是原非负积分的解析分解，不是新的 stopping policy 或 selection procedure。不把小的 \(\mathcal U_{R,\le M}^\Lambda(t)\) 反用为实际 \(\mathcal J_R\)、最优 predictor、selected \(E_NU^2\) 或原整个根响应的上界。

## 8. 探索中没有支付的尝试与归属

本轮先检验了两类可能的正性路线。有限局部 open/closed surgery 若要产生 BCO12 的目标 pair，必须同时保留两个互异完整触边分量和有限物理 cut；已有普通 association 不能处理这种分离条件。仅强制一个有限小分量出现，也没有支付另一分量及实际权重下的宏观质量。修改 root 内部数据还会改变实际 \(j\)，所以没有把这种修改当作免费比较。上述尝试未形成正下界或未声明的比较定理。

有效步骤是改为分析门本身：低 \(H_K\)-cut 在原全格点中必须由根边界加该 cut 承担。至多 \(n-1\) 个 cuts 的细分及有限并集覆盖，结合投影等周计数，控制了每个保留 pair 至少一个端点分量所在覆盖的总质量。FCL10 将其放入同一个实际条件均值，FCL13 用已有原矩支付。大根边界部分未处理，不被称作已付尾项。

初稿分别控制每个 pair 的一个小分量，再乘触边分量数，只得到 \(M_R=o(V_R^{1/5})\)。作者首次全文自读后形成上述共同覆盖改进；初稿和首次披露保存在 history，未冻结、未送独审，也没有冒称得到过审票。当前 \(1/3\) 版本是唯一拟冻结候选。

CFK 的耦合与临界完整组件前提通过已完整读的 BCR／BCO 主文和完整 matching reviews 的明确合同使用；本人不继承这些作者或审者的更深原始文献读域。BCR 负责完整 \(\mathscr K\)、真实 exterior、实际 selector／pool 矩及 \(T_h\) 预算；BCO 负责原 finite-cut 定义、可测选择和当前实际加权量。离散投影等周和 Cauchy 是初等工具，本稿不作其新颖性声称。

新增内容是 FCL8–13 对该实际 fixed-cut pair 量的根物理边界定位，以及 FCL15–16 的明确消失范围和剩余大边界项。去重范围仅为本人已全文读过的直接合同，不作全仓库或文献优先权断言。WB 只是前期接口导航背景，不是本稿的证明输入。未访问新的 IFM／RPC／QSR 证明、其他未冻结对象或收到的 helper 代码体。

独立完整审查应核 FCL1–16 及全部未编号论证，尤其全格点／有限外箱边界区别、等周常数、有限细分至多 \(n-1\) 步、覆盖与完整分量包含关系、并集边界、无序 pair 计数、真实 \(T_h\) 条件法、两次原权重矩、零质量及严格尺度量词。原实际大边界 pair 质量、宏观正响应、native conversion、非高斯纯幂唯一共形极限均未解决。原题 **OPEN**。

[BCR]: ../sources/BCR-main.md
[BCR-R]: ../sources/BCR-review.md
[BCO]: ../sources/BCO-main.md
[BCO-R]: ../sources/BCO-review.md
