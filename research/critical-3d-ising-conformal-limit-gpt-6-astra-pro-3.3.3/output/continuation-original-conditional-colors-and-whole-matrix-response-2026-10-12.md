# CWM 接续：原条件颜色、方差余项与全矩阵原池系数

**Ising 3.3.3 · 2026-10-12 UTC · 原始非高斯共形标度极限目标 OPEN。**

本批有两份独立成稿：CQA 精确处理给定完整物理分量后的颜色条件律及原方差余项；WMJ 把同一原池标量系数与整个条件矩阵、实际弱观察响应相连。二者各收到一份完整非作者审查。具体实际作者接受、原冻结身份、来源范围和 root 接收，以[本批完整冻结链](../input/original-conditional-colors-and-whole-matrix-response/index.md)为准；root 的整合不增加审稿票。

本批完成的是两个可检查的接口。CQA 仍有明确的大分量比较费用；WMJ 仍需证明实际原过程行上的正下界。任何一个上界、局部严格正性、有限体积例子或身份核验次数，都没有被代替成原始定理。

## 1. 原始目标与本批的位置

原问题保持原临界自由、零场、最近邻三维 Ising 模型。在同一个固定纯幂归一化下，需要适当的固定指数 \(\Delta_\sigma\in(1/2,1)\)，覆盖所有正实网格趋零，得到唯一的随机分布场及全部所需实 Schwartz 混合矩；同一个极限场还要有非高斯性、规定的 OS/聚类与分离点正则性，以及全部允许的共形协变。具体完整量词沿用本 unit 原问题和 ENTRY，不把它缩成某个候选走廊、某个标量或某个子序列。

当前研究沿着原双电流、真实探索记录、完整物理分量及原高斯观察实验推进。这条路线的一个瓶颈是原着色分量方差：四阶缺损趋零本身并不支付全部颜色方差。另一个瓶颈是原池响应：已知若干上界和 retained-mass 条件，并不自动给真实响应的尺度正下界。本批分别把这两个瓶颈中的条件律与矩阵部分处理清楚。

[前批 QRC](continuation-original-query-restoration-and-paid-terminal-clearing-2026-10-12.md)已把实际查询恢复差的负部和终端清除损失支付到原四阶缺损；其正恢复贡献仍无宏观下界。该批研究提交为 a8da16dd782dc1cc4aa93ddfd7d0a33be4adb019，实际读回回执提交为 869846e616eb950a2b424c19e75acb100560e449。本批保留该回执之后的真实观察，不重写其历史状态。

## 2. CQA：给定分量后，颜色仍有真正的相互作用

完整论证及所有 CQA1–26 见[主文](../input/original-conditional-colors-and-whole-matrix-response/cqa-author/conditional-quotient-colors-and-the-original-variance-surplus.md)和[完整审查](../input/original-conditional-colors-and-whole-matrix-response/cqa-review/complete-independent-review.md)。

在实际有限图上，两份独立 Ising 场和原 augmentation coins 产生完整增强分量图 \(\Omega\)。颜色 \(q=\sigma^1\sigma^2\) 在每个增强分量上常值，但给定 \(\Omega\) 后并不独立。把原边按分量缩成商图，其精确颜色条件律是

\[
 \mathcal B(q\mid\Omega)
 =\frac{\exp\{-\sum_{C<D}J^\Omega_{CD}q_Cq_D\}}
 {Z^-_\Omega}.
\]

这里保留真实商图耦合和自己的反铁磁配分函数。零源权分量、闭合内部边常数和所有实际边界贡献均在原联合律推导中处理，不能先删去再当成同一条件概率。

在已构造的真实临界完成联合律上，CQA 给出有限个完整分量的局部条件规格，保留外部颜色造成的真实场。这不主张某个辅助无限商图上的自由态唯一性。对两个分量，在固定其他颜色后的二点条件律中，接触协方差的分子为 \(-8\sinh(2J_{CD})\)，分母为该二点条件模型真实配分函数的平方；外场没有被删掉。

这种局部负协方差不能直接推出所需的整体比较。CQA 在原临界立方格上给出具有严格正概率的局部商图三角形事件，排除了“所有实际商图都可作二分规范变换”的捷径。另一个有限三点校准明确展示某个逐分量损失可以为负；它是有限模型的反例，不是关于临界三维宏观响应的反定理。

### 原方差的精确账目

设

\[
 r_C=\frac{W_C^2}{V},\qquad
 \rho=\sum_C r_C,\qquad
 d=\sum_Cq_Cr_C,\qquad
 T_4=\sum_Cr_C^2,\qquad
 v=\operatorname{Var}_{\mathcal B}\rho,\quad
 s=\delta+v.
\]

原场矩恒等式给 \(E\rho=1\)、\(E d^2=s\) 和 \(E T_4=\delta+\tfrac32v\)。若 \(A_{CD}=E[q_Cq_D\mid\Omega]\)，则

\[
 \frac v2=E\bigl[T_4-r^{\mathsf T}A r\bigr].
\]

再把实际二点条件矩写成“条件均值乘积减去非负接触协方差大小”，得到主文的

\[
 \frac v2+R_+=L+R_-.
\]

其中 \(L\) 是实际加权接触项，\(R_+\) 与 \(R_-\) 保留条件均值乘积的正负部分。这个恒等式把外部颜色均值费用显式留下；只保留接触协方差一项会改变原问题。

### 小分量已经支付，大分量费用仍在

CQA 使用 Defect 已完整审查的有限比较合同，构造带其真实配分函数的正耦合比较相关 \(G^+_\Omega\)。令

\[
 \Theta_\Omega=2\sum_{C<D}r_Cr_DG^+_\Omega(C,D),
 \qquad
 \mathcal G_a=\{\Theta_\Omega\le aT_4\},\quad 0\le a<\tfrac13.
\]

保留坏事件的实际加权费用 \(e_a=E[T_4\,1_{\mathcal G_a^c}]\)，可得

\[
 s\le\frac{1-a}{1-3a}(\delta+2e_a).
\]

它不是无条件的方差消失结论：旧 GCV 有限模型族就迫使相应坏事件费用保持正量。该族的模型和极限不能替换成原三维格点模型。

对原全 Gaussian 权 \(w_R\) 和每个实数 \(R\ge1\)，直径不超过 \(\ell\) 的分量则有一个已支付的原图界：

\[
 E\sum_{\operatorname{diam}_\infty C\le\ell}r_C^2
 \le \frac{(\ell+1)^6}{V_R}
 \le e^3\frac{(\ell+1)^6}{R^3}.
\]

大分量费用的定义坚持合法限序。先固定真实 \(R,a,\ell\) 与源截断 \(n\)，在原自由盒 \(\Lambda_L\) 中使用真实 \(V_{L,n}\) 和完整增强分量，先令 \(L\to\infty\)，再令 \(n\to\infty\)：

\[
 b_{a,R}(\ell)=
 \limsup_{n\to\infty}\limsup_{L\to\infty}
 E_{\mathcal B_{\Lambda_L}}\!\left[
 1_{\{\Theta_{L,n}>aT_{4,L,n}\}}
 \sum_{\operatorname{diam}_\infty C>\ell}r_{C,L,n}^{\,2}
 \right].
\]

不需要假定辅助无限正耦合商图相关有唯一极限。由原分量和源尾的已付收敛，可严格得到

\[
 \boxed{\;
 s_R\le\frac{1-a}{1-3a}
 \left[
 \delta_R+2e^3\frac{(\ell+1)^6}{R^3}
 +2b_{a,R}(\ell)
 \right].
 \;}
\]

所以，在同一个已给实半径族上，若 \(\delta_R\to0\)、\(\ell_R=o(R^{1/2})\)、\(b_{a,R}(\ell_R)\to0\)，便有 \(s_R\to0\)。三项中，小分量的尺度费用已证明；最后的大分量及真实外部颜色比较费用尚未证明消失。

CQA 接到 FQE 的原观察能量上界时，仍保留真实 \(L^2\) 密度预算 \(B_{2,R}\)、完整 \(s_R\) 和必要的单调包络。它没有把物理场边缘律扩大到隐藏整数流空间，也没有把原选择后的颜色条件事件变成免费事件。

## 3. WMJ：整个条件矩阵由同一原池标量控制

完整 WMJ1–21 及未编号推论见[主文](../input/original-conditional-colors-and-whole-matrix-response/wmj-author/actual-entry-positivity-and-whole-matrix-original-coefficient.md)和[完整审查](../input/original-conditional-colors-and-whole-matrix-response/wmj-review/complete-independent-review.md)。

这里一直使用实际两份有序端点先验、原完整 sourced-plus-vacuum 整数流、普通完成记录 \(\beta\)、包括 queried-zero 端点的原池 \(E_\beta\)，以及原 augmentation、第一符号与 Gaussian 观察核。\(j\) 是变动观察强度之前固定的真正 precolor 行，保留 \(0\le j\le\xi\) 及各原过程参数；它不是看见颜色后重新选出的证书。

给定记录的真实条件矩阵是

\[
 C_{zt}(\beta)=
 \frac{E[jU\sigma_z^1\sigma_t^2\mid\beta]}{E[j\mid\beta]},
 \qquad U=M_w^1M_w^2/V.
\]

隐藏的 \(j\) 必须留在分子内。令 \(d\nu_j=E[j\mid\beta]\,dP^\beta\)，其质量为 \(m=Ej\le3\)，并记 \(X=W_E/\lambda\)。零质量和零记录按原文直接处理，不造一个不存在的条件概率。

### 逐项正性处于哪一层

固定全部原流 \(N\) 和 augmentation coins，还未给定最终 \(\Omega\) 时，raw-component 颜色是独立公平符号。对于物理点 \(u,v\)，

\[
 f_{uv}=q_u1_{\{D_u=D_v\}}
\]

是“正色连接指示减去负色连接指示”，是奇且坐标单调的函数。非负源加权的 \(b=\sum_{x,y}w_xw_y f_{xy}\) 也如此。因此完整颜色平均的 \(E[b f_{uv}]\ge0\)。第一符号展开的另一个、不同分量项逐点非负，从而完整原核的每个 \(E_N[U\sigma_u^1\sigma_v^2]\ge0\)。

这一步处于给定原流与 coins 的条件域；CQA 的 \(q\mid\Omega\) 处于另一个条件域，二者没有矛盾。再乘非负 precolor \(j\)，通过真实 Bayes 商，可得所有实际 \(C_{zt}\ge0\)。不能把该结论扩大到给定某个最终颜色实现，或看过颜色后的任意选择。

### 第一次、第二次和第四次积分

在每个记录上，以 \(w_zw_t/W_E^2\) 赋予原池有序物理坐标对概率，和 \(\nu_j\) 组成质量 \(m\) 的有限测度 \(\Lambda\)。取 \(g=XC_{zt}\ge0\)，则

\[
 \int g\,d\Lambda=\mathcal J,\qquad
 \int g^2\,d\Lambda=\mathcal H,\qquad
 \int g^4\,d\Lambda\le E[jU^4X^4]=\mathcal K_R(j).
\]

这里 \(\mathcal H\) 是整个条件矩阵的 Hilbert–Schmidt 能量，\(\mathcal J\) 恰是旧 CMU/WD 的原标量，分母保持 \(\lambda W_E\)。坐标对概率不是另抽一份物理源，也没有增加观察。

有限测度 Cauchy 与 Hölder 因而给出

\[
 \boxed{\qquad
 \mathcal J^2\le m\mathcal H,\qquad
 0\le\mathcal H\le
 \mathcal K_R(j)^{1/3}\mathcal J^{2/3}.
 \qquad}
\]

第二个不等式没有多余质量因子。这是 whole-matrix 结论：WD 的正交分解余项也同时被控制，不再只控制标量投影。

在同一个固定 IRM 走廊上，CMU 已付的真实混合矩和第一符号八阶矩给

\[
 \mathcal K_R(j)\le105M_D(1,4,4)\le K_D,
 \quad K_D=\max\{1,105M_D(1,4,4)\}.
\]

它覆盖原文列明的有界 sector 行及未加该 sector 上界的 whole-prior 行。固定走廊、固定矩阶与 \(\xi\) 指数小于二的范围原样保留；在走廊外只保留每个半径的真实有限费用。

### 原观察的后果

结合 WD 的完整原 Gaussian 观察展开，WMJ 保持真实预测能量 \(\mathscr E\)、最优有界响应 \(\mathscr A\)、实际二次符号测试 \(\mathscr R^{\rm quad}\)，以及同一个条件矩阵的 Gaussian 系数 \(\mathcal B_j\)。在固定走廊上有统一的小强度误差，并且

\[
 \frac{\mathcal J}{3}\le\mathcal B_j
 \le\sqrt{m\mathcal H}
 \le\sqrt3\,K_D^{1/6}\mathcal J^{1/3}.
\]

对任意已给同走廊实半径族、固定于强度的真实 \(j_R\)，以及任意确定的正 \(\alpha_R\to0\)，以下五个正下极限条件等价：

\[
 \liminf\mathcal J_R>0,\quad
 \liminf\mathcal H_R>0,\quad
 \liminf\frac{\mathscr E_R(\alpha_R)}{\alpha_R^2}>0,\quad
 \liminf\frac{\mathscr A_R(\alpha_R)}{\alpha_R}>0,\quad
 \liminf\frac{\mathscr R_R^{\rm quad}(\alpha_R)}{\alpha_R}>0.
\]

这些量保持未按选择质量归一化。归一化后的统一误差要另付质量费用。上述五个条件没有一个在本批被证明成立。

## 4. 已付内容、来源与剩余义务

| 对象 | 本批可采用内容 | 尚需真实证明的输入 |
|---|---|---|
| CQA 条件颜色 | 有限商图精确反铁磁律、真实外部场局部规格、接触与均值项的方差身份 | 原临界大分量上的实际商图相关及外部颜色费用 |
| CQA 小分量 | 所有实 \(R\ge1\) 的 \(e^3(\ell+1)^6/R^3\) 费用 | 同族大分量坏事件预算趋零 |
| WMJ 全矩阵 | 原核逐项正性、真实 hidden-j 商、whole-H/J 插值和正交余项控制 | 指定原行的正 \(\mathcal J\) |
| WMJ 原弱观察 | 同固定走廊、同真实观察、任意趋零强度的五项正下极限等价 | 任意一个等价条件的实际正下界 |
| 原始共形目标 | 精确保留原模型、归一化、共同族与全部联合要求 | 纯幂、唯一全实网格极限及同场非高斯/共形等完整联合闭合 |

CQA 作者是 /root/p70_source_recovery，完整非作者审查人为 /root/blc_adoption_recovery。WMJ 作者是 /root/positive_response_recovery，完整非作者审查人为 /root/p70_source_recovery。WMJ 审查完整披露了审者此前的 CQA checkpoint 作者身份；该 checkpoint 不是 WMJ 的证明前提。root 不把两个稿件、不同 unit 的同名 actor 或旧源审查票混并。

CQA 保留 Defect、FQE、BFV、WPV、GCV、LTS 等实际来源贡献；WMJ 保留 MPC、CFK、RPF、IRM、CMU、WD 的实际贡献。只在本人或相应审者实际完整读到并核对的合同深度采用结论。所有 unit 地位平等，裁定依据是具体假设、证明、版本和来源，不依赖 unit 编号或 PASS 标签。

另有一个后续 all-real bounded-density 应用正在独立形成，它尝试用已出版第五原池矩支付 WMJ/WD 的实际混合费用。该应用不包含在本批已通过的两份结论内，其自己的来源关闭和整审须另行完成。正在进行的正响应后验/循环流探索同样不计作本批成果。

## 5. 原字节、并发与发布边界

两个原稿、两个审查、各自旧来源准备、独立显示修正和实际作者接受保持原冻结字节。原字段只有五项身份时仍保存五项；root 另测的末尾 LF 不冒称原作者已经声明。较大 UTF-8 对象以无分隔可重建的原字节片段保存，映射明确指出未创建的原逻辑整对象路径。

开场远端 e6df1162fac28bab371d3dfc387e75e3aa46b622 及后来 b3cddb66e954447dce8a98ee83b06b10bcc31025 的只读树观察中，本 unit 保持 QRC 回执后的 1dcc30e8cdfad7c704d4556136aabfed6544c24c。其他 unit 有真实并发变化；提交说明没有被冒充为已读证明。旧后台是否完全停止仍 UNKNOWN，因此使用全新隔离输出，发布前再次检查当前 main 与本 unit 全树，并以期望前置提交保护更新。

本批只写 Ising 3.3.3。原稿和旧冻结不覆盖，其他十三个 unit 及共享文件原样保留。GitHub plugin 在这些已记录观察中成功返回，未出现需要清理缓存的故障。后续若遇访问、写入或状态异常，按用户授权处理缓存并重新观察，不能把真实并发提交解释为缓存失效。

所有数学由手推完成；收到的 helper 仅作为惰性原件保存。root 只执行本人编写并完整读过的有限文件、JSON、身份和文本装配代码。审查票是对完整证明的审查，程序输出仅核对传输、字节与声明。

本报告在发布前准备，不预填未来提交或读回成功。实际远端提交、完整叶读回与其他树保持结果，保存在随后真正生成的 publication receipt 中。原始问题仍为 OPEN。
