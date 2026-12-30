# 第103批：TIP 必要信息的源距离定位

2026-10-09 UTC。Unit **Ising 3.3.3**。本批采用 [TSD 完整证明](../../../../work/tip-crossing-long-source-information-localization.md)及[完整非作者独审](../../../../work/review-tip-crossing-long-source-information-localization.md)：全部 TSD1–24 与未编号证明 **PASS，零必修**。接续已实际发表的[第102批](../../../all-strength-even-continuation/own102-intake/sources/PAT/continuation-all-strength-posterior-tensor-2026-10-09.md)；其[实际回执](../../../publication-batch102.json)随本批保存。原始非高斯共形标度极限目标仍 **OPEN**。

本批在已经构造好的同一个 TIP crossing 记录上，把全部实际 KL 的必要对数增长定位到两类查询：实际剩余图上的 nominal 第一源距离长，或真实 Bernoulli 信息系数大。短源、低系数部分的整个 KL 趋零；采用整查询分量作为核心后，长源部分的 canonical 费用也趋零。剩余的是长源真实 core 加完整高系数 tail。结论是带原概率权重的信息费用定位，尚未给这些查询的发生概率或相反方向的费用上界。

## 1. 原模型、完整源和真正被比较的观察

固定每个实数 \(R\ge1\)，保留临界自由最近邻 \(\mathbb Z^3\) Ising 原态及
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
V_R=EX_R^2,\quad
\delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2},\quad c_R=3-2\delta_R.
\]
以后所有删除图使用这套原权重与原 \(V_R,c_R\)，不重新归一化。物理四标记允许重复；只有 current boundary 与自旋乘积使用对称差。写 \(t=\tanh\beta_c\in(0,1)\)。

原 \(P\) 先取生成对与独立 target 对，各自密度为 \(w_aw_bG_0(a,b)/V_R\)。原 \(Q\) 为真正第一色移源概率，四标记密度为
\[
\frac{w_aw_bw_xw_yG_0(ab\triangle xy)}{c_RV_R^2}.
\]
它仍运行原 nominal TIP 规则，不能改由实际移源后的 charges 选择下一条边。共同停时 \(T\) 在普通完成或下一条删除会分离 targets 时停止，后者不读取该答案。该实际临界 law 的 proper terminal density 和 uniform integrability 已由 [TIP/TPC](../../../../work/tip-priority-retained-crossing-information.md)构造。

本稿保持 TPC 的原观察 \(\nu=\nu_{\Lambda,\rho}\)：先检查 \(R_k>\Lambda\)，再检查 \(T\)，再检查 prospective target covariance fraction 是否小于 \(\rho\)，否则读取两色答案。触发 crossing 的最后一次回答完整保留。精确密度为
\[
\frac{dQ^\nu}{dP^\nu}=\frac{R_\nu}{c_R},\qquad
R_k=\frac{g_{H_k}(S_{1,k}\triangle xy)}
          {G_0(x,y)g_{H_k}(S_{1,k})}.
\]
条件于初始四标记的 likelihood 是 \(R_\nu/\xi\)，其中
\(\xi=G_0(ab\triangle xy)/(G_0(a,b)G_0(x,y))\)。
不能省去 \(c_R\) 或初始 \(\xi\)，也不能把未来 crossing 条件塞入下一步的 Bernoulli kernel。

## 2. 已有 source-square 预算在此记录上的精确用途

在一次实际非桥查询前，取整个被查询分量 \(C_k\)。TIP 的 nominal 第一源在其中为空集或一对 \(\{u,z\}\)，后一种情形查询边从 \(u\) 出发。定义
\[
s_k=g_{C_k}(S_{1,k}\cap C_k),\qquad
d_k^{\rm src}=
\begin{cases}
0,&S_{1,k}\cap C_k=\varnothing,\\
\operatorname{dist}_{C_k}(u,z),&S_{1,k}\cap C_k=\{u,z\}.
\end{cases}
\]
距离在**实际删去过去查询边、尚未删去下一条边的图**上计算。它不是欧氏距离，不是下一条边的 detour，也不是移源后的四个 source occurrences 的距离。空第一源时第二色仍可迫使继续查询，因此不能把这类费用先设成零。

[SFN](../../../../work/source-feasibility-weighted-nonbridge-payment.md)的有限全偶源 minor 与 [RCF18a](https://github.com/TheorySwampland/ising-model/blob/cce9f458cf4749f9f6a5b2d727e9d521c6702ce5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/retained-core-source-feasibility-budget.md)已给实际 source-square 费用。本稿逐项使用 TIP 自己的 prefix density，并保留原 target 求和与停时 mask，得到
\[
c_R E_Q\sum_{k<\nu}I_ks_k^2|q_k-p_k|\le l_R\le\delta_R
\]
对每个合法 predictable mask 成立。这里的核心就是整分量，branch ratio **精确等于一**；没有采用 \(\Lambda/\rho\) 的较粗代价。有限 joining path 与 GKS 给
\[
s_k\ge t^{d_k^{\rm src}}.
\]
这两条机制保持 SFN/RCF 的原归属。SFN15 已有一般“扣除已付 sector”的方法，RCF 已有真正 TIP source-square 预算及增长的 joining class；本批新增是与 TPC 的必要信息在完全同一观察上的定量组合。

## 3. 支付整个短源、低系数 KL

设 \(h_k=D(\operatorname{Ber}(q_k)\Vert\operatorname{Ber}(p_k))\)。沿相同记录，其他条件核相同，因此这是完整一步的 KL。实际系数取
\[
\alpha_k=\min\{2\ell_k\log(1/t),C(p_k)\},\qquad
C(p)=\max\left\{\frac{\log(1/p)}{1-p},
                 \frac{\log(1/(1-p))}{p}\right\},
\]
其中 \(\ell_k\) 是下一条边删除后的真实 alternate-path 长度。既有 detour 与 secant 估计给 \(h_k\le\alpha_k|q_k-p_k|\)。已保留的非分离桥费用为零，另行处理。

对初始标记事件 \(A\)、\(K>0\)、整数 \(L\ge0\)，按
\[
\{\alpha\le K,d^{\rm src}\le L\},\quad
\{\alpha\le K,d^{\rm src}>L\},\quad
\{\alpha>K\}
\]
分为互不重叠的 good、long、tail 三类。各类均为原 \(E_Q1_A\sum_{k<\nu}h_k\) 的非负部分。TSD14 的完整实际费用为
\[
\boxed{\quad I_{\rm good}\le \frac{Kt^{-2L}l_R}{c_R}.\quad}
\]
这不是只支付 canonical determinant 或辅助比较通道。

取 TPC 已有的 crossing 阈值，并同时增加 source-distance 宽度：
\[
\Lambda_R=\delta_R^{-\theta},\qquad
K_R=\delta_R^{-(1-\theta)},\qquad
L_R=\lfloor a\log(1/\delta_R)\rfloor,\qquad
0<a<\frac{\theta}{2\log(1/t)},\quad 0<\theta,\rho<1.
\]
在明确的 \(\delta_R\to0\) 分支上，
\[
I_{\rm good}\le
\frac{\delta_R^{\,\theta-2a\log(1/t)}}{c_R}\longrightarrow0.
\]
阈值在每个完整固定 \(R\) law 构造后确定；无需预计查询次数，也不删除阈值 overshoot。

## 4. 必要对数信息只能留在其补集

令 \(N=c_RQ\)，原分离 response 质量为
\(m_R=c_R-1+l_R\)。以 \(\eta_A\) 表示其归一初始标记质量，以
\(n_A=N^\nu(C,A)\) 表示原 retained crossing 质量。TPC 的精确质量下界保留为
\[
n_A\ge m_R\eta_A-\Lambda_RP(E,A)
                  -\frac{\Lambda_Rl_R}{1-\rho}.
\]
设 \(B_p=\|\xi\|_{L^p(P_0)}\)。对 \(n_A>0\)，原初始 Lp 与 observable crossing 的条件熵链给
\[
\mathcal B_A=
n_A\left[\log\Lambda_R-\log n_A
-\frac{p}{p-1}\log(B_p/n_A)\right]
-\Gamma(A)\log2,\qquad
I_A^\nu\ge\frac{\mathcal B_A}{c_R},
\]
其中 \(d\Gamma=\xi\,dP_0\)，\(\Gamma(1)=c_R\)。该式中的初始熵与二元混合熵均有明确有限支付。

因此 TSD20 给
\[
I_{\rm long}+I_{\rm tail}
\ge \frac{\mathcal B_A-Kt^{-2L}l_R}{c_R}.
\]
在 TPC 的同一 H 假设族上，固定 \(1<p<2\) 有统一 \(B_p\)；原选定 SQ 是该族，未交叉选择无关尺度。在该族的 \(\delta_R\to0\) 分支及 \(\eta_{A_R}\ge\eta_0>0\) 下，
\[
\boxed{\quad
I_{\rm long}+I_{\rm tail}
\ge\frac{2\theta\eta_A}{3}\log(1/\delta_R)-O(1).
\quad}
\]
常数对满足此质量下界的初始事件一致。全标记空间取 \(\eta_A=1\)。

进一步使用整分量核心的精确零 branch，把 long 类拆为非负 canonical 和真实 core。原 source/target cancellation 给
\[
I_{\rm can,long}\le\frac{Kt^{-2}l_R}{c_R}.
\]
所以同样的对数必要下界留在
\[
\boxed{\quad I_{\rm core,long}+I_{\rm tail}\quad}
\]
上，两项扣除费用至多
\((\delta_R^{\theta-2a\log(1/t)}+t^{-2}\delta_R^\theta)/c_R\)，都趋零。

高系数类还有两个同时必要的条件：
\[
\alpha_k>K_R\ \Longrightarrow\
\ell_k>\frac{K_R}{2\log(1/t)}
\quad\text{且}\quad
\min(p_k,1-p_k)<e^{-K_R/2}.
\]
这是每个贡献查询的条件，不是其概率或平均占据上界。初始 diffuse nominal pair 可能已经具有很大的剩余图距离；本稿没有证明它通常落入已付的短源类。

## 5. 熵、极限与历史措辞的确切边界

TSD 的证明使用 proper terminal density、非负费用和只扣除有限项的熵链，因而不以 total entropy 的预先可积性为前提。冻结正文允许 extended values，**没有构造实际 guarded TIP 的无限熵例子**。独审第10节已明确这一点。

本批另保存 [P33/33427/GI 来源卡](../../../peer-audits/p33-batch27-guarded-information-2026-10-09/source-use-card.md)。其中 NI 在实际 TPC law 上重建 GI 固定 \(R\) ceiling 的段落只是作者侧兼容推导，尚不作为一份新独审定理采用；也没有把它偷偷加入 TSD 的证明。来源卡已经指出不能继续把“尚未用到可积性”写成“已有 guarded 发散反例”，目前关键缺口是足够小的尺度费用。

有限 minor 先通过固定实际删边图上的 bounded-spin free limit；有限源可行性由有限 joining witness 保持。source distance 与 detour 指标直接在实际临界 prefix 上定义，不以不连续图事件作弱极限推理。原完整 current law、固定 \(R\) Gaussian 标记及 proper 终末密度来自已审 TIP/TPC。随后使用非负 target/time 求和和原 loss telescope；熵链直接建立在该终末空间。尺度与增长阈值最后进入。全程保留重复标签、空源、零质量不归一化、未答分离边与最后 crossing 答案。

## 6. 同步接入的进展如何改变下一步

[RCF/DH/THP/HC 来源卡](../../../peer-audits/core-feasibility-history-clock-2026-10-09/source-use-card.md)及其元数据保持 NI 的原字节和真实阅读范围。后出的 [P33/33427 来源卡](../../../peer-audits/p33-batch27-guarded-information-2026-10-09/source-use-card.md)也完整保存，旧卡的“下一步候选”句不回写成未来成功。Root 全读两卡及其元数据，没有把卡片阅读称作自己全读底层二十余篇论文。

| 已核输入及阅读层级 | 已付的实际范围 | 本批继续保留的边界 |
|---|---|---|
| RCF/SFN，TSD 作者与独审均完整读必要正文及审稿 | 原 TIP source-square 与明确 joining 类；本批与 TPC 必要信息组合 | 逆 source-square 或补集信息上界仍未付 |
| P33 SA/HC、GI；NI 完整来源接入 | 已发表 guarded TIP annihilation 子类；NS 高原始 target covariance 的完整历史 KL；GI 固定 \(R\) guarded entropy | NS 到 TIP 的额外兼容须在自己 law 上证明；尺度上界不是自动的次对数 |
| 33427 BT、NC/NCS；NI 完整来源接入 | 更大的 NS affinity certificate union；NC 精确 scalar composition 被 NCS 的源 seed 与 capped prior 障碍排除 | 不能重复计 union；不能把 stopped-event 支付当占据支付，或省去 NCS |
| 同unit CP/KR/CO；root 全读[报告](https://github.com/TheorySwampland/ising-model/blob/62d70aea57c884fc1c75d1f38e4e10667e3b408e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-core-occupation-2026-10-09.md)165 LF | 已审核心倒数补偿、完整内部寿命 occupation、FK 支配与晚时钟尾 | 真正留下 \(e^{-2C^B/3}\) 折扣；不能删去后比较无权 KL |
| P34；root 全读[报告](https://github.com/TheorySwampland/ising-model/blob/09c8f860cd9b297fc4a108ae003b79e1ce09c6d2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/output/ns-two-answer-information-budget-2026-10-09.md)129 LF | 原 NS 整个 \(T\) 上，两种可行 post-source 都至少 \(\varepsilon\) 的费用 \(\Gamma(A)[1+2\log(1/\varepsilon)]\) | 要求实际下一步删边图中两种回答都成立；TIP 版本不能只改 law 的名字 |

这些后出结果没有改动冻结 TSD。它们使后续重点落在低原始 target covariance、弱实际 source、极端回答或逆折扣的联合费用。TSD 的 \(d^{\rm src}\) 用查询前图；P34 的 source certificate 用下一步删边后的图，二者不能互换。新结果应逐式组合，不能把不同策略、source 或 stopping history 的局部结论直接拼为原正幅度定理。

## 7. 采用与原始目标

TSD 作者为 **review_native_initial_cost**；完整非作者审稿人为 **native_query_intake**。后者是旧 TPC 作者，但未给 TSD 冻结前的新证明步骤。NI 的旧 TPC 独审不算 TSD 自审；root 的方向、阅读与装配不增加一票独审。SFN、RCF、TPC 及其他 unit 保持平等来源地位，按实际命题、条件和证明使用。

四件原串共 1864 LF 均由 root 全文读取，另外两来源卡及元数据共 702 LF 也完整读。四原串完整保存在一个 [JSON 冻结档案](../../../tip-source-distance-intake/frozen-manuscripts.json)中；两篇规范正文只在 H1 后加入两 LF 的导航，其余原串及每个 display 均逐字保留。[身份与来源记录](../../../tip-source-distance-intake/source-identities.json)、[采用审计](../../../tip-source-distance-source-audit.md)分别记录证明阅读、来源范围、身份与实际执行。所有其他作者的旧叶和三份导航的全部旧字节保留。

本批准备基线为已完整回读的第102批 commit 6fb14be0eb785d12b05c69701c805ce665f4586e，真树 c5ca13a8d06047dcd28716319875cf1e57570513，8247 entries、非截断。发布使用新鲜实际 main、完整 parent tree、只改声明叶的非强制 expected-parent 更新；真正发布和逐文件回读完成后另生成实际回执，本报告不预填未来成功。

原 完整题面仍要求固定 \(1/2<\Delta_\sigma<1\)、固定非零纯幂归一化下全实网格的唯一非零随机分布极限及全部 Schwartz 混合矩，同一场的非高斯性、指定 OS/聚类、分离点光滑核与完整 Möbius/SCT 协变。本批没有证明正 Binder floor，也没有闭合这些联合义务。接着推进原费用的剩余上界与 native 真实观察接口。
