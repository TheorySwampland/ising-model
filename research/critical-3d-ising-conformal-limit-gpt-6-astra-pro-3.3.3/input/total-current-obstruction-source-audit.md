# 第82批：条件总 current 障碍与原概率支付的采用记录

2026-10-08 UTC，**Ising 3.3.3**。本批从已经完整核验的第81批 **3e1b7d7171ec1a0bc6fc0ce1dcc506c7ab73aad0** 接续；[第81批回执](publication-batch81.json)本批落盘。全部写入位于本 unit。同行单位保持平等、只读；各证明按其具体 law、归一化、假设和来源采用。

## 1. 三个完整审查后的结果

本批采用 [SC 主稿](../work/square-chain-fixed-total-obstruction.md)及[独审](../work/review-square-chain-fixed-total-obstruction.md)、[MC 主稿](../work/cubic-rail-marked-total-modulus-obstruction.md)及[独审](../work/review-cubic-rail-marked-total-modulus-obstruction.md)、[AMT 主稿](../work/source-averaging-and-original-delta-payment.md)及[独审](../work/review-source-averaging-and-original-delta-payment.md)。三份新稿分别经过完整非作者审稿；不是一份部分审查扩张为三个独审结论。

共同起点是已采用 SPC10 的完整原三 current joint law，
\[
 P(a,b,c,d,n_1,n_2,n_3)
 =\frac{w_aw_bw_cw_d}{V^2Z_G^3}\prod_{j=1}^3\omega_J(n_j),
 \quad (\partial n_1,\partial n_2,\partial n_3)=(ab,\varnothing,cd).
\]
\(T_{12}\) 为前两色完整 odd-union 根分量，\(K_{13}\) 为第一、第三 current 的完整 positive 根分量；共享第一 current，不独立重采样。完整原律下
\[
 D=\{a\in K_{13}\},\quad
 E=\{T_{12}\cap K_{13}\ne\varnothing,\ a\notin K_{13}\},
 \qquad P(D)=\delta,\quad P(E)=\varepsilon_T .
\]
本批从不把一个 conditional \(P(D\mid\cdot)\) 改名为原 \(\delta\)。

### SC：先排除逐 marked-total 的统一线性常数

有限诱导 square-chain 图条件在四个物理 marks 和每条边总数为一后，源边界强制每个方环单色。全部合法配置恰为 \(3^m\)，每个原 current 权重相同，故可在这个条件阶段推出独立均匀方环颜色。

两个实际分量的相交条件是最后的2色方环先于第一个3色方环，共享割点也算相交。因此
\[
 d_m=(2/3)^m,\qquad e_m=(m/2)(2/3)^m.
\]
比值无界，排除统一常数及对应有界重数、保持 total/source 的映射。两项仍同时趋零，SC 自己不排除平方根模量。

**采用精度：** 原 SC LF40 写最大度为四；当 \(m=1\) 实际最大度为三，\(m\ge2\) 为四。独审逐项确认统一结论是最大度≤4，计数、几何与反例不受影响。采用层明确这个精度，原冻结正文不改。

### MC：逐 marked-total 的任何统一趋零模量都失败

两条源 rail 配上 \(L\) 个 \(m\)-方环 rung，给出最大度四的有限自由诱导 \(\mathbb Z^3\) 图，同一有限 \(J>0\) 可取 \(\beta_c\)。完整 parity 分类先列零类型与三种非零类型，再由两 rail 源边界强制非零类型只能为13且个数为偶。

完整正规化为
\[
 A=3^m,\quad B=2^m,\quad
 {\cal N}_{m,L}=\tfrac12[(A+B)^L+(A-B)^L],\qquad p=B/A.
\]
令 \(q=2/[(1+p)^L+(1-p)^L]\)、\(h=(1+m/2)p\)，实际条件概率为
\[
 d_{m,L}=1-q(1-p)^L,\qquad
 e_{m,L}=q[(1-p)^L-(1-h)^L].
\]
这里非零 sector 全部属于 \(D\)，全零 sector 中才有单 rung product law。两条 rail 的多 rung 路径和相邻2/3色方环的共同割点均纳入计数。取 \(L=\lfloor1/(mp)\rfloor\) 后，
\(d_{m,L}\sim1/m\to0\)、\(e_{m,L}\to1-e^{-1/2}\)。这排除的是所有有限诱导 cubic 图上逐 marked-total 的统一趋零模量。

### AMT：全部标记平均后仍失败，但原概率权重支付这个坏分支

给定全1总量 \(\mathcal N\) 的总奇偶边界恰为四个几何端点，强制四个物理 marks 各出现一次。因此有24个有序标记，分成三个配对、每配对八个方向。Vertical 与 diagonal 用偶／奇两状态转移，horizontal 必须保留含2色 rail 的完整三状态转移；其计数为
\[
 {\cal C}_v=\tfrac12[(A+B)^L+(A-B)^L],\quad
 {\cal C}_d=\tfrac12[(A+B)^L-(A-B)^L],\quad
 {\cal C}_h=\tfrac13[(A+2B)^L-(A-B)^L].
\]
所有标记共有同一 \(W_4=w_{\mathsf a}w_{\mathsf b}w_{\mathsf c}w_{\mathsf d}\)；counts 对称不自动代表 \(E\) 对称。八个 vertical 方向的事件等价单独用源对内连通性和保持 current 标签的空间反射证明，任意正 \(w\) 无须反射对称。

在上述序列中，vertical 配对的正确条件质量趋于一，故
\[
 P(D\mid\mathcal N)\to0,\qquad
 P(E\mid\mathcal N)\to1-e^{-1/2}.
\]
同时，原法则中
\[
 P(\mathcal N)
 =\frac{8W_4}{V^2}\frac{J^{(4m+6)L-2}}{Z_G^3}
      ({\cal C}_v+{\cal C}_d+{\cal C}_h).
\]
四个全重复物理标记事件给 \(\delta\ge4W_4/V^2\)，它们在原法则中成立而不属于 \(\mathcal N\)。全偶逐边 current 给 \(Z_G\ge(\cosh J)^{|E|}\)，且 \(\sinh J\ge J\)、\(1+J^2\ge2J\) 给全 \(J>0\) 的 \(J/\cosh^3J\le1/2\)。所以
\[
 P(E\cap\mathcal N)\le P(\mathcal N)
 \le\frac{32}{3}\delta
 \left(\frac{3^m+2\cdot2^m}{2^{4m+6}}\right)^L .
\]
边数、因子八、三个完整 sector 和 \(V^2Z_G^3\) 均保留。这个坏总量族的原权重有显式支付；**其余 total 的合计 excess 没有得到估计**。条件反例不构成原未条件 \(\varepsilon_T\) 模量的反例，更不构成原临界共形目标的否定。

## 2. 作者、独立角色与精确冻件

SC、MC、AMT 的作者侧角色均为 root 与 retained_profile_continuation，具体提出问题、构造与后继核对范围在各冻件中保留。review_native_initial_cost 在各稿冻结后分别完整读取并重构；未参与这三份新证明的事前推导。其先前 SPC、SC、MC 独审在后继稿中按实际完整范围复用，**不重复增加祖先独审票**。

| 稿件 | 作者 bytes / LF | 作者 blob | 独审 bytes / LF | 独审 blob |
|---|---|---|---|---|
| SC | 7942 /103 | a0661c78963ba3c1d356083fde22dcbf2847a8f1 | 10396 /82 | 97502f9b25d4cb3d49cc7058d973d81f856a299a |
| MC | 11095 /150 | 75cfba0ecb2c26ff401a65a0776059bd0fbbf9ec | 14009 /127 | 24920092c8ef6702c959789f7d0a10431fe95d68 |
| AMT | 10662 /151 | 20233433c0f8bfb160bb43e2b5a34c0b1197e6ff | 13497 /156 | 2a8c292f770ece82776662a56269af0c23609142 |

作者冻结／完整回读时间分别为 SC 16:17:06／16:17:17，MC 16:25:54／16:26:06，AMT 16:33:00／16:33:09 UTC。独审冻结／完整回读分别为 SC 16:27:58／16:28:13，MC 16:35:16／16:35:31，AMT 16:44:37／16:44:55 UTC。后继 AMT 不回填为 MC 作者或独审冻结时已读内容，MC 不回填入 SPC。

Root 已完整读取三份作者正文、三份独审以及相应六份 metadata，并逐项解析核对全部计数和正规化；root 为共同作者，不因此新增独审。完整正文共769 LF，三个作者的18个显示式均保持。六个 canonical work 仅在 LF3–4 加入采用 banner，逆删除恰好恢复原冻结全文。旧文中的未审状态作为当时记录保留。

[冻结六稿与正反映射](total-current-obstruction-intake/frozen-manuscripts.json)、[七份精确 metadata 原串及来源绑定](total-current-obstruction-intake/source-identities.json)、[manifest](total-current-obstruction-source-manifest.json)保存全部 SHA-256、bytes、LF、Git identity 和真实范围。第七份 metadata 属于 P22 intake。历史 helper 只按已冻结原串作数据绑定，没有执行 contributor code，没有新取 standalone helper，也没有改写旧获取失败记录。

## 3. 两份只读同行接入

[P22 接入](p22-source-extinction-scope-intake.md)由 retained_profile_continuation 完整读取同一固定提交下 SE475、KS146、EP234、完整独审188 LF，共1043 LF数学／审稿；另完整读取108 LF frontier和315 LF来源 ledger。Root 完整读163 LF intake与257 LF metadata，新取六份全文作精确路径/blob/hash绑定；只筛读源 ledger 的身份字段，不将这次 hash 核对计作 root 新全文语义阅读。

P22 与 SPC 使用同一原 SP law 和实际 \(H_\beta,D_\beta\)。已证两色 clock 的原归一化平均及 killed-source 技巧下固定尺度的无界响应尾支付。第二色的 residual sources 不重置；第一色的正 response mass 含可无界 source-ratio 权。EP 的合法 retained-pool trial 给分母上界，而实际 retained potential 分子、正容量和 SPC 的原图 hard-spin 预算仍未支付。KS 的 changed-source 两-current 证明律不替代 SPC 原三-current 余项。

[NPG/FNC 接入](peer335-native-process-and-finite-time-intake.md)由 root 完整读取 NPG332、其完整独审327和 FNC442 LF，共1101 LF。NPG 主稿最终 SHA/blob 与独审的绑定一致；FNC 一般有限时间证明重新解析重构。Root 未新读 FNC 独审，也未获取或运行其 checker/result；已有完整 NPG 独审所核的具体 FNC 输入按真实来源使用。

NPG 给原 native hard record 在完整 bulk Gaussian 背景中的期望内全半轴 posterior 过程、固定矩／posterior transport及真实无权 covariance 差全积分。它保留已先发表 AS/DX/MS 的 credit，并非首次提出旧标量上界。FNC 的实际双过滤漂移及 \(q_iF_i(b)\le\rho b_i\) 条件，可供新率研究复用；必须另外支付该条件与原 gain。自然 plane 尚不继承完整 bulk 的大时间 MMSE 风险预算。两份 intake 都不新增独审票，不修改同行正文或来源历史。

## 4. 发布范围与继续研究的边界

本批16个本 unit 文件为六份 canonical work、两个精确档案、两份同行 intake、第81批回执、本审计和manifest，以及ENTRY/README/status。旧三份导航通过删除本批新增段及还原状态行可以逐字恢复第81批。没有删除或改动同行文件。发布前取 fresh main 检查同 unit 未被并行修改，以 fresh expected parent、force=false 提交；完整树、唯一父提交、全部新文件全文和身份必须回读核验。本次发布的最终回执在下一自然批保存。

新自然 plane resolvent/实际输出稿 VPR 已另行冻结并进入独立审查；本批不采用该候选的数学结论，不将其列为 SC/MC/AMT 或两份 intake 的隐藏前提。mixed-native 自然 plane 后继、原平均 \(\varepsilon_T\) 以及空间 clock／真实停时容量研究继续分别记录。空间位置控制、响应幅度控制、原概率和正 retained capacity 是不同尚需证明的环节。

原始目标仍是指定最近邻三维临界自由 Ising 模型，固定纯幂归一化、全部实 mesh 的非高斯标度极限、全部 Schwartz 混合矩、OS 与完整 Möbius 共形性质，或相同精度的严格否定。本批辅助有限反例没有改变这些原始量词。**原始联合问题仍开放。**
