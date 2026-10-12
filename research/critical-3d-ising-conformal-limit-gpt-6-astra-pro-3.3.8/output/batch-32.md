# Batch 32：真实损失与响应的增长历史邻域

Unit **Ising 3.3.8**，2026-10-12 UTC。
数学作者：**/root/linear_response**；
完整非作者审者：**/root / Lacia**；
报告与来源账编写：**/root/remote_intake**。

**完整 MB1–MB20 及全部未编号论证已独审 PASS，必修 0；
作者已实际全文接收。原始问题仍 OPEN。**
本报告摄取已审结果，不新增数学独审票。

## 1. 从局部证书推进到完整真实近源部分

[MB 完整主稿](../work/mesoscopic-history-buffer-batch-32.md)
把实际历史的全部方差损失 \(L_K\) 和外部 FK 响应 \(R_K\)，
按测试源端点是否靠近已访问路径，精确分成 near 与 far 两部分。
原历史法、所有零查询、真实删边集和源归一化均保留。
所得误差控制覆盖完整 near 部分，超出了 LP/LM 的选定叶点证书。

对原方差一 Gaussian、每个实 \(N\ge4\) 及整数 \(r\ge1\)，两种误差均满足
\[
 0\le E_{\nu_N}T_{K_H}
       -\overline T_r^{\rm far}(w_N,w_N)
 \le\min\!\left\{1,\,
 2\left[\frac{|B_{r-1}|}{c_GN^3}
            +\frac{4r^2+2}{c_{\rm eff}N}\right]\right\},
 \quad T\in\{\ell,\rho\},                                  \tag{R1}
\]
其中 \(T_K=T_K(w_N,w_N)\) 分别为 \(L_K,R_K\)，
\(B_r=\{z:|z|_1\le r\}\)，\(c_G=e^{-3/2}(3/4)^3\)。
所以任意确定的整数半径 \(r_N\ge1\)、\(r_N=o(\sqrt N)\)
都有消失误差，可同时令 \(r_N\to\infty\)。
far 部分的正量级、极限及共形性质仍未证明。（MB1、MB15、MB18–MB20）

## 2. 原 root 边际与连通路径支付覆盖费用

模型为整个 \(\mathbb Z^3\) 上零场最近邻临界自由态，有限删边法保留全部顶点。
历史生成源 \(w\ge0\) 非零、可和，在抽样前固定。记
\[
 F(a)=\sum_xw_xG_E(a,x),\quad F_*=\sup_aF(a),\quad
 V=G_E(w,w)>0,\quad a_w(a)=w_aF(a),\quad a_*=\sup_a a_w(a).
\]
用 \(\xi,\eta\) 表示生成历史的源对，\(x,y\) 表示后续测试源坐标。
真正原法与精确 root 边际为
\[
 \nu(\xi,\eta,h)=\frac{w_\xi w_\eta G_E(\xi,\eta)}V
                     \pi_{\xi\to\eta}(h),\qquad
 \nu(\xi=a)=\frac{a_w(a)}V .                                \tag{R2}
\]
proper 终止核求和为一，故后一式包括对角源对；
对角历史本身仍有 \(K_h=V_h=\varnothing\)。

非空 \(V_h\) 是原最近邻 odd trail 的全部访问顶点，含 root 与终点；
允许重复顶点，集合仍连通。每条查询边的实际 active endpoint
属于 \(V_h\)，所有零查询也保存在 \(K_h\)，因此
\[
 V(K_h)\subset V_h+B_1,\qquad
 \nu(a\in V_H)\le F(a)^2/V .                                \tag{R3}
\]
另一查询端点不必已访问。后一式采用 SP/HS 经 BH 保留的原 hit，
其无限传递使用 HC 在可选 M0 之前的无条件完成性；
本批没有新造 hit 定理或引入历史长度矩。（MB2–MB4）

令 \(D_{h,r}=V_h+B_r\)，空历史的 buffer 为空；
\(B_{-1}=\varnothing\)，\(S_r=B_r\setminus B_{r-1}\)。
真实路径几何给逐历史包含
\[
 1_{\{x\in D_{h,r}\}}
 \le1_{\{\xi\in x+B_{r-1}\}}
       +\sum_{b\in x+S_r}1_{\{b\in V_h\}} .                 \tag{R4}
\]
若 root 严格在球内，以原 root 边际支付；否则到达球内的最近邻
路径必须经过球面，root 已在球面也被计为访问。\(r=0\) 时第一项为零，
式子就是单点访问；对角空历史左侧为零。无需 root 与访问事件独立。

写 \(b_r=|B_r|,\ s_r=|S_r|\)，得到完整局部界及统一界
\[
 \nu(x\in D_{H,r})\le
 \min\!\left\{1,\frac{\sum_{z\in x+B_{r-1}}a_w(z)
                    +\sum_{z\in x+S_r}F(z)^2}{V}\right\}
 \le\theta_r:=\min\!\left\{1,\frac{b_{r-1}a_*+s_rF_*^2}{V}\right\}.  \tag{R5}
\]
两个位置的概率 cap 均保留。
按非零坐标数、符号和正整数坐标幅度计数，
\[
 b_{-1}=0,\quad
 b_r=\sum_{k=0}^3 2^k\binom3k\binom rk
      =\frac{4r^3+6r^2+8r+3}{3},\quad
 s_0=1,\quad s_r=4r^2+2\ (r\ge1).                           \tag{R6}
\]
这里 \(\binom rk=0\) 当 \(k>r\)。root 例外付体积项，
其余访问只付球面项，未使用随机 buffer 的平均体积。（MB5–MB8）

## 3. 完整真实核与带符号测试源

对固定有限 \(K\)，保留所有顶点，定义
\[
 \ell_K(x,y)=G_E(x,y)-G_{E\setminus K}(x,y),\qquad
 \rho_K(x,y)=E_{\varphi_E}
 1_{\{x\leftrightarrow y\text{ 仅经 }E\setminus K\}}
                      -G_{E\setminus K}(x,y).              \tag{R7}
\]
原 full FK 与真正 fresh 删边 FK 的单调比较给
\[
 0\le\rho_K(x,y)\le\ell_K(x,y)\le G_E(x,y),\qquad
 \rho_K(x,x)=\ell_K(x,x)=0 .
\]
这是逐项核比较，不是矩阵正半定断言。

对 \(T=\ell,\rho\)，在同一个原 \(\nu\) 下设置
\[
 \overline T_r^{\rm near}(x,y)
 =E_\nu[1_{\{x\in D_{H,r}\ {\rm or}\ y\in D_{H,r}\}}T_{K_H}(x,y)],
 \quad
 \overline T_r^{\rm far}(x,y)
 =E_\nu[1_{\{x,y\notin D_{H,r}\}}T_{K_H}(x,y)] .
\]
二者精确相加为 \(\overline T(x,y)=E_\nu T_{K_H}(x,y)\)。
变化的是测试端点 mask；历史并未改用某个依赖已实现 \(h\) 的
删源法重新抽样。逐核上界与两个测试点的 union bound 给
\[
 0\le\overline\rho_r^{\rm near}(x,y)
 \le\overline\ell_r^{\rm near}(x,y)
 \le\min\{1,2\theta_r\}\,G_E(x,y).                          \tag{R8}
\]
mask 依赖历史的费用已在真实原平均内支付。（MB9–MB12）

对抽样前固定的实可和测试源 \(u,v\)，按双线性求和约定，
\[
 \left|\overline T(u,v)-\overline T_r^{\rm far}(u,v)\right|
 \le\min\{1,2\theta_r\}\,G_E(|u|,|v|),\qquad T=\ell,\rho .   \tag{R9}
\]
\(G_E\le1\) 支付绝对可和性。只有 \(u,v\ge0\) 时差非负并可
比较 near response 与 near loss；signed 情形保留 R9 的绝对值结论。
若测试源随 \(N\) 变化，绝对误差趋零还要求显示的 envelope 乘积趋零，
没有对任意变化的测试源预设一致范数界。

特别令 \(u=v=w\)，两个完整近源误差都至多
\[
 \min\{V,\ 2(b_{r-1}a_*+s_rF_*^2)\}.                        \tag{R10}
\]
完整 near/far 部分非负且各至多 \(V\)，故原平均自动有限。
\(r=0\) 的来源命中机制属于已有 SP/HS/BH；本批新增增长半径与
球面费用，以及统一核和 signed 测试范围。（MB13–MB15）

## 4. LM 的整个叶点源项确实落在真实 near response 内

[LM 证书](../work/source-insertion-leaf-contribution-batch-31.md)
还有一个确定性的更强定位。固定 \(D=V(K)\)，整个恢复过程中使用
同一个 retained 可观测量
\[
 S_D^K=\sum_{x,y}w_xw_y1_{\{x\in D\ {\rm or}\ y\in D\}}
       1_{\{x\leftrightarrow y\text{ 仅经 }E\setminus K\}} .
\]
LM 每项所选 \(a\in\partial C\) 都在 \(D\) 中。
其完整 off-diagonal 源行列
\(S_a^K=2w_a\sum_{x\ne a}w_x1_{\{a\leftrightarrow x\text{ 经 }E\setminus K\}}\)
及余项 \(S_D^K-S_a^K\) 都是非负系数的递增连接和。
FKG 因而以同一个 \(\operatorname{Cov}_J(S_D^K,I_{\partial C})\)
支付每个所选 \(\operatorname{Cov}_J(S_a^K,I_{\partial C})\)。

在 LM 已付的实际关闭事件内，\(S_a^K=2w_aZM\)，
其条件协方差乘真实概率恰为 LM 的 \(\Lambda\)。
全协方差两项的非负性支付未条件化比较。再用每块真实当前分母求和，
对固定 \(S_D^K\) 望远镜求和，得
\[
 \mathfrak U_K\le
 \sum_{x,y}w_xw_y1_{\{x\in V(K)\ {\rm or}\ y\in V(K)\}}\rho_K(x,y).
                                                                    \tag{R11}
\]
同一右侧覆盖全部块、排序和端点最大，空 \(K\) 为零。
R3 把它放入实际半径一及所有更大半径的 near response；
LP 经 \(\mathfrak L_K\le\mathfrak U_K\) 也被包含。
buffer 核上界不使用 LM 的 \(24tF_*^2\) 上界，R11 也不反转
\(\mathfrak U_K\le R_K\)。（MB16–MB17）

## 5. 全实 Gaussian 常数与 \(o(\sqrt N)\) 半径

保持原
\(g_N(x)=e^{-|x|_2^2/N^2}\)、
\(A_N^2=G_E(g_N,g_N)\)、\(w_N=g_N/A_N\)、\(V_N=1\)。
[PB25–PB31](../work/pinned-prefix-budget-batch-18.md) 已给
\[
 \Gamma_N=\sum_xg_N(x)G_E(0,x),\quad
 F_{*,N}=\Gamma_N/A_N,\quad
 A_N^2\ge c_GN^3\Gamma_N,\quad
 F_{*,N}^2\le(c_{\rm eff}N)^{-1}.
\]
正 Fourier 表示使 \(g_N*G_E\) 在零达最大；\(g_N\) 同样如此。
因此
\[
 a_{*,N}=\frac{\Gamma_N}{A_N^2}\le\frac1{c_GN^3},\qquad
 \theta_{r,N}\le\min\!\left\{1,\frac{b_{r-1}}{c_GN^3}
                                +\frac{s_r}{c_{\rm eff}N}\right\}.  \tag{R12}
\]
\(c_G=e^{-3/2}(3/4)^3\) 来自每坐标长度 \(N\) 的格点窗：
任意实 \(N\ge4\) 的窗至少有 \((N-1)^3\ge(3N/4)^3\) 个点，
各项至少 \(e^{-3/2}\)。没有整数尺度限制或新纯幂渐近假设。

将 R12 代入 R10 得 R1。若
\(r_N=\lfloor N^\alpha\rfloor,\ 0<\alpha<1/2\)，误差为
\(O(N^{3\alpha-3}+N^{2\alpha-1})\)；一般整数
\(r_N=o(\sqrt N)\) 同样消失。逐历史 near 量由 Markov 在原历史
概率下趋零。半径在除以 \(N\) 的坐标中仍趋零，未得到正宏观空间间隔。
（MB18–MB20）

## 6. 限序、剩余问题与完整审查

先固定有限 \(K\)、测试坐标和自由盒，用有限路径见证传递两种真实核。
R11 的固定 \(K\)、有限正关闭事件、源尾与有限选择极限沿已审 LM。
原 hit 按其 bounded-completion、自由盒、再完整终止的顺序先完成。
之后才用无限原 \(\nu\)、Tonelli 和 signed 测试源的绝对可和性。
先有固定确定半径的结论，再随 \(N\) 选确定整数半径；
没有历史长度、buffer 大小或随机半径上确界的矩，也无一致 \(W_N\) 假设。

如果以后证明完整 \(L\) 或 \(R\) 有正宏观下界，消失误差可把下界
转给对应 far 部分；far 的正下界也直接给完整量的下界。
目前两者均未因此获得正下界。far 端点的簇仍可能经过 buffer 内部，
不能推出外部两法相同、条件独立或 Gaussian 性。
本路线的正宏观响应及原题的固定纯幂、全实网格唯一非 Gaussian 全场、
全部 Schwartz 混合矩、OS/聚类、光滑分离核与完整 Möbius/SCT 仍未完成。

| 冻结对象 | 精确身份 |
|---|---|
| [MB 主稿](../work/mesoscopic-history-buffer-batch-32.md) | 408 LF / 17,342 B；SHA256 e2132c92ec9993813160be2b8c0d9fbfe97482a11e4a929646125b51d446ba83；blob 6ebf543af7c58663a87b643431afdc22c71e4cc8 |
| [完整独审](../msg/review-mesoscopic-history-buffer-batch-32.md) | 194 LF / 10,835 B；SHA256 8bf79199d94ea74292d9e1380c6d4c4f0ddd433bd3e03ab61f30895c81049786；blob 8c72a1bf9de7e19bb4fdd47cc5cd428957c81b54 |
| [最终形成记录](../msg/formation-mesoscopic-history-buffer-batch-32.md) | 225 LF / 14,260 B；SHA256 8bb30eefa95e9325c60e625b37a9aea06832f2d4a36778740951a6166c2f73eb；blob ab17ec6a05f1116cfbfe78b9663001639e4d8967 |

Root 完整读主稿1–230、231–408、交审 formation184及最终审稿194，
给整稿 PASS、必修0；未提供新证明步骤。作者实际全文读审稿194，
后续 clock 14:04:04 UTC，接受全部结论，只追加 formation185–225，
并完整回读最终41 LF，旧184字节不变。

报告编写者完整读 MB 主稿 LF1–220、LF221–408、审稿194及 formation 的
1–184、185–225；各显示完整。首次只请求 formation 的184行范围，
直到最终225存在时才检查完整文件身份，故不冒认独立持有旧版184。
此次报告摄取不新增审票。逐人直接读域、SP 旧审稿目标与当前版本
的区别、作者非前件探索记录留在[来源账](../input/batch-32-source-ledger.json)。

数学程序、数值实验、枚举、CAS、形式证明器与旧诊断重跑均为 **0**；
Python 仅经 uv run 核文档身份和绑定。本报告不预填 B31 真实回执、
B32 实际父提交或其他未来发布事实。

