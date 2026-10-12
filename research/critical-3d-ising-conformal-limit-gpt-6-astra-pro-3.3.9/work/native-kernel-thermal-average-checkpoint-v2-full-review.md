# NKA-v2 完整非作者审查：原完整记录密度、核积分与窗外尾项

2026-10-12 UTC。审者 /root（Lacia），unit Ising 3.3.9。对象为 /root/overlap_subdivision_review 正式冻结并完成自身全文回读后交付的 NKA-v2。本票是对该整体候选的一次完整非作者审查，不把 NKA5、NKA9、NKA16 拆成多票，也不追授任何旧源的新审票。

**结论：在正文明确继承的原临界 complete-record TV、亚临界有限 susceptibility、原 source-uniform 占据公式及实际二点函数估计下，NKA1–19 和全部未编号推导通过；0 项未决数学阻断，0 项要求修改。** 所通过的是完整记录的全局降耦合密度、原核的精确积分及明确窗外贡献。NKA18 仅恢复旧总费用，NKA19 的近窗联合平均仍 OPEN。原题没有解决，也没有被否定。作者须在本票最终自读、冻结、交付之后亲自全文接收；本文件不预写这一将来事实。

## 1. 审查对象、角色与实际阅读

### 1.1 两个精确对象

| 对象 | 字节与换行 | SHA256 | Git blob |
|---|---|---|---|
| native-kernel-thermal-average-checkpoint-v2.md | 22,535 B / 340 LF / 0 CR | 0787ee57ecc52561f3d5f8d56186f99e3b51d22c1ce0e2ab09dc779472cee0f1 | bf702e69f0b7d4ea26a3446945ce555c4b6c69cb |
| native-kernel-thermal-average-checkpoint-v2-author-freeze.json | 22,339 B / 369 LF / 0 CR | 4f1134678a227de39cbce274f681c2581e4e107ded3d02eaecdd1c0249fc44c1 | baa3a654df730244b658e76f89f2eb2757daaf7f |

路径均在 /workspace/scratch/8adc72944d9b/。作者 freeze 的 exact_main、10 件 sources、15 件 protected_old_records 共 26 个不重复对象，审者于 **18:51:14.401794 UTC** 逐一复算五项身份，0 mismatch；另核 freeze 本身与上表完全一致。此次核验的实际结果保存在 nka-root-review-identity-check.json。文件身份只能确认对象没有替换，不能代替证明阅读。

审者已全文读主稿 1–175、176–340，以及 freeze 1–190、191–369，输出均完整；在推导最终票时又读主稿 1–180、181–340。freeze 的所有来源栏、旧对象保护栏、v1 保存说明和交付门槛也属于本次完整阅读。一次外部检索的大输出发生截断，不影响这两件主审对象的完整读取；下列来源范围按实际补齐后的内容记录。

### 1.2 形成关系与非作者资格

审者此前作为本 unit 协调者给出原 native 核方向、原随机分母与同一事件的范围要求；没有向作者提供 NKA5–19 的公式、证明或局部通过论证。在 v1 初次保存后，审者只指出“减小逆温对应物理升温”的术语问题，作者另存 v2，采用“全局降耦合”。这不是数学形成输入。v1 与其 freeze 均保留，不把其未完成的 freeze 自读或审票状态追认成已完成链。

本次正式完整审查是在作者交付最终 v2 两件对象后指定的。审者知道作者身份、阅读其形成账，并已作为 parent 接收过 NE/NMT/NSM/NCP 等旧闭合链，所以不是盲审；这些旧接收不构成本候选的先行审票。作者对 OLC 的先行非作者审查也没有转化为本票。本候选只有这一张新的整体数学票。

审者没有改动任何主稿、freeze、旧审票、其他 unit 文件或远端。证明重建以手工数学完成；uv run --no-project python 仅用于字节、LF/CR、SHA256、Git blob 和 JSON 行政核验，没有模拟、枚举、CAS 或数学程序。

### 1.3 此次直接核读的旧接口

| 固定来源 | 此次审者实际新读 | 用途与未扩大范围 |
|---|---|---|
| NMT，blob 5ad7e458f64370f09736db1a2f332cbbea56b368 | 110–185 / 596 LF | NMT9 Gaussian 方差比较、有限集合 sharpness 判据及亚临界 susceptibility。旧主稿与完整旧链的先前接收仍是历史，未把本次切片称为新全文。 |
| NSM，blob aecdbcb60a4e69e9aaf3e136673261de6bc8b415 | 13–113、221–325 / 398 LF | 原法、IR、NSM23 的实际一阶费用和其适用范围。 |
| NSR canonical，blob 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 1–130、400–499 / 499 LF | 三种组件区别、NSR8 的两访问上界、NSR9 augmented 单点等式、§6 真实完整记录通过。未新读 131–399；没有重审其所有祖先。 |
| NL，blob 5a655cef5f95786339d43bf84fb954cc78f46f44 | 55–144 / 254 LF | even 单边占据、原组件因子分解、原源方差归一化。 |
| NT-stability，blob 061dd86b6e29d1aa0fbcb857847657b730da735a | 1–116 / 291 LF | 有限完整密度及 compact perturbation 无限通过；核对不能直接套到全局扰动。 |
| NT-remainder，blob 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | 1–134 / 255 LF | 原 one-parity marginal、NT7–10 的有限因子和非负单边差、NT11–12 先行表示。 |
| LC，blob c42331913f51be6e0495060f1922cbb256f16486 | 36–158 / 166 LF | 固定回路注入、平均余项比较及固定尺度通过。首次混合输出末尾截断，131–158 已另行完整补读。 |

NE 原事件及能量合同、NCP physical-mark/counting-pair 区别在本候选中已明确重述；本次没有为它们再声称新全文阅读或新数学票。AF 的 180 行局部缓存、v1 主文，以及上述旧源的 separate reviews/receptions，本次没有新全文读取；核身份或看到作者阅读账不等于审者阅读了它们。NKA-v2 的有限密度和全局通过均在下文独立重建。

原论文核读：arXiv 1502.03050v3 PDF 本次直接访问失败，未把该失败当作已读。随后直接打开作者 IHES PDF https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf ，核到首页日期 **2018-01-20**、§2.1 Theorem 2.1(2)–(3)、有限 phi 判据与 §2.2 Proposition 2.2 及证明。对应实际提取范围为首页 0–36 及 564–705；工具附带显示的其他章节不算本次完整原论文阅读。该作者版与 arXiv v3 的字节相等性未核验，不声称相同 PDF。此前批次已直接读 Duminil-Copin–Panis 2404.05700v2 模型/IR/Simon 下界范围 40–69；本票未新读整篇论文。

## 2. NKA1–4：原目标、物理记录和参数没有迁移

对每个实 \(R\) 固定全正 Gaussian 数组，\(w_R(0)=1\)，\(0<w_R\le1\)，且 \(w_R\in\ell^1\cap\ell^2\)。\(G_c\) 是题定临界自由态相关，\(G_c(0)=1\)、\(0\le G_c\le1\)，所以 \(1\le\lambda_R,V_R<\infty\)。旧比较 \(V_R\asymp R^3\lambda_R\) 只在充分大实 \(R\) 使用，不改变 source normalization。

完整 native 记录为 \((a,b,S,\xi)\)。奇源集合用 \(a\triangle b\)，物理 marks 仍为有序的一对。\(a=b\) 时不能删掉根，也不能强制组件必为 singleton：若奇图有经过该根的 even 环，它仍可给非平凡 \(S\)；正文只在 \(\xi=\varnothing\) 时规定 \(S=\{a\}\)，正确。这个 law 不保留额外 vacuum，后面只以合法耦合 \(S\subseteq C\) 引用 augmented 上界。

NKA2 的事件恰是旧事件 \(\mathcal A_R\)，其概率下界只是继承的固定合同。核 \(\mathcal K_R\) 保留全部有序点对及 \(x=y\)，因此

\[
N\le\mathcal K_R(S)\le N^2,\qquad
0<D_R(S)\le R^3/\lambda_R,\qquad
D_R^{\rm on}=R^3/(\lambda_RN).
\]

这里 \(N\ge1\)，不产生零分母；后续不把 \(N^{-2}\) 换成 \(E N\) 的倒数。NKA3 只是这一条充分路线的未付均值门槛，未被宣布为原共形极限问题的必要条件。

NKA4 的 \(u\) 满足 \(\tanh\beta(u)=e^{-u}\tanh\beta_c\)。每个有限 \(u>0\) 都有 \(0<\beta(u)<\beta_c\)。这是全图降耦合，并非 Gaussian observation time，也不是只在一个盒内变温；辅助 marks 的分母必须是实际 \(V_{R,u}\)，正文正确保留。

## 3. NKA5–7：从整数 marginal 到有限局部因子

### 3.1 有限完整记录的所有因子

把每条整数 current 按奇偶求和，源分区函数和真空分区函数中的共同 \(\prod_e\cosh\beta\) 取消，得到 HT 多项式。固定完整 \((a,b,S,\xi)\) 后：

- 所有 \(\xi\) 内的奇边给 \(\tau^M\)。
- 每条接触 \(S\) 而未列入 \(\xi\) 的边为偶；在 HT 图中权为 1。
- 奇图余下部分是 \(H\setminus S\) 上任意 even 图，给 \(\mathcal P_{H\setminus S}\)。
- 原物理源归一化给 \(w_R(a)w_R(b)/V_{\beta,H}\)，全 even 归一化给 \(1/\mathcal P_H\)。

相乘即 NKA5。没有遗漏 crossing 的 \(\tau\) 因子，也没有误给它一个额外 \(\cosh\) 因子。这与直接核读的 NL / NT-stability 完全相符，属于旧有限结构。

同一兼容记录在两个正参数下都有正质量，逐项相除给

\[
\frac{Q_{R,u,H}(\omega)}{Q_{R,H}(\omega)}
=\frac{V_{R,H}}{V_{R,u,H}}e^{-uM}
\frac{d_{\beta(u),H}(S)}{d_{\beta_c,H}(S)}.
\]

这是 NKA6 的第一个式子，倒数也正好含 \(\kappa_{H,u}\)，方向正确。重复 marks、空 exterior 和 singleton 不改变计数。

### 3.2 局部 spin 公式与非退化

固定非空有限 \(S\)，把全部接触 \(S\) 的边 \(\mathcal I(S)\) 置零。使用归一化 spin partition 后，\(S\) 内每个孤立 spin 的和为 1，故删耦合后的 spin partition 就是 \(H\setminus S\) 的归一化 partition。另一方面，删前后 \(\prod\cosh\beta\) 的比为 \((\cosh\beta)^{-m_S}\)。所以

\[
E_{\mu_{\beta,H}}e^{-\beta\sum_{e\in\mathcal I(S)}\sigma_e}
=(\cosh\beta)^{-m_S}
\frac{\mathcal P_{H\setminus S}}{\mathcal P_H}.
\]

这是正文的 NKA7 前有限式。指数只含有限条边、为有界局部函数；固定 \(S,\beta\) 后自由耗尽可直接通过。下界计算为

\[
(\cosh\beta)^{m_S}e^{-\beta m_S}
=\left(\frac{1+e^{-2\beta}}2\right)^{m_S}
=(1+\tanh\beta)^{-m_S}>0.
\]

有限 even 图嵌入给 \(\mathcal P_{H\setminus S}\le\mathcal P_H\)，故上界 1 也通过。这定义了实际自由态的一个有限局部期望；没有使用无限分区函数商。

## 4. NKA8–9：全局无限记录通过与精确换法

旧 NT-stability 只对有限扰动边集给均匀密度界，不能在全局变温时把无限乘积当作正数使用。NKA8 另给 tightness，解决的是这一不同接口。

固定 \(R\) 和有限 \(u>0\)，sharpness 给 \(G_u\in\ell^1\)。Young 不等式给 \(F_{R,u}=G_u*w_R\in\ell^2\)。在包含原点的有限自由盒中，GKS 和同一限制源给 \(F_{R,u,H}(x)\le F_{R,u}(x)\)，而重复原点 mark 项保证 \(V_{R,u,H}\ge1\)。由 augmented 单点公式、\(S\subseteq C\) 与 union bound，

\[
Q_{R,u,H}(S\not\subset D)
\le\sum_{x\notin D}F_{R,u}(x)^2\longrightarrow0.
\]

固定有限 \(D\)，所有 marks 均在 \(S\subset D\)，可能的 \((a,b,S,\xi)\) 只有有限种。这确是整个 finite-record 空间上的紧性，而不只是组件直径、一个有条件 endpoint 或一组有限边的弱收敛。

对每个固定记录，局部 \(d_{\beta,H}(S)\) 已收敛，且 source variance 按固定 summable \(w_R\) 与 \(0\le G\le1\) 收敛到 \(V_{R,u}\)。因此 NKA5 概率逐项收敛。紧性排除质量逃到无限记录；可数空间上“逐项收敛且总质量为 1”给 TV 收敛。局部 actual-current 构造与完整组件紧性共同识别其为题定辅助自由态的 native pushforward。

临界一侧完整记录 TV 是旧 NSR §6 的明确前提，本票没有从 subcritical square-summability 偷渡临界 square-summability。两侧得到的是同一可数兼容有限记录集，\(w_R>0,\tau_u>0,d_\beta(S)>0\) 保证共同严格正支撑。故逐记录 NKA6 的极限就是 NKA9，并且每个方向的密度都在其 own law 下积分为 1。

这不要求完整 infinite spin/current laws 跨温度绝对连续，也不产生对 \(S,R,u\) 一致有界的 native density。\(u=\infty\) 的零耦合端点未被用于 RN；\(u=0\) 可由同 law 恒等约定，单点也不影响后面的积分。

## 5. NKA10–11：even 余因子与计数界

对 surviving edge \(e=xy\)，精确占据为 \(\tau[G_H(x,y)-\tau]/(1-\tau^2)\)。同参数 GKS 域比较给每条 surviving edge 占据差非负，删掉的边在余图的占据为零。因此

\[
\partial_v\log d_{\beta(v),H}(S)
=E_{H,v}^{\rm ev}|\eta|-E_{H\setminus S,v}^{\rm ev}|\eta|\ge0,
\]

从而 \(\kappa_u\le1\)。符号若颠倒会使 NKA12 错误，本稿没有这个问题。

对每条被删除边分别选一个固定单位四边形，先取足够大的盒包含全部这些四边形。环上该边占据恰为 \(\tau_v^4/(1+\tau_v^4)\)，GKS 比较到大图后仍是下界。相加得到至少 \(m_S\) 倍该数，积分用

\[
\int_0^u\frac{\tau_c^4e^{-4v}}{1+\tau_c^4e^{-4v}}\,dv
=\frac14\log\frac{1+\tau_c^4}{1+\tau_c^4e^{-4u}}
=\gamma(u).
\]

于是 \(\kappa_u(S)\le e^{-m_S\gamma(u)}\)。这里四边形重叠无妨：加的是不同边的一点期望，不是相乘回路概率。它是旧 NT10 单边差的积分推论，不偷换旧 LC 的 averaged remainder 为逐组件下界。

任意有限非空 \(S\) 在一个坐标方向的内部边数不超过该方向各非空直线的 \(|S\cap\text{line}|-1\) 之和，故至多 \(N-1\)，三个方向给 \(|E(S)|\le3N-3\)。\(M\le|E(S)|\)，且 \(m_S=6N-|E(S)|\ge3N\)。所以

\[
e^{-u(3N-M)}\kappa_u(S)
\le e^{-3u-3\gamma(u)N}.
\]

singleton 的精确值 \(N=1,M=0,m_S=6\) 满足此界。没有对触及有限盒边界的随机 \(S\) 强行选全环；证明先固定 \(S\) 再自由耗尽。

## 6. NKA12：原核、原随机分母的精确积分

对每个 \(N\ge1\)，\(9\int_0^\infty u e^{-3uN}du=N^{-2}\)。先把它代入 \(D_R\)，再在每个有限 \(u>0\) 用 NKA9：

\[
\begin{aligned}
E_{Q_R}[\mathbf1_{\mathcal A_R}D_R]
&=\frac{9R^3}{\lambda_R}
\int_0^\infty u\,E_{Q_R}[\mathbf1_{\mathcal A_R}\mathcal K_R e^{-3uN}]\,du\\
&=\frac{9R^3}{\lambda_RV_R}
\int_0^\infty u V_{R,u}\,
E_{Q_{R,u}}[\mathbf1_{\mathcal A_R}\mathcal K_R
e^{-u(3N-M)}\kappa_u]\,du.
\end{aligned}
\]

这重建了完整 NKA12，包括前因子 9、\(V_{R,u}/V_R\)、逆密度中的 \(e^{uM}\) 和 \(\kappa_u\)。指数并不是源 law 自身重新定义出来的，而是原 \(N^{-2}\) Laplace 权与真实密度相乘的结果。

每个有限盒固定记录概率关于 \(u\) 可测，实际概率是这些函数逐点极限；记录集可数，所以积分核可测。所有项非负，Tonelli 无需尚未证明的一致矩。固定 \(R\) 左侧由 \(R^3/\lambda_R\) 有界，因此右侧整个非负积分亦有限。把核单独换为 \(N\) 时恰好重现原 onsite 项，故不存在遗漏对角或有序重数的错误。

积分中的 \(\mathcal A_R,\mathcal K_R,\lambda_R,\ell_R,w_R\) 全部仍用临界定义。特别是 \(\mathcal K_R\) 内的 \(G_c\) 不能被辅助 \(G_u\) 替换。没有 counting-pair 的跨法交换，没有插入概率未支付的 conditioning，也没有平均质量分母。

## 7. NKA13–16：实尺度确定性估计与已付尾项

### 7.1 窗宽所需的旧估计推论

NMT 的 shell 下界使用有限临界判据 \(\phi_{\beta_c}(Q_n)\ge1\)，且 crossing edges 的内端点只在 \(|x|_\infty=n\)。每点至多 6 条边，有限自由相关由无限自由相关控制，故

\[
1\le6\tau_c\sum_{|x|_\infty=n}G_c(x).
\]

这直接涉及自由态，不依赖把 Proposition 2.2 的 plus-state 结论当作 free/plus 相等。对整数 \(n\le R\) 的不交壳，\(w_R\ge e^{-3/2}\)，得所有充分大实 \(R\) 上 \(\lambda_R\ge cR\)。

Gaussian completion 的平移和 \(\sum_xe^{-|x-z/2|^2/R^2}\) 对任意 \(z/2\) 一致为 \(R^3\) 阶，可按平移单位格盒的上、下积分比较验证。故 \(V_R\asymp R^3\lambda_{\sqrt2R}\)；与旧 \(V_R\le CR^3\lambda_R\) 合并给 \(\lambda_{\sqrt2R}\le C\lambda_R\)。

在 \(|z|\le r\) 内，IR 的平方经三维壳求和为 \(O(1+r)\)；在外部只对一个 \(G_c\) 因子用 \(C/(1+r)\)，另一个保持 Gaussian 求和。于是

\[
\mathcal B_R\le C(1+r)+C\lambda_{\sqrt2R}/(1+r).
\]

取 \(r=\sqrt{\lambda_R}\ge1\)，得 NKA13 的 \(\mathcal B_R\le C\sqrt{\lambda_R}\)、\(\ell_R\ge c\sqrt R\)。此界没有确定纯幂指数，也不把 \(\lambda_R/\mathcal B_R^2\) 控制成上有界量。

### 7.2 尾恒等式与幂次

在原事件上，\(N\ge\sum_Sw_R>b_0\ell_R=n_R\)。NKA14 定义 \(u_R^{(a)}=(a+4)\log R/(3n_R)\)，故对每个固定 \(a>0\)，它为正且趋零。

直接计算

\[
9\int_v^\infty u e^{-3uN}du
=N^{-2}(1+3vN)e^{-3vN}.
\]

用与 NKA12 同样的完整 RN 返回原 law 得 NKA15；此恒等式保持随机 \(N\)，不使用 NKA10 的松弛。

\((1+x)e^{-x}\) 在非负轴递减。在 \(v=u_R^{(a)}\) 处，\(3vN>(a+4)\log R\)，所以原归一化尾贡献至多

\[
\frac{R^3}{\lambda_R}[1+(a+4)\log R]R^{-(a+4)}
\le C_aR^{-a}.
\]

最后只需 \(\lambda_R\ge1\) 与 \((1+\log R)/R\le C\)；前面的 \(\lambda_R\ge cR\) 是用于保证窗确实缩小而非尾幂次必需。常数可依赖 \(a\)、固定模型与旧事件常数，不能依赖 \(R\)。这正是一段非负积分的支付，不是全均值改善、概率法近似或回路效应的新振幅下界。

## 8. NKA17–19：现有总费用与真正剩余量

### 8.1 source-uniform 占据界的合法使用

在每个辅助实际 law 中，\(x\ne y\) 使用旧 augmented 两访问上界；\(x=y\) 使用旧 augmented 单点等式后再以 \(S\subseteq C\) 上界 native 事件。设置 \(h_u(0)=1\) 合法统一了书写，但没有声称 native 自身的单点等式。

用 NKA11、\(N>n_R\)，再去掉其余事件指标，只保留 \(x,y\in Q_{M_0R}\)，恰得 NKA17 的非负确定性 \(\mathscr C_R(u)\)。其中 source variance \(V_{R,u}\) 与外面的同一因子相消，临界核仍为 \(G_c\)。

若仅用 \(F_{R,u}\le F_R\le\lambda_R\) 和 \(G_u\le G_c\)，则 \(h_u\le2G_c\)（在 0 处也成立）。核心盒的 \(x\) 数量为 \(O(R^3)\)；距离 \(<R\) 的平方核和由 Gaussian bubble 乘固定常数控制。因此

\[
\mathscr C_R(u)\le C R^3\lambda_R^2\mathcal B_R.
\]

\(\gamma(u)\ge c\min(u,1)\)：在 \([0,1]\) 其正导数有固定下界，之后用 \(\gamma(1)>0\)。把积分分在 1 两侧，\(n_R\ge1\) 后有

\[
\int_0^\infty u e^{-3u-3\gamma(u)n_R}du\le Cn_R^{-2}.
\]

结合 \(V_R\asymp R^3\lambda_R\)、\(n_R=b_0\lambda_R/\mathcal B_R\)，NKA17 化为 \(CR^3\mathcal B_R^3/\lambda_R^2\)，即旧 \(CK_R\)。正文准确将其归还旧 NSR 费用。直接核读的 NSM23 无条件界 \(E D_R\le C\mathcal H_R\) 仍有效；本票不把 NKA18 计作超越 NSM 的新一阶收益。

### 8.2 近窗等价门槛

NKA12 的积分严格分成 \(0<u<u_R^{(a)}\) 与 \(u\ge u_R^{(a)}\)。边界单点不影响积分，后者由 NKA16 为 \(O_a(R^{-a})\)。又

\[
\frac{9R^3}{\lambda_RV_R}\asymp\lambda_R^{-2},
\]

所以 NKA19 是准确的等价剩余门槛：\(\sup_R\mathscr J_R^{\rm near}/\lambda_R^2<\infty\) 与原 NKA3 等价。若更换了充分大实 \(R\) 的起点，中间有界 \(R\) 区间仍由 \(D_R\le R^3/\lambda_R\) 控制，不影响这个等价。

需要控制的是同一实际 \(Q_{R,u}\) 下 \(\mathbf1_{\mathcal A_R}\)、完整临界核、\(M,N\) 与局部 \(\kappa_u(S)\) 的联合平均。只有一个重写后的积分，没有隐藏地支付其中的相关性。取 \(F_{R,u}\le\chi_u\) 或保留临界/亚临界交叉核只是可能的后继工具；本票没有验证新的近窗统一估计。

## 9. 全部边界、来源地位与最终票

| 项目 | 最终核定 |
|---|---|
| NKA1–4 | 原临界自由态、全正源、ordered marks、重复根、原事件、原核和参数范围明确。 |
| NKA5–7 | 旧有限因子与密度准确；有限局部 spin 因子的无限定义和两侧界成立。 |
| NKA8–9 | 固定 \(R,u>0\) 的亚临界完整记录紧性、TV、actual-law 识别和双向密度成立。临界 TV 仍是明确旧输入。 |
| NKA10–11 | 旧单边差的正确积分方向，逐边单位环比较与有限集合边数界成立。 |
| NKA12 | 精确同事件、同核、同随机分母热积分；measurability、Tonelli、有限性与 onsite 单独核过。 |
| NKA13–16 | 旧二点输入的短推论及真正趋零温度窗；精确尾恒等式与 \(O_a(R^{-a})\) 成立。 |
| NKA17–18 | 合法 upper bound，但仅恢复旧总费用；无新总一阶收益。 |
| NKA19 | 近窗联合平均与原 NKA3 的等价剩余门槛成立，该门槛未支付。 |
| 未编号步骤及范围账 | 全文通过；旧来源与新节点、主稿身份与 canonical 状态、自己读与作者读、部分读与全文读分开。 |

所有无限步骤先固定实 \(R\) 与有限 \(u>0\)，真实自由外盒耗尽并识别完整记录，再在可数非负核上积分，最后才考虑全部实 \(R\to\infty\)。没有要求尚未证明的联合 uniform exhaustion，没有假设 parity FKG、组件跨温度随机序、全无限态绝对连续、均匀密度界、纯幂两点定律、质量与核独立或任意 source-pair 迁移。

**本票最终核定为通过，新增完整非作者票 1 张；不增加旧源审票，不代写作者接收。** 新增支付止于全局完整记录变换、明确的热积分和窗外贡献；近窗平均、NE7 一阶常数、原正归一化第四振幅继续 OPEN。即使将来 NE7 支付，原 input/problem.md 要求的固定纯幂、全部实 mesh 的统一极限、全部实 Schwartz 混合矩、唯一非高斯 tempered field、OS/cluster、分离核光滑性和全有限像 Möbius/SCT 仍须分别证明。

本票须完成实际全文自读、重新核验被冻结对象并记录本票身份后才作最终交付；这一门槛不表示尚未发生的交付或作者接收已完成。后续出版可引用本票的最终固定身份；不得把本稿最后一段当作未来接收的替代品。
