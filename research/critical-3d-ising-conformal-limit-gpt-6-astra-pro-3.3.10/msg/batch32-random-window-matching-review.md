# 第 32 批 RWM：随机步行窗口下原始 minimum-matching 证书的唯一完整独审

Unit **Ising 3.3.10**。Reviewer：**/root/batch25_integration**。日期：2026-10-12 UTC。**结论：scoped PASS；没有数学 R1。** 本票仅绑定下述完整初冻，并由本 reviewer 独立重构其 Sections 1–8、RWM1–RWM32 和全部未编号论证。形成作者是 **/root 与 /root/batch24_integration**；两位作者的稿件接收、来源角色和以往审票均不是本次独审证据。原始三维非高斯共形场极限问题保持 **OPEN**。

## 1. 被审对象、成立命题和独立性

被审 [完整主稿](../work/random-window-matching-decay.md) 为 **28,311 bytes / 374 LF**，Git blob **a9c728d00c2eb822c4a28bdbf9acb19e60954344**，SHA256 **a2e289812fbeaee40af64c53d6f831764226049bdfa3e7a23afae66490990616**。我核验了该文件与 scratch `random-window-matching-decay-initial-freeze.md` 完全同字节；本票不审查形成中未冻结的版本，也未修改主稿。

成立的条件命题是：在原始零场、最近邻、单位耦合 Ising 的固定有限临界逆温度和 free-exhaustion 状态下，保留每个实数尺度的完整 Gaussian 源；若另有固定 \(a_0>0, 1\le q<4/3, R_0<\infty\)，使所有实数 \(R\ge R_0\) 满足 \(V_R\ge a_0R^{6-q}\)，则对每个固定 \(\alpha>0\)，
\[
\lim_{R\to\infty,\ R\text{ real}}
\max_{A\in\{Q,B\}}\sup_{N\ge1}
\frac{\mathbb E_{\mathcal O}\mathcal C(\mathcal O^{\alpha/R}\cap A_N;w_R)}{V_R}=0.
\]
这里 \(A_N\) 是稿内固定原点的立方或 Euclidean 球窗口；\(\mathcal C\) 是准确的原始 full-graph vacuum 与独立 fresh deleted-graph FK 的全部奇簇 minimum-matching 证书。**方差幅度假设没有被证明；sup 在障碍期望之外；结论不是实际 retained covariance loss 的上界。**

我没有参与 RWM 的问题路线、候选推导、反例、修补或文本形成。此前撰写 LOR31、审查 ORM27/OP29 和其他整合工作不产生本稿贡献，也不产生本稿额外审票。本次并非对作者身份或仓库历史盲审；我独立检查的是数学和实际来源。没有委托形成作者代做证明核验。

## 2. 实际完整阅读与准确来源边界

我实际完整读取主稿 **LF1–125、126–250、251–374**，没有未读的截断段。另实际完整读取初冻 source ledger **172 LF**、initial-freeze JSON **43 LF**、formation JSON **95 LF**、root candidate-reception JSON **40 LF**。这些文件说明来源、贡献及历史状态，不代替证明。root 接收记录中的初冻后平移/有限并集建议未加入本票结论。

| 实际读取对象 | 本次核验的完整身份 | 本 reviewer 本次实际阅读及采用范围 |
|---|---|---|
| [NCO22](../work/native-capacity-next.md) | 固定 commit `70b71b85b207307ffb5df0e468de5aba52c4839e`；37,756 B / 462 LF；blob `bf5f42cc22f1237ab6aac4946ca192d583b8768f`；SHA256 `ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a`。 | 新读 LF1–67、245–317、435–462，共 **168 LF**；此前个人完整 462 LF 阅读保留，但本次不称新全篇审计。采用 NCO6、NCO23–26 和固定窗口极限；重构 rate-one killed equilibrium、out-flux 和避免率。原生 current/observer 结论及其祖先不作前提。 |
| [MCD30](../work/matching-certificate-decay.md) | 固定 commit `c436a282bd67687ab5ae9d507c321c206772d59b`；23,582 B / 288 LF；blob `f85340acad4ebf91fbdb71777301c64b0db878b1`；SHA256 `a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97`。 | 本次重新完整读取 **LF1–144、145–288**，重构 MCD1–24 和固定有限障碍/完整可和源的适用性。采用 MCD4–5；MCD27 的条件例子没有被当作实际随机障碍基数结论。没有把原 MCD 审查者 root 变成本稿的独立审查者。 |
| [PM36，MCD5 的有界来源核对][PM] | 固定 commit `ac74e3002f425b522a0f48041e188390f34f3bf0`；scratch `native-comparison-source-PM36.md` 为 19,878 B / 524 LF；blob `4e3f9737daefded8f2596191bc3c884f931dbda1`；SHA256 `8ad5e422c3b26ab569fe1607146048402f78a76acc0cd3fd968a837329393389`。 | 本次补读 **LF1–279、345–410，共 345 LF**，按实际返回的数段连续补齐；采用有限 PM1–17 的同图质量/归一化证明及固定有限 \(K\) 的无限空间、可和源 passage。此前个人完整 524 LF 阅读保留；本次没有新全篇或祖先递归审计，也没有采用单边/历史推广为 RWM 前提。 |
| [原题](../input/problem.md) | 2,354 B / 18 LF；blob `30a1064c0386821a8a3653fa52eb0e8791b92a76`；SHA256 `331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634`。 | 本次完整 18 LF；只核对目标仍未完成，不作为当前条件证书定理的数学前提。 |

以上为准确本地字节核验和实际文本阅读；没有声称本 reviewer 在本批重新从远端取得这些固定 commit。所有 unit 的证据地位平等；PM 文件自身的历史 pending 标签既不是否定证明的理由，也不是通过本票的证据。

初冻配套记录身份如下：source JSON 为 **8,656 B / 172 LF**，blob `538cfb167d9acd95075a70f397fb9435caa23233`，SHA256 `c9b0ddc458734d44915843b2d46783628c586459818aee88c52cede2b391dfe2`；initial-freeze JSON 为 **1,893 B / 43 LF**，blob `06a5c8d02612d5b3a4dbd3cec690dbd896992ff8`，SHA256 `d7464c676b53dbfce340fd29ebbb46d73d9c1b4139a53e605db7b7e7abf4c17c`；formation JSON 为 **4,758 B / 95 LF**，blob `cf7bb4cae169701c7960854c117d4345584e2fad`，SHA256 `2a4114e68d2ed224c7a4e04a47e05c5e530e265c9ca49706faef622c47698ea4`。root candidate-reception JSON 为 **1,378 B / 40 LF**，blob `7c773d87614397efdb6a3d33154c34727aac38f9`，SHA256 `abc210e4a210a20dbf779ee453f204797a48b7025fa99f81f8cb24f6e4d499a7`。记录中的冻结前 RWM21 加号修复已经包含在被审初冻；本票没有要求或实施该形成修复。

## 3. RWM1–4：证书、同图归一化和采用的确定性上界

每个固定实数 \(R\ge1\) 的 \(w_R\ge0\) 属于 \(\ell^1\)，故 \(U_{w_R}\) 绝对有界，\(W_R<\infty\)，\(0<V_R\le W_R^2\)。正性可由 FK 质量平方的对角项直接看到。删除有限 \(O\) 的全部 incident bonds 后，删点保留为图上的零源孤立点；所有质量来自同一 \(H\) 上的 \(z=w_R\mathbf1_{O^c}\)。全体 \(A\)-奇簇数有限且偶数，是有限偶集合 \(A=\partial(\eta\cap K(O))\) 在簇划分下的奇偶总和；即使有无限簇或质量为零的簇，定义仍成立。

为核对 MCD5，我重新检查 PM 的有限密度：
\[
D_K=\sum_{B\subset K}t^{|B|}I_{\partial B}^{H},\qquad
Z_K=\varphi_HD_K\ge1,\qquad
\mathsf q_K(B)=t^{|B|}\varphi_H(I_{\partial B}^{H})/Z_K.
\]
独立簇着色及插边展开给出原始 FK 的 \(H\)-边 marginal 密度 \(D_K/Z_K\)；将 even vacuum 按 \(\eta\cap K=B\) 分解给出同一个 \(\mathsf q_K\)。这里没有去掉 \(Z_K\)，没有源质量偏置，也没有把 vacuum 当成 marked-current 法。

\(I_A^H\) 是 increasing：合并偶簇保持偶性。未条件化 FK 的 association 因而给出其与条件 \(I_A^H=1\) 的单调 coupling。每个上层簇包含偶数个下层奇簇，可以在簇内配对；同图源平方增加包含每个配对的 \(2a_i a_j\)，其余项非负。平均并用真正 \(\mathsf q_K\) 混合，得到
\[
0\le\mathcal C(O;w_R)
\le V_E(z)-V_H(z)\le V_E(w_R)=V_R.
\]
条件事件概率为零时该项混合权重为零，不非法条件化；概率为一时没有奇簇费用。对固定有限 \(K\) 和固定源，有限连接关系的 path witnesses、非负质量截断及 \(W_R^2\) 支配允许 PM 的 free-volume/source 极限。没有把这一固定源支配常数称为 \(R\)-一致极限控制。

MCD4 的新上界也经重构：有限投影不等式和 edge boundary 给 \(M(O)\ge2|O|^{2/3}\)；可选取至少 \(cM(O)\) 个分离 mixed plaquette 和 retained markers。有限 even vacuum 的互不相交 cycle-toggle orbit 精确分解为条件独立 bits，每种 parity 的概率至少 \(t^4/(1+t^4)\)。这不是无限 vacuum orbit 的条件化。fresh FK 与 vacuum 独立；每个 marker 的星形边全闭条件概率至少 \(e^{-12\beta_c}\)，分离星形集合给出 sequential conditional lower bound，而不是 FK 边独立性。

这些有限概率界给出奇簇数 \(n\ge cm\) 的指数高概率，其中 \(m\ge cM(O)\)。对固定偶数 \(n\ge2\)，均匀 perfect matching 中每对的概率 \(1/(n-1)\)，故 minimum cost 不超过 \(W_R^2/(n-1)\)；\(n=0\) 直接取零。按 \(n\ge cm\) 分割期望，处理有界 \(m\)，得 \(C_\beta W_R^2/(1+M(O))\)。固定 \(O\) 的局部 marker/vacuum tail 先过无限体积，再对实际无限 FK 的完整可和源用同一代数界，因此适用于任意有限形状与位置。删点本身因原 vacuum 偶约束不能被误用为奇 marker。

所以 RWM3 的两个上界及空集精确零都成立。原假设 RWM4 的 \(q\) 只控制 \(V_R\) 的额外下界，不能与 FK 参数 2、实际 Ising 临界指数或已证明的幅度混同。

## 4. RWM6–11：rate-one 容量、有限 equilibrium 与壳差恒等式

普通 walk 的三个坐标是独立的两个 rate-one Poisson 过程之差；其完整生成元为 \(\Delta\)，总跳率 6。Fourier symbol \(a(\xi)=2\sum_j(1-\cos\xi_j)\) 在 torus 上下界足以给 \(a(\xi)\ge c|\xi|^2\)。取 Fourier 积分绝对值得 \(p_t(x)\le p_t(0)\le C(1+t)^{-3/2}\)，非负性由真实 walk law 给出。于是 \(g(0)<\infty\)，\(a^{-1}\in L^1\)，每个非零有限实 charge 的 \(g\)-energy 严格为正。没有用到空间 Green 主项或常数。

对任意支撑在 \(A_N\) 上的非负概率 charge \(\mu\) 和有限支撑 \(f=1\) 于 \(A_N\)，Fourier weighted Cauchy–Schwarz 给
\[
1=|\langle\mu,f\rangle|^2\le(\mu^{\mathsf T}g\mu)\langle f,Lf\rangle.
\]
稿内 tent 的 support 为 \(O(N^3)\)，每条 bond 变化至多 \(N^{-1}\)，且 unordered bonds 只计一次，能量不超过 \(CN\)。对 charge 取下确界可得 capacity 上界 \(CN\)，不需声称已证明另一 infinite Dirichlet variational principle。uniform charge 的 cardinality 至少 \(cN^3\)，semigroup contraction 给短时 integrand \(\le|A_N|^{-1}\)，heat bound 给长时 integrand \(\le C(1+t)^{-3/2}\)；在 \(N^2\) 分割积分得该 charge energy \(\le C/N\)，故 capacity 下界 \(cN\)。方向正确，实数半径和小 \(N\ge1\) 均可吸收于常数。

有限 \(L_U\) 对角保持六、出口保留 killing。对非空有限 \(F\subset U\)，hitting probability \(h_{F,U}\) 在 \(F\) 等于一、外部为零、其余点 harmonic，故 \(e_{F,U}=L_Uh_{F,U}\ge0\) 支撑于 \(F\)。由 \(h=g_Ue\) 得 \(c_F=\sum e=e^{\mathsf T}g_Ue>0\)。\(e/c_F\) 是许可的非负概率 charge，其能量 \(1/c_F\)；任意其他 charge 的 \(g_U\)-Cauchy–Schwarz 反向比较证明 RWM10，没有无约束矩阵逆电荷的符号漏洞。

固定 \(F\) 后令 \(U\uparrow\mathbb Z^3\)：\(g_U\uparrow g\) 在 \(F\times F\) 一致，故最低能量收敛、capacity 单调下降。有限邻居公式给 \(e_{F,U}\to e_F\ge0\)，且 finite sums 可过极限，得到 \(h_F=ge_F\)、\(\sum e_F=\operatorname{cap}_g(F)\)。因此 \(F\subset G\) 时
\[
\sum_xe_G(x)h_F(x)=\sum_ye_F(y)h_G(y)=\operatorname{cap}_g(F),
\]
正好给 RWM11 的 shell difference。所有和都是有限集合上的和；\(h_G=1\) 于 \(F\)。系数对应当前 rate-one Green，不缺因子 6，也不借离散时 Green 的另一 convention。

## 5. RWM12–17：坐标矩、球边界和定量壳连续性

这是我重点逐常数核对的步骤。对整数 \(s\ge1\)、\(T=8s^2\)，坐标位移满足 \(EY_T^2=16s^2\)、\(EY_T^4=768s^4+16s^2\le784s^4\)。令 \(Z=Y_T^2\)，则 \(E[Z;Z\ge4s^2]\ge12s^2\)，Cauchy–Schwarz 给 \(P(|Y_T|\ge2s)\ge9/49\)。对称性使任一指定方向概率至少 \(9/98\)。平方的 submartingale maximal bound 给过程越过 \(100s\) 的概率至多 \(16/10000\)；差值严格大于 \(1/12\)。三个独立坐标同时成功的概率因此至少 \(p_0=12^{-3}\)。

令各坐标方向朝零，零坐标任选稿内负方向。对 cube，起点每个坐标绝对值至多 \(n+s\)，终点 inward displacement 至少 \(2s\)，反向越零的超越至多 \(100s\le n\)，因此终点落入 cube。对 ball，\(n<r=|x|_2\le n+\sqrt3s\)，最终 inward displacement \(d_j\in[2s,100s]\) 给
\[
|X_T|_2^2\le r^2-4s\sum_j|x_j|+30000s^2
\le n^2-(4-2\sqrt3)ns+30003s^2\le n^2,
\]
因为 \(4-2\sqrt3>1/2\)、\(n\ge100000s\)。坐标可能越零不会破坏该平方展开。整个事件上的 \(\ell^\infty\) distance 离 \(F\) 不超过 \(101s\)，所以成功发生在首次到达 \(102s\) 之前。这核实 RWM15 的真正 hitting-before-exit 概率，不只是终点位于内部的边缘概率。

整数值距离每个 nearest-neighbor jump 最多变化一。取 \(s_0=\lceil\max(h,1)\rceil\)、\(s_j=102^js_0\)，在所有 \(100000s_j\le n\) 的层应用 strong Markov，进入该层没有 overshoot。初始距离小于 \(s_0\) 时也可直接用第零层估计；在从未 hit \(F\) 的事件上，每个需要的有限距离层几乎必然被到达，因为 walk 从有限集合几乎必然退出。故 escape probability 至多 \((1-p_0)^J\)，其中
\[
J=\lfloor\log_{102}(n/(100000s_0))\rfloor+1
\]
在有可用层时成立。这个表达式给 RWM16 的 \(C((h+1)/n)^\eta\)，\(\eta=-\log(1-p_0)/\log102>0\)。无可用层时放大同一常数使界至少一，未遗漏近边界、小半径或 \(x\in F\) 的退化情形。

对 \(n=(1-\varepsilon)N\ge2\)，cube 的距离误差至多 \(N-n+1\)。ball 将 \((n-2)x/|x|_2\) 舍入至最近 lattice point，误差 Euclidean norm 小于一，所得点在 \(B_n\)，且 \(\ell^\infty\) 距离至多 \(N-n+3\)。把此距离代入 escape bound，再用精确 RWM11 与 \(\sum e_{A_N}\le CN\)，得到
\[
0\le\operatorname{cap}_g(A_N)-\operatorname{cap}_g(A_{(1-\varepsilon)N})
\le CN(\varepsilon+N^{-1})^\eta
\]
对两族、所有实数 \(N\ge4\)、\(0<\varepsilon\le1/2\) 同时成立。两个离散窗口偶然相等时左端为零。很小的 \(\eta\) 仍足够用于有序极限；没有必要或依据把它提升为最优 boundary exponent。

## 6. RWM18–22：真实高概率范围而非范围均值

固定 \(q<4/3\) 后，区间 \(3q/2<r<b<2\) 非空。参数在取极限前固定。\(m_N=\lfloor N^b\rfloor\)、\(\ell_N=\lfloor N^{b-r}/2\rfloor\) 对充分大 \(N\) 满足 \(\ell_N\ge1\)。从 inner cube/ball 出发，若在 \(m_N\) 步内退出 outer window，位移 Euclidean norm 至少 \(\varepsilon N\)。向量 walk 是 martingale，平方范数是 submartingale；其终时二阶矩为 \(m_N\)，故 bounded stopping/Doob 给 RWM19 的 \(m_N/(\varepsilon^2N^2)\)。没有把 mean exit time 倒用为 early exit probability。

RWM7 的 transience 与每次 mean holding time \(1/6\) 给 return probability \(0<\varrho<1\) 和 \(g(0)=1/[6(1-\varrho)]\)。每个固定点首次访问后的总访问次数是几何分布，尾概率 \(\varrho^{j-1}\)。若某点在前 \(m_N+1\) 个位置中出现超过 \(\ell_N\) 次，可按其首次访问时刻并用 strong Markov；对至多 \(m_N+1\) 个时刻作 union bound，得到稿内保守上界 \((m_N+1)\varrho^{\ell_N-1}\)。不同点的 local times 不需要、也没有被假定独立。

排除 early exit 和过大 local time 后，所有访问在 \(A_N\)，不同点数至少 \((m_N+1)/\ell_N\ge2N^r\ge N^r\)。floor 不损坏方向，因为 \(m_N+1>N^b\)、\(\ell_N\le N^{b-r}/2\)。于是用两个坏事件概率之和再截于一得到真正 \(b_N(\varepsilon)\)；当和超过一时 \(1-b_N=0\) 仍是正确下界。固定 \(\varepsilon>0\) 后第一项为 \(O(N^{b-2})\)，第二项为多项式乘 \(e^{-cN^{b-r}}\)，所以其在全部实数 \(N\ge M\) 的 supremum 趋零。这里支付的是 uniformly-in-start 的概率估计，holding times 无需进入 range 数量。

## 7. RWM23–26：真正 out-flux Poisson、好轨迹筛选与有限记录极限

先固定稿内的 \(N,\varepsilon,m_N\) 和 \(u\ge0\)，选择含 \(Q_{N+m_N+2}\) 的有限外盒 \(U\)。每个 \(x\in U\) 发出 mean \(u d_U^{\rm out}(x)\) 的独立 Poisson 条真实 killed walk。由于 \(d_U^{\rm out}=L_U1\)，
\[
\sum_xd_U^{\rm out}(x)P_x(H_F<\tau_U)
=\langle L_U1,g_Ue_{F,U}\rangle
=\operatorname{cap}_{g_U}(F).
\]
因此 hit-\(F\) 的 trajectory count 的均值就是 \(u\operatorname{cap}_{g_U}(F)\)，并给 exact avoidance exponent。这里的轨迹测度总强度没有被归一化成非空 trace 的概率；随机强度、常数 6、或入口分布都没有被换掉。

记 \(K=A_{(1-\varepsilon)N}\)。good trajectory 先 hit \(K\)，其后第一段 \(m_N\) 步 stay in \(A_N\) 且 range 至少 \(N^r\)。在 first hit \(K\) 用 strong Markov；条件均值下界来自对每个起点都成立的 RWM22。由于任一 \(m_N\)-step segment 的坐标最多移动 \(m_N\)，chosen \(U\) 使该段不会先被外盒杀掉。故这里用的是正确 unrestricted forward walk segment，不是更换入口 law 或以 survival 条件化未来路径。

对原独立 Poisson paths 作实际 thinning，good count 为 Poisson，均值 \(\Lambda_{\rm good}\ge u\operatorname{cap}_{g_U}(K)(1-b_N)\)。每条 good path 已独自贡献足够多的 window sites，其他轨迹重叠与其此前路径无损这个下界。若 \(0<|\mathcal O_U^u\cap A_N|<N^r\)，则至少一次 outer hit 且没有 good。因 no outer hit 包含于 no good，
\[
P(0<|\mathcal O_U^u\cap A_N|<N^r)
\le P(\text{no good})-P(\text{no outer hit})
\le e^{-u\operatorname{cap}_{g_U}(K)(1-b_N)}-e^{-u\operatorname{cap}_{g_U}(A_N)}.
\]
这一步不需要两个 count 相互独立。含空集的小范围事件只需第一项。capacity 单调与 \(0\le b_N\le1\) 保证显示差值非负。

随后只在 **固定 \(u,N,\varepsilon,m_N\)** 下令 \(U\uparrow\mathbb Z^3\)。对固定有限 \(A_N\) 的每个 \(F\subset A_N\)，avoidance 收敛；有限 inclusion–exclusion 决定每个 binary pattern，故 cardinality 事件同样收敛并给 RWM26。采用的是 NCO 已建立的全空间 subset marginal，而不是新造 whole-trajectory limiting law。不同 \(N\) 所需的 finite auxiliary \(U\) 可以不同；极限后的不等式对每个 \(N\) 成立，常数一致。只在每个固定 \(u_R\) 使用同一 subset 的嵌套窗口；无需所有 \(u\) 的共同 trajectory process。

## 8. RWM27–32：全实数 \(R\) 下的三范围统一优化

Gaussian 单坐标和 \(\sum_n e^{-n^2/(2R^2)}\le CR\) 在每个实数 \(R\ge1\) 成立，故 \(W_R\le CR^3\)。与额外幅度假设及 MCD4–5 合并，得到递减 envelope
\[
\Phi_R(v)=\min\{1,K_0R^q/(1+v^{2/3})\},\qquad \Phi_R(0)=1
\]
（\(K_0\ge1\)、\(R\ge1\) 使最后等式与定义一致）。证书的真实空集值仍是零。此处只使用 envelope 的单调性；没有假定实际 matching certificate 随删除集合单调。

先固定 \(0<\delta<1<T<\infty\) 和 \(0<\varepsilon\le1/2\)。三个范围逐一如下。

- **\(1\le N\le\delta R\)**：空集证书为零，非空时证书/\(V_R\le1\)，所以 \(F_R(N)\le1-e^{-u_R\operatorname{cap}(A_N)}\le C\alpha\delta\)。若在有限小 \(R\) 时该范围为空，不影响极限。不能将这一步改成对真实 covariance loss 的同样上界。
- **\(\delta R<N<TR\)**：按 \(0<|O|<N^r\) 与 \(|O|\ge N^r\) 分割，前项用 RWM26 的差而不是仅 no-good 概率；\(e^{-a}-e^{-b}\le b-a\) 的适用条件 \(0\le a\le b\) 已有保证。后项至多 \(K_0R^qN^{-2r/3}\)。壳差界和 \(\sup_{N\ge\delta R}b_N(\varepsilon)\to0\) 给中范围 limsup 至多 \(C\alpha T\varepsilon^\eta\)，而余项统一不超过 \(K_0\delta^{-2r/3}R^{q-2r/3}\to0\)。
- **\(N\ge TR\)**：嵌套障碍 restriction 给 \(|O_{R,N}|\ge|O_{R,TR}|\)，故逐样本 envelope 不超过 \(\Phi_R(|O_{R,TR}|)\)。于是即使实际 \(\mathcal C\) 没有单调性，也有 \(\sup_{N\ge TR}F_R(N)\le E\Phi_R(|O_{R,TR}|)\)。对比较窗口用 RWM26 的含空集第二项、inner radius \(TR/2\)、容量下界 \(cTR\)，得到 limsup 至多 \(e^{-c\alpha T}\)；大 cardinality 项同样为 \(O(R^{q-2r/3})\)。空比较窗口的概率在此明确保留。

两族的 coarse capacity、boundary 和 range 常数可以取公共值。将三个范围的 supremum 用其和控制，正好给 RWM32。极限顺序是：先 \(R\to\infty\) 穿过所有实数；固定 \(\delta,T\) 令 \(\varepsilon\downarrow0\)；再 \(\delta\downarrow0\)；最后 \(T\uparrow\infty\)。对每个固定 \(\alpha>0\)，右侧趋零，与非负性共同证明 RWM5。没有选择依赖未知收敛率的辅助参数。

## 9. 量词、退化情形和 law 的交叉检查

| 检查点 | 本票核对的准确处理 |
|---|---|
| Gaussian 完整源与 \(R\) | 固定 \(R\) 时先定义完整可和源上的无限 Ising/vacuum/FK 对象；之后所有 \(R\)-界直接使用该对象。不交换 \(W_R^2\) 发散时的支配极限。 |
| 空障碍与零奇簇 | \(\mathcal C(\varnothing;w_R)=0\)，无奇簇直接零；所有奇簇包括零质量，未剔除或重新优化集合。大窗口仅给 envelope 人工零点值一。 |
| 离散几何 | \(N,n\) 为实数，距离/嵌入步数为整数；稿内 rounding、\(N^{-1}\) 壳误差、\(m_N,\ell_N\) 的 floors 均有正确方向。 |
| 边界起点/相同窗口 | 起点在 inner set 时 hit time 为零；薄壳两集合相等则差为零；有界半径和无可用距离层由常数处理。 |
| 极端坏事件参数 | \(b_N=1\) 时 good 下界为零仍正确；\(u=0\) 的有限 Poisson 不等式退化正确；主定理使用固定 \(\alpha>0\)，不宣称对变动 \(\alpha_R\) 一致。 |
| 每个样本的图与 source | 对每个有限 \(O\) 单独使用实际 \(H(O)\) 的 fresh FK 和 \(w_R\mathbf1_{O^c}\)；原 vacuum 始终完整原图。不同 deleted graphs 没有共享一个错误的固定 FK 法。 |
| 窗口优化 | supremum 在 \(E_{\mathcal O}\) 外，半径可随 \(R\) 确定性变化；没有交换为 \(E\sup\)，也未让窗口看见障碍后选择。 |
| \(q<4/3\) 与范围 | 严格不等式用于选 \(3q/2<r<b<2\)；\(q=1\) 包含在内，\(q=4/3\) 未证明。此证明在端点不能选参数，不是端点命题为假的证据。 |

主稿 LF38 的单个固定 lattice translation 备注可按步行平移不变性和 MCD 常数不依赖位置理解；本票的冻结主结论仍是 RWM5 写明的两固定中心窗口。**不增添对所有 translations 的额外 supremum、有限并集、任意形状或 adaptive rule 的结论。** 初冻后提出的扩展没有作为当前前提、已证明结果或审查修补混入。

## 10. 相对于原题的实际意义和未付条件

这项结果把 MCD 的确定性 cardinality 上界接到真实 ordinary obstacle level \(\alpha/R\) 上，并在额外 smeared-variance 幅度假设下排除了这两窗口族的 **averaged raw original-vacuum/fresh-FK minimum-matching 证书** 保持正的归一化幅度。小窗口的低 hit probability、中窗口 conditional positive-small-trace 事件以及大窗口的真正 range 概率都已支付；没有把 \(E|O|\) 大倒推成有正概率的大范围。

这不排除其他有限窗口组合或修正后的 matching observable，也不排除实际 retained response 具有宏观正性。由于 \(\mathcal C\le\text{实际 loss}\)，证书趋零不能倒推出 loss 趋零，更不能证明 ORM response 的上界或全部逐边恢复项的退化。本票不采用 ORM/LOR/IT/IID、fractional probe、marked law \(Q_R\)、random-domain homogeneous Gram 比较、iid 删除或 native current capacity 结论为隐藏前提。

原模型的幅度假设 RWM4、正宏观 retained response/native weighted-capacity 幅度、固定纯幂全实 mesh 无子列场极限及全 Schwartz 混合矩收敛均未完成。非高斯性、完整 scalar OS（包括 clustering）、分离点光滑 \(S_n\)、二点归一化和有限像域上完整 Möbius/SCT covariance 也没有由本稿证明。原题 OPEN 与 scoped PASS 同时成立。

## 11. 证明证据、形成角色和接收门槛

本票的独立核验来自实际数学重构：准确 PM/MCD product law，MCD 上界的有限几何与概率机制，ordinary Fourier/energy 比较，finite equilibrium，定量 boundary hitting，high-probability range，实际 Poisson thinning 和明确限序。文本计数、散列、JSON 解析、已有 review 标签或作者的接受记录不构成数学证据。没有做数值模拟、程序枚举、符号自动检查或以工具输出代替证明。

本批没有新抓取或声称全文审查任何外部 primary paper。用到的有限 FK association/GKS free exhaustion、Markov/Poisson 基本性质作为准确背景保留；Sznitman 全 trajectory-space 构造、percolation 结论、sharp spatial Green 常数、continuum capacity asymptotic、ADS 及各来源的无关祖先不被递归升级为本票新审计范围。

形成记录所列两位作者都有数学贡献，不能算本稿独审。root 以往是 MCD 的审查者，这只是当前直接来源的一项历史角色。本票为 RWM 的 **一个**新的完整非贡献者审查，后续任一文档整合、作者接收或导航核验均增加零张独审票。

在本票冻结交接时，**两位形成作者对本票实际完整阅读并接受的步骤仍待发生**；初冻 source/formation 记录中的旧 pending 是历史快照。允许后续在真实全文接收后按既有程序做严格可逆的 status-only 替换；本票没有预先宣布两位作者已接收，也没有代为修改主稿、其他 unit、导航或发布到远端。

## 12. 最终审查处置

**scoped PASS；无数学 REQUEST CHANGES / R1。** 通过范围是本报告第 1 节准确写明的条件定理，以及初冻 RWM1–32 在其显式假设、图、源、归一化和限序下的全部辅助结论。报告中的推导是对被冻结证明的审查核对，不是把形成稿缺失的证明或初冻后扩展偷偷加入定理。

实际完整读回和最终审票 bytes / LF / Git blob / SHA256 在随票 scratch handoff 中独立记录，避免给本文件植入自引用哈希。该身份只绑定本票字节，不制造额外数学证据、作者接收或第 32 批 publication claim。原始问题 **OPEN**。

[PM]: https://github.com/TheorySwampland/ising-model/blob/ac74e3002f425b522a0f48041e188390f34f3bf0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/parity-cluster-matching-response-batch-36.md
