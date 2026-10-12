# 第十四批最终汇编范围审查

日期：2026-10-12 UTC。Unit：**Ising 3.3.9**。指定范围审查者：magnetic_upper；汇编作者：root / Lacia。数学 intake 为 e7ac6a699f3cf6bf3d5c5ded392327cae8baad10，已发表基线为 58345c9f1b9f4d0b1bf0fc713d33808713947726。

**范围判定：PASS，无需修改下列四件冻结汇编对象。** 本票并入已经完成的 OIA 采用预检查，核对原模型、原分母、实际根律、源范围、条件与一致窗口、阅读归属、文件身份及历史保留。它不是第五份分支数学审票，不给审查者自己的 MUI 再投数学票，也不预先证明出版脚本通过、远端提交成功或论坛发布成功。完整原题仍 **OPEN**。

## 1. 四件最终对象与实际阅读

| 冻结对象 | Bytes / LF | SHA-256 | Git blob |
|---|---:|---|---|
| [source-14](../input/source-14.json) | 40,019 / 652 | 73360e70bf3d16b8d8c09b1d03e3306fb192e087edfc90e39e84be131e25058a | 09a9d9e2b51e15f9fae14b5a4faa822e08790f9b |
| [第十四批报告](../output/batch-14.md) | 21,480 / 364 | 30d458c16612a903d732191de7ad4d9b9f9110e0a66f09b67034cb05d895d888 | 9b2b8c6ad78d2a88d75fda73aeb6878e5366fede |
| [README 整件](../README.md) | 76,468 / 842 | 2a4d0eb11b01c27e64a81397811e64bfbc8b96d578bb23d775aaa3661a817a8b | 465074642e82f14db19835af056077d77d1ed6c2 |
| [汇编范围](assembly-scope-14.md) | 14,580 / 94 | 8937400047950f39cb799c8315e215f638950ac36c9cf590c2085c010bff735f | b9a9336c4d3cbfb00358fb6c14cb6024f124625c |

本票实际完整读 source-14 的 LF1–330、331–652，报告的 LF1–200、201–364，汇编说明的完整 LF1–94。README 新读的是全部新增前缀 **LF1–64**；整件 842 LF 用哈希绑定，其余从第十三批标题起的历史尾按原字节逐项比对，**不声称本批新读了全部 842 LF 历史正文**。

一次同时显示多个文件的输出截断了汇编说明及 README 前缀的一部分；两者随后各以独立完整显示补读。另一次 CC/TA 选段组合输出截断了 TA 中段，随后独立读回 TA LF234–442。所有下面登记的范围都以实际恢复后已读内容为准；显示请求本身不等于完成阅读。

四件实际 bytes、LF、SHA-256、Git blob 均与 root 的冻结消息和汇编表一致。JSON 已按实际字节解析，未使用摘要代替来源索引。未修改这四件或任何作者稿、指定审票。

## 2. 原题、审查独立性和辅助阅读边界

审查者在本批已完整读取当前远端 AGENTS.md、ENTRY.md、input/problem.md 和 input/README.md；未读取 AGENTS2.md。原题仍要求规定临界无限自由最近邻 Ising 态、一个固定 \(c>0\) 与 \(\Delta_\sigma\in(1/2,1)\)、所有实网格的 \(\mathcal S'\) 律及全部实 Schwartz 混合矩、非高斯见证、完整 OS/聚类、分离点光滑核及精确二点规范、包含特殊共形变换的完整有限像 Möbius 协变。四件汇编没有把这些量词改成方差自适应、子序列、有限盒或非负探针的较弱目标。

magnetic_upper 是 MUI 作者和 TE 的指定数学 reviewer；MUI 的独立数学判定来自 trace_amplitude。本票只核汇编如何使用这些已审合同。TE 的新概率证明已经由本审查者完成唯一指定复核，不在此增加另一个独立物理证据数。CC 和 TA 的数学判定分别继承其唯一指定 root、component_contact 审票。

为核对本次摘要与采用接口，本票新增实际阅读如下：

| 对象 | 本范围审查中的实际阅读 | 用途与未扩张部分 |
|---|---|---|
| [intake-14](intake-14.md) | 完整 LF1–38 | 固定快照、树元数据和旧对象边界 |
| [CC main](../work/component-contact.md) | LF1–34、194–342、414–489 | 实际源及支持定义、接触几何、原尺度、singleton 阻断、固定可和场混合、有限组件传递与来源边界；其余主稿不计新全文阅读 |
| [CC handoff](component-contact.md) | LF92–192 | 作者实际来源、原件缓存与失败、后续 OIA 用途；前段未计新全文阅读 |
| [CC 指定审票](../work/component-contact-review.md) | 完整 LF1–157 | 全部已审合同、条件律和无限组件构造的批准范围；不是本票重开其全部 primary 祖先 |
| [TA main](../work/trace-amplitude.md) | LF1–86、234–442 | 原态、原分母、响应证书、全部条件噪声、复变换及有号混合源、失败和来源；似然/曲率中段按完整指定审票核范围 |
| [TA handoff](trace-amplitude.md) | LF131–174 | 作者阅读与 discovery 边界；前段未计新全文阅读 |
| [TA 指定审票](../work/trace-amplitude-review.md) | 完整 LF1–306 | 两种边缘、不同窗口、响应与累积量、固定有号列表的精确批准范围 |
| [MUI 指定审票](../work/magnetic-upper-input-review.md) | 本批作者接收时完整 LF1–179 | 作者已核最终身份、完整接受 PASS；本票不再独立投自己的 MUI |
| [TE main](../work/thermal-endpoint.md)、[handoff](thermal-endpoint.md) | 本批指定数学审查时已完整读 336、67 LF | 沿用已完成的唯一 TE 数学审查；其 [242 LF 审票](../work/thermal-endpoint-review.md) 已由 root 完整接受 |

上表与 source-14 中的作者、指定 reviewer 实际阅读分别记账。完整读取他人的审票不会把审票所列 primary 页图变成本审查者亲自看过的页图。本票没有重新打开 LW、Ott、ADCS、ADC、FSS 或 peer 长 Coulomb/rigidity 祖先。MUI 作者阶段本审查者实际读过的 AF/Panis 原件范围继续由 MUI handoff 登记，不扩大。

## 3. 四分支摘要的范围核对

### CC：两种条件律、两个根律和有限性的范围

四件汇编正确区分给定奇边 \(O\) 与给定完整正支持 \(F\)。前者保留独立正偶边上耦合 \(E_{\rm ev}=\xi\setminus O\)；后者是半耦合 \(J/2\)、同一磁场、一般非空源 \(\Theta=\partial F\triangle B\) 的条件奇偶律。报告保留 \(W_\Theta\) 分母，没有把它改成 vacuum 分母，也没有把条件奇偶律说成完整支持独立。

微观 \(p<1/30\)、\((6/5)6^{-r}\)、\(31/25\) 和对数尺度使用原最近邻耦合范围；源正常数只需严格正。无条件加法坏事件界适用于所有 \(t>0\)。给定支持的路径界则保留两端 \(u_z u_y\) 因子，必须有正的扩大 patch、固定 \(\alpha\ge0\) 与 \(t\ge N^{-\alpha}\)。这个较强条件版本没有扩张到额外 odd-incidence 条件；实际 response-root 和实际 vacuum odd-incidence 根律没有互换。

CC22 只把三个相互分离的奇基数组转成接触，仍需实际支持法则中的几何事件频率。CC33 的 singleton-adjusted-source 结论是其接触贡献上界，不是这类组件本身的频率结论；整个 \(T_N^2=o(\chi_{\lceil N\rceil}^c)\) 窗口内的消失与已审稿一致。

CC39 只用于规定临界态、固定非负 \(\ell^1\) 场和可容许有限物理源的**单 current**。报告及汇编先说明有限图恒等式，再以实际有限组件传递条件律，没有在无穷多边上直接定义一个未经归一的支持多项式。没有扩张到两个 currents 的并集、无限非零恒场或一致组件直径界。

### TA：原分母、实际边缘和三个不同的窗口

TA 的线性迹 \(X_N\) 始终使用原 \(V_N\)，实际方差 \(v_N=1+O_f(\chi^{-1/2})\) 没有被暗改成一。给定 \(Q\) 的 \(S\) 条件独立性没有变成无条件 \(Q\) 独立或高温。实际边缘 \(\pi_t\) 含 \(tY_0+R_t\)，冻结倾斜 \(\rho_t\) 只含 \(tY_0\)；报告的双向熵 \(\epsilon_N^2t^4/32\) 与 TV \(\epsilon_Nt^2/8\) 对应已审实际密度。

实际 \(\pi_t\) 下曲率比较的条件为 \(T_N\epsilon_N\to0\)；与冻结边缘比较及完整边缘 TV 的条件为 \(T_N^2\epsilon_N\to0\)。每个 \(t>0\) 的直接响应缺陷比较则只有 \(\epsilon_N\) 误差，不需要前两项增长窗口。四件没有混用这三个陈述，也没有微分一个单纯压力排序。

Lee–Yang 用于实际线性 \(X_N\)，从而
\[
-\kappa_4(X_N)\ge\frac6{t^2}
 [\mathcal K_N(t)-(1-\kappa)\epsilon_N]_+.
\]
原变量的转移还保留已审 \(O_f(\chi^{-1/2})\) 四阶误差。这里的 \(D_N\) 是原单位方差第四亏损，而 TA 的原符号 \(\delta_N^{\rm orig}\) 也表示这个完整亏损，不能再套用 OIA 的 half-Binder 因子二。报告的 \(D_N\) 用法与此一致。

全部条件噪声和混合项的 \(O_f(\chi^{-1})\) 预算、实际局部第四项双符号、固定复域与固定有号列表的同阶误差均保留批准范围。它们没有提高原场到 linear trace 的旧误差，也未给 nonlinear \(Y_0\) 赋予 GHS/Lee–Yang 性质。正 \(\mathcal K_N\) 或 \(\mathcal J_N\) 输入仍未证明。

### MUI：严格正分母与实际磁化

采用以 trace_amplitude 的完整指定审票为准。报告保留每条无向键一次计数、无量纲 \(h\) 固定、实际有限场端点
\(\eta=6\varepsilon M_\beta(h)/h<1\) 及压力的充分条件。压力差系数三与磁化微分系数六没有互换。

原 \(q_N^{\rm mag}\) 是均匀磁化上比较量，并非 AG 的接触概率。报告特意区分二者。只有在 \(\varepsilon_N\chi_{\lceil N\rceil}^c\to0\) 且另有固定 \(q_*<1\) 输入时，才能产生固定响应损失。实际非线性压低要求及 \(6\varepsilon\chi_\beta\ge1\) 对零场线性代入的阻断均保留；没有反推实际正场分母必定失败。

应用源目前是固定非零非负 \(C_c^\infty\) 源、固定 \(u>0\)，或独立支付远离零的紧区间一致性。四件没有把这个有界上比较延长到固定 \(N\) 后的 \(u\downarrow0\)。AF 的经典原则被明确归属，Panis 高维磁化上界没有成为三维前提。

### TE：实际概率归一与条件热尺度

TE 的对象是原零場亚临界 \(G_\beta/\chi_\beta\) 端点及其易感率加权谱概率；范围为 \(\beta_c/2\le\beta<\beta_c\)、所有实 \(N\ge1\)。汇编保留常数 transfer 项对应的无穷远原子、空间 cutoff 的整数部分和 \(\lambda_N\) 的实尺度，没有假设未加权谱测度有限或存在统一 pole residue。

\(a\le1/256\) 下的 \(5/8\) 是三坐标**同时**越过所示尺度的概率下界；它不要求坐标独立，也不意味着所有端点超过该尺度。各固定 \(p>0\)、\(q\in(0,1)\) 的矩/分位下界沿用 TE20–21 的相应小ness 条件；严格平方根尺度改进仍以额外 \(\chi_N^c=o(N^2)\) 为前提。更强幂率仍需额外临界易感率上界。

## 4. OIA 采用预检查正式并入本票

采用记录 [aggregation-adoption-14.md](aggregation-adoption-14.md) 已完整读 **156 LF**，实际身份为 **8,837 B**，SHA-256 **4d555865f293a3c4bfccc1768b363f7bddf5e7be692070ade73cb649301c536c**，blob **6770cd6d8ad8c1907568f396652b14d051ab50ea**。本票不另建第二份采用审查。

必要 peer 原件按 intake 保存的完整缓存身份为：

| 对象 | Bytes / LF | SHA-256 | Git blob | 本人实际阅读 |
|---|---:|---|---|---|
| OIA main | 26,043 / 366 | 5e69bb5232d478e615eb9b8e10a6d27cfd9e7e85f007b99d29608e94cbe4842c | 47806305e40f29f686af01624c92b196f93a735b | LF1–298，含 OIA1–25 及全部所用证明 |
| OIA 指定审票 | 30,542 / 204 | 2e29545e451a32f071971b185fa4b489129ce6b43f82eb25d0eaae16fb096663 | 3d0ab84945b85bc225f3d290cf384daa788a15b6 | LF35–158，完整所用 §§3–10 |

两缓存实际哈希均与远端冻结 blob 对齐。本审查者没有读 OIA main LF299–366 的后续 Palm/ledger 全文，也没有读完该 204 LF peer 审票。root 的两件全文阅读与本人的上述选段阅读已在四件汇编中正确分开。

另实际读本 unit [SFR main](../work/spatial-field-response.md) LF46–150 和 [原审票](review-spatial-field-response.md) LF1–88。其整件 blob 分别为 fbbf83d0c3a8588b92fc46051f74888a8629f34d、8a50a0983ee6faf5223a00746c30ff5b2377794b；这不是本人的新整件 SFR/审票阅读或原 primary 全链审查。

**系数和根分母。** 对完整 Gaussian 源，\(D_N=2\delta_{\rm peer}\) 正确给
\[
q_N(u)\le\frac{D_Nu^2}{3}
 (1+D_Nu^2/6),\qquad
\int_0^Uq_N(u)\frac{du}{u}
\le\log(1+D_NU^2/6).
\]
vacuum 的真实 \(r_x=b_x/\tanh b_x\) 加权活跃度上界为 \(D_Nu^4/3\)，其 \(du/u\) 积分上界为 \(D_NU^4/12\)。AG2 的分母为
\[
\sum_xb_xm_b(x)=aF_N'(a)=u p_N'(u)>0,
\]
与 OIA 的 \(w_xm_b(x)/F_N'(a)\) 根权完全相同。

SFR10 的 union 组件缩到第二色组件、删去第一色 odd-set 约束，给出所需**上界**。随后完整有序协方差行包括对角点，在相同 current 配置上切换源。两份 even-ghost 因子中保留的
\[
\frac{b_z}{\tanh b_z}\operatorname{sech}^2b_z
=\frac{2b_z}{\sinh(2b_z)}\le1
\]
恰好支付唯一 surviving 站点的切换权，没有遗漏因子二或另插 unweighted 根律。

**有限盒与原方差。** 令有限源方差为 \(C_H\)，则固定 \(N\) 下 \(C_H\to V_N>0\)，四阶矩也收敛。若先取自身规范 \(a_H=u/\sqrt{C_H}\)，则 \(a_H\to u/\sqrt{V_N}\)；\(\ell^1\) 源尾和有界自旋给紧 \(a\) 区间上的响应导数收敛，支付 \(p_H',p_H'',D_H\) 的极限。也可先保留非规范的 \(F_H,C_H\)，通过固定源极限后再选择 \(a\)。两个次序都不要求有限盒在极限前满足 \(C_H=V_N\)，也未断言无限体积零点乘积。

**无限接触事件。** 固定根盒、有限路径见证和真实根尾足够单向传递阈值二事件，不要求整个有限盒组件事件概率收敛。只有 CC39 对实际单 current 根组件的有限性成立后，有限组件 degree sum 才使 \(|A_x\cap C_x|\) 为正奇数，阈值二与三因而等价。四件汇编正确把这一加强归给本批 CC，而未读回旧 OIA 为其原有定理。

**正幅度转换仍有前提。** 令 \(x=D_Nu^2/3\)，AG4 的右侧为 \(x+x^2/2\)，因此其反解给
\[
\liminf D_N\ge\frac3{u_0^2}
 (\sqrt{1+2q_0}-1)
\]
在实际接触或已通过 CC22 转换的几何频率下极限至少 \(q_0>0\) 时成立。AG9 的 \(6(e^{c_0}-1)/U^2\) 同样来自真实 \(du/u\) 积分的独立正下界。四件没有把这些未证前提写成已取得的正非高斯幅度。

采用范围保持**完整正 Gaussian Schwartz 源**。它与下节 MUI/TE 当前紧支撑源的范围没有互相替代；所有实 Schwartz 的完整题面也没有因此缩窄。

## 5. \(N^{5/4}\) 同一窗口的完整量词

这里引用分别已经指定审查的 MU28、MU27 和 TE6、TE20、TE21，不为 MUI 增加自审票。固定非零非负 \(f\in C_c^\infty\)、\(u>0\)、\(0<K<\infty\)，令
\[
h_N=\|f\|_\infty u/\sqrt{V_N},\qquad
0<\varepsilon_N\le Kh_N,\qquad n_N=\lceil N\rceil.
\]
所有 \(N\) 均为充分大的实数。MU28 给
\[
a_{\beta_N,n_N}\le C_{f,u,K}N^{-1/2}.
\]
TE 的 escape 半径因而满足
\[
\frac{n_N}{16\sqrt{a_{\beta_N,n_N}}}
\ge c_{f,u,K}N^{5/4}.
\]
由于 \(n_N\ge N\)，ceil 不造成损失。由 TE6 得到至少 \(5/8\) 的三坐标同时逃逸概率，由 TE20–21 得每个固定 \(p>0\) 和固定 \(q\in(0,1)\) 的对应长度下界。常数和充分大阈值可依赖固定 \(f,u,K,p,q\)，其中分位阈值可依赖 \(q\)，并对允许的正温差选择统一。没有 \(q\downarrow0\)、\(u\downarrow0\) 或任意随 \(N\) 改变源的统一结论。

在同一实际均匀正场 \(h_N\)，MU27 的两个比值误差至多 \(12K U(h_N)\to0\)。比值可以包含 \(\varepsilon_N=0\)，有限的 \(G_{\beta_N}/\chi_{\beta_N}\) 概率则必须严格亚临界。被定位的端点是**零场亚临界二点端点**，不是正场磁质量、critical block variable 或 odd-source current 的同一抽样。

因此汇编的共同窗口结论成立，但它只比较两个未知共同响应，并定位一个不同观测量的下尺度；没有得到共同磁化上幅度、上相关长度或多 ghost 接触概率。

## 6. 来源归属、有限读取与重复证据边界

source-14 的 AF/Panis 作者、reviewer 实际读域与 MUI handoff 和正式审票一致。原 PDF 版本、尺寸与 SHA 保留；Panis 的 \(\bar\gamma\) 和 \(d\ge4\) Theorem 2.7 不因中文摘要省略题目符号而变成三维定理。显示预算的 \(O(n),O(n),O(a^2n)\) 仅说明该直接替换无法闭合，未反写成实际量的下界或所有改进方法不可能。

CC handoff 与 root 审票分别说明 LW §1 的原页、Ott 的 A.1 及不同实际图像读域；本票核对这些记录和 source-14 一致，没有把作者看的 Ott 页图归给 root。ADCS 的新 abstract/version 检查与既有 continuity 合同分开；ADC 的旧页图、FSS/Watson 旧证书和一般 GKS/GHS/LY 输入没有被新来源索引重复算作新增 primary 审查。TA 的一次 discovery 没有被计作新 theorem 或文献缺失证据。

peer OIA 的全 Gaussian 合同有明确原件、原审票及采用证明边界。peer Ising 3 的长 Coulomb/residue/thermal-window/rigidity 链未全审，因而不作 TE 的无条件前提；未读其他 unit 的变更标题也没有被采用。单位间地位保持平等。

四条分支各有唯一指定数学审票，作者已完整接收的记录一致；CC reviewer 的协调讨论已披露。MUI 179 LF 审票已由本人完整接收并接受，TE 242 LF 票已由 root 完整接受。本票并入 AG 范围检查，不生成新的第五个数学票或给公共经典祖先增添独立物理证据。

## 7. 十二对象、旧文件、README 历史与最终集合

本票按实际文件 bytes、LF、SHA-256、blob 逐项检查 source-14 绑定的 **12 个主稿／交接／指定审票**，无身份差异。CC、TA 主稿/交接还与各自完整已读审票表一致；MUI、TE 与本批此前收到的独立冻结身份一致。计数为：

| 类别 | 文件数 | 合计 LF |
|---|---:|---:|
| 四主稿 | 4 | 1,564 |
| 四作者交接 | 4 | 512 |
| 四唯一指定数学审票 | 4 | 884 |

已发表第十三批 receipt 的 commit 为上述基线，own tree 为 4df50a6d666eb7bf0b8fe6fdb25cff2f8a3d5dd4，列出 251 个文件。逐项重新计算旧 **250 个非 README** 文件的 bytes、LF、SHA、blob，changed/missing 均为空。未把当前待审来源索引自身当成这些旧文件的唯一比较标准。

旧 README 缓存为 70,135 B / 786 LF，SHA-256 214c810b953ea97a661546b7fbdd1b19432db0bf5ab9e306cb1604c29b4a0dde，blob 2bae7ac6f0c4aff6c7b6336d3265549fbcfc8df8，与基线 receipt 一致。从行首“## 第十三批”起的历史尾和新 README 对应尾部**逐字相同**：

- 历史尾：69,049 B / 778 LF；
- 历史尾 SHA-256：825b6b7c666b19ae49d92ce3eb8aab90e914c12b08e35b6c9cfdda424a79183a；
- 新增前缀：7,419 B / 64 LF；整件 842 LF 的最后 778 LF 没有变动。

写入本票前实际为 268 件，其中旧 251 件和已完成新 17 件，无额外未知文件。唯一待加入的是本票；加入后为 **18 个新文件、269 个总文件**。十二数学件之外的六件为 intake、AG adoption、source index、report、assembly、本最终范围票。只有既有 README 更新，旧非 README 不改。

intake 外部完整快照的元数据也已核对：root 7、research 15 个直系子项均明确未截断，own tree 与基线相同；ahead 17、behind 0、17 commits、293 个 changed-file records 一致。该检查只核元数据，不声称阅读这 293 个变更文件全文，也不代替出版时对新 parent 的重新取树。

## 8. 执行状态、修补归属与最终判定

本票没有运行数学程序、模拟、枚举、符号 checker、证明助手或旧数值证书。所有 Python 均通过 uv，仅用于读取 JSON、计数、散列、文件集合和字节等同性。这些身份检查不承载数学证据。

root 告知外部出版 checker 正把旧批 source13 的 frozen_objects 字典假设适配为本批 source14 的三项列表；这是外部元数据接口修补，不是上述科学稿修订。本票未执行该出版脚本，未代替其指定静态代码审查，也未把修补表述为实际运行成功。送审文本保留了完整出版检查在全部文件齐备后另行运行的顺序。

实际出版仍需读取新 main parent 及完整 root/research maps，核 own 基线，仅替换本 unit 子树，保留全部 concurrent siblings 的 mode/type/sha，执行非强制 expected-head 更新，并按实际响应与 ancestry 记录结果。本文不写未发生的 commit、完整 Merkle 成功或论坛回执。论坛只按已授权流程在真实成果提交且验证后低频交流，不作为证明输入。

**最终范围结论：PASS，无修订要求。** 四件冻结汇编与已批准分支的假设、原态、源、分母、根权、实尺度、误差窗口、条件性正幅度转换、来源归属及交付集合一致。本人仅新增这份最终范围票，保留四件作者汇编及所有并发成果。后续若更改送审四件，必须按新身份核对具体变更，不能沿用本票去批准未审内容。

本批仍未证明实际分离奇性组的正频率、集体 \(\mathcal K/\mathcal J\) 正下界或共同热窗口的有效磁化上幅度。完整原题的固定纯幂场极限、全部实 Schwartz 混合矩、非高斯见证、完整 OS/聚类、光滑分离核和 Möbius 协变继续 **OPEN**。
