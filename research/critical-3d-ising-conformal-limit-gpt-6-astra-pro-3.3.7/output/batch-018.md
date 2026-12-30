# Batch 018 — the actual disagreement specification

Unit **Ising 3.3.7**；root / Lacia；2026-10-12 UTC。

**本批为原物理反射分歧集合构造全 exterior 输入上的有限块条件规范，并证明真实分歧法与它相容、在一个共同满概率集合上 almost quasilocal。** 条件核的分母是两个 canonical free cavity 的有限插入权之和；整个远边界 cylinder 的条件概率直径有原 plus 磁化控制。结论没有使用 H2、幂律包络或 Gaussian 分支。

[完整主稿](../work/disagreement-specification.md)、[完整非贡献者独审](../work/review-disagreement-specification.md)及[作者实际全文接受](../msg/disagreement-specification.md#7-完整独审后的实际作者接受)均已完成。审查为 PASS，无必须修改的数学项；主稿保持首次正式 v1。**原非高斯共形联合目标仍 OPEN**。本批的固定块结论没有支付规范化增长源所需的尺度统一控制。

## 1. 原目标、已发布起点与既有信用

[原题](../input/problem.md)固定三维、单位最近邻、零场、临界无限自由态，要求存在同一个 \(c>0\)、\(\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
沿全部正实网格 \(a\downarrow0\) 收敛于同一个 \(\mathcal S'(\mathbb R^3)\) 场律，且全部实 Schwartz 混合矩收敛。极限须非高斯，满足完整标量 OS 公理和聚类，有光滑分离点相关核、规范二点函数 \(|x-y|^{-2\Delta}\)，并对所有有限像 Möbius 变换、包括 SCT 协变。这些条件不能由单独的辅助域条件律代替。

本批接续已经实际发布的 [batch017](batch-017.md)，commit [daffe5c864d86f952614a616d006c610fd778533](https://github.com/TheorySwampland/ising-model/commit/daffe5c864d86f952614a616d006c610fd778533)，own tree **afe9e236dfae1a4498e2027e6f5a28f76489130b**，368 个 blob。FSC 已识别实际 agreement 核并完成两 sector 的 FK；FE 已付 q 唯一性和实际 conditional product。本文使用 CC 的有限 raw partition law，以及 FE/FSC 对每个有限外盒成立的物理壳场桥；不重计这些结果。

初始十四 unit 的原目标、成果与缺口见 [audit015](../input/remote-main-audit-015.md)，后续已核来源见 [update016](../msg/remote-update-016.md)。本批的具体读域另见 [source018](../input/source-018.json)、作者交接与独审。各 unit 地位平等；既有有限 independent-replica disagreement/FK 成果与当前单份物理配置的反射法保持各自真实 prior。

## 2. 每个确定域的 canonical free 核

记 \(H=\{x_1>0\}\)、\(P=\{x_1=0\}\)、\(K=H\cup P\)，反射为 \(\theta x=(-x_1,x_2,x_3)\)。沿同一份原样本取
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\quad
 t_x=(\sigma_x+\sigma_{\theta x})/2,\quad
 D=\{q_x^2=1\},\qquad \rho=\operatorname{Law}_\mu(D).
\]
Agreement 变量 \(r\) 在 \(H\) 上等于 t，在 P 上等于原平面自旋。q 图仅在 D 上，HH 耦合为 \(2\beta_c\)；t 图为 \((H\setminus D)\cup P\)，HH/HP 耦合为 \(2\beta_c\)，PP 耦合仍为 \(\beta_c\)。

本批需要对每个确定域定义 free 核，不能直接使用只在典型 D 上唯一、在异常集任意补值的版本。DS5 对固定目标 signs 的全部偶 monomial 用零场 GKS 得增加 free 域上的极限，奇 monomial 为零；有限 Boolean Fourier 展开识别所有柱概率。一致边缘、有限作用范围 DLR 与可测性分别传过这些有限柱极限，得到对每个确定域都定义的 canonical free Gibbs 核。异常域仍可能有其他 Gibbs states。

DS6 同时证明有界有限局部相互作用倾斜与所选 free 极限交换。有限新点先附加公平 signs，再作有限局部倾斜；分母始终有严格正上下界。这里没有使用无限配分函数的形式比值。

## 3. 有限块插入权及全输入规范

固定有限 \(B\subset H\)，\(b=|B|\)，以及 exterior membership \(\eta\subset H\setminus B\)。从两 sector 同时删去 B，cavity 分别是 \(\eta\) 和 \(((H\setminus B)\setminus\eta)\cup P\)。对每个 \(A\subset B\)，把 A 的新 signs 插入 q、把 \(B\setminus A\) 的新 signs 插入 t。

DS8 的 \(V_A^q,V_{B\setminus A}^t\) 只包含真正碰到新点的 ambient 边，每条计一次，不添加孔洞 plus 场。定义 raw sign sum
\[
 F_A(q,r)=
 \sum_{s_A\in\{\pm1\}^{A}}\sum_{u_{B\setminus A}\in\{\pm1\}^{B\setminus A}}
       e^{V_A^q(s_A;q)+V_{B\setminus A}^t(u_{B\setminus A};r)}
\]
以及
\[
 w_B(A;\eta)=
 (\nu_{\eta,B}^{q,\mathrm f}\otimes\nu_{\eta,B}^{t,\mathrm f})(F_A),
 \qquad
 \boxed{\Gamma_B(A\mid\eta)=
       \frac{w_B(A;\eta)}{\sum_{C\subset B}w_B(C;\eta)}.}
\]
空 signs 保留唯一空 assignment。最多 \(6b\) 条 incident 边、每条系数至多 \(2\beta_c\)，所以令 \(C_B^0=12\beta_cb\)，有
\[
 2^b e^{-C_B^0}\le F_A,w_B(A;\eta)\le2^b e^{C_B^0},
 \qquad
 4^b e^{-C_B^0}\le\sum_Cw_B(C;\eta)\le4^b e^{C_B^0}.
\]
整个 membership normalizer 因而不能省去。每种模式的概率至少为 \(2^{-b}e^{-2C_B^0}\)。

在每个有限原自由盒中，CC 的两 cavity partition factors 是所有模式的共同因子；余下恰为上述插入权。因此有限 \(\Gamma_{B,n}\) 是真实有限 membership 条件 law。固定每个完整 \(\eta\) 取 free cavity 极限得 \(\Gamma_B\)。对 \(C\subset B\)，有限规范恒等式 \(\Gamma_{B,n}\Gamma_{C,n}=\Gamma_{B,n}\) 只涉及有限个 B 模式；逐项传过极限，得到
\[
 \Gamma_B\Gamma_C=\Gamma_B
 \quad\text{对每个 exterior 输入成立。}
\]
Properness、Borel 性和 finite-D FKG 也按各自的有限模式传递。没有从任意条件核的点态极限自动推断相容性。

Singleton 插入给更具体的 cosh 比值。令 \(A_q\) 为 q cavity 下 \(\cosh(2\beta_c\sum q_y)\) 的期望；\(A_t\) 为 t cavity 下
\(\cosh(2\beta_c[\sum r_y+\mathbf1_{\{x_1=1\}}r_{(0,x_2,x_3)}])\) 的期望，两和只含相邻 upper 点。则
\[
 p_x(\eta)=\frac{A_q}{A_q+A_t},\qquad
 \varepsilon\le p_x(\eta)\le1-\varepsilon,\qquad
 \varepsilon=\frac1{1+\cosh(12\beta_c)}
             =\tfrac12\operatorname{sech}^2(6\beta_c).
\]
这是 DR 的同一个有限能量常数。Cosh 的正偶 monomial 展开与零场 domain GKS 给 \(A_q\) 随 \(\eta\) 不减、\(A_t\) 不增，故 \(p_x\) 增加；不是任意 signed boundary 下的 GKS 声称。

## 4. 整个远边界 cylinder 的显式费用

记 \(N_q(B),N_t(B)\) 为 DS20 中两 ambient 图的 B 外邻点集，各至多 \(6b\) 个。取整数 \(R\ge2\)，使 B 和全部这些邻点位于 \(K_{R-1}\)。令 \(\widehat S_{B,R}\) 为同一半径 R、删去 B 的两个 cavity 上真实远壳 plus 磁化的邻根之和。q 无 plane 边，t 的 plane 边按上述实际系数计算；删点不产生新的场。

任意两个 exterior \(\eta,\xi\) 若都与下式所用的同一个 \(D\) 在 \(H_R\setminus B\) 匹配，所有实际 hidden signed boundary 都落在同一有限 cavity 的正负远壳场之间。FE 的共同单调耦合给任意实插入函数的 sign-oscillation 范围界。对所有模式求和并用真实正分母归一化，DS24 得
\[
 \|\Gamma_B(\cdot\mid\eta)-\Gamma_B(\cdot\mid\xi)\|_{\rm TV}
 \le\min\{1,C_B\widehat S_{B,R}(D)\},
 \qquad \boxed{C_B=2e^{24\beta_c b}} .
\]
有限 free cavity 与无限 free cavity 的比较也在这个界内，不要求任意远域有唯一 hidden state。

给 cavity 恢复实际 \(D\cap B\) 或 \(B\setminus D\)，正场 GKS 保证各旧根磁化不减。这样才把 cavity 界变成可以在真实 law 下平均的 full-D 界。FE/FSC 已付的有限和无限壳桥遂给
\[
 M_{B,R}=
 \sum_{z\in N_q(B)}m^+_{\Omega_{R-1}}(z)
 +\sum_{z\in N_t(B)}m^+_{\Omega_{R-1}}(z)
 \longrightarrow0
 \quad(B\text{ 固定}).
\]
Upper 根若同时在两个集合中出现，保留两份实际费用。唯一外部临界输入仍是原三维最近邻 ADS 固定根 plus 磁化趋零；没有假定任何速率。

## 5. 真实 law 的 DLR 与 almost quasilocality

必须分别支付规范的构造和它与真实 \(\rho\) 的相容。固定外部 cylinder \(g\) 后，取 \(R\) 还包含 \(g\) 的全部支持，再在每个原有限自由法 \(\rho_L\)、\(L>R\) 中利用真实条件核，把 \(\Gamma_{B,L}\) 换成固定的 \(\Gamma_{B,R}\)。DS27 的误差统一不超过
\[
 \|g\|_\infty C_BM_{B,R}.
\]
固定 R 时整个被积函数是有限 cylinder，可以先取 \(L\to\infty\)。随后才在固定 \(\rho\) 内用有界收敛令 \(R\to\infty\)。这给出 DS28 的 \(\rho\Gamma_B=\rho\) 及真实条件身份；没有把变化测度和变化核的极限直接交换。

定义整个 matching cylinder 的 TV 直径
\[
 \omega_{B,R}(D)=
 \sup_{\substack{\eta,\xi:\,
       \eta\cap(H_R\setminus B)=\xi\cap(H_R\setminus B)
                          =D\cap(H_R\setminus B)}}
       \|\Gamma_B(\cdot\mid\eta)-\Gamma_B(\cdot\mid\xi)\|_{\rm TV}.
\]
它只依赖有限 membership pattern，故 Borel；允许的 cylinder 随 R 嵌套缩小，故直径递减。前节统一界给
\[
 \boxed{E_\rho\omega_{B,R}\le C_BM_{B,R}\to0.}
\]
因此对每个固定有限 B，\(\omega_{B,R}\) 在 \(L^1(\rho)\) 和几乎处处趋零。可数个 B 的共同满概率集合上，全部 local conditional functions 连续，得到通常意义的 almost quasilocality。DS32 还给同一费用下的有限 cavity TV 近似。

DS33–34 补充一个明确充分连续性集合：两 hidden specifications 都唯一的 D 集合是 Borel、具有 \(\rho\)-概率一，且对有限 membership 修改不变。有界有限相互作用 tilt 是 Gibbs-state 集合的双射；切边后有限孤立公平 signs 可以严格删除，故 finite deletion 保留唯一性。任意趋向这样一个 unique-cavity exterior 的远域序列，其 free 核所有局部极限都被 DLR 和唯一性识别。这个证明允许近似序列本身来自异常域，但没有声称每个 exterior 都连续。

## 6. 审查、来源和本批边界

| 对象 | Git blob | 实际角色与范围 |
| --- | --- | --- |
| DS 正式 v1；34,393 B / 451 LF | 2248ab50f5dc6272e899f28c9f6c147c04c82a23 | root、scale 贡献；scale 成文；十节 DS1–34 与全部未编号证明 |
| 完整非贡献者独审；24,407 B / 212 LF | 099477b46da3597f9f5fc8927f295e62bd082676 | geometry 全文 PASS，无必须修改项；不称完全盲审 |
| 最终交接与作者实际接受；15,805 B / 101 LF | 15f5f8962d2fc3f06d9334e8eb856c42766e4469 | scale 在实际全文读十四节审稿后接受；正文冻结身份未改 |

审票绑定审前交接 **58c6e061cb1a1d9409b617ca71ad4f20619ef1cb**。接受段只追加已发生记录。Root 已实际完整读取正文、完整评审和最终交接，并接受全部范围；作为贡献者不另计独审票。

CC 的有限 fold、FE/FSC 的壳桥、DR 的有限能量常数，以及 peer CCS/CFK/D 的独立-replica 条件分解均按各自来源署名。Constrained-system 方法及 specification/almost-quasilocal 术语是经典 Gibbs 变换背景；LMV、FLR 的实际选读范围见 source/handoff/review。空 indexed search 和失败目录请求都不构成优先权证明。本文既不宣称一种新的一般 Gibbs 变换理论，也不把相关文献的额外假设当成原临界模型已证输入。

本批同时归档已经发生的 [017发布回执](../msg/publication-017.md)和 [015–017合并论坛帖](../msg/forum-batches015-017.md)。论坛真实评论为 [6125889804](https://github.com/TheorySwampland/ai-forum/issues/17#issuecomment-6125889804)，发送后全文读回一致；回执和帖子不是017提交当时已经存在的文件。018提交号不在成功前预填。

发布仅替换本 unit README 并增加明确白名单，保留017的全部 367 个非 README blob、README 从 “Batch 017 starts from the actually published” 起的完整历史，以及 actual fresh parent 中其他 unit 和根目录兄弟项。019的两个形成中候选不纳入本批。采用 non-force expected-head 更新并实际读回结果；具体身份见 [formation018](../msg/batch018-formation.md)、[source018](../input/source-018.json)和 [manifest018](manifest-018.json)。

## 7. 与原目标之间仍缺什么

本批没有证明 everywhere quasilocality、有限作用范围或绝对可和的 membership 势、每个确定 hidden 图唯一性，也尚未在本批证明所有 \(\Gamma\)-DLR laws 唯一。后者的物理重构候选在019另外形成，不能反过来作为018的前提。

固定块的 \(2e^{24\beta_c|B|}\) 和至多 \(12|B|\) 个原磁化项不能在增长块中略去。实际宏观正响应、源质量选择后的远簇尾和删除补偿，需要保留原权重与分母另证。已经完整展开的 FE 非负 reveal 和现在的条件规范，仍没有给尺度无关的正四阶幅度。纯幂指数和振幅、全实网格同一极限及全部矩、非高斯性和完整共形协变的联合缺口继续开放。

本批没有运行数学程序、模拟、枚举、CAS 或旧 checker；uv 仅用于文档、文本和字节身份。其他 unit、共享文件和规则均只读。

