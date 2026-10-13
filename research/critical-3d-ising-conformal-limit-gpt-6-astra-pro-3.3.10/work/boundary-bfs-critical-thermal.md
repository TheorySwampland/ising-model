# 原临界 RI 删除的边界探索、热预算尾界与单点扩散性

## BE0. 对象、形成身份与尚未支付的目标

作者 `/root/critical_profile_quantitative`；共同形成者 `/root`。本稿全为作者侧形成，0 独审票。本轮没有另开 child。前一批 B46 的完整独审与 handoff 已由本作者于 2026-10-13 02:28:39 / 02:29:06 UTC 实际接收，并在单独作者回执中接受 scoped PASS、0 数学 R1；本稿不改其任何冻结文件，也不据此声称其远端已发布。需要的有限热比较、RI 插入和条件方差接口在本稿中重新给出推导，并保留前批完整证明来源。原批 ORM14–15 是已发布、作者先前完整接收的域截断接口。

保持原最近邻零场 Ising 于 `β=β_c(Z³)`、完整 Gaussian `w_R(x)=exp(−|x|²/(2R²))`、全实数 `R≥1`、原方差 `V_R=G_E(w_R,w_R)`，其中 `E=Z³`。普通 RI 使用 rate-one-per-directed-edge Green `g=(-Δ)^−1`、`γ=g(0)` 和原避免律 `P(O^u∩K=∅)=exp(−u cap_g K)`，`u=α/R`、固定 `α>0`。任意域的自旋协方差都指自由有限体积极限；统一记 `V_D(w)=G_D(w1_D,w1_D)`。

本路线当前的 RI 宏观响应目标是 `liminf_{R→∞} E d_E(O^(α/R);w_R)/V_R>0`。本稿修复确定顺序 frontier 可能完全失明的问题，证明合法 BFS 证书的双边等价、统一指数尾界，以及无需幂指数的单点热权重趋零和抽样误差消失。**尚未证明** BFS 证书以固定正概率达到 `V_R` 的固定比例。

## BE1. 随机排列不能修复的真实有限反例

取原格点上的诱导四点路径 `x−a−b−y`，所有耦合为任意 `β>0`，`t=tanh β`，cut 为 `S={a,b}`。最终源只在 `x,y` 取正值 `z_x,z_y`。原图 `G(x,y)=t³`，最终图端点断开，所以

\[
 d_H(S;z)=2z_xz_y t^3>0.
 \tag{BE1}
\]

无论先删 `a` 或 `b`，第一次已经断开 `x,y`。第二次的 candidate 在当前图只有一个邻点，积分其自旋只给常数因子，故 retained-source response 与星热导数均为零。第一次没有已删 occupied 邻点；第二次有，但权重为零。因此对每个顺序、也对独立均匀随机排列，occupied-predecessor thermal sum 恒为零。

使用适应源、保留未来待删点的 Gaussian 系数也不能修复：第二次仍是度数 1 的零响应。此反例否定一般有限诱导图上的无权频率转为加权 frontier 比例；它不否定完整三维格点与真实 RI 的目标。修复必须用 RI 轨迹通向盒外的实际几何，并完整支付边界起始费用。

## BE2. 三个有限接口及其证明地位

对有限诱导图 `H`、`v∈H`，令 `K=H−v`，取 `z≥0,z_v=0`。把 `v` 的现存星边统一改为 `s`，其他耦合保持原值，定义

\[
 \delta_{H,v}(z)=G_H(z,z)-G_K(z,z),\qquad
 \tau_{H,v}(z)=\left.\partial_s G_{H_s}(z,z)\right|_{s=\beta}.
\]

令 `t=tanh β`、`q_j(t)=((1+t)^j+(1−t)^j)/2`，固定常数

\[
 L_\beta=\frac{2(1-t^2)^5}{tq_6(t)q_4(t)},\qquad
 U_\beta=\frac{4(1-t^2)}t.
\]

本稿使用并在附录 A 重构有限证明的接口是

\[
 0<L_\beta\delta_{H,v}(z)\le\tau_{H,v}(z)
 \le U_\beta\delta_{H,v}(z)
 \quad\text{当 }\delta_{H,v}(z)>0,
 \tag{BE2}
\]

零响应时两边都为零。所有现存度数都至多 6。

第二项为原 RI 的外部占据条件插入，附录 B 给出所需概率证明：

\[
 P(v\in O^u\mid\mathcal F_{\ne v})
 \ge c\,1_{\{\exists a\sim v:a\in O^u\}},\qquad c=1/36.
 \tag{BE3}
\]

第三项是单点 upper，BE12 完整证明
`δ_{H,v}(z)≤G_H(z,δ_v)²`。这里右边 `δ_v` 为单点源，不是删除响应符号；为避免混淆，后文直接写 `Σ_x z_x G_H(x,v)`。

这些接口均保留真实当前图。没有背景响应单调性、没有 inverse-covariance M-matrix，也不以 pristine 热导数替换更新图。

## BE3. 有限盒的边界起始 occupation BFS

令 `Λ=J_N=[−N,N]³∩Z³`，其内顶点边界为 `∂_inΛ=J_N−J_(N−1)`。算法只观察真实 RI occupation：

1. 按固定顺序查询全部边界顶点，occupied 即从当前 Ising 图删除；这些是 seed queries。
2. 对已观察 occupied 顶点，将尚未查询的盒内邻点按固定规则入 FIFO 队列。首次入队即作标记，防止重复；所有边界查询先完成。
3. 查询队首。若 occupied，删除它并将尚未入队/查询的盒内邻点入队；若 vacant，不改图且不添加邻点。队列空即停止。

总查询数不超过 `|Λ|`。每个非 seed 查询在查询前已经有一个已知 occupied 邻点。队列、下一顶点、已经删除的集合以及使用的源都由 occupation 历史决定，不额外观察路径、局部时间或 labels。

## BE4. 为什么停止时没有隐藏的内部 occupied 点

普通 RI 的每个 occupied 点都被某条双无限暂态最近邻轨迹访问。沿该轨迹从盒内一点走到首次离盒，得到一条全部 occupied 的盒内路径，终点位于内边界。因此 `O^u∩Λ` 的每个连通分量都接触内边界。

算法先查询所有边界顶点。若停止后还剩一个未查询 occupied 点，沿它通向边界的 occupied 路径，必有一个未查询点紧邻某个已查询 occupied 点；后者查询时应已把前者入队，矛盾。所以停止后全部未查询点都 vacant，最终图恰为 `Λ−O^u`，几乎处处成立。边界全 vacant 时，盒内也必全 vacant。

此完整性利用真实 RI 的支持性质；对一般 iid 或相关 occupation 场不成立，不能把它当作通用 BFS 事实。

## BE5. 随机查询顶点的合法条件化

对一个可能的查询前历史 `h`，令下一顶点为 `v(h)`，已知 occupied 集为 `A(h)`、vacant 集为 `B(h)`。它们互不相交，且 `v(h)∉A(h)∪B(h)`。当前图与适应源是

\[
 H(h)=\Lambda-A(h),\qquad
 z(h)=w1_{H(h)-\{v(h)\}},\qquad
 \tau(h)=\tau_{H(h),v(h)}(z(h)).
\]

到达该 history 的事件只依赖 `v(h)` 之外的 occupation；对于非 seed 节点，`A(h)` 已含一个邻点。因此 BE3 对固定 history 事件合法适用。再对有限 decision tree 的所有 history 节点求和，便得到随机 next vertex 的条件下界。

这不假设随机选择的顶点与自身 occupation 独立；也没有先条件于整个 cut 后再把一个非适应源宣称为 predictable。

## BE6. proposal 与实际 occupied 热预算

定义

\[
 F_N(w,u)=\sum_{\text{非 seed 查询 }i}\tau_i,
 \qquad
 \Theta_N(w,u)=\sum_{\text{非 seed 查询 }i}X_i\tau_i,
 \tag{BE4}
\]

其中 `X_i=1_{v_i∈O^u}`。`F_N` 包括查后 vacant 的 proposal，`Θ_N` 只计实际删除。二者都是有限、非负随机变量；没有给未查询顶点分配权重。BE5 逐节点给

\[
 \boxed{c\,\mathbb EF_N\le\mathbb E\Theta_N\le\mathbb EF_N.}
 \tag{BE5}
\]

第二个不等式路径上成立。零概率 history 直接取其零的联合概率，无须定义不唯一的条件比值。

## BE7. 真正逐删望远镜与 endpoint 费用

对 occupied candidate `v`，当前图 `H`、适应源 `z=w1_{H-v}` 满足精确式

\[
 V_H(w)-V_{H-v}(w)
 =\delta_{H,v}(z)+2w_v\sum_{y\in H-v}w_yG_H(v,y)+w_v^2.
 \tag{BE6}
\]

所有项非负。令 `L_N=V_Λ(w)−V_(Λ−O^u)(w)` 为 finite full loss，`B_seed,B_int` 为 seed/非 seed retained responses，`Q_N` 为全部 endpoint 项，则

\[
 L_N=B_{\rm seed}+B_{\rm int}+Q_N,
 \qquad L_\beta B_{\rm int}\le\Theta_N\le U_\beta B_{\rm int}.
 \tag{BE7}
\]

这里 endpoint 期望只用 `G_H≤G_E` 和原 singleton marginal `p_u=1−e^{−u/γ}`：

\[
 \mathbb EQ_N\le p_u\sum_v[2w_v(G_Ew)_v-w_v^2]
 \le2p_uV_w.
 \tag{BE8}
\]

不需要 occupation 独立性。hypothetical response 也满足 `δ_{H,v}(z)≤V_H(w)≤V_Λ(w)`，故每个 proposal `τ_i≤U_βV_Λ(w)`。实际删除望远镜则给路径上 `Θ_N≤U_βV_Λ(w)`。

## BE8. seed 的 full-loss 费用无需额外 source 项

seed 阶段仅删边界 occupied 点，剩余图包含完整 `J_(N−1)`。所以 seed full loss 满足

\[
 0\le L_{\rm seed}\le V_\Lambda(w)-V_{J_{N-1}}(w)
 \le V_w-V_{J_{N-1}}(w)\le E_{N-1}(w).
 \tag{BE9}
\]

其中已发布 ORM14–15 对任意非负 `w∈ℓ¹` 给

\[
 E_M(w)=2\|w\|_1\sum_{x\notin J_M}w_x
 +4\|w\|_1\sum_{x\in J_M}w_xm_M(x)\longrightarrow0,
 \tag{BE10}
\]

`m_M(x)` 是原完整盒的临界 plus magnetization。该界对诱导域一致，不含速率。BE9 已经控制 full loss，包含 source endpoint 部分；不能再把同一费用重复加一次。特别 `B_seed≤E_(N−1)`、`Θ_seed≤U_βE_(N−1)`。

## BE9. 原无限域静态响应的精确双边证书

用户的静态响应使用最终源

\[
 d_E(O^u;w)=G_E(w1_{E-O^u},w1_{E-O^u})
              -G_{E-O^u}(w1_{E-O^u},w1_{E-O^u}).
\]

ORM 使初始、最终域的 finite truncation 误差都位于 `[0,E_N(w)]`，所以 finite 与 infinite full losses 的差位于 `[−E_N,E_N]`。原 full loss 减去静态响应是非负 endpoint 项，期望至多 `2p_uV_w`。结合 BE5–9，

\[
 \boxed{
 \frac{\mathbb EF_N}{36U_\beta}-E_N(w)-2p_uV_w
 \le\mathbb E d_E(O^u;w)
 \le\frac{\mathbb EF_N}{L_\beta}+E_{N-1}(w)+E_N(w)+2p_uV_w.
 }
 \tag{BE11}
\]

上界中的 seed 在 full-loss 层扣除，故无需 `U_β/L_β` 放大其误差。并且

\[
 \mathbb EF_N\le36\mathbb E\Theta_N
 \le36U_\beta V_\Lambda(w)\le36U_\beta V_w.
 \tag{BE12}
\]

若改在完整 `E` 上执行同样查询，只删 `O^u∩J_N`，则 partial full loss 与最终 full loss 的差在 `[0,E_N]`；此版本的左边可不付 `E_N`，但其 `τ_i` 是无限图局部扰动。本文的主要证书坚持全部权重来自有限图。

## BE10. 全实数 R 的确定 Borel 盒选择

对每个实数 `R≥1`，选择最小整数 `N(R)≥ceil(R²)+2`，使

\[
 E_{N(R)-1}(w_R)+E_{N(R)}(w_R)
 \le\frac{\|w_R\|_2^2}{R}.
 \tag{BE13}
\]

每个固定 `R` 的存在性由 ORM 收敛得到。固定 `N` 时，所有 Gaussian 加权表达式在 `R` 的紧区间上由同一个可和 Gaussian 控制，所以连续；最小满足可数 Borel 条件的整数选择为 Borel。对固定 `N`，有限 decision tree 的期望是有限连续函数之和，故代入 `N(R)` 后仍为 Borel。在同一个带 labels 的 RI Poisson 构造中，有限点 occupation 关于 level 的阈值事件可测；故随机 `f_R` 也可取联合可测版本。

定义

\[
 f_R=\frac{F_{N(R)}(w_R,\alpha/R)}{V_R},\qquad
 r_R=\frac{\mathbb E d_E(O^{\alpha/R};w_R)}{V_R},\qquad
 C_\alpha=1+2\alpha/\gamma.
\]

注意 `f_R` 是随机变量，而 `r_R` 是确定的均值。`V_R≥||w_R||₂²`、`p_(α/R)≤α/(γR)` 给

\[
 \boxed{\frac{\mathbb Ef_R}{36U_\beta}-\frac{C_\alpha}{R}
 \le r_R\le\frac{\mathbb Ef_R}{L_\beta}+\frac{C_\alpha}{R}.}
 \tag{BE14}
\]

因此原响应正的全实数 liminf 等价于 `liminf E f_R>0`。没有给出 `N(R)` 的速率或多项式上界，不声称 `F_N` 随 `N` 单调，也没有选取整数/网格子序列替代原全序列。

## BE11. 所有 N 的统一指数尾界

固定有限 `Λ`，设 `B=U_βV_Λ(w)>0`。在非 seed 查询置 `a_i=τ_i/B`，其他步置零；停止后 padding 到固定最多 `|Λ|` 步。每个 `a_i` 是查询前可测且属于 `[0,1]`，`X_i` 的条件概率 `p_i≥c=1/36` 当 `a_i>0`。路径上

\[
 Y=\sum_iX_i a_i=\Theta_N/B\le1.
\]

对于任意 `λ>0`，令 `q=1−e^{−λ}`。由 `1−e^{−λa}≥a(1−e^{−λ})`，

\[
 \mathbb E[e^{cq a_i-\lambda X_i a_i}\mid\mathcal H_{i-1}]
 =e^{cq a_i}[1-p_i(1-e^{-\lambda a_i})]
 \le e^{cq a_i-c(1-e^{-\lambda a_i})}\le1.
\]

因此有限乘积为非负 supermartingale，初值 1。终时 `Y≤1` 给

\[
 \mathbb E\exp\!\left[c(1-e^{-\lambda})\frac{F_N}{B}\right]
 \le e^\lambda.
 \tag{BE15}
\]

取 `λ=log 2`，得到不依赖 `N,u,w` 的

\[
 \boxed{\mathbb E\exp\!\left[\frac{F_N}{72U_\beta V_\Lambda(w)}\right]\le2.}
 \tag{BE16}
\]

此处没有独立 Bernoulli 假设，也没有无穷可选停止步骤。`V_Λ≤V_R` 后，对任何 `N` 的 `f=F_N/V_R`，

\[
 P(f\ge s)\le2e^{-s/(72U_\beta)},\qquad
 \mathbb E f^2\le4(72U_\beta)^2.
 \tag{BE17}
\]

第二式可直接由 `e^x≥x²/2` 得到。因此这些预算一致可积，不能用罕见但任意巨大的 proposal 支撑正均值。若 `m=Ef>0`，Paley–Zygmund 给

\[
 P(f\ge m/2)\ge\frac{m^2}{16(72U_\beta)^2}.
 \tag{BE18}
\]

结合 BE14，该响应目标等价于存在固定 `ε,p>0`，使对所有充分大实数 `R` 有 `P(f_R≥ε)≥p`。这一**固定正事件概率仍未支付**。

## BE12. 单点删除 upper 的完整有限条件方差证明

固定有限零场 `H`、`z_v=0,z≥0`、`U=Σz_xσ_x`，记 `F_H(v)=⟨Uσ_v⟩_H`。spin flip 与 `σ_v²=1` 给 `P(σ_v=±1)=1/2` 和 `E(U|σ_v)=σ_vF_H(v)`。给定 `σ_v=+1`，`K=H−v` 的邻点受到非负场 `h`；给定 `−1` 则为 `−h`，两种条件方差由 spin flip 相等。故总方差公式给

\[
 \operatorname{Var}_H(U)=\operatorname{Var}_{K,h}(U)+F_H(v)^2.
\]

沿 `λh,0≤λ≤1`，GHS 第三截断相关非正使
`∂_λ Var_(K,λh)(U)=Σ_{x,y,a}z_xz_yh_a⟨σ_x;σ_y;σ_a⟩_(K,λh)≤0`。
这是命名的 GHS 非负场接口；没有把它误写成任意场的结论。另可直接使用 Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3 的逐对截断协方差上界，对非负 `z_xz_y` 求和得到同一方差比较；其 Remark 1.4 明确记录非负场方向的 GHS 单调性。本作者本轮亲自读取该 primary 的 operative 范围，见 BE19/source；不声称重证或通读该文定理证明。于是

\[
 \boxed{0\le\delta_{H,v}(z)
 =F_H(v)^2-[\operatorname{Var}_{K,0}(U)-\operatorname{Var}_{K,h}(U)]
 \le F_H(v)^2.}
 \tag{BE19}
\]

左边为 GKS。最终不等式通过自由有限体积和 `ℓ¹` 源截断传递。对任意实际诱导图 `H`、`0≤z≤w_R`，GKS 给

\[
 F_H(v)\le F_R(v):=\sum_xw_R(x)G_E(x,v).
 \tag{BE20}
\]

该 upper 不能反向用作 lower；单点源的自身方差不变就是退化例子。

## BE13. 临界相关衰减和谱原点无 atom

对固定 `L` 和 `x∉J_L`，域 Markov 性与 plus/minus 边界单调控制给
`|E(σ_0|outside J_L)|≤m_L^+(0)`。因此

\[
 0\le G_E(0,x)\le m_L^+(0)\quad(x\notin J_L).
\]

原临界磁化为零、亦为 ORM 所用的命名定理输入，给 `m_L^+(0)→0`，所以 `G_E(0,x)→0`。无需另加未读的 clustering 定理或速率。

协方差的正定性和平移不变性允许使用标准 Herglotz/Bochner 谱表示接口：存在 torus 上的概率测度 `μ`，使

\[
 G_E(0,x)=\int_{\mathbb T^3}e^{ik\cdot x}\mu(dk),\qquad\mu(\mathbb T^3)=G_E(0,0)=1.
\]

归一化盒 Dirichlet kernel `|J_L|^{-1}Σ_{x∈J_L}e^{ik·x}` 的绝对值至多 1，逐点趋于 `1_{k=0}`；dominated convergence 使其积分趋于 `μ({0})`。另一方面 `G(x)→0` 使同一个盒平均趋零。因此

\[
 \boxed{\mu(\{0\})=0.}
 \tag{BE21}
\]

这里只使用标准谱表示，不声称已读某篇外部谱论论文全文。

## BE14. 完整 Gaussian 的最大单点权重趋零

Poisson 求和公式给全部实数 `R≥1` 和基本 torus 中的 `k`：

\[
 \widehat w_R(k)=(2\pi)^{3/2}R^3
 \sum_{m\in\mathbb Z^3}e^{-R^2|k+2\pi m|^2/2}\ge0.
 \tag{BE22}
\]

所以 `|F_R(v)|≤∫hat w_R dμ=F_R(0)`，而 `V_R=∫hat w_R²dμ`。离开任意固定原点邻域 `B_δ` 时，Gaussian 和满足 `hat w_R≤C_δR³e^{−c_δR²}`。分割谱积分并在 `B_δ` 上用 Cauchy–Schwarz，

\[
 \frac{\sup_vF_R(v)}{\sqrt{V_R}}
 \le\sqrt{\mu(B_\delta)}+
 \frac{C_\delta R^3e^{-c_\delta R^2}}{\sqrt{V_R}}.
\]

`V_R≥||w_R||₂²`，一维上下矩形和给
`|R^{-1}Σ_ne^{−(n/R)²}−√π|≤1/R`，因此 `||w_R||₂²~π^{3/2}R³` 对全实数成立。固定 `δ` 后第二项趋零，再令 `δ↓0` 并用 BE21，得到

\[
 \boxed{h_R:=\frac{\sup_vF_R(v)^2}{V_R}
       =\frac{F_R(0)^2}{V_R}\longrightarrow0.}
 \tag{BE23}
\]

没有假设 `η`、`ν`、幂律振幅或谱密度存在。结合 BE2、BE19–20，所有 `N`、所有实际 BFS 历史和 hypothetical queries 一致有

\[
 \boxed{\frac{\tau_i}{V_R}\le U_\beta h_R\longrightarrow0.}
 \tag{BE24}
\]

这是保留原临界长程二点函数与完整 Gaussian 的扩散性估计，不是短程 kernel 替代。

## BE15. 适应抽样误差在 L² 中一致消失

对非 seed 查询置 `b_i=τ_i/V_R`，其余/padding 步为零；令 `p_i` 为真实历史下 occupation 条件概率。定义

\[
 f_N=\sum_i b_i,\quad Y_N=\sum_iX_ib_i=\Theta_N/V_R,\quad
 A_N=\sum_i p_ib_i,\quad M_N=Y_N-A_N.
\]

有限 martingale differences 正交，`b_i≤U_βh_R`、`Y_N≤U_β`，故

\[
 \boxed{
 \mathbb EM_N^2=\mathbb E\sum_i p_i(1-p_i)b_i^2
 \le U_\beta h_R\,\mathbb EA_N
 =U_\beta h_R\,\mathbb EY_N
 \le U_\beta^2h_R\longrightarrow0.
 }
 \tag{BE25}
\]

此界对 `N` 一致，故容许 BE13 中无速率且可能很大的 `N(R)`。`c f_N≤A_N≤f_N` 和 `Y_N≤f_N` 给

\[
 c f_N-|M_N|\le Y_N\le f_N.
 \tag{BE26}
\]

因此一个固定正 proposal 事件会转化成真实 occupied 热质量，误差趋零。此结论排除宏观单点跳跃/抽样误差，但不产生所需事件。

同一指数 supermartingale 用 `b_max=U_βh_R>0` 缩放，在 `λ=log2` 时还给逐 `R` 的明确单侧界

\[
 \boxed{
 P\!\left(Y_N<\frac{f_N}{72\log2}-\varepsilon\right)
 \le\exp\!\left[-\frac{(\log2)\varepsilon}{U_\beta h_R}\right]
 \quad(\varepsilon>0).
 }
 \tag{BE27}
\]

证明是指数在该事件上至少为 `exp((log2)ε/b_max)`，而其期望至多 1。无需 `h_R` 的未知速率。

## BE16. 精确有限 decision-tree 概率

每个兼容 history 节点的已知 occupied/vacant 集为不交 `A,B`，下一点 `v∉A∪B`。确定算法的该节点由这些记录的回答唯一复原，所以其达到事件就是对应有限 partial-occupation 事件。精确地

\[
 \rho(A,B)=\sum_{T\subset A}(-1)^{|T|}e^{-u\operatorname{cap}_g(B\cup T)},
\]
\[
 \pi(A,B;v)=\sum_{T\subset A}(-1)^{|T|}
 [e^{-u\operatorname{cap}_g(B\cup T)}-
  e^{-u\operatorname{cap}_g(B\cup T\cup\{v\})}].
 \tag{BE28}
\]

`EF_N`、`EΘ_N` 分别是非 seed 节点的 `Σρτ`、`Σπτ`。所有非 seed 节点都具有 occupied anchor，所以 `π≥ρ/36`。两者整体为非负概率，不能丢掉单个交替项作下界。有限盒的所有 Ising 权重、容量矩阵和 parameter `β_c` 都保留原值；没有进行数值认证或声称计算容易。

## BE17. 可以成立的局部补偿式，以及不能成立的替换

固定共同源 `z_a=z_v=0` 和图 `H`，写 `D_av=G_H(z,z)−G_(H-a-v)(z,z)`。精确地
`δ_v(H−a)=D_av−δ_a(H)`，而 GKS 给 `D_av≥δ_v(H)`。所以

\[
 \delta_v(H)\le\delta_a(H)+\delta_v(H-a).
 \tag{BE29}
\]

BE1 的路径反例使后项为零、前项承担全部响应。因此相邻删除造成的响应消失只能计入早先的 variance loss，不能推断它留存在新的图里。适应源在 `a` 原有非零权重时，还必须另处理该源的删除费用；不能裸套共同零源式。

## BE18. 已解决与仍未解决

本稿证明了：随机顺序频率论证的严格反例；真实 RI 边界 BFS 的完整性和适应合法性；全部 seed/source/domain 费用；全实数、无速率的有限盒选择；统一指数尾与一致可积；原临界 Gaussian 单点权重趋零；实际 occupied 抽样误差一致消失。

本路线的 RI 宏观响应目标现在等价于一个没有 weighted-frontier 盲点、也没有 rare-spike 或宏观单点抽样问题的明确事件：存在固定 `ε,p>0`，使所有充分大实数 `R` 都有 `P(F_(N(R))≥εV_R)≥p`。**本稿尚未证明这件事。**

不能把当前图换成 pristine 图，不能假设响应随背景删除单调，不能用 `ν≤1` 或数值临界指数补足缺口。原宏观容量支付、非 Gaussian 共形标度极限、唯一幂律/振幅和完整 OS/SCT 均仍 open。

## 附录 A. 热比较的有限解析重构

令现存邻集为 `N(v)`，度数 `d≤6`，`U=Σzσ`。积分 `σ_v` 得 `δ(s)=F(t)/D(t)`，其中 `F=Σ_{A even,|A|≥2}t^|A| Cov_K(U²,σ_A)`、`D=Σ_{A even}t^|A|⟨σ_A⟩_K`，`1≤D≤q_d`。所有系数非负。

偶星界 `C_A≤Σ_{\{a,b\}⊂A}C_ab` 有有限两副本证明：置 `τ=σσ′`，协方差等于 `2E[1_{τ_x≠τ_y}1_{τ_A=−1}E(σ_xσ_yσ_A|τ)]`。给定 `τ` 后两侧独立且耦合 `2J`；两侧 odd-star current union bound `⟨σ_xσ_B⟩≤Σ_{a∈B}G_xa` 给每个跨侧 pair 的相同复制式。重复标签先配对、对角为零；对有序非负 `z_xz_y` 加总。因此 `t²A₂≤F≤t²q_(d−2)A₂`，`A₂=Σunordered C_ab`。

写 `F=at²+bt⁴+ct⁶`，`a=A₂`，`b≤binom(d−2,2)a`，`d=6` 时 `c≤a`。`tF′/F` 对 `c` 增加，且对 `b` 的导数符号为 `a−ct⁴≥0`；取系数上限得 `tF′/F≤2+tq′_(d−2)/q_(d−2)≤4`。由于 `tD′/D≥0`，得到 `δ′≤4(1−t²)δ/t`。

下界用有限 currents：pair covariance 是两种交叉源 pairing 的非连接质量之和；对有序 `x,y` 加权后合并成因子 2。把 `K` 中源 `[xb],[ya]` 且 `a↮b` 的两 currents 提升到 `H_s`，仅边 `vb` 可非零，第一份奇数、第二份偶数。新源 `[xv],[ya]` 且 `v↮a`；不同 `b` 事件互斥，新增权重 `sinh(s)cosh(s)`。对 `a` 求和无序 pair 计两次。物理 partition 的新增自旋因子 2 抵消，`Z₀(H_s)/Z₀(K)=cosh(s)^dD(t)`，故
`δ′≥2t(1−t²)^(d−1)A₂/D²≥[(1−t²)/t]·[2(1−t²)^(d−2)/(q_dq_(d−2))]δ`。

`d≤1` 或 `A₂=0` 时响应和导数都零；不可实现 current 源用未归一化零和，不定义不存在的概率。以上仅有限图 currents；最终协方差不等式经自由有限体积及 `ℓ¹` 截断传递，不建立无限非连接事件，也不需 `2β_c` 唯一性。取 `s=β_c,d≤6` 得 BE2。

## 附录 B. 原 RI 的 occupied-neighbor 下界重构

命名采用 Sznitman 的普通 RI 构造：hit-a 轨迹的首入 `a` 截面法则 `Q_a`，过去条件不再回 `a`，独立未来为从 `a` 开始的 SRW；固定 level 的 hit-a 原子数有限，给定 count 与有序 labels 后路径独立，补集 Poisson 部分独立。该 primary 接口在前批由作者实际阅读，完整范围将列于 source；不声称重证整个构造定理。

对任意 outside-v occupation 事件 `E`、邻点 `a∼v`，在全部 `E∩{a occupied}` 配置中选择最低 label 的 hit-a 原子，未来前插固定 `a,v,a`。过去、所有 labels 和其他原子不变；首入截面保持，固定删前两步是唯一 inverse，即使旧未来也有相同前缀或访问过 `v`。outside-v trace 保持。

给定 count、labels、其他原子和过去，Markov 性给任意可测未来集合的像测度恰为原来的 `1/36`；单调类后对所有这些变量及可能无限的独立外部 Poisson 配置积分。像包含于 `E∩{a occupied,v occupied}`，故 `P(E,aocc,vocc)≥P(E,aocc)/36`。注意像测度乘 `1/36`，推前密度则乘 `36`，方向不能倒写。对六邻点分割、再取条件期望即得 BE3。

此证明保持的是 outside occupation，不保持路径时序/局部时间。rate-one-per-directed-edge 规约只把离散 Green 除以 6、容量/强度乘 6；条件跳链每步仍 `1/6`，前缀成本不变。全邻 vacant 时中心必 vacant，故不存在无条件统一插入率。

## BE19. 阅读归属与候选状态

Root boundary formation note `post46-root-boundary-exploration-formation.md`，10259 B / 108 LF，SHA256 `ae52aeb2c95e7d9e83dffc76ee1a2f4eddf3071bcd3d37ecbbd2a412ac65fe1e`，本文作者已于 2026-10-13 02:18:51 UTC 实际完整接收并重构。反例、BFS修复、seed付费为共同形成；指数 supermartingale、原临界谱扩散性和抽样 martingale 由本文作者提出，root作作者侧重构与细节补充。均0独审票。

GHS 是标准非负场第三截断相关接口；本文完整写出从它到单点 upper 的有限推导，不冒称本轮新读 GHS 原始论文。本作者本轮亲自取得 Ding–Song–Sun arXiv:2107.09243v3 PDF，实际完整显示并读取连续 L0–406，于 2026-10-13 02:32:30 UTC 确认完成；operative 部分是有限模型 L38–64、Theorem 1.1 L112–114、Corollary 1.3 L123–124、Remark 1.4 L129–136。仅使用这些接口，未声称通读全 13 页或完整证明。Herglotz/Bochner、Gaussian Poisson求和、有限 martingale正交性与Paley–Zygmund作为标准数学接口命名使用，未虚构外部全文阅读。ORM原文件、前批RI primary的实际来源范围与本批形成原文另存source。

本稿初始形成时 B46 review 尚未正式交付；冻结前作者已按 BE0 所记实际完整接收，并在 `batch46-author-review-acceptance.json` 接受原冻结范围。B46 的独审不覆盖本稿新结果。本稿正文完成时仍为候选、0 独审票，未采用、未发布；本次作者冻结及之后身份变更用单独真实回执记录，不回填正文。
