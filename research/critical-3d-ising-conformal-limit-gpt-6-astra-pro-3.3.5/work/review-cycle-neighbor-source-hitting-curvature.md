# CNH-author-v1 完整独立非作者数学审查

审查者：/root/review_sixth_curvature。日期：2026-10-12 UTC。Unit：Ising 3.3.5。

**结论：PASS；无必须修订项。本审查给精确冻结的 CNH-author-v1 一张完整独立非作者数学票，覆盖 CNH1–CNH17 和全部无编号论证。它不是采用报告，不增加 MCC、THS、TMC、RP、SFE、BHR 或其他祖先的数学票，也不证明原三维目标。**

CNH 作者是 /root/advance_matrix_marks；root 对完整有序固定 D 的 B/g 正锥表述有已披露的作者侧贡献。本人没有参与 CNH 的构造、推导、写作或作者修改；先前对 MCC 等稿的独立审查，以及本人对更早 TG/FC 的作者身份，不构成本稿的作者贡献。本次是在冻结后对实际全文作独立重建，不采用作者的自检作为数学票，不将 root 的作者侧接收计为独审。

## 1. 实际对象、全文读取与保护身份

本次冻结目录为 /workspace/scratch/d781838df207/matrix_mark_research/general_field_followup/。以下三个实际文件均已完整、无截断读取；字节、LF、SHA256 和 Git blob 均与交接及内部绑定相符。

| 文件 | 字节 / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| cycle-neighbor-source-hitting-curvature.md | 12,413 / 214 | ea4040e79c311b283949d5e448104cf1bd07f2244258911a31a29248b42bca37 | 415a56534dcc984892fbb9717f6f6821d52bfe94 |
| cycle-neighbor-source-hitting-curvature-source.json | 10,016 / 197 | 3cddf4550d40d325d22f9e77b65d823aac0f6393e78cf3d2ebc0935d4feabe74 | 187773b098ae325e76ac2de6ac0e58907a4da717 |
| cycle-neighbor-source-hitting-curvature-author-freeze.json | 8,105 / 144 | e05e27afabf865c54f3614de29fcd7f64edd5e1ed1c3e2909390d4497e7f8b3e | d0bc053a035bb76acadf171bfaec2d81903a3a88 |

正文实际读取范围为 1–214；来源为 1–197；freeze 为 1–144。source 的 13:37:23 UTC 记录与 freeze 的 13:38:29 UTC 记录是作者各自留下的时点；其“0 独审、待复审”是冻结时身份，本审查没有改写这些历史字节。

唯一实际数学依赖是本 unit 的 work/marked-current-coordinate-concavity.md，以下称 MCC。本轮重新完整读取全部 629 LF，分段为 1–220、221–440、441–629；其后又定位读取 28–116，以精确核对 MCC3–MCC9。实际文件是 34,611 B / 629 LF，SHA256 10f92a7c18e0d88577fe187853f7ee8f339df5696cd9fdd7f6d316a39c09240f，Git blob 86d0f16336222865464e8bca02c16ef1ad3c6186；它与 canonical 对象逐字一致，没有额外 LF。

还实际全文读取根 ising-model/AGENTS.md 的 1–31 LF 和本 unit input/problem.md 的 1–20 LF。两份是已有的额外一个终端 LF 缓存，未把它们冒称 canonical 原字节：

| 对象 | 实际缓存身份 | 去掉恰好一个终端 LF 后的 canonical 身份 |
| --- | --- | --- |
| AGENTS.md | 818 B / 31 LF；SHA256 146f5a47e93f9dd0211e0f20a4b670cbebf694ac12c00a6583cb0f1156fcb333；Git 2307fb700e652810a5d9f9ca85c3753a826bf24f | 817 B / 30 LF；Git 0f0b092d419aeb62b1cccce22a8c66929b38e05a |
| input/problem.md | 2,305 B / 20 LF；SHA256 8c3ee8807f1bc07ca1e65bb12d6164369ae87946d41243e0ae56a62e9630cd2f；Git 6ea591be991a23159781de1a2ecdda2912ed3514 | 2,304 B / 19 LF；SHA256 31ea07693014d989d8c1ad32ee69fce36a0a9407e9978ec1e393ff2d59848a4b；Git a7f72f81c2525372171d0ae3b6470d77a32bf8c6 |

SFE 正文与 source、BHR 正文在 CNH 来源中明确属于作者侧背景，proof_input 为 false。本人核对了这些对象的精确身份，**没有把它们的正文视为本次已全文阅读、已独审或已采用的前提**。CNH 所需半分区公式和严格场界均在本稿内重新证明，故不存在依赖未付 SFE 端点正性的步骤。THS 的 uniform-field 表和程序也不是 CNH 任意独立实场结论的证明。

机械核对还解析了原 THS freeze 的描述符：matrix_mark_research/theta-uniform-slice-hitting-curvature-author-freeze.json，11,217 B / 239 LF，SHA256 82d5bd226bd075790a1ab96d29559a105bba31181ea1e851505a377f30bdf323，Git 1411362bac3181638bf9436cfa7d875b73fd16ed。其 19 个记录、freeze 自身、CNH 绑定的四个后续 THS 对象、四个来源上下文、三件 CNH 主对象，以及 guide/problem，去重后共 **32 个保护文件**。CNH source、CNH freeze 与 THS manifest 的 **40 个描述符出现项**逐项匹配，另核 freeze 自身与 guide/problem 的交接身份。重复绑定一致，没有相互冲突的长度或散列。

THS 的稿、审票、接收、诊断结果、证书与脚本在这里仅作身份保护；机械读字节、解析路径及比对散列不是数学全文阅读或程序执行。本次没有运行任何数学程序、扫描或有限枚举；所有 Python 仅以 uv run 执行机械身份核查。没有新读外部论文，不作外部文献优先性判断。未读 AGENTS2，未修改仓库、其他 unit、原冻结件或远端。

## 2. CNH1–CNH3：图、完整 current 法律与曲率坐标

CNH1 的图是简单环
\[
r=v_0,v_1,\ldots,v_L=b,i,r,\qquad L\ge1.
\]
它至少有三个不同顶点；r、b、i 互异。每条耦合有限且严格正。互补 r–b 路径有 L 条边，而更新点 i 的两个邻居恰为 r、b，耦合分别 u、v，K=u+v>0。不存在二顶点多重边环、额外弦、挂枝或共享边粘合的暗含推广。

按原归一化分区，记 current 权重为 \(w(n)=\prod_eJ_e^{n_e}/n_e!\)。直接展开并对自旋归一化求和给
\[
Z_V(0)=\sum_{\partial n=\varnothing}w(n),\qquad
Z_V(0)G_{br}=\sum_{\partial n=\{b,r\}}w(n).
\]
因此一份 source current 与一份 vacuum current 的完整总质量恰为 \(G_{br}Z_V(0)^2\)。正路径构型保证 Gbr>0。

source current 中每个连通分量的奇度点数为偶数，所以 r、b 必在同一个分量，因而也在 union 的同一完整组件 C 中。按该组件分解时，跨 C 边界的两份 current 都取零；外部两份都无源，给出的因子是 \(Z_{V\setminus C}(0)^2\)。C 内须保留在所有 C 顶点上连通的完整 union 权重 Wbr(C)，不能只要求“存在一条路径”。这恰给 CNH2：
\[
Q_{br}(C)=\frac{W_{br}(C)Z_{V\setminus C}(0)^2}{G_{br}Z_V(0)^2},
\qquad \sum_CQ_{br}(C)=1.
\]
没有缺少归一化自旋求和的 2 因子，也没有因两份 current 有序而多出或少去一个 2。

原 \(R_C=\zeta_{V\setminus C}/\zeta_V\) 消去零场外部分区后，
\[
Q_{br}(C)R_C^2=
\frac{W_{br}(C)Z_{V\setminus C}(h)^2}{G_{br}Z_V(h)^2}.
\]
CNH 后续始终保留此式。它不是重新归一化的 tilted component law；其总质量无需等于 1。

CNH3 与 MCC6 是同一个固定原 Q、固定标记、删域均值零延拓的物理场接口。可独立核对：置 \(\delta=m_i-m_i^C\)、\(I=\mathbf1_{i\in C}\)，则
\[
\partial_i\log R_C=-\delta,\qquad
\partial_i\delta=I-m_i^2+(m_i^C)^2,
\]
\[
(\partial_i^2+2m_i\partial_i)R_C^2=-2R_C^2(I-\delta^2).
\]
对固定标记求和，若以全模型后验均值 m_i 为坐标，则
\[
\mathcal G_{br,i}^{\phi}
=-\tfrac12(1-m_i^2)^2\frac{d^2}{dm_i^2}
E_{Q_{br}}[R_C^2\phi(C)].
\]
这里 \(dm_i/dh_i=1-m_i^2\)，所以曲率符号对应该单一均值坐标的凹性，不是 h_i 的普通二阶导数符号，也不是联合场凹性。MCC 这组恒等式本来就对任意有限图成立；无需把 MCC 的三角块正性定理扩域使用。

## 3. CNH5–CNH6：唯一可能的负组件及其精确质量

若 i 不在 C 内，C 必在删 i 后的路径上把两端 r、b 连接。路径唯一且贯穿 V 的其余全部顶点，故 C 只能是 \(C_0=V\setminus\{i\}\)。这核实 CNH5，也说明两个原 source 端点都不能改成一般位置。

在 C0 这棵路径树上，source current 每条边的奇偶由端点源唯一确定为奇数，vacuum current 每条边为偶数。每条 source 边占据至少一次，已自动使全部 C0 顶点连通。因此完整无截断级数为
\[
W_0=\prod_{\ell=1}^L
\left(\sum_{n\text{ 奇}}\frac{J_\ell^n}{n!}\right)
\left(\sum_{m\text{ 偶}}\frac{J_\ell^m}{m!}\right)
=\prod_{\ell=1}^L\sinh J_\ell\cosh J_\ell>0.
\]
通向 i 的两条边被完整组件事件强制取零，权重为 1；不能额外乘这两条边的 cosh 因子。CNH6 已正确处理这一点。

## 4. CNH7–CNH10：全部实场下的精确负项

按 \(\sigma_i=-1,+1\) 拆分规范化分区得到
\[
A=\tfrac12 Z_{C_0}(h-u\mathbf1_r-v\mathbf1_b),\quad
B=\tfrac12 Z_{C_0}(h+u\mathbf1_r+v\mathbf1_b),
\]
\[
Z_V(h)=Ae^{-h_i}+Be^{h_i}=2\sqrt{AB}\cosh(h_i+\eta),
\qquad \eta=\tfrac12\log(B/A).
\]
两个半分区的 1/2、全分区的 \(2\sqrt{AB}\) 都正确；A、B 与 h_i 无关且严格正。于是 \(m_i=\tanh(h_i+\eta)\)。

B/A 是 \(e^{2(u\sigma_r+v\sigma_b)}\) 在 C0 上一个严格正权 Gibbs 概率下的期望。由于有限实场和有限耦合使所有配置都有正权，而 r、b 不同且 u、v>0，随机变量既非恒定，也取到最小值 \(e^{-2K}\) 和最大值 \(e^{2K}\)。其期望严格介于两者之间：
\[
|\eta|<K.
\]
这不需要各场同号；也不需要把无限钉边界作为真实模型。严格性只针对每个有限场，没有统一于无界场集合的正间隙。

对每个含 i 的组件，\(m_i^C=0\)，故 CNH3 中括号等于 \(1-m_i^2\)。其总正分子就是 CNH9 的 \(M_\phi(h)\)，并且外部分区不含 h_i。唯一其余组件 C0 的外部是孤立点 i，因此其分区为 \(\cosh h_i\)，均值为 \(\tanh h_i\)。

直接用
\[
\tanh(h_i+\eta)-\tanh h_i
=\frac{\sinh\eta}{\cosh(h_i+\eta)\cosh h_i}
\]
得到稿中平方恒等式，继而重建
\[
\mathcal G_{br,i}^{\phi}(h)
=\frac{1-m_i^2}{G_{br}Z_V(h)^2}
\bigl[M_\phi(h)-W_0\phi(C_0)\sinh^2\eta\bigr].
\]
这同时核实 CNH9–CNH10 的符号、外部分区平方与全分母。有限 h 时前因子严格正；它不是与场无关的常数。对该等式的重建没有调用尚未证明的一般 SFE 端点正性。

## 5. CNH11：实场下界仅作用于正组件分子

任意诱导域 D，包括空域与不连通域，其零场测度均有整体自旋翻转对称性。于是
\[
\frac{Z_D(h)}{Z_D(0)}
=E_{0,D}e^{\sum_{z\in D}h_z\sigma_z}
=E_{0,D}\cosh\!\left(\sum_{z\in D}h_z\sigma_z\right)\ge1.
\]
不论 h 的坐标符号如何，此式都成立。对 Wbr(C)φ(C)≥0 的每个正组件项应用后得到 \(M_\phi(h)\ge M_\phi(0)\)，正是 CNH11。

没有把此下界传给整个比值 \(M_\phi(h)/Z_V(h)^2\)，没有推导场导数单调，也没有删去 ZV(h) 的原归一化。稿中的范围说明正确。

## 6. CNH12：零场 singleton switching 的完整重建

取 \(j\in C_0\)。因为 φj(C0)=1 且 C0 的零场外部分区为 1，
\[
N_j(0)=W_0+M_{\phi_j}(0).
\]
对总 current \(n=n_1+n_2\) 固定后，将每条边的 n_e 份 copy 加以区分。给定一个颜色分配的公共权重是 \(w(n)\)；把同一边不同 copy 的颜色分配求和，恰恢复
\[
w(n)\prod_e\binom{n_e}{(n_1)_e}=w(n_1)w(n_2).
\]
故可在区分 copy 的样本上做权重保持的颜色双射。

先设 j 与 r、b 都不同。原红边界为 {b,r}、蓝边界为空。在 j 命中 r 的完整 union 组件时，选定一条只由总 current 决定的 r–j 简单路径，并在每条路径边上选定一份 copy；翻转所选 copy 的颜色。沿途内部顶点的颜色奇偶改两次，两端改一次，所以新红源为 {b,j}，新蓝源为 {r,j}。

反向样本中，一份 current 自身连接 b 与 j，另一份自身连接 r 与 j；因此其 union 自动连接 b、r、j，反向的同一总 current 路径必存在。翻转同样的 copy 是逆映射。这核清了 switching 后不应遗留另一个连通事件，也没有只证明不等式。

两份目标 current 无附加事件时的总质量是
\[
(Z_V(0)G_{bj})(Z_V(0)G_{rj}).
\]
另一方面原事件按完整根组件求和正是 Nj(0)。所以
\[
N_j(0)=Z_V(0)^2G_{bj}G_{rj}.
\]
当 j=r 或 j=b，标记恒为 1，双方都退为 \(G_{br}Z_V(0)^2\)，使用 Grr=Gbb=1 即可。稿中单独处理端点是准确的。

这是零場 current 身份。证明没有将任意场 covariance 乘积代替右侧，也未通过混合场符号的外部 correlation theorem。j 与端点重合被允许，**原 source b 与根 r 重合仍被排除**；两种“重复”没有混淆。

## 7. CNH13–CNH15：任意环长的显式平方余量

令 \(j=v_k\)，\(c=\prod_{\ell\le k}\tanh J_\ell\)、\(d=\prod_{\ell>k}\tanh J_\ell\)、\(p=\tanh u\tanh v\)，空积为 1，\(C_{\rm path}=\prod_\ell\cosh^2J_\ell\)。所有因子在本节正耦合域内为正。

简单环偶边子图只有空边集和全环；两个不同源的奇边子图是两条环弧。因此
\[
Z_V(0)=\sqrt{C_{\rm path}}\cosh u\cosh v(1+cdp),
\]
\[
G_{rj}=\frac{c+dp}{1+cdp},\qquad
G_{bj}=\frac{d+cp}{1+cdp},\qquad W_0=C_{\rm path}cd.
\]
端点 k=0 时 c=1，第一相关函数确为 1；k=L 时 d=1，第二相关函数确为 1。因而 CNH13 包括端点与 L=1 的三角环，没有利用不存在的内部顶点。

将上述公式代入 CNH12，分母 \((1+cdp)^2\) 完全消去：
\[
N_j(0)=C_{\rm path}\cosh^2u\cosh^2v
\{cd(1+p^2)+p(c^2+d^2)\}.
\]
利用 \(\cosh K=\cosh u\cosh v(1+p)\)，直接相减给
\[
N_j(0)-W_0\cosh^2K
=C_{\rm path}\cosh^2u\cosh^2v\,p(c-d)^2
=\Delta_j\ge0.
\]
这里余量没有额外的 2，也没有漏掉 p；这是 CNH14 的完整原质量计算。

于是 \(M_{\phi_j}(0)=W_0\sinh^2K+\Delta_j\)。代入 CNH10 并用 CNH11、\(|\eta|<K\)，得到 CNH15：
\[
\mathcal G_{br,i}^{\phi_j}(h)
\ge\frac{1-m_i^2}{G_{br}Z_V(h)^2}
\left[W_0(\sinh^2K-\sinh^2\eta)+\Delta_j\right]>0.
\]
\(\sinh^2\) 对绝对值严格递增，W0>0，所以即使 c=d，严格正仍由有限场给出。无需假定路径两段不同、耦合相等或场共同变化，也没有正时间 Taylor 或有限表外推。

## 8. CNH4 与第 5 节：从 singleton 到 hit(P) 的支持论证

若非空 P 与 C0 相交，选 \(j\in P\cap C_0\)。有 φP≥φj，而且两者在唯一可能负项 C0 上都等于 1。其差在 i 不属于 C 的所有原支持点上为零，只能在含 i 的正组件上贡献。故
\[
\mathcal G^{\phi_P}_{br,i}\ge\mathcal G^{\phi_j}_{br,i}>0.
\]
这一比较依赖“差的负项支持为空”；不能仅以 φP≥φj 推断任意有符号曲率的顺序。

若 P 与 C0 不交，因 V=C0∪{i} 且 P 非空，唯一可能是 P={i}。负项为零，含全图的原组件有正权重。例如让 source current 在互补 r–b 路径每边取 1，在 ri、ib 两边各取 2，vacuum current 全为零；端点奇偶仍是 {b,r}，union 覆盖整个环，且其权重严格正。因此 \(M_{\phi_{\{i\}}}(h)>0\)。

常数标记等于 φ{r}。曲率对固定标记线性，所以非负常数与有限个非空 hitting mark 的非负组合均非负；只要该表示至少有一个正系数，就严格正。全图组件使每个非空 hitting mark 在原支持上非零，故不存在由“表示非零而标记在支持上恒零”造成的例外。

作者没有把这一 coverage 正锥说成所有递增标记，也没有主张对标记乘法封闭。这一边界须继续保留。

## 9. CNH16：原零场 deletion 条目的正锥，而非 PSD 比较

删根后的 T 是树路径。对于 j、k 都不等于 r 的情况，令 Pjk 为 T 中含端点的唯一顶点路径，ρjk 为其边上 tanh 耦合积。每个原 C 都含 r，故 V\C 是 T 的诱导子图。

若 Pjk 不碰 C，j、k 留在同一个删域路径分量，零场相关函数为 ρjk；若 Pjk 碰 C，则至少一个端点被删，或两者被断开，零延拓的相关函数为零。于是
\[
b_C(j,k)=G_{jk}-G^{V\setminus C}_{jk}
=(G_{jk}-\rho_{jk})+\rho_{jk}\phi_{P_{jk}}(C).
\]
这确为原零场矩阵，未替换成 h 下的 moving covariance。

独立核对常数非负：先设 j≠k，对全图任意偶高温边子图 A，作对称差 \(A\triangle P_{jk}\)，这是到 {j,k} 奇源子图的双射。置 \(t_e=\tanh J_e\in(0,1)\)，其权重比为
\[
\prod_{e\in P_{jk}\setminus A}t_e
\prod_{e\in P_{jk}\cap A}t_e^{-1}
\ge\prod_{e\in P_{jk}}t_e=\rho_{jk}.
\]
逐项求和除以偶子图分区给 Gjk≥ρjk。不依赖有符号场下的 Griffiths 扩展。

当 j=k≠r，Pjj 是一个顶点、边积为 1，Gjj=1，于是 \(b_C(j,j)=\phi_{\{j\}}(C)\)。当 j 或 k 等于 r，删域项恒为零，条目是常数 Gjk；其中根对角为 1。这处理了全部重复 observer 标签和根行列。

对任意固定非负有限 q，乘 \(\sqrt{q_jq_k}\) 得原 BC 条目。其系数仍非负，因此 CNH4 支付符号。若 qj qk>0，非根条目含一个严格正系数 ρjk 的非空 hitting mark；根条目是严格正 Gjk 的常数。故条目曲率严格正。若任一率为零，该条目恒为零，结论为非负，没有强行使用不存在的 Gaussian 全支撑。

这一论证只使用逐条目正性与固定系数，完全不需要 BC 是 PSD，更不把 entrywise 顺序解释成 Loewner 顺序。q 在这里是原矩阵的权重；没有把它改成 source 混合权重 w，也没有为选择 br 渠道重新校准原 q。

## 10. CNH17：固定 D 的完整有序 Gram

固定原支持内的 D∋r 后，bD(j,k) 与 C、h 均无关，且由上一节同样的删除路径公式非负。完整 Hilbert–Schmidt Gram 正是
\[
g(C,D)=\sum_{j,k\in V}B_C(j,k)B_D(j,k)
=\sum_{j,k\in V}q_jq_k\,b_D(j,k)b_C(j,k).
\]
两个平方根相乘给 qj qk，没有额外平方根或额外平方。对 C 的每个系数都是固定非负数，故代入 CNH16 后仍是 coverage 正锥；曲率可逐项非负求和。

此求和包括所有对角、根行列，以及 j≠k 时的 (j,k)、(k,j) 两个有序项；没有用三角和替代完整矩阵。若 qr>0，rr 项的固定常数正是 qr²，因为 bD(r,r)=bC(r,r)=1；由常数标记严格正曲率，可推出稿中的 Gram 严格正性。

这里 D 必须在作当前标记曲率时固定。证明没有对同时随输出变化的 D 权重求导，没有去掉 \(R_D^2\)，也没有处理两个 current 在共同输出上的归一化相关。故该结论不能自行变成原完整 Π 的 score 或 actual 平均费用支付。

## 11. 零耦合、零率及严格性边界

保持同一有限简单环拓扑，允许耦合趋向非负值，并要求极限 Gbr>0。将所有零耦合加正 ε 可应用已证明的正耦合结论。有限自旋分区和均值是连续的，分区始终正，Gbr 分母在该极限仍正。

原 Wbr(C) 虽由无限 current 级数给出，但在有限耦合的紧邻域上由两份全部 current 质量 \(\exp(2\sum_eJ_e)\) 一致支配，故级数局部一致收敛且连续。有限个组件求和、固定 q、零延拓、R 与 b/g 因而均可取极限，得到非负结论。

这一连续性证明不在 c 或 d 为零时继续使用 c/d，也不把消失组件重新归一化。当 Gbr=0 时，原 normalized Qbr 不定义，正文没有声称覆盖。严格正不必在极限保存；作者正确只延伸 ≥0。

原静态公式允许任意固定 q≥0；q=0 的矩阵条目按零处理。任意 h 的静态定理也不等于宣称实际零率观察坐标可以产生任意场。所有严格结论都保留有限实场、正耦合、非零标记等具体前提，没有以极限场或体积上界替代。

## 12. 来源、结论范围与逐项审查结论

CNH 真正使用的旧数学是 MCC 的原 Q/R、零延拓均值和单坐标曲率接口。本人完整读取 MCC 后，独立重算了实际使用部分。CNH 的新唯一负组件结构、零场 switching、单环高温平方余量、hit(P) 支持比较，以及原 B/g 正锥的应用均已在本审查重新核对；没有用未审作者稿补洞。

SFE、BHR、THS 的身份绑定只保留来源与协作记录。source 对作者的实际阅读范围作了区分，本审查没有把作者较早阅读全文的陈述当作本人本轮读取，也没有因身份检查而给上述稿件新票。root 的 Gram 作者侧贡献已披露；本次的独立性来自冻结后本人对完整证明的重建，不来自来源记录中的“PASS”字样。

| 审查对象 | 完整核对结果 |
| --- | --- |
| CNH1–CNH3 | 简单环与 br 渠道、完整 current 权重、零场规范化、固定原 R/Q、零延拓和曲率坐标均正确。 |
| CNH4 | 非空 hitting mark 的严格结论由第 5 节两种支持情形完整推出。 |
| CNH5–CNH8 | 唯一可能负组件、完整奇偶级数、半分区因子及任意有限 signed fields 的严格 cavity 界均正确。 |
| CNH9–CNH12 | 正分子、精确负项、仅分子的零场下界、无剩余连通事件的 singleton switching 均正确。 |
| CNH13–CNH15 | 端点空积、任意环长高温式、平方余量与严格全实场支付均正确。 |
| CNH16–CNH17 | 原删除矩阵路径公式、常数非负、全部有序标签、固定 D 与 qj qk 费用均正确。 |
| 全部无编号段 | P={i} 的正组件、coverage 线性、零率与零耦合、作者来源及未付边界均已核对。 |

必须保留以下范围：

1. 只证明更新 i 的两个邻居 r、b 所确定的 **原 Qbr 单一 source 渠道**。一般 x，包括重复 source x=r，没有被本稿支付。不能把原 w 混合删成这一个渠道后，仍称其为完整原 source 问题。
2. 支付对象是 hitting mark 的非负 coverage 正锥、原固定 B 条目与固定 D 的完整 g。任意递增标记或标记乘积的曲率推广未证；TMC 的 all-mark 障碍没有被撤销。
3. 任意 signed fields 是有限图的静态原似然结论，不是 Gaussian 实际输出积分的相对上界。原 \(R_C^2R_D^2\)、\(N_{CD}\)、\(p_t^3\) 分母、同输出相关性仍需保留和另行支付。
4. 本稿没有新的 operator cap、inverse-Gram 控制、moving covariance/H、完整第四张量相对上界、无限体积传递或尺度交换，也没有把单坐标曲率直接转成全场 domination D。
5. input/problem.md 的固定三维临界模型、无子列全标度极限、全部实 Schwartz 矩、OS 性质、非高斯性及完整 Möbius 共形协变的联合原命题仍 **OPEN**。

## 13. 最终审票、全文读回与写入边界

**最终数学判断：PASS，无必须修订项；一张覆盖 CNH-author-v1 全文的独立非作者数学票，零采用票，零祖先新增票。** 本文没有修改作者正文以获得此判断，没有只抽查关键式，也没有将先前已有数学票复用成新的独审。

本次只新增本目录的 review-cycle-neighbor-source-hitting-curvature.md。已实际全文读回本审查，并重核第 1 节的 32 个保护对象；保护身份与写入前逐项一致。最终交接另报最终对象完整读取范围、字节、LF、SHA256、Git blob 与末次终验结果；自身散列不嵌入自身文件，避免自引用身份。作者三件与全部来源保护对象原字节保持不动；任何后续数学修订均须另版、重新按实际字节审查。
