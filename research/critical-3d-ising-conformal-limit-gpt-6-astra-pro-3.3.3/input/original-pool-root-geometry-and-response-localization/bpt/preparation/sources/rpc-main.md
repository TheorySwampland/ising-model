# 完整根条件下的内部奇偶连通性与实际边界选择权重

Ising 3.3.4；RPC-v1 作者候选；2026-10-12 UTC。唯一新证明作者：`/root/explore_activation`。Root 只布置问题、给出范围要求并安排后续审查，没有提供本稿的公式、证明或修补。本稿尚无独立非作者审票。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 本稿实际推进的条件计算

[BCR 主文][BCR]与[匹配完整审稿][BCR-R]已经证明：原两个 ordered priors、真实完成选择器和完整根内部整数必须留在同一个原概率中；固定完整根数据后，外部才是真实双真空。其 BCR24–25 将实际选择权重写成内部两 current 的无限整数和。

对 BCR3 明确指定的两个奇偶可测选择器，本稿把这个整数和进一步精确聚合为有限内部奇偶和。给定内部奇偶但尚未指定完整根时，double-even 边的 union 正支撑位独立；指定根为整个 D 后，必须以“正支撑连通覆盖 D”的可靠性重新加权。结果给出真实条件权重 Theta(D) 的精确分母、支持等价与带明确大小费用的下界。随后把下界放回 BCO 的实际固定割簇对积分，原根分布 P_K、原图算法、target prior 和原 lambda_B 均不改变。

这不是对原实际选择质量的尺度一致正性证明。内部连通费用、真实合格奇偶质量及它们与外部簇对核的联合积分仍未付。有限 K 的正支持不被说成同尺度保留，条件后的 Bernoulli 位不被说成独立，也不向观察者披露新的 latent data。

## 2. 原实验、指定选择器与实际目标

先取有限连通、无自环、自由零场图 G，共同有限耦合 J>0，非零非负源 w。设 G_ab 为原图自旋两点函数，W_A=sum_{z in A} w_z，W=sum_z w_z，V=mu_G(M_w^2)>0。原概率是
\[
 \pi_w(a,b)=\frac{w_aw_bG_{ab}}V,\qquad
 P=\pi_w(a,b)\pi_w(x,y)P_G^{a\triangle b,\varnothing}.
 \tag{RPC1}
\]
两个 prior 都是原 ordered prior，重复物理 marks 不删；只有 source boundary 用对称差。给定生成对，第一 current 源为 a triangle b，第二 current 独立且为初始 vacuum。目标对不 source 任一 current。K 为原 n_1+n_2 完整正支撑中含 a 的 raw 分量，含 b，并保留 marked singleton。实际临界应用采用 BCR 的完整根合同，不凭无限图的局部奇偶性另行推断连接。

原 nominal synchronous two-parity NS 走到真正 ordinary completion，proper prospective target-separating answer 仍按原规则排除。完整整数记录为 beta，coarse parity record 为 bar beta；H_par=sigma(bar beta,x,y)。原 E=A_{bar beta} union V(F) 包括 queried-zero endpoints 与 isolates。BCR2–3 保留的两个选择器为
\[
 \begin{aligned}
 d_k&=1_{\{k<\nu\}}(L_k-L_{k+1}),\\
 \omega_k&=\begin{cases}(m_k^{\rm aux}-M_{0,k})_+/m_k^{\rm aux},&m_k^{\rm aux}>0,\\0,&m_k^{\rm aux}=0,\end{cases}\\
 j^\chi&=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}=\sum_k d_k\gamma_k\chi_k\omega_k,\qquad
 0\le j^{\min}\le j^\chi\le1_{A_s}\xi\le B.
 \end{aligned}
 \tag{RPC2}
\]
cap、guard、late restriction、retained masks、corridor A_s 和积分后的 hit rate 均为 BCR3 原合同。B 为该 corridor 已指定的固定 bound；若在一个应用中只有 B_R，下文的有限尺度界保留它，不自动称统一常数。d_k 是实际回答后的 decrement，不换成 predictable compensator。这里不需要额外断言每一个未使用的原始项的符号，后文只用指定 j 的已证非负性。

BCR3 的理由是：原 first-current 与 shifted source 的 answer magnitude 因子相消，second-current 的共同因子也相消，指定 ratios、masks 与 rates 因而为 H_par 可测。这不把 live prefix 的第二 residual source 置零，不涵盖一般 integer-sensitive actual attachment 密度。j 表示 RPC2 中任一个选择器及其已准许 H_par restrictions。

有限图先保留固定正单位 lambda。实际临界源始终为 w_R(z)=exp(-|z|_2^2/(2R^2))，R>=1，并用原 lambda_{B,R}=sum_z w_R(z)G(0,z)、原 V_R；绝不改用 V_R/W_R。对指定 deterministic pool gates 0<Lambda_R<=infinity，写
\[
 Z_R^\Lambda=\frac{j_RW_E}{\lambda_{B,R}}
       1_{\{W_E\le\Lambda_R\lambda_{B,R}\}},\qquad
 \Theta_R^\Lambda(D)=E_{P_R}[Z_R^\Lambda\mid K=D].
 \tag{RPC3}
\]
有限图公式将下标 R 和 lambda_B 相应替换为 w、lambda。所有权重不按 m=E_P j 归一。固定 R 时 0<=Z_R^Lambda<=B W_R/lambda_{B,R}；有限 gate 另有 Z_R^Lambda<=B Lambda_R。

完整字段 Kscript 保存 K 的全部有限顶点、两份全部内部整数、所有原跨边双零与四 marks。BCR5 的重建证明说明 Z、Z_L 为 Kscript 可测，并在这个字段下给外部 P_{G\K}^0 tensor P_{G\K}^0。外部条件 law 只依赖顶点集 K；j 本身仍依赖内部数据和 marks。

## 3. 原条件 law 的精确内部权重

固定非空顶点集 D。记 C_D(a,b) 为 D 内两份非负整数 current m_1,m_2，其 boundaries 为 (a triangle b,empty)、union 连通覆盖 D；全部原跨边计数设为双零。singleton 两零 currents 允许。记
\(u_D(m)=\prod_{e\in E(D)}J^{m_e}/m_e!\)，并令 Z_A(H) 为有限图 H 的 current partition function。

BCR24–25 已证明生成 prior 的一次源消去：
\[
 \frac{w_aw_bG_{ab}}V\frac{w_G(n_1)}{Z_{a\triangle b}(G)}
           \frac{w_G(n_2)}{Z_0(G)}
 =\frac{w_aw_b}{VZ_0(G)^2}w_G(n_1)w_G(n_2).
 \tag{RPC4}
\]
这是 Z_{a triangle b}(G)=G_ab Z_0(G) 的直接代入，对 a=b 也成立。target prior pi_w(x,y) 原样保留。

定义有限图正数 p_0^G(D)=Z_0(G\D)^2/Z_0(G)^2。对每一个允许的内部 specification，外部两 vacuum 权重求和后得到
\[
 P(a,b,x,y,K=D,n_i|_{E(D)}=m_i)
 =\frac{p_0^G(D)}V\,w_aw_bu_D(m_1)u_D(m_2)\pi_w(x,y).
 \tag{RPC5}
\]
这是 BCR 的 finite-graph disintegration 的逐 specification 形式。K=D 事件实际固定的是跨边双零，内部 m_i 仍原样存在。

为了在临界无限图中不写 partition quotient，令 I(D) 为所有至少一个端点在 D 的原边，包括内部边。有限图也有
\[
 p_0^G(D)
 =P_G^{0,0}\{n_1(e)=n_2(e)=0\text{ for all }e\in I(D)\},\qquad
 e^{-2J|I(D)|}\le p_0^G(D)\le1.
 \tag{RPC6}
\]
事件概率的等号来自两个 vacuum 权重在 I(D) 双零后的直接求和；孤立顶点对 current partition function 的因子为一。固定有限 incident set 的正下界采用 BCR §9 的已审 fixed-hole 合同。它不是对 growing random hole 的统一常数。RPC6 中的 vacuum 全零事件只是识别共同归一因子；没有把 RPC5 中的 sourced current 或根内部 m_i 改成零。

### 3.1 固定源到原临界 law；不使用 j_n 收敛

在 Z^3 的原临界自由态上，D 固定有限，I(D) 也固定有限。用已有固定源 current cylinder convergence，RPC6 的有限体积概率收敛到
\(p_0(D)=P^{0,0}\{n_i|_{I(D)}=0\}\ge e^{-2\beta_c|I(D)|}>0\)。这是一个已构造原 vacuum law 中的有限 cylinder 概率。

具体核对 RPC5 的 passage：固定 a,b in D 和一个允许 m_1,m_2，令 A(D,m) 为内部恰取这些整数且跨边双零的 finite cylinder。在足够大的自由体积 L 中，RPC4 给
\[
 G_L(a,b)P_L^{a\triangle b,0}(A(D,m))
    =p_0^L(D)u_D(m_1)u_D(m_2).
\]
两点函数和该固定源 cylinder 概率各自按 BCR §9 的 credited construction 收敛，故同一等式在临界原固定源 law 成立。此时才乘已经构造的原 generating prior w_R(a)w_R(b)G(a,b)/V_R 与独立的完整原 target prior pi_R(x,y)。因此
\[
 P_R(a,b,x,y,K=D,n_i|_{E(D)}=m_i)
 =\frac{p_0(D)}{V_R}\,w_R(a)w_R(b)u_D(m_1)u_D(m_2)\pi_R(x,y).
 \tag{RPC7}
\]
上式没有在无限图上定义 partition quotient，也没有令 growing source cutoff 与 graph cutoff 互换；每个 fixed-mark sector 先成立，再在已恢复完整 source 的原混合律中乘其真实 prior。允许的 connected m 加跨边双零本身已经使 K=D，这个 specification 是 cylinder；完整 K 几乎处处有限和所有 K 的总质量一仍依靠 BCR 的完整组件合同，不能由这些局部等式单独推出。

对固定 D，a,b 只在有限集内，内部整数为可数族，target prior 的全部 ordered sum 为一。Tonelli 因而给
\[
 P_{K,R}(D)=\frac{p_0(D)}{V_R}\mathcal A^{\rm conn}_{D,R},\qquad
 \mathcal A^{\rm conn}_{D,R}
 =\sum_{a,b\in D}w_R(a)w_R(b)
   \sum_{(m_1,m_2)\in C_D(a,b)}u_D(m_1)u_D(m_2).
 \tag{RPC8}
\]
该局部和有限：去掉 source 与 connectivity 限制后由有限边上的指数和支配。若 G[D] 连通且 D 有正源顶点，取该顶点为 a=b，用某条 spanning tree 的正偶数边连通 D，得到严格正项。因此有限图和原临界 Gaussian 下的这些 D 都有正原概率。非连通 D 或全零源 D 不会成为 supported root，不对其条件概率作除法。

先有 RPC7 的原条件输入 law，再评价临界原算法的 j_R。这一顺序不要求 j_L、cap、guard 或 hitting boundary 随自由体积收敛。主回复曾使用“同一 D 内正参考 atom 的概率比”解释同一通行；这里将共同因子进一步明写为 p_0(D)，避免以未说明的条件分母代替它。两种说明都不对算法取有限体积极限。

## 4. 固定内部奇偶与真正的连通条件

对 a,b in D，令 E_D(a,b) 是两份内部 bits eta=(eta_1,eta_2)，其 boundaries 分别为 a triangle b 与 empty。定义
\[
 \varphi_J(0)=\cosh J,\quad\varphi_J(1)=\sinh J,\qquad
 A_D(\eta)=\prod_{e\in E(D)}\varphi_J(\eta_1(e))\varphi_J(\eta_2(e)).
 \tag{RPC9}
\]
这里 eta_i(e)=m_i(e) mod 2；两份都为 odd 的边仍强制 union positive，不能用 eta_1 XOR eta_2 判断正支撑。

固定允许 eta 后，source constraint 已完全由 eta 支付。仅将该 parity class 的内部 factorial 和除以 A_D(eta)，得到参考计数概率
\[
 \mathsf M_{D,\eta}(m_1,m_2)
   =A_D(\eta)^{-1}u_D(m_1)u_D(m_2)
           1_{\{m_i\bmod2=\eta_i\}}.
\]
它尚未施加 union-connected 事件，也不是原 P 条件于 K=D 的 law。其各边两计数独立地按规定奇偶取值。若 eta_1(e)=eta_2(e)=0，则
\[
 \mathsf M_{D,\eta}(m_1(e)=m_2(e)=0)=\cosh^{-2}J,\qquad
 p_{\rm ee}:=\mathsf M_{D,\eta}(m_1(e)+m_2(e)>0)=\tanh^2J.
 \tag{RPC10}
\]
若任一 eta_i(e)=1，该边必为正。令 O_eta 为这批强制正边，令 r_D^conn(eta) 为 O_eta 加上其余 double-even 边的独立 Ber(p_ee) 正支撑后连通覆盖 D 的概率。于是
\[
 \sum_{\substack{(m_1,m_2)\in C_D(a,b)\\m_i\bmod2=\eta_i}}
             u_D(m_1)u_D(m_2)
       = A_D(\eta)r_D^{\rm conn}(\eta).
 \tag{RPC11}
\]
证明只用同一 parity class 的总 factorial 权重 A_D，乘该归一化类中 union-connected 事件的真实概率。所有项非负。没有数学枚举程序，也没有改变 current 支撑或丢弃正偶数计数。

p_ee 的数值与旧 genuine queried padding 的 p_D 相同，但 RPC10 在此是对完整内部整数和的直接求和。它不把 H_par 下的独立性提升到 K=D 条件下。条件后的内部 bits 要受连通事件限制，通常不独立。它们也不是物理 augmentation 的 p_1=1-exp(-2J) 或双自旋局部构造的 p_2=1-exp(-4J) coins。

## 5. 指定 j 的精确条件期望

定义正的有限局部归一因子及参考概率
\[
 \begin{aligned}
 \mathcal A_{D,R}
 &=\sum_{a,b\in D}w_R(a)w_R(b)
       \sum_{\eta\in E_D(a,b)}A_D(\eta),\\
 \nu_{D,R}(a,b,\eta,x,y)
 &=\frac{w_R(a)w_R(b)A_D(\eta)\pi_R(x,y)}{\mathcal A_{D,R}},
       \qquad\eta\in E_D(a,b).
 \end{aligned}
 \tag{RPC12}
\]
零 source 项自然为零；supported D 上 A_{D,R}>0。该概率的目标对仍是完整原 pi_R，未被截到 D。生成 marks 与内部 parity 相关，不把它们取成独立端点。nu 只是聚合和的参考概率，不是替代原 P 的 law；本文不会在 nu 下调用原 P 的未证明矩或 IRM 质量合同。

给定 D,a,b,eta,x,y，用原图、原 query order、原 marks 和双零跨边重建 coarse trajectory。若查询留在 D，回答奇偶由 eta 给出；若查询跨出 D，两个回答均为零。BCR2–3 的 parity trajectory、specified ratios/masks/rates 决定 j 和 E。内部 positive even magnitudes 不进入这些两个指定 j，也不进入 coarse E；完整 integer record 本身仍可不同。

因此存在由这些数据决定的非负函数
\(X_R^\Lambda(D;a,b,\eta,x,y)=j_R W_E/\lambda_{B,R}\,1_{\{W_E\le\Lambda_R\lambda_{B,R}\}}\)。原 j 的 correlation ratios、cap、guard、hit rate 及 proper flags 始终按原 G 与原 source experiment 评价，绝非在 induced D 上重跑一个新算法。即使 x 或 y 在 D 外，也照原 target prior 和原图参与这些计算。

由 RPC7–12，条件于 K=D 后，保留 marks 与内部 parity 的 law 恰为 nu_{D,R} 乘 r_D^conn 再归一。因此
\[
 \boxed{\quad
 \Theta_R^\Lambda(D)
   =\frac{E_{\nu_{D,R}}[r_D^{\rm conn}(\eta)X_R^\Lambda]}
          {E_{\nu_{D,R}}r_D^{\rm conn}(\eta)},\qquad
 \mathcal A^{\rm conn}_{D,R}
     =\mathcal A_{D,R}E_{\nu_{D,R}}r_D^{\rm conn}(\eta).
 \quad}
 \tag{RPC13}
\]
共同的 p_0(D)/V_R 只在这个实际条件比值中相消；恢复外层 P_K 时必须乘回其真实质量。r_D^conn 不依赖 x,y，因此未加选择的条件输入 law 中，target pair 在给定 K 后仍按原 pi_R 独立于内部生成数据。真实 X 可以依赖 targets，分子中的联合 target 平均不能由 E_P j 或某个独立抽样率替代。此公式消去无限整数和所需的关键是 BCR3 的指定奇偶可测性；一般 actual attachment 密度不能自动套用该 X。

## 6. 正支持与大小费用

令 n_D(eta) 为 (D,O_eta) 的分量数，包括 isolates。收缩这些分量，因 G[D] 连通，所得商图有一棵 spanning tree。取它的 n_D(eta)-1 条原边；每条都在 O_eta 外，故为 double-even。令这些边全部为正即足以连通，其他边不需强制关闭。由 RPC10 的条件前独立性，
\[
 1\ge r_D^{\rm conn}(\eta)
   \ge p_{\rm ee}^{\,n_D(\eta)-1}
   \ge p_{\rm ee}^{\,|D|-1}>0.
 \tag{RPC14}
\]
若 O_eta 已连通则 n_D=1、r_D^conn=1；singleton 也按此约定。这个 spanning-tree argument 不要求商图是简单图。全条件 law 中的支撑 bits 不被独立重抽。

RPC13 的分母在 [p_ee^{|D|-1},1] 中。对同一个非负 X，得到
\[
 \begin{split}
 \Theta_R^\Lambda(D)
 &\ge E_{\nu_{D,R}}[p_{\rm ee}^{\,n_D(\eta)-1}X_R^\Lambda]
 \ge p_{\rm ee}^{\,|D|-1}E_{\nu_{D,R}}X_R^\Lambda,\\
 \Theta_R^\Lambda(D)
 &\le p_{\rm ee}^{\,1-|D|}E_{\nu_{D,R}}X_R^\Lambda.
 \end{split}
 \tag{RPC15}
\]
第一行用分母<=1，第二行用分母>=p_ee^{|D|-1} 且 r_D^conn<=1。另始终保留 Theta<=B W_R/lambda_{B,R} 和有限 gate 时的 B Lambda_R。没有将指数费用称作尺度一致常数。

同样，固定 supported D 上 r_D^conn 对所有参考支撑严格正，故
\[
 \Theta_R^\Lambda(D)>0
 \quad\Longleftrightarrow\quad
 \nu_{D,R}\{X_R^\Lambda>0\}>0.
 \tag{RPC16}
\]
这是原选择器的精确条件支持，不是新 IRM 保留定理。它不为 cap、corridor、proper exclusion、hit rate 或 pool gate 生成一个正项，也不提供其条件质量下界。nu 与 conn-tilted law 等价只能保留零集合，不能免费保留数量级。

## 7. 原外部核和实际联合积分

仅在本段需要实际图输出的联合概率：记 hat P_R 为原 P_R 后接同一个原完整物理核 K_G 的 joint law，其 currents/marks 边缘仍为 P_R。Omega_out 是原 colors/coins 所给图限制到 G\\K 的外部边图，先不经 K 合并其分量；这正是 BCR5 的 restricted exterior kernel 所给的图。它不是另一次 ordinary FK 抽样，也没有作为新观察字段交给 observer。

BCR5 的完整字段条件化已经证明：对非负或有界的真实外部函数 f，先在 Kscript 下积分，再只按 K 条件化，得
\[
 E_{\widehat P_R}[Z_R^\Lambda f(K,\Omega_{\rm out})\mid K]
 =\Theta_R^\Lambda(K)
       E_{\mathcal B_{G\setminus K}^{\Omega}}f(K,\Omega).
 \tag{RPC17}
\]
这是旧 BCR factorization 的使用。原 j 不会在同一个 K 下另改外部 kernel；它通过 Theta 改变 K 的权重。此式没有把 Kscript 与 H_par 认作同一字段，没有宣称内部 eta 与 K 独立。外部 physical q、augmentation 和两份原 Gaussian records 均不重置。

为保持实际目标，沿用 [BCO8、12][BCO] 的 cut 定义：对两个不同完整外部分量 C,C'，c_Omega(C,C') 是仅由未着色图决定、分离它们的完整分量有限顶点并集在 H=G\D 中的最小 cut 边数。计 H 中的边，不计跨回已删根的边。完整组件有限性、可测选择和真实外部 law 均归 BCO 的已审合同。设 D_partial(D,Omega) 为触及原根外边界的有限批完整分量，写
\[
 g_{R,t}(D)=\frac1{V_R}
 E_{\mathcal B_{G\setminus D}^{\Omega}}
 \sum_{\substack{C<C'\\C,C'\in\mathcal D_\partial}}
 W_CW_{C'}1_{\{c_\Omega(C,C')\le t\}},\qquad t\ge0.
 \tag{RPC18}
\]
0<=g_{R,t}(D)<=W_R^2/(2V_R)，无序 pair 只计一次。外部 cut c_Omega、内部 component count n_D(eta)、pool gate Lambda_R 是三种不同对象。

由 RPC15、17 和 BCO12 的原积分，
\[
 \begin{aligned}
 \mathcal U_R^{\Lambda_R}(t)
 &=E_{P_{K,R}}[\Theta_R^\Lambda(K)g_{R,t}(K)]\\
 &\ge E_{P_{K,R}}\!\left[g_{R,t}(K)
       E_{\nu_{K,R}}(p_{\rm ee}^{\,n_K(\eta)-1}X_R^\Lambda)\right].
 \end{aligned}
 \tag{RPC19}
\]
这是真实联合目标的一条带明确物理整数连通费用的下界，不是将两个有相关性的均值相乘。外层 P_K 保留原生成 prior 与完整 current 法，内层 target prior 仍为 pi_R；lambda_B、V_R、W_E 也没有更换。

为核对没有新分母，可将同一未归一积分写成
\[
 \mathcal U_R^{\Lambda_R}(t)
 =\sum_D\frac{p_0(D)\mathcal A_{D,R}}{V_R}
       g_{R,t}(D)E_{\nu_{D,R}}[r_D^{\rm conn}(\eta)X_R^\Lambda].
 \tag{RPC20}
\]
其中 D 为 supported finite root sets。条件式中的 E_nu r_D 分母在 P_K(D) 乘回后恰好相消，而原 V_R 不能消去；g 内另有一个 V_R，target prior 也各有其原 normalizer。p_0(D) 在无限图是 RPC6–7 的真实有限-cylinder vacuum 概率，不是无限 partition quotient。

固定 R 的 B W_R/lambda_B 和 W_R^2/(2V_R) 界、所有和的非负性，足以对原 countable root/mark/parity sums 用 Tonelli。这里不凭裸 local convergence 传一个无界新 observer；原 complete law 已在 RPC7 之前构造。之后任何尺度族都保留其原 j_R、deterministic gates 和实际费用，不能假定一个族与别的 Binder 或 record 族有交集。

若以后实际证明 RPC19 右端具有所需正尺度下界，能进入的 pool 比较仍只是 BCO15 的既有同-selector、同-gate 结论
\[
 \mathcal J_R^{\Lambda_R}
 \ge p_{\rm D}^2p_1^2\ell_{\beta_c}(t)
                       \mathcal U_R^{\Lambda_R}(t),\qquad
 \ell_J(t)=(1+e^{2Jt})^{-1}.
 \tag{RPC21, credited BCO15}
\]
这里 p_D=tanh^2(beta_c)，p_1=1-exp(-2 beta_c)。RPC21 是旧成果归属提示，不是新 Gaussian projection 定理；原完整物理核及 lambda_B V_R W_E denominator、原 alpha_R 与 unit noise 均保留。一般非奇偶 actual attachment 密度没有因此获得 BCR3 的 padding 合同。BCO 的充分下界不能反用作整个 pool 的上界。

## 8. 实际零分支与尚未付清的变量

一个确切支持边界是 D={v}。正 prior 迫使 a=b=v，内部无边且两 currents 均零。原两 source charge sets 初始为空，nominal ordinary NS 立即完成，没有 answered index；BCR3 两个和均为零，故对全部合法 gates
\[
 j^\chi=j^{\min}=0,\qquad \Theta_R^\Lambda(\{v\})=0.
 \tag{RPC22}
\]
外部未读 currents 不改变这个 empty-charge trace。这个结论从原算法约定与 RPC2 直接得到；不需要为外部另造条件颜色样本。它说明真实 selector 不在每个 supported K 上正，并非实际积分的尺度反例。

对于一般 D，RPC16 仍要求真实 X>0 的参考支撑。已有上界 j<=B 和全局 E_Pj>0 不提供这个事件在指定 D 中的质量。尤其 j^min 保留其原 omega_k，不把它删去以继承 j^chi 的任何未证正性。所有 gates、late 与 retained restrictions 原样保留。

RPC14–15 的 p_ee^{n_D-1} 是大小费用。K 几乎处处有限不意味着 n_D 在选中根上统一有界；原有限 cap 控制的对象也没有在本稿变成完整未读根的顶点数。即使某个 D 上支持为正，也没有获得与 R、D、marks 或原稀有历史无关的条件下界。

真正仍缺三项联合信息：实际合格奇偶质量及原 W_E/lambda_B 因子；它所在内部连通费用的控制；这些项在真实 P_{K,R} 下与 g_{R,t}(K) 或真实多分量色散核的重合。本文没有用未选择方差下界、任意 root 矩或一个新的独立 source law 来替换这些变量。没有声称原固定有限割正质量已付，亦没有声称这种正质量在数学上不可能。

所有 zero-source 项为零；不对 P_K(D)=0 条件 atom、m=E_Pj=0 或 empty pair sum 作除法。B=0 时所有实际加权量为零。参考概率的正归一化来自 supported finite D 的非零 source 和有限 J；不是对 actual selected mass 的归一化。无新增观察信息，alpha_R=0 时不主张正观察信号。

## 9. 归属、形成及完整审查范围

直接依赖是 BCR 的主稿/完整审稿，以及 BCO 的主稿/完整审稿；四件 exact copies 随本稿保存。BCR3、5、24–25 和 §9 负责实际奇偶可测选择器、完整根重建、两原 priors、源消去及临界 fixed-hole construction。BCR 的 SP/CFK/RPF/LH/IRM 等 ancestry 按它的明确合同沿用，不把 BCR 审者的深层阅读转给本作者。BCO8、12、15 负责原 fixed-cut 量的定义、实际权重与指定 padding 下的已有响应比较。

本作者也是 BCO 的作者，并已亲自完整接收其 occupation 非作者审稿；这不是本候选的独立票。本轮新计算是 RPC9–16 的精确内部奇偶/连通重加权、明确支持与大小费用，以及 RPC19–20 对既有实际边界目标的接入。RPC6–8 将 BCR 的旧归一因子在 critical passage 中明写为固定真空 cylinder 概率；其 fixed-hole 正性和 complete-root 构造仍归旧源。有限 factorial 奇偶分拆、spanning tree 与 Tonelli 是通用工具，不单独声称新发现。

首次有界探索在 10:58:53 UTC 开始；11:05:24 UTC 已完成当时两个 BCR 对象的身份复核，随后向 root 交付完整手工研究回复。Root 此前只问具体非回避接口，之后要求独立成稿并指出需保留的范围；没有给出新证明步骤。正文撰写阶段对 fixed-hole 共同因子的明确识别由本作者自行完成，不回写原研究回复或任何旧冻结来源。预定审者 root 在作者冻结前已收到该研究回复，所以不作主题盲审或冻结前零接触声明；收到作者推导本身不构成证明贡献，实际审查角色仍由其本人记录。没有向预定审者之外另发未冻结推导，也不预记 root 已完整阅读、接受或审查本稿。

请求完整非作者审查覆盖 RPC1–22 及全部未编号证明，特别是：原 K 与三个信息字段；specified j 的 parity 可测性与原图评估；生成 prior 只消一次、target 完整保留；p_0(D) 的 cylinder 含义；无需 j_L 收敛的 fixed-source 通行；double-odd 强制正、double-even 独立仅在 connectivity 条件之前；r_D^conn 与 n_D 费用；零支撑/零质量和 singleton；真实 P_K、lambda_B、外部 g 的完整联合积分；旧 BCO 下界方向和未付尺度界。

本候选尚无独审。原 attachment 选择下的尺度一致联合正质量、原 allocation kappa、native comparison、Binder floor、固定纯幂指数、唯一 full-mesh 非高斯 tempered 场、全部 Schwartz 混合矩、OS/clustering 及完整 Möbius/SCT 协变仍未解决。原题 **OPEN**。全程数学程序、枚举、模拟、CAS、formal checker、received-helper 代码体读取/执行/import、Git CLI、远端写入与旧冻结/同行修改均为零；仅自写文本与元数据工具。

[BCR]: sources/BCR-main.md
[BCR-R]: sources/BCR-review.md
[BCO]: sources/BCO-main.md
[BCO-R]: sources/BCO-review.md
