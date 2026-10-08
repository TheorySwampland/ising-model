# Peer Ising 3.3.1 P24：查询时限与实际终态预算的只读接入

## 1. 固定来源和阅读范围

本次接入固定于提交 `fbfd8407420b319049dca8f346adb6244d1c6339`，父提交 `60be50e24f1e89a5ff4b94bcda71bd9b5473e02c`，真 tree `32a5db89ba7aff65cc780f9dee402ee1b57c8ecd`。提交 API 返回 38 个变更文件（34 新增、4 修改），全部位于 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/`；取得的递归 tree 共 5057 项，`truncated=false`。

全文读取并按 tree 绑定的七个文本：HR component-clock 主稿 271 LF、QH query-horizon 主稿 223 LF、FB terminal-fragment 主稿 310 LF、HR/FB review 256 LF、QH review 117 LF、P24 frontier 131 LF、P24 output 130 LF。当前 ENTRY 只读该固定提交返回的完整变更 hunk，未读其余正文。所有文件的来源 URL、blob、字节数、逐文件读取范围见 `manifest.json`。

比较 TC 时另用实际发布 pin `ec07a6891cf5df29513a72388be60b37542496bc`，主稿 blob `d28f46e81cadd418704b3916a46686a911a38602`，新读 1–110、526–562 及全文标题；没有重新全文审 TC 或其 review。TC 的该来源不回填为 P24 的先前输入，P24 也不作为已经冻结 TC 的证明输入。

没有新读 P24 的 checker 源码/数值 JSON，没有导入或执行程序；其描述只是在 peer 完整 review 与 output 中读到。没有此次重新全文审查 SP/RG/FI/EP/ME/SE/KS/EJ/ES/SH/CT/XC 等祖先。其余变更文件仅有路径/blob 元数据，不能计为阅读全文。

## 2. 实质判断

P24 付出两类有用的实际模型估计：原 NS 普通律下完整查询数在原 Gaussian susceptibility 尺度上的定量上尾，以及同一原记录实际终态残图上的平均相关与谱预算。它还把响应加权所选查询的前缀时限控制到同一 susceptibility 尺度。

这些估计没有把响应加权法则与普通记录下的固定源测试边缘合并。原始剩余接口仍是：在原实际终态 `(D_beta,H_beta)` 下证明正平均捕获，或把晚期 source-inserted response 的原平均支付到 `E_mu(ell_beta+q_beta)`。P24 的完整 proof 和 review 均明确保留这个缺口，O1–O5 没有关闭。

## 3. 统一符号和三种法则

临界三维部分使用所有充分大的实尺度 `L>=L0`，原全 Gaussian 源 `w_L(x)=exp(-|x|²/(2L²))`，原协方差 `G`，`F_L=G w_L`，`Theta_L=F_L(0)`，`V_L=w_L^T G w_L`，`delta_L=-kappa_4(M_w)/(2V_L²)`。没有引入已知幂指数，也没有把一般结果限于 SQ。

* `mu_L`：原有序 physical pair 以 `w(a)w(b)G(a,b)/V` 取样，再抽一条该源 current 加独立 vacuum；NS 按原固定规则每次查询一条边并同时揭示两色 parity。`tau` 是其完整普通停止查询数。物理重复标签保留，产生空 ordinary trace。
* `N_L`：同色四标记 changed-current 有限测度，归一化 `V_L^(-2)`，源 `(a triangle b triangle x triangle y, empty)`，却按原 nominal `(a triangle b, empty)` 规则运行到 first kill。两种非碰撞交叉配对扇区之并为 `B`，质量 `2(1-delta_L)`。碰撞致死扇区质量恰为 `l_L=E_mu ell_beta<=delta_L`，总致死质量 `m_L=2-2delta_L+l_L`。
* `mu_hat_1,L(d beta,k)=L_1,k(beta) mu_L(d beta)/(V_L m_L)`：当 `m_L>0` 时的原响应加权 selected-query 概率。它定义在完整原记录和一个被选查询上，但 first-kill 推前只能直接使用被选查询揭示前可预测的函数。

普通 `tau`、changed 致死长度 `kappa`、响应加权所选前缀 `j=k+1` 不是同一个随机量/测度组合。

## 4. HR：显式颜色运输与 Gaussian 查询时钟

HR 采用已发表 peer 3.3.5 ES 的同色扇区分解，并采用旧 P21 accepted decorated packing。它在指定非碰撞扇区整体翻转第二个完整分量内两色整数记录，再规范到两块 sourced-first decorated components；权重保持且边界 current 为零。从这些记录合并 sourced colours、使用原 nominal roots，可以确定重建 killed prefix。

该参照是接受后的两分量联合次概率 `nu_2`，不是两个独立原分量，也不是两次 ordinary NS 的联合律。它的单块边缘仍是旧精确式

`nu_2^(1)(d eta)=[V_(G\C)(w)/V] Q_aug(d eta)`。

各块另行合法 single-pair replay 的边缘满足

`d mu_bar/d mu=(1-d_beta)/(1-delta)`，`d_beta=ell_beta+E_xi H_(H_beta,w)(T_beta,xi)/V`，`0<=d_beta<=1`，`E_mu d_beta=delta`，故 `TV(mu_bar,mu)<=delta`。这里只带来 capture 上界 `E_mu_bar q<=delta/[p(1-delta)]`。HR 的单边重复标签例说明两条 legal replay 都可空，而 nominal killed prefix 非空；连 killed queried-edge set 包含于两条 replay query sets 的并都不成立。

对确定非负顶点权重 `h`，令 `Q_h=sum_{r<kappa} h(z_r)`，`z_r` 为查询发起点。每个 origin 在两个完整分量内，每顶点最多发起最大度数 `Delta_*` 次不同边查询。旧一访/二访恒等式和真实 accepted marginal 给

`int_B Q_h dN <= (4 Delta_*/V) sum_z h(z)F(z)²`，

`int_B Q_h² dN <= (16 Delta_*²/V) sum_(z,y) h(z)h(y)G(z,y)F(z)F(y)`。

三维取 `h=w_L` 后，非碰撞未归一子测度上的一、二阶时钟矩分别至多 `24 Theta_L`、`576 Theta_L²`。通过可预测 first-kill cancellation，原响应满足

`E_mu sum_(k<tau) (L_1,k/V) 1{T_(L,k+1)>s Theta_L} <= l_L+min(24/s,576/s²)`，

其中 `T_(L,k+1)=sum_(r<=k)w_L(z_r)`，包含下次 query 的已知 origin，未使用该次 parity 答案。碰撞部分只付其质量来界事件概率，不声称其时钟矩受控。

## 5. QH：susceptibility 尺度的原始 raw query horizon

QH 以本 unit 3.3.3 既有 CT（complete-component containment，非本次 TC）的全实尺度包络和 escape 为输入。具体旧界为 `Q_aug(C not subset Q_(ML))<=C/M` 及 `G(z)<=C Theta_L/[L²(1+|z|_infty)]`（`|z|_infty>=L`）；一访为 `Q_aug(z in C)=F_L(z)²/V_L`。

新增卷积/壳层论证给

`F_L(z)<=C Theta_L L/(L+|z|_infty)`，

`sum_(z in Q_(ML)) F_L(z)²<=C M L³ Theta_L²`，

`E_Q_aug |C intersect Q_(ML)|<=C M Theta_L`。

近区用 susceptibility 和而非格点体积，避免 `L³/Theta_L` 损失。后一个是局部 first moment，不证明整个 complete component 有有限平均体积。

逃逸代价 `C/M` 与局部 count 的 Markov 代价 `CM/s`，取 `M=sqrt(s)` 后产生以下严格分开的结论：

| 法则与随机量 | 已证界 | 必要边界 |
|---|---|---|
| 非碰撞 changed measure，完整致死查询数 `kappa` | `N_L(B; kappa>s Theta_L)<=min(2,C s^(-1/2))`；`int_B(kappa/Theta_L)^q dN<=2+qC/(1/2-q)` | 仅 `0<q<1/2`；未给碰撞部分正阶矩。 |
| 原响应加权 selected prefix `j=k+1` | `E_mu sum (L_1,k/V)1{j>s Theta_L}<=l_L+C s^(-1/2)`；概率版除以 `m_L` | 任意假设 `delta_L->0` 实尺度序列上，`j/Theta_L` 紧；不控制该加权律下的完整 `tau`。 |
| 普通未加权原律，完整停止 `tau` | `mu_L(tau>s Theta_L)<=min(1,C s^(-1/2))`；`E_mu(tau/Theta_L)^q<=1+qC/(1/2-q)` | 全实 `L>=L0`、无小 deficit 假设、无 SQ；仅 `q<1/2`，没有有限均值或 `q=1/2` 端点。 |

普通完整停止定理的证明单独使用产生原记录的同一个 complete component，路径上至多 `6|C intersect Q_(ML)|` 个局部 origins。它不借 changed-current law，也不能以未控制的 response density 重新加权后继续使用。

## 6. FB：同一真实终态残图的单预算

有限版先假设连通自由零场图、无初始孤立点、统一有限正耦合 J、非零非负源 w。令 `t=tanh J`、`p=t²`。临界版在每个固定 summable Gaussian 源的已完成有限 NS record 上直接使用实际终态图 `H=G\F_beta` 和实际 active pool `D_beta`，不借 outer-box 人工边界。

对每个完整终态分量 C，定义

`nu_C=sum_(x in C) w_x F_G(x)=V rho_G(C)`，`v_C=V_H(w 1_C)`，`L_C=nu_C-v_C>=0`。

各终态分量不重叠，故 `sum_C L_C=V ell_beta`。非孤立分量定义

`h_C(x)=max_(z in D∩C) G_H(x,z)`，

`eta_C=[sum_(x in C) w_x F_C(x) h_C(x)²]/v_C`，`alpha_C=eta_C²`。

空 active 或零源方差按零处理；孤立终态点则另以已付的直接观察/padding 取 `alpha_C=1`，并非空 active 中有 anchor。每 x 选达到最大值的真实 anchor `z_x`，试探 `a_C(z)=sum_(z_x=z) w_x h_C(x)` 的方差不超过 `v_C`，目标交叉协方差至少 `v_C eta_C`，因此锥投影比至少 `v_C eta_C²`。即使 C 无限，实际 D 有限且源可和，试探仍有限支撑；不调用无限维 optimizer 或有限无限分量谱范数。

原 SP 的一个预算由此给

`delta >= E_mu sum_C[L_C+p alpha_C v_C]/V`。                         (FB7)

若记录可测 `0<=b_C<=1` 且 `v_C<=b_C nu_C`，同一个账户进一步给

`E_mu sum_selected [1-(1-p alpha_C)b_C] rho_G(C)<=delta`。           (FB9)

这里同时支付普通协方差损失与剩余可达方差，不能把它读作两份独立 deficit 预算再相加。

### 原固定测试边缘的平均相关预算

令 `h_tilde=h_C` 于非孤立分量，孤立点按已付项取1。记

`A_beta=sum_x rho_G(x) h_tilde_beta(x)²`，

`B_beta=(1/V)sum_x w_x F_H(x) h_tilde_beta(x)²`。

删除单调性给 `0<=A-B<=ell`、`0<=B<=1-ell`；对残图分量与两项分别用 Cauchy–Schwarz，得到

`delta >= p E_mu A_beta²`，`E_mu A_beta<=sqrt(delta/p)`。            (FB9c)

这正是可供平均源预算路线使用的新增必要条件。`rho_G=wF_G/V` 是记录抽取后的固定测试 marginal，不是生成记录的 physical-root 位置分布，也不是 response-weighted target law。此式不提供 `E A` 的正下界。

### 真实残图谱与所有终态碎片

对有限分量，真实 covariance 范数 `lambda_C=||G_H|_(C×C)||` 给 `b_C=min(1,lambda_C/Theta_L)`。无限残分量只用合法 `b=1`，故

`E_mu[sum_(C finite) {1-(1-p alpha_C)min(1,lambda_C/Theta_L)}rho_G(C) + p alpha_(C_infty)rho_G(C_infty)]<=delta_L`。 (FB13)

于是 `lambda_C<=(1-epsilon)Theta_L` 的有限终态碎片总固定测试质量均值至多 `delta_L/epsilon`。旧 IR/等周输入还给 `lambda_C<=C|C|^(2/3)<=C_boundary |boundary_E C|`，因此边界至多 A 的所有终态有限碎片测试质量均值至多 `delta_L+C_boundary A/Theta_L`。没有证明有限碎片总质量正；测试质量仍可能主要处于无限残分量。

该预算也适用于两两不交、各自为完整终态分量并的有限集合族，包括 splitting tree 的不交停止线；不能累计所有嵌套节点。

## 7. 首次分离精确记账后仍剩什么

对普通原 covariance，所有 bridge 的 first-separation cross charge 确切满足

`sum_bridge 2 sum_(x in U_k,y in W_k) w_x w_y G_G(x,y) = V-sum_terminal V_G(w 1_C) <= V ell`。 (FB21)

每对首次分离只计一次，对角从不分离。这没有源归一化分母。

源响应也只在首次分离 query s 灭绝，但精确式是

`sum_(k<tau)d_j,k^(xy) = 1_{s<infinity} g_(H_s)(S_j,s triangle x triangle y)/g_(H_s)(S_j,s)`。 (FB23)

源对加权总和为 FB24。其桥两侧因子带源插入比和 `t^(1-2r_j)`，不能用 FB21 的普通 G 权重取代。目标在晚期小碎片中并不保证任何原 physical mark 在该碎片里，所以不能重用 FI 初始 singleton 的特殊源归一化抵消。

因此 P24 解决 pair 重复计数以及部分查询范围控制，未解决剩余源分母放大。QH 的 raw-query tightness 没有提供 response density 的可积性；FB 的普通原 marginal 上界也不是响应加权末态预算。

## 8. 与本次 TC 的实际定理关系

TC 正化的是有限图的真三流表达式

`F(J)=Zcal_0(G)^3 [D(u;P)-C_uw D(w;P)]`，

进而得到全 Taylor 系数及所有 parity Bernstein corners 非负。原 spin Harnack 不等式是更早已有输入。TC28 明确仍只给规范化两流连接概率的 `C_xy²` 运输系数。

FB 的 `alpha=eta²` 来自合法投影比的协方差平方，并不是有限 corner 符号尚未控制造成。TC 的更强系数正性没有移除该平方，也没有给平均 retained correlation 的宏观正值。FB24 的分母是任意可行 residual source 的 `g_H(S)=Z_S/Z_0`；TC 去除的是其自身 slack 的 vacuum 分母。不能把两种代数正性互换成 `1/Z_S` 的统一预算。

一个仅用于说明点态边界的初等有限例：等耦合 free path 长度 m 的端点 x,y 满足 `G_xy=t^m`；取 `S={x,y}`，则 `g(S triangle x triangle y)/g(S)=t^(-m)`，它相对 `G_xy` 的比为 `t^(-2m)`。这说明任意 residual source 比不能被一个只依固定耦合、与路径长度无关的常数乘普通二点函数逐点控制。它不反驳临界三维原测度下尚待证明的平均比较，因为原 source 权重在积分中可能有额外抵消；也不是新的原题反例。

可推进的具体接口是把 P24 的受控查询范围、TC 的非负事件分解和 FB 的原单预算放在同一真实历史上研究，而不是直接相乘三个在不同源权下成立的结论。当前尚没有这样的平均支付定理。

## 9. 审稿与 P24-I

完整 HR/FB review 为同一非作者 `p24_peer` 所作的一份审稿；后续 QH review 也出自此人，不能合计成两名独立审稿人。HR v1 的一次索引措辞修正已经进入 v2：致死 query 索引是 `kappa-1`，可行前缀在该次揭示之前，恰有 `kappa-1` 次已完成揭示；没有公式变更。当前 HR v2 与 FB v2 的实际 blob 和 review 绑定一致。QH 另稿完整审阅通过，数学修改为零。

frontier 中的新 P24-I 已全文读取，review 也明确审查：在同一 SQ、同一响应加权 selected-query law 下，将旧 SH 的早期排除、旧 ES 的放大比下逃逸与 HR 的 Gaussian clock 尾界作普通 union bound。小 deficit 子列上可得到固定正比例的“离开 o(L) 早期、响应比趋大、Gaussian 查询量至多固定倍 Theta_L”交事件。它仍是响应加权概率，不能转换成 FB 的普通终态测试质量。P24-I 不依赖后来 QH 的 raw-query 新界；不能将冻结前后的范围混写。

本次没有复跑 finite checker，也没有把审稿中描述的有限有理数诊断当作新验证。主稿的全实尺度、固定源 passage、无限残分量及所有渐近结论仍由相应解析证明和其已披露祖先承担。

## 10. 下一批接续可用短记

在固定提交 `fbfd8407420b319049dca8f346adb6244d1c6339` 只读接入 peer Ising 3.3.1 P24 三篇主稿、两份完整审稿、frontier 与 output 全文。QH 在原全 Gaussian、全实尺度下给普通 NS 完整查询数 `tau/Theta_L` 的 `Cs^(-1/2)` 上尾及 `q<1/2` 矩，无小 deficit 假设；响应加权律只给选定前缀 `j/Theta_L` 的相应尾，不能替代该律下完整 tau。FB 在同一实际 terminal `(H_beta,D_beta)` 上给一个全终态分量/谱/可达性预算，特别有 `delta>=p E_mu((sum_x rho_G(x) h_tilde_beta(x)^2)^2)`，其中 rho_G 为固定原测试边缘，孤立点按已付 padding 单独处理。首次分离消除 pair 重计，但源响应仍带 `g_H(S triangle xy)/g_H(S)`；该源分母的原均值支付和正实际捕获仍未获得。TC 的三流 vacuum-slack 正性不取消 FB 的平方，也不界任意 inverse source partition。P24 作为下一批来源接入，不回填为已冻结 TC 输入，所有旧 ES/CT/XC/P21/FI/SP/RG 等归属保留。

## 11. 主文件 pins

| 路径（相对 peer 3.3.1） | Blob |
|---|---|
| `work/ns-extinction-component-clock.md` | `5d28d74fb425c7f056fcde63767651c15899e00b` |
| `work/ns-extinction-query-horizon.md` | `8f7e27a10a849f86b5114e1ab324b4561f67bd7d` |
| `work/ns-terminal-fragment-budget.md` | `da92054148c9065e5cd74b0fa9d2248794f2ebdc` |
| `work/review-p24-clock-fragment.md` | `4774908219d699cf7b16eb684f6a5a65443149b8` |
| `work/review-p24-query-horizon.md` | `8c6ffae6179e2ce3ee6a2b0d47e3d5010641e578` |
| `work/continuation-frontier-p24-2026-10-08.md` | `e82be4febf172bfbde9c7933dc6c4dbcf594613a` |
| `output/ns-clock-fragment-continuation-2026-10-08.md` | `c27007321d28ffd31329ee22fde9f7d43e4185e0` |

只写此次 scratch 接入目录，没有修改任何 unit 或远端。
