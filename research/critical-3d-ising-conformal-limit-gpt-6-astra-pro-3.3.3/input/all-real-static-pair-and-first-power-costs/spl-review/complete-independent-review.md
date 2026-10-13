# SPL-v1 完整非作者独立审查

审查者：`/root/p70_source_recovery`，Ising 3.3.3。实际作者：`/root/blc_adoption_recovery`。本报告是对已经正式冻结的 SPL-v1 全稿所作的一份整篇审查；不是来源接收报告、作者自检、若干窄审的合并，也不是对尚未交付的研究路线预投票。

## 1. 整篇结论与准确对象

**结论：PASS，限于完整主文实际陈述的带损失全实半径估计及其应用范围。** 我已完成全部 348 LF、SPL1–27、所有未编号论证、十组请求、自检、形成／来源／执行记录与必要直接旧合同的手工复核。没有发现必须修改项、阻断性来源缺口、未决证明问题或需要作者补充的证明步骤。本次计 **1 份整篇非作者审查，0 份额外来源审查票，0 项必改，0 项阻断，0 项未决补证明**。作者后续实际接受须另行进行；本报告不替作者接受。

| 固定对象 | 本人直接接收的身份 |
| --- | --- |
| `all-real-static-pair-bounds-and-logarithmic-first-power-costs.md` | 22848 B / 348 LF / CR0 / final LF；SHA256 `58ccec5efb35ef2a1be5f03d179263b670ea8b76fc9d9d8100e9000e9f7b8668`；Git blob `75f82c49e6631a16ab084631f202283ceb12099d` |
| 作者 `candidate-freeze.json` | 4548 B / 151 LF；SHA256 `4f1369317f77b815e8b29a4eaefdf0b1ae9d43e4420fed583652812658cef536`；blob `b8fef85b2bb3b33e87773c3578d18248c47c5a06`；作者冻结 UTC `2026-10-13T01:01:31.164377+00:00` |
| 直接接收 | `candidate-reception.json`：80 个不同实际文件；97 条给定身份比较，另含 source specification／receipt 的 16 个精确映射；候选恰为 12 成员加 freeze 共 13 文件；差异 0 |

97 条比较的口径不是“97 次完整主文阅读”：三个六字段 pin、候选十二成员、十五直接源、一个最初仅给 blob 的导航对象，以及本人已冻结纯准备的八成员和五十八外部绑定。每个当前对象均实际计算六字段，导航也与作者 receipt 的实际六字段相同。本人旧准备恰为九文件且未改变。最终本审稿冻结及只读复核另有直接结果，不把未来执行预写为已完成。

通过内容包含原静态对和的
\[
1\le\mathfrak L_R\le C\{\lambda_R^2/R^3+\lambda_R^{3/2}/R^2\}
\le C\lambda_R^{3/2}/R^2\le CR,
\]
以及对每个预先固定的实数 \(b,c\ge0\)，原一阶费用
\[
E_{\overline P_R}[\xi_R X_R^b\rho_R^c]
\le C_{b,c}(1+\log\mathfrak L_R)^{2b+c}
\le C_{b,c}(1+\log R)^{2b+c}.
\]
通过不包括统一端点、固定阈值 likelihood 尾控制、正原系数／响应、非高斯振幅或完整共形标度极限。没有从上界推出这些量发散或严格为正。原始总目标仍 **OPEN**。

## 2. 非作者角色、形成先后与审查深度

我曾是 CQA 的作者，以及 WMJ、APQ、OCM 的整篇非作者审查者；早先与 positive actor 有 restoration／CQA checkpoint 的已记录接触。这些历史角色不隐去。本次不声称主题盲审；判断非作者身份的依据是我未参加 SPL 的新计算、形成或修补，未向其作者提供公式、证明步骤或预审意见。纯旧 FPM／GRM／CMU 来源准备先在 01:14:26 UTC 独立冻结，此后 01:14:48 UTC 才开始接收已冻结 SPL。没有提前读取 live SPL。

parent 给出标题、路径、身份、完整范围与来源协调，没有给本次 verdict 或新证明。SPL 作者自己已完成并实际接受 FPM；FPM 的整篇审查者是 `/root/positive_response_recovery`，不是我。FPM 主文历史性的 pending header 与后来真正的整审、实际作者接受并存，并不矛盾。我完整读取实际三件和其角色／形成／身份载体后才保留其已接收来源地位。

我的直接数学来源读域是 GRM 主文／完整审稿／真实作者接受，CMU 同三件，SSG 主文／完整审稿，FPM 同三件，共十一件、2337 LF 的本人完整覆盖。这包括本轮新读 SSG 两件、GRM／CMU 全文重读，以及按当前精确身份保留的本人先前完整读域；不是声称本轮重复了全部 2337 LF。来源表与每次实际读取载体在 `sources-reading-and-contributions.md`。

SSG 没有另行取得其 native 实际作者接受原件，旧 SCL 前驱缺失的披露保留。它们不被补成已读或新的接受票。当前所用 SSG31 有已交来的完整主文、完整非作者审稿及其正文证明；这足以判断该项合同，不另外创造超出实际数学依赖的来源否决门槛。旧 SP 的整合角色也不改称整篇作者接受；无须为 SPL 重放所有祖先档案。

## 3. 原概率、完整记录、物理核及一阶归一化：SPL3–6

主文固定临界、零场、最近邻、自由无限体积的 \(\mathbb Z^3\) 原 Ising 律，固定 \(0<\beta_c<\infty\)。\(R\ge1\) 始终为原始实半径，Gaussian 完整保留。\(a,b,x,y\) 是两个独立 ordered prior 中的物理标记；每一种碰撞仍参与求和，对称差只改变源奇偶。第一个整数流为实际 \(a\triangle b\) 源，第二个初始流是真 vacuum，正偶数计数没有丢弃。\(\xi P\) 的质量至多三，未被改成质量一。

原 nominal parity policy 的顺序预先固定、对独立 target pair 盲，运行至普通完成。\(E=A\cup V(F_\beta)\) 包含查询零边端点和根；不能写作 raw component。FPM／SP 对这种普通完成的原记录已有合同，本稿没有另设停止法或把 proper 四源实验替换进来。

CFK／SSG 核保留完整原整数支撑：在完整 raw 分量上取公平 \(q\)，并在原图同色边按 \(1-e^{-2\beta_c}\) 增广；\(\Omega\) 含原支撑，在其完整分量上再取公平第一符号，第二符号为 \(q\) 乘第一符号。主文 LF54–61 的缩写按其明确引用的 SSG2 读取，绝不是只保留新增 Bernoulli 边。\(\rho=V^{-1}\sum_CW_C^2\) 属于这个全场，不能当成 parity sigma-field 可测。

SPL5 的 \(M_w\) 按已交 FPM6 的真正加权自旋和读取；在固定 R，\(\sum_z w_z=W_R<\infty\)，故展开 \(M_w^2\) 的双和绝对有界，原分母不含糊。直接将真正的第二 prior 乘入 \(\xi\)，所得条件均值为 \(r_{ab}=\Phi_{ab}/(VG_{ab})\)。\(\pi(x,y)\) 不能在乘 \(\xi\) 后直接积分成一，剩余 sourced-current normalizer \(G_{ab}\) 也不能被重复消去。

我独立逐项核对 FPM7–8：对 target-blind 的非负 H，实际 target 求和给 \(E\xi H=ErH\)；两种 GKS 下配对给 \(\Phi\ge VG_{ab}\)、\(\Phi\ge F_aF_b\)，三配对上界给 \(\Phi\le VG_{ab}+2F_aF_b\)。所有碰撞也满足相同不等式。于是 \(\max(1,d)\le r\le1+2d\)，\(\pi d=\mu\otimes\mu\)，且 \(E d=1\)。直接平方该真实 d 得 \(E d^2=V^{-3}\sum w_aw_bF_a^2F_b^2/G_{ab}=\mathfrak L_R\)；均值一的 Cauchy 给下界一。

这些均在原联合律的未选择整核积分上成立。后文 X、\(\rho\)、Y 和确定阈值事件都 target-blind；任意 j 本身则未获这种等式，作者只对其作 \(0\le j\le\xi\) 的逐点支配。条件域没有扩大。

## 4. 所需来源及全实 Gaussian 合同：SPL7–8

SPL7 的 \(F_a\le F_0=\lambda\) 来自原 homogeneous 协方差的有限正谱测度与 Gaussian 的非负 Fourier 变换，另有 \(G\ge0\) 确保 \(F_a>0\)。Poisson 求和后 \(s^{-3}\widehat w_s(k)\) 逐项随 s 下降，积分给 \(\lambda_s\le(s/R)^3\lambda_R\)，在 k=0 给 W 的同样比较。对于 \(s\le R\) 用原位置和的非负单调性，方向正确。它们不需要 R 整数化，也不涉及随机删图协方差。

SSG31 的同原 Gaussian 卷积证明确实支付 \(V\ge c_GW\lambda\)。其 \(C_R(r)=\sum_z w_zw_{z+r}\) 通过平移 Gaussian 配对和一维积分比较，给出固定正
\(c_G=e^{-3/4}\{(\sqrt\pi-1)/(1+\sqrt{2\pi})\}^3\)，且 \(C_R(r)\ge c_GWw_R(r)\)。乘非负原 G 再求和得所需 V 下界。连同 \(W\asymp R^3\)、对角项给 \(\lambda,V\ge1\)，没有以预期标度阶取代真实分母。

外部直接来源为 Duminil-Copin–Panis，[*New lower bounds for the (near) critical Ising and φ⁴ models’ two-point functions*，arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，2025-01-10 版本。本人在先冻结纯准备中实际读到该版本模型、MMS／infrared 声明、sharp length、定理 1.3 与完整短证明；精确网页范围见来源账。作者另报读完 Ising §2，这是作者读域，我不继承成我的阅读。

这里采用的是该定理的临界三维最近邻特例：原 \(q(n)=G(ne_1)\) 的倒数由 \(\chi_{4n}+n\sum_{k\le4n}(k+2)q(k)\) 控制；固定 \(\beta_c\) 只收入常数，临界 sharp length 无限使 n 没有上端限制。MMS 下方向为 \(G(z)\ge q(|z|_1)\)，infrared 上界按 \(\ell^\infty\) 距离，均与 SPL8 一致。没有采用“若指数存在”的附条件结论，也没有声称重新证明或全文读完其谱论、MMS、sharp-length 全部祖先。

## 5. 轴向加权和、真实截断与短距离：SPL9–11

三项分组 \(k=3\ell,3\ell+1,3\ell+2\) 时，\(\ell^\infty\) 壳上 \(|z|_1\le3\ell\)，故每个 G 至少为 \(q(3\ell)\ge q(k)\)。\(\ell\ge1\) 的壳含 \(24\ell^2+2\) 点，与每组三项的 \((k+1)^2\) 权重同阶；\(\ell=0\) 的一个点单独给固定常数。不完整末组仍只使用半径 \(\lfloor m/3\rfloor\le m\) 内的壳。因此首个 SPL9 不等式包括 \(m=0,1,2\)，没有少算近点。

令 \(K_m=\lfloor\sqrt{\chi_m}\rfloor\ge1\)。infrared 给各项 \((k+2)q(k)\le C\)。若 \(K_m\ge m\)，共有至多 \(K_m+1\le2\sqrt{\chi_m}\) 项；若 \(K_m<m\)，低段用相同界，高段用
\(2(K_m+1)^{-1}\sum(k+1)^2q(k)\le C\chi_m/(K_m+1)\le C\sqrt{\chi_m}\)。floor 的方向与分母正确；没有从轴向和反推错误方向的壳上界。

把此结果代回真正的两点下界分母即得 SPL10。尚未覆盖的有限 \(1\le n<N\) 用原正路径 \(q(n)\ge(\tanh\beta_c)^n\)，以单一固定常数补齐；n=0 时 \(q(0)=\chi_0=1\)。对角不用渐近式。

SPL11 的无限 Gaussian 和按 \(\ell^\infty\) 壳分组：点数 \(O((n+1)^2)\)，G 上界 \(O((n+1)^{-1})\)，Gaussian 至多 \(e^{-n^2/(2R^2)}\)。剩余和对每个实 R≥1 均为 \(O(R^2)\)。积分比较或长度在 R 与 R+1 之间的分组只用于确定性估计，未引入 mesh 子序列或连续极限。

## 6. 完整 Gaussian 尾与静态对和：SPL12–16，及未编号早期估计

在 \(|z|_\infty\le4n\) 上，半径 4n 的 Gaussian 至少 \(e^{-3/2}\)。当 \(4n\le R\) 用位置单调性，当 \(4n>R\) 用三次 Fourier dilation；因而 \(\chi_{4n}\le C\lambda_R(1+n/R)^3\)。n=0 单独用 \(\chi_0\le\lambda_R\)。这些辅助 Gaussian 半径只比较和，不改实验半径或 prior。

将 \(n=|a-b|_1\) 代入下 MMS，再代入 SPL10 和上述 box 比较，正好得到 SPL13 的两项真实 \(1/G_{ab}\) 上界；没有把分母改成平均值或删图协方差。

SPL14 的多项式吸收也逐步成立。\(|a-b|_1/R\le\sqrt3(|a|_2+|b|_2)/R\)，乘积不等式分开两个非负因子；每个固定实 s 的 \((1+\sqrt3 t)^s e^{-t^2/4}\) 有有限上确界，因此各加权和被 \(D_sW_{\sqrt2R}\le2^{3/2}D_sW_R\) 控制。没有截去任何 Gaussian 尾，也没有声称对 s 一致。

以 s=3 和 s=5/2 使用它，且 \(n(1+n/R)^{3/2}\le R(1+n/R)^{5/2}\)，给 SPL15。非负项求和的这个有限上界同时证明该逆源和的可积性。随后四个 F 各被原 \(\lambda\) 控制，故首行是 \(C\lambda^4W^2V^{-3}(\lambda+R\sqrt\lambda)\)，不能错写为少一个 F 或少一个 V。以 \(V\ge c_GW\lambda\) 除后为 \(C\lambda W^{-1}(\lambda+R\sqrt\lambda)\)，再以 \(W\ge c_WR^3\) 给 SPL16。

两项之比是 \(\sqrt\lambda/R\)，由 SPL11 有界，且第二项至多 CR；连同均值一下界就是 SPL1。保留 \(\lambda\) 的中间式优于仅报 CR，不要求实际临界指数存在。

我也检查了 LF197 的未编号早期路径：infrared 给 \(\chi_{4n}=O((1+n)^2)\) 且 \(n\sum(k+2)q(k)=O((1+n)^2)\)，故原下界给 \(q(n)\ge c(1+n)^{-2}\)。MMS 及 Gaussian 二阶位移矩给 \(\mathfrak L_R\le C\lambda_R/R\le CR\)。新中间式与此之比受 \(\sqrt\lambda/R\) 控制；“refines up to constants”合法。任一非统一上界都没有证明该量真的发散。

## 7. 原联合律上的指数输入：SPL17–19

GRM14–15 完整主文明确先在每个固定原 R、固定阶通过有限路径见证接收完整根，再在已构造的原无限整数律中用真实 parity padding 支付整池。其 positive series 给 \(E\cosh(\eta\sqrt{pX})\le B(\eta)\)，域为 \(0\le\eta<\pi/\sqrt2\)。p 是 \(\tanh^2\beta_c\)，不是增广概率。附加物理核不改变 X 边际，因此 SPL17 使用的是正确整池合同。

\(e^u\le2\cosh u\) 是随后使用的标量界；作者没有错误假设 \(e^{\eta\sqrt x}\) 在零附近凸。该来源的 \(\theta<1\) likelihood 命题不参与这里的一阶推导。

CMU5 对真正完整 \((q,\Omega)\) 边际给 \((\overline P)_{q,\Omega}=\rho\mathcal B\) 与 \(E_{\mathcal B}\rho^k\le k!\)。于是非负级数逐项得到
\(E_{\overline P}e^{s\rho}=E_{\mathcal B}\rho e^{s\rho}\le\sum_{k\ge0}(k+1)s^k=(1-s)^{-2}\)。系数是 k+1，不是遗漏 size bias 后的 1；k=0 对应真实 \(E_{\mathcal B}\rho=1\)。这不是 hidden-current 或 record 密度公式。

对原同一个联合律的 \(Y=\sqrt{pX}+\rho\)，Cauchy 给 \(Ee^{Y/4}\le\sqrt{Ee^{\sqrt{pX}/2}Ee^{\rho/2}}\le\sqrt{8B(1/2)}=K\)。两个半参数都严格在来源收敛域内，K>1 固定。Markov 给 SPL19 的尾界。X 与 \(\rho\) 可以相关；没有把任何 \(\rho\) 因子穿过 parity 条件期望。此处也没有使用只在固定 corridor 取得的 CMU 下界。

## 8. 确定比较概率与真实一阶费用：SPL20–23

\(d\nu=d_{ab}\,d\overline P\) 是对一个积分的明确分析变换，因为 \(Ed=1\) 才是概率。它仅改变已标识的 generating-pair 权重，各条件 current／record／physical kernel 仍为原合同。作者没有授权用它替代研究的物理实验。

在原联合律上一次 Cauchy 给 \(\nu(Y>t)\le\sqrt{E d^2}\sqrt{\overline P(Y>t)}\)。真正的平方矩是 \(\mathfrak L_R\)，不是 \(E\xi^2\)。取 \(T_R=4\log(K\mathfrak L_R)\)，则 \(T_R/8=\frac12\log(K\mathfrak L_R)\)，精确消掉前因子并给 \(\nu(Y>T_R+s)\le e^{-s/8}\)。概率上界一保留，T 是确定值且至少 \(4\log K>0\)。

SPL22 的尾积分对所有固定实 r>0 都合法：\(\int_0^\infty r s^{r-1}e^{-s/8}ds=8^r\Gamma(r+1)\)。\(Y\le T+(Y-T)_+\) 加幂不等式给所述矩。对于 0<r<1 用次可加性；原 \(\overline P\) 上再积分 SPL19 给 \(K4^r\Gamma(r+1)\)。不需要整数插值，也不把阶数随 R 改变。

固定 \(b,c\ge0\)，r=2b+c>0 时逐点 \(X^b\rho^c\le p^{-b}Y^r\)。先用真实 target collapse，再用 \(r_{ab}\le1+2d\)，得到 \(p^{-b}(E_{\overline P}Y^r+2E_\nu Y^r)\)，因此 SPL23 的损失确为 \((1+\log\mathfrak L_R)^{2b+c}\)。r=0 即 b=c=0，直接回到 \(E\xi\le3\)。

由于 \(1\le\mathfrak L_R\le C\lambda_R^{3/2}/R^2\)，将 log 改写为 \(1+\log_+(\lambda_R^{3/2}/R^2)\) 时固定常数可吸收小于一的参数区。再用 \(\lambda_R\le CR^2\) 得 \(1+\log R\)。这支付 SPL2 的全部实阶量词；没有取 \(\theta\uparrow1\)，也没有假设统一 d 平方矩。

## 9. 移动阈值和整费用尾：SPL24–26

对 target-blind 的阈值事件，\(E\xi1_A\le\overline P(A)+2\nu(A)\)。在 T+s 处第一项精确为 \(K e^{-(T+s)/4}=\mathfrak L_R^{-1}e^{-s/4}\)，第二项至多 \(2e^{-s/8}\)。因此 SPL24 的常数三对应的是原有限 measure 的实际上界，并未再除一个质量。

SPL25 使用有限非负 measure 下的 layer-cake 恒等式，含边界项 \(a^r E\xi1_{Y>a}\) 和从 a 开始的完整尾积分，a=T+s。r≥1 时指数尾的各固定多项式矩有限（r=1 时积分直接为常数）；0<r<1 时 \((a+u)^{r-1}\le a^{r-1}\le(4\log K)^{r-1}\)，方向因负指数正确。两者都给 \(C_r(1+a)^r e^{-s/8}\)。r=0 由 SPL24 单独覆盖。

由 \(\mathfrak L_R\le CR\) 可以选固定 C0 使 \(U_R=C_0+4\log R\ge T_R\)。对同一事件写 \(U_R+s=T_R+(U_R-T_R+s)\)，额外偏移非负；原尾界只会减小。故用 U 替换 T 的矩／尾推导没有随机阈值偏差。

矩形 cap 外若 X 超过 \(p^{-1}(U+s)^2\)，则 \(\sqrt{pX}>U+s\)；若 \(\rho>U+s\)，也有 Y>U+s。因此其补集包含关系方向正确，费用尾被相同联合尾控制。任何原 precolor j≤ξ 的推广纯靠非负支配，不需要 j 对 target 盲或 parity 可测。此处没有构造 positive-mass selected family。

这是一组随 R 移动的真实阈值估计。它不推出固定阈值 uniform integrability，也不控制 \(\xi\) 自身的尾。在 adaptive 累积应用中仍须先核对实际余项与本文费用是否相同，不能因本稿有任意固定阶矩就免费支付随机轮数或似然积。

## 10. 原 J、限序、形成与全部保留缺口：SPL27 及结尾

FPM5／CMU19 给的是固定完整 precolor 数据、再平均整个原 CFK 核后的 \(\mathcal T_N\) 与 \(\mathcal J\)。它对原 precolor j 非负且有 \(3E\xi X\rho\) 上费用；它不包括由第一符号或 Gaussian 观测输出选择的密度。以 (b,c)=(1,1) 代入 SPL2 得三次对数，以 (2,2) 得六次对数。没有把固定 \((q,\Omega)\) 上可带符号的展开误认作逐点非负。

所有原 current、普通完成、完整物理分量的存在均经已读的旧合同接收；SPL 不重新用 cylinder convergence 推完整连通。新推导先固定 R，以非负和、正级数、非负尾积分和其后显示的有限上界应用 Tonelli，再在已构造的同一原无限律上让实 R 变化。Gaussian 辅助半径不改变源、mesh 或 observer。碰撞、对角、无限完整分量及查询零边均保留。

作者的 opening 和两个完整 checkpoint 均已读。先是 \(C\lambda_R/R\) 和 log-tail 想法，再有轴向壳／保留分母的改进；最终把 checkpoint 的 Z 改称 Y 仅是避免名称冲突。00:59:33 的 checkpoint 字面 plus 恢复及来源合计数笔误都有真实事后说明；它们在冻结前完成，已冻结正文从首次完整版本起有正确两项和。未发现被这些历史显示修正掩盖的证明替换。

全部十三候选文件、十组请求和十四行自检分组均被审查。作者自检的“未发现问题”未作为本报告的论证前提。B37 原报告只作导航，SPL 没有暗用 PMS/BSC/OSF/WE 定理；我本人的独立 OSF intake 也不被接入这份证明。作者／审查者的旧票、source body header 和后来的真实接受分开记账。

完整稿中没有需要补上而未写明的新 padding、统一两点 envelope、\(\rho\) 独立性、\(\mathrm{Var}\rho\to0\)、\(E\xi^2\) 或正 J 假设。确实未支付的目标是去掉对数损失所需的统一静态对和或更弱的原核直接估计、固定 likelihood 尾、正原响应、非高斯振幅、每个实 mesh 的唯一极限及完整共形变换律。这些是稿件明确保留的研究缺口，不能改称本稿有未决补证明，也不能从本次 PASS 推定它们已解决。

## 11. 最终处置

本次全稿可以按上述准确范围交给真实作者作实际接受。没有提出任何数学修补步骤，原候选须保持不变。本审查整包的逐式／逐请求／连续正文覆盖、来源与贡献账、自己实际执行记录及不可变 freeze 与本报告共同构成一份完整交付；任何后续新版本或更强应用都不自动继承此票。

数学全部手推。received helpers 仅作为文本／身份对象，未执行、导入、source、改编或用作本地元数据程序来源。只运行我新写并从 actual saved file 全读的有限文件／JSON／hash 程序。只写本新审稿目录；未改候选、旧包、其他 unit 或远端，未读 AGENTS2，未接触另一 live positive-response 稿。旧 backend 完全停止仍 UNKNOWN。原始非高斯共形标度极限问题仍 OPEN。
