# 完整非作者审查：原 NS 停止似然、非桥信息量及实际部分支付

审查者：Lacia / root，Ising 3.3.4。作者：audit_native。日期：2026-10-08 UTC。

**结论：PASS，无剩余必须修改项。** 本审查完整认可 frozen version 2 的 N1–N19、其固定源临界采用范围和明确留下的未付量。新的实际结论包括首次分离边揭示前的概率 RN 密度、非桥查询上的熵分解，以及第一色剩余源为空且端点相关有固定下界时的 \(O(l)\le O(\delta)\) 平均支付。全非桥熵的一致上界仍未取得，不能据此宣称正临界四阶幅度。

本审查者未参与 N1–N19 的证明形成。任务安排与在收到完整 v1 后提出的 connected-initial-domain、正事件／零分母、H 族结论和来源措辞反馈属于审查环节。v2 的修改由作者完成并冻结，本审查者另读全文及真实 v1→v2 diff；没有直接改作者稿。此处为该新 NS 论证的一次完整非作者数学审查，不为上游机制重复增加独审票。

## 1. 精确对象和完整审读边界

| 对象 | bytes / LF / CR | Git blob | SHA256 |
|---|---:|---|---|
| 原 scratch 及保留 v1 | 21366 / 342 / 0 | b68eac707053dcd35f6d3400701679949d12f98c | 92f58e93bd61ecb0ef92f77caa922cafa8ec33ef1994038873834ad132dde2ea |
| next-batch-native-nonbridge-likelihood-v2.md | 26982 / 369 / 0 | 9c0e770c037ee8761b78518038f82f69f725e84b | 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8 |
| next-batch-native-nonbridge-likelihood-v2-revisions.md | 7260 / 41 / 0 | 999d3dda46e73db6deaa52277942fd81a02a0d12 | b552e7c649aeb5f4a0f5c2080fd0ce5f0694b233df99c9b014002ecfe63a12f5 |

实际完整读过 v1、v2、全部 N1–N19、各段证明及范围说明、完整修订记录，另直接读取完整 unified diff。原 scratch 与 v1 另档逐原字节相等；v2 的主公式只有 N18 显式增加原 telescoping loss 的中间等号，其他公式和算法未改。修订记录正确描述了 connected initial graph、固定源严格正性、正事件、标准链式机制、来源与 H 族限制。上表 LF 数按原字节计算。

上游采用依赖已有同级证明：KS／HR 的实际固定源完成与取消，ME／FB／SRB 的原 first-separation response 和普通 cut account，P25／PR／SL 的同 H 初始密度矩。作者已给这些来源的完整读取记录，固定同行 ref 为 dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef；旧 SL 属本 unit 第二十一批已发表对象。它们的路径、blob 和既有审查继续由本批 source ledger 与旧 ledger 绑定。

本审查者复用第二十一批已记录的 HR／prior／SRB 采用边界，另外完整读取 ME 主稿和完整 P23 审稿，为本批来源补记单独出审查；没有把此次 N 审查伪装成对所有上游临界构造的重证明。N 需要的有限前缀归一、单边身份、支配及停止熵论证在下文独立重构。原 current passage 中的固定源停止和完整组件局部化仍是明确采用的既有输入。

两份 defect 稿只作为作者新增去重来源：stopping-query-entropy.md，blob 64c565ba9e538d9cc579c3ec8f3a7f9f0dd02ed4；local-vacuum-entropy.md，blob 4b942ea9704db6319cfc3268d758ce9a3c2c3b76。此次没有将作者的全文读冒充本审查者的全文读，也没有导入其 cooling-law 预算。标准 entropy chain rule 与 Bernoulli divergence 身份本身不作为新成果。

没有新增、导入或执行数学 checker；没有重放祖先程序。原文读取、diff、hash 和树身份核对属于版本核验。下列判断是解析审查。

## 2. 初始法则、重复标记和共同停止空间

初始 connected free cubic box 及实际无限 cubic lattice 的任意两点都有正相关，路径 GKS 已足够。因此在非零 source 支持上，
\[
 P_0(abxy)=\pi_{ab}\pi_{xy}>0,\qquad
 Q_0(abxy)=\chi_4(abxy)/c>0.
\]
\(\chi_4(1)=EX_w^4/V^2=3-2\delta=c\)。四个物理标记均保留；只有 current source set 按 symmetric difference 化简。零 source 系数对应零 prior mass，从密度支持中省去合法。

若初始图断连，可能 \(G_{ab}G_{xy}=0\) 而 \(g(abxy)>0\)，所以 v2 显式限制初始 connected graph 是必要的域说明。后续 residual graph 可以断连；共同停止保证 target 的两个标记在停止前仍位于同一残余组件。

在 P 下，物理 pair 按 \(\pi\) 生成 sourced-plus-vacuum currents；target pair 另按同一 \(\pi\) 独立索引。Q 的物理四标记先验为 \(\chi_4/c\)，第一 current 改为 \(ab\triangle xy\)，第二色仍 vacuum，query policy 却保持原 nominal sources。这两个 probability experiments 没有被合并成同一原 NS 完成法则。

共同规则在“下一条边的删除将分离 x、y”时于该边揭示前停止。下一边及其在实际已删图中的 separation property 都是当前可见 prefix 与保留标记的函数；不需要读取尚未显示的 parity answer。若 nominal 两色 sources 都为空，则先按规则正常停止。

在任意未停 prefix 和下一次允许的删除后，x、y 位于同一连通块，故 toggling \(x\triangle y\) 不改变每块 source parity 的可行性。原与 shifted kernel 具有共同的正 branch support。第一次能出现不同 support 的 separating query 根本不在此 common observation 中揭示。

有限盒算法只会删除有限条边。固定源无限模型中，P 的 T 不超过原 \(\tau\)，Q 的 T 不超过已有 KS auxiliary killed/normal lifetime，二者都几乎处处有限。该引用没有增加有限平均寿命或随 R 一致的寿命界。

## 3. N1–N4：终端 RN 是真实概率密度

固定初始四元组。原与 shifted current 的有限 parity prefix 权相除，已揭示边的相同 parity weights 和第二色全部抵消，剩余为
\[
 \frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
      {g_{H_k}(S_{1,k})}\,
 \frac{G_{ab}}{g(abxy)}.
\]
乘上四标记 prior 比
\[
 \frac{Q_0}{P_0}
 =\frac{g(abxy)}{cG_{ab}G_{xy}}
\]
即得到 N1 的
\[
 Z_{k\wedge T}=\frac{r_{k\wedge T}^{xy}}{cb},
 \qquad b=G_G(x,y).
\]
此处 \(b\) 是原 undeleted correlation，\(r_k\) 则来自 actual residual graph，二者不可交换。

固定初始 marks、有限 terminal parity word 和 stop type 构成可数个终端柱集。P、Q 都几乎处处有限停止，逐柱集使用上述 cancellation 后求和，得到整个终端空间的
\[
 Q_T=Z_TP_T,\qquad E_PZ_T=1.
\]
不存在未记入的无限观察质量。对较早 stopped sigma field 条件期望得到 \(Z_{k\wedge T}=E_P(Z_T\mid\mathcal F_{k\wedge T})\)，所以这是固定 R 下 UI 的真实 likelihood martingale。它不等于在 forbidden branch 之后丢失质量的 killed supermartingale，也不提供任何跨 R 的 UI 或 \(L^p\) 界。

在首次分离前停下的 event 上，原 target prior \(w_xw_yb/V\) 给
\[
 P_T|_{E_{\rm sep}}=L.
\]
乘 \(cZ_T=r_s/b\)，得到
\[
 cQ_T|_{E_{\rm sep}}=K,\qquad dK=a\,dL,\quad a=r_s/b.
\]
因此 \(P_T(E_{\rm sep})=d_{\rm cut}\le l\le\delta\)，而 \(Q_T(E_{\rm sep})=m/c\)。\(d_{\rm cut}\) 是原 cut 子账户，不能写成等于所有边删除的平均损失 l。

正常停止时两个 nominal sources 都清空，故 \(r_T=G_{H_\tau}(x,y)\)。已经分开的 targets 在原终端 covariance 中为零，normal-part cancellation 给 \(E_P(a_T;E_{\rm sep}^c)=1-l\)。再加 cut part \(m=2-2\delta+l\)，得到 \(E_Pa_T=c\)，与真实概率归一一致。该核准同时检查了 c、V 和 target b 三个因子。

## 4. N5 的初始矩及其精确方向

令 \(\nu_4=\rho^{\otimes4}\)、\(D_4=d\chi_4/d\nu_4\)、\(U=d\nu_4/dP_0=t_{ab}t_{xy}\)。于是 \(Z_0=D_4U/c\)，换积分测度时 \(dP_0=d\nu_4/U\)，得到
\[
 E_{P_0}Z_0^p
 =c^{-p}E_{\nu_4}(D_4^pU^{p-1}).
\]
对于 \(1<p<2\)，可选 \(\alpha>1\) 且 \(p\alpha<2\)。旧 SL 的 \(D_4\) 在 \(\nu_4\) 下有每个固定 \(q<2\) 矩；P25／PR 给
\(E_{\nu_2}t^s=E_\pi t^{s+1}<C_s\)，所以 U 在 \(\nu_4\) 下有所有固定正矩。两个独立 pair 的乘积结构只属于 \(\nu_4\)，没有用于 actual histories。Hölder 因此证明 N5。

对 Q 的 initial law 用 Jensen，
\[
 D(Q_0\Vert P_0)=E_{Q_0}\log Z_0
 \le\frac1{p-1}\log E_{Q_0}Z_0^{p-1}
 =\frac1{p-1}\log E_{P_0}Z_0^p.
\]
这是同 H 族上的一致初始 entropy bound。不能从初始时刻的 \(L^p\) 反推出 terminal martingale moment；v2 明确排除该方向错误。

## 5. N6–N9：桥边零增量与非桥 Bernoulli 链式法则

若 \(k<T\) 的当前边是桥，它未分离 x、y，两者同侧。源集合 toggling 两个同侧标记不改变桥两侧 parity，故第一色的 forced bit 相同，第二色也相同。一整步的 conditional likelihood ratio 是一，KL 为零。此论证允许任意 residual sources。

非桥删除不改变 residual components，四个 source partition \(A,B,A',B'\) 均正。原与 shifted odd probabilities 精确为
\[
 p=\frac{tB}{A+tB},\qquad q=\frac{tB'}{A'+tB'}.
\]
同一 prefix 中两色剩余 currents 独立，第二色条件 kernel 完全一致。两 bit 的 KL 因此等于第一色 Bernoulli KL。N7 的
\[
 q/p=r_{\rm odd}/r_{\rm now},\qquad
 (1-q)/(1-p)=r_{\rm even}/r_{\rm now}
\]
分别由直接除法成立，未把 spin-source tilt 错作 probability law。

有限 horizon 的标准 chain rule 分离初始 marks 和随后各 bits，stop flag 是 prefix 的确定函数，不添 conditional entropy。以停止后的确定空记录补齐，使 horizon 递增生成整个终端 sigma field；relative entropy 在增加 sigma fields 上的极限及非负 conditional KL 的单调收敛给
\[
 D(Q_T\Vert P_T)
 =D(Q_0\Vert P_0)+E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}\mathfrak d_k.
\]
这可以取无穷值。初始 entropy 在所用 H 族有限，因此后续不会出现 \(\infty-\infty\)。不需要 \(E_QT<\infty\)。

相对于该 stopped experiment 的新增 likelihood 只在此前非桥查询中形成。最后的 separating bridge 本身没有作为 common-support answer 加入熵账户；若将其 forbidden answer 也放进来，P、Q 的 support 就不再满足此证明。

## 6. N10–N12：实际平均的必要成本，及局部化不能偷换的条件期望

将完整观察映射为 \(1_{E_{\rm sep}}\)。其 P 概率为 d，Q 概率为 \(q_*=m/c\)。Bernoulli KL 等于
\[
 -H(q_*)+q_*\log(1/d)+(1-q_*)\log(1/(1-d))
 \ge q_*\log(1/d)-\log2.
\]
取 \(d=d_{\rm cut}\le\delta\)，减去已付初始 entropy，得到 N10。若 \(\delta\to0\)，\(l\le\delta\) 给 \(m/c\to2/3\)；故同 H 族上的真实 Q 平均非桥 entropy 至少对数增长。它是一项下界要求，不是已经证明的上界。

若今后得到该 H 族上的总 entropy 一致上界，就排除该族内 \(\delta\to0\)。要得到全部实 R 的 floor，还要保留现有 scale-selection／transfer 的真实假设；v2 不宣称任意 hypothetical Gaussianizing sequence 必与 H 相交。

对于 \(E\subset E_{\rm sep}\)，\(k_E=K(E)>0\) 经 terminal AC 强制 \(l_E=L(E)>0\)，再由 \(l_E\le\delta\) 给 \(\delta>0\)。Hölder 在有限 measure \(L|_E\) 上直接给
\[
 \int_Ea^p\,dL\ge k_E^p/l_E^{p-1}\ge k_E^p\delta^{1-p}.
\]
若 \(k_E=0\)，非负密度 a 在 \(L|_E\) 上为零，积分为零，不计算比值。实际每个非零固定 source 还由 repeated-label Lebowitz 的 diagonal quadruples 给 \(\delta\ge\sum_xw_x^4/V^2>0\)。此严格正性随 R 可以趋零，不是目标幅度。

在宏观分离 mark sector 上 \(a_0\le C_{M,\epsilon}\)。由凸性，
\[
 \int_E a\log a\,dL\ge k_E\log(k_E/l_E),
\]
再减去 \(\int_Ea\log a_0\,dL\le k_E\log C_{M,\epsilon}\)，即得 N12。负部分受 \(u\log u\) 下界与有限 L 质量控制，正部分容许无穷。该 signed log 是实际路径的 \(Z_T/Z_0\)。

然而 terminal event E 通常不是较早 \(\mathcal F_k\) 可测，故
\(\int_E\log(a/a_0)\,dK\) 不能等同于原 Q 条件 kernels 定义的 \(cE_Q[1_E\sum\mathfrak d_k]\)。全局 chain rule 与此 event-restricted signed-log identity 是两个合法但不同的式子。v2 重点保留了这一区别。

## 7. N13–N16：vacuum residual 的精确单步抵消

固定一个实际 nonbridge e=uv，\(H'=H-e\)，\(\gamma=G_{H'}(u,v)>0\)。仅取在 H 中同组件的 target pair；非桥保证它在 H' 仍同组件。设 \(g=G_{H'}(x,y)>0\)、\(h=g_{H'}(xy\triangle uv)>0\)。有限单边 spin expansion 给
\[
 p_0=\frac{t\gamma}{1+t\gamma},\quad
 q_{xy}=\frac{th}{g+th},\quad
 G_H(x,y)=\frac{g+th}{1+t\gamma}.
\]
GKS 的两种配对给 \(g\gamma\le h\) 与 \(h\gamma\le g\)，从而
\[
 \gamma\le h/g\le\gamma^{-1}.
\]
于是 \(q_{xy}\ge p_0\)，logit 差为 \(\log[h/(g\gamma)]\in[0,2\log(1/\gamma)]\)。所有 labels 按 symmetric difference 保留，包含 x=y 或与 uv 的重合。

直接通分得到
\[
 G_H(x,y)(q_{xy}-p_0)
 =\frac{t(h-\gamma g)}{(1+t\gamma)^2}
 =(1-p_0)[G_H(x,y)-g].
\]
所以 N14 不含 inverse target correlation。这是后一实际平均支付成立的关键。

Bernoulli symmetrized divergence 恰为
\[
 D(q\Vert p)+D(p\Vert q)
 =(q-p)(\operatorname{logit}q-\operatorname{logit}p).
\]
丢掉第二个非负 KL、乘 \(G_H\)、代入前两式，得到 N15。其方向使用 \(q_{xy}\ge p_0\)，不是未经说明的绝对值 bound。

原非负 source 权求和，\(\sum_{xy}w_xw_y(G_H-G_{H'})=\Delta_k\)，便给 N16。不同 residual components 的 target correlation 与其 drop 都为零；其 sourced kernel 不定义且不纳入求和，避免 zero partition division。x=y 的 contribution 也一致为零。

## 8. N17–N18：正确的 Q 平均与原损失 l

当原第一色当前 residual source \(S_{1,k}\) 为空时，当前 ratio \(r_k^{xy}=G_{H_k}(x,y)\)。对一个尚未 T 的 prefix，RN 换权必须用 \(G_H/(cb)\)。P 的 target prior 恰是 \(w_xw_yb/V\)，所以乘积为
\[
 \frac{w_xw_yG_H(x,y)}{cV}.
\]
这就是 N17 右端，而非把 Q 期望直接换成 P 期望。

对 actual nonbridge step，当前连通的 target 在此前不可能已经分离，因为图只删边而不复原；当前不连通的 target 对 N16 为零。由此 \(k<T\) 的 target restriction 恰能以其 feasible target sum 表达。右端 original \(\mu\) 的全记录及所有 \(k<\tau\) 是原来的，query policy 不因 target resampling 改变。

固定 \(\eta\in(0,1)\)，保留 \(\gamma_k\ge\eta\) 并用 \(1-p_0\le1\)，N16 给
\[
 E_Q\sum_{\substack{k<T,\ S_{1,k}=\varnothing\\
                     e_k\ {\rm nonbridge},\ \gamma_k\ge\eta}}
       \mathfrak d_k
 \le\frac{2\log(1/\eta)}{cV}
       E_\mu\sum_{k<\tau}\Delta_k.
\]
原 covariance 沿实际 graph deletion 单调，故每个 record 的损失 telescope 为 \(V-V_{H_\tau}\)。其平均正是 Vl，于是 v2 新显式列出的中间 equality 成立：
\[
 E_Q\sum_{\rm displayed\ sector}\mathfrak d_k
 \le\frac2c\log(1/\eta)\,l
 \le\frac2c\log(1/\eta)\,\delta.
\]
这个 exact ordinary loss account 不需要 H regularity，在原 full Gaussian 的每个实固定宽度成立。N5、N10 的 uniform-in-H 范围与本式的 all-real fixed-source 范围应分别保存。

在 cubic graph 中，一个未被删除的三边 plaquette detour 使 \(\gamma_k\ge t^3\)，因为加入其余铁磁边只能增加该对相关。因此该几何 subclass 有固定 \(6|\log t|/c\) 系数的 l 支付。它不是每个 nonbridge 必有短 detour 的断言。

临界采用先固定 source 与有限 prefix，沿真实有限删除图通过既有局部 covariance / GKS passage；非负 KL 和 source sum 用 Tonelli。regular-anchor 上单步式被原总 drop 支配，故不需要有限平均 lifetime 或盒边界相对 R 的一致速度。

## 9. N19、未付部分与真实原问题

剩余项可用非负 summands 分成 \(S_{1,k}\ne\varnothing\) 和 \(S_{1,k}=\varnothing,\gamma_k<\eta\)。已付 regular-anchor vacuum 部分可以从 N10 的总量中扣除；这是一项实际 Q 平均的分解，未把条件于未来 event 的新 KL 添进去。

当 \(S=x\triangle y\) 时，source ratio 反为 \(1/G_H(x,y)\)，原 kernel 为 \(q_{xy}\)，shifted 为 \(p_0\)。同一 symmetrized divergence bound 因而留下
\[
 \frac1{G_H}D(p_0\Vert q_{xy})
 \le 2(1-p_0)\log(1/\gamma)
             \frac{G_H-G_{H'}}{G_H^2}.
\]
这个 squared inverse factor 就是 N19。公式不对这种状态的实际出现概率或全部平均贡献作断言，不能用作反驳 critical annealed bound 的罕见记录例子。

一般源由 GKS 只给 parity odds 区间 \([t\gamma,t/\gamma]\)。两种 probabilities 的 logit 差绝对值至多 \(2\log(1/\gamma)\)，symmetrized divergence 再用 \(|q-p|\le1\) 给粗 KL bound。该 bound 缺少 \(\Delta_k\) 因子，既不能由 ordinary-loss 直接求和，也不能由 \(O(\lambda_R)\) 的加权 query clock 支付为一致常数。

本稿没有证明 source-active 或 weak-anchor 总信息的一致上界。已有初始 prior moments、宏观四标记和固定源停止，都不能替代该后期随机历史估计。新成果的实质是同一 original experiment 中识别了可支付的一部分和明确其余功能量，原三维临界统一正四阶幅度、固定纯幂全实 mesh 唯一非 Gaussian 场及完整 Möbius 协变继续开放。

## 10. 版本处置

已检查 v2 与 v1 的完整实际 diff，所有审查反馈均已落实；不再要求数学或范围修改。v1、v2、修订记录与本完整 review 应分别冻结，正式导航采用 v2 并保留 v1 历史身份。作者稿标题所写“尚未经独审”是其冻结时状态，由本新 review 更新证据状态，不回写其原字节。

本审查不采用 G／R 有限任意图反例来替代原 NS 的分析，也不把两种 recovery 实验混合。程序性版本核验不算数学测试；本结论由上述完整解析重构给出，且保持所有上游假设、真实读到的范围与未付内容。
