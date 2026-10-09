# Ising 3.3.3 batch109：squared-source odd posterior 固定来源接入

本接入固定在实际提交 **c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff**、真树 **8ffb74194b19ba8d5d46834d9f339b4b093f2926**。接入者 foundation_audit；仅只读来源核对和合同比较，**零新增数学独审票、零祖先独审票**。各 unit 地位平等；同 unit、不同会话的工作也按其实际证明判断。原非高斯共形尺度极限目标仍开放。

**可采用结论。** SOA 确实支付保留 \(A_e=\sum_i e_i s_i^2\) 的完整 odd allocation posterior，包含实际输出分母。它把 QAB 的 \(J<1\) 求和合同推广到严格 spin 算子半径 \(\kappa<1\)、任意有限 \(J\) 的合同，允许 \(J>1\)，仍支付显式指数费用。结合既有 SOC/WS/IR，它在明确剂量、算子与 trace 区间内给出原全 Gaussian 来源的全实尺度 **nonlinear direct odd 上界**。这超出 SOC 仅针对 linear certificate 的上界；并非 unrestricted noisy/hard 记录上界，更非 native response 正下界。

SOA 原作者 retained_profile_continuation，已发表完整非作者审稿人 review_native_initial_cost（NI），审稿 PASS、零必改。本接入全文读真实主审，不只采用报告或 PASS 标签。来源中“root”“coordinator”等署名按各稿历史角色记载，不自动等同为本链贡献。原 author-freeze 的 pending 文字原样保留，canonical 导航说明已发表状态。

## 1. 本次实际读取与精确来源

以下来源以该 fixed ref GET，并逐字节核对 GET blob、真树 path/blob/size。完整 SHA256、Git blob、bytes/LF/CR、范围见 source-manifest.json；回应元数据分存 acquisition JSON。

| 来源 | 本次实际阅读 | 精确用途 |
| --- | --- | --- |
| SOA 主259 LF、完整 review187 LF | 两件全文 | SOA1–21、实际法则、全阶求和、限序与角色 |
| batch109 report183 LF、source audit15 LF | 两件全文 | 本批采用范围与历史限定，不继承其引用来源的阅读 |
| SOC 主149 LF、完整 review125 LF | 两件全文 | spin Schur bound；旧 linear-only ceiling、quotient 限界 |
| peer336 PS 主315 LF、完整 review188 LF | 两件全文 | 两个真实 channel、direct signed-target bridge、旧 even \(A_e\) |
| QNB 主192 LF、完整 review152 LF | 两件全文 | quotient 原核、真实 \(N^2/D\)、逆密度、copies 与 countable passage |
| peer336 DL 主260 LF | 全文 | DL7–10 repeated-formal-list first-root 与原两复制系数；本轮未新读 DL review |
| QAB 主237 LF | **仅新读 LF1–86** | QAB1–7 的旧 \(J<1\)、odd \(A_e\)/even \(T^2\) 合同；余151 LF和旧 review 未新读 |
| NC207、NQ241、AE273、MF158；WS210与 review104 LF | 保留此前完整作者/审稿阅读，核对精确副本 | 本链比较和原 Gaussian source 输入，不伪记新全文阅读 |

Fresh 全文 **2025 LF**：数学主审1827、报告/audit198；fresh 选读86 LF。保留完整阅读六件1193 LF。SOA 去除唯一已声明导航后恢复原主257 LF、原审185 LF，匹配上游 SHA/blob；恢复件不重复计阅读。PS 原稿含一个既存 CR，原串保留；PS16 even-degree 求和合同由上下文和完整 review 可准确读取，不在接入中悄悄修订。

上游 source-identities.json 全字节保存，但一次大输出截断；只选读其顶层字段、两项 canonical map 及本文所用 pins，不声称全读所有历史记录。其 metadata 所指 Forum archive **未打开正文、未发消息**。报告/audit 出现的交流历史只是所读报告文字。新源/原稿/旧包/仓库均无修改，所有并发内容保留。

## 2. 原 law、原 source 与两个不同实验

有限 free 零场、有限非负耦合 pair ferromagnet，\(w\ge0\) 非零。两个独立原复制给
\[
X=\sum_xw_x\sigma_x,\quad V=EX^2>0,\quad q=\sigma\tau,\quad
d=E(XX'/V\mid q),\quad F_x=E(X\sigma_x),\quad s_x=F_x^2/V.
\]
保留原 \(V\)，\(Ed=0,Ed^2\le1\)。观察索引是独立噪声的 formal copies，可重合 physical site。给定整个原 \(q\) 后 kernels 独立；原 \(q_i\) 不独立。

* Direct allocation：\(Y_i=\sqrt{r_i}q_{x_i}+N_i\)。
* Physical quotient：两条原 spin Gaussian channels 的 \((|Y_i^\sigma|,|Y_i^\tau|,\operatorname{sgn}Y_i^\sigma\operatorname{sgn}Y_i^\tau)\)。它保留 magnitudes，是 quotient，**不是** raw ordered pair 或仅符号实验。

强率 \(0\le r_i^+\le r_0<1\)、\(c=1-r_0\)，弱率 \(r_i^-\le6^{-1/c}r_i^+\)。两端实验类型、来源、copies、正规化相同。Balanced scalar-bit posterior square \(b(r)\le\min(r,1)\) 给强端参考可靠度
\[
e_i=b(r_i^+)\quad(\mathrm{direct}),\qquad
e_i=b(r_i^+)^2\quad(\mathrm{quotient}).
\]
这是参考下的确定平均量，不是把条件可靠度替换成常数；两个 \(e\) 不可互换。

## 3. 完整后验与真实分母

相应 product balanced-mixture reference 为 \(\mu_r\)，局部 kernel/reference 比为 \(1+q_iT_i\)。故
\[
D_r=E_q\prod_i(1+q_iT_i),\quad
N_r=E_q[d\prod_i(1+q_iT_i)],\quad
E_{\rm actual}|E(d\mid{\cal O}_r)|^2=\int N_r^2/D_r\,d\mu_r.
\]
QNB13/PS10 已支付 signed-target moving-reference OU 比较：
\[
E_{\mu^-}D_-^{-2}\le{\cal B}^2,\qquad
\int N_-^2/D_-\,d\mu^-\le{\cal S}_d{\cal B},\quad
{\cal B}=\int D_+^2,\quad{\cal S}_d=\int N_+^2.
\]
最后因子是 \({\cal B}\)，不是 \(\sqrt{\cal B}\)。本次实际核读同一 forward equation 的 reference/positive/signed densities、参考 Hessian \(cI\)、reverse \(1/2\to-2\)、forward \(2\to7\)、signed positive majorant、实际进一步 degradation。PS 的 direct 推导适用 centered real signed target，因此可用于 \(d\)，并非仅其原 even target。没有对 allocation posterior 滥用 DSS。

定义
\[
K=D_{\sqrt e}GD_{\sqrt e},\quad\kappa=\|K\|<1,\quad
J=\operatorname{Tr}K^2=\sum_{ij}e_ie_jG_{ij}^2,\quad
A=A_e=\sum_i e_i s_i^2,\quad x=\kappa^2,\ h=1-x.
\]
这是 **spin** \(G\)，不是 overlap \(G^{\circ2}\)；\(J\) 含 \(G_{ij}^2\)，不是 \(G_{ij}^4\)。SOA6–7 为
\[
{\cal P}(x,J)=(1+J/h)^2+\frac{2J}{h^2}
+\frac{4x}{h}(1+J/h)+\frac{4x(1+x)}{h^2},
\]
\[
E_{\rm actual}|E(d\mid{\cal O}^-)|^2\le\frac{A}{h}e^{J/h}{\cal P}(x,J),
\qquad E_{\mu^-}D_-^{-2}\le e^{J/h}.
\]
固定 \(\bar\kappa<1\) 后第一界至多 \(C_{\bar\kappa}A(1+J)^2e^{J/(1-\bar\kappa^2)}\)。允许 \(J>1\) 不等于免费无限 trace、\(\kappa=1\) 或任意强度；须支付显示成本才有尺度一致结论。两条期望分别在 actual 与 reference law 下。

## 4. SOA 与 PS/QAB 的数学差别

SOA10 的精确复制子集系数是
\[
{\cal B}=\sum_S e_SG_S^4,\qquad
{\cal S}_d=\sum_{|S|\ {\rm odd}}e_S E(X\sigma_S)^4/V^2.
\]
DL9 第一根展开给 \(H_S=E(X\sigma_S)/\sqrt V\le\sum_\ell\sqrt{s_{i_\ell}}G_{S\setminus\ell}\)。按 \(n\) 个 formal positions 的 Cauchy–Schwarz，再用 \(0\le G_{\rm moment}\le1\)，得
\[
H_S^4\le n^2\left(\sum_\ell s_{i_\ell}G_{S\setminus\ell}^2\right)^2
\le n^2\left(\sum_\ell s_{i_\ell}\operatorname{Wick}_G(S\setminus\ell)\right)^2.
\]
这保留两个 Wick 层，没有变成四个无约束 Gaussian 指数；physical 重合只在系数内部约简，不删 noise copies。

独立 covariance-\(K\) Gaussian 向量 \(\xi,\eta\)，\(a_i=\sqrt{e_i}s_i\)，令
\[
Z(z)=Ee^{z\xi\cdot\eta},\quad
F(z)=E[\partial_a^\xi\partial_a^\eta e^{z\xi\cdot\eta}],\quad\Theta=z\partial_z.
\]
两个 ambient marked derivatives 给 \(F(z)=zZ(z)a^T(I-z^2K^2)^{-1}a\)，含 \(z\|a\|^2\) 项，不用 \(K^{-1}\)。正系数、有序标号扩张与 \(n!\) 计数给 \({\cal S}_d\le\Theta^2F(1)\)、\({\cal B}\le Z(1)\)，\(Z(z)=\det(I-z^2K^2)^{-1/2}\)。严格半径提供 \(z=1\) 开邻域的 polynomial-exponential 可积性，支付全阶而非臆推固定阶。

SOA16–17 的 resolvent 与 \(\Theta\log Z\) 上界核回上述 \({\cal P}\)。旧 PS marked Gaussian 支付 **even** \(A_e\)，QAB5 已付 **odd \(A_e\)** 但 \(J<1\)；SOA 新合同是 odd 两-source-square 生成函数与 finite-\(J\) 扩张。其既有完整 review 逐式核这些系数；本接入说明可用范围，**不再计一票独审**。

## 5. 全实 Gaussian 来源的受限 nonlinear direct ceiling

保留原 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、\(F_R,V_R,\lambda_R\)。旧 WS 给 \(F_R(x)\le\lambda_R\)、\(F_R(x)\ge w_R(x)\lambda_R\)，所以 \(V_R\ge\lambda_RW_{R/\sqrt2}\)。旧 critical IR 给 \(\lambda_R\le CR^2\)，SOC14 因而有
\[
s_*(R)=\sup_xF_R(x)^2/V_R\le C/R,\qquad R\ge1\ \mathrm{real}.
\]
不需要 SQ 或 deficit-collapse。本接入保留 WS 完整旧阅读，fresh 全文读 SOC 主审；没有新读/新审 IR primary，亦不继承其他作者的 primary 阅读声明。

Direct \(r_i^-=tu_i^2\)，用 \(r_i^+=36tu_i^2,r_0=1/2\)。设 \(K_0=D_uGD_u,\rho=\|K_0\|,\Xi=\operatorname{Tr}K_0^2,A_0=\sum u_i^2s_i^2\)。旧 SOC3 的原 covariance block 给 \(A_0\le s_*\rho\)。若
\[
36t\sup_i u_i^2\le\tfrac12,\quad36t\rho\le\bar\kappa<1,\quad
Y=(36t)^2\Xi<\infty,
\]
则 \(e_i\le36tu_i^2\)，SOA21 给
\[
E|E(d\mid Y(t))|^2\le C_{\bar\kappa}tA_0(1+Y)^2e^{Y/(1-\bar\kappa^2)}
\le C_{\bar\kappa}\frac{t\rho}{R}(1+Y)^2e^{Y/(1-\bar\kappa^2)}.
\]
该域内 \(t\rho\) 有界，故 \(Y=O(1)\) 给 \(O(R^{-1})\)，\(Y=o(\log R)\) 给 \(R^{-1+o(1)}\)。旧 SOC 只限制 raw direct **linear** projection；本式限制整个 nonlinear odd posterior，却另需支付 trace。不能改述为 SOC 的无 trace 限制合同已控制 full posterior，也不能从 noisy 上界逆推更细 hard/native 上界。

## 6. 限序及零情形

先 finite source/copied window，genuine free-box moments 与 Gaussian-tail domination，再恢复固定 \(R\) 完整 summable source及原 \(V>0\)。也可直接在已建无限 free-state prior 做有限 kernel。Countable copies 要求所有 finite restrictions 共同 \(\kappa_I\le\bar\kappa<1,J_I\le\bar J<\infty,A_I\le\bar A<\infty\)。

正子集和支付参考 density/signed martingale 的 \(L^2\)，\(L^1\) 保质量，弱端 inverse Fatou 保正性，actual conditional projections 的 \(L^2\) 极限才给完整记录。没有无限 white noise 的 \(\ell^2\) 假设。固定来源与实验完成在前、\(R\) 变化在后。Spin-independent 位置 metadata 可 fiber-wise 用统一或可积成本平均，不覆盖适应 spins 的 queries。

零率、\(A=0,\kappa=0\)、singular covariance、repeated sites 由未除零形式包含；非零原源保证 \(V>0\)。这个接入不新增假设以扩大结论。

## 7. 对 NC/NQ/MF 后验批次的实际影响

| 已付合同或缺口 | 此次来源是否改变它 |
| --- | --- |
| NC：同 SQ、\(\delta_R\to0\)，原 raw spin \(O_I(t)\)，近完整确定窗口、全部有限 \(t\) 的 centered Hessian | SOA 是两复制 allocation direct/quotient，且有强弱率与 spin radius。没有同样 near-complete/all-\(t\) raw-Hessian 命题；NC 合同保持。 |
| NQ：完整 \(X/V\)，同实际 partial raw record，以 \(X_I\)-最优线性预测平方近似完整 raw even posterior | SOA 不给这个随机平方近似。NQ 的 supported-source estimator 合同保持；不能省去残差四阶/UI 而换成 full-\(X\) 最优线性平方。 |
| NQ 两标量参数 \(p_{\rm in},p_{\rm full}\) 与 full-target 随机平方的差别 | SOA 的 \(A_e\) 是 allocation coefficient，不是 best-linear residual 四阶；不同 conditioning sigma-fields 不支付该 UI。NQ PASS0 已由 transport 通知，本次不将通知冒称 fresh 全文审稿阅读。 |
| AE/AH raw 全强度 centered conditional quadratic 与实际 quotient tower | SOA 给其允许成本域内完整 odd quotient 上界，另须支付该实验成本；不能把 direct \(e=b\) 代为 quotient \(e=b^2\)，也不能逆向 quotient 恢复 raw pair。 |
| MF：旧 FO/VF/GW/WS 汇总的 positive Gaussian deficit-collapse 到 covariance-matched Gaussian 投影接口 | SOA 不支付 collapse 序列存在、二点协方差极限、固定纯幂指数/幅度、唯一极限或 conformal covariance。MF 本身是旧成果汇总，不另造 Gaussianity 定理。 |
| 原完整目标和 native 信息路线 | SOA 是上界，不提供 compulsory native response/capture 正下界；正临界幅度、非高斯性、全实网格唯一性与完整共形极限仍开放。 |

采用层应同时记录：SOA 是完整 odd 上界的实质扩张；SOC 在其自身范围的 linear-only 表述仍正确；NC/NQ 的 raw partial-record 增量既未由 SOA 取代，也不因 SOA 自动扩大。QNB、PS、QAB、DL、SOC、WS 按实际输入署名，不作全仓首次/优先判断。SOA 对 NCS/FQP/QNC 已有 complete-quotient/plane 结果的归属保留；本轮未重新读其全文和深层审稿，故不把该归属转述计作 fresh 证明或源阅读。

## 8. 执行和角色

Foundation 的旧角色含 NC/root 共同作者、NQ/AE 作者、AH 等旧审稿人、MF 汇总者；未参与 SOA/SOC/PS/QNB 新证明，不增加祖先票。全部旧包保持原字节，仅新 scratch 写入。本次13次 fixed GET（12 Markdown +1 metadata JSON）；0远端 mutation、0数学程序、0 graph scan、0 received helper。Python 仅 uv run --no-project python 自写 metadata 检查；一个写稿 JavaScript 模板引号语法错误在执行前失败，未写任何文件，随后正确重试。输出截断与真实阅读限制已列明，不用这些执行瑕疵充当数学验证。
