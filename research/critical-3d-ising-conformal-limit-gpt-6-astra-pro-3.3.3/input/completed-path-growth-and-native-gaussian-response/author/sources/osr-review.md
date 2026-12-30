# Odd source response：完整非作者复核

**Unit Ising 3.3.9；batch 13；reviewer trace_response；2026-10-11 UTC。**

## 0. 结论、审阅对象与权限

**结论：PASS。** 本审票完整覆盖作者主稿 OSR1–OSR36、其八个正文节、失败与来源范围，以及完整作者交接。实际原尺度结论是：固定非负 Schwartz 源下，完整物理电流的单奇源响应组件在已支付的增长尺度上逃逸；实际响应加权根律与真正奇点 incidence Palm 律在整个指定磁场区间内接近。有限外图必须保留一个固定倍率的完整临界核心；这个条件已由逐点行捕获证明支付。未发现需要修改送审对象的数学错误或遗漏假设。

本 PASS 不把单根长组件升级为多奇点相遇，不把近源稀释升级为相对 Poisson 对参考律的正距离，也不提供第四缺陷的正幅度。题面要求的固定纯幂归一化、所有实网格的非高斯共形场及完整 OS/Möbius 结论仍 OPEN。

送审对象由实际 UTF-8 字节重新计算并逐项匹配，审阅期间没有漂移：

| 对象 | 字节 / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| 主稿 | 33,942 / 417 | 8653ee7b7c29d4bfda98010a8d367cb9bd7b85ad5ca91cf3153aad1068376a18 | b50a61ea386a27f245d00e658379fbb78fa63423 |
| [作者交接](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/odd-source-response.md) | 15,621 / 95 | 33ef94abe792b8838d99972fffb29d4447ff5b0c25b0342ab325574040db3dd4 | 911f9009ca5959af6b29eca56e0220e49a84ed79 |

数学入口快照为 **36dd5e1c01205d9a62dc71c9704ccd316e4aabaa**。本人在本批开始已完整阅读当前远程 AGENTS、ENTRY、input/problem 与 input/README；当前 AGENTS 为 817 B / 30 LF，Git blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a，SHA256 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25。未读 AGENTS2。

这是指定非作者复核。本人在作者冻结之前没有为 OSR 提供新公式、证明修正或草稿；指定任务所带来的知情不被称为盲审。审阅采用冻结稿、实际读取的旧证明范围和直接解析重建；未修改主稿、交接、此前 234 个冻结文件或其他 unit，未提交远程变化。

## 1. 逐项判定

| 范围 | 实际核查 | 判定 |
| --- | --- | --- |
| OSR1–OSR6 | 源、分母、真实消元后的物理电流；零场局部 Lee–Yang 下界与正场 GHS 的适用范围 | PASS |
| OSR7–OSR12 | 单奇源强度；有限组件奇偶；先拆协方差再进行实际响应根平均 | PASS |
| OSR13–OSR19 | 阶乘 Campbell 去除一个出现；完整物理电流与根的 Palm 密度；小场分母；单次出现分量 | PASS |
| OSR20–OSR25 | 原 Schwartz 全源尺度；固定倍率完整临界核心的逐点行及方差捕获 | PASS |
| OSR26–OSR30 | 单根逃逸与响应根逃逸；两个误差；所有实大 N 和整个 0<t≤T_N；两种真实奇点 Palm 转移 | PASS |
| OSR31–OSR34 | 对角阶乘近对计数；增长场区间的区别；原二点核 Poisson 对参考律 | PASS |
| OSR35–OSR36、§7 | 固定可和源的完整物理与 ghost 电流构造；有限坐标事件及根尾；避免无限组件有限奇偶论 | PASS |
| §8 与交接 | 原模型假设、来源信用、作者读取范围、失败路线与尚未支付的正幅度 | PASS |

下文给出足以重建关键审查的计算，尤其说明有限核心、根权消除、小场和无限完整电流四个易出错接口。

## 2. 实际物理电流与局部响应输入

有限图的物理 current 权重为 \(w_J(n)=\prod_e J_e^{n_e}/n_e!\)，物理边界 \(A=\partial_E n\)。单物理源 \(\{x\}\) 对应增强图上的 \(\{x,g\}\)，所以没有把奇数增强源误当成 admissible 边界。按每个 ghost 边的规定奇偶求和，偶数和为 \(\cosh b_z\)，奇数和为 \(\sinh b_z\)。共同的 \(\prod_z\cosh b_z\) 消掉后正好得到

\[
\mathbb R_b^B(dn)=
\frac{w_J(n)\prod_{z\in A\triangle B}\tanh b_z}{Q_B(b)},
\qquad
\frac{Q_B(b)}{Q_\varnothing(b)}=G_b(B).
\]

物理 support 是所有 \(n_e>0\) 的边，包括正偶数。这个求和没有把实际物理律变成零场律，也没有给 ghost 奇点独立性。OSR5–OSR6 与已读 SFR8、peer ROH18 的规范一致。

令 \(F_H(x)=\sum_yw_yG_{H,0}(x,y)\)、\(X=M_w/s\)、\(v=E X^2\)、\(b=t w/s\)。旧 FS 的局部正谱表示使用真实带根分子及全局配分函数分母；完整局部证明所需的半平面正性、零系数极限、正谱权和首零粗界均在已读 FS1–FS14 内。由其正权分母逐项界得到

\[
\frac{tF_H(x)}{s(1+vt^2/2)}
\le m_x\le \frac{tF_H(x)}s.
\tag{OSRR1}
\]

这里的 \(v\) 必须是当前有限图方差除以所选 \(s^2\)，不是预先设为一的外部方差。作者在原尺度应用中保留 \(s^2=V_N\)，并另证明 \(\eta_f\le v_H\le1\)，故这个使用正确。局部谱权的总量是适当归一化后的 \(F_H(x)\)；最终稿没有把未经归一化的残数和误认成它。

所有外场系数非负，有限 GHS 沿从零到 \(b\) 的非负方向给
\(0\le \Gamma_b(x,y)\le G_{H,0}(x,y)\)。以下每次使用的是截断协方差 \(\Gamma_b=G_b-mm\)，没有声称整个正场二点函数不超过零场二点函数。这个区分直接影响增长磁场误差。

## 3. 单奇源强度、有限组件事件与根权消除

在 \(\{x,g\}\) 源律中，把 \(y\) 处的指数因子换成其奇数部分，并保留带根分子与分母，得到

\[
E_{\mathbb R_b^{\{x\}}}1_{\{y\in A\triangle\{x\}\}}
=\frac{\sinh b_y\cosh b_y}{m_x}\,G_b(x,y)
  -\sinh^2b_y.
\tag{OSRR2}
\]

独立展开核对：其未归一化自旋表达为
\(E_0[\sigma_x\sigma_y\sinh b_y
e^{\sum_{z\ne y}b_z\sigma_z}]\)；
用 \(e^{-b_y\sigma_y}=\cosh b_y-\sigma_y\sinh b_y\)，除以 \(L m_x\)，即得所示式。\(x=y\) 时 \(G_b(x,x)=1\)，没有删去对角。\(b_y=0\) 时右端为零，无除零。

若根物理组件 \(C_x\) 被限制在一个有限确定集 \(D\)，每条物理边的两端计数与零 cut 共同说明 \(|A\cap C_x|\) 为偶数；与 \(\{x\}\) 对称差后，其 ghost 奇点数为正奇数。因此
\[
\{C_x\subseteq D\}
\subseteq\{|(A\triangle\{x\})\cap D|\ge1\}.
\]
这是有限事件上的确定性命题，适用于完整整数物理电流。作者没有先把 \(D\) 换成自适应随机区域再应用固定区域均值，也没有只看一个路径骨架。

对确定 \(D\) 作 union bound，令
\(K(B)=\sup_{0\le z\le B}\sinh z\cosh z/z\)，其中零点连续延拓为一。丢弃 OSRR2 中的负项后，先拆 \(G_b=\Gamma_b+mm\)，才用 GHS：

\[
P^{\{x\}}(C_x\subseteq D)
\le K(B)\left[
\frac{t}{s\,m_x}\sum_{y\in D}w_yG_0(x,y)
 +\sum_{y\in D}b_y m_y\right].
\tag{OSRR3}
\]

OSRR1 支付第一个分母；第二项没有 \(m_x^{-1}\)。这一步正是 OSR10 的关键。

实际响应根律为
\[
\mathbb Q_{\rm resp}(dn,x)
=\frac{b_xm_x}{M_1}\,\mathbb R_b^{\{x\}}(dn),
\qquad M_1=\sum_xb_xm_x=t p'(t).
\]
将 OSRR3 乘以此真实根权并求和，第一项中的 \(m_x\) 精确消掉，第二项只需根平均不超过上确界：

\[
\mathbb Q_{\rm resp}(C_x\subseteq D_x)
\le K(B)\left[
\frac{t^2}{s^2M_1}
 \sum_x\sum_{y\in D_x}w_xw_yG_0(x,y)
 +\sup_x\sum_{y\in D_x}b_y m_y\right].
\tag{OSRR4}
\]

再将 OSRR1 乘 \(b_x\) 求和，
\[
M_1\ge\frac{vt^2}{1+vt^2/2}.
\tag{OSRR5}
\]
因此 OSR12 的第二项不需要额外的 \(1+vt^2\) 损失。若直接先给 \(G_b\) 整体加一个标量因子再平均，会人为制造更短的窗口；作者没有这样做。此处根不是均匀采样，也不是在有奇点事件下直接挑根。

## 4. 完整电流 Palm 与零场端点

设 vacuum 增强电流的 ghost 数为 \(k_z\)，总出现数 \(J=\sum_zk_z\)，奇点集 \(A=\partial_E n\)。阶乘权逐项去掉两个同址出现不改变源边界，因此
\[
EJ=M_1,\qquad E(k_z)_2=b_z^2,\qquad
0\le M_1-\mu\le q,
\quad
\mu=E|A|,\quad q=\sum_zb_z^2.
\tag{OSRR6}
\]
这里利用整数不等式 \(k-1_{\{k\ {\rm odd}\}}\le k(k-1)\)。这对 \(k=0,1,2\) 的边缘值也成立。

标记一个 ghost 出现并删除这个出现时，\(k_x/k_x!=1/(k_x-1)!\) 产生增强源 \(\{x,g\}\)，物理 current 保持原来的整套整数边数。将删除后的全图权重归一化，所得物理 current 与根联合律正好是 \(\mathbb Q_{\rm resp}\)；分母是 \(EJ\)，而根权是 \(b_xm_x/EJ\)。这验证了 OSR14 的 Campbell 解释及其实际物理律。

另一方面，给定物理 current，
\[
E(k_x\mid n)
=b_x\coth b_x\,1_{\{x\in A\}}
 +b_x\tanh b_x\,1_{\{x\notin A\}},
\]
在 \(b_x=0\) 处采用真实零 ghost 数的延拓。该密度逐点不小于 \(1_{\{x\in A\}}\)。真正奇点 incidence 律是
\[
\mathbb P_{\rm odd}(dn,x)
=\frac{1_{\{x\in A(n)\}}}{\mu}\,
  \mathbb R_b^\varnothing(dn).
\]
也就是先按奇点数对 current 加权，再在其奇点中等权选根。故 \(\mathbb Q_{\rm resp}\) 含有质量 \(\mu/M_1\) 的此概率分量，给
\[
\|\mathbb Q_{\rm resp}-\mathbb P_{\rm odd}\|_{\rm TV}
\le1-\frac{\mu}{M_1}\le\frac q{M_1}.
\tag{OSRR7}
\]
这里 TV 采用事件上确界规范；它是上界，未把可能重叠的剩余分量误认成恰好 TV。

指定地点的改变源密度也直接由 \(\tanh b_x\) 的两个奇偶因子得到。设 \(u_x=\tanh b_x>0\)，\(p_x=P_{\rm vac}(x\in A)\)，则
\[
m_x\mathbb R_b^{\{x\}}
=\left(u_x1_{\{x\notin A\}}+
u_x^{-1}1_{\{x\in A\}}\right)\mathbb R_b^\varnothing.
\]
两奇偶支持互斥，故与 vacuum 条件 \(x\in A\) 的 TV 恰为
\(\varepsilon_x=u_x(1-p_x)/m_x\)，只在所需条件概率为正时使用。OSRR1 给
\[
\varepsilon_x\le
\left(1+\frac{vt^2}{2}\right)\frac{w_x}{F_H(x)}.
\tag{OSRR8}
\]
作者在原尺度先将这上界做成小于一，因而同时支付 \(p_x>0\)；全局情形同理由 \(q/M_1<1\) 支付 \(\mu>0\)。

小场处全局分子 \(q=t^2\sum w^2/s^2\) 与 OSRR5 的 \(t^2\) 消除，局部分子 \(b_x\) 与 OSRR1 的 \(t\) 消除。所有区间陈述均是 \(0<t\le T_N\)，没有把本身未定义的 \(t=0\) Palm 概率作为必要端点。均匀性真实延伸到任意接近零的正 \(t\)。

OSR19 的单个 ghost 出现概率亦正确。其分子是 \(tF_H(x)/s\)，其分母为 \(L(t)m_x\)；再用上响应界及 \(L(t)\le e^{vt^2/2}\) 得下界 \(e^{-vt^2/2}\)。给定这个分量，另一个标签按 \(w_yG_0(x,y)/F_H(x)\) 分布，完整物理律为零场 \(\{x\}\triangle\{y\}\) 源律。这个下界只在有界 \(t\) 上提供固定质量，稿中没有用它支付增长 \(T_N\) 的全部窗口。

## 5. 原 Schwartz 全源及固定完整核心捕获

对一个固定非零非负 Schwartz 函数，令 \(w_N(x)=f(x/N)\)、\(n_N=\lceil N\rceil\)，\(V_N\) 是原自由临界态中的全源方差。以下来源合同经过实际证明范围核查：

- 临界 \(\chi_n\to\infty\)、\(\chi_n\le Cn^2\)，以及所有 \(m\ge n\) 的滑动比例界 \(\chi_m/m^2\le C\chi_n/n^2\)；
- 整体平移后的盒行和不超过固定倍数 \(\chi_{2r}\)；
- 完整临界自由核心与原态的二点差不超过有限个反射像二点函数；
- 对距离至少固定倍数 \(n\) 的像点，\(G(z)\le C\chi_n/(n^2|z|)\)。

这些是已读 BS11–BS19、CS20–CS22 以及已采用且本人本批实际读过的 infrared 修复接口。没有用未经量化的热力学收敛来替代它们。

先用衰减任意快的 dyadic Schwartz 盒包络、盒行界和滑动比例界，得到全空间而非截断源估计
\[
V_N\asymp_f N^3\chi_{n_N},\qquad
\sum_x w_N(x)+\sum_xw_N(x)^2\le C_fN^3,\qquad
\sup_z F_N(z)\le C_f\chi_{n_N}.
\tag{OSRR9}
\]
有一个固定正平台便给方差下界。这里 \(f\) 的平台无需以原点为中心；固定中心位置和所有 Schwartz 半范数吸收到 \(C_f\)。这部分不要求紧支撑，也不丢弃任意远的尾。

选择 \(f\ge a_0>0\) 的较大固定平台，并令 \(U\) 为其内部较小平台。每个 \(x/N\in U\) 的周围包含一个 \(\delta N\) 小盒，故
\[
F_N(x)\ge a_0\chi_{\lfloor\delta N\rfloor}
\ge c_f\chi_{n_N}.
\]
第二步是固定倍率比较，不能从单调性单独得到，但恰由已支付的滑动比例界得到。所有取整可由一个固定 \(N_f\) 吸收，保持所有实 \(N\ge N_f\)。

现取 \(R=\lceil LN\rceil\)，要求有限外图 \(H\) 包含完整 \(\Lambda_R\)，并保留其所有内部边的 \(\beta_c\) 耦合。平台上的 \(x,y\) 位于固定 \(O_f(N)\) 区域。只要固定 \(L\) 足够大，BS 的反射像距离至少 \(R\) 且超过所需的固定倍数 \(n_N\)。反射估计与点尾界合成
\[
0\le G(x,y)-G^{\rm f}_{\Lambda_R}(x,y)
\le C_f\frac{\chi_{n_N}}{n_N^2R}.
\tag{OSRR10}
\]
对平台上 \(O_f(N^3)\) 个 \(y\) 按 \(w_N(y)\) 加权，丢失至多
\[
C_f\frac{N^3\chi_{n_N}}{n_N^2R}
\le\frac{C_f}{L}\chi_{n_N}.
\tag{OSRR11}
\]
令固定 \(L_f\) 足够大，可逐个支付 \(U\) 内所有根的下行和。然后在外部添加任意非负且不超过 \(\beta_c\) 的最近邻边，零场 GKS 保证二点函数不会减小；与原全格子比较又不会增大到超过原态。于是
\[
F_H(x)\ge c_f\chi_{n_N}\quad(x/N\in U),
\qquad \eta_f\le v_H\le1.
\tag{OSRR12}
\]
方差下界来自对 \(U\) 的这些行再按 \(w_N(x)\) 求和，数目为 \(O_f(N^3)\)，分母仍为原 \(V_N\)。捕获结论对外域深度、形状及允许的耦合选择一致，不要求均匀临界外部。

这个计算核实 OSR24–OSR25 的“固定倍率完整核心”已真正支付，而不是隐藏了随 \(N\) 趋于无穷的外倍率。若删去核心内部边，反射比较的下模型消失；孤立保留顶点的反例准确标明该假设边界。

## 6. 两个空间误差、所有实尺度及增长磁场窗口

对于整数 \(1\le r\le N\)，局部零场行和和原源强度分别给
\[
\sum_{y\in B_r(x)}w_N(y)G_{H,0}(x,y)
\le C_f\chi_r,
\qquad
\sup_x\sum_{y\in B_r(x)}b_y m_y
\le C_f t^2\frac{(r+1)^3}{N^3}.
\tag{OSRR13}
\]
第二式用 \(m_y\le tF_H(y)/\sqrt{V_N}\)、OSRR9 的全空间行上界和原方差下界。将第一式再乘 \(w_N(x)\) 求和并除以 \(V_N\)，得到实际响应平均所需的 \(\chi_r/\chi_{n_N}\)。这一步使用原全源 \(\ell^1\) 规模而不需要只在平台选根。

因此在 \(\|b\|_\infty\le1\) 时，对所有平台根的单源律，以及对完整响应根律，都有
\[
P(C_x\subseteq B_r(x))
\le C_f\left[
(1+t^2)\frac{\chi_r}{\chi_{n_N}}
 +t^2\frac{(r+1)^3}{N^3}\right].
\tag{OSRR14}
\]
第一项来自截断协方差；第二项来自 \(mm\)，在实际根平均中没有再乘第一项的场因子。两项均不可隐去。

设 \(T_N^2=o(\chi_{n_N})\)，
\(\kappa_N=(1+T_N^2)/\chi_{n_N}\to0\)，
\(r_N=\lfloor\kappa_N^{-1/4}\rfloor\)。
独立核算：

1. \(\chi_{n_N}\le Cn_N^2\) 使 \(r_N\le C_f\sqrt N\)，故充分大时 \(1\le r_N\le N\) 且 \(r_N\to\infty\)。
2. \(\|b\|_\infty^2\le C_f T_N^2/(N^3\chi_{n_N})\to0\)，所以统一使用 \(K(1)\) 合法。
3. 用 \(\chi_r\le Cr^2\)，第一误差不超过 \(C_f\kappa_Nr_N^2\le C_f\kappa_N^{1/2}\)。
4. 第二误差不超过 \(C_fT_N^2\kappa_N^{-3/4}/N^3\)。写成
\[
\kappa_N^{3/4}
\frac{T_N^2\chi_{n_N}^{3/2}}
     {(1+T_N^2)^{3/2}N^3}
\le C_f\kappa_N^{3/4}
\]
即可核实稿中的指数，取整只改变固定常数。

故 OSR29 的 \(C_f\sqrt{\kappa_N}\) 界同时控制两种真实根律，且对每个 \(0<t\le T_N\) 和所有允许有限外图一致。这里没有先固定一个正 \(t\) 再误报窗口一致性。\(T_N=0\) 时区间为空，不产生未定义概率。

OSRR7、OSRR8 与 OSRR9、OSRR12 给全局和逐点两个 Palm 误差至多 \(C_f\kappa_N\)。分母的正性在充分大 \(N\) 同时得到。因此它们还把同样逃逸结论转移到正确的奇点 incidence 联合律和指定平台奇点条件律。

在固定有界磁场区间，任意 \(r_N\to\infty\)、\(r_N^2/\chi_{n_N}\to0\) 均可用：红外上界保证 \(r_N/N\to0\)，自动消除第二项。取整的 \(c_T\sqrt{\chi_{n_N}}\) 在足够小的 \(c_T\) 下给至少二分之一逃逸概率也正确，但没有证明某个自旋相关长度指数。逃出半径 \(r\) 的最近邻组件至少包含长于 \(r\) 的物理路径；这提供直径或点数下界，尚不提供体积 \(N^3\) 或多个奇点的同组件相遇。

## 7. 近对记录及 Gaussian 兼容性

OSR31 保留同址不同出现的阶乘对角。去掉两次 ghost 出现，含对角在内均得到
\[
E\mathcal N_r
=\sum_{|x-y|_\infty\le r}b_xb_yG_b(x,y).
\]
拆成 \(\Gamma_b\) 与 \(mm\)，分别使用局部行和、全源强度及 \(M_1\le vt^2\le t^2\)，得到 OSR33：
\[
E\mathcal N_r\le C_f\left[
t^2\frac{\chi_{\max(1,r)}}{\chi_{n_N}}
 +t^4\min\!\left\{\frac{(r+1)^3}{N^3},1\right\}\right].
\tag{OSRR15}
\]
只用原分母上界的这一结论确实允许任意删除后的有限子图，不需要 OSRR12 的方差下界；因此它的图类与单根逃逸图类不同。非空近对至少贡献两个有序对，概率界的二分之一正确。简单奇点记录由实际 ghost 奇偶映射得到，其近对只能更少。

在增长磁场下，要整个点记录无近对，必须同时控制
\(T_N^2\chi_{r_N}/\chi_{n_N}\) 和
\(T_N^4(r_N+1)^3/N^3\)。
后者的 \(T_N^4\) 不能替换成单根估计中的 \(T_N^2\)。作者明确区别了两个命题，故没有把全点记录稀释的更强条件误当作已经支付。

直接从 OSG18 的 Poisson 对生成泛函二次微分，来自同一对的有序两端贡献为
\(\sum_{\rm near}b_xb_yG_0(x,y)\)，不同对的贡献为
\(\sum_{\rm near}\mu_x^{\rm G}\mu_y^{\rm G}\)。
当 \(x=y\) 时一个 loop 有两个可区分出现、贡献两个有序对，与 Poisson 对强度的 \(1/2\) 因子精确抵消。OSR34 的规范因而正确，同一 OSRR15 同样适用于该参考律。

这核实作者的停止升级：近对稀释本身不能制造相对参考律的正 TV，也没有为这个仅有标签的参考律凭空添加物理 current 路径。相应零点或第四缺陷的正下界仍需要新输入。

## 8. 固定可和源的无限完整电流

这里单独验证实际构造，而不从奇点边际存在性推测物理组件存在。

**固定参数与自旋极限。** 先固定一个足够大的实 \(N\) 和 \(t>0\)，使已述原源分母为正。此时 \(b=t w_N/\sqrt{V_N}\in\ell^1\)，
\(\exp(\sum b_z\sigma_z)\) 是有界的全空间可测函数，其截断误差由确定的 \(\ell^1\) 尾一致控制。原临界自由立方盒零场自旋极限遂给出 OSR35 的局部有界 tilt；带有限自旋插入、原源矩及零场加权行和也收敛。这里只需要该原自由态，没有替換成 homogeneous 正场态。固定 \(N\) 的紧 \(t\) 区间上，自旋层面的控制可以一致。

**有限物理边坐标。** 对固定有限边集 \(D\)，用计数生成因子 \(z_e^{n_e}\) 等价于将这些边的耦合改为 \(J_ez_e\)，除以原归一化常数。由有限自旋配分函数比直接得到 OSR36；去一个物理边出现给
\(E n_e=J_eG_b(e_-,e_+)\le J_e\)。
所以有限计数向量紧，所有子序列极限具有同一在 \([0,1]^D\) 上的 PGF，后者唯一确定 \(\mathbb N_0^D\) 上的概率分布。有限边极限一致，Kolmogorov 延拓给完整可数边过程，整个自由盒序列局部收敛。

计数向量的状态空间可数且离散；紧性与逐原子收敛还给这个有限向量的 TV 收敛。因此不止光滑生成函数，任何只依赖这些有限整数边数的事件概率均可传递。稿中没有主张无限全部物理边的外盒 TV 收敛。

**单源分母。** 在同一 PGF 的自旋分子插入 \(\sigma_x\)，分母除以 \(m_{H,b}(x)\)。固定 \(N,t,x\) 时，其极限严格正：在当前原格子非零非负源下，零场带根行 \(F_N(x)>0\)，OSRR1 给正下界；或者保留到一个正源点的有限正耦合路径。因而充分大的盒中 \(m_{H,b}(x)\) 有固定正下界，物理边均值不超过 \(J_e/m_{H,b}(x)\)，同样构造实际完整单源律。这一构造阶段没有声称其分母界在变化的 \(N,t,x\) 上自动一致，原尺度一致性另外由 OSRR12 支付。

**ghost 联合律与可和尾。** 加入有限多个 ghost PGF 因子，就是加入有限局部扰动 \(b_z(z_z-1)\sigma_z\)。同样得到物理边与 ghost 边的联合有限坐标极限。vacuum 的均值 \(E k_z=b_zm_z\le b_z\)；固定单源律的均值不超过 \(b_z/m_x\)，在足够大有限盒也有统一的固定参数版本。可和尾保证每次固定源下总 ghost 数有限 a.s.，以及外部有任一 ghost 出现的概率可一致做小。

再明确一个均值传递细节：有限 ghost 坐标的二阶阶乘矩，在 vacuum 和固定单源律中都恰为 \(b_z^2\)，因为去掉两个同址 ghost 出现不改变增强源。因此其二阶矩有固定界，均值具一致可积性。也可从给定物理奇偶后的两种明确 ghost 条件均值直接传递；二者都避免仅用弱收敛交换无界计数均值。与上面的可和尾合并，足以支付稿中 \(M_1\)、\(\mu\) 的固定源传递。

若要直接传递总 count 的二阶或更高标量矩，还有明确的一致可积性来源。定义 \(Z_{H,B}(b)=E_{H,0}[\sigma_B e^{\sum_z b_z\sigma_z}]\)，对 \(B=\varnothing\) 或固定 \(\{x\}\) 的完整增强 current，任意固定 \(\lambda>0\) 有
\[
E_{H,b}^{B}e^{\lambda J}
=\frac{Z_{H,B}(e^\lambda b)}{Z_{H,B}(b)}.
\]
分子绝对值不超过 \(e^{e^\lambda\|b\|_1}\)，而固定参数分母在充分大盒中有正下界（vacuum 至少为一，单源由上面的 \(m_{H,b}(x)\) 支付）。因此所有总 count 固定阶矩一致可积；这项固定源控制没有被扩展为变化参数的统一指数预算。

**奇偶范围。** 每个物理顶点只有有限多 incident 边，其局部源奇偶约束在联合有限坐标极限中保留。有限 ghost 尾还使整个 ghost 奇偶记录的分布由有限坐标逼近，故 vacuum 的奇点集是有限偶集。由此不能推出其与某个无限物理组件的交集为偶数；作者明确没有作此推断。若一个根组件被限制在有限球内，它本身是有限图的零 cut 组件，这时才可以使用有限组件奇偶证明 OSRR3。

**完整 Palm 密度。** 在 \(b_x>0\) 的固定点，OSR17 的 Radon–Nikodym 因子只取两个有限值，取决于该点有限 incident 边的奇偶。它与所有有限 cylinder 联合传递，再由单调类扩展给全部物理边 sigma 代数上的等式。因此 OSR18 是完整物理律比较，不是只比较奇点标签。

同理，固定根 \(x\) 的 Campbell 密度
\(E(k_x\mid n)/M_1\) 也是有限奇偶坐标的有界函数。先对有限根集合传递，再以
\(\sum_{x\notin K}b_xm_x\le\sum_{x\notin K}b_x\)
控制响应根尾；奇点 incidence 尾由 \(p_x\le b_x\) 控制。固定 \(N,t\) 的正分母 \(M_1,\mu\) 已知，故 OSRR7 是无限完整物理 current 与根的合法比较。这不依赖“在无限 current 上随意选一个奇点”的未归一化操作。

**组件事件与极限顺序。** 判断 \(C_x\subseteq B_r(x)\)，只需看球内边和横跨球边界的边：先用球内支持确定根的连通部分，再看该部分是否有正跨界边。即使某些球内的其他组件有跨界边，它们也不影响这个判断；仍是一个有限坐标事件。故其概率在刚构造的有限向量 TV 极限中收敛。响应根情形先限制根到有限集再用可和尾，因而得到同样结论。

每个固定 \(N,t\) 的构造完成之后，原有限估计已经对所有 \(t>0\) 逐点成立，并有显式与外盒无关的统一常数。于是可以直接在最终律上取 \(0<t\le T_N\) 的上确界。这里没有交换移动 \(t,N\) 与热力学极限，更不需要证明无限组件具有有限组件的全局奇偶。

## 9. 实际来源读取与信用边界

以下是本 reviewer 的实际读取范围，不能与作者交接中的更大范围相加，冒称本人读过未读页。行号均为所列冻结字节中的 LF；单独注明同批此前实际阅读的范围，可复用而未重跑旧检查。

| 本 unit 来源 | 本人实际 proof/read 范围 | 字节 / LF；Git blob |
| --- | --- | --- |
| field-scale-07.md | LF 1–174，完整 §1–§2 / FS1–FS14 与后续桥接开头；实际只采用局部谱下界 | 23,019 / 370；d930388cc8d84776a8191e8303da838497c12a49 |
| [review-field-scale-07.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-field-scale-07.md) | LF 1–55，包含所用局部正谱与实响应审查 | 10,571 / 73；22b4a57ae6c8e50185355ccb4935cca00459fed6 |
| boundary-scale.md | LF 140–290，BS11–BS19 的反射、滑动比例、点尾及原源尺度证明 | 35,600 / 620；8b43886278ba9d2129945e87e7a6e660b38796e9 |
| [review-boundary-scale.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-boundary-scale.md) | LF 1–55，所用反射及红外修复的审查范围 | 12,223 / 158；a57abdf2db754fbf4f0104c331bc743d75d37eca |
| cycle-scale.md | LF 240–345，完整 CS20–CS22 全空间盒行论证及随后上下文 | 28,744 / 486；c2b96eafc86eca0f32854a6834abc84174f35ee7 |
| spatial-field-response.md | LF 1–140，实际增强图规范、ghost 奇偶与 SFR8 物理边际；后续显示只是上下文 | 25,922 / 372；fbbf83d0c3a8588b92fc46051f74888a8629f34d |
| odd-source-gas.md | 本次 LF 1–110、211–245；本批此前实际读 LF 125–211。采用真实阶乘 ghost 权重、重复预算及 OSG18 Poisson 对规范 | 26,256 / 423；49e08922eb59f3782205d2d406f34d19ac55e7ec |
| [infrared-source-reconstruction.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/infrared-source-reconstruction.md) | 本批此前完整读 LF 1–206；此审不重复旧程序。只沿已审 BS 合同使用修复后的比例/点尾输入 | 10,156 / 206；74be3e4f0ebe1d3653678ce21c3c92c391a4ee83 |

以上实际本地字节的 SHA256 也作了重新计算：

- FS：1d6c58554cbe6f9f57c5ebe0928b05f3cbfcd65f90dd16d53d280a9aad047879；其 review：1bbcdcb137df5a88f37d39fadaea6b3da5cde26a5ed0a390cd405e8c31669f72。
- BS：2e50f8ef469f33b51668371cb58ffefc7f7cba204d653a30421462b9d62fab12；其 review：673f4729473011a9b08e77d86952d2cb3324b50a44f2ac061fa99a2a08113296。
- CS：1a41661b73582a2ee553d63866ea2264610aff17b232cea72b425776097511fb。
- SFR：99e9398587e47b69c1c776364c547d3fee42af1823e280ab8c2f3b6e4d1274af。
- OSG：b4680bf505bc9ae80ec99d987a7d5ee3cf3e45a079e72a6d074fcdead97564b5。
- Infrared 修复：e9f4b0cb0af2ae5f489d5f1ab383aef46960e107ee4f9c1b3d872fb217a2ccad。

peer 来源来自作者按同一固定快照保存的只读精确副本。本 reviewer 重新计算实际副本的 blob/SHA256 匹配交接，并直接读下列使用范围；未独立二次远程下载，未把作者的完整 peer 阅读或任何 peer review 计为本人阅读：

| peer 主稿 | 本人实际读取范围 | 字节 / LF；Git blob；SHA256 |
| --- | --- | --- |
| [ROH](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/regional-odd-source-count-and-single-color-hit.md) | LF 92–130、180–198；ROH10 的局部奇数强度及 ROH18 的实际物理源律完整所用推导 | 28,004 / 305；22937b26a5cd86427a268a179be2b043718b4bf8；b591b772e8a9c02070384b5f79cb18aa74498626ef61a46be3579bff9a2801c4 |
| [OIA](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/odd-incidence-aggregation-and-radial-response.md) | LF 88–130、210–278；OIA8–OIA9、OIA19–OIA21 的实际权重与完整电流构造；其余为上下文 | 26,043 / 366；47806305e40f29f686af01624c92b196f93a735b；5e69bb5232d478e615eb9b8e10a6d27cfd9e7e85f007b99d29608e94cbe4842c |
| [ZCC](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/zero-field-complete-component-response.md) | LF 150–180；ZCC13 的固定源 PGF、紧性及有限/无限组件奇偶界线 | 28,896 / 334；8eb785064936b2f29383ca6025a00cf3a0e805c0；fd98a336052971da881b126a42ce41529e6a948aa5449e463e16f783c3f47edd |

副本所在目录为 /workspace/scratch/4c66b6323be0/batch-13-odd-response-source/。本审采用的有限电流强度、改变源与 PGF 构造另在 §§2–4、§8 直接重建，因此没有把 peer 的区域零点定理、聚合到第四缺陷估计或外域完整归一化定理当作 OSR 逃逸的前提。peer 来源地位平等；相同 elementary 接口的先有信用已保留。

本审没有新取 primary paper，也不把经典 Lee–Yang、Newman、Herglotz、GHS 或已有 CJN/ADC 读史称为新全文审计。那些前提按已经采用的本 unit 证明与明确审票范围继承。此次对实际新增的有限核心、Palm 和完整无限 current 接口，直接解析重建已足以裁定，未出现必须继续检索的具体未解来源问题。

## 10. 复核过程、失败检查与交付界线

主稿 417 LF 与交接 95 LF 已完整阅读，分段输出均实际读完。随后针对具体风险读取所列旧 proof 与 peer 范围；先前 rg 仅定位，未把目录或摘要当作证明。冻结对象在审查后重新按字节核对相同。作者已获知实质 PASS，无需变更对象；本审没有要求无证据的重复验证。

除符号逐式核算外，实际进行了以下反方向检查：

- 去掉核心假设时，孤立保留顶点的物理组件恒为单点，\(F_H=w_x\)，故绝不能仅凭原大方差分母得逃逸；作者保留了这个确切反例。
- 以有奇点的无偏 vacuum 条件律替代奇点 incidence 加权律会改变 current 与根先验；实际公式使用 \(\mu^{-1}1_{\{x\in A\}}\mathbb R_{\rm vac}\)，未作错误替代。
- 不先拆 \(\Gamma+mm\) 会给根响应第二误差多加磁场因子；冻结 OSR12 保留了正确消除。
- 全 ghost 近对的 \(t^4\) 项与单根的 \(t^2\) 项不同；两种增长条件在稿中明确分开。
- 已构造的可和源总 ghost 奇偶不允许对无限物理组件求有限图度数和；作者只在被固定有限球限制的组件上使用该论证。
- 单根长组件可以仍只承载一个相关奇点；这里没有新的三奇点/四奇点接触下界，不能从直径信息自动支付非高斯正幅度。

没有编写、运行或重跑数学程序、枚举、模拟、符号 checker。工具仅用于读源、记录及校对字节/行/hash 等静态身份；Python 均经 uv run。一条只读 git status 尝试返回当前 sparse source 目录不是 git repository；未据此声称检查过工作树，也没有初始化或更改仓库。无需 shell git 才能按 Git blob 规范校验这些送审字节。

本审票首次写入后完整读回，发现本票转录的 OSRR14、OSRR15 两个第二项前漏写加号，已在本票冻结前修正；送审 OSR 主稿的对应公式始终正确。同时把总 count 高阶矩的固定源指数预算写明，避免将单坐标一阶一致可积性误作总二阶矩控制。此修整没有改变审查判定或送审对象。

本批新增的这份审票是唯一由本 reviewer 为 OSR 写入的文件。完整原题仍 OPEN。可接续使用的已审接口是原尺度单奇源长物理组件、对应真实 Palm 律，以及独立近对误差；下一步若要得到非高斯机制，仍须给实际多奇点共同附着或非线性外域响应一个与尺度一致的正下界。
