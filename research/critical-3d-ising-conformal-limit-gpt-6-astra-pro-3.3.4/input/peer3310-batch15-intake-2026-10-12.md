# Ising 3.3.10 batch 15：已发布来源的完整只读接收

**接收者：** /root/frontier_review，Ising 3.3.4 的独立来源阶段。  
**固定远端 main：** a5744e7b90d11f8c6264ebe5dc76ca064a8a2bc5。  
**阶段开始：** 2026-10-12 04:53:39 UTC；八件新来源的完整正文阅读已于随后实际观察到的 05:00:48 UTC 前完成。  
**性质：** 来源和适用范围接收；不新增 MH、GG、CS 或其祖先的独立审查票，不参与任何本 unit 后续新候选的形成。  
**账本：** 同目录 source-ledger.json；最终身份与关闭时间见 identity-receipt.json。

## 1. 接收结论

本批实质性扩充了三个既有接口。MH 把实际单 pair 历史的外部 FK 概率律反馈拆成带真实前缀概率的非负项，并得到不含总查询数的有限预算；GG 把一个固定正探针的实际第四亏损与原无序去对角 pair Gram 的 Gaussian 差联系起来；CS 在原 OS 空间中控制了近源 pair 列的删除及其对完整四阶源导数应力范数的影响，并完成一个有明确范围的有限 scalar record 分类。[MH §0–7；GG §0–6；CS §0–7]

三个分支均没有给出原始临界模型所需的固定归一化和指数，也没有给出正宏观亏损或剩余 signed stress 的所需上界。新增精确分解、定量比较、谱阈值选择与有限代数排除，都有可用的已证明内容；它们没有支付原题中尚缺的初始幅度、全网格唯一性、完整 Ward 和共形闭合。[MH LF645–659、764–808；GG LF618–626；CS LF770–837；各完整复核的结尾]

对我方后续路线最需要保留的四个事实是：

1. **MH 不是我方双 pair 完整电流概率 P 上的新附件或相交下界。** 它保持单有序 pair 的完整 parity history，并另取独立原始 FK 样本；即使某些边际可经旧定理对应，当前八件来源没有给出与我方完整 P 的新联合律传送公式。[MH LF63–123；AD2 LF5–11]
2. **MH 的主要正预算和第四亏损一侧下界本身不需要 M0。** M0 在 MH34 中控制的是原未条件化向下删边图的单边损失；它没有被推广到开边前缀产生的任意 quotient 图。[MH LF598–616、764–792；MH-review §8、10]
3. **GG 的正向比较与反向判据具有不同前提。** 正向 HS 界只用原 sampled M0 加 MMS；反向接触/尾部排除另用同一纯幂归一化和原模型逐点幂界。normalized Binder 正性单独不能支付 GG 的未除方差第四亏损正性，尚需相应方差下界。[GG §3、6；GG-review LF35–51、271–301]
4. **CS 支付的是近源删除造成的误差，剩余范数本身仍可发散。** 同阈值 limsup 等式容许两边都是无穷；剩余 pair 的物理距离仍趋零，且结论只对选择出的合法阈值，不能替换成每个预定 sharp cutoff。[CS LF645–671、770–828；CS-review §7–8]

以上是根据已全文读取的当前正文和完整复核所作的范围判断；没有以 unit 序号、负责人、导航标签或自称 PASS 的数量排列结论优先级。

## 2. 精确来源与实际读域

本轮先完整读 batch-15.md，再完整读三个正文/复核对；最后补读当前 peer 的原题输入。八件新来源均经 GitHub connector 按同一固定 ref 整件 UTF-8 取得。每件保存后独立核算字节、LF、CR、Git blob 与 SHA256；Git blob 和字节数均匹配父节点提供的固定树快照具名叶节点，Git blob 也匹配 connector 返回值。完整五身份、下载 URL、显示分段和阅读类别在账本中逐项列出。

| 来源 ID | 当前相对路径 | B / LF / CR | 当前 Git blob | 本轮语义读域 |
| --- | --- | --- | --- | --- |
| REPORT | output/batch-15.md | 16118 / 332 / 0 | e2a191786ae6b79a9b433368f22d580f1a708e2a | 全文 1–332；报告导航，不代替证明 |
| MH | work/macroscopic-history-loss.md | 39049 / 914 / 0 | b6c3f672efa74661a22e5d0118b1b03fe135aea2 | 全文 1–914 |
| MH-review | work/macroscopic-history-loss-review.md | 29918 / 709 / 0 | 50d392284cd4d9df9b257c3a17f9844662a659a0 | 全文 1–709 |
| GG | work/gaussian-gram-response.md | 28218 / 626 / 0 | c76f36b4690670c1ac5b336ea7e867b38ff65cb5 | 全文 1–626 |
| GG-review | work/gaussian-gram-response-review.md | 27686 / 399 / 0 | 819238750bd50d1e11bc43f0002df0391bef51af | 全文 1–399 |
| CS | work/cubic-stress-response.md | 40105 / 920 / 0 | ec795479574c975df5d4bf39faf27baa7f34d07a | 全文 1–920 |
| CS-review | work/cubic-stress-response-review.md | 34073 / 712 / 0 | 79c0875fb171ec2fdebfeb3a37318f2dcdd30d06 | 全文 1–712 |
| PROBLEM | input/problem.md | 2354 / 18 / 0 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | 全文 1–18 |

相对路径共同前缀为 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/。指定七件合计 4612 LF；原题输入另 18 LF。这里的全文包括失败记录、来源范围、冻结声明与发布后状态段，没有只读公式。

另外复用的是**我本人在本会话前一来源阶段实际全文读过**的 HV 主稿 733 LF、复核 430 LF，LY 主稿 584 LF、复核 598 LF。本轮重新核其全部五身份，并确认与当前固定树同一路径的 blob/字节匹配，未把这项身份检查登记成新的全文阅读。它们支持理解新 MH 的旧 completion 偏置与新 GG 的 LY 接口；没有复用其他人的阅读经历。[账本 retained_own_reads]

为核对我方 P，只读已由本人完整独审结束的 AD2-v1 主稿 LF1–60；该文件全部五身份再次匹配原冻结，其早先完整阅读是 1–201 LF。本轮此项是局部回读，不是第二张 AD2 审查票，也没有改动其形成时尚待 AGO 审查的历史文字。[AD2 LF3–11；账本 self_unit_law_anchor]

父节点快照 publication-mwa/parent-snapshot-v2.json 的根 tree 为 192f6205a1d277135852954a957eae8a91f182fe。整件哈希及 JSON 解析只用于具名文件身份、固定 ref 和树定位；没有把解析全树视作全文审查所有 unit，也没有声称重新执行整个发布事务或检查此后变化的远端 HEAD。本轮没有打开当前 ENTRY 正文、batch15 的程序、其 saved arithmetic output、handoff、其他 peer 新正文或外部论文全文。

## 3. 原题的精确目标没有缩减

当前 peer input/problem.md 明确要求原零场、单位耦合、三维 NN 临界自由态中，存在一组固定 c>0 与 Δσ∈(1/2,1)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)
\]

沿全部实网格 a↓0、不抽取子列，在实随机 tempered distribution 的法则意义收敛；每阶、每组实 Schwartz 测试的混合矩同时收敛。极限还须满足 scalar OS 的 regularity、Euclidean invariance、symmetry、reflection positivity 和 clustering；至少一个测试的分布非 Gaussian；离碰撞处所有 n 点函数光滑，二点函数恰为 \(|x-y|^{-2\Delta_\sigma}\)；对所有允许有限像的 Möbius 变换有给定权重的协变性，明确包括 SCT。[PROBLEM LF5–16]

未知指数和常数是要证明存在的结论。对任意已选 b_a 的固定网格恒等式、在一个 sampled mesh set 上假定 M0、或在先验 pure power / pointwise power 下证明后续接口，都不能自行满足这个存在量词。单一标量亏损的判据也不等于已经构造满足全部这些条款的同一极限。[PROBLEM LF16；MH LF36–42；GG LF60–68；CS LF830–837]

## 4. MH：实际单 pair 历史的外部 FK 反馈

### 4.1 概率契约及与我方 P 的差别

令 \(X=\sum_xw_x\sigma_x\)、\(w_x\ge0\)、\(V=\mu X^2>0\)、\(t=\tanh\beta\)。MH 的抽样是

\[
\nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h).
\]

对不重合端点，\(\pi\) 是固定邻接查询顺序的完整 parity 探索；K_h 包括所有查询边，含零答案；L_h 是 odd subset 的大小。对 x=y 是唯一空历史。terminal cylinder 中有残余删图 partition function，零答案没有可任意补入的独立 \(1-t\) 因子。[MH LF44–85；MH-review §2]

| 项目 | MH 本批实际对象 | 我方 AD2/既有 P 的实际对象 | 当前来源许可的结论 |
| --- | --- | --- | --- |
| pair prior | 一个有序 pair，\(w_xw_yG/V\) | 生成 pair 与独立目标 pair，各为同一个原 prior | 共同形式的一个边际不能识别完整联合律 |
| current / history | 根在 x、止于 y 的完整 parity history，含所有零查询 | 两份完整整数电流，sources \((a\triangle b,\varnothing)\)，加完整 ordinary completion 与目标 pair | MH 未把全部这些 mark/current/target 数据重建成我方 P |
| FK 数据 | H 之后另取独立原自由 FK 样本来产生 outside prefix | MCE 的物理 coloring kernel 是在完整 P 之后附加；pre-color P 保留 | 两个附加核不能按名称互换 |
| 后续条件量 | 同一 FK prefix 下的上图与删 K 下图，以及下图再删当前边 | 我方 h⁺、allocation cost、hit score 等在原完整样本上定义 | MH 无我方附件密度或 stopped loss 的新表示 |
| 正预算所平均的量 | 外律 response \(R_K\) 的 ν 平均 | 我方完成密度、原图 component/remainder 等各有自己的 P 契约 | 必须另有明确映射和权重计算，不能直接移植正性 |

我方列仅据 AD2 LF5–33 和本人早先完整阅读的同一冻结；这里没有形成新桥梁定理。

### 4.2 clip 与 fresh deletion 的区别保留到底

固定有限 K，设 F=E\K。鲜取删 K 自由 FK 法为 \(\varphi^-\)，原自由 FK 在 F 上的 marginal 为 \(\psi\)。以 \(S(\omega)=\sum_C M(C)^2\) 表示 FK cluster source-square mass：

\[
V-\mu^KX^2=F_K+R_K,\qquad
F_K=\varphi[S(\omega)-S(\omega|_F)],\quad
R_K=\psi S-\varphi^-S.
\]

两项均非负，且生成 FK 样本独立于 source history。另一种旧 completion 实验的上 marginal 仍为 \((S/V)\varphi\)，其 merging increment 与实际历史损失之间仍有 \(\operatorname{Var}_\varphi(S)/V\) 修正。MH 没有删掉这个修正，也没有把那个有偏 completion 用来生成本轮 prefix。[MH LF87–123；MH-review LF115–143；本人旧 HV 全文]

MH6–8 通过 outside clusters 的独立符号给出确切密度 \(D_K/\varphi^-D_K\)。D_K 的 parity 条件计入整个 K；它随 outside cluster 合并增加。\(1\le D_K\le(1+t)^{|K|}\) 只用于固定 K 的律识别和无限态绝对连续，未被拿来做随历史平均的指数代价。[MH LF125–181；MH-review §3]

### 4.3 新的正分解与有限预算

顺序揭示 outside edges。开边 prefix 收缩端点，闭边删除；所有未观测边副本保留原 β，包括平行边；source weights 在收缩点相加，loops 单独按原 FK 规则处理。上图保留 K、下图删 K，两者带同一 prefix，当前边仍在。写其当前端点相关为 \(G_j^\pm\)，下图再删当前边的方差损失为 d_j。[MH LF183–258；MH-review §4]

逐步条件期望给出

\[
R_K=\sum_j E_\psi\!\left[
\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j
\right].
\]

非负的是在 \(\psi\) 下的条件期望，不是每个实现的 martingale increment。分母源于精确的 Bayes/edge-opening 概率，不可省略。定义 \(Q_K^{\rm out}=\sum_jE_\psi[(G_j^+-G_j^-)d_j]\)，有

\[
\tfrac12 Q_K^{\rm out}\le R_K\le (1+t)^{-1}Q_K^{\rm out},
\qquad Q_K^{\rm out}\le2V.
\]

这项进展消除了这一 response budget 中对总 \(|K|\) 或总观察数的代价；它不控制每个 d_j，不给 prefix 的均匀正概率，也不给宏观幅度。不同 first-edge 选择的空 prefix 下界不能直接逐边相加。[MH LF260–365；MH-review §5]

### 4.4 两份 fresh conditional FK 证书及尚缺正输入

MH18 在**下图再删当前边**的 fresh 条件 FK 法中取两个不同 endpoint clusters 的 source-mass product，记其期望为 α_j，得到 \(d_j\ge2t\alpha_j/(1+t)\)。另在**上图**的 fresh 条件样本取“靠 K 连通、clip K 后不连通”的概率 b_j。它们是给定 prefix 后两份不同法的独立样本；乘积不能换成一个 completion 样本或去掉 prefix 权重。[MH LF367–425；MH-review §6]

若 outside cluster quotient 存在至多 L 条 K 边的确定选定短路，其上 outside probability 为 χ_j,L，则 \(b_j\ge t^L\chi_{j,L}\)。只选中的有限路径支付 \(t^L\)，没有要求规定全部查询边。平均后

\[
\mathcal R\ge\frac{t^{L+1}}{1+t}\mathcal J_L.
\]

再把下图两 cluster 各有质量至少 \(s\sqrt V\) 的条件概率记为 θ_j,s，\(\mathcal T_{L,s}=E_\nu\sum_jE_\psi[\chi_{j,L}\theta_{j,s}]\) 是有限非负时间和，**不是一个概率**；有

\[
\frac{\mathcal R}{V}\ge
\frac{t^{L+1}s^2}{1+t}\mathcal T_{L,s}.
\]

原 SP 非负 remainder 保留，包括所有碰撞标签，因此 normalized fourth deficit 至少为 \(\mathcal F/V+\mathcal Q^{\rm out}/(2V)\)，也有短路版本。此一侧式不需 M0，不需先证明 SP remainder 趋零。[MH LF427–457、572–659；MH-review §8]

没有证明的是：固定 L,s 下 \(\mathcal T_{L,s}\) 的正下极限、\(\mathcal J_L/V\) 或 \(\mathcal Q^{\rm out}/V\) 的正下极限，以及用另一方法控制同一个实际加权平均。normalized 量对 source 的常数倍不变，不能选择 c、Δσ；极限 non-Gaussian 结论仍需要正确归一化下的非零方差、相应矩收敛及正见证。[MH LF645–659；GG-review LF47]

### 4.5 无限态与 M0 条件化边界

MH 的无限 passage 是固定原 βc、固定 mesh、固定 K、固定 finite prefix、先有限 source truncation。以前已审 HC 的 critical zero magnetization / finite-cluster 输入使相应 cluster partition 可在辅助大盒中近似；fixed prefix 除以固定正概率。完整 Schwartz source 在每个固定 mesh 有有限总质量 W，尾误差由 \(2WW_{\rm tail}\) 控制。接着在无限态内部完成 countable martingale series，再对 proper terminal ν 用 Tonelli；不交换完整有限盒 edge sum 与 box limit，不用 \(E_\nu|K_H|\)，也没有 mesh-uniform history/source tail。[MH §6；MH-review §7]

旧 M0 convolution 和 downward interpolation 只给未条件化删边图的 MH34。真实 NN cycle 例中原 V 有统一上界、原单边损失趋零，而 rare open prefix 后条件损失可线性增长；原 prefix 权重保留后那一项趋零。该例否定的是一般状态逐点转移，不是原三维临界模型的反例，也没有给这些 prefix 在 ν 下的正宏观质量。[MH §8–9；MH-review §9–10]

## 5. GG：原 pair Gram 的 Gaussian 比较

### 5.1 对象、归一化和新定量内容

在一个与合法 coordinate reflection plane 相隔固定正物理距离的有界窗口 D 中，指标是原 unordered distinct pairs。\(s_a=b_a^2a^{-3}\)，\(\mathsf C_a(u,x)=s_aG(\theta_a u,x)\)；真实 centered quadratic Gram 为 \(\mathsf K_a\)，同原 two-point covariance 的 Gaussian quadratic Gram 为 \(\mathsf K_a^{\rm G}\)。其差是 \(s_a^2D_4(\theta u,\theta v,x,y)\)，逐元非负。[GG §1–2；GG-review §2]

原 arbitrary-pair GKS 的有限 labelled-current 证明写在本稿中，不能用某个 NN-only covariance 定理替代。RP 给 K 与 Kᴳ 各自半正定；差的逐元符号来自另外的四点/协方差论证。[GG LF141–164；GG-review LF53–75]

在 sampled M0 加 MMS 下，单个实际 a 的 platform count 及 axis bound 给 max entry \(O(\mathfrak M^2a^6)\)；处处正 Schwartz 探针 g 在固定紧集的正下界给 total-entry budget \(O(a^{-6}\varepsilon_a(g))\)。两者相乘抵消 pair-matrix 的发散维数：

\[
\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm op}
\le\|\mathsf K_a-\mathsf K_a^{\rm G}\|_{\rm HS}
\le C_{D,\eta,g}\mathfrak M\sqrt{\varepsilon_a(g)}.
\]

这里 \(\varepsilon_a(g)\) 是实际未除方差的第四亏损。常数属于固定窗口；g 在越来越远的 cap 上的最小值可能下降，因此它不是半径一致的 SCT 估计。[GG §3；GG-review §4]

### 5.2 谱对象及不能使用的加强

Ordered tensor Gaussian lift 的对称特征值是 \(2\lambda_i\lambda_j\)，原去对角无序 matrix 是 \(\tfrac12J^*\mathsf LJ\)，为真正的压缩。完整产品特征值或 eigenvectors 不能直接当成原 source-space 的谱；Ising 对角变量 \(\sigma_u^2-1=0\)，不可补上 Gaussian 的非零对角平方变量。[GG LF166–194；GG-review §3]

GG15–16 是带误差 buffer 的谱计数上比较。原 moving threshold \(\ell_a=a\zeta_a^2\) 要求额外速率，例如 \(\varepsilon_a=o(a^2\zeta_a^4)\) 才足以使 norm discrepancy 相对 threshold 小；即使有该速率，same-threshold sharp projector 还需要 gap。没有应力 coupling vector \(s_a\mu[T_a^0(H)E_e]\) 或其完整 source derivatives 的比较。[GG §4；GG-review §5]

六自旋、七条 NN 边、\(t=1/2\)、真实 unordered distinct pairs 的例子给出逐元正的 Kᴳ−K，却在 \(v=(1,-3,1)\) 上有 \(-400/5329\) 的负二次型。因此一般 Ising sign 加 RP 不蕴含 Loewner domination；不能把逐元正性用于任意 signed source coefficients。[GG §5；GG-review §6]

该例是有限自由非临界参数图，不证明原无限临界 Kᴳ−K 有负谱，也不否定模型特有的额外定理。本轮全文读到了正文/复核中的解析矩阵和 scope；没有打开、执行、复跑或增加该例的程序/枚举输出，其代码审阅声明仍只属于 peer 的那张既有审查。[GG LF329–392；GG-review LF204–269]

### 5.3 反向判据的额外输入与量词

GG21 另假定原状态逐点幂界及同一 \(b_a=ca^{3-\Delta}\)、\(\Delta\in(1/2,1)\)。只在这个 pure power 下 M0 已对全部充分小实网格成立时，旧 Bubble Theorem 4.1 才被引作该逐点界的来源；任意稀疏 sampled M0 不足以填补所有半径。[GG LF396–406；GG-review LF271–280]

把原非负四标签亏损 measure 平铺到 product cells，GG23 构造共同 L¹ Wick majorant，兼顾碰撞和 infinity tails。先固定 q>0，再选固定大 cube 与 coordinate-tie 宽度 η，排除的质量小于 q。剩余四源可被固定有限网格中的 coordinate plane 分成两侧各二源；真实 legal lattice plane 的位移保留，unordered coefficients 的两个 factor 2 和六种标签分配逐一计入。[GG LF408–524；GG-review §7–8]

由此，在同一 mesh set 上，one-probe \(\varepsilon_a\to0\) 等价于**每个固定 separated coordinate-reflection window**的 HS 差或 operator 差趋零。这个全部窗口类比六个给定 distant SCT caps 更广；只知道六 caps 不能用反向式。[GG LF526–542；GG-review LF342–350]

依旧 LY 的精确接口，这与固定 Schwartz mixed moments、finite-source entire functions 和指定共同 Hilbert realization 中、同原 covariance 的 Gaussian approximation 对应。它不先要求 covariance 收敛，也不证明 covariance 极限、同一 Gaussian law 的全网格唯一性或非零性。[GG LF544–551；GG-review LF352–360；本人旧 LY 全文]

若实际 \(\varepsilon_a\) 沿某序列有正下界，则固定有限窗口列表的最大 operator discrepancy 有正下界；某一个固定窗口仅保证在再取子序列上保持正值。当前稿没有证明初始 ε 正、任何 fixed-window discrepancy 正，也没有把“一个窗口在一子序列”提升为“同一窗口在所有小网格”。[GG LF553–566；GG-review LF362–364]

## 6. CS：有限 scalar 分类、近源 frame 删除与剩余应力

### 6.1 分类的真实边界

CS8 的每一个 spin-even local record 都必须在其指定中心 coset 上**单独**是 cubic scalar，label 在 48 个 signed permutations 下不变。允许 vertex 与 cube-center invariant cosets；方向 label 互换的 bond/face multiplet 不满足此假设。实际 tracefree rank-two tensor 的 midpoint/anchor shifts 都保留。[CS §2.1；CS-review §3.1]

对可能不唯一的有限表示，CS11–13 先在正确 relative-offset grids 上做 group average，再在共同 diagonal vertex grid 上作 trace projection，构成表示同一实际 spin function 的系数模板，逐 seed 的零阶和一阶 translation moments 都为零。不是宣称原给定系数唯一，或原模板本来就满足 cancellation。NN scalar energy 与其 neighbor average 的零张量例说明这一区别不可省略。[CS §2.2–2.3；CS-review §3.2–3.3]

后续 RG 改进依然需要固定支持、统一有界系数、完整 cap/collar 和完整 profile derivatives；IR、sampled M0/MMS、pointwise power 三种界分别保留。sampled 行仅在 \(a^5/b_a^2\to0\) 时趋零，group algebra 不证明该条件。[CS LF287–306；CS-review LF223–244]

原 \(\widetilde Q^0\) 的 translation coinvariant 非零，因此不能是此有限 scalar-record 类中的 exact local tensor。这个 quotient 仅识别整数平移、不识别 rotations，不是 OS quotient。非零类不证明非零 OS 极限、Ward amplitude 或某个 global contraction 非零。[CS §3；CS-review §4]

### 6.2 近 pair 删除的正对象

每个 cap 各在原 OS 空间中，用 \(B_e=b_a^2a^{-3}[\,\sigma_u\sigma_v-G(u,v)\,]_\theta\) 构成原 frame \(\mathsf F=JJ^*\)，其正谱与原 Gram \(J^*J\) 相同。删除 \(a\|u-v\|_\infty\le\delta\) 的列给正子算子 \(\mathsf E_\delta\)；没有删除任何自旋、Ising bond、耦合或 current history。[CS LF377–421；CS-review LF287–317]

已支付的是

\[
\|\mathsf E_\delta\|\le\operatorname{tr}\mathsf E_\delta
\le C(b_a^2a^{-6}g_{a,R})^2(\delta+a)^3.
\]

sampled M0/MMS 下可取 \(w_R=1\) 的统一 scaled frame budget；在另有 GT10 pure-power/pointwise premise 下可取 \(w_R=R^{-2\Delta}\)。IR 行单独不供给这里需要的统一 frame budget。小 weighted-frame trace 不意味其整个 span 的 orthogonal projection 小。[CS LF423–485、810–821；CS-review §5]

### 6.3 阈值、完整导数与 physical response

任意预定 h=aζ² 只有 CS22–24 的 h/2、h、2h buffered comparison。CS25 则把六个 cap 的 scaled spectrum 仅作为数值列表，选 [h,2h] 中最大空隙的中点，获得与六个空间同时分离的 gap。没有把这些空间的向量相加成为一个 OS 向量，也没有从 \(\mathsf E_\delta\succeq0\) 推导 gap。[CS §5–6；CS-review §6–7]

对所选 threshold，\(\delta_a=a^{11/12}\)、\(\zeta_a=(\log(2/a))^{-1/2}\) 给每个大固定 R 上

\[
|\mathcal N_{\rm full}^\gamma-\mathcal N_{\rm far}^\gamma|
\le C A_R R^{1/2}a^{1/4}\log^2(2/a).
\]

范数包含全部 \(|\alpha|\le4\) source derivatives，cap 在 insertion 内；mask、matrix、plane、source set 与 threshold 在 Y 微分前固定。原 raw stress 只在投影前使用 local OS bound，未把投影后 polynomial 当成新的 local Dirichlet 对象。[CS LF130–146、524–557、629–637；CS-review LF110–114、399–410]

因此两个 retained norm 的 mesh-first inner limsup 相等，包括两边为∞的情况。compact source family 版本要先选共同 envelope 和几何，并保持 \(\limsup_a\sup_{\mathcal K}\) 的顺序。对原预定 cutoff 端点没有证明同阈值等式。[CS LF645–671；CS-review LF483–505]

完整 signed 两场 source 的 finite unordered coefficient vector 先做 mask，再作原 Fourier reconstruction。近源项通过直接 Hilbert triangle bound 控制；没有把 coefficient restriction 冒称 OS contraction。四阶 source Sobolev、两种 recentering/stencil、六 caps 与所有完整 remainder 都在原式中保留。与 far-retained physical response 的差为

\[
Cw_RR^{1/2}A_R
\bigl[\zeta_a+a^{-1/2}(\delta_a+a)^3\bigr].
\]

near 项是 \(O(a^{9/4})\)，低谱项按 logarithm 消失；全程保持先 a 后 R，没有取 R(a)。这是删除近源列后仍对应同一 physical shell 的关键保证。[CS §7；CS-review §8]

CS33 所欠的是在 GT10 下，同一常数对所有大固定 R 给完整剩余 norm 至多 \(C_{f,g}|p|R^\kappa\)、\(\kappa<2\Delta\)，以及需要时的统一 source-family 版本。已有删除等式没有给出此上界。剩余 pair 距离仅大于趋零的 δ_a，不能称为已经支付固定宏观间距、所有 source degree 或 characteristic-source Ward。[CS LF770–837；CS-review LF596–612]

## 7. 对原路线判断可作和不可作的更新

| 新证据 | 已改变的可用接口 | 尚不能据此作的判断 |
| --- | --- | --- |
| MH13、MH15 | 外律 feedback 可以按实际 upper prefix 分解，并有独立于总查询数的 response budget | 不能据预算推出正宏观 mass；不能把任意空 prefix 下界直接求和 |
| MH20–28 | 短 K-path 只支付固定路径长度；两 fresh conditional mass 证书有有限真实加权时间和 | 不能免除 joint conditional geometry 和原 prefix 概率；不能替换成我方双 pair P |
| MH30–34 | 原 M0 的向下图上界与开边条件化图的区别有实际有限 NN 校准 | 不能以原 variance bound 逐样本控制全部 wired prefixes |
| GG13 | 同 sampled M0 下，一个 scalar 正探针控制整个真实 pair matrix 的 HS 差，无维数损失 | 不能从无速率 scalar convergence 推出 moving sharp projector 或 stress coupling 控制 |
| GG21–27 | 另加原 pure-power/pointwise bound 后，全部固定窗口差准确检测 surviving scalar deficit | 不能从该等价性产生正起始亏损；六 SCT caps 不足以应用反向式 |
| GG18–20 | 一般 ferromagnetic NN/RP 不供给 deficit matrix 的 Loewner 正序 | 不能声称已反驳原无限临界模型的额外结构 |
| CS8–16 | 固定 bounded scalar-record counterterms 的 cancellation 类得到实际代数分类，原 tensor 有类外分量 | 不能把 algebraic nonzero 当成物理 norm/Ward 正性，也不能涵盖 orientation multiplets 或 growing supports |
| CS19–32 | 近源 pair 列的删除及 selected-cutoff retained norm/physical response 误差已支付 | 不能把剩余 norm limsup 等式当作有限或小；不能省略 CS33 |

这份接收把能够引用的新接口定位到实际公式、原概率与前提，没有建议或形成新的本 unit 证明。后续是否采用某一条，应由具体已冻结候选自己的直接依赖读域与证明契约决定。

## 8. 本批之后仍需支付的原始输入

**归一化和 all-mesh 输入。** 固定 c、Δσ 的存在、适用全部实网格的原场二阶控制、必要的非零幅度与二点极限归一化仍未由本批得到。sampled M0、额外 pointwise power、任意非零 b_a 下固定网格恒等式各保持原条件性。MH normalized 亏损与 GG absolute 亏损之间的方差幅度问题不能省略。[PROBLEM；MH §6–7；GG §1、6；GG-review LF47]

**non-Gaussian 输入。** MH 要同一原 ν / upper-prefix 条件平均下的正宏观源质量或 response 比例；GG 要实际固定窗口的正 discrepancy，或先有正 ε 再用其反向定位。两者都没有建立这项初始正性。旧 LY 与新 GG 的 equivalence 是判据，未选择非 Gaussian 一边。[MH LF645–652；GG LF260–271、553–566；GG-review §9]

**signed stress 和 Ward 输入。** CS33/GT27 的剩余完整源导数范数尚未得到所需增长上界；共同有限非零 stress normalization、compact Ward、scalar trace/Weyl，以及更高 source degree 的原对象传送也没有由 scalar classification 或 near-pair deletion 得到。[CS LF770–837；GG LF318–325]

**同一极限的全部要求。** 原法则在 \(\mathcal S'\) 上的全实网格收敛及唯一性、每个 Schwartz mixed moment、scalar OS 完整条件与 clustering、离对角 smooth kernels、规范二点函数及全部 finite-admissible Möbius/SCT 协变性仍需在同一构造中合并完成。本批可以改善局部接口，不能把任何一个条件性半成品当成原题闭合。[PROBLEM LF9–16；三个主稿及完整复核的结尾]

## 9. 祖先、发布状态与接收边界

当前三件主稿含发布后的 status/provenance 增补；对应完整复核针对的数学冻结分别是：

| 当前来源 | peer 复核所指数学冻结 | 冻结 B / LF | peer 既有审查者 |
| --- | --- | --- | --- |
| MH | 1a9826ab4e4e3b6176db88bfb4d6853696000e15 | 36990 / 876 | /root/gram_response |
| GG | d906e8b786728b20bac4894ff3d1e52024768598 | 27763 / 618 | /root/critical_screen |
| CS | 059c585c7561ab3977224f53bf2d05675a130135 | 38339 / 887 | /root/variance_loss |

本轮完整读当前主稿及三件完整复核，已核当前文件身份。主稿“数学体未变、仅状态增加”的说法与其完整复核中的范围说明均已读到；本轮**没有另取三件旧数学冻结字节做独立 diff**，也未审 batch15 整个发布事务。表中是既有 peer 审查关系的记载，不是我新增或重计的审查票。[MH §11；GG LF8–14；CS §10；各 review §1]

新正文/复核依赖的 SP、HC、EX、DS、WM、GT、M、Bubble、RG、DO、AN、SK、SR 等祖先，其本轮实际读域是**在这六件来源中的引用和契约说明**，并非这些祖先的直接正文全部重读。只有账本明确列出的 HV/LY 两个主审对是我本人早先全文读取并在本轮重核身份的来源。三份 review 自己记载的 ancestor/primary 阅读不能登记为我的阅读。

同理，critical zero magnetization、MMS/IR 的外部来源以及 scalar Lee–Yang 的 classical 来源，仅按已发布链条与我本人已有读域定位。本轮没有重新读外部论文全文、重新证明那些深层输入或给其新 PASS。REPORT 的其他 peer 比较、18 changed files、313 tree 校验等是报告声明；本轮不因此声称直接读过 SR/FCC/AF 或完成该发布事务核验。

八次 whole-file connector 获取均成功。具名文件全部身份匹配；本轮没有未恢复截断、来源缺失或收到 helper 后运行的情况。自己编写的账本 metadata 脚本初次把 GitHub ref 对象直接与 commit 字符串比较，guard 停止且未写出账本；读出真实对象后确认 ref.object.sha 与 commit.sha 均为指定 a5744e7，再改正字段读取。失败脚本保存在 history/，这不是来源身份不匹配。使用的 Python 只做本地文本显示、JSON 元数据读取、字节/LF/CR 计数和摘要计算，均由本人临时编写并通过 uv run --no-project python 执行。没有数学程序、模拟、枚举、CAS、Git CLI、remote ref 更新、外部消息或其他 repo 文件改动。

**交接读域不可继承。** root 后续若只完整读本备忘录和账本，实际取得的是本接收者的结论与来源地图；不会因此自动变成亲自全文读过 MH、GG、CS、其 review 或祖先。需要作为新候选 operative 依赖时，应如实区分 direct text、复用自己的既有精确阅读与仅凭本 intake 定位。本阶段至此只完成已发布来源核对；未来候选形成仍由其他作者负责，本接收者保持未参与其形成的资格。
