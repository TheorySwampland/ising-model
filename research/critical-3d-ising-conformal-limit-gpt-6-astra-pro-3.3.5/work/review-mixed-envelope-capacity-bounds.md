# 非作者完整复核：同时使用红外与 SQ 包络的原容量下界

2026-10-08 UTC。Ising 3.3.5，第十九批。审查者：peer_survey_a。结论：**PASS，无必改项**。作者 root、peer_survey_b 的 [IB 主稿](mixed-envelope-capacity-bounds.md) IB1–20 及全部正文均已逐段读取并独立重建本批推导。本审查不修改作者稿，不运行新旧数学程序，不作原问题已经解决的声明。

这是完整非作者审查，但不是盲审：审查者先收到 root 对两个候选估计的简述，并且是已发表 RC 的作者。本审查者没有参与 IB 的两种较小包络求和、IB13–14、IB17–18 或 SR12 到 IB20 的本批推导；对既有 RC 的采用不计作另一次独立 RC 数学审稿。此前关于 C→S 转移失败的只读讨论也不是 IB 新不等式的作者贡献。

## 1. 精确冻结对象及本次阅读边界

作者稿完整冻结身份为：14,273 bytes，239 literal LF，SHA256 `eda20dfa5792e0ac75a8f9ed84056b2dcac4315dbac68c97f21ec7d481390c73`，Git blob `fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b`。本次直接读取的实际字节与这些身份一致。审查以下全部针对这个对象。

同行来源固定于 `d6e49bf6cbf0a49368a5a4377ae7918d8b62261c`。本次通过 root 已保存的完整 raw 缓存读取，并独立计算实际缓存字节身份；没有声称本审查者另作了一次 remote fetch。下载或缓存全文不等于全文阅读。准确采用范围如下：

| 来源 | 实际直接读取范围 | 固定 Git blob；bytes |
| --- | --- | --- |
| 3.3.4 `work/native-capacity-progress.md`，PC | §§6–8，literal lines 287–453；重建原 capacity factor、正 endpoint 事件、radial transversal、同 SQ 及 finite-volume limit。前五节的 gate/certificate 反例未重读、未用作 IB 前提。 | `84a716901fed75343f73772d5a6297ea49f769b0`；29,024 |
| 3.3.4 `work/review-native-capacity-progress.md` | §§4–6，lines 74–143；核对 RN4–6 与该审查声明的祖先阅读深度。没有把其祖先全文审查记成本人的全文阅读。 | `604dddbf90598adc924a10432563b40395985c37`；14,552 |
| 3.3.2 `work/native-path-capacity-anchor.md`，NP | 开头与 §§1–3，lines 1–191；重建原两种 law、二次访问 second moment、factor 4 与 radial test。后部历史率、条件幂包络及其独审本轮未读。 | `8dc8f628fd6fa2c43707e0d29645d638d53ac6fd`；27,929 |
| 3.3.4 `work/shared-root-source-splitting-batch17.md`，SR | 开头及 §§1–4，lines 1–185；另读 §7，lines 313–326。重建 SR3–12 及原 fixed-R passage；其余质量、CP 与 connected-family 章节未重读。 | `4ea05ef25c6de8851f465e191bbe4da0d314fa91`；29,883 |
| 3.3.4 `work/review-shared-root-source-splitting-batch17.md` | §§2–6，lines 26–92；另读 §8，lines 122–133。对应 normalization、switching、avoidance、two visits、shared-root moment scope 和 passage；不是该 review 全文阅读。 | `110e760180c68a8ea3babbb2f7f0b031873f6563`；28,449 |
| 本 unit [RC](original-component-riesz-capacity.md) | 本次全文重新读取，包含 RC1–21、原 SQ 列表与 §6 passage；使用它已发表且经非作者审查的输入。 | `f69e616b5f9132d285a33df8bd3cc67958c647dd`；16,021 |

上述同行缓存的 SHA256 分别为：PC `306072772d18f76b849ea638c6fec377a5c3643139054d2ddc7d38d9afdb86bd`；PC review `89f3160cd0c20e106265946006c61698b69e0dbb6ae409a3df5881d98a983b91`；NP `98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3`；SR `db9a07e1f6e3d3ab315bde2100a121cdaacab01d67bc2aca8e9fd01481ab246d`；SR review `19130948c71ee1cfdd59687f7fd46aece77cd2662de75f754a8b63369c89c81b`。

PH 在本次只检查缓存身份和章节标题，没有读取其数学证明，不采用为 IB 前提。作者稿对 PH 的句子只是拒绝未经证明的前提转换；它不需要把 PH 的必要条件纳入本证明。GN、NPG、DE、ID、FE 以及外部 IR/MMS/临界 current finiteness 的全部祖先链没有在此次重新全文审计；采用边界与已发表 RC/PC/SR 的边界一致。

## 2. IB1–7：模型、量词及原 native capacity 输入

IB1 的 (w,F,\lambda,V,q,\delta) 始终属于同一个无限临界自由态和同一完整 Gaussian 源。其 (a_R=\lambda/R^{3/2}) 与 (\rho_R=\lambda/R^2) 是确定性尺度参数，不能与后面的质量常数 (a_0) 或 endpoint 事件混用。全文没有换成 plane-heavy source、删域源或按 capacity 重加权的端点 law。

原 SQ 是 RC2 已采用的那个 record/quasirecord 列表。由既有 Gaussian 卷积与该列表的下界，得到 IB2 的 (V\asymp\lambda R^3)、(a_R\ge c>0)；全空间 IR 给 (\lambda\le CR^2)，所以 (a_R\le C\sqrt R)。这些比较不是任意坏尺度列表的提取定理。无限平移不变状态中的 (F_i\ge\lambda w_i) 也没有被直接断言为所有 finite free boxes 的下界。

IB4 把 RC8 的局部有效范围从 (2R) 扩到 (4R) 是合法的。原 (R=\lfloor n/16\rfloor) 给 (4R\le n)；轴向 record 比较仍在已支付范围内，MMS 的两个方向及 (\lambda\ge cR^3G(ne_1)) 不变。IB 的实际点对从未要求这个 SQ 界在任意删域或任意远距成立。后面的 IB11 因而不必依赖 PC 旧证明所写的全距离 supremum。

独立重建 IB5 的两个系数二如下。给定原 native (S)，另取独立的原 sourced-plus-vacuum 分量 (K')。对非负测试向量 (v\ne0)、支持在 (S) 上，设
\[
 Z_v=\sum_{i\in S}\frac{v_i}{F_i}\mathbf1_{\{i\in K'\}}.
\]
真正 augmented one/two-visit 式给
\[
 EZ_v=(F\cdot v)/V,\qquad
 EZ_v^2\le 2v^{\mathsf T}Gv/V.
\]
二阶矩命中下界因此为 ((F\cdot v)^2/(2Vv^{\mathsf T}Gv))。另一个、已经采用的有限原 native/augmented comparison 给 (P(S\cap K'\ne\varnothing)\le2\delta-\delta^2\le2\delta)。先对每条 native 记录取非负 capacity supremum，再平均，恰得 IB5 的 (1/(4V))。没有把 (K') 的访问律赋予 (S)，没有用两条增强分量替换原 comparison。(G_{ii}=1) 与 (G_{ij}\ge0) 保证非零非负试验的分母严格正。

IB6 的 endpoint 正概率不是 native mass 假设。PC23–26 已在原 pair density (w_aw_bG(a-b)/V) 中证明：选择固定足够小的 (\varepsilon)，排除半径 (d_R=\lfloor\varepsilon R\rfloor) 的内球仍保留固定比例源响应；事件内两个 Gaussian 权有固定正下界，归一化仍是原 (V\asymp\lambda R^3)。IB6 正确继承同一 SQ 量词及固定 (\eta>0)。

在该事件中 (a\ne b)，native odd component 的 parity 约束强制连通两个 marks。径向首次到达点满足 (x_j\in B_{2R}) 与 (\lVert x_i-x_j\rVert_\infty\ge|i-j|)：后一式只是半径函数的 1-Lipschitz 性。(d_R+1\ge\varepsilon R) 不因取整失效。主路径其余部分不必留在盒内，重复物理 marks 仅被这个测试事件排除，仍保留在原 law 中。

## 3. IB8–14：较小包络、路径能量及 Binder 下界

在一维标签求和中，两个正上包络的交点为 (j\asymp a^2)。取
\[
 L=\max\{1,\lceil(C_2a/C_1)^2\rceil\}.
\]
当 (L>1)，前段用 (C_1/j)，总和至多 (C(1+\log L))；后段用 (C_2aj^{-3/2})，积分比较给 (Ca/\sqrt L\le C)。若 (m\le L)，没有后段，且 (\log m\le\log L)。若 (L=1)，(a\le C_1/C_2)，直接由求和可支付剩余常数。由此得到 IB8，且包含对角的一；没有把不可能的统一零上界用于 (a\downarrow0)。

旧 PC28 中幅度写作 (\chi_R/R^{3/2})；其与本稿 (a_R) 在同一 SQ 上相差固定倍数，故 IB9 的比较只改变常数。对任意 (a>0)，(1+\log(1+a)\le C(1+a^{2/3}))；另由 (a_R\le C\sqrt R)，它也至多 (C\log(2+R))。因此 IB10 所声称 (D_R^{\rm nat}\le CD_R^{\rm old}) 正确。没有把尚未证明的 (a_R\) 增长情形写成原模型事实。

选中点有两项同时可用的距离信息：实际点对距离不超过 (4R)，使局部 SQ 包络合法；实际距离不小于 (|i-j|)，使两个单调径向 majorants 同时降为标签差的函数。因此，保留对角 (d_R+1) 后，
\[
 \sum_{i,j=0}^{d_R}G(x_i-x_j)
 \le(d_R+1)\left[1+2\sum_{h=1}^{d_R}
        \min\{C_1/h,C_2a_Rh^{-3/2}\}\right]
 \le C(d_R+1)D_R^{\rm nat}.
\]
这正是 IB11；不需要断言盒外所有点对也有同一个局部 SQ 界。

在 (B_{2R})，(w_i\ge e^{-6})，故测试向量的分子至少 (c\lambda^2(d_R+1)^2)。将它除以刚得的能量和 (V\le C\lambda R^3)，可在同一个 endpoint 事件上得到
\[
 \operatorname{Cap}_R^F(S\cap B_{2R})
 \ge c\frac{\lambda(d_R+1)}{R^3D_R^{\rm nat}}
 \ge c\frac{\lambda}{R^2D_R^{\rm nat}}.
\]
IB12 的非负 Rayleigh 变分与 RC17–18 精确一致：令 (\nu_i=v_iF_i/(F\cdot v)) 即变成实际核 (VG_{ij}/(F_iF_j)) 的概率测度最小能量倒数。没有把带符号线性预测的全部最优空间误记成这个非负锥。

IB13 的事件概率为固定 (\eta)，但门槛仍可趋零；本文明确保留这个区别。IB5 在有限盒中平均同一测试事件，给 IB14；没有把完整 (C) 的 capacity 下界用于这个步骤。由于 (a_R\ge c)，连续正函数 (a/[1+\log(1+a)]) 在所允许半轴上有严格正下界，故旧 (R^{-1/2}) floor 被保留。如果另外有 (a_R\to\infty)，该比值才发散。即使在最大允许阶 (a_R\asymp\sqrt R)，显示的 floor 仍只有 (1/\log R) 阶，不能从此推出正极限 Binder 幅度。

## 4. IB15–18：原 complete 试测度与三维 bubble

这里的 law 切回原 sourced-plus-vacuum (\mathcal Q)，不是 native law。IB15 使用同一 (q=w/\lambda)、同一 (C)、同一空间截断 (B_R)，RC 给 (Em\ge a_0>0)、(Em^2\le2)。Paley–Zygmund 得
\[
 P(m\ge a_0/2)\ge a_0^2/8=p_0.
\]
较弱阈值 (a_0/2\le Em/2) 的方向正确。此处没有需要 (Em=a_0) 的隐含等式。

乘原两次访问上界并求和时，(F_iF_j) 与 actual target kernel 分母完全抵消，留下 IB16 的
\[
 \mathfrak B_R=\frac2{\lambda^2}
   \sum_{i,j\in B_R}w_iw_jG(i-j)^2>0.
\]
正性由对角保证。这里无 law、endpoint normalizer 或 source-potential 转换损失。

在固定 (i\in B_R) 周围，半径 (r\ge1) 的三维格点壳至多 (C r^2) 个；IB3–4 的平方分别给 (C/r^2) 与 (Ca_R^2/r^3)。先逐点取较小值，再用壳计数与 (|B_R|\le CR^3)，得
\[
 \mathfrak B_R\le\frac{C}{a_R^2}
  \left[1+\sum_{r=1}^{2R}\min\{1,a_R^2/r\}\right].
\]
交点仍是 (r\asymp a_R^2)，但这是三维 (G^2) 能量，与前节的一维 (G) 能量不同。令 (L=\max\{1,\lceil a_R^2\rceil\})。短程贡献经 (a_R^{-2}) 除后有界；长程为 (\sum_{r>L}^{2R}1/r\)，至多 (C[1+\log_+(R/a_R^2)])。(a_R\ge c>0) 支付单独的对角项及 (a_R<1) 分支；若 (L\ge2R)，全部求和直接有界。固定常数倍的截点只增加常数，故 IB17 中 log 的精确尺度表达有效。

Markov 使 actual μ-energy 超过 (2\mathfrak B_R/p_0) 的概率至多 (p_0/2)。与上述质量事件相交，在至少 (p_0/2) 的同一事件中，用 (\nu=\mu/m) 得概率测度的能量至多
\[
 \frac{2\mathfrak B_R/p_0}{(a_0/2)^2}
 =\frac{8\mathfrak B_R}{a_0^2p_0}.
\]
取倒数并代入 IB17，正好得到 IB18。两事件不需独立，核的对角没有删去，容量优化方向也没有颠倒。(R/a_R^2=R^4/\lambda^2=\rho_R^{-2}) 的两个代数改写完全一致。

若另有 (\rho_R\ge c_*>0)，IB18 给固定正门槛，是正确的条件性结论；本稿并未支付该条件。一般 (a_R\to\infty) 只减少对数区间，不保证 bubble 有界。由 (S\subset C) 只能得到 capacity 的同向单调性，主稿没有作逆推。

## 5. IB19–20：已发表 SR sandwich 与同测度诊断

本次直接重建 SR 所需的 finite source law。条件原 (\mathcal Q_{XX}\) 的完整分量访问 (k)，switching 将其 total component law 变成两条独立 sourced currents 共享根 (k) 的原 law，系数正好为 (F_k^2/V)。这不是保留原 color allocation 的声明。

在同一 double-vacuum 完整 (B)-record 下，令 (a_B=F_k^D/F_k^H\in[0,1])。一条 rooted source-plus-vacuum 的 avoidance density 是 (a_B)，两条 shared-root sourced currents 的 density 是 (a_B^2)。所以 shared-root hitting 至少是前者；其上界由 (Ea_B^2\ge(Ea_B)^2) 给 (2h-h^2)。对 (B=\{i\})，一条 rooted law 的访问概率为 (F_iG_{ik}/F_k)。乘回原访问 (k) 的概率，就得到
\[
 \frac{F_iF_kG_{ik}}V
 \le P_{\mathcal Q}(i,k\in C)
 \le\frac{2F_iF_kG_{ik}-F_i^2G_{ik}^2}V
 \le\frac{2F_iF_kG_{ik}}V.
\]
交换 (i,k) 可恢复 SR12 更强的最大平方势减项，但 IB19 只需其较弱上界。(i=k) 时精确原访问值是 (F_i^2/V)；IB19 的下界与之相等，上界则是合法的两倍松界。重复 physical source marks 已包含在 switching，不能把 query 对角或 endpoint diagonal 排除。

将 IB19 乘以非负 (q_iq_jVG_{ij}/(F_iF_j))，其下界逐项成为 (q_iq_jG_{ij}^2)，上界成为它的两倍。求和恰得
\[
 \frac12\mathfrak B_R\le E I_R^F(\mu)\le\mathfrak B_R.
\]
IB20 的系数与方向均正确。它比较的是同一个原占据试测度的**平均**能量，而非每条记录上的最小能量。若真实 bubble 发散，同测度平均能量必发散；这并不否定选取别的随机试测度能获得更好的 capacity，也不证明真实 bubble 已经发散。主稿已准确限制这个诊断的用途。

## 6. Fixed-R 限序、来源归属及审查结论

IB14 的证明可以完全避免无限 current connectivity 极限：先固定 (R)，在真实 finite free outer boxes 里限制原完整 Gaussian 源；正 endpoint 事件只涉及有限标记列表，所需测试势只涉及固定 (B_{2R})。源 summability 与原 spin moments 收敛使充分大的 outer boxes 满足同一减小后的 endpoint 概率及势下界。(G_H\le G)、(V_H\le V) 都沿正确方向用于 lower-capacity test。随后先应用有限 IB5，再仅传递二、四阶源矩，得到 (\delta_H\to\delta_R)。外盒阈值允许依赖 (R)，没有假设 joint-scale uniformity。

IB13 的无限 native 表述需要真正 complete-record 设置，主稿明确采用既有 qualitative 输入：原 sourced-plus-vacuum 标记 positive component 几乎处处有限，其单 current 子分量也有限；固定兼容源的闭合记录保留内部 counts、外穿边为零和重复根。故单 current odd component 的源 parity 强制所需有限路径。先固定源并用完整记录极限，再去 summable endpoint 尾，可识别原 native law；不是把非局部 connectivity 当作 cylinder。

IB18–20 同理使用 RC/SR 已采用的 fixed-R complete-record passage。固定 (R) 时，μ 的支持是有限 (B_R)，相关能量与质量是有限个占据指标的有界函数，界可依赖该 (R)。先恢复 complete current record law 及原 deterministic (F,V,\lambda)，再使用空间包络，最后沿同一 SQ 移动尺度。因此此处无需先证明跨尺度 uniform integrability 或交换 thermodynamic 与 scale limits。qualitative finiteness 的全部外部祖先链仍是采用输入，不因本审查变成新证明。

归属方面，IB 明确把 native comparison/capacity/radial path 归于 NP、PC，把 full C 原试测度和 bubble cancellation 归于 RC，把两次访问 sandwich 归于 SR。可确认的新组合限于求和前同时取 IR/SQ 较小值，及将 SR sandwich 接回 RC 同试测度的诊断。本审查没有进行全仓优先权调查，也没有把作者实际阅读的全部来源转记成本人的阅读全文。

逐式结论为：IB1–7 的模型、量词和采用接口通过；IB8–14 的路径求和、事件门槛和 Binder 改进通过；IB15–18 的原 full C bubble 与共事件通过；IB19–20 的原 law、重复点、夹逼常数与诊断范围通过；全文 fixed-R 限序和未解决范围通过。**无需数学或范围修订，可按上述冻结身份采用。**

本次仅运行文件读取、缓存 JSON 解码与字节/SHA256/Git blob 身份核对；数学检查为上述解析重建，数学程序、枚举、Monte Carlo 和旧检查脚本的运行次数均为零。此审查不证明正 Binder 极限幅度、不证明 C→S 正容量转移，也不填补原固定纯幂、全实 mesh 唯一 law 或完整 Möbius 共形极限缺口。
