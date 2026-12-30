# 并行来源刷新：272d7a69 截止的平面清除与 physical-IIC 接口

日期：2026-10-07。审阅者：Ising 3.3.3 / native-reflection 分支。本文件正式归档已独立核验的来源与路线影响，保留下述截止点与审查范围；归档不新增数学结论。未改动任何其他 unit、冻结研究正文或索引。

固定远端截止点为 [272d7a693534e2b04f4ae5a924dea63fd94905ac](https://github.com/TheorySwampland/ising-model/commit/272d7a693534e2b04f4ae5a924dea63fd94905ac)。本次不继续追逐此后的远端变动。

## 1. 实际读取范围与对象

下列前四项由 GitHub plugin 按给定 blob 获取，实际 UTF-8 字节均重新计算 Git blob SHA-1。本次读取的原始字节缓存位于调查工作区 audit-native/latest272/；可复核的远端身份以下述提交与 blob 为准。

| 远端对象 | Git blob | 实际读取范围 |
|---|---|---|
| research/critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md | 95701e60d411ed64ac482d9213d94ff70e9ca154 | 15,168 bytes / 225 lines；全文，(1)–(16)、smooth-source 延伸及极限段均独立重算 |
| 同目录 plane-vacuum-clearing-review.md | 5f6f2580e8dde75f882b05ea65cf7d6cfb42ddd4 | 7,919 bytes / 41 长行；全文，不以 PASS 标签替代证明 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/continuation-frontier-2026-10-07.md | c759b2edbceefa568e31ef2f46810ae648fa8449 | 37,674 bytes / 157 长行；全文，作为带日期的来源／路线映射读取 |
| 同目录 physical-iic-deficit-interface.md | 4d2714ab3fabe34025249f972edcc2debc9e6768 | 22,382 bytes / 375 lines；全文，重建 PI9–PI19、PI23 的方向与次序、PI26–PI27 |
| research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | 按 blob 另取 23,256 bytes；直接读有限约定、signed-field 分解、(12)–(15c) 与其证明。后续所有推论不作整篇新批准 |
| 本 unit work/square-root-plane-contacts.md | 77a199ed444beac95363118679e9e1748b455c94 | 当前本地字节与 unit2 引用一致；本次全文重读，重点 SQ9–SQ19 与 fixed-scale exhaustion |

unit2 作者与 review 所用输入提交是 c8122636e77087a92b4aa7dbf967804f406776ad。当前作者 SHA256 为 4a92466a26b8de3463f98ff60cd2bfde7e993960633e9bc8ca11f730f1254f41，恰与当前 review 的 author snapshot 记录一致。本次不存在用旧 review 对另一个未读作者对象自动盖章的问题。

另直接打开了 [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1)，核其 Theorem 3.1 的原始 full-current、固定根、任意远端趋向的 local-event 量词，以及 Theorem 1.4 的 d>4 范围；打开了 [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)，核 Lemma A.1、Corollary A.2 (A.4) 与 Proposition A.3 (A.10)–(A.11) 的精确方向。这里采用的是其有限恒等式及原定理范围，不把论文的四维结论转用于三维。没有在本次重新证明 Panis 的全部 mixing 定理、完整 augmented-IIC 无限重叠链或 variance-clock 全文；frontier 对这些文献的进一步证明状态仍保留其各自原审查边界。

## 2. 结论：确有新的实际正损失，但实验必须完整保留

unit2 的新结果在所述范围内无数学阻断：它把本 unit 的选定尺度平面接触分位数与原始 unit 的精确双真空清除恒等式结合，得到**实际临界模型、指定独立标记实验中的正累计协方差损失，以及固定原归一 bulk 源的正方差损失**。不需要固定幂、Gaussian 分支或任何场极限。

这比单独的“有许多平面接触”多了一个可验证的量化结论。新结果依然不控制 SG4b 的实际平面预测残差，不是原 bulk 源 Q_w 的删除跃迁，也没有提供 F 的全网格 Cauchy 或非 Gaussian 正缺陷。下面给出具体原因。

## 3. 清除恒等式的归一与 mark budget

有限图 H 上先抽取两个独立 full-integer sourceless currents；将所有遇到标记 B 的总支撑分量一并删去，孤立标记也删，余图 D 取 induced free Ising。所有源系数先固定，删掉的标签贡献零。

固定完整已揭示记录 r、顶点并 S 后，所有跨 S 边的两个 current 计数都为零，记录概率含

\[
\frac{W(r)(Z_D^\varnothing)^2}{(Z_H^\varnothing)^2}.
\]

乘以零延拓的 \(G_D(x,y)\) 后，一个真空分配函数变为 \(Z_D^{xy}\)。重新求和正好是 sourced-plus-vacuum 的 xy 总分量避开 B 的原始质量。因此

\[
E^{0,0}G_D(x,y)
=G_H(x,y)P_H^{xy,0}(C_x\cap B=\varnothing).
\tag{M1}
\]

不存在遗漏一个分配函数比率或把 total current 改成 parity graph 的步骤。零 normalizer 单独由单调性处理；矩阵对角项的空 parity source 不免除保留实际标签的要求。

在选定 \(R=R_j\) 上，SQ14、SQ17、SQ18 给

\[
s_R=(R+1)^2h_j,\qquad
\chi_R\asymp(R+1)^3h_j,\qquad
P(M_R\ge c s_R)\ge c',\qquad EM_R\le Cs_R.
\]

故 \(a_R=(R+1)/\chi_R\) 满足 \(a_Rs_R\asymp1\) 及 \(a_R\le C(R+1)^{-1/2}\)。以

\[
p_R(\lambda)=1-e^{-\lambda a_R}
\]

独立标记平面点，精确的条件避标记概率就是 \(e^{-\lambda a_RM_R}\)，从而

\[
c_*(1-e^{-b\lambda})
\le 1-\frac{E G_{D_R(\lambda)}(x,y)}{G(x-y)}
\le \min(1,C\lambda).
\tag{M2}
\]

常数对所有选定 R、对侧 block 端点、\(\lambda\ge0\) 统一。两侧权重必须通过原

\[
Q_H=\sum_{x,y}
\frac{w_x^+w_y^-G_H(x,y)}
     {\sum_{u,v}w_u^+w_v^-G_H(u,v)}
P_H^{xy,0}
\]

混合；稿中保留了它，没有改成均匀端点。

期望标记数精确为

\[
|\Pi_R|(1-e^{-\lambda a_R})
\le\lambda|\Pi_R|a_R
\asymp \lambda R^3/\chi_R.
\tag{M3}
\]

末尾比较的是右侧预算。与实际期望的渐近比较只在固定 \(\lambda>0\) 下成立；此时标记密度 \(O_\lambda(R^{-1/2})\)、期望个数 \(O_\lambda(R^{3/2})\)。这不是删去体积的控制，也不是条件 current 源个数的控制。M2 不蕴含 \(\lambda\to\infty\) 时剩余协方差归零：下界仅趋向 \(c_*\)。

## 4. 一批中的 puncturing 已处理；跨批重新调用未证明

依确定顺序查询标记。已删标记跳过；否则在当前诱导图 \(D_{j-1}\) 删除其双真空完整分量。给定此前完整记录，余图上的两个 currents 仍独立且无源。因此

\[
v_j(x)={\bf1}_{x\in D_{j-1}}G_{D_{j-1}}(x,z_j),\qquad
G_H-EG_{D(B)}=E\sum_jv_jv_j^{\mathsf T}.
\tag{M4}
\]

这是实际适应性查询的精确累计式；本批已经处理每一步留下的洞。其正确性不需要在每个洞图上重用 homogeneous SQ 分位数。反过来，M4 也没有证明每完成一批后仍有 M2 那样的新正比例损失；要这样迭代仍需要随机洞图上的另一个接触输入。

原归一方差方面，SQ 的整个历史 envelope 在 \(2R\) 处同样适用，故

\[
\Gamma_R^2\le |\Lambda_R|\chi_{2R}
\le C(R+1)^6h_j.
\]

对侧 block 间每个相关至少 \(ch_j\)，所以 \(U_R^\pm=\Gamma_R^{-1}\sum_{A_R^\pm}\sigma\) 满足 \(c_0\le c_R=\operatorname{Cov}(U_R^+,U_R^-)\le1\)。两项自方差损失非负，双倍 cross 损失至少 \(2\delta_\lambda c_R\)。对固定原系数

\[
W_R=(U_R^++U_R^-)/\sqrt{2+2c_R}
\]

得到

\[
1-E\operatorname{Var}_{D_R(\lambda)}W_R
\ge \frac{\delta_\lambda c_R}{1+c_R}
\ge \frac{c_0}{2}\delta_\lambda.
\tag{M5}
\]

固定非负非零 smooth profile 的版本也成立：Riemann 源质量给 cross 下界 \(c_fR^6h_j\)，同一 envelope 给原 total variance 上界 \(C_fR^6h_j\)。无须 reflection matching。所有系数与归一都在 clearing 前固定。

固定 R、B、端点之后先自由外盒穷尽。把已删分量限制在有限 \(\Lambda_K\)，完全闭合的 S 只有有限多个可能顶点集合，跨边零占据使各事件为 cylinder；内部完整整数记录可先求和，因为 covariance 只依赖 S。固定 S 的 \(G_{H_N\setminus S}\) 收敛；固定 K 的 current 概率收敛。然后令 \(K\to\infty\)，用已保留的临界 fixed-source total-component 几乎处处有限性。标记和端点混合此时都是有限求和。M4 每项矩阵元总和至多 \(|\Pi_R|\)，同样截断。最后才沿 \(R_j\to\infty\)。这一顺序足够，不需要对 R 统一的外盒阈值，也未偷换同步极限。

## 5. physical-IIC 接口：有限公式正确，新的缺陷下界仍缺

PI 使用真实原 bulk 源 \(M=\sum_aw_a\sigma_a\)，并定义

\[
F_x=\sum_aw_aG(x,a),\quad V=E M^2,\quad
\pi_w^x(a)=w_aG(x,a)/F_x,\quad \nu_w(x)=w_xF_x/V.
\]

于是 \(\nu_w(x)\pi_w^x(a)=w_xw_aG(x,a)/V\)，正好是原 Q_w 的 ordered endpoint law。两个源 currents 的 physical root connection 为

\[
R_w(x,y)=
\sum_{a,b}\pi_w^x(a)\pi_w^y(b)
P^{xa,yb}(x\leftrightarrow y).
\]

由原 indexed switching \(-U_4(x,a,y,b)=2G(x,a)G(y,b)P^{xa,yb}(x\leftrightarrow y)\)，PI9–PI11 的 \(R=-\kappa_4(M,M,\sigma_x,\sigma_y)/(2F_xF_y)\) 及 \(\eta=2(1-R)\) 正确。重复形式标签仍成立，例如 \(x=a\) 对应一个 vacuum current，而已标记 x 仍保留。

完全揭示 sourced-plus-vacuum 根分量 K 后，外部权重从 \(Z_\varnothing^2\) 变为 \(Z_\varnothing Z_{yb}\)。因此外部 correlation 的比率必须乘上 \({\bf1}_{y,b\notin K}\)。用原 \(\pi_w^y(b)\) 求和恰好约去 \(G(y,b)\)，给

\[
1-R_w(x,y)
=E_{Q_w^x}\frac{F_y^{\Gamma\setminus K}}{F_y^\Gamma},
\]

\[
\delta_w:=-\frac{\kappa_4(M)}{2V^2}
=\sum_{x,y}\nu_w(x)\nu_w(y)R_w(x,y)
=E_{Q_w}\!\left[1-\frac{V_w(\Gamma\setminus K)}V\right].
\tag{M6}
\]

这是强而准确的接口；没有改变源。PI15 的 \(R_w(x,y)\ge G(x,y)\max(F_x/F_y,F_y/F_x)\) 也由 one-hit identity 正确导出，但当根距增长时下界可趋零。

在临界无限图，PI18–PI19 先对每个有限源做自由外盒 spin-moment limit，再定义 \(R_N^*\) 及有限 current expectations 的极限。这本身无需断言任意无限随机洞图的完整 disintegration。

固定根、显式远 partner 逃逸后，Panis Theorem 3.1 对每个固定盒 connection event 给 local 极限。先固定盒，再让有限源尺度 N 增长，最后扩大 local 盒，得到的方向只能是

\[
q_{\rm original\ IIC}(x,y)
\le\liminf_N R_N^*(x,y).
\tag{M7}
\]

正 compact plateau 的 partner 逃逸证明有效：\(F_{N,x}\ge m\chi_{cN}\to\infty\)，有限 partner 集的质量因而趋零。没有把它默认给任意 source family。

M7 不给增长根分布 \(\nu_N\otimes\nu_N\) 的统一下界。PI26 的真正充分输入允许 \(|x-y|\le\varepsilon N\) 且常数与 N 无关；若它成立，有限个小立方体的 \(\nu_N\) 质量平方和至少 \(1/m\)，确实推出 PI27 的 \(\delta_N\ge c/m\)。稿中没有证明该输入。

更不能从四 current augmented-IIC overlap 去掉两个 vacuum：ADC A.4 给原 physical two-current connection 不大于“第一分量加 vacuum 后与第二原分量直接相交”，继续加另一个 vacuum 只增大后者。这是上界方向；第一步也不是逐配置显然包含。无限 overlap 的正概率无法沿这条方向推出原 R 的正下界。

## 6. 对本轮核心目标的精确影响

| 接口 | 新来源确实增加的内容 | 仍未提供的内容 |
|---|---|---|
| SG4b / GF7 实际平面逼近 | 指定标记集的 \(H=G-EG_D\) 有正下界；保留原 half-plane gluing 问题的几何背景 | 原 spin predictor 精确为 \(P=H-S\)，其中 S 为 partition-ratio 方差的非负 entrywise 和。H 的下界不控制 S，不给 \(U_X-PV\) 的小范数，也不把 sampled current record 化为 smooth plane trace |
| 原源 Q_w 与 variance clock | M4–M5 给一个实际适应性 mark experiment 的累计损失 | 其查询根在平面，parity sources 为 \((z_j,z_j)\) 的空集；M5 的 bulk 源在平面为零，因此这些根的原 \(\nu_w\) 权重就是零。不能当作原 Q_w kernel 使用；也未给原尺度单跃迁／平方跃迁预算的下界 |
| Current mixing | 保留 full integer records，固定外盒次序明确；本批每一步补图 vacuum 条件律准确 | 同质全格点的 odd-source mixing 定理没有由此升级到任意随机洞图。标记数、total-component 访问点数、条件奇源数是不同对象，不能互换 |
| F / 全网格固定幂标量 law | 选定 R_j 有正的原 Γ 归一 cross covariance；这是二点层面的非白候选输入 | 不选定 c、Delta，不证明 \(cN^{\Delta-3}\Gamma_{\lfloor N\rfloor}\) 的正有限极限，不给全实网格 law 唯一或尺度 Cauchy；稀疏 R_j 不能替代所有 a |
| 非 Gaussian | M6 明确正四阶缺陷等价于哪一个原源方差损失；M5 是另一个实验中的真实正损失 | 二者之间没有已证采样律比较。正二点 cross covariance 与非白 Gaussian tangent 相容；累计正损失也不等于一个原源 clock 宏观跳变 |
| SCT / 完整共形协变 | 无新的高阶变换输入 | 未构造非零分离 stress response，也未证明 Ward identity、SCT 恒等式或整个高阶共形层级 |

累计与 clock 的差别即使忽略采样律也不可略去：单纯 \(\sum_{j=1}^{m}J_j=1\) 允许每项 \(J_j=1/m\)，而 \(\sum J_j^2=1/m\to0\)。这只是量词／逻辑检验，不声称构造了一个新的临界 Ising 反例。新 clearing 结果没有给原 Q_w 的宏观单步概率；不能套 frontier 所述完整 lifetime 平方跳变定理。

## 7. frontier 的日期必须保留

frontier 全文是一份带早期主表和逐次刷新小节的路线记录。其 §§1、3.2 已明确保留 O1–O5、physical 两 current 与四 current 增广对象、固定根与增长源之间的区别；本次未发现它把 PI23 当作 PI26 或把 Γ 子列当作 F 的过强结论。

§2.3 在 89dfea45 截止时对本 unit 旧 SQ／gluing 写到：两稿当时没有给 macroscopic induced-variance loss。现在 unit2 新稿 M5 确实填入一个**指定 mark-driven double-vacuum 实验**的这种损失。因此最终续接记录不能把 frontier 那句脱离日期后继续当成当前所有方法均无此损失的全局断言；也不能把新增 M5 当作已经填了原 bulk Q_w 的损失缺口。

frontier 其他新成果只按其明确来源边界读取；本次没有扩大审查到全部回收胶囊、完整 IIC 重叠证明、clock 历史或所有新 peer 正文。

## 8. 本次登记的路线边界

截至 272d7a693534e2b04f4ae5a924dea63fd94905ac，unit2 已把实际选定尺度的平面接触提升为独立平面标记加双真空清除下的正累计和原归一 bulk 方差损失；plain Ising 3.3.1 已把 physical 两源 current、killed potential 和原四阶缺陷严格对应。两项都可采用，但实际 predictor 校正 S、原 bulk Q_w 的增长源增益／clock 跃迁、SG4b 非线性 trace 逼近、固定幂全网格 F 及 SCT 仍未由此获得。后续不再在本轮追逐新远端条目。

