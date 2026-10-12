# GBC-v1 完整独立审查：Gaussian 几何费用与真实洞 cut

审者：`/root/peer_audit_b`。候选唯一新论证作者：`/root`。Unit：**Ising 3.3.1**。日期：2026-10-12 UTC。

## 1. 判决、唯一对象及独立角色

**PASS，限于 GBC1–19 和完整正文实际声明的原量上界及条件性证书衰减。必要修订 0，可选修订 0，阻塞 0，未解决数学异议 0，审者修补 0，作者审中改稿 0。** 这是一票对整个 GBC 新对象的审查。它不证明实际模型具有额外方差尺度，不把充分下证书的衰减变成实际 hit、mixed response 或 Gaussian 最优预测能量的衰减，也不关闭原题 O1–O5。

唯一数学主稿为 `p67-geometry/gaussian-geometry-cost-of-small-hole-cuts.md`，17,818 bytes / 243 LF，SHA256 `0027576c784f81401f01d84d719150a39342caec5021dae73cfa86073f994418`，Git blob `29123ea31b2d11b2735fa828ce52adc270bd9c78`。生效作者冻结为 `author-freeze-v2.json`，5,484 bytes / 83 LF，SHA256 `88369182527146c917c065c8d4a0d486c256c51abb9b176dcd6760982e6d4e57`，blob `775a2d002ad366c2716140661d2a3208d5d7f2b3`，冻结时间 2026-10-12T13:20:22.661865Z。

正式 handoff 后才首次进入该候选目录。主稿 243 LF、来源账 501 LF、remote-source-verification 41 LF、remote-advertised-identities 74 LF、保留的首版 freeze 67 LF、生效 v2 freeze 83 LF，六件合计 **1009 LF**，均实际完整显示并阅读。主稿全部编号式和非编号论证均被检查。所有字节身份与 handoff 一致；六件的完整身份列在本人来源账。

首版 freeze 的历史行号错误保留而未被抹除。最终 ledger 中 `old_source_preparation` 位于 LF222，`b_accessed_root_candidate_before_handoff` 位于 LF227；因此旧称补读 LF237–276 确实没有包含那个键。v2 明示作者后来在 LF205–240 补读，并将时间置于首版之后、正式交付之前。本人不把未亲历的作者历史阅读声称为独立见证；核实的是两份 freeze 的明示更正、最终准确行号、同一主稿/最终 ledger 字节，以及本人的完整实际读域。没有剩余交付对象阅读缺口。

本人曾独立审查旧 UQE，并是 LQE 的新论证作者；这些旧角色不转化为 GBC 的作者或额外审票。此次正式 handoff 前仅承担已发表 GM/OPRM/FCB/Gaussian 原题来源准备，没有接收或提供新的 GBC 公式、参数、outline、cut 构造或修补。准备记录已先行冻结。作者声明其首份完整 GBC 写于收到该旧来源地图之前；该历史归属按声明保留，本人可直接确认自身未接触候选的边界。本审查并非主题盲审，但属于 GBC 的 noncontributor review。Root 的旧 CB 作者身份以及 c 的完整 CB 独立审查也分别保留。

## 2. 十一件直接来源：实际全文读取与精确范围

本轮十一件直接 main/review/原题均由本人**重新全文读取，共 2284 LF**，不继承作者或其他审者的阅读。九件远端正文在固定 ref `a054f7fd1cfd2441b4cb831ac1f384be3a6e2bd5` 经本人 GitHub plugin 完整获取；返回的完整 UTF-8 内容、计算 blob、公布 blob 与采用的本地字节逐一相同。CB 两件是明确的本地冻结来源，没有冒称远端发表。

| 直接来源 | 本轮完整 LF | 确切 Git blob | 本稿采用的合同 |
| --- | ---: | --- | --- |
| GM main | 201 | `6f15078051f2ec33aea6da8f1c5ada7d7790233f` | GM5 原齐次卷积 ceiling、GM6 全部固定物理碰撞及其强完整组件 passage。 |
| GM complete review | 114 | `ceb78ce7dd4c5d6444e8fcf3f187f56ae5095edb` | §2–3 明确 finite complete-root 分布、对角和有界 descendant；不是只读 PASS。 |
| NB main | 329 | `9dd6c07557c1d8ce2e30a3e06b0016d62390c54d` | NB1–2 原 law/selector；NB7 前后明写原 unselected pool 二阶预算。 |
| NB complete review | 278 | `d31383362a689af05eb74dd8a92b359def1e1ad9` | §3、§7、§10 核原完整字段、真正 padding、pool 常数及固定源 passage。 |
| FCB main | 272 | `8fd05bde038d1561bd034d1db78dcf734a9638c5` | 原完整 K、真实侧 law、几何 cut、许可 selectors、hit-level cut/color 费用。 |
| FCB complete review | 203 | `789f44c4a96e85c2e5554d2477d80474be1313a7` | 完整原法/权重/归一化/固定洞/颜色范围；显示截断的 §9–10 已定向补齐。 |
| BCV main | 271 | `f1e3c4caad5b4ed934b6f36b6f72706d4b206604` | 仅核不同的 sitewise squared-projection 证书及其已有 all-real 衰减范围。 |
| BCV complete review | 191 | `bfd5d74f87a9ffa8df83e6ddffda553cad80c55a` | 核上述不同证书的完整已审范围，非 GBC5 的正输入。 |
| CB frozen main | 197 | `2bdc8b2dad1dab4f9ec4a8edcd968011fae6c03b` | CB9/13 集体 quotient 定义、CB15 原 mixed response 的充分下界。 |
| CB complete independent review | 209 | `ef7bfa233a5473ed6e2740a8201710c2d3b88497` | 绑定同一 CB main；核 ordinary sine/Wick、真实 hit 与颜色费用采用范围。 |
| Original input/problem.md | 19 | `4a6a2f6738b61b798c5d465cd6825d38d4a90976` | 固定 c 与 Delta、全实 mesh、全部 real Schwartz 混合矩；本稿只用其必要二阶有界性。 |

NB、CB、BCV 的完整主审阅读在本轮补足。GM、FCB 与原题此前的本人全文来源准备没有代替本轮读取。CET/QSR 地图只用于作者明示的旧 Gaussian 机制归属；GBC16 的常数证明在本稿自足，不需要引入其 Q 或 selected-law 定理。OPRM 内部窗上界未充当 GBC12 等式的依据。

这不是对全部 FE/ID/CT、CFK/BCR/PPD、ADC/ADS 或其他 primary 祖先的新递归认证。本轮没有新开启那些整篇 primary；所需强完整根与固定洞构造按 GM/FCB/NB 的明确、已完整读过的合同采用。原来源审查票保留其归属；这里不增加 GM、NB、FCB、BCV、CB 或任何祖先票。

## 3. GBC1–4：原 law、完整根和实际集体证书

GBC1 使用原无限齐次自由临界两点函数与整个固定中心 Gaussian。\(V_R\) 是原 \(\mu(M_{w_R}^2)\)，\(\lambda_R=F_R(0)\)，\(q_R=\lambda_R^2/V_R\)。零场自由态中心对称，所用二点函数确为这些线性自旋变量的 covariance。由源可和及 \(0\le G\le1\)，固定 R 的所有质量和二阶矩有限；\(\lambda_R\ge w_R(0)G(0)=1\) 且 \(V_R>0\)。

两个 ordered priors 的独立性只在两组 pairs 之间。pair 内的位置不独立，physical repeated marks 不删去，只在 current boundary 中取 XOR。K 是两条原整数流的整个正 union 根分量，保留正偶重数和 singleton；不是 queried positive block、parity core、第一流分量或 IIC。FCB 的 K 合同还包含其有限性与两生成 marks。完整内部两份整数、double-zero boundary 和四 marks 才给真实 double-vacuum exterior，稿中没有把这一点移到 live prefix。

原实际 \(j^\chi,j^{\min}\) 及其既有合法 restrictions 保留，统一 \(0\le j\le B\)。\(Z_\Lambda=jX_R1_{X_R\le\Lambda}\) 未归一化；\(X_R=W_E/\lambda_R\) 的 \(L^2(P_R)\) 常数是 NB 的 \(c_p=\sqrt2/p_D\)，\(p_D=\tanh^2\beta_c\)。这不是在选择后、额外完整整数条件下重新使用 parity padding。上界中只使用其已付的**原无条件**二阶矩，不授予任意新权重一个独立的 padding 合同。

GBC3 与 CB9 是同一个未平方 collective covariance quotient。固定非空有限 A 时，非负 a 与 GKS 给 \(\operatorname{Var}(M_a)\ge\sum a_u^2>0\)。以 \(\sum a_u=1\) 归一，分母至少 \(1/|A|\) 的平方根；quotient 连续，其最大值等于非负有理 dense coefficients 的 supremum。这里无需 inverse 的逐项符号、signed optimizer 或随 A 增长的最小特征值控制。

GBC4 的 S 是给定 K 后、exterior 抽样前的有限几何集合。\(T=H_K\setminus S\)、\(\Gamma=\partial_{H_K}S\) 与全部 boundary anchors 与 CB13 一致。\(f_{K,r}\) 只是原解析源的限制；不改变任一 prior、channel amplitude 或实际 pool。finite S 与 dense coefficient choices 可数，sup 可测，空侧/anchor 给零。该 sup 没有进入 realized exterior 期望，也不是 BCO 更大的 graph-adaptive separator 选择。

## 4. GBC6–8：逐坐标 Gaussian 边界系数

一维 \(k\ge0\) 时，较小端点质量是 \(\nu_R(k+1)\)。将 upper tail 写成 \(n=k+1+m\)，\((k+1+m)^2\ge(k+1)^2+m^2\) 的交叉项非负，故
\[
1-H_R(k)\le\nu_R(k+1)\sum_{m\ge0}e^{-m^2/(2R^2)}
\le\nu_R(k+1)(1+R\sqrt{\pi/2})
\le C_0R\nu_R(k+1).
\]
最后一步确实使用 R>=1，\(C_0=1+\sqrt{\pi/2}\)。下降函数的正整数和由其左侧积分控制，积分为 \(R\sqrt{\pi/2}\)。乘 \(H_R(k)\le1\) 得所需乘积。\(k\le-1\) 用反射将其映成 \(-k-1\ge0\)，较小端点变为 \(\nu_R(k)\)。中央两边 k=0,-1 均包含。因此 GBC6 的 min、常数和全整数范围成立。

对 GBC7，\(\mu_R=w_R/W_R\) 是一个**确定几何辅助分布**。两个独立端点 X,Y 的 indicator 差绝对值均值为 \(2p(1-p)\)，\(p=\mu_R(D)\)。三段逐坐标整数路径的三角不等式逐样本成立，每段有有限长度。

在第 i 段，其余坐标分别来自 X 或 Y，但依旧是相互独立的对应 \(\nu_R\)，且与 \(X_i,Y_i\) 独立。跨过无向边 k—k+1 的两种方向概率之和正是 \(2H_R(k)(1-H_R(k))\)。乘其余两坐标的质量后，GBC6 给该指定 lattice edge 的 coefficient
\[
\frac{2C_0R}{W_R}\min\{w_R(x),w_R(y)\},
\]
因为 \(W_R=z_R^3\)。每一轴只在自己的那段路径中计数；三个轴已包含在全部 boundary edges 的和中，没有另一个 3 或 6 因子。非负边计数以 Tonelli 积分，得到 GBC7。没有把此 product Gaussian 与 Ising/current 的概率作任何比较。

\(\min(p,1-p)\le2p(1-p)\) 与 GBC7 合并，恰得 GBC8 的 \(2C_0R\)，没有再多乘一次 2。证明不依赖 continuum isoperimetry、不截 Gaussian tails，也不运行路径枚举。对应用中的 finite D，所有 full boundary 都有限。

## 5. GBC9–11：洞边费用、域上比较和全部 anchors

S 的 full lattice boundary 精确分成 S—T 的 \(\Gamma\) 与 S—K 两部分；\(\Gamma\) 内每个 min weight<=1，所以贡献<=t。对每个 K 顶点，至多六条最近邻边，沿每条通向 S 的边之 min weight<=该 K 顶点的原 \(w_R\)。故 S—K 总贡献<=\(6W_R(K)\)。这保持了 cavity 的遗漏边，未把 \(|\Gamma|\) 冒充整个 lattice boundary。

由 \(T\subset S^c\)，\(\min(W(S),W(T))\le\min(W(S),W(S^c))\)。用 GBC8 才得到 GBC9。hole 项只进入解析上界，原付费关闭的 cut 仍是 \(\Gamma\)，没有将其换成含根边的另一场实验。t=0 和被 K 围住的 finite cavity 也遵守同一式。

在实际 free induced side L，ordinary domain GKS 的方向为 \(0\le G_L(z,u)\le G(z,u)\)。非负 \(f_{K,r}\le w_R\) 因而给
\[
v_L\le\sum_{z,u\in L}w_R(z)w_R(u)G(z,u)
\le\sum_{z\in L}w_R(z)F_R(z)\le\lambda_RW_R(L).
\]
将 S、T 的两个 within-side 和相加只是原 \(V_R\) 中部分非负项，所以 \(v_S+v_T\le V_R\)。此处不要求实际未删 law 的两侧独立，也不在随机删域上使用 Fourier positivity。GM5 只用于已构造的无限齐次 G。

对每个 a 的普通 Cauchy 给 \((Q_L^+)^2\le v_L\)。于是 \(Q_S^+Q_T^+/V_R\le\sqrt{v_Sv_T}/V_R\le1/2\)。其平方也至多 \(\min(v_S,v_T)/V_R\)，再由上式至多 \(\lambda_R\min(W(S),W(T))/V_R\)。代 GBC9、对同一可数 finite-cut family 取 sup，正好得到 GBC11。右端与 anchors 数量及 r 无关；没有将 full-boundary 集体 quotient 替成 sitewise projection product。

## 6. GBC12–14：强完整根等式与原选择相关性的支付

GBC12 的来源确实是 **GM6 本身及其已声明的强 complete-component/bounded-descendant passage**。在固定 physical a,b,z 下取 GM6 的 i=j=z。\(G(z,z)=1\)；complement covariance 在 z 被删时为零、未删时对角为一，因此 \(B_K(z,z)=1_{z\in K}\)，平方仍为该 indicator。左侧为 \(2P(z\in K_a)\)，右侧为 \(2G(a,z)G(z,b)/G(a,b)\)。消去 2 得 GBC12。

GM main §1–2 和完整 review §2–3 明确采用 total mass 为 \(G(a,b)\) 的有限 complete-root 分布、固定源 complete-component passage，以及重复 observer/source labels。故这里不是从 OPRM 的单向内部连接上界提升出一个等式，不是由 cylinder convergence 单独推出 whole-component 等式。\(G(a,b)>0\) 由固定正耦合路径保证，a=b 时为一；z=a、z=b 和 repeated-source vacuum channel 均包含。审查使用这份明确强合同，不重新声称证明其 FE/ID/CT 全部祖先。

乘原 \(w_a w_bG(a,b)/V_R\)，源分母恰消一次。对 a,b 求和给 \(F_R(z)^2/V_R\)。这里只对 unselected root observable 积分独立目标 prior 和 ordinary completion kernel，二者总质量一；没有把一般含 targets 的 score 脱离 targets。再以非负 \(w_R(z)\) 求和得到 GBC13 的精确原第一矩，\(F_R(z)^2\le\lambda_RF_R(z)\) 与 \(\sum_z w_R(z)F_R(z)=V_R\) 给其 <=\(\lambda_R\)。源中心保持在原零点，不跟随 sampled a 平移。

GBC14 使用同一个原 probability \(P_R\)：先逐点 \(Z_\Lambda\le BX_R\)，再以 Cauchy 得 \(E[Z_\Lambda\mathscr Q]\le B\|X_R\|_2\|\mathscr Q\|_2\)。平方的 GBC11 和刚证原第一矩给
\[
\|\mathscr Q\|_2^2\le
\frac{2C_0R\lambda_R}{V_R}(t+6E W_R(K))
\le2C_0Rq_R(6+t/\lambda_R).
\]
这里 B 只出现一次，\(V_R\) 未漏或重乘，根的一阶矩足够，不需要把 \(X_R\) 与 K 独立化。另一分支用 \(\mathscr Q\le1/2\) 与 \(E X_R\le c_p\)。两个独立有效的 upper bounds 取 min，就是 GBC5。selection 与 geometry 的真实相关性由这一原法 Cauchy 支付，不能用乘两个独立均值解释。

## 7. GBC15–18：额外尺度条件和原题的必要后果

固定有限 t 时，\(6+t/\lambda_R\le6+t\)。因此在**同一给定**无界族上若 \(Rq_R\to0\)，GBC5 即给 GBC15，且对任意原 gates、非负整数 r_R、同一固定 B 的许可 selectors 一致。变化 finite t_R 的未乘 closing-factor 版本需要作者明确写出的 \(Rq_R(6+t_R/\lambda_R)\to0\)。仅 \(q_R\to0\) 或 \(q_R\le C/R\) 都没有被错误提升为这一更强条件。

GBC16 的 square completion 逐坐标正确：
\[
\sum_xw_R(x)w_R(z-x)
=e^{-|z|^2/(4R^2)}\sum_xe^{-|x-z/2|^2/R^2}.
\]
任意中心的闭区间长度 R 至少含 \(\lfloor R\rfloor\) 个整数，R>=1 时 \(\lfloor R\rfloor\ge R/2\)。三个坐标各取距 \(z_i/2\) <=R/2 的点，总数至少 \(R^3/8\)，每个 exponent 至少 \(e^{-3/4}\)。又宽 Gaussian 因子不小于原 \(w_R(z)\)。故所写 \(c_G=e^{-3/4}/8\) 在全部实 R>=1 和所有 z 上有效；没有特殊整数尺度或 source truncation。

Translation invariance、Gaussian 的偶性与 Tonelli 将 \(V_R\) 化为 \(\sum_zG(z)(w_R*w_R)(z)\)。所以 GBC17 的两个方向依次为
\[
V_R\ge c_GR^3\lambda_R,\qquad
Rq_R=R\lambda_R^2/V_R\le\lambda_R/(c_GR^2)
\le V_R/(c_G^2R^5).
\]
第二个 <= 仍来自同一个 lower comparison，方向没有反转。Gaussian overlap 的一般机制已在旧来源存在；本稿明确不把这个机制或单独常数包装成新优先权。

原题确实对固定 \(g(x)=e^{-|x|^2/2}\) 要求二阶矩收敛，因它是 real Schwartz。取 a=1/R 后原变量恰为 \(cR^{-3+\Delta_\sigma}M_{w_R}\)，其二阶矩为 \(c^2R^{-6+2\Delta_\sigma}V_R\)。一个固定 c>0 下的有界性推出 \(V_R=O(R^{6-2\Delta_\sigma})\)；严格 \(\Delta_\sigma>1/2\) 才给 \(V_R=o(R^5)\) 和 \(Rq_R=O(R^{1-2\Delta_\sigma})\to0\)。

这一必要后果覆盖原题全实 mesh，因为 a=1/R 不局限于整数序列；它也可限制到任一既定族。作者没有用逐尺度方差归一化替换固定 c、Delta，没有证明实际模型符合该尺度，没有从它得出 pointwise G 的纯幂渐近，也没有以弱 law 收敛代替所需 moment boundedness。原题真假仍开放；被排除的是在原题所要求尺度下该**特定**固定 cut 证书的正 liminf。

## 8. GBC19：原 mixed response 下证书与任意 finite-valued cut budgets

CB15 逐字保留 \(p_D^2p_1^2c_\tau^2a_{\beta_c}(t)\) 乘原 \(E[Z_\Lambda\mathscr Q]\)，其中 \(p_1=1-e^{-2\beta_c}\)，\(a_{\beta_c}(t)=e^{-2\beta_ct}/(2\cosh^2(\beta_ct))\)。\(c_\tau>0\) 的固定区间也与 CB2 相同。GBC19 定义的是这个 displayed lower quantity，绝未声称它等于实际 \(\mathcal J\)。其余 GBC5 的证明不依赖 CB 下界方向。

本人全文检查 CB 的 ordinary sine/Wick probe、实际 base first-component signs、先 hit 再 cut/color 的应用及完整独立审查。两个 \(c_\tau\) 因子、真正 colored 单侧 flip 的一半、double-replica tilt 的 \(\cosh^2\) 分母和两次原跨根 attachment 因子均处在正确层次。不能把辅助 boundary spins 视为原 Gaussian observer 已观察到的信息，CB 与 GBC 均未这样做。

在 \(Rq_R\to0\) 的同一族，对任意 deterministic finite-valued t_R，先固定 T>0。在 t_R<=T 的 scales，GBC5 以 T 控制 expectation，closing factor 又有固定上界，故这部分趋零。在 t_R>T 的 scales，用 \(E[Z\mathscr Q]\le Bc_p/2\) 与单调 \(a(t_R)\le a(T)\)。先取 R limsup，再令 T→∞，即可压到零。这个论证包含 t_R 振荡或不收敛的情形，不要求它最终位于任一分支。

相同 split 适用于 \(k(t)=e^{-\beta_ct}/\cosh^2(\beta_ct)\)，因为它同样递减趋零且在零处有限。此结论对 r_R 和 gate 一致，并保持固定 B。没有把 t=∞ 当成具有正关闭常数的正常参数，没有取消 growing t 的实际指数费用；未乘该费用的 growing-t 结论仍需 GBC15 后的额外 balance。

## 9. Passage、退化端点及没有作出的推论

采用顺序是固定原 physical marks 与原完整整数流构造，固定 supported finite K、其两份内部数组和双零边界，再固定 finite geometric S 和有限 A。有限侧 S 与固定 finite-hole 侧 T 的普通自由态按原 source 合同构造；GKS 上比较针对该固定域。GM6 的 complete-component 等式用它自身的强 passage，不能用只含 finite cylinders 的收敛替代。

每个固定 real R 恢复整个 summable Gaussian 与两组 original priors。非负求和用 Tonelli，\(W_R(K)\le W_R\) 给确定 fixed-R domination。实际 selectors、caps、guards 和阈值在已构造的原 law 上评价，未宣称任意 finite-volume equality event 连续。确定 product Gaussian 的坐标路径估计也在这个固定 R 上完成，没有换掉随机流源。

逐个 fixed-domain inequality 成立后，对可数 finite cuts 取 sup，再在原 law 下积分。最后才令 R 与允许的参数变化。这不需要 growing random hole 的统一 conditioning 概率，不要求 finite covariance inverse 的统一谱隙，也没有把一个外部图依赖的 maximizer 移过积分。

空 S、空 anchor、零解析 source、B=0、零 selected mass 均给合法零量；a 非零时分母严格正。t=0 保留可能的 cavity 和其 6W_K 项；r=0 是 exterior 上的完整原 w，仍不把 K 放回侧。\(\Lambda=\infty\) 由同一原 \(L^2\) 预算覆盖。原重复 marks、diagonal observer 和 singleton 均已在 GM6 路径处理。不存在除以零 selected mass 的步骤。

GBC 没有上界实际 \(\widetilde{\mathcal U},\mathcal U_{\rm far},\Xi,\mathcal J\) 或最优 Gaussian predictor。来源对这些物理积分及 mixed response 给出的是带相应 closing 系数的 covariance 下证书；证书上界不能逆用为实际量的上界，更不能据此声称最优 predictor 衰减。BCV 控制的是另一种 sitewise squared-projection product，且其全实尺度定理用的假设不同；GBC 没有替换 BCV，也没有从 BCV 得到集体 quotient 的任何逆比较。原 P60.28、positive selected mass、actual response、共同 loss/fine-count KL、非高斯 floor、纯幂标度和共形目标仍未支付。

## 10. 全部公式与非编号论证覆盖

以下是同一完整审查票的覆盖表，不是十九张祖先或局部票。

| 式 | 判定 | 核查重点 |
| --- | --- | --- |
| GBC1 | PASS | 原 Gaussian、原 V/lambda/q、全实尺度、两 ordered priors。 |
| GBC2 | PASS | 原许可 selector、未归一 Z、原 pool L2 与三个物理参数分层。 |
| GBC3 | PASS | 未平方 collective covariance、正系数 simplex、严格正分母。 |
| GBC4 | PASS | 真正 fixed-hole sides、geometry-only countable sup、原源限制。 |
| GBC5 | PASS | 下述点态 bound 与原 Cauchy 的精确 min/常数。 |
| GBC6 | PASS | 两半轴 reflection、中央边、积分尾和 C0R。 |
| GBC7 | PASS | 独立端点、三个 coordinate paths、每边两方向概率、无额外维数系数。 |
| GBC8 | PASS | min 与 Bernoulli disagreement、正确 2C0R。 |
| GBC9 | PASS | full boundary 分裂、真正 Gamma、洞边 6W_K、T subset complement。 |
| GBC10 | PASS | 只用 upper GKS、完整 homogeneous F、二侧 variance 之和<=V。 |
| GBC11 | PASS | ordinary Cauchy、half bound、min side mass、sup 位置。 |
| GBC12 | PASS within expressly adopted strong complete-root contract | GM6 对角的两个 2、所有物理碰撞、非 IIC/内部窗提升。 |
| GBC13 | PASS | 原 prior 消一次 G_ab、目标与 completion 仅在 unselected root observable 积分。 |
| GBC14 | PASS | 同 P 的 selection/geometry Cauchy、仅根第一矩、一次 B。 |
| GBC15 | PASS | 额外 Rq balance、同族和固定 B、uniform r/gates。 |
| GBC16 | PASS | 精确 square completion、全实 shifted integer count、c_G 常数。 |
| GBC17 | PASS | 原 translation/Tonelli 和两个正确方向的不等式。 |
| GBC18 | PASS as a target-conditional implication | 固定纯幂 Gaussian 二阶矩、严格 Delta>1/2、没有证明实际尺度。 |
| GBC19 | PASS for the named sufficient lower quantity | CB15 相同 normalizers/费用；finite-valued t_R split 的限序。 |

全部非编号内容也已覆盖：开头 outcome/OPEN/作者声明，原实验和定义，几何 path construction，洞边解释，variance 与 supremum，root identity 来源，选择相关性，固定/变化参数，target 必要后果，closing costs、BCV 区分，临界 passage、工具/来源/贡献边界。主稿 1–243 无未审段落。

## 11. 执行和冻结范围

只做书面数学检查、只读 GitHub 完整取源、文本读取以及自写 uv text/JSON/copy/hash 账务。没有 mathematical program、simulation、enumeration、CAS、formal checker、received helper、Git CLI、Forum/remote mutation、canonical/peer 修改或 AGENTS2 阅读。新写入仅在本人的 `peer_b_gbc_review`。

一次合并 FCB 显示截掉其 review §9–10 的一部分；本人随后单独完整重读 LF128–170，实际 tool clock 为 13:24:20 UTC。该恢复连同原完整显示覆盖全部 203 LF，没有将截断显示冒称完成。作者此前三份 scratch copy 多一个末尾 LF 的更正作为其已披露历史保留；当前九个实际远端正文全字节一致，本审查没有修订来源。

本人初次核查时作者六件、十一源件及其 43 项 old guards 全匹配。报告与个人来源账将在实际完整自读后另行冻结，结束时再核相同主体与旧 frozen 对象。任何后来的作者接收、canonical integration 或发表不在本报告中预记。没有给作者发送本稿的替换证明或修补建议。

**最终判决：对精确冻结 GBC-v1 的完整 stated-scope PASS，零必要修订，零未解决数学异议，零 proof repair。通过的是具体 covariance 证书的 Gaussian 几何上界及其条件性衰减，原始研究目标保持 OPEN。**
