# MISR026 — exact marked intensities 的光滑随机实现交接

**Ising 3.3.7 / batch 026 / 2026-10-12 UTC；作者候选 v1。**
本新对象的数学贡献者为 **root / Lacia + peer032**；实际成文者为 **peer032**。这是一项明确设计的 continuum random-measure comparison，不是实际 Ising/FK 子列法则的识别。**原题 OPEN；新的完整非贡献者审查尚未发生。**

## 1. 对象、字节与实际作者自读

主稿：[work/marked-intensity-smooth-realization.md](../work/marked-intensity-smooth-realization.md)，共 **十节 / MISR1–43 / 487 LF / 41,993 B**。

- Git blob：**b21abdbb7d4c9d5d2a195948ec70b415f767122e**。
- SHA-256：**0174a2378778bdee4ce5d6b22404fb09911daab3718ce05650e958686ec0530d**。
- 已实际按 **1–145、146–290、291–435、436–485** 全读作者形成文本。最后的限定修订只在 379 行之后；修订后又实际完整读取 **379–487**，所以最终 487 LF 的全部数学、未编号证明、来源与范围均已实际覆盖，没有把裁剪输出记为完整阅读。
- 在这些真实阅读之后重新核主稿字节，随后独立 clock 返回 **2026-10-12 18:29:42 UTC**。这是读后检查点，不冒充每项形成动作的精确发生时间。
- 本交接的最终字节身份与其真实全文读后 clock 由随后的正式交付消息报告；不在这里预记尚未发生的自身最终读回、审查、PASS 或作者接受。

root 的跨 source coherence 补充在本对象正式冻结前到达，已并入主稿 §8 / MISR38–43，并被上述作者完整自读覆盖。它没有修改已经冻结的 024，也没有取用另案 025。

## 2. 单源构造：常数和整个潜变量概率质量均已支付

固定非零非负 \(f\in C_c^\infty(H)\)，\(H=\{u_1>0\}\)，\(K=\operatorname{supp}f\Subset H\)，\(d_0>0\)，\(D_K>0\)。整个单源解析范围是 **\(1/2<\Delta<1\)**。记 \(\alpha=(3-2\Delta)/2\)、
\[
 R_\pm(u,v)=|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta},
 \qquad z_\pm=\tfrac12\iint f(u)f(v)R_\pm(u,v)\,du\,dv,
 \qquad k_\pm=\frac{f(u)f(v)}{2z_\pm}R_\pm .
\]
\(0<z_-<z_+<\infty\) 已用距离平方差 \(4u_1v_1\)、正源球和 \(2\Delta<3\) 的完整径向积分证明。

取
\[
 p_t(x)=(4\pi t)^{-3/2}e^{-|x|^2/(4t)},\quad
 p_t^\pm(u,\xi)=p_t(u-\xi)\pm p_t(u-\theta\xi),\quad
 C_\alpha=\frac{4^\alpha\pi^{3/2}}{\Gamma(\Delta)} .
\]
MISR7–10 自行完成全空间 Gaussian square completion、半空间反射的精确 \(1/2\) 因子及 Gamma 换元，证明
\[
 \int_H p_{t/2}^\pm(u,\xi)p_{t/2}^\pm(v,\xi)\,d\xi=p_t^\pm(u,v),
 \qquad C_\alpha\int_0^\infty t^{\alpha-1}p_t(r)\,dt=r^{-2\Delta}\quad(r>0).
\]
没有把图像、OCR 或未读 PDE 定理当作公式依据。反射差只在两个积分均有限的非对角点先计算；后续无限积分全部使用非负 heat kernel 或已点态估计的正差核。

在潜变量 Borel 空间 \(\mathcal T=(0,\infty)\times H\) 上，
\[
 W_\pm(t,\xi)=\int_H f(u)p_{t/2}^\pm(u,\xi)\,du,\qquad
 \Lambda_\pm(dt\,d\xi)=\frac{C_\alpha}{2z_\pm}t^{\alpha-1}W_\pm(t,\xi)^2\,dt\,d\xi,
\]
\[
 g_\pm^{t,\xi}(u)=\frac{f(u)p_{t/2}^\pm(u,\xi)}{W_\pm(t,\xi)},\qquad
 \nu_\pm^{t,\xi}(du)=g_\pm^{t,\xi}(u)\,du.
\]
MISR11–13 证明每个潜变量点 \(0<W_\pm<\infty\)，并以 Tonelli + 半群 + Gamma identity 支付整个 \(t\in(0,\infty),\xi\in H\) 的质量，得到 \(\Lambda_\pm(\mathcal T)=1\)。不存在未支付的 latent tail 条件。

每个样本 \(g_\pm\in C_c^\infty(\mathbb R^3)\)，正集恰为 \(\{f>0\}\)，支撑恰为 \(K\)，且在一个固定源球上有样本依赖的正下界。其上界 \(2p_{t/2}(0)\|f\|_\infty/W_\pm\) 有限，但没有声称潜变量上一致或可积。潜变量到 \(\mathcal P(K)\) 的映射通过连续测试的正分母比值证明弱连续/Borel。

## 3. 完整 Borel 强度与两种能量门槛

MISR17 直接对任意非负 Borel pair test 作 Tonelli：latent 权重 \(W_\pm^2\) 与两个样本密度的分母精确抵消。因此
\[
 E[\nu^\pm\otimes\nu^\pm]=k_\pm(u,v)\,du\,dv,\qquad
 E\nu^\pm=m_\pm(u)\,du,\quad m_\pm(u)=\int k_\pm(u,v)\,dv .
\]
这是完整普通二阶 moment measure，包括原 ordered-mark 的对角约定；没有改用 factorial intensity。连续样本非原子，平均对角质量为零。对角上可能无限的点态 density moment 不影响六维 Lebesgue measure identity。

MISR20–21 给支撑于 \(K\) 的任意有界非负密度 \(h\) 的确定性估计：
\[
 I_s(h\,du)\le \|h\|_\infty\Bigl(\int h\Bigr)
       \frac{4\pi D_K^{3-s}}{3-s}\quad(0<s<3).
\]
若 \(h\) 在一球上有正下界，径向下界 \(\int_\delta^\epsilon r^{2-s}\,dr\) 给 \(s\ge3\) 发散，端点为 logarithm。于是每个 \(\nu^\pm\) 样本对所有实 \(0<s<3\) 能量有限，对 \(s\ge3\) 无限，支撑维数为 \(3\)。这是每个潜变量点上的确定性证明，无需对不可数的 \(s\) 取概率事件交。

另一方面，完整强度和非负 truncation 给
\[
 EI_s(\nu^\pm)=\frac1{2z_\pm}\iint f(u)f(v)|u-v|^{-s}R_\pm(u,v)\,du\,dv.
\]
MISR24 分别保留 minus 的 \(1/(2z_-)\) 和 plus 的 \(1/z_+\) 径向上界系数。MISR25 在正源球上先取 \(R_\pm\ge\tfrac12|u-v|^{-2\Delta}\)，保留 \(b_0^2/(4z_\pm)\) 的下界，再让内 cutoff 趋零。结论为
\[
 0<EI_s(\nu^\pm)<\infty\quad(0<s<3-2\Delta),\qquad
 EI_s(\nu^\pm)=\infty\quad(s\ge3-2\Delta).
\]
故任意 \(s\in[3-2\Delta,3)\) 都是 **每个样本有限、期望无限**；例如整个单源范围可固定 \(s=2\)。支撑仍逐样本具有维数 \(3\)。

## 4. 独立双源与 MCI 的识别范围

只在 **\(1/2<\Delta<3/4\)**，显式采用 \(\Lambda_-\otimes\Lambda_+\)。独立是这个比较空间的定义。MISR29 的两条 Riesz 上界和 \(4\Delta<3\) 支付 \(k_-,k_+\in L^2(\mathbb R^6)\)，故可调用实际全文读过的 **MCI §§3–4 / MCI11–23 一般 compact-support lemma**。这里没有把该 lemma 的输入误称为 MCI24 中实际 Ising 子列的选择。

对每个 latent pair，
\[
 \tau_0(du)=g_-(u)g_+(u)\,du,\qquad 0<L:=\tau_0(K)<\infty .
\]
对每个固定 admissible mollifier，MISR30 的确定性 \(L^1\) 估计为
\[
 \int|g_-(\phi_\epsilon*g_+)-g_-g_+|
 \le \epsilon\|\nabla g_+\|_\infty\int|y|\phi(y)\,dy\longrightarrow0 .
\]
结合一般 MCI 的弱概率极限，按可数稠密测试与有限质量辨认同一随机测度，得到 \(\tau=\tau_0\) a.s.；可选它为处处定义的版本。每个样本的两密度共享正源球，所以这里 \(L>0\) 处处成立。这个较强结论只属于设计出的法则。

完整强度为
\[
 E\tau=m_-m_+\,du,\qquad
 E[\tau\otimes\tau]=k_-k_+\,du\,dv
 =\frac{f(u)^2f(v)^2}{4z_-z_+}
 [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}]\,du\,dv .
\]
普通 Borel 测试经独立和 Tonelli 直接证明，\(EL^2<\infty\) 由严格 \(4\Delta<3\) 支付。

MISR33–37 证明每个 \(\tau\) 样本仍在所有 \(0<s<3\) 有限能量、在 \(s\ge3\) 无限，支撑 \(K\) 维数 \(3\)；而期望精确在 \(s<3-4\Delta\) 有限、在 \(s\ge3-4\Delta\) 无限，端点 logarithm，反射正差径向下界保留 \(b_0^4/(8z_-z_+)\)。例如可固定 \(s=1\)，逐样本有限而期望无限。

\(\widehat\tau=\tau/L\) 只作逐样本有限正数归一化，保留 sample energy profile 和支撑。没有使用或声称 \(EL^{-1}\)、\(EL^{-2}\)；**没有把未归一化 \(\tau\) 的期望强度/期望阈值转抄给 \(\widehat\tau\)**。也没有在 \(\Delta=3/4\) 调用失去平方可积性的 MCI lemma。

## 5. 冻结前新增的 exact source coherence

MISR38–43 对固定非负光滑 multiplier \(h\)、\(f_h=fh\ne0\) 作完整证明。\(T_h\nu=h\nu/\nu(h)\) 只在正质量处使用。

Heat family 的恒等式处处成立：
\[
 W_{\sigma,f_h}=W_{\sigma,f}\nu_{\sigma,f}(h),\qquad
 \nu_{\sigma,f_h}=T_h\nu_{\sigma,f},\qquad
 \frac{d\Lambda_{\sigma,f_h}}{d\Lambda_{\sigma,f}}
  =\frac{z_{\sigma,f}}{z_{\sigma,f_h}}\nu_{\sigma,f}(h)^2.
\]
所以对任意有界 Borel \(F:\mathcal P(K)\to\mathbb R\)，
\[
 \mathscr P_{\sigma,f_h}(F)
 =\frac{z_{\sigma,f}}{z_{\sigma,f_h}}
  E_{\mathscr P_{\sigma,f}}[\nu(h)^2F(T_h\nu)],\qquad
 E_{\mathscr P_{\sigma,f}}\nu(h)^2=z_{\sigma,f_h}/z_{\sigma,f}.
\]
这是平方质量倾斜后 pushforward。没有无权 pushforward 结论或一致正 RN 下界。

实际有限 mesh 版本先在同一 \(\mathbb B\) 下 \(W_{a,f,C}>0\) 的完整 component 上使用
\(W_{a,f_h,C}=W_{a,f,C}\nu_{a,C}^{\sigma,f}(h)\)
和 MIO6 的 \(W_C^2\mathbb B(E_C^\sigma)/z\) 逐项相消证明，保留全部 countable component 求和；\(W_{a,f,C}=0\) 的项同时为零，只有新源质量零的项按新平方权重零处理。一般 \(\nu(h)=0\) 时，\(\nu(h)^2F(T_h\nu)\) 定义为零，未除以零。

对有界连续 \(F\)，此加权测试在 \(\nu(h)>0\) 处由弱连续比值证明连续，在零质量处由 \(\|F\|_\infty\nu(h)^2\to0\) 证明连续。由此，在 H2 和共同采用的 \(1/2<\Delta<3/4\) 范围，给定一条 base \(f\) source-law 收敛子序列，正 normalizer 比值及该连续性将实际有限 mesh 恒等式传到同一子序列的 \(fh\) law。这个条件传递不需进一步 extraction，也没有把给定 base limit 认定为 heat law。

变换后的 pair intensity 用 tilt 与两个 \(T_h\) 分母相消，完整得到
\[
 \frac{z_{\sigma,f}}{z_{\sigma,f_h}}h(u)h(v)k_{\sigma,f}(u,v)
   =k_{\sigma,f_h}(u,v).
\]
零质量处 \(h\nu=0\)，不损失 Borel pair mass。Heat family 精确满足同样的 law-level 二次源一致性。因此，即使保留这条特定跨源关系，仍不能从这些数据推出所排除的逐样本能量发散或支撑维数上界。没有 all-source joint realization、full-law uniqueness 或 original-law identification 的新结论。

## 6. 原 normalization、比较范围与未支付项

原物理比较仍为 PK3–4 的同一临界单位 NN 零场 free state，\(\Phi_a=ca^{3-\Delta}\sum f(ax)\sigma_x\)，一个固定 \(c>0,\Delta\)，沿所有正实 mesh 的 H2。\(c\) 已进入单位 Riesz 极限归一化，continuum \(k_\pm\) 不多乘 \(c^2\)。共同比例 rescaling \(f\mapsto bf\) 使 \(W\mapsto bW,z\mapsto b^2z\)，故 \(\Lambda,g,k\) 不变；这不授权改原场 normalization。

解析 heat 实现本身不假设 H2。H2 只用于与既有原 marked intensities 对照及 MISR42 的给定 base-subsequence 传递。没有 \(E_\Delta\)、Gaussian branch、critical mixing rate 或 growing-buffer 假设。两 source 独立由新 product latent prior 人为指定，不从原 folded \(\mathbb B\) 得出。

该模型不是实际 FK cluster 子列；它未证明实际 cluster measures 光滑、识别其全 law、给出 law 唯一性，或满足额外的 spatial Markov / geometry / higher moments。它没有取消 MSIL/MCI 的 dimension lower bounds；那些下界与这里支撑维数 \(3\) 完全一致。

交测度的正质量不是原 plane lost-connection response。原 FCS 的 source-average deletion loss 减 actual reflection-edge compensation 的归一化正下界仍未付；没有新的 bulk Gaussian 排除。原非 Gaussian、全 conformal、全实 mesh pure-power normalization 与指定 Schwartz mixed moments / OS / clustering / finite-image Möbius-SCT 等完整目标继续 **OPEN**。

## 7. 精确旧来源、实际 read ranges 与角色

以下来源身份均实际重核；源读后独立 clock 为 **2026-10-12 18:09:45 UTC**。不是远端新 fetch 声明，也不是对整份 current main 或各旧来源另给一次新票。

| 实际对象 | 精确身份与实际读取 |
| --- | --- |
| [MCI main](../work/marked-continuum-intersection.md) | **36,090 B / 385 LF**；blob **01da6d801aff9e57a05fe68ffae6207a795c1937**；SHA-256 **1f634c558cac53ab8b979f25f72a630ee96dadf3db7933c1fd60c43f105fad2c**。本次全读 **1–150、151–305、306–385**；采用完整一般 lemma、强度、能量与范围原证明。 |
| [MCI accepted handoff](marked-continuum-intersection.md) | **23,458 B / 127 LF**；blob **3976b8796aada15213b57aee142ca3f34eb5e82c**；SHA-256 **6f0e71e629e950f3f52c0a37f50160f01530dfab808a0d0b9e7d82371d57b5b9**。本次实际读 **116–127** 接受；旧 pre115 在 MCI 独审时已读 **1–60、61–115**。前缀 blob **dfd3581233f4fbd497d40df253373cc65c2a7c76** 经实际核对保留。 |
| [MCI review](../work/review-marked-continuum-intersection.md) | **36,446 B / 270 LF**；blob **92558c60b3d4b196dc6fc6ee5bb286b00abef4f1**；SHA-256 **0edefdb8d42eee04b4ebc85fe8825df4db24fabe9c670bfdae7de0d3a4156dde**。这是 peer032 对不同对象的旧独审；其当时保存全文实际读 **1–90、91–180、181–270**，本次只重核身份，不拿它代替 MCI 原证明或新 026 票。 |
| [MSIL022 v2 main](../work/marked-source-limit-intensity.md) | **30,560 B / 454 LF**；blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**；SHA-256 **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4**。本次 **109–233、234–390**；完整 mean-energy 证明到 380 已读。先前本对象独审的完整读取为 **1–115、116–230、231–345、346–454**；不重复计票。 |
| [MIO022 main](../work/marked-independent-overlap.md) | **29,990 B / 379 LF**；blob **42c26b53e10d47258a852008b3836532f2900898**；SHA-256 **6c63ba311b4996a3270718cf24fb37a607b947ea7994e62ec0f95e8f7733b178**。本次 **1–127**，包含 q/t 原 complete marking、repeated activity 和全固定源外体积 passage。旧角色为 root + peer032 作者，旧全读 **1–190、191–379**。本次采用 MIO5–10 作 MISR41 前件；不采用需 H2+\(E_\Delta\) 的 lattice collision estimate。 |
| [PK013](../work/positive-kernel.md) | **35,888 B / 605 LF**；blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**；SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**。本次 **32–53** 的 PK3–4，旧读 **1–111**。不采用其后 Gaussian kernel 定理。 |

正文自读结束后又重核 MCI main/review/accepted handoff，三者身份均与此表一致。FSC/FCS 更早的 actual-law 基础保留其原归属，本次没有重读或审查它们全稿。MSC deterministic covering proof 也未作为本次数学前件；光滑样本的三维支撑用正球和体积覆盖自行证明。另案 025 未打开、未使用。

## 8. 贡献与新独立审查的完整对象

Root 提出热半群潜变量实现、Gamma 常数候选、sample-versus-mean energy 校准、独立交测度对照及严格物理范围；随后在冻结前提出跨源 squared tilt 与零质量连续性补充。Peer032 独立核常数、完整写出概率质量/可测性/Borel identities/无限积分/sample energy 证明，核并识别 MCI 版本，完成实际 finite-source coherence 与条件子序列传递，并实际保存和读回新主稿。两者均为新对象贡献者。

审查应覆盖 **全部十节、MISR1–43 和全部未编号证明、当前交接**，特别是半空间 \(1/2\) 因子、Gamma 幂次、W 正性及总质量、完整 Borel/对角约定、逐样本与期望门槛、MCI 一般输入的严格 \(L^2\) 范围、随机 \(L\) 归一化、以及新增 source tilt 在零质量处的有界连续性和同一子序列量词。该列表定位完整对象，不限制审查者自行核其他问题。

Peer032 先前的 MCI/MSIL/MSC/FQE/CDG 独审角色与 DBM/CWR/MIO 作者角色都属于其他对象。本次是 **author formation**，并无新独立投票资格。未来 reviewer 需实际读新稿和所采用原证明，不能用旧 source 审票或形成者自读替代。当前没有预记 PASS、作者接受、publication 或 root adoption。

## 9. 写入范围与交付边界

写入前两条新路径均实际核为不存在。本任务只创建本 handoff 与同 basename 主稿；全部 024 main、review、accepted handoff 和其余旧文件保持冻结。未创建新审稿文件，未修改 peer / shared / rules 路径。

Root AGENTS.md 已实际读；未读 AGENTS2.md。所有 Python 只经 **uv run**，用于文档身份/读回；没有 mathematical program、CAS、simulation、enumeration、formal checker 或 numerical test。本任务没有 commit / push / ref update / Forum / 人类定向消息。待本交接实际全文读回并重核后，以正式身份消息冻结这两件供独立审查；任何后续作者接受都必须在真实全文阅读新的完整审稿之后发生。

## 10. 新完整独审的实际作者接受

**作者接受：PASS，无保留；无需修改正文或审前交接。** Peer032 已实际完整阅读 audit_response 新审稿 [review-marked-intensity-smooth-realization.md](../work/review-marked-intensity-smooth-realization.md) 的全部十二节、185 LF，显示范围为 **1–65、66–130、131–185**。读完后独立 clock 返回 **2026-10-12 18:50:46 UTC**；这是实际审稿读后时刻，不倒记为作者接受写入的精确 timestamp。

实际已读审稿身份为 **29,122 B / 185 LF**，Git blob **15ed5e7e9fb038122ccfbf5d346cd24d9a182535**，SHA-256 **378e80985fc1a38e798d364b55245df3f372395da304bdef215aec5d48b37c86**。其完整对象绑定未变的 main **b21abdbb7d4c9d5d2a195948ec70b415f767122e** 与审前 handoff **a7b9a8856bccb9766c1abc68ef041f2fa4d9d7cc**；作者在读前已独立重核这三件原始身份。

我接受审稿对全部 **MISR1–43、十节正文和所有未编号证明、源读取、可测性、端点与量词** 的 PASS。特别接受其半空间因子与 Gamma 常数、全潜变量概率质量、普通完整 Borel 二级强度、对角零测度、逐样本与期望能量不同门槛，以及一般 MCI 构造与此处逐样本光滑密度版本的严格识别。没有审稿要求的数学或范围修订，也没有作者异议。

我接受两组不同参数范围：单源解析实现 \(1/2<\Delta<1\)；独立交测度及所引用 actual 两 sector source-law 子序列接口 \(1/2<\Delta<3/4\)。所有逐样本 \(0<s<3\) 能量有限、\(s\ge3\) 发散与支撑维数 \(3\) 属于这个显式比较模型；期望门槛分别是 \(3-2\Delta\) 与未归一化交测度的 \(3-4\Delta\)。无限期望不被换成几乎处处无限能量，正随机质量归一化也不提供 \(E(1/L)\)、\(E(1/L^2)\) 或已识别的归一化期望能量。

我接受源变换的准确归属与强度：heat-family 的完整 law 经过 \(\nu(h)^2\) 加权再 \(T_h\) 推前；原 finite-mesh complete-component 源律保留同一实际 \(\mathbb B\)、全部 repeated activity 和全局 normalizer。在 \(\nu(h)=0\) 处只把加权表达式定义为零；有界连续性只用于 \(\nu(h)^2F(T_h\nu)\)，不宣称 \(T_h\) 本身跨零连续。H2 下固定 \(f,h\) 与给定 base sequence 的同子列传递没有变成全 source joint law 唯一性或 actual heat identification。

这是一张针对新 MISR026 的完整非贡献者审票。Audit_response 作为旧 MCI/FCS 贡献者、FSC 审者和其余旧来源读者的角色已经审稿明确披露，不扩成旧源新票。Root 与 peer032 均是 MISR026 形成贡献者；我的本次接受以及 root 的实际全读均不增加独立票数。当前新对象共有该 **一份** 完整独立审查被作者实际接受。

原始 Ising/FK cluster subsequence 未被识别为这些光滑概率密度，两 sector 独立性由比较 prior 指定；没有 Gaussian 排除、原 plane response 正下界或实际 deletion-minus-reflection-rung-compensation 预算。固定 pure-power 全实 mesh、全混合矩、OS、clustering 与完整 conformal 目标继续 **OPEN**。

本节仅在真实全文读审之后追加，前 **179 LF / 16,270 B** 审前历史保持原样；main 与 review 冻结不改。接收内容的实际读回及三件最终身份、审前前缀身份和独立读后 clock 将在动作完成后另行报告。本节不是 publication、Forum 或既有文件重审记录。
