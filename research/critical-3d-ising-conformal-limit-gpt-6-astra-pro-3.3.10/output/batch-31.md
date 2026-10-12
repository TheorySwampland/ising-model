# 第三十一批：实际障碍响应测度的局部正下分量

Unit **Ising 3.3.10**，2026-10-12 UTC。形成作者兼整理者 `/root/batch25_integration`。本批采用 [LOR 完整主稿](../work/local-obstacle-response-floor.md)，351 LF、Sections 1–9、LOR1–37。唯一非贡献者 `/root/native_response_continuation` 已完成[完整独审](../msg/batch31-local-obstacle-response-review.md)，给出 scoped PASS、无数学 R1；作者已实际完整读取全部 235 LF、Sections 1–12，接受全部范围，仅更新两处主稿状态。root 已实际全文接收初冻主稿及两份初冻记录，这属于后续整合，增加零票；root 已实际完整接收本批报告 96 LF、来源账 465 LF、范围记录 51 LF，共 612 LF，以及导航新增 117 LF；整合增加零票。

**本批证明一项实际局部下界，并把它接入 ORM 的真实响应测度。整个测度的绝对连续性和所需宏观固定正比例仍未证明；[原始非高斯共形标度极限问题](../input/problem.md)仍为 OPEN。**

## 1. 保留实际模型与源归一化的结论

始终使用原三维零场、单位 NN 耦合 Ising 的 \(\beta_c\)。中间图只删除或恢复原 NN 边，各条现有边仍为 \(\beta_c\)，每一步使用自身归一化的 free FK 律。固定非负非零 \(w\in\ell^1\)，原完整方差为 \(V_w>0\)。独立探针满足 ORM 的精确假设：对称、非负、平移不变核 \(k\)，有限限制严格正定，\(\gamma=k(0)\in(0,\infty)\)，以及对每个 \(u\ge0\)、每个有限 \(E\) 另行成立的实际障碍边际

\[
P(\mathcal O^u\cap E=\varnothing)=e^{-u\operatorname{cap}_k(E)}.
\]

容量仍为非负概率荷的最小能量之倒数。固定 \(e=e_1\)，令

\[
c_3=\operatorname{cap}_k(\{-e,0,e\}),\quad
\kappa_k=c_3-\operatorname{cap}_k(\{-e,e\})\ge0,\quad
\mathcal L_e(w)=\sum_b w_{b-e}w_{b+e},\quad
c_\beta=\frac{2\tanh^2(\beta_c)e^{-12\beta_c}}{1+\tanh^2(\beta_c)}.
\]

LOR5–6 的结论是 Borel 测度下界及其积分：

\[
\boxed{d\mathcal I_w(u)\ge
c_\beta\kappa_k\mathcal L_e(w)e^{-u c_3}\,du},\qquad
1-A_w(u)\ge\frac{\mathcal I_w(u)}{V_w}
\ge\frac{c_\beta\kappa_k}{c_3}(1-e^{-u c_3})
\frac{\mathcal L_e(w)}{V_w}.
\]

\(\mathcal I_w\) 是 ORM 已构造的实际 retained-endpoint Stieltjes 响应，不换源、不换 vacuum，也不另造响应过程。当 \(\kappa_k\mathcal L_e(w)>0\) 时，每个正长度强度区间得到正质量。一般核或源的相应系数可为零，结论保留零下界。

## 2. 从单边实际 FK 到相关跳跃的证明

peer PM36 的 **PM18–20** 已给出单边 direct-merge 项。对当前图 \(H\) 与缺边 \(f=\{a,b\}\)，固定当前保留源 \(z\)，设 \(g=\varphi_H(a\leftrightarrow b)\)，则

\[
F_f^H(z)=\frac{2t}{1+tg}
\varphi_H[M_z(C_a)M_z(C_b);a\not\leftrightarrow b],\qquad t=\tanh\beta_c.
\]

它不大于实际增边方差增量；差值是系数 \(t/(1+tg)\) 乘以两个递增 FK 可观测量的协方差，故非负。LOR 重新写出推导并明确给予 PM 既有成果署名，不把这个单边公式计作新定理。

对当前有限诱导域 \(D\) 的真实跳跃 \(T\)，令 \(B=D\cap T\)、\(C=D\setminus T\)，始终固定 \(z=w\mathbf1_C\)。初始图只有 \(C\) 内部边，\(B\) 为零源孤立点；最后恢复全部 incident-to-\(B\) 原边。逐步方差增量望远镜相消，给出 direct-merge 总和不超过真实 retained loss。

新次序逐个处理所有 \(b\in B\) 且 \(b-e,b+e\in C\) 的中心：先恢复 \(b-e\) 到 \(b\)，紧接着恢复 \(b\) 到 \(b+e\)，其余缺边最后才恢复。选中边互不重复，每个中心轮到自己时仍孤立。第一条 pendant edge 在实际 FK 中为独立 Bernoulli \(t\)。原 NN 图最大度数六，单边条件闭合概率至少 \(e^{-2\beta_c}\)，故两保留邻点在该步旧图中不连通的概率至少 \(e^{-12\beta_c}\)。第二条边因此支付至少 \(c_\beta w_{b-e}w_{b+e}\)。空域、零保留源和无可用中心均给零和，不作除法。

窗口 \(J_N\) 中的真实 trace rates \(\nu_N(T)\) 总和为 \(\operatorname{cap}_k(J_N)\)，不归一成非空跳跃概率。中心命中而两端避免的速率恰为

\[
\sum_{T:b\in T,\ b-e,b+e\notin T}\nu_N(T)=\kappa_k.
\]

当前域保留整个三点集的概率是 \(e^{-u c_3}\)，故有限实际响应密度至少为 \(c_\beta\kappa_k e^{-u c_3}\mathcal L_{e,N}(w)\)。这一步不假设障碍各点独立。先在固定有限强度区间积分，再使用 ORM 的确切误差

\[
\sup_{u\le U}|\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
\le(2+2U/\gamma)E_N(w),\quad
E_N(w)=2\|w\|_1\sum_{x\notin J_N}w_x+
4\|w\|_1\sum_{x\in J_N}w_xm_N^+(x)\to0.
\]

令 \(N\to\infty\) 后得到每个区间上的质量下界；从 \(\mathcal I_w\) 减去该显式连续原函数仍为非减函数，遂得完整测度次序。没有交换导数与体积极限，没有声称整个测度绝对连续，也没有重复扣除 endpoint fee。

## 3. 容量严格性、原格点例子与宏观限制

设 \(r=k(e)\)、\(q=k(2e)\)、\(a_k=\gamma+q\)。对称三点概率荷可写成 \(((1-y)/2,y,(1-y)/2)\)，在 \(0\le y\le1\) 上直接最小化二次能量得到

\[
\kappa_k=\frac{[a_k-2r]_+^2}{a_k(\gamma a_k-2r^2)}.
\]

这保留中心荷为零的分支。对普通 \((-\Delta)^{-1}\) 或固定 \(1<p<3/2\)、\(s=(3-p)/2\) 的 fractional \((-\Delta)^{-s}\) 探针，实际全空间生成元满足 \(Q_sk=\delta_0\)、有限总跳率和垂直方向正跳率；Fourier 可积性给 \(k(x)\to0\)。两端点的归一化势函数在外部调和并在无穷远趋零，最大值沿垂直射线传播的论证给 \(2k(e)<\gamma+k(2e)\)，因此 \(\kappa_k>0\)。这一严格性不单靠正定性，fractionalization 始终先于 killing。

LOR §7 另给原 cubic 模型中的明确比较。固定 \(w_{-e}w_e>0\)，取有限 \(O_n=J_n\setminus\{-e,e\}\)、\(z_n=w\mathbf1_{O_n^c}\)。先恢复穿过零点的两条边形成独立长度二路径，支付

\[
V_E(z_n)-V_{E\setminus K(O_n)}(z_n)\ge2t^2w_{-e}w_e>0.
\]

与此同时，MCD 的实际原 vacuum / fresh deleted FK raw minimum-matching 证书至多 \(C_\beta\|w\|_1^2/(1+|O_n|^{2/3})\to0\)。这是对特定证书统一正比例控制的否定，未否定原题，也未否定所有有限窗口方案。MCD 只用于此比较，不是 LOR 响应下界的前提。

对原完整 Gaussian、所有实 \(R\ge1\)，\(\mathcal L_e(w_R)=e^{-1/R^2}\sum_b e^{-|b|^2/R^2}\asymp R^3\)。但 \(\mathcal L_e(w_R)\le V_R\)，所以当前显式归一化下界至多 \(c_\beta\kappa_k u\)，对固定 \(\alpha>0\)，在所需 \(u_R=\alpha/R\) 或固定 fractional \(\alpha/R^p\) 下本身趋零。这个上界只作用于**已付的局部下界表达式**，不是实际响应的上界。长距离簇质量乘积、宏观 \(\delta\) 和 native amplitude 仍未控制。

## 4. 审查、来源与真实发布边界

初始数学冻结为 **30,767 bytes / 351 LF**，blob `b2c71d27ab26cc269eb4cf847e782b8d3cbc6485`，SHA256 `8a1872b9f9b7c90ea3232a1d4bd1eaf666f75073580e54ec1639b302172dc2ba`。唯一审票为 **28,601 bytes / 235 LF**，blob `c5bf7f1798f28f8fdf5f7f46a957ab9ea9186eec`。作者实际按 LF1–120、121–235 完整接收后，仅替换主稿 LF3、345；状态版为 **32,107 bytes / 351 LF**，blob `4b119c649a2a581c4566d3314da767842c053fee`。完整 exact old/new 永久进入来源账，反向替换逐字节恢复初冻；审票未变，两处新状态和 71-LF diff 也已实际完整读回。root 已实际全文读取初冻及 58-LF initial JSON、143-LF source JSON；初次组合返回中的截断通过单独补读 LF245–318 修复。作者接收与后续整合都不增加数学票。

作者 PM 先前全文 524 LF、本次新读 LF265–320；ORM 本次全文 255 LF；NCO 先前全文 462 LF、本次 LF53–67/251–311；FOC 既往整合完整主稿与审票、本次 LF1–110/147–176；MCD 本次全文 288 LF。唯一 reviewer 新读 PM LF1–70/265–320、ORM 全 255 LF、NCO LF53–67/251–311、FOC LF1–273、MCD LF1–78/222–268，其既往阅读和 MCD 作者身份另行归属；没有新增远端取回或 primary 全文审计。完整固定身份、逐人读深、审票及精确状态变化由[来源账](../input/batch31-source.json)永久记录，[范围记录](../msg/review-batch31-scope.md)界定采用范围。未扩大 ADS、CRSTV、Sznitman 或其他祖先的阅读，未采用 MS/AM、IID、IT 或未审后续候选作为 LOR 前提。

第 30 批已有真实 [publication receipt](publication-batch-30.json)：commit `c436a282bd67687ab5ae9d507c321c206772d59b`，parent `14485eb4a9f6020e73fadfcca4eed432d8e53a9d`；提交时间 2026-10-12 19:27:09 UTC，root 于 19:27:23 UTC 精确回读同一 main。其 owned tree 为 `a621173ec738c5cc2e83bebf1ba0aae41e9c396f`，420 owned blobs、11 changed paths、514,415 changed bytes，13 个其他 unit/shared tree 保留。本整理者实际全读相同字节的 owned/scratch 两回执，各 **658 bytes / 19 LF**，blob `7d209bf257e6e9ed8b64dcc4f2fa51ed62450265`；不冒称另做远端核实。

第 31 批 publication 与远端回读仍 pending，不预填提交或 Forum 事实。作者只写被指派的第 31 批主稿、三份整合文件和相关 scratch；导航归另位整理者，数学审票归唯一 reviewer。原题的固定纯幂 \(c,\Delta_\sigma\)、全部实网格非子列场律、全部实 Schwartz 混合矩、非高斯、完整 scalar OS/clustering、离对角光滑及全部有限像 Möbius/SCT 协变仍是联合未完成义务。root 已完成上述三文档与导航新块的实际全文接收及精确逆验；实际远端发布仍待办理。
