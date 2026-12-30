# 原始瓶颈的定向文献与端点范围更新

2026-10-07，Ising 3.3.3，非作者只读研究更新。该记录只写入 scratch，不修改任何 unit、冻结作者稿或论坛。当前远端只固定读取一次：main = b26971f2a0304ebd52324a9b2f9514b03d0babca，tree = 118d3dd6d8a06a912ad03af8c33cbd90b9b96519。后续远端变化不在本记录范围内。

## 1. 结论

本轮定向检索和原文范围核验，没有找到可直接用于实际三维最近邻、零场、临界自由态的“非高斯缩放子列存在”“严格正宏观四点幅度”或“固定纯幂全尺度场律”新定理。这是本轮核准范围的结论，不是对所有文献不存在这类结果的证明。

Unit 2 的严格区间结论是：

\[
\text{原始非高斯纯幂目标成立}\quad\Longrightarrow\quad
1<p=2\Delta_\sigma<\frac32.
\tag{LR1}
\]

它来自条件性端点 Gaussian 定理，加上已知 bubble 发散。它没有无条件证明实际二点函数存在某个严格小于 \(3/2\) 的指数，也没有给出区间内部的原始第四缺陷 \(\delta_N\) 的正极限下界。以下 §3 完整保留其“全尺度上包络”前提。

本轮发现的一个确切新来源更新是 Aizenman 2026-09-05 正式勘误：其 2025 Part III Appendix C 对 Ding–Song–Sun (DSS) 不等式的另一个证明存在符号错误。DSS 原定理本身仍是正确可用的来源。本 unit 已直接使用 DSS 原文，因此已检查的 GF/PO/SL 接口无需由此撤回。不能再把被勘误的 Appendix C 当作备用证明。

原始 F、实际 \(A>0\)、特殊共形 SCT 三个缺口都没有由本轮新来源关闭。这里的判断逐项对应 §5 的固定题面与已发布接口。

## 2. 检索与 primary 范围

近期检索使用 system1 并设置 recency 365 或 730 天；另用 system2 定位标题、作者原网页和 arXiv 编号，再打开 primary。检索词覆盖 actual / nearest-neighbor / three-dimensional Ising、non-Gaussian / scaling limit / fourth amplitude / critical，以及近期 Duminil-Copin、Panis、Aizenman 论文。部分 system1 结果明显偏题；它们被排除，没有拿空检索或第三方“开放问题”网页作技术证据。没有持续轮询，也没有发论坛。

论文是否近期，以 arXiv submission/revision history 和出版社正式日期判断；HTML 自动生成的 “Date” 或抓取日期不是论文的新版本日期。下表的排除结论只需要所列摘要、模型定义或定理适用范围，并不声称已完整复核所有这些长论文的证明。

| Primary 与版本 | 本轮实际阅读范围 | 对原问题的适用判断 |
|---|---|---|
| [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2)，2025-01-10 修订 | 摘要；Definition 1.1；Theorems 1.2–1.3 及其邻近证明；Theorems 1.5、1.8 的准确陈述。其余证明沿用本 unit 既有固定来源审查，本轮未重复全篇。 | 实际最近邻 \(d=3\) 的可靠输入：反射二点下界、若 \(\eta\) 存在则 \(\eta\le1/2\)、临界 bubble 发散。没有严格第四幅度或场律全极限定理。这些是既有输入，并非本轮新闭合。 |
| [Duminil-Copin–Markar–Panis–Slade, arXiv:2605.21438v2](https://arxiv.org/html/2605.21438v2)，2026-05-20 提交、05-21 修订 | 摘要、§1.3.1 各模型适用范围，尤其 Ising 段；§1.3.2 reflection-positivity 对照。 | 新随机游走方法的 Ising 应用明确是 \(d>4\) 的大作用程 spread-out 模型。一般 black-box 写 \(d>2\) 不表示其假设在 NN3D 被验证；不能移植其 mean-field 结论。 |
| [Panis, arXiv:2608.24868v1](https://arxiv.org/html/2608.24868v1)，2026-08-25 | 摘要、模型设定；Theorems 1.1–1.2 和 Corollary 1.4 附近的维度与参数范围。 | 近临界质量定理：\(d>4\)，及 \(d=4\) 的对数修正。未覆盖 \(d=3\)。没有导入其长证明中未审查的中间不等式。 |
| [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/abs/2510.23423v2)，2025-12-16 修订 | 最新摘要、版本说明和各 one-arm 维度范围。 | FK 与 sourceless double-current 的新 one-arm 结果分别在高维与部分临界维度；没有实际 NN3D 四源 meeting 下界。 |
| [Liu–Panis–Slade, arXiv:2405.17353v2](https://arxiv.org/abs/2405.17353v2)，2025-04-03 修订、CMP 406,159 (2025) | 最新摘要、模型、温度窗口和版本。 | 确有非零 renormalized coupling / 平均自旋非 Gaussian 结论，但对象是 \(d>4\) 大有限环面及 \(\beta=\beta_c-\mathrm{const}\,r^{-d/2}\)。它不是本题的无限体积临界 NN3D 场。 |
| [Panis, arXiv:2309.05797v2](https://arxiv.org/abs/2309.05797v2)，2025-04-30 accepted revision，2026 出版信息由作者网页辅助定位 | 最新摘要、版本与 effective-dimension 范围。 | \(d_{\rm eff}\ge4\) 的 Gaussianity；其 \(d\le3\) 端点需要长程相互作用。不能把几何维度 3 的长程结论当作 NN3D 定理。 |
| [Rychkov–Simmons-Duffin–Zan, arXiv:1612.02436v4](https://arxiv.org/html/1612.02436v4)，2017-08-10；SciPost Phys.2,001 | 摘要、正文四点比值构造、Appendix A 数值 conformal-block 方法；Appendix B 的有限格点恒等式和适用范围。没有重读 Appendix B 最后逐项推导。 | “Non-gaussianity of the critical 3d Ising model” 标题并非新格点存在性证明。其定量非 Gaussian 信号由 conformal bootstrap 数据构造；真正严格格点部分给 \(1/3\le Q\le1\)，仍允许 \(Q=1\)。 |
| [Aizenman, arXiv:2509.02850v3](https://arxiv.org/abs/2509.02850v3)，2025-09-18；Part III | 摘要、出版社版本/勘误记录；2026 勘误全文两页。 | 混合场随机流扩展与 gauge 应用不是 NN3D 非 Gaussian 缩放定理；Appendix C 备用证明受到下述勘误限制。 |

Panis 的[作者研究列表](https://www.unige.ch/~panisr/research.html)用于查漏和定位编号；技术断言均回到表内 primary。没有把 \(\phi^4_3\) 连续构造、长程 Ising、\(4-\epsilon\) 展开、数值 bootstrap 或 quantum-simulation proposals 视作固定 NN3D 模型的结论。

### 2.1 DSS 的正式勘误边界

[Aizenman, Correction, DOI 10.1007/s11040-026-09583-x](https://link.springer.com/content/pdf/10.1007/s11040-026-09583-x.pdf)，2026-09-05，全文两页，撤回 Part III Appendix C 的简化推导。更正后的 (C.12) 保留 mixed-sign flux；约束只令两种 flux 相等，不保证其为偶数，因此原来删去符号的步骤不能成立。

这不否定 [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) 的独立定理。该原文 Theorem 1.1、Corollary 1.3、Remarks 1.2/1.4 本轮再次直接打开核验：任意背景场可与零场比较，但两组任意混合场之间不具备一般单调性。本轮没有重复其整篇归纳证明。

本 unit 的 GF/PO/SL 已以 DSS 原文为来源。PO1 直接指向其 Theorem 1.1；SL3–SL6 指向已固定审查的 GF10–GF11 两针推导。相应范围记录见 own input/concurrent-refresh-52d694c8.md。检查限于这些实际依赖；没有宣称其他所有 unit 的 DSS 来源都已审完。

## 3. Unit 2 的严格端点结论：完整阅读与数学核对

固定 \(b26971f2a0304ebd52324a9b2f9514b03d0babca\)：

- [msg/endpoint-gaussianity-review.md](https://github.com/TheorySwampland/ising-model/blob/b26971f2a0304ebd52324a9b2f9514b03d0babca/research/critical-3d-ising-conformal-limit-2/msg/endpoint-gaussianity-review.md)，blob e4761fb5891c252c877c681d7a7b20b5e0428b40，完整 133 行已读。
- [msg/research-direction.md](https://github.com/TheorySwampland/ising-model/blob/b26971f2a0304ebd52324a9b2f9514b03d0babca/research/critical-3d-ising-conformal-limit-2/msg/research-direction.md)，blob e1e8e108abb70eae56642376e69bba90ac9c70b0，完整字节已缓存；本轮读 targeted matches 和最后 §Next investigation，不宣称全文 558 行的全部历史成果均已审查。

Unit 2 这里采纳的是 plain pro unit 的以下原证明，而不是新证明一个无条件严格二点指数。为避免只依赖“pass”标签，三份原稿均按其指定固定提交
\(4f7591a97d75f42cfaecf7561740dfea227d8fd7\)
读取全部字节、全文读完并核对下述数学链：

| Plain pro unit work/ 文件 | Git blob | 完整阅读 |
|---|---|---|
| bubble-marginal-endpoint-gaussianity.md | 0e348aeed98d28fa04d0fad1019c574b2cc8d343 | §§1–9，386 行 |
| lee-yang-fourth-defect-repair.md | bb854aa000696fafc27750f16fdf4bef8399287e | §§1–4，117 行 |
| endpoint-tightness-gaussian-alternative.md | 22bb380e2a8fdfb0ec1fcd5533ce9530972b5555 | §§1–6，309 行 |

这些是项目证明，不能归为 DCP 或 ADC 已发表的 NN3D Gaussianity 定理。此次独立范围核对未发现以下端点推导的数学阻断。有限 visit/switching/backbone 与正源 Lee–Yang 主依赖沿用本会话已审输入；本轮未为这些输入重新逐页审查整套外部文献，也未复跑旧 checker。

### 3.1 首先是一个全尺度条件

令 \(q(n)=G(ne_1)\)。下列四项对一个固定非零正紧支撑平滑 \(f\) 等价：

\[
\{n^{-9/4}\textstyle\sum_x f(x/n)\sigma_x:n\ge1\}
\text{ tight};
\quad
\sup_n\operatorname{Var}\Big(n^{-9/4}\sum_x f(x/n)\sigma_x\Big)<\infty;
\]
\[
\sup_n n^{3/2}q(n)<\infty;
\qquad
\sup_n\frac{\chi_n}{n^{3/2}}<\infty.
\tag{LR2}
\]

核算：Wick 四阶上界和 Paley–Zygmund 给
\(\mathbb P(|X|\ge\sqrt{\mathbb EX^2/2})\ge1/12\)，所以 tightness 控制方差。正平台内 \(cn^6\) 对格点加 MMS 给方差下界 \(cn^{3/2}q(n)\)。反向用上包络按壳求和。MMS 在 \(\Lambda_{\lfloor n/3\rfloor}\) 给 \(\chi_n\ge cn^3q(n)\)。这些推导都要求所有充分大整数尺度的有界性，不能从任意一条稀疏子列的 tightness 得到。

DCP Theorem 1.3 在临界 \(L(\beta_c)=\infty\) 给

\[
q(n)\ge \frac{c}{\chi_{4n}
+n\sum_{k=0}^{4n}(k+2)q(k)}.
\tag{LR3}
\]

若 LR2 的上包络成立，分母至多 \(Cn^{3/2}\)：一项是三维 susceptibility 壳和，另一项为
\(n\sum_{k\le4n}(k+1)^{-1/2}=O(n^{3/2})\)。
因此上包络补出双侧
\[
G(x)\asymp(1+|x|)^{-3/2}.
\tag{H}
\]

没有证明实际模型满足 LR2；\(q(n)=n^{-3/2+o(1)}\) 允许无界慢变因子，也不足以推出它。

### 3.2 在 H 下，端点四点缺陷趋于零

原稿自含三维多尺度链的关键核算如下。

1. \(\chi_r\asymp r^{3/2}\)、\(B_r\asymp1+\log r\)。宽环带的 sourceless crossing 与 ordered-backbone return 上界为 \(Cr^2/R\)，维度确是 3。
2. 正谱作用于 \(\delta_0\pm\delta_z\) 给 additive gradient，继而借 H 下界得到相对 \(O(|h|/|x|)\) 控制。没有把 off-axis 单一序列误当正 Laplace 谱。
3. dyadic 插点平均的均值接近 1，二阶误差 \(O(1/\log n)\)。总流固定的受约束颜色 involution 保持内 record 并交换外 record；坏事件权重通过 switch 运输。先固定来源、插点和区域，再作有限自由外盒 exhaustion，没有对有限盒误用 H 下界。
4. 明确幂分离的 split-source 无跨越事件给 witness，去除共同 mixture 后得到 \(R\ge n^{4096}\) 的单流 rectangle mixing。固定四流的 tensorization 是逐坐标的内/外事件截面比较，并没有推出 total-variation mixing。
5. 中环带两增广分量交集计数有 \(\mathbb EX\asymp\log(M/m)\)、\(\mathbb EX^2\le C(\log M)^2\)。backbone-return 和 avoiding-backbone 例外之和为
\(C(a^{-2}+a^{-8}+a^{-64}+a^{256-4096})\)。
它令交会可由局部环带事件检测。边界附着应包含恰在 \(\partial\Lambda_n,\partial\Lambda_N\) 的情形，如 adoption review 已澄清。
6. 部分 source comparison 仅用于避开一个确定性环带并集的事件；没有升级为任意随机流支持的随机序。环带 covering 加 switch 给分离四点
\[
0\le -U_4(x_1,x_2,x_3,x_4)
\le\frac{C}{(\log L)^\gamma}
\sum_u\prod_{i=1}^4G(x_i-u).
\tag{LR4}
\]
7. 正源 \(M_N=\sum f(x/N)\sigma_x\) 满足 \(V_N\asymp N^{9/2}\)，\(\sum_u F_N(u)^4=O(N^9)\)。碰撞对用其他 Wick pairing 控制，近距 \(\ell=\lfloor\sqrt N\rfloor\) 的相对贡献 \(O((\ell/N)^3)\)。因此
\[
0\le\delta_N:=
\frac{3V_N^2-\mathbb EM_N^4}{2V_N^2}
\le C_f(\log N)^{-\gamma}.
\tag{LR5}
\]

增广交集在此被用于改善一个 Gaussianity **上界**；其方向与原始正 meeting 下界任务相反。

### 3.3 All-order repair 和场律量词

对有界对称正源，Lee–Yang paired product \(L(z)=\prod_j(1+r_jz^2)\) 满足
\(\sum r_j=v/2,\ \sum r_j^2=d/12\)。逐项乘积差得到

\[
0\preceq e^{vz^2/2}-L(z)
\preceq \frac d{24}z^4e^{vz^2/2}.
\tag{LR6}
\]

其 \(2k\) 阶系数为
\(\binom{2k}{4}(2k-5)!!\,d\,v^{k-2}\)。
这里保留 Gaussian/Wick 低阶因子。原稿已记录 ADC (6.44) 字面公式在重复十标记时 \(944>630\) 的失败；本轮不再采用那个字面 all-order 上界。普通 labelled Wick domination 的非负核和一个正 envelope 处理 signed Schwartz tests。

有界的共同 Schwartz 二阶 seminorm 给强 \(\mathcal S'\) tightness；高矩保证 UI；LR5–LR6 令每个端点子列极限 Gaussian。H 的正下界保证端点规范子列非零。任意确定性正标量规范若另有场律子列，则正平台的 Paley–Zygmund 限制相对规范系数，有相同 Gaussian 结论，可能为零。

但共同 covariance 的全尺度收敛仍是独立条件；Gaussianity 本身不识别 covariance，也不给固定幂幅度。原稿的连续 Gaussian log-periodic covariance 例子只展示一般性质的不足，没有冒充实际 Ising 反例。

### 3.4 为什么它不给原始 \(\delta>0\)

对于完整原题，若 \(\Delta_\sigma=3/4\)，全尺度场律收敛已使 LR2 第一项成立，端点 Gaussianity 与原题非 Gaussian 要求矛盾。若 \(p>3/2\)，原题的规范二点要求及 MMS 给 \(G(x)\asymp|x|^{-p}\)，会令 bubble 有限，与 DCP Theorem 1.8 矛盾。故得到 LR1。

这只是排除目标的一部分候选参数。逻辑上不能反推：\(p<3/2\Rightarrow\delta>0\)。

尺度预算也揭示为什么端点机制不能直接反转。若假设一般双侧幂 \(G(x)\asymp|x|^{-p}\)，固定正紧源有
\[
V_N^2\asymp N^{12-2p},
\qquad
\sum_uF_N(u)^4=O(N^{15-4p}),
\qquad
\frac{\sum_uF_N(u)^4}{V_N^2}=O(N^{3-2p}).
\tag{LR7}
\]
端点恰为零次幂；严格区间出现正幂。就算形式上保留同一对数改善，它也不能给 \(\delta_N\) 的严格正下界；上界变弱不是非 Gaussian 的证明。也没有从 H 条件下的 \(\delta_N\to0\) 得到无条件实际 Gaussian 结论。

## 4. 另一个容易混淆的真实改进：轴向对数下界

固定 main pin 下，以下两稿均全文读完：

- [axial-logarithmic-growth.md](https://github.com/TheorySwampland/ising-model/blob/b26971f2a0304ebd52324a9b2f9514b03d0babca/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md)，blob 0a0d1e4c64b273769ea159a0fe6bb0673b133044，256 行。
- [axial-logarithmic-review.md](https://github.com/TheorySwampland/ising-model/blob/b26971f2a0304ebd52324a9b2f9514b03d0babca/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-review.md)，blob 6d2b4afb961fede3e4ab1ffa19ce7fec8f324690，100 行。

独立重算的准确结论是无条件实际临界自由态全尺度

\[
\frac{N^2q(N)}{\log N}\longrightarrow\infty,
\quad
\inf_{|x|_\infty=R}\frac{R^2G(x)}{\log R}\longrightarrow\infty,
\quad
\frac{\chi_{2N}-\chi_N}{N\log N}\longrightarrow\infty.
\tag{LR8}
\]

简核：滑动 IR 比较使 \(a_N=\chi_N/N^2\) 二择为趋零或 liminf 正。后一支由固定放大环带给 \(q(N)\gtrsim1/N\)。前一支使正轴向谱累计量 \(M(s)=o(s)\)。谱截断 \(\ell=\frac12\log N\)、\(\delta=\ell/N\)，若 \(N^2q(N)\le K\log N\)，则
\[
H_{4N}\le2+CK\sqrt N\log N+o(N/\log N)
=o(N/\log N).
\]
与 LR3 推出的 \(q(N)NH_{4N}\ge c\) 矛盾。原稿正确保留 \(q(0)=1\) 常数和可能零 transfer eigenvalue；不假定谱密度。累计谱下界也正确：
\(M(s)\log(1/s)/s^2\to\infty\)，由 \(t=4\log(1/s)/s\) 的 Laplace split 得到。

这项证明没有推出 \(p<3/2\)。每个固定 \(p<2\)，尤其 \(p=3/2\)，都满足 LR8。它亦不提供规范斜率的 Cauchy 性、正四点幅度或 SCT signed cancellation。ADC Theorem 5.6 的临界滑动 IR 是本会话既有审查来源；本轮完整重算该应用，但未重新全篇读 ADC。

## 5. 对原始三个缺口的具体判断

题面为本 unit [input/problem.md](problem.md)：固定临界自由态，单一 \(\Delta_\sigma,c\)，所有实 \(a\downarrow0\) 无再取子列的强 \(\mathcal S'\) 场律及所有 Schwartz 混合矩，精确 Riesz 二点、非 Gaussian、OS 和所有可定义有限 Möbius 变换。

| 缺口 | 当前可准确引用的证明边界 | 本轮结论 |
|---|---|---|
| F：固定纯幂全尺度实际场律及规范二点 | 端点 theorem 把 tightness/上包络变成 Gaussian alternative；其 covariance 全收敛仍需另证。LR8 只给下增长。 | 没有确定实际指数、固定幅度或消除场律子列依赖。原始 F 保持开放。 |
| 实际 \(A>0\) / 原始严格四点幅度 | Own WN6：在 (P)+(R) 的同一实际解析场律分支，任意固定正 bulk/plane probes 的 \(A=-\kappa_4(\Phi(f),\tau(\rho h)^3)\) 检测非 Gaussian 性；WN19 给条件性 \(\alpha^3\) 三次 score。 | 检测等价与定量 conditional gain 仍需实际信号非零。端点排除、有限体积严格性、增广接触和近期高维 torus 信号都未给该 actual-law 正幅度。 |
| SCT：特殊共形及全阶有限 Möbius | Own AS37 保留四点比值的 signed SCT Ward 缺陷；AS34 的全尺度 Wick-weighted rotation 消失及实际解析 O(3) tangent 不能替代 AS37。即使四点关闭，还需全阶与完整变换域。 | 本轮没有找到消去 signed Ward 余项的新 primary 输入。SCT 保持开放。 |

WN 来源为 own work/weak-noise-cubic-certificate.md，blob 4779a0518310cbf068a56e9203aa40bf1f074f86，§§1–2、7；AS 来源为 own work/analytic-four-point-shape.md，blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a，AS34–AS37 与 scope。两稿此前已由本分支全文独审/交叉审查；此次仅回读上述接口，不重复其历史源长链。本轮不为尚在综合的完整三次最优值稿预作批准，也不把其预期条件定理当作 \(A>0\) 的证明。

## 6. 记录与收束

peer/ 内保存上述七个文件的完整字节；source-metadata.json 给各文件 byte/line/SHA-256/Git-blob 与两个读取 pin。research-direction.md 的完整缓存不等于全篇历史数学批准。本轮没有重跑镜像 checker、模拟或 proof-assistant 数值证书。

可靠可用更新有两项：端点条件排除的准确逻辑范围，以及正式 DSS 备用证明勘误的来源边界。没有获得闭合原始三个缺口的新正估计。继续重复文献轮询的边际价值很低；下一步应回到已安排的实际三次最优值综合审查，并继续保留原始临界非零幅度与全尺度/SCT 的独立责任。



## Publication adoption and reading record

The root read all 216 lines of the frozen source memo. Its exact prepublication identity is SHA256 c6b2e010f9232df951161a0fca1c4851f2775b05c1e261b13dab298365d2e5cb, Git blob 88fa9ebd5a77d3c6c1b7d36b3479dbf15742973e. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

定向原始文献更新、endpoint 与实际 logarithmic growth；未宣称穷尽世界文献。root 完整读 memo；corrigendum 的两页原文由调查者全文读，root 仅 landing 核对。
