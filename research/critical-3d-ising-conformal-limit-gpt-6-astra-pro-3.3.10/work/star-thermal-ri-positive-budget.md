# 原临界 Ising：局部热导数、真实 RI 插入与已支付局部响应

## TP0. 作者、对象与边界

形成作者：`/root/critical_profile_quantitative`；有限 current 证明与 RI 插入核查共同形成者：`/root/critical_profile_quantitative/pair_covariance_certificate`；原 thermal 接口、RI 边界提醒和固定前缀插入简化由 `/root` 提供并经作者重构。三者均为作者侧形成，独立票数均为 0。本稿在 scratch 形成和冻结后，现作为 Ising 3.3.10 第46批采用。writer 与 child 本批未读 B44 文件；root 在另批 B44 的参与不属于这项个人 no-B44 声明，且 B44 不是本稿数学前提。未读 AGENTS2，不改其他 unit 或共享文件。冻结原稿与 source/freeze 原样保存，本采用稿仅第5、446行更新状态和个人范围。

始终使用原三维最近邻零场 ferromagnetic Ising 的 `β=β_c(Z³)`，以及普通 RI 占据集 `O^u`，其规约是每条有向最近邻边跳率为 1，`g=(-Δ)^−1`，`γ=g(0)`，

\[
 \mathbb P(O^u\cap K=\varnothing)=e^{-u\operatorname{cap}_g(K)}.
\]

对全部实数 `R≥1`，保留完整

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 V_R=\sum_{x,y}w_R(x)w_R(y)G_{\mathbb Z^3}(x,y),\quad u=\alpha/R.
\]

主要新结论：固定图的星热导数与单点删除响应有严格正的双边常数；真实 RI 在已有 occupied 邻点的条件下具有 `1/36` 插入下界；原临界完整 Gaussian 的静态响应有一个所有常数明确、实际支付的 `order R²` 绝对下界。最后一项给出的保证除以 `V_R` 后趋零，**没有**证明目标宏观正比例下界。有限体积历史证书保留实际临界图与真实 RI 概率，仍需支付远距热权重。

## TP1. 有限星耦合的精确代数

固定有限图 `K`、新顶点 `v` 和它的不同邻点集 `N`，`d=|N|≤6`。星边 `v-a` 的耦合均为 `s≥0`，其他耦合固定非负，所得图为 `H_s`。取 `U=Σ_x z_x σ_x`，`z≥0,z_v=0`，定义

\[
 \delta(s)=\langle U^2\rangle_{H_s}-\langle U^2\rangle_K,
 \qquad t=\tanh s,\quad
 q_j(t)=\frac{(1+t)^j+(1-t)^j}{2}.
\]

令 `C_A=Cov_K(U²,σ_A)`，`G_A=⟨σ_A⟩_K`。积分掉 `σ_v` 给出

\[
 \delta(s)=\frac{F(t)}{D(t)},\quad
 F(t)=\sum_{A\subset N:\ |A|\ge2\ \mathrm{even}}t^{|A|}C_A,
 \quad D(t)=\sum_{A\subset N:\ |A|\ \mathrm{even}}t^{|A|}G_A.
 \tag{TP1}
\]

GKS 使所有系数非负，并有 `1≤D≤q_d`。后文 `δ′` 是对 `s` 求导，`F′,D′,q′` 是对 `t` 求导，二者不混用。

## TP2. 偶星协方差的有限证明与次数控制

写

\[
 A_2=\sum_{\{a,b\}\subset N}\operatorname{Cov}_K(U^2,\sigma_a\sigma_b),
\]

邻点 pair 是无序 pair。有限图上对任意偶集 `A`，

\[
 0\le C_A\le\sum_{\{a,b\}\subset A}C_{\{a,b\}}.
 \tag{TP2}
\]

给出所需证明以固定系数。对奇集 `B`，current 源点 `x` 的分量至少连接某个 `a∈B`；union bound 与 switching 给
`⟨σ_xσ_B⟩≤Σ_{a∈B}G_{xa}⟨σ_{B\{a\}}⟩≤Σ_{a∈B}G_{xa}`。若 `x∈B`，右边已有 `G_xx=1`，同样成立。

取独立两个 replicas `σ,σ′`，令 `τ=σσ′`。精确地

\[
 \operatorname{Cov}(\sigma_x\sigma_y,\sigma_A)
 =2\mathbb E_\tau[1_{\tau_x\ne\tau_y}1_{\tau_A=-1}
       \mathbb E(\sigma_x\sigma_y\sigma_A\mid\tau)].
\]

给定 `τ`，两侧自旋独立，内部耦合为 `2J`，跨侧边消失。指标保证 `x,y` 异侧、`A` 每侧奇数个标签。对两侧分别使用上一个 odd-star bound，展开后每个跨侧无序 pair 恰对应其协方差的相同复制式。删去额外指标后即得逐个 `x,y` 的 TP2；按有序 `z_xz_y≥0` 加总。重复标签在同一侧先配对，`x=y` 的协方差恰为零。这只是有限图代数；不调用 `2β_c` 的无限体积唯一性。

固定 pair 包含于大小为 `k` 的偶集恰有 `binom(d−2,k−2)` 次，故

\[
 t^2 A_2\le F(t)\le t^2q_{d-2}(t)A_2\quad(d\ge2).
 \tag{TP3}
\]

特别 `A_2=0` 等价于 `F≡0`。`d≤1` 时直接 `δ≡0`，不定义 `q_{d−2}`。

## TP3. 对数导数和可证明的上界

当 `A_2>0,s>0` 时令 `r_F=tF′/F,r_D=tD′/D`。精确地

\[
 \frac{t}{1-t^2}\frac{\delta'}\delta=r_F-r_D.
 \tag{TP4}
\]

非零次数属于 `{2,4,6}`，故 `2≤r_F≤2⌊d/2⌋`，而 `r_D≥0`。原猜想上界 `δ′≤6(1−t²)δ/t` 因此成立。

事实上对 `d≤6`，

\[
 r_F\le2+\frac{tq'_{d-2}}{q_{d-2}}\le4.
 \tag{TP5}
\]

证明：写 `F=a t²+b t⁴+c t⁶`，`a=A_2>0`，由 TP2 得 `b≤binom(d−2,2)a`，在 `d=6` 时 `c≤a`；超出次数的系数为零。`d≤5` 的比值随 `b` 增加。`d=6` 时
`r_F=(2a+4bt²+6ct⁴)/(a+bt²+ct⁴)` 随 `c` 增加，且对 `b` 的导数符号为 `a−ct⁴≥0`。取允许系数上限得到 TP5。最后 `q_4=1+6t²+t⁴` 的 `tq_4′/q_4≤2` 对 `0<t<1` 直接等价于 `t⁴≤1`；更低次数亦成立。不能仅从多项式大小比较直接推对数导数比较。

分母另有真正的对数导数比较。令 `M=Σ_{a∈N}σ_a`，则

\[
 \frac{D(t)}{q_d(t)}
 =\mathbb E_K\frac{\cosh(sM)}{\cosh(ds)}.
\]

因 `|M|≤d` 且 `r↦r tanh(sr)` 非减，每个被积项随 `s` 非增；所以 `r_D≤tq_d′/q_d`。由此可得 `δ′/δ≥(1−t²)(2−tq_d′/q_d)/t`，但该特定下界不总严格正。下一节给出全 `s>0` 的正下界，不需要二维临界温度比较或数值 `β_c`。

## TP4. 全正参数的 current 提升下界

有限图 `G` 的 current 权重为 `w_G(n)=Π_e J_e^{n_e}/n_e!`，空源和为 `Z_0(G)`。记 `[xy]={x}△{y}`，以及

\[
 W^G_{A,B}(E)=Z_0(G)^{-2}
   \sum_{\partial n_1=A,\partial n_2=B}w_G(n_1)w_G(n_2)1_E.
\]

不可实现源集取零和，避免归一化不存在的带源概率。有限 switching 的两个交叉通道给

\[
 \operatorname{Cov}_G(\sigma_x\sigma_y,\sigma_a\sigma_b)
 =W^G_{[xa],[yb]}(a\nleftrightarrow b)
  +W^G_{[xb],[ya]}(a\nleftrightarrow b).
 \tag{TP6}
\]

它来自总源 `[xy]△[ab]` 的两 current：在 `a↮b` 时源标签只能按两种交叉 pairing 分开；分别 switching，固定总 current 的着色计数相同。重复标签按对称差处理，连接自反；退化源亦成立。对有序 `x,y` 求和后两通道相等，因此

\[
 \operatorname{Cov}_G(U^2,\sigma_a\sigma_b)
 =2\sum_{x,y}z_xz_yW^G_{[xa],[yb]}(a\nleftrightarrow b).
\]

直接 Gibbs 求导给 `δ′(s)=Σ_{a∈N}Cov_{H_s}(U²,σ_vσ_a)`。固定不同 `a,b`，把 `K` 上源 `[xb],[ya]` 且 `a↮b` 的 currents 提升：只允许星边 `vb` 有 current，第一份取奇数，第二份取偶数，其余星边均为零。新源是 `[xv],[ya]`，且 `v↮a`。允许权重和为 `sinh(s)cosh(s)`。固定 `a` 的不同 `b` 事件互斥；对 `a,b` 求和每个无序 pair 计两次，故

\[
 \delta'(s)\ge2\sinh(s)\cosh(s)
   \left(\frac{Z_0(K)}{Z_0(H_s)}\right)^2A_2.
\]

物理 partition function 满足 `𝒵(G)=2^{|V(G)|}Z_0(G)`，积分新顶点给 `𝒵(H_s)=2𝒵(K)E_K cosh(sM)`，两个新增的因子 2 相消。因此 `Z_0(H_s)/Z_0(K)=cosh(s)^dD(t)`，得到

\[
 \boxed{\delta'(s)\ge\frac{2t(1-t^2)^{d-1}}{D(t)^2}A_2.}
 \tag{TP7}
\]

与 TP3 结合，对于 `d≥2`，

\[
 \delta'(s)\ge\frac{1-t^2}{t}
   \frac{2(1-t^2)^{d-2}}{q_d(t)q_{d-2}(t)}\delta(s).
 \tag{TP8}
\]

`d=2` 的直接公式 `δ=Ct²/(1+G_ab t²)` 使 TP7 取等号，核对全部系数。`A_2=0`、单点源、`d≤1` 都给 `δ=δ′=0`；`s=0` 有 `δ′(0)=0,δ″(0)=2A_2`，含 `1/t` 的式子按连续极限理解。

## TP5. 原临界处的统一双边常数

现在令 `t=tanh β_c∈(0,1)`，设

\[
 L_\beta=\frac{2(1-t^2)^5}{tq_6(t)q_4(t)}>0,
 \qquad U_\beta=\frac{4(1-t^2)}t<\infty.
\]

因为 `d≤6`、`q_d≤q_6`、`q_{d−2}≤q_4`，TP5、TP8 给

\[
 \boxed{L_\beta\delta(\beta_c)\le\delta'(\beta_c)
                      \le U_\beta\delta(\beta_c).}
 \tag{TP9}
\]

保留实际 `D,d` 时可使用 TP7 和 TP4–5 的较好常数；本稿不声称以上常数最优。

## TP6. 无限图是有限局部扰动，不能偷换 bulk 导数

对任意原格点诱导子图 `H` 和 `v∈H`，取 `K=H−v` 的自由有限体积极限，`z∈ℓ¹,z_v=0`。所有有限邻点 spin moments 都有极限；`|U|≤||z||₁`，所以 `F,D` 的系数通过绝对收敛加权和取极限。更直接，固定有限邻点和 `M`，局部扰动的极限分布满足

\[
 \langle f\rangle_{H_s}=
 \frac{\langle f\cosh(sM)\rangle_K}{\langle\cosh(sM)\rangle_K}
\]

对不含 `σ_v` 的有界 `f` 成立；对 `U²` 由 `ℓ¹` 截断得到。分母严格正，有限多项式比值可在 `s` 的紧区间内逐系数微分。因此 TP1–9 原样通过极限。这里定义并求导的是**有限一颗星的局部扰动**；没有把临界整体温度导数、无穷边和或无穷删除和互换。

只在有限图使用 TP6 的全局 current 非连接事件。无限图结论完全由最终协方差与有限多项式极限定义，不宣称存在可由局部收敛识别的无限带源 current 非连接概率。

## TP7. 实际逐删图和适应源

固定确定枚举 `v_1,v_2,…`（先有限盒径向，再盒内字典序即可），对实际 cut `S` 令 `A_i=S∩{v_1,…,v_{i−1}}`，`H_i=E−A_i`，候选点 `v_i` 的适应源为 `z_i=w1_{H_i−v_i}`。定义其响应 `δ_i` 和热导数 `τ_i`，二者只依赖此前占据历史，而不依赖未来 cut。

若 `v_i∈S`，精确一步 full variance 差是

\[
 V_{H_i}(w)-V_{H_i-v_i}(w)
 =\delta_i+2w_{v_i}\sum_{y\in H_i-v_i}w_yG_{H_i}(v_i,y)+w_{v_i}^2.
 \tag{TP10}
\]

若不删则增量为零。所有项非负。对于无限枚举，已建立的 ORM14–15 对所有诱导域一致的临界域截断误差识别真正终域 `E−S`：任何固定盒内最终已稳定，盒外误差一致趋零。因此 TP10 可以单调求和，无需微分交换。令

\[
 B(S;w)=\sum_i1_{v_i\in S}\delta_i,\qquad
 \Theta(S;w)=\sum_i1_{v_i\in S}\tau_i,
\]

则 `L_βB≤Θ≤U_βB≤U_βV_w`。

实际 RI 的 `p_u=1−e^{−u/γ}` 给 endpoint 项期望至多

\[
 \sum_v p_u[2w_v(G_Ew)_v-w_v^2]\le2p_uV_w,
\]

只用原图两点 GKS 上界和单点 marginal，完全不需要独立性。对于用户指定的静态最终源响应

\[
 d_E(S;w)=G_E(w1_{E-S},w1_{E-S})-G_{E-S}(w1_{E-S},w1_{E-S}),
\]

原始 source endpoint 删除费用也至多 `2p_uV_w`。因而

\[
 \boxed{\mathbb E d_E(O^u;w)\ge
       U_\beta^{-1}\mathbb E\Theta(O^u;w)-2p_uV_w.}
 \tag{TP11}
\]

反向还有 `E d≤L_β^{-1}EΘ+2p_uV_w`，因为 full loss 与 `B` 只差 TP10 的非负 endpoint 项，而静态响应不大于 full loss。此夹逼是实际图上的定量等价，不是正宏观预算的证明。

## TP8. RI 的 occupied 邻点插入：完整概率证明

固定 `a∼v`。引用 Sznitman 的普通 RI 构造接口：`W_{\{a\}}^*` 上轨迹取唯一首次入 `a` 为时刻 0 的代表；归一化 `Q_a` 下，过去是从 `a` 出发条件不再回 `a` 的半轨迹，未来独立且为普通简单随机游走。固定 level `u`，命中 `a` 的 Poisson 原子数有限；给定数量及互异的有序 labels，它们的路径为独立归一化 `Q_a`。其补集 Poisson 限制独立。我们不重证该构造定理，不借用其 percolation 结论。

令 `E` 是只依赖 `v` 之外 occupation 的任意事件，令 `A=E∩{a∈O^u}`。在 `A` 的每个完整配置中，选 label 最小的 hit-a 原子。保持它的过去、label 和所有其他原子不变；在未来最前插入固定闭步 `a,v,a`，然后继续原未来。记此映射为 `T`。

此映射保留首次入 `a` 的代表截面、hit-a 原子数及 labels、最低 label 选中身份、`v` 以外的完整 occupation。源域允许原本已经访问 `v`；这不影响固定删除前两步的唯一逆映射。`T(A)⊂E∩{a occupied,v occupied}`。

在固定 count、有序 labels、其他路径及选中路径过去的截面上，选中未来服从普通 `P_a`。由两步 Markov 因子，对任意可测未来集合 `B`，

\[
 P_a(\{(a,v,a)\hbox{ followed by a path in }B\})=6^{-2}P_a(B).
\]

先对 cylinder sets 使用此式，再由单调类扩展到所有路径可测集合；将其对过去、其他原子、labels、count 和独立外部 Poisson 配置积分，得到 `P(T(A))=P(A)/36`。外部 Poisson 部分即使原子无限，仍是独立随机元素；所修改的 hit-a 部分始终有限，Fubini 不需要枚举外部原子。注意这是**像集合的测度**乘 `1/36`；推前测度在像上的密度反而乘 `36`，不能倒写方向。

因此

\[
 \mathbb P(E,a\in O^u,v\in O^u)\ge\frac1{36}\mathbb P(E,a\in O^u).
 \tag{TP12}
\]

格点 occupation 空间是可数乘积标准 Borel 空间；对所有 outside-v 事件的积分不等式给出正规条件概率版本

\[
 \boxed{\mathbb P(v\in O^u\mid\mathcal F_{\ne v})
       \ge\frac1{36}1_{\{\exists a\sim v:a\in O^u\}}\quad a.s.}
 \tag{TP13}
\]

对六个邻点逐一应用 TP12，再在 outside 信息中选字典序首个 occupied 邻点即可。`u=0` 的 occupied 条件事件为零，此式仍成立。若六邻点均 vacant，则任何最近邻双无限轨迹都不能访问 `v`，条件概率反而为零。故 TP13 不提供无条件统一插入下界。

此证明只保持 outside occupation；边遍历、局部时间、轨迹时序等更强条件不保持。任务跳链每步仍为 `1/6`；`g=G_discrete/6`、`cap_g=6 cap_discrete`、Poisson 强度乘 6 仅改变 label level，不改变两步路径代价。

## TP9. 有 anchor 的有限 pattern

更一般，`P` 是非空有限顶点集，`a∉P`，且 `{a}∪P` 的最近邻诱导图连通。固定该集合上的 spanning tree，从 `a` 作 depth-first 闭遍历，每条树边走两次，共 `2|P|` 步。用同样固定前缀映射修改最低 label 的 hit-a 原子。它访问全部 `P`，只新增已 occupied 的 outside 点 `a`；固定删去 `2|P|` 步仍是唯一逆，故

\[
 \mathbb P(P\subset O^u\mid\mathcal F_{P^c})
 \ge6^{-2|P|}1_{\{a\in O^u\}}\quad a.s.
 \tag{TP14}
\]

不要求原 `P` 全 vacant；原来部分或全部 occupied 均可。常数随 `|P|` 指数衰减，不能把它免费推广成宏观形状事件。

## TP10. 一个真正已支付的原 RI 局部响应下界

这一步直接用用户固定最终源，且不需要条件插入定理。设 `e=e_1`，`a=v+e,b=v−e`。在任意 cut `S` 中，若 `v∈S,a,b∉S`，逐删到 `v` 时 `a,b` 都保留。在 `K=H−v` 中 `a` 的度数至多 5。给定其他自旋，

\[
 |\mathbb E(\sigma_a\mid\sigma_{K-a})|
 =|\tanh(\beta\sum_{y\sim a,\ y\in K}\sigma_y)|\le\tanh(5\beta).
\]

因此 `0≤G_K(a,b)≤tanh(5β)`。对于固定最终源 `z=w1_{E−S}`，有序 `U²` 中的 `(a,b),(b,a)` 两项，加上其余协方差的 GKS 非负性，给

\[
 \operatorname{Cov}_K(U^2,\sigma_a\sigma_b)
 \ge2w_aw_b[1-G_K(a,b)^2]
 \ge2\operatorname{sech}^2(5\beta)w_aw_b.
 \tag{TP15}
\]

由 TP1，`F≥t²C_ab,D≤q_6`，故本次删除响应至少为
`C_β w_aw_b`，其中

\[
 C_\beta=\frac{2t^2\operatorname{sech}^2(5\beta)}{q_6(t)}>0.
\]

全程使用同一个最终源，逐删协方差精确望远镜。有限 cut 先成立；任意可数 cut 由 ORM 一致域极限及非负单调和得到

\[
 d_E(S;w)\ge C_\beta\sum_{v\in S}
 1_{v+e,v-e\notin S}\,w_{v+e}w_{v-e}.
 \tag{TP16}
\]

对普通 RI，设

\[
 c_2=\operatorname{cap}_g\{-e,e\},\qquad
 \Delta=\operatorname{cap}_g\{-e,0,e\}-c_2>0.
\]

严格正性可从 Green 矩阵 Schur 补看出：若 `h=g(e),k=g(2e)`，则

\[
 c_2=\frac2{\gamma+k},\qquad
 \Delta=\frac{(1-2h/(\gamma+k))^2}
                  {\gamma-2h^2/(\gamma+k)}.
 \tag{TP17}
\]

分母是杀死在 `{−e,e}` 的 `0` 点 Green 值，严格正；分子中的 `1−2h/(γ+k)` 是从 `0` 永远避开这两个点的概率，严格正。后者因为从 `0` 可沿避开两点的有限路径走到足够远处，再利用三维暂态性及有限集 hitting 概率远处趋零，以正概率不再命中。这里只调用普通格点随机游走的有限集 Green/last-exit 接口。没有用数值 Green 常数。

原避免律给出精确概率

\[
 \mathbb P(v\in O^u,v\pm e\notin O^u)
 =e^{-uc_2}(1-e^{-u\Delta}).
 \tag{TP18}
\]

而完整 Gaussian 对全部实数 `R≥1` 有
`w_R(v+e)w_R(v−e)=e^{−1/R²}w_R(v)²`。Tonelli 应用于 TP16，得到**已支付**下界

\[
 \boxed{\mathbb E d_E(O^u;w_R)\ge
 C_\beta e^{-1/R^2}\|w_R\|_2^2e^{-uc_2}(1-e^{-u\Delta}).}
 \tag{TP19}
\]

令 `u=α/R`、固定 `α>0`，因 `1−e^{−x}≥xe^{−x}`，进一步

\[
 \boxed{\mathbb E d_E(O^{\alpha/R};w_R)\ge
 C_\beta\alpha\Delta e^{-1-\alpha(c_2+\Delta)}
 \frac{\|w_R\|_2^2}{R}.}
 \tag{TP20}
\]

Gaussian Riemann sums 给 `||w_R||₂²/R³→π^{3/2}`：一维递减函数 `f(x)=e^{−x²}` 的上下矩形和给 `|R^{-1}Σ_{n∈Z}f(n/R)−√π|≤1/R`，三维和为一维和的立方，对全实数 `R→∞` 成立。所以绝对下界为正的 `order R²`。然而写 `v_R=V_R/||w_R||₂²` 后，其归一化只为常数乘 `1/(Rv_R)`，且 `v_R≥1` 已足以说明此保证趋零。无需为这个边界额外调用 `χ_{β_c}=∞`。它支付局部 pair；远距/宏观正响应仍未支付。

## TP11. 适应热权重中另一个已支付概率因子

令 `\mathcal F_i` 是 `v_i` 以前的 occupation 历史，`B_i={A_i∩N(v_i)≠∅}`。TP13 对更细 outside-v 信息成立，tower property 给 `P(v_i∈O^u|\mathcal F_i)≥1_{B_i}/36`。`τ_i` 是非负 `\mathcal F_i` 可测量，于是

\[
 \mathbb E[1_{v_i\in O^u}\tau_i]\ge\frac1{36}\mathbb E[1_{B_i}\tau_i].
 \tag{TP21}
\]

有限和或 Tonelli 后皆成立。这是真实 RI、实际逐删图与实际适应源上的不等式，没有从 marginal 或 association 冒充条件插入。它支付 `1/36` 概率成本；仍需证明右侧总热权重与 `V_R` 同阶。由于响应不随背景删除单调，不能把 `τ_i` 直接替换成未删原图热导数。

## TP12. 完全明确的有限体积联合历史证书

在 `Λ=J_N` 中确定排列 `v_1,…,v_m`，前驱集合 `P_i={v_1,…,v_{i−1}}`。对 `A⊂P_i` 令 `B=P_i−A`。真实普通 RI 的历史概率和占据 joint 概率由有限 inclusion-exclusion 精确给出

\[
 \rho_i(A;u)=\sum_{T\subset A}(-1)^{|T|}
                 e^{-u\operatorname{cap}_g(B\cup T)},
\]
\[
 \pi_i(A;u)=\sum_{T\subset A}(-1)^{|T|}
 [e^{-u\operatorname{cap}_g(B\cup T)}
 -e^{-u\operatorname{cap}_g(B\cup T\cup\{v_i\})}].
 \tag{TP22}
\]

它们分别是 `P(O∩P_i=A)` 和 `P(O∩P_i=A,v_i∈O)`，非负；不可删去单个交替 summand 来作下界。`cap_g(∅)=0`。

令 `τ_{Λ,A,v_i}` 为真实有限图 `Λ−A`、适应源 `w1_{Λ−(A∪{v_i})}` 的星热导数，定义

\[
 T_\Lambda=\sum_i\sum_{A\subset P_i}\pi_i(A;u)\tau_{\Lambda,A,v_i},
\]
\[
 F_\Lambda=\sum_i\sum_{A\subset P_i:\ A\cap N(v_i)\ne\varnothing}
                  \rho_i(A;u)\tau_{\Lambda,A,v_i}.
\]

零概率历史无条件化问题；空 source/度数 ≤1 给零。上述全部是有限 Ising partition/covariance 与有限集容量，保留 `β=β_c` 符号。TP21 给 `T_Λ≥F_Λ/36`；实际 full loss 的期望至少为 `T_Λ/U_β`。

## TP13. 原无限域转移的全部误差

引用已发布并先前完整接收的 ORM14–15。对非负 `w∈ℓ¹`，设 `S_w=||w||₁`、`t_N(w)=Σ_{x∉J_N}w_x`，以及原完整盒的 plus magnetization `m_N(x)=⟨σ_x⟩^+_{J_N,β_c}`。则对所有诱导域 `D` 一致，

\[
 0\le V_w(D)-V_w(D\cap J_N)\le E_N(w),
 \quad E_N(w)=2S_wt_N(w)+4S_w\sum_{x\in J_N}w_xm_N(x)\to0.
 \tag{TP23}
\]

该接口的输入是 ADS 临界自发磁化为零及单调耦合，不带任何速率。初始与终域 variance 误差都属于 `[0,E_N]`，故两个 full losses 的差的绝对值至多 **`E_N`**。再付原源 endpoint 期望费用，得到

\[
 \boxed{\mathbb E d_E(O^u;w)\ge
 \frac{T_\Lambda}{U_\beta}-E_N(w)-2p_uV_w
 \ge\frac{F_\Lambda}{36U_\beta}-E_N(w)-2p_uV_w.}
 \tag{TP24}
\]

所以，对任何指定 `ε>0`，下列完全有限的检查足以证明 `E d_E/V_w≥ε`：

\[
 \boxed{\frac{T_\Lambda}{U_\beta}\ge
 (\varepsilon+2p_u)V_\Lambda(w1_\Lambda)
 +(1+\varepsilon+2p_u)E_N(w).}
 \tag{TP25}
\]

也可将左边改成 `F_Λ/(36U_β)`。证明只用 `V_w≤V_Λ+E_N` 代入 TP24。`E_N` 的 Gaussian tail 可直接界定，有限 plus magnetization 可由有限 partition function 定义。这是以原 `β_c` 和有限 Green 值为参数的严格有限体积准则；本稿没有提供它们的数值认证区间或运行数值验证，也不声称计算容易，更没有实际验证出对全部大 `R` 统一成立的 `ε`。固定 `R` 的误差趋零不能替代 `R→∞` 时明确的 `N(R)` 与费用支付。

## TP14. 精确未解决范围

1. TP19–20 是无额外假设的原模型正绝对响应下界，局部规模仅为 `R²`；它不支付 `V_R` 规模。
2. TP21 和 TP25 的实际远距热权重尚无统一正归一化下界。没有用 pristine 图替换更新图，没有用随机图响应背景单调性，没有用 iid 或 Jensen 替换真实 RI。
3. 临界整体 thermal derivative、`R` 与 `N` 极限、无限 current 全局事件均未被非法交换。只有有限局部扰动的显式多项式导数通过极限。
4. 有 anchor 的 pattern 成本 `6^{-2|P|}` 全额保留，不能无费用转成宏观保护事件。没有声称普通 RI 每点都存在正条件插入率。
5. 原宏观容量支付、本征非 Gaussian/非 Wick 比例、唯一幂律或振幅、完整 OS/SCT 均仍 open。本批可以提供严格新接口和局部已付预算，不能被登记为原终目标完成。

## TP15. 来源与实际阅读归属

本稿主要证明是上述三名形成者的解析推导。子作者的 `post45-star-thermal-certificate-child.md` 全 703 LF 已由本文作者在 2026-10-13 01:59:33 UTC 完成实际全文接收；其附带有限浮点探索未参与任何正式结论。子作者的 `post45-ri-neighbor-insertion-child.md` 全 372 LF 已由本文作者于 2026-10-13 02:08:13 UTC 完成实际全文接收。子作者没有浏览本批外部论文，不把本文作者的浏览归属给他。

Sznitman, *Vacant set of random interlacements and percolation*, Annals 171 (2010), 2039–2087，primary PDF：<https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p13-p.pdf>。本文作者实际完整返回阅读范围为提取行 0–432、446–612、645–865、1165–1291；采用 (1.5)–(1.8) Green/容量接口、(1.14)–(1.15) 首入截面、(1.23)–(1.25) `Q_K` 构造与 (1.42)、Proposition 1.3 (1.45)–(1.49) Poisson 限制接口。构造定理全部证明未读完，保留命名接口，不声称重新证明。root 的实际阅读范围单独记入其 formation note，不能算作本文作者此前阅读。本文作者已于 2026-10-13 02:09:23 UTC 实际完整接收 `post45-root-ri-fixed-prefix-formation.md` 全 75 LF，并重构 RI-FP1–7；这是 coformation reception，0 独审票。

ORM14–15 来源为已发布原单位 `work/obstacle-response-measure.md`，22312 B / 255 LF，SHA256 `a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137`，本文作者先前完整实际读过；本轮再次实际定位阅读其原公式行。ADS 输入仅作为该已明确命名接口，不扩大阅读到未读证明。

B45 正式 review 与 handoff 的另份作者接受记录保持原样。B46 冻结稿 TP0–TP15、TP1–TP25 及全部未编号正文获 `/root/batch45_review_recovery` 唯一完整独立 scoped PASS，0 数学 R1。root 已于 2026-10-13 02:23:42 UTC 完整接收审票274行、02:24:18 UTC 完整接收 handoff452行；主要作者分别于02:28:39、02:29:06完整接收，并于02:31:50完成独立的作者接受记录。root 于02:32:21完整接收作者记录72行。这里只改变采用版本状态，所有冻结原文与完整审票不改。形成、接收和纯文档均不增加独审票；宏观正预算与原始非高斯共形目标仍 OPEN。
