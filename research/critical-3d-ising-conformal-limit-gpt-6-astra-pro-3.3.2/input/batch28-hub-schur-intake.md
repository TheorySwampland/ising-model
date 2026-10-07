# Ising 3.3.2 下一研究方向：单／双枢纽与全次数 Schur 前沿接收

日期：2026-10-07 UTC。接收者：frontier_intake，给 Ising 3.3.2 root 的只读研究记录。本文只写 scratch；没有修改任何 unit、远端或论坛。它不是 batch 27 的独立审稿，也不把其他作者已有定理记为本 unit 新结果。

**结论。** 这五份新稿都没有填平 native capacity、实际 pair response 或 CP17 的原有缺口。值得保留的是：固定枢纽给出真实碰撞分量的占据下界；双枢纽把未控部分拆成确切的分区质量与 bond response；DS 给出任意次数、任意低次相消后的实际 Gram 下界。进一步复算表明，同一个 product seed 与逐点粗上界的二次证书，连任意确定非负枢纽权重优化后仍有 \(C\chi_R^2/R^6\le CR^{-2}\) 上限。该加权扩展是本文 §3 的小推导，尚未接受另一次非作者审查。

## 0. 固定来源与实际阅读范围

共同 pin：124453281b0ab0f722675717893e5a2ae3d5ed6f。五份文件均从 GitHub plugin 读取完整 UTF-8 内容，重算 Git blob SHA-1、字节数和 SHA256，并与 root 的 batch27-initial-remote.json 完整 tree 逐项一致。没有读取 AGENTS2.md，也没有计算其内容哈希。精确副本与机器来源清单在本目录 fetched.json、manifest.json。

| 本文简称 | 原文件（research 下） | Git blob | bytes / lines | SHA256 |
|---|---|---|---|---|
| CL | critical-3d-ising-conformal-limit-defect/work/current-localization.md | 6474e76899df1989d1ba200a30d3453a69f452e6 | 12496 / 311 | 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243 |
| TH | critical-3d-ising-conformal-limit-defect/msg/two-hub-switching.md | 4ef629b37cfe47771fe551b2ddcfe45e24b28e12 | 11475 / 239 | fa17c5e9ef6d673bd6c59c498d3c29c968c33f26a3a94d0a32f8cc851546fa72 |
| HU | critical-3d-ising-conformal-limit-defect/msg/hub-occupation-upper.md | fcb9f7d4f31434ce450f19203ff104cdba454f5a | 4570 / 121 | 11f1a39e9c52b9cf2437190372181945b56afad211fce9e091c58463013e522d |
| DS | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-degree-top-schur.md | e22e910d7f158c69dfa4bef3f0b7822006c440e9 | 12242 / 226 | 99cf107f00ed37c00b406a1d0ad5c31f60ebd1d6461809271d5636a1a8e66d05 |
| RJ | critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/raw-degree-tail/source-obstruction-memo.md | d131ffbcd5a360385a30bd0d08837992d3e51eb9 | 16415 / 184 | 87511e0bfd61ef8c46656cb9383f517cbfba55c369fce2d0231c170a52d6cdf4 |

五稿均完整阅读。独立重建 CL1–17、TH1–13 与 V、HU1–8、DS1–15 和 RJ 的有限代数例子；没有采用它们的状态标签代替证明。没有新数学 executable 或数值测试。

额外原始来源阅读严格限于：

- Duminil-Copin–Lis–Qian，[Double random currents II](https://www.ihes.fr/~duminil/publi/2021XORII.pdf)，§3.2 Lemma 3.3 的完整陈述与展示证明。确切条件是第一源集 \(A\) 包含在连接事件的目标集合 \(V\) 中，不能删掉这一条件。其余二维结果没有移植到三维。
- Sylvester，[作者上传的原论文](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions)，Theorem 3.1、完整展示的 \(n=6\) 证明到 QED，及摘要的符号确认。只采用有限零场 pair-Ising 的 \(U_6\ge0\)。前面 replica/Fourier representation 的完整推导未重新审计；不从该结果推断 \(\partial_JQ_4\) 的符号。DOI 与单独 PDF 打开失败，作者上传的正文可读。
- CL 所用 GHS 仍是具名的标准原始输入；其 DOI 打开失败，不声明新读完 GHS 原证明。固定 \(\sigma_z=+\) 的化约以及所有重复标签的三阶 cumulant 计算已独立重建。

RJ 所列五项现代文献没有再次完整打开，故只接收该备忘录“在其明确阅读范围内未找到直接适用定理”的记录，绝不升级为本次穷尽文献结论。原 TC 及其他链接稿、同行审稿不在本次新增完整阅读范围。DS 自含的条件块机制已从正文完整重建。

## 1. 固定枢纽下界：成立的是碰撞分量占据质量

在同一有限零场铁磁图上，\(T_z\) 是两条源为 \(ab,cd\) 的独立 currents 下，\(a,b,c,d,z\) 全连通的未归一化质量。所有重复标签先按“标记出现次数”保留，再仅在 source set 中取模二；两者不能混淆。

CL 的 switch 把源转为 \(A=az,B=bcdz\)，得到

\[
T_z=G_{az}G_B\,P^{A,B}(F),\qquad
F=\{b,c,d,z\text{ 同分量}\}.
\tag{FI1}
\]

因为第一条 current 强迫 \(a\leftrightarrow z\)，对每个 \(i=b,c,d\)，用目标集合 \(\{a,z\}\supset A\) 的 source monotonicity，得到
\(P^{A,B}(i\leftrightarrow z)\ge P^{0,B}(i\leftrightarrow z)\)。
同图 source monotonicity 也可直接核对：在未连接事件暴露所有碰到 \(i\) 的完整分量并集 \(C\) 后，\(A\cap C=\varnothing\)，外部比值为 \(G_A(H\setminus C)/G_A(H)\le1\)。这是 GKS 对删边的应用，不是 current FKG。

两种 ensemble 的每个分量都与第二条 current 的源 \(B\) 偶交。因此按出现次数计算的
\[
K=1_{\{b\leftrightarrow z\}}+1_{\{c\leftrightarrow z\}}
+1_{\{d\leftrightarrow z\}}=1+2\,1_F.
\tag{FI2}
\]
三项的逐一比较足以比较 \(F\)；不需要、也没有推断一般递增事件的 source monotonicity。四点 switching 的同一奇偶计数给
\(G_BP^{0,B}(F)=-U_4(b,c,d,z)/2\)。从而
\[
T_z\ge-\tfrac12G_{az}U_4(b,c,d,z)
\ge G_{az}G_{bz}G_{cz}G_{dz}.
\tag{FI3}
\]

最后一步在 \(\sigma_z=+\) 条件 law 中使用
\(\kappa_3^+(\sigma_b,\sigma_c,\sigma_d)
=U_4(b,c,d,z)+2G_{bz}G_{cz}G_{dz}\le0\)。
不等标签由 GHS，出现常量变量时 cumulant 为零，重复两次的标签用
\(-2E_+\sigma_v\,\operatorname{Cov}_+(\sigma_v,\sigma_w)\le0\)。
因此 repeated-label、pivot coincidence 和零 partition function 的连续极限都没有缺口。

独立求和四个非负源权重后，写
\(D_s=\langle M_1M_2\rangle\langle M_3M_4\rangle\)、
\(\mathcal Q=-\kappa(M_1,M_2,M_3,M_4)\)，则
\[
\mathcal Q=2D_sQ(E_4),\qquad
D_sE_Q[1_{E_4}N_\rho]\ge
L_\rho:=\sum_z\rho_z\prod_i\langle M_i\sigma_z\rangle.
\tag{FI4}
\]
所以转换式恰为
\[
\mathcal Q\ge \frac{2L_\rho}{E_Q[N_\rho\mid E_4]}.
\tag{FI5}
\]
缺口是条件占据的合适上界，不能删除分母。这里 \(Q\) 是四个源端点加两条 sourced currents 的 law；并不是本 unit Gaussian 单 source-pair 加 vacuum 的 \(Q_N\)，更不是 native odd 第一 current 的 law。

**体积顺序。** 先固定 mesh／尺度和所有有限 source、pivot 支持，再取自由箱穷尽。有限 spin moments 收敛可给 CL16 的 liminf 和 CL17 的条件 limsup 分母；仅凭 local current convergence 不能认定各全连通事件已收敛。CL 对此边界写得正确。要换成完整 Gaussian 源，尚须 cutoff、normalizer 与非局部事件的额外传递；本文没有默默完成这一换 law。

## 2. 双枢纽恒等式：缺口是可识别的真实分区质量

令 \(C=(a,b,c,d)\)，\(g=G_{zw}\)，并在共同总 current 的未归一化 law
\(\mu_C=G_CP^{C,0}\) 中记：

- \(T_{zw}\)：六个物理标记全在同一分量；
- \(D_{zw}\)：源四元组连通，两个 hubs 另成同一分量，标记分区为 \(abcd\mid zw\)；
- \(H_{zw}\)：六个“各一 hub 接到不同 source pair”的分区质量之和。

直接逐分区数 switching admissibility 可得
\[
\sum_{ij\mid k\ell}G_{ijzw}G_{k\ell zw}-gG_{Czw}
=2(T_{zw}+D_{zw}+H_{zw}).
\tag{FI6}
\]

核对方法：若 \(z,w\) 已连通，四个源同连时三个 pairing 均 admissible，分成两对时仅一个；减去 \(gG_{Czw}\) 各去一份。若 hubs 不连通，且每个 hub 各附着一个 source pair，恰有两种交叉 pairing admissible；其他分区贡献零。重复标记仅让某些分区成为空集，按 occurrence 的偶交计数仍给同一系数。特别在 \(z=w\) 时 \(H=0\)，式子仍保留四源分量与 hub 分离的 \(D\)，不能把它误删。

令 \(Q_C=-U_4(C)\)、
\(F_{ij}=G_{ijzw}-gG_{ij}\)。独立对添加的 coupling \(J_{zw}\) 微分并展开 cumulant，有
\[
\partial_{J_{zw}}Q_C
=\sum_{i\in C}
\left(G_{iz}Q_{C\setminus i,w}+G_{iw}Q_{C\setminus i,z}\right)
-U_6(C,z,w).
\tag{FI7}
\]
再直接展开 \(F_{ij}F_{k\ell}\) 中的 \(g\) 交叉项，全部抵消为 FI6，得到
\[
2T_{zw}=
\underbrace{\sum_{ij\mid k\ell}F_{ij}F_{k\ell}
             -2H_{zw}-2D_{zw}}_{\mathcal R_{zw}}
+g^2Q_C+g\,\partial_{J_{zw}}Q_C.
\tag{FI8}
\]
当 \(z=w\) 时添加的是常量，FI7 的右端确实化为零；此处不需要给常量 bond 一个不真实的响应。

用 \(U_6\ge0\)，并丢掉非负的 \(D,H\)，得到 TH9 的有效上界。这里若对负号前的 \(G_6\) 插入上 Wick 界会倒转逻辑；原稿没有作这种替代。树例也独立核对成立：\(g^2Q_C\) 只有 \(s^3\) 阶，而 \(g\partial_JQ_C\) 补足所需 \(s\) 阶，故不能把 response 无条件吸收到普通 bubble 项。

FI8 给出了有意义的下一研究对象：\(\mathcal R_{zw}\) 与完整 bond response 的组合；单独增加 \(FF\) 的 pairwise Wick 上界不恢复已丢失的 \(H\) 消去。不过 FI8 本身不提供这些项的符号、小量或相互抵消率；尤其不能把它称为原始 pair-response gap 已解决。

## 3. 归一化预算及任意确定非负枢纽权重的证书上限

HU 的适用对象是固定形状、非负、各自在一个宏观小立方体上为正的四个紧支撑 tests：
\(w_i(x)=b_Rf_i(x/R)\)，支持及 pivot window 的直径为 \(O(R)\)。写
\[
V_i=\langle M_i^2\rangle,\quad
V_*=\sqrt{\prod_i V_i},\quad
\alpha_R=\chi_R/R^3.
\]
其有限体积极限后使用的输入为
\[
\sup_zF_i(z)^2\le C\alpha_R V_i,\qquad
C_{ij}\le\sqrt{V_iV_j}.
\tag{FI9}
\]
前式由 source 正立方体上的 \(V_i\ge c b_R^2R^3\chi_R\)、MMS／固定半径 susceptibility 比较给出的 \(\sup F_i\le Cb_R\chi_R\) 合成；后式是实际 covariance 的 Cauchy–Schwarz。它不是一般任意符号 test 的估计。

TH 的已证逐点 majorant 遂给
\[
\mathcal F_{ij}\mathcal F_{k\ell}\le C\alpha_R^2V_*,
\qquad F_i(z)Q_{jk\ell,w}\le C\alpha_RV_*.
\tag{FI10}
\]
平权 window 的双和分别产生 \(R^3B_{CR}\mathcal Q\) 与 \(\chi_R^2V_*\)，故
\[
\limsup_\Lambda\sum_{z,w}\mathcal T_{zw}^\Lambda
\le C(R^3B_{CR}\mathcal Q+\chi_R^2V_*).
\tag{FI11}
\]
collision measure 的总质量是 \(\mathcal Q/2\)，故 Cauchy–Schwarz 是
\(2L^2\le\mathcal Q\sum\mathcal T_{zw}\)，其中因子 2 与 source normalizer 都一致。

### 3.1 本次额外推导：权重优化仍保留同一上限

固定任何非零、确定、有限支持且非负的 \(\rho\)，其支持仍在该 \(O(R)\) window 中。它可以依赖 \(R\) 及确定的 spin correlations，但不能依赖采到的 currents 或 spins。定义
\[
R_\rho=\sum_z\rho_z,\qquad
A_\rho=\sum_{z,w}\rho_z\rho_wG_{zw}^2,\qquad
B_\rho=\sum_{z,w}\rho_z\rho_wG_{zw},
\]
\[
H_\rho=\alpha_R^2R_\rho^2+\alpha_R B_\rho,\quad
\delta=\mathcal Q/V_*,\quad
\ell_\rho=L_\rho/V_*.
\tag{FI12}
\]
FI9–10 逐点乘权求和，保持与 TH 相同的有限 source／pivot 后 volume limit，给
\[
\limsup_\Lambda\sum_{z,w}\rho_z\rho_w\mathcal T_{zw}^\Lambda
\le C(A_\rho\mathcal Q+H_\rho V_*).
\tag{FI13}
\]
并且
\[
\ell_\rho\le C_0\alpha_R^2R_\rho.
\tag{FI14}
\]
归一化的二次约束是
\[
C(A_\rho\delta^2+H_\rho\delta)\ge2\ell_\rho^2.
\]
由这一指定 majorant 可保证的最优二次根为
\[
r_\rho=
\frac{4\ell_\rho^2}
{C\bigl(\sqrt{H_\rho^2+8A_\rho\ell_\rho^2/C}
       +H_\rho\bigr)}.
\tag{FI15}
\]
所有量非负，\(H_\rho\ge\alpha_R^2R_\rho^2>0\)，所以
\[
0\le r_\rho
\le\frac{2\ell_\rho^2}{CH_\rho}
\le\frac{2C_0^2}{C}\alpha_R^2
=C'\frac{\chi_R^2}{R^6}
\le C''R^{-2}.
\tag{FI16}
\]
常数只来自相同固定 tests／几何输入，对 \(\rho\) 一致。零权重给平凡零证书。平权窗口 \(\rho=1\) 还原 HU；对角 \(z=w\) 包含在这些双和内。没有使用 pure-power 临界假设，也没有互换无限 current 事件与体积极限。

**准确含义。** FI16 只是 product seed 加 FI10 这一粗 majorant 所产证书的上限，既不是 \(\delta\) 的上界，也不是实际 second moment 的下界或上限。直接使用实际较小的 \(FF\)、保留 \(H,D\) 消去、换成更强 seed 或经过证明的不同泛函，都不受此结论限制。它足以排除“仅靠重新选 deterministic pivot weights 就让同一证书达到固定正幅度”的下一步。随机 capacitary pivot weight 不在本推导适用范围；把它塞进 FI3 也没有现成合法性。

## 4. 全次数 Gram Schur：有效工具与仍缺的响应预算

DS1–15 是有限有界度、有限耦合原 pair-Ising 的实 \(L^2\) 定理，允许任意外部 pins 与任意观测边际。若
\[
F=L_{<d}+\sum_{|S|=d}b_S\sigma_S,
\qquad
c=\theta(1-\theta)^D e^{-2DJ_*},
\]
则
\[
E F^2\ge c^d\sum_{|S|=d}b_S^2.
\tag{FI17}
\]

完整重建如下。辅助 \(\theta\)-Bernoulli 选点后，仅保留大小不超过 \(d\) 的原图诱导块。给定全部块外自旋，各块独立。大小 \(|C|\) 的块的密度至少是均匀 law 的
\(\gamma_C=e^{-2DJ_*|C|}\)，其 raw degree \(r\) quotient Gram 因变分距离定义至少 \(\gamma_C I\)。按各块 degree allocation 正交张量投影后，只保留总次数恰为 \(d\) 的系数；有任何块外标签的最高项及全部低次项均被杀掉。

关键权重是所碰到的真正 occupied blocks 的总大小，而不是 \(d\) 个大小 \(d\) 的最坏估计。对给定 \(S\)，辅助事件“选中 \(S\)，其所有外邻居都未选中”的概率至少 \(\theta^d(1-\theta)^{Dd}\)，且它碰到的块之并恰为 \(S\)，总大小正好 \(d\)。逐项平均得到 FI17。不同 \(S\) 的事件不必独立；同 allocation 的交叉项由完整矩阵 Gram 下界处理，而非忽略。

所以包含全部低次单项式的实际 Gram Schur 补满足
\[
S_d^{\mathrm{Gram}}\succeq c^dI.
\tag{FI18}
\]
对任意目标 \(X\)，令 \(r_{d,S}=E[(X-\Pi_{<d}X)\sigma_S]\)，对应投影增益确为
\[
\|\Pi_{\le d}X\|_2^2-\|\Pi_{<d}X\|_2^2
=r_d^{\mathsf T}(S_d^{\mathrm{Gram}})^{-1}r_d
\le c^{-d}\sum_{|S|=d}|r_{d,S}|^2.
\tag{FI19}
\]
由此可用的下一充分条件很明确：若在实际 retained laws、目标、mask 和正确 volume／scale 顺序下能证明
\[
\lim_{d\to\infty}\limsup_{N\to\infty}
\sum_{k>d}c^{-k}
\sum_{|S|=k}|r_{N,k,S}|^2=0
\tag{FI20}
\]
（按应用所需加 mask 平均或相应归一化），则有限尺度中望远镜求和给 raw-degree tail。FI20 是尚未证明的 response 预算，不是从 DS 得出的结论。

特别需要区分两个不同的 Schur 补：

- DS 的 \(S_d^{\mathrm{Gram}}\) 是固定最高 raw degree 对所有更低 degree 的普通 \(L^2\) Gram quotient，下界 \(c^d\) 随 \(d\) 变小。
- RJ11 的 \(S_d^{\mathrm{HB}}\) 是 heat-bath Dirichlet 形式在整个高次空间上、优化掉低次部分后的 Schur 补；Jackson 尾需要 \(S_d^{\mathrm{HB}}\ge\varepsilon_d^{-1}I\)，其中 \(\varepsilon_d\to0\)。

两者的对象、规范与所需方向都不同。不能因名称都叫 Schur 而把 FI18 当作 RJ11 的解答。

RJ 的实际三叶 star 例已重算：正目标 \(\sigma_0\) 的 leaf posterior 是
\[
g=A(\sigma_1+\sigma_2+\sigma_3)+B\sigma_1\sigma_2\sigma_3,
\quad
A=\frac{t(1+t^2)}{1+3t^2},\quad
B=-\frac{2t^3}{1+3t^2}.
\]
最优线性系数 \(b=t/(1+2t^2)\)，余项导数在另两叶乘积为 \(+1\) 时负、为 \(-1\) 时正。因此不能对最优余项反复使用要求正单调目标的 DSS 论证。该例是有限、弱耦合、可嵌入立方格的原 ferromagnet；它没有反驳 RJ2，也不是无限齐次临界模型反例。

RJ 的 \(2\times2\) heat-bath 类比矩阵则只说明 compressed gap 不足：\(H_D\) 的全谱底为 1，\(QH_DQ=DQ\)，但能量最优化后的 Schur 仅为 \(2-1/D\)。该抽象例没有冒充实际 Ising realization。

即便将来 FI20／RJ2 成立，CP17 还需把固定 raw degree 的微观 observed-spin 多项式统一近似为指定的有限宏观 tests，并按“先 scale、后 noise、再增加 tests”的规定顺序关闭余量；对 bounded-Lipschitz 目标也还要超出正 spin-linear 目标。故本前沿没有填平 CP 的完整边界能量上半连续性。

## 5. 对下一研究批次的建议

1. **优先保留实际 law 与容量的接口。** batch 27 的 occupied branching 若来自 augmented current 的条件 parity 有限能量，就仍可能计入局部 even-current 装饰。CL／TH 的四源碰撞 law 也与它不同。两者之间没有现成的 native odd capacity 下界、碰撞概率比较或改变 law 的 Radon–Nikodym 控制。下一可检验目标应明确写成 native odd 分量上的容量／能量或实际 source-pair cancellation；不能把 branch 顶点数代替它。
2. **若继续两枢纽路，先研究 FI8 中没有丢掉的项。** 可先尝试用同一 current 分量探索对 \(H_{zw}\) 给出可与 \(FF\) 比较的式子，并保留 bond response；任何期望抵消都要在同一 normalized law、相同 source labels 与已删除区域上证明。单独补普通 bubble、重复相同 Wick 上界、或优化确定 pivot 权重，已有预算说明不够。
3. **若走 CP／次数尾，目标应是实际响应或整个 Dirichlet 形式。** FI20 是 DS 可接收的具体输入；另一条是 RJ 的全形式 \(H\ge c(q)\mathcal N_\nu\)。两条都必须处理 signed optimal residual 和低／高次数交叉项，并另外安排微观到有限宏观 tests 的逼近。DS 的常数虽比旧小块方法改善，但仍需实际承担 \(c^{-d}\)。

本记录没有提出新的原模型反例，没有把证书失效称为实际非 Gaussian 性失效，也没有宣称临界幅度、固定幂全网格 law、特殊共形性或完整原问题已解决。对这批前沿最稳妥的接收结论是：采用它们已证明的有限恒等式、精确 quotient 工具及明确的不足，随后只对缺失的真实量做新工作。
