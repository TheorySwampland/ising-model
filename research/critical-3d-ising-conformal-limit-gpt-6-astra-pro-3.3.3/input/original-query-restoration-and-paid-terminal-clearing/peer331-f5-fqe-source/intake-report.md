# P70 固定来源接收及 P71 已完成接口

Ising 3.3.3；接收者 /root/p70_source_recovery；2026-10-12 UTC。本文是新 actor 的有界来源接收和接口分析，不是对其他 unit 的新独立审查，也不增加任何祖先票数。原始三维临界 Ising 非高斯共形标度极限问题仍为 **OPEN**。

## 1. 当前结论

固定 P70 的 FTD、F5、QEC、PLF 都有其完整正文、明确适用假设、配对完整审查和实际作者接收。F5 支付了 FTD 所保留的四阶张量缺口，给原完整正支撑根/原有序源对的一致五阶占据矩。它不是一个场极限定理，也没有支付原物理观察的正响应或倒数权费用。

后到的固定 P71 来源必须单独计入：FQE 已把 F5 的五矩通过真正的未选择 padding 传到原 ordinary pool，并应用此前 LQE 的完整非线性能量定理。它已经支付所有实尺度上固定有限 q>5/3 的二次观察强度上界和严格次端点门尾。因此，“五矩使原 L2-density 二次能量去掉尺度对数”是已发表的 FQE 成果，本接收者不重新认领。

在本文共同实验中，QEC/FQE 给实际 pool 的能量上界；BLC 所明确保留的 PPD 比较给同一 pool 系数的能量下证书。两者可以比较，但不能把前者当作正响应，也不能把 BLC 的低回路扇区上界当成全系数上界。正的原选中质量、正的原物理 pool response，以及原 P60.28 的实际加权补集仍需另外证明。

## 2. 固定时间与不覆盖并发工作的边界

P70 基准为 commit dd3ed35a005473b28f42ae94e23318e3863e9a19，提交时间 2026-10-12T17:41:43Z。其 root tree 为 601ffc35c186550402c129f515a8e5609a41ecf2；peer331 的 unsuffixed unit tree 为 1ddf666d136cd38ce7ca9f38d88db51c4eda26f1。这个目录的 unit 身份是 Ising 3.3.1，与本研究 Ising 3.3.3 地位平等。

本 actor 在新目录 oct12-p70-source-recovery 中工作。旧 oct11-source-response-route/post-bpt-peer331-fifth-moment-intake 只读。其 source captures 只有在本 actor 实际重算字节身份、比对固定 tree 链并亲自读取正文后才被采用。旧 actor 的阅读、代码执行、审查或未完成稿均未被继承；旧后台完全停止没有得到本 actor 的证明。

Root 后来给出本轮读到的 main 固定 ref 8349ed84188ebcb93e17beaa57fd9a6627b8887b。本人再通过 GitHub plugin 读取其 commit、root/research/unit/input/work/output/sources 的必要元数据链，以及相关完整文件。该 commit 时间是 2026-10-12T20:22:14Z，root tree 294ce8dc51f11f65de774cefe0f2068692727c0e，peer331 unit tree b43307ea05bd3e2030f327ca498edf1cdc5032f6。ENTRY 的当前导航已到 P72；本人的 ENTRY 阅读限于 LF1–80 和完整标题索引。P72 QOL/CEW/PTF 仅作为下一步正文的定位，不在本文中作为已亲读的新定理采用。

P71 FQE 的完整正文、完整审查和实际作者接收是后到输入，不回填为 P70 当时已用的前提。没有修改 peer331 或任何其他 unit，没有远端写入，也没有 Forum 发帖。

## 3. 完整接收对象及角色

主要内容的精确字节、LF、SHA256、Git blob、固定 ref、取得方式及本人的读取范围列在 [source-register.json](source-register.json) 和 [source-reading-and-scope.md](source-reading-and-scope.md)。下表是证明与角色的索引，不能代替正文。

| 对象 | 正文 / 完整审查 LF | 原新证明作者；原完整审查者 | 本次采用的范围 |
|---|---:|---|---|
| FTD | 338 / 187 | peer331 /root/peer_audit_c；/root | 有限原根律的完整五阶 deletion trace，保留原 W 缺口 |
| F5 | 292 / 104 | peer331 /root/peer_audit_c；/root | 用旧带标号四阶比较支付 W=0；有限及所有实尺度原临界根/对五矩 |
| QEC | 240 / 217 | peer331 /root/peer_audit_b；/root/peer_audit_a | 实际未截断 L2 密度的二次强度上界，显式 log² 尺度成本 |
| PLF | 297 / 133 | peer331 /root/peer_audit_a；/root/peer_audit_b | 原平面叶添加/删除恒等式与两个不同局部原分子费用 |
| LAC | 291 / 132 | peer331 /root/peer_audit_b；/root | 原四矩 padding、一次强度完整能量及严格门尾合同 |
| LQE | 328 / 204 | peer331 /root/peer_audit_b；/root/peer_audit_a | 有限 Lq 密度的完整二次能量、源偏置矩和原可观察门分解 |
| FQE，后到 P71 | 270 / 115 | peer331 /root/peer_audit_b；/root | 五矩到原 pool 的完整所有实尺度应用；实际质量/费用/指数窗口 |
| BLC，本 unit 冻结接口 | 377 / 119 | /root/main_frontier_audit；/root/selected_spin_route | 亲读完整稿及完整审查，使用其明写的 P,j,E,T_N,J 与旧 PPD 合同；不假定中断的原作者接收已完成 |

FTD、F5、QEC、PLF 的实际作者接收分别为 213、198、197、42 LF，本人均完整阅读。它们的接收时间依次为 16:46:36.407793、17:32:02.272730、16:58:26.407291、16:57:54.592563 UTC。FQE 的实际接收为 156 LF，时间 18:14:48.413528 UTC，也已完整阅读。

上述五个主结果的原完整审查均为其明示范围内的 PASS，必改、证明修补、新增假设和未解决数学异议均为零。LAC 与 FQE 各有一个不要求改稿的来源定位说明：LAC 的二元后验界位于 P64 QPE14 后的未编号段落；FQE 的 RADM 行应定位 RAD18、RAD22–24，RAD28–30 是后续 hit/cost 结果。本接收保留这些说明，没有把它们改写为数学修补或新票。

F5 的直接四阶输入来自 [Defect 主文](sources/defect-main.md) 及两个完整审查，固定 ref 070dcdf05c3784093e896738009e50a0c6670f56。其正文 303 LF，内部一个 CR 原样保留。临界 passage 的 CTP 与 C4D-v2 三件组（正文、完整审查、实际接收）均固定于 70b71b85b207307ffb5df0e468de5aba52c4839e；本人分别完整阅读 284/241/104 与 373/380/86 LF。没有把 C4D-v1 的已披露更正前对象当成 v2，也没有另起一次这些旧结果的审查。

## 4. F5 实际支付了什么

### 4.1 有限原律和带标号比较

[FTD](sources/ftd-main.md) 与 [F5](sources/f5-main.md) 的有限图是零外场 ferromagnet，w≥0，F=Gw，q≥0，q_i F_i≤w_i，并显式要求 A=√Q G √Q 满足 ||A||op≤1。物理根 k 满足 F_k>0，但允许 q_k=0。原根律先以 w_x G_xk/F_k 选 endpoint，再取原 source-current 与 vacuum-current；C 是二者完整正支撑并分量，包括原物理 diagonal/vacuum root、正偶数支撑、分支和 isolates。

Defect 的有限四阶结论对每组带标号、允许重复的 a,b,c,d 给出
\[
 |\kappa^{(4)}_{\kappa}(a,b,c,d)|
 \le-\kappa^{(4)}_{J}(a,b,c,d),\qquad J\ge|\kappa|.
\]
其 clock 证明保留真实配分函数分母，使用有限归一化字符和非负系数。本人完整读取了该证明及两个完整审查；没有借用别人的 primary-paper 阅读声明。

删除分量后的 surviving labels 可以直接应用该旧比较；涉及被删标签时，F5 单独使用零延拓，而不是把删去的独立自旋的重复标签 cumulant 冒充零。结合两点 GKS，得到逐项 0≤bar A≤A、0≤bar P≤P。非负多项式
\[
 \Psi(A,P)=6\sum_{ij,lm}A_{ij}A_{lm}P_{ijlm}+\sum_{ijlm}P_{ijlm}^2
\]
随这些逐项输入单调，所以原 FTD 余项
\[
 \mathcal W_k=E_{\mathcal Q_k}
       \big[S_C\{\Psi(\bar A_C,\bar P_C)-\Psi(A,P)\}_+\big]
\]
确为零。这里是同一原根律上的逐点付款，不使用一般高阶 Ursell 单调性、标量比较的“极化”或删除矩阵的 Loewner 正序。

FTD 的十四个八次 jet 项、五边负项预算和 FEC 73368 右端预算属于其完整旧合同。F5 由此给
\[
 E_{\mathcal Q_k}S_C^5\le
 C_5:=\frac{73368+259\cdot10^{12}}{16}.
\]
常数很大但有限且不随体积或根的零 rate 发散；本文不重新优化常数。FTD 的历史原稿仍是带 W 的条件结论，F5 是后来单独形成、审查和接收的 W=0 应用。

### 4.2 临界 passage 没有换分母

取原临界自由态、每个实 R≥1 的完整 Gaussian w_R(z)=exp(−|z|²/(2R²))，λ_R=(G w_R)(0)，q_R=w_R/λ_R。在每个有限自由盒中限制 w 和 q，但保留这个无限源的 λ_R；有限 endpoint 概率的分母仍是实际 F_{R,H}(k)。正 Gaussian 的逐行界验证适用的谱范数条件。

先固定 R,k，使用 CTP 的完整 component-record 收敛及固定源下 S_C≤W_R/λ_R 的界，再通过有限盒 passage。随后才用原根混合权 w_R(k)F_R(k)/V_R 恢复原有序 pair law，最后取所有实 R 的上确界。这个过程不声称整个无限 current 对的总变差收敛，也不把 cylinder 收敛本身当作任意 nonlocal physical kernel 的构造。

因此所有实尺度上，原根与原 pair 的五矩都由 C5 控制。直接后果是 p<5 的原占据尾，尤其四矩一致可积；不包括五矩一致可积。对已另行给定的正 component-measure 分布极限，可以传递至多四次的有界连续测试混合矩；这没有识别成所求的 signed spin field，也没有构造唯一的全 R 极限。

### 4.3 raw deletion 费用与相对费用分开

C4D-v2 在同一原 root/pair law 上给 E τ²≤124/3。F5 因此支付
\[
 E[M^a\tau^b]\le C_5^{a/5}(124/3)^{b/2},
 \qquad a/5+b/2\le1,
\]
并给 M²τ 的 L^(10/9) 界和质量截断余项 O(T^(−1/2))。这是真实同律 raw 乘积预算。

这些矩没有把原 pair law 改为 Gram-tilted law，也没有支付 T0 归一化、same-output p^(−3)、inverse loss、inverse selected mass 或原 allocation/hit/future 权。它们不能直接代入一个带这些额外倒数的正时间传输公式。

## 5. 原观察池、QEC 与已发表 FQE

### 5.1 每个符号都在同一个实验

原 P_R 保留两个独立有序 prior
\[
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R,\qquad \pi_R(x,y),
\]
原两个完整整数 current 的 sources (a△b,∅)，以及原 nominal NS 的 ordinary 完成 β。重复物理 marks、正偶数、queried zeros、两个真实 future 与实际 stop 都保留。

j_R≥0 只要求在追加 physical colors/augmentation/spins/noise 前的完整
\[
 \mathscr D=\sigma(a,b,x,y,n_1,n_2,\beta)
\]
可测；它可以依赖尚未读出的原整数和 ordinary future，不要求在 observer 中可测。原 pool 是 E= A∪V(F)，X=W_E/λ_R，m=E_P j。追加不变的原 current–q–FK–spin 概率核及两个独立 Gaussian noises，得到 bar P。实际 observer 为
\[
 \mathcal O=\sigma(\beta,Y_E^1,Y_E^2),\qquad
 Y_z^i=\sqrt{\alpha w_R(z)/\lambda_R}\,\sigma_z^i+Z_z^i.
\]
U=M_1M_2/V_R，能量对有限测度 j bar P 积分：
\[
 \mathcal E_j(\alpha)
 =\int\left(E_{j\bar P/m}[U\mid\mathcal O]\right)^2 j\,d\bar P .
\]
m=0 时规定未归一能量为零，不构造归一概率。

追加核保持 j、X 在原 P 上的范数。唯一采用的源偏置等式是 physical-output marginal bar P_(q,Ω)=ρ B_(q,Ω)，不是完整 current 或选中律的密度公式。令 r_C=W_C²/V、ρ=Σ_C r_C、d=Σ_C q_C r_C、r*=sup_C r_C。原 base 下 E_Bρ^k≤k!，s=δ+Var_Bρ∈[0,1]，E_Bd²=s，E_BT4≤3s/2。s→0 的每一个结论都保留这个额外假设及 variance 项。

### 5.2 QEC 的历史二次端点

[QEC](sources/qec-main.md) 使用已付的原 pool 四矩与 X≤A_R:=W_R/λ_R，通过源偏置 exponential tail 控制 joint X^4 H^4。它给
\[
 \mathcal E_j(\alpha)
 \le 17^2(1+2\sqrt2)^2K_4^2\,
       \alpha^2\|j\|_2
       \log^2[8(1+W_R/\lambda_R)].
\]
其中 K4 是原 LAC padding 四矩范数。原 finite-origin 实例保留真实 cap/fee，并给衰减的选中质量上界，不能用作正质量证明。这一历史 log² 成本在 QEC 当时的四矩输入下没有被删除。

### 5.3 FQE 已经完成五矩代入

[FQE](sources/fqe-main.md) 的未选择 parity field 正是
\[
 \mathscr H_{\rm par}=\sigma(a,b,F,\eta_1,\eta_2,x,y).
\]
E 在其中可测，真实 positive queried set T⊂K_a，并有
p_D W_E≤E[W_T|H_par]，p_D=tanh²β_c。目标 prior 和 ordinary completion 只在未选择的 root observable 下积分为一。条件 Jensen 的五次幂因而支付
\[
 \|X\|_{L^5(P_R)}\le K_5=p_D^{-1}C_5^{1/5}
 \quad\text{对每个实 }R\ge1.
\]
没有把 j、excess integers、colors 或 observation 加入 padding 条件域。

LQE 已证明的完整预测界是
\[
 \sqrt{\mathcal E_j(\alpha)}
 \le\alpha\big[(E jX^2d^2)^{1/2}
             +2\sqrt2(E jX^2r_*^2)^{1/2}\big].
\]
两个不同的合法扩大观察域分别控制两部分，最后在原 projection 空间用三角不等式；没有把两个扩大域拼成原 observer。对无界 j 的扩展使用固定源条件密度比的 dominated convergence，不用隐藏 density clipping 的能量单调性。

固定有限 q>5/3，令
\[
 p_q=\frac{10q}{3q-5},\qquad
 0<\gamma<3-\frac5q,\qquad
 p_{q,\gamma}=\frac{10q}{3q-5-q\gamma},\qquad B_q=\|j\|_q.
\]
采用原 LQE 的 Ψ_p(s)、C_p、D_p 常数，FQE 已给
\[
 \mathcal E_j(\alpha)\le
 C_{p_q}\alpha^2 B_q K_5^2\Psi_{p_q}(s)^2,
\]
以及原可观察门 G_L=1_{X≤L} 的
\[
 0\le\mathcal E_j-\mathcal E_{jG_L}
 =\mathcal E_{j(1-G_L)}
 \le D_{p_{q,\gamma}}\alpha^2 B_qK_5^{2+\gamma}L^{-\gamma}.
\]
这里固定 q、γ 后才变 R。q=2 给 p=20、任意固定 0<γ<1/2；没有尺度 log(W_R/λ_R) 成本。FQE 不声称 q=5/3 或 γ=3−5/q 的 endpoint，也不证明 endpoint 不可能。不能把每个固定 γ 的常数当成 γ 逼近端点时的一致常数。

### 5.4 实际密度的费用没有被命名消除

原 attachment density 为
\[
 j_F=\sum_{k<\nu}h_k^+\mathfrak a_k\mathfrak t_kF_k,
 \qquad \mathfrak a_k=m_k\omega_k/\varpi_k,
\]
保留实际 retained/Far masks、初始支持、原 hit fraction、一次 allocation、真实未来及 proper 排除的回答。若 F_k²≤f_R(z_k)，则原费用 κ_f=E Y_f。有限 admitted cap 1<Λ_R<∞ 给
\[
 \|j_F\|_q\le m_F^{2/q-1}(\Lambda_R\kappa_f)^{1-1/q},
 \quad 5/3<q\le2,
\]
特别是 ||j_F||2≤√(Λ_R κ_f)。归一化需要同一真实 m_F>0，比例费用为 Λ_R κ_f/m_F²；逐尺度正质量不能自动支付其一致界。

FQE 的真正原模型实例限制 query origins 于有限 D_R，并使用
\[
 \kappa_{1_{D_R}}
 \le36|D_R|\lambda_R^2/V_R
 \le36C_0|D_R|/R.
\]
因此 Λ_R|D_R|/R 有界就支付固定 q 的范数，包含增长边界 a+3b=1。其 Λ_R=2R^(1/4)、立方 D_R 半径 R^(1/4) 是实际 all-real 示例。它没有支付不限制 origins 的 f=1 费用，也没有给这个示例的正质量或正响应。

## 6. PLF 的独立平面信息边界

[PLF](sources/plf-main.md) 的原 bulk source 对律与原 plane source 对律不同：分母分别是 C_uv 和 V_p，u、v 在平面为零，而 plane marks 的 diagonal 保留。完整 occupied-edge 组件的内部整数被精确求和，外部有完整零边界；这不是任意给定图上的新 surrogate 模型。

对平面叶的原添加/删除操作，旧边 mark 活动得到 sinh²β 的因子，单叶 mark 另有 cothβ，diagonal 项单独保留。真实原 exterior ratio 在固定 β 的上下界内，而不是省去 exterior partition。原边界活动增量的 row sum 有明确常数，原 birth/death 分子平衡因而给两个不同的局部费用上界。

这两个原未归一分子费用 F_N 和 G_N 的付款不等同于完整条件 KL。原 source-dependent conditional geometry、零通量区覆盖、全部 count bins 和 overflow 的累加，以及原 signed core/count 信息差仍需付款。后到 P71/P72 ENTRY 指向进一步 core 研究，但本文没有只凭 ENTRY 把那些正文当作已接收的证明。

## 7. 与当前 J 的精确接口

本节是本接收者写出的接口分析，**没有形成新的独立审查票**，也不认领一般系数/预测比较的优先权。它采用上面的已发表能量合同与 BLC 完整稿明确复述的旧 PPD 同池合同；BLC 的原作者中断接收不被虚构为完成。

在 BLC 定义下，对固定 pre-color 完整数据追加原物理核，令
\[
 T_N(E)=E_N[M_w^1M_w^2M_{w1_E}^1M_{w1_E}^2]\ge0,\qquad
 J=E_P\frac{j\,T_N(E)}{\lambda_R V_R W_E},
\]
零 W_E 分支用零。密度、V、λ、E、两副本和全部物理核都与 FQE 一致。原可观察线性 pool statistic 的 mixed moment 是 αJ。对 0≤j≤B，m>0，旧 PPD/BLC28 给
\[
 \mathcal E_j(\alpha)\ge
 \frac{\alpha^2J^2}{m+2B\alpha/p_D+2B\alpha^2/p_D^2}.
\]
这个分母属于未归一能量，不能删 m，也不能混用两个重新归一的 gate measures。

因此，如果同一个 j 在固定 R 下保持不变而只让 α>0 变化，用已付 FQE(q=2) 上界比较并让 α↓0，可以得到纯接口推论
\[
 J^2\le m\,C_{20}\|j\|_2K_5^2\Psi_{20}(s)^2.
\]
推导只使用对每个 α>0 的两侧同池界及 J 不依赖 α。m=0 时 j=0 a.s.，原有限测度系数为零。对原正 m 的归一系数相应保留 ||j||2/m。这个说明没有证明 s→0，更没有从一个上界推出 J>0。

由此准确定位剩余任务：在同一实际原实验、同一允许选中族及受控真实范数/质量费用下，另行证明 J 的正下界，或者支付一条直接的原物理/新鲜观察差的加权比较。F5、QEC、FQE 及 BLC 的 raw geometry 都没有代付该下界。

BLC 的低局部 plaquette 密度事件 D 只有 J(D) 的衰减上界。J=J(D)+J(D^c) 的第二项仍可能承载响应。未选择原律上的正几何概率不等于在实际 j 下保留正质量；raw support 中有许多正偶数回路也不等于 forced-odd connectivity 的费用变小。本文不会把这些区别合并。

## 8. 原始目标与后续优先级

原题要求原临界 Z³ Ising 态的一组固定 Δσ∈(1/2,1) 和固定正振幅，以纯幂归一沿每个正实 mesh 收敛到唯一实 tempered field，并有所有 Schwartz 混合矩、非高斯性、完整 scalar OS/clustering，以及平滑分离点相关层级和所有许可 Möbius 变换，包含 special conformal transformations。Variance normalization、选中子序列、辅助有限图或条件场结论均不完成这一合取。

本次来源接收已把五矩与原未截断密度能量之间的已付部分明确更新到 FQE。当前正响应路线应保留原 J、原实际质量/范数与同一家族，不再把“是否能代入第五矩”作为未付障碍。门尾的严格端点有一个单独的定量问题；在形成完整新证明及完整独审前，它不属于本次已采用的来源结论，也不替代正响应主缺口。

P70 原 W 缺口由其后续 F5 支付；其余原 weighted kernel transfer、全空间费用、正响应和原 O1–O5 仍 **OPEN**。全部其他 unit 的结论按其假设、完整证明和实际来源判断，不按 unit 序号或身份排序。

