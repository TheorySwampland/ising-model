# 原 native 停止历史、残余组件与联合预算：未闭合节点

2026-10-13 UTC；Ising 3.3.9，唯一形成者 /root/overlap_subdivision_review。此件在已冻结 NHF 之后另立，保留此前私有 forming 文件作为真实历史。**本件没有给出更小的 NE7 总费用，0 完整独审票。** 它核对原 odd shape 的一个合法条件分解，保留历史自己的删边图、完整原组件、随机逆平方与热 RN；给出一个条件占据／质量预算，并明确它尚不能控制所需的条件组件能量。

确定性 backbone 提取、删边 partition 权重和路径后的 sourceless law 属于经典 random-current 方法，不是本件新发现。当前有限用途在于核对这些方法在本路线原 law 中到底留下什么共同随机量，而非将通用谱帽换名。本件也不是实际响应或静态费用的反例包。

## 1. 有限原法与必须保留的记录

先固定有限简单零场铁磁图 H=(V,E_H)，所有 present edge 有 0<J_e<infinity，tau_e=tanh J_e。对偶基数集合 A，定义奇图分区
\[
Z_H^A=\sum_{\substack{\omega\subset E_H\\\partial\omega=A}}\tau^\omega,
\qquad \tau^\omega=\prod_{e\in\omega}\tau_e,\qquad
G_H(a,b)=Z_H^{a\triangle b}/Z_H^\varnothing .
\tag{ET1}
\]
源 law 只在 Z_H^{a triangle b}>0 的通道使用；原连通正耦合图的所有 physical pairs 满足这一点。重复 a=b 时 G_H(a,a)=1，但物理根保留。

给非零全正源 w，V_w=w^TG_Hw。原有序 marks prior 是 w_aw_bG_H(a,b)/V_w；随后抽一条该源 integer current，其 odd 边缘的完整表达为
\[
Q_w(a,b,\omega)=
\frac{w_aw_b\tau^\omega}{V_wZ_H^\varnothing}
\mathbf1_{\{\partial\omega=a\triangle b\}} .
\tag{ET2}
\]
这直接由整数偶／奇项的 cosh／sinh 和得到，也是旧 NIP2；下面没有把整数 counts 称为删边后的独立变量。原 native S 是 omega 中包含 a 的完整 odd 组件，N=|S|，其全部内部奇边为 xi。完整图 omega 只是有限证明的边缘工具，最终函数仍只看 (a,b,S,xi)。

三维应用始终把 w 限制为原 full Gaussian w_R(x)=exp(-|x|^2/(2R^2)) 在自由外盒中的原值。R 为充分大的任意实数，lambda_R=(G_c*w_R)(0)，B_R=Σ_z exp(-|z|^2/(4R^2))G_c(z)^2，n_R=b_0lambda_R/B_R。原事件
\[
\mathcal A_R=\{S\subset B,\ \sum_{x\in S}w_R(x)>n_R\},
\quad B=Q_{M_0R},\quad Q_R(\mathcal A_R)\ge\eta_0>0
\tag{ET3}
\]
及原 N^-2 有序短程核保持不变。以下未把原 marks 重抽为 trail 中均匀根。

## 2. 自适应查询的精确条件法

每个顶点固定一个 incident-edge 顺序，与记录、耦合参数和源均无关。从 a 开始：a=b 时立即停止，T={a}；否则在当前 x≠b 依次查询尚未查询的 incident edges。值为零的边加入 Z；第一次遇到值为一的边就将其加入 Γ、沿它移动。已查询边以后既不再查询也不再穿越；首次到达 b 时停止。记 h 为完整有序查询历史，T 为访问顶点集，r(h)=|Γ| 为所走边数，L(h)=|T|。

Γ 是 edge-simple trail，允许重复顶点；r 与 L 不能混用。不会在 x≠b 卡住：已走 trail 的边界是 a triangle x，删掉这些奇边后余图边界为 x triangle b，故 x 仍有尚未走过的奇边。有限图只有有限条边，因而算法必在 b 停止。所有查询边都 incident 于某个 T 中顶点。

令 R_h=Γ∪Z，D_h=H\R_h 表示删边图，顶点不删除。对任何实际兼容的历史 h，完整历史事件恰好规定 Γ 上为奇、Z 上为偶，除此以外没有剩余约束：给定任何 even η⊂E(D_h)，重建 omega=Γ∪η 后，每一步查询答案相同，故历史仍为 h。反方向显然唯一。于是
\[
P_H^{a\triangle b}(h)=
\frac{\tau^\Gamma Z_{D_h}^\varnothing}{Z_H^{a\triangle b}},
\qquad
\mathcal L(\eta\mid a,b,h)=P_{D_h}^\varnothing .
\tag{ET4}
\]
此处 P_D^empty 是原耦合在 D 上的单 vacuum 奇图边缘。若另条件 A_R、N、组件能量或命中多个查询点，ET4 不再自动保持；这些事件依赖余图。

给定 η，将它的每个顶点，包括孤立点，都归入一个完整组件。因为 Γ 连接 T，原组件准确为
\[
S=\bigcup_{v\in T}C_v(\eta)
=\bigsqcup_{j=1}^q C_j,\qquad
N=\sum_{j=1}^q |C_j| .
\tag{ET5}
\]
第一和可能重复同一组件，第二和不重计。S 没有缩成 T；长支路或大 even 组件均保留。由 ET2 的原 pair 混合，历史的实际权重为
\[
Q_w(a,b,h)=\frac{w_aw_b}{V_w}\,
\tau^\Gamma\zeta_h,\qquad
\zeta_h=\frac{Z_{D_h}^\varnothing}{Z_H^\varnothing}.
\tag{ET6}
\]
两源相关函数在同一个分区函数中真实取消。对全部兼容的 (a,b,h) 求和为一；该式不是裸的所有路径权重和。a=b 时 Γ=Z=empty、D_h=H，同样给原 w_a^2/V_w 分支。

## 3. 历史自己的平方相关预算

在 ET4 的剩余 even law 下，先将 η 按其原条件计数分布提升为一条无源整数 current，再只在非负连接分子中添加独立无源整数 current。第一条的 odd 图仍准确为 η，其连接包含于两整数 currents 的正支撑并连接；经典 switching 特例给
bold P_D^{empty,empty}(v↔x)=G_D(v,x)^2。这里 bold P 特指两条整数 currents 的正支撑并法，绝非两张 odd 图之并。提升／添加只用于分子比较，不改变 ET4 的 η 法或原 S,N。对 T 作 union bound：
\[
P(x\in S\mid a,b,h)\le
H_h(x):=\min\left\{1,\sum_{v\in T}G_{D_h}(v,x)^2\right\}.
\tag{ET7}
\]
这不需要 current FKG。对 x∈T，平方和含 G_D(x,x)^2=1；singleton、重复 physical marks 及断开的 D_h 均覆盖。G_D 是该历史实际删边图的相关函数，不能换成 H\T 的诱导空洞；辅助正组件质量没有进入原 N。

对任何 f≥0，非负求和给
\[
E\!\left[\sum_{x\in S}f_x\mid a,b,h\right]
\le\sum_xf_xH_h(x)
\le\sum_{v\in T}\sum_x f_xG_{D_h}(v,x)^2 .
\tag{ET8}
\]
ET7–8 是合法的原条件第一矩预算；它们没有给出查询点间独立性，也不是原 inverse-mass 二阶矩界。

在原三维应用，令
\[
\mathfrak B_h(B)=
\frac1L\sum_{v\in T}\sum_{x\in B}G_{D_h}(v,x)^2 .
\]
因为在 A_R 上 N=|S∩B|，ET8 和 Markov 给 t>0 时
\[
Q_R(\mathcal A_R,\ N>tL\mathfrak B_h(B)\mid a,b,h)\le t^{-1}.
\tag{ET9}
\]
若右侧阈值为零，只有在 T 不全在 B 时才可能发生，而此时 A_R 不可能；该分支单独取零，不作除零。T⊂B 时，G_D≤G_c 和 |x-v|_2^2≤12M_0^2R^2 给
\[
1\le\mathfrak B_h(B)\le e^{3M_0^2}\mathcal B_R .
\tag{ET10}
\]
对实际历史分布平均，取 t≥2/eta_0，得到原 A_R 中概率至少 eta_0/2 的部分满足 N≤tL mathfrak B_h(B)。这是一个原联合质量预算；mathfrak B_h 仍随机、依赖完整历史自己的 D_h。若粗放成 B_R，费用不消失，此结论不是 NE7 的上界。

## 4. 原随机分母留下的条件组件能量

为了直接核对 N^-2，取 V(H) 上有限确定 PSD 且逐项非负的核 K；三维应用用原完整 G_c 在 V(H) 上的限制。硬截断核不被称为 PSD，原短程和只在最后以逐项非负性比较到完整核。对无限记录通过，也可将 K 取为 G_c 在 B 上的限制再在 B 外补零；带 C⊂B 指示的项完全相同。

令 E 蕴含 S⊂B、N>n，mathscr K(C)=1_C^TK1_C。按 ET5 的不同组件作质量加权 Cauchy–Schwarz：
\[
\frac{\mathscr K(S)}{N^2}
\le\sum_{j=1}^q\frac{\mathscr K(C_j)}{N|C_j|}.
\]
因此定义
\[
\Psi_n(C)=\frac{\mathscr K(C)}
{|C|\max\{n,|C|\}},
\]
便有保持原随机分母之后的单向放宽
\[
E\!\left[\mathbf1_E\frac{\mathscr K(S)}{N^2}\mid a,b,h\right]
\le\sum_{v\in T}
E_{P_{D_h}^\varnothing}
\left[\mathbf1_{\{C_v\subset B\}}\Psi_n(C_v)\right].
\tag{ET11}
\]
不同 v 可以命中同一组件；只使用非负重计，不把它当精确分区。这个步骤是旧 NIP9–11 的质量合并方法在唯一查询历史下的使用，不认领新方法。原随机 N^-2 没有先换成 (EN)^-2，也未被改成辅助正组件分母。

关键区别在后续根和：各历史的 D_h 不同，T 也不同。ET7 的单点比较不能把 ET11 的右侧自动压成一个完整全图 root average。即使在有限图，不能把 E_{D_h}[Psi_n(C_v)] 无证明地写为 n^-1 Σ_x K_vxG_D(v,x)^2；Psi 涉及整个同一组件内所有根的能量，那个完整根和尚未出现。

NIP 的固定路径族通过一个共同 full-vacuum law 和确定负载上界，才合法完成其根和。此处若保留选择历史的约束及 zeta_h，就得到真实的随机背景相关预算；若直接丢掉约束，则退回未付的一般裸路径负载。不能用 ET6 的总质量一，或一个不带 Psi 的平均 load 界，推出带 Psi 的共同平均界。本阶段没有证明所需的负相关、条件 root domination 或尺度一致负载。

## 5. 真热 RN 在历史与残余记录之间的因子

此节取三维原齐次 tau_c，tau_u=e^{-u}tau_c、beta(u)=atanh tau_u。旧 NKA 的全局减耦合改变辅助法的实际 marks prior，但保留同一 w_R。有限盒中定义
\[
\zeta_{h,\beta}=\frac{Z_{D_h,\beta}^{\rm even}}{Z_{H,\beta}^{\rm even}},
\qquad
\psi_{h,u}=\frac{\zeta_{h,\beta_c}}{\zeta_{h,\beta(u)}}.
\]
ET6 逐项相除给原历史边际的精确密度
\[
\frac{dQ_{R,H}^{\rm hist}}{dQ_{R,u,H}^{\rm hist}}(a,b,h)
=\frac{V_{R,u,H}}{V_{R,H}}e^{ur(h)}\psi_{h,u}.
\tag{ET12}
\]
残余 even 图中，给定完整的 T-接触组件并 S 和其内部 η_S，所有 crossing odd 边为零。条件记录权重是
tau^{|η_S|} Z_{D_h\S}^{even}/Z_{D_h}^{even}。由于每条查询边 incident 于 T⊂S，准确有 D_h\S=H\S。置
\[
d_{\beta,D}(S)=Z_{D\setminus S,\beta}^{\rm even}/Z_{D,\beta}^{\rm even},
\qquad
\kappa_{D,u}(S)=d_{\beta_c,D}(S)/d_{\beta(u),D}(S).
\]
条件完整残余记录的 RN 为 exp(u|η_S|) kappa_{D_h,u}(S)，且
\[
\zeta_{h,\beta}\,d_{\beta,D_h}(S)=d_{\beta,H}(S),
\qquad
\psi_{h,u}\kappa_{D_h,u}(S)=\kappa_{H,u}(S),
\qquad M=r(h)+|\eta_S|.
\tag{ET13}
\]
相乘恰恢复旧完整记录 RN (V_{R,u,H}/V_{R,H})exp(uM)kappa_{H,u}(S)。没有新消失的因子，也没有将 V_{R,u,H} 改回临界源方差。旧 GKS 单点 even-edge 占据比较适用于删边图，给 0<psi≤1、0<kappa_D≤1；这两项分别放宽仍不证明它们与原随机几何的 near-window 共同平均。

无限量按固定有限历史、固定有限 S 的局部因子定义，而非无穷 partition 商。具体地
\[
\zeta_{h,\beta}=
\left(\prod_{e\in R_h}\cosh\beta\right)
E_{\mu_\beta^{\rm free}}
\exp\!\left[-\beta\sum_{e\in R_h}\sigma_{e^-}\sigma_{e^+}\right].
\tag{ET14}
\]
D_h 的 finite-incident-edge d_beta,D(S) 同理在实际 edge-depleted free state 中定义。各因子在有限自由盒的局部恒等式中相乘，先固定 h,S 再取盒极限，故 ET13 的方向和乘法保留。没有声称整幅无限 even 背景在两个温度间绝对连续。

## 6. 实际无限通过、来源及本节点的未付项

历史由原完整 marked native 记录决定：所有查询顶点在 S，查询边至多伸到 S 的最近邻。一旦有限外盒包含 S 的邻域，算法与无限格点相同。完整记录的旧 TV 合同因此给历史及残余 T-组件记录的通过。每个兼容固定 h 有正概率，因为取其 Γ 作为一个有限完整记录，并把其 cut 奇边置零，就有严格正记录权重。

对固定 h 与有限支撑 f，条件分子是有界测试，分母 Q(h)>0；条件概率与 ET8 真实通过。固定删边图的两点函数按自由耗尽、GKS 收敛。ET9 在 A_R 上的 N≤|B| 使其相关有限支撑测试也有界。对 ET11，固定 h 有有限 L，各 Psi_n(C_v) 在 K=G_c 时至多一，故条件通过无需全局 UI；对历史求和可用非负 Tonelli，上界可能无限，绝不凭此自动宣称统一可积或更小费用。所有这些步骤在固定任意实 R 先完成；随后才讨论 R→infinity。

本阶段新实际阅读：旧 NIP 主稿 1–210/340 LF（fde44b，再读 086b90）；NKA-v2 50–194/340 LF（5b5fec）；NGL 1–120/291 LF（9fba0d）；旧 NHF freeze 全部 272 LF（156ad7）；本阶段 private forming 全部 80 LF 的单次回读（0bdbc8）。这些旧源的其余历史读取另记，不继承成这一阶段的新全文。数学仅手工解析，工具只读文字和写文本／JSON／身份记录。

经典先行的直接公开读取范围为：

- Aizenman, Geometric analysis of Ising models, part III，固定 https://arxiv.org/html/2509.02850v2 ，实际连续 §5 可见 L274–334（turn280view0）；采用的是方法归属，ET1–14 在这里对原两端合同直接核算。没有采用该版本 Appendix C。
- Duminil-Copin, 2015 Cours Peccot，https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf ，实际可见 backbone 段 L6046–6166（turn279view2）；只记先行定位，不称全文审过整本讲义。
- 作者机构的 correction 摘要 https://collaborate.princeton.edu/en/publications/correction-to-geometric-analysis-of-ising-models-part-iii/ ，实际摘要可见 L16–27（turn280view2）；其指出 Appendix C 的混合符号问题。本件不采用该附录，也未全文读 correction 的证明。没有归档任何外部论文宽响应。

ET4 的经典条件法、ET7–10 的历史删边平方相关预算，以及 ET13 的原 RN 因子归并都未被称为 NE7 已付。真正缺的是 ET11 带原历史权重的组件能量平均，或完整热积分中保留相同 kernel／事件／N^-2 的对应联合控制。本阶段没有把条件第一矩升级为这个二阶输入。

形成期间 parent 只收到范围／保存状态，没有收到本稿公式，也未给出修补；未指定未来审者、未打开他人形成稿。旧 NHF、NGL、NIP 及所有已冻结文件保持原字节。本件完整自读、来源 guard 与冻结后，仍是 0 票未闭合记录。原高频／NE7 一致总均值、正概率原宏观响应、正第四振幅，以及原固定纯幂、全实尺度／全部实 Schwartz 混合矩、非 Gaussian、OS/cluster、完整 Möbius/SCT 目标保持 OPEN。
