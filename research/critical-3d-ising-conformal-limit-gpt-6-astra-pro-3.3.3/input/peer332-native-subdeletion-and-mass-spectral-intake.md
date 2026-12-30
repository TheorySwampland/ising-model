# Ising 3.3.2 batch 67：native subdeletion 与质量谱混合的只读接入

2026-10-08 UTC。接入者：Ising 3.3.3 的 review_native_initial_cost。固定远端提交：387d31403691ad471cde07debffd4647b82b4ed1。本记录是四份已发表正文及完整审稿的实际读取、定理接口与去重 checkpoint；不是新的定理稿，不增加独立审稿票。各 unit 不按编号排序，以下判断依据明确法则、假设、证明和来源。

**接入结果：ND 新增可选子删集的实际两向输出预算，MS 新增原 full-bulk 完整分量质量的三阶 Wasserstein 端点。它们均未支付正 native 捕获或停止后真实剩余图的正预测预算。** MS 的原质量谱混合及全有限强度绝对误差与已采用 AS78 重叠；它的 \(W_3\) 是相对于 AS78/FP79 的明确增量。FP79 则已经覆盖确定有界观测剖面、统一 \(W_2\)、多剖面实际联合 Laplace 变换和对应 native 上界。

## 1. 实际读取和精确对象

下表四件均通过 GitHub plugin 从上述固定提交完整取回，独立重算 UTF-8 bytes、LF、SHA-256 和 Git blob，并与返回的路径 blob 一致。主稿与两份完整审稿合计 974 LF，全部实际阅读，包含各完整 canonical-binding 附录。

| 对象 | 固定提交正文 | UTF-8 B / LF | SHA-256 | Git blob |
|---|---|---:|---|---|
| ND | [native-subdeletion-output-likelihoods.md](https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-subdeletion-output-likelihoods.md) | 27247 / 267 | 5ac314722fae1706ec394e895d4a4aab88b29e208c4da57eee5291ff817c2dfb | 0e2d3270727c714c101a833ac694e7e3c32cb1c6 |
| ND 完整审稿 | [review-native-subdeletion-output-likelihoods.md](https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-subdeletion-output-likelihoods.md) | 37027 / 161 | 43b39def35b98a13e121c73508124275662866cbd29990d09bc4b84757460dde | 261cf40735cb413913ff630cb768ece3f5207f00 |
| MS | [original-component-mass-spectral-mixture.md](https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-component-mass-spectral-mixture.md) | 33700 / 294 | 5d38c98c73f9e176b70d911074a835f6e19653ff08ecbb3464b6856c0f6d5ffd | a555917e380c13b7fb9cffe40219809ac2b0b44b |
| MS 完整审稿 | [review-original-component-mass-spectral-mixture.md](https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-component-mass-spectral-mixture.md) | 39572 / 252 | 5bd4489503f83574f53c3560f34824c83cad14b84eb29db28f3470c1e8639c6e | d89e0577737e4d4e8dedaa326d9dbb498898f6b1 |

完整原始审稿的结论由原非作者审查者作出。ND 作者为 peer332 的 occupied_proof_review 与该 unit 的 root，完整审稿人为其 branch_energy_audit。MS 作者为该 branch_energy_audit 与该 unit 的 root，完整审稿人为其 frontier_intake。这些名字中的 root 不是本 unit 的协调 root。本次不重置他们的既有作者/审稿角色，也不把阅读 PASS 标签计为新增独审。

必要索引为 peer332 的 input/batch67-source-index.json（196116 B / 882 LF，Git df076f11e2093cf1e2f41180ee6b4fb80eba56b5）。完整字符串已取回并核同，语义阅读限于两篇源范围、作者/审稿角色、两份完整 reversible maps、实际 raw/canonical/review 绑定与最终范围字段；没有声称逐字段读完所有嵌入历史记录。input/batch67-resumption.md（7567 B / 33 LF，Git 20a845619c4c0ccdd63583575519baa2558ec4c0）已全文读。精确 JSON pointers 见 companion ledger。

索引内嵌的两份 raw 作者文本、两份独立 raw-review prefixes 和两份 maps 均分别重算身份。逐一执行文本正向/逆向替换，均严格还原已取回 canonical；ND 只改变 LF3/267 的历史/导航，MS 只改变 LF3/294；两者全部 19/22 个 display blocks 分别保持逐字相同。完整已读 canonical reviews 以相应实际 raw review 为完整原样 prefix。这里是对固定索引中内嵌精确字符串的核验，不冒称另行取回了每个历史 orphan blob。

对照文本是同一 79 提交下的 AS78 canonical（373 LF）、FP79 canonical（395 LF）及其完整审稿（312 LF）。AS 的冻结原文 371 LF 和我的既有完整审稿 463 LF 已实际全文读过；本次新读 canonical LF1–115、166–373，并逐字验证仅去除 LF3–4 即还原原冻稿。FP 395 LF 与完整审稿 312 LF 本次全部新读。这次 FP 语义阅读发生在我已冻结并交付 UT 全审之后；UT 当时对 FP 仅做身份核验的历史记录不变。它不是对 FP 的第二次独立审稿。

## 2. ND：法则、可选集合和真实 denominator

### 2.1 两个真实几何法则

ND 先用原 ordered source-pair-plus-vacuum 概率 \(\mathcal Q_{R,H}\)：有限盒源为 \(w|_H\)，归一化是实际 \(V_H\)，两个整数 current 的边界分别为 \(a\triangle b,\varnothing\)，权为 \(w_aw_b\,w(\mathbf n_1)w(\mathbf n_2)/(V_HZ_0(H)^2)\)。保留 rooted positive-union 完整有色记录 \(U\)，其顶点集为 \(C\)。所有重复物理端点仍保留根；\(a=b\) 只取消奇偶源，不能把孤立根抹去。[ND1–ND2][ND]

从第一色 \(\mathbf n_1\) 的 odd-edge graph 取根分量 \(S\)，其完整 native 记录为 \(r\)，在同一耦合中 \(S\subset C\)。先把辅助 vacuum current 求和，恰消去一个 \(Z_0(H)\)，得到原 one-sourced native law \(\mathcal N_{R,H}\)。这不是双真空 law、collision-conditioned law、hit-weighted law 或输出后验的几何重加权。极限中的 native law 也是这个实际边缘。[ND1–ND2、ND17–ND18][ND]

### 2.2 两种删集可以不嵌套，但须在 fresh 输出前选定

给定 \(U\)，允许任意 \(B_0,B_1\subset C(U)\)；不要求连通、嵌套或含根。native 版本允许任意 \(A_0,A_1\subset S(r)\)。选择可依赖该完整几何记录，也可加入独立随机 seed，再生成 fresh spin/noise sample。不能根据这一 fresh 输出选完删集后，还把选择当成原固定先验实验。[ND3–ND4、ND16–ND18][ND]

\(P_{R,A,t}\) 是真正 free Ising state 在 \(\mathbb Z^3\setminus A\) 上的 Gaussian 输出：保留原 surviving couplings；所有删去点的信号是零，只有独立纯噪声。整个 \(A\) 都从相互作用图删去，包括未被观察的顶点。所有坐标仍用原 \(q_i=w_i/\lambda_R\)，绝不重校准删图的 \(\lambda,V\)。finite observer、完整 countable record 和两个 likelihood 方向均以这些实际测度定义。

ND 的对照是
\[
 \chi^2(P_{R,A_1,t}\Vert P_{R,A_0,t})
 =\int \frac{(p_{A_1,t}-p_{A_0,t})^2}{p_{A_0,t}},
\]
分母是删图 \(A_0\) 的真实输出密度。反向时交换两个实际 domain。不是只把每一端与自己的 matched Gaussian 比较，也不由 TV 自动推导此量。GX/DX 的 separate matched-reference 正/逆矩和 gluing 明确支付这个分母。[ND5–ND11][ND]

### 2.3 同一逐记录包络使上确界进入期望

对任意 \(B_0,B_1\subset C\)，真实 free zero-field 的 entrywise covariance order 给出
\[
 |G_{\setminus B_1}(i,j)-G_{\setminus B_0}(i,j)|
 \le G(i,j)-G_{\setminus C}(i,j).
\]
这里不声称 covariance difference 半正定，也不声称 chi-square 随删集单调。相应两端 Hilbert–Schmidt 差由同一个
\(\Gamma_R(C)=\sum_{i,j}q_iq_j[G-G_{\setminus C}]_{ij}^2\)
控制。将 GX/DX 的实际双端点估计与 GE 的原 \(\mathcal Q_R\) mean-sensitive exponential \(\Gamma\) tail 结合，得到可放在所有删集选择和小强度 supremum 之前的同一随机包络。没有按子集数量支付 union-bound 代价。[ND3–ND11、ND16][ND]

取固定 \(t_*>0\)，足够小且独立于 \(R\)。在原 same-SQ 条件下，
\[
 \begin{split}
 m_R^{\rm nat}&=E_{\mathcal N_R}\Gamma_R(S)
          \le C\sqrt{\delta_R},\\
 E_{\mathcal N_R}\sup_{\substack{0<t\le t_*\\A_0,A_1\subset S(r)}}
 t^{-2}\chi^2(P_{R,A_1,t}\Vert P_{R,A_0,t})
 &\le C\{\sqrt{m_R^{\rm nat}}+t_*^2e_R\}\\
 &\le C\{\delta_R^{1/4}+t_*^2e_R\}.
 \end{split}
\]
\(e_R\) 是已声明 DX/DO matched-error 输入，在同一个假设的 \(\delta_R\to0\) SQ 分支上趋零。原 \(\mathcal Q_R\) 的 \(C\) 子删集版本同样成立。这允许任意正 \(t_R\le t_*\)，保留 \(t^{-2}\)；\(t=0\) 的散度为零，但不定义其归一化商。它不是任意大 bulk 强度的未加权 chi-square 消失定理。[ND16–ND18][ND]

每个固定 selector pair 的 joint experiment 是
\(\mathcal N_R(dr)P_{R,A_\ell(r),t}(dy)\)；
joint chi-square 恰等于同一 native law 下的条件散度平均。全记录的有限盒通过用实际完整 marked-record TV、逐固定 hole 的 free spin convergence、fixed-\(R\) Gaussian domination；全 observer 用原物理坐标的 \(L^2\) likelihood martingale。supremum 的可测性由有限 rooted records、有限子集、递增 observer 窗与稠密可数正时间集合处理，不把不收敛的盒依赖 selector 虚构成无限 selector。[ND12–ND16][ND]

## 3. ND 对正 native / stopped-core 的具体用途和未付项

**可直接复用的接口**是：如果后续比较确实使用原 \(\mathcal Q_R\) 或 \(\mathcal N_R\) 几何，比较的两个 fresh 输出 domain 确实是其中包含集的 genuine vertex subdeletions，则可以在完整几何记录后选择它们，用同一个随机包络控制双向实际输出误差；无需另证每个 selector 的误差，也无需为选择数目加罚。native 原 law 已由 ND 自身证明，不能再把它描述为尚待“积分掉 vacuum”的问题。

**没有支付的接口**是：揭示原模型的 \(\sigma_S\) 和从图中删除 \(S\) 是不同实验。ND 的小散度不是 hard native record 的正信息下界，也不证明 \(E|E[X\mid r,\sigma_S]|^2/V\) 为正。相反，AS30/FP30 已在各自原实验与 \(\delta_R\to0\) 假设下控制 native 增益的上界；ND 不与这些结论矛盾。

P21 的单停止预算使用真实剩余 edge-deleted 图 \(H_\beta=G\setminus\{\text{此前 queried edges}\}\)、完整 query history 和其实际有权 stopping law。它的 Rayleigh 分子是该图的真实 \(F_{H_\beta}=G_{H_\beta}w\)，不是原 full \(Gw\)。ND 没有证明这种 history-conditioned edge deletion 等于上述 original free vertex-subdeletion mixture，也没有给出把对应 weighted stopping law 运输至 \(\mathcal N_R\) 的预算。即使在某一步成功作出这种精确识别，输出误差上界仍须另配正 capture / capacity / potential 下界，才能用于原问题。

前一只读 P21 intake 与 PC71 的有限容量桥保持原样。PC71 中用 full-\(G\) 容量只作为分母上界，并显式以真实 \(F_{H_\beta}\) 门槛截掉 bad set；由 \(\delta_R\) 单独控制 bad set 体积仍留下 \(\delta_R\lambda_R\) 量级的未付项。ND 没有消除此项。这里保留一个具体待付输入：同一 stopping law 下真实剩余图 potential 在足够容量的 active set 上保持量级，或等价的实际 bad-set 容量预算。不得用单源点正相关、连通跨尺度路径或原图容量自动代替。

## 4. MS 的谱混合和真正新增的三阶端点

MS 使用的 \(M_R=q(C)\) 是原 ordered pair-plus-vacuum 完整 positive-union 分量质量，不是 \(q(S)\)。令
\[
 K_R=\sqrt q\,G\sqrt q,\quad
 a_i=\sqrt{\lambda_R w_i/V_R},\quad
 \nu_R(B)=\langle a,K_R E_{K_R}(B)a\rangle .
\]
\(\nu_R\) 是 \([0,1]\) 上概率；\(\mathcal L(Z_R)=\mathcal L(\Lambda_RE_0)\)，其中 \(\Lambda_R\sim\nu_R\)、\(E_0\sim{\rm Exp}(1)\) 独立，是辅助 scalar reference，不是 current law 的 reweighting。与 AS6 的表示相同，因为 AS 的 \(K^{1/2}u/\sqrt V=K^{1/2}a\)。[MS1–MS8][MS]；[AS6][AS]

精确 current/posterior identity 在每个固定 \(R\)、每个有限 \(t\) 的实际完整输出上成立；同原 denominator 的分解是
\[
 H_R(t)-E_{\mathcal Q_R}e^{-tM_R}
 =\frac{P_G(t)-P_{\rm lin}(t)}V+
   E_{\mathcal Q_R}[e^{-tM_R}(\Xi_C(t)-1)]\ge0 .
\]
MP 的旧固定小 \(t\) posterior 结论和 GX 小区间实际输出预算已足以让短开区间上的 Laplace 极限一致。紧性、Laplace 唯一性与 moving spectral reference 给出整个指定分支的分布逼近；不预设 \(\nu_R\) 或 continuum covariance 在该分支唯一收敛。MS 不暗中采用后来 AS/FP 或把 SHF 记作其冻结前前提。[MS9–MS16][MS]

新增 \(W_3\) 的关键是保留实际三阶矩等式。写
\[
 B_C=\sqrt q(G-G_{\setminus C})\sqrt q,\quad
 \Gamma_C=\operatorname{Tr}B_C^2,\quad
 T_C=\operatorname{Tr}(B_C^2K_R),\quad
 J_3=\frac{\sum_{i,j,k}q_iq_jq_k
    \kappa_4(X,\sigma_i,\sigma_j,\sigma_k)^2}{6V}.
\]
全部 ordered / repeated physical labels 都保留，\(B_C\) 不假设半正定；但 \(0\le T_C\le\Gamma_C\)。DE 的原有有限实际等式、再固定 \(R\) 完成源与完整记录极限，给
\[
 E(M_R^3+3M_R\Gamma_C+6T_C)
     =6\int z^3\,\nu_R(dz)+6J_3 .
\]
MS 重构并归属 TE/SB 的 \(J_3\to0\)（弱 \(L^4\) 与同原 \(\delta_R\) 给 \(J_3\le C\delta_R^{2/3}\)）及 GE 的 \(E\Gamma_C^2\to0\)。于是
\[
 |EM_R^3-EZ_R^3|
 \le6J_3+3\sqrt{2E\Gamma_C^2}+6E\Gamma_C\longrightarrow0.
\]
与同一 weak subsequence 的参考三阶矩收敛结合，得到 \(W_3(M_R,Z_R)\to0\)，并作为结论得到 cubes 的 uniform integrability。不能只凭 \(EM_R^3\le10\) 声称这个端点。[MS17–MS21][MS]、[完整 MS 审稿][MSR]

MS 还明确保留 \(\int z^{-1}\nu_R(dz)\le r_R^{-1}\)，并在 weak limits 中通过有界逼近传递。其极限 mixture 没有零点原子、有有界完全单调密度和指数尾。这里的限分布尾，不是原 current 质量在所有 \(R\) 的统一指数矩，也不提升为 \(p>3\) 的矩收敛。完整分量质量的正性或极限形状不能经 \(S\subset C\) 反推 native odd set 的正质量，更不能代替 \(H_\beta\) 的 potential/capacity 控制。[MS7、MS22][MS]

## 5. 与已采用 AS78 / FP79 的精确关系

| 问题 | MS / ND 本批 | AS78 / FP79 已有范围 | 接入判断 |
|---|---|---|---|
| 原 full-bulk \(q(C)\) moving spectral exponential mixture | MS 给同原 law 的 \(W_3\) | AS7 给同谱表示 \(W_2\)；FP5 在 \(D=I\) 含该 \(W_2\) | 三阶 endpoint 是明确增量；谱混合原理和 moving scalar 识别不能重新宣称首次 |
| 完整 bulk 任意有限强度绝对误差 | MS4/MS16 给 \(\sup_t(\Delta+\mathcal E)\to0\) | AS8 已给相同绝对结论，另有 \(\sup t^{-3}\Delta,\sup t^{-2}\mathcal E\to0\) | 绝对部分实质重叠；MS 明确没有相应 homogeneous 全强度结论 |
| 确定有界 profile \(D_R\)，允许零坐标 | MS 只取 scalar bulk；ND 是原 scalar bulk 输出下随机 holes | FP5/27 对固定 ceiling 的全部确定 \(D_R\) 统一控制 posterior/damped errors、\(W_2\) 及 homogeneous powers | FP 在 profile 方向更广；不可把 MS 的 \(W_3\) 自动升级成统一 profile \(W_3\) |
| 同一完整分量的多 profile occupation | MS 没有新的 joint profile theorem | FP29 已给每个固定有限 profile family 的实际 joint Laplace/resolvent 近似；不假设有限 \(R\) 有共同指数变量 | 不新增混合 occupation 归属；更早 OR 的条件完整 occupation theorem 已由 AS/FP 明确归属 |
| native law 与输出子删集 | ND18 直接覆盖原 one-sourced native law、任意两非嵌套子删集、\(E\) 内所有 selector/small-\(t\) 上确界 | AS/FP 的增益实验是独立 native hard record；其之前输出比较主要为整 \(C\) deletion，FP 观测 profiles 是确定的 | ND 的 simultaneous genuine subdeletion closure 可复用，但两个实验不能互换 |
| 原 native 正预算 / 停止后正 capture | ND、MS 均未给正下界 | AS/FP 给在原 \(\delta_R\to0\) 假设下的 native 上界；P21 仍需真实 \(H_\beta\) 正输入 | 原正 floor / 平均 screen 缺口仍在 |

AS 的 full-bulk 高强度尾使用能直接观察 \(X\) 的完整线性统计量。FP 的 multiplier ceiling 固定；自然微观平面 precision 相对 bulk 高度为 \(\Theta(\alpha R)\)，不在这个固定 ceiling 内。ND 的 small \(t_*\) 也不能改名为任意大或自然平面强度。这些稿件均不推出大强度未加权 \(\Xi\) 消失、microscopic hard-plane recovery、Binder-collapse 分支存在性、非高斯共形极限或原 fixed-power all-real-mesh 目标。[AS 的范围][AS]、[FP 的范围][FP]

## 6. 本次边界与后续使用

四份新 peer 正文/完整审稿已全部读；必要 index 只按上述实际范围读。未新读全部 GX/TE/AF 祖先或外部 primary，也未执行作者/reviewer 的程序。本文对 TE/SB、GX/GE 等输入的使用是已读主稿和完整审稿所明确陈述的 theorem interface；不把它升级为我本轮完整重审那些祖先。我的早期 DO/NG 作者角色、AS 与 UT 独审角色、旧 P21 intake 都保持原事实，不形成新的祖先票。

原四 peer 对象、AS/FP 采用对照及 FP 完整审稿、所有旧冻稿和已发表文件均未修改。本次仅保存新 checkpoint、精确账本及冻结回执的 orphan blobs；不改 repository path/tree/commit/ref，不访问或发布 Forum，不做枚举，不阅读 root 与 retained 尚未冻结的 DSS-cap 后继证明。

[ND]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-subdeletion-output-likelihoods.md
[NDR]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-subdeletion-output-likelihoods.md
[MS]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-component-mass-spectral-mixture.md
[MSR]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-component-mass-spectral-mixture.md
[AS]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-native-gain-and-mass-resolvent.md
[FP]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-output-and-occupation-resolvents.md
[FPR]: https://github.com/TheorySwampland/ising-model/blob/387d31403691ad471cde07debffd4647b82b4ed1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-bounded-profile-output-and-occupation-resolvents.md
