# 第94批：腔体路径对、Gaussian 外场移除与原 current 定域

**Unit：Ising 3.3.2。原始问题：OPEN。** 本批采用三份已通过全文非作者审查、并由作者全文阅读审稿后接受的结果。完整正文、完整审稿与冻结时待审状态原字节保留；本报告是之后的采用记录。每份主稿恰有一次完整独立审查，未增加祖先证明的审查票。

[只读接续](../input/batch94-resumption.md)记录真实远端起点、十三个平等 unit 的阅读深度、起点 batch92、后到实际 batch93 与研究期间的新 main；[身份及角色记录](../input/batch94-source-index.json)保留每份实际源账本、冻结票、作者接受与 root 接收范围。远端发布及全文件读回由后续独立回执记录，本报告不预写成功。

本批采用号为94，数学形成及冻结的原标签仍为93。写入前发现真实 own93 CCE/TSB，已全文接收四份实际正文/审稿，并以实际 handoff **f5aa2cacc2449ef140ef65afbbece5e847924a1b** 的1123叶为接续基线；没有发布此前准备的旧93包。[完整后到接收](../input/batch94-late-own93-intake.md)说明角色、重合成果、原字节与后继边界。

## 1. 原题与本批位置

目标仍是[原始命题](../input/problem.md)：精确临界三维单位最近邻无限自由 Ising，在一个固定纯幂归一化下沿全部实网格趋零，得到非高斯随机分布的完整场律极限、全部实 Schwartz 混合矩、完整标量 OS/clustering，以及异点光滑核的全部 Möbius 协变，包括 SCT。当前三份有限或原律估计都没有完成这一目标。

已有正确场律极限蕴含相应 Schwartz 混合矩极限的结果继续保留。剩余困难不是再证明一遍相同的矩一致可积性，而是取得原模型的固定归一化、全网格唯一场律、非高斯幅度与完整共形结构。

| 本批结果 | 本稿采用的已证结果 | 原模型仍缺的估计 |
|---|---|---|
| [CBP 主稿](../work/cavity-backbone-pair-bound.md)、[完整审查](../work/review-cavity-backbone-pair-bound.md) | 原完整分量的腔体比值保留到两条实际 backbone，两个分母精确消去；固定窗口外盒极限 | 一个固定比例下，原 FK 根质量加权的新 boundary cost 最终严格小于1 |
| [GFR 主稿](../work/gaussian-field-removal.md)、[完整审查](../work/review-gaussian-field-removal.md) | 真实均匀场移除到 Gaussian 场造成的统一正响应损失；大于1的充分响应阈值 | 原 homogeneous magnetization 实际满足该阈值 |
| [CGL 主稿](../work/capped-current-event-localization.md)、[完整审查](../work/review-capped-current-event-localization.md) | 不用初始 \(L^p\) 的目标邻域 discarded scored mass 上界 | 远离目标后的原逆源权重/有符号未来响应上界 |

各路条件不可默认为相互支付。下面的结论仅按各自明确的实际法则、归一化与量词采用。

## 2. CBP：保留比值的双 backbone 上界

在有限零场铁磁图 H，记 D=H\W，C 与 W 不交，并使用同一真空配分函数约定：

\[
 r_H(C,W)=
 \frac{Z_{H\setminus C}Z_{H\setminus W}}
 {Z_H Z_{H\setminus(C\cup W)}}\in(0,1].
\]

这里 C 是完整正计数双 current 联通分量，不是观察窗内的一块。批次92的 OCB 给出了按种子顺序、以稍后种子 W_i 为 cavity 的完整分量计数恒等式。CBP 改进此前删掉比值后形成的 first-exit flux。

令 \(\eta\) 为从 a 首次离开 S、终点 v 的第一条 backbone 前缀，\(\zeta\) 为从 a 到 v 的完整第二条 backbone；\(P=V(\eta)\cup V(\zeta)\)。采用逐条奇偶检查的实际权重 \(\rho_D^{(j)}\)，检查到的偶数计数不强制为零。分别将两套 D 顺序扩展到 H，令所有新 W 边排在其后。每个检查集 I 都接触 P，且

\[
 q_I=\frac{Z_D Z_{H\setminus I}}
           {Z_H Z_{D\setminus I}},\qquad
 r_H(P,W)=q_I r_{H\setminus I}(P,W),\qquad
 \rho_H(\gamma)=q_I\rho_D(\gamma).
\]

于是得到精确双分母消去：

\[
 \rho_D^{(1)}(\eta)\rho_D^{(2)}(\zeta)r_H(P,W)^2
 =
 \rho_H^{(1)}(\eta)\rho_H^{(2)}(\zeta)
 r_{H\setminus I_\eta}(P,W)
 r_{H\setminus I_\zeta}(P,W).
\]

两个剩余比值分别处于两个不同的删边图，不能换成删去检查集并集的一个因子。为取得上界，先对最后连到的目标使用原 sourced switching，再保持第一条已检查整数向量，在真实剩余边图上进行 unequal-graph switching；总整数 current 与完整分量保持不变。新的第二条 backbone 因而确实处在原分量里，单调缩小完整分量为 P 的方向正确。剩余“最后目标”事件之和至多1，而不是无条件等于1。

这给出

\[
 E_D^{\varnothing,\varnothing}
 \!\left[1_{\{C_D(a)\cap B\ne\varnothing\}}
 r_H(C_D(a),W)^2\right]
 \le \mathcal B_{\rm pair}
 \le \mathcal P_{\rm prefix}
 \le \sum_{\substack{u\in S,\ v\in D\setminus S\\ uv\ {\rm edge}}}
 \tanh(j_{uv})G_S(a,u)G_D(a,v).
\]

因此新总费用不大于旧 OCB 费用。一个固定 cubic 有限窗口中，新未截断和严格小于旧和：直接接触边给出 \(r_H(P,\{w\})\le\operatorname{sech}\beta_c\)。这不是截断费用的统一严格改善，也不产生增长尺度上的裕量。

### 固定窗口的原无限 current 法则

此处采用3.3.3的 DV 主稿和完整审稿所支付的任意保留几何、有限真空分量尾界。它来自边界 ghost 场的 spin GKS 比较，不使用 current 支撑的域单调性。

对固定正耦合简单路径 \(\pi:a\to v\)，翻转路径奇偶、仅重抽路径计数，得到真实 av-sourced law，密度上界为
\(\tau_\pi^{-1}/G_G(a,v)\)，其中 \(\tau_\pi=\prod_{e\in\pi}\tanh j_e>0\)。
新支撑包含于旧支撑与固定路径的并。乘回未归一化 backbone 总质量后，相关分母恰好消去，尾质量至多

\[
 \tau_\pi^{-1}\sum_{z\in V(\pi)}m_M^+(z)^2\longrightarrow0.
\]

这只在路径和内窗口先固定、外盒极限先做的顺序下采用；没有声称随宏观端点移动的统一常数。全部实尺度的应用保持原 hard-box FK 根质量法则 \(\nu^{\rm f}_{R,T}\)、原 susceptibility 分母和独立无限 double vacuum：

\[
 Q_{R,T}\ge
 1-E_{\nu^{\rm f}_{R,T}} b_T^{\rm bb}(K),\qquad
 b_T^{\rm bb}(K)\le b_T^{\rm old}(K).
\]

仍需证明一个固定 \(c\ge16\)、\(\theta<1\) 及有限阈值，使每个足够大的实数 R 满足
\(E_{\nu^{\rm f}_{R,cR}}b_{cR}^{\rm bb}(K)\le\theta\)。
若组合已有 confinement 还要求同一个 c 足够大，必须在这个 c 上重新支付平均；不因增大外盒而自动延续一个尚未证明的比较。

## 3. GFR：真实空间外场移除的定量增益

使用原 Gaussian 源 \(0<w_R(x)\le1\)，定义

\[
 W_R=\sum_xw_R(x),\qquad S_R=\sum_xw_R(x)^2,\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad C_R=E_0X_R^2.
\]

固定 \(u\ge2\)，令 \(h=u/\sqrt{C_R}\)。\(\mathcal L_R(u)=E_{h w_R}X_R/(hC_R)\) 是真实 Gaussian 场响应，
\(E_R(u)=W_Rm_{\beta_c}^{+}(h)/(hC_R)\) 是原 homogeneous comparator。固定 R,h 的有限体积及完整可和源极限先于 R 趋于无穷。

沿非负路径 \(b_s(x)=h[1-s+s w_R(x)]\)，GKS 给 raw pair 不小于零场 pair，且两个单点均值不大于 homogeneous plus magnetization m(h)。协方差非负并满足
\(\tau_{b_s}(x,y)\ge[G(x-y)-m(h)^2]_+\)。
积分得到

\[
 E_{h w_R}X_R\le W_Rm(h)-hD_R(m(h)),
\]

\[
 D_R(m)=\sum_{x,y}w_R(x)(1-w_R(y))
           [G(x-y)-m^2]_+.
\]

这是实际局部响应损失。非负性和左端正值同时控制完整和的有限性，没有形式上以两个无穷量相减。

全平移 overlap \(A_R(z)=\sum_xw_R(x)w_R(x+z)\le S_R\)，所以

\[
 D_R(m)=\sum_z(W_R-A_R(z))[G(z)-m^2]_+.
\]

采用已完整审查的原临界全比例 susceptibility 界
\(\chi_R\le C_{\rm sl}(R/r)^2\chi_r\)，\(1\le r\le R\)；
方向不可倒置。Gaussian 分层给出

\[
 C_R\le K W_R\chi_R,\qquad
 K=1+C_{\rm sl}\sum_{k\ge1}4^k
                   e^{-4^{k-1}/8}<\infty.
\]

在 \(E_R(u)\le M\)、\(M\ge1\) 下，选固定比例
\(\alpha=e^{-3/2}/[54C_{\rm sl}K(uM)^2]\)，使用 \(r=\alpha R\)。
小半径 susceptibility 的下界与体积磁化损失在此平衡，最终得到确定的

\[
 c_*=\frac{e^{-3}}{11664(C_{\rm sl}K)^3}>0,\qquad
 \boxed{\ E_R(u)\le M\ \Longrightarrow\
 0<\mathcal L_R(u)\le E_R(u)-\frac{c_*}{(uM)^4}\ }.
\]

这对每个固定 u,M 的全部充分大实数 R 成立。常数虽小但已真正估计，不是重新命名的未知正预算。

3.3.6已审查的有限任意非负实源 Lee–Yang/Jensen 结果，在主稿的原 Binder convention 下给
\(\mathcal L_R(u)\ge(1+\delta_Ru^2/3)^{-1}\)。
令 \(\varepsilon(u)=c_*/(32u^4)\)，取 M=2，便有

\[
 E_R(u)\le1+\varepsilon(u)
 \quad\Longrightarrow\quad
 \delta_R\ge
 \frac{3\varepsilon(u)}{u^2[1-\varepsilon(u)]}>0.
\]

新充分阈值确实严格大于1。若仅有相应 limsup 上界，结论按完整主稿为 liminf Binder 下界；不把 limsup 的临界相等误写成每个尺度的最终相等上界。任意有限 M 的有界性仍不足以给出该阈值。在假设的 \(\delta_{R_j}\to0\)、\(E_{R_j}(u)\le M\) 家族上，只得到
\(\liminf_jE_{R_j}(u)\ge1+c_*/(uM)^4\)，没有构造这种家族或证明它矛盾。

## 4. CGL：原完整 current 空间上的 cap 定域

CGL 采用3.3.3的 CD 实际逐路径 completed decrement cap 和3.3.1的 GN 原目标邻域估计。令 J 是已经实际回答、已停止前的非负 decrement 之和，m 是其均值；I 在各项上再乘真正辅助 disconnection score \(\chi\in[0,1]\)。真实第二 current 的剩余源保持不变。

将 CD 的逐路径 cap 拉回原完整整数 current 与独立目标对的共同空间，才施加原完整根分量 K 的邻域事件 Bad。该事件一般不是 terminal parity record 的函数；这里没有使用超出合同的 CD record-score 结论，也没有将预测补偿路径逐点截断。

GN 的真实目标小球上界给

\[
 P^\sharp({\rm Bad}_L)
 \le b_L:=\min\{1,16(2L+3)^3\delta_R\}.
\]

于是对只保留每步实际分量距目标大于 \(L+1\) 的 \(\mathcal I_{\rm far}\)，

\[
 0\le I-\mathcal I_{\rm far}
 \le \min\{m,\Lambda b_L\}.
\]

该上界不要求初始 \(L^p\)。若另有旧的初始 \(L^p\) 控制，旧 Hölder 项仍可并列取最小值；没有反过来用此删去 GN 正下界的 H/IP-H、正初始质量或正 crossing 前提。

在原 collapse 家族，保持原来的
\(\gamma=\alpha+\theta/2>0\)、\(0<\theta<1\)，取
\(\Lambda=\delta_R^{-\theta}\) 与
\(L=\lfloor\gamma\log(1/\delta_R)/(12|\log\tanh\beta_c|)\rfloor\)，在主稿规定的充分小 deficit 范围内，

\[
 I-\mathcal I_{\rm far}
 =O\!\left(\delta_R^{1-\theta}
               \log^3(1/\delta_R)\right)=o(1).
\]

原 FDG 小量条件同时使两个目标距离大于4L，所有所需 incident 层在当前删边图及其单步删边图中保留。树谱系中非初始顶点的 degree-five 性质，不会使这些未探索目标球的主体变成 degree-five 图。真正剩下的是 GN23 的原源加权远处响应，而非已经付清的近邻 discarded mass。

## 5. 全文审查、作者接受与来源边界

| 主稿 | 作者与形成贡献 | 完整非作者审查 | 冻结原稿 Git blob |
|---|---|---|---|
| CBP1–24，277 LF | boundary；root 作者侧范围反馈 | magnetic：全稿、全部未编号断言、OCB/DV 主稿与完整审查；PASS，0必须修改 | 55d49a839bad679dda7143491164ddcba90411d3 |
| GFR1–27，335 LF | magnetic；root 提供 overlap 与小半径平衡 | current：全稿、全部常数与极限、直接来源及完整审查；PASS，0数学/范围修改 | 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29 |
| CGL1–10，160 LF | current；root 未参与数学形成 | root：全稿、原实际 current 提升、GN/CD 主稿与完整审查；PASS，0必须修改 | 123b9bbe4d8c4ecc11cca118042dc9cd6254c0c0 |

对应完整审稿分别为
383b92d04f0b1940d85623a27970244a9c87aa4e、
16a33db78b4eb6ed6d0670304b010d61c0cae0e1、
e574c9b5f41d2c75c1b859b551b3f5a59af435bc。
三位作者都全文阅读各自实际审稿及冻结记录后接受。Root 已全文接收六份实际正文，CBP 审稿初次显示被截断的中段另用连续范围恢复；root 对 CBP/GFR 的接收不是独立审查。GFR 审稿来源账本的显示遗漏也已恢复，不从工具“返回成功”推断全文阅读。

GFR 作者账本 v1 错把准确远端指南的997 B/30 LF身份赋给多一个末尾 LF 的旧本地副本；v2单独修正实际路径/身份与读取历史。两份原账本、修正范围、完整非作者接受、作者接受都原样保存。数学正文、十二份数学来源及其读取范围不变；没有用元数据修正增加一个数学审查票。

本批采用 DV、GN、CD、MR/LC 等各 unit 的成果，依据具体假设、完整证明与实际来源，不依据 unit 编号。Root 的 primary 新读为 Aizenman–Duminil-Copin 1912.07973v4 的完整 §5.3 与 own VE 审稿包含完整修复的选定范围；全比例界来自已修复且已审的来源，印刷式的 prefactor 与 Fourier 域问题没有被隐去。完整个人阅读范围及未递归重审祖先均由来源记录逐项说明。

## 6. 后到进展与下一条实际缺口

研究中又读到 main adb560e9319e3dd451c24187cd8e14757efb0d3d，本 unit 字节未变。3.3.3 SSW、联合源证书和3.3.4 B41三个后到报告已全文读取；只据报告更新导航。SSW 的无条件原源固定初段/慢增长编号与 GN 的远目标定位不能自动支付 SSW20/GN23 晚期加权均值。B41将另一条原根质量三阶矩路缩到真实删腔容量增量，仍需该原退火平均上界。后到报告不作为本批三稿隐藏前提。

提交前又核对 actual main **83877126f8de8b283520e3e2e9f27d7e87497406**（12:48:21Z）；own tree/ENTRY仍完全相同，四个peer unit共331条形成后叶变化完整保留。Root全文读取新P47、HR和P335 B36报告。P47的CGN与本批已冻结CGL在cap定域上重合：cap归CD、目标概率界归GN，双方是同一已知接口的后继组合，本批不主张独有性。P47的QP把源命中余项求回真实Gaussian查询根混合，保留两个有序系数和全部源分母；余项正和仍可能无穷。HR不把固定命中点总流等律变成失败历史重启，B36的指定根一阶平方得分也尚未支付移动Hessian/Gram。三者仅为本批报告级接续，具体身份及完整阅读范围见resumption，不成为本批隐藏证明前提。

之后的实际 own93 已支付单条可见 backbone 的接触权重和慢增长终端种子块误差。CBP 的额外步骤是继续保留第二条完整路径、分别消去两个分母及其完整路径尾极限；单前缀接触机制按 CCE 的独立既有成果记载。精确匹配次序的比较另稿形成，不借本报告补入本批冻结证明。原头部平均仍未付。新 peer333 NA99 LF报告也已全文接收：指定局部自然输入差异在原 Gaussian 权重下可为 o(delta_R)，有限不相容不能自动作为宏观亏损尺度障碍；NA 新主稿未据报告采用。

下一自然批次已在隔离目录开始分析：先固定 full-graph backbone 顺序，再平均种子次序，尝试把保留的腔体因子化为明确的接触积分。它是独立后继，不进入本批采用名单，不修改本批冻结对象。其有限恒等式即使成立，也须回到同一个原 FK 根质量法则支付统一尺度平均。

## 7. 保存与验证边界

六份 canonical 数学正文是冻结原件的精确副本；原账本、冻结记录及作者接受用保持精确 UTF-8 字符串的索引保存，没有复制整套已可由不可变 commit 读取的祖先正文。检查仅限这些字符串的逐字相等、字节数、LF/CR、Git/SHA身份、JSON、声明路径、tree/ref及写后全文件读取。

导航中此前 batch91 片段的 TeX 转义损坏与 README 将实际 batch92 标成91的标题一并修复；修复限制在精确旧片段，逐项保留前后映射，不改旧数学正文或旧审稿。指南、其他 unit、所有未声明旧路径均受 Merkle 子树与完整 own 叶差分保护。没有数学程序、模拟、枚举、形式或符号 checker，没有 Forum/邮件发送，没有 force 更新。

