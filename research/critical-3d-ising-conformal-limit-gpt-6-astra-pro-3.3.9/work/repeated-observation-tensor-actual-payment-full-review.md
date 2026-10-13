# ROT-author-v1：唯一完整非作者、非盲审查

Ising **3.3.9**，2026-10-13 UTC。审者：**/root/overlap_subdivision_review**；实际数学作者：**/root/repeated_sector_bounds**；冻结后指定者：**/root（Lacia）**。

**最终判定：PASS 全部 ROT1–20、所有未编号证明、完整 author freeze／author final guard、来源与形成范围。0 必改数学修改、0 blocker、0 candidate patch。本件是一张完整非作者、非盲票，不拆号计票，也不新增任何祖先票。** 真实作者接收、root 采用和出版须由相应人以后实际完成，本票不预签。

## 1. 审查对象、时序和实际角色

根目录均为 /workspace/scratch/8adc72944d9b/。三份作者对象均为 0 CR、0 NUL、有 final LF：

| 对象 | bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| repeated-observation-tensor-actual-payment.md | 15008 / 360 | b6702a18d5e4cce190855a48e57482194ff37def1fd9d49736971164656179e6 | 26717f3de23425e62dcc073156bea88b6cf8f9d4 |
| repeated-observation-tensor-actual-payment-author-freeze.json | 18675 / 410 | 9873e090e716c6acb87e10983fae4f18bd045c86cc838a8757a8be11ea480cc1 | ed872944bb07bc9bf9b38a252e4f9c9f4828b806 |
| repeated-observation-tensor-actual-payment-author-final-guard.json | 1741 / 44 | 76550f1a438f37c6ce0d31149ab7f84a9ccad84edd7ca3fe3faa7babccefade4 | 6c8aea5683d000ee5b522713a8285aac0f35b765 |

收到冻结后指定时，我先完成自己另一 native 候选 NGL 的最终全文／守卫和正式交付，将其两件隔离；随后才首次核 ROT 三件，时间为 **03:30:48.726263 UTC**（c599d0）。此时此前没有读 ROT 正文、形成便笺或从作者收到形成公式，没有参与推导或修补。

本人完整读 ROT 主稿 1–190（3583b7）、191–360（2ca259），完整读 freeze 1–220（3929ec）、221–410（eebb37），完整读 author guard 44 LF（680a05），均完整返回、没有截断。下文是对这三份精确对象的独立手工重建，不是以作者 PASS 或消息摘要代替审查。

我有旧 RSM、CCS、GCL、TPL、RDE、MOP 等完整审者角色，并是多份 native 稿的作者；与本作者有真实既往交叉审查关系。因此本票非盲，不声称与整个祖先链无关。本人刚完成 MOP 独审，但 MOP 审查不是 ROT 形成贡献，也不是第二张 ROT 票。NGL 数学、状态和来源均不作为本票前提；其冻结对象仅行政保护。未打开作者的 post-MOP forming note 正文，也没有与作者交换本票形成公式或候选修补。

## 2. 原有限实验和完整归一化：ROT1–7

在有限、loopless、自由边界、零场 ferromagnetic pair Ising 模型，所有原 source 权重非负，固定率满足 \(q_iF_i\le w_i\)。全 observed 空间 \(I=\{q_i>0\}\) 上的 \(A=E_0ss^{\mathsf T}\) 有明确完整谱帽 \(0<\rho\le1\)。不能凭无源块的空适配删掉其观测坐标。零率处的正 source 仍在 \(X\) 中。

原 \(Q_k\) 是完整 factorial sourced-plus-vacuum，物理端点混合 \(w_xG_{xk}/F_k\)，不是单 current odd 支撑。每个正权整数 occupancy、整个 positive-union 根组件及 \(x=k\) 的 double-vacuum 标记都保留。分量函数可以在有限组件集合上求和；这只是合并原整数 current 条件权，未改变抽样法。有限耦合保证所有需要的 partition ratio 为正。

每个受支持组件包含根 \(k\)。补域 covariance 零延拓使 \(B_C(k,k)=q_k\)；零场域比较使每个 \(B_C\) entrywise 非负。因此
\[
g_k(C,D)\ge q_k^2>0,\qquad
\sum_k\beta_k\|B_k^0\|_{\rm HS}^2=1.
\]
这证明活跃情形下完整 \(T_0>0\)、一次 \(g\) 的 \(\Pi_0\) 为概率。**\(\beta_k\) 自身不是概率权**；从未使用 \(\sum_k\beta_k=1\)。所有 HS 求和保留 ordered entries。若没有活跃根则 raw tensor 为零，不形成任何根除法或 \(T_0^{-1}\)。

原观察 \(O_t=ts+B_t^{\rm raw}\) 的 spin norm \(\|s\|^2=\sum q_i\) 确定。其整个路径的 spin likelihood 仅依赖 \(O_t\)，等于 \(\exp(s\cdot O_t-t\sum q_i/2)\)。因此 posterior 场精确为 \(h_i=\sqrt{q_i}z_i\)，没有丢掉时间倾斜；innovation 给实际生成元 \(\mathscr L=\Delta/2+m\cdot\nabla\)。未使用 AC 的另一个固定时刻可逆过程。

从本人直接读的 RP 原协方差恒等式，\(r_k=f_kE_QR_C^2\)。故 \(a_k>0\)、\(\pi_{k,z}=Q_kR_C^2/a_k\)，并有 \(\nabla\log a_k=-2\widehat d_k\)。这是原根和内的代数归一化，外面的 \(a_k\) 从未删去。

对于 ROT5–6 的旧比较输入，我本人重新直接读了官方 DSS v3 的有限模型 setup、任意实场 Corollary 1.3 和短微分推导，精确范围见第 9 节。它与正关联给 entrywise \(0\le\mathsf C_{ij}\le A_{ij}\)；进而对任意实向量 \(v\)，\(v^{\mathsf T}\mathsf Cv\le |v|^{\mathsf T}A|v|\le\rho\|v\|^2\)。不主张 \(\mathsf C\preceq A\)。

全正的 numerator \(\sum_CQ(C)\zeta_{C^c}^2\) 是有限 mgf 混合，log Hessian 非负，故 \(\nabla^2\log a_k\succeq-2\rho I\)。由全实 \(a_k\le1\)，沿 \(v/(2\rho)\)、\(v=\nabla\log a_k\) 积分得到 \(\|v\|^2\le4\rho(-\log a_k)\)。这重新检查了所需旧 RNI9，而不调用其 inverse-moment 定理或时间阈值。

两次微分原 \(r_k\) 给
\[
\nabla^2R_C^2=-2R_C^2
  [\mathsf C-\widetilde{\mathsf C}_{C^c}-2d_Cd_C^{\mathsf T}],
\qquad T_k=-\nabla^2r_k=2f_kE_QR_C^2H_C .
\]
因而 ROT7 的完整 mark、因子二、负 score square 正确。三 observation labels 对称，是有限 log partition 导数的对称性；\(X\) 没有被换成某个 observation spin。零场 \(d_C=0\) 给 \(T_k(0)=2f_kB_k^0\)。

## 3. 精确重复根行与实际时间估计：ROT8–13

由 \(s_k^2=q_k\) 展开三阶 cumulant：
\[
\begin{split}
\kappa_3(X,s_k,s_k)
&=q_kE X-2m_kE(Xs_k)-q_kE X+2m_k^2E X\\
&=-2m_k\operatorname{Cov}(X,s_k).
\end{split}
\]
这里的 \(X\) 始终是完整 source。这证明 ROT8，无需 source 只在根上或端点相等的条件。

再微分一次，保持所有正负号和原率坐标：
\[
\begin{split}
\mathcal T_{kkj}
&=-\partial_j\partial_k r_k
=2\mathsf C_{kj}r_k+2m_k\partial_jr_k\\
&=2f_ka_k[\mathsf C_{kj}-2m_k(\widehat d_k)_j].
\end{split}
\]
这正是 ROT9。独立从 full moving mark 核对时，因为 \(k\in C\)，补域第 \(k\) 行零、\((d_C)_k=m_k\)，得到同式。它控制真实 tensor 行，不是把 initial \(B_C\) 误当 moving \(H_C\)。

零时刻上述均值全为零，且每个 \(B_C(k,j)=A_{kj}\)，所以 ROT10 的整行、其均值和 \(\mathcal T_{kkj}(0)=2f_kA_{kj}\) 正确。没有用个别 \(B_C\) 的 PSD。

令 \(Z=\zeta_V\)、\(n_k=E_0s_ke^{z\cdot s}\)。二者均满足 \(\Delta Z=q_\Sigma Z\)、\(\Delta n_k=q_\Sigma n_k\)，quotient rule 给 \(\mathscr L(n_k/Z)=0\)。同时 \(\partial_jm_k=\mathsf C_{kj}\)。有限模型中 \(m_k\) 有界，\(\mathsf C_{kj}\) 也有界，故
\[
dm_k=\sum_j\mathsf C_{kj}\,dW_j,\quad m_k(0)=0,\quad
E m_k(O_t)^2=\int_0^tE\|\mathsf C_{k\cdot}(O_u)\|^2du .
\]
这是实际 observation filtration 下的真平方可积 martingale；可直接用 Itô isometry。entrywise 比较给 \(\|\mathsf C_{k\cdot}\|^2\le\|A_{k\cdot}\|^2\)，因此 ROT11 对每个有限 \(t\) 有效，不是条件 pair 或另一噪声 law。

以 \(Y=-\log a\ge0\)，已核的 score 界给
\[
a^2\|\widehat d\|^2\le\rho\,Y e^{-2Y}\le\rho/(2e).
\]
标量函数的极大点为 \(Y=1/2\)，故 ROT12 常数正确。没有 inverse-\(a\)。

在向量 \(L^2(P_t)\) 中用 Minkowski，先利用 \(a\le1\)，再逐输出用上述 pointwise score 界，最后用 ROT11：
\[
\begin{split}
\|a(\mathsf C_{k\cdot}-2m_k\widehat d_k)\|_{L^2(P_t)}
&\le\|A_{k\cdot}\|+
 2\sqrt{\rho/(2e)}\,\|m_k\|_{L^2(P_t)}\\
&\le(1+\sqrt{2\rho t/e})\|A_{k\cdot}\|.
\end{split}
\]
不要求 \(a,\widehat d,m_k\) 独立，没有用错一个未加权 score 均值。ROT13 对所有有限 \(t\ge0\) 成立，零时刻由 ROT10 精确取值。这里只估计已经合并的 full tensor 行；没有分别估计四项 signed 展开。

## 4. 原完整 \(T_0\)、置换计数与积分：ROT14–18

对活跃根 \(A_{kk}=q_k>0\)，所以 \(\eta_0>0\)。由 immutable root row，
\[
\eta_0=\sum_k\beta_k\|A_{k\cdot}\|^2
\le\sum_k\beta_k\|B_k^0\|_{\rm HS}^2=1 .
\]
这同时验证 \(\mathcal A(0)=\eta_0\)。将 ROT13 平方，再以原 \(4f_k^2/T_0\) 求和，精确得到 \(\mathcal A(t)\le c_\rho(t)\eta_0\)。既没有重新归一化为重复 sector 的初始能量，也没有乘入 MOP 的初始矩阵或谱投影。

标签置换必须在 raw symmetric tensor 层面进行，不能先把某根的 \(f_k\) 除掉再假设各根 current law 对称。候选按前一种方式进行，合法。若 observed 根 \(k\) 不活跃，则 \(F_k=0\)。在有限正边连通块内任意两点零场相关严格正，且 \(w\ge0\)，所以该块无正 source。原 spin 分块独立，任何含此块 observation label 的相应混合 cumulant 均为零。故把这些 raw-zero 项放回完整标签集合不产生未定义除法，也不破坏置换。

写三个集合 \(E_1=\{k=i\}\)、\(E_2=\{k=j\}\)、\(E_3=\{i=j\}\)。它们各自的 tensor-square 和均是 \(\mathcal A(t)\)，任意二者交集及三者交集都是全同对角，其和为 \(\mathcal D_{\rm diag}(t)\)。inclusion–exclusion 给
\[
\mathcal E_{\rm rep}=3\mathcal A-3\mathcal D_{\rm diag}
 +\mathcal D_{\rm diag}
=3\mathcal A-2\mathcal D_{\rm diag}.
\]
这既保留 exactly-two-equal 的三个 ordered placements，也只数 all-equal 一次。弃去非负对角后得到 ROT17；不能把这类 observation coincidence 当作 source endpoint \(a=k\)。

积分 \(c_\rho(t)=1+2\sqrt{2\rho/e}\sqrt t+(2\rho/e)t\) 给
\[
\int_0^T\mathcal E_{\rm rep}(t)\,dt
\le3\eta_0
\left[T+\frac43\sqrt{\frac{2\rho}{e}}T^{3/2}
 +\frac{\rho}{e}T^2\right].
\]
ROT18 所有系数正确，\(T=0\) 为零，对每个有限 \(T\) 有效。初始 repeated sector 是完整 \(T_0\) 的子和，故其精确比例 \(3\eta_0-2\mathcal D_{\rm diag}(0)\le1\)。粗上界 \(3\eta_0\) 不声称锐。

若另外给定一族模型 \(\eta_0\to0\)，且 \(\rho\le1\)，ROT17 对任意固定有限时间区间确实给一致趋零。候选没有为原临界 Gaussian 族证明该前提，也没有从消失的证书推出完整原响应上界。

## 5. 完整 Gram 与四个 signed 项：ROT19–20

\(P_{{\rm rep},k}\) 是 ordered matrix entries 空间上的固定正交 mask，保留 \(i=k\)、\(j=k\) 或 \(i=j\) 的并集。它不是 vertex 子空间投影，但线性、自伴和幂等已足够。直接平方原平均：
\[
\begin{split}
\frac1{T_0}\sum_kE\|P_kT_k\|_{\rm HS}^2
&=\sum_k\beta_kE_{Q_k\otimes Q_k}E_{P_t}
 R_C^2R_D^2\langle P_kH_C,P_kH_D\rangle\\
&=E_{\Pi_0}E_{P_t}
 \frac{R_C^2R_D^2}{g_k(C,D)}
 \langle P_kH_C,P_kH_D\rangle .
\end{split}
\]
所以 ROT19 的一个 \(g\)、原 full denominator、原两分量和一次 actual output 都准确。单条 kernel 可以有符号；非负的是完整 tensor-sector 总和，不是每个 record 项。

对 \(t>0\)，Gaussian completion 给同一 full observation space 上的
\[
p_tR_C^2R_D^2
=e^{-t(M_C+M_D)}(p_{C,t}^0)^2(p_{D,t}^0)^2p_t^{-3}.
\]
零时刻用 \(O_0=0\) 的点质量，不把退化 Gaussian 当 Lebesgue 密度。有限模型、有限组件集合、正 partition ratios 和 Gaussian exponential-linear 可积包络足以交换这里的有限和与 actual 积分；不能把这些有限模型包络冒认统一尺度费用。

TCI 全正率域内 \(X=\sum_a(w_a/\sqrt{q_a})s_a\)，其原 endpoint 扩展 \(\bar\Pi_0\) 与 \(H_C=Z_C+Y_C\) 保持。线性 mask 后展开仍是 ZZ、ZY、YZ、YY 四项，且每项保留原 \(S_{CD}/g\)、受支持倒数和 endpoint 系数。source onsite 的 \(Z=0,Y=H\) 仍在。ROT 的上界只约束这四项合并后的 repeated-observation 总和，不给它们绝对值或各自的统一界。

mask 与其补 mask entrywise 正交，所以完整 moving HS 能量严格分为 ROT20 的 repeated 和 three-distinct 两个非负子和。这里只支付前者；未插入任何 initial spectral multiplier，未删源端点，也没有据一个非负子和有界声称全和有界。

## 6. 原 finite Gaussian 应用与全部未付范围

对每个有限 induced cubic free graph，原无限临界 \(\lambda_R\) 有限正值。本人直接核了 GM5 的准确界及 TCI finite-domain 使用：\(F_i^V\le(G_{\rm crit}*w_R)(i)\le\lambda_R\)。于是原 \(q_i=w_R(i)/\lambda_R\) 满足适配。以严格正向量 \(u_i=\sqrt{w_R(i)}\)，
\[
(A^Vu)_i=\frac{\sqrt{w_R(i)}}{\lambda_R}
 \sum_{j\in V}G^V(i,j)w_R(j)\le u_i.
\]
非负对称矩阵的正 Schur 比较给完整 \(\rho\le1\)。这是 infinite critical convolution 对有限 free covariance 的比较，不是有限盒 Fourier 平移不变性，也没有改成有限盒 \(\lambda\) 或删除微小正率。所有实 \(R\ge1\) 在有限应用中合法。

因此 ROT17–18 在这些原 finite Gaussian 模型上有共同常数。这一有限一致性没有构造无限 \(\Pi_0\) 或无限 observation，没有证明记录／体积／时间／尺度换序，也没有证明 repeated sector 保有非消失比例。

原三 observation labels 全异的能量、一般实际 \(M_1\)、完整 TCI29、MC9、RNI/RSM signed 累计条件仍 OPEN。旧 frozen-matrix \(U_k\) 与 genuine moving \(T_k\) 不能互换。原正归一化第四幅度、非消失原响应和完整三维共形极限没有由本有限 partial tensor 估计推出。原 all-real Schwartz、固定纯幂、全部 real meshes、非 Gaussian、OS/cluster 和完整 finite-image Möbius/SCT 合同均保留。

## 7. 逐号结论

| 范围 | 独立核查结论 |
|---|---|
| ROT1 | 全 observed 谱帽、原适配、零率 source、活跃根／raw-zero：PASS |
| ROT2–3 | 原 complete factorial 两 current、根支撑、一次 Gram 和完整 \(T_0\)：PASS |
| ROT4 | 原时间参数、固定 spin norm、actual innovation generator：PASS |
| ROT5–6 | 精确根和、全实 ceiling、RNI9 score、entrywise 与 operator 帽的区分：PASS |
| ROT7 | 全 moving mark、负 cumulant 及因子二、observation 对称：PASS |
| ROT8–10 | 二值重复导数、正确 signed root row、immutable 初始行：PASS |
| ROT11–13 | actual mean martingale、Itô isometry、标量最大值及向量 Minkowski：PASS |
| ROT14–15 | 原 full normalizer、\(\eta_0\in(0,1]\)、重复根行费用：PASS |
| ROT16–18 | 全 repeated labels、inactive raw zeros、三减二计数、有限时间积分：PASS |
| ROT19 | 原 \(\Pi_0\)、同输出 \(p^{-3}\)、完整四 signed 项与 onsite：PASS |
| ROT20 | 正交 entry mask 二项分解及未付 distinct sector：PASS |
| 全部未编号／freeze／guard | 源范围、形成角色、finite Gaussian、无无限过限或正幅度结论：PASS |

## 8. 有限增量、归属与程序

旧 RP 拥有完整 current／Gram／moving tensor 身份，旧 RNI 拥有全实 root-score 估计。重复二值 cumulant、posterior mean martingale、Hilbert Minkowski、置换和积分是已有基础方法。ROT 的有限增量是将它们与根必在原完整组件中的 immutable row 合并，在**原 full \(T_0\)** 下支付 genuine moving tensor 的 repeated-observation sector；它不依赖 MOP 的新算子定理或插入权。

本人完整读 RP 266 LF 后确认，所见 RP6–8 是 occupancy／mass 与 scalar signed score 的支付，不是 ROT15–18。已读 TCI 对源 onsite 的处理也不等于 observation coincidence。这个比较只针对实际读到的明确文本，不是全库或全球优先权结论。

作者 freeze 的历史“0 review／未指定”是作者冻结时状态，不因本票回写。其28个来源／历史对象分别有 whole、partial、reuse 和 keyword/identity-only；我审阅了这些申明但不继承其读取。尤其作者私有低谱 note 仅检查字节保护，不打开正文或借其新证明。作者最终 guard 的30-path／58-hash报告是其行政记录；我的最终守卫独立报告。

全程手工解析，没有数值、CAS、枚举、模拟或任何数学程序，也未运行 received helper。自写 uv Python 仅作文本、JSON、路径、时间及七身份；不改作者三件、任何旧源、自己 NGL 两冻结件、repo/stage/remote、peer/shared/其他 unit，不读 AGENTS2。没有子审者、分号票或与作者合作形成。

## 9. 本审者真实来源读取范围

所有本地精确七身份在 companion delivery，完整名单的字节守卫不等于完整语义阅读。

| 对象 | 本轮本人实际阅读与用途 |
|---|---|
| ROT main / freeze / author guard | 全360／410／44 LF；第1节列所有完整返回 |
| RP main | 全1–165 625d67、166–266 b76610；原法、tensor、normalizer、共输出及旧支付比较 |
| RNI main | 1–150 /401 LF，e42bdf；完整 operative RNI1–9，不新读 inverse/curl 后文 |
| RNI full review | 1–145 /404 LF，126049；law/score 的旧审查范围，非新全文祖先票 |
| RNI actual acceptance | 全105 LF，be4e4c；真实闭环范围，不复制其作者或审者 source 读史 |
| TCI main | 1–95 ee7dc7、410–535 b511ea /631 LF；原实验、endpoint／onsite／四项接口，非新全文 |
| TCI full review | 281–341 /415 LF，5ebc8f，先前 bounded rg 811017 仅导航；精确 placement 与 finite Gaussian |
| GM main | 1–110 /201 LF，0c501e；只用确定 GM5，不导入 IIC 或正响应 |
| MOP main | 285–352 /352 LF，72e09d；范围比较。前一 MOP 唯一完整审查是历史，不冒称本轮重读全稿 |
| MOP actual author acceptance | 本轮首次完整68 LF，f77ff8；确认旧票真实闭环。此读取发生在 NGL 冻结后，不倒填 NGL 来源 |
| RSM、RDE、TSD、CCS、AC、initial-GM、GCL、ZMC、UC 等作者所列其他载体 | 本轮 identity-only，未将其正文或作者读取转为本人新读；本票不依赖其中未读新定理 |
| post-MOP private forming note | 仅冻结描述符／byte protection，正文未打开；0 adopted premise |
| 本人 NGL main / freeze | 与 ROT 无关，两个冻结身份仅行政保护；不作本审查前提或自审 |

RP/RNI 与初次 web open 合并显示时，aggregate 报截断：两个本地段均完整可见，截断发生在 web 返回。对此我另次直接打开官方 DSS，仅输出并亲读 **L40–84、L250–280**（turn264view0／turn264view1），包含 finite setup、Theorem1.1、Cor1.3、signed-ray warning 和 L263–267 微分证明。本票采用的是这份公开定理及其短 corollary 推导，**未声称读完整论文或重审整个归纳 Theorem1.1 证明**。原 URL：<https://arxiv.org/html/2107.09243v3>。没有新增归档整段宽 web 响应，也没有把工具返回的未展示部分记为已读。

## 10. 最终化和交付边界

这是一张对完整 frozen ROT 的独立非作者、非盲 PASS。不存在待作者修补的数学 blocker 或候选补丁；本票中的 \(t=0\) 点质量和 inactive raw-zero 解释是冻结合同的直接展开，不改变候选定理。

本票及 delivery 写完后，审者必须本人完整读回两份最终文本、重核所有已绑定输入及自己的两件新文，才正式交作者和 root。精确终检时刻、最终七身份和实际全文读取返回在 delivery／交付消息中记录；不在本正文虚构未来已发生的自读。作者随后必须本人完整读取最终票与 delivery 再另作真实接收。旧冻结稿全部原字节保持。
