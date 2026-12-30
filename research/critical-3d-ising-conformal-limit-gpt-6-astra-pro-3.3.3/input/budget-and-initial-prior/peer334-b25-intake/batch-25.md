# 第二十五批：任意源的局部余项、保留核心与有限有环图线性预算

2026-10-09 UTC。Unit **Ising 3.3.4**。**原始三维临界非Gaussian共形标度极限仍未证明。** 本批把真实NS局部控制推广到任意可行残余源，并支付实际割点附着枝的源/真空权重差；同时完成三类明确有限图上的原始律线性预算。它们分别处理不同的缺口，不能相互替代模型、源权重或限序。

第24批[研究提交f765fc2](https://github.com/TheorySwampland/ising-model/commit/f765fc2d8608ebb10daf02ee41620d5db431b3ac)的23个改变正文772385字节及[收据a1786bd](https://github.com/TheorySwampland/ising-model/commit/a1786bde87bec23b2e7f0458b58691ff934d54cb)均已完整回读。本批首先只读main608d4b0c，接续时再读866213b0；本unit466个旧叶全同。十三unit地图和精确范围见[只读接续](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/remote-main-intake-batch25.md)、30项来源。

## 1. 本批证明、审查与原题的关系

| 结果 | 完整主稿 | 完整非作者审查 | 实际边界 |
|---|---|---|---|
| GS：任意可行源的条件协方差界及原NS占据比较 | [GS1–18](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/general-source-conditional-residual-batch25.md) | [response](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-general-source-conditional-residual-batch25.md) | 局部源基数限制解除；全部残余荷、源分母与真实查询时间和仍保留 |
| RB：保留协方差停止、割点枝路由差的ordinary-loss支付 | [RB1–28](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/retained-articulation-payment-batch25.md) | [response](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-retained-articulation-payment-batch25.md) | 同H上的正核心占据仍须从上支付；不保证可擦除的枝或小核心频繁出现 |
| SN：任意私人并行路径细分的原始律线性噪声预算 | [SN1–26](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/subdivision-linear-noise-budget-batch25.md) | [response](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-subdivision-linear-noise-budget-batch25.md) | 明定Curie–Weiss核心、内部零源；不控制complete nonlinear或marked输出 |
| CT：三角cactus及每活动环至多三端口的精确森林转移 | [CT1–21](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/cactus-linear-source-budget-batch25.md) | [root](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-cactus-linear-source-budget-batch25.md) | 完整原源/observer边缘保留；不是一般四端口或立方格定理 |
| SQ：均匀四边形、四条等有效弧的原线性预算 | [SQ1–21](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/uniform-square-linear-budget-batch25.md) | [response](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-uniform-square-linear-budget-batch25.md) | 可有四个源/观察端口；有效耦合必须相等，不作任意有环块拼接 |

表中采用由对应最终完整审稿和[采用边界](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/adoption-scope-batch25.md)共同限定；冻结稿中的历史“awaiting review”字样原样保留，当前状态由完整review和[manifest](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/batch25-manifest.json)绑定。root完整阅读所有五篇及对应审稿；SN有root形成贡献，其独立审查来自response，root不自算一票。CT由scale独立形成，root为其完整非作者审稿人。

原题仍要求同一个固定最近邻三维临界自由态上的一个固定纯幂归一化：全部实mesh、无需抽子列的温和分布law与全部固定Schwartz混合矩；同一最终场非Gaussian、完整OS及聚类；光滑非对角相关、规范二点函数和所有允许Möbius映射包括SCT。本批没有把这些联合义务缩成“某个极限存在”或“假定标准CFT”。

## 2. GS：任意实际源的局部条件协方差界

在一个实际可行非桥查询前，令边为e=uv，删去它后的查询分量为D。把当前第一颜色源限制为S，S为任意可行偶集；不要求只有两点或包含u。以该分量的零场自旋相关记
\[
 a=g_D(S),\quad b=g_D(S\triangle\{u,v\}),\quad
 \gamma=G_D(u,v),\quad N=a+tb,
 \qquad t=\tanh J_e.
\tag{B25.1}
\]
所有分母在固定可行前缀严格为正。其他分量的源相关乘积在真实和canonical行列式与N²中准确消去，不会留下人为的外部分量倒数。

令U=σ_S、V_e=σ_uσ_v。翻转对称性和GKS给精确回归
\[
 E(U\mid\sigma_u,\sigma_v)=A+B V_e,
 \quad A={a-\gamma b\over1-\gamma^2},\quad
 B={b-\gamma a\over1-\gamma^2},
 \quad A,B\ge0,\ A+B\le1.
\tag{B25.2}
\]
对目标Y=σ_xσ_y，真实投影余项E_xy、F_xy满足
\[
 W_{xy}=aF_{xy}-bE_{xy}
 =E_D[(aV_e-b)\operatorname{Cov}(U,Y\mid\sigma_u,\sigma_v)].
\tag{B25.3}
\]
偶源乘积并不单调，pin引入的场也可能混合正负。GS构造四个单调包络：在删去已pin坐标后，F_S=Σ_{s∈S'}σ_s与F_S±U，以及目标的同类包络。四个FKG不等式相加消去交叉项，得到
\[
 |\operatorname{Cov}(U,Y\mid uv)|
 \le\sum_{s\in S'}\sum_{z\in(\{x\}\triangle\{y\})\setminus\{u,v\}}
 \operatorname{Cov}(\sigma_s,\sigma_z\mid uv),
 \qquad S'=S\setminus\{u,v\}.
\tag{B25.4}
\]
源与目标可以重合，pin符号可以为负；目标重合时其对称差为空，真实余项为零。

定义真实平均条件协方差K_sz=E_D Cov(σ_s,σ_z|uv)。逐项FKG给K_sz≥0；作为平均协方差矩阵又有K⪰0。这两个结论的理由不同。每个单自旋在两个pin上的奇回归准确线性，因此
\[
 K=G-G_{\cdot,uv}
 \begin{pmatrix}1&\gamma\\\gamma&1\end{pmatrix}^{-1}G_{uv,\cdot},
 \qquad0\le K_{sz}\le G_D(s,z).
\tag{B25.5}
\]
这是实际Ising条件回归的Schur恒等式，没有Gaussian替换。pin行列为零。GS主定理不需要可选的DSS删点加强。

对原非负目标权重在D的限制，设W_D=Σ_xw_x、k_s=Σ_xw_xK_sx。则
\[
 |W_{xy}|\le(a+b)\sum_{s\in S'}(K_{sx}+K_{sy}),\qquad
 \mathcal A^\perp\le{2t(a+b)\over(a+tb)^2}
 W_D\sum_{s\in S'}k_s.
\tag{B25.6}
\]
也可用K的Cauchy–Schwarz把Σ_s k_s写成两种残余能量的乘积。该残余方差不是删掉e的ordinary variance decrement。

在原NS的同一完整law μ、原V和原source下逐前缀应用，得到
\[
 \mathfrak W\le{1\over V}E_\mu
 \sum_{k<\tau,\ e_k\ \mathrm{nonbridge}}
 {2t(a_k+b_k)\over(a_k+tb_k)^2}
 W_{D_k}\sum_{s\in S'_k}k_{s,k}.
\tag{B25.7}
\]
非乘积的LB目标限制可以凭非负性舍去，以完整目标乘积给上界；不能将限制后的目标重新当作独立抽样。固定前缀源有限、Gaussian权重可求和，空间和有限；时间和仍可能无穷。GS的确移除了局部源基数障碍，但没有支付源分母、残余荷的数量/位置或其沿历史的累积。

## 3. RB：保留协方差后，枝权重差已由普通损失支付

保留N/TV/LB的原P、第一颜色χ4/c的Q和共同首次分离前停时T，c=3−2δ。令b0=G_G(x,y)、Z_k=r_k/(c b0)，再加真实vacuum retention；下式τ特指原完整μ/P record的原终止时刻，不是T或新retention停时：
\[
 \kappa_k={G_{H_k}(x,y)\over b_0},\qquad
 E_P(1-\kappa_\tau)=l,\qquad d\le l\le\delta.
\tag{B25.8}
\]
κ随删边不增。首次κ<ρ时停，0<ρ<1；flag优先级先检查原upper/lower likelihood，再检查retention，随后clock和原停时。因此
\[
 P(\mathrm{retention\ flag})\le{l\over1-\rho},\qquad
 Q(\mathrm{retention\ flag})\le{Ml\over1-\rho}.
\tag{B25.9}
\]
第二式用的是该flag上真实Z<M；触发多种退出的答案按既定优先级处理，最后一个非桥overshoot答案仍计入。没有把阈值通过不连续的box-limit事件传递。

在0<δ≤1/2内，接续同H上的LB固定M、η、s和足够大R的宏观标记选择，可保留下界；比值界只断言于每个实际retained query-target pair：
\[
 \mathfrak U_{\rm ret}\ge{\beta_H\over2}
 -\left[t^{-2}+3(M-1)+{3(M-1)\over1-\rho}\right]\delta,
 \quad
 1\le {r_{H_k}^{xy}\over G_{H_k}(x,y)}\le{3M\over\rho}=:L_*.
\tag{B25.10}
\]
这里β_H是TV在同一个H族上的初始重叠margin。没有断言任意δ趋零序列与H自动相交。

在该前缀选含查询边的真实核心B，外面是与B各仅交于一个顶点的附着枝。选择只依赖前缀/查询，独立于目标索引。有限图可取实际block；临界应用只剥有限个真实单顶点附着块，其余图保留作B，不调用无限block-tree定理。先行[peer331 AD](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-articulation-detour-information.md)给精确源奇偶投影和off-route zero，这部分明确归属同行。

一个枝里的全部源投影成附着点的一个parity；源归一化乘积在query中消去。目标x经过枝的source-aware因子记R_x，vacuum因子为v_x=G_branch(x,πx)，GKS给R_x≥v_x>0。对不同投影的x,y，
\[
 J_H=R_xR_yJ_B,\quad J_H^0=v_xv_yJ_B^0,\quad
 \Delta_H=v_xv_y\Delta_B,
 \quad1\le{R_xR_y\over v_xv_y}\le L_*.
\tag{B25.11}
\]
相同投影的实际、canonical和横向query成本均为零。真实和canonical项的枝因子不同，不能约掉这个差。

令U_H=[J_H−J_H^0]_+、U_B=[J_B−J_B^0]_+。T的全源canonical预算给
\[
 0\le U_H-R_xR_yU_B
 \le(L_*-1)t^{-2}\Delta_H.
\tag{B25.12}
\]
把这个非负局部差先定义、再按原权重求和，可避免无穷减无穷，得到本批的实际支付：
\[
 \boxed{\mathfrak U_{\rm ret}=\mathfrak U_{\rm core}
 +\mathfrak D_{\rm branch},\qquad
 0\le\mathfrak D_{\rm branch}\le(L_*-1)t^{-2}l.}
\tag{B25.13}
\]
因而ρ=1/2时，可取L_*=6M，
\[
 \mathfrak U_{\rm core}\ge{\beta_H\over2}
 -[6Mt^{-2}+9(M-1)]\delta.
\tag{B25.14}
\]
所需正量被保留在同一原历史的实际核心中。对原目标限制I_k(x,y)，精确路由矩阵Ξ保留其非乘积结构；仅有
\[
 0\le\Xi_{zz'}\le L_*\bar w_z\bar w_{z'},\qquad
 \bar w_z=\sum_{\pi(x)=z}w_xv_x.
\tag{B25.15}
\]
再对实际投影核心源用GS，得到含核心源分母和conditional charge-potential的上比较。尚无这个核心时间和的小量上界；B可以仍是整张剩余图，剥枝有效性的概率也未估计。

## 4. SN：真实细分路径不会在这族上制造非消失线性增益

取N≥4的Curie–Weiss核心，每条核心边耦合K=β/N，0<β≤1，核心单位源、新内部点零源。以任意有限组私人路径替代一条核心边，内部点互不相交，没有额外交叉边；每条路可长短不一、正有限耦合不一，只要求
\[
 T_P=\prod_j\tanh J_{P,j},\quad k_P=\operatorname{atanh}T_P,
 \qquad\sum_{P\text{ above }e}k_P=K.
\tag{B25.16}
\]
积分内部自旋准确保留整个核心law和原源的C=EX²、δ。以原独立两副本q_i=σ_iτ_i，c_ij=G_ij²、s_i=h_i²/C定义signed linear gain L_I=s_I^T c_I^{-1}s_I。观察器可用所有核心与内部点的任意带符号线性系数。

对一条路径，内部条件均值含端点q控制项及cross-endpoint信号d_k(σ_iτ_j+σ_jτ_i)。SN没有把沿路多个点当作独立测量，而是精确计算平均条件噪声矩阵ℛ=V−vdd^T。其信息量为
\[
 I_P={Q\over1-vQ},\quad v={2(1-T_P^2)^2\over1+T_P^2},\quad
 Q={T_P^2\over(1-T_P^2)^4}
 \left[(1+T_P^2)^2\sum_j{1-t_j^2\over1+t_j^2}-(1-T_P^4)\right].
\tag{B25.17}
\]
端点罚项完整保留，长度一的路信息为零；正定性保证分母正。用Σ_j tanh(log(1/t_j))≤log(1/T_P)，在T_P≤1/4有I_P≤4T_P²log(1/T_P)，与路径长度无关。

实际核心端点law和孤立路reference的密度下界，以及所有核心q控制变量的正交投影，给完整有限比较。再用每条核心边的有效耦合总和约束，
\[
 \boxed{L_{\rm core}\le L_{\rm fine}
 \le\left(1+{8\log N\over N}\right)L_{\rm core}.}
\tag{B25.18}
\]
任意增加有限数量的并行路径也受此界约束。同行SF的核心边缘和fixed-β事实保留归属；SN另以真实Hubbard表示直接证明β∈[1/2,1)、ε=1−β、Nε²→∞的统一四阶cumulant误差，得到
\[
 \delta={1\over N\epsilon^2}[1+O((N\epsilon^2)^{-1})],\qquad
 {L_{\rm fine}\over\delta}
 =1+O\left({1\over N\epsilon^2}+{\log N\over N}\right).
\tag{B25.19}
\]
不将SF的非一致fixed-β余项外推到β趋1。固定0<β<1时也有比值趋1。对admissible非负diagonal design的最优量A_*，这里只用L_core≤A_*≤L_fine夹逼，故A_*/δ→1，不一般声称A_*=L_fine。

内部零源是实质假设。每张有限图上可选足够小的正内部源扰动保留序列渐近，这是存在性，非对任意正内部权重的统一结论。既有complete nonlinear q-only恢复可以与本结论共存：原始律确定性线性投影与marked covariance、完整非线性恢复是不同泛函。

## 5. CT：保持完整源边缘的三端口森林转移

先在有限零场自由铁磁森林上采用peer336 LF完整定理及review。对于同一完整、非零的非负源，记p=(Gw)²、c=G∘G、Q=c^{-1}。其Q的off-diagonal非正且Qp≥0。对任意观察子集I，令J为补集，
\[
 c_I^{-1}p_I=(Qp)_I-Q_{IJ}Q_{JJ}^{-1}(Qp)_J\ge0.
\tag{B25.20}
\]
这里Q_JJ^{-1}逐项非负可由收敛Neumann级数证明；源在I之外的贡献仍留在p里，并未丢弃。

对一个正有限铁磁三角形，三条边tangent为a,b,c，γ_12=(a+bc)/(1+abc)等。恒等式
\[
 \gamma_{23}-\gamma_{12}\gamma_{13}
 ={c(1-a^2)(1-b^2)\over(1+abc)^2}>0
\tag{B25.21}
\]
给x_i=√(γ_ijγ_ik/γ_jk)∈(0,1)。用这些tangent接到一个新隐藏中心，三叶星与原三角形的完整三自旋law相同：零场翻转对称性下三个二点矩决定全部非恒定偶Fourier系数。这是逐个boundary assignment的正factor等式，因而能在triangle cactus中逐块拼接，不仅是孤立块二点拟合。

把全部三角块换成各自私人中心，得到一个真正森林；所有原顶点的联合law、完整原源、C、δ及任意I上的(c_I,s_I)保持。零边先删，绝不把atanh(1)或奇异逆矩阵插进论证。于是
\[
 \boxed{c_I^{-1}s_I\ge0,\qquad
 \mathcal O(c_I,s_I)=L_I\le2\delta.}
\tag{B25.22}
\]
这里𝒪是peer336 VO的非负/diagonal/obstacle共同最优量；等号需要刚证明的charge符号，而非一般矩阵恒等式。

一般有限cactus还能先标出supp(w)∪I，在最小block-incidence子树上删去无关外枝。若每个活动cycle至多三个保留端口，先沿未保留弧积分，再将两端口的并行有效耦合合并、三端口三角形换星，可保留完整源/观察联合law并应用B25.22。不能先删去弧上的必要中间点；被观察或带非零源的点必须视作端口。这覆盖明定三端口cactus，不覆盖full positive Gaussian源下的临界立方格。

## 6. SQ：真正四端口均匀环的原四阶比较

均匀四边形可同时在四点带非负源和被观察，源不恒为零，已超出三端口星化。令t∈(0,1)为四条边相同tangent，
\[
 a=G_{12}={t+t^3\over1+t^4},\quad
 b=G_{13}={2t^2\over1+t^4},\quad
 E(\sigma_1\sigma_2\sigma_3\sigma_4)=b,
 \qquad a^2={b(1+b)\over2}.
\tag{B25.23}
\]
c=G∘G的四个Fourier特征值为D=1+b+2b²、1−b²（二重）、1−b。精确逆矩阵的off-diagonal非正；对B_ij=G_{·i}∘G_{·j}，直接计算相邻和相对两类，均有c^{-1}B_ij≥0，i=j时为单位向量。因此任意非负源都有c^{-1}(Gw)²≥0。

预算还必须用真实四阶spin law。SQ按iiii、iiij、iijj、iijk、1234五类形式标签比较source quartic系数；重复标签不删除。以k=-κ4/2、e为三个B配对的c^{-1}能量平均，所有类均证e≤2k。全异点使用的是真实四点期望b：
\[
 k(1,2,3,4)=b^2,\quad
 e(1,2,3,4)={b^2(10+7b+6b^2+b^3)\over6D},
\]
\[
 2k-e={b^2(2+5b+18b^2-b^3)\over6D}>0.
\tag{B25.24}
\]
对非负源求和，再用B25.20的窗口论证，得到与B25.22同式的完整均匀四边形结论。J=0时独立自旋直接给L=δ，∞耦合不在命题中。

若一个有限cycle的四个按序端口之间，四条弧的有效tangent乘积相同，且所有非零源和观察点只在四端口，积分弧内自旋就准确得到此均匀四边形。弧长/各边耦合可以不同。有效弧不等、有内部源或内部观察，均不能套用此证明；也未证明任意带源square-block拼接。

CT/SQ的非负charge结合VO给合法最优非负线性probe。对原两副本source函数m=E(X²/C|q)、d=E(XX'/C|q)，a≥0、a^T c_I a≤1及实际kernel P(Y=y|q)=[1+y tanh(θa^Tq_I)]/2，
\[
 b_\theta=E[d\tanh(\theta a^Tq_I)],\qquad
 b_\theta^2\le2\theta^2\delta,\quad
 \operatorname{Cov}(m+d,m-d\mid Y=y)
 =b_\theta^2-\delta\le(2\theta^2-1)\delta.
\tag{B25.25}
\]
θ≥0；θ=1/3时为−7δ/9上界。若L_I=0选择零probe，不形成归一化除法。这里q是原图的完整allocation；隐藏森林或四端口的条件源函数不与原m,d等同。转移的是完整源–观察联合矩，然后在原图自身的complete-q上应用原parity恒等式。该logistic/parity接口归属已有VO及前批归属记录，不认领为本批新的一般定理。

## 7. 来源、真实角色和核验

GS/RB由native形成、response完整非作者审核；C、T、N、TV/LB等前置输入按旧review范围继承。RB的AD factorization归属peer331；本批root还完整读AD405LF及其总审中的完整AD段LF1–77，其余IH/UF/CB审段没有伪装成已读。

SN由scale推导路径条件噪声、精确precision能量及统一界，root有最初细分/控制变量形成贡献；response独审全SN1–26。response旧森林作者身份明确，但SN新预算不以该森林四阶定理作前提，不能为自己的旧森林增加独审票。

CT/SQ由scale推导，CT由root完整独审，SQ由response完整独审。peer336 LF/VO各自完整main/review的身份与阅读范围在[原始来源索引](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/cactus-source-index-batch25.json)和本批总ledger逐项绑定；早期共同森林/精细source扣项、非负优化及logistic界保留同行归属。没有文献范围的优先性断言。

Root逐篇全文阅读并作本报告整合，不把自己参与形成的SN/C或已审核旧稿重复计票。[报告转录核对](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/check-batch25-report-transcription.md)只检查本报告与确切主稿/审稿的范围、公式和来源是否一致。所有冻结作者、review和两个来源索引原字节保留；报告若在冻结前有措辞修订，由核对记录精确标明。

本批数学程序、有限枚举、模拟、符号程序及旧checker执行均为零。实际论证由解析推导及完整独立审稿承担。Git blob/SHA、相对链接、旧叶保护与全部正文回读只是发布完整性检查，不能被称为数学验证。源索引中完整、选段、报告与继承阅读逐项区分；同行未读正文不因报告标题而升级成定理前提。

## 8. 下一步仍针对原模型的未付量

最直接的缺口是B25.14的实际核心正占据与B25.7/核心GS上界之间：需要一个确实利用临界立方格几何和原查询history的时间预算，或找到另一个可证明的小量比较。对任意残余源的局部空间有限性，或附着枝可精确投影，都不足以完成这一步。

第25批未采用更后面的统一边耦合occupation候选，也未采用正在形成的第一/第二颜色affinity组合。它们独立冻结、完整审核后才进入下一自然批次，不能从摘要或未完成推导写成已证。

若转向线性观察路线，CT/SQ/SN明确了哪些真实有限图结构已有constant-order预算；仍需在指定临界立方格、完整原source上证明相应预算并获得非消失信号。有限图族上的成功或失败都不是原固定临界命题的证明或反例。即使正四阶幅度最终得到，固定纯幂、全实mesh唯一场与全部矩、最终场OS/聚类以及Möbius/SCT仍需分别完成。
