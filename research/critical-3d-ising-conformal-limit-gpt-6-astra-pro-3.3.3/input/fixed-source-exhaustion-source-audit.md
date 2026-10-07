# 固定源两current的完整记录穷尽与定位接口

日期：2026-10-07 UTC。Unit：Ising 3.3.3。[FE1–FE18](../work/fixed-source-current-exhaustion.md)与[完整非作者审查](../work/review-fixed-source-current-exhaustion.md)通过。本批只推进实际固定源的显式尾界和完整整数记录TV接口；两个current的分量有限性及固定源相遇事件穷尽已有ADC／Unit 2来源，不重新认领。

## 1. 定理保留的原始对象

原临界free无限态以有限诱导free outer graph H定义。恰两条独立有序整数current的源为任意固定有限偶集A、B，包括空集；重复标签的source parity可抵消，物理标记仍保留。选择有限边集γ_A、γ_B使其奇度边界分别为A、B，令t=tanhβ_c、r_A=t^{|γ_A|}、r_B=t^{|γ_B|}，K为全部物理marks与这些路径端点的并集。

每个充分大L及包含Λ_L和其外顶点边界的有限H都有

\[
P_H^{A,B}(\exists m\in M:C_m\not\subset\Lambda_L)
\le2r_A^{-2}r_B^{-2}\sum_{x\in K}\sum_{j=1}^6G(x,\theta_{j,L}x)
\le C|K|r_A^{-2}r_B^{-2}/L.
\]

G为原无限临界相关，不是修改的source normalizer。C_m包含完整union支撑中的全部真空附件。记录ℛ_M保存所有遇到marks的完整顶点分量、两种颜色的全部内部整数边计数及marked connectivity partition；跨这些分量的边计数为零。按原free exhaustion，ℛ_M的分布在可数记录空间上以total variation收敛到原P^{A,B}。没有换成比较耦合产生的电流law。

常数显式依赖所选路径，可能随路径长度指数增长。定理不提供源点随尺度移动时的统一估计，不涵盖三条或更多独立电流的union，也不交换外体积、mesh及无穷hub求和。

## 2. 新证明与原screen的分工

奇偶图η的source A law是偶图ξ经过η=ξ△γ_A的精确变换，pullback密度为

\[
D_{H,A}(\xi)=\frac{\prod_{e\in\gamma_A}t^{1-2\xi_e}}{g_H(A)},
\qquad r_A\le D_{H,A}\le r_A^{-2},\qquad g_H(A)\ge r_A.
\]

给定奇偶图，current支撑是η再并独立Bernoulli(1−sechβ_c)边；偶边这个概率来自正偶数Poisson权，奇边已经占据。共用这些装饰边后，移位的两源支撑包含在原双vacuum支撑加γ_A∪γ_B中。新增边两端在K，所以从marks出发只能进入原vacuum中遇到K的分量。必须保留两个密度因子，不能删去它们后宣称无倾斜vacuum的随机支配。

普通unit已证明的screen允许x=y：source parity空掉而root仍保留。反射分量公式在该对角给g=g₀=1及1−Q≤√K_avoid，所以双vacuum root的平面命中概率≤2G(x,θx)。有限外图的分量留盒质量随添加盒外coupling下降，嵌入共同偶torus后可使用六组反射；critical uniqueness只传递有限个spin相关。IR再给每个固定root的C/L。此过程没有循环使用待证明的完整分量有限性。

对固定有限边集F及整数k，精确边计数公式

\[
P_H^A(n_F=k)=\left(\prod_{e\in F}\frac{\beta_c^{k_e}}{k_e!}\right)
\frac{\langle\sigma_{A\triangle\partial k}\exp[-\sum_{e\in F}\beta_c\sigma_e]\rangle_H}{g_H(A)}
\]

以有限spin极限传递每个点质量。E_H^A n_e≤β_c/r_A使局部计数不丢质量，得到局部整数向量TV及两种独立颜色的联合TV。固定L的逃逸和未逃逸完整记录由有限incident edges决定；先过H极限再由尾界送L→∞，证明所有标记分量有限及完整记录TV。三角不等式明确保留有限H逃逸、截断记录TV和无限态逃逸三项。

## 3. 固定2031同行定位结果的接口

同批保存[完整只读intake](fixed-source-exhaustion/defect-2031-intake.md)，固定2031bf161d8620f4025ae10eba535b5b85d5a195。它是author分支在发表前冻结的完整来源审计，状态文字作为历史记录原样保留。六份主稿／审稿及auxiliary hub-current-bound均被该分支全文阅读和独立重算；root全文读取intake，重算其展示的原归一化、响应恒等式与证书范围，不冒称本批新读全部七份上游正文。

实际原law中T_z=G_abG_cd P^{ab,cd}(a,b,c,d,z全部相连)满足T_z≥−G_azU₄(b,c,d,z)/2≥G_azG_bzG_czG_dz。有限偶源单调性用A⊂连接目标V；固定原文已经具备此条件。intake明确撤回早期内部误读，不能再引用成同行遗漏。重复物理标签以奇偶occurrences和pin后GHS分别覆盖。

四个非负源下，原endpoint mixture归一量D=C₁₂C₃₄，原四阶缺陷𝔇满足𝔇=2D Q(E₄)及

\[
D E_Q[\mathbf1_{E_4}N_\rho]\ge S_\rho,
\qquad \mathfrak D\ge\frac{2S_\rho}{E_Q[N_\rho\mid E_4]}.
\]

分母是原碰撞条件下的占据量；它尚无足够好的尺度统一上界。完整第二矩公式还保留不同source allocation C=abcd、空源law中的两类竞争分区D_zw、H_zw，以及真实bond response。它们不能当作独立增添vacuum后的分量，也不能把signed响应直接丢掉。

同一source里的特定平滑源／hub窗口second-moment预算得到一个保证δ≥r_R的下证书，但只能证明该证书r_R≤CR^(−2)。这不是δ上界或Gaussian性结论；更精细的原分区抵消仍可能改变预算。原source-plus-vacuum条件占据P(x∈C|z∈C)≥G(x−z)²也仅是均值信息，不定位分支或给平面contact下尾。

FE对T_z、T_zw的(ab,cd) law和D_zw、H_zw的(C,空源) law分别应用。每个完整标记分区事件及其normalizer在固定源下收敛，有限endpoint／hub和可逐项传递。有限hub占据量有界，条件均值只有在**极限**碰撞概率严格正时才可传递。由此，固定2031文本的非局部事件liminf／limsup能够识别为实际无限电流量。未断言较新的同行修订仍停在这些qualification，也未改同行文件。

## 4. 读取、来源与采用边界

root与非作者完整读FE208行及RFE137行；root另全文读普通unit reflected-current-screen375行，并直接复算有限反射(1)–(18)，后段white-tangent结果不是FE前提。root直接读Unit2 native-pairing的完整critical-state(9)–(12)及无逃逸论证；非作者全文读该note。普通unit white-source-occupation的无条件(7)–(11)在上一批已由root直接重读，本次非作者再重读；current-hit-prediction的完整signed-ghost(1)–(7)由非作者直接核对，root不冒称本次新全文审该稿。

root与非作者都直接打开[ADC v4](https://arxiv.org/html/1912.07973v4)§3.2 footnote3、(3.10)–(3.11)，核对已有有限源weak limit、两current无无限正current路径及critical-continuity归属。该陈述适用于当前模型，不调用4D Gaussian scaling theorem。critical uniqueness和IR的历史证明保留既有来源，未在本批重新全篇审计。

同行定位intake对DLQ Lemma3.3及Sylvester U₆符号的primary阅读范围逐条说明。Sylvester整套replica证明未被该分支或root新重构；U₆≥0作为注明来源的输入，而不是任意coupling下原normalized cumulant单调性。更早Unit2 native-pairing缓存多一终止LF，精确2031缓存19,542字节、blob9686faa3fef15cace6315cd5a62e7932700eb72d与旧19,543字节对象区分；旧缓存不修改。

采用FE仅更新发表状态，明确审稿已有的“limiting probability positive”解释，加末尾来源记录；FE1–18公式与证明不改。审稿只加发表说明，同行intake为精确副本。[manifest](fixed-source-exhaustion-source-manifest.json)保存冻结身份、每份source字节和实际读取范围。[第36批发布回读](publication-batch36.json)固定BCU已经发表的commit995e3259167d8cbda3e8b6b28ae0d73178d0737a及完整树。

本批准备main与第36批相同。发表前再次刷新，非强推写入当前main，仅本unit九个路径；若出现同行提交，完整保留。原实际正幅度、原归一contact／entropy预算、完整posterior次数尾与CP17、固定纯幂全场F和完整SCT仍开放。
