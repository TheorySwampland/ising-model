# 完整非作者审查：原单正分量的 Gaussian bubble 容量下界

2026-10-08 UTC。Ising 3.3.5，第 21 批。审稿人：concurrency_audit。被审作者：peer_survey_b、root。

**结论：PASS，未发现必须修改的数学、限序或范围错误。** 本审查覆盖冻结 SPC 主稿全部 329 LF、SPC1–20 及所有未编号证明。全实尺度结论和仅在原 RC/IB SQ 列表上的优化结论分别成立；没有证明固定正 Binder 极限幅度，也没有解决原非高斯共形全标度问题。

## 1. 精确对象、角色与读取边界

唯一被审新主稿为 [single-positive-component-capacity.md](single-positive-component-capacity.md)，冻结身份为 **23,400 UTF-8 bytes / 329 LF**，SHA256 **ff6048c3f9b8a675bbc1d02ac1132d7275890c8bcfe02e0288554c952b44bcc1**，Git blob **950e634ffc6b50741c7e857a4304aa2934ba6e39**。本次完整读回后自行重算这些身份，全部一致。审查不改作者稿。

我未参与 SPC 的候选选择、证明推导或修订。作者在冻结前向我告知了拟议 completion/capacity 链及预期指数，因此这是**非盲的独立非作者审查**，不能记成盲审。随后我读取冻结全文，逐式重建其论证。Root 与 B 都是作者；他们的校验不是本审查之外的独立审稿票。我此前参与本 unit TI、NE、UP 的作者工作及其他审查，但没有参与 SPC，也不是其 RC、IB、PT、CT 的作者。旧审稿身份不替代此次新论证审查。

本轮实际数学输入阅读如下。Peer 对象固定于 **13e635257ff78ef7da59c7dcd62d9c89bafb4f5b**；own 旧对象的完整文件身份已由本轮只读 451-file 树核验确认保持已发表状态。

| 输入 | 精确 Git blob；bytes / LF | 本轮实际读取与采用 |
|---|---|---|
| [PT 主稿][PT] | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76；19,428 / 241 | 全文；原单 sourced current 的完整 positive 分量、PT6 外部分解、PT9–11 两个精确避免和、PT5/PT14 预测与容量上界、固定 R 完整记录与 full-source passage |
| [PT 独审][PTR] | bb12222d516babfd6ba623ff1992ef5279d01492；27,200 / 220 | 全文；原 normalizer、物理重复标记、mixed-domain 因子及限序；不继承该 reviewer 的祖先和 primary 阅读 |
| [CT 主稿][CT] | 2b6493be12992cd915ec327625fee959b443fab1；20,968 / 243 | 全文；实际采用 CT3、CT4、CT9，全实尺度、原完整 Gaussian source 与全分量逃逸 law |
| [CT 独审][CTR] | 6e9002d5d4fcde6cc5ec0131b3ea6185c7448fc2；32,853 / 296 | 全文；all-real far field、有限 free screen 的范围、原完整记录 passage。CT 的 plane Hilbert 部分已读但不是 SPC 前提 |
| [RC](original-component-riesz-capacity.md) | f69e616b5f9132d285a33df8bd3cc67958c647dd；16,021 / 251 | 全文重读；RC2 原 SQ、RC4–6 原一/两次访问和质量、RC17–19 实际源容量与势抵消、固定尺度 passage |
| [IB](mixed-envelope-capacity-bounds.md) | fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b；14,273 / 239 | 全文重读；实际两个包络、IB14 已发表 native 路径下界与其列表、bubble 求和和范围 |
| [Single-current occupancy](single-current-occupancy.md) | a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9；21,081 / 460 | LF130–225，含完整 §4 的 GKS partition 超模性与归一化；另完整读取 §6 LF308–344 的枝图反例。其余正文、checker 和文献链未新读 |

组合显示发生截断的 PT/CT 段落已分别重新打印并读完；未把 hash 或标题阅读记成全文。PT/CT 的 FE、ID、HP、WSO、ADC、DSS 等祖先是这些已采用定理的既有来源，本次没有再抓取或重新审计其完整祖先链。RC、IB 的 SQ、PC、SR 及其 primary 也不冒称本轮新读。本审查采用上述已明确范围的输入，并独立重建 SPC 中的新连接；不是对每一旧源重新增加一张审稿票。

## 2. SPC1–6：三个记录、实际容量与两层量词

所有 Gaussian 和式在固定实 R 有限，因为 \(0\le G\le1\)、\(w\in\ell^1\)。\(\lambda>0\)、\(V>0\)，且 \(\mathcal B_R\ge G(0)^2=1\)。新 Gaussian bubble 是未除以任何源方差的单和；它不等于 RC/IB 的归一化 double-sum bubble，后面的转换须实际支付 Gaussian 卷积。

原有序端点权 \(w_aw_bG(a-b)/V\) 与 sourced current 正规化相乘，等于原 raw weight \(w_aw_b\,\mathsf w(n_1)/(VZ)\)。端点重复时保留物理根，虽其 parity 为空。这样定义的 odd 分量 S、第一 current 的 positive 分量 T、附加独立 vacuum 后的 complete 分量 C，在同一原 law 中满足 \(S\subset T\subset C\)。T 的 law 没有额外 surviving-variance、mass 或 capacity 权重。

对固定有限 A，用与 currents 独立的真实原 spin 样本，令 \(M_A=E[X\mid\sigma_A]\)。对所显示的每个非负试验 \(b\)，有
\[
 E[M_A X_b]=E[X X_b]=F\cdot b,\qquad
 (F\cdot b)^2\le E M_A^2\,b^{\mathsf T}Gb.
\]
所以 \(0\le\operatorname{Cap}_R^F(A)\le \mathscr P_w(A)/V\le1\)。有限集合的原 covariance 严格正定，来自每种有限自旋模式的有限能量正概率；不需要 infinite matrix inverse。Gaussian 源在每点为正，故 \(F_i\ge w_i>0\)。换元 \(p_i=b_iF_i/(F\cdot b)\) 正好给 \(K_R(i,j)=VG(i-j)/(F_iF_j)\) 的概率能量定义，且仅优化非负 b。

SPC4 声明的是所有充分大的实 R。SPC5–6 使用 RC2 已固定的同一个 SQ 列表，其 constants 可继承固定 record 常数；它们没有对任意坏尺度另提取保持缺陷的子列。本文确实保留这两层量词。

## 3. SPC7–9：精确 exterior、partition ratio 与完成概率

固定有限图、一个合法 positive 第一分量记录 \(\tau=(a,b,T,n_1|_{E(T)})\)。每条 crossing count 为零，T 内部承担全部源 parity；因此外部 D 的 raw current 权完全分离，条件 exterior 是 vacuum(D)。这不是条件于 odd 分量，也不是断言一般 current 域随机单调性。内部正边连接整个 T，故附加 vacuum(U) 后 z 连到 T 的事件只依赖 T 和该 mixed-domain pair，内部整数 count 无额外作用。

对 \(z\notin T\)，用 PT 的 singleton target \(v=\mathbf1_z\)。重复物理标记为 \(z,z\)，两种 target variance 都是 \(G(z,z)=1\)，所以 \(s_T=1\)。PT9–11 精确产生
\[
 1-h_T^z=E_{Q_z^D}A_T(B)^2,\qquad
 1-\rho_T^z=E_{Q_z^D}A_T(B),\qquad
 A_T(B)=\frac{Z_DZ_{U\setminus B}}{Z_UZ_{D\setminus B}}.
\]
这里 \(Q_z^D\) 自己是 normalized double-vacuum rooted-component law；T 的外层分布仍是原 w-source law。没有把 v 当成对第一 current 的重新取样。

我直接重建了额外的 ratio 上界。所有 partitions 都可放在同一个顶点集，将不保留的边耦合设为零；归一化自旋 partition 使孤立点的因子为一。有限零场 GKS 给
\[
 \partial_{J_e}\partial_{J_f}\log Z
 =\operatorname{Cov}(\sigma_{e^-}\sigma_{e^+},
                     \sigma_{f^-}\sigma_{f^+})\ge0.
\]
以交集图为基底，对两组独有耦合积分，得到
\[
 Z(E_1)Z(E_2)\le Z(E_1\cap E_2)Z(E_1\cup E_2).
\]
取 \(E_1=E(U\setminus T)\)、\(E_2=E(U\setminus B)\)。交集恰为 \(E(U\setminus(T\cup B))\)。并集可以缺 T–B 边；第一 GKS 的 partition 单调性补上这些边，才给 \(Z_DZ_{U\setminus B}\le Z_{D\setminus B}Z_U\)。有限 partitions 均严格正，故 \(0<A_T(B)\le1\)。这与旧 single-current-occupancy (4.1)–(4.3) 完全相同，SPC 已正确归属。

因此 \(E A^2\le E A\) 的方向是 \(\rho_T^z\le h_T^z\)。全域双 vacuum 的原 singleton 一次访问公式为 \(P(x\in C_z)=G_U(z,x)^2\)。对确定有限 T 作 union bound，遂得
\[
 P(z\in C\mid\tau)\le\sum_{x\in T}G_U(z,x)^2.
\]
若 z 在 T 内，原完成概率与 hit 概率均为一，右侧含 \(G_U(z,z)^2=1\)，无需使用不存在的删域 singleton law。零相关端点扇区由 raw 权作零质量解释；重复原标记不改变上述分解。

这是 conditional completion 的上界。它不推出逐点 \(P(z\in T)\ge cP(z\in C)\)。旧枝图每条支枝边的 even-positive 概率为 \(1-\operatorname{sech}K\)，双 current 的 corresponding 概率为 \(1-\operatorname{sech}^2K\)，其比值为 \((1+\operatorname{sech}K)^{-m}\)；SPC 保留这一反向比较障碍是正确的。

## 4. SPC10：只传递有界、有限支撑的实际联合期望

令 K、J 为固定有限集合，\(\phi\ge0\) 有界且只在 \(T\subset K\) 时非零。在有限 free 图中，先乘 conditional completion inequality 以 \(\phi(T)q_z\)，再对 z 和原记录平均。左侧不超过 \(\|\phi\|_\infty\sum_{z\in J}q_z\)，右侧不超过 \(\|\phi\|_\infty |K|\sum_{z\in J}q_z\)。这些 bounds 在该固定 R、K、J 下与 outer graph 无关。

一份 sourced-plus-vacuum complete record 保留两色内部 counts 和零 crossing，因而同时确定 T 与 C。固定物理源的 complete-record TV 经这个 map，给实际 \((T,C)\) 联合 law 的收敛。右侧只涉及有限多个 \(G_U(z,x)\)，它们趋于原 G；有限 K 的 T 函数不产生额外拓扑难题。左侧非局部 connectivity 也已经由完整记录 TV 支付，而不是冒充 cylinder。

恢复 Gaussian endpoint mixture 时保持原非负 coefficients 和真实 \(V_U\to V>0\)；固定 R 的 summable tail 与同一个有界 majorant 足够。q 可始终取已指定的原 \(w/\lambda\)，因为有限比较对确定非负 test coefficients 成立。这得到 SPC10 所写的 infinite-state 期望不等式。

这里没有传递无界 \(|T|\)，没有构造整个无限 current 配置的 TV，也没有赋予无限 partition quotient 含义。作者仅使用上述有限-support 形式，后续 \(\phi=\mathbf1_{\{T\subset Q_{MR}\}}\)、\(J=Q_R\) 正好满足条件。

## 5. SPC11–13：原 complete 正质量迫使第一分量付出质量

RC 的精确一次访问及 Gaussian cosh 下界给
\[
 E m_C^0=\frac1{\lambda V}\sum_{z\in Q_R}w_zF_z^2
 \ge\frac1W\sum_{z\in Q_R}w_z^3\ge a_0>0.
\]
非负两次访问上界保留对角，并有 \(q_iF_i\le w_i\)，故
\[
 E q(C)^2
 \le\frac2V\sum_{i,j}q_iq_jF_iF_jG(i-j)
 \le\frac2V\sum_{i,j}w_iw_jG(i-j)=2.
\]
两式均在原无限 Gaussian law 下，适用于全实尺度，不需要 SQ。core 截断的是被检验的质量，不是原端点 source。

CT9 是真实事件 \(C\not\subset Q_{MR}\) 的概率至多 \(C_{\rm CT}/M\)，不是 Gaussian-weighted intensity tail。由于 \(T\subset C\)，取 \(E_R=\{T\subset Q_{MR}\}\)，有
\[
 E[m_C^0;E_R]\ge a_0-\sqrt{2P(E_R^c)}
 \ge a_0-\sqrt{2C_{\rm CT}/M}.
\]
所以先固定足够大的 M 就可使该期望至少 \(a_0/2\)，随后才让 R 变化。两事件无需独立；此时没有在概率空间中丢弃逃逸样本或重新正规化。

SPC10 及 \(q_z\le1/\lambda\) 给
\[
 a_0/2\le\lambda^{-1}B_{R,M}E[|T|;E_R].
\]
在 \(E_R\) 上每个 T 顶点的 \(w_i\ge e^{-3M^2/2}\)，于是原 full mass \(m_T=q(T)\) 满足 \(E m_T\ge c_M/B_{R,M}\)。每个相关 displacement 的 Euclidean norm squared 至多 \(3(M+1)^2R^2\)，故其 Gaussian factor 至少 \(e^{-3(M+1)^2/4}\)，从而
\[
 B_{R,M}\le e^{3(M+1)^2/4}\mathcal B_R,\qquad
 E m_T\ge c/\mathcal B_R.
\]
常数可能很小但与 R 无关。这里只从有限 containing event 提取一个非零均值成本，未证明 T 与 C 的逐点访问比例或大小可比。

## 6. SPC14–16：full Gaussian 能量、实际势抵消与随机试验

对同一原 coupling，\(\mu_T=q\mathbf1_T\le\mu_C=q\mathbf1_C\)。因为 \(K_R(i,j)\ge0\)，能量逐样本满足 \(I_R(\mu_T)\le I_R(\mu_C)\)。应用真正 complete-C 两次访问上界，精确消去原势：
\[
 E I_R(\mu_C)
 \le\sum_{i,j}\frac{w_iw_j}{\lambda^2}
 \frac{VG(i-j)}{F_iF_j}\,
 \frac{2F_iF_jG(i-j)}V
 =\frac2{\lambda^2}\sum_{i,j}w_iw_jG(i-j)^2.
\]
这一步完全保留原源、V 与 G。它不是对 arbitrary current-adapted source 调用一次访问，也没有使用 \(F_i\) 的全空间一致正下界。

完成 Gaussian 平方得到 SPC15 的精确等式。对任意 shift，三维 shifted lattice Gaussian sum 在 \(R\ge1\) 时不超过 \(CR^3\)；可逐坐标按距 shift 的整数环计数，与一维 Gaussian integral 比较。故
\[
 E I_R(\mu_T)\le C R^3\mathcal B_R/\lambda^2<\infty.
\]
所有项非负，所以 full observer sums 用 Tonelli；不需要跨 R 一致可积，也不交换随机 covariance inverse。每个固定 R 的 T、C 几乎处处有限，\(\mu_T,\mu_C\) 的总质量又不超过确定的 \(W/\lambda\)。

逐样本取概率试验 \(\mu_T/m_T\)，得到
\[
 m_T^2\le\operatorname{Cap}_R^F(T)I_R(\mu_T).
\]
再作 Cauchy–Schwarz：
\[
 (E m_T)^2\le
 E\operatorname{Cap}_R^F(T)\,E I_R(\mu_T).
\]
合并质量下界和能量上界，恰得
\[
 E\operatorname{Cap}_R^F(T)\ge c\lambda^2/(R^3\mathcal B_R^3).
\]
随机试验的系数允许依赖已经实现的有限 T；原 source、target potential、covariance 和 normalizer 都保持确定。SPC 对零质量试验的约定也正确，虽本 Gaussian physical-root 实验本身总有正质量。

PT5/PT14 对同一原第一 positive 分量 T 已证明 \(E\mathscr P_w(T)/V\le2\delta_R-\delta_R^2\)。其 source slots、fresh spin experiment 和 fixed-R full-source passage 正是本稿所用的对象，故 SPC4 的整个链合法。Binder 下界没有通过反转集合包含关系取得。

## 7. SPC17–20：原 SQ、Gaussian 远尾与指数优化

SPC17 原样保留 RC2 的 running/quasirecord 列表。这里 \(c_0\le a_R\le C_0\sqrt R\)、IR 和 SQ 包络仅在各自范围使用。近区半径 R 小于旧稿已支付的局部范围，三维距离壳给
\[
 \sum_{|z|_\infty\le R}G(z)^2
 \le C\left[1+\sum_{r=1}^{\lfloor R\rfloor}
                 \min\{1,a_R^2/r\}\right]
 \le C a_R^2[1+\log_+(R/a_R^2)].
\]
分割点是固定倍数的 \(a_R^2\)，下限可取一。小于一的情形由 \(a_R\ge c_0\) 支付，超过 R 的情形整个和是 \(O(a_R^2)\)。对角没有丢失。

远区不能任意延长 SQ 界；作者正确改用 CT3 在**同一个原 R** 的全实尺度 far-field bound。壳数 \(O(r^2)\) 抵消 \((1+r)^{-2}\)，且 \(|z|_2^2\ge r^2\)，所以
\[
 \sum_{|z|_\infty>R}e^{-|z|_2^2/(4R^2)}G(z)^2
 \le C\lambda^2R^{-4}\sum_{r>\lfloor R\rfloor}
 e^{-r^2/(4R^2)}
 \le C\lambda^2/R^3=Ca_R^2.
\]
实 R 的 rounding 不改变该 \(O(R)\) 一维 Gaussian tail。于是 \(\mathcal B_R\le Ca_R^2L_R\)，SPC4 中 \(\lambda^2/R^3=a_R^2\)，给 \(c/(a_R^4L_R^3)\)。这个下界也适用于对应容量与预测项，不只适用于 \(\delta_R\)。

另一个 bound 是已发表 IB14，\(\delta_R\ge ca_R/(\sqrt R D_R)\)；SPC 没有重新申领其路径机制。令 \(\ell=\log(2+R)\)，在允许的 a 范围内 \(D_R,L_R\le C\ell\)。对任意正 a，
\[
 \max\{Aa,Ba^{-4}\}\ge
 (Aa)^{4/5}(Ba^{-4})^{1/5}=A^{4/5}B^{1/5}.
\]
取 \(A=(\sqrt R\,\ell)^{-1}\)、\(B=\ell^{-3}\)，指数正是 \(R^{-2/5}\ell^{-7/5}\)。无需假设原 a 达到两项平衡处。所得统一 floor 与旧 \(R^{-1/2}\) 之比为 \(R^{1/10}/\ell^{7/5}\to\infty\)，同时作者保留两个 parameter-specific 下界的最大值，未声称新 uniform rate 支配每个旧实际 a 值。

若 a 沿分支被上界控制，新的项给 \(c\ell^{-3}\)，其中常数可依赖那个固定上界。没有 a 的额外增长或 pure-power 假设。所有这些数值下界仍可趋零，不能排除一切 \(\delta_R\to0\) 分支。

## 8. 限序、来源及完整 disposition

完整限序是：在真实有限 free 图证明 partition/completion；固定物理 sources 与固定 R 使用原 complete-record TV；恢复该 R 的 summable endpoint mixture；在原无限态使用 G、F、V、CT 空间界与 full Gaussian 和；最后才使 R 沿全部大实尺度或原 SQ 变化。没有使用三/四 current 无限并集的额外 finiteness，也没有假设 conditioned exterior 平移不变或对其应用 MMS。

新连接使用 T 的 conditional completion 成本，将 complete-C 已知质量和能量接到第一 positive 分量的实际容量，然后经新 PT 接到原 Binder。一般 GKS partition inequality 属于旧 single-current occupancy；预测/容量上界属于 PT；全实包含与 far field 属于 CT；原质量、visit 和源势接口属于 RC/更早来源；路径项与较小包络方法属于 IB。该归属准确。本轮 PB/CMG intake 未提供与此原 cubic Binder improvement 重复的结论；这一有界来源筛查不是完整文献优先权证明。

| 作者范围 | 本次独立重建的关键点 | 判定 |
|---|---|---|
| SPC1–3 及未编号定义 | 原 ordered source、重复根、S/T/C、fresh spins、实际非负容量 | PASS |
| SPC4–6 的 theorem statements | 全实尺度与原 SQ 两层量词；严格区分非消失事件和可消失幅度 | PASS |
| SPC7–9 | Singleton 方差为一；真实 mixed-domain sums；\(0<A\le1\)；双 vacuum 一次访问 | PASS |
| SPC10 | 有限 K/J 下共同有界性；\((T,C)\) 联合完整记录 TV；原 source restoration | PASS |
| SPC11–13 | 原 core 一/两次访问；CT 整体空间 tail；固定 M；第一 full mass 成本 | PASS |
| SPC14–16 | full Gaussian 卷积、精确势抵消、Tonelli、随机非负试验和 Cauchy 方向 | PASS |
| SPC17–19 | 原 SQ 无重选；近区最小包络；同 R 的 CT far tail 和对角 | PASS |
| SPC20 | max 优化、\(2/5\) 与 \(7/5\)、保留参数下界 | PASS |
| 全部限序与 scope prose | 无 C→S 反向 transfer、无常数 Binder、无坏尺度选择桥、未解决原 full goal | PASS |

**必改项：无。** 不建议为了此审查改动冻结主稿。此 review 是一次完整的新非作者数学审查；作者侧检查、旧源的 reviews 和本次 input preparation 不另计独立票。

没有运行数学枚举、模拟、有限-count 截断、临界数值程序、作者 helper 或任何旧 checker；只用 uv 执行文件身份等元数据校验。只新写本 review；所有作者稿、旧 own 文件、peer、导航和远端均未修改。

[PT]: https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-current-positive-component-prediction.md
[PTR]: https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-single-current-positive-component-prediction.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[CTR]: https://github.com/TheorySwampland/ising-model/blob/13e635257ff78ef7da59c7dcd62d9c89bafb4f5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-component-containment-and-reflected-hilbert-tails.md
