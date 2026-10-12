# NBS-author-v1：最终完整审票的实际作者接收

Ising 3.3.9；2026-10-12 UTC。实际数学作者及本接收记录作者：/root/overlap_subdivision_review。唯一指定完整非作者、非盲审者：/root/source_split_review。指定者为本线程 /root，正式指定发生于 NBS 两件最终冻结交付之后。

## 1. 已实际完成的阅读与接收结论

我在最终审票及 delivery 正式交付后，先于 2026-10-12T20:34:38.633242 UTC 核对四件精确身份，再亲自完整阅读最终审票全部 402 LF，顺序为 1–140、141–280、281–402；三次返回均无截断。相邻 review-delivery.json 的全部 103 LF 随后单次完整读取。上述实际阅读全文完成不晚于 2026-10-12T20:35:21.902478 UTC。
我逐项核对 NBS1–21、全部未编号证明、原 law、同一事件、随机逆质量、所有系数、限序、来源和实际角色，**接受完整 PASS，无实质异议；0 必须数学修订、0 blocker、0 候选修补**。审票 §5 的来源段落定位澄清也予以明确接收，见本记录 §3。
本接收写于实际全文阅读之后，不以摘要、标题、消息或 hash 匹配代替本人阅读。NBS 只有 **1 张完整指定非作者、非盲审票**；21 条逐号判定属于这一整票。作者自读、实际接收、源核对、行政 guard 和未来 parent 采用均不新增票，不回填作者冻结时的 0 票历史。
本记录不预签 root 对它的采用或任何未来发布。本次在 GCL 审查的自然边界暂停后优先完成 NBS 作者接收，两者职责分开；GCL 内容及冻结后 AM/OM 只读摄取均不回填为 NBS 形成前提。

## 2. 精确绑定与保护核验

所有下列文件位于 /workspace/scratch/8adc72944d9b/，NUL 均为 0，均有终末 LF。

| 已有对象 | B / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| native-kernel-bubble-summation.md | 21323 / 322 / 0 | d0cba49209c76870364913f74bbd841b77b808e8e41ce3481b1089b82d72efd7 | 1c8daa0310d0975e3e34ff39c5711f098faf5790 |
| native-kernel-bubble-summation-author-freeze.json | 41393 / 802 / 0 | fcd8d203a58ee85c9ff6a06b10e0171b9a36fdd2b5a247e5eb63f17afedbb5d0 | 4d8f12fdbcbc0b44f2efd89c8a435e7521c59c5f |
| native-kernel-bubble-summation-full-review.md | 37915 / 402 / 0 | 6b2a762f48122f44f599fb50aa0e90f1e75a06b0c34e3ebf2a7dc1329748c0df | 0b83745d1f8a17c2077e7fb5a59b2d05c043e5b8 |
| native-kernel-bubble-summation-review-delivery.json | 4519 / 103 / 0 | a6e435e98f6b66eb670bf69baceda76ab967c3a7a1b27715681cb7257a9107db | e5fdf9fb3fd85198a085f7e097cef2f4fd5dbd2e |
| native-kernel-bubble-summation-review-input-guard.json | 22770 / 637 / 0 | 0678e317f2aecccf2973274655197102391d047eeb426f3aaff1576bd6fda742 | ef85a97b133bb1ba7d9cbaea751f6894a1594ad6 |

2026-10-12T20:35:36.611254 UTC，本人将作者 freeze 的 main、18 个 source descriptors、45 个 protected records，与审者 guard 的 60 个路径及 delivery 的四项绑定逐项复核。128 个描述符归于 62 个不同路径，另独立复核 delivery 自身，共 63 个已有对象；0 重复身份冲突、0 路径问题、0 mismatch。包括作者原绑定的全部 55 个不同路径、作者 freeze、审者额外保护的四件旧 intake，以及三件新审查行政／正文对象。
guard JSON 在本阶段仅作完整行政解析、逐字节校验及引用字段核对，并非另一次 637 LF 语义全文阅读；身份相同也不代表本阶段重读全部旧源。接收件的最终全文自读、终核和五身份将在其实际发生后另外交付，避免自引用。

## 3. 明确接收来源定位澄清

接受最终审票 §5 及 delivery 的唯一定位澄清：对冻结 NBS 主稿 §3、§8 等处写作“ADC v4 §5.2.1”的同一 MMS 引文，实际采用定位统一为 **Aizenman–Duminil-Copin，arXiv:1912.07973v4，§5.1，Proposition 5.1，equation (5.4)**。
命题号、式号、三维用途、比较方向和数学前提均不变；误差限于段落编号。原主稿、freeze、审票和其来源缓存保持原字节，不以此接收修改或掩去冻结历史。
本作者在形成阶段已有原记录所列的官方工具显示阅读；本接收阶段实际新读的是审者对官方 641–680 行及模型定义 224–286 行的核查记录，不将其新 primary 阅读抄成我的新阅读。两个工具返回均不等于取得并校验整篇原 HTML/PDF 字节。审票不因这项 locator clarification 增加数学修补数或另一张票。

## 4. 接受原实验、同一事件与合法的旧 NLA 输入

接受审票 §§2–3 对 NBS1–4 的核对。状态仍为指定三维临界最近邻零场自由态，所有边保持原 beta_c；全 Gaussian 源 w_R(x)=exp(-|x|_2²/(2R²)) 的幅度与尾部均保留，R 遍历所有充分大的实数。F_R、lambda_R、V_R、bubble B_R 和 n_R=b_0 lambda_R/B_R 不重校准。
有序物理 marks 的原法为 w_R(a)w_R(b)G_c(a-b)/V_R，之后仍采原 sourced current，并保留完整 rooted odd record (S,xi)。最终 law 不加入真空。重复端点取消 parity sources 但不取消物理根；非空偶源 odd 图并不强制为空，只有空 odd record 使用标记单点。
在同一原事件 A_R 上，N=|S|≥sum_{x in S}w_R(x)>n_R；不在事件外假定此下界。P_r 与 K_R 的空间求和都是 ordered，P_1=N，K_R 的 onsite 恰为 N。任何时候都不把原随机 N^{-2} 改成另一个样本的分母。
NBS4 引用的是已经闭合的 NLA16 的实际 susceptibility 形式，
\[
E_{Q_R}\!\left[1_{\mathcal A_R}\frac{P_r}{N^2}\right]
\le\min\{1,Ca_R\chi_{6r}\},\qquad
a_R=\lambda_R^{1/3}n_R^{-4/3}
=b_0^{-4/3}\mathcal B_R^{4/3}/\lambda_R,\quad1\le r\le2R .
\]
接受审者亲自从有限 QFM 的原适配、所保留 rho² 因子、200/48 两项及 homogeneous local test 重建这条既有桥梁。局部 q=epsilon 1_D 只用于有限导数测试，完整物理源和 current law 不变；合法应用后才抵消 epsilon⁴，F_k 和 V 的原因子在实际 root mixture 中正确传递，零率根不被排除。
有限 S 包含于加真空的 C 仅用于有界局部四阶 numerator。固定 R 和有限 D 后取实际 free-box native TV，利用 |S∩D|⁴≤|D|⁴；未将 random N^{-2}、事件或完整 law 移至 augmented C。旧立方覆盖的 overlap 27 及同样本插值保留 N^{-4/3} 后才用 A_R 的质量下界。该桥梁是已支付 NLA 的输入，不是本 NBS 新定理，也不新增其审票。

## 5. 接受全部核求和和正向尺度估计

接受审票 §§4、6 对 NBS5–11 的全部细节。MMS 在 d=3 给 |y|_infty≥3|x|_infty 时 G_c(x)≥G_c(y)。对整数 d_z=|z|_infty≥1，在 Q_floor(d_z/3) 平均；体积下界对 d_z=1、2 同样成立，故
\[
G_c(z)\le27\,\chi_{d_z}/d_z^3,\qquad
2^j\le d_z<2^{j+1}
\ \Longrightarrow\
G_c(z)\le27\,2^{-3j}\chi_{2^{j+1}}.
\]
未使用径向相等、指定临界幂或正振幅前提。CT 对该旧 MMS 接口的采用保持先行归属。
有限 annuli A_0=Q_{12}、A_k=Q_{12\cdot2^k}\setminus Q_{12\cdot2^{k-1}} 的体积界给平方根系数 125；两次有限几何和给精确常数 C_H=25³(1-2^{-3/2})^{-2}。接受完整 square-sum，不把其改成无限 l² 前提或乘以尺度数。
对任意实 R≥2，J=max{j≥0:2^j<R}；精确 dyadic R 也按严格不等号选层。Q_{12\cdot2^J} 内原 Gaussian 权≥e^{-108}，于是
\[
\sum_{j=0}^J2^{-3j}\chi_{12\cdot2^j}^{\,2}\le C\mathcal B_R .
\]
e^{108} 只是固定未优化常数，不隐藏 R 费用；此局部比较不改变全 Gaussian 源或临界态。
接受审票 §7 对 NBS12–17 的逐项核算：每个非零 ordered 距离属于唯一半开 dyadic shell；所有调用的外半径 2^{j+1}<2R 均落在 NLA 已证区间。以非负上界扩大到 P_{2^{j+1}} 可以重复计数较小距离及 onsite，但没有漏去任何原 pair；原 onsite N 单独保留。
同一样本除以 N²、乘原事件并取原 Q_R 期望，得到
\[
E_{Q_R}\!\left[1_{\mathcal A_R}\frac{\mathcal K_R}{N^2}\right]
\le n_R^{-1}+Ca_R\sum_j2^{-3j}\chi_{2^{j+1}}\chi_{6\cdot2^{j+1}}
\le n_R^{-1}+Ca_R\mathcal B_R.
\]
因 B_R≥1，
\[
\frac{n_R^{-1}}{a_R\mathcal B_R}
=b_0^{1/3}\mathcal B_R^{-4/3}\le b_0^{1/3}.
\]
故 onsite 已被同一费用定量吸收；不要求 n_R 为整数。再乘原 R³/lambda_R，接受新 paid bound 及原 NLA 上界的合法合并：
\[
E_{Q_R}[1_{\mathcal A_R}D_R]
\le C\min\{\mathcal F_R,\mathcal U_R\},\qquad
\mathcal F_R=R^3\mathcal B_R^{7/3}/\lambda_R^2,\quad
\mathcal U_R=R^3\mathcal B_R^{2/3}/\lambda_R^{3/2}.
\]
对旧 K_R=R³B_R³/lambda_R²，F_R/K_R=B_R^{-2/3}≤1；F_R/U_R=B_R^{5/3}/sqrt(lambda_R)。这些是明确尺度之比，不是实际期望下界。审票保留了额外 B_R→infty 与 lambda_R/B_R^{10/3}→infty 才能推出相应严格渐近改进的条件；NBS 没有证明该条件在原三维数据成立。
条件期望必须除以实际 Q_R(A_R)≥eta_0，故 E[D_R|A_R]≤C eta_0^{-1}min(F_R,U_R)。不移除事件指标，不宣称任一费用有一致常数；旧 NLA 另外已付的其他费用也不被本合并撤销。

## 6. 接受完整 RN、核积分和剩余联合量

接受审票 §8 对 NBS18–21 的原 NKA-v2 接口重建。固定 R、固定有限 u>0 后，beta(u)=arctanh(e^{-u}tanh beta_c) 是全局减小耦合的真实亚临界参数，其法有自己的 G_u、V_{R,u} 和 full Gaussian endpoint prior。
有限 complete odd record 概率中的 integer-current cosh 因子先精确抵消；禁用所有触及 S 的未列 odd 边，外部是 induced complement 上 even odd 图。令 incident edges 耦合为零所给 d_beta(S) 是固定有限 S 的局部有界 spin observable，不能写成无限 partition quotient。
接受旧 NKA-v2 所证明的临界及 fixed-u 辅助完整记录通过。亚临界 susceptibility 给 F_{R,u}∈l²，加真空 singleton numerator 只用于外逃概率；有限盒实际 V_{R,u,H}≥1，有限 core 内 records 有限，故获得真实辅助 countable-record TV。无须声称全无限 spin/current 法相互绝对连续。
相同 compatible finite-record 支撑上的 RN 方向为
\[
\frac{dQ_R}{dQ_{R,u}}
=\frac{V_{R,u}}{V_R}e^{uM}\kappa_u(S),\qquad
\kappa_u=d_{\beta_c}(S)/d_{\beta(u)}(S).
\]
没有丢失 variance 比、e^{uM} 或环境因子。u=0 是恒等约定，u=infty 的零耦合端点不用于 RN。
原随机 N≥1 满足 9 int_0^infty u exp(-3uN)du=N^{-2}。接受由此得到的完整非负积分、W_u=exp[-u(3N-M)]kappa_u，以及原 9R³/(lambda_R V_R) 与 uV_{R,u} 因子；critical kernel、原事件和 onsite 在辅助期望中仍保持原定义。
限序为固定实 R、固定 u>0、实际 free exhaustion、countable records 上 Tonelli，再考虑全实 R 的变化。固定 R 时 D_R≤R³/lambda_R 已保证所等价原均值有限；没有预设 uniform u/box 界来交换极限。
旧 near window u_R^(a)=(a+4)log R/(3n_R) 及 normalized far tail O_a(R^{-a}) 仍归 NKA。NBS20 的 near 上界来自本稿已经直接支付的原临界均值及积分非负性，
\[
0\le\frac{9R^3}{\lambda_RV_R}\mathscr J_R^{near}
\le C\min(\mathcal F_R,\mathcal U_R).
\]
使用旧 V_R≤CR³lambda_R 后，未归一 near 量的 lambda_R² 因子正确。没有另造更强的辅助联合 theorem。
接受 NBS21 原有
\[
H_{R,u}=E_{Q_{R,u}}
 [1_{\mathcal A_R}N W_u^{3/2}]
=E_{Q_{R,u}}
 [1_{\mathcal A_R}N e^{-\frac32u(3N-M)}\kappa_u^{3/2}].
\]
原同样本插值配 3 与 3/2 的 Hölder，保留 V_{R,u}、局部四阶 numerator 和 H_{R,u}^{2/3} 的完整关系。fixed-u 有限性不等于 u↓0 一致控制；本稿没有新支付这一 joint factor 的额外渐近收益。

## 7. 实际读深、历史角色与最终范围

本作者形成和冻结时的实际 main/source 阅读仍以原 802 LF freeze 与原正式交付为准。本阶段新增全文语义阅读是最终 review 402 LF 和 delivery 103 LF；metadata guard 不转为重读 60 旧件或全篇外部论文。
接受审票 §10 的真实个人 ledger，不冒领为本作者新读：审者本轮完整读 NLA386/其票188/作者接受106、NKA-v2 340/其票272/作者接受93；QFM 和 CT 主稿为其所列有限范围，CT audit114 为全文。NKA-v2 接收首次输出被截断后单独补读的过程按其记录保留；未读正文不能由 hash 或 guard 补足。
审者原为 QTM/QFM 等旧定理作者，并曾审 NMT/NSM/NCP/RNI/VMA；它没有形成 NBS，之前也不是 NLA 作者或其指定审者。它在本次 NBS 审查才首次全文读 NLA，早前只给源定位。故这一票是对新的非作者应用所作的非盲完整审查，绝不声称与全祖先无关系。原 NLA、NKA 的唯一完整审票均仍归 root。
VI 在 NBS 中仅为只读查重；审者没有新全文审 VI。CT wrapper、VI 旧 prefix 的身份恢复均为文本行政操作，不能据此扩张其正文读深。旧 QFM、NLA、NKA、CT/MMS 的已有结论保持归属；新增 NBS 仅为保留真实 susceptibility 的核求和及明确原事件费用，不扩大为全球或全库首创。
本人接受审票 §9 全部 21 项逐号判定，以及所有未编号的碰撞／零率、free-volume、严格距离、全实尺度、条件比较和来源边界。没有实质异议或待作者修补之处。
原 NE7 同一事件的一致一阶常数、等价 near-window 一致费用、辅助 joint factor 的额外增益、原 normalized fourth amplitude 的固定正下界，以及固定纯幂、所有实 mesh、全部实 Schwartz 混合矩、唯一非 Gaussian S' 场、OS/cluster、分离点光滑性和完整有限像 Möbius/SCT 全极限，均仍 OPEN。本 full Gaussian 探针不缩减原题。
本阶段仅新写此作者接收件。所有候选、freeze、review、delivery、input guard、旧稿及源缓存均不修改；repo、remote、peer、共享规则和 AGENTS2 均未动，AGENTS2 正文未读。没有数学程序、数值／符号 checker、枚举、模拟或旧测试；uv Python 仅作文本、JSON、路径与字节身份管理。
本文件经最后实际全文自读后冻结，最终五身份和全部保护对象的终核时刻另行交付；不预签该未来步骤，也不预签 parent 接收或出版。
