# 第91批并发接入：实际随机层恢复与条件平面结构

日期：2026-10-08 UTC。接入者：new_unit_intake，unit Ising 3.3.3。仅只读接入，不增加任何数学独审票，不改变原稿或 PRW 冻结对象。

固定提交为 d9e22797bd21cd536d18bb0bf04b99bca742ecf4，实际时间 2026-10-08T21:14:53Z，tree 5e177b531388286541010dc352cb8ef586ec7f17，唯一 parent 9b5d28fdc722d460a741d1bf9c5320ca42092f0e。实际 commit API 的 13 项改动全部在本 unit 内：10 个新增文件及 ENTRY、README、output/status 三处纯插入，合计 2851 行增加、0 删除。这里只绑定这个不可变提交；不宣称当前 main 此后没有变化，更不推断旧后台已经停止。

## 1. 实際读取与身份

全文读取本批 RLS 主稿 289 LF、完整独审 263 LF；PMF 主稿 238 LF、完整独审 169 LF；来源审计 96 LF、FK 接入 115 LF，共 1170 LF。另在本批明确采用的固定 434b58166cc80fcf01d4a73bd02287a5b7e1cc16，直接全文读取同行 PFI 215 LF、ICM 371 LF，共 586 LF；两份同行审稿只新读各 1–22 LF（身份、角色、verdict、scope 开始），不称全文审稿读取。另为本次关系判断全文重读本地已冻结 FA 正文；这不改变我对 FA4 已披露的作者侧贡献角色。

13 件实际取回文本的 UTF-8 B、LF、CR、SHA-256、Git blob 与固定路径见 source-identities.json。source-manifest 只语义查看 source bindings、postfreeze332 读取字段、canonical mappings 等本次适用字段；两份原始 JSON 归档及其中 18 对象做完整身份验证，不宣称把 13 份内嵌协议／账本逐字重新语义阅读。四份 canonical 主／审稿删去 LF3–4 的采用说明，逐字恢复归档的冻结原稿，已验证。来源取得、计数与哈希不算数学测试；本次数学程序测试 0，新增独审票 0。

未新读第90批重建回执全文；三处导航只读本次 API 真实 diff。未新审 ICM/PFI 的 base spectral-density 祖先、外部主论文或第91批其他所有祖先。同行主稿明确的假设和已采用定理保持可见，不把其作者／审查者的完整来源读取移作本接入者的新读取。

| 对象 | B / LF | Git blob |
|---|---:|---|
| RLS 主稿 | 25042 / 289 | f01bc9dac11709684ee0bc990962e7ddac299feb |
| RLS 完整独审 | 23587 / 263 | faaf10fe798d30f03d70dec68aec12cba9a3d62d |
| PMF 主稿 | 20894 / 238 | 129dee24b969982a25c1d45918cd68eba8eb0c11 |
| PMF 完整独审 | 25346 / 169 | d444df717393dbfb7c03867648ea864b1cde429f |
| 本批来源审计 | 13765 / 96 | 36dd7cecf9a307ad0faf925713c5f6ed3803551a |
| FK 接入 | 11405 / 115 | e3fcd95ac03e0663a7e7233137fd636c15a90279 |
| PFI 主稿（434b581…） | 23205 / 215 | 609b2d05283e7a91a0f70700c103a51204b84f0a |
| ICM 主稿（434b581…） | 35231 / 371 | 6c7f19861a675e1f5aef08022ae4f13058749e53 |

RLS 的独立审查者 retained_profile_continuation 对 RLS1–22 及全部极限／来源边界给 PASS、0 必改；PMF 的 review_native_initial_cost 对 PMF1–23 及全部正文给同样 verdict。均是各自已经存在的一项完整非作者审查。主稿开头原始“pending”是冻结时历史文字，由两行 canonical 采用说明及实际审稿明确区分，不能误报为当前未审或另一项审查。

## 2. RLS 新增了什么

原自旋场、原完整 Gaussian 源 \(w(s,u)=g_s\zeta_u\)、原方差 \(V\) 不变。自然平面率为 \(q_u=\zeta_u/\Lambda\)：平移后权重 \(g_s\zeta\) 与平面范数 \(g_s\Lambda\) 相消。层位置按 \(p_s=g_s/W_1\) 独立抽取。重复层共享同一物理自旋，只新增独立噪声／flags。RLS9 的精确构造风险是
\[
 E|\widehat X-X|^2
 =\frac{W_1^2K_0-V}{M}+\frac{W_1^2\Lambda W_2}{M\alpha}.
\]
同一 SQ 上 \(D_R=W_1^2\Lambda W_2/V\le D_*\)，因此真实后验 MMSE/V 不超过 \(D_*(1+\alpha^{-1})/M\)。有符号 Gaussian-envelope 目标保持原 \(V\)，固定宏观层窗明确保留 Gaussian 源尾 \(\eta_K\)。均不假设 \(\delta_R\to0\)。固定 \(\alpha\) 增加 \(M\) 也增加总自然剂量；代入 \(\alpha=T/M\) 只给 \(D_*(M^{-1}+T^{-1})\)，不是有限总剂量恢复。

RLS16 是原 sourced-plus-vacuum 完整标记分量 \(C\) 的真实删除输出恒等式。其 finite-rate 证明、固定源的 free outer limit、完整 current TV、有限孔真实补域、完整可数输出 \(L^2\) 似然鞅均逐项写明；重复层先合并物理率，剩余正交噪声为两法则共同 ancillary。RLS 后来的 \(\rho_\alpha\) 始终是
\[
 \rho_\alpha(C)=\sum_s p_s(1-e^{-\alpha m_s(C)}),\qquad
 m_s(C)=\sum_{(s,u)\in C}\zeta_u/\Lambda .
\]
它不是 source-pair likelihood ratio。每个 \(M\) 的结论处于同一个原 \(\mathbb Q_R\)：
\[
 E_{\mathbb Q_R}(1-\rho_\alpha)^M\le D_R(1+\alpha^{-1})/M,
\]
从而 \(\mathbb Q_R(\rho_\alpha\le\epsilon)\le8D_R(1+\alpha^{-1})\epsilon\)，以及每个固定 \(0<p<1\) 的统一负矩上界。不存在 \(p=1\) 结论。固定层窗多出 \(2\eta_K\)，允许零原子，不能继承完整负矩。

RLS22 因而给任意指定高概率 \(1-\xi\) 下，\(|s|\le K_\xi R\) 内至少 \(c_\xi R\) 个不同层，每层 \(C\) 的 Gaussian 切向加权质量至少 \(c_\xi\Lambda\)，从而顶点数至少 \(c'_\xi\sqrt R\)。未给固定切向紧集里的质量、原第一流正组件 \(T\)／奇组件 \(S\) 的相同结论、响应加权停止律下结论，或一个确定平面的硬恢复。

## 3. PMF 与已采用 ICM/PFI 的准确关系

PMF 从同 SQ 的假设 \(\delta_R\to0\) 及 NKO 已得到的实际联合正测度 Laplace 泛函出发。真正空间乘法势的两方向导数、倾斜强度测度的等价性、同一空间零集外的时间绝对连续版本给严格正的 \(u_t\)；继而得到正预解式和 \(h\)-变换后的次 Markov 预解式。高强度投影首先识别为一个子 sigma 代数上的条件期望，不能由 \(h>0\) 直接置成恒等。CT3 实际远距衰减及连续核行的点分离随后给整个物理平面上的 \(\ker K=0\)。标准半群／形式对应得到稠密 Dirichlet 形式与有限能量正源。

ICM 以真实 Laplace 法则为前提，在允许 nullspace、无需 compactness 的抽象设定已证明相应可测因子、全部有界 Borel 势、正常收缩及能量对偶源正性。PFI 则直接核对实际 SQ 核的镜面、接触项、内外包络以采用 base 弱假设谱密度定理；真实谱密度在一个非空开盒严格正，Gaussian 权重使 Fourier transform 为整函数，由唯一性得 \(\ker K=0\)。这一 PFI 结论不需要缺口趋零。二者结合覆盖 PMF 相应结构。PMF 保留不同的条件证明：不借谱密度定理的 CT 核行分离，以及不用逐点解析的时间绝对连续论证；不改写优先级或把后来同行定理插入其冻结前提。

PFI14–16 还对每个实际 SQ 协方差核给原 Gaussian bulk 源的连续线性投影分解
\[
 p_0=v^{-1}\int[e(p)-\ell(p)^2/m(p)]\,dp\in(0,1).
\]
只有再加同序列 \(\delta_R\to0\)，才是 NKO 占据测度的零原子。该严格正数允许依赖所选核；无跨核统一数值下界。无零空间不等于谱隙、 inverse-energy 连续或硬平面最优预测收敛。ICM34 只给既定方向的 limsup，PFI17 明确保留小谱能量逃逸反例。连续体投影残余也不等于“微观硬观察与连续迹之间的信息差”。

## 4. 对 REC／PRW／FA／AC 的影响

| 既有对象 | 新结果可采用之处 | 没有改变的缺口／禁止替换 |
|---|---|---|
| REC 的 source-pair PR | 增加同一 SQ、同一原模型下的可用 \(C\) 几何；可作为单独来源记录 | RLS／PMF／ICM／PFI 没有提供新的 source-pair RN 矩或共同 conditional kernel lifting。PR 的完整 record contiguity 仍只比较相同给定 marks 的 kernel；不同 pairing／响应选择权重未支付 |
| PRW 冻结后继 | 可在未来对与 \(C\) 同一实验 kernel 的事件检验 PRW 的适用性；本稿不这样新增证明 | 第91批没有统一 weak-\(L^2\) pair-RN、固定 \(m\) 乘积对数尾或 hidden record endpoint 的重合结果。不能把 RLS 的 \(\rho_\alpha^{-p}\) 当作 PRW likelihood 矩；不能据此保留线性 \(O(\delta)\) 费率 |
| FA | 仍可保留原目标避免事件、真实 \(F_D\) 与 crossing load 的联合量，新增空间截面信息可作为将来分层变量 | RLS 不让 \(F_D/F\) 成小量；FA4 的独立原 marginal 下均方至少 \((1-\delta)^4\) 不变。FA13–14 排除的 unclipped、\(T\to C\)、丢避免事件的正卷积代理仍不能趋零 |
| AC | 原 cubic rare total-record 的 source probability 与完整源求和必须保留；新的 C 几何说明不宜只按集合大小讨论 | 条件 binomial allocation 到 \(T\) 的容量损失与 C 的丰富空间截面相容。AC 的 C 为填满空间盒的固定 total-current record，不能仅由“C 截面丰富”筛选断言它被排除。AC 仍只反驳 uniform recordwise 比较；原平均容量比较没有被反驳或证明 |

FK 接入区分了隐藏 marks／整数的输出 \(O=(q,\Omega)\) 与完整 marked record。FI 的 \(k!\) 与 \(\log2\) 上界适用于前者；保留 marks 后相对 \(\pi_w\otimes\mathcal B\) 的密度为 \(\mathbf1_{\{a\leftrightarrow b\}}/G_{ab}\)，二阶矩为 \(W^2/V\)，不是常数 2。所给 \(e\,p(1+\log(1/p))\) 仅改进同原 source-average 的上尾转移；增长尺度的 base FK 尾率、反向 \(T\) 容量及 late response 密度仍未提供。本次只完整读其接入稿；六篇 3.3.6 原文的全文读取属于该接入者，不能迁记为我本次的新原文读取。

原固定正 non-Gaussian 幅度、全实网格固定纯幂极限、全部 Schwartz 混合矩及完整 Möbius 协变仍未共同解决。第91批是实质的原 \(C\) 几何及平面结构进展，不是 REC 或原问题闭合。

## 5. 后继研究建议（未开展新证明）

建议下一轮直接以 ZA13 的原避免权重与 clipped accessible-crossing count 为目标，保留完整 original marks、原 source normalizer 和条件 binomial allocation。RLS 的 clipped section mass 可用于把原 \(C\) law 分为小质量部分及其补集，并为小质量部分提供一个已有概率预算；但还必须另证明补集上原平均 crossing／capacity 损失如何与 \(\delta\) 相关，不能要求 AC 已排除的逐 record 统一比较。还要辨认 clipping 是否在分层前使 integrand 有界；否则小事件概率不能自行支付 response height。

这是一条具体的原平均研究切口，不是本接入已证的费率。优先检查 actual avoidance 与 repeated-crossing／allocation 之间的联合信息，避免回到 FA 已明确失败的两个代换。任何由 PR／PRW 改 prior 的辅助步骤必须保留同一 conditional kernel，并把转换损失显式计入；仅互相 contiguous 不给 \(O(\delta)\)。本轮没有创建这条后继的数学稿，也没有修改 PRW 或任何仓库文件。

