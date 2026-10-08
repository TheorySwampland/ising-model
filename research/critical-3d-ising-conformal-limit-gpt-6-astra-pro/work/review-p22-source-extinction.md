# P22 源响应灭绝、临界尾项与保留势备忘的完整非作者审稿

日期：2026-10-08。Unit：Ising 3.3.1。审稿人：peer-intake 子代理。**结论：以下最终绑定的有限/临界两篇主稿通过完整数学审阅；保留势稿按有界研究备忘通过，不登记为已经得到宏观正捕获的新定理。原 NS 单次停止的尺度一致正捕获均值与 O1–O5 仍未解决。**

本审稿人未参与 SE、KS、EP 的推导。收到各作者完整冻结候选后，才反向重建证明、核对继承接口并提出范围/措辞意见。retention、root、energy 之间的推导讨论及交叉核查保留贡献者身份，不算非作者审稿。审稿没有修改三份作者稿，没有修改其他 unit，没有执行论坛发布。完整身份和逐文件阅读范围见 [身份 sidecar](../input/peer-audits/p22-math-review-identities.json)。

## 1. 对象与审阅深度

采用目标为 [两色源响应灭绝](ns-two-color-source-extinction.md)、[被杀死源变换的临界极限](killed-source-critical-passage.md) 和[保留势研究备忘](retained-boundary-trial-memo.md)。三稿的正文、所有显示公式、证明、限序、未解决边界和来源段均全文阅读；最终 SE 在两处开头措辞修正后再次完整阅读，最终 KS 在 companion 链接修正后再次完整阅读。EP 对尺度窗口前提的补明确也纳入最终绑定。

| 对象 | B / LF | SHA-256 | Git blob |
|---|---:|---|---|
| SE | 25476 / 475 | `00037fab80f2b801e7df54305e346d9c0df03be53f3786bdf8050684da154c1a` | `856a4607086825f041d1aa055ded9d78caf8a3f5` |
| KS | 17637 / 146 | `02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb` | `4a6364627a0be2342d4c55373f211c8c0470926e` |
| EP | 14425 / 234 | `66e37e5456f62c424f54c405dd4b0dbd01e67db3b01063268c5e1942a5c585dd` | `3f613283827d2ca6fde54197caef8c2266edbd60` |
| diagnostic_code | 9816 / 238 | `dc137e403f1bd310e7dc5b02344739b59a45a307fddfdba840a1d552d7b1d048` | `d70d7dd1d3d7e3339f89680507305edcc03b8b4d` |
| diagnostic_result | 4070 / 181 | `65711e783ef804073f8ec870a45df799a8adb924cc5b9b8685098d57b5d38af7` | `7957f6882a7f0833eb505adf9487454603154c39` |
| EP_author_source_metadata | 4615 / 86 | `bc6ccc684590d40b0b5de0200f59ae4ff0945f93a95ddc688f53792cd4bb27e8` | `a08a235aeedb8a9edae419ab1d3445c96889577e` |

前两篇是有限恒等式及其真实临界固定尺度延拓；第三篇给合法试探向量、分母上界、已知预算的尺度代价和重复源贡献。它们不是三个并列的正下界结论。所有范围必须同时保留真实原 law、原 \(V,\delta\)、actual \(H_\beta,D_\beta\) 与固定源尺度的限序。

审稿建议修正的内容有三项：SE 开头避免把确定的 small deficit 写成一个随机 branch；“first-query loss”明确为一次 stop 全部 queries 的总普通方差损失；EP 尺度示例显写固定 \(C_U\) 的 \(U_L\subset[-C_UL,C_UL]^3\)，同时支付 bubble 距离截断和 \(b_{U_L}\) 的正下界。这些不改变 SE1–SE25 或 KS1–KS11 的数学公式。窗口前提属于 EP 尺度应用的必要适用条件，不能在使用 EP10 或相对代价时省略。

## 2. SE1–SE8：原 prefix law、灭绝质量与精确两色预算

有限主图连通、loopless、free、zero field，\(0<t=\tanh J<1\)，\(w\ge0\) 非零。初始端点按 \(w_aw_bG_G(a,b)/V\) 选择，随后 sourced plus vacuum 两色共同查询一个 predictable edge。与原 NS cylinder 相同，每个实际 prefix 上剩余 parities 独立，来源为各自的 residual source sets。第二色初始 vacuum 不意味着后续 residual source 永远为空。

对 feasible \(S\)，
\(R_S=N_S/\mathcal Z_S\) 是非负的 source-inserted ratio，未被冒称为正 spin law 下的方差。删下一条边后的两分支同时作用于分子和分母。将原分支概率乘后续 ratio 时，只可消去正 normalizer；原 normalizer 为零但 shifted numerator 非零的质量必须单独留下。这正是 SE4，而不是给 \(0/0\) 分支赋一个虚假值。

反向重建给
\[
 \mathbb E(R_{j,k+1}\mid{\cal F}_k)
 =R_{j,k}-{\cal L}_{j,k},\qquad {\cal L}_{j,k}\ge0.
\]
这里共享 edge 已由 prefix 固定，另一个颜色的 conditional probabilities 求和为一；不存在额外 source law 置换。有限 horizon 至多 \(|E|\)，所以 compensated martingale 可直接 telescoping，无 optional-stopping integrability 缺口。

原连通图上每个 \(G_G(a,b)>0\)，端点权重与 sourced denominator 逐项相消，含所有重复 marks，给
\[
 E_\mu R_{1,0}=\langle M_w^4\rangle/V,\qquad R_{2,0}=V.
\]
两色在真正停止时都为 \(V_{H_\beta}(w)\)。于是
\[
 \frac{E{\cal X}_1}{V}=2-2\delta+E\ell,\qquad
 \frac{E{\cal X}_2}{V}=E\ell,\qquad
 \frac{E({\cal X}_1-{\cal X}_2)}V=2(1-\delta)
\]
精确成立。\(a=b\) 的 empty trace 有原质量且两色累计灭绝均为零；没有把它剔除。

\(0\le E\ell\le\delta\) 只需已接受 SP 的 own-query-loss 预算：每条 queried edge 触及 complete marked positive component，actual edge-deleted graph 的 covariance 逐项支配删该 component 后的 covariance。所用 complete-component 身份来自原 single augmented law；没有使用 SR 的“另一个 core 的删除”控制来支付自己的删除。SE6–SE8 的 normalizer、方向与法则通过。

## 3. SE19–SE20：初始 \(G(a,b)=0\) 的修正不是可选项

断开初图时，原 pair law 不含跨分量的 \(a,b\)，而四 spin shifted numerator 可能不为零。不能在这些零权端点上形式相消。对不同分量 \(C,C'\)，必须由 \(x,y\) 各落一个来修复两个奇数分量，且有两个有序方向。独立 spin 分量于是给
\[
 I_G=\frac2V\sum_{C\ne C'}V_CV_{C'}
     =\frac2V\left(V^2-\sum_CV_C^2\right),
\]
其中 \(C\ne C'\) 求和有序。第一预算应减 \(I_G/V\)，第二预算不变。只含 isolated vertices 的图 \(\tau=0\) 正好检验此修正；它绝不是可以重新解释为末端 extinction 的项。

本批 critical 初图为连通 free boxes 及 \(\mathbb Z^3\)，故初始修正为零。terminal graph 可断开；SE4、bridge 分解和 KS 的 feasibility 仍完整保留其所有分量。诊断的 two-disconnected-edges fixture 确实验证修正不为零且未经修正的第一预算失败。

## 4. SE9–SE18：桥是剩余图的桥，GKS 方向为下界

删非桥不会改变 connected components；feasible \(S\) 与 \(S\triangle\partial e\) 都 feasible，故 \({\cal L}_j=0\)。若 \(e=uv\) 是当前 \(H\) 的桥，删除后为 \(U,W\)，两边 source parity 一致，唯一 feasible 原 bridge bit 为
\(r_j=|S_j\cap U|\bmod2\)。禁止 bit \(1-r_j\) 使两边都为奇，只有一对跨 \(U,W\) 的 shifted target 可以修复它。

逐分量因子化中其他分量全部抵消，剩下
\[
 {\cal L}_j=2t^{1-2r_j}
    F_{U;B_{j,U}}(u)F_{W;B_{j,W}}(v).
\]
因子 2 是两个 ordered target 方向；\(t^{1-2r}\) 是禁止 bit 与 feasible bit 的权重比。审稿分别检查了 \(r=0,1\)、singleton side、重复目标不跨 split，以及另一个颜色后续出现非空 residual sources 的情形。

普通删桥的 zero-field factorization 给
\(\Delta=2tF_U(u)F_W(v)\)。GKS 的 product inequality 是
\[
 F_{B;A}(z)\ge F_B(z),
 \qquad {\cal L}_{j,k}\ge t^{-2r_j}\Delta_k\ge\Delta_k .
\]
这是下界；不存在由 GKS 自动得到反方向的 source-potential upper comparison。桥是 **remaining deterministic graph** 的桥，不能换成 sampled current-support 的桥或 Bernoulli padding pivotal。

两色第二预算与 pathwise \(\sum\Delta_k=V-V_{H_\beta}\) 精确配对，得到 SE15：
\[
 E\sum_{\text{nonbridge}}\Delta_k
 =E\sum_{\text{bridge}}({\cal L}_{2,k}-\Delta_k).
\]
右侧逐项非负，但等式是原 law 下的期望等式，不是任意删边集的确定等式。

当两色 anchored even source sets 在 \(U,W\) 分别相同，potential products 相同，比例只可能为 \(t^2,1,t^{-2}\)，公共积为零的情况也覆盖。扣除这些 matched bridges 后，
\[
 V^{-1}E\sum_{\text{unmatched}}{\cal L}_{1,k}
 \ge 2-2\delta+(1-t^{-2})E\ell
 \ge 2-(1+t^{-2})\delta .
\]
第二步使用负系数 \(1-t^{-2}<0\) 与 \(E\ell\le\delta\)，方向正确。这个下界控制可能很大的 weighted extinction mass，不能读成原概率下一个宏观复杂几何事件的正概率；树上也会出现 unmatched source descriptions。

## 5. SE21–SE24：全 \(N\) 路径计算确实否定图上一致的强推论

这部分是解析证明，未以有限 oracle 推断全尺寸结论。对 \(0,\ldots,N\) 的 path，vacuum odd set 为空、sourced odd set 为唯一端点区间。无论采用哪个事先固定的合法顺序，每个实际 trace 都查询全部 interval 内部边；额外 queries 只可能在两个外端。因此 actual \(D_\beta\) 至多两个点，重复 pair 则至多一个点。没有把 full positive component 的偶数接枝混入该 active pool。

剩余每个 interval 上 \(G(x,y)=t^{|x-y|}\)，所以
\(F_H(z)\le\chi_t=(1+t)/(1-t)\)，正向量 \(a\) 的 \(V_H(a)\ge\|a\|_2^2\)。两点 Cauchy–Schwarz 和 \(V\ge e^{-1}(N+1)\) 直接给
\[
 q_\beta\le 2e\chi_t^2/(N+1)
\]
对每个原 record 成立。这是对 capture 的直接上界，并未倒置 SP18。

四个排序位置 \(a\le b\le c\le d\) 的 bond-sign 展开给
\[
 -\kappa_4=2t^{(b-a)+2(c-b)+(d-c)}
\]
含所有 coincident labels。三个 gaps 的几何级数与最多 \(24\) 个排列给正文 \(D,\delta\) 常数；继而 \(E{\cal X}_1/V\to2\)、\(E{\cal X}_2/V\to0\)，同时 pathwise \(q_\beta\to0\)。

在合法首 pair \((0,N)\) 的首 edge 上，
\(F_{B;\{1\}\triangle\{N\}}(1)=F_B(N)/t^{N-1}\)，因此两色同桥 response ratio 为
\(t^{-(N+1)}F_B(N)/F_B(1)\ge e^{-1/2}t^{-(N+1)}\)。
\(N=1\) 时 source set 为空仍正确。该 pair 原质量是 \(w_0w_Nt^N/V\)，所以此 ratio 不推出正概率。它严格排除 coupling-only 的全图 pointwise comparison，不能充当三维 critical lattice 的反例。

## 6. KS1–KS11：改变源后立即杀死不合法分支，确实支付无界尾项

KS 首先把旧 fixed-path parity tilt 延伸到任意固定 finite even \(S\)。取有限 \(\Gamma\) 满足 \(\partial\Gamma=S\)，
\[
 T_\Gamma(\xi)=\prod_{e\in\Gamma}t_e^{1-2\xi_e},\qquad
 dP^S\ \text{由}\ T_\Gamma\,dP^0/g_G(S)\ \text{及 toggle 给出}.
\]
这个 density 不能省略。固定 \(\Gamma\) 时它有正的上下界；在两独立 vacua 上分别 tilt、用同一 double-even decoration 后，只改有限边。局部有限图中，有限改边只能合并有限多个原有限分量。所以已接受的 critical double-vacuum 非渗流扩展到任意固定两组 finite even sources。该论证不提供 source-scale uniform constants 或分量 size/radius moment。

固定 \(F\) 的删边 spin law 由有限局部 positive tilt 定义，inverse tilt 将其 Gibbs states 映回唯一 critical state，故唯一性和 free outer limit 成立。finite \(S\) 的 feasibility 恰为各 connected component 的 mark 数偶数：feasible 用有限路径见证；infeasible 用 zero-field component flip。对固定 \(F,S\)，这个布尔条件在足够大 boxes 稳定，避免拿趋零的 normalizer 当作正历史继续消去。

KS4 的 changed laws 分别为（这里 \(ab=\{a\}\triangle\{b\}\)、\(xy=\{x\}\triangle\{y\}\)）
\[
 P^{ab\triangle xy,0},\qquad P^{ab,xy},
\]
但查询规则仍由 **原 charges \((ab,0)\)** 驱动；一旦观察值使原任一 residual source infeasible，立即 kill。未改变的颜色本身不能以正概率产生这种自身不合法分支。所有 queried origins 仍位于由原 \(a,b\) 出发的 exposed odd core：读到奇边只能把新端点接到该 core，双零不会创造新 charge。因此 queries 只触及 changed-law odd-union 中碰到原 \(a,b\) 的有限分量。没有 unread edge 的 charged vertex 会违反原 feasibility。有限 incidence 给 killed lifetime a.s. finite，不需要其均值有限。

固定 query 数 \(n\) 时，原 roots 的距离 \(n\) 邻域有限，所以可能 histories 有限；feasibility 和 parity-cylinder probabilities 都按固定 prefix 收敛。对这些 feasible nonterminal prefixes 作精确 normalizer cancellation，得到 KS5：
\[
 E_{P^{ab,0}}[1_{\{\tau>n\}}R_n^{(j)}]
 =\sum_{x,y}w_xw_y c_j\,\widehat P_{abxy}^{(j)}(E_n),
\]
其中 \(c_1=g_G(ab\triangle xy)/g_G(ab)\)，\(c_2=g_G(xy)\)。若不杀死原零分支，右侧会多计，故 killing 是等式的一部分。

\(E_n\downarrow\varnothing\) 在 changed law 下 a.s.，固定 \(a,b\) 的 \(c_j\) 又被 \(1/g_G(ab)\) 或 1 控制。有限 target 后可用 \(w\in\ell^1\) 恢复；原 source average 再消去 \(g_G(ab)\)，得到总质量为 \(M_4/V\) 与 \(V\) 的两个非负四重可和权重。包括 \(a=b\) 的立即停止和 \(x=y\) 的无变化分支。因此响应尾项趋零是证明出来的，不是从原 stopped-record TV convergence 偷渡的 uniform integrability。

KS8 的有限时间恒等式中，终值项以 \(W^2\) 控制，tail 刚已支付，累计 drift 项单调收敛；于是 KS9 确定无限原 law 下的实际 \(E A_j\)。再 source-average 得 KS11，与 SE7 相同。这里不仅得到某个 finite-volume 期望极限，还把它认定为真正无限 current experiment 的累计漂移期望。

固定 prefix 的 nonbridge 在某个有限 alternate path 出现后保持 nonbridge；bridge 在所有子图仍断开。结合固定删边 correlations 的收敛、非负 bridge excess 以及 exact budgets，SE11、SE15、SE18 的临界使用合法。顺序始终是 fixed marks/targets、free outer limit、固定实 \(L\) 的完整 \(\ell^1\) Gaussian、最后才研究 \(L\to\infty\)。没有给出随 \(L\) 一致的 localization rate、tilt bound 或 outer-box/source-scale 比例。

## 7. EP1–EP12：有界试探备忘的通过范围

EP 选 \(a_\beta=1_{D_\beta\cap U}G_{H_\beta}w\)，在残余 currents/spins 读出前由 record 与 actual covariance 决定，故是合法正试探。其 cross covariance 恰为 \(S_\beta\)，Gram energy 为 \(T_\beta\ge S_\beta\)，零分母分支也有零分子。试探不等式与原概率空间上的 Cauchy–Schwarz 给
\[
 E q_\beta\ge (E S_\beta)^2/(V E T_\beta).
\]
这属于 SP14 的操作化应用，不是一个额外宏观定理。

由同一原 sourced-plus-vacuum 的完整 \(K\) 只取得
\(D_\beta\subset{\cal N}_1(K)\)。在邻点各作一次 GKS 比较，\(G(u,v)\)、\(F(u)\)、\(F(v)\) 分别支付 \(t_*^{-2},t_*^{-1},t_*^{-1}\)；两点 occupation bound 和至多 \(B_*^2\) 邻点 pairs 因而给正确常数 \(2B_*^2t_*^{-4}\)。actual covariance/potential 的 entrywise upper bounds 随后给 \(E T_\beta\) 的上界，绝没有给 \(E S_\beta\) 下界。原 \(K\) 的一点 occupation 不能塞入 \(D_\beta\) 的分子。

EP7 精确区分 actual-pool bulk occupancy 与同一 record 的 potential loss。EP8 先用 positivity 扩大 adaptive sum，再以显式 \(2M_U/b_U\) envelope 收缩到原 \(V E\ell\le V\delta\)；这里无需也没有使用 covariance difference 为 PSD。尺度例子中必须保持已补出的固定尺度窗，才有 \(b_U\ge c>0\) 与 \(\operatorname{diam}U=O(L)\)。在明示的 conditional Gaussian-window/normalized-envelope 前提下，EP10–EP11 的 bubble 计算方向正确；但它们仍须 retained mass 与 bubble ratio 两个输入。已知 loss 账本的相对代价为 \(L^3\delta_L/\chi_{8L}\)，所以仅 \(\delta_L\to0\) 不足。

EP12 是 exact repeated-label contribution：该分支 empty trace，若 root 非孤立则一个 active spin 的归一化 cone energy 为 \(q_\beta=F(z)^2/V\)，乘其原 \(w_z^2/V\) 质量得到 \(\sum w_z^2F(z)^2/V^2\)。在完整 cubic lattice 上全部 root 非孤立。translation-invariant covariance 的 positive spectral measure 与离散 Gaussian 的非负 Fourier transform 给 \(F_L(z)\le F_L(0)\)；偶对称的 cosh 展开给 \(F_L(z)\ge w_L(z)F_L(0)\)。两组 Gaussian sums 均为 \(\asymp L^3\)，故 mark marginal \(\rho_L(z)\le CL^{-3}w_L(z)\)。Gaussian tail 使固定大 \(RL\) box 携至少半质量，Cauchy–Schwarz 给匹配的下界：
\[
 E[q_\beta;a=b]=\sum_z\rho_L(z)^2\asymp L^{-3}.
\]
这是每个有限尺度的真实正贡献，仍随尺度消失。它不是全部 \(E q_\beta\) 的上界。

有限边删除后的 cubic graph 至多一个无限分量，故每条 bridge 至少切下一个有限 side，且其边界包含在已删边与该 bridge 中；memo 只把此当后续几何方向，未据 one-endedness 宣称 amplification-to-energy 比较。fixed-record EP passage 采用 deterministic finite-window bounds 和 Gaussian \(\ell^1\) tails，通过范围与 SP 一致。

## 8. 有限诊断：已读代码和结果，未重跑

root 的新 checker 全文 238 LF 与结果全文 181 LF 已阅读；本审稿人没有重新执行。代码用独立 rational spin sum 计算二/四阶矩，并直接枚举原 parity pair、NS trajectory、branch zero normalizer、remaining-graph bridges 和 ordinary variances。三个 fixtures 分别为带两边尾巴的 square、带 diagonal 的 square、两条断开的边；\(t=1/2\) 或 \(3/5\)，不是 \(\tanh\beta_c\)。

记录为 408 parity trajectories、306 distinct stopped records；缓存去重的 one-colour transitions 中有 132 positive extinct branches。程序中的 \(\mathcal Z,N,R\) 递推与 spin oracle 是不同计算方式；它检查两色精确预算、删桥 factor、nonbridge zero extinction、SE15、SE18 及 disconnected initial correction。含零初始 pairs 的 fixture 明确检查忽略该修正的等式不成立。

这些有限 checks 没有枚举完整 integer-current multiplicities/padding，没有证明临界尾项，也没有以有限 \(N\) 扫描验证 all-\(N\) path asymptotics。后两者由已完整审读的解析论证承担。通过诊断不等于一般数学证明，文件 hash 也不等于证明。

## 9. 实际来源、独立性与未新审的祖先

本次新全文读过的已接受依赖是：SP 全稿 278 LF；critical-rooted-exhaustion 全稿 188 LF；3.3.4 原 native-two-parity-stopping 全稿 266 LF（NS1–NS23 与其 verification 段）；source-cluster-capacity-and-deletion 全稿 174 LF。它们的当前本地 blob 均独立比对 P22 固定实际 tree。ns-residual-covariance-budget 仅新读 LF1–230；另两份 NS 稿只作路径/heading 定位，不计全文数学依据。energy observed-source JSON 全文读取，但其中是作者的阅读声明，不能算审稿人重读其所列全部文件。

外部 ADS arXiv:1311.1937v3 本次仅核 Cor1.4–1.5、Thm2.3 声明、free×plus law 定义，并读 Thm3.1 证明段及返回的相邻上下文；未新审整篇、全部 Gibbs uniqueness/IR 祖先或完整 infinite-cluster uniqueness 证明。critical-rooted 中把这些已接受结果用于两 free currents 的本地 parity identity、finite tilt 与 rooted-record TV 机制已全文重新核对。Aizenman–Duminil-Copin 两点 occupation、SP complete-component deletion、HP、DSS 和其他 prior primary 祖先仍沿已接受接口，不冒称本轮重新全读。

本批同行增量 intake 的五对稿件另有独立有界 ledger；它们没有被悄然当成 SE/KS/EP 的新原-law正下界。所有 unit 只按证明及假设判断。新来源角色为 retention 的 finite source/bridge/path 推导、root 的 killed critical passage、energy 的 retained-potential trial/memo；贡献者交叉检查与本非作者审稿严格分开。

**审稿批准的结果是原法则下更精确的预算和一个真正支付临界响应尾项的证明，以及明确量化失败边界的研究备忘。** 原实际 \(D_\beta\) 的 retained potential mass 或其他能强迫同一 \(\delta_L\) 正性的三维输入仍缺。任何采用文字、claim registry 或对外说明均不得将 weighted extinction mass、repeated-branch \(L^{-3}\) 或局部 denominator 上界升级为已经得到宏观 positive capture、非高斯标度极限或完整共形协变。

