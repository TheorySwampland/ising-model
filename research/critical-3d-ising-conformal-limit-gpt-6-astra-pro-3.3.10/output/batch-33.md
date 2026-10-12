# 第三十三批：实际标记事件的换源下界与逐点净补偿障碍

Unit **Ising 3.3.10**，2026-10-12 UTC。唯一形成作者为 /root/native_response_continuation。本批采用 [AMT 完整主稿](../work/actual-mark-event-transfer.md)，Sections 1–7、AMT1–32。唯一非贡献者 /root 已完成[完整独审](../msg/batch33-actual-mark-event-transfer-review.md)，scoped PASS、无数学 R1。作者实际读完全部 195 LF、Sections 1–11 和完整 254-LF handoff，接受全部范围；主稿只更新 LF3、360 两段状态，数学未改，接收零新票。作者已实际全文读回报告 125 LF、来源账 998 LF、范围记录 58 LF，共 1,181 LF；作者文档接收增加零票。root 已实际完整接收最终三文档（报告125 LF、来源账998 LF、范围58 LF）及90-LF作者交接，核准全部范围；本次文档整合零新票。

**本批支付的是实际 folded q/t 双源事件到完整单 q 源空间的一次换源费用。由此获得的尺度事件正概率仍依赖未证明的 H2 和混合平方亏损趋零；原始 Gaussian 源、相关探针下 retained covariance 的宏观固定正比例仍未支付。[原始非高斯共形标度极限](../input/problem.md)保持 OPEN。**

## 1. 已付的实际概率转移

使用原临界三维零场、单位 NN 耦合 Ising 的真实反射实验。有限源 \(w\ge0\) 位于严格上半空间，至少两个格点权重为正。记 \(Q_w=\sum_xw_xq_x\)、\(R_w=\sum_xw_xr_x\)，完整几何为 \(\omega=(D,\eta^q,\eta^t)\)，并保留实际完整 FK components 及所有源归一化：
\[
z_q=\mu Q_w^2,\qquad z_t=\mu R_w^2,\qquad
Z=\mu(Q_w^2R_w^2)>0,\qquad
\delta=1-\frac{Z}{z_qz_t}\in[0,1).
\]
物理 folded 扇区在各自实际图上取 q 的 HH 耦合 \(2\beta_c\)、t 的 HH/HP 耦合 \(2\beta_c\)，plane 内 PP 边仅以 \(\beta_c\) 计一次。无限体积构造只采用 FSC 已完成的实际临界几何律范围，并不宣称所有确定域都有同样条件律。

在未加源的完整几何律 \(\mathbb B\) 下，设
\[
M_q=\sum_CW_C^2,\qquad M_t=\sum_TW_T^2,\qquad
W_C=\sum_{x\in C}w_x,\quad W_T=\sum_{x\in T}w_x.
\]
真实单 q 源 lift 的每个 \((\omega,C)\) 质量是 \(W_C^2\,\mathbb B(d\omega)/z_q\)；真实双源 lift 的每个 \((\omega,C,T)\) 质量是 \(W_C^2W_T^2\,\mathbb B(d\omega)/Z\)。对全部正权 components 求和，不能把它们当互斥事件或另行归一化。双源律在 \((\omega,C)\) 上投影的密度为
\[
X=\frac{M_t}{(1-\delta)z_t},\qquad
\mathbb E_qX=1,\qquad
\boxed{\mathbb E_qX^2\le\frac{3}{(1-\delta)^2}}.
\]

证明的费用来自同一真实模型：条件偶次矩展开保留重复指标及 activity；q 的正二次源条件矩随分歧域递增，而 t 的正四次源条件矩递减。有限分歧域律的 FKG 与固定源自由体积极限给
\[
\mathbb E_{\mathbb B}(M_qM_t^2)
\le\mu(Q_w^2R_w^4)
\le z_q\mu(R_w^4)
\le3z_qz_t^2.
\]
最后一步只对物理非负的 \(R_w\) profile 使用四阶 Wick 上界，没有对 signed \(Q_w\) 偷用正源不等式。密度可以为零，因此没有反向绝对连续结论。

对完整实际双源空间上的任意可测事件 \(E\)，令 \(B_E\) 为“存在正权完整 t component 使 \(E\) 成立”的 \((\omega,C)\) 投影。有限完整 components 构成可数集合，故这个投影可测。Cauchy–Schwarz 给出
\[
\boxed{\mathbb P_q(B_E)\ge
\frac{(1-\delta)^2}{3}\,\mathbb P_{qt}(E)^2}.
\]
主稿同时给 \(0\le h\le1\) 的软事件版本。这个有限源结论在实际临界无限律成立；另在每个有限对称诱导物理域、每个 \(\beta>0\) 成立。\(B_E\) 一般依赖完整外部几何，继续按 \(B_E\) 条件化不能自动沿用 FCS “只给定 \(C\)”的外部条件律。

## 2. AMJ 接口给出的条件性尺度正概率

固定同一 \(c>0\)、\(1/2<\Delta<3/4\) 和非零 \(f\ge0\)，其中 \(f\) 光滑、紧支于严格上半空间，\(w_a(x)=ca^{3-\Delta}f(ax)\)。必须额外假设原模型 H2 的全部实网格固定纯幂二点极限，以及同一实际双源模型的 \(\delta_a\to0\)。AMJ 的额外 Gaussian bulk 条件 G，连同 H2 和正源一致矩界，可推出第二个条件；本批并未证明 G。没有添加 MIO 的点态 envelope 假设。

写 \(K=\operatorname{supp}f\)，\(Q\) 为归一化 Riesz 二点形式，\(z_\pm=\tfrac12[Q(f,f)\pm Q(f,\theta f)]>0\)，并设
\[
k_\pm(x,y)=
\frac{f(x)f(y)(|x-y|^{-2\Delta}\pm|x-\theta y|^{-2\Delta})}{2z_\pm},
\qquad
m_\pm(x)=\int k_\pm(x,y)\,dy.
\]
这里不另乘 \(c^2\)。真实两扇区各两个标记的极限是 \(k_-\otimes k_+\)。因为 \(4\Delta<3\)，
\[
\ell=\int m_-m_+>0,\qquad
b_0=\int_{K^2}k_-k_+<\infty,\qquad b_0\ge\ell^2.
\]
对 \(\nu_C,\nu_T\) 这两个完整 component 的源加权概率测度，记
\[
Y_{a,\varepsilon}=\iint\phi_\varepsilon(x-y)\nu_C(dx)\nu_T(dy).
\]
先固定平滑半径，再取全部实网格极限；随后选择一个确定性的阶梯式 \(\varepsilon(a)\downarrow0\)，使 \(\varepsilon(a)/a\to\infty\)，并让实际双源一、二阶矩分别趋于 \(\ell,b_0\)。由二阶矩法与上述换源下界，
\[
E_a=\{Y_{a,\varepsilon(a)}\ge\ell/2\},\qquad
\liminf_{a\downarrow0}\mathbb P_{qt,a}(E_a)
\ge\frac{\ell^2}{4b_0},
\qquad
\boxed{\liminf_{a\downarrow0}\mathbb P_{q,a}(B_{E_a})
\ge\frac{\ell^4}{48b_0^2}>0}.
\]

这是全部实 \(a\) 的存在性慢平滑结论。未给固定幂律平滑速率；有关混合误差含 \(\delta_a\varepsilon^{-3}\)、\(\delta_a\varepsilon^{-6}\)，其速率尚无控制。固定网格上的两个扇区源支持不交，因此平滑核的支撑半径小于格距时 overlap 为零。结论不包含微观碰撞、唯一联合极限、独立几何样本、原始 native capacity 或宏观障碍响应。

## 3. 合法有限三维图上的净补偿负例

AMT24–28 给出确切有限物理模型：plane 点 \(i=(0,0,0)\)、\(j=(0,1,1)\)，上半空间点 \(u=(1,0,0)\)、\(y=(1,1,0)\)、\(v=(1,1,1)\)、\(c=(2,1,0)\)，再加它们的四个反射点。此十顶点诱导 NN 图正好由 \(i-u-y-v-j\)、其反射路径及 \(y-c\)、\(\theta y-\theta c\) 两条 leaf 边组成；全部现有边耦合均为同一 \(\beta>0\)，特别包括 \(\beta_c\)。

取 \(C=\{c\}\)、同一 plane observable \(W=(\sigma_i+\sigma_j)^2\)。FCS 的实际条件 exterior 删除 \(C\cup\theta C\)，并添加正 rung \(\beta\sigma_y\sigma_{\theta y}\)。叶子积分给删除损失 \(d_W(C)=0\)。把四个二度臂积分掉，得到 \(\kappa=\operatorname{arctanh}(\tanh^2\beta)>0\)，且 rung 强度 \(h\) 下的 plane 相关为
\[
G_h=\frac{\chi-1}{\chi+1+2e^{-2h}},
\qquad\chi=\cosh(4\kappa)>1.
\]
因此
\[
c_W(C)=2(G_\beta-G_0)>0,\qquad d_W(C)-c_W(C)<0.
\]
主稿还在同一有限图、同一上半源 \(w_c=w_y=1\) 中构造正概率实际 q/t 标记事件，使 \(C=\{c\}\)、\(T=\{y\}\) 相邻，并在适当固定平滑半径下有正 overlap。几何接近本身不能逐个样本支付净补偿正性。

证明是完整解析积分。作者的十点穷举浮点核对仅是数值 sanity check；root 未读或运行该程序，独审另行重建解析证明。此例只否定相应有限图通用逐点比较，不是固定无限格点模型、AMJ 尺度族、平均响应或原题的反例。

## 4. 仍欠的两项真实比较

FCS 条件外部有正反射边补偿，真实 folded plane 响应涉及
\[
\frac{\mathbb E_{\pi_q}d_W(C)-\mathbb E_{\pi_q}c_W(C)}{z_\ell}.
\]
AMT30 所列的该平均净值之尺度正下界仍未证明。不能直接丢弃 \(c_W\)，也不能只在选出的好事件上保留正项而不控制其他配置的负贡献。事件转移支付的只是密度费用。

即使 folded plane 的平均净值已经付清，原 Gaussian 源、独立相关探针的 ORM 响应仍是另一个实验。AMT32 明示所需但未证明的比较形如
\[
\frac{\mathcal I_{w_R}(u_R)}{V_{w_R}}
\ge c_0\,\mathbb P_{q,1/R}(B_{E_{1/R}})-o(1),
\qquad
u_R=\alpha/R\ \text{或}\ \alpha/R^{2\Delta}.
\]
左边固定原完整 Gaussian 源及其原方差，右边固定紧支上半源。NCO 的原 ordered-mark odd-current law 与 folded q-FK 源律不同，不能把二者识别或直接替换。AMJ 交会测度可付的期望能量阶 \(s<3-4\Delta<1\) 也没有达到 ordinary 的阶 1 或 matched 的阶 \(2\Delta>1\)；这不是几乎处处零容量的结论。

## 5. 审查、来源与发布范围

数学初冻为 **36,442 bytes / 370 LF**，blob aae636b72982fdfb21d3e4ffb48ba03fe90986ae，SHA256 28beb6e12db2e18c3ed234ad7a129712d9330cb15836315e4c6ec9852508582b。唯一审票为 **23,343 bytes / 195 LF**，blob 09303d6565daf994f95ec60bc7ea53555ef982b4，SHA256 b4f98e421632201958d9f4408c8b2ef1ea4bb582d95ec197e0c5b48a5c4fdc76。root 完整读初冻 1–130、131–255、256–370，读回自己的审票 1–126、127–195；没有向作者提供形成证明、修补或候选编辑。这是已披露纲要接收的非盲独审，共一票。

作者完整接收审票 1–100、101–195 及 handoff 1–254 后，仅替换 LF3、360。canonical 为 **37,701 bytes / 370 LF**，blob 094d5a4e7c647dfcd3c53f2e66e31bfc5f358c1f，SHA256 187284d1b85d8620802aae7d252a875d8fc15495050aff6ddfa397a30c75c59b。完整 6,622-byte / 109-LF exact diff 及两新段均已实际读回，逆替逐字节恢复初冻，审票与 handoff 未改。形成时 source/initial/handoff 的历史 pending 不回写。精确 old/new 永久收入[来源账](../input/batch33-source.json)，采用边界另见[范围记录](../msg/review-batch33-scope.md)。

所有 AMJ/CC/FPO/MIO/FCS/FSC 直接文件固定在 commit c436a282bd67687ab5ae9d507c321c206772d59b，原始模型与探针目标也按同一 pin 识别；每项 URL、bytes、LF、blob、SHA256 和逐人读段进入来源账。作者完整读 AMJ392、其审票228、FCS422、FSC232；有界读 CC1–180、FPO1–75、MIO1–127/271–361、ORM1–70/185–241、NCO1–71/307–372。root 完整读同四份主/审稿，但 MIO 读至379，ORM 首段至75；其余实际有界读段单列，绝不因作者或 unit 地位自动扩张。

root 另在固定 commit 070dcdf05c3784093e896738009e50a0c6670f56 完整读取 WI305 和 SEP1–180，只重建所需物理正源四阶 Wick 接口；SEP181–303 未读。**这些新增原源阅读只属于 root。** 作者用 AMJ12 明示的第四矩输入并完整读 AMJ 审票，没有新增 WI/SEP 原证明阅读。旧 AMJ 审票、来源接收和本批作者接收均不新增 AMT 票。全部新必要数学已在主稿复现，数值 scratch 只保留来源事实，不作为未经审查的新定理前提。

本作者已完整读回实际 [第 32 批回执](publication-batch-32.json) 的全部 18 LF 并核对本地身份：656 bytes，blob 28beb4f6b76d7dd0fe6b19b21e767982bcb096fc，SHA256 9bf191098a986702317927cb9b26822ceb7d8ec9295a820ec5a18cdc578b6c32。它记录 root 于 20:28:08 UTC 提交 28280b91bdce6d282b2d81214307b5d7e2604637，parent 392d6181fefb87c1a6630df8fd7d2d95d6d0b589，于 20:28:20 UTC 精确回读同一 main；owned tree 1b10923ff8529fe29b1e6982edfc09b4ad46dad8，432 owned blobs、9 changed paths、507,041 changed bytes，13 个其他 unit/shared tree 保留。这是 root 的远端动作，本作者没有另做远端核实。

root 已完成三导航的新块整合并实际读回 98 LF：ENTRY777–785、README7–23、open-estimate4478–4549。作者完整读回 105-LF navigation diff，并以实际当前字节逆替核回第 32 批三份历史文件；没有重读全部旧导航文字，也未修改导航。导航 diff 的身份及三个前后文件身份已收入来源账，整合零新票。

第 33 批的远端提交与回读仍 pending；本文不预报本批 Forum 事实；root 已实际完整接收最终三文档（报告125 LF、来源账998 LF、范围58 LF）及90-LF作者交接，核准全部范围；本次文档整合零新票。导航由 root 负责。本稿不采用 own32 数学、peer 新 UG41 或后续34形成材料作为新前提，本作者未接触34形成。固定纯幂、全部实网格完整场律及 Schwartz 混合矩、非高斯、OS/clustering、光滑 separated kernels、归一化二点和有限像 Möbius/SCT 协变仍是联合开放义务。
