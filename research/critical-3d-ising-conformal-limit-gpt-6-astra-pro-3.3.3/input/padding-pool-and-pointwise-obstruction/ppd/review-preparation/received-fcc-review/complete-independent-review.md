# FCC-v1 完整独立非作者审查

审查者：**/root/main_frontier_audit**。候选新证明作者：**/root/selected_spin_route**。日期：2026-10-12 UTC。Root 在本候选中是协调者、来源定位者和唯一发布者；不是 FCC 新有限分解的共同作者。本报告只给精确 FCC-v1 一个完整审查结论。

## 0. 结论、精确对象与独立身份

**结论：PASS within stated scope。必改项 0，未解决阻塞 0，候选数学修补 0。** 本结论覆盖 FCC1–29、全部未编号论证、十组请求、实际原完成测度、同池信息字段、有限及 critical 通行、所有常数与限序。它不支付终端池四分量质量下界，不证明 native surplus，也不解决原题。

被审主文是 [augmentation-certificate-decay-and-four-component-pool-response.md](received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md)，**25,935 B / 301 LF / 0 CR**，SHA256 **87df3bba44528c8fd59e8b8869d4f9fbc03f65b89ef89d8d695c7d22407d0a1e**，Git blob **09b9d37763014f644685a5c5b5d214c4178e4ace**。作者 [fcc-freeze.json](received-fcc/fcc-freeze.json) 为 **11,501 B / 381 LF**，SHA256 **53636ec53ffc3f69f36a94a0dcc3fb69e4179a064afbf7c893de079918155723**，blob **2702fcf7de0bd10f079489655f1a0d9b6e730522**，绑定 41 件。

正式交付还包括单独冻结的 [来源澄清](received-clarification/selected-source-clarification.md)（23 LF，SHA256 **7704085f905bc8e82d0a4802ba68ee3f4e58bccde0b46094d79225128509aa84**）与 [MPC 作者实际接受](received-mpc-acceptance/selected-author-acceptance.md)（15 LF）。前者纠正 CFK review 的文字计数和 Gaussian 上界的定位；不改变任何数学公式。后者记录 MPC 已有那一个独立审查的接受；不增加 FCC 或 MPC 票。两包各自的 2 bound 和 freeze 均保留原字节。

我的 FCC 旧来源准备于 **2026-10-12T02:01:36.891557+00:00** 冻结，39 bound，freeze SHA256 **81e6d22d32a7d1ee3a879156a16e67405258a77ed8751e71963079c3ae95239e**。其后 root 实际接受准备并正式交付候选，我才首次读 FCC 公式与正文。第一遍全读范围是 1–105、106–205、206–301；随后又回查了正文和控制性来源。正式消息和精确第一曝光的墙钟没有另作仪器记录；本目录创建、复制或作者更早冻结的时刻都不冒充该时刻。

准备前已知主题是 augmentation、raw-current 证书和同池实际物理响应，因此**不宣称话题盲审**。我此前是 MPC、QAC、ACM、MSB 的非作者 reviewer；SSG、CMS 及更早合同是我实际完整读过的来源。我没有在 FCC 准备前取得它的新公式，也没有提供 FCC5–7 或 FCC17–21 的新证明。本报告的展开是核查原稿已有完整论证，没有补入一项为成立所必需的新引理。

## 1. 原实验与条件化合同——FCC1–3

原测度 \(\mathbf P\) 是四个物理标记及两条原电流的联合概率：生成有序对和独立目标有序对都用 \(\pi_w(a,b)=w_aw_bG_{ab}/V\)，生成电流的边界是 \((a\triangle b,\varnothing)\)。只有边界采用对称差；物理重复标签、对角项和零先验项都保留。这里没有一个重新归一化的四源先验。

原 nominal NS 按原合同运行，proper stop 与其排除的 prospective target-separating answer 不变；之后是原 \(P\) 的 ordinary continuation。完整记录 \(\beta\) 包括原标记、两色真实整数答案及查询边集。旧 IH/OC、NFK、SSG5–8 给定支持上的完整记录后，剩余电流在 \(H_\beta\) 上独立且边界为空；但物理核的参数仍是
\[
N=z_1+z_2+m_1+m_2
\]
及原图、原耦合。因此 FCC1 与旧 NPF 完整终端池 \(E_\beta=A_\beta\cup V(F_\beta)\) 一致。不能把这个积分核换成 \(K_{H_\beta}(m_1+m_2)\) 的 fresh 双自旋律。

对一般 current-measurable \(j\)，完整原 current/mark data 给定以后，\(j\) 已固定，附加物理核不变。仅给较粗记录时，实际 selected 后验必须保留
\[
\frac{E_{\mathbf P}[jK_{\mathcal G}(N;\cdot)\mid\beta]}{E_{\mathbf P}[j\mid\beta]}
\]
及正分母限定。只有 record-measurable \(j\) 才能在该条件化中消去这个权重。原稿明确维持这个区别，没有从普通 vacuum 剩余电流错误推出 selected 剩余独立。

OC/LH 的 \(j\) 是实际非负 answered decrements 的完成后加权和。归一化辅助 hit 核解积分只产生 \([0,1]\) 中的因子；telescoping 给 \(j\le\mathbf1_A\xi\)。本稿只对实际 \(j\le B\) 的部分使用固定 \(B\)，没有把整个先验上的 \(\xi\) 说成有统一上界，也没有移到 predictable compensator。普通 residual bubble/loss 的更窄 record-measurable 合同不是 FCC 衰减证明偷偷使用的前提。

固定真实 \(N\) 后，完整 raw components 得独立公平 \(q_i\)，原独立边币的参数为 \(1-e^{-2J_e}\)，只在 \(q\) 相同处保留；完整增广分量再得独立公平 \(\epsilon_D\)，两副本为 \(\epsilon_D,q_D\epsilon_D\)。这是 CFK/NFK/SSG 的同一个核。它的参数与 single-current attachment 的 \(1-e^{-J_e}\)、以及 base two-spin FK 的 \(1-e^{-4J_e}\) 分属不同步骤。

条件于 \(q,\Omega\)，第一副本的二阶矩是 \(\sum_D A_D^2\)。所以 FCC2 的 \(A_N=E_NS_\Omega=E_N(M_w^1)^2\) 无缺失均值项。增广只合并非负质量，故 \(C_N\le A_N\le W^2\)。展开增广分量质量给
\[
A_N-C_N=\sum_i a_i\sum_{j\ne i}a_jP_{ij}=\sum_i a_id_i.
\]
连接要求 \(q_i=q_j\)，于是 \(0\le P_{ij}\le1/2\)。FCC3 已含有序端点的双计数，不需要再给该等式乘二。

## 2. 整个 CMS 右侧及 \(8CA-3C^2\)——FCC4–7

我在本 phase 重新全文读了 CMS 主文 233 LF 和完整 review 207 LF，并核对 CMS10。FCC4 的 \(C_N^2+4J_N+4T_N\) 正是它的**整个显式右侧**。CMS 用一阶分量色 Walsh 系数及保留的一部分第一自旋条件方差证明 \(L_N\le V^2E_NU^2\)；它没有断言等号。来源的 full-\(N\) 定理容许 current-only 非负 \(j\)，另一个 ordinary bubble/loss corollary 的 record-measurability 没有混入此处。

独立重算 FCC6：\(a_i^2+a_j^2-a_ia_j=(a_i-a_j)^2+a_ia_j\ge0\)。去掉负的最后一项后，\(P_{ij}=P_{ji}\) 给
\[
J_N\le\sum_{i<j}P_{ij}(a_i^3a_j+a_ia_j^3)
=\sum_i a_i^3d_i\le C_N\sum_i a_id_i=C_N(A_N-C_N).
\]
最后的不等式逐项用 \(a_i^2\le C_N\)；没有把两端点收集漏算一半。

再独立重算 FCC7。令 \(s_i(\Omega)=A_{\Omega(K_i)}-a_i\ge0\)，则 \(d_i=E_Ns_i\)。条件 Jensen 和分量分组给
\[
\begin{aligned}
T_N&\le E_N\sum_i a_i^2s_i^2
\le E_N\sum_D A_D^2\sum_{i\subset D}a_i^2\\
&\le C_NE_N\sum_D A_D^2=C_NA_N.
\end{aligned}
\]
所有 \(a_i\) 在此核条件化下固定，最后抽出的 \(C_N\) 合法。代回后
\[
L_N\le C_N^2+4C_N(A_N-C_N)+4C_NA_N=8C_NA_N-3C_N^2.
\]
\(A_N\ge C_N\) 也保证右边非负。零质量分量、isolates、没有跨分量增广以及单个承载全部质量的分量都被这些逐项式覆盖。证明没有假定 \(U^2\) 对边增广单调，也没有估计高阶 Walsh 系数的符号。

## 3. 真正的 critical 原电流输入——FCC8–9

我在本 phase 重新全文读 MPC 390 LF；其已有完整独立 review 298 LF 是我本人先前实际完成的另一份审查，身份重新核回。本稿冻结时称 MPC pending 是历史时点的真实披露。现在读入该固定证明及实际作者接受不改变旧文，也不自动给 FCC 一个 verdict。

MPC 的 raw 衰减有三个不能省略的环节。第一，有限图的可区分 current links 上 switching 给
\[
Z^{a\triangle b}Z^{\varnothing}P^{a\triangle b,\varnothing}(x\leftrightarrow y)
=Z^{a\triangle b\triangle x\triangle y}Z^{x\triangle y}.
\]
\(x=y\) 时切换路径为空、连接事件确定；\(a=b\) 及跨对重复也都用同一个对称差式。支持上除以 \(G_{ab}\) 后，乘**原**生成先验才消去该分母；独立目标先验在这个未 selected 的期望中积分为一。

第二，以上无限图连接等式不能靠 cylinder TV。CFK F15–16 只先构造指定的无限原电流局部律。其 typed base FK 非渗流合同，加上 \(\rho\) 的 \(L^2\) 控制与包含关系，给 F17–18 的 complete-component exit tail；固定 outer volume 极限在固定出口盒之后、出口盒增大之前。F19 再由有限完整分量及其闭边界的局部原子事件，取得生成标记、指定 roots 的**完整分量和两色内部整数**的联合 TV。

要抽出固定 \((a,b,x,y)\)，MPC 选择一个对 \(a,b\) 正的有限辅助 source，只用于 F19 的 sector extraction，并把 \(x,y\) 加到有限 root set。生成对恰为 \((a,b)\) 的概率收敛到正数：固定连通路径保证 \(G_{ab}>0\)，对角情形为一。限制到该事件再除以其概率，给原 \(P^{a\triangle b,\varnothing}\) 的完整分量 TV；条件电流律不依赖该辅助 source 的具体系数。连接是这个完整 record 的有界函数，因而真正通行。右侧只用局部二、四自旋相关，不需要新建一个无限四源电流。

此后才恢复原非负可和生成权重、观察点权重和原独立目标先验。CFK F21–23 的 fixed-source cutoff 保持原 normalizer 与完整 marked space；它不是重新选择终端先验。这个论证不声称 growing-\(R\) 的统一分量尾，也不把新停时从有限盒弱极限传过去。

第三，原无限状态中的恒等式和四点 pairing 上界给
\[
E_{\mathbf P}X_N\le\mathcal B_G(w_R)/V_R+2\lambda_R^2/V_R.
\]
两个 crossed pairings 保留。GM5 的原齐次 Gaussian 正谱比较是 \(F_x=(G*w_R)(x)\le F_0=\lambda_R\)；这是原协方差，不是随机剩余图上的比较。旧 SG 主文及完整 adoption review 的输入为实际 critical free state 上的 \(G(z)\le C/(1+|z|_\infty)\) 和所有整数 \(N\ge1\) 的 \(\chi_N\ge cN^{4/3}\)。取 \(\lfloor R\rfloor\) 并保留 cube 内 Gaussian 权重就给所有 real \(R\ge2\) 的 \(\lambda_R\ge c'R^{4/3}\)。

具体地，固定 \(B_L\)，\(\varepsilon_L=\sup_{z\notin B_L}G(z)\to0\)。SSG31 的 \(V\ge c_G\lambda W\) 给
\[
\mathcal B_G(w)/V\le |B_L|/(c_G\lambda)+\varepsilon_L,
\qquad \lambda^2/V\le\lambda/(c_GW),
\qquad \lambda/W\le |B_L|/W+\varepsilon_L.
\]
先 real \(R\to\infty\)，后 \(L\to\infty\)，两个比值都趋零。不是仅从另一个比值 \(V/W^2\to0\) 猜出结果，也没有缩到 dyadic、SQ 或 collapse 子族。MPC 原稿中的更明确 all-real rate 已完整读；FCC 没有把它扩大成一个新的 tail 或 growing-density 定理。

最后条件 CMS 下界与同核 Jensen 给 \(X_N^4\le(E_NU^2)^2\le E_NU^4\)。隐藏生成标记后的真实物理密度是 \(h_w\eta\)，\(\eta=\mu\otimes\mu\)，\(\|h_w\|_2\le\sqrt3\)。因此
\[
E_{\mathbf P}X_N^4\le\sqrt3(E_\eta U^8)^{1/2}\le105\sqrt3,
\quad
E_{\mathbf P}X_N^2\le(E_{\mathbf P}X_N)^{2/3}(E_{\mathbf P}X_N^4)^{1/3}\to0.
\]
副本独立只在 \(\eta\) 中使用。这里是 raw score 的四阶统一界和 \(L^1\)-到-\(L^2\) 插值，不是把 raw score 与物理 \(U\) 的分布等同。这完整支付 FCC9 所用输入。

## 4. 增广质量矩与完整证书衰减——FCC10–12

FCC10 是另一个二阶矩，不能误用 \(C_N\) 的四阶界替代。固定 \(N\) 条件 Jensen 确实给
\[
(A_N/V)^2\le E_N(M_w^1)^4/V^2.
\]
在原 \(\mathbf P\) 上平均，右侧成为 natural 第一物理副本的四阶矩。Cauchy 和同一 \(h_w\) 密度给
\[
E_{\mathbf P}Y_N^2\le\sqrt3(\mu M_w^8/V^4)^{1/2}\le\sqrt{315},
\]
因为非负源的 Wick ceiling 是 \(7!!=105\)。\(A_N\) 在 FCC2 未归一化，\(Y_N=A_N/V\) 才归一化，所有 \(V\) 次数吻合。

于是 FCC11 的常数是 \((315)^{1/4}\)，不是 \(\sqrt{315}\)：
\[
e_R=E_{\mathbf P}(X_NY_N)\le(E X_N^2)^{1/2}(E Y_N^2)^{1/2}
\le315^{1/4}(E X_N^2)^{1/2}\to0.
\]
对实际 \(0\le j\le B\)，FCC5 逐点给 FCC12：\(0\le E[jL_N]/V^2\le8B e_R\to0\)。这里不需要 \(\delta_R\to0\) 或正的 \(m\)，也没有在 \(h_w\) 未 selected 密度恒等式里先放入 \(j\)。结论针对完整 CMS10 显式下界，仍不能反转 \(L_N\le V^2E_NU^2\) 去上界真正物理矩。

## 5. 混合代数与平均后的系数符号——FCC13–16

固定全部 pre-color data 后，\(w,v,N\) 都是固定参数；即使 \(v\) 原先由记录或更多原 current data 选出，以下核平均仍合法。\(0\le v\le w\) 给 \(0\le b_i\le a_i\)。核参数始终是原 \(N\)，不是为 \(v\) 另抽一个生成 current。

对固定原增广币，\(f_{ij}=q_i\mathbf1_{i\leftrightarrow j}\) 对每个独立 bit 递增：plus 根只能获得 plus 路，minus 根只能失去 minus 路；根自身从 minus 变 plus 时数值从 \(\{-1,0\}\) 进入 \(\{0,1\}\)。这也包括另一端点和 \(i=j\)。全体反色不变连接而反转前因子，故均值为零。有限 product association 的归纳只用条件协方差和
\[
\tfrac14(E[f\mid+]-E[f\mid-])(E[g\mid+]-E[g\mid-])\ge0.
\]
因此所有重合或不重合 indices 的 \(E_qf_{ij}f_{kl}\ge0\)；再平均原币就是 FCC15。没有声称给定 \(\Omega\) 后 \(q\) 仍独立，也没有断言一次 realization 中的乘积总非负。

原 raw 分量在每个 \(\Omega\)-分量中同色，所以 \(f_{ij}=f_{ji}\) 且 FCC14 的 \(Q_a=\sum_Dq_DA_D^2\) 与双索引和完全相同。条件 \(\epsilon\) 展开是
\[
M_w^1M_w^2=Q_a+\sum_{D<E}(q_D+q_E)A_DA_E\epsilon_D\epsilon_E.
\]
不同无序对的乘积均值为零，即使共享一个端点；同一无序对给 \((q_D+q_E)^2=4\mathbf1_{q_D=q_E}\)。与 \(v\) 的展开相乘正好得到 FCC16。空色类和零 source masses 无额外项。

这个证明还给后文所需的**核平均混合多项式**对非负 source coefficients 的单调性。它不等于 signed magnetizations 的逐点单调，也不等于 current 或 augmentation edge association。

## 6. 四个不同 raw 分量的定义——FCC17

\(H_D=A_DB_D-c_D=\sum_{i\ne k\subset D}a_ib_k\ge0\)，\(c_D=\sum_{i\subset D}a_ib_i\)。第一部分把两个 off-diagonal 无序对限定成 disjoint；每个二次有序和含一对两次，因此乘积的系数正好是四。不能再乘四，也不能漏掉这一因子。

该部分的 \(i,j,k,l\) 确为四个不同 raw \(N\)-分量，增广后两个 pair 可以在同一个或不同的 \(\Omega\)-分量中。第二部分在不同 \(D,E\) 中各用 \(H\) 的两个不同 raw 分量，因此也有四个不同 raw 分量。所有系数在规定的原 \(q\) 平均后非负；第二部分的质量乘积本身非负。

这里的四个测试位置由质量展开产生，**不是重抽了一个四源先验**；它们更不是自动等于原生成/目标对或 LH 辅助 hit 的标记。原先验的物理标签仍可能重合；被拆分的是目标混合多项式中的 component-index coincidences。\(\mathcal R_N(w,v)\) 是原核与固定 pre-color source 的函数，没有添加 IIC 或 fresh law。

## 7. 每一项碰撞预算——FCC18–21

我将丢弃项分成原稿相同的三组，逐组核其非负性及常数。

第一组：写 \(Q_a=D_a+O_a\)、\(D_a=\sum_i a_i^2q_i\)。\(E D_aD_b=\sum_i a_i^2b_i^2\ge0\)，而 \(Q_aQ_b-O_aO_b\) 的其余平均单项由 FCC15 非负。因此 FCC19 的下界合法。其上界用
\[
E(Q_aQ_b-O_aO_b)=E(D_aQ_b+D_bQ_a-D_aD_b)
\le2C_NA_N,
\]
其中 \(|Q_b|\le\sum_D B_D^2\le S_\Omega\)、\(\sum_i b_i^2\le C_N\)。被减去的 \(E D_aD_b\) 已先证明非负；没有减一个未受控制的 signed quantity。

第二组：\(O_aO_b\) 的 ordered indices 满足 \(i\ne j,k\ne l\)。不在 FCC17 第一部分中的项，至少满足 \(i=k,i=l,j=k,j=l\) 之一。以 \(i=k\) 为例，
\[
f_{ij}f_{il}=\mathbf1_{\{K_j\leftrightarrow K_i,\ K_l\leftrightarrow K_i\}},
\quad a_ia_jb_ib_l\le a_i^2a_ja_l.
\]
其总额至多
\[
E_N\sum_i a_i^2\left(\sum_{j\ne i}a_j\mathbf1_{K_j\leftrightarrow K_i}\right)^2
\le C_NA_N.
\]
FCC20 的方括号恰是 \(A_{\Omega(K_i)}-a_i\)。其余三种 equality 分别换成共同端点并用 \(f_{ij}=f_{ji}\)，逐项得到同一预算。两个 equality 同时发生时被重复收费，但这些碰撞项非负，union 上界的过数无害。该组总成本是 \(4C_NA_N\)，包含同一无序 pair 与反序 pair。

第三组：令 \(P_D=A_DB_D\)，则
\[
P_DP_E-H_DH_E=c_DP_E+c_EP_D-c_Dc_E\ge0.
\]
\(B_D\le A_D\) 后舍弃负项并舍弃 same-color 限制，得到 FCC21 的上界。进一步
\[
\sum_{D<E}(c_DA_E^2+c_EA_D^2)
=\sum_D c_D(S_\Omega-A_D^2)\le C_NS_\Omega,
\]
因为 \(\sum_Dc_D\le\sum_i a_i^2=C_N\)。包含 \(\epsilon\)-variance 原来的四倍后，这一组是 \(4C_NA_N\)。

三组相加恰为 **\(2+4+4=10\)**，所以 FCC18 的两个方向都成立。\(v=0\) 时 \(\mathcal T=\mathcal R=0\)；\(v=w\) 时是 bulk 版本；少于四个 raw components 时 \(\mathcal R=0\)，上界仍由上述完整丢弃账支付。所有检验都是解析展开，没有有限 Ising 程序或枚举。

## 8. 原强度、实际观察池与精确混合响应——FCC22–25

观察者仅见原完整记录 \(\beta\) 及原 \(E_\beta\) 中两份 Gaussian records。\(v_\beta\) 在本节明确要求 record measurable 且 \(0\le v_\beta\le w\mathbf1_{E_\beta}\)；因此 FCC23 的系数能由许可信息计算。真实 raw partition、\(q\)、增广币和未揭示 current 都没有给观察者。

原强度一直是 \(s_R(z)=\alpha_Rw_R(z)/\lambda_R\)。令 \(A=\lambda W/\alpha\)，系数与信号相乘恰好是 \(v_z/\sqrt A\)，噪声系数平方和
\[
\rho_\beta=\sum_z v_z^2/(w_zW)\le\sum_z v_z/W\le1.
\]
给定 pre-noise data，两个 Gaussian 线性组合独立，方差同为 \(\rho_\beta\)。\(\rho=0\) 时 \(v=0,S_r=0\)，不除以零。这里没有按池、分量或 \(H_\beta\) 重新调整 \(\lambda,V,\alpha\)。

FCC24 的 \(\kappa_R\) 和 \(r_R^{(4)}\) 都对同一个原 \(\mathbf P\) 用同一个真实 \(j\) 积分，归一化都为 \(V^{-2}\)。逐点 FCC18 后再用 \(j\le B\)，正好给
\[
0\le\kappa_R-r_R^{(4)}\le10B E_{\mathbf P}(C_NA_N)/V^2=10B e_R\to0.
\]
这个 all-real fixed-\(B\) 比较不要求 \(j\) 只依赖记录；可观察 trial 则需要本文已加的 \(v\) record measurability。两种限制各用在恰当位置。

先条件化所有 spins，再积分独立中心噪声，得到
\[
\int US_1S_2\,d\mathfrak F
=\frac1{VA}E_{\mathbf P}[j\mathcal T_N(w,v_\beta)]
=k\kappa_R,
\qquad k=V/A.
\]
这是真正 observable product 的相关响应等式；没有因为 \(\mathcal R\) 的定义使用 latent 几何，就把那些 latent 数据加到信息集。

## 9. 有限测度 Cauchy 的每个分母项——FCC26

令 \(T=S_1S_2\)。对实际 \(m>0\)，使用 \(\mathfrak F/m\) 的条件期望，而能量和所有相关积分仍对 \(\mathfrak F\) 积分。条件 Gaussian 二阶展开给
\[
E_ZT^2=(M_v^1M_v^2)^2/A^2
+\rho((M_v^1)^2+(M_v^2)^2)/A+\rho^2.
\]
固定 \(N\) 的混合多项式系数非负，故第一项的核平均可由 \(v=w\) 上界。单副本 even moments 的 source 比较先条件于 \(q,\Omega\) 的独立 \(\epsilon\) 才使用；这允许 pre-color random \(v\)，没有把它当作 \(\eta\) 下的确定源。

原密度 ceiling 与 pairing 给 \(\int U^2d\mathfrak F\le3\sqrt3B\)，\(\int(M_w^r)^2/V\,d\mathfrak F\le3B\)。连同 \(\rho\le1\)，三项各贡献 \(3\sqrt3Bk^2\)、\(6Bk\)、\(m\)。所以
\[
\int T^2d\mathfrak F\le m+6Bk+3\sqrt3Bk^2.
\]
因为 \(T\) 对许可信息可测，投影与未归一化 Cauchy 给 \(|\int UT|^2\le\mathscr E_{\mathrm{nat,pool}}\int T^2\)。这证明 FCC26，随后 \(\kappa_R\ge r_R^{(4)}\ge0\) 才能平方替换 numerator。没有漏掉一个 \(m\) 或额外添加 \(1/m\)。\(m=0\) 时非负 \(j\) 几乎处处零，所有量定义为零；\(B=0\) 亦归入这个情况。

## 10. 有界正 trial、六阶余项及强度范围——FCC27

原全体 \(q\) 反色保持增广图、原币及 \(\epsilon\) 核，反转 \(U\)。\(j\) 在原 current/record/marks 上可测，因此 \(\int U\,d\mathfrak F=0\)。这不是在 selected 物理 law 中假定独立副本。两份独立 Gaussian 噪声给精确 damping \(e^{-t^2\rho_\beta}\)。只有先对物理核平均，用 \(\mathcal T_N(w,v)\ge0\)，才可把 leading damping 下界为 \(e^{-t^2}\)。

解析式 \(|\sin x\sin y-xy|\le(|x|^3|y|+|x||y|^3)/6\) 的第一项，乘 \(U\) 后包含 \(|M_w^1M_w^2(M_v^1)^3M_v^2|\)。加权 AM–GM 用权重 \(1,1,3,1\) 给四个六次方的加权平均；第二项交换副本。之后才用同核 even-source moment 比较，不能用一般为假的 \(|M_v|\le|M_w|\)。

原密度 Cauchy 与 \(\mu M_w^{12}\le11!!V^6=10395V^6\) 给每个相关六阶矩积分至多 \(\sqrt{31185}BV^3\)。两个绝对乘积的总成本是该 ceiling 的两倍，再乘 \(t^4/(6VA^2)\)，恰为 \((\sqrt{31185}/3)Bt^4k^2\)。所以 FCC27 的 \(1/3\)、\(B\)、\(k^2\) 全部正确。

\(F_t=(1+\sin(tS_1)\sin(tS_2))/2\in[0,1]\)。给定记录，每个 coefficient vector 的平方范数至多一，因此作为许可 Gaussian 坐标的函数有统一 \(t/\sqrt2\) Lipschitz 上界；这里不声称对未规定度量的 \(\beta\) 也 Lipschitz。没有 component oracle。

本次正式澄清已把原定位准确拆开：SSG31 给 real \(R\ge1\) 的 \(V\ge c_GW\lambda\)，GM5 给 real \(R>0\) 的 \(F_x\le\lambda\)，从而 \(V\le W\lambda\)。后者可在原正定齐次协方差的谱测度上，以非负 discrete-Gaussian Fourier multiplier 及 \(\cos(k\cdot x)\le1\) 核查；不能搬到随机 deleted graph。合起来才是 \(c_G\alpha\le k\le\alpha\)。我实际回查了两处原正文，并未只靠澄清票采用此事实。

若另已证明 \(r_R^{(4)}\ge r_0>0\)、固定 \(B\) 且 \(0<\alpha_R\le\alpha_0\)，则 \(m\le B\) 控制 FCC26 的分母，给 energy/\(\alpha_R^2\) 的正下界。把 FCC27 先除以 \(\alpha_R\)，leading term 至少为 \(e^{-t^2}t^2c_Gr_0\)，而余项至多为 \((\sqrt{31185}/3)Bt^4\alpha_R\le(\sqrt{31185}/3)Bt^4\alpha_0\)。因此充分小的固定 \(t\) 给 response/\(\alpha_R\) 的正下界。原稿没有在 \(\alpha_R\to0\) 时许诺未缩放正 floor，也没有证明这里假设的 pool mass。

## 11. 条件 bulk 质量与尚未支付的 pool——FCC28–29

取 \(v=w\) 后，定义本身给 \(\mathcal T_N(w,w)=V^2E_NU^2\)。FCC18 同一个误差积分就是 FCC28。QAC170 LF 及其完整独立 review225 LF 已在本 phase 重新全文读；我的原 QAC 票只属于它那个精确版本。

QAC 的有限估计仍保留
\[
u_2\ge a^4\big[m-B\sqrt{6C_0\max\{a,(\delta/6)^{1/4}\}}\big]_+.
\]
取 \(a=m^2/(96C_0B^2)\) 时，需要 \(\delta(B/m)^8\le6/(96C_0)^4\)，才得到 \(u_2\ge3m^9/[4(96C_0)^4B^8]\)。因此，在一个**原先给定**的 real-scale family 上，固定实际 \(B\)、原非负 Gaussian source、\(\delta_R\to0\) 和 \(\liminf m_R>0\) 才提供本稿调用的正 liminf。没有用定性 CLT 代替该有限密度估计，也没有让 growing cap 自动成为 fixed \(B\)。原 IRM 应用的 \(B=K\) 仅在它的同一固定 corridor/image event 合同中成立。

在这些精确条件下，\(r_{R,\mathrm{bulk}}^{(4)}\ge u_{2,R}-10B e_R\)，故 FCC29 成立。它只定位已经由 QAC 支付的 selected bulk moment，不新证明 collapse family 存在，更不把条件 family 结论扩大成无条件 all-real bulk theorem。FCC12/25 的无条件 all-real 衰减则原样保留。

对于实际池 \(v=w\mathbf1_{E_\beta}\)，\(b\)-质量展开中的测试位置必须在该池中。非负系数只给 \(0\le\mathcal R_N(w,v)\le\mathcal R_N(w,w)\)；这方向不能从正的 bulk 质量推出正的 pool fraction。LH 的辅助 hit、原目标 pair 的位置、以及这些四分量测试位置没有被识别成同一事件。可观察 \(S_1S_2\) 不意味着 latent summands 分别可观察。

同样，完整 CMS 显式证书衰减没有上界 selected \(U^2\) 或实际 pool prediction。即便以后支付 \(r_R^{(4)}\)，还需要与确切 native response functional 的原比较；full-versus-pool 差异不自动是 natural-versus-fresh kernel gap，更不是 Binder surplus。原稿的这些不结论均正确。

## 12. 固定 countable 核、Gaussian 截断与所有限序

新有限代数是在固定 \(N\)、原币参数及 pre-color source 下证明。CFK 已构造的实际 critical law 具有可枚举的完整分量及原公平色核；该 law 的非局部通行依据见本报告第3节。此处的另一种 finite approximation 只用于在**已给定完整 \(N\)** 上核查 product association：有限 collapsed 子图中包含指定 endpoints，保留有限路径见证，再增大。完整连接是有限路径事件之并，\(f\) 及其乘积有界收敛。负色的 \(f\) 不必随 cutoff 单调；证明用的是 bounded convergence。

这没有把任意有限 induced subgraph 当成已经保全整个 current component，也没有让新的 adaptive rule 随外体积弱收敛。非负质量总和为 \(W\)，所有相关四次质量展开绝对可和，由确定的 \(W\) 次方控制；Tonelli、dominated convergence、条件 Jensen 和绝对收敛的 \(\epsilon\)-series 正确传递 FCC7、15–21。

原 critical current law 的建立顺序为固定有限 source/marks 的外自由盒极限，经 complete-root records 的 TV，再恢复每个固定 real \(R\) 的完整可和原 source 和两份先验。随后把原已定义的普通完成、实际 \(j\) 和 \(v_\beta\) 放在这个概率空间上。对于不连续选择，只使用它在此空间上的可测定义与实际 \(j\le B\)，不主张任意 finite-volume stopping thresholds 收敛。普通完成的 integer counts 从未抹去。

Gaussian 层面，在固定 \(R\)、固定原 \(\alpha_R\) 下增加确定性窗口，并与同一实际 \(E_\beta\) 相交。噪声系数尾在 \(\ell^2\) 中趋零，信号尾被 \(w_R\) 的确定可和尾控制。固定尺度的二、四、六阶 ceilings 保证 product、相关积分和 sine remainder 可传递。对 \(m>0\)，\(U\in L^2(\mathfrak F/m)\)，许可信息的递增 sigma-fields 使条件期望按 \(L^2\) 投影收敛。再乘回 \(m\) 给本稿能量，无需一个随 \(R\) 统一的 noise-window 截断。

完成这些固定尺度构造后才令 \(R\) 通过所有 real 值趋无穷；固定 \(B\) 的两个 error estimates 在该范围成立。\(\alpha_R\) 的给定 schedule 保持原样。Binder-collapse 只在 FCC29 的给定 family 中额外使用；没有改变其他定理的限序或量词。

## 13. 来源去重、真实阅读、执行与非结论

本 phase 新完整读取 FCC main301、request25、roles49、实际 author-readback13、source-manifest539、text-checks82、freeze381 和 helper159（**仅文本**）；另完整读取正式澄清23及全部其 metadata、MPC acceptance15及全部其 metadata。作者的 readback EOF 是13 LF，不根据较早概述增加不存在的行。

来源的累计本人完整阅读与这次重新显示严格分开。本 phase 重新全读 CMS233/207、MPC390、QAC170/225，共1225 LF；另实际回查 CFK main155–350/review105–211、SSG18–143及333–402、GM1–95。其余已全读的精确 source/review 按我的旧 freeze 和本次 raw equality 复用，详见 source-object-coverage.json。source/metadata 的 hash 不会自动变成语义全读。

GM201/114、FRA207/123、peer335 RP404/176 的完整阅读和自己的固定 f6a7… whole-body GET 已在我的 MPC review 中完成并冻结。本轮重新核回字节和我的原 scope：GM 的 distant-source IIC mass、FRA 的 root-mass-biased FK 与 single-current attachment、RP 的原共同输出 likelihood/filter，都不等于本稿的 actual selected two-spin pool posterior。SWQ327/153 的确定 observation support/original \(\mu\) 和 PT241/220 的 single current 加独立原自旋也保留各自 law。本稿的去重没有扩大成未做过的全仓库优先权调查。

旧 SG202/164、CFK350/211、NFK246/108、NPF136/67、LH209/83、SSG421/261/sole-author-ledger36 及 IH/CCS 合同，均是我的实际固定源完整阅读；这里不继承作者或 root 的 primary/history。FCC 旧 prep 新完整核过 CCS289/195，并独立 GET 到固定10ca原字节。HJK2506.10765v2 的有限 coupling/附录段落和 DCP2404.05700v2 的所需 setup/MMS–IR/定理范围，沿用我自己的有界 primary 阅读记录；本 phase 没有新 primary GET。

没有新全读或新复审 typed-FK/ADTW/Burton–Keane 全祖先链，没有采用 unread strict-SG、AE、未恢复 SCL 全文或 TPG 后续正文。Newman 原 PDF/整页图/raw 全文不复制到此包；QAC 已审有限 anti-concentration 合同及我原 primary 范围足够本稿所用推论。Root 的 MCE 和 selected 后续池稿从未打开。

我独立核回 FCC41、澄清2、MPC接受2 bound 及三个 freeze，复制48件原对象；34组来源原件/copy逐字相同。另核旧 FCC prep39、本人 MPC review67、原 MPC52、SSG14、CMS12及澄清11个 locator对象，均0差异。完整 source manifest 的34条 reading 字段仍然是**作者**的历史；我的 scope 另有逐件记录。复制的 MPC manifest 指向仍保留的原52件目录，未冒称 FCC 的子集就是该整包。

两点交付前已完成的来源澄清已独立核实：CFK review 实际211 LF，旧 prose 的226为计数错误；两侧 Gaussian comparison 的上侧来自 GM5/MPC28，而 SSG31 只给下侧。它们没有改公式、law、常数、限序或独审票，本 review 不把它们重新算成我发现的数学修补。没有另外的必改项、阻塞或待作者回答的问题。

所有新写入仅在全新 fcc-review/。目录在创建前核不存在。所有 Python 均是本人新写 metadata，经 uv run；没有执行/import 作者 helper，也没有数学程序、模拟、数值例子、符号计算或枚举。当前独立 metadata 首轮成功，未出现新 source mismatch 或路径修复。最终逐对象账的一次合并展示被上下文容量截断，缺失的 received records 33–48 随后按 33–40、41–48 两批完整补读；不把截断输出计为阅读。作者的旧 schema retry/导航错误仍按作者原账披露，不移作我的执行史。没有远端写、其他 unit 修改、外部消息、AGENTS2/Forum 阅读。Root 仍唯一发布者。

**最终采用范围**是整个 CMS 显式 lower certificate 的 fixed-\(B\) all-real 衰减、四不同 raw-component remainder 的 \(10C_NA_N\) 解析误差、同原完成测度上的实际 pool-response 比较，以及 QAC 原假设下的 bulk 几何定位。该 remainder 的正终端池质量、确切 native surplus 和原题全部主要结论仍未支付。原 actual critical free \(\mathbb Z^3\)、固定纯幂、全实 mesh 唯一 \(\mathcal S'\) 极限、全部 Schwartz 混合矩、OS/clustering、非 Gaussian 与 full Möbius/special-conformal 目标仍为 **OPEN**。
