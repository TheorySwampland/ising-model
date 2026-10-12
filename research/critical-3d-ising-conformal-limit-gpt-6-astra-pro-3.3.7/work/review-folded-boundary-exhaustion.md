# Folded boundary exhaustion：完整非贡献者独审

Unit **Ising 3.3.7**；batch **016**；2026-10-12 UTC。
审查者：**/root/audit_response**。

**裁定：PASS，限于作者最终 credit v2 的全部明确假设、量词与结论。**
已完整读取首次数学 v1 及最终 v2 的九节正文、FE1–35 和全部未编号证明，并完整读取两版作者交接。核对了实际有限壳场、域倾斜方向、无限态条件 DLR、任意局部函数的振荡界、随机域 Gibbs 唯一性、完整揭示等式及随网格增长的全部成本。没有发现必须修改的数学缺口。完整原题仍 **OPEN**。

Root / Lacia 与 **audit_geometry** 是本稿数学贡献者。本审查者在首次数学稿冻结前收到过“远反对称场—原 plus 磁化—完整残差”的任务方向概要，但没有读取未冻结数学稿，没有供应证明公式或改法，没有参与 batch016 的证明形成；当时仅为本任务准备读取旧 CC/DR，并另做 batch015 总装核对。本票是非贡献者独审，不声称完全盲审。本人此前形成 PO、独审 DR 的角色不混入本稿的作者或自我审查票。

## 1. 被审身份、版本与范围

| 对象 | 实际冻结身份 |
| --- | --- |
| [folded-boundary-exhaustion.md](folded-boundary-exhaustion.md)，最终作者 v2 | 29,642 bytes；381 LF；Git blob **472d046e9bea742c81ca75decdf775766e6328f4** |
| v2 SHA-256 | **458cc6fae23cef8abe55f2e8b5390586b4c4e6ea866f09ae365980610d8f1d88** |
| 首次数学 v1 | 26,152 bytes；369 LF；Git blob **cdfd6ec58a836e6b555f25b24f8ac83fcb96605f** |
| v1 SHA-256 | **7ccf8759303f8f8ca0f364a2177c2154c5e11109ef1b67a2aa137a1abdb8ada4** |
| 本次读到的 v2 作者交接 | [msg/folded-boundary-exhaustion.md](../msg/folded-boundary-exhaustion.md)，5,748 bytes；50 LF；Git blob **f13617e0a4773a113d0534170aba3b3b19ab53ac** |
| 该交接的 SHA-256 | **6136a3c7a4e4574c57eaddc7fc6a8682134c32283f0edd8c3fc3925d13d67bbf** |

v2 保留 v1 的 FE1–35 与全部数学证明，补充相邻旧定理的强范围、来源和贡献归属，以及 DR 的实际发布身份。审查中另要求交接准确区分“看过方向概要”与“参与证明形成”，作者已在 v2 改正；这不改变证明。对 v1 的初步核对没有提前记为最终 PASS，本票绑定实际完整读回的 v2。

固定对象为原题单位最近邻、零场、临界无限自由态及其物理反射折叠。新结论是原 disagreement-set law \(\rho\) 几乎处处的 induced \(D\) 图在 **\(2\beta_c\)** 下的零场 Gibbs 唯一性。结论不是对所有确定 \(D\) 的同一断言，也不是将旧的原 \(\beta_c\) 子图唯一性直接代入加倍耦合。

## 2. 外部临界输入没有被扩大

审查者亲自打开了 [ADS 原始 PDF，arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3)，读取工具返回的前九页文本，核对有限 plus 边界的定义、无限体积磁化定义，以及 Theorem 1.2、Corollaries 1.4–1.5 的适用范围。标准三维最近邻铁磁模型属于所列临界连续性情形；有限 plus 盒的单调极限给 FE4。没有把原文 OCR 当作全篇图像核验，也没有完整复审该论文的随机流证明。

实际输入只有原耦合 \(\beta_c\) 下每个固定目标点的
\[
 m_{\Omega_R}^{+}(x)\longrightarrow0.
\]
没有采用磁化幂率、H2、两点幂包络、Gaussian 分支或一个预先给定的 doubled-coupling 随机域唯一性定理。正文 FE7 的作用正是先在原物理模型中支付平均比较，之后才把这个既有临界输入用于 \(2\beta_c\) 的随机图。

## 3. 物理壳、折叠权重和正场域单调性

FE5 的 \(n_R\) 只数从 \(H_R\) 到 \(H\setminus H_R\) 的最近邻边。对 \(x_1=1\) 的点，通往真实平面的那条边不属于此集合。因此 \(h_R\) 的非零点全部在 \(\Omega_R\setminus\Omega_{R-1}\) 的上半壳；反射的负场也全部在内盒外。边角的多个外邻居则正确相加，没有漏计。

物理场的指数为
\[
 \sum_{x\in H_R}h_R(x)(\sigma_x-\sigma_{\theta x})
 =2\sum_{x\in H_R}h_R(x)q_x.
\]
所以有限折叠只改变 q-sector 的场，场强系数是 \(2h_R\)。上半图的内部 q 耦合为 \(2\beta_c\)；t-sector 的上半及上半到平面耦合也为 \(2\beta_c\)，真实平面边仍只计一次 \(\beta_c\)。我实际重读了 CC5–9 所在的完整有限折叠与域配分证明，FE9 与该逐配置双射一致，没有复制一个额外平面权重或引入两个无条件副本。

\(f_{R,x}(A)\) 是人为明确指定的有限、正场、自由外边界期望；尚未把它识别为任何无限随机域的条件自由态。其域单调性可从独立加入新点，再逐条加入非负边得到：原有点的磁化由正场 GKS 不减，新根从约定的零值变为非负磁化。缺失点的定义及孤立点的配分因子都被保留。

对较大有限域中的
\[
 R_R(A)=Z_q^{2h_R}(A)/Z_q^0(A),
\]
FE11 先在同一个 \(A\) 内沿场参数积分。每一原有点的非负被积磁化随域增加，新点提供非负项，故 \(\log R_R\) 和 \(R_R\) 均增加。这里不能只比较两个未归一化配分函数的大小来推出比值次序；稿件实际给出的积分证明支付了这一步。每个域在零插值参数的比值为一，孤立点的因子没有造成常数项遗漏。

CC 的 FKG 是用于原零场有限 set law \(\rho_{0,L}\)。其与两个增加函数 \(f_{R,x}(A\cap H_R)\)、\(R_R(A)\) 的关联性给
\[
 E_{\rho_{0,L}}f_{R,x}
 \le \frac{E_{\rho_{0,L}}(f_{R,x}R_R)}
          {E_{\rho_{0,L}}R_R}
 =E_{\rho_{R,L}^{\rm as}}f_{R,x}.
\]
该分母是实际正归一化因子。随后在 q-sector 加入 \(A\setminus H_R\) 的点和非负边，给 FE13；在倾斜的真实 set law 下平均后得到 FE14。此处无需声称倾斜后的 set law 自身满足 FKG，也没有对物理下半空间的负磁场使用正场 GKS。

## 4. 返回原内盒与无限体积极限

物理倾斜在反射再全局翻转下不变。其单点均值满足 \(E\sigma_{\theta x}=-E\sigma_x\)，故 \(E q_x=E\sigma_x\)，FE15 的因子准确。

由于所有物理场都在 \(\Omega_{R-1}\) 外，给定该内盒外的全部自旋后，内盒的条件分布正是原 \(\beta_c\)、零内场的有限 DLR 核。无论外部受到何种正负场影响，实际外自旋边界总逐点不大于全 plus 边界。有限铁磁边界单调性于是给 FE16，且其右侧与外盒 \(L\) 无关。

整个有限链为
\[
 E_{\rho_{0,L}}f_{R,x}
 \le E_{\mu_{L,R}^{\rm as}}q_x
 =E_{\mu_{L,R}^{\rm as}}\sigma_x
 \le m_{\Omega_{R-1}}^+(x).
\]
固定 \(R,x\) 时，最左端是原物理自旋的有界柱函数期望，故原自由盒 \(L\to\infty\) 直接给 FE7。甚至不需要先识别右边那个倾斜态的无限体积极限。之后才让 \(R\to\infty\)；这里不存在支撑随 \(L\) 增长的隐藏场或未经支付的极限交换。

## 5. 实际随机域的局部 DLR 与任意局部函数

给定完整 agreement 信息 \(\mathcal T\)，每个 \(t_x=0\) 确实透露 \(x\in D\)，而非零 \(t_x\) 透露该物理反射对的两个同号自旋。它并不透露 \(D\) 上的 q 符号。再给定 \(H_R\) 外的 q 符号，就固定了拟变动的有限 active 反射对以外的所有必要物理信息。

在每个有限 membership 图样 \(A=D_R\) 上，原有限集 DLR 条件权重可进一步限制到这些 active 反射对。改变其中一个 q 符号同时交换该对的两个相反自旋；t 项不变，跨 sector 的乘积因零变量消失。q 的外部作用恰是
\[
 b_i=2\beta_c\sum_{\substack{j\in D\setminus H_R\\j\sim i}}q_j,
 \qquad |b_i|\le 2\beta_c n_R(i)=2h_R(i).
\]
这验证 FE18 包括它的因子和边界集合。对有限图样及有限 cylinder 取共同满概率集合即可作所需 disintegration；正文不以有限自由条件 law 代替该有随机外场的条件核。

FE19 对 **任意有界局部实函数** \(F(q_S)\) 有效，包含非单调和 signed 的函数。固定 \(A\) 后，缺失坐标为零；比较仅翻转在 \(A\) 中的符号。因此 FE17 的 \(\alpha_x\) 不含 \(0\leftrightarrow\pm1\) 的 membership 变化，特别是 \(q_x^2\) 的贡献确实为零。

对任意两场 \(b,b'\) 及极端场 \(\pm2h_R\)，共同更新点和 uniform 数保持两个中间链夹在极端链之间，即使 \(b,b'\) 互不比较。有限链的 stationary joint law 有正确 Gibbs 边缘；可用 Cesàro 极限构造，不需任何统一混合时间。极端链在根的差异概率为
\[
 \frac{f_{R,x}-(-f_{R,x})}{2}=f_{R,x}.
\]
中间链若在一个坐标不同，极端链必在那里不同。逐点翻转及三角不等式于是给总振荡上界 \(\sum_x\alpha_x(F)f_{R,x}(A)\)，没有额外或缺失的二倍常数。

这里的期望区间是所有 admissible \(b\) 的 \(F\) 期望之闭凸包；不把非单调 \(F\) 的期望简单夹在两个极端场的 \(F\) 期望之间。正文通过任意 \(b,b'\) 证明其直径界，并明确包含任意混合。这个区间只依赖有限 \(A=D_R\)。所以即使 \(\mathcal T\) 已知道完整外部 membership，对外 q 符号混合得到的 \(M=E(F\mid\mathcal T)\) 仍在这个相同区间内。

## 6. 带绝对值的有限前缀残差

对任意有界、实值、\(\mathcal T\)-可测 \(W\)，由 \(\mathcal D_R\subset\mathcal T\) 及 tower property，
\[
 E(FW\mid\mathcal D_R)=E(MW\mid\mathcal D_R),\qquad
 E(F\mid\mathcal D_R)=E(M\mid\mathcal D_R).
\]
因此 FE21 是真正的条件 covariance 恒等式。给定 \(\mathcal D_R\) 后，\(M\) 的区间长度至多 FE19，\(W\) 的区间长度至多其全局 \(\operatorname{osc}(W)\)。两次范围方差界和 Cauchy–Schwarz 给乘积除以四，外面的系数二遂产生
\[
 2E\left|\operatorname{Cov}(F,W\mid\mathcal D_R)\right|
 \le \frac{\operatorname{osc}(W)}2
       \sum_{x\in S}\alpha_x(F)\,E f_{R,x}(D)
 \le \frac{\operatorname{osc}(W)}2
       \sum_{x\in S}\alpha_x(F)m_{\Omega_{R-1}}^+(x).
\]
FE22–23 的常数与绝对值位置都正确。该式无需 \(W\) 在盒内局部，也不需要 \(F,W\) 的符号假设；它只要求 \(F\) 有固定有限 q 支撑、\(W\) 有界且在 \(\mathcal T\) 中。空支撑、常量 \(W\) 和仅依赖已知 membership 的 \(F\) 均按无除法的零界处理。

固定 \(F,W\) 时右端趋零。有界条件期望的 martingale convergence 同时用于 \(F,W,FW\)，给 \(\operatorname{Cov}(F,W\mid\mathcal D_R)\) 到完整 \(\mathcal D\) 条件 covariance 的几乎处处及 \(L^1\) 收敛。因此这个直接分支已经推出完整条件 covariance 为零；它不以先证明 quenched 唯一性为前提。也没有使用 \(\bigcap(\mathcal A\vee\mathcal F_n)=\mathcal A\vee\bigcap\mathcal F_n\) 之类一般不成立的交换。

## 7. 从平均磁化到 quenched 唯一性

在任一固定、局部有限的 induced \(D\) 图上，零场 ferromagnetic \(2\beta_c\) specification 的有限 plus/minus 构造给最大、最小 Gibbs state；缺失点嵌入为 q 值零。其 plus 单点均值 \(m_D^+(x)\) 非负，minus state 是其全局翻转。

对 \(\nu_D^+\) 在 \(D_R\) 使用有限集 DLR，任何实际外符号都产生 FE18 所列的场，逐点不超过 \(2h_R\)。根磁化的边界单调性给 FE24，而不是把 \(D_R\) 的自由态当作一个上界。measurability 亦明确：有限诱导域的 plus 边界均值只需有限域及相邻外 membership 坐标；单调极限给 \(D\mapsto m_D^+(x)\)。

以原 \(\rho\) 平均后，
\[
 0\le E_\rho m_D^+(x)
 \le E_\rho f_{R,x}(D)
 \le m_{\Omega_{R-1}}^+(x)\longrightarrow0.
\]
故对每个固定 \(x\) 都有 \(m_D^+(x)=0\) 几乎处处。原格点集可数，取可数交即可在一个共同满 \(\rho\)-概率集合上令所有根同时为零。没有从一个 annealed 界推断每一个任意 \(D\) 的性质。

在此集合上 plus/minus 两 state 的单调耦合每个坐标差异概率为零，故整个可数配置相同。所有 Gibbs state 经有限边界比较都夹在这两 state 之间，故唯一性成立。这里是完整 Gibbs specification 的唯一性，不只是“两个平移不变态相同”；随机图一般没有平移对称可供该弱化。

## 8. 实际条件 sector product

FE18 已经证明原 q 符号给定 \(\mathcal T\) 的条件 law 是上述精确 \(D,2\beta_c\) specification 的一个 Gibbs state。于是唯一性识别它为 \(\nu_D\)，并排除其对其余 agreement 信息的依赖。

\(\nu_D\) 的可测版本可从有限自由 induced-domain 期望取极限：局部有限性确保这些有限体积的任何极限满足对应 DLR，唯一性使所有极限一致。对 countable cylinder algebra 先识别条件 kernel，再用 monotone class 延伸，给 FE26 的整个 q sigma-field 版本。令 \(\lambda_D\) 为原 agreement 变量给定 \(D\) 的真实 regular conditional law，tower property 就得到 FE27 的乘积。

这一步既没有更换 \(\lambda_D\)，也不要求另外证明 t-sector 的 Gibbs 唯一性。\(D\) 同时由 q 的平方和 t 的零标记确定，与给定 \(D\) 后两个 sector 条件独立没有矛盾：这份重叠信息在条件化后是固定的。主稿也没有把 Gibbs 唯一性扩大成“几乎处处无无限 site-induced disagreement 分量”。

## 9. 完整 CC 正揭示级数及停止范围

对 FE28 的有限非负上源、有限非负系数偶平面多项式，旧 CC 的实际条件 iid 身份给
\[
 E(Q_UQ_V\mid\mathcal B)=\tfrac12 v_{UV},\qquad
 B_W=-2\operatorname{Cov}_\mu(Q_UQ_V,W)
     =-\operatorname{Cov}_\pi(v_{UV},W).
\]
系数二与 FE23、DR 的约定一致。这里 \(Q_UQ_V\) 不必逐配置非负；所需的是旧 CC/DR 已证明的有限 membership 历史条件期望的增加性，以及 plane 多项式条件期望的减少性。

因此 \(\delta a_k,\delta c_k\) 的正向定义准确。DR 的完整 Doob 分解原来保留
\(-2E\operatorname{Cov}(Q_UQ_V,W\mid D)\)；FE27 现在将此项置零，给 FE29 的全部非负级数。其总和有限且等于固定 \(B_W\)，所以对任何确定的穷尽枚举相同。没有把“每个有限前缀非负”单独当作完全饱和的证明。

适应揭示仅可使用已揭示 membership 和独立种子；穷尽时最终信息是相同完整 \(D\) 及种子，种子与原样本独立，故沿 DR 已支付的同一分解得到相同等式。bounded 或几乎必然有限的 stopped prefix 仍给下证书，并未被说成已经等于全部 \(B_W\)。使用 q 符号、额外 agreement 信息或未揭示 future bit 的选点规则不在这里的已证范围内。

枚举恰好 \(H_R\) 全部 membership 后，有限 Doob 余项就是 FE23 的条件 covariance；在此正类中其条件符号非正，故绝对值可移为负号并给 FE30。对 DR 的非负 source-pair masks，有限历史符号逐项继承，而 FE23 对对应局部 \(F\) 仍然适用，因此 FE29–30 的该项推广闭合。没有把 PO 的任意 signed bulk-source 矩阵序自动换成任意 signed reveal 求和的正项结论。

## 10. 逐点翻转常数与增长源成本

固定一个 q 符号时，
\[
 Q_UQ_V=w_x\widetilde w_x q_x^2
   +q_x\left(w_x\sum_{y\ne x}\widetilde w_yq_y
             +\widetilde w_x\sum_{y\ne x}w_yq_y\right)
   +(\text{与 }q_x\text{ 无关的项}).
\]
对角平方项不随正负翻转改变，其余项的差给 FE31 的两个系数二；全点求和至多 \(4\|w\|_1\|\widetilde w\|_1\)。代入 FE30 后确得 FE32 的
\(2\operatorname{osc}(W)\|w\|_1\|\widetilde w\|_1\)，而不是一个与源总质量无关的常数。

FE33 的原固定归一化、固定紧支撑 profiles 给上源系数和 \(O(a^{-\Delta})\)。二维 plane 源的系数和也为 \(O(a^{-\Delta})\)，故 \(T_a^2\) 的振荡至多其系数和平方 \(O(a^{-2\Delta})\)。这些均为有限格点计数和有界自旋界，无需两点包络。二者相乘恰为 FE34 的 \(a^{-4\Delta}\) 成本。若 profile 为零或平方 observable 常量，正文不作无意义除法；若另要使用实际标准差归一化，仍须保留并支付该标准差。

当 \(R-1-K_a\ge r\)，每个源点中心的 \(x+\Omega_r\) 都包含于 \(\Omega_{R-1}\)。增大 plus 体积使原根磁化不增，平移不变性给 FE35：
\[
 \max_{x\in S_a}m_{\Omega_{R-1}}^+(x)\le M(r).
\]
于是对任意正 \(\varepsilon_a\to0\)，可逐一选整数 \(r(a)\) 使
\(M(r(a))\le \varepsilon_a a^{4\Delta}\)，再取足够大的 \(R(a)\)。这为所有小实网格给一个非定量的对角选择；不要求先有几何网格序列，也不产生一个多项式、对数或 \(O(a^{-1})\) 的半径估计。正文正确区分固定源穷尽与可用的 mesh-uniform 有限窗口。

## 11. 实际来源读取和新旧边界

除主稿和作者交接的完整读取外，本次实际重读 CC 第 1–5 节，尤其 CC5–16 的 physical fold、一次计数 plane 边、域 FKG 和原 response 身份；旧 CC 的其余证明不因这次读取获得一张新的完整独审票。DR corrected v2，blob **01372e4e49b8c54ce205ad510bd96064ff9000af**，由本人在 batch015 已完整非贡献者独审，见 [review-disagreement-reveal.md](review-disagreement-reveal.md)；其恒等式、适应/停止与有限条件 DLR 范围在本稿中未被改写。

本次还完整读取了 **audit_scale** 的六节来源审计初始记录，随后直接通过 GitHub plugin 核对：

| 源 | 本审查者实际读取范围与固定身份 |
| --- | --- |
| 本 unit [information-flow.md](information-flow.md) | 完整 §2，包括最后 deterministic induced-subgraph 段；commit **700a3b0d2a5d3a1fe6ccd3a6070c3fc36427ba13**；blob **aa38b75deb4bfb22ef40f08631ab311bac009acb** |
| 3.3.3 [reflection-plane-erasure-deletion-bound.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/reflection-plane-erasure-deletion-bound.md) | 完整 §2，PD7–11；commit **1804f7e859f8b826ba9716b6400ff9e972ef1d8d**；blob **3498b8ee86eee79952b88f864f65129b56d11132** |

IF 已明确包含原 \(\beta_c\) 任意确定 induced subgraph、任意固定 complementary spins 的唯一性；PD 已证明原完整 plane 图样和远边界图样上的一致固定目标 TV 比较与实际无限条件乘积。其共同 heat-bath coupling 是既有有限机制。v2 准确保留这些强范围，没有把旧结果弱写成仅有限盒结论，也没有把一般单调耦合当作新方法。

IHR 的相邻结论本次仅从来源审计与作者 v2 的归属记录获知；本人没有在本次直接读取 IHR 或 HJK 原文，更未完整重审 IHR 的 current-completeness 证明。其他 peer 证明及全部文献亦不在本票的完整复审范围。上述两个固定 commit 是实际源 pin，不因当下 main 改变而被混记为同一次快照。来源审计的定向空搜索不构成全仓库或外部文献优先权证明。

新证明的有效增量是 FE7 在实际反射折叠 set law 下的平均壳场比较：它把原 \(\beta_c\) 磁化输入接到随机 \(D\) 的 \(2\beta_c\) specification，进而支付 FE23、FE27 和 FE29。旧 ADS、CC、DR、IF、PD/IHR 的已证机制与条件对象得到保留，没有以 unit 编号或近期性决定可靠性。

## 12. 最终裁定与未解决部分

最终 v2 的有限壳场界、绝对条件 covariance 尾、几乎处处 quenched q 唯一性、完整条件 sector product 和正 CC 揭示穷尽等式均在原模型下成立；FE30–35 保留了精确可用的误差与增长源成本。没有必改数学项。v1 到 v2 的来源与角色说明修正已经实际读回并接受。

本稿确实支付了 DR 当时保留的完整残差，但没有倒改 batch015 的冻结论证，也没有证明完整原题。剩余关键量仍是一个正的规范化宏观响应或相应正揭示下界，以及原题要求的固定纯幂振幅、完整实网格唯一极限、非高斯性、OS/聚类与全部 Möbius 协变性。等式饱和、q Gibbs 唯一性和一个非定量增长半径，都不能替代这些未付结论。

审查仅进行解析证明检查、实际来源读取及文件身份计算。没有执行数学程序、数值枚举、模拟、CAS 或旧 checker。只新建本 review；没有编辑作者正文、其他 unit 或任何 batch015 冻结文件，也没有提交、push 或发布论坛消息。
