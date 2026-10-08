# 完整非作者审查：真实有限 Ising 复制与完整 allocation 恢复

审查者：audit_response。日期：2026-10-08 UTC。审查对象作者：audit_scale。

**结论：PASS，无必须修改项。** 冻结稿的 R1–8、有限严格正源／弱桥连接扩展和全部作用范围成立。该结果排除的是所有有限 pair-Ising 图、耦合及非负源上的统一常数型比较 \(\Theta^{\rm all}\le L\delta\)，其中恢复量是实际 hidden-sign 输出法则下的完整 q-only 非线性恢复。它不排除 deterministic linear-overlap 比较，不否定任意趋零模量，也不是固定临界 cubic Gaussian 源的反例。

本审查是这一新 replication／Jensen 论证的一次完整非作者审查。我未参与新证明形成，收到冻结稿后才开始读其证明。此前我撰写过本 unit 的 MR／AR 上游身份，其中关于实际 hidden-sign 的既有贡献不是本新推论的作者贡献，也不在此冒充上游非作者票。SF 的物理方差反例归功同行 3.3.3；本次不把其已有完整独审重新计数。

本稿暂存 scratch，未修改任何本 unit 已冻结的 batch21 文件、待发表文件或其他 unit。

## 1. 冻结对象、来源身份和实际读取

完整读完的唯一新主稿为：

| 对象 | bytes / LF / CR | Git blob | SHA-256 |
|---|---:|---|---|
| next21-physical-recovery-replication.md | 11,439 / 124 / 0 | 76b677a294ff492fd7a9add750e6e813afe1749c | 7cd53e75d5a14006618ed6f6310600be8b7cc66c7d3167f5fbb97582d3b4ac17 |

主稿全部 §§1–7、R1–8、条件与归功范围均已阅读。审稿过程中没有修改它，末次原字节检查仍与上述身份吻合。作者写明该版本尚未经独审的状态属冻结时历史；本 review 对该精确版本作出新结论，不要求回写其原字节。

SF 的下列两份原文通过 GitHub connector 直接从固定 ref 08c9a2bfb9d68af4985323a87780c2e4225a1098 取得，并完整阅读。保存在 scratch 的 batch22-sf-source/SF.md、SF-review.md 与作者 next21-source-0.md、next21-source-1.md 原字节一致：

| 固定来源路径 | 实际阅读范围 | bytes | Git blob | SHA-256 |
|---|---|---:|---|---|
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/subdivision-fk-even-mode-counterexample.md | 全文 SF1–21、全部极限及范围说明 | 18,935 | 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a | eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-subdivision-fk-even-mode-counterexample.md | 完整既有 review §§1–12 | 25,483 | 06d7e062cfb6d544105f38871b00838f8bbbc47c | 0778940132f234e43e1d573d5c443d8867df78afb24c3e893f482ad51617014e |

我解析核准了 SF 的实际 spin／FK 法则、subdivision 固定 core 恒等式、fixed-subcritical cumulant 展开、FK component 下界和参数选择顺序。没有读取或运行 SF 的 checker，也没有重新全文阅读 FI 上游。SF 所需有限 spin／coin 事实在其正文直接重建，新的 R1–8 不使用 FI 的无穷体积结论。本轮没有增加 SF 的第三方独审票或声称复现其作者程序。

为核主稿 §7 的背景范围，另有下列限定阅读。作者 scratch 副本的完整原字节重算了 blob／SHA-256，并通过固定 ref 的远端文件 metadata 单独核准路径及 blob：

| 固定来源 | 本审查者实际阅读范围 | bytes / Git blob | SHA-256 |
|---|---|---|---|
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md | lines 105–240：GA10–20 与其前后论证；lines 334–406：§§7–9、GA27–29、状态边界 | 24,503 / ca43a99572cccb10993d765abb466e1a0a82b6a1 | 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/gaussian-allocation-observation-review.md | lines 180–224：完整 GA27–29 incremental review；较早全文独审本轮未完整重读 | 18,363 / 0b30e0004b2645be19edc6869be912d91d5082a0 | 11faa4c902e7f66397eed9651b0cfca7650bb689497993241faa4b9416dbbaa8 |

上述 GA 阅读只核背景与仍缺的平均平方预算，不是 R1–8 的数学前提。没有新读其 K64 checker、复跑该程序、重做完整 GA 独审或检索文献优先权。作者自己所称 GA 全文阅读仍属于作者记录，不扩大成本审查者的读取范围。

## 2. 实际 \(\mu\)、\(\nu\) 与完整 posterior 恢复

固定有限零场 pair-ferromagnet，所有边耦合有限，源 \(w\ge0\) 非零。原法则为两个独立 replicas 的乘积；\(\mu\) 是实际 \(q=\sigma\tau\) 的 pushforward。给定 q 后，第一层自旋的权正比于
\[
 \exp\!\left(\sum_{xy}J_{xy}(1+q_xq_y)\sigma_x\sigma_y\right).
\]
因此只在 equal-allocation 边上保留 \(2J\) 耦合，各颜色域独立且零场。所有有限 spin 配置具有正权；每个 q 也都有正概率。

交换两个 replicas 在固定 q 下仍保持法则，故两条件平方相同：
\[
 m=E(X^2/C\mid q)
   =E((X^2+Y^2)/(2C)\mid q),\qquad
 d=E(XY/C\mid q).
\]
条件 GKS 及非负源给
\[
 0<c:=\frac{\sum_xw_x^2}{C}\le m(q)\le
 M:=\frac{(\sum_xw_x)^2}{C}<\infty.
\]
上界是原变量的确定性界；下界保留全部对角项。特别是后续分母不接近零的理由依赖固定有限源，未声称对图族一致。

完整 hidden-sign law 可直接重建。令
\[
 f=m+d=E((X+Y)^2/(2C)\mid q),\quad
 g=m-d=E((X-Y)^2/(2C)\mid q).
\]
它们非负，且 \(E_\mu f=E_\mu g=1\)。取
\[
 P(S=+,dq)=\tfrac12 f(q)\mu(dq),\qquad
 P(S=-,dq)=\tfrac12 g(q)\mu(dq).
\]
则 S 公平，输出边缘正是 \(\nu=m\mu\)，posterior mean 是 \(d/m\)，所以
\[
 \|E(S\mid q)\|_{L^2(\nu)}^2
 =E_\mu\frac{d^2}{m}=\Theta.
\]
这是实际 sign-mixture 的 q-only 输出，没有让 decoder 看见原两层 spins、FK 记录或额外标记。取完所有 q 的条件期望才得到上述 \(\Theta\)；它不是只在确定性线性 span 中做投影所得的 \(\Theta^{\rm lin}\)。

翻转第二个完整 replica 使 \(q\mapsto-q\)，保持 \(\mu,m\)，并使 \(d\mapsto-d\)。所以 \(E_\mu m=1\)、\(E_\mu d=0\)、\(|d|\le m\) 和后续奇偶对称全部属于原法则。

## 3. R1 的第四缺陷恒等式

令 \(U=(X+Y)/2\)、\(V_-=(X-Y)/2\)，这里将第二个变量加下标以区别原 source variance \(C\)。给定 q，U 只使用正 allocation 域的自旋，\(V_-\) 只使用负 allocation 域；两域独立。故令 \(A_\pm\) 为其条件二阶矩，有
\[
 m=(A_++A_-)/C,\qquad d=(A_+-A_-)/C,
\]
\[
 E_\mu(m^2-d^2)=4E(A_+A_-)/C^2
 =4E(U^2V_-^2)/C^2.
\]
原 independent replicas 又给
\[
 E(U^2V_-^2)
 =\frac{E(X^2-Y^2)^2}{16}
 =\frac{EX^4-C^2}{8}.
\]
因此
\[
 E_\mu(m^2-d^2)=\frac{EX^4-C^2}{2C^2}=1-\delta.
\]
结合 \(E_\mu m=1\)，得到
\[
 E_\mu d^2=\delta+\operatorname{Var}_\mu(m)=a.
\]
R1 的因子二与原 \(C\) 归一均正确。整个推导保留重复 source labels，没有借不相容的细信息下界逆推 q-only 恢复。

## 4. R2–4：复制后的物理模型与两种消项

复制 n 个不相交的原 finite graphs，保持每份源和耦合。原 blocks 独立、均值为零，所以二阶矩相加且第四 cumulant 相加：
\[
 C_n=nC,\quad \kappa_4(X_n)=n\kappa_4(X),
 \quad\delta_n=\delta/n.
\]
这不是把原 source law 重新采样到非物理模型；图的无边分块直接产生该乘积结构。

给定所有 q-blocks 后，条件 block spin laws 仍独立，并各有整体 spin-flip symmetry。因此每份 \(E(X_i\mid q_i)=E(Y_i\mid q_i)=0\)。当 \(i\ne j\)，条件 \(X_iX_j\) 和 \(X_iY_j\) 交叉项均为零，得到
\[
 m_n=\bar m_n=\frac1n\sum_i m_i,\qquad
 d_n=\bar d_n=\frac1n\sum_i d_i.
\]
应区分这一步的条件 spin-flip 消项与下面原 allocation 外期望的消项；主稿作了区分。

实际完整输出边缘为
\[
 \nu_n(dq_1\cdots dq_n)=
 \bar m_n\,\mu^{\otimes n}(dq_1\cdots dq_n).
\]
它通常不是 n 个 \(\nu\) 的乘积，主稿没有作此错误替换。完整恢复恰是
\[
 \Theta_n=E_{\mu^{\otimes n}}
       \frac{\bar d_n^2}{\bar m_n}.
\]
展开分子时，对 \(i\ne j\) 的
\(E(d_id_j/\bar m_n)\)，只翻转第 i 块的 allocation：该块法则不变、所有 \(m_j\) 不变，分母不变，而 \(d_i\) 变号。因此每项为零；这在带随机分母时仍成立，不能仅凭 \(E d_i=0\) 省略其说明。

各对角项由交换性相同，于是
\[
 \Theta_n=\frac1n E_{\mu^{\otimes n}}
               \frac{d_1^2}{\bar m_n}.
\]
R4 的 \(1/n\) 正确，不是 \(1/n^2\)，没有丢失 \(\nu_n\) 的密度或多添输出重权。

## 5. R5–7：有限 n Jensen 和固定 base 的极限

条件于 q 第一块，其他块独立且 \(E m_j=1\)。因此
\[
 E(\bar m_n\mid q_1)=\frac{m_1+n-1}{n}.
\]
由 \(x\mapsto1/x\) 的凸性，以及所有 \(\bar m_n\ge c>0\)，
\[
 E(1/\bar m_n\mid q_1)\ge\frac n{m_1+n-1}.
\]
乘 \(d_1^2\) 后代入 R4，得到完全有限的
\[
 \Theta_n\ge E\frac{d_1^2}{m_1+n-1}
 \ge\frac a{n-1+M}.
\]
随机量 \(d_1^2\) 与 \(m_1\) 可以相关；条件 Jensen 正是为保留这种相关而用，并未假设独立。除以 \(\delta_n=\delta/n>0\) 即得到 R6。

\(E m=1\) 蕴含 \(M\ge1\)。选任意整数 \(n\ge\max\{1,M-1\}\)，就有
\[
 \frac n{n-1+M}\ge\frac12.
\]
这个选择允许 M 随已选 base graph 增大；本论证没有预设 M 在 SF 家族上一致有界。还可以任意增大 n 来减少 \(\delta_n\)，上述下界因子不会恶化。

R7 也正确。在一个无限 i.i.d. block 序列上实现复制，固定 base 时强大数律给 \(\bar m_n\to1\) 几乎处处。由于 \(c>0\) 且 \(|d_1|\le M\)，
\[
 0\le d_1^2/\bar m_n\le d_1^2/c\le M^2/c
\]
是固定可积支配。故 \(n\Theta_n\to E d_1^2=a\)。\(\delta>0\) 时除以 R2 得比值极限。这里所有常数固定于 base；没有把这个 DCT 偷换为改变 SF 参数时的一致收敛。主稿的反例结论只需要 R5–6，不依赖这样的未证一致性。

## 6. SF 的采用、顺序和 R8 的严格余量

完整阅读 SF 后，所需前提是它的实际有限模型结论：给定任意 K 与任意正容许亏损，可取真实 finite zero-field pair-Ising graph，使 \(0<\delta\) 任意小且 \(\operatorname{Var}(m)>K\delta\)。

该来源的核心步骤已按原正文核准：

1. core edge 以私有内部点路径细分，路径 \(\tanh J=u^{1/L}\)，准确保留完整 core-spin 边缘，因此原 \(C,D_4,\delta\) 每个有限 L 都不变。
2. 整条路径 allocation 常值的条件概率是 \(2(a_L+ru)/(1+ru)^2\)。给定原两层 core spins 后各路径独立，其有限 core 极限正好是原 FI edge-coin law。
3. 给定完整细 allocation，开路径的有效条件 coupling 由 \(v_L\to1\) 决定，断路径不产生端点间耦合或外场。有限 edge subsets 上一致收敛给实际 \(\operatorname{Var}(m_L)\to\operatorname{Var}(\rho)\)，不是在固定同一个模型上反用 data processing。
4. 每个固定 \(\beta<1\) 的 Curie–Weiss 原 cumulant 展开和实际 allocation balance，将原 FK 第四 component mass 的 lower limit 转为 \(\liminf\operatorname{Var}(\rho_N)/\delta_N\ge2\beta/(1-\beta)\)。
5. 顺序为先选固定 \(\beta\)，再有限大 N，再对此固定 core 选有限大 L；不需要任何 \(\beta\uparrow1\) 一致 remainder。

所以本新稿可以先选一个完全有限 SF base，使
\[
 1+\operatorname{Var}(m)/\delta>2L+2.
\]
随后选有限整数 n 满足上述 M 条件和 \(0<\delta/n<\epsilon\)。R6 给比值严格大于 \(L+1\)，因而 R8 的严格 \(\Theta_n>L\delta_n\) 有余量，适合下一节连续扰动。

L=0 也无例外：所选 \(a>0\) 使 \(\Theta_n>0\)，且亏损正。依次选择 L 增大、\(\epsilon\) 减小，便得到实际有限模型序列的 \(\Theta/\delta\to\infty\)、\(\delta\to0\)。

R8 没有声称 \(\Theta\) 沿该序列保持固定正下界。固定 base 下反而由 R7 有 \(\Theta_n\to0\)。因此“无常数型支付”没有被不当地升级为“无任何趋零模量”。下界来自完整 posterior 的非线性函数，也没有构造线性 observer，所以没有否定确定性线性 overlap 的相应比较。

## 7. 严格正源和连接：有限状态连续性足够

先固定 R8 已选出的整个有限图、源与 n，再做扰动；不能在增长参数的同时无说明地取统一扰动大小。

在固定顶点集上预先容许有限条候选桥，桥的初始 coupling 为零。原 spin 权是有限个配置的有限正指数和，归一常数正；故原 probabilities、二阶和四阶 source moments 都随 finite couplings 和 source weights 连续。原非零源使 \(C>0\)，在足够小邻域中 C 保持正。

每个 q 的概率是有限个正 replica weights 之和。给定 q 的 source-square numerator 也严格正：非零非负源下总可取全正第一层 spins，其 X 非零且与该 q 对应的第二层配置仍有正权。故 m 在基点每个 q 上严格正。状态空间有限，连续性给局部共同正下界；亦可沿 ferromagnetic 非负源扰动直接使用 \(\sum w_x^2/C\)。因此
\[
 \Theta=\sum_q \mu(q)\,\frac{d(q)^2}{m(q)}
\]
为这些有限参数的连续函数，没有不可控的零分母。

于是先向原零源点加足够小的正权，再给连接图分量的一棵有限桥树加足够小的正 coupling。两步均可保持
\[
 \delta>0,\quad \delta<\epsilon,\quad \Theta-L\delta>0,
\]
因为三者在基点都是严格不等式。新增桥保持 pair-interaction、zero-field 和 ferromagnet 性；所有 coupling 仍有限。结果图连通、所有顶点源严格正。

该论证没有提供统一下界大小的源、统一桥 coupling、统一 degree/coupling bound 或预定 Gaussian 源。它只强化 finite arbitrary-model 反例的非退化性。连接也不使该图成为固定最近邻 cubic 模型。

## 8. GA 背景与原问题边界

主稿 §7 对 GA 的背景转述与本轮限定原文阅读一致：GA14 的平均 even response 受时间积分的 posterior third-moment Hilbert–Schmidt square 控制；GA18 只付初始系数；GA27 和 GA29 给基态／源加权的第一矩 PSD budgets；GA28 必须保留 \(m_t\) 因子和 mean-shift rank-one 项。仍缺的 uniform integrated square estimate 在原文与 incremental review 都明确未证。

当前新稿使用完整 q 观察、改变 finite graph family；它既没有反驳 GA 所求的弱 Gaussian 观察平均估计，也没有提供该估计。原 GA 中 source posterior 和原外平均的区别未被新稿改变。对此背景认可只达到本稿 §1 列出的实际阅读范围，不等于新做 GA 全文独审。

无论完整恢复的有限反例还是 SF 的 common-mode 方差反例，都没有解决原临界 \(\mathbb Z^3\) 的 source-specific 平均预算；本稿没有构造越过线性 \(1/3\) 门槛的实际临界 observer。统一正幅度、固定纯幂全实 mesh 的唯一非高斯场和完整 Möbius 协变均仍开放。

## 9. 执行记录与最终处置

本审查以解析重构为依据，没有新写或执行数学 checker，没有重跑 SF、GA、MR、AR 或其他祖先程序。有限和、对称性、条件 Jensen 和连续性不需要数值抽样支持；上游程序的执行事实只按其作者／review 原记录保存。

实际程序性操作仅为读取原文、固定远端来源取得、原字节 hash／长度核对和本 scratch review 的保存。没有修改冻结主稿或 batch21 文件。主稿原 bytes、blob 和 SHA-256 在审查终了再次核对，均维持 §1 身份。

本 review 对该冻结新稿增加一次完整非作者认可，不修改其版本，也不重复计算上游 review 票。没有必须纠正项；可在后续自然研究批次中按该精确主稿／review 身份采用，并维持上述有限模型、完整非线性观察与实际临界问题之间的范围边界。
