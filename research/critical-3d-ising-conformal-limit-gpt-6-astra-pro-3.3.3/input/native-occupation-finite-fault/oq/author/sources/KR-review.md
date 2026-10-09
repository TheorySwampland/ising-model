# KR 完整非作者审稿：补偿后的原 NS 占据与物理 FK 支配

Ising 3.3.3；审稿人 /root/new_unit_intake；作者 /root/transport_review；2026-10-09 UTC。

**结论：PASS；数学、限序、范围与归属方面必须修改均为 0。** 审查对象为冻结稿 fk-domination-of-compensated-native-occupation.md，19539 B / 176 LF / 0 CR，SHA256 7988eb58a41d521bdc8c6531ee4bc9ebd20b21667e11de72797611e8ca9e7ac3，Git blob bd741a8914558dac1f4c6609c5a7769b1522690d。作者 freeze SHA256 958e0b0fea0993a523e463175c93c793c935c801b981cebad499c26304187c3a，blob 7b51e40fd023dc0b327e6527a8d9f6fcbad1a5f5。作者原包 13 件、其中 12 个 bound 对象及 8 份来源与其实际本地原件全部核对一致，复制到本包 author/；没有改动原包。

通过的是：原 P/Q 前缀法则带 DH 补偿后的完整占据、其 \(\sqrt V\) 尺度晚时钟尾，以及 HC 的原律折扣 TV 应用。它不是无权 Q 占据支付，不是一个新完整流 law，不取消 \(\Xi=e^C\chi\)，没有得到原非高斯振幅或共形极限。以下逐项重建涵盖 KR1–14、全部未编号论证、边界与贡献陈述。

## 1. 非作者身份和实际来源范围

我此前撰写了 DH 完整非作者审稿，也撰写了 HC 主稿；这两项角色在接收 KR 冻结前已披露。KR 作者在最终 freeze 后才将本稿交我审查。我没有提供 KR 的预采样 coupling、FK 占据、root averaging、晚时钟尾或新合成推导。Root 提供方向、范围和来源导航，没有参与这些新证明。本次仅有一个 KR 非作者审稿票，不重审自己 HC，不增加 DH/FRA/NS 或其他祖先票。

实际新读 KR 全文 176 LF、review-request 18 LF、作者执行 ledger 15 LF、sources-and-scope.json 169 LF 及 freeze 108 LF。数学来源的新读范围如下；元数据与正文不混成数学程序计数。

| 来源 | 本轮实际阅读 | 用途与角色边界 |
|---|---|---|
| DH 208 LF | 全文新读 | 真正 P/Q、global source、compensator、bridge killing、初始 α 及 fixed-source passage；不重复 DH 审稿票 |
| HC 266 LF | 全文新读 | 原 core payment、\(\Xi\)、Hölder 与费用边界；我是其作者，这里只核对引用接口 |
| NS 266 LF | 全文新读 | 全记录 cylinder、共同查询、origin induction 与固定源临界 passage；未运行其末尾旧 checker |
| N22 369 LF | 新读 LF1–170 及 LF290–369，共 250 LF | 初始 marks、common pre-separation stop、支持/likelihood 和末段限域；中间 LF171–289 本轮未重读 |
| FRA 207 LF，FRA-review 123 LF | 两份全文新读 | root 因子的全部 ordinary moment/exponential moment、物理 FK coupling 及原审稿；没有继承其外部 primary 全读 |
| HC-review 142 LF | 新读 LF1–75 | 原审稿的独立性、HC3 与 Hölder 开头；其余正文未计新读 |
| DH-review 199 LF | 既有完整作者上下文保留，当前精确副本核验 | 自己写过的审稿不能增加票；本轮没有冒称重新全读 |

新来源阅读合计 1395 LF；KR 主文与元数据不计入这个数。FRA 首次与其他文件合并显示时有全局截断，随后独立补读 FRA LF90–207，已完整覆盖；重复行不重复计数。DH-review 的 199 LF 是 retained 范围。八份 source 原串均保存，存储范围不等于新读范围。没有本轮新请求 remote API；NS/N22、own94 FRA 的远端 pins 是精确旧 ledger 的来源身份，不声称重新查过当前远端。

DL ordinary pairing、Edwards–Sokal、KS、SFN/RB/LB、临界 fixed-source construction 通过所读已证明接口及明确保留的祖先使用，没有新做完整外部论文或全仓库祖先审核。FRA 非必要的 arm/IIC/attachment 正文虽完整读过，其尚未支付的几何假设未被采用作 KR 前提。

## 2. KR1–4：原先验取消和共同 killed measure

初始图连通、J>0、非零非负 w，使所有初始偶源相关为正，V>0、W>0；零源系数只产生零质量标记。所有四个 formal physical occurrences 保留，源集合才按对称差消去。\(1\le c=EX_w^4/V^2\le3\) 为既有铁磁矩界，\(\alpha=W^2/V\) 是原源归一化，不随删除图重算。

在 P 下是原 π_ab×π_xy、第一 ab、第二真空；Q 下是原四源先验 \(w_aw_bw_xw_y g_G(abxy)/(cV^2)\)、实际第一 ab△xy、第二仍真空。二者共用名义 (ab,0) policy。T 在下一边将分离 x,y 时停于答案之前；允许查询后引发其他 retained 退出的答案仍保留。T 前后续可行性一致，因为 x,y 在删除前和允许删除后仍位于同一分量。因此非桥两分支都正，允许桥的两种 law 强制相同 first bit。

从 DH 的实际 one-step recurrence 直接重算：令 a=g_{H-e}(S)、b=g_{H-e}(S△∂e)、γ=G_{H-e}(u,v)，N=a+tb，v=N/(1+tγ)。非桥
\[
P(\eta=0)=a/N,\quad P(\eta=1)=tb/N,\quad
K_{\mathrm{next}}/K=e^{-\kappa}v/(a\text{ or }b),
\]
且 \(e^{-\kappa}=(1+t\gamma)/(1+t)\)。相乘得到
\[
P(\eta)\,K_{\mathrm{next}}/K
=\frac1{1+t}\quad\text{或}\quad\frac t{1+t}.
\]
Q 的 primed 分支有同样取消。第二颜色的真实条件 kernel 不受这个 first-source tilt 改写。桥边 γ=0、v_next=v/t^η、C 不增加，所以该质量转移恰为 t^η；η=0 无损，η=1 损失 1−t。这不是忽略桥得到的鞅。

\(Z=v'/(cb_0v)\)、\(K'=cb_0e^{-C}/v'\) 给 \(ZK'=K\)。在 initial marks 上，
\[
P_0K_0
=\frac{w_aw_bw_xw_yG_G(x,y)}{V^2}
=Q_0K'_0.
\]
其总质量 W²/V=α，除以 α 后是
\[
(w_a/W)(w_b/W)\,\pi_{xy}.
\]
生成 roots 真正变成独立 w/W，而 targets 仍是原 π；这是 reference 的初始分布，不是原 Q 的新命名。重复 a=b、x=y 均包含在以上求和。特别 a=b 时名义源全空，立即停止；Q 的实际 shifted source 未必空不妨碍该共同名义 stop。

由有限前缀 density 的等式得到 KR3。后续桥失质量使它是 killed measure，除 α 才是初始概率/后续 subprobability。KR 不需要也未宣称 unbounded terminal uniform integrability 或 mass preservation。

## 3. 预采样第二真空与 adaptive cylinders

先固定 marks。取原完整 vacuum parity ζ₂，再独立取每条边一个 U_e。固定一个可能的两色过去 cylinder 后，已选边、下一 policy、bridge classification、forced first bit 及 stop flags 都只由 marks 和已读答案决定。该 cylinder 给 U 的限制仅在先前查询过的边，并不额外约束未读 ζ₂。所有满足已读第二 bits 的原 vacuum completions，遵循同一已知 query sequence。

所以未读 ζ₂ 的条件分布恰是原 vacuum law 条件于它已经暴露的值：在残余图上的源是实际更新的第二边界，不是每次重置为零。未读 U 保持独立均匀，next first kernel 为刚重算的 q*=t/(1+t) 或桥 retention；它与 next second bit 在给定过去后独立。以有限 cylinder 归纳，得到与 DH reference 每个 live prefix 完全相同的质量。

非桥两 branch 仍保持名义第一源可行，桥强制 branch 保持可行；第二色来自真正 full vacuum completion，也始终可行。因此，即使 reference 没有一个预先采样的全局第一 current，policy 在 live 非终止 prefix 仍能选到一条未查 incident edge。它没有凭空走入一个不可行、无边但带源的 nominal state。

允许 forced-odd bridge 失败时在 cemetery 停止。在失败之前，查询已经具有一个 live pre-query origin，所以该 origin 的费用仍计入；不需也不应读取失败后的第二 bit。对 survivor 的第二 bit 仍等于 ζ₂(e)。这与 K'_k 的 pre-query density 完全匹配，并解释为什么 occupation 不能只累计 surviving post-answer prefixes。

## 4. KR5–7：物理 FK 与逐路径 rooted containment

令 \(\omega=\zeta_2\cup\{U_e\le t\}\)。非桥 first-positive 需 U≤q*≤t，surviving odd bridge first-positive 需 U≤t；second-positive 属 ζ₂。于是每个 live 历史所暴露的正边 union 包含于 ω。没有遗漏第二色吸收的原真空环，也没有以查询前的 first-current source path 代替同步探索。

对固定 open edge set A，把所有 ζ₂⊂A 求和。ζ₂ 内的 Bernoulli 变量无需额外限制；A\ζ₂ 上须开，E\A 上须关。每个 compatible ζ₂ 的总因子恰为 \(t^{|A|}(1-t)^{|E|-|A|}\)，再除 vacuum parity partition \(\mathcal Z_0(G)\)。binary cycle-space 维数为 |A|−|V|+k(A)，故
\[
\Pr(\omega=A)
=\frac{t^{|A|}(1-t)^{|E|-|A|}}{\mathcal Z_0(G)}
 2^{|A|-|V|+k(A)}.
\]
这是 q=2、p=2t/(1+t)=1−e^{-2J} 的 free FK 权重。孤立顶点和 parallel edges 都在 incidence rank 里计入；不混用 factorial-current partition。FRA13 的 support-plus-Bernoulli 参数为 1−e^{-J}，本稿 parity-plus-Bernoulli 参数为 t；两种表示的物理 FK 参数相同，不能把中间 Bernoulli 参数互换。KR 已明确不是首创一般 coupling。

ζ₂ 与 U 先于 marks-independent exploration 采样，ω 的无条件边际独立于所有初始 marks。终止和 surviving event 可以依赖 marks/ω；上界是在没有这些条件的原 auxiliary probability 空间上取 expectation，未给 ω 加 survival conditioning。

origin induction 是确定性的。没有既往 incident positive edge 的 vertex，只能因最初名义 source bit 成为 residual source，初始这种 vertex 只可能为 a 或 b。已有 positive incidence 的 origin 已在 rooted component；新 positive edge attaches 到它。double-zero answer 不产生新 positive component。由此每个 live pre-query origin，包括 killing query，位于 revealed positive union 的 a/b component，进一步位于 C_ω(a)∪C_ω(b)。

每条 edge 至多查一次；一个 vertex 作 origin 的次数≤其 incident degree≤Δ。因此 KR7 对任意确定性非负 f 成立。参考路径没有原第一流的完整采样不影响这个归纳。a=b 时左边为零，保留 singleton roots 的右边仍有效；重复 targets 不改变 origin 起点。Δ 是至少 1 的整数度上界，单点无边连通图也不产生尾界零分母。

## 5. KR8–9：精确 root averaging 与源因子改善

将 live-prefix equality 对非负占据求和：
\[
E_Q\sum_{k<T}K'_k f(z_k)
=E_P\sum_{k<T}K_k f(z_k)
=\alpha E_{\mathsf R}\sum_{\mathrm{live}}f(z_k).
\]
\(\mathsf R\) 是包括 cemetery 轨迹的 probability，右边不能改成原 Q 无权 expectation。运用 KR7，target prior 在上界中积分为 1；两个 generating roots 的边际均为 w/W，并各自独立于 ω。Edwards–Sokal 给 \(\phi(z\leftrightarrow a)=G_G(z,a)\)，故
\[
\alpha\Delta E\sum_z f(z)
 [1_{z\leftrightarrow a}+1_{z\leftrightarrow b}]
=\frac{2\Delta W}{V}\sum_z f(z)F_z .
\]
两个 root clusters 无需独立；先用 union bound 再分别取边际即可。共根、相交 component 只会被高估，不破坏常数。spend≤f(z_k) 的任何 predictable restriction 由非负单调性保留。

取 f=w 时 \(\sum_z w_zF_z=V\)，得到 KR9 的 \(2\Delta W\)，原 cubic 为 12W。另 pathwise \(\sum w(z_k)\le\Delta W\) 与 HC5 已经给 \(\Delta\alpha W\)；因而最小值合法，新 bound 只在 α>2 时改善该简单 lifetime coefficient。作者明确没有把“第一次能得到 finite lifetime bound”作为贡献，这个归属正确。

## 6. KR10–11：FRA 高矩与 compensated late-clock

我重新从 FRA 的实际 root mass 重建所需矩：条件于 FK，\(X=M_a\varepsilon_a+Y\)，其他 component colors 独立公平。对 odd power 2n+1，\(E_{\rm colors}[\varepsilon_aX^{2n+1}]\ge M_a^{2n+1}\)。ordinary formal-label pairing 上界将 root 与一个 source label 配对，非负 source 求和给
\[
E_\phi M_a^{2n+1}\le(2n+1)!!\,F_aV^n .
\]
重复 physical labels 仍按 formal positions 计数，未使用 higher-cumulant sign。非负指数级数于是给
\[
E_\phi[M_ae^{sM_a^2/V}]
\le F_a(1-2s)^{-3/2},\quad 0<s<1/2 .
\]
对 a∼w/W 求和，\(\sum_aw_aF_a=V\)，得到 KR10 的 V/W。F_a=0 时未归一化左边为零，有限连通 J>0/nonzero w 下通常 F_a>0；证明没有因零 branch 除零。此处完全是原物理 FK moment，不是 arm/IIC 或 endpoint-conditioned cluster law。

定义 A_k 为已经发生的 query-origin source spend，故 \(\{A_k\ge L\}\) 是 pre-query 可预测事件。令 L_tot 还包括可能的 killing-query origin。逐路径
\[
\sum_{\mathrm{live}}w(z_k)1_{\{A_k\ge L\}}
\le L_{\rm tot}1_{\{L_{\rm tot}\ge L\}}
\le\Delta(M_a+M_b)1_{\{M_a+M_b\ge L/\Delta\}}.
\]
对 x,y≥0，若只一个大于 h/2，则该大者至少为另一者，故
\[
(x+y)1_{\{x+y\ge h\}}\le
2x1_{\{x\ge h/2\}}+2y1_{\{y\ge h/2\}}.
\]
结合指数 Markov 与两个 root 边际，不需要 components 独立：
\[
\alpha\cdot4\Delta\frac VW(1-2s)^{-3/2}
e^{-sL^2/(4\Delta^2V)}
=4\Delta W(1-2s)^{-3/2}e^{-sL^2/(4\Delta^2V)}.
\]
这核实 KR11。s=1/4、Δ=6 得 \(48\sqrt2\,W e^{-L^2/(576V)}\)。L=0 可取 KR9 更小常数。nonbridge-only 过去时钟≤全 query A，因此其超过 L 的事件更小，按非负 restriction 使用同一上界合法。

这个尾只约束 compensated occupation，尺度是 √V。若 \(V\asymp R^3\lambda_R\)，L=s_clk λ_R 的指数仅为常数倍 \(s_{\rm clk}^2\lambda_R/R^3\)，没有固定 s_clk 下一致趋零结论；没有拿它替代旧 terminal separating-response 尾界。它也不说明 K' 在无穷停止时没有失质量。

## 7. KR12–14：HC 接口、overshoot 和不可去掉的 tilt

使用 HC/RB 所允许、回答前且独立于 indexing targets 选择的实际 core，以及原 masks、Z<M、κ≥ρ，M>1、0<ρ<1。这里不是 CP 的 target-dependent 嵌套 core 任意替换。HC3 的局部 source/routing 支付保留
\[
E_Q\sum_{\mathrm{retained,nb}}s_B^2d\le L_*l/c\le L_*\delta/c,\qquad
L_*=3M/\rho.
\]
它所需的是当前 band、实际 core/source projection 和 target routing，推导不需要 prospective clock 的总预算。删去那个 clock guard 后若其他 sector 仍按这些原条件定义，局部非负求和和完整 variance-loss majorant 仍适用。原 good-mark 等其余 masks 没有被重新归一化。

由 DH global v=χs_B 得
\[
\Xi K'=(e^C\chi)\frac{cb_0e^{-C}}{v'}
=\frac1{Zs_B}.
\]
所以 \(w/(\Xi s_B)=wZK'\)，查询前 Z<M、d≤1 和 KR9 给
\[
E_Q\sum_{\mathrm{retained,nb}}\frac{w}{\Xi s_B}d
\le2\Delta MW.
\]
在真实 marked-prefix 费用测度 \(d\,dQ\) 上，先有限 horizon：
\[
(w/\Xi)^{2/3}
=(s_B^2)^{1/3}[w/(\Xi s_B)]^{2/3}.
\]
Hölder 后非负收敛正好给 KR13。费用测度全量是否有限无需预先假设；finite horizon 证明后得到所写带权量有限。追加 pre-query late-clock mask 时，minor 左侧只减，另一因子使用 \(\min(2\Delta W,\mathcal B_s(L))\)。同理 spend≤origin weight 时保留结论。

末次允许的 overshoot 答案仍属于 k<σ，其完整 pre-query d 要计入；证明未对回答后 Z、κ 或 source 追加界。允许桥有 d=0，但要从开头保留其历史及 odd killing，否则 reference construction 和 KR8 会错。TV 使用 d≤1，不能照抄到 KL 的无界 entropy secant。

作者比较旧 HC 给 \(\Delta\alpha W\) 的 full-lifetime bound、给 \(M\alpha s_{\rm clk}\lambda_R\) 的 prospective-clock bound，及相同源尺度 W^{2/3} 的常数改善，均正确。P31 relative-covariance clock 是另一个 quantity，未被擅自用 w 支配。

最后精确逆 density 为
\[
1/K'=Z e^C v=Z\Xi s_B.
\]
因此 KR8–11 的 reference 有界质量或尾，乘回原 Q 时仍须支付这个 tilt。即使 Z 在固定 band，\(\Xi\) 未受控；critical-cubic 的 \(C\ge\kappa_*n_{\rm nb}\) 也未被抵消。KR13 左侧含 \((w/\Xi)^{2/3}\)，不能与一个无权 compulsory lower bound 直接比较。未发现作者把该剩余问题写成已付。

## 8. 有限图到实际 critical/full Gaussian 的完整限序

对固定四个物理 marks 及确定性 finite query horizon，rooted-origin induction 把 origins 限在 generating roots 的该步数邻域；可选 finite prefixes 因而有限。每个实际 finite-deletion 图中的 nonbridge 有有限 alternate path 见证，足够大 free box 必包含它；infinite-graph bridge 在子图不可能变成 nonbridge。故所有这些候选上的 branch support、common separation stop 和 edge recurrence 按逐个 prefix 稳定。

固定源相关通过 free outer boxes 收敛，正下界可用各 feasible finite source path 保证。第二 vacuum parity 的 finite coordinates 及独立 U 具有 joint local limit；固定 cylinder 后的 residual parity kernel 由已采用 NS/N22/DH 机制得到。KR6 的 local union law 收敛为物理 free FK。整个操作无需对一个已读完整 infinite parity field 再条件化，也不把 deleted-domain G 换成原 G。

于是先在实际 infinite law 上得到每个 bounded live cylinder 的 reference density、rooted containment 和 KR8；Edwards–Sokal 的原临界两点 identity 与 FRA 固定 summable-source moment 支付右边。可以采用已证明的 fixed-source lifetime，但占据证明并不需要 finite mean lifetime，也不需要 reference 在无穷时间的无损性。R 的量词没有参与这一步。

每个固定实 R，Gaussian w_R 属 ℓ¹，W_R、V_R、F_R 与 π_R、Q_R 都是原完整量。可先有限 source support 做 outer limit，再按原 kernels 恢复全部非负 mark sums；初始 α_R=W_R²/V_R 有限，所有右侧正源和收敛。原源 w 的归一化改变需同时保留于 π/Q/c/α，不把 cut-off normalized law 当成 full-source law 原地不变。有限 horizon 的 inequalities 也可直接对 full-source marked mixture 求和，避开任何 threshold 连续性要求。

retained flags 和 \(\{A_k\ge L\}\) 定义在实际 limiting prefix law 上，不通过未说明的弱收敛直接传递不连续 indicators。随后 horizon 增大用 Tonelli/单调收敛，得到 KR8–13 实际 fixed-R 结论。只有后面的 \(W_R\asymp R^3,V_R\asymp R^3\lambda_R\) 解释使用来源接受的 H/SQ 或已支付 all-real 量词，没有把 SQ 扩成全部尺度。有限图结论不被用作抽象 geometry 反例来代替原 cubic 平均。

## 9. 归属、执行及采用结论

NS 的 origin induction、N22 的原 P/Q/common stop、DH 的全部 compensation/initial cancellation、FRA 的 root exponential moment 与已知 coupling 机制、HC 的 core minor/routing payment 及 Hölder，都保留原作者。KR 的新证明范围是这些输入下的预采样实际第二 parity + bridge killing construction，原 mark cancellation 对应的 FK root averaging，KR8–11 的完整 compensated occupation/tail，以及 KR13 的具体 source-factor 改善。未声称全仓优先权。

本次没有使用尚未审定的 CP、RH 或 peer334/335 新结果作 KR 前提。此前收到的 peer intake、CP PASS 或其他发布消息均不构成 KR 证明输入或额外票。作者原 13 件未改；identity-evidence.json 记录其 12 bound 检查、13 exact copies 及 8 个 source 本地原件相等，纯 metadata 操作不计数学验证。

数学程序、有限图枚举、符号 checker、数值扫描与 replay：均为 0。所需风险由上面的有限 kernel、cycle-space count、真实 root law、moment summation、Hölder 与限序解析重建已解决，无需镜像实现的程序。完整 PASS 只接受原稿实际范围；原 unweighted history/entropy 支付、固定正非高斯振幅与完整 conformal scaling-limit 仍 OPEN。

