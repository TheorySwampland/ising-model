# CP 接续批：共享电流恒等式进入实际临界自由态

2026-10-08 UTC。Unit 保持 **Ising 3.3.3**。本批采用 [CP 主稿](../work/shared-current-critical-passage.md)的 CP1–CP29 及完整极限论证，和 [完整独立非作者审稿](../work/review-shared-current-critical-passage.md)。结论通过原有限源、自由外盒、固定实尺度完整源的指定次序；原始非高斯共形联合命题仍开放。

## 1. 采用范围与真正角色

new_unit_intake 推导并撰写 CP；协调 root 提出固定孔洞正局部概率的技术方向、完整读取主稿和审稿并作采用核对，均属作者侧。transport_review 未参与 CP 推导，在冻结后完整审查 CP1–29 及全部 limiting prose，结论 PASS，无必需数学或文字修正。本批只有这一位完整非作者审稿者；其先前 SC、VS 和排版审稿不被叠加为额外人数，祖先旧 review 也不新增票。

作者于 2026-10-08T19:47:00.004061Z 冻结的[完整包](shared-current-critical-passage/freeze.json)逐字保存。canonical work 主稿与 input 包内作者主稿完全相同；独审正文亦原样采用。原文件内的 scratch、pending 和未发布说明保留为当时历史状态，当前采用由本页、完整独审与三个入口给出，不反填旧冻结字段。

采用以前提明确的已审 [FE](../work/fixed-source-current-exhaustion.md)、[有限 SC](../work/shared-current-avoidance-affinity.md)及[有限 VS](../work/vacuum-domain-switch-and-avoidance-cost.md)为基础。CP27–29 保留有限 HP／删除／DSS 的原比较前提；最后接入 SPC8 时，仍要求既有 critical SPC8 及实际停止核心的原律包含关系。本批没有重新证明整个停止算法或其正容量下界。

## 2. 新支付的共同律与有限记录

FE 的两个源集允许任意固定有限偶集 A、B，同时非空。共享 sourced 色的三流记录
\[
(n_1,n_2,n_3)\sim P^{A}\otimes P^0\otimes P^B,\qquad
S=C_a(n_1+n_2),\quad T=C_c(n_1+n_3)
\]
因此分别使用 FE 的 (A,0) 与 (A,B) 两个边际。两个 escape tails 相加，再结合有限边集上的完整整数计数 product TV，给出两份相互重叠的有色组件记录的共同 TV 极限。只有各组件实际参与的两个颜色在其边界置零，不误置第三色为零；不需要三条电流全并图的组件有限。

原两源物理实验和两个独立增广组件实验也各自通过其真实记录。有限端点混合保持原有序权；重复物理根继续保留。由此分别得到三个避交子概率测度的 countable-record TV，而非只得到 cylinder 收敛或先假定其总质量守恒。

## 3. 固定孔洞的局部公式与有界费用

令 F_K 为所有接触固定有限顶点集 K 的格点边，令 p(K) 为真空电流在这些边上全部计数为零的概率。有限体积先有
\[
p_N(K)=\frac{Z^0_{H_N\setminus K}}{Z^0_{H_N}}
=\mu_N\!\left(\exp[-J\sum_{e\in F_K}\sigma_e]\right)
\ge e^{-J|F_K|}>0.
\]
采用 current 的顶点归一化，删除后孤立顶点贡献为一，不出现遗漏的二次幂因子。有限自旋边际和完整计数边际给出同一严格正极限 p(K)。

于是固定不交 S,T 的 SC 比值成为
\[
r(S,T)=\frac{p(S\cup T)}{p(S)p(T)}\in[1,\infty),\qquad
h(S,T)=1-r(S,T)^{-1}\in[0,1).
\]
这里没有定义无限图的 partition function。先分别通过实际测度，再逐有限集合原子取极限，得到
\[
\nu_3=\sqrt{\nu_2\nu_4},\quad
\nu_2=r^2\nu_4,\quad\nu_3=r\nu_4.
\]
因此无须对变化且无界的 r_N² 偷用一致可积或 dominated convergence。有界的 h_N、h_N²、2h_N−h_N² 与 countable TV 足以通过费用、平方余项及 Hellinger affinity。正避交质量和零避交质量分支分别处理。

## 4. VS 的实际无限体积事件

穿孔真空是原真空条件于有限正概率事件 E_K 的实际极限。VS 奇偶 obstruction 只需接触 K 的计数和余域中接触其有限外邻点的两个真空电流组件。正概率条件化加上既有两流 escape bound，使这些决定事件的完整记录有限并在 TV 中通过。未接触有限邻点的组件不带 q_S 电荷，不进入奇偶检验。

由此保留原 VS 事件本身：
\[
h(S,T)=(P^0\otimes P^0_{\mathbb Z^3\setminus(S\cup T)})
(\mathcal O_{S,T}).
\]
再在原两源避交记录之后附加两次条件独立的这一辅助实验，得到
\[
\Xi(\mathcal O_1)=\epsilon_C,\quad
\Xi(\mathcal O_1\cap\mathcal O_2)=\mathcal D_C,\quad
\Xi(\mathcal O_1\cup\mathcal O_2)=A-\delta.
\]
通过的是实际有限事件记录，不声称整个无限电流构型的全局 TV；该辅助律仍不等于自然三流逐 native 记录的条件额外命中律。

## 5. 完整 Gaussian 源与预测量

先完成 outer limit。对固定非零非负可和源 w，截断 w 的原端点律正是完整律条件于两个 marks 在截断盒中，故单 pair 的 TV 误差为 1−V_M/V，两个独立 pair 的误差为 1−(V_M/V)²。共享的是电流 map 中的同一颜色，不是把两个组件重新独立采样。

目标场的可和尾界、四阶矩差及独立 spin 条件预测的 L² contraction 支付剩余源截断。因此每个固定实 R>0 的完整 Gaussian 源，都有上述实际临界恒等式及
\[
\delta_R\le \bar b_{C,R}\le A_R
=\delta_R+2\epsilon_{C,R}-\mathcal D_{C,R}.
\]
此后才可以改变 R。各固定 marks、固定孔洞的常数允许依赖它们；没有新的尺度一致费率、source-uniform arm estimate 或全 mesh 随机场极限。

## 6. 来源读取与验证的实际范围

[作者来源清单](shared-current-critical-passage/source-read-scope.json)逐一绑定十二份原串与真正全文／片段范围；[来源原串](shared-current-critical-passage/source-strings.json)不含外部论文长文。作者完整读 FE、旧 FE review、冻结有限 SC/VS，所用 SP／NP／SV／SPC 与 reflected/free-graph 祖先按列明段落读取。审稿自己的实际范围见完整审稿第 9 节，不能与作者的范围相互代记。

协调 root 本批全文读取 CP 主稿、完整独审、作者来源／冻结／请求及验证代码，并核对复制对象身份；未把整个来源档案的字节校验说成十二份祖先重新全文语义审稿。ADC §3.2 的相关读取由作者与审稿者各自记录；不采用其四维 Gaussian 极限为三维输入，也没有新全文复审其临界连续性原论文。

[作者验证程序](shared-current-critical-passage/verify-source-identities.py)和[原报告](shared-current-critical-passage/identity-verification.json)只检查文本身份与式号。审稿独立重算的[记录](shared-current-critical-passage/independent-identity-comparison.json)亦为身份核验。**CP 的数学数值测试数为零**；数学证据是完整极限证明和非作者论证审查，先前 SC／VS 的精确数值重放不被重新计为 CP 的测试。

SC／VS 原冻结输入中的四个 CR 字节仍原样保留在此来源包。已发表 SC 批次的[原串档案](shared-current-avoidance-frozen-manuscripts.json)和[排版绑定复核](../work/review-shared-current-canonical-typography.md)精确对应到当前 canonical 正文，不改旧审稿标的。

## 7. 接续与仍缺的估计

SC 已实际发布为 [84be39b1](https://github.com/TheorySwampland/ising-model/commit/84be39b1ff138f463055724155c0ae7b0e2f6a8a)，其 22 件完整字节回读及树作用域核验保存在[真实回执](continuation-sc-publication-readback.json)。本批以这一已读主线为准备基底，保留 TC、SC、同 unit 第86–89批和所有其他 unit。三个入口只作可逆前置插入；发布仍须重新核对实际最新 main、同 unit 变化与全部 tree，用 expected_sha、force=false 更新并完整回读。自身未来发布结果不预写。

新的量化问题仍是
\[
\Xi_R(\mathcal O_1\cup\mathcal O_2)\le(K-1)\delta_R
\]
或其他能给出原正分量／停止核心正容量的实际估计。bounded event 与固定尺度存在性本身没有给这个上界。统一非高斯见证、固定纯幂、全实数网格全序列随机分布及全部 Schwartz 混合矩、OS 与完整 Möbius 协变没有联合完成。
