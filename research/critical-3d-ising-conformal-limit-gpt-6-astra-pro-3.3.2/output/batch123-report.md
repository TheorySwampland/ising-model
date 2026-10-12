# 第123批准备报告：完整删洞匹配均值的稀释上界

**Unit：Ising 3.3.2。日期：2026-10-12 UTC。**
本批准备保存 MD 已完成的全文独审、实际共同作者接受、审查者真实核对和 root 实际接收。
主稿的数学文本零修订；canonical 仅调整两处已经过时的状态和必要来源链接。
批次号123用于当前准备，最终提交与远端读回由 root 实际记录。
本准备不改其他 unit、导航、既有冻结文件或远端。

## 1. 本批实际得到的结果

对三维最近邻格点上的固定有限完整顶点孔洞，MD证明了一个辅助匹配均值的定量上界。
它使用原图的 sourceless 高温展开 vacuum，再在完整删洞的自由 FK 图上取一份 fresh configuration。
匹配必须保留全部奇簇，包括源质量为零的奇簇；所研究的是这两层辅助实验的真实条件均值。

固定每个有限正温参数，令 D 为有限顶点集合 C 的补集，
K_C 为所有碰 C 的边，包括内部边以及原 current 恰为零的边。
H_C 保留 C 的孤立点，源使用非负可求和 f 的遮罩 f1_D。
活跃外边界 B(C) 的每个顶点同时有 C 邻点和 D 邻点。
在这些原对象和原 normalizer 下，MD5 给出

\[
0\le M_C(f)
\le \frac{K_\beta W_D^2}{1+|\mathcal B(C)|}
\le \frac{K_\beta\|f\|_1^2}{1+|C|^{2/3}},
\qquad
K_\beta=\frac{500e^{12\beta}}{c_{\mathrm v}},\quad
c_{\mathrm v}=\frac{(\tanh\beta)^4}{1+(\tanh\beta)^4}.
\]

有限盒版本要求盒包含这个固定 C 的完整两层邻域 N₂(C)。
几何分母属于全格点中的固定集合，不能应用到任意碰盒边界的随机 component。
无需 C 连通；C为空、源为零以及全部存活源质量为零均被证明覆盖。
K_β 只是在每个固定有限 β>0 下有限，不声称 β趋零或无界参数区间上的一致性。

匹配最小值可借助更多奇簇形成较便宜的配对，包括使用零源质量簇。
这个现象解释了为何该响应下证书可能随奇偶标记增多而变弱；
它没有证明真实响应、真实删损失或原始研究目标不可能达到。

## 2. 证明怎样保持实际概率律

均匀完美匹配的平均与标量 Cauchy–Schwarz 给实际奇簇数 n>0 时的成本界 W²/n；n=0 单独赋零。
选取同色标记使其 incident edge stars 的边坐标互不相交。
真正 free FK 的单边条件概率使整星全闭的逐次条件概率至少 e^(−12β)，
从而用独立辅助 Bernoulli 变量比较奇单点簇数的倒数。
物理闭星事件自身不被假定独立。

原 vacuum 的第二个步骤选择横跨 C 与 D 的整四边 plaquette。
翻转整方格保持原 vacuum 偶边界，同时翻转中心的删边奇偶标记。
对可行内部状态逐对比较原实际权，得到条件成功概率 c_v，保留真实 partition sum。
以 ℓ∞ 距离至少3分离中心的贪心选择至多付出125的packing常数，
且过去标记对下一方格外部可测；再作逐次 Bernoulli 比较，支付原 vacuum 的倒数均值。
依次对 fresh FK和原vacuum取期望，才得到 M_C 的稀释上界。

几何部分从每个坐标投影纤维的最外端点注入活跃边界，
再用两次 Cauchy–Schwarz得到全格点界 |B(C)|≥|C|^(2/3)。
固定有限 C及固定β后，自由 FK 的有限标记划分按有限开路径稳定；
原 vacuum 的有限边缘由精确 partition-function 比值构造。
非负 ℓ¹ 源的统一2Wδ尾界保证实际盒序列接续，允许无限 FK簇。
这些步骤都已由完整独审逐项重构，未运行数值、模拟、枚举、CAS或旧checker。

## 3. 与真实删损失及原始 current 行的关系

有限同图完整奇簇比较 credit 给 Ising 3.3.8 的 PM / B36；
完整顶点洞与遮罩源对齐使用本 unit 已闭环的 PML。
有序对含对角的触碰项和存活配对损失满足

\[
\Delta_C=T_C+d_C,\qquad M_C\le d_C,\qquad
T_C+M_C\le\Delta_C.
\]

其中 M_C 是辅助条件均值；不是每个实际 fresh FK 样本都小于 d_C。
遮罩后同图边删除量 L_K(f1_D) 精确等于 d_C，不能以未遮罩的边损失代替完整顶点损失。

MD 的原始应用保留全 Gaussian w_R(x)=exp(−|x|²/(2R²))、
临界方差 C_R、W_R、λ_R=C_R/W_R和严格次临界且为正的β_R=β_c−s/(6λ_R)。
R≥1取全部实数，所有热力学接续先固定 R、s与端点。
两条 factorial currents 的源仍是空集和0△y，所有正偶数边都留在完整 positive support 中，
y=0 时物理根仍是0。实际端点有限测度为

\[
\nu_{R,s}=\lambda_R^{-1}\sum_yG_{\beta_R}(0,y)
P_{\beta_R}^{\varnothing,\,\{0\}\triangle\{y\}},
\qquad \nu_{R,s}(1)=\chi(\beta_R)/\lambda_R.
\]

没有新增端点 Gaussian 因子，也没有把该有限测度强行归一成概率一。
局部 count/current 接口、one-visit恒等式和严格次临界susceptibility控制先支付完整 component有限性与其分布接续，
之后对每个实际有限C应用确定性洞界；该过程没有把有限盒几何错误用于碰盒边component。
原 source partitions与normalizer cancellation保持其确切系数，包括y=0项。

## 4. 事件式的方向及尚未得到的结论

由根对角项和前述比较，a_C=(T_C+M_C)/C_R及r_C=Δ_C/C_R满足

\[
C_R^{-1}\le a_C\le r_C\le1,\qquad
D_\chi\le J\le J_{\mathrm{match}}\le\sqrt{C_R}D_\chi.
\]

在原ν的小touch、大活跃边界事件上，MD33给J_match的事件下界。
实数阈值、相等原子、零测事件与封顶q=1均按原稿保留；论证没有除以事件质量。
这只下界一个上侧证书。M_C的上界与M_C≤d_C不能控制真实d_C的上界，
J≤J_match也不能把证书下界改成实际J的下界或发散。

本批没有证明该事件占原ν的正宏观质量，没有支付尺度有效的joint small-loss tail或susceptibility gate。
实际局部带场响应上界、正critical Binder、完整real-mesh非高斯共形极限仍未得到。
固定β、固定孔洞、固定可求和源的结论不自动产生整个临界尺度族所需的一致性。

## 5. 后到 peer 来源的实质重合

原MD形成冻结使用的既有直接来源pin为a55f101d6bedfb2343391a50de0b8e6659af19f8。
冻结后才在642607fbbe859fd6a0005ef652a55f56a6e8b486读取到新的peer PMB / PW及LC。
后来七正文共109,071 B / 2,321 LF，包含两个完整主稿、两个完整独审、
两个含实际作者接受的最终formation和一份探索；完整接收记录与全部正文均原样归档。

**PMB5–7、PMB9与PW6–8具有实质重合，须明确credit。**
同色闭星、真实条件概率、奇簇数倒数、uniform matching及高奇偶fresh-cost稀释机制已经出现在这些peer正文。
MD11的标量Cauchy–Schwarz、常数及|A|+2分母是具体版本差别，不能支持全机制由本unit独有的主张。
各unit地位平等，结论按其实际假设、证明、完整审查、真实接受和来源比较。

PMB完整独审448 LF的作者实际接受发生在16:20:48 UTC检查点之前；
PW完整独审499 LF的实际接受发生在16:52:28 UTC检查点之前。
当前最终formation的原提交前缀及实际接受追加均已按完整原字节核对，
PW的非阻断导航误指原样保留；不新造未见的接受后第四份reviewer attestation。
LC仍是探索，没有因后文重用部分公式而追录正式PASS。

MD完整顶点洞的原vacuum active-boundary标记、全格点几何和原严格次临界ν接口，
仍需要MD自身的证明。Peer临界history概率Q_N的条件窗口结论没有被直接移植成原ν的事件质量。
后来读域没有回写成旧writer形成时已经读取的新来源，也不新增peer或祖先独审票。
PB、NG、SP/MH/HC、HP/CL/NW/ZCC等未新全读祖先保持各人的命名接口范围；本批不递归扩张它们。

## 6. 真实闭环、root接收与文件保存

MD唯一的新完整非作者报告覆盖770 LF、MD1–MD33及全部未编号证明，结论PASS、零必改。
共同形成作者实际全读最终306 LF报告、828 LF台账和159 LF冻结之后作出完整接受，
审查者随后亲自完整读取接受219 LF、接受冻结226 LF和作者身份记录163 LF，再核三对象。
实际核对检查点18:13:32 UTC；93 LF核对自身全文读回后为18:14:39 UTC。
旧writer未完成的主稿自读不由其他人代签，来源助手的读取不充当独审或形成贡献。

Root随后实际接受主稿770、完整报告306、形成161、实际接受219、核对93和later-peer接收353 LF。
其真实153 LF接收和149 LF身份guard原样入档，最终全文读回后检查点18:19:59 UTC。
Root未宣称新全读那些JSON台账/冻结或七peer正文；其parse与完整字节guard不写成语义全文阅读。
Root当前身份是MD接收者，先前PML形成身份不自动成为MD作者；新OT稿不是MD前提。
包装者兼原完整独审者也不因制作本批文件增加一张票或成为新的MD作者。

本批准备的五份canonical文件为主稿、完整reader、本报告、source-records和source-index。
记录档保存完整原始UTF-8成员，索引保存每一原路径、完整身份、JSON pointer、可逆status/URL map和raw spans。
完整reader保留306 LF独审、219 LF实际接受、93 LF真实核对及153 LFroot接收原文，历史相对路径按索引解析。
四个大型旧容器按不可变a55 pin、原路径和身份引用，四个实际用到的原成员已精确提取绑定并原样保存。
全字节逆映射与数学文本比较用于文档保真，不是新的数学程序或第二次定理审查。

主稿、完整审查、接受、原来源和全部冻结均未被改写。
本准备阶段只写指定intake目录，不写导航、其他unit或远端。
新包装本身的root全文接收、最终批次选择、提交及远端读回仍需实际发生后分别记录。
原始目标保持OPEN：固定非平凡标度指数、纯幂归一化、全实网格场分布及全部实Schwartz混合矩，
非高斯、完整OS/clustering、分离Schwinger functions光滑性和指定有限定义域上的Möbius协变仍要求各自证明。
