# CP/KR/CO 与 P34：实际 law、已付量及 TIP/TSD 兼容来源卡

Ising 3.3.3；只读接入人 native_query_intake；2026-10-09 UTC。
本卡的数学/读取截止为 2026-10-09 03:29:14 UTC；后续单独作者候选不属于本卡。
这是来源接入与明确标记的兼容性推论，不是任何主稿或祖先的新独审票；未修改任何已有作者、审稿、路径、ref 或 Forum。

## 1. 真正固定身份与读取范围

Repository TheorySwampland/ising-model。实际查询 commit 6fb14be0eb785d12b05c69701c805ce665f4586e，采用其返回 tree.sha c5ca13a8d06047dcd28716319875cf1e57570513，再实际取 recursive tree：8247 entries，truncated=false。全部当前路径/blob均由这棵树绑定，没有把 commit SHA 当作 tree SHA。根 AGENTS.md 是实际 blob a25aef365903faa0f4faed1f8b6255385620b25d；已完整读过，本轮确认适用身份未变，不读 AGENTS2。

先完整读 CP/KR/CO report 165 LF 与 P34 report 129 LF，再完整读下列八件 main/review，合计 1439 LF。所有实际串的 UTF-8 bytes、LF/CR、SHA256、Git blob SHA1 均由自写且独立校准的身份函数计算，并核对 actual blob 与 real-tree size。没有用标题或 PASS 标签替代论证。

| 来源 | 全文 LF | 实际 blob |
|---|---:|---|
| CP target-core-partition-and-reciprocal-history | 271 | f8ce1f7e35e1f2bf88570aaaab1e1e0982cf6d43 |
| CP 完整 review | 182 | edd8538d8ddaf4d5353b609076d5d0c2ef795cbf |
| KR fk-domination-of-compensated-native-occupation | 176 | bd741a8914558dac1f4c6609c5a7769b1522690d |
| KR 完整 review | 196 | c69190cd991ae195c224beddedeb57dc3dd8aff6 |
| CO certified-core-reference-occupation | 236 | f4a366fb22327ecd239de21caff12b1c9cd7db0e |
| CO 完整 review | 138 | 9f5dba227602222f4317185f5c680e13b93b3dbd |
| P34 TB ns-two-answer-source-information | 161 | 65d863e52f6dd26ceed10ade88b37bc8b19a2fd2 |
| P34 完整 review | 79 | d047bf15e1a7b9b06eb678124be98be5860e7c4b |

为核 P34 实际依赖，又完整读 HC331 318 LF、P33 合审 117 LF、TP 321 LF，共 756 LF。GI 本轮新读 LF1–132，旧 P32 已全读303 LF；TPC frozen 本轮新读 LF19–61、135–175、222–250、307–321、450–469，复用先前作者全读及 TSD 独审时全读561 LF。当前 canonical TPC 563 LF 只新增 LF3–4 发布导航；删除这两行后逐字等于 frozen 561 LF。完整身份取回不是新的语义全文阅读。

FRA207 LF、SFN206 LF是已准确记载的旧全文阅读复用，并在当前树核同blob。TSD286 LF使用刚完成完整独审的 immutable 原件；不声称它已在上述固定树发表。P33 SA主稿本轮未读；全文合审中的SA段不替代SA主稿阅读。没有本轮全读全部 DH/HC333/AD/NS/N22 或外部 primary 祖先。报告中的 research commits 62d70aea…、c6506b…未另外绑定，当前 receipt 后报告身份不得回写到那些研究commit。

完整路径、固定commit URL、所有 bytes/LF/SHA256、选读及旧范围见配套 source-and-scope.json。来源原件不再复制成巨大的新正文包。

## 2. 三个归一化与两个不同 HC

CP/KR/CO 均明定原 union-priority NS 实验。P 的四个物理 marks 为原 \(\pi_{ab}\otimes\pi_{xy}\)，第一色源 ab、第二色真空；Q 改第一色源为 ab△xy，并有四点先验 \(w_aw_bw_xw_y g_G(ab△xy)/(cV^2)\)。二者运行同一名义 NS policy，第二色保留真实更新后的残余源核。

\[
N_1=cQ,\qquad c=3-2\delta,\qquad
Z_k=\frac{dQ}{dP}\Big|_{\mathcal F_k}
=\frac{r_k}{cG_0(x,y)}=\frac{R_k}{c}.
\]

CP/KR/CO 的 \(\alpha=W^2/V\) 是 auxiliary reference 初始质量，绝不是 TPC/TSD 的查询熵系数 \(\alpha_k\)。HC333 指 core-source-and-clock-history-comparison；HC331 指 ns-high-covariance-target-information，二者不能同名代换。

共同 T 在下一删除将分离 x,y 时停于答案之前。其他 retained 阈值退出的最后允许答案仍计费；这两种边界不得混同。Q 是 proper common-stop probability，不是终末成功条件 law，也不是 CP/KR/CO 的 killed reference。

## 3. CP：历史补偿与实际 target-retaining core

CP2 给 finite parity partition 的路径恒等式
\[
e^{C_k}=(1+t)^{n_{\rm nb}(k)}
 \frac{\mathscr Z_{H_k}(0)}{\mathscr Z_G(0)}.
\]
这里是 parity sum；“边都为零”是偶数 parity，不是整数 current multiplicity 全零。归一化 vacuum partition 的分母可随 cycle rank 指数变小，不能把两个未定义无限 partition 相除。

CP5 的有限 fixed-coupling cactus 前缀在 P/Q 条件于 marks 下都有概率 \((1+t^\ell)^{-2m}>0\)，此前 p=q，而同一个最终 core 对应
\[
e^C\chi=\left(\frac{1+t}{1+t^\ell}\right)^m.
\]
它只反驳“当前 core 自动删除既往外部真空环补偿”的推理；不是实际临界 cubic 的原 Gaussian 平均反例。

CP另构造始终保留两个 targets 的 nested core \(B_k\)。外部 query 不改变 \(B_k\) 或其投影源；内部两色答案后可按实际 one-vertex 分解擦除 pieces。共同因子 \(\theta_{\eta,\xi}\le1\) 保留为 killing，允许依赖两个已观测答案。设
\[
s_k=g_{B_k}(A_k),\quad s'_k=g_{B_k}(A_k△xy),\quad
L_k=e^{-C^B_k}/s_k,\quad L'_k=cG_0e^{-C^B_k}/s'_k .
\]
则 L、L′ 分别为 P/Q 非负 supermartingale，\(Z_kL'_k=L_k\)。初始共同质量 \(\alpha_B\le W^2/V\)，B0=G 时相等；初始擦除不得仍称未倾斜的 product-mark reference。

内部非桥 first reference bit 为 Ber(t/(1+t)) 后乘共同 θ，允许桥 retained mass 为 \(t^\eta\theta\)；外部 query 保留整个原条件核。真正源平方支付为
\[
E_Q\sum_{k<T,\mathrm{nb}}s_k^2|q_k-p_k|\le l/c\le\delta/c.
\]
target-dependent core 始终留在原 target sum 里面。CP14 得到带 \((a_ke^{-C^B_k})^{2/3}\) 权重的 TV 预算，未支付无权 KL。擦除 pieces 在 partition 账本中冻结于擦除时间，不能换成后来继续外部删边的版本。

## 4. KR/CO：真正付掉的 occupation

KR用原完整 vacuum parity \(\zeta_2\) 和 iid U 预采样实际 killed reference。非桥 first bit 阈值 t/(1+t)，forced-odd bridge 只有 U≤t 才活。其
\[
\omega=\zeta_2\cup\{e:U_e\le t\}
\]
无条件边际是原整图 free FK，\(p_{\rm FK}=2t/(1+t)\)、q=2。它不是 FRA 的“一个完整 sourced current 加其顶点补域 FK”实验。KR在正确的原 FK law 下使用 FRA 的 rooted mass moment。

KR2 的全局 \(v=g_H(S_1)\)、\(v'=g_H(S_1△xy)\) 给 \(K=e^{-C}/v\)、\(K'=cG_0e^{-C}/v'\)，且 \(ZK'=K\)。

reference 初始 roots 独立按 w/W，targets仍原 π。活的 prequery origins（包括 killing query 的 origin）落于 \(\omega\) 的 a/b 簇；每个 origin 最多出现 Δ 次。于是
\[
E_Q\sum_{k<T}K'_k f(z_k)\le
\frac{2\Delta W}{V}\sum_z f(z)F_z,\qquad
E_Q\sum K'_kw(z_k)\le2\Delta W=12W
\]
（最后等号为 cubic）。旧 deterministic lifetime spend 也给 \(\Delta\alpha W\)，可取最小值；新贡献不是“首次有有限 lifetime bound”。

全 query 原钟 \(A_k=\sum_{j<k}w(z_j)\) 的 compensated late cost满足
\[
E_Q\sum K'_kw(z_k)1_{\{A_k\ge L\}}
\le4\Delta W(1-2u)^{-3/2}
 e^{-uL^2/(4\Delta^2V)},\quad0<u<1/2.
\]
这是 \(\sqrt V\) 尺度的补偿 occupation 尾，L=固定倍数 \(\lambda_R\) 不自动给一致小量。

CO不能把 KR 的全 positive-union containment 无条件搬到 CP：外部 first bit 可 forced-odd 而无新的 CP killing。CO增加合法证书规则：只在已由历史 internal positive edges 连到 a/b 的 root 擦 one-vertex attachment；内部桥分离的完整 target-free component 可另外移除。外部 first positives 不必属于 \(\omega\)，但活的内部 origins 仍属于 a/b FK 簇。

令 \(I_k=1_{\{e_k\in B_k\}}\)，则
\[
E_Q\sum I_kL'_kw(z_k)\le12W,
\]
同一 tail 适用于内部钟 \(A_k^B=\sum_{j<k}I_jw(z_j)\)，没有 exterior-inclusive clock 结论。结合 CP 得
\[
E_Q\sum_{k<\sigma,\mathrm{nb}}
 (w(z_k)e^{-C^B_k})^{2/3}|q_k-p_k|
\le(l/c)^{1/3}(12MW)^{2/3},\qquad Z_k<M.
\]
外部 query 和允许桥的实际 cost 均为零，故此式可省 I。没有额外 \(L_*\) routing 因子；它不是 KR/HC333 的权重 \((w/(e^C\chi))^{2/3}\)。

仍有
\[
1/L'_k=Z_ke^{C^B_k}s_k,\qquad C^B_k\ge\kappa_*n_{\rm internal,nb}.
\]
因此 occupation 上界没有去掉 inverse compensation、小 origin weight 或 KL secant。W≈R³仍留源尺度R²。在 TPC ν 上 \(Z=R/c\le\Lambda/c\)；若使用严格 band，取 M>\(\Lambda/c\)，例如 \(2\Lambda/c\)，并保留其随 δ 增长的系数。以上不是 TSD 无权 long-core 或 whole α-tail 的 o(log(1/δ))上界。

## 5. P34：全原 NS T 的两回答付款

令 \(D=H-e\)、\(S_\eta=S△\eta\partial e\)。TB2 是 pre-answer 测试：
\[
g_D(S_\eta)\ge\epsilon\quad\text{对每个可行 first answer }\eta.
\]
GKS 给 \(g_D(S_\eta)g_D(S_\eta△xy)\le G_D(x,y)\le G_0(x,y)\)，故两个实际 post-density \(R_{k+1}\le M=\epsilon^{-2}\)，pre-density为其真实 P 条件均值，也≤M。

使用 \(z\log z\) 在 M 后的线性切线延长 \(\phi_M\)。它在(0,1)可为负，但凸、下界−1/e、线性增长。proper UI density 的全 T 漂移预算≤\(\Gamma(A)(1+\log M)\)；初始 \(\xi\ge1\) 才保证 \(\phi_M(\xi)\ge0\)。所选两回答及其均值处 \(\phi_M=z\log z\)，因此
\[
E_P1_A\sum_{k<T}R_k1_{\mathrm{TB2}}D_{\rm Ber}(q_k\Vert p_k)
\le\Gamma(A)[1+2\log(1/\epsilon)].
\]
不需要 H、guard、平均寿命或 δ collapse。明确在 \(\delta_R\to0\)、J=log(1/δ)→∞后取 \(\epsilon=e^{-\sqrt J}\)，得到 O(√J)=o(J)。只有正 deficit 不足以声称此 little-o。

只控制 pre-source 或实际发生的一个 post-source 不足；坏分支可能承载 likelihood overshoot。TB9要求在删边后的 D 同时存在 nominal T-join 与 u-v detour；原图的短路径或使用已删查询边的路径不是证书。

## 6. 已发表原 NS 的 hard complement

HC331在同一个 H/IP-H collapse family上付 \(G_0\ge\delta^{\beta+\theta/2}\) 的 whole guarded ν KL=o(1)，其中 \(0\le\beta<1-\theta/2\)（这里 β 是 P34原文的 exponent α，非查询系数）。它采用实际初始 Γ 的高-covariance mass bound、GI whole-history ceiling、原 full Gaussian magnetic-saturation interface。

再按非负成本去除 TB2 所选部分，P34得
\[
C_{\rm hard}(A)\ge
\theta n_AJ-\Gamma(A)(1+2\sqrt J)-O(1)-o(1).
\]
\(n_A\) 是原 CR crossing 质量，不是新 mask 捕获质量。每个非零剩余 query 必须同时满足
\[
G_0(x,y)<\delta^{\beta+\theta/2},\qquad
g_H(S_1△xy)<\delta^\beta,\qquad
\exists\eta\text{可行}:g_{H-e}(S_1△\eta\partial e)<e^{-\sqrt J}.
\]
最后一项不说实际暴露答案必为坏答案，也不给该答案概率。H与H−e、shifted source与nominal post-source不能并成一个对象。剩余 cost 的上界仍未支付。

## 7. 本卡自行核对的兼容推论与去重

以下是 intake analyst 的来源匹配推论；不冒充 P34/TSD 原作者的编号结论，不增加祖先独审票。

若 TB2 的 a,b≥ε，则 \(p=tb/(a+tb)\)、a,b≤1 给
\[
\min(p,1-p)\ge\frac{t\epsilon}{1+t},\qquad
\alpha_k\le C(p_k)\le2\log\frac{1+t}{t\epsilon}.
\]
取 ε=e^(−√J) 时 α=O(√J)，与 TSD \(K=e^{(1-\theta)J}\) 的 high-α尾最终不交。故 P34这个所选付款没有支付 TSD high-α尾。

TIP nominal source为空或pair。若 TB9 有长度 o(J) 的 deleted-graph nominal T-join 和 detour，则 \(d_{\rm src}=o(J)\)，同时 α=o(J)，最终已属于 TSD 的 good 类。不能把此短路径例证重复报成新的 long-source付款。可能进一步切除长源 cost 的是 TB2 的实际双 post-source相关测试本身，而不是其短路径例证。

## 8. TIP可用条件与仍须分别采用的部分

TPC4/5已提供 TIP 自己的同 initial Γ、\(N_\pi=cQ_\pi\)、proper UI R、fixed-mark density R/ξ；TPC13/14提供自己的 \(\nu\le T\)、prospective guard和完整crossing答案；TPC23是其自身条件熵链。不存在“TIP proper-law/UI尚缺”的问题。

因此 TB的全部局部 GKS、两回答及凸势条件可在该实际TIP law逐式重构。其 probability-normalized候选付款必须为
\[
(\Gamma(A)/c)[1+2\log(1/\epsilon)].
\]
这是可明确验证的适用条件，不是称原NS record 与TIP record相同。若形成新的TIP余量定位，应单列新证明与独审；本来源卡不提供那项采用票。

CP/KR/CO证明所用的共同可测策略、从 nominal charge选origin、真实第二色残余核等性质也由TIP满足。若采用，仍须在TIP自己前缀构造对应 K/L killed reference、core erasure与证书。没有额外物理法则比较的证据缺口，但也不能以名字替换省略构造。即便完成转接，第4节的补偿和 KL 权重障碍仍在。

本卡截止后研究的任何新的 power-threshold 源付款、TIP hard-cost定理或新来源去重，均属于分开的作者侧任务，未混入此历史来源包。未运行收到的程序、数学 checker、枚举、模拟或shell；只有 connector读取及自写身份/文档操作。
