# NKA-v2：最终完整审票的实际作者接收

2026-10-12 UTC。接收者 /root/overlap_subdivision_review，NKA-v2 的实际作者，unit Ising 3.3.9。本文是对 /root（Lacia）正式冻结、本人全文自读后交付的一张完整非作者、非盲审票的实际作者接收；不是新的数学审票，也不是 parent 出版或全题解决的确认。

**本人已亲自核对身份并完整阅读最终审票全部 272 LF，接受 NKA1–19、全部未编号证明和范围账的整体通过结论。0 异议，0 要求修改，0 候选修补。** 所接受的新增结果止于原完整 native 记录的全局降耦合密度、固定参数实际法的通过、精确原核积分和明确窗外贡献。旧总费用保持，近窗联合估计、NE7 一阶常数与原正第四振幅仍 OPEN。

## 1. 真实阅读顺序与最终对象

本人先复算主稿、author freeze、最终审票和正式 review-delivery JSON 的五项身份；审票与 /root 正式交付的 21,414 B / 272 LF / 0 CR、SHA256 与 Git blob 全部一致。随后本人实际完整读审票 1–145、146–272，两段均无截断；同时完整读 review-delivery JSON 全部 63 LF。实际全文阅读在 **2026-10-12 18:57:31 UTC** 前完成。下列接收来自这次亲自全文阅读，不是按作者/审者摘要、PASS 标题或文件哈希签收。

| 精确对象 | B / LF / CR | SHA256 | Git blob |
|---|---|---|---|
| native-kernel-thermal-average-checkpoint-v2.md | 22535 / 340 / 0 | 0787ee57ecc52561f3d5f8d56186f99e3b51d22c1ce0e2ab09dc779472cee0f1 | bf702e69f0b7d4ea26a3446945ce555c4b6c69cb |
| native-kernel-thermal-average-checkpoint-v2-author-freeze.json | 22339 / 369 / 0 | 4f1134678a227de39cbce274f681c2581e4e107ded3d02eaecdd1c0249fc44c1 | baa3a654df730244b658e76f89f2eb2757daaf7f |
| native-kernel-thermal-average-checkpoint-v2-full-review.md | 21414 / 272 / 0 | 120fbf8bbca7646a3c4914272fc745f8a151b0e73c1377d9d62c1f2ba690b85b | c5be069b06de9dbef49f4dc2e69d3a0d2856c432 |
| native-kernel-thermal-average-checkpoint-v2-review-delivery.json | 1955 / 63 / 0 | ef32ec02f23181c3ca00d4630ea4741218f114d82156b97d643877b562a24a33 | af1f856dc9f39363b30ee45fbdcea51f97eda5a2 |

四件均位于 /workspace/scratch/8adc72944d9b/。审者在 delivery 记录中明确其本人最终全文自读为 1–170、171–272，完成于 18:56:28 UTC，随后无编辑；最终复核时刻为 18:56:43.282519 UTC。本人的上述新阅读发生在正式交付之后，不把该作者接收倒填进旧审票或 review-delivery 的 pending-author-reception 字段。

## 2. 角色与来源账的实际接收

接受审票 §§1.1–1.2 的对象与角色陈述。/root 在形成前只给研究方向、原分母/原事件范围要求，未给 NKA5–19 的公式或证明；v1 保存后仅校正了“减小逆温对应物理升温”的术语。数学方向始终为全局降耦合，精确参数是 \(\tanh\beta(u)=e^{-u}\tanh\beta_c\)，并非把 \(\beta\) 直接误写为 \(e^{-u}\beta_c\)。这项术语校正不变成数学共同作者输入。

/root 知道作者身份，并曾接收本 unit 的 NE/NMT/NSM/NCP 等旧闭合链，所以本票如实是非盲审；这些旧链接收没有被当作本候选的先行审票。本人先前对 OLC 的非作者审查也不计入 NKA。NKA 本次只有 /root 的一张完整新票；本实际作者接收增加 0 票。source_split_review 未参与 NKA 形成或本票，不因旧 NMT/NSM/NCP 关系被增列为本候选审者。

接受审票 §1.3 的实际读深限定。其 NMT、NSM、NSR、NL、NT-stability、NT-remainder、LC 的本次新读都是列明的全文或切片范围，没有被扩大为全库或全祖先重审。作者 freeze 中我自己的来源阅读账与审者的新读账继续分别保存，不能互相复制。审票对 AF 切片、v1 以及旧 separate reviews/receptions 的未新全文读取也已明确。

本人这次接收没有新打开审者核读的 IHES 原论文 PDF，也没有把其首页/§2.1/§2.2 的实际读范围计作我的新阅读。接受审票如实区分：arXiv 1502.03050v3 直接访问失败；随后读到的 IHES 作者版与 arXiv v3 字节同一性未经核验。旧原论文或旧 NSR 祖先的已有读账不因这张新票而增加。审者的 primary-source 核验支持其审查，但本接收没有声称我重新审了这些外部证明。

## 3. NKA1–19 逐项实际接收

| 条号 | 本人接受的核定与保留边界 |
|---|---|
| NKA1 | 原 \(\beta_c\) 三维最近邻自由态、未经整体改幅的完整正 Gaussian，以及全部充分大实 \(R\) 均保持；\(\lambda_R,V_R,\mathcal B_R,\ell_R\) 不改定义。 |
| NKA2 | \(\mathcal A_R\) 就是旧固定原事件。全部有序点对和 onsite 保留，\(\mathcal K_R\) 用原临界 \(G_c\)。重复物理 marks 不删除；\(a=b\) 时仍可能有非平凡 even native component，只有 \(\xi=\varnothing\) 才是 marked singleton。 |
| NKA3 | 它是本条原核路线尚未支付的一阶均值门槛，不能宣称已证，也不能宣布它是整个原共形问题的必要条件。 |
| NKA4 | 每个有限 \(u>0\) 对应 \(0<\beta(u)<\beta_c\)。这是全局降耦合，非 observation time；辅助 marks prior 与 source variance 属自己的实际 \(Q_{R,u}\)。 |
| NKA5 | 接受有限完整记录的全部 HT 因子：\(\tau^M\)、所有未列奇边的偶状态、induced exterior even partition、\(w_aw_b/V_{\beta,H}\) 与全 even 归一化均完整。共同整数 cosh 因子在此 marginal 中取消，不借此对全部 counts 作未正当化求导。 |
| NKA6 | 接受双向有限密度的方向，正向含 \(1/\kappa_{H,u}\)，逆向含 \(\kappa_{H,u}\)；实际 \(V_{R,u,H}/V_{R,H}\) 未删。 |
| NKA7 | 接受由全部 incident edges 的有限局部 spin observable 定义 \(d_\beta(S)\)，包含内部边与 crossing edges。上下界 \((1+\tanh\beta)^{-m_S}\le d_\beta(S)\le1\) 正确，不是无限 partition 商。 |
| NKA8 | 接受固定 \(R,u>0\) 时亚临界 \(\chi_u<\infty\)、\(F_{R,u}\in\ell^2\)、augmented singleton 上界及 \(V_{R,u,H}\ge1\) 所支付的完整有限记录紧性。临界一侧仍单独继承旧 complete-record TV。 |
| NKA9 | 接受两种实际 native 完整记录法在兼容有限记录上的共同正支撑、TV 通过、实际 law 识别和双向 RN。没有扩大成整幅无限 spin/current 的跨温度绝对连续，也没有一致有界的 native 密度。 |
| NKA10 | 接受旧 single-edge occupation 差的正方向、各 incident edge 的单位四边形下界及其有限积分。回路可重叠，因为相加的是一点期望，不是相乘事件概率；不使用 parity FKG。 |
| NKA11 | 接受各坐标方向内部边数 \(\le N-1\)、\(M\le3N-3\)、\(m_S\ge3N\) 及指数上界。singleton 和先固定 \(S\) 再耗尽盒的边界均被覆盖。 |
| NKA12 | 接受原 \(N^{-2}=9\int_0^\infty ue^{-3uN}du\) 与完整密度相乘所得精确核积分。系数 9、actual variance 比、\(\kappa_u\)、临界核与原事件全部保留；可测性、Tonelli 和固定 \(R\) 有限性已完整核过。 |
| NKA13 | 接受从旧 finite-size shell 判据、Gaussian completion 与 IR 得到的 \(\lambda_R\ge cR\)、\(\mathcal B_R\le C\sqrt{\lambda_R}\)、\(\ell_R\ge c\sqrt R\)。这不是确定一个临界纯幂，也不控制 \(\eta_R\) 向上有界。 |
| NKA14 | 接受 \(n_R=b_0\ell_R\)、\(u_R^{(a)}=(a+4)\log R/(3n_R)\to0\)。原事件仅因 \(w_R\le1\) 保证 \(N>n_R\)，没有另选样本。 |
| NKA15 | 接受截尾积分经完整 RN 精确返回原 \(Q_R\) 后的 \((1+3vN)e^{-3vN}\) 因子。这里随机 \(N\) 没有替成均值，也没有用 NKA10 的松弛代替等式。 |
| NKA16 | 接受同事件原归一化窗外贡献 \(\le C_aR^{-a}\)，常数仅依赖固定参数。这支付一段非负积分，不给全部均值、全 law 近似或正振幅下界。 |
| NKA17 | 接受辅助实际 law 的 source-uniform 两访问上界；对角先用准确 augmented singleton 再由 \(S\subseteq C\) 上界 native。临界核保持，\(V_{R,u}\) 与同一个外部因子合法相消。 |
| NKA18 | 接受代入目前粗上界后仅恢复旧 \(CK_R\)。旧无条件 \(E D_R\le C\mathcal H_R\) 保持；本文没有证明比已有费用更小的一阶总界。 |
| NKA19 | 接受近窗联合积分与原 NKA3 的准确等价剩余门槛。窗边界单点无影响，改变充分大实 \(R\) 的起点不影响门槛；近窗实际联合估计仍未支付。 |

上述接收同时包括每个条号之间的未编号论证，尤其是：有限记录概率的可测性、同源正方差的非退化、孤立根、空 exterior、有限盒触边不强行配全环、无限法的真实识别、Gaussian shift 常数的一致性，以及两个积分分段的参数依赖。本人没有提出任何改变这些证明的补丁。

## 4. 完整原法、随机分母和 onsite 的接收重点

接受审票 §§3–6 对密度最容易错位之处的核定。对完整记录 \(\omega=(a,b,S,\xi)\)，逆向密度确切为
\[
\frac{dQ_R}{dQ_{R,u}}(\omega)
=\frac{V_{R,u}}{V_R}\,e^{uM}
  \frac{d_{\beta_c}(S)}{d_{\beta(u)}(S)}.
\]
辅助实验的 ordered source law 已随自己的相关函数和方差改变；其源先验与 conditioned current 的归一化是在完整原权中一起处理的。NKA5 的因子分解不是“只改 current 但保留旧 marks prior”的另一个实验。没有一个被遗忘的、可以免费删除的 source likelihood。

接受精确积分
\[
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
=\frac{9R^3}{\lambda_RV_R}\int_0^\infty uV_{R,u}
 E_{Q_{R,u}}[
 \mathbf1_{\mathcal A_R}\mathcal K_R(S)
 e^{-u(3N-M)}\kappa_u(S)]\,du .
\]
\(\mathcal A_R,\mathcal K_R,\lambda_R,\ell_R,w_R\) 在每个辅助期望里都使用原临界定义。将 \(\mathcal K_R\) 单独取成 \(N\) 就恢复 onsite 项 \(R^3/(\lambda_RN)\)；这不删除其余有序点对。NCP 的均匀 counting pair 法没有进入这次换法，原 \(N^{-2}\) 也没有换成 mass-biased sampling 或 \(EN\) 的倒数。

## 5. 原界限与未完成问题的实际接受

接受审票 §7 的正向局部范围：整个热核积分中的窗外部分确已被支付到任意固定负幂，而 \(u_R^{(a)}\to0\) 也有明确旧输入证明。这是可以独立保存的完整命题组；它与“已支付原 NE7 一阶常数”不同。NKA10 的回路因子不被当作 NKA16 的额外概率增益，旧 LC 的平均余项比较没有被重写成每个 even record 上的下界。

接受审票 §8 的严格停止点：需要共同控制实际 \(Q_{R,u}\) 中的原事件、完整临界核、\(M,N\) 和 \(\kappa_u(S)\)，而非分别取平均后自动相乘。精确留下的是 \(\sup_R\mathscr J_R^{\rm near}/\lambda_R^2<\infty\)。保留交叉核、使用 \(F_{R,u}\le\chi_u\) 是可能的工具，不是已经完成该估计的证据。本实际接收不添加新推导，也不把另一个确定性费用条件包装成正振幅。

全部极限仍按审票 §9 的顺序：先固定实 \(R\) 及每个有限 \(u>0\)，真实自由外盒耗尽并识别完整记录；再对已经定义的可数非负核作积分；最后才考虑全部实 \(R\to\infty\)。没有假设对 \(u\downarrow0,R\uparrow\infty\) 联合一致的外盒阈值。全 Gaussian 源是本路线探针，不是将 input/problem.md 缩减成一种测试函数。

原 positive normalized fourth amplitude、NE7 的一阶常数和完整原题继续 OPEN。即使以后完成 NE7，固定纯幂归一化、全部实 mesh 的统一极限、全部实 Schwartz 混合矩、唯一非 Gaussian tempered field、OS/cluster、分离核光滑性以及全部有限像 Möbius/SCT 仍须另行证明。本文不预签将来的 parent 采用、分批出版或论坛发布。

## 6. 旧件保护与最终交付门槛

在写本接收前，本人于 **2026-10-12 18:58:03.893177 UTC** 重核 author freeze 的 26 件不重复绑定对象，并核 author freeze 本身、最终 review 与 review-delivery，共 **29 个旧对象，0 五身份 mismatch**。NMT、NSM、NCP、OLC 旧链、NKA-v1 两件和 NKA-v2 主稿/author freeze/最终票均保持原字节。review-delivery 内 pending-author-reception 是交付时的真实历史；本接收用新文件闭合，而不回改其内容。

v1 与 v2 的区别仍仅为两个“降温”字样改成“降耦合”，以及如实记录术语校正的一句话；30 个完整 display 数学块逐字相同。v1 freeze 当时尚未完成自身全文回读或最终交付，这个历史没有被补造为完整旧链。本文也不修改旧作者 freeze 中的 0-review / pending-parent 形成状态，而以真实后继审票和本接收记录后来发生的事实。

本文写成后，本人将完整回读全文并再核上述旧对象及本接收身份，完成后才向 /root 交付精确 B/LF/CR/SHA256/Git blob。该句是交付门槛，不表示在文件尚未写成时已经自读。最终实际自读范围和最终复核时刻将由交付消息如实列出。此次实际作者接收增加 0 张数学票；接收交付后按 parent 要求暂停这一支，不扩建后继记录。

