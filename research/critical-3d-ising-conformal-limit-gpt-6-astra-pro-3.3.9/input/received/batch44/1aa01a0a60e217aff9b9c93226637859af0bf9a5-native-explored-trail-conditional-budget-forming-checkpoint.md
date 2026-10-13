# 原 odd 组件的自适应 trail 条件预算：形成中保存

2026-10-13 UTC，唯一形成者 /root/overlap_subdivision_review。此文件是 NHF 正式冻结之后的新形成节点；未冻结、未交审、0 票。parent 只给 original native shape / RN 的任务范围，没有本文件的公式或修补。本节点尚无小于 NOM 的完整费用，原 NE7／正幅度 OPEN。不得把此 forming 件发送未来审者参与形成。

## A. 本次来源导航

本段直接打开并读到 Aizenman, Geometric analysis of Ising models, part III，固定 https://arxiv.org/html/2509.02850v2 的 §5，网页可见连续 L274–334（turn280view0）。确定性 odd backbone、查询所迫出的 even 边以及删边 partition 权重都是经典方法；本段不认领其新先行权。一般多路径式 (5.5) 的网页端点写法不作为本节点前提，下面对两个 physical marks 自足重建。

另直接读到 Duminil-Copin 2015 Cours Peccot 的 backbone 可见段 L6046–6166，PDF https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf（turn279view2）。这里只作为先行定位，不把其 positive-edge 描述或整个讲义当作本节点已审来源。检索及未读页不计全文。

同时发现并实际读到作者机构所列的 2026 correction 摘要（turn280view2，https://collaborate.princeton.edu/en/publications/correction-to-geometric-analysis-of-ising-models-part-iii/），涉及 Appendix C 的混合符号因子。本节点不采用该附录，也不声称全文审过这篇 correction。外部宽响应没有新归档。

## B. 两端奇图的合法停止历史

有限简单图 H=(V,E)，正耦合 tau_e=tanh J_e∈(0,1)。奇图 law 为 tau^omega / Z_H^{a triangle b}，其中 Z_H^A 是边集合权重和。固定每顶点的边顺序，与抽样无关。

从 a 开始，若 a=b 立即停止、T={a}。否则在当前点 x≠b，按固定顺序查询尚未查询的 incident edges；0 边加入拒绝集 Z，遇到第一个 1 边加入 Γ 并沿它移动。所有已查边以后不再查询或穿越。首次到 b 停止。Γ 是 edge-simple trail，允许重复顶点；T 为其全部访问顶点。

不能在 x≠b 卡住：已走 trail 的边界为 a triangle x，故删除 Γ 后剩余奇图边界为 x triangle b，x 的剩余奇度为奇数。有限边数保证首次到 b 的停止时间有限。每条被查询的边至少有一个端点在 T。

令 h 为一个兼容的完整查询历史，R(h)=Γ∪Z，D=H\R(h) 表示删边图、保留顶点。任意 even η⊂E(D) 与 Γ 合并，都会产生同一个历史 h：算法的所有选择只看此前已查询的值；停止时全部剩余边界为零。反之任何实现 h 的原奇图唯一写为 Γ∪η。这给
\[
P_H^{a\triangle b}(h)=\frac{\tau^\Gamma Z_D^\varnothing}{Z_H^{a\triangle b}},
\qquad
\mathcal L(\eta\mid a,b,h)=P_D^\varnothing.
\tag{ET1}
\]
这是奇图边缘 law，不是把完整 integer counts 在删边后仍宣称独立。a=b 时 Γ=Z=∅、D=H，式子同样成立。

原完整根组件准确为
\[
S=T\ \cup\!\!\bigcup_{\substack{C\text{ is an }\eta\text{-component}\\C\cap T\ne\varnothing}}C .
\tag{ET2}
\]
Γ 连接全部 T；η 的不同连通块没有遗漏，也没有把 S 换为 T。N=|S| 保持为随机量。

有限原 Gaussian pair 混合使用 w_aw_bG_H(a,b)/V_{R,H}，所以
\[
Q_{R,H}(a,b,h)=
\frac{w_aw_b}{V_{R,H}}\,
\tau^\Gamma\frac{Z_D^\varnothing}{Z_H^\varnothing}.
\tag{ET3}
\]
G_H(a,b) 真正取消，既不计数根也不重新均匀选 endpoints。

## C. 一项真正依赖原历史的条件上界

在 ET1 的剩余 even law 下，只为比较一项非负连接事件加独立 vacuum。odd 连接包含于两 vacuum 正支持连接；旧 switching 给 P_D^{00}(v↔x)=G_D(v,x)^2。于是
\[
P_{Q_{R,H}}(x\in S\mid a,b,h)
\le h_h(x):=\min\{1,\sum_{v\in T}G_D(v,x)^2\}.
\tag{ET4}
\]
这里 D 是历史自己的删边图，非 H\T 的诱导空洞；G_D 保留原 surviving couplings。对 x∈T，右侧为一。没有声称 even law 的一般 FKG，也不把原 law 换成双 vacuum。

故任意 f≥0 有
\[
E[\sum_{x\in S}f_x\mid a,b,h]\le\sum_x f_xh_h(x)
\le\sum_{v\in T}\sum_xf_xG_D(v,x)^2.
\tag{ET5}
\]
这只是条件第一矩；不能因此签署 inverse-mass 的条件二阶界。若再条件原事件 A_R，剩余 even law 会被完整 S 的事件重新偏置，ET1 不能原样使用。

## D. 原 N^-2 与热 RN 的待核组合

固定历史，L=|T|≤N。对原 box B=Q_{M_0R}，保留 E=A_R，令
\[
B_h(B)=L^{-1}\sum_{v\in T}\sum_{x\in B}G_D(v,x)^2 .
\]
ET5 给 P(E,N>tLB_h(B)\mid a,b,h)≤1/t；B_h=0 的分支因 E 不可能而独立处理。在 E 允许的 T⊂B 上，G_D≤G_H≤G_c 及 Gaussian 比较给 B_h(B)≤e^{3M_0^2}B_R。用全局 t≥2/eta_0 只得到 E 上至少一半原概率满足 N≤t L B_h(B)，不把 B_h 或 B_R 说成常数，也不把这条上质量预算说成 NE7 已付。

热参数 tau_u=e^{-u}tau_c。历史权重使用
zeta_h(beta)=Z_D^even(beta)/Z_H^even(beta)，
psi_h(u)=zeta_h(beta_c)/zeta_h(beta(u))。
有限原历史 RN 为 (V_{R,u,H}/V_{R,H}) exp(u|Γ|) psi_h(u)。
给定历史后的完整 T-连接 even 记录含 S 与 η_S，权重为 tau^{|η_S|} Z_{D\S}^even/Z_D^even。因所有被查询边 incident 于 T⊂S，有 D\S=H\S。故其局部因子与 psi_h 精确相乘为旧完整 kappa_{H,u}(S)，且 M=|Γ|+|η_S|。这是完整 RN 的条件分解，不是删除因子的许可。

固定 R 先自由盒通过时，history 是原完整 finite native 记录的函数；固定兼容 h 的条件事件有正概率。有限支撑 f 的 ET5 可由 complete-record TV 与固定删边 G_D 收敛通过，不需要声称整个无限背景 even 图 TV 或全局无限 even partition quotient。所有无穷 partition 比值须另以有限查询边的局部 spin 因子定义。

下一步要核算保留上述历史权重、随机 N^-2 及原核的共同平均是否有实际更小费用。当前未支付这一步；ET4–5 的合法性与经典先行归属并不自动给出它。原 N^-2、ordered/onsite、full Gaussian、same G_c 与 finite-then-scale 合同仍在。
