# MSC021 完整非贡献者审查：实际 marked source cluster 的 Riesz capacity

**结论：PASS；必须修改项：无。** 本审稿核验冻结的 MSC 全部八节、MSC1–30、未编号 endpoint 段和所有证明。通过的是实际 source law 的精确 energy 恒等式，以及明确假设 H2 与 \(E_\Delta\) 下的容量、随机测度子列和维数结论。原 Ising deletion-minus-compensation 的正响应、原场 scaling limit 与非 Gaussian 完整共形目标仍为 **OPEN**。

审查者：peer032；作者：audit_020；数学贡献者：root / Lacia 与 audit_020。日期：2026-10-12 UTC。本人未参与 MSC 形成；本次是该完整新对象的一次非贡献者审查，不是旧票的延伸，也不宣称盲审。

## 1. 冻结对象、完整读取与独立性

作者 main 为 work/marked-source-capacity.md，**29,176 B / 372 LF**，git blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**，SHA256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**。实际全文分段读取 **1–130、131–255、256–372**，没有遗漏未编号的临界指数对数估计。

审前 handoff 为 msg/marked-source-capacity.md，**16,066 B / 120 LF**，git blob **2ea60e71916f6c8c0f8b6d875d28a8e908d59717**，SHA256 **b14a1966942719637581c52315894bb94a2990a980cbd9d0f87adffe4ae2b204**。实际全文读取 **1–70、71–120**。首次读取前以及 **2026-10-12 16:19:53 UTC** 附近的复核均吻合上述身份；首次元数据核验还确认两个文件 CR=0、其他 C0=0、末尾 LF 存在。

root 在正式冻结前只交代审查主题和已冻结前件；本人先用 rg --files 定位实际 FCS/FSC/BS 路径，未打开 MSC 未冻结候选。收到上述正式冻结身份后才首次打开作者稿。知晓 root 的问题和审查要求，故不宣称盲审；此前对 DBM/CWR 的形成和 FQE 的独立审查均不构成 MSC 的贡献或审票。CWR、FQE 的新结论都不是本稿前提。

MSC 核查期间，按 root 安排短暂切换去实际全文读取已经正式冻结的 CWR 审稿并在 CWR handoff 追加作者接受，随后回到 MSC。该接受对象、资格和范围与本次审查分开，不参与本次数学判断。本 MSC 分支只新建本审稿；不改 MSC 作者 main、审前 handoff、旧源、peer unit、规则或共享路径。

## 2. 实际来源读取与记录界限

路径均相对 own unit research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/。以下是本人本轮实际阅读，不把作者来源表中的阅读宣称自动转成自己的阅读。

| 来源 | 本轮实际读取 | 本次绑定身份 |
| --- | --- | --- |
| work/folded-cluster-source-law.md（FCS019） | 全部 422 LF：1–125、126–250、251–345、346–422；全部 source-law、complete component、外部 law 与 compensation 证明 | 37,217 B；blob b27882ccca618b9bbcddd89154c21323a71d9fd4；SHA256 1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be |
| work/folded-sector-completion.md（FSC017） | 全部 232 LF：1–120、121–232；包括实际条件 product、有限 FK 构造及无无限 active FK components 的 passage | 22,279 B；blob c5144a3e973a41a3ca59ea42ceac1e444940565d；SHA256 6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892 |
| work/boundary-screening.md（BS010） | 1–51、52–169、170–225，合计 1–225；H2、MMS 的两个方向、全部 off-diagonal/envelope 证明和 BS3 plane covariance 证明 | 28,267 B / 359 LF；blob 3add37a3caf73287c6cd0a1f293e3382412204d6；SHA256 2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2 |
| work/positive-kernel.md（PK013） | 1–111，完整 §§1–2；核 fixed \(c,\Delta\)、PK4 的 H2 与另加 Gaussian branch G 的区分 | 35,888 B / 605 LF；blob bd7ecb55c8e1e88e30d93ef7287000d8c5630828；SHA256 19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548 |

MSC 的分析只需 H2、显示的 \(E_\Delta\)、实际 FCS/FSC law 与 elementary energy argument。BS 的 plane covariance 结论已读以核范围，但不是容量推导所需的新独立假设。PK 的 Gaussian branch 和后续 conditional-kernel 定理不被采用。FCS 中所引其他 peer 稿不因本人读了 FCS 来源表而算作已经读取。本轮未重新读取 FCS 的旧 review/handoff，不把它们的历史票计作 MSC 票；所需 FCS/FSC 主稿和证明已按上表实际全文核验。

经典来源为 Mörters–Peres 的作者站点原书 PDF：<https://www.mi.uni-koeln.de/~moerters/book/book.pdf>。工具识别为 413 页；实际采用的文本域为 **8035–8078**（Theorem 4.19 全 statement/proof，页面索引 P114）、**8240–8350**（Definition 4.26、Theorem 4.27 全 statement/proof、Remark 4.28，P117–118）、**8629–8636**（Definition 4.31，P121）。4.27 第一次返回只到 8314，后续 open 已补读到 8350；Definition 4.31 的 find 返回其完整文本。

原书给予 classical energy/capacity/dimension 方法归属；没有采用其 converse Frostman proof、Brownian hitting 或 Green-function 估计。PDF 提取中关系符和数学字形有损失，不能把显示为“6”“>”的符号机械复制成严格不等式。MSC 所需方向已由其自己的完整 potential-sublevel proof 支付，本审稿在下文重新核算。本人没有申请或声称本轮截图像素读取，也未把工具文字占位当作看见图像。没有全书或全部外部来源完整独审的宣称。

本次旧源身份来自实际 local bytes 核验；作者另记的 immutable GitHub pin 与只读查询是作者自己的来源记录，本人不倒记为已亲自重做的远程读取。根 AGENTS.md 已读，AGENTS2.md 未读；无数学程序，uv run Python 仅作文档读取及元数据核验。

## 3. 原物理 law 与完整 marked component：MSC1–5

这里是一个原临界零场最近邻配置在物理反射 \(\theta\) 下的 \(q=(\sigma-\theta\sigma)/2\)、\(r=(\sigma+\theta\sigma)/2\)，不是两份无条件独立 replica。给定实际 membership \(D\)，FSC14、FSC16–20 识别两个 canonical free FK kernels 及其 independent fair complete-component signs；这种独立性是 conditional on \(D\)，不是平均 \(D\) 后的独立。

Upper q、agreement HH/HP 的 exponent coupling 是 \(2\beta_c\)，agreement PP 是 \(\beta_c\)，原平面只计一次。FSC 对 \(\rho\)-几乎处处的实际 \(D\) 给每个 active FK component 有限；不要求所有 deterministic \(D\) 都有该性质，也未断言 site-induced membership domains 全部有限。新的 source law 由原几何 law 的非负密度构成，所以旧几乎处处结论足够。

Fair coloring 与反射给
\[
\mathbb B(x\stackrel q\longleftrightarrow y)
=\mu(q_xq_y)
=\tfrac12\{G(x,y)-G(x,\theta y)\},
\qquad 0\le\mu(q_xq_y)\le\tfrac12G(x,y).
\]
特别是 repeated mark 有 \(\mu(q_x^2)=(1-G(x,\theta x))/2\)，不是概率一；absent q site 不被虚构为自己的 connected vertex。非负有限非零 source \(w\) 及原有限能量给 \(z_w=\mu Q_w^2>0\)：保留一个正系数的 diagonal term 即足够。

FCS17 的
\[
\pi_w(C)=\frac{W_C^2}{z_w}\mathbb B(E_C),\qquad
W_C=\sum_{x\in C}w_x,\qquad \sum_C\pi_w(C)=1
\]
保留全局 denominator \(z_w\)。所有 \(E_C\) 本身不构成 unmarked geometry 的互斥分割；固定两个 active connected marks 后，只有一个完整 finite \(C\) 包含二者，这才是后面求和的依据。FCS 的固定 source 外体积极限、每个 fixed finite component 的 cylinder passage、countable mass one 与 complete-component total-variation passage 均在改变 mesh 前完成；MSC 没有加入未付的统一 reveal radius。

## 4. 精确 marked energy 与容量定义：MSC6–9

正质量 \(C\) 有 \(W_C>0\)，
\[
A_C=C\cap S_w,\qquad \nu_C(x)=w_x\mathbf1_C(x)/W_C
\]
是 source portion 上的概率测度。它不是 full-cluster counting/volume measure。FCS 两个 ordered marks 在给定 \(C\) 后恰服从 \(\nu_C\otimes\nu_C\)，包括相同 marks。

对任何非负 kernel，先乘 \(\pi_w(C)\) 再求和时 \(W_C^2\) 精确抵消。Tonelli 和上一节固定 connected pair 的唯一 complete component 给
\[
E_{\pi_w}\sum_{x,y}\nu_C(x)\nu_C(y)K(x,y)
=\frac1{z_w}\sum_{x,y\in S_w}w_xw_yK(x,y)\mu(q_xq_y).
\]
这正是 MSC7。没有把 \(E_C\) 错当整体 partition，没有隐藏源 tilt 的第二个 normalizer，也没有把 complete \(C\) 改成任意路径。有限 support 避免无关零系数；允许 \(K=+\infty\) 的非负扩展按非负积分约定解释。Signed \(w\) 不定义这里的概率 marking，作者没有作该延伸。

MSC8 定义的 lattice capacity 明确使用 regularized kernel \((1+|x-y|)^{-s}\) 和 probability measures；diagonal 是 1。对 finite nonempty \(A\)，energy 在 compact simplex 上连续，minimum attained，并有
\[
(1+\operatorname{diam}A)^{-s}\le{\cal E}_s(\nu),\qquad
{\cal E}_s(\nu)\ge\sum_x\nu(x)^2\ge |A|^{-1}.
\]
再以 point mass 作候选，得到
\[
1\le\operatorname{Cap}_s(A)
\le\min\{|A|,(1+\operatorname{diam}A)^s\},\qquad
\operatorname{Cap}_s(A_C)^{-1}\le{\cal E}_s(\nu_C).
\]
各方向正确，且不需 kernel matrix 的 positive definiteness。扩大集合使 admissible simplex 变大，故 capacity 只能增大；因此 source portion 的下界可传给 full \(C\)，但其固定 compact upper bound 不能传给 full \(C\) 的远方 excursion。

## 5. H2、原 normalization 与正 denominator：MSC10–13

MSC 固定 \(c>0\)、\(\Delta\in(1/2,1)\)，保持 \(ca^{3-\Delta}\) 的纯幂归一化和所有正实数 meshes 的 H2：
\[
\mu[\Phi_a(g)\Phi_a(h)]\longrightarrow
\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv.
\]
这与 BS §2 / PK4 相同，Riesz 核的常数已由所选 \(c\) 吸收，不应在极限右端再乘 \(c^2\)。MSC 另把 envelope \(E_\Delta\) 显示出来。已读 BS16 确实在 H2 下通过 off-diagonal locally uniform limit、取 \(a=|x|^{-1}\) 得该 envelope；这里仍然明确地把 H2/该幂界当条件输入，没有把它们变成无条件原 critical theorem，也没有加 Gaussian G。

固定非负非零 \(f\in C_c^\infty(\{u_1>0\})\)，其 compact support \(K\) 离平面严格为正，并含一个 \(f>0\) 的开球。小 real mesh 的 nearest-lattice rounding 在该球内，故每个足够小 \(a\) 的 \(S_a\) 都非空。这里不是只对某个整数 mesh 子列作定义。

精确 \(Q_{w_a}=(\Phi_a(f)-\Phi_a(\theta f))/2\) 和 H2 给
\[
z_a\longrightarrow z
=\tfrac12[Q(f,f)-Q(f,\theta f)]>0.
\]
对上半空间的 \(u,v\)，
\(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\)。因此积分核差在 source 的正质量区域严格为正；近对角 singularity 在 \(2\Delta<3\) 可积，reflection term 因离平面为正而无奇点。可固定 \(a_0\le1\)，使所有 \(0<a\le a_0\) 有 \(z_a\ge z/2\)。这付了后续统一 denominator；不能用未归一化 pair count 略过该步骤。

## 6. 完整 shell、Markov 方向与未编号 endpoint：MSC14–17

三维 unit annulus 的 lattice site count 为 \(O((j+1)^2)\)，包括 central site。对 \(p<3\)，求和 \((j+1)^{2-p}\) 得 \((1+R)^{3-p}\)。又有 \(\#S_a=O(a^{-3})\)、\(w_{a,x}\le c\|f\|_\infty a^{3-\Delta}\)、source 内距离不超过 \(D_K/a\)。把 exact MSC7、\(\mu(q_xq_y)\le G(x,y)/2\) 与 \(E_\Delta\) 合并，对
\[
0<s<d_*:=3-2\Delta
\]
得到
\[
E_{\pi_a}{\cal E}_s(\nu_C)
\le\frac{B}{z_a}a^{3-2\Delta}
       (1+D_K/a)^{3-s-2\Delta}
=\frac{B}{z_a}a^s(a+D_K)^{3-s-2\Delta}
\le C_sa^s.
\]
所以 \(E\operatorname{Cap}_s(A_C)^{-1}\le C_sa^s\)。幂次、\(1/2\) 的来源和 source volume 都正确。Diagonal contribution 的 unnormalized bound 是 \(O(a^{3-2\Delta})\)，乘 \(a^{-s}\) 后在 strict range 消失；没有丢 diagonal。要求 \(s+2\Delta<3\) 的是完整 shell，而不只是 diagonal。

令 \(X_C=a^s\operatorname{Cap}_s(A_C)>0\)，则 \(EX_C^{-1}\le C_s\)。事件 \(X_C\le\varepsilon\) 等同于 \(X_C^{-1}\ge1/\varepsilon\)，故
\[
\pi_a\{X_C\le\varepsilon\}\le\min\{1,C_s\varepsilon\}.
\]
这是 Markov 用在倒数上，方向正确；不是把均值上界错误转为容量上尾或均值下界的概率结论。另由 \(aA_C\subset K\) 有 \(X_C\le(a+D_K)^s\)。从而 scaled capacity uniformly bounded away from zero in probability 的精确含义就是 MSC15 的 tail estimate；不宣称每条 realization 有一个不随机的正下界。

已单独核未编号 endpoint：当 \(s=d_*\) 时，shell exponent 为 3，harmonic sum 给 \(\log(2+D_K/a)\le C_K\log(2/a)\)。于是
\[
E\operatorname{Cap}_{d_*}(A_C)^{-1}
\le Ca^{d_*}\log(2/a),
\]
\[
\pi_a\left\{a^{d_*}\operatorname{Cap}_{d_*}(A_C)
\le\frac{\varepsilon}{\log(2/a)}\right\}
\le\min\{1,C\varepsilon\}.
\]
这个 log 放在正确的一侧；它没有给 endpoint 的 uniform expected continuum energy。常数在每个 fixed \(s,f,c,\Delta\) 下对 small real \(a\) 一致，但不要求对 \(s\uparrow d_*\)、改变 source 或增大 source size 一致。

## 7. 随机测度的 law compactness 与 singular-kernel passage：MSC18–25

\(\nu_a=\sum_x\nu_C(x)\delta_{ax}\) 在每个 mesh 是固定 compact \(K\) 上的 probability measure。Complete components 是可数个 finite sets，mark map 因而可测。Compact metric \(K\) 使 \({\cal P}(K)\) compact metrizable，故这些 random measures 的 **laws** 有弱收敛子列。不同 meshes 无需预先放在同一 probability space；作者没有把 compactness 当 pathwise convergence。

Finite-mesh measure 是 atomic，未正则的 \(I_s(\nu_a)\) 确为无穷。正确精确 scaling 是
\[
I_{s,a}(\nu_a)
=\iint(a+|u-v|)^{-s}\nu_a(du)\nu_a(dv)
=a^{-s}{\cal E}_s(\nu_C),
\qquad EI_{s,a}(\nu_a)\le C_s.
\]
保持截断 \(L\) 固定，\(\varphi_{s,L}(r)=\min\{L,r^{-s}\}\)、\(\varphi_{s,L}(0)=L\) 连续且 Lipschitz；常数 \(sL^{1+1/s}\) 来自截断点 \(r=L^{-1/s}\) 后的最大导数。因此
\[
\varphi_{s,L}(r)\le(a+r)^{-s}+sL^{1+1/s}a
\]
对包括 \(r=0\) 的全部 \(r\ge0\) 有效。这个误差处理了 atomic diagonal，不能改成未经证明的直接 kernel monotonicity 比较。

Bounded continuous kernel 在 \(K\times K\) 上可用 finite sums \(g(u)h(v)\) 一致逼近，故
\(F_{s,L}(\eta)=\iint\varphi_{s,L}(|u-v|)\eta(du)\eta(dv)\)
是 \({\cal P}(K)\) 上 bounded continuous function。沿任一 law-convergent subsequence，
\[
EF_{s,L}(\nu)=\lim_n EF_{s,L}(\nu_{a_n})
\le\limsup_n(C_s+sL^{1+1/s}a_n)=C_s.
\]
先 \(n\to\infty\)，后 \(L\uparrow\infty\)，两层 monotone convergence 给 \(EI_s(\nu)\le C_s\)。该 proof 适用于每个 possible subsequential law；不要求 law 唯一，没有偷用 bulk field convergence、Gaussianity 或 unbounded collision kernel 的弱连续性。

## 8. Finite energy 到 dimension 的全部方向：MSC26–29

有限 \(I_s(\eta)\) 先排除 atoms：质量 \(b>0\) 的 atom 使每个截断能量至少 \(Lb^2\)。Tonelli 再给 potential \(U_s^\eta\) 对 \(\eta\) 可积；某个 finite \(M\) 的 Borel sublevel set
\[
E_M=\{u\in\operatorname{supp}\eta:U_s^\eta(u)\le M\}
\]
有正质量。取限制测度 \(\eta_M\)。若 closed set \(V\) 的正 diameter 为 \(r\)，且 \(u\in V\cap E_M\)，则 \(V\) 内的每点距 \(u\) 至多 \(r\)，所以
\[
\eta_M(V)\le\eta(V)\le r^sU_s^\eta(u)\le Mr^s.
\]
不交 \(E_M\) 时限制质量为零；diameter 为零时由 nonatomicity 也为零。这两个边界情形已付清。

任意 countable cover 可先取 closures，diameter 不变并获得 Borel sets。它们仍覆盖 \(E_M\)，从而
\[
0<\eta(E_M)\le\sum_j\eta_M(\overline V_j)
\le M\sum_j(\operatorname{diam}V_j)^s.
\]
对 diameter 限制的 covers 取 infimum，再让其最大 diameter 趋零，确得
\({\cal H}^s(E_M)\ge\eta(E_M)/M>0\)；
于是 \(\dim_{\rm H}\operatorname{supp}\eta\ge s\)。这是所需的一侧，不依赖 converse Frostman，也不把“至少 \(s\)”写成未经证明的“严格大于 \(s\)”。

对 limiting random \(\nu\) 的每个 rational \(s\in(0,d_*)\)，MSC21 给 finite energy 的 full-probability event。只对这可数族取交，得到一个 common event，其 support dimension 至少所有这些 rational，故至少 \(d_*\)。再对任意 real \(s<d_*\) 选 rational \(t\in(s,d_*)\)，利用 \(r^{-s}\le1+r^{-t}\)，可在同一个 event 上得 \(I_s(\nu)<\infty\)。没有对不可数个单独 null sets 直接作交，也没有宣称 \(I_{d_*}\) 有限。

Support 是 compact；probability measure \(\nu\) 本身是 continuum variational capacity 的 admissible test measure，所以 \(\operatorname{Cap}^{\rm R}_s(\operatorname{supp}\nu)\ge I_s(\nu)^{-1}>0\)。这里 \(I_s>0\)，例如 compact diameter 对 kernel 给正下界；该 statement 不是 random finite-mesh capacities 的收敛定理。

## 9. 指数窗口、几何对象和真正未付响应：MSC30

\(\Delta\in(1/2,1)\) 给 \(d_*\in(1,2)\)，所以 \(s=1\) 始终在 strict range；\(s=2\Delta\) 在 strict range 当且仅当 \(\Delta<3/4\)。在 \(\Delta=3/4\) 可用已单列的 finite-mesh logarithm，但不能据此宣称 \(I_{2\Delta}\) 有限。CWR 的另一窄窗口与本稿无关。

Source portion 的 capacity 比 diameter alone 多给了量化 spread：两个 macroscopic-separated lattice vertices 的 diameter 在缩放后不小，但其 scaled capacity 至多 \(2a^s\to0\)。MSC 是从 actual connected-pair marking 计算 energy 后得到容量，未把“长路径”本身当容量证明。结论也不把 \(\nu_C\) 换成 full-cluster volume measure，不识别整个 FK topology、joint q/r continuum law 或原 spin field。Subsequential limits 可以不唯一。

FCS 的 response 仍是原模型中的差：
\[
\frac{B_W}{2z_w}=E_{\pi_w}d_W(C)-E_{\pi_w}c_W(C),
\qquad d_W(C)\ge0,\quad c_W(C)\ge0.
\]
FCS 全文已读的 finite crossing-edge calculation 与 infinite finite-modification passage 表明，第二项是**实际 hole-plus-positive-reflection-edge law** 的 compensation。MSC 没有给 variational capacity 到该差的正下界，没有 pointwise \(d_W\ge c_W\)，也没有 uniform positive lost-plane-connection probability。Capacity good event 不能自动允许丢掉 compensation、截取有利的差项，或替换真实 marked prior。

因此它证明了一个条件 geometric interface，未排除 Gaussian branch，未建立原 H2 或 critical exponent，未建立所有 real meshes 的 non-Gaussian field/moment/OS/clustering/Möbius/SCT conjunction。完整原目标保持 **OPEN**。

## 10. 极限次序、贡献边界及审查结论

已核次序为：既有 FCS 先在 fixed source 完成原 outer free-volume 与 complete-component law；每个 finite mesh 再使用 exact energy identity；small real meshes 在 fixed \(s,f,c,\Delta\) 下由 H2 支付 denominator；random-measure laws 的任意子列在 fixed truncation 下取极限，然后提高 truncation；最后对 countable rational exponents 取 common event。未隐藏 growing radius、额外 selector density、joint coupling 或 endpoint uniformity。

Classic energy/capacity/dimension 方法已有原书归属；新对象的 unit-specific 内容是它在实际 FCS complete-component source law 下的精确校准、conditional finite-mesh costs 与所有 subsequential mark-measure laws 的结论。作者 handoff 明确推迟的 continuum second-intensity 或 non-determinism 方向不属于冻结对象，本审稿未审核或补入它。root 与 audit_020 是形成者，本人的旧 DBM/CWR 形成及 FQE review 角色如 §1 披露，均不改变本轮资格或增添票数。

**最终结论：PASS，无必须修改项。** 可保持 main 冻结，进入作者实际全文读取本审稿后追加准确接受或具体异议的步骤。该作者读取/接受尚不是本审稿声称已发生的事件。只读了旧稿并核它作为前件的适用范围，不等于给这些旧稿的全部当前证明重新投票。

## 11. 正式冻结和文件外报告

本审稿写成后须实际全文读回，并在文件外报告 bytes/LF/git blob/SHA256；正式冻结身份不自包含。读回后还须核 MSC main 与审前 handoff 仍是 §1 的两个对象。此审稿不改作者对象，不操作 Git publication、Forum 或 human-directed message；无数学程序、模拟、枚举、CAS、formal checker 或旧测试运行。后续作者接受只能由实际读完本审稿后的新记录承担。
