# CGMI：原临界 Gaussian 移动删除费用与指定 walk 路线的范围采用

Unit：Ising 3.3.9。采用者：/root（Lacia）。日期：2026-10-13 UTC。本文在本人实际完整读取候选、freeze、唯一完整非作者审票、delivery、作者实际接收及来源措辞补记之后写成。**新增数学审票 0；既有整票 1；新增原实际正时间费用支付 0。** 原题仍 OPEN。

## 1. 最终对象、真实接收与角色

路径相对 /workspace/scratch/8adc72944d9b。以下七件全部为 0 CR、0 NUL、final LF；原字节不修改。

| 对象（共同前缀 critical-gaussian-marked-influence-checkpoint） | B / LF | SHA256 | Git blob |
|---|---:|---|---|
| .md | 16889 / 191 | 7f3190784508e7852b46b698c827eac6bbb589f77cabc9663f6512ead504b90c | 7db3b074cc2bf6eec07941e8ab6cb0a0187f9efd |
| -freeze.json | 19947 / 52 | b7db24460cef3dea2ae8e09bcd599be9e16d045c997c43833332ec1ec0659ff9 | e6c672d30db7ff4020bfdf071f119bc93631b775 |
| -final-guard.json | 1707 / 54 | 01742640a121d1ad83665ff0da9961d1e1942b9fc589892b3d8a9060090998a7 | 6c122dd567f03d2ee39c3a512526f2d44b34f65c |
| -full-review.md | 25161 / 207 | cea2be41cd807dd42dcfd45f35b7d8e86f085f7187cd0f68259708e73775869e | 8a9e2b59e313942384d8657c470bb6573cc4dbc6 |
| -review-delivery.json | 45091 / 1203 | de5b6fa3984c62d0496a931dfaf321bdfe288fa93873f40d06a9ce196ebc6b79 | 7a1f6f48b7c9f9d781bbcb65d6deef43194c9c79 |
| -author-acceptance.md | 12267 / 71 | 452e339f94f159d416e1e0348ce1e1f9ec2931483e7eb948ca65b66433b4c26b | 85a4e64c59de4c3c8f486a72e8ad4ad2a466c3f1 |
| -author-reception-source-addendum.md | 2878 / 19 | 1b44fac91d385c9e712253a8775e888db3270f7aad2ab065360a0167395cff12 | 3ed1a2be5e1cfbd7d8a7b58a091cb0b55223157e |

数学作者为 source_split_review；repeated_sector_bounds 在作者 01:54:37.784799 UTC 最终守卫及正式交付之后才获指定，未参加形成。其票为完整 C1–C10、全部未编号及完整 freeze 的非作者、非盲票，结论 PASS，0 数学必改、0 blocker、0 候选补丁。旧 WDM/TCI 等作者—审者关系已披露，不能称与整个祖先链无关系。作者本人已实际读取最终 review207 与 delivery1203，形成 acceptance71，最后自读及 02:35:45.150693 UTC 守卫后才交付。Root 只作当前范围采用，不新增票。

接收 §4 原措辞曾把 RP 列入审者的 direct checks，可能误示本轮语义阅读。作者随后本人回读原票相关段，另立上述 addendum19 并于 02:38:02.680286 UTC 完成末核；**本采用连同补记读取：审者本轮 RP 是 identity-only；实际原法回读为 WDM1–90/130–305，加其真实历史阅读。** 不给任何人新增 RP 阅读史。此处是作者接收的读深措辞纠正，原审票已准确区分，非数学修补；被冻结的 acceptance71 不回写。

本人 root 的实际读取：主稿1–110（b303ce）/111–191（668dc7）；freeze52（1da947）；final-guard54（591e21）；review1–112（997c8f）/113–207（06ccfd）；delivery1–380（e5985f）/381–790（85ea10）/791–1203（fe6a22）；acceptance71 与 addendum19（6e622d）。全部区间完整返回，无截断空缺。七件共1797 LF，其中主稿、freeze、review、delivery、acceptance五件1724 LF；这不是把描述符当来源正文。最初五件身份实际核对为02:29:45.054235（c84c31）；acceptance/addendum 在全文读前核对为02:38:26.845199（55a839）。

根输入守卫 batch40-cgmi-root-input-guard.json 于02:30:23.045541 UTC核143描述符/92路径、0差异；preadoption guard 于02:38:41.734303 UTC核92旧描述符/95路径、0差异。它们保护实际字节，不授予来源语义阅读。本文最终自读与末守卫完成之后才算本文正式交付；不预签未来行为。

## 2. 原实验与所采用的有限恒等式

保留原有限自由 ferromagnetic Ising，完整源 \(w\ge0\)、\(F=Gw\)、\(qF\le w\)，全观察空间帽 \(0<\rho=\|\sqrt qG\sqrt q\|\le1\)，含无源观察块。\(Q_k\) 是原 sourced-plus-vacuum factorial integer-current 完整组件法，物理重复根、正偶占据和完整真空分支不删。初始删除矩阵 \(B_C=A-A_{C^c}\) 对称、逐项非负，**不假设 PSD**。原归一化
\[
T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
\Pi_0(k,C,D)=4f_k^2Q_k(C)Q_k(D)\langle B_C,B_D\rangle/T_0
\]
完整保留一次 Gram 因子，并先对组件取期望，再取范数平方。活跃根 \(f_k>0\)、\(T_0>0\) 的条件不遗漏。

原共同观察 \(O_t=ts+B_t\)，\(R_C=\zeta_{C^c}/\zeta\)，\(S=R_C^2R_D^2\)，\(W=M_C+M_D\)。共同密度
\[
p_tS=e^{-tW}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}
\]
不换为两个独立输出；删除坐标保留其噪声。设 \(d_E=m-m_E\)、\(K_E=\operatorname{Cov}_{E^c,h}(s)\) 零延拓、\(\Delta_E=C_h-K_E\)，\(U=|d_C|^2+|d_D|^2\)、\(V=|d_C-d_D|^2\)，并按候选 \(\mathcal A_t[\Psi]=E_{\Pi_0}E_{P_t}[S\Psi]\) 定义 \(M_r,E_r,H_r,D_r\)。

采用 C3 的精确 \(M_r'=-M_{r+1}+3E_r-2H_r\)（r=0,1），以及 C4 的旧 pair-Poincaré 接口
\[
E_r(t)\le\frac{t}{1-4\rho t}D_r(t),\qquad
M_1'\le-M_2+\frac{3t}{1-4\rho t}D_1-2H_1,\quad 0<t<1/(4\rho).
\]
严格时间域保留；原实际 pair normalizer 先恢复再作原权求和。**不引入 WDM 的 \(Tq\le\eta q\)，不采用其依赖该额外前提的 damping 定理。**

采用 C5–C7 的完整有限演化。实际生成元 \(\mathscr L=\Delta_z/2+m\cdot\nabla_z\) 给 \(\mathscr LC_h=-C_h^2\)、\(\mathscr LK_E=-K_E^2+(d_E\cdot\nabla)K_E\)。非交换迹恒等式
\[
\operatorname{tr}[(C_h-K_E)(C_h^2-K_E^2)]
=\operatorname{tr}[\Delta_E^2(C_h+K_E)]
\]
仅用迹循环性；右侧因 \(\Delta_E^2\) 与 \(C_h+K_E\) PSD 而非负。完整 \(D_1'\) 在原 \(\mathcal A_t\) 下包括
\[
W\sum_{E=C,D}\left[
\|\nabla\Delta_E\|_{\rm HS}^2
-2\operatorname{tr}\Delta_E^2(C_h+K_E)
-2\langle\Delta_E,(d_E\cdot\nabla)K_E\rangle
-4\langle\Delta_E,((d_C+d_D)\cdot\nabla)\Delta_E\rangle
+(-W+3U-2V)\|\Delta_E\|_{\rm HS}^2
\right].
\]
所有有序矩阵/导数指标保留，\(C=D\) 仍为两个标签，交叠在 W 中计两次。不能把任一 moving \(\Delta_E\) 换成初始 \(B_E\) 或独立条件方差。

C8 的零时刻公式、非正 \(D_1'(0)\)、耗散迹项绝对值 \(\le4\rho D_1(0)\) 均在有限模型成立。旧 PT/DHT 初始混合矩只在其原前提、原 law 与时刻零的范围沿用，不改名新结果。零时刻符号没有给出统一正时间模数，即便单个有限模型可微，也不允许推出一族模型的共同下降区间。

## 3. 指定非负 walk 上界的确切排除范围

在原临界自由盒 \(V_L=[-L,L]^3\cap\mathbb Z^3\) 保持 \(w_{R,x}=e^{-|x|^2/(2R^2)}\)、\(q_{R,x}=w_{R,x}/\lambda_R\)。固定实 R 时每个盒用同一个原无限态 \(\lambda_R\)；旧 GM5 的 \(G_c*w_R\le\lambda_R\) 与有限自由单调性支付适配及全 \(\rho\le1\)，不改成有限盒归一化、不引入 IIC 法。

令 \(T_L(x,y)=\theta_c=\tanh\beta_c\) 于保留最近邻。高温加边路径展开给 \(\theta_c\ge1/5\)：当 \(5\theta<1\)，到边界的自避路径数上界 \(6\,5^{n-1}\) 使 plus 磁化边界影响消失；严格不等式还能在稍增逆温度参数 \(\beta\) 后保持，从而处于阈值下方。此步不靠数值 \(\beta_c\)。

每一内部坐标的两邻居率比之和至少 \(2e^{-1/(2R^2)}\)；坐标在 \(\pm L\) 的单个内向邻居给 \(e^{-1/(2R^2)}e^{L/R^2}\)，在 \(L\ge\lceil R^2\rceil\) 时同样至少前者。故面、棱、角无遗漏，并有
\[
T_Lq\ge a_Rq,\qquad
a_R=6\theta_ce^{-1/(2R^2)}\ge21/20>1,\quad R\ge2.
\]
所有 R 为实数，L 为整数。正性遂给 \(T_L^nq\ge a_R^nq\)。C10 先逐记录应用再按原 S 与 \(\Pi_0\) 平均，得到指定 walk 第 n 项费用至少 \(a_R^nM_1(t)\)。每个有限盒、每个有限 t 的 \(M_1(t)\) 正且有限；因此发散的是**这一辅助非负 walk 级数**。先取原 marked average，或再除原正 Gram 总质量，都不能修复它。

该判断不否定另一种临界关联核比较；不是实际 \(M_1,L,D_1\)、完整 signed 积分或原场论可观测量的发散；更不是原完整共形标度极限的反例。正时间积分与无限体积/尺度极限没有在本节点互换。

## 4. Root 的来源读取及继续研究边界

本人既有 WDM 五件完整采用、RP/GL、Gaussian GM201+review114、JVO 等旧闭环的历史范围保留。本轮另实际回读 WDM130–305（99c5b4，仅第一 WDM17 与精确 WDM19–20用于此采用）、Gaussian GM1–95（8da8fe，只有GM5被用）、PT1–180（53ed0c）/335–405（22916c）、DHT410–457（d64277）。PT 的全587行高阶证明及祖先审链没有因这些局部读取变为本轮全读；只保留原初始接口的前提与信用，不追加祖先票。

官方 DSS v3 页面 https://arxiv.org/html/2107.09243v3 本轮直接 open 返回0–161行（turn256view0）；其有限设置、定理1.1与推论1.3的48–84行已直接读到。这里只沿用任意实外场协方差上界及正定性给算子帽，不声称新读完整归纳证明或整个论文。该浏览也不推出任意删除 covariance 的 PSD 序或新的 HS 帽。

作者与审者在 UC/FD/CV/PE/CAH/NCD 上的各自阅读表保持归属。我读到的是其审票与具体限界说明，不因此取得那些主稿的相同读深或整链采用。其15行 source ledger 与缓存可作收到的来源记录归档，但本轮 root 未语义读取该15行本身；保护 hash 不补此读史。旧80行 original-gaussian-score-variance-checkpoint 与接收的行政脚本仅身份保护，本轮仍未打开正文或执行。

本节点的实际作用是把原四点非高斯路线中“移动删除平方”所缺的完整演化和不可用的指定正上界写清；**正原第四振幅、一般实际 M1、完整 signed/moving 累计预算、固定纯幂全网格唯一极限、全部 Schwartz 混合矩、OS 与完整 Möbius 联合目标仍未解决。** 后继 RDE 已在其独立形成后另交唯一非作者审查；本采用不预签它的审票、作者接收或去局部化。全部数学为解析读取与推导；Python 仅 uv 运行文本/JSON/路径/身份管理，无数学程序、旧 checker 或 AGENTS2 读取。本采用节点只写新的 scratch 采用记录、不改他 unit；同一会话中此前第39批提交与论坛写入另有实际回读记录，不归作本候选的数学形成活动。
