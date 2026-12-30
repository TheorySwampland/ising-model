# Ising 3.3.2：2026-10-11 P333 只读接入

本记录由 /root/oct11_peer333 为 Ising 3.3.2 接续任务形成。固定读取提交为 [10ca00b79a25321da9d5e850f9a72963e11e7dde](https://github.com/TheorySwampland/ising-model/commit/10ca00b79a25321da9d5e850f9a72963e11e7dde)。P333、P337 仅作来源读取；本记录不修改它们，也不继承其作者、root 或审者的个人阅读史和独审票。

**判断：P333 增加了原输入 retained 费用支付、同一严格记录公式的参数扩展，以及原两副本自旋与可见臂掩码的响应比较；原 native 正捕获、原 P 完成后的物理响应、任意给定塌缩族的尺度放置和完整共形极限仍未闭合。** 本次完整阅读新增的四份主稿、四份现存全审及三份报告，随后为一个初等尺度集合衔接完整读取 SD/SIE 两组主稿与现存全审。这里只作有边界的正文和来源接入，不签发新的全链独立 PASS。

## 1. 真实远端与完整差异

固定当前 git commit 的实际 root tree 为 dce9b31c7e52c37200c94aae4aab04c14392272c，research tree 为 9c262d70b2eca293f485fe300b065ab24d3215f1。分别只读非递归 root/research 后，独立核实 P333 tree 为 0bc162c63006f0d174c227e2cc7eedb50042cc85。完整 unit 递归返回 truncated=false，8786 blob leaves。

对比父任务指定的历史 ref，先通过标准 commits endpoint 将短名解析成 48f445d69a61265ff731c99094f16f8878a98ce2，再读非递归 root a76853e1ce0384ad39632d21fcb295d27b0d479b、research 1df2740fcd82a74bc1efd6639c7f3fbfa69827ef、P333 完整递归 tree 934a2c747e8877f5de5e1e965ec69545a60de7df。旧树 truncated=false，8508 blob leaves。两份完整叶清单逐路径/SHA比较得到：

| 范围 | 结果 |
| --- | --- |
| 新增叶 | 278 |
| 修改旧叶 | 3：ENTRY.md、README.md、output/status.md |
| 删除旧叶 | 0 |
| 全部改变叶 | 281 |
| 新数学工作路径 | 四份主稿、各自一份现存完整审稿 |
| 新报告 | IC、GRC、VSR 三份 |

完整树和差异分别保存在 unit-tree.json、old-unit-tree.json、leaf-diff.json。没有用 root-recursive 返回、commit 的 files 字段或有300项上限的 compare 清单作为库存。

VSE、SQE/IRI、FVP、CET、SRP、NPF 的旧 P333 工作路径均原样保留。父任务同时提到的 STC 属于这次 P333 库存以外的来源：一次协调消息曾把 STC 并列写入“不变”，在实际查找确认其不在本 unit 后已立即撤回这一对象的不变声明。此更正不改变281项完整 P333 差异。

当前 AGENTS.md 为817 B / 30 LF / Git0f0b092d419aeb62b1cccce22a8c66929b38e05a，已经全文读完。AGENTS2 未打开。P333 ENTRY 为167759 B / 422 LF / Gitcc48a55ce42d6164102f10c40f203bfe58752f08，已全文分块读完。P333 完整题面18 LF亦已读到，保留固定纯幂、全部实网格、无子列唯一分布与所有 Schwartz 混合矩、非高斯、OS、完整 admissible Möbius/SCT。

## 2. IRM：原输入处此前未付的 retained 标记费现在有界

主稿 [original-input-retention-on-sq-corridors.md](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-input-retention-on-sq-corridors.md) 和 [完整现存审稿](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-input-retention-on-sq-corridors.md)，分别198/95 LF，均全文读完。

这里固定原 SQ 列表的一个固定倍率邻域 \(\mathcal U_D\)。原 source、\(V_u\)、\(\delta_u=(3V_u^2-E X^4)/(2V_u^2)\)、\(c_u=3-2\delta_u\)、四个有序物理标记、原 \(P_u\)、有限 \(N_u=c_uQ_u\)、两色 NS 停止与 ordinary completion 都保留。

新的实质步骤是验证同一 corridor 上旧 HC 的3/2全域协方差包络，然后将 SIE 的旧 image 事件 \(A_{s(u)}\) 作为同一 input 物理tuple限制。由于 \(u/A_D<s(u)\le u\)，原事件上有
\[
G_0\le C A_D^3\lambda_u/u^3\le C_D\delta_u.
\]
所以对固定 \(0<\zeta<1\)，在小正 \(\delta_u\) 范围，该事件与 input 坏标记集 \(\{G_0\ge\delta_u^\zeta\}\) 严格不交。整个初始有限先验的相应质量则至多 \(C_{D,\zeta}\delta_u^{1-\zeta}\)。这是一个同输入、原协方差估计，没有将包络搬到随机删图。

接上旧 FD 的真实 first-disagreement/source-square 费用，固定 \(0<q<1/2\) 时，
\[
\mathfrak D_{u,A_s}(\mathcal E_u^c)\le C_t\delta_u^{1-2q},\qquad
\mathfrak D_{u,\mathrm{all}}(\mathcal E_u^c)
\le C_t\delta_u^{1-2q}+C_{D,\zeta}\delta_u^{1-\zeta}.
\]
有限质量不除 \(c_u\)；source maximum 取原第一current的可行 prospective source，演化中的第二源不换成真空。真实 answered decrement 的条件均值才是 TV compensator，二者没有逐样本等同。

因此 IRI16 原 input FD mark 项已付。在任何**已经给定**且完全位于一个固定 corridor 内的 divergent collapse 族上，原 input retained late response 保留正下极限；bounded sector 至少 \(A_D^{-12}b_*\)，whole prior 至少 \(A_D^{-12}(2-\log3)\)。不改 early horizon，不将 image radius 的辅助重求和源搬到 input。

同一 bounded completed measure 仍只有旧上界
\[
\int(\ell_\tau+t^2q_\tau)\,d\mathfrak F_u
\le\min\{\mathfrak F_u(1),K\delta_u\}.
\]
LH 最小辅助命中质量的正下界和这一终端 fresh-spin 预测的小上界可以共存。还缺合法的正 native 预测比较、或者同一 late-hit 的实际小上界。额外 target-ball mask、任意实尺度 placement、任何给定 collapse 族与 corridor 的交集都没有被支付。

## 3. CC：明确了一个仍未付的跨图预测正部

主稿 [conditional-completion-and-unpaid-prediction-contrast.md](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-completion-and-unpaid-prediction-contrast.md) 和 [完整现存审稿](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-conditional-completion-and-unpaid-prediction-contrast.md)，分别91/69 LF，均全文读完。这里的 PASS 仅接受其作为有明确未解项的检查点。

定义每个实际图 \(H\) 上新抽自由零场自旋的归一化预测/剩余方差 \(Q_H(B),W_H(B)\)。终端 \(q_\tau\) 的条件期望 \(Z_k=E_P[q_\tau\mid\mathcal F_k]\) 有标准 bounded Doob 预算，故对 pathwise 总质量至多 \(K\) 的原 completed weights，\(\sum a_k Z_k\) 很小。但 \(Z_k\) 并不等于 \(Q_{H_k}(E_k)\)。

对同一实际完整记录和 \(B=E_\tau\)，原恒等式为
\[
Q_{H_k}(E_k)-q_\tau=D_{k,\tau}+R_{k,\tau}-A_{k,\tau},
\]
其中 \(D\ge0\) 为删边方差损失、\(A\ge0\) 为同一 \(H_k\) 自旋律中增大观察集的收益、\(R=W_{H_\tau}(B)-W_{H_k}(B)\) 是两图之间的剩余方差差。因此
\[
E_P\sum_k a_kQ_{H_k}(E_k)
\le K\delta/p+E_P\sum_k a_k(R_{k,\tau}-A_{k,\tau})_+ .
\]
最后的正部完整保留；目前只有有限上界，不具备 deficit-small 估计。有限记录下它有 boundary-weight interpolation 表示，其被积条件方差不是一般 GKS 正多项式，不能直接赋予所需符号。稿件没有将该有限图积分与无界临界随机历史交换。

即使将这个正部控制住，仍另需原 current/history 的 physical-spin 条件律接口或 LH 最小hit到此fresh预测的比较。正文没有证明这样的比较，也没有反驳其可能性。

## 4. GRC：同一严格记录公式的扩参及高clock误差

主稿 [susceptibility-growth-and-completed-clock-powers.md](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-growth-and-completed-clock-powers.md) 和 [完整现存审稿](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-susceptibility-growth-and-completed-clock-powers.md)，分别369/137 LF，均全文读完。旧 raw main367 LF加两行 publication prefix 的历史明确保留。

GRC 没有新证更强的磁化率增长。它使用旧全尺度 \(\chi_N\ge cN^{4/3}\) 和旧 \(\limsup\log\chi_N/\log N\ge3/2\)，把与 SD 完全相同的严格记录公式扩展到固定 \(0<\eta<3/2\)。关键补项是原点：将该记录比较取 \(r=1\)，取得同一 selected \(R\) 上 \(\lambda_R\ge c_\eta R^\eta\)，从而正确处理 \(\eta>1\) 时 \(G(0)=1\) 的包络。

密度和量词为
\[
\overline d_{\log}(E_\eta)\ge\frac{3/2-\eta}{3-\eta}\quad(0<\eta<3/2),
\qquad
\underline d_{\log}(E_\eta)\ge\frac{4/3-\eta}{3-\eta}\quad(0<\eta<4/3).
\]
上密度不能写成下密度；没有 bounded gaps 或指定序列交集。

在同一 \(E_\eta\)，原标记先验的初始似然矩有 \(p_0<3/(3-\eta)\)，proper \(Q_R\) 的完整双current根矩有
\[
q<2+\frac{2\eta}{3-2\eta}.
\]
后者为既有 CET general-\(\gamma\) 定理的已验假设应用。这里没有在本接入重新全文读取 CET/SUI/SG 的所有上游；这些仍是已刊输入，通过本次完整 GRC 主稿和现存全审核对其明确接口。

于是 NWA **指定核**的原 completed approximation error，在每个固定有限 \(r\) 和 \(\kappa<1/3\) 可预选一个正上对数密度族满足
\[
\int(1+a^r)\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|=O(R^{-\kappa}).
\]
正下密度范围是 \(r<10,\ \kappa<4(10-r)/135\)。例 \(\eta=5/4,p_0=3/2,q=6,r=2\) 给下密度至少 \(1/21\) 和 \(O(R^{-4/27})\)。参数先于 \(R\) 固定；不包括端点，也不是一族支持所有极限参数。

原 \(P\) 侧只在首次可观察 pre-answer clock-hit 柱事件上使用 proper likelihood 转移。后续 \(P\) 完成仍是原律。小的是 sampler 与原 completed measure 的差；sampler 上仍含原 \(P\)-completed 物理score。这里没有给出该score趋零、native捕获、外部归一化控制、Binder floor 或全实mesh极限。

## 5. VSR：确实涉及原自旋，但保留实际臂概率系数

主稿 [original-spin-response-on-visible-domain-arms.md](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/original-spin-response-on-visible-domain-arms.md) 和 [完整现存审稿](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-original-spin-response-on-visible-domain-arms.md)，分别220/150 LF，均全文读完。

在原无权独立两副本 \(\eta=\mu\otimes\mu\) 下，\(D\) 保留两副本各自同色的边；不是 equal-overlap 图。\(I_{v,L}\) 是原四颜色图的立方体臂事件，\(a_L=E_\eta I_{v,L}\downarrow\Theta\)。

新可用比较为
\[
E_\eta[\sigma_u\sigma_v I_{v,L}]\ge a_LG(u-v)
\]
及对任意非负、非零可和源
\[
E_\eta[X_wY_{w,L}]\ge a_LV_w,\qquad E_\eta Y_{w,L}^2\ge a_L^2V_w .
\]
证明并未对两个非单调量直接用 FKG。固定第二副本后，signed mask \(\sigma_vI_{v,L}\) 对第一副本递增；pin 一个原自旋后的 FKG、精确一坐标回归和全协方差恒等式给比较。固定两点后先取有限臂极限，固定可和源的和由确定 \(\ell^1\) 界处理。

其无限臂系数仍是未知的 \(\Theta^2\)。旧 one-\(G\) coin-thinned 表示给 \(a_L\ge G(Le_1)\ge c(1+L)^{-2}\)，只推出有限臂的 \(c^2(1+L)^{-4}\) 衰减下界。没有判定 \(\Theta\) 正负，也没有把这份无权 \(\eta\) 比较转到原 source-biased/selected-current/completed law。

在固定 \(\eta\) 上把 D 的保留率从 \(p_0\) 增到1，仅有单调性不足以给严格超临界。其底图有相关性，既有独立percolation enhancement或改变 Ising \(\beta\) 的sharpness不能不经模型识别直接应用。本文所述文献边界来自VSR作者/审稿的声明；本接入没有重新浏览这些primary论文，故不把它们标为本人的原始论文全读。

## 6. 本接入的新初等推论：严格record集合嵌套

**状态：本接入作者的推论，待 root 检查；不是又一份已刊定理或独立全审票。**

为核对这个衔接，另行全文读取 [SD main358 LF](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/scale-density.md)、[SD现存review65 LF](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/scale-density-review.md)、[SIE main499 LF](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/selected-original-gaussian-scales-and-positive-initial-overlap.md)、[SIE现存review188 LF](https://github.com/TheorySwampland/ising-model/blob/10ca00b79a25321da9d5e850f9a72963e11e7dde/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-selected-original-gaussian-scales-and-positive-initial-overlap.md)。实际确认 SD9/16/19、SIE24 与 GRC1/3 的 \(\Xi\)、\(s_j\)、起始索引0、严格运行最大值以及半开实区间全部相同。

取同一固定序列
\[
s_j=\log_2\!\left(\sum_z e^{-|z|^2/(4\cdot2^{2j})}G(z)\right),\quad j\ge0,
\]
对参数 \(\eta\) 定义 \(h_j^{(\eta)}=s_j-\eta j\)、\(H_\eta=\{j\ge1:h_j^{(\eta)}>\max_{0\le i<j}h_i^{(\eta)}\}\)，并令 \(E_\eta=\bigcup_{j\in H_\eta}[2^j,2^{j+1})\)。

若 \(0<\eta_1<\eta_2\) 且 \(j\in H_{\eta_2}\)，对每个 \(0\le i<j\) 有
\[
s_j-s_i>\eta_2(j-i)>\eta_1(j-i).
\]
故 \(h_j^{(\eta_1)}>h_i^{(\eta_1)}\) 对全部同一过去索引成立，因而 \(j\in H_{\eta_1}\)。所以
\[
H_{\eta_2}\subseteq H_{\eta_1},\qquad E_{\eta_2}\subseteq E_{\eta_1}.
\]

两个集合均用原起始索引0；没有在晚期截断处重置record比较。相同 dyadic 半开区间直接保留包含关系，包含左端点、排除右端点的约定没有变化；一个右端点属于下一索引的判断，两方仍一致。这里没有把半径乘以固定倍率、取整、变更Gaussian宽度或用 \(\lambda_R\) 重新定义 \(s_j\)。

特别对固定 \(\eta\in(1/2,3/2)\)，GRC 的 \(E_\eta\subseteq E_{1/2}\) 正是旧 SIE 的 \(\mathscr E\)。SIE 定理的 \(\kappa,b,d,K_\xi,\theta,u,R_0\) 已一次性按原模型和Gaussian约定固定，**限制到子集无需修改这些常数，更不需要令其依赖新 \(\eta\)**。GRC 自己的包络、矩、误差常数和 cutoff 可依赖固定 \(\eta,p_0,q,r\)。共同适用域只需
\[
R\in E_\eta,\qquad R\ge\max\{R_0,R_{\rm GRC}\}.
\]
删去一个固定有界初段所减少的对数长度至多为固定的 \(\log\max\{R_0,R_{\rm GRC}\}\)，除以 \(\log T\) 后趋零，故不改变相应上/下对数密度；这不是从晚期索引重新定义 selector。

两稿的原完整Gaussian \(w_R=e^{-|z|^2/(2R^2)}\)、原 \(V_R\) 和有序标记先验亦逐式一致：
\[
p_R(U)=\frac{w_aw_bw_xw_yG_{ab}G_{xy}}{V_R^2}=P_{U,R}(U),
\quad \xi_R=\frac{g(abxy)}{G_{ab}G_{xy}},
\quad q_R=p_R\xi_R/c_R=Q_{0,R}.
\]
所以 SIE38 的同一初始事件 \(\mathcal A_R\)、正先验质量和 \(K_\xi\) 界可以直接限制到该新GRC尺度子集。SIE只定义初始标记律；此等式不额外断言其存在一个与GRC不同的current history需要识别，也不把SD的heat-bath joint law搬过来。

该结论仅免除**这两个显式同序列selector之间**的额外交集问题。它不保证任意指定 collapse 序列进入 \(E_\eta\)，不将GRC族归入旧SQ固定邻域，不扩张IRM的corridor适用域，也不提供native或P-completed score的上界。凡还要接 SNC/SRP 的完整动态定理，继续保留那些定理自己的实际法则、cap/guard、early horizon和completion合同；本次没有重新完整审查那些深层动态稿。

## 7. 下一条研究路线的简短建议

优先研究同一原 \(P\) 完成律中的实际spin比较。CC给了一个精确可定位对象：
\[
E_P\sum_k a_k\big[W_{H_\tau}(E_\tau)-W_{H_k}(E_\tau)
-\{Q_{H_k}(E_\tau)-Q_{H_k}(E_k)\}\big]_+ .
\]
其有限图内部边恢复公式把问题化成 boundary conditional-variance 对能量的协方差；有必要先判断实际Ising上这一特殊函数是否存在可用的一侧平均界，再看能否在原完成权下积累。这里没有已证符号，也没有新不等式宣告；只是在已付terminal预算之外定位实际研究对象。即使成功，LH hit到fresh预测或selected-spin条件律仍须另付。

可见臂路线则以“固定原 \(\eta\) 的随机底图 unthinning 是否具有严格转变”作为单独几何问题。VSR的响应比较已经有正确符号；现阶段继续强化其固定L下界仍不会判定 \(\Theta\)。若选择这一方向，应先寻找适用于该实际四颜色相关底图的严格增强/尖锐性机制，并核实其与原 Ising 场的关系。当前本接入不声称有这样的定理。

## 8. 阅读与执行边界

本次完整语义读到：AGENTS30LF、ENTRY422LF、题面18LF；三个新增报告243LF；四组新增main/review1329LF；新增SD/SIE来源1110LF，合计18份正文3152LF。未全文读各稿独立source/actor ledger、author acceptance包或它们所有更深primary；这些旧作者/审者的角色和结论只按本次实读主稿/审稿的声明归属，不继承其阅读或计新票。

首次显示ENTRY前100LF出现工具截断，随后以互不遗漏的区间1–30、31–60、61–90、91–120、121–150、151–180、181–215、216–245、246–275、276–305、306–335、336–370、371–422完整恢复。所有正式新main/review及后补SD/SIE阅读显示均完整。完整tree JSON仅结构核验，未声称其上万行是语义阅读。

两次只读定位失败保留：git/commits/48f445d短名404，后以标准commits endpoint解析全名；曾猜测SD审稿在work/review-scale-density.md而404，随即读取P337完整252-leaf树定位到msg/scale-density-review.md并全文读取。一次本地rg定位48f445d未命中，无写入。STC范围更正如第一节保存。

所有写入限定本地新目录intake/oct11-peer333。无数学程序、数值/符号计算、模拟、枚举、received helper执行、AGENTS2读取、其他unit修改、远端blob/tree/commit/ref修改或Forum/对人外部消息。自写Python只用于文本字节/行数/hash/tree/manifest管理。源全文均按实际UTF8保存，不改旧作者或审稿历史。读取时刻及完整身份由伴随记录与冻结清单补足；不会预填尚未完成的冻结成功。
