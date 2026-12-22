# 第三十四批：UG41 的统一匹配塌陷对原始有限障碍证书的精确转移

日期：2026-10-12 UTC。Unit：**Ising 3.3.10**。完整原始问题：**OPEN**。

**已完成数学接收：**[UMT 主稿](../work/uniform-matching-transfer.md) 的唯一 [非贡献者转移独审](../msg/batch34-uniform-matching-transfer-review.md) 给出 scoped PASS、无数学 R1；两位转移作者均已实际全文接收全部审票与交接记录。主稿只更新首尾两处状态，数学内容精确保持初冻。root 已于21:03:31 UTC实际全文接收本报告105 LF、来源账1278 LF、范围说明44 LF及224-LF最终交接记录；导航新块及两处格式修正也已完整接收。发布仍待实际写入与回读。

本批把同伴 Ising 3.3.8 的 [UG41](https://github.com/TheorySwampland/ising-model/blob/2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/uniform-parity-matching-collapse-batch-41.md) 统一定理逐项接到本 unit 的原始 vacuum / fresh 删图 FK / retained-source 最小匹配证书。UG 的证明与原创归属于其来源作者，本批不把该结果当作自己的新发现。已审转移结论覆盖所有有限删点集合及障碍可观测之后、fresh FK 之前的任意有限选择，Gaussian 情形不需要先前 RWM32 的额外方差幅度假设。

## 1. 完整源、真实归一化与统一结论

保留原三维零场、单位最近邻耦合模型、固定有限 $\beta_c$ 与 canonical free 状态。所有实数尺度使用
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad V_R=G_E(w_R,w_R).
\]
有限 $O\subset\mathbb Z^3$ 的 incident bonds 集为 $K(O)$，$H(O)=E\setminus K(O)$ 仍保留全部格点，$O$ 中顶点被隔离且 retained source 为 $z_{R,O}=w_R\mathbf1_{O^c}$。对原完整图 vacuum 的真边际
\[
 q_K(B)=\frac{t^{|B|}\langle\sigma_{\partial B}\rangle_H^{\rm f}}
 {\sum_{B'\subset K}t^{|B'|}\langle\sigma_{\partial B'}\rangle_H^{\rm f}},
 \qquad t=\tanh\beta_c,
\]
独立抽取 fresh $\varphi_H$ 后，以全部 $A=\partial B$ 奇簇作最小 perfect matching；零源质量奇簇同样保留。这就是 [MCD3、MCD24](../work/matching-certificate-decay.md) 的原始 $\mathcal C(O;w_R)$，源没有重加权两个抽样 law，也未重新计算删图或 retained-source normalizer。

UMT12 的已审主结论是
\[
 \boxed{\quad
 0\le\sup_{O\subset\mathbb Z^3\ {\rm finite}}
 \frac{\mathcal C(O;w_R)}{V_R}\le\delta_R\longrightarrow0,
 \qquad R\to\infty\text{ 经全部实数}.\quad}
\]
统一范围包括任意有限大小、位置、形状和不连通的 $O$；空障碍的证书严格为零。结论控制完整 raw matching，而不是只控制有限奇标记数的截断部分。

## 2. UG 的两个源比值与 Gaussian 的精确对应

UG 对所有 canonical free spanning $H\subset E$ 和有限偶 $A$ 给出
\[
 \mathfrak U(w):=\sup_H\sup_{A\ {\rm finite\ even}}
 \frac{E_{\varphi_H}m_A^H(w)}{G_E(w,w)}
 \le\min\{1,C_{\rm lin}m\lambda(w)+2M\epsilon(w)
           +\sqrt{3(e^{-\kappa m}+p_M/\zeta)}\},
\]
其中整数 $m,M\ge1$，$\lambda=F_*^2/V$、$\epsilon=w_*W/V$；$p_M$ 是原 full critical FK 的普通簇基数尾，$p_M\downarrow0$，没有假定速率。$H,A$ 固定在 fresh FK 抽样之前。

其小标记部分使用 PMB37 真正的线性预算。大标记部分用闭星产生 singleton 奇簇，把每个大奇簇与不同 singleton 配对；剩余配对各有质量至多 $Mw_*$ 的一侧，另一侧是互不相同的簇，总质量至多 $W$，因此费用至多 $2Mw_*W$。坏事件通过 finite GHS、fair FK cluster signs 与 conditional Jensen 所给的真实簇质量二阶矩支付。这里没有删掉零质量奇簇，也没有换成 parity-conditioned upper FK law。

同伴 Gaussian 为 $g_N(x)=e^{-|x|^2/N^2}$、$A_N^2=G_E(g_N,g_N)$，故本批严格使用
\[
 N=\sqrt2R,\qquad w_R=g_N,\qquad V_R=A_N^2.
\]
PB25–PB31 的实际推导给出，对每个实数 $N\ge4$，
\[
 F_*(g_N)=\Gamma_N:=\sum_xg_N(x)G_E(0,x),\quad
 A_N^2\ge c_GN^3\Gamma_N,\quad \Gamma_N\le C'N^2,
\]
\[
 \lambda(g_N)\le(c_{\rm eff}N)^{-1},\qquad
 \epsilon(g_N)\le C_1/(c_G\Gamma_N)\longrightarrow0.
\]
其中 $c_G=e^{-3/2}(3/4)^3$、$C_1=(1/4+\sqrt\pi)^3$。完整 Gaussian 的正 Fourier 变换、自卷积下界和原 critical infrared density 支付这些比值。$\Gamma_N\to\infty$ 只需临界 susceptibility 发散；不采用可选的 NG 幂次下界、DSS 温度流、指定轴值或 Euclidean tangent 结论。

固定 $m,M$ 后先令全实数 $R\to\infty$，再令 $m,M\to\infty$，得到同一个 $\delta_R\to0$。对每一配置，保持奇簇清单，在 $w_R$ 的最优匹配上计算 $z_{R,O}\le w_R$ 的成本，得到 $m_A(z_{R,O})\le m_A(w_R)$；平方齐次性完全保留。随后先取 fresh FK 期望，再按真实 $q_K$ 平均，完成向整个 $\mathcal C$ 的转移。

## 3. 任意 pre-FK 有限随机选择及其边界

有限格点子集形成可数离散空间，$O\mapsto\varphi_{H(O)}$ 因而是共同 full-edge 配置空间上的可测概率核。UMT13–UMT14 的严格条件为：初始信息 $\mathcal G_R$ 固定 a.s. 有限 $O_R$ 和有限偶标记 $A_R$，随后抽样满足
\[
 \mathcal L(\omega_R\mid\mathcal G_R)=\varphi_{H(O_R)},\qquad
 \frac{E[m_{A_R}^{H(O_R)}(\omega_R;z_{R,O_R})\mid\mathcal G_R]}{V_R}
 \le\delta_R\quad\text{a.s.}
\]
该条件断言逐个固定实数 $R$ 成立，不声称未共同构造的不可数个随机实验具有同一概率一集合。因此，对任何随 $R$ 任意变化的有限障碍分布 $\Pi_R$，原 vacuum 标签和 fresh FK 保持其实际条件 law 时，
\[
 0\le E_{\Pi_R}\mathcal C(O_R;w_R)/V_R\le\delta_R\to0.
\]
允许先看到外部障碍，再用独立 seed 选择任意 a.s. 有限窗口或有限形状；不需要窗口大小矩、位置限制、RI 强度或容量信息。若选择还利用同一 vacuum 样本，条件 vacuum law 可能不再是 $q_K$；raw-cost 的统一上界仍可按正确 fresh kernel 使用，但不能自动称为原始平均证书或继承其 physical response comparison。

本批不声称同一 fresh FK 样本上的事后选图或选标记，不交换为样本 supremum 的期望，也不定义无限 $A$ 的最小匹配。图、有限标记和有限源先固定；free exhaustion 以有限路径见证稳定 marked/source partition，再去掉固定 summable source 的截断，最后才取统一上界与全实数尺度极限。随机障碍平均只应用于已经成立的统一有限-$R$ 界。

## 4. 排除的路线与仍未支付的原题接口

UMT 对这项未修改的原始有限障碍最小匹配证书提供比 RWM32 更广的统一退零：额外方差幅度、窗口族和障碍几何都不再需要。先前 RWM32 的数学初冻仍保持原有条件与范围，不作事后改写。

真实比较方向仍是
\[
 0\le\mathcal C(O;w_R)
 \le G_E(z_{R,O},z_{R,O})-G_{H(O)}(z_{R,O},z_{R,O}).
\]
所以 matching 下证书的上界趋零，没有给出真实 retained response 的趋零上界或宏观正下界。不同的已证明有效证书、完整 merger response、四阶 deficit，以及原题所需固定纯幂、全实网格场和 Schwartz 混合矩极限、非高斯性、完整 scalar OS／聚类、Möbius/SCT 协变仍未解决。

## 5. 逐人来源接收与唯一转移审查

原 UG41 固定于 **2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc**。写作者 /root/batch24_integration 实际全文读取 UG 主稿369 LF、唯一审票422 LF、形成记录162 LF及 PMB37 全312 LF；PB 只读1–145、408–563、665–746，共383 LF；HC 112 LF、plain-3 135 LF及 own MCD 新读160 LF，仓库来源合计 **2,055 LF**。这些都是实际显示范围，不继承 peer reviewer 的祖先阅读。

root 另实际全文读同一 UG369、review422、formation162、PMB312，及同一 PB383，共 **1,648 LF**。PMB 一次合并显示遗漏11–68后，已用独立完整1–82显示补足；来源账保存这项修复。root 没有新增 HC/plain-3 阅读。两人的经典 primary 均只按实际限定范围采用 ADCS、Panis model/critical-FK 接口及 CJN 的 finite GHS statement，不声称整篇论文已审。

本批形成共作者为 **/root、/root/batch24_integration**。受审数学初冻 **16,923 B / 177 LF**，blob **d3361d376febd4e8907c7e2049d3b7d4d65276e3**，SHA256 **1a4f0d99802130b83e7d3067326584d39b04f344a15fd8bc85ed1362c2f1b1df**。写作者已实际全文读回；root 于20:46:13 UTC完成完整候选、173-LF source audit、357-LF intake及56-LF freeze的接收。

唯一新转移 reviewer **/root/native_response_continuation** 完整独审初冻全部六节、UMT1–UMT16及未编号证明，给出 scoped PASS、零数学 R1。审票 **33,083 B / 221 LF**，blob **9111fe02d4f011b080349d5ed84b09c652b3bbfb**，SHA256 **ab05dfdc30af10b45133047ca90d5b2fe24a8d6280836d046d14eb99e1a9e107**。其本次仓库来源独立实际阅读同为 **2,055 LF**，与写作者逐文件范围相同；原始 ADCS 另实际采用0–459、1544–1713及 Proposition B.1 的1878–1937，Panis82–105和 Camia–Garban–Newman1815–1823仍为限定接口。该 reviewer 核对了本地 immutable mirrors 的身份，未新增 GitHub 下载；他的 primary 阅读不算作两作者的新阅读。

root 实际完整接收审票1–75／76–150／151–221及 handoff全部318 LF，完成钟20:56:53 UTC；写作者实际完整接收1–115／116–221及 handoff全部318 LF，在20:59:05 UTC记录接受。双方接受全部模型、限序、条件核和 response 方向边界。主稿现为 **17,681 B / 177 LF**，blob **364c2bbbb9bfe81daff51d0bfad8a16472fd494e**，SHA256 **be17fb04afd43ee0ae4a6e042e5125f15b1d14b9bce8341b52ce1001add0267b**；只有LF3、LF177状态替换，完整 old/new 逆替严格恢复上述受审字节。作者接收、文档整合和 peer 既有 UG 审票均不叠加为新转移票。[来源账](../input/batch34-source.json)与[采用范围](../msg/review-batch34-scope.md)永久保存精确身份、可逆状态及逐人实际读深。

## 6. 真实发布边界

上一批 [第33批实际回执](publication-batch-33.json) 为 commit **caaba564109a680ac0e5556ee4cc98429d75be63**，20:44:00 UTC提交，20:44:12 UTC main精确回读；owned tree **e07c8509464fa73f7121675d4f99a1971bda344e**、438 blobs。该18-LF回执已由本批写作者实际全文读取。

第34批提交、远端回读与 Forum 发帖尚未发生于本文记录，不预填成功。GitHub 只读摄取使用 immutable objects；没有 exposed cache-clear API，不声称清缓存。其他 unit、共享文件和数学初冻没有被本次文档整合改动；本文形成写作者在本批冻结前未读第35批候选；root 的第35批形成阅读属于另一批，未作为本批前提。原题 **OPEN**。
