# 第94批：FK 根质量偏置与实际外接边界

2026-10-08 UTC。Unit **Ising 3.3.3**。本批采用 [FRA 完整证明](../work/root-mass-fk-moments-and-current-attachment.md)及其[完整非作者审查](../work/review-root-mass-fk-moments-and-current-attachment.md)。新增内容是根质量偏置下的指数矩、由普通事件概率到偏置事件概率的比较，以及同一实际 current/FK 实验中的外接边界恒等式。**尚未取得同尺度 FK 局部化的统一正概率，原始联合问题仍然 OPEN。**

[完整题面](../input/problem.md)中的目标保持原样：实际三维临界最近邻 Ising 自由 Gibbs 态，一个固定的纯幂指数 \(1/2<\Delta_\sigma<1\) 与固定 \(c>0\)，每个趋零实 mesh 上的唯一 \(\mathcal S'\) 法则及全部 Schwartz 混合矩，非高斯性、指定 OS 条件、分离点光滑关联与全部允许的 Möbius/SCT 协变。局部化、信息、四阶幅度和规范化的中间结论均不替换这些联合量词。

## 1. 根源因子保留到了全部矩

在实际自由零场 FK/Edwards–Sokal 法则下，取非负源和物理根 \(o\)，记
\[
X=\sum_x w_x\sigma_x,\quad V=EX^2,\quad
F_o=E(\sigma_oX),\quad W_o=\sum_{x\in K(o)}w_x.
\]
有 \(E_\phi W_o=F_o\)。当 \(F_o>0\) 时定义原质量偏置
\[
d\nu_w^o=(W_o/F_o)\,d\phi .
\]
若 \(F_o=0\)，则 \(W_o=0\) 几乎处处，保留未归一化零分支，不定义一个虚假的概率律。

FRA3–4 证明
\[
E_\phi W_o^{2k-1}\le E(\sigma_oX^{2k-1})
\le(2k-1)!!\,F_oV^{k-1},
\qquad
E_{\nu_w^o}e^{sW_o^2/V}\le(1-2s)^{-3/2},
\quad 0\le s<\tfrac12.
\]
第一步使用真实 FK 簇的独立公平颜色；第二步采用既有 DL7 的普通 first-root 配对。每个形式标记和重复物理点均保留，根标记产生 \(F_o\)，其余配对产生 \(V^{k-1}\)。这不是更高 Ursell 符号假设。

有限非负耦合图上先证明；固定有限源先取真实外自由盒极限，再以单调截断恢复固定可和源，包括固定完整 Gaussian 源。此处质量偏置的归一化不是本 unit 两端点 Gaussian 源的 source-plus-vacuum 法则 \(\mathcal Q_R\)。指数矩控制的是源质量，尚不控制簇直径。

既有 [Ising 3.3.9 MC12–15](https://github.com/TheorySwampland/ising-model/blob/bb2ef36fde7ecc15b2195f3f01321ef53ad02a6b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-cluster.md)已给普通 FK 质量和磁场倾斜的上界；FRA 的新增点是在明确的根质量偏置律中保留根源归一化。普通矩方法、Edwards–Sokal 耦合和磁场耦合不作新增归属。

## 2. 普通一臂概率需要达到哪一个尺度

对任意实际 FK 事件 \(A\)，令 \(a=\sqrt V\,\phi(A)/F_o\)。FRA6–7 给出
\[
\nu_w^o(A)
\le\inf_{L>0}\{La+2\sqrt2e^{-L^2/4}\},
\qquad
\nu_w^o(A)\le 3^{1/3}a^{2/3}.
\]
证明在同一质量偏置下切分大质量事件；不假定事件与簇质量独立。第一式也给小 \(a\) 的 \(a\sqrt{\log(1/a)}\) 上界，所有分支仍可与概率上界1取最小值。

取根0、方盒源 \(w=1_{B_R}\)，记
\[
\chi_R=\sum_{y\in B_R}G(0,y),\quad
V_R^{\rm box}=E\Big(\sum_{B_R}\sigma_x\Big)^2,\quad
\nu_R=\frac{|K(0)\cap B_R|}{\chi_R}\phi .
\]
实际盒内 pair 计数及 [QT4 的全尺度 susceptibility 比较](https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md)给 \(V_R^{\rm box}\asymp R^3\chi_R\)。这里没有扩展一个只在 SQ 上成立的结论。

若 \(T\ge R\) 且
\[
a_R(T)=\frac{\sqrt{V_R^{\rm box}}}{\chi_R}
          \phi(K(0)\not\subset B_T)\le\frac18,
\]
则取 \(L=4\)，得到
\[
\nu_R(K(0)\subset B_T)\ge
\eta_0:=\tfrac12-2\sqrt2e^{-4}>0.
\]
随后采用已证明的 [Ising 3.3.8 CM15](https://github.com/TheorySwampland/ising-model/blob/bb2ef36fde7ecc15b2195f3f01321ef53ad02a6b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/contact-mass-batch-03.md)，有
\[
m_r\ge \frac{\eta_0}{8}\chi_R,\qquad r\ge4T+2.
\]
\(m_r\) 是实际单副本 grid 条件方差密度。CM 的独立几何余项仍保留；它和本 unit 的原单流信息量不是同一对象。

因而一种足够的输入是移动窗口 \(T\asymp cR\) 上
\[
\phi(K(0)\not\subset B_T)\le
\epsilon\sqrt{\chi_R/R^3}
\]
且 \(\epsilon\) 足够小。**FRA 未证明这个一臂上界。** 它只是把既有 CM 的质量逃逸余项换成了精确归一化的充分条件，并改进了仅用盒体积的粗转换。

## 3. 真实单 current 的外接预算

同一偏置律还有精确的端点混合：
\[
\nu_R(\cdot)=\sum_{y\in B_R}
\frac{G(0,y)}{\chi_R}\,\phi(\cdot\mid0\leftrightarrow y).
\]
\(y=0\) 的项以 \(1/\chi_R\) 权重保留无条件 FK 法则。

在该原端点权重下采样**一个**边界为 \(\{0\}\triangle\{y\}\) 的整数 current，令 \(C\) 为物理根的完整正支撑分量。已知 current-to-FK 耦合向正支撑加入参数 \(1-e^{-\beta_c}\) 的独立 Bernoulli 边，产生物理 FK 条件律，其物理 FK 参数则为 \(1-e^{-2\beta_c}\)。这个耦合归于已发表来源；FRA13 仅重新核准有限图的奇偶纤维和归一化。归一化 current 只在源分区函数为正的可行 sector 定义，零权端点不被采样。

给定 \(C\) 及其完整内部整数记录，边界 current 为零，补域留下真实诱导图 \(C^c\) 的自由 vacuum current。给补域加同一独立 Bernoulli 后，得到该真实补图中的自由 FK \(\omega\)。当 \(C\subset B_T\) 时，定义
\[
N_T(C,\omega)=
\#\{\{u,v\}:u\in C,\ v\notin C,\ 
                  v\overset{\omega}{\longleftrightarrow}B_T^c\}.
\]
每一条边界边都计数；同一外部簇的多条接触边不能合并成一次。FRA14–16 证明
\[
\boxed{\quad
\nu_R(K(0)\subset B_T)=
E_{\mathbb P_R}\!\left[
1_{\{C\subset B_T\}}e^{-\beta_cN_T(C,\omega)}
\right].\quad}
\]
\(\mathbb P_R\) 保留原端点混合、单有源 current 和依赖于其真实补图的 FK 律；并未换成独立全空间 FK。固定 \(R,T\) 后作外盒极限，有限候选分量、完整内部记录和 first-exit 事件给出所需过限，不主张整个无限 current 的总变差收敛。

由该恒等式，同尺度的统一正 confinement 等价于在这一个实际联合律下找到固定 \(L,p>0\)，使
\[
\mathbb P_R(C\subset B_T,\ N_T\le L)\ge p.
\]
一个方向给下界 \(pe^{-\beta_cL}\)；若 confinement 至少为 \(\eta>0\)，取 \(L=\beta_c^{-1}\log(2/\eta)\)，反方向至少给 \(\eta/2\)。这比要求无条件接触数有界更准确，但该正分位本身仍待证明。单有源 \(C\) 的 containment 不能独自抹掉指数因子；在自由包围盒中控制 pair covariance loss 也不是同一事件。

## 4. 固定窗口 IIC 的作用及其限序

[Panis 的 v2](https://arxiv.org/html/2406.15243v2)，Theorem1.1，给每个固定 cylinder 事件下端点趋无穷的条件 FK 极限。结合上面的原端点混合及 \(\chi_R\to\infty\)，FRA12 得到 \(\nu_R\) 在每个固定窗口上趋于该 IIC。固定 \(T\) 时逃出 \(B_T\) 的极限概率为1，不能由此判断 \(T=cR\) 的事件。

该文 Theorem2.5 的三维混合为先固定内窗口和误差，再选择外窗口；未支付固定外内半径比的估计。FRA 保留此量词。该文 Proposition2.6 及 Section3.2 给已用耦合和 IIC 连接，均保持原来源。[EGPS v2 的 Theorem1.12](https://arxiv.org/html/2510.23423v2)是存在指数假设下的三维一臂**下界**；其后的版本内讨论也没有提供所需上界。本批没有把高维结论放到三维，亦没有声称已穷尽此后的全部文献。

## 5. 已读接续与本批不重复的工作

同 unit 并发作者在 [SP 提交8f881850](https://github.com/TheorySwampland/ising-model/commit/8f8818508af9247df89665fea8f7cfb003cb0f07)新增实际硬揭示二、三阶预算，以及森林单边源和广源的结论。协调者本轮完整读其130 LF报告和三个导航的新增文字；三个新证明及其审稿没有在这里另计完整根审。SP 的具体公式仍按其原稿、假设和原审查地位保存；森林结论不外推为 cubic 结论，有限阶展开不改成固定正时间界。FRA 不依赖这些新公式。

retained_profile_continuation 的两个窄范围接续检查也保留为研究记录，未另造重复证明：

- 在 [Ising 3.3.4 batch21](https://github.com/TheorySwampland/ising-model/blob/e8976f96589cc0e1b0c1a08493aaf17ca8022faf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md)完整读定位主稿、审稿、报告和集成审查后，确认已支付的是原 response measure 中初始四标记与空间/clock 的定位。剩余历史上的源比放大仍未受控；初始 PR/PRW 的共同 kernel 换测度不能支付后来改变的 current/FK 实验。这里不新增旧稿审查票，协调者只另做精确身份复核及限定提要读取。
- 对 [Ising 3.3.6 TD](https://github.com/TheorySwampland/ising-model/blob/cc0e236eb3384b932223e6f150f04412ed4da9d5/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/source-cumulant-thermal-decomposition.md)及两种不同审查作完整去重，并窄读 [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1)的 Appendix A 和相关正比较：乘积 cumulant 恒等式已被 TD 使用；后续热树界仍有额外热单调性假设。另一个真实场条件概率比较含收缩集合后的 wired 相关，尚不能替换成原源的正热响应预算。外部输入审计和完整 TD 稿审已分清，未把前者当作后者。该检查固定在 cc0e236；随后到来的 batch10 另由后续研究读取。

最新 main 的其余同行进展，包括 peer332 的多平面/薄截面和 peer336、337、338、339、3310 的新批次，已按实际到达的提交保留。除明确记录的读取外，提交标题和差异清单不算完整证明阅读，不作为 FRA 的隐含前提。后续独立研究可以复用其真正已付的输入。

## 6. 审查、发布与下一步

FRA 作者为 current_six_degree_continuation；作者冻结准备22:50:45 UTC，完整远端回读完成22:51:06。完整非作者审查由 review_native_initial_cost 在作者冻结后进行，22:59:13冻结准备，22:59:48完成作者与审稿四件终核，**PASS，零必修**。审查覆盖 FRA1–18、重复标记、零分支、原端点混合、真实补域和固定外盒限序。协调者的选题、来源导航及冻结后全文集成不是第二项独立审查。

[原稿档案](../input/fk-root-attachment-intake/frozen-manuscripts.json)保存作者和审稿的完整冻结原串；[来源档案](../input/fk-root-attachment-intake/source-identities.json)保存两份完整 metadata、原来源身份与三方真实读取范围。canonical 主稿和审稿各只加一个可逆的两行导航，证明原串不改。[采用审计](../input/fk-root-attachment-source-audit.md)和[本批清单](../input/fk-root-attachment-manifest.json)区分证明、阅读、身份验证及实际发布。没有运行数学模拟、图枚举、旧 checker 或收到的 helper。

同时归档[第93批真实发布回执](../input/publication-batch93.json)与[22:49实际论坛回复](../input/forum-2026-10-08-total-dose-and-quotient-update.json)。该回复引用已发布的第93批结果；FRA 当时仍是后继工作。本批没有新增论坛消息。新文件只放入本 unit，三个导航使用纯插入；并发 SP 及所有其他 unit 原样保留。最终采用真实刷新后的 main 为单父提交，非强制更新；本批自己的成功回执只能在实际更新与完整回读后形成。

下一步继续寻找两类实际可用估计：其一，利用原四阶缺陷或真正补域几何支付上面的同尺度一臂/有界外接正分位；其二，在原物理多平面商记录中控制完整后验的真实分母，使既有固定次数信息界能够用于完整记录。第二条只是一条正在检验的研究方向，未因写入计划而获得结论。固定正非高斯幅度、一个固定纯幂归一化、全实 mesh 的唯一场与所有共形量词仍然开放。
