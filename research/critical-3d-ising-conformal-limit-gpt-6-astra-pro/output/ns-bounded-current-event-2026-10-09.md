# P45：原始有界响应的断连事件表示与无额外矩假设的误差支付

Unit：**Ising 3.3.1**。日期：2026-10-09。本批接续 P44，仍沿原始 NS 实际停止与源响应成本路线。唯一 challenger 仍为固定 \(L\)、不变参考测度、原平面 fine-count KL。

本批的实质进展是：把原始实际损失权重下的有界响应 \(f=Q/(1+Q)\) 写成同一前缀图上一个规范化随机电流断连概率 \(\chi\) 的可控近似，并证明
\[
0\leq H_E(\chi)-H_E(f)
\leq b(\ell),\qquad
b(u)=u\!\left(1+\log\frac3u\right),\quad b(0)=0.
\]
这一步只需原模型已有的一阶初始质量 \(\mathbb E\xi\leq3\)，不需 IP-H 的额外 \(L^p\) 假设，不带 \(\Lambda\) 或查询次数。与此同时，本文精确保留了断连事件均值中的源分母，证明一个有限的共同核收支恒等式，并明确为什么现有终端连接预算不能直接替代这个事件均值。

**尚未得到 \(H_{E_R}(\chi)=o(1)\)。原始 O1–O5 全部开放。** P44 的同一已有保留族上的正下界，可以经 \(\chi\geq f\) 传递到这个实际事件均值；新恒等式没有给出相反方向的消失上界，没有构成原始非高斯性或共形极限的完整证明。

## 1. 原始目标与此次远端接续

原始目标仍是用固定常数 \(c>0\) 与固定指数 \(1/2<\Delta_\sigma<1\)，构造
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}
\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
的同一个临界三维最近邻 Ising 极限场，并满足原任务的所有联合量词。

| 义务 | 原始要求 | 本批后状态 |
|---|---|---|
| O1 | 固定纯幂归一化与规定区间内的指数；不以逐尺度任意归一化替代 | 开放 |
| O2 | 所有实数网格 \(a\downarrow0\) 的唯一 \(\mathcal S'\) 场极限，以及所有实 Schwartz 测试函数的混合矩极限 | 开放 |
| O3 | 原题指定的同一最终场的非高斯性 | 开放 |
| O4 | 同一最终场的完整 OS、欧氏对称与 clustering 要求 | 开放 |
| O5 | 分离点光滑 \(n\)-点层级、规定二点归一化，以及所有允许的 Möbius／特殊共形变换协变性 | 开放 |

只读起点为 main [576b8469649662aca4ea0822e9c693844db8a6de](https://github.com/TheorySwampland/ising-model/commit/576b8469649662aca4ea0822e9c693844db8a6de)，本unit的1,376个canonical文件与P44回执 [48b1c953e3d1e03557ac6400be6bbc941ee7d785](https://github.com/TheorySwampland/ising-model/commit/48b1c953e3d1e03557ac6400be6bbc941ee7d785) 完全一致。入库前再次核对实际main [3f4424e14234e47fa5fc8c49252d5959a7e515cd](https://github.com/TheorySwampland/ising-model/commit/3f4424e14234e47fa5fc8c49252d5959a7e515cd)，本unit仍无变化；相对P44回执的其他unit叶变化为104项。完整目录树以小型不可变子树读取和同SHA子树的内容地址复用核对12480个SHA／type／mode条目。树复用与后到文件元数据不增加证明正文阅读范围。出版时另取最新实际parent，以非强制expected-head更新保留所有同行变化。

其他 unit 始终只读。它们与本 unit 地位相同；元数据、报告标题、旧审稿和作者身份都不替代具体假设与证明。本批没有新采用同行定理或外部 primary paper，也不推定旧会话存在尚未发布的成果。

## 2. 保留的原始对象

完整证明见 [CE1–20 与 CE9a](../work/ns-bounded-response-current-event.md)，冻结作者来源账见 [source wrapper](../input/sources/ns-bounded-response-current-event.json)。以下所有均值仍在原始 \(P=\mu\otimes\pi\) 下取，保留四个完整 Gaussian 标记 \(U=(a,b,x,y)\) 及其权重
\[
W_U=\frac{w_aw_bw_xw_y}{V^2}.
\]

实际 NS 顺序、原始 ordinary completion \(\tau\)、适当的支持停止 \(T\)、原 CR 停止 \(\nu\leq T\)、旧 \(\Lambda,\rho\)、旧初始保留集合 \(A\)，以及原 FD 的可预测保留测试 \(E_k\) 都不改变。下文 \(H_E\) 中的 \(E\) 指这一原始可预测测试序列。越界答案的 overshoot 不被路径上截断。

在一个合法的被保留前缀上，记当前图为 \(H\)，原残余源为 \((S,S_2)\)，\(X=x\triangle y\)，移位后的第一源为 \(B=S\triangle X\)，并置
\[
s=g_H(S),\quad s'=g_H(B),\quad s_2=g_H(S_2),\quad
g=g_H(X),
\]
\[
R=\frac{s'}{G_0s},\qquad
\kappa=\frac g{G_0},\qquad
C=s'-sg,\qquad
Q=\frac C{G_0s}=R-\kappa\geq0.
\]
在被问的前缀上 \(s,s',s_2>0\)。原始实际损失权重为
\[
h_k=\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}
(L_k-L_{k+1}),\qquad
H_E(F)=\mathbb E_P\sum_k h_kF_k.
\]
共同掩码满足 \(L_0=\mathbf1_A\xi\)、\(L_k\leq\mathbf1_A\min(\xi,R_k)\)，故 \(\sum h_k\leq\mathbf1_A\xi\)。记普通完成后的协方差损失为 \(D=1-\kappa_\tau\)，\(\ell=\mathbb E_PD\leq\delta\)。

这里始终使用已回答的真实 \(h\)。只有可预测的前缀分数才能直接使用 OC11 的条件平均。对未来分数，必须先证明路径上的可预测上界，不能把补偿公式当成任意未来量的换权公式。

## 3. 精确随机电流事件及临界无限体积意义

在每个前缀上另取一个规范化的辅助双电流检验
\[
\mathbb A_k=P_H^{S\triangle X,\varnothing},
\qquad
\chi_k=\mathbb A_k(x\not\leftrightarrow y).
\]
有限图上的逐总电流、可区分拷贝配置恒等式给出
\[
Z_XZ_S=\sum_{\partial N=S\triangle X}
\omega(N)h(N)\mathbf1_{\{x\leftrightarrow y\}},
\qquad
Z_{S\triangle X}Z_\varnothing
=\sum_{\partial N=S\triangle X}\omega(N)h(N).
\]
于是
\[
\boxed{\quad
\chi=\frac C{s'}=\frac QR=1-\frac\kappa R.
\quad}
\]
所有物理根、重合标记与重复项都保留；只有边界运算作对称差约简。\(x=y\) 时连接事件按自连接处理。此恒等式不把抽样电流中的断连误认为底图的割断。

临界无限体积的事件解释由既有 [KS](../work/killed-source-critical-passage.md) 和 [SG](../work/ns-source-hit-genealogy-and-prefix-cost.md) 的固定源协议支持：固定有限路径上的有界奇偶倾斜、两份真空电流支持不贯通、有限边翻转与完整整数根数据，共同给出有限图连接事件的极限。两个目标的完整有限根分量记录位于可数空间；点概率收敛与总质量一提升为该记录空间上的 TV 收敛，因此能够传递连接事件。

这不是“局部 cylinder 收敛自动推出连接事件收敛”，也没有使用无限配分函数之比。固定源、固定路径的常数不被宣称为对所有缩放源均匀有界。

辅助检验按每个前缀、条件于真实路径独立附着在有限测度 \(h_k\,dP\) 上。其投影仍是原始实际损失测度；没有构造一对同时服务所有前缀的额外全局电流，更没有改变实际 N1 残余电流的源 \((S\triangle X,S_2)\)。

## 4. 已支付的误差：一阶初始质量足够

事件概率与原响应有精确关系
\[
f=\frac{Q}{1+Q}
=\frac{\kappa\chi}{1-(1-\kappa)\chi},
\qquad
\rho\chi\leq f\leq\chi,
\]
\[
\chi-f=\frac{\chi(1-\kappa)}{1+Q}
\leq \frac D{1+Q}.
\]
点态粗界结合原 IP-H 的确给出 \(H_E(\chi-f)\leq B_p\ell^{1-1/p}\)。CE9a 改用同一个固定的凹函数
\[
\Psi(z)=
\begin{cases}
z,&0\leq z\leq1,\\
1+\log z,&z>1.
\end{cases}
\]
由 \(L_k\leq1+Q_k\) 与 \(L\) 单调下降，
\[
\sum_k h_k(\chi_k-f_k)
\leq D\sum_{k<\nu}\frac{L_k-L_{k+1}}{\max(1,L_k)}
\leq D[\Psi(L_0)-\Psi(L_\nu)]
\leq\mathbf1_A D(1+\log\xi).
\]
第一步仍是原路径上的不等式，并未对未来的 \(D\) 误用可预测补偿。

设 \(a=\mathbb E[\mathbf1_AD]\leq\ell\)。在 \(a>0\) 时对权重 \(\mathbf1_AD/a\) 应用 Jensen：
\[
\mathbb E[\mathbf1_AD\log\xi]
\leq a\log\frac{\mathbb E[\mathbf1_AD\xi]}a
\leq a\log\frac3a.
\]
\(\xi\geq1\)、\(D\leq1\)、\(\mathbb E\xi\leq3\) 同时保证所需可积性；\(a=0\) 时误差为零。由 \(u(1+\log(3/u))\) 在 \(0<u\leq1\) 单调增加，得到本报告开头的 \(b(\ell)\) 界。

因此，对任意原有可预测保留测试 \(E\)，只要 \(\ell\to0\)，两种实际均值的差趋于零。这个结论不依赖新的 \(p\)、新的截断、查询数矩或末端似然比矩。若原 IP-H 同时成立，可以取对数界与旧 Hölder 界中的较小者。

## 5. 原始共同核的有限收支

在一个真正被问的前缀上，令 \(p_\eta,q_\eta\) 为原始与第一源移位的第一色奇偶答案核。完整联合答案中的第二颜色与整数幅度条件因子相同，积分为一。则
\[
\frac{q_\eta}{p_\eta}=\frac{R_\eta}{R},
\qquad
c_\eta=\min(p_\eta,q_\eta).
\]
记 \(v\) 为这两个答案核的 TV，\(\chi^+\) 为移位核较重的答案分支所对应的断连概率表值。该表值由前缀可预测地确定，不能与随机的实际后答案 \(\chi_{k+1}\) 混同；\(v=0\) 时固定取 \(\chi^+=\chi\)，其成本为零。

CE10–14 给出
\[
\sum_\eta c_\eta\chi_\eta
=\chi+\frac{\Delta\kappa}{R}-v\chi^+,
\qquad
\chi^+\geq\chi.
\]
在真正的停止前先对有限时域求和，再用 \(L\chi\leq\mathbf1_A\xi\) 的可积支配和非负项的单调收敛，得到
\[
\boxed{\quad
H_{\rm all}(\chi^+)+\mathbb E[L_\nu\chi_\nu]
=e_A+\mathcal D_A^{\rm ord},
\quad}
\]
\[
e_A=\mathbb E[\mathbf1_A(\xi-1)],
\qquad
\mathcal D_A^{\rm ord}
=\mathbb E\sum_{k<\nu}\frac{L_k}{R_k}\Delta\kappa_k
\leq\ell.
\]
因此
\[
0\leq H_E(f)\leq H_E(\chi)
\leq\min\{D_A(E),\,e_A+\ell\}.
\]
这里 \(D_A(E)=\mathbb E_P\sum_k h_k\) 为原实际保留质量。这是不用 IP-H 的有限收支，但它一般不是小量估计：完整标记集合的 \(e_A=\mathbb E\xi-1=2-2\delta\) 可以是常数量级。不能删除这个初始项，也不能把 \(H_{\rm all}(\chi^+)\) 换成 \(H_{\rm all}(\chi)\) 而遗漏非负差额。

非分离的强制桥答案成本为零；分离目标的桥在 \(T\) 处停下，不越过 \(T\) 延用似然比。此收支没有把越界 overshoot 截断，也没有从旧 FP 的分数次幂预算推出一阶消失界。

## 6. 尚未支付的均值，带全部正规化

取当前非桥查询边 \(e\)，\(D_e=H-e\)，并记
\[
a=g_{D_e}(S),\quad b=g_{D_e}(S\triangle\partial e),\quad
a'=g_{D_e}(S\triangle X),\quad
b'=g_{D_e}(S\triangle\partial e\triangle X).
\]
令 \(t=\tanh\beta_c\)、\(d=1+t\,g_{D_e}(\partial e)\)，\(n_k=|O_{1,k}|+|O_{2,k}|\) 为已经查询的奇边数。它不是已揭示整数电流幅度的总和。共同的整数幅度条件核积分后，原始奇偶前缀质量和核成本分别为
\[
P(\text{prefix},U)=W_U G_0 t^{n_k}\zeta_F^2ss_2,
\qquad
v=\frac{t|ab'-ba'|}{d^2ss'},
\qquad
\zeta_F=d\zeta_{F\cup\{e\}}.
\]
故 CE17 的精确事件均值为
\[
\boxed{\quad
H_E(\chi)=
\sum W_U G_0t^{n_k+1}\zeta_{F\cup\{e\}}^2
\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}
L_k\,s_2\,|ab'-ba'|\,\frac{C}{(s')^2}.
\quad}
\]
求和范围包括全部合法原始前缀、四个标记及查询；零成本强制答案与对角事件贡献为零。等价形式保留 \(s_2/s'\) 并乘 \(\chi\)。在这个保留 \(\chi\) 的形式中，将 \(\chi\) 换为 \(C/(G_0s+C)\)，才是响应均值 \(H_E(f)\)。

所有 \(G_0\)、四权重、\(s_2\)、共同掩码、停止选择与移位源分母都在。P43 支付的是带原源平方的量，不能直接除去 \(s^2\)。原 FD 弱源条件只给 \(s,s'\) 的相应上界，不给下界，也不使 \(C/s'\) 自动很小。

当前具体缺口仍是
\[
\mathcal I_R=H_{E_R}(\chi)=o(1)
\]
在完全相同的原始族上成立。CE9a 已经支付 \(H_{E_R}(\chi)-H_{E_R}(f)\)；它没有支付 \(\mathcal I_R\) 自身。P44 对已有保留族的正下界与此处的 \(\chi\geq f\) 结合，只给该族上相同的事件正下界，不证明这种族存在，也不建立全局 O3 等价归约。

## 7. 不能省略的源与终端差别

在辅助断连事件上，两个物理目标分量 \(K_x,K_y\) 各包含奇数个 \(S\) 标记。完整揭示二者及所有邻接整数电流、零边界后，令 \(K=K_x\cup K_y\)，剩余辅助核为
\[
P_{H\setminus K}^{S\setminus K,\varnothing}.
\]
它一般仍带源；只有 \(S\setminus K=\varnothing\) 才是双真空。源的组件约束在根重合或根孤立时仍必须按物理根处理。

本事件也不是 SP 的普通完成后 \((X,\varnothing)\) 辅助检验，更不是实际 N1 的 \((S\triangle X,S_2)\) 残余电流。RI 的全局额外抽样需要自身的 matching 和逆移位源正规化；FB 的底图首次分离描述另一个对象。因此不能直接借用“终端核心命中至多 \(\delta-\ell\)”来支付本均值，也不能声称每条全路径最多附着一次检验。

这些是精确接口边界，不是原始 Ising 路线不可能成立的结论。后续要在同一个 \(\mathcal I_R\) 下继续支付源响应／连接转移，或兑现已有的真实奇自旋捕获接口；不增加第三路线或条件前缀类别菜单。

## 8. 审阅、来源与实际验证

完整的新独立非作者审阅已通过明确范围：[新审稿](../work/review-p45-bounded-current-event.md)与[完整台账](../input/peer-audits/p45-proof-review.json)覆盖 CE 正文350／作者台账551 LF，两件均新鲜全读。最终审稿313 LF、台账1,690 LF与身份回执229 LF已由 root完整读取；25组数学检查（CE22、COMMON3），无必需数学修订。另23项来源／绑定身份检查及两件目标身份复核不计证明。Root与两位数学贡献者均为作者侧，不计独立票。

P45 的作者为 root 与两位数学贡献者；三者都不提供独立票。冻结的 CE 作者稿及原始作者来源账保留“待新审阅”的历史文字，采用状态由本批单独的新完整审阅与 wrapper 明示覆盖。冻结记录里的 P43／P44 旧发布阶段不被改写成作者亲自观察过的新远端事实。

Root 完整读过本批 350 LF 正文与 551 LF 台账，并本轮完整新读 KS 146 LF；其余协议使用本人已有的具体阅读范围，逐项与当前不可变源身份绑定。独立审阅者自身的新读、同一审阅者的既往全读、作者报告、元数据身份核对和导航搜索分开记录。不把初等代数检查或文件哈希当成随机电流临界极限的证明，也不把引用链升级为新完整 primary paper 阅读。

来源入口与阅读账在 [本批总账](../input/sources/p45-bounded-current-event.json)。P44 的正下界作为已发表背景使用；其 FP 分数次幂结果不是 CE 证明的前提。没有新采用 P46 的尚未完成导航结果。

结构检查已通过：1,383个canonical文件、135条当前记录、279个claims、66个sources；922个当前依赖路径、917个blob pins、3,306个Markdown本地链接、13个负控制，以及10组／46个恢复成员通过。它核对声明结构、链接、pins与恢复字节，不认证解析证明或依赖声明完整性。本批作者正文、原始作者账与最终独立审稿／台账均按冻结字节保留，无需导航衍生版。

## 9. 发布状态

### 已发生的内容提交与完整回读

内容提交 [adb706e99cd24fa11ac8ffee959a43441fe2e1f1](https://github.com/TheorySwampland/ising-model/commit/adb706e99cd24fa11ac8ffee959a43441fe2e1f1) 已于 2026-10-09T10:39:54Z 使用最新实际parent 23ebfad9d4f0cf1bc7babb37ff8dfbb05dc7ce2f、expected-head及force:false成功更新远端main；tree为 4c80fd2a48498abce93f4966d8a6019cd4bfeafe。随后于 2026-10-09 10:40:53 UTC 完成不可变回读。

12个变更文件的全部正文与blob均精确匹配；新增7个，零删除、零范围外变化。完整父子tree的SHA／type／mode逐项核对，差异精确限于本unit及必要祖先tree。内容parent保留P44回执之后其他unit的199项叶变化。新own subtree为 6c045051e2ba54f74c920278d4e4ec84cf2fe9cd，1,383个canonical文件相对该提交重打包差异为零。

冻结作者正文、原始作者台账与本轮最终独立审稿／台账均按原字节保留；作者的历史pending与远端观察范围没有改写。采用仅限本批25组新独审所核定的明确结论，原事件均值、正捕获与原始O1–O5仍未闭合。

当前回执只记录已经发生的内容发布和核验，自身承载提交与后续回读在实际发生后另记，不预填未来hash。见[机器回执](ns-bounded-current-event-2026-10-09.json)。原始O1–O5全部开放。

