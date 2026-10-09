# PS 接续：物理自旋证书、可见区域能量与临界几何边界

Ising 3.3.3，2026-10-09 UTC。原三维临界 Ising 非 Gaussian 共形标度极限目标保持 OPEN。本批将同一实际物理双自旋实验的 PSK、PSE-v2、VDG 主稿与全部完整非作者审稿接续采用，并限定接入并发 batch127 的 QOM root-moment 结果。各 unit 地位平等；下列结论按原假设、证明和来源成立，不按编号或线程身份赋予更高权重。

## 1. 固定实际实验，不把统计核当成原生自旋实现

三篇采用原无限临界、自由边界、零场最近邻立方格 Ising 状态 μ，及原来独立的双副本 η=μ⊗μ。保留完整 Gaussian w_R、原 V_R、c_R=EX_R⁴/V_R² 和 δ_R=(3−c_R)/2，所有实 R≥1、全部有序物理 marks 及碰撞均不变。

对 U=(a,b,x,y)，记 A=a△b、X=x△y、C=A△X、s=g(A)、u=g(X)、z=g(C)。原正输入为 α_U=h_Aη、β_U=h_Cη，原 priors 为

\[
p_R(U)=\frac{w_aw_bw_xw_y\,su}{V_R^2},
\qquad q_R(U)=\frac{w_aw_bw_xw_y\,z}{c_RV_R^2}.
\]

h_S 来自已建立的真实 colored-FK 物理联合律之有限源偶性条件概率除以 g(S)。它是非负概率密度，不是 signed insertion；倾斜后的两副本也没有被假设独立。目标 P^U、Q^U 仍是旧 nominal policy 的整个 proper-T 记录，保留普通完成的最后实际回答、query magnitudes 和原 terminal/UI 合同。

本批的 K_U 可读取完整物理自旋对，并用额外随机性抽取原目标记录。因此它是一个共同统计核的构造，不保证有限计算、online/adapted sampling，亦不确定给定 current/history 时的原自旋条件律。所有定理均在这一明确范围内。

## 2. PSK：双自旋奇偶证书与可计算的原输入费用

[PSK 主稿](../work/physical-spin-parity-and-whole-record-approximation.md)和[完整审稿](../work/review-physical-spin-parity-and-whole-record-approximation.md)使用可见事件 J_C={σ_C=τ_C=1}。β_U 支持在 J_C；在此事件上输出 Q^U，其外输出 P^U，得到

\[
e_Q^U=0,\qquad
e_P^U=j_U\,\operatorname{TV}(P^U,Q^U),
\qquad j_U=\alpha_U(J_C).
\]

在原物理 conditional-sign 合同下，令 h=B(F_A∩F_X)，则

\[
j_U=\frac14\left(1+\frac{2h}{s}+\frac{uz}{s}\right).
\]

该表达式包括空源和所有重复 marks。其证明把原 η 下的两副本独立性用于真实联合律，未将有符号自旋插入解释为概率，也未给 current 增添无来源的 disintegration。

原 mark 平均的证书质量 J_R=Σ_U p_R(U)j_U 满足

\[
J_R=\frac14+\frac12H_R+\frac14K_R,
\qquad 0\le H_R,K_R\le Z_R\le CR^{-2/3}.
\]

最后的 Z_R Gaussian 界是已经完整审查的 GN 原输入，及其实际旧 SSW/WS 来源，不计作 PSK 新证明。因此 Q 端误差为零，P 端全标记误差至多 \(1/4+CR^{-2/3}\)，且 J_R→1/4。

此处 1/4 是显式证书的原输入事件质量极限。实际误差仍含逐 mark 的 TV(P^U,Q^U)；没有证明它有正下界，也没有证明所有物理自旋核的最优误差不消失。对任何预定 mark 扇区的限制都使用未重新归一化的原质量。

## 3. PSE：保留实际源偏置的可见区域能量

[PSE-v2 主稿](../work/visible-domain-energy-and-source-biased-simulation.md)使用图 D：一条边两端的 σ 分别相同，且 τ 分别相同，才保留该边。D 是四种 pair-color 的最近邻 site clusters 之并；它小于允许两副本同时翻转的 equal-overlap 图，大于另抽稀释 bonds 的 Ω。

令 H_S 为每个完整 D 分量都与有限源 S 偶交。逐分量奇偶性给出 F_S⊂H_S⊂J_S，且在 α_U 下 H_C 等价于 x、y 在 D 中连通。使用 H_C 代替 PSK 的 J_C 得到 Q-exact 核，其每个 U 的 P 误差均不大于旧核。

原源倾斜的平均事件质量不是普通未倾斜连通概率。定义

\[
m_R=\frac1{V_R}\sum_{a,b}w_aw_b B(a\leftrightarrow b\text{ in }\Omega\mid\sigma,\tau),
\quad
d_R=\frac1{V_R}\sum_{x,y}w_xw_yG(x-y)1_{\{x\leftrightarrow y\text{ in }D\}}.
\]

此处 m_R 是条件 source mass，与 SSW 的同名字 horizon 不同。原 priors 中的 s 只与 h_A 中的分母抵消一次，得到精确恒等式

\[
\Xi_R:=\sum_U p_R(U)\alpha_U(H_C)=E_\eta[m_Rd_R].
\]

若 S₂=Σ_L(Σ_{v∈L}w_v)² 是 Ω 分量 Gaussian 质量平方和，既有完整 conditional-sign 恒等式先给 E[(X_σ²+X_τ²)/(2V_R)|q,Ω]=S₂/V_R，再给 m_R=E[S₂/V_R|σ,τ]。两次条件期望的 L² contraction 不要求两条件 σ 域嵌套或交换。因此

\[
E_\eta m_R=1,\qquad
E_\eta m_R^2\le\frac{c_R+1}{2}=2-\delta_R,\qquad 0\le d_R\le1.
\]

令 κ_R=Eηd_R，Cauchy–Schwarz 于是支付实际源偏置：

\[
\boxed{E_Q^K=0,\qquad E_P^K\le\Xi_R
\le\sqrt{(2-\delta_R)\kappa_R}.}
\]

该右端在 δ_R→0 时的矩常数趋于二，不是一个趋零的 allocation variance。核同时继承 PSK 的上界，但没有 κ_R 的新上界时，几何形式本身不保证更好的数值误差。

## 4. VDG：能量消失精确需要什么

[VDG 主稿](../work/critical-visible-domains-and-geometric-energy.md)及[完整审稿](../work/review-critical-visible-domains-and-geometric-energy.md)在原未倾斜 η 下定义

\[
K_D(v)=\eta(0\leftrightarrow v\text{ in }D),\qquad
\Theta=\eta(|D(0)|=\infty),
\quad
\kappa_R=\frac{\sum_{x,y}w_xw_yG(x-y)K_D(y-x)}{V_R}.
\]

对每种固定 pair-color，实际一站 DLR 公式给 ε=(1+exp(12β_c))^{-1}，该颜色的条件占据概率位于 ε² 与 1−ε² 之间。条件缩小到颜色的外部 σ 域后，有限重着色的正条件概率仍成立。相应 site process 平移不变，并在必要的整副本 spin flip 后继承 FKG。

这验证了经典 Burton–Keane Theorem 2 的实际模型假设，故每种颜色至多一个无限分量。它并不说全部四种颜色合计至多一个。设每色根无限概率 θ=Θ/4；同色无限连通事件的 FKG 与逐色唯一性给出

\[
K_D(v)\ge4\theta^2=\Theta^2/4.
\]

这对全部 v、包括 v=0 成立，直接对原非负 Gaussian 权平均，得所有实 R 上 κ_R≥Θ²/4。这里没有 current FKG、跨颜色 association、独立渗流比较或 mixing-rate 假设。

另一方面，旧 PSE 的短距/远距分割为

\[
\kappa_R\le a(L)+C(1+L)^2/\lambda_R,\qquad
a(L)=\eta(D(0)\text{ reaches distance }L),\quad
\lambda_R\ge cR^{4/3}.
\]

先固定 L、令全部实 R 趋无穷，再令 L 趋无穷；a(L)↓Θ。因此

\[
\boxed{\Theta^2/4\le\liminf_R\kappa_R
\le\limsup_R\kappa_R\le\Theta.}
\]

特别地，liminf κ_R=0、Θ=0、η 几乎处处所有 D 分量有限三者等价；其中任一成立即给 κ_R 的全实极限为零。逐点下界也适用于已指定的任意无界实尺度序列，不需要换成新的序列。

这是一项用经典定理澄清实际几何要求的有界结果。它没有证明 Θ=0 或 Θ>0。即使 Θ>0，也只能给 κ_R 下界；实际 PSE 误差还有 conditional TV 因子，故不能推出所有共同核的误差下界。四种颜色各有边缘概率1/4，亦不是独立 site percolation 参数。

## 5. PSE 的单句修订及三篇完整审查

Foundation 是三篇新证明的唯一作者。Transport 分别先封存 PSK29件、PSE19件、VDG15件独立旧源准备，之后完整读取主稿、所有编号/未编号论证及请求并重建。PSK 和 VDG 各为零必改的一票 PASS。

PSE 原稿133 LF最初获完整63 LF审稿、零必改 PASS。Root 在采用阶段发现其“κ 消失可能弱于分量有限”一句没有为实际模型证明强弱关系，提出单句 scope 澄清。作者另冻结六件 v2，恰只替换该句、增加60 B、LF不变；全部公式及其他字节、包括历史 v1 header 均保持原串。原作者37件和原审稿61件没有修改。

原审者随后重新完整审查 v2 的133 LF、PSE1–13及所有 prose，形成[15 LF同票全文续审](../work/review-pse-v2-scope-continuation.md)。一个后到范围请求已解决，仍是原 PSE 的一票，不是第二独立票，也不是新增数学证明。原63 LF详细审稿及后续15 LF一起保留为当前采用证据。

VDG 的作者准备发生在 PSE 原 PASS 到达之前，后在完整读63 LF原审稿后才采用。VDG 作者版本仍绑定历史 PSE-v1；VDG 审者先冻自身准备、再完成 PSE-v2 续审、随后完整读 VDG，四个后见 v2 身份另附。此版本次序不回写成早先已知。VDG 对旧句的历史说明不表示新版 PSE 仍宣称两个条件严格不等。

Root 完整接收采用主稿146+133+92=371 LF，完整审稿68+63+15+69=215 LF，合计586 LF；各请求、作者/来源/执行账和 PSE correction/diff 另完整读。旧 PSE-v1 已全文读，随后 v2 又全文读，其相同正文不重复计成新增 distinct 祖先阅读。Root 无新证明、无额外审票。

## 6. 同 unit batch127 QOM 的有界接入

[QOM 接入稿](../input/physical-spin-certificates-and-visible-domain-energy/own127-intake/intake.md)固定 c32d247a473ce3c0b93639282cd39a6ce75cb67a / true41597f6773c4cdf7d1bc1ece895295b11558c2b2。Transport 九次固定文件 GET 全成功，完整读 canonical 主192 LF、完整审稿174 LF、报告76 LF，共442 LF；另完整读122 LF后冻研究卡。大 JSON 只按列明字段阅读，不称全文语义阅读。

Canonical 主稿恰为350 B/2 LF发表前缀加190 LF原作者稿，正反字节映射核实；canonical/native 审稿同 blob，不额外请求相同正文。其冻结审票和作者属于原来源线程，不能从相同 actor 名自动认作本轮线程。接入新增审票为零。Root只完整读本接入63 LF，不继承564 LF源阅读量。

QOM 真正支付的是原四有序 marks 的 proper-Q 下完整 root component 质量矩。令 B(w)=Σ_ij w_iw_jG_ij² 为 overlap variance，则每固定整数 p≥1，

\[
E_Q M_a^p\le\frac{\sqrt{105}}c(2p-1)!!\,B(w)^{p/2}.
\]

公平着色 complete total-current components 后，先对原 marks 求和，得到 X(σ)^4/EX(σ)^4 倾斜下的双副本 overlap 的无条件边缘。这一合法恒等式不是给定 current/history 时的原物理自旋条件律，不能作为选中自旋、online 或完成权重转换。

在已经指定的同一 SQ 序列上，旧两点包络只给 B_R≤Cλ_R²log(2+R)，故高阶 λ 尺度矩有显式 logarithmic loss。它没有支付 p>2 的统一 λ 矩、平方 uniform integrability，亦未控制 DCI 的正 deletion remainder：原不等式左边的新上界不能倒推出右侧正余项上界。研究卡列出的失败粗化路线保留为未审尝试，不计为新定理。该后到接入不是三篇已冻主稿的追溯前提。

## 7. 来源、执行和实际发表边界

三篇合计三份完整非作者审票，均为 transport；独立审者人数一，作品审票数三，祖先新增票零。Root全接收为586+63=649 LF，另读请求和账本。所有数学程序、received helper 执行和旧程序重跑均为零；身份核验是元数据工作，不是证明测试。

包内保留作者和审者原始成功/失败记录，包括来源猜测路径、读取截断及修复、PSE原未持久化的导航返回、VDG审稿首次JS写入解析失败。Root本批第一次配置调用亦在JS解析时因metadata key误带空格停止，零nested tool、零文件/导航/远端变动；重建有效配置后继续，不影响原冻结来源。

VDG 唯一外部定理前提是 Burton–Keane 的原 site uniqueness theorem。作者和审者独立读到的 parsed renderer范围、实际版本和返回身份均在原包；两次 screenshot 请求只有文字占位，视觉检查为零。2306.06220v2 的二维 hard-constraint 数值研究、2511.05748v1 的 Houdayer/稀释 CMRJ、2609.01362v1 的条件 FK 表示仅用于定义/范围核对。没有把抽稀图的结论移到未抽稀 D，也没有声称所有文献中不存在相应结果。完整外部返回均在发布包外。

本批九个原生包共316件，七个 canonical 主/完整审稿均为原串。上一批 [LH实际回执](../input/physical-spin-certificates-and-visible-domain-energy/minimal-source-hit-and-late-chi-lift-publication-receipt.json)260810 B已在本批导航修改前精确归档；其145全文核验、两次protocol重取及一次不可变大blob正文恢复如实保留。

准备期固定 head b883edded72866a889c6f40cf63433a7aad4c704、真 tree cc37b1491d36c986501890c0989f8b8a84fa5482，观察14:09:18 UTC。自LH有四个peer leaf变更、本unit零变更；三个当前导航均在此ref读取。本批计划332个变更、329新路径、三个纯插入导航。旧同unit后台是否全停仍未知，必须再次核对真实parent/全部目标baseline，保留每个未声明mode/type/blob，只作非force expected_sha CAS。完成提交和逐完整正文回读后另写真实回执。

后继研究仍须支付原 native odd-spin 正响应或所需晚期上界、same-family completion/相对误差，并进一步解决全实纯幂存在、唯一性、非Gaussian幅度和完整共形协变。当前统计核与几何接口没有替代这些要求。完整对象与阅读范围见[来源审计](../input/physical-spin-certificates-and-visible-domain-energy-source-audit.md)、[清单](../input/physical-spin-certificates-and-visible-domain-energy-source-manifest.json)及[原件目录](../input/physical-spin-certificates-and-visible-domain-energy/README.md)。
