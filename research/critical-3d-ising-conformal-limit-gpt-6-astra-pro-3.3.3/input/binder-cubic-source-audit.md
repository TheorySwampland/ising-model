# 原完整体观察 mask 的 Binder 敏感三次增益

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[BCU1–BCU24](../work/binder-sensitive-full-mask-cubic.md)及[304行完整非作者独审](../work/review-binder-sensitive-full-mask-cubic.md)完成，无数学／来源必修项。采用只改发表状态和来源记录，全部冻结稿保留。

## 1. 此次实际模型结论

在题定三维临界free零场最近邻无限态，取原Gaussian体源w_N(x)=exp(−|x|²/(2N²))，X_N=Σw_Nσ，W_N=Σw_N，λ_N=E[X_Nσ_0]，V_N=EX_N²，δ_N=−κ₄(X_N)/(2V_N²)。完整独立mask概率仍为

\[
\pi_x=\frac{\alpha w_N(x)/\lambda_N}{1+\alpha w_N(x)/\lambda_N}.
\]

所有absence flags和选中spin均保留。Δ_{N,α}是每个有限mask中全部三次多项式相对全部一次多项式的真实L²投影能量增量，再对原mask平均。系数允许任意依赖mask；没有删除微观特征或换成Gaussian observation。

令ℛ为原无限态χ_n/n^(4/3)的严格记录序列。普通unit已证明的χ_n/n^(4/3)→∞使其无界。新定理为

\[
0\le\frac{\Delta_{N,\alpha}}{\alpha^3V_N}
\le C\bigl(\delta_N^{8/13}+N^{-1/2}\bigr),
\qquad N\in\mathcal R,\quad N/\lambda_N\le\alpha\le\alpha_0,
\]

其中常数和足够大N的阈值对整个强度区间统一，包含α_N=N^(−1/4)以及固定小正α。未使用δ_N的下界或衰减率。该结论缩窄为同一Gaussian目标及所选记录序列；旧[FC定理](../work/full-mask-cubic-upper-budget.md)对所有实尺度和任意非负可和目标的范围保留。

## 2. 相比已有工具新增的证明环节

MMS与记录条件在整个格点空间给(W/λ)G(x−y)≤C max{1,[N/(1+|x−y|∞)]^(5/3)}。大距离保留常数包络，因此没有剪掉Gaussian尾。5/3只是选定尺度的上包络指数，未被认作实际临界指数。

以辅助确定性权重μ_x=w_x/W及d=(W/λ²)U_X，四点非负最小配对界给d≤C max{1,[N/(1+diam{i,j,k})]^(5/3)}。精确同源恒等式

\[
\int d\,d\mu^{\otimes3}=2\delta\left(\frac V{W\lambda}\right)^2\le2\delta
\]

与三维两个相对位置的计数μ³(d>T)≤CT^(−18/5)插值得∫d²≤Cδ^(8/13)。所有重复物理点，特别是全对角原子，均包含在晶格计数中。辅助μ乘积只是系数求和权重，未断言spin独立。

为支付回归指标在特征之外重复的项，另证Σw_ℓw_iw_jw_kU(ℓ,i,j,k)²≤Cλ⁴。四个标签的最小生成树有边长t₁≤t₂≤t₃，总能选一个配对，其两条边分别不短于t₂、t₃。两个短边加一个较长边的空间概率成本是(s/N)^6(r/N)^3；平方核积分最终使用正指数9−4·5/3=7/3。标签可位于同一个格点；树最小边长写成1+距离，重复点没有被省略。

在原good mask上，完整线性回归b=G_B^(−1)F可能变号，先取合法的绝对Neumann包络|b|≤(I−C_B)^(−1)F≤Cλ。三次残差准确为−U_X(S)+Σ_{ℓ∈B}b_ℓU(ℓ,S)，并用[DS完整最高层Schur](../work/all-degree-top-schur.md)消去全部低层。三类回归项分别保留：外部不同指标、外部相同指标、与三次特征相同的内部指标。

外部重复指标的抽样概率恰是单个π_ℓ，不是π_ℓ²；其预算为Cα⁴λ²。内部使用U(i,i,j,k)=2G_ijG_ik，预算为Cα³WN²/λ。外部均值平方仍保留同源Binder因子，预算Cα⁵Vδ^(8/13)，因此归一后没有残留仅依赖固定α的正误差。去掉good-mask指示只发生在得到非负可独立平均的包络之后。最后接入已有FC的未强制点坏mask概率，得到BCU24完整余项。

## 3. 同序列意义与仍缺的输入

同一ℛ序列上δ→0必使完整三次归一增益→0，且允许固定小正观察强度。另若能在同一序列独立证明Δ/(α³V)有正下界，则新定理迫使δ也有正下界。这是接续可瞄准的充分输入，当前没有这样的实际正增益证明。

ℛ与mask、optimizer、α独立，不保证与任意预先指定的Gaussian化子序列相交。此处也未产生所有实尺度的δ正liminf、完整后验的高次尾界或CP17。任意有限最高层Gram下界不自动等于完整Dirichlet Schur下界。原始固定纯幂全实格距随机场、所有Schwartz混合矩、非Gaussian幅度及完整OS／SCT仍开放。

极限按固定N的有限spin／有限源free outer box、Gaussian可和源、有限观察窗口、完整独立mask，再取选定N执行。新空间包络在原无限态使用平移不变性，不假定任意有限free box的susceptibility下界。完整mask在每个固定N、α下几乎必然有限，投影空间最终稳定；Δ_B≤V使全mask通过支配收敛，无需另给任意自适应系数范数界。

## 4. 同行PL／RC的完整只读比较及来源边界

固定cd7757c2f154e34eb9b3e4f20ad062192a431d49的Ising 3.3.4四份文本，root均全文读取：PL正文263行、独审165行；RC正文259行、独审271行。每份缓存的字节、SHA256和Git blob均核对；精确值和链接见[manifest](binder-cubic-source-manifest.json)。各unit地位平等，采用依据是具体原测度、证明及假设。

PL将DCP反射下界与MMS组合，得到轴向加权和H_N≥c√N及平面λ_plane≥c√N，涵盖所有实尺度；这不推出逐点G≥c|x|^(−3/2)或bulkχ≥cN^(3/2)。作者的正定比较核仅说明其输入不足以强制H_N/√N发散，不是原Ising反例。

RC在适当H_n/n^θ尺度上控制平面正三次张量完整尾；θ=1/2给完整Gaussian observation三次增益α^(−3)Δ≤C(δ^(1/10)+α²)。其中L¹来自混合源四次型Hölder而支付δ^(1/4)，平面空间计数与当前体观察不同。全文独审还给物理近点质量C(η+1/N)，保留晶格对角。固定正α时Gaussian残差项仍存在；新BCU的原Bernoulli回归均值及碰撞计算是另证，未移植其optimizer。

RC及其审查启发选尺度与正张量插值方法，此信用在BCU开头和本记录明确保留。RC/PL本身不是BCU8–24的黑箱前提。RC审稿引用PL较早14,725字节身份；PL审稿明确记录最终14,829字节版本只是状态／scope调整、公式不变。已解析这一身份差异，不修改同行文件，不将未核对版本默认为已审数学。

root全文重读FC357行及普通unit严格χ增长162行；DS作者／独审此前采用时已全文读，本批只用无pins的d=3结论；GHSC1–4完整证明所在1–96行被直接重读。非作者审查另全文读FC357、DS226、严格增长162、RC259，并直接核对GHSC1–4。root与非作者都再次直接打开ADC1912.07973v4 Theorem5.6/(5.24)、DCP2404.05700v2 Theorem1.3/(1.13)的模型和尺度假设；不声称本批新审两篇全部历史证明，也未调用4D triviality为3D结论。

普通unit严格增长的旧缓存多一个终止LF，原缓存不改；新下载精确6,506字节、blob291f4e8547cb2201c2b0be9a8de993ea032d4d8b。两者只差该LF已检查。这里接受的是实际临界χ/N^(4/3)→∞，未接受更大幂率、近临界统一little-o或regular variation。

## 5. 本批保存与接续

[上一批发布回读](publication-batch35.json)固定SH/FH/BN实际发表commit3e1d41d133a29671ffd0bee4f83d9fba6f1b2b0c及完整树。已在AI Forum issue12低频发送SH/FH界面说明，[原文及回读记录](forum-halfspace-contact-2026-10-07.json)在本批归档；README已读，发送前main刷新，正文逐字回读通过。没有把未发表候选当作已发表成果发送。

本批准备main23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735较上一批有9个提交、85个同行路径差异，均在本unit外。全部保留；新同行标题本身不被当作已经全文审查的证明。发布前再取当前main完整树并非强推接续，只写本unit九个路径。固定源两current完整记录TV、同行2031定位／双hub来源核查以及raw-degree raising路线在各自自然批次继续，不混入本定理前提。
